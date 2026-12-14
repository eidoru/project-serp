# Greece · Lunch mother page · section map

Approved: 2026-12-14 (user: "Approve the defaults": questions 1–11 take their defaults)

Stage 1, 2026-12-14 (Intake). **Structure:** this page's own lunch mock-ups (`templates/template-1.png`,
`template-2.png`, slices in `templates/sections/`): the checklist's six parts, as Portugal, Mauritius and Czech Republic.
**Look:** the mock-ups' own palette and type (`DESIGN.md`; product default 2) with a light Greek layer (question 2).
**Talks:** `talk-catalogue.md` (**232 talks in 16 areas**, shown as 8; the same talk set as Czech Republic, Mauritius and
Portugal, their checked areas used row by row; the same 232 links as the backup; all 232 answer 200 with content, no
redirects, 2026-12-14). Live hub **36** backed up as `live-page.json`; the work goes on a **new draft page** (Stage 2:
slug `lunch-talks-in-greece-draft`, title "Lunch & Learn Talks in Greece (Draft)"). UK spelling (the mock-ups' and the
site's: organisation, customised). **No prices.** Figures: only Greece's published ones (the home page: "30 to 120
minutes", "1 to 25 participants", "500+ Organisations", "20+ Locations Across Greece", "1500+ Courses"; the hub: 232
talks, "60 minutes long", longer "2 hours, 3 hours and even 4 hours", +65 6714 6663). The hub's long paragraphs, its
Singapore office address, "contact@greece.knowlesti.com" (→ contact@knowlesti.sg, rule 7) and its two WPForms forms
(a download form and a contact form) are not reused.

## SEO
- H1: Lunch & Learn Talks in Greece
- SEO title: Lunch & Learn Talks in Greece
- Keyphrase: lunch talks in Greece
- Meta description: Lunch talks in Greece: 232 practical lunch & learn topics in 8 areas, 30 to 120 minutes, onsite or virtual, tailored to your team. (131 characters)
- Breadcrumb title: Lunch & Learn Talks in Greece

At the push the live page keeps its title ("Lunch Talks in Greece"), slug and Yoast title (empty now), and takes the
description and keyphrase.

## Photo slots
| Slot | Where | Ratio | Stand-in | One line |
|---|---|---|---|---|
| IMG-01 | hero, right, to the page edge, fading into the page on its left | ~3:2 | **62** `2024/04/Corporate-Lunch-and-Learn-Lunch-Time-Talks-Greece.png` (2560×1707: five colleagues talking over lunch in a café, no text; the hub's own photo is 103, 1152×672) | a team at a lunchtime talk in an Athens office, salads and water on the table, the Acropolis through the window (the mock-up's own scene) |
| BG-02 | facts band backdrop, under a navy fade from the left | ~16:9 | **7006** `customized-corporate-training-greece-athens-golden-hour.webp` (1915×821, the Acropolis above Athens; not on the leadership draft 9423, which uses 7001, 7026, 7005, 7028, 7027, 7039) | the Acropolis above the Athens rooftops at dusk, no people; the subject in the right half |

## Sections (the mock-ups' order; layout default = question 1 A)
| # | Section · id | Mock-up | Words and source | Keep / Simplify / Add | Layout · parts · icons |
|---|---|---|---|---|---|
| 1 | Hero · `mlt-hero` | T1 s01 | pill "Lunch & Learn Topic Directory" · **H1 "Lunch & Learn Talks in Greece"** ("in Greece" on the second line, orange; question 3) · tagline "Short. Relevant. Impactful." · intro "Teams in Greece can choose from a library of 232 practical lunch & learn topics, 30 to 120 minutes each, that inform, inspire and give your people ideas they can use straight away." (the mock-up's line with the real count and the home page's minutes) · search "Search topics, keywords or categories…" with suggestions · **Explore All Topics →** (`#mlt-topics`) · **Request a Proposal** (`#mlt-enquire`; the mock-up's "Download Topic List" has no file: question 5) | Keep: pill, H1, tagline, intro, search, two buttons, the photo right · Simplify: — · Add: — | photo IMG-01 right (hidden ≤767px); magnifier, arrow icons inline SVG |
| 2 | Area cards · `mlt-areas` (inside `#mlt-hero`) | T1 s02 | 8 areas (`DESIGN.md` → Areas), each its name + "n topics" | Keep: one icon per area, the pale sky panel · Simplify: the mock-up's 17 tiles → **8** (user, Mauritius 2026-12-08) · Add: each opens its area in §3 | 4 × 2 white cards over the hero's foot (≥768px), 2 columns on phones; Style D icons in `AREA` colours |
| 3 | The library · `mlt-topics` | T1 s03 | H2 "All Lunch & Learn Topics" · "Browse topics by capability, business challenge or workplace need." · search "Search within topics (e.g. leadership, communication, productivity)…" · the 8 areas with counts + All · every talk, A–Z, numbered, linked (new tab) | Keep: every talk real and linked, the area filter, the search · Simplify: the mock-up's area cards with 5 talks + the promo tile → the signed-off directory list (areas left, 8 rows a page); the promo line "230+ Topics. Countless Learning Possibilities." goes into the facts head · Add: pager, no-match reset | 3 / 2 / 1 columns of rows (1440 / 768 / 375); a meander rule under the H2 (question 2) |
| 4 | Help cards · `mlt-help` | T2 s01 | **Can't find the right topic?** "Tell us what you have in mind and we'll help you find a suitable option." · **Need a customised topic?** "We can tailor and adapt topics to your team's goals, industry and existing initiatives." · **Ready to bring learning to your team?** "Let's explore the best topics and format (onsite, virtual or blended) for your organisation." (the mock-up's lines; "hybrid" → the site's "blended") · **Explore Customised Corporate Training →** (`/customized-corporate-training-in-greece/`, page 6936) | Keep: 3 cards, icon + H3 + 2 lines, the centred button · Simplify: — · Add: cards 1 and 3 link to `#mlt-enquire` | 3 / 1 columns; icons: magnifier (teal), sliders (orange), people (olive); olive sprigs either side of the button (question 2) |
| 5 | Facts · `mlt-facts` | T2 s02 | head: pill "At a glance", H2 "230+ Topics. Countless Learning Possibilities.", "Short sessions. Practical ideas. Flexible delivery." · **230+** Engaging Topics · **30–120 mins** Short & Convenient (the home page's FAQ; the hub: 60 minutes, longer on request) · **Onsite / Virtual / Blended** (the home page's words; the mock-up's "Hybrid") · Presented by **Industry Experts** · **Practical & Relevant** · **500+** Organisations Trained (home page) · **20+** Locations Across Greece (home page; replaces "50,000+ Professionals Trained", published nowhere: question 6) | Keep: 7 items with icons · Simplify: — · Add: the 8 areas as rows (signed-off layout) | navy band with BG-02; icons: book, clock, laptop, cap (or column), target, building, map pin; meander along the band's top edge |
| — | Get in Touch · `mlt-enquire` | T2 s03 | H2 "Get in Touch" · "Have a question or interested in bringing a Lunch & Learn to your team? Send us an enquiry and we'll be happy to help." · **form 9435** "Lunch Talks Hub Enquiry (Greece)" (our fields: Name · Email · Contact Number `gr` · Message · Consent · reCAPTCHA; question 4) · panel "We're Here to Help": "Whether you're exploring topic options, customising a session or planning training for a larger team, our team is here to provide guidance and practical recommendations." · **+65 6714 6663** (the hub's number) · contact@knowlesti.sg · greece.knowlesti.com (the mock-up's "knowlesti.sg" → the domain's own) · four real talks as chips · privacy line without a link (the site's privacy page is a draft) | Keep: form left, help panel right, phone / mail / web rows · Simplify: the badges, the bar chart and the KTI mark → the signed-off navy card (Mauritius Tweaks 1–2) · Add: "We reply within 1 working day" | 2 / 1 columns |
| — | Footer | T2 s04 | the site's own footer (`#colophon`, the global KTI footer), as the leadership page | — | — |

## Open questions (each with the default the build uses)
Settled 2026-12-14 (user: "Approve the defaults"): every question below takes its default.

1. **Layout:** **A** · the signed-off lunch layout of Mauritius / Portugal, as Czech Republic took it (8 area cards in
   the hero, the directory list, help B2, facts band "E", navy contact card), in the Greek mock-ups' colours (default:
   the user's own choices on the earlier pages; the Greek mock-ups are the same design) · **B** · the Greek mock-ups as
   drawn (17 area tiles, 16 area cards with 5 talks and the promo tile, the 7-item facts strip, the badges, bar chart and
   KTI mark).
2. **Greek layer:** a light one, as the domain's leadership page (meander rules, olive sprigs, a column icon; no drawn
   landmarks: `DESIGN.md` → Greek layer) (default) · or none (the mock-ups' look only).
3. **H1:** "Lunch & Learn Talks in Greece" (default: the product's H1) · or the mock-up's "230+ Lunch & Learn Topics for
   Your Team in Greece". SEO title and breadcrumb follow it.
4. **Form:** **9435** "Lunch Talks Hub Enquiry (Greece)", imported 2026-12-14 (a copy of the leadership form 9422;
   "Hub" because form 6988 "Lunch Talks Enquiry in Greece" serves the talk pages) (default) · or the mock-up's fields
   (Full Name, Email, "What Lunch Talk(s) are you interested in?", goals, consent).
5. **"Download Topic List":** dropped, the second button is **Request a Proposal** (default: no file) · or you supply a
   PDF.
6. **Facts:** "30–120 mins" (the home page; the hub says 60 minutes, longer on request) and "20+ Locations Across
   Greece" for the unpublished "50,000+ Professionals Trained" (default) · or "1500+ Courses" / another published figure.
7. **No FAQ** (default: the mock-ups have none) · or 10 questions above Get in Touch.
8. **AI & Digital:** left out (no Greek talk is about AI; the 8 shown areas) (default).
9. **Stand-ins:** hero 62, facts backdrop 7006 (default) · or others you name (the hub's own 103 is 1152×672, too small
   for the hero).
10. **Prices:** none (default) · or the hub's prices.
11. **Map:** none (the lunch mock-ups show none; the country map exists for the pages that do) (default).
