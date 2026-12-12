# Doomsday Theme

An Android live wallpaper with a dark-green "Doctor Doom" look. Install the APK, tap one button, done.

![wallpaper](docs/wallpaper.png)

## What you get
- Live wallpaper at full phone resolution: a revolving Avengers-style ring with glowing green segments, drifting fog, wind-blown embers, a breathing glow, an occasional lightning flash and a cloak that lifts in the wind.
- A setup screen with a one-tap "Apply live wallpaper" button and a status line.
- A Doom-green palette hint: on Android 12 and newer, Wallpaper & style can recolor the system (and themed icons) from the wallpaper.
- Fits any screen size: phones, tablets, foldables and landscape.
- Rendered with OpenGL ES 2.0 at about 24 fps, so it stays light on battery and does not lag.

## Install
1. Download `DoomsdayTheme.apk` from the Releases page.
2. Open it. Allow "install from this source" if Android asks. Play Protect may warn because the app is not from the Play Store.
3. Open **Doomsday Theme**. It jumps straight to the wallpaper preview: tap **Set wallpaper** and choose Home and lock screen. That is all.
4. Android 12+ turns the system green by itself from the wallpaper. Optional: turn on dark theme and Themed icons (Wallpaper & style).

Requires Android 8.1 (API 27) or newer and OpenGL ES 2.0. Developed and tested on a Pixel.

## What apps cannot do
Android does not let an app rearrange your home screen, change the icon pack or replace system sounds. Those remain manual.

## Build from source
Needs the Android SDK (build-tools 34, platform android-34), a JDK and Python with Pillow/numpy.

```bash
bash build.sh        # creates dist/DoomsdayTheme.apk, signed with a local keystore
```
`tools/make_cloak.py` rebuilds the cloak mask and background plate from `assets/doom.jpg`.

## Layout
- `src/doom/live/DoomWallpaperService.java`: the live wallpaper and its fragment shader
- `src/doom/live/DoomSetupActivity.java`: the setup screen
- `assets/`: wallpaper image, cloak mask, background plate

## License
Code: MIT. Artwork: see [NOTICE.md](NOTICE.md).

## Troubleshooting
- **"Install blocked"**: allow installs from the app you opened the APK with (Settings > Apps > Special access > Install unknown apps).
- **Play Protect warning**: choose "Install anyway". The app is not on the Play Store.
- **Wallpaper preview is black**: close the preview, reopen Doomsday Theme and tap Apply live wallpaper again.
- **System colors did not turn green**: Wallpaper & style > Colors > Wallpaper colors, pick the green swatch.
