# Nigeria · Leadership mother page · review notes

## Stage 2 · build (2026-12-02) · draft 11702, sha b0970b0ab1f19949

Each section against its mock-up slice (`templates/sections/`), checked on the draft's preview at 1440 and 375.
**matches** = the mock-up's layout and words (with the section map's changes) · **differs on purpose** = a rule or the
section map changed it · **needs fix** = none open.

| § | Section | Verdict | Notes |
|---|---|---|---|
| 1 | Hero | matches · differs on purpose | photo bleeds right with a long smootherstep fade (U27); 4 fact tiles say **44 courses** (not "20+"); trust line "500+ organisations" dropped (Q1); no map silhouette; no arrows in the buttons (U32); the hand line sits under the tiles, not over the photo (U21); photo hidden on phones (default 10) |
| 2 | What is | matches | 3 paragraphs, 4 capability cards, 6-fact strip (duration "half a day to 5 days"), link to the catalogue |
| 3 | Problems | matches · differs on purpose | 6 cards link to real courses (section map); "confideng" fixed; skyline faint behind the heading (U24) |
| 4 | Featured | matches · differs on purpose | 6 real courses; "Transforming a Manager to Leader" → Leadership Skills for New Managers; whole card is the link (new tab) |
| 5 | Catalogue | differs on purpose | all 44 real courses in the catalogue's 6 areas (8 · 7 · 7 · 9 · 6 · 7), first open, one open at a time; a button accordion, not `<details>` (the page's 10 `<details>` are the FAQs: D7 / lint) |
| 6 | Pathways | matches | 3 pathways × 3 real courses with level chips from the catalogue (so New Managers shows Foundation); photo IMG-02 as tall as the cards (U13); band + level legend |
| 7 | Compare | matches · differs on purpose | 4 real courses (New Managers replaces "Transforming…": Foundation); one column per course with subgrid rows; on phones 4 stacked cards with row labels |
| 8 | Journey | matches · differs on purpose | 5 steps on a rail, Outcomes panel framed as "what the training is designed to build"; "quality-decisions" fixed; hand line "Real Learning. Real Impact." under the intro (U21 spacing) |
| 9 | Skills | matches | 6 cards with level chips (subgrid so descriptions start level, U14); band |
| 10 | Applications | matches · differs on purpose | 6 function cards; photo IMG-03 (no handwritten note on it); the mock-up's lone button is in a card band (D8) |
| 11 | In Nigeria | differs on purpose | "Local Nigerian facilitators" → **Experienced facilitators** (Q2); stat cards 1,000+ / 30+ → fact cards **44 leadership courses** and **34 cities** (Q1); skyline not drawn here (the hand line has the corner) |
| 12 | Delivery | differs on purpose | 5 steps full width with arrows in the gaps and the "what you can expect" list below them, not beside: beside, each step card would be under 170 px (U26) |
| 13 | Formats | matches | 6-row table, delivery chips, no prices; stacked cards ≤960 px; band |
| 14 | Standard vs customised | matches · differs on purpose | 2 lists + photo IMG-04 + 5 steps; the button sits in a card band (D8) → the Customized page, new tab |
| 15 | Facilitators | matches | 6 criteria; band; hand line "Stronger People, Stronger Nigeria" (U21) |
| 16 | Testimonials | differs on purpose | the mock-up's 3 reviews (named Nigerian people and companies) are invented: **3 real knowlesti.sg reviews**, word for word, as quoted on this site's leadership course pages (FrieslandCampina Development Centre AMEA Pte Ltd · ITOL ASIA · Nanyang Polytechnic; record only: Critical Thinking, Appreciative Inquiry, Strategic Thinking courses), logo + quote + name (content-rules); not the Customized page's 3; stat tiles dropped (Q1); quote lengths 118 / 113 / 95 characters |
| 17 | Practice | differs on purpose | 3 example programmes (sector only, "Energy company"), rows rewritten as what the programme is designed to do, no results claimed (Q4); intro says they are illustrations, not client case studies; photo IMG-05 in the header; no hand line (U21) |
| 18 | Insights | matches | 5 idea cards (subgrid); hand line "Ideas for a Stronger Nigeria" |
| 19 | Related | differs on purpose | 6 cards → the hub's tabs (Mentoring & Coaching, Communication Skills, Teamwork and Collaboration, Problem Solving & Decision Making, Conflict Resolution, Personal Development); brochure band dropped (Q5) |
| 20 | FAQ | matches · differs on purpose | 10 closed, one open at a time, in the 4 groups (3 · 3 · 2 · 2), group columns stretched to one height; "compare to online options" merged, "What makes Knowles different?" dropped |
| — | Enquiry | added | the Customized layout: deep-green panel (4 points) + white card, form **8531** in the shortcode widget; privacy line without a link (no privacy page on the site); the panel is as tall as the form card (U28) |
| 21 | CTA | matches · differs on purpose | "500+ organisations" → **44 leadership courses**; buttons without arrows (U32); the service strip is a plain icon list on the band, not the hero's tiles (U33); skyline faint, right |
| 22 | Footer | not built | the site's own Elementor footer is the global KTI footer (`data-site-footer` on the wrapper) |

**Hand lines (U21):** sections 1, 4, 8, 11, 15, 18 (gaps 3 · 4 · 3 · 4 · 3). The mock-up's §16 and §17 lines would break
the spacing; §8 and §15 carry the repeated taglines instead.
**Photos:** stand-ins 8442 · 8446 · 8448 · 8494 · 8447 (IMG-01…05) and the skyline 8500 (BG-01, in §3, §5, §7, §13,
§19, §21; never in two sections in a row, U19), all hidden on phones; final photos at Stage 4.
**Report** (`kti.layoutAt` on the preview, signed in, 320 / 375 / 768 / 1440 / 1920): no sideways scroll, nothing too
wide, even rows, one H1, FAQs closed, no broken images; padding 64 px (40 px on phones) on every section. 47 links and
9 images answer 200 (checked one at a time; all at once, the server answers 522).

### Elementor notes from this build (in `LEADERSHIP-PAGE.md` and `kti-browser.js`)
- A REST save did not show on the page: Elementor's element cache (24 h) serves a stored copy. `kti.elFlush` (Elementor's
  own save of the same widgets) clears it; it also put the template back to default and showed the theme's title as a
  second H1 until the flush learnt to restore the template and Astra meta.
- Yoast fields are not in REST and the site uses the block editor: `kti.seoMeta` posts the meta-box forms.
