# Lunch Mother Page — Content Checklist (own mock-ups, from 2026-12-08)

**Source: the lunch mother page's own template images** (user, 2026-12-08: *"Moving forward, the Lunch Talks Mother
Pages will no longer rely on the Leadership and Corporate Mother Pages for its template. Instead, we will use template
images that is purely for the Lunch Talks Mother Pages."*). Written from the Portugal and Mauritius mock-ups (two images
each, the same six sections; Portugal is the first domain). Every new domain's page holds these sections, in this order,
in the look of **its own** mock-ups (`P/templates/`). Pages built before 2026-12-08 (Nigeria, Seychelles) keep the
leadership-based checklist: `lunch-mother-checklist-v1.md`.

- Placeholders: `[Country]` · `[N]` = the real number of talks · `[K]` = the number of areas shown
  (`P/talk-catalogue.md`) · `[N+]` = `[N]` rounded down to a ten with "+" (232 → "230+"), where the mock-up says "100+".
- Ids `mlt-<name>` in the `.mlt-page` wrapper; one H1 only. No section numbers.
- **Talks are real:** every talk named on the page is a talk page of the domain, linked (`P/talk-catalogue.md`).
- **Proof is real** (`shared/rules/content-rules.md` → Honesty): every figure the mock-up shows (talk count, minutes,
  organisations, professionals) is replaced by the domain's own published figure, or the item is replaced. **No prices**
  unless the user asks. Spelling: the domain's.
- **Areas:** the mock-ups' 17 (`tools/hub-talks.py --areas mockup`): Leadership · Communication · Feedback · Networking ·
  Productivity · Learning · Mindset · Well-being · HR & Workplace · Project Mgmt · Sales · Compliance · Creativity ·
  Technology · AI & Digital · Customer Service · Finance. An area with no real talk is left out (Portugal: AI & Digital).
- **No FAQ, no map, no testimonials** (the mock-ups have none; `shared/rules/fidelity.md` → Section set). The
  checkers' 10-FAQ rule does not apply to this product (a Stage 2 tool option, 2026-12-08).

| # | id | Section (mock-up) | Must contain |
|---|---|---|---|
| 1 | `mlt-hero` | **Hero** (template 1, top) | pill eyebrow "Lunch & Learn Topic Directory" · **H1** (the job guide → H1) · tagline "Short. Relevant. Impactful." (highlight colour) · 2–3 line intro (the domain's real durations) · a **search box** over every talk (results in the directory, §3) · buttons **Explore All Topics** (→ `#mlt-topics`) and a second button (the mock-up's "Download Topic List" only when a real file exists, else the job guide's default) · hero photo with the mock-up's shape (rounded, curved edge) · the domain's motif (Portugal: azulejo tile corner) |
| 2 | `mlt-areas` | **Area strip** (template 1, icon tiles) | one tile per area shown: icon (SVG Style D, the area's colour) + short name; each opens that area in the directory (§3); tiles in even rows (wrap on tablets, a scrolling row or 2-column grid on phones) |
| 3 | `mlt-topics` | **The library** (template 1, "All Lunch & Learn Topics") | eyebrow "Explore the library" · H2 "All Lunch & Learn Topics ([N])" · one line "Browse topics by capability, business challenge or workplace need." · search within topics + an area filter · **one card per area**: icon, area name (2 lines max), count pill "[n] Topics", the area's first 6 talks numbered (real, linked), "View all [n] topics →" opening the area's full list in place · a **promo tile** ("[N+] Topics. Countless Learning Possibilities." + "Short sessions. Practical ideas. Flexible delivery.", the domain's landmark photo or art) · every card the same size in a row; a search shows the matching talks (and a no-match message with a reset) |
| 4 | `mlt-help` | **Help cards** (template 2, top) | 3 cards: *Can't find the right topic?* (we help you find one) · *Need a customised topic?* (tailored content, examples and activities) · *Ready to bring learning to your team?* (help to plan and run a session); each an icon + H3 + 1–2 lines · one centred button **Explore Customised Corporate Training →** (the domain's real Customized page) |
| 5 | `mlt-facts` | **Facts strip** (template 2, icon row) | 7 items, icon in a white circle + a big figure or short phrase + a label, divided by thin rules: [N+] engaging topics · the hub's durations · onsite / virtual / hybrid (as the domain publishes) · presented by industry experts · practical & relevant · two **published** figures of the domain (e.g. "500+ organisations trained" from its home page); an unpublished figure is replaced, never shown |
| — | `mlt-enquire` | **Get in Touch** (template 2, form + panel) | H2 "Get in Touch" · 3 badges (Fast Response · No Obligation · Tailored Solutions) · the domain's **lunch form** (Forminator; our fields win over the mock-up's) · beside it the **"We're Here to Help"** panel: 2–3 lines · phone (the domain's real number: the one its hub shows), `contact@knowlesti.sg`, the domain's own address (never knowlesti.sg) · a growth-chart graphic (SVG) · the KTI mark + "Empowering Potential. Elevating Performance." · the domain's skyline photo along the panel's foot · the motif corner |
| — | — | **Footer** | the site's own footer where it is the global KTI footer (Elementor sites); Avada sites: the in-page global footer (`shared/rules/footer.md`) |

## Photos (2, `shared/rules/fidelity.md`)
Hero (IMG-01: a team at a lunchtime talk, food on the table, a city view behind) · the help panel's skyline strip
(IMG-02: the domain's city, no people). The promo tile's landmark is SVG / CSS art or IMG-02's file reused. Icons are
inline SVG (SVG Style D, `shared/icons/`). Photos hidden on phones ≤767px where the mock-up's layout allows.

## SEO
Yoast SEO title = H1 · keyphrase "lunch talks in [Country]" · meta description 120–140 characters with the keyphrase
and the real talk count · breadcrumb = H1. The draft carries them; the push leaves the live page's own Yoast title unless
the user says otherwise (its description and keyphrase are added, as on the other mother pages).
