# Launch kit (drafts for OWNER APPROVAL ONLY)

> **Nothing here has been posted, and nothing will be posted automatically.** These are drafts for
> [@siuee](https://github.com/siuee) to edit and publish by hand, from their own accounts, if and when they choose.
> No tool in this repository posts anywhere.

**Draft date:** 2026-12-14 · **Baseline facts:** 0 stars, 1 APK download on v3.1 (GitHub counter, 2026-12-14 audit).
Do not quote numbers in posts unless you re-check them on the day.

## Ground rules for every post

1. **Disclose.** Every post must say it is an **unofficial fan project, not affiliated with Marvel or Disney**.
2. **Be honest about what is verified.** Physically tested only on **Pixel 10 / Android 17**. Say "other phones may differ".
3. **No fake metrics.** No download counts, ratings, "thousands of users", or battery claims (battery impact has not been
   measured).
4. **No official assets.** No film clips, posters, trailers, Marvel/Disney logos, or audio.
5. **Be clear about the computer step.** The D-O-O-M icon layout needs a computer; the wallpaper does not.
6. **Link only to official sources:** the GitHub repo and release page (and the website once Pages is live).
7. **Respect each community's rules**, check them on the day, and do not post the same text in many places at once. See
   [DISTRIBUTION_CHANNELS.md](DISTRIBUTION_CHANNELS.md).
8. **Do not ask for stars.** Answer questions; fix reported bugs. A star is optional and never required.
9. **Do not use alt accounts, vote manipulation, or paid engagement.**

## Pre-flight checklist (do before posting anywhere)

- [ ] Artwork decision made: see [../ARTWORK_REVIEW.md](../ARTWORK_REVIEW.md) (the wallpaper contains the Avengers "A" emblem)
- [ ] Feature branch merged and GitHub Pages live (or remove website links from drafts)
- [ ] `v3.1` (or newer) release page shows `DoomsdayTheme.apk`; SHA-256 matches [INSTALLATION_SAFETY.md](../INSTALLATION_SAFETY.md)
- [ ] You have installed the **release** APK on your phone and the wallpaper runs
- [ ] A real screen recording exists, or the post says "screenshots" (the current preview strip is labelled screenshots, not video)
- [ ] You can respond to comments for the first 24-48 hours
- [ ] Rules of the target community re-read today

## Assets you can attach (all in `media/`)

| Use | File |
|---|---|
| Wide hero | `media/readme-hero.png` (1600x600) |
| Screenshots | `media/screenshots/doctor-doom-live-wallpaper-android.png`, `doomsday-theme-pixel-home-screen.png`, `wallpaper-and-home-side-by-side.png` |
| Square (Instagram) | `media/promo/square-1080.png` |
| Vertical (Reels/Shorts cover) | `media/promo/vertical-1080x1920.png` |
| Landscape (YouTube thumbnail base) | `media/promo/landscape-1920x1080.png` |
| Link preview | `media/social/open-graph-1200x630.png` |

---

## Draft A: Reddit (r/androidthemes style, screenshot post)

*Check the subreddit's current rules and flair requirements first. Some subreddits require screenshot posts and
disallow link-only posts or self-promotion above a ratio.*

**Title:** `[Free, open source] Dark-green Doctor Doom-inspired live wallpaper + Pixel home screen that spells D-O-O-M (unofficial fan project)`

**Body:**

> Hi all, I made a small fan project: a dark-green live wallpaper with a revolving ring, drifting fog, embers,
> occasional lightning, and a cloak that lifts in the wind. On Android 12+ the system picks up the green from the
> wallpaper (Material You).
>
> There is also an optional setup for Pixel phones: a Python script run from a computer over USB debugging rebuilds
> the home screen as four pages whose icons spell D-O-O-M and applies green Minimal icons. The wallpaper alone needs
> no computer.
>
> - Free, MIT-licensed code, no ads. The APK declares no INTERNET permission (the manifest lists no permissions).
> - Android 8.1+ for the wallpaper; the layout script targets Pixel Launcher.
> - **Tested by me on a Pixel 10 (Android 17) only.** Other phones may differ. Compatibility reports are welcome.
> - Unofficial fan project, not affiliated with Marvel or Disney. The artwork is AI-generated fan art and is not MIT-licensed.
> - Resetting the home screen layout is a real change: the script asks for confirmation and has a `--dry-run` mode, and
>   `--undo` resets the launcher to its default layout (not your previous custom one).
>
> Download and source: https://github.com/siuee/doomsday-theme (releases page has the APK and SHA-256).
> Feedback on battery use on your device would help; I have not benchmarked it.

**Attach:** side-by-side screenshot. **Flair:** whichever the community requires (for example "Showcase" or "Free").

## Draft B: Reddit (r/Android or r/GooglePixel style; only if rules allow)

Larger subreddits often disallow self-promotion or require a specific weekly thread. If the rules do not allow it,
do not post. If there is a weekly "app/theme showcase" thread, use a shortened version:

> Unofficial fan project (not affiliated with Marvel or Disney): a free, open-source dark-green live wallpaper for
> Android 8.1+ with an optional Pixel home-screen setup script. Tested only on a Pixel 10 (Android 17). Source and APK:
> https://github.com/siuee/doomsday-theme . No INTERNET permission in the manifest; SHA-256 on the release page.
> Feedback on other devices welcome.

## Draft C: XDA Forums (Android Themes / app thread; check the correct sub-forum)

*XDA forums usually expect: what it does, requirements, install steps, changelog, source link, and credits. Check the
current rules for the sub-forum and whether a new thread needs the developer's own work and a source link (it does here).*

**Title:** `[APP][8.1+][OPEN SOURCE] Doomsday Theme: dark-green Doctor Doom-inspired live wallpaper + Pixel D-O-O-M layout (unofficial fan project)`

**Body:**

> **Disclaimer:** Unofficial fan project. Not affiliated with, endorsed by, or sponsored by Marvel or Disney. Character and
> franchise names belong to their owners. Code is MIT; the AI-generated artwork is not covered by the MIT license
> (see NOTICE.md).
>
> **What it is**
> An OpenGL ES 2.0 live wallpaper (ring, fog, embers, lightning, cloak) about 1.65 MiB, plus an optional PC script that
> installs the app, sets dark theme and a green palette, and rebuilds Pixel Launcher into four pages spelling D-O-O-M.
>
> **Requirements**
> - Wallpaper: Android 8.1+ (API 27), OpenGL ES 2.0. Green system colors: Android 12+.
> - D-O-O-M layout: Pixel Launcher, USB debugging, a computer with Python 3.8+.
> - Physically tested only on a Pixel 10 / Android 17.
>
> **Safety notes**
> - No `uses-permission` entries in the manifest (no INTERNET). Optional accessibility helper is only used during a setup
>   run you start; you can disable it afterward.
> - The PC script resets the Pixel Launcher layout (apps and data stay). `--dry-run` previews; `--undo` restores the
>   launcher default layout and saved color settings (not your earlier custom layout).
> - Verify the SHA-256 on the release page.
>
> **Downloads / source:** https://github.com/siuee/doomsday-theme
> **Changelog:** see CHANGELOG.md in the repo.
> Bug reports and device compatibility reports are welcome via GitHub issues.

## Draft D: YouTube (video script + description)

*Needs a real screen recording from your device. Until you have one, do not publish a video that implies it is a live
capture.*

**Title:** `Doomsday Theme: dark-green live wallpaper for Pixel (unofficial fan project)`

**Suggested 60-90 second structure**

1. 0:00-0:10 Screen recording of the wallpaper on the lock and home screen, no voiceover claims beyond what is on screen
2. 0:10-0:25 "What it is": free, open source, fan project, not affiliated with Marvel or Disney
3. 0:25-0:45 Phone-only install: download APK, install, Set wallpaper (show the Play Protect warning honestly and say you
   verified the source and checksum)
4. 0:45-1:10 Optional PC step: USB debugging, run `doomsday_setup.py --dry-run` first, then the real run, type YES
5. 1:10-1:20 What it does not do / limits: tested on Pixel 10 only; layout reset; undo restores launcher default
6. 1:20-1:30 Where to find source, checksums, and to report device compatibility

**Description:**

> Doomsday Theme is a free, open-source, unofficial fan project: a dark-green Doctor Doom-inspired live wallpaper for
> Android, with an optional Pixel home-screen setup that spells D-O-O-M.
> Not affiliated with, endorsed by, or sponsored by Marvel or Disney. Artwork is AI-generated fan art.
>
> Source, APK, and SHA-256: https://github.com/siuee/doomsday-theme
> Requirements: Android 8.1+ for the wallpaper; Pixel Launcher + a computer for the D-O-O-M layout.
> Tested on: Pixel 10 (Android 17). Other devices may differ.
> Safety: only download from the official GitHub release; keep Play Protect on; review the warning before choosing Install anyway.
>
> Chapters: 0:00 Wallpaper · 0:25 Install · 0:45 Optional PC setup · 1:10 Limits
>
> Not an official product. No Marvel/Disney logos or footage are included except as they appear in the fan artwork.

**Tags (suggestions):** android live wallpaper, pixel customization, material you, open source, fan project.
Do not tag with unrelated trending terms.

## Draft E: X (Twitter)

**Post 1 (single, with side-by-side image):**

> Made a free, open-source dark-green live wallpaper for Android: ring, fog, embers, lightning, cloak. Optional Pixel
> setup script spells D-O-O-M on your home screen. Unofficial fan project, not affiliated with Marvel/Disney. Tested on
> Pixel 10 only. github.com/siuee/doomsday-theme

**Thread follow-ups (optional):**

> 2/ Wallpaper only: Android 8.1+, install the APK, tap Set wallpaper. No computer needed.
>
> 3/ D-O-O-M layout needs a computer (USB debugging + Python). It resets your Pixel home layout. There is a --dry-run
> preview and an --undo (resets to launcher default).
>
> 4/ No INTERNET permission in the manifest. SHA-256 is on the release page. Compatibility reports welcome.

Keep hashtags to 1-2 at most (for example `#Android`, `#Pixel`). Do not mention the film's title as a hashtag.

## Draft F: Instagram (Reel or carousel)

**Format:** carousel using `media/promo/square-1080.png` + two real screenshots; or a Reel from a real screen recording.

**Caption:**

> Dark-green live wallpaper for Android with fog, embers, lightning and a flying cloak. Free and open source.
> Optional Pixel setup spells D-O-O-M across your home screen pages.
> Unofficial fan project. Not affiliated with Marvel or Disney. Tested on Pixel 10.
> Link in bio: github.com/siuee/doomsday-theme
> #android #pixel #livewallpaper #androidcustomization #opensource

Instagram links are not clickable in captions; the profile link is the only click path. Ads, boosting, and paid
promotion are outside this kit and need a separate approval.

## After posting (owner-run)

- Reply to every substantive comment; thank bug reporters and point them to the issue templates.
- Log where you posted and the date in your own notes. Compare GitHub traffic referrers a week later (see
  [`tools/growth/README.md`](../../tools/growth/README.md)). Referrers show where visitors came from; they do not prove
  a post caused a download.
- If a moderator or rights holder asks you to remove something, remove it promptly.
