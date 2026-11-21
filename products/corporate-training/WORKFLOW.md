# Workflow — Template Images → Corporate Training Course Page

Run every job through `COURSE-PAGE.md` (works out the step, what to read, where to stop).
Each step ends with a **checkpoint**. When the kickoff says "go through to the preview", Claude runs Steps 1–3 in one
pass with the defaults and the user reviews everything at once in the preview.
`C` = `countries/<Country>/`, `P` = `C/<course-slug>/`.

---

## Step 0 — Domain setup (once per domain)
**Follow the shared pipeline [`../_shared/NEW-COUNTRY.md`](../_shared/NEW-COUNTRY.md) (N1–N8)** with product key
`courses`. It starts with `python3 -I tools/new-country.py new "<Country>" --page <course-slug>`, which creates the
folders and `DOMAIN.md`, and copies the site facts and map from `../Customized Corporate Training/` and
`../Lunch Talks/` when they already have this country. What is specific to course pages:
- **N4 extras — per-country content** (`DOMAIN.md` → *Per-country content*): currency and the 4 prices (Lunch Talk,
  Half Day, Full Day, 2 Days) from the domain's existing course pages or the user, **never invented**; the national
  goal or vision (e.g. "UAE Vision 2031"); 3–5 key sectors; contact details from the Contact Us page (office, phone,
  business hours + time zone); the top 6 course category pages (§24, real pages or hub `#tab-` hashes).
- **N5 page target:** the **course staging page** (user, 2026-11-20): the domain's live 21st Century Skills course page (the
  domain's first course; other courses use their own pages, found in Step 1),
  `https://<country>.knowlesti.com/21st-century-skills-in-the-workplace-training-course-in-<country>/` (the slug is the same on
  every domain except the country name). Record its post ID, edit URL, status and template in `DOMAIN.md`. Not found → ask.
- **N6 form:** the course enquiry form (`rules/forminator-form.md`): the Nigeria form, localised. Reuses the domain's
  Customized form as the export source when it has one.

**Checkpoint:** `python3 -I tools/new-country.py check "<Country>"` reports no open items, first-page decisions answered.

## Step 1 — Intake (per course)
1. **The page** (user, 2026-11-20: each course on its own page): 21st Century Skills → the course staging page (`DOMAIN.md`,
   Step 0 N5). **Any other course → its own live course page**: find it (`ctcFind('<course>')`, or wp-admin → Pages). None
   found or several found → stop and ask. Record it in `C/DOMAIN.md` → *Course pages*. Check its REST status first (`ctcStatus(<ID>)`).
2. **Back up the old content** (read-only): in the editor tab `await ctcBackup(<ID>)` → paste its `b64` into
   `python3 -I tools/unpack.py P/backups/backup-original-<date>.html <sha>`. Note the page's course facts (modules,
   outcomes, audience, duration, any course-specific FAQ) in `section-map.md` → *Existing page*.
3. **Templates** in `P/templates/` as `template-1.png…` in page order. Read every one top to bottom.
4. **`section-map.md`:** map every template section onto the 28 sections of `rules/course-checklist.md`, in the
   section order the domain chose (decision 3). For each checklist section: the template section(s) feeding it, the
   transcribed copy, *Corrections* (`rules/content-rules.md`), Keep / Simplify / Add, layout, components, icons, and
   the `IMG-xx` slot of the domain's image library. Checklist sections the template lacks get a layout borrowed from a
   similar template section (**Add**). Template sections the checklist doesn't have are dropped or merged (say which).
5. **`course.json`:** copy `course-template.json`, fill every per-course field (the checklist's *per course* items),
   then `python3 -I tools/check-course.py P/course.json` until it reports 0 errors. The 10 modules are also the
   agenda's session names, in order.
6. **First course of the domain only:** write `C/DESIGN.md` (palette sampled from the PNGs, fonts, motifs, one row per
   section); set the wording of every *TBD* line in `rules/fixed-content.json` (it then holds for every domain); map data.
7. List anything unclear under **Open questions**, each with the default Claude will use.
8. When the user approves, add `Approved: <date> (user)` at the top of `section-map.md`.

**Checkpoint:** the user approves `section-map.md` and `course.json` (or the kickoff said "use defaults").

## Step 2 — Build on the existing course page (Preview Changes only)
1. **Builder:** the domain's first course writes `C/build-course.py` (usage: `python3 -I C/build-course.py <course-slug> [out]`;
   reads `P/course.json` and `rules/fixed-content.json`, holds the `C/DOMAIN.md` per-country values as constants, reads the map
   JSON). Start from the closest finished builder (`COURSE-PAGE.md` §3). Later courses run it unchanged.
   **Markup contract** (`tools/ctc-browser-helpers.js` → `ctcCheck` counts these): wrapper `.ctc-page`; sections
   `id="ctc-<name>"` as in the checklist table (`ctcSections`); modules `.ctc-module[data-module="<title>"]`; agenda rows
   `[data-session="<name>"]` and `[data-break]`; prices `.ctc-price`; reviews `.ctc-review`; map pins `.ctc-pin`; FAQ `details.ctc-faq`; stand-ins
   `data-standin`; testimonial placeholders `data-placeholder`; every photo `data-img="IMG-xx"`.
2. Run it → `P/page-copy.html` (one `<style>` + markup in the scoped wrapper).
3. Open the edit URL. `eval(localStorage.ltTools); eval(localStorage.ctcTools); await ctcStatus()`: status, template,
   number of Code Blocks. Make sure no one else has the page open.
4. **Page settings** (Avada page options): template **100% Width**, title bar **Hide**, footer widgets/copyright **No**,
   **Show First Featured Image No** (names in `DOMAIN.md`). They go live with the user's Update; recheck in Step 6.
5. **Old content → one Code Block.** If the page is not already one container → one 1/1 column → one Code Block, the
   old builder elements are replaced by that single Code Block (they are in `backups/`). **Confirmed on Pakistan
   83811 (2026-11-20):** in the editor tab, `FusionPageBuilderApp.clearBuilderLayout(false)` then
   `FusionPageBuilderApp.createBuilderLayout('[fusion_builder_container type="flex" hundred_percent="yes" padding_*="0px"]
   [fusion_builder_row][fusion_builder_column type="1_1" layout="1_1" spacing="0px" padding_*="0px"][fusion_code]<btoa
   placeholder>[/fusion_code][/fusion_builder_column][/fusion_builder_row][/fusion_builder_container]')`; `#content` then
   holds 1 container and 1 Code Block. Nothing is saved until Preview Changes.
6. **Paste:** `python3 -I "../Lunch Talks/tools/pack.py" P/page-copy.html` (~36 KB of gz-b64 for 154 KB). **Getting it into
   the browser** (2026-11-20): copy the b64 in **1100-character slices**, each sent with its sha256[:8] and checked in the
   page (`window._up[i]`, also kept in `localStorage.ctcUp`), then join, gunzip and check the full sha before pasting.
   Paste = the Code Block's *Element Options* → visible `CodeMirror.setValue(html)` → Save, then the Preview Changes
   POST (`ltPaste` + `ltPreview` logic). Open the preview URL in a second tab. Tweaks: `mkdiff.py` ops are short and
   can be sent as plain JSON.
   The preview still shows the **saved** template: if the old page has a sidebar under Site Width, the page CSS hides
   `#sidebar` and widens `#content` so the preview matches 100% Width.
7. `page-copy.html` = exactly what was pasted. Back up the editor content before every later overwrite.

**Checkpoint:** the user reviews the preview. The live page is unchanged until the user clicks Update.

## Step 3 — Review and tweaks
1. Check the preview at 320 / 375 / 768 / 1440 / 1920 px (compact JSON measurements; screenshots only when the look is
   the question). Compare each section with its template → `P/review-notes.md` (*matches / differs on purpose / needs fix*).
2. The user sends tweaks as **one numbered list**. One rebuild + one diff + one `ltApply` per list (`COURSE-PAGE.md` §4).
3. When the user signs off, add `Signed off: <date> (user)` at the top of `review-notes.md`.

**Checkpoint:** the user signs off the layout.

## Step 4 — Image prompts (once per domain)
Every image in the checklist is *per country*, so the domain has **one image library** that every course page reuses.
Write `C/image-prompts.md` (one file, `../Lunch Talks/rules/image-prompt-rules.md`): one block per `IMG-xx` slot of the
library (`rules/course-checklist.md` → Images), ratio **measured** on the preview at 820 / 1024 / 1440 / 1920 px, safe
areas, people as medium shots, set in the country. The images show training and work in general, never one course's
subject, so they fit every course. File names: `course-<country>-<slot>.webp`. The user generates them in ChatGPT
(project `KTI - <Country>`), saves them in `C/images/`, uploads them and gives the IDs → `DOMAIN.md` → *Country image library*.

## Step 5 — Final images, SEO, proof
1. Swap each stand-in for its library image (same `data-img` slot), alt text from `image-prompts.md`, D11 rule.
2. Yoast: SEO title = H1 (no site name, within 600px), keyphrase (`course.json` → `seo.keyphrase`), meta description
   120–140 chars containing it, Facebook/X image = hero; featured image = hero (hidden `_thumbnail_id`) + "Show First
   Featured Image" = No.
3. Every review is real (`data-placeholder` none left), every price comes from `DOMAIN.md`.
4. Media Library alt text: once per domain, when the library is uploaded (ask first; it saves at once).
5. Test enquiry on the **first course page of the domain** (the user ticks the reCAPTCHA and confirms the email). Later
   course pages use the same form ID: check it renders with its CAPTCHA. *(default, check on the first page)*
6. `ltApply` → Preview Changes. **The user clicks Update.**

## Step 6 — Final sweep (live page, after the user clicks Update)
`await ctcCheck('<live path>?v=<n>')` (logged out) and REST (`ctcStatus`): content sha = `page-copy.html`, template
100% Width, title bar hidden, featured image = hero, no featured-image slideshow. Then at 320–1920px: no sideways scroll,
nothing cut off, card rows even, same spacing in every section, no 404 links, all images load, 10 FAQs all closed with
one open at a time, the form shows with its CAPTCHA, one H1, no duplicate IDs, no console errors, SEO title / meta /
social image / featured image / breadcrumb match the H1, no "Lorem", "undefined", stand-ins, placeholder text, wrong
durations or wrong contact details. Log a *Live sweep* row in `P/audit-log.md`.

**Checkpoint:** final sign-off.

## Step 7 — Learn
New rules → `rules/*.md`, `rules/fixed-content.json`, `C/DESIGN.md` or `C/DOMAIN.md` (AGENTS.md rule 11). Log the job
in `P/audit-log.md` and write a 3–5 line `P/retro.md`. After the **first** course page anywhere: fix `COURSE-PAGE.md`
and this file with what it taught, and drop the *(default, check on the first page)* marks that were confirmed.
