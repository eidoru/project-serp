# Workflow — Lunch Talk page

What every stage does in every product is in `shared/rules/stages.md`; this file adds only what is special to Lunch
Talks. `C` = `countries/<Country>/`, `P` = `C/lunch-talks/`. Paths are from the project root. Rewritten 2026-11-21 to
the shared stages 0–8 (it was Steps 0–7: old Step 2 = Stages 2–3, 3 = 4, 4 = 5, 5 = 6, 6 = 7, 7 = 8).

## Stage 0 — Set up country
`shared/NEW-COUNTRY.md` with product key `lunch-talks`. What is special to Lunch Talks:
- **Page target:** the staging post *10 Ways To Overcome A Fear Of Networking Lunch Talk*. Record its URL, post ID and
  edit URL. Also record whether the **Customized** page (§8 links to it) and a **privacy** page exist.
- **Form:** the Lunch Talk form (`products/lunch-talks/rules/form-notes.md`, export Qatar 90291 or Seychelles 12274).
- Load `shared/tools/kti-browser.js` into the site once (`localStorage.ktiTools`).

**Checkpoint:** `new-country.py check` reports no open items, decisions included.

## Stage 1 — Read mock-ups
1. **Read the staging post's content first** (read-only): it is the content basis
   (`products/lunch-talks/rules/content-notes.md`). Save it as `P/live-page.html`, commit, and note the topic, title,
   intro, objectives and any lists.
2. Mock-ups → `P/templates/`. Read every one top to bottom, **for design only**: ignore its topic and text.
3. `P/section-map.md` (layout in `shared/rules/stages.md`): the **13 sections of
   `products/lunch-talks/rules/lunch-talk-checklist.md`**, in checklist order. For each: the content plan from the
   staging post (which staging text feeds it, what must be newly written for the same topic), checklist gaps, Keep /
   Simplify / Add, layout, parts, photo slots (the stand-in is chosen at Stage 2), icons.
4. Skip the logo/menu top bar. `contact@knowlesti.sg` for every email.

**Checkpoint:** the user approves `section-map.md` and answers the open questions.

## Stage 2 — Build
- **New site:** copy `products/lunch-talks/tools/starter-build.py` to `P/build-page.py` (theme fixes built in, reads
  `C/DOMAIN.md` and `P/DESIGN.md` → *Build values*), then add the page's layouts, taking the technique from
  `countries/Pakistan/lunch-talks/build-page.py`. **Same site:** change only the words of its builder.
- Each section is a `<section id="lt-…">` in the `.lt-page` wrapper. The form section embeds
  `[forminator_form id="<ID>"]`; the global footer (`shared/rules/footer.md`) goes last.

**Checkpoint:** `P/page-copy.html` built and checked.

## Stage 3 — Put on website
1. Open the staging edit URL from `C/DOMAIN.md`. Save the post's current content as `P/live-page.html`, commit.
2. Page settings: template **100% Width**, title bar **Hide**, footer widgets/copyright **No**, **Show First Featured
   Image No** (`shared/rules/wordpress-rules.md` → Page settings).
3. First paste: `python3 -I shared/tools/pack.py P/page-copy.html` → `kti.pasteFull(<b64>, sha, {expectId})`
   (`shared/tools/kti-browser.js`). Later pastes: diffs with `kti.apply` (`LUNCH-TALK.md` §4). Both paste, check the
   sha and save the preview in one call. **Never Update.**

**Why a local copy (`page-copy.html`)?** WordPress keeps only **one autosave** per user. If it is overwritten or
discarded before the user clicks Update, the work is lost. The local copy is also what the agent edits for tweaks.

**Checkpoint:** the user opens the preview and reviews it.

## Stage 4 — Review and tweaks
As `shared/rules/stages.md`. **Only one editor** may be open on the post (the user's own editor tab would overwrite the
autosave).

**Checkpoint:** the user signs off the layout.

## Stage 5 — Photos (image prompts)
As `shared/rules/stages.md`. File names: `<topic>-lunch-talk-<country>-<section>.webp`. ChatGPT project
`KTI - <Country>`. The prompts show the **staging topic**, not the mock-up's subject.

**Checkpoint:** the final images are in the Media Library.

## Stage 6 — Final photos + SEO
As `shared/rules/stages.md`. Keyphrase: the talk title + "lunch talk in <Country>". Re-paste with `kti.apply`, Preview
Changes, update `page-copy.html`. **The user clicks Update.**

**Checkpoint:** the user clicks Update.

## Stage 7 — Live check
As `shared/rules/stages.md`. Still 100% Width with the title bar hidden; **no featured-image slideshow above the hero**
(`_fusion[show_first_featured_image]` = no; it can silently revert, see `wordpress-rules.md`). Retry on HTTP 500.

**Checkpoint:** final sign-off.

## Stage 8 — Learn
As `shared/rules/stages.md`.
