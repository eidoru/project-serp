# Workflow — Corporate Training Course page

What every stage does in every product is in `shared/rules/stages.md`; this file adds only what is special to course
pages. `C` = `countries/<Country>/`, `P` = `C/corporate-training/`. Paths are from the project root.
Run every job through `COURSE-PAGE.md`. When the kickoff says "go through to the preview", the agent runs Stages 1–4 in
one pass with the defaults and the user reviews everything at once in the preview.
Rewritten 2026-11-21 to the shared stages 0–8 (it was Steps 0–7: old Step 2 = Stages 2–3, 3 = 4, 4 = 5, 5 = 6, 6 = 7,
7 = 8). One template page per country: the 21st Century Skills course page.

## Stage 0 — Set up country
`shared/NEW-COUNTRY.md` with product key `courses`. What is special to course pages:
- **Per-country content** (the Corporate Training Courses part of `C/DOMAIN.md`): currency and the 4 prices (Lunch
  Talk, Half Day, Full Day, 2 Days) from the domain's existing course pages or the user, **never invented**; the top 6
  course category pages (§24, real pages or hub `#tab-` hashes). The national vision, sectors and contact details go in
  the country part.
- **Page target:** the **course staging page**, the domain's live *21st Century Skills in the Workplace Training Course
  in <Country>*, `https://<country>.knowlesti.com/21st-century-skills-in-the-workplace-training-course-in-<country>/`
  (the slug is the same on every domain except the country name). Record its post ID, edit URL, status and template.
  Not found → ask.
- **Form:** a course copy of the domain's Customized form (`products/corporate-training/rules/form-notes.md`).

**Checkpoint:** `new-country.py check` reports no open items, first-page decisions answered.

## Stage 1 — Read mock-ups
1. Check the page's REST status (`kti.status(<ID>)`). Save its old content as `P/live-page.html` (read-only), commit.
   Note its course facts (modules, outcomes, audience, duration, course-specific FAQ).
2. Mock-ups → `P/templates/`. Read every one top to bottom.
3. `P/section-map.md` (layout in `shared/rules/stages.md`): every mock-up section mapped onto the **28 sections** of
   `products/corporate-training/rules/course-checklist.md`, in the order the domain chose (decision 3). Checklist
   sections the mock-ups lack get a layout borrowed from a similar mock-up section (**Add**); mock-up sections the
   checklist doesn't have are dropped or merged (say which).
4. **Course facts:** the per-course words go in the *Course facts* JSON block at the end of `P/section-map.md`
   (`build-page.py` reads it). The 10 modules are also the agenda's session names, in order.
5. First page of the domain: `P/DESIGN.md`; set the wording of every *TBD* line in
   `products/corporate-training/fixed-content.json` (it then holds for every domain).

**Checkpoint:** the user approves `section-map.md`, course facts included (or the kickoff said "use defaults").

## Stage 2 — Build
- **New site:** copy `products/corporate-training/tools/starter-build.py` to `P/build-page.py` (theme fixes built in, reads
  `C/DOMAIN.md` and `P/DESIGN.md` → *Build values*), then add the page's layouts, taking the technique from
  `countries/Pakistan/corporate-training/build-page.py`. **Same site:** change only the words of its builder.
- **Builder:** `P/build-page.py [out]`. It reads the course facts, `fixed-content.json`, the per-country constants
  (from `C/DOMAIN.md`) and `C/map/<country>-map.json`.
- **Markup contract** (`shared/tools/kti-browser.js` → `kti.check` counts these): wrapper
  `.ctc-page`; sections `id="ctc-<name>"` as in the checklist table (`ctcSections`); modules
  `.ctc-module[data-module="<title>"]`; agenda rows `[data-session="<name>"]` and `[data-break]`; prices `.ctc-price`;
  reviews `.ctc-review`; map pins `.ctc-pin`; FAQ `details.ctc-faq`; stand-ins `data-standin`; testimonial placeholders
  `data-placeholder`; every photo `data-img="IMG-xx"`.
- After a redesign: `shared/tools/prune-css.py` drops CSS no longer used, and
  `list-margins.py` makes list-class margins beat the theme's list reset; rebuild after each.

**Checkpoint:** `P/page-copy.html` built and checked.

## Stage 3 — Put on website (Preview Changes only)
1. Open the edit URL. `eval(localStorage.ktiTools); await kti.status()`: status, template,
   number of Code Blocks. Make sure no one else has the page open. Save the editor content as `P/live-page.html`, commit.
2. **Page settings** (Avada page options): 100% Width, title bar Hide, footer widgets/copyright No, Show First Featured
   Image No. They go live with the user's Update; recheck in Stage 7.
3. **Old content → one Code Block** (first paste only; the old content is in `live-page.html` and git). **Confirmed on
   Pakistan 83811 (2026-11-20):** `FusionPageBuilderApp.clearBuilderLayout(false)` then
   `FusionPageBuilderApp.createBuilderLayout('[fusion_builder_container type="flex" hundred_percent="yes" padding_*="0px"]
   [fusion_builder_row][fusion_builder_column type="1_1" layout="1_1" spacing="0px" padding_*="0px"][fusion_code]<btoa
   placeholder>[/fusion_code][/fusion_builder_column][/fusion_builder_row][/fusion_builder_container]')`. Nothing is
   saved until Preview Changes.
4. **Paste:** `python3 -I shared/tools/pack.py P/page-copy.html`, sent in **1100-character slices**, each
   with its sha256[:8] checked in the page (`window._up[i]`, also kept in `localStorage.ctcUp`), then joined, gunzipped
   and the full sha checked before pasting. Paste = the Code Block's *Element Options* → visible
   `CodeMirror.setValue(html)` → Save, then the Preview Changes POST (`kti.save`). Tweaks: diffs
   (`COURSE-PAGE.md` §4).
5. The preview still shows the **saved** template: if the old page has a sidebar under Site Width, the page CSS hides
   `#sidebar` and widens `#content` so the preview matches 100% Width.

**Checkpoint:** the user reviews the preview. The live page is unchanged until the user clicks Update.

## Stage 4 — Review and tweaks
As `shared/rules/stages.md`. A change to a **fixed** or **per-country** text changes every site's course page on its
next rebuild: say so.

**Checkpoint:** the user signs off the layout.

## Stage 5 — Photos (image prompts)
Every image in the checklist is *per country*, so the domain has **one image library** (IMG-01…IMG-11, +2 optional,
`course-checklist.md` → Images). As `shared/rules/stages.md`. The images show training and work in general, never one
course's subject. File names: `course-<country>-<slot>.webp`. The user uploads them and gives the IDs → `C/DOMAIN.md` →
*Image library*.

## Stage 6 — Final photos + SEO
As `shared/rules/stages.md`. Keyphrase from the course facts (`seo.keyphrase`). Every review is real (no
`data-placeholder`), every price comes from `C/DOMAIN.md`. Media Library alt text once per domain (ask first).
`kti.apply` → Preview Changes. **The user clicks Update.**

## Stage 7 — Live check (after the user clicks Update)
As `shared/rules/stages.md`, with `await kti.check('<live path>?v=<n>')` (logged out) and `kti.status`.

## Stage 8 — Learn
As `shared/rules/stages.md`. Fixed words → `fixed-content.json`.
