# Ideas — "next time" items, with a status

Every *Next time* line of a `retro.md` either becomes a rule straight away or comes here. **Read the open items at the
start of Stage 0.** When an item is done, set its status and say where it landed.
Status: **open** · **planned** (with where) · **done** (with where) · **dropped** (with why).
Started 2026-11-21 from the retros of Qatar Lunch Talks (2026-11-18), Pakistan Customized (2026-11-19), Pakistan Lunch
Talks (2026-11-20, with its session audit) and the stage-by-stage review.

| # | Idea | From | Status |
|---|---|---|---|
| 1 | Commit the project to git, once per checkpoint, so no work is lost (the missing offline build) | LT Pakistan audit A2 | **done** 2026-11-21: first commit 691afca; `AGENTS.md` rule 14 |
| 2 | One session per stage group (setup + read mock-ups · build + review · photos + publish) instead of one long session | LT Pakistan audit A1 | **done** 2026-11-21: three sessions per page (Intake · Build + review · Photos + live), `CLAUDE.md` → Sessions in the Claude app |
| 3 | Ask the first-page decisions before the section map (checklist, form, footer, testimonials, spelling) | CC Pakistan retro | **done**: `shared/DOMAIN-TEMPLATE.md`, `shared/NEW-COUNTRY.md` N8 |
| 4 | Decide looks and audit fixes before building; decide the hero up front (a `DESIGN.md` line like "hero: text + photo only") | LT Qatar retro, LT Pakistan audit A4, CTC Pakistan retro (10 rounds) | **open** (a default for new domains) |
| 5 | A direct path from disk to the editor, instead of hand-copied b64 slices (local server fetch first; WordPress Application Password script as fallback) | LT Pakistan retro + audit T1 | **done** 2026-11-21: the local server was blocked again (fetch and iframe), so `shared/tools/wp-page.py` (REST + Application Password) fetches and saves previews; waits for the user to create a password per site |
| 6 | A shared build module (helpers, Avada overrides, base CSS with the specificity fixes, Forminator CSS, footer, FAQ JS, map projection), so each `build-page.py` holds only its look and words | LT Pakistan audit T2 | **partly done** 2026-11-21: `shared/tools/kti_build.py` (site facts from DOMAIN.md, palette from DESIGN.md, links, icons, map projection). The base CSS stays per page so the live pages don't change; the starter builders (D6) share it |
| 7 | Scope colour helpers and list spacing as `.x-page .x` from the start (theme reset beats single classes) | LT Pakistan retro | **done** as a rule (`stages.md` Stage 2, `DESIGN.md` build notes); built into the starter builders (`shared/tools/kti_starter.py`, 2026-11-21) |
| 8 | More browser helpers: instant scroll before screenshots, one compact layout-check call, photo-slot sizes | LT Pakistan audit T3 | **planned**: D5 |
| 9 | A Forminator helper (export / localise / import) | LT Pakistan audit T4 | **planned**: D5; the AJAX names are in `shared/rules/forminator-form.md` |
| 10 | A check that flags `DOMAIN.md` saying something was built when the files aren't on disk | LT Pakistan audit T5 | **done** 2026-11-21: `new-country.py check` warns when `DOMAIN.md` says live/preview but `page-copy.html` (or `build-page.py`) is missing |
| 11 | Measure photo slots at 820–1920 px before writing prompts; frame people as medium shots | LT + CC Pakistan retros | **done**: `shared/rules/stages.md` Stage 5 |
| 12 | After any Update, check REST `modified` and the Code Block sha, not just the title | LT Pakistan retro | **done**: `shared/rules/stages.md` Stage 7, `wordpress-rules.md` |
| 13 | Use `shared/tools/make-map-data.py` for every map; no per-country map script | CC Pakistan retro | **done**: `shared/NEW-COUNTRY.md` N7 |
| 14 | Batch tweaks into one list per round | LT Qatar retro | **done**: `AGENTS.md` rule 12 |
| 15 | Re-check Pakistan's Gujranwala pin with Nominatim (placed by hand) | map merge, 2026-11-21 | **open** |
| 16 | Re-running `make-map-data.py` on Pakistan writes `municipalities`, but its builders read `provinces` | map merge, 2026-11-21 | **open** (fix when the map is remade) |
| 17 | A skill that starts a new country (instead of a starter folder) | stage review | **open** (after the restructure) |
| 18 | Customized Pakistan hero: a 2 MB PNG with a readable whiteboard (media 84423), against the 1600×1600 `.webp` / no-text rules | Stage 5 review | **open**: the user decides (a live change) |
| 19 | An Elementor pipeline for the new domains (`shared/domains.md`): build, save and fetch steps for Elementor beside the Avada ones | user, 2026-11-21 | **open**: not started until the user says so. Until then, Stage 0 stops on an Elementor domain |
| 20 | Two or three sessions on one country at once collide: they share `DOMAIN.md`, `map/` and the Nominatim rate limit (HTTP 629 after 17 places, 2026-11-25). Run Stage 0's country part in **one** session first; then start the others. And `make-map-data.py` keeps an empty download in `map-src/` as if it were good: check the file is not empty | India Stage 0, 2026-11-25 | **open** |
| 21 | `kti.siteCheck` and the Stage 0 link checks read only the HTTP status. India (2026-11-25): 8 category pages and one course page answer 200 but have 0 characters of content. Check the length of `.post-content` (or REST `content.raw`) of every category and footer link too | India Stage 0, 2026-11-25 | **open** |

- 2026-11-21 (Phase E4) · **`kti.layout` false alarm**: it lists a cropped `object-fit: cover` photo inside an
  `overflow: hidden` frame as "too wide". Skip elements whose clipping parent stays inside the screen. · open
- 2026-11-21 (Phase E4) · **Loading `kti-browser.js` on a second site** without pasting it again: `window.name`
  survives the move between `*.knowlesti.com` sites in the same tab (`window.name = localStorage.ktiTools` → go to the
  other site → `localStorage.setItem('ktiTools', window.name)`). · open
- 2026-11-21 (Phase E2) · **Copying a saved page to disk through the user's sign-in** when there is no Application
  Password (the user needs a 2FA code from a colleague to make one): read the page with REST + the `rest-nonce`, compare
  the Code Block sha with `page-copy.html`; if it matches, copy only the container around it (gzip, ≤1100-char
  checked slices) and rebuild `live-page.html` on disk. A `kti.backup` option that returns only that "skeleton" would
  make this one call. · open
- 2026-11-21 (CTC Pakistan retro) · **Stale helper in localStorage**: the Pakistan editor held a 7 KB old `ktiTools`
  (no `kti.save`, `kti.wait`, `kti.status`), so Stage 7 ran half on hand-written REST calls. Give `kti-browser.js` a
  `kti.version` (date + sha of the file) and have every job print it first; reinstall when it differs from disk. · open
- 2026-11-24 (NZ courses, Stage 0) · **`kti.formImport` uses the wrong nonce** (the Import button's, which only opens the popup;
  "you are not allowed to do that action"). Make it open the popup, fill it and press its Import button. · open
- 2026-11-24 (NZ courses, Stage 0) · Two sessions on one country edit the same `DOMAIN.md`: commit only your own part. · open
- 2026-11-24 (NZ courses, Stage 1) · **Copying slices out of the browser without retyping** (Claude Code): print the slices with their
  sha256[:8] in one `javascript_tool` call, then read them back from this session's own log
  (`~/.claude/projects/<project>/<session id>.jsonl`) with a script, check every sha and feed `unpack.py`. 8 slices, no errors. · open
- 2026-11-24 (NZ Lunch Talk, Stage 3) · **Disk → page in one step** (Claude Code; no retyping): a temporary `.claude/launch.json` entry
  (`python3 -I -m http.server` on 127.0.0.1) opened with `preview_start` **does** load in the pane (only fetch and iframe are blocked).
  That page holds the gz-b64url payload and sets `location.href` to `<site>/wp-admin/profile.php#kti=<payload>` (a fragment is not sent
  to the server); there, gunzip, check the sha and put it in `localStorage` (`ktiTools`, the page or a diff), then `kti.save` /
  `kti.apply` in the editor tab. 47 KB in 2 calls. Stop the server and remove the `launch.json` entry afterwards. · open (make it a tool)
- 2026-11-24 (NZ Lunch Talk, Stage 3) · **First paste needs the editor's Text mode**: in Visual mode the builder writes to TinyMCE and
  `#content` stays old (`kti.paste` returned false). `switchEditors.go('content','html')` first. `kti.pasteFull` could do this, and build the
  one-container layout (`clearBuilderLayout(false)` + `createBuilderLayout(…)`). · open
- 2026-11-24 (NZ courses, Stage 3) · **`kti.paste` when the editor is in Visual mode**: the new content stays in TinyMCE and `#content` keeps the old
  text, so `kti.save` stops with "the paste did not land" (safe: nothing saved). Make it switch to Text mode first. · open
- 2026-11-24 (NZ courses, Stage 3) · **Smaller first paste**: text already in the page (here the draft's SVG icons) sent as numbered marks and filled in there, plus 7-Zip
  deflate: 33 KB → 25 KB gzip, 31 slices; a slice that fails its sha is re-sent in four quarters. · open
- 2026-11-24 (NZ courses, Stage 4) · `kti.layout()` does not see text running over a photo (CTA heading at 768px passed). Add a check of headings against absolutely placed photos,
  and force lazy images to load before counting broken ones. · open
- 2026-11-24 (NZ courses, Stage 5) · **Measure slots at 920 and 1200 px too** on side-header sites: the narrowest shape (0.59:1) is at 920, between the four widths. Make
  `kti.slots()` take a list of widths and include `.ctc-course__p`-style photos without `data-img`. · open
- 2026-11-24 (NZ courses, Stage 5) · **Preview URL without opening the editor**: REST `pages/<ID>/autosaves?context=edit` gives `preview_link` (with its nonce). Add `kti.previewLink(id)`. · open
- 2026-11-24 (NZ Lunch Talk, Stage 6) · **Rebuild a fresh editor from the autosave**: when the editor loads the old saved content but
  the autosave holds the signed-off page (sha = `page-copy.html`), read it with REST `pages/<ID>/autosaves?context=edit`, change it in
  the page (here the 4 `<img>` tags) and check the new sha against the build: no file transfer at all. A `kti.fromAutosave(id, sha)`
  helper would make it one call. · open
- 2026-11-24 (NZ Lunch Talk, Stage 5) · **`kti.slots()` only gives the box**: wave-cut photos (clip-path) and cards laid over a photo
  needed a hand-written `elementsFromPoint` grid to find what is really visible. Add `kti.slotVisible(widths)` that returns the
  visible area per slot, merged across widths, as a safe area in % of the image. · open
- 2026-11-24 (NZ Lunch Talk, Stage 6) · Confirms the NZ courses idea above: the workplace photo is narrowest (0.56:1) at 880 px, between the
  four Stage 5 widths. Measure 880 / 920 too on side-header sites. · open
- 2026-11-24 (NZ courses, Stage 7) · **`kti.rest` on a front-end tab** has no `wpApiSettings`, so REST calls there need a nonce from `admin-ajax.php?action=rest-nonce`: make `kti.rest` fetch it when missing. · open
- 2026-11-24 (NZ courses, Stage 7) · **`kti.layout().tooWide`** lists photos that overflow inside a clipping (`overflow:hidden`) parent; skip those. **`kti.check`** could count drawn reCAPTCHA iframes, since the console shows a harmless CORS error for Forminator's second script. · open
- 2026-11-24 (NZ courses, Stage 8) · **`shared/tools/livecopy.py`**: rebuild `live-page.html` from `page-copy.html` + the Code Block wrapper and check the REST raw sha, instead of copying 250 KB out of the browser (done by hand twice on NZ courses). · open
- 2026-11-24 (NZ courses) · CTA buttons on the NZ course page wrap to two lines at about 900–960 px (container 640–900): left as signed off; check the 640–900 container step on the next course page. · open
- 2026-11-25 (India Customized, Stage 0) · **`check-form.py` flags `name@company.com`**, the Email placeholder `form-notes.md` requires: allow known placeholders. · open
- 2026-11-25 (India Customized, Stage 1) · **A 200 is not proof of a category page**: 49 of India's 53 "courses in India" pages are published with empty content. Check `content.raw.length` by REST (or the hub tab panel) before recording a category link; add it to the Stage 0 category row. · open
- 2026-11-25 (India Customized, Stage 0) · **Moving a form between sites**: export + localise in a tab on site A, `window.name = json`, open site B in the same tab, compare the sha there, then import through the popup. Pass `tabId` on every call: an unnamed call runs in the fronted tab (once read Pakistan instead of India). · open
- 2026-11-25 (India Lunch Talk, Stage 0–1) · Three sessions on one new country started together and each began the shared country part (one map config and one
  downloaded border file were overwritten). Before `new-country.py new`, check the other sessions of that country's sidebar section and agree who does N3, N4 and N7. · open
- 2026-11-25 (India Lunch Talk, Stage 1) · `slice-mockups.py` misses thin coloured divider lines (India: 4 of 5 mock-ups cut inside a section). Let it take the cut rows (`--cuts 544,1010`). · open
- 2026-11-25 (India, Stage 0) · A link that answers 200 can still be an empty page: Stage 0 link checks should also read the REST content length (about 8 India category pages are blank). · open
- 2026-11-25 (India Lunch Talk, Tweaks 1) · **Token diff in `mkdiff.py`**: splitting on `{ } ; < >` and new lines (as well as lines) made the same diff 8.4 KB instead of 65 KB
  (`--chars` is slow); send the ops as plain JSON text, not b64 (a 3.3 KB b64 copy got corrupted, the JSON did not). Make it the default. · open
- 2026-11-25 (India Lunch Talk, Tweaks 1) · **Rebuild the Code Block from an open preview tab** when the autosave was overwritten: `<style>` and `<script>` text are exact; take
  `.lt-page` outerHTML, put the form shortcode back, `></path>` → `/>`, and compare line hashes with `page-copy.html` (only 5 of 110 lines
  differed: `→`/`–` entities, one unquoted class, one added `decoding="async"`). `kti.fromAutosave` should save a copy of the autosave to localStorage on load. · open
- 2026-11-25 (India Lunch Talk, Tweaks 2) · **Copy-from-base delta instead of `mkdiff.py` + `pack.py`**: ops are either literal text or `[start, length]` copied from base + output so far (greedy, 14-character
  index), then gzip-b64. The same diff: 15.0 KB → **2.1 KB** (3 slices; the sha check caught one wrong slice, found with 50-character sub-hashes). Decode: `o = base; for (x of ops) o += typeof x === 'string' ? x : o.slice(x[0], x[0] + x[1])`.
  Make it the default, with per-slice shas in the output and the decoder in `kti.apply`. A one-rule change: `replace()` in the editor + the sha check is enough. · open
- 2026-11-25 (India Lunch Talk, Tweaks 2) · `new-country` / Stage 4: start a tweak session with `kti.status` before anything else; the user may have clicked Update since the last row of the audit log (it happened here). · open
- 2026-11-25 (India Lunch Talk, Stage 6) · **Local render before the paste**: headless Firefox (`firefox --headless --screenshot --window-size <column width>,9000`)
  on `page-copy.html` with the uploads URLs pointed at `P/images/` (file://) showed the final images, crops and backdrops at 935 / 1095 / 1575 / 2215 px before
  anything touched the site, so the one paste was right first time. Make it a tool (`shared/tools/local-shot.py P widths`). · open
- 2026-11-25 (India Lunch Talk, Stage 6) · Confirms the Tweaks 2 idea above: the copy-from-base delta for 12 images + CSS was 3.4 KB of plain JSON in one call, decoded
  against the autosave read by REST in a non-editor tab and sha-checked there; the editor was opened only to save. · open
- 2026-11-25 (India Lunch Talk, Stage 5) · Confirms "Preview URL without opening the editor" (2026-11-24): the autosave's `preview_link` from REST worked for measuring;
  the autosave was never at risk. · open
- 2026-11-25 (India Lunch Talk, Stage 6) · `kti.layout().tooWide` lists a backdrop `img` inside an `overflow:hidden` figure (the 1.67× framework strip): skip it (same as the
  NZ courses item). · open
