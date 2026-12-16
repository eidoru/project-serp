# Domain: Qatar

One file for every product on https://qatar.knowlesti.com/. **Country part** first, then **one part per product**.
Only Lunch Talks has been built here so far (2026-11-18/19). Moved here 2026-11-21 from the Lunch Talks file.

---

# Country part

## Site facts
| Field | Value |
|---|---|
| Site URL | https://qatar.knowlesti.com/ |
| wp-admin | https://qatar.knowlesti.com/wp-admin/ |
| Login | Hidden by **WPS Hide Login**: `/wp-admin/` returns 404 when logged out. The user signs in in the built-in browser; the session persists |
| Page builder (`shared/domains.md`) | **Avada** (old domain; user, 2026-11-21) |
| Theme · editor | **Avada 7.17.1 + Avada Builder 3.17.1**, Avada Core 5.17.1 (`kti.siteCheck`, 2026-12-15; was Builder 3.16 on 2026-11-18). Elementor 4.4 installed but not used |
| WordPress | 7.2 (2026-12-15; was 7.1.4) |
| Full-width template name | *100% Width* (Avada) |
| Page options to set | template 100% Width · title bar Hide · footer widgets/copyright No · **Show First Featured Image No**. On Avada 7.17 (2026-12-15) `kti.options()` reports the footer fields NOT FOUND: they are now the hidden inputs `_fusion[footer_widgets]` and `_fusion[footer_copyright]` (value `default` → set to `no` before `kti.editorSave`) |
| Theme padding | Avada's 100% Width template pads `#main` 40px left and right: every page here needs `body:has(.<x>-page) #main{padding:0!important}` (Lunch Talk; leadership mother page 2026-12-15) |
| Caching | Cloudflare in front, pages `cf-cache-status: DYNAMIC`, yet a host page cache served the old live page 81405 at its plain URL for about 3 minutes after Push 1 (2026-12-15, as Belize); `?v=` / `?nc=` got the new page at once, but `kti.layoutAt`'s own `?kti=` got the old copy (its first run found no `.ml-page`): after a push, wait ~3 min or pass a URL with `?nc=<time>` |
| Header position | **Left side header (~360px)** → container queries |
| Theme fonts loaded | **Plus Jakarta Sans** (home page, 2026-12-15; was Raleway + Google Sans Text/Display on 2026-11-18). No serif loaded |
| Forms plugin | **Forminator 1.59.0**, active (2026-12-15; was 1.58.6). WPForms Lite 2.0.5.3 also active (the old leadership page uses WPForms 87554; never used by our pages) |
| Contact email | **contact@knowlesti.sg** (the mock-up shows `contact@knowlestii.sg`, which is wrong) |
| Form "From" | Knowles Training Institute Qatar · **clyde@ssgc.group** (WP Mail SMTP From, checked 2026-11-18; force-from off) |
| Phone default | Qatar `qa` +974 |
| Server stable? | **No**: intermittent HTTP 500s on about half of requests (2026-11-18 afternoon, still on 2026-11-19). Report it if it persists. 2026-12-16: `kti.report`'s link check (276 course links at once) got Cloudflare **522** on 218 of them, while curl 3 at a time had found 276/276 200 the same day: on this site check links with curl, a few at a time, and use `kti.layoutAt` for the layout |
| Access confirmed on | **2026-12-15**, built-in browser, signed in already; kti-browser 2026-12-14a installed (was 2026-11-27a). First: 2026-11-18 |

## URLs
| Page | URL |
|---|---|
| Corporate training courses hub | https://qatar.knowlesti.com/corporate-training-courses-in-qatar/ (categories are tabs; Leadership also has `/leadership-skills-training-courses-workshops-in-Qatar/`) |
| Customized page | https://qatar.knowlesti.com/customized-corporate-training-in-qatar/ (page 90199, found 2026-11-18) |
| Lunch talks hub | https://qatar.knowlesti.com/lunch-talks-in-qatar/ (found 2026-11-18) |
| Home page | https://qatar.knowlesti.com/ (page **13307**, published Gutenberg `wp:html` block, classes `kqh-`; not a Code Block, so `kti.grep`/`kti.edit` refuse it: edit by REST with a sha check). Special-run edits: `home-page/audit-log.md` (2026-12-15) |
| Contact · About | https://qatar.knowlesti.com/contact-us/ · https://qatar.knowlesti.com/about-us/ |
| Privacy | https://qatar.knowlesti.com/privacy-policy/ (**404** on 2026-12-15) |
| Reviews page | https://qatar.knowlesti.com/knowles-training-institute-review-qatar/ (site menu); the home page's "Read All Reviews" goes to https://knowlesti.sg/knowles-training-institute-reviews/ (2026-12-15) |
| Reviews on the home page | Verizon Media · Singapore Police Force · Ministry of Education · Euraco (quotes with their course, 2026-12-15) |
| Social | LinkedIn https://www.linkedin.com/company/knowles-training-institute/ · Facebook https://www.facebook.com/KnowlesTrainingInstitute (as linked on the hub page) |
| Footer domain link text | qatar.knowlesti.com |
| Site logo | https://qatar.knowlesti.com/wp-content/uploads/2025/03/Knowles-Training-Institute-Qatar-Retina-Mobile-Logo-200x200-1.png (the Lunch Talk's footer logo; read by `kti_starter.site_footer`, 2026-12-15) |
| Footer Quick Links + Course Category URLs | built into `lunch-talks/build-page.py` (looked up at build time) |
| Footer details (the home page's) | user, 2026-12-15 (leadership Tweaks 6): *"use the footer details instead in the home page"*. The home page (13307, `footer.kqh-foot`) has: Quick Links + **Download Course Brochure** `/download-2021-brochure/` · Course Categories = Leadership Training · Management Training · Corporate Communication · Sales Training · Negotiation Skills · Customer Service · Soft Skills · HR Management, each `/<slug>-training-courses-in-qatar/` (slugs: leadership, management, corporate-communication, sales, negotiation-skills, customer-service, soft-skills, human-resource-management; all 200, 2026-12-15) · Contact: phone **+65 6714 6663** (`tel:+6567146663`) first · © bar: Copyright © 2026–2027 · Knowles Training Institute Qatar (→ home) · All Rights Reserved · Privacy Policy / Terms and Conditions / Cookies (knowlesti.sg/privacy-policy/, /terms-conditions/, /cookies/), "|" between. Applied (2026-12-15, user: "update the footer on all Qatar pages"): leadership draft 92358 (Tweaks 6) · Lunch Talk 79666 (live) · lunch mother draft 92558 (MP Lunch Talks · Tweaks 1 follow-up 2, sha 837c5ae7a3919118) |

## Country content (every product)
| Field | Value |
|---|---|
| Cities / regions | Doha · Al Rayyan · Al Wakrah & Al Daayen · Al Khor & Al Shamal · Umm Salal & Al Shahaniya (from the Lunch Talk mock-up 3) |
| Map | `map/qatar-map.json` (country + 8 municipalities + 20 places; geoBoundaries + OSM Nominatim, 2026-11-18) from `map/map-config.json` |
| Contact details | (not recorded yet) |
| National goal or vision | (not recorded yet) |
| Key sectors | (not recorded yet) |
| Photo style (people, dress, places) | *To write at the next Stage 5, from `lunch-talks/image-prompts.md`* |
| Stand-in images | **90157** qatar-office-banner.webp · **90224** qatar-21st-century-skills-hero-doha-corniche-west-bay.webp · **87855** meeting-4784909_1280.jpg · **90160** doha-waterfront-hero.webp (used by the Lunch Talk, 2026-11-18; `lunch-talks/section-map.md`) |

---

# Lunch Talks

| Field | Value |
|---|---|
| Status | done 2026-11-19 · **Live, but the last tweak is preview only**: the mobile alignment tweak of 2026-11-19 (sha `164a4ca193f33b2b` = `lunch-talks/page-copy.html`) is in the preview autosave, **not Updated** |
| Staging page title | 10 Ways To Overcome A Fear Of Networking Lunch Talk |
| Staging page URL | https://qatar.knowlesti.com/10-ways-to-overcome-a-fear-of-networking-lunch-talk/ |
| Staging post ID | **79666** |
| Staging edit URL | https://qatar.knowlesti.com/wp-admin/post.php?post=79666&action=edit |
| Lunch Talk form ID | **Forminator form 90291** "Lunch Talks Enquiry in Qatar" (created 2026-11-18 by import, phone default `qa`, from clyde@ssgc.group = WP Mail SMTP sender). Reuse it on every Qatar Lunch Talk. **Open (2026-12-01):** still the old consent line (no "…in line with the privacy policy" link); the other domains' forms were fixed, Qatar skipped for now (user) because the site was not signed in, and `/privacy-policy/` answered 404. Fix it with `shared/tools/form-fix.js` (`shared/rules/forms.md` → Changing a live form) once signed in |
| Final images | 90296 (hero) · 90297 (workplace) · 90295 (delivery) · 90294 (CTA) |
| Brand colours | maroon / burgundy primary, navy headings, gold accent rule; the full palette is in `lunch-talks/DESIGN.md` |
| Linked pages | the Customized page is linked from §8 "Explore Customisation Options" (new tab; user, 2026-11-18, final) |

## First-page decisions (answered on the first page, 2026-11-18/19)
| # | Decision | Qatar's answer |
|---|---|---|
| 1 | Look | own templates → `lunch-talks/DESIGN.md` |
| 2 | "Hybrid" delivery | yes (kept; the supervisor checklist's ban is still open) |
| 3 | Section order | … Related → FAQ → CTA → Get in touch (U8) |
| 4 | Get in touch | label only (U9) |
| 5 | §10 cards | Top 6 from the hub, "Top 6 Lunch Talks for Qatar" (2026-11-19) |
| 6 | Photos on phones | all hidden ≤767px (2026-11-19) |
| 7 | Section padding | 24px |
| 8 | Supervisor-checklist fixes | none (applied, then undone) |
| 9 | Form "From" | clyde@ssgc.group |
| 10 | Missing pages | customised + privacy pages both exist |

## Mock-ups on file
`lunch-talks/templates/template-1–5.png` (**design only**, sections 01–13). They show an "Active Listening" talk, but the
Qatar build uses the staging post's topic, *10 Ways To Overcome A Fear Of Networking*. Ignore the mock-ups' title and copy.
1. 01 Hero · 02 About · 03 Framework (10-behaviour ring)
2. 04 Agenda (durations + 5-stage flow) · 05 Who should attend · 06 Workplace application
3. 07 Delivery options · 08 Customisation (sliders) · 09 Locations (map + region cards)
4. 10 Related lunch talks · 11 FAQ (20 questions, accordion) · 12 Next-step CTA
5. 13 Get in touch (enquiry form + contact details)

## Notes
- The staging page is **published and public**, so every Update is visible live. The agent never clicks Update; the
  user checks the preview and updates it.
- Reference build for Lunch Talks: `countries/Qatar/lunch-talks/build-page.py`.

---

# Leadership Mother Page
| Field | Value |
|---|---|
| Status | done 2026-12-15 (final photos live: Push 3, sha 92ca574577d463eb) |
| Page title (= H1) | Leadership Training Courses in Qatar |
| Live page URL | https://qatar.knowlesti.com/leadership-training-courses-in-qatar/ |
| Live post ID | **81405** (publish, title "Leadership Training Courses in Qatar", slug `leadership-training-courses-in-qatar`, template default, parent 0, no featured image, modified 2026-12-12, 8 revisions, rawSha `7a3e7a51d5205f6b`; Yoast title / description / keyphrase / breadcrumb empty; read 2026-12-15); never edited until the user says "push to live" |
| Live page builder | **Avada Builder** (2026-12-15): `fusion_builder_container` / `fusion_text` / `fusion_imageframe` blocks, 47,788 bytes: intro, a 31-place city line, 74 linked courses with a line each (its text says "44"), the KTI logo, the Singapore office line, **WPForms 87554**. Backup: `motherpages-leadership/live-page.html` (sha 7a3e7a51d5205f6b) |
| Draft slug | leadership-training-courses-in-qatar-draft (free, 2026-12-15) |
| Draft post ID | **92358** (draft, created 2026-12-15 by `kti.create`, template 100% Width, slug `leadership-training-courses-in-qatar-draft`) |
| Draft edit URL | https://qatar.knowlesti.com/wp-admin/post.php?post=92358&action=edit |
| Draft preview URL | https://qatar.knowlesti.com/?page_id=92358&preview=true |
| Pushed to live | **Push 1** 2026-12-15 (user): draft 92358 sha `3ac48992186f98e1` → live 81405, rawSha `7a3e7a51d5205f6b` → **`0192d13f158e83c8`** (then the editor save of options + Yoast made it `7b097b065358a300`); template 100% Width, title bar No, first featured image No, footer widgets/copyright `no`, Yoast title / description / keyphrase / breadcrumb from the section map; stand-ins live (photos on hold). The draft stays the working copy · **Push 2** 2026-12-15 (user): draft sha `75cb992838dcbdc1` (Tweaks 7: Qatar-looking stand-ins, square bottom-left hero corner) → live, rawSha `7b097b065358a300` → **`4deb31af6b3bf5db`** (the next push's `expectLive`); no editor step (options and Yoast kept from Push 1) · **Push 3** 2026-12-15 (user: "Push to live"): draft sha `92ca574577d463eb` (Stage 4 final photos) → live, rawSha `4deb31af6b3bf5db` → `2f39e5c83ee37e62`; then the editor save (options + Yoast, to rebuild Yoast's og:image for the new featured image 92844) → **`8fc7a65fca66524d`** (the next push's `expectLive`) |
| Enquiry form ID | **none** (user, 2026-12-14: no enquiry section on leadership pages; every enquiry button → the Contact page https://qatar.knowlesti.com/contact-us/). No form imported |
| Map | none (the Qatar mock-ups show no map; LEADERSHIP-PAGE.md → Stage 0) |
| Leadership courses | **74** linked on the live page 81405 (its text still says 44: the 44 titles every domain has + 30 two-day titles), every link 200 with content (`kti.siteCheck`, 2026-12-15) → `motherpages-leadership/course-catalogue.md` (the mock-ups' 6 areas: 13 · 11 · 10 · 8 · 14 · 18) |
| Final images | the user's final set of 6 (2026-12-15), in `motherpages-leadership/images/` (code 1kehcd), uploaded: **92844** hero · **92846** pathways · **92843** applications · **92847** insights · **92845** CTA backdrop (BG-01) · **92848** spare (no slot); Media Library alt texts set. The earlier 10 were never uploaded |
| Featured image · Yoast | **92844** (the hero, set on draft 92358 by `kti.finalPhotos`, on live 81405 by Push 3, 2026-12-15; `ogIsHero` true logged out); Yoast as Push 2; Yoast scores stored 2026-12-16 by an editor save (SEO 85, readability 60; idea 72), rawSha unchanged |

Decisions: the defaults in `products/motherpages-leadership/LEADERSHIP-PAGE.md` hold unless a job command says
otherwise; note any other answer here with its date.
- 2026-12-15: job started with `/motherpages-leadership Qatar` as a **special run** (user): mock-ups + design plan from
  `~/Downloads/Qatar/Qatar-mockup/` (`Template 1–7.png`, in page order → `templates/template-1…7.png`;
  `Qatar-design-plan.md`), final photos from `~/Downloads/Qatar/Qatar-images/` (*"Use the WebP ones"*, renamed to our
  spec into `motherpages-leadership/images/`), *"in the drafting stage, just use placeholders"* (stand-ins; the user
  has not uploaded the photos yet).

---

# Lunch Mother Page
| Field | Value |
|---|---|
| Status | done 2026-12-15 |
| Page title (= H1) | Lunch & Learn Talks in Qatar |
| Live page URL | https://qatar.knowlesti.com/lunch-talks-in-qatar/ |
| Live post ID | **79516** (publish, title "Corporate Lunchtime (Lunch & Learn) Talks in Qatar", slug `lunch-talks-in-qatar`, template default, no featured image, modified 2026-12-08, 40 revisions, rawSha `83031e97ed3fce9c`; read 2026-12-15); never edited until the user says "push to live" |
| Live page builder | **Avada Builder** (2026-12-15): `fusion_builder_container` / `fusion_text` / `fusion_imageframe` blocks, 112,200 bytes: the "Top 33" download band with **WPForms 86757**, "Over 100 … talk topics", a 31-place city line, "60-90 minutes", one A–Z list of 232 talks with prices (USD 661.00 – 1,079.96 against a struck price), the partner-logo image, the KTI logo. Backup: `motherpages-lunch/live-page.html` (sha 83031e97ed3fce9c) |
| Draft slug | lunch-talks-in-qatar-draft (free: no page of any status has it, 2026-12-15) |
| Draft post ID | 92558, **in the trash since 2026-12-16** (user: *"Push to live. Afterwards, remove the draft."*; it matched live 79516, 0e5b50c5dcf0cf3f; not deleted permanently: restorable from Pages → Trash, slug now `…-draft__trashed`). Later tweaks: `kti.edit` / `kti.saveHtml` on **live 79516** (`expectSha` 0e5b50c5dcf0cf3f) · was: created 2026-12-15, Stage 2, slug `lunch-talks-in-qatar-draft`, title "Lunch & Learn Talks in Qatar (Draft)", template 100-width.php, one Avada Code Block |
| Draft edit URL | https://qatar.knowlesti.com/wp-admin/post.php?post=92558&action=edit |
| Draft preview URL | none (draft trashed 2026-12-16) |
| Pushed to live | **Push 1: 2026-12-15** (user: "push to live"): draft 92558 sha `0f6a0f8049aaf7ba` → live 79516 (rawSha before `83031e97ed3fce9c` = the backup, after the push `67601d0cab2d7a49`, after the editor saves **`f57fd5fb254f15fc`** = Push 2's `expectLive`); template 100% Width; title, slug and Yoast title kept (Yoast title blank: the site default); Yoast description + keyphrase from the section map; title bar, first featured image, footer widgets and copyright `no` (Avada 7.17 hidden inputs `_fusion[footer_widgets]` / `_fusion[footer_copyright]`). **Push 2 and 3: 2026-12-15** (Stage 4, user: "push to live" for the stage): the hero photo (draft sha `8e9bef16df1b7ddb`), then its crop (`b2bfd31ceba5d54c`); live rawSha `f57fd5fb254f15fc` → `096d45b652d27a1c` → `efc7f5431e8c0b82` → after the editor save (needed for og:image) **`32f305716f4e2f66`** = the next push's `expectLive`; options and Yoast held through the pushes. **Push 4: 2026-12-16** (Tweaks 3, the 17 categories; user: "Push to live"): draft `859cb995cf493527` → live rawSha `32f305716f4e2f66` → **`662fbd0405cfb3ab`**; no editor save. **Push 5: 2026-12-16** (Tweaks 3 follow-ups: scrolling pills, Pager B, counts hidden, help steps on one line, "How a lunch talk works"; user: "Push to live. Afterwards, remove the draft."): draft `0e5b50c5dcf0cf3f` → live rawSha `662fbd0405cfb3ab` → **`5f67aaaef7f8cc9a`**; no editor save (options, Yoast, featured 92860 held); then draft 92558 moved to the trash. Later rounds edit live 79516 |
| Enquiry form ID | **92480** "Lunch Talks Hub Enquiry (Qatar)" (2026-12-15, Stage 0 N6): Qatar has no leadership form (user, 2026-12-14), so the newest lunch hub form of another domain, Greece 9435 as re-exported (`shared/tools/.bridge/form-gr-lunch-reexport.json`), localised → `form-qa-lunch.json`: name, slug `lunch-talks-hub-enquiry-qatar`, subject *Lunch Talk Enquiry (Qatar)*, Contact Number `qa`, from Knowles Training Institute Qatar · clyde@ssgc.group (the WP Mail SMTP sender), to contact@knowlesti.sg, the email's navy `#0c3455` → wine `#8F0E35` (lines `#E2E6EF`, `#F6F7FB`); fields Name · Email · Contact Number · Message · Consent · reCAPTCHA; `check-form.py` OK; imported through Forminator's Import popup (it opened late: ideas #41); the re-export equals the file field for field (sha f808582eb9b07e14, `form-qa-lunch-reexport.json`). "Hub" because form 90291 "Lunch Talks Enquiry in Qatar" serves the talk pages. On no page yet. The other forms (90291, 90267, 90197) stay as they are |
| Talks and areas | **232 talks in 17 areas**, all shown on the page since Tweaks 3 (user, 2026-12-16: the kit's 17 categories; AI & Digital = the kit's 6 talks, 3 from Technology and 3 from Sales; before, 16 areas shown as 8) (`DESIGN.md` → Areas) → `motherpages-lunch/talk-catalogue.md` (2026-12-15): the same talk set as Greece, Czech Republic, Mauritius and Portugal, so their hand-checked areas are used row by row (1 name fixed: Developing a Lunch and Learn); the same 232 links as the backup; all 232 answer 200 with content (139 at the first pass, the other 100 after Cloudflare 522s on a slow sequential re-check, 2026-12-15: ideas #71) |
| Theme | **the kit's own look** (product default 2): Plus Jakarta Sans 800 + Inter, navy `#0B1F4D`, wine `#8F0E35`, amber `#F2A01A` rules and tagline, blue / teal / purple / pink area accents, near-white and mist `#F6F7FB` bands → `motherpages-lunch/DESIGN.md`. Shares Qatar's maroon + navy brand pair with the leadership draft 92358 (`#7A1737` / `#141B3F`); differs by its light pink-wash hero, amber accents, mist bands and Inter body |
| Map | none (the lunch kit shows no map, 2026-12-15) |
| Published figures | the hub (2026-12-15): 232 talks, "60-90 minutes", "Over 100 … topics", +65 6714 6663 (site header); the home page: "500+ Courses", "1,000+ Satisfied clients", "Qatar‑wide", "Onsite, virtual or blended", "Expert-led training", trainers "experts in their own fields". The kit's "30–120 mins", "500+ Organizations Trained" and "50,000+ Professionals Trained" are published nowhere for Qatar |
| Stand-ins (this page) | hero **90601** `2026/12/lunch-talk-qatar-hero.webp` (1600×1600, a lunch scene); not on the leadership draft 92358 (88721, 87889, 89195, 90156 since Tweaks 7, 2026-12-15) |
| Final images | the user's hero photo `motherpages-lunch/images/lunch-talks-qatar-hero-5ew91v.webp` (code 5ew91v): since 2026-12-15 (user, after Push 1) the user's new photo, 1200×1200 (`~/Downloads/lunch-talk-qatar-hero.webp`: a lunch meeting by the window, a presenter standing, West Bay behind), in place of the kit's (`~/Downloads/Qatar-Lunch-Kit/Qatar-Lunch-Hero.webp`, 1254×1254, kept there); uploaded by the user 2026-12-15 as media **92860** (alt set); on the page since Stage 4 (2026-12-15), `object-position: 50% 28%` |
| Featured image · Yoast | live 79516 and draft 92558: featured image **92860** (the hero, Stage 4 2026-12-15; og:image = the hero after the editor save). **Live Yoast title and breadcrumb title "Lunch & Learn Talks in Qatar"** (= the H1; user, 2026-12-15, after Stage 4; until then blank, the site default from the page title). Before: Draft 92558 (2026-12-15): Yoast title "Lunch & Learn Talks in Qatar", description and keyphrase from the section map, breadcrumb = H1; no featured image (Stage 4) |

Decisions: the defaults in `products/motherpages-lunch/LUNCH-MOTHER-PAGE.md` hold unless a job command says
otherwise; note any other answer here with its date.
- 2026-12-15: job started with `/motherpages-lunch Qatar` as a **special run** (user): *"The templates are in
  /home/eidoru/Downloads/Qatar-Lunch-Kit. There's a readme file, it might be notable."* The kit: `Part-1–3.png` →
  `templates/template-1–3.png` (desktop, page order; `Qatar-Lunch-Directory.png` is the three joined), `Mobile-page.png` →
  `templates/mobile.png`, `Readme-Lunch.txt` → `templates/kit-readme.txt`, `Lunch-Topics.csv` → `templates/kit-topics.csv`,
  `Qatar-Lunch-Preview.html` → `templates/kit-preview.html` (embedded images stripped), `Qatar-Lunch-Hero.webp` →
  `images/lunch-talks-qatar-hero-5ew91v.webp`. The readme's open points are answered in `section-map.md` → The kit's readme.
- 2026-12-15 (user, at the Intake checkpoint): section map approved: layout B (the kit) with the family catalogue as a
  second library option on the draft; H1 "Lunch & Learn Talks in Qatar"; the live page's talk names; the other lunch
  hubs' facts band with Qatar's figures; "Request a Proposal"; form 92480; stand-in 90601 (the user's photo needs
  adjusting); no FAQ, map, testimonials or prices; Plus Jakarta Sans + Inter.
- 2026-12-15 (user, after Stage 4: *"Yes, match the H1"*): the live page's Yoast title and breadcrumb title = the H1
  "Lunch & Learn Talks in Qatar" (the product default keeps the live page's own title); the WordPress title stays. A later
  push copies no Yoast field, so this holds.

---

---

# Corporate Mother Page
| Field | Value |
|---|---|
| Status | built 2026-12-16 (live, pushed) |
| Page title (= H1) | Corporate Training Courses in Qatar |
| Live page URL | https://qatar.knowlesti.com/corporate-training-courses-in-qatar/ |
| Live post ID | **70103** (publish, title "Corporate Training Courses In Doha, Qatar", slug `corporate-training-courses-in-qatar`, template default, parent 0, no featured image, modified 2026-12-07, **36 revisions**, rawSha `803ce813d4c3a696`; Yoast title "Corporate Training Courses in Qatar", a Yoast description; read 2026-12-16); never edited until the user says "push to live" |
| Live page builder | **Avada Builder** (2026-12-16): one vertical `fusion_tabs` (14 tabs, ids `tab-<hash>` / `fusion-tab-<hash>`), a `fusion_accordion` per tab with one toggle per course (277 toggles, 276 course links), `fusion_text` prose (a 31-place city line, generic text, "less than 1 working day", the Singapore office), the KTI logo, **WPForms** (`fusion_widget type="WPForms_Widget"`); 214,293 bytes. Backup: `motherpages-corporate/live-page.html` (sha 803ce813d4c3a696) |
| Draft slug | corporate-training-courses-in-qatar-draft (free: no page of any status has it, 2026-12-16) |
| Draft post ID | 93301, **in the trash since 2026-12-16** (user: *"If the draft hasn't been pushed yet, push it now. Afterwards, remove the draft."*; it matched live 70103, 37053810d2cd9e3d, so no second push; not deleted permanently: restorable from Pages → Trash, slug now `…-draft__trashed`). Later rounds (the photos): `kti.finalPhotos` / `kti.edit` on **live 70103**, then the editor save for og:image. Was: draft, created 2026-12-16 by `kti.create` like 70103; template 100% Width; title bar, first featured image and footer widgets/copyright off (`_fusion[footer_widgets]` / `_fusion[footer_copyright]` = no); Yoast title, description, keyphrase and breadcrumb = section map → SEO) |
| Draft edit URL | https://qatar.knowlesti.com/wp-admin/post.php?post=93301&action=edit |
| Draft preview URL | https://qatar.knowlesti.com/?page_id=93301&preview=true |
| Pushed to live | **Push 1: 2026-12-16** (user: "Can you push this to live?", photos later): draft 93301 sha `37053810d2cd9e3d` → live 70103 (rawSha `803ce813d4c3a696` = the backup → `26ffd21ed3a90afb`; after the editor save `6a604eebfc8aa3a4` = the next `expectLive`); live keeps title "Corporate Training Courses In Doha, Qatar", slug and Yoast title; template 100% Width, title bar, first featured image, footer widgets and copyright `no`; Yoast description, keyphrase, breadcrumb = section map → SEO; Yoast SEO 85 / readability 60; stand-ins 93278 / 93282 live, no featured image yet (og:image empty until the Stage 4 push + editor save) |
| Enquiry form ID | **none** (2026-12-16, product default 1: the look is the leadership page 81405, which has no form, user 2026-12-14): no form, no enquiry section; every enquiry button opens the Contact page https://qatar.knowlesti.com/contact-us/ in a new tab, as on the leadership page. No form imported (section map Q6) |
| Courses and categories | **276 courses in 14 categories** (277 listings) → `motherpages-corporate/course-catalogue.md` (2026-12-16): category names = the hub's tab titles without "Courses", a new line each; checked against the backup (the same 276 links); 276/276 links 200 with content (curl, 2026-12-16; Nurturing Your Self-Esteem redirects to the Self-Esteem page: section map Q9) |
| Look | **the Qatar leadership page, live 81405** (product default 1), read at build time from `motherpages-leadership/reference-81405.html` (its fonts link, stylesheet and page script as served, 2026-12-16, sha 1cc0939b4fe51081), the leadership builder as the markup reference (section map Q8) |
| Map | the Qatar outline of the leadership page's §11 (its builder's `qmap()`, from `map/qatar-map.json`), as the leadership page |
| Final images | |
| Featured image · Yoast | live 70103 (2026-12-16): no featured image; Yoast title "Corporate Training Courses in Qatar", description set, keyphrase and breadcrumb empty |

Decisions: the defaults in `products/motherpages-corporate/CORPORATE-PAGE.md` hold unless a job command says
otherwise; note any other answer here with its date.
- 2026-12-16 (user, after the Intake report): *"What do you mean Greece's. Just refer to Qatar."*: the page's files refer to
  Qatar only: category names from Qatar's hub tabs, course picks from Qatar's catalogue, no other country named.
- 2026-12-16 (user): **signed off** after Tweaks 1–11 (draft sha 37053810d2cd9e3d); defaults settled: stand-ins until Stage 4,
  Lunch & Learn kept, the push keeps the live title / slug / Yoast title, Nurturing Your Self-Esteem kept (`review-notes.md`).

---
