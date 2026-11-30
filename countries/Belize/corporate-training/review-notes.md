# Review notes: Belize · Corporate Training Course page (84390)

Signed off: 2026-11-27 (user: "start the next stage", after Tweaks 4 follow-up 4, sha 51449e55391454cc)

## Round 8 · All pages · Tweaks 1 · 2026-11-30 · saved live (sha 4dffd249e404a8eb → b8d406520750d522 → deb786d7af027140 after the map follow-up → df0d45c8f5050a69 after the CTA follow-up → 51f2779a5961fefc after the strips follow-up)
**The list (user, `/all-pages Belize tweaks`):** change the map, a floating / transparent map, on all pages · the CTA must not be a copy of the hero with a facts strip at its foot; follow the course page CTA (a strip, but not facts) · no arrows in the hero and CTA buttons.
| # | Item | What changed |
|---|---|---|
| 1 | Map | the floating map (it had no card already) |
| 2 | CTA | unchanged: it is the model (U33) |
| 3 | Buttons | the arrow removed from "Enquire about this course" in the hero and the CTA |
| 4 | Map, follow-up ("make the map look better") | three styles shown side by side in the page tab (A reef glow + lit green · B district colours · C teal relief); user picked **B**: each district its own pastel (Orange Walk sand · Corozal peach · Belize sea · Cayo sage · Stann Creek lilac · Toledo mint), white district lines 1.8, a faint turquoise reef glow round the coast and cayes, plus the shadow and raised edge. `map-config.json` → `reef`, `districts`, `style.dists`; new `kti_build` / `map_css` options. Map SVG sha 4bf35ba65715c863 |
| 5 | CTA trust points, follow-up ("find a different way… it looks similar to the facts strip in the Hero section") | three treatments shown side by side on the Customized CTA (A chips under the buttons · B white card over the photo · C one quiet line); user picked **C**: the bottom strip removed, the titles in one line under the buttons with a hairline above and amber dots between (no icons; the short lines dropped); a wrapped row never starts with a dot. U33 rewritten |
| 6 | CTA strips, follow-up ("vary the styles for each web page … not too radically different … keep the same structure as before but the strips at the bottom edge should be a different design") | a centred-layout / inset-card draft was shown and turned down; final: each CTA back to its band + photo + buttons + strip at the bottom edge, the trust line under the buttons removed, and each page its own strip: Lunch Talk ticked chips on the translucent strip · Customized a light band with one spaced-capitals line · course page outlined numbers 01–03 with title and line. U33 rewritten |

Map (all three pages): `map-config.json` → `page.float` (new in `kti_build`): a blurred shadow under the land (6, 18 px, 26% `#0A3442`) and a 5 px raised edge in `#7FA98A`; viewBox 440×496; the SVG on each page = the module output (sha c9f58df45e5e8b25). Learned → `shared/rules/design-rules.md` U32 (no arrows in hero / CTA buttons) and U33 (the CTA is not a copy of the hero; the course CTA is the model); the floating map is a Belize decision (`layout-rules.md` → maps; say "rule" to make every country's map float).

## Round 7 · Tweaks 6 · 2026-11-30 · website unchanged (sha 9785d24b983441d0)

**The list (user):** regenerate the images ctc-audience and ctc-assess.

| # | Section | Change |
|---|---|---|
| 1 | Audience | new prompt **IMG-05 v3** (`…-audience-v3.webp`), same slot and safe area. The v2 photo (three colleagues standing in a row) left the mock-up's scene and its people echoed others (the white-shirt man ≈ IMG-07's, curls ≈ IMG-08's facilitator). v3 goes back to the mock-up's photo (T2 §04: one professional, chin on hand with a pen, smiling, laptop at the edge, window) with her own person: a Maya woman in a mustard blouse, hair loose, pearl studs, a blurred colleague's shoulder in front for the library's depth |
| 2 | Assessment | new prompt **IMG-06 v3** (`…-assess-v3.webp`). The v2 photo was flat (no foreground, empty wall over the upper half) and its people looked like others (ponytail woman ≈ IMG-08/09). v3: a tighter, candid progress check across the table corner: an East Indian Belizean facilitator in his fifties (moustache, rimless glasses, charcoal shirt) and a young Creole participant (sage shirt), a blurred monstera leaf in front |

Style header: Woman A now IMG-01 only, and the v3 people appear in no other photo (the 2026-11-30 shared rule). Nothing
saved to the website: the v1 photos (Media 84989 / 84988) stay until the user uploads the v3 files; then the swap is
`kti.finalPhotos` (`check-photos.py --map`). The v2 files stay in `images/` (unprompted, flagged by the checker; also in
git at 40a6994) until the swap. Not changed: IMG-01 and IMG-03 still share Woman B and Man D (final photos).

**Learned:** nothing new: the 2026-11-30 rules (mock-up's photo first, each photo its own people) already cover it.

## Round 6 · Tweaks 5 · 2026-11-27 · saved live (sha 9785d24b983441d0)

**The list (user):** 1. change the image prompts for ctc-audience, ctc-assess, ctc-local · 2. hero facts strip: don't wrap
the description of *Delivered across Belize*, make the heights equal · 3. a line still separates the hero photo from the
solid background: make it seamless.

| # | Section | Change |
|---|---|---|
| 1 | Audience, Assess, Local | new prompts **IMG-05 v2, IMG-06 v2, IMG-07 v2** (`…-audience-v2` / `-assess-v2` / `-local-v2.webp`), same slots and safe areas. Why: the old three repeated the library (Woman A from the hero in 05, the white-guayabera senior in 05 and 07, the box-braids woman from the hero in 07, 07's pier and palapa = the CTA photo; 06 three heads crowded together). Now: 05 three colleagues of different levels standing by a window; 06 a one-to-one feedback moment, two people; 07 a workshop for hotel managers in a resort's open-air meeting room (wood, shutters, garden). Old local files taken out of `images/` (in git). Waiting for the images |
| 2 | Hero facts | titles and lines on one line (`nowrap`); four across only from a 1080 px column (`repeat(4,auto)`), 2×2 from 660 px, one column below (tile 44 px under 420 px). Equal heights everywhere: 64 px (320, 375) · 70 (768, 1024, 1280) · 66 (1440, 1920); the strip at 1440 is 98 px (was 132) |
| 3 | Hero photo | the fade mask is now a smootherstep S-curve in 14 stops (transparent → solid at 56% of the photo), was 6 stops to 46% whose fast first ramp left a grey band at the photo's left edge; compared side by side at 1440 in the page tab |

**Check:** `kti.report` logged out at 320 / 375 / 768 / 1440 / 1920: no layout problems, no heading over a photo; 1 H1,
10 FAQs closed, form 84935 + reCAPTCHA, `ogIsHero`, no bad links (the footer's Customized link works now: that page is
published).

**Learned (written down):** U27 (fades: a kink-free S-curve, not the six stops) and U30 (facts on one line, 4 → 2×2 → 1)
→ `shared/rules/design-rules.md`; the hero row → `DESIGN.md`. Say "one-off" to take either rule back out.

## Stage 4 · Photos · 2026-11-27 · saved live (sha 8531dae6ca5b15f8)

11 photos (`image-prompts.md`, slots measured at 8 widths) uploaded by the user as Media IDs 84983–84993; `kti.finalPhotos`
swapped all 11 (no `todo`), set their Media Library alt text and the featured image (IMG-01, 84993). Final check
(`kti.report`, logged out, 320 / 375 / 768 / 1440 / 1920): no layout problems, no stand-ins or placeholders, `ogIsHero`,
1 H1, 10 FAQs closed, form 84935 + reCAPTCHA, only contact@knowlesti.sg, meta 133. One bad link, expected: the footer's
Customized Training link (404 until the Customized draft is published). Hero and CTA looked at 1440: faces clear of the fade.
The slot list came through the bridge wrapped twice (the Belize Customized session sent through the same `images` key
at the same time); unwrapped in the page and its 11 file names checked against the saved slots.

## Round 5 · Tweaks 4 · 2026-11-27 · saved live (sha 8ad67db908f344d4)

**The list (user):** 1. hero fact strip: the last fact wraps and breaks the alignment · 2. *Course at a Glance* redesigned
entirely: eyebrow and heading say the same, the "In short:" block disliked; the mock-ups as a guide, not a copy · 3.
customisation: the big card blends in (shadow only) · 4. Top 6: white cards on white, shadow only; colour and design as the
"Workplace Connections" (Belize Lunch Talk Top 6) cards: coloured header, icon.

**Saved:** live was the builder's output (cb06f95e), so the builder was changed, previewed in the page tab (DOM only) and
saved whole (`kti.saveHtml`, expectSha) → **8ad67db908f344d4** (= the builder).

| # | Section | Change |
|---|---|---|
| 1 | Hero | facts top-aligned (tile and title on one line, text 4 px down): tiles at 8 px and titles at 12 px in all four facts at 1440 (were titles at 27 / 27 / 18 / 8 px) |
| 2 | Glance | guide T1 §02 (white fact card with icons and dividers) + §03 ("What is the course?" and the five skill tiles): pale-sea section; left the label "Course at a glance" + H2 "What is the 21st Century Skills in the Workplace Training Course?" (the checklist's other heading) + intro and answer as two plain paragraphs; right one white fact sheet: Focus (the five skills as solid colour chips, split from the course facts' focus line), Designed for, Outcomes. Course facts `glance.heading` changed in `section-map.md` |
| 3 | Customisation | the white shadow panel → a pale-sea tray with a teal hairline holding six white option cards (dividers out) |
| 4 | Top 6 | the Lunch Talk's card: tinted header in the card colour with a dot block, solid icon tile on a white ring overlapping the header, title, line, "View courses" with a tinted arrow circle (solid on hover), hairline border; no pill (out since Tweaks 3 follow-up), no ring arc (no arcs on this page) |

**Check:** `kti.report` logged out at 320 / 375 / 768 / 1440 / 1920: no layout problems; 1 H1, 10 FAQs closed, 10 modules,
14 sessions, 6 breaks, 4 prices, 3 reviews, 9 pins, form 84935 + reCAPTCHA. One bad link, expected: the footer's
Customized Training link (404 until the Customized draft 84936 is published).

**Learned (written down):** U29 (a card never stands out by its shadow alone) and U30 (facts strips top-aligned) →
`shared/rules/design-rules.md`; glance label never repeats the heading, no "In short:" → `course-checklist.md` row 2;
this round's look → `DESIGN.md`. Say "one-off" for any that should not be a rule.

### Follow-up 4 · 2026-11-27 · saved live (sha 51449e55391454cc)

**The list (user):** neither Bricolage nor Sora; find more, similar to the template. Matched by measurement (U31): crops of
T1's H1 and T4's H2 + body line beside 30 Google Fonts at the same ink height, ranked by the ink width/height ratio (H2 14.17:
Onest 14.40, Manrope 14.41, Figtree 14.49), then the glyphs: **Onest 700** headings (h1 and h2 800 → 700, a little less
tracking), **Instrument Sans** body (straight y, single-storey g, tall x-height like the mock-up). Hero H1 back on 3 lines.
`kti.report` at 5 widths: no layout problems; footer Customized link 404 (expected).
**Learned:** U31 (fonts matched to the mock-ups by measurement) → `shared/rules/design-rules.md`; a font-match helper → idea 37.

### Follow-up 3 · 2026-11-27 · saved live (sha fda8e437d6fd8869)

**The list (user):** try Sora + DM Sans. Headings Bricolage Grotesque → **Sora** (DM Sans and Caveat kept). The hero H1 now
takes 4 lines at 1440 (3 with Bricolage); buttons still on one row. `kti.report` at 5 widths: no layout problems; counts as
above; footer Customized link 404 (expected). `DESIGN.md` updated.

### Follow-up 2 · 2026-11-27 · saved live (sha 8bd099bcf18b5b55)

**The list (user):** remove the icon beside "You may also consider this course if you want to" · find a different typography.

| # | Section | Change |
|---|---|---|
| 1 | Audience | the goals panel heading is plain text (the coral target tile out) |
| 2 | All | Figtree + Inter → **Bricolage Grotesque** (headings) + **DM Sans** (body); Caveat kept for the handwritten lines. Three pairs compared side by side in the page tab: Sora + DM Sans, Bricolage Grotesque + DM Sans, Lexend + Nunito Sans; Bricolage picked: the most distinct from the Lunch Talk and Customized pages and the narrowest (H1 on 3 lines) |

**Check:** `kti.report` logged out at 5 widths: no layout problems; counts as above; footer Customized link 404 (expected).
**Learned:** `DESIGN.md` only (this page's look).

### Follow-up · 2026-11-27 · saved live (sha 6e3662567bdcce6e)

**The list (user):** the glance card's Focus row is inconsistent (chips vs plain text in the other two) · bring back the
yellow line under every tagline · change the layout of *Who should attend*.

| # | Section | Change |
|---|---|---|
| 1 | Glance | Focus is one plain line like Designed for and Outcomes (the five skill chips out): three rows in one format |
| 2 | All hand lines | the short amber underline back under all 6 handwritten lines (the SVG stroke removed in Tweaks 3 follow-up) |
| 3 | Audience | guide T4 §11: the five "Ideal for" roles as a row of cards (tinted header, centred solid icon tile on a white ring, role name; 3 + 2 centred below 1000 px, one column on phones), then the photo left beside a pale-sea goals panel ("You may also consider…", five white rows with solid icon tiles); photo = panel height (462 px at 1440); the two white boxes out |

**Check:** `kti.report` logged out at 5 widths: no layout problems; the same counts as above; the footer's Customized
Training link still 404 (expected).

**Learned:** this page's look → `DESIGN.md` only (one-offs: say "rule" for the hand-line underline to be the default on
every course page).

## Round 4 · Tweaks 3 · 2026-11-27 · saved live (sha 0a254fc212f0fddc)

**The list (user):** a cleaner, more consistent style · hero eyebrow plain text, no line beside "Essential skills for a
brighter tomorrow" · *Course at a Glance* simpler, no decoration · *Learning Outcomes* cards one design and font colour ·
*Framework* one background · no orange block behind the *Where skills show up* photo, no blue one behind *Scenarios*, no
solid blocks behind the *Why choose*, *Assessment* and *Adapting* photos · *Prerequisites*: three main cards redone without a
primary-colour background · *Who should attend*: the bottom decoration out · everywhere: no decorative line accents on
cards and card bands, no circular arcs, bands that don't fade into white but have one clear treatment · enquiry: the side
card as tall as the form.

**Saved:** live was the builder's output (46f22aad), so the builder was changed, previewed in the page tab (DOM only, the
live form kept) and saved whole (`kti.saveHtml`, expectSha) → **0a254fc212f0fddc** (= the builder).

| # | Section | Change |
|---|---|---|
| 1 | Hero | eyebrow = plain teal letter-spaced text (cap tile and three-colour bar out); the amber line before the subtitle out |
| 2 | Glance | wave band, dot pattern, amber dash and the answer strip's fade out: one white card (hairline border) on cream, flat pale-sea "In short" strip, the 4 + 3 facts with pale icon circles and dividers kept |
| 3 | Outcomes, Learn | solid / pale checkered tiles out: the same white card as every other, solid colour icon tile, navy title, ink text |
| 4 | Framework | the cream half-panel out: all deep teal; the halo ring round the icon circles out |
| 5 | Photos | the offset colour blocks out on every photo (apply, scenarios, choose, assess, local and also formats, resources, evidence, so all photos match) |
| 6 | Prerequisites | white cards (no tint, colour bar or corner circle): solid icon tile + grey label, big navy value, a divider, the line; the note strip white |
| 7 | Audience | the waves at the bottom out; boxes white, list rows pale grey-blue |
| 8 | All cards | one card: white, 1 px hairline, neutral shadow; no 4 px colour bars (cards, feature cards, boxes, side cards, customisation panel, district card), no colour edges (strips, FAQ rows, day timetables), no price foot bands, no review top rule or caption bar; colour lives in the icon tiles, chips and badges |
| 9 | Arcs | the ring patterns (outcomes, curriculum, local, learn, courses, enquire) → stripes, grid or dots, no two neighbours alike |
| 10 | Bands | every card band (curriculum, audience, customisation, learn, courses, pricing discounts) one solid deep-teal band, white text and icon tile, coral + white-outline buttons; no fades |
| 11 | Enquire | from 1000 px the form card sets the row height and the two side cards fill exactly that (size containment, a little tighter spacing): 824 px at 1024, 804 at 1440 / 1920, nothing cut off; 560–999 px the side cards sit side by side under the form |

**Check:** `kti.report` logged out at 320 / 375 / 768 / 1440 / 1920: no sideways scroll, nothing too wide, even rows, one
H1, 10 FAQs closed, no broken images, no heading over a photo; 28 sections, 10 modules, 14 sessions, 6 breaks, 4 prices,
3 reviews, 9 pins, form 84935 + reCAPTCHA. Looked at 1440: hero, glance, outcomes, framework, audience, prereq, enquire.

**Kept (say if they should go too):** the short amber → coral line after every section eyebrow · the ringed white disc
behind the map (from T7 §21) · pricing's cream half-panel under the price cards · the waves at the foot of the process
section · the amber underline of the handwritten lines.

**Learned (written down):** this round's look → `DESIGN.md`. Not made a rule: say "rule" to make "cards and bands: no
line accents, no arcs, no fade-to-white bands" a rule for every page (`shared/rules/design-rules.md`).

### Follow-up · 2026-11-27 · saved live (sha cb06f95e40312353)

**The list (user):** remove the decorations except the dotted grid and gridlines · the Customized Training link in the
global footer · *Course at a Glance* still too dense: redesign it entirely · Top 6: no "COURSE CATEGORY" pill · enquiry:
use the whitespace in "Helpful to include".

| # | Section | Change |
|---|---|---|
| 1 | All | out: the line after every eyebrow, the hand lines' amber underline (the words stay, U21), stripe and wave patterns (→ dots or grid, no two neighbours alike), the map's ringed disc and compass, the reviews' big closing quote mark, the framework connector line, the process rail and markers (the coral arrows stay), pricing's cream half-panel (all deep teal; its discount band a lighter glass band so it reads on teal) |
| 2 | Glance | redesigned: centred heading and intro, three white fact cards (Focus · Designed for · Outcomes) with solid icon tiles, the direct answer as one centred "In short:" line; the duration / modules / class size / delivery facts dropped (the hero strip has them) |
| 3 | Top 6 | the "Course category" pill and the coloured art band with its faded icon out: plain white cards, icon tile, title, line, "View courses" |
| 4 | Enquire | the "Helpful to include" rows share the card's spare height evenly (47 px each at 1440), so no gap above "Contact us" |
| 5 | Footer | Quick Links: Home · Corporate Training Courses · Lunch Talks · **Customized Training** (`/customized-corporate-training-in-belize/`) · About Us · Contact Us. `kti_starter.site_footer(customized=URL)` added for it |

**Check:** `kti.report` at 5 widths: no layout problems; 28 sections, 10 modules, 14 sessions, 6 breaks, 4 prices, 3
reviews, 9 pins, form 84935 + reCAPTCHA. **One bad link, expected:** the footer's Customized Training link is 404 until the
Customized page (84936, draft) is published.

## Round 3 · Tweaks 2 · 2026-11-27 · saved live (sha 46f22aadcd231922)

**The list (user):** no glow effects anywhere on the page · redo *Course at a Glance* from the template, course facts
intact · redo *Training across Belize* around the same map and markers · there: drop the handwritten tagline and the
curved yellow line, bring the bottom strip closer to the buttons · redo the process: no numbered circles, a clear
left-to-right cue, same five steps · enquiry: redo the two side cards to match the page and the form, form unchanged ·
more variety between sections (layouts, backgrounds, details), same palette · hero eyebrow without the pill and red dot.

**Saved:** live was still the builder's output (2ce705cc = a fresh build), so the builder was changed, previewed in the
page tab (DOM only, the live form kept) and saved whole (`kti.saveHtml`, expectSha) → **46f22aadcd231922** (= the builder).

| # | Section | Change |
|---|---|---|
| 1 | All | glows out: section radial gradients, hero glows, the glance panel's and promise panel's radial blobs, every coloured shadow (icon tiles, column heads, tiles, boxes, prereq cards, quote badges, hero button, hover) and the eyebrow dot halo; shadows are neutral navy; card hover lifts 3 px |
| 2 | Glance | T1 §02 layout: one white card over a sea band with wave lines, an "In short" strip with the answer, then 4 facts (Duration 2 days · Curriculum 10 modules · Class size 1–25 participants · Delivery in-person or virtual) and 3 facts (Focus · Designed for · Outcomes), pale icon circles, 1 px dividers; same words as before |
| 3 | Locations | T7 §21 layout: the same map (pins, labels) on a white ringed disc with a compass, heading and a two-column district card beside it (coloured pin tiles, rainbow top edge, "live online" note strip) |
| 4 | CTA | the hand line "Skills for a brighter tomorrow" and its amber curve removed; points strip 34 px under the buttons (was ~150 with the hand line), 28 px on phones |
| 5 | Process | numbered circles and the dashed rail gone; the five feature cards joined by coral arrows in the gaps and a five-colour rail under them with a marker per card, ending in an arrowhead; down arrows between stacked cards below 1000 px |
| 6 | Enquire | two white side cards like the form card (radius 14, its shadow) with the page's colour bar: teal "A trusted training partner" (3 promises, solid tiles, dividers) · coral "Helpful to include" (tinted checklist rows) with "Contact us" link rows at its foot; the form card and the form untouched |
| 7 | Variety | each section its own base (cream, sea, white, light peach, two deep-teal ones: framework and pricing, their cards half on cream) and one crisp pattern (dots, rings, grid, stripes, waves); photos framed by a solid offset colour block; no two neighbours alike (`DESIGN.md` → Sections) |
| 8 | Hero eyebrow | no pill or red dot: solid teal cap tile + "Corporate Training Course" in teal + a three-segment teal · coral · amber bar |

**Reading of item 3:** the handwritten tagline, the curved yellow line and the bottom strip with buttons are in the CTA
band right under the map (*Build a more capable, adaptable team in Belize*); the map section itself has none, so the
change went there. Say so if you meant something else.

**Check:** `kti.report` logged out at 320 / 375 / 768 / 1440 / 1920: no sideways scroll, nothing too wide, even rows, one
H1, 10 FAQs closed, no broken images, no heading over a photo; 28 sections, 10 modules, 14 sessions, 6 breaks, 4 prices,
3 reviews, 9 pins, form 84935 + reCAPTCHA. tinyText 1 = the global footer's logo line. Looked at: 1440 (hero, glance,
framework, choose, pricing, locations, CTA, process, enquire) and 375 (glance, process, locations).

**Learned (written down):** no glows, distinct section backgrounds, the hero eyebrow and the process cue → this page's
`DESIGN.md` (look on this site). Not made rules: say "rule" to make "no glow effects" or "no numbered circles above step
cards" a rule for every page (`shared/rules/design-rules.md`).

## Round 2 · Tweaks 1 · 2026-11-26 · saved live (sha 2ce705cc36b2f1cf)

**The list (user):** hero: drop the handwritten tagline, facts strip closer · redo *Course at a glance* · redo the *Where
skills show up* cards (too simple) · redo the prerequisites cards (monotone, corporate) · resources: one dark card among
white ones, make them consistent · reviews: cards too generic; Mitsubishi logo low quality, swap the review · top 6: cards
don't feel like course cards · process: arrows overlap the cards, no room · enquiry side panel: too much white space ·
overall: livelier, still the mock-ups' feel.

**Saved:** the live page was still the builder's output (sha `5a565c4a9c991f17` = a fresh build), so the builder was
changed and its output saved whole (`kti.saveHtml`, expectSha), then 3 small `kti.edit`s; live = the builder again.

| # | Section | Change |
|---|---|---|
| 1 | Hero | hand line removed; copy padding 52/36 px → facts strip 36 px under the buttons (was ~130) |
| 2 | Glance | one card in two halves: teal gradient panel ("In short" + the answer + chips 2 days · 10 modules · 1–25 participants · in-person or virtual) and the 3 facts with solid icon tiles, dashed dividers |
| 6 | Apply | heading + IMG-02 side by side, then 8 feature cards 4×2 (tint wash, colour bar, solid icon tile, title + one line; lines from the T4 §10 mock-up copy, now in the course facts) |
| 12 | Prereq | 3 tinted cards (coral · amber · green) with big values None / All levels / 1–25, plus "just bring" tags, a level meter and a people row; the note strip gets a colour edge |
| 19 | Resources | the same feature cards as §6 (every card white with its colour as the accent; no dark tile) |
| 22 | Reviews | cards with a tinted top (quote badge + logo on a white plate), quote in Figtree, a big faint closing mark; Mitsubishi Elevator (logo 104×48) → **Singapore University of Social Sciences** ("Yes. Many of the strategies shared are easy to remember and useful.", logo `2023/05/sussss.png` 297×166, from the Belize reviews page); every logo now shown below its own size |
| 24 | Top 6 | course cards: colour header with a dot pattern, "Course category" tag and a large faint icon, white icon tile over the edge, title + tagline, chips "Onsite or virtual" · "Customisable", "View courses →" footer |
| 27 | Process | numbered stops on a dashed amber rail, arrows on the rail between the stops (never on a card), feature cards below; 5 across from a 1000 px column, a vertical timeline below that |
| 28 | Enquire | side panel = 3 stacked cards: deep-teal promises · "Helpful to include" checklist (team size and roles, focus, format, dates) · contact links as buttons; it fills the form's height with content |
| all | Look | soft colour glows in every pale section, white cards washed with their colour, solid icon tiles (were pale), eyebrow line amber → coral, card colours start bright (`CARDS` t · c · gr · g · d; the map keeps `ROT`) |

**Check:** `kti.report` logged out at 320 / 375 / 768 / 1440 / 1920: no sideways scroll, nothing too wide, even rows, one
H1, 10 FAQs closed, no broken images, no heading over a photo; 28 sections, 10 modules, 14 sessions, 6 breaks, 4 prices,
3 reviews, 9 pins, form 84935 + reCAPTCHA. tinyText 7 → 1 after the "Course category" tag went 11.5 → 12 px (the 1 left
is the global footer's logo line). Phone (375) looked at: glance, process timeline, course cards.

**Follow-up (user, same session):** course-card chips "Onsite or virtual" / "Customisable" removed · prerequisite labels
removed (the big value is now each card's heading) · the "Client feedback" card label had already gone (testimonial
format); the section's eyebrow "Client feedback" stays, like every section's · **the card style carried to the whole
page**: every card rounded 16 px with a colour bar on top and rounded-square icon tiles (framework stops stay round), solid
gradient column heads in §4, solid city pills in §9, audience boxes with colour bars, §14 cards out of their white panel,
a rainbow edge on the §15 panel, agenda days and the district list with colour tops, price headers washed with their
colour, tinted bands, FAQ rows with a colour edge. Saved whole (`kti.saveHtml`, cc2e1e26 → **1a513ecfd90ef3cd** = the
builder); `kti.report` clean at 5 widths (tinyText 1 = the footer logo line).

**Follow-up 2 (user: "I don't want the pills under Open to diverse learners… remove the bar… remove the person icons"):**
the "subheaders" were the extras under each card, not the labels. Tags, level meter and people row removed; the labels
(Prerequisites · Experience level · Team participation) are back beside the icon tiles; the cards now carry the page's
colour bar. Saved whole → **d72814302a0897d9** (= the builder); `kti.report` clean at 5 widths.

**Follow-up 3 (user: "I can still discern a separation between the image and the solid color… make it look better"):**
hero photo fade lengthened (clear → full over 46% of the photo, eased, was 16%); soft peach / sea / amber glows behind the
copy instead of flat white; eyebrow as a white pill with a coral dot; "in Belize" in teal in the H1 (same text);
subtitle in navy after an amber → coral dash; text column at least 620 px wide (55%) so both buttons stay on one row
(they wrapped at 1440; measured one row at 1100 / 1280 / 1440 / 1920), primary button shadow; facts strip as a gradient
with solid colour icon tiles. Saved whole → **2ce705cc36b2f1cf** (= the builder); `kti.report` clean at 5 widths, no
heading over the photo.

**Learned (written down):** one style per card set, colour only as the accent → `shared/rules/design-rules.md` U25 ·
step arrows on a rail between the stops, never over a card → U26 · a review logo shown at most half its file width →
`shared/rules/content-rules.md` · top-6 cards look like course cards → `COURSE-PAGE.md` Stage 2. One-off: the hero
hand line (this page), the review swap. Say "one-off" to take any of these back out.

**Open (defaults kept):** the mock-ups' sea / pier photo backdrops would add the most life; they would be new image slots
(BG-xx, U22) for Stage 4. Say "add backdrops" in a tweak list to get them.

## Round 1 · 2026-11-26 · first build, saved live (sha 5a565c4a9c991f17)

**Saved:** `kti.put` over the old Avada content (backup `live-page.html`, sha `bad9fc237c0890e7`), one encoded Code Block,
template 100% Width; editor: title bar, footer widgets, copyright, first featured image off; Yoast title, meta (133),
keyphrase and breadcrumb title set. Two fixes after the first check (`kti.edit`): CTA copy narrower than the photo, and
the challenges columns renamed `ctc-ccol` (they shared `ctc-fcol` with the global footer, so each picked up the other's CSS).

**Check** (`kti.report`, logged out, 320 / 375 / 768 / 1440 / 1920; page column 1009px at a 1024px window): no sideways
scroll, nothing too wide, even card rows, section padding 56px (36px on phones), one H1, 10 FAQs closed, no heading over a
photo, no broken images, no slideshow or title bar, photos not shown on phones. 28 sections + footer, 10 modules all in the
agenda, 14 sessions, 6 breaks, 4 SGD prices, 3 reviews, 9 map pins, form 84935 with reCAPTCHA, no WPForms, only
contact@knowlesti.sg. `tinyText 1` = the global footer's "Training Institute Belize" logo line (11px, shared module,
the same on every page).

| # | Section | Mock-up (slice) vs page | Verdict |
|---|---|---|---|
| 1 | Hero | T1: white panel, photo fading in from the right, coral + outlined buttons, deep-teal facts strip; 5 facts → 4 fixed; hand line | matches |
| 2 | Glance | T1 §02: one white card with icon facts and dividers; 8 facts → 3; sea photo band → pale-sea band | matches |
| 3 | Why | added (T1 §03 tiles → 4 tinted cards, Horizon 2030) | differs on purpose |
| 4 | Challenges | T2 §05: white table, coloured column heads, arrows; 6 rows → 5 / 6 / 5 lists (not row-aligned) | matches |
| 5 | Outcomes | T2 §06: solid and pale tiles 3×2, checkered; 8 → 6; hand line | matches |
| 6 | Apply | T4 §10: 8 short labels beside the photo | matches |
| 7 | Framework | T3 §07: 5 icon circles on an amber line | matches |
| 8 | Curriculum | T3 §08: numbered white cards, 8 → 10, agenda band; hand line | matches |
| 9 | Scenarios | added: photo + 2×2 city cards (illustrations, Q8) | differs on purpose |
| 10 | Choose | T6 §18: 6 white icon cards (the fixed reasons) beside IMG-04 | matches |
| 11 | Audience | T4 §11 + T2 §04: two tinted panels + photo, card band; "Consider another programme" dropped; hand line | differs on purpose (checklist) |
| 12 | Prerequisites | T4 §12: 3 cards + strip | matches |
| 13, 14, 21 | Assess, Local, Evidence | added, the page's card styles; §14 hand line | differs on purpose |
| 15 | Customisation | T5 §14 lower row: white panel, 6 items with dividers; banner → the form (Q3) | matches |
| 16 | Formats | T5 §14 upper row: 4 white cards beside IMG-08 | matches |
| 17 | Learn | T3 §09 tiles: 5 fixed steps, solid / pale; band → the form | matches |
| 18 | Agenda | T5 §13: deep-teal and green day chips, sky heads, tinted break rows; fixed break times; hand line | matches |
| 19 | Resources | T5 §15: 5 solid tiles (9 → 5) beside IMG-09 | matches |
| 20 | Pricing | T6 §16: 4 white cards with coloured foot bands, SGD prices from DOMAIN.md, sky discount band | matches |
| 22 | Reviews | T6 §17: white quote cards, coloured marks, real logos, no stars; hand line | matches |
| 23 | FAQ | T7 §19: two columns of 5 white rows, number chips; 20 → 10 | matches |
| 24 | Top 6 | T7 §20: icon cards instead of course photos + band | differs on purpose (simplified) |
| 25 | Locations | T7 §21: the country's one map (9 cities, its fixed palette) + district list | matches |
| 26 | CTA | T8 §23: deep-teal panel, photo fading in, coral button + "View all courses", 3 points strip; hand line | matches |
| 27 | Process | T8 §22: 5 numbered white cards with arrows | matches |
| 28 | Enquire | T8 §24: Forminator 84935 in a white card; pale-sea panel with 3 promises + email and website (Q4) | matches |
| — | Footer | global KTI footer, teal accent, © 2026–2027 | matches |

**For the user's review (not fixed, defaults kept):**
- §8's hand line "From learning to action" repeats §7's heading (both are the mock-ups' words; the section map kept them).
- Stand-ins: 84401 (2000px) and the 300×200 images 83583 / 82458 look soft in the large slots until the Stage 4 photos.
- The WordPress post title still reads *21'st Century Skills In The Workplace…* (the H1, SEO title and breadcrumb are
  corrected). Say "rename the page title" to change it; the slug never changes.
- Form layout: Name | Email, Phone | Participants, Company full width, then Training needs (the reference course form's order).
