# Domain: Qatar

One file for every product on https://qatar.knowlesti.com/. **Country part** first, then **one part per product**.
Only Lunch Talks has been built here so far (2026-11-18/19). Moved here 2026-11-21 from the Lunch Talks file.

---

# Country part

## Site facts
| Field | Value |
|---|---|
| Site URL | https://qatar.knowlesti.com/ |
| wp-admin | https://qatar.knowlesti.com/wp-admin/ |
| Login | Hidden by **WPS Hide Login**: `/wp-admin/` returns 404 when logged out. The user signs in in the built-in browser; the session persists |
| Page builder (`shared/domains.md`) | **Avada** (old domain; user, 2026-11-21) |
| Theme · editor | Avada theme, **classic editor + Avada Builder 3.16** (confirmed in the editor 2026-11-18). Elementor 4.4 installed but not used |
| WordPress | 7.1.4 |
| Full-width template name | *100% Width* (Avada) |
| Page options to set | template 100% Width · title bar Hide · footer widgets/copyright No · **Show First Featured Image No** |
| Header position | **Left side header (~360px)** → container queries |
| Theme fonts loaded | Raleway (theme), Google Sans Text/Display. No serif loaded |
| Forms plugin | **Forminator 1.58.6**, active (WPForms Lite is also active but not used) |
| Contact email | **contact@knowlesti.sg** (the mock-up shows `contact@knowlestii.sg`, which is wrong) |
| Form "From" | Knowles Training Institute Qatar · **clyde@ssgc.group** (WP Mail SMTP From, checked 2026-11-18; force-from off) |
| Phone default | Qatar `qa` +974 |
| Server stable? | **No**: intermittent HTTP 500s on about half of requests (2026-11-18 afternoon, still on 2026-11-19). Report it if it persists |
| Access confirmed on | **2026-11-18**, built-in browser (wp-admin + post 79666 editor opened, nothing changed) |

## URLs
| Page | URL |
|---|---|
| Corporate training courses hub | https://qatar.knowlesti.com/corporate-training-courses-in-qatar/ (categories are tabs; Leadership also has `/leadership-skills-training-courses-workshops-in-Qatar/`) |
| Customized page | https://qatar.knowlesti.com/customized-corporate-training-in-qatar/ (page 90199, found 2026-11-18) |
| Lunch talks hub | https://qatar.knowlesti.com/lunch-talks-in-qatar/ (found 2026-11-18) |
| Contact · About | https://qatar.knowlesti.com/contact-us/ · https://qatar.knowlesti.com/about-us/ |
| Privacy | https://qatar.knowlesti.com/privacy-policy/ |
| Social | LinkedIn https://www.linkedin.com/company/knowles-training-institute/ · Facebook https://www.facebook.com/KnowlesTrainingInstitute (as linked on the hub page) |
| Footer domain link text | qatar.knowlesti.com |
| Footer Quick Links + Course Category URLs | built into `lunch-talks/build-page.py` (looked up at build time) |

## Country content (every product)
| Field | Value |
|---|---|
| Cities / regions | Doha · Al Rayyan · Al Wakrah & Al Daayen · Al Khor & Al Shamal · Umm Salal & Al Shahaniya (from the Lunch Talk mock-up 3) |
| Map | `map/qatar-map.json` (country + 8 municipalities + 20 places; geoBoundaries + OSM Nominatim, 2026-11-18) from `map/map-config.json` |
| Contact details | (not recorded yet) |
| National goal or vision | (not recorded yet) |
| Key sectors | (not recorded yet) |
| Photo style (people, dress, places) | *To write at the next Stage 5, from `lunch-talks/image-prompts.md`* |
| Stand-in images | **90157** qatar-office-banner.webp · **90224** qatar-21st-century-skills-hero-doha-corniche-west-bay.webp · **87855** meeting-4784909_1280.jpg · **90160** doha-waterfront-hero.webp (used by the Lunch Talk, 2026-11-18; `lunch-talks/section-map.md`) |

---

# Lunch Talks

| Field | Value |
|---|---|
| Status | done 2026-11-19 · **Live, but the last tweak is preview only**: the mobile alignment tweak of 2026-11-19 (sha `164a4ca193f33b2b` = `lunch-talks/page-copy.html`) is in the preview autosave, **not Updated** |
| Staging page title | 10 Ways To Overcome A Fear Of Networking Lunch Talk |
| Staging page URL | https://qatar.knowlesti.com/10-ways-to-overcome-a-fear-of-networking-lunch-talk/ |
| Staging post ID | **79666** |
| Staging edit URL | https://qatar.knowlesti.com/wp-admin/post.php?post=79666&action=edit |
| Lunch Talk form ID | **Forminator form 90291** "Lunch Talks Enquiry in Qatar" (created 2026-11-18 by import, phone default `qa`, from clyde@ssgc.group = WP Mail SMTP sender). Reuse it on every Qatar Lunch Talk. **Open (2026-12-01):** still the old consent line (no "…in line with the privacy policy" link); the other domains' forms were fixed, Qatar skipped for now (user) because the site was not signed in, and `/privacy-policy/` answered 404. Fix it with `shared/tools/form-fix.js` (`shared/rules/forms.md` → Changing a live form) once signed in |
| Final images | 90296 (hero) · 90297 (workplace) · 90295 (delivery) · 90294 (CTA) |
| Brand colours | maroon / burgundy primary, navy headings, gold accent rule; the full palette is in `lunch-talks/DESIGN.md` |
| Linked pages | the Customized page is linked from §8 "Explore Customisation Options" (new tab; user, 2026-11-18, final) |

## First-page decisions (answered on the first page, 2026-11-18/19)
| # | Decision | Qatar's answer |
|---|---|---|
| 1 | Look | own templates → `lunch-talks/DESIGN.md` |
| 2 | "Hybrid" delivery | yes (kept; the supervisor checklist's ban is still open) |
| 3 | Section order | … Related → FAQ → CTA → Get in touch (U8) |
| 4 | Get in touch | label only (U9) |
| 5 | §10 cards | Top 6 from the hub, "Top 6 Lunch Talks for Qatar" (2026-11-19) |
| 6 | Photos on phones | all hidden ≤767px (2026-11-19) |
| 7 | Section padding | 24px |
| 8 | Supervisor-checklist fixes | none (applied, then undone) |
| 9 | Form "From" | clyde@ssgc.group |
| 10 | Missing pages | customised + privacy pages both exist |

## Mock-ups on file
`lunch-talks/templates/template-1–5.png` (**design only**, sections 01–13). They show an "Active Listening" talk, but the
Qatar build uses the staging post's topic, *10 Ways To Overcome A Fear Of Networking*. Ignore the mock-ups' title and copy.
1. 01 Hero · 02 About · 03 Framework (10-behaviour ring)
2. 04 Agenda (durations + 5-stage flow) · 05 Who should attend · 06 Workplace application
3. 07 Delivery options · 08 Customisation (sliders) · 09 Locations (map + region cards)
4. 10 Related lunch talks · 11 FAQ (20 questions, accordion) · 12 Next-step CTA
5. 13 Get in touch (enquiry form + contact details)

## Notes
- The staging page is **published and public**, so every Update is visible live. The agent never clicks Update; the
  user checks the preview and updates it.
- Reference build for Lunch Talks: `countries/Qatar/lunch-talks/build-page.py`.
