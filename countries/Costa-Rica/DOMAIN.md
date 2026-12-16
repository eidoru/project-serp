# Domain: Costa Rica

One file for every product on https://costarica.knowlesti.com/. **Country part** first (the same for every product),
then **one part per product**. A site fact found later goes here once, with its date.
Model: `countries/Pakistan/DOMAIN.md`.

---

# Country part

## Site facts
| Field | Value |
|---|---|
| Site URL | https://costarica.knowlesti.com/ |
| wp-admin | https://costarica.knowlesti.com/wp-admin/ |
| New page URL (create) | https://costarica.knowlesti.com/wp-admin/post-new.php?post_type=page |
| Login | hidden custom login (WPS Hide Login 1.9.22): the user signs in; the built-in browser was already signed in as `knowlesticocr` (2026-12-16) |
| Page builder (`shared/domains.md`) | **Elementor 4.4.3** (new domain): the live leadership page 7330 is Elementor (`_elementor_edit_mode` builder, template default) (2026-12-16) |
| Theme · editor | **Astra 4.14.4** + Elementor (2026-12-16) |
| Code Block encoding | n/a (no Avada): Elementor stores the widgets as JSON in `_elementor_data` |
| Page option field names | n/a (Astra meta, writable by REST, as the other Elementor domains) |
| Revisions | on (leadership page 7330 has 14, 2026-12-16) |
| WordPress | 7.2 (2026-12-16) |
| Full-width template name | `elementor_header_footer` (Elementor Full Width: theme header and footer kept), as the other Elementor domains (confirm at the first Stage 2) |
| Page options to set | template `elementor_header_footer` · Astra: page-builder layout, title disabled, no sidebar, featured image disabled (the live page 7330 already has the Astra ones, template default) |
| Header position | top header (2026-12-16) |
| Theme fonts loaded | Inter · Plus Jakarta Sans (home page, 2026-12-16) |
| Forms plugin | Forminator 1.59.0 (active) · WPForms Lite 2.0.5.3 and Contact Form 7 6.2.6 also active (the corporate hub 176 shows WPForms 2371): never used by our pages. Forminator forms: **8156** Customized (page 8098), **8268** Contact Us Enquiry (Contact page 194), 8154 / 8155 (one is *Lunch Talks Enquiry in Costa Rica*) (2026-12-16) |
| reCAPTCHA | v2 Checkbox keys set in Forminator (seen 2026-12-16) |
| Other plugins | Yoast SEO 29.1 · WP Mail SMTP 4.11.0 · WPS Hide Login 1.9.22 · Site Kit 1.194.0 · Joinchat 6.4.6 · Tawk.to 0.9.3 · WP Armour (honeypot) 2.5.1 · CF7 Honeypot 3.10.0 · wpcf7-recaptcha 1.5.0 · Wordfence 9.2.1 · Redirection 5.10.1 · McGinnis Helper 1.3.0 (2026-12-16) |
| Contact email | contact@knowlesti.sg |
| Form "From" | Knowles Training Institute Costa Rica · **clyde@ssgc.group** (= the WP Mail SMTP sender, 2026-12-16) |
| Phone default | cr +506 |
| Server stable? | yes: no 5xx while checking the 42 course pages and the site pages (2026-12-16; the only non-200s are the expected 404s of `/about-us/`, `/contact-us/`, `/privacy-policy/`, `/terms-and-conditions/`, `/reviews/`) |
| Access confirmed on | 2026-12-16 — by Claude in the built-in browser (signed in as `knowlesticocr`); kti-browser 2026-12-14a installed |

## URLs
| Page | URL (post ID, status) |
|---|---|
| Corporate training courses hub | https://costarica.knowlesti.com/corporate-training-courses-in-costa-rica/ (**176**, publish, title "Corporate Courses"; H1 "Corporate Training Courses in Costa Rica"; 14 category headings (H4), 281 course listings = 280 courses, no tabs; classic content, not Elementor: see Corporate Mother Page) (2026-12-16) |
| Customized page | https://costarica.knowlesti.com/customized-corporate-training-in-costa-rica/ (**8098**, publish; Forminator 8156) (2026-12-16) |
| Lunch talks hub | https://costarica.knowlesti.com/lunch-talks-in-costa-rica/ (**340**, publish, title "Lunch Talks") (2026-12-16) |
| Contact · About | https://costarica.knowlesti.com/contact/ (**194**, the menu's Contact Us; Forminator 8268) · https://costarica.knowlesti.com/about/ (**199**, the menu's About Us). `/contact-us/` and `/about-us/` are 404 here. Drafts *BACKUP 7 Dec 2026: Contact* (8287) and *…About* (8285) exist (2026-12-16) |
| Privacy · Terms | none published: `/privacy-policy/` is a **draft** (page 3) and 404, `/terms-and-conditions/` 404 (2026-12-16) → privacy line without a link |
| Reviews (real testimonials) | no reviews page (`/reviews/` 404); the home page and the Customized page 8098 show no word-for-word reviews (2026-12-16) → knowlesti.sg reviews (LEADERSHIP-PAGE.md → Defaults 5) |
| Site logo | https://costarica.knowlesti.com/wp-content/uploads/2024/02/cropped-knowles-logo-128x128.jpg |
| Social | https://www.linkedin.com/company/knowles-training-institute · https://www.facebook.com/KnowlesTrainingInstitute |
| Footer domain link text | costarica.knowlesti.com |

### Category pages and hub tabs
(real category pages; hub `#tab-…` hashes where there is none)
None: no category pages, and the corporate hub 176 has no tabs or anchors (2026-12-16). The leadership page's §19 links real course pages instead (the hub's links, read 2026-12-16): Team Building · Communication Skills for Business Executives · Change Management Skills · Conflict Resolution in the Workplace · **Strategic Thinking Skills** (it exists: the section map had sent this card to the hub) · Handling Pressure, each `/<name>-training-course-in-costa-rica/`.

### Footer course links
(look up on the site; `shared/rules/footer.md`)

## Country content (every product)
| Field | Value |
|---|---|
| Cities | from the live leadership page 7330 (2026-12-16; 35): San José, Alajuela, Cartago, Heredia, Limón, Puntarenas, Liberia, Paraíso, Desamparados, San Vicente, San Isidro, Curridabat, San Carlos, Quesada, San Rafael Abajo, San Felipe, Purral, Siquirres, San Rafael Arriba, Ipís, Turrialba, San Rafael, Tejar, Mercedes, San Juan, Santa Cruz, San Pablo, Cañas, Tres Ríos, San Miguel, La Fortuna, Monteverde, Manuel Antonio, Tamarindo, Puerto Viejo de Talamanca |
| Map | `map/costarica-map.json` from `map/map-config.json` (`shared/tools/make-map-data.py`); the drawn map (cities, labels) in its `page` block, the same on every product |
| Map borders approved | (the user's yes to the borders, once per country: date) |
| Contact details | the Contact page 194 (2026-12-16): phone **+65 6714 6663** (Singapore), Monday to Friday 8:30am–5:30pm Singapore time ("14 hours ahead of Costa Rica"); email contact@knowlesti.sg; business address 60 Paya Lebar Road, #07-54, Singapore 409051 (virtual office); closed weekends and Singapore public holidays |
| National goal or vision | (official name + year, e.g. "UAE Vision 2031"; source URL) |
| Key sectors | (3–5) |
| Photo style (people, dress, places) | (written once at the first Stage 4; each scene comes from the mock-up's own photo) |
| Stand-in images | 8211 (networking lunch, Escazú terrace) · 8206 (team planning, Alajuela) · 8200 (workshop, San José) · 8225 (team, Liberia) · 8212 (coffee chat, Heredia office) (2026-12-16: Costa Rica photos already in the Media Library from the other products) |

## Notes for this site
- 2026-12-16: the theme footer already is the global KTI footer (Follow Us · Quick Links · Popular Courses · Contact Us; footer link "Leadership Training" → the leadership page) → Elementor pages use it (`data-site-footer`).
- 2026-12-16 (corporate Stage 0): the site answers **406** to curl's default user agent (the page body still comes through): check links with `curl -A '<a browser user agent>'`.
- 2026-12-16 (leadership Stage 2): the public REST API ignores query strings here (`per_page`, `page`, `_fields`: a cache in front of the site answers every `/wp-json/wp/v2/media?…` with the same first page): list media in the signed-in browser (`fetch` with the REST nonce), never with curl.
- 2026-12-16 (leadership Stage 2): every real photo in the Media Library (444 items) is already on a public page (the child pages, the Customized, About and Contact pages); none is on the home page or a mother page, so the leadership stand-ins come from child pages until Stage 4.
- 2026-12-16: the user's mock-ups came in `~/Downloads/`: *Costa Rica Leadership* (first named *Mother Pages (Home)*, the same files) = the leadership mother page (Template 1–7 → `motherpages-leadership/templates/`); *Costa Rica* = the lunch mother page's 2 templates (Costa Rica hero; *Mother Pages (Lunch Talks)* holds the same files as *Columbia*, not these), for `/motherpages-lunch`.

---

---

# Leadership Mother Page
| Field | Value |
|---|---|
| Status | built 2026-12-16 (live, pushed) |
| Page title (= H1) | Leadership Training Courses in Costa Rica |
| Live page URL | https://costarica.knowlesti.com/leadership-training-courses-in-costa-rica/ |
| Live post ID | **7330** (publish, title "Leadership Training Courses in Costa Rica", slug `leadership-training-courses-in-costa-rica`, template default, parent 0, no featured image, modified 2026-11-30, 14 revisions, rawSha `3485c05c2354718c`; Yoast title / description / keyphrase / breadcrumb empty; read 2026-12-16); never edited until the user says "push to live" |
| Live page builder | Elementor (`_elementor_edit_mode` builder, `_elementor_data` 23,966 chars: one container of text widgets, the old SEO text with H3/H4 headings and a plain course list, no H1); Astra meta page-builder, full-width container, title disabled, no sidebar, featured image disabled (2026-12-16) |
| Draft slug | leadership-training-courses-in-costa-rica-draft |
| Draft post ID | 11209, **in the trash since 2026-12-16** (user: *"you may now proceed to remove the draft page"*; it matched live 7330, f686ac88ade42357; not deleted permanently: restorable from Pages → Trash, slug now `…-draft__trashed`). Later rounds (the photos): `kti.edit` on **live 7330** (+ `kti.elFlush`). Was: Draft, slug `leadership-training-courses-in-costa-rica-draft`, template `elementor_header_footer`, Astra meta from 7330; one HTML widget, no form; Yoast set by `kti.seoMeta` (created 2026-12-16) |
| Draft edit URL | https://costarica.knowlesti.com/wp-admin/post.php?post=11209&action=edit |
| Draft preview URL | https://costarica.knowlesti.com/?page_id=11209&preview=true |
| Pushed to live | **2026-12-16**, Push 1: draft 11209 sha `f686ac88ade42357` → live 7330 (rawSha `3485c05c2354718c` → `f686ac88ade42357`); Yoast description + keyphrase set by `kti.seoMeta`, the live page keeps its own (empty) Yoast title; draft 11209 then moved to the trash (user) |
| Enquiry form ID | none: the page has no form (LEADERSHIP-PAGE.md → Form, user 2026-12-14); its enquiry buttons go to the Contact page https://costarica.knowlesti.com/contact/ |
| Leadership courses | **42** linked on the live page 7330 (its text says 44), every link 200 with content (`kti.siteCheck`, 2026-12-16) → `motherpages-leadership/course-catalogue.md` at Stage 1 |
| Map | none (the page has none: LEADERSHIP-PAGE.md → Stage 0; check the mock-ups at Stage 1) |
| Final images | |
| Featured image · Yoast | |

Decisions: the defaults in `products/motherpages-leadership/LEADERSHIP-PAGE.md` hold unless a job command says
otherwise; note any other answer here with its date.

---

---

# Lunch Mother Page
| Field | Value |
|---|---|
| Status | built 2026-12-16 (live, pushed) |
| Page title (= H1) | Lunch & Learn Talks in Costa Rica |
| Live page URL | https://costarica.knowlesti.com/lunch-talks-in-costa-rica/ |
| Live post ID | **340** (publish, title "Lunch Talks", slug `lunch-talks-in-costa-rica`, template default, no featured image, modified 2026-12-11, 71 revisions, rawSha `b4ea74b2866b4359`; Yoast title / description / keyphrase / breadcrumb empty; Astra meta page-builder, full-width container, no sidebar, title and featured image disabled; read 2026-12-16); **pushed 2026-12-16** (Push 1, below): later rounds `kti.edit` on live 340 (+ `kti.elFlush`) |
| Live page builder | **Elementor** (edit mode builder; `_elementor_data` 101,603 chars) (2026-12-16): 8 text-editor, 1 heading, 3 image, 6 spacer widgets + **2 WPForms** (the "Top 33 Corporate Lunch & Learn Talks" download, form 354, and a contact form). Text: one A–Z list of 232 talks with prices (USD 679.97 / 1,019.96 against a struck price), "typically lasting 60 to 90 minutes", "Our corporate talks are 60 minutes long", longer "2 hours, 3 hours and even 4 hours", "Over 100 … topics", 35 places, benefits, +65 6714 6663. Backup: `motherpages-lunch/live-page.json` (file sha b36685112bf137d4) |
| Draft slug | lunch-talks-in-costa-rica-draft (free: no page of any status has it, 2026-12-16) |
| Draft post ID | 11262, **in the trash since 2026-12-16** (user: *"Push when you can and remove the draft after"*; it matched live 340, 54e0a09ada11dcc0; not deleted permanently: restorable from Pages → Trash). Was: draft, created 2026-12-16 by `kti.elCreate`, Astra meta from 340, template `elementor_header_footer` |
| Draft edit URL | https://costarica.knowlesti.com/wp-admin/post.php?post=11262&action=edit |
| Draft preview URL | https://costarica.knowlesti.com/?page_id=11262&preview=true |
| Pushed to live | **2026-12-16**, Push 1: draft 11262 sha `54e0a09ada11dcc0` → live 340 (rawSha `b4ea74b2866b4359` → `54e0a09ada11dcc0`; the old text, its prices and its 2 WPForms are gone from the page, kept in the backup); Yoast description + keyphrase set by `kti.seoMeta`, the live page keeps its own title "Lunch Talks" and (empty) Yoast title; draft 11262 then moved to the trash (user) |
| Enquiry form ID | **11249** "Lunch Talks Hub Enquiry (Costa Rica)" (2026-12-16, Stage 0 N6): Costa Rica's leadership page has no form (user, 2026-12-14), so the newest lunch hub form of another domain, Greece 9435 as re-exported (`shared/tools/.bridge/form-gr-lunch-reexport.json`), localised → `form-cr-lunch.json`: name, slug `lunch-talks-hub-enquiry-costa-rica`, subject *Lunch Talk Enquiry (Costa Rica)*, Contact Number `cr`, from Knowles Training Institute Costa Rica · clyde@ssgc.group (the WP Mail SMTP sender), to contact@knowlesti.sg, the email's navy `#0c3455` → `#073567` (the mock-ups'); fields Name · Email · Contact Number · Message · Consent · reCAPTCHA; `check-form.py` OK; imported through Forminator's Import popup; the re-export equals the file field for field (`form-cr-lunch-reexport.json`, sha 43715273b1aaf464). "Hub" because form 8154 "Lunch Talks Enquiry in Costa Rica" serves the talk pages. On no page yet. The other forms (8154, 8155, 8156, 8268) stay as they are |
| Talks and areas | **232 talks in 16 areas** (the mock-ups' 17 less AI & Digital), shown on the page as **8** (`DESIGN.md` → Areas) → `motherpages-lunch/talk-catalogue.md` (2026-12-16): the same talk set as Greece, Czech Republic, Mauritius and Portugal, so their hand-checked areas are used row by row (1 name tidied by hand: Health); the same 232 links as the backup; all 232 answer 200 with content, no redirects (curl, 4 at a time) |
| Theme | **the mock-ups' own look** (product default 2): Plus Jakarta Sans 800 + Inter, navy `#003060`, royal blue `#0058B0`, orange `#D87020` tagline and rules, sky bands `#E1F2FB`, a tropical icon set (blue, cyan, orange, green-teal, pink, gold) → `motherpages-lunch/DESIGN.md`. Differs from the leadership draft 11209 (deep green `#036149`, the green hills edge) |
| Map | none (the lunch mock-ups show none, 2026-12-16) |
| Published figures | the hub (2026-12-16): 232 talks, "typically lasting 60 to 90 minutes", "60 minutes long", longer 2 / 3 / 4 hours, "Over 100 … topics", 35 places, +65 6714 6663; the home page: "onsite or online", "expert speakers", "We reply in less than 1 working day", "Excellent 5 of 5 stars rating, based on 2,000+ real users reviews". The mock-ups' "30–120 minute", "500+ Organisations Trained" and "50,000+ Professionals Trained" are published nowhere for Costa Rica |
| Stand-ins (this page) | hero **8269** (the About page's hero, team + volcano, 1344×896; since 2026-12-16, Tweaks 1: was 8211, the Lunch Talk page's Escazú terrace, square) · Get in Touch photo **8271** (the About page's "who we are", 1344×896; Tweaks 1) · facts backdrop **8202** (the Customized page's Arenal volcano, 1914×822); not on the leadership draft 11209 (8222, 8227, 8228) |
| Final images | |
| Featured image · Yoast | |

Decisions: the defaults in `products/motherpages-lunch/LUNCH-MOTHER-PAGE.md` hold unless a job command says
otherwise; note any other answer here with its date.
- 2026-12-16: job started with `/motherpages-lunch Costa Rica` (user: *"Templates are in /home/eidoru/Downloads/Costa
  Rica"*): `Template 1.png`, `Template 2.png` → `templates/template-1.png`, `template-2.png`.
- 2026-12-16 (user, at the Intake checkpoint: "Approve the defaults"): section map approved with every default: layout A
  (Czech Republic live 86, as Greece), no Costa Rican layer beyond the photos, H1 "Lunch & Learn Talks in Costa Rica",
  form 11249, "Request a Proposal", facts "60–90 mins" / "35 Locations" / "< 1 Working Day to Reply", no FAQ, map,
  AI & Digital or prices; stand-ins 8211 (hero) and 8202 (facts backdrop).
- 2026-12-16 (user: *"Proceed with the next steps but skip photo session. Push when you can and remove the draft
  after."*): signed off on draft 11262 sha 54e0a09ada11dcc0, pushed to live 340, draft trashed. **Stage 4 (photos)
  skipped by the user:** the stand-ins 8269 / 8271 / 8202 stay on the live page until the user asks for photos.
---

---

# Corporate Mother Page
| Field | Value |
|---|---|
| Status | built 2026-12-16 (live, pushed) |
| Page title (= H1) | Corporate Training Courses in Costa Rica |
| Live page URL | https://costarica.knowlesti.com/corporate-training-courses-in-costa-rica/ |
| Live post ID | **176** (publish, title "Corporate Courses", slug `corporate-training-courses-in-costa-rica`, template default, parent 0, no featured image, modified 2026-12-01, **232 revisions**, rawSha `360605c73a17832b`; Yoast title "Corporate Training Courses in Costa Rica", description *"Elevate your team's skills in Costa Rica with our immersive Corporate Training Courses for effective, long-lasting results."*, no keyphrase, no breadcrumb title; read 2026-12-16); never edited until the user says "push to live" |
| Live page builder | **classic content, not Elementor** (2026-12-16): `_elementor_edit_mode` is empty, so WordPress shows `post_content` (208,656 chars): the H1, a 35-place city line, long generic prose (rainforests, beaches, eco-tourism), then 14 `<h4>` category headings with 281 course listings (a bold name, a description, a "Click here" link; no tabs, no accordion), "less than 1 working day", "give us a call", the Singapore office, and a pasted **WPForms 2371** form (Name · Email · Contact Number · Message). Its `_elementor_data` (225,689 chars) still holds an unused Elementor build: 2 containers, 3 text-editor widgets, 1 toggle (`8b1d0e3`, the same 14 categories, old ids `#elementor-tab-title-1451` … `14514`) and 1 WPForms widget. Astra meta: page-builder off, full-width container, no sidebar, title and featured image disabled; `_elementor_page_settings` hide_title. Backup: `motherpages-corporate/live-page.json` (file sha 1635e674f0d8e7de) |
| Draft slug | corporate-training-courses-in-costa-rica-draft (free: no page of any status has it, 2026-12-16) |
| Draft post ID | 11326, **in the trash since 2026-12-16** (user: *"Do the rest and then push to live, afterwards remove the draft"*; it matched live 176, 2414ec9df82d7ba7; not deleted permanently: restorable from Pages → Trash, slug now `…-draft__trashed`). Later rounds (the photos): `kti.edit` on **live 176** (+ `kti.elFlush`). Was: draft, created 2026-12-16 by `kti.elCreate`, Astra layout from the leadership page 7330: the live hub 176 is classic content; template `elementor_header_footer`, ONE HTML widget, Yoast set by `kti.seoMeta`) |
| Draft edit URL | https://costarica.knowlesti.com/wp-admin/post.php?post=11326&action=edit |
| Draft preview URL | https://costarica.knowlesti.com/?page_id=11326&preview=true |
| Pushed to live | **2026-12-16**, Push 1: draft 11326 sha `2414ec9df82d7ba7` → live 176 (rawSha `360605c73a17832b` → `2414ec9df82d7ba7`; the classic content, its 281 listings and WPForms 2371 are gone from the page, kept in `live-page.json` and the revisions; the page is now Elementor, template `elementor_header_footer`); Yoast description, keyphrase and breadcrumb title set by `kti.seoMeta` (Q10), the live page keeps its title "Corporate Courses" and Yoast title; draft 11326 then moved to the trash (user) |
| Enquiry form ID | **none** (2026-12-16, product default 1: the look is the leadership page 7330, which has no form, user 2026-12-14; as Greece, Qatar, Mauritius and Portugal): no form, no enquiry section; every enquiry button opens the Contact page https://costarica.knowlesti.com/contact/ (194), as on the leadership page. No form imported (section map open question) |
| Courses and categories | **280 courses in 14 categories** (281 listings) → `motherpages-corporate/course-catalogue.md` (2026-12-16): read from the hub's H4 headings (`hub-catalogue.py` → `parse_headings`, new); the same course set as Greece, Portugal, Mauritius, Seychelles and Nigeria, so Greece's category names and lines are used; `Tab` = the old toggle's 1451…14514; 280/280 links 200 with content (curl with a browser user agent; 2 URLs fixed: a missing slash, a 301) |
| Map | none (the leadership page 7330 has none, 2026-12-16) |
| Final images | |
| Featured image · Yoast | live 176: description, keyphrase and breadcrumb title as `section-map.md` → SEO (pushed 2026-12-16), its own Yoast title kept; no featured image (Stage 4 skipped by the user) |

Decisions: the defaults in `products/motherpages-corporate/CORPORATE-PAGE.md` hold unless a job command says
otherwise; note any other answer here with its date.
- 2026-12-16 (user, at the Intake checkpoint: *"Follow everything from Costa Rica's. But the library/catalogue should use
  Qatar's Corporate Mother Pages."*): section map approved with every default (the Costa Rica leadership page's look);
  §5 = Qatar's corporate course directory in Costa Rica's colours.
- 2026-12-16 (user: *"Skip the photo session. Do the rest and then push to live, afterwards remove the draft and send me
  the link."*): signed off on draft 11326 sha 2414ec9df82d7ba7, pushed to live 176, draft trashed. **Stage 4 (photos)
  skipped by the user:** the stand-ins 8200 / 8201 / 8224 stay on the live page until the user asks for photos.

---
