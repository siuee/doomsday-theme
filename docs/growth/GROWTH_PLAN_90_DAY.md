# 90-day growth plan

**Plan start:** 2026-12-14 · **Plan end:** 2027-03-14 · **Owner:** [@siuee](https://github.com/siuee)

> **No guaranteed predictions.** Targets below are *planning goals* chosen for tracking, not forecasts. There is no
> evidence in this repository that any of them will be reached. Stars, downloads, and search rankings depend on things
> outside this plan (platform algorithms, community reception, artwork/IP takedowns, timing, luck). Measure honestly,
> adjust, and do not publish numbers that are not real.

## Baseline (verified 2026-12-14)

| Metric | Value | Source |
|---|---|---|
| Stars | **0** | GitHub API (see [BASELINE_AUDIT.md](BASELINE_AUDIT.md)) |
| Forks | 0 | GitHub API |
| APK downloads, v3.1 release asset | **1** | Release assets API (download counter; includes the owner's own tests and any re-downloads) |
| Setup script downloads, v3.1 | `.bat` 0, `.py` 0 | Release assets API |
| Total downloads across all release assets (v2.0 + v3.0 + v3.1) | 5 | `python tools/growth/collect_metrics.py` on 2026-12-14 |
| Traffic, last 14 days | 20 views / 4 uniques; 116 clones / 61 unique cloners | Owner-accessible traffic API (clones likely include bots/mirrors) |
| Website | Built; Pages not yet enabled | Pages API 404 |
| CI | Added in this branch, not yet run on GitHub | `.github/workflows/ci.yml` |
| Known blocker | Artwork contains the Avengers emblem | [ARTWORK_REVIEW.md](../ARTWORK_REVIEW.md) |

## Guiding principles

1. **Fix conversion before buying attention.** A visitor should understand the project and download it within seconds
   (README hero, download link, honest compatibility).
2. **Trust over hype.** A sideloaded APK needs checksums, permission clarity, and honest limits.
3. **Measure inputs you control, then outcomes.** Inputs: pages live, issues triaged, reports collected. Outcomes: stars,
   downloads, referrers.
4. **Owner approves everything public.** Nothing is posted automatically.
5. **Low IP exposure first.** Decide the artwork question before amplifying (see ARTWORK_REVIEW).

## Phase 0: Foundations (days 0-14, owner actions)

Goal: everything needed to be found and trusted is live. Full steps in [OWNER_ACTION_CHECKLIST.md](OWNER_ACTION_CHECKLIST.md).

- [ ] Review and merge the `feature/doomsday-growth-engine` pull request
- [ ] Enable GitHub Pages (Source: GitHub Actions); confirm the site loads
- [ ] Set the repository homepage URL; upload the social preview image
- [ ] Create missing labels; optionally enable Discussions
- [ ] Verify the site in Google Search Console and Bing Webmaster Tools; submit the sitemap
- [ ] Decide the artwork question (keep, replace emblem, or accept risk knowingly)
- [ ] Optional: create `GROWTH_GITHUB_TOKEN` so weekly reports include traffic
- [ ] Next release (owner-published): attach a SHA-256 checksum file to the release assets

**Success (process, not outcome):** CI green on `main`, site reachable, sitemap submitted, first weekly growth report artifact.

## Phase 1: Days 1-30, make it findable and credible

- Publish at least one **real screen recording** (30-60 s) of the wallpaper on a device.
- Collect first **compatibility reports** (ask friends with other Pixels to use the template).
- First launch post in the single best-fit community, after reading its rules ([DISTRIBUTION_CHANNELS.md](DISTRIBUTION_CHANNELS.md)).
- Fix any issue reported within a few days; reply to every comment.
- Check Search Console weekly for indexing errors (not rankings yet).

## Phase 2: Days 31-60, broaden and learn

- Add real device reports to [COMPATIBILITY.md](../COMPATIBILITY.md) (only what was actually reported).
- Ship the next small release if there is something worth shipping (for example, the corrected helper description, a
  reduced-effects option if built). Do not release just to look active.
- Second community or XDA thread if the first went well and rules allow.
- Review which pages get impressions in Search Console; improve those pages' titles and descriptions.
- Review the weekly reports; drop tactics that produced no referrers.

## Phase 3: Days 61-90, consolidate

- Update the compatibility matrix, FAQ, and troubleshooting from real issues.
- Write one longer how-to article (for example, "How to verify a sideloaded APK"), if time allows.
- Decide: continue, change course (name/art/positioning), or reduce scope. Write down why.
- Archive the 90-day report and set the next plan.

## Scenario goals relative to baseline

Targets are cumulative at day 90 (2027-03-14), measured from the baseline above. They are **arbitrary tracking
targets**, not predictions. A scenario describes what you would do and see if conditions go that way; you do not
choose which scenario happens.

| Scenario | Conditions (assumed, not controlled) | Stars | Release downloads (APK, new since 2026-12-14) | Compatibility reports | Other signals |
|---|---|---:|---:|---:|---|
| **Quiet** | No external post lands; only search/GitHub discovery | 0-3 | 1-10 | 0-2 | Site indexed; a few impressions in Search Console |
| **Steady** | One or two community posts allowed and received neutrally | 3-15 | 10-60 | 2-8 | Some referral traffic from posts; a few issues/questions |
| **Strong** | A post resonates in a theming community | 15-75 | 60-400 | 8-25 | Forks/issues from strangers; possible press mention |
| **Disrupted** | Takedown request, community removal, or artwork replaced | n/a | n/a | n/a | Pause promotion; follow [ARTWORK_REVIEW.md](../ARTWORK_REVIEW.md) response plan |

Notes:

- The ranges are deliberately wide and are not derived from data on similar projects. See
  [COMPETITOR_RESEARCH.md](COMPETITOR_RESEARCH.md) for observed (very different) neighbouring repos.
- Download counters include re-downloads, mirrors, and your own tests. Report them as "release-asset downloads", never
  "users".
- Clones are not users. Do not report clone counts as adoption.

## Decision triggers

| Observation | Response |
|---|---|
| Visitors but few downloads | Improve the README/website above-the-fold copy and screenshots; add a real video |
| Downloads but many install-blocked or Play Protect questions | Improve install-safety content; attach checksums; screenshots of the warning |
| Bug reports cluster on one device/launcher | Add to compatibility matrix and troubleshooting; consider a fix release |
| Posts removed for IP reasons | Stop promoting; re-read ARTWORK_REVIEW; consider replacing the emblem |
| No external discovery after 60 days | Reassess channels, name, and positioning before spending more time |

## Weekly routine (about 20 minutes)

1. Open the latest **Growth monitor** workflow run and read the report artifact (or run
   `python tools/growth/collect_metrics.py && python tools/growth/audit_repository.py` locally).
2. Triage issues; reply.
3. Note anything unavailable (for example traffic without a token) as unavailable, not zero.
4. Pick one improvement from the failing-checks list.

## Metrics definitions

- **Stars / forks:** GitHub counters.
- **Release-asset downloads:** GitHub per-asset `download_count`, cumulative.
- **Views / unique visitors / clones:** GitHub traffic, 14-day window, token with push access.
- **Search impressions/clicks:** Search Console / Bing only; never inferred.
- **Health score:** custom checklist score from `tools/growth/audit_repository.py`; not a ranking.
