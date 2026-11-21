# Workflow — Template Images → Customized Corporate Training Page

Run every job through `CUSTOMIZED-PAGE.md` (works out the step, what to read, where to stop).
Each step ends with a **checkpoint**. When the user's kickoff says "go through to the draft", Claude
runs Steps 1–4 in one pass with the defaults and the user reviews everything at once in the preview.

---

## Step 0 — Domain setup (once per domain)
**Follow the shared pipeline [`../_shared/NEW-COUNTRY.md`](../_shared/NEW-COUNTRY.md) (N1–N8)** with product key
`customized`. It is the same for every product (user, 2026-11-19). It starts with
`python3 -I tools/new-country.py new "<Country>"`, which creates the folders and `DOMAIN.md`,
and copies the site facts and map from `../Lunch Talks/` if that product already has this country.
What is specific to Customized:
- **N5 page target:** **does a Customized page already exist?** If it does, stop and ask (this workflow assumes none).
  The script warns you when Lunch Talks already links one. Check the slug is free. The page itself is created in Step 2.
- **N4 extras:** category pages for the topic tiles (or the hub's `#tab-…` hashes), the reviews page, the site logo.
- **N6 form:** the Customized form (`rules/forminator-form.md`, export Pakistan 84407 or Nigeria 8531). It is now built
  in Step 0, like Lunch Talks. Step 3 only builds it if it is still missing.

**Checkpoint:** `python3 -I tools/new-country.py check "<Country>"` reports no open items,
first-page decisions answered.

## Step 1 — Intake (templates = design **and** content)
1. Put the templates in `countries/<Country>/customized-corporate-training/templates/` as
   `template-1.png`, `template-2.png`… in page order.
2. Read every template top to bottom. **Transcribe** each section's label, heading, intro, list items, card
   titles and lines, button labels, FAQ questions and footer links into `section-map.md`.
3. Next to each transcription, record the **corrections** (`rules/content-rules.md`): typos, garbled words,
   wrong pins/cities, wrong emails, old years, invented proof, rule breaks.
4. Map every template section onto `rules/customized-checklist.md` and record, as in Lunch Talks:
   Keep / Simplify / Add · layout · components · photos → `IMG-xx` (ratio + description) · icons.
5. Write the FAQ answers from KTI's published information (the domain's existing pages, or another domain's
   Customized page). **Never invent facts.**
6. List anything unclear under **Open questions**, each with the default Claude will use.
7. Write `countries/<Country>/DESIGN.md` (palette, fonts, motifs) on the first page of the domain.
8. Map data: `map-config.json` + `python3 -I "../Lunch Talks/tools/make-map-data.py" countries/<Country>/map-config.json`
   (check every place hit). See `CUSTOMIZED-PAGE.md` §3.
9. When the user approves, add a line `Approved: <date> (user)` at the top of `section-map.md`.

**Checkpoint:** user approves `section-map.md` (or the kickoff said "use defaults").

## Step 2 — Create the new page (user guides)
1. Open `https://<country>.knowlesti.com/wp-admin/post-new.php?post_type=page` in the browser.
2. Title: **Customized Corporate Training in <Country>** (= the H1). Let WordPress make the slug from it
   (`customized-corporate-training-in-<country>`); check the slug isn't already taken (`-2` suffix = it is).
3. Page settings before the first save: full-width template, title bar hidden, footer widgets/copyright off,
   "Show First Featured Image" No (Avada) — the names come from `DOMAIN.md`.
4. **Save Draft** once to get a post ID (`tools/ct-browser-helpers.js` → `ctSaveDraft`; it refuses on a non-draft). Record the post ID, edit URL and preview URL in `DOMAIN.md`.
   Status must read **Draft**. Never Publish / Schedule / change Visibility.

**Checkpoint:** the empty draft exists and its ID is recorded.

## Step 3 — Build and insert
1. **Fast path:** copy the closest `build-page.py` (same domain: change content; new domain: start from
   `countries/Pakistan/customized-corporate-training/build-page.py` and restyle, `CUSTOMIZED-PAGE.md` §3).
2. Build the Forminator form if the domain has none (`rules/forminator-form.md`) and note its ID.
3. Run `build-page.py` → `page-copy.html` (one `<style>` + markup in a scoped wrapper, `id="ct-…"` sections).
4. Insert it:
   - **Avada Builder:** one container → one column → one **Code Block** (see `../Lunch Talks/rules/wordpress-rules.md`
     → Pasting, and `../Lunch Talks/tools/lt-browser-helpers.js`).
   - **Block editor:** one **Custom HTML** block holding the whole HTML
     (`wp.data.dispatch('core/block-editor').resetBlocks([wp.blocks.createBlock('core/html',{content})])`).
   - Getting the file into the browser: `python3 -I ../Lunch Talks/tools/pack.py page-copy.html` → gunzip in
     the page, check the SHA-256 (never retype the file).
5. **Save Draft** (`ctSaveDraft` / `ctApplyDraft`, checked by REST), then open the **preview URL** (`?page_id=<ID>&preview=true`) in a second tab.
6. Keep `page-copy.html` = exactly what was saved. Back up the saved draft content to `backups/` before each later overwrite.

**Checkpoint:** the user reviews the preview.

## Step 4 — Review and tweaks
1. Check the preview at 320 / 375 / 768 / 1440 / 1920 px (compact JSON measurements, screenshots only when
   the look is the question). Compare each section with its template → `review-notes.md`
   (*matches / differs on purpose / needs fix*). Write it every round (Pakistan skipped it, and the audit missed it).
2. The user sends tweaks as **one numbered list**. One rebuild + one paste + Save Draft per list.
3. Only one editor open on the page.

**Checkpoint:** the user signs off the layout.

## Step 5 — Image prompts
Write `image-prompts.md` (one file, `../Lunch Talks/rules/image-prompt-rules.md`): one block per `IMG-xx`,
exact slot ratio, set in the country. File names: `customized-corporate-training-<country>-<section>.webp`.
The user generates them in ChatGPT, saves them in `images/` and uploads them to the Media Library.

## Step 6 — Final images, SEO, proof
1. Swap each stand-in for its final image (same `data-img` slot), alt text from `image-prompts.md`, D11 rule.
2. Yoast: SEO title = H1, keyphrase "customized corporate training in <Country>", meta description 120–140
   chars, Facebook/X image = hero; featured image = hero (+ "Show First Featured Image" = No).
3. Replace every testimonial placeholder with the user's real quotes, or remove the section (content-rules → Honesty).
4. Save Draft. **The user publishes.**

## Step 7 — Final sweep (after the user publishes)
Same as Lunch Talks WORKFLOW Step 6: `ctCheck('<live path>')` (logged out), live page checks at 320–1920, form test with the approved test values
(the user ticks the reCAPTCHA), one H1, 10 FAQs closed, no stand-ins, no placeholder quotes, no 404 links,
no featured-image slideshow, SEO fields match the H1.

## Step 8 — Learn
New rules → `rules/*.md` (all domains) or `countries/<Country>/DESIGN.md` (look). Log the job in
`audit-log.md` and write a 3–5 line `retro.md`. An **audit** (read-only) re-checks files, backups, REST and the
live page and appends an *Audit check* section (`CUSTOMIZED-PAGE.md` → audit; Pakistan's log is the model).
