# Course Page — Content Checklist

**Source: the user's checklist "Course Page Template", 2026-11-20** (PDF, based on *21st Century Skills in the
Workplace*, ae.knowlesti.com page 89481). It sets **what every course page contains**, on every domain. Layout, shapes,
card styles and colours follow that country's templates (`DESIGN.md`), within `shared/rules/design-rules.md`.
One of its lines is overridden by the user (2026-11-20): the form (§28, `shared/rules/forms.md`). Its "publish every
update right away" holds again since 2026-11-26: every change is saved straight to the page.

- **Placeholders:** `[Course]` = the course name · `[Country]` = the domain's country · `[City]` = a main city there.
- **Tags** (they decide where the text lives, `COURSE-PAGE.md` → Where the words live):
  **course** = written for each course (the *Course facts* block in `section-map.md`) · **fixed** = same text on every course page, only the country
  changes (`fixed-content.json`) · **country** = set once per domain (`DOMAIN.md`: locations, currency, prices, contact
  details, links, national goals).
- **Every section:** small label + heading + 1–2 sentence intro, unless noted. No section numbers (D1). One H1 only.
- **Optional** (keep if the country's template has them, else remove): handwritten taglines · bottom bars and banners ·
  decorative illustrations (skylines, dunes, patterns; behind the content, no height of their own: U24) · the items marked *(optional)*.
- **Handwritten lines** (user, 2026-11-25, every course page), where the page has them (`ctc-hand`): **always 2 or 3 sections without one between
  two that have one**, all the way down the page, never in neighbouring sections. The builder stops if this breaks.
- **Images are described, not fixed.** Every photo is set in [Country] (local people, offices, landmarks), has alt text,
  and is WebP. All of them are *country* images: one library per domain (Images, below).

| # | id | Section · purpose | Must contain |
|---|---|---|---|
| 1 | `ctc-hero` | **Hero** · names the course, sums up what it delivers, gives the two next steps | small label "Corporate Training Course" (fixed, design rule U23; user, 2026-11-25) · **only H1: "[Course] Training Course in [Country]"** (course) · 1-line subtitle (course) · 1–2 sentence description (course) · **IMG-01** professionals from [Country] in a training workshop, recognisably local · 2 buttons: enquire about this course (→ `#ctc-enquire`) and explore corporate training courses (→ course hub) (fixed) · **4 quick facts**: duration and format (2 days, in-person or virtual) · group size (1–25 participants) · practical results · delivered across [Country] (fixed / country) |
| 2 | `ctc-glance` | **Course at a glance** · what the course is, what it helps people do, focus, audience, outcomes | heading "What is the [Course] Training Course?" (course) **or** "Course at a Glance" with label "Course at a glance" (fixed; Nigeria uses this) · intro: 1 sentence, a practical two-day course and what it equips people with (course) · **direct answer**: 1–2 plain sentences on what it helps people do (course) · **3 facts: Focus, Designed for, Outcomes** (course) |
| 3 | `ctc-why` | **Why it matters in [Country]** · links the course to the country's economy, workforce and national goals | label "Why it matters in [Country]" (country) · heading + intro linking the course to [Country]'s economy and goals (course + country) · **4 points** (icon + heading + 1 line), **one names the national goal or vision** (e.g. "Supporting UAE Vision 2031") (course + country) · *(optional)* decorative illustration |
| 4 | `ctc-challenges` | **From challenges to business outcomes** · problems solved, skills that bridge them, results | heading + intro (course) · a **flow challenges → skills → outcomes**: ~**5** common workplace challenges in [Country] (course + country) · ~**6** [Course] skills that bridge them (course) · ~**5** business outcomes (course) · *(optional)* **IMG-12** a recognisable [Country] city view or landmark |
| 5 | `ctc-outcomes` | **What participants will be better able to do** | heading (e.g. "Practical skills for immediate impact") + intro (course) · **6 learning outcomes**, each icon + short action-word heading + 1 line (e.g. "Think critically: analyse situations, solve problems …") (course) |
| 6 | `ctc-apply` | **Where these skills make a difference** · everyday work situations | heading (e.g. "Real-world application across your organisation") + intro (course) · **IMG-02** people in [Country] applying the skills at work, e.g. a facilitator or team leader guiding a discussion (any shape or crop) · **8 application areas**, icon + short label (e.g. sales and business development, customer service, cross-functional collaboration) (course) |
| 7 | `ctc-framework` | **Course framework** · the course's named method, from understanding a challenge to acting on it | label naming the framework (e.g. "KTI [Name] Framework") (course) · heading + intro on what it achieves (course) · ~**5 building blocks**, name + 1 line, foundation → result, in any visual form (pyramid, steps, circle, layers) (course) · *(optional)* handwritten tagline |
| 8 | `ctc-curriculum` | **Course curriculum** · the ten modules, in order; also the agenda's session names | heading + intro saying it is a **two-day** course (course) · **10 numbered modules** with short titles (course) · card band with the button **"View detailed agenda"** (→ `#ctc-agenda`), its heading and line matching the curriculum (fixed) · **the modules match the agenda sessions (§18)** |
| 9 | `ctc-scenarios` | **Real workplace scenarios** practised in the course | heading (e.g. "Learn through situations that feel familiar") + intro (course) · **IMG-03** a diverse team in [Country] working through a business problem · **4 scenario cards**, title + 1 line + the skill it practises, **at least one set in a [City]** (course + country) · *(optional)* tagline e.g. "Real people. Real challenges. Real progress." |
| 10 | `ctc-choose` | **Why organisations choose this course** | heading **"Built for [Country] organisations, backed by results"** (country) · intro, 1 or 2 paragraphs as the space allows (fixed) · **IMG-04** a recognisable [Country] landmark or business district · **6 reasons**: [Country] relevance · practical and actionable · measurable impact · trusted by leading organisations · flexible and scalable (1 to 25 participants) · a long-term partner (fixed) |
| 11 | `ctc-audience` | **Who should attend** · who it is for and the goals that show it fits | heading (e.g. "Is this the right course for your team?") + intro (fixed) · **IMG-05** a team leader with colleagues at different career stages, in a [Country] workplace · **"Ideal for": 5 participant types** (fixed) · **"You may also consider this course if you want to": 5 goals** (course) · card band with 2 buttons, e.g. "Not sure this is the right course?": get help (→ form) and explore corporate courses (→ hub) (fixed) |
| 12 | `ctc-prereq` | **Prerequisites and experience level** | heading (e.g. "Open to diverse learners") + intro (fixed) · **3 points**: Prerequisites (none required) · Experience level (all levels, early career to senior leaders) · Team participation (minimum 1, maximum 25 per session) (fixed) · *(optional)* closing banner e.g. "A learning experience for everyone" |
| 13 | `ctc-assess` | **Assessment and learning diagnostic** · starting skills checked, training tailored, progress measured | heading (e.g. "Understand starting points. Maximise results.") + intro (fixed) · **IMG-06** a facilitator reviewing progress or results with a small team · **4 steps**: pre-course self-assessment · identify development areas · tailored learning experience · measure progress (fixed) · *(optional)* handwritten tagline |
| 14 | `ctc-local` | **Adapting the programme for [Country] organisations** · sectors, culture, national priorities | heading (e.g. "Local relevance. Global best practice.") + intro (country) · **IMG-07** doing business in [Country]: local professionals in a recognisably local setting, or a landmark standing for its economy (portrait or landscape) · **4 points**: [Country] business context (**naming its key sectors**) · cultural alignment · local case studies · supporting national priorities (country) |
| 15 | `ctc-custom` | **Customisation** · ways to tailor the course, with a route to the customised training page | heading (e.g. "A course shaped around your goals") + intro (fixed) · **6 options**: focus areas · industry relevance · team-specific outcomes · delivery and format · blended learning options · ongoing support (fixed) · **link to the Customized page**, e.g. a banner "Let's design the right solution for you" with a button (country link) |
| 16 | `ctc-formats` | **Choose your training format** · delivery ways and facilitator choice | heading (e.g. "Flexible formats for your organisation") + intro (fixed) · **IMG-08** training being delivered, **not a meeting**: a facilitator leading an interactive session at a client's office in [Country], or a participant in a live virtual class · **4 formats**: in-person at your premises · virtual training · public scheduled sessions · facilitator matching (fixed) |
| 17 | `ctc-learn` | **How participants learn** · five steps from first engagement to keeping the learning going | heading (e.g. "A hands-on and engaging learning experience") + intro (fixed) · **5 steps, 1 line each: Engage, Practise, Apply, Reflect, Sustain** (fixed) · *(optional)* closing tagline bar or card banner linking to the hub or the Customized page |
| 18 | `ctc-agenda` | **Two-day course agenda** · sessions, breaks, group size, venue | heading (e.g. "A practical journey from insight to impact") + intro (fixed) · **Day 1**: day title, 09:00–17:00, opens with welcome and course overview, closes with wrap-up and reflections (course sessions) · **Day 2**: day title, 09:00–17:00, opens with a recap, action planning before the close, closes with next steps (course sessions) · **breaks at the same times on both days**: morning, lunch, afternoon (fixed times, `fixed-content.json`) · **session names match the curriculum modules (§8)** · group size and venue: 1–25 participants; at your premises or a venue of your choice in [Country] (fixed / country) |
| 19 | `ctc-resources` | **Participant resources and post-course application** | heading (e.g. "Practical tools for continued growth") + intro (fixed) · **IMG-09** a participant using the course materials to apply what they learned (any setting, not necessarily devices) · **5 resources**: learner guide · course workbook · digital resources · course handouts · certificate of completion (fixed) · *(optional)* closing banner e.g. "Put learning into action" |
| 20 | `ctc-pricing` | **Pricing and investment** · price per format, team discounts | heading (e.g. "High-value training for a stronger workforce") + intro (fixed) · **4 price options**, each format + **price in the country's currency** + 1 line: Lunch Talk (1 hour) · Half Day · Full Day · 2 Day (country, `DOMAIN.md`) · **team discounts**: discounts for more than 2 participants, group discounts up to 40%, minimum 1 and maximum 25 participants (fixed) |
| 21 | `ctc-evidence` | **Corporate evidence** · track record, relevance, impact, partnership | heading (e.g. "Trusted by organisations across [Country]") + intro (country) · **4 proof points**: proven track record · practical and relevant · measurable impact · a long-term partner (fixed) · **IMG-10** a recognisable [Country] city view · *(optional)* image caption and tagline |
| 22 | `ctc-reviews` | **Reviews ("In their own words")** · real feedback, word for word | heading (e.g. "What participants tell us") + intro **with a link to [Country]'s reviews page** (country) · **3 real reviews, word for word** from [Country]'s reviews page, each with quote, company and **company logo** (country); **course title and date are not shown on the card** (user: New Zealand 2026-11-24, India 2026-11-25; every product, 2026-11-26: `shared/rules/content-rules.md` → Testimonial card format), but stay in the Course facts as the record of the source · no reviews page → real reviews from another KTI domain's (e.g. knowlesti.sg) · each logo matches its company; reviews differ from other course pages where possible |
| 23 | `ctc-faq` | **FAQ** · the questions buyers ask most, in dropdowns | heading (e.g. "Your questions answered") + intro **naming the course** (course) · *(optional)* **IMG-13** a [Country] landmark · **10 numbered questions**, all closed on load, one open at a time. Topics: main focus · who it suits · learning outcomes · where and how it is delivered in [Country] (at your office, a venue or virtual) · customisation · duration · number of participants · certificate · group discounts · how to get started · **the first 3 answers are written for the course, the other 7 are fixed** (`fixed-content.json`) · all answers based on KTI's published FAQ answers and course information, not invented |
| 24 | `ctc-courses` | **Top 6 corporate training courses** · other popular courses on the same site | heading + intro, then a card band with a **"Browse all courses"** button (→ hub) (fixed) · **6 course cards**, each icon or illustration + course area name + short tagline + link to a **real category page on that domain** (country links) |
| 25 | `ctc-locations` | **Training across [Country]** · where KTI delivers, on a map and in a list | heading (e.g. "Local delivery across [Country]") + intro on where KTI delivers, in-person and virtual (country) · **map of [Country] is the main element**: real borders (sharp at every size), each location at its true position and labelled (country; `shared/rules/layout-rules.md` → maps) · **location list** in text (cards, columns or a list), grouped by region if many (country) · *(optional)* side note and handwritten tagline |
| 26 | `ctc-cta` | **Take the next step** · the closing call to action | heading naming the course's aim and the country (e.g. "Build future-ready teams in [Country]") + intro (course + country) · **IMG-11** a wide, recognisable [Country] skyline or landmark **as the background** · button to view all courses (→ hub) (fixed) · **3 points**: develop your people (course) · drive better results · a stronger [Country] (country) |
| 27 | `ctc-process` | **From enquiry to delivery** · what happens after the first contact | heading (e.g. "A simple process, from conversation to impact") + intro (fixed) · **5 numbered steps**: get in touch · discuss and plan · confirm and prepare · deliver the training · follow up for lasting impact (fixed) · *(optional)* closing banner |
| 28 | `ctc-enquire` | **Get in touch** · the enquiry form and the country's contact details | heading (e.g. "Let's discuss your training needs") + intro (fixed) · **the Nigeria Customized form** (`shared/rules/forms.md`; user, 2026-11-20: this overrides the checklist's SG form layout and its "Training topic or course title" field) with consent + privacy-policy link, reCAPTCHA and submit; notifications to the country's enquiry inbox (`contact@knowlesti.sg`) · **contact details from the domain's Contact Us page**: office location, email, phone, business hours with time zone (country) · *(optional)* closing note naming the country |
| — | `ctc-footer` | **Footer** | Not in the checklist. Default: the global KTI footer (`shared/rules/footer.md`), built in-page and localised, theme footer hidden, as on the Customized pages (default 5, `COURSE-PAGE.md`) |

## Images (one library per domain)
Every image is a *country* image, so `P/image-prompts.md` and `P/images/` are written once and every course page of the
domain uses the same Media Library IDs (`DOMAIN.md` → *Image library*). The images show training and work in
general, never one course's subject. Several landmark/city slots may share one image (default 6, `COURSE-PAGE.md`).

| Slot | Section | Shows | Required |
|---|---|---|---|
| IMG-01 | §1 hero | professionals from [Country] in a training workshop, recognisably local | yes |
| IMG-02 | §6 apply | people applying skills at work: a facilitator or team leader guiding a discussion | yes |
| IMG-03 | §9 scenarios | a diverse team working through a business problem together | yes |
| IMG-04 | §10 choose | a recognisable landmark or business district | yes |
| IMG-05 | §11 audience | a team leader with colleagues at different career stages, in a workplace | yes |
| IMG-06 | §13 assess | a facilitator reviewing progress or results with a small team | yes |
| IMG-07 | §14 local | doing business in [Country]: local professionals in a local setting, or an economic landmark | yes |
| IMG-08 | §16 formats | training being delivered (not a meeting): facilitator at a client's office, or a live virtual class | yes |
| IMG-09 | §19 resources | a participant using course materials to apply what they learned | yes |
| IMG-10 | §21 evidence | a recognisable city view | yes |
| IMG-11 | §26 CTA | a wide skyline or landmark, used as the background | yes |
| IMG-12 | §4 challenges | a city view or landmark | optional |
| IMG-13 | §23 FAQ | a landmark | optional |

Photo rules from the sister projects still apply: people framed as **medium shots** (the group fills ~70% of the frame
width), ratios measured on the saved page (`kti.slotsAt`), safe areas around overlaps, photos hidden on phones as the domain decided (D11),
icons and the map are SVG.

## SEO and publishing checks
**SEO (Yoast):** written in the Course facts `seo` block (Stage 1), set at the first save (Stage 2), no separate yes
(user, 2026-11-26): SEO title = the page name (the H1), no site name (over 600 px: keep the full H1) · focus keyphrase ·
meta description ~120–140 characters containing it · breadcrumb = H1. At Stage 4: featured image = hero (Yoast's
Facebook/X image follows it) · every image has alt text.

**Publishing** (the checklist's lines, as this project applies them):
- **Publish every update right away** (user, 2026-11-26): every change is saved straight to the page by the agent, and
  checked logged out with a cache-buster (`kti.report`).
- After each editor save, check that the page template and the hidden title bar didn't switch back (`kti.report`).
- Old page content: backed up first (`live-page.html`); deleted only by the first paste or when asked.
- The site header and footer are shared by every page: report problems, and change them only with an OK.

**Final sweep on the live page (320px to 1920px; `kti.report`):** no sideways scroll, nothing cut off, card rows even ·
spacing the same in every section · all links work (no 404s) and all images load · FAQs all closed on load, one open at
a time · the enquiry form shows with its CAPTCHA (the user tests it, outside the runs) · one H1, no duplicate IDs, no
console errors · SEO title, meta description, Facebook/X image, featured image and breadcrumb all match the H1 · search
the page text for "Lorem", "undefined", placeholder text, wrong durations and wrong contact details.
