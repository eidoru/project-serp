# Audit log: Qatar · 10 Ways to Overcome a Fear of Networking Lunch Talk

Date: 2026-11-18 (one session). Staging/live post **79666**, https://qatar.knowlesti.com/10-ways-to-overcome-a-fear-of-networking-lunch-talk/
Status at the end: **published** (Updates at 16:40 and ~16:42). One later change (smooth hover) is **in the preview only**.

## 1. What was done, in order

| # | Phase | What happened | Outcome |
|---|---|---|---|
| 1 | Intake (Step 1) | Moved Template 1–5 into `templates/`. Backed up post 79666 (`backup-2026-11-18.html`, exact). Read the hub for related talks + links, and the Seychelles page for the published FAQ. Wrote `section-map.md`. | Approved "use defaults" |
| 2 | Correction | §8 "Explore Customisation Options": changed from the customized page to the page's own form (user). **Reversed later** (row 15). | Rule churn |
| 3 | Site research | Fonts (Raleway, no serif → Google Fonts), course-category URLs (no category pages), WP Mail SMTP sender (clyde@ssgc.group), Media Library stand-ins. | DOMAIN.md filled |
| 4 | Form | Exported Seychelles Forminator form 12274, localised it, imported it → **form 90291** "Lunch Talks Enquiry in Qatar" (phone qa, email to contact@knowlesti.sg). | Reusable on every Qatar talk |
| 5 | Build (Step 2) | Wrote the generator `build-page.py` → `staging-copy.html` (~111 KB). Pasted through Avada Builder (one container → column → Code Block). 100% Width + title bar hidden in the editor. Preview via fetch POST (the pane blocks pop-ups). | Built |
| 6 | Layout fix | Qatar has a **left side header (~360px)**, so the layout was rebuilt on **container queries**. Hero buttons, contact icons, map labels fixed. | Rework, ~1 round |
| 7 | Incident | Another editor (same account) clicked Update at 13:32 and overwrote the autosave at 13:34 → the preview showed the old page. Restored from the pane's editor. | Rule: one editor only |
| 8 | Footer + map | Theme footer hidden (page options + CSS). Map rebuilt from **geoBoundaries ADM0/ADM1 + OSM Nominatim** (`Qatar/qatar-map.json`, generator `make-qatar-map-data.py`). | Reusable Qatar map |
| 9 | Tweaks | Removed sea/country map labels; more facts-strip spacing; full-width sections; hero photo fills the hero's height. Wrote `image-prompts.md`. | Done |
| 10 | CTA, round 1 | The CTA photo fills the band's height, seamless fade. | Superseded |
| 11 | Final images | 4 ChatGPT images (90294–90297) replaced the stand-ins, with alt text and focus points. | Done |
| 12 | Structure | §13 heading/intro/rule/promises removed (label kept). CTA moved after the FAQ (overrides SOP D9). | Done |
| 13 | 8 tweaks | Hero spacing, longer framework intro, workplace photo = card height, sliders aligned, Browse buttons unified (new tab), buttons in one row, CTA photo full-bleed with blur. | Done |
| 14 | CTA, rounds 2–7 | Maroon removed + frosted white → whole photo blurred + white layer → less blur → no white layer (Gaussian only) → transparent Browse button → white again → **frosted-glass Browse button** (final). | **7 rounds on one band** |
| 15 | Link | §8 button → **/customized-corporate-training-in-qatar/** (new tab). Final. | Done |
| 16 | Step 5 | Yoast title/keyphrase/meta (136 chars)/breadcrumb, FB + X image, featured image = hero, all set via Yoast's store and the `_thumbnail_id` field (nothing saved live early). Yoast score 84. | Done |
| 17 | Supervisor checklist | Audited at 7 widths → `review-notes.md`: passes, 11 fixable issues, 12 conflicts. The user decided the conflicts; all fixes applied → then **"undo everything from this round"** (restored exactly, sha `8380cc30…`). | **Full round reverted** |
| 18 | Alt text | Media Library alt text set on the 4 images. | Done |
| 19 | Publish | At the user's explicit request Claude clicked Update. **Regression:** Avada's "Show First Featured Image" = Yes showed the hero as a huge slideshow above the page. Fixed with a 2nd Update. | Live, fixed |
| 20 | Hover | Link cards didn't animate (`.lt-page a` overrode `.lt-hover`'s transition). Fixed. | **Preview only, not live** |
| 21 | Footer links | 19/20 work; "Leadership Training" → 404. User: leave it. | Noted |
| 22 | §10 (2026-11-19) | Eyebrow → "Top 6 Lunch Talks for Qatar"; the 6 related cards replaced by a top 6 picked from the hub (Communication Strategies, Emotional Intelligence, Stress Management, Time Management, Teamwork and Team Building, Leadership and Influence). One diff via `ltApply`, sha 7da3d08be73da370. | **Live** (user clicked Update, 2026-11-19 09:25) |
| 23 | §10 copy (2026-11-19) | Heading → "Six essential talks for **every team in Qatar**"; intro → "Core workplace skills, from communication and emotional intelligence to stress, time, teamwork and leadership, each delivered as a practical, engaging lunch talk." sha 951d0ca733134c16. | **Preview only, not live** |
| 24 | Mobile (2026-11-19) | Photos hidden on phones: D11 `<source>` + CSS now `(max-width:767px)` for every pixel density (was low-res only), photo wrappers hidden too. Hero facts → one-per-row vertical list at ≤767px. Checked 320/375 (0 photos, 1 column, no sideways scroll) and 1440 (4 photos, 5 columns). sha 99c8515ba7b5847d. | **Preview only, not live** |

| 25 | Featured image (2026-11-19) | The huge hero photo above the page was back: Avada "Show First Featured Image" had reverted to **Yes** (fixed in row 19; most likely re-submitted by an Update from an editor tab opened before that fix). Set to **No**, Claude clicked Update at the user's request. Content unchanged (sha 99c8515ba7b5847d). Live checked: no slideshow, hero is first. | **Live** |

## 2. Open items
- **Smooth-hover fix is not live** (needs an Update from the editor).
- **"Hybrid"** delivery: the SOP requires it; the supervisor's checklist bans it. Undecided.
- Supervisor-checklist items that were applied and then undone: hide photos ≤1279/≤1024px, 64px padding, the 11 fixes. Undecided whether to redo any.
- **Site-wide:** no privacy-policy page (the form and the theme footer link to a 404); "Leadership Training" 404; **intermittent HTTP 500s** on about half of all requests all afternoon. Report to the server owner.
- WordPress page title ≠ H1 (left as is after the undo).

## 3. Where time and tokens went (biggest first)
1. **CTA band: 7 design rounds** (rows 10, 13, 14), each a rebuild → diff → paste → preview → screenshot check.
2. **A whole round applied then undone** (row 17): 11 fixes + photo hiding + padding, then an exact revert.
3. **First full transfer of the page into the browser** (~29 KB base64), plus 15+ diff/paste/preview cycles that each repeated a ~1.5 KB JS helper.
4. **Discovering the site setup mid-build** (side header → container-query rebuild; footer slideshow; preview pop-up blocked; autosave clash).
5. **Server 500s**: retries on almost every check in the last two hours.
6. Verbose browser output: many resize + screenshot batches. Compact JSON measurements were cheaper and more exact.

## 4. Optimisations now in place (see WORKFLOW.md / tools/)
- `tools/` holds the diff maker and the browser paste snippets, so the next job doesn't rebuild them.
- `Qatar/DESIGN.md` holds the Qatar look; `rules/design-rules.md` keeps only rules that carry to every domain.
- WORKFLOW Step 0 now checks the site setup that caused rework here (header position, featured-image option, existing forms, privacy and customized pages).

## Housekeeping (2026-11-19)
Folder tidy-up, no website changes: images → `images/`, `backup-2026-11-18.html` → `backups/`,
templates renamed `Template N.png` → `template-N.png`. Paths in earlier rows above are as they were at the time.
Same day: `Qatar/` moved to `countries/Qatar/` so country folders stay apart from `rules/` and `tools/`.

## Mobile alignment tweak (2026-11-19)
User: on phones the last "Commonly known as" chip (`.lt-chip.c-p`, §About) and the `.lt-strip` items (§Delivery)
must not be centred. Added to the ≤640px container query: chip `justify-content:flex-start`, strip stacked in a
left-aligned column. Diff-pasted into post 79666 (sha 164a4ca193f33b2b), preview autosave saved, checked at 375px.
**Not Updated.** Server still throwing intermittent 500s on preview loads.

## Footer details from the home page (2026-12-15)

| # | Date | Stage | What | Website |
|---|---|---|---|---|
| 26 | 2026-12-15 | 3 | Footer details from the home page (user: "update the footer on all Qatar pages"): its 8 categories with their own pages (Leadership 404 fixed), Download Course Brochure, phone, © bar with links (the page had none); builder too; report: no footer flags (sha c033f078a330d18f → f16ab5411ae2a3b1) | live |
