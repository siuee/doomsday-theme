#!/usr/bin/env python3
"""Collect public (and, with a token, owner-only) GitHub metrics for Doomsday Theme.

Collected: stars, forks, watchers, open issues, topics, homepage, releases, download count per release asset,
and traffic (views / clones / referrers / popular paths) if the token is allowed to read them.

Honesty rule: anything that could not be retrieved is recorded as the string "unavailable" with a reason in
``unavailable_reasons``. It is never replaced by 0.

Usage:
    python tools/growth/collect_metrics.py                 # writes tools/growth/output/metrics-YYYY-MM-DD.json
    python tools/growth/collect_metrics.py --out m.json    # custom path
    python tools/growth/collect_metrics.py --offline       # make no network calls (everything is "unavailable")

Token: set GROWTH_GITHUB_TOKEN (preferred; needs push access to read traffic) or GITHUB_TOKEN. The token is only
sent to api.github.com and is never printed or written to disk. Standard library only.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _common as c  # noqa: E402

U = c.UNAVAILABLE


def api(cfg, token, path):
    base = cfg["api"]["base_url"].rstrip("/")
    return c.http_get_json("%s/repos/%s/%s%s" % (base, cfg["repo"]["owner"], cfg["repo"]["name"], path), cfg, token)


def collect(cfg, offline=False):
    reasons = {}
    token, token_var = (None, None) if offline else c.find_token(cfg)
    result = {
        "schema": 1,
        "collected_at": c.now_utc_iso(),
        "repository": "%s/%s" % (cfg["repo"]["owner"], cfg["repo"]["name"]),
        "auth": "token from %s (value never stored)" % token_var if token else "none (public API only)",
        "offline": bool(offline),
        "unavailable_reasons": reasons,
    }

    def fail(key, why):
        result[key] = U
        reasons[key] = why

    if offline:
        for key in ("stars", "forks", "watchers", "open_issues", "topics", "homepage", "description",
                    "releases", "total_asset_downloads", "latest_release", "traffic", "pages", "website_http_status"):
            fail(key, "offline mode")
        return result

    # --- repository -------------------------------------------------------------------------------
    repo, err = api(cfg, token, "")
    if repo is None:
        for key in ("stars", "forks", "watchers", "open_issues", "topics", "homepage", "description"):
            fail(key, "repository endpoint: " + err)
    else:
        result["stars"] = repo.get("stargazers_count", U)
        result["forks"] = repo.get("forks_count", U)
        result["watchers"] = repo.get("subscribers_count", U)
        # open_issues_count includes open pull requests; keep that explicit.
        result["open_issues_and_prs"] = repo.get("open_issues_count", U)
        result["has_discussions"] = repo.get("has_discussions", U)
        result["topics"] = repo.get("topics", [])
        result["homepage"] = repo.get("homepage") or ""
        result["description"] = repo.get("description") or ""
        result["default_branch"] = repo.get("default_branch", U)
        result["license"] = (repo.get("license") or {}).get("spdx_id", "none")
        result["pushed_at"] = repo.get("pushed_at", U)

    # --- open issues only (excluding pull requests) ------------------------------------------------
    issues, err = api(cfg, token, "/issues?state=open&per_page=100")
    if issues is None:
        fail("open_issues", "issues endpoint: " + err)
    else:
        real = [i for i in issues if "pull_request" not in i]
        # Only exact if there is a single page of results.
        result["open_issues"] = len(real) if len(issues) < 100 else U
        if len(issues) >= 100:
            reasons["open_issues"] = "more than one page of results; exact count not computed"

    # --- releases and per-asset downloads ----------------------------------------------------------
    releases, err = api(cfg, token, "/releases?per_page=100")
    if releases is None:
        fail("releases", "releases endpoint: " + err)
        fail("total_asset_downloads", "releases endpoint: " + err)
        fail("latest_release", "releases endpoint: " + err)
    else:
        out = []
        total = 0
        for rel in releases:
            assets = [
                {
                    "name": a.get("name"),
                    "size_bytes": a.get("size"),
                    "download_count": a.get("download_count"),
                    "updated_at": a.get("updated_at"),
                }
                for a in rel.get("assets", [])
            ]
            total += sum(a["download_count"] or 0 for a in assets)
            out.append({
                "tag": rel.get("tag_name"),
                "name": rel.get("name"),
                "published_at": rel.get("published_at"),
                "draft": rel.get("draft"),
                "prerelease": rel.get("prerelease"),
                "assets": assets,
            })
        result["releases"] = out
        result["total_asset_downloads"] = total
        non_draft = [r for r in out if not r["draft"] and not r["prerelease"]]
        result["latest_release"] = non_draft[0]["tag"] if non_draft else "none"

    # --- traffic (requires push access) ------------------------------------------------------------
    traffic = {}
    for key, path in (("views", "/traffic/views"), ("clones", "/traffic/clones"),
                      ("referrers", "/traffic/popular/referrers"), ("paths", "/traffic/popular/paths")):
        data, err = api(cfg, token, path)
        if data is None:
            if token is None:
                why = "no token set (GROWTH_GITHUB_TOKEN); traffic needs push access"
            elif err == "HTTP 403":
                why = "token lacks permission to read traffic (needs push/admin access); " + err
            else:
                why = err
            traffic[key] = U
            reasons["traffic." + key] = why
        else:
            traffic[key] = data
    result["traffic"] = traffic
    result["traffic_note"] = (
        "GitHub keeps traffic for only the last 14 days. Clones include bots and mirrors; "
        "they are not a count of users."
    )

    # --- Pages (owner-readable; public sites are also checked by HTTP) -----------------------------
    pages, err = api(cfg, token, "/pages")
    if pages is None:
        fail("pages", "pages endpoint: " + err + (" (404 usually means Pages is not enabled)" if err == "HTTP 404" else ""))
    else:
        result["pages"] = {"status": pages.get("status"), "html_url": pages.get("html_url"),
                           "build_type": pages.get("build_type")}
    status, err = c.http_status(cfg["repo"]["site_url"], cfg, method="GET")
    if status is None:
        fail("website_http_status", err)
    else:
        result["website_http_status"] = status
    return result


def summarize(m):
    def show(v):
        return v if v != U else "unavailable"

    print("Repository: %s   (collected %s)" % (m["repository"], m["collected_at"]))
    print("  stars:      %s" % show(m.get("stars", U)))
    print("  forks:      %s" % show(m.get("forks", U)))
    print("  watchers:   %s" % show(m.get("watchers", U)))
    print("  open issues:%s" % (" " + str(show(m.get("open_issues", U)))))
    print("  topics:     %s" % (len(m["topics"]) if isinstance(m.get("topics"), list) else "unavailable"))
    print("  homepage:   %s" % (m.get("homepage") or "(empty)" if m.get("homepage") != U else "unavailable"))
    print("  releases:   %s" % (len(m["releases"]) if isinstance(m.get("releases"), list) else "unavailable"))
    print("  total asset downloads: %s" % show(m.get("total_asset_downloads", U)))
    if isinstance(m.get("releases"), list):
        for rel in m["releases"]:
            for a in rel["assets"]:
                print("    %-6s %-28s %s downloads" % (rel["tag"], a["name"], a["download_count"]))
    t = m.get("traffic", {})
    for key in ("views", "clones"):
        v = t.get(key, U) if isinstance(t, dict) else U
        if isinstance(v, dict):
            print("  traffic %-6s count=%s uniques=%s (14-day window)" % (key + ":", v.get("count"), v.get("uniques")))
        else:
            print("  traffic %-6s unavailable" % (key + ":"))
    print("  website HTTP status: %s" % show(m.get("website_http_status", U)))
    if m["unavailable_reasons"]:
        print("Unavailable details:")
        for key, why in m["unavailable_reasons"].items():
            print("  - %s: %s" % (key, why))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--config", help="path to config.json (default: tools/growth/config.json)")
    ap.add_argument("--out", help="output JSON path (default: <output_dir>/metrics-YYYY-MM-DD.json)")
    ap.add_argument("--offline", action="store_true", help="do not call any network API")
    ap.add_argument("--quiet", action="store_true", help="do not print the summary")
    args = ap.parse_args(argv)

    cfg = c.load_config(args.config)
    metrics = collect(cfg, offline=args.offline)
    out = Path(args.out) if args.out else c.output_dir(cfg) / ("metrics-%s.json" % c.today_utc())
    out.parent.mkdir(parents=True, exist_ok=True)
    c.write_json(out, metrics)
    if not args.quiet:
        summarize(metrics)
    print("Wrote %s" % out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
