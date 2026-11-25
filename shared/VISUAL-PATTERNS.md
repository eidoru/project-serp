# Visual patterns: what a finished KTI page looks like

Written 2026-11-20 from the **live, finished pages** the user listed: 27 *Customized Corporate Training* pages and
28 *Lunch Talk* pages across 28 country sites (URL lists at the bottom). This file describes the **family look** those
pages share, so any agent can:
- **recognise** which page type it is looking at and whether it looks "finished",
- **build** a new page that sits in the same family,
- **audit** a page (template, draft or live) against the pattern.

**What this is for (user, 2026-11-20): the overall visual language, not the contents.** It is not a strict guide the
builder has to follow. Use it for the *feel* (rhythm, header pattern, cards, buttons, photos, colour use). The
section headings, copy and card counts quoted below only show what the live pages happen to say; content still
comes from each project's checklist, the staging post or the template.

**How it fits with the rules.** This is a description of what the finished pages look like, not a new rulebook.
Where it disagrees with `shared/rules/*.md`, `products/*/rules/*.md` or a domain's
`DESIGN.md`, **those win**. Each domain still takes its *own* palette and motifs from its own templates
(`shared/rules/fidelity.md`): the patterns below are the shared skeleton, never a look to copy.

Reference screenshots (1440px desktop, scaled to 900px wide) are in `reference/visual/`:
| File | What it shows |
|---|---|
| `sheet-ct1.webp`, `sheet-ct2.webp` | 6 Customized pages side by side (Austria, Croatia, Mongolia · Nigeria, Tanzania, Malaysia) |
| `sheet-lt1.webp`, `sheet-lt2.webp` | 6 Lunch Talks side by side (Qatar, Seychelles, Austria · Croatia, Botswana, UAE) |
| `ct-<country>.webp`, `lt-<country>.webp` | each of those pages full length |
| `detail-ct-austria-top.webp`, `detail-lt-croatia-top.webp` | the top of one page of each type, readable size |

---

## 1. The shared family look (both page types)

**Page frame**
- The theme's own header (logo + menu: About Us · Contact Us · Corporate Courses · Customized Training · Lunch Talks)
  sits above the page and is never rebuilt. The page starts with the hero, full width.
- Content column about **1180–1240px**, centred. Section backgrounds run edge to edge.
- An **in-page footer** closes every page: dark navy (or the domain's darkest colour), 4 columns (KTI logo + one-line
  blurb · Quick links · Course categories · Contact with `contact@knowlesti.sg`), often a strip of the country's cities
  below.

**Rhythm**
- Light page. Sections **alternate white and one or two pale tints** (cream, sky, mint, blush, sand…), so no two
  neighbours share a background.
- **Exactly one or two strong, dark bands**: the closing CTA (city/landmark photo or the brand's dark colour, white text)
  and sometimes the enquiry section. Everything else is light.
- Generous but not huge spacing: roughly 48–64px between sections on desktop.

**Section header (the most recognisable pattern)**
1. **Eyebrow**: small UPPERCASE label, bold, letter-spaced (≈0.12–0.18em, 11–12px), in the accent colour, often
   with a short thin line after it ("PROGRAMME DESIGN ——"). **No section numbers.**
2. **H2**: big, dark navy, tight line-height, 1–2 lines. Often **one word or phrase in the accent colour**
   (usually the country name or a key phrase: "Lunch Talk in **Croatia**", "Teams **Explore Next**").
3. **Intro**: 1–2 sentences of grey body text, max ~70 characters a line.
4. Optional **decoration** on the right of the header: a fine line-art sketch of a local landmark or skyline, or a
   handwritten tagline. On new pages the sketch sits faintly behind the content and takes no space of its own (design rule U24).

**Typography**
- Body: **Inter** almost everywhere (15–17px, grey-navy).
- Headings use one of three personalities, chosen per domain:
  - **Serif** (Source Serif 4, Georgia fallback): Austria, Hungary, Mongolia, Colombia, Qatar, Japan… (classic, editorial)
  - **Geometric sans** (Plus Jakarta Sans, Manrope): Croatia, Finland, Belgium, Tanzania, Botswana… (modern, corporate)
  - Plain Inter bold: a few (Malaysia, Thailand, Vietnam).
- H1 ≈ `clamp(34px, 4.4vw, 56px)`; H2 ≈ `clamp(28px, 3.4vw, 44px)`.
- **Handwritten accent** (Caveat) for a short 2–4 word tagline near the hero or a section header
  ("People. Skills. A Brighter Austria."). About 1 in 3 domains use it. It is a motif, used lightly.

**Colour**
- Text: a deep navy (`#0f3355`, `#13284b`, `#0e2a4f`-type).
- **One brand accent** per domain that carries buttons, eyebrows and the accent word (maroon, red, teal, green,
  royal blue, gold…), plus **2–3 supporting colours** for icon rotation.
- Pale tints of those colours for section bands and card backgrounds.
- Seen palettes, for range only (never copy another domain): Austria maroon + teal + gold; Croatia navy + red + amber;
  Nigeria deep green; Tanzania royal blue + orange; Qatar maroon + gold; Seychelles teal + coral.

**Cards**
- White cards on tinted sections (or tinted cards on white), thin light border, **radius 8–14px**, soft shadow,
  quiet ~3px lift on hover.
- Icon at the top: **line icon in a tinted circle or rounded square**, colours **rotating** through the palette
  card by card. Title (bold, 1–2 lines) + 1–3 lines of grey text.
- Lists inside cards use coloured tick marks.
- Rows are always complete (3, 4, 5 or 6 across; 10 = 2×5).

**Buttons**
- Pairs, side by side: **solid primary** in the brand accent + **outlined or pale secondary**.
- Short labels, often UPPERCASE and letter-spaced, with a **→ arrow**. Pill or slightly rounded.
- Buttons outside the hero and CTA sit inside a **card band**: a full-width card with icon + short heading + one
  line + button ("Want real workplace examples? · See how we tailor it →").

**Photos**
- About **4 photos per page**: hero, one workplace photo beside a card grid, sometimes delivery/enquiry, and the CTA
  background. Everything else is icons, SVG or illustration.
- Realistic photos of **local professionals** (dress and faces matching the country) in modern offices, often with a
  **recognisable landmark or skyline** through the window or as the scene.
- The hero photo fills the right half and **fades into the background** on its left edge. No colour hazes over photos.
- Photos are often given shaped crops: arch, rounded corners, a curved swoosh along one edge.

**Maps**
- A flat, accurate map of the country (land tint, internal borders), **pins in brand colours**, labelled cities with a
  white halo, plus a **region-by-region list of cities** beside it. No sea or neighbour labels.

**FAQ**
- **Two-column accordion** of 10 questions, all closed, chevron or + on the right, thin dividers or small cards.

**Enquiry form**
- A white card on a tinted or dark section. Two-column fields (Name · Phone with country flag · Email · Company …),
  a large message box, consent checkbox, reCAPTCHA, full-width or left solid submit button, a one-line privacy note.
- Next to it, a text column or a side panel with short reassurance bullets and the email address.

---

## 2. Customized Corporate Training page

URL pattern `/customized-corporate-training-in-<country>/`. **11–12 sections, and the form comes third** (near the
top). The table shows the typical layout of each section; the quoted headings are examples from the live pages,
not required wording.

| # | Section (usual H2) | What it looks like |
|---|---|---|
| 1 | **Hero**: H1 *"Customized Corporate Training in [Country]"* | Eyebrow tagline, H1 (country often in accent), 2–3 line intro, buttons **Start your enquiry →** + **Browse corporate courses →**. Right: city/landmark photo or a local team, fading in. Optional handwritten tagline. A **strip of 4–5 format chips** overlaps the hero's bottom edge: *In-house · Live online · Blended · 1,500+ courses · Tailored to your team*. |
| 2 | *"Start with what you see at work"* | **4 speech-bubble quote cards** in 4 different pastel tints with big “ marks ("Our new managers need practical people skills…"), then a row of **3 promise cards**: *No training brief needed · Reply within one working day · Ask before you commit*. |
| 3 | *"What would you like your team to achieve?"* | **Enquiry section.** Left: heading, short line, a few bullets, often a shaped photo (arch/swoosh). Right: the white form card. Sometimes on a dark band or a photo background. |
| 4 | *"Three ways to build the right programme"* | **3 cards numbered 01 / 02 / 03**, each with its own tint and a small badge: *Run an existing course · Customise a course · Develop a bespoke programme*. |
| 5 | *"What we can fit to your team"* | **Tall photo on the left, 2×3 icon feature grid on the right** (Objectives · Examples · Activities · Roles and levels · Duration and format · Sequence and pathways). |
| 6 | *"A clear next step at every stage"* | **4-step timeline**: coloured numbered circles on a connecting line, short label + one line under each. |
| 7 | *"What does your team need to strengthen?"* | **Topic tiles, 2×4**: Leadership · Corporate Communication · Interpersonal Communication · Sales · Customer Service · Soft Skills · Personal Development · See all courses. Pastel tiles with an illustrated icon and *Explore courses →*. Some add a text list of other topics + a button. |
| 8 | *"Planning for several teams or sites?"* | Icon list on the left (multiple cohorts, different departments, pilot sessions, in-person/virtual/blended), **country map with pins** on the right, city list below. |
| 9 | *"What participants tell us"* / *"What clients say"* | **3 real review cards**: quote, course name, organisation, date, client logo. No stars. |
| 10 | *"Questions we are asked most"* | 10 FAQs, two columns. |
| 11 | CTA: *"Let us shape your team's next step"* / *"Shape the right programme for your team"* | **Full-width dark band** over a city photo (or a dark-brand panel), white heading, 2 buttons, sometimes small chips of benefits. |
| 12 | Footer | As in §1. |

**Background rhythm seen most often:** hero (light) → tint → white/form → tint → white → tint → white → tint → white →
tint → **dark CTA** → dark footer. Several domains use a fixed "cream / white / sky" rotation.

---

## 3. Lunch Talk page

URL pattern `/<topic>-lunch-talk-in-<country>/`. **13 sections, and the form comes last.** The content is about one
talk topic (on most sites "10 Ways To Overcome A Fear Of Networking"). As above, the table shows the typical layout;
the quoted wording is an example, not a requirement.

| # | Section (usual eyebrow → H2) | What it looks like |
|---|---|---|
| 1 | **Hero**: eyebrow *LUNCH TALK*, H1 *"[Topic] Lunch Talk in [Country]"* | Country in the accent colour, a **coloured 3-phrase tagline** ("Less pressure. Easier conversations. Real connections."), intro, buttons **Request this lunch talk →** + **Browse lunch talk topics**. Right: photo of local people networking in an office with a landmark view. Below: a **5-fact strip**: *30 to 120 minutes · Onsite, virtual or hybrid · All employee levels · Customisable · Delivered across [Country]*. |
| 2 | *About this lunch talk* | H2 + a paragraph, **"Commonly known as" pill chips**, then **3 cards with tick lists**: *Why it matters · Problems it addresses · Participants leave able to*. |
| 3 | *Framework* | **10 numbered cards, 2×5**, numbered badge on the top-left corner rotating colours, icon, title, one line. (Qatar: a 10-segment wheel beside the grid.) |
| 4 | *Flexible agenda. Practical learning.* → *"One Topic. Five Ways to Run the Session."* | **5 duration cards: 30 · 45 · 60 · 90 · 120 minutes**, 60 marked *Most popular*; often a 5-step flow under it (*Open → Understand → Practice → Discuss → Commit*). |
| 5 | *Who should attend?* | **5 audience cards** with icons (team members, managers, sales/client-facing, new joiners, leaders…). |
| 6 | *Workplace application* | **Photo on the left + 2×3 situation cards** (events, internal meetings, client meetings, conferences…), then a **card band** with a button. |
| 7 | *Delivery options* | **3 cards: Onsite · Virtual · Hybrid** with tick lists, then a thin feature strip (*Private corporate lunch talk · Flexible timing · Designed around your organisation*). |
| 8 | *Customisable for you* → *"Your team. Your context. Your examples."* | **5–6 option cards** (objectives, audience level, industry examples, scenarios, session length…), then a card band linking to the domain's **Customized page**. |
| 9 | *Locations* → *"[Topic] Lunch Talks Across [Country]"* | Country map with pins + region columns of cities, often a card band *Ask about delivery in your location*. |
| 10 | *Related lunch talks* → *"Six more…"* | **6 talk cards**, each with an illustrated header, title, line and *View lunch talk →*; then a card band *Not sure which topic is right?* + *View all lunch talk topics*. |
| 11 | *FAQ* → *"Questions [Country] Organisations Ask Before Booking"* | 10 FAQs, two columns. |
| 12 | CTA → *"Help Your Team Network With More Confidence"* | Full-width **dark or photo band**, 2 buttons. (Order FAQ → CTA or CTA → FAQ: both are live.) |
| 13 | *Get in touch* | A row of **3 promise chips** (*Fast response · No obligation · Tailored approach*), then the **form card + side panel** (*We're here to help* with format/scheduling/customisation bullets, and *Get in touch directly* with the email). |
| 14 | Footer | As in §1. |

---

## 4. Telling the two apart at a glance

| Signal | Customized Corporate Training | Lunch Talk |
|---|---|---|
| H1 | "Customized Corporate Training in [Country]" | "[Topic] Lunch Talk in [Country]" |
| Hero buttons | Start your enquiry · Browse corporate courses | Request this lunch talk · Browse lunch talk topics |
| Strip under hero | training formats (in-house, online, blended, 1,500+ courses) | talk facts (30–120 min, onsite/virtual/hybrid, levels) |
| Where the form is | **3rd section**, near the top | **Last section**, before the footer |
| Second section | 4 speech-bubble quotes "what you see at work" | About the talk + "Commonly known as" chips |
| Signature grids | 01/02/03 ways · 4-step timeline · 2×4 topic tiles · 3 real reviews | 10-card framework · 30/45/60/90/120 durations · 6 related talks |
| Length | 11–12 sections, ~6,300–8,800px tall at 1440px | 13 sections, ~7,600–11,600px tall |

---

## 5. Visual check: does this page look like part of the family?

A loose check of the look, not a pass/fail gate. Anything that stands out is worth a note in `review-notes.md`.
1. Starts at the hero (no rebuilt logo/menu), full width, sections edge to edge.
2. Sections alternate white / pale tints, with only the CTA (and maybe the enquiry) dark.
3. Every section has the eyebrow → H2 → intro header, with **no big section numbers**.
4. One accent colour for buttons, eyebrows and the accent word; icon colours rotate through 3–4 palette colours.
5. Cards contrast with their section, have even rows, and lift smoothly on hover.
6. Button pairs sit side by side; any other button is inside a card band.
7. About 4 photos, of local people/places, no colour overlays; the hero photo shows faces fully.
8. The map is accurate, with pins and a city list.
9. Exactly 10 FAQs in two columns.
10. The form is a white card (Forminator) in the right place for the page type, with the email `contact@knowlesti.sg`.
11. The in-page dark footer is present and localised.
12. The overall flow feels like §2 or §3 for its type (form near the top for Customized, at the end for Lunch Talks).

**FAQ count (user, 2026-11-20):** some older live pages have 12 or 20 FAQs. **Every new page has exactly 10**
(design rule D7). Leave the existing pages as they are unless the user asks.

---

## Sources (pages studied 2026-11-20)
- **Customized:** Germany, Japan, Laos, Hong Kong, Nigeria, Seychelles, Mauritius, Portugal, Mongolia, Czech Republic,
  Greece, Botswana, Tanzania, Montenegro, Costa Rica, Colombia, Austria, Belgium, British Virgin Islands, Hungary,
  Finland, Croatia, Malaysia, Switzerland, Thailand, Vietnam, Cayman Islands.
  `https://<site>.knowlesti.com/customized-corporate-training-in-<country>/`
- **Lunch Talks:** Qatar, UAE (Active Listening), Mongolia (Ability to Learn From Criticism), and the
  "10 Ways To Overcome A Fear Of Networking" page on all the sites above except Hong Kong.
- To refresh: re-run the screenshots at 1440px (headless Chrome full-page) and update this file and `reference/visual/`.
