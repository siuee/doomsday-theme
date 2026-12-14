# Artwork and IP review (for the owner)

**Review date:** 2026-12-14 · **Reviewer:** automated repository audit, visual inspection of the files listed below.
**This is not legal advice.** It lists what is in the repository so that you can decide how much risk you accept
before promoting the project more widely. Promotion makes the project more visible to rights holders as well as users.

## Summary

| Area | Risk (author's judgment) | Why |
|---|---|---|
| Core wallpaper artwork shows the **Avengers "A" logo** | **High** | A recognizable Marvel/Disney logo is the central background element of the wallpaper and appears in every preview image |
| Doctor Doom-style character depiction | Medium-High | Character likeness belongs to the rights holder, even if the image is AI-generated and fan-made |
| Use of character/franchise names in product text, topics, and keywords | Medium | "Doctor Doom", "Avengers", "Doomsday" are third-party marks; descriptive/nominative use with a disclaimer is common but not risk-free |
| App name "Doomsday Theme" | Medium | Echoes the title of an announced Marvel film |
| AI-generated image provenance | Unknown | The generator's terms and the training-data/copyright situation have not been documented in the repo |
| Third-party fonts | Low | Syne and DM Sans, SIL Open Font License, self-hosted |
| Code | Low | MIT, author-owned |
| Audio | None | No audio is shipped |

## What was inspected

### Source artwork (shipped inside the APK)

| File | Size | Contents / flags |
|---|---|---|
| `assets/doom.jpg` | 1080x2424 | The main wallpaper image: a hooded, cloaked Doctor Doom-style figure in front of a large **Avengers "A" emblem** in a ring, green stained-glass windows. Flags: character likeness; **Avengers logo (trademark)** |
| `assets/cmask.jpg` | 1080x2424 | Mask derived from the cloak area (see `tools/make_cloak.py`). Derivative of `doom.jpg` |
| `assets/plate.jpg` | 1080x2424 | Background plate derived from the same image. Derivative of `doom.jpg` |
| `res/drawable-nodpi/ic_launcher.png` | 432x432 | App icon built from the same artwork |
| `res/drawable-nodpi/thumb.jpg` | 270x606 | Wallpaper picker thumbnail from the same artwork |

### Derived marketing images (repository only, not in the APK)

All of these re-use `doom.jpg` through real app screenshots, so they carry the same flags:

- `docs/wallpaper.png`, `docs/home.png` (README screenshots)
- `media/readme-hero.png`, `media/logo.png`, `media/demo-screenshot-preview.png`
- `media/screenshots/*.png`
- `media/social/github-social-preview.png`, `media/social/open-graph-1200x630.png`
- `media/promo/*.png`
- `website/assets/img/*.png` (copies/derivatives of the above, including `og-1200x630.png` and the favicon)

The branded images state "Unofficial fan project · Not Marvel/Disney". That disclosure helps clarity but does not
replace permission.

### Text and metadata

- README, website, and docs use: "Doctor Doom-inspired", "Avengers-style ring" (the ring in the wallpaper is an
  Avengers-logo-like emblem), and "Doomsday". The disclosure appears on README, website footer/disclosure partial,
  `NOTICE.md`, and `docs/`.
- GitHub topics currently include `doctor-doom` and `doomsday`.
- `llms.txt` and structured data describe the project as unofficial.

### Not found

- No film stills, official posters, or Marvel/Disney-owned logo files were added as separate assets. (The Avengers
  emblem is only present *inside* the AI-generated wallpaper image.)
- No official audio or music.
- No claim of official status. The wording "official" appears only in negations (for example, "official project site"
  for this project's own site, "not an official *Avengers: Doomsday* product").

## Risks to understand

1. **Takedown risk is real for the logo.** A GitHub DMCA notice or a Google Play/other store complaint is more likely
   to name the Avengers emblem or character likeness than the code. A takedown could affect the repository, releases,
   and Pages site. `NOTICE.md` already states you will remove artwork on request.
2. **"AI-generated" does not clear it.** Whether the image is copyrightable by you, and whether it infringes, depends on
   jurisdiction, the generator's terms, and what it reproduced. The repo does not record the tool, prompt, or license
   terms used.
3. **Promotion increases exposure.** The launch kit and distribution docs assume you accept that. Reddit, XDA, and
   YouTube have their own IP policies and may remove posts independently of GitHub.
4. **Monetization amplifies risk.** Do not add ads, paid tiers, donations tied to the artwork, or store listings without
   re-reviewing.

## Recommended owner actions (in rough priority order)

1. **Decide whether to keep the Avengers emblem.** The lowest-effort risk reduction is a version of the wallpaper with a
   generic, original ring/emblem instead of the "A" shape (the animated ring is already a separate effect). That is a
   new release and new media; it is an owner decision, so nothing here changes it.
2. **Record provenance.** Add to `NOTICE.md`: which generator produced `assets/doom.jpg`, when, and a link to its terms
   (the current `NOTICE.md` only says "check the terms of the tool").
3. **Keep the disclosures** on every public surface and in every post. Never write "official", never use the Marvel or
   Disney logos, never use film stills, trailers, or key art, and never imply endorsement.
4. **Consider the name.** If you want less association with the film title, a more distinct name or subtitle (for
   example, "Dark-green Doom-inspired live wallpaper") reduces confusion. Renaming affects URLs, package docs, and
   search equity, so it is best decided *before* promotion, not after.
5. **Review topics and keywords.** Keep descriptive terms (`live-wallpaper`, `android-theme`, `material-you`) and decide
   whether to keep franchise terms (`doctor-doom`, `doomsday`) as topics. Franchise keywords help discovery and
   concentrate risk.
6. **Avoid artwork in paid or store channels** (Google Play, paid ads, merchandise).
7. **Have a response plan.** Decide in advance who handles a takedown notice (you, via your GitHub email) and that you
   will respond promptly. GitHub's process is documented at
   <https://docs.github.com/en/site-policy/content-removal-policies/dmca-takedown-policy>.
8. **Consider legal advice** if you plan significant promotion or any revenue.

## What the growth docs assume

- Launch posts and the content calendar use the existing disclosure and avoid showing film imagery.
- They do not require the logo to be shown prominently, but every real screenshot of the wallpaper contains it.
  Until item 1 above is decided, any screenshot-based marketing carries the logo risk.
- If you replace the artwork, re-run `python tools/generate_media.py` after replacing the screenshots, rebuild the
  website (`python website/build.py`), and update `docs/` screenshots.

## Checklist for the owner

- [ ] Decide: keep or replace the Avengers emblem in `assets/doom.jpg`
- [ ] Record the image generator, date, and terms link in `NOTICE.md`
- [ ] Decide whether to keep `doctor-doom` / `doomsday` as topics
- [ ] Decide on the name and subtitle before the first public launch posts
- [ ] Confirm you accept the takedown risk before posting to external communities
