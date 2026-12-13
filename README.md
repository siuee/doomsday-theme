# Doomsday Theme

A dark-green "Doctor Doom" look for Android (made on a Pixel): a live wallpaper with a revolving Avengers-style ring, a green system palette, green icons and a home screen that spells **D O O M** across four pages.

![wallpaper](docs/wallpaper.png)

There are two parts. The APK works alone. The DOOM icon layout needs a computer with the script below.

| | APK only | APK + PC script |
|---|---|---|
| Live wallpaper (ring, fog, embers, lightning, flying cloak) | yes | yes |
| Doom-green system colors (Android 12+) | yes | yes |
| Dark theme + green Minimal icons | yes, with the setup helper | automatic |
| DOOM icon layout (4 pages spelling D-O-O-M) | no, needs a computer | yes |

## Quick start: the full look (green colors, green icons, DOOM layout)
Follow these steps in order. No coding needed. It takes about 10 minutes the first time. You need a Pixel phone, a computer and a USB cable.

**A. Get the files** (on the computer)
1. Open the [Releases page](https://github.com/siuee/doomsday-theme/releases/latest).
2. Download three files into one new folder (for example `Doomsday` on your Desktop): `DoomsdayTheme.apk`, `doomsday_setup.py`, `doomsday_setup.bat`.
3. Install [Python](https://www.python.org/downloads/) if you do not have it. On Windows, tick **Add python.exe to PATH** in the installer.

**B. Prepare the phone**
1. Settings > About phone > tap **Build number** 7 times (enter your PIN if asked).
2. Settings > System > Developer options > turn on **USB debugging**.
3. Plug the phone into the computer and unlock it.
4. When the phone asks **Allow USB debugging?**, tick *Always allow* and tap **Allow**.

**C. Run it**
1. Windows: double-click `doomsday_setup.bat` in the folder. Mac/Linux: open a terminal in the folder and run `python3 doomsday_setup.py`.
2. If it offers to download Google's USB tool (adb), type `Y`.
3. When it asks, type `YES` to reset the home screen, then press Enter.
4. Keep the phone unlocked and wait about a minute. Do not touch the phone while it taps through Settings.
5. When it prints **All done**, unplug the phone.

**What you will see:** the live wallpaper with the revolving ring, dark theme with a green system palette, green icons, and four home-screen pages whose icons spell **D, O, O, M**.

**D. Optional: let Android finish the green icons** (only if some icons are still colored)
Long-press the home screen > Wallpaper & style > Icons > Minimal.

Stuck? See Troubleshooting under Part 2. Want only the wallpaper and no computer? Use Part 1.

## Part 1: install the APK and set the wallpaper (any Android 8.1+ phone)
This part installs the app and **sets the Doomsday live wallpaper** on your phone.
1. Download `DoomsdayTheme.apk` from the Releases page and open it. Allow "install unknown apps" if asked. Play Protect may warn because the app is not on the Play Store: choose **Install anyway**.
2. Open **Doomsday Theme**. It jumps to the wallpaper preview: tap **Set wallpaper**, then **Home and lock screen**.
3. Android 12+ recolors menus and Quick Settings green from the wallpaper by itself.
4. Optional, for dark theme and green icons: tap **Set up automatically** in the app. The first time, Android sends you to Accessibility: switch on **Doomsday setup helper**, return to the app and tap the button again. On Android 13+, if the switch is greyed out, go to Settings > Apps > Doomsday Theme > top-right menu > **Allow restricted settings**, then retry.
   The helper is an accessibility service that only taps the Settings screens during that run (dark theme on, Wallpaper & style > Icons > Minimal). It never reads or sends your data, and the app has no internet permission. You can switch it off afterwards.
   Prefer to do it by hand? Settings > Display > Dark theme, then long-press the home screen > Wallpaper & style > Icons > Minimal.

## Part 2: the DOOM page layout of icons (needs a computer)
**You need a computer to get the DOOM icon layout** (4 home-screen pages whose icons spell D, O, O, M). Android does not let an app rearrange your home screen, so a script on a Windows, macOS or Linux computer does it over a USB cable. Without the computer you still get the wallpaper, green colors and green icons from Part 1, but your icons stay where they are.

The script also applies **the same color theme** as Part 1: dark theme, the Doom-green palette, the live wallpaper and green Minimal icons, so you do not need to do Part 1 first.

Running it resets your home screen (icon positions, folders, widgets). Your apps and their data are not touched, and `--undo` restores the launcher's default layout.

### On the phone
1. Settings > About phone > tap **Build number** 7 times. Enter your PIN if asked. "You are now a developer" appears.
2. Settings > System > Developer options > turn on **USB debugging**.
3. Plug the phone into the computer. Set the USB mode to **File transfer** if asked.
4. A prompt "Allow USB debugging?" appears on the phone. Tick *Always allow from this computer* and tap **Allow**.

### On the computer
1. Install [Python 3.8+](https://www.python.org/downloads/) (on Windows, tick *Add python.exe to PATH*).
2. Download `doomsday_setup.py`, `doomsday_setup.bat` and `DoomsdayTheme.apk` into one folder.
3. Windows: double-click `doomsday_setup.bat`. macOS/Linux: run `python3 doomsday_setup.py` in that folder.
4. If Google's `adb` tool is not installed, the script offers to download it from Google into the folder.
5. Keep the phone unlocked. If it locks, unlock it yourself: the script never enters your PIN.
6. When it asks, type `YES` to reset the home screen.

The script installs the app, turns on dark theme and the green palette, sets the wallpaper, rebuilds the home screen, then asks the app's helper to re-apply green Minimal icons. This takes about a minute.

Options: `--grid 4x6` (home grid, default is the Pixel default), `--no-layout` (skip the home screen), `--serial ID` (when several devices are connected), `--yes` (skip the question), `--undo`.

### The layout
- Grid: 4 columns x 6 rows (the Pixel default). The top row stays free for the date/weather widget, so letters use the rows below it.
- Four pages: **D**, **O**, **O**, **M**. Each letter is built from your own apps, user-installed apps first, then system apps, alphabetically. About 44 apps are used.
- Dock: Phone, Messages, Chrome (your default browser) and Camera.
- On a larger grid it uses a bigger letter font; on the default grid it uses a 4x5 font.

### Troubleshooting
- **No phone found**: check the cable (some are charge-only), USB debugging is on, and you tapped Allow on the phone. Try `adb kill-server`, replug.
- **"unauthorized"**: unplug, Developer options > Revoke USB debugging authorizations, replug, Allow again.
- **Several devices**: use `--serial`.
- **Icons are not green afterwards**: long-press the home screen > Wallpaper & style > Icons > Minimal.
- **Not the Pixel Launcher** (Samsung, OnePlus and so on): the wallpaper and colors still apply; the script skips the home screen.
- **Install blocked / Play Protect**: choose Install anyway.
- **Colors not green**: Wallpaper & style > Colors > Wallpaper colors > pick the green swatch.

Tested on a Pixel 10 (Android 17). Other Pixels should work; other phones may differ.

## What it cannot do
Android does not let an app change system sounds or the launcher on its own. Sounds are not included: no official Marvel audio is used.

## Build from source
Needs the Android SDK (build-tools 34, platform android-34), a JDK and Python with Pillow/numpy.
```bash
bash build.sh        # creates dist/DoomsdayTheme.apk, signed with a local keystore
```
`tools/make_cloak.py` rebuilds the cloak mask and background plate from `assets/doom.jpg`.

## Files
- `src/doom/live/DoomWallpaperService.java`: live wallpaper and shader
- `src/doom/live/DoomSetupActivity.java`: setup screen
- `src/doom/live/DoomHelperService.java`: setup helper (accessibility service)
- `src/doom/live/DoomLayoutProvider.java`: supplies the D-O-O-M layout to the Pixel Launcher
- `doomsday_setup.py` / `.bat`: the computer-side script

## License
Code: MIT. Artwork: see [NOTICE.md](NOTICE.md). Unofficial fan project, not affiliated with Marvel or Disney.
