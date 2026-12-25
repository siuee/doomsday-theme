#!/usr/bin/env python3
"""Tiny static-site builder for the Doomsday Theme website.

Stitches the shared layout (head, header, footer, JSON-LD) around the page
bodies in ``_src/pages`` and writes plain HTML into this folder, so GitHub
Pages can serve ``website/`` with no build step. Both the sources and the
generated HTML are committed.

Usage (from the repository root or from this folder):

    python website/build.py            # build + validate
    python website/build.py --check    # validate only (no files written)

Standard library only. Python 3.8+.

Link strategy: every internal link in normal pages is *relative* (computed from
the page depth), so the site works unchanged at
https://siuee.github.io/doomsday-theme/ and under ``npx serve website``.
``404.html`` is the one exception: it can be served from any path, so it uses
the absolute base ``/doomsday-theme/``.
"""

from __future__ import annotations

import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "_src"
PAGES = SRC / "pages"
PARTIALS = SRC / "partials"

SITE = "https://siuee.github.io/doomsday-theme/"
REPO = "https://github.com/siuee/doomsday-theme"
OG_IMAGE = SITE + "assets/img/og-1200x630.png"
OG_ALT = "Doomsday Theme: dark-green Doctor Doom-inspired live wallpaper for Android home and lock screens."
DEFAULT_LASTMOD = "2026-12-14"

VARS = {
    "site": SITE,
    "repo": REPO,
    "releases": REPO + "/releases",
    "releases_latest": REPO + "/releases/latest",
    "apk_url": REPO + "/releases/latest/download/DoomsdayTheme.apk",
    "issues": REPO + "/issues",
    "license_url": REPO + "/blob/main/LICENSE",
    "notice_url": REPO + "/blob/main/NOTICE.md",
    "security_md_url": REPO + "/blob/main/SECURITY.md",
    "advisory_url": REPO + "/security/advisories/new",
    "version": "v3.1",
    "version_num": "3.1",
    "size_mib": "1.65 MiB",
    "size_bytes": "1,733,486",
    "sha256": "5E6D161C8D431EEA963F6133356CF455501B184EA98087A7D8D9478FD1C800B4",
    "script_py": REPO + "/releases/latest/download/doomsday_setup.py",
    "script_bat": REPO + "/releases/latest/download/doomsday_setup.bat",
}

NAV = [
    ("features", "Features", "features/"),
    ("screenshots", "Screenshots", "screenshots/"),
    ("installation", "Installation", "installation/"),
    ("pixel-setup", "Pixel setup", "pixel-setup/"),
    ("guides", "Guides", "guides/"),
]

CSP = (
    "default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; "
    "font-src 'self'; connect-src 'none'; object-src 'none'; base-uri 'self'; form-action 'none'"
)


# --------------------------------------------------------------------------
# Loading
# --------------------------------------------------------------------------
def parse_front_matter(text: str, path: Path):
    m = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
    if not m:
        raise SystemExit(f"{path}: missing front matter")
    meta = {}
    for line in m.group(1).splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        key, _, value = line.partition(":")
        meta[key.strip()] = value.strip()
    return meta, text[m.end():]


def load_partials():
    return {p.stem: p.read_text(encoding="utf-8") for p in sorted(PARTIALS.glob("*.html"))}


def load_pages():
    pages = []
    for path in sorted(PAGES.glob("*.html")):
        meta, body = parse_front_matter(path.read_text(encoding="utf-8"), path)
        meta.setdefault("slug", "")
        meta["_body"] = body
        meta["_file"] = path.name
        pages.append(meta)
    return pages


# --------------------------------------------------------------------------
# Rendering helpers
# --------------------------------------------------------------------------
def esc(s: str) -> str:
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;"))


def page_url(slug: str) -> str:
    return SITE + (slug + "/" if slug else "")


def base_for(page) -> str:
    if "base" in page:
        return page["base"]
    depth = len([p for p in page["slug"].split("/") if p])
    return "../" * depth if depth else "./"


def crumbs_for(page, by_slug):
    """Return [(label, slug)] from Home to this page."""
    if page["slug"] == "":
        return [("Home", "")]
    trail = [("Home", "")]
    parent = page.get("parent")
    if parent:
        trail.append((by_slug[parent]["crumb"], parent))
    trail.append((page["crumb"], page["slug"]))
    return trail


def breadcrumb_html(page, by_slug, base):
    items = []
    trail = crumbs_for(page, by_slug)
    for i, (label, slug) in enumerate(trail):
        last = i == len(trail) - 1
        if last:
            items.append(f'<li><span aria-current="page">{esc(label)}</span></li>')
        else:
            href = base + (slug + "/" if slug else "")
            items.append(f'<li><a href="{href}">{esc(label)}</a></li>')
    return '<nav class="breadcrumb" aria-label="Breadcrumb"><ol>' + "".join(items) + "</ol></nav>"


def nav_html(page, base):
    cur = page.get("nav", "")
    items = []
    for key, label, href in NAV:
        aria = ' aria-current="page"' if key == cur else ""
        items.append(f'<li><a href="{base}{href}"{aria}>{label}</a></li>')
    dl_aria = ' aria-current="page"' if cur == "download" else ""
    items.append(f'<li><a class="btn btn-primary" href="{base}download/"{dl_aria}>Download</a></li>')
    return "\n          ".join(items)


def jsonld(page, by_slug):
    url = page_url(page["slug"])
    site_id = SITE + "#website"
    graph = []
    kind = page.get("schema", "page")
    if kind in ("home", "download"):
        graph.append({
            "@type": "WebSite",
            "@id": site_id,
            "url": SITE,
            "name": "Doomsday Theme",
            "description": "Unofficial dark-green cinematic live wallpaper and Pixel customization for Android.",
            "inLanguage": "en",
        })
    webpage = {
        "@type": "WebPage",
        "@id": url + "#webpage",
        "url": url,
        "name": page["title"],
        "description": page["description"],
        "inLanguage": "en",
        "isPartOf": {"@id": site_id},
        "breadcrumb": {"@id": url + "#breadcrumb"},
        "primaryImageOfPage": {"@type": "ImageObject", "url": OG_IMAGE, "width": 1200, "height": 630},
        "dateModified": page.get("lastmod", DEFAULT_LASTMOD),
    }
    if kind in ("home", "download"):
        webpage["about"] = {"@id": SITE + "#app"}
    graph.append(webpage)
    if kind not in ("home", "download"):
        graph.insert(0, {
            "@type": "WebSite", "@id": site_id, "url": SITE, "name": "Doomsday Theme", "inLanguage": "en",
        })
    trail = crumbs_for(page, by_slug)
    graph.append({
        "@type": "BreadcrumbList",
        "@id": url + "#breadcrumb",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": label, "item": page_url(slug)}
            for i, (label, slug) in enumerate(trail)
        ],
    })
    if kind in ("home", "download"):
        graph.append({
            "@type": "SoftwareApplication",
            "@id": SITE + "#app",
            "name": "Doomsday Theme",
            "alternateName": "DoomsdayTheme.apk",
            "description": "Unofficial dark-green live wallpaper for Android with optional Pixel home-screen setup.",
            "applicationCategory": "UtilitiesApplication",
            "operatingSystem": "Android 8.1 or later",
            "softwareVersion": VARS["version_num"],
            "fileSize": VARS["size_mib"],
            "downloadUrl": VARS["apk_url"],
            "url": SITE,
            "image": OG_IMAGE,
            "screenshot": [
                SITE + "assets/img/wallpaper-preview.gif",
                SITE + "assets/img/home-preview.gif",
                SITE + "assets/img/wallpaper-preview.png",
                SITE + "assets/img/home-preview.png",
            ],
            "permissions": "No permissions declared; no INTERNET permission.",
            "isAccessibleForFree": True,
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD", "url": VARS["apk_url"]},
            "author": {"@type": "Person", "name": "siuee", "url": "https://github.com/siuee"},
            "sameAs": [REPO],
        })
    data = {"@context": "https://schema.org", "@graph": graph}
    return json.dumps(data, indent=2, ensure_ascii=False).replace("</", "<\\/")


def head_html(page, by_slug, base):
    title = esc(page["title"])
    desc = esc(page["description"])
    indexable = page.get("indexable", "true") != "false"
    url = page_url(page["slug"])
    og_type = page.get("og_type", "website")
    lines = [
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f"<title>{title}</title>",
        f'<meta name="description" content="{desc}">',
    ]
    if indexable:
        lines += [f'<link rel="canonical" href="{url}">',
                  '<meta name="robots" content="index, follow, max-image-preview:large">']
    else:
        lines += ['<meta name="robots" content="noindex, follow">']
    lines += [
        '<meta name="theme-color" content="#080D0A">',
        '<meta name="color-scheme" content="dark">',
        '<meta name="referrer" content="strict-origin-when-cross-origin">',
        f'<meta http-equiv="Content-Security-Policy" content="{CSP}">',
        '<meta name="author" content="siuee">',
        # Google Search Console URL-prefix ownership (home page is enough)
        '<meta name="google-site-verification" content="K_kygqKs9H5vrk16TPNbf0CmurxrosB1KZoPXf_NkY0" />',
        # Bing Webmaster Tools ownership
        '<meta name="msvalidate.01" content="3441B94791B851D1E1FA76ED0E0C6826" />',
    ]
    if indexable:
        lines += [
            '<meta property="og:site_name" content="Doomsday Theme">',
            '<meta property="og:locale" content="en_US">',
            f'<meta property="og:type" content="{og_type}">',
            f'<meta property="og:title" content="{title}">',
            f'<meta property="og:description" content="{desc}">',
            f'<meta property="og:url" content="{url}">',
            f'<meta property="og:image" content="{OG_IMAGE}">',
            '<meta property="og:image:width" content="1200">',
            '<meta property="og:image:height" content="630">',
            f'<meta property="og:image:alt" content="{esc(OG_ALT)}">',
            '<meta name="twitter:card" content="summary_large_image">',
            f'<meta name="twitter:title" content="{title}">',
            f'<meta name="twitter:description" content="{desc}">',
            f'<meta name="twitter:image" content="{OG_IMAGE}">',
            f'<meta name="twitter:image:alt" content="{esc(OG_ALT)}">',
        ]
    lines += [
        f'<link rel="icon" href="{base}favicon.ico" sizes="16x16 32x32 48x48">',
        f'<link rel="icon" type="image/png" href="{base}assets/img/favicon.png" sizes="64x64">',
        f'<link rel="apple-touch-icon" href="{base}assets/img/logo-192.png">',
        f'<link rel="manifest" href="{base}site.webmanifest">',
        f'<link rel="preload" href="{base}assets/fonts/syne-latin.woff2" as="font" type="font/woff2" crossorigin>',
        f'<link rel="preload" href="{base}assets/fonts/dm-sans-latin.woff2" as="font" type="font/woff2" crossorigin>',
        f'<link rel="stylesheet" href="{base}assets/css/main.css">',
        f'<noscript><link rel="stylesheet" href="{base}assets/css/noscript.css"></noscript>',
        f'<script src="{base}assets/js/main.js" defer></script>',
    ]
    if indexable:
        lines.append('<script type="application/ld+json">\n' + jsonld(page, by_slug) + "\n</script>")
    return "\n".join(lines)


HEADER = """<a class="skip-link" href="#main">Skip to main content</a>
<header class="site-header">
  <div class="container header-inner">
    <a class="brand" href="{base}" aria-label="Doomsday Theme home">
      <img src="{base}assets/img/logo-192.png" alt="" width="34" height="34">
      <span>Doomsday Theme</span>
    </a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">
      <span class="bars" aria-hidden="true"></span><span>Menu</span>
    </button>
    <nav class="site-nav" id="site-nav" aria-label="Primary">
      <ul>
          {nav}
      </ul>
    </nav>
  </div>
</header>"""

FOOTER = """<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div class="footer-about">
        <h2>Doomsday Theme</h2>
        <p>A dark-green, Doctor Doom-inspired live wallpaper and optional Pixel customization for Android. Open-source code, no root, no INTERNET permission.</p>
        <p><strong>Unofficial fan project.</strong> Not affiliated with, endorsed by or sponsored by Marvel or Disney.</p>
      </div>
      <nav aria-label="Product">
        <h2>Product</h2>
        <ul>
          <li><a href="{base}features/">Features</a></li>
          <li><a href="{base}screenshots/">Screenshots</a></li>
          <li><a href="{base}download/">Download</a></li>
          <li><a href="{base}changelog/">Changelog</a></li>
          <li><a href="{base}about/">About</a></li>
        </ul>
      </nav>
      <nav aria-label="Help">
        <h2>Help</h2>
        <ul>
          <li><a href="{base}installation/">Installation</a></li>
          <li><a href="{base}pixel-setup/">Pixel setup</a></li>
          <li><a href="{base}compatibility/">Compatibility</a></li>
          <li><a href="{base}troubleshooting/">Troubleshooting</a></li>
          <li><a href="{base}guides/">Guides</a></li>
        </ul>
      </nav>
      <nav aria-label="Project">
        <h2>Project</h2>
        <ul>
          <li><a href="{repo}">GitHub repository</a></li>
          <li><a href="{releases}">Releases</a></li>
          <li><a href="{license_url}">License (MIT, code)</a></li>
          <li><a href="{notice_url}">NOTICE (artwork)</a></li>
          <li><a href="{base}privacy/">Privacy</a></li>
          <li><a href="{base}security/">Security</a></li>
        </ul>
      </nav>
    </div>
    <div class="footer-legal">
      <p>Source code is released under the MIT License. The wallpaper artwork is <strong>not</strong> covered by that license; see <a href="{notice_url}">NOTICE.md</a>. &ldquo;Marvel&rdquo;, &ldquo;Doctor Doom&rdquo;, &ldquo;Avengers&rdquo; and related names and imagery belong to their respective owners.</p>
      <p>{version} &middot; {size_mib} &middot; Android 8.1+ &middot; No ads, no accounts, no tracking on this website.</p>
      <p>Made by <a href="https://portfolio-tan-three-15.vercel.app/">Sudip Koirala</a>.</p>
    </div>
  </div>
</footer>"""


FOOTER = re.sub(r"\{(\w+)\}", r"{{\1}}", FOOTER)  # footer goes through expand()


def expand(text, partials, base, extra=None):
    """Expand {{> partial}} then {{var}} tokens."""
    for _ in range(4):
        new = re.sub(r"\{\{>\s*([\w-]+)\s*\}\}", lambda m: partials[m.group(1)], text)
        if new == text:
            break
        text = new
    values = dict(VARS)
    values["base"] = base
    if extra:
        values.update(extra)

    def sub(m):
        key = m.group(1)
        if key not in values:
            raise SystemExit(f"Unknown template variable {{{{{key}}}}}")
        return values[key]

    return re.sub(r"\{\{\s*([\w-]+)\s*\}\}", sub, text)


def render_page(page, by_slug, partials):
    base = base_for(page)
    extra = {"breadcrumb": breadcrumb_html(page, by_slug, base)}
    body = expand(page["_body"], partials, base, extra)
    values = dict(VARS)
    values["base"] = base
    header = HEADER.replace("{nav}", nav_html(page, base)).replace("{base}", base)
    footer = expand(FOOTER, partials, base)
    doc = (
        "<!doctype html>\n"
        '<html lang="en">\n<head>\n'
        + head_html(page, by_slug, base)
        + "\n</head>\n<body>\n"
        + header
        + '\n<main id="main" tabindex="-1">\n'
        + body.strip()
        + "\n</main>\n"
        + footer
        + "\n</body>\n</html>\n"
    )
    return doc


def output_path(page) -> Path:
    if page.get("output"):
        return ROOT / page["output"]
    return ROOT / page["slug"] / "index.html" if page["slug"] else ROOT / "index.html"


# Preferred public sitemap order (loc-only; lastmod/priority omitted for simpler GSC fetch).
SITEMAP_ORDER = [
    "",
    "download",
    "features",
    "installation",
    "pixel-setup",
    "compatibility",
    "screenshots",
    "troubleshooting",
    "changelog",
    "guides",
    "guides/install-apk-safely",
    "guides/material-you-colors",
    "guides/verify-checksums",
    "guides/disable-accessibility-helper",
    "security",
    "privacy",
    "about",
]


def build_sitemap(pages):
    by_slug = {p["slug"]: p for p in pages if p.get("indexable", "true") != "false"}
    ordered = []
    for slug in SITEMAP_ORDER:
        if slug in by_slug:
            ordered.append(by_slug.pop(slug))
    ordered.extend(sorted(by_slug.values(), key=lambda p: p["slug"]))
    rows = []
    for p in ordered:
        rows.append(
            "  <url>\n"
            f"    <loc>{page_url(p['slug'])}</loc>\n"
            "  </url>"
        )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n\n'
        + "\n\n".join(rows)
        + "\n\n</urlset>\n"
    )


# --------------------------------------------------------------------------
# Validation
# --------------------------------------------------------------------------
class Scan(HTMLParser):
    def __init__(self):
        super().__init__()
        self.h1 = 0
        self.links = []
        self.ids = set()
        self.imgs_without_alt = 0
        self.title = ""
        self._in_title = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "h1":
            self.h1 += 1
        if tag == "title":
            self._in_title = True
        if "id" in a:
            self.ids.add(a["id"])
        if tag == "img" and "alt" not in a:
            self.imgs_without_alt += 1
        for k in ("href", "src"):
            if k in a and a[k]:
                self.links.append(a[k])

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data


def validate(pages, rendered):
    errors, warnings = [], []
    slugs = {p["slug"] for p in pages}
    titles, descs = {}, {}
    scans = {}
    for page, html in rendered:
        name = page.get("output") or (page["slug"] or "index") + "/"
        s = Scan()
        s.feed(html)
        scans[name] = (page, s, html)
        if s.h1 != 1:
            errors.append(f"{name}: expected exactly one <h1>, found {s.h1}")
        if s.imgs_without_alt:
            errors.append(f"{name}: {s.imgs_without_alt} <img> without alt")
        if page.get("indexable", "true") != "false":
            titles.setdefault(page["title"], []).append(name)
            descs.setdefault(page["description"], []).append(name)
            if not 50 <= len(page["description"]) <= 170:
                warnings.append(f"{name}: description length {len(page['description'])}")
            if len(page["title"]) > 75:
                warnings.append(f"{name}: title length {len(page['title'])}")
    for t, n in titles.items():
        if len(n) > 1:
            errors.append(f"duplicate title {t!r}: {n}")
    for d, n in descs.items():
        if len(n) > 1:
            errors.append(f"duplicate description: {n}")

    for name, (page, s, html) in scans.items():
        out_dir = output_path(page).parent
        for link in s.links:
            if re.match(r"^(https?:|mailto:|data:|tel:)", link):
                if link.startswith("http://"):
                    errors.append(f"{name}: insecure link {link}")
                continue
            if link.startswith("#"):
                if link[1:] and link[1:] not in s.ids:
                    errors.append(f"{name}: missing anchor {link}")
                continue
            if link.startswith("/doomsday-theme/"):
                target = ROOT / link[len("/doomsday-theme/"):]
            elif link.startswith("/"):
                errors.append(f"{name}: root-absolute link outside base path: {link}")
                continue
            else:
                target = out_dir / link
            path = str(target).split("#")[0].split("?")[0]
            p = Path(path)
            if path.endswith(("/", "\\")) or p.is_dir():
                # Folder link: must be a known page (works in --check mode too).
                rel = p.resolve().relative_to(ROOT).as_posix()
                rel = "" if rel == "." else rel
                if rel not in slugs:
                    errors.append(f"{name}: broken page link {link}")
            elif not p.exists():
                errors.append(f"{name}: broken link {link}")
    return errors, warnings


# --------------------------------------------------------------------------
def main(argv):
    check_only = "--check" in argv
    partials = load_partials()
    pages = load_pages()
    by_slug = {p["slug"]: p for p in pages}
    rendered = [(p, render_page(p, by_slug, partials)) for p in pages]

    if not check_only:
        for page, html in rendered:
            out = output_path(page)
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(html, encoding="utf-8", newline="\n")
        (ROOT / "sitemap.xml").write_text(build_sitemap(pages), encoding="utf-8", newline="\n")
        print(f"Built {len(rendered)} pages + sitemap.xml")

    errors, warnings = validate(pages, rendered)
    for w in warnings:
        print("warning:", w)
    for e in errors:
        print("ERROR:", e)
    if errors:
        return 1
    print("Validation passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
