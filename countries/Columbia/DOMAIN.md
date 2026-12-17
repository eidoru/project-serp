# Domain: Columbia

One file for every product on https://columbia.knowlesti.com/. **Country part** first (the same for every product),
then **one part per product**. A site fact found later goes here once, with its date.
Model: `countries/Pakistan/DOMAIN.md`.

---

# Country part

## Site facts
| Field | Value |
|---|---|
| Site URL | https://columbia.knowlesti.com/ |
| wp-admin | https://columbia.knowlesti.com/wp-admin/ |
| New page URL (create) | https://columbia.knowlesti.com/wp-admin/post-new.php?post_type=page |
| Login | hidden custom login (WPS Hide Login 1.9.22): `/wp-admin/` is a 404 signed out; the user signs in (signed in as `knowlesticomco`, 2026-12-16) |
| Page builder (`shared/domains.md`) | **Elementor 4.4.3** (new domain; `shared/domains.md` → "Colombia": the domain is spelled columbia); the live leadership page 8495 is Elementor (2026-12-16) |
| Theme · editor | **Astra 4.14.4** + Elementor (2026-12-16) |
| Code Block encoding | n/a (no Avada): Elementor stores the widgets as JSON in `_elementor_data` |
| Page option field names | n/a (Astra meta, writable by REST, as the other Elementor domains) |
| Revisions | on (leadership page 8495 has 142, 2026-12-16) |
| WordPress | 7.2 (home page generator, 2026-12-16) |
| Full-width template name | `elementor_header_footer` (Elementor Full Width: theme header and footer kept), as the other Elementor domains (confirm at the first Stage 2) |
| Page options to set | template `elementor_header_footer` · Astra: page-builder layout, title disabled, no sidebar, featured image disabled (copied from the live page by `kti.elCreate`) |
| Header position | top header (2026-12-16) |
| Theme fonts loaded | Inter · Plus Jakarta Sans (home page, 2026-12-16) |
| Forms plugin | Forminator 1.59.0 (active) · WPForms Lite 2.0.5.3 also active (the old pages: leadership 8495 → WPForms 8496, corporate hub → WPForms 3151): never used by our pages. Forminator forms on pages: 9802 (Customized 9758), 9905 (Contact 220) (2026-12-16) |
| reCAPTCHA | not checked (2026-12-16): the leadership page has no form |
| Other plugins | Yoast SEO 29.1 · WP Mail SMTP 4.11.0 · WPS Hide Login 1.9.22 · Site Kit 1.194.0 · Joinchat 6.4.6 · Tawk.to 0.9.3 · WP Armour 2.5.1 · Wordfence 9.2.1 · Redirection 5.10.1 · Image Optimization 1.7.9 · Page scroll to id 1.7.9 · Starter Templates 4.7.14 · McGinnis Helper 1.3.0 · Import / Export Customizer Settings 1.1.1 (2026-12-16) |
| Contact email | contact@knowlesti.sg |
| Form "From" | Knowles Training Institute Columbia · **clyde@ssgc.group** (= the WP Mail SMTP sender, 2026-12-16) |
| Phone default | co +57 |
| Server stable? | yes: no 5xx on the 44 course pages and the site pages, signed out (2026-12-16) |
| Access confirmed on | 2026-12-16 — by Claude in the built-in browser (signed in as `knowlesticomco` after two tries: the first sign-ins went to another browser); kti-browser 2026-12-14a installed |

## URLs
| Page | URL (post ID, status) |
|---|---|
| Corporate training courses hub | https://columbia.knowlesti.com/corporate-training-courses-in-colombia/ (**58**, slug *colombia* since 2026-12-17, the old `/…-in-columbia/` 301s here; publish, title "Corporate Courses"; the menu's Corporate Courses) (2026-12-16) |
| Customized page | https://columbia.knowlesti.com/customized-corporate-training-in-colombia/ (**9758**, publish, title "Customized Corporate Training in Colombia", slug spelled *colombia*; Forminator **9802**; modified 2026-12-01: already rebuilt, outside this project's files) (2026-12-16) |
| Lunch talks hub | https://columbia.knowlesti.com/lunch-talks-in-colombia/ (**595**, slug *colombia* since 2026-12-17, the old `/…-in-columbia/` 301s here; publish, title "Lunch Talks") (2026-12-16) |
| Contact · About | https://columbia.knowlesti.com/contact/ (**220**, the menu's Contact Us; already rebuilt: Forminator **9905**) · https://columbia.knowlesti.com/about/ (**222**, the menu's About Us). `/contact-us/` and `/about-us/` don't exist (2026-12-16) |
| Privacy · Terms | none: `/privacy-policy/` and `/terms-and-conditions/` are 404 (2026-12-16) → privacy line without a link |
| Reviews (real testimonials) | no reviews page (`/reviews/` 404, 2026-12-16); the Customized page 9758 shows Nanyang Polytechnic, Ministry of Education Singapore and School of the Arts Singapore logos (knowlesti.sg clients) |
| Site logo | https://columbia.knowlesti.com/wp-content/uploads/2024/02/cropped-cropped-cropped-knowles-logo-300x300-1-1-128x107.jpg |
| Social | LinkedIn · Facebook · (others only if real) |
| Footer domain link text | columbia.knowlesti.com |
| Site footer | the theme footer (`#colophon`, `.kco-foot`) already is the global KTI footer: Follow Us · Quick Links · Popular Courses · Contact Us, "© 2026 Knowles Training Institute Colombia" (2026-12-16) → Elementor pages use it (`data-site-footer`) |
| Spelling of the country | **Colombia** in every text and every new slug (user, 2026-12-17: *"The entire project refers to Colombia as "Columbia" when it should be "Colombia""*); the three mother pages were renamed that day (text, slugs, Yoast; 301s from the old URLs). The **domain stays columbia.knowlesti.com** (there is no colombia.knowlesti.com yet): never change the host in links or the footer's Contact Us link text. The WordPress site name is still "Knowles Training Institute Columbia" (feeds, Yoast schema). Before 2026-12-17: the slugs and the old pages say **Columbia** (the leadership page 8495, the hubs' URLs and titles); the newer pages, the footer, the Customized page and the leadership **course pages' titles** ("… Training Course in Colombia") say **Colombia** (2026-12-16) |

### Category pages and hub tabs
(real category pages; hub `#tab-…` hashes where there is none)

### Footer course links
(look up on the site; `shared/rules/footer.md`)

## Country content (every product)
| Field | Value |
|---|---|
| Cities | from the live leadership page 8495 (2026-12-16; 38): Bogotá, Medellín, Cali, Barranquilla, Cartagena, Cúcuta, Bucaramanga, Soledad, Ibagué, Soacha, Pereira, Santa Marta, Villavicencio, Bello, Valledupar, Buenaventura, Pasto, Manizales, Montería, Neiva, Palmira, Armenia, Popayán, Sincelejo, Floridablanca, Itagüí, Tumaco, Dosquebradas, Tunja, Girardot (the page: "Girardo"), Santa Fe de Antioquia, San Andrés, Providencia, Guatapé, Villa de Leyva, Salento, Palomino, Mompox (Santa Cruz de Mompox) |
| Map | `map/columbia-map.json` from `map/map-config.json` (`shared/tools/make-map-data.py`); the drawn map (cities, labels) in its `page` block, the same on every product |
| Map borders approved | (the user's yes to the borders, once per country: date) |
| Contact details | from the Contact page 220 (2026-12-16): phone (Singapore) **+65 6714 6663** · email contact@knowlesti.sg (reply within 1 business day) · business address 60 Paya Lebar Road, #07-54, Singapore 409051 (virtual office) · Monday to Friday, 8:30am to 5:30pm Singapore time (13 hours ahead of Colombia) · www.knowlesti.sg |
| National goal or vision | (official name + year, e.g. "UAE Vision 2031"; source URL) |
| Key sectors | (3–5) |
| Photo style (people, dress, places) | (written once at the first Stage 4; each scene comes from the mock-up's own photo) |
| Stand-in images | 2026-12-16 (public media list): 9906 four colleagues, Bogotá office · 9913 team lead coaching two new managers, Medellín · 9912 team leader with production staff, factory · 9911 financial services manager with colleagues · 9908 workshop round table, Medellín · 9877 facilitator with three colleagues, Popayán courtyard; places: 9909 Bogotá skyline and the Andes · 9920 Medellín skyline · 9910 Cartagena colonial street · 9915 Cocora Valley wax palms |

## Notes for this site
- **Redirects** (Redirection 5.10.1, group "Redirections"; REST `/wp-json/redirection/v1/redirect`, 2026-12-17): the plugin's slug monitor adds a 301 by itself when a page's slug changes (ids 4–6 appeared with the mother pages' slug change); the three made by hand the same minute (ids 7–9) are duplicates, **disabled**, not deleted (deleting needs the user's OK). The active ones pass the query string on (`flag_query: pass`), so an old link with `?utm_…` lands too; the older ids 1–3 match the query exactly. A published page's slug changes only on the user's word (2026-12-17: the Colombia rename).

---

---

# Leadership Mother Page
| Field | Value |
|---|---|
| Status | done 2026-12-16 (live, pushed; Stage 4 skipped, user: stand-ins 9913 hero, 9909 §11, 9906 CTA kept) |
| Page title (= H1) | Leadership Training Courses in Colombia (since 2026-12-17; the page's title too) |
| Live page URL | https://columbia.knowlesti.com/leadership-training-courses-in-colombia/ (slug changed 2026-12-17, user; `/leadership-training-courses-in-columbia/` → 301, Redirection id 4) |
| Live post ID | **8495** (publish, title "Leadership Training Courses in Columbia", template default, parent 0, no featured image, modified 2025-09-01, 142 revisions, rawSha `e19f7bcd22074c56`, `_elementor_data` sha `fb1cb6c6c856eb9d` (29,859 chars); read 2026-12-16); never edited until the user says "push to live" |
| Live page builder | Elementor (2026-12-16): intro, a 38-city line, 44 linked courses with a paragraph each, a **WPForms 8496** form; Astra meta set. Backup: `motherpages-leadership/live-page.json` (content, meta with `_elementor_data`, template, slug, status; file sha `384171f18407af28`) |
| Draft slug | leadership-training-courses-in-columbia-draft (free: no page in any status, 2026-12-16) |
| Draft post ID | 12713, **in the trash since 2026-12-16** (user: *"When you're done, move the draft to trash."*; it matched live 8495, 604cea1f33cceb01; not deleted permanently: restorable from Pages → Trash, slug now `…-draft__trashed`). Later rounds (tweaks, the photos): `kti.edit` / `kti.elPut` on the live page 8495, ending with `kti.elFlush` |
| Draft edit URL | https://columbia.knowlesti.com/wp-admin/post.php?post=12713&action=edit |
| Draft preview URL | https://columbia.knowlesti.com/?page_id=12713&preview=true |
| Pushed to live | 2026-12-16 (user: "Push to live"): draft 12713 sha `604cea1f33cceb01` → live 8495 (rawSha `e19f7bcd22074c56` → `604cea1f33cceb01`), Elementor flushed; live keeps its title, slug and Yoast title; Yoast description + keyphrase from the draft. The draft was trashed the same day (Draft post ID) |
| Enquiry form ID | **none** (product rule, user 2026-12-14: no enquiry section on leadership pages; every enquiry button → the Contact page https://columbia.knowlesti.com/contact/). No form imported |
| Map | none (the leadership page has none; LEADERSHIP-PAGE.md → Stage 0) |
| Leadership courses | **44** on the live page 8495, every link 200 with content (`kti.siteCheck`, 2026-12-16); the same 44 titles as Greece → `motherpages-leadership/course-catalogue.md` (Greece's 6 areas) |
| Final images | **Stage 4 skipped** (user, 2026-12-16: out of ChatGPT tokens): stand-ins 9913 / 9909 / 9906 stay; `motherpages-leadership/image-prompts.md` (code `c4kj7e`, specs only) kept for a later round on the user's word |
| Featured image · Yoast | none set (draft and live `featured_media` 0); Yoast og:image = the hero stand-in 9913 (`ogIsHero` true, 2026-12-16) |

Decisions: the defaults in `products/motherpages-leadership/LEADERSHIP-PAGE.md` hold unless a job command says
otherwise; note any other answer here with its date.

---

---

# Lunch Mother Page
| Field | Value |
|---|---|
| Status | signed off 2026-12-16 (live, pushed) |
| Page title (= H1) | Lunch & Learn Talks in Colombia (since 2026-12-17) |
| Live page URL | https://columbia.knowlesti.com/lunch-talks-in-colombia/ (slug changed 2026-12-17, user; `/lunch-talks-in-columbia/` → 301, Redirection id 6) |
| Live post ID | **595** (publish, title "Lunch Talks", slug `lunch-talks-in-columbia`, template default, no featured image, modified 2026-12-01, 35 revisions, rawSha `3dbcec4d91596b6b`; read 2026-12-16); never edited until the user says "push to live" |
| Live page builder | **Elementor** (edit mode builder; `_elementor_data` 88,552 chars) (2026-12-16): 8 text-editor, 8 heading, 3 image (281 lunch photo, 24, 276 logo), 6 spacer widgets + **2 WPForms** (607 download, 609 contact). Text: one A–Z list of 232 talks with prices (USD 661.00 – 1,019.96 against a struck price), "a 60-90 minutes training or presentation session", "Our corporate talks are 60 minutes long", longer "2 hours, 3 hours and even 4 hours", "For Booking: Call +65 6714 6663". Astra: page-builder layout, full-width container, no sidebar, title and featured image disabled; Elementor `hide_title`; Yoast title / description / keyphrase empty. Backup: `motherpages-lunch/live-page.json` (id, slug, status, title, template, content, meta with `_elementor_data`; file sha `e432f6815fb2dc82`) |
| Draft slug | lunch-talks-in-columbia-draft (free: no page of any status has it, trash included, 2026-12-16) |
| Draft post ID | 12875, **in the trash since 2026-12-16** (user: *"After pushing, please remove the draft."*; it matched live 595, 4791173690b001ae; not deleted permanently: restorable from Pages → Trash, slug now `…-draft__trashed`). Later tweaks and the photos: `kti.edit` / `kti.elPut` on **live 595** (+ `kti.elFlush`). Was: (draft, created 2026-12-16 by `kti.elCreate`, Astra meta from 595; template `elementor_header_footer`; three Elementor widgets: HTML · shortcode (form 12858) · HTML; Yoast title, description, keyphrase and breadcrumb set by `kti.seoMeta`) |
| Draft edit URL | https://columbia.knowlesti.com/wp-admin/post.php?post=12875&action=edit |
| Draft preview URL | https://columbia.knowlesti.com/?page_id=12875&preview=true |
| Pushed to live | **2026-12-16**, Push 1: draft 12875 sha 4791173690b001ae → live 595 (rawSha 4791173690b001ae = the next `expectLive`; before 3dbcec4d91596b6b = the backup); title "Lunch Talks", slug and (site-default) Yoast title of 595 kept; Yoast description + keyphrase "lunch talks in Columbia" set by `kti.seoMeta`; checked logged out at 5 widths |
| Enquiry form ID | **12858** "Lunch Talks Hub Enquiry (Colombia)" (2026-12-16, Stage 0 N6): Colombia has no leadership form (leadership Enquiry form ID none), so the newest lunch hub form of another domain, Qatar 92480 as re-exported (`shared/tools/.bridge/form-qa-lunch-reexport.json`), localised → `form-co-lunch.json`: name, slug `lunch-talks-hub-enquiry-colombia`, subject *Lunch Talk Enquiry (Colombia)*, Contact Number `co`, from Knowles Training Institute Colombia · clyde@ssgc.group, to contact@knowlesti.sg, the email's wine `#8F0E35` → navy `#0B2A48`; "Colombia" as the site's other Forminator forms (9802, 9853, 9854, 9905); fields Name · Email · Contact Number · Message · Consent · reCAPTCHA; `check-form.py` OK; imported through Forminator's Import popup; the re-export is byte-identical (sha 1542d4ffdf354f1d, `form-co-lunch-reexport.json`). "Hub" because form 9854 "Lunch Talks Enquiry in Colombia" serves the talk pages. On the draft 12875 (2026-12-16; it shows the site's reCAPTCHA) |
| Talks and areas | **232 talks in 17 areas** since 2026-12-16 (user: "17 areas, whole page"; AI & Digital = Qatar's 6 from Technology + Sales; before, 16 areas shown as 8) (`DESIGN.md` → AREAS) → `motherpages-lunch/talk-catalogue.md` (2026-12-16): the same talk set as Greece, Czech Republic, Mauritius and Portugal, so Greece's hand-checked areas are used row by row (2 names tidied as Greece: Health, Preventing Sexual Harassment in the Workplace); the same 232 links as the backup, all 200 with content, no redirects (2026-12-16); URLs stored with the trailing slash (the hub links them without, a 301) |
| Theme | **the mock-ups' own look** (product default 2): Plus Jakarta Sans 800 + Inter, deep navy `#061E3C` / `#0B2A48`, forest-green pill `#0C6642`, amber tagline and rules `#C07818` / `#E49000`, green / orange / red / purple / blue / teal / pink area accents, cream page `#FCFAF9`, warm band `#F2EFE5` → `motherpages-lunch/DESIGN.md`. Differs from the leadership draft 12713 (green-led `#0A4535` with yellow `#FCD253`) by its navy lead and amber accents |
| Map | none (the lunch mock-ups show no map, 2026-12-16) |
| Published figures | the hub (2026-12-16): 232 talks, "60-90 minutes", "60 minutes long", longer 2, 3 or 4 hours, +65 6714 6663; the home page: "Training delivered across Colombia, onsite or online", "We reply in less than 1 working day", a "2,000+ real users reviews" rating badge (a widget, not used); the leadership page: 38 cities. The mock-ups' "30–120 mins", "500+ Organisations Trained" and "50,000+ Professionals Trained" are published nowhere for Colombia |
| Stand-ins (this page) | hero **9865** (`2026/11/fear-of-networking-lunch-talk-colombia-santa-marta-lunch-talk.webp`, 1913×822, a lunch talk) · facts backdrop **9915** (`2026/12/cocora-valley-wax-palms.webp`, 1344×896); neither is on the leadership draft 12713 (9906, 9909, 9910, 9913, 9920) |
| Final images | |
| Featured image · Yoast | |

Decisions: the defaults in `products/motherpages-lunch/LUNCH-MOTHER-PAGE.md` hold unless a job command says
otherwise; note any other answer here with its date.
- 2026-12-16: job started with `/motherpages-lunch Columbia` (user: *"Templates are in /home/eidoru/Downloads/Columbia"*). The 2 mock-ups (`Template 1.png`, `Template 2.png`) → `motherpages-lunch/templates/template-1.png, template-2.png` (`new-country.py add-product lunch-mother --templates`), sliced (6 slices, `--cuts 1:485`).
- 2026-12-16: section map approved with its 12 defaults (user: "Start the next session" after the Intake checkpoint). Draft 12875 built (Stage 2).
- 2026-12-16 (user): *"Library must be based on Qatar Lunch Talks Topics"* → Qatar's catalogue library with Pager B and all 17 areas on the page (hero strip, library, facts), on draft 12875.
- 2026-12-16 (user): signed off (draft 12875, sha 71951f892b18ca14); the section map's defaults settled (`motherpages-lunch/review-notes.md`). Not pushed: the live hub 595 changes on "push to live".
- 2026-12-16 (user): "Push to live" → Push 1; then "We'll take care of the photos later. After pushing, please remove the draft." → draft 12875 moved to the trash; Stage 4 later, on live 595.

---

---

# Corporate Mother Page
| Field | Value |
|---|---|
| Status | done 2026-12-16 (live, pushed; Stage 4 skipped, user: stand-ins 9870 hero, 9868 §11, 9869 CTA kept) |
| Page title (= H1) | Corporate Training Courses in Colombia (since 2026-12-17) |
| Live page URL | https://columbia.knowlesti.com/corporate-training-courses-in-colombia/ (slug changed 2026-12-17, user; `/corporate-training-courses-in-columbia/` → 301, Redirection id 5) |
| Live post ID | **58** (publish, title "Corporate Courses", slug `corporate-training-courses-in-columbia`, template default, parent 0, no featured image, modified 2026-12-01, **238 revisions**, rawSha `52bbfeeffe020834`; Yoast title "Corporate Training Courses in Columbia", description *"Unlock your team's potential with our Corporate Training Courses in Columbia—focused, impactful, and tailored for success."*, no keyphrase, no breadcrumb title; read 2026-12-16); never edited until the user says "push to live" |
| Live page builder | **classic content, not Elementor** (2026-12-16), as Costa Rica's: `_elementor_edit_mode` is empty, so WordPress shows `post_content` (206,672 chars): the H1, then 14 `<h4>` category headings with 281 course listings (a bold name, a description, a "Click here" link; no tabs), the Singapore office; no form shortcode in it. Its `_elementor_data` (222,789 chars) still holds an unused Elementor build: 2 containers, 3 text-editor widgets, 1 toggle (`5608754`, the same 14 categories, old ids `#elementor-tab-title-9021` … `90214`) and 1 WPForms widget. Astra meta set; `_elementor_page_settings`. Backup: `motherpages-corporate/live-page.json` (id, slug, status, title, template, parent, featured_media, modified, content, meta with `_elementor_data`; file sha `c01c3cf642bc769b`) |
| Draft slug | corporate-training-courses-in-columbia-draft (free: no page of any status has it, trash included, 2026-12-16) |
| Draft post ID | 12974, **in the trash since 2026-12-16** (user: *"push to live and remove the draft"*; it matched live 58, 7cd604e607837038; not deleted permanently: restorable from Pages → Trash, slug now `…-draft__trashed`). Later rounds (tweaks, the photos): `kti.edit` / `kti.elPut` on the live page 58, ending with `kti.elFlush`. Was: created 2026-12-16 by `kti.elCreate`, layout from 58 |
| Draft edit URL | https://columbia.knowlesti.com/wp-admin/post.php?post=12974&action=edit |
| Draft preview URL | https://columbia.knowlesti.com/?page_id=12974&preview=true |
| Pushed to live | **2026-12-16**, Push 1 (user: *"push to live and remove the draft"*): draft 12974 sha `7cd604e607837038` → live 58 (rawSha `52bbfeeffe020834` = the backup → `7cd604e607837038`); the live page is now Elementor (template `elementor_header_footer`); title "Corporate Courses", slug and Yoast title kept; Yoast description, keyphrase and breadcrumb set by `kti.seoMeta`. Then the phone fix on live: `e2c70bee38b95f80` |
| Enquiry form ID | **none** (2026-12-16, product default 1: the look is the leadership page 8495, which has no form, user 2026-12-14; as Costa Rica, Greece, Qatar, Mauritius and Portugal): no form, no enquiry section; every enquiry button opens the Contact page https://columbia.knowlesti.com/contact/ (220), as on the leadership page. No form imported (section map open question) |
| Courses and categories | **280 courses in 14 categories** (281 listings) → `motherpages-corporate/course-catalogue.md` (2026-12-16): read from the hub's H4 headings (`hub-catalogue.py` → `parse_headings`), 2 listings fixed by hand; the same course set as Greece, so Greece's category names and lines are used; `Tab` = the old toggle's 9021…90214; checked against the backup (the same 280 links); 280/280 links 200 with content (curl; 13 redirecting links listed at their final URL) |
| Map | none (the leadership page 8495 has none, 2026-12-16) |
| Final images | **Stage 4 skipped** (user, 2026-12-16: *"skip the photo session"*): stand-ins 9870 / 9868 / 9869 stay (alt empty, `data-standin`); no `image-prompts.md` yet (written in a later photo round, on the user's word; the hero's final photo keeps the group in the right third) |
| Featured image · Yoast | none set (`featured_media` 0); Yoast og:image = the hero stand-in 9870 (`ogIsHero` true, 2026-12-16); description 138 characters |

Decisions: the defaults in `products/motherpages-corporate/CORPORATE-PAGE.md` hold unless a job command says
otherwise; note any other answer here with its date.
- 2026-12-16: job started with `/motherpages-corporate Columbia` (no answers: the defaults hold).
- 2026-12-16: section map approved (user: *"Follow everything from Costa Rica's. But the library/catalogue should use
  Qatar's Corporate Mother Pages."*): the defaults hold; §5 = Qatar's corporate directory in Columbia's colours.

---
