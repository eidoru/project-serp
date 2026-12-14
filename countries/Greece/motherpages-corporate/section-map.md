# Greece · Corporate mother page · section map

Approved: 2026-12-14 (user: *"I know the leadership pages isn't finished yet, but I want you to work on this as fast as
you can."* = go through to the build; every open question takes its default).

Stage 1, 2026-12-14 (Intake, session *MP Corporate Training · 1 Intake*). **No mock-ups** for this product. **Look:** the
**Greece leadership mother page, live 5705** (product default 1), section by section, in its own final parts (after its
Tweaks 2–6 picks) and finish (`DESIGN.md`): light cream hero with the photo fading in on the right and 4 fact tiles,
Source Serif 4 heads with the coral second half, a solid light tone per section (the leadership page's, by section id),
navy card bands, two-tone Style D icons, the navy CTA, the site's own footer, **no form**. Sections:
`products/motherpages-corporate/rules/corporate-checklist.md` (all 21; the leadership page has every one), in its order.
Courses: `course-catalogue.md` (**280 courses in 14 categories**, 281 listings; checked against the backup, 2026-12-14).
Live hub **47** backed up as `live-page.json`; the work goes on a **new draft page** (Stage 2). UK spelling (organisation,
programme, customised). Demonym *Greek*. No section numbers.

## Where the words come from
1. **The checklist** (`corporate-checklist.md`): what each section must hold.
2. **The live hub 47** (`live-page.json`): the **280 courses** and 14 categories (`course-catalogue.md`) · the **40
   places** (`DOMAIN.md` → Cities: §11, §20) · "we will get back to you in less than 1 working day" (§12, §20) · courses
   "can be contextualized to meet your organization's training needs" (§2, §12, §20; UK spelling). **Not used:** its
   prose ("the bustling realm of Greek commerce", "pillars of professional development"), "give us a call", the Singapore
   office address, WPForms.
3. **The leadership page 5705:** the wording of every section that is the same (re-written for corporate training as a
   whole), its facts (half a day to 5 days, onsite / virtual / blended, the format durations), its 3 real reviews, the
   map and its 4 cities.
4. **Portugal's corporate page** (the same 280-course set): the problem, popular, pathway and compare picks, the
   applications, the practice examples, the insights, the 10 FAQs. New copy only to fill a gap.

## SEO
- H1: Corporate Training Courses in Greece
- SEO title: Corporate Training Courses in Greece
- Keyphrase: corporate training courses in Greece
- Meta description: Corporate training courses in Greece: 280 practical courses in 14 categories, delivered onsite or virtually and customised to your team.
- Breadcrumb title: Corporate Training Courses in Greece
- Draft: title "Corporate Training Courses in Greece (Draft)", slug `corporate-training-courses-in-greece-draft`

The live hub today: title and Yoast title "Corporate Training Courses in Greece", a Yoast description, no keyphrase, no
breadcrumb title. At the push it keeps its title, slug and Yoast title and takes the draft's description, keyphrase and
breadcrumb title (Q6).

## Photos (stand-ins at Stage 2: neither is on the leadership or lunch pages)
| Slot | Where | Stand-in | Scene for Stage 4 (first guess) |
|---|---|---|---|
| IMG-01 | §1 hero, right (fades into the cream) | **7054** `corporate-skills-at-work-greece.webp` (1600 × 900; Tweaks 1, user: 7059 = the lunch hub's 7052 re-uploaded) | a mixed team of Greek professionals in a bright Athens training room |
| BG-01 | §21 CTA, right | **7061** `looking-for-corporate-training-courses-in-greece-1.webp` (1800 × 900) | a facilitator and a small team in a Thessaloniki meeting room, sea light |

(The leadership page: hero 7001, CTA 7039; the lunch draft: 62, 7006. 7052 / 7055 are earlier uploads of the same two
corporate photos.)

## Sections (the leadership page's order and final parts)
| # | id | Copies (leadership part) | Words |
|---|---|---|---|
| 1 | `mc-hero` | §1 light hero, 4 fact tiles in a white strip | eyebrow "Corporate training for Greek organisations" · H1, "in Greece" in the accent · "Build skilled teams. Drive real business results." · intro with "280 courses in 14 categories" · **Browse all 280 courses** → `#mc-catalogue` · **Help me choose a course** → `/contact/` · tiles 280 courses · Every team · 3 formats · Customised · IMG-01 |
| 2 | `mc-what` | §2 Nigeria's: intro + 4 numbered capability cards, 6 facts in a glass strip, the available-courses line | Build core skills · Work together · Serve customers · Lead and improve · facts incl. **half a day to 5 days**, onsite / virtual / blended |
| 3 | `mc-problems` | §3 6 cards + **card band** | Writing Effective Emails · Handling Difficult Customers · Teamwork Communication · Personal Productivity · Dealing with Workplace Conflict · Learning to Lead · band "Not sure which course is right?" → `/contact/` |
| 4 | `mc-featured` | §4 pick A: numbered index, 2 × 3 | Business Writing · Delivering Service Excellence · Time Management · Project Management Skills · Team Building · Sales Skills (audience + **category** chip) |
| 5 | `mc-catalogue` | the product's directory in the leadership page's `pt-dir` parts (`DESIGN.md` → The course directory) | search · All + 14 categories with counts · 280 courses A–Z, numbered per view, 2 columns, paged · `#elementor-tab-title-1921`…`19214` (and `-content-`) open their category (the leadership page's §19 links six of them) |
| 6 | `mc-pathways` | §6 Tweaks 4 B: one road 1–9 in three stretches, **category** chips for level chips | Every employee (Active Listening · Business Etiquette · Goal Setting Skills) · Teams & front-line staff (Team Building · Resolving Team Conflict · Delivering Service Excellence) · Managers & leaders (Transforming a Manager to Leader · Performance Management · Leading Effective Change); a link to the leadership page |
| 7 | `mc-compare` | §7 Nigeria's: 4 cards with navy heads, shared rows | Business Writing · Delivering Service Excellence · Time Management · Creative Problem Solving Skills; rows Category · When to choose · Main purpose · Best for |
| 8 | `mc-journey` | §8 Nigeria's: 5 one-row steps + the outcomes card (no vignette slot) | Assess · Build · Collaborate · Apply · Sustain · "Your people become better able to" (6, no figures) |
| 9 | `mc-skills` | §9 pick B: tinted tiles + **card band** | 6 skills tagged Core skills · Team skills · Leadership · band "From knowledge to capability" → `#mc-catalogue` |
| 10 | `mc-applications` | §10 pick B: navy-headed cards + the centred button row | Operations · Sales & marketing · Customer service · HR & people · Project teams · Management · "Discuss your use cases" → `/contact/` |
| 11 | `mc-local` | §11 pick A: map-led (the country's one map, 4 cities), the 4 points | 280 courses · 40 places across Greece · Industry-relevant examples · Working across cultures · Local workplace context · Regional reach |
| 12 | `mc-delivery` | §12 Tweaks 3 B: number tiles + the promises card | Understand · Contextualise · Learn · Practise · Apply · 8 promises incl. "A reply within 1 working day" |
| 13 | `mc-formats` | §13 Tweaks 4 B: duration cards + **card band** | Lunch and learn 45–90 minutes · Half-day 3–4 hours · 1-day 6–7 hours · 2-day · Multi-session 3–8 sessions · Custom programme; no prices · band → `/contact/` |
| 14 | `mc-custom` | §14 pick A: split card, the 5 ways | standard 5 · customised 5 · Contextualise · Personalise · Localise · Align · Measure · **Discuss customised training** → the Customized page |
| 15 | `mc-facilitators` | §15 6 small cards + the italic line | 6 criteria; "experienced facilitators", no claim they are local |
| 16 | `mc-testimonials` | §16 3 quote cards + "Read all reviews" | the leadership page's 3 real knowlesti.sg reviews, word for word: Alexandra Hospital · Singapore Police Force · Gammon Construction |
| 17 | `mc-practice` | §17 pick A: icon-headed cards, 4 rows | 3 **example programmes** (Manufacturing · Financial services · Tourism & hospitality), said to be illustrations; no results claimed |
| 18 | `mc-insights` | §18 5 cards | 5 short ideas; the last: good practice applied in Greece |
| 19 | `mc-related` | §19 pick A link list, **3 in one row** (own layer) | "More ways to train": Leadership Training Courses in Greece · Customized Corporate Training in Greece · Lunch & Learn Talks in Greece |
| 20 | `mc-faq` | §20 two columns of five | 10, closed, one open at a time; "within 1 working day"; no prices |
| 21 | `mc-cta` | §21 navy CTA, photo right, 4 points across | "Build a more capable team across Greece" · **Explore all 280 courses** → `#mc-catalogue` · **Get a recommendation** → `/contact/` · BG-01 |
| — | ~~`mc-enquire`~~ | **none** (as the leadership page since its Tweaks 5) | every enquiry button → `/contact/` (34); ONE Elementor HTML widget |
| — | footer | the site's own footer (`data-site-footer`) | |

Card bands: §3 · §9 · §13 (the leadership page's); §10's row is a plain centred row (U39).

## Open questions (the build uses the default; settled at approval, 2026-12-14)
1. **Category lines**: Portugal's (= Mauritius' = Seychelles' = Nigeria's) 14 one-line descriptions. Default: **as written**.
2. **Problems, popular six, pathways, compare**: Portugal's picks (every course exists here). Default: **as above**.
3. **Stand-in photos**: hero **7059** (→ **7054** at Tweaks 1, user), CTA **7061**. Stage 4 only on the user's word.
4. **Course directory**: the product's directory in the leadership page's `pt-dir` parts. Default: **as described**.
5. **Course names**: four aligned as Portugal (Cultural Sensitivity Business, Job Interview Preparation Skills, … Programme,
   Search Engine Optimisation (SEO)); the site footer's 11 links the parse read into the last tab left out.
6. **At the push**: the live hub keeps its title, slug and Yoast title; takes the draft's meta description, keyphrase and
   breadcrumb title.
7. **Enquiry form**: none, as the leadership page (default; no form imported). Alternative: the product default, a
   "Corporate Enquiry (Greece)" form copied from 9422 and an enquiry section before the CTA.
8. **Map**: the country's one map in §11, as the leadership page.
9. **Look source**: the live leadership page's stylesheet as served (`reference-5705.html`), not its builder (being
   tweaked by another session); refreshed on the user's word.
