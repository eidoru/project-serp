# Content rules: where the words come from (every page)

## Sources, in order
1. **The product checklist:** what each section contains and how many items.
2. **The product's own source** (its guide → About).
3. **The mock-ups:** the look, and the wording wherever the checklist leaves it open, unless the guide says they are
   design only.
4. **New copy only to fill a gap**, in the mock-up's voice, about this page's topic in this country.

Words that are the same on every site live in the product's `fixed-content.json`; words about one country or page are
written for it. `section-map.md` marks each section *fixed* or *country*.

## Transcribe, then correct
Transcribe each mock-up section into `section-map.md` (label, heading, intro, list items, cards, buttons, FAQ
questions). Keep good wording. Record every fix under *Corrections*:

| Problem in AI-made mock-ups | Fix |
|---|---|
| Typos and garbled words | the obvious intended word; if unclear, a plain phrase that fits |
| Counts that break a rule (8 or 20 FAQs, a lone button) | the rule's or checklist's count |
| A headline styled bigger than the page title | the page title is the only H1; the headline becomes the subtitle or label |
| Prices that are implausible or in another currency | the prices in `DOMAIN.md` |
| Invented proof (ratings, badges, "Verified Review") | real proof only (Honesty) |
| Wrong or duplicate map pins | the country's one map |
| Wrong emails, phones, addresses | `contact@knowlesti.sg`; a phone or address only if `DOMAIN.md` has a real one |
| Old years | the footer's © line (`footer.md`) |
| Links to things that don't exist | the closest real page, or drop it |
| Mixed US and UK spelling | the domain's spelling throughout |

## Honesty (never invent proof or prices)
- **Testimonials, client names, job titles, ratings, statistics, awards, certifications and "trusted by" claims must be
  real.** A mock-up's figures are design examples until a KTI page or the user confirms them (record it in `DOMAIN.md`).
- **Prices** come only from `DOMAIN.md` (the domain's pages or the user): never from a mock-up, estimated or converted.
- **National goals** as the country publishes them; check the name and year on an official source at Stage 0.
- **FAQ answers** come from KTI's published information. No promises KTI hasn't published. The standard reply promise is
  **"within 1 working day"** (the footer has its own fixed line).
- **Scenarios and example programmes** are illustrations: no company names, no claimed results.
- **No school or organisation names in course titles or course copy** (accreditation conflict): name a course for what it
  teaches, in the H1, rows, disclaimers, keyphrase and description too. A published slug stays unless the user asks; then
  add a 301 redirect straight after the save (WordPress makes none for pages) and repoint the site's own links.

## Testimonial card format
- **Reviews** come from the domain's reviews page, else another KTI domain's, quoted **word for word** (an ellipsis for a
  cut is fine), attributed exactly as that page names them.
- Each card holds **only the company's logo, the quotation and the attribution name**: no course, date, photo or stars.
  Cards in a row line up (logo · quote · name).
- **Similar lengths:** the quotes in a row within about 20% of each other. Never trim a long one to fit: choose another.
- **Sharp logos:** the file at least twice as wide as it is shown, else choose another review.
- **None yet:** a generic role and sector, `data-placeholder="testimonial"` on the card, and say so in every report.
  Never push or publish a page with placeholders: replace them or remove the section.

## Words that read as machine-made
For copy we write or correct, never for a source page's own words, real reviews or `fixed-content.json`.
- **Avoid** unless literally true: elevate, unlock, unleash, empower, seamless, effortless, cutting-edge,
  state-of-the-art, world-class, best-in-class, game-changer, revolutionary, transformative, holistic, synergy, leverage,
  robust, next-level, delve, tapestry, realm, embark, beacon, meticulous, unparalleled.
- **Avoid the patterns** "In today's fast-paced…", "Whether you're X or Y", "It's not just X, it's Y", "not only… but
  also", "Look no further", "Ready to transform…?", "The result?", three adjectives in a row.
- **The swap test:** a heading that would work unchanged on a competitor's page gets something only this page has.
- **One fact, one place:** the same promise or figure is not repeated in four sections.
- **Buttons** are a verb and an object (C7); the main enquiry button reads the same everywhere on the page.

## Placeholders in the rules
`[Country]` = the domain's country · `[City]`, `[Cities]` = its cities · `[demonym]` = `DOMAIN.md` → Demonym.
