# Lunch mother page: job guide

Run every stage as `shared/pipeline.md` says; this file holds only what is special to the lunch mother page. What it shares with the
other hubs: `shared/rules/mother-pages/rules.md`.

## About the lunch mother page
- **Live page:** the domain's lunch talks hub, *Lunch Talks in [Country]*, usual slug `lunch-talks-in-<country>`: **every** lunch talk
  page of the domain. Draft: that slug + `-draft`, title "Lunch & Learn Talks in [Country] (Draft)".
- **One layout for every new page: `starter.py`** (below). The mock-ups (`P/templates/`, the user's) give the **palette, fonts,
  icon colours and motifs**, never the sections, their order or shapes, unless the job command says `Layout: the mock-ups`. The domain's
  leadership page is not read.
- **The words:** the checklist · the live hub's talks (`P/talk-catalogue.md`) and its own facts (durations, cities), re-written, never
  pasted · new copy only for gaps.
- **H1** "Lunch & Learn Talks in [Country]" (two lines, "in [Country]" in the highlight colour) · keyphrase "lunch talks in [Country]"; the
  meta description names the real talk count.
- Wrapper `.mlt-page`, ids `mlt-…`; the wrapper carries `data-faq="0"` (no FAQ on this page).

## The layout: `starter.py`
It fills the layout (`layout/page.css`, `layout/page.js`) from the domain's own files, for an Elementor or an Avada site. The checklist
describes its sections.
- **It gives** the sections, shapes, spacing, finish and script. **From the domain:** colours, fonts, motif, talks, figures, links,
  photos, form and wording.
- **`DESIGN.md` → Build values:** `VARS` needs `deep` (headings, the dark band), `brand` (buttons), `accent` (pill, eyebrows, links) and
  `gold` (rules, step numbers); every tint is worked out from them, and any of them can be set there too (`starter.py` → PALETTE).
  Optional: `AREAS` `[key, short label, icon, colour]` and `FONTS` `{"head", "body"}`.
- **The palette must differ visibly** from the domain's leadership **and** corporate pages; text 4.5:1.
- **No mock-ups:** the same layout; propose two or three palettes at Stage 1, the default is A.
- **`Layout: the mock-ups`** in the job command: sections and shapes come from the mock-ups, built from the slices on
  `shared/tools/kti_starter.py`; the checklist still says what each section must contain.
- **The first line of `section-map.md` names the layout:** `Layout: starter.py` or `Layout: the mock-ups`.
- **Pages already built keep their layout.** A page moves to this one only on the user's word, on a new draft.

## The library
1. **Areas:** the starter's 17 (`catalogue.py --areas mockup`), every row checked at Stage 1; an area with no real talk is left out.
   The user's own list wins.
2. **Search, area filters, cards, a pager.** Typing a search goes back to All. Every card one fixed size, names of at most 2 lines.
3. **The pager:** arrows + numbered pages on every view.
4. **The hero has no search.** The area tiles are a white band of their own under the hero (`section#mlt-areas`), centred, not cards
   over the photo.
5. **Card lines** (`talk-blurbs.json`): check them at the page's **narrowest** card (just after a column switch), logged out, on every page
   of All. The file is shared: change only your keys, on a fresh read, and keep any shorter line.

## Defaults (the job command may change any)
| # | Decision | Default |
|---|---|---|
| 1 | Talks | every talk of the hub, A–Z; names without "Lunch Talk in [Country]", tidied; the hub's name kept in the catalogue where it differs |
| 2 | Form | the lunch form in *Get in Touch* |
| 3 | Durations | the hub's own |
| 4 | Stats | only published figures; an unpublished one is replaced |
| 5 | Second hero button | "Request a Proposal" (→ `#mlt-enquire`); "Download Topic List" only when the user supplies the PDF |
| 6 | Talk count | the real count rounded down to a ten with "+"; exact counts in the library |
| 7 | Photos | 3, other pictures than the leadership and corporate pages' |
| 8 | Spelling | the domain's |

## Page rules
- **U23:** the hero pill is "Lunch & Learn Topic Directory"; "Corporate lunchtime talks" where it would repeat the H1.
- Check every area colour on the library's tint too, not only on white.

## Stage 0
- `python3 -I products/mp-lunch/catalogue.py <Country> <hub.html> --areas mockup --write` from the hub as served. Look over the names and the
  "Other" rows; fix them in the catalogue, never in the builder.
- Template 1 often needs cuts by hand (`slice-mockups.py P --cuts 1:<y>,…`): its sections have no gaps.

## Stage 1
- Check the catalogue against the backup and every link for content; no "Other" row left; write the area lines.
- `pick-colours.py` on the whole mock-ups **and** on crops of buttons, pills and badges.
- Open questions: the areas and their lines, prices (none), the stand-ins, the form's subject.

## Stage 2
- **Build = copy `starter.py` to `P/build-page.py`** and set what is under "THIS DOMAIN'S OWN": stand-ins, the hero photo's focus, the
  published facts (then `CHECKED = True`), the page's own CSS. Redraw `MOTIF` from the mock-ups and re-write the sentences that sound
  like the domain's other pages.
- It prints what is still to set (form ID, photos, talks without a card line, facts) and any colour pair with too little contrast:
  settle every line before the first save.
- A talk without a card line: write one in `talk-blurbs.json`, 2 lines at the narrowest card.
- On an Avada site: replace the footer's category links (`CATS`) with their real pages or hub tabs.
- An old rule that targets every `svg` in a card catches new graphics too: give them a class and at least its specificity.
- Every report checks the library: `{filters: [{buttons, items}]}` with the builder's selectors (recorded in `DESIGN.md`). By hand once:
  an area, a search across areas, the last page.

## Stage 4
The hero is a team at a lunchtime talk in an office, food on the table, no brand names.
