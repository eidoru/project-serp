# Domain: Greece

One file for every product on https://greece.knowlesti.com/. **Country part** first (the same for every product),
then **one part per product**. A site fact found later goes here once, with its date.
Model: `countries/Pakistan/DOMAIN.md`.

---

# Country part

## Site facts
| Field | Value |
|---|---|
| Site URL | https://greece.knowlesti.com/ |
| wp-admin | https://greece.knowlesti.com/wp-admin/ |
| New page URL (create) | https://greece.knowlesti.com/wp-admin/post-new.php?post_type=page |
| Login | hidden custom login (WPS Hide Login 1.9.20): the user signs in; the built-in browser was already signed in as `knowlestigr` (2026-12-14) |
| Page builder (`shared/domains.md`) | **Elementor 4.4.3** (new domain, as `shared/domains.md`): the live leadership page 5705 is Elementor text-editor widgets + a WPForms widget (2026-12-14) |
| Theme · editor | **Astra 4.14.4** + Elementor (2026-12-14) |
| Code Block encoding | n/a (no Avada): Elementor stores the widgets as JSON in `_elementor_data` |
| Page option field names | n/a (Astra meta, writable by REST, as Nigeria, Seychelles, Mauritius and Portugal) |
| Revisions | on (leadership page 5705 has 23, 2026-12-14) |
| WordPress | 7.2 (2026-12-14) |
| Full-width template name | `elementor_header_footer` (Elementor Full Width: theme header and footer kept), as the other Elementor domains (confirm at the first Stage 2) |
| Page options to set | template `elementor_header_footer` · Astra: page-builder layout, title disabled, no sidebar, featured image disabled (the live page 5705 already has these, template default) |
| Header position | top header (2026-12-14) |
| Theme fonts loaded | Inter · Plus Jakarta Sans (home page, 2026-12-14) |
| Forms plugin | Forminator 1.58.6 (active) · WPForms Lite 2.0.5.3 also active (the old pages: leadership 5705 → WPForms 5702, Contact → WPForms 108): never used by our pages. Forminator forms: 6970 Customized (page 6936), 6988 Lunch Talks, 6998 course, **9422 Leadership** (2026-12-14) |
| reCAPTCHA | v2 Checkbox keys set in Forminator (seen 2026-12-14) |
| Other plugins | Yoast SEO 29.0 · WP Mail SMTP 4.11.0 · WPS Hide Login 1.9.20 · Site Kit 1.193.0 · Joinchat 6.4.6 · Tawk.to 0.9.3 · WP Armour 2.5.1 · Wordfence 9.2.1 · Redirection 5.10.1 · McGinnis Helper 1.3.0 · Import / Export Customizer Settings 1.1.1 (2026-12-14) |
| Contact email | contact@knowlesti.sg |
| Form "From" | Knowles Training Institute Greece · **clyde@ssgc.group** (= the WP Mail SMTP sender, 2026-12-14) |
| Phone default | gr +30 |
| Server stable? | yes: no 5xx while checking the 44 course pages and the site pages (2026-12-14) |
| Access confirmed on | 2026-12-14 — by Claude in the built-in browser (signed in as `knowlestigr`); kti-browser 2026-12-08a installed |

## URLs
| Page | URL (post ID, status) |
|---|---|
| Corporate training courses hub | https://greece.knowlesti.com/corporate-training-courses-in-greece/ (**47**, publish) (2026-12-14) |
| Customized page | https://greece.knowlesti.com/customized-corporate-training-in-greece/ (**6936**, publish; Forminator 6970) (2026-12-14) |
| Lunch talks hub | https://greece.knowlesti.com/lunch-talks-in-greece/ (**36**, publish) (2026-12-14) |
| Contact · About | https://greece.knowlesti.com/contact/ (**34**, the menu's Contact Us: email + WPForms 108; no office, phone or hours) · https://greece.knowlesti.com/about/ (the menu's About Us). `/contact-us/` and `/about-us/` are 404 here (2026-12-14) |
| Privacy · Terms | none published: `/privacy-policy/` is a **draft** (page 3) and 404, `/terms-and-conditions/` 404 (2026-12-14) → privacy line without a link |
| Reviews (real testimonials) | no reviews page (`/reviews/` 404, 2026-12-14); the home page shows word-for-word post-course feedback (Singapore Police Force, Alexandra Hospital: knowlesti.sg clients) and the Customized page 6936 uses the Alexandra Hospital, Singapore Police Force and Gammon Construction logos |
| Site footer | the theme footer (`#colophon`, `.kgr-foot`) already is the global KTI footer: 4 columns (Follow Us · Quick Links · Popular Courses · Contact Us), © 2026-2027 (2026-12-14) → Elementor pages use it (`data-site-footer`) |
| Site logo | https://greece.knowlesti.com/wp-content/uploads/2024/04/cropped-cropped-cropped-cropped-knowles-logo-300x300-1-128x113.jpg |
| Social | https://www.linkedin.com/company/knowles-training-institute · https://www.facebook.com/KnowlesTrainingInstitute |
| Footer domain link text | greece.knowlesti.com |

### Category pages and hub tabs
(real category pages; hub `#tab-…` hashes where there is none)

### Footer course links
(look up on the site; `shared/rules/footer.md`)

## Country content (every product)
| Field | Value |
|---|---|
| Cities | from the corporate hub 47 and the lunch hub 36 (the same list, 2026-12-14; 40): Athens, Thessaloniki, Patras, Heraklion, Larissa, Volos, Ioannina, Chania, Chalcis, Serres, Drama, Kavala, Rhodes, Agrinio, Katerini, Trikala, Lamia, Alexandroupoli, Kozani, Kalamata, Veria, Corfu, Komotini, Mytilene, Giannitsa, Tripoli, Rethymno, Preveza, Xanthi, Amaliada, Santorini (Thira), Mykonos, Delphi, Nafplio, Olympia, Zakynthos (Zante), Corfu Town, Meteora, Rhodes Town, Crete (Heraklion). (The live leadership page 5705 lists 34 **Danish** cities: a copy error, not used.) |
| Map | **made 2026-12-14** (leadership Build): `map/greece-map.json` (geoBoundaries GRC ADM0/ADM1, tolerance 0.006, min area 0.002; Nominatim hits checked: Athens, Thessaloniki, Patras, Heraklion = the towns) + the `page` block (4 pins, no internal borders); the same map on every product. History: not made at Stage 0; the leadership mock-up §11 shows a small Greece map with 4 pins (Athens, Thessaloniki, Patras, Heraklion) in its facts strip: kept or dropped at the leadership section map (Stage 1); if kept, `map/greece-map.json` from `map/map-config.json` (iso GRC / gr set; `shared/tools/make-map-data.py`) is made by the leadership Build, the same map on every product |
| Map borders approved | (open: asked at the leadership Build checkpoint, 2026-12-14; default as drawn) |
| Contact details | Email **contact@knowlesti.sg** only: the Contact page 34 shows no office, phone or hours (2026-12-14) |
| National goal or vision | (official name + year, e.g. "UAE Vision 2031"; source URL) |
| Key sectors | (3–5) |
| Photo style (people, dress, places) | (written once at the first Stage 4; each scene comes from the mock-up's own photo) |
| Stand-in images | 2026-12-14: 7001 Athens workshop (Customized hero) · 7005 Patras planning session · 7004 Thessaloniki waterfront terrace · 7026 Athens training session, Acropolis window · 7029 Volos planning; places: 7030 Acropolis at golden hour · 7031 Oia, Santorini · 7039 Meteora |

## Notes for this site
-

---

---

# Leadership Mother Page
| Field | Value |
|---|---|
| Status | built 2026-12-14 (live, pushed) |
| Page title (= H1) | Leadership Training Courses in Greece |
| Live page URL | https://greece.knowlesti.com/leadership-training-courses-in-greece/ |
| Live post ID | **5705** (publish, title "Leadership Training Courses in Greece", modified 2026-11-28, 23 revisions, rawSha `ec56b4fbfe7d349b`, `_elementor_data` sha `10b87740920d7da0`; read 2026-12-14); never edited until the user says "push to live" |
| Live page builder | Elementor (2026-12-14): `_elementor_data` 22,651 chars, 2 text-editor widgets + 1 WPForms widget (form 5702); template default; Astra page-builder layout, full-width container, no sidebar, title disabled, featured image disabled; no featured image. Text: intro, 34 **Danish** cities (copy error), 44 linked courses with a description each |
| Draft slug | leadership-training-courses-in-greece-draft |
| Draft post ID | 9423, **in the trash since 2026-12-14** (user: *"Push to live. Remove the draft."*; it matched live 5705, dc77d20985053c3f; not deleted permanently: restorable from Pages → Trash, slug now `…-draft__trashed`). Later tweaks: `kti.edit` / `kti.elPut` on **live 5705** (+ `kti.elFlush`). Was: (draft, `leadership-training-courses-in-greece-draft`, created 2026-12-14 by `kti.elCreate`; template `elementor_header_footer`, Astra meta from 5705; Yoast title, description, keyphrase, breadcrumb set) |
| Draft edit URL | https://greece.knowlesti.com/wp-admin/post.php?post=9423&action=edit |
| Draft preview URL | https://greece.knowlesti.com/?page_id=9423&preview=true |
| Pushed to live | **2026-12-14**, Push 1: draft 9423 sha dc77d20985053c3f → live 5705 (rawSha dc77d20985053c3f; before ec56b4fbfe7d349b = the backup); title, slug and Yoast title of 5705 kept; Yoast description + keyphrase set by `kti.seoMeta`; checked logged out at 5 widths. REST `DELETE` answers 404 *rest_no_route* on this host: trash with a POST + `X-HTTP-Method-Override: DELETE` (2026-12-14) |
| Enquiry form ID | **not on the page since Tweaks 5** (user, 2026-12-14: no enquiry section on leadership pages; buttons → Contact page 34); the form stays on the site, unused (deleting it needs the user's word). Was: **9422** "Leadership Enquiry (Greece)" (2026-12-14, Stage 0 N6): the Portugal leadership form file (`shared/tools/.bridge/form-pt-lead.json`, itself Nigeria 11723 localised: the Afghanistan reference format) localised → `form-gr-lead.json` (sha 7427ceb5c66dac33): name, slug `leadership-enquiry-greece`, subject *Leadership Training Enquiry (Greece)*, Contact Number `gr`, from Knowles Training Institute Greece · clyde@ssgc.group, to contact@knowlesti.sg, email colours navy #0c3455 / cream #f3ebe1 (sampled from the mock-ups); `check-form.py` OK; imported with `kti.formImport`; re-export (sha 8cc701a2f895caf1) has the same fields and checks OK. On no page yet |
| Leadership courses | **44** on the live page 5705, every link 200 with content (`kti.siteCheck`, 2026-12-14); the same 44 titles as Nigeria and Portugal (two Greek slugs end `-2` / `-4`) → `motherpages-leadership/course-catalogue.md` (Stage 1) |
| Final images | |
| Featured image · Yoast | |

Decisions: the defaults in `products/motherpages-leadership/LEADERSHIP-PAGE.md` hold unless a job command says
otherwise; note any other answer here with its date.
- 2026-12-14: job started with `/motherpages-leadership Greece` and no answers. The 7 mock-ups were taken from
  `~/Downloads/Greece Mother Pages Leadership/Template 1–7.png` (already in page order) → `templates/template-1…7.png`.

---

---

# Lunch Mother Page
| Field | Value |
|---|---|
| Status | built 2026-12-14 (live, pushed) |
| Page title (= H1) | Lunch & Learn Talks in Greece |
| Live page URL | https://greece.knowlesti.com/lunch-talks-in-greece/ |
| Live post ID | **36** (publish, title "Lunch Talks in Greece", slug `lunch-talks-in-greece`, modified 2026-11-28T02:45:39, 48 revisions, rawSha `a2dc3cd0128b05ce`; read 2026-12-14); never edited until the user says "push to live" |
| Live page builder | **Elementor** (edit mode builder; `_elementor_data` 97,375 chars) (2026-12-14): 8 text-editor, 3 image (103 lunch photo, 6786 partner logos, 136 logo), 3 spacer widgets + **2 WPForms** (a download form and a contact form). Text: one A–Z list of 232 talks with prices (USD 679.97 – 1,019.96 against a struck price), "Our corporate talks are 60 minutes long", longer "2 hours, 3 hours and even 4 hours", "For Booking: Call +65 6714 6663 or email contact@greece.knowlesti.com", the Singapore office address. No template set, Astra page-builder layout, full-width container, no sidebar, title and featured image disabled, no featured image, Yoast title / description / keyphrase empty. Backup: `motherpages-lunch/live-page.json` (file sha e7e9ab77ad510459, REST `context=edit`, as Czech Republic) |
| Draft slug | lunch-talks-in-greece-draft (free: no page of any status has it, 2026-12-14) |
| Draft post ID | 9436, **in the trash since 2026-12-14** (user: *"push the draft to the live page and then remove the draft page"*; it matched live 36, 2032cd8574e4843f; not deleted permanently: restorable from Pages → Trash, slug now `…-draft__trashed`). Later tweaks: `kti.edit` / `kti.elPut` on **live 36** (+ `kti.elFlush`). Was: (draft, slug `lunch-talks-in-greece-draft`, title "Lunch & Learn Talks in Greece (Draft)", created 2026-12-14 by `kti.elCreate`, Astra meta from 36, template `elementor_header_footer`; three Elementor widgets: HTML · shortcode (form 9435) · HTML) |
| Draft edit URL | https://greece.knowlesti.com/wp-admin/post.php?post=9436&action=edit |
| Draft preview URL | https://greece.knowlesti.com/?page_id=9436&preview=true |
| Pushed to live | **2026-12-14**: Push 1 draft ee587e7f8219569b → live 36 (before a2dc3cd0128b05ce = the backup); Push 2 draft 2032cd8574e4843f → live 36 (a Tweaks 1 follow-up saved on the draft after Push 1); title "Lunch Talks in Greece", slug and (empty) Yoast title of 36 kept; Yoast description + keyphrase set by `kti.seoMeta`; checked logged out at 5 widths |
| Enquiry form ID | **9435** "Lunch Talks Hub Enquiry (Greece)" (2026-12-14, Stage 0 N6): the leadership form 9422 as re-exported (`shared/tools/.bridge/form-gr-reexport.json`) renamed (name, slug `lunch-talks-hub-enquiry-greece`, subject *Lunch Talk Enquiry (Greece)*, email heading "Lunch Talk Enquiry") → `form-gr-lunch.json`; "Hub" because form 6988 "Lunch Talks Enquiry in Greece" serves the talk pages. Same fields (Name · Email · Contact Number `gr` · Message · Consent · reCAPTCHA), from Knowles Training Institute Greece · clyde@ssgc.group, to contact@knowlesti.sg; `check-form.py` OK; imported through Forminator's Import popup; the re-export equals the file (sha daaba1a3c8e1fcfc, `form-gr-lunch-reexport.json`). On no page yet |
| Talks and areas | **232 talks in 17 areas** since 2026-12-16 (Tweaks 3: Qatar's 17, AI & Digital = 3 talks from Technology + 3 from Sales), all 17 shown on the page; before: 16 areas (the mock-ups' 17 less AI & Digital), shown as **8** (`DESIGN.md` → Areas) → `motherpages-lunch/talk-catalogue.md` (2026-12-14): the same talk set as Czech Republic, Mauritius and Portugal, so their hand-checked areas are used row by row (2 names tidied by hand: Health, Preventing Sexual Harassment in the Workplace); the same 232 links as the backup; all 232 answer 200 with content, no redirects (4 at a time, 2026-12-14) |
| Theme | **the mock-ups' own look** (product default 2): Plus Jakarta Sans 800 + Inter, Aegean navy `#00305A`, orange `#F66C00` (large text and icons; `#B84F00` small), teal, olive, coral, gold accents, near-white page and pale sky `#E3F2FC` bands; a light Greek layer (meander, olive sprigs) as the leadership page (section map question 2) → `motherpages-lunch/DESIGN.md`. Differs from the leadership draft 9423 (Source Serif 4 heads, cream page, coral buttons) |
| Map | none (the lunch mock-ups show no map, 2026-12-14) |
| Published figures | home page (2026-12-14): "1500+ Courses", "500+ Organisations", "20+ Locations Across Greece", "Onsite / virtual / blended", FAQ "Lunch talks are shorter sessions of 30 to 120 minutes" and "Groups of 1 to 25 participants"; the hub: 232 talks, "60 minutes long", longer 2, 3 or 4 hours, +65 6714 6663. "50,000+ professionals trained" is published nowhere |
| Stand-ins (this page) | hero **7052** (`2026/11/corporate-training-courses-in-greece-hero.webp`, 1800×1200: a team session with the Acropolis through the window; Tweaks 1, 2026-12-14, was 62, a café lunch) · facts backdrop **7006** (the Acropolis above Athens at golden hour, 1915×821); neither is on the leadership draft 9423 (2026-12-14) |
| Final images | |
| Featured image · Yoast | live 36: no featured image; Yoast title empty (kept), description and keyphrase "lunch talks in Greece" set at Push 1 (2026-12-14) |

Decisions: the defaults in `products/motherpages-lunch/LUNCH-MOTHER-PAGE.md` hold unless a job command says
otherwise; note any other answer here with its date.
- 2026-12-14: job started with `/motherpages-lunch Greece` and no answers. The 2 mock-ups were taken from
  `~/Downloads/Greece Mother Pages Lunch Talks/1.png, 2.png` → `motherpages-lunch/templates/template-1.png, template-2.png`
  (`new-country.py add-product lunch-mother --templates`), sliced (6 slices).
- 2026-12-14 (user, at the Intake checkpoint): *"Approve the defaults"*: the section map and its 11 defaults (layout A:
  the Mauritius / Portugal signed-off lunch layout in the Greek mock-ups' colours; a light Greek layer; H1 "Lunch & Learn
  Talks in Greece"; form 9435; "Request a Proposal" for the download button; facts "30–120 mins" and "20+ Locations
  Across Greece" for the 50,000 figure; no FAQ; no AI & Digital; stand-ins 62 / 7006; no prices; no map).

---

---

# Corporate Mother Page
| Field | Value |
|---|---|
| Status | built 2026-12-14 (live, pushed) |
| Page title (= H1) | Corporate Training Courses in Greece |
| Live page URL | https://greece.knowlesti.com/corporate-training-courses-in-greece/ |
| Live post ID | **47** (publish, title "Corporate Training Courses in Greece", slug `corporate-training-courses-in-greece`, modified 2026-08-06, 94 revisions, rawSha `0c047ca933b934f7`; read 2026-12-14); never edited until the user says "push to live" |
| Live page builder | Elementor (2026-12-14): 1 toggle widget (14 tabs `#elementor-tab-title-1921` … `19214`, 281 links) + 3 text-editor widgets (the 40 places, generic prose, "we will get back to you in less than 1 working day", "give us a call", the Singapore office) + **WPForms**. No template set, Astra page-builder layout, full-width container, no sidebar, title and featured image disabled, no featured image. Yoast title "Corporate Training Courses in Greece", description *"Boost your team’s skills with premier corporate training in Greece…"*, no keyphrase, no breadcrumb title. Backup: `motherpages-corporate/live-page.json` (file sha caef121a9a43a8ef, REST `context=edit`) |
| Draft slug | corporate-training-courses-in-greece-draft (free: no page of any status has it, 2026-12-14) |
| Draft post ID | 9656, **in the trash since 2026-12-14** (user: *"Trash the draft"*; it matched live 47, 322a35ec474e5467; not deleted permanently: restorable from Pages → Trash, slug now `…-draft__trashed`). Later tweaks: `kti.edit` / `kti.elPut` on **live 47** (+ `kti.elFlush`). Was: (draft, slug `corporate-training-courses-in-greece-draft`, title "Corporate Training Courses in Greece (Draft)", created 2026-12-14 by `kti.elCreate`, template `elementor_header_footer`, Astra meta from 47; ONE Elementor HTML widget; Yoast title, description, keyphrase, breadcrumb set by `kti.seoMeta`) |
| Draft edit URL | https://greece.knowlesti.com/wp-admin/post.php?post=9656&action=edit |
| Draft preview URL | https://greece.knowlesti.com/?page_id=9656&preview=true |
| Pushed to live | **2026-12-14**, Push 1: draft 9656 sha 322a35ec474e5467 → live 47 (rawSha 322a35ec474e5467; before 0c047ca933b934f7 = the backup); title, slug and Yoast title of 47 kept; Yoast description, keyphrase and breadcrumb title set by `kti.seoMeta`; checked logged out at 5 widths. Draft 9656 trashed after the push (same day): later tweaks on live 47 |
| Enquiry form ID | **none** (2026-12-14, product default 1: the look is the leadership page 5705, which has no form since its Tweaks 5, user 2026-12-14): no form, no enquiry section; every enquiry button opens the Contact page `/contact/` (34), as on the leadership page. ONE Elementor HTML widget. No form imported (section map Q7) |
| Look | **the Greece leadership page, live 5705** (product default 1), read at build time from `motherpages-leadership/reference-5705.html` (its stylesheet as served, 2026-12-14; `motherpages-corporate/DESIGN.md`) |
| Map | the country's one map in §11, as the leadership page (2026-12-14) |
| Courses and categories | **280 courses in 14 categories** (281 listings) → `motherpages-corporate/course-catalogue.md` (2026-12-14): the same course set as Portugal, Mauritius, Seychelles and Nigeria, so their category names and lines are used; checked against the backup (every tab matches); 280/280 links 200 with content |
| Final images | |
| Featured image · Yoast | live 47: no featured image; Yoast title "Corporate Training Courses in Greece", description set, keyphrase and breadcrumb empty (2026-12-14) |

Decisions: the defaults in `products/motherpages-corporate/CORPORATE-PAGE.md` hold unless a job command says
otherwise; note any other answer here with its date.
- 2026-12-14 (user, Intake command): *"/motherpages-corporate Greece I know the leadership pages isn't finished yet, but I
  want you to work on this as fast as you can."*: taken as go through to the build, the section map approved with its
  defaults (no form and buttons → `/contact/`, as the leadership page; the map; stand-ins 7059 / 7061).

---
