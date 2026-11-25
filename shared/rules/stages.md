# Stages 0–8 — what every stage does, in every product

Written 2026-11-21 from the stage-by-stage review with the user. Each product's `WORKFLOW.md` uses the same stage
numbers and names and adds only what is special to it. `C` = `countries/<Country>/`, `P` = `C/<product>/`.
Each stage ends with a **checkpoint**: the agent stops and the user approves. **Commit** at every checkpoint.

| # | Stage | Ends with |
|---|---|---|
| 0 | Set up country | `new-country.py check` passes; the user has seen the first-page decisions |
| 1 | Read mock-ups | the user approves `section-map.md` |
| 2 | Build | `page-copy.html` built and checked |
| 3 | Put on website | pasted; the preview (or draft) is saved; the user reviews it |
| 4 | Review and tweaks | the user signs off the layout |
| 5 | Photos (image prompts) | the images are in the Media Library |
| 6 | Final photos + SEO | the user clicks Update / Publish |
| 7 | Live check | the user's final sign-off |
| 8 | Learn | rules, retro, ideas written and committed |

## Stage 0 · Set up country
`shared/NEW-COUNTRY.md`. Two parts:
- **Country part** (once per country, whatever the product): folders, sign-in, site checks, map, stand-in photos,
  contact details, sectors, national vision → the country part of `C/DOMAIN.md`. **Recheck** the site facts at the start of
  every product part: they change (Avada went 7.16 → 7.17 between two jobs).
- **Product part** (once per country × product): the page to build on, the enquiry form, the first-page decisions →
  that product's part of `C/DOMAIN.md`.
- Read the open items in `shared/ideas.md` first.

## Stage 1 · Read mock-ups
- Mock-ups go in `P/templates/` as `template-1.png`, `template-2.png`… in page order (no spaces).
- Save the page's current content as `P/live-page.html` (read-only) and commit it, if the page already exists.
- **`section-map.md`, the same layout in every product:**
  - top line `Approved: <date> (user)` once the user approves;
  - one row per **checklist section**, in the page's order: mock-up section(s) feeding it · words and where they come
    from · **fixed** words (`fixed-content.json`) or **country** words (written for this page) · corrections
    (`content-rules.md`) · Keep / Simplify / Add (`fidelity.md`) · layout · parts (cards, accordion, form, map…) ·
    photo slots `IMG-xx` (ratio + one-line description) · icons;
  - **Open questions**, each with the default the agent will use.
- Cut the mock-ups into one image per section once: `python3 -I shared/tools/slice-mockups.py P` (index in
  `P/templates/sections/index.md`); later stages look at a slice, not the whole mock-up.
- First page of this product on the site: write `P/DESIGN.md` (fonts, motifs, one row per section; the palette from
  `python3 -I shared/tools/pick-colours.py P/templates/*.png --md`, not by eye, into *Build values*). It holds **the
  current look only**.

## Stage 2 · Build
- `P/build-page.py` → `P/page-copy.html` (one `<style>` + markup in the product's scoped wrapper). Same site → change
  the words of its builder only; new site → start from `products/<product>/tools/starter-build.py` and take
  techniques (never the look) from the closest finished builder.
- Builders use `shared/tools/kti_build.py`: **site facts** (URLs, form ID, hub tabs) come from `C/DOMAIN.md`, the
  **palette and colour rotation** from `P/DESIGN.md` → *Build values*. Change those files, not the builder, then rebuild.
- Stand-in Media Library images in every photo slot (`data-standin`).
- Check before pasting with `python3 -I shared/tools/check-page.py P/page-copy.html` (exit 0): one H1, 10 FAQs all closed, the right form ID, only `contact@knowlesti.sg`, no `url(data:…)`
  inside a `style=""` attribute (WordPress strips it), theme fixes in place (`.x-page .x-…` specificity for lists,
  blockquote and H2: `design-rules.md`). `grep -i <other country>` in the builder returns nothing.

## Stage 3 · Put on website
- **Fetch before you paste:** save the page's saved content as `P/live-page.html` and **commit** it before every paste:
  `python3 -I shared/tools/wp-page.py fetch <Country> <product>` (needs the site's Application Password, see below; without one, the user signs in in the browser and
  the page is read there: `CLAUDE.md`, user 2026-11-21).
- **The route from disk to the page** (2026-11-21): the browser pane cannot reach a local server, so
  `python3 -I shared/tools/wp-page.py preview <Country> <product> --user-ok` saves `page-copy.html` as a preview
  (autosave) through the REST API, and checks the live page did not change. Only with the user's OK in chat, each time.
  It needs `shared/secrets/<country>.json` with an Application Password **the user** created (git-ignored; never in
  chat). Without it, paste in the editor with `kti.save` (below) and copy files in checked 1100-character slices.
- Make sure no one else has the page open (one editor only), and that the post ID is the one in `C/DOMAIN.md`.
- Paste and save with **`kti.save` / `kti.apply` / `kti.pasteFull`** (`shared/tools/kti-browser.js`, pass
  `{expectId: <post ID from DOMAIN.md>}`): a **draft** while the page is a draft, otherwise a **preview**. It refuses on
  the wrong page or when another editor is open, and reports whether the live page stayed unchanged. Never Update or
  Publish.
- `page-copy.html` = exactly what was pasted.
- Add one row to `P/audit-log.md` (format below).

## Stage 4 · Review and tweaks
- Before the user's first review: the layout check at **320 / 375 / 768 / 1440 / 1920** (set the width, then
  `kti.layout()` in the preview tab; one call per width) (no sideways scroll, nothing
  cut off, even card rows, same spacing in every section, one H1, no duplicate IDs). Compact JSON numbers, screenshots
  only when the look itself is the question. In a **hidden browser pane**, photos with `decoding="async"` load but are not painted (they look
  blank in a screenshot, and `kti.layout()` does not see it): set `img.loading='eager'; img.decoding='sync'` in the preview tab first
  (user, 2026-11-25, India Customized).
- Compare each section with its mock-up → `P/review-notes.md` (*matches / differs on purpose / needs fix*), every round.
- The user sends tweaks as **one numbered list**: one rebuild + one paste per list. Try a design change live in the
  preview tab before saving it. For a taste question, show **2–3 options side by side**.
- When the user signs off: `Signed off: <date> (user)` at the top of `review-notes.md`.

## Stage 5 · Photos (image prompts)
- **Measure every photo slot** on the preview at 820 / 1024 / **1280** / 1440 / 1920 px (`kti.slots()` at each width); the ratio and
  safe areas come from that. 1280 (user, 2026-11-25, India Customized): beside a side header the page column is only 935 px there, so a common
  laptop gets the stacked layout.
- `P/image-prompts.md` (one file, `image-prompt-rules.md`): one block per `IMG-xx` slot, in page order. Each scene
  is the **mock-up's own photo** for that slot, described as it is (`image-prompt-rules.md`, user 2026-11-24); the country
  part of `C/DOMAIN.md` (*Photo style*) sets only the people, dress and places.
- When the files come back: `python3 -I shared/tools/check-photos.py P` (names, .webp, exact sizes, weight;
  `--convert` makes a .webp from a .png/.jpg when `cwebp` or Pillow is installed).
- ChatGPT only generates. The user saves the files in `P/images/` and uploads them. Final photos are `.webp`, under
  about 400 KB, no readable text.

## Stage 6 · Final photos + SEO
- Swap each stand-in for its final photo (same `data-img` slot), alt text from `image-prompts.md`, low-end-device
  rule D11. No `data-standin` or `data-placeholder` left.
- Before saving: `check-page.py P/page-copy.html --final` (no stand-ins or placeholders left).
- **SEO last**, checked with `python3 -I shared/tools/check-seo.py P/page-copy.html --title … --keyphrase … --meta …
  --featured <hero ID>` and shown to the user before saving (the preview POST already writes Yoast and Avada meta live:
  `wordpress-rules.md`): SEO title = H1 (within 600 px), keyphrase, meta description 120–140 chars containing it,
  Facebook/X image = hero, featured image = hero (hidden `_thumbnail_id`), and at the same time Avada **Show First
  Featured Image = No**.
- Find the uploaded photos' Media IDs by file name with `kti.media('<file name>')` (read-only); set the SEO fields with
  `kti.seo({title, description, keyphrase, breadcrumbs, imageId})` (it also sets the featured image and Show First Featured
  Image = No, without saving).
- **A published page** (user, 2026-11-24, NZ Lunch Talk): save the preview with the final photos first and check it. Then set
  the SEO fields and page options (template, title bar, footer, featured image) in the editor tab the user will click Update
  in, with **no further preview save**, so nothing goes live before the Update. The user clicks Update there, then Stage 7.
  A draft page: Save Draft as usual. **The user clicks Update / Publish.**
- **Before the publish hand-over** (user, 2026-11-25, India Customized): ask in one message for the yes to the SEO values and to the **map borders**, and say not
  to publish until the SEO is saved. India was published without either. Before acting on a late answer, re-read the page's
  status, saved sha and autosave: the user may have published, or another session may have saved a preview, meanwhile.
- **SEO title wider than 600 px:** ask the user; the H1 is never shortened for it. NZ Lunch Talk (2026-11-24): keep the full
  H1 (634 px); `check-seo.py` then reports that one error on purpose.
- **Photos uploaded again under the same file names:** add `?v=2` to their URLs in the builder, because browsers keep the old file
  for about 186 days (NZ Lunch Talk, 2026-11-24). A new file name avoids it.
- Media Library alt text: ask first (it saves at once). Use the alt text from `image-prompts.md`.

## Stage 7 · Live check (after the user's Update)
- Straight after the Update: `kti.afterUpdate('<sha of page-copy.html>')`: REST says `modified` changed and the saved content = `page-copy.html`; template 100% Width,
  title bar hidden, featured image = hero, no featured-image slideshow.
- The live page logged out (cache-buster): `kti.check('<live path>?v=<n>')`, with the layout check at 320 / 375 / 768 / 1440 / 1920: no 404 links, all
  images load, 10 FAQs closed with one open at a time, the form shows with its CAPTCHA, no console errors, SEO title /
  meta / social image / breadcrumb match the H1, no "Lorem", "undefined", stand-ins, placeholders, wrong durations or
  wrong contact details. One report.
- **The user tests the enquiry form** themself, whenever they like. The agent sends no test enquiry. **The form test is independent of the stages**
  (user, 2026-11-25): it holds up no stage and no sign-off, and the agent does not wait or ask for it. Note "form test: the user's, not reported" in the
  sign-off row; if the user later reports a problem, fix it as its own job.
- **Sign-off:** after the live check passes and the user says go on (or asks for Stage 8), set the product's Status in `C/DOMAIN.md` to `Live, checked <date>`, add an audit-log row, commit.

## Stage 8 · Learn
- New rules go where `AGENTS.md` rule 11 says (shared rules, product rules, `DOMAIN.md`, `DESIGN.md`,
  `fixed-content.json`, `shared/ideas.md`).
- `P/retro.md`, always, at most about 6 lines, under 4 headings: **Slow · Broke · Learned · Next time**. A longer
  session audit only when the user asks (it goes below the short retro, in the same file).
- Every *Next time* item either becomes a rule now or a row in `shared/ideas.md` with a status.
- `P/DESIGN.md` still holds only the current look (review-round history belongs in `review-notes.md`).
- Commit.

## The audit log (`P/audit-log.md`)
One row per action, **written as you go**, never from memory at the end:

```
| # | Date | Stage | What | Website |
|---|---|---|---|---|
| 1 | 2026-11-21 | 3 | Pasted (sha 1efc95c88497a89d), Preview Changes | preview only |
```

*Website* is one of: — (nothing changed) · **preview only** · **draft saved** · **live**. Name the sha of what is in the
editor. Older logs keep their own layout: they are history.
