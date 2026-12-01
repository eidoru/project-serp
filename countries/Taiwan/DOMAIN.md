# Domain: Taiwan

One file for every product on https://taiwan.knowlesti.com/. **Country part** first (the same for every product),
then **one part per product**. A site fact found later goes here once, with its date.
Model: `countries/Pakistan/DOMAIN.md`.

---

# Country part

## Site facts
| Field | Value |
|---|---|
| Site URL | https://taiwan.knowlesti.com/ |
| wp-admin | https://taiwan.knowlesti.com/wp-admin/ |
| New page URL (create) | https://taiwan.knowlesti.com/wp-admin/post-new.php?post_type=page |
| Login | hidden custom login (WPS Hide Login 1.9.20): /wp-admin/ is a 404 signed out; the user signs in |
| Page builder (`shared/domains.md`) | Avada (old domain; Taiwan is not in either list of domains.md, wp-admin shows Avada Builder 3.17) · 2026-12-01 |
| Theme · editor | Avada 7.17 + Avada Builder 3.17 (classic editor), Avada Core 5.17 · 2026-12-01 |
| Code Block encoding | On (base64): the course page 82163 is one base64 `[fusion_code]` block · 2026-12-01 |
| Page option field names | `kti.options()` finds no `display_footer` / `display_copyright` here: this Avada uses **`_fusion[footer_widgets]`** and **`_fusion[footer_copyright]`** (hidden inputs: default · yes · no), set to `no` by hand on 82720 (2026-12-01) |
| Revisions | on (82163 had 10 on 2026-12-01) |
| WordPress | 7.1.5 · 2026-12-01 |
| Full-width template name | *100% Width* (`100-width.php`, already set on 82163) |
| Page options to set | template 100% Width · title bar Hide · footer widgets/copyright No · **Show First Featured Image No** |
| Header position | **left side header** (`side-header-left`): container queries · 2026-12-01 |
| Theme fonts loaded | Noto Sans, Source Serif 4 (theme) · the course page also loads Inter · 2026-12-01 |
| Forms plugin | Forminator 1.58.6 (active) · WPForms Lite 2.0.5.2 also active (the Contact Us page uses WPForms 82233: never ours) · 2026-12-01 |
| reCAPTCHA | v2 Checkbox key set (Forminator → Settings → CAPTCHA) · 2026-12-01 |
| Other plugins | Yoast SEO 28.9 · WP Mail SMTP 4.10.5 · WPS Hide Login 1.9.20 · Site Kit by Google 1.193.0 |
| Contact email | contact@knowlesti.sg |
| Form "From" | Knowles Training Institute Taiwan · clyde@ssgc.group (= the WP Mail SMTP sender, 2026-12-01) |
| Phone default | tw +886 |
| Server stable? | yes: 20 URLs, 0 errors (2026-12-01) |
| Access confirmed on | 2026-12-01 — by Claude (Opus 5.5) in the built-in browser pane; the user signed in |

## URLs
| Page | URL (post ID, status) |
|---|---|
| Corporate training courses hub | https://taiwan.knowlesti.com/corporate-training-courses-in-taiwan/ (70103, publish) |
| Customized page | https://taiwan.knowlesti.com/customized-corporate-training-in-taiwan/ (**82690**, publish; form 82683, built outside this project; last modified 2026-11-27) |
| Lunch talks hub | https://taiwan.knowlesti.com/lunch-talks-in-taiwan/ (79982, publish) |
| Contact · About | https://taiwan.knowlesti.com/contact-us/ (email only, WPForms) · https://taiwan.knowlesti.com/about-us/ |
| Privacy · Terms | https://taiwan.knowlesti.com/privacy-policy/ · https://taiwan.knowlesti.com/terms-conditions/ (the course page links knowlesti.sg/privacy-policy/ under its form) |
| Reviews (real testimonials) | https://taiwan.knowlesti.com/knowles-training-institute-reviews-taiwan/ (KTI clients, mostly Singapore companies) |
| Site logo | https://taiwan.knowlesti.com/wp-content/uploads/2022/09/Knowles-Training-Institute-Logo.png |
| Social | LinkedIn https://www.linkedin.com/company/knowles-training-institute · Facebook https://www.facebook.com/KnowlesTrainingInstitute |
| Footer domain link text | taiwan.knowlesti.com |

### Category pages and hub tabs
(real category pages; hub `#tab-…` hashes where there is none) · read from the hub 70103 on 2026-12-01 (Course Page · 2 Build)
- **Category pages with content:** only Interpersonal Communication Skills and Leadership (the other 45 are empty: never link).
- **Hub tabs** (the same hashes as Belize / Pakistan, except Customer Service): Career Skills `#tab-70145e13008be377d2f` ·
  Communication Skills `#tab-8cc442b847d03d94cc4` · Conflict Resolution and Mediation `#tab-973aa04b98330fb13e3` ·
  Customer Service `#tab-271a2e5fbc6402f5e46` · Facilitation, Teaching, Training `#tab-8bf79661611f007e6f2` ·
  Leadership & Management `#tab-95a384e9f9d52061182` · Mentoring and Coaching `#tab-e55f517720f36856911` ·
  Marketing `#tab-99d188f4a21f270c10f` · Organisation Level `#tab-e49a714cf8abcef4bf2` · Personal Development
  `#tab-f932085f08a537d2624` · Problem Solving & Decision Making `#tab-00648c0cedb1c9c94d5` · Sales
  `#tab-2e8a1b482ba5be537cb` · Strategy Tools `#tab-ef21ec17302d65ff89a` · Teamwork and Collaboration `#tab-2a50de5ad2da7f3d9cf`

### Footer course links
(look up on the site; `shared/rules/footer.md`)

## Country content (every product)
| Field | Value |
|---|---|
| Cities | 17 locations in 5 regions (the live course page, 2026-12-01): **Northern** Taipei, New Taipei, Keelung, Taoyuan, Hsinchu, Yilan · **Central** Taichung, Changhua, Miaoli, Nantou · **Southern** Chiayi, Tainan, Kaohsiung, Pingtung · **Eastern** Hualien, Taitung · **Outlying islands** Magong (Penghu). Site title: Taipei, Kaohsiung, Taichung, Tainan, Banqiao |
| Map | `map/taiwan-map.json` (geoBoundaries TWN, clipped to the main island + Penghu) + the `page` block of `map/map-config.json`: **floating, no card, one pastel per region** (user, 2026-12-01: "redraw the map. It should be transparent and floating. Apply this for the other Taiwan pages"), 17 places in 5 regions; preview `map/taiwan-map-preview.png`. Every Taiwan product draws this map (the live Lunch Talk and Customized pages still show their own until their jobs swap it) |
| Map borders approved | 2026-12-01 (user: redraw floating; "make the labels look bigger, just a tad bit" → 17 px) |
| Contact details | from the live course page §28 (2026-12-01): office 60 Paya Lebar Road, #07-54, Singapore 409051 (a virtual office: meetings online or at your premises) · phone +65 6714 6663 · contact@knowlesti.sg · Monday to Friday, 8:30am to 5:30pm Singapore Time (SGT, UTC+8). The Contact Us page shows only the email |
| National goal or vision | none: the user, 2026-12-01: "No need to add national goals. In the templates, there are not national goals either. So skip it." (§3 has no named goal) |
| Key sectors | semiconductors and electronics · advanced manufacturing · financial services · technology · retail · public sector (the live course page, 2026-12-01) |
| Photo style (people, dress, places) | (written once at the first Stage 4; each scene comes from the mock-up's own photo) |
| Stand-in images | the 11 live photos are kept (user, 2026-12-01: "The 11 live photos are to be kept. If there are any changes to the design, depending on my decision, we will use new photos whenever necessary"): hero 82695 · team-meeting 82696 · team-solving-problem 82697 · region-taipei 82686 · team-leader 82698 · assessment 82699 · region-tainan 82700 · session 82701 · resources 82702 · region-kaohsiung 82685 · taipei-101-dusk 82688 · region-taichung 82703 (course page IMG-12 on the contact card since Tweaks 2, 2026-12-01) |

## Notes for this site
- **Lazy loading (Avada, site-wide), 2026-12-01:** for logged-out visitors every `<img>` is served with a placeholder `src="data:image/svg+xml…"` and the real file in `data-orig-src` (class `lazyload`), loaded by script when it scrolls into view, the hero included. So `kti.check` logged out counts `images: 0` and reports `ogIsHero: false` (it cannot read the hero's `src`), while the photos do load (checked in a logged-out frame, Customized 82690). Signed in (previews) the `src` is normal

---

---

# Corporate Training Courses
| Field | Value |
|---|---|
| Status | signed off 2026-12-01 |
| Special run (user, 2026-12-01) | "Build on the existing web page; the design will be improved upon. Follow the same stages." + the mock-ups (`~/Downloads/Taiwan/corporate-training/`, 8 templates → `templates/`). The live page 82163 (already rebuilt 2026-11-30 outside this project, `.tw3`, all 28 sections) gives the words, facts, photos and map; the mock-ups give the improved look. Stage 2 keeps every fact and photo |
| Course staging page title | 21st Century Skills in the Workplace Training Course in Taiwan |
| Course staging page URL | https://taiwan.knowlesti.com/21st-century-skills-in-the-workplace-training-course-in-taiwan/ |
| Course staging post ID | **82163** (live, `100-width.php`, featured 82695; built 2026-11-30 outside this project as `.tw3`; draft backup page 82709 "BACKUP 30 Nov 2026" exists). The test draft 82720 got every save until the sign-off; **the final page went live here on 2026-12-01** (sha d04101072cfe9e01; the pre-job content is in `live-page.html` and the revisions) |
| Test draft page (special run) | 82720 (slug `21st-century-skills-course-taiwan-test`): the test area of Stages 2–3 (Tweaks 1–7). After the sign-off (user, 2026-12-01: "Please push this to the live web. Afterwards, delete the draft page") its final content went live on **82163** and 82720 was moved to the WordPress **trash** (restorable from Pages → Trash) |
| Course staging edit URL | https://taiwan.knowlesti.com/wp-admin/post.php?post=82163&action=edit |
| Course form ID | **82783** "Course Enquiry (Taiwan)" (2026-12-01, the user's reference form for course pages: "this is what the form fields should look like for the course page"): built from 82780 (India's 82396 localised): rows Name + Email · Phone (+886 picker) + Number of participants · Training needs · Consent ("… in line with the privacy policy", linked) · reCAPTCHA · "Send My Enquiry"; no Company field (and its row removed from the email); subject "Corporate Training Course Enquiry (Taiwan): {embed_title}"; From Knowles Training Institute Taiwan · clyde@ssgc.group; to contact@knowlesti.sg. Used on 82163. Off the page and left alone (user, 2026-12-01): 82778 (1 submission), 82780; 82707 and 82775 deleted 2026-12-01. Customized 82683 · Lunch Talk 82708 |
| Currency | USD (the live course page, 2026-12-01) |
| Prices (Lunch Talk 1h · Half Day · Full Day · 2 Days) | USD 679.97 per session · USD 289.97 · USD 439.97 · USD 589.97 per participant (the live course page §20, 2026-12-01); group discounts up to 40% for more than 2 |
| Top 6 course categories | **6 popular course pages** (user, 2026-12-01: "just pick 6 of the course pages that you deem popular"): public-speaking-skill · critical-thinking-skills · leadership-and-influence · emotional-intelligence · change-management-skills · time-management (`…-training-course-in-taiwan/`), all with content. Category pages: only Interpersonal Communication Skills and Leadership have content; the other 45 "… Skills Training Courses & Workshops in Taiwan" pages are empty (title only): never link them |
| Image library | ← IMG-01…IMG-11 (+12, 13) Media IDs, filled at Stage 4 (`products/corporate-training/rules/course-checklist.md` → Images) |

Decisions: the defaults in `products/corporate-training/COURSE-PAGE.md` hold unless a job command says otherwise; note
any other answer here with its date.

---

# Lunch Talks
| Field | Value |
|---|---|
| Status | done 2026-12-01 |
| Special run (2026-12-01) | like the course page: the live page 80126 was already rebuilt 2026-11-30 outside this project (13 checklist sections, `.sec` markup, Inter + Source Serif 4, 7 photos, form 82708, no footer). Its **words** stay (LUNCH-TALK.md: words from the staging page), the new mock-ups (`~/Downloads/Taiwan/lunch-talks/`, 5 → `templates/`) give the **look**. Saves go to a **new draft test page** by default, as the course page (section map, question 2) |
| Staging page title | 10 Ways to Overcome a Fear of Networking Lunch Talk in Taiwan (a **page**, not a post) |
| Staging page URL | https://taiwan.knowlesti.com/10-ways-to-overcome-a-fear-of-networking-lunch-talk-in-taiwan/ |
| Staging post ID | **80126** (live, `100-width.php`, featured 82704). **Signed off and pushed live 2026-12-01** (user: "Immediately push this to the live page"): the signed-off HTML from the test draft 82726 replaced the old content (old raw `0d35c820c5273c6b` = `live-page.html`; revision 7 onward), saved sha `0fc363d3444333a4`, options + SEO set in the editor; then alt text and the Team Size chevron → sha `4acbfec723e4948b`. Later rounds edit 80126. Draft backup page 82714 "BACKUP 30 Nov 2026" exists |
| Staging edit URL | https://taiwan.knowlesti.com/wp-admin/post.php?post=80126&action=edit |
| Test draft page | **82726** — **moved to Trash 2026-12-01** (user: "Delete the draft test page."; restorable from Pages → Trash until emptied). Was: draft, created 2026-12-01 by `kti.create`, `100-width.php`; never published unless the user says so) · slug `10-ways-fear-of-networking-lunch-talk-taiwan-test` · edit https://taiwan.knowlesti.com/wp-admin/post.php?post=82726&action=edit · preview https://taiwan.knowlesti.com/?page_id=82726&preview=true (signed in) · Stage 2–3 saves went here; since the sign-off (2026-12-01) 80126 is the page and 82726 is a frozen copy (deleting it needs the user's OK) |
| Other page on the topic | 80597 *Overcoming The Fear of Networking Lunch Talk in Taiwan* (`/overcoming-the-fear-of-networking-lunch-talk/`, live, an old hub talk page; its backup draft 82711). Not this job's page: never edited |
| Lunch Talk form ID | **82786** (2026-12-01, the user's reference images (all pages · forms): **82724** re-imported with the consent line "…, in line with the privacy policy." linked to the site's privacy page; `formVerify` = the converted export; 82724 is off the page and left alone. Before: **82724** "Lunch Talks Enquiry in Taiwan" (imported 2026-12-01 from Belize 84934 = our Qatar 90291 reference, localised: `tw`, subject *New Lunch Talks Enquiry in Taiwan*, From *Knowles Training Institute Taiwan · clyde@ssgc.group*, to contact@knowlesti.sg, email in the site palette deep teal `#074244` / teal `#0C5757` / red-orange `#C93B2A` on cream; `check-form.py` OK, no Belize or Qatar left; the re-export's sha `947491353185b145` = the checked file). User, 2026-12-01: "Use our forms." The old 82708 (made 2026-11-30 outside this project, not our fields) is on no page since 2026-12-01 (80126 now uses 82724); deleting it needs the user's OK. Reuse 82724 on every talk of this domain |
| Customized · privacy pages | both published (200 with content, 2026-12-01): `/customized-corporate-training-in-taiwan/` · `/privacy-policy/` |
| Live photos (Media IDs) | hero `lunch-talk-taiwan-hero` 82704 · networking 82705 · in-progress 82706 · taipei-101-dusk 82688 · region-taichung 82703 · region-tainan 82700 · region-kaohsiung 82685 (all 1344×896 webp) |
| Final images | the live photos, approved as final with no photo stage (user, 2026-12-01: "Since this is a special run, no need to include the photo stage. I approve of all the photos currently in the live web"): IMG-01 82704 hero · IMG-02 82705 networking · IMG-03 82706 in-progress · IMG-04 82688 taipei-101-dusk · IMG-05 82685 region-kaohsiung; featured 82704. Alt text set on 80126 from the old live page (= the Media Library's), 2026-12-01 |
| Brand accent colour | red-orange `#C93B2A` (buttons) · deep teal `#074244` (the site's course palette, `lunch-talks/DESIGN.md`) |

Decisions: the defaults in `products/lunch-talks/LUNCH-TALK.md` hold unless a job command says otherwise; note any
other answer here with its date.

---

---

# Customized Corporate Training
| Field | Value |
|---|---|
| Status | done 2026-12-01 |
| Special run (user, 2026-12-01) | A Customized page already exists (live, built 2026-11-27/30 outside this project, `.twc`, 11 sections). User: "Special run, test draft", as the course page: the live page's words, facts and photos stay, the 4 mock-ups (`~/Downloads/Taiwan/customized-corporate/` → `templates/`) give the new look, and **every save goes to a new draft test page**; 82690 is not edited in this run |
| Page title (= H1) | live: *Customised Corporate Training in Taiwan* (UK spelling; the slug is US) |
| Page slug | customized-corporate-training-in-taiwan (taken by 82690) |
| Page post ID | **82690** (live, `100-width.php`, featured 82684). **Signed off and pushed live 2026-12-01** (user: "Push this immediately to the live page before we proceed with the next stages"): the draft 82727's signed-off HTML saved over it (sha **e65e44281c80e8ab**, revision 4; the old page is in WordPress revisions and `live-page.html`, raw 2625d78e01723f60), options + SEO set, form **82723** now on it. From here on (Stage 4 photos and any later change) every save goes to **82690**, an Update that is live at once |
| Page edit URL | https://taiwan.knowlesti.com/wp-admin/post.php?post=82690&action=edit |
| Live URL | https://taiwan.knowlesti.com/customized-corporate-training-in-taiwan/ |
| Test draft page (special run) | **82727** (draft, created 2026-12-01 by `kti.create`, slug `customized-corporate-training-in-taiwan-test`): held every save of Stages 2–3 (Tweaks 1–5) until the push to 82690. **Moved to the Trash 2026-12-01** (user: "Delete the draft test page."); WordPress keeps it there for 30 days, then deletes it for good. Never saved to again |
| Preview URL | (none: the draft 82727 is in the Trash) · the page is live: https://taiwan.knowlesti.com/customized-corporate-training-in-taiwan/ |
| Customized form ID | **82785** (2026-12-01, the user's reference images (all pages · forms): **82723** re-imported with the consent line "…, in line with the privacy policy." linked to the site's privacy page; `formVerify` = the converted export; 82723 is off the page and left alone. Before: **82723** "Customised Training Enquiry (Taiwan)" (imported 2026-12-01 from Pakistan 84407, export sha 39588ef83b27b231; user: "Change the forms to use ours"): localised `tw` "912 345 678", subject *Customised Corporate Training Enquiry (Taiwan)* (UK, as the page), From *Knowles Training Institute Taiwan · clyde@ssgc.group*, to contact@knowlesti.sg, email accent `#047E81`; `check-form.py` OK; the re-export's sha `366cfcbcbb7813fe` = the imported file. The test page uses it. The older **82683** "Taiwan: Customised Training Enquiry" (not the reference: no Company / participants, plain-text phone, From it@ssgc.group) stays on the live page 82690, unchanged |
| Final images | the live photos, approved as final with no image prompts (user, 2026-12-01: "Since this is a special run, I approve all the photos in the live web"): IMG-01 82684 hero · IMG-02 82689 training-enquiry-consultant · IMG-03 82687 tailored-training-planning · IMG-04 82688 taipei-101-dusk · BG-01 82686 region-taipei (backdrop, empty alt); `data-media` and the Media Library alt texts on 82690 (sha 359405597b00f3ff); + 3 client logos |
| Featured image · Yoast | featured 82684 = IMG-01 (og:image = the hero, 2026-12-01) |

Decisions: the defaults in `products/customized-corporate/CUSTOMIZED-PAGE.md` hold unless a job command says otherwise;
note any other answer here with its date.

---
