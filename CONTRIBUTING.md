# Contributing

Thanks for helping improve Doomsday Theme.

## Ways to contribute

- Bug reports with device model, Android version, and steps
- Compatibility reports (what worked / what did not)
- Documentation fixes and clearer install wording
- Performance observations for the live wallpaper
- Code improvements with a focused pull request

## Before you start

1. Search existing issues
2. For security-sensitive reports, follow [SECURITY.md](SECURITY.md)
3. Keep the unofficial fan-project disclosure intact
4. Do not add Marvel/Disney logos, film footage, or official audio

## Development basics

- Java wallpaper sources live under `src/doom/live/`
- Build with `bash build.sh` (Android SDK build-tools 34 + platform 34)
- Setup tooling: `doomsday_setup.py` (Python 3.8+)
- Website: edit `website/_src/` then run `python website/build.py`
- Branding images: `python tools/generate_media.py`

## Pull requests

- Keep changes focused and explain why
- Do not commit keystores, APKs, or secrets
- Update docs when behavior changes
- Prefer screenshots for UI-facing changes

## Code of conduct

Participation is governed by [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
