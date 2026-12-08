# Mauritius · Lunch mother page · section map

Approved: 2026-12-08 (user: "Approve the defaults": questions 1–10 take their defaults)

Stage 1, 2026-12-08 (Intake). Built from **its own lunch mock-ups** (user, 2026-12-08): `templates/template-1.png`,
`template-2.png` (slices in `templates/sections/`), which give the **structure and the look**; no leadership page is
read. Sections: `products/motherpages-lunch/rules/lunch-mother-checklist.md` (the same six parts as Portugal, the first
domain). Look: `DESIGN.md`. Talks: `talk-catalogue.md` (**232 talks in 16 areas**: the mock-ups' 17 less *AI &
Digital*, which has no talk; checked against the backup and every link). Live hub **49** backed up as `live-page.json`;
the work goes on a **new draft page** (Stage 2: slug `lunch-talks-in-mauritius-draft`, title "Lunch & Learn Talks in
Mauritius (Draft)"). UK spelling (the site's: organisations, customised). **No prices** (default). Every figure the
mock-ups show is replaced by Mauritius's own published one (the home page: "30 to 120 minutes", "500+ Organisations
Trained", "10+ Locations Across Mauritius", onsite / virtual / blended; the hub: 232 talks, +65 6714 6663). The hub's
long paragraphs, keyword list, "Top 33" download (WPForms) and contact form (WPForms) are not reused.

## SEO
- H1: Lunch & Learn Talks in Mauritius
- SEO title: Lunch & Learn Talks in Mauritius
- Keyphrase: lunch talks in Mauritius
- Meta description: Lunch talks in Mauritius: 232 practical lunch & learn topics in 16 areas, 30 to 120 minutes, onsite or virtual, tailored to your team.
- Breadcrumb title: Lunch & Learn Talks in Mauritius

## Photo slots
| Slot | Where | Ratio | Stand-in | One line |
|---|---|---|---|---|
| IMG-01 | hero, right (to the page edge, slanted left edge) | ~5:3 | 22290 (was 22378; user, 2026-12-08) | a team at a lunchtime talk in a Port Louis office, salad bowls and coffee cups on the table, Le Morne Brabant and green hills through the window |
| BG-02 | facts band backdrop (was IMG-02; Tweaks 3, 2026-12-08: the photo behind `#mlt-facts`, unblurred, under a navy fade from the left) | ~16:9 (shown ~1440 × 806) | 22287 | the Port Louis waterfront and the Moka range, no people; the subject in the right half, the left half calm (text sits there) |

## Sections (the mock-ups' order)
| # | Section · id | Mock-up | Words and source | Keep / Simplify / Add | Layout · parts · icons |
|---|---|---|---|---|---|
| 1 | Hero · `mlt-hero` | T1 s01 | pill "Lunch & Learn Topic Directory" · **H1 "Lunch & Learn Talks in Mauritius"** (2 lines, "in Mauritius" on the second; open question 1) · tagline "Short. Relevant. Impactful." · intro "Choose from a library of 232 practical lunch & learn topics, 30 to 120 minutes each, that inform, inspire and give your team ideas they can use straight away." (the home page's durations, the mock-up's wording) · search placeholder "Search topics, keywords or categories…" · buttons **Explore All Topics →** (`#mlt-topics`) · **Request a Proposal** (`#mlt-enquire`; the mock-up's "Download Topic List" has no file: open question 3) | Keep: two columns, the turquoise pill, the search field with the square navy button, two buttons, the photo to the page edge with its slanted left edge · Simplify: — · Add: the search jumps to §3 and shows the matches there | photo IMG-01 right (hidden ≤767px: the copy and search stay); magnifier, arrow and document icons inline SVG |
| 2 | Area strip · `mlt-areas` | T1 s02 | 16 tiles, the catalogue's chips in its order: Leadership · Communication · Feedback · Networking · Productivity · Learning · Mindset · Well-being · HR & Workplace · Project Mgmt · Sales · Compliance · Creativity · Technology · Customer Service · Finance | Keep: one white panel, bright flat icon over the name, no tile borders · Simplify: 2 rows of 8 at 1440 (the mock-up's 9 + 8 with AI & Digital) · Add: each tile opens its area in §3 (filters and scrolls) | 8 / 4 / 2 columns (1440 / 768 / 375); 16 area icons, SVG Style D in each area's colour (`DESIGN.md` → `AREA`) |
| 3 | The library · `mlt-topics` | T1 s03–s04 | eyebrow "Explore the library" · H2 "All Lunch & Learn Topics (232)" · "Browse topics by capability, business challenge or workplace need." · search "Search within topics…" · "Filter Topics" (the 16 areas + All) · 16 area cards: the catalogue's full area name, count pill "[n]", its first 6 talks A–Z, numbered, each linked (new tab), "View all [n] topics →" (the card opens to its whole list in place; "Show fewer" closes it) · promo tile "230+ Topics. Countless Learning Possibilities." + "Short sessions. Practical ideas. Flexible delivery." | Keep: equal white cards, icon + 2-line title + coloured count pill, orange numbers, the navy promo tile with the gold star and the turquoise wave · Simplify: **4 columns × 4 rows at 1440** (16 cards; the mock-up's 5 columns hold 17 cards and a 3-wide promo), the promo tile a full-width band after the cards (open question 4) · Add: 6 talks per card (the checklist; the mock-up shows 3), a search lists matching talks under each card (cards with none hide), a no-match line with a reset | 4 / 2 / 1 columns (1440 / 768 / 375); area icon per card (as §2); pills in `PILL` rotation; promo: deep navy, star SVG, wave SVG |
| 4 | Help cards · `mlt-help` | T2 s01 | **Can't find the right topic?** "Tell us what you're looking for, and we'll recommend suitable options." · **Need a customised topic?** "We can tailor topics to your industry, team needs and business goals." · **Ready to bring learning to your team?** "Let's plan a lunch & learn session that delivers real value at work." (the mock-up's own lines, UK spelling) · button **Explore Customised Corporate Training →** (`/customized-corporate-training-in-mauritius/`, page 22194) | Keep: 3 white cards, big tinted icon disc left of a bold H3, the centred navy button · Simplify: — · Add: the first and third cards link to `#mlt-enquire` | 3 / 1 columns; icons: magnifier (orange), sliders (purple), calendar-check (green) |
| 5 | Facts strip · `mlt-facts` | T2 s02 | **230+** Engaging Topics · **30–120 mins** Short & Convenient (the home page's FAQ; the hub says 60 minutes, longer on request: open question 5) · **Onsite / Virtual / Blended** (the home page's words; the mock-up's "Onsite / Virtual / Hybrid") · Presented by **Industry Experts** · **Practical & Relevant** · **500+** Organisations Trained (home page) · **10+** Locations Across Mauritius (home page; replaces the mock-up's "50,000+ Professionals Trained", published nowhere: open question 5) | Keep: one white panel, 7 columns with rules, solid colour icon circles, big heavy figures · Simplify: — · Add: — | 7 / 4+3 / 2 columns; icons: book (purple), clock (yellow), laptop (blue), people (green), target (red), building (blue), map pin (magenta; the mock-up's people) |
| — | Get in Touch · `mlt-enquire` | T2 s03 | H2 "Get in Touch" · badges Fast Response "We'll get back to you promptly." · No Obligation "Explore options with no commitment." · Tailored Solutions "Recommendations based on your team's needs." · **the lunch form** (Forminator, our fields: open question 2) · panel **"We're Here to Help"**: "Have a question about our lunch & learn topics, formats or customisation options? Reach out and our team will be happy to help." · **+65 6714 6663** (the hub's number) · contact@knowlesti.sg (the mock-up's "knowlessti" typo fixed) · mauritius.knowlesti.com · bar chart · KTI mark + "Empowering Potential. Elevating Performance." | Keep: form card left, pale aqua panel right, the green contact discs, the bar chart, the KTI mark · Simplify: the KTI mark as the site logo file + text · Add: "We reply within 1 working day" under the button; IMG-02 strip at the panel's foot (open question 6) | 2 / 1 columns; badge icons bolt, handshake, target; contact icons phone, mail, globe |
| — | Footer | — | the site's own footer (Astra / Elementor, one line), as the leadership draft | — | — |

## Open questions (each with the default the build uses)
1. **H1:** "Lunch & Learn Talks in Mauritius" (default: the product's H1, as Portugal) · or the mock-up's "230+ Lunch &
   Learn Topics for Your Team in Mauritius". The SEO title and breadcrumb follow the H1.
2. **Form:** a copy of the leadership form **31313** named "Lunch Talk Enquiry (Mauritius)", same fields (Name · Email ·
   Contact Number · Message · Consent · reCAPTCHA; default: our forms win, `shared/rules/forms.md`), imported at the start
   of Stage 2 · or a lunch form with the mock-up's fields (Full Name, Email, *What lunch talk(s) are you interested in?*,
   goals, consent).
3. **"Download Topic List":** dropped, the second hero button becomes **Request a Proposal** (default: no file exists; the
   hub's "Top 33" PDF is behind a WPForms form) · or you supply a PDF and the button downloads it.
4. **Library grid:** 4 columns × 4 rows of cards with 6 talks each, the promo tile a full-width band after them
   (default) · or the mock-up's 5 columns with 3 talks each (the last row then 1 card + a 4-wide promo) · or Portugal's
   3 columns with the promo 2 wide.
5. **Facts strip:** "30–120 mins" (the home page's FAQ; the hub's own text says 60 minutes, longer on request) and
   "10+ Locations Across Mauritius" in place of "50,000+ Professionals Trained" (default: the 50,000 figure is published
   nowhere) · or "60 mins" / another published figure you name.
6. **Help panel photo:** a short Port Louis strip (22287) at the foot of "We're Here to Help" (default: the checklist's
   skyline strip; the Mauritius mock-up has none, its panel ends with the KTI mark) · or no photo (the hero is then the
   page's only photo).
7. **No FAQ** (default: the mock-ups have none; the checkers' 10-FAQ rule is switched off for this product at Stage 2) ·
   or a 10-question FAQ above Get in Touch.
8. **AI & Digital:** left out (default: no Mauritius talk is about AI; 16 areas) · or kept as a 17th area with the
   Technology talks that fit it.
9. **Stand-ins:** hero 22378, panel strip 22287 (default) · or others you name.
10. **Prices:** none on the page (default) · or the hub's prices on each talk.

**Build order:** the Mauritius build is best done after Portugal's Build (the first domain writes the builder that
becomes `tools/starter-mockups.py`; Mauritius then changes only its values and look). If Mauritius goes first, its Build
session writes `P/build-page.py` on `shared/tools/kti_starter.py` itself.
