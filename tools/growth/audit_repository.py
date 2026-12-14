#!/usr/bin/env python3
"""Audit the repository and compute the custom Doomsday Theme "growth health score".

IMPORTANT: this is a custom heuristic checklist score. It is NOT an official GitHub, Google, Play Store or
search-engine ranking, and a high score does not predict stars, downloads, or search position.

Categories and weights (from config.json, sum 100):
    discoverability 20, first-time UX 20, documentation 15, security/trust 20, distribution 10, website 10,
    community 5.

Each check is PASS, FAIL, or UNKNOWN. UNKNOWN (for example "release has a checksum file" when the GitHub API
could not be reached) is excluded from the category score and listed, never treated as a pass or a fail.
A category with no determinable checks is reported as "unavailable" and its weight is redistributed in the
overall score, which is flagged with the share of the weight that could be evaluated.

Usage:
    python tools/growth/audit_repository.py                              # local-only audit
    python tools/growth/audit_repository.py --metrics tools/growth/output/metrics-2026-12-14.json
    python tools/growth/audit_repository.py --json out.json --fail-under 0   # (exit 1 if score below N)

Standard library only.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _common as c  # noqa: E402

PASS, FAIL, UNKNOWN = "pass", "fail", "unknown"


class Audit:
    def __init__(self, cfg, metrics):
        self.cfg = cfg
        self.m = metrics or {}
        self.checks = []  # dicts: category, id, title, status, detail

    def add(self, category, cid, title, status, detail=""):
        if status is True:
            status = PASS
        elif status is False:
            status = FAIL
        elif status is None:
            status = UNKNOWN
        self.checks.append({"category": category, "id": cid, "title": title, "status": status, "detail": detail})

    # metric helpers -----------------------------------------------------------------------------
    def metric(self, key):
        v = self.m.get(key, c.UNAVAILABLE)
        return None if v == c.UNAVAILABLE else v


def git_tracked_files():
    try:
        out = subprocess.run(["git", "ls-files"], cwd=str(c.REPO_ROOT), capture_output=True, text=True, timeout=30)
        if out.returncode == 0:
            return out.stdout.splitlines()
    except (OSError, subprocess.SubprocessError):
        pass
    return None


def run_website_check():
    """Run website/build.py --check. Returns (ok_or_None, detail)."""
    script = c.REPO_ROOT / "website" / "build.py"
    if not script.exists():
        return False, "website/build.py missing"
    try:
        r = subprocess.run([sys.executable, str(script), "--check"], cwd=str(c.REPO_ROOT),
                           capture_output=True, text=True, timeout=120)
    except (OSError, subprocess.SubprocessError) as exc:
        return None, "could not run: %s" % exc
    tail = (r.stdout + r.stderr).strip().splitlines()[-1:] or [""]
    return r.returncode == 0, tail[0]


def release_assets(audit):
    rels = audit.metric("releases")
    if not isinstance(rels, list):
        return None
    for rel in rels:
        if not rel.get("draft") and not rel.get("prerelease"):
            return [a["name"] for a in rel.get("assets", [])]
    return []


def run_checks(cfg, metrics, include_slow=True):
    a = Audit(cfg, metrics)
    acfg = cfg["audit"]
    readme = c.read_text(acfg["readme"]) or ""
    readme_l = readme.lower()
    manifest = c.read_text("AndroidManifest.xml") or ""
    tracked = git_tracked_files()
    site = cfg["repo"]["site_url"]

    # ------------------------------------------------------------------ discoverability (20)
    cat = "discoverability"
    topics = a.metric("topics")
    if isinstance(topics, list):
        a.add(cat, "topics", "At least %d GitHub topics" % acfg["min_topics"], len(topics) >= acfg["min_topics"],
              "%d topics" % len(topics))
    else:
        a.add(cat, "topics", "At least %d GitHub topics" % acfg["min_topics"], None, "metrics unavailable")
    desc = a.metric("description")
    a.add(cat, "description", "Repository description is set (40+ characters)",
          (bool(desc) and len(desc) >= 40) if desc is not None else None,
          "length %d" % len(desc) if desc is not None else "metrics unavailable")
    hp = a.metric("homepage")
    a.add(cat, "homepage", "Repository homepage URL set to the website",
          (bool(hp)) if hp is not None else None, hp if hp else ("empty" if hp is not None else "metrics unavailable"))
    sp = c.REPO_ROOT / acfg["social_preview_path"]
    size = c.png_size(sp)
    a.add(cat, "social_preview_asset", "Social preview image (%dx%d) exists in repo" % tuple(acfg["social_preview_size"]),
          size == tuple(acfg["social_preview_size"]) if sp.exists() else False,
          ("%dx%d" % size) if size else "missing or not a PNG")
    og = c.REPO_ROOT / acfg["og_image_path"]
    osz = c.png_size(og)
    a.add(cat, "og_image", "Open Graph image (%dx%d) exists" % tuple(acfg["og_image_size"]),
          osz == tuple(acfg["og_image_size"]) if og.exists() else False, ("%dx%d" % osz) if osz else "missing")
    a.add(cat, "readme_keywords", "README H1/intro names the product, 'live wallpaper', and 'Android'",
          bool(re.search(r"^# .*doomsday", readme, re.I | re.M)) and "live wallpaper" in readme_l and "android" in readme_l)
    a.add(cat, "readme_website_link", "README links to the website", site.rstrip("/") in readme)
    a.add(cat, "sitemap_robots", "sitemap.xml and robots.txt exist",
          c.exists("website/sitemap.xml") and c.exists("website/robots.txt"))
    a.add(cat, "llms_txt", "website/llms.txt exists (optional machine-readable summary)", c.exists("website/llms.txt"))
    st = a.metric("website_http_status")
    a.add(cat, "site_live", "Website responds with HTTP 200",
          (st == 200) if st is not None else None, "HTTP %s" % st if st is not None else "metrics unavailable")

    # ------------------------------------------------------------------ first-time UX (20)
    cat = "first_time_ux"
    a.add(cat, "download_link", "README has a direct latest-release APK download link",
          "releases/latest/download/DoomsdayTheme.apk" in readme)
    a.add(cat, "hero_image", "README starts with a hero image", readme.lstrip().startswith("<p") and "<img" in readme[:600])
    a.add(cat, "screenshots_section", "README shows screenshots", "## See it" in readme or "screenshot" in readme_l)
    imgs = re.findall(r"""(?:src=["']|!\[[^\]]*\]\()([^"')\s]+)""", readme)
    local = [i for i in imgs if not re.match(r"[a-z]+://", i)]
    missing = [i for i in local if not c.exists(i.split("#")[0].split("?")[0])]
    a.add(cat, "readme_images_exist", "All local README images exist", not missing,
          "missing: %s" % ", ".join(missing) if missing else "%d images" % len(local))
    a.add(cat, "two_install_paths", "README separates phone-only and phone + computer installs",
          "option a" in readme_l and "option b" in readme_l)
    a.add(cat, "computer_note", "README states clearly that the D-O-O-M layout needs a computer",
          "computer required" in readme_l or "needs a computer" in readme_l)
    a.add(cat, "compat_summary", "README summarizes compatibility and the tested device", "compatibility" in readme_l and "pixel 10" in readme_l)
    a.add(cat, "troubleshooting_link", "README links troubleshooting", "troubleshooting" in readme_l)
    video = [p for p in (c.REPO_ROOT / "media").rglob("*") if p.suffix.lower() in (".mp4", ".webm", ".gif")] \
        if (c.REPO_ROOT / "media").exists() else []
    a.add(cat, "real_demo_recording", "A real screen recording or GIF is published (media/)", bool(video),
          "none found (a labelled screenshot strip is used instead)" if not video else "%d file(s)" % len(video))
    a.add(cat, "dry_run", "Setup script offers a dry-run mode",
          "--dry-run" in (c.read_text("doomsday_setup.py") or ""))

    # ------------------------------------------------------------------ documentation (15)
    cat = "documentation"
    for doc in acfg["required_docs"]:
        a.add(cat, "doc:" + doc, "%s exists and is not empty" % doc, bool((c.read_text(doc) or "").strip()))
    a.add(cat, "notice", "NOTICE.md documents artwork/IP status", c.exists("NOTICE.md"))
    a.add(cat, "artwork_review", "docs/ARTWORK_REVIEW.md exists", c.exists("docs/ARTWORK_REVIEW.md"))
    a.add(cat, "growth_docs", "docs/growth/ plan and launch documents exist",
          all(c.exists("docs/growth/" + n) for n in ("GROWTH_PLAN_90_DAY.md", "OWNER_ACTION_CHECKLIST.md", "LAUNCH_KIT.md")))

    # ------------------------------------------------------------------ security / trust (20)
    cat = "security_trust"
    a.add(cat, "security_md", "SECURITY.md exists", c.exists("SECURITY.md"))
    a.add(cat, "no_internet_permission", "AndroidManifest.xml has no INTERNET permission",
          bool(manifest) and "android.permission.INTERNET" not in manifest,
          "manifest missing" if not manifest else "")
    a.add(cat, "privacy_permissions_docs", "Privacy and permissions documents exist",
          c.exists("docs/PRIVACY.md") and c.exists("docs/PERMISSIONS.md"))
    a.add(cat, "sha256_documented", "APK SHA-256 is documented in README", bool(re.search(r"\b[0-9A-F]{64}\b", readme)))
    a.add(cat, "unofficial_disclosure", "README carries the unofficial / not-affiliated disclosure",
          "unofficial" in readme_l and "not affiliated" in readme_l)
    if tracked is None:
        a.add(cat, "no_tracked_secrets", "No keystores/APKs tracked by git", None, "git not available")
    else:
        bad = [f for f in tracked if re.search(r"\.(keystore|jks|apk|idsig|pem|p12)$", f, re.I)]
        a.add(cat, "no_tracked_secrets", "No keystores/APKs tracked by git", not bad, ", ".join(bad))
    gi = c.read_text(".gitignore") or ""
    a.add(cat, "gitignore_keys", ".gitignore excludes keystores", "*.keystore" in gi and "*.jks" in gi)
    wf_text = "\n".join((c.read_text(w) or "") for w in acfg["workflows"])
    a.add(cat, "workflows_least_privilege", "Workflows declare explicit permissions",
          all("permissions:" in (c.read_text(w) or "") for w in acfg["workflows"] if c.exists(w)) and bool(wf_text))
    a.add(cat, "actions_pinned", "Third-party/GitHub actions are pinned to commit SHAs",
          bool(wf_text) and not re.search(r"uses:\s*[\w./-]+@v\d", wf_text))
    assets = release_assets(a)
    cs = acfg["expected_release_assets"]["checksums"]
    a.add(cat, "release_checksums", "Latest release attaches a checksum file",
          any(n in cs for n in assets) if assets is not None else None,
          "assets: %s" % ", ".join(assets) if assets else "metrics unavailable")

    # ------------------------------------------------------------------ distribution (10)
    cat = "distribution"
    exp = acfg["expected_release_assets"]
    a.add(cat, "release_exists", "A published (non-draft) release exists",
          (a.metric("latest_release") not in (None, "none")) if a.metric("latest_release") is not None else None)
    a.add(cat, "release_apk", "Latest release has %s" % exp["apk"], (exp["apk"] in assets) if assets is not None else None)
    a.add(cat, "release_scripts", "Latest release has the setup scripts",
          all(s in assets for s in exp["scripts"]) if assets is not None else None)
    a.add(cat, "readme_release_links", "README links to Releases and the versioned checksum",
          "releases/latest" in readme)
    a.add(cat, "changelog", "CHANGELOG.md exists with an Unreleased or latest-version section",
          "## [" in (c.read_text("CHANGELOG.md") or ""))
    a.add(cat, "build_script", "build.sh exists and SECURITY.md states its keystore is development-only",
          c.exists("build.sh") and "development" in (c.read_text("SECURITY.md") or "").lower())

    # ------------------------------------------------------------------ website (10)
    cat = "website"
    for f in acfg["website_files"]:
        a.add(cat, "file:" + f, "%s exists" % f, c.exists(f))
    a.add(cat, "pages_workflow", "Pages deploy workflow exists", c.exists(".github/workflows/pages.yml"))
    if include_slow:
        ok, detail = run_website_check()
        a.add(cat, "build_check", "website/build.py --check passes", ok, detail)
    else:
        a.add(cat, "build_check", "website/build.py --check passes", None, "skipped (--fast)")

    # ------------------------------------------------------------------ community (5)
    cat = "community"
    for f in acfg["community_files"]:
        a.add(cat, "file:" + f, "%s exists" % f, c.exists(f))
    a.add(cat, "ci_workflow", "CI workflow exists", c.exists(".github/workflows/ci.yml"))
    return a


def score(audit, weights):
    cats = {}
    for name in weights:
        rows = [x for x in audit.checks if x["category"] == name]
        passed = sum(1 for x in rows if x["status"] == PASS)
        failed = sum(1 for x in rows if x["status"] == FAIL)
        unknown = sum(1 for x in rows if x["status"] == UNKNOWN)
        determinable = passed + failed
        pct = round(100.0 * passed / determinable, 1) if determinable else None
        cats[name] = {"weight": weights[name], "passed": passed, "failed": failed, "unknown": unknown,
                      "category_score": pct if pct is not None else c.UNAVAILABLE}
    scored = {k: v for k, v in cats.items() if v["category_score"] != c.UNAVAILABLE}
    total_w = sum(v["weight"] for v in scored.values())
    overall = (sum(v["category_score"] * v["weight"] for v in scored.values()) / total_w) if total_w else None
    return {
        "overall_score": round(overall, 1) if overall is not None else c.UNAVAILABLE,
        "weight_evaluated_percent": total_w,
        "checks_evaluated": sum(1 for x in audit.checks if x["status"] != UNKNOWN),
        "checks_total": len(audit.checks),
        "categories": cats,
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--config")
    ap.add_argument("--metrics", help="metrics JSON from collect_metrics.py (enables API-based checks)")
    ap.add_argument("--json", help="write full audit JSON here (default: <output_dir>/audit-YYYY-MM-DD.json)")
    ap.add_argument("--fast", action="store_true", help="skip running website/build.py --check")
    ap.add_argument("--fail-under", type=float, default=None, help="exit 1 if the overall score is below this value")
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args(argv)

    cfg = c.load_config(args.config)
    weights = cfg["score"]["weights"]
    if sum(weights.values()) != 100:
        print("config error: score weights must sum to 100", file=sys.stderr)
        return 2
    metrics = None
    if args.metrics:
        try:
            metrics = json.loads(Path(args.metrics).read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            print("warning: could not read metrics file (%s); API-based checks will be UNKNOWN" % exc, file=sys.stderr)

    audit = run_checks(cfg, metrics, include_slow=not args.fast)
    result = score(audit, weights)
    result.update({
        "generated_at": c.now_utc_iso(),
        "disclaimer": "Custom heuristic score. Not an official GitHub, Google, or Play ranking.",
        "metrics_used": bool(metrics),
        "checks": audit.checks,
    })
    out = Path(args.json) if args.json else c.output_dir(cfg) / ("audit-%s.json" % c.today_utc())
    out.parent.mkdir(parents=True, exist_ok=True)
    c.write_json(out, result)

    if not args.quiet:
        print("Doomsday Theme growth health score (custom heuristic, not an official ranking)")
        print("-" * 72)
        for name, v in result["categories"].items():
            print("%-16s weight %2d%%  score %-11s pass %d / fail %d / unknown %d" % (
                name, v["weight"], v["category_score"] if v["category_score"] == c.UNAVAILABLE else "%.1f" % v["category_score"],
                v["passed"], v["failed"], v["unknown"]))
        print("-" * 72)
        print("OVERALL: %s / 100   (%d%% of weight evaluated; %d of %d checks determinable)" % (
            result["overall_score"], result["weight_evaluated_percent"], result["checks_evaluated"], result["checks_total"]))
        fails = [x for x in audit.checks if x["status"] == FAIL]
        unk = [x for x in audit.checks if x["status"] == UNKNOWN]
        if fails:
            print("\nFailing checks:")
            for x in fails:
                print("  [%s] %s%s" % (x["category"], x["title"], (" -- " + x["detail"]) if x["detail"] else ""))
        if unk:
            print("\nUnknown (excluded from score):")
            for x in unk:
                print("  [%s] %s%s" % (x["category"], x["title"], (" -- " + x["detail"]) if x["detail"] else ""))
    print("Wrote %s" % out)
    if args.fail_under is not None and result["overall_score"] != c.UNAVAILABLE and result["overall_score"] < args.fail_under:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
