# Greece · Lunch mother page · review notes

## Push 1, Push 2 and the draft removed (2026-12-14, session *MP Lunch Talks · Push*)
User: *"push the draft to the live page and then remove the draft page"*. Push 1: draft 9436 (ee587e7f8219569b) → live
**36** by `kti.push` (the live page was still the backup, a2dc3cd0128b05ce), flushed; the live page kept its title
("Lunch Talks in Greece"), slug and (empty) Yoast title, and took the Yoast description and keyphrase (section map SEO).
`kti.report` logged out: one H1, no FAQ, form 9435, only our email, og image = the hero, layout clean at 320 / 375 / 768 /
1440 / 1920; the 116 links that answered 520/522 in the check's burst all answered 200 rechecked 4 at a time. Before the
trash, the draft's sha no longer matched: *MP Lunch Talks · Tweaks 1* had saved its last follow-up (light full-width
library search, no count; audit row 10) 90 s after Push 1. That session was idle and committed, so **Push 2** carried it:
draft 2032cd8574e4843f → live 36, flushed, re-checked logged out (Yoast description still printed, layout clean at 5
widths). Then draft 9436 → **trash** (restorable; slug now `lunch-talks-in-greece-draft__trashed`). Later tweaks go on
live 36. Still open below: unchanged (stand-ins until Stage 4).

## Stage 2 · Build (2026-12-14) · draft 9436, sha 2c732fa8928df35d

Layout A (section map question 1): the signed-off Mauritius lunch page (live 49) in the Greek mock-ups' colours, with a
light Greek layer (question 2). `kti.report` signed in: clean at 320 / 375 / 768 / 1440 / 1920 (no sideways scroll,
spill, out-of-box, dead space, uneven rows, uneven description starts; the form and its side card level; the directory's
items keep one size and place across the area filters). Hand checks: an area chip (Productivity & Time → 18), a search
that finds a talk in another area ("stress" → Stress Management, back to All), the pager's last page (217–232), talk
links open in a new tab.

| Section | Mock-up slice | Verdict | Note |
|---|---|---|---|
| Hero + area cards | T1 s01, s02 | matches | pill, H1 with "in Greece" orange on its own line, orange tagline, intro with the real count and minutes, search with suggestions, two buttons; photo to the right edge fading into the page on its left (the mock-up's soft edge) and at its foot under the 8 area cards (4 × 2) |
| Library | T1 s03 | differs on purpose | the signed-off directory list (areas left, 8 rows a page, pager) instead of the mock-up's 17 area cards with 5 talks (layout A); a meander rule under the H2; the promo tile's line went to the facts head (section map row 3); search placeholder shortened to "Search within topics (e.g. leadership)…" so it is not cut on phones |
| Help cards | T2 s01 | matches | the mock-up's three questions and icons (teal magnifier, orange gears for its sliders: the icon library has no sliders, olive people); the middle card wider (B2) with olive sprigs either side of its icon; "Explore Customised Corporate Training" ("Corporate" hidden ≤480px so the label never wraps, C7) |
| Facts | T2 s02 | differs on purpose | the signed-off navy band "E" with the Acropolis stand-in fading in from the right, a meander along its top edge; head "230+ Topics. Countless Learning Possibilities." + "Short sessions. Practical ideas. Flexible delivery."; six profile cells (the grid stays even): "Practical & relevant" joins the topics cell ("232 practical, relevant talks"); "20+ across Greece" for the unpublished 50,000 figure; the 8 areas as glass rows |
| Get in Touch | T2 s03 | differs on purpose | form 9435 (our fields) in the white card with the mock-up's heading and intro; the signed-off navy card (contact tiles, next steps, four real talks as chips, a meander along its top edge) instead of the mock-up's badges, bar chart and KTI mark |
| Footer | T2 s04 | matches | the site's own footer (`#colophon`, the global KTI footer) |

Area card titles: "Business, Projects & Technology" takes three lines at 1440 in the 4 × 2 cards, as on the signed-off
Mauritius page (same names); shorten it at a tweak if it looks heavy.

## Still open (each with its default; settled by the sign-off unless the user says otherwise)
- Map borders for Greece (country part of `DOMAIN.md`; not shown on this page) → as drawn.
- Stand-ins: hero 62 (the hub's lunch café photo, 2560 px), facts backdrop 7006 (Acropolis, 1915 px) → kept until Stage 4.
- The "Practical & relevant" fact folded into the topics cell, and the shortened search placeholder → as built.

## Tweaks 1 (2026-12-14) · draft 9436, 2c732fa8 → 74b0f9a1 → **41fb6d3388c59e5c**

User: *"Follow the layout and design of Czech Republic's Lunch Talks Mother Pages but keep the design language uniquely
Greek."*

What changed: the page is now Czech Republic's live hub 86 (sha b9fb3f3140bb2f77, after its Tweaks 1–3) ported by
`from-czech.py` (`kti.elPut`, flushed): the navy hero with the full-height photo, the three-item meta line and the 8 area
cards inside it as glass tiles; the family catalogue library (search band, area chips, 4 columns of fixed 216px cards,
numbered pages); the help cards (no "Tailored" tag); the navy facts band; the light enquiry side card with its navy foot.
In the Greek look: Aegean navy (`#002040` → `#00305A`), a terracotta primary `#A84400` (the mock-ups' orange made 6:1 for
white text), "in Greece" and the tagline in a light orange `#FF9A4D` on the navy, the mock-ups' gold on navy, Plus
Jakarta Sans 800 heads (no Merriweather), the library on Aegean sky, Get in Touch on marble `#F8F4EC`; areas: leadership
flag blue `#0D5EAF`, communication terracotta, productivity gold `#8F6400`, business coral, learning teal, well-being
olive, HR navy, sales bougainvillea `#A3246A`. The Czech tricolour became the Greek key: a meander line under the library
H2, a blue edge + faint meander on the side card, a white meander along its navy foot; olive sprigs on the middle help
card; the facts rule light orange (follow-up: the terracotta one hardly showed on navy, 41fb6d33). Greece's approved
words kept where the sections match (hero intro, library lead, help card lines, "232 practical, relevant talks", "20+
across Greece", the Get in Touch lead); the rest is Czech Republic's wording (side card, "Explore Customised Training").
Stand-ins 62 (hero, `object-position:58% 42%`) and 7006 (facts).

Checks: `check-page.py` OK (form 9435, site footer, 2 stand-ins) · lint OK both saves · `layoutAt` signed in clean at
320 / 375 / 768 / 1024 / 1440 / 1920 · looked at 1440 (every section) and 375 (hero, library) · hand checks: Productivity
& Time chip → 18, "stress" → Stress Management, one card size 281 × 216, talk links on greece.knowlesti.com · the saved
sha equals `from-czech.py`'s output.

Written down: `DESIGN.md` → Changed in review (this page's look). One-off (say "rule" to make it one): *a new domain's
lunch mother page may start from the latest finished sibling (here Czech Republic 86) instead of Mauritius 49.*

### Tweaks 1 follow-ups (2026-12-14) · 41fb6d33 → 7c7685e2 → f28e57cf → **9c08be87722af0ff**
User: *"Can you incorporate Greek SVG icons to the cards in mlt-topics? Same goes for the area cards."* and *"Remove the
decoration at the top of the side card in the enquiry section."*
- **Greek area icons** (`from-czech.py` step 8): one 24-grid line glyph per area, white on the hero's area tiles, in the
  area colour in the library's area list, the facts' topic-area rows (on their white squares) and the head of every
  library card (44px; the script now takes the hero tile's icon, `AK[k].ic`, instead of the six abstract marks):
  leadership a **laurel wreath** · communication a **lyre** · productivity a **sundial** dial · business an **Aegean
  sailing boat** · learning **Athena's owl** · well-being an **olive branch** · HR a **temple front** · sales an
  **amphora**. Two drafts on the way (a sundial bowl that read as a half orange, a trireme that read as furniture) were
  redrawn after looking at them at 88px.
- **Side card top:** the flag-blue edge and the faint meander are gone (step 9); the navy foot keeps its white meander.
Checks: `check-page.py` OK · lint OK on all three saves · `layoutAt` signed in clean at 6 widths · looked at 1440 (hero
tiles, library on Business and on Learning, facts rows, side card) · the saved sha equals `from-czech.py`'s output.

### Tweaks 1 follow-ups (2026-12-14) · 9c08be87 → 6a25f525 → **ee587e7f8219569b**
User: *"Make the icon backgrounds flat in the area cards in the hero"* and *"Find a better hero image, one that is
associated with Greece."*
- **Flat icon tiles** (`from-czech.py` step 10): the hero area cards' icon squares are one solid area colour; no
  gradient, no inner highlight, no drop shadow (`kti.edit`).
- **Hero photo:** stand-in **7052** (`corporate-training-courses-in-greece-hero.webp`, 1800 × 1200: a team session
  with the Acropolis through the window; on neither the leadership draft 9423 nor this page before), in place of 62 (a
  café lunch with no Greek setting), `object-position:0% 40%` so the Acropolis window sits right of the fade and the team
  at the right edge. This is the mock-ups' own hero idea (the Acropolis through the window). Tried in the tab first: Oia,
  Santorini at dusk (7031, the alternative: pure scenery, blends into the navy) and a team lunch with an Aegean view
  (7038, the Greek setting too faint). Searched the Media Library (34 images ≥1200px).
Checks: lint OK both saves · `layoutAt` signed in clean at 6 widths, no broken images · looked at 1440, 1920 and 768.

### Tweaks 1 follow-up (2026-12-14) · ee587e7f → **2032cd8574e4843f**
User: *"Redesign the search bar in mlt-topics. Remove the 'Showing 1-N of N talks' and make sure it is a light search
bar, with the search bar itself spanning the width of its card."*
- The library's search band is a **white card** (1px line border, 16px corners, soft shadow, 16px padding; 12px on
  phones) holding **one field across its full width** (56px, pale `#F6FAFE` with a `#C9D9E8` border, 12px corners, navy
  magnifier, 17px text; white with a blue border on focus). The "Showing …" count is gone (its element and its script
  line, now guarded `if(mShow)`); the grid's "No talk matches your search" line with its reset stays (`from-czech.py`
  step 11, one `kti.edit`).
Checks: lint OK · `layoutAt` signed in clean at 6 widths · field 1142 of the card's 1176px at 1440 · "negotiat" → 2
talks, a no-match search → the reset line, cleared → 12 cards, no script errors · looked at 1440 and 375.

## Still open (each with its default; settled by the sign-off unless the user says otherwise)
- Map borders for Greece (country part of `DOMAIN.md`; not shown on this page) → as drawn.
- Stand-ins: hero 7052 (Acropolis window; alternative 7031 Santorini), facts backdrop 7006 → kept until Stage 4.
- "Business, Projects & Technology" takes three lines in its hero area card at 1440 (Plus Jakarta Sans is wider than
  Merriweather) → as built.
- Help button "Explore Customised Training" (Czech wording; the Greek build said "Explore Customised Corporate Training")
  → as built.

### Tweaks 1 follow-up on the live hub (2026-12-14) · live 36, 2032cd85 → **dad4a1f2bad8199f**
User: *"Remove the decorative thing under the All Lunch & Learn Topics in the library."* The draft 9436 had been pushed
(Push 1 and 2, session *MP Lunch Talks · Push*) and trashed meanwhile, so the change went on the **live** hub 36 (one
`kti.edit`, flushed): the meander line under the library H2 is gone (`from-czech.py` step 12). Checks: lint OK ·
`layoutAt` logged out clean at 6 widths · the H2's `::after` reads `none` on the live URL · the saved sha equals
`from-czech.py`'s output.

### Tweaks 1 follow-up on the live hub (2026-12-14) · live 36, dad4a1f2 → **d3e25433722dcb30**
User: *"Use the new Greek SVG icons."* The area icons are now the shared **Style D set 5** (53 Greek icons,
`shared/tools/kti_greek.py`, made for the leadership page's Tweaks 7) in place of this page's own line glyphs
(`from-czech.py` step 13), picked by `kti_greek.MEANING`: leadership **corinthian-helmet** (strategy, command) ·
communication **dialogue** · productivity **sundial** · business **caduceus** (commerce) · learning **oil-lamp** (ideas) ·
well-being **olive-tree** (growth over time) · HR **parthenon** (institutions) · sales **amphora** (a valued product).
Flat three-tone: white with a light tint on the hero's flat area tiles (cut-outs in the tile colour); the area colour on
white in the facts rows and the library's area list; the area colour on the card head's tint in every library card (the
script's `GI` map; 44px). Previewed large in the tab before the save. Checks: lint OK · `layoutAt` logged out clean at 6
widths · 36 icons, no old glyphs, 12 of 12 cards with an icon (Sales: amphora) · the saved sha equals `from-czech.py`'s
output.
Seen, not changed: the HR tile is Aegean navy on the navy hero, so its square hardly shows (the icon reads); a faint
white edge on that one tile would fix it (say so).

## Tweaks 2 (2026-12-14) · live 36, **d3e25433722dcb30** (nothing saved)
User: *"Any redirections should open to a new tab. Confirm this."* Checked, already so (`shared/rules/design-rules.md`
D5): in the saved page, **234 of 234** links to other pages have `target="_blank" rel="noopener"` (232 talks, the
Customized button, the site link); the library cards the script builds do too (12 of 12 on every view, area chip and
page tried); a talk picked from the hero search's suggestions opens with `window.open(…, '_blank', 'noopener')`. Left
as they are, as D5 says: the 5 same-page jumps (`#mlt-topics`, `#mlt-enquire`: hero buttons, the two help cards,
"Browse all topics") and the `tel:` / `mailto:` links (they open the phone or mail app). The enquiry form 9435 shows its
thank-you message in place (`behaviour-thankyou`, no redirect URL). Checked on the live URL as rendered. No change.

## Tweaks 3 (2026-12-16) · live 36, d3e25433722dcb30 → **8a5576d3da68bc51**
User: *"Follow Qatar's implementation of its Lunch Talk Topics. Specifically the Category icons and its library.
Afterwards, follow Columbia's implementation of its At a Glance section. Make sure the Category icons are in its own
section and beautify them. Make sure they are also center aligned. And remove mlt-hmC from the hero since it is not
needed. Make sure as well that the icons are still Greek-inspired."*
How: `qatar-library.py` (written on Portugal's `columbia-library.py`) read the saved page (bridge) and Columbia's builder
output (Qatar's library and Columbia's At a Glance as signed) and changed only these parts; one `kti.elPut` + `kti.elFlush`.
1. **Category icons:** Qatar's 17 categories (its user's list) in a **section of their own** under the hero
   (`<section id="mlt-areas">`, was 8 glass cards inside the navy hero), Columbia's polished squircle tiles, **centred**
   rows of 9 + 8; **Greek icons** from the shared set 5, one per category (`DESIGN.md` → Changed in review, Tweaks 3).
   The catalogue moved to 17 areas as Qatar's: **AI & Digital** = Digital Citizenship, Social Media in the Workplace,
   Social Media Marketing (from Technology, now 4) and Internet Marketing Fundamentals, Managing Your Online Reputation,
   Prospecting and Lead Generation SEO Strategies (from Sales, now 11).
2. **Library:** Qatar's family catalogue as Columbia built it (search with count, pills in one scrolling row with arrows,
   fixed 216px cards, Pager B), each card with its category's Greek icon; the old directory and promo tile removed.
3. **At a Glance:** Columbia's head and "How a lunch talk works" (4 numbered glass steps; Greece's facts: 30 to 120
   minutes, onsite, virtual or blended, anywhere in Greece) in place of the 8 area rows; the six facts kept.
4. **Hero:** `.mlt-hmC` (the meta line) removed; the hero search and its suggestions removed too, as
   `LUNCH-MOTHER-PAGE.md` §3c says (the library next to it has the search; Columbia, Portugal). Say so to bring it back.
Checks: lint OK (form 9435, 2 stand-ins) · DOM trial on the live tab first · `layoutAt` logged out clean at 320 / 375 /
768 / 1440 / 1920 (no side scroll, 1 H1) · on the live page: AI & Digital tile → 6 cards, its pill on, every card a new
tab; no `.mlt-hmC`, no hero search; 4 steps; the band `justify-content:center`. 276 KB → 214 KB.
Written down: `DESIGN.md` (Areas, Changed in review) · `talk-catalogue.md` (17 areas) · `DOMAIN.md` → Talks and areas.
All one-off (this page's look); the rule (§3c) already covered the band and the hero search.
**Follow-up (user, 2026-12-16; 8a5576d3da68bc51 → 13072d895f03e593):** the navy panel at the foot of the enquiry side card
*"1. Fix the whitespace."* and the form *"1. Name and Email must be in one row"* → Name and Email side by side wherever
the form is ≥ 420px (`shared/rules/forms.md`, the `mltf` container query; phones stack them): 279px each at 1440, the
form 919 → 820px, so the side card, stretched to the form's height, gives its navy panel 20px of slack instead of 119px
(fresh loads at 1440 and 1920). The panel's line now reads "in 17 categories" (was "8 areas"). One `kti.edit` +
`kti.elFlush`. Check: `layoutAt` logged out clean at 5 widths, `formSide` and `deadSpace` empty. One-off (the form rule
already says so).

