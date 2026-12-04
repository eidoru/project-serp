# Seychelles · Lunch mother page · section map

Approved: 2026-12-04 (user: "Approve, theme A" at the Intake checkpoint; every open question takes its default)

Stage 1, 2026-12-04 (Intake). **No mock-ups** for this product. **Structure:** the user's reference, the live **Seychelles
leadership mother page** (page 10624, https://seychelles.knowlesti.com/leadership-training-courses-in-seychelles/, user
2026-12-04: "Use it as a reference and guide"; its 7 mock-ups in `countries/Seychelles/motherpages-leadership/templates/`).
It holds the leadership family's sections in the checklist's order, **less practice and insights**, with **no enquiry form**
and **no map**; it was built outside this project, so the build reads the leadership starter's markup and stylesheet
(`kti_mother.py`, `ml-` → `mlt-`) and lays the sections out in the Seychelles page's order. **Theme:** this page's own
(**palette A** by default: plum + hibiscus + mango on warm sand; `DESIGN.md` → Theme). **Card layouts:** this page's own
layer (`products/motherpages-lunch/tools/starter-build.py` → `OWN`). Sections: `products/motherpages-lunch/rules/lunch-mother-checklist.md`.
Talks: `talk-catalogue.md` (**232 talks in 10 areas**, checked against the backup and every link, 2026-12-04). Live hub
**277** backed up as `live-page.json`; the work goes on a **new draft page** (Stage 2: slug `lunch-talks-in-seychelles-draft`,
title "Lunch & Learn Talks in Seychelles (Draft)"). Form **15051** "Lunch Talk Enquiry (Seychelles)". UK spelling (the
leadership page's: organisations, customised). Every section except the hero: eyebrow + H2 with an accent second half +
intro, no section numbers. **No prices** (default). The hub's own words are re-written, never pasted; its keyword list,
the "Top 33" download (WPForms 287), its contact form (WPForms 285) and the +65 phone are not reused.

## SEO
- H1: Lunch & Learn Talks in Seychelles (the guide's default, every domain since 2026-12-04)
- SEO title: Lunch & Learn Talks in Seychelles
- Keyphrase: lunch talks in Seychelles
- Meta description: Lunch talks in Seychelles: 232 practical topics in 10 areas, 60-minute sessions delivered onsite or live online and tailored to your team. (138 characters)
- Breadcrumb title: Lunch & Learn Talks in Seychelles
- Draft: title "Lunch & Learn Talks in Seychelles (Draft)", slug `lunch-talks-in-seychelles-draft`

The live hub's Yoast fields are all empty today (backup, 2026-12-04). The draft carries the four above; at the push the live
page takes the description and keyphrase, and keeps its own Yoast title, WordPress title "Lunch Talks" and slug
`lunch-talks-seychelles` unless the user says otherwise (open question 10).

## Photos (stand-ins at Stage 2: `DOMAIN.md` → Stand-in images; none of the leadership page's 15045–15047; the corporate page takes 12293 / 12281)
| Slot | Where | Stand-in | Scene for Stage 4 (first guess) |
|---|---|---|---|
| IMG-01 | §1 hero, right | **12317** (lunch talk at a workplace, 1448×1086) | a team at a lunchtime talk in a bright Victoria office, the sea and green hills through the window: food on the table, a speaker at a screen, no brand names |
| IMG-02 | §19 CTA band | **12318** (handshake on a bay terrace, 1913×822) | colleagues talking over lunch on a terrace after a session, granite boulders and turquoise water behind |
| IMG-03 | §11 local, beside the cards (as the leadership page's context photo) | **12301** (Victoria clock tower, 1254×1254) | a Mahé coastline or Victoria street scene, no people needed (the leadership page uses a beach) |

The hub's own pictures are not used (its download banner and image widgets).

## Sections (the Seychelles leadership page's order)
| # | id | Takes the place of (Seychelles leadership section) · layout from | Words from |
|---|---|---|---|
| 1 | `mlt-hero` | hero (`#sc2-h1`) · Afghanistan lunch hero | no breadcrumb · mango pill "Corporate lunchtime talks" · **H1 "Lunch & Learn Talks in Seychelles"** (two lines, "in Seychelles" in mango) · "Practical lunchtime learning for Seychellois organisations" · new intro: 60-minute talks on 232 workplace topics, onsite or live online, short enough for the working day · **Browse all 232 topics** → `#mlt-topics` · **Request a proposal** → `#mlt-enquire` · 4 fact chips: 60-minute talks · Longer sessions on request · 232 topics in 10 areas · Onsite or live online across Seychelles · IMG-01. (The leadership hero's "Trusted by 500+ organisations" line is not used: no published source) |
| 2 | `mlt-what` | What is leadership training for organisations? (`#sl-h-what`) | the hub's description, re-written: a short talk in the lunch hour (the hub: 60 to 90 minutes), relaxed and less formal, in a cafeteria, conference room or auditorium, lunch provided by the company or brought by staff · 4 numbered cards: Fits the lunch hour · Relaxed and open · Learn together · Use it the same week · facts strip (6): Length · When · Where · Who · Lunch · Tailoring |
| 3 | `mlt-problems` | What are you trying to fix in your team? (`#sl-h-fix`) | 6 needs in a manager's words → one real talk each, 6 areas (the starter's): Meeting Management · Giving and Receiving Feedback · Building Resilience · Conflict Resolution · Handling a Difficult Customer · Developing New Managers · band "Not sure which talk fits?" → `#mlt-enquire` |
| 4 | `mlt-featured` | Featured Leadership Training Courses (`#sl-h-feat`) · top-strip picture cards, rows of 3 | 6 real talks from 6 areas (open question 4): **Presentation Skills** · **Change Management** · **Time Management** · **Stress Management** · **Emotional Intelligence** · **Customer Service** · "View talk", the whole card one link |
| 5 | `mlt-topics` | Browse All Leadership Courses (`#sl-browse`) · topic directory | search over all 232 · chips All (232) + the 10 areas with counts · talk tiles A–Z, 12 a page at 1440, 8 on phones · dot pager on every view (≤ 9 dots, sliding) · "Showing n of 232" · empty-search message with a reset |
| 6 | `mlt-pathways` | Who It's For and Where to Start (`#sl-h-who`) | 3 audiences, 3 real talks each: All employees (Active Listening · Avoiding Procrastination · Work-Life Balance) · Teams & front-line staff (Teamwork and Team Building · Dealing with Difficult People · Telephone Etiquette) · Managers & leaders (Coaching and Mentoring · Performance Management · Employee Motivation) · band → `#mlt-enquire` |
| 7 | `mlt-compare` | Compare Popular Courses (`#sl-h-cmp`) | 4 real talks from 4 areas (the starter's: Active Listening · Building Resilience · Critical Thinking · Change Management): area · when to choose · main purpose · best for |
| 8 | `mlt-journey` | The Leadership Development Journey (`#sl-h-jour`) | 5 steps Start · Discuss · Try · Repeat · Embed (one talk to a series) · "Outcomes" card, 6 lines framed as aims (no figures) |
| 9 | `mlt-skills` | Skills & Capabilities Developed (`#sl-h-skill`) | 6 skill cards tagged with a talk area · band "From knowledge to capability" → `#mlt-topics` |
| 10 | `mlt-applications` | Workplace Applications (`#sl-h-app`) | 6 function cards (operations · sales & marketing · customer service · HR & people · project teams · management), 4 lines each · band → `#mlt-enquire` |
| 11 | `mlt-local` | Leadership Training in the Seychelles Context (`#sl-h-ctx`): **4 cards + photo, no map** (open question 6) | H2 "Lunch talks across Seychelles" · 4 cards: Onsite at your office (Mahé, Praslin or La Digue) · Live online · A venue arranged for your team · One point of contact · IMG-03 · the places line "Also available in" + the 25 places (`DOMAIN.md` → Cities, the hub's own list). The leadership page's "1,000+ organisations / 30+ industries" stats are not used (no published source) |
| 12 | `mlt-how` | How Training Is Delivered (`#sl-h-how`) | 5 steps Choose · Tailor · Talk · Discuss · Take away · "What your team gets" (7 ticks) |
| 13 | `mlt-formats` | Programme Formats & Duration (`#sl-h-fmt`) | 5 rows, no prices: 60-minute lunch talk · 2-hour · 3-hour · 4-hour session (the hub: "2 hours, 3 hours and even 4 hours") · a series of talks: duration, best for, delivery chips · band → `#mlt-enquire` |
| 14 | `mlt-tailored` | Standard vs Customised (`#sl-h-std`) · Afghanistan "tailored to your team" | 3 icon cards: Choose the right topic · Use examples from your workplace · Make it practical · pill line "Available onsite at your office, live online, or at a venue arranged for your team" |
| 15 | `mlt-facilitators` | Expert Facilitators (`#sl-h-fac`) | 6 matching criteria · band → `#mlt-enquire` |
| 16 | `mlt-testimonials` | What Our Participants Say (`#sc2-h2p`) | the leadership page's 3 real knowlesti.sg reviews, word for word (FrieslandCampina Development Centre AMEA Pte Ltd · ITOL ASIA · Nanyang Polytechnic; logos 12267–12269) |
| 17 | `mlt-related` | Related Topics (`#sl-h-rel`) | the 3 real pages: **Leadership Training Courses in Seychelles** (`/leadership-training-courses-in-seychelles/`) · **Corporate Training Courses in Seychelles** (`/corporate-training-courses-seychelles/`) · **Customized Corporate Training in Seychelles** (`/customized-corporate-training-in-seychelles/`) |
| 18 | `mlt-faq` | Frequently Asked Questions (`#sl-h-faq`) | **10**, two columns of five, closed on load, one open at a time (the checklist's ten; "we reply within 1 working day", the hub's own promise) |
| 19 | `mlt-cta` | Build Stronger Leaders… (`#sl-h-cta`) · CTA chip row | pill eyebrow, H2 "Bring practical learning into your next lunch hour", 1 paragraph · **Request a proposal** · **Browse all 232 topics** · 4 chips: Quick response · Flexible delivery · Practical topics · Tailored recommendations · IMG-02 |
| — | `mlt-enquire` | none on the leadership page (its buttons go to `/contact/`) · the leadership enquiry block | form card `[forminator_form id="15051"]` + plum panel (232 talks · 60-minute sessions · onsite or live online; "What happens next" 4 steps; contact@knowlesti.sg; quick-reply line; no phone line) · privacy line without a link (no privacy page) · the dial-code fix (`mlt-dial`). Open question 7 |
| — | — | footer | not built: the site's own Elementor footer |

Left out, as the Seychelles leadership page has them not: **practice** (example programmes) and **insights**. Also left
out: the leadership page's "Download our course brochure" band (no lunch file) and the hub's "Top 33" download (default 13).

## Areas (`talk-catalogue.md`, checked 2026-12-04)
Order and counts (Nigeria's order): Communication & Presentation 40 · Leadership & People Management 29 · Productivity &
Time 19 · Well-being & Resilience 19 · Thinking & Problem-Solving 18 · Mindset & Personal Growth 27 · Teamwork &
Workplace Relationships 15 · Customers, Sales & Marketing 18 · Diversity, Respect & Safety 19 · Career & Workplace
Skills 28 = 232. 231 of the 232 talks are also Nigeria's and take the area of Nigeria's approved catalogue; the one
Seychelles-only talk, *Managing Workplace Anxiety*, is in Well-being & Resilience. 20 rows moved from the tool's
suggestion (the same as Nigeria):
- → **Communication & Presentation:** Facilitation Skills (from Career).
- → **Productivity & Time:** Email Management, Meeting Management (from Leadership).
- → **Well-being & Resilience:** Emotion Management (from Leadership), Tolerance of Change & Uncertainty (from Diversity).
- → **Mindset & Personal Growth:** Personal SWOT Analysis, The Lost Art of Introspection (from Thinking), The Importance
  of Persistence (from Productivity).
- → **Career & Workplace Skills:** Adult Learning – Mental Skills and – Physical Skills, Archiving and Records
  Management, Budgets and Financial Reports, Contract Management, Developing a Lunch and Learn, Event Planning, Knowledge
  Management, Project Management, Risk Assessment and Management, Social Media in the Workplace, Supply Chain Management.

## Open questions (the build uses the default)
1. **Theme**: **palette A** (user, 2026-12-04: "Approve, theme A"; was the default) (plum `#2D1B3D` + hibiscus `#B12F67` + mango `#FFB547` on warm sand); B (forest
   green + lime-gold) or C (granite + cinnamon) in `DESIGN.md`.
2. **H1**: default **"Lunch & Learn Talks in Seychelles"**.
3. **Areas**: default **the 10 areas and 232 rows above** (Nigeria's), with their one-line descriptions.
4. **Featured six**: default **Presentation Skills · Change Management · Time Management · Stress Management ·
   Emotional Intelligence · Customer Service** (as Nigeria).
5. **Prices**: default **none** on the page (kept in the catalogue).
6. **Map**: default **no map**: §11 follows the Seychelles leadership page (4 cards + photo IMG-03 + the places line).
   Alternative: the checklist's map block, which needs Seychelles' one map made first (`NEW-COUNTRY.md` → N7: still open
   in `new-country.py check`; the corporate page also follows the leadership page, so no Seychelles page needs it yet).
7. **Enquiry block**: default **keep it** (form 15051 after the CTA, as every mother page and the product guide), though
   the Seychelles leadership page has none. Alternative: no form, the buttons go to `/contact/` as on the leadership page.
8. **Form**: **15051**, a copy of Nigeria's mother-page lunch form (Name · Email · Contact Number · Message · Consent ·
   reCAPTCHA), sender clyde@ssgc.group. The corporate page will copy it too (agreed with the parallel corporate session).
   **reCAPTCHA keys:** check on this site (Forminator → Settings → CAPTCHA) that they are set; the agent never enters them.
9. **Stand-in photos**: default **12317** (hero), **12318** (CTA), **12301** (local). Stage 4 only on the user's word.
10. **At the push**: the live page keeps its WordPress title "Lunch Talks", slug `lunch-talks-seychelles` and its own
    (empty) Yoast title, and takes the draft's meta description and keyphrase (default, as the other mother pages).
11. **Talk names**: seven tidied (Health, Preventing Sexual Harassment in the Workplace, Building Rapport, Organisational
    Skills, Call/Contact Centre Training, Developing Corporate Behaviour), the hub's text kept in `Hub name`. Default: **as
    in the catalogue**.
12. **Download band** ("Top 33 Corporate Lunch & Learn Talks", WPForms 287): **dropped**; it returns when the user
    supplies the PDF.
