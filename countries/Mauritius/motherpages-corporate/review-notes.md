# Mauritius · Corporate mother page · review notes

Signed off: 2026-12-14 (user: *"Start photo session"*, the layout as pushed, live 44 sha 26aee6d43ca8f8ec). Settled at
sign-off: nothing was still open (the stand-ins are replaced at Stage 4).

## Stage 4 · final photos (2026-12-14, same session) · live 44, sha 26aee6d43ca8f8ec → **f5371d89d75bfc56**

User: *"I've uploaded the images."* The 3 `.webp` files came back at the prompted sizes (names with ChatGPT's `-464yoh`
suffix, uploaded so); looked at before the save: no text, the people and faces where the prompts put them.
- `check-photos.py --map` (its only error: another country's stray file, `countries/Taiwan/map/taiwan-map-preview.png`)
  → bridge key `mauritius-motherpages-corporate-images` → `kti.finalPhotos(44, …)`: IMG-01 → 31546, IMG-02 → 31545,
  BG-01 → 31544 swapped (src, size, alt), Media Library alt text set, featured image 31546, 0 stand-ins left, flushed.
- **Final check** (`kti.report` logged out, 5 widths): HTTP 200, one H1, 10 FAQs closed, 0 stand-ins / placeholders,
  contact@knowlesti.sg only, no form, description 139, og:image = the new hero; no broken image; 2 photos + 1 backdrop
  shown from 768 up, none on phones; layout as before (only the two *differs on purpose* items). **Links:** the burst got
  139 × 520/522 (Cloudflare, as on 2026-12-08), none 404; 5 of them re-fetched one at a time → all 200. The save changed
  no link.
- `retro.md` written. Status `done 2026-12-14`.

## Stage 4 · prompts (2026-12-14) · session *MP Corporate Training · 3 Photos* · live 44, sha 26aee6d43ca8f8ec

The draft 31495 is in the trash, so the photos go straight onto **live 44** (`kti.finalPhotos(44, …)`, then `kti.elFlush`).
`kti.slotsAt` on the live page (the pane reached 1905 px, not 2560):

| Slot | 820 | 1024 | 1280 | 1440 | 1905 | Prompt | Overlaps |
|---|---|---|---|---|---|---|---|
| IMG-01 hero | 0.50 | 0.67 | 1.06 | 1.18 | 1.56 | 4:3, 2400×1800 | left fade (clear from 54% of the slot); the 4 tiles over the bottom 18% (slot 0–83% across at 1440) |
| IMG-02 local | 1.50 | 0.87 | 1.49 | 1.49 | 1.49 | 3:2, 2400×1600 | none; 1024 shows 21–79% across |
| BG-01 CTA | 1.06 | 1.29 | 1.55 | 1.74 | 2.30 | 16:9, 2400×1350 | left fade (clear from 60%) + navy shade to 76%; the buttons along the bottom 30% |

Scenes: no mock-ups, so each follows the stand-in the user kept (IMG-01: 22279's four people standing waist-up outside a
glass office, centred, as picked at Tweaks 1; IMG-02: 22277's three colleagues at a table, a mountain behind; BG-01:
22285's mountain over a lagoon), with new people. The style follows `DOMAIN.md` → Photo style (written the same morning
by the leadership mother page's photo session); the people differ from the leadership and lunch prompts
(written in parallel sessions; no repeated age/background/look) and the CTA shows Lion Mountain over Grand Port, not
the other pages' Le Pouce or Le Morne Brabant. The backdrop
has a real alt text (`image-prompt-rules.md`, 2026-12-14).

**Next:** the user generates the 3 images (ChatGPT → Codex, `image-prompts.md`), uploads them to the Media Library and
starts the next session with "images uploaded".

## Tweaks 1 (2026-12-08) · session *MP Corporate Training · Tweaks 1* · draft 31495, sha edb7d7f9382f95f3 → **f92dd1a0adaef27b**

The list (user): *"1. Remove the red line on the left of the page 2. Change the hero image and make sure it spans the
entire section height"*, then mid-round *"3. Increase the paragraphs in What is corporate training for organisations"*.

| # | Item | Done |
|---|---|---|
| 1 | Red line on the left | A **class collision**: the directory pager's "next" button was `mc-pv mc-next`, and the leadership CSS read in by `kti_mother` (`ml-` → `mc-`) has `.mc-page .mc-next::before` (the enquiry panel's "What happens next" timeline line: absolute, left 29px, 2px coral gradient). The button is not positioned, so the line ran from the page wrapper's top to its bottom (15,000px). The pager buttons are now `mc-pgprev` / `mc-pgnext` (markup + script); nothing else on the page matched a leadership class by accident |
| 2 | Hero image + full height | Stand-in **22292** `confident_team_over_mauritius_seascape.webp` (1672×941; on no other Mauritius page; was 22288), focus `85% 50%` so the woman in front shows. The photo now runs from the hero's top edge to its bottom edge (was: top of the copy block down to the tiles): own layer `.mu-hero .mu-hero__top{position:static}` · `.mu-hero__ph{top:0;bottom:0}` · copy and tiles above it (`z-index:1`); the tiles sit over the photo's foot. Phones: photo hidden as before |
| 3 | More paragraphs in §2 What is | 3 → 5 paragraphs: shared ways of working (the team learns the same tools, applies them consistently, keeps improving) and the range of skills (communication and productivity to service, sales, management, projects and strategy; one team or the whole organisation). No new claims |

**Saved:** one `kti.edit` (6 changes) on draft 31495, `kti.elFlush` done, sha **f92dd1a0adaef27b**; `build-page.py` updated
the same way and its output = the saved page (same sha). Live hub 44 untouched.

**Check** (`kti.report` on the preview, signed in, 1920 × 1000 pane): HTTP 200, one H1, 10 FAQs closed, only
contact@knowlesti.sg, no form, 3 stand-ins, og:image = the new hero. Layout at 320 / 375 / 768 / 1440 / 1920: the same as
Stage 2 (only the two *differs on purpose* items: the phone chip row, the 768 footer columns); hero photo 691 × 585 at
1440 = the whole section; §2 text column 505px beside the 408px cards, no dead space. Looked at: the hero at 1440 and 768,
§2 at 1440. **Links:** the report's burst got 258 × 522 (Cloudflare origin timeouts), and a slow one-at-a-time sample got
522 too, `/contact/` included: the site was not answering logged-out requests this session; not a page fault. The
course links are the catalogue's (all 200 at Intake). Re-check them when the site answers (next round or the push).

**Written down:** `CORPORATE-PAGE.md` → About the look (own-layer class names must not reuse a leadership class name) ·
`shared/ideas.md` 67 (a collision check in `kti_mother`) · `DESIGN.md` (the hero photo runs the section's full height) ·
`section-map.md` (IMG-01 = 22292). One-off: the new paragraphs, the photo pick.

**Still open:** the link re-check (above): settled at Push 1 below, all 287 links 200.

### Follow-up + Push 1 (2026-12-08, same session)
User: *"Move the card band in FAQ to Corporate Training Insights and then push to live."*
- **Band moved:** the FAQ's card band ("Still have a question?" → `/contact/`, words unchanged) now closes §18 Insights;
  §20 FAQ ends with its two columns. Bands are now §3 · §9 · §13 · §18, none adjacent. `build-page.py` the same; its
  output = the saved draft, sha **f99b162dabb1294a** (`kti.edit`, flushed).
- **Push 1:** `kti.push(31495, 44)`: live hub 44 rawSha 7862816e0d320322 (= Intake's reading, nobody had changed it) →
  **f99b162dabb1294a**, template `elementor_header_footer`, nothing missing, flushed. 44 keeps its title, slug and Yoast
  title; `kti.seoMeta(44)` set the description (139 chars) and keyphrase "corporate training courses in Mauritius". The
  draft 31495 stays.
- **Live check** (`kti.report` logged out, 5 widths): HTTP 200, one H1, 10 FAQs closed, contact@knowlesti.sg only, no
  form, og:image = the hero 22292; layout as the draft (only the two *differs on purpose* items). Looked at: the live
  Insights band at 1440, no band in the FAQ, no red line. **Links:** the burst got 138 × 520/522; re-checked 3 at a time
  → 136 × 200, the last 2 × 200 on a second try: **all 287 links 200** (settles Tweaks 1's open link re-check).

**Still open:** stand-ins until Stage 4 (photos), on the user's word. Nothing else.

### Follow-up 2 (2026-12-08, same session) · draft only
User: *"Change the hero image, since the focus of the image is on the far right."* (22292's group sits at the right edge,
the woman in front cut off by the frame.) Tried in the page tab at 1440: 22279 (standing team, centred), 22289 (lagoon
board meeting, spread to the edges), 22288 (the first hero). Picked **22279** `mauritius_standing_team_1920x1080.webp`
(1920×1080, on no other Mauritius page; it left the leadership draft at its Tweaks), focus `50% 50%`: the five people
stand in the middle of the frame, faces above the tiles at 1440 and 1920. `kti.edit` → draft **26aee6d43ca8f8ec**
(= the builder's output), flushed; og:image = 22279. **Live 44 not pushed** (still f99b162dabb1294a): on the user's word.

### Push 2 + draft trashed (2026-12-08, same session)
User: *"Push to live"*, then *"After pushing to live, send to trash the draft"*.
- `kti.push(31495, 44)`: live rawSha f99b162dabb1294a (= Push 1, unchanged) → **26aee6d43ca8f8ec**, template kept,
  nothing missing, flushed. Yoast on 44 kept from Push 1 (the push copies none).
- Live check (`kti.report` logged out, 5 widths): HTTP 200, one H1, 10 FAQs closed, description 139, og:image 22279,
  hero 691 × 585 at 1440 = the section; layout as before (only the two *differs on purpose* items). The burst's 134 ×
  520/522 are the site's slowness: the link set is the one that checked all 200 at Push 1 the same hour.
- Draft **31495 trashed** (REST delete without force: status `trash`, restorable from Pages → Trash). Later tweaks go on
  live 44 (`DOMAIN.md`).

---

## Stage 2 (2026-12-08) · session *MP Corporate Training · 2 Build* · draft 31495, sha edb7d7f9382f95f3

**Built:** `build-page.py` (new). The look is read at build time from the leadership builder
(`kti_mother.Mother(C, "mc")`, source `countries/Mauritius/motherpages-leadership/build-page.py`); every section is written
in the leadership draft 31314's own markup for the same part (its `mu-` parts, its `ml-` parts as `mc-`); no leadership
CSS copied. Own layer (`OWN`): the course directory, the category chips, section scroll offsets. Words, catalogue logic
and order: the corporate starter + the section map.

**Saved:** `kti.elCreate` (layout from 44) → draft **31495** "Corporate Training Courses in Mauritius (Draft)", slug
`corporate-training-courses-in-mauritius-draft`, template `elementor_header_footer`, ONE Elementor HTML widget, no form
(`check-page.py --no-form` OK), sha 5a1a61a4393d8300 → `kti.elPut` **edb7d7f9382f95f3** (the search box fix below).
Yoast by `kti.seoMeta`: title and breadcrumb "Corporate Training Courses in Mauritius", keyphrase "corporate training
courses in Mauritius", the section map's description (139 characters). Live hub 44 untouched.

**Check** (`kti.report` through the preview link, signed in, with the catalogue filters; viewport 1920 × 1000): HTTP 200,
one H1, 10 FAQs closed, no duplicate ids, only contact@knowlesti.sg, no form / WPForms / reCAPTCHA, 3 stand-ins
(22288 / 22277 / 22285), og:image = the hero. Layout at 320 / 375 / 768 / 1440 / 1920: no sideways scroll, nothing too
wide, no spill, dead space or uneven rows; `filterSizes` clean (every category state). Fixed on the way: the directory
search ran 94px past the column at 320 / 375 (the theme's search input keeps its own width) → the input now shrinks.
Links: 287 on the page; the report's link check got 111 Cloudflare 520 / 522 answers (its burst of requests; the site was
slow all session: single requests took 10–20 s and some answered 522 too). The course links are the catalogue's own
280, all checked 200 with content at Intake the same day; a slow re-check (one at a time) gave 16 × 200 and 1 × 522 in
its first 17 links and was stopped so as not to load the site. **Re-check the links at the next round** (Stage 3).

**By hand:** `#elementor-tab-title-4951`…`49514` each open their category with its count (29 · 33 · 12 · 15 · 11 · 33 ·
6 · 15 · 39 · 54 · 8 · 10 · 8 · 8), on load and on a hash change, and scroll to the directory; `#elementor-tab-content-49512`
opens Sales; search "negotiation" from inside a category finds Negotiation Skills (back to All); a search with no match
shows the reset, which brings back all 280; a skill card's "View courses" opens its category; phones: All = "Page 1 of
35", Communication = 5 dots, Next / Previous page sideways.

### Section by section (the leadership draft 31314's part → this page)
| # | Section | Result |
|---|---|---|
| 1 | hero | matches: light hero, photo right fading in (22288), 4 tiles (280 courses · 14 categories · 3 formats · Customised) |
| 2 | what | matches: copy + 2×2 cards, 6-fact strip (half a day to 5 days), "Available courses: 280 courses across 14 categories" |
| 3 | problems | matches: 6 horizontal cards → a real course each, card band → `/contact/` |
| 4 | popular | matches: the light featured cards; audience \| category under the rule (no levels on this hub) |
| 5 | catalogue | own layer, as the section map: category list (tinted tile, name, count badge; the chosen one navy) + A–Z numbered course cards paged sideways, 11 rows on wide screens, search beside the heading |
| 6 | pathways | matches; category chips where the leadership page shows levels; no level guide; plain centred row |
| 7 | compare | matches option A: 4 cards, tinted head with the category chip + name |
| 8 | journey | matches: 5 step cards with chevrons + the outcomes card (aims, no figures) |
| 9 | skills | matches: 6 cards (Core skills · Team skills · Leadership chips), each "View courses" opens its category; card band → `#mc-catalogue` |
| 10 | applications | matches: 6 function cards, plain centred row → `/contact/` |
| 11 | local | matches: photo (22277) \| 4 delivery cards + tiles 280 courses / 33 places; 10 town chips + "+ 23 more places"; no map |
| 12 | delivery | matches: the open timeline on the five-colour line + 6 "What you can expect" (incl. the reply in less than 1 working day) |
| 13 | formats | matches: table, header option B, no prices; card band → `/contact/` |
| 14 | custom | matches: 2 lists of 5 + 5 ways; plain row → the Customized page |
| 15 | facilitators | matches: 6 criteria ("experienced facilitators", no local claim); plain row → `/contact/` |
| 16 | testimonials | matches: the leadership draft's 3 real reviews word for word + "Read all reviews" |
| 17 | practice | matches: 3 example programmes with icon heads (Manufacturing · Financial services · Hospitality & tourism), "illustrations, not client case studies" |
| 18 | insights | matches: 5 idea cards, no links |
| 19 | related | matches: 3 related-topic cards (leadership hub · Customized page · lunch hub) |
| 20 | faq | matches: 10 in two columns, one open at a time; card band → `/contact/` |
| 21 | cta | matches: navy band over 22285, "Explore all 280 courses" + "Get a recommendation" on one line, no service points |
| — | footer | matches: the global KTI footer in the page, `#colophon` hidden |

**Differs on purpose** (the user decides):
- 320 / 375: `outOfBox .mc-side ← .mc-fb (cut off)`: on phones the 15 category buttons are one row of chips that scrolls
  sideways (the product rule, as Nigeria and Seychelles), so the last chips sit past the edge until scrolled.
- 768: `deadSpace` / `textStarts .mc-fgrid`: the shared footer's 2 × 2, columns of different lengths (as the leadership
  and lunch mother pages).

**Still open:** nothing new. The section map's settled defaults hold (stand-ins until Stage 4 on the user's word; at the
push the live hub keeps its title, slug and Yoast title and takes the description and keyphrase).

## Tweaks 6 (2026-12-14) · session *MP Corporate Training · Tweaks 6* · live 44, f5371d89d75bfc56 → 1bcdb56282fac9fa

**List** (user): *"the hero background photo (four professionals) is cropped — heads cut off at the top. Shift the image down
to show more headroom … object-position: 50% 0% if it's an <img>. Keep the hero height and text layout unchanged."*

1. **Hero photo focus:** the hero photo (IMG-01, 31546, 2400×1800, `object-fit: cover`) is an `<img>` with an inline
   `object-position:50% 50%` (set by `kti.finalPhotos`) → **`50% 0%`**. One `kti.edit` on live 44 + `kti.elFlush`.
   Why it showed at some widths only: the photo box is 585px high at every desktop width; at 1440 it is 684px wide
   (narrower than 4:3, so only the sides are cropped), at 1920 it is 914px wide, so about 100px of the photo was cut,
   half of it off the top. Now all of that cut comes off the bottom (the floor, under the tiles). Hero height (585px),
   copy and tiles unchanged. Phones show no hero photo (the `<picture>` gives them a blank), so nothing changes there.

**Check:** logged-in reload at 1920 × 1000: computed `object-position: 50% 0%`, hero 585px as before, heads with
headroom; `kti.page(44)` sha 1bcdb56282fac9fa, no layout meta missing. No layout change, so no 5-width report.

**Written down:** `DESIGN.md` → Light hero (the photo's focus). Unsure if lasting (say "rule" to make it one): a hero
photo of people should be aligned to the top (`50% 0%`) by default when `kti.finalPhotos` sets it, instead of `50% 50%`.

**Still open:** nothing.

## Tweaks 7 (2026-12-16) · session *MP Corporate Training · Tweaks 7* · live 44, 1bcdb56282fac9fa → a7d269d8c97b6034

**List** (user): *"Catalogue … make the course cards fill the category card's full height and move the "Showing N of N courses" +
pager row out of the list box, below the course column"*, with the CSS of Nigeria's Tweaks 1 follow-up (written in
Nigeria's `.kaf-` names; this page's are `.mc-dir` / `.mc-listwrap` / `.mc-list` / `.mc-pager`).

1. **Catalogue:** the pager row (`.mc-pager`) left `.mc-listwrap` and is now the third child of `.mc-dir`, after the list
   box (which still holds the "no match" line). CSS: `.mc-listwrap` `height:0; min-height:100%` → `height:auto;
   min-height:0; contain:size` (flex column kept); `.mc-list` `flex:1 1 0%`, `align-content:stretch`; `.mc-dir>.mc-pager
   {grid-column:2; margin-top:-10px}`; ≤900px: `.mc-listwrap{contain:none}`, pager `grid-column:auto`. Grid stretch,
   the 3 columns, the cards, search, filters and paging unchanged. Tried in the page tab at 1440 first.

**Saved** by one `kti.edit` on live 44 (the pager markup moved, 4 CSS swaps) + `kti.elFlush`; `layoutMissing` none.
The same in the builder (markup + `OWN`).

**Check** (logged in, fresh load per width): 1440 / 1920: the category card and the list both end at the same px
(4111), 11 rows of 61px cards, the last card 4px above the card's foot, the pager 12px under the list. 768 / 375 / 320
(stacked): 8 rows of 57px, the pager 12px under the list. Small category (*Mentoring & Coaching*, 6): at every width the
6 cards and "Showing 6 of 280", one dot; wide screens keep the 11-row grid (the 6 cards fill the first column). No page
scrolls sideways. `kti.layoutAt` at 5 widths: only the known flags (320 / 375 the phone chip row, 768 the footer's
columns).

**Written down:** `DESIGN.md` → The course directory. One-off for this page (Nigeria has the same since 2026-12-16;
Greece, Portugal and Seychelles keep the pager inside the list: say "rule" to change them and the corporate checklist).

**Still open:** nothing.

## Tweaks 8 (2026-12-16) · session *Pager page-count fix · starters* · live 44, a7d269d8c97b6034 → 261c6f250cde5828

**List** (user, "Fix both": this page and Nigeria's leadership page): the course directory pager's page count, as fixed on
Qatar's corporate draft 93301 and Nigeria's corporate hub 120 the same day.

**Done:** `pages()` counts pages by `Math.ceil((scrollWidth-6)/(w+GAP))` instead of `Math.round((scrollWidth+6)/(w+GAP))`,
and the scroll end is always the last page (`cur=tot` when `scrollLeft ≥ max-2`); `GAP` (12) kept.

**Cause:** `Math.round` dropped a last page under half a page wide, so the category showed one page fewer and "next" was
disabled before its last courses. Measured on live 44 before the save (logged out): **1440 / 1920** Organisational Skills
1 page of 2; **1024** Career Skills, Communication Skills and Leadership 1 of 2, Personal Development 2 of 3. All, the
other categories and 375 were right.

**Saved** by one `kti.edit` (1 match) + `kti.elFlush`; the served page (logged out, no cache) has the new script. The same
in the builder. **Checked** on the served page at 375 / 1024 / 1440 / 1920, every category and All: the dots (or "Page n
of N") equal the pages the courses fill; at the scroll end the last dot is on, "next" off, "previous" on. No layout change,
so no `kti.report`.

**Written down:** the starters and both job guides (commit e7d9ecd: the pager counts pages by ceiling); this page and its
builder.

**Still open:** nothing.
