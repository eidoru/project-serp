# Ideas — "next time" items, with a status

Every *Next time* line of a `retro.md` either becomes a rule straight away or comes here. **Read the open items at
Stage 0.** When an item is done, set its status and say where it landed. Triaged 2026-11-26 (pipeline audit): every
item now has a number and a status; finished ones are kept short.
Status: **open** · **planned** (with where) · **done** (with where) · **dropped** (with why).

## Open
| # | Idea | From | Status |
|---|---|---|---|
| 15 | Re-check Pakistan's Gujranwala pin with Nominatim (placed by hand) | map merge, 2026-11-21 | **open** |
| 22 | After `/send/<key>` the tab may land on `robots.txt`: there `kti.receive` works but `kti.nonce` says "not signed in" (and a long call timed out with the pane hidden). Save from a page tab of the site; maybe make `receive` go back to the page it came from | India Customized Tweaks 4, 2026-11-26 | **open** |
| 17 | A skill that starts a new country (instead of `new-country.py` + `job.py` by hand) | stage review | **open** (low value now: `job.py` names every step) |
| 18 | Customized Pakistan hero: a 2 MB PNG with a readable whiteboard (media 84423), against the `.webp` / no-text rules | Stage 5 review | **open**: the user decides (a live change) |
| 19 | An Elementor pipeline for the new domains (`shared/domains.md`) | user, 2026-11-21 | **open**: not started until the user says so; Stage 0 stops on an Elementor domain |
| 22 | `kti.slotVisible(widths)`: the visible area per slot (wave-cut photos, cards over a photo), as a safe area in % | NZ Lunch Talk, 2026-11-24 | **open** |
| 23 | Photos without `data-img` (e.g. `.ctc-course__p`) are not measured: every builder tags every photo `data-img` | NZ courses, 2026-11-24 | **open** (rule for the next builders) |
| 24 | CTA buttons on the NZ course page wrap to two lines at about 900–960 px (container 640–900): check that step on the next course page | NZ courses, 2026-11-24 | **open** |
| 25 | A tool for the local render before the first save (`local-shot.py P widths`: headless Firefox, uploads pointed at `P/images/`); the command is in `PIPELINE.md` → Stage 2 | India Lunch Talk, 2026-11-25 | **open** |
| 33 | Backdrop photos added after Stage 4 cost seven saves on India courses (wide-band rule in and out, §3 redesigned): decide backdrops in Stage 2–3, and keep their sections on the shared content line. If the user says "rule": add it to `shared/rules/design-rules.md` | India courses retro, 2026-11-27 | **open** |
| 26 | **First live use of the REST saving** (`kti.put` / `edit` / `create` / `settings` / `finalPhotos` / `editorSave`) and of `kti.formImport`: passed an offline test against a fake WordPress (2026-11-26) but not yet a real site (the pane was signed out). Watch the first job's saves and record anything new in `PIPELINE.md` | pipeline audit, 2026-11-26 | **open** (the next job). `kti.formImport` **worked live** on Belize, 2026-11-26 (form 84933; after the `.sui-wrap` fix, 2026-11-26c; the import navigates the tab, so its return value is lost: read the Forms list after it). `kti.finalPhotos` **worked live** on Belize Lunch Talk, 2026-11-27 (3 slots, alt text, featured image in one call) |
| 27 | Align each existing country's pages to its **one map** (user, 2026-11-26): India's three pages show three different city sets (16 · 8 · 22) and projections; New Zealand and Pakistan likewise. Pick the map once (`map-config.json` → `page`), then one tweak session per page swaps its map SVG | pipeline audit, 2026-11-26 | **open**: the user picks which map each country keeps |
| 28 | Qatar Lunch Talk has no © 2026–2027 line (footer rule, `kti.lint` refuses saves without it): add it at its next tweak round | pipeline audit, 2026-11-26 | **open** |
| 29 | New Zealand course page: handwritten lines in sections 7, 24, 27 break U21 (built before the rule): re-space them at its next tweak round | pipeline audit, 2026-11-26 | **open** |
| 30 | Block-editor sites: `kti.wrap` / `kti.put` / `kti.create` support only the Avada Code Block; add a Custom HTML block (`<!-- wp:html -->`) when a site needs it | pipeline audit, 2026-11-26 | **open** |
| 32 | `kti.options()`: on Avada 7.17 (Belize) the footer options are `_fusion[footer_widgets]` / `_fusion[footer_copyright]` (hidden inputs, `yes`/`no`), not `display_footer` / `display_copyright`: try both names, so they need no hand setting | Belize course + Customized pages, 2026-11-26; Taiwan course test page 82720, 2026-12-01 (same names) | **open** |
| 31 | The agent could upload the final images itself (the bridge carries them; REST `media` upload), so the user only generates them | pipeline audit, 2026-11-26 | **open**: only if the user wants it (today the user uploads) |
| 34 | Parallel sessions on one country commit each other's files (India 2026-11-27: the course-page session's commit 68639bb took the Customized and Lunch Talk Stage 4 changes too, `DOMAIN.md` included). Each session should `git add` only its own `P/` files and its own `DOMAIN.md` lines (`git apply --cached` of its hunks) | India Customized, 2026-11-27 | **open** |
| 35 | When a parallel session's bridge holds port 8765, `preview_start` "kti-bridge" moves to another port (8769 on 2026-11-27) but `bridge.py send` still prints `127.0.0.1:8765/send/<key>`: open `/send/<key>` on the port preview_start reports (both serve the same `.bridge` folder). Could print the port from a lock file. **Keys collide too** (Tweaks 4): two sessions sending `--key page` to the same site overwrite each other's `kti:page` in the browser; use a per-job key (e.g. `bzcustom`) and check the payload's sha before `kti.put` | Belize Customized Tweaks 2 and 4, 2026-11-27 | **open** |
| 36 | `kti.lint` should parse the saved HTML and refuse a save where a `<section>` ends up outside the page wrapper (an extra `</div>` closes `.lt-page`: Belize Lunch Talk 2026-11-27, §8–§13 unstyled until the next edit; `kti.report` passed). A DOM trial that swaps parsed sections in hides it: trial the whole new HTML instead | Belize Lunch Talk Tweaks 2, 2026-11-27 | **open** |
| 37 | `kti.check` on Avada lazy-loading sites (Taiwan, 2026-12-01): every `<img src>` is a `data:` placeholder (`data-orig-src` holds the file), so `images` counts 0 (their 404 check is skipped) and `ogIsHero` reads false although og:image is the hero. Read `data-orig-src` too. In a signed-in preview it also lists Forminator's "edit form" link (`/wp-admin/admin.php`, 404 signed out): skip `/wp-admin/` links | Taiwan course Stage 2, 2026-12-01 | **open** |
| 37 | `kti.fontMatch(crops, words, candidates)`: the U31 font match as one helper (ink ratio ranking + side-by-side render), and a `crop` mode in `bridge.py send` for mock-up crops; also: the bridge can stop mid-session when the chat that started it ends (`curl 127.0.0.1:8765` → 000), so start this session's own with `preview_start` and send again | Belize course Tweaks 4 follow-up 4, 2026-11-27 | **open** |
| 38 | `kti.finalPhotos` could refuse a list whose file names don't match the page's product and country (Belize Customized saved the course page's photos from a shared `images` key, 2026-11-27; fixed by a per-job key in PIPELINE + check-photos) | Belize Customized 2026-11-27 | open |
| 39 | `kti.check` / `kti.layoutAt` always add `?kti=` / `?v=` to the page URL, so they never see a server page cache: Belize served an old copy of 82619 at the plain URL after the 2026-11-30 save (no cache plugin, Cloudflare `DYNAMIC`). Also fetch the plain URL and compare it to the saved sha's image links / og:image; and `ogIsHero` should ignore a `?v=` on the hero's src | Belize Lunch Talk photos, 2026-11-30 | **open** |
| 40 | `kti_starter` / `kti_build.country_map` draw the map from `<country>-map.json`; a country whose `map-config.json` has a `reuse` block (Taiwan, user 2026-12-01: reuse the live page's map) needs the starter to inline `map/<reuse.svg>` + `<reuse.css>` instead (scoped to the page wrapper) | Taiwan courses Stage 1, 2026-12-01 | **dropped** (2026-12-01: the user had the Taiwan map redrawn as a floating country map, so no page reuses one yet) |
| 41 | `kti.formImport` waits a fixed 1.5 s for the Import popup: on Taiwan (2026-12-01) it opened later, so the helper threw "did not open" and the textarea, untick and Import click were done by hand in the open popup. Wait for `textarea[name="importable"]` (poll up to ~10 s) instead | Taiwan Lunch Talk, 2026-12-01 | **open** |
| 42 | `kti_starter.py` has no Forminator CSS: each builder writes its own, and the Taiwan Lunch Talk build missed the select2 rule of `shared/rules/forms.md` (Team Size looked unlike the other fields; fixed in Tweaks 4, 2026-12-01). A `form_css(x, …)` helper in the starter (inputs, select2, phone, errors, submit, reCAPTCHA) would make it part of every build | Taiwan Lunch Talk Tweaks 4, 2026-12-01 | open |
| 43 | `kti.check` logged out reads `src`, but Avada's lazy loading (Taiwan, all pages) serves a `data:image/svg+xml` placeholder with the real URL in `data-orig-src`: it reports `images: 0`, skips those images in the 404 check and gives `ogIsHero: false` though og:image is the hero. Read `data-orig-src` (and `data-orig-srcset`) when present | Taiwan Customized, 2026-12-01 | open |
| 44 | `kti_starter.base_css` resets `blockquote` borders, padding and quotes but not its font: on Avada (Taiwan) quotes fell back to the theme's Raleway (the Customized testimonials, fixed by hand in Tweaks 6). Add `font-family:inherit` to the reset, or `font-family:var(--bf)` on every quote rule | Taiwan Customized, 2026-12-01 | open |
| 45 | `kti.layoutAt` / `kti.report` default widths (320 / 375 / 768 / 1440 / 1920) miss the side-header jump: a 1180–1280 px window has a narrower column than 1100 px (Taiwan Customized, 2026-12-01). Add 1180 and 1280 to the defaults when the page has a side header (`layout-rules.md` → Responsive) | Taiwan Customized, 2026-12-01 | open |
| 46 | Elementor saving in `kti-browser.js` (`kti.elCreate` · `kti.elHtml` · `kti.elEdit` · `kti.elPush`): read and write `_elementor_data` (container → HTML widget · shortcode widget · HTML widget), keep `content` in step, clear `_elementor_css`, lint and read the sha back like `kti.edit`. Needed by the leadership mother page on Nigeria (`products/motherpages-leadership/LEADERSHIP-PAGE.md` → Saving on an Elementor site); written and tested on the draft at its first build. Also: a 16-hex backup sha in an audit row is read by `job.py` as the "last saved sha" (Nigeria row 1 is the live backup, not a draft sha) | Nigeria leadership, 2026-12-02 | **done** 2026-12-02 (`kti.elCreate` · `elPut` · `elFlush` · `seoMeta`; `kti.page/html/grep/edit/undo` read Elementor pages; see LEADERSHIP-PAGE.md → Saving on an Elementor site). Still open: `job.py` reads a 16-hex backup sha in an audit row as the last saved sha |

## Done or dropped
| # | Idea | Status |
|---|---|---|
| 1 | Commit the project to git once per checkpoint | **done** 2026-11-21 (`AGENTS.md` rule 16) |
| 2 | One session per stage group instead of one long session | **done** (`shared/PIPELINE.md` → Sessions) |
| 3 | Ask the first-page decisions before the section map | **done, then replaced** 2026-11-26: standing defaults in each job guide, answers in the kickoff |
| 4 | Decide looks and fixes up front | **done** 2026-11-26: kickoff prompts (`products/*/PROMPT.md`) carry them |
| 5 | A direct path from disk to the editor | **done** 2026-11-26: the bridge (`shared/tools/bridge.py`); `wp-page.py` (Application Password) removed |
| 6 | A shared build module | **done** for new builds 2026-11-26: base CSS, theme fixes, footer, map in `kti_starter.py` / `kti_build.py` |
| 7 | Scope colour helpers and list spacing as `.x-page .x` | **done** (`kti_starter.py`) |
| 8 | Browser helpers: instant scroll, one compact layout check, slot sizes | **done**: `kti.go`, `kti.layoutAt` / `kti.report` (every width in one call), `kti.slotsAt` |
| 9 | A Forminator helper (export / localise / import) | **done**: `kti.formExport` / `kti.formImport` (Import popup) + the bridge (`shared/rules/forms.md`); first import: #26 |
| 10 | A check that flags `DOMAIN.md` claiming work the files don't show | **done** (`new-country.py check`) |
| 11 | Measure photo slots before the prompts; people as medium shots | **done** (`PIPELINE.md` → Stage 4, `image-prompt-rules.md`) |
| 12 | After a save, check the saved content sha, not just the title | **done**: every `kti` save reads its sha back |
| 13 | One map tool for every country | **done** (`make-map-data.py`); one drawn map per country 2026-11-26 (`kti_build.country_map`) |
| 14 | Batch tweaks into one list per round | **done** (`PIPELINE.md` → Stage 3) |
| 16 | Pakistan's map file says `provinces`, the tool writes `municipalities` | **done** 2026-11-26: `country_map` reads either |
| 20 | Sessions on one country collide; an empty download kept as good | **done** 2026-11-26: the country part in one session first (`NEW-COUNTRY.md`); `make-map-data.py` refuses empty downloads |
| 21 | Link checks read only the HTTP status | **done** 2026-11-26: `kti.siteCheck` reports content length and `EMPTY?` |
| — | `kti.layout` lists photos cropped inside an `overflow:hidden` frame, and backdrops, as too wide | **done**: skipped (2026-11-26) |
| — | `kti.version`, printed first; reinstall when it differs | **done** (`PIPELINE.md` → Every session) |
| — | `kti.rest` on a front-end tab needs a nonce | **done**: `kti.nonce` (`admin-ajax.php?action=rest-nonce`) |
| — | Text over a photo not seen; lazy images not counted | **done**: `headingOverPhoto`, eager images in `kti.layoutAt` |
| — | Slots narrowest between the round widths on side-header sites (880, 920) | **done**: `kti.slotsAt` widths 820–2560 |
| — | `check-form.py` flags `name@company.com` | **done** 2026-11-26 |
| — | `slice-mockups.py` misses thin divider lines | **done**: `--cuts N:y1,y2` |
| — | Start a tweak session by checking the saved sha (the user may have changed the page) | **done**: `kti.page` vs the last audit row |
| — | Copying pages or forms out of the browser (slices, session log, `window.name`, sha skeleton) | **dropped**: the bridge does it with no copying |
| — | Visual-mode paste, Text mode first paste, smaller first paste, token / copy-from-base diffs, `livecopy.py` | **dropped**: saves go by REST (`kti.edit` sends only the changed text) |
| — | Preview links, rebuilding from the autosave, `kti.fromAutosave` | **dropped**: no previews any more (user, 2026-11-26) |
