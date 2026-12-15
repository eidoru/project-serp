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

## Still open
| # | Question | Default | Where |
|---|---|---|---|
| 1 | Library: Option A (the kit's area cards) or Option B (the family catalogue)? | none: the user picks; the next round removes the other | this file |
| 2 | Hero photo | stand-in 90601 until Stage 4, then the user's adjusted photo (`images/lunch-talks-qatar-hero-5ew91v.webp`) | section-map.md → Photo slots |
| 3 | Help card 2 ("Need a customised topic?") is not a link | as the section map: static (the button under the cards goes to the Customized page) | section-map.md §4 |
