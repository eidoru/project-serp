# Domain: Czech Republic

One file for every product on https://cz.knowlesti.com/. **Country part** first (the same for every product),
then **one part per product**. A site fact found later goes here once, with its date.
Model: `countries/Pakistan/DOMAIN.md`.

---

# Country part

## Site facts
| Field | Value |
|---|---|
| Site URL | https://cz.knowlesti.com/ |
| wp-admin | https://cz.knowlesti.com/wp-admin/ |
| New page URL (create) | https://cz.knowlesti.com/wp-admin/post-new.php?post_type=page |
| Login | hidden custom login (WPS Hide Login 1.9.20): the user signs in; the built-in browser was already signed in as `knowlesticz` (2026-12-14) |
| Page builder (`shared/domains.md`) | **Elementor 4.4.3** installed (new domain, as `shared/domains.md`), but the leadership page 5823 and the corporate hub 41 are **block-editor pages: one `<!-- wp:html -->` block each**, rebuilt 2026-12-10 outside this project (Elementor edit mode blank, old `_elementor_data` left in their meta) (2026-12-14) |
| Theme · editor | **Astra 4.14.4** + Elementor 4.4.3; block editor on the 2026-12-10 pages (2026-12-14) |
| Code Block encoding | n/a (no Avada) |
| Page option field names | n/a (Astra meta, writable by REST, as Nigeria, Seychelles, Portugal) |
| Revisions | on (leadership page 5823 has 21, 2026-12-14) |
| WordPress | (not read) |
| Full-width template name | `elementor_header_footer` (Elementor Full Width: theme header and footer kept), as the other Elementor domains (confirmed 2026-12-14 on the lunch draft 9302); 5823 itself has the default template with the Astra page-builder layout |
| Page options to set | template `elementor_header_footer` · Astra: page-builder layout, title disabled, no sidebar, featured image disabled (5823 has all four), as Nigeria |
| Header position | top header (2026-12-14) |
| Theme fonts loaded | Inter · Plus Jakarta Sans (home page); the 2026-12-10 pages load Merriweather themselves (2026-12-14) |
| Forms plugin | Forminator 1.58.6 (active): 6621 21st Century Skills Course Enquiry · 6626 Customized Training Enquiry (Customized page 6580) · 6629 Lunch Talk Enquiry · 9287 Lunch Talk Page Enquiry · **9300 Leadership Enquiry** (ours, 2026-12-14). WPForms Lite 2.0.5.3 also active (Contact page 81 → WPForms 138): never used by our pages (2026-12-14) |
| reCAPTCHA | v2 Checkbox keys set in Forminator (seen 2026-12-14) |
| Other plugins | Yoast SEO 29.0 · WP Mail SMTP 4.11.0 · WPS Hide Login 1.9.20 · Site Kit 1.193.0 · Joinchat 6.4.6 · Tawk.to 0.9.3 · WP Armour 2.5.1 · Wordfence 9.2.1 · Redirection 5.10.1 · McGinnis Helper 1.3.0 · Import / Export Customizer Settings 1.1.1 (2026-12-14) |
| Contact email | contact@knowlesti.sg |
| Form "From" | Knowles Training Institute Czech Republic · **clyde@ssgc.group** (= the WP Mail SMTP sender, from name "Knowles Training Institute Czech Republic", 2026-12-14) |
| Phone default | cz +420 |
| Server stable? | yes: no 5xx across the 44 course pages, 6 related pages and the site pages, fetched 4 at a time (2026-12-14; the 5 non-200 answers of `siteCheck` were 404s of pages that do not exist) |
| Access confirmed on | 2026-12-14 — by Claude in the built-in browser (signed in as `knowlesticz`); kti-browser 2026-12-08a installed |

## URLs
| Page | URL (post ID, status) |
|---|---|
| Corporate training courses hub | https://cz.knowlesti.com/corporate-training-courses-in-czech-republic/ (**41**, publish; a block-editor `wp:html` page rebuilt 2026-12-10 outside this project, 20 sections on the leadership mock-ups' structure; **no category tabs any more**, so the site footer's `#elementor-tab-title-126…` category links land on nothing). Drafts not ours: 9284 "Corporate Training Courses in Czech Republic (Update Draft 2026-12-10)", 6677 (2026-12-14) |
| Customized page | https://cz.knowlesti.com/customized-corporate-training-in-czech-republic/ (**6580**, publish; Forminator 6626) (2026-12-14) |
| Lunch talks hub | https://cz.knowlesti.com/lunch-talks-in-czech-republic/ (**86**, publish, modified 2024-05-20). Draft not ours: 9282 "Lunch Talks in Czech Republic (Update Draft 2026-12-10)" (2026-12-14) |
| Contact · About | https://cz.knowlesti.com/contact/ (**81**, the menu's Contact Us; email + WPForms 138; no office, phone or hours) · https://cz.knowlesti.com/about/ (**76**, the menu's About Us). `/contact-us/` and `/about-us/` are 404 here (2026-12-14) |
| Privacy · Terms | none: `/privacy-policy/` and `/terms-and-conditions/` are 404 (2026-12-14) → privacy line without a link |
| Reviews (real testimonials) | none on this site (`/reviews/` 404, 2026-12-14); the live leadership page 5823 shows three Singapore client quotes (School of the Arts Singapore, Ministry of Education Singapore, Alexandra Hospital) |
| Site logo | https://cz.knowlesti.com/wp-content/uploads/2024/04/cropped-cropped-cropped-cropped-knowles-logo-300x300-1-128x108.jpg |
| Social | https://www.linkedin.com/company/knowles-training-institute · https://www.facebook.com/KnowlesTrainingInstitute |
| Footer domain link text | cz.knowlesti.com |
| Site footer | the Astra footer row holds the **global KTI footer** (`.kcz-foot`: logo, Quick Links, Course Categories, Contact Us, © 2026-2027), made 2026-12-10 outside this project: our pages use it (`data-site-footer`, no in-page footer) (2026-12-14) |

### Category pages and hub tabs
(real category pages; hub `#tab-…` hashes where there is none)

### Footer course links
(look up on the site; `shared/rules/footer.md`)

## Country content (every product)
| Field | Value |
|---|---|
| Cities | from the live lunch hub 86 (2026-12-14; 33): Prague, Brno, Ostrava, Plzeň, Liberec, Olomouc, Ústí nad Labem, České Budějovice, Hradec Králové, Pardubice, Zlín, Havířov, Kladno, Most, Opava, Frýdek-Místek, Karviná, Jihlava, Teplice, Děčín, Karlovy Vary, Jablonec nad Nisou, Mladá Boleslav, Prostějov, Třebíč, Nový Jičín, Česká Lípa, Tábor, Znojmo, Chomutov, Český Krumlov, Kutná Hora, Telč |
| Map | `map/czech-republic-map.json` from `map/map-config.json` (`shared/tools/make-map-data.py`); the drawn map (cities, labels) in its `page` block, the same on every product |
| Map borders approved | (the user's yes to the borders, once per country: date) |
| Contact details | Email **contact@knowlesti.sg** · phone **+65 6714 6663** (Singapore; on the lunch hub 86, the only number on the site). No office or business hours on the site (2026-12-14) |
| National goal or vision | (official name + year, e.g. "UAE Vision 2031"; source URL) |
| Key sectors | (3–5) |
| Photo style (people, dress, places) | (written once at the first Stage 4; each scene comes from the mock-up's own photo) |
| Stand-in images | 2026-12-14: 9263 Prague leadership workshop (1800×1200) · 9294 Prague team training workshop (1536×1024) · 9297 Prague team celebration (1672×941) · 6641 team hero (2400×1000); places: 9271 Prague skyline, blue hour (1916×821) · 6639 castle and bridge (1600×1067). 9263–9297 were uploaded in 2026-12, probably for the 2026-12-10 pages |

## Notes for this site
- 2026-12-14: **the leadership page 5823 and the corporate hub 41 were rebuilt on 2026-12-10 outside this project** (no Czech
  folder existed; block-editor `wp:html` pages with a `.kcz` root, Merriweather + Inter, red `#b3162f` / navy `#122e4d` /
  teal `#11707a` / gold `#c27f0c`; 5823 follows these same leadership mock-ups section for section, with real courses,
  real quotes, no invented figures and every enquiry button to `/contact/`). Two drafts of that work are on the site
  (9282 lunch, 9284 corporate, "Update Draft 2026-12-10"): not ours, left alone.
- 2026-12-14: `/contact/` (81) is the Contact page here; `/contact-us/` is 404.

---

---

# Leadership Mother Page
| Field | Value |
|---|---|
| Status | done 2026-12-14: no job (user, at the Stage 0 checkpoint: the 2026-12-10 rebuild of 5823 stays as the page; no section map, no draft) |
| Page title (= H1) | Leadership Training Courses in Czech Republic |
| Live page URL | https://cz.knowlesti.com/leadership-training-courses-in-czech-republic/ |
| Live post ID | **5823** (publish, slug `leadership-training-courses-in-czech-republic`, modified 2026-12-10T06:02:21, 21 revisions, rawSha `d4751d71043ab7f7`; read 2026-12-14); never edited until the user says "push to live" |
| Live page builder | **block editor: one `<!-- wp:html -->` block** (203 KB; root `.kcz`, Merriweather + Inter; 21 sections that follow this job's mock-ups; 44 real courses, 3 real Singapore client quotes, no invented figures, enquiry buttons → `/contact/`, no form), rebuilt 2026-12-10 outside this project. Template default; Astra meta page-builder layout, full-width container, no sidebar, title disabled, featured image disabled; no featured image; Yoast fields empty. Old `_elementor_data` (25,124 chars, sha ca987de7e620aa68) still in its meta with edit mode blank. Backed up 2026-12-14 → `motherpages-leadership/live-page.json` (file sha baf05118d3b0750d; content d4751d71043ab7f7 = the first push's `expectLive`) |
| Draft slug | leadership-training-courses-in-czech-republic-draft (free: no page of any status has it, 2026-12-14) |
| Draft post ID | ← filled in when the agent creates the draft (Stage 2) |
| Draft edit URL | https://cz.knowlesti.com/wp-admin/post.php?post=<ID>&action=edit |
| Draft preview URL | https://cz.knowlesti.com/?page_id=<ID>&preview=true |
| Pushed to live | ← date and sha, when the user says "push to live" |
| Enquiry form ID | **9300** "Leadership Enquiry (Czech Republic)" (2026-12-14, Stage 0 N6): the Nigeria leadership form 11723 (`shared/tools/.bridge/form-ng-11723.json`, the Afghanistan reference format, as Portugal 9254) localised → `form-cz-lead.json`: name, slug `leadership-enquiry-czech-republic`, subject *Leadership Training Enquiry (Czech Republic)*, Contact Number `cz`, from Knowles Training Institute Czech Republic · clyde@ssgc.group (the WP Mail SMTP sender), to contact@knowlesti.sg, the email's green `#0f6b4f` → navy `#122e4d` (cream `#fbf6ee`, lines `#e2e8f0`); fields Name · Email · Contact Number · Message · Consent · reCAPTCHA (v2 keys already set) · "Submit enquiry"; `check-form.py` OK; the re-export has the same fields (only the email HTML's attribute order differs; sha 60cd6c026a1eb408, `form-cz-reexport.json`). Imported through Forminator's Import popup (polled for the popup: ideas #41). On no page yet. The other forms (6621, 6626, 6629, 9287) stay as they are |
| Leadership courses | **44** in the live page's **6 areas** (the mock-ups: "44 courses across 6 capability areas"), all 200 with content (4 at a time, 2026-12-14; the 6 related-topic course pages too): `motherpages-leadership/course-catalogue.md` |
| Map | none (the leadership mock-ups show no map: §11 is a Prague photo, 4 cards and 2 figure tiles; Stage 0, 2026-12-14) |
| Related topics (§19) | the mock-ups: AI Training · Change Management · Project Management · Digital Transformation · Interpersonal Skills · Strategic Thinking. The corporate hub has no category tabs now (2026-12-10 rebuild); the live 5823 links course pages instead: Emotional Intelligence, Leading Effective Change, Project Management Skills, Business Acumen, Teamwork, Strategic Thinking Skills (all 200, 2026-12-14) |
| Final images | |
| Featured image · Yoast | |

Decisions: the defaults in `products/motherpages-leadership/LEADERSHIP-PAGE.md` hold unless a job command says
otherwise; note any other answer here with its date.
- 2026-12-14 (user, after Stage 0, asked how to go on given the 2026-12-10 rebuild of the live page on these mock-ups):
  **"Stop: page is done"**. No section map, no draft; live 5823 is left as it is. Form 9300 stays in Forminator, on no
  page. A later leadership job here starts from this part (the backup in `live-page.json` is from 2026-12-14).

---

---

# Lunch Mother Page
| Field | Value |
|---|---|
| Status | done 2026-12-14 (live, pushed; Stage 4 skipped, user: "No image session"; stand-ins 6640 hero, 6639 facts kept) |
| Page title (= H1) | Lunch & Learn Talks in Czech Republic |
| Live page URL | https://cz.knowlesti.com/lunch-talks-in-czech-republic/ |
| Live post ID | **86** (publish, title "Lunch Talks in Czech Republic", slug `lunch-talks-in-czech-republic`, modified 2024-05-20T05:33:10, 58 revisions, rawSha `96f15614760f75db`; read 2026-12-14); never edited until the user says "push to live" |
| Live page builder | **Elementor** (edit mode builder; `_elementor_data` 104,809 chars) (2026-12-14): 8 text-editor, 8 heading, 3 image, 5 spacer, 19 button widgets + **2 WPForms** (a "Top 33" download form and a contact form). Text: one A–Z list of 232 talks with prices (USD 679.97 / 1019.96 against a struck price), "typically lasts for 60 to 90 minutes", "Our corporate talks are 60 minutes long", longer "2 hours, 3 hours and even 4 hours", a keyword list; "For Booking: Call +65 6714 6663". No template set, Astra page-builder layout, full-width container, no sidebar, title and featured image disabled, no featured image, Yoast title / description / keyphrase empty. Backup: `motherpages-lunch/live-page.json` (file sha 33a879985df88c24, REST `context=edit`, as Mauritius) |
| Draft slug | lunch-talks-in-czech-republic-draft (free: no page of any status has it, 2026-12-14) |
| Draft post ID | 9302, **in the trash since 2026-12-14** (user: *"Remove the draft"*; it matched live 86, b9fb3f3140bb2f77; not deleted permanently: restorable from Pages → Trash, slug now `…-draft__trashed`). Later tweaks: `kti.edit` on **live 86** (+ `kti.elFlush`). Was: (draft, "Lunch & Learn Talks in Czech Republic (Draft)", slug `lunch-talks-in-czech-republic-draft`; created 2026-12-14, Stage 2, `kti.elCreate`, layout from 86; three Elementor widgets: HTML · shortcode with form 9301 · HTML; template `elementor_header_footer`; Yoast set by `kti.seoMeta`; the site's own footer) |
| Draft edit URL | https://cz.knowlesti.com/wp-admin/post.php?post=9302&action=edit |
| Draft preview URL | https://cz.knowlesti.com/?page_id=9302&preview=true |
| Pushed to live | **2026-12-14**, Push 1: draft 9302 sha b9fb3f3140bb2f77 → live 86 (rawSha b9fb3f3140bb2f77; before 96f15614760f75db = the backup); title, slug and Yoast title of 86 kept; Yoast description + keyphrase set by `kti.seoMeta`. The draft stays the working copy (photos and later tweaks go there, then push again) |
| Enquiry form ID | **9301** "Lunch Talks Hub Enquiry (Czech Republic)" (2026-12-14, Stage 0 N6): the leadership form 9300 as re-exported (`shared/tools/.bridge/form-cz-reexport.json`) renamed (name, slug `lunch-talks-hub-enquiry-czech-republic`, subject *Lunch Talk Enquiry (Czech Republic)*, email heading "Lunch Talk Enquiry") → `form-cz-lunch.json`; named "Hub" because form 6629 already has the name "Lunch Talk Enquiry (Czech Republic)". Same fields (Name · Email · Contact Number `cz` · Message · Consent · reCAPTCHA · "Submit enquiry"), from Knowles Training Institute Czech Republic · clyde@ssgc.group, to contact@knowlesti.sg; `check-form.py` OK; imported through Forminator's Import popup; the re-export equals the file (sha bbb89ddd73ebad08, `form-cz-lunch-reexport.json`). On no page yet. The other forms stay as they are |
| Talks and areas | **232 talks in 16 areas** (the mock-ups' 17 less AI & Digital), shown on the page as **8** (`DESIGN.md` → Areas) → `motherpages-lunch/talk-catalogue.md` (2026-12-14): the same talk set as Mauritius and Portugal, so their hand-checked areas are used row by row (2 names tidied by hand: Health, Preventing Sexual Harassment in the Workplace); the same 232 links as the backup; all 232 answer 200 with content, no redirects (4 at a time, 2026-12-14) |
| Theme | **the mock-ups' structure in the domain's family look** (user, 2026-12-14: *"Use the finished Leadership/Corporate Mother Pages as inspiration for the design look"*): Merriweather + Inter, navy `#122e4d`, red `#b3162f`, teal `#11707a`, gold `#f2b632` / `#c27f0c`, cream and sky bands, as leadership 5823 and corporate 41 → `motherpages-lunch/DESIGN.md` |
| Map | none (the lunch mock-ups show no map, 2026-12-14) |
| Published figures | home page (2026-12-14): "1500+ Courses", "500+ Organisations (Trained)", "10+ Locations Across Czech Republic", FAQ "Lunch talks are shorter sessions of 30 to 120 minutes" and "Groups of 1 to 25 participants"; the hub: 232 talks, "60 to 90 minutes", "60 minutes long", longer 2, 3 or 4 hours. "50,000+ professionals trained" is published nowhere |
| Stand-ins (this page) | hero **59** (`2024/04/Corporate-Lunch-and-Learn-Lunch-Time-Talks-Czech-Republic.png`, 2560×1707: four colleagues at a lunch table, no text) · facts backdrop **6639** (Prague castle and bridge, 1600×1067); neither is on 5823 (9263, 9271) or 41 (9294, 9297) (2026-12-14) |
| Final images | |
| Featured image · Yoast | live 86: no featured image; Yoast title, description, keyphrase empty (2026-12-14) |

Decisions: the defaults in `products/motherpages-lunch/LUNCH-MOTHER-PAGE.md` hold unless a job command says
otherwise; note any other answer here with its date.
- 2026-12-14 (user, Intake command): *"/motherpages-lunch Czech Republic Use the finished Leadership/Corporate Mother
  Pages as inspiration for the design look."*: the 2 mock-ups (`~/Downloads/Czech Republic Mother Pages Lunch
  Talks/1.png, 2.png`) copied to `motherpages-lunch/templates/` (`new-country.py add-product lunch-mother --templates`),
  sliced (6 slices); the look from 5823 and 41 (`DESIGN.md`).
- 2026-12-14: draft **9282** "Lunch Talks in Czech Republic (Update Draft 2026-12-10)" (255 KB `wp:html`, `.klt`, made
  with the 2026-12-10 rebuilds outside this project) is not ours: left alone (section map, question 11).
- 2026-12-14 (user, at the Intake checkpoint): *"Approve the defaults"*: the section map and its 11 defaults (layout A:
  the Mauritius / Portugal signed-off lunch layout in the 5823 / 41 family look; H1 "Lunch & Learn Talks in Czech
  Republic"; form 9301; navy hero; "Request a Proposal" for the download button; facts "30–120 mins" and "10+
  Locations" for the 50,000 figure; no FAQ; no AI & Digital; stand-ins 59 / 6639; no prices; draft 9282 left alone).

---
