# Qatar · Corporate mother page · section map

Approved: (waiting: the user's answer comes with the next session's command)

Stage 1, 2026-12-16 (Intake, session *MP Corporate Training · 1 Intake*). **No mock-ups** for this product. **Look:** the
**Qatar leadership mother page, live 81405** (= draft 92358, sha 92ca574577d463eb; signed off and done 2026-12-15),
section by section in its own parts and finish: the maroon-arch hero with the fact strip across its foot, Plus Jakarta
Sans heads + Inter body, the eyebrow with the gold line, navy H2s, 14px cards with a hairline border, maroon / navy card
bands, the faint 8-point-star pattern on the navy bands and the CTA, Style D icons, the Qatar outline in §11, the maroon
CTA band, the **in-page KTI global footer** (Avada site; the home page's footer details), **no form**. The first corporate
mother page on an **Avada** site: one Code Block in a `.mc-page` wrapper on a new draft page (`kti.create`, template 100%
Width), as the leadership draft. Sections: `products/motherpages-corporate/rules/corporate-checklist.md` (all 21; the
leadership page has every one), in its order. Courses: `course-catalogue.md` (**276 courses in 14 categories**, 277
listings; checked against the backup, 2026-12-16). Live hub **70103** backed up as `live-page.html` (sha 803ce813d4c3a696);
the work goes on a **new draft page** (Stage 2). UK spelling (organisation, programme, customised). Demonym: *Qatar*
organisations (as the leadership page: "Leadership development for Qatar organisations"). No section numbers.

## Where the words come from
1. **The checklist** (`corporate-checklist.md`): what each section must hold.
2. **The live hub 70103** (`live-page.html`): the **276 courses** and 14 categories (`course-catalogue.md`) · "we will get
   back to you in less than 1 working day" (§12, §20) · courses "can be contextualized to meet your organization's
   training needs" (§2, §12, §20; UK spelling). **Not used:** its prose (generic "invaluable opportunities", "pivotal
   role"), its 31-place city line (the page uses `DOMAIN.md` → Cities, as the leadership page), "give us a call", the
   Singapore office address, WPForms (the `WPForms_Widget`).
3. **The leadership page 81405:** the wording of every section that is the same (re-written for corporate training as a
   whole), its facts (online or face to face, half a day to five days, onsite / virtual / blended), its 3 real reviews,
   its Qatar outline and 4 places in §11.
4. **Greece's corporate page** (= Portugal's; the same course set less 4 courses Qatar's hub lacks): the problem, popular,
   pathway and compare picks (every one exists here), the applications, the practice examples, the insights, the 10
   FAQs. New copy only to fill a gap.

## SEO
- H1: Corporate Training Courses in Qatar
- SEO title: Corporate Training Courses in Qatar
- Keyphrase: corporate training courses in Qatar
- Meta description: Corporate training courses in Qatar: 276 practical courses in 14 categories, delivered onsite or virtually and customised to your team.
- Breadcrumb title: Corporate Training Courses in Qatar
- Draft: title "Corporate Training Courses in Qatar (Draft)", slug `corporate-training-courses-in-qatar-draft` (free, 2026-12-16)

The live hub today: title "Corporate Training Courses In Doha, Qatar", Yoast title "Corporate Training Courses in Qatar",
a Yoast description (*"Unlock your potential with our tailored Corporate Training Courses in Qatar…"*), no featured image.
At the push it keeps its title, slug and Yoast title and takes the draft's description, keyphrase and breadcrumb title (Q7).

## Photos (stand-ins at Stage 2 with `data-standin`; hidden on phones ≤767px, the hero too, as the leadership page)
| Slot | Where | Stand-in | Scene for Stage 4 (first guess) |
|---|---|---|---|
| IMG-01 | §1 hero, right, under the maroon arch (2400 × 850, the leadership hero's frame) | **93278** `2026/12/corporate-training-session-doha-hero.webp` (2400 × 850) | a mixed team of professionals in a bright Doha training room, West Bay behind |
| BG-01 | §21 CTA backdrop under the maroon overlay (2400 × 800) | **93282** `2026/12/professionals-meeting-doha-office-cta.webp` (2400 × 800) | a facilitator and a small team in a Lusail meeting room |

Both were uploaded today (2026-12-16 10:29, the user's account, with alt texts), are on no page and are not the
leadership page's (92843–92848) or the lunch hub's (92860, 90601) (Q3).

## Sections (the leadership page's order and parts; ids `mc-…`)
| # | id | Copies (leadership part, `ml-` → `mc-`) | Words |
|---|---|---|---|
| 1 | `mc-hero` | §1 arch photo, fact strip across its foot | eyebrow "Corporate training for Qatar organisations" · H1, "in Qatar" in the accent · "Build skilled teams. Drive real business results." · intro with "276 courses in 14 categories" (communication, customer service, leadership, sales, strategy; onsite or online across Qatar) · **Browse All 276 Courses ↓** → `#mc-catalogue` · **Help Me Choose a Course** → `/contact-us/` (new tab) · tiles **276 Courses** (14 categories) · **Every Team** (staff to senior leaders) · **3 Formats** (onsite, virtual or blended) · **Customised** (to your organisation) · IMG-01 |
| 2 | `mc-what` | §2 copy left, 2×2 cards right, facts panel, centred link | 3 paragraphs · Build core skills · Work better together · Serve customers · Lead and improve · facts: Best for · Common goals · Who attends · Typical duration (half a day to five days) · Delivery (onsite, online or blended) · Customisation · "Available courses: 276 courses across 14 categories ↓" |
| 3 | `mc-problems` | §3 "business need" cards 3×2 + **card band** | Writing Effective Emails · Handling Difficult Customers · Teamwork Communication · Personal Productivity · Dealing with Workplace Conflict · Learning to Lead (6 categories) · band "Not sure which course is right?" → `/contact-us/` |
| 4 | `mc-popular` | §4 3×2 cards with the **SVG icon header** (Style D icon on a tinted panel, category tag on it) | Business Writing · Delivering Service Excellence · Time Management · Project Management Skills · Team Building · Sales Skills (category tag, line, audience, "View Course →", whole card a link) · "Browse all 276 courses ↓" |
| 5 | `mc-catalogue` | the product's directory (`CORPORATE-PAGE.md` → About the categories) drawn in the leadership page's parts and colours | search · All + 14 categories with counts · 276 courses A–Z, numbered per view, paged · old links open their category: `#tab-<hash>` and `#fusion-tab-<hash>` (the hub's Avada tab ids, in the catalogue; the leadership page's §19 links six of them) |
| 6 | `mc-pathways` | §6 3 pathway cards with 3 numbered courses + the photo slot dropped (2 photos only) + **card band** | Every employee (Active Listening · Business Etiquette · Goal Setting Skills) · Teams & front-line staff (Team Building · Resolving Team Conflict · Delivering Service Excellence) · Managers & leaders (Transforming a Manager to Leader · Performance Management · Leading Effective Change); **category** chips for level chips; a link to the leadership page; band "Not sure where to start?" → `/contact-us/` (no level legend) |
| 7 | `mc-compare` | §7 navy table head, 4 stacked cards on phones | Business Writing · Delivering Service Excellence · Time Management · Creative Problem Solving Skills; rows Category · When to choose · Main purpose · Best for |
| 8 | `mc-journey` | §8 tinted circles on a dashed line + the Outcomes panel | Assess · Build · Collaborate · Apply · Sustain · "Your people become better able to" (6 ticked aims, no figures) |
| 9 | `mc-skills` | §9 navy band, 6 translucent cards + **card band** | 6 skills tagged Core skills · Team skills · Leadership (2 each) · band "From knowledge to capability" → `#mc-catalogue` |
| 10 | `mc-applications` | §10 department cards with tinted heads, the photo slot dropped, the centred button row | Operations · Sales & marketing · Customer service · HR & people · Project teams · Management (4 bullets each) · "Discuss your use cases" → `/contact-us/` |
| 11 | `mc-local` | §11 copy + 4 cards, the Qatar outline with its 4 places, 2 fact cards | Industry-relevant examples · Working across cultures · Local workplace context · Regional reach (Doha, Al Rayyan, Al Wakrah, Al Khor) · 276 courses · onsite across Qatar or live online |
| 12 | `mc-delivery` | §12 step row with hairlines + ticks | Understand · Contextualise · Learn · Practise · Apply · "What you can expect" (8 ticks incl. "A reply within 1 working day") |
| 13 | `mc-formats` | §13 duration cards (big figure + unit, bar, chips) + **card band** | Lunch and learn 45–90 minutes · Half-day 3–4 hours · 1-day 6–7 hours · 2-day · Multi-session 3–8 sessions · Custom programme; no prices · band "Help me choose the right format" → `/contact-us/` (Q5) |
| 14 | `mc-custom` | §14 two lists + 5 steps | standard 5 · customised 5 · Contextualise · Personalise · Localise · Align · Measure · **Discuss Customised Training** → the Customized page 90199 |
| 15 | `mc-facilitators` | §15 3×2 cards | 6 matching criteria; "experienced facilitators", no claim they are local; a plain centred row (U39: §13's band is two sections up) |
| 16 | `mc-testimonials` | §16 navy band, 3 quote cards + "Read All Reviews ↗" → `/knowles-training-institute-review-qatar/` | the leadership page's 3 real reviews, word for word, with their logos: Singapore Institute of Management · Global PSA · FrieslandCampina Development Centre AMEA Pte Ltd |
| 17 | `mc-practice` | §17 tinted-head cards with a 4-row table + **card band** | 3 **example programmes** (Manufacturing · Financial services · Tourism & hospitality), said to be illustrations; real courses; no results claimed |
| 18 | `mc-insights` | §18 5 stacked cards, the photo slot dropped | 5 short ideas, no links; the last: good practice applied in Qatar |
| 19 | `mc-related` | §19 card row, 3 cards | "More ways to train": Leadership Training Courses in Qatar (81405) · Customized Corporate Training in Qatar (90199) · Lunch & Learn Talks in Qatar (79516) (Q5) |
| 20 | `mc-faq` | §20 two columns of five, "Still have a question?" row | 10, closed on load, one open at a time; "within 1 working day"; no prices |
| 21 | `mc-cta` | §21 maroon band, BG-01 under the overlay, 4 service points | "Build a more capable team across Qatar" · **Explore All 276 Courses** → `#mc-catalogue` · **Get a Recommendation** → `/contact-us/` · BG-01 |
| — | ~~`mc-enquire`~~ | **none** (as the leadership page) | every enquiry button → `https://qatar.knowlesti.com/contact-us/`, new tab |
| — | footer | the in-page KTI global footer (`kti_starter.site_footer`, the home page's details: `DOMAIN.md` → Footer details), the theme's footer hidden for the page | |

Card bands: §3 · §6 · §9 · §13 · §17 (2–3 sections apart, none in the FAQ: U39); the other buttons sit in plain centred rows.

## Open questions (each with its default; the build uses the default unless the user says otherwise)
1. **Category names and lines**: Greece's (= Portugal's, Mauritius', Seychelles', Nigeria's) 14 names and one-line
   descriptions, already in `course-catalogue.md` (the hub's tab titles: "Career Skills Courses" → Career Skills,
   "Leadership & Management Skills Courses" → Leadership, "Organisation Level Training Courses" → Organisational Skills,
   …). Default: **as written**.
2. **Problems, popular six, pathways, compare**: Greece's picks (every course exists here). Default: **as above**.
3. **Stand-in photos**: hero **93278**, CTA **93282** (uploaded today by the user's account; if they belong to another
   page, the default falls back to **81647** `Management-Training-Courses-in-Qatar.jpg` and **87771**
   `Soft-Skills-Training-Courses-in-Doha-Qatar.jpg`). Stage 4 only on the user's word.
4. **Course names**: as the hub, with 4 tidied (`course-catalogue.md` header): Measuring Results from Corporate Training
   (cut by the parse), Cultural Sensitivity in Business, Search Engine Optimisation (SEO), … Talk Programme. Default: **as
   written**.
5. **Lunch & Learn**: the leadership page left out every Lunch & Learn mention (user, 2026-12-15, its Q1: the mock-ups'
   talk content). The corporate checklist has a *Lunch and learn* format row (§13) and the Lunch Talks hub in §19 (a real
   page). Default: **keep both** (they are the domain's real offer, not mock-up copy). Alternative: leave them out, as the
   leadership page (§13 then has 5 rows, §19 two cards).
6. **Enquiry form**: none, as the leadership page; no form imported. Alternative: the product default, a "Corporate
   Enquiry (Qatar)" form (the leadership page has none to copy, so the lunch hub form 92480 would be the source) and an
   enquiry section before the CTA.
7. **At the push**: the live hub keeps its title ("Corporate Training Courses In Doha, Qatar"), slug and Yoast title;
   takes the draft's meta description, keyphrase and breadcrumb title. (The lunch hub's Yoast title and breadcrumb were
   later set to its H1 on the user's word, 2026-12-15.)
8. **Look source**: the live leadership page's stylesheet and page script as served
   (`motherpages-leadership/reference-81405.html`, sha 1cc0939b4fe51081), the Greece way, with the leadership builder
   (`motherpages-leadership/build-page.py`) as the markup reference; refreshed on the user's word after a leadership
   look change.
9. **The four courses Qatar's hub lacks** (Bookkeeping, Logical Thinking Skills, Metaphorical Thinking, Reverse
   Brainstorming, all on Greece's hub): not shown (the page lists only the hub's courses). Default: **as the hub**.
10. **Nurturing Your Self-Esteem**: its hub link redirects to the Self-Esteem course page (no page of its own), so two
    rows open the same page. Default: **keep both, as the hub** (276 courses). Alternative: leave it out (275 courses, the
    counts on the page change with it).
