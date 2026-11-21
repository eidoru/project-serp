# Domain: Pakistan

| Field | Value |
|---|---|
| Site URL | https://pakistan.knowlesti.com/ |
| wp-admin | https://pakistan.knowlesti.com/wp-admin/ |
| Staging page title | 10 Ways To Overcome A Fear Of Networking Lunch Talk in Pakistan (page, publish, last modified 2025-05-05) (checked 2026-11-20) |
| Staging page URL | https://pakistan.knowlesti.com/10-ways-to-overcome-a-fear-of-networking-lunch-talk-in-pakistan/ |
| Staging post ID | **81992** |
| Staging edit URL | https://pakistan.knowlesti.com/wp-admin/post.php?post=81992&action=edit |
| Login | **WPS Hide Login 1.9.20** active: `/wp-admin/` works while signed in; the user signs in if the session ends (rechecked 2026-11-20: already signed in in the built-in browser) |
| Theme / page builder | **Avada 7.17 + Avada Builder 3.17** (updated since 2026-11-19: was 7.16.4 / 3.16.4), classic back-end builder. Elementor 4.4.1 active but not used. Staging post 81992 today: plain Avada containers + `fusion_text`, old WPForms shortcode `[wpforms id="84271"]`. Paste via Avada **Code Block** (`tools/lt-browser-helpers.js`) (rechecked 2026-11-20) |
| Forms plugin | **Forminator 1.58.6** active. WPForms Lite 2.0.5.1 also active (the old staging content uses WPForms 84271), not used by us (rechecked 2026-11-20) |
| Contact email | contact@knowlesti.sg |
| Form "From" | **Knowles Training Institute Pakistan · clyde@ssgc.group**, mailer SMTP (WP Mail SMTP 4.10.4, rechecked 2026-11-20) |
| Lunch talks hub URL | https://pakistan.knowlesti.com/lunch-talks-in-pakistan/ (page 81879, publish, 100% Width) (rechecked 2026-11-20) |
| Customised training page URL | https://pakistan.knowlesti.com/customized-corporate-training-in-pakistan/ (page 84403, publish) (rechecked 2026-11-20) |
| Privacy policy URL | https://pakistan.knowlesti.com/privacy-policy/ (3, publish) · https://pakistan.knowlesti.com/terms-conditions/ (13171, publish) (rechecked 2026-11-20) |
| Footer: domain link text | pakistan.knowlesti.com |
| Footer: LinkedIn / Facebook URLs | LinkedIn https://www.linkedin.com/company/knowles-training-institute/ · Facebook https://www.facebook.com/KnowlesTrainingInstitute (the site footer links LinkedIn as `…/knowles-training-institute/mycompany/`, an admin view: use the plain company URL). No Instagram/YouTube on the site → not shown (rechecked 2026-11-20) |
| Footer: Quick Links + Course Category URLs | from the Customized DOMAIN.md (checked there 2026-11-19): Leadership + Communication category pages, the rest as course-hub tab hashes. Built into `fear-of-networking/build-page.py` |
| Brand accent colour | orange `#D2612E` (Lunch Talk templates) |
| Brand colours | see `DESIGN.md` (navy, orange, teal, blue, amber, purple) |
| Locations list (for "across Pakistan" section) | Karachi · Lahore · Islamabad · Faisalabad · Multan · Peshawar · Quetta (template list); the site title names Karachi, Lahore, Faisalabad, Rawalpindi, Gujranwala (rechecked 2026-11-20) |
| Header position | **Left side header** (`side-header-left` on the live staging page) → container queries (rechecked 2026-11-20) |
| Theme fonts loaded | Google Sans Text 400/500 + Google Sans Display 400/500/700 (Google Fonts link on the live staging page 81992). Courses saw Raleway on page 83811. Either way, load the page's own Google Fonts (rechecked 2026-11-20) |
| Builder · Code Block encoding | Avada Builder 3.17 classic · Code Block encoding **On** (base64; `ltCurrent()` decodes it). Staging 81992 now holds one container → column → Code Block (2026-11-20) |
| Full-width template name | *100% Width* (`100-width.php`, used by the hub 81879). Staging 81992 is on the default template today → set in Step 2 (rechecked 2026-11-20) |
| Page options to set | template 100% Width · title bar Hide (`_fusion[_page_title_bar]`) · footer widgets/copyright No · **Show First Featured Image No** (`_fusion[show_first_featured_image]`). 81992 has no `_fusion` meta yet (rechecked 2026-11-20) |
| Lunch Talk Forminator form ID | **84427** "Lunch Talks Enquiry in Pakistan" (imported 2026-11-20 from Qatar 90291, localised: `pk`, subject *New Lunch Talks Enquiry in Pakistan*, From *Knowles Training Institute Pakistan · clyde@ssgc.group*, to contact@knowlesti.sg, email in orange/navy; re-export checked, no Qatar left). reCAPTCHA v2 keys already set on the site |
| Server stable? | Yes: every REST and page request answered 200 on 2026-11-20 (Step 0) |
| Access confirmed on | 2026-11-20 · Claude (Opus 5.5) · built-in browser, user already signed in |

## First-page decisions (ask once, before the section map is approved)
Every one of these was undecided or changed mid-build on Qatar and cost rework. Ask them together in one
message on the domain's first page, record the answers here, and reuse them on every later talk of this domain.

| # | Decision | Options | Qatar's answer (for reference only) |
|---|---|---|---|
| 1 | Look | follow this domain's templates (default) · a reference URL/screenshot for any band | own templates |
| 2 | "Hybrid" delivery | yes (SOP) / no (supervisor checklist) | yes |
| 3 | Section order (U8) | … Related → FAQ → CTA → Get in touch / SOP: CTA → FAQ → form | FAQ → CTA → Get in touch |
| 4 | Get in touch (U9) | label only / full heading + intro + 3 promises | label only |
| 5 | §10 cards | Top 6 from the hub ("Top 6 Lunch Talks for Pakistan") / 6 topic-related talks | Top 6 from the hub |
| 6 | Photos on phones | all hidden ≤767px / D11 low-end only / hero ≤1279px + big photos ≤1024px | all hidden ≤767px |
| 7 | Section padding | 24px (SOP D2) / 64px | 24px |
| 8 | Supervisor-checklist fixes (design-rules) | all / none / list | none (undone) |
| 9 | Form "From" address | it@ssgc.group / clyde@ssgc.group (= the WP Mail SMTP sender) | clyde@ssgc.group |
| 10 | Missing pages (customised training, privacy) | link to … / leave out the link | both exist |

| # | This domain's answer | Date |
|---|---|---|
| 1 | own templates → `DESIGN.md` | 2026-11-20 |
| 2 | hybrid: yes (template shows it) | 2026-11-20 |
| 3 | … Related → FAQ → CTA → Get in touch (template order, U8) | 2026-11-20 |
| 4 | **full** heading + intro + 3 promises (as the template shows), not label-only (differs from Qatar) | 2026-11-20 |
| 5 | Top 6 from the hub: the six the template shows; talk URLs not checked → cards link to the hub for now | 2026-11-20 |
| 6 | all photos hidden ≤767px | 2026-11-20 |
| 7 | 24px section padding | 2026-11-20 |
| 8 | supervisor-checklist fixes: none | 2026-11-20 |
| 9 | clyde@ssgc.group (= WP Mail SMTP sender on Pakistan) | 2026-11-20 |
| 10 | customised + privacy pages both exist (from Customized) | 2026-11-20 |

**Confirmed by the user, 2026-11-20 ("Keep all 10")**: first set by the agent in the offline stage run, then shown to the user and kept as they are. Spelling: UK (as the templates).

## Domain-specific notes
- **Offline stage run, 2026-11-20** (user: "do not edit the live web, just a stage copy, entirely offline") built
  `fear-of-networking/staging-copy.html` + `local-preview.html`, but **those files (and its `build-page.py`) were not on disk** when the
  online job started later that day (only `templates/` was). The online job restarts at Step 1. `DESIGN.md` from that run is a draft.
- `pakistan-map.json` (copied from Customized) got **Rawalpindi, Gujranwala, Hyderabad** added by hand for the §9 map
  (the template's city list). Approximate city-centre coordinates, **not Nominatim-checked**: re-run
  `tools/make-map-data.py` with a `map-config.json` when online.
- Stand-in images (2026-11-20): **83823** `2024/06/Leadership-Training-Courses-in-Pakistan.png` (2000×1167) for IMG-01/03 and **81898**
  `2024/02/Lunch-and-Learn-Pakistan-1.png` (1152×672, has text) for IMG-02/04. The library has no other large people photos.
- Media REST (`/wp/v2/media`) lists nothing without the `X-WP-Nonce` header (`admin-ajax.php?action=rest-nonce`).

_Scaffolded 2026-11-20 by `_shared/tools/new-country.py`; 14 site facts copied from the other product (recheck in Step 0)._
