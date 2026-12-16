# Lunch Talk job (any country, any agent)

**Start:** `Lunch Talk job: <Country> [stage 0–4 | tweaks | status | audit] [answers]` (Claude Code:
`/lunch-talk <Country> …`). Kickoff prompts with every answer up front: `products/lunch-talks/PROMPT.md`.
Run every stage as `shared/PIPELINE.md` says; `python3 -I shared/tools/job.py lunch-talks <Country>` finds the stage and
lists what to read. This file holds only what is special to Lunch Talks. `C` = `countries/<Country>/`,
`P` = `C/lunch-talks/`. Rewritten 2026-11-26 (it absorbed `WORKFLOW.md` and `rules/content-notes.md`).

## About Lunch Talks
- **The page:** each domain's existing, published staging post *10 Ways To Overcome A Fear Of Networking Lunch Talk*
  (the **live page**). Its post ID differs on every domain: always take it from `C/DOMAIN.md`. A **new country** works on
  a **draft page** (slug `<staging slug>-draft`, the same type as the staging post: `kti.create({…, like: <ID>})`) and
  pushes it onto the staging post on the user's word (user, 2026-12-02: `shared/PIPELINE.md` → Draft page and push).
  Pages built before 2026-12-02 keep editing the staging post. Never edit another post.
- **The words come from the staging post; the mock-ups are design only** (user, 2026-11-18). Mock-ups show another
  talk's title and copy (Qatar's say "Active Listening"): ignore their topic and text. The topic, H1, copy, framework,
  objectives and examples come from the staging post, reshaped into the 13 checklist sections; where it has nothing for
  a required item, write it for the same topic. FAQ answers come from KTI's published FAQ information.
- **Checklist:** `products/lunch-talks/rules/lunch-talk-checklist.md` (13 sections, from the SOP). Behaviour:
  `shared/rules/design-rules.md`.
- **Reference builds:** the newest finished ones, `countries/India/lunch-talks/build-page.py` and
  `countries/New-Zealand/lunch-talks/build-page.py` (also Pakistan, Qatar). Reuse their code and behaviour, never their
  look.

## Defaults (no questions; the job command may change any of them)
The user answered "use defaults" on every domain so far, so these are standing answers (2026-11-26), not questions.
| # | Decision | Default |
|---|---|---|
| 1 | Look | this domain's own mock-ups → a new `P/DESIGN.md` (never Qatar's maroon palette, two-tone serif headings or corner triangles, never Seychelles' look) |
| 2 | "Hybrid" delivery | yes |
| 3 | Section order | checklist order, ending … Related → **CTA → FAQ** → Get in touch (Pakistan, New Zealand, India; Qatar keeps FAQ → CTA) |
| 4 | Get in touch (§13) | full heading + intro + 3 promises |
| 5 | §10 cards | the six talks the mock-up shows, each linked to its real page on this domain (from the hub); a talk the site lacks → the closest hub talk. Label "Top 6 Lunch Talks for <Country>" |
| 6 | Photos on phones | all photos hidden ≤767px (D11) |
| 7 | Section padding | 48px (36px on phones) (New Zealand review, India) |
| 8 | Supervisor-checklist fixes | none |
| 9 | Form "From" address | the site's WP Mail SMTP sender (read at Stage 0, never asked) |
| 10 | Missing pages (Customized, privacy) | link each page that is published; leave a link out while its page is missing or a draft |
| 11 | Spelling | the mock-ups' and the site's (UK so far: customisable, organisation, programme) |
| 12 | Icons and card art (user, 2026-12-04: shared by every product) | SVG Style D (`shared/rules/svg-style-guide.md`): the icon library in **`shared/icons/`** (icon files, gallery, index; drawn by `shared/tools/kti_cardart.py`) is the reference for every icon; each card's icon is drawn for its own topic in that style. Style D banners on a card set only when the user asks or this product's checklist uses them |

## Stage notes
### Stage 0
- Page target: find the staging post (`kti.find('Fear Of Networking')`); record its title, URL, post ID, edit URL and
  template in `C/DOMAIN.md`, and check that the draft slug `<its slug>-draft` is free. Also record whether the Customized page (§8 links to it) and a privacy page exist.
- Form: the Lunch Talk form (`shared/rules/forms.md`).

### Stage 1
- Back up the staging post first (`PIPELINE.md` → Saving → Backup once) and note its topic, title, intro, objectives and
  lists: they are the words.
- `section-map.md`: the 13 sections in checklist order (with default 3). For each: which staging text feeds it, what must
  be newly written for the same topic, checklist gaps, Keep / Simplify / Add, layout, parts, photo slots, icons.
- SEO: keyphrase = the talk title + "lunch talk in <Country>" (e.g. "10 ways to overcome a fear of networking lunch talk
  in New Zealand"); SEO title and breadcrumb = the H1.

### Stage 2
- New site: copy `products/lunch-talks/tools/starter-build.py` to `P/build-page.py`; change, in this order: the
  constants (Customized page URL), the palette (`DESIGN.md` → *Build values*), fonts (what the site already loads), the
  signature motifs and section layouts from the section map's *Keep* lines, the content lists. The map, the global
  footer and the base CSS come from the shared modules. Same site: change only the words.
- Save: the draft page (`shared/PIPELINE.md` → Stage 2 step 3), title "<H1> (Draft)"; the staging post changes only at
  the push.
- Each section is a `<section id="lt-…">` in the `.lt-page` wrapper; the form section embeds
  `[forminator_form id="<ID>"]`; the global footer (`shared/rules/footer.md`) goes last.
- **Container queries on every domain** (they work with a top header and a side header); only the breakpoints change
  with the page column width found at Stage 0.

### Stage 4
- File names `kti-<slot>-<section>-<code>.webp` (generic, 2026-12-16). ChatGPT project `KTI - <Country>`.
- The prompts describe the **mock-up's own photos** (user, 2026-11-24): most show a plain conversation that fits any
  topic. Change only what clearly shows the mock-up's subject (words on a whiteboard), and set them in this country.
- The final report also confirms: 100% Width, title bar hidden, **no featured-image slideshow above the hero** (Show
  First Featured Image can silently come back after a save from an old editor tab). Retry on HTTP 500.
