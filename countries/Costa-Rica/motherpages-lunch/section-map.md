# Costa Rica · Lunch mother page · section map

Approved: 2026-12-16 (user: "Approve the defaults": questions 1–11 take their defaults)

Stage 1, 2026-12-16 (Intake). **Structure:** this page's own lunch mock-ups (`templates/template-1.png`,
`template-2.png`, slices in `templates/sections/`): the checklist's six parts, the same design as Portugal, Mauritius,
Czech Republic and Greece. **Look:** the mock-ups' own palette and type (`DESIGN.md`; product default 2).
**Talks:** `talk-catalogue.md` (**232 talks in 16 areas**, shown as 8; the same talk set as Greece, Czech Republic,
Mauritius and Portugal, their checked areas used row by row; the same 232 links as the backup; all 232 answer 200 with
content, no redirects, 2026-12-16). Live hub **340** backed up as `live-page.json`; the work goes on a **new draft page**
(Stage 2: slug `lunch-talks-in-costa-rica-draft`, title "Lunch & Learn Talks in Costa Rica (Draft)"). UK spelling (the
mock-ups' and the site's: organisation, customised). **No prices.** Figures: only Costa Rica's published ones (the hub:
232 talks, "typically lasting 60 to 90 minutes", "60 minutes long", longer "2 hours, 3 hours and even 4 hours", "Over
100 … topics", 35 places, +65 6714 6663; the home page: "onsite or online", "expert speakers", "We reply in less than 1
working day", "Excellent 5 of 5 stars rating, based on 2,000+ real users reviews"). The mock-up's "30–120 minute",
"500+ Organisations Trained" and "50,000+ Professionals Trained" are published nowhere for Costa Rica. The hub's long
paragraphs, its keyword list and its two WPForms forms (the "Top 33" download, a contact form) are not reused.

## SEO
- H1: Lunch & Learn Talks in Costa Rica
- SEO title: Lunch & Learn Talks in Costa Rica
- Keyphrase: lunch talks in Costa Rica
- Meta description: Lunch talks in Costa Rica: 232 practical lunch & learn topics in 8 areas, 60 to 90 minutes, onsite or online, tailored to your team. (132 characters)
- Breadcrumb title: Lunch & Learn Talks in Costa Rica

At the push the live page keeps its title ("Lunch Talks"), slug and Yoast title (empty now), and takes the description
and keyphrase.

## Photo slots
| Slot | Where | Ratio | Stand-in | One line |
|---|---|---|---|---|
| IMG-01 | hero, right, the full hero height, fading into the navy on its left | ~3:2 – 2:1 (720 × 474 at 1440, 960 × 474 at 1920) | **8269** `2026/12/about-us-costa-rica-hero.webp` (1344×896: a team round a table, the volcano and green hills through the window; the About page's hero; since 2026-12-16, Tweaks 1 follow-up, user: "Fix the hero image"; was 8211, a square crop whose people sat under the hero's foot fade; not on the leadership draft 11209, which uses 8222, 8227, 8228) | a team at a lunchtime talk in a San José office, salads and drinks on the table, a volcano, green hills and the flag through the window (the mock-up's own scene) |
| BG-02 | facts band backdrop, under a navy fade from the left | ~16:9 | **8202** `customized-corporate-training-costa-rica-arenal-volcano.webp` (1914×822, the Arenal volcano; the Customized page's) | the Arenal volcano above green hills at golden hour, no people; the subject in the right half |
| IMG-03 | Get in Touch, the side card beside the form: the photo above the navy foot (added 2026-12-16, Tweaks 1 follow-up: Columbia's option C) | tall at 1440 (512 × 625), a wide strip at 768 (704 × 240) and on phones | **8271** `2026/12/about-us-who-we-are-costa-rica.webp` (1344×896: a presenter and a team in a bright office; the About page's) | a small team at a lunchtime talk in a bright Costa Rican office, the speaker and listeners near the centre (a subject that survives a tall crop and a wide strip) |

## Sections (the mock-ups' order; layout default = question 1 A)
| # | Section · id | Mock-up | Words and source | Keep / Simplify / Add | Layout · parts · icons |
|---|---|---|---|---|---|
| 1 | Hero · `mlt-hero` | T1 s01 | pill "Lunch & Learn Topic Directory" · **H1 "Lunch & Learn Talks in Costa Rica"** ("in Costa Rica" on the second line, light orange; question 3) · tagline "Short. Relevant. Impactful." · intro "Teams in Costa Rica can choose from a library of 232 practical lunch & learn topics, 60 to 90 minutes each, that build skills, spark new ideas and improve workplace performance." (the mock-up's line with the real count and the hub's minutes) · search "Search topics, keywords or categories…" with suggestions · **Explore All Topics →** (`#mlt-topics`) · **Request a Proposal** (`#mlt-enquire`; the mock-up's "Download Topic List" has no file: question 5) · meta line 232 topics · 60–90 minutes · onsite or online | Keep: pill, H1, tagline, intro, search, two buttons, the photo right · Simplify: — · Add: the meta line (signed-off layout) | photo IMG-01 right (hidden ≤767px); magnifier, arrow icons inline SVG |
| 2 | Area tiles · `mlt-areas` (inside `#mlt-hero`) | T1 s02 | 8 areas (`DESIGN.md` → Areas), each its name + "n topics" | Keep: one icon per area, the tile row · Simplify: the mock-up's 17 tiles → **8** (user, Mauritius 2026-12-08) · Add: each opens its area in §3 | 4 × 2 glass tiles inside the hero (≥768px), 2 columns on phones; Style D icons, white on the area colour |
| 3 | The library · `mlt-topics` | T1 s03 | eyebrow "Explore the library" · H2 "All Lunch & Learn Topics (232)" · "Browse topics by capability, business challenge or workplace need." · search "Search within topics…" · area chips (All + the 8 with counts) · every talk, A–Z, linked (new tab) | Keep: every talk real and linked, the area filter, the search, the coloured card edges · Simplify: the mock-up's area cards with 5 talks + the promo tile → the family catalogue (Czech Republic Tweaks 3, user: 4 columns of fixed-size cards, numbered pages); the promo line "230+ Topics. Countless Learning Possibilities." goes into the facts head · Add: pager, no-match reset | 4 / 2 / 1 columns (1440 / 768 / 375) |
| 4 | Help cards · `mlt-help` | T2 s01 | **Can't find the right topic?** "Tell us what your team needs and we'll help you find the best Lunch & Learn topic for your goals." · **Need a customised topic?** "Content, examples and activities can be tailored to your industry, team and learning objectives." · **Ready to bring learning to your team?** "Let's plan a simple, engaging and high-impact Lunch & Learn for your team in Costa Rica." (the mock-up's lines, lightly re-written) · **Explore Customised Corporate Training →** (`/customized-corporate-training-in-costa-rica/`, page 8098) | Keep: 3 cards, icon + H3 + 2 lines, the centred button and its orange spark strokes · Simplify: — · Add: cards 1 and 3 link to `#mlt-enquire` | 3 / 1 columns; icons: magnifier with books, gear with pencil, team with chart (Style D, the mock-up's colours) |
| 5 | Facts · `mlt-facts` | T2 s02 | head: pill "At a glance", H2 "230+ Topics. Countless Learning Possibilities.", "Short sessions. Practical ideas. Flexible delivery." · **230+** Engaging Topics · **60–90 mins** Short & Convenient (the hub; the mock-up's "30–120" is unpublished) · **Onsite / Online** (the home page's words; the mock-up's "Onsite / Virtual / Hybrid") · Presented by **Industry Experts** (the home page: "expert speakers") · **Practical & Relevant** · **35** Locations Across Costa Rica (the hub's 35 places; replaces "500+ Organisations Trained") · **< 1 Working Day** to Reply (the home page; replaces "50,000+ Professionals Trained": question 6) | Keep: 7 items with icons in tinted circles · Simplify: — · Add: the 8 areas as rows (signed-off layout) | navy band with BG-02; icons: book, stopwatch, laptop, cap, target, map pin, lightning |
| — | Get in Touch · `mlt-enquire` | T2 s03 | H2 "Get in Touch" (orange short rule) · "Have a question or interested in bringing a Lunch & Learn to your team? Send us an enquiry and we'll be happy to help." · **form 11249** "Lunch Talks Hub Enquiry (Costa Rica)" (our fields: Name · Email · Contact Number `cr` · Message · Consent · reCAPTCHA; question 4) · side card "We're Here to Help": "Have a question, need a recommendation or want to discuss a customised Lunch & Learn for your team in Costa Rica? Our team is ready to support you." (the mock-up's) · **+65 6714 6663** (the hub's and the Contact page's number) · contact@knowlesti.sg · costarica.knowlesti.com · four real talks as chips · privacy line without a link (the site's privacy page is a draft) | Keep: form left, help card right, phone / mail / web rows with round icons, the growth bars · Simplify: the 3 badges, the KTI mark and tagline → the signed-off side card (Mauritius Tweaks 1–2); the mock-up's "What Lunch Talk(s)" select → our form's Message · Add: "We reply within 1 working day" | 2 / 1 columns |
| — | Footer | — | the site's own footer (`#colophon`, the global KTI footer), as the leadership page | — | — |

## Open questions (each with the default the build uses)
Settled 2026-12-16 (user: "Approve the defaults"): every question below takes its default.

1. **Layout:** **A** · the newest signed-off lunch layout (Czech Republic live 86, as Greece, Nigeria and Seychelles took
   it: area tiles in a navy hero, the family catalogue, help cards, the facts band, the form with a side card), in the
   Costa Rica mock-ups' colours (default: the user's own choices on the earlier pages; the Costa Rica mock-ups are the
   same design) · **B** · the Costa Rica mock-ups as drawn (17 area tiles, 16 area cards with 5 talks and the promo tile,
   the 7-item facts strip, the badges, the KTI mark and growth chart).
2. **Costa Rican layer:** none beyond the photos (default: the mock-ups draw none; the leadership page owns the green
   hills edge) · or a light one (e.g. a thin blue-white-red flag rule, small tropical leaves).
3. **H1:** "Lunch & Learn Talks in Costa Rica" (default: the product's H1) · or the mock-up's "230+ Lunch & Learn
   Topics for Your Team in Costa Rica". SEO title and breadcrumb follow it.
4. **Form:** **11249** "Lunch Talks Hub Enquiry (Costa Rica)", imported 2026-12-16 (Costa Rica's leadership page has
   no form, so the newest lunch hub form of the family: Greece 9435 as re-exported, localised; "Hub" because form 8154
   "Lunch Talks Enquiry in Costa Rica" serves the talk pages) (default) · or the mock-up's fields (Full Name, Email,
   "What Lunch Talk(s) are you interested in?", goals, consent).
5. **"Download Topic List":** dropped, the second button is **Request a Proposal** (default: no file) · or you supply a
   PDF.
6. **Facts:** "60–90 mins" (the hub) for the mock-up's "30–120"; "35 Locations Across Costa Rica" (the hub's places) and
   "< 1 Working Day to Reply" (the home page) for the unpublished "500+ Organisations Trained" and "50,000+
   Professionals Trained" (default) · or "2,000+ Real User Reviews" (the home page's rating widget) / another published
   figure.
7. **No FAQ** (default: the mock-ups have none) · or 10 questions above Get in Touch.
8. **AI & Digital:** left out (no Costa Rica talk is about AI; the 8 shown areas) (default).
   **Changed 2026-12-16, Tweaks 1** (user: *"Follow Columbia."*): all 17 areas, AI & Digital as Columbia's (`review-notes.md`).
9. **Stand-ins:** hero 8211, facts backdrop 8202 (default) · or others you name.
10. **Prices:** none (default) · or the hub's prices.
11. **Map:** none (the lunch mock-ups show none) (default).
