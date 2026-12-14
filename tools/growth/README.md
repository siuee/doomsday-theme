# Growth tools

Small, dependency-free (Python 3.8+, standard library only) scripts that measure how discoverable and trustworthy the
Doomsday Theme repository is, and report real GitHub numbers honestly.

> These tools **measure**; they never post, publish, star, comment, or change repository settings. Anything that
> could not be retrieved is printed as `unavailable`, never as `0`.

| Script | Purpose |
|---|---|
| `collect_metrics.py` | Stars, forks, watchers, open issues, topics, homepage, releases, **download count per release asset**, and traffic (views, clones, referrers, paths) when the token allows it |
| `audit_repository.py` | Checklist audit and the **custom health score** (0-100) |
| `validate_metadata.py` | Consistency checks: version / SHA-256 / APK size across files, website SEO tags, sitemap, manifest, no `INTERNET` permission |
| `check_links.py` | Local Markdown link, image, and heading-anchor checks (optional external URL check) |
| `generate_report.py` | Markdown report from the metrics and audit JSON |
| `config.json` | Repo name, score weights, expected files, link-check roots |
| `_common.py` | Shared helpers (not run directly) |

## Quick start

From the repository root:

```bash
python tools/growth/collect_metrics.py                       # -> tools/growth/output/metrics-YYYY-MM-DD.json
python tools/growth/audit_repository.py --metrics tools/growth/output/metrics-$(date +%F).json
python tools/growth/check_links.py
python tools/growth/validate_metadata.py
python tools/growth/generate_report.py                       # -> tools/growth/output/report-YYYY-MM-DD.md
```

On Windows PowerShell use `python tools\growth\...` and replace `$(date +%F)` with the date, or pass
`--out`/`--metrics` explicitly. Output goes to `tools/growth/output/`, which is git-ignored.

## Tokens and traffic data

`collect_metrics.py` reads a token from the first non-empty environment variable of:

1. `GROWTH_GITHUB_TOKEN`: a fine-grained personal access token with **read** access to the repository that is allowed
   to read traffic (requires push access to the repo: repository permission *Administration: read* is the usual
   requirement for the traffic endpoints). Only the repository owner can create it.
2. `GITHUB_TOKEN`: in Actions, the default token. It can read public data and gets a higher rate limit, but it
   **cannot** read traffic.

Without a token the public data (stars, forks, releases, download counts, topics) is still collected, and the
traffic fields show `unavailable` with the reason. The token value is only sent to `api.github.com` and is never
printed or written to the output files.

Set it locally (PowerShell):

```powershell
$env:GROWTH_GITHUB_TOKEN = "<your token>"   # not saved anywhere; closes with the terminal
python tools/growth/collect_metrics.py
```

To use it in Actions, add the repository secret `GROWTH_GITHUB_TOKEN`
(see [`docs/growth/OWNER_ACTION_CHECKLIST.md`](../../docs/growth/OWNER_ACTION_CHECKLIST.md)). The secret is optional.

GitHub retains only **14 days** of traffic. The weekly `growth-monitor` workflow uploads each run's JSON as an
artifact (90-day retention) so history is not lost. Clone counts include bots and mirrors; do not read them as users.

## Health score

A custom checklist score, **not** an official GitHub, Google, or Play ranking, and not a prediction of stars or downloads.

| Category | Weight | What is checked (examples) |
|---|---:|---|
| Discoverability | 20% | topics, description, homepage, social preview and OG images, sitemap/robots, README keywords, site reachable |
| First-time UX | 20% | direct APK link, hero image, screenshots resolve, two install paths, "computer required" note, dry-run mode, real screen recording |
| Documentation | 15% | install safety, compatibility, troubleshooting, privacy, permissions, changelog, PC setup guide |
| Security / trust | 20% | `SECURITY.md`, no `INTERNET` permission, SHA-256 documented, unofficial disclosure, no tracked keystores/APKs, least-privilege and pinned workflows, release checksums |
| Distribution | 10% | published release, APK and setup scripts attached, changelog |
| Website | 10% | required files, Pages workflow, `website/build.py --check` passes |
| Community | 5% | code of conduct, contributing, support, issue/PR templates, CI |

Each check is **pass**, **fail**, or **unknown**. Unknown checks (for example, release assets when the API could not be
reached) are excluded from the category score and listed in the report. If a whole category cannot be evaluated it is
shown as `unavailable` and the overall score is computed from the remaining weight; the share of weight evaluated is
printed next to the score. Edit weights and expected files in `config.json` (weights must sum to 100).

Some checks are intentionally strict and will fail until the owner acts (for example, no real screen recording is
published, and the homepage URL is empty until Pages is live). That is the point: the failing list is the to-do list.

## Exit codes

- `check_links.py`: 1 if any local link/image/anchor is broken. External failures only fail with `--strict-external`.
- `validate_metadata.py`: 1 if any error is found (warnings do not fail).
- `audit_repository.py`: 0 unless `--fail-under N` is given and the score is lower.
- `collect_metrics.py`, `generate_report.py`: 0 even when data is unavailable (unavailability is data, not an error).

## In CI

- `.github/workflows/ci.yml` runs `check_links.py` and `validate_metadata.py` on every push/PR.
- `.github/workflows/growth-monitor.yml` runs everything weekly and on demand, uploads `tools/growth/output/` as an
  artifact, and writes the report into the job summary. It never commits anything.

## Limits

- Download counts are GitHub release-asset counters. They include re-downloads, automated fetches, and the owner's own
  tests. They are not unique users.
- The audit checks that things exist and agree, not that they are good. Read the pages yourself.
- Nothing here estimates search rankings. Use Google Search Console and Bing Webmaster Tools for real search data (see
  [`docs/growth/SEARCH_CONSOLE_SETUP.md`](../../docs/growth/SEARCH_CONSOLE_SETUP.md)).
