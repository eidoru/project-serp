# Workflow — Template Images → Working Lunch Talk Page

Each step ends with a **checkpoint**: Claude stops and the user approves before the next step.

---

## Step 0 — Domain setup (once per domain)
**Follow the shared pipeline [`../_shared/NEW-COUNTRY.md`](../_shared/NEW-COUNTRY.md) (N1–N8)** with product key
`lunch-talks`. It is the same for every product (user, 2026-11-19). It starts with
`python3 -I tools/new-country.py new "<Country>"`, which creates the folders and `DOMAIN.md`,
and copies the site facts and map from `../Customized Corporate Training/` if that product already has this country.
What is specific to Lunch Talks:
- **N5 page target:** the staging post "10 Ways To Overcome A Fear Of Networking Lunch Talk". Record its URL, post ID
  and edit URL. Also record the **Customized** page URL (§8 links to it) and whether a **privacy** page exists.
- **N6 form:** the Lunch Talk form (`rules/forminator-form.md`, export Qatar 90291 or Seychelles 12274).
- `DESIGN.md` (a stub at this point) is written from the templates on the domain's first page (Qatar's is the model).
  Load `tools/lt-browser-helpers.js` into the editor tab once (see Step 2).

**Checkpoint:** `python3 -I tools/new-country.py check "<Country>"` reports no open items,
decisions included.

## Step 1 — Intake
1. **Read the staging post's content first.** It is the content basis (AGENTS.md → Where the content
   comes from). Open the staging edit URL in the browser **read-only**, save the current
   content as `<talk-slug>/backups/backup-<date>.html` (this is also the Step 2 backup), and note the topic, title,
   intro, objectives and any lists.
2. Name the talk folder after the **staging topic**, not the template:
   `countries/<Domain>/<talk-slug>/` (e.g. `countries/Qatar/fear-of-networking/`). Move or copy the template images into
   `<talk-slug>/templates/`, named `template-1.png`, `template-2.png`… in page order (no spaces).
3. Read every template image, top to bottom, in order, **for design only**. Ignore its topic and text.
4. Write `section-map.md` in the talk folder. Use the **13 sections of
   `rules/lunch-talk-checklist.md`, in checklist order**, and map each template section onto
   one. For each, record:
   - **content plan** from the staging post: label, heading, intro, items (which staging text
     feeds it, and what must be newly written for the same topic)
   - **checklist gaps**: items the checklist requires but neither source has, or template items
     that break a design rule (e.g. 20 FAQs → 10, a lone button → card band)
   - **Keep / Simplify / Add**: one line each (see `rules/fidelity.md`)
   - layout (e.g. "2 columns: text left 40% / photo right 60%", "5-card row", "ring diagram")
   - components (cards, buttons, accordion, form, map, sliders…)
   - every photo → slot ID (`IMG-01`…) with a one-line description **for the staging topic** and its
     ratio (the stand-in Media Library image is chosen in Step 2)
   - every icon → icon name
5. Skip the logo/menu top bar. Use `contact@knowlesti.sg` for every email.
6. List anything unclear under **Open questions**.

**Checkpoint:** user approves `section-map.md` and answers the open questions.

## Step 2 — Build directly on staging (user, 2026-11-18)
There is no separate local preview step. The page is built straight into the staging post.
**Fast path:** if the domain already has a page, copy its `build-page.py` and change only the content.
For a new domain, copy the closest existing `build-page.py`, then restyle it to the new templates (palette, fonts,
motifs, section layouts) and keep the general behaviour. Run it to produce `staging-copy.html`.
**Getting the HTML into the editor** (`tools/`): install `lt-browser-helpers.js` once per site origin
(`localStorage.ltTools`), then do the first paste with `ltPasteFull(<tools/pack.py output>, sha)`. Every later
tweak is `python3 -I tools/mkdiff.py old.html new.html` → `eval(localStorage.ltTools); await ltApply(diff)`,
which pastes, verifies the checksum and saves the preview in one call.
1. Open the staging post edit URL from `DOMAIN.md` in the browser.
2. Make sure the Step 1 backup exists (`<talk-slug>/backups/backup-<date>.html`). If the post changed since then, back it up again.
3. Page settings: template **100% Width**, title bar **hidden** (wordpress-rules → Page settings).
4. **Forminator:** build the enquiry form (`rules/forminator-form.md`) and note its form ID.
5. Write the page following `rules/fidelity.md`, `layout-rules.md`, `design-rules.md` and
   `wordpress-rules.md`, in checklist order. Each section is a `<section id="lt-…">`.
   The form section embeds `[forminator_form id="<ID>"]`, and the footer from `footer.md` goes last.
6. **Images:** use **existing Media Library images** as stand-ins, one per `IMG-xx` slot
   (layout-rules → Placeholders). Don't upload anything new.
7. Paste it into the Avada Code Block (wordpress-rules → Pasting) and click **Preview Changes**.
   **Never Update.**
8. Save the exact HTML that was pasted as `<talk-slug>/staging-copy.html` (see "Why a local copy").

**Checkpoint:** the user opens the preview and reviews it.

### Why a local copy (`staging-copy.html`)?
WordPress keeps only **one autosave** per user. If it's overwritten or discarded before the user clicks
Update, the work is lost. The local copy is also what Claude edits for tweaks (faster and cheaper than
reading the page back out of the builder). **It is not a preview step**: the staging preview is the only
place the page is reviewed.

## Step 3 — Review and tweaks (on staging)
1. Check the **preview URL** in the browser at 320 / 375 / 768 / 1440 / 1920 px.
2. Compare each section with its template (soul and essence, `fidelity.md`). Record results in
   `review-notes.md` as: *matches / differs on purpose / needs fix*.
3. The user sends tweaks as one numbered list. Claude edits `build-page.py`, rebuilds `staging-copy.html`,
   sends a diff with `ltApply`, and checks it with compact JSON measurements (not screenshots) at
   320 / 375 / 768 / 1440 / 1920. **Batch:** one rebuild + one paste per list, not per item.
4. **Only one editor may be open** on the post (the user's own editor tab would overwrite the autosave).

**Checkpoint:** the user signs off the layout.

## Step 4 — Image prompts
1. Write `image-prompts.md` (one file) following `rules/image-prompt-rules.md`: one block per
   `IMG-xx` slot, in page order, with the **exact ratio of the slot on the page**.
2. The user runs the prompts in ChatGPT, saves the files in `<talk-slug>/images/`, and uploads them to the Media Library.

**Checkpoint:** the final images are in the Media Library.

## Step 5 — Swap in the final images and SEO
1. Replace each stand-in image with its final image (same `data-img` slot), with the alt text from
   `image-prompts.md`, and apply the low-end-device rule (D11).
2. Fill in Yoast (SEO title, keyphrase, meta description, Facebook/X image) via Yoast's store
   (`wp.data.dispatch('yoast-seo/editor')`), and the featured image via the hidden `_thumbnail_id` field
   (never the instant-save button). **At the same time set Avada "Show First Featured Image" = No**, otherwise
   the hero shows as a huge slideshow above the page.
3. Re-paste, click **Preview Changes**, and update `staging-copy.html`. **The user clicks Update.**

**Checkpoint:** the user publishes.

## Step 6 — Final sweep (live page, after the user publishes)
The user clicks Update. Claude does it **only when the user explicitly asks, each time**, then checks the live page
straight away: REST (`/wp-json/wp/v2/pages/<ID>?context=edit`: template, featured image, block checksum) and the
logged-out HTML with a cache-buster (`?nocache=<n>`), retrying on HTTP 500.
- Test enquiry with the approved test values. **The user ticks the reCAPTCHA** and checks that the email arrived.
- 320–1920px: no sideways scroll · nothing cut off · even card rows · same spacing in every section ·
  no 404 links · all images load · 10 FAQs all closed, one open at a time · one H1 · no duplicate
  IDs · no console errors · SEO title/meta/social image/featured image/breadcrumb match the H1 ·
  no "Lorem", "undefined", **stand-in images** or placeholder text, wrong durations or wrong contact
  details · still 100% Width with the title bar hidden · **no featured-image slideshow above the hero**
  (`_fusion[show_first_featured_image]` = no; it can silently revert, see wordpress-rules).

**Checkpoint:** final sign-off.

## Step 7 — Learn
1. Add any new rule or correction from this job to the matching file: **general behaviour →
   `rules/*.md`; this domain's look → `countries/<Domain>/DESIGN.md`.** Log the job in `<talk-slug>/audit-log.md`.
2. Write a 3–5 line `retro.md` in the talk folder covering what was slow, what broke, and what to
   change next time.
