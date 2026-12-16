# Columbia · Corporate mother page · section map

Approved: 2026-12-16 (user: *"Follow everything from Costa Rica's. But the library/catalogue should use Qatar's Corporate
Mother Pages. Approve and proceed."*): every open question takes its default (as Costa Rica's corporate page); §5 =
Qatar's corporate directory (`mc-dir`) in Columbia's colours.

Stage 1, 2026-12-16 (Intake, session *MP Corporate Training · 1 Intake*). **No mock-ups** for this product. **Look:** the
**Columbia leadership mother page, live 8495** (product default 1; pushed 2026-12-16), section by section, in its own
final parts and finish (`DESIGN.md`): the deep-green hero panel with the rounded edge over the photo and the white fact
strip at its foot, Poppins 700 H2s + Plus Jakarta Sans + Inter, the green eyebrow with a short yellow bar, the light
tones per section (off-white · mint · cream · white), the six-colour icon rotation, yellow buttons, the green CTA band,
the site's own footer, **no form**. Its widget as served is saved as `motherpages-leadership/reference-8495.html` (file
sha db08c76d987400be; byte for byte the leadership builder's output today). Sections:
`products/motherpages-corporate/rules/corporate-checklist.md` (all 21; the leadership page has every one), in its order.
Courses: `course-catalogue.md` (**280 courses in 14 categories**, 281 listings; checked against the backup, 2026-12-16).
Live hub **58** backed up as `live-page.json`; the work goes on a **new draft page** (Stage 2). UK spelling
(organisation, programme, customised). **Columbia** only in the H1, SEO title, keyphrase and breadcrumb (the live hub's
slug and Yoast title, as the leadership page); **Colombia** in the running text; demonym *Colombian*. No section numbers.

## Where the words come from
1. **The checklist** (`corporate-checklist.md`): what each section must hold.
2. **The live hub 58** (`live-page.json`): the **280 courses** and 14 categories (`course-catalogue.md`) · the **38
   places** (= `DOMAIN.md` → Cities: §11, §20) · "we will get back to you in less than 1 working day" (§12, §20) ·
   courses "can be contextualized to meet your organization's training needs" (§2, §12, §20; UK spelling). **Not used:**
   its prose ("the realm of corporate training courses in Colombia", "culinary delights of Cartagena"), "give us a call",
   the Singapore office address, the WPForms form.
3. **The leadership page 8495:** the wording of every section that is the same (re-written for corporate training as a
   whole), its facts (half a day to 5 days, onsite / virtual / blended), its 3 real reviews.
4. **Costa Rica's and Greece's corporate pages** (the same 280-course set): the problem, popular, pathway and compare
   picks, the applications, the practice examples, the insights, the 10 FAQs (every course exists here). New copy only to
   fill a gap.
5. **The lunch hub 595:** "a 60-90 minutes training" (the §13 lunch & learn row).

## SEO
- H1: Corporate Training Courses in Columbia
- SEO title: Corporate Training Courses in Columbia
- Keyphrase: corporate training courses in Columbia
- Meta description: Corporate training courses in Columbia: 280 practical courses in 14 categories, delivered onsite or virtually and customised to your team.
- Breadcrumb title: Corporate Training Courses in Columbia
- Draft: title "Corporate Training Courses in Columbia (Draft)", slug `corporate-training-courses-in-columbia-draft`

The live hub today: title "Corporate Courses", Yoast title "Corporate Training Courses in Columbia", a Yoast description
(*"Unlock your team's potential…"*), no keyphrase, no breadcrumb title. At the push it keeps its title, slug and Yoast
title and takes the draft's description, keyphrase and breadcrumb title (Q10).

## Photos (stand-ins at Stage 2 with `data-standin`; final photos at Stage 4; the leadership page's three slots)
| Slot | Where | Ratio | Stand-in | Scene for Stage 4 (first guess) |
|---|---|---|---|---|
| IMG-01 | §1 hero, right (the green panel's rounded edge over it), anchored right; ≤1180px a 2:1 banner under the copy (Tweaks 1) | as the leadership hero | **9870** `21st-century-skills-colombia-after-the-workshop-bogota.webp` (1672 × 941) | a mixed team of Colombian professionals in a bright Bogotá training room, **the group in the right third** of a 16:9 frame (the slot crops the left; Tweaks 1) |
| IMG-02 | §11, the city photo right, 2 fact tiles over its foot | ~3:1 | **9868** `21st-century-skills-colombia-bogota-eastern-hills.webp` (1983 × 793) | a Colombian city view (not Medellín or Bogotá's skyline: the leadership page has them) |
| IMG-03 | §21 CTA, right, fading into the green | as the leadership CTA | **9869** `21st-century-skills-colombia-team-session-medellin.webp` (1672 × 941) | a facilitator and a small team in a Cali or Barranquilla meeting room |

None of them is on the home page or a mother page (the leadership page shows 9913 · 9909 · 9906, the lunch hub 9865 ·
9915 · 9908). Every wide photo in the Media Library is already on some public page (checked by file name with curl,
2026-12-16): these three are on the 21st Century Skills course page only (Q4).

## Sections (the checklist's order; the leadership page's final parts; ids `mc-…`)
| # | id | Copies (leadership part) | Words |
|---|---|---|---|
| 1 | `mc-hero` | §1 deep-green panel left with the rounded edge over IMG-01, white fact strip at the foot | eyebrow "Corporate training for Colombian organisations" · H1, "in Columbia" in the accent · yellow subtitle "Build skilled teams. Drive real business results." · intro naming communication, customer service, leadership, sales and strategy, "280 courses in 14 categories", onsite across Colombia or live online · **Browse all 280 courses** (yellow) → `#mc-catalogue` · **Help me choose a course** (outline) → `/contact/` · strip **280 Courses** · **Every team** · **3 Formats** (onsite / virtual / blended) · **Customised** for Colombian organisations · IMG-01 |
| 2 | `mc-what` | §2 copy left, 2 × 2 capability cards right, the facts panel (3 × 2 mini-cards), the centred link | 3 paragraphs · Build core skills · Work better together · Serve customers · Lead and improve · facts: Best for · Common goals · Who attends · Typical duration (**half a day to 5 days**) · Delivery (onsite, virtual or blended) · Customisation (contextualised to your organisation's needs) · "Available courses: 280 courses across 14 categories →" |
| 3 | `mc-problems` | §3 6 white cards (icon square + tag pill, question, 2-line line, slim "recommended course" footer) + pale-yellow **card band** | WRITE Writing Effective Emails · SERVE Handling Difficult Customers · COLLABORATE Teamwork Communication · ORGANISE Personal Productivity · RESOLVE Dealing with Workplace Conflict · LEAD Learning to Lead · band "Not sure which course is right?" → `/contact/` |
| 4 | `mc-featured` | §4 Qatar-style cards: tinted header with a large Style D icon and a pill, title, 2-line line, hairline, meta, "View Course →" | Business Writing · Delivering Service Excellence · Time Management · Project Management Skills · Team Building · Sales Skills; **category** pill, audience in the meta row (no level) |
| 5 | `mc-catalogue` | **Qatar's corporate course directory** (`countries/Qatar/motherpages-corporate/build-page.py` → `mc-dir`, as Costa Rica's, user 2026-12-16) in Columbia's colours under the leadership section head (Q6) | search over every course · All + 14 categories with counts · 280 courses A–Z, numbered per view, paged (pages by ceiling) · every course link opens in a new tab · `#elementor-tab-title-9021`…`90214` (and `-content-`) open their category (the old toggle's ids; no page links them today) · phones: one scrolling row of category chips |
| 6 | `mc-pathways` | §6 3 tinted cards, 3 numbered courses each, rows aligned; the focus pill names the group (Core Skills · Team Skills · Leadership); no chips beside the course names (the leadership page dropped them in its Tweaks 2), no level ladder + pale-yellow **card band** | Every employee (Active Listening · Business Etiquette · Goal Setting Skills) · Teams & front-line staff (Team Building · Resolving Team Conflict · Delivering Service Excellence) · Managers & leaders (Transforming a Manager to Leader · Performance Management · Leading Effective Change); the intro links the leadership page · band "Not sure where to start?" → `/contact/` |
| 7 | `mc-compare` | §7 table: tinted column heads with icons, row labels left; stacked cards on phones | Business Writing · Delivering Service Excellence · Time Management · Creative Problem Solving Skills; rows Category · When to choose · Main purpose · Best for |
| 8 | `mc-journey` | §8 5 white step cards with chevrons + the cream Outcomes panel + the green **card band** | Assess · Build · Collaborate · Apply · Sustain · "Your people become better able to" (6 aims, no figures) · band "From knowledge to capability" → `#mc-catalogue` (where the leadership page draws it; the checklist's §9 band) |
| 9 | `mc-skills` | §9 6 tinted cards 3-up, icon left | 6 skills tagged Core skills · Team skills · Leadership (2 each); no band |
| 10 | `mc-applications` | §10 department cards (tinted head with an icon square, 2-line line, 3 ticks) + the **card band** | Operations · Sales & marketing · Customer service · HR & people · Project teams · Management (3 ticks each, as the leadership cards) · band "Discuss your use cases" → `/contact/` |
| 11 | `mc-local` | §11 the 4 points as 2 × 2 white cards left, IMG-02 right with 2 fact tiles over its foot | "Corporate training in Colombia" · Industry-relevant examples · Working across cultures · Local workplace context · Regional reach (Bogotá, Medellín, Cali, Barranquilla, Cartagena and more; onsite or live online) · tiles **280 courses** · **38 cities across Colombia** · no map (Q9) |
| 12 | `mc-delivery` | §12 the timeline across the width + "What you can expect" mint panel, 4 + 4 one-line ticks | Understand · Contextualise · Learn · Practise · Apply · 8 promises incl. "A reply within 1 working day" |
| 13 | `mc-formats` | §13 the table across the width (Format · Duration · Best for · Delivery · Key benefit) + the "at a glance" strip of 4 + pale-yellow **card band** | Lunch & learn 60–90 minutes · Half-day 3–4 hours · 1-day 6–7 hours · 2-day 12–14 hours · Multi-session 3–6 sessions · Custom programme (flexible); no prices · band "Help me choose the right format" → `/contact/` |
| 14 | `mc-custom` | §14 2 lists (green head / orange head) + the 5-point strip with dividers; centred button | standard 5 · customised 5 · Contextualise · Personalise · Localise · Align · Measure · **Discuss customised training** → the Customized page 9758 |
| 15 | `mc-facilitators` | §15 6 white cards 3-up, icon square left, 2-line lines + the pale-yellow line strip (no button) | 6 criteria; "experienced facilitators", examples matched to the Colombian business context, no claim they are local |
| 16 | `mc-testimonials` | §16 3 quote cards, coloured quote marks, tinted borders; logo + organisation; centred yellow button | the leadership page's 3 real knowlesti.sg reviews, word for word: Nanyang Polytechnic · Ministry of Education Singapore · School of the Arts Singapore · **View all reviews →** knowlesti.sg's reviews page (this site has none) |
| 17 | `mc-practice` | §17 3 cards with a tinted Style D icon header + "Example programme" pill, title, a 3-row table, tinted facts foot | 3 **example programmes** (Manufacturing · Financial services · Tourism & hospitality), said to be illustrations; challenge · audience · solution (real courses); no results claimed |
| 18 | `mc-insights` | §18 5 small cards 5-up, coloured icon, title, line of **3 lines at most** (Tweaks 1) | 5 short ideas; the last: good practice applied in Colombia; no links |
| 19 | `mc-related` | §19 white cards, **3 in one row**, each with a Style D banner ("waves", the card's tone) on top, the title on up to 2 lines, the line and the round arrow (Tweaks 1) | "More ways to train": Leadership Training Courses in Columbia (8495) · Customized Corporate Training in Colombia (9758) · Lunch & Learn Talks in Columbia (595) |
| 20 | `mc-faq` | §20 two columns of five numbered questions, no group heads; **no card band** (U39) | 10, closed on load, one open at a time; "within 1 working day"; onsite or online; half a day to 5 days; the 38 places; no prices · the **"Still have a question?" card band** → `/contact/` (Tweaks 1, user: "Card band", over U39 and Q7) |
| 21 | `mc-cta` | §21 full-width green band: copy left, IMG-03 right fading into the green, 2 buttons side by side, the slim foot strip of 4 service points | "Build a more capable team across Colombia" · **Explore all 280 courses** (yellow) → `#mc-catalogue` · **Get a recommendation** (outline) → `/contact/` · Fast response · Tailored recommendations · Flexible delivery · End-to-end support |
| — | ~~`mc-enquire`~~ | **none** (as the leadership page) | every enquiry button → `/contact/` (220), new tab; ONE Elementor HTML widget |
| — | footer | the site's own footer (`data-site-footer`) | |

Card bands: §3 · §6 · §8 · §10 · §13 (2–3 sections apart, none in the FAQ: U39); §15 keeps the leadership page's line
strip, §14 and §20 their buttons as plain centred rows (Q7).

## Open questions (the build uses the default unless the next command says otherwise)
1. **Look source:** the live leadership page's widget as served (`reference-8495.html`), read at build time, not its
   builder. Default: **as described**; re-read on the user's word.
2. **Category names and lines:** Greece's (= Costa Rica's) 14 names and one-line descriptions (`course-catalogue.md`).
   Default: **as written**.
3. **Problems, popular six, pathways, compare:** Costa Rica's / Greece's picks (every course exists here). Default:
   **as above**.
4. **Stand-in photos:** hero **9870**, §11 **9868**, CTA **9869** (each already on the 21st Century Skills course page:
   no unused wide photo is left in the library). Stage 4 only on the user's word.
5. **Photos:** **3**, the leadership page's slots (hero, §11, CTA); the checklist's 2 predate that page.
6. **Course directory (§5):** **Qatar's corporate directory** in Columbia's colours (as Costa Rica, user 2026-12-16).
   Alternative: the leadership page's own accordion with course cards, scaled to 280.
7. **Card bands:** **five, by the product's rule U39** (§3 · §6 · §8 · §10 · §13). The leadership page also has one in
   its FAQ (its Tweaks 2); the corporate rule says none in the FAQ, so §20 keeps a plain row.
8. **Enquiry form:** **none**, as the leadership page (no form imported); every enquiry button opens `/contact/` in a new
   tab. Alternative: a "Corporate Enquiry (Colombia)" Forminator form and an enquiry section before the CTA.
9. **Map:** **none**, as the leadership page (the country has no map yet).
10. **At the push:** the live hub keeps its title ("Corporate Courses"), slug and Yoast title; takes the draft's meta
    description (replacing today's), keyphrase and breadcrumb title. The live page is classic content today
    (`_elementor_edit_mode` empty): the push makes it an Elementor page; its old content stays in `live-page.json` and
    the revisions.
11. **Spelling:** **Columbia** in the H1, SEO title, keyphrase and breadcrumb (the live hub's slug and Yoast title, as
    the leadership page), **Colombia** in the running text. Alternative: Colombia in the H1 too.
