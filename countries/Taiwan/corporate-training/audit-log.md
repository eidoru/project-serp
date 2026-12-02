# Audit log · Taiwan · Corporate Training Courses

| # | Date | Stage | What | Website |
|---|---|---|---|---|
| 1 | 2026-12-01 | 0 | Country + courses set up (special run: build on the live page); 82163 (sha 9c6ea94de4271348, raw 8961758331bc55bb) backed up to live-page.html; map reused from the page; form 82707 kept; check exits 0 | nothing |
| 2 | 2026-12-01 | 1 | Mock-ups from ~/Downloads/Taiwan/corporate-training (8 → 28 slices); DESIGN.md + section-map.md (live words, new look, 9 open questions); SEO check OK; page sha 9c6ea94de4271348 unchanged | nothing |
| 3 | 2026-12-01 | 1 | Answers recorded (test draft page, photos kept, no national goal, category pages, Pulau Sambu review + equal logo boxes, map redrawn floating); live-vs-standard.html; words still open; page sha 9c6ea94de4271348 unchanged | nothing |
| 4 | 2026-12-01 | 1 | Section map approved (live words, 6 popular course pages, map labels 17 px); page sha 9c6ea94de4271348 unchanged | nothing |
| 5 | 2026-12-01 | 2 | New draft test page 82720 (`kti.create`, slug 21st-century-skills-course-taiwan-test) built from build-page.py; featured 82695, options + SEO set; 3 fix saves (CTA photo hide, phone padding, form rows, button wrap); report clean at 5 widths (preview, signed in); sha 9f578e90ba9b980f; 82163 untouched (9c6ea94de4271348) | draft saved |
| 6 | 2026-12-01 | 3 | Tweaks 1: 21 items on draft 82720 (no hand lines or hero chips, full-height blurred hero photo, Merriweather (U31), live page palette, 10 sections redesigned, grids = photo height); 2 saves; report clean at 5 widths; sha c15bc467b8d19f2f; 82163 untouched | draft saved |
| 7 | 2026-12-01 | 3 | Tweaks 2: 18 items on draft 82720 (lower hero, side labels removed, glance/why/challenges/apply/framework/prereq/pricing/process redesigned, white glyphs, IMG-12 on the contact card); 1 save; report clean at 5 widths; sha 0dee3828d5da1dcd; 82163 untouched | draft saved |
| 8 | 2026-12-01 | 3 | Tweaks 3: 10 items on draft 82720 (facts row in content width, glance/why/challenges/apply/framework/course cards redesigned, prereq aligned, day 1 = 8 items, CTA strip padding bug fixed 139 → 45px); 2 saves; report clean at 5 widths; sha 480ccb6a882bc827; 82163 untouched | draft saved |
| 9 | 2026-12-01 | 3 | Tweaks 4: 11 items on draft 82720 (one-line facts, snapshot lead, why list, fixed arrows, situation cards, framework road, no agenda wraps, reviews intro, subgrid course cards, CTA boxes with lines); 4 saves; report clean at 5 widths; sha 9bce485e306a1b5c; 82163 untouched | draft saved |
| 10 | 2026-12-01 | 3 | Tweaks 5: 3 items on draft 82720 (one-line hero facts, skill pills in the snapshot takeaway, CTA boxes without borders); 1 save; report clean at 5 widths; sha 4878ecf33ff57830; 82163 untouched | draft saved |
| 11 | 2026-12-01 | 3 | Tweaks 5 follow-up: hero facts with equal gaps; snapshot answer joined to the lead paragraph; 1 save; sha adb23cd1445d081d; 82163 untouched | draft saved |
| 12 | 2026-12-01 | 3 | Tweaks 6: equal hero facts on shared rows, snapshot and why redesigned, open CTA strip; 1 save; report clean at 5 widths; sha a05b04b055ac8ac1; 82163 untouched | draft saved |
| 13 | 2026-12-01 | 3 | Tweaks 7: hero fact cards, why header left-aligned, longer CTA lines 01/02; 1 save; sha 397fa4574c1b407f; 82163 untouched | draft saved |
| 14 | 2026-12-01 | 3 | Tweaks 7 follow-up: CTA lines 01/02 to 2 lines; hero facts strip back to the domains' pattern (deep-green bar, icon tiles, dividers); 2 saves; report clean at 5 widths; sha 0a9a7cbc3dbd9ce7; 82163 untouched | draft saved |
| 15 | 2026-12-01 | 3 | Hero facts fix: icon tiles centred (leftover span rules removed), titles seated on their lines; 2 saves; sha 3906be8c5d2b80c5; 82163 untouched | draft saved |
| 16 | 2026-12-01 | 3 | Hero facts: shorter wording (user's pick) at 15/13px, nothing wraps, 4 equal facts; 1 save; report clean at 5 widths; sha d04101072cfe9e01; 82163 untouched | draft saved |
| 17 | 2026-12-01 | 3 | Signed off (user). Final page saved over live 82163 (sha 9c6ea94de4271348 → d04101072cfe9e01, first paste over the backed-up raw 8961758331bc55bb); live report clean logged out at 5 widths; draft 82720 moved to the trash | live |
| 17 | 2026-12-01 | — | Audit check (read-only, session "All pages · Audit (resize)"): the side-menu column jump measured on draft 82720 (signed-in preview) at 10 widths; at a 1180 px window (850 px column) all 11 photo sections stack with 770×481 photo bands (pages ~1.4–1.8× taller) and the CTA photo is hidden; 1280 px (950 px column) stays side by side. 4 tweak items below; nothing saved; 82163 untouched | nothing |

## Audit check, 2026-12-01 · side-menu column jump (read-only)

Why: on taiwan.knowlesti.com the side menu appears from a ~1150 px window, so the page column is the window − 330 px
(1180 → 850, 1280 → 950) and narrower than at 1024–1100 px windows (no side menu). Every side-by-side photo layout here
sits in `@container ctc (min-width:900px)` and the CTA photo is hidden by `@container ctc (max-width:899px)`
(`build-page.py` line 419), so **windows of about 1150–1229 px** get the tablet layout (`shared/rules/layout-rules.md`
→ Responsive, "Side-header sites"). Measured on the test draft 82720 (preview, signed in, side menu shown) at
320 · 375 · 768 · 1024 · 1100 · 1180 · 1280 · 1366 · 1440 · 1920.

| Section | 1100 px window (col 1100) | 1180 px window (col 850) | 1280 px window (col 950) | 1440 (col 1110) |
|---|---|---|---|---|
| `ctc-hero` IMG-01 + blur backdrop | side 572×556, section 648 | **stacked** 770×433, section **1025** | side 494×608, 700 | 577×559, 651 |
| `ctc-apply` IMG-02 | side 412×232, 856 | **stacked** 770×481, **1526** | side 349×196, but section **1066** | 416×234, 858 |
| `ctc-scenarios` IMG-03 | side column 398×553, 850 | **stacked** 770×481, **1253** | 338×598, 889 | 402×553, 850 |
| `ctc-choose` IMG-04 | 398×721, 1059 | **stacked** 770×481, **1399** | 338×722, 1013 | 402×721, 1060 |
| `ctc-audience` IMG-05 | 412×232, 933 | **stacked** 770×481, **1396** | 349×196, 937 | 416×234, 936 |
| `ctc-assess` IMG-06 | 398×431, 728 | **stacked** 770×481, **1176** | 338×520, 811 | 402×431, 728 |
| `ctc-local` IMG-07 | 398×521, 845 | **stacked** 770×481, **1270** | 338×610, 929 | 402×521, 845 |
| `ctc-formats` IMG-08 | 398×484, 781 | **stacked** 770×481, **1206** | 338×484, 775 | 402×484, 781 |
| `ctc-resources` IMG-09 | 412×232, 720 | **stacked** 770×481, **1278** | 349×196, 818 | 416×234, 722 |
| `ctc-evidence` IMG-10 | 398×431, 769 | **stacked** 770×481, **1176** | 338×476, 767 | 402×431, 770 |
| `ctc-cta` IMG-11 (`ctc-cta__bg`) | side 550×467, 467 | **photo hidden** (≤899 rule) | side 475×562, 562 | 555×468, 468 |
| `ctc-enquire` IMG-12 | aside 391×184, 1064 | aside stacked, photo 768×432, **2023** | 332×165, 1106 | 395×204, 1064 |

320 / 375: no photos shown (as designed). 768: everything stacked (tablet, as designed). 1366 (col 1036) and 1920: side by side, normal.

**Tweak items for the next course page tweak session** (fix as the Customized page's Tweaks 7 did, 2026-12-01; saves go to 82720):
1. Hero: side by side (the `min-width:900px` hero block) down to a 768 px column; stack only ≤767px.
2. CTA: show the CTA photo and keep it side by side down to 768 px (move the `max-width:899px` hide to `max-width:767px`).
3. The 9 content sections with a photo (apply · scenarios · choose · audience · assess · local · formats · resources ·
   evidence) and the enquiry aside: keep their two-column layouts down to 768 px, so 1150–1229 px windows don't get
   nine 770×481 photo bands (the page grows by ~4,500 px at 1180).
4. At 950 px columns the two-column sections already grow (apply 858 → 1066, CTA 468 → 562, scenarios photo 598 tall);
   after items 1–3, check 1180 and 1280 again and cap photo heights where a section grows more than ~20 %.
| 18 | 2026-12-01 | 3 | After sign-off: form → 82780 (India's 82396 localised; stopgaps 82775, 82778 off the page), full "Delivered across Taiwan" fact, why lines/title reworded; 4 live saves; live report clean at 5 widths; sha 4733e9e0cb5aef34 | live |
| 19 | 2026-12-01 | — | All pages · Tweaks 1: the page's form 82780 compared with India's 82396 (full export diff): same fields, settings and email body; only the country, `tw` and the email placeholder (.com, India .in) differ. Nothing to fix (sha 4733e9e0cb5aef34) | nothing |
| 19 | 2026-12-01 | 3 | Unused course forms deleted (user OK): 82707, 82775 (no submissions); 82778 kept (1 submission); live page still on form 82780 | nothing on the page |
| 20 | 2026-12-01 | 3 | Phone field: dial code +886 and the placeholder on one line (both 15px, line box 42px in the 44px field; centres measured equal); 1 live save; sha ad0f79e872a2bac4 | live |
| 21 | 2026-12-01 | 3 | Form → 82783 in the user's reference layout (Name+Email, Phone+Participants, Training needs, linked consent, reCAPTCHA, Send My Enquiry; no Company); privacy line "…to respond to your enquiry"; 1 live save; live report clean at 5 widths; sha a709940df00608e5. Browser: 26 Tawk.to cookies cleared (they made taiwan.knowlesti.com answer 400) | live |
| 22 | 2026-12-02 | 3 | Apply cards: six skill lines lengthened (a third skill, mostly the mock-up's), all 8 descriptions measured at 2 lines at 1440 and 1920; 1 live save; live check clean (1920/1440/768); sha 9c36a96dcce4aba1. Tawk.to cookies cleared again (400 on wp-admin) | live |
