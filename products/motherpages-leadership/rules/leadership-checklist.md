# Leadership Mother Page — Content Checklist

**Source: the user's Nigeria mock-ups, 2026-12-02** (`countries/Nigeria/motherpages-leadership/templates/`, 7 images,
22 numbered sections), turned into a checklist the same day so every domain's page holds the same sections ("on other
domains, the page is the same": user, 2026-12-02). Content is required; the look follows each domain's own mock-ups or,
without new mock-ups, the Nigeria page's `DESIGN.md` re-coloured for the domain.

- Placeholders: `[Country]` · `[N]` = the real number of leadership courses on the domain (`P/course-catalogue.md`).
- Every section except the hero: small uppercase eyebrow with a short line + H2 + intro. **No section numbers** (D1:
  the mock-ups' big "01"…"22" go). One H1 only.
- **No breadcrumb** in the hero or anywhere on the page (`shared/rules/design-rules.md` U36, user 2026-12-04); Yoast's breadcrumb title and hidden schema stay.
- **Courses are real:** every course name on the page is a course page of the domain, linked (`P/course-catalogue.md`).
  The mock-up names ("Transforming a Manager to Leader", "Coaching for Leaders"…) are replaced by the closest real course.
- **Proof is real** (`shared/rules/content-rules.md` → Honesty): no invented counts, ratings, reviewers or results.
- Spelling: the domain's (UK on Nigeria). Ids `ml-<name>` in the `.ml-page` wrapper.
- **Optional** (keep if the domain's mock-ups have them): handwritten taglines (U21 spacing), the skyline art in section
  headers, the small country silhouettes (decorative only, behind content, U24).
- **Order and sections** (user, 2026-12-15, Qatar: *"The mock-ups are there for the design. So do not follow the
  mock-ups as the definitive source of the content."*): the rows below, in this order, whatever a domain's mock-ups
  hold; the mock-ups give each section its look (`LEADERSHIP-PAGE.md` → About). Was (2026-12-04): the domain's mock-ups'
  order and set.

| # | id | Section | Must contain |
|---|---|---|---|
| 1 | `ml-hero` | **Hero** | Eyebrow "Leadership development for [Country] organisations" · **H1 "Leadership Training Courses in [Country]"** · subtitle line · 2–3 line intro (emerging supervisors to senior leaders; communication, coaching, team leadership, strategy, change, performance) · 2 buttons: **Browse all courses** (→ `#ml-catalogue`) · **Help me choose a course** (→ `#ml-enquire`) · 4 fact tiles: **[N] courses** · all levels · 3 formats (onsite / virtual / blended) · customised to your organisation · trust line only if a published figure exists · hero photo (leaders in a [Country] office meeting) · optional hand line |
| 2 | `ml-what` | **What is leadership training for organisations?** | 3 short paragraphs (what it is · the practical skills · built for [Country] workplace challenges) · 4 capability cards: Lead yourself · Lead a team · Develop others · Lead change · **facts strip** (6): best for (organisations of all sizes) · common goals · learning levels (emerging to senior) · typical duration (the real range, e.g. half a day to 5 days) · delivery options · customisation · link "Available courses: [N] courses across 6 capability areas →" (`#ml-catalogue`) |
| 3 | `ml-problems` | **What are you trying to fix in your team?** | 6 problem cards, each: tag (New leaders · Team performance · Communication · Talent development · Change · Senior leadership), the problem in a manager's words, 1 line, a link to **one real course** · card band "Not sure which course is right?" + button → `#ml-enquire` |
| 4 | `ml-featured` | **Featured Leadership Courses** | 6 real courses as cards: area tag, icon, name, 1–2 lines, audience + level chips, "View course →" (the whole card one link) · optional hand line |
| 5 | `ml-catalogue` | **Browse All Leadership Courses** | **every** course of the domain in **6 areas** (accordion, first open, the rest closed; one open at a time): area icon, name, 1 line, "<n> Courses" badge; inside, course cards (name, 1 line, "View course →"). Counts are the real counts |
| 6 | `ml-pathways` | **Who it's for and where to start** | intro · 3 pathway cards: Emerging leaders (Foundation) · Managers & team leaders (Intermediate) · Senior leaders (Advanced), each a 1-line promise, 2 lines, **3 numbered real courses of the card's own level, no level chips** (user, 2026-12-16), a level footer bar · photo (two professionals at a laptop) · band "Not sure where to start?" → `#ml-enquire` + level legend (Foundation · Intermediate · Advanced) |
| 7 | `ml-compare` | **Compare popular courses** | table of **4 real courses** (columns) × Level · When to choose · Main purpose · Best for; on phones it becomes 4 stacked cards (no sideways scroll) |
| 8 | `ml-journey` | **Leadership development journey** | 5 numbered steps (Prepare · Lead · Develop · Influence · Transform), icon + 1–2 lines · **Outcomes** panel: 6 ticked outcomes (aims, not claimed results) |
| 9 | `ml-skills` | **Skills & capabilities** | 6 skill cards with level chip (Direction · Communication · Delegation · Coaching · Influence · Strategic judgement) · band "From knowledge to capability" + button → `#ml-catalogue` |
| 10 | `ml-applications` | **Workplace applications** | 6 function cards (Operations · Sales · Customer service · HR & people teams · Project teams · Senior management), 4 bullets each · photo (a team working on a laptop) · button "Discuss your use cases" → `#ml-enquire` + 1 line |
| 11 | `ml-local` | **Leadership training in [Country]** | 4 cards: industry-relevant examples · leading across cultures · local facilitators (only if true: else "facilitators who know the region") · regional reach (real cities from `DOMAIN.md`, onsite or virtual) · 2 stat cards **only with published figures**, else 2 fact cards (e.g. [N] leadership courses · onsite across [Country] or live online) · optional hand line |
| 12 | `ml-delivery` | **How training is delivered** | 5 numbered steps with arrows (Understand · Contextualise · Learn · Practise · Apply) · "What you can expect" ticked list (7) |
| 13 | `ml-formats` | **Programme formats & duration** | table: format · duration · best for · delivery chips · key benefit; 6 rows (Lunch & learn · Half-day · 1-day · 2-day · Multi-session · Custom pathway); **no prices**; stacked cards on phones · band "Help me choose the right format" → `#ml-enquire` |
| 14 | `ml-custom` | **Standard vs customised** | 2 lists (What stays standard · What we customise, 5 ticks each) · photo (two colleagues with a tablet) · 5 customisation steps (Contextualise · Personalise · Localise · Align · Measure) · button "Discuss customised training" → the domain's **Customized page** |
| 15 | `ml-facilitators` | **Expert facilitators** | 6 matching criteria (subject expertise · leadership experience · audience fit · industry relevance · delivery capability · programme requirements) · band "Matched to your organisational goals" + button → `#ml-enquire` |
| 16 | `ml-testimonials` | **Testimonials** | 3 **real** reviews, word for word, similar length: company logo, quote, attribution name only (no photo, job title, course or date unless the source names them) · stat tiles **only if published** · link "Read all reviews →" only to a real reviews page · optional hand line |
| 17 | `ml-practice` | **Training in practice** | 3 **example programmes** (sector only, no company names): challenge · audience · solution · application written as what the programme is designed to do (no claimed results) · photo (facilitator and participant in conversation) · optional hand line |
| 18 | `ml-insights` | **Insights** | 5 short idea cards (promotion is not preparation · pathways beat one-offs · managers learn through practice · levels need different depth · context changes application); no links unless a real article exists |
| 19 | `ml-related` | **Related topics** | 6 related categories → **real category pages or the course hub's tabs** (checked for content), icon + name + 1 line · the brochure band only if a real PDF exists |
| 20 | `ml-faq` | **FAQ** | **exactly 10**, closed on load, one open at a time, in the order of the mock-up's 4 groups (Definition · Selection · Comparison · Commercial & logistics), **no group heads** (user, 2026-12-16); answers from KTI's published information (no prices, no invented promises; "within 1 working day") · band "Still have a question?" → `#ml-enquire` |
| 21 | `ml-cta` | **Build better leaders across your organisation** | **full-width** deep-colour band, never a card (user, 2026-12-16) (skyline art), eyebrow, H2, intro, 3 benefit points (no invented counts), 2 buttons: explore corporate training courses (hub) · get a recommendation (`#ml-enquire`) · 4 service points (fast response · tailored recommendations · flexible delivery · end-to-end support) |
| — | ~~`ml-enquire`~~ | **No enquiry section** (user, 2026-12-14: *"there is no enquiry section for Leadership pages"*; the enquiry buttons → the site's Contact page). Was: **Enquiry** (Add: the mock-ups have no form) | the Customized enquiry layout (`shared/rules/forms.md` → Around the form): solid deep-colour panel + white form card · the domain's Customized form · privacy line |
| 22 | — | **Footer** | the site's own footer where it is the global KTI footer (Elementor sites); Avada sites: the in-page global footer (`shared/rules/footer.md`); an Elementor site whose own footer is not the global one (Mauritius): the in-page global footer, the site's hidden on this page (user, 2026-12-08) |

Card bands (D8) sit 2–3 sections apart, never in adjacent sections (U39, user 2026-12-08); a band's button in a section next to a band's goes in a plain centred row.

## Photos (~6, `shared/rules/fidelity.md`)
Hero · who-it's-for (§6) · workplace (§10) · standard-vs-customised (§14) · training in practice (§17) · CTA / section-header
skyline. Testimonial portraits are not used (logos instead). Icons are inline SVG. Customized's photo rules apply (medium
shots, faces large, no writing on boards). Hidden on phones ≤767px except the hero.

## SEO
Yoast SEO title = H1 · keyphrase "leadership training courses in [Country]" · meta description 120–140 characters with
the keyphrase · breadcrumb = H1. The draft carries them; the push leaves the live page's own Yoast fields unless the
user says otherwise.
