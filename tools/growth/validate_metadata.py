#!/usr/bin/env python3
"""Validate project metadata for consistency (offline, deterministic).

Checks:
  * release facts agree across build.sh, website/build.py, README.md, SECURITY.md
    (version, APK SHA-256, APK size in bytes)
  * website SEO metadata for each built HTML page: <title> length, meta description length, canonical URL,
    exactly one <h1>, Open Graph title/description/image, images with alt text
  * sitemap.xml URLs correspond to built pages; robots.txt references the sitemap
  * site.webmanifest and JSON-LD blocks are valid JSON
  * AndroidManifest.xml declares no INTERNET permission (the README/PRIVACY claim depends on it)
  * optional: --metrics file -> GitHub topics/homepage present

Exit code 1 if any error is found. Warnings never fail the run.

Standard library only.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _common as c  # noqa: E402


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = ""
        self._in_title = False
        self.h1 = 0
        self.meta = {}
        self.canonical = None
        self.jsonld = []
        self._in_jsonld = False
        self._buf = ""
        self.imgs_missing_alt = []

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == "title":
            self._in_title = True
        elif tag == "h1":
            self.h1 += 1
        elif tag == "meta":
            key = d.get("name") or d.get("property")
            if key:
                self.meta[key] = d.get("content", "")
        elif tag == "link" and d.get("rel") == "canonical":
            self.canonical = d.get("href")
        elif tag == "script" and d.get("type") == "application/ld+json":
            self._in_jsonld = True
            self._buf = ""
        elif tag == "img" and "alt" not in d:
            self.imgs_missing_alt.append(d.get("src", "?"))

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        elif tag == "script" and self._in_jsonld:
            self._in_jsonld = False
            self.jsonld.append(self._buf)

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        if self._in_jsonld:
            self._buf += data


class Report:
    def __init__(self):
        self.errors, self.warnings = [], []

    def err(self, msg):
        self.errors.append(msg)

    def warn(self, msg):
        self.warnings.append(msg)


def find(pattern, text, flags=0):
    m = re.search(pattern, text or "", flags)
    return m.group(1) if m else None


def check_release_facts(cfg, rep):
    sources = cfg["metadata"]["version_sources"]
    build_sh = c.read_text(sources["build_sh"])
    site_build = c.read_text(sources["website_build"])
    readme = c.read_text(sources["readme"])
    security = c.read_text(sources["security"])

    sh_version = find(r"--version-name\s+([\d.]+)", build_sh)
    site_version = find(r'"version_num":\s*"([\d.]+)"', site_build)
    readme_version = find(r"Latest release:\s*\*\*v([\d.]+)\*\*", readme)
    security_version = find(r"\|\s*([\d.]+) \(latest release\)", security)
    versions = {"build.sh": sh_version, "website/build.py": site_version, "README.md": readme_version,
                "SECURITY.md": security_version}
    missing = [k for k, v in versions.items() if v is None]
    for k in missing:
        rep.warn("could not extract version from %s" % k)
    found = {v for v in versions.values() if v}
    if len(found) > 1:
        rep.err("version mismatch: %s" % ", ".join("%s=%s" % kv for kv in versions.items()))

    shas = {"website/build.py": find(r'"sha256":\s*"([0-9A-Fa-f]{64})"', site_build),
            "README.md": find(r"\b([0-9A-F]{64})\b", readme)}
    sha_vals = {v.upper() for v in shas.values() if v}
    for k, v in shas.items():
        if v is None:
            rep.warn("no SHA-256 found in %s" % k)
    if len(sha_vals) > 1:
        rep.err("SHA-256 mismatch: %s" % shas)
    for doc in ("docs/INSTALLATION_SAFETY.md", "website/llms.txt"):
        text = c.read_text(doc) or ""
        m = re.findall(r"\b[0-9A-Fa-f]{64}\b", text)
        for h in m:
            if sha_vals and h.upper() not in sha_vals:
                rep.err("%s contains a different SHA-256 (%s...)" % (doc, h[:12]))

    size_site = find(r'"size_bytes":\s*"([\d,]+)"', site_build)
    size_readme = find(r"\(([\d,]{7,}) bytes\)", readme)
    if size_site and size_readme and size_site != size_readme:
        rep.err("APK size mismatch: website/build.py=%s README.md=%s" % (size_site, size_readme))


def check_manifest(rep):
    manifest = c.read_text("AndroidManifest.xml")
    if manifest is None:
        rep.err("AndroidManifest.xml not found")
    elif "android.permission.INTERNET" in manifest:
        rep.err("AndroidManifest.xml declares INTERNET but README/PRIVACY/SECURITY say it does not")


def check_pages(cfg, rep):
    site = cfg["repo"]["site_url"]
    mcfg = cfg["metadata"]
    root = c.REPO_ROOT / "website"
    pages = sorted(
        p
        for p in root.rglob("*.html")
        if "_src" not in p.parts and not p.name.startswith("google")
    )
    if not pages:
        rep.err("no built HTML pages found under website/")
        return set()
    titles, descs, urls = {}, {}, set()
    for p in pages:
        rel = p.relative_to(root).as_posix()
        parser = PageParser()
        parser.feed(p.read_text(encoding="utf-8", errors="replace"))
        title = parser.title.strip()
        desc = parser.meta.get("description", "").strip()
        is404 = rel == "404.html"
        if not title:
            rep.err("%s: missing <title>" % rel)
        elif len(title) > mcfg["title_max_length"]:
            rep.warn("%s: title is %d characters (limit %d)" % (rel, len(title), mcfg["title_max_length"]))
        if title in titles and not is404:
            rep.err("%s: duplicate title also used by %s" % (rel, titles[title]))
        titles.setdefault(title, rel)
        if not desc:
            rep.err("%s: missing meta description" % rel)
        else:
            if not mcfg["description_min_length"] <= len(desc) <= mcfg["description_max_length"]:
                rep.warn("%s: description length %d outside %d-%d" % (
                    rel, len(desc), mcfg["description_min_length"], mcfg["description_max_length"]))
            if desc in descs and not is404:
                rep.err("%s: duplicate description also used by %s" % (rel, descs[desc]))
            descs.setdefault(desc, rel)
        if parser.h1 != 1:
            rep.err("%s: expected exactly one <h1>, found %d" % (rel, parser.h1))
        if parser.imgs_missing_alt:
            rep.err("%s: images without alt: %s" % (rel, ", ".join(parser.imgs_missing_alt)))
        if not is404:
            if not parser.canonical:
                rep.err("%s: missing canonical link" % rel)
            elif not parser.canonical.startswith(site):
                rep.err("%s: canonical %s is not under %s" % (rel, parser.canonical, site))
            else:
                urls.add(parser.canonical)
            for key in ("og:title", "og:description", "og:image"):
                if not parser.meta.get(key):
                    rep.err("%s: missing %s" % (rel, key))
        for i, block in enumerate(parser.jsonld):
            try:
                json.loads(block)
            except ValueError as exc:
                rep.err("%s: JSON-LD block %d is invalid JSON (%s)" % (rel, i + 1, exc))
    return urls


def check_sitemap(cfg, rep, page_urls):
    text = c.read_text("website/sitemap.xml")
    if text is None:
        rep.err("website/sitemap.xml missing")
        return
    locs = set(re.findall(r"<loc>([^<]+)</loc>", text))
    for u in sorted(page_urls - locs):
        rep.err("sitemap.xml missing built page %s" % u)
    for u in sorted(locs - page_urls):
        rep.err("sitemap.xml lists %s which is not a built indexable page" % u)
    robots = c.read_text("website/robots.txt") or ""
    if "Sitemap:" not in robots or cfg["repo"]["site_url"] + "sitemap.xml" not in robots:
        rep.err("robots.txt does not reference the sitemap URL")
    if urlparse(cfg["repo"]["site_url"]).scheme != "https":
        rep.err("site_url must be https")


def check_webmanifest(rep):
    text = c.read_text("website/site.webmanifest")
    if text is None:
        rep.err("website/site.webmanifest missing")
        return
    try:
        data = json.loads(text)
    except ValueError as exc:
        rep.err("site.webmanifest is invalid JSON (%s)" % exc)
        return
    for icon in data.get("icons", []):
        src = icon.get("src", "")
        if src and not (c.REPO_ROOT / "website" / src.lstrip("./")).exists():
            rep.err("site.webmanifest icon not found: %s" % src)


def check_metrics(cfg, metrics_path, rep):
    try:
        m = json.loads(Path(metrics_path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        rep.warn("could not read metrics file: %s" % exc)
        return
    topics = m.get("topics")
    if isinstance(topics, list):
        if len(topics) < cfg["audit"]["min_topics"]:
            rep.warn("repository has %d topics (< %d)" % (len(topics), cfg["audit"]["min_topics"]))
    else:
        rep.warn("topics unavailable in metrics")
    hp = m.get("homepage")
    if hp == c.UNAVAILABLE or hp is None:
        rep.warn("homepage unavailable in metrics")
    elif not hp:
        rep.warn("repository homepage is empty (set it after the website is verified live)")
    elif hp.rstrip("/") != cfg["repo"]["site_url"].rstrip("/"):
        rep.warn("homepage %s differs from configured site_url" % hp)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--config")
    ap.add_argument("--metrics", help="optional metrics JSON from collect_metrics.py")
    args = ap.parse_args(argv)
    cfg = c.load_config(args.config)
    rep = Report()

    check_release_facts(cfg, rep)
    check_manifest(rep)
    urls = check_pages(cfg, rep)
    if urls:
        check_sitemap(cfg, rep, urls)
    check_webmanifest(rep)
    if args.metrics:
        check_metrics(cfg, args.metrics, rep)

    for w in rep.warnings:
        print("WARNING: " + w)
    for e in rep.errors:
        print("ERROR: " + e)
    print("%d error(s), %d warning(s)." % (len(rep.errors), len(rep.warnings)))
    return 1 if rep.errors else 0


if __name__ == "__main__":
    sys.exit(main())
