# Domain: Belgium

One file for every product on https://belgium.knowlesti.com/. **Country part** first (the same for every product),
then **one part per product**. A site fact found later goes here once, with its date.
Model: `countries/Pakistan/DOMAIN.md`.

---

# Country part

## Site facts
| Field | Value |
|---|---|
| Site URL | https://belgium.knowlesti.com/ |
| wp-admin | https://belgium.knowlesti.com/wp-admin/ |
| New page URL (create) | https://belgium.knowlesti.com/wp-admin/post-new.php?post_type=page |
| Login | hidden custom login (WPS Hide Login 1.9.22); the built-in browser was already signed in (2026-12-17) |
| Page builder (`shared/domains.md`) | **Elementor 4.4.3** (new domain); the live leadership page 8439 is Elementor (2026-12-17) |
| Theme · editor | **Astra 4.14.4** + Elementor (2026-12-17) |
| Code Block encoding | n/a (no Avada): Elementor stores the widgets as JSON in `_elementor_data` |
| Page option field names | n/a (Astra meta, writable by REST, as the other Elementor domains) |
| Revisions | on (leadership page 8439 has 25, 2026-12-17) |
| WordPress | 7.2 (2026-12-17) |
| Full-width template name | `elementor_header_footer` (Elementor Full Width: theme header and footer kept), as the other Elementor domains |
| Page options to set | template `elementor_header_footer` · Astra: page-builder layout, full-width container, title disabled, no sidebar, featured image disabled (as the live page 8439; copied by `kti.elCreate`) |
| Header position | top header (2026-12-17) |
| Theme fonts loaded | Inter · Plus Jakarta Sans (home page, 2026-12-17) |
| Forms plugin | Forminator 1.59.0 (active) · WPForms Lite 2.0.5.3 also active (the old leadership page 8439 → WPForms 8620): never used by our pages. Forminator forms on pages: 13668 (Customized 13623), 13769 (Contact 341) (2026-12-17) |
| reCAPTCHA | not checked (2026-12-17): the leadership page has no form |
| Other plugins | Yoast SEO 29.1 · WP Mail SMTP 4.11.0 · WPS Hide Login 1.9.22 · Site Kit 1.194.0 · Joinchat 6.4.6 · Tawk.to 0.9.3 · WP Armour 2.5.1 · Wordfence 9.2.1 · Redirection 5.10.1 · McGinnis Helper 1.3.0 (2026-12-17) |
| Contact email | contact@knowlesti.sg |
| Form "From" | Knowles Training Institute Belgium · **it@ssgc.group** (= the WP Mail SMTP sender, from name "Knowles Training Institute in Belgium", 2026-12-17) |
| Phone default | be +32 |
| Server stable? | yes: no 5xx on the 44 course pages, 7 footer course links and the site pages (`kti.siteCheck`, 2026-12-17) |
| Access confirmed on | 2026-12-17 — by Claude in the built-in browser (already signed in); kti-browser 2026-12-14a installed |

## URLs
| Page | URL (post ID, status) |
|---|---|
| Corporate training courses hub | https://belgium.knowlesti.com/the-corporate-training-courses-in-belgium/ (**4314**, publish, title "Corporate Training Courses in Belgium", slug starts with **the-**; the menu's Corporate Courses) (2026-12-17) |
| Customized page | https://belgium.knowlesti.com/customized-corporate-training-in-belgium/ (**13623**, publish; Forminator **13668**; already rebuilt, outside this project's files) (2026-12-17) |
| Lunch talks hub | https://belgium.knowlesti.com/lunch-talks-in-belgium/ (**410**, publish, title "Lunch Talks", modified 2024-05-28) (2026-12-17) |
| Contact · About | https://belgium.knowlesti.com/contact/ (**341**, the menu's Contact Us; already rebuilt: Forminator **13769**) · https://belgium.knowlesti.com/about/ (**339**, the menu's About Us; rebuilt 2026-12-04, a draft "BACKUP 4 Dec 2026: About" 13781 exists). `/contact-us/` and `/about-us/` don't exist (2026-12-17) |
| Privacy · Terms | none published: `/privacy-policy/` is a **draft** (3) and 404, `/terms-and-conditions/` 404 (2026-12-17) → privacy line without a link |
| Reviews (real testimonials) | no reviews page (`/reviews/` 404, 2026-12-17); the Media Library has the knowlesti.sg client review logos used on the Customized page (13675 School of the Arts Singapore, 13676 Alexandra Hospital, 13678 Singapore Institute of Management, 13679 Global PSA, 13680 FrieslandCampina) |
| Site logo | https://belgium.knowlesti.com/wp-content/uploads/2024/02/cropped-cropped-cropped-knowles-logo-300x300-1-1-128x108.jpg |
| Social | LinkedIn · Facebook · (others only if real) |
| Footer domain link text | belgium.knowlesti.com |

### Category pages and hub tabs
(real category pages; hub `#tab-…` hashes where there is none)

### Footer course links
(look up on the site; `shared/rules/footer.md`)

## Country content (every product)
| Field | Value |
|---|---|
| Cities | from the live leadership page 8439 (2026-12-17; 25): Brussels, Antwerp, Ghent, Charleroi, Liège, Bruges, Namur, Leuven, Mons, Aalst, Mechelen, La Louvière, Kortrijk, Hasselt, Ostend, Sint-Niklaas, Tournai, Genk, Seraing, Roeselare, Ypres (Ieper), Dinant, Durbuy, Knokke-Heist, Lier |
| Map | `map/belgium-map.json` from `map/map-config.json` (`shared/tools/make-map-data.py`); the drawn map (cities, labels) in its `page` block, the same on every product |
| Map borders approved | (the user's yes to the borders, once per country: date) |
| Contact details | from the Contact page 341 (2026-12-17): phone (Singapore) **+65 6714 6663** · email contact@knowlesti.sg · business address 60 Paya Lebar Road, #07-54, Singapore 409051 (virtual office, no public walk-in) · Monday to Friday, 8:30am to 5:30pm Singapore time (7 hours ahead of Belgium, 6 in summer); closed weekends and Singapore public holidays |
| National goal or vision | (official name + year, e.g. "UAE Vision 2031"; source URL) |
| Key sectors | (3–5) |
| Photo style (people, dress, places) | (written once at the first Stage 4; each scene comes from the mock-up's own photo) |
| Stand-in images | 2026-12-17 (Media Library, all on the domain's other pages): 13731 facilitator with two colleagues at a workshop table, Brussels · 13735 facilitator leading an onsite session, Leuven · 13734 team leader guiding colleagues through an exercise, Antwerp · 13732 three colleagues at a table, Mechelen · 13773 team lead coaching two newly promoted managers; places: 13745 Mont des Arts, Brussels · 13737 Graslei, Ghent · 13739 Belfry of Bruges |

## Notes for this site
- The site's footer (`.kbe-foot`) already is the global KTI footer → Elementor pages use it (`data-site-footer`) (2026-12-17).
- Before this project's folder (2026-12-17), the Customized (13623), course, Lunch Talk, About (339) and Contact (341) pages were already rebuilt outside this project's files.

---

---

# Leadership Mother Page
| Field | Value |
|---|---|
| Status | built 2026-12-17 (draft 14676 saved, in review; live 8439 untouched) |
| Page title (= H1) | Leadership Training Courses in Belgium |
| Live page URL | https://belgium.knowlesti.com/leadership-training-courses-in-belgium/ |
| Live post ID | **8439** (publish, title "Leadership Training Courses in Belgium", template default, parent 0, no featured image, modified 2026-12-08, 25 revisions, rawSha `226861c32fbfc2c2`, `_elementor_data` sha `0db0b23ae5ef81d8` (23,766 chars); Yoast title, description, keyphrase and breadcrumb empty; read 2026-12-17); never edited until the user says "push to live" |
| Live page builder | Elementor (2026-12-17): intro, a 25-city line, 44 linked courses with a paragraph each, a **WPForms 8620** form; Astra meta set (page-builder, full-width container, title and featured image disabled, no sidebar). Backup: `motherpages-leadership/live-page.json` (id, title, slug, status, template, parent, featured_media, modified, content, meta with `_elementor_data`; file sha `b538d010bba4c399`) |
| Draft slug | leadership-training-courses-in-belgium-draft (free: no page in any status, trash included, 2026-12-17) |
| Draft post ID | **14676** (draft, slug leadership-training-courses-in-belgium-draft, title "Leadership Training Courses in Belgium (Draft)", template elementor_header_footer, Astra meta from 8439, one HTML widget; Yoast title, description, keyphrase, breadcrumb set; created 2026-12-17) |
| Draft edit URL | https://belgium.knowlesti.com/wp-admin/post.php?post=14676&action=edit |
| Draft preview URL | https://belgium.knowlesti.com/?page_id=14676&preview=true |
| Pushed to live | ← date and sha, when the user says "push to live" |
| Enquiry form ID | **none** (product rule, user 2026-12-14: no enquiry section on leadership pages; every enquiry button → the Contact page https://belgium.knowlesti.com/contact/). No form imported |
| Map | none (the leadership page has none; LEADERSHIP-PAGE.md → Stage 0) |
| Leadership courses | **44** on the live page 8439, every link 200 with content (`kti.siteCheck`, 2026-12-17; two link to `-2` slugs, as the live page does: Emotional Intelligence in Leadership, Performance Management) → `motherpages-leadership/course-catalogue.md` |
| Final images | |
| Featured image · Yoast | |

Decisions: the defaults in `products/motherpages-leadership/LEADERSHIP-PAGE.md` hold unless a job command says
otherwise; note any other answer here with its date.
- 2026-12-17: job started with `/motherpages-leadership Belgium` (user): the mock-ups are in `~/Downloads/Belgium Mother Pages Leadership` (7 images → `templates/template-1…7.png`); *"The 'Browse all courses' directory or library should follow Columbia's Mother Pages (Leadership)"*; *"Any bottom headers that have a text and button in a section, as an example: Not sure which course is right? Get a recommendation, should be a card band"*; *"Any card grids that have an image banner should be replaced with an SVG icon banner"*.
- 2026-12-17: `/motherpages-leadership Belgium — section map approved, but the look should be Columbia's finish and not Nigeria` (user): the builder is Columbia's signed-off one recoloured, every section map default kept. Stand-ins: 12224 hero, 12123 §11, 13612 CTA (the intake's 13731 / 13735 / 13745 are on the course and Lunch Talk pages; the Media Library's other Belgium photos are all on public pages, 2026-12-17).

---

---

# Lunch Mother Page
| Field | Value |
|---|---|
| Status | built 2026-12-17 (draft) |
| Page title (= H1) | Lunch & Learn Talks in Belgium |
| Live page URL | https://belgium.knowlesti.com/lunch-talks-in-belgium/ |
| Live post ID | **410** (publish, title "Lunch Talks", slug lunch-talks-in-belgium, template default, modified 2024-05-28, **147 revisions**, rawSha `e8dcfc681d802ff5`; Yoast title, description, keyphrase and breadcrumb empty; read 2026-12-17); never edited until the user says "push to live" |
| Live page builder | Elementor (2026-12-17): heading, text, image, spacer and 2 WPForms widgets (forms **431**, **438**); one A–Z list of 232 talks with prices, the hub's facts (60-90 minutes, "60 minutes long … 2 hours, 3 hours and even 4 hours", 25 cities, +65 6714 6663). Backup: `motherpages-lunch/live-page.json` (id, title, slug, status, template, parent, featured_media, modified, content, meta with `_elementor_data`; file sha `3f5a550410223116`) |
| Draft slug | lunch-talks-in-belgium-draft (free: no page in any status, 2026-12-17) |
| Draft post ID | **14697** (draft, created 2026-12-17 by `kti.elCreate`, Astra meta from 410, template `elementor_header_footer`; Yoast title, description, keyphrase, breadcrumb set by `kti.seoMeta`) |
| Draft edit URL | https://belgium.knowlesti.com/wp-admin/post.php?post=14697&action=edit |
| Draft preview URL | https://belgium.knowlesti.com/?page_id=14697&preview=true |
| Pushed to live | ← date and sha, when the user says "push to live" |
| Enquiry form ID | **14696** "Lunch Talks Hub Enquiry (Belgium)" (2026-12-17, Stage 0 N6): Belgium has no leadership form (leadership Enquiry form ID none), so the newest lunch hub form of another domain, Columbia 12858 as re-exported (`shared/tools/.bridge/form-co-lunch-reexport.json`), localised → `form-be-lunch.json`: name, slug `lunch-talks-hub-enquiry-belgium`, subject *Lunch Talk Enquiry (Belgium)*, Contact Number `be`, from Knowles Training Institute Belgium · it@ssgc.group, to contact@knowlesti.sg, the email's navy `#0B2A48` → `#0D375D`; fields Name · Email · Contact Number · Message · Consent · reCAPTCHA; `check-form.py` OK; imported through Forminator's Import popup (`kti.formImport` gave up before the slow popup opened; the same steps by hand); the re-export is byte-identical (sha 99e685d515d0299e, `form-be-lunch-reexport.json`). "Hub" because form 13671 "Lunch Talks Enquiry in Belgium" serves the talk pages. On no page yet |
| Talks and areas | **232 talks in 17 areas** (2026-12-17, Stage 0): the same talk set as Columbia, Greece, Czech Republic, Mauritius and Portugal, so Columbia's checked 17 areas (Qatar's 17: user rule, job command) are used row by row → `motherpages-lunch/talk-catalogue.md`; 6 names tidied (5 with "Japan" in the hub's link text, "Health (Updated 2019)"); the backup's 232 links, one hub link fixed (Empathy Skills → an Excel file on the hub; the real page `/empathy-skills-lunch-talk-in-belgium/`); URLs with the trailing slash |
| Theme | **the mock-ups' own look** (product default 2): Plus Jakarta Sans 800 + Inter, deep navy `#041E40`, navy `#0D375D`, gold pill `#D1952B`, gold tagline `#B87C1D` (large text; `#8A5A0E` small), near-white page `#F9FBFB`, pale sky bands `#E2F1FB`, many-coloured area icons → `motherpages-lunch/DESIGN.md`. Close to the leadership draft 14676 (navy `#192A4A`, amber `#F5AD3A`): section map question 6 |
| Final images | |
| Featured image · Yoast | |
| Map | none (the lunch mock-ups show no map, 2026-12-17) |

Decisions: the defaults in `products/motherpages-lunch/LUNCH-MOTHER-PAGE.md` hold unless a job command says
otherwise; note any other answer here with its date.
- 2026-12-17: job started with `/motherpages-lunch Belgium` (user): the mock-ups are in `~/Downloads/Belgium Mother Pages Lunch` (2 images → `templates/template-1…2.png`); *"The category icons and its number of icons follow Qatar's Mother Pages (Lunch), where it must be in its own section. Beautify the icons."*; *"The 'All Lunch & Learn Topics' directory or library should follow Columbia's Mother Pages (Lunch)"*; *"The section facts strip below the Explore Customised Corporate Training button in the mock-ups will be replaced by Columbia's At a Glance section."*; *"The mock-up's enquiry form should look like Columbia's same as its side card, but you may choose the side card from different variations of these domains: Qatar, Columbia, Greece, or Portugal"* (picked: Qatar's, `motherpages-lunch/DESIGN.md`); *"Any card grids that have an image banner should be replaced with an SVG icon banner."*
- 2026-12-17: `/motherpages-lunch Belgium — section map approved; defaults for the 9 open questions` (user): Qatar's side card, H1 "Lunch & Learn Talks in Belgium", the published facts, form 14696, no badges, the mock-ups' navy and gold, Request a Proposal, no FAQ / map / prices, stand-ins 13742 / 13743. Built as Columbia's signed-off page (live 595) converted (`motherpages-lunch/from-columbia.py`).

---
