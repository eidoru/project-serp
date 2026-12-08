# Portugal · Lunch mother page · section map

Approved: 2026-12-08 (user: "Approve the defaults"; question 1 answered: H1 "Lunch & Learn Talks in Portugal"; questions 2–9 take their defaults)

Build command, 2026-12-08 (user): *"no form: Get in Touch buttons → /contact/"*: **question 2 changed: no form**. Get in
Touch keeps its heading, badges and panel; a card with a **Send an Enquiry** button replaces the form; the hero's
"Request a Proposal" and every enquiry button open the Contact page (`/contact-us/`: `/contact/` redirects to a lunch
talk page on this site) in a new tab. The promo tile's photo is its own slot **IMG-03** (same stand-in 6641), so the
final-photo swap can place both.

Stage 1, 2026-12-08 (Intake). **The first lunch mother page built from its own mock-ups** (user, 2026-12-08: *"we will
use template images that is purely for the Lunch Talks Mother Pages"*): `templates/template-1.png`, `template-2.png`
(slices in `templates/sections/`), which give the **structure and the look**; no leadership page is read. Sections:
`products/motherpages-lunch/rules/lunch-mother-checklist.md` (new, from these mock-ups). Look: `DESIGN.md`. Talks:
`talk-catalogue.md` (**232 talks in 16 areas**: the mock-ups' 17 less *AI & Digital*, which has no talk; checked
against the backup and every link). Live hub **53** backed up as `live-page.json`; the work goes on a **new draft page**
(Stage 2: slug `lunch-talks-in-portugal-draft`, title "Lunch & Learn Talks in Portugal (Draft)"). UK spelling (the hub's:
organisations, customised). **No prices** (default). Every figure the mock-ups show is replaced by Portugal's own
published one (the hub: 232 talks, "60-90 minutes", longer "2 hours, 3 hours and even 4 hours"; the home page: "500+
Organisations Trained", "10+ Locations across Portugal", onsite / online / blended). The hub's long paragraphs, keyword
list, "Top 33" download (WPForms) and contact form (WPForms) are not reused.

## SEO
- H1: Lunch & Learn Talks in Portugal
- SEO title: Lunch & Learn Talks in Portugal
- Keyphrase: lunch talks in Portugal
- Meta description: Lunch talks in Portugal: 232 practical lunch & learn topics in 16 areas, short sessions onsite or online, tailored to your team.
- Breadcrumb title: Lunch & Learn Talks in Portugal

## Photo slots
| Slot | Where | Ratio | Stand-in | One line |
|---|---|---|---|---|
| IMG-01 | hero, right | ~5:3, rounded, large curve bottom-left | 6639 | a team at a lunchtime talk in a Lisbon office, food on the table, the castle and red roofs behind |
| IMG-02 | "We're Here to Help" panel foot | ~3.6:1 strip | 6641 | Lisbon's skyline: São Jorge castle, red roofs, greenery, no people |
| IMG-03 | the promo tile's foot (library, last tile) | ~5.2:1 strip | 6641 | the same Lisbon skyline (one image may serve both, Stage 4) |

## Sections (the mock-ups' order)
| # | Section · id | Mock-up | Words and source | Keep / Simplify / Add | Layout · parts · icons |
|---|---|---|---|---|---|
| 1 | Hero · `mlt-hero` | T1 s01 | pill "Lunch & Learn Topic Directory" · **H1 "Lunch & Learn Talks in Portugal"** (2 lines, "in Portugal" on the second) · tagline "Short. Relevant. Impactful." · intro "Choose from a growing library of 232 practical lunch & learn topics, 60 to 90 minutes each, designed to inform, inspire and give teams useful ideas they can apply at work." (the hub's durations, mock-up's wording) · search placeholder "Search topics, keywords or categories…" · buttons **Explore All Topics →** (`#mlt-topics`) · **Request a Proposal** (`#mlt-enquire`; the mock-up's "Download Topic List" has no file: open question 3) | Keep: two columns, search box with the orange button, two buttons, the curved photo, the azulejo corner · Simplify: the corner is SVG tiles · Add: the search jumps to §3 and shows the matches there | photo IMG-01 right (hidden ≤767px: the copy and search stay); magnifier, arrow and download/document icons inline SVG |
| 2 | Area strip · `mlt-areas` | T1 s02 | 16 tiles, the catalogue's chips in its order: Leadership · Communication · Feedback · Networking · Productivity · Learning · Mindset · Well-being · HR & Workplace · Project Mgmt · Sales · Compliance · Creativity · Technology · Customer Service · Finance | Keep: icon over name, white tiles on a pale band · Simplify: 2 rows of 8 at 1440 (the mock-up's 9 + 8 with AI & Digital) · Add: each tile opens its area in §3 (filters and scrolls) | 8 / 4 / 2 columns (1440 / 768 / 375); 16 area icons, SVG Style D in each area's colour (`DESIGN.md` → `AREA`) |
| 3 | The library · `mlt-topics` | T1 s03–s04 | eyebrow "Explore the library" · H2 "All Lunch & Learn Topics (232)" · "Browse topics by capability, business challenge or workplace need." · search "Search within topics…" · "Filter" (the 16 areas + All) · 16 area cards: the catalogue's full area name, "[n] Topics", its first 6 talks A–Z, numbered, each linked (new tab), "View all [n] topics →" (the card opens to its whole list in place; "Show fewer" closes it) · promo tile "230+ Topics. Countless Learning Possibilities." + "Short sessions. Practical ideas. Flexible delivery." | Keep: 3 columns of equal cards, numbered orange circles, cream count pills, the promo tile with a star and the skyline · Simplify: the promo tile last, 2 columns wide (16 cards + promo = 6 even rows; the mock-up puts it in row 2 because it shows 11 cards) · Add: a search lists matching talks under each card (cards with none hide), a no-match line with a reset | 3 / 2 / 1 columns; area icon per card (as §2); promo: CSS navy-blue gradient, star SVG, IMG-02's file cropped at its foot |
| 4 | Help cards · `mlt-help` | T2 s01 | **Can't find the right topic?** "Let us help you find a topic that fits your team's goals and needs." · **Need a customised topic?** "We can tailor content, examples and activities to your industry and context." · **Ready to bring learning to your team?** "Get expert support to plan and deliver a meaningful lunch & learn session." · button **Explore Customised Corporate Training →** (`/customized-corporate-training-in-portugal/`, page 6596) | Keep: 3 white cards, big flat icon left of a 2-line heading, the centred navy button, the azulejo corner · Simplify: — · Add: the first card links to `#mlt-enquire` | 3 / 1 columns; icons: people (gold), cog (teal), calendar-check (orange) |
| 5 | Facts strip · `mlt-facts` | T2 s02 | **230+** Engaging Topics · **60–90 mins** Short & Convenient (the hub) · **Onsite / Online / Blended** (the home page's words; the mock-up's "Onsite / Virtual / Hybrid") · Presented by **Industry Experts** · **Practical & Relevant** · **500+** Organisations Trained (home page) · **10+** Locations across Portugal (home page; replaces the mock-up's "50,000+ Professionals Trained", not published: open question 5) | Keep: 7 columns with rules, white icon circles, big slab figures · Simplify: — · Add: — | 7 / 4+3 / 2 columns; icons: book, clock, laptop, graduation cap, target, building, map pin (each its own colour as the mock-up) |
| — | Get in Touch · `mlt-enquire` | T2 s03 | H2 "Get in Touch" · badges Fast Response · No Obligation · Tailored Solutions · **the lunch form** (Forminator, our fields: open question 2) · panel **"We're Here to Help"**: "Have a question, need a recommendation or want to discuss a customised lunch & learn for your team? Reach out to us — our team is happy to assist." · **+65 6714 6663** (the hub's number) · contact@knowlesti.sg · portugal.knowlesti.com (the mock-up's www.knowlesti.sg → the domain) · KTI mark + "Empowering Potential. Elevating Performance." | Keep: form card left, pale panel right, the bar chart, the KTI mark, the skyline foot, the azulejo corner · Simplify: the KTI mark as the site logo file + text · Add: "We reply within 1 working day" (the Contact page's promise) under the button | 2 / 1 columns; badge icons bolt, shield-check, sliders; contact icons phone, mail, globe; IMG-02 at the panel's foot |
| — | Footer | — | the site's own footer (Astra / Elementor), as the other Portugal pages | — | — |

## Open questions (each with the default the build uses)
1. **H1:** **answered 2026-12-08 (user: "Use H1's value"): "Lunch & Learn Talks in Portugal"**, the product's H1; the
   SEO title and breadcrumb stay the same. (Was: or the mock-up's "230+ Lunch & Learn Topics for Your Team in Portugal".)
2. **Form:** a copy of the leadership form **9254** named "Lunch Talk Enquiry (Portugal)", same fields (default: our forms
   win, `shared/rules/forms.md`), imported at the start of Stage 2 · or a lunch form with the mock-up's fields (Full Name,
   Email, *What lunch talk(s) are you interested in?*, goals, consent).
3. **"Download Topic List":** dropped, the second hero button becomes **Request a Proposal** (default: no file exists; the
   hub's "Top 33" PDF is behind a WPForms form) · or you supply a PDF and the button downloads it.
4. **AI & Digital:** left out (default: no Portugal talk is about AI; 16 areas) · or kept as a 17th area with the
   Technology talks that fit it.
5. **Facts strip:** "10+ Locations across Portugal" in place of "50,000+ Professionals Trained" (default: the 50,000 figure
   is not published on the site) · or another published figure you name.
6. **Promo tile:** last, two columns wide (default) · or in row 2 as the mock-up, leaving the last row with 1 card.
7. **No FAQ** (default: the mock-ups have none; the checkers' 10-FAQ rule is switched off for this product at Stage 2) ·
   or a 10-question FAQ above Get in Touch.
8. **Stand-ins:** hero 6639, skyline 6641 (default; 6641 is also in the leadership draft's §11, the only Lisbon skyline
   in the library) · or others you name.
9. **Prices:** none on the page (default) · or the hub's prices on each talk.
