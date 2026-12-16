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
| Corporate training courses hub | https://columbia.knowlesti.com/corporate-training-courses-in-columbia/ (**58**, publish, title "Corporate Courses"; the menu's Corporate Courses) (2026-12-16) |
| Customized page | https://columbia.knowlesti.com/customized-corporate-training-in-colombia/ (**9758**, publish, title "Customized Corporate Training in Colombia", slug spelled *colombia*; Forminator **9802**; modified 2026-12-01: already rebuilt, outside this project's files) (2026-12-16) |
| Lunch talks hub | https://columbia.knowlesti.com/lunch-talks-in-columbia/ (**595**, publish, title "Lunch Talks") (2026-12-16) |
| Contact · About | https://columbia.knowlesti.com/contact/ (**220**, the menu's Contact Us; already rebuilt: Forminator **9905**) · https://columbia.knowlesti.com/about/ (**222**, the menu's About Us). `/contact-us/` and `/about-us/` don't exist (2026-12-16) |
| Privacy · Terms | none: `/privacy-policy/` and `/terms-and-conditions/` are 404 (2026-12-16) → privacy line without a link |
| Reviews (real testimonials) | no reviews page (`/reviews/` 404, 2026-12-16); the Customized page 9758 shows Nanyang Polytechnic, Ministry of Education Singapore and School of the Arts Singapore logos (knowlesti.sg clients) |
| Site logo | https://columbia.knowlesti.com/wp-content/uploads/2024/02/cropped-cropped-cropped-knowles-logo-300x300-1-1-128x107.jpg |
| Social | LinkedIn · Facebook · (others only if real) |
| Footer domain link text | columbia.knowlesti.com |
| Site footer | the theme footer (`#colophon`, `.kco-foot`) already is the global KTI footer: Follow Us · Quick Links · Popular Courses · Contact Us, "© 2026 Knowles Training Institute Colombia" (2026-12-16) → Elementor pages use it (`data-site-footer`) |
| Spelling of the country | the slugs and the old pages say **Columbia** (the leadership page 8495, the hubs' URLs and titles); the newer pages, the footer, the Customized page and the leadership **course pages' titles** ("… Training Course in Colombia") say **Colombia** (2026-12-16) |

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
-

---

---

# Leadership Mother Page
| Field | Value |
|---|---|
| Status | built 2026-12-16 (draft 12713, in review) |
| Page title (= H1) | Leadership Training Courses in Columbia |
| Live page URL | https://columbia.knowlesti.com/leadership-training-courses-in-columbia/ |
| Live post ID | **8495** (publish, title "Leadership Training Courses in Columbia", template default, parent 0, no featured image, modified 2025-09-01, 142 revisions, rawSha `e19f7bcd22074c56`, `_elementor_data` sha `fb1cb6c6c856eb9d` (29,859 chars); read 2026-12-16); never edited until the user says "push to live" |
| Live page builder | Elementor (2026-12-16): intro, a 38-city line, 44 linked courses with a paragraph each, a **WPForms 8496** form; Astra meta set. Backup: `motherpages-leadership/live-page.json` (content, meta with `_elementor_data`, template, slug, status; file sha `384171f18407af28`) |
| Draft slug | leadership-training-courses-in-columbia-draft (free: no page in any status, 2026-12-16) |
| Draft post ID | **12713** (draft, created 2026-12-16 by `kti.elCreate`, Astra meta from 8495; template `elementor_header_footer`; ONE HTML widget, no form; Yoast title, description, keyphrase and breadcrumb set by `kti.seoMeta`) |
| Draft edit URL | https://columbia.knowlesti.com/wp-admin/post.php?post=12713&action=edit |
| Draft preview URL | https://columbia.knowlesti.com/?page_id=12713&preview=true |
| Pushed to live | ← date and sha, when the user says "push to live" |
| Enquiry form ID | **none** (product rule, user 2026-12-14: no enquiry section on leadership pages; every enquiry button → the Contact page https://columbia.knowlesti.com/contact/). No form imported |
| Map | none (the leadership page has none; LEADERSHIP-PAGE.md → Stage 0) |
| Leadership courses | **44** on the live page 8495, every link 200 with content (`kti.siteCheck`, 2026-12-16); the same 44 titles as Greece → `motherpages-leadership/course-catalogue.md` (Greece's 6 areas) |
| Final images | |
| Featured image · Yoast | |

Decisions: the defaults in `products/motherpages-leadership/LEADERSHIP-PAGE.md` hold unless a job command says
otherwise; note any other answer here with its date.

---
