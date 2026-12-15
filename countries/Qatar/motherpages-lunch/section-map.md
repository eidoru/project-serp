# Qatar · Lunch mother page · section map

Approved: 2026-12-15 (user: 1 build B with A's library as a second option; 2 the H1; 3 the live page's talk names; 4 the facts from our other lunch hubs; 5–9 as answered below)

Stage 1, 2026-12-15 (Intake, **special run**: the user's Qatar lunch kit, `~/Downloads/Qatar-Lunch-Kit/`).
**Structure and look:** the kit's desktop mock-ups (`templates/template-1–3.png`, slices in `templates/sections/`), its
phone mock-up (`templates/mobile.png`) and its HTML preview (`templates/kit-preview.html`, exact CSS values) →
`DESIGN.md`. The checklist's six parts, in the mock-ups' order. **Talks:** `talk-catalogue.md` (**232 talks in 16
areas**, shown as **8**; the same talk set as Greece, Czech Republic, Mauritius and Portugal, their checked areas used
row by row; the same 232 links as the backup). The kit's `Lunch-Topics.csv` (204 of these talks under shorter display
names in 17 categories, plus one proposed custom AI talk) is kept as `templates/kit-topics.csv` for reference only.
Live hub **79516** ("Corporate Lunchtime (Lunch & Learn) Talks in Qatar", Avada Builder, 112 KB, WPForms 86757 "Top 33"
download) backed up as `live-page.html` (sha 83031e97ed3fce9c); the work goes on a **new draft page** (Stage 2: slug
`lunch-talks-in-qatar-draft`, free; title "Lunch & Learn Talks in Qatar (Draft)"). UK spelling (the site's: organisation,
customised; the mock-up's "Organizations" → "Organisations"). **No prices.** Figures: only Qatar's published ones (the
hub: 232 talks, "60-90 minutes", +65 6714 6663; the home page: "500+ Courses", "1,000+ Satisfied clients",
"Qatar-wide", "Onsite, virtual or blended", "Expert-led training"). The hub's long paragraphs, its 31-place city line,
its partner-logo image and its WPForms download form are not reused.

## The kit's readme, point by point
| Readme says | Here |
|---|---|
| Confirm session durations: 30–120 minutes (Singapore reference) or 60–90 (the Qatar directory) | **60–90 minutes**, the Qatar hub's own words (question 4) |
| Verify 500+ organisations and 50,000+ professionals | published nowhere for Qatar: replaced by the home page's **1,000+ Satisfied Clients** and **Qatar-wide Delivery** (question 4) |
| 204 listings under shorter display names, one proposed custom AI talk | every one of the hub's **232** talks, under its own page name (tidied), each linked to its live page; the custom AI talk is left out (no page exists; question 3) |
| The site lists +65 and contact@knowlesti.sg; connect the site's contact form | contact@knowlesti.sg (house rule 7) and +65 6714 6663 (the number the site header and hub show); our Forminator form **92480** sends to contact@knowlesti.sg (question 6) |
| The lunch photo is an illustration, not a real client session | used as the hero photo at Stage 4 (no caption or claim that it shows a client), alt text describes the scene only |

## SEO
- H1: Lunch & Learn Talks in Qatar
- SEO title: Lunch & Learn Talks in Qatar
- Keyphrase: lunch talks in Qatar
- Meta description: Lunch talks in Qatar: 232 practical lunch & learn topics in 8 areas, 60 to 90 minutes, onsite or virtual, tailored to your team.
- Breadcrumb title: Lunch & Learn Talks in Qatar

At the push the live page keeps its title ("Corporate Lunchtime (Lunch & Learn) Talks in Qatar"), slug and Yoast title, and
takes the description and keyphrase.

## Photo slots
| Slot | Where | Ratio | Stand-in (Stage 2) | Final (Stage 4) |
|---|---|---|---|---|
| IMG-01 | hero, right: rounded card (44 px top-right curve) over a wine slab, "Doha, Qatar" chip at its lower left | ~1:1 (the kit's 1254×1254) | **90601** `2026/12/lunch-talk-qatar-hero.webp` (a lunch scene; not on the leadership draft, which uses 87760, 87800, 87828, 90156) | the user's own photo in `images/lunch-talks-qatar-hero-5ew91v.webp`: since 2026-12-15 the user's new 1200×1200 photo (a lunch meeting, a presenter standing, West Bay behind), in place of the kit's `Qatar-Lunch-Hero.webp` (1254×1254); **in since Stage 4, 2026-12-15: media 92860** |

The kit has one photo: the promo tile, help cards, facts strip and side panel are drawn (CSS / SVG), so there is no
IMG-02 (the checklist's skyline strip is not in these mock-ups).

## Sections (the mock-ups' order; layout = question 1 default)
| # | Section · id | Mock-up | Words and source | Keep / Simplify / Add | Layout · parts · icons |
|---|---|---|---|---|---|
| 1 | Hero · `mlt-hero` | T1 s01 | pill "Lunch & Learn Topic Directory" · **H1 "Lunch & Learn Talks in Qatar"** ("in Qatar" in wine; question 2) · tagline "Short. Relevant. Impactful." · intro "Choose from a library of 232 lunch talks of 60 to 90 minutes for teams in Qatar, from first-time managers to senior leaders." (the mock-up's line, real count and the hub's minutes) · search "Search topics, keywords or categories…" + **Search** (results in §3) · **Explore All Topics ↓** (`#mlt-topics`) · **Request a Proposal** (`#mlt-enquire`; the mock-up's "Download Topic List": question 5) · chip "Doha, Qatar" | Keep: everything drawn · Simplify: — · Add: — | text left, photo right; phone: photo under the buttons (`mobile.png`); book, magnifier, arrow, download icons inline SVG; amber arcs + dot grid |
| 2 | Area strip · `mlt-areas` | T1 s02 | the 8 areas' short names (`DESIGN.md` → Areas) | Keep: pastel discs + icons + labels · Simplify: the mock-up's 17 tiles → **8** (user, Mauritius 2026-12-08: *"Please reduce. It's too many."*) · Add: each opens its area in §3 | one row of 8; phone 4 × 2; Style D icons in the area colours |
| 3 | Library · `mlt-topics` | T1 s03–s18 | eyebrow "Browse the directory" · H2 "All Lunch & Learn Topics (232)" · "Browse topics by capability, business challenge or workplace need." · search "Search within topics…" + **Filter** (All + 8 areas) · **8 area cards**: icon, name, count pill, the area's first 4 talks A–Z numbered and linked (new tab), "View all n topics →" (opens the whole list in the card) · **promo tile** "230+ Topics. Countless Learning Possibilities." + "Ask for a recommendation →" (`#mlt-enquire`) · a search lists every matching talk, with a no-match line and a reset | Keep: card per area, numbered talks, count pills, the promo tile · Simplify: 17 cards → 8 (with the promo tile: a 3 × 3 grid); the mock-up's short display names → the talks' own page names · Add: the in-card full list, the no-match reset | 3 / 2 / 1 columns (1440 / 768 / 375); cards one size per row |
| 4 | Help · `mlt-help` | T2 s01 | eyebrow "Personalised support" · H2 "Let's find the right fit for your team" · **Can't find the right topic?** "Tell us which skill your team needs." · **Need a customised topic?** "We can build a talk around your brief." · **Ready to bring learning to your team?** "Share your preferred date and format." (the mock-up's words) · **Explore Customised Corporate Training ↗** (`/customized-corporate-training-in-qatar/`, page 90199) | Keep: all · Simplify: — · Add: cards 1 and 3 link to `#mlt-enquire` | 3 / 1 columns; icons: magnifier-check (blue), sliders (wine), calendar-check (green) |
| 5 | Facts · `mlt-facts` | T2 s02 | **230+** Engaging Topics · **60–90 mins** Short & Convenient (the hub) · **Onsite / Virtual** Blended Available (the home page's "Onsite, virtual or blended"; the mock-up's "Hybrid") · Presented by **Industry Experts** (the home page: "experts in their own fields") · **Practical** & Relevant · **1,000+** Satisfied Clients (home page; for "500+ Organizations Trained") · **Qatar-wide** Delivery (home page; for "50,000+ Professionals Trained") | Keep: 7 items, icons, rules · Simplify: — · Add: — | navy strip; icons: books, clock, devices, award, target, building, map pin; phone 2 columns |
| — | Get in Touch · `mlt-enquire` | T2 s03–s05 | eyebrow "Plan your lunch talk" · H2 "Get in Touch" · badges Fast Response · No Obligation · Tailored Solutions · **form 92480** "Lunch Talks Hub Enquiry (Qatar)" (our fields: Name · Email · Contact Number `qa` · Message · Consent · reCAPTCHA; question 6) · panel **We're Here to Help**: "Tell us who's attending and how much time you have. We'll suggest topics that fit your team's goals and schedule." · +65 6714 6663 · contact@knowlesti.sg · qatar.knowlesti.com · bar-chart graphic (SVG) + the KTI Qatar logo (`DOMAIN.md` → Site logo) · "Empowering Potential. Elevating Performance." · under the button: "We use your details only to respond to this enquiry." (no privacy link: `/privacy-policy/` is 404) | Keep: all · Simplify: the mock-up's fields → our form · Add: — | form left, panel right; phone stacked; Name and Email in one row when the form is ≥ 420 px (`shared/rules/forms.md`) |
| — | Footer | T3 | the in-page global KTI footer (Avada; `shared/rules/footer.md`), as the Qatar leadership page | — | — |

## Open questions (each with the default the build uses)
Answers 2026-12-15 (user, at the Intake checkpoint): **1** unsure between A and B (still open) · **2** "We use H1":
"Lunch & Learn Talks in Qatar" · **3** asked what talk names means (still open: 40 of the kit's 204 names differ from the
page names, e.g. "Leading through change" for Change Management) · **4** *"let's not base from the mock-up"*: the facts
are not the mock-up's 7-item strip (still open: what replaces it) · **5** *"we refer to other Lunch Talk Topics on other
webpages we've made"*: as the other lunch hubs, "Request a Proposal" (→ `#mlt-enquire`) · **6** form 92480, not the
mock-up's fields · **7** stand-in 90601 at Stage 2: the user's photo needs adjusting first · **8** no FAQ, map,
testimonials or prices · **9** the mock-up's fonts: Plus Jakarta Sans headings, Inter body.

Second answers 2026-12-15 (user): **1** *"Let's follow your suggestion"*: build **B** (the kit as drawn, 8 areas) and,
on the draft, the library twice, headed *Option A* (B's area cards with 4 talks + the promo tile) and *Option B* (the
family catalogue of Czech Republic / Greece: area buttons, fixed-size talk cards, numbered pages); the user picks by
looking, the next round removes the other · **3** *"follow what's on the live page. Not the mock-up"*: each talk's own
page name (the catalogue's `Talk` column) · **4** *"follow the facts from our other lunch hubs"*: §5 is the facts band of
the other lunch hubs (Mauritius "E", as Czech Republic and Greece: navy band, heading, the label · value grid with icons,
the 8 areas as rows) with Qatar's published figures: 230+ topics · 60–90 minutes · onsite, virtual or blended ·
industry experts · practical & relevant · 1,000+ satisfied clients · Qatar-wide delivery; no photo backdrop (the kit has
one photo).

1. **Layout:** **B · the Qatar kit as drawn** (light hero with search, the area strip, area cards with 4 talks and the
   promo tile, help cards, the navy facts strip, Get in Touch with the side panel), with the house rules on top (8 areas,
   every talk real and linked, published figures) (default: this is a special run with a kit made for this page) · **A ·**
   the Czech Republic layout that Greece moved to in its Tweaks 1 (navy hero with 8 area tiles, the family catalogue of
   fixed-size talk cards with numbered pages, the navy facts band), in the Qatar kit's colours.
2. **H1:** "Lunch & Learn Talks in Qatar" (default: the product's H1) · or the mock-up's "230+ Lunch & Learn Topics for
   Your Team in Qatar". SEO title and breadcrumb follow it.
3. **Talk names:** each talk's own page name, tidied (e.g. "Change Management") (default: the link lands on that page) ·
   or the kit's shorter display names (e.g. "Leading through change") for the 204 talks it covers. The kit's custom
   "Writing useful AI prompts" is left out either way (no page; AI & Digital has no talk).
4. **Facts:** "60–90 mins" (the hub) and, for the unpublished 500+ / 50,000+, "1,000+ Satisfied Clients" and
   "Qatar-wide Delivery" (the home page) (default) · or "500+ Courses" (home page) in one of those places · or figures
   you confirm.
5. **"Download Topic List":** dropped, the second button is **Request a Proposal** (default: no file; the hub's "Top 33"
   download used WPForms) · or you supply a PDF (or ask for the topic list as a file made from the catalogue).
6. **Form and contact rows:** form **92480** (imported 2026-12-15, a copy of Greece's lunch hub form 9435; "Hub" because
   form 90291 "Lunch Talks Enquiry in Qatar" serves the talk pages), to contact@knowlesti.sg, and the +65 6714 6663 the
   site shows (default) · or the mock-up's fields (Full Name, Email, "What Lunch Talk(s)…", goals) · or another number.
7. **Stand-in hero:** 90601 until Stage 4, then your photo (default) · or upload your photo now and use it from Stage 2.
8. **No FAQ, no map, no testimonials, no prices** (default: the kit has none).
9. **Inter** for body text, loaded by the page (default: the kit's font; the theme loads only Plus Jakarta Sans) · or
   Plus Jakarta Sans throughout.
