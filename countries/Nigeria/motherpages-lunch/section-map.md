# Nigeria · Lunch mother page · section map

Approved: 2026-12-03 (user: "Start the next session" at the section-map checkpoint; every open question takes its default)

Stage 1, 2026-12-03 (Intake). **No mock-ups** (user, 2026-12-03): the **structure** is the Nigeria leadership mother page
(`countries/Nigeria/motherpages-leadership/build-page.py`, read at build time by `shared/tools/kti_mother.py`, `ml-` →
`mlt-`), the **theme** is this page's own (**palette A**, midnight + tangerine + sunflower on warm cream, picked by the
user in the Intake command; `DESIGN.md` → Theme), the **card layouts** are this page's own layer, modelled on the
Afghanistan lunch page's parts (`products/motherpages-lunch/reference/`). Sections: `products/motherpages-lunch/rules/lunch-mother-checklist.md`.
Talks: `talk-catalogue.md` (**231 talks in 10 areas**, checked against the backup and every link, 2026-12-03). Live hub
**60** backed up as `live-page.json`; the work goes on a **new draft page** (Stage 2: slug `lunch-talks-in-nigeria-draft`,
title "Lunch Talks in Nigeria (Draft)"). Form **11887** "Lunch Talk Enquiry (Nigeria)". UK spelling. Every section
except the hero: eyebrow + H2 with an accent second half + intro (the leadership head, recoloured), no section numbers.
**No prices** (user: "Prices: none"). The hub's own words are re-written, never pasted; its keyword list, the "Top 33"
download (WPForms 76), the +65 phone, the Singapore office address and the `.com.ng` / `.pk` emails are not reused.

## SEO
- H1: Lunch & Learn Talks in Nigeria (user, 2026-12-03: "Page title should be Lunch & Learn Talks in Nigeria")
- SEO title: Lunch & Learn Talks in Nigeria
- Keyphrase: lunch talks in Nigeria
- Meta description: Lunch talks in Nigeria: 231 practical topics in 10 areas, 60-minute sessions delivered onsite or live online and tailored to your team. (135 characters)
- Breadcrumb title: Lunch & Learn Talks in Nigeria
- Draft: title "Lunch & Learn Talks in Nigeria (Draft)", slug `lunch-talks-in-nigeria-draft` (the slug keeps the hub's)

The keyphrase stays "lunch talks in Nigeria" (the guide's default and the hub's slug; all its words are in the H1); open question 11. The live hub's Yoast fields are all empty today (title, description, keyphrase, breadcrumb: backup, 2026-12-03). The
draft carries the four above; at the push the live page takes the description and keyphrase, and its Yoast title stays
as it is (empty = the site pattern) unless the user says otherwise (open question 9).

## Photos (stand-ins at Stage 2: `DOMAIN.md` → Stand-in images; different from the leadership page's 8442 / 8501 and the corporate page's 8490 / 8448)
| Slot | Where | Stand-in | Scene for Stage 4 (first guess) |
|---|---|---|---|
| IMG-01 | §1 hero, right | **8447** (three-ways, 1672×941) | a team at a lunchtime talk in a bright Lagos office: food on the table, a speaker at a screen, no brand names |
| IMG-02 | §15 CTA band | **8446** (skills-practice, 1586×992) | colleagues talking over lunch after a session, relaxed, mid-conversation |

The hub's own pictures are not used: 202 (*Lunch-and-Learn-Nigeria.png*, the download banner), 71 (a partner-logo
sheet: not the reviews page's logos), 72 (the KTI logo).

## Sections
| # | id | Takes the place of (leadership section) · layout from (reference part) | Words from |
|---|---|---|---|
| 1 | `mlt-hero` | hero · Afghanistan lunch hero | breadcrumb Home › Lunch & Learn Talks in Nigeria · sunflower pill "Corporate lunchtime talks" (not "lunch & learn": the H1 says it) · **H1 "Lunch & Learn Talks in Nigeria"** (two lines: "Lunch & Learn Talks" / "in Nigeria" in sunflower) · "Practical lunchtime learning for Nigerian organisations" · new intro: 60-minute talks on 231 workplace topics, onsite or live online, short enough for the working day · **Browse all 231 topics** → `#mlt-topics` · **Request a proposal** → `#mlt-enquire` · 4 fact chips: 60-minute talks · Longer sessions on request · 231 topics in 10 areas · Onsite or live online across Nigeria · IMG-01 |
| 2 | `mlt-featured` | featured · featured topics (top-strip picture cards, rows of 3) | 6 real talks from 6 areas (open question 4), one new line each: **Presentation Skills** (Communication) · **Change Management** (Leadership) · **Time Management** (Productivity) · **Stress Management** (Well-being) · **Emotional Intelligence** (Mindset) · **Customer Service** (Customers) · "View talk", the whole card one link |
| 3 | `mlt-topics` | catalogue · topic directory (chips + search + tiles) | the catalogue: search over all 231 · chips All (231) + the 10 areas with counts · talk tiles A–Z (area mark + label, name ≤ 2 lines, "View talk", new tab), 12 a page at 1440 (3 × 4), 2 columns on tablets, 8 on phones · pager · "Showing n of 231" · empty-search message with a reset |
| 4 | `mlt-what` | what is | the hub's description, re-written: a short talk in the lunch hour (the hub: 60 to 90 minutes), relaxed and less formal, in a cafeteria, conference room or auditorium, lunch provided by the company or brought by staff · 4 numbered cards: Fits the lunch hour · Relaxed and open · Learn together · Use it the same week · facts strip (6): Length 60 minutes, longer on request · When: the lunch hour · Where: your office, online or a venue · Who: any team, any level · Lunch: provided or brought · Tailoring: examples from your workplace |
| 5 | `mlt-benefits` | new (the hub's 12 "key benefits") · Afghanistan tailored-card layout | 6 cards drawn from the hub's list, no figures: Easy to attend (in the lunch break) · Relaxed, open discussion · Keeps people learning · Brings teams together · Shows you value your people · No time away from work |
| 6 | `mlt-problems` | problems | new, 6 needs in a manager's words → one real talk each, 6 areas: "Meetings run long and decisions drift" → **Meeting Management** · "Feedback is avoided or lands badly" → **Giving and Receiving Feedback** · "People are stretched and running on empty" → **Building Resilience** · "Small disagreements turn into conflict" → **Conflict Resolution** · "Customers are getting harder to handle" → **Handling a Difficult Customer** · "New managers are finding their feet" → **Developing New Managers** · band "Not sure which talk fits?" → `#mlt-enquire` |
| 7 | `mlt-pathways` | pathways (no level legend, no photo) | 3 audiences, 3 real talks each: **All employees** (Active Listening · Avoiding Procrastination · Work-Life Balance) · **Teams & front-line staff** (Teamwork and Team Building · Dealing with Difficult People · Telephone Etiquette) · **Managers & leaders** (Coaching and Mentoring · Performance Management · Employee Motivation) · band → `#mlt-enquire` |
| 8 | `mlt-tailored` | custom · Afghanistan "tailored to your team" | 3 icon cards: Choose the right topic · Use examples from your workplace · Make it practical · pill line "Available onsite at your office, live online, or at a venue arranged for your team" |
| 9 | `mlt-how` | delivery | 5 steps Choose · Tailor · Talk · Discuss · Take away · "What your team gets" (7 ticks): a focused 60-minute talk · examples from their own work · time to discuss · questions answered · practical takeaways · a facilitator who keeps it moving · ideas to use the same week |
| 10 | `mlt-formats` | formats | 5 rows, no prices: 60-minute lunch talk (standard) · 2-hour session · 3-hour session · 4-hour session (the hub: "2 hours, 3 hours and even 4 hours") · a series of talks (several topics over weeks): duration, best for, delivery chips; stacked on phones · band → `#mlt-enquire` |
| 11 | `mlt-related` | related topics | the 3 real pages: **Leadership Training Courses in Nigeria** (`/leadership-training-courses-in-nigeria/`) · **Corporate Training Courses in Nigeria** (`/corporate-training-courses-in-nigeria/`) · **Customized Corporate Training in Nigeria** (`/customized-corporate-training-in-nigeria/`): icon + name + 1 line |
| 12 | `mlt-testimonials` | testimonials | the leadership page's 3 real knowlesti.sg reviews, word for word (FrieslandCampina Development Centre AMEA · ITOL ASIA · Nanyang Polytechnic) |
| 13 | `mlt-trust` | logo strip | the logos of the published reviews page (the leadership page's strip), moving, link to knowlesti.sg's reviews page |
| 14 | `mlt-local` | in Nigeria · Afghanistan delivery (2×2 cards beside the map) | 4 delivery cards (Onsite at your office · Live online · A venue arranged for your team · One point of contact) · the country's one map (`countries/Nigeria/map/`, borders approved 2026-12-02), zones in the area accents · the 34 cities (the hub's list = `DOMAIN.md` → Cities) |
| 15 | `mlt-cta` | CTA band · Afghanistan CTA chip row | pill eyebrow, H2 "Bring practical learning into your next lunch hour", 1 paragraph · **Request a proposal** · **Browse all 231 topics** · 4 chips: Quick response · Flexible delivery · Practical topics · Tailored recommendations · IMG-02 |
| 16 | `mlt-faq` | FAQ | **10**, two columns of five, closed on load, one open at a time: what a lunch talk is · how long (60 minutes; 2, 3 or 4 hours on request) · who it suits · tailoring · onsite and online · group size ("tell us your numbers", no figure) · help choosing · what a proposal needs · which topics (231 in 10 areas) · how to book ("we reply within 1 working day", the hub's own promise) |
| — | `mlt-enquire` | enquiry | the leadership enquiry block in the theme: form card `[forminator_form id="11887"]` + midnight panel (231 talks · 60-minute sessions · onsite or live online; "What happens next" 4 steps; contact@knowlesti.sg; quick-reply line; no phone line) · privacy line without a link (no privacy page) · the dial-code fix (`forms.md`, `ml-dial` → `mlt-dial`) |
| — | — | footer | not built: the site's own Elementor footer (the global KTI footer) |

Left out (leadership-only, `LUNCH-MOTHER-PAGE.md`): compare · journey · skills · insights · applications · facilitators ·
practice · standard vs customised. The hub's "Top 33" download band: dropped (default 13).

## Areas (`talk-catalogue.md`, checked 2026-12-03)
Order and counts: Communication & Presentation 40 · Leadership & People Management 29 · Productivity & Time 19 ·
Well-being & Resilience 18 · Thinking & Problem-Solving 18 · Mindset & Personal Growth 27 · Teamwork & Workplace
Relationships 15 · Customers, Sales & Marketing 18 · Diversity, Respect & Safety 19 · Career & Workplace Skills 28 = 231.
Each area has one new line (in the catalogue under its heading). 20 rows moved from the tool's suggestion:
- → **Mindset & Personal Growth:** Personal SWOT Analysis, The Lost Art of Introspection (from Thinking), The Importance
  of Persistence (from Productivity).
- → **Productivity & Time:** Email Management, Meeting Management (from Leadership).
- → **Well-being & Resilience:** Emotion Management (from Leadership), Tolerance of Change & Uncertainty (from Diversity).
- → **Communication & Presentation:** Facilitation Skills (from Career).
- → **Career & Workplace Skills:** Event Planning (from Productivity); Adult Learning – Mental Skills (Well-being) and –
  Physical Skills (Mindset), Developing a Lunch and Learn (Mindset) beside the other training topics; Social Media in the
  Workplace (Customers); the business-process talks Archiving and Records Management, Contract Management, Knowledge
  Management, Project Management, Risk Assessment and Management, Supply Chain Management (Leadership) and Budgets and
  Financial Reports (Communication).

## Open questions (the build uses the default)
1. **Theme**: palette **A** (picked in the Intake command; recorded).
2. **H1**: **"Lunch & Learn Talks in Nigeria"** (user, 2026-12-03). Recorded.
3. **Areas**: default **the 10 areas and 231 rows above**, with their one-line descriptions as written in the catalogue.
4. **Featured six** (§2): default **Presentation Skills · Change Management · Time Management · Stress Management ·
   Emotional Intelligence · Customer Service**.
5. **Prices**: **none** on the page (user: "Prices: none"; kept in the catalogue). Recorded.
6. **Stand-in photos**: default **8447** (hero) and **8446** (CTA). Stage 4 only on the user's word.
7. **Form**: **11887**, subject *Lunch Talk Enquiry (Nigeria)*, sender it@ssgc.group (as 11723 / 11870). Its name is
   the same as the old form **8530** (the earlier single Lunch Talk pages' form, left alone): default **keep the name**
   (the ID tells them apart); say if it should read e.g. "Lunch Talks Hub Enquiry (Nigeria)".
8. **Download band** ("Top 33 Corporate Lunch & Learn Talks", WPForms 76): **dropped**; it returns when the user supplies
   the PDF.
9. **At the push**: the live page keeps its own Yoast title (empty today) and takes the draft's meta description and
   keyphrase (default, as the other mother pages).
10. **Talk names**: seven follow their talk page's own H1 (Organisational Skills, Call/Contact Centre Training,
    Developing Corporate Behaviour, Health, Preventing Sexual Harassment in the Workplace, Being Friendly but Staying
    Professional). Default: **as in the catalogue**.
11. **Keyphrase**: default **"lunch talks in Nigeria"** (in the meta description; every word of it is in the new H1).
    Alternative: "lunch and learn talks in Nigeria".
12. **Live page's WordPress title at the push**: default **keep "Lunch Talks in Nigeria"** and its slug (the push keeps
    them; the page shows the new H1). Say if the live title should also become "Lunch & Learn Talks in Nigeria".
