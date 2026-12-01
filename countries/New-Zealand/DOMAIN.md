# Domain: New Zealand

One file for every product on https://newzealand.knowlesti.com/. **Country part** first (the same for every product),
then **one part per product**. A site fact found later goes here once, with its date.
Model: `countries/Pakistan/DOMAIN.md`.

---

# Country part

## Site facts
| Field | Value |
|---|---|
| Site URL | https://newzealand.knowlesti.com/ |
| wp-admin | https://newzealand.knowlesti.com/wp-admin/ |
| New page URL (create) | https://newzealand.knowlesti.com/wp-admin/post-new.php?post_type=page |
| Login | **WPS Hide Login 1.9.20** active: `/wp-admin/` is 404 signed out; the user signs in (2026-11-24) |
| Page builder (`shared/domains.md`) | **Avada** (old domain; the page shows theme Avada 7.17, 2026-11-24) |
| Theme · editor | **Avada 7.17 + Avada Builder 3.17** (Avada Core 5.17), classic back-end builder; no Elementor among the active plugins (2026-11-24). The text editor opens in **Visual** mode: switch to Text first (`switchEditors.go('content','html')`, then `FusionPageBuilderApp.builderToShortcodes()`), or `kti.save` refuses the paste (2026-11-24) |
| Code Block encoding | **On** (base64; checked in the saved preview of 85460, 2026-11-24) |
| WordPress | 7.1.5 (2026-11-24) |
| Full-width template name | e.g. *100% Width* |
| Page options to set | template 100% Width · title bar Hide · footer widgets/copyright No · **Show First Featured Image No** |
| Header position | **Left side header** (`side-header side-header-left`) → container queries (2026-11-24) |
| Theme fonts loaded | none from Google Fonts on the home page; the Customised page 86852 loads its own (Plus Jakarta Sans, Inter, Caveat). Load the page's own Google Fonts (2026-11-24) |
| Forms plugin | **Forminator 1.58.6** active; WPForms Lite 2.0.5.1 active too, not used by us (2026-11-24) |
| reCAPTCHA | v2 Checkbox site key and secret are both filled in Forminator (2026-11-24; values not read) |
| Other plugins | Yoast SEO 28.9 · WP Mail SMTP 4.10.4 · Wordfence 9.1.1 · Site Kit 1.192.0 · Joinchat 6.4.4 · Tawk.to 0.9.3 (2026-11-24) |
| Contact email | contact@knowlesti.sg |
| Form "From" | **Knowles Training Institute New Zealand · clyde@ssgc.group** (WP Mail SMTP, 2026-11-24) |
| Phone default | New Zealand `nz` +64 |
| Server stable? | Yes: every page and REST request answered normally on 2026-11-24, signed in and out |
| Access confirmed on | 2026-11-24 — Claude (Opus 5.5), the Claude app's built-in browser, signed in by the user (account 6, administrator) |

## URLs
| Page | URL (post ID, status) |
|---|---|
| Corporate training courses hub | https://newzealand.knowlesti.com/corporate-training-courses-in-new-zealand/ (70103, publish; 14 category tabs) |
| Customized page | https://newzealand.knowlesti.com/customised-corporate-training-in-new-zealand/ (86852, publish, 100% Width, published 2026-11-05; UK spelling slug; built outside this project; 4 Code Blocks, so `kti.edit` cannot save it: the form shortcode sits in the raw content outside them). Form **87085** "Customized Corporate Training in New Zealand" since 2026-12-01 (86974 re-imported with the linked consent line and email placeholder name@company.com, the user's reference images; the raw shortcode replaced by REST, raw sha `d94bf46523a390e6` → `73522b051ca92fa2`; the CSS comment "#86974" in Code Block 1 left; 86974 is off the page and left alone) |
| Lunch talks hub | https://newzealand.knowlesti.com/lunch-talks-in-new-zealand/ (83674, publish, 100% Width) |
| Contact · About | https://newzealand.knowlesti.com/contact-us/ · https://newzealand.knowlesti.com/about-us/ (both 200) |
| Privacy · Terms | https://newzealand.knowlesti.com/privacy-policy/ · https://newzealand.knowlesti.com/terms-conditions/ (13170) · also /accessibility/ · /cookies/ · /legal-disclaimer/ (13179) · /trademarks/ (all 200) |
| Reviews (real testimonials) | https://newzealand.knowlesti.com/knowles-training-institute-review-new-zealand/ (72688; KTI client feedback, **Singapore** clients) |
| Site logo | `/wp-content/uploads/2021/02/Knowles-Training-Institute-New-Zealand-logo.png` (200) |
| Social | LinkedIn https://www.linkedin.com/company/knowles-training-institute/ · Facebook https://www.facebook.com/KnowlesTrainingInstitute. No Instagram/YouTube link on the site → not shown |
| Footer domain link text | newzealand.knowlesti.com |

### Category pages and hub tabs
All checked 2026-11-24 (HTTP 200).
- **Category pages:** Leadership `/leadership-training-courses-in-new-zealand/` (85251) · Corporate Communication
  `/corporate-communication-training-courses-in-new-zealand/` (85491) · Interpersonal Skills
  `/interpersonal-skills-training-courses-in-new-zealand/` (85519) · Customer Service
  `/customer-service-training-courses-in-new-zealand/` (85496) · Sales `/sales-training-courses-in-new-zealand/` (85524) ·
  Personal Development `/personal-development-training-courses-in-new-zealand/` (85494) · Soft Skills
  `/soft-skills-training-courses-in-new-zealand/`. No page (404): problem-solving, teamwork, team-building.
- **Hub tabs:** Career Skills `#tab-70145e13008be377d2f` · Communication `#tab-8cc442b847d03d94cc4` · Conflict Resolution
  `#tab-973aa04b98330fb13e3` · Customer Service `#tab-71c77aff1ee6eda6508` · Facilitation/Training
  `#tab-8bf79661611f007e6f2` · Leadership & Management `#tab-95a384e9f9d52061182` · Mentoring and Coaching
  `#tab-e55f517720f36856911` · Marketing `#tab-99d188f4a21f270c10f` · Organisation Level `#tab-e49a714cf8abcef4bf2` ·
  Personal Development `#tab-f932085f08a537d2624` · Problem Solving & Decision Making `#tab-00648c0cedb1c9c94d5` · Sales
  `#tab-2e8a1b482ba5be537cb` · Strategy Tools `#tab-ef21ec17302d65ff89a` · Teamwork and Collaboration
  `#tab-2a50de5ad2da7f3d9cf`

### Footer course links
As the live Customised page 86852 (all 200, 2026-11-24): Leadership `/leadership-training-courses-in-new-zealand/` ·
Communication `/communication-skills-for-business-executives-training-course-in-new-zealand/` · Customer Service
`/customer-service-skills-training-course-in-new-zealand/` · Sales `/sales-skills-training-course-in-new-zealand/` · Time
Management `/time-management-training-course-in-new-zealand/` · Team Building `/team-building-training-course-in-new-zealand/`
· Personal Development `/personal-development-skills-training-course-in-new-zealand/` · Conflict Resolution
`/conflict-resolution-in-the-workplace-training-course-in-new-zealand/`. Others (200): Emotional Intelligence
`/emotional-intelligence-training-course-in-new-zealand/` · Strategic Thinking
`/strategic-thinking-skills-training-course-in-new-zealand/` · Change Management
`/change-management-skills-training-course-in-new-zealand/` · Critical Thinking
`/critical-thinking-skills-training-course-in-new-zealand/` · Coaching and Mentoring
`/coaching-and-mentoring-skills-training-course-in-new-zealand/`

## Country content (every product)
| Field | Value |
|---|---|
| Cities | Map pool of 15: Whangarei · Auckland · Hamilton · Tauranga · Rotorua · Gisborne · New Plymouth · Napier · Palmerston North · Wellington · Nelson · Christchurch · Queenstown · Dunedin · Invercargill (all named on the old course page 85460). The live Customised page shows 10: Auckland, Hamilton, Tauranga, Rotorua, Napier / Ahuriri, Palmerston North, Wellington, Christchurch, Queenstown, Dunedin |
| Map | `map/new-zealand-map.json` from `map/map-config.json` (2026-11-24; geoBoundaries NZ Stats 2017 + Nominatim, hits reviewed; Hamilton, Nelson and Invercargill are council-boundary centres, close to the city). `clip` leaves out the Chatham Islands (antimeridian); their region has no rings |
| Contact details | Email **contact@knowlesti.sg** · phone **+65 6714 6663** (the only number on the site, Singapore; home, About, hubs). No office location or business hours on the Contact Us page (2026-11-24) |
| National goal or vision | **Going for Growth**, the Government's economic growth plan, launched February 2025 (5 pillars: Developing Talent · Competitive Business Settings · Promoting Global Trade and Investment · Innovation, Technology and Science · Infrastructure for Growth). Source https://www.mbie.govt.nz/about/news/going-for-growth-unlocking-new-zealands-potential. User confirmed 2026-11-24 |
| Key sectors | food and primary industries · technology · construction and infrastructure · tourism and hospitality · health care (user confirmed 2026-11-24) |
| Photo style (people, dress, places) | (2026-11-24, first Stage 5) **People:** a natural mix of New Zealand professionals of different ages (Pākehā, Māori, Pacific and Asian New Zealanders), none singled out, medium shots. **Dress:** relaxed smart-business (blazers, open-neck shirts, fine knitwear, few ties); no traditional dress, tattoos or carvings as decoration. **Places:** bright modern offices and venues in Auckland, Wellington and Christchurch, pale timber, native greenery (flax, ferns), harbour water with green hills or snowy ranges through the window; clear soft daylight |
| Stand-in images | **86893** `2026/10/knowles-team-training-discussion-new-zealand.webp` (1536×1024) · **86868** `…/knowles-corporate-team-training-new-zealand-hero.webp` (1536×1024) · **86872** `…/knowles-corporate-training-new-zealand-hero-wide.webp` (1536×1024) · **86903** `…/knowles-leadership-training-new-zealand.webp` (800×1000) (2026-11-24) |

## Notes for this site
- A plain `curl` gets **HTTP 406** (bot protection); read pages in the browser (2026-11-24). Cloudflare email protection
  is on, as on Pakistan.
- **Earlier work on the course page, outside this project (looked up read-only 2026-11-24):** a separate **draft page
  86989** "21st Century Skills in the Workplace Training Course in New Zealand" (slug `course-template-21st-century-skills-draft`,
  100% Width, account 6, last saved 2026-11-05 15:52, 30+ revisions) and **Forminator form 87035** "Corporate Training
  Course Enquiry in New Zealand" (0 submissions), plus 17 images uploaded that day (86988–87041).
  The draft is a near copy of the mock-ups: 24 sections, 8 modules, 20 FAQs, mock-up form fields, prices in `$ + GST`
  (679.97 · 289.97 · 439.97 · 589.97). It is Avada containers with 26 text elements + 1 Code Block, not the 28-section
  checklist page. Page 85460 itself has **no** newer autosave or revision, so a preview there overwrites none of this work.
  **User, 2026-11-24:** work from the draft (look, code, words), rebuilt on 85460 to the checklist; 86989 and 87035 stay
  untouched.

---

---

# Corporate Training Courses
| Field | Value |
|---|---|
| Status | **Live, checked 2026-11-24** (Update 16:14, sha 159a42e07bfc2c1f, Tweaks 1 (review rounds 8–10) in; form tested by the user, email arrived) |
| Course staging page title | 21'st Century Skills In The Workplace Training Course in New Zealand (the live title has the typo; corrected = 21st Century Skills in the Workplace Training Course in New Zealand) |
| Course staging page URL | https://newzealand.knowlesti.com/21st-century-skills-in-the-workplace-training-course-in-new-zealand/ |
| Course staging post ID | **85460** (publish, template Site Width (default), no featured image, last modified 2025-04-07, REST 2026-11-24) |
| Course staging edit URL | https://newzealand.knowlesti.com/wp-admin/post.php?post=85460&action=edit |
| Course form ID | **87087** (2026-12-01, the user's reference images (all pages · forms): **87047** re-imported with the consent line "…, in line with the privacy policy." linked to the site's privacy page; course layout of Taiwan 82783: Name + Email · Phone + Number of participants · Training needs ("Tell us about the challenge…") · Consent · reCAPTCHA, **no Company** field (and its email row), email placeholder name@company.com (was .co.nz); `formVerify` = the converted export; 87047 is off the page and left alone. Before: **87047** "Course Enquiry (New Zealand)" (slug `course-enquiry-new-zealand`) = Customised form 86974 exported, localised and imported 2026-11-24 (user OK; "Change all recipients…" unticked): subject `Corporate Training Course Enquiry (New Zealand): {embed_title}`, email rows *Course Page* `{embed_title}` and *Page Link* `{embed_url}` (86974 has them hard-coded), Training needs placeholder from `products/corporate-training/rules/form-notes.md`; unchanged: phone `nz`, to contact@knowlesti.sg, from Knowles Training Institute New Zealand · clyde@ssgc.group, "Send My Enquiry". The earlier draft's form 87035 is **not** used |
| Currency | **SGD** (as page 85460 shows; user confirmed 2026-11-24) |
| Prices (Lunch Talk 1h · Half Day · Full Day · 2 Days) | Lunch Talk 60 min **SGD 889.97** per session · Half Day **SGD 389.97** · 1 Day **SGD 589.97** · 2 Days **SGD 789.97** per participant; "Discounts available for more than 2 participants" (page 85460, user confirmed 2026-11-24; the mock-up/draft prices in `$ + GST` are **not** used) |
| Top 6 course categories | Leadership `/leadership-training-courses-in-new-zealand/` · Corporate Communication `/corporate-communication-training-courses-in-new-zealand/` · Customer Service `/customer-service-training-courses-in-new-zealand/` · Sales `/sales-training-courses-in-new-zealand/` · Personal Development `/personal-development-training-courses-in-new-zealand/` · Interpersonal Skills `/interpersonal-skills-training-courses-in-new-zealand/` (all 200; default accepted by the user 2026-11-24) |
| Image library | Final, 2026-11-24 (alt text in `corporate-training/image-prompts.md` and the builder): IMG-01 = **87041** · 02 = **87053** · 03 = **87070** · 04 = **87062** · 05 = **87055** · 06 = **87054** · 07 = **87065** · 08 = **87064** · 09 = **87066** · 10 = **87063** · 11 = **87069** · course cards (not shown since review round 7: icons instead; **deleted from the Media Library, user 2026-11-24**, copies in `corporate-training/images/`; old IDs) CARD-01 Leadership **87059** · 02 Corporate Communication **87056** · 03 Customer Service **87057** · 04 Sales **87061** · 05 Personal Development **87060** · 06 Interpersonal Skills **87058**. 87041 is the image made for draft 86989, final with its whiteboard words (user, 2026-11-24). 87004 and 87036 were replaced the same day (user: low quality) and are no longer used on the page; bands 86995, 86996, 86997, 87002 and the §28 lake 87019 final too. IMG-12/13 not used |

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
| 1 | Look: this domain's course mock-ups, **through the earlier draft 86989**: its look, code and words, brought up to the 28-section checklist and rebuilt on 85460; 86989 stays untouched | 2026-11-24 (user) |
| 2 | Form: a new course copy of the Customised form **86974** (Nigeria fields), own subject; 87035 stays as it is | 2026-11-24 (user) |
| 3 | Section order: checklist order 1–28 | 2026-11-24 (user: defaults) |
| 4 | Spelling: UK ("customised / programme / organisation") | 2026-11-24 (user: defaults) |
| 5 | Footer: global KTI footer in-page, theme footer hidden | 2026-11-24 (user: defaults) |
| 6 | Photos: full library (11 + 2 optional), landmark slots may share 2–3 images, hidden on phones ≤767px | 2026-11-24 (user: defaults) |
| 7 | Agenda break times: 10:30–10:45 · 12:15–13:15 · 14:45–15:00 | 2026-11-24 (user: defaults) |
| 8 | Prices: SGD 889.97 · 389.97 · 589.97 · 789.97 (the live page's) | 2026-11-24 (user) |
| 9 | Check level before hand-off: full (5 widths) | 2026-11-24 (user: defaults) |

## Mock-ups on file
`corporate-training/templates/template-1…8.png` (copied 2026-11-24 from the user's Downloads → *Individual Corporate
Training Courses*), 24 numbered sections.

---

# Lunch Talks
| Field | Value |
|---|---|
| Status | **Live, checked 2026-11-24** (second photo set 87078–87081, sha b797966288e93a7c, Update 16:45; photos signed off by the user 2026-11-24). Before that: Live, checked 2026-11-24 · final sign-off (user) · live sha 95d446a90f7a9366 (tweak round 2: hero pills and Locations band out, Update 14:18) · enquiry form tested by the user (emails arrived) |
| Staging page title | 10 Ways To Overcome A Fear Of Networking Lunch Talk in New Zealand (the live H1 and closing paragraphs say **Israel**; corrected in our page) |
| Staging page URL | https://newzealand.knowlesti.com/10-ways-to-overcome-a-fear-of-networking-lunch-talk-in-new-zealand/ |
| Staging post ID | **83730** (a *page*; publish, template 100% Width, featured image 87079, modified 2026-11-24; before our Update: template default, last modified 2024-05-14) |
| Staging edit URL | https://newzealand.knowlesti.com/wp-admin/post.php?post=83730&action=edit |
| Lunch Talk form ID | **87086** (2026-12-01, the user's reference images (all pages · forms): **87048** re-imported with the consent line "…, in line with the privacy policy." linked to the site's privacy page; `formVerify` = the converted export; 87048 is off the page and left alone. Before: **87048** "Lunch Talks Enquiry in New Zealand" (imported 2026-11-24 from Qatar 90291, localised: `nz`, subject *New Lunch Talks Enquiry in New Zealand*, From *Knowles Training Institute New Zealand · clyde@ssgc.group*, to contact@knowlesti.sg, email in green/navy; re-export identical to the checked file, no Qatar left). Reuse it on every talk of this domain |
| Final images | hero **87079** · workplace **87078** · delivery **87080** · CTA **87081** (`2026/11/fear-of-networking-lunch-talk-new-zealand-<section>.webp`, second set, uploaded 2026-11-24; alt text set 2026-11-24). First set 87049–87052 deleted (user) |
| Brand accent colour | deep green `#0A5A51` (buttons) on navy `#0A2839` (Lunch Talk mock-ups); full palette in `lunch-talks/DESIGN.md` |

## First-page decisions (ask once, in one message, before the section map is approved)
| # | Decision | Options | Qatar's answer (for reference only) |
|---|---|---|---|
| 1 | Look | follow this domain's templates (default) · a reference URL/screenshot for any band | own templates |
| 2 | "Hybrid" delivery | yes (SOP) / no (supervisor checklist) | yes |
| 3 | Section order (U8) | … Related → FAQ → CTA → Get in touch / SOP: CTA → FAQ → form | FAQ → CTA → Get in touch |
| 4 | Get in touch (U9) | label only / full heading + intro + 3 promises | label only |
| 5 | §10 cards | Top 6 from the hub ("Top 6 Lunch Talks for New Zealand") / 6 topic-related talks | Top 6 from the hub |
| 6 | Photos on phones | all hidden ≤767px / D11 low-end only / hero ≤1279px + big photos ≤1024px | all hidden ≤767px |
| 7 | Section padding | 24px (SOP D2) / 64px | 24px |
| 8 | Supervisor-checklist fixes (design-rules) | all / none / list | none (undone) |
| 9 | Form "From" address | it@ssgc.group / clyde@ssgc.group (= the WP Mail SMTP sender) | clyde@ssgc.group |
| 10 | Missing pages (customised training, privacy) | link to … / leave out the link | both exist |

| # | This domain's answer | Date |
|---|---|---|
| 1 | own templates → `lunch-talks/DESIGN.md` (fonts as the site's newest pages: Plus Jakarta Sans + Inter + Caveat) | 2026-11-24 (user: "Approve, use defaults") |
| 2 | hybrid: yes | 2026-11-24 (user: "Approve, use defaults") |
| 3 | … Related → **CTA → FAQ** → Get in touch (as Pakistan, 2026-11-23) | 2026-11-24 (user: "Approve, use defaults") |
| 4 | full heading + intro + 3 promises | 2026-11-24 (user: "Approve, use defaults") |
| 5 | Top 6 from the hub, matched to the mock-up's six | 2026-11-24 (user: "Approve, use defaults") |
| 6 | all photos hidden ≤767px | 2026-11-24 (user: "Approve, use defaults") |
| 7 | 48px (36px on phones); was 24px | 2026-11-24 (user, review round 1: more margin between sections) |
| 8 | none | 2026-11-24 (user: "Approve, use defaults") |
| 9 | clyde@ssgc.group (= the WP Mail SMTP sender) | 2026-11-24 (user: "Approve, use defaults") |
| 10 | both exist → link to both | 2026-11-24 (user: "Approve, use defaults") |

## Mock-ups on file
`lunch-talks/templates/template-1…5.png` (copied 2026-11-24 from the user's Downloads → *Lunch Talks / Individual Lunch
Talks*). Topic shown: Active Listening (design only). The staging topic is the fear of networking.

## Notes for Lunch Talks (2026-11-24, read-only checks)
- **No Lunch Talk draft to work from** (looked up read-only 2026-11-24, at the user's request): the site's only drafts are
  86989 (course page), 85367 "Leadership Training Courses format" (2024) and 81023 "Courses Calendar" (2022); nothing
  private, pending, scheduled or in the trash, and no drafts among posts. No Lunch Talk page is in the new style (no Code
  Block or Forminator form). Autosave 84540 on 83730 is the old text, from 2024. No lunch talk item in the Avada library.
- **What can be reused as a site look:** the two newest builds, 86852 (live) and draft 86989, both use **Plus Jakarta Sans +
  Inter + Caveat**.
- **Forminator forms on the site:** 87048 ours; 86974 Customized, 87035 and 87047 are the course product's (2026-11-24). **Since 2026-12-01** the pages use 87086 (Lunch Talk), 87085 (Customized), 87087 (course); 87048, 86974 and 87047 are off the pages and left alone.
- **Related talks checked (publish, 200):** Active Listening 83746 · Assertiveness 83783 · Body Language Basics 83841 ·
  Building Rapport 83851 · Building Resilience 83871 · Change Management 83886 · Communication Strategies 83902 · Conflict
  Resolution 83907 · Creative Problem-Solving 83928 · Critical Thinking 83933 · Customer Service 83944 · Making A Great
  First Impression 84010 · Social Intelligence 84070 · Teamwork And Team Building 84084 · Time Management 84095 ·
  Empathy Skills 84120. Slugs `/<name>-lunch-talk-in-new-zealand/`.
- **Site problems to report, not ours to fix:** on the hub, *Creative Problem-Solving* links to the Crisis Management
  talk. *Overcoming the Fear of Networking* exists twice (84035, 84518) and competes with this page.
- Old fees on the page: ~~$1299.97~~ USD 679.97.
