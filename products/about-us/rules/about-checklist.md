# About Us Page — Content Checklist

**Source:** written 2026-12-08 when the product was set up, from the domain pages KTI already publishes (the
Philippines About page, `/about-us/`, and Nigeria's) and the house rules. **Provisional:** when the user gives a checklist
of their own, it replaces this one (record the date). The mock-ups set the look and the section order; this file says what
each section must contain. Content is required; design is flexible (`shared/rules/design-rules.md`).

- Placeholders: `[Country]` = the domain's country · `[City]` = a main city there.
- Tags: **Fixed** = the same facts on every domain (only the country changes) · **Per country** = set per domain.
- **Facts:** only those in `products/about-us/ABOUT-PAGE.md` → *Facts KTI publishes*, the domain's live About page, or
  the user (each recorded in `C/DOMAIN.md` → *About Us Page* → *Company facts*). No statistic, award, client logo or
  named staff member without a source (`shared/rules/content-rules.md` → Honesty).
- **Optional** (keep if the country's mock-up has it, else leave out): §8 facilitators, §9 testimonials, §12 delivery.
- Every section except the hero: small uppercase eyebrow + H2 + intro, unless noted. No section numbers. One H1 only.

| # | id | Section | Must contain |
|---|---|---|---|
| 1 | `au-hero` | **Hero** | Eyebrow "Knowles Training Institute · [Country]" · **H1 "About Knowles Training Institute [Country]"** (only H1) · 1–2 lines: KTI helps organisations across [Country] build stronger people, teams and leaders through practical corporate training · 2 buttons: **explore corporate training courses** (→ the hub) and **discuss your training needs** (→ the Contact page) · a **facts strip** of 3–5 real facts (headquarters Singapore · 1,500+ courses · training since 2010 · onsite, venue or virtual · founder Sancy Suraj) · hero photo |
| 2 | `au-who` | **Who we are** | What KTI does and for whom (corporate training for organisations, teams and leaders; standard or customised programmes; the right facilitator for each programme; practical focus) · a **company profile** (company *Knowles Training Institute Private Limited* · business · headquarters · founder · portfolio · core areas · training model) · (optional) photo |
| 3 | `au-story` | **Our story** | A short timeline of real milestones: 2010 the training journey begins (Pinnacle Minds, one course) · the early years (more programmes) · expansion (leadership, communication, management, sales…) · Knowles Training Institute founded · today 1,500+ courses. No invented years |
| 4 | `au-values` | **What we believe** | One line (training should change what happens after the training room) + 3 beliefs (icon + name + 1 line): relevant to the workplace · practical enough to apply · connected to an organisational objective |
| 5 | `au-method` | **How we work** (the Knowles training method) | 6 numbered steps (name + 1 line): Understand · Design · Match · Deliver · Apply · Evaluate · a closing line on the internal training-design checklist |
| 6 | `au-topics` | **What we teach** | 6 training areas (icon + name + 1 line + link to a **real category page** or the hub's `#tab-…`, checked for content): leadership & management · communication · sales & negotiation · customer service · artificial intelligence · human resources (or the domain's own top categories) · "View all training categories" → the hub |
| 7 | `au-founder` | **Meet the founder** | Sancy Suraj, Founder and CEO: 2–3 lines on his path (memory sport → workplace learning, Pinnacle Minds 2010) · his real milestones (World Memory Championship for Singapore · Guinness World Record, 160-colour sequence · author, *My First Million Digits of Pi*) · (optional) a short quote from the live page · link "Read the full founder profile" → the knowlesti.sg profile (new tab). His photo only from the Media Library or the user, never generated |
| 8 | `au-facilitators` | **Our facilitators** (optional) | A network of experienced facilitators and subject specialists, each matched by subject expertise, industry experience and learning objectives · (optional) industries served (a list, no client names unless real) |
| 9 | `au-testimonials` | **What clients say** (optional) | 3 real reviews, word for word, from the domain's reviews page (another KTI domain's if it has none): company logo, quote and attribution name only, no course, no date (`shared/rules/content-rules.md` → Testimonial card format) |
| 10 | `au-faq` | **FAQ** | Heading (e.g. "What should organisations look for in a training provider?") + intro naming [Country] · **exactly 10**, closed on load, one open at a time, **two columns of 5** (one on phones); topics: who KTI is · where KTI is based and where it trains in [Country] · how many courses · standard vs customised · how facilitators are chosen · delivery formats · group sizes · how to start an enquiry (→ the Contact page) · certificates · how long KTI has trained. Answers from KTI's published information, never invented |
| 11 | `au-cta` | **Closing CTA** | Heading (e.g. "Ready to build a stronger team?") + 1 line · buttons = the hero's buttons (same text, order and targets) · (optional) [Country] photo as the background |
| 12 | `au-delivery` | **Delivery across [Country]** (optional) | Onsite at your premises, an arranged venue or live online, anywhere in [Country] · (optional) the country's one map (`C/map/`) with its cities, the same as on the other products |
| — | `au-footer` | **Global footer** | Not part of the checklist: the common KTI footer (`shared/rules/footer.md`). Avada: in-page, theme footer hidden · Elementor: the site's own footer (`data-site-footer`) |

## Photos (~4, `shared/rules/fidelity.md`)
Hero (a facilitator with a team in a [Country] workplace) · who we are (colleagues planning) · facilitators or delivery
(a session in progress) · CTA background ([Country] city or office). Medium shots, natural light, no writing on boards
or screens, no logos. The founder's photo is never generated. Decorative photos are hidden on phones ≤767px.

## SEO & final checks
Written in the section map (Stage 1), set at the first save (Stage 2): Yoast SEO title = the H1 (on the draft; the live
page keeps its own title at the push unless the user says otherwise) · keyphrase "Knowles Training Institute [Country]" ·
meta description 120–140 characters with the keyphrase · breadcrumb = the H1. At Stage 4: featured image = the hero.
Media Library alt text set with the final photos (`kti.finalPhotos`).
