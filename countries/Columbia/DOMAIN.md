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
| Login | hidden custom login: `/wp-admin/` is a 404 signed out (2026-12-16); the user signs in |
| Page builder (`shared/domains.md`) | Elementor (new domain; `shared/domains.md` → "Colombia": the domain is spelled columbia) |
| Theme · editor | e.g. Avada + Avada Builder (classic) / block editor |
| Code Block encoding | e.g. On (base64) |
| Page option field names | (only if `kti.options()` reports NOT FOUND: the real `_fusion[…]` names) |
| Revisions | (on / off: `kti.page(<ID>).revisions` > 0) |
| WordPress | 7.2 (home page generator, 2026-12-16) |
| Full-width template name | e.g. *100% Width* |
| Page options to set | template 100% Width · title bar Hide · footer widgets/copyright No · **Show First Featured Image No** |
| Header position | top header (2026-12-16) |
| Theme fonts loaded | Inter · Plus Jakarta Sans (home page, 2026-12-16) |
| Forms plugin | Forminator (confirm installed; the user installs it if not) |
| reCAPTCHA | v2 Checkbox keys set by the user? |
| Other plugins | |
| Contact email | contact@knowlesti.sg |
| Form "From" | Knowles Training Institute Columbia · it@ssgc.group or clyde@ssgc.group (= the WP Mail SMTP sender) |
| Phone default | co +57 |
| Server stable? | yes: no 5xx on the 44 course pages and the site pages, signed out (2026-12-16) |
| Access confirmed on | <date> — by <agent> in its browser |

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
| Spelling of the country | the old pages and slugs say **Columbia** (the leadership page 8495, the hubs' URLs); the newer pages, the footer and the Customized page say **Colombia** (2026-12-16) |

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
| Status | intake (Stage 0, 2026-12-16) |
| Page title (= H1) | Leadership Training Courses in Columbia |
| Live page URL | https://columbia.knowlesti.com/leadership-training-courses-in-columbia/ |
| Live post ID | **8495** (publish, title "Leadership Training Courses in Columbia", modified 2025-09-01; read signed out 2026-12-16: revisions and rawSha at the backup); never edited until the user says "push to live" |
| Live page builder | Elementor (2026-12-16, signed out): intro, a 38-city line, 44 linked courses with a paragraph each, a **WPForms 8496** form. Backup: `motherpages-leadership/live-page.json` (Stage 1, needs the sign-in) |
| Draft slug | leadership-training-courses-in-columbia-draft (no published page has it, 2026-12-16; drafts checked at sign-in) |
| Draft post ID | ← filled in when the agent creates the draft (Stage 2) |
| Draft edit URL | https://columbia.knowlesti.com/wp-admin/post.php?post=<ID>&action=edit |
| Draft preview URL | https://columbia.knowlesti.com/?page_id=<ID>&preview=true |
| Pushed to live | ← date and sha, when the user says "push to live" |
| Enquiry form ID | **none** (product rule, user 2026-12-14: no enquiry section on leadership pages; every enquiry button → the Contact page https://columbia.knowlesti.com/contact/). No form imported |
| Map | none (the leadership page has none; LEADERSHIP-PAGE.md → Stage 0) |
| Leadership courses | **44** on the live page 8495, every link 200 with content (`kti.siteCheck`, 2026-12-16); the same 44 titles as Greece → `motherpages-leadership/course-catalogue.md` (Greece's 6 areas) |
| Final images | |
| Featured image · Yoast | |

Decisions: the defaults in `products/motherpages-leadership/LEADERSHIP-PAGE.md` hold unless a job command says
otherwise; note any other answer here with its date.

---
