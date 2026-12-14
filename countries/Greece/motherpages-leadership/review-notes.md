# Greece · Leadership mother page · review notes

## Tweaks 8 · every redirection in a new tab (2026-12-14, session *MP Leadership Training · Tweaks 7*, live 5705)
List: *"Any redirections should open in a new tab. Confirm this."*

- **Checked** the saved page (sha `de086c0603f1633c`): 89 links, 3 same-page jumps (`#ml-catalogue`, stay), 86 to other pages, 84 already
  `target="_blank" rel="noopener"`. **Two did not:** the hero's "Help me choose a course" and the CTA's "Get a recommendation"
  (both → the Contact page; built before D5 named the Contact page).
- **Changed:** both now `target="_blank" rel="noopener"` (one `kti.edit` on live 5705, flushed) → **`056da2ca4052f7ff`**; the
  builder's two lines too (`build-page.py`, so a rebuild keeps it).
- **Confirmed on the live page** (rendered, signed in): 91 links in the sections, 87 open in a new tab, all with `noopener`,
  the rest are the 3 same-page jumps (+ 1 tel/mailto); the 44 script-built catalogue cards, walked through every pager page:
  all new tab. No other script navigation on the page.
- **Not ours:** the theme's header menu and footer (33 links) open in the same tab: site-wide theme settings, outside the page.
- **Rule:** already `shared/rules/design-rules.md` → D5 (user, 2026-12-14, the Contact page included); nothing new written.

## Tweaks 7 · Greek icons, the Greek key on every section, fixed catalogue cards, §2 and §3 lines (2026-12-14, session *MP Leadership Training · Tweaks 6*, after the push)
User: *"All sections should have the top decorative design except for the hero. Change all existing SVG icons with
Greek-inspired icons. Scaffold high quality SVG icons for this."* · *"Make sure all cards in ml-catalogue are of fixed height.
And all headers may wrap to 2 lines but all descriptions must have 2 lines."* · *"Reduce the length of the paragraphs in the
ml-what such that its last line is just at the bottom of klw-cats2 ml-caps"* · *"All pt-g3 pt-probs headers must be two lines.
All descriptions of it must be 3 lines as well."* · *"…no pagination on some categories in the mlt-topics section, just
leave a whitespace as if there is pagination."* Saved on **live 5705** (no draft since the push): dc77d209 → 3326f27e →
**de086c0603f1633c** (`kti.elPut` + flush). `kti.layoutAt` logged out **clean** at 320 / 375 / 768 / 1440 / 1920; `kti.check`
OK (one H1, 10 FAQs closed, no duplicate ids). Measured in frames at the five widths: catalogue cards all 276px, no
description clipped; §3 titles 2 lines and descriptions 3 everywhere; §2 last line = the cards' foot at 1440 and 1920
(stacked below); the Greek key on every section but the hero.

- **Icons:** a new **Greek set** of 53 Style D icons (`shared/tools/kti_greek.py`, registered as set 5 in `kti_cardart.py`,
  exported to `shared/icons/`: 209 icons), checked as rendered sheets on light and navy (tripod, sandal, laurel, sundial,
  chorus, stele redrawn after the first sheet). Every icon on the page is Greek: 52 subjects, `GREEKMAP` (34 earlier
  subjects → one Greek each) and `GC_IC` (44 courses, all different); 71 small inline glyphs are the same icons in one colour.
  Arrows, chevrons, search and ticks stay line icons (controls, not pictures). The page grew 511 → 641 KB.
- **Greek key:** the nine sections without it (featured, pathways, journey, applications, delivery, custom, testimonials,
  insights, FAQ) have it now.
- **§5:** 44 short card lines (`CARD_LINE`, 48–62 characters, each two lines from 224/235 to 280px); the title clamped to two
  lines with two lines' room; the description box ≤250px; phones: 16px padding, the chevron at the card's foot. One page
  (an area or a search with ≤6 courses): the pager is hidden but keeps its room. The `mlt-topics` request is the **lunch**
  page's section: the same done here for the catalogue; the lunch page is not touched in this session.
- **§2:** paragraphs shortened (3 + 4 + 3 → 2 + 3 + 2 lines at 1440); the cards' column stretches to the text column, so
  both start together and the last line ends at the cards' foot.
- **§3:** three lines rewritten (delegation title; the new-managers, coaching and alignment descriptions); 262px measure.
- **Learned / written down:** this site's look → `DESIGN.md`; the Greek set → `shared/rules/svg-style-guide.md` and
  `shared/icons/README.md`. One-off otherwise.

## Push 1 and the draft removed (2026-12-14, session *MP Leadership Training · Tweaks 6*)
User: *"Push to live. Remove the draft."* Draft 9423 (dc77d20985053c3f) → live **5705** by `kti.push` (the live page was
still the backup, ec56b4fbfe7d349b), flushed; the live page kept its title, slug and Yoast title, and took the Yoast
description and keyphrase (section map Q9). `kti.check` logged out: one H1, 10 FAQs closed, no form, only stand-ins
(3), og image = the hero; `kti.layoutAt` logged out clean at 320 / 375 / 768 / 1440 / 1920. Then draft 9423 → **trash**
(restorable; not deleted permanently). Later tweaks go on live 5705. The REST `DELETE` method answers 404 on this host:
the trash went through a POST with `X-HTTP-Method-Override: DELETE` (`DOMAIN.md`; tool idea `shared/ideas.md` #69).

## Tweaks 6 · the catalogue as the Seychelles course directory, hero button spacing (2026-12-14, session *MP Leadership Training · Tweaks 6*)
User: *"Change the ml-catalogue to follow this look"* (a screenshot of the Seychelles leadership page 10624's *Browse All
Leadership Courses*), then *"Also, increase the top padding of the hero buttons. It must have the same padding as the bottom
padding."* Saved 1379cf3de39e8346 → e11b578a69c530b9 → **dc77d20985053c3f** (whole builds, `kti.elPut` + flush).
`kti.layoutAt` (preview, signed in) **clean** at 320 / 375 / 768 / 1440 / 1920. By hand at 1440: chips (People &
Performance 9, Change 7), search "crisis" 2, no match → message, reset → 44.

- **§5 catalogue** = the Seychelles directory (`countries/Seychelles/motherpages-leadership/reference-10624.html`, `sl-`),
  rebuilt as `gc-` in this page's look: area chips + search, "Showing n of 44 leadership courses", course cards 3 × 2 per
  page (2 columns ≤900px, 1 column × 3 rows ≤600px, so 15 dots fit at 320), navy banners with the area pill, a Style D
  icon per course (`GC_IC`, asserted for all 44) and a wave in the area colour lightened (sky and olive barely showed on
  the navy), serif titles, coral "View course" and search button. Eyebrow "Course directory"; the lead as the screenshot.
  Nigeria's area list, numbered list and pager (and their CSS) removed.
- **Pager fix:** the reference script rounds the page count, so an area of 7 courses got 1 dot and the arrows could not
  reach the 7th card; here a part page counts and the scroll's end is the last page (Change: 2 dots; All: 8). The live
  Seychelles page 10624 still has that slip (not this job).
- **Hero:** the space above the buttons 24 → 36px, the same as under them to the fact strip (36 / 36 at 1920 and 375).
- **Learned / written down:** this site's look → `DESIGN.md` (§5 row, hero row). One-off otherwise; nothing for `rules/`.

**Still open** (defaults in use): the Greece map borders (as drawn, `DOMAIN.md`); the CTA layout (copy left, photo right).

## Tweaks 5 · Nigeria's what / catalogue / compare / journey, pathways B, formats B, section padding, no enquiry section (2026-12-14, session *MP Leadership Training · Tweaks 5*)
User: *"Replicate Nigeria's Mother Pages Leadership for ml-what · … for ml-catalogue · Option B for ml-pathways · … for ml-compare ·
… for ml-journey · Option B for ml-formats, but the pills must be anchored to the bottom, not the description. Also, each
t4-fb__kb content must be 2 lines always to keep consistency. · Increase the padding between sections as well."* Then:
*"Also, there is no enquiry section for Leadership pages. Remove it."*
Saved 35d892a7a3a7dee9 → 89e0c71d8ae298c3 → dc42d28a78b1c2e7 → **0e80e8c78fadf559** (whole builds, `kti.elPut` + flush; the
fix saves: catalogue rows, then the pager at 320px). `kti.layoutAt` (preview, signed in) **clean** at 320 / 375 / 768 / 1440 /
1920. By hand: catalogue area filter (9), search, no match → message, reset → 44; every key benefit 2 lines at 320 / 375 /
768 / 1000 / 1440 / 1920, the pills level across each row.

- **§2, §5, §7, §8 = Nigeria's layouts** (`countries/Nigeria/motherpages-leadership/build-page.py`, live 5739, checked the
  same day), with this page's words, palette, serif headings and Style D icons (Nigeria: line icons):
  §2 intro beside 4 numbered capability cards, the 6 facts in a glass strip, the "Available courses" line (the trust line
  above the section went with the old layout; its fact is in the hero and §11) · §5 head + course search, area list
  beside the numbered course list, paged sideways (Nigeria's script) · §7 4 navy-headed cards, rows shared · §8 one-row
  step cards beside the outcomes card. New leads under the §7 and §8 headings (Nigeria has them).
- **§5 rows:** 6 per page above 900px (Nigeria: 8 beside its 10 area buttons; here 7 buttons, so 8 rows were 38px and
  two-line names spilled: `kti.layoutAt` outOfBox), 8 below 900px (6 made 8 page dots, too wide at 320px).
- **§6 pathways:** Tweaks 4 B kept (one road 1–9); A and C removed. **§13 formats:** Tweaks 4 B kept; the delivery pills
  moved to the card's foot (`margin-top:auto`), every key benefit two lines (measure 300px, a 2-line minimum; ≤420px 13.5px
  text and tighter padding, still 2 lines at 320).
- **Section padding:** 24 → 48px top and bottom (40 ≤767px, 32 ≤480px); the hero keeps its 24px top.
- **Enquiry section removed** (one HTML widget now, no form markers); every enquiry button → the Contact page
  (`/contact/`, 34); one FAQ answer no longer mentions "the enquiry form". Form 9422 stays on the site, unused: deleting it
  needs your word.
- The unpicked Tweaks 4 options, their CSS blocks and their script removed.
- **Learned / written down:** *no enquiry section on leadership pages* → a product rule (`LEADERSHIP-PAGE.md` → Sections, Form;
  `rules/leadership-checklist.md`), the starter still builds one → `shared/ideas.md` #68. The section padding, the picks,
  the catalogue's 6 rows → `DESIGN.md` (this site only). Say "rule" to make the 48px padding a rule for every leadership page.

**Follow-ups** (same session): *"Can you vary the colors for each section? I hate that some adjacent sections have the same solid
background color."* The sand panels faded into the same cream as the plain sections between them. Every section now has its
own **solid** light tone (no fade), never the same as its neighbours: cream · sand · Aegean blue · olive mist · blush · teal
mist · gold cream · white (one, pathways); the hero and the navy CTA keep theirs (`SECBG` in the builder, asserted). Then
*"the klw-cards must have their headers wrap to 2 lines always"*: the §7 compare cards' heads (`klw-ccard__h`; "Strategic
Leadership" was on one line) now wrap to two lines: a 180px measure (wider than "Mentoring Skills" 161px, narrower than
"Strategic Leadership" 206px) + a 2-line minimum, 2 lines at 320 / 375 / 768 / 1000 / 1440 / 1920. Saved 0e80e8c78fadf559 →
37a99c01aebcbcda → **d981423b22673f1b**; `kti.layoutAt` clean at 5 widths. The builder no longer reads the form ID.

**Still open** (defaults in use):
1. **Greece map borders**: default as drawn (geoBoundaries outline, 4 pins). → `DOMAIN.md` → *Map borders approved*.
2. **CTA layout:** default copy left with the photo on the right. → this file.
3. **Form 9422** (no longer on the page): default keep it on the site, unused. → `DOMAIN.md` → Enquiry form ID.

## Tweaks 4 · five what options, new catalogue / pathways / compare / outcomes / formats options, delivery B, FAQ fix, CTA points (2026-12-14, session *MP Leadership Training · Tweaks 4*)
User: *"Generate 5 options for ml-what · Generate more design options for ml-catalogue · I still don't like ml-pathways ·
More design options for ml-compare · Redesign t2-ja__out in ml-journey · Option B in ml-delivery · Redesign ml-formats ·
Fix the ml-faq section · Turn the pt-cpts gr-cpts in CTA to 4 and span the entire thing to content width with equal spacing"*
Saved 2ac1a89fd8d207e1 → ec2457c101c7e706 → 486445a47faaf750 → b38b458aa21f7d4a → **35d892a7a3a7dee9** (whole builds,
`kti.elPut` + flush; the fix saves: paragraph colours in the new options, the temple's base 3 × 2, the level board's
double Intermediate column, a CSS brace slip of mine in the Tweaks 2 layer, journey C stacked below 1150px).
`kti.layoutAt` (preview, signed in) **clean** at 320 / 375 / 768 / 1440 / 1920. By hand: §2 D tabs, §5 C search ("coach" → 7,
none → message, empty → 44), §5 B shelf scroll, §7 A selects, §7 C flip and back (focus moves to the face shown).

- **New options** (t4-*; Tweaks 3's options of §2, 5, 6, 7 and their CSS removed; words and links unchanged):
  | § | A | B | C | D | E |
  |---|---|---|---|---|---|
  | 2 what | dictionary entry: the 3 answers as numbered senses, the 4 capabilities as Roman numerals I–IV on navy, the facts as a spec sheet | Greek temple: definition as the architrave under a pediment (column icon), 4 fluted columns, the 6 facts on the base steps, why / what changes under it | statement: the definition as one large serif line, 2 columns, an open icon row, the facts in a navy band | explorer: 5 tabs down the left, one answer at a time | bento: navy definition tile + why / what changes, 4 capability tiles, 6 fact tiles |
  | 5 catalogue | level board: Foundation (10) · Intermediate (28, double column) · Advanced (6), each course with its area | shelves: one row per area, its course cards on a sideways-scrolling shelf with arrows | search + A to Z: live filter, all 44 under their letters | | |
  | 6 pathways | metro map: one coloured line per audience, 3 course stops, "Start here" | one road: the 9 courses numbered 1–9 in three coloured stretches | boarding passes: a ticket per audience, the 3 courses as the route, a tear-off stub | | |
  | 7 compare | head to head: pick any two of the four, read them row by row | spectrum: the four along a line from new to senior leadership | flip cards: front = when to choose; turn for purpose, audience, link | | |
  | 8 outcomes (t2-ja__out; the timeline kept) | chips: one-line pills under a centred heading | light split card: serif heading left, numbered outcomes right | medallion: navy medallion, three outcomes either side | | |
  | 13 formats | time ruler: the six along a line, shortest to longest, a card under each | duration cards 3 × 2, duration large on top | time bars: a bar per format showing the time it takes | | |
- **§12 delivery:** Tweaks 3's B kept (number tiles + the tinted promises card); A removed.
- **§20 FAQ (fixed):** a missing comma in the builder (Tweaks 3, when the "Still have a question?" row came out) glued the
  section's class string onto its content: the FAQ lost `ml-faqsec` (narrow, unstyled questions) and showed the text
  "klw-sec ml-faqsec" under it. Comma back: the two styled columns of five again.
- **§21 CTA:** 4 points (*Onsite or live online* added: a real fact, DOMAIN.md) in 4 equal columns across the content
  width, in a navy glass strip where it crosses the photo (no text straight on the photo, U16); 2 × 2 on phones, 1 column ≤420px.
- **Also fixed at 320px** (older sections): applications B items and heading, skills B stage tags no longer overflow.
- **Learned:** one-off (this page). The FAQ slip is a builder mistake, not a rule. Nothing new for `rules/`.

**Still open** (defaults in use):
1. **Greece map borders**: default as drawn (geoBoundaries outline, 4 pins). → `DOMAIN.md` → *Map borders approved*.
2. **CTA layout:** default copy left with the photo on the right. → this file.
3. **Option picks:** §2 (A–E), §5, §6, §7, §8 outcomes, §13 (A–C each): no default; all options show until the next list picks.

## Tweaks 3 · the picks, five new option pairs, CTA / leaves / FAQ / hero (2026-12-14, session *MP Leadership Training · Tweaks 2*)
User: *"i don't like everything, except for: featured A, journey A (but each checked item must only be 1 line), skills B,
applications B, local A, formats B (but right align the pills and the check items), custom A (each check item must wrap
to 2 lines), practice A, related A. For the ones I don't like, find me other designs. CTA: Move pt-cpts gr-cpts below
the hero buttons and remove pt-serv. Remove the leafy decorations. FAQ: Remove Still have a question Ask us Anything.
Hero: Fix pt-htiles because it has a shadow inside a card inside a card."*
Saved 37e43c108ec7a31f → b4cf9c36024db061 → **2ac1a89fd8d207e1** (fix: §7 A heads in a shared row, U14 at 768).
`kti.layoutAt` (preview, signed in) **clean** at 320 / 375 / 768 / 1440 / 1920.

- **Picks kept, the other options removed** (markup and CSS): featured A, journey A, skills B, applications B, local A,
  formats B, custom A, practice A, related A (DESIGN.md → Section looks).
  - Journey: the outcomes panel now has its heading on top and the six outcomes in two columns, one line each, measured
    at 1920 / 1440 / 1024 / 768 (all `1`); phones (375) wrap, the line being wider than the screen.
  - Formats: the delivery pills and the key benefit right-aligned at every width above 640 (phones: left, stacked).
  - Custom: every item two lines, measured at 1920 / 1440 / 1024 / 768 (all `2`): a 440px text measure, and the one short
    item lengthened to *"A robust, research-based core framework that every programme is built on."*; phones wrap to 3.
- **New options** (t3-*; each different from the original, Tweaks 1, and both Tweaks 2 options):
  | § | Option A | Option B |
  |---|---|---|
  | 2 what | Three answers: "What it is · Why it matters · What changes" cards; capabilities in one strip; the 6 facts in a 3 × 2 grid | Colour mosaic: the 4 capabilities as solid colour tiles beside the copy; the 6 facts in one white strip |
  | 5 catalogue | Area rows: name, count and line left, the courses as pills with a level dot right; all visible | Filter + grid: area chips (All first) filter 44 compact course cards, 4 across |
  | 6 pathways | Level switcher: 3 level buttons; the chosen audience left, its 3 courses as a numbered stepper right | Pathway matrix: a table, one column per audience, one row per step (stacked cards up to 900px) |
  | 7 compare | Big 2 × 2 cards: solid colour head (course + level), "choose it when" in large italic, purpose, audience, a button | Compare rows: one bar per course with its purpose and level; open a bar for when to choose and who it is for |
  | 12 delivery | Zig-zag: steps left and right of a centre line; the promises in a sand panel | Number tiles with large outlined numerals; the promises in a tinted card |
- **CTA:** the 3 points moved under the CTA's two buttons (read as the CTA's buttons: the points are the CTA's); the 4
  service points removed. **Leaves:** every olive sprig and corner branch removed (DESIGN.md). **FAQ:** the "Still have a
  question? · Ask us anything" row removed. **Hero:** the fact tiles inside the white strip lost their own shadow
  (Tweaks 1-era rule left on them).
- **Photos:** §11 (local A) and §17 (practice A) now have no photo: IMG-02, IMG-03, IMG-04, IMG-05 leave Stage 4; the
  page keeps IMG-01 (hero), BG-02 (CTA) and the BG-01 vignette slot.
- **Learned:** this page's look only (DESIGN.md). Unsure, say "rule" to make them defaults: "no olive leaves on this
  family's Greek layer"; "practice cards: icons, not photos".

**Still open** (defaults in use):
1. **Greece map borders**: default as drawn (geoBoundaries outline, 4 pins). → `DOMAIN.md` → *Map borders approved*.
2. **CTA layout:** default copy left with the photo on the right. → this file.
3. **Five option picks** (§2, §5, §6, §7, §12): no default; both options show until the next list says A or B.

## Tweaks 2 · 14 sections redesigned, options A / B (2026-12-14, session *MP Leadership Training · Tweaks 2*)
User: *"Redesign ml-what · ml-featured · ml-catalogue · ml-pathways · ml-popular · ml-journey · ml-skills · ml-applications
· ml-local · ml-delivery · ml-formats · ml-custom · ml-practice to use SVG icons instead of images · ml-related"*. No
replacement named → two labelled options per section on draft 9423 (PIPELINE → a redesign item), section head kept, then
**Option A**, then **Option B**; words, links and the Greek layer unchanged. `ml-popular` read as §7 (H2 "Compare
popular leadership courses", id `ml-compare`). Builder: a `TWEAKS 2` block (`swap()` replaces each section, `opt()`
heads each option) + the `T2` CSS layer + the §5 tab script. Saved 9a2cce806815fce9 → **37e43c108ec7a31f** (fix: §5 B
as columns, §17 A rows lined up at 768). `kti.layoutAt` (preview, signed in) **clean** at 320 / 375 / 768 / 1440 / 1920;
§5 A tabs switch; 44 course links in each catalogue option.

| § | Option A | Option B |
|---|---|---|
| 2 what | Editorial: copy (first line large serif) + navy "At a glance" panel with the 6 facts; the 4 capabilities as a numbered row of cards | Capability ladder: the 4 capabilities as indented steps beside the copy; the 6 facts as tiles with a coloured left edge |
| 4 featured | Numbered index: 2 columns × 3 rows, large numerals, one white panel | Spotlight: Foundations of Leadership as a navy "Start here" card; the other 5 as compact rows |
| 5 catalogue | Area tabs left, the chosen area's courses (name, line, level) right | Directory: all 6 areas open as cards in columns, a level dot per course + key |
| 6 pathways | Rising levels: 3 columns stepping up (Foundation lowest), coloured level heads, the legend line in each | Pathway rows: one row per audience, its 3 courses as arrow (chevron) steps; the legend as a slim key |
| 7 compare | 4 comparison cards, navy heads, rows lined up (subgrid) | Choose by situation: each "when to choose" line → arrow → its course card |
| 8 journey | Timeline across: 5 numbered stops on one line, a card under each; outcomes in a navy panel | Chevron ribbon in the 5 colours; outcomes as ticked chips |
| 9 skills | Numbered list in 2 columns of one panel | Tinted tiles: pale tile per colour, stage tag + large icon on top (the band stays under both) |
| 10 applications | Function matrix: one row per team, 4 ticked uses in a line | Navy-headed cards with ticked uses (the button row stays) |
| 11 local | Map-led: navy panel with a larger map, the 4 cities, 44 / 40; the 4 points as a list; **no photo** | Photo band: wide Athens photo with the 2 figures on it; 4 cards + a map card under it |
| 12 delivery | Vertical timeline + "What you can expect" card | Process bar on a numbered rail; the 8 promises as ticked chips |
| 13 formats | 6 format cards, duration large in the card's colour | Time-block rows: duration in a coloured block left (the band stays) |
| 14 custom | Split card (standard navy · customised white, a coral "+"), the 5 ways as cards + button | Paired rows (each standard point beside its customised one); the 5 ways in a navy strip with the button |
| 17 practice | Icon-headed cards: a large Style D icon on a pale tile (network · summit · cycle), rows lined up | Wide rows: navy side with a white icon + title, the 4 rows 2 × 2 |
| 19 related | Link list: 2 columns in one panel | Icon tiles: 6 in one row |

**Photos:** §17 has no photo slots now (IMG-03, IMG-04, IMG-05 drop out of Stage 4); §11 Option A drops IMG-02 (B keeps it).
**Next round:** the picks stay, the other options and the old section code (`sec(…)` calls above the block) go; DESIGN.md
then records the picked looks. Corporate mother page: none on this domain yet, so nothing inherits this round.
**Learned:** one-off (this page's layout choices); nothing written as a rule. Unsure: "§17 practice cards use SVG icons,
not photos" (say "rule" to make it the product default).

**Still open** (defaults in use):
1. **Greece map borders**: default as drawn (geoBoundaries outline, 4 pins). → `DOMAIN.md` → *Map borders approved*.
2. **CTA layout:** default copy left with the photo on the right. → this file.
3. **The 14 option picks:** no default; the page shows both until the next list says A or B per section.

## Tweaks 1 · layout redesign, undone (2026-12-14, session *MP Leadership Training · Tweaks 1*)
The user asked for a layout-only redesign (every section a different pattern); it was built and saved on the draft
(commit dfe9295, last sha 269d72aca2bc1f81), then the user said *"Undo everything."*: the commit is reverted (builder,
`DESIGN.md`, `section-map.md` as before) and the Stage 2 page re-pasted, sha **22cea00718d1709c**, identical to the build.
Nothing written as a rule. The draft is as the Stage 2 notes below describe.

## Stage 2 · first build (2026-12-14, session *MP Leadership Training · 2 Build*)
Draft **9423** (`leadership-training-courses-in-greece-draft`), sha `22cea00718d1709c`; live 5705 untouched. Elementor:
3 widget parts (HTML · shortcode with Forminator 9422 · HTML), template `elementor_header_footer`, Astra meta from 5705,
flushed. Yoast on the draft: title, description (127), keyphrase, breadcrumb title. `kti.layoutAt` (preview, signed in)
**clean** at 320 / 375 / 768 / 1440 / 1920 (third save; the first two found: the §5 count line and the trust line too wide on
phones, the small map spilling its strip at 320, §11's descriptions starting at different heights, a §7 table head too
narrow for "Communication" at ~770px → the four stacked cards up to 900px). `kti.check`: one H1, 10 FAQs closed, form 9422
with reCAPTCHA, only contact@knowlesti.sg, og image = the hero, 7 stand-ins (expected). The form renders with +30.

Compared with each mock-up slice (`templates/sections/`) at 1440:

| § | Section | Verdict |
|---|---|---|
| 1 | Hero | **matches** (light cream, serif H1 in two lines, bold subtitle, intro, navy solid + navy outline buttons, photo right fading into the cream, 4 tiles in a white strip) · *differs on purpose*: "44 courses" (not "20 Featured Courses"), no arrows in the buttons (U32), "in Greece" in coral |
| 2 | What it builds | **matches** (the trust-line slot between olive sprigs, copy left, 4 capability cards, 6 facts, the course-count link) · *differs on purpose*: the trust line says a real fact ("available both online and face to face, in 40 places across Greece") instead of "Trusted by 500+ organisations" (Q2); duration "Half a day to 5 days" (the real range); the 4 cards are 2 × 2 with a line each (the mock-up: 4 icon tiles in a row) |
| 3 | Problems | **matches** (6 cards, tag, problem, line, link; the navy card band) · *differs*: each link names one real course; the band has no Acropolis photo (DESIGN.md: dropped) |
| 4 | Featured | **matches** (the mock-up's 6, all real; catalogue levels) · *differs*: "Performance Management for Leaders" → Performance Management (the real course) |
| 5 | Catalogue | **matches** the accordion (first area open, one at a time, course cards 4-up, "<n> courses" pills, the count note between olive sprigs) |
| 6 | Who it's for | **matches** (3 tinted columns, level pills, "Your 3-step course pathway", numbered real courses with chips, "View recommended pathway", the legend) · *differs*: real courses replace "Stepping into Leadership", "Leading a Small Team", "Strategic Thinking for Leaders", "Leading Change and Transformation" (course-catalogue.md) |
| 7 | Compare | **matches** (real table, navy head row, level chips from the catalogue: Foundation · Intermediate · Intermediate · Advanced, not "All levels · Early–Mid · Mid–Advanced"); stacked cards up to 900px |
| 8 | Journey | *differs on purpose*: the 5 steps run down a coloured line through numbered circles beside the outcomes card (U26: five cards across beside it would be under 170px); the skyline strip dropped (U24), its place taken by the empty corner slot BG-01 (Stage 4, U22); Organisation has the column (bank) icon |
| 9 | Skills | **matches** (6 cards 3 × 2 with the stage tags; the navy band) · *differs*: cards centred, icon on top (the mock-up: icon left); the band has no photo |
| 10 | Applications | **matches** (6 function cards, 4 bullets each in the accent) · *differs on purpose*: the button sits in a centred row with a lead-in line (U39: no band next to §9's) |
| 11 | Greek workplace | **matches** (Athens photo left, 4 cards 2 × 2 right, the strip with 2 tiles and the small map with 4 cities) · *differs on purpose*: the tiles say **44 leadership courses · 40 places across Greece** (not "500+ organisations · 30+ industries": Q2); the map's own labels hidden (the city list beside it, as drawn) |
| 12 | Delivery | **matches** (5 steps with arrows in the gaps, the navy "What you can expect" block, ticks in 2 columns) · *differs*: 8 promises (the mock-up's 6 + onsite across Greece or live online + every level) |
| 13 | Formats | **matches** (the table, navy head row, delivery chips; the navy band) · *differs*: no prices; "Help me choose a format" (C7: shorter label) |
| 14 | Standard vs customised | **matches** (2 panels with ticks and the sub-lines, the 5 ways, the centred button) · *differs*: 5 + 5 items ("Audience level" folded into "Emphasis"); the 5 ways are a numbered stepper in a card with the button inside; the button is coral (the stepper's own) |
| 15 | Facilitators | **matches** (6 small cards in one row, the italic line between olive sprigs) · *differs*: a line under each title |
| 16 | Testimonials | *differs on purpose* (Q4): the 3 real knowlesti.sg reviews this site quotes (Alexandra Hospital, Singapore Police Force, Gammon Construction), word for word, logo + organisation; no stars, no 500+ / 50,000+ / 98% tiles (Q2); "Read all reviews" → knowlesti.sg between olive sprigs |
| 17 | Practice | **matches** (3 cards with a photo head, pill and title over it, 4 labelled rows) · *differs on purpose* (Q6): pill "Example programme"; no head counts; "Application" says what the programme is designed to do (no "20%", "15%") |
| 18 | Insights | **matches** (5 cards in a row) · *differs*: no links (no real articles) |
| 19 | Related | **matches** (6 cards → the corporate hub's real tabs) · *differs*: the real category names; no brochure band (Q7) |
| 20 | FAQ | *differs on purpose*: the two columns of five (job guide), the mock-up's 4 groups set the order (12 → 10); the centred "Still have a question?" row with olive sprigs |
| 21 | CTA | **matches** (navy band, the 3 points, white solid + white outline buttons, the 4 service points) · *differs on purpose*: copy left with the photo on the right (the report's "no heading over a photo" and U16: no overlay on a photo behind text); a Greek key along the top edge; "44 leadership courses" replaces "500+ organisations" (Q2) |
| — | Enquiry | Add (Q11): navy panel + white form card, Forminator 9422 (+30), reCAPTCHA; email only (no phone line); privacy line without a link (no published privacy page) |
| 22 | Footer | the site's own footer (Q8): it already is the global KTI footer (4 columns, © 2026–2027) |

**Greek layer** (Q1): Greek key (meander) lines along the top of every tinted panel, the foot of the navy card bands and
the top of the CTA; olive sprigs beside the §2 trust line, the §5 count, the §15 line, the §16 link and the §20 row, and
large faint branches at three section corners (§2, §10, §14; shown from a 1500px column); the column (bank) icon for
§8 Organisation; one Acropolis vignette slot (BG-01, §8 corner, empty until Stage 4). Serif headings (Source Serif 4).

**Stand-ins:** IMG-01 7001 · IMG-02 7026 · IMG-03 7005 · IMG-04 7028 · IMG-05 7027 · BG-02 **7039** (the section map's 7030
is a 1024px portrait, too narrow for the CTA band) · BG-01 empty.

**Still open** (defaults in use):
1. **Greece map borders** (`countries/Greece/map/`, first map of the country, the same on every product): default **as
   drawn** (geoBoundaries outline, no internal borders, 4 pins: Athens, Thessaloniki, Patras, Heraklion). → `DOMAIN.md` →
   *Map borders approved*.
2. **CTA layout:** default copy left with the photo on the right (the mock-up centres it over the photo). → this file.
