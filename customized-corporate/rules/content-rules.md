# Content rules — the template is the content

> **Update 2026-11-19 (user):** `customized-checklist.md` now sets what every section contains and **supersedes the
> template's copy**. The template still gives the look and any copy the checklist leaves open. Where they differ, the checklist wins.

User, 2026-11-19: *"the web page will base its course content on the template itself, rather than relying on
the live web's course content. This is because there is no existing web page we can use."*

## Transcribe, then correct
1. **Transcribe** every visible piece of copy into `section-map.md`, section by section: eyebrow label,
   heading, intro, list items, card titles + lines, button labels, FAQ questions, footer links.
2. **Keep** the template's wording, tone and length wherever it is correct. Don't rewrite good copy.
3. **Correct** (record each fix in `section-map.md` → *Corrections*):
   | Problem in AI-made templates | Fix |
   |---|---|
   | Typos and garbled words ("Be Your People", "cities, and cities", "Quetan") | The obvious intended word; if unclear, a plain phrase that fits the button/heading |
   | Wrong or duplicate map pins, cities in the wrong place | Real cities at their true positions (Lunch Talks layout-rules → maps) |
   | Wrong emails, phone numbers, addresses | `contact@knowlesti.sg`; no phone/address unless `DOMAIN.md` has a real one |
   | Old years (© 2024) | The current year |
   | Counts that break a rule (8 FAQs, a lone button) | Follow the rule (10 FAQs, D7; card band, D8) |
   | Links to things that don't exist ("Download full course catalogue") | Link to the closest real page (e.g. the courses page), or drop it |
   | US/UK spelling mix | Use the template's main spelling consistently (Pakistan: "Customized", "program") |
4. **Write new copy only to fill a gap** (e.g. FAQ answers, the 2 extra FAQs, alt text), in the template's
   voice, about customized corporate training in the country.

## Honesty (never invent proof)
- **Testimonials, client names, job titles + companies, star ratings, statistics, awards, certifications and
  "trusted by" claims must be real.** AI templates make them up (e.g. a quote "attributed" to a real national bank).
- **First choice: KTI's own published reviews** (e.g. the domain's "Knowles Training Institute Reviews <Country>"
  page). Quote them **verbatim** (an ellipsis for cuts is fine), attributed exactly as published (course + organisation).
  No stars unless a rating was published (Pakistan, 2026-11-19).
- If there are none and the user hasn't supplied real quotes: keep the testimonial **layout** with the template's quote text, but
  attribute them generically (role + sector only, never a real organisation's name) and mark each card
  `data-placeholder="testimonial"` so the final sweep finds them. Tell the user in every hand-off that they
  are placeholders. **The page must not be published with placeholder quotes**: replace them or remove the
  section (WORKFLOW Step 6).
- FAQ answers come from KTI's published information (the domain's own pages, another domain's Customized
  page, or the Lunch Talks FAQ facts). Don't promise prices, guarantees, accreditations or response times
  KTI hasn't published. KTI's standard reply promise: **"within 1 working day"**.

## Placeholders
`[Country]` = the domain's country · `[Cities]` = the domain's location list (DOMAIN.md).
