# Qatar · Corporate mother page · review notes

Signed off: 2026-12-16 (user: "signed off"; draft 93301, sha 37053810d2cd9e3d, after Tweaks 1–11)
Settled at sign-off: stand-in photos 93278 (hero) and 93282 (CTA) → final photos at Stage 4 on the user's word ·
Lunch & Learn → kept (§13 format row, §19 card, a FAQ answer) · at the push the live hub 70103 keeps its title, slug and
Yoast title and takes the draft's meta description, keyphrase and breadcrumb title · Nurturing Your Self-Esteem → kept
beside Self-Esteem (276 courses) · the leadership page's known flags (footer columns, §14 at 768 before Tweaks 10, `.g3`
4px) → as the leadership page. Recorded in `DOMAIN.md` (Status, Decisions) and `section-map.md` (approved with defaults).
Note (own mistake, Tweaks 7): the first §14 options were sent as screenshots instead of saved on the draft with Option
labels (`shared/PIPELINE.md` → Stage 3: "No screenshots"); put right in Tweaks 8.

## Stage 2 · 2026-12-16 (session *MP Corporate Training · 2 Build*) · draft 93301, sha 616d9dd7fe00e6f1
No mock-ups: each section is compared with the **Qatar leadership page 81405** (the look, section map Q8), read at build
time from `motherpages-leadership/reference-81405.html`.

| # | Section | Verdict | Note |
|---|---|---|---|
| 1 | Hero | matches | the arch photo (stand-in 93278) and the fact strip; eyebrow "Corporate training for Qatar organisations"; no arrows in the buttons (U32) |
| 2 | What is | matches | 2×2 cards, facts panel, centred link; "Work better together" → "Work together" so the four descriptions start level at 1440 (U14) |
| 3 | Problems | matches | 6 cards → a real course each; card band |
| 4 | Popular | matches | the featured cards' Style D icon header; the meta shows the category where the leadership page shows the level |
| 5 | Catalogue | differs on purpose | the product's directory, not the leadership accordion (`CORPORATE-PAGE.md` → About the categories): the leadership head, search field, tiles and cards, own layer for the category list, numbered cards (9 rows × 3, "Page n of 11") and pager; phones: a scrolling chip row (`kti.layoutAt` lists it as `.mc-dside ← .mc-dcat (cut off)`: the scroller, intended) |
| 6 | Pathways | differs on purpose | no photo and no level legend (2 photos only, no levels: section map §6); category chips for level chips; a link to the leadership page in the intro; card band |
| 7 | Compare | matches | category chips (they wrap in their cell at 1280) |
| 8–9 | Journey · Skills | matches | skills chips = Core skills · Team skills · Leadership; the navy band's dark card band |
| 10 | Applications | differs on purpose | no photo; a plain centred row (U39: §9 has a band) |
| 11 | In Qatar | matches | the same outline, 4 places and chips |
| 12–13 | Delivery · Formats | matches | formats: Lunch and learn 45–90 minutes kept (Q5); card band |
| 14–15 | Customised · Facilitators | matches | plain rows (U39) |
| 16 | Testimonials | matches | the leadership page's 3 reviews, word for word, with their logos |
| 17 | Practice | matches | 3 illustrations, no results; a card band (section map) |
| 18 | Insights | differs on purpose | no photo (section map §18): the head with a short lead left, the 5 cards right |
| 19 | More ways to train | matches | 3 cards with the leadership banners: Leadership · Customized · Lunch & Learn hubs |
| 20 | FAQ | matches | 10, closed, one open at a time, 4 group heads; a plain row |
| 21 | CTA | matches | maroon band over BG-01 (stand-in 93282), the pattern, 3 points + 4 services |
| — | Footer | matches | the leadership page's in-page footer (the home page's details) |

**Report (`kti.layoutAt`, signed in, 7 widths):** no sideways scroll, spill, broken image or heading over a photo; the
flags left are the leadership page's own (its review notes): footer columns at 768/1180/1280, the §14 cards 90px at 768,
`.mc-g3` 4px. The link check of `kti.report` met Cloudflare 522s on this server (276 links at once); the Intake's curl
found 276/276 course links 200 today.

**Still open** (each with its default; a sign-off accepts them):
1. Stand-in photos 93278 (hero) and 93282 (CTA) until Stage 4 → default: Stage 4 on your word (section map Q3).
2. Lunch & Learn kept (§13 format row, §19 card) → default: keep (Q5).
3. At the push the live hub keeps its title, slug and Yoast title, and takes the description, keyphrase and breadcrumb → default as written (Q7).
4. Nurturing Your Self-Esteem kept beside Self-Esteem (both open the same page) → default: keep, 276 courses (Q9).

## Tweaks 1 · 2026-12-16 (in *MP Corporate Training · 2 Build + review*) · sha fe84fcaaeb178669
User: *"In the course directory, use Nigeria's design."*
1. §5 → Nigeria's corporate hub directory (live 120, measured at 1440: 280px category card, 40px buttons, 65px cards,
   56px search with a button, dots + arrows under the course column), in this page's colours: maroon for the chosen
   category, the Search button, the dots and arrows; a darker gold (#9C7316) for the numbers and card arrows (Nigeria's
   amber); the category icons from the page's library set in maroon. Qatar's column is narrower (side header): 3 columns
   from a 1150px column (1920), 2 below (1440: 13 pages, "Page n of 13"). **Done.**
2. Found while checking: Nigeria's page count (`Math.round`) dropped a last page of one column (Communication, 33
   courses = 22 + 11, showed one page with "next" off). Ceiling + the last page at the scroll end. **Done** (Nigeria's and
   Seychelles's live pages use the same script: not changed here).
`kti.layoutAt` signed in at 320/375/768/1180/1280/1440/1920: the known flags only (footer columns, §14 at 768, `.mc-g3` 4px)
and the phones' scrolling category row; hand check: `#fusion-tab-<id>` opens Communication, search, pager to page 13 of 13.

## Tweaks 2 · 2026-12-16 · sha f28970eea4679635
User: *"In the CTA section, let's try to left align instead of centered."* (a trial: "let's try")
1. §21 CTA left-aligned: the eyebrow (gold line before it only), heading, paragraph, the 3 points, the two buttons and the
   4-service strip all start at the content edge (measured at 1440: every part at the same left edge); the service strip's
   line now runs the content width. The faint backdrop and pattern unchanged. **Differs on purpose** from the leadership
   page's centred CTA. **Done.** `kti.layoutAt` 7 widths: the known flags only.

## Tweaks 3 · 2026-12-16 · sha 27ff80ec59d87817
User marked two elements: (1) §18 `#mc-insights`: *"Restructure the section layout."* (2) §14's plain row: *"All instances of
this in other sections should be a card band."*
1. §18: the head-left / cards-right layout left the left column empty under a short head. Now the head spans the content
   width and the five ideas sit in one row of cards (tinted number tile, title, line); the titles share rows so every
   line starts level (measured: 1440 all at 142px, 1920 all at 142px); below a 1000px column (1280 window) two columns
   with the fifth across; phones one column. **Done.**
2. The four plain centred rows (§10 Applications, §14 Customised, §15 Facilitators, §20 FAQ) are card bands now, in the
   bands' own words and library icons (briefcase, toggle, medal, chat); 9 bands on the page (§9's dark). **Differs on
   purpose from U39** (bands 2–3 sections apart, none in the FAQ): the user's word for this page, so §9–§10 and §13–§14–§15
   carry bands in a row. **Done.**
`kti.layoutAt` signed in at 7 widths: the known flags only.

## Tweaks 4 · 2026-12-16 · sha 7cbf7f3dbfbabe2b
User marked 8 elements (their tab had loaded before Tweaks 2–3, so items 2, 5 and the CTA alignment were already saved).
1. §8 outcomes: *"Each check item must only have 2 lines"*: the six lines shortened (e.g. "Stronger teamwork across
   departments"); measured: 2 lines at most at 375/768/1280/1440/1920. **Done.**
2. *"Turn all instances of this in other sections into card bands"*: already done in Tweaks 3 (no plain row left). **Done.**
3. §12 what you can expect: *"Each check item must only 1 lines"*: shorter items, two columns of four from a 768px column
   (`nowrap` there), one column on phones; measured 1 line at 375/768/1280/1440/1920. **Done.**
4. §13 delivery bar: *"Span the card width, do this for all cards"*: the bar was inset 32px with a line above it because the
   footer's copyright-bar rule `.mc-fbar` (footer.md: `x-fbar` is a reserved footer name) also matched the formats bar of the
   same class; the formats cards now reset it: the bar spans the card's text width, no line. The Qatar **leadership page**
   (live 81405) has the same clash (its `.ml-fbar` formats bars). **Done** here.
5. §18: *"Fix the layout. I don't like that the header below is whitespace."*: already done in Tweaks 3 (head across the
   top, one row of five cards). **Done.**
6. §19: *"Enlarge the banner for each card"*: 76 → 120px, the art drawn 1.25× in a 400 × 120 box. **Done.**
7. §20: *"Ungroup and go back to 5 row per each columns of 2"*: no group heads; two cards of five questions (01–05, 06–10). **Done.**
8. §21: *"Left align the CTA with the image on the right visible separating with a fade."*: copy left (Tweaks 2), the photo
   (stand-in 93282) now fully visible in the right 58% of the band, fading in from its left edge over 55% of its width
   (smootherstep, 14 stops, U27), no colour overlay (U16); the copy kept to min(600px, 54%); phones: no photo (D11). **Done.**
`kti.layoutAt` signed in at 7 widths: the known flags only.

## Tweaks 5 · 2026-12-16 · sha 969627901240323f
1. CTA service strip (*"Remove this"*): removed (Fast response · Tailored recommendations · Flexible delivery · End-to-end support). **Done.**
2. CTA pattern (*"The decorative design … should fade out to the image"*; it is the leadership page's 8-point star line
   pattern): solid to 30% of the band, gone by 54%, before the photo (from 42%); phones: unchanged (no photo there). **Done.**
3. FAQ (*"Don't encase them in a card"*): two plain lists of five, a line above, between and below the questions. **Done.**
4. §14 the five ways (*"2 line description only on each"*): a 20ch measure, balanced: 2 lines each at 320–1920 (one
   column under a 480px column). **Done.**
5. §12 what you can expect (*"Lengthen each but do not wrap each item"*): longer items (e.g. "Expert-led, facilitated group
   discussion", "A reply to enquiries within 1 working day"), one line each from a 600px column; "What you can expect" sits
   above the list up to a 1200px column so the two columns have room (1440: it was beside it and the longer items ran
   out of the panel). On phones (320/375) they take 2 lines: there is no room for a 40-character line at 15.5px. **Done.**
`kti.layoutAt` signed in: the known flags only.

## Tweaks 6 · 2026-12-16 · sha 4361debe4c46b61b
1. §4 popular cards, "View Course" (*"Align to right"*): on the right of the card foot (24px from the edge, as the text). **Done.**
2. §5 "Showing 276 of 276 courses" (*"Same font size"*): the number had the leadership page's area-count pill class
   (`.mc-count`: 13px, padded, a tint, hidden on phones); renamed `.mc-dcount`: 14px bold, inline, on phones too. **Done.**
   Lesson: an own-layer class must not reuse a leadership class name (`CORPORATE-PAGE.md` → About the look), counters included.
3. §6 pathway promises (*"Wrap to 1 line only"*): "Strong everyday foundations." · "Better teamwork and service." · "Lead
   people and steer change."; one line each at 375/768/1280/1440/1920. **Done.**

## Tweaks 7 · 2026-12-16 · sha 50edd329058269de
1. §8 journey (*"Description must wrap to 3 lines"*): one 186px measure at every width, "Build" shortened ("Strengthen core
   skills: communication, productivity and focus."); 3 lines each at 375/768/1280/1440/1920. **Done.**
2. §8 outcomes (*"Wrap to 2 lines"*): a 200px measure, the last lengthened ("Skills that keep growing with practice");
   2 lines each at 375–1920. **Done.**
3. §14 standard vs customised (*"Find me a diff design (Give me 3 options)"*): three options drawn in the page, not saved:
   **A** split panel (one card, white half + maroon-tinted half, a gold "+" on the seam) · **B** paired rows (five rows,
   each standard item → its customised counterpart) · **C** foundation + layer (navy card with gold ticks, a white card with
   numbered items laid over its right edge). **Open:** the user picks one.
4. §21 points (*"Put to bottom edge in one row and span to content width with each have equal width"*): under the buttons,
   a frosted maroon strip on the band's bottom edge (no bottom padding), the content width, three equal cells (1440: 343px
   each), stacked on phones; unlike the hero's white fact card (U33). **Done.**

## Tweaks 8 · 2026-12-16 · sha 4a3e3cf41ac57067
0. *"I can't see the options in the draft."*: Tweaks 7's three §14 options had been sent as pictures, not saved. They are on the
   draft now, stacked in §14 with a temporary dashed label each (Option A · Split panel / B · Paired rows / C · Foundation +
   layer); the old two cards are out. **Open:** the user's pick; then only that one stays, unlabelled.
1. §21 points (*"Add one more, and then span the card width to page width but keep the contents to content width"*): a 4th
   point "Onsite or online in Qatar"; the frosted bar runs edge to edge on the band's bottom edge, its 4 equal cells inside
   the content width (1440: 258px each, icon over the label, one line; 2 × 2 under a 1060px column; stacked on phones). **Done.**
2. §20 FAQ (*"Change the look"*): each question its own white card (14px corners, hairline, soft shadow), the number in a
   tinted tile, the plus in a round button; the open question's border, tile and button turn maroon. **Done.**

## Tweaks 9 · 2026-12-16 · sha 050f3c572b2d0a4b
User: *"I don't like all 3"* (A split panel · B paired rows · C foundation + layer: all three were two lists of ticks). Three
new directions on the draft in §14, each with a dashed label:
- **D · Icon tiles in two rows:** a blue-tinted row "What stays standard" and a maroon-tinted row "What we customise", each a
  label column + five white tiles, one library icon per item.
- **E · Comparison table:** ten rows (the five standard + the five customised items), columns "Standard course" and
  "Customised programme" (maroon head, tinted column); ticks where included, dashes where not.
- **F · Two statement cards:** navy "5 things that stay the same" and maroon "5 things we tailor to you", a big gold 5, the
  items as chips.
**Open:** the user's pick (or none: then ask what they want the section to do).

## Tweaks 10 · 2026-12-16 · sha eebe9d492b655b14
1. §14 (*"Let's do Option D. But each header must be 2 lines ONLY"*): option D stays (two tinted rows, a label column + five
   white icon tiles), its label and options E/F gone; "What stays / standard" and "What we / customise" on exactly two
   lines (a 150px measure) at 320–1920. **Settled** (the open question of Tweaks 7–9).
2. §21 bar (*"Shorten the height, and put the icons beside the text"*): 89 → 52px, icon beside each label, one line each
   (15px; 1440: 258px cells, no overflow). **Done.**

## Tweaks 11 · 2026-12-16 · sha 37053810d2cd9e3d
1. §14 option D tiles (*"MUST ONLY BE 2 LINES FOR ALL"*): the ten lines shortened (e.g. "Proven, research-based
   frameworks", "Case studies from your industry", "Focus on workplace use", "Format and location in Qatar") and set in a
   150px measure; up to a 1300px column the row heading sits above the tiles (beside them at 1440 each tile had only 109px);
   measured: every tile and both headings on exactly 2 lines at 320/375/768/1180/1280/1440/1600/1920. **Done.**
