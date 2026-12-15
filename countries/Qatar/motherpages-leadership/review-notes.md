# Qatar · Leadership mother page · review notes

## Stage 2 · 2026-12-15 · draft 92358 (sha 35f021f505e4a552)
Preview (signed in): https://qatar.knowlesti.com/?page_id=92358&preview=true. Built from `build-page.py` (no starter
components left: each section's shapes from its mock-up slice, `section-map.md` → look ←). Stand-ins (shown on no other
public page, 2026-12-15): IMG-01 87760 · IMG-08 87800 · IMG-09 87828 · IMG-10 + BG-01 90156.

| § | Section | Against its mock-up look |
|---|---|---|
| 1 | Hero | matches: flag mark eyebrow, two-line H1 with "Qatar" maroon, arch photo (maroon band + gold line), fact strip over its foot. Differs on purpose: no trust line (no published figure), no arrow in the buttons (U32), strip 2 × 2 below a ~1180px column (U30) |
| 2 | What is | matches: copy left, 2 × 2 cards, grey facts panel 3 × 2 with the hairline, centred link. Copy is leadership training, not Lunch & Learn (Q1) |
| 3 | Problems | matches 2-s11 icon cards, as 3 × 2 with tag, problem, line and a real course; + card band (D8) |
| 4 | Featured | matches 1-s07 card shape; differs on purpose: Style D icon header instead of the photo (Q5) |
| 5 | Catalogue | matches 2-s01 accordion (tinted icon, count pill, +/−, first open, 3-across cards); all 74 courses |
| 6 | Pathways | matches 3-s05 (photo, maroon card, 3 icon rows) + 3-s01 cards; the maroon card holds a question, not a quote (no invented quote) |
| 7 | Compare | the mock-ups' finish (navy head, level chips); 2 × 2 cards under a 900px column |
| 8 | Journey | matches 4-s01 (tinted circles, dashed line); outcomes as aims, no results claimed |
| 9 | Skills | matches 2-s09 navy band with the pattern; + dark card band |
| 10 | Applications | matches 3-s06 tinted-head cards (6, not 4); photo IMG-09 beside the head; plain centred row (U39: §9 has a band) |
| 11 | In Qatar | copy + cards left, a navy place panel right with the "Doha, Qatar" chip (no photo in the set for it, Q5) |
| 12 | Delivery | 5-s03 step row with hairlines, arrows on the hairlines (U26); 4-s07 ticks |
| 13 | Formats | 4-s03 cards: big figure + unit, timer icon, bar + legend (the ways each format runs); no prices; + card band |
| 14 | Standard vs customised | matches 5-s01–s04; plain centred row → Customized page (U39) |
| 15 | Facilitators | matches 5-s05 cards; + card band (section map) instead of the centred line |
| 16 | Testimonials | matches 5-s08 without the statistics; the 3 home-page reviews in full, word for word |
| 17 | Practice | matches 6-s01 tinted-head cards with the 4-row table; sectors only, "Designed so …" (no results) |
| 18 | Insights | matches 6-s04 (photo left, 5 stacked cards), numbered, no arrows (no articles) |
| 19 | Related | matches 6-s07 link cards → the hub's Avada tabs (`#tab-…`); no brochure band |
| 20 | FAQ | two columns of five with the mock-up's 4 group heads; + card band "Still have a question?" |
| 21 | CTA | 7-s05 maroon band, centred; BG-01 faint under it (luminosity, 20 %, behind the content: U16/U24 rather than a photo under an overlay). Hub button says "Explore Corporate Training" (C7: the mock-up's label wraps at 320) |
| 22 | Footer | the in-page KTI global footer (Q8); the theme footer hidden |

Differs on purpose / for the user to decide:
- The shared footer's columns end unevenly at 768–1280 (`deadSpace`/`textStarts` on `.ml-fgrid`): the same footer as the other Qatar pages.
- §14 at a 768px column: the two list cards differ by ~90px (their items wrap differently).
- Link check: the first report got Cloudflare **522** on many course links (the server's known instability under a burst of requests); every link was 200 at Stage 0.

Still open (defaults applied):
1. Yoast SEO title = the H1 (Q7, the user checks it later): set on the draft; the push sets it on the live page.
2. Stand-ins are replaced by the user's photos at Stage 4 (the user uploads `images/` first).
