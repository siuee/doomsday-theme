# Content calendar: 30 / 60 / 90 days

**Plan window:** 2026-12-14 to 2027-03-14 · **All public posts require owner approval.** Nothing in this repository posts
automatically. Every external post needs the unofficial-fan-project disclosure and must follow the target community's
current rules ([DISTRIBUTION_CHANNELS.md](DISTRIBUTION_CHANNELS.md)).

Cadence is deliberately light (about 1-2 outward items per week at most). Quality and answering people beats volume.
Dates are suggestions that start after the owner completes the foundations in
[OWNER_ACTION_CHECKLIST.md](OWNER_ACTION_CHECKLIST.md); shift them as needed.

Legend: **[Repo]** content that lives in the repository or website (the owner still reviews and merges it).
**[Post]** an external post that needs explicit owner approval each time.

## Days 1-30: foundations and first proof

| Week | Item | Type | Notes |
|---|---|---|---|
| 1 | Merge PR; enable Pages; verify site and sitemap | Owner task | Prerequisite for most links |
| 1 | Record a **real** 30-60 s screen recording of the wallpaper | Asset | Needed for video posts; the repo currently only has a labelled screenshot strip |
| 1-2 | "How to verify a sideloaded APK (SHA-256)" website guide polish | [Repo] | Website already has a verify-checksums guide; refresh with release checksum file once published |
| 2 | First launch post in the single best-fit theming community | [Post] | Use [LAUNCH_KIT.md](LAUNCH_KIT.md) Draft A; read rules first |
| 2-3 | Ask 3-5 people with other Pixels to file the compatibility template | Outreach | Personal asks, not mass messaging |
| 3 | Short "Why Play Protect warns and what to do" explainer | [Repo] | Already covered in INSTALLATION_SAFETY; expand with screenshots |
| 4 | Respond to feedback with a "what I changed" note | [Post] or release notes | Only if there are real changes |

## Days 31-60: depth and reach

| Week | Item | Type | Notes |
|---|---|---|---|
| 5 | Publish video walkthrough (phone-only install) | [Post] YouTube | Real footage; "unofficial fan project" in title/description |
| 5-6 | Compatibility matrix update from real reports | [Repo] | Only record what people actually reported; keep "physically tested" for the maintainer's own tests |
| 6 | XDA thread (if the forum rules fit) | [Post] | Draft C |
| 6-7 | Article: "What an accessibility helper can and cannot do" (privacy-first explanation) | [Repo]/blog | Builds trust; link PERMISSIONS.md |
| 7 | Short clip for X / Shorts / Reels from the same recording | [Post] | Draft E/F; one platform at a time |
| 8 | Release notes for any shipped changes (for example corrected helper description in `strings.xml`) | Release | Owner builds, signs, and publishes; attach checksum file |

## Days 61-90: consolidate and decide

| Week | Item | Type | Notes |
|---|---|---|---|
| 9 | "Doomsday Theme on a Pixel: the D-O-O-M layout, explained" walkthrough using `--dry-run` | [Repo]/[Post] | Emphasize the reset and the limits of `--undo` |
| 9-10 | Reduced-effects / battery-conscious mode, **if** built and measured | Feature | Only claim battery results with real measurements; none exist today |
| 10 | Community check-in: summarize what was fixed because of reports | [Post] | Where the original post was well received |
| 11 | Refresh screenshots/OG images if the UI or artwork changed | [Repo] | `python tools/generate_media.py` |
| 12 | 90-day review: read reports, write what worked and what did not | Internal | Decide next plan; see [GROWTH_PLAN_90_DAY.md](GROWTH_PLAN_90_DAY.md) |
| 13 | Plan the next cycle or reduce scope | Internal | |

## Recurring items

- **Weekly (20 min):** read the Growth monitor report; triage issues; one small docs/website fix.
- **Monthly:** re-verify that README, website, and release facts agree (`python tools/growth/validate_metadata.py`).
- **On each release:** update the changelog, README SHA-256, size and website `VARS`, rebuild the website, attach
  checksums, and re-run the audit.

## Content that is off the table

- Anything implying the project is official or endorsed
- Film footage, trailers, posters, official audio, or logos used as separate assets
- Fabricated download counts, reviews, or testimonials
- Battery or performance claims without measurements
- Engagement bait (follow-for-follow, star exchanges, vote rings)

## Idea backlog (unscheduled; each needs a real basis)

- Side-by-side comparison of a default Pixel home screen and the D-O-O-M pages (real screenshots)
- Behind-the-scenes: how the OpenGL ES wallpaper renders the ring/fog/embers (technical post)
- "Fixing a wallpaper freeze": the v3.1 fix (GL view never paused + watchdog) as an engineering write-up
- Guide: Material You colors from a live wallpaper on Android 12+
- Q&A post after the first 10 questions are collected
