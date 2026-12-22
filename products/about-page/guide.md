# About Us page: job guide

Run every stage as `shared/pipeline.md` says; this file holds only what is special to the About Us page.

## About the About Us page
- **Live page:** the domain's *About Us* page, usually `/about-us/`. **Take it from the site menu's link, never from a guessed address:** a
  redirect may land on a talk or course. Draft: `<live slug>-draft`, title *About Us (Draft)*.
- **The words:** the checklist · the mock-ups (look, and copy the checklist leaves open) · the live page and KTI's published pages for facts ·
  new copy only for gaps.
- **Facts KTI publishes:** headquarters Singapore · 1,500+ corporate training courses · training since 2010 (began as Pinnacle Minds with one
  course) · founder and CEO Sancy Suraj (World Memory Championship for Singapore, Guinness World Record for a 160-colour sequence, author
  of *My First Million Digits of Pi*; full profile on knowlesti.sg) · onsite, at a venue or virtual · standard and customised programmes ·
  company number **UEN 201804985E**, as knowlesti.sg shows it, always, whatever a mock-up says.
  Use only these, the domain's own pages, or what the user gives (recorded in `DOMAIN.md` → *Company facts*). Everything else a mock-up
  claims is a design example.
- **H1** "About Knowles Training Institute [Country]" · keyphrase "Knowles Training Institute [Country]".
- Wrapper `.au-page`, ids `au-…`.
- **No form:** *form ID* = `none`; every enquiry button opens the domain's Contact page. Check with `check-page.py --no-form`.

## Defaults (the job command may change any)
| # | Decision | Default |
|---|---|---|
| 1 | Section order | the mock-ups' |
| 2 | Founder section | kept; a photo only from the Media Library or the user, never generated |
| 3 | Testimonials | 3 real reviews if the mock-up has the section, else none |
| 4 | Map | only when the mock-up's delivery section has one |
| 5 | Photos | ~4, hidden on phones where they only decorate |
| 6 | Spelling | the domain's |
| 7 | Push | keeps the live page's title, slug and Yoast title |

## Page rules
- **U23:** hero label "Knowles Training Institute · [Country]".
- Closing CTA buttons = the hero's buttons (same text, order and targets).

## Stage 0
Record the live page and the Contact page's real URL (every button points there). N6 is skipped.

## Stage 1
- Real facts on the live page (story, figures, founder) are a source; marketing filler is not.
- Every figure gets its source in the section map; one without is an *Open question*, default "left out".

## Stage 2
In the copied starter change the constants, palette, fonts and breakpoints, then each section's layout from its slice and its words.
