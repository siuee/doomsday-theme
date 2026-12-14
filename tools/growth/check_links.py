#!/usr/bin/env python3
"""Check links and images in the repository's Markdown files.

Default (offline, deterministic - used by CI):
    * every relative Markdown link/image target and every HTML <img src>/<a href> in Markdown must exist
    * every relative link with a #fragment pointing at a .md file must match a heading in that file

Optional:
    --images-only    only check images (README hero/screenshots etc.)
    --external       also issue HEAD/GET requests for http(s) links (network; never run by default in CI)

Exit code 1 if any local link is broken. External failures are reported but only fail the run with
--strict-external, because remote sites can be temporarily down.

Standard library only.
"""

from __future__ import annotations

import argparse
import re
import sys
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _common as c  # noqa: E402

MD_LINK = re.compile(r"(!?)\[[^\]]*\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
HTML_SRC = re.compile(r"""<img\b[^>]*?\bsrc=["']([^"']+)["']""", re.I)
HTML_HREF = re.compile(r"""<a\b[^>]*?\bhref=["']([^"']+)["']""", re.I)
FENCE = re.compile(r"^(```|~~~)")


def slugify(heading):
    """GitHub-style heading anchor."""
    s = heading.strip().lower()
    s = re.sub(r"[`*_~]", "", s)
    s = re.sub(r"[^\w\- ]", "", s, flags=re.UNICODE)
    return s.replace(" ", "-")


def anchors_of(path, cache={}):
    if path not in cache:
        found = set()
        counts = {}
        in_fence = False
        try:
            for line in Path(path).read_text(encoding="utf-8", errors="replace").splitlines():
                if FENCE.match(line.strip()):
                    in_fence = not in_fence
                    continue
                if in_fence:
                    continue
                m = re.match(r"^#{1,6}\s+(.*?)\s*#*\s*$", line)
                if m:
                    base = slugify(m.group(1))
                    n = counts.get(base, 0)
                    counts[base] = n + 1
                    found.add(base if n == 0 else "%s-%d" % (base, n))
        except OSError:
            pass
        cache[path] = found
    return cache[path]


def iter_markdown(cfg):
    seen = set()
    for entry in cfg["links"]["markdown_roots"]:
        p = c.REPO_ROOT / entry
        files = [p] if p.is_file() else sorted(p.rglob("*.md")) if p.is_dir() else []
        for f in files:
            if f not in seen:
                seen.add(f)
                yield f


def extract(text):
    """Yield (kind, target, line_number) for links found outside fenced code blocks."""
    in_fence = False
    for no, line in enumerate(text.splitlines(), 1):
        if FENCE.match(line.strip()):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        line_nocode = re.sub(r"`[^`]*`", "", line)
        for m in MD_LINK.finditer(line_nocode):
            yield ("image" if m.group(1) else "link", m.group(2), no)
        for m in HTML_SRC.finditer(line_nocode):
            yield ("image", m.group(1), no)
        for m in HTML_HREF.finditer(line_nocode):
            yield ("link", m.group(1), no)


def check_local(md_file, kind, target):
    """Return an error string or None."""
    t = urllib.parse.unquote(target)
    path_part, _, fragment = t.partition("#")
    path_part = path_part.split("?")[0]
    if not path_part:
        dest = md_file
    elif path_part.startswith("/"):
        dest = c.REPO_ROOT / path_part.lstrip("/")
    else:
        dest = (md_file.parent / path_part).resolve()
    if not dest.exists():
        return "missing target: %s" % target
    if fragment and dest.suffix.lower() == ".md" and fragment not in anchors_of(str(dest)):
        return "missing anchor #%s in %s" % (fragment, dest.name)
    return None


def check_external(url, cfg):
    status, err = c.http_status(url, cfg, timeout=cfg["links"].get("external_timeout_seconds", 15), method="HEAD")
    if status in (403, 405, 501):  # some servers reject HEAD
        status, err = c.http_status(url, cfg, timeout=cfg["links"].get("external_timeout_seconds", 15), method="GET")
    if status is None:
        return "unreachable: %s" % err
    if status >= 400:
        return "HTTP %d" % status
    return None


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--config")
    ap.add_argument("--images-only", action="store_true", help="only check images")
    ap.add_argument("--external", action="store_true", help="also check http(s) links over the network")
    ap.add_argument("--strict-external", action="store_true", help="fail the run on external link problems")
    args = ap.parse_args(argv)

    cfg = c.load_config(args.config)
    ignore = tuple(cfg["links"].get("external_ignore_prefixes", []))
    broken, external_problems, checked, externals = [], [], 0, {}

    for md in iter_markdown(cfg):
        rel = md.relative_to(c.REPO_ROOT)
        text = md.read_text(encoding="utf-8", errors="replace")
        for kind, target, line in extract(text):
            if args.images_only and kind != "image":
                continue
            if target.startswith(("mailto:", "tel:", "javascript:")):
                continue
            if re.match(r"https?://", target):
                if args.external and not target.startswith(ignore):
                    externals.setdefault(target, []).append("%s:%d" % (rel, line))
                continue
            if target.startswith("#") and kind == "link" and len(target) == 1:
                continue
            checked += 1
            err = check_local(md, kind, target)
            if err:
                broken.append("%s:%d [%s] %s" % (rel, line, kind, err))

    if args.external:
        for url, where in sorted(externals.items()):
            err = check_external(url, cfg)
            if err:
                external_problems.append("%s -> %s (%s)" % (where[0], url, err))

    print("Checked %d local link/image targets." % checked)
    if args.external:
        print("Checked %d external URLs." % len(externals))
    if broken:
        print("\nBROKEN LOCAL LINKS (%d):" % len(broken))
        for b in broken:
            print("  " + b)
    if external_problems:
        print("\nEXTERNAL LINK PROBLEMS (%d):" % len(external_problems))
        for p in external_problems:
            print("  " + p)
    if not broken and not external_problems:
        print("OK")
    if broken or (args.strict_external and external_problems):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
