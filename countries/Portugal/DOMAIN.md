# Domain: Portugal

One file for every product on https://portugal.knowlesti.com/. **Country part** first (the same for every product),
then **one part per product**. A site fact found later goes here once, with its date.
Model: `countries/Pakistan/DOMAIN.md`.

---

# Country part

## Site facts
| Field | Value |
|---|---|
| Site URL | https://portugal.knowlesti.com/ |
| wp-admin | https://portugal.knowlesti.com/wp-admin/ |
| New page URL (create) | https://portugal.knowlesti.com/wp-admin/post-new.php?post_type=page |
| Login | hidden custom login (WPS Hide Login 1.9.20): the user signs in; the built-in browser was already signed in as `knowlestipt` (2026-12-08) |
| Page builder (`shared/domains.md`) | **Elementor 4.4.2** (new domain, as `shared/domains.md`): the lunch hub 53 is Elementor text-editor / heading / image / spacer widgets + 2 WPForms (2026-12-08) |
| Theme · editor | **Astra 4.14.3** + Elementor (2026-12-08) |
| Code Block encoding | n/a (no Avada): Elementor stores the widgets as JSON in `_elementor_data` |
| Page option field names | n/a (Astra meta, writable by REST, as Nigeria and Seychelles) |
| Revisions | on (lunch hub 53 has 262, 2026-12-08) |
| WordPress | |
| Full-width template name | `elementor_header_footer` (Elementor Full Width: theme header and footer kept), as Nigeria and Seychelles (confirm at the first Stage 2) |
| Page options to set | template `elementor_header_footer` · Astra: page-builder layout, title disabled, no sidebar, featured image disabled, as Nigeria |
| Header position | top header (2026-12-08) |
| Theme fonts loaded | Inter (Astra) · Source Serif 4 (home page) · Roboto, Roboto Slab (Elementor) (2026-12-08) |
| Forms plugin | Forminator 1.58.6 (active) · WPForms Lite 2.0.5.3 also active (the old pages: lunch hub 53, Contact Us → WPForms 11): never used by our pages. Forminator: 6712 (Customized page 6596) (2026-12-08) |
| reCAPTCHA | v2 Checkbox keys set in Forminator (seen by the leadership Intake session, 2026-12-08) |
| Other plugins | Yoast SEO 29.0 · WP Mail SMTP 4.10.5 · WPS Hide Login 1.9.20 · Site Kit 1.193.0 · Joinchat 6.4.5 · Tawk.to 0.9.3 · WP Armour 2.5.1 · Wordfence 9.2.0 · Redirection 5.10.1 · McGinnis Helper 1.3.0 · Import / Export Customizer Settings 1.1.0 (2026-12-08) |
| Contact email | contact@knowlesti.sg |
| Form "From" | Knowles Training Institute Portugal · **it@ssgc.group** (= the WP Mail SMTP sender, 2026-12-08) |
| Phone default | pt +351 |
| Server stable? | yes: no 5xx while checking the 232 talk pages and the site pages (2026-12-08) |
| Access confirmed on | 2026-12-08 — by Claude in the built-in browser (signed in as `knowlestipt`); kti-browser 2026-12-04a installed |

## URLs
| Page | URL (post ID, status) |
|---|---|
| Corporate training courses hub | https://portugal.knowlesti.com/corporate-training-courses-in-portugal/ (**59**, publish; Elementor tabs: `motherpages-leadership` part → Related topics) (2026-12-08) |
| Customized page | https://portugal.knowlesti.com/customized-corporate-training-in-portugal/ (**6596**, publish; Forminator 6712) (2026-12-08) |
| Lunch talks hub | https://portugal.knowlesti.com/lunch-talks-in-portugal/ (**53**, publish, title "Lunch Talks") (2026-12-08) |
| Contact · About | https://portugal.knowlesti.com/contact-us/ (email + a WPForms form 11; no office, phone or hours) · https://portugal.knowlesti.com/about-us/ (2026-12-08). **`/contact/` is not the Contact page here:** it 301-redirects to the Contact Center Training lunch talk (WordPress's slug guess, 2026-12-08), so every "→ Contact" link uses `/contact-us/` |
| Privacy · Terms | none: `/privacy-policy/` and `/terms-and-conditions/` are 404 (2026-12-08) → privacy line without a link |
| Reviews (real testimonials) | none on this site (`/reviews/` 404, 2026-12-08); the leadership part names the Customized page's review logos |
| Site logo | https://portugal.knowlesti.com/wp-content/uploads/2024/04/cropped-Knowles-Training-Institute-Logo-2-128x128.jpg |
| Social | https://www.linkedin.com/company/knowles-training-institute · https://www.facebook.com/KnowlesTrainingInstitute |
| Footer domain link text | portugal.knowlesti.com |

### Category pages and hub tabs
(real category pages; hub `#tab-…` hashes where there is none)

### Footer course links
(look up on the site; `shared/rules/footer.md`)

## Country content (every product)
| Field | Value |
|---|---|
| Cities | from the live lunch hub 53 (2026-12-08; 42): Lisbon (Lisboa), Porto, Vila Nova de Gaia, Amadora, Braga, Setúbal, Coimbra, Funchal, Almada, Aveiro, Agualva-Cacém, Viseu, Guimarães, Odivelas, Matosinhos, Barreiro, Maia, Amora, Rio Tinto, Ermesinde, Ponta Delgada, Portimão, Cascais, Loures, Esposende, Viana do Castelo, Póvoa de Varzim, Vila Nova de Famalicão, Santa Maria da Feira, Queluz, Sintra, Faro, Évora, Albufeira, Lagos, Bragança, Óbidos, Vila Real, Tavira, Fátima, Tomar, Angra do Heroísmo |
| Map | `map/portugal-map.json` from `map/map-config.json` (`shared/tools/make-map-data.py`); the drawn map (cities, labels) in its `page` block, the same on every product |
| Map borders approved | (the user's yes to the borders, once per country: date) |
| Contact details | Email **contact@knowlesti.sg** · phone **+65 6714 6663** (Singapore; on the lunch hub 53, the only number on the site). No office or business hours on the site (2026-12-08) |
| National goal or vision | (official name + year, e.g. "UAE Vision 2031"; source URL) |
| Key sectors | (3–5) |
| Photo style (people, dress, places) | (2026-12-14, the first Stage 4: corporate mother page) Professionals of today's mixed Portugal (Portuguese, Cape Verdean, Angolan, Brazilian backgrounds) in tailored suits and blazers (navy, charcoal, camel, stone), open collars, no ties, blouses, light knitwear; light airy rooms and terraces in Lisbon by the Tagus and Porto by the Douro, white limestone and terracotta roofs; clear Atlantic daylight, warm cream and sand grade with soft sky blue. Each scene comes from the mock-up's own photo (no mock-ups: the stand-in in that slot) |
| Stand-in images | 2026-12-08: 6639 Lisbon office meeting, castle view · 6640 Lisbon office presentation, river view · 6642 Lisbon waterfront business meeting · 6643 Porto riverside executive meeting (all 1672×941); places: 6641 Lisbon panorama with castle · 6644 Porto riverside panorama · 6638 Algarve coast |

## Notes for this site
- 2026-12-08: two sessions started Portugal on the same day (the leadership and the lunch mother pages, in parallel); the
  country part was filled by the lunch session.
- 2026-12-08 (lunch Build): **`/contact/` is not the Contact page here**: it 301-redirects to
  `/contact-center-training-lunch-talk-in-portugal/` (WordPress guesses a page from the slug). Enquiry buttons that the
  user asks to send "to /contact/" link **`/contact-us/`** (200, the menu's Contact Us), on every product of this site.
- 2026-12-08: the site answers **522** (Cloudflare: origin timed out) when ~200 pages are fetched at once (`kti.check`'s
  link check): links checked one at a time (curl, 0.15 s apart) all answer 200. Read a 522 list as load, not dead links.

---

---

# Lunch Mother Page
| Field | Value |
|---|---|
| Status | built 2026-12-08 (live, pushed); Stage 4 (photos) waits for the user |
| Page title (= H1) | Lunch & Learn Talks in Portugal |
| Live page URL | https://portugal.knowlesti.com/lunch-talks-in-portugal/ |
| Live post ID | **53** (publish, title "Lunch Talks", slug `lunch-talks-in-portugal`, modified 2024-09-05, 262 revisions, rawSha `09a5ed33cb3e5833`; read 2026-12-08); pushed 2026-12-08 (twice); since the draft was trashed, the page tweaks are saved on 53 directly |
| Live page builder | Elementor (2026-12-08): 8 text-editor, 1 heading, 3 image, 6 spacer widgets + **2 WPForms** (the "Top 33 Corporate Lunch & Learn Talks" download; a contact form). Text: one A–Z list of 232 talks with prices (USD 679.97 / 1,019.96 against a struck price), the 42 places, *What are lunch time talks* ("60-90 minutes", longer "2 hours, 3 hours and even 4 hours"), benefits, a keyword list; phone +65 6714 6663. No template set, no featured image, Yoast fields empty. Backup: `motherpages-lunch/live-page.json` (sha 2a622970b3134bcb) |
| Draft slug | lunch-talks-in-portugal-draft (free: no page of any status has it, 2026-12-08) |
| Draft post ID | **9255**, **moved to the trash 2026-12-08** (user: "Push to live. Move the draft to trash."; it matched live 53, 5658818160ce5b98; not deleted permanently: restorable from Pages → Trash, slug now `lunch-talks-in-portugal-draft__trashed`). Later rounds: `kti.edit` on **live 53** (+ `kti.elFlush`). Was: (draft, slug `lunch-talks-in-portugal-draft`, title "Lunch & Learn Talks in Portugal (Draft)", template `elementor_header_footer`, Astra meta from 53; ONE Elementor HTML widget; created 2026-12-08; three widgets (HTML · shortcode with form 9336 · HTML) since Tweaks 1, 2026-12-08) |
| Draft edit URL | https://portugal.knowlesti.com/wp-admin/post.php?post=9255&action=edit |
| Draft preview URL | https://portugal.knowlesti.com/?page_id=9255&preview=true |
| Pushed to live | **2026-12-08** (user: "push to live"): draft 9255 sha f27b7f3c018963b2 → live 53 (rawSha f27b7f3c018963b2; before 09a5ed33cb3e5833 = the backup); title "Lunch Talks", slug and empty Yoast title kept; Yoast description + keyphrase set. **Push 2** 2026-12-08 (user: "Push to live"): draft 5658818160ce5b98 (Tweaks 4) → live 53 (before f27b7f3c018963b2), flushed, Yoast untouched; checked logged out at 5 widths. The draft was then trashed: later tweaks go on live 53 (`expectSha` = its sha) |
| Enquiry on the page | **The form** (user, 2026-12-08, Tweaks 1: *"In the enquiry section, use an actual form instead of the one on the mock-up"*): Get in Touch holds Forminator **9336** (the shortcode widget: the page is HTML · shortcode · HTML, `kti.elPut` with `formId`); every enquiry button (hero "Request a Proposal", the help cards) goes to `#mlt-enquire`. Before (Build command, 2026-12-08): no form, buttons → `/contact-us/` |
| Enquiry form ID | **9336** "Lunch Talk Enquiry (Portugal)" (2026-12-08, Tweaks 1): the leadership form 9254's file (`shared/tools/.bridge/form-pt-lead.json`) renamed (name, slug `lunch-talk-enquiry-portugal`, subject *Lunch Talk Enquiry (Portugal)*, email heading "Lunch Talk Enquiry"), same fields (Name · Email · Contact Number `pt` · Message · Consent · reCAPTCHA · "Submit enquiry"), from it@ssgc.group, to contact@knowlesti.sg; `check-form.py` OK; imported with `kti.formImport` (worked this time); the re-export has the same fields (sha e7b5266c34c621f3). The older 6783 "KTI Portugal Lunch Talk Enquiry" (the Lunch Talk product's) is left alone |
| Talks and areas | **232 talks in 17 areas** since Tweaks 5, 2026-12-16 (Columbia's areas row by row: AI & Digital holds 3 talks from Technology and 3 from Sales; the page shows all 17: category band, library pills, facts rows). Before: **232 talks in 16 areas** (the mock-ups' 17 less AI & Digital, which has no talk) → `motherpages-lunch/talk-catalogue.md` (2026-12-08): every row checked by hand, checked against the backup (the same 232 links) and every link (232/232 answer 200 with content; 9 redirected links point at their final URLs) |
| Look | **the Mauritius lunch mother page's look in Portugal's colours** (user, 2026-12-08, Tweaks 2: *"Just copy the entire look and style of Mauritius Lunch Talks Mother Page Draft. Just adapt it to your own colors."*): `motherpages-lunch/DESIGN.md`. Before: the lunch mock-ups' own (`motherpages-lunch/templates/`) |
| Map | none (the lunch mock-ups show no map, 2026-12-08) |
| Stand-ins (this page) | IMG-01 hero 6639 (Lisbon office meeting, castle view) · BG-02 facts backdrop 6644 (Porto riverside panorama; 6641 too soft; the leadership draft also uses 6644 in §17) (Tweaks 2 follow-up, 2026-12-08) |
| Final images | |
| Featured image · Yoast | |

Decisions: the defaults in `products/motherpages-lunch/LUNCH-MOTHER-PAGE.md` hold unless a job command says
otherwise; note any other answer here with its date.
- 2026-12-08 (user, Intake command): *"Moving forward, the Lunch Talks Mother Pages will no longer rely on the Leadership
  and Corporate Mother Pages for its template. Instead, we will use template images that is purely for the Lunch Talks
  Mother Pages. To start this new transition, I want you to run /motherpages-lunch Portugal. The templates … are in my
  Downloads Folder."* Portugal is the first lunch mother page built from its own mock-ups (2 images).
- 2026-12-08 (user, at the Intake checkpoint): H1 "Lunch & Learn Talks in Portugal", then "Approve the defaults": the
  section map and its open defaults (form = a copy of leadership form 9254 named "Lunch Talk Enquiry (Portugal)",
  "Request a Proposal" for the download button, no AI & Digital area, "10+ locations" for the 50,000 figure, the promo
  tile last and two columns wide, no FAQ, stand-ins 6639 / 6641, no prices).
- 2026-12-08 (user, session *MP Lunch Talks · Sign-off*): *"signed off"*: the layout of draft 9255 (sha
  82e098abbd7081f0) signed off; the open defaults settled (`motherpages-lunch/review-notes.md` → top). Live 53 untouched.

---

# Leadership Mother Page
| Field | Value |
|---|---|
| Status | done 2026-12-08 (Stage 4 skipped: stand-ins kept, user); pushed to live 2026-12-08 |
| Page title (= H1) | Leadership Training Courses in Portugal |
| Live page URL | https://portugal.knowlesti.com/leadership-training-courses-in-portugal/ |
| Live post ID | **5008** (publish, slug `leadership-training-courses-in-portugal`, modified 2026-11-23, 14 revisions, rawSha `abd5f350f7bd3ad2`; read 2026-12-08); never edited until the user says "push to live" |
| Live page builder | Elementor (`_elementor_data` 26,943 chars: 2 text-editor widgets + 1 WPForms widget, form 21), template default, Astra page-builder layout, full-width container, no sidebar, title disabled, featured image disabled, no featured image (2026-12-08). Backed up 2026-12-08 (Stage 1) → `motherpages-leadership/live-page.json` (file sha cdab497f18d8a998; `_elementor_data` e520cfd1f0c1ca48; content abd5f350f7bd3ad2 = the first push's `expectLive`) |
| Draft slug | leadership-training-courses-in-portugal-draft (free: no page of any status has it, 2026-12-08) |
| Draft post ID | **9267** (draft, slug `leadership-training-courses-in-portugal-draft`, created 2026-12-08 by `kti.elCreate`, Astra meta from 5008; ONE Elementor HTML widget) |
| Draft edit URL | https://portugal.knowlesti.com/wp-admin/post.php?post=9267&action=edit |
| Draft preview URL | https://portugal.knowlesti.com/?page_id=9267&preview=true |
| Pushed to live | **2026-12-08** (user: "Push to live"): draft 9267 sha e60f78c08cb493d0 → live 5008 (`kti.push`, Elementor flushed, template `elementor_header_footer`; before: rawSha abd5f350f7bd3ad2 = the backup). Live keeps its title, slug and empty Yoast title; Yoast description + keyphrase set (`kti.seoMeta`). The draft 9267 stays; tweaks now go on whichever the user names (default: the draft, then a push) |
| Enquiry on the page | **None** (user, 2026-12-08, at the section map: *"To answer 13, it should redirect to contact instead."*): no form, no enquiry section; every enquiry button opens `/contact/` in a new tab, as Mauritius and Seychelles. The page is ONE Elementor HTML widget; `check-page.py --no-form` |
| Enquiry form ID | **9254** "Leadership Enquiry (Portugal)" (2026-12-08, Stage 0 N6): the Nigeria leadership form 11723 (`shared/tools/.bridge/form-ng-11723.json`, sha 6121c461453ae551, the Afghanistan reference format, as Mauritius 31313) localised: name, slug `leadership-enquiry-portugal`, subject *Leadership Training Enquiry (Portugal)*, Contact Number `pt`, from Knowles Training Institute Portugal · it@ssgc.group (the WP Mail SMTP sender), to contact@knowlesti.sg, the email's green `#0f6b4f` → navy `#032949` (cream `#f8f4ec`, lines `#e7e1d6`); fields Name · Email · Contact Number · Message · Consent "I agree to be contacted about this enquiry." · reCAPTCHA (v2 keys already set on the site) · "Submit enquiry"; `check-form.py` OK; the re-export equals the imported file field for field (sha ed3be9aa75f53a39). Imported by hand in Forminator's Import popup (`kti.formImport` threw "did not open": ideas #41). **Unused** since the section map's approval (stays in Forminator; deleting it needs the user's OK; the lunch mother page may copy it). The other forms (Lunch Talk 6783, 21st Century Skills 6730, Customized 6712) stay as they are |
| Leadership courses | **44**, all 200 with content (`kti.siteCheck`, 2026-12-08): `motherpages-leadership/course-catalogue.md`. The same 44 courses as Nigeria and Mauritius (the same slugs, country swapped), so Nigeria's 9 areas and levels are used; lines = the first sentence of 5008's descriptions |
| Map | none (the Portugal leadership mock-ups show no map: §11 is a Lisbon photo, 4 cards and 2 tiles; Stage 1, 2026-12-08) |
| Related topics (§19) | the corporate hub `/corporate-training-courses-in-portugal/` (200, 2026-12-08) has 14 Elementor tabs `#elementor-tab-title-1911` … `-19114` (Career · Communication 1912 · Conflict Resolution · Customer Service · Facilitation · Leadership · Mentoring & Coaching 1917 · Marketing · Organisational Level 1919 · Personal Development 19110 · Problem Solving & Decision Making 19111 · Sales · Strategy Tools 19113 · Teamwork and Collaboration 19114) |
| Stand-ins (this page) | hero 6640 · §11 6641 · §17 6639, 6644, 6638 · §9 band 6641 · CTA 6641 · review logos SIM 6665, Global PSA 6668, FrieslandCampina 6666 (the Customized page's). Stage 2 (2026-12-08): the section map's 6593 (326px), 6582 (123px) and 6594 (484px) were too narrow for their slots, so 6639 / 6641 (1672px) stand in |
| Final images | **Stage 4 skipped** (user, 2026-12-08: "No photo sessions"): stand-ins 6640 (hero) and 6641 (§11, CTA backdrop) stay; a later photo round needs the user's word |
| Featured image · Yoast | live 5008: no featured image; Yoast title and breadcrumb empty (the page prints the default title); description and keyphrase from the section map, set at the push (2026-12-08) |

Decisions: the defaults in `products/motherpages-leadership/LEADERSHIP-PAGE.md` hold unless a job command says
otherwise; note any other answer here with its date.
- 2026-12-08 (user): *"I have the mothership-leadership image templates in my Downloads folder. I have already signed in to
  the domain so just proceed."*: the 7 mock-ups (`~/Downloads/Portugal motherpages-leadership/Template 1–7.png`) copied to
  `motherpages-leadership/templates/` by `new-country.py add-product --templates`, then renumbered into page order (files 1, 5, 2,
  4, 3, 6, 7 → template-1…7: `section-map.md` → open question 12).
- 2026-12-08 (user, Intake, section map Q1): *"Use the mock-up's layouts but find a mix between the mock-up's finish
  and Nigeria's finish, in Portugal's colours of course."*: the mock-ups' layouts; the finish a mix of both
  (`motherpages-leadership/DESIGN.md` → Look).
- 2026-12-08 (user): *"To answer 13, it should redirect to contact instead. Aside from that, approve the defaults no form."*
  Section map approved, every other default; no enquiry form or section on the page.

---

---

# Corporate Mother Page
| Field | Value |
|---|---|
| Status | signed off 2026-12-14 |
| Page title (= H1) | Corporate Training Courses in Portugal |
| Live page URL | https://portugal.knowlesti.com/corporate-training-courses-in-portugal/ |
| Live post ID | **59** (publish, title "Corporate Training Courses in Portugal", slug `corporate-training-courses-in-portugal`, modified 2026-08-06, 51 revisions, rawSha `9e7406b34cc4bc06`; read 2026-12-08); never edited until the user says "push to live". A stray draft **6801** with the same title exists (built outside this project; left alone) |
| Live page builder | Elementor (2026-12-08): 1 toggle widget (14 tabs `#elementor-tab-title-1911` … `19114`, 281 links) + 3 text-editor widgets (the 42 places, generic prose about "sun-kissed shores", "get back to you in less than 1 working day", "give us a call", the Singapore office) + **WPForms 21**. No template set, Astra layout default, no sidebar, title and featured image disabled, no featured image. Yoast title "Corporate Training Courses in Portugal", description *"Boost your team's skills with leading corporate training in Portugal…"*, no keyphrase, no breadcrumb title. Backup: `motherpages-corporate/live-page.json` (file sha b8250e1474a8d89f; `_elementor_data` 542ce32ac461cb4e; content rawSha 9e7406b34cc4bc06 = the first push's `expectLive`) |
| Draft slug | corporate-training-courses-in-portugal-draft (free: no page of any status has it, 2026-12-08) |
| Draft post ID | **9469**, **moved to the trash 2026-12-08** (user: "After pushing to live, move the draft to trash"; not deleted permanently: that needs the user's word). Later rounds edit the live page 59. Was: (draft, slug `corporate-training-courses-in-portugal-draft`, title "Corporate Training Courses in Portugal (Draft)", created 2026-12-08 by `kti.elCreate`, template `elementor_header_footer`, Astra meta from 59 + the house values; ONE Elementor HTML widget; Yoast set by `kti.seoMeta`) |
| Draft edit URL | https://portugal.knowlesti.com/wp-admin/post.php?post=9469&action=edit |
| Draft preview URL | https://portugal.knowlesti.com/?page_id=9469&preview=true |
| Pushed to live | **2026-12-08** (user: "Push to live"): draft 9469 sha 24ffc102b538d81e → live 59 (`kti.push`, Elementor flushed, template `elementor_header_footer`; before: rawSha 9e7406b34cc4bc06 = the backup). Live keeps its title, slug and Yoast title; Yoast description + keyphrase set (`kti.seoMeta`). Checked logged out at 5 widths. The draft was then trashed: later tweaks go on live 59 (`expectSha` = its sha) |
| Enquiry form ID | **none** (2026-12-08, user: *"Just copy the style and look of the leadership page draft for Portugal"*: the leadership draft 9267 has no form, user 2026-12-08 *"it should redirect to contact instead"*): no form, no enquiry section; every enquiry button opens `/contact-us/` in a new tab (`/contact/` redirects to a lunch talk here). ONE Elementor HTML widget; `check-page.py --no-form`. No form imported (Stage 1 open question; the default needs none) |
| Courses and categories | **280 courses in 14 categories** (281 listings) → `motherpages-corporate/course-catalogue.md` (2026-12-08): the same course set as Mauritius, Seychelles and Nigeria, so their category names and lines are used; checked against the backup (every tab's links match) |
| Look | **the Portugal leadership draft 9267** (user, 2026-12-08), read at build time from `motherpages-leadership/build-page.py` (`motherpages-corporate/DESIGN.md`) |
| Map | none (as the leadership draft: its §11 is a photo, 4 cards and 2 tiles; 2026-12-08) |
| Final images | |
| Featured image · Yoast | live 59: no featured image; Yoast title "Corporate Training Courses in Portugal", description set, keyphrase and breadcrumb empty (2026-12-08) |

Decisions: the defaults in `products/motherpages-corporate/CORPORATE-PAGE.md` hold unless a job command says
otherwise; note any other answer here with its date.
- 2026-12-08 (user, Intake command): *"/motherpages-corporate Portugal Just copy the style and look of the leadership page
  draft for Portugal."*: the look is the leadership **draft** 9267, section by section; so no form (the draft has none) and
  no map (the draft has none).
- 2026-12-08 (user, at the Intake checkpoint): *"Approve, build next"*: the section map and its 9 open defaults.

---
