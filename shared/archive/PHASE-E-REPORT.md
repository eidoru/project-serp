# Phase E report: does everything still work?

Written 2026-11-21 (Phase E of `shared/archive/RESTRUCTURE-PLAN.md`). Nothing was saved on any website.

## E1 · `new-country.py check` — PASS
| Country | Exit | Notes |
|---|---|---|
| Pakistan | 0 | 3 products; country row "WordPress" not filled (optional); map 11 places |
| Qatar | 0 | lunch-talks only; contact details, national vision, key sectors not filled (only needed before courses); map 20 places |

Public status of the 4 pages (`wp-page.py status`, no password):
| Page | ID | Status | Last change | Template |
|---|---|---|---|---|
| Pakistan lunch-talks | 81992 | publish | 2026-11-20 14:43 | 100-width.php |
| Pakistan customized-corporate | 84403 | publish | 2026-11-20 15:50 | 100-width.php |
| Pakistan corporate-training | 83811 | publish | 2026-11-20 16:31 | *(empty = default)* ← known issue, see E4 |
| Qatar lunch-talks | 79666 | publish | 2026-11-19 11:04 | 100-width.php |

## E2 · Saved pages copied to disk — PASS (through the user's sign-in, not a password file)
The user cannot make an Application Password without a 2FA code from someone else in the company, so `wp-page.py
fetch` was not used. Instead (2026-11-21, user's choice): the user signed in to wp-admin in the built-in browser
(Pakistan and Qatar); the agent only **read** each page (REST `GET pages/<ID>?context=edit`, nonce from
`admin-ajax.php?action=rest-nonce`). Nothing was saved.
How the 4 files got to disk without copying 120–260 KB by hand: the browser gave the sha of the Code Block; it matched
`page-copy.html`, so only the rest of the page (the Avada container around the Code Block, 0.7–7 KB) was copied, in
sha-checked slices (gzip for Qatar), and the file was put back together on disk. Each file's whole sha matches the
browser's.

| Page | ID | Saved content | sha (16) | Last change |
|---|---|---|---|---|
| PK lunch-talks | 81992 | 169,296 chars | 5cc24f4811ae43b8 | 2026-11-20 14:43 |
| PK customized-corporate | 84403 | 118,947 chars | 32f4258b59ee8530 | 2026-11-20 15:50 |
| PK corporate-training | 83811 | 262,895 chars | a098c297ccbd4ef9 | 2026-11-20 16:31 |
| QA lunch-talks | 79666 | 197,321 chars | 8f974fa8decc05da | 2026-11-19 11:04 |

The Qatar site gave random HTTP 500s and bad REST nonces; reading worked after retries.

## E3 · `page-copy.html` vs the Code Block in `live-page.html` — PASS, no differences
| Page | Code Blocks | Code Block = `page-copy.html` | Rest of the page |
|---|---|---|---|
| PK lunch-talks | 1 | same, byte for byte (sha 1efc95c88497a89d) | 1 Avada container, row, column |
| PK customized-corporate | 1 | same (c9f98d857d11cfce) | 1 container, row, column |
| PK corporate-training | 1 | same (b54d0d8961d3d97e) | 1 container, row, column |
| QA lunch-talks | 1 | same (164a4ca193f33b2b) | 1 container, row, column |

So every page on the site is exactly what was last built and pasted. (The course page's template problem is a page
setting, not content: see E4.)

## E4 · Live check, read-only — PASS, with 2 broken links on Qatar
Run 2026-11-21 in the built-in browser, logged out, with `kti.check` and `kti.layout` from `shared/tools/kti-browser.js`
(only its read-only part was loaded; the site is not signed in). Nothing was saved.

### `kti.check` (one call per page)
| Check | PK lunch-talks 81992 | PK customized 84403 | PK course 83811 | QA lunch-talks 79666 |
|---|---|---|---|---|
| HTTP | 200 | 200 | 200 | 200 (after retries, see below) |
| H1 | 1 | 1 | 1 | 1 |
| FAQs / open | 10 / 0 | 10 / 0 | 10 / 0 | 10 / 0 |
| Form ID (= DOMAIN.md) | 84427 ✓ | 84407 ✓ | 84425 ✓ | 90291 ✓ |
| reCAPTCHA · WPForms · slideshow | 1 · 0 · 0 | 1 · 0 · 0 | 1 · 0 · 0 | 1 · 0 · 0 |
| Stand-ins / placeholders left | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Duplicate IDs · bad words | none | none | none | none |
| Emails | contact@knowlesti.sg (+ form hint name@company.com) | same | same | same |
| Meta description (chars) | 134 | 137 | 131 | 136 |
| og:image | hero .webp | hero **.png** (the 2 MB hero, open item) | hero .webp | hero .webp |
| Broken links / images | none (15 links, 5 images) | none (11, 8) | none (10, 15) | **2 broken** (14 links, 5 images) |
| Course only | — | — | 29/29 sections, 10 modules all in the agenda, 14 sessions, 6 breaks, 4 prices, 3 reviews, 10 pins | — |

**Qatar broken links** (checked 5 times each with curl; the site answers 404, or 500 when its error page fails):
- `/privacy-policy/` (footer link; `countries/Qatar/DOMAIN.md` still says the privacy page exists: no longer true)
- `/leadership-skills-training-courses-workshops-in-Qatar/` (also with a small `q`)
Not fixed (Phase E only lists). The Qatar site also gave random HTTP 500s on good pages during the check (the
first `kti.check` call itself got a 500); the home page and contact page were 200 every time.

### `kti.layout` at 5 widths
| Page | 320 | 375 | 768 | 1440 | 1920 |
|---|---|---|---|---|---|
| PK lunch-talks | ok | ok | ok | ok | ok |
| PK customized | ok | ok | ok* | ok | ok |
| PK course | ok | ok | ok | ok | ok |
| QA lunch-talks | ok | ok | ok* | ok* | ok* |

"ok" = no sideways scroll, nothing too wide, 1 H1, no FAQ open, no uneven card rows, no broken images, no slideshow.
- \* `tooWide: ["img"]` is a **false alarm**: a photo with `object-fit: cover` inside a frame with `overflow: hidden`
  (PK `#ct-fit` photo at 768; QA CTA photo at 768+). It is cropped as designed; no sideways scroll. `kti.layout` does
  not yet skip images clipped by a parent (idea added to `shared/ideas.md`).
- `photosShown` is 0 at 320/375 on every page: the photos there are hidden on phones by design (`*-lowhide`), not missing.
- `tinyText` (text under 12 px): PK lunch-talks 7, customized 1, course 53 (eyebrows at 11.5 px and small notes at
  11 px), QA 2. Same as built; listed only.

### Known issue: Pakistan course page 83811 uses the default template
- REST `template` is empty and the live `<body>` has `page-template-default`, not `100-width`. The audit log (row 7,
  2026-11-20) says 100% Width was set in the editor, so it was not kept when the page was updated.
- The page still looks full width (no sideways scroll at any width; the page starts at the same place as the Lunch
  Talk page, after the theme's left header). Fix = the user sets Template → 100% Width in the editor and clicks Update.

## E5 · Old names and old file types — PASS (1 left on purpose)
Searched every tracked text file (not audit logs, retros, review notes or `page-copy.html`) for: `Lunch Talks/`,
`Customized Corporate Training/`, `Corporate Training Courses/`, `_shared`, `staging-copy`, `build-course`,
`course.json`, `course-template`, `DOMAIN-TEMPLATE`, `backups/`, `lt-/ct-/ctc-browser-helpers`, `linediff`,
`check-course`, `fear-of-networking/`, `21st-century-skills/`, `customized-corporate-training/`, `comfyui`,
`session-audit`, `make-pakistan/qatar-map-data`, `DOMAIN-<product>`.
Old file types: no `backups/` folder, `course.json`, `course-template.json`, `staging-copy.html`, `session-audit.md`,
`_shared/` or per-country `.claude/settings.json` is left in git.

What the search found, and why it is fine:
- `shared/DOMAIN-TEMPLATE.md` and `mkdiff.py`: these are the **new** names (one template; the merged diff tool).
- `shared/archive/RESTRUCTURE-PLAN.md`, the `kti-browser.js` alias note, the `make-map-data.py` and `mkdiff.py` "merged from" lines,
  "was `course.json` until 2026-11-21": dated history.
- Old section-map notes (Pakistan + Qatar lunch-talks lines 5 and 339/354, course line 4): dated Stage 1 history.

Fixed now (2 places): `products/corporate-training/fixed-content.json` `_about` said `build-course.py` →
`build-page.py`; the course *Course facts* pointed to `backups/backup-original-2026-11-20.html` → commit 691afca.
The course builder still makes the same `page-copy.html`, byte for byte.

**Left on purpose:** `countries/Pakistan/corporate-training/build-page.py` line 449, a CSS comment
`../Lunch Talks/rules/footer.md`. It is inside the pasted page, so changing it now would make `page-copy.html` differ
from what is on the site. Change it to `shared/rules/footer.md` with the next real rebuild of the course page.

## E6 · Each skill finds the right stage — PASS
The user started one session per skill at the project root (2026-11-21) and confirmed all 3 named the expected stage:
`/lunch-talk Pakistan` → finished (live, checked) · `/customized-page Pakistan` → live (Stage 7 / finished) ·
`/course-page Pakistan` → Stage 7 (live check).

## Left for later (not part of Phase E)
1. Qatar Lunch Talk: 2 broken links (`/privacy-policy/`, Leadership hub). Also fix `countries/Qatar/DOMAIN.md` row 36/80.
2. Pakistan course page 83811: Template → 100% Width (the user clicks Update), then its Stage 7 + Stage 8 (no `retro.md` yet).
3. Course builder CSS comment `../Lunch Talks/rules/footer.md` → `shared/rules/footer.md` at the next rebuild.
4. `countries/Pakistan/customized-corporate/` has no `review-notes.md` (every product folder should have one).
5. Ideas added to `shared/ideas.md`: `kti.layout` cropped-photo false alarm, `window.name` trick, skeleton-only copy.
