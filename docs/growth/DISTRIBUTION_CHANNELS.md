# Distribution channels (candidates, not commitments)

**Draft date:** 2026-12-14. **Every channel below is a candidate.** The owner decides whether and when to post.
**Check each community's current rules before posting.** Rules, flair requirements, self-promotion limits, and
moderator expectations change, and this file does not reproduce them because they were not verified. In
[KEYWORD_STRATEGY.md](KEYWORD_STRATEGY.md) only the *reachability* of several subreddits was checked (HTTP 200 on
2026-12-14); no thread content or rules were analysed.

No automation in this repository posts to any channel. Drafts are in [LAUNCH_KIT.md](LAUNCH_KIT.md).

## Reminder checklist before any post

- [ ] Read the community's **sidebar rules, wiki, pinned posts, and flair list** today
- [ ] Check the **self-promotion / "10% rule" / app-promotion** policy and whether a weekly thread exists
- [ ] Confirm the **post type** (image, link, text) and any required prefix such as `[APP]` or `[FREE]`
- [ ] Confirm **IP / copyright** policy (fan art of a Marvel character with a franchise logo may be removed) and the
  [artwork review](../ARTWORK_REVIEW.md)
- [ ] Include the **unofficial fan project** disclosure
- [ ] Post from **your own account**, once, in one place at a time; do not cross-post identical text in a burst
- [ ] Be available to answer for 24-48 hours; do not delete critical comments
- [ ] Never ask for upvotes, stars, or downloads; never use alt accounts or paid engagement

## Candidates

| Channel | Why it could fit | Format that usually fits (verify) | Status |
|---|---|---|---|
| r/androidthemes | Android theming showcase audience; screenshot-friendly | Screenshot post + short description + free/open-source note | **Check rules before posting** |
| r/Android | Very large general Android audience | Often restricts self-promotion; may only allow it in specific threads | **Check rules before posting**; may not be allowed |
| r/GooglePixel | Pixel-specific audience (the D-O-O-M layout targets Pixel Launcher) | Often has megathreads or rules for self-promotion | **Check rules before posting** |
| r/Kustom | Kustom wallpaper/widget community; reachable per prior check | Probably off-topic because this is not a Kustom preset; confirm | **Check rules before posting**; likely poor fit |
| r/AndroidApps / r/androidapps-style app showcase subreddits | App announcements | Often a required template and limits on frequency | **Check rules before posting** |
| r/opensource, r/FOSS-style subreddits | Open-source angle | Usually want source-first, license clarity, no marketing tone | **Check rules before posting** |
| XDA Forums (Android themes/apps sub-forums) | Developer-minded Android audience; thread persists and is searchable | New thread following the forum's template; source link required | **Check forum rules and correct sub-forum before posting** |
| XDA Portal / Android news sites | Press coverage | Requires a tip/contact; no guarantee; do not spam | Optional; owner discretion |
| YouTube (own channel) | Visual product; searchable how-to | Needs a real screen recording; set "unofficial" in title/description | Needs a recording first |
| X (own account) | Short demo + link | Single post with side-by-side image | Optional |
| Instagram / TikTok / Shorts (own account) | Visual short-form | Needs a real recording for video | Optional |
| GitHub Discussions (own repo) | Keep feedback near the code | Enable in repo settings if desired | Owner optional step (see [OWNER_ACTION_CHECKLIST.md](OWNER_ACTION_CHECKLIST.md)) |
| Awesome-lists on GitHub (for example, Android customization lists) | Durable inbound links | Send a **pull request** that follows the list's contribution rules; only if the project fits | Check each list's guidelines |
| F-Droid / Google Play | Mainstream distribution | **Not currently pursued**: F-Droid needs build/licensing review (and the artwork is restricted); Play adds IP review for the artwork | Owner decision; see [ARTWORK_REVIEW.md](../ARTWORK_REVIEW.md) |
| Product Hunt / Hacker News | General launch sites | Poor fit for a niche fan-art wallpaper; high visibility to rights holders | Not recommended without a decision on artwork |

## Sequencing suggestion (owner may change)

1. Foundations first: merge the PR, enable Pages, verify the release, decide the artwork question.
2. A single, careful post in the **best-fit** theming community.
3. Wait a week, read feedback, fix issues, then consider a second community or XDA.
4. Use the content calendar ([CONTENT_CALENDAR.md](CONTENT_CALENDAR.md)) for steady, low-volume updates after that.

## Measuring a channel honestly

- GitHub traffic referrers show where visitors came from (14-day window; needs a token with push access, see
  [`tools/growth/README.md`](../../tools/growth/README.md)).
- Release-asset download counters are cumulative and include re-downloads.
- Neither proves a post caused a download. Do not claim causation in notes or posts.
