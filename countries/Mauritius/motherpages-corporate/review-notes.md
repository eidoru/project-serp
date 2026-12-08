# Mauritius · Corporate mother page · review notes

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
