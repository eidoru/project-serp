# Corporate Mother Page — Content Checklist

**Source: the Nigeria leadership mother page** (`products/motherpages-leadership/rules/leadership-checklist.md` and its
signed-off build), re-written for the corporate training courses hub on 2026-12-03 (user: "just follow the look and feel
of … leadership-training-courses-in-nigeria"; no mock-ups). Every domain's page holds these sections; the look is the
domain's leadership page (`CORPORATE-PAGE.md` → About the look). The starter builds all of them.

- Placeholders: `[Country]` · `[N]` = the real number of courses (unique) · `[K]` = the real number of categories
  (`P/course-catalogue.md`) · `[demonym]` = the domain's word for its people ("Nigerian").
- Every section except the hero: small uppercase eyebrow + H2 with an accent second half + intro (the leadership head).
  No section numbers. One H1 only. Ids `mc-<name>` in the `.mc-page` wrapper.
- **Courses are real:** every course named on the page is a course page of the domain, linked (`P/course-catalogue.md`).
- **Proof is real** (`shared/rules/content-rules.md` → Honesty). Spelling: the domain's.
- **Order and sections** (user, 2026-12-04; `shared/rules/fidelity.md` → Section order): the rows below come in the
  page's order, which is the leadership mock-ups' (01–21, the enquiry after the CTA); no section the mock-ups lack
  (no logo strip, no category cards: the catalogue's category list opens each category).

| # | id | Section (leadership section it copies) | Must contain |
|---|---|---|---|
| 1 | `mc-hero` | **Hero** (hero) | no breadcrumb (U36) · eyebrow "Corporate training for [demonym] organisations" · **H1 "Corporate Training Courses in [Country]"** · subtitle · 2–3 line intro naming the range (communication, customer service, leadership, sales, strategy) and "[N] courses in [K] categories" · buttons **Browse all [N] courses** (→ `#mc-catalogue`) · **Request a proposal** (→ `#mc-enquire`) · 4 fact chips ([N] courses in [K] categories · onsite, virtual or blended · delivered across [Country] · customised) · hero photo |
| 2 | `mc-what` | **What is corporate training for organisations?** (what is) | 3 short paragraphs · 4 numbered cards (build core skills · work better together · serve customers · lead and improve) · facts strip (6): best for · common goals · who attends · typical duration (no invented figure) · delivery options · customisation |
| 3 | `mc-problems` | **What are you trying to improve in your team?** (problems) | 6 cards: tag, the problem in a manager's words, 1 line, **one real recommended course** each (6 different categories) · band "Not sure which course is right?" → `#mc-enquire` |
| 4 | `mc-popular` | **Popular corporate training** (featured) | 6 real courses from 6 different categories: category tag, icon, name, 1 line, audience chip, the whole card one link |
| 5 | `mc-catalogue` | **All [N] corporate training courses** (catalogue) | search over every course · All + every category (with counts; `data-tab` = the hub's tab number) · every course once, A–Z, numbered per view, linked (opens in a new tab), paged; "Showing n of [N]"; an empty-search message with a reset · `#elementor-tab-title-<tab>` opens its category |
| 6 | `mc-pathways` | **Who it's for and where to start** (pathways) | 3 audience cards (every employee · teams & front-line staff · managers & leaders), each 3 numbered real courses · intro links the domain's **leadership mother page** if it exists · band "Not sure where to start?" → `#mc-enquire` (no level legend: the hub has no levels) |
| 7 | `mc-compare` | **Compare popular courses** (compare) | 4 real courses from 4 different categories, one card each (the whole card links the course): **category** (the hub has no levels) · when to choose · main purpose · best for |
| 8 | `mc-journey` | **Capability development journey** (journey) | 5 numbered steps (Assess · Build · Collaborate · Apply · Sustain) · "Outcomes" card with 6 lines, framed as what the training aims for (no figures) |
| 9 | `mc-skills` | **Skills & capabilities** (skills) | 6 skill cards tagged with the pathways' groups (Core skills · Team skills · Leadership, 2 each): icon, tag, name, 1 line · band "From knowledge to capability" → `#mc-catalogue` |
| 10 | `mc-applications` | **Workplace applications** (applications) | 6 function cards (operations · sales & marketing · customer service · HR & people · project teams · management), 4 bullets each · band → `#mc-enquire` |
| 11 | `mc-local` | **Corporate training in [Country]** (in [Country]) | 4 delivery cards · the country's one map (`C/map/`) with its legend · real cities from `DOMAIN.md` |
| 12 | `mc-delivery` | **How training is delivered** (delivery) | 5 steps (Understand · Contextualise · Learn · Practise · Apply) · "What you can expect" (8 ticks) |
| 13 | `mc-formats` | **Programme formats & duration** (formats) | 6 rows (lunch & learn · half-day · 1-day · 2-day · multi-session · custom programme): duration, best for, delivery chips, key benefit; **no prices**; stacked on phones · band → `#mc-enquire` |
| 14 | `mc-custom` | **Standard vs customised** (custom) | 2 lists of 5 · 5 customisation steps · band → the domain's **Customized page** |
| 15 | `mc-facilitators` | **Expert facilitators** (facilitators) | 6 matching criteria · band → `#mc-enquire` |
| 16 | `mc-testimonials` | **Real feedback. Real impact.** (testimonials) | the 3 real reviews the leadership page shows, word for word: logo, quote, organisation |
| 17 | `mc-practice` | **Training in practice** (practice) | 3 **example programmes** (sector only, no company names, no results claimed): challenge · audience · solution · application; the intro says they are illustrations |
| 18 | `mc-insights` | **Insights** (insights) | 5 short idea cards, no links (the last: good practice applied in [Country]) |
| 19 | `mc-related` | **More ways to train with us** (related topics) | the domain's leadership mother page · Customized page · Lunch Talks hub, each a real page, icon + name + 1 line |
| 20 | `mc-faq` | **FAQ** (FAQ) | **exactly 10**, two columns of five, closed on load, one open at a time; answers from KTI's published information (no prices, "within 1 working day") |
| 21 | `mc-cta` | **Build a more capable team across your organisation** (CTA band) | eyebrow, H2, 1 paragraph, buttons **Request a proposal** (→ `#mc-enquire`) · **Browse all [N] courses** (→ `#mc-catalogue`) · photo |
| — | `mc-enquire` | **Enquiry** (enquiry) | the leadership enquiry block: form card (the domain's **corporate form**) + deep panel (3 real facts: [N] courses · [K] categories · 3 ways to train; "What happens next" 4 steps; email + quick reply; no phone line) |
| — | — | **Footer** | the site's own footer where it is the global KTI footer (Elementor sites); Avada sites: the in-page global footer (`shared/rules/footer.md`) |

Card bands (D8) sit **2–3 sections apart, never in adjacent sections, none in the FAQ** (U39; user, Portugal corporate
Tweaks 1, 2026-12-08: *"Make sure the card bands are not adjacent to each other and have a spacing between 2-3 sections.
But don't add a card band in the FAQ section."*). The bands named per section above are candidates: keep e.g. §3 · §6 ·
§9 · §13 · §17; a section between them keeps its button as a plain centred row (Portugal builder: `act()`).

## Photos (2, `shared/rules/fidelity.md`)
Hero (IMG-01) · CTA band (IMG-02). Icons are inline SVG: line icons from the leadership builder, card icons from
`shared/tools/kti_cardart.py`'s library (white + amber on the deep strip). Hidden on phones ≤767px.

## SEO
Yoast SEO title = H1 · keyphrase "corporate training courses in [Country]" · meta description 120–140 characters with the
keyphrase and the real course count · breadcrumb = H1. The draft carries them; the push leaves the live page's own Yoast
title unless the user says otherwise (its description and keyphrase are added, as on the leadership page).
