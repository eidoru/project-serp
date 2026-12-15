# Qatar · Lunch mother page · review notes

## Stage 2 · Build (2026-12-15) · draft 92558, sha 906c892388ab7a8b

Layout **B** (section map question 1): the user's Qatar lunch kit as drawn, with the library shown twice on the draft
(*Option A* the kit's area cards, *Option B* the family catalogue); the user picks one by looking and the next round
removes the other. Builder: `build-page.py` (written from `shared/tools/kti_starter.py`, no `kti_mother`; the form CSS
and the dial-code script read from the signed-off family reference). Avada: one Code Block, the in-page global footer,
form 92480. Inter is loaded by the page (question 9).

`kti.check` signed in: one H1 ("Lunch & Learn Talks in Qatar"), no FAQ (`data-faq="0"`), form 92480 with reCAPTCHA, no
WPForms, only contact@knowlesti.sg, no duplicate ids, no `<p>` added, meta description 128 characters, 1 stand-in.
The burst link check gave 121 Cloudflare 520/522 answers (ideas #71); re-checked 4 at a time from the page: all 232 talk links answer 200 with content.
`kti.layoutAt` signed in at 320 / 375 / 768 / 1180 / 1280 / 1440 / 1920 (side-header site): no sideways scroll, nothing
too wide, no spill, out-of-box, uneven rows or uneven description starts; the form ends level with its side panel (780 /
780 px at 1440); Option B keeps one card size and place across its area buttons.
Hand checks (1440): Option A shows 4 talks a card and "View all" opens the card across the row (46 for Communication);
an area tile in the strip filters both options (Workplace, HR & Compliance → its card open, Option B 1–12 of 33); a
search goes back to All and lists every match ("presentation" → 1); a search with no match shows the reset line; the
hero search fills both libraries and scrolls to them; Option B's last page shows 229–232; talk links open in a new tab.

Fixed in this session (second and third saves): the `hidden` attribute lost to the cards' and lists' `display` rules (the
filter chips showed on load) → `[hidden]{display:none!important}`; the side panel's bar chart showed one bar (an
unquoted `opacity=.75/>` swallowed the self-closing slash) → quoted; the help button's long label overflowed at 320 / 375
→ wraps on phones; the area strip's labels at 375 → 12px; Option A's search took the whole row on phones; a search now
resets the area to All.

| Section | Mock-up slice | Verdict | Note |
|---|---|---|---|
| Hero | T1 s01 | matches | pill, navy H1 with "in Qatar" in wine on its own line (question 2: the product's H1, not the mock-up's "100+ … for Your Team"), amber tagline, the intro with the real count and the hub's 60–90 minutes, the search bar with the wine button, **Explore All Topics** + **Request a Proposal** (question 5: no download), the photo card with the wine slab, the "Doha, Qatar" chip with a small flag, amber arcs and the wine dot grid; phones: the photo hidden (Qatar's rule, D11) |
| Area strip | T1 s02 | differs on purpose | 8 tiles, not 17 (house rule 3a); Style D icons in the area colours on pastel discs; each tile opens its area in both library options |
| Library · Option A | T1 s03–s18 | matches | eyebrow, H2 with "(232)" in wine, intro, search + Filter (All + 8 areas), white area cards with icon tile, count pill and 4 numbered talks (numbers in the area colour, even rows blue), "View all n topics →", the wine promo tile "230+ Topics. Countless Learning Possibilities." with the amber star and orbit; 8 cards + the tile = 3 × 3. The talks' own page names (question 3). A filtered area opens its card across the row: its height changes with the filter (differs on purpose: the kit's "View all", not the fixed-size rule) |
| Library · Option B | – | differs on purpose | the family catalogue (question 1): navy search band with the count, area buttons, fixed-size talk cards (4 / 3 / 2 / 1 columns), numbered pages, in the kit's colours |
| Help | T2 s01 | matches | the mock-up's three cards and words; cards 1 and 3 go to Get in Touch (section map), card 2 is static; the centred wine button to the Customized page (new tab) in a plain row, no card band (U39: the library section next to it) |
| Facts | T2 s02 | differs on purpose | the other lunch hubs' navy band "E" (question 4): eyebrow, H2 "Lunch & learn in Qatar, at a glance", amber rule, 7 facts as a label · value grid with Style D icons (230+ talks, 60 to 90 minutes, onsite / virtual / blended, industry experts, practical and relevant, 1,000+ satisfied clients, Qatar-wide delivery: all published), the 8 areas as glass rows (each opens its area); no photo backdrop |
| Get in Touch | T2 s03–s05 | matches | eyebrow, H2, the three badges, **our form 92480** (Name and Email in one row, Contact Number `qa`, Message, Consent, reCAPTCHA; question 6, not the mock-up's fields), the note under the button; the white side panel with the chat icon, the mock-up's words, +65 6714 6663, contact@knowlesti.sg, qatar.knowlesti.com, the bar chart in the 8 area colours beside the KTI Qatar logo, the wine motto |
| Footer | T3 | differs on purpose | the in-page global KTI footer (Avada, as the Qatar leadership page) for the mock-up's slim link bar. `kti.layoutAt` flags the shared footer's 2 × 2 grid at 768–1280 (a column's dead space, text starts 34px apart): `kti_starter.footer_css`, the same on every page, not changed here |

## Tweaks 1 (2026-12-15) · draft 92558, sha 906c892388ab7a8b → e28ff90d4ba9c144
The user's list (15 items, `/motherpages-lunch Qatar tweaks`):
0. Catalogue: **Option B** is final → Option A (the kit's area cards, the promo tile, Filter, its script) and the "Option" labels removed. The catalogue now reads its talks from a plain list of every talk (`ol.mlt-src`, hidden once the script runs: the 232 links stay in the page for search engines, and the list shows where script does not run).
1–5. Hero photo full height and flush with the section's top, right and bottom (absolute, `object-fit: cover`, 44 px left corners, square right corners); the amber concentric circles, the wine offset slab, the "Doha, Qatar" chip and the dot grid removed (the flag icon went with the chip).
6. Three thin quarter-circle strokes (wine · amber · wine, 3–3.5 px) at the photo's lower left, from its left edge to its bottom edge.
7. The text column unchanged and kept clear of the photo: its width is the page minus the photo (44 % of the page, 40 % up to 1150 px) minus the left margin and a 56 px gap. **Below 1000 px of page width** (laptops at 1024–1280 beside the side header: the page is ~820–920 px there) the photo drops under the text as a 300–420 px banner, still flush right and bottom. Phones: hidden as before (D11).
8. Talk card banners in the site palette: icon wine / navy / gold in turn on pale rose `#FBEFF3` or pale navy `#EDF1F8` in turn, the area label wine or navy; the titles stay navy (≥ 14:1 on both tints). The area dots on the pills, the area strip and the facts rows keep the area colours.
9. Search: one white input (56 px, 14 px corners, 1.5 px `#E4DADF` line, wine magnifier, wine focus ring, soft shadow); "Showing 1–12 of n talks" under it on the right, 13 px navy.
10. Area pills: white, 1 px `#E7DEE2` line, the area dot, the count in a pale rose badge (wine text); on = wine fill, white text and dot, the badge translucent white; hover = pale rose. "All talks" on by default.
11–14. Side panel: the bar chart and the KTI logo removed; **What happens next** (wine eyebrow) with three numbered wine circles joined by a dashed line: Tell us your goals · We suggest topics · Book your lunch session; the block takes the free height in the middle (equal space above and below), the motto centred at the foot over a thin rule. (Fixed on the way: the motto had taken the panel's 20 px paragraph margin.)

**How it was saved:** the builder's output was byte for byte the saved draft (sha 906c892388ab7a8b: no tweaks since the build), so the list went into `build-page.py` and the new build was saved over the draft with `kti.put(92558, 'kti:…', {expectSha})` (three saves: the list · the mid-width breakpoint · the motto margin and stroke width). From the next round on the page may differ from the builder: back to `kti.edit`.

**Checks:** `kti.report` signed in at 320 / 375 / 768 / 1180 / 1280 / 1440 / 1920: no sideways scroll, nothing too wide, no spill, out-of-box or uneven rows; one card size across the area buttons (filterSizes empty); only the shared footer's known flag at 768–1280 (`kti_starter.footer_css`). `kti.check`: one H1, form 92480 with reCAPTCHA, no WPForms, only contact@knowlesti.sg, no duplicate ids, no `<p>` added, meta description 128. The burst link check met Cloudflare 522s again (ideas #71); the link set is the build's exactly (247 hrefs, none gone, none added), all 232 talk links answered 200 at Stage 2. Hand checks (1920): an area tile → its button on, 1–12 of 33; the hero search "presentation" → All, 1 of 1; no match → the reset line → 232; a facts row → its area, 1–12 of 46. Screenshots at 1180 / 1440 / 768 / 375 looked right.

**Lessons sorted:** this site's look → `DESIGN.md` (hero, library, side panel). One-off: everything else (say "rule" to make the site-palette card banners or the white search and pills the default for every lunch hub's catalogue).

## Still open
| # | Question | Default | Where |
|---|---|---|---|
| 1 | Hero photo | stand-in 90601 until Stage 4, then the user's adjusted photo (`images/lunch-talks-qatar-hero-5ew91v.webp`) | section-map.md → Photo slots |
| 2 | Help card 2 ("Need a customised topic?") is not a link | as the section map: static (the button under the cards goes to the Customized page) | section-map.md §4 |

Settled in Tweaks 1: library → Option B (the family catalogue), Option A removed.
