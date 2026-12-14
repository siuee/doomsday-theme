# Troubleshooting

**Last updated:** 2026-12-14

## Installation

### Play Protect / unknown apps warning
Expected for sideloaded APKs. Verify you downloaded from the official GitHub release and check the SHA-256 in [INSTALLATION_SAFETY.md](INSTALLATION_SAFETY.md). Do not disable Play Protect permanently.

### “Install blocked”
Settings → Apps → Special app access → Install unknown apps → allow the app you used to open the APK (Files, Chrome, etc.).

## Wallpaper

### Wallpaper preview opens but nothing is set
Tap **Set wallpaper**, then **Home and lock screen** (wording varies by Android version).

### Wallpaper freezes (ring/cloak stop)
Upgrade to **v3.1+**, which keeps the GL view alive across visibility changes and restarts rendering if frames stall. If it still freezes, file a bug with device model and Android version.

### Colors are not green
Android 12+: Wallpaper & style → Colors → Wallpaper colors → pick the green swatch. Older Android versions will not get system Material You recoloring.

## Accessibility helper

### Switch is greyed out (Android 13+)
App info for Doomsday Theme → ⋮ → **Allow restricted settings**, then return to Accessibility and enable **Doomsday setup helper**.

### Helper did nothing
Unlock the phone, keep Settings in English labels if possible (the helper matches English strings like “Dark theme” / “Minimal”), and retry. Prefer the manual steps in the app screen if automation fails.

### How to turn the helper off
Settings → Accessibility → Doomsday setup helper → Off. Guide: website `/guides/disable-accessibility-helper/`.

## PC / ADB setup

### No phone found
Use a data-capable cable, enable USB debugging, accept the RSA prompt, try `adb kill-server`, or `python doomsday_setup.py --serial <id>`.

### Device unauthorized
Developer options → Revoke USB debugging authorizations → replug → Allow.

### Several devices connected
Unplug extras or pass `--serial`.

### Home screen did not spell D-O-O-M
Confirm Pixel Launcher is the default Home app. Non-Pixel launchers are skipped by design. You must type `YES` unless `--yes` was used.

### Icons not green after PC setup
Long-press home → Wallpaper & style → Icons → Minimal. The script asks the accessibility helper to do this; if that fails, do it manually.

### Undo did not restore my old folders/widgets
`--undo` restores launcher **defaults** (and backed-up theme settings when present). Android does not expose a guaranteed full restore of arbitrary prior custom layouts through this script.

## Preview before changing anything

```bash
python doomsday_setup.py --dry-run
```
