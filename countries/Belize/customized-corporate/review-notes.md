# Review notes: Belize · Customized Corporate Training (page 84936)

## All pages · Tweaks 1, 2026-11-30 (sha 1ad92e0f4cb62c6b → 47ee75914f9fd96f → 0871255ebd68a77f after the map follow-up → e72d41ec900111d6 after the CTA follow-up → 89108ff81c13f36b after the strips follow-up, live)
**The list (user, `/all-pages Belize tweaks`):** change the map, a floating / transparent map, on all pages · the CTA must not be a copy of the hero with a facts strip at its foot; follow the course page CTA (a strip, but not facts) · no arrows in the hero and CTA buttons.
| # | Item | What changed |
|---|---|---|
| 1 | Map | the floating map; `.ct-mapcard` lost its white card, border and shadow |
| 2 | CTA | the navy facts strip (Quick reply · Email us · Across Belize, the same strip as the hero's formats band) became a points strip in darker teal `#022F3E`: Tailored to your goals · Practical learning · Support across Belize · Results that matter, each an amber line icon, title and one line; the 4 tick benefits above the buttons dropped (they are the strip's titles now). The email stays in the enquiry section and the footer |
| 3 | Buttons | arrows removed from the hero and CTA buttons |
| 4 | Map, follow-up ("make the map look better") | three styles shown side by side in the page tab (A reef glow + lit green · B district colours · C teal relief); user picked **B**: each district its own pastel (Orange Walk sand · Corozal peach · Belize sea · Cayo sage · Stann Creek lilac · Toledo mint), white district lines 1.8, a faint turquoise reef glow round the coast and cayes, plus the shadow and raised edge. `map-config.json` → `reef`, `districts`, `style.dists`; new `kti_build` / `map_css` options. Map SVG sha 4bf35ba65715c863 |
| 5 | CTA trust points, follow-up ("find a different way… it looks similar to the facts strip in the Hero section") | three treatments shown side by side on the Customized CTA (A chips under the buttons · B white card over the photo · C one quiet line); user picked **C**: the bottom strip removed, the titles in one line under the buttons with a hairline above and amber dots between (no icons; the short lines dropped); a wrapped row never starts with a dot. U33 rewritten |
| 6 | CTA strips, follow-up ("vary the styles for each web page … not too radically different … keep the same structure as before but the strips at the bottom edge should be a different design") | a centred-layout / inset-card draft was shown and turned down; final: each CTA back to its band + photo + buttons + strip at the bottom edge, the trust line under the buttons removed, and each page its own strip: Lunch Talk ticked chips on the translucent strip · Customized a light band with one spaced-capitals line · course page outlined numbers 01–03 with title and line. U33 rewritten |

Map (all three pages): `map-config.json` → `page.float` (new in `kti_build`): a blurred shadow under the land (6, 18 px, 26% `#0A3442`) and a 5 px raised edge in `#7FA98A`; viewBox 440×496; the SVG on each page = the module output (sha c9f58df45e5e8b25). Learned → `shared/rules/design-rules.md` U32 (no arrows in hero / CTA buttons) and U33 (the CTA is not a copy of the hero; the course CTA is the model); the floating map is a Belize decision (`layout-rules.md` → maps; say "rule" to make every country's map float).

## Tweaks 9, 2026-11-30 (sha 583d395dbb75fc2f → 1ad92e0f4cb62c6b, live)
| # | Tweak | What changed |
|---|---|---|
| 1 | CTA image: "I can discern the image border. Make the fade seamless." | The photo (52% wide, bright sky ~rgb 130,175,200) started where the teal overlay was still ~97%, so its hard left edge showed as a 3-level step. Now the photo carries its own eased mask (see-through at its left edge, solid from 70% of its width) and the overlay eases out in 8 stops (solid to 44%, 12% at the right as before): largest step 0.3 level, photo as strong as before from 80% across. Tablets (full-width faint photo, no inner edge): mask off |

Checks: `kti.report` at 375 · 768 · 1024 · 1440 · 1920, no problems (known: footer logo tinyText 1, ogIsHero false from `?v=`). The pane was hidden, so the fade was checked by numbers (the composite profile), not a screenshot.
Written down: `DESIGN.md` §12 and the Belize builder (this site's look). One-off (say "rule" to make it one): a photo that fades into a flat colour gets its own mask, never an overlay alone over a hard edge.

## Tweaks 8, 2026-11-30 (sha f9a152960d375050, live, unchanged)
| # | Tweak (user) | Done |
|---|---|---|
| 1 | "Regenerate the image for the ct-hero" | The v3 photo (generated 2026-11-28, never uploaded) was checked against the live slot: at 1024–1440 px the slot is about square (499×510 at 1440), so a 16:9 photo at `object-position:60% 40%` shows only **27–82% across**, solid from about 51%; 1920 shows 14–91%, 2560 the full width (4–94% down); 1280 and tablets the whole image with the top 30% fading. A preview of v3 cropped and faded at 1440 cut the right-hand woman in half and the flag, with the front woman in the fade. New prompt **IMG-01 v4** (`…-hero-v4.webp`): the same template scene with the four people **inside 44–80% across**, 0–40% window, 80–100% wall. v2 (85006) stays on the page until v4 is uploaded |

The local `…-hero-v3.webp` stays in `images/` (not tracked by git) until the user says to remove it.
Written down: `shared/rules/image-prompt-rules.md` (check a hero's visible window per width, keep the group in it with a
margin, preview the generated photo cropped before the upload).

## Tweaks 7, 2026-11-27 (sha 2c4b87e890047f1c → f9b4eaae77130615, live)
| # | Tweak (user) | Done |
|---|---|---|
| 1 | Change the hero image (new prompt); make it fade into the solid background | The concave ellipse cut became a soft left fade into the cream page (mask: see-through at the photo's left edge, solid from 44% of its width); stacked (≤960) a top fade over 30% instead of the top curve. A 6cqi wider photo was tried and undone: the H1 box overlapped it at 1440/1920. New prompt **IMG-01 v2** (`…-hero-v2.webp`): the people in 50–84% across, the left half bright and empty so it fades cleanly. Waiting for the image |
| 2 | "Browse Corporate Courses" border = its font colour | `.ct-btn--o` border `#52B5BD` → `var(--n)` (navy, the text colour; the class is used only in the hero) |
| 3 | Change the fit image (new prompt) | New prompt **IMG-02 v2** (`…-fit-v2.webp`): two people (team leader + trainer) chest-up instead of four around a laptop; same slot. Waiting for the image |

Logged-out report: content check clean; layout clean at 320/375/768 and (after undoing the wider photo) at 1024/1440/1920.
Old local files `…-hero.webp` and `…-fit.webp` removed (git keeps them). Photos in 2026-11-27: hero v2 **85006** (featured,
og:image), fit v2 **85005** (sha f9a152960d375050). Old Media 84997 and 84995 deleted 2026-11-28 on the user's word, after
a check that nothing else on the site used them.
Written down: `DESIGN.md` (hero fade and the navy outline). Unsure, kept one-off: "a photo that fades into the page gets
an empty, light side in its prompt" (say "rule" to put it in `shared/rules/image-prompts.md`).

**Follow-up 2026-11-28** (user: "Redo the hero image. It should look similar to the hero image on the template"):
IMG-01 v3 prompt points ChatGPT at `templates/sections/template-1-s01.png` and asks it to recreate that photo (same four
people, clothes, big Belize flag, plants; no whiteboard or writing), with the group placed for the fade (40–86% across,
left third bright window). v2 (85006) stays on the page until v3 is uploaded.

## Stage 4 photos, 2026-11-27 (sha f146ad7d6e958b17 → 2c4b87e890047f1c, Draft)
- Slots measured signed in (draft), prompts in `image-prompts.md` (16:9 · 3:2 · 1:1 · 2:1). The user generated and uploaded
  the 4 images; `check-photos.py` OK.
- **First save went wrong:** the slot list was sent from `shared/tools/.bridge/out/images.json` under the key `images`,
  which the course page's photo session (running at the same time) had just overwritten with its own 11-image list. So
  `kti.finalPhotos` put the course photos into IMG-01…03 (sha 03ed8c9f50db31ba), made 84993 (course hero) featured, and
  set the alt text of course media 84983–84993 to the course list's own alt texts. The course page itself was untouched
  (read-only check: sha 8531dae6ca5b15f8, its 11 photos, none of ours).
- **Fixed** one minute later: this page's list under its own file and key (`bzcustom-images`, file names checked before
  the save) → all 4 swapped, no stand-ins, final lint passed, featured 84997 (sha 2c4b87e890047f1c). Yoast still gave the
  course hero as og:image; setting the featured image again made it re-read (both og:image tags = our hero).
- Final check (signed in, the page is a draft): 200, 1 H1 = title, 10 FAQs closed, form 84933 + reCAPTCHA, only
  contact@knowlesti.sg, meta 133, no stand-ins or placeholders; layout clean at 320/375/768/1440/1920, all images load.
  Two links flagged, both expected: the page's own slug (404 until published) and Forminator's "Edit form" link (shown
  only when signed in).
- Written down: per-job bridge key in `shared/PIPELINE.md` Stage 4 and `check-photos.py`'s hint; `shared/ideas.md` 38.

Signed off: 2026-11-27 (user: "start the next stage", after Tweaks 6; sha f146ad7d6e958b17, Draft)

## Tweaks 6, 2026-11-27 (sha 88783c4c105a4472 → f146ad7d6e958b17, Draft)
| # | Tweak (user) | Done |
|---|---|---|
| 1 | Include the Customized Training link in the footer | Quick Links: Home · Corporate Training Courses · Lunch Talks · **Customized Training** · About Us · Contact Us, linked to `/customized-corporate-training-in-belize/` (`site_footer(..., customized=…)`, slug from `DOMAIN.md`). It is a 404 until the page is published (the report lists it); publishing fixes it |

Report on the preview clean at 320/375/768/1440/1920.

## Tweaks 5, 2026-11-27 (sha 18f3126efa5b1d3b → 88783c4c105a4472, Draft)
Same session (made in `build-page.py`, saved whole with the bridge key `bzcustom`). Report on the preview clean at
320/375/768/1440/1920.

| # | Tweak (user) | Done |
|---|---|---|
| 1 | Hero strip: another palette; closer to the two buttons | three palettes rendered side by side (navy · teal · white); the user picked **deep navy** for both strips. The hero's height now follows its content (min 440–500px, less padding under the buttons): the strip starts 34px under them at 1440 (was about 90) |
| 2 | Map: heading and intro back on top, the map right, the multi-site card left | heading on top; left the options card with, under it, the count + district table in its own card (moved out of the map card so the two columns end level, 632px each at 1440); right the map card (map 511px wide) |
| 3 | CTA strip: redo the colour | deep navy, the same as the hero strip (user's pick) |

Written down: `DESIGN.md` (fact strip, sections 1, 2, 9, 12) · `DOMAIN.md` (sha). One-off: the district table moved
under the options card (my call, to balance the columns; say if you want it back under the map).

## Tweaks 4, 2026-11-27 (sha 6a9cd1674bdc1e61 → 18f3126efa5b1d3b, Draft)
Same session (made in `build-page.py`, saved whole). The browser had been signed out of the site (its cookies and storage
cleared); the user signed in again and the save went through. Report on the preview clean at 320/375/768/1440/1920.

| # | Tweak (user) | Done |
|---|---|---|
| 1 | Enquiry: no frosted card, keep the text | the panel's background, border, blur, shadow and padding are gone; the text sits on the photo's teal wash, centred beside the form card |
| 2 | Map: bigger map, smaller side card | map card left at 1.3 : 1 (map 500px wide at 1440, was 400); heading and intro moved right, above a compact options card (40px tiles, smaller text); phones: heading, options, then the map |
| 3 | CTA strip: another colour | warm sand `#FBEBC8` (was the hero's mint), sand dividers; icons and text unchanged |

Written down: `DESIGN.md` (sections 4, 9, 12, fact strip) · `DOMAIN.md` (sha) · `shared/ideas.md` 35 (bridge keys).

## Tweaks 3, 2026-11-27 (sha 7c8cb11350c633c4 → 6a9cd1674bdc1e61, Draft)
Same session as Tweaks 2 (user: "Do it here"); made in `build-page.py` and saved whole (`kti.put`, expectSha). Report on
the preview clean at 320/375/768/1440/1920 (known items only).

| # | Tweak (user) | Done |
|---|---|---|
| 1 | Enquiry: the side card as tall as the form, even if details go | the panel stretches to the form card (867 = 867 px at 1440, was 535); nothing removed: its 3 points spread down the middle between hairlines, the email line at the foot |
| 2 | Map: "9 locations across 5 districts" below the map cluttered | a stat line (9 LOCATIONS · 5 DISTRICTS, numbers in coral serif) and a hairline table: district left, its towns right-aligned, one row each |
| 3 | CTA strip: full width, three facts even, at the bottom close to the buttons, no space below | the strip is the section's full-width foot band (mint, as the hero's), three equal columns with centred facts, 40px under the buttons, the section ends with it |
| 4 | Topics: no "Explore →" label, just the arrow button; less bland text | round arrow button in the card's tone (fills on hover); title left with a new short line under it (e.g. Leadership: "Lead people, decisions and change"; See all: "1,500+ courses on our course hub") |

Written down: `DESIGN.md` (sections 4, 8, 9, 12, fact strip) · `DOMAIN.md` (sha). One-off: the topic lines are new
copy (a gap filler, no proof).

## Tweaks 2, 2026-11-27 (sha c70ca88f9f15cdb4 → 7c8cb11350c633c4, Draft)
The saved page still equalled the builder's output, so the round was made in `build-page.py` and saved whole (`kti.put`,
expectSha). Report on the preview clean at 320/375/768/1440/1920 (known: the footer logo's small line, the logged-in-only
Forminator edit link).

| # | Tweak (user) | Done |
|---|---|---|
| 1 | Hero facts strip too light; remove the glow on the icons | band `#CFE8E3` (was `#E6F5F2`→`#EEF8F5`) with darker hairlines above and below; white icon tiles flat, no shadow |
| 2 | Why customized training: not the layout or the effects | the template's layout: heading + intro, a row of 4 flat pastel statement cards, a row of 3 white promise cards with the template's solid icons (doc, clock, chat). No board, bubbles, stagger, gradients or shadows |
| 3 | Program options: redesign the 3 cards, no second icon in the description | each card: a head tinted in its tone (number circle, tag, title) over a white body with the description; the icons beside the descriptions are gone |
| 4 | Who it's for: grid empty, bleak, not aligned | one white panel, 2 × 3 cells with hairlines, each icon tile + title + line centred in its cell, every cell the same height, beside the photo (40%) |
| 5 | How it works: redesign | four white step cards: big numeral in the step's tone + icon tile over a tinted rule, title, line (aligned across cards); chevrons between the cards. The circles-on-a-line are gone |
| 6 | Training topics: no checklist; button card → a card band; better course cards | goals checklist removed; "Request a Customized Training Plan" in a card band (as in Program options); cards with a tinted art area filled by a 64px icon, centred title, "Explore →" |
| 7 | Map section: backdrop too distracting, layout weird | backdrop BG-01 removed (slot dropped from the Photos list); heading on top, then the map card (map; count + districts at its foot) beside one card of the 4 planning options, same height |
| 8 | CTA strip too small; like the hero strip, closer to the buttons | the hero's fact strip as a mint panel right under the buttons: Quick reply · Email us · Across Belize (icon tile + title + line, same sizes as the hero's) |
| 9 | Typography closer to the templates | ten serifs rendered beside the template's H1/H2: **Merriweather** 700 (optical size 72) for headings; body **Source Sans 3** (the template's narrow sans), `font-size-adjust` keeps the sizes. Fraunces and Inter no longer loaded |

Written down: `DESIGN.md` (fonts, motifs, sections 2, 3, 5–9, 12) · `section-map.md` (Photos: 4, IMG-04 dropped) ·
`DOMAIN.md` (sha) · `shared/ideas.md` 35 (the bridge port when a parallel session holds 8765). One-off (say "rule" to make
it one): no backdrop photo behind a content section; choose a page's fonts by rendering candidates beside the template's
headline; a CTA's contact strip uses the hero strip's look, right under the buttons.

## Tweaks 1, 2026-11-27 (sha a3651850544e319d → c70ca88f9f15cdb4, Draft)
The saved page still equalled the builder's output, so the round was made in `build-page.py` and saved whole (`kti.put`,
expectSha); the builder = the page again. Report on the preview clean at 320/375/768/1440/1920.

| # | Tweak (user) | Done |
|---|---|---|
| 1 | Hero and strip closer to the template; image shape; typography; no handwritten tagline; second button border | "the second template" read as template-1 (the only one with a hero and strip). Photo's left edge now concave (the panel's big ellipse cuts into it, as in the mock-up); headings Fraunces 700 page-wide (H1 3 lines, like the mock-up); Caveat tagline removed; outlined button border aqua `#52B5BD` (sampled from the mock-up) |
| 2 | Strip: same height; new icons | 5 facts as icon tile + one title line + one short line, no wrapping (3+2 below a 1060px column); new duotone icons (office, live screen, overlap circles, books, sliders); texts shortened: at your workplace · in person + online · to run or customize |
| 3 | "Start with what you see at work" redesign | heading + 3 promises in one white card (left); a "Sound familiar?" board with the 4 examples as staggered pastel speech bubbles (right). Content kept; the board label is new |
| 4 | Enquiry: image-led, template image, clear boundary, form untouched | new slot **BG-02** (the template's beach and pier, Stage 4 photo; stand-in 84401 for now) full bleed under a deep-teal wash; glass text panel; the form card and form 84933 unchanged. Dark and photographic between two pale sections |
| 5 | Fit: image card aligned | photo card moved inside the content column, rounded, same gap as the cards, exactly as tall as the grid (U13) |
| 6 | Topics: polished cards, better SVG icons | white cards: duotone icon tile, title, "Explore →" (hover bar in the tone); new icons (summit flag, two bubbles, two people, headset, growth, target, heart); See all in the same style (it was a navy card: U25) |
| 7 | Cards, checklist and button connected | goals card under the tiles: the 8 ticks in 2 columns + a white panel holding the coral "Request a Customized Training Plan" button (new line: "One plan for several goals…") |
| 8 | "Planning for several teams or sites?" redesign | heading, "9 locations across 5 districts" and the district list left, the map in a white card right; the 4 delivery options as a row of icon cards below |
| 9 | "What clients say" redesign | warm sand band; reviews link beside the heading; white cards with a coloured quote badge, Fraunces quotes, logo plate + name |
| 10 | Three genuine quotes of similar length | Alexandra Hospital (104 characters) · Global PSA Singapore (114) · Eu Yan Sang (118), word for word from the reviews page; records in `section-map.md` §10 |
| 11 | CTA: bottom strip; compact checklist within the buttons' width | benefits shortened to Tailored to your goals · Practical learning · Support across Belize · Results that matter, in a box as wide as the two buttons; darker strip at the foot: reply within 1 working day · contact@knowlesti.sg · in-house and live online across Belize |

Written down: `DESIGN.md` (fonts, icon set, sections 1–4, 6, 8–10, 12) · `section-map.md` (Photos 5: BG-02; §4; §10) ·
`shared/rules/content-rules.md` (reviews of similar length, a rule) · one-off (say "rule" to make it one): no handwritten
line where the template has none; a CTA checklist no wider than its buttons.
Checks: the H1's box first overlapped the photo's box at 1440/1920 (masked, but flagged): the photo now starts after the H1
(`--split` follows the H1 size). Known, not from this round: the footer logo's 11px line (tinyText 1), the logged-in-only
Forminator edit link (404 for the checker).

## Stage 2 build, 2026-11-26 (sha a3651850544e319d, Draft)
Each section against its mock-up slice (`templates/sections/`). Stand-in photos everywhere (Stage 4 replaces them).

| # | Section | Verdict | Note |
|---|---|---|---|
| 1 | Hero | matches | cream panel, navy serif H1, coral + outlined buttons, photo with a curved edge; Caveat tagline under the buttons (the mock-up has it on the whiteboard in the photo) |
| 2 | Formats | matches | pale-sea strip, five coloured icons (fifth fact added, checklist 2) |
| 3 | Why | differs on purpose | the four pastel cards hold manager-voice example problems and the three white cards the checklist's promises (section map corrections) |
| 4 | Enquiry | differs on purpose | the beach photo became the solid deep-teal panel (reference layout, decision 7); our form 84933, not the mock-up's fields |
| 5 | Approach | matches | number circles navy/amber/coral, coloured tags, tinted icon circles; card band "Not sure which fits?" added (D8) |
| 6 | Fit | differs on purpose | six fit elements instead of six audiences (checklist 6); photo bleeds to the page edge, 3×2 cards (2×3 at the 1095 px column of a 1440 window) |
| 7 | Journey | matches | four circles on one teal → amber → coral → navy line; the checklist's steps |
| 8 | Topics | differs on purpose | SVG icon tiles instead of photos, only real pages / hub tabs (no Project Management, Wellness, Belize-Specific tiles); tick list moves under the tiles below a 1150 px column |
| 9 | Locations | matches | text · country map (9 cities, 5 districts) · white tick card; sea backdrop slot BG-01 (section map IMG-04) faint behind |
| 10 | Testimonials | differs on purpose | three real reviews (Singapore clients) with logos, no stars, no invented teams |
| 11 | FAQ | differs on purpose | exactly 10 from the checklist topics, two columns of 5 |
| 12 | CTA | differs on purpose | deep-teal band with the photo fading in from the right; no handwritten tagline here (U21: hero only; it would also sit by the photo) |
| — | Footer | differs on purpose | global KTI footer in teal (the mock-up's own footer dropped) |

Needs fix: none known. Open for the user's review: everything above (Stage 3 tweak list).
