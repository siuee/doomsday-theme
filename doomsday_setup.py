#!/usr/bin/env python3
"""Doomsday Theme setup: installs the app and applies the whole look to a USB-connected Android phone.

Needs: Python 3.8+, a USB cable, and USB debugging turned on (see README.md).
Run:   python doomsday_setup.py        (Windows: double-click doomsday_setup.bat)

What it does
  1. finds (or downloads) Google's adb tool and the connected phone
  2. installs the Doomsday Theme app
  3. turns on dark theme + the Doom-green system palette
  4. sets the live wallpaper (taps the confirmation buttons for you)
  5. rebuilds the home screen: 4 pages whose icons spell D, O, O, M, then re-applies green Minimal icons
Undo everything with:  python doomsday_setup.py --undo
"""
import argparse
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import time
import urllib.request
import xml.etree.ElementTree as ET
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = "doom.live"
WALLPAPER = PKG + "/.DoomWallpaperService"
LAUNCHER_PKGS = ("com.google.android.apps.nexuslauncher",)
PROVIDER = "doom.live.layout"
BACKUP = os.path.join(HERE, "doomsday_backup.json")
PALETTE = ('{"android.theme.customization.theme_style":"VIBRANT",'
           '"android.theme.customization.accent_color":"8AAB36",'
           '"android.theme.customization.system_palette":"8AAB36",'
           '"android.theme.customization.color_source":"preset",'
           '"android.theme.customization.seed_color_list":["8AAB36"]}')
TOOLS_URL = {
    "Windows": "https://dl.google.com/android/repository/platform-tools-latest-windows.zip",
    "Darwin": "https://dl.google.com/android/repository/platform-tools-latest-darwin.zip",
    "Linux": "https://dl.google.com/android/repository/platform-tools-latest-linux.zip",
}

ADB = None
SERIAL = None


def say(msg=""):
    print(msg, flush=True)


def step(n, total, msg):
    say("\n[%d/%d] %s" % (n, total, msg))


def die(msg):
    say("\nSTOPPED: " + msg)
    sys.exit(1)


# ---------------------------------------------------------------- adb plumbing
def find_adb(allow_download):
    exe = "adb.exe" if os.name == "nt" else "adb"
    local = os.path.join(HERE, "platform-tools", exe)
    cands = [shutil.which("adb"), local]
    for var in ("ANDROID_HOME", "ANDROID_SDK_ROOT"):
        if os.environ.get(var):
            cands.append(os.path.join(os.environ[var], "platform-tools", exe))
    if os.environ.get("LOCALAPPDATA"):
        cands.append(os.path.join(os.environ["LOCALAPPDATA"], "Android", "Sdk", "platform-tools", exe))
    for c in cands:
        if c and os.path.isfile(c):
            return c
    url = TOOLS_URL.get(platform.system())
    if not url:
        die("adb was not found. Install Android platform-tools from developer.android.com/tools/releases/platform-tools")
    say("adb (Android's official USB tool) was not found on this computer.")
    say("It can be downloaded from Google: " + url)
    if not allow_download:
        die("re-run without --no-download, or install platform-tools yourself.")
    if input("Download it now into this folder? [Y/n] ").strip().lower() in ("n", "no"):
        die("adb is required.")
    zpath = os.path.join(HERE, "platform-tools.zip")
    say("Downloading (about 10 MB)...")
    urllib.request.urlretrieve(url, zpath)
    with zipfile.ZipFile(zpath) as z:
        z.extractall(HERE)
    os.remove(zpath)
    if os.name != "nt":
        os.chmod(local, 0o755)
    return local


def adb(*args, check=False, timeout=120, binary=False):
    cmd = [ADB] + (["-s", SERIAL] if SERIAL else []) + list(args)
    try:
        r = subprocess.run(cmd, capture_output=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return b"" if binary else ""
    out = r.stdout if binary else r.stdout.decode("utf-8", "replace").strip()
    if check and r.returncode != 0:
        die("adb %s failed: %s" % (" ".join(args), r.stderr.decode("utf-8", "replace").strip()))
    return out


def sh(cmd, **kw):
    return adb("shell", cmd, **kw)


def pick_device(wanted):
    global SERIAL
    subprocess.run([ADB, "start-server"], capture_output=True)
    for attempt in range(3):
        out = subprocess.run([ADB, "devices"], capture_output=True).stdout.decode("utf-8", "replace")
        rows = [l.split() for l in out.splitlines()[1:] if l.strip()]
        ready = [r[0] for r in rows if len(r) > 1 and r[1] == "device"]
        unauth = [r[0] for r in rows if len(r) > 1 and r[1] == "unauthorized"]
        if wanted:
            if wanted in ready:
                SERIAL = wanted
                return
            die("device %s not found. Connected: %s" % (wanted, ready or "none"))
        if len(ready) == 1:
            SERIAL = ready[0]
            return
        if len(ready) > 1:
            die("more than one device connected (%s). Unplug extras or use --serial <id>." % ", ".join(ready))
        if unauth:
            say("The phone is asking to trust this computer. Look at the phone screen and tap 'Allow' "
                "(tick 'Always allow from this computer'). Waiting 15 s...")
            time.sleep(15)
            continue
        say("No phone found. Check: USB cable plugged in, USB debugging on, 'Allow USB debugging' accepted. Retrying...")
        time.sleep(6)
    die("no phone detected. See the Troubleshooting section of README.md.")


# ---------------------------------------------------------------- UI helpers
def ui_nodes():
    sh("uiautomator dump /sdcard/doom_ui.xml", timeout=40)
    data = adb("exec-out", "cat", "/sdcard/doom_ui.xml", binary=True)
    try:
        root = ET.fromstring(data.decode("utf-8", "replace"))
    except ET.ParseError:
        return []
    nodes = []
    for n in root.iter("node"):
        m = re.match(r"\[(\d+),(\d+)\]\[(\d+),(\d+)\]", n.get("bounds", ""))
        if not m:
            continue
        x0, y0, x1, y1 = map(int, m.groups())
        nodes.append({"text": n.get("text", ""), "desc": n.get("content-desc", ""), "id": n.get("resource-id", ""),
                      "cls": n.get("class", ""), "b": (x0, y0, x1, y1)})
    return nodes


def tap_label(labels, wait=10):
    """Tap the first on-screen element whose text/description equals one of labels."""
    want = [l.lower() for l in labels]
    end = time.time() + wait
    while time.time() < end:
        for n in ui_nodes():
            if n["text"].lower() in want or n["desc"].lower() in want:
                x0, y0, x1, y1 = n["b"]
                sh("input tap %d %d" % ((x0 + x1) // 2, (y0 + y1) // 2))
                return True
        time.sleep(1)
    return False


def screen_locked():
    out = sh("dumpsys window")
    return "isKeyguardShowing=true" in out or "mDreamingLockscreen=true" in out


def wait_unlocked():
    sh("input keyevent KEYCODE_WAKEUP")
    if not screen_locked():
        return
    say("The phone is locked. Unlock it with your own PIN/fingerprint (this program never enters it).")
    for _ in range(90):
        time.sleep(2)
        if not screen_locked():
            return
    die("the phone stayed locked.")


# ---------------------------------------------------------------- steps
def locate_apk(arg):
    for c in (arg, os.path.join(HERE, "DoomsdayTheme.apk"), os.path.join(HERE, "dist", "DoomsdayTheme.apk")):
        if c and os.path.isfile(c):
            return c
    die("DoomsdayTheme.apk not found next to this script. Download it from the Releases page.")


def read_backup():
    try:
        with open(BACKUP, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


def green_icons():
    """Resetting the launcher also resets its icon style, so ask the app's helper to pick Minimal icons again."""
    say("Switching to green Minimal icons (the app's setup helper does this on the phone)...")
    helper = PKG + "/" + PKG + ".DoomHelperService"
    old = sh("settings get secure enabled_accessibility_services")
    new = helper if old in ("", "null") else (old if helper in old else old + ":" + helper)
    adb("shell", "settings", "put", "secure", "enabled_accessibility_services", new)
    sh("settings put secure accessibility_enabled 1")
    time.sleep(3)
    wait_unlocked()
    sh("am start -f 0x10008000 -n %s/.DoomSetupActivity --es run icons" % PKG)
    time.sleep(45)
    sh("input keyevent KEYCODE_HOME")
    # Always restore the previous accessibility-services list so we do not leave the
    # helper enabled when it was off before this run.
    if old in ("", "null"):
        sh("settings delete secure enabled_accessibility_services")
        say("Restored accessibility services (Doomsday helper turned back off).")
    else:
        adb("shell", "settings", "put", "secure", "enabled_accessibility_services", old)
        say("Restored your previous accessibility-services list.")
    say("You can confirm in Settings > Accessibility if you prefer.")


def do_dry_run(a):
    """Report planned operations without modifying the device."""
    say("DRY RUN — nothing will be installed or changed.")
    apk = None
    for c in (a.apk, os.path.join(HERE, "DoomsdayTheme.apk"), os.path.join(HERE, "dist", "DoomsdayTheme.apk")):
        if c and os.path.isfile(c):
            apk = c
            break
    say("APK: " + (apk if apk else "NOT FOUND next to this script (download from Releases)"))
    say("Would locate Google platform-tools/adb if missing" + (" (downloads disabled via --no-download)" if a.no_download else ""))
    say("Would require a single authorized USB device" + ((" (--serial %s)" % a.serial) if a.serial else ""))
    if a.undo:
        say("Mode: --undo")
        say("  - restore previous launcher3.layout.provider / theme settings from doomsday_backup.json when present")
        say("  - clear Pixel Launcher data (resets to DEFAULT layout, not your pre-Doomsday custom layout)")
        say("  - optionally uninstall doom.live if you confirm")
        return
    say("Mode: setup")
    say("  1. verify Android 8.1+ (API 27+)")
    say("  2. install/replace Doomsday Theme APK (package doom.live)")
    say("  3. enable dark theme + Doom-green palette via settings")
    say("  4. open live-wallpaper confirmation UI and tap Set wallpaper")
    if a.no_layout:
        say("  5. SKIP home-screen rebuild (--no-layout)")
    else:
        say("  5. if Pixel Launcher is default: require typing YES, set layout provider,")
        say("     clear launcher data, rebuild D-O-O-M pages (grid %s)" % (a.grid or "4x6"))
        say("     then temporarily ensure accessibility helper can re-apply Minimal icons")
        say("     NOTE: this resets folders/widgets/icon positions; apps and app data stay")
    say("  6. return to home screen and print optional manual touch-ups")
    say("No changes were made.")


def do_setup(a):
    total = 6
    step(1, total, "Checking the phone")
    wait_unlocked()
    ver = sh("getprop ro.build.version.release"); sdk = int(sh("getprop ro.build.version.sdk") or 0)
    model = sh("getprop ro.product.model")
    say("Phone: %s, Android %s" % (model, ver))
    if sdk < 27:
        die("Android 8.1 or newer is required.")
    home = sh("cmd package resolve-activity --brief -a android.intent.action.MAIN -c android.intent.category.HOME")
    launcher = next((l for l in LAUNCHER_PKGS if l in home), None)
    say("Launcher: " + (launcher or "not the Pixel Launcher (home-screen rearranging will be skipped)"))

    step(2, total, "Installing the Doomsday Theme app")
    out = adb("install", "-r", locate_apk(a.apk), timeout=240)
    if "Success" not in out:
        die("install failed: " + out)
    say("Installed.")

    step(3, total, "Dark theme and Doom-green palette")
    backup = read_backup()
    if "palette" not in backup:
        backup["palette"] = sh("settings get secure theme_customization_overlay_packages")
    sh("cmd uimode night yes")
    adb("shell", "settings", "put", "secure", "theme_customization_overlay_packages", PALETTE)
    say("Done (Android 12+ recolors menus and Quick Settings from this).")

    step(4, total, "Applying the live wallpaper")
    wait_unlocked()
    sh("am start -a android.service.wallpaper.CHANGE_LIVE_WALLPAPER "
       "--es android.service.wallpaper.extra.LIVE_WALLPAPER_COMPONENT " + WALLPAPER)
    if tap_label(["Set wallpaper", "Set as wallpaper", "Apply"], wait=12):
        time.sleep(1.5)
        tap_label(["Home screen and lock screen", "Home and lock screen", "Both", "Home screen & lock screen"], wait=6)
    time.sleep(2)
    if WALLPAPER.split("/")[1].lstrip(".") in sh("dumpsys wallpaper"):
        say("Wallpaper is active.")
    else:
        say("Could not confirm the wallpaper automatically. On the phone, tap 'Set wallpaper' then 'Home screen and lock screen'.")
        input("Press Enter when done... ")

    if launcher and not a.no_layout:
        step(5, total, "Rebuilding the home screen as D, O, O, M")
        grid = a.grid or "4x6"
        say("Home grid: %s (the Pixel default; the top row is left free for the date widget)" % grid)
        say("This RESETS your home screens (icon positions, folders, widgets). Apps and their data are not touched.")
        if not a.yes and input("Type YES to continue: ").strip() != "YES":
            say("Skipped the home-screen step.")
        else:
            backup.setdefault("provider", sh("settings get secure launcher3.layout.provider"))
            backup.setdefault("grid", sh("settings get global doom_grid"))
            with open(BACKUP, "w", encoding="utf-8") as f:
                json.dump(backup, f, indent=1)
            sh("settings put global doom_grid " + grid)
            sh("settings put secure launcher3.layout.provider " + PROVIDER)
            sh("pm clear " + launcher)
            time.sleep(2)
            sh("input keyevent KEYCODE_HOME")
            time.sleep(6)
            say("Home screen rebuilt.")
            green_icons()
    else:
        step(5, total, "Home screen step skipped")
        with open(BACKUP, "w", encoding="utf-8") as f:
            json.dump(backup, f, indent=1)

    step(6, total, "Finishing")
    sh("input keyevent KEYCODE_HOME")
    say("\nAll done. Optional last touches on the phone (Android only allows these by hand):")
    say("  - If the icons are not green: long-press the home screen > Wallpaper & style > Icons > Minimal.")
    say("  - If the menus are not green: Wallpaper & style > Colors > Wallpaper colors > pick the green swatch.")


def do_undo(a):
    wait_unlocked()
    b = read_backup()
    old = b.get("provider", "null")
    if old in ("", "null", None):
        sh("settings delete secure launcher3.layout.provider")
    else:
        adb("shell", "settings", "put", "secure", "launcher3.layout.provider", old)
    sh("settings delete global doom_grid")
    pal = b.get("palette", "null")
    if pal in ("", "null", None):
        sh("settings delete secure theme_customization_overlay_packages")
    else:
        adb("shell", "settings", "put", "secure", "theme_customization_overlay_packages", pal)
    for l in LAUNCHER_PKGS:
        sh("pm clear " + l)
    say("Layout and colors restored. To remove the wallpaper: Settings > Wallpaper & style, and pick another one.")
    if input("Uninstall the Doomsday Theme app too? [y/N] ").strip().lower() == "y":
        say(adb("uninstall", PKG))


def main():
    global ADB
    p = argparse.ArgumentParser(description="Apply the Doomsday theme to a USB-connected Android phone.")
    p.add_argument("--apk", help="path to DoomsdayTheme.apk (default: next to this script)")
    p.add_argument("--serial", help="adb serial when several devices are attached")
    p.add_argument("--grid", help="home grid as COLSxROWS (default 4x6, the Pixel default)")
    p.add_argument("--no-layout", action="store_true", help="do not rearrange the home screen")
    p.add_argument("--no-download", action="store_true", help="never download adb")
    p.add_argument("--yes", action="store_true", help="do not ask before resetting the home screen")
    p.add_argument("--undo", action="store_true", help="restore the original layout and colors")
    p.add_argument("--dry-run", action="store_true",
                   help="print the planned operations without installing or changing the phone")
    a = p.parse_args()
    say("=== Doomsday Theme setup ===")
    if a.dry_run:
        do_dry_run(a)
        return
    ADB = find_adb(not a.no_download)
    pick_device(a.serial)
    if a.undo:
        do_undo(a)
    else:
        do_setup(a)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        say("\nCancelled.")
