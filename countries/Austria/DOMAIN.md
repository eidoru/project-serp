# Domain: Austria

One file for every product on https://austria.knowlesti.com/. **Country part** first (the same for every product),
then **one part per product**. A site fact found later goes here once, with its date.
Model: `countries/Pakistan/DOMAIN.md`.

---

# Country part

## Site facts
| Field | Value |
|---|---|
| Site URL | https://austria.knowlesti.com/ |
| wp-admin | https://austria.knowlesti.com/wp-admin/ |
| New page URL (create) | https://austria.knowlesti.com/wp-admin/post-new.php?post_type=page |
| Login | hidden custom login (WPS Hide Login 1.9.22); the built-in browser was already signed in (2026-12-17) |
| Page builder (`shared/domains.md`) | **Elementor 4.4.3** (new domain); the live leadership page 79330 is Elementor (2026-12-17) |
| Theme · editor | **Astra 4.14.4** + Elementor (2026-12-17) |
| Code Block encoding | n/a (no Avada): Elementor stores the widgets as JSON in `_elementor_data` |
| Page option field names | n/a (Astra meta, writable by REST, as the other Elementor domains) |
| Revisions | on (leadership page 79330 has 27, 2026-12-17) |
| WordPress | not printed (no generator tag, 2026-12-17) |
| Full-width template name | `elementor_header_footer` (Elementor Full Width), as the other Elementor domains (confirm at the first Stage 2) |
| Page options to set | template `elementor_header_footer` · Astra: page-builder layout, title disabled, no sidebar, featured image disabled (copied from the live page by `kti.elCreate`) |
| Header position | top header (2026-12-17) |
| Theme fonts loaded | Inter · Plus Jakarta Sans (home page, 2026-12-17) |
| Forms plugin | Forminator 1.59.0 (active) · WPForms Lite 2.0.5.3 also active (the old leadership page 79330 → WPForms 79338): never used by our pages. Forminator forms on pages: 80079 (Customized 80045), 80160 (Contact 76798) (2026-12-17) |
| reCAPTCHA | not checked (2026-12-17): the leadership page has no form |
| Other plugins | Yoast SEO 29.1 · WP Mail SMTP 4.11.0 · WPS Hide Login 1.9.22 · Site Kit 1.194.0 · Joinchat 6.4.6 · Tawk.to 0.9.3 · WP Armour 2.5.1 · Wordfence 9.2.1 · Redirection 5.10.1 · McGinnis Helper 1.3.0 · Import / Export Customizer Settings 1.1.1 (2026-12-17) |
| Contact email | contact@knowlesti.sg |
| Form "From" | Knowles Training Institute Austria · **clyde@ssgc.group** (= the WP Mail SMTP sender, 2026-12-17) |
| Phone default | at +43 |
| Server stable? | yes: no 5xx on the 44 course pages and the site pages, signed out (2026-12-17); 404s only for /privacy-policy/, /terms-and-conditions/, /reviews/ |
| Access confirmed on | 2026-12-17 — by Claude in the built-in browser (already signed in); kti-browser 2026-12-14a installed |

## URLs
| Page | URL (post ID, status) |
|---|---|
| Corporate training courses hub | https://austria.knowlesti.com/corporate-training-courses-in-austria/ (**1569**, publish, title "Corporate Courses"; the menu's Corporate Courses; modified 2026-12-16) (2026-12-17) |
| Customized page | https://austria.knowlesti.com/customized-corporate-training-in-austria/ (**80045**, publish; Forminator **80079**) (2026-12-17) |
| Lunch talks hub | https://austria.knowlesti.com/lunch-talks-in-austria/ (**70732**, publish, title "Lunch Talks"; modified 2026-12-16) (2026-12-17) |
| Contact · About | https://austria.knowlesti.com/contact-us/ (**76798**, the menu's Contact Us; Forminator **80160**) · https://austria.knowlesti.com/about-us/ (**76788**, the menu's About Us; `/about/` redirects there). `/contact/` redirects to a lunch talk (Contact Center Training): never link it (2026-12-17) |
| Privacy · Terms | none: `/privacy-policy/` and `/terms-and-conditions/` are 404 (2026-12-17) → privacy line without a link |
| Reviews (real testimonials) | no reviews page (`/reviews/` 404, 2026-12-17); the Media Library holds knowlesti.sg client logos (80127–80149: Nanyang Polytechnic, Ministry of Education Singapore, School of the Arts Singapore, Singapore Police Force …) |
| Site logo | https://austria.knowlesti.com/wp-content/uploads/2024/02/knowles-logo-128x128.png |
| Social | LinkedIn · Facebook · (others only if real) |
| Footer domain link text | austria.knowlesti.com |
| Site footer | the theme footer already is the global KTI footer: Quick Links (incl. Leadership Training) · Popular Courses · Contact Us, "© 2026 Knowles Training Institute Austria" (2026-12-17) → Elementor pages use it (`data-site-footer`) |

### Category pages and hub tabs
(real category pages; hub `#tab-…` hashes where there is none)

### Footer course links
(look up on the site; `shared/rules/footer.md`)

## Country content (every product)
| Field | Value |
|---|---|
| Cities | from the live leadership page 79330 (2026-12-17; 40): Vienna, Graz, Linz, Salzburg, Innsbruck, Klagenfurt, Villach, Wels, Sankt Pölten, Dornbirn, Steyr, Wiener Neustadt, Feldkirch, Bregenz, Wolfsberg, Baden bei Wien, Klosterneuburg, Leoben, Krems an der Donau, Traun, Amstetten, Lustenau, Kapfenberg, Mödling, Hallein, Kufstein, Traiskirchen, Schwechat, Braunau am Inn, Stockerau, Hallstatt, Zell am See, Sölden, Mayrhofen, St. Anton am Arlberg, Ischgl, Kitzbühel, Gmunden, Bad Gastein, St. Wolfgang |
| Map | `map/austria-map.json` from `map/map-config.json` (`shared/tools/make-map-data.py`); the drawn map (cities, labels) in its `page` block, the same on every product |
| Map borders approved | (pending: first drawn 2026-12-17 on the leadership draft 81528, §11) |
| Contact details | from the Contact page 76798 (2026-12-17): phone (Singapore) **+65 6714 6663** · email contact@knowlesti.sg (reply within 1 business day) · business address 60 Paya Lebar Road, #07-54, Singapore 409051 (virtual office) · Monday to Friday, 8:30am to 5:30pm Singapore time (7 hours ahead of Austria, 6 in summer) |
| National goal or vision | (official name + year, e.g. "UAE Vision 2031"; source URL) |
| Key sectors | (3–5) |
| Photo style (people, dress, places) | (written once at the first Stage 4; each scene comes from the mock-up's own photo) |
| Stand-in images | 2026-12-17: every wide people photo in the Media Library is already on a public page (About, Contact, Customized, the 21st Century Skills course and lunch talk pages), so stand-ins repeat one of them until Stage 4; leadership draft: hero 80164 (an About case-study picture), CTA 80172 (the Contact page's Vienna). Media Library (used on the About / Contact pages): 80161 four colleagues in a meeting · 80163 five colleagues in a workshop discussion · 80169 colleagues around a laptop, Vienna meeting room · 80165 team leader with production staff · 80164 financial services manager with two colleagues · 80166 team member presenting charts; places: 80172 St. Stephen's Cathedral above Vienna |

## Notes for this site
-

---

---

# Leadership Mother Page
| Field | Value |
|---|---|
| Status | built 2026-12-17 (draft 81528, in review) |
| Page title (= H1) | Leadership Training Courses in Austria |
| Live page URL | https://austria.knowlesti.com/leadership-training-courses-in-austria/ |
| Live post ID | **79330** (publish, title "Leadership Training Courses in Austria", template default, parent 0, no featured image, modified 2026-12-03, 27 revisions, rawSha `ff085763b40ab1fd`, `_elementor_data` sha `3111c5d21ae76922` (26,435 chars); Yoast title, description, keyphrase empty; read 2026-12-17); never edited until the user says "push to live" |
| Live page builder | Elementor (2026-12-17): an H3 title, an H4 strapline, a 40-city line, 44 linked courses with a paragraph each, a **WPForms 79338** form; Astra meta set (page-builder, full-width container, no sidebar, title and featured image disabled). Backup: `motherpages-leadership/live-page.json` (id, title, slug, status, template, parent, featured_media, modified, content, meta with `_elementor_data`; file sha `d79258390243d9b9`) |
| Draft slug | leadership-training-courses-in-austria-draft (free: no page in any status, 2026-12-17) |
| Draft post ID | **81528** (draft, slug `leadership-training-courses-in-austria-draft`, template `elementor_header_footer`, Astra meta from 79330; created 2026-12-17, Stage 2) |
| Draft edit URL | https://austria.knowlesti.com/wp-admin/post.php?post=81528&action=edit |
| Draft preview URL | https://austria.knowlesti.com/?page_id=81528&preview=true |
| Pushed to live | ← date and sha, when the user says "push to live" |
| Enquiry form ID | **none** (product rule, user 2026-12-14: no enquiry section on leadership pages; every enquiry button → the Contact page https://austria.knowlesti.com/contact-us/). No form imported |
| Map | the country map `map/` (made 2026-12-17 at Stage 2 for §11: geoBoundaries 2017, the mock-up's 5 cities Vienna · Linz · Salzburg · Innsbruck · Graz, borders off; the borders' yes still to come) |
| Leadership courses | **44** on the live page 79330, every link 200 with content, no redirects (2026-12-17); the same 44 titles as Columbia → `motherpages-leadership/course-catalogue.md` |
| Final images | |
| Featured image · Yoast | |

Decisions: the defaults in `products/motherpages-leadership/LEADERSHIP-PAGE.md` hold unless a job command says
otherwise; note any other answer here with its date.
- 2026-12-17: job started with `/motherpages-leadership Austria` (user): mock-ups in `~/Downloads/Austria Mother Pages Leadership` (7 images → `motherpages-leadership/templates/template-1…7.png`); *"The 'Browse all courses' directory or library should follow Columbia's Mother Pages (Leadership)"*; *"Any bottom headers that have a text and button in a section … should be a card band"*; *"Any card grids that have an image banner should be replaced with an SVG icon banner."*

---

---

# Lunch Mother Page
| Field | Value |
|---|---|
| Status | built 2026-12-17 (draft 81812, in review) |
| Page title (= H1) | Lunch & Learn Talks in Austria |
| Live page URL | https://austria.knowlesti.com/lunch-talks-in-austria/ |
| Live post ID | **70732** (publish, title "Lunch Talks", slug `lunch-talks-in-austria`, template default, parent 0, no featured image, modified 2026-12-16, 186 revisions, rawSha `ab054c9bf02868c5`; Yoast title empty (site default "Lunch Talks - Knowles Training Institute in Austria"); read 2026-12-17); never edited until the user says "push to live" |
| Live page builder | Elementor (2026-12-17): one A–Z list of 232 talks with prices, the hub's "60-90 minutes" / "60 minutes long … 2 hours, 3 hours and even 4 hours" text, a 40-city line, "For Booking: Call +65 6714 6663", the lunch photo 1486. Backup: `motherpages-lunch/live-page.json` (id, title, slug, status, template, parent, featured_media, modified, content, meta with `_elementor_data` (120,931 chars); file sha `88dd0004f1cad1fe`) |
| Draft slug | lunch-talks-in-austria-draft (free: no page in any status, 2026-12-17) |
| Draft post ID | **81812** (draft, slug `lunch-talks-in-austria-draft`, template `elementor_header_footer`, Astra meta from 70732; created 2026-12-17, Stage 2) |
| Draft edit URL | https://austria.knowlesti.com/wp-admin/post.php?post=81812&action=edit |
| Draft preview URL | https://austria.knowlesti.com/?page_id=81812&preview=true |
| Pushed to live | ← date and sha, when the user says "push to live" |
| Map | none (the lunch mock-ups show none; product default, 2026-12-17) |
| Enquiry form ID | **81658** "Lunch Talks Hub Enquiry (Austria)" (2026-12-17, Stage 0 N6): Austria has no leadership form (leadership Enquiry form ID none), so Columbia's lunch hub form 12858 as re-exported (`shared/tools/.bridge/form-co-lunch-reexport.json`) localised → `form-at-lunch.json`: name, slug `lunch-talks-hub-enquiry-austria`, subject *Lunch Talk Enquiry (Austria)*, Contact Number `at`, from Knowles Training Institute Austria · clyde@ssgc.group, to contact@knowlesti.sg, the email's navy `#0B2A48` → `#16345F`; fields Name · Email · Contact Number · Message · Consent · reCAPTCHA; `check-form.py` OK; imported through Forminator's Import popup (it opened only with a viewport set: the hidden pane); the re-export matches field for field, notification and settings (`form-at-lunch-reexport.json`, sha 104c7f2db8d9cf02). "Hub" because the form "Lunch Talk Enquiry (Austria)" serves the talk pages. On no page yet |
| Talks and areas | **232** talks (`motherpages-lunch/talk-catalogue.md`), the same set as Columbia: its 17 checked areas row by row (Qatar's 17 on the page, user 2026-12-17); all 232 links 200 with content, signed out (2026-12-17; the site answers plain curl with 406, a browser user agent with 200); 3 slugs carry "germany" (Lean Process, Learning from Failure, Proposal Writing): real Austria pages, keep them |
| Theme | the mock-ups' own (product default 2): navy `#16345F`, ice blue `#E4F2FB`, pale gold pill `#FCEDC5`, amber `#DD8C1A`, Plus Jakarta Sans + Inter (`motherpages-lunch/DESIGN.md`, 2026-12-17); no wine (the leadership draft's colour) |
| Final images | |
| Featured image · Yoast | |

Decisions: the defaults in `products/motherpages-lunch/LUNCH-MOTHER-PAGE.md` hold unless a job command says
otherwise; note any other answer here with its date.
- 2026-12-17: job started with `/motherpages-lunch Austria` (user): mock-ups in `~/Downloads/Austria Mother Pages Lunch` (2 → `motherpages-lunch/templates/`); the category icons and their number follow Qatar's lunch page, in a section of their own, beautified; the library follows Columbia's; the mock-up's facts strip → Columbia's At a Glance; the form looks like Columbia's, the side card from Qatar, Columbia, Greece or Portugal (the agent's pick: Qatar's); card grids with an image banner → SVG icon banners.
- 2026-12-17: `/motherpages-lunch Austria — section map approved · Side card: Columbia's photo card` (user): every other question at its default; stand-ins hero 1486, BG-02 80172, IMG-03 80163.

---
