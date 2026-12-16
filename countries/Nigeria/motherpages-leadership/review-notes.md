# Nigeria · Leadership mother page · review notes

Signed off: 2026-12-02 (user: "I'm done with tweaking.") · live 5739 sha 7e7ea59a759e9c5c, stand-in photos until Stage 4
Stage 4 skipped: 2026-12-02 (user: "Skip the Photos session."): the stand-in photos stay; page done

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

## Round 2 · the Afghanistan reference's structure (2026-12-02) · draft 11702, sha dac6d885427a6359

User, 2026-12-02: the Afghanistan page (`products/motherpages-leadership/reference/afghanistan-reference.html`) is the
reference for **structure** and the **enquiry form format**, not its colours; *"Keep the 21 sections, but make the
structure similar."* Nigeria keeps its own look (`DESIGN.md`).

| Change | What now |
|---|---|
| Order | hero · featured · catalogue · what is · problems · pathways · compare · journey · skills · applications · delivery · formats · standard vs customised · facilitators · practice · insights · related · testimonials · in Nigeria · CTA · FAQ · enquiry (the reference's order where they overlap; CTA → FAQ → enquiry, D9) |
| §1 hero | breadcrumb · eyebrow · H1 with "in Nigeria" on its own line in green · lead · "Browse all 44 courses" + "Request a proposal" · a row of 4 facts (glass chips) |
| §4 featured | "Popular Leadership Courses in Nigeria": picture cards (tinted banner with the icon and an area pill, title, line, audience + level, View course) |
| §5 catalogue | "All 44 Leadership Courses": area list left (all + 6 areas with counts), numbered list of all 44 right (3 columns), search and "Showing n of 44"; replaces the accordion |
| §16 testimonials | "Real feedback. Real impact.": 3 quote cards with the organisation's name, then a slow logo strip of the 8 client logos in this site's Media Library (pauses on hover, still for reduced motion). **Differs on purpose** from content-rules' "logo + quote + name per card": the reference puts the logos in the strip |
| §11 in Nigeria | the reference's flexible-delivery layout: text + 4 cards left, **Nigeria's map** (new, `countries/Nigeria/map/`, 10 cities in the 6 zones) + a legend right; the 44 courses / 34 cities facts as one line. Borders: the user's yes still open |
| §21 CTA | a deep-green band, copy left, photo right (IMG-06 stand-in 8501, long fade, no overlay); "Request a proposal" + "Explore our corporate training courses" |
| §20 FAQ | two columns of five (no group labels, no band: the enquiry follows) |
| Enquiry | the reference's layout: form card left ("Send us an enquiry"), photo (IMG-07 stand-in 8490) + deep-green panel right with Email us, Quick reply, Across Nigeria; **form 11723** in the Afghanistan format (Name · Email · Contact Number · Message · consent "I agree to be contacted about this enquiry." · reCAPTCHA kept · "Submit enquiry"). The **Nigerian phone line waits for the number** (`PHONE` in the builder) |
| Hand lines (U21) | sections 1, 5, 8, 12, 16, 19 (gaps 4 · 3 · 4 · 4 · 3); skylines (U19) in the catalogue, compare, facilitators and related topics |

**Report** (preview, signed in, 320 / 375 / 768 / 1440 / 1920): clean; no text under 12 px. Fixed on the way: the
catalogue list's class clashed with the §14 lists (now `ml-clist`); the area buttons overflowed on phones.

## Round 3 · the reference's look and structure, Nigeria's colours (2026-12-02) · draft 11702, sha 250b833c6cbf2e1a

User: *"I don't like the current look of the web page overall. Can we try emulating Afghanistan's look and structure? But
keep the color palette in Nigeria. Also, remove the handwritten taglines in all sections."*
- **How:** the builder writes the reference's markup classes for every section and loads the reference stylesheet from
  the saved file, recoloured (deep greens → Nigeria's, rust → dark amber, gold → amber, creams → pale greens, accents →
  Nigeria's five); a small Nigeria layer adds the enquiry block (the reference's `kw-` home-page classes are not in the
  saved file), the form styles, the picture-card banners (deep green + the area icon: no drawn scenery, U22) and the
  formats table as cards on phones.
- **Sections:** all 21 kept, in the reference's order where they overlap: hero · popular courses · all 44 courses · what is ·
  problems · pathways · compare · journey · skills · applications · delivery · formats · standard vs customised ·
  facilitators · practice · insights · related · real feedback · **organisations (logo strip, its own section as the
  reference)** · in Nigeria (flexible delivery + map) · CTA band · FAQ · enquiry.
- **Differs on purpose:** no handwritten lines (user) · no skylines · the photos in pathways, applications, standard vs
  customised and practice are gone (the reference's cards have none; 3 photo slots left: hero, CTA, enquiry) · the hero and
  CTA copy sit beside their photo (the reference lets the heading run over the photo's fade; our check forbids a heading
  over a photo) · labels at 12px at least (the reference uses 11–11.5px) · hero/CTA buttons without arrows (U32) ·
  insights 5 in a row, featured 3 × 2 · the course list takes its own height (two-line names) · the map floats.
- **Report** (preview, signed in, 320 / 375 / 768 / 1440 / 1920): clean; one H1, 10 FAQs closed, no text under 12px.

## Tweaks 3 (2026-12-02) · draft 11702, sha 2243e985dc80c8dc

The user's list (12 items), what changed. All in the builder's `NG` layer (block *Tweaks 3*) or its markup; saved with
`kti.elPut` (sha e271545aaa1324f3), then once more with the bars fix below.
| # | Section | The user | Done |
|---|---|---|---|
| 1 | featured | better SVG icons on the course cards | one two-tone drawing per course (64×64, white + amber: stairs and flag · leader with team · megaphone and speech bubble · coach, mentee and bulb · change arrows · target and arrow), 78px in the banner |
| 2 | what / catalogue | "What is" overlaps the course list | the cause was the course list: the reference sizes the list box to the area list (`height:0;min-height:100%`), our two-line names made it taller, so its last row ran into the next section. The list box now takes the list's height |
| 3 | pathways | the legend text runs outside its border | the legend is a grid (label + 3 levels) whose text wraps; one column under 1000px. The bar icons are inline-block (the reference's `.klw-legend span{display:flex}` had made them a flex row, flagged as uneven) |
| 4 | journey | tall vertical cards, white space top and bottom | each step is one row: icon tile with its number · name · line (name above the line on phones); outcomes card beside it as before |
| 5 | skills | button on the right instead of centred below | the strip is one row: icon · title · text · button on the right; below 900px the text and button go under the title |
| 6 | delivery | white space right of the checklist | the checklist runs in two columns (one on phones); an 8th item "Learning materials and tools to keep" (the standard box already says it) evens the columns |
| 7 | practice | descriptions should line up across the cards | the cards share their row lines (CSS subgrid: header + Challenge · Audience · Solution · Application), so every label sits level; the longest Application line shortened |
| 8 | related | "Problem Solving & Decision Making" taller than the rest | every card the same height (equal grid rows, the link fills its cell), "Explore" at the foot |
| 9 | testimonials | subheaders of different heights; add the logo | each card: the organisation's logo tile + quote mark · quote · organisation, rows shared across the cards (subgrid). Logos from this site's Media Library (the strip's files). Content-rules' "logo + quote + name" now holds |
| 10 | local | the legend overlaps the map | the map sits in a white card with the legend under it as a 3-column grid (2 on phones, 1 under 400px); map at most 480px wide |
| 11 | enquire | photo above/beside info looks bad | the side is one deep-green panel: the photo as a 116px tile beside the heading, a line, the contact rows, then "What happens next" (send · we reply within 1 working day · tailored proposal), filling the form's height. Phones: no photo tile |
| 12 | footer | extend `kf-bar` to the page width | **not changed** (user, 2026-12-02: "If the footer is site-wide footer, then leave it alone"). `kf-bar` is the © line of the site's Astra footer widget (custom HTML, `.kng-foot .kf-w`, 1200px box), on every page |

- **Save trouble:** the bars fix as a `kti.edit` hit a Cloudflare 524 then 520; Elementor's save had already run and
  blanked the template and Astra `site-post-title`. Content was intact (sha e271545…); a fresh `kti.elPut` put the
  rebuilt page back, then `kti.settings(template: elementor_header_footer)` and `site-post-title: disabled` by REST (as
  the live page 5739 and 8417). Checked: template, Astra meta, html · shortcode · html, no title bar. Idea 47.
- **Report** (preview, signed in, 320 / 375 / 768 / 1440 / 1920): clean; one H1, 10 FAQs closed, no text under 12px, no
  heading over a photo; photos 0 on phones, 3 from 768px (IMG-07 now a 116px tile). The frames were fed the signed-in
  HTML (`srcdoc`) because the hidden pane would not load them.
- **Where the lessons went:** all one-off fixes of this page → here; the look → `DESIGN.md` (parts line); the helper gap →
  `shared/ideas.md` #47. Nothing became a rule (say "rule" to make the subgrid row alignment a shared rule).

### Tweaks 3 · follow-up (2026-12-02, same session) · sha 9177ff286d96cbcd
| # | Section | The user | Done |
|---|---|---|---|
| 1 | catalogue | more categories; the section as tall as with All selected; the area list as tall as the course grid | **9 areas** (`course-catalogue.md`, regrouped: Foundations 5 · Self-Leadership & Character 4 · People & Teams 6 · Communication & Influence 3 · Diversity & Inclusion 4 · Strategy & Transformation 5 · Change & Crisis 4 · Function 6 · Sector 7). The list box is sized by the area list again (the reference's model; the Tweaks 3 "list takes its own height" fix undone), so All + 9 buttons = 8 rows of courses: 559 = 559px at 1440, no name clipped, the section 763px for All, a 3-course and a 7-course area. Featured pills: "Change & crisis", "Strategy" |
| 2 | what | remove "Available courses: 44 courses across 6 capability areas" | removed |
| 3 | testimonials | the logo size, or another card layout | the logo spilled out of its 84px tile (a % max-height does not hold there): now a white header band across the card top with the logo at a fixed 112px (cropped to 88: the files have wide white margins) and the quote mark on the right |
| 4 | local | the map floating and transparent, not in a card | card removed (no background, border or shadow); map up to 540px; the legend stays under it, transparent |
| 5 | related | icons not placed properly | my Tweaks 3 rule `.klw-rel>span` (a column, for "Explore" at the foot) also caught the icon circle (a span), so the icon sat at its top: now only the text column |
| 6 | enquire | a layout that fits the photo better | the photo is a wide picture (2:1, at most 300px tall, its own 16:9 shape barely cropped) under the heading; the three contacts in three short columns under it (one column on phones, no photo there); "What happens next" below |

Report (preview, signed in, 5 widths): clean; template `elementor_header_footer` and title `disabled` kept by this save.

### Tweaks 3 · follow-up 2 (2026-12-02, same session) · sha 2358b3cf904b7c25
| # | Section | The user | Done |
|---|---|---|---|
| 1 | featured | cards a bit smaller, so the next section (and its search bar) shows sooner | compact cards: the course drawing in a 104px green strip on the left, area label · name · a 2-line description · audience and level on the right, an arrow top right (the glass pill and "View course" row dropped; the whole card is the link). Section 871 → 522px at 1440: the course search moved from 1795 to 1447px. Descriptions shortened to fit 2 lines |
| 2 | practice | every dt/dd the same height, descriptions wrapping on the same lines (3) | all 12 descriptions rewritten to exactly 3 lines at desktop width (tested in the page); on desktop the four rows are equal (`grid-template-rows:auto repeat(4,1fr)`) and the grid's row gap is 0 there (the subgrid rows were sharing it out unevenly: 90/90/90/81px). Rows now 81px |
| 3 | enquire | redo the side card: not image-focused, no big white space | **no photo** (IMG-07 dropped: 2 photo slots left, hero and CTA). The deep-green panel: heading · one-line intro · three real facts (44 leadership courses · 34 cities across Nigeria · 3 ways to train) · "Ask us about" chips (choosing courses, learning pathways, onsite or online, tailoring to your industry, group size and dates) · "What happens next" as a numbered timeline · the contacts in a glass box at the foot. Spacing set in the page so the panel matches the form (754 = 754px, 18px above the contact box) |

Report (preview, signed in, 5 widths): clean; template and title meta kept. Saved by `kti.elPut` (3a161752587319d6), two
`kti.edit`s (row gap; chips), then `kti.elPut` (spacing).

## Tweaks 4 (2026-12-02) · draft 11702, sha 0b38b092a18716cc

| # | Section | The user | Done |
|---|---|---|---|
| 1 | hero | "in Nigeria" on the second line ("Courses in Nigeria") | two block spans ("Leadership Training" / "Courses in Nigeria"): the page hides `<br>` (`display:none`), so a `<br>` did nothing. The H1 is as wide as its text (`max-content`), 66px at 1440 |
| 1b | hero | photo further in, more blur, no visible join | the photo fades over a long eased ramp (transparent → full over 60% of its width), and a blurred copy of the same photo (`.ml-hblur`, blur 36px, 50%) runs behind the copy from 80% of the width, so the join is gone. The sharp photo box stays right of the H1's text (the heading-over-photo check). Phones: neither (the blur layer loads no image ≤767px). (The blurred copy was removed the same day, below.) |
| 2 | catalogue | the pagination under the list, like the attached lunch-talk screenshot | under the list: ‹ · dots (the current page a long green pill) · ›, centred; "Showing n of 44" stays on top. The area list got a little taller (gap 10, padding 14) so area list = list box = 619px with 8 rows of two-line names (57px), none clipped. Dots are buttons (Page 1, Page 2); the pager hides itself when one page is left |
| 3 | featured | better SVG icons (search online) | **Phosphor Icons, duotone** (phosphoricons.com, `@phosphor-icons/core` 2.1.1 from npm, MIT licence): steps · users-three · megaphone · plant · arrows-clockwise · strategy, white outline + amber duotone layer, 60px. Picked from a contact sheet of 20 |
| 4 | what | redesign the four capability cards | 2 × 2 cards: icon tile + a large pale number (01–04) on top, a coloured top edge, title, line under it at full width (191px each) |
| 5 | problems | uniform cards, no white space after "Recommended course" | each card: icon + tag · the problem (2 lines) · the line (2 lines) · a tinted footer "Recommended course → course", the four rows shared across the cards of a row (subgrid). All six cards 262px; the six problems and lines reworded to 2 lines each (meaning kept) |
| 6 | journey | white space under "Outcomes": longer checklist lines | each outcome lengthened ("…complex, high-pressure situations", "…across teams and functions" …); the card ends 17px under its list and the steps column is the same height (477px) |
| 7 | related | too much space before "Explore" | the "Explore" row is gone: each card is icon · title + line · a round arrow button on the right (fills on hover); the whole card is the link. One line shortened ("Use structured thinking …") |
| 8 | testimonials | redesign; the logo beside the name | quote-mark tile · the quote · a footer with the logo tile (84 × 63) beside the organisation and "Course participant"; a green-to-amber top edge; rows shared across the three cards (339px each) |
| 9 | FAQ | not white on white | the FAQ sits on the tinted band; each question has a numbered tile (01–10), a round chevron, a thin green-grey border; open: green border, filled number, amber chevron; the answer lines up with the question text |
| 10 | enquire | redesign the side card again: no gap between the steps and the contacts | the "Ask us about" chips are gone; "What happens next" is three glass step cards on an amber line, and that list takes the panel's spare height (the steps spread out, 57px apart at 1440); the contact box follows 18px after it. Panel = form (771px) |

- **Save trouble again:** the `kti.edit` for the H1 hit an HTTP 520 after Elementor's save: template and `site-post-title`
  blanked, widgets out of step. Repaired as in Tweaks 3 (`kti.elPut` of the build, then `kti.settings` +
  `site-post-title: disabled`). Idea 47 (second time).
- **Report** (preview, signed in, 320 / 375 / 768 / 1440 / 1920): clean; template and title meta checked after the repair.
- **Follow-up (2026-12-02, user):** *"I seem to see a blurred afterimage of the hero image during the blur transition."* The
  blurred copy was cropped differently from the photo, so the two showed doubled through the fade. Removed: the hero is
  one photo with the long eased fade only. Saved by `kti.elPut` (sha bc1573ff8607d63e); template and title meta checked;
  report clean at 5 widths. Lesson: never layer a second copy of a photo behind it to soften an edge.

## Tweaks 5 and the push (2026-12-02) · draft sha da91977331a86e15 → **live 5739**

| # | Section | The user | Done |
|---|---|---|---|
| 1 | hero | the join between background and photo still visible | over its fade the photo is now tinted to the exact background colour behind it (rgb(4,66,47) → rgb(6,101,72), measured on the page), so colour and light meet, not only transparency |
| 2 | featured | better icons and the reference's banner background | tried: the reference page's own SVG sprite (skyline + hills scene, illustrated medallions; saved as `products/motherpages-leadership/reference/afghanistan-sprite.svg`), recoloured, on short top banners. **User: "I'm not liking the new SVG icons … Revert to the last one."** Reverted to Tweaks 4's cards (Phosphor duotone icons, green strip on the left). The sprite file stays in the reference folder, unused |
| 3 | catalogue | "Showing n of 44" at the bottom beside the arrows; the list fills the gap | the status is in the bottom row (left), arrows + dots (right); the top bar is gone and the list takes its place; the area list back to a tighter spacing so the rows stay ~57px |
| 4 | CTA | the photo as seamless as the hero | the same eased fade as the hero plus the tint to the band's own colour (rgb(7,98,71) → rgb(9,128,92)) |
| 5 | FAQ | every question the same height (Q7 wrapped) | each question at least the height of two lines (68px) from tablets up, the text centred; Q7 shortened to "Leadership or management training: what’s the difference?" (answer unchanged) |
| 6 | enquire | white space between the steps | the steps sit 10px apart; the step cards themselves grow to fill the panel, so no gap anywhere; a 4th step "Training delivered — onsite, online or blended, anywhere in Nigeria" |

**Push to live** (user: *"After you're done, I'd like you to push it to the live page. Afterwards, delete the draft page permanently."*):
the live page first checked against the Stage 1 backup (both shas equal: nobody had changed it); then the draft's
`_elementor_data`, `content`, template `elementor_header_footer` and Astra `site-post-title: disabled` put on 5739 by one REST
save, `kti.elFlush(5739)`, read back (content sha da91977331a86e15, widgets identical, still published, slug, parent and Yoast
untouched). `kti.elPut` cannot do a push: it refuses a page whose content is not ours yet (idea 48). Logged out, 5 widths:
clean; one H1; Forminator 11723 renders; no WPForms; title and canonical unchanged.

**Draft:** moved to the trash after the push (user chose the trash over a permanent delete, 2026-12-02); restorable from
wp-admin → Pages → Trash. Later tweaks go on the live page 5739.

## Live tweaks 1 (2026-12-02) · live 5739, sha 5baa9f5a4d55eea9

User: inspect the phone display; anchor the featured meta to the card foot (desktop); check every link; align the phone
number with its country prefix; fix the CAPTCHA ("it says invalid").
- **Phone check (375 / 320, live):** no sideways scroll, no text under 12px, report clean. Fixed: training in practice
  kept label and line side by side on phones (lines 5–6 deep in a 170px column) → label above, line full width (2–3 lines) ·
  pager dots were 9px to tap → 25px hit area (same look), and on phones the course count sits above the arrows · FAQ
  questions one height on phones too (72px; Q7 needs three lines there). Left as they are (say if wanted): the page is about
  37,000px long on a phone (formats, problems, compare and pathways are 2,000px+ each: horizontal swipe rows would shorten
  it) · inline links (breadcrumb, "Recommended course", reviews link) are 17–26px tall.
- **Featured (desktop):** audience · level row at the foot of every card (15px from the edge on all six).
- **Links:** all 48 URLs on the page answer 200 (44 courses, hub, Customized page, home, reviews page); the six hub tab
  anchors exist on the hub; `#ml-catalogue` / `#ml-enquire` exist; mailto contact@knowlesti.sg.
- **Phone field:** "+234" now uses the number field's font, size and line box (Inter 15.5px / 20.15px) and the field has no
  top padding, so both sit on one baseline (both text boxes at the same top, measured).
- **CAPTCHA:** the form's field is reCAPTCHA v2 Checkbox, Forminator → Settings → CAPTCHA has v2 Checkbox keys, and the
  page's site key is that key; Google accepts it on this domain (the widget shows normally). "Invalid CAPTCHA" is the form's
  message when Google's server check fails, so the stored **secret key** does not pair with the site key. Keys are the
  user's (forms.md step 5): re-paste the v2 Checkbox secret for nigeria.knowlesti.com from the "Knowles Domains" sheet.
  Not changed by the agent. The same keys serve the Customized form 8531.
- **Course list, follow-up (user):** *"some of the kaf-list cards don't follow a fixed size … make sure that all items are of
  fixed size, and all list items in all categories are fixed in position"*, then *"a slight left padding in All leadership
  courses compared to the rest"*. Every area now keeps the All grid (8 equal rows; before, a filtered area got rows sized to
  their text, so one-line names were 38px against 57px): every item 58px in every area, the section 801px throughout. The
  2px difference came from scroll-snap pulling All 2px left (it can scroll; an area cannot): the snap point now honours the
  list's own 2px padding, so All and every area start at the same spot. Arrows and dots tested. Live sha 11f75081505e9e33,
  report clean at 5 widths, logged out.
- **Course list on phones (user):** *"if the kaf-list only displays a couple of rows, the whitespace should be filled by the
  ml-pager"*. Wide screens keep the fixed 8-row grid (the list box = the area list). Where the list takes its own height
  (container ≤900px), it now gets only as many rows as the shown courses need (by the columns visible: 1 on phones, 2 on
  tablets), each at least 57px, so the pager sits 16px under the last course in every area and every item is 57px (one-line
  names included). Checked at 375 live for all 10 views; desktop checked by a local 1440 render (the pane was on the user's
  phone setting). Live sha 7e7ea59a759e9c5c.
- **CAPTCHA:** resolved (user, 2026-12-02: *"I tried testing the CAPTCHA, it seemed to work on my end."*).
- **Map borders:** approved (user, 2026-12-02: *"The map borders look fine, approved."*); recorded in `DOMAIN.md`.
- **Phone line:** not wanted in the enquiry panel (user, 2026-12-02: *"The Nigerian phone number is already fine. It's on the form already."*): the panel keeps email + quick reply.

## Tweaks 6 (2026-12-02) · live 5739, sha dc375e5a06b9429c

| # | Section | The user | Done |
|---|---|---|---|
| 1 | insights | line the descriptions up (one title wraps, 23px lower) | first tried: the cards share their rows (subgrid), so every description starts level (sha b41a846651167e52). **User: "Undo … the whitespace between the header title and the description is too much for me. … if most of the cards have the same text wrap, we will adjust the one that has more text wraps."** Undone (the CSS removed) and the second card's title shortened from "Pathways drive better results than one-offs" (3 lines) to **"Pathways beat one-off courses"** (2 lines, as the other four): every description starts 150px from its card top at 1440 and 1920, cards 286px as before |

- **Saved** by two `kti.edit`s on live 5739 (7e7ea59a759e9c5c → b41a846651167e52 → dc375e5a06b9429c), flushed; template kept.
- **Report** (signed in, 320 / 375 / 1440 / 1920 clean; one H1, form 11723, no WPForms). **768 flags 23px** in the
  insights: from about 780 to 1100px (2 or 3 columns) the 4th title, "Different levels need different depth", wraps one
  line more than its neighbour. It did before this round too; left as it is (user, 2026-12-02: "Leave it").
- **Where the lesson went:** `shared/rules/design-rules.md` U14 (shorten the one title that wraps more, before sharing
  rows) · `DESIGN.md` parts line · the builder's title.

## Tweaks 7 (2026-12-03) · live 5739, sha 946d3c438e4e9358

| # | Section | The user | Done |
|---|---|---|---|
| 1 | enquire | the phone number preview (placeholder) does not sit on the "+234" baseline at different resolutions | Measured: both are Inter 15.5px / 20.15px with the same line box, yet at 80 / 110 / 125 / 175 % scale (and at some sub-pixel positions of the field) "+234" sat 1px above the number, level at 90 / 100 / 150 % (screenshot ink edges, matched digits "234": 10 of 14 test fields off). The browser draws an input's text in its own box, rounded to whole pixels; Forminator's "+234" is plain text, rounded another way. Line-height 46px on both, a scroll container or own layer for "+234", and a fixed 0.4–0.5px nudge all left 3–9 of 14 off. **Fix:** a small script puts a read-only, `aria-hidden`, untabbable `<input class="ml-dial">` with the dial code over Forminator's (same font, line box and 48px height as the number field; Forminator's text turns transparent only once the copy exists), so both texts go through the same input drawing: 28 of 28 test fields level (within 0.05px) at 7 scales × 4 sub-pixel positions, placeholder and typed number. Follows country changes (+44 tested), the dropdown opens over it, no name (not submitted) |

- **Saved** by one `kti.edit` on live 5739 (CSS after the dial-code rule; a second IIFE `mlDialInit` after the catalogue
  script), flushed: content, template and `site-post-title` were put back by `kti.elFlush` (idea 47) and read back in step.
- **Report** (logged out, 320 / 375 / 1440 / 1920 clean; filter check with `.kaf-side button` + `.kaf-list li`): 768
  flags the insights' 23px (card 4, left as it is, Tweaks 6). Form 11723, reCAPTCHA, no WPForms, one H1, 10 FAQs.
- **Browser:** mid-round the site answered every request with *400 · Size of a request header field exceeds server limit*:
  the pane held ~8 KB of cookies, 28 of them Tawk chat visitor ids (`twk_uuid_*`, one per knowlesti.com site). Cleared
  those only (sign-in kept): `shared/PIPELINE.md` → Every session starts the same.
- **Where the lessons went:** this page's fix → here; the input-drawn dial code → a rule for new tasks (user, 2026-12-03:
  "You can write it as a rule, but don't check other pages"): `shared/rules/forms.md` → Around the form; idea 54 done; the cookie fix → `shared/PIPELINE.md`.

## All mother pages · Tweaks 1 (2026-12-04) · live 5739, sha 843ea6e0ad304fee

User (`/all-motherpages Nigeria tweaks`): *"Remove the breadcrumbs on all mother pages."*
| # | Section | The user | Done |
|---|---|---|---|
| 1 | hero | Remove the breadcrumbs on all mother pages | the in-hero breadcrumb (`nav.kaf-bc`, Home › … › the H1) and its CSS block removed; the copy's top padding 22 → 50px (22 + the 28px crumb), so the hero keeps its height and the H1 its place (tried in the page first: hero 628 = 628px, H1 110 → 111px at 1440). The theme prints no other breadcrumb; Yoast's BreadcrumbList schema (not shown) stays |

- **Saved** by one `kti.edit` on the live page (946d3c438e4e9358 → 843ea6e0ad304fee), flushed (`kti.elFlush`); the three builders changed the same way
  (the markup in each builder, the 50px rule once in the leadership builder's `NG` layer, read by the other two).
- **Report** (logged out, 320 / 375 / 768 / 1440 / 1920): clean at 320 / 375 / 1440 / 1920; 768 = the known insights flag (card 4, Tweaks 6). Form 11723, reCAPTCHA, no WPForms, one H1, links 0 bad.
- **Where the lesson went:** this site's three mother pages → the builders and `DESIGN.md`. Not a rule: the product
  checklists still list a hero breadcrumb for new domains (say "rule" to drop it there and in the starters).

### All mother pages · Tweaks 1 · follow-up (2026-12-04, same session) · sha f7ff454578512689
User: *"can you reduce the padding above the heading block in all Nigeria pages? I think it's too big of a padding."*
- The copy's top padding 50 → **16px**: the eyebrow sits 40px from the hero top (was 74), close to the 30px under the fact
  chips; the hero 34px shorter at 1440 (628 → 594px). Tried in the page first, then one `kti.edit`
  (843ea6e0ad304fee → f7ff454578512689), flushed. Leadership builder rule changed to match.
- User, same message: *"Don't include hero breadcrumbs for new countries. Leave Yoast's hidden breadcrumb listing … alone.
  Add them as a rule."* → `shared/rules/design-rules.md` U36; the mother page checklists and both starters.
- **Layout check** (`kti.layoutAt`, logged out, 320 / 375 / 768 / 1440 / 1920): clean at 320 / 375 / 1440 / 1920; 768 = the known insights flag.

## All mother pages · Tweaks 2 (2026-12-04) · live 5739, sha a2639214f16c81fa

User (`/all-motherpages Nigeria tweaks`): *"Can you restructure the mother pages? It seems we did not follow the template's order of sections. If there are missing sections we did not include in the templates, please include them for all the web pages. If you have any questions about major changes, let me know."*
Asked up front (the user invited questions on major changes), answered: **mock-up order 01–21** on all three pages · the enquiry form **after the CTA band** (FAQ → CTA → enquiry → footer) · **add all 11 missing sections** (corporate 4, lunch 7) · **remove** the sections the mock-ups do not have (the logo strip "Organisations we have trained" on all three, the corporate category cards, the lunch benefit cards).

| # | Section | The user | Done |
|---|---|---|---|
| 1 | order | follow the mock-up's order of sections | the sections moved to the mock-up numbers: hero 01 · what is 02 · problems 03 · featured 04 · all courses 05 · pathways 06 · compare 07 · journey 08 · skills 09 · applications 10 · in Nigeria (map) 11 · delivery 12 · formats 13 · standard vs customised 14 · facilitators 15 · testimonials 16 · practice 17 · insights 18 · related 19 · FAQ 20 · CTA 21 · enquiry. Before: featured and the course list came right after the hero, the map near the end, the FAQ after the CTA (the Afghanistan order of Round 3) |
| 2 | missing sections | include the mock-up sections that are missing | none missing: the page already had all 21 |
| 3 | logo strip | (answer: remove what the mock-ups do not have) | "Organisations we have trained" removed (the testimonials keep their logos) |

- **Before the change:** each builder's output diffed against the live page (`kti.html`, pulled through the bridge): the same page but for the Tweaks 1 breadcrumb CSS (the live page has the block cut, the builder an override: same rendering) and, on the lunch page, the final photos (11912, 11913), which its builder did not have yet: added to `PHOTOS` with their alt text. So a whole rebuild lost no tweak.
- **Saved** by `kti.elPut` of the rebuilt page on live 5739 (f7ff454578512689 → a2639214f16c81fa), flushed. Template, Astra meta and the html · shortcode · html widgets checked (`layoutMissing` none).
- **Report** (`kti.layoutAt`, logged out, 320 / 375 / 768 / 1440 / 1920): clean at 320 / 375 / 1440 / 1920; 768 = the known insights flag.
- **Check** (`kti.check`, logged out): one H1, FAQs closed, form 11723 with reCAPTCHA, no WPForms, no duplicate ids, 46 links, 0 bad.
- **Where the lesson went:** this site's three mother pages → the builders (`ORDER`, sections) and `DESIGN.md`. Not a rule yet: the product checklists and the starters keep the Afghanistan order and their own section sets (say "rule" to make the mock-up order and the 21 sections the default of every mother page, checklists and starters).
- **Made a rule** (user, same day: *"The mock-up order and 21 sections are based on the templates. So for new countries, always follow their respective mock-up's section order."*): `shared/rules/fidelity.md` → Section order (every product); `shared/PIPELINE.md` Stage 1 (section map in the mock-ups' order); the three mother page checklists (rows in mock-up order, the new sections, no logo strip / category / benefit cards); `LEADERSHIP-PAGE.md`, `CORPORATE-PAGE.md`, `LUNCH-MOTHER-PAGE.md`; the leadership and corporate starters (both build Nigeria's pages; the lunch product has no starter yet: a new domain copies Nigeria's builder).

## All mother pages · Tweaks 3 (2026-12-04) · live 5739, sha 7991864ad01a7aa4

User (`/all-motherpages Nigeria tweaks`): *"Can you see the "Available course: ..." at the bottom of the section? I want you to add that back to our Nigeria mother pages."* (with a screenshot of the line under the what-is fact strip: book icon, bold italic, underlined, centred)
| # | Section | The user | Done |
|---|---|---|---|
| 1 | what | add the "Available courses: …" line back | **"Available courses: 44 courses across 9 capability areas"** under the six-fact strip, centred, linking to the course list (`#ml-catalogue`): the leadership book icon, Plus Jakarta Sans 700 italic, navy text, a 2px green underline (the lunch page: midnight + teal, by its theme); 17px, 15.5px and left-aligned on phones. The count is computed by the builder. It was removed in leadership Tweaks 3 follow-up item 2 (2026-12-02, user); this puts it back with the real count (then: "6 capability areas"; the list has 9 since that round). |

- **Saved** by one `kti.edit` on live 5739 (a2639214f16c81fa → 7991864ad01a7aa4; the line + its CSS after the hero copy rule), flushed (`kti.elFlush`: content, template, `site-post-title` put back). The saved page = this builder's output byte for byte (same sha).
- **Report** (`kti.layoutAt`, logged out, 320 / 375 / 768 / 1440 / 1920): clean at 320 / 375 / 1440 / 1920; 768 = the known insights flag (card 4, Tweaks 6). Looked at 1280 (leadership, as the screenshot) and 375 (corporate: two lines, no sideways scroll).
- **Check** (`kti.check`, logged out): one H1, FAQs closed, form 11723 with reCAPTCHA, no WPForms, no duplicate ids, 46 links, 0 bad.
- **Where the lesson went:** the line's CSS once in the leadership builder's `NG` layer (`.ml-page .klw-avail`, read by the other two), the markup in each builder; `DESIGN.md`. Not a rule: the starters and checklists don't have the line (say "rule" to add it there for new domains).


## All mother pages · Tweaks 4 (2026-12-04) · live 5739, sha 27c5968e3e5e4efd

User (`/all-motherpages Nigeria tweaks`): *"Remove all enquiry sections. Change the button labels in the hero sections: Browse All Courses, Help Me Choose a Course/Talk"*
| # | Section | The user | Done |
|---|---|---|---|
| 1 | enquiry | remove all enquiry sections | the enquiry section (form 11723 with its panel: facts, “What happens next”, contacts) is gone: the page ends FAQ → CTA band → site footer. The page is now **one HTML widget** (no shortcode widget, no markers); the form's CSS and the “+234” dial-code script went with it. Every link that pointed at it now opens the site's **Contact page** (`/contact/`, new tab): the CTA band “Request a proposal”, the 5 “Get a recommendation” / “Discuss your use cases” / “Find the right facilitator” bands. FAQ 04 “How do I choose the right course?”: “in the enquiry form” → “through our Contact page”. Form 11723 stays in Forminator (not deleted) |
| 2 | hero | buttons “Browse All Courses”, “Help Me Choose a Course/Talk” | **“Browse All Courses”** (was “Browse all 44 courses”, same target) · **“Help Me Choose a Course”** (was “Request a proposal”) → the Contact page |

- **Before the change:** this builder's output = the live page byte for byte (sha 7991864ad01a7aa4).
- **Saved** by `kti.elPut` of the rebuilt page on live 5739 (7991864ad01a7aa4 → 27c5968e3e5e4efd), flushed; template `elementor_header_footer`, Astra meta in step (`layoutMissing` none).
- **Report** (`kti.layoutAt`, logged out, 320 / 375 / 768 / 1440 / 1920): clean at 320 / 375 / 1440 / 1920; 768 = the known insights flag (card 4, Tweaks 6).
- **Check** (`kti.check`, logged out): one H1, 10 FAQs closed, no form, no reCAPTCHA, no WPForms, no duplicate ids, 47 links, 0 bad.
- **Where the lesson went:** this site's three mother pages → the builders (the enquiry CSS left the leadership `NG` layer once) and `DESIGN.md`; `DOMAIN.md` → *Enquiry form ID* = none; `shared/tools/job.py` reads a “none” form row as no form. Not a rule: new domains still get the enquiry section (say "rule" to drop it from the checklists and starters).

## MP Lunch Talks · Tweaks 4 follow-up (2026-12-04) · live 5739, sha 0f513441b4507c33

User (after the lunch hub's Outcomes fix): *"Yes, leadership too"*
| # | Section | The user | Done |
|---|---|---|---|
| 1 | journey | the Outcomes checklist fills its card, as on the lunch hub | The card (as tall as the 5 steps beside it at ≥ 1101px: 477px at 1920) is now a flex column and the list takes the rest of its height, each row a share of it with tick and text centred; the last row ends at the card's padding. Stacked widths unchanged |

- **Saved** by one `kti.edit` on live 5739 (27c5968e3e5e4efd → 0f513441b4507c33), flushed (`layoutMissing` none; the known 2 stand-in photos warning).
- **Report** (`kti.report`, logged out, 5 widths): clean at 320 / 375 / 1440 / 1920; **768 flags `textStarts` `.klw-g3` 23px**, measured the same with the new rule switched off, so not from this change (a grid outside the journey, likely § practice or § related); left as it was. One H1, 10 FAQs closed, no duplicate ids, 47 links, 0 bad.
- **Where the lesson went:** this builder and the leadership starter (`products/motherpages-leadership/tools/starter-build.py`). The corporate and lunch hubs read this builder's CSS at build time, so they carry the rule from their next rebuild (the lunch hub has it already in its own layer); the live corporate hub (120) is not changed.

## Tweaks 8 (2026-12-16) · live 5739, sha 43db8e45150e59f6

User (`/motherpages-leadership Nigeria tweaks`, twice): in "All 44 Leadership Courses" the right course column is shorter than the area card and the "Showing 44 of 44 courses" + pager row floats under the last card; make both columns end at the same y (wrapper stretch, the column a flex column, the grid `flex:1` with `1fr` rows, the footer row `margin-top:auto`); cards, 3 columns and paging unchanged.
| # | Section | The user | Done |
|---|---|---|---|
| 1 | catalogue | the course column as tall as the area card, the count + pager row at its foot | Measured in Chrome first: already level (card = column = pager foot, 597px at 1440, every area, 1024–1920), so the user's browser draws it otherwise. Cause: the reference sizes the list box with `height:0;min-height:100%`; with that % dropped (tested by removing it) the column collapses to 0px and the pager floats under the first row. Now: `.kaf-all` stretch · `.kaf-listwrap` flex column, `height:auto`, **`contain:size`** (adds no height of its own, so the area card still sets the row and the column stretches to it; `contain:none` when stacked ≤900px) · `.kaf-list` `flex:1 1 0%` (a plain `0` collapsed the stacked list), `align-content:stretch`, its 8 rows `1fr` (the script, as before) · `.ml-pager` `margin-top:auto` + `padding-top:12px` (the old 12px gap kept). Same pixels in Chrome at 375 / 768 / 1440 (rows 58px, pager foot = card foot in all 10 areas), and the same with the % removed |

- **Saved** by one `kti.edit` on live 5739 (0f513441b4507c33 → 43db8e45150e59f6; five rules before `</style>`, after the map CSS), flushed (`kti.elFlush`: content, template, `site-post-title` put back); status publish, template `elementor_header_footer`.
- **Report** (`kti.report`, logged out, 320 / 375 / 768 / 1440 / 1920): clean but 768 = the known insights flag (`.klw-g3` 23px, card 4, Tweaks 6). One H1, no form, no WPForms, no duplicate ids, 47 links, 0 bad. Areas checked by hand at 1440 (the report's filter option was passed wrongly).
- **Browser helper** updated on this site 2026-12-04a → 2026-12-14a.
- **Where the lesson went:** this page → here and the builder (`CSS +=` after the map, as saved). Not a rule: the leadership starter and the corporate / lunch hubs still have the reference's `%` sizing (they read `NG`, not this line); say "rule" to put it in `NG` / the starter and `shared/rules/design-rules.md` (no `%` min-height to size a column to its neighbour).

### Tweaks 8 · follow-up (2026-12-16, same session) · live 5739, sha 5ac3bc564679f0e5
User, after the save above looked the same in their browser (it did in Chrome too: the column was already level), with an annotated screenshot: *"I want the course item cards to span the height of the side category card"*; asked whether the count + pager row should then move below, *"Yes, move the pager"*.
| # | Section | The user | Done |
|---|---|---|---|
| 1 | catalogue | the course cards themselves as tall as the area card | the count + pager row (`.ml-pager`) moved out of the list box: it is now the `.kaf-all` grid's second row, in the course column (`grid-column:2`, 12px under it via `margin-top:-10px` against the 22px grid gap; `grid-column:auto` when stacked ≤900px). The list fills the whole box, so the 8 rows grow 58 → 65px at 1440 / 1120 and the last card ends 4px (the list's padding) above the card's foot, in all 10 areas. The section is 54px taller. Stacked widths unchanged (pager 12px under the list at 768 / 375). Paging, dots and arrows tested; the script finds the pager by class, so it needed no change |

- **Saved** by `kti.edit` on live 5739 (43db8e45150e59f6 → d3130ed47143fcef: the markup moved by one regex and the Tweaks 8 pager rule swapped; the call timed out in the pane after the save, read back fine) and a second `kti.edit` for the stacked rule left out of the first (→ 5ac3bc564679f0e5), then `kti.elFlush` (content, template, `site-post-title` put back); publish, `elementor_header_footer`.
- **Report** (`kti.report`, logged out, 5 widths): clean but 768 = the known insights flag (`.klw-g3` 23px). One H1, no duplicate ids, 47 links, 0 bad, no WPForms.
- **Where the lesson went:** the builder (markup and the `CSS +=` line). One-off; the corporate and lunch hubs keep their pager inside the list (say "rule" to change them too).

## Tweaks 9 (2026-12-16) · live 5739, sha a1af3800b0c133f0

From the pager page-count fix of Qatar's and Nigeria's corporate hubs (2026-12-16; the user: "Fix both", for this page and Mauritius's corporate hub).
| # | Section | The task | Done |
|---|---|---|---|
| 1 | catalogue | course list pager: fix the page count | `pages()` counts pages by `Math.ceil((scrollWidth-6)/(w+10))` instead of `Math.round((scrollWidth+6)/(w+10))`, and the scroll end is always the last page (`cur=tot` when `scrollLeft ≥ max-2`): as Nigeria's corporate hub (Tweaks 2) |

- **Cause:** `Math.round` dropped a last page under half a page wide. Measured on live 5739 before the save (logged out): no area or All was wrong at 320–1920 (the areas fit one page; All 2 pages at 1440, 6 at 375), but a **search** for "in" at 1440 needed 2 pages and showed 1 dot with "next" off.
- **Saved** by one `kti.edit` on live 5739 (5ac3bc564679f0e5 → a1af3800b0c133f0, 1 match) + `kti.elFlush`; the served page (logged out, no cache) has the new script, not the old. The same in the builder.
- **Checked** on the served page: 1440 search "in" 2 dots, at the scroll end dot 2 on, "next" off, "previous" on; All 2 dots, the same; "management" 1 page, both arrows off. 375: "in" 4 dots → dot 4 at the end; All 6 dots → dot 6; Leadership Foundations 1 page. No layout change, so no `kti.report`.
- **Where the lesson went:** the starters and both job guides (commit e7d9ecd: the pager counts pages by ceiling); this page and its builder.
