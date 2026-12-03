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

| # | id | Section (leadership section it copies) | Must contain |
|---|---|---|---|
| 1 | `mc-hero` | **Hero** (hero) | breadcrumb Home › H1 · eyebrow "Corporate training for [demonym] organisations" · **H1 "Corporate Training Courses in [Country]"** · subtitle · 2–3 line intro naming the range (communication, customer service, leadership, sales, strategy) and "[N] courses in [K] categories" · buttons **Browse all [N] courses** (→ `#mc-catalogue`) · **Request a proposal** (→ `#mc-enquire`) · 4 fact chips ([N] courses in [K] categories · onsite, virtual or blended · delivered across [Country] · customised) · hero photo |
| 2 | `mc-categories` | **Training categories** (featured cards) | one card per hub category: icon, "[n] courses", name, one line; the card opens that category in `#mc-catalogue` (`data-pick`) · a last card *Not sure where to start?* → `#mc-enquire` |
| 3 | `mc-catalogue` | **All [N] corporate training courses** (catalogue) | search over every course · All + every category (with counts; `data-tab` = the hub's tab number) · every course once, A–Z, numbered per view, linked (opens in a new tab), paged; "Showing n of [N]"; an empty-search message with a reset · `#elementor-tab-title-<tab>` opens its category |
| 4 | `mc-popular` | **Popular corporate training** (featured) | 6 real courses from 6 different categories: category tag, icon, name, 1 line, audience chip, the whole card one link |
| 5 | `mc-what` | **What is corporate training for organisations?** (what is) | 3 short paragraphs · 4 numbered cards (build core skills · work better together · serve customers · lead and improve) · facts strip (6): best for · common goals · who attends · typical duration (no invented figure) · delivery options · customisation |
| 6 | `mc-problems` | **What are you trying to improve in your team?** (problems) | 6 cards: tag, the problem in a manager's words, 1 line, **one real recommended course** each (6 different categories) · band "Not sure which course is right?" → `#mc-enquire` |
| 7 | `mc-pathways` | **Who it's for and where to start** (pathways) | 3 audience cards (every employee · teams & front-line staff · managers & leaders), each 3 numbered real courses · intro links the domain's **leadership mother page** if it exists · band "Not sure where to start?" → `#mc-enquire` (no level legend: the hub has no levels) |
| 8 | `mc-applications` | **Workplace applications** (applications) | 6 function cards (operations · sales & marketing · customer service · HR & people · project teams · management), 4 bullets each · band → `#mc-enquire` |
| 9 | `mc-delivery` | **How training is delivered** (delivery) | 5 steps (Understand · Contextualise · Learn · Practise · Apply) · "What you can expect" (8 ticks) |
| 10 | `mc-formats` | **Programme formats & duration** (formats) | 6 rows (lunch & learn · half-day · 1-day · 2-day · multi-session · custom programme): duration, best for, delivery chips, key benefit; **no prices**; stacked on phones · band → `#mc-enquire` |
| 11 | `mc-custom` | **Standard vs customised** (custom) | 2 lists of 5 · 5 customisation steps · band → the domain's **Customized page** |
| 12 | `mc-facilitators` | **Expert facilitators** (facilitators) | 6 matching criteria · band → `#mc-enquire` |
| 13 | `mc-practice` | **Training in practice** (practice) | 3 **example programmes** (sector only, no company names, no results claimed): challenge · audience · solution · application; the intro says they are illustrations |
| 14 | `mc-related` | **More ways to train with us** (related topics) | the domain's leadership mother page · Customized page · Lunch Talks hub, each a real page, icon + name + 1 line |
| 15 | `mc-testimonials` | **Real feedback. Real impact.** (testimonials) | the 3 real reviews the leadership page shows, word for word: logo, quote, organisation |
| 16 | `mc-trust` | **Organisations we have trained** (logo strip) | the logos of the published reviews page, moving strip, link to that page |
| 17 | `mc-local` | **Corporate training in [Country]** (in [Country]) | 4 delivery cards · the country's one map (`C/map/`) with its legend · real cities from `DOMAIN.md` |
| 18 | `mc-cta` | **Build a more capable team across your organisation** (CTA band) | eyebrow, H2, 1 paragraph, buttons **Request a proposal** (→ `#mc-enquire`) · **Browse all [N] courses** (→ `#mc-catalogue`) · photo |
| 19 | `mc-faq` | **FAQ** (FAQ) | **exactly 10**, two columns of five, closed on load, one open at a time; answers from KTI's published information (no prices, "within 1 working day") |
| — | `mc-enquire` | **Enquiry** (enquiry) | the leadership enquiry block: form card (the domain's **corporate form**) + deep panel (3 real facts: [N] courses · [K] categories · 3 ways to train; "What happens next" 4 steps; email + quick reply; no phone line) |
| — | — | **Footer** | the site's own footer where it is the global KTI footer (Elementor sites); Avada sites: the in-page global footer (`shared/rules/footer.md`) |

## Photos (2, `shared/rules/fidelity.md`)
Hero (IMG-01) · CTA band (IMG-02). Icons are inline SVG: line icons from the leadership builder, card icons from
`shared/tools/kti_cardart.py`'s library (white + amber on the deep strip). Hidden on phones ≤767px.

## SEO
Yoast SEO title = H1 · keyphrase "corporate training courses in [Country]" · meta description 120–140 characters with the
keyphrase and the real course count · breadcrumb = H1. The draft carries them; the push leaves the live page's own Yoast
title unless the user says otherwise (its description and keyphrase are added, as on the leadership page).
