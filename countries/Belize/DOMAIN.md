# Domain: Belize

One file for every product on https://belize.knowlesti.com/. **Country part** first (the same for every product),
then **one part per product**. A site fact found later goes here once, with its date.
Model: `countries/Pakistan/DOMAIN.md`.

---

# Country part

## Site facts
| Field | Value |
|---|---|
| Site URL | https://belize.knowlesti.com/ |
| wp-admin | https://belize.knowlesti.com/wp-admin/ |
| New page URL (create) | https://belize.knowlesti.com/wp-admin/post-new.php?post_type=page |
| Login | **WPS Hide Login 1.9.20** active: `/wp-admin/` works while signed in; the user signs in if the session ends (2026-11-26: already signed in in the built-in browser) |
| Page builder (`shared/domains.md`) | **Avada** (old domain; wp-admin agrees, 2026-11-26) |
| Theme · editor | **Avada 7.17 + Avada Builder 3.17 + Avada Core 5.17**, classic back-end builder (2026-11-26) |
| Code Block encoding | **On** (Avada option `disable_code_block_encoding: true` = the *Code Block Encoding* switch on, as on every other site; confirm on the first saved Code Block, 2026-11-26) |
| Page option field names | (only if `kti.options()` reports NOT FOUND: the real `_fusion[…]` names) |
| Revisions | **on** (hub 70103: 35 revisions; lunch talks hub 82451: 48; 2026-11-26) |
| WordPress | 7.1.5 (2026-11-26) |
| Full-width template name | *100% Width* (`100-width.php`; used by 82451 and 72688, 2026-11-26) |
| Page options to set | template 100% Width · title bar Hide · footer widgets/copyright No · **Show First Featured Image No** |
| Header position | **Left side header** (`side-header-left`) → container queries (2026-11-26) |
| Theme fonts loaded | none from Google Fonts on the home page (2026-11-26): load the page's own fonts |
| Forms plugin | **Forminator 1.58.6** active. WPForms Lite 2.0.5.2 also active (the Contact Us page uses WPForms 84471), not used by us (2026-11-26) |
| reCAPTCHA | v2 Checkbox key and secret **set** (Forminator → Settings → CAPTCHA; read as set/empty only, 2026-11-26) |
| Other plugins | Yoast SEO 28.9 · WP Mail SMTP 4.10.5 · WPS Hide Login 1.9.20 · Site Kit 1.192.0 (2026-11-26) |
| Contact email | contact@knowlesti.sg |
| Form "From" | **Knowles Training Institute Belize · clyde@ssgc.group** (= the WP Mail SMTP sender and name, 2026-11-26) |
| Phone default | Belize `bz` +501 (placeholder "622 1234") |
| Server stable? | Yes: 49 page requests and every REST call answered 200 on 2026-11-26 |
| Access confirmed on | 2026-11-26 — Claude (Opus 5.5), the Claude app's built-in browser, the user already signed in |

## URLs
| Page | URL (post ID, status) |
|---|---|
| Corporate training courses hub | https://belize.knowlesti.com/corporate-training-courses-in-belize/ (70103, publish; 14 category tabs) |
| Customized page | none yet (no page with *custom* in its slug; slug `customized-corporate-training-in-belize` free, 2026-11-26) |
| Lunch talks hub | https://belize.knowlesti.com/lunch-talks-in-belize/ (82451, publish, 100% Width) |
| Contact · About | https://belize.knowlesti.com/contact-us/ (13301) · https://belize.knowlesti.com/about-us/ (13340) |
| Privacy · Terms | https://belize.knowlesti.com/privacy-policy/ (3) · https://belize.knowlesti.com/terms-conditions/ (13170) |
| Reviews (real testimonials) | https://belize.knowlesti.com/knowles-training-institute-reviews-belize/ (72688; KTI client feedback, **Singapore** clients, logos in `/wp-content/uploads/2023/05/`) |
| Site logo | `/wp-content/uploads/2021/02/Knowles-Training-Institute-Belize-logo.png` |
| Social | LinkedIn https://www.linkedin.com/company/knowles-training-institute/ · Facebook https://www.facebook.com/KnowlesTrainingInstitute (the site links LinkedIn as `…/mycompany/`, an admin view: use the plain URL). No others |
| Brochure | https://belize.knowlesti.com/download-2021-brochure/ (46543) |
| Footer domain link text | belize.knowlesti.com |

### Category pages and hub tabs
All checked with `kti.siteCheck` on 2026-11-26.
- **Category pages with content:** Leadership `/leadership-training-courses-in-belize/` (84099, 18 023 chars) ·
  Interpersonal Communication `/interpersonal-communication-skills-training-courses-workshops-in-belize/` (82470).
- **Empty** (200 but ~100 chars: never link): the `…-skills-training-courses-workshops-in-belize/` pages for leadership,
  communication, customer service, sales, problem solving, teamwork, personal development, conflict resolution, time
  management, project management, HR, management, soft skills, presentation, decision making, compliance, business
  strategy, thinking.
- **Hub tabs** (same hashes as Pakistan): Career Skills `#tab-70145e13008be377d2f` · Communication Skills
  `#tab-8cc442b847d03d94cc4` · Conflict Resolution and Mediation `#tab-973aa04b98330fb13e3` · Customer Service
  `#tab-71c77aff1ee6eda6508` · Facilitation, Teaching, Training `#tab-8bf79661611f007e6f2` · Leadership & Management
  `#tab-95a384e9f9d52061182` · Mentoring and Coaching `#tab-e55f517720f36856911` · Marketing `#tab-99d188f4a21f270c10f` ·
  Organisation Level `#tab-e49a714cf8abcef4bf2` · Personal Development `#tab-f932085f08a537d2624` · Problem Solving &
  Decision Making `#tab-00648c0cedb1c9c94d5` · Sales `#tab-2e8a1b482ba5be537cb` · Strategy Tools `#tab-ef21ec17302d65ff89a` ·
  Teamwork and Collaboration `#tab-2a50de5ad2da7f3d9cf`

### Footer course links
(all 200 with content, 2026-11-26)
| Popular Training Courses | URL path | Professional Development Courses | URL path |
|---|---|---|---|
| Leadership Training | /leadership-training-courses-in-belize/ | Emotional Intelligence Training | /emotional-intelligence-training-course-in-belize/ |
| Communication Skills Training | /interpersonal-communication-skills-training-courses-workshops-in-belize/ | Strategic Thinking Training | /strategic-thinking-skills-training-course-in-belize/ |
| Time Management Training | /time-management-training-course-in-belize/ | Change Management Training | /change-management-and-leadership-training-course-in-belize/ |
| Sales Training | /sales-skills-training-course-in-belize/ | Conflict Resolution Training | /conflict-resolution-for-leaders-training-course-in-belize/ |
| Customer Service Training | /customer-service-skills-training-course-in-belize/ | Team Building Training | /team-building-training-course-in-belize/ |
| Project Management Training | /project-management-skills-training-course-in-belize-2/ | Coaching and Mentoring Training | /coaching-and-mentoring-skills-training-course-in-belize/ |

Other course pages: HR `/human-resource-management-training-course-in-belize/` · Agile PM
`/agile-project-management-training-course-in-belize/`.

## Country content (every product)
| Field | Value |
|---|---|
| Cities | **9 on the map** (2026-11-26): Belize City · San Pedro · Caye Caulker (Belize District) · Orange Walk (Orange Walk District) · Belmopan · San Ignacio (Cayo District) · Dangriga · Placencia (Stann Creek District) · Punta Gorda (Toledo District). Sources: the Customized mock-up's map (6), the site title (Belize City, San Ignacio, San Pedro, Orange Walk, Belmopan), the mock-up footer (+ Dangriga). Corozal District has no city on the map |
| Map | `map/belize-map.json` (geoBoundaries ADM0 + ADM1 6 districts + OSM Nominatim, 2026-11-26; Placencia set by hand to the village, Nominatim's pick was Placencia Caye) + `map/map-config.json` (its `page` block: projection, 9 cities by district, the Customized palette) |
| Map borders approved | **2026-11-26** (user: section map approved with defaults: geoBoundaries' six districts, as drawn) |
| Contact details | Email **contact@knowlesti.sg** only: the Contact Us page shows no phone, office or hours (2026-11-26) → not shown; ask before courses |
| National goal or vision | (official name + year, e.g. "UAE Vision 2031"; source URL) |
| Key sectors | (3–5) |
| Photo style (people, dress, places) | (written once at the first Stage 4; each scene comes from the mock-up's own photo) |
| Stand-in images | **84401** `2024/06/Leadership-Training-Courses-in-Belize.png` (meeting, 2000×1167) · **83583** `2024/03/Corporate-Courses-in-Belize.png` (classroom, 300×200) · **82458** `2024/02/Corporate-Lunch-Time-Lunch-and-Learn-Talks-in-Belize.png` (audience, 300×200) · **82464** `2024/02/Lunch-and-Learn-Belize-1.png` (lunch, 1152×672, has text). The 2021 course images are text banners, not photos (2026-11-26) |

## Notes for this site
- **Form 84932 "Course Enquiry (Belize)"** already exists in Forminator (published, never submitted; found 2026-11-26,
  not made by a recorded job). The courses job should check it against `shared/rules/forms.md` before using it.
- A Belize Lunch Talk Stage 0 ran earlier on 2026-11-26 (commit 1933db3: staging post 82619, form localised, not
  imported); its folder was no longer on disk when this Customized job started, so the country part was redone here.

---

---

# Customized Corporate Training
| Field | Value |
|---|---|
| Status | Stage 2 (build) next · section map approved 2026-11-26 · form imported 2026-11-26 |
| Page title (= H1) | Customized Corporate Training in Belize |
| Page slug | customized-corporate-training-in-belize |
| Page post ID | ← filled in when the agent creates the draft (Stage 2) |
| Page edit URL | https://belize.knowlesti.com/wp-admin/post.php?post=<ID>&action=edit |
| Preview URL | https://belize.knowlesti.com/?page_id=<ID>&preview=true |
| Live URL | ← filled in when the page is published (on the user's word) |
| Customized form ID | **84933** "Customized Training Enquiry (Belize)" (imported 2026-11-26 from Pakistan 84407, localised: `bz` "622 1234", subject *Customized Corporate Training Enquiry (Belize)*, From *Knowles Training Institute Belize · clyde@ssgc.group*, to contact@knowlesti.sg, email accent `#034D64`, heading "Customized Training Enquiry"; `check-form.py` OK; the re-export's sha `d2839498e7c22236` = the imported file) |
| Final images | |
| Featured image · Yoast | |

Decisions: the defaults in `products/customized-corporate/CUSTOMIZED-PAGE.md` hold unless a job command says otherwise;
note any other answer here with its date.
- 2026-11-26 (user: "Approve, use defaults"): all 8 defaults; Singapore reviews; Soft Skills tile → hub Career Skills tab;
  4 photos (IMG-04 sea backdrop behind the locations band); map borders as drawn; Lunch Talk folder left as it is.

---

---

# Lunch Talks
| Field | Value |
|---|---|
| Status | section map approved 2026-11-26 |
| Staging page title | 10 Ways To Overcome A Fear Of Networking Lunch Talk in Belize |
| Staging page URL | https://belize.knowlesti.com/10-ways-to-overcome-a-fear-of-networking-lunch-talk-in-belize/ |
| Staging post ID | **82619** (a *page*; publish, template default (not 100% Width yet), no featured image, modified 2024-03-12, 8 revisions, raw 12 682 bytes, 2026-11-26) |
| Staging edit URL | https://belize.knowlesti.com/wp-admin/post.php?post=82619&action=edit |
| Lunch Talk form ID | **84934** "Lunch Talks Enquiry in Belize" (imported 2026-11-26 from Qatar 90291, localised: `bz`, subject *New Lunch Talks Enquiry in Belize*, From *Knowles Training Institute Belize · clyde@ssgc.group*, to contact@knowlesti.sg, email in deep teal `#033648` / teal `#0A6370` / coral `#F76249` on cream; `check-form.py` OK; the re-export's sha `13b68599fd4d270f` = the imported file). Reuse it on every talk of this domain |
| Final images | |
| Brand accent colour | coral `#F35C46` (buttons, numbers; `#F76249` averaged, used in the form email) with deep teal `#033648` (hero, CTA band, footer) and teal `#0A6370` (heading accents) on cream `#F8F9F6`; the full palette is in `lunch-talks/DESIGN.md` |

Decisions: the defaults in `products/lunch-talks/LUNCH-TALK.md` hold unless a job command says otherwise; note any
other answer here with its date.
- 2026-11-26 (user: "Approve defaults"): all 11 defaults. The product folder (lost from disk after commit 1933db3) was
  re-created this day from the five mock-ups in `~/Downloads/Belize/lunch-talk`. The mock-ups show this same talk
  (Fear of Networking), so their section headings fit the topic.
- 2026-11-26 (user: "Approve, use defaults"): section map approved; its 7 open questions use their defaults (mock-up
  headings, new intro, no fees, the staging page's 10 objectives, §8 button → form until the Customized page is
  published, the 9 map places, Outfit + Inter + Caveat).

---
