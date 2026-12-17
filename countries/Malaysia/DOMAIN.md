# Domain: Malaysia

One file for every product on https://malaysia.knowlesti.com/. **Country part** first (the same for every product),
then **one part per product**. A site fact found later goes here once, with its date.
Model: `countries/Pakistan/DOMAIN.md`.

---

# Country part

## Site facts
| Field | Value |
|---|---|
| Site URL | https://malaysia.knowlesti.com/ |
| wp-admin | https://malaysia.knowlesti.com/wp-admin/ |
| New page URL (create) | https://malaysia.knowlesti.com/wp-admin/post-new.php?post_type=page |
| Login | hidden custom login (WPS Hide Login 1.9.22); the built-in browser was already signed in (2026-12-17) |
| Page builder (`shared/domains.md`) | **Elementor 4.4.3** (new domain); the live leadership page 10378 is Elementor (2026-12-17) |
| Theme · editor | **Astra 4.14.4** + Elementor (2026-12-17) |
| Code Block encoding | n/a (no Avada): Elementor stores the widgets as JSON in `_elementor_data` |
| Page option field names | n/a (Astra meta, writable by REST, as the other Elementor domains) |
| Revisions | on (leadership page 10378 has 18, 2026-12-17) |
| WordPress | 7.2 (generator tag, 2026-12-17) |
| Full-width template name | `elementor_header_footer` (Elementor Full Width), as the other Elementor domains (Customized 28661, Contact 153 and About 155 use it; confirm at the first Stage 2) |
| Page options to set | template `elementor_header_footer` · Astra: page-builder layout, title disabled, no sidebar, featured image disabled (copied from the live page by `kti.elCreate`) |
| Header position | top header (2026-12-17) |
| Theme fonts loaded | Inter (home page); the leadership page also loads Google Sans Text (2026-12-17) |
| Forms plugin | Forminator 1.59.0 (active) · WPForms Lite 2.0.5.3 also active (the old leadership page 10378 → WPForms 10375): never used by our pages (2026-12-17) |
| reCAPTCHA | **no keys** in Forminator → Settings → CAPTCHA (v2, v2 invisible, v3, hCaptcha all empty, 2026-12-17, lunch draft 32884): the forms' reCAPTCHA field does not render until the user enters keys (rule 10) |
| Other plugins | Yoast SEO 29.1 · WP Mail SMTP 4.11.0 · WPS Hide Login 1.9.22 · Site Kit 1.194.0 · Joinchat 6.4.6 · Tawk.to 0.9.3 · WP Armour 2.5.1 · Wordfence 9.2.1 · Redirection 5.10.1 · Mirage Helper 1.5.0 (2026-12-17) |
| Contact email | contact@knowlesti.sg |
| Form "From" | Knowles Training Institute Malaysia · **it@ssgc.group** (= the WP Mail SMTP sender; its From name "Knowles Training Institute in Malaysia", 2026-12-17) |
| Phone default | my +60 |
| Server stable? | yes: no 5xx on the 44 course pages and the site pages, signed out (2026-12-17); 404s only for /about-us/, /contact-us/, /lunch-talks-in-malaysia/, /privacy-policy/, /terms-and-conditions/, /reviews/, /testimonials/ |
| Access confirmed on | 2026-12-17 — by Claude in the built-in browser (already signed in); kti-browser 2026-12-14a installed |

## URLs
| Page | URL (post ID, status) |
|---|---|
| Corporate training courses hub | https://malaysia.knowlesti.com/corporate-training-courses-in-malaysia/ (**66**, publish, title "Corporate Courses"; the menu's Corporate Courses; modified 2026-11-03) (2026-12-17) |
| Customized page | https://malaysia.knowlesti.com/customized-corporate-training-in-malaysia/ (**28661**, publish, `elementor_header_footer`, modified 2026-10-05) (2026-12-17) |
| Lunch talks hub | https://malaysia.knowlesti.com/lunch-talk-in-malaysia/ (**258**, publish, title "Lunch Talks"; the menu's Lunch Talks; note the singular slug: `/lunch-talks-in-malaysia/` is 404) (2026-12-17) |
| Contact · About | https://malaysia.knowlesti.com/contact/ (**153**, the menu's Contact Us, `elementor_header_footer`) · https://malaysia.knowlesti.com/about/ (**155**, the menu's About Us). `/contact-us/` and `/about-us/` are 404: never link them (2026-12-17) |
| Privacy · Terms | none published: Privacy Policy page 3 is a **draft**, `/privacy-policy/` and `/terms-and-conditions/` are 404 (2026-12-17) → privacy line without a link |
| Reviews (real testimonials) | no reviews page (`/reviews/`, `/testimonials/` 404, 2026-12-17); the Media Library holds knowlesti.sg client logos (28729–28751: Nanyang Polytechnic, Ministry of Education, Singapore Police, Mitsubishi, FrieslandCampina …) and a client-logo strip 32858 |
| Site logo | https://malaysia.knowlesti.com/wp-content/uploads/2024/02/cropped-knowles-logo-128x109.jpg |
| Social | none linked on the home page (2026-12-17) |
| Footer domain link text | malaysia.knowlesti.com |
| Site footer | the theme footer is **only a copyright line** ("© 2026 Knowles Training Institute in Malaysia. Powered by Knowles Training Institute in Malaysia."), not the global KTI footer (2026-12-17): an open question at Stage 1 |

### Category pages and hub tabs
(real category pages; hub `#tab-…` hashes where there is none)

### Footer course links
(look up on the site; `shared/rules/footer.md`)

## Country content (every product)
| Field | Value |
|---|---|
| Cities | from the live leadership page 10378 (2026-12-17; 34, spelling fixed: "Cemeron" → Cameron): Kuala Lumpur, Melaka, Langkawi, Cameron Highlands, Kota Kinabalu, Penang, George Town, Kajang, Seberang Perai, Petaling Jaya, Klang, Johor Bahru, Shah Alam, Subang Jaya, Selayang, Ipoh, Seremban, Iskandar Puteri, Kuantan, Sungai Petani, Ampang Jaya, Malacca City, Sandakan, Alor Setar, Tawau, Batu Pahat, Kota Bharu, Kuala Terengganu, Kuching, Sepang, Kulim, Muar, Pasir Gudang, Kuala Langat |
| Map | `map/malaysia-map.json` from `map/map-config.json` (`shared/tools/make-map-data.py`); the drawn map (cities, labels) in its `page` block, the same on every product |
| Map borders approved | (the user's yes to the borders, once per country: date) |
| Contact details | from the Contact page 153 (2026-12-17): phone (Singapore) **+65 6714 6663** · email contact@knowlesti.sg (reply within 1 business day) · business address 60 Paya Lebar Road, #07-54, Singapore 409051 (virtual office) · Monday to Friday, 8:30am to 5:30pm Singapore time (the same as Malaysia); closed on weekends and Singapore public holidays |
| National goal or vision | (official name + year, e.g. "UAE Vision 2031"; source URL) |
| Key sectors | (3–5) |
| Photo style (people, dress, places) | (written once at the first Stage 4; each scene comes from the mock-up's own photo) |
| Stand-in images | 2026-12-17 (Media Library, used on the About / Contact pages): 32859 two colleagues at a high table, Petronas Towers behind · 32850 colleagues in a discussion around a meeting table · 32854 four colleagues around a laptop, KL skyline · 32855 advisor talking a client through options · 32851 team lead coaching two new managers · 32853 executives in a manufacturing plant; places: 28760 Kuala Lumpur skyline (light) · 28756 (dusk) |

## Notes for this site
- **Link checks: one at a time.** `kti.check`'s parallel link fetches got **522** (Cloudflare origin timeout) on 201 of the 237 links of the lunch draft; `curl` one at a time, signed out, got 200 for all 237 (2026-12-17). Read a burst of 522s as the server, not the links.
- Elementor 4.4.3 prints its ajax nonce (`elementorCommonConfig`) only on its own admin pages, not on the Pages list: `kti.elFlush` reads it from `admin.php?page=elementor` since kti 2026-12-17a (2026-12-17).

---

---

# Leadership Mother Page
| Field | Value |
|---|---|
| Status | built 2026-12-17 (draft 32867, in review) |
| Page title (= H1) | Leadership Training Courses in Malaysia |
| Live page URL | https://malaysia.knowlesti.com/leadership-training-courses-in-malaysia/ |
| Live post ID | **10378** (publish, title "Leadership Training Courses in Malaysia", template default, parent 0, no featured image, modified 2026-11-03, 18 revisions, rawSha `694577755c0b9c55`, `_elementor_data` sha `09f06d338187ba2d` (25,764 chars); Yoast title, description, keyphrase empty; read 2026-12-17); never edited until the user says "push to live" |
| Live page builder | Elementor (2026-12-17): an H3 title, an H4 strapline, a 34-city line, 44 linked courses with a paragraph each, a **WPForms 10375** form; Astra meta set (page-builder, full-width container, no sidebar, title and featured image disabled). Backup: `motherpages-leadership/live-page.json` (id, title, slug, status, template, parent, featured_media, modified, content, meta with `_elementor_data`; file sha `3abf254e7c05cc6a`) |
| Draft slug | leadership-training-courses-in-malaysia-draft (free: no page in any status, 2026-12-17) |
| Draft post ID | **32867** (draft, `elementor_header_footer`, Astra meta from 10378; created 2026-12-17) |
| Draft edit URL | https://malaysia.knowlesti.com/wp-admin/post.php?post=32867&action=edit |
| Draft preview URL | https://malaysia.knowlesti.com/?page_id=32867&preview=true |
| Map | none (the leadership page has none; LEADERSHIP-PAGE.md → Stage 0) |
| Pushed to live | ← date and sha, when the user says "push to live" |
| Enquiry form ID | **none** (product rule, user 2026-12-14: no enquiry section on leadership pages; every enquiry button → the Contact page https://malaysia.knowlesti.com/contact/). No form imported |
| Leadership courses | **44** on the live page 10378, every link 200 with content, no redirects (2026-12-17); the same 44 titles as Columbia and Austria → `motherpages-leadership/course-catalogue.md` |
| Final images | |
| Featured image · Yoast | featured: none yet (Stage 4) · Yoast on the draft (`kti.seoMeta`, 2026-12-17): title = H1, description 125, keyphrase "leadership training courses in Malaysia", breadcrumb = H1 |

Decisions: the defaults in `products/motherpages-leadership/LEADERSHIP-PAGE.md` hold unless a job command says
otherwise; note any other answer here with its date.
- 2026-12-17: job started with `/motherpages-leadership Malaysia` (user): mock-ups in `~/Downloads/Malaysia Mother Pages Leadership` (7 images → `motherpages-leadership/templates/template-1…7.png`); *"The 'Browse all courses' directory or library should follow Columbia's Mother Pages (Leadership)"*; *"Any bottom headers that have a text and button in a section, as an example: Not sure which course is right? Get a recommendation, should be a card band."*; *"Any card grids that have an image banner should be replaced with an SVG icon banner."*

---

---

# Lunch Mother Page
| Field | Value |
|---|---|
| Status | built 2026-12-17 (draft) |
| Page title (= H1) | Lunch & Learn Talks in Malaysia |
| Live page URL | https://malaysia.knowlesti.com/lunch-talk-in-malaysia/ (singular slug; `/lunch-talks-in-malaysia/` is 404) |
| Live post ID | **258** (publish, title "Lunch Talks", template default, parent 0, no featured image, modified 2025-09-02, 84 revisions, rawSha `b8a0b11507c362ce`; Yoast title, description, keyphrase empty; read 2026-12-17); never edited until the user says "push to live" |
| Live page builder | Elementor (2026-12-17): a "Top 33" download block and a contact block on **WPForms 268 / 270**, the hub's text (60-90 minutes, "60 minutes long … 2 hours, 3 hours and even 4 hours", 34 cities, +65 6714 6663, contact@knowlesti.my, "less than 1 working day"), one A–Z list of 232 talks with prices; Astra meta set. Backup: `motherpages-lunch/live-page.json` (id, title, slug, status, template, parent, featured_media, modified, content, meta with `_elementor_data`; file sha `d63480fe6613a32f`) |
| Draft slug | lunch-talks-in-malaysia-draft (free: no page in any status, 2026-12-17) |
| Draft post ID | **32884** (2026-12-17, `kti.elCreate`, Astra meta from 258, template `elementor_header_footer`; Yoast title, description, keyphrase, breadcrumb set) |
| Draft edit URL | https://malaysia.knowlesti.com/wp-admin/post.php?post=32884&action=edit |
| Draft preview URL | https://malaysia.knowlesti.com/?page_id=32884&preview=true |
| Pushed to live | ← date and sha, when the user says "push to live" |
| Enquiry form ID | **32883** "Lunch Talks Hub Enquiry (Malaysia)" (2026-12-17, Stage 0 N6): Malaysia has no leadership form (leadership Enquiry form ID none), so the newest lunch hub form of another domain, Columbia 12858 as re-exported (`shared/tools/.bridge/form-co-lunch-reexport.json`), localised → `form-my-lunch.json`: name, slug `lunch-talks-hub-enquiry-malaysia`, subject *Lunch Talk Enquiry (Malaysia)*, Contact Number `my`, from Knowles Training Institute Malaysia · it@ssgc.group, to contact@knowlesti.sg, the email's navy `#0B2A48` → `#10324E`; fields Name · Email · Contact Number · Message · Consent · reCAPTCHA; `check-form.py` OK; imported through Forminator's Import popup (`kti.formImport` gave up before the slow popup opened; the same steps by hand); the re-export matches the import (data identical, file sha 0082a591bf28d89a, `form-my-lunch-reexport.json`). On no page yet. reCAPTCHA keys: not checked yet (Stage 2) |
| Talks and areas | **232** on the live hub 258, every link 200 with content, no redirects (2026-12-17); the same talk set as Belgium and Columbia, Columbia's checked 17 areas (Qatar's 17: user rule, job command) used row by row → `motherpages-lunch/talk-catalogue.md`; one name tidied (Health, the hub's "(Updated 2019)"), one stray quote removed (Preventing Sexual Harassment in the Workplace); URLs with the trailing slash |
| Theme | **the mock-ups' own look** (product default 2): a heavy serif (U31 at Stage 2) + Inter, ink `#0A2B25`, navy buttons `#10324E`, deep green `#07443B` panels, pale mint pill `#C0E4D2`, gold tagline `#C07E24` and rules `#E2AE4A`, warm off-white page `#FBFAF8`, sand bands, five-colour area icons → `motherpages-lunch/DESIGN.md`. Shares the deep green, gold and a serif with the leadership draft 32867 (gold buttons, deep green hero): section map question 6 |
| Final images | |
| Featured image · Yoast | |
| Map | none (the lunch mock-ups show no map, 2026-12-17) |

Decisions: the defaults in `products/motherpages-lunch/LUNCH-MOTHER-PAGE.md` hold unless a job command says
otherwise; note any other answer here with its date.
- 2026-12-17: `/motherpages-lunch Malaysia — section map approved; every default` (user): side card = Columbia's photo card, H1 "Lunch & Learn Talks in Malaysia", the hub's facts, form 32883, no badges / website row, the mock-ups' look, Request a Proposal, no FAQ / map / prices, stand-ins 32850 / 28756 / 32854, the in-page global footer, Newsreader.
- 2026-12-17: job started with `/motherpages-lunch Malaysia` (user): the mock-ups are in `~/Downloads/Malaysia Mother Pages Lunch` (2 images → `templates/template-1…2.png`); *"The category icons and its number of icons follow Qatar's Mother Pages (Lunch), where it must be in its own section. Beautify the icons."*; *"The 'All Lunch & Learn Topics' directory or library should follow Columbia's Mother Pages (Lunch)"*; *"The section facts strip below the Explore Customised Corporate Training button in the mock-ups will be replaced by Columbia's At a Glance section."*; *"The mock-up's enquiry form should look like Columbia's same as its side card, but you may choose the side card from different variations of these domains: Qatar, Columbia, Greece, or Portugal"* (picked: Columbia's photo card, `motherpages-lunch/DESIGN.md`); *"Any card grids that have an image banner should be replaced with an SVG icon banner."*

---
