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
| Login | normal /wp-admin/ or hidden custom login (WPS Hide Login)? |
| Page builder (`shared/domains.md`) | Avada (old domain) / Elementor (new domain) |
| Theme · editor | e.g. Avada + Avada Builder (classic) / block editor |
| Code Block encoding | e.g. On (base64) |
| Page option field names | (only if `kti.options()` reports NOT FOUND: the real `_fusion[…]` names) |
| Revisions | (on / off: `kti.page(<ID>).revisions` > 0) |
| WordPress | |
| Full-width template name | e.g. *100% Width* |
| Page options to set | template 100% Width · title bar Hide · footer widgets/copyright No · **Show First Featured Image No** |
| Header position | top / **left side header** (side header → container queries) |
| Theme fonts loaded | |
| Forms plugin | Forminator (confirm installed; the user installs it if not) |
| reCAPTCHA | v2 Checkbox keys set by the user? |
| Other plugins | |
| Contact email | contact@knowlesti.sg |
| Form "From" | Knowles Training Institute Portugal · it@ssgc.group or clyde@ssgc.group (= the WP Mail SMTP sender) |
| Phone default | <cc> +<dial code> |
| Server stable? | (repeated HTTP 500s = report before building) |
| Access confirmed on | <date> — by <agent> in its browser |

## URLs
| Page | URL (post ID, status) |
|---|---|
| Corporate training courses hub | (categories may be tabs) |
| Customized page | |
| Lunch talks hub | |
| Contact · About | |
| Privacy · Terms | |
| Reviews (real testimonials) | (note whose clients they are) |
| Site logo | |
| Social | LinkedIn · Facebook · (others only if real) |
| Footer domain link text | portugal.knowlesti.com |

### Category pages and hub tabs
(real category pages; hub `#tab-…` hashes where there is none)

### Footer course links
(look up on the site; `shared/rules/footer.md`)

## Country content (every product)
| Field | Value |
|---|---|
| Cities | (map + footer + FAQ; grouped by region if many) |
| Map | `map/portugal-map.json` from `map/map-config.json` (`shared/tools/make-map-data.py`); the drawn map (cities, labels) in its `page` block, the same on every product |
| Map borders approved | (the user's yes to the borders, once per country: date) |
| Contact details | (Contact Us page: office location · phone · business hours + time zone; never invented) |
| National goal or vision | (official name + year, e.g. "UAE Vision 2031"; source URL) |
| Key sectors | (3–5) |
| Photo style (people, dress, places) | (written once at the first Stage 4; each scene comes from the mock-up's own photo) |
| Stand-in images | (3–4 Media Library IDs with people in them) |

## Notes for this site
-

---

---

# Lunch Mother Page
| Field | Value |
|---|---|
| Status | not started |
| Page title (= H1) | Lunch & Learn Talks in Portugal |
| Live page URL | https://portugal.knowlesti.com/lunch-talks-in-portugal/ |
| Live post ID | ← the existing lunch talks hub, look it up (Stage 0); never edited until the user says "push to live" |
| Live page builder | (Elementor / Avada Code Block / other: how the live hub is stored; Nigeria: Elementor text-editor widgets, one A–Z list of talks with prices, WPForms download + contact forms) |
| Draft slug | lunch-talks-in-portugal-draft |
| Draft post ID | ← filled in when the agent creates the draft (Stage 2) |
| Draft edit URL | https://portugal.knowlesti.com/wp-admin/post.php?post=<ID>&action=edit |
| Draft preview URL | https://portugal.knowlesti.com/?page_id=<ID>&preview=true |
| Pushed to live | ← date and sha, when the user says "push to live" |
| Enquiry form ID | (a copy of the domain's leadership enquiry form with its own name and subject: `products/motherpages-lunch/LUNCH-MOTHER-PAGE.md` → Defaults) |
| Talks and areas | (the live hub's talks: count + `P/talk-catalogue.md`; the areas are this page's own, checked at Stage 1) |
| Theme | (the palette picked at Stage 1: `P/DESIGN.md` → Theme; must differ from the domain's leadership and corporate pages) |
| Final images | |
| Featured image · Yoast | |

Decisions: the defaults in `products/motherpages-lunch/LUNCH-MOTHER-PAGE.md` hold unless a job command says
otherwise; note any other answer here with its date.

---

# Leadership Mother Page
| Field | Value |
|---|---|
| Status | stage 1 (section map written 2026-12-08, waiting for approval) |
| Page title (= H1) | Leadership Training Courses in Portugal |
| Live page URL | https://portugal.knowlesti.com/leadership-training-courses-in-portugal/ |
| Live post ID | **5008** (publish, slug `leadership-training-courses-in-portugal`, modified 2026-11-23, 14 revisions, rawSha `abd5f350f7bd3ad2`; read 2026-12-08); never edited until the user says "push to live" |
| Live page builder | Elementor (`_elementor_data` 26,943 chars: 2 text-editor widgets + 1 WPForms widget, form 21), template default, Astra page-builder layout, full-width container, no sidebar, title disabled, featured image disabled, no featured image (2026-12-08). Backed up 2026-12-08 (Stage 1) → `motherpages-leadership/live-page.json` (file sha cdab497f18d8a998; `_elementor_data` e520cfd1f0c1ca48; content abd5f350f7bd3ad2 = the first push's `expectLive`) |
| Draft slug | leadership-training-courses-in-portugal-draft (free: no page of any status has it, 2026-12-08) |
| Draft post ID | ← filled in when the agent creates the draft (Stage 2) |
| Draft edit URL | https://portugal.knowlesti.com/wp-admin/post.php?post=<ID>&action=edit |
| Draft preview URL | https://portugal.knowlesti.com/?page_id=<ID>&preview=true |
| Pushed to live | ← date and sha, when the user says "push to live" |
| Enquiry form ID | **9254** "Leadership Enquiry (Portugal)" (2026-12-08, Stage 0 N6): the Nigeria leadership form 11723 (`shared/tools/.bridge/form-ng-11723.json`, sha 6121c461453ae551, the Afghanistan reference format, as Mauritius 31313) localised: name, slug `leadership-enquiry-portugal`, subject *Leadership Training Enquiry (Portugal)*, Contact Number `pt`, from Knowles Training Institute Portugal · it@ssgc.group (the WP Mail SMTP sender), to contact@knowlesti.sg, the email's green `#0f6b4f` → navy `#032949` (cream `#f8f4ec`, lines `#e7e1d6`); fields Name · Email · Contact Number · Message · Consent "I agree to be contacted about this enquiry." · reCAPTCHA (v2 keys already set on the site) · "Submit enquiry"; `check-form.py` OK; the re-export equals the imported file field for field (sha ed3be9aa75f53a39). Imported by hand in Forminator's Import popup (`kti.formImport` threw "did not open": ideas #41). On no page yet. The other forms (Lunch Talk 6783, 21st Century Skills 6730, Customized 6712) stay as they are |
| Leadership courses | **44**, all 200 with content (`kti.siteCheck`, 2026-12-08): `motherpages-leadership/course-catalogue.md`. The same 44 courses as Nigeria and Mauritius (the same slugs, country swapped), so Nigeria's 9 areas and levels are used; lines = the first sentence of 5008's descriptions |
| Map | none (the Portugal leadership mock-ups show no map: §11 is a Lisbon photo, 4 cards and 2 tiles; Stage 1, 2026-12-08) |
| Related topics (§19) | the corporate hub `/corporate-training-courses-in-portugal/` (200, 2026-12-08) has 14 Elementor tabs `#elementor-tab-title-1911` … `-19114` (Career · Communication 1912 · Conflict Resolution · Customer Service · Facilitation · Leadership · Mentoring & Coaching 1917 · Marketing · Organisational Level 1919 · Personal Development 19110 · Problem Solving & Decision Making 19111 · Sales · Strategy Tools 19113 · Teamwork and Collaboration 19114) |
| Stand-ins (this page) | hero 6640 · §11 6641 · §17 6593, 6644, 6638 · §9 band 6582 · CTA 6594 · review logos SIM 6665, Global PSA 6668, FrieslandCampina 6666 (the Customized page's, 2026-12-08) |
| Final images | |
| Featured image · Yoast | live 5008: no featured image; Yoast title, description, keyphrase and breadcrumb all empty (2026-12-08) |

Decisions: the defaults in `products/motherpages-leadership/LEADERSHIP-PAGE.md` hold unless a job command says
otherwise; note any other answer here with its date.
- 2026-12-08 (user): *"I have the mothership-leadership image templates in my Downloads folder. I have already signed in to
  the domain so just proceed."*: the 7 mock-ups (`~/Downloads/Portugal motherpages-leadership/Template 1–7.png`) copied to
  `motherpages-leadership/templates/` by `new-country.py add-product --templates`, then renumbered into page order (files 1, 5, 2,
  4, 3, 6, 7 → template-1…7: `section-map.md` → open question 12).

---
