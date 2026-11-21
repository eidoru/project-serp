# Domain: Qatar

| Field | Value |
|---|---|
| Site URL | https://qatar.knowlesti.com/ |
| wp-admin | https://qatar.knowlesti.com/wp-admin/ |
| Staging page title | 10 Ways To Overcome A Fear Of Networking Lunch Talk |
| Staging page URL | https://qatar.knowlesti.com/10-ways-to-overcome-a-fear-of-networking-lunch-talk/ |
| Staging post ID | **79666** |
| Staging edit URL | https://qatar.knowlesti.com/wp-admin/post.php?post=79666&action=edit |
| Theme / page builder | Avada theme, **classic editor + Avada Builder 3.16** (confirmed in editor 2026-11-18). Elementor 4.4 installed but not used on this post. Page template: Site Width. |
| Login | Hidden by **WPS Hide Login**: `/wp-admin/` returns 404 when logged out. The user signs in themself in the built-in browser; the session persists. |
| Forms plugin | **Forminator 1.58.6**, active (WPForms Lite is also active but not used) |
| Lunch Talk form | **Forminator form 90291** "Lunch Talks Enquiry in Qatar" (created 2026-11-18 by import, phone default `qa`, email from clyde@ssgc.group = WP Mail SMTP sender). Reuse it on every Qatar Lunch Talk |
| Course categories | No category pages: they are tabs on https://qatar.knowlesti.com/corporate-training-courses-in-qatar/ (Leadership also has `/leadership-skills-training-courses-workshops-in-Qatar/`) |
| Map data | `countries/Qatar/qatar-map.json` (country + 8 municipalities + 20 place coordinates), built by `countries/Qatar/make-qatar-map-data.py` from geoBoundaries + OSM Nominatim, 2026-11-18 |
| Site fonts | Raleway (theme), Google Sans Text/Display. No serif loaded |
| Saving | Page is Published: only *Preview Changes* / *Update*. Claude uses Preview Changes; the user clicks Update. |
| WordPress version | 7.1.4 |
| Contact email | **contact@knowlesti.sg** (template shows `contact@knowlestii.sg`, which is wrong) |
| Form "From" | Knowles Training Institute Qatar · **clyde@ssgc.group** (WP Mail SMTP From, checked 2026-11-18; force-from off) |
| Form phone default | Qatar `qa` +974 |
| Lunch talks hub URL | https://qatar.knowlesti.com/lunch-talks-in-qatar/ (found 2026-11-18) |
| Customised training page URL | https://qatar.knowlesti.com/customized-corporate-training-in-qatar/ (page 90199, found 2026-11-18). **Linked from the Lunch Talk §8 "Explore Customisation Options" button** (new tab; user, 2026-11-18, final) |
| Privacy policy URL | https://qatar.knowlesti.com/privacy-policy/ |
| Contact / About URLs | https://qatar.knowlesti.com/contact-us/ · https://qatar.knowlesti.com/about-us/ |
| Footer: domain link text | qatar.knowlesti.com |
| Footer: LinkedIn / Facebook URLs | https://www.linkedin.com/company/knowles-training-institute/ · https://www.facebook.com/KnowlesTrainingInstitute (as linked on the hub page) |
| Footer: Quick Links + Course Category URLs | TBD (look up on the site at build time) |
| Brand colours | Maroon / burgundy primary, navy headings, gold accent rule (from templates; exact hex TBD) |
| Locations list | Doha · Al Rayyan · Al Wakrah & Al Daayen · Al Khor & Al Shamal · Umm Salal & Al Shahaniya (from Template 3) |
| Access confirmed on | **2026-11-18**, built-in browser (wp-admin + post 79666 editor opened, nothing changed) |

## Templates on file
`countries/Qatar/fear-of-networking/templates/template-1–5.png` (moved 2026-11-18, renamed 2026-11-19; **design only**, sections 01–13). They show an "Active Listening" talk, but
**the Qatar build uses the staging post's topic: "10 Ways To Overcome A Fear Of Networking"**
(talk folder `countries/Qatar/fear-of-networking/`). Ignore the template's title and copy.
1. 01 Hero · 02 About · 03 Framework (10-behaviour ring)
2. 04 Agenda (durations + 5-stage flow) · 05 Who should attend · 06 Workplace application
3. 07 Delivery options · 08 Customisation (sliders) · 09 Locations (map + region cards)
4. 10 Related lunch talks · 11 FAQ (20 questions, accordion) · 12 Next-step CTA
5. 13 Get in touch (enquiry form + contact details)

| Header position | **Left side header (~360px)** → container queries |
| Page options to set | template 100% Width · title bar Hide · footer widgets/copyright No · **Show First Featured Image No** |
| Server | Intermittent HTTP 500s on ~half of requests (2026-11-18, afternoon). Report if it persists |

**Look: see `countries/Qatar/DESIGN.md`.** Reference build: `countries/Qatar/fear-of-networking/build-page.py`.

## First-page decisions (see DOMAIN-TEMPLATE.md; answered on the first page, 2026-11-18/19)
| # | Decision | Qatar's answer |
|---|---|---|
| 1 | Look | own templates → `DESIGN.md` |
| 2 | "Hybrid" delivery | yes (kept; the supervisor checklist's ban is still open) |
| 3 | Section order | … Related → FAQ → CTA → Get in touch (U8) |
| 4 | Get in touch | label only (U9) |
| 5 | §10 cards | Top 6 from the hub, "Top 6 Lunch Talks for Qatar" (2026-11-19) |
| 6 | Photos on phones | all hidden ≤767px (2026-11-19) |
| 7 | Section padding | 24px |
| 8 | Supervisor-checklist fixes | none (applied, then undone) |
| 9 | Form "From" | clyde@ssgc.group |
| 10 | Missing pages | customised + privacy pages both exist |

## Domain-specific notes
- The staging page is **published and public**, so every Update is visible live. Claude never
  clicks Update. The user checks the changes as a draft and updates it themself.
