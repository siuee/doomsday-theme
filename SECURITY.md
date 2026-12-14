# Security Policy

## Supported versions

| Version | Supported |
|---|---|
| 3.1 (latest release) | Yes |
| 3.0 | Security fixes only via upgrade to latest |
| < 3.0 | Please upgrade |

Report issues against the latest release whenever possible.

## What this app can and cannot do

Doomsday Theme is a sideloaded Android personalization app. Understanding the trust boundaries matters more than marketing claims.

**Verified from source (see also `docs/PERMISSIONS.md`):**

- The APK does **not** declare an `INTERNET` permission in `AndroidManifest.xml`.
- Absence of `INTERNET` reduces remote exfiltration risk from this package, but it is **not** a complete security guarantee (local abuse, accessibility misuse, or future builds could change the surface).
- Optional accessibility helper can read on-screen UI and perform gestures **only while an explicit setup run is active** in current source.
- Optional PC setup uses USB debugging (`adb`) and can reset the Pixel Launcher home layout.
- The layout content provider (`doom.live.layout`) is exported so Pixel Launcher can read a generated default layout.

## Reporting a vulnerability

Please do **not** open a public issue for security-sensitive reports.

Email the maintainer via GitHub: open a private security advisory on https://github.com/siuee/doomsday-theme/security/advisories/new if available, or contact the repository owner `@siuee` through GitHub.

Include:

- Affected version / APK SHA-256 if known
- Device / Android version
- Steps to reproduce
- Impact assessment

We aim to acknowledge reports within 7 days. Fix timelines depend on severity and whether a coordinated disclosure window is needed.

## Installation trust checklist (users)

1. Download only from the official GitHub Releases page: https://github.com/siuee/doomsday-theme/releases
2. Prefer verifying the APK SHA-256 published in release notes / `docs/INSTALLATION_SAFETY.md`
3. Inspect source at the matching git tag before installing if you can
4. Do not disable Play Protect permanently; if Play Protect warns about an unknown developer, that is expected for sideloaded apps — review the warning, then decide
5. Enable the accessibility helper only if you want automated Settings taps; disable it afterward
6. Revoke USB debugging authorizations after PC setup if you no longer need them

## Signing

Release APKs are signed with a maintainer-held keystore. The local `build.sh` can generate a **development** keystore with a well-known password for convenience; that password must **not** be treated as production secret material. Never commit `*.keystore` / `*.jks` files.

If signing identity must change, that requires an explicit owner decision because Android upgrades will not replace an app signed with a different key.

## Scope exclusions

Out of scope unless they demonstrate a real vulnerability in this project:

- Generic Android sideloading risks
- User-enabled USB debugging on an untrusted computer
- Marvel/Disney trademark complaints (see `NOTICE.md`) — those are rights issues, not product CVEs
