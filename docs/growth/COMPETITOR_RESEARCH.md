# Competitor & Adjacent-Project Research: Doomsday Theme

- **Research date:** 2026-12-14
- **Researcher note:** Public-data research only. GitHub metrics were read from the GitHub REST API (`api.github.com`) on 2026-12-14. Figures that change daily are labelled "observed 2026-12-14". Nothing below is estimated unless it says "approx." or "not verified".
- **Scope:** These are *adjacent* projects to learn from. Most are not direct competitors. No direct open-source competitor for "Doctor Doom Android theme" was found on GitHub (see §9).

## 0. Verified baseline: Doomsday Theme

| Item | Value (observed 2026-12-14) |
|---|---|
| Repo | https://github.com/siuee/doomsday-theme (created 2026-12-12) |
| Stars / forks | 0 / 0 |
| Topics | none |
| Homepage field | empty |
| Description | "Doctor Doom dark-green live wallpaper for Android: revolving Avengers ring, fog, embers and a flying cloak" |
| Latest release | v3.1, `DoomsdayTheme.apk` ~1.73 MB |
| License | Code MIT; artwork restricted (`NOTICE.md`: AI-generated fan art, not covered by MIT, removal on rights-holder request) |
| Tested | Pixel 10, Android 17 (README claim; one device) |
| Works on | APK wallpaper: Android 8.1+. Green system colours: Android 12+. Full D-O-O-M layout: Pixel Launcher + PC + USB debugging (ADB). No root. No internet permission (README claim). Unofficial fan project. |
| Existing README assets | `docs/wallpaper.png`, `docs/home.png` (static images only) |
| Local scaffolding | `website/` has empty folders: about, changelog, compatibility, download, features, guides, installation, pixel-setup, privacy, screenshots, security, troubleshooting |

**Unique selling points (from README):** a character-driven cinematic theme bundle, not a generic wallpaper pack. It combines a live wallpaper (ring, fog, embers, lightning, cloak), a Material You green palette, green Minimal icons, and an automated ADB "spell D-O-O-M across 4 home-screen pages" layout.

---

## 1. Comparison overview

| Project | Type | Stars* | Forks* | Topics on GitHub | License (API) | Homepage | Relevance |
|---|---|---|---|---|---|---|---|
| muzei/muzei | Live wallpaper platform | 4,981 | 949 | none | Apache-2.0 | muzei.co | Brand/hero-image and API-ecosystem patterns |
| LawnchairLauncher/lawnchair | Launcher | 14,175 | 1,902 | android, app, hacktoberfest, java, kotlin, launcher, launcher3 | NOASSERTION (as returned by API) | lawnchair.app | Distribution badges, community, Material You, Pixel-launcher audience |
| Reborn-Android-Live-Wallpapers/RE-Android-Live-Wallpapers | GL/Vulkan wallpaper collection | 91 | not recorded | android, glsl, live-wallpaper, opengl, opengles, vulkan, wallpaper-app | Apache-2.0 | none | Closest tech-type peer; README structure |
| dimitris-nik/ShaderWallpaper | Shader wallpaper app | 67 | 5 | none | none shown | none | Screenshot grid; battery honesty; missing-topics lesson |
| gwhiteside/abstract-art | Classic live wallpaper | 66 | 24 | none | GPL-3.0 | none | Personality-led README; in-README changelog |
| PavelDoGreat/Unity-Android-Live-Wallpaper | Unity-as-wallpaper library | 257 | 63 | livewallpaper, unity | not checked | none | Honest-limitations README; dev audience |
| Anthonyy232/Paperize | Wallpaper changer (Material You) | 1,309 | 80 | 13 topics incl. live-wallpaper, material-you, wallpaper | GPL-3.0 | GitHub Pages site | Best-practice discoverability model |
| Arcticons-Team/Arcticons | Icon pack | 1,674 | 486 | android, f-droid, fdroid, icon, icon-pack, iconpack, minimal, theming, vectors | GPL-3.0 | arcticons.com | Icon theming; docs/community patterns |
| jahirfiquitiva/Kuper, Blueprint | KLWP/KWGT/icon dashboards | 250 / 953 | not recorded | include klwp, kustom, kwgt, muzei, icon-pack | NOASSERTION | none | KLWP asset-pack ecosystem |
| Wallpaper Engine ecosystem (Steam; OSS: lively, linux-wallpaperengine) | Desktop live wallpaper | lively 20,459; linux-wallpaperengine 4,790 | not recorded | wallpaper-engine and others | GPL-3.0 | n/a | Community/Workshop patterns |
| srimukilan4-bit/Doomsday--clock | Adjacent "Doomsday" Android app | 0 | not recorded | none | none shown | none | Name-collision risk; same Doom theme niche |

\*Stars/forks: GitHub REST API, observed 2026-12-14. Star counts change daily. "not recorded" means I did not fetch that field.

---

## 2. muzei/muzei: Muzei

- **Description:** "Muzei Live Wallpaper for Android". README tagline: "A living museum for your Android home screen." It refreshes the wallpaper daily with art and blurs/dims it so icons and widgets stay readable. It also has an API for third-party wallpaper sources.
- **Topics:** none observed.
- **README / homepage patterns:** Very short README: tagline, 2-3 sentences of benefits, a Google Play badge, a link to the API docs and an example source repo. Homepage is muzei.co, with API docs at api.muzei.co. The README is written around an emotional benefit ("living museum"), not a feature list.
- **Screenshot strategy:** One right-aligned hero image (hosted off-repo at api.muzei.co). No gallery in the README body as fetched.
- **Install process:** Google Play (badge). Source builds are for developers.
- **Community:** Third-party "sources" via the Muzei API form an ecosystem. Muzei is also a listed integration target in icon-pack and KLWP dashboard libraries (`muzei` topic appears on Kuper, Blueprint and candybar). Other community channels were not verified.
- **Release strategy:** GitHub releases are tagged as API library versions (latest `api3.4.2`, 2024-06-16). The app itself ships via Play. The repo was still receiving pushes on 2026-11-28.
- **Discoverability lessons:**
  - A one-line emotional tagline plus one strong image works even with a tiny README.
  - Platform thinking (an API) creates inbound links and integrations.
  - Having no GitHub topics is not fatal at this age and size, but it costs a free discovery channel. A new repo has no such head start.
- **Differentiation for Doomsday Theme:** Muzei changes content. Doomsday is a fixed, authored cinematic scene, a mood-first "character theme" that is a complete look rather than a rotating gallery. Do not copy the "museum" metaphor. Use an original tagline.

## 3. LawnchairLauncher/lawnchair: Lawnchair

- **Description:** "No clever tagline needed." README: "free, open-source home app for Android" based on Launcher3, porting Pixel Launcher features and adding customization. Currently documents Lawnchair 16 (based on Android 16 Launcher3).
- **Topics:** android, app, hacktoberfest, java, kotlin, launcher, launcher3.
- **README / homepage patterns:** Badge rail first (CI builds, Crowdin translations, OpenCollective, Telegram, Discord, GitHub downloads, Play installs), then a light/dark `<picture>` device-frame image with descriptive alt text, a short definition, a feature bullet list (Material 3 Expressive theming, icon packs, fonts, colour settings), then a **Download** row of store badges. Homepage: lawnchair.app.
- **Screenshot strategy:** One device-frame hero in day and night themes, with a descriptive alt text that includes "Material You dynamic color".
- **Install process:** Google Play, IzzyOnDroid, Obtainium (one-tap redirect), GitHub releases. Multiple channels, one row of badges.
- **Community:** Discord, Telegram, Crowdin localisation, OpenCollective funding, hacktoberfest topic.
- **Release strategy:** Frequent pre-releases and a rolling `nightly` tag (nightly 2026-12-13; `v15.0.0-beta3.0` 2026-04-18). Beta versions are labelled as pre-releases.
- **Discoverability lessons:**
  - Obtainium and IzzyOnDroid badges target the FOSS-Android crowd. Obtainium installs straight from GitHub releases, so it fits a GitHub-only APK.
  - Alt text with real keywords ("Material You dynamic color") helps image and AI retrieval.
  - Matching topics to its technical neighbours (launcher3, kotlin) put it in related topic feeds.
- **Differentiation for Doomsday Theme:** Lawnchair is infrastructure and a daily driver. Doomsday is a no-launcher-replacement, wallpaper-and-style bundle that works with the stock Pixel Launcher. Explicitly position it as "works with your Pixel Launcher, no launcher swap". Do not use Lawnchair's phrases or logo. Pixel Launcher/Launcher3 users are an adjacent audience.

## 4. Wallpaper-collection and shader repos

### 4a. Reborn-Android-Live-Wallpapers/RE-Android-Live-Wallpapers
- **Description:** Ports classic AOSP/MediaTek live wallpapers from RenderScript to OpenGL ES 3.x and Vulkan so they run on modern Android. 37 wallpapers per its README table.
- **Topics:** android, glsl, live-wallpaper, opengl, opengles, vulkan, wallpaper-app.
- **README patterns:** Centred icon and title, shield badges (stars, licence, Android 7.0+, wallpaper count, downloads), a quick-nav link row, an English README (`README-en.md`), a per-wallpaper table (type, Vulkan support, description), several install methods, FAQ, permissions explanation, performance reference. README is mainly Chinese with an English variant.
- **Screenshot strategy:** Not checked in detail. A separate repo (`RE-Android-Live-Wallpapers-site`, topics webgl, website) holds browser-based WebGL previews. That is a useful pattern: preview without installing.
- **Install:** GitHub Releases and ApkPure; "install unknown apps" instructions; three ways to open the wallpaper picker, noting that some Chinese OEM systems block certain paths.
- **Community / releases:** Tagged releases (v1.9.1 on 2026-12-12) plus a `nightly` pre-release; separate archive repo for old history.
- **Lessons:** A "Permissions explained" section and a "which wallpapers/features" table build trust. A web preview lowers install friction. Per-device caveats are honest and useful.
- **Differentiation:** It is a utility collection of ported classics. Doomsday is a single, authored, character-driven scene with a whole-phone styling workflow.

### 4b. dimitris-nik/ShaderWallpaper
- **Description:** Android live wallpaper app with shader graphics (Shadertoy-based), a gallery, an editor and colour customisation.
- **Topics:** none (despite a decent README, 67 stars, created 2026-03-02, last push 2026-03-04). **Lesson: no topics, no homepage, no licence shown → poor discoverability.**
- **README patterns:** Big screenshot table (home vs lock variants, 4 columns), features list, a "Performance & Battery" section with a `resource_intensive` tag, credits to Shadertoy authors, a candid "first app" disclaimer.
- **Install:** Release v1.0 link.
- **Lessons:** A battery/performance section is expected for GL wallpapers. Attribute sources clearly. The home/lock screenshot pairing is a good, repeatable layout.
- **Differentiation:** Doomsday has a fixed theme with a unifying character, not a shader marketplace.

### 4c. gwhiteside/abstract-art
- **Description:** "Android live wallpaper implementing hundreds of psychedelic abstract animated backgrounds" (Earthbound-inspired visuals).
- **Topics:** none. GPL-3.0. 66 stars, created 2012, last push 2020.
- **README patterns:** Humour-led marketing copy, plain-language "Instructions", in-README changelog.
- **Lessons:** Personality in the pitch gets remembered, and plain 1-2-3 instructions work. Doomsday can use the same tone shift: cinematic, short, no fluff.

### 4d. PavelDoGreat/Unity-Android-Live-Wallpaper
- **Description:** "Run your Unity game as live wallpaper on Android"; dev library.
- **Topics:** livewallpaper, unity. 257 stars, 63 forks; last push 2020-09-30.
- **README patterns:** Pitch plus screenshots, then an **honest known-bugs list** (crashes, fullscreen issues on some launchers), then usage steps; note on Samsung devices needing Google's Wallpapers app.
- **Lessons:** Honest limitation lists build credibility and attract contributors. Launcher compatibility is a recurring live-wallpaper pain point (the same kind of caveat Doomsday already makes for non-Pixel launchers).
- **Differentiation:** End-user theme versus developer integration.

*(Also seen in search, not analysed in depth: `thelumiereguy/ShaderShowcaseApp` ~281 stars; `markusfisch/WaveLinesWallpaper` ~127 stars, MIT.)*

---

## 5. Wallpaper Engine community patterns (high-level)

*Pattern-level analysis. No product metrics claimed.*
- **Source:** Wallpaper Engine is a Steam product (https://store.steampowered.com/app/431960/Wallpaper_Engine/) with a Steam Workshop (https://steamcommunity.com/app/431960/workshop/) and a subreddit (r/wallpaperengine).
- **Patterns:**
  1. **Discovery happens by tags and categories in the Workshop** (genre, resolution, type, rating). Authors win through clear titles, strong preview GIFs/thumbnails, and tags.
  2. **Preview-first.** Everything is previewed as motion before install. Static screenshots are the weakest asset for a live wallpaper.
  3. **Fandom/IP-themed content is a huge share of the catalogue.** Characters and movies drive search. Rights ambiguity is also real, so enforcement risk exists.
  4. **Performance disclosure matters.** Users compare CPU/GPU cost.
  5. **Open-source players mirror the model on other platforms:** `lively-community/lively` (20,459 stars, Windows), `Almamu/linux-wallpaperengine` (4,790), `catsout/wallpaper-engine-kde-plugin` (2,687). Their topics usually include `wallpaper-engine`, `live-wallpaper`, `wallpaper-app`.
- **Lesson for Doomsday:** Add an MP4/GIF preview at the top of the README and the website, tag with fandom + format terms, and publish a battery/performance note.
- **Differentiation:** Mobile, offline, no account, no store, and bundled with system theming.

## 6. KLWP / Kustom and Android personalization patterns

- **Source:** KLWP (Kustom Live Wallpaper): https://kustom.rocks/, docs https://help.kustom.rocks/, Play listing https://play.google.com/store/apps/details?id=org.kustom.wallpaper, community r/Kustom, r/AndroidThemes (both returned HTTP 200 on 2026-12-14; content not analysed).
- **Observed on GitHub (2026-12-14):** `topic:klwp` = 8 repos, `topic:kwgt` = 25, `topic:kustom` = 24. Examples: `jahirfiquitiva/Kuper` (~250 stars), `briankrd/MonetPS` (topics include material-you, android-12, live-wallpaper), `YakkaSTDs/SchwiDolaTheme` ("A theme for KWGT and KLWP"; topic `setup`).
- **Patterns:**
  1. A "theme" is a **bundle**: wallpaper + widgets + icon pack + launcher config. Posts share the *full setup recipe* (launcher, icon pack, wallpaper, widget app, fonts), usually with screenshots.
  2. Setup walk-throughs and "how to apply" steps are the main content, not features.
  3. Templates and dashboards (Kuper, Blueprint) standardise distribution of preset packs.
  4. Niche-fandom themes (for example `EquiDerp`, a Warframe KLWP preset) show the niche demand; these repos are tiny but long-tail relevant.
- **Doomsday lesson:** A "recipe"-style setup page (what to install, in what order, what you get) matches how this audience searches. Doomsday already automates what KLWP users do by hand.
- **Differentiation:** No paid add-ons, no template editor, no root. One APK, optional script, tiny size.

## 7. Icon theming and Material You customisation patterns

- **Sources:** Arcticons (https://github.com/Arcticons-Team/Arcticons, https://arcticons.com/), Material 3 dynamic colour (https://m3.material.io/styles/color/dynamic/user-generated-source), Android dynamic colour docs (https://developer.android.com/develop/ui/views/theming/dynamic-colors).
- **Arcticons:** 1,674 stars, 486 forks (observed). Topics: android, f-droid, fdroid, icon, icon-pack, iconpack, minimal, theming, vectors. README: centred logo, F-Droid and Play badges, GitHub download badges, nightly workflow badges, "over 16000 icons" claim, knowledge-base link (docs.arcticons.com), donation buttons, Matrix room. Releases: version `16.0.0` on 2026-12-13 plus a `nightly` pre-release.
- **Paperize (closest discoverability model):** 1,309 stars. Topics: android, androidapp, fdroid, jetpack-compose, kotlin, live-wallpaper, material-3, material-design, material-you, wallpaper, wallpaper-app, wallpaper-changer, wallpapers. README: light/dark hero via `<picture>`, badge rows (release, downloads, CI, Crowdin, licence), F-Droid/IzzyOnDroid/GitHub/Website buttons, numbered feature images with descriptive alt text, "works offline, no internet permission" privacy line, GitHub Pages site, frequent releases (v4.3.1 on 2026-11-17).
- **Material You patterns:** Wallpaper-derived colour (Android 12+) is the default system mechanic. Projects advertise "follows your wallpaper colours" and "Material 3". Themed icons and icon packs are the second layer. `topic:material-you` has ~1,371 repos on GitHub (observed), so it is crowded but high-relevance; `dynamic-color` has ~50.
- **Doomsday lesson:** The Doom-green palette that Android *derives from the wallpaper* is a legitimate Material You story. Phrase it precisely: Android 12+ recolours the system from the wallpaper; the README already says so. Do not claim an unconditional "Material You theme engine".
- **Differentiation:** Icon packs supply glyphs and Material You apps adapt UI. Doomsday supplies the wallpaper that *drives* the palette plus the setup helper for Pixel's built-in Minimal icons, so no third-party icon pack is needed.

## 8. Wallpaper-changer / topical neighbours worth tracking

| Project | Why it matters |
|---|---|
| `wacko1805/Pixel-Wallpaper-app` (~271 stars; topics google-pixel, pixel, wallpaper, apk…) | Shows `google-pixel` + `wallpaper` + `apk` topic combo works for Pixel-audience discovery |
| `Mahmud0808/PixelLauncherEnhanced` (~659 stars; topic pixel-launcher) | Pixel Launcher customisation audience. It is Xposed (root/Xposed), so Doomsday's **no-root** angle is a clean contrast |
| `Akash-AIML/omarchy-marvel-theme` (topic doctor-doom) | Desktop Linux Marvel theme. Shows Doom-themed theming is demanded elsewhere |
| `kareem-muhammed/Doctor-Doom-AR` (topic doctor-doom) | Another Doom fan project |

## 9. Name-adjacent and niche-adjacent: `srimukilan4-bit/Doomsday--clock`
- 0 stars, created 2026-11-09. Android countdown app + widget to "17 December 2026" (IST) with Doctor Doom to Iron Man theme transition; Kotlin, minSdk 26. README is candid that the APK had never been built or run in its authoring environment.
- **Lesson:** "Doomsday" is a film-adjacent name. Others are already using it, so keep "Doomsday Theme" always paired with descriptors ("Doctor Doom live wallpaper for Android"). Do not link to or imitate it.
- **GitHub niche observation (2026-12-14):** `topic:doctor-doom` = 3 repos, `topic:supervillain` = 1 repo, `topic:avengers-doomsday` = 10 repos. A GitHub search for "android live wallpaper doctor doom" returned just 2 repos (ours and the clock app). So the niche is **very uncrowded on GitHub**. That says nothing about demand or about the Play Store/web. **Play Store and web SERP saturation: NOT CHECKED.**

## 10. Time-sensitive context (observed)
- Wikipedia (retrieved 2026-12-14) says *Avengers: Doomsday* premieres at the Intuit Dome on 2026-12-14 and is scheduled for US release on 2026-12-18, with Robert Downey Jr. as Doctor Doom. Source: https://en.wikipedia.org/wiki/Avengers:_Doomsday. Verify against Marvel/Disney before relying on it.
- **Hypothesis:** this creates a short attention window for Doom-related content. It is also a **trademark/IP risk window**: the project name "Doomsday" overlaps with the film title. Keep the unofficial disclaimer prominent and avoid official-looking branding or film logos.

---

## 11. Cross-project synthesis

| Pattern | Seen in | Doomsday status |
|---|---|---|
| GitHub topics set (10-20) | Paperize, Arcticons, Lawnchair, RE-Android | **Missing (0)**. Biggest quick win |
| Repo homepage URL set | Muzei, Lawnchair, Paperize, Arcticons | **Missing** |
| Hero image + descriptive alt text | Lawnchair, Paperize | Has static images; add alt text and a motion preview |
| Multiple install channels / badges | Lawnchair, Paperize, Arcticons | Only GitHub Releases |
| Obtainium / IzzyOnDroid / F-Droid | Lawnchair, Paperize | None. Restricted artwork may conflict with FOSS-store rules (**hypothesis, verify each store's current inclusion policy**) |
| Privacy / permissions section | Paperize, RE-Android | Partially in README ("no internet permission", helper explained) |
| Battery / performance note | ShaderWallpaper, RE-Android | **Missing** for GL wallpaper |
| Honest limitations | Unity-LWP, ShaderWallpaper | Present ("What it cannot do"). Keep |
| Web preview / site | RE-Android site repo, Paperize Pages | `website/` folders exist but are empty |
| Frequent tagged releases + changelog | Paperize, Arcticons, Lawnchair | v3.x cadence is strong; add release-note template |
| Community channel | Lawnchair (Discord/Telegram), Arcticons (Matrix) | None. GitHub Discussions is the cheapest start |
| Localisation | Lawnchair, Paperize (Crowdin) | None |

## 12. Actionable findings for Doomsday Theme

Priority: **P0** = this week, **P1** = next 2-4 weeks, **P2** = later.

| # | Priority | Action | Evidence / rationale |
|---|---|---|---|
| 1 | P0 | Add GitHub topics (max 20): `android`, `live-wallpaper`, `android-live-wallpaper`, `android-theme`, `material-you`, `pixel-launcher`, `google-pixel`, `opengl-es`, `doctor-doom`, `supervillain`, `android-customization`, `homescreen`, `fan-project`, `marvel`. Optionally `adb`, `no-root`, `dynamic-color`. Counts in KEYWORD_STRATEGY.md | ShaderWallpaper and abstract-art have none; Paperize/Arcticons use 9-13 |
| 2 | P0 | Set repo homepage (GitHub Pages `website/` once content exists, else the README) | Muzei, Lawnchair, Paperize, Arcticons all set one |
| 3 | P0 | Replace static top image with a short looping preview (MP4/GIF) and add descriptive alt text to every image | Wallpaper Engine "preview-first" pattern; Lawnchair/Paperize alt text |
| 4 | P0 | Upload a social preview image (GitHub recommends 1280×640) made from original Doomsday art | Link-unfurl quality; not a competitor asset |
| 5 | P0 | Add a one-line "What it is / What it isn't" at the top: unofficial, no root, APK-only works on Android 8.1+, DOOM layout needs PC + Pixel Launcher | Honest-limitations pattern; prevents bad-fit installs |
| 6 | P1 | Add an Obtainium one-tap install link and SHA-256 for the APK in each release | Lawnchair's Obtainium badge targets GitHub-release users. No store review needed |
| 7 | P1 | Check IzzyOnDroid / F-Droid inclusion rules against the restricted artwork before applying | **Hypothesis**: artwork licensing may block inclusion; verify, do not assume |
| 8 | P1 | Add a "Performance & battery" section (GL wallpaper cost, what the watchdog does, how to switch back) | ShaderWallpaper and RE-Android both include one |
| 9 | P1 | Publish the "recipe" page (`website/guides`, `website/pixel-setup`): ordered steps, what you get, screenshots of each step | KLWP "setup" culture; README Quick Start already has the content |
| 10 | P1 | Add a compatibility table (`website/compatibility`): Android 8.1+ wallpaper, 12+ colours, 13+ restricted settings step, Pixel Launcher-only layout, tested on Pixel 10 / Android 17 only | Launcher compatibility is a recurring pain (Unity-LWP). The honest scope builds trust |
| 11 | P1 | Enable GitHub Discussions; pin "Show your setup" thread | Cheapest community channel; KLWP/Wallpaper Engine culture is share-your-setup |
| 12 | P1 | Release-note template: what changed, compatibility, checksum, known issues, screenshot | Paperize/Arcticons style cadence |
| 13 | P2 | Web preview page (WebGL/video) so visitors see it without installing | RE-Android site repo pattern |
| 14 | P2 | Add a privacy page restating "no internet permission", plus an accessibility-service explanation | Paperize/RE-Android permission transparency |
| 15 | P2 | Consider a Material You-oriented screenshot set showing the green palette in Quick Settings and Settings | Material You is the highest-count adjacent topic; show proof, not claims |

## 13. Guardrails (never copy competitor branding)
- Do not reuse competitor logos, badges' artwork, taglines, hero images, device-frame art, or icon sets. Mirror *structures* (badge row, install row, feature list), not assets or wording.
- Use only shields.io-style generic badges for your own repo, release and licence.
- Do not imply endorsement by or compatibility partnership with Lawnchair, Muzei, KLWP, Wallpaper Engine or Arcticons. Nominative mentions only ("works with the stock Pixel Launcher").
- Keep "unofficial fan project, not affiliated with Marvel or Disney" in the README, website footer and release notes. Do not use Marvel/Disney logos or film key art.
- Be careful with artwork: it is restricted and AI-generated (`NOTICE.md`). Do not describe it as MIT or CC.

## 14. Limitations of this research
- Google/Bing SERPs, Play Store competitor listings, download counts, and Reddit thread contents were **not analysed**. Reddit/Kustom/Steam URLs were only confirmed reachable (HTTP 200).
- Star, fork and topic data are point-in-time. Re-run before publishing any numeric claim.
- License fields come from GitHub's API (`NOASSERTION` = could not be auto-detected, not "none").
- I did not fully read every README. Per-project notes cover the portions fetched.

## 15. Sources (all accessed 2026-12-14)
- Doomsday Theme: https://github.com/siuee/doomsday-theme (README, NOTICE.md, local repo)
- Muzei: https://github.com/muzei/muzei · https://muzei.co · https://api.muzei.co
- Lawnchair: https://github.com/LawnchairLauncher/lawnchair · https://lawnchair.app/
- RE-Android-Live-Wallpapers: https://github.com/Reborn-Android-Live-Wallpapers/RE-Android-Live-Wallpapers (and `-site`, `-archive`)
- ShaderWallpaper: https://github.com/dimitris-nik/ShaderWallpaper
- abstract-art: https://github.com/gwhiteside/abstract-art
- Unity-Android-Live-Wallpaper: https://github.com/PavelDoGreat/Unity-Android-Live-Wallpaper
- Paperize: https://github.com/Anthonyy232/Paperize · https://anthonyy232.github.io/Paperize/
- Arcticons: https://github.com/Arcticons-Team/Arcticons · https://arcticons.com/
- Kuper / Blueprint: https://github.com/jahirfiquitiva/Kuper · https://github.com/jahirfiquitiva/Blueprint
- Doomsday clock app: https://github.com/srimukilan4-bit/Doomsday--clock
- Wallpaper Engine: https://store.steampowered.com/app/431960/Wallpaper_Engine/ · https://steamcommunity.com/app/431960/workshop/ · https://www.reddit.com/r/wallpaperengine/ · https://github.com/lively-community/lively · https://github.com/Almamu/linux-wallpaperengine
- KLWP / Kustom: https://kustom.rocks/ · https://help.kustom.rocks/ · https://play.google.com/store/apps/details?id=org.kustom.wallpaper · https://www.reddit.com/r/Kustom/ · https://www.reddit.com/r/AndroidThemes/ · https://github.com/topics/klwp
- Material You / dynamic colour: https://m3.material.io/styles/color/dynamic/user-generated-source · https://developer.android.com/develop/ui/views/theming/dynamic-colors
- Android live wallpaper API: https://developer.android.com/reference/android/service/wallpaper/WallpaperService
- Distribution channels: https://obtainium.imranr.dev/ · https://apt.izzysoft.de/fdroid/ · https://f-droid.org/
- GitHub REST API: https://docs.github.com/en/rest (repo, readme, releases and search endpoints)
- Film context: https://en.wikipedia.org/wiki/Avengers:_Doomsday
