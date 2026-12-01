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
| Page option field names | footer widgets `_fusion[footer_widgets]`, copyright `_fusion[footer_copyright]` (`default`/`yes`/`no`; `kti.options()` reports both NOT FOUND: set them to `no` by hand, 2026-11-26) |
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
| Caching | Cloudflare in front: uploads cached 186 days (`max-age=16070400`). Pages `cf-cache-status: DYNAMIC`, yet the plain URL of 82619 served a copy from before the 2026-11-30 save (no cache plugin active, so a host cache); it expired by itself about 3 minutes after the save. A query string gets the saved page at once (2026-11-30) |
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
| National goal or vision | **Horizon 2030** (*Horizon 2030: National Development Framework for Belize 2010–2030*; four pillars: democratic governance, education, economic resilience, healthy citizens and environment), carried out through the **#planBelize Medium-Term Development Strategy 2022–2026**. Sources: https://observatorioplanificacion.cepal.org/en/plans/horizon-2030-national-development-framework-belize · https://hlpf.un.org/countries/belize/voluntary-national-reviews-2024 (2026-11-26, courses Stage 0; no KTI page shows one) |
| Key sectors | Tourism · agriculture (sugar, citrus, bananas) · fisheries and aquaculture · business process outsourcing (BPO). Source: https://trade.gov/country-commercial-guides/belize-market-opportunities (2026-11-26, courses Stage 0) |
| Photo style (people, dress, places) | Lunch Talk Stage 4, 2026-11-27: bright tropical daylight in open shade, sea-teal / palm-green / cream grade; Belizeans of mixed backgrounds (Creole, Mestizo, Garifuna, Maya) in light smart-business clothes (blazers over open collars, pale-blue shirts, a white guayabera), blue lanyards with blank cards (as the mock-ups; 2026-11-30); covered seaside terraces with dark metal posts, palms and sea, bright training rooms with white tables and black mesh chairs, turquoise sea behind. The mock-ups repeat one woman (Creole, mid-thirties, curly hair, gold hoops, beige blazer): she may appear in one photo only, every other slot gets its own people (`image-prompt-rules.md`, 2026-11-30) |
| Stand-in images | **84401** `2024/06/Leadership-Training-Courses-in-Belize.png` (meeting, 2000×1167) · **83583** `2024/03/Corporate-Courses-in-Belize.png` (classroom, 300×200) · **82458** `2024/02/Corporate-Lunch-Time-Lunch-and-Learn-Talks-in-Belize.png` (audience, 300×200) · **82464** `2024/02/Lunch-and-Learn-Belize-1.png` (lunch, 1152×672, has text). The 2021 course images are text banners, not photos (2026-11-26) |

## Notes for this site
- **Form 84932 "Course Enquiry (Belize)"** already exists in Forminator (published, never submitted; found 2026-11-26,
  not made by a recorded job). Checked by the courses job 2026-11-26: not a faithful course copy, **not used**; the course
  page uses **84935**. Deleting 84932 needs the user's OK.
- A Belize Lunch Talk Stage 0 ran earlier on 2026-11-26 (commit 1933db3: staging post 82619, form localised, not
  imported); its folder was no longer on disk when this Customized job started, so the country part was redone here.

---

---

# Customized Corporate Training
| Field | Value |
|---|---|
| Status | done 2026-11-30 (live) |
| Page title (= H1) | Customized Corporate Training in Belize |
| Page slug | customized-corporate-training-in-belize |
| Page post ID | **84936** (published 2026-11-27 on the user's word; created 2026-11-26 by `kti.create`; template 100% Width; saved sha `2c4b87e890047f1c`, Stage 4 final photos 2026-11-27) |
| Page edit URL | https://belize.knowlesti.com/wp-admin/post.php?post=84936&action=edit |
| Preview URL | https://belize.knowlesti.com/?page_id=84936&preview=true |
| Live URL | https://belize.knowlesti.com/customized-corporate-training-in-belize/ (published 2026-11-27, user: "Publish it") |
| Customized form ID | **85062** (2026-12-01, the user's reference images (all pages · forms): **84933** re-imported with the consent line "…, in line with the privacy policy." linked to the site's privacy page; `formVerify` = the converted export; 84933 is off the page and left alone. Before: **84933** "Customized Training Enquiry (Belize)" (imported 2026-11-26 from Pakistan 84407, localised: `bz` "622 1234", subject *Customized Corporate Training Enquiry (Belize)*, From *Knowles Training Institute Belize · clyde@ssgc.group*, to contact@knowlesti.sg, email accent `#034D64`, heading "Customized Training Enquiry"; `check-form.py` OK; the re-export's sha `d2839498e7c22236` = the imported file) |
| Final images | 2026-11-30 (re-upload after the user's deletion): IMG-01 hero **85035** · BG-02 enquiry **85037** · IMG-02 fit **85034** · IMG-03 CTA **85036** (`customized-corporate-training-belize-*.webp`, no `-v2` names any more; src `?v=20261130`; alt text set) |
| Featured image · Yoast | **85035** (the hero, 2026-11-30); og:image = the hero |

Decisions: the defaults in `products/customized-corporate/CUSTOMIZED-PAGE.md` hold unless a job command says otherwise;
note any other answer here with its date.
- 2026-11-26 (user: "Approve, use defaults"): all 8 defaults; Singapore reviews; Soft Skills tile → hub Career Skills tab;
  4 photos (IMG-04 sea backdrop behind the locations band); map borders as drawn; Lunch Talk folder left as it is.
- 2026-11-26 (Stage 2): page options set in the editor. **Avada 7.17 field names:** footer widgets
  `_fusion[footer_widgets]`, copyright `_fusion[footer_copyright]` (button sets, `default`/`yes`/`no`; `kti.options()`
  reported both NOT FOUND, set to `no` by hand); `_fusion[_page_title_bar]` and `_fusion[show_first_featured_image]` = `no`
  by `kti.options()`. The sea backdrop (section map IMG-04) is slot **BG-01** on the page, so the checks treat it as a
  backdrop (U24).

---

---

# Lunch Talks
| Field | Value |
|---|---|
| Status | done 2026-11-30 |
| Staging page title | 10 Ways To Overcome A Fear Of Networking Lunch Talk in Belize |
| Staging page URL | https://belize.knowlesti.com/10-ways-to-overcome-a-fear-of-networking-lunch-talk-in-belize/ |
| Staging post ID | **82619** (a *page*; publish; before the job: template default, 8 revisions, raw 12 682 bytes. Stage 2, 2026-11-26: 100% Width, Code Block encoded, page column 1095px at a 1440px window) |
| Staging edit URL | https://belize.knowlesti.com/wp-admin/post.php?post=82619&action=edit |
| Lunch Talk form ID | **85063** (2026-12-01, the user's reference images (all pages · forms): **84934** re-imported with the consent line "…, in line with the privacy policy." linked to the site's privacy page; `formVerify` = the converted export; 84934 is off the page and left alone. Before: **84934** "Lunch Talks Enquiry in Belize" (imported 2026-11-26 from Qatar 90291, localised: `bz`, subject *New Lunch Talks Enquiry in Belize*, From *Knowles Training Institute Belize · clyde@ssgc.group*, to contact@knowlesti.sg, email in deep teal `#033648` / teal `#0A6370` / coral `#F76249` on cream; `check-form.py` OK; the re-export's sha `13b68599fd4d270f` = the imported file). Reuse it on every talk of this domain |
| Final images | 2026-11-30 (re-upload after the user's deletion): IMG-01 hero **85020** · IMG-02 delivery **85018** · IMG-03 CTA **85019** (`fear-of-networking-lunch-talk-belize-*.webp`, src `?v=20261130` because the names were reused; alt text set). Featured image · Yoast = **85020** |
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

---

# Corporate Training Courses
| Field | Value |
|---|---|
| Status | done 2026-11-30 |
| Course staging page title | 21'st Century Skills In The Workplace Training Course in Belize (as saved; the H1 of the rebuild drops the stray apostrophe) |
| Course staging page URL | https://belize.knowlesti.com/21st-century-skills-in-the-workplace-course-belize/ (**slug differs** from the usual `…-training-course-in-belize`: never change it) |
| Course staging post ID | **84390** (publish, modified 2024-06-11; template *Default* (`""`), not 100% Width; no Code Block (old Avada builder content, 93 KB raw, raw sha `bad9fc237c0890e7`); revisions on (3); two WPForms shortcodes 84487, 84468 in the old content; 2026-11-26). **Stage 2, 2026-11-26:** one Code Block (encoded), 100% Width, title bar / footer widgets / copyright / first featured image off, Yoast set; page column 1009px at a 1024px window; saved sha `5a565c4a9c991f17` |
| Course staging edit URL | https://belize.knowlesti.com/wp-admin/post.php?post=84390&action=edit |
| Course form ID | **85064** (2026-12-01, the user's reference images (all pages · forms): **84935** re-imported with the consent line "…, in line with the privacy policy." linked to the site's privacy page; course layout of Taiwan 82783: Name + Email · Phone + Number of participants · Training needs ("Tell us about the challenge…") · Consent · reCAPTCHA, **no Company** field (and its email row); `formVerify` = the converted export; 84935 is off the page and left alone. Before: **84935** "Course Enquiry (Belize)" (slug `course-enquiry-belize`) = the Customized form 84933 exported, localised and imported 2026-11-26 ("Change all recipients…" unticked): subject `Corporate Training Course Enquiry (Belize): {embed_title}`, email heading *Course Enquiry*, rows *Course Page* `{embed_title}` and *Page Link* `{embed_url}`, Training needs placeholder from `shared/rules/forms.md`; unchanged: phone `bz` "622 1234", to contact@knowlesti.sg, from Knowles Training Institute Belize · clyde@ssgc.group, "Send My Enquiry". `check-form.py` OK; the re-export equals the imported JSON field for field. The older form **84932** (same name, not a faithful copy: no "Send My Enquiry", no phone placeholder, no 1000-character limit) is **not** used and left as it is |
| Currency | **SGD** (as page 84390 shows; default 8, user: "Approve defaults", 2026-11-26) |
| Prices (Lunch Talk 1h · Half Day · Full Day · 2 Days) | Lunch Talk 60 min **SGD 889.97** per session · Half Day **SGD 389.97** · 1 Day **SGD 589.97** · 2 Days **SGD 789.97** per participant; "Discounts available for…" (page 84390, 2026-11-26). Not used: **USD 679.97 · 259.97 · 419.97 · 569.97** (Time Management, Customer Service, Sales, Strategic Thinking, Emotional Intelligence, Team Building pages) and **USD 1,019.96 · 389.96 · 629.96 · 854.96** (Project Management, HR, Agile PM, Digital Storytelling pages) — the same choice as India, Pakistan and New Zealand |
| Top 6 course categories | Leadership `/leadership-training-courses-in-belize/` (84099) · Communication Skills `/interpersonal-communication-skills-training-courses-workshops-in-belize/` (82470) · Customer Service `/corporate-training-courses-in-belize/#tab-71c77aff1ee6eda6508` · Sales `…#tab-2e8a1b482ba5be537cb` · Problem Solving & Decision Making `…#tab-00648c0cedb1c9c94d5` · Teamwork and Collaboration `…#tab-2a50de5ad2da7f3d9cf` (the other category pages are empty; Pakistan's pattern; 2026-11-26) |
| Image library | 2026-11-30 (new library after the user's deletion of 84983–84993): IMG-01 hero **85033** · 02 apply **85032** · 03 scenarios **85031** · 04 choose **85030** · 05 audience **85029** · 06 assess **85028** · 07 local **85027** · 08 formats **85026** · 09 resources **85025** · 10 evidence **85024** · 11 CTA **85023** (`course-belize-img-<nn>-<slot>.webp`; src `?v=20261130`; alt text set; featured = 85033). IMG-12/13 not used. Reuse them on every course page of this domain |

Decisions: the defaults in `products/corporate-training/COURSE-PAGE.md` hold unless a job command says otherwise; note
any other answer here with its date.
- 2026-11-26 (user: "Approve defaults"): all 8 defaults; prices = page 84390's SGD set; form = a new course copy of
  84933 (84935); contact panel (§28) shows the email only, as the Contact Us page has no phone, office or hours.
- 2026-11-26 (user: "Approve, use defaults"): section map approved with its 12 defaults (map = the country's 9 cities,
  §15/§17 banners → the form until the Customized page is published, Figtree + Inter + Caveat, reviews Mitsubishi
  Elevator · Alexandra Hospital · Nanyang Polytechnic, form 84932 left as it is). Courses Tweaks 1 (2026-11-26): Mitsubishi
  Elevator → Singapore University of Social Sciences (`2023/05/sussss.png`, 297×166; the Mitsubishi logo is 104×48).
- 2026-11-26 (Stage 2): built and saved live with stand-ins 84401 · 83583 · 82458 rotated over IMG-01…11. The WordPress
  post title stays *21'st Century Skills In The Workplace…* (as saved); the H1, Yoast title and breadcrumb title are
  *21st Century Skills in the Workplace Training Course in Belize*. Footer widgets / copyright set by hand as on the
  Customized page (`_fusion[footer_widgets]`, `_fusion[footer_copyright]`).
