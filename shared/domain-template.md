# Domain: <Country>

One file for every product on https://<country>.knowlesti.com/. **Country part** first (the same for every product),
then **one part per product** (`products/<product>/domain-part.md`, added by `new-country.py add-product`). A site fact found later goes here once, with its date.

---

# Country part

## Site facts
| Field | Value |
|---|---|
| Site URL | https://<country>.knowlesti.com/ |
| wp-admin | https://<country>.knowlesti.com/wp-admin/ |
| New page URL (create) | https://<country>.knowlesti.com/wp-admin/post-new.php?post_type=page |
| Login | normal /wp-admin/ or hidden custom login (WPS Hide Login)? |
| Page builder | (Avada or Elementor: read in wp-admin, `shared/new-country.md` N4) |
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
(look up on the site; `shared/rules/core/footer.md`)

## Country content (every product)
| Field | Value |
|---|---|
| Demonym | (the word for the country's people and organisations: "… organisations") |
| Cities | (map + footer + FAQ; grouped by region if many) |
| Map | `map/<country>-map.json` from `map/map-config.json` (`shared/tools/make-map-data.py`); the drawn map (cities, labels) in its `page` block, the same on every product |
| Map borders approved | (the user's yes to the borders, once per country: date) |
| Contact details | (Contact Us page: office location · phone · business hours + time zone; never invented) |
| National goal or vision | (official name + year, e.g. "[Country] Vision 2031"; source URL) |
| Key sectors | (3–5) |
| Photo style (people, dress, places) | (written once at the first Stage 4; each scene comes from the mock-up's own photo) |
| Stand-in images | (3–4 Media Library IDs with people in them) |

## Notes for this site
-
