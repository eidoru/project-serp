# Portugal · Leadership mother page · review notes

Signed off: 2026-12-08 (user: "sign off the layout and proceed") · draft 9267 sha e60f78c08cb493d0 (checked) · live
5008 untouched, not pushed (the push waits for the user's "push to live").
Stage 4 skipped: 2026-12-08 (user: "No photo sessions", session *MP Leadership Training · 3 Photos*): the stand-ins stay
(6640 hero, 6641 §11 Portugal context and CTA backdrop); no image-prompts.md, no featured image. Nothing saved.
Settled at sign-off: the typography → Bricolage Grotesque + Inter (kept) · the 768 footer's 2 × 2 dead space → left as
it is (the shared footer module, not this page) · stand-ins → kept (Stage 4 skipped) · the unused form 9254 stays in
Forminator (deleting it needs the user's OK).
Pushed to live: 2026-12-08 (user: "Push to live") · draft 9267 sha e60f78c08cb493d0 → live 5008 (before: rawSha
abd5f350f7bd3ad2 = the backup); live keeps its title, slug and empty Yoast title; Yoast description + keyphrase set.
**Check** (`kti.report`, logged out, 320 / 375 / 768 / 1440 / 1920): HTTP 200, one H1, 10 FAQs closed, 50 links none bad,
meta description 131, ogIsHero, 3 stand-ins (kept), no form (by design); layout clean but the shared footer's 2 × 2 at 768
(settled at sign-off).

## Stage 2 · first build (2026-12-08, session *MP Leadership Training · 2 Build*)
Draft **9267**, sha `b1c48e87eff2350f`. `kti.layoutAt` (preview, signed in) clean at 320 / 375 / 768 / 1440 / 1920; 48 links
200 (checked one by one: all at once gave Cloudflare 522s); accordion and FAQ one open at a time; the 7 Contact buttons open
in a new tab. Compared with each mock-up section (`templates/`, page order 1, 5, 2, 4, 3, 6, 7) at 1440:

| § | Section | Verdict |
|---|---|---|
| 1 | Hero | **matches** (navy, serif H1, gold subtitle, photo right fading in, azulejo at the top, 4 tiles split by rules) · *differs on purpose*: no trust line "500+ organisations" (Q2), "44 courses" (not 20), no arrows in the buttons (U32), "Help me choose a course" → `/contact-us/` |
| 2 | What is | **matches** (copy left, 4 square cards, the 3 × 2 fact strip, the link) · *differs*: typical duration "Half a day to 5 days" (the real range) |
| 3 | Problems | **matches** · *differs*: every link a real course (Foundations of Leadership, Leading High-Performance Teams, Coaching and Mentoring Skills, Change Management and Leadership, Leadership Communication, Strategic Leadership) |
| 4 | Featured | **matches** (the mock-up's 6, all real; catalogue levels) |
| 5 | Catalogue | **matches** the accordion (navy open bar, 4-up course cards, one open at a time) · *differs*: Nigeria's 9 areas, 44 courses (Q10); a one-line intro; each area's line inside its panel |
| 6 | Who it's for | **matches** (3 tinted columns, level pills, numbered courses with chips) · *differs*: the legend is a plain card, not a band (U34: no button); real courses replace "Performance Coaching", "Co-creating Your Leadership Legacy", "Leading Transformation" |
| 7 | Compare | **matches** (real table, navy head row); phones: 4 stacked cards |
| 8 | Journey | *differs on purpose*: the 5 steps run down a coloured line through numbered circles, beside the Outcomes card (U26: five cards across beside it would be under 170px wide); 6 outcomes (checklist), framed as aims |
| 9 | Skills | **matches** (6 tall cards, chips; the cream band with the Lisbon photo and tile) · *differs*: "Responsible leadership" (mock-up "Responsible Use", chip Advanced); the band gets an "Explore leadership courses" button (D8) |
| 10 | Applications | **matches** (6 cards, 4 ticks; the ticks share rows) · *differs*: the band has a title and line beside the button (D8) |
| 11 | Portugal context | **matches** (photo from the page's left edge, 4 cards, 2 solid tiles) · *differs*: tiles "44 leadership courses" / "42 places across Portugal" (no invented 1,000+ / 30+, Q2); "Experienced facilitators" (Q3); the 10 towns + "32 more places"; the photo has rounded right corners instead of a fade |
| 12 | Delivery | **matches** the 5 steps with arrows in the gaps · *differs*: "What you can expect" sits under the steps (U26: beside them the cards would be too narrow), 7 points (checklist) |
| 13 | Formats | **matches** (table, navy head, chips, the band); no prices |
| 14 | Standard vs customised | **matches** (2 panels, the 5 icon steps + coral button + tile) |
| 15 | Facilitators | **matches** · *differs*: the band gets a "Find the right facilitator" button (D8) |
| 16 | Testimonials | *differs on purpose*: the 3 real knowlesti.sg reviews word for word, as this site's Customized page quotes them (Q4); no statistics tiles (Q2); "Read all reviews" → knowlesti.sg |
| 17 | Training in practice | **matches** (photo heads, the title over the photo with a text-shadow, 4 labelled rows) · *differs*: tag "Example programme", the Application rows describe the programme (no claimed results, Q6) |
| 18 | Insights | **matches** · *differs*: no "Read insight" links (no real articles) |
| 19 | Related | **matches** (6 cards) · *differs*: the hub's real categories and tabs; "Problem solving & decisions" shortened (U14); no brochure band (Q7) |
| 20 | FAQ | *differs on purpose*: the starter's two columns of five (job guide), the mock-up's 4 groups set the order; the band "Still have a question?" |
| 21 | CTA | **matches** (navy, centred serif H2, 3 points, coral + white buttons, 4 service points, Lisbon at both sides) · *differs*: "44 leadership courses" (not 500+), no arrows (U32) |
| 22 | Footer | the site's own footer (Q8) |

Stage 2 fixes before this sha (first report): hero H1 box off the photo (headingOverPhoto), hero and CTA padding 24px (D2),
the formats head wrapping at 768 (was cut off), shared rows for the application ticks, the context cards and the review
footers, top-aligned practice rows, the formats column widths.

Seen, not ours: in the signed-in preview the theme footer's logo shows its alt text ("knowles logo"); the console has one
`ERR_BLOCKED_BY_CLIENT` (the browser pane's blocker). Not part of this page.

**Still open** (each with its default, applied):
1. **Contact link:** the section map says `/contact/`, but on this site `/contact/` 301-redirects to a lunch talk page; the
   7 buttons link `/contact-us/` (the real Contact Us page, in the site menu). Recorded in `DOMAIN.md` → URLs.
2. **Stand-ins:** 6593, 6582 and 6594 were too narrow for their slots → 6639 (§17 card 1) and 6641 (§9 band, CTA). The final
   photos come at Stage 4 (`image-prompts.md`).

## Stage 2 · rebuild for the new shared rules (2026-12-08, same session)
User: *"Can you rebuild with the new commits in mind?"* The commits after the first build added design rule **U37**, the
**craft rules C1–C15** (`design-rules.md`) and **Words that read as machine-made** (`content-rules.md`). Draft 9267, sha
`c1fa8b32031ef3ec`; `kti.layoutAt` clean at 320 / 375 / 768 / 1440 / 1920; the 11 buttons stay on one line at 320 and 768.

| Rule | What changed |
|---|---|
| U37 | Plain sections (the cream page) alternate with floating panels inset 24px (8px on phones), 32 / 22px corners: **pale azulejo blue** (problems, compare, Portugal context, facilitators, related) and **warm sand** (catalogue, skills, formats, practice); hero and CTA navy. Bands on sand are white. The builder asserts no two kinds in a row |
| C2 · C3 | card text 15px at least; intros at most 65ch; `text-wrap:balance` on headings, `pretty` on paragraphs; non-breaking spaces between numbers and units (durations, "5 days") |
| C4 · C5 | gaps on the 4/8/12/16/24/32 scale (heading → content 24, card → card 16, cards → band 24); cards, bands, accordion items and tiles 16px corners; one resting and one hover shadow, soft |
| C7 | no label wraps from 320 to 1920 (`nowrap`; band arrows hidden under 420px); shorter band labels: "Discuss customisation" (was "Discuss customised training"), "Find a facilitator" ("Find the right facilitator"), "Browse all courses" (§9, "Explore leadership courses"), "Help me choose a format" ("…the right format"); CTA "Explore corporate courses" |
| C8 · C9 · C12 | `:focus-visible` rings (blue, white on navy), a 1px pressed state, named transitions at .22s on one easing; `overflow-x:clip` |
| Content: one fact, one place | the 44 count only in the hero tiles and the catalogue intro (gone from §2's link, §11's tile → "Live online or face to face", the CTA point → "Every level, Foundation to Advanced"); "a reply in less than 1 working day" only in the booking-steps FAQ (§12's point → "Courses at every level, Foundation to Advanced") |
| Content: one main enquiry label | the hero's "Help me choose a course" → **"Get a recommendation"**, as §3 and the CTA (*differs on purpose* from the mock-up's label) |
| Content: words | "unlock" → "build" (§18). Left as they are: "elevate", "empower", "transformative" in the course lines, which are the live page's own course descriptions, not copy we wrote |

Also fixed at 768 (the report's 768 has no scrollbar, so the 767px phone stack did not apply): the formats table stacks up
to 900px; the facilitator cards and the pathway columns share their title rows (U14).

## Tweaks 1 (2026-12-08, session *MP Leadership Training · Tweaks 1*)
User: *"I don't like the overall finish of the web page. Can you follow Nigeria's finish for the leadership page? Keep the
structure but the finish in Portugal colors."* Draft 9267 c1fa8b32031ef3ec → **98cf8381c4d63dfb** (builder re-pasted: no
tweaks since the rebuild); `kti.layoutAt` (preview, signed in) clean at 320 / 375 / 768 / 1440 / 1920; live 5008 untouched.

| Part | Before (the mixed finish) | Now (Nigeria's finish, Portugal colours) |
|---|---|---|
| Type | Source Serif 4 headings, Inter text | Plus Jakarta Sans 800 headings and text |
| Section heads | serif H2, no eyebrow | eyebrow with a gold bar + two-tone H2 (second half coral); 19 eyebrows, Nigeria's wording where it fits |
| Sections | floating rounded panels (blue / sand) on a cream page | full-width tinted sections (pale azulejo blue / warm sand) between white ones (U37 kept) |
| Hero | navy, azulejo corner, 4 facts split by rules | Nigeria's navy gradient, eyebrow, "in Portugal" in gold, facts as glass chips, glass outline button |
| Cards | bare icons, solid tag pills, warm-grey border | icons on tinted tiles, pale tag pills in capitals, pale blue border |
| Card bands | cream with the azulejo corner, coral button | navy with a coral glow, round coral icon, white button |
| CTA | navy, serif H2 | Nigeria's gradient, gold eyebrow "Start the conversation", "in Portugal" in gold |
| Azulejo corners | hero + 8 bands + §14 | removed |

Layouts, words, links and photos unchanged. Written down: `DESIGN.md` → Look (this site's finish). One-off for this page
(not a rule).

## Tweaks 2 (2026-12-08, session *MP Leadership Training · Tweaks 2*)
User's 14-point list (the job command). Draft 9267 98cf8381c4d63dfb → 306c427727e4b39b → 8023eb3e6c84a07b → 5a05eff71dbe6845
→ **6419fa08165685a0** (`kti.elPut`: the builder re-pasted, as no hand tweaks were made since Tweaks 1; the later saves are
this round's own fixes); `kti.layoutAt` (preview, signed in) clean at 320 / 375 / 768 / 1440 / 1920; directory (area, level,
search, pages, reset) and tabs tested; 44 course links open in a new tab; live 5008 untouched.

| # | The user's point | Done |
|---|---|---|
| 1 | Better typography | Bricolage Grotesque (headings, card titles, figures) + Inter (text); bigger H1/H2, 18px leads |
| 2 | Hero facts span the content width, equal spaces | 4 equal glass chips in one row across the content width (2 × 2 under 1000px) |
| 3 | The four cards (Lead yourself …) waste space | **Options A / B** on the draft: A compact 2 × 2 cards (icon, number, title, line); B one list with a widening "reach" bar (you → organisation) |
| 4 | Flat icons → a better set (Nigeria for inspiration) | every content icon is a two-tone SVG Style D icon (`shared/icons/`), navy + accent on a tinted tile, white + gold on navy; two-tone ticks |
| 5 | Sections: no round corners, always span the width | card bands are full-width navy strips with square corners, the content on the content width; a band at a section's end meets the next section (rule **U38**) |
| 6 | Redo the course directory from Nigeria's | Nigeria's area list + numbered paged list with search, plus a level filter; cards with area, level chip and line; 10 a page, numbered pager |
| 7 | §9 band: no side image, button back | photo (BG-01) removed, the button on the right |
| 8 | Redesign Workplace applications | **Options A / B**: A function cards with a tinted header and four numbered uses; B tabs beside one navy panel |
| 9 | Portugal context: inside the content width, no overlaps, redesign | everything in the content width; **Options A / B**: A wide photo with the two facts on it, 4 cards, places strip; B photo with the places on it beside 4 cards + 2 fact tiles |
| 10 | Redesign How this training is delivered | **Options A / B**: A timeline of 5 numbered stops, the promise in a navy panel; B 5 chevron steps, the promise in 3 columns |
| 11 | Card bands: no "blue tile circle" on the edges | the coral glow (the circle at the right edge) and the round icon badge removed |
| 12 | Training in practice: SVG cards, no images | Style D banners (city scene, navy + coral; ladder · cycle · trophy) with the "Example programme" pill; IMG-03…05 dropped |
| 13 | No card band in the FAQ | removed |
| 14 | CTA left-aligned | copy, points and buttons left; the photo on the right only (the left copy of BG-02 removed) |

Written down: `DESIGN.md` → Look and Section looks (this page's look: type, icons, bands, hero, CTA, the option sections);
`shared/rules/design-rules.md` → **U38** (the user said "always": sections and card bands edge to edge, square corners;
U37's floating rounded panels replaced); `shared/ideas.md` #64 (the starters still draw rounded bands); `section-map.md` →
Photos (IMG-03…05, BG-01 dropped; BG-02 right only). One-off (say "rule" to make it one): no card band in the FAQ; the CTA
left-aligned.
Still open: the picks for §2, §10, §11, §12 (A or B each; default A) · the typography (default Bricolage Grotesque + Inter).

## Tweaks 3 (2026-12-08, session *MP Leadership Training · Tweaks 3*)
User's 11-point list (the job command). Draft 9267 6419fa08165685a0 → b893d281348b9168 → **062f1553596ee48b** (`kti.elPut`: the
builder re-pasted; it matched the saved page byte for byte first; the second save made the applications' rows equal below
1200px); `kti.layoutAt` (preview, signed in) clean at 320 / 375 / 768 / 1440 / 1920; live 5008 untouched.

| # | The user's point | Done |
|---|---|---|
| 1 | Card bands span the content width, not the page width | navy bands on the content width (1192px at 1440), square corners kept, inside the section padding |
| 2 | Sections in alternating colours, not all white | the tints were built but a later CSS layer (`.klw-sec{background:#fff}`, same specificity) painted them white; the panel rules now come last: white · pale azulejo blue · white · warm sand … (a little deeper than before) |
| 3 | §2: option A | compact 2 × 2 cards; B removed |
| 4 | §5: no description on the course cards | the line under the name removed |
| 5 | §5: "Showing … of … courses" at the bottom | under the list, left |
| 6 | §5: the cards together as tall as the side bar | a page's rows fill the area list's height exactly (599px at 1440: 5 rows of 110px; 6 rows at ≤1100) |
| 7 | §5: every card one fixed size | equal rows; names clamped to two lines, the area name to one; at ≤767 fixed 104px (112px ≤420) |
| 8 | §5: pagination bottom right | the pager right of the count, under the list |
| 9 | §6: the wrapping legend → a different design | **Options A / B**: A the levels as a three-step scale (number, level, line), one step under each column; B no legend, each column's level pill carries its line |
| 10 | §8: "What the training aims for" placement | kept, as the line under "Outcomes", both beside the icon and left-aligned |
| 11 | §10: option A, each use two lines in every card | B removed; the six short uses say a little more so every use runs two lines at 1440; rows of equal height at every width (2 columns up to 1100px) |
| 12 | §11: option B | A removed |
| 13 | §12: option A, 6 points, each two lines | B removed; "Clear course and level recommendations" dropped; the six points two lines each |
| 14 | §21: remove `ul.pt-cpts` | removed |
| 15 | §21: `ul.pt-serv` across the content width, equal items | four equal glass chips across the content width (as the hero's), 2 × 2 under 1000px |

Written down: `shared/rules/design-rules.md` → **U38** (the user said "must": card bands on the content width, not the page
width); `shared/ideas.md` #64 (the starters, updated) and **#65** (a check for "every section the same background");
`DESIGN.md` → Look (sections, card bands) and Section looks (§2, §5, §6, §8, §10, §11, §12, §21). One-off (say "rule" to
make it one): the directory's fixed card size and rows matching the area list; two-line rows in the applications and the
promise list; the CTA's service points as equal chips.
Still open: the pick for §6's legend (A or B; default A) · the typography (default Bricolage Grotesque + Inter).

### Tweaks 3 follow-up (same session, 2026-12-08)
User's 4 points. Draft 9267 062f1553596ee48b → e1ebd81c480f0493 → **54d0bc2db6b7f11a** (`kti.elPut`, the builder; the second
save puts a 32px gap between the footer's columns at 2 × 2); `kti.layoutAt` clean at 320 / 375 / 1440 / 1920; at 768 the shared
footer's 2 × 2 grid shows a short column (dead space) and the logo starting lower than the next column's heading (the
shared footer module, `kti_starter.footer`, as on the lunch mother page); live 5008 untouched.

| # | The user's point | Done |
|---|---|---|
| 1 | Card bands with rounded corners | 16px corners (the cards' radius), still on the content width |
| 2 | "What you can expect": each point two lines | each point says a little more; all six run two lines of text at 1440 (min. two lines' height elsewhere) |
| 3 | Redesign `pt-ways` in Consistency where it matters | **Options A / B / C**: A five cards (number, icon, way, a line) under a heading with the button; B a stepper, five numbered circles on one coloured line, the button under; C a navy panel, heading + line + button left, the five ways as rows right. Each way now has a line saying what it means |
| 4 | Add the site-wide KTI footer | the global KTI footer in the page (`kti_starter.site_footer`, the lunch mother page's categories, coral accents); the theme's one-line footer hidden on this page only (`#colophon`); `data-site-footer` dropped |

Written down: `shared/rules/design-rules.md` → **U38** (card bands: rounded, 16px); `shared/ideas.md` #64 updated;
`DESIGN.md` → Look (card bands), Section looks (§12, §14, footer). One-off: the promises' wording.
Still open: the picks for §6's legend (A or B; default A) and §14's ways (A, B or C; default A) · the typography (default
Bricolage Grotesque + Inter).

## Tweaks 4 (2026-12-08, session *MP Leadership Training · Tweaks 4*)
User's 3-point list (the job command). Draft 9267 54d0bc2db6b7f11a → 6da5ad99be4b4ea4 → a601bdd93e7a3165 → **280f8ca10455d0a7** (`kti.elPut`, the
builder; it matched the saved page byte for byte first; the second save made the directory group end exactly with the area
list, the third stacks the directory up to 820px, where a two-line name no longer fitted the shorter rows);
`kti.layoutAt` (preview, signed in) clean at 320 / 375 / 1440 / 1920, at 768 only the shared footer's 2 × 2 dead space
(as last round); live 5008 untouched.

| # | The user's point | Done |
|---|---|---|
| 1 | §5: the course list, the pager and "Showing … of … courses" are one group, as tall as the side bar | the area list spans both rows; the list takes no height of its own (`contain:size`), so list + count/pager end exactly with the area list (0px at 821–1920px of page width); the cards a little tighter (10px, 8px ≤1100) so the two-line names still fit the shorter rows (99px at 1440, 76px at 821); up to 820px the directory stacks (the area list above), as on phones |
| 2 | §6: option A; "Senior leaders and executives" line two lines, not three | option B removed; the line now *"Lead with strategic impact, drive transformation and build lasting capability."*: all three columns two lines at 1440 / 1920 (three each at 1024–1100) |
| 3 | §14: option B | the stepper kept; options A and C (and their CSS) removed |

Written down: `DESIGN.md` → Section looks (§5, §6, §14). One-off (say "rule" to make it one): the directory group matching the
area list's height.
Still open: the typography (default Bricolage Grotesque + Inter) · the 768 footer's 2 × 2 dead space (the shared footer module).

### Tweaks 4 follow-up (same session, 2026-12-08)
User's 3 points, then the pick. Draft 9267 280f8ca10455d0a7 → 83344ee1d3234e63 (options A/B/C) → 449cb4e35a090990 → **3aff7a37967f16eb**
(option A only); `kti.layoutAt` clean at 320 / 375 / 1440 / 1920, at 768 only the shared footer's dead space; live 5008 untouched.

| # | The user's point | Done |
|---|---|---|
| 1 | §5: the list's cards together exactly as tall as the side bar, every card one fixed size | the list fills the area list's row (`contain:size`): 5 equal rows (110px at 1440), 6 at ≤1100 (92px); the list's bottom = the area list's bottom (0px) |
| 2 | §5: "Showing … of … courses" and the pager under the list; the card size fixed with or without a pager | the count and pager in the row under the list (16px gap), outside the side bar's height, so a page without a pager keeps the same cards |
| 3 | §5: the level pill crowds a two-line title: a better way | options A (a level line under the name) / B (signal bars instead of the arrow) / C (a corner tab); **the user picked A** (*"I will use Option A for the directory cards"*): the area alone on the top line (no more cut-off area names), the name, then a coloured dot + the level word; B and C removed |
| 4 | §5: the number has a fixed size (*"the kerning of the numbers seem to change the position of the course titles"*) | the number in a 34px column, tabular figures, centred: every title starts at the same x on all five pages |

Written down: `DESIGN.md` → Section looks (§5). One-off (say "rule" to make it one): the level line under the name; the
fixed number column.
Still open: the typography (default Bricolage Grotesque + Inter) · the 768 footer's 2 × 2 dead space (the shared footer module).

### Tweaks 4, second follow-up (same session, 2026-12-08)
User: *"The padding should be fixed when the pagination is gone in the directory section."* The pager is now hidden with
`visibility:hidden` (it keeps its 42px), not removed, so the row under the cards and the space below stay the same: at 1440
the section is 941px with or without a pager (all courses vs one area). Phones: the stacked list still gets shorter with fewer
matches (its rows are fixed, their number is not). Draft 9267 3aff7a37967f16eb → **e60f78c08cb493d0**; live 5008 untouched.

## Tweaks 5 (2026-12-08, session *MP Leadership Training · Tweaks 5*, after Push 1)
User's point (the job command). Draft 9267 e60f78c08cb493d0 → **486a0cfa8d361b69** (`kti.edit`, then `kti.elFlush`);
`kti.layoutAt` (preview, signed in) clean at 320 / 375 / 1440 / 1920, at 768 only the shared footer's dead space; live 5008
untouched (not pushed).

| # | The user's point | Done |
|---|---|---|
| 1 | §1: reposition the hero photo so the standing woman's forehead shows | up to ~1966px of page width the photo box is narrower than the photo's 16:9, so the whole height already showed (her hair ~25px under the hero's top); wider screens crop it top and bottom, and the focus `58% 35%` cut 75px off the top (at 2560: her hair 23px above the edge, the forehead cut). Focus now `58% 0%` (the photo's top always shown): at 2560 her hair sits 34px under the hero's top; nothing changes up to ~1966px. The builder's `pic("IMG-01", …)` too |

Written down: `DESIGN.md` → Section looks (§1). One-off (say "rule" to make it one): anchoring a hero photo at its top when a
head sits near the photo's top edge.
Still open: the 768 footer's 2 × 2 dead space (the shared footer module).
