# Retro · Pakistan · fear-of-networking (2026-11-20)

- **Slow:** the first full paste. 31 KB of gzip+base64 had to be sent by hand in 4 sha-checked chunks, because the pane can't reach a local server. Tweaks via `ltApply` diffs were cheap.
- **Broke:** two CSS specificity bugs went unnoticed until review: the colour helpers lost to component defaults (everything orange), and `.lt-page ul/ol{margin:0;padding:0}` cancelled list components' spacing (facts strip, framework, timeline). Both are now in `DESIGN.md` → Build note. Next build: scope helpers and list spacing as `.lt-page .x` from the start.
- **Broke:** the user's first Update didn't save the post (cause unknown; the editor tab never reloaded with "Page updated"). Meanwhile the preview POSTs had already pushed the Yoast and Avada meta live (`rules/wordpress-rules.md`). After any Update, check REST `modified` + `fusion_code`, not just the title.
- **Change next time:** measure the photo slots at 800/1440/1920 before writing prompts (done here; gave the safe areas). The 1440px window gives a ~1095px column on this side-header site, so the first breakpoint is 1000px.

---

## Full session audit (2026-11-20, on request)

Folded in from the former `session-audit.md` (2026-11-21). One session took the page from an unfinished Step 0 to a
live page (Steps 0–7). This part looks back at the whole session: what it cost, what went wrong, and what to change so
the next Lunch Talk is cheaper and smoother. The step-by-step record is in `audit-log.md`.
Token figures below are **rough estimates** from the size of what passed through the conversation, not measured numbers.

---

### 1. Where the effort went

| # | Item | What happened | Rough cost | Avoidable? |
|---|---|---|---|---|
| 1 | **Long single session** | Steps 0–7 plus 4 review rounds in one conversation; every message re-sends the whole history | the largest hidden cost (grows with every turn) | **Yes**: split into phases (§3, A1) |
| 2 | **First full paste** | 118 KB page → 31 KB gzip+base64, read back and hand-typed into the browser in 4 sha-checked chunks | ~50k tokens (read + write) | **Mostly**: a direct path from disk to the editor (§3, T1) |
| 3 | **Reading Qatar's `build-page.py`** | read in full (78 KB) as the starting point | ~40k tokens | **Yes**: shared build module (§3, T2) |
| 4 | **Writing Pakistan's `build-page.py`** | ~780 lines, of which about half (helpers, Avada overrides, Forminator CSS, footer, JS, map projection) is the same as Qatar's | ~25k output tokens | **Half**: shared module (T2) |
| 5 | **Two late CSS bugs** | colour helpers lost to component defaults (all cards orange); `.lt-page ul/ol` reset cancelled list spacing | 3 extra paste + check rounds | **Yes**: fixed once in the shared base (T2) |
| 6 | **Screenshots that showed the wrong place** | ~8 screenshots repeated the hero because `scrollIntoView` used the page's smooth scrolling | ~8 wasted images | **Yes**: an instant-scroll helper (T3) |
| 7 | **Measurement code re-sent** | the same ~1.5 KB overflow/rows check pasted into ~12 calls | ~10k tokens | **Yes**: keep it in `lt-browser-helpers.js` (T3) |
| 8 | **Forminator export/import by trial** | 6 calls to find the right AJAX action names; the localised form JSON (8 KB) typed twice because a variable didn't survive between calls | ~12k tokens | **Yes**: documented helper (T4) |
| 9 | **Backup of the staging post** | 11 KB of shortcodes hand-copied to disk; a local receiver was tried first and blocked by the browser | ~10k tokens | **Mostly**: same fix as #2 (T1) |
| 10 | **Missing offline build** | `DOMAIN.md` said an offline run had built the page, but `build-page.py` / `staging-copy.html` were not on disk; the job restarted at Step 1 | a whole earlier session's work lost | **Yes**: commit the project to git (A2) |
| 11 | **Update that didn't save** | the user's first Update left the post unchanged (cause unknown); found only by checking REST | one extra round | Partly: the check now catches it (rule added) |
| 12 | **Viewport sweeps** | 5 widths × (resize + reload + wait + measure) in long batches, run 3 times | moderate | Partly: one helper call per width (T3) |

### 2. What went well (keep doing it)
- **Diff tweaks** (`mkdiff.py` + `ltApply`): rounds 1–2 sent 0.1–9 KB instead of the full page, with sha checks every time.
- **Compact JSON checks** instead of screenshots for layout (row counts, overflow, gaps). Screenshots only for the look.
- **Measuring the photo slots before the prompts**: the 4 images came back at the right sizes, with faces in the safe areas, first time.
- **Batched user tweaks**: 4 items in round 1, 2 in round 2. Each round costs the same fixed overhead whatever its size.
- **Step 0 facts checked on the site** (REST, SMTP page) and written straight into `DOMAIN.md`, so later steps never re-asked.
- **Verifying after Update** caught the update that didn't save before anyone assumed the page was live.

---

### 3. Recommendations

#### For the user (biggest savings first)
- **A1 · Split the job into 3 sessions, not 1.** Each session starts small, so later messages cost far less:
  1. *Setup + intake*: Step 0 (if needed) and Step 1 → ends with the approved `section-map.md`.
  2. *Build + review*: Steps 2–3 → ends with "layout signed off".
  3. *Images + publish*: Steps 4–7 → ends live.
  The files on disk carry everything between sessions (`LUNCH-TALK.md` already works out the step from them).
- **A2 · Commit the project to git after each step.** The repository has **no commits at all**, so nothing protected the
  offline run's files. One commit per step makes losses like #10 impossible and gives a clean diff for review.
- **A3 · Send all tweaks for a page in as few lists as possible**, as you did. Say "quick check" (one width, numbers only)
  or "full check" (5 widths) so the agent doesn't over-check.
- **A4 · Decide the hero up front.** Both review rounds started with the hero (pills, then badges, then spacing). A line
  in `DESIGN.md` like "hero: text + photo only, no floating badges or pills" would have saved a round. It is now recorded
  there for Pakistan; worth adding as a default for new domains.
- **A5 · Click Update from the in-app editor tab, or ask the agent to.** The agent now checks REST after every Update
  either way.

#### For the tooling (one-time fixes that pay back on every page)
- **T1 · A direct path from disk to the editor (removes #2 and #9).** Two options to try, cheapest first:
  - *Clipboard bridge*: a script copies the packed file to the system clipboard, and the editor tab reads it with
    `navigator.clipboard.readText()`. Needs one test in the Claude browser pane (clipboard permission).
  - *WordPress REST with an Application Password*: a Python script creates the **autosave** (`/wp/v2/pages/<ID>/autosaves`),
    which is the same as Preview Changes, and reads the backup. **You** create the Application Password and put it in a
    local, git-ignored file; the agent never types or sees it in chat (rule 10). It must never call the plain page
    endpoint, which would publish.
- **T2 · Shared build module `tools/lt_build.py` (removes #3, half of #4, and #5).** Move the parts every domain shares into
  one file: icon set, helpers (`img`, `band`, `head`, `ext`), the Avada full-width overrides, the base CSS with the two
  specificity fixes built in, the Forminator CSS (palette from variables), the footer, the FAQ/scroll JS and the map
  projection. A country's `build-page.py` then holds only its palette, motifs, section markup and content (about 300 lines).
- **T3 · More browser helpers in `lt-browser-helpers.js` (removes #6, #7, most of #12).**
  - `ltGo('#lt-x')`: instant scroll before a screenshot.
  - `ltCheck()`: one compact JSON (sideways scroll, overflow, row counts per grid, H1 count, stand-ins, FAQ state, image
    sources, section gaps), stored in `localStorage` on the site's origin like `ltTools`.
  - `ltSlots()`: photo slot sizes and ratios for Step 4.
- **T4 · Forminator helper + notes (removes #8).** Record in `rules/forminator-form.md`: export via
  `forminator_load_export_form_popup` (nonce `forminatorData.formExportNonce`, JSON inside the popup's `.val(JSON.stringify(…))`
  script), import via `forminator_save_import_form_popup` (nonce from the Import button's `data-nonce`, field
  `importable`). Keep big JSON in `window._x` so it survives between calls.
- **T5 · A `check` for the talk folder.** Extend `new-country.py check` (or a small `tools/lt-check.py`) to flag a
  `DOMAIN.md` that says something was built when `build-page.py` / `staging-copy.html` aren't on disk.

#### For the agent (rules to add to `rules/token-saving.md`)
- Read a reference `build-page.py` **in parts** (helpers, CSS, one section) rather than whole, until T2 exists.
- Never retype data the browser already holds: keep it in `window.*` or `localStorage` and pass it between tabs only once.
- Use `behavior:'instant'` for every scroll in checks; take screenshots at 0.5 scale and only when the look is the question.
- After **any** Update, verify REST `modified` and the `fusion_code` sha before saying the page is live (already added to
  `wordpress-rules.md`).
- From a sandboxed shell, `curl` to the site returns Cloudflare 404 pages: check URLs from the browser instead.

---

### 4. Suggested order
1. **A2** (git commit) now: free and protects everything.
2. **T3 + T4**: small, done in one short session, used on every page.
3. **T2**: one focused session (refactor Qatar + Pakistan onto the shared module, rebuild both, compare the sha of the
   output with today's `staging-copy.html`, so nothing changes on the sites).
4. **T1**: try the clipboard bridge first; the Application Password route only if you're happy to create one.
5. **A1** from the next page on.
