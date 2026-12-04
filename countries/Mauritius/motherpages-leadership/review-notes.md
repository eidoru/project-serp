# Mauritius · Leadership mother page · review notes

## Tweaks 1 (2026-12-04) · session *MP Leadership Training · 2 Build + review* · draft 31314, sha b2e33914b09f5ce2

List (user, 7 items) and what changed:
1. *"Change the layout of section#ml-what"* → copy left, **2×2 capability cards** right (number, icon, title, a line,
   coloured top edge), the 6 facts as **one strip of six** below (3 + 3 at ≤1000px, 2 columns on phones), the
   course-count link under it.
2. *"…Increase the header for 'We need better accountability' to two lines"* → "We need better accountability across
   our teams." The same gap was in §18 insights: "Lead resilient, adaptable teams" and "Develop your future leaders"
   now take two lines like the rest of their row. Checked at 1440: no title-to-line gap over 16px left on the page.
3. *Card bands' upper-left corner design* → removed from every band and from the CTA (no replacement: the navy band,
   outlined icon and coral button stay).
4. *Compare: remove the row-head icons, a fixed height* → plain tinted row heads that fill their cell; every body row
   118px (the tallest, "Best for", needs 116px at 1440).
5. *Outcomes checklist fills the card* → the six ticks are boxed rows sharing the card's height (17px foot = its padding).
6. *Fix the "Built for the Mauritius business context" layout; too many locations* → the heading across the top, then
   photo | 4 cards + the 44 / 33 tiles (photo 415px = the column, U13); the 33 places → **10 main towns as chips + "+ 23
   more places"** (the 33-place tile and the FAQ answer keep the full count).
7. *FAQ: the previous mother pages' design, 2 columns of 5* → the starter's two columns of five, numbered, closed, one
   open at a time; the group list dropped (the mock-up's groups only set the order); "Still have a question?" band kept.

Saved: the builder changed and re-pasted with `kti.elPut` (the saved page was the builder's own output, no hand edits):
3e82a8623cfacf0c → a4d1df06db6e03c1 → **b2e33914b09f5ce2** (the second save for the insight titles and the row height).
**Check:** `kti.report` (preview, signed in) at 320 / 375 / 768 / 1440 / 1920: no findings; 10 FAQs closed; the links
the sweep met with Cloudflare 522 (8, all fetched at once) each 200 when fetched one by one.

Written down (say "no, one-off" to undo any):
- `shared/rules/design-rules.md` U14: a title that keeps one line among two-line titles gets lengthened to two lines.
- `products/motherpages-leadership/LEADERSHIP-PAGE.md` → FAQ: always the starter's two columns of five, whatever the
  mock-up's FAQ layout.
- `DESIGN.md`: no corner swooshes; the new looks of §2, §7, §8, §11, §20. `section-map.md` §11 and §20: the changes.
- One-off: the compare row heights, the outcomes fill.

Still open: nothing.

## Stage 2 build (2026-12-04) · session *MP Leadership Training · 2 Build* · draft 31314, sha 3e82a8623cfacf0c

Built from the starter (`products/motherpages-leadership/tools/starter-build.py`) as the approved section map says: the
mock-ups give each section's layout, the starter gives the finish (fonts, cards, bands, tables, FAQ) in the Mauritius
palette (`DESIGN.md`). No form and no enquiry section: the 7 enquiry buttons (§1, §3, §10, §13, §15, §20, §21) open
`/contact/` in a new tab. Stand-in photos in all 6 slots. Every section has an eyebrow (section map: "eyebrow + H2"),
which the mock-ups do not show.

**Check:** `kti.report` on the preview link (signed in) at 320 / 375 / 768 / 1440 / 1920: one H1, 10 FAQs closed, no
sideways scroll, nothing too wide, no spill, nothing out of its box, no dead space, text starts level, no heading over a
photo, 24px section padding everywhere, 47 links 200, Yoast title + 132-character description. The first report found
3 card rows with uneven text starts and a tight compare table at 768: fixed (audit row 5). The job guide's catalogue
filter check (`.kaf-fb` / `.kaf-list`) does not apply: this page's catalogue is the mock-up's accordion, with no filter.

### Each section against its mock-up slice
| § | Slice | Verdict | Note |
|---|---|---|---|
| 1 Hero | 1-s01 | matches · differs on purpose | light hero, copy left, photo right fading in (U27), 4 tiles below; tiles show the real facts (44 courses, not 20); the "Trusted by 500+ organisations" line dropped (Q2); no arrows in the buttons (U32) |
| 2 What is | 1-s01/02 | matches | the 3 paragraphs left; 4 capability tiles and 6 facts right; the course link says 44 courses across 9 areas (mock-up 6); duration half a day to 5 days (the real range) |
| 3 Problems | 1-s02 | matches | 6 cards, each linking a real course (the course name is the link text); band with Get a recommendation |
| 4 Featured | 2-s01 | differs on purpose | the starter's compact card: a navy banner with the course's icon on the left (the mock-up: a tinted icon tile); tags and audiences as the mock-up; lines from the catalogue; Le Morne backdrop dropped (U22/U24) |
| 5 Catalogue | 2-s01/02 | matches · differs on purpose | the mock-up's accordion (first area open, one at a time, cards 4 across); the real 9 areas and 44 courses (the mock-up's 6 areas and 47 are invented) |
| 6 Pathways | 2-s02 | matches · differs on purpose | 3 paths, 3 numbered real courses with level chips, the level guide bar; "New and transitioning managers" → **"New managers"** (U14: the one title that wrapped) |
| 7 Compare | 3-s01/02 | matches | the mock-up's table; phones: 4 stacked cards; levels from the catalogue (Building Your Leadership Identity: Foundation, mock-up Intermediate) |
| 8 Journey | 3-s03 | differs on purpose | the 5 steps as rows beside the outcomes (U26: five cards across beside the outcomes would be under ~170px); outcomes 6 (mock-up 5 + "Make better, faster decisions"), introduced as what the training aims for |
| 9 Skills | 3-s04 | matches · differs on purpose | 6 cards in a row; "Stage 1–6" → level chips; the band gets a button (Explore leadership courses, D8/U34) |
| 10 Applications | 4-s01/02 | matches · differs on purpose | 6 cards with ticks; the lone "Discuss your use cases" button sits in a card band (D8); the header backdrop dropped |
| 11 Local | 4-s03 | matches · differs on purpose | photo left (as tall as the column), 4 cards + 2 fact tiles right; tiles 44 courses / 33 places (not 1,000+ / 30+, Q2); "Industry-relevant examples" → **"Real-world examples"** (U14); "Local facilitators" → Experienced facilitators (Q3); the full list of the 33 places under it (Q12) |
| 12 Delivery | 4-s03 | differs on purpose | the 5 steps as the starter's full-width panel with "What you can expect" (7 items) below, not beside (U26: too narrow beside it); "Measurable impact" → "Focus on application" |
| 13 Formats | 5-s01/02 | matches | the mock-up's table, coloured delivery chips, a tick per benefit, no prices; band with Get a format recommendation |
| 14 Standard vs customised | 5-s03 | matches · differs on purpose | the 2 lists and the 5 chips (each with a line, the starter's); the button sits in a card band (D8), not beside the chips |
| 15 Facilitators | 5-s04 | matches · differs on purpose | 6 cards; the closing line becomes a card band with Find the right facilitator (D8) |
| 16 Testimonials | 6-s01/02 | differs on purpose | the 3 real knowlesti.sg reviews word for word, logo + organisation (Q4); stats 500+ / 50,000+ / 98% dropped (Q2); backdrop dropped |
| 17 Practice | 6-s02/03 | matches · differs on purpose | 3 cards with photo and sector tag; written as example programmes: no head counts, no results claimed (Q6) |
| 18 Insights | 6-s03 | matches | 5 cards, no links |
| 19 Related | 7-s01/02 | matches · differs on purpose | 6 cards, each opening the corporate hub's nearest tab (named in the link); the brochure band dropped (Q7) |
| 20 FAQ | 7-s02/03 | matches · differs on purpose | the 4 groups left (jump links), all 10 questions right under their group labels, closed, one open at a time; "Still have a question?" as a card band |
| 21 CTA | 7-s04 | differs on purpose | the starter's range band: copy left, the landscape right fading in (a heading over a photo is checked against, U16 no overlay), the mock-up's 3 points and 4 service points; buttons without arrows (U32) |
| 22 Footer | 7-s04 | differs on purpose | the site's own footer (Q8) |

### Still open
- Nothing from the section map: every question was settled at its approval (2026-12-04).
- Photos: 6 stand-ins (hero 22282, local 22293, practice 22279 / 22289 / 22290, CTA 22281) until Stage 4.
