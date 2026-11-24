# Audit log — New Zealand · Lunch Talks

| # | Date | Stage | What | Website |
|---|---|---|---|---|
| 1 | 2026-11-24 | 0 | Product part added, 5 mock-ups copied in, staging page found (83730), read-only checks (forms, SMTP, reCAPTCHA set, talk URLs). Open: form import, first-page decisions, vision, sectors | — |
| 2 | 2026-11-24 | 1 | `live-page.html` saved (sha 237c05383c7872db); `section-map.md` + `DESIGN.md` drafted, waiting for approval | — |
| 3 | 2026-11-24 | 1 | Looked for Lunch Talk drafts at the user's request (pages, posts, private, pending, scheduled, trash, autosaves, Avada library): none | — |
| 4 | 2026-11-24 | 1 | Section map + 10 first-page decisions approved (user: "Approve, use defaults") | — |
| 5 | 2026-11-24 | 0 | Lunch Talk form imported: Forminator **87048** (from Qatar 90291, read-only export), re-export identical to the localised file (sha 4c492389d1c018ae). The first try used the list page's nonce and was refused; the Import dialog worked | **live** (new form, not on any page yet) |
| 6 | 2026-11-24 | 2 | `build-page.py` + `page-copy.html` built (stand-ins 86868 · 86903 · 86893 · 86872), `check-page.py` exit 0, looked at in local Firefox at 375 / 768 / 1095 / 1575 | — |
| 7 | 2026-11-24 | 3 | Saved content of 83730 read again: identical to the committed `live-page.html` (sha 237c05383c7872db, modified 2024-05-14) | — |
| 8 | 2026-11-24 | 3 | `kti-browser.js` installed on this origin (sha c1de3fef0ae653d5) | — (browser storage only) |
| 9 | 2026-11-24 | 3 | Editor 83730: old content cleared, 1 container (100% interior width, padding 0) + 1 Code Block; pasted (sha 22e22caff36314e3), Preview Changes | preview only |
| 10 | 2026-11-24 | 3 | Form textarea taller on desktop, 2 labels to 12px: `kti.apply` (sha 5f3c5b80dffe51b2), Preview Changes; checked at 5 widths; live page unchanged (modified 2024-05-14) | preview only |
| 11 | 2026-11-24 | 4 | Review round 1 (user, 8 tweaks + 1 found): saved content checked unchanged (237c05383c7872db), `kti.apply` (sha 26be9fe1f441175b), Preview Changes; checked at 5 widths; live page unchanged | preview only |
| 12 | 2026-11-24 | 4 | Review round 2 (user, 5 tweaks): saved content checked unchanged (237c05383c7872db), `kti.apply` (sha 80a1f1e021d117d3), Preview Changes; checked at 5 widths; live page unchanged | preview only |
| 13 | 2026-11-24 | 4 | Review round 3 (user, 4 tweaks): saved content checked unchanged (237c05383c7872db), `kti.apply` (sha a12e2436d3ec1d23), Preview Changes; checked at 5 widths + real hover on the agenda cards; live page unchanged | preview only |
| 14 | 2026-11-24 | 4 | Review round 4 (user, 2 tweaks): saved content checked unchanged (237c05383c7872db), `kti.apply` (sha cd34c884869a7dc3), Preview Changes; checked at 5 widths; © rule enforced in `check-page.py`; live page unchanged | preview only |
| 15 | 2026-11-24 | 4 | Layout signed off (user), sha cd34c884869a7dc3. Next: Stage 5, image prompts | — |
| 16 | 2026-11-24 | 5 | 4 photo slots measured on the signed-in preview at 820 / 1024 / 1440 / 1920 (sizes, wave cut, covering cards); `image-prompts.md` written, *Photo style* filled in `DOMAIN.md`. Next: the user generates and uploads the 4 photos | — (read only) |
| 17 | 2026-11-24 | 5 | Generated the 4 photos from `image-prompts.md` using built-in imagegen; refined crop framing and main identities, exported exact-size WebP files in `images/` (104–162 KB). `check-photos.py . --json`: exit 0, no errors or warnings. | — (local images only; no website changes) |
| 17 | 2026-11-24 | 6 | `check-photos.py` OK; 4 final photos found in the Media Library (87051 · 87052 · 87050 · 87049) and swapped in with alt text and focal points (workplace 55% 10%, delivery 78% 35%, CTA 64% 15%); `check-page.py --final` OK. Saved content checked unchanged (237c05383c7872db). Editor 83730 rebuilt as 1 container + 1 Code Block from the autosave (cd34c884869a7dc3), `kti.save` (sha b305676bf5623f6a), Preview Changes; checked at 320 / 375 / 768 / 920 / 1440 / 1920; live page unchanged | preview only |
| 18 | 2026-11-24 | 6 | Not set yet, waiting for the user's OK: Yoast, featured image, template 100% Width, title bar, footer, Show First Featured Image (a preview save writes Yoast and Avada options live). SEO title = H1 is 634 px in Arial (limit 600): user to choose | — |
