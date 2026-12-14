# Privacy

**Last updated:** 2026-12-14

Doomsday Theme is designed to work entirely on your device.

## Summary

| Question | Answer (based on current source) |
|---|---|
| Does the APK request Internet permission? | **No** (`AndroidManifest.xml` has no `INTERNET` permission) |
| Does the app upload your data to a server? | **No network client code** was found in the current Java sources |
| Does it require an account? | No |
| Does it show ads? | No |
| Does the website need login? | No (static documentation / download pages) |

This document describes the **current open-source tree**. Always re-check the release tag you install.

## Data the app can access locally

### Live wallpaper

- Renders OpenGL content on your home/lock screen.
- Supplies WallpaperColors so Android 12+ can derive a green Material You palette.
- Does not read your photos, messages, or contacts for that rendering path.

### Setup activity

- Checks whether this package is the active live wallpaper.
- Can open system wallpaper picker / accessibility settings intents.

### Accessibility helper (optional)

- Can read on-screen UI text and perform taps/gestures **while a setup run you started is in progress**.
- Used to toggle dark theme and choose Wallpaper & style → Icons → Minimal.
- Current implementation does not persist screen contents or send them anywhere.
- You can disable the service afterward in Settings → Accessibility.

### Layout provider (Pixel full setup)

- Builds a home-screen layout XML from apps already installed on the device (package/activity names and labels).
- Serves that XML to Pixel Launcher when configured via the PC script.
- Does not include your files, accounts, or message contents.

### PC setup script (`doomsday_setup.py`)

- Runs on your computer with USB debugging.
- Can install the APK, change theme settings, set wallpaper UI flow, and reset Pixel Launcher layout.
- May write a local `doomsday_backup.json` next to the script with previous settings values.
- May download Google Android platform-tools into the script folder if adb is missing.
- Never asks for or enters your device PIN.

## Website analytics

The project website is intended to be static. If the maintainer later adds privacy-respecting analytics, that change will be disclosed here before collection starts. Do not assume analytics exist until listed.

## Third parties

- Marvel / Disney are **not** partners and receive nothing from this app.
- Sideloading involves Google Play Protect on many devices; that is an OS/vendor feature outside this project.

## Contact

Privacy questions or concerns: open a GitHub issue labeled `documentation` or contact `@siuee` on GitHub.
