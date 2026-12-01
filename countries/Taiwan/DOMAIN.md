# Domain: Taiwan

One file for every product on https://taiwan.knowlesti.com/. **Country part** first (the same for every product),
then **one part per product**. A site fact found later goes here once, with its date.
Model: `countries/Pakistan/DOMAIN.md`.

---

# Country part

## Site facts
| Field | Value |
|---|---|
| Site URL | https://taiwan.knowlesti.com/ |
| wp-admin | https://taiwan.knowlesti.com/wp-admin/ |
| New page URL (create) | https://taiwan.knowlesti.com/wp-admin/post-new.php?post_type=page |
| Login | hidden custom login (WPS Hide Login 1.9.20): /wp-admin/ is a 404 signed out; the user signs in |
| Page builder (`shared/domains.md`) | Avada (old domain; Taiwan is not in either list of domains.md, wp-admin shows Avada Builder 3.17) · 2026-12-01 |
| Theme · editor | Avada 7.17 + Avada Builder 3.17 (classic editor), Avada Core 5.17 · 2026-12-01 |
| Code Block encoding | On (base64): the course page 82163 is one base64 `[fusion_code]` block · 2026-12-01 |
| Page option field names | (only if `kti.options()` reports NOT FOUND: the real `_fusion[…]` names) |
| Revisions | on (82163 had 10 on 2026-12-01) |
| WordPress | 7.1.5 · 2026-12-01 |
| Full-width template name | *100% Width* (`100-width.php`, already set on 82163) |
| Page options to set | template 100% Width · title bar Hide · footer widgets/copyright No · **Show First Featured Image No** |
| Header position | **left side header** (`side-header-left`): container queries · 2026-12-01 |
| Theme fonts loaded | Noto Sans, Source Serif 4 (theme) · the course page also loads Inter · 2026-12-01 |
| Forms plugin | Forminator 1.58.6 (active) · WPForms Lite 2.0.5.2 also active (the Contact Us page uses WPForms 82233: never ours) · 2026-12-01 |
| reCAPTCHA | v2 Checkbox key set (Forminator → Settings → CAPTCHA) · 2026-12-01 |
| Other plugins | Yoast SEO 28.9 · WP Mail SMTP 4.10.5 · WPS Hide Login 1.9.20 · Site Kit by Google 1.193.0 |
| Contact email | contact@knowlesti.sg |
| Form "From" | Knowles Training Institute Taiwan · clyde@ssgc.group (= the WP Mail SMTP sender, 2026-12-01) |
| Phone default | tw +886 |
| Server stable? | yes: 20 URLs, 0 errors (2026-12-01) |
| Access confirmed on | 2026-12-01 — by Claude (Opus 5.5) in the built-in browser pane; the user signed in |

## URLs
| Page | URL (post ID, status) |
|---|---|
| Corporate training courses hub | https://taiwan.knowlesti.com/corporate-training-courses-in-taiwan/ (70103, publish) |
| Customized page | https://taiwan.knowlesti.com/customized-corporate-training-in-taiwan/ (publish; form 82683, built 2026-11-30 outside this project) |
| Lunch talks hub | https://taiwan.knowlesti.com/lunch-talks-in-taiwan/ (79982, publish) |
| Contact · About | https://taiwan.knowlesti.com/contact-us/ (email only, WPForms) · https://taiwan.knowlesti.com/about-us/ |
| Privacy · Terms | https://taiwan.knowlesti.com/privacy-policy/ · https://taiwan.knowlesti.com/terms-conditions/ (the course page links knowlesti.sg/privacy-policy/ under its form) |
| Reviews (real testimonials) | https://taiwan.knowlesti.com/knowles-training-institute-reviews-taiwan/ (KTI clients, mostly Singapore companies) |
| Site logo | https://taiwan.knowlesti.com/wp-content/uploads/2022/09/Knowles-Training-Institute-Logo.png |
| Social | LinkedIn https://www.linkedin.com/company/knowles-training-institute · Facebook https://www.facebook.com/KnowlesTrainingInstitute |
| Footer domain link text | taiwan.knowlesti.com |

### Category pages and hub tabs
(real category pages; hub `#tab-…` hashes where there is none)

### Footer course links
(look up on the site; `shared/rules/footer.md`)

## Country content (every product)
| Field | Value |
|---|---|
| Cities | 17 locations in 5 regions (the live course page, 2026-12-01): **Northern** Taipei, New Taipei, Keelung, Taoyuan, Hsinchu, Yilan · **Central** Taichung, Changhua, Miaoli, Nantou · **Southern** Chiayi, Tainan, Kaohsiung, Pingtung · **Eastern** Hualien, Taitung · **Outlying islands** Magong (Penghu). Site title: Taipei, Kaohsiung, Taichung, Tainan, Banqiao |
| Map | **reused** from the live course page (user, 2026-12-01): `map/taiwan-map-fan.svg` (desktop, 10 labels) + `map/taiwan-map-dot.svg` (phones) + `map/taiwan-map.css`; `map-config.json` → `reuse`. No geoBoundaries data |
| Map borders approved | 2026-12-01 (user: reuse the page's existing map) |
| Contact details | from the live course page §28 (2026-12-01): office 60 Paya Lebar Road, #07-54, Singapore 409051 (a virtual office: meetings online or at your premises) · phone +65 6714 6663 · contact@knowlesti.sg · Monday to Friday, 8:30am to 5:30pm Singapore Time (SGT, UTC+8). The Contact Us page shows only the email |
| National goal or vision | none named on the site: the page says "Aligned with Taiwan's focus on skills, productivity and digital capability" (open question; never invent one) |
| Key sectors | semiconductors and electronics · advanced manufacturing · financial services · technology · retail · public sector (the live course page, 2026-12-01) |
| Photo style (people, dress, places) | (written once at the first Stage 4; each scene comes from the mock-up's own photo) |
| Stand-in images | the page already has final photos (2026-11-30): hero 82695 · team-meeting 82696 · team-solving-problem 82697 · region-taipei 82686 · team-leader 82698 · assessment 82699 · region-tainan 82700 · session 82701 · resources 82702 · region-kaohsiung 82685 · taipei-101-dusk 82688 · region-taichung 82703 |

## Notes for this site
-

---

---

# Corporate Training Courses
| Field | Value |
|---|---|
| Status | not started |
| Special run (user, 2026-12-01) | "Build on the existing web page; the design will be improved upon. Follow the same stages." + the mock-ups (`~/Downloads/Taiwan/corporate-training/`, 8 templates → `templates/`). The live page 82163 (already rebuilt 2026-11-30 outside this project, `.tw3`, all 28 sections) gives the words, facts, photos and map; the mock-ups give the improved look. Stage 2 keeps every fact and photo |
| Course staging page title | 21st Century Skills in the Workplace Training Course in Taiwan |
| Course staging page URL | https://taiwan.knowlesti.com/21st-century-skills-in-the-workplace-training-course-in-taiwan/ |
| Course staging post ID | **82163** (publish, `100-width.php`, featured 82695; built 2026-11-30 outside this project as `.tw3`, 28 sections; draft backup page 82709 "BACKUP 30 Nov 2026" exists) |
| Course staging edit URL | https://taiwan.knowlesti.com/wp-admin/post.php?post=82163&action=edit |
| Course form ID | **82707** "Taiwan: 21st Century Skills Course Enquiry" (exists, built 2026-11-30; kept, not re-imported: open question). Customized 82683 · Lunch Talk 82708 |
| Currency | USD (the live course page, 2026-12-01) |
| Prices (Lunch Talk 1h · Half Day · Full Day · 2 Days) | USD 679.97 per session · USD 289.97 · USD 439.97 · USD 589.97 per participant (the live course page §20, 2026-12-01); group discounts up to 40% for more than 2 |
| Top 6 course categories | as the live page §24 (2026-12-01): Leadership in Digital Transformation · Leadership and Influence · Communication Skills for Business Executives · Critical Thinking Skills · Emotional Intelligence · Time Management (course pages, not category pages: open question) |
| Image library | ← IMG-01…IMG-11 (+12, 13) Media IDs, filled at Stage 4 (`products/corporate-training/rules/course-checklist.md` → Images) |

Decisions: the defaults in `products/corporate-training/COURSE-PAGE.md` hold unless a job command says otherwise; note
any other answer here with its date.
