# Lunch Mother Page — Content Checklist

**Source: the Nigeria leadership mother page's structure** (`products/motherpages-leadership/rules/leadership-checklist.md`
and its signed-off build) and the Afghanistan lunch page's sections (`reference/afghanistan-lunch-reference.html`),
written for the lunch talks hub on 2026-12-03 (user: "base your page structure on the leadership page … the overall
'theme' of the web page is wholly different"; no mock-ups). Every domain's page holds these sections; the theme is the
page's own (`LUNCH-MOTHER-PAGE.md` → About the look).

- Placeholders: `[Country]` · `[N]` = the real number of talks · `[K]` = the number of areas (`P/talk-catalogue.md`) ·
  `[demonym]` = the domain's word for its people ("Nigerian").
- Every section except the hero: small uppercase eyebrow + H2 with an accent second half + intro (the leadership head,
  in the theme's colours). No section numbers. One H1 only. Ids `mlt-<name>` in the `.mlt-page` wrapper.
- **Talks are real:** every talk named on the page is a talk page of the domain, linked (`P/talk-catalogue.md`).
- **Proof is real** (`shared/rules/content-rules.md` → Honesty); **no prices** unless the user asks. Spelling: the domain's.
- **Order and sections** (user, 2026-12-04; `shared/rules/fidelity.md` → Section order): the rows below come in the
  page's order, which is the leadership mock-ups' (01–21, the enquiry after the CTA); no section the mock-ups lack
  (no logo strip, no benefit cards).

| # | id | Section (the leadership section whose place it takes · the reference part it follows) | Must contain |
|---|---|---|---|
| 1 | `mlt-hero` | **Hero** (hero · Afghanistan lunch hero) | no breadcrumb (U36) · pill eyebrow "Corporate lunchtime talks" (the H1 already says lunch & learn) · **H1 "Lunch & Learn Talks in [Country]"** (user, 2026-12-04: "Lunch & Learn Talks", as Nigeria) · subtitle "Practical lunchtime learning for [demonym] organisations" · 2–3 line intro (60-minute talks on [N] topics, onsite or live online, short enough for the working day) · buttons **Browse all [N] topics** (→ `#mlt-topics`) · **Request a proposal** (→ `#mlt-enquire`) · 4 fact chips (60-minute talks · longer sessions on request · [N] topics in [K] areas · onsite or live online across [Country]) · hero photo |
| 2 | `mlt-what` | **What is a lunch & learn talk?** (what is) | 2–3 short paragraphs from the hub's own description (the lunch hour, 60 to 90 minutes in the hub's words, an informal setting, a cafeteria, conference room or auditorium, lunch provided or brought) · 4 numbered cards (fits the lunch hour · relaxed and open · learn together · use it the same week) · facts strip (6): length (60 minutes, longer on request) · when · where · who attends · lunch · tailoring |
| 3 | `mlt-problems` | **What does your team need to talk about?** (problems) | 6 cards: tag, a need in a manager's words, 1 line, **one real recommended talk** each (6 different areas) · band "Not sure which talk fits?" → `#mlt-enquire` |
| 4 | `mlt-featured` | **Start with these lunch talks** (featured · featured topics) | 6 real talks from 6 areas: top-strip picture card (illustration + white icon + area pill), name, 1 line, "View talk"; the whole card one link |
| 5 | `mlt-topics` | **Browse all [N] lunch talk topics** (catalogue · topic directory) | search over every talk · area chips (All + every area, counts) · talk tiles A–Z (area mark + label, name ≤ 2 lines, "View talk", new tab), paged (12 at 1440, 8 on phones), "Showing n of [N]", a dot pager on every view (≤ 9 dots, sliding; user 2026-12-04), empty-search message with a reset |
| 6 | `mlt-pathways` | **Talks for every team** (pathways) | 3 audience cards (all employees · teams & front-line staff · managers & leaders), each 3 numbered real talks · band → `#mlt-enquire` |
| 7 | `mlt-compare` | **Compare popular talks** (compare) | 4 real talks from 4 different areas, one card each (the whole card links the talk): **area** · when to choose · main purpose · best for |
| 8 | `mlt-journey` | **Lunch talk journey** (journey) | 5 numbered steps (Start · Discuss · Try · Repeat · Embed: from one talk to a series) · "Outcomes" card with 6 lines, framed as aims (no figures) |
| 9 | `mlt-skills` | **Skills & capabilities** (skills) | 6 skill cards, each tagged with a talk area in its colour: icon, tag, name, 1 line · band "From knowledge to capability" → `#mlt-topics` |
| 10 | `mlt-applications` | **Workplace applications** (applications) | 6 function cards (operations · sales & marketing · customer service · HR & people · project teams · management), 4 lines each · band "Discuss your use cases" → `#mlt-enquire` |
| 11 | `mlt-local` | **Lunch talks across [Country]** (in [Country] · delivery across) | 4 delivery cards (onsite at your office · live online · a venue arranged for your team · central coordination) · the country's one map (`C/map/`) with its legend · real cities (the hub's list, `DOMAIN.md`) |
| 12 | `mlt-how` | **How a lunch talk runs** (delivery) | 5 steps (Choose · Tailor · Talk · Discuss · Take away) · "What your team gets" (6–8 ticks: a focused talk, examples from their work, discussion, Q&A, takeaways…) |
| 13 | `mlt-formats` | **Session lengths** (formats) | rows: 60-minute lunch talk (standard) · 2-hour session · 3-hour session · 4-hour session (the hub's "2 hours, 3 hours and even 4 hours") · a series of talks (several topics over weeks): duration, best for, delivery chips; **no prices**; stacked on phones · band → `#mlt-enquire` |
| 14 | `mlt-tailored` | **A lunch talk shaped around your team's goals** (custom · tailored) | 3 icon cards (choose the right topic · contextualise the examples · make it practical) · pill line "Available onsite at your office, live online, or at a venue arranged for your team" |
| 15 | `mlt-facilitators` | **Expert facilitators** (facilitators) | 6 matching criteria (subject expertise · engaging delivery · audience fit · workplace relevance · onsite or online · your requirements) · band → `#mlt-enquire` |
| 16 | `mlt-testimonials` | **Real feedback. Real impact.** (testimonials) | the 3 real reviews the leadership page shows, word for word: logo, quote, organisation |
| 17 | `mlt-practice` | **Lunch talks in practice** (practice) | 3 **example programmes** (sector only, no company names, no results claimed), each naming real talks: challenge · audience · solution · application; the intro says they are illustrations |
| 18 | `mlt-insights` | **Insights** (insights) | 5 short idea cards, no links (the last: ideas applied in [Country]) |
| 19 | `mlt-related` | **More ways to train with us** (related topics) | the domain's leadership mother page · corporate courses hub · Customized page, each a real page: icon + name + 1 line |
| 20 | `mlt-faq` | **FAQ** (FAQ) | **exactly 10**, two columns of five, closed on load, one open at a time: what a lunch talk is · how long · who it suits · tailoring · onsite and online · group size (no figure: "tell us your numbers") · help choosing · what a proposal needs · which topics · how to book; answers from KTI's published information ("within 1 working day") |
| 21 | `mlt-cta` | **Bring practical learning into your next lunch hour** (CTA band) | pill eyebrow, H2, 1 paragraph, buttons **Request a proposal** (→ `#mlt-enquire`) · **Browse all [N] topics** (→ `#mlt-topics`) · a row of 4 feature chips (quick response · flexible delivery · practical topics · tailored recommendations) · photo |
| — | `mlt-enquire` | **Enquiry** (enquiry) | the leadership enquiry block in the theme: form card (the domain's **lunch form**) + deep panel (3 real facts: [N] talks · 60-minute sessions · onsite or live online; "What happens next" 4 steps; email + quick reply; no phone line) |
| — | — | **Footer** | the site's own footer where it is the global KTI footer (Elementor sites); Avada sites: the in-page global footer (`shared/rules/footer.md`) |

## Photos (2, `shared/rules/fidelity.md`)
Hero (IMG-01) · CTA band (IMG-02). Icons are inline SVG: line icons from the leadership builder (recoloured by the
theme), card art from `shared/tools/kti_cardart.py`'s library in the theme's colours. Hidden on phones ≤767px.

## SEO
Yoast SEO title = H1 · keyphrase "lunch talks in [Country]" · meta description 120–140 characters with the keyphrase
and the real talk count · breadcrumb = H1. The draft carries them; the push leaves the live page's own Yoast title unless
the user says otherwise (its description and keyphrase are added, as on the other mother pages).
