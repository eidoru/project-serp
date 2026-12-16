# Columbia · Lunch mother page · section map

Approved: 2026-12-16 (user: "Start the next session" after the Intake checkpoint; the 12 open questions take their defaults)

Stage 1, 2026-12-16 (Intake). **Structure:** this page's own lunch mock-ups (`templates/template-1.png`,
`template-2.png`, slices in `templates/sections/`): the checklist's six parts, as Portugal, Mauritius, Czech Republic and
Greece. **Look:** the mock-ups' own palette and type (`DESIGN.md`; product default 2). **Talks:** `talk-catalogue.md`
(**232 talks in 16 areas**, shown as 8; the same talk set as Greece, Czech Republic, Mauritius and Portugal, Greece's
checked areas used row by row; the same 232 links as the backup; all 232 answer 200 with content, no redirects, signed out, one at a time, 2026-12-16). Live hub **595** backed up as
`live-page.json`; the work goes on a **new draft page** (Stage 2: slug `lunch-talks-in-columbia-draft`, title "Lunch &
Learn Talks in Columbia (Draft)"). UK spelling (the mock-ups' and the site's: organisation, customised). **No prices.**
Figures: only Colombia's published ones (the hub: 232 talks, "60-90 minutes", "Our corporate talks are 60 minutes long",
longer "2 hours, 3 hours and even 4 hours", +65 6714 6663; the home page: "Training delivered across Colombia, onsite or
online", "We reply in less than 1 working day"; the leadership page: 38 cities). The hub's long paragraphs, its "For
Booking … email" line and its two WPForms forms (607 download, 609 contact) are not reused.

## SEO
- H1: Lunch & Learn Talks in Columbia
- SEO title: Lunch & Learn Talks in Columbia
- Keyphrase: lunch talks in Columbia
- Meta description: Lunch talks in Columbia: 232 practical lunch & learn topics in 17 areas, 60-minute sessions, onsite or online, tailored to your team. (133 characters; "8 areas" until 2026-12-16)
- Breadcrumb title: Lunch & Learn Talks in Columbia

At the push the live page keeps its title ("Lunch Talks"), slug and Yoast title (empty now: the site default "Lunch Talks
- Knowles Training Institute Columbia"), and takes the description and keyphrase.

## Photo slots
| Slot | Where | Ratio | Stand-in | One line |
|---|---|---|---|---|
| IMG-01 | hero, right, to the page edge, a curved left edge, a green hill swoosh across its foot | ~4:3 | **9865** `2026/11/fear-of-networking-lunch-talk-colombia-santa-marta-lunch-talk.webp` (1913×822: a facilitator leading a lunch talk for six colleagues; the Lunch Talk page's photo, not on the leadership draft 12713, which uses 9906, 9909, 9910, 9913, 9920) | a team at a lunchtime talk in a Bogotá or Medellín office, boxed lunches and coffee on the table, towers and the Colombian flag through the window (the mock-up's own scene) |
| BG-02 | facts band backdrop, under a navy fade from the left | ~16:9 | **9915** `2026/12/cocora-valley-wax-palms.webp` (1344×896, wax palms over the Cocora Valley; not on the leadership draft) | the Cocora Valley's wax palms on green hills, or Medellín across the valley at dusk, no people; the subject in the right half |
| IMG-03 | Get in Touch side card, the photo above its navy foot (added 2026-12-16, Tweaks 2, user: "Option C") | ~0.8:1 at desktop (512 × 625), ~2.9:1 on phones (704 × 240 at 768, 339 × 240 at 375) | **9908** `2026/12/about-us-who-we-are-colombia.webp` (1344×896: five colleagues at a round-table discussion; the About page's photo) | a small team enjoying a lunch & learn round a table in a Colombian office, faces in the upper-middle so both crops keep them |

## Sections (the mock-ups' order; layout default = question 1 A)
| # | Section · id | Mock-up | Words and source | Keep / Simplify / Add | Layout · parts · icons |
|---|---|---|---|---|---|
| 1 | Hero · `mlt-hero` | T1 s01 | pill "Lunch & Learn Topic Directory" · **H1 "Lunch & Learn Talks in Columbia"** ("in Columbia" on the second line, question 3) · tagline "Short. Relevant. Impactful." · intro "Teams across Colombia can choose from a library of 232 practical lunch & learn topics: 60-minute talks (longer on request) that inform, engage and give your people ideas they can use straight away." (the mock-up's line with the hub's count and minutes; "the Columbia" fixed) · search "Search topics, keywords or categories…" with suggestions · **Explore All Topics →** (`#mlt-topics`) · **Request a Proposal** (`#mlt-enquire`; the mock-up's "Download Topic List" has no file: question 4) | Keep: pill, H1, tagline, intro, search, two buttons, the photo right · Simplify: — · Add: — | photo IMG-01 right (hidden ≤767px); magnifier, arrow icons inline SVG |
| 2 | Area cards · `mlt-areas` (inside `#mlt-hero`) | T1 s02 | 8 areas (`DESIGN.md` → Areas), each its name + "n topics" | Keep: one icon per area on a tint tile, the white panel · Simplify: the mock-up's 17 tiles → **8** (user, Mauritius 2026-12-08; question 5) · Add: each opens its area in §3 | 4 × 2 white cards over the hero's foot (≥768px), 2 columns on phones; Style D icons in `AREA` colours |
| 3 | The library · `mlt-topics` | T1 s03 | H2 "All Lunch & Learn Topics" (amber rule) · "Browse topics by capability, business challenge or workplace need." · search "Search within topics (e.g. leadership, communication, productivity)…" · the 8 areas with counts + All · every talk, A–Z, numbered, linked (new tab) | Keep: every talk real and linked, the area filter, the search · Simplify: the mock-up's area cards with 5 talks + the promo tile → the signed-off directory list (areas left, 8 rows a page); the promo line "230+ Topics. Countless Learning Possibilities." goes into the facts head · Add: pager, no-match reset | 3 / 2 / 1 columns of rows (1440 / 768 / 375) |
| 4 | Help cards · `mlt-help` | T2 s01 | **Can't find the right topic?** "We can help your team in Colombia shortlist the Lunch & Learn topics that fit." · **Need a customised topic?** "We can tailor a topic to your business needs, industry context or audience." · **Ready to bring learning to your team?** "We can arrange a practical session for your team in Colombia, onsite or online." (the mock-up's lines, "your Columbia team" made natural; "onsite, virtual or hybrid" → the home page's "onsite or online") · **Explore Customised Corporate Training →** (`/customized-corporate-training-in-colombia/`, page 9758) | Keep: 3 cards, icon + H3 + 2 lines, the centred button · Simplify: — · Add: cards 1 and 3 link to `#mlt-enquire` | 3 / 1 columns; icons: magnifier (green), sliders (amber), people (purple) |
| 5 | Facts · `mlt-facts` | T2 s02 | head: pill "At a glance", H2 "230+ Topics. Countless Learning Possibilities.", "Short sessions. Practical ideas. Flexible delivery." · **230+** Engaging Topics · **60 mins** Short & Convenient (the hub; longer on request: the mock-up's "30–120 mins" is not published here) · **Onsite / Online** (the home page's words; the mock-up's "Virtual / Hybrid") · Presented by **Industry Experts** · **Practical & Relevant** · **38** Cities Across Colombia (the leadership page's city list; replaces "500+ Organisations Trained", published nowhere) · **1 working day** Reply time (the home page; replaces "50,000+ Professionals Trained", published nowhere) (question 6) | Keep: 7 items with icons · Simplify: — · Add: the 8 areas as rows (signed-off layout) | navy band with BG-02; icons: stack, clock, laptop, cap, target, map pin, chat |
| — | Get in Touch · `mlt-enquire` | T2 s03 | H2 "Get in Touch" · "Let's talk about Lunch & Learn sessions for your team in Colombia and how we can support its growth." · **form 12858** "Lunch Talks Hub Enquiry (Colombia)" (our fields: Name · Email · Contact Number `co` · Message · Consent · reCAPTCHA; question 8) · panel "We're Here to Help": "Have a question or need advice on the right Lunch & Learn topics for your team? Reach out and we'll be happy to help." · **+65 6714 6663** (the hub's and the Contact page's number) · contact@knowlesti.sg · columbia.knowlesti.com (the mock-up's "www.knowlesti.sg" → the domain's own) · four real talks as chips · privacy line without a link (the site has no privacy page) | Keep: form left, help panel right, phone / mail / web rows · Simplify: the badges, the bar chart and the KTI mark → the signed-off navy card (Mauritius Tweaks 1–2) · Add: "We reply within 1 working day" | 2 / 1 columns; a green hill swoosh along the card's foot |
| — | Footer | T2 s03 (none drawn) | the site's own footer (`#colophon`, the global KTI footer), as the leadership page | — | — |

## Open questions (each with the default the build uses) · all settled at the sign-off, 2026-12-16 (`review-notes.md`)
1. **Layout:** **A** · the signed-off lunch layout of Mauritius / Portugal, as Czech Republic and Greece took it (8 area
   cards in the hero, the directory list, help B2, facts band "E", navy contact card), in the Colombian mock-ups'
   colours (default: the user's own choices on the earlier pages; these mock-ups are the same design) · **B** · the
   mock-ups as drawn (17 area tiles, area cards with 5 talks and the promo tile, the 7-item facts strip, the badges, bar
   chart and KTI mark) · **C** · Qatar's lunch page (the kit layout with all 17 areas in rows of 9, its library filter
   row and pager).
2. **No country layer:** the mock-ups' hill swooshes only, no drawn landmarks (default) · or a light one, as Greece's
   meander (you name the motif).
3. **H1 and spelling:** "Lunch & Learn Talks in Columbia" (default: the product's H1 in the spelling of the domain, its
   hub and the leadership page) · or "… in Colombia" (the country's spelling, used by the footer, the Customized page and
   every Forminator form) · or the mock-up's "230+ Lunch & Learn Topics for Your Team in Columbia". SEO title and
   breadcrumb follow it. Running text says "Colombia" (the country) either way, as the leadership draft does.
4. **"Download Topic List":** dropped, the second button is **Request a Proposal** (default: no file) · or you supply a
   PDF.
5. **Areas:** → **all 17** on the whole page and Qatar's library with Pager B (user, 2026-12-16: *"Library must be based on Qatar Lunch Talks Topics"*, then "17 areas, whole page", "B · minimal numbers"; rows 2–3 below are the first build). Was: **8** merged areas (default, as Greece) · or all of the mock-ups' areas (16 with talks; AI & Digital has
   none unless it takes Qatar's 6 talks from Technology and Sales, as Qatar Tweaks 3).
6. **Facts:** "60 mins" (the hub) for "30–120 mins"; "38 Cities Across Colombia" and "1 working day reply" for the
   unpublished "500+ Organisations" and "50,000+ Professionals" (default) · or real figures you send.
7. **Look against the leadership page:** navy-led with amber (the mock-ups' own; the leadership draft is green-led with
   yellow) (default) · or another primary.
8. **Form:** **12858** "Lunch Talks Hub Enquiry (Colombia)", imported 2026-12-16 (Qatar's lunch hub form 92480 localised:
   Colombia has no leadership form; "Hub" because form 9854 "Lunch Talks Enquiry in Colombia" serves the talk pages)
   (default) · or the mock-up's fields (Full Name, Email, "What Lunch Talk(s) are you interested in?", goals, consent).
   reCAPTCHA keys: the site's Forminator CAPTCHA settings are not checked yet (the other forms show one, Stage 2 checks).
9. **No FAQ** (default: the mock-ups have none) · or 10 questions above Get in Touch.
10. **Stand-ins:** hero 9865, facts backdrop 9915 (default) · or others you name (the hub's own 281 is 2560×1707, the
   2024 lunch photo).
11. **Prices:** none (default) · or the hub's prices.
12. **Map:** none (the lunch mock-ups show none) (default).
