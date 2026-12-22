# Contact Us page: job guide

Run every stage as `shared/pipeline.md` says; this file holds only what is special to the Contact Us page.

## About the Contact Us page
- **Live page:** the domain's *Contact Us* page, `/contact/` or `/contact-us/`; the footer and every page's enquiry links land here. **Take it
  from the site menu's link, never from a redirect,** and check its title and form. Draft: `<live slug>-draft`, title *Contact Us
  (Draft)*.
- **Until the push the live page's old form keeps taking enquiries:** never edit or remove it.
- **The words:** the checklist · the mock-ups (look, and copy the checklist leaves open) · the live page for the real contact facts · new copy
  only for gaps.
- **Contact facts are never invented:** a phone, address or business hours only from `DOMAIN.md` → *Contact details*. None → no such line
  (the form's phone field carries the country code). Another domain's number is used only when this domain's pages or the user say so.
- **H1** "Contact Knowles Training Institute [Country]" · keyphrase "contact Knowles Training Institute [Country]".
- Wrapper `.cu-page`, ids `cu-…`.

## Defaults (the job command may change any)
| # | Decision | Default |
|---|---|---|
| 1 | Section order | the mock-ups'; the form sits high |
| 2 | Form | our contact form |
| 3 | Phone, address, hours | only from `DOMAIN.md`; none → left out |
| 4 | Map | the country's one map with its cities |
| 5 | Testimonials | none; a mock-up section of reviews → 3 real ones |
| 6 | Photos | ~2–3, hidden on phones where they only decorate |
| 7 | Spelling | the domain's |
| 8 | Push | keeps the live page's title, slug and Yoast title |

## Page rules
- **U23:** hero label "Knowles Training Institute · [Country]".
- Closing CTA buttons = the hero's buttons (same text, order and targets).

## Stage 0
Record the live page and the form it has now (plugin, ID), and the *Contact details* its pages show; nothing → `none published (<date>)`.

## Stage 1
Every contact fact gets its source in the section map.

## Stage 2
In the copied starter change the constants, palette, fonts and breakpoints, then each section's layout from its slice and its words. At the
first save check that the form shows with its CAPTCHA.

## After the push
The live page now uses our form. Name the old form (with its ID) in the report: it no longer shows and stays untouched in its plugin.
