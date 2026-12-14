# Installation safety

**Last updated:** 2026-12-14

This guide helps you install Doomsday Theme without treating security warnings as something to “bypass forever.”

## Only use official downloads

Official assets:

- https://github.com/siuee/doomsday-theme/releases/latest

Download:

- `DoomsdayTheme.apk`
- optionally `doomsday_setup.py` and `doomsday_setup.bat` for the full Pixel layout

Do **not** use random APK mirrors, telegram bots, or “modded” repacks.

## Verify the APK (recommended)

### SHA-256 for the maintainer-built local/dist copy audited on 2026-12-14

If your file matches the v3.1 release asset used during the growth audit:

```
5E6D161C8D431EEA963F6133356CF455501B184EA98087A7D8D9478FD1C800B4
```

Re-check against the checksum published in the specific release notes when available.

### Windows PowerShell

```powershell
Get-FileHash .\DoomsdayTheme.apk -Algorithm SHA256
```

### macOS / Linux

```bash
shasum -a 256 DoomsdayTheme.apk
```

## Play Protect and “unknown apps”

Play Protect may warn because the app is not distributed through Google Play. That warning means “unknown developer / not from Play,” not an automatic malware verdict.

Recommended approach:

1. Confirm the download URL is the official GitHub release
2. Verify SHA-256 when possible
3. Read the warning
4. Choose **Install anyway** only if you still trust the source
5. Leave Play Protect enabled afterward

Do not turn off Play Protect globally just to install this app.

## Accessibility helper

Enable **Doomsday setup helper** only if you want the app to tap through Settings for dark theme and Minimal icons.

After setup:

1. Settings → Accessibility
2. Turn off **Doomsday setup helper**

Manual alternative (no helper):

- Settings → Display → Dark theme
- Long-press home → Wallpaper & style → Icons → Minimal

On Android 13+, if the accessibility switch is greyed out: App info → ⋮ → **Allow restricted settings**, then retry.

## USB debugging (full Pixel D-O-O-M layout)

USB debugging lets a trusted computer control the phone. Risks come from **which computer** you authorize, not from Doomsday specifically.

Safe habits:

- Use your own computer
- Unlock the phone yourself (the script never enters your PIN)
- Type `YES` only when you accept resetting home-screen layout
- Afterward: Developer options → Revoke USB debugging authorizations (optional but wise)
- Turn USB debugging off if you do not need it

`--undo` restores the launcher **default** layout and previous theme settings when backed up. It does **not** guarantee restoration of every folder, widget, and icon position you had before.

## Two installation paths

| Path | Needs computer? | What you get |
|---|---|---|
| APK only | No | Live wallpaper; Android 12+ green system colors; optional helper for dark theme + Minimal icons |
| APK + PC script | Yes | Everything above + four Pixel home pages spelling D-O-O-M |

## iPhone

This APK cannot be installed on iPhone / iOS.
