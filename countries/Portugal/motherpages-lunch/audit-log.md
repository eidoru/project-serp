# Portugal · Lunch mother page · audit log

One row per action. `P` = `countries/Portugal/motherpages-lunch/`.

| # | Date | Stage | What | Website |
|---|---|---|---|---|
| 1 | 2026-12-08 | 0 | New country (parallel with the leadership Intake): country part of `DOMAIN.md` (Elementor 4.4.2 + Astra, it@ssgc.group, 42 cities, stand-ins); mock-ups from `~/Downloads/Portugal/` (2) → `templates/`, sliced; no form imported yet (open question 2) | nothing |
| 2 | 2026-12-08 | 1 | Live hub 53 backed up → `live-page.json` (sha 2a622970b3134bcb; rawSha 09a5ed33cb3e5833); `talk-catalogue.md` 232 talks in the mock-ups' 16 areas, all links 200 (9 redirects updated); `DESIGN.md` and `section-map.md` from the mock-ups, 9 open questions | nothing |
| 3 | 2026-12-08 | 1 | Section map approved (user: H1 "Lunch & Learn Talks in Portugal", then "Approve the defaults" for questions 2–9) | nothing |
| 4 | 2026-12-08 | 2 | `build-page.py` written from the mock-ups (no kti_mother); no form (user: Get in Touch buttons → Contact page: `/contact-us/`, `/contact/` redirects to a talk page); `check-page.py --faq` / `kti.lint` data-faq added (kti 2026-12-08a) | nothing |
| 5 | 2026-12-08 | 2 | Draft **9255** created (`kti.elCreate`, sha 5b47c38001273a9d), Yoast title/description/keyphrase/breadcrumb set (`kti.seoMeta`) | draft saved |
| 6 | 2026-12-08 | 2 | Rebuilt and re-put 3× before review (canonical talk URLs with /; hero and panel tile corners, Filter label; filtered cards show every talk, a search resets the area): sha fc27994930501c37; report clean at 5 widths, 235 links 200 | draft saved |
| 7 | 2026-12-08 | 2 | Rebuilt from the ground up on craft rules C1–C15 and U37 (user: "rebuild with the new commits in mind"): one spacing scale, radius and shadow system, focus rings, named transitions, balanced headings, 52px unwrapped buttons; library / facts / Get in Touch on pale-blue / navy / sand floating panels; count pill under the card title (U14); one enquiry label; help cards linked; re-put fc27994930501c37 → 07f29bd292a16ae9 → ae73732d0752982d → 12208a6966af3fb4 → **01558c0f3c350929**; `layoutAt` clean at 5 widths; Tab ring, search, area tile, reset tested | draft saved |
| 8 | 2026-12-08 | 3 | Tweaks 1: hero photo = right half, no tiles · 8 areas · full-width square bands · library / help / facts / side card as options A–C · Forminator 9336 (new, from 9254) in the shortcode widget · global KTI footer in the page; 01558c0f → 450bcaef → **b89ce037b8e24ab4**; layoutAt clean at 5 widths (footer 768 known) | draft saved |
| 9 | 2026-12-08 | 3 | Tweaks 2: the signed-off Mauritius draft 31356 (sha 4a8edb29) copied whole in Portugal's colours, links, photos, figures, form 9336 and footer (`from-mauritius.py`); b89ce037 → **f9c3f4813287689b**; layoutAt clean at 5 widths (768 footer known) | draft saved |
| 10 | 2026-12-08 | 3 | Tweaks 2 follow-up: hero photo edge straight (no clip-path slant); At a Glance backdrop BG-02 6641 → 6644 Porto riverside (sharper); f9c3f481 → **82e098abbd7081f0**; layoutAt clean at 5 widths (768 footer known) | draft saved |
| 11 | 2026-12-08 | 3 | Signed off (user: "signed off"): draft 9255 sha 82e098abbd7081f0 checked (live 53 rawSha 09a5ed33 = backup); open defaults settled (`review-notes.md` → top); Status → signed off | nothing |
