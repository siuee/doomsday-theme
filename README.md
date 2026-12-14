<p align="center">
  <img src="media/readme-hero.png" alt="Doomsday Theme hero: phone mockups showing the dark-green Doctor Doom-inspired live wallpaper on home and lock screens" width="100%">
</p>

# Doomsday Theme

**Cinematic Doctor Doom-inspired live wallpaper and dark-green Android customization** — revolving Avengers-style ring, fog, embers, lightning, a flying cloak, Material You green system colors, and an optional Pixel home screen that spells **D-O-O-M**.

Unofficial fan project. **Not affiliated with Marvel or Disney.**

[![Latest release](https://img.shields.io/github/v/release/siuee/doomsday-theme?label=release)](https://github.com/siuee/doomsday-theme/releases/latest)
[![Downloads](https://img.shields.io/github/downloads/siuee/doomsday-theme/total?label=downloads)](https://github.com/siuee/doomsday-theme/releases)
[![License: MIT (code)](https://img.shields.io/badge/license-MIT%20code-1B653B)](LICENSE)
[![Android 8.1+](https://img.shields.io/badge/Android-8.1%2B-39D98A)](docs/COMPATIBILITY.md)

**[Download APK](https://github.com/siuee/doomsday-theme/releases/latest/download/DoomsdayTheme.apk)** ·
**[Installation guide](docs/INSTALLATION_SAFETY.md)** ·
**[Website](https://siuee.github.io/doomsday-theme/)** ·
**[Privacy](docs/PRIVACY.md)** ·
**[Security](SECURITY.md)**

> **Computer required?** Only if you want the four-page **D-O-O-M** icon layout. The live wallpaper and green system colors work from the APK alone on a phone.

## See it

Home and lock screens use the **same live wallpaper** (animated on device). These are still frames for preview — not a letter-D graphic.

| Live wallpaper frame | Home / lock frame |
|---|---|
| ![Doomsday live wallpaper on Android](docs/wallpaper.png) | ![Same live wallpaper on the home screen](docs/home.png) |

<p align="center">
  <img src="media/screenshots/wallpaper-and-home-side-by-side.png" alt="Side-by-side stills of the Doomsday Theme live wallpaper" width="720">
</p>

<p align="center">
  <img src="media/demo-screenshot-preview.png" alt="Preview strip of Doomsday Theme live wallpaper stills — animated on device; not a screen recording" width="720">
</p>

*Preview images are stills from the live wallpaper. On your phone the wallpaper is animated.*

## What you get

| | APK only | APK + PC script |
|---|---|---|
| Live wallpaper (ring, fog, embers, lightning, flying cloak) | yes | yes |
| Doom-green system colors (Android 12+) | yes | yes |
| Dark theme + green Minimal icons | yes, with optional setup helper | automatic |
| D-O-O-M icon layout (4 Pixel pages) | no — needs a computer | yes |
| Root required | no | no |
| Internet permission | no | no |

Latest release: **v3.1** · APK ≈ **1.65 MiB** (1,733,486 bytes)

SHA-256:

```
5E6D161C8D431EEA963F6133356CF455501B184EA98087A7D8D9478FD1C800B4
```

## Compatibility

- **Wallpaper APK:** Android 8.1+ (API 27+), OpenGL ES 2.0
- **Green system palette:** Android 12+ (wallpaper-derived / Material You)
- **Full D-O-O-M layout:** Pixel Launcher + USB debugging + computer (Windows, macOS, or Linux)
- **Physically tested:** Pixel 10, Android 17
- **Other phones:** wallpaper and colors may work; launcher layout is skipped on non-Pixel launchers

Details: [docs/COMPATIBILITY.md](docs/COMPATIBILITY.md)

## Install — Option A: live wallpaper only (phone)

No computer needed.

1. Download [`DoomsdayTheme.apk`](https://github.com/siuee/doomsday-theme/releases/latest/download/DoomsdayTheme.apk) from [Releases](https://github.com/siuee/doomsday-theme/releases/latest).
2. Open the APK. Allow install from this source if asked. If Play Protect warns about an unknown app, review it, then choose **Install anyway** only if you trust this GitHub release. Keep Play Protect on afterward.
3. Open **Doomsday Theme** → set the live wallpaper for **Home and lock screen**.
4. On Android 12+, menus and Quick Settings pick up green from the wallpaper.
5. Optional dark theme + green Minimal icons: tap **Set up automatically** and enable **Doomsday setup helper** when prompted — or do it manually under Display / Wallpaper & style.

Full safety notes: [docs/INSTALLATION_SAFETY.md](docs/INSTALLATION_SAFETY.md)

## Install — Option B: full Pixel experience (phone + PC)

Adds four home-screen pages whose icons spell **D, O, O, M**. Resets Pixel Launcher layout (apps/data are not wiped).

1. On a computer, download `DoomsdayTheme.apk`, `doomsday_setup.py`, and `doomsday_setup.bat` into one folder from [Releases](https://github.com/siuee/doomsday-theme/releases/latest).
2. Install [Python 3.8+](https://www.python.org/downloads/) (Windows: tick **Add python.exe to PATH**).
3. On the phone: enable Developer options → **USB debugging**, plug in USB, allow the computer.
4. Windows: run `doomsday_setup.bat`. macOS/Linux: `python3 doomsday_setup.py`.
5. Type `YES` when asked to reset the home screen. Keep the phone unlocked. The script never enters your PIN.
6. Optional preview: `python3 doomsday_setup.py --dry-run`

Useful flags: `--grid 4x6`, `--no-layout`, `--serial ID`, `--yes`, `--undo`, `--dry-run`.

Step-by-step: [docs/guides/pixel-setup.md](docs/guides/pixel-setup.md)

## Permissions and privacy

- No `INTERNET` permission in the current manifest
- Optional accessibility helper only taps Settings during setup runs you start
- PC script uses USB debugging and can enable the helper temporarily for icon styling
- Details: [docs/PRIVACY.md](docs/PRIVACY.md) · [docs/PERMISSIONS.md](docs/PERMISSIONS.md) · [SECURITY.md](SECURITY.md)

## Troubleshooting

- **Install blocked / Play Protect:** use the official release, verify SHA-256, then Install anyway if you accept the risk
- **Accessibility switch greyed out (Android 13+):** App info → ⋮ → Allow restricted settings
- **Icons not green:** long-press home → Wallpaper & style → Icons → Minimal
- **Colors not green:** Wallpaper & style → Colors → Wallpaper colors → green swatch
- **ADB unauthorized / no device:** revoke USB debugging authorizations, replug, Allow again
- **Not Pixel Launcher:** wallpaper/colors still apply; layout step is skipped

More: [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md)

## Build from source

Needs Android SDK (build-tools 34, platform android-34), JDK, Python with Pillow/numpy.

```bash
bash build.sh        # creates dist/DoomsdayTheme.apk
```

`tools/make_cloak.py` rebuilds cloak assets from `assets/doom.jpg`.  
`tools/generate_media.py` regenerates README/website branding images from screenshots.

## Project layout

- `src/doom/live/DoomWallpaperService.java` — live wallpaper / shaders
- `src/doom/live/DoomSetupActivity.java` — setup UI
- `src/doom/live/DoomHelperService.java` — optional accessibility helper
- `src/doom/live/DoomLayoutProvider.java` — D-O-O-M layout for Pixel Launcher
- `doomsday_setup.py` / `.bat` — PC setup
- `website/` — official project site (GitHub Pages)
- `docs/growth/` — SEO / growth engineering notes

## Roadmap

- Broader device compatibility reports from the community
- Optional reduced-effects / battery-conscious wallpaper mode
- Published screen-recording demo when a device capture is available
- Release checksum attachments and CI validation

See [CHANGELOG.md](CHANGELOG.md) and [docs/growth/GROWTH_PLAN_90_DAY.md](docs/growth/GROWTH_PLAN_90_DAY.md).

## Contributing

Bug reports, compatibility notes, and documentation fixes are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) and [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

If Doomsday Theme made your home screen look the way you wanted, a GitHub star helps other people find it — no pressure, and never required.

## License and artwork

- **Code:** [MIT](LICENSE)
- **Artwork:** restricted — see [NOTICE.md](NOTICE.md). AI-generated fan imagery of a Doctor Doom-style character; depictions may still be subject to third-party rights.
- Unofficial fan project — not Marvel, not Disney, not an official *Avengers: Doomsday* product.
