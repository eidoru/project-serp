# Nigeria · Corporate mother page · section map

Approved: 2026-12-03 (user: "Start the next session" at the section-map checkpoint; every open question takes its default)

Stage 1, 2026-12-03. **No mock-ups** (user, 2026-12-03): the look is the Nigeria leadership mother page
(`countries/Nigeria/motherpages-leadership/build-page.py`, read at build time by `shared/tools/kti_mother.py`); the
sections are `products/motherpages-corporate/rules/corporate-checklist.md`. Courses: `course-catalogue.md` (**280 courses
in 14 categories**, 281 listings; checked against the backup and every link, 2026-12-03). Live hub 120 backed up as
`live-page.json`; the work goes on a **new draft page** (Stage 2: slug `corporate-training-courses-in-nigeria-draft`,
title "Corporate Training Courses in Nigeria (Draft)"). Form **11870** "Corporate Enquiry (Nigeria)". UK spelling. Every
section except the hero: eyebrow + H2 with an accent second half + intro (the leadership head), no section numbers.
The live hub's intro (written for Austria: Vienna, the Alps) is not reused anywhere.

A local test build of the starter with this catalogue passes `check-page.py` (2026-12-03: 20 sections, 280 courses).

## SEO
- H1: Corporate Training Courses in Nigeria
- SEO title: Corporate Training Courses in Nigeria
- Keyphrase: corporate training courses in Nigeria
- Meta description: Corporate training courses in Nigeria: 280 practical courses in 14 categories, delivered onsite or virtually and customised to your team. (137 characters)
- Breadcrumb title: Corporate Training Courses in Nigeria

The draft uses the H1 alone as its SEO title. At the push the live page keeps its own Yoast title and takes the draft's
meta description and keyphrase, as the leadership page did (open question 6).

## Photos (stand-ins at Stage 2: `DOMAIN.md` → Stand-in images; different from the leadership page's 8442 and 8501)
| Slot | Where | Stand-in | Scene for Stage 4 (first guess) |
|---|---|---|---|
| IMG-01 | §1 hero, right, faded | **8490** (21st-century hero, 1672×941) | a mixed team of Nigerian professionals in a bright Lagos workshop |
| IMG-02 | §18 CTA band | **8448** (Customized workshop, 1448×1086) | a facilitator with a small group at a table, mid-discussion |

## Sections
| # | id | Copies (leadership section) | Words from |
|---|---|---|---|
| 1 | `mc-hero` | hero | new: eyebrow "Corporate training for Nigerian organisations" · H1 (two lines, "in Nigeria" in the accent) · "Build skilled teams. Drive real business results." · intro naming the range and "280 courses in 14 categories" · **Browse all 280 courses** → `#mc-catalogue` · **Request a proposal** → `#mc-enquire` · 4 fact chips · IMG-01 |
| 2 | `mc-categories` | featured cards | the catalogue: 14 cards (icon, "n courses", name, the category line) opening their category below · a 15th card *Not sure where to start?* → `#mc-enquire` |
| 3 | `mc-catalogue` | area list + paged list | the catalogue: All + 14 buttons with counts, 280 courses A–Z, numbered per view, paged (11 rows), search, empty-search reset; `#elementor-tab-title-2011`…`20114` open their category (the footer's "View All Categories" and the leadership page's related cards keep working) |
| 4 | `mc-popular` | featured | the starter's six, 6 categories: Business Writing (Communication) · Delivering Service Excellence (Customer Service) · Time Management (Personal Development) · Project Management Skills (Organisational Skills) · Team Building (Teamwork) · Sales Skills (Sales); lines new, one each |
| 5 | `mc-what` | what is | leadership wording re-written for corporate training: 3 paragraphs · 4 cards (Build core skills · Work better together · Serve customers · Lead and improve) · 6 facts, duration "Short workshops to multi-day programmes" (no invented figure) |
| 6 | `mc-problems` | problems | new, 6 manager problems → one real course each: Writing Effective Emails · Handling Difficult Customers · Teamwork Communication · Personal Productivity · Dealing with Workplace Conflict · Learning to Lead · band → `#mc-enquire` |
| 7 | `mc-pathways` | pathways | 3 audiences, 3 real courses each: Every employee (Active Listening · Business Etiquette · Goal Setting Skills) · Teams & front-line staff (Team Building · Resolving Team Conflict · Delivering Service Excellence) · Managers & leaders (Transforming a Manager to Leader · Performance Management · Leading Effective Change); intro links the leadership mother page; no level legend |
| 8 | `mc-applications` | applications | leadership wording widened to 6 functions (operations · sales & marketing · customer service · HR & people · project teams · management), 4 bullets each · band → `#mc-enquire` |
| 9 | `mc-delivery` | delivery | the leadership 5 steps (Understand · Contextualise · Learn · Practise · Apply) · "What you can expect" (8) |
| 10 | `mc-formats` | formats | the leadership 6 rows (lunch & learn · half-day · 1-day · 2-day · multi-session · custom programme), no prices · band → `#mc-enquire` |
| 11 | `mc-custom` | standard vs customised | the leadership lists (5 + 5) and 5 steps · band → `/customized-corporate-training-in-nigeria/` |
| 12 | `mc-facilitators` | facilitators | the leadership 6 criteria ("experienced facilitators", no claim they are Nigerian) · band → `#mc-enquire` |
| 13 | `mc-practice` | practice | 3 **example programmes** (sector only, e.g. a retail banking organisation lifting service standards across branches), no company names or results; the intro says they are illustrations |
| 14 | `mc-related` | related topics | the 3 real pages: Leadership Training Courses in Nigeria · Customized Corporate Training in Nigeria · Lunch Talks in Nigeria |
| 15 | `mc-testimonials` | testimonials | the leadership page's 3 real knowlesti.sg reviews, word for word (FrieslandCampina Development Centre AMEA · ITOL ASIA · Nanyang Polytechnic) |
| 16 | `mc-trust` | logo strip | the 8 logos of the published reviews page, moving strip, link to knowlesti.sg's reviews page |
| 17 | `mc-local` | in Nigeria | 4 delivery cards · the country's one map (`countries/Nigeria/map/`, borders approved 2026-12-02) · the 34 cities from `DOMAIN.md` |
| 18 | `mc-cta` | CTA band | "Build a more capable team across your organisation" · **Request a proposal** · **Browse all 280 courses** · IMG-02 |
| 19 | `mc-faq` | FAQ | 10 questions, two columns, one open at a time: what corporate training is · which courses (280 in 14) · who it is for · choosing · customising · combining courses · live online vs onsite · where and how in Nigeria · what happens after an enquiry ("within 1 working day") · duration and cost (no prices) |
| — | `mc-enquire` | enquiry | the leadership enquiry block: form card with `[forminator_form id="11870"]` + deep panel (280 courses · 14 categories · 3 ways to train; what happens next, 4 steps; email; no phone line) · privacy line without a link (no privacy page) |
| — | — | footer | not built: the site's own Elementor footer (the global KTI footer) |

## Category names and lines (`course-catalogue.md`)
Names: the hub's tab titles without "Training Courses in Nigeria", tidied: Career Skills · Communication Skills ·
Conflict Resolution & Mediation (hub: "Meditation", a typo) · Customer Service · Facilitation, Teaching & Learning ·
Leadership · Mentoring & Coaching · Marketing · Organisational Skills (hub: "Organisational Level") · Personal
Development · Problem Solving & Decision Making · Sales · Strategy Tools · Teamwork & Collaboration. Each has one new
line (in the catalogue under its heading).

## Open questions (the build uses the default; all settled with their defaults at the sign-off, 2026-12-03)
1. **Category lines**: the 14 new one-line descriptions in `course-catalogue.md`. Default: **as written**.
2. **Popular six** (§4): default **the starter's six** above (user's kickoff: "as the starter picks").
3. **Stand-in photos**: default **8490** (hero) and **8448** (CTA), different from the leadership page's. Stage 4 only
   on the user's word.
4. **Corporate form subject**: default *Corporate Training Enquiry (Nigeria)* on form 11870 (imported 2026-12-03). Its
   sender stays **it@ssgc.group**, as on the leadership form 11723 and the Customized form 8531, although `DOMAIN.md`
   names clyde@ssgc.group as the WP Mail SMTP sender: default **keep it@** (the forms on this site that already work).
5. **Course names**: four names follow the course page's own title or UK spelling (Cultural Sensitivity Business,
   Business Succession Planning, Search Engine Optimisation (SEO), Developing a Lunch and Learn Talk Programme);
   course page titles with typos (Emphatic Listening, Woman in Leadership) are not copied. Default: **as in the
   catalogue**.
6. **At the push**: the live page keeps its own Yoast title and takes the draft's meta description and keyphrase
   (default, as the leadership page).
7. **Draft title**: "Corporate Training Courses in Nigeria (Draft)", slug `corporate-training-courses-in-nigeria-draft`.
