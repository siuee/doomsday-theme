# Implementation progress

**Branch:** `feature/doomsday-growth-engine`  
**Last updated:** 2026-12-14

Status legend: Pending · In progress · Implemented · Verified · Blocked · Requires owner approval

| Task | Status | Evidence / files |
|---|---|---|
| Phase 0 baseline audit | Verified | `docs/growth/BASELINE_AUDIT.md` |
| Phase 1 competitor research | Implemented | `docs/growth/COMPETITOR_RESEARCH.md` |
| Phase 2 keyword strategy | Implemented | `docs/growth/KEYWORD_STRATEGY.md` |
| Phase 3 GitHub description | Verified | Updated via `gh repo edit` |
| Phase 3 GitHub topics (20) | Verified | API returns full topic set |
| Phase 3 homepage URL | Requires owner approval | Set after Pages is live |
| Phase 3 social preview asset | Implemented | `media/social/github-social-preview.png` (upload in repo Settings still owner action) |
| Phase 4 README redesign | Implemented | `README.md` |
| Phase 5 branding media | Implemented | `media/**`, `tools/generate_media.py` |
| Phase 5 live device recording | Blocked | No emulator/device capture in this session; labeled screenshot preview used |
| Phase 6 website | Implemented | `website/` (17 pages + 404) |
| Phase 7 technical SEO | Implemented | sitemap, robots, JSON-LD, OG, llms.txt |
| Phase 8 security/privacy docs | Implemented | `SECURITY.md`, `docs/PRIVACY.md`, `docs/PERMISSIONS.md`, `docs/INSTALLATION_SAFETY.md` |
| Phase 8 setup `--dry-run` | Verified | `python doomsday_setup.py --dry-run` |
| Phase 8 accessibility restore fix | Implemented | `doomsday_setup.py` `green_icons()` |
| Phase 8 helper string copy fix | Implemented | `res/values/strings.xml` (needs new APK to ship) |
| Phase 9 artwork/IP review | Implemented | `NOTICE.md` preserved; `docs/ARTWORK_REVIEW.md` |
| Phase 10 compatibility matrix | Implemented | `docs/COMPATIBILITY.md` |
| Phase 11 CI workflows | Implemented | `.github/workflows/ci.yml`, `pages.yml`, `growth-monitor.yml` |
| Phase 12 growth analytics | Implemented | `tools/growth/*` |
| Phase 13 community templates | Implemented | CONTRIBUTING, CoC, SUPPORT, CHANGELOG, issue/PR templates |
| Phase 14 launch kit | Implemented | `docs/growth/LAUNCH_KIT.md`, `DISTRIBUTION_CHANNELS.md`, `CONTENT_CALENDAR.md` |
| Phase 15 evergreen guides | Implemented | `website/guides/**`, `docs/guides/pixel-setup.md` |
| Phase 16 Lighthouse measurement | Pending | Run after Pages deploy |
| Phase 17 90-day growth plan | Implemented | `docs/growth/GROWTH_PLAN_90_DAY.md` |
| Merge to main / Pages enable / public promo | Requires owner approval | `docs/growth/OWNER_ACTION_CHECKLIST.md` |

## Local verification run (2026-12-14)

- `python doomsday_setup.py --dry-run` — OK
- `python website/build.py` — OK (per growth agent)
- `tools/growth/check_links.py` — 0 broken local targets (per growth agent)
- `tools/growth/validate_metadata.py` — 0 errors (1 title-length warning)
- `tools/growth/collect_metrics.py` — matches baseline (0 stars, homepage empty, site 404 until Pages)
- GitHub topics/description — verified via API

## Not done / owner-gated

- Enable GitHub Pages and set repository homepage URL
- Upload social preview image in GitHub repo settings UI
- Google Search Console / Bing Webmaster verification
- Create issue labels
- Merge PR
- External community posts
- New signed APK release including string fix
- Artwork decisions if Avengers “A” emblem risk is unacceptable for promotion
