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
| Map | `map/<country>-map.json` from `map/map-config.json` (`shared/tools/make-map-data.py`) |
| Contact details | (Contact Us page: office location · phone · business hours + time zone; never invented) |
| National goal or vision | (official name + year, e.g. "UAE Vision 2031"; source URL) |
| Key sectors | (3–5) |
| Photo style (people, dress, places) | (written once at the first Stage 5; each scene comes from the mock-up's own photo) |
| Stand-in images | (3–4 Media Library IDs with people in them) |

## Notes for this site
-

---

# Lunch Talks
| Field | Value |
|---|---|
| Status | (not started / preview only / live, checked <date>) |
| Staging page title | 10 Ways To Overcome A Fear Of Networking Lunch Talk |
| Staging page URL | |
| Staging post ID | ← different on every domain, look it up in wp-admin |
| Staging edit URL | https://<country>.knowlesti.com/wp-admin/post.php?post=<ID>&action=edit |
| Lunch Talk form ID | (reuse it on every talk of this domain) |
| Final images | |
| Brand accent colour | |

## First-page decisions (ask once, in one message, before the section map is approved)
| # | Decision | Options | Qatar's answer (for reference only) |
|---|---|---|---|
| 1 | Look | follow this domain's templates (default) · a reference URL/screenshot for any band | own templates |
| 2 | "Hybrid" delivery | yes (SOP) / no (supervisor checklist) | yes |
| 3 | Section order (U8) | … Related → FAQ → CTA → Get in touch / SOP: CTA → FAQ → form | FAQ → CTA → Get in touch |
| 4 | Get in touch (U9) | label only / full heading + intro + 3 promises | label only |
| 5 | §10 cards | Top 6 from the hub ("Top 6 Lunch Talks for <Country>") / 6 topic-related talks | Top 6 from the hub |
| 6 | Photos on phones | all hidden ≤767px / D11 low-end only / hero ≤1279px + big photos ≤1024px | all hidden ≤767px |
| 7 | Section padding | 24px (SOP D2) / 64px | 24px |
| 8 | Supervisor-checklist fixes (design-rules) | all / none / list | none (undone) |
| 9 | Form "From" address | it@ssgc.group / clyde@ssgc.group (= the WP Mail SMTP sender) | clyde@ssgc.group |
| 10 | Missing pages (customised training, privacy) | link to … / leave out the link | both exist |

| # | This domain's answer | Date |
|---|---|---|
| 1–10 | | |

---

# Customized Corporate Training
| Field | Value |
|---|---|
| Status | (not started / draft / live, checked <date>) |
| Page title (= H1) | Customized Corporate Training in <Country> |
| Page slug | customized-corporate-training-in-<country> |
| Page post ID | ← filled in after the first Save Draft |
| Page edit URL | https://<country>.knowlesti.com/wp-admin/post.php?post=<ID>&action=edit |
| Preview URL | https://<country>.knowlesti.com/?page_id=<ID>&preview=true |
| Live URL | ← filled in after the user publishes |
| Customized form ID | (reuse on every Customized page of this domain) |
| Final images | |
| Featured image · Yoast | |

## First-page decisions (ask once, in one message, before the section map is approved)
| # | Decision | Options (default first) | Pakistan's answer (reference only) |
|---|---|---|---|
| 1 | Content | the user's checklist `products/customized-corporate/rules/customized-checklist.md` + template copy for gaps / template copy only | checklist (2026-11-19) |
| 2 | Form | the Nigeria form (export Pakistan 84407 or Nigeria 8531) / the template's fields | Nigeria form |
| 3 | Footer | global KTI footer (`shared/rules/footer.md`) / the template's footer | global footer |
| 4 | Testimonials | 3 real reviews from this domain's reviews page / another KTI domain's / remove | Pakistan reviews page (Singapore clients) |
| 5 | Spelling | match the domain: US "customized / program" or UK "customised / programme" | US |
| 6 | Photos | ~4 (hero, fit, CTA background, optional one) · hidden on phones ≤767px | 3, hidden ≤767px |
| 7 | Enquiry panel | Nigeria-style solid panel, template copy / template photo | Nigeria-style, template copy |
| 8 | Form "From" address | the domain's WP Mail SMTP sender | clyde@ssgc.group |
| 9 | Check level before hand-off | full (5 widths) / quick (1 width) | full |

| # | This domain's answer | Date |
|---|---|---|
| 1–9 | | |

---

# Corporate Training Courses
| Field | Value |
|---|---|
| Status | (not started / preview only / live, checked <date>) |
| Course staging page title | 21st Century Skills in the Workplace Training Course in <Country> |
| Course staging page URL | https://<country>.knowlesti.com/21st-century-skills-in-the-workplace-training-course-in-<country-slug>/ |
| Course staging post ID | ← different on every domain, look it up (Stage 0) |
| Course staging edit URL | https://<country>.knowlesti.com/wp-admin/post.php?post=<ID>&action=edit |
| Course form ID | (a course copy of the domain's Customized form, `products/corporate-training/rules/form-notes.md`) |
| Currency | (as the domain's course pages show prices) |
| Prices (Lunch Talk 1h · Half Day · Full Day · 2 Days) | (from the domain's existing course pages or the user; **never invented**) |
| Top 6 course categories | (§24: name + real URL each) |
| Image library | ← IMG-01…IMG-11 (+12, 13) Media IDs, filled at Stage 5/6 (`products/corporate-training/rules/course-checklist.md` → Images) |

## First-page decisions (ask once, in one message, on the domain's first course page)
| # | Decision | Options (default first) | Notes |
|---|---|---|---|
| 1 | Look | follow this domain's course templates (`DESIGN.md`) / a reference URL | |
| 2 | Form | a course copy of the domain's Customized form (own subject) / the Customized form ID itself | the Nigeria form either way |
| 3 | Section order | checklist order 1–28 / the template's order | |
| 4 | Spelling | the domain's: UK "customised / programme / organisation" or US | |
| 5 | Footer | global KTI footer in-page, theme footer hidden / the template's footer bar / the theme footer | |
| 6 | Photos | full library (11 + 2 optional), landmark slots may share 2–3 images / fewer · hidden on phones ≤767px | |
| 7 | Agenda break times | UAE: 10:30–10:45 · 12:15–13:15 · 14:45–15:00 / the template's | fixed on every course page |
| 8 | Prices | the figures above (confirm them) | never from a template |
| 9 | Check level before hand-off | full (5 widths) / quick (1 width) | |

| # | This domain's answer | Date |
|---|---|---|
| 1–9 | | |
