# Customized Corporate Training page job (any country, any agent)

**Start a job** by telling the agent: `Customized page job: <Country> [stage 0–8 | tweaks | status | audit]`
(Claude Code: `/customized-page <Country>`). Then follow this file. Paths are from the project root.
`C` = `countries/<Country>/`, `P` = `C/customized-corporate/`.

The rules live in the project files, not here: `AGENTS.md`, `products/customized-corporate/WORKFLOW.md`,
`shared/rules/stages.md`, `shared/rules/*.md`, `products/customized-corporate/rules/*.md`, `C/DOMAIN.md` and
`P/DESIGN.md`. This file only works out **where the job is, what to read for that stage, and where to stop**. If this
file and a rules file disagree, the rules file wins: say so and fix this file. First written 2026-11-19 from the
Pakistan job (page 84403, the first finished Customized page).

## About Customized pages
- **The page:** a **brand-new page** the agent creates, guided by the user. It stays a **Draft** until the user
  publishes; after that, Preview Changes only (as Lunch Talks).
- **The words:** the user's checklist (`rules/customized-checklist.md`, 12 sections), with the mock-up's copy for anything
  it leaves open (`rules/content-notes.md`). There is no existing page.
- **What differs from Lunch Talks:** `rules/deviations.md` (read it first). Anything not listed there follows
  `shared/rules/` unchanged.
- **Reference build:** `countries/Pakistan/customized-corporate/build-page.py`. Reuse the technique (container queries,
  D11 photo hiding, subgrid cards, accordion), never another domain's look.

## Guardrails (every stage, every domain)
- **New page, Draft only.** Save with `kti.save` (`shared/tools/kti-browser.js`): it does
  **Save Draft** while the page is a draft, and refuses a draft save on a published page. **Never Publish, Schedule or change Visibility.**
- **Once the user has published:** **Preview Changes only** (`kti.save` switches to it by
  itself), the user clicks Update. `kti.save` checks the status by REST before every save.
- Save the page's saved content as `P/live-page.html` and commit before every paste. One editor only.
- One browser for the whole job. The user signs in, and enters every password, reCAPTCHA key and 2FA code. Deleting
  anything (forms, media) needs the user's OK each time.
- **Checklist = content; mock-up = look** + copy the checklist leaves open. Never invent proof
  (`shared/rules/content-rules.md` → Honesty).
- Email is always `contact@knowlesti.sg`. Forms are Forminator (the Nigeria form), never WPForms. No logo/menu bar.
- A session the user calls "setup" or "audit" is read-only on the website.
- One session per page: when a page is published, suggest a fresh session for the next one.

## 1. Work out the job (do this first, in a few tool calls)
1. Parse the arguments. Country folder = `countries/<Country>/` (spaces → hyphens). With no country given, ask.
2. Find the state. Check from the **bottom up**: the lowest row that matches wins. If `C/DOMAIN.md` has a post ID, read
   its REST status first (`kti.status`).

| What exists | State | Go to |
|---|---|---|
| no `C/DOMAIN.md`, or no Customized part in it | new domain or new product here | Stage 0 |
| Customized part, but its *First-page decisions* are blank | decisions open | ask them (§3), then Stage 1 |
| no `P/templates/template-*.png` | waiting for mock-ups | ask the user to drop them in `P/templates/` |
| no `P/section-map.md`, or no "Approved" line in it | read mock-ups | Stage 1 |
| section map approved, no `P/page-copy.html` | build | Stage 2 |
| `page-copy.html`, no page post ID in `C/DOMAIN.md` | create the page and paste | Stage 3 |
| post ID, no "Signed off" line in `P/review-notes.md` | review / tweaks | Stage 4 |
| signed off, no `P/image-prompts.md` | photos | Stage 5 |
| `image-prompts.md`, `data-standin=` still in `page-copy.html` | waiting for images | Stage 6 when the user says they're uploaded |
| no `data-standin=` left, REST status `draft` | SEO | Stage 6, then hand off for publishing |
| REST status `publish` | live | Stage 7, then Stage 8. Later tweaks: Preview Changes only |

3. Read the last rows of `P/audit-log.md` if it exists: they say what is saved, what is live, and the open items.
4. Tell the user in one line, e.g. *"Malaysia · Customized: Stage 1 (read mock-ups). Nothing built yet."*, then go on.
5. **`tweaks` argument: a tweak session** (user, 2026-11-24). One session = one numbered tweak list, during Stage 4 or
   after the page is live. Check the page exists (`P/page-copy.html`), then skip the stage table and read only
   `P/DESIGN.md`, the last round in `P/review-notes.md` and the last rows of `P/audit-log.md`. No list in the message →
   ask for it. Run **one** tweak round (§4), log it in `review-notes.md` + one audit row, commit, and stop. The next
   list goes in a fresh tweak session. Quick follow-ups on what this round just changed ("a bit more") stay here.
   Record a sign-off if the user gives one, but never start Stage 5 in a tweak session. (Claude: naming in `CLAUDE.md`.)
   **Learn before you commit** (user, 2026-11-24): sort each item of the list, and write each lasting one down with the date
   where `AGENTS.md` rule 11 says:
   - **one-off** (this page's words or a fix of your own mistake) → `review-notes.md` only;
   - **this product's look on this site** (sizes, spacing, colours, a section's layout) → update `P/DESIGN.md`;
   - **would come up again on the next page or country** (the user said "always" / "never", or it corrects what a rule
     or the builder does by default) → the product's `rules/` or `shared/rules/`, and the builder default if there is one;
   - **unsure** → ask the user in one line, e.g. "Rule for every Lunch Talk, or just this site?".
   End by listing what you wrote and where, so the user can say "no, one-off".

## 2. Each stage: read only this, make this, stop here
Read the matching stage of `products/customized-corporate/WORKFLOW.md` and `shared/rules/stages.md` every time. Read
the other files **only at the stage that needs them** (`shared/rules/token-saving.md`). `R` = `shared/rules/`.

| Stage | Also read | Make | Stop for |
|---|---|---|---|
| 0 Set up country | **`shared/NEW-COUNTRY.md`**, `R/wordpress-rules.md` (Known setup), `R/forminator-form.md`, `rules/form-notes.md` | `python3 -I shared/tools/new-country.py new <Country>` (new country) + `… add-product customized <Country>` (done when `… check` exits 0); the Customized part of `C/DOMAIN.md` (category pages + hub tabs, reviews page, logo); the Customized form; **no page exists yet** check | `DOMAIN.md` complete + the first-page decisions (§3) |
| 1 Read mock-ups | `rules/customized-checklist.md`, `rules/content-notes.md`, `R/content-rules.md`, `rules/deviations.md`, `R/fidelity.md`, `R/layout-rules.md`; the mock-ups top to bottom | `P/section-map.md` (transcribed copy + *Corrections*, real reviews picked, 10 FAQ answers from KTI's published info, open questions with defaults), `P/DESIGN.md` (first page of the domain) | the user approves `section-map.md` (or the kickoff said "use defaults") |
| 2 Build | `R/design-rules.md`, `R/footer.md`, `rules/form-notes.md`, `P/DESIGN.md`, the closest `build-page.py` | the Forminator form if the domain has none; `P/build-page.py` → `P/page-copy.html` with stand-ins | built and checked |
| 3 Put on website | `products/customized-corporate/WORKFLOW.md` → Stage 3, `R/wordpress-rules.md` (Pasting) | the page (first time: title = H1, 100% Width, title bar Hide, footer No, Show First Featured Image No, **Save Draft**, post ID → `C/DOMAIN.md`); pasted, `kti.saveDraft`, preview | the user reviews the preview |
| 4 Review / tweaks | `P/review-notes.md` | tweak rounds (§4); `review-notes.md` | layout signed off |
| 5 Photos | `R/image-prompt-rules.md`, `rules/customized-checklist.md` → Photos | `P/image-prompts.md` (ratios **measured** at 820 / 1024 / 1280 / 1440 / 1920 px; safe areas; people as medium shots; ChatGPT only generates) | the images are in the Media Library |
| 6 Final photos + SEO | `R/wordpress-rules.md` (Yoast + featured image), `rules/customized-checklist.md` → SEO | final images (alt text), Yoast, `_thumbnail_id`, Media Library alt text (ask first), no `data-placeholder` left, `kti.saveDraft` | **the user publishes** |
| 7 Live check | `shared/rules/stages.md` → Stage 7 | `kti.check()` on the live URL (logged out) + the 5-width layout check; the user's form test is independent (it holds up nothing) | final sign-off |
| 8 Learn | `shared/rules/stages.md` → Stage 8 | rules, `retro.md`, `shared/ideas.md`, commit | — |
| audit | `P/audit-log.md`, git history | read-only: rebuild = `page-copy.html`? REST content sha = `page-copy.html`? `kti.check()` on preview or live. Append an *Audit check* section + open items to `audit-log.md` | — |

## 3. A new country: what changes from Pakistan
Pakistan is the finished reference build. Reuse its **code and behaviour**, never its **look**.
- **Ask the first-page decisions in one message** (the Customized part of `shared/DOMAIN-TEMPLATE.md`), record the
  answers in `C/DOMAIN.md`. On Pakistan the checklist, the form and the footer all changed after the first build:
  asking first avoids that rebuild.
- **`P/DESIGN.md`:** write a new one from this domain's own mock-ups (Pakistan's is the model for the *format*: palette,
  icon rotation, headings, motifs, one row per section). Sample colours from the PNGs.
- **`build-page.py`:** start from `products/customized-corporate/tools/starter-build.py`, and take the techniques from
  `countries/Pakistan/customized-corporate/build-page.py`. Change, in this order:
  1. constants: `SITE`, `COURSES`, `FORM_ID`, `YEAR`, `TAB` (hub tab hashes), stand-ins `S_*`, final images `F_*`, alt `A_*`;
  2. the palette (`.ct-page{--gd…}` CSS variables), fonts (what the site already loads), container-query breakpoints
     (from the page column width at Stage 0);
  3. the signature motifs and section layouts from the section map's *Keep* lines;
  4. content lists: hero strip, example quotes, approach, fit, journey, `topics` (real category pages or hub tabs),
     `plans`, testimonials (word for word + logo + date), `FAQS` (10), CTA `bens`;
  5. the map block (below) and the footer localisation (`shared/rules/footer.md`: `quick`, `cats`, logo, description,
     © line).
  Then `grep -i pakistan build-page.py` must return nothing.
- **Map:** from `C/map/` (Stage 0). In `build-page.py` point `MAP` at `C/map/<country>-map.json`, match its key names,
  list the pins this page shows in `LBL`, set `LON0`, `LAT0`, `K` and the `CX` latitude from its `bbox` / `mid_lat`, and
  place the labels by hand. The location count line uses the country's own regions. Render-check with `rsvg-convert`.
- **Form:** export Pakistan **84407** (or Nigeria 8531), localise it (`shared/rules/forminator-form.md`), import. The user
  adds the reCAPTCHA keys.
- **Image prompts:** the mock-up's own photo for each slot, with this country's people, dress and places
  (`C/DOMAIN.md` → *Photo style*). ChatGPT project
  `KTI - <Country>`.
- **Anything in the rules marked "Pakistan (…)" or "ask on the next domain"** is a question for the user, not a rule.

## 4. Tweak round (one per batch; the user sends 3+ items at once)
```bash
S=<scratch dir>; P=countries/<Country>/customized-corporate
python3 -I $P/build-page.py $S/new.html
python3 -I shared/tools/mkdiff.py $P/page-copy.html $S/new.html > $S/diff.json
python3 -I shared/tools/pack.py $S/diff.json      # prints gz-b64 + sha
```
In the editor tab (install `shared/tools/kti-browser.js` once per site origin, see its header):
`eval(localStorage.ktiTools); await kti.apply("<gz-b64>", {expectId: <post ID>})`: Save Draft on a draft page,
Preview Changes on a published one (the user clicks Update).

Before applying, save the current saved content as `P/live-page.html` (`kti.backup('code')`) and
commit. When the result says `pasted` and `saved` (or `preview`) are true, `mv $S/new.html $P/page-copy.html`. Check with
compact JSON at the widths the user asked for (quick = one width, full = 320/375/768/1440/1920); screenshots only when
the look itself is the question. Add one `P/audit-log.md` row with the new sha and **draft saved** / **preview only** /
**live**.

## 5. When the user gives a new rule or correction
Write it down straight away with the date, where `AGENTS.md` rule 11 says. Only routing or stage order belongs in this
file.

## 6. End of every turn
Say what changed on the website (**draft saved**, **preview only** or **live**), the sha of what is in the editor, and
the next checkpoint the user owes.
