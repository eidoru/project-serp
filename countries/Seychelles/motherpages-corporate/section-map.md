# Seychelles · Corporate mother page · section map

Approved: 2026-12-04 (user: section map approved, every default)

Stage 1, 2026-12-04 (Intake, session *MP Corporate Training · 1 Intake*). **No mock-ups** for this product. **Look and
order:** the user's reference, the live **Seychelles leadership mother page** (page 10624,
https://seychelles.knowlesti.com/leadership-training-courses-in-seychelles/; user 2026-12-04: "Follow its look and feel";
"look: from the live leadership page"). It is the leadership family's page in Seychelles colours, with **no practice and
no insights section, no enquiry form and no map**. Built outside this project, so the build reads **that page itself**
(`countries/Seychelles/motherpages-leadership/reference-10624.html`: its stylesheets, icons and markup; `DESIGN.md`).
*(Until the Stage 2 redo of 2026-12-04 this said "the leadership starter's parts recoloured"; the user rejected that look.)* Sections:
`products/motherpages-corporate/rules/corporate-checklist.md`, less practice and insights. Courses: `course-catalogue.md`
(**280 courses in 14 categories**, 281 listings; checked against the backup and every link, 2026-12-04). Live hub **28**
backed up as `live-page.json`; the work goes on a **new draft page** (Stage 2: slug
`corporate-training-courses-in-seychelles-draft`, title "Corporate Training Courses in Seychelles (Draft)"). Form
**15052** "Corporate Enquiry (Seychelles)" (user: "form: copy of lunch form 15051"). **No map** (user: "map: none, as the
leadership page"). UK spelling (the leadership page's: organisations, customised). Demonym *Seychellois*. Every section
except the hero: eyebrow + H2 with an accent second half + intro, no section numbers. The live hub's own words (its intro,
"combining learning with a paradise setting") are not reused.

## SEO
- H1: Corporate Training Courses in Seychelles
- SEO title: Corporate Training Courses in Seychelles
- Keyphrase: corporate training courses in Seychelles
- Meta description: Corporate training courses in Seychelles: 280 practical courses in 14 categories, delivered onsite or virtually and customised to your team. (140 characters)
- Breadcrumb title: Corporate Training Courses in Seychelles
- Draft: title "Corporate Training Courses in Seychelles (Draft)", slug `corporate-training-courses-in-seychelles-draft`

The live hub today (backup, 2026-12-04): WordPress title "Corporate Courses", slug `corporate-training-courses-seychelles`,
Yoast title "Corporate Training Courses in Seychelles", description *"Elevate your team's skills … combining learning with
a paradise setting."*, no keyphrase, no breadcrumb title. At the push it keeps its title, slug and Yoast title and takes
the draft's description and keyphrase (open question 6).

## Photos (stand-ins at Stage 2; none of the leadership page's 15045–15047 or the lunch page's 12317 / 12318 / 12301)
| Slot | Where | Stand-in | Scene for Stage 4 (first guess) |
|---|---|---|---|
| IMG-01 | §1 hero, right | **12302** (facilitator with a team, 2560×918; Tweaks 1, was 12293, a 1254px square: blurred) | a mixed team of Seychellois professionals in a bright Victoria training room, the green hills of Mahé through the window |
| IMG-02 | §19 CTA band | **12281** (colleagues planning, 1254×1254) | a facilitator with a small group at a table, mid-discussion, sea light from a terrace |
| IMG-03 | §11 local, beside the delivery cards (the leadership page's context photo) | **12280** (two professionals, Mahé hills and the marina, 1536×1024; Tweaks 1, was 12283 La Digue coast) | a Mahé coastline or a Victoria street, no people needed (the leadership page uses a beach) |
| IMG-04 | enquiry side, **Option B only** (Tweaks 1 options; gone if A or C is picked) | **12282** (proposal review, 1536×1024) | a manager reading a training proposal at a desk, sea light |

## Sections (the Seychelles leadership page's order)
| # | id | Copies (leadership section · Seychelles head) | Words from |
|---|---|---|---|
| 1 | `mc-hero` | hero | new: eyebrow "Corporate training for Seychellois organisations" · H1 (two lines, "in Seychelles" in the accent) · "Build skilled teams. Drive real business results." · intro naming the range and "280 courses in 14 categories" · **Browse all 280 courses** → `#mc-catalogue` · **Request a proposal** → `#mc-enquire` · 4 fact chips (280 courses in 14 categories · onsite, virtual or blended · delivered across Seychelles · customised) · IMG-01 |
| 2 | `mc-what` | what is · "About corporate training" | leadership wording re-written for corporate training: 3 paragraphs · 4 cards (Build core skills · Work better together · Serve customers · Lead and improve) · 6 facts, duration "Short workshops to multi-day programmes" (no invented figure) |
| 3 | `mc-problems` | problems · "What are you trying to improve in your team?" | 6 manager problems → one real course each (as Nigeria): Writing Effective Emails · Handling Difficult Customers · Teamwork Communication · Personal Productivity · Dealing with Workplace Conflict · Learning to Lead · band → `#mc-enquire` |
| 4 | `mc-popular` | featured | the starter's six (as Nigeria): Business Writing · Delivering Service Excellence · Time Management · Project Management Skills · Team Building · Sales Skills |
| 5 | `mc-catalogue` | browse all · "Course directory" | All + 14 buttons with counts, 280 courses A–Z, numbered per view, paged, search, empty-search reset; `#elementor-tab-title-2331`…`23314` open their category (no page links them today, 2026-12-04; kept for old bookmarks) |
| 6 | `mc-pathways` | who it's for | 3 audiences, 3 real courses each (as Nigeria): Every employee (Active Listening · Business Etiquette · Goal Setting Skills) · Teams & front-line staff (Team Building · Resolving Team Conflict · Delivering Service Excellence) · Managers & leaders (Transforming a Manager to Leader · Performance Management · Leading Effective Change); intro links the leadership mother page; no level legend |
| 7 | `mc-compare` | compare | 4 real courses from 4 categories (the starter's), first row = the category |
| 8 | `mc-journey` | journey | Assess · Build · Collaborate · Apply · Sustain · "Outcomes" (6 lines, aims, no figures) |
| 9 | `mc-skills` | skills | 6 skill cards (Core skills · Team skills · Leadership, 2 each) · band → `#mc-catalogue` |
| 10 | `mc-applications` | applications | 6 functions (operations · sales & marketing · customer service · HR & people · project teams · management), 4 bullets each · band → `#mc-enquire` |
| 11 | `mc-local` | "Corporate training in Seychelles" (the Seychelles page's *in the Seychelles context*) | 4 delivery cards · **IMG-03 instead of the map** · places: "across Mahé, Praslin and La Digue, including Victoria, Beau Vallon and Anse Royale" (from the 25 cities in `DOMAIN.md`) |
| 12 | `mc-delivery` | how delivered | Understand · Contextualise · Learn · Practise · Apply · "What you can expect" (8) |
| 13 | `mc-formats` | formats | 6 rows (lunch & learn · half-day · 1-day · 2-day · multi-session · custom programme), no prices · band → `#mc-enquire` |
| 14 | `mc-custom` | standard vs customised | 5 + 5 lists, 5 steps · band → `/customized-corporate-training-in-seychelles/` |
| 15 | `mc-facilitators` | facilitators | 6 criteria ("experienced facilitators", no claim they are Seychellois) · band → `#mc-enquire` |
| 16 | `mc-testimonials` | "What our participants say" | the leadership page's 3 real knowlesti.sg reviews, word for word (FrieslandCampina Development Centre AMEA · ITOL ASIA · Nanyang Polytechnic; logos 12267–12269 on this site) |
| 17 | `mc-related` | related topics | Leadership Training Courses in Seychelles (`/leadership-training-courses-in-seychelles/`) · Customized Corporate Training in Seychelles (`/customized-corporate-training-in-seychelles/`) · Lunch Talks in Seychelles (`/lunch-talks-seychelles/`) |
| 18 | `mc-faq` | FAQ | 10 questions, two columns, one open at a time (as Nigeria; "where and how in Seychelles": Mahé, Praslin, La Digue, live online) · "within 1 working day" · no prices |
| 19 | `mc-cta` | CTA band | "Build a more capable team across your organisation" · **Request a proposal** · **Browse all 280 courses** · IMG-02 |
| — | `mc-enquire` | enquiry (the leadership family's block; the Seychelles page has none) | form card with `[forminator_form id="15052"]` + deep panel (280 courses · 14 categories · 3 ways to train; what happens next, 4 steps; contact@knowlesti.sg; no phone line: the site publishes none) · privacy line without a link (no privacy page) |
| — | — | footer | not built: the site's own Elementor footer |

Left out (the Seychelles leadership page has neither): **practice** (example programmes) and **insights**.

## Open questions (the build uses the default)
1. **Category lines**: Nigeria's 14 one-line descriptions (`course-catalogue.md`). Default: **as written**.
2. **Popular six, problems, pathways, compare**: Nigeria's picks (every course exists here). Default: **as Nigeria**.
3. **Stand-in photos**: **12302** hero, **12281** CTA, **12280** local (Tweaks 1; **12282** in enquiry Option B). Stage 4 only on the user's word.
4. **Course names**: five aligned (Memory Mastery, Cultural Sensitivity Business, Search Engine Optimisation (SEO),
   Developing a Lunch and Learn Talk Programme, Job Interview Preparation Skills). Default: **as in the catalogue**.
5. **Parts the Seychelles page draws its own way**: ~~the starter's parts in the Seychelles colours~~ → **settled
   2026-12-04 (user, Stage 2 redo): every part is the Seychelles leadership page's own** (`DESIGN.md`).
6. **At the push**: the live page keeps its title "Corporate Courses", slug and Yoast title; takes the draft's meta
   description and keyphrase (default, as Nigeria).
7. **The enquiry block**: kept with form 15052, after the CTA (default; the leadership page has none and links
   `/contact/`).
8. **reCAPTCHA keys**: whether this site has them set is for the user to check (Forminator → Settings → CAPTCHA).
