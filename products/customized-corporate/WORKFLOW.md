# Workflow — Customized Corporate Training page

What every stage does in every product is in `shared/rules/stages.md`; this file adds only what is special to
Customized. `C` = `countries/<Country>/`, `P` = `C/customized-corporate/`. Paths are from the project root.
Run every job through `CUSTOMIZED-PAGE.md`. When the kickoff says "go through to the draft", the agent runs Stages 1–4
in one pass with the defaults and the user reviews everything at once in the preview.
Rewritten 2026-11-21 to the shared stages 0–8 (old Step 2 "create the page" is now part of Stage 3, old Step 3 = Stages
2–3; the other numbers are the same).

## Stage 0 — Set up country
`shared/NEW-COUNTRY.md` with product key `customized`. What is special to Customized:
- **Page target:** **does a Customized page already exist?** If it does, stop and ask (this workflow assumes none).
  Check the slug `customized-corporate-training-in-<country>` is free. The page itself is created in Stage 3.
- **Extras:** category pages for the topic tiles (or the hub's `#tab-…` hashes), the reviews page, the site logo.
- **Form:** the Customized form (`products/customized-corporate/rules/form-notes.md`, export Pakistan 84407 or
  Nigeria 8531).

**Checkpoint:** `new-country.py check` reports no open items, first-page decisions answered.

## Stage 1 — Read mock-ups (mock-ups = design **and** content)
1. Mock-ups → `P/templates/`. Read every one top to bottom.
2. **Transcribe** each section's label, heading, intro, list items, card titles and lines, button labels, FAQ questions
   and footer links into `P/section-map.md`, with the **corrections** next to each (`shared/rules/content-rules.md`).
3. Map every mock-up section onto `products/customized-corporate/rules/customized-checklist.md` (layout in
   `shared/rules/stages.md`). The checklist **supersedes** the mock-up copy where they differ.
4. FAQ answers from KTI's published information (the domain's pages, another domain's Customized page). **Never
   invent facts.**
5. First page of the domain: `P/DESIGN.md`.

**Checkpoint:** the user approves `section-map.md` (or the kickoff said "use defaults").

## Stage 2 — Build
- **New site:** copy `products/customized-corporate/tools/starter-build.py` to `P/build-page.py` (theme fixes built in, reads
  `C/DOMAIN.md` and `P/DESIGN.md` → *Build values*), then add the page's layouts, taking the technique from
  `countries/Pakistan/customized-corporate/build-page.py`. **Same site:** change only the words of its builder.
- `id="ct-…"` sections in the `.ct-page` wrapper. Build the Forminator form first if the domain has none.

**Checkpoint:** `P/page-copy.html` built and checked.

## Stage 3 — Put on website
**First time (no page yet): create it.**
1. Open `https://<country>.knowlesti.com/wp-admin/post-new.php?post_type=page`.
2. Title **Customized Corporate Training in <Country>** (= the H1). Let WordPress make the slug; check it isn't taken
   (a `-2` suffix = it is).
3. Page settings before the first save: 100% Width, title bar Hide, footer widgets/copyright No, Show First Featured
   Image No (names in `C/DOMAIN.md`).
4. **Save Draft** once to get a post ID (`kti.saveDraft`; it refuses on a non-draft). Record the post ID, edit URL and
   preview URL in `C/DOMAIN.md`. Status must read **Draft**. Never Publish / Schedule / change Visibility.

**Every paste:**
- Save the page's saved content as `P/live-page.html` (none on the very first paste), commit.
- **Avada Builder:** one container → one column → one **Code Block**. **Block editor:** one **Custom HTML** block
  (`wp.data.dispatch('core/block-editor').resetBlocks([wp.blocks.createBlock('core/html',{content})])`).
- Getting the file into the browser: `python3 -I shared/tools/pack.py P/page-copy.html` → gunzip in the
  page, check the sha (never retype the file).
- **Draft:** `kti.saveDraft` / `kti.apply` (checked by REST). **Published:** Preview Changes only (`kti.apply`), the
  user clicks Update. Open the preview (`?page_id=<ID>&preview=true`) in a second tab.

**Checkpoint:** the user reviews the preview.

## Stage 4 — Review and tweaks
As `shared/rules/stages.md`. Write `review-notes.md` every round (Pakistan skipped it, and the audit missed it).

**Checkpoint:** the user signs off the layout.

## Stage 5 — Photos (image prompts)
As `shared/rules/stages.md`. File names: `customized-corporate-training-<country>-<section>.webp`.

## Stage 6 — Final photos + SEO
As `shared/rules/stages.md`. Keyphrase "customized corporate training in <Country>". Every testimonial placeholder is
replaced with a real quote, or the section is removed. Save Draft. **The user publishes.**

## Stage 7 — Live check (after the user publishes)
As `shared/rules/stages.md`, with `kti.check('<live path>')` (logged out). From now on the page follows the Lunch Talks
rule: Preview Changes only, the user clicks Update.

## Stage 8 — Learn
As `shared/rules/stages.md`. An **audit** (read-only, on request) re-checks the files, the git history, REST and the live
page, and appends an *Audit check* section to `audit-log.md` (Pakistan's log is the model).
