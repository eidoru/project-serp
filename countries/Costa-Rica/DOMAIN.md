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
| Corporate training courses hub | https://costarica.knowlesti.com/corporate-training-courses-in-costa-rica/ (**176**, publish, title "Corporate Courses"; H1 "Corporate Training Courses in Costa Rica"; 14 category headings (H4), 264 course links, no tabs) (2026-12-16) |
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
- 2026-12-16 (leadership Stage 2): the public REST API ignores query strings here (`per_page`, `page`, `_fields`: a cache in front of the site answers every `/wp-json/wp/v2/media?…` with the same first page): list media in the signed-in browser (`fetch` with the REST nonce), never with curl.
- 2026-12-16 (leadership Stage 2): every real photo in the Media Library (444 items) is already on a public page (the child pages, the Customized, About and Contact pages); none is on the home page or a mother page, so the leadership stand-ins come from child pages until Stage 4.
- 2026-12-16: the user's mock-ups came in `~/Downloads/`: *Costa Rica Leadership* (first named *Mother Pages (Home)*, the same files) = the leadership mother page (Template 1–7 → `motherpages-leadership/templates/`); *Costa Rica* = the lunch mother page's 2 templates (Costa Rica hero; *Mother Pages (Lunch Talks)* holds the same files as *Columbia*, not these), for `/motherpages-lunch`.

---

---

# Leadership Mother Page
| Field | Value |
|---|---|
| Status | built 2026-12-16 (draft) |
| Page title (= H1) | Leadership Training Courses in Costa Rica |
| Live page URL | https://costarica.knowlesti.com/leadership-training-courses-in-costa-rica/ |
| Live post ID | **7330** (publish, title "Leadership Training Courses in Costa Rica", slug `leadership-training-courses-in-costa-rica`, template default, parent 0, no featured image, modified 2026-11-30, 14 revisions, rawSha `3485c05c2354718c`; Yoast title / description / keyphrase / breadcrumb empty; read 2026-12-16); never edited until the user says "push to live" |
| Live page builder | Elementor (`_elementor_edit_mode` builder, `_elementor_data` 23,966 chars: one container of text widgets, the old SEO text with H3/H4 headings and a plain course list, no H1); Astra meta page-builder, full-width container, title disabled, no sidebar, featured image disabled (2026-12-16) |
| Draft slug | leadership-training-courses-in-costa-rica-draft |
| Draft post ID | **11209** (Draft, slug `leadership-training-courses-in-costa-rica-draft`, template `elementor_header_footer`, Astra meta from 7330; one HTML widget, no form; Yoast title / description / keyphrase / breadcrumb set by `kti.seoMeta`) (2026-12-16) |
| Draft edit URL | https://costarica.knowlesti.com/wp-admin/post.php?post=11209&action=edit |
| Draft preview URL | https://costarica.knowlesti.com/?page_id=11209&preview=true |
| Pushed to live | ← date and sha, when the user says "push to live" |
| Enquiry form ID | none: the page has no form (LEADERSHIP-PAGE.md → Form, user 2026-12-14); its enquiry buttons go to the Contact page https://costarica.knowlesti.com/contact/ |
| Leadership courses | **42** linked on the live page 7330 (its text says 44), every link 200 with content (`kti.siteCheck`, 2026-12-16) → `motherpages-leadership/course-catalogue.md` at Stage 1 |
| Map | none (the page has none: LEADERSHIP-PAGE.md → Stage 0; check the mock-ups at Stage 1) |
| Final images | |
| Featured image · Yoast | |

Decisions: the defaults in `products/motherpages-leadership/LEADERSHIP-PAGE.md` hold unless a job command says
otherwise; note any other answer here with its date.

---
