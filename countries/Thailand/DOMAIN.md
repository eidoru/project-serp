# Domain: Thailand

One file for every product on https://thailand.knowlesti.com/. **Country part** first (the same for every product),
then **one part per product**. A site fact found later goes here once, with its date.
Model: `countries/Pakistan/DOMAIN.md`.

---

# Country part

## Site facts
| Field | Value |
|---|---|
| Site URL | https://thailand.knowlesti.com/ |
| wp-admin | https://thailand.knowlesti.com/wp-admin/ |
| New page URL (create) | https://thailand.knowlesti.com/wp-admin/post-new.php?post_type=page |
| Login | hidden custom login (WPS Hide Login 1.9.22); the built-in browser was already signed in (2026-12-17) |
| Page builder (`shared/domains.md`) | **Elementor 4.4.3** (new domain); the live leadership page 9769 is Elementor (2026-12-17) |
| Theme · editor | **Astra 4.14.4** + Elementor (2026-12-17) |
| Code Block encoding | n/a (no Avada): Elementor stores the widgets as JSON in `_elementor_data` |
| Page option field names | n/a (Astra meta, writable by REST, as the other Elementor domains) |
| Revisions | on (leadership page 9769 has 18, 2026-12-17) |
| WordPress | 7.2 (2026-12-17) |
| Full-width template name | `elementor_header_footer` (Elementor Full Width: theme header and footer kept), as the other Elementor domains (the Customized page 16199 uses it) |
| Page options to set | template `elementor_header_footer` · Astra: page-builder layout, full-width container, title disabled, no sidebar, featured image disabled (as the live page 9769; copied by `kti.elCreate`) |
| Header position | top header (2026-12-17) |
| Theme fonts loaded | Inter (Astra Google fonts, home page, 2026-12-17) |
| Forms plugin | **Forminator not installed** (2026-12-17); **WPForms Lite 2.0.5.3** runs the site's forms (leadership 9766, Contact 8242, Customized 16199). Not needed for the leadership page (no form); a product with a form needs Forminator installed by the user first |
| reCAPTCHA | not checked (2026-12-17): the leadership page has no form |
| Other plugins | Yoast SEO 29.1 · WP Mail SMTP 4.11.0 · WPS Hide Login 1.9.22 · Site Kit 1.194.0 · Joinchat 6.4.6 · Tawk.to 0.9.3 · WP Armour 2.5.1 · Wordfence 9.2.1 · Redirection 5.10.1 · **WP-Optimize 4.7.2** (cache + minify: purge after saves if a change does not show) · Mirage Helper 1.5.1 (2026-12-17) |
| Contact email | contact@knowlesti.sg |
| Form "From" | Knowles Training Institute Thailand · **it@ssgc.group** (= the WP Mail SMTP sender, from name "Knowles Training Institute Thailand", 2026-12-17) |
| Phone default | th +66 |
| Server stable? | yes: no 5xx on the 44 course pages and the site pages (`kti.siteCheck`, 2026-12-17) |
| Access confirmed on | 2026-12-17 — by Claude in the built-in browser (already signed in); kti-browser 2026-12-14a installed |

## URLs
| Page | URL (post ID, status) |
|---|---|
| Corporate training courses hub | https://thailand.knowlesti.com/corporate-training-courses-in-thailand/ (**72**, publish; the menu's Corporate Courses; 14 Elementor tabs `#elementor-tab-title-2621` … `-26214`, below) (2026-12-17) |
| Customized page | https://thailand.knowlesti.com/customized-corporate-training-thailand/ (**16199**, publish, Elementor `elementor_header_footer`; already rebuilt outside this project's files, a WPForms form) (2026-12-17) |
| Lunch talks hub | https://thailand.knowlesti.com/lunch-talks-in-thailand/ (**161**, publish, title "Lunch Talks") (2026-12-17) |
| Contact · About | https://thailand.knowlesti.com/contact/ (**104**, the menu's Contact Us; WPForms 8242) · https://thailand.knowlesti.com/about/ (**102**, the menu's About Us; backup drafts 19389, 19391, 19394 exist). `/contact-us/` and `/about-us/` are 404 (2026-12-17) |
| Privacy · Terms | none published: `/privacy-policy/` is a **draft** (3) and 404 logged out, `/terms-and-conditions/` 404 (2026-12-17) → privacy line without a link |
| Reviews (real testimonials) | no reviews page (`/reviews/` 404, 2026-12-17). The Customized page 16199 quotes 3 knowlesti.sg post-course reviews (Singapore clients) word for word, logos in the Media Library: School of the Arts Singapore (16265), Gammon Construction (16256), ITOL ASIA (16258); more client logos 16247–16269 |
| Site logo | https://thailand.knowlesti.com/wp-content/uploads/2024/02/cropped-cropped-cropped-cropped-knowles-logo-300x300-1-2-128x111.jpg |
| Social | none on the site's pages (2026-12-17): the in-page footer takes the KTI LinkedIn and Facebook used on the other domains' footers (open question) |
| Footer domain link text | thailand.knowlesti.com |

### Category pages and hub tabs
Hub 72's Elementor tabs (2026-12-17), `/corporate-training-courses-in-thailand/#elementor-tab-title-<n>`: 2621 Career Skill · 2622 Communication Skills · 2623 Conflict Resolution and Meditation Skills · 2624 Customer Service Skills · 2625 Facilitation, Teaching, Training & Learning Skills · 2626 Leadership Skills · 2627 Mentoring & Coaching Skills · 2628 Marketing Skills · 2629 Organisation Level · 26210 Personal Development Skill · 26211 Problem Solving & Decision Making · 26212 Sales Skills · 26213 Strategy Tools · 26214 Teamwork and Collaboration (each "… Training Courses in Thailand"). A hash link scrolls the hub to that category's title but does not open its tab (checked 2026-12-17, Stage 2)

### Footer course links
(look up on the site; `shared/rules/footer.md`)

## Country content (every product)
| Field | Value |
|---|---|
| Cities | from the live leadership page 9769 (2026-12-17; 40): Bangkok, Nonthaburi, Pak Kret, Hat Yai, Nakhon Ratchasima, Chiang Mai, Udon Thani, Surat Thani, Khon Kaen, Pattaya, Ubon Ratchathani, Nakhon Si Thammarat, Chon Buri, Nakhon Sawan, Chiang Rai, Rayong, Phitsanulok, Songkhla, Phuket City, Samut Prakan, Yala, Ratchaburi, Pathum Thani, Samut Sakhon, Pattani, Nakhon Pathom, Phra Nakhon Si Ayutthaya, Lampang, Krabi, Phatthalung, Ayutthaya, Sukhothai, Hua Hin, Damnoen Saduak, Pai, Kanchanaburi, Khao Lak, Trang, Chanthaburi, Mae Hong Son |
| Map | `map/thailand-map.json` from `map/map-config.json` (`shared/tools/make-map-data.py`); the drawn map (cities, labels) in its `page` block, the same on every product |
| Map borders approved | (the user's yes to the borders, once per country: date) |
| Contact details | the Contact page 104 shows only **contact@knowlesti.sg** and a WPForms form: no phone, address or hours (2026-12-17) |
| National goal or vision | (official name + year, e.g. "UAE Vision 2031"; source URL) |
| Key sectors | (3–5) |
| Photo style (people, dress, places) | (written once at the first Stage 4; each scene comes from the mock-up's own photo) |
| Stand-in images | 2026-12-17 (Media Library, on the domain's other pages): 16478 corporate training workshop, Thailand (hero) · 16318 training programme built around your people · 16273 Customized hero · 16380 what is 21st century skills training; places: 16327 Chao Phraya riverside at golden hour, Bangkok · 16284 Wat Arun and the skyline at dusk · 16309 Bangkok skyline with the Grand Palace |

## Notes for this site
- **The site's footer is not the global KTI footer** (2026-12-17): Astra's footer is only "© 2026 Knowles Training Institute Thailand. Powered by Knowles Training Institute Thailand." on every page, the rebuilt Customized page included → our pages carry the **in-page global footer** and hide the site's on that page (`leadership-checklist.md` §22, the Mauritius rule, user 2026-12-08).
- Before this project's folder (2026-12-17), the Customized (16199) and About (102) pages were already rebuilt outside this project's files.
- Many pages titled "… Training Courses in Brussels, Belgium" live on this site too (14702–14787): not ours, leave them.

---

---

# Leadership Mother Page
| Field | Value |
|---|---|
| Status | built 2026-12-17 (draft 19397 saved, in review; live 9769 untouched) |
| Page title (= H1) | Leadership Training Courses in Thailand |
| Live page URL | https://thailand.knowlesti.com/leadership-training-courses-in-thailand/ |
| Live post ID | **9769** (publish, title "Leadership Training Courses in Thailand", template default, parent 0, no featured image, modified 2026-11-04, 18 revisions, rawSha `33a545b62604755d`, `_elementor_data` sha `5591c93e828e4ab2` (25,146 chars); Yoast title, description, keyphrase and breadcrumb empty; read 2026-12-17); never edited until the user says "push to live" |
| Live page builder | Elementor (2026-12-17): intro, a 40-city line, 44 linked courses with a paragraph each, a **WPForms 9766** form; Astra meta set (page-builder, full-width container, title and featured image disabled, no sidebar). Backup: `motherpages-leadership/live-page.json` (id, title, slug, status, template, parent, featured_media, modified, content, meta with `_elementor_data`; file sha `c6b0f7558891d634`) |
| Draft slug | leadership-training-courses-in-thailand-draft (free: no page in any status, 2026-12-17) |
| Draft post ID | **19397** (draft, slug leadership-training-courses-in-thailand-draft, title "Leadership Training Courses in Thailand (Draft)", template elementor_header_footer, Astra meta from 9769, one HTML widget; Yoast title, description, keyphrase, breadcrumb set; created 2026-12-17) |
| Draft edit URL | https://thailand.knowlesti.com/wp-admin/post.php?post=19397&action=edit |
| Draft preview URL | https://thailand.knowlesti.com/?page_id=19397&preview=true |
| Pushed to live | ← date and sha, when the user says "push to live" |
| Enquiry form ID | **none** (product rule, user 2026-12-14: no enquiry section on leadership pages; every enquiry button → the Contact page https://thailand.knowlesti.com/contact/). No form imported |
| Map | none (the leadership page has none; LEADERSHIP-PAGE.md → Stage 0) |
| Leadership courses | **44** on the live page 9769, every link 200 with content (`kti.siteCheck`, 2026-12-17; two slugs differ from the pattern, as the live page links them: `/delegation-and-empowerment-training-course/`, `/emotional-intelligence-in-leadership-training-courses-in-thailand/`) → `motherpages-leadership/course-catalogue.md` |
| Final images | |
| Featured image · Yoast | |

Decisions: the defaults in `products/motherpages-leadership/LEADERSHIP-PAGE.md` hold unless a job command says
otherwise; note any other answer here with its date.
- 2026-12-17: job started with `/motherpages-leadership Thailand` (user): the mock-ups are in `~/Downloads/Thailand Mother Pages Leadership` (7 images → `templates/template-1…7.png`); *"The 'Browse all courses' directory or library should follow Columbia's Mother Pages (Leadership)"*; *"Any bottom headers that have a text and button in a section, as an example: Not sure which course is right? Get a recommendation, should be a card band"*; *"Any card grids that have an image banner should be replaced with an SVG icon banner"*.
- 2026-12-17: `/motherpages-leadership Thailand — section map approved` (user): every open question at its default. The builder takes Columbia's signed-off mechanics via Belgium's (Nigeria's finish with the 2026-12-16 card rules) with a stylesheet written for the Thailand mock-ups. Stand-ins: the section map's 16478 / 16318 / 16284 / 16327, though each shows on a public page (course pages, Customized page): every other large photo in the Media Library does too (Still open until Stage 4).

---
