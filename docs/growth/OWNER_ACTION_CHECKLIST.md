# Owner action checklist

Everything below is a **manual owner step**. The growth-engine branch only adds files; it does not merge, enable Pages,
publish releases, change repository settings, create secrets, or post anywhere. Commands assume the
[GitHub CLI](https://cli.github.com/) (`gh`) is installed and logged in as the repository owner. Each command can also
be done in the GitHub web UI; the UI path is given where it differs.

Repository: `siuee/doomsday-theme` · Website (after Pages): <https://siuee.github.io/doomsday-theme/>

## 0. Review and merge

- [x] Review the changes on `feature/doomsday-growth-engine` (README redesign, docs, website, workflows, tools).
  Nothing in it is merged yet. Check in particular `docs/ARTWORK_REVIEW.md`.
- [x] If the branch is not yet on GitHub, push it (normal push, no force) and open a pull request:

  ```bash
  git push -u origin feature/doomsday-growth-engine
  gh pr create --base main --head feature/doomsday-growth-engine \
    --title "Growth engine: docs, website, CI, community files, growth tools" \
    --body "See CHANGELOG.md [Unreleased]."
  ```

- [x] Confirm the **CI** workflow passes on the PR (Actions tab). If it fails, run locally:
  `python -m py_compile doomsday_setup.py tools/*.py tools/growth/*.py website/build.py`, `python website/build.py`,
  `python tools/growth/check_links.py`, `python tools/growth/validate_metadata.py`.
- [x] Merge the PR when satisfied (squash or merge commit; your choice). *(PR #3 merged to main.)*

## 1. Enable GitHub Pages (needed before the website exists)

The workflow `.github/workflows/pages.yml` deploys `website/` but **cannot enable Pages itself**.

- [x] Web UI: **Settings > Pages > Build and deployment > Source: GitHub Actions**, or CLI:

  ```bash
  gh api -X POST repos/siuee/doomsday-theme/pages -f build_type=workflow
  ```

  (If Pages already exists the call returns an error; use `-X PUT` instead.)
- [x] Run the workflow: **Actions > Deploy website to GitHub Pages > Run workflow** (or push a change under `website/**`
  to `main`), or:

  ```bash
  gh workflow run pages.yml --repo siuee/doomsday-theme --ref main
  ```

- [x] Open <https://siuee.github.io/doomsday-theme/> and check: home page, `/download/`, `/sitemap.xml`, `/robots.txt`,
  and a deliberately wrong URL (the 404 page). Page deployment can take a few minutes.

## 2. Set the homepage URL (only after the site loads)

- [x] ```bash
  gh repo edit siuee/doomsday-theme --homepage "https://siuee.github.io/doomsday-theme/"
  ```

  Web UI: repository front page > gear icon next to **About** > Website.

## 3. Upload the social preview image

There is no supported API for this; it is a web-UI step.

- [x] **Settings > General > Social preview > Edit > Upload an image** and choose
  `media/social/github-social-preview.png` (1280x640). Confirm the preview by pasting the repo URL into a chat app.
  Note: the image shows the wallpaper artwork; see [ARTWORK_REVIEW.md](../ARTWORK_REVIEW.md).

## 4. Search engines

- [x] **Google Search Console**: URL-prefix property verified (HTML file) for
  `https://siuee.github.io/doomsday-theme/`; sitemap `sitemap.xml` submitted (re-check status in 1–2 days if
  "Couldn't fetch" still shows). Details in [SEARCH_CONSOLE_SETUP.md](SEARCH_CONSOLE_SETUP.md).
- [x] **Bing Webmaster Tools**: site added; `BingSiteAuth.xml` + `msvalidate.01` meta live; sitemap imported with
  **Success** (17 URLs). Formal ownership Verify button returned a transient Bing UI error — retry later from
  Settings if needed; search features already working.
- [ ] Re-check in 1-2 weeks for indexing errors. Rankings are not guaranteed and take time.

## 5. Labels

The issue forms use the labels `bug` and `enhancement` (already exist) and `compatibility` (missing). Create the
missing labels with commands (nothing needs API write access beyond your own `gh` login):

```bash
gh label create compatibility --repo siuee/doomsday-theme --color 1B653B --description "Device / Android version compatibility report"
gh label create needs-info    --repo siuee/doomsday-theme --color FBCA04 --description "Waiting for details from the reporter"
gh label create website       --repo siuee/doomsday-theme --color 0E8A16 --description "Project website / Pages"
gh label create ci            --repo siuee/doomsday-theme --color BFD4F2 --description "Workflows and automation"
gh label create security      --repo siuee/doomsday-theme --color B60205 --description "Security-related (non-sensitive) discussion"
gh label create artwork       --repo siuee/doomsday-theme --color 5319E7 --description "Artwork / IP / licensing question"
```

Existing labels you can reuse: `bug`, `documentation`, `enhancement`, `good first issue`, `help wanted`, `question`.
If a label already exists the command prints an error; that is harmless. To change one, use `gh label edit`.

## 6. Repository metadata (verify)

- [ ] Topics are currently set (20 topics at the last check on 2026-12-14). Confirm that keeping `doctor-doom` and
  `doomsday` matches your artwork decision. Edit with `gh repo edit --add-topic <t>` / `--remove-topic <t>`.
- [ ] Description reads accurately (and mentions "unofficial" if you want it visible in search results):

  ```bash
  gh repo edit siuee/doomsday-theme --description "Unofficial dark-green Doctor Doom-inspired live wallpaper for Android with optional Pixel D-O-O-M home screen setup"
  ```

  (Optional; adjust wording as you like. GitHub allows up to 350 characters.)

## 7. Optional: traffic data in weekly reports (`GROWTH_GITHUB_TOKEN`)

The **Growth monitor** workflow runs without any secret. Without one it reports traffic as `unavailable`. GitHub only
exposes views/clones/referrers to a token that can push to the repo, and the default workflow token cannot read them.

- [ ] Create a **fine-grained personal access token**: <https://github.com/settings/personal-access-tokens/new>
  - Resource owner: you; Repository access: **Only select repositories > `siuee/doomsday-theme`**
  - Repository permissions: **Metadata: Read**, and **Administration: Read** (GitHub documents this as the permission
    for traffic endpoints; if the weekly report still shows "HTTP 403" for traffic, the permission is insufficient and
    a classic token with `repo` scope is the broader fallback)
  - Expiration: short (for example 90 days); put a reminder in your calendar
  - Never put this token in a file in the repo or in an issue.
- [ ] Store it as a repository secret (the command prompts; paste the token, it is not echoed):

  ```bash
  gh secret set GROWTH_GITHUB_TOKEN --repo siuee/doomsday-theme
  ```

- [ ] Run **Actions > Growth monitor > Run workflow** and open the report artifact. If traffic still says
  `unavailable`, read the reason printed next to it.
- This is optional. You can also run `GROWTH_GITHUB_TOKEN=... python tools/growth/collect_metrics.py` locally.

## 8. Releases (owner-published only)

- [ ] For the next release, attach `SHA256SUMS.txt` next to `DoomsdayTheme.apk`:

  ```powershell
  Get-FileHash .\DoomsdayTheme.apk -Algorithm SHA256 | ForEach-Object { "$($_.Hash)  DoomsdayTheme.apk" } | Set-Content SHA256SUMS.txt
  gh release upload vX.Y SHA256SUMS.txt --repo siuee/doomsday-theme
  ```

- [ ] When shipping a new APK, update the version/size/SHA-256 in `README.md`, `SECURITY.md`, `website/build.py`
  (`VARS`), `website/llms.txt`, `docs/INSTALLATION_SAFETY.md`, and `CHANGELOG.md`; then run
  `python website/build.py` and `python tools/growth/validate_metadata.py`.
- [ ] The corrected accessibility helper description in `res/values/strings.xml` only reaches users in a **new** APK.
- [ ] Keep the signing keystore private and never commit it; the upgrade path depends on keeping the same key.

## 9. Optional: Discussions

- [ ] Enable if you want Q&A outside Issues (currently off):

  ```bash
  gh repo edit siuee/doomsday-theme --enable-discussions
  ```

  Then create categories (Q&A, Show and tell, Ideas) in the web UI. Skip this if you prefer to keep everything in Issues.

## 10. Artwork and promotion

- [ ] Read [ARTWORK_REVIEW.md](../ARTWORK_REVIEW.md) and decide on the Avengers emblem, provenance notes, and naming
  **before** promoting.
- [ ] Review [LAUNCH_KIT.md](LAUNCH_KIT.md) and [DISTRIBUTION_CHANNELS.md](DISTRIBUTION_CHANNELS.md). Post nothing until
  you have re-read each community's current rules.
- [ ] Record a real screen recording (see [CONTENT_CALENDAR.md](CONTENT_CALENDAR.md)).

## 11. Recommended repository settings (optional, owner judgment)

- [ ] **Settings > Actions > General > Workflow permissions:** "Read repository contents and packages permissions"
  (workflows in this repo declare their own permissions).
- [ ] **Settings > Branches:** protect `main` (require pull request and the `Validate tooling, website and docs` check from the CI workflow).
- [ ] **Settings > Code security:** enable **Private vulnerability reporting** so [SECURITY.md](../../SECURITY.md)'s advisory
  link works for reporters.
- [ ] **Settings > Code security:** enable Dependabot for GitHub Actions if you want pinned action SHAs updated through
  pull requests (add `.github/dependabot.yml` with the `github-actions` ecosystem; not included in this branch).

## Quick status check

```bash
python tools/growth/collect_metrics.py
python tools/growth/audit_repository.py --metrics tools/growth/output/metrics-$(date +%F).json
```

Items still failing in the audit are the remaining to-do list.
