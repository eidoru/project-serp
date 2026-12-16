# Domain: Nigeria

One file for every product on https://nigeria.knowlesti.com/. **Country part** first (the same for every product),
then **one part per product**. A site fact found later goes here once, with its date.
Model: `countries/Pakistan/DOMAIN.md`.

---

# Country part

## Site facts
| Field | Value |
|---|---|
| Site URL | https://nigeria.knowlesti.com/ |
| wp-admin | https://nigeria.knowlesti.com/wp-admin/ |
| New page URL (create) | https://nigeria.knowlesti.com/wp-admin/post-new.php?post_type=page |
| Login | hidden custom login (WPS Hide Login 1.9.20): the user signs in (2026-12-02) |
| Page builder (`shared/domains.md`) | **Elementor 4.4.2** (new domain): pages are Elementor containers with HTML / shortcode widgets (Customized 8417, 2026-12-02) |
| Theme · editor | **Astra 4.14.3** + Elementor; page meta `site-content-layout: page-builder`, `ast-site-content-layout: full-width-container`, `site-post-title: disabled`, `site-sidebar-layout: no-sidebar` (2026-12-02) |
| Code Block encoding | n/a (no Avada): Elementor stores the widgets as JSON in `_elementor_data` |
| Page option field names | n/a (Astra meta, writable by REST: `site-content-layout`, `site-post-title`, …) |
| Revisions | on (page 5739 has 91, 2026-12-02) |
| WordPress | |
| Full-width template name | `elementor_header_footer` (Elementor Full Width: theme header and footer kept), as Customized 8417 |
| Page options to set | template `elementor_header_footer` · Astra: page-builder layout, title disabled, no sidebar, featured image disabled (`ast-featured-img`) |
| Header position | top header (2026-12-02) |
| Theme fonts loaded | Inter · Plus Jakarta Sans (home page, 2026-12-02); the Customized page loads Inter + Source Serif 4 itself |
| Forms plugin | Forminator 1.58.6 (active) · WPForms Lite 2.0.5.2 also active (the old pages, e.g. leadership 5739 → WPForms 5736; Contact → WPForms 206): never used by our pages |
| reCAPTCHA | v2 Checkbox keys set (the Customized form 8531 shows it). 2026-12-02: the leadership form answered "Invalid CAPTCHA" (the stored secret did not pair with the site key); **resolved the same day** (user: "it seemed to work on my end") |
| Other plugins | Yoast SEO 28.9 · WP Mail SMTP 4.10.5 · Wordfence 9.1.1 · Site Kit 1.193.0 · Redirection 5.10.1 · Joinchat 6.4.5 · Tawk.to 0.9.3 · Honeypot 2.5.1 · Mirage Helper 1.5.0 (2026-12-02) |
| Contact email | contact@knowlesti.sg |
| Form "From" | Knowles Training Institute Nigeria · clyde@ssgc.group (= the WP Mail SMTP sender, 2026-12-02) |
| Phone default | ng +234 |
| Server stable? | mostly: `kti.siteCheck` met 6 server errors (retried) on 2026-12-02; watch at Stage 2 |
| Access confirmed on | 2026-12-02 — by Claude in the built-in browser (signed in as an administrator, `unfiltered_html` yes). Tawk.to cookies on `.knowlesti.com` had to be cleared first (HTTP 400 "request header too large", as Taiwan) |

## URLs
| Page | URL (post ID, status) |
|---|---|
| Corporate training courses hub | https://nigeria.knowlesti.com/corporate-training-courses-in-nigeria/ (categories are Elementor tabs) |
| Customized page | https://nigeria.knowlesti.com/customized-corporate-training-in-nigeria/ (8417, publish, Elementor; form 8531) |
| Lunch talks hub | https://nigeria.knowlesti.com/lunch-talks-in-nigeria/ (60, publish, Elementor; the lunch mother page's live page, 2026-12-03) |
| Contact · About | https://nigeria.knowlesti.com/contact/ (email + WPForms 206 only: no phone or address shown) · https://nigeria.knowlesti.com/about-us/ |
| Privacy · Terms | none: `/privacy-policy/` and `/terms-and-conditions/` are 404 (2026-12-02) → privacy line without a link |
| Reviews (real testimonials) | none on this site (`/reviews/`, `/testimonials/` 404). The Customized page 8417 quotes knowlesti.sg reviews (Alexandra Hospital, Singapore Police Force, Gammon Construction) |
| Site logo | https://nigeria.knowlesti.com/wp-content/uploads/2024/04/cropped-cropped-knowles-logo-128x128.png |
| Social | https://www.linkedin.com/company/knowles-training-institute · https://www.facebook.com/KnowlesTrainingInstitute |
| Footer domain link text | nigeria.knowlesti.com |

### Category pages and hub tabs
No category pages; the hub's Elementor tabs (2026-12-02), linked as `/corporate-training-courses-in-nigeria/#elementor-tab-title-<n>` (the site footer does the same): 2011 Career Skill · 2012 Communication Skills · 2013 Conflict Resolution and Meditation Skills · 2014 Customer Service · 2015 Facilitation, Teaching, Training & Learning · 2016 Leadership Skills · 2017 Mentoring & Coaching · 2018 Marketing · 2019 Organisational Level · 20110 Personal Development · 20111 Problem Solving & Decision Making · 20112 Sales · 20113 Strategy Tools · 20114 Teamwork and Collaboration.

### Footer course links
The site footer (Elementor theme footer) is the global KTI footer: Follow Us · Quick Links (Home, Corporate Training Courses, Lunch Talks, Customized Training, About Us, Contact Us, Leadership Training) · Course Categories (Communication Skills, Customer Service, Sales Skills, Problem Solving, Teamwork and Collaboration, Personal Development, Conflict Resolution, View All Categories → hub tabs) · Contact Us (email, nigeria.knowlesti.com, Send an Enquiry → /contact/).

## Country content (every product)
| Field | Value |
|---|---|
| Cities | from the live leadership page (2026-12-02): Lagos, Kano, Ibadan, Benin City, Port Harcourt, Kaduna, Maiduguri, Zaria, Aba, Jos, Ilorin, Oyo, Enugu, Abeokuta, Abuja, Sokoto, Onitsha, Warri, Okene, Calabar, Uyo, Ado Ekiti, Ogbomosho, Akure, Osogbo, Katsina, Bauchi, Minna, Ikorodu, Umuahia, Owerri, Asaba, Yenagoa, Badagry (34). Main four for short lists: Lagos, Abuja, Port Harcourt, Kano |
| Map | `map/map-config.json` + `nigeria-map.json` (2026-12-02, leadership page's flexible-delivery block): geoBoundaries GRID3 2022 ADM0 + ADM1 (37), 6 geopolitical zones, 10 cities (Lagos, Ibadan, Abuja, Jos, Kano, Kaduna, Port Harcourt, Benin City, Enugu, Maiduguri); borders await the user's yes |
| Map borders approved | **2026-12-02** (user: "The map borders look fine, approved.") |
| Contact details | the Contact page shows only the email (contact@knowlesti.sg) and a form: no office, phone or hours (2026-12-02) |
| National goal or vision | (official name + year, e.g. "UAE Vision 2031"; source URL) |
| Key sectors | (3–5) |
| Photo style (people, dress, places) | written 2026-12-03 (lunch mother page, the first Nigeria Stage 4): Nigerian professionals of Yoruba, Igbo, Hausa and other backgrounds in smart office clothes (blazers, open-collar shirts, blouses, here and there a muted Ankara-print top); bright modern Lagos offices, large windows with the city blurred outside, light wood, cream walls, plants; warm daylight; real Nigerian food at lunch scenes (jollof rice, plantain, grilled chicken, small chops) on plain plates, no labels |
| Stand-in images | from the earlier Nigeria pages (2026-12-02): 8442 customized hero (1915×821) · 8448 workshop (1448×1086) · 8446 skills-practice (1586×992) · 8447 three-ways (1672×941) · 8490 21st-century hero (1672×941) · 8494 assessment (1536×1024) · 8501 Abuja business district (1190×1322) · 8500 evidence-bg skyline (1916×821) |

## Notes for this site
- 2026-12-02: first job on this site in the project is the leadership mother page (`motherpages-leadership`). Earlier
  Nigeria pages (Customized 8417, the 21st Century Skills course page, Lunch Talks) were built before this project's
  folder existed; they are references, not jobs here.
- **Yoast fields are in REST page meta** (`_yoast_wpseo_title`, `_metadesc`, `_focuskw`, `_bctitle`; seen 2026-12-03), and
  `kti.elCreate` copies the live page's into the draft. `kti.seoMeta` before 2026-12-03b put those copied values back
  over the ones it had just set (draft 11871): fixed in kti 2026-12-03b, which also refuses when Yoast did not take them.
  `kti.push` (before 2026-12-03c) copied them too, with the theme meta: the first corporate push set the draft's
  breadcrumb title on live 120; put back from the backup the same minute, and kti 2026-12-03c leaves Yoast out of a push.
- **Elementor element caching is on** (Elementor → Settings → Performance → Element Caching: 24 h, 2026-12-02): Elementor
  keeps a rendered copy of each page that a REST save does not clear, so a saved change did not show. `kti.elFlush`
  (called by every Elementor save in `kti-browser.js`) clears it with Elementor's own save (~20 s on this server) and puts
  back the `content`, template `elementor_header_footer` and Astra `site-post-title` that Elementor's save resets.
- Editor: the **block editor** (Yoast's fields are posted by its meta-box loader: `kti.seoMeta`, no editor opened).
- Browser: if a page answers **400 Bad Request** ("Size of a request header field exceeds server limit"), clear the
  Tawk.to cookies (`twk_*`, `TawkConnectionTime`) on `.knowlesti.com` and reload; the sign-in cookies stay.

---

# Leadership Mother Page
| Field | Value |
|---|---|
| Status | done 2026-12-02 (Stage 4 skipped: stand-in photos kept, user) |
| Page title (= H1) | Leadership Training Courses in Nigeria |
| Live page URL | https://nigeria.knowlesti.com/leadership-training-courses-in-nigeria/ |
| Live post ID | **5739** (publish, modified 2024-06-26); never edited until the user says "push to live" |
| Live page builder | Elementor (`_elementor_data` 23,951 chars: text-editor widgets + WPForms 5736), template default, Astra page-builder layout; backup `motherpages-leadership/live-page.json` (sha 5796357f79c3e579, `_elementor_data` sha 1ba0ce26b29ea6a4, content sha 768e8379b1cc856c) |
| Draft slug | leadership-training-courses-in-nigeria-draft |
| Draft post ID | **11702**, **deleted permanently 2026-12-02** (user: "Delete it permanently"; trashed after the push, then deleted with its revisions: no draft left). Was: (draft, created 2026-12-02 by `kti.elCreate`; Elementor: one container → HTML · shortcode · HTML widgets, template `elementor_header_footer`, Astra meta copied from 5739; Yoast set by `kti.seoMeta`) |
| Draft edit URL | https://nigeria.knowlesti.com/wp-admin/post.php?post=11702&action=edit (never open it in Elementor's editor: saves go by `kti.edit` / `kti.elPut`) |
| Draft preview URL | https://nigeria.knowlesti.com/?page_id=11702&preview=true (signed in) |
| Later tweaks | straight on the live page 5739 (no draft left), or a new draft if the user asks: user, 2026-12-02 |
| Pushed to live | **2026-12-02**, draft 11702 sha da91977331a86e15 → live 5739 (user: "push it to the live page"); live checked logged out at 5 widths. Before the push the live page matched the backup (`_elementor_data` 1ba0ce26b29ea6a4, content 768e8379b1cc856c) |
| Enquiry form ID | **none**: no form on the page since 2026-12-04 (user, All mother pages · Tweaks 4: "Remove all enquiry sections"; its links go to /contact/). Was **11723**, kept in Forminator: "Leadership Enquiry (Nigeria)" (2026-12-02, user: "stick to Afghanistan's format"): 8531 exported, converted to the Afghanistan reference form's fields (Name · Email · Contact Number `ng` · Message · Consent "I agree to be contacted about this enquiry." · reCAPTCHA · "Submit enquiry"), subject *Leadership Training Enquiry (Nigeria)*, to contact@knowlesti.sg, from Knowles Training Institute Nigeria · it@ssgc.group (as 8531); `check-form.py` OK; the re-export equals the converted file. Before: 8531 (the Customized form, left as it is) |
| Leadership courses | 44, all with content (checked 2026-12-02): `motherpages-leadership/course-catalogue.md` |
| Final images | **Stage 4 skipped** (user, 2026-12-02: "Skip the Photos session"): the hero and CTA keep stand-ins 8442 and 8501; a later photo round needs the user's word |
| Featured image · Yoast | **Live 5739** (2026-12-02, user: "Yes, add them"): meta description + keyphrase from `section-map.md` set by `kti.seoMeta`; title left on Yoast's site pattern ("… - Knowles Training Institute Nigeria"), breadcrumb title empty (= page title). No featured image (Stage 4 skipped) |

Decisions: the defaults in `products/motherpages-leadership/LEADERSHIP-PAGE.md` hold unless a job command says
otherwise; note any other answer here with its date.
- 2026-12-02 (user, after Stage 2): the Afghanistan reference page (`products/motherpages-leadership/reference/`) gives the
  structure and the enquiry form format, never its colours; keep the 21 sections; new leadership form in the Afghanistan
  format with reCAPTCHA; panel = email (no phone line: user, 2026-12-02, "The Nigerian phone number is already fine. It's on the form already."); make Nigeria's map for the
  flexible-delivery block (borders approved 2026-12-02).
- 2026-12-02 (user, open question 8): the live page keeps its own Yoast title and takes the draft's meta description and
  keyphrase.
- 2026-12-02 (user, round 3): emulate the Afghanistan reference's look and structure in Nigeria's colours; no handwritten
  taglines. Nigeria's map is drawn floating (`map-config.json` → `page.float`), closer to the reference's raised map.

---

# Corporate Mother Page
| Field | Value |
|---|---|
| Status | done 2026-12-03 (Stage 4 skipped: stand-in photos kept, user) |
| Page title (= H1) | Corporate Training Courses in Nigeria |
| Live page URL | https://nigeria.knowlesti.com/corporate-training-courses-in-nigeria/ |
| Live post ID | **120** (publish, published 2024-04-12, modified 2026-11-16; read from the public page 2026-12-03); never edited until the user says "push to live" |
| Live page builder | Elementor: 2 text-editor widgets (H1 + an intro still written for **Austria**: Vienna, Graz… the Alps: never reused) + a **tabs/toggle widget, 14 tabs** `elementor-tab-title-2011`…`20114` (one per category, each course a paragraph + link) + **WPForms 246**; template default, slug `corporate-training-courses-in-nigeria`. Backed up 2026-12-03 → `motherpages-corporate/live-page.json` (file sha ce03b92bbdbfbb10; `_elementor_data` 219,737 chars, sha bafa9350369ef700, toggle widget c0434bf; content sha e6ef003fe4267cd0; modified 2026-11-16T02:50:55) |
| Draft slug | corporate-training-courses-in-nigeria-draft |
| Draft post ID | **11871**, **moved to the trash 2026-12-03** (user: "delete the draft page", then "Leave it in Trash": not deleted permanently; a permanent delete needs the user's word). Was: (draft, created 2026-12-03 by `kti.elCreate`: one container → HTML · shortcode · HTML widgets, template `elementor_header_footer`, Astra meta copied from 120; Yoast by `kti.seoMeta`) |
| Later tweaks | straight on the live page 120 (no draft left: `kti.edit` on 120 with the Elementor helpers), or a new draft if the user asks (2026-12-03) |
| Pushed to live | **2026-12-03**, draft 11871 sha ffc06ec952e831f7 → live 120 (user: "push the draft to the live page"); before the push the live content was the backup's (e6ef003fe4267cd0); live checked logged out at 5 widths. The draft was then trashed (2026-12-03): later tweaks go on live 120 |
| Enquiry form ID | **none**: no form on the page since 2026-12-04 (user, All mother pages · Tweaks 4: "Remove all enquiry sections"; its links go to /contact/). Was **11870**, kept in Forminator: "Corporate Enquiry (Nigeria)" (2026-12-03): the leadership form 11723 exported and imported with only its name, slug `corporate-enquiry-nigeria`, subject *Corporate Training Enquiry (Nigeria)* and the email's heading changed; same fields (Name · Email · Contact Number `ng` · Message · Consent · reCAPTCHA · "Submit enquiry"), to contact@knowlesti.sg, from Knowles Training Institute Nigeria · it@ssgc.group (as 11723 and 8531); `check-form.py` OK; the re-export equals the imported file |
| Courses and categories | **280 courses in 14 categories** (281 listings: *Project Management Skills* is in Leadership and Organisational Skills): `motherpages-corporate/course-catalogue.md`, checked 2026-12-03 against the backup (every tab's links and names) and every link for content (280 of 280 with content; 2 redirects updated). Setup's count (281/282) had a missed course and two footer links: fixed |
| Final images | **Stage 4 skipped** (user, 2026-12-03: "No photo session.", reopened, then stopped in the Photos session: "Actually, nevermind. Stop the photo session."): the hero and CTA keep stand-ins 8490 and 8448; a later photo round needs the user's word (slots already measured: `motherpages-corporate/review-notes.md`) |
| Featured image · Yoast | **Draft 11871** (2026-12-03, `kti.seoMeta`): title + breadcrumb "Corporate Training Courses in Nigeria", keyphrase "corporate training courses in Nigeria", meta description from `section-map.md` (137 chars). Featured image **8490** (the hero stand-in, 2026-12-03, user: "Yes, set it"; set on the draft too before it was trashed). **Live 120** (2026-12-03, at the push): meta description + keyphrase from `section-map.md` by `kti.seoMeta`; its own Yoast title kept (already "Corporate Training Courses in Nigeria"), breadcrumb title empty as before; checked 2026-12-03 (title, description, keyphrase stored and printed, index/follow); featured image **8490** (og:image = the hero) |

Decisions: the defaults in `products/motherpages-corporate/CORPORATE-PAGE.md` hold unless a job command says
otherwise; note any other answer here with its date.
- 2026-12-03 (user): new product *motherpages-corporate*: this hub rebuilt in the look of the Nigeria leadership page
  (no mock-ups); setup done in the product's setup session (catalogue from the public hub; the backup and the section map
  are Stage 1). The site footer's "View All Categories" and the leadership page's related-topic cards link to the hub's
  tabs (`#elementor-tab-title-<n>`): the new page opens the same category from those links.
- 2026-12-03 (user, sign-off): every open default settled: at the push the live page keeps its own Yoast title and takes
  the draft's meta description and keyphrase; stand-in photos until Stage 4, on the user's word.

---

# Lunch Mother Page
| Field | Value |
|---|---|
| Status | signed off 2026-12-16 |
| Page title (= H1) | **Lunch & Learn Talks in Nigeria** (user, 2026-12-03: "Page title should be Lunch & Learn Talks in Nigeria"); the live hub's WordPress title is "Lunch Talks in Nigeria" |
| Live page URL | https://nigeria.knowlesti.com/lunch-talks-in-nigeria/ |
| Live post ID | **60** (publish, published 2024-04-12, modified 2026-11-13; read from the public page 2026-12-03); never edited until the user says "push to live" |
| Live page builder | Elementor (public page, 2026-12-03): 9 text-editor, 1 heading, 3 image, 6 spacer widgets + **2 WPForms** (76: the "Top 33 Corporate Lunch & Learn Talks" download, Name + Email; 80: a contact form). Text: a banner, the intro ("Over 100 … topics", the 34 cities), *What are lunch time talks*, 12 *Key Benefits*, *How Long* ("60 minutes long … 2 hours, 3 hours and even 4 hours"), **the A–Z list (231 talks, each with a struck list price and a USD price)**, a summary, a booking line (+65 phone, an old email), the office address and a keyword list. Backed up 2026-12-03 → `motherpages-lunch/live-page.json` (file sha 0fab6999f7679bbd; `_elementor_data` 103,520 chars, sha 7a832fbb04f47a6a; content sha ffad01703aa4b5e7; modified 2026-11-13T06:59:02; template default; **Yoast title, description, keyphrase and breadcrumb all empty**). Revisions on (77) |
| Draft slug | lunch-talks-in-nigeria-draft |
| Draft post ID | **12243**, **trashed 2026-12-16** (user: "Push to live and trash the draft", after Push 4; in the trash, restorable): later tweaks go on live 60. Was: (draft, created 2026-12-16 by `kti.elCreate` like live 60, Tweaks 5: the new sectioning; one HTML widget, no form; Yoast by `kti.seoMeta`). Before: 11888, trashed 2026-12-03 |
| Draft edit URL | https://nigeria.knowlesti.com/wp-admin/post.php?post=12243&action=edit (never open it in Elementor's editor: saves go by `kti.edit` / `kti.elPut`) |
| Draft preview URL | https://nigeria.knowlesti.com/?page_id=12243&preview=true (signed in) |
| Pushed to live | **2026-12-03** (user: "push the draft to the live page"): draft 11888 sha 17a657c97999b5f7 → live **60** by `kti.push` (`_elementor_data`, content, template `elementor_header_footer`, Astra meta; Elementor flushed); title "Lunch Talks in Nigeria", slug, status and parent kept. **Push 2, 2026-12-03** (user: "push to live", after Tweaks 2): draft 11888 sha 46e53475e46a0f73 → live 60 (`expectLive` 17a657c97999b5f7). **Push 3, 2026-12-03** (user: "Push to live", after Stage 4): draft 11888 sha 1277122e2b4aa45c (final photos) → live 60 (`expectLive` 46e53475e46a0f73), featured image 11912 carried. The draft stays the working copy: later tweaks and photos go on it, then push again with `expectLive` = the last pushed sha |
| Enquiry form ID | **11887** again since 2026-12-16 (user, Tweaks 5 follow-up: "Include the enquiry section"; Get in Touch on live 60). From 2026-12-04 to 2026-12-16 none (user, All mother pages · Tweaks 4: "Remove all enquiry sections"; its links went to /contact/). **11887**, kept in Forminator: "Lunch Talk Enquiry (Nigeria)" (2026-12-03, Intake): the leadership form 11723 exported (sha 6121c461453ae551, unchanged since the corporate copy) and imported with only its name, slug `lunch-talk-enquiry-nigeria`, subject *Lunch Talk Enquiry (Nigeria)* and the email's heading changed; same fields (Name · Email · Contact Number `ng` · Message · Consent · reCAPTCHA · "Submit enquiry"), to contact@knowlesti.sg, from Knowles Training Institute Nigeria · it@ssgc.group (as 11723 and 11870); `check-form.py` OK; the re-export equals the imported file (sha a4c7d20b1f4a1c4e). **Same name as the old form 8530** (the earlier single Lunch Talk pages' form, left alone): tell them apart by ID |
| Talks and areas | **231 talks; the page shows Qatar's 17 areas** since Tweaks 6, 2026-12-16 (`motherpages-lunch/DESIGN.md` → Areas; Tweaks 5: 8). Catalogue: **10 areas** → `motherpages-lunch/talk-catalogue.md`. The hub has no categories: 10 areas suggested by `hub-talks.py`, **checked 2026-12-03** (20 rows moved; one line per area). Checked against the backup (the same 231 links) and every link (231/231: 200, no redirect, own H1 and content); seven names follow their page's H1. Prices USD 679.97 (most) or 1019.96, kept in the catalogue, not shown (default) |
| Theme | **A · midnight `#1B2440` + tangerine `#C8461B` + sunflower `#FFC043` on warm cream** (user, 2026-12-03, Intake command "Theme: palette A"); `motherpages-lunch/DESIGN.md` → Theme (B, C kept for the record) |
| Final images | **In on draft 11888, 2026-12-03** (`kti.finalPhotos`, sha 1277122e2b4aa45c): IMG-01 hero = Media **11912** `lunch-talks-nigeria-hero.webp` 2400×1600 (was stand-in 8447) · IMG-02 CTA = Media **11913** `lunch-talks-nigeria-cta.webp` 2400×1350 (was 8446); alt text set in the Media Library (`motherpages-lunch/image-prompts.md`). **Live 60 since Push 3** (2026-12-03), featured image 11912 |
| Featured image · Yoast | **Draft 11888** (2026-12-03, `kti.seoMeta`): title + breadcrumb "Lunch & Learn Talks in Nigeria", keyphrase "lunch talks in Nigeria", meta description from `section-map.md` (135 chars), all printed. Featured image **11912** (the hero, 2026-12-03, Stage 4: `ogIsHero`). **Live 60 since the push** (2026-12-03, `kti.seoMeta`): keyphrase "lunch talks in Nigeria" and the draft's meta description; Yoast title and breadcrumb first kept empty (Q9). **Since 2026-12-03, after Push 3** (user: "Yes, match the H1"): Yoast title `Lunch & Learn Talks in Nigeria %%sep%% %%sitename%%` (prints "Lunch & Learn Talks in Nigeria - Knowles Training Institute Nigeria", the leadership page's pattern) and breadcrumb "Lunch & Learn Talks in Nigeria" by `kti.seoMeta`; the WordPress title "Lunch Talks in Nigeria" and slug unchanged |

Decisions: the defaults in `products/motherpages-lunch/LUNCH-MOTHER-PAGE.md` hold unless a job command says
otherwise; note any other answer here with its date.
- 2026-12-03 (user): new product *motherpages-lunch*: this hub rebuilt on the Nigeria leadership page's structure in a
  wholly different theme ("a different color palette, different card layouts"), as the Afghanistan lunch page is to the
  Afghanistan leadership page; its form is a copy of the mother pages' form; edited with Elementor. Setup done in the
  product's setup session from the public hub (nothing changed on the website).
- 2026-12-03 (user, Intake command): theme palette A; prices: none; every other answer the guide's default (H1 "Lunch
  Talks in Nigeria", areas as suggested then checked, featured six picked by the agent, download band dropped).
- 2026-12-03 (user, at the Stage 1 checkpoint): "Page title should be Lunch & Learn Talks in Nigeria": H1, SEO title, breadcrumb
  and draft title use it; the hero pill becomes "Corporate lunchtime talks" so it does not repeat the H1.
- 2026-12-16 (user, Tweaks 5): "The webpage still follows the outdated sectionings. Apply the new one.": the page moves to
  the lunch checklist's parts in the signed-off layout A (from Czech Republic live 86), in this page's theme A, on new draft
  12243; no enquiry section (2026-12-04 kept); 8 areas on the page (the layout's), the catalogue keeps the 10.
- 2026-12-16 (user): "Push to live and trash the draft": Push 4, draft 12243 82f625869e9d4a39 → live 60 (`expectLive`
  821d83168c2eac07), live Yoast description "… 8 areas …"; draft 12243 trashed.
- 2026-12-16 (user, Tweaks 5 follow-up): hero search removed; "Include the enquiry section": Get in Touch with form 11887
  back on live 60 (sha 8dcfaed1726f6a6c), the 2026-12-04 removal no longer holds for this page.
- 2026-12-16 (user, Tweaks 6): "Follow Qatar's categories … in the At a Glance, follow how Columbia implements it": the
  page shows Qatar's 17 areas; At a Glance as Columbia's (4 steps, no area list); live Yoast description "… 17 areas …".
- 2026-12-16 (user): "/motherpages-lunch Nigeria — signed off": live 60 sha 4e907ebad3048168 signed off (already live, no push);
  defaults settled in `motherpages-lunch/review-notes.md`; Stage 4 (the facts band photo BG-02) optional.
