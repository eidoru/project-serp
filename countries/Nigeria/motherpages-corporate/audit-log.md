# Nigeria · Corporate mother page · audit log

One row per action (`shared/PIPELINE.md` → The audit log). Live hub 120; the draft page is created at Stage 2.

| # | Date | Stage | What | Website |
|---|---|---|---|---|
| 1 | 2026-12-03 | 0–1 | Intake. N6: leadership form 11723 exported, renamed, subject *Corporate Training Enquiry (Nigeria)*, imported as **11870** (`check-form.py` OK, re-export equal); kti-browser 2026-12-03a installed. Live hub 120 backed up → `live-page.json` (file sha ce03b92bbdbfbb10; `_elementor_data` bafa9350369ef700; content e6ef003fe4267cd0). `course-catalogue.md` checked against the backup (Digital Storytelling added, two footer links removed: 280 courses / 281 listings) and every link (280/280 with content; 2 redirects updated; 4 names aligned); `section-map.md` written; `new-country.py check` exits 0 | form 11870 imported; pages unchanged |
| 2 | 2026-12-03 | 2 | Build. Section map approved (defaults). `build-page.py` = the starter; draft **11871** created by `kti.elCreate` (sha 01b140e8…), Yoast by `kti.seoMeta` (kti 2026-12-03b: fix, it restored the copied Yoast keys); 2 fixes saved (names 2 lines, phone row height, "Flexible duration", search over all) → sha ffc06ec952e831f7; layout clean at 5 widths, hand checks OK; live 120 untouched | draft saved |
| 3 | 2026-12-03 | 3 | Signed off by the user (no tweaks); open defaults settled (push keeps the live Yoast title; stand-ins until Stage 4); draft 11871 sha ffc06ec952e831f7 unchanged | nothing |
| 4 | 2026-12-03 | push | Push 1: draft 11871 sha ffc06ec952e831f7 → live 120 (rawSha ffc06ec952e831f7; before e6ef003fe4267cd0 = backup); Yoast desc + keyphrase by `kti.seoMeta`, title kept; push had copied the draft breadcrumb title → put back from backup (kti 2026-12-03c fix); live report logged out clean at 5 widths | live |
| 5 | 2026-12-03 | 4 | Stage 4 skipped (user: "No photo session."): stand-ins 8490 / 8448 kept; page done; live 120 sha ffc06ec952e831f7 unchanged | nothing |
| 6 | 2026-12-03 | 4 | Stage 4 reopened (user: "Wait. Can we start a photo session?"): row 5 withdrawn; Photos session next; live 120 sha ffc06ec952e831f7 unchanged | nothing |
| 7 | 2026-12-03 | 4 | Stage 4 skipped again (user, in the Photos session: "Stop the photo session."): slots measured (review-notes), no prompts written; stand-ins 8490 / 8448 kept; page done; draft 11871 and live 120 sha ffc06ec952e831f7 unchanged | nothing |
| 8 | 2026-12-03 | 4 | Yoast checked on live 120 + draft 11871 (all set); featured image 8490 set on both (user: "Yes, set it"), content sha ffc06ec952e831f7 unchanged, og:image = hero | **live** |
| 9 | 2026-12-03 | 4 | Draft 11871 moved to the trash (user: "delete the draft page"; not deleted permanently); live 120 unchanged (sha ffc06ec952e831f7, featured 8490); later tweaks go on 120 | draft trashed |
| 10 | 2026-12-04 | 3 | All mother pages · Tweaks 1: hero breadcrumb removed (markup + CSS), copy padding-top 50px so the hero keeps its height; report clean (sha 522f99f553dafbda) | **live** |
| 11 | 2026-12-04 | 3 | All mother pages · Tweaks 1 follow-up: hero copy padding-top 50 → 16px (eyebrow 40px from the hero top), user: too much padding (sha 9fd17fda0e32573a) | **live** |
| 12 | 2026-12-04 | 3 | All mother pages · Tweaks 2: sections in the mock-up order 01–21, enquiry after the CTA; 4 mock-up sections added (compare, journey, skills, insights), category cards and logo strip removed; rebuilt by `kti.elPut`, then the compare card fix (sha d5e1c5a45a4e4d5a) | **live** |
| 13 | 2026-12-04 | 3 | All mother pages · Tweaks 3: "Available courses: 280 courses across 14 categories" line back under the what-is strip (book icon, links to #mc-catalogue), user; one `kti.edit` + flush (sha d6434d652f280d90) | **live** |
| 14 | 2026-12-04 | 3 | All mother pages · Tweaks 4: enquiry section removed (one HTML widget; its links → /contact/), hero buttons “Browse All Courses” · “Help Me Choose a Course”; `kti.elPut` + flush (sha 924022a5c2cc332a) | **live** |
