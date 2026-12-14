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
| Status | built 2026-12-14 (draft) |
| Page title (= H1) | Leadership Training Courses in Greece |
| Live page URL | https://greece.knowlesti.com/leadership-training-courses-in-greece/ |
| Live post ID | **5705** (publish, title "Leadership Training Courses in Greece", modified 2026-11-28, 23 revisions, rawSha `ec56b4fbfe7d349b`, `_elementor_data` sha `10b87740920d7da0`; read 2026-12-14); never edited until the user says "push to live" |
| Live page builder | Elementor (2026-12-14): `_elementor_data` 22,651 chars, 2 text-editor widgets + 1 WPForms widget (form 5702); template default; Astra page-builder layout, full-width container, no sidebar, title disabled, featured image disabled; no featured image. Text: intro, 34 **Danish** cities (copy error), 44 linked courses with a description each |
| Draft slug | leadership-training-courses-in-greece-draft |
| Draft post ID | **9423** (draft, `leadership-training-courses-in-greece-draft`, created 2026-12-14 by `kti.elCreate`; template `elementor_header_footer`, Astra meta from 5705; Yoast title, description, keyphrase, breadcrumb set) |
| Draft edit URL | https://greece.knowlesti.com/wp-admin/post.php?post=9423&action=edit |
| Draft preview URL | https://greece.knowlesti.com/?page_id=9423&preview=true |
| Pushed to live | ← date and sha, when the user says "push to live" |
| Enquiry form ID | **9422** "Leadership Enquiry (Greece)" (2026-12-14, Stage 0 N6): the Portugal leadership form file (`shared/tools/.bridge/form-pt-lead.json`, itself Nigeria 11723 localised: the Afghanistan reference format) localised → `form-gr-lead.json` (sha 7427ceb5c66dac33): name, slug `leadership-enquiry-greece`, subject *Leadership Training Enquiry (Greece)*, Contact Number `gr`, from Knowles Training Institute Greece · clyde@ssgc.group, to contact@knowlesti.sg, email colours navy #0c3455 / cream #f3ebe1 (sampled from the mock-ups); `check-form.py` OK; imported with `kti.formImport`; re-export (sha 8cc701a2f895caf1) has the same fields and checks OK. On no page yet |
| Leadership courses | **44** on the live page 5705, every link 200 with content (`kti.siteCheck`, 2026-12-14); the same 44 titles as Nigeria and Portugal (two Greek slugs end `-2` / `-4`) → `motherpages-leadership/course-catalogue.md` (Stage 1) |
| Final images | |
| Featured image · Yoast | |

Decisions: the defaults in `products/motherpages-leadership/LEADERSHIP-PAGE.md` hold unless a job command says
otherwise; note any other answer here with its date.
- 2026-12-14: job started with `/motherpages-leadership Greece` and no answers. The 7 mock-ups were taken from
  `~/Downloads/Greece Mother Pages Leadership/Template 1–7.png` (already in page order) → `templates/template-1…7.png`.

---
