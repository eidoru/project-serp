# Domain: Mauritius

One file for every product on https://mauritius.knowlesti.com/. **Country part** first (the same for every product),
then **one part per product**. A site fact found later goes here once, with its date.
Model: `countries/Pakistan/DOMAIN.md`.

---

# Country part

## Site facts
| Field | Value |
|---|---|
| Site URL | https://mauritius.knowlesti.com/ |
| wp-admin | https://mauritius.knowlesti.com/wp-admin/ |
| New page URL (create) | https://mauritius.knowlesti.com/wp-admin/post-new.php?post_type=page |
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
| Form "From" | Knowles Training Institute Mauritius · it@ssgc.group or clyde@ssgc.group (= the WP Mail SMTP sender) |
| Phone default | MU +<dial code> |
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
| Footer domain link text | mauritius.knowlesti.com |

### Category pages and hub tabs
(real category pages; hub `#tab-…` hashes where there is none)

### Footer course links
(look up on the site; `shared/rules/footer.md`)

## Country content (every product)
| Field | Value |
|---|---|
| Cities | (map + footer + FAQ; grouped by region if many) |
| Map | `map/mauritius-map.json` from `map/map-config.json` (`shared/tools/make-map-data.py`); the drawn map (cities, labels) in its `page` block, the same on every product |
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

# Leadership Mother Page
| Field | Value |
|---|---|
| Status | not started |
| Page title (= H1) | Leadership Training Courses in Mauritius |
| Live page URL | https://mauritius.knowlesti.com/leadership-training-courses-in-mauritius/ |
| Live post ID | ← the existing page, look it up (Stage 0); never edited until the user says "push to live" |
| Live page builder | (Elementor / Avada Code Block / other: how the live page is stored) |
| Draft slug | leadership-training-courses-in-mauritius-draft |
| Draft post ID | ← filled in when the agent creates the draft (Stage 2) |
| Draft edit URL | https://mauritius.knowlesti.com/wp-admin/post.php?post=<ID>&action=edit |
| Draft preview URL | https://mauritius.knowlesti.com/?page_id=<ID>&preview=true |
| Pushed to live | ← date and sha, when the user says "push to live" |
| Enquiry form ID | (the domain's Customized form, reused: `products/motherpages-leadership/LEADERSHIP-PAGE.md` → Defaults) |
| Leadership courses | (the live page's course list: count + `P/course-catalogue.md`) |
| Final images | |
| Featured image · Yoast | |

Decisions: the defaults in `products/motherpages-leadership/LEADERSHIP-PAGE.md` hold unless a job command says
otherwise; note any other answer here with its date.

---
