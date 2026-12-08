# Content rules — where the words come from (every product)

Merged 2026-11-21 from the Customized (2026-11-19) and Corporate Training Courses (2026-11-20) content rules.
Each product's job guide (`products/<product>/<JOB>.md` → About) says **where its words come from** (staging post, checklist, old page). This
file holds what is the same everywhere: how to transcribe and correct mock-up copy, and the honesty rules.

## Sources, in order
1. **The product checklist** decides what each section contains and how many items.
2. **The product's own source** (its job guide): the Lunch Talk staging post, the Customized checklist, the
   old course page's facts.
3. **The mock-ups** give the look, and the **wording** wherever the checklist leaves it open (headings, intros,
   labels, card lines), except for Lunch Talks, where the mock-ups are design only.
4. **Write new copy only to fill a gap**, in the mock-up's voice, about this page's topic in this country.

**Fixed words vs country words.** Words that are the same on every site of a product live in
`products/<product>/fixed-content.json` (a country builder may override a part). Words about one country or one page
are written for it. `section-map.md` marks each section as *fixed* or *country*, so the build knows what is new.

## Transcribe, then correct
Transcribe each mock-up section's copy into `section-map.md` (eyebrow label, heading, intro, list items, card titles and
lines, button labels, FAQ questions, footer links). Keep the wording where it is right; don't rewrite good copy. Record
every fix under *Corrections*:

| Problem in AI-made mock-ups | Fix |
|---|---|
| Typos and garbled words ("Be Your People", "cities, and cities", "Quetan", "FAQS · FAQES", "Proghtes") | the obvious intended word; if unclear, a plain phrase that fits the button or heading |
| Counts that break a rule (8 FAQs, 20 FAQs, 8 modules, a lone button, 3 hero buttons) | the rule's count (10 FAQs, D7; card band, D8; the checklist's counts) |
| A marketing headline styled bigger than the page title | the page title is the only H1; the headline becomes the subtitle or label |
| Prices that are implausible or in another currency | the prices in `DOMAIN.md` |
| Invented proof ("Verified Review", star ratings, "trusted by" badges) | real reviews only (Honesty, below) |
| Wrong or duplicate map pins, cities in the wrong place | real cities at their true positions (`layout-rules.md` → maps) |
| Wrong emails, phones, addresses | `contact@knowlesti.sg`; a phone or address only if `DOMAIN.md` has a real one |
| Old years (© 2024) | the current year; the footer © line: `2026–2027` (`footer.md`, user 2026-11-24) |
| Links to things that don't exist ("Download full course catalogue") | the closest real page (hub, category page, Customized page), or drop it |
| US/UK spelling mix | one spelling throughout: the domain's (the job guide's default) |

## Honesty (never invent proof or prices)
- **Testimonials, client names, job titles, companies, star ratings, statistics, awards, certifications and "trusted
  by" claims must be real.** AI mock-ups make them up (e.g. a quote "attributed" to a real national bank).
- **Reviews** come from the domain's reviews page (or another KTI domain's), quoted **word for word** (an ellipsis for
  cuts is fine), attributed to the person or organisation exactly as the reviews page names them. No stars unless a
  rating was published.
- **Testimonial card format, every product** (user, 2026-11-26, Pakistan course page: "Remove the course titles and
  dates from every testimonial, keeping only the logo, quotation, and attribution name"): each card holds **only** the
  company's own logo, the quotation, and the attribution name (the person or organisation credited). **No course title,
  no date** on the card (they stay in the page's notes as the record of the source). Cards in a row share their rows
  (logo · quote · name line up), with even padding and no empty space left at the foot. Wins over a mock-up and over
  older product rules; pages already live keep their format until the user asks.
- **Pick reviews of similar length** (user, Belize Customized 2026-11-27: "three genuine testimonials of similar length, so one
  long quote doesn't make the cards uneven or leave excessive whitespace in the others"): the cards in a row hold quotes
  within about 20% of each other's length (e.g. 100–120 characters each). A long review is never trimmed to fit: choose
  another real one.
- **Review logos must look sharp** (user, Belize course page 2026-11-26: "the Mitsubishi logo is low quality"): pick
  reviews whose logo file is at least about twice the width it is shown at (check `naturalWidth`; prefer the full-size
  upload over a `-200x…` thumbnail of the same logo). A small or blurry logo → choose another real review.
- **No real reviews yet:** keep the layout, attribute generically (role + sector, never a real organisation's name),
  mark each card `data-placeholder="testimonial"`, and say so in every hand-off. **Never hand a page over for Update or
  Publish with placeholders**: replace them or remove the section.
- **Prices** come only from `DOMAIN.md` (the domain's existing pages or the user). Never from a mock-up, never
  estimated, never converted from another currency without the user's OK.
- **National goals** are named as the country publishes them (e.g. "Pakistan Vision 2025", "UAE Vision 2031"); check
  the name and year on an official source at Stage 0 and note it in `DOMAIN.md`.
- **FAQ answers** come from KTI's published information (the domain's own pages, other KTI pages of the same product,
  the Lunch Talk and Customized FAQs). Don't promise prices, guarantees, accreditations or response times KTI hasn't
  published. KTI's standard reply promise: **"within 1 working day"**.
- **Scenario and example cards** are illustrations of work situations, not case studies: no real company names.
- **No school or organisation names in course titles or course copy** (user, 2026-12-03, Singapore "Negotiation
  Mastery: the Harvard Method" page: "Any school/organisation should not be included in our courses due to accreditation
  conflict, kindly create a neutral course title"): a course is named for what it teaches, never for a university,
  business school or other organisation (e.g. "the Harvard Method" → "the Principled Method"). The same goes for the H1,
  course-name rows, headings, body text, disclaimers (write "not affiliated with any university or business school"
  without naming one) and the Yoast keyphrase and meta description. A published page's slug stays as it is unless the
  user asks; when they do (user, 2026-12-03: "change the URL slug to reflect the new course title"), add a 301 redirect
  from the old path to the new one straight after the save. WordPress makes no old-slug redirect for **pages**, and on
  knowlesti.sg the Redirection plugin does not watch permalink changes. Then point the site's own links (listing
  pages, brochure page) at the new URL.

## Words that read as machine-made (user, 2026-12-08)
From the same four design skills as `design-rules.md` → Craft rules. **Only for copy we write or correct** (new copy
that fills a gap, mock-up fixes, FAQ answers we write): never for the Lunch Talk staging post's words, real reviews
(quoted word for word) or `fixed-content.json` without the user's OK.
- **Avoid these words** unless they are literally true: elevate, unlock, unleash, empower, seamless, effortless,
  cutting-edge, state-of-the-art, world-class, best-in-class, game-changer, revolutionary, transformative, holistic,
  synergy, leverage, robust, next-level, delve, tapestry, realm, embark, beacon, meticulous, unparalleled.
- **Avoid these patterns:** "In today's fast-paced…", "Whether you're X or Y", "It's not just X, it's Y", "not only…
  but also", "take it to the next level", "Look no further", "Ready to transform…?", "The result?", and three
  adjectives in a row.
- **The swap test:** a heading that would work unchanged on a competitor's page gets rewritten with something only this
  page has (the talk's topic, the course's skill, the country, a real KTI fact).
- **One fact, one place:** the same promise or figure is not repeated in four sections (the reply promise belongs in the
  enquiry section, U33).
- **Buttons** are a verb and an object (design rule C7), and the main enquiry button reads the same everywhere on the
  page.

## Placeholders in rules and prompts
`[Country]` = the domain's country · `[Cities]` = the domain's city list (`DOMAIN.md`).
