# Customized Corporate Training page job (any country, any agent)

**Start:** `Customized page job: <Country> [stage 0–4 | tweaks | status | audit] [answers]` (Claude Code:
`/customized-page <Country> …`). Kickoff prompts with every answer up front: `products/customized-corporate/PROMPT.md`.
Run every stage as `shared/PIPELINE.md` says; `python3 -I shared/tools/job.py customized <Country>` finds the stage and
lists what to read. This file holds only what is special to Customized pages. `C` = `countries/<Country>/`,
`P` = `C/customized-corporate/`. Rewritten 2026-11-26 (it absorbed `WORKFLOW.md`, `rules/deviations.md` and
`rules/content-notes.md`); first written 2026-11-19 from the Pakistan job (page 84403).

## About Customized pages
- **The page:** a **draft page** the agent creates (`kti.create`), never public until the user says so in chat
  (user, 2026-12-02: `shared/PIPELINE.md` → Draft page and push). Two cases, found at Stage 0:
  - the site **already has a Customized page** (the live page, e.g. Nigeria 8417, Taiwan 82690): back it up at Stage 1,
    build on a draft `customized-corporate-training-in-<country>-draft` (`like: <live ID>`), and **push** it onto the
    live page on "push to live" (`kti.push`);
  - **no Customized page yet:** the draft takes the final title and slug, and "publish" (or "push to live") publishes it:
    `kti.settings(ID, {publish: true})`. After that, every change is an Update.
- **The words:** the user's checklist (`rules/customized-checklist.md`, 12 sections) **supersedes the mock-up's copy**
  where they differ; the mock-ups give the look and any copy the checklist leaves open (user, 2026-11-19: *"the web page
  will base its course content on the template itself, rather than relying on the live web's course content"*), even
  where the site already has a Customized page. New copy only to fill a gap (FAQ answers, the extra FAQs to reach 10, alt text), in the mock-up's
  voice. Never invent proof (`shared/rules/content-rules.md` → Honesty).
- **Reference builds:** `countries/India/customized-corporate/build-page.py` and Pakistan's. Reuse the technique
  (container queries, D11 photo hiding, subgrid cards, accordion, `.ct-bd` backdrops), never another domain's look.

## What differs from Lunch Talks
| Topic | Customized |
|---|---|
| Section order | the **template's** order (the form sits near the top; FAQ → CTA → footer) |
| Hero | no eyebrow (U23) · H1 "Customized Corporate Training in [Country]" · primary button → `#ct-enquire` (this page's form), secondary → the corporate training courses hub (new tab) · 5 training-format facts (checklist §2) |
| Durations | none (customized programs have no fixed durations); no §8 band to the Customized page (this *is* that page) |
| Topic tiles | 7 tiles + "See all" → **real category pages**, or the course hub's category tab (`#tab-…` opens it); a 200 page with no content is not real (check the content length) |
| FAQ | exactly 10 (D7 wins over a template's 8): add the missing ones from KTI's published info |
| Testimonials | 3 real reviews, word for word: company logo, quote and attribution name only, **no course, no date** (user, 2026-11-26: `shared/rules/content-rules.md` → Testimonial card format; was "with course, no date", 2026-11-25) |
| Footer | the same global footer (`shared/rules/footer.md`), in-page, in the domain's accent colour; theme footer hidden (not the template's footer) |
| Form | the Nigeria Customized form (`shared/rules/forms.md`), never the template's fields |
| Editor | Avada Code Block (every Customized site so far). A block-editor site is not supported by the REST helpers yet: stop and say so |

## Defaults (no questions; the job command may change any of them)
| # | Decision | Default |
|---|---|---|
| 1 | Content | the checklist + template copy for gaps |
| 2 | Form | the Nigeria form (export Pakistan 84464; 84407 before 2026-12-01), localised (our form wins over the mock-up: user, 2026-11-26) |
| 3 | Footer | the global KTI footer, theme footer hidden |
| 4 | Testimonials | 3 real reviews from this domain's reviews page (another KTI domain's, e.g. knowlesti.sg, if it has none) |
| 5 | Spelling | the domain's (US so far: customized, program, organization; title and slug "customized") |
| 6 | Photos | ~3–4 (hero, fit-to-team, CTA background, an optional one), hidden on phones ≤767px |
| 7 | Enquiry panel | the Nigeria-style solid panel, the template's copy |
| 8 | Form "From" address | the site's WP Mail SMTP sender (read at Stage 0) |
| 9 | Icons and card art (user, 2026-12-04: shared by every product) | SVG Style D (`shared/rules/svg-style-guide.md`): the icon library in **`shared/icons/`** (icon files, gallery, index; drawn by `shared/tools/kti_cardart.py`) is the reference for every icon; each card's icon is drawn for its own topic in that style. Style D banners on a card set only when the user asks or this product's checklist uses them |

## Stage notes
### Stage 0
- **Does a Customized page already exist?** If it does, stop and ask (this guide assumes none). Check that the slug
  `customized-corporate-training-in-<country>` is free.
- Extras: category pages for the topic tiles (with their content length) or the hub's `#tab-…` hashes, the reviews page,
  the site logo. Form: the Customized form (`shared/rules/forms.md`).

### Stage 1
- **Transcribe** each section's label, heading, intro, list items, card titles and lines, button labels, FAQ questions
  and footer links into `section-map.md`, with the corrections beside them (`shared/rules/content-rules.md`), then map
  every section onto the checklist. Pick the 3 real reviews. 10 FAQ answers from KTI's published information (this
  domain's pages, another domain's Customized page). Never invent facts.
- SEO: keyphrase "customized corporate training in <Country>"; SEO title and breadcrumb = the H1.

### Stage 2
- New site: copy `products/customized-corporate/tools/starter-build.py` to `P/build-page.py`; change, in this order: the
  constants (stand-ins `S_*`, topic links), the palette (`DESIGN.md` → *Build values*), fonts, container-query
  breakpoints (from the page column width), the signature motifs and section layouts from the *Keep* lines, the content
  lists (hero strip, example quotes, approach, fit, journey, topics, plans, testimonials, FAQs, CTA benefits). The map,
  the global footer and the base CSS come from the shared modules. Then `grep -i <other country> build-page.py` is empty.
- `id="ct-…"` sections in the `.ct-page` wrapper.
- Save: `kti.create({title, slug, html: 'kti:page', formId, like})`: with a live Customized page, title
  'Customized Corporate Training in <Country> (Draft)', slug '…-in-<country>-draft', `like: <live ID>`; without one,
  the final title (= the H1) and slug `customized-corporate-training-in-<country>`. It refuses a taken slug. Record the
  draft's post ID, edit URL and preview link in `C/DOMAIN.md`. Then the editor once (options + SEO, `kti.editorSave` = Save
  Draft).
- A draft is not public: check it with `kti.report(<preview link>, widths, {loggedOut: false})`.
- **Push or publish** only on the user's word: a live Customized page → `kti.push` (`shared/PIPELINE.md` → Draft page and
  push); none → `kti.settings(ID, {publish: true})`. Then the Live URL → `C/DOMAIN.md` and `kti.report` on the live URL,
  logged out.

### Stage 4
- File names `customized-corporate-training-<country>-<section>-<code>.webp`. The photo rules in
  `rules/customized-checklist.md` → Photos (medium shots, no writing on boards).
- Every testimonial placeholder is replaced with a real quote, or the section is removed.
