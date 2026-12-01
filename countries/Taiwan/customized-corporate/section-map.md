# Section map — Customised Corporate Training in Taiwan

Approved: 2026-12-01 (user: "9. Change the forms to use ours. Asides from that, I approve the rest." → Q1–8 defaults; Q9: our form)

Page **82690** (live; built outside this project as `.twc`, 11 sections, no in-page footer). Backup: `live-page.html`
(raw sha `2625d78e01723f60`, saved sha `fa6a1fec78af4a4c`). Look: `DESIGN.md`. Mock-ups: `templates/template-1…4.png`
(10 slices in `templates/sections/`).
**Special run** (user, 2026-12-01: "Special run, test draft"; "Keep form 82683"), as the Taiwan course page: **the live
page's words, facts and photos stay; the mock-ups give the new look; every save goes to a new draft test page**, never
to 82690. Rebuilt with this project's Customized starter (`ct-` markup, global footer, the country map).

## SEO
- H1: Customised Corporate Training in Taiwan
- SEO title: Customised Corporate Training in Taiwan
- Keyphrase: customised corporate training in Taiwan
- Meta description: Customised corporate training in Taiwan, designed around your team's goals, challenges and industry. In-house, at a venue or live online.
- Breadcrumb title: Customised Corporate Training in Taiwan

All four are the live page's (UK spelling, open question 2); the meta is 137 characters.

## Mock-up → checklist (checklist order)
T = mock-up and section (`T1a` = `template-1-s01`, `T1b` = `-s02` …). Words: **live** = `live-page.html` (decode its one
Code Block; the build extracts the lists from it), **new** = written now. ✍ = handwritten line (U21: sections 1 · 5 · 8 ·
11). All sections are **country** words (the live page's); nothing from `fixed-content.json`.

| # | id · Section | From | Words | Keep · Simplify · Add | Image |
|---|---|---|---|---|---|
| 1 | `ct-hero` Hero | T1a | live: H1, tagline "Tailored learning for high-performing organisations in Taiwan.", lead, buttons **Start Your Enquiry** (→ `#ct-enquire`) · **Browse Corporate Courses** (hub, new tab) | Keep text left / photo right fading into the page, red + navy-outline buttons. Simplify: the live kicker "Knowles Training Institute" above the H1 is dropped (U23); mock-up buttons "Request a proposal / Discuss your training needs" → the live (checklist) ones. ✍ "People, capabilities for a brighter Taiwan" (mock-up) | IMG-01 hero 82684 |
| 2 | `ct-formats` Formats strip | T1a foot | live 5 facts: In-house at your office · Live online anywhere in Taiwan · Blended learning · 1,500+ courses to draw from · Tailored to your team and goals | Keep the white overlapping card, teal circle icons, dividers: mock-up 4 → **5** (checklist). One line each (no sub-lines) | — |
| 3 | `ct-why` Start with what you see at work | T1b left | live: label "Built around your reality", H2, intro, 4 quotes, 3 promises (No training brief needed · Reply within one working day · Ask before you commit) | Keep the 4 pastel speech-bubble quotes (pink · mint · cream · lavender) and the 3 tinted promise rows with solid icons. Simplify: full width (quotes 4 in a row ≥1024px), see Q4. The live region-taipei photo is not shown (Q6) | — |
| 4 | `ct-enquire` Enquiry | T1b right | live: label "Get started today", H2 "What would you like your team to achieve?", intro; panel: Email us (contact@knowlesti.sg) · Fast reply · No obligation · What to include; privacy note + link | Keep the form card with the heading inside it (T1b). Add: the Nigeria-style deep-teal solid panel beside it (checklist rule; the mock-up has none) with the live 4 items. Form **82723** (ours, Q9). The live consultant photo is not shown (Q6) | — |
| 5 | `ct-approach` Three ways | T2a | live: label "Flexible ways to work together", H2 "Three ways to build the right programme", intro, 3 options | Keep 3 tinted cards with number badge 01–03 and a line icon (book · sliders · bulb). ✍ new: "Built around your people" | — |
| 6 | `ct-fit` What we can fit | T2b | live: label "Tailored to you", H2, intro, 6 elements | Keep photo left + 6 white icon cards 2×3 (icon colours as T2b) | IMG-02 fit 82687 |
| 7 | `ct-journey` A clear next step | T2c | live: label "From enquiry to impact", H2, intro, 4 steps (Tell us your priorities · We clarify the requirement · We recommend an approach · You review the proposal) | Keep 4 numbered circles (teal · orange · purple · green), "STEP 0n" labels, arrows. Mock-up names Enquire/Scope/Shape/Deliver → the live (checklist) ones | — |
| 8 | `ct-topics` Topics | T3a | live: label "Training topics", H2, intro, 7 tiles + "See all" with the live lines and links (Leadership and Influence · Communication Skills for Business Executives · Interpersonal Communication · Sales · Customer Service · 21st Century Skills (soft skills) · Personal Development · hub) | Keep the 4×2 tile grid and the side panel. Simplify: the tiles' photos → SVG icons (checklist, user 2026-11-25). Add/adapt: side panel "Other popular topics include:" (mock-up) linking the course page's popular courses not in the tiles: Change Management · Time Management · Emotional Intelligence · Critical Thinking · Public Speaking (`…-training-course-in-taiwan/`, all with content); the mock-up's "Download our course brochure" card (no brochure exists) → "Browse all 1,500+ courses" to the hub. ✍ "Local insights, lasting impact" (mock-up) | — |
| 9 | `ct-locations` Several teams or sites | T3b | live: label "Multi-site solutions", H2 "Planning for several teams or sites?", intro, "How we deliver across Taiwan" 5 ticks, 4 planning options; the 17 places in 5 regions (`DOMAIN.md` → Cities) | Keep text + 2-column pin list left, map right. The map: `C/map/` (floating, region pastels, approved 2026-12-01), no card. Simplify: the 5 delivery ticks → one line under the options if the column runs long | — |
| 10 | `ct-testimonials` Testimonials | T3c | live: label "Our past clients", H2 "What participants tell us", intro + reviews-page link; Alexandra Hospital · Gammon Construction · Eu Yan Sang, word for word | Keep 3 white cards with a teal quote mark; logo + name only. Drop the mock-up's invented quotes, stars, course lines and dates, and its heading "Trusted by organisations across Taiwan" (the reviewers are mostly Singapore clients). Logos in one equal-size box (as the course page); Q8 | — |
| 11 | `ct-faq` FAQ | T4a | live: label "FAQ", H2 "Questions we are asked most", intro, the 10 live Q&As (locations answer = the 17 map places) | Keep white rounded rows with `+`; mock-up 1 column of 8 → **2 columns of 5** (checklist), all closed, one open at a time. ✍ "Local insights, lasting impact" | — |
| 12 | `ct-cta` CTA | T4b | live: H2 "Shape the right programme for your team", intro, buttons = the hero's, 4 benefits | Keep the full-bleed image band with centred white heading, red + white-outline buttons. The live dusk photo replaces the watercolour landscape, under a deep-teal overlay | IMG-03 CTA 82688 |
| — | `ct-footer` Footer | T4c (look only) | the global footer (`shared/rules/footer.md`) | Add (the live page has none). Mock-up phone, email, site and "© 2024" ignored | — |

## Corrections
- Kicker above the H1 (live) → none (U23). Mock-up "TAILORED LEARNING FOR REAL-WORKPLACES" eyebrow → none (U23).
- Mock-up typos ("Our customes focus", "intractive", "organisa…") and its US/UK mix → the live words, UK throughout (Q2).
- Mock-up reviews ("Technology Company, Taipei", stars, dates) are invented → the live real reviews.
- Mock-up footer contact (+886 2 2720 3677, enquiry@knowlestraining.com, knowlestraining.com) → `contact@knowlesti.sg`, the global footer.
- Mock-up "Download our course brochure" → the course hub (no brochure exists). Mock-up 8 FAQs → the live 10.

## Images
| Slot | Section | Photo (kept, live) | Shape |
|---|---|---|---|
| IMG-01 | Hero | 82684 `customized-corporate-training-taiwan-hero.webp` | fills the hero's right half (measured at Stage 2) |
| IMG-02 | Enquiry aside | 82689 `training-enquiry-consultant-taiwan.webp` (Tweaks 1, 2026-12-01: fills the panel's spare height) | landscape-ish, top of the deep-teal panel |
| IMG-03 | Fit | 82687 `tailored-training-planning-taiwan.webp` | ~4:5, fills the left column |
| IMG-04 | CTA background | 82688 `taipei-101-dusk.webp` | the CTA's right ~56%, fading in from the left |
| BG-01 | Enquiry backdrop | 82686 `region-taipei.webp` (Tweaks 2, 2026-12-01: "add a background image") | the whole enquiry band, behind the cards, 42 %, edges faded |

Not shown in the new layout (Q6): 82685 region-kaohsiung (the consultant 82689 came back at Tweaks 1, region-taipei 82686 at Tweaks 2). Photos are
hidden on phones ≤767px, the hero too since Tweaks 6 (user, 2026-12-01: "Do not display the hero image in mobile"). Stage 4 checks the kept photos fit their slots; new photos only where
an approved change needs one.

## Open questions (each with the default the build will use)
1. **Words:** the live page's words everywhere, as the course page ("Live page words"). *Default: live.*
2. **Spelling:** UK, as the live page (H1 and SEO "Customised…", "programme", "organisations"), the same as the course
   page's live words. The product default is US ("Customized", as the mock-up's H1). *Default: UK.*
3. **Test draft page:** created at Stage 2 with `kti.create`, title = the H1, slug
   `customized-corporate-training-in-taiwan-test`; never published unless you say so. *Default: as written.*
4. **Form beside §3?** The mock-up puts the form at the right of "Start with what you see at work". The Customized rule
   (Pakistan, user 2026-11-19) wants the deep-teal panel beside the form. *Default: two sections, panel beside the form.*
5. **Watercolour landscapes** (the mock-ups' mountains, Taipei 101, bridges, red blossoms): drawn scenery is not built
   (U22). *Default: dropped, soft mist-teal washes instead;* say "backdrops" to make them image slots (new images at Stage 4).
6. **Live photos not used:** the consultant (enquiry), region-taipei and region-kaohsiung photos have no place in the
   mock-ups' layout. *Default: left out* (they stay in the Media Library).
7. **Handwritten lines:** 4, in §1, §5, §8, §11 (U21); §5's "Built around your people" is new. *Default: as written.*
8. **Review logos:** Alexandra Hospital and Eu Yan Sang are 200px-wide uploads; if they look soft at their size, another
   real review from the reviews page replaces them. *Default: keep, check at Stage 2.*
9. **Form 82683** (kept, your answer) differs from the reference form: no Company or Number of participants, the phone is
   plain text (no flag picker), subject "Customised training enquiry (Taiwan)", and it sends **from `it@ssgc.group`
   while the site's mail sender is `clyde@ssgc.group`** (a mismatch can hurt delivery). Changing the form goes live at
   once. *Default: unchanged;* say "fix the From address" to set it to `clyde@ssgc.group`.
   **Answer (user, 2026-12-01): "Change the forms to use ours."** → a new form from the Pakistan reference 84407,
   localised for Taiwan and imported (Stage 0 · N6): **form 82723**; the test page uses it. 82683 stays on the live page 82690, unchanged.
