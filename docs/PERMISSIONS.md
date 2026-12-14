# Permissions and component exposure

**Audit date:** 2026-12-14  
**Source of truth:** `AndroidManifest.xml` and Java sources in this repository.

## Declared dangerous / normal permissions

| Permission | Present? |
|---|---|
| `android.permission.INTERNET` | **No** |
| Storage / photos / contacts / SMS / location / camera | **No** |
| Any `<uses-permission>` entry | **None** |

## Required features

| Feature | Required | Why |
|---|---|---|
| `android.software.live_wallpaper` | yes | Core product |
| OpenGL ES 2.0 (`glEsVersion` 0x00020000) | yes | Wallpaper renderer |
| Touchscreen | no | Optional |

## Package visibility queries

The manifest `<queries>` block allows resolving:

- Launcher activities (to build D-O-O-M layout candidates)
- Dial / messaging / browser / camera intents (dock apps)
- `com.google.android.apps.wallpaper`
- `com.google.android.apps.nexuslauncher`

These queries do not grant network access.

## Components

### `DoomSetupActivity` (exported)

- Launcher entry point.
- Opens wallpaper picker; can prompt user to enable accessibility helper.
- Accepts optional intent extra `run` to continue a helper task when already enabled (used by PC setup).

### `DoomWallpaperService` (exported, `BIND_WALLPAPER`)

- System-bound live wallpaper service.
- Computes dark-theme-friendly WallpaperColors (Doom green).

### `DoomHelperService` (exported, `BIND_ACCESSIBILITY_SERVICE`)

- Bound only by the system accessibility framework.
- Capabilities from `res/xml/helper_config.xml`: retrieve window content, perform gestures, limited event types.
- Operationally gated by `running` flag inside `run(task)`.

### `DoomLayoutProvider` (exported ContentProvider, authority `doom.live.layout`)

- Used by Pixel Launcher via `settings secure launcher3.layout.provider`.
- `openFile` returns a temporary XML listing package/class placements.
- Other CRUD methods are no-ops.
- **Risk:** any app that can read the provider URI might learn which launchable apps were selected for the letter layout. That information is similar to what launcher-querying apps can already discover. Changing `exported` without an alternate Pixel integration path would break full setup.

## Optional vs required user actions

| Capability | Required for wallpaper? | Required for green icons? | Required for D-O-O-M layout? |
|---|---|---|---|
| Install APK | yes | yes | yes |
| Accessibility helper | no | optional (manual Settings alternative exists) | no (PC path can re-enable helper for icons) |
| USB debugging / PC script | no | no | **yes** |

## Claims you should not make

- “Completely secure because no Internet permission”
- “Cannot access anything on your phone” (accessibility + launcher layout contradict absolute wording)
- “Restores your exact previous home layout” (`--undo` resets to launcher defaults)
