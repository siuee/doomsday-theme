# Doomsday Theme website

Static, dependency-free website for [Doomsday Theme](https://github.com/siuee/doomsday-theme), intended for
**https://siuee.github.io/doomsday-theme/**. Unofficial fan project; not affiliated with Marvel or Disney.

- Plain HTML, one CSS file, one small JS file. No framework, no trackers, no third-party requests.
- Fonts (Syne, DM Sans; SIL Open Font License) are self-hosted in `assets/fonts/`.
- Built HTML is committed, so GitHub Pages can serve this folder with no build step.

## Preview locally

From the repository root:

```bash
npx serve website
# or
python -m http.server 8000 --directory website
```

Then open the printed address (for example http://localhost:3000 or http://localhost:8000).
Internal links are relative, so the site works at any base path, including the local root and `/doomsday-theme/`.

Note: `404.html` can be served from any URL depth, so it uses the absolute base `/doomsday-theme/`. It will look
unstyled on a local server that serves the site from `/`; that is expected.

## Publish with GitHub Pages (owner action)

Pages must be enabled by the repository owner; nothing in this folder (or any workflow) enables it for you.
GitHub's "Deploy from a branch" option only offers `/ (root)` or `/docs`, so this site is published with the GitHub
Actions workflow that already exists in this repository: [`.github/workflows/pages.yml`](../.github/workflows/pages.yml).

1. Repository **Settings > Pages > Build and deployment > Source: GitHub Actions**.
2. Merge to `main`. The workflow runs on every push to `main` that changes `website/**`, and can also be started
   manually from the **Actions** tab (**Deploy website to GitHub Pages > Run workflow**).
3. The workflow validates the site (`python website/build.py --check`), stages the publishable files (it leaves out
   `_src/`, `build.py`, and this README), uploads them, and deploys with `actions/deploy-pages`.
4. After the site loads at https://siuee.github.io/doomsday-theme/, finish the remaining owner steps in
   [`docs/growth/OWNER_ACTION_CHECKLIST.md`](../docs/growth/OWNER_ACTION_CHECKLIST.md) (homepage URL, Search Console, Bing).

Do not paste a second copy of the workflow elsewhere; edit `pages.yml` instead. Actions in it are pinned to commit SHAs.

`website/.nojekyll` is kept so any Jekyll-based publishing path would leave the files alone.

Alternative without Actions: set Pages source to `main` / `/docs` and copy the contents of `website/` into `docs/`
(this repository already uses `docs/` for Markdown, so the Actions route is cleaner).

## Editing content

Pages are authored in `_src/pages/*.html` (front matter + body) with shared pieces in `_src/partials/`. The layout
(head, SEO tags, JSON-LD, header, footer) lives in `build.py`.

```bash
python website/build.py          # regenerate all HTML + sitemap.xml, then validate
python website/build.py --check  # validate only
```

The builder uses only the Python standard library (3.8+). It checks for exactly one `<h1>` per page, unique titles and
descriptions, images with `alt`, and broken internal links/anchors. **Commit the generated `index.html` files** along
with the sources.

Release facts (version, APK size, SHA-256, URLs) are defined once in the `VARS` block at the top of `build.py`.
When you publish a new release, update them there, update `llms.txt` and `_src/pages/changelog.html`, and rebuild.

Front matter keys: `slug`, `title`, `description`, `crumb`, `parent`, `schema` (`home`, `download` or default), `og_type`,
`priority`, `lastmod`, `nav`, `indexable`, `output`, `base`.

## Layout

```
website/
  index.html, download/, installation/, pixel-setup/, compatibility/, screenshots/,
  features/, troubleshooting/, changelog/, privacy/, security/, about/, guides/...   built pages
  404.html  robots.txt  sitemap.xml  llms.txt  site.webmanifest  favicon.ico  .nojekyll
  assets/css/main.css  assets/css/noscript.css  assets/js/main.js  assets/img/  assets/fonts/
  _src/pages/  _src/partials/  build.py  README.md
```

## Behaviour notes

- A strict `Content-Security-Policy` meta tag is set (`self` only), so there are no inline scripts or styles. Keep it that way
  when editing.
- The home-page "interactive preview" is labelled **Browser preview — not the live APK**. Only the wallpaper and the D
  page are real screenshots; pages 2-4 are simplified concept illustrations. It is off by default, respects
  `prefers-reduced-motion`, and works without JavaScript as a static image.
- The site makes no claims of ratings, reviews or download counts. The only verified device is Pixel 10 / Android 17.
- Only official GitHub release URLs are used for downloads.
