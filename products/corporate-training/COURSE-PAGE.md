# Course page job (any country, any course, any agent)

**Start a job** by telling the agent: `Course page job: <Country> <course-slug> [step 0–7 | tweaks | status | audit]`
(Claude Code: `/course-page <Country> <course-slug>`). Then follow this file.

The rules live in the project files, not here: `AGENTS.md`, `WORKFLOW.md`, `rules/*.md`, the sister projects' rules,
`countries/<Country>/DOMAIN.md` and `DESIGN.md`. This file only works out **where the job is, what to read for that
step, and where to stop**. If this file and a rules file disagree, the rules file wins: say so and fix this file.
Written 2026-11-20, before the first course page was built: fix it with what the first job (Pakistan ·
21st Century Skills) teaches.

## Guardrails (every step, every domain)
- **Each course is staged on its own live course page** (user, 2026-11-20). 21st Century Skills is the domain's *course
  staging page* (slug `21st-century-skills-in-the-workplace-training-course-in-<country>`, ID in `DOMAIN.md`); every other
  course uses its own page (`DOMAIN.md` → *Course pages*), never the 21st Century Skills one. Back the page up before the first paste (`ctcBackup` → `tools/unpack.py`)
  and before every later overwrite. Save with **Preview Changes only** (`ltApply` / `ltPasteFull` / `ltPreview`).
  **Never click Update or Publish, never change Visibility or the slug.** The user clicks Update (user, 2026-11-20).
  Check the page's REST status first (`ctcStatus`).
- Old page content is deleted only when the user asks, and only after it is backed up.
- One browser, one editor on the page. The user signs in and enters every password, reCAPTCHA key and 2FA code.
  Deleting anything (forms, media, revisions) needs the user's OK each time.
- **Checklist = content** (`rules/course-checklist.md`); **template = look** + copy the checklist leaves open.
  Never invent proof or prices (`rules/content-rules.md`).
- Email is always `contact@knowlesti.sg`. The form is the Nigeria form (Forminator), never WPForms. No logo/menu bar.
- The site header and footer are shared by every page: report problems, change them only with the user's OK.
- A session the user calls "setup" or "audit" is read-only on the website.
- One session per course page: when the user has clicked Update, suggest a fresh session for the next course.

## 1. Work out the job (do this first, in a few tool calls)
1. Parse the arguments. Country folder `C` = `countries/<Country>/` (spaces → hyphens). Course folder `P` =
   `C/<course-slug>/`, the slug in lowercase-hyphens, short (`21st-century-skills`, not the full page slug).
   No country → ask. No course → list the rows of `C/DOMAIN.md` → *Course pages* and ask which one (or a new one).
2. Find the state. Check from the **bottom up**: the lowest row that matches wins. If the *Course pages* row has a post
   ID, read its REST status first (`ctcStatus(<ID>)`).

| What exists | State | Go to |
|---|---|---|
| no `C/DOMAIN.md` | new domain | Step 0 |
| DOMAIN.md, but *First-page decisions* blank, or `tools/new-country.py check <Country>` exits 1 | domain setup open | finish Step 0 / ask the decisions (§3) |
| no `P/templates/template-*.png` | waiting for templates | ask the user for them; on a domain that already has a finished course page, ask whether this course reuses `DESIGN.md` with no templates of its own |
| no `P/course.json`, or no "Approved" line at the top of `P/section-map.md` | intake | Step 1 |
| approved, no `P/page-copy.html` | build | Step 2 |
| `page-copy.html`, no "Signed off" line in `P/review-notes.md` | review / tweaks | Step 3 |
| signed off, no `C/image-prompts.md` (the domain's first course) | image prompts | Step 4 |
| `data-standin=` in `page-copy.html`, *Country image library* in DOMAIN.md still empty | waiting for images | remind the user; Step 5 when they're uploaded |
| `data-standin=` in `page-copy.html`, library filled | final images + SEO | Step 5 |
| no `data-standin=`, REST content sha ≠ `page-copy.html` sha | waiting for the user's **Update** | say so and stop |
| REST content sha = `page-copy.html`, no *Live sweep* row in `P/audit-log.md` | live | Step 6, then Step 7 |

3. Read the last rows of `P/audit-log.md` if it exists: they say what is in the preview, what is live, and the open items.
4. Tell the user in one line, e.g. *"Pakistan · 21st-century-skills: Step 1 (intake). Course page not found yet."*, then go on.

## 2. Each step: read only this, make this, stop here
Read the matching section of `WORKFLOW.md` for every step. Read the other files **only at the step that needs them**
(`../Lunch Talks/rules/token-saving.md`). `LT` = `../Lunch Talks`, `CCT` = `../Customized Corporate Training`.

| Step | Also read | Make | Stop for |
|---|---|---|---|
| 0 Domain setup | **`../_shared/NEW-COUNTRY.md`** (N1–N8), `DOMAIN-TEMPLATE.md`, `LT/rules/wordpress-rules.md` (Known setup), `rules/forminator-form.md` | `python3 -I tools/new-country.py new <Country> --page <course-slug>` (done when `… check <Country>` exits 0); DOMAIN.md site facts **and per-country content** (prices, vision, sectors, contact details, top 6 categories); the course form | DOMAIN.md complete + the first-page decisions (§3) |
| 1 Intake | `rules/course-checklist.md`, `rules/content-rules.md`, `rules/deviations.md`, `rules/fixed-content.json`, `LT/rules/fidelity.md`, `LT/rules/layout-rules.md`; the templates top to bottom | the *Course pages* row (title, URL, post ID, status); backup of the old page content; `section-map.md` (template sections → the 28 checklist sections, transcribed copy + *Corrections*, Keep / Simplify / Add, `IMG-xx` slots, open questions with defaults); `course.json` passing `tools/check-course.py`; first course of the domain: `DESIGN.md`, the fixed-content wording, map data | the user approves `section-map.md` + `course.json` |
| 2 Build | `LT/rules/design-rules.md`, `LT/rules/wordpress-rules.md` (Pasting, Page settings), `LT/rules/footer.md`, `CCT/rules/customized-checklist.md` → Styling rules, `DESIGN.md` | first course: `C/build-course.py`; then `page-copy.html` with stand-ins; old builder content → one Code Block; `ltPasteFull`; preview | the user reviews the preview |
| 3 Review / tweaks | `P/review-notes.md` | tweak rounds (§4); `review-notes.md` (matches / differs on purpose / needs fix) | layout signed off (`Signed off: <date> (user)`) |
| 4 Image prompts (once per domain) | `LT/rules/image-prompt-rules.md`, `CCT/rules/customized-checklist.md` → Photos, `rules/course-checklist.md` → Images | `C/image-prompts.md` (every slot of the image library, ratios **measured** at 820 / 1024 / 1440 / 1920 px, safe areas, people as medium shots) | the images are in the Media Library |
| 5 Images, SEO | `LT/rules/wordpress-rules.md` (Yoast + featured image), `rules/course-checklist.md` → SEO | final images (alt text), Yoast, `_thumbnail_id`, Media Library alt text (ask first, once per domain), no `data-placeholder` left, test enquiry (first course of the domain), `ltApply` → preview | **the user clicks Update** |
| 6 Live sweep | WORKFLOW Step 6 | `ctcCheck()` on the live URL (logged out, cache-buster) + layout numbers at 320 / 375 / 768 / 1440 / 1920 | final sign-off |
| 7 Learn | — | new rules into the right file, `audit-log.md` rows, 3–5 line `retro.md` | — |
| audit | `P/audit-log.md`, `P/backups/` | read-only: rebuild = `page-copy.html`? `check-course.py` passes? REST content sha = `page-copy.html`? `ctcCheck()` on preview or live. Append an *Audit check* section + open items to `audit-log.md` | — |

## 3. A new domain, or a new course on a known domain
- **New course, known domain (the usual job):** `DESIGN.md`, `build-course.py`, the per-country content and the image
  library already exist. The job is Step 1 (find the page, back it up, write `course.json`), Step 2 (run the builder,
  paste), Step 3, Step 5 (SEO; the images are already in the library), Step 6. Don't re-read the templates of another
  course, and don't re-ask the first-page decisions.
- **New domain:** ask the first-page decisions in one message (table in `DOMAIN-TEMPLATE.md`), record them in DOMAIN.md.
  Write `DESIGN.md` from this domain's own templates. Start `build-course.py` from the first finished course builder
  (none yet: until then from `CCT/countries/Pakistan/customized-corporate-training/build-page.py`, which has the hero,
  map, reviews, FAQ accordion and footer techniques). Reuse code and behaviour, never another domain's look; afterwards
  `grep -i <other country>` in the builder must return nothing.
- **Map:** if `C/` has no `<country>-map.json`, follow the map steps in `CCT/CUSTOMIZED-PAGE.md` §3
  (`LT/tools/make-map-data.py` with a `map-config.json`, check every Nominatim hit).
- **Anything in `rules/` marked "(default, check on the first page)" or "ask on the next domain"** is a question for
  the user, not a rule.

## 4. Tweak round (one per batch; the user sends 3+ items at once)
```bash
S=<scratch dir>; C=countries/<Country>; P=$C/<course-slug>
python3 -I tools/check-course.py $P/course.json          # content still passes the checklist
python3 -I $C/build-course.py <course-slug> $S/new.html
python3 -I tools/linediff.py $P/page-copy.html $S/new.html > $S/diff.json   # same format as mkdiff.py, instant on big rebuilds
python3 -I "../Lunch Talks/tools/pack.py" $S/diff.json      # prints gz-b64 + sha
```
After a redesign, `python3 -I tools/prune-css.py $C/build-course.py $S/new.html` drops CSS rules no longer used, then rebuild (2026-11-20). Then `python3 -I tools/list-margins.py $C/build-course.py $S/new.html` so margins on list classes beat the theme's list reset, and rebuild.
Send the packed diff in checked 1100-character slices (`CLAUDE.md`). In the editor tab (install the helpers once per site origin, see each file's header):
`eval(localStorage.ltTools); eval(localStorage.ctcTools); await ltApply("<gz-b64>")` (Preview Changes; the user clicks Update).

WordPress strips `url(data:…)` from inline `style=""` attributes (custom properties like `--i:3` survive): put images
in the page's `<style>` block, never in a `style` attribute (2026-11-20).

Before applying, back up the current editor content (`ctcBackup()` → `tools/unpack.py` → `P/backups/backup-<date>[b,c…].html`).
When the result says `pasted` and `preview` are true, `mv $S/new.html $P/page-copy.html`. Check with JavaScript in the
preview tab that returns compact JSON at the widths the user asked for (quick = one width, full =
320/375/768/1440/1920); screenshots only when the look itself is the question. Add one `audit-log.md` row with the
backup name, the new sha and **preview only** / **live**.

A change to a **Fixed** or **per-country** text changes every course page of the domain on its next rebuild: say so,
and list the other course pages that now differ from their live version.

## 5. When the user gives a new rule or correction
Write it down straight away with the date. Every domain → `rules/*.md`. Fixed text → `rules/fixed-content.json`.
This domain's look → `C/DESIGN.md`. A site fact or per-country text → `C/DOMAIN.md`. This course only →
`P/course.json` or `P/section-map.md`. Only routing or step order belongs in this file.

## 6. End of every turn
Say what changed on the website (**preview only** or **live**), the sha of what is in the editor, and the next
checkpoint the user owes.
