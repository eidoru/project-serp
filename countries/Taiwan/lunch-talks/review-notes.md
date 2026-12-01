# Review notes · Taiwan · Lunch Talks

Signed off: 2026-12-01 (user: "signed off. Immediately push this to the live page.") · pushed to the live page 80126 the same day (sha 0fc363d3444333a4); the draft test page 82726 holds the same HTML.

Special run: the live page 80126's words, the 5 Taiwan mock-ups' look, saved to the **draft test page 82726**
(`DOMAIN.md` → Lunch Talks → Test draft page). 80126 is untouched (sha 3de81f30887b1a10).

## Stage 2 · Build (2026-12-01)
First save 82726 sha f6536541392398c2 (`kti.create`), options + SEO by the editor, then one fix save → **3637b64aa6b361bd**
(phones: hero chips hidden ≤899px as DESIGN.md says "desktop only"; the timeline's durations placed beside the icon;
the "Step 01–05" labels 11.5 → 12px). `kti.report` (preview, signed in) clean at 320 / 375 / 768 / 1440 / 1920.

Compared with the slices in `templates/sections/` (1440px, small screenshots):

| # | Section | Slice | Verdict |
|---|---|---|---|
| 1 | Hero | T1-s01 | **matches**: spaced label, Outfit H1 with "Taiwan" in teal, the 3-phrase tagline, red + navy-outline buttons, rounded photo right with 4 floating chips, sea facts strip. **Differs on purpose:** label "Lunch Talk" (U23), the checklist's 5 facts (live), the live description |
| 2 | About | T1-s02 | **matches**: H2 + definition left, the 3 worry → reframe rows right, *Commonly known as* pills. **Differs on purpose:** live heading and words; the 3 cards × 4 points added below (checklist); the drawn skyline dropped (U22) |
| 3 | Framework | T1-s03/s04 | **matches**: 10 white cards 5×2, number top-left, big coloured icon, title, line. **Differs on purpose:** the live 10 ways (Q4 default); scenery strip dropped (U22) |
| 4 | Session formats | T2-s01 | **matches**: timeline rows with ringed dots, round icon tiles, "Most popular" on 60, the flow strip below, handwritten line. **Differs on purpose:** 5 durations (live) instead of the minute-by-minute agenda; notebook photo dropped (words on it) |
| 5 | Who should attend | T2-s02 | **matches**: 5 cards in a row. **Differs on purpose:** illustrated avatars → round tinted icons (U22); live roles; the live closing line |
| 6 | Workplace | T2-s03 | **matches**: photo left as tall as the 6 cards (U13), round icon tiles. **Differs on purpose:** 3×2 → 2×3 below 1100px column width; band → §8 added (live, D8) |
| 7 | Delivery | T3-s01 | **matches**: 3 tinted cards (teal, purple, amber), round icon, "Best when" foot row. **Differs on purpose:** illustrations → icons; the in-progress photo in the header row (checklist); live ticks |
| 8 | Customisation | T3-s01 (lower) | **matches**: 5 white cards with round tinted icons, centred; band → Customized page. **Differs on purpose:** live 5 options; the mock-up's heading "Your Workplace. Your Examples. Your Conversation." is the handwritten line (U21, below) |
| 9 | Locations | T3-s02 | **matches**: map left, 5 region rows with coloured icon tiles, info note. **Differs on purpose:** the country's one floating map (rule 9) with its 5 regions / 17 places; drawn skylines → pin tiles (U22); the live "several teams or sites" list |
| 10 | Top 6 | T4 (top) | **matches**: 3×2 cards, tinted wave header, icon disc, round arrow; band → hub. **Differs on purpose:** no photos (Q5: icon headers); Effective Communication → Communication Strategies, AI at Work → Digital Citizenship (the site's talks) |
| 11 | CTA | T4 (bottom) | **matches**: deep teal, photo right with a long fade (U27), red + white-outline buttons, handwritten line on the teal side (not over the photo, U21) |
| 12 | FAQ | T4 (middle) | **matches**: two numbered columns, chevrons, all closed. **Differs on purpose:** the live 10 (mock-up 20) |
| 13 | Get in touch | T5-s01/s02 | **matches**: white form card left, 3 tinted promise cards right, "Get in touch directly" rows. **Differs on purpose:** our form 82724 (rule 8); the mock-up's phone, enquiry@ email and website removed (rule 7, Honesty); the live help panel kept as "How we can help"; the contact panel's handwritten line dropped (U21: §11 → §13 is only one section apart) |
| — | Footer | T5-s03 | the global footer; the "People / Skills / Opportunities / Taiwan" strip kept once above it (DESIGN.md motif 7) |

**Needs fix:** none found. Handwritten lines: §4, §8, §11 (U21).

**Open for the review (defaults used, say if not):**
- The 3 promises in §13 are new words: Quick Response "We reply within 1 working day." · No Obligation "Ask your questions
  and get options before you decide." · Tailored Recommendation "A format, length and focus matched to your team."
- Band lines written for D8: §8 "We also design customised corporate training for teams across Taiwan." · §10 "Browse
  every Lunch Talk we run in Taiwan." · the Digital Citizenship card line "Work safely, respectfully and responsibly online."
- U31 font match not measured: Outfit as DESIGN.md chose (Q8 default).

## Round 1 · Tweaks 1 (2026-12-01)
The user's list (14 items) and what changed, all on the draft test page 82726 (80126 untouched):
1. Remove the little cards around the hero image → the 4 chips are gone.
2. Hero image to section height + seamless blur → the photo fills the hero's right 52 % top to bottom, faded (U27) and
   blurred (backdrop blur, strongest at its left edge) into the cream; the copy keeps to the left 47 % (no heading over it).
3. Facts strip closer to the buttons, new solid colour → 28px under the buttons, inside the column, deep teal `d` with
   gold icons (was pale teal, like §2's band).
4. Redesign *What is this Lunch Talk about?* → the worries as a conversation (tinted worry bubble, deep-teal reframe
   bubble) in one white panel; the 3 lists in one 3-column panel with coloured top lines.
5. Redesign *Flexible agenda* → 5 duration cards with a big number head, 60 minutes in deep teal with a red head and
   "Most popular"; the learning flow as a numbered stepper.
6. Redesign *Who should attend* → heading + a deep-teal reassurance card left, 5 role rows with coloured left edges right.
7. Redesign *Workplace application* → photo left as tall as one white panel of the 6 situations in 2 columns (U13).
8. Redesign *Delivery options* → 3 cards with solid coloured heads (teal, purple, amber), white body, tinted "Best when".
9. Redesign *Customisation* → heading, note and handwritten line left; 5 tiles with coloured top edges right.
10. Redesign *Where we can deliver* → region legend panel left (pin tiles in the map's colours), the map right, a
    deep-teal "Planning for several teams or sites?" panel below.
11. Top 6 cards blended with the background; use the live page's SVG palette → white cards with the live page 80126's
    art style and palette (`#2b5cb8` · `#24203f` · `#174a85` · `#6a9fd8` on `#eef4fb`; Communication Strategies and
    Emotional Intelligence are its own drawings, the other 4 drawn the same way), blue round arrows.
12. CTA trust strip, no handwritten tagline, based on the live web → 3 points along the CTA's bottom edge, built like
    the live course page's `.nx3` and Customized page's `.ben4` strips (the live Lunch Talk's CTA has none). Words new:
    *Practical from the first session* · *Built around your team* · *Delivered across Taiwan*.
13. Get in touch: aside as tall as the form, with the live page's aside image → the 3 promises moved to a strip above;
    the aside is the live page's deep card (How we can help, email, website) with its Kaohsiung photo (82685, new slot
    IMG-05) filling the foot; aside = form height (774px at 1440).
14. Remove "People / Skills / Opportunities / Taiwan" → removed.

Saves: the page was still byte-identical to the builder (sha 3637b64aa6b361bd), so the rebuilt page was saved whole with
the sha check (→ 29b7dca2640eb6f6 → 0e429dc74a6a8757), then `kti.edit` fixes (facts strip spacing → 1632eb6fb10e95be;
hero copy clear of the photo → 1ca95d2917d59da1). From now on the site is the only copy: later rounds are `kti.edit`.

Written down: `DESIGN.md` (motifs 2, 3, 5, 7, 8, the handwritten lines and every † section row): this product's look on
this site. One-off (say "rule" to make it a rule for every page): *a strip or panel next to a band never shares its
colour* (item 3). Item 13's aside height was already rule U28 (my Stage 2 build missed it).

## Round 2 · Tweaks 2 (2026-12-01)
1. *Commonly known as*, a better display → a full-width white bar under §2's top row: a teal tag icon + "Commonly known
   as", then the 5 names as chips, each tinted in its own colour (was small pale pills under the definition).
2. Fix the most popular card → every duration head is now the same height (92px); "Most popular" is a red badge pinned
   top-right of the head (it used to wrap to a second line and push the head taller); the 60-minute card keeps a white
   body with a deep-teal head and a deep-teal 2px ring (was all deep teal with a red head).
3. Redesign the reassurance card, aligned with the bottom of the role rows → a peach card with an amber icon tile, its
   first sentence as the heading ("You do not need to be naturally outgoing."), the rest as text (live words, split);
   its bottom edge = the last row's bottom edge (4033 = 4033 at 1440).
4. Customisation: no handwritten line; the closing note removed (the intro already says it) → heading left, 5 tiles
   right, band below. Handwritten lines now only in §4.
5. "Dots mark the places where we deliver" removed.
6. "Onsite delivery is subject to dates…" → a footnote inside the deep-teal planning panel, under its list.
7. Trust strip too tall → 165px → 83px at 1440: the strip's list also carried `lt-wrap`, so it picked up the CTA's
   60/48px wrap padding (scoped to the CTA's own wrap now); smaller icons and type.

Saves: the page was still identical to the builder (sha 1ca95d2917d59da1), so the rebuilt page was saved whole with the
sha check → a21138b6712aae5e; then one `kti.edit` (trust padding) → 49c8a95fdd79bbfa. Written down: `DESIGN.md` (rows
2, 4, 5, 8, 9, 11, the handwritten lines, motif 6). Item 7 was my own CSS mistake: one-off.

## Round 3 · Tweaks 3 (2026-12-01)
1. *Commonly known as* (the chip bar was not liked) → back in the left column under the definition, as a quiet list:
   a spaced teal label with a hairline, then the 5 names in 2 columns, each with a small teal dot (1 column on phones).
2. Duration notes to two lines so the cards align → shortened: 60 "Our most popular, balanced format." · 90 "Ideal for
   building lasting confidence." · and, so every note fits 2 lines at 1440, 30 "Ideal for quick team briefings." ·
   45 "Great for shared understanding." Each note box is 2 lines tall (3 in 1000–1079px columns, where the text needs
   it), so the hairlines line up (the 60 card's sits 1px lower: its 2px ring).
3. Session Length and Interaction placement → out of the tile grid: its own card under §8's heading (bottom aligned with
   the tiles), the 5 lengths as an even row of chips (30 · 45 · 60 · 90 · 120 min); the other 4 options 2×2 right. Its
   line now reads "Choose the length that suits your team, with practical, interactive exercises…" (the chips carry
   the numbers).
4. A shorter map so the planning panel sits closer to the legend → map max width 560 → 440px (603 → 504px tall); the
   legend column now sets the row height at every width; panel 22px under the legend (was 28px, or more where the map
   was the taller column).

Saves: rebuilt page saved whole with the sha check (49c8a95fdd79bbfa → 74c59dfce8f245b4), then 2 `kti.edit` rounds
(notes, chips → a496c0c9eeb24e8e; first note, 3-line range → bcb136b714015308). Report clean at 5 widths. Written down:
`DESIGN.md` rows 2, 4, 8, 9 and motif 6 (this page's look). Nothing for every product.

## Round 4 · Tweaks 4 (2026-12-01)
1. *Commonly known as*, still not liked → the worry → reframe chat is removed (user: "remove the chat section and have it
   replaced") and the names take its place on the right: one white panel, a teal tag + spaced label, then the 5 names as
   rows, each with a solid round icon (star, sprout, network, users, handshake in teal, purple, red, amber, blue) and
   hairlines between. The left column is the H2 and definition only. The mock-up's 3 reframes are no longer on the page.
2. Team Size looked different from the other fields → it is a select2 dropdown: its box kept a 121px inline width and
   none of the input styling. Now 100% wide, 44px tall, the same border, radius, background, 15px text and grey
   placeholder as the inputs (measured equal: 258 × 44 at 1440), teal focus ring, the arrow inside the right edge.

Saves: rebuilt page saved whole with the sha check (bcb136b714015308 → 0fc363d3444333a4). Report clean at 5 widths.
Written down: `DESIGN.md` (row 2, motifs 3 and 6). Item 2 was my build missing the select2 rule of
`shared/rules/forms.md` (one-off); idea #42 in `shared/ideas.md`: a shared form-CSS helper in the starter.

## Done (2026-12-01)
No photo stage (user, 2026-12-01: "Since this is a special run, no need to include the photo stage. I approve of all the
photos currently in the live web"): the 5 photos on 80126 are final as they are. Then (user: "Yes, add alt text") one
`kti.edit` on 80126 gave each photo the old live page's alt text and marked it final (`data-standin` → `data-media`) →
sha 0e52c14739cc39da; the Media Library already held the same alt texts (checked, nothing changed there):
- IMG-01 82704 · Four colleagues smiling and talking over coffee at a networking event in a bright Taipei venue, with Taipei 101 through the window
- IMG-02 82705 · Two colleagues shaking hands and smiling over coffee at a networking event in a Taipei office
- IMG-03 82706 · A facilitator leading a lunch talk for colleagues around a table with bento boxes in a Taipei office, with four remote colleagues joining on a wall screen
- IMG-04 82688 · Taipei 101 and the Taipei skyline at dusk, with the city lights coming on
- IMG-05 82685 · The Love River in Kaohsiung with bridges and modern buildings on a bright day

## After done (2026-12-01)
- Team Size chevron (user: "Fix the position of the chevron"): Forminator's arrow box is a fixed 38px wide and my rule
  put it 12px from the right, so the 12px chevron sat ~32px in. The arrow box now fills the field's last 42px at full
  height and centres the chevron: 16px from the right edge, vertically centred, at 1440 and 375. `kti.edit` on 80126
  → sha 4acbfec723e4948b (= the builder's output). The draft 82726 is not updated (an older frozen copy).
- SEO re-check on 80126, logged out (2026-12-01): the checklist's SEO items all pass (title = H1, 61 chars ≈ 564px;
  keyphrase in title, H1 and meta; meta 131 chars; breadcrumb = H1; og image = hero; every image has alt text).
  The old page's own JSON-LD (EducationEvent without dates, FAQPage) is gone with the rebuild; user: "Leave it out".
