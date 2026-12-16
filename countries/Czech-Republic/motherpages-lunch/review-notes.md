# Czech Republic · Lunch mother page · review notes

## Tweaks 5 (2026-12-16), live 86: Qatar's topics, Columbia's At a Glance · **8d5c588c → 7887e2a22b1dea82**
User: *"Follow Qatar's implementation of its Lunch Talk Topics. Specifically the Category icons and its library.
Afterwards, follow Columbia's implementation of its At a Glance section. Make sure the Category icons are in its own
section and beautify them. Make sure they are also center aligned. And remove mlt-hmC from the hero since it is not
needed."*

Before the round: page 86 read **8d5c588cc263bcba** (modified 2026-12-15 08:15), not the last logged a9f225d1b3ae9804:
a save outside this page's logs (the 12-15 sessions that used Czech live 86 as their layout A only read it). Worked from
what was saved.

1. **Category icons (Qatar's), a section of their own:** the 8 glass area cards in the hero → `section#mlt-areas` under
   the hero: Qatar's 17 categories, labels and icons, as Columbia's polished tiles (beautified: gradient squircle, ring,
   glow, lift on hover; chosen = solid colour + white icon), **centred** rows of 9 · 6 · 4 · 3, labels centred. A tile
   sets the library's area and scrolls to it (tested: AI & Digital → 6 talks).
2. **Library (Qatar's):** the family catalogue as Qatar draws it (Columbia's code, the same markup and script): search
   field + "Showing n–m of N topics", sideways pill row with arrows, fixed 216px cards (red / navy / gold on pale rose or
   sky), Pager B. The Tweaks 3/4 catalogue, the hidden directory and the promo tile are gone.
   `talk-catalogue.md`: 16 → **17 areas** (AI & Digital = Qatar's 6: 3 from Technology, 3 from Sales).
3. **At a Glance (Columbia's):** H2 "230+ Topics. Countless Learning Possibilities." + "Short sessions. Practical
   ideas. Flexible delivery." (the promo tile's words), the profile grid kept, "How a lunch talk works": 4 numbered glass
   steps (gold discs; the last: "A 30 to 120 minute session, onsite, virtual or blended, anywhere in Czech Republic") in
   place of the 8 area rows.
4. **Hero:** `ul.mlt-hmC` (the meta line) and its rules removed.

How: `qatar-library.py` (saved page + Columbia's builder output → the new page; a record of the round, as Portugal's
`columbia-library.py`): -192 old rules, +99 Columbia rules recoloured (green → red, amber → gold, mint → pale rose
`#FBEDEF`, the band rule czblue + red). DOM trial in the page tab first, then `kti.elPut` (expectSha 8d5c588c, form
9301), flushed. Checks: `check-page.py` OK; `kti.report` signed in: 1 H1, form 9301 + reCAPTCHA, og = hero; `layoutAt`
clean at 320 / 375 / 768 / 1440 / 1920 (filters `.mlt-lvM__chips button` / `.mlt-lvM__grid > li`: one card size and
place); 234 links: 69 timed out (522) under the parallel check, all 69 answer 200 one by one.

Written down: `DESIGN.md` → Areas (17) and *Changed in review* → Tweaks 5; `talk-catalogue.md` (17 areas);
`products/motherpages-lunch/LUNCH-MOTHER-PAGE.md` → 3c (Czech Republic too, the band as its own `<section>`). Say "rule"
to make anything else a rule.

### Still open
- Stage 4 (photos): IMG-01 hero and BG-02 facts backdrop, on your word (skipped 2026-12-14: "No image session").

## Tweaks 4 (2026-12-14), live 86 at **b9fb3f3140bb2f77**: library search bar options (nothing saved yet)
User: *"Can you redesign the search bar in mlt-topics?"* A redesign item with no replacement named, so three options.
Page 86 is live and the draft is trashed, so the options are **in the browser pane's page tab only** (DOM, not saved;
a reload removes them), above the saved bar, each working (it drives the saved search; ✕ clears, the count follows):
- **A · Spotlight:** a navy band with a soft glow; one centred pill field (720px, 60px tall) with a magnifier, a `/`
  key hint (pressing `/` jumps to it), a ✕ and a round gold search button; "Showing 1–12 of 232 talks" centred under it.
- **B · Light card:** no navy band: a white card with a red left edge; a pale grey field that turns white with a navy
  border on focus; on the right, behind a divider, the match count in Merriweather ("232 talks · showing 1–12").
- **C · Editorial:** the navy band; a gold "Find a talk" eyebrow, a serif italic prompt "What should your team learn
  next?" on a thin white line that fills gold on focus; the count as a large gold Merriweather figure on the right.
Phones: A and C stack; B puts the count under the field. Checked: "negotiat" in C → 2 talks in every option, ✕ → 232.

### Tweaks 4 pick + enquiry form (2026-12-14): live 86 b9fb3f31 → **0e9cb3dc6c0366f4**
User: *"Option B. Also, in the enquiry section, the Name and Email fields should be in one row, in two columns."*
One `kti.edit` (7 pairs, flushed):
- **Library search = B:** the bar is a white card (1px line border, 16px corners, soft shadow) with a 4px red left
  edge; the field pale grey `#f3f6fa`, 58px, 10px corners, navy magnifier, placeholder "Search talks, e.g.
  resilience…"; on focus white with a navy border and a faint red ring; a round ✕ (shown while there is text, the
  script keeps it in step when an area chip or the hero clears or sets the search). The count, behind a divider in the
  fixed 230px slot: the number of matches in Merriweather 900 30px navy + "talks / showing **1–12**" (red figures);
  "1 talk", "0 talks / no match". Phones (≤767px container): the count under the field, divided by a line.
- **Enquiry form:** Forminator stacks Name and Email when the form is narrow when it loads (`forminator-size--small`,
  574px card at 1440). The page now puts them side by side when the form container is ≥420px wide
  (`@container mltf (min-width:420px)`, the row that holds `.forminator-field-name`: flex, 16px gap); narrower
  (phones) they stack. The form card stays level with the side card (its foot panel grows).
Checks: search "negotiat" → 2 · no match → "0 talks / no match" · ✕ → 232 and hides · an area chip → 46 ·
`layoutAt` logged out clean at 320 / 375 / 768 / 1440 / 1905 (no spill, outOfBox, deadSpace or formSide findings).

### Tweaks 4 follow-up (2026-12-14): live 86 0e9cb3dc → **a9f225d1b3ae9804**
User: *"Just remove the "N talks showing 1-N" on the search bar and resize the search bar to span the width of its card"*.
The count is visually hidden (`.mlt-lvM__show` as a screen-reader-only live region: still announced, the script
unchanged); the field fills the card (1148px of the 1176px card at 1440); the phone rule for the count is gone.
`kti.edit` (2 pairs), flushed; `layoutAt` logged out clean at 320 / 375 / 768 / 1425 (the pane capped the wide frames).

## Push 1 (2026-12-14): draft 9302 → live 86, sha **b9fb3f3140bb2f77**
User: *"push — push the draft to the live page"* (no sign-off given, so none is recorded; Stage 4 still open).
`kti.page`: draft 9302 = b9fb3f31 (the last audit row), live 86 rawSha 96f15614 = the backup's. `kti.push(9302, 86)`:
widgets, content, template `elementor_header_footer` and Astra meta on 86, flushed, read back b9fb3f31; title "Lunch
Talks in Czech Republic", slug, status and parent kept; no featured image (the draft has none). The old WPForms content
of 86 is in its revisions and `live-page.json`. Yoast on 86 by `kti.seoMeta`: the section map's description and
keyphrase; the live page keeps its own Yoast title (prints "Lunch Talks in Czech Republic - Knowles Training Institute
Czech Republic"). `kti.report` logged out: 1 H1, form 9301 with reCAPTCHA, no WPForms, meta description 138, og image =
the hero, layout clean at 320 / 375 / 768 / 1440 / 1920; 112 of 234 talk links answered 520/522 under the parallel
burst (the host's rate limit, as at the build), rechecked 3 at a time: all 112 answer 200.

Stage 4 skipped: 2026-12-14 (user: *"No image session"*): the stand-ins stay on live 86, hero **6640**
(`cz-cct-fit-to-team.webp`) and facts backdrop **6639** (`castle-and-bridge-reference.jpg`, 1600px wide: under the 1920px
a full-bleed band wants, known since Stage 2). No `image-prompts.md`. The job is done; reopened only on the user's word
("start photo session").

### Still open
- None. Draft 9302 moved to the trash 2026-12-14 (user: "Remove the draft"; restorable, not deleted permanently); later tweaks go on live 86.

## Tweaks 3 (2026-12-14), draft 9302: 2705a793 → d7db35e4 → 4f9a11d2 → **7d2bf0c8004871e7**
The user's list (six items) and what changed:
1. *"The two hero buttons' combined width should span the width of the search bar."* Two equal columns in a 540px grid:
   264 + 12 + 264 = 540px, the search bar's width (stacked full width ≤1100px, as before).
2. *"Remove the horizontal line divider and 'Browse By Area' label … move the area cards closer to the hero."* The H2
   label and the white-12% rule are gone (the list keeps `aria-label="Browse by area"`); the copy's foot padding 56 → 32px:
   the cards start 32px under the meta line (about 80px closer).
3. *"Find me other SVG icons for the area cards. Something nicer."* New 24-grid line glyphs drawn for this page (flag on a
   summit, two speech bubbles, stopwatch, rising chart, light bulb with a spark, sprout, shield with a tick, headset), one
   shape per icon softly filled. Three options: **A** (in the hero) the glyph in the area colour on the white tile ·
   **B** (options block under the hero) a solid area-colour tile with a soft gradient and a white glyph · **C** a gold
   glyph in a thin gold ring, no tile. The library's area list keeps the old icons until the pick.
4. *"Find a different hero image … make sure that the image can fit the height of the hero section."* Stand-in 59 (3:2,
   a lunch table) → **6640** `cz-cct-fit-to-team.webp` (1200 × 1080, near square: a speaker at a flip chart, Prague in the
   window), and the photo now runs the **full height of the hero** (copy and area cards, 843px at 1440) instead of
   stopping above the cards; it dims towards the foot (to 38%) and the cards sit on it as darker glass. Its width is rounded
   down to a whole pixel: at 712.5px the faded left edge showed a 1px seam. The final IMG-01 (Stage 4) wants about 4:5–1:1.
5. *"Give me different options of displaying the lunch & learn topics in the library."* Three working libraries, one under
   the other (each with its own search, areas and pager; B and C are copies the script fills from the main list):
   **A** (the main library) an index in one white panel: two columns of rows divided by lines, an area-colour bar, the name
   and the area under it, 20 a page · **B** topic cards 3 × 3: a colour edge on top, the area in small capitals, the name
   in the serif, "View talk →" · **C** a catalogue table: No. · Topic · Area (colour dot) · arrow, 10 a page.
6. *"I don't like having pills in the 'Or start with a topic' section … replace it with something else."* The block is
   gone. Options: **A** (in the card) "Good to know": three cream tiles (30–120 min per talk · onsite or virtual, or
   blended · 232 topics in 8 areas) · **B** "Browse by area": the 8 areas as two columns of rows (icon, name, count) that
   filter the library and scroll to it · **C** a navy panel: "232" in gold, "lunch & learn topics in 8 areas, 30 to 120
   minutes each", a "Browse all topics →" link, the tricolour foot. B and C are shown below the enquiry section in copies
   of the card.

Checks: lint OK · `layoutAt` (signed in) at 320 / 375 / 768 / 1100 / 1440 / 1920: no sideways scroll, spill, outOfBox,
deadSpace, headingOverPhoto or textStarts findings. Two known: *brokenImages castle-and-bridge-reference.jpg* (BG-02's
lazy image is not reached in the checker's frames now that the option copies make the page longer; it loads in the
page) and *formSide ".mlt-hp ends 46px above its foot"* at ≥1100 (the card's 32px padding plus option A's tile padding,
no empty space; settled with the pick). By hand: the three libraries filter, search and page on their own; the hero
buttons 264px each.

### Tweaks 3 picks + banner library (2026-12-14): 7d2bf0c8 → e7bed6bf → 066850f0 → 1a9b78d4 → **fd1fcb3fc216b3f3**
User: *"Icons B, Library Not Sure, Side Card C (Make sure the height spans the form height). As for Library, can you make me
a design that incorporates SVG banners on the list items?"*
- **Icons B kept** (solid area-colour tile, white glyph) in the hero; A, C and the options block removed. The library's area
  list now uses the same glyphs (line, in the area colour; white on the active row).
- **Side card C kept**, as the card's foot: the navy panel runs edge to edge at the bottom of the card and grows to the
  form card's foot (232 in gold and the line on top, "Browse all topics →" on a divider at the bottom, the tricolour edge).
  A, B and their copies removed.
- **Library: A, B, C removed** (in the revisions if wanted back); two new designs with **Style D banners** on every talk:
  a navy hills scene with the area's colour in the front hill and a white-and-gold icon for the talk (73 library icons:
  `kti_cardart.pick_icon` on the name; a generic or no match takes the area's own set in turn). The art is one sprite of
  symbols (8 scenes + 73 icons) and the script puts `<use>` banners on the talks (`data-ic` on each).
  **D** (the main library): cards 4 × 2, banner 2:1 with the short area name as a glass pill, the name in the serif,
  "View talk →", an area-colour foot line (3 × 2 ≤1100px, 2 × 2 ≤900px, 1 × 4 on phones) · **E** (a copy under it): rows
  2 × 5, a 120px banner on the left, the area in small capitals, the name, an arrow (1 × 8 ≤900px, 1 × 6 on phones).
- Fixes along the way: the old `.mlt-dir__list a svg{opacity:.4}` dimmed the banners (now opacity 1 inside `.mlt-bn`);
  the narrower area list at ≤1100px set to 14px labels so no name takes three lines; D's short names left-aligned.

Checks: lint OK · `layoutAt` (signed in) clean at 320 / 375 / 768 / 1100 / 1440 / 1920 · by hand: an area filters E
(Mindset & Well-being: 38, 4 pages), banners on every visible talk (464 incl. the copy), side card level with the form.

### Tweaks 3, library again (2026-12-14): fd1fcb3f → eba85221 → **6c93917344a192b9**
User: *"I still don't like the look. Can you suggest a different design altogether?"* The banner designs D and E, their
sprite, `data-ic` and CSS are out (third library try: so another way to browse, not another card style). The old list
stays as the **engine** (`.mlt-dir--eng`: the hero search, its suggestions and the area cards still drive it), hidden once
the script runs (`.mlt-page.mlt-js`); without the script it shows as before. The views are drawn by the script from it:
- **F · area tabs** (the main library, wired to the engine): nine tabs in one row (glyph, short name, count; scrolling
  sideways ≤1100px), a white panel with an **intro column in the area's colour** (icon tile, area name, one line on the
  area, the count, "Not sure which talk? Ask us →", the tricolour foot) and the talks in three columns of eight with
  numbers and dividers, numbered pages (‹ 1 2 … 10 ›); a search turns the intro into "Search results". The one-line area
  descriptions are new copy (a gap: no source has them).
- **G · shelves** (a copy): one row per area (icon tile, name, count, "See all", ‹ ›) that scrolls sideways with snap;
  "See all" opens the row into a grid; one search filters every shelf and hides empty ones.
- **H · A–Z index** (a copy): a letter bar (#, A–Z; letters without talks greyed), an area menu, a search; the talks under a
  large red letter in three columns, each with an area dot and the short area name.
Fix: the nine tabs needed 1,732px in a 1,166px row → stacked (glyph over name) in nine equal columns.
Checks: lint OK · JS `node --check` · `layoutAt` (signed in) clean at 320 / 375 / 768 / 1100 / 1440 / 1920 · by hand: a
hero area card opens F on that area (Mindset & Well-being, 38), F tabs and pages, G's shelves, H's letters.

### Tweaks 3, library round 3 (2026-12-14): 6c939173 → **d49871e54a122a9a**
User: *"I still don't like the options. Make more. Please be more creative."* F, G, H and their CSS out; four concepts
that each change the idea, drawn by the script from the engine list as before:
- **I · a lunch menu** (the main library, wired to the engine: hero search, suggestions and area cards open it on the
  area): a cream menu card with a double rule, "The Lunch & Learn Menu" in serif italic, the eight areas as courses in small
  capitals; the whole menu shows each course's first five talks as dishes (serif name, dotted leader, "View →") and
  "All n … talks"; a course shows all its talks in two columns; a search lists the matches by course.
- **J · an area mosaic**: eight tiles in the area colours sized by talk count (Communication and Mindset large), with the
  count in large serif, the name, three talk names and the area glyph as a watermark; a tile (or the search) zooms into a
  colour band over its list in three columns, "← All areas" back.
- **K · a bookshelf**: brass plaques choose the shelf (Leadership first); every talk a book spine in its area colour
  (heights, widths and shades varied by name, gold bands), on walnut shelves in a navy case; a book lifts on hover; the
  search fills the case with the matches.
- **L · a talk finder**: a navy card "I want my team to…" with eight answers (…lead with confidence, …communicate and
  connect, …get more done, …run the business better, …think and learn sharper, …stay well and resilient, …work safely
  and fairly, …win and serve customers); an answer shows its talks numbered in two columns and "Ask us which of these
  fits your team →". The answer wording and the menu's lines are new copy (a gap).
Checks: lint OK · `node --check` · `layoutAt` (signed in) clean at 320 / 375 / 768 / 1100 / 1440 / 1920 · by hand: I's
courses, J zoom (Business, Projects & Technology: 28), K shelf (Communication: 46 books, 3 shelves), L (…get more done: 18).

### Tweaks 3, library round 4 (2026-12-14): d49871e5 → 666869af → f3f96aa0 → **ca1bf18c207acd12**
User: *"I still don't like all the options. Generate more."* I, J, K, L and their CSS out. This round starts from the
family: the leadership page 5823 and the corporate hub 41 both browse their courses the same way (navy search band with
"Showing 1–12 of N", filter chips with colour dots, four-column cards with a tinted head, the brand line, a geometric mark
and "View Course", numbered pages with "Page 1 of N"), which the lunch page had not used yet.
- **M · the family catalogue** (the main library, wired to the engine; the engine's search moved into M's navy band): that
  pattern for the talks, 12 a page (6 on phones), the area colour tinting each card's head, one of six marks per talk,
  the area name, "View Talk →". No description line: the talks have none of their own (the area line repeated on every
  card was taken out).
- **N · browse and preview**: a scrolling list of every talk (search, area menu, count) beside a large panel in the
  talk's area colour that shows the talk pointed at or focused: "Talk n of 232 · area", the name in large serif, a line on
  the area, three facts (30–120 minutes · onsite, virtual or blended · tailored to your team), "View this talk" / "Ask
  about it".
- **O · an editorial index**: each area a large outlined number (01–08), its name and line in a sticky column, its talks
  flowing as serif text separated by slashes; the search dims the rest and highlights the matches in place.
Checks: lint OK · `node --check` · `layoutAt` (signed in) at 320 / 375 / 768 / 1100 / 1440 / 1920: one finding at every
width, *outOfBox .mlt-lvN__list ← span (cut off)*: N's list scrolls inside its panel (475px of 9,374px shown), so the
checker counts the rows scrolled out of view; not a fault, goes away if N is not picked. By hand: M filters, pages and
takes the hero search; N previews (talk 41, Developing Charisma); O lights up "time" (18).

### Tweaks 3, library pick (2026-12-14): ca1bf18c → **ff41570682f37bde**
User: *"Option M, but remove the 'Knowles Training Institute Czech Republic' eyebrow in each card item. Also, make them as a
fixed size making sure that no long title would change a card's size."* M kept (the family catalogue); N, O, every option
label and the leftovers of the earlier rounds removed (option CSS, the copies' classes, the area-name tags on the engine
list, two unused script strings). Cards: no brand line; one size, 216px (grid rows fixed), head 116px with the name in at
most three lines, the area name on one line (ellipsis), "View Talk" at the foot. Checks: lint OK · `node --check` ·
`layoutAt` (signed in) clean at 320 / 375 / 768 / 1100 / 1440 / 1920 · every card 216px on All and on Communication; the
longest name ("10 Ways the Busiest People Ever Avoid Burnouts at Work") fits three lines unclipped at 1920.

### Tweaks 3, follow-ups (2026-12-14): ff415706 → e4daf6b2 → 7f6b55aa → **b9fb3f3140bb2f77**
- *"The search bar width must be fixed in mlt-topics. Also remove the colored accent at the top."* The library's search
  field grew and shrank with the "Showing …" text beside it (921–990px at 1440); that text now has a fixed 230px slot (right
  aligned, one line), so the field keeps one width (874px at 1440) for every result. The navy band's tricolour top edge is
  gone. On phones the band stacks as before.
- *"Can you match the hero buttons' bottom padding with the top padding"*: the button text was already centred (16px above
  and below); the space around the button row was 12px above (search) and 20px below (the meta line): now 12px both.
Checks: lint OK · `layoutAt` clean at 320 / 375 / 768 / 1100 / 1440 / 1920 · field 874px for "", "zzz", "time", "a" ·
hero gaps 12 / 12.

### Still open
- Stage 4 (photos): IMG-01 hero (a full-height slot, about 4:5–1:1) and BG-02 facts backdrop, on your word.

## Tweaks 2 (2026-12-14), draft 9302: 6cd4494d → **ca103e48820eaef7**: area card options
User: *"The areas card look so out of place since they look sandwiched between the hero and the topics section. Can you
suggest options how to display them differently?"* A redesign item: three options on the draft, one under the other,
each with a dashed "Option" tag. The cards no longer overlap the hero's foot (the 84px pull-up and the hero's 132px foot
padding are gone; the hero's navy gradient now sits on the whole hero section, so Option A's band continues it).
- **A · inside the hero** (`#mlt-areas.mlt-aoA`, the original markup): under the copy and photo, after a thin divider, a
  gold "Browse by area" label and the 8 cards as dark glass tiles (white icon squares, white names, coloured foot bars).
  The hero and the areas are one navy block; the library follows directly.
- **B · their own section** (`.mlt-aoB`): a white section with red eyebrow "Browse by area", navy H2 "Find a talk by area"
  and a line ("Eight areas, 232 talks. Pick an area to see its talks in the library below."), the cards as now (white,
  coloured foot bars), 4 × 2.
- **C · a slim strip** (`.mlt-aoC`): one row of 8 compact tiles (round icon, name, count; a coloured underline on hover)
  on white with a hairline under it, leading straight into the library; 4 × 2 on tablets, 2 columns on phones.
Every copy filters the library on click (tested on C: Productivity & Time). Checks: lint OK · `layoutAt` clean at 320 /
375 / 768 / 1024 / 1440 / 1920 · looked at 1440.

### Tweaks 2 pick (2026-12-14): ca103e48 → **2705a793bd992845**
User: *"Keep option A"*. The area cards stay inside the navy hero (`#mlt-areas.mlt-aoA`); Options B and C, the option tag
and their 21 CSS rules removed, plus what Tweaks 1's side-card pick left (the phone rule naming cards B/C, two comment
lines). Checks: lint OK · `layoutAt` clean at 320 / 375 / 768 / 1024 / 1440 / 1920 · looked at 1440 (navy hero with the
cards → cream library, no white between).

### Still open
- Stage 4 (photos): IMG-01 hero and BG-02 facts backdrop, on your word.

## Tweaks 1 (2026-12-14), draft 9302: 6955a7fbc553f6c0 → 7ca5198439f5489c → **c406aa1b93cbbfd6**
The user's list (four areas + responsive + do-not-touch), applied by two `kti.edit` saves, flushed. Nothing on the page is
a global or reusable Elementor widget: the draft is three widgets of its own (HTML · shortcode · HTML) holding our page
markup; the form (9301) is this page's own, and every form change is page CSS under `.mlt-page .mlt-ecard`, so Forminator's
own settings are unchanged. The site header and footer (Astra) were not touched.
1. **Hero:** the "Try:" row and its four chips removed (its click script left in, harmless with no buttons). Both buttons
   kept as they were (label, order, style) and made one size: 212 × 52px, padding 0 24px, in a two-column grid; on
   `@container ≤1100px` (tablet, phone) they stack full width. Search submit button red → **navy** `var(--navy)` (hover
   deep). The three stat chips → one gold small-caps line `232 topics · 30–120 minutes · onsite, virtual or blended`
   (`.mlt-hmeta`, 15px 600, `all-small-caps`, .06em); on ≤1100px it breaks into two lines after "minutes" (the second
   dot hidden). Left in the hero: three rows of controls and one pill (the badge).
2. **Get in Touch:** the H2 set to the navy card's H3 values (Merriweather 800, `clamp(28px,2.6cqi,36px)`: 36px at
   1440, line height 1.1, 12px below). New lead line under it (16px / 1.55, `var(--muted)`; the navy card's intro is
   16px, not 15). Heights: on a fresh load at 1440/1920 Forminator puts Name and Email **side by side**, and the form card
   came out ~70px shorter than the navy card, not taller (the first save's tighter spacing was undone in the second save). As saved: Forminator's own
   spacing at desktop (white 820 vs navy 819px at 1920); where the fields stack beside the navy card (961–1100px, the enquiry
   columns 1:1 there instead of 1.25:1) the inputs are 46px and Name→Email 8px apart (933 vs 937px at 1024). Fields,
   required marks, reCAPTCHA and the submit button unchanged.
3. **Steps:** a 2px gold line through the circle centres, fading out below step 3 (`.mlt-steps::before`); each circle
   has a navy gap ring, a gold ring at 35% and a soft gold glow; the bold lead-ins on their own line; gap 12px. All
   vertical. "Or start with a topic" unchanged.
4. **"Tailored to your team" pill** (a `<span class="mlt-hx__tag">` in the middle card, not a heading) removed. Measured:
   with the pill gone, "Need a customised topic?" sits **level** with the other two headings (2277px at 1440, 2345px at 1024),
   so **no top padding was added** (it would have pushed it out of line). The cards stay one height at 1024 (417px each,
   three columns) and stack into one column at 767px and below.

Checks: `kti.edit` lint OK (form 9301) both saves · `layoutAt` (signed in, fresh frames) clean at 320 / 375 / 768 / 1024 /
1440 / 1920: no sideways scroll, spill, outOfBox, deadSpace, formSide, textStarts · look checked at 1440 (hero, steps).

Sorted: one-off for this page (review notes, `DESIGN.md`). The hero buttons stacking on tablets is this page's
choice (the user's list) against `design-rules.md` U10 (pairs stay side by side until phones): say "rule" to make it one. Written
for every product: `shared/rules/forms.md` → Around the form (Forminator's column layout depends on its width when it loads: measure on a fresh load).

### Tweaks 1 follow-up (2026-12-14): c406aa1b → 2a7b9e5e → **ae90f8fe7c6ad43e**
User: *"I don't like the yellow plain text look for "232 topics·30–120 minutes·onsite, virtual or blended""* · *"Do
something about the whitespace behind the areas card. I don't want to see it."* · *"Can you suggest a different design to
the side card in the enquiry section?"*
1. **White behind the area cards:** it was the hero section's own white showing below the navy (the cards overlap the
   navy by 84px; the rest of them, about 170px at 1440, sat on white). The hero section now takes the library's top cream
   `#F8F0E3` and the library's top border is dropped, so the cards run straight into the cream library band. Done, no options.
2. **Hero meta line, 3 options** in the hero, one under the other (dashed "Option" tags): **A** stat row (white serif
   figures, grey labels, thin dividers) · **B** one frosted box with three columns (big white figure + small uppercase
   label: 232 topics · 30–120 minutes · 3 formats, onsite · virtual · blended; stacked rows ≤520px) · **C** three items
   with gold line icons (book, clock, screen) and white text. No gold text in any.
3. **Enquiry side card, 3 options:** **A** beside the form: a light white card with the tricolour top edge, red
   eyebrow, contact rows divided by lines with red icons, red step circles on a fading red line, outlined topic chips
   (the same height as the form, 820px at 1440) · **B** and **C** in a row under the form, each at the side column's width:
   **B** two cards, navy contact card on top + white card with a gold top edge for the steps (navy circles) and light-blue chips ·
   **C** navy card that opens with the reply promise (a big gold "1" + "working day is how soon we reply to every
   enquiry", the page's own claim), the contacts as white action rows, outlined gold steps on a dashed line, gold-outlined chips.
   B and C are 911px tall as shown: whichever is picked gets fitted to the form's height (U28) in the next round.
   The old navy card markup is gone; its CSS (`.mlt-hpA`, `.mlt-steps`) stays until the pick.
Fixed in the same round: `--sky` on this page is the gold (`DESIGN.md` → As built), so B's chips and C's icon squares first
came out gold; set to `#EAF4FB`. Checks: lint OK · `layoutAt` clean at 6 widths (the only flag was the 11px option tags as
small text, now 12px) · looked at 1440.

### Tweaks 1 picks (2026-12-14): ae90f8fe → **6cd4494df29195cc**
User: *"Option C in hero · Option A in enquiry section"*. Kept: the hero meta line **C** (`.mlt-hmC`: gold line icons,
white text, 20px under the buttons; wraps on narrow columns) and the side card **A** (`.mlt-hpX--a`: light card,
tricolour edge, red accents; level with the form). Removed: the other options, the option tags, and 94 CSS rules nothing
uses any more (old navy card `.mlt-hpA`, `.mlt-steps`, `.mlt-hmeta`, `.mlt-hchips`, "Try:" row, `.mlt-hx__tag`, options
A/B of the meta line, B/C of the card). Rules that share a line with live ones stay (harmless). 252.8 → 233.3 KB. Checks:
lint OK · `layoutAt` clean at 320 / 375 / 768 / 1024 / 1440 / 1920 (formSide included) · looked at 1440.

### Still open
- Stage 4 (photos): IMG-01 hero and BG-02 facts backdrop, on your word.

## Stage 2 · build (2026-12-14), draft 9302, sha 6955a7fbc553f6c0
How it was made: the section map's layout A (approved 2026-12-14) is the signed-off Mauritius / Portugal lunch layout,
so the first paste is **Mauritius live 49 as saved** (sha 731fe20b7fd8877a, every review tweak in it) put into the Czech
family look by `from-mauritius.py` (a record of the first paste, not a builder to re-run): Merriweather headings, navy
hero, red primary buttons, gold highlight, cream library band, sky Get in Touch band, the 8 areas in `DESIGN.md` →
`AREA`, Czech links (232 talks matched by name), form 9301, stand-ins 59 / 6639, the site's own footer.

Checks: `check-page.py` OK · `kti.report` signed in: 1 H1, form 9301 with reCAPTCHA, no FAQ (none on purpose), 235
links all 200 (24 timed out with 522 under the parallel check, all 200 one by one), og image = the hero · `layoutAt`
clean at 320 / 375 / 768 / 1440 / 1920 (no sideways scroll, spill, outOfBox, deadSpace, formSide, textStarts or
filterSizes findings) · by hand: an area filters the list (Business, Projects & Technology: 28), "negotiat" finds 2
talks across areas and resets the area to All, the pager reaches 217–232 of 232 with 9 dots, talk links open in a new
tab.

| Section · mock-up slice | Verdict | Note |
|---|---|---|
| Hero · T1 s01 | matches | pill, 2-line H1 with "in Czech Republic" in gold, tagline, intro, search with suggestions and a "Try:" row, two buttons, photo to the right edge |
| Hero · T1 s01 | differs on purpose | navy band (question 4, the family look) instead of the mock-up's light hero; "Request a Proposal" for "Download Topic List" (question 5); the photo fades long into the navy (U27) instead of a hard edge |
| Hero chips | differs on purpose | 3 chips (232 topics · 30–120 minutes · onsite, virtual or blended); "Tailored to your team" left out: four chips took two lines at 1440 (676px in a 556px column); the help cards say it |
| Motifs | differs on purpose | no Prague skyline line art (`DESIGN.md` → Motifs): U22 bans drawn skylines and landmarks; the tricolour rule under the library H2 is drawn |
| Area cards · T1 s02 | differs on purpose | 8 areas, not the mock-up's 17 (layout A); "Business, Projects & Technology" and "Learning, Thinking & Creativity" take 3 lines at 1440, as on Mauritius |
| Library · T1 s03–s04 | matches | every talk, A–Z, numbered, linked; areas left with counts; search; pager; the "230+ Topics" promo band |
| Help cards · T2 s01 | matches | the mock-up's three lines; middle card wider (B2) |
| Help button | differs on purpose | "Explore Customised Training" (the signed-off label), not the section map's "Explore Customised Corporate Training": the longer label would wrap in the middle card at 320 (C7) |
| Facts · T2 s02 | differs on purpose | band E (layout A): 6 profile rows (topics, session length, delivery, locations, presented by, organisations trained) + the 8 areas; the mock-up's "Practical & Relevant" is not a row of the signed-off grid |
| Facts photo | needs fix at Stage 4 | stand-in 6639 is 1600px wide, under the 1920px a full-bleed band wants (`layout-rules.md`); the final BG-02 replaces it |
| Get in Touch · T2 s03 | matches | form 9301 left, navy card right (phone, email, website, next steps, four real talks), level with the form |
| Footer | matches | the site's own global KTI footer (`.kcz-foot`), as 5823 and 41 |

### Still open
- None from the section map (all 11 settled by "Approve the defaults", 2026-12-14).
- Stage 4 (photos): IMG-01 hero and BG-02 facts backdrop, on your word.
