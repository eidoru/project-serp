# Mauritius · Lunch mother page · review notes

Signed off: 2026-12-08 (user: "I signed off the tweaks. Continue.") · draft 31356 sha 4a8edb29348a7256 (checked; live 49
untouched, rawSha 636f46040edef3d4 = the backup's)
Stage 4 skipped: 2026-12-08 (user: "Skip the photo session"): the stand-ins stay (22378 hero, 22287 facts backdrop slot
BG-02); no image-prompts.md, no featured image. Push 1: 2026-12-08 (user: "Push to live") · draft 31356 sha 4a8edb29348a7256 → live 49 (rawSha 4a8edb29; before
636f4604 = the backup). The live page keeps its title "Lunch Talks in Mauritius", slug and empty Yoast title; it takes the
description and keyphrase (`kti.seoMeta`: HTTP 522 from Cloudflare, but both read back set). Draft 31356 moved to the trash after (user: "Trash the draft"; restorable); later tweaks go on live 49.
Hero photo (2026-12-08, same session; user: "Find me a better hero image"): three Media Library photos shown on the live
page in the browser only (A 22290 lunch table by the lagoon · B 28 the old hub's lunch photo, soft at this size · C 22289
lagoon board meeting); the user picked **A**. `kti.edit` on live 49: the hero `<img>` → 22290 (same sizes, object-position
60% 40%), alt "A team talking over lunch at a lagoon-side table in Mauritius, mountains behind", `data-standin="22290"`;
4a8edb29348a7256 → **fd6bcd68cfda395c**; og:image follows the hero. `kti.layoutAt` at 5 widths: clean but the 768 footer.
Settled at sign-off: fonts → Plus Jakarta Sans 800 + Inter · the two shortened card titles → moot (the 4 × 4 library
cards became the directory in Tweaks 1) · help cards → the full-width aqua band (B2) · help button → "Explore Customised
Training" · the KTI tagline → moot (not on the page since side-card A) · stand-ins → kept (Stage 4 skipped).

## Tweaks 4 (2026-12-08) · session *MP Lunch Talks · Tweaks 4* · live 49, sha fd6bcd68cfda395c → 8ded6c9600060d33
1. *"When I click on a Topic Area in At a Glance, the sidebar in the directory changes position."* Cause: the area
   sidebar was `position:sticky; top:96px`, but since Tweaks 2 it is fixed at the list's height (536px) while its column
   (list + pager) is 596px, so it had 60px of sticky travel. Below the directory it rested 60px lower than the list, and
   the smooth scroll up to the directory slid it back (measured 60 → 0); a plain scroll through the directory did the
   same. Fix: no `position:sticky` (live 49 and `build-page.py`); it now stays level with the list (offset 0 through the
   jump and any scroll, 1440 and 1920). One-off (a fix of the build's own rule): `review-notes.md` and `DESIGN.md` only.

## Tweaks 3 (2026-12-08) · session *MP Lunch Talks · Tweaks 3* · draft 31356, sha 8c2117f1f2417c25 → dd4ed0f71956b46c → 67e9a9f75997adc5
1. `#mlt-areas` *"Option A"* → the area cards with counts (4 × 2) kept, their label gone; B (colour tiles) and C (area
   index) and their CSS removed.
2. `#mlt-topics` *"Remove the number (232) in the header"* → "All Lunch & Learn Topics" (the 232 stays in the facts).
3. `#mlt-facts` *"like the current appearance, but remove the image, change the topic areas from pills, and the image in
   the background with a blur. Don't enclose in a card"* → the card stays as **Option A**; two new full-width bands under
   it, each with no card: the same photo (stand-in 22287, slot **BG-02**) blurred behind a navy gradient, the pill, H2,
   orange rule and the same 2-column profile grid on the left, the 8 areas on the right after a hairline: **B · count
   bars** (name, count, a bar sized to the count, max 46) · **C · count index** (2 × 4: big count in a light area tint
   over a 3px area-colour line, the name beside it). Both filter the directory (tested: Productivity 18, Sales 20). The
   overlay was lightened once after a look (.93/.82/.74 → .88/.72/.60, blur 14px; small labels `#DCE4F0`, ≥ 4.5:1 at the
   brightest point). **Pick one.**

Saved: the saved page edited as text → bridge → `kti.put` **dd4ed0f71956b46c**; then the overlay by `kti.edit` →
**67e9a9f75997adc5**. `kti.layoutAt` at 320 / 375 / 768 / 1440 / 1920: clean but the 768 footer (on purpose).

### Follow-up (same session) · 67e9a9f75997adc5 → 1f3aeee93756b025
1. *"I don't like both options. Do another one but don't make the blur too much. Add fade so I can see the background
   image. Redesign the topic areas again. I don't like both count bars and count index"* → B and C (and their CSS) gone;
   two new bands, still no card: the photo blurred only 3px, **faded in from the right** (navy .96 → .9 to the text's
   edge, then .45 → .06 at the right, so the Port Louis marina shows); the text in one 680px column on the dark side
   (pill, H2, rule, the profile grid, "Topic areas"). Under 960px the photo shows as a 224px strip on top (176px on
   phones) that fades into the navy. Areas: **D · icon discs** (4 × 2: the area's Style D icon in a white disc with an
   area-colour halo, short name, "n topics") · **E · glass rows** (2 × 4 frosted rows: icon square, full name, count, an
   area-colour left edge). Both filter the directory (tested: Learning 33, Leadership 16). **Pick A, D or E.**

Saved: page text → bridge → `kti.put` **1f3aeee93756b025**. `kti.layoutAt` at 320 / 375 / 768 / 1440 / 1920: clean but
the 768 footer (on purpose).

### Follow-up 2 (same session) · 1f3aeee93756b025 → 50746e5993023dcf → 4433dc9f70373b6a → 93653f5a1359d092
1. *"I choose Option E … But unblur the image on the unfaded part. Or maybe the placeholder image is just low quality?"*
   → E is `section#mlt-facts` now (no label); A (the card, slot IMG-02) and D gone with their CSS (`.mlt-gl` card,
   badge, chips, `.mlt-gdisc`, `.mlt-panel--navy`; the profile grid's `.mlt-gl__*` rules stay, E uses them). The photo
   has **no blur** (and no bleed). It was the blur: the stand-in is 1672 × 941, cover-fitted to 1440 × 806 (no upscale)
   and 1920 × 806 (≈1.15×).
2. *"Can you try increasing the height of the hero image to span the height of the section, the 8 cards can overlap the
   hero image"* → from 768px up: the hero's foot 132px (was 48), so the photo is 678px tall at 1440 (was 594); the area
   strip pulled up 84px, so the first row of cards straddles the photo's bottom edge (60px over it). The hero is no longer
   a stacking context (cards z-index 2 over the photo); the hero's content layer is z-index 3, so the search suggestions
   still hang over the cards (tested). Phones (photo hidden) unchanged.

Saved: page text → bridge → `kti.put` **50746e5993023dcf** (E only, unblurred) → **4433dc9f70373b6a** (hero overlap) →
`kti.edit` **93653f5a1359d092** (suggestions over the cards). `kti.layoutAt` at 320 / 375 / 768 / 1440 / 1920: clean
but the 768 footer (on purpose).

### Follow-up 3 (same session) · 93653f5a1359d092 → 4a8edb29348a7256
1. *"Maybe we should merge the hero section and the mlt-area section. Since the mlt-area section has a solid background …
   there's a clear divide"* → the seam was the hero's white → `#F9FBFD` gradient meeting the area strip's flat page
   colour, plus the photo's hard foot behind the cards. Now ONE section: `section#mlt-hero` holds `.mlt-hero__top` (the
   copy and the photo, 48px top, 132px foot ≥768px) and `div#mlt-areas` (the cards, pulled up 84px; the section's 24px
   foot, 16px on phones). One gradient behind both; the photo fades out over its last 160px (a mask), so no edge shows
   between the card rows. The copy layer z-index 3 (suggestions over the cards), the cards 2 (over the photo); the old
   `.mlt-hero{z-index:3}` gone. Tested: suggestions on top, cards over the photo, a card filters (Business & Tech 28).

Saved: page text → bridge → `kti.put` **4a8edb29348a7256**. `kti.layoutAt` at 320 / 375 / 768 / 1440 / 1920: clean but
the 768 footer (on purpose).

**Still open** (each with its default): the earlier list (fonts, card titles, help button label, KTI tagline, stand-ins
22378 and 22287 until Stage 4). The facts photo is slot **BG-02** now (`section-map.md`): a wide backdrop, the subject on
the right half, the left half calm (it sits under the navy fade).

## Tweaks 2 (2026-12-08) · session *MP Lunch Talks · Tweaks 2* · draft 31356, sha c3bdae04c5efb56d → 7c3584de5ef2ba15 → ad980dbf34ff4905
1. *"All sections should not have rounded corners"* → U38 applied: the aqua, navy and sand bands run edge to edge with
   square corners (no inset, no drop shadow; aqua and sand keep a hairline top and bottom). Cards inside keep theirs.
2. *"The number's padding … is too wide beside the course title. Can you offer a redesign?"* → the directory now uses
   **Option A** (the divider and the 48px column gone: the number sits 12px from the title). Under the directory, six
   real talks in each of **3 options**: *A · the number tight to the title* (as the list) · *B · the number in a chip of
   the area colour* (no edge bar) · *C · index rows on one white card* (area dot, small grey number, hairlines). **Pick one.**
3. *"Option B2 … the two smaller cards should move its svg banner to the same height as the middle. Don't make it hover
   … remove the selected border"* → B1 gone; B2 kept: the side cards' banners 168px like the middle one's (≥961px; stacked
   below), the middle card no longer raised, a plain 1px border instead of the gradient edge, no hover lift, icon zoom or
   arrow nudge on the cards (the focus ring stays; the middle button keeps its own hover).
4. *"Option A Navy Card with Next Steps but fill in the whitespace below What happens next"* → B and C (and the photo
   stand-in 22287) gone; under the steps, *"Or start with a topic"*: four real talks as chips (Leadership and Influence,
   Time Management, Stress Management, Presentation Skills), pinned to the card's foot; the card's 112px bottom padding
   is 32px now, so the card and the form end level (825px at 1440).
5. *"We reply within 1 working day … left aligned and reduce its padding from the button"* → left-aligned, 8px under the
   button (was centred, 16px).
6. *"Redo the mlt-facts? It feels empty"* → a visible head (*At a glance* · "Lunch talks in Mauritius, in numbers" · one
   line) and **3 options**, the same four figures and three phrases: *A · figure tiles, topics by area* (four tiles, then
   the 8 areas as bars with their real counts, the phrases beside) · *B · one row of figures, areas as chips* (big round
   icons, the areas as count chips, the phrases as one line) · *C · what you get, beside the figures* (the phrases with a
   line each and a "Browse all 232 topics" button | the figures as 2×2 tiles). **Pick one.** The bento is gone.

Saved: the saved page edited as text (every change an exact find/replace on sha c3bdae04c5efb56d) → bridge →
`kti.put` **7c3584de5ef2ba15**; then the card's spacing (pick 16px, contact list and intro 16px) → **ad980dbf34ff4905**.
`kti.report` at 320 / 375 / 768 / 1440 / 1920: clean but the footer's 2×2 at 768 (on purpose, Tweaks 1); the old
`textStarts .mlt-wrap 19px` is gone. The burst link check got Cloudflare 522s again (row 7); no new URLs were added.

### Follow-up (same session) · ad980dbf34ff4905 → aafd4c59d4ec296d → 8c2117f1f2417c25
1. *"A different design for the category strip? It looks too simple"* → the white strip of 8 icon tiles is gone; **3
   options**: *A · area cards with counts* (4 × 2 white cards: tinted icon square, full area name, "n topics", an arrow,
   the area colour along the foot) · *B · colour tiles in one row* (8 tall tiles washed in each area's colour, the icon in
   a white disc, short name, a count pill; 4 × 2 on tablets, 2 × 4 on phones) · *C · a heading beside an area index*
   ("Browse by area · 8 areas, 232 topics" left, the areas as two columns of rows right). Every button filters the
   directory, as before (tested one per option). **Pick one.**
2. *"Option B for the list items … the list height spans the height of the sidebar. It is a fixed size … all list items
   have a fixed height"* → the number chip (B) on the list, the samples gone; rows are 60px each, the list 8 × 60 + 7 × 8
   = **536px**, and the sidebar is fixed at the same 536px (its 9 buttons share it); measured at 1440: both 536, every
   item 60. Phones: the sidebar stays a 2-column grid of its own height; the items keep 60px.
3. *"Refer to the At A Glance in Nigeria. I don't like the designs"* (the Nigeria About Us company profile) → options
   A–C gone; one white card on the navy band: the photo left (stand-in 22287, Port Louis waterfront, slot IMG-02) with a
   "230+ Lunch & learn topics" badge; right the "At a Glance" pill, "Lunch & Learn Talks in Mauritius", an orange rule, a
   2-column profile grid (Topics · Session length · Delivery · Locations · Presented by · Organisations trained, each
   with a tinted Style D icon), and the 8 areas as chips that filter the directory. Same figures as before.
   (*The fourth bullet in the message was empty.*)

Saved: the saved page edited as text → bridge → `kti.put` **aafd4c59d4ec296d**; then option B's tile text 14px
(Communication ran 4px over its tile at 1440 / 1920) → **8c2117f1f2417c25**. `kti.layoutAt` at 320 / 375 / 768 / 1440 /
1920: clean but the 768 footer (on purpose).

**Still open** (each with its default): the area strip option (A) · the earlier list below (fonts, card titles, help
button label, KTI tagline, stand-ins 22378 and 22287 until Stage 4).

## Tweaks 1 (2026-12-08) · session *MP Lunch Talks · Tweaks 1* · draft 31356, sha 2ef39a4ce2c3b728 → 3e60c59d583cb432 → db0ef1688cbdc3ca → c3bdae04c5efb56d
1. *"Redesign the mlt-lib … completely different … Create 2-3 designs for me to choose"* → the 16 area cards are gone;
   **3 options** in the library, one under the other: *Option A · area index* (the 16 areas down the left with counts,
   the chosen area's talks in a white panel, two columns; phones: the areas as a sideways row) · *Option B · area shelves*
   (one row per area: icon, name, a peek at three talks, the count; a row opens to all its talks in three columns) ·
   *Option C · topic tiles* (area chips, every talk as a tile with its area, A–Z, 12 a page at 1440 and 8 on tablets and
   phones, arrows + at most 9 dots). Each has its own search box; the hero search and the area strip set all three. The
   old filter select is gone. **Pick one** next round.
2. *"Bring back the sectioning … all sections share the same background color"* → the leadership page's floating
   rounded panels: the library on aqua, the facts on deep navy, Get in Touch on sand; the area strip and the help
   section stay on the page colour between them (DESIGN.md → Section backgrounds). The help cards' aqua band is gone.
3. *"Fix the stats strip. It looks odd"* → the seven circles mixed four figures with three phrases; now the figures and
   the phrases are apart, on the navy panel, **3 options**: *Option A · big figures* (a coloured rule over each figure,
   the phrases as one line of ticks) · *Option B · heading and tiles* (heading + phrases left, four glass tiles right) ·
   *Option C · one sentence* (the figures inside one large sentence, the phrases as outlined pills). Same figures as
   before (230+, 30–120 minutes, 500+, 10+), nothing new.
4. *"Redesign the side cards. Don't follow the mock-ups"* (the user, asked: the 3 help cards) → **3 options**: *Option A
   · split panel* (navy lead "Not sure where to start?" with the Explore Customised Training button | the three needs as
   rows) · *Option B · tinted-top cards* (a big icon on a tinted band across each card's top, an action line) · *Option C
   · colour cards* (solid orange, purple, green, white words, the icon large and faint in the corner). Every card now
   links: 1 and 3 → Get in Touch, 2 → the Customized page ("Explore customised training"); B and C have no separate
   button.

Saved: builder → `kti.elPut` 2ef39a4ce2c3b728 → c54b94d915ad3bfb (the 320 check: option A's help button cut off by 34px)
→ **3e60c59d583cb432** (that button 15px without its arrow at ≤420px). `kti.layoutAt` at 320 / 375 / 768 / 1440 / 1920:
clean but the known `textStarts .mlt-wrap 19px` (Get in Touch, on purpose). Tested: the hero search ("conflict": one
talk in each option), an area tile (each option on that area), C's pager (13–24 of 232, 9 dots), A's tabs, B's rows.

Written down: `shared/rules/design-rules.md` U37 (sections never all share one background: would come up again);
`DESIGN.md` (section backgrounds; the options in review). One-off: items 1, 3, 4 until the picks.

Follow-up (user, 2026-12-08): *"I don't like the suggested designs for the directory. Can you add more? · Find a design
that puts the Explore Customized Training at the center bottom · Suggest more designs for mlt-facts"* →
- Library: A–C removed; **3 new options**: *Option D · A–Z index* (a letter bar, every talk in letter groups in four
  columns with a dot in its area colour; clamped with a fade until "Show the full index (232 topics)"; a letter, a search
  or an area shows only those talks) · *Option E · area mosaic* (16 big tinted area tiles; a tile opens its talks in a
  drawer under its row, joined by a caret; a search shows every drawer with a match) · *Option F · topic carousel* (area
  chips, one sideways track of talk cards with a coloured top and the area, 4 in view at 1440, arrows, "n–m of N").
- Help cards: **2 more options**, both with **Explore Customised Training centred at the bottom**: *Option D · open
  columns* (no boxes, a big icon disc over each, rules between, the button under a rule) · *Option E · one card, button
  on its edge* (one white card in three parts, the button sitting on its bottom edge). Cards 1 and 3 link to Get in Touch;
  card 2's action is the button. A–C stay.
- Facts: **3 more options**: *Option D · bento tiles* (230+ as one big gradient tile, the other figures and the phrases
  as smaller tiles) · *Option E · white cards* (an icon disc over each card's top edge, the phrases as one dotted line) ·
  *Option F · outlined figures* (outlined turquoise numbers in a 2 × 2 grid, the phrases in an "Every session is" card).
  A–C stay.

Saved: builder → `kti.elPut` 3e60c59d583cb432 → 48fa63a8aa7f234b → **db0ef1688cbdc3ca** (F's arrows go to a card index,
not a relative scroll). `kti.layoutAt` (on 48fa63a8, the CSS unchanged since) at 5 widths: clean but the known
`textStarts` and **`outOfBox .mlt-loD__body`** (option D's clamped index: on purpose, the fade and "Show the full index").
Tested: the hero search and an area tile on D, E, F; D's letters, reset and full index; E's tiles and drawer placement
under the row; F's chips and arrows (1–4 → 5–8 → 9–12; an area with 3 talks: next off). The pane does not animate smooth
scrolls, so F's arrows were checked by their index and an instant scroll.

Follow-up 2 (user, 2026-12-08, eight items) → draft db0ef1688cbdc3ca → 35d63d668f7d223e → b95f3d37b1ae2e53 → **c3bdae04c5efb56d**:
1. *"Add search suggestions on the hero search bar"* → a suggestion list under the hero field: on focus six suggested
   searches; while typing up to 2 areas and 6 talks (names starting with the words first, the match highlighted, the
   area on the right) and "See all n results"; nothing found → "Ask us about this topic" (Get in Touch). Arrow keys,
   Enter, Escape; a talk opens in a new tab. A "Try:" row of four searches under the field.
2. *"You don't have to follow all 18 categories … Please reduce"* → **8 areas** (the catalogue's 16 merged; DESIGN.md →
   Areas): the strip is one row of 8; the directory's side list 8 + All.
3. *"Try creating a spin off of Nigeria's directory in their leadership page"* → library options D–F gone; **one
   directory** after Nigeria's course list: the areas down the left (sticky; two columns of buttons on phones), the talks
   as numbered cards in columns of 8 (3 columns at desktop, 2 on tablets, 1 on phones), an area-colour edge on each card,
   orange numbers counted in the current view, a page at a time with arrows and at most 9 dots, a search box in the head.
4. *"A better version of Option B – Tinted Top Cards where the middle card is more prominent"* → help A–E gone; **2
   versions**: *Option B1 · the middle card raised and dark* (navy, a lagoon-gradient top, "Tailored to your team", a
   white Explore Customised Training button at its foot) · *Option B2 · the middle card wider, a gradient edge* (light,
   1.45× wide, raised 12px, the navy button at its foot). The side cards lead to Get in Touch. **Pick one.**
5. *"Let's do Option D – Bento Tiles"* → facts keep D only.
6. *"Remove the unnecessary details in the enquiry form such as Fast Response, No Obligation"* → the three badges are
   gone. The privacy line under the form stays ("We reply within 1 working day and use your details only…").
7. *"Redesign the card beside the enquiry form"* → **3 options**: *A · navy card with next steps* (beside the form:
   contact tiles, "What happens next" in 3 steps, the lagoon wave) · *B · photo card* (the Port Louis stand-in with the
   words and contacts over its darkened foot) · *C · light card with steps and buttons* (3 numbered steps on a line,
   Call / Email / Website buttons, the KTI mark). B and C sit under the form row at the same width. **Pick one.**
8. *"Apply the global KTI footer. If the live domain does not have it, import it from the other domain"* → the site's
   footer is one line, so the page now carries the global footer itself (`kti_starter.site_footer`, the same footer as
   Nigeria's site footer; `shared/rules/footer.md`), blue accent `#1554C9`, category links to the corporate hub's tabs;
   the site's one-line footer (`#colophon`) is hidden on this page. The site-wide footer is untouched (changing it would
   change every live page of the domain at once: say so if you want that).

Checks: `kti.layoutAt` at 320 / 375 / 768 / 1440 / 1920 clean but the shared footer's 2 × 2 at 768 (`deadSpace` and
`textStarts .mlt-fgrid`: its columns differ in length; on purpose). Fixed on the way: the directory's first view counted
the grid's implicit columns (all 232 shown until a click: the column count now comes from `--cols`), a 3-digit number
cut off (48px slot), the side list scrolling sideways on phones (now two columns), the directory search 1px too wide at
320. Tested: suggestions ("lead" → 1 area, 6 talks, "See all 17"; arrow + Enter on the area filters the directory),
the pager (25–48, 9 dots), an area tile, a "Try" button, the footer's 6 site links (200).

Written down: `shared/rules/footer.md` (a site whose own footer is not the global one: the page carries it and hides the
site's); `products/motherpages-lunch/LUNCH-MOTHER-PAGE.md` (areas: a guide, about 8, not the mock-up's full set);
`DESIGN.md`; `../DOMAIN.md` (footer course links). One-off: the suggestions, the directory, the help and side-card options.

Still open (each with its default):
1. Help cards: B1 · B2 (default: B1).
2. The card beside the form: A · B · C (default: A).
3. Fonts: Plus Jakarta Sans 800 + Inter (not measured by U31).
4. The KTI mark's tagline (only in side-card option C) · or drop it.
5. Stand-ins 22378 and 22287 until Stage 4 (22287 only if side-card B is picked).

## Stage 2 · 2026-12-08 (draft 31356, sha 6f728c020492d278)
Compared with the mock-up slices (`templates/sections/`) at 1440. Report: `kti.layoutAt` at 320 / 375 / 768 / 1440 /
1920 clean (no sideways scroll, nothing too wide, no spill, out-of-box, dead space, form-side or text-start findings).

| Section | Verdict | Notes |
|---|---|---|
| Hero | matches | turquoise pill, H1 on two lines (the approved H1, not the mock-up's "100+ … for Your Team"), orange tagline, search with the square navy button, two buttons, the photo to the page edge with a slanted left edge. **Differs on purpose:** no arrow / download icons in the hero buttons (design rule U32); the second button is "Request a Proposal" → Get in Touch (open question 3) |
| Area strip | matches | one white panel, bright Style D icons over short names; **differs on purpose:** 2 rows of 8 (16 areas, no AI & Digital) |
| Library | matches | 4 × 4 white cards, icon + title + coloured count pill, orange numbers, 6 talks each, "View all n topics" opens the list in place; the promo as a full-width deep-navy band with the gold star, rule and turquoise wave (open question 4). **Differs on purpose:** two card titles shortened so every title of a row keeps two lines (U14): *Feedback & Hard Conversations* (catalogue: Feedback & Difficult Conversations) · *Projects & Business Skills* (Project Management & Business Skills); Customer Service and Finance (≤ 6 talks) end with "Suggest another topic" → Get in Touch |
| Help cards | matches | 3 white cards with tinted icon discs, the navy button to the Customized page. **Differs on purpose:** the cards and button sit in a pale aqua tray (design rules D8 and U29: a button in a card band, white cards need a second cue); cards 1 and 3 link to Get in Touch |
| Facts strip | matches | 7 columns with rules, solid colour circles with white icons (yellow darkened to `#C98A06`, U35). Published figures only: 230+, 30–120 mins, Onsite / Virtual / Blended, 500+ Organisations, 10+ Locations (open question 5) |
| Get in Touch | matches | form card with the three badges in a row and form 31355 (our fields win: Name · Email · Contact Number +230 · Message · Consent · reCAPTCHA · "Submit enquiry"); the pale aqua panel with green contact discs, the bar chart, the KTI mark and tagline, and the Port Louis strip 22287 at its foot (open question 6). Both columns end level (U28). The mock-up's "knowlessti" typo is fixed |

**Differs on purpose (checker findings):**
- `filterSizes`: a filtered card shows all its matching talks, so card heights change between filter states (the
  checklist: a search lists the matching talks under each card).
- `sectionPadding` varies (hero 40/44, areas 8/24, library 24/48, help 48/24, facts 24/48, enquiry 40/48): the
  mock-ups stack the white panels closely (strip under the hero, facts under the help cards).
- Link check: the report's burst of 232 requests got Cloudflare **522** on 197 talk links; rechecked one at a time
  (3 at once, 400 ms apart), see the audit log.

## Still open (each with its default; settled by the sign-off unless the user says otherwise)
1. Fonts: Plus Jakarta Sans 800 headings + Inter body (DESIGN.md default; not measured against the mock-up by U31).
2. The two shortened card titles (above) · or the full names on three lines.
3. The help cards' aqua tray (D8 / U29) · or the mock-up's cards straight on the page.
4. Stand-ins 22378 (hero) and 22287 (panel strip) until Stage 4.

## Stage 2 · second build, 2026-12-08 (draft 31356, sha 2ef39a4ce2c3b728)
Rebuilt from the ground up on the craft rules C1–C15 (`shared/rules/design-rules.md`, user 2026-12-08); the sections,
words and look above are unchanged. What the rules changed:
- **C4 / C5:** spacing from 4·8·12·16·24·32·48·64 only; sections 24px (hero 48, library top 32, enquiry 32/48, help band
  48); one box radius (16), controls 8, pills 6; one resting shadow and one tinted hover shadow on every lifted card.
- **C6 / U29 / D8:** the help cards' box-in-a-section became a full-width aqua band holding white cards and the button.
- **C7 / C14:** buttons 52px, labels never wrap (checked at 320, 768, 1440); the help button is "Explore Customised
  Training" (the mock-up's longer label wrapped at 320); inputs 50px with 16px text, submit 52px.
- **C8 / C9:** `:focus-visible` ring (2px blue, 2px offset) on every link, button, select and linked card (Tab tested);
  active 1px down; transitions name their properties, one easing (`cubic-bezier(.2,.7,.2,1)`), 200ms; reduced motion
  turns the smooth scroll off.
- **C2 / C3:** list text 15px, card titles 19px; `text-wrap:balance` on headings, `pretty` on paragraphs; intros
  52–65ch; numbers kept with their units (`232&nbsp;practical`, `30–120&nbsp;mins`, `1&nbsp;working day`).
- **C11:** meaning icons are all SVG Style D (the badges' bolt → paper plane; the contact discs' line icons →
  smartphone, envelope, globe); UI glyphs (search, arrow, chevron, funnel) one 2px line family.
- **Get in Touch:** form column 1.25 : 1; badge icons above their titles, so "Tailored Solutions" keeps one line.
- **Words** (`content-rules.md`): no machine-made words in our copy (the builder checks); the third help card's line is
  now "Let's plan a lunch & learn session that fits your team's week." (was "…delivers real value at work").

**Differs on purpose (checker findings):**
- `textStarts .mlt-wrap 19px` at 1440 / 1920: the form card and the help panel beside it. "Get in Touch" is larger than
  "We're Here to Help", as in the mock-up, so their first lines start at different heights.
- `filterSizes` and the section padding, as above.

**Still open** (each with its default):
1. Fonts: Plus Jakarta Sans 800 + Inter (not measured by U31).
2. The two shortened card titles · or the full names on three lines.
3. The help band (full-width aqua) · or the mock-up's cards straight on the page.
4. The help button "Explore Customised Training" · or the mock-up's "Explore Customised Corporate Training" (wraps at 320).
5. The KTI mark's tagline "Empowering Potential. Elevating Performance." keeps two words the content rules list (it is the
   checklist's fixed line) · or drop it.
6. Stand-ins 22378 and 22287 until Stage 4.

## Stage 4 · photo prompts, 2026-12-14
Reopened on the user's word ("Start photo session"; skipped 2026-12-08). Slots on live 49 (sha 8ded6c9600060d33), `kti.slotsAt`
820–1905 (the pane caps 2560): **IMG-01** hero 0.51–1.41 (object-position 60% 40%, slanted left edge 16%, bottom 160px
faded, area cards over the last 84px, hidden <768) → **4:3, 2400×1800**: shows 12–92% across at 1440, 30–80% at 1024.
**BG-02** At a Glance backdrop 0.86–2.36 (50% 60%, navy layer clear only from ~70–77% across at ≥1024; <960 a top strip)
→ **16:9, 2560×1440**. Hero from the mock-up photo (4 at a lunch table, Le Morne in the window), new people (none of the
leadership page's); backdrop = the stand-in's Port Louis waterfront scene. Next: the user generates, uploads, "images uploaded".
**Final photos, 2026-12-14** (user: "I've uploaded the images"): hero 31548, backdrop 31547 (2400×1800, 2560×1440, names
with the code `-8bttjt`), alt text in the page and the Media Library, featured 31548. `kti.finalPhotos` had left the
stand-ins' `srcset` in place (it set only `src`): fixed in the helper (2026-12-14a). Crops looked at: all four people at
1440, the middle two at 1024 and below. Report clean logged out at 5 widths (the 768 footer grid on purpose).

## Tweaks 5 · 2026-12-16 (live 49, sha 731fe20b7fd8877a → 19e4be6e3e76af20)
List (user): 1. Remove the "Tailored for your team" eyebrow pill in Need a customised topic?
- Done: the pill (it read "Tailored to your team") is gone from the middle help card, with its two CSS rules; the
  heading now starts the card's text. Saved on live 49 (`kti.edit` + `kti.elFlush`), live HTML has no pill, looked at 1440.
  `build-page.py` matches. One-off (this page's look → `DESIGN.md`).

## Tweaks 6 · 2026-12-16 (live 49, sha 19e4be6e3e76af20 → 3c66a4a63159e7d7)
List (user): *"Follow Qatar's categories and adjust accordingly. And in the At a Glance, follow how Columbia implements it"*
1. **Qatar's 17 categories** (`countries/Qatar/motherpages-lunch/DESIGN.md` → Areas), in its order and words, on the whole
   page (was 8 merged groups since Tweaks 1). `talk-catalogue.md`: **AI & Digital** made from 3 Technology talks (Digital
   Citizenship, Social Media in the Workplace, Social Media Marketing) and 3 Sales talks (Internet Marketing Fundamentals,
   Managing Your Online Reputation, Prospecting and Lead Generation SEO Strategies), as Qatar and Columbia; "Project Mgmt"
   → "Project Management". Adjusted to fit:
   - **Area strip:** the 8 area cards → 17 tiles (icon on a tint square, the short name, no count: as Qatar, Columbia
     and this page's own mock-up strip, 9 + 8) on one white panel, still pulled up over the photo's foot; rows of 9 ·
     6 (≤1100px of page) · 4 (≤767) · 3 (≤480). A tile still sets the library's area.
   - **Library:** the sidebar keeps its look with All + 17 (short names, counts, 18 even rows of ~42px); the list grows to
     **12 rows** (36 talks a page at 3 columns, 24 at 2) so it stays level with the sidebar (both 808px at 1440); the
     script reads the rows from `--rows`. Phones: the areas in **one row that scrolls sideways** (a fade at the right
     edge), 8 talks a page. Rows re-tagged and re-ordered by the new areas (A–Z inside).
2. **At a Glance** as Columbia (Tweaks 1 there, option A): the "Topic areas" glass rows → **"How a lunch talk works"**,
   four numbered glass steps under the profile grid (Pick a topic · Tell us about your team · We tailor the talk · Your
   team meets: "30 to 120 minutes, onsite, virtual or blended, anywhere in Mauritius", this page's own figures); the
   step numbers in gold on navy.
- **How saved:** the saved page (bridge) rewritten by a script (strip, sidebar, rows, facts list, 21 dead CSS rules of the
  cards and glass rows dropped, new rules, `per()` in the script), `check-page.py` OK, `kti.elPut` on live 49 with
  `expectSha`, `kti.elFlush` (template and Astra meta put back). `build-page.py` takes the 17 areas too, but it is
  **behind the live page since the Tweaks 3 follow-ups** (its facts and hero are older): never rebuild over the page.
- **Check** (live): `kti.report` 5 widths: 1440 / 1920 clean; 320 / 375 flag the sidebar buttons as "cut off" (the
  sideways row, on purpose); 768 the footer as before. The link check hit Cloudflare 520 / 522 on 119 talks (the burst;
  the links did not change); 4 re-checked one at a time: 200. By hand at 1440: sidebar = list = 808px, 36 a page, AI &
  Digital → 6, the Finance tile → 3 and its sidebar button on, search "negotiat" → 2, the four steps shown.
- Written down: `talk-catalogue.md` (17 areas) · `DESIGN.md` → Areas, Changed in review · `build-page.py` (17 areas) ·
  `DOMAIN.md` → Talks and areas. All **one-off** (this page's look; say "rule" to make 17 areas the default for the
  lunch mother pages, as Qatar, Columbia and now Mauritius).

**Follow-up (user, 2026-12-16: *"Use Qatar's library"*; 3c66a4a63159e7d7 → 2bec99e008623970 → e79590ca8ee04500):** the
sidebar directory (Tweaks 1–6) → **Qatar's family catalogue**, taken from Columbia's port of it (same stylesheet, script
of Columbia commit a741b4f, which kept the hero search) in this page's colours: one white search field (blue magnifier
and focus ring) with "Showing n–m of N" under it; All + 17 area pills in one row that scrolls sideways with arrows and
edge fades (dot in the area colour, aqua count badge, the chosen pill navy); fixed 216px talk cards (4 / 3 / 2 / 1
columns, 12 a page, 6 under 700px) with banners in the site palette (cyan `#0379A8`, navy, orange icons on aqua
`#E3F5FA` or pale navy `#E8EEF6`, labels cyan or navy), not the area colours; Pager B (arrows, 7 fixed number slots,
the current page a navy disc); every talk also a plain hidden list (`ol.mlt-src`) for search engines and no-script.
The library head's own search went (the catalogue has one); the H2 keeps no count (Tweaks 3); the promo tile stays under
the library. One area for the page: a strip tile, a pill or a hero-search area pick sets the library (a pressed tile
clicked again → All); the hero search and Try chips fill the library's search. 63 directory CSS rules dropped.
- The first save (2bec99e0) lost the promo tile's look: a dropped rule's comment held a comma, so a broken selector
  opened a comment over the next rules. Fixed in the script (comments split off before the selector test), re-saved,
  and checked that no other rule was lost against the Tweaks 6 save.
- **Check** (live): `kti.layoutAt` 320 / 375 / 768 / 1440 / 1920 clean with the pill filter (`filterSizes` none; 768 the
  footer as before). By hand at 1440: 18 pills, 12 cards a page, all 216px; AI & Digital → 6; the Finance tile → 3 and
  its pill on; "negotiat" → 2; no-match line and reset; hero "stress" → the library; last page 229–232; promo navy.
- Written down: `DESIGN.md` → Changed in review. One-off (this page's look).

**Follow-up 2 (user, 2026-12-16, two marked elements; e79590ca8ee04500 → 26ce2a7ce84ddd34 → 335f5ce8571d8d9a):**
1. *"Fix size for each card. Reduce to 2 line description only."* (the four steps) → one height for all four (`grid-auto-rows:1fr`;
   88px at every width), title and text from the top (card 3's text no longer drops), the text clamped at 2 lines; step 4
   shortened to "30 to 120 minutes, onsite or virtual, anywhere in Mauritius." (was 3 lines). No text is cut at 375 /
   768 / 1440.
2. *"Span to page width. Beautify."* (the area strip) → a **page-width white band** under the hero (no longer a card over
   the photo's foot: the hero's foot 132px → 56px, 32px on phones): a 3px rule on top (turquoise, lagoon, orange), a line
   and a soft shadow under it, a small eyebrow "Browse by topic area", the 17 tiles in centred rows of 9 (6 · 4 · 3) with
   the icons on one line (labels from the top, two lines kept), 60px gradient icon squares in the area colour that lift
   with a soft coloured shadow on hover.
- Fix: on phones "Communication" broke mid-word (the 480px rule's `overflow-wrap:anywhere` in a flex label) → the label a
  block with `overflow-wrap:normal` (`kti.edit`, flushed).
- **Check** (live): `kti.layoutAt` 5 widths clean with the pill filter (768 the footer as before); looked at 1440 and 375.
  Written down: `DESIGN.md` → Changed in review. One-off.

**Follow-up 3 (user, 2026-12-16, the hero copy marked: *"Remove the search bar since the next section has it already"*;
335f5ce8571d8d9a → 9643f8c85fb70c09):** the hero's search field, its suggestion list and the "Try:" row are gone (as
Columbia's Tweaks 1), with their 22 CSS rules and the suggestion script; the two buttons sit 28px under the intro. The
library's own search is the only one. Check (live): 5 widths clean with the pill filter (768 the footer as before); the
Sales tile → 11, the library search → 2, no console errors; looked at 1440. One-off.
