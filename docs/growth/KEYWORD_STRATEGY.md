# Keyword Strategy: Doomsday Theme

- **Research date:** 2026-12-14
- **Channels:** GitHub (repo, topics, README), Google/Bing web search, image search, AI assistants
- **Status:** Planning document. Contains **no** search volumes, competition scores or keyword-difficulty numbers, because none were measured. Section 11 says how to measure them.

## 0. Evidence labels

| Label | Meaning |
|---|---|
| **PRODUCT FACT** | Verified in README, `NOTICE.md` or repo. Safe to claim |
| **OBSERVED** | Seen directly on 2026-12-14 (for example a GitHub API result). Point-in-time |
| **HYPOTHESIS** | Reasoned guess about intent or ranking. Needs testing |
| **NOT CHECKED** | I did not verify it. Do not treat as fact |

**Not checked in this pass:** Google/Bing SERPs, Google Trends, Play Store listings, image-search results, AI-assistant answers, and search volumes. Every "ranking potential" statement below is a HYPOTHESIS.

---

## 1. Product truth table (what keywords may honestly promise)

| Claim | Status | Source / guardrail |
|---|---|---|
| Live wallpaper with revolving Avengers-style ring, fog, embers, lightning, flying cloak | PRODUCT FACT | README feature table |
| APK works on Android 8.1+ | PRODUCT FACT | README Part 1 heading |
| Green system colours derived from the wallpaper on Android 12+ | PRODUCT FACT | README. Do not say "Android 8-11 gets green system colours" |
| Dark theme + green Minimal icons via in-app "Set up automatically" (accessibility helper) | PRODUCT FACT | README Part 1 step 4. Pixel "Wallpaper & style > Icons > Minimal" path |
| Full D-O-O-M home-screen layout (4 pages) | PRODUCT FACT, **conditional** | Needs a PC (Windows/macOS/Linux) + USB cable + USB debugging + **Pixel Launcher**. Other launchers skip the layout |
| No root needed | PRODUCT FACT | README (ADB script and accessibility helper; no root mentioned anywhere) |
| No internet permission | PRODUCT FACT (README claim) | Re-verify the manifest before featuring it |
| Tested on Pixel 10 / Android 17 | PRODUCT FACT, **narrow** | One device. Say "tested on", never "works on all Pixels/Android 17 phones" |
| Not on the Play Store; sideloaded APK; Play Protect may warn | PRODUCT FACT | README Part 1 step 1 |
| Unofficial fan project; not affiliated with Marvel/Disney | PRODUCT FACT | README, `NOTICE.md` |
| Code is MIT; artwork is not MIT | PRODUCT FACT | `NOTICE.md` |
| APK ~1.73 MB | PRODUCT FACT (baseline) | v3.1 release |
| Official Marvel sounds | **FALSE: not included** | README "What it cannot do" |
| Works on Samsung/OnePlus launchers (layout) | **FALSE** | Wallpaper and colours may apply; layout is skipped |
| Android 12+ "Material You" | Accurate only as: "Android recolours the system from the wallpaper" | Doomsday is not a Material You *app* |

### Naming/IP guardrails (HYPOTHESIS-level risk, treat seriously)
- "Doctor Doom" and "Avengers" are third-party marks. Use them nominatively and descriptively ("inspired by"), always with the unofficial disclaimer.
- The name "Doomsday" overlaps with the film *Avengers: Doomsday*. Wikipedia (retrieved 2026-12-14) lists the premiere as 2026-12-14 and US release as 2026-12-18. Verify with official sources. This may raise search interest (HYPOTHESIS) but also raises confusion and IP risk.
- Do **not** target keywords that imply official content: "official Marvel", "Avengers Doomsday official wallpaper", "MCU leaked", film key-art terms, or "free download Marvel movie".

---

## 2. Observed signals

### 2a. GitHub topic landscape (OBSERVED 2026-12-14, GitHub REST search `topic:<name>`)

| Topic | Repos | Fit for Doomsday |
|---|---:|---|
| `live-wallpaper` | 956 | **Core**, large and relevant |
| `android-live-wallpaper` | 7 | Small, exact; low effort |
| `android-wallpaper` | 12 | Small, exact |
| `live-wallpapers` | 29 | Optional variant |
| `wallpaper` / `wallpapers` | 4,364 / 1,200 | Broad; optional |
| `android-theme` | 39 | **Core**, small and precise (note: many hits are unrelated UI-theming libraries) |
| `material-you` | 1,371 | Relevant but crowded (mostly apps, not wallpapers) |
| `dynamic-color` | 50 | Optional, technical |
| `pixel-launcher` | 21 | Relevant (Pixel home-screen audience; many are Xposed modules) |
| `google-pixel` | 115 | Relevant |
| `pixel` | 1,418 | Broad |
| `android-customization` | 44 | Relevant and small |
| `customization` | 3,825 | Broad |
| `homescreen` | 93 | Relevant |
| `opengl-es` | 984 | Technical audience, small tag-relevance |
| `glsl` | 5,443 | Technical, broad |
| `doctor-doom` | 3 | **Niche, nearly empty**; exact |
| `supervillain` | 1 | Niche, exact (the one hit is an unrelated superhero API app) |
| `marvel` | 902 | Fandom reach, IP-adjacent |
| `avengers` | 228 | IP-adjacent. Use cautiously |
| `avengers-doomsday` | 10 | Time-sensitive; name/IP risk. See §7 |
| `doomsday` | 66 | Mixed meanings. Low value |
| `fan-project` | 568 | Honest labelling |
| `cinematic` | 273 | Descriptive |
| `adb` | 4,888 | Broad, dev-centric |
| `no-root` | 588 | Matches feature |
| `doctordoom` | 0 | Non-existent; do not use |

### 2b. GitHub repo-search signals (OBSERVED)
- Search "android live wallpaper doctor doom" returned **2 repos**: this repo and `srimukilan4-bit/Doomsday--clock` (countdown app/widget with a Doom to Iron Man theme).
- `topic:supervillain+android+theme` search returned 0 repos.
- Closest topic-rich neighbours: `Anthonyy232/Paperize` (13 topics incl. `live-wallpaper`, `material-you`), `wacko1805/Pixel-Wallpaper-app` (`google-pixel`, `wallpaper`, `apk`).

### 2c. Community venues (OBSERVED reachable only)
r/Kustom, r/AndroidThemes, r/wallpaperengine, r/Android, Steam Workshop all returned HTTP 200. **Thread contents and keyword usage there were NOT analysed.**

### 2d. NOT CHECKED
Google/Bing top-10 for any seed term; Bing Images/Google Images; Play Store results for "Doctor Doom wallpaper"; AI-assistant recommendations; Reddit demand threads.

---

## 3. Primary seed keywords

**Mapping legend:** `P:` website page path (the folders exist locally under `website/`, currently empty), `R:` README section, `T:` GitHub topic, `G:` tutorial/guide. "Intent" is a HYPOTHESIS.

| # | Keyword | Intent (hypothesis) | Evidence | Maps to | Honest-claim note |
|---|---|---|---|---|---|
| 1 | Doctor Doom live wallpaper | Fan wants an animated wallpaper | OBSERVED: only 2 GitHub repos match "android live wallpaper doctor doom" | P: `website/` home + `website/features`; R: top description; T: `doctor-doom`, `live-wallpaper` | Say "Android"; it's not iOS/desktop. State "unofficial" |
| 2 | Doctor Doom Android theme | Wants full system look | OBSERVED: `topic:doctor-doom` = 3 repos, none are Android themes | P: `website/pixel-setup`, `website/features`; R: Quick start; T: `doctor-doom`, `android-theme` | "Theme" = wallpaper + palette + icons + layout, as the README describes. Not a Substratum-style system theme |
| 3 | Doomsday Android theme | Brand-name / film-adjacent | OBSERVED: `topic:doomsday` = 66 mixed repos; `avengers-doomsday` = 10 | P: `website/about`; R: H1 "Doomsday Theme"; no topic needed | Brand term. Always pair with "Doctor Doom" to disambiguate from the film and the clock app |
| 4 | Android cinematic live wallpaper | Generic style search | HYPOTHESIS only; `topic:cinematic` = 273 (generic) | P: `website/features`, `website/screenshots`; R: opening paragraph | Accurate: fog, embers, lightning, revolving ring, flying cloak |
| 5 | Pixel live wallpaper | Pixel owners | OBSERVED: `google-pixel` 115 repos; Pixel-wallpaper app has ~271 stars | P: `website/compatibility`, `website/pixel-setup`; T: `google-pixel` | Tested on Pixel 10 only; wallpaper itself is Android 8.1+ |
| 6 | Android dark green theme | Colour-driven search | HYPOTHESIS | P: `website/screenshots`; R: "Doom-green system colours" | Green colours are Android 12+ and need the wallpaper's colours picked |
| 7 | Supervillain Android theme | Niche genre | OBSERVED: `topic:supervillain` = 1 repo | P: `website/about`; T: `supervillain` | Fine, but the product is Doctor Doom-specific; don't suggest a multi-villain pack |
| 8 | Android home-screen customization | Broad, high competition (HYPOTHESIS) | OBSERVED: `android-customization` 44, `homescreen` 93 | P: `website/guides`; T: `android-customization`, `homescreen` | Home-screen layout needs PC + Pixel Launcher |

## 4. Secondary keywords

| # | Keyword | Evidence | Maps to | Accuracy check |
|---|---|---|---|---|
| 1 | Google Pixel theme | `google-pixel` 115 repos (OBSERVED) | `website/pixel-setup`; T: `google-pixel` | Pixel-tested. Other phones "may differ" per README |
| 2 | Android 17 live wallpaper | HYPOTHESIS (new-OS searchers) | `website/compatibility`; R: "Tested on a Pixel 10 (Android 17)" | Say "tested on Android 17 (Pixel 10)". Not "certified for all" |
| 3 | Android Material You wallpaper | `material-you` 1,371 repos, crowded (OBSERVED) | `website/features` (palette section); T: `material-you` | Phrase: "Android recolours Settings and Quick Settings green from this wallpaper (Android 12+)" |
| 4 | Android green themed icons | HYPOTHESIS | `website/guides` (icons step); R: Part 1 step 4 | Uses Pixel's built-in "Minimal" icons plus green palette. It is **not** a standalone icon pack |
| 5 | Android animated wallpaper APK | HYPOTHESIS (users search "APK") | `website/download`; R: Part 1 | OK; it is a sideloaded APK. Link only to GitHub Releases and checksums |
| 6 | Pixel Launcher home-screen setup | `pixel-launcher` 21 repos (OBSERVED, mostly Xposed) | `website/pixel-setup`; G: "Set up the DOOM layout" | Layout supplied through `DoomLayoutProvider` for Pixel Launcher |
| 7 | Android superhero wallpaper | HYPOTHESIS | `website/screenshots` (secondary mention only) | **Mismatch risk**: Doom is a villain. Use "Marvel-inspired" only secondarily; don't make this a primary target |
| 8 | Open-source Android live wallpaper | `live-wallpaper` 956 repos (OBSERVED) | R: License section; T: `live-wallpaper`; `website/about` | Accurate for **code (MIT)**. Add "artwork is restricted" nearby to avoid mis-stating |
| 9 | Android wallpaper without root | `no-root` 588 repos (OBSERVED topic) | `website/installation`; T: `no-root` | True; mention that the layout step needs USB debugging, not root |
| 10 | DOOM home-screen layout | HYPOTHESIS; may be confused with the *DOOM* video game | `website/pixel-setup`; G: "DOOM layout" | Write "D-O-O-M layout (letters spelled with app icons)" to avoid gaming-intent traffic |

## 5. Long-tail how-to variants

The brief's long-tail list was not supplied to me, so these are **derived from README flows and real product features**. All intents are HYPOTHESES. Each is mapped to one canonical page, with the keyword used in the title/H1 and a FAQ-style question on the page.

| Long-tail query | Maps to | Fit |
|---|---|---|
| how to install Doctor Doom live wallpaper on Android | `website/installation`; R: Part 1 | APK, Android 8.1+, "install unknown apps" |
| how to set a live wallpaper from an APK on Pixel | `website/guides` | "Set wallpaper > Home and lock screen" |
| how to make Android green theme (Pixel) | `website/guides`; `website/features` | Android 12+ palette from wallpaper |
| how to change Android system colors to green from wallpaper | `website/guides` | Wallpaper & style > Colors > Wallpaper colors > green swatch (README troubleshooting) |
| how to turn on dark theme and Minimal icons automatically | `website/guides` | Accessibility helper flow |
| how to enable USB debugging on Pixel | `website/pixel-setup` | Build number ×7 + Developer options |
| how to spell a word with app icons on Android home screen | `website/pixel-setup` | The D-O-O-M layout, 4×6 grid |
| how to set up Pixel Launcher home screen with a script / ADB | `website/pixel-setup` | PC + Python 3.8+ |
| how to undo Doomsday home screen layout / reset layout | `website/troubleshooting` | `--undo` flag |
| Android "unauthorized" ADB device fix | `website/troubleshooting` | README troubleshooting; broader intent may exist, but keep it as supporting content |
| accessibility service greyed out Android 13 "restricted settings" | `website/troubleshooting` | README: "Allow restricted settings" step |
| Play Protect warning install anyway APK safe | `website/security`; `website/privacy` | Honest: not on Play, no internet permission (verify), accessibility helper explained |
| Android live wallpaper battery drain | `website/features` or `website/compatibility` | **Needs measured data before any claim** |
| why does my live wallpaper freeze Android | `website/changelog` | v3.1 fixed freezing with a watchdog (commit "Fix wallpaper freezing") |
| does Doomsday Theme work on Samsung / OnePlus | `website/compatibility` | Wallpaper and colours may apply; the layout is skipped (README) |
| does Doomsday Theme need root | `website/installation`; FAQ | No |
| is Doomsday Theme official Marvel | `website/about`; R: disclaimer | No, unofficial fan project |
| Doctor Doom wallpaper Android 17 Pixel 10 | `website/compatibility` | "Tested on" wording |
| open source Doctor Doom wallpaper source code | R: Build from source; `website/about` | MIT code; artwork restricted |

## 6. Keyword → asset map (summary)

| Asset | Primary targets | Secondary/long-tail |
|---|---|---|
| README H1 + first paragraph | Doctor Doom live wallpaper; Doomsday Android theme; Android cinematic live wallpaper | Pixel; Android 8.1+ |
| README "Quick start" | Doctor Doom Android theme; Pixel Launcher home-screen setup | USB debugging; DOOM layout |
| README "Part 1" | Android animated wallpaper APK; Android wallpaper without root | Play Protect; accessibility helper |
| README "Part 2" | DOOM home-screen layout; Android home-screen customization | ADB, undo |
| README "Troubleshooting" | long-tail fixes | restricted settings, unauthorized |
| README "License" / `NOTICE.md` | Open-source Android live wallpaper | unofficial/fan project |
| `website/` home | Doctor Doom live wallpaper; Doomsday Android theme | all primaries |
| `website/features` | Android cinematic live wallpaper; Material You wallpaper | ring, fog, embers, cloak |
| `website/screenshots` | Android dark green theme; Supervillain Android theme | image SEO (§9) |
| `website/installation`, `website/download` | Android animated wallpaper APK; wallpaper without root | checksum, Obtainium |
| `website/pixel-setup` | Pixel Launcher home-screen setup; Google Pixel theme; DOOM home-screen layout | ADB |
| `website/compatibility` | Pixel live wallpaper; Android 17 live wallpaper | Samsung/OnePlus |
| `website/guides` | Android home-screen customization; green icons | how-to long-tail |
| `website/troubleshooting` | long-tail fixes | |
| `website/privacy`, `website/security` | trust queries | Play Protect |
| `website/changelog` | release/version queries | freezing fix |
| `website/about` | brand + disclaimer | open source, MIT |

## 7. GitHub-specific plan

### 7a. Topics (max 20 per repo; lowercase, hyphenated)
Recommended set (14), **in priority order**:

`live-wallpaper`, `android-live-wallpaper`, `android-theme`, `android`, `doctor-doom`, `material-you`, `google-pixel`, `pixel-launcher`, `android-customization`, `homescreen`, `opengl-es`, `supervillain`, `fan-project`, `marvel`

Optional add-ons (choose after review): `no-root`, `adb`, `dynamic-color`, `cinematic`, `android-wallpaper`.

**Do not add** unless you accept the risk:
- `avengers-doomsday` (10 repos, film-bound, tag implies relationship to the film); `avengers` (IP-adjacent). Use at most one Marvel-family tag (`marvel`) and keep the unofficial disclaimer.
- `doomsday` (66 repos, mixed meanings), `doctordoom` (0 repos), `theme` (19,226 repos, no signal).

Rationale: the broad topics (`live-wallpaper` 956, `material-you` 1,371) provide topical grouping, and the small exact ones (`doctor-doom` 3, `android-live-wallpaper` 7, `supervillain` 1, `pixel-launcher` 21) provide easy first-page presence in those topic feeds. Topic-page ranking is OBSERVED to be by relevance/stars; with 0 stars, small topics are where a new repo can appear (HYPOTHESIS).

### 7b. Description (≤350 chars; current: "Doctor Doom dark-green live wallpaper for Android: revolving Avengers ring, fog, embers and a flying cloak")
Suggested (HYPOTHESIS, test-and-compare): "Unofficial Doctor Doom dark-green live wallpaper and Pixel theme for Android 8.1+: revolving ring, fog, embers, flying cloak, Material You green palette. No root. Optional D-O-O-M home layout via ADB."

### 7c. Homepage and release page
- Set the Homepage field once a `website/` page is live (GitHub Pages) or until then to the latest-release page.
- Release title pattern: `v3.x: <headline>` with a plain "Android 8.1+ · no root · unofficial" line, APK size, SHA-256, compatibility note, and known issues. Use "live wallpaper" and "Pixel" naturally in the first lines.

### 7d. README first 150 words (HYPOTHESIS: what search snippets and AI assistants will quote)
Lead with one factual sentence: "Doomsday Theme is an unofficial, open-source Doctor Doom-inspired live wallpaper and Pixel customization pack for Android 8.1+…", followed by the "APK only vs APK + PC script" table, which already exists.

### 7e. Repository hygiene for discovery
Social preview image (1280×640, original art); alt text on all images; a `CITATION`-style "About" paragraph; Discussions on; `website/` published via GitHub Pages; consistent name "Doomsday Theme" everywhere.

## 8. Google / Bing plan (all HYPOTHESES until measured)

1. **Title tag pattern (≤ ~60 chars):** `Doctor Doom Live Wallpaper for Android (Pixel) | Doomsday Theme`.
2. **One page per intent:** don't cram all seeds into the home page. Home = brand + primaries. `pixel-setup` = DOOM layout. `compatibility` = Android versions/devices. `troubleshooting` = error-string queries.
3. **Long-tail error strings** (unauthorized, restricted settings, Play Protect) usually have low competition (HYPOTHESIS). They bring qualified users but are not "theme" intent. Keep them as supporting pages, not as the primary promise.
4. **Structured data (HYPOTHESIS benefit):** `SoftwareApplication` JSON-LD on `website/download` (name, operatingSystem "Android 8.1+", applicationCategory "PersonalizationApplication", offers price 0, license URL). Use HowTo markup only where Google still supports it; verify current docs.
5. **Submit** sitemap to Google Search Console and Bing Webmaster Tools; verify `github.io` or a custom domain. Bing also feeds some AI assistants (HYPOTHESIS). Keep an eye on Bing Webmaster's data.
6. **Internal links:** every guide links back to download and compatibility.
7. **Avoid thin duplicate pages** that differ only by keyword.

## 9. Image search plan
- File names: `doctor-doom-live-wallpaper-android-ring.png`, `doomsday-theme-pixel-home-screen-doom-layout.png`, `doomsday-theme-green-material-you-quick-settings.png`.
- Alt text states what's visible, plus one natural keyword. Example: "Pixel home screen with app icons arranged to spell the letter D on a dark-green Doctor Doom live wallpaper".
- Provide the existing `docs/wallpaper.png` and `docs/home.png` at fixed URLs. Add: lock-screen shot, Quick Settings green palette shot, a 4-page layout strip (D, O, O, M), and a short looping preview.
- Use original screenshots only. The wallpaper art is restricted and AI-generated, so reuse by others needs permission. Mark the license next to the gallery.
- Caption each image with the device/Android version it was captured on (currently Pixel 10 / Android 17).

## 10. AI-assistant plan (HYPOTHESES. No assistant behaviour was tested)
1. **Plain, quotable facts** near the top of README and `website/about`:
   - "Doomsday Theme is an unofficial, open-source (MIT code) Doctor Doom-inspired live wallpaper and customization pack for Android."
   - "The APK works alone on Android 8.1+. The D-O-O-M home-screen layout requires a computer, USB debugging and the Pixel Launcher."
   - "No root. Not affiliated with Marvel or Disney."
2. **FAQ block** using exact question phrasing from §5 (does it need root? is it official? does it work on Samsung?).
3. **Consistent entity naming:** "Doomsday Theme" (never "Doomsday" alone), "Doctor Doom", "Pixel Launcher".
4. **Comparison-safe content:** explain what it is *not* (not a launcher, not an icon pack, not on Play Store), so assistants don't mis-categorise.
5. **Optional machine-readable summary file** (for example `llms.txt` at the site root). Support is not established. Treat as a low-cost experiment.
6. **Freshness:** put "Last updated" and version on `website/download` and `website/changelog`.
7. **Do not** seed misleading Q&A, fake reviews or spam threads. Participate honestly where people ask (§12).

## 11. Measurement plan (replace hypotheses with data)

| Signal | Tool | Cadence |
|---|---|---|
| Queries and impressions/clicks for each page | Google Search Console; Bing Webmaster Tools | weekly after launch |
| GitHub referrers and views | repo Insights > Traffic (retains 14 days only; export weekly) | weekly |
| Downloads per release asset | GitHub Releases API (`download_count`) | per release |
| Topic-page presence | Manual check of `github.com/topics/<topic>` and GitHub search for each seed | monthly |
| SERP presence for each primary and long-tail term | Manual incognito checks in Google and Bing, recorded in a dated table | monthly |
| Image-search presence | Google Images/Bing Images checks for 5 image-keyword queries | monthly |
| AI-assistant mentions | Ask 3-4 assistants the §5 questions; log whether Doomsday Theme appears and what they say | monthly |
| Search volume and difficulty | Google Keyword Planner / Trends, Bing keyword tool. **Only record numbers actually seen** | one-off, then quarterly |

**Template for the first SERP check log (fill in, do not pre-fill):**

| Date | Engine | Query | Doomsday appears? (Y/N, position) | Top-3 domains | Notes |
|---|---|---|---|---|---|
| | | | | | |

## 12. Community and distribution (support keyword work, honest participation only)
- Share where relevant and allowed: r/AndroidThemes, r/Kustom, r/pixel_phones-style subreddits (check each subreddit's self-promotion rules; contents not analysed). Lead with a "setup" screenshot post, not a link dump.
- Disclose it is your project, unofficial, with restricted artwork.
- Add an Obtainium link (Lawnchair README shows this pattern). IzzyOnDroid/F-Droid: **check the current inclusion rules against the restricted artwork before applying (HYPOTHESIS: may not qualify)**.
- Timing: the film window (2026-12-14 premiere, 2026-12-18 US release per Wikipedia) is a possible attention peak (HYPOTHESIS). If you ride it, keep claims factual, no film assets.

## 13. Keywords to avoid or qualify

| Keyword/phrase | Why |
|---|---|
| "official Doctor Doom / Marvel / Avengers wallpaper/theme" | False; IP risk |
| "Avengers Doomsday wallpaper free download" | Targets film-asset seekers; mismatched intent; IP-adjacent |
| "Android theme for all phones", "works on every Android" | Only the wallpaper is Android 8.1+; layout is Pixel Launcher only; one test device |
| "Play Store", "Google Play" | Not listed there |
| "root", "Magisk", "Xposed" | Not required and not used; avoid attracting that audience |
| "Android icon pack" | It uses Pixel's built-in Minimal icons, not its own pack |
| "Material You theme engine" | It is wallpaper-driven system colouring, not a theming engine |
| "DOOM game", "DOOM wallpaper (game)" | Wrong intent (id Software). Use "D-O-O-M layout" |
| "superhero wallpaper" as primary | Doom is a villain. Secondary only |
| "safe / virus-free" absolute claims | Say what is verifiable: open source, no internet permission (verify), checksums |
| "battery friendly" | Not measured. Do not claim without data |

## 14. Prioritised next steps

1. **P0:** Add topics from §7a; set the description from §7b; add alt text to README images.
2. **P0:** Add the top-of-README fact block from §7d and the unofficial disclaimer near the top.
3. **P1:** Populate `website/` pages in the order: home, `installation`, `pixel-setup`, `compatibility`, `troubleshooting`, `guides`, `screenshots`, `features`, `download`, `changelog`, `privacy`, `security`, `about`.
4. **P1:** Verify Google/Bing SERPs and Play Store results for the 8 primary seeds. Record them in the §11 log.
5. **P1:** Search Console and Bing Webmaster setup; sitemap submission.
6. **P2:** Obtainium link; check FOSS-store eligibility; AI-assistant spot checks.
7. **P2:** Measure battery use properly before using any battery or performance wording.

## 15. Sources (accessed 2026-12-14)
- Product facts: https://github.com/siuee/doomsday-theme (README, `NOTICE.md`)
- GitHub REST API search/topic counts: https://api.github.com/search/repositories?q=topic:<name> (documentation: https://docs.github.com/en/rest/search/search)
- GitHub topics documentation: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/classifying-your-repository-with-topics
- Topic pages checked reachable: https://github.com/topics/doctor-doom · https://github.com/topics/supervillain · https://github.com/topics/material-you · https://github.com/topics/android-theme · https://github.com/topics/pixel-launcher · https://github.com/topics/klwp
- Neighbour repos: https://github.com/Anthonyy232/Paperize · https://github.com/wacko1805/Pixel-Wallpaper-app · https://github.com/srimukilan4-bit/Doomsday--clock · https://github.com/LawnchairLauncher/lawnchair
- Android docs: https://developer.android.com/reference/android/service/wallpaper/WallpaperService · https://developer.android.com/develop/ui/views/theming/dynamic-colors · https://m3.material.io/styles/color/dynamic/user-generated-source
- Communities (reachability only): https://www.reddit.com/r/AndroidThemes/ · https://www.reddit.com/r/Kustom/ · https://www.reddit.com/r/wallpaperengine/ · https://www.reddit.com/r/Android/
- Distribution channels: https://obtainium.imranr.dev/ · https://apt.izzysoft.de/fdroid/ · https://f-droid.org/
- Film context: https://en.wikipedia.org/wiki/Avengers:_Doomsday
