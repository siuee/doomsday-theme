# Pixel setup guide: the full D-O-O-M home screen (phone + computer)

**Last updated:** 2026-12-14 · Applies to release **v3.1** · Unofficial fan project, not affiliated with Marvel or Disney.

This guide covers the optional "full look": the live wallpaper, dark theme with Doom-green system colors, green Minimal
icons, and four home-screen pages whose icons spell **D, O, O, M**.

> **Only want the wallpaper?** You do not need a computer. Follow
> [Install, Option A in the README](../../README.md#install--option-a-live-wallpaper-only-phone) and stop there.

## What you need

| Requirement | Details |
|---|---|
| Phone | A Google Pixel with **Pixel Launcher** as the default home app, Android 8.1+ (API 27+). Green system colors need Android 12+. |
| Tested device | Pixel 10 on Android 17 (maintainer). Other Pixels are expected to work but are not physically verified. See [COMPATIBILITY.md](../COMPATIBILITY.md). |
| Computer | Windows, macOS, or Linux |
| Python | 3.8 or newer. On Windows, tick **Add python.exe to PATH** in the installer. |
| Cable | A USB cable that carries data (not charge-only) |
| Files | `DoomsdayTheme.apk`, `doomsday_setup.py`, and (Windows) `doomsday_setup.bat` from the [latest release](https://github.com/siuee/doomsday-theme/releases/latest), saved **in one folder** |

Other launchers (Samsung One UI Home, Nova, Lawnchair, etc.) are not supported for the D-O-O-M layout. On those
phones the script still installs the app and applies wallpaper/colors, and skips the home-screen step.

## Before you start: what the script changes

Read this once; nothing is hidden.

- Installs or replaces the Doomsday Theme app (`doom.live`).
- Turns on dark theme and sets a Doom-green color palette through Android settings.
- Opens the live-wallpaper screen and taps **Set wallpaper** / **Home and lock screen** for you.
- **Resets the Pixel Launcher home screen layout** to four pages of icons that spell D-O-O-M. Icon positions, folders,
  and home-screen widgets are reset. Your installed apps and their data are **not** deleted.
- Temporarily lets the Doomsday setup helper (an accessibility service on your phone) re-apply the **Minimal** icon
  style, because resetting the launcher also resets the icon style.
- Writes `doomsday_backup.json` next to the script with some prior settings so `--undo` can restore them.
- If Google's `adb` tool is not found on your computer, offers to download Google platform-tools (about 10 MB) into
  the same folder. It asks first.
- **Never** enters your PIN or password. If the phone locks, you unlock it yourself.

`--undo` restores the previous layout provider and palette settings when it has them and resets the Pixel Launcher to
its **default** layout. It cannot restore your exact previous custom layout. Plan for that before you run setup.

## Step by step

1. **Download** `DoomsdayTheme.apk`, `doomsday_setup.py`, and `doomsday_setup.bat` into one folder on your computer.
   Use only the official [Releases page](https://github.com/siuee/doomsday-theme/releases). Optionally verify the APK
   SHA-256 against [INSTALLATION_SAFETY.md](../INSTALLATION_SAFETY.md).
2. **Install Python 3.8+** from [python.org](https://www.python.org/downloads/).
3. **Turn on USB debugging** on the phone: Settings > About phone > tap **Build number** seven times to enable Developer
   options, then Settings > System > Developer options > **USB debugging**. (Menu names vary slightly by Android version.)
4. **Plug in the phone** with USB and **unlock** it. When asked, tap **Allow** for USB debugging on this computer.
5. **Preview first (recommended).** This changes nothing:

   ```bash
   python3 doomsday_setup.py --dry-run
   ```

   On Windows use `python doomsday_setup.py --dry-run` (or `py -3 doomsday_setup.py --dry-run`). It prints the planned
   steps and whether the APK was found next to the script.
6. **Run the setup.**
   - Windows: double-click `doomsday_setup.bat`.
   - macOS / Linux: `python3 doomsday_setup.py`
7. When it asks, type `YES` (capitals) to confirm the home-screen reset. Anything else skips that step.
8. **Keep the phone unlocked** and leave it alone while the script taps through Settings and the wallpaper screen
   (the icon-style step takes about 45 seconds).
9. When it finishes, check the result on the phone. If something is not green, see the manual touch-ups below.

## Useful options

| Flag | What it does |
|---|---|
| `--dry-run` | Print the plan; change nothing |
| `--no-layout` | Do everything except rebuilding the home screen |
| `--grid 4x6` | Home grid as COLSxROWS (default `4x6`, the Pixel default) |
| `--serial ID` | Pick a device when several are attached (`adb devices` lists IDs) |
| `--apk PATH` | Use an APK that is not next to the script |
| `--no-download` | Never download platform-tools; fail instead |
| `--yes` | Skip the typed `YES` confirmation (understand the reset first) |
| `--undo` | Restore saved settings and reset Pixel Launcher to its default layout |

## Manual touch-ups (Android only allows these by hand)

- **Icons not green:** long-press the home screen > **Wallpaper & style** > **Icons** > **Minimal**.
- **Menus / Quick Settings not green:** Wallpaper & style > **Colors** > **Wallpaper colors** > pick the green swatch.
- **Wallpaper not applied:** open **Doomsday Theme** on the phone, tap **Set wallpaper**, choose **Home and lock screen**.

## After setup: tidy up

- **Turn the setup helper off if you do not want it running.** Settings > Accessibility > **Doomsday setup helper** > Off.
  The script re-enables the helper only so it can set icon style. Depending on what was enabled before, it may stay
  enabled afterward, so check this switch. Guide:
  [disable the accessibility helper](https://siuee.github.io/doomsday-theme/guides/disable-accessibility-helper/)
  (website, available once Pages is live).
- **Revoke USB debugging authorizations** if you will not use the computer again: Developer options >
  **Revoke USB debugging authorizations**, then turn USB debugging off.
- Keep **Play Protect** on.

## Troubleshooting

| Problem | What to do |
|---|---|
| "No phone found" | Use a data cable, confirm USB debugging is on, accept the prompt on the phone, then retry. Try `adb kill-server`. |
| Device `unauthorized` | Developer options > Revoke USB debugging authorizations > replug > **Allow**. |
| Several devices connected | Unplug extras or pass `--serial ID`. |
| Home screen did not spell D-O-O-M | Make sure Pixel Launcher is the default Home app. Non-Pixel launchers are skipped by design. You must type `YES` unless you used `--yes`. |
| Accessibility switch greyed out (Android 13+) | App info for Doomsday Theme > ⋮ > **Allow restricted settings**, then enable the helper. |
| Helper did nothing | Unlock the phone, use English UI labels if possible (the helper matches English strings such as "Minimal"), retry, or do the manual touch-ups. |
| Undo did not bring back my old folders/widgets | Expected: undo restores the launcher default, not your earlier custom layout. |

More: [TROUBLESHOOTING.md](../TROUBLESHOOTING.md) · [PERMISSIONS.md](../PERMISSIONS.md) · [PRIVACY.md](../PRIVACY.md) ·
[SECURITY.md](../../SECURITY.md)

If this guide did not work on your phone, please open a
[Device compatibility report](https://github.com/siuee/doomsday-theme/issues/new?template=device_compatibility.yml)
or a [Bug report](https://github.com/siuee/doomsday-theme/issues/new?template=bug_report.yml).
