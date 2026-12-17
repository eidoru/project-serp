# Thailand · Lunch mother page · review notes

## Stage 2 · 2026-12-17 · draft 19406 (sha ee0528cde30839e8)
Each section against its mock-up slice (`templates/sections/`) and the user's five rules (`DESIGN.md`). First paste:
`from-columbia.py` (Columbia live 595 as saved, a000f424067e5b82), then one `kti.edit` (the hero curve, below).

| Section | Verdict | Note |
|---|---|---|
| Hero (T1 s01) | matches | mint pill, H1 with "in Thailand" on its own line, amber tagline, intro with the hub's 232 and 60 minutes, two buttons, photo 16470 to the right edge with a dotted gold curve on its faded left edge; no search (product rule 3c); the curve was moved 68px right after the first save, where it crossed the H1 at 1440 (now 53–63px clear of the text from 900 to 1920) |
| Category icons (T1 s02) | differs on purpose | user rule 1: a section of its own on the pale aqua band with the navy-and-gold rule, Qatar's 17 Style D glyphs in Columbia's squircle tiles, in the Thai strip's colours (the mock-up draws flat icons in one row) |
| Library (T1 s03–s04) | differs on purpose | user rule 2: Columbia's library (search, area pills, fixed talk cards with Style D icon banners in navy / teal / gold, Pager B) for the mock-up's area cards and promo tile; on the page colour |
| Help cards (T2 s01) | matches | the deep teal band with thin gold arcs in two corners, three white cards (coral target, violet gears, green calendar with gold sparks), centred titles and the mock-up's lines, the centred navy button with a gold border; every card links to the form |
| At a Glance (T2 s02) | differs on purpose | user rule 3: Columbia's At a Glance (deep navy band, BG-02 16309) for the mock-up's light facts strip; only Thailand's published figures (question 3): 232 talks, 60 minutes, on-site or online, professional trainers and consultants, 40 cities, less than 1 working day |
| Help band → At a Glance | differs on purpose | **two dark bands in a row** (U37): the mock-up's teal help band sat above its light facts strip; rule 3's At a Glance is dark navy. Kept as the approved section map has it (rows 4 and 5); the user decides (Still open 1) |
| Get in Touch (T2 s03) | differs on purpose | user rule 4: Columbia's form card (form 19405, our fields, reCAPTCHA) + Columbia's photo side card (16284, Wat Arun at dusk) over a teal-navy foot: "We're Here to Help", the mock-up's line, phone / mail / web rows with green, coral and blue round icons, the motto; no badges, chart or KTI mark (questions 5, 1) |
| Footer | matches | the in-page global KTI footer (the site's Astra © line hidden on this page: `#colophon`), course categories → hub 72's tabs, as the leadership draft 19397 |

Checks: `check-page.py` OK; `kti.report` (signed in): 1 H1, form 19405 with reCAPTCHA, no FAQ (`data-faq="0"`), 3
stand-ins, Yoast title and 134-character description printed, og image = the hero, no WPForms; layout at 320 / 375 /
768 / 1440 / 1920: no sideways scroll, spill, outOfBox, formSide or filterSizes; form card and side card level (U28).
Left on purpose: the shared footer's 2 × 2 at 768 (`deadSpace` / `textStarts .mlt-fgrid`, as every page with this
footer). Elementor widgets = their content at 320 / 375 / 430. By hand: area tile 5 → "18 topics"; a search for
"budget" finds the Finance talk; a no-match search shows the reset; the pager's last page "229–232 of 232"; talk cards
open the talk page in a new tab. The report's bulk link check got Cloudflare 522 on every link at once (the site
throttles bulk requests); then all 238 site links of the built page (232 talks, the hubs, Customized, About, Contact, home) answered 200 with content (each over 50 KB), no redirects (curl signed out, one at a time, 2026-12-17).

Still open (defaults in use):
1. **Help band and At a Glance, two dark bands in a row** (U37): kept as approved (the mock-up's teal help band, rule 3's
   navy At a Glance) (default) · or the help cards on a light band (the page colour or the pale aqua) · or At a Glance
   on a light band.
2. **Stand-ins** 16470 / 16309 / 16284 until Stage 4 (16284 also on the leadership draft's stand-ins) (section map
   question 9; default).
The section map's questions 1–10 are settled by the approval (defaults, 2026-12-17).
