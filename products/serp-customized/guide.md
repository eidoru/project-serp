# Customized Corporate Training page: job guide

Run every stage as `shared/pipeline.md` says; this file holds only what is special to the Customized page.

## About Customized pages
- **Live page:** the domain's *Customized Corporate Training in [Country]* page, if it has one: the draft
  (`customized-corporate-training-in-<country>-draft`) is pushed onto it. **None yet:** the draft takes the final title and slug,
  and the push publishes it.
- **The words:** the checklist wins over the mock-up's copy; the mock-ups give the look and any copy the checklist leaves open,
  even where the site already has a Customized page. New copy only to fill a gap.
- **H1** "Customized Corporate Training in [Country]" · keyphrase "customized corporate training in [Country]".
- Wrapper `.ct-page`, ids `ct-…`.

## Defaults (the job command may change any)
| # | Decision | Default |
|---|---|---|
| 1 | Content | the checklist + the mock-up's copy for gaps |
| 2 | Section order | the mock-ups' (the form sits near the top; FAQ → CTA → footer) |
| 3 | Testimonials | 3 real reviews |
| 4 | Spelling | the domain's; title and slug always "customized" |
| 5 | Photos | ~4 (hero, fit-to-team, CTA background, one optional), hidden on phones |
| 6 | Enquiry panel | the solid panel (`shared/rules/core/forms.md` → Around the form), the mock-up's copy |

## Page rules
- **U23:** no label above the H1.
- Hero: main button → `#ct-enquire`, second → the corporate courses hub (new tab).
- **Closing CTA buttons = the hero's buttons** (same text, order and targets). No promise cards over its photo.
- **Topic tiles** go to **real category pages** or the hub's category tabs (`#tab-…`): a page that answers 200 with no content is not
  real.
- No fixed durations, and no band to the Customized page (this is that page).
- The form card's heading: "Tell us your training requirements."

## Stage 0
`kti.find('Customized Corporate Training')`: one found → the live page; none → check that the final slug is free. Also record the
category pages for the tiles (with their content length) or the hub's `#tab-…` hashes, the reviews page and the logo.

## Stage 1
Transcribe every mock-up section (`shared/rules/core/content.md`) and map it onto the checklist. Pick the 3 reviews.

## Stage 2
In the copied starter change, in this order: the constants (stand-ins, topic links), the palette, fonts, breakpoints, the motifs and
section layouts from the *Keep* lines, the content lists.

## Stage 4
Every testimonial placeholder is a real quote by now, or its section is removed.
