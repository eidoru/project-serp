Signed off: 2026-11-20 (user, "Sign off layout", after tweak round 10; preview `44e60221f65ae60d`)

# Review notes: Pakistan · 21st Century Skills in the Workplace (page 83811)

Checked on the preview at 320 / 375 / 768 / 1440 / 1920 px after every round: no sideways scroll, card rows even,
photos hidden on phones (≤767 px), one H1, form 84425 with its CAPTCHA. Rounds and their rules: `../DESIGN.md`
(Review rounds 1–10); every save: `audit-log.md`.

## Matches
- Content follows `rules/course-checklist.md` and `section-map.md`: 28 sections + footer, 10 modules, 14 sessions with
  6 breaks, 4 prices (SGD), 3 reviews, 10 FAQs, 10 map pins, 11 photo slots, email `contact@knowlesti.sg`.
- Look follows the templates' palette, type and card language (`../DESIGN.md`).

## Differs on purpose (user's tweaks, 2026-11-20)
- Hero: facts strip in 4 equal parts with solid icons on tinted tiles; no floating card or side words.
- Glance landmark panel, "Practical skills" card and "Skills people better Pakistan" removed.
- Real impact as three aligned columns (before → bridge → after); framework steps with solid multicolour icons on white.
- Agenda rebuilt: summary bar, two day cards sharing rows (subgrid), slim break rows.
- Skills in practice: framed photo with a count chip, colour-block tiles.
- Section backgrounds rotate (white · sage · sand · mint · sky) with one or two light decorations each; fade-up on scroll.
- Pricing titles on one line ("Lunch Talk", "per 1-hour session"); prices emphasised.
- Locations: map off the card, deeper province colours, city chips.
- CTA after the Nigeria course page, one kicker line "Invest in Pakistan".
- Get in touch in two columns (heading, promise card, contact tiles, sign-off | form); no character counter on the form.
- Waving-flag experiment built and removed.

## Needs fix
- None in the layout. Open: the 11 photos are stand-ins (Step 4 prompts → Step 5 final images, alt text, SEO).

## Tweaks 1 (user, 2026-11-26) · live, sha `8711b31cf079edb0`
1. **Audience:** the class-size card sits fully under the photo (16 px gap, no overlap, full column width), its foot
   level with the green "You may also consider…" card; the card keeps its own height and the photo (object-fit cover)
   takes the rest: 368 px tall at 1024–1920 (was 4:3, ~300 px, overlapped by 70 px).
2. **Continued learning:** the kit panel sets the row height (normal 24 px under "Certificate of completion"); the photo
   now matches it exactly, top and bottom (477 px at 1440; was up to 540 px with ~64 px empty in the panel at 1920).
   The offset gold frame stays (shadow only, no extra space).
3. **Reviews:** course titles and dates removed from all 3 cards: logo, quote, company only; cards 320 → 275 px at
   1440, rows still shared (subgrid). Sources kept here: FrieslandCampina = Critical Thinking Course, January 05, 2021 ·
   Mitsubishi Elevator = Business Etiquette Course, August 4, 2021 · School of the Arts Singapore = Being an Effective
   Middle Manager, July 07, 2021.
4. **Rule:** `shared/rules/content-rules.md` → Testimonial card format (every product, going forward).
5. **Map (Pakistan only,** user follow-up 2026-11-26: "Apply this change only to Pakistan … Undo the rule": the shared
   map rule written in this round was taken back out of `shared/rules/`; the Pakistan pages being updated use it)**:** the Customized page's map is now Pakistan's one map (`../../map/map-config.json` → `page`, drawn by
   `kti_build.country_map`, colours in `page.style`): pale green land, white province lines, 7 amber pins (Lahore,
   Faisalabad, Multan, Karachi, Islamabad, Peshawar, Quetta) with haloed labels; no drop shadow. Region rows follow the
   Customized grouping (Punjab · Sindh · Islamabad Capital Territory · Khyber Pakhtunkhwa · Balochistan); chips "7 cities";
   legend dot amber; FAQ "where" answer names the same 7 cities. Was 10 teal dots on deep province fills (round 5).
Checked live (logged out) at 320 / 375 / 768 / 1440 / 1920: no side scroll, rows even, 7 pins, 3 reviews, form 84425.
6. **Follow-up (user):** the *Course at a glance* band has **two buttons, not three**: "See agenda" removed (the
   curriculum band already leads to the agenda), "See curriculum" + gold "Request training" kept; its line now reads
   "See the ten modules, or ask us about your team." Live, sha `25e6201684ce33b8`, clean at 5 widths.

## Review rounds 1–10 (history, moved from `DESIGN.md` on 2026-11-21)
`DESIGN.md` → *Current look* holds the result. Paths below are as they were on 2026-11-20.

### Review round 1 (user, 2026-11-20) — holds for every course page on this domain
1. Hero: **no floating "Practical skills" card** and **no vertical side words on the hero photo**.
2. Hero facts strip spans the **full page width** (not the 1200px column).
3. Course at a glance: **no decorative landmark panel**; heading + answer beside the 3 facts.
4. Real impact: three distinct cards (Before / Skills / After) with coloured heads and numbered rows, joined by round gold arrow badges; the skills card is the dark one.
5. Framework: a **timeline path** (round icon nodes on a dashed gold line, Foundation → Result), not boxed cards.
6. Cards in a 2-column grid share their rows (subgrid): icon, title and text start on the same line in every card.
7. Audience: photo with an overlapping **class-size range card** (1 → 25), "Ideal for" as role tiles, the goals as a tinted checklist.
8. Agenda: two **day timelines** (time · dot · session; modules as cards with "Module 0n"; breaks as sand rows), with a summary chip row.
9. Related courses: equal cards (subgrid rows: illustration · title · tagline · footer).
10. CTA: the city photo as the **full-bleed background** (no colour overlay), a solid teal content card, and the 3 points in a white strip.
11. The seven photo + content sections each get **their own layout** (no two alike): scenarios = case-file rows + tall photo · why choose = arch photo + editorial numbered list · assessment = intro beside photo + horizontal stepper · adapting = photo bleeding to the section edge · formats = photo in the centre, two cards each side · resources = framed photo + "kit" panel · evidence = wide city banner with a proof bar overlapping it.

### Review round 2 (user, 2026-11-20)
1. Hero facts strip: **four equal parts** (same padding, content centred in each).
2. Real impact: the three cards **top-aligned and equal height** (shared header row, no raised middle card).
3. Framework timeline: icon nodes on a **white background** (teal icon, gold ring).
4. Pricing: the **price is the hero of each card** (big number in the format colour, in a white price box under the title).
5. Reviews: quotes of **similar length** (trim a long review with an ellipsis, word for word, so the three cards balance).
6. Locations: map in its own card (province tints, haloed pins, city/region count, legend); delivery modes and a region list with city chips beside it.
7. CTA (redesign 2): centred on the dark teal band (eyebrow, heading, intro, two buttons, three points with gold icons), and the city photo as a **panoramic "horizon" across the bottom edge** with an arched top. Rejected: the split photo with a faded edge, and the full-bleed photo behind a card.

### Review round 3 (user, 2026-11-20)
1. Framework timeline: **solid (filled) icons, one colour per node** (teal, gold, blue, plum, terracotta) on white nodes ringed in the same colour.
2. Agenda (redo): two clean day cards; each row = time (start over end) | session, even 16px/22px padding and a hairline between rows; modules carry a small gold "Module 0n" label; breaks are slim sand rows; a 4-stat summary bar above. No timeline dots, no boxes inside rows.
3. Locations: the **map sits directly on the section** (no card), larger, with the count chips above and the legend below; delivery modes and region rows use icon tiles with even padding.
4. CTA (redesign 3): back to the round-1 layout (city photo full-bleed behind, no overlay, solid teal card on the left) but polished: one sleek card holding the eyebrow, heading, intro, two buttons and the three points; no separate white strip.

### Review round 4 (user, 2026-11-20)
1. Agenda: space between the summary bar and the day cards; **both day cards the same height with rows aligned across them** (subgrid), so a wrapped session name never makes one card taller.
2. Margins on lists: the theme reset `.ctc-page ul/ol{margin:0;padding:0}` beats single-class rules, so every margin/padding on a `ul`/`ol` class is written as `.ctc-page .ctc-x` (the builder does this automatically).
3. "Bland while scrolling" → depth and motion: section content fades up as it scrolls into view (JS adds it, so nothing hides without JS; off for reduced motion), the country name in H2s is an accent word, and sage sections carry a faint 8-point star (Islamic geometric) ornament at their edge, as in the templates.
4. **CTA follows the Nigeria course page** (user, 2026-11-20, https://nigeria.knowlesti.com/21st-century-skills-in-the-workplace-training-course-in-nigeria/): the city photo full-bleed with a **teal gradient wash from left (solid) to right (light)**, and the text straight on it (no card): two-line kicker "Invest in People / Invest in Pakistan" with a rule, heading, lead, gold + outlined buttons, three compact icon rows. The user's instruction overrides design rule U16 (no colour overlays) for this section only.

### Review round 5 (user, 2026-11-20)
1. Map: the land and provinces must **stand out from the section** (deeper province greens, dark teal outline, on a white section).
2. Pricing: card titles fit on one line: "Lunch Talk" as the title, the hour in its unit line ("per 1-hour session").
3. **Section background rotation** (no two neighbours alike, and not just white/sage): white · sage `#eef3ef` · sand `#f8f3e9` · mint `#e7f2ee` · sky `#ecf2f7`, each tinted section with **one light decoration**: 8-point star ornament, mountain line-art ridge, dotted corner grid or soft colour glow. The map in `build-course.py` → `LOOK` sets it per section.

### Review rounds 6–7 (user, 2026-11-20)
1. Forms: **no character counter** (Forminator's "0 / 1000" under Training needs is hidden by page CSS; see
   `rules/forminator-form.md`).
2. The waving-flag experiment in *Why it matters* was built and then removed at the user's request (see below).

### Review round 8 (user, 2026-11-20)
1. Hero facts strip: **solid icons** (calendar, two people, check rosette, map pin) on 48 px tinted tiles in the colour
   rotation (`FILLED` → `f-cal`, `f-users`, `f-badge`, `f-pin`).
2. **Second decoration layer** (`D2` in `build-course.py`, drawn on the section's `::before`, in the corner the first
   decoration doesn't use): gold/teal concentric **ring**, **wave** lines, **plus** cluster, dashed **arc**, and a faded
   **jaali** lattice (8-point star screen motif). On why, outcomes, curriculum, choose, prereq, formats, pricing, faq,
   locations, process, agenda; scaled to 60 % on phones.
3. **Skills in practice**: photo in an offset gold→teal frame with a dot patch and a white chip ("8 everyday work
   settings"); the 8 areas are white tiles with a solid colour icon block, a faint big number, and a colour bar that
   grows on hover; 4 → 2 → 1 columns (icon beside label on phones), all rows equal height.

### Review round 9 (user, 2026-11-20)
1. CTA kicker: **one line only**, "Invest in Pakistan" (not two stacked lines).
2. *(Replaced in round 10.)* Get in touch aside (`ctc-aside2`): a **light white card** instead of the dark teal panel: a teal header band with a
   faint white jaali tile and a gold underline ("Why work with us" + heading); the three promises as a full-height
   **timeline** (solid colour badges teal / gold / blue joined by a dashed line); **email and phone as whole clickable
   tiles** (tinted, solid icon block, small label, value, arrow) pinned to the bottom.

### Review round 10 (user, 2026-11-20)
Get in touch: **no stretched side panel** (too much whitespace). Two columns (`ctc-enq2`): left = section heading and
intro, a natural-height white "Why work with us" card (gold→teal top bar, the three promises as a short timeline with
solid colour badges), email and phone as white clickable tiles, and the handwritten sign-off "Let's Build Stronger
Teams Together"; right = the form card. Both columns end at about the same height. Tablet/phone order: heading → form
→ promises → contact (sign-off hidden).
