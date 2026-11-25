# Course page job (any country, any agent)

**Start a job** by telling the agent: `Course page job: <Country> [stage 0–8 | tweaks | status | audit]`
(Claude Code: `/course-page <Country>`). Then follow this file. Paths are from the project root.
`C` = `countries/<Country>/`, `P` = `C/corporate-training/`.

The rules live in the project files, not here: `AGENTS.md`, `products/corporate-training/WORKFLOW.md`,
`shared/rules/stages.md`, `shared/rules/*.md`, `products/corporate-training/rules/*.md`, `C/DOMAIN.md` and
`P/DESIGN.md`. This file only works out **where the job is, what to read for that stage, and where to stop**. If this
file and a rules file disagree, the rules file wins: say so and fix this file. Written 2026-11-20; updated 2026-11-21
for the new layout (one template page per country).

## About course pages
- **The page:** each domain's live *21st Century Skills in the Workplace Training Course in <Country>* page (the
  *course staging page*), rebuilt in place. Slug `21st-century-skills-in-the-workplace-training-course-in-<country>` on
  every domain; the post ID is in `C/DOMAIN.md` (Pakistan: **83811**).
- **The words:** the user's checklist (`rules/course-checklist.md`, *Course Page Template*, 28 sections, based on the UAE
  page ae.knowlesti.com 89481) + the old page's course facts + mock-up copy for gaps (`rules/content-notes.md`).
- **What differs from the other products:** `rules/deviations.md` (read it first). Anything not listed there follows
  `shared/rules/` unchanged; Customized's *Styling rules from the Pakistan review* and *Photos*
  (`products/customized-corporate/rules/customized-checklist.md`) apply too.
- **Reference build:** `countries/Pakistan/corporate-training/build-page.py` (the first finished course page). Reuse its
  technique, never another domain's look.

## Where the words live
A course page is long, and most of its text is the same on every site, so it is written once and reused:

| Kind (checklist tag) | Lives in | Written | Example |
|---|---|---|---|
| **Fixed** | `products/corporate-training/fixed-content.json` (all domains) | once, on the first approved course page | the 6 reasons, the 4 formats, the agenda break times, 7 of the 10 FAQ answers |
| **Per country** | `C/DOMAIN.md` (country part + Corporate Training Courses part), `P/DESIGN.md`, `C/map/`, the image library | once per domain | prices + currency, national vision, key sectors, contact details, cities, reviews, photos |
| **Per course** | the *Course facts* JSON block at the end of `P/section-map.md` | Stage 1 | subtitle, outcomes, framework, 10 modules = agenda sessions, scenarios, 3 FAQ answers |

`P/build-page.py` reads all three and writes `P/page-copy.html`.

## Guardrails (every stage, every domain)
- **Preview Changes only** (`kti.save` / `kti.apply` / `kti.pasteFull`). **Never click Update or Publish, never change
  Visibility or the slug.** The user clicks Update (user, 2026-11-20; overrides the checklist's "publish every update
  right away"). Check the page's REST status first (`kti.status`).
- Save the page's content as `P/live-page.html` and commit before the first paste and before every later overwrite.
  Old page content is deleted only when the user asks.
- One browser, one editor on the page. The user signs in and enters every password, reCAPTCHA key and 2FA code.
  Deleting anything (forms, media, revisions) needs the user's OK each time.
- **Checklist = content; mock-up = look** + copy the checklist leaves open. Never invent proof or prices
  (`shared/rules/content-rules.md`).
- Email is always `contact@knowlesti.sg`. The form is the Nigeria form (Forminator), never WPForms. No logo/menu bar.
- The site header and footer are shared by every page: report problems, change them only with the user's OK.
- A session the user calls "setup" or "audit" is read-only on the website.

## 1. Work out the job (do this first, in a few tool calls)
1. Parse the arguments. Country folder = `countries/<Country>/` (spaces → hyphens). No country → ask.
2. Find the state. Check from the **bottom up**: the lowest row that matches wins. If `C/DOMAIN.md` has the post ID, read
   its REST status first (`kti.status(<ID>)`).

| What exists | State | Go to |
|---|---|---|
| no `C/DOMAIN.md`, or no Corporate Training Courses part in it | new domain or new product here | Stage 0 |
| decisions blank, or `shared/tools/new-country.py check` exits 1 | setup open | finish Stage 0 / ask the decisions (§3) |
| no `P/templates/template-*.png` | waiting for mock-ups | ask the user for them |
| no "Approved" line at the top of `P/section-map.md`, or no *Course facts* block | read mock-ups | Stage 1 |
| approved, no `P/page-copy.html` | build | Stages 2–3 |
| `page-copy.html`, no "Signed off" line in `P/review-notes.md` | review / tweaks | Stage 4 |
| signed off, `P/image-prompts.md` missing or without an `IMG-01` block (backdrop prompts may be there already) | photos | Stage 5 |
| `data-standin=` in `page-copy.html`, *Image library* in `C/DOMAIN.md` still empty | waiting for images | remind the user; Stage 6 when they're uploaded |
| `data-standin=` in `page-copy.html`, library filled | final photos + SEO | Stage 6 |
| no `data-standin=`, REST content sha ≠ `page-copy.html` sha | waiting for the user's **Update** | say so and stop |
| REST content sha = `page-copy.html`, Status not "Live, checked" | live | Stage 7, then Stage 8 |

3. Read the last rows of `P/audit-log.md` if it exists: they say what is in the preview, what is live, and the open items.
4. Tell the user in one line, e.g. *"Pakistan · course page: Stage 6. Waiting for your Update."*, then go on.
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
Read the matching stage of `products/corporate-training/WORKFLOW.md` and `shared/rules/stages.md` every time. Read the
other files **only at the stage that needs them** (`shared/rules/token-saving.md`). `R` = `shared/rules/`,
`CC` = `products/customized-corporate/rules/`.

| Stage | Also read | Make | Stop for |
|---|---|---|---|
| 0 Set up country | **`shared/NEW-COUNTRY.md`**, `R/wordpress-rules.md` (Known setup), `R/forminator-form.md`, `rules/form-notes.md` | `python3 -I shared/tools/new-country.py new <Country>` (new country) + `… add-product courses <Country>` (done when `… check` exits 0); the Corporate Training Courses part of `C/DOMAIN.md` (prices, top 6 categories, page target); the course form | `DOMAIN.md` complete + the first-page decisions (§3) |
| 1 Read mock-ups | `rules/course-checklist.md`, `rules/content-notes.md`, `R/content-rules.md`, `rules/deviations.md`, `fixed-content.json`, `R/fidelity.md`, `R/layout-rules.md`; the mock-ups top to bottom | `P/live-page.html`; `P/section-map.md` (28 checklist sections, transcribed copy + *Corrections*, open questions with defaults) with its *Course facts* block; first course of the domain: `P/DESIGN.md`, the fixed-content wording | the user approves `section-map.md` |
| 2 Build | `R/design-rules.md`, `R/footer.md`, `CC/customized-checklist.md` → Styling rules, `P/DESIGN.md` | `P/build-page.py` → `P/page-copy.html` with stand-ins | built and checked |
| 3 Put on website | `products/corporate-training/WORKFLOW.md` → Stage 3, `R/wordpress-rules.md` (Pasting, Page settings) | `P/live-page.html` committed; old builder content → one Code Block; `kti.pasteFull`; preview | the user reviews the preview |
| 4 Review / tweaks | `P/review-notes.md` | tweak rounds (§4); `review-notes.md` | layout signed off (`Signed off: <date> (user)`) |
| 5 Photos (once per domain) | `R/image-prompt-rules.md`, `CC/customized-checklist.md` → Photos, `rules/course-checklist.md` → Images | `P/image-prompts.md` (every slot of the image library, ratios **measured** at 820 / 1024 / 1280 / 1440 / 1920 px, safe areas, people as medium shots) | the images are in the Media Library |
| 6 Final photos + SEO | `R/wordpress-rules.md` (Yoast + featured image), `rules/course-checklist.md` → SEO | final images (alt text), Yoast, `_thumbnail_id`, Media Library alt text (ask first, once per domain), no `data-placeholder` left, `kti.apply` → preview | **the user clicks Update** |
| 7 Live check | `shared/rules/stages.md` → Stage 7 | `kti.check()` on the live URL (logged out, cache-buster) + the 5-width layout check; the user's form test is independent (it holds up nothing) | final sign-off |
| 8 Learn | `shared/rules/stages.md` → Stage 8 | rules, `retro.md`, `shared/ideas.md`, commit | — |
| audit | `P/audit-log.md`, git history | read-only: rebuild = `page-copy.html`? REST content sha = `page-copy.html`? `kti.check()` on preview or live. Append an *Audit check* section + open items to `audit-log.md` | — |

## 3. A new domain
- **Ask the first-page decisions in one message** (the Corporate Training Courses part of `shared/DOMAIN-TEMPLATE.md`),
  record them in `C/DOMAIN.md`.
- Write `P/DESIGN.md` from this domain's own mock-ups. Start `build-page.py` from
  `products/corporate-training/tools/starter-build.py`; take techniques from `countries/Pakistan/corporate-training/build-page.py`. Reuse code and behaviour, never another domain's look;
  afterwards `grep -i <other country>` in the builder must return nothing.
- **Map:** from `C/map/` (Stage 0). The builder lists the pins this page shows (`CITIES`).
- **Anything in the rules marked "(default, check on the first page)" or "ask on the next domain"** is a question for
  the user, not a rule.

## 4. Tweak round (one per batch; the user sends 3+ items at once)
```bash
S=<scratch dir>; P=countries/<Country>/corporate-training
python3 -I $P/build-page.py $S/new.html
python3 -I shared/tools/mkdiff.py $P/page-copy.html $S/new.html > $S/diff.json
python3 -I shared/tools/pack.py $S/diff.json      # prints gz-b64 + sha
```
After a redesign, `python3 -I shared/tools/prune-css.py $P/build-page.py $S/new.html` drops CSS
rules no longer used, then rebuild. Then `python3 -I shared/tools/list-margins.py $P/build-page.py
$S/new.html` so margins on list classes beat the theme's list reset, and rebuild.
Send the packed diff in checked 1100-character slices (`CLAUDE.md`). In the editor tab (install `shared/tools/kti-browser.js` once per site
origin, see its header): `eval(localStorage.ktiTools); await kti.apply("<gz-b64>", {expectId: <post ID>})` (Preview
Changes; the user clicks Update).

WordPress strips `url(data:…)` from inline `style=""` attributes (custom properties like `--i:3` survive): put images in
the page's `<style>` block, never in a `style` attribute (2026-11-20).

Before applying, save the current editor content as `P/live-page.html` (`kti.backup()` →
`shared/tools/unpack.py`) and commit. When the result says `pasted` and `preview` are true,
`mv $S/new.html $P/page-copy.html`. Check with compact JSON at the widths the user asked for (quick = one width, full =
320/375/768/1440/1920); screenshots only when the look itself is the question. Add one `P/audit-log.md` row with the new
sha and **preview only** / **live**.

A change to a **fixed** or **per-country** text changes the course page of every domain on its next rebuild: say so.

## 5. When the user gives a new rule or correction
Write it down straight away with the date, where `AGENTS.md` rule 11 says. This course only → the *Course facts* block or
the rest of `P/section-map.md`. Only routing or stage order belongs in this file.

## 6. End of every turn
Say what changed on the website (**preview only** or **live**), the sha of what is in the editor, and the next
checkpoint the user owes.
