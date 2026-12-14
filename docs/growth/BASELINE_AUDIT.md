# Doomsday Theme — Baseline Repository Audit

- **Audit date:** 2026-12-14
- **Repository:** https://github.com/siuee/doomsday-theme
- **Local branch at audit start:** `main` (clean working tree), then `feature/doomsday-growth-engine`
- **Method:** Direct inspection of source, manifests, scripts, release assets, and GitHub API (`gh` authenticated as `siuee`)
- **Rule:** Findings below are verified unless labelled Hypothesis

## 0. Snapshot metrics (verified 2026-12-14)

| Metric | Value | Evidence |
|---|---|---|
| Stars | 0 | `gh repo view` / API `stargazerCount` |
| Forks | 0 | API `forkCount` |
| Topics | none (`[]`) | API `topics` |
| Homepage URL | empty | API `homepage` null |
| GitHub Pages | not enabled | `GET /repos/.../pages` → 404 |
| Latest release | v3.1 “Doomsday Theme 3.1” (2026-12-13) | `gh release view v3.1` |
| Prior releases | v3.0, v2.0 | `gh release list` |
| APK asset size (v3.1) | 1,733,486 bytes (~1.65 MiB; README/marketing often say ~1.73 MB) | Release asset `size` + local `dist/DoomsdayTheme.apk` |
| APK download count (v3.1) | 1 | Release assets API |
| Setup script downloads (v3.1) | bat 0, py 0 | Release assets API |
| Local APK SHA-256 | `5E6D161C8D431EEA963F6133356CF455501B184EA98087A7D8D9478FD1C800B4` | `Get-FileHash` on `dist/DoomsdayTheme.apk` |
| License | MIT (code); artwork restricted | `LICENSE`, `NOTICE.md` |
| Description | “Doctor Doom dark-green live wallpaper for Android: revolving Avengers ring, fog, embers and a flying cloak” | API |
| Default branch | `main` | API |
| Extra remote branch | `docs/troubleshooting` | `git branch -a` |
| Traffic (14-day window) | 20 views / 4 uniques; 116 clones / 61 unique cloners | Traffic API (owner-accessible) |
| Top referrer | `github.com` (6 views / 1 unique) | Traffic popular referrers |
| CI workflows | none | No `.github/workflows` at audit start |
| Community docs | none (`SECURITY.md`, `CONTRIBUTING.md`, etc. missing) | Tree listing |

### Claim revalidation vs initial brief

| Brief claim | Verified? | Notes |
|---|---|---|
| Latest release v3.1 | Yes | |
| APK ~1.73 MB | Approximately | Exact size 1,733,486 bytes |
| Stars 0 / forks 0 | Yes | |
| Topics none | Yes | |
| GitHub Pages not enabled | Yes | |
| No project website linked | Yes | |
| MIT + artwork restrictions | Yes | |
| Tested on Pixel 10 / Android 17 | Stated in README only | Not independently re-tested in this audit |

## 1. Repository structure

**Current state:** Small, focused Android live-wallpaper project with optional PC setup tooling.

**Evidence:** Tracked tree includes `src/doom/live/*.java`, `AndroidManifest.xml`, `build.sh`, `doomsday_setup.py` / `.bat`, `assets/`, `res/`, `docs/wallpaper.png`, `docs/home.png`, `NOTICE.md`, `LICENSE`, `README.md`. Local `dist/` APK is gitignored.

**Severity:** Info

**Proposed solution:** Keep Android sources at repo root; isolate website under `website/`; put growth tooling under `tools/growth/`; put branding under `media/`.

**Expected user benefit:** Clearer navigation for end users vs contributors.

**Complexity:** Low

**Verification:** Directory listing after implementation.

## 2. README discoverability and conversion

**Current state:** Informative but installation-heavy above the fold. Product visuals exist but are not presented as a conversion-focused hero. Two install paths are documented (good), but download CTA is buried in prose.

**Evidence:** `README.md` opens with description + single wallpaper image, then a comparison table, then a long “Quick start” PC flow before APK-only Part 1.

**Severity:** High (first-time visitor conversion)

**Proposed solution:** Premium redesign: hero banner, immediate download CTA, website link, gallery, then installation paths.

**Expected user benefit:** Users understand the product and can download within seconds.

**Complexity:** Medium

**Verification:** Visual review + link checks.

## 3. GitHub SEO metadata

**Current state:** Useful description, but zero topics and no homepage. No social preview image configured in-repo.

**Evidence:** API `topics: []`, `homepage: null`, Pages 404.

**Severity:** High

**Proposed solution:** Set accurate topics; set homepage after Pages is live; add 1280×640 social preview asset; refine description slightly for clarity and unofficial disclosure.

**Expected user benefit:** Appears in topic feeds and share previews.

**Complexity:** Low (metadata) / Medium (preview art)

**Verification:** `gh api repos/siuee/doomsday-theme --jq .topics,.homepage`

## 4. Permissions and network surface

**Current state:** Manifest declares **no** `<uses-permission>` entries. Features: live wallpaper required, OpenGL ES 2.0 required, touchscreen optional. Package visibility `<queries>` for launcher, dial, https view, camera, messaging, Wallpaper app, Pixel Launcher.

**Evidence:** `AndroidManifest.xml`; ripgrep found no `uses-permission`; no HTTP client usage in Java sources beyond string mentions of “no internet permission”.

**Severity:** Positive finding (trust asset)

**Proposed solution:** Document clearly in SECURITY/PRIVACY/PERMISSIONS. Do not over-claim “complete security” solely from missing INTERNET permission.

**Expected user benefit:** Higher trust for sideloading.

**Complexity:** Low

**Verification:** Manifest diff + aapt dump if SDK available.

## 5. Exported components

**Current state:**

| Component | Exported | Notes |
|---|---|---|
| `DoomSetupActivity` | true | LAUNCHER activity (required) |
| `DoomWallpaperService` | true | Requires `BIND_WALLPAPER` (system) |
| `DoomHelperService` | true | Requires `BIND_ACCESSIBILITY_SERVICE` (system) |
| `DoomLayoutProvider` | true | Authority `doom.live.layout`; serves read-only layout XML of launchable apps |

**Evidence:** Manifest + `DoomLayoutProvider.openFile()` builds XML from installed launcher activities.

**Severity:** Medium (provider is world-readable by design for Pixel Launcher)

**Proposed solution:** Document threat model. Evaluate whether a signature/permission restriction is compatible with Pixel Launcher’s `launcher3.layout.provider` mechanism before changing; do not break layout integration. Prefer documentation + optional hardening only if tested.

**Expected user benefit:** Transparent risk communication; avoid broken Pixel setups.

**Complexity:** Medium–High for code changes; Low for docs

**Verification:** Pixel layout setup still works after any change; provider returns layout only.

## 6. Accessibility helper

**Current state:** Optional helper that taps Settings for dark theme and Minimal icons. Config retrieves window content and can perform gestures. `onAccessibilityEvent` is empty; work runs only when `run(task)` is invoked during an active setup. Description string in `strings.xml` mentions “Set up everything” while UI button says “Set up automatically” (copy mismatch).

**Evidence:** `DoomHelperService.java`, `helper_config.xml`, `strings.xml`, `DoomSetupActivity.java`.

**Severity:** Medium (user trust + copy inconsistency)

**Proposed solution:** Align description copy; document enable/disable paths; never silent-enable from the APK path (PC script currently can enable the service via `settings put secure enabled_accessibility_services` — see finding 7).

**Expected user benefit:** Clear consent model.

**Complexity:** Low–Medium

**Verification:** Manual accessibility toggle flow; string consistency check.

## 7. ADB / PC setup script

**Current state:** Solid UX overall: device selection safety for multiple devices, waits for unlock, never enters PIN, requires typing `YES` before launcher wipe (unless `--yes`), downloads platform-tools from Google URLs, supports `--undo` / `--no-layout` / `--serial`.

**Gaps / risks:**

1. No `--dry-run` mode.
2. `green_icons()` enables the accessibility service via ADB settings write (elevated automation beyond the in-app consent path).
3. Platform-tools zip is downloaded without checksum verification.
4. `--undo` restores launcher **default** layout via `pm clear`, not the user’s pre-Doomsday custom layout (README partially discloses this).
5. Backup JSON stores prior settings locally next to the script.

**Evidence:** `doomsday_setup.py` lines for `green_icons`, `do_setup`, `do_undo`, `find_adb`.

**Severity:** Medium–High (trust & safety messaging)

**Proposed solution:** Add `--dry-run`; document accessibility auto-enable during PC setup; clarify undo limitations; optionally verify platform-tools checksum when Google publishes one; keep YES confirmation default.

**Expected user benefit:** Fewer surprises; safer experimentation.

**Complexity:** Medium

**Verification:** Dry-run prints plan without `pm clear` / install; docs match behavior.

## 8. Build and signing

**Current state:** Custom `build.sh` uses aapt2/d8/zipalign/apksigner, minSdk 27, targetSdk 34, versionCode 4, versionName 3.1. Auto-generates `doom.keystore` with hardcoded store/key pass `doompass` if missing. Keystore files are gitignored. Local workspace: keystore absent at audit time.

**Evidence:** `build.sh`, `.gitignore` (`*.keystore`, `dist/*.apk`).

**Severity:** High for release integrity / key hygiene

**Proposed solution:** Document that committed build script passwords are for local/dev convenience only; release signing should use a privately held keystore with secrets outside git; publish SHA-256 of release APKs; do **not** silently rotate signing identity. Prefer env-based keystore path for future CI without committing secrets.

**Expected user benefit:** Users can verify APK integrity; upgrades remain installable.

**Complexity:** Medium

**Verification:** Checksums published; keystore never committed; `git check-ignore doom.keystore`.

## 9. Artwork and IP

**Current state:** Unofficial fan disclosure present. Artwork described as AI-generated Doctor Doom-style imagery, not MIT-covered. Character/marks belong to rights holders. No official audio.

**Evidence:** `NOTICE.md`, README License section.

**Severity:** High (distribution risk)

**Proposed solution:** Keep prominent unofficial disclosure on README, website, app strings where appropriate; flag assets for owner review before aggressive marketing; do not add Marvel/Disney logos, film key art, or “official” claims. Optional future rights-cleared alternate pack requires owner approval.

**Expected user benefit:** Honest positioning; reduced takedown surprise.

**Complexity:** Low (docs) / High (replacement art)

**Verification:** Disclosure present on all public surfaces.

## 10. Compatibility documentation

**Current state:** README states Android 8.1+ for APK; Pixel-centric full setup; “Tested on a Pixel 10 (Android 17). Other Pixels should work; other phones may differ.” No formal matrix.

**Evidence:** README; `build.sh --min-sdk-version 27`; setup script rejects SDK < 27.

**Severity:** Medium

**Proposed solution:** Compatibility matrix distinguishing physically tested / expected / unsupported / not tested.

**Expected user benefit:** Fewer failed installs and angry reports.

**Complexity:** Low for docs; High for multi-device testing

**Verification:** Matrix published; claims match tested rows only.

## 11. Visual assets

**Current state:** `docs/wallpaper.png` 535×1200; `docs/home.png` 540×1200; launcher icon 432×432; wallpaper thumb 270×606. No social preview, OG image, hero banner, or demo video in-repo. Parent scratch folder has additional preview GIFs/PNGs not in this git repo.

**Evidence:** Pillow size inspection; tree listing.

**Severity:** High for growth/shareability

**Proposed solution:** Create `media/` system from cleared app screenshots; optimize sizes; label any simulated preview clearly if no device recording is available.

**Expected user benefit:** Better README/website/social conversion.

**Complexity:** Medium

**Verification:** Assets exist at documented dimensions; README references them.

## 12. Website / SEO

**Current state:** No website. No sitemap, robots, structured data, or Search Console setup.

**Evidence:** Pages 404; no `website/` content at audit start.

**Severity:** High for Google/Bing/AI discovery

**Proposed solution:** Static site under `website/` for GitHub Pages (`https://siuee.github.io/doomsday-theme/`), technical SEO, privacy/security pages, download page with checksum.

**Expected user benefit:** Professional discovery surface beyond raw GitHub.

**Complexity:** High

**Verification:** Local/static build serves pages; sitemap lists indexable URLs; metadata unique per page.

## 13. Releases vs source

**Current state:** Tags `v2.0`, `v3.0`, `v3.1` exist as releases. Latest tagged commit on main includes freeze-fix for v3.1. Release notes are brief but accurate. No checksum files attached to releases. Setup scripts are attached as release assets (good).

**Evidence:** `gh release view`, `git log`.

**Severity:** Medium

**Proposed solution:** Attach SHA-256 sums; expand release notes template; CI validation for future releases (manual approval).

**Expected user benefit:** Integrity verification; clearer changelogs.

**Complexity:** Medium

**Verification:** Checksum file present on new releases; workflow dry-run succeeds.

## 14. Tests and automation

**Current state:** No automated tests for Java wallpaper, Python setup script, or docs/link health. No GitHub Actions.

**Evidence:** Tree / missing workflows.

**Severity:** Medium

**Proposed solution:** CI for Python syntax, markdown/link checks, website validation, optional Android build if SDK available in CI; growth metrics collector with careful token scopes.

**Expected user benefit:** Fewer broken installs/docs; maintainability.

**Complexity:** Medium–High

**Verification:** Workflow runs on PR; failures visible.

## 15. Growth / analytics readiness

**Current state:** Owner can read traffic API. No historical retention beyond GitHub’s ~14-day window. Clone count is high relative to views (possible automation/mirrors; do not treat as users).

**Evidence:** Traffic API snapshot.

**Severity:** Medium

**Proposed solution:** Daily metric collection to artifacts/branch; health score; weekly report. Never fabricate causation.

**Expected user benefit:** Owner can measure real adoption.

**Complexity:** Medium

**Verification:** Manual workflow_dispatch produces a report without leaking tokens.

## 16. Priority remediation order (from this audit)

1. Security/privacy/permissions documentation + accessibility/ADB disclosure fixes
2. GitHub topics/description + README conversion redesign + media
3. Website + technical SEO
4. Setup script dry-run + release checksum process
5. CI + growth analytics
6. Community templates + launch kit (owner posts only)

## 17. Items requiring owner approval (do not auto-execute)

- Merge to `main`
- Enable GitHub Pages / set public homepage URL after verify
- Publish new APK releases / rotate signing keys
- External posts (Reddit, XDA, Product Hunt, etc.)
- Artwork replacement or rights-sensitive marketing pushes
- Paid services
- Storing a long-lived traffic token as a secret (owner creates secret)

---

*End of baseline audit. Metrics are point-in-time for 2026-12-14.*
