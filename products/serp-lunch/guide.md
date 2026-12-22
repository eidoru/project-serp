# Lunch Talk page: job guide

Run every stage as `shared/pipeline.md` says; this file holds only what is special to Lunch Talks.

## About Lunch Talks
- **Live page:** the domain's published post *10 Ways To Overcome A Fear Of Networking Lunch Talk* (the **staging post**). Its ID
  differs on every domain: take it from `DOMAIN.md`. Never edit another post.
- **The words come from the staging post; the mock-ups are design only.** Mock-ups show another talk's title and copy: ignore their
  topic and text. Topic, H1, copy, framework, objectives and examples come from the staging post, reshaped into the checklist's
  sections; where it has nothing for a required item, write it for the same topic.
- **H1** "[Topic] Lunch Talk in [Country]" · keyphrase = the talk title + "lunch talk in [Country]", e.g. "10 ways to overcome a
  fear of networking lunch talk in [Country]".
- Wrapper `.lt-page`, ids `lt-…`.

## Defaults (the job command may change any)
| # | Decision | Default |
|---|---|---|
| 1 | Look | this domain's own mock-ups → `P/DESIGN.md` |
| 2 | "Hybrid" delivery | yes |
| 3 | Section order | the checklist's, ending Related → **CTA → FAQ** → Get in touch |
| 4 | Get in touch (§13) | full heading, intro and 3 promises |
| 5 | Related talks (§10) | the six the mock-up shows, each linked to its real page (from the hub); a missing one → the closest hub talk. Label "Top 6 Lunch Talks for [Country]" |
| 6 | Photos on phones | hidden ≤767px (D11) |
| 7 | Section padding | 48px, 36px on phones |
| 8 | Missing pages (Customized, privacy) | link each published page; leave out a missing or draft one |
| 9 | Spelling | the mock-ups' and the site's |
| 10 | Photos | ~4 |

## Page rules
| # | Rule |
|---|---|
| U23 | Hero label: exactly "Lunch Talk", a plain small label, never a pill |
| U20 | The hero's facts strip sits about 24px under the buttons at every width where no photo is between them |
| U11 | Both "Browse" buttons say **"Browse Lunch Talk Topics"** and open the lunch talks hub in a new tab |
| U18 | The §8 band links to the domain's Customized page, in a new tab |
- **Around the form (§13):** label "Enquiry Form", "Tell us about your lunch talk."; beside it "We're here to help" (delivery format,
  scheduling, customisation: the first thing dropped when the side outgrows the form, U28) and "Get in touch directly" (email,
  website). Message box at least 140px tall; the reCAPTCHA above the full-width button, never beside it.

## Stage 0
Find the staging post (`kti.find('Fear Of Networking')`). Also record whether the Customized and privacy pages are published.

## Stage 1
- Note the staging post's topic, title, intro, objectives and lists: they are the words.
- `section-map.md`: for each of the 13 sections, which staging text feeds it and what must be newly written.

## Stage 2
In the copied starter change, in this order: the constants, the palette, the fonts, the signature motifs and section layouts from the
*Keep* lines, the content lists.

## Stage 4
The prompts describe the mock-up's own photos: most show a conversation that fits any topic. Change only what clearly shows the
mock-up's subject.
