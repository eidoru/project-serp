# Domain: Pakistan

One file for every product on https://pakistan.knowlesti.com/. **Country part** first (the same for every product),
then **one part per product**. Merged 2026-11-21 from the three product files (Lunch Talks 2026-11-20, Customized
2026-11-19, Corporate Training Courses 2026-11-20); where they differed, the newest dated value is kept.
A site fact found later goes here once, with its date.

---

# Country part

## Site facts
| Field | Value |
|---|---|
| Site URL | https://pakistan.knowlesti.com/ |
| wp-admin | https://pakistan.knowlesti.com/wp-admin/ |
| New page URL (create) | https://pakistan.knowlesti.com/wp-admin/post-new.php?post_type=page |
| Login | **WPS Hide Login 1.9.20** active: `/wp-admin/` works while signed in; the user signs in if the session ends (rechecked 2026-11-20: already signed in in the built-in browser) |
| Page builder (`shared/domains.md`) | **Avada** (old domain; user, 2026-11-21) |
| Theme · editor | **Avada 7.17 + Avada Builder 3.17** (was 7.16.4 / 3.16.4 on 2026-11-19), classic back-end builder. Elementor 4.4.1 active but not used. Paste via Avada **Code Block** (`shared/tools/kti-browser.js`) (rechecked 2026-11-20) |
| Code Block encoding | **On** (base64; `kti.current()` decodes it) (2026-11-20) |
| WordPress | (not recorded yet) |
| Full-width template name | *100% Width* (`100-width.php`; in the template list beside Site Width, Blank Page, Contact, Elementor Canvas/Full Width, Side Navigation, Theme) (rechecked 2026-11-20) |
| Page options to set | template 100% Width · title bar Hide (`_fusion[_page_title_bar]`) · footer widgets/copyright No · **Show First Featured Image No** (`_fusion[show_first_featured_image]`) |
| Header position | **Left side header** (`side-header side-header-left`) → container queries (rechecked 2026-11-20) |
| Theme fonts loaded | depends on the page: Google Sans Text 400/500 + Google Sans Display 400/500/700 on the Lunch Talk staging post 81992 and the Customized page; **Raleway** only on the old course page 83811. Either way, load the page's own Google Fonts (rechecked 2026-11-20) |
| Forms plugin | **Forminator 1.58.6** active (installed by the user 2026-11-19). WPForms Lite 2.0.5.1 also active (the Contact Us page uses WPForms 83871; the old staging content used WPForms 84271), not used by us (rechecked 2026-11-20) |
| reCAPTCHA | v2 Checkbox keys set by the user 2026-11-19 (Forminator → Settings → CAPTCHA); every form uses them |
| Other plugins | Yoast SEO 28.9 · WP Mail SMTP 4.10.4 · Wordfence · Redirection · Site Kit · Joinchat · Tawk.to (2026-11-19) |
| Contact email | contact@knowlesti.sg |
| Form "From" | **Knowles Training Institute Pakistan · clyde@ssgc.group**, both forced, mailer SMTP (WP Mail SMTP 4.10.4, rechecked 2026-11-20) |
| Phone default | Pakistan `pk` +92 (placeholder "300 1234567") |
| Server stable? | Yes: every REST and page request answered 200 on 2026-11-20 |
| Access confirmed on | 2026-11-20 — Claude (Opus 5.5), the Claude app's built-in browser, the user already signed in |

## URLs
| Page | URL (post ID, status) |
|---|---|
| Corporate training courses hub | https://pakistan.knowlesti.com/corporate-training-courses-in-pakistan/ (70103, publish; 14 category tabs) |
| Customized page | https://pakistan.knowlesti.com/customized-corporate-training-in-pakistan/ (84403, publish) |
| Lunch talks hub | https://pakistan.knowlesti.com/lunch-talks-in-pakistan/ (81879, publish, 100% Width) |
| Contact · About | https://pakistan.knowlesti.com/contact-us/ (13301) · https://pakistan.knowlesti.com/about-us/ (13340) |
| Privacy · Terms | https://pakistan.knowlesti.com/privacy-policy/ (3) · https://pakistan.knowlesti.com/terms-conditions/ (13171) |
| Reviews (real testimonials) | https://pakistan.knowlesti.com/knowles-training-institute-reviews-pakistan/ (72688; KTI client feedback, mostly **Singapore** clients) |
| Brochure | https://pakistan.knowlesti.com/download-2021-brochure/ (used for "Download full course catalogue") |
| Site logo | `/wp-content/uploads/2021/02/Knowles-Training-Institute-Pakistan-logo.png` (200×200, HTTP 200) |
| Social | LinkedIn https://www.linkedin.com/company/knowles-training-institute/ · Facebook https://www.facebook.com/KnowlesTrainingInstitute (the site links LinkedIn as `…/mycompany/`, an admin view: use the plain URL). No Instagram/YouTube → not shown |
| Footer domain link text | pakistan.knowlesti.com |

All rechecked 2026-11-20 (all `publish`).

### Category pages and hub tabs
- **Category pages that exist:** Leadership `/leadership-training-courses-in-pakistan/` (83376) · Communication Skills
  `/communication-skills-training-courses-workshops-in-pakistan/` (81932) · Interpersonal Communication
  `/interpersonal-communication-skills-training-courses-workshops-in-pakistan/` (81905). No category page for sales,
  customer service, soft skills, personal development, problem solving, teamwork or conflict resolution.
- **Hub tabs** (on the hub URL; Avada opens the tab from the hash, tested): Leadership & Management
  `#tab-95a384e9f9d52061182` · Communication Skills `#tab-8cc442b847d03d94cc4` · Customer Service `#tab-71c77aff1ee6eda6508` ·
  Sales `#tab-2e8a1b482ba5be537cb` · Problem Solving & Decision Making `#tab-00648c0cedb1c9c94d5` · Teamwork and
  Collaboration `#tab-2a50de5ad2da7f3d9cf` · Personal Development `#tab-f932085f08a537d2624` · Conflict Resolution and
  Mediation `#tab-973aa04b98330fb13e3` · Career Skills `#tab-70145e13008be377d2f` · Facilitation/Training
  `#tab-8bf79661611f007e6f2` · Mentoring and Coaching `#tab-e55f517720f36856911` · Marketing `#tab-99d188f4a21f270c10f` ·
  Organisation Level `#tab-e49a714cf8abcef4bf2` · Strategy Tools `#tab-ef21ec17302d65ff89a` (rechecked 2026-11-20)

### Footer course links (checked 2026-11-19, all exist; all `publish` on REST 2026-11-20)
| Popular Training Courses | URL path | Professional Development Courses | URL path |
|---|---|---|---|
| Leadership Training | /leadership-training-courses-in-pakistan/ | Emotional Intelligence Training | /emotional-intelligence-training-course-in-pakistan/ |
| Communication Skills Training | /interpersonal-communication-skills-training-courses-workshops-in-pakistan/ | Strategic Thinking Training | /strategic-thinking-skills-training-course-in-pakistan/ |
| Time Management Training | /time-management-training-course-in-pakistan/ | Change Management Training | /change-management-and-leadership-training-course-in-pakistan/ |
| Sales Training | /sales-skills-training-course-in-pakistan/ | Conflict Resolution Training | /conflict-resolution-for-leaders-training-course-in-pakistan/ |
| Customer Service Training | /customer-service-skills-training-course-in-pakistan/ | Team Building Training | /team-building-training-course-in-pakistan/ |
| Project Management Training | /project-management-skills-training-course-pakistan/ | Coaching and Mentoring Training | /coaching-and-mentoring-skills-training-course-in-pakistan/ |

Other course pages used in topic cards: HR `/human-resource-management-training-course-in-pakistan/` · Compliance
`/compliance-skills-training-courses-workshops-in-pakistan/` · Strategy `/strategic-thinking-skills-training-course-in-pakistan/`.

## Country content (every product)
| Field | Value |
|---|---|
| Cities | Karachi · Lahore · Islamabad · Faisalabad · Multan · Peshawar · Quetta (the mock-ups' footer list); the site title also names Rawalpindi and Gujranwala. The map (`map/pakistan-map.json`) holds **11**: these 7 + Rawalpindi, Gujranwala, Sialkot, Hyderabad. **One map since 2026-11-26** (user: Pakistan's pages use the Pakistan Customized page's map; **Pakistan only**, not a rule for other countries): Customized 7 · Courses 7 (Tweaks 1, 2026-11-26) · Lunch Talks 7 (Tweaks 1, 2026-11-26). Before: Lunch Talks 10 (+ Rawalpindi, Gujranwala, Hyderabad), courses 10 (+ Rawalpindi, Sialkot, Hyderabad; user, section map Q2, 2026-11-20) |
| Map | `map/pakistan-map.json` (geoBoundaries ADM0 + ADM1 + OSM Nominatim, 2026-11-19; merged 2026-11-21) + `map/map-config.json` (its `page` block = the Customized page's map, projection, 7 cities and look in `page.style`, 2026-11-26). **Gujranwala** was placed by hand, not Nominatim-checked |
| Contact details | Email **contact@knowlesti.sg** · phone **+65 6714 6663** (the only number on the site, Singapore). No office location or business hours on the site → **not shown** (user, 2026-11-20; never invent them) |
| National goal or vision | **Uraan Pakistan**, the National Economic Transformation Plan 2024–29 (5Es: Exports · E-Pakistan · Environment and Climate Change · Energy and Infrastructure · Equity, Ethics and Empowerment), launched 31 Dec 2024. Source https://www.dawn.com/news/1882254 (official site uraanpakistan.pk). User confirmed 2026-11-20 |
| Key sectors | IT and digital services · textiles and export manufacturing · banking and financial services · energy · agriculture and food processing (user confirmed 2026-11-20) |
| Photo style (people, dress, places) | *To write at the next photo stage (Stage 4), from the three `image-prompts.md` files.* Product prompts then add only colours and mood |
| Stand-in images | **83823** `2024/06/Leadership-Training-Courses-in-Pakistan.png` (meeting, 2000×1167) · **82865** (team at laptop, 300×200) · **81898** `2024/02/Lunch-and-Learn-Pakistan-1.png` (lunch & learn, 1152×672, has text). The library has few other people photos |

## Notes for this site
- **Cloudflare email protection is on** (2026-11-19): `mailto:` links are served as `/cdn-cgi/l/email-protection#…`
  and decoded by Cloudflare's script. Normal; `kti.check()` decode them. Don't "fix" it.
- A plain `curl` of a page gets **HTTP 406** (bot protection, 2026-11-20); the public REST API answers. Check pages in
  the browser.
- Media REST (`/wp/v2/media`) lists nothing without the `X-WP-Nonce` header (`admin-ajax.php?action=rest-nonce`).
- Review logos: the reviews page links them with a doubled host (`/pakistan.knowlesti.com/wp-content/...`, broken); the
  files themselves load from `/wp-content/uploads/2023/05/…` (Singapore-Police-Force-150x150-1.png,
  Singapore-Institute-of-Management-Group-Limited-200x96-1.png, Global-PSA-Singapore.png).

---

# Lunch Talks

| Field | Value |
|---|---|
| Status | **Live, checked 2026-11-20**; last Update 2026-11-26 (Tweaks 2 follow-up, sha `c91b30e603aa8c78`) |
| Staging page title | 10 Ways To Overcome A Fear Of Networking Lunch Talk in Pakistan |
| Staging page URL | https://pakistan.knowlesti.com/10-ways-to-overcome-a-fear-of-networking-lunch-talk-in-pakistan/ |
| Staging post ID | **81992** |
| Staging edit URL | https://pakistan.knowlesti.com/wp-admin/post.php?post=81992&action=edit |
| Lunch Talk form ID | **84465** (2026-12-01, the user's reference images (all pages · forms): **84427** re-imported with the consent line "…, in line with the privacy policy." linked to the site's privacy page; `formVerify` = the converted export; 84427 is off the page and left alone. Before: **84427** "Lunch Talks Enquiry in Pakistan" (imported 2026-11-20 from Qatar 90291, localised: `pk`, subject *New Lunch Talks Enquiry in Pakistan*, From *Knowles Training Institute Pakistan · clyde@ssgc.group*, to contact@knowlesti.sg, email in orange/navy; re-export checked, no Qatar left) |
| Final images | 84432 (hero) · 84433 · 84431 · 84430; featured = 84432 (2026-11-20) |
| Brand accent colour | orange `#D2612E` (Lunch Talk mock-ups); the full palette is in `lunch-talks/DESIGN.md` |

## First-page decisions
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
| 1 | own templates → `lunch-talks/DESIGN.md` | 2026-11-20 |
| 2 | hybrid: yes (template shows it) | 2026-11-20 |
| 3 | … Related → FAQ → CTA → Get in touch (template order, U8) | 2026-11-20 |
| 4 | **full** heading + intro + 3 promises (as the template shows), not label-only (differs from Qatar) | 2026-11-20 |
| 5 | Top 6 from the hub: the six the template shows; talk URLs not checked → cards link to the hub for now | 2026-11-20 |
| 6 | all photos hidden ≤767px | 2026-11-20 |
| 7 | 24px section padding | 2026-11-20 |
| 8 | supervisor-checklist fixes: none | 2026-11-20 |
| 9 | clyde@ssgc.group (= WP Mail SMTP sender on Pakistan) | 2026-11-20 |
| 10 | customised + privacy pages both exist | 2026-11-20 |

**Confirmed by the user, 2026-11-20 ("Keep all 10").** Spelling: UK (as the templates).

## Notes
- **Offline stage run, 2026-11-20:** its `build-page.py` and page copy were not on disk when the online job started, so
  the job restarted at Stage 1 (the reason the project is now in git).
- The user's first Update on 2026-11-20 did not save the post; the second did. After any Update, check REST `modified`
  and the Code Block sha (`shared/rules/wordpress-rules.md`).

---

# Customized Corporate Training

| Field | Value |
|---|---|
| Status | done 2026-11-20 · **Live** (published by the user 2026-11-19 16:29; last Update 2026-11-20 15:50, REST sha `c9f98d857d11cfce` = `customized-corporate/page-copy.html`). Since 2026-11-26 every change is saved straight to the page by the agent (`shared/PIPELINE.md` → Saving) |
| Page title (= H1) | Customized Corporate Training in Pakistan |
| Page slug | customized-corporate-training-in-pakistan |
| Page post ID | **84403** (created 2026-11-19) |
| Page edit URL | https://pakistan.knowlesti.com/wp-admin/post.php?post=84403&action=edit |
| Preview URL | https://pakistan.knowlesti.com/?page_id=84403&preview=true |
| Live URL | https://pakistan.knowlesti.com/customized-corporate-training-in-pakistan/ |
| Customized form ID | **84464** (2026-12-01, the user's reference images (all pages · forms): **84407** re-imported with the consent line "…, in line with the privacy policy." linked to the site's privacy page; `formVerify` = the converted export; 84407 is off the page and left alone. Before: **84407** "Customized Training Enquiry (Pakistan)" = Nigeria form 8531 localised (2026-11-19): phone `pk`, to contact@knowlesti.sg, subject "Customized Corporate Training Enquiry (Pakistan)", from Knowles Training Institute Pakistan · clyde@ssgc.group, button "Send My Enquiry". Form 84405 (template-field version) was **deleted** at the user's request, 2026-11-19 |
| Final images | hero **84453** (`…-hero.webp`, 1600×1600, v2 with a readable whiteboard; uploaded by the user 2026-11-21, replacing the PNG 84423, which the user deleted, as earlier 84417) · fit **84416** · CTA **84415** · enquiry **84435** (`customized-corporate-training-pakistan-*.webp`) |
| Featured image · Yoast | featured = hero **84453** (live with the user's Update, 2026-11-21) · SEO title = H1 · keyphrase "customized corporate training in Pakistan" · meta description 137 chars · FB/X image = hero |
| Hero exception | the hero has readable whiteboard text, against the no-text rule (user, 2026-11-21: kept, this page only; new countries follow `shared/rules/image-prompt-rules.md`). The format part is resolved: the 2 MB PNG was replaced by a 1600×1600 `.webp` (84453), 2026-11-21 |

## First-page decisions (recorded after the fact, 2026-11-19)
1 checklist · 2 Nigeria form (84407) · 3 global footer · 4 Pakistan reviews page (Singapore clients) · 5 **US** spelling ·
6 three photos, hidden ≤767px · 7 Nigeria-style panel with template copy · 8 clyde@ssgc.group · 9 full checks.

## Mock-ups on file
`customized-corporate/templates/template-1–4.png` (design **and** content):
1. Hero + benefit strip · Start with what you see at work · Enquiry + form
2. Our approach (3 ways) · What we can fit to your team · Learning journey (4 steps)
3. Training topics (8) · Training across Pakistan (map) · What our clients say
4. FAQ · Closing CTA · Footer

---

# Corporate Training Courses

| Field | Value |
|---|---|
| Status | done 2026-11-21 · **Live** (template 100% Width, featured image 84445); last Update 2026-11-26 (Tweaks 1 + follow-up, sha `25e6201684ce33b8`) |
| Course staging page title | 21st Century Skills in the Workplace Training Course in Pakistan (the old title has a typo: "21'st Century Skills In The Workplace…"; corrected in the editor, saved with the user's Update) |
| Course staging page URL | https://pakistan.knowlesti.com/21st-century-skills-in-the-workplace-training-course-in-pakistan/ |
| Course staging post ID | **83811** (old content: 15 Avada containers, 0 Code Blocks, template Site Width, last modified 2025-04-07; backup in commit 691afca) |
| Course staging edit URL | https://pakistan.knowlesti.com/wp-admin/post.php?post=83811&action=edit |
| Course form ID | **84466** (2026-12-01, the user's reference images (all pages · forms): **84425** re-imported with the consent line "…, in line with the privacy policy." linked to the site's privacy page; course layout of Taiwan 82783: Name + Email · Phone + Number of participants · Training needs ("Tell us about the challenge…") · Consent · reCAPTCHA, **no Company** field (and its email row); `formVerify` = the converted export; 84425 is off the page and left alone. Before: **84425** "Course Enquiry (Pakistan)" (slug `course-enquiry-pakistan`) = Customized form 84407 exported and localised, imported 2026-11-20 ("Change all recipients…" unticked; decision 2): subject `Corporate Training Course Enquiry (Pakistan): {embed_title}`, email heading "Corporate Training Course Enquiry", Training needs placeholder from `products/corporate-training/rules/form-notes.md`; unchanged: phone `pk`, to contact@knowlesti.sg, from Knowles Training Institute Pakistan · clyde@ssgc.group, reCAPTCHA v2, "Send My Enquiry", colour *theme* (the page CSS sets it). `{embed_title}`: confirm in the first test enquiry (the user tests it) |
| Currency | **SGD** (as the old page 83811 shows; user confirmed, decision 8, 2026-11-20) |
| Prices (Lunch Talk 1h · Half Day · Full Day · 2 Days) | Lunch Talk 60 min **SGD 889.97** per session · Half Day **SGD 389.97** · 1 Day **SGD 589.97** · 2 Days **SGD 789.97** per participant (from page 83811; user confirmed 2026-11-20); "Discounts available for…" (group discount, wording in the old page) |
| Top 6 course categories | Leadership `/leadership-training-courses-in-pakistan/` · Communication Skills `/communication-skills-training-courses-workshops-in-pakistan/` · Customer Service `/corporate-training-courses-in-pakistan/#tab-71c77aff1ee6eda6508` · Sales `…#tab-2e8a1b482ba5be537cb` · Problem Solving & Decision Making `…#tab-00648c0cedb1c9c94d5` · Teamwork and Collaboration `…#tab-2a50de5ad2da7f3d9cf` (user confirmed 2026-11-20) |
| Image library | uploaded 2026-11-20 (user), prompts `corporate-training/image-prompts.md`, files `corporate-training/images/`: IMG-01 hero **84445** · IMG-02 apply **84438** · IMG-03 scenarios **84448** · IMG-04 choose **84441** · IMG-05 audience **84440** · IMG-06 assess **84439** · IMG-07 local **84446** · IMG-08 formats **84444** · IMG-09 resources **84447** · IMG-10 evidence **84443** · IMG-11 CTA **84442** (all `course-pakistan-<slot>.webp`, exact prompt sizes; IMG-12/13 not used). Alt text = `image-prompts.md`, in `build-page.py` → `LIB`. Media Library alt text set 2026-11-20 on all 11 (user OK) |

## First-page decisions
| # | Decision | Options (default first) | Notes |
|---|---|---|---|
| 1 | Look | follow this domain's course templates (`DESIGN.md`) / a reference URL | |
| 2 | Form | a course copy of the domain's Customized form (own subject) / the Customized form ID itself | user, 2026-11-20: the Nigeria form either way |
| 3 | Section order | checklist order 1–28 / the template's order | the Pakistan templates differ from the checklist |
| 4 | Spelling | the domain's: UK "customised / programme / organisation" or US | Pakistan CTC templates: UK |
| 5 | Footer | global KTI footer in-page, theme footer hidden / the template's footer bar / the theme footer | |
| 6 | Photos | full library (11 + 2 optional), landmark slots may share 2–3 images / fewer (sections without photo) · hidden on phones ≤767px | |
| 7 | Agenda break times | UAE: 10:30–10:45 · 12:15–13:15 · 14:45–15:00 / the template's | fixed on every course page |
| 8 | Prices | the figures above (confirm them) | never from a template |
| 9 | Test enquiry | the user tests the form themself (2026-11-21) | was "first course page only" |
| 10 | Check level before hand-off | full (5 widths) / quick (1 width) | |

| # | This domain's answer | Date |
|---|---|---|
| 1 | Look: follow this domain's course templates (`DESIGN.md`) | 2026-11-20 (user: defaults) |
| 2 | Form: a course copy of the Customized form 84407, subject `Corporate Training Course Enquiry (Pakistan): {embed_title}` | 2026-11-20 (user: defaults) |
| 3 | Section order: checklist order 1–28 | 2026-11-20 (user: defaults) |
| 4 | Spelling: UK ("customised / programme / organisation"), as the templates | 2026-11-20 (user: defaults) |
| 5 | Footer: global KTI footer in-page, theme footer hidden | 2026-11-20 (user: defaults) |
| 6 | Photos: full library (11 + 2 optional), landmark slots may share 2–3 images, hidden on phones ≤767px | 2026-11-20 (user: defaults) |
| 7 | Agenda break times: 10:30–10:45 · 12:15–13:15 · 14:45–15:00 (UAE) | 2026-11-20 (user: defaults) |
| 8 | Prices: SGD 889.97 · 389.97 · 589.97 · 789.97 | 2026-11-20 (user: defaults) |
| 9 | Test enquiry: the user tests it themself | 2026-11-21 (user) |
| 10 | Check level before hand-off: full (5 widths) | 2026-11-20 (user: defaults) |

## Mock-ups on file
`corporate-training/templates/template-1…8.png` (1024×1536 each, design **and** copy), 24 numbered sections:
1. Hero · Course at a glance (8 fact cards + 3 buttons) · About the course (skills mind map, 8 skills)
2. Course fit (strong fit / consider another course) · Real impact (6 before → after pairs) · Learning outcomes (8)
3. Learning journey (Day 1 / Day 2, 4 steps each) · Course modules (**8**) · Learning experience (5 steps + 8 methods, photo)
4. Skills in practice (8 situations) · Audience and teams (8 roles + class size 1–25) · Getting started (4 prerequisites)
5. Course agenda (two timetables) · Flexible by design (format · adapt · facilitator matching) · Resources (8 + "No PowerPoint")
6. Formats and pricing (4 cards + group discount bar) · Testimonials (3) · Why organisations choose us (6)
7. FAQ (**20**) · Related courses (6 cards) · Locations (map, 10 pins, 5 region cards)
8. How it works (5 steps) · Take the next step (CTA with photo) · Get in touch (form + 3 promises) · slim footer bar

What the first look found (2026-11-20): the big headline "Build a Workforce Ready for What Comes Next" sits above the
course title (the course title must be the only H1); 8 modules → 10; 20 FAQs → 10; invented testimonials and
implausible $ prices (use the real reviews and the prices above); motifs: deep green + gold, Faisal Mosque /
Minar-e-Pakistan line drawings, handwritten taglines, vertical letter-spaced side labels.
