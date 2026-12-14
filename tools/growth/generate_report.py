#!/usr/bin/env python3
"""Generate a Markdown growth report from collected metrics and the audit result.

Inputs (JSON, produced by collect_metrics.py and audit_repository.py):
    --metrics PATH   default: newest tools/growth/output/metrics-*.json
    --audit PATH     default: newest tools/growth/output/audit-*.json
    --previous PATH  optional earlier metrics file; deltas are shown only when both values are real numbers

Output: tools/growth/output/report-YYYY-MM-DD.md (or --out). With --github-summary the report is also appended
to $GITHUB_STEP_SUMMARY when that variable is set (GitHub Actions job summary).

Rules: unavailable data is printed as "unavailable", never 0. Nothing here claims causation, rankings, or
predictions; the health score is a custom checklist score.

Standard library only.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _common as c  # noqa: E402

U = c.UNAVAILABLE


def newest(out_dir, prefix):
    files = sorted(out_dir.glob(prefix + "-*.json"))
    return files[-1] if files else None


def load(path):
    if not path:
        return None
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def fmt(v):
    return "unavailable" if v is None or v == U else str(v)


def is_num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def delta(cur, prev):
    if is_num(cur) and is_num(prev):
        d = cur - prev
        return " (%+d vs previous)" % d if d else " (no change)"
    return ""


def traffic_line(t, key):
    v = t.get(key, U) if isinstance(t, dict) else U
    if isinstance(v, dict):
        return "%s (14-day window): count %s, uniques %s" % (key, v.get("count"), v.get("uniques"))
    return "%s: unavailable" % key


def build(metrics, audit, previous):
    L = []
    add = L.append
    add("# Doomsday Theme growth report")
    add("")
    add("- Generated: %s" % c.now_utc_iso())
    if metrics:
        add("- Metrics collected: %s (%s)" % (metrics.get("collected_at", "unknown"), metrics.get("auth", "")))
    else:
        add("- Metrics: **unavailable** (no metrics file found)")
    add("- Health score is a **custom checklist score**, not an official ranking, and does not predict stars or downloads.")
    add("- Metrics describe what happened; they do not show why. Clone counts include bots and mirrors.")
    add("")

    add("## Repository metrics")
    add("")
    if metrics:
        prev = previous or {}
        add("| Metric | Value |")
        add("|---|---|")
        add("| Stars | %s%s |" % (fmt(metrics.get("stars")), delta(metrics.get("stars"), prev.get("stars"))))
        add("| Forks | %s%s |" % (fmt(metrics.get("forks")), delta(metrics.get("forks"), prev.get("forks"))))
        add("| Watchers | %s |" % fmt(metrics.get("watchers")))
        add("| Open issues (excluding PRs) | %s |" % fmt(metrics.get("open_issues")))
        topics = metrics.get("topics")
        add("| Topics | %s |" % (("%d: %s" % (len(topics), ", ".join(topics))) if isinstance(topics, list) else "unavailable"))
        hp = metrics.get("homepage")
        add("| Homepage URL | %s |" % ("unavailable" if hp == U or hp is None else (hp or "(empty)")))
        add("| Latest release | %s |" % fmt(metrics.get("latest_release")))
        add("| Total release-asset downloads | %s%s |" % (
            fmt(metrics.get("total_asset_downloads")), delta(metrics.get("total_asset_downloads"), prev.get("total_asset_downloads"))))
        add("| Website HTTP status | %s |" % fmt(metrics.get("website_http_status")))
        add("")
        add("### Downloads per release asset")
        add("")
        rels = metrics.get("releases")
        if isinstance(rels, list) and rels:
            add("| Release | Asset | Size (bytes) | Downloads |")
            add("|---|---|---:|---:|")
            for rel in rels:
                if not rel.get("assets"):
                    add("| %s | (no assets) | | |" % rel.get("tag"))
                for a in rel["assets"]:
                    add("| %s | %s | %s | %s |" % (rel.get("tag"), a.get("name"), a.get("size_bytes"), a.get("download_count")))
        else:
            add("unavailable")
        add("")
        add("### Traffic (GitHub keeps only the last 14 days)")
        add("")
        t = metrics.get("traffic", U)
        for key in ("views", "clones"):
            add("- " + traffic_line(t, key))
        refs = t.get("referrers") if isinstance(t, dict) else None
        if isinstance(refs, list) and refs:
            add("- Top referrers: " + ", ".join("%s (%s views, %s unique)" % (r.get("referrer"), r.get("count"), r.get("uniques")) for r in refs[:5]))
        elif not isinstance(refs, list):
            add("- Referrers: unavailable")
        reasons = metrics.get("unavailable_reasons") or {}
        if reasons:
            add("")
            add("### Why some values are unavailable")
            add("")
            for k, why in reasons.items():
                add("- `%s`: %s" % (k, why))
    else:
        add("unavailable")
    add("")

    add("## Health score (custom, 0-100)")
    add("")
    if audit:
        add("**Overall: %s / 100** (%s%% of the weight could be evaluated; %s of %s checks determinable)" % (
            fmt(audit.get("overall_score")), audit.get("weight_evaluated_percent"),
            audit.get("checks_evaluated", "unavailable"), audit.get("checks_total", "unavailable")))
        add("")
        add("| Category | Weight | Score | Pass | Fail | Unknown |")
        add("|---|---:|---:|---:|---:|---:|")
        for name, v in audit["categories"].items():
            add("| %s | %s%% | %s | %s | %s | %s |" % (name.replace("_", " "), v["weight"], fmt(v["category_score"]), v["passed"], v["failed"], v["unknown"]))
        fails = [x for x in audit.get("checks", []) if x["status"] == "fail"]
        unk = [x for x in audit.get("checks", []) if x["status"] == "unknown"]
        add("")
        add("### Failing checks (suggested work)")
        add("")
        if fails:
            for x in fails:
                add("- [%s] %s%s" % (x["category"], x["title"], (" - " + x["detail"]) if x["detail"] else ""))
        else:
            add("None.")
        if unk:
            add("")
            add("### Unknown checks (excluded from the score)")
            add("")
            for x in unk:
                add("- [%s] %s%s" % (x["category"], x["title"], (" - " + x["detail"]) if x["detail"] else ""))
    else:
        add("unavailable (no audit file found)")
    add("")
    add("## Owner-only actions")
    add("")
    add("Posting, enabling Pages, publishing releases, and changing repository settings are manual owner actions. "
        "See `docs/growth/OWNER_ACTION_CHECKLIST.md`.")
    add("")
    return "\n".join(L)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--config")
    ap.add_argument("--metrics")
    ap.add_argument("--audit")
    ap.add_argument("--previous")
    ap.add_argument("--out")
    ap.add_argument("--github-summary", action="store_true", help="also append to $GITHUB_STEP_SUMMARY if set")
    args = ap.parse_args(argv)

    cfg = c.load_config(args.config)
    out_dir = c.output_dir(cfg)
    metrics = load(args.metrics or newest(out_dir, "metrics"))
    audit = load(args.audit or newest(out_dir, "audit"))
    previous = load(args.previous)

    text = build(metrics, audit, previous)
    out = Path(args.out) if args.out else out_dir / ("report-%s.md" % c.today_utc())
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8", newline="\n")
    print("Wrote %s" % out)
    if args.github_summary and os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as fh:
            fh.write(text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
