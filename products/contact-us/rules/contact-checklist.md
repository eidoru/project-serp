# Contact Us Page — Content Checklist

**Source:** written 2026-12-08 when the product was set up, from the domain pages KTI already publishes (the
Philippines Contact page, `/contact-us/`, and Nigeria's `/contact/`) and the house rules. **Provisional:** when the user
gives a checklist of their own, it replaces this one (record the date). The mock-ups set the look and the section order;
this file says what each section must contain. Content is required; design is flexible (`shared/rules/design-rules.md`).

- Placeholders: `[Country]` = the domain's country · `[City]` = a main city there.
- **Contact facts:** email `contact@knowlesti.sg` (always) · phone, office, hours only from `C/DOMAIN.md` → Contact
  details · response time "less than 1 working day" (KTI's published promise, on the live Contact pages) · no figures,
  ratings or client logos without a source (`shared/rules/content-rules.md` → Honesty).
- **Optional** (keep if the country's mock-up has it, else leave out): §4 what to include, §8 testimonials.
- Every section except the hero: small uppercase eyebrow + H2 + intro, unless noted. No section numbers. One H1 only.

| # | id | Section | Must contain |
|---|---|---|---|
| 1 | `cu-hero` | **Hero** | Eyebrow "Knowles Training Institute · [Country]" · **H1 "Contact Knowles Training Institute [Country]"** (only H1) · 1–2 lines: tell us about your team, your dates and the skills you want to build; we reply in less than 1 working day · 2 buttons: **send an enquiry** (→ `#cu-enquire`) and **browse corporate courses** (→ the hub, new tab) · a contact-facts strip: email · response time · delivery (onsite / virtual / arranged venue) · coverage (across [Country]) · phone only from `DOMAIN.md` · (optional) hero photo |
| 2 | `cu-enquire` | **Enquiry form** | Heading (e.g. "Tell us what your team needs.") + intro · **our contact form** (`shared/rules/forms.md` → Contact page; never the mock-up's fields) · beside it a solid panel ("We're here to help"): what to ask about (dates, formats, group sizes, a customised programme), 3–4 short promises (reply within 1 working day · onsite, venue or online · built around your team), email (and phone, if real) · privacy note with a link to the privacy policy |
| 3 | `cu-help` | **What you can ask us about** | 4–6 cards (icon + name + 1 line + link to a **real page**, checked for content): corporate training courses (→ hub) · lunch talks (→ lunch talks hub) · customised training (→ the Customized page) · leadership training (→ the leadership mother page) · reviews (→ the reviews page) · dates and availability (→ `#cu-enquire`) |
| 4 | `cu-include` | **What to include in your enquiry** (optional) | A short list: the course or topic · number of participants · preferred dates · onsite, virtual or a venue · city · what the training should achieve · a "not sure yet?" list (tell us the situation, compare two or three courses, shorter formats from 60 minutes) |
| 5 | `cu-steps` | **From enquiry to delivery** | 4–5 numbered steps (name + 1 line): you send an enquiry · a consultant replies within 1 working day · we recommend a programme and send a proposal · we confirm dates, format and facilitator · we deliver and follow up. Nothing is committed until the proposal is accepted |
| 6 | `cu-coverage` | **Available across [Country]** | Training at your premises, an arranged venue or live online anywhere in [Country] · **the country's one map** (`C/map/`) with its cities, the same as on the other products · the city list in text with a count summary |
| 7 | `cu-faq` | **FAQ** | Heading (e.g. "Questions about getting in touch.") + intro naming [Country] · **exactly 10**, closed on load, one open at a time, **two columns of 5** (one on phones); topics: how fast you reply · what to put in the enquiry · getting a quote and what affects it · how far ahead to book · where training runs in [Country] (the same cities as the map) · online delivery · group sizes · customising a course · brochures and course outlines · certificates. Answers from KTI's published information, never invented |
| 8 | `cu-testimonials` | **What clients say** (optional) | 3 real reviews, word for word (`shared/rules/content-rules.md` → Testimonial card format) |
| 9 | `cu-cta` | **Closing CTA** | Heading (e.g. "Ready to invest in your team?") + 1 line · buttons = the hero's buttons (same text, order and targets) · (optional) [Country] photo as the background |
| — | `cu-footer` | **Global footer** | Not part of the checklist: the common KTI footer (`shared/rules/footer.md`). Avada: in-page, theme footer hidden · Elementor: the site's own footer (`data-site-footer`) |

## Photos (~2–3, `shared/rules/fidelity.md`)
Hero (a training consultant on a call or with a client in a [Country] office) · the panel beside the form (optional) ·
CTA background ([Country] city view). Medium shots, natural light, no writing on screens or boards, no logos. Decorative
photos are hidden on phones ≤767px.

## SEO & final checks
Written in the section map (Stage 1), set at the first save (Stage 2): Yoast SEO title = the H1 (on the draft; the live
page keeps its own title at the push unless the user says otherwise) · keyphrase "contact Knowles Training Institute
[Country]" · meta description 120–140 characters with the keyphrase · breadcrumb = the H1. At Stage 4: featured image =
the hero. The final check sees the form with its CAPTCHA on the live page after the push.
