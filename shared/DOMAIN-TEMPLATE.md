# Domain: <Country>

One file for every product on https://<country>.knowlesti.com/. **Country part** first (the same for every product),
then **one part per product**. A site fact found later goes here once, with its date.
Model: `countries/Pakistan/DOMAIN.md`.

---

# Country part

## Site facts
| Field | Value |
|---|---|
| Site URL | https://<country>.knowlesti.com/ |
| wp-admin | https://<country>.knowlesti.com/wp-admin/ |
| New page URL (create) | https://<country>.knowlesti.com/wp-admin/post-new.php?post_type=page |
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
| Form "From" | Knowles Training Institute <Country> · it@ssgc.group or clyde@ssgc.group (= the WP Mail SMTP sender) |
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
| Footer domain link text | <country>.knowlesti.com |

### Category pages and hub tabs
(real category pages; hub `#tab-…` hashes where there is none)

### Footer course links
(look up on the site; `shared/rules/footer.md`)

## Country content (every product)
| Field | Value |
|---|---|
| Cities | (map + footer + FAQ; grouped by region if many) |
| Map | `map/<country>-map.json` from `map/map-config.json` (`shared/tools/make-map-data.py`); the drawn map (cities, labels) in its `page` block, the same on every product |
| Map borders approved | (the user's yes to the borders, once per country: date) |
| Contact details | (Contact Us page: office location · phone · business hours + time zone; never invented) |
| National goal or vision | (official name + year, e.g. "UAE Vision 2031"; source URL) |
| Key sectors | (3–5) |
| Photo style (people, dress, places) | (written once at the first Stage 4; each scene comes from the mock-up's own photo) |
| Stand-in images | (3–4 Media Library IDs with people in them) |

## Notes for this site
-

---

# Lunch Talks
| Field | Value |
|---|---|
| Status | not started |
| Staging page title | 10 Ways To Overcome A Fear Of Networking Lunch Talk |
| Staging page URL | |
| Staging post ID | ← different on every domain, look it up in wp-admin |
| Staging edit URL | https://<country>.knowlesti.com/wp-admin/post.php?post=<ID>&action=edit |
| Draft post ID | ← the job's draft page, created at Stage 2 (`shared/PIPELINE.md` → Draft page and push) |
| Draft preview URL | https://<country>.knowlesti.com/?page_id=<ID>&preview=true |
| Pushed to live | ← date, draft sha → live rawSha, when the user says "push to live" |
| Lunch Talk form ID | (reuse it on every talk of this domain) |
| Final images | |
| Brand accent colour | |

Decisions: the defaults in `products/lunch-talks/LUNCH-TALK.md` hold unless a job command says otherwise; note any
other answer here with its date.

---

# Customized Corporate Training
| Field | Value |
|---|---|
| Status | not started |
| Page title (= H1) | Customized Corporate Training in <Country> |
| Page slug | customized-corporate-training-in-<country> |
| Page post ID | ← the live Customized page if the site has one (Stage 0); else the draft's ID once it is published |
| Page edit URL | https://<country>.knowlesti.com/wp-admin/post.php?post=<ID>&action=edit |
| Draft post ID | ← the job's draft page, created at Stage 2 (`shared/PIPELINE.md` → Draft page and push) |
| Draft preview URL | https://<country>.knowlesti.com/?page_id=<ID>&preview=true |
| Pushed to live | ← date, draft sha → live rawSha, when the user says "push to live" |
| Live URL | ← the live page (Stage 0), or filled in when the draft is published (on the user's word) |
| Customized form ID | (reuse on every Customized page of this domain) |
| Final images | |
| Featured image · Yoast | |

Decisions: the defaults in `products/customized-corporate/CUSTOMIZED-PAGE.md` hold unless a job command says otherwise;
note any other answer here with its date.

---

# Corporate Training Courses
| Field | Value |
|---|---|
| Status | not started |
| Course staging page title | 21st Century Skills in the Workplace Training Course in <Country> |
| Course staging page URL | https://<country>.knowlesti.com/21st-century-skills-in-the-workplace-training-course-in-<country-slug>/ |
| Course staging post ID | ← different on every domain, look it up (Stage 0) |
| Course staging edit URL | https://<country>.knowlesti.com/wp-admin/post.php?post=<ID>&action=edit |
| Draft post ID | ← the job's draft page, created at Stage 2 (`shared/PIPELINE.md` → Draft page and push) |
| Draft preview URL | https://<country>.knowlesti.com/?page_id=<ID>&preview=true |
| Pushed to live | ← date, draft sha → live rawSha, when the user says "push to live" |
| Course form ID | (a course copy of the domain's Customized form, `shared/rules/forms.md`) |
| Currency | (as the domain's course pages show prices) |
| Prices (Lunch Talk 1h · Half Day · Full Day · 2 Days) | (from the domain's existing course pages; only if none shows them, the user; **never invented**) |
| Top 6 course categories | (§24: name + real URL each, checked for content) |
| Image library | ← IMG-01…IMG-11 (+12, 13) Media IDs, filled at Stage 4 (`products/corporate-training/rules/course-checklist.md` → Images) |

Decisions: the defaults in `products/corporate-training/COURSE-PAGE.md` hold unless a job command says otherwise; note
any other answer here with its date.

---

# Leadership Mother Page
| Field | Value |
|---|---|
| Status | not started |
| Page title (= H1) | Leadership Training Courses in <Country> |
| Live page URL | https://<country>.knowlesti.com/leadership-training-courses-in-<country-slug>/ |
| Live post ID | ← the existing page, look it up (Stage 0); never edited until the user says "push to live" |
| Live page builder | (Elementor / Avada Code Block / other: how the live page is stored) |
| Draft slug | leadership-training-courses-in-<country-slug>-draft |
| Draft post ID | ← filled in when the agent creates the draft (Stage 2) |
| Draft edit URL | https://<country>.knowlesti.com/wp-admin/post.php?post=<ID>&action=edit |
| Draft preview URL | https://<country>.knowlesti.com/?page_id=<ID>&preview=true |
| Pushed to live | ← date and sha, when the user says "push to live" |
| Enquiry form ID | (the domain's Customized form, reused: `products/motherpages-leadership/LEADERSHIP-PAGE.md` → Defaults) |
| Leadership courses | (the live page's course list: count + `P/course-catalogue.md`) |
| Final images | |
| Featured image · Yoast | |

Decisions: the defaults in `products/motherpages-leadership/LEADERSHIP-PAGE.md` hold unless a job command says
otherwise; note any other answer here with its date.

---

# Corporate Mother Page
| Field | Value |
|---|---|
| Status | not started |
| Page title (= H1) | Corporate Training Courses in <Country> |
| Live page URL | https://<country>.knowlesti.com/corporate-training-courses-in-<country-slug>/ |
| Live post ID | ← the existing hub page, look it up (Stage 0); never edited until the user says "push to live" |
| Live page builder | (Elementor / Avada Code Block / other: how the live page is stored; Nigeria: Elementor toggle widget, one tab per category) |
| Draft slug | corporate-training-courses-in-<country-slug>-draft |
| Draft post ID | ← filled in when the agent creates the draft (Stage 2) |
| Draft edit URL | https://<country>.knowlesti.com/wp-admin/post.php?post=<ID>&action=edit |
| Draft preview URL | https://<country>.knowlesti.com/?page_id=<ID>&preview=true |
| Pushed to live | ← date and sha, when the user says "push to live" |
| Enquiry form ID | (a copy of the domain's leadership enquiry form with its own subject: `products/motherpages-corporate/CORPORATE-PAGE.md` → Defaults) |
| Courses and categories | (the live hub's courses and categories: counts + `P/course-catalogue.md`) |
| Final images | |
| Featured image · Yoast | |

Decisions: the defaults in `products/motherpages-corporate/CORPORATE-PAGE.md` hold unless a job command says
otherwise; note any other answer here with its date.

---

# Lunch Mother Page
| Field | Value |
|---|---|
| Status | not started |
| Page title (= H1) | Lunch & Learn Talks in <Country> |
| Live page URL | https://<country>.knowlesti.com/lunch-talks-in-<country-slug>/ |
| Live post ID | ← the existing lunch talks hub, look it up (Stage 0); never edited until the user says "push to live" |
| Live page builder | (Elementor / Avada Code Block / other: how the live hub is stored; Nigeria: Elementor text-editor widgets, one A–Z list of talks with prices, WPForms download + contact forms) |
| Draft slug | lunch-talks-in-<country-slug>-draft |
| Draft post ID | ← filled in when the agent creates the draft (Stage 2) |
| Draft edit URL | https://<country>.knowlesti.com/wp-admin/post.php?post=<ID>&action=edit |
| Draft preview URL | https://<country>.knowlesti.com/?page_id=<ID>&preview=true |
| Pushed to live | ← date and sha, when the user says "push to live" |
| Enquiry form ID | (a copy of the domain's leadership enquiry form with its own name and subject: `products/motherpages-lunch/LUNCH-MOTHER-PAGE.md` → Defaults) |
| Talks and areas | (the live hub's talks: count + `P/talk-catalogue.md`; the areas are this page's own, checked at Stage 1) |
| Theme | (the palette picked at Stage 1: `P/DESIGN.md` → Theme; must differ from the domain's leadership and corporate pages) |
| Final images | |
| Featured image · Yoast | |

Decisions: the defaults in `products/motherpages-lunch/LUNCH-MOTHER-PAGE.md` hold unless a job command says
otherwise; note any other answer here with its date.

---

# About Us Page
| Field | Value |
|---|---|
| Status | not started |
| Page title (= H1) | About Knowles Training Institute <Country> |
| Live page URL | ← from the site menu's "About Us" link, after any redirect (usual: https://<country>.knowlesti.com/about-us/; `/about/` only redirects) |
| Live post ID | ← the existing About page, look it up (Stage 0); never edited until the user says "push to live" |
| Live page builder | (Elementor / Avada Code Block / other: how the live page is stored) |
| Draft slug | ← `<live slug>-draft`, e.g. about-us-draft (checked free at Stage 0) |
| Draft post ID | ← filled in when the agent creates the draft (Stage 2) |
| Draft edit URL | https://<country>.knowlesti.com/wp-admin/post.php?post=<ID>&action=edit |
| Draft preview URL | https://<country>.knowlesti.com/?page_id=<ID>&preview=true |
| Pushed to live | ← date and sha, when the user says "push to live" |
| Enquiry form ID | none (the About page has no form: its buttons go to the Contact page) |
| Company facts | (the facts this page shows, each with its source: `products/about-us/ABOUT-PAGE.md` → Facts KTI publishes, the live page, or the user with a date) |
| Final images | |
| Featured image · Yoast | |

Decisions: the defaults in `products/about-us/ABOUT-PAGE.md` hold unless a job command says otherwise; note any other
answer here with its date.

---

# Contact Us Page
| Field | Value |
|---|---|
| Status | not started |
| Page title (= H1) | Contact Knowles Training Institute <Country> |
| Live page URL | ← from the site menu's "Contact Us" link, after any redirect (`/contact/` or `/contact-us/`; on some sites `/contact/` redirects to an unrelated page) |
| Live post ID | ← the existing Contact page, look it up (Stage 0); never edited until the user says "push to live" |
| Live page builder | (Elementor / Avada Code Block / other; and the form it shows now, plugin + ID: it keeps working until the push) |
| Draft slug | ← `<live slug>-draft`, e.g. contact-draft (checked free at Stage 0) |
| Draft post ID | ← filled in when the agent creates the draft (Stage 2) |
| Draft edit URL | https://<country>.knowlesti.com/wp-admin/post.php?post=<ID>&action=edit |
| Draft preview URL | https://<country>.knowlesti.com/?page_id=<ID>&preview=true |
| Pushed to live | ← date and sha, when the user says "push to live" |
| Contact form ID | (a copy of the domain's Customized form with its own name and subject: `products/contact-us/CONTACT-PAGE.md` → Defaults) |
| Final images | |
| Featured image · Yoast | |

Decisions: the defaults in `products/contact-us/CONTACT-PAGE.md` hold unless a job command says otherwise; note any
other answer here with its date. The phone, office and hours shown come from the country part → *Contact details*.
