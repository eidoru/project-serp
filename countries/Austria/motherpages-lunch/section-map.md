# Austria · Lunch mother page · section map

Approved: 2026-12-17 (user: *"section map approved · Side card: Columbia's photo card"*; every other question at its default)

Stage 1, 2026-12-17 (Intake). **Structure:** this page's own lunch mock-ups (`templates/template-1.png`, `template-2.png`,
slices in `templates/sections/`; s03 + s04 of template 1 are both the library): the checklist's six parts, the same kit as
Columbia and Qatar. **Layout and parts:** the job command (user, 2026-12-17), quoted under *The user's choices*.
**Look:** the mock-ups' palette and type (`DESIGN.md`). **Talks:** `talk-catalogue.md` (**232 talks in 17 areas**, the
same talk set as Columbia, its checked areas used row by row). Live hub **70732** backed up as `live-page.json`; the work
goes on a **new draft page** (Stage 2: slug `lunch-talks-in-austria-draft`, free; title "Lunch & Learn Talks in Austria
(Draft)"). UK spelling (the mock-ups' and the site's: organisation, customised). **No prices.** Figures: only Austria's
published ones (the hub: 232 talks, "60-90 minutes", "Our corporate talks are 60 minutes long", longer "2 hours, 3 hours
and even 4 hours", +65 6714 6663; the home page: "Training delivered across Austria, onsite or online", "We reply in less
than 1 working day"; the leadership page: 40 cities). The hub's long paragraphs, its "For Booking" line and its WPForms
forms are not reused.

## The user's choices (job command, 2026-12-17)
1. *"The category icons and its number of icons follow Qatar's Mother Pages (Lunch), where it must be in its own section.
   Beautify the icons."* → §2: Qatar's 17 categories (labels and icons), a section of their own, Columbia's polished tiles.
2. *"The 'All Lunch & Learn Topics' directory or library should follow Columbia's Mother Pages (Lunch)"* → §3.
3. *"The section facts strip below the Explore Customised Corporate Training button in the mock-ups will be replaced by
   Columbia's At a Glance section."* → §5.
4. *"The mock-up's enquiry form should look like Columbia's same as its side card, but you may choose the side card from
   different variations of these domains: Qatar, Columbia, Greece, or Portugal."* → Get in Touch: Columbia's form card,
   **Columbia's photo card** (user, 2026-12-17, Stage 2 command; the Intake default was Qatar's).
5. *"Any card grids that have an image banner should be replaced with an SVG icon banner."* → the library's talk cards
   carry SVG icon banners (Columbia's already do); no card grid on the page uses a photo banner.

**How Stage 2 builds it:** no new builder. Columbia's live page **595** as saved (`kti.html` → bridge; sha
a000f424067e5b82 at its last audit row) is converted by `P/from-columbia.py` (as Greece's `from-czech.py`): talk links
matched by name (`talk-catalogue.md`), site links, stand-ins, form 81658, Austria's words and figures, the colour map
(`DESIGN.md` → `VARS`, asserted: no Columbia colour left), the hero curve, the pale gold pill, Qatar's 17 icons in the
strip, and Columbia's own photo side card (IMG-03). A record of the first paste, never re-run over tweaks. **Done
2026-12-17:** draft **81812**.

## SEO
- H1: Lunch & Learn Talks in Austria
- SEO title: Lunch & Learn Talks in Austria
- Keyphrase: lunch talks in Austria
- Meta description: Lunch talks in Austria: 232 practical lunch & learn topics in 17 areas, 60-minute sessions, onsite or online, tailored to your team.
- Breadcrumb title: Lunch & Learn Talks in Austria

At the push the live page keeps its title ("Lunch Talks"), slug and Yoast title (empty now: the site default "Lunch Talks
- Knowles Training Institute in Austria"), and takes the description and keyphrase.

## Photo slots
| Slot | Where | Ratio | Stand-in | One line |
|---|---|---|---|---|
| IMG-01 | hero, right, to the page edge, a curved left edge with a thin amber line and three navy dots | ~4:3 | **1486** `2024/02/Corporate-Lunch-and-Learn-Lunch-Time-Talks-Austria-scaled.jpg` (the live hub's own lunch photo; not on the leadership draft 81528, which uses 80164 and 80172) | a team at a lunchtime talk in a Vienna office, salads and sandwiches on the table, St. Stephen's spire and the old-town roofs through the window (the mock-up's own scene) |
| IMG-03 | Get in Touch side card, the photo above its navy foot (Columbia's photo card, user 2026-12-17) | ~0.8:1 at 1440 (512 × 625), ~2.9:1 on phones | **80163** `2026/12/about-us-who-we-are-austria.webp` (five colleagues in a workshop discussion; the About page's, as Columbia's 9908) | a small team around a meeting table in a bright Vienna office, relaxed, lunch on the table, no writing on boards |
| BG-02 | At a Glance backdrop, under a navy fade from the left | ~16:9 | **80172** `2026/12/vienna-stephansdom-old-town.webp` (St. Stephen's above Vienna; the only landscape in the Media Library, also the leadership draft's CTA, so it repeats until Stage 4) | the Alps above Hallstatt or Salzburg's old town at dusk, no people; the subject in the right half |

## Sections (the mock-ups' order)
| # | Section · id | Mock-up | Words and source | Keep / Simplify / Add | Layout · parts · icons |
|---|---|---|---|---|---|
| 1 | Hero · `mlt-hero` | T1 s01 | pill "Lunch & Learn Topic Directory" · **H1 "Lunch & Learn Talks in Austria"** ("in Austria" on the second line; question 2) · tagline "Short. Relevant. Impactful." · intro "Teams across Austria can choose from a library of 232 practical lunch & learn topics: 60-minute talks (longer on request) that inform, engage and give your people ideas they can use straight away." (the mock-up's line with the hub's count and minutes) · **Explore All Topics →** (`#mlt-topics`) · **Request a Proposal** (`#mlt-enquire`: the mock-up's own second button) | Keep: pill, H1, tagline, intro, two buttons, the photo right with its curve, line and dots · Simplify: no search in the hero (Columbia Tweaks 1: the library has one) · Add: — | photo IMG-01 right (hidden ≤767px); arrow icon inline SVG |
| 2 | Area strip · `mlt-areas` (a `<section>` of its own) | T1 s02 | **Qatar's 17 categories** (choice 1): Leadership · Communication · Feedback · Networking · Productivity · Learning · Mindset · Well-being · HR & Workplace · Project Management · Sales · Compliance · Creativity · Technology · AI & Digital · Customer Service · Finance (the count only in each tile's aria-label) | Keep: 17 tiles, the ice band, the mock-up's area colours · Simplify: — · Add: Columbia's polished tiles (gradient squircle, ring, glow; chosen = solid colour, white icon); each opens its area in §3 | centred rows of 9 · 6 · 4 · 3; Qatar's Style D icons (`DESIGN.md` → `AREAS`) in the mock-up strip's colours |
| 3 | The library · `mlt-topics` | T1 s03–s04 | H2 "All Lunch & Learn Topics (232)" (amber rule) · "Browse topics by capability, business challenge or workplace need." · search "Search within topics (e.g. leadership, communication, productivity)…" · All + the 17 areas with counts · every talk, A–Z, linked (new tab) | Keep: every talk real and linked, the area filter, the search · Simplify: the mock-up's area cards with 4 talks and the promo tile → **Columbia's catalogue** (choice 2); the promo line goes to the At a Glance head · Add: Pager B, the no-match reset | fixed 216px cards with **SVG icon banners** (choice 5), 4 / 3 / 2 / 1 columns; area pills in one sideways row with arrows |
| 4 | Help cards · `mlt-help` | T2 s01 | **Can't find the right topic?** "We can help your team in Austria shortlist the Lunch & Learn topics that fit." · **Need a customised topic?** "We can tailor a topic to your business needs, industry context or audience." · **Ready to bring learning to your team?** "We can arrange a practical session for your team in Austria, onsite or online." (Columbia's lines; "onsite, virtual or hybrid" → the home page's "onsite or online") · **Explore Customised Corporate Training →** (`/customized-corporate-training-in-austria/`, page 80045) | Keep: 3 cards, icon + H3 + 2 lines, the centred button · Simplify: — · Add: cards 1 and 3 link to `#mlt-enquire` | 3 / 1 columns; icons: magnifier (blue, amber rays), ruler and pencil (coral, teal), calendar (blue) |
| 5 | At a Glance · `mlt-facts` | T2 s02 → **Columbia's** (choice 3) | pill "At a Glance", H2 "230+ Topics. Countless Learning Possibilities.", "Short sessions. Practical ideas. Flexible delivery." · **Topics** 232 practical, relevant talks · **Session length** 60 minutes, longer on request (the hub; the mock-up's "30–120 mins" is not published here) · **Delivery** Onsite or online (the home page) · **Presented by** Industry experts · **Locations** 40 cities across Austria (the leadership page's list) · **Reply time** Within 1 working day (the home page) · "How a lunch talk works": Pick a topic · Tell us about your team · We tailor the talk · Your team meets ("A 60-minute session, onsite or online, anywhere in Austria.") | Keep: Columbia's band as signed off · Simplify: the mock-up's 7-item strip goes; its "500+ Organisations Trained" and "50,000+ Professionals Trained" are published nowhere (question 4) · Add: — | deep navy band with BG-02; icons: book, clock, monitor, cap, map pin, chat |
| — | Get in Touch · `mlt-enquire` | T2 s03 | **Form card (Columbia's, choice 4):** H2 "Get in Touch" · "Let's talk about Lunch & Learn sessions for your team in Austria and how we can support its growth." · **form 81658** "Lunch Talks Hub Enquiry (Austria)" (our fields: Name · Email · Contact Number `at` · Message · Consent · reCAPTCHA; question 6) · privacy line without a link (no privacy page) · **Side card (Qatar's, the agent's pick, question 5):** H3 "We're Here to Help", "Tell us about your team and we'll help you choose the right Lunch & Learn topics." (the mock-up's), pill "We reply in less than 1 working day" · tiles **+65 6714 6663** (the hub's and the Contact page's) · contact@knowlesti.sg · austria.knowlesti.com (the mock-up's) · What happens next: Tell us your goals · We suggest topics · Book your session · trust line "232 lunch talks · 17 topic areas" (real counts; Qatar's "1,000+ satisfied clients" is not published here) · motto "Empowering Potential. Elevating Performance." (the mock-up's) | Keep: form left, help panel right, phone / mail / web rows, the motto · Simplify: the mock-up's 3 badges, bar chart and KTI mark → Columbia's form card and Qatar's side card (as Columbia dropped them) · Add: the reply pill, the steps | 2 / 1 columns; side card level with the form (U28) |
| — | Footer | (none drawn) | the site's own footer (`#colophon`, the global KTI footer), as the leadership page | — | — |

## Open questions (each with the default the build uses)
1. **Side card:** → **Columbia's photo card** (user, 2026-12-17). Was: **Qatar's** (default, the agent's pick: it has the mock-up's contact tiles and motto; head in deep
   navy, not Qatar's wine, which is the leadership page's colour) · or Columbia's photo card (IMG-03 over a navy foot) ·
   Greece's light card with a navy foot · Portugal's navy card (contact tiles, next steps, four talks as chips).
2. **H1:** "Lunch & Learn Talks in Austria" (default: the product's H1) · or the mock-up's "230+ Lunch & Learn Topics for
   Your Team in Austria". SEO title and breadcrumb follow it.
3. **Hero motif:** the mock-up's curved photo edge with the thin amber line and three navy dots (default) · or Columbia's
   swoosh in amber.
4. **Facts:** "60 minutes, longer on request" (the hub) for "30–120 mins"; "40 cities" and "1 working day" (Columbia's
   grid) for the unpublished "500+ Organisations" and "50,000+ Professionals" (default) · or real figures you send.
5. **The mock-up's 3 badges** (Fast Response · No Obligation · Tailored Solutions) over the form: dropped, as Columbia's
   form card (default) · or kept under the heading.
6. **Form:** **81658** "Lunch Talks Hub Enquiry (Austria)", imported 2026-12-17 (Columbia's 12858 localised: Austria has no
   leadership form; "Hub" because "Lunch Talk Enquiry (Austria)" serves the talk pages) (default) · or the mock-up's fields
   (Full Name, Email, "What Lunch Talk(s) are you interested in?", goals, consent). reCAPTCHA: the site's Forminator
   CAPTCHA keys are not checked yet (Stage 2 checks the form shows one).
7. **Stand-ins:** hero 1486 (the hub's lunch photo), At a Glance backdrop 80172 (Vienna, also on the leadership draft)
   (default) · or others you name.
8. **No FAQ, no map, no prices** (defaults: the mock-ups have none).
9. **Look against the leadership page:** navy, ice blue, pale gold and amber, no wine (default) · or another primary.
