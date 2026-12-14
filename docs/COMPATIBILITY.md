# Compatibility matrix

**Last updated:** 2026-12-14

Categories:

- **Physically tested** — maintainer ran it on a real device
- **Expected** — should work based on API / launcher behavior, not verified here
- **Unsupported** — known not to provide the full experience
- **Not yet tested** — unknown

## Core requirements

| Capability | Minimum | Notes |
|---|---|---|
| Live wallpaper APK | Android 8.1 (API 27) | `build.sh` `--min-sdk-version 27` |
| OpenGL ES | 2.0 | Required feature |
| Green system colors from wallpaper | Android 12+ | Material You / WallpaperColors |
| Optional accessibility helper | Accessibility services available | Android 13+ may need “Allow restricted settings” |
| D-O-O-M home layout | Pixel Launcher + USB debugging + computer | Other launchers skip layout |

## Devices / platforms

| Device / platform | Wallpaper | Green colors (12+) | Minimal icons helper | D-O-O-M layout | Category |
|---|---|---|---|---|---|
| Google Pixel 10 / Android 17 | yes | yes | yes | yes | **Physically tested** (README) |
| Other Google Pixel phones with Pixel Launcher | expected | expected on 12+ | expected | expected | Expected |
| Android 8.1–11 (any OEM) | expected | no (no Material You) | varies | unsupported (needs Pixel Launcher path) | Expected / Unsupported mix |
| Samsung One UI launcher | expected | expected on 12+ | may differ | **unsupported** (script skips) | Expected / Unsupported |
| OnePlus / OxygenOS / ColorOS launchers | expected | expected on 12+ | may differ | **unsupported** | Expected / Unsupported |
| Third-party launchers (Nova, Lawnchair, etc.) | expected | expected on 12+ | launcher-dependent | **unsupported** via this script | Expected / Unsupported |
| iPhone / iOS | **unsupported** | n/a | n/a | n/a | Unsupported |
| Android TV / watches | **not targeted** | n/a | n/a | n/a | Unsupported |

## Performance notes

- Wallpaper targets ~24 fps while visible (`DoomWallpaperService` dirty rendering).
- v3.1 added a frozen-render watchdog; the GL view is not paused on visibility changes to avoid freeze races.
- Battery impact has **not** been formally benchmarked across devices. Do not claim “battery friendly” without measurements.
- Proposed (not implemented): reduced-effects mode, frame-rate controls, pause-when-not-visible options that preserve the freeze fix.

## How to report compatibility

Open a GitHub issue with the **Device compatibility** template. Include model, Android version, launcher, which features worked, and screenshots if possible. Do not include IMEI, phone number, or Google account email.
