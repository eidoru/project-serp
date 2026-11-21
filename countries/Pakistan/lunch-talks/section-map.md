# Section Map: 10 Ways to Overcome a Fear of Networking Lunch Talk in Pakistan

Step 1 (Intake), 2026-11-20. **Approved by the user 2026-11-20 ("Approve, use defaults").** See *Answers* at the end. First-page decisions: `../DOMAIN.md` (confirmed by the user 2026-11-20).

- **Staging post:** 81992 · backup of its current content: `backups/backup-2026-11-20.html` (11,412 bytes, exact copy, sha `e578f6b…`)
- **Templates (design only):** `templates/template-1–5.png`. They happen to show this same topic, but their copy is still
  only a guide to length and tone. The words come from the staging post and the checklist.
- **Content basis (staging post):** H1 "10 Ways To Overcome A Fear Of Networking Lunch Talk In Pakistan", an intro paragraph
  (networking-lunch nerves, Pakistan's business landscape, cultural nuances), a stray ChatGPT line ("I hope this introduction
  sets the stage… feel free to let me know", dropped), **10 Talk Objectives** (title + 1 line each), 2 sign-up paragraphs,
  "Duration: 60 minutes", fees (~~$1299.97~~ USD 661.00), contact@knowlesti.sg, an old **WPForms** form (id 84271) and a
  footer link to the hub.
- **FAQ source:** KTI's published FAQ for this talk (the Seychelles answers, as localised for Qatar), localised to Pakistan.
- **Links checked on the site (2026-11-20):** hub `/lunch-talks-in-pakistan/` (81879) · Customized
  `/customized-corporate-training-in-pakistan/` (84403) · privacy `/privacy-policy/` (3) · terms `/terms-conditions/` (13171) ·
  Top 6 talk pages (§10, all 200). Form: Forminator **84427**.

---

## The template's soul (applies to every section)

Already written up in `../DESIGN.md` (draft from the offline run, it matches these templates). In short:

| Element | What we keep |
|---|---|
| Palette | navy ink `#14243A` · orange `#D2612E` (primary buttons, pins) · teal `#1E8A72` · blue `#2F6BA8` · amber `#E0A030` · purple `#7B4A80` · cream / peach / sky section tints · **one dark navy band** (§7) |
| Icon rotation | orange → teal → blue → amber → purple, **solid colour circles with white line icons**, on cards **tinted in the same colour** |
| Typography | **Heavy, tightly tracked geometric sans** headings (Outfit 800, navy, single colour) · clean sans body (Nunito Sans) |
| Header pattern | coloured **dot + dotted line + UPPERCASE label** (the template's numbered circle without the number, D1) → big heading → 1–2 sentence intro |
| Signature motifs | (1) **two overlapping translucent speech-bubble circles with a dotted orbit and a dot** top-right of the headings · (2) **numbered colour circles joined by dotted lines** (framework, agenda flow) · (3) a faint ghost icon bottom-right of cards |
| Buttons | solid orange with "→" + navy-outlined white (hero, CTA) |
| Dropped everywhere | section numbers (D1), the logo/menu bar (U1), the template's own logo footer bar (the global footer replaces it, D12) |

**Photos: 4 in total** (fidelity.md). Everything else is inline SVG/CSS. Ratios are the slot shapes; the exact
ratio is fixed at the build and copied into `image-prompts.md`.

| Slot | Section | Ratio | Description (staging topic, set in Pakistan) | Stand-in |
|---|---|---|---|---|
| IMG-01 | 1 Hero | 4:3 | A Pakistani woman professional in a shalwar kameez with a lanyard, mid-conversation and smiling with a male colleague in a suit at a bright Karachi/Lahore business networking lunch; other guests in soft focus. Faces fully in frame on the left half | chosen in Step 2 (83823 / 82865) |
| IMG-02 | 6 Workplace | 4:3 | Pakistani professionals at an industry event or conference reception, one introducing herself over tea, a colleague joining the circle, event banner blurred behind | Step 2 |
| IMG-03 | 7 Delivery | 16:10 | A lunch talk in progress in a Pakistani office meeting room: facilitator by a screen, a seated mixed team with a light lunch, a few remote faces on the screen (hybrid feel). Never an empty room | Step 2 |
| IMG-04 | 12 CTA | 3:2 | Two Pakistani colleagues greeting each other warmly at a lunch reception, cups in hand, relaxed and confident | Step 2 |

---

## 1. Hero `#lt-hero` ← Template 1 §01

**Content plan**
- Label: `CORPORATE LUNCH TALK · NETWORKING CONFIDENCE` (as the template)
- **H1 (only one on the page):** "10 Ways to Overcome a Fear of Networking Lunch Talk in Pakistan"
- Tagline (3 benefit pills, as the template): Start Conversations · Build Confidence · Follow Up Naturally
- Description (1 sentence, condensed from the staging intro): "A practical corporate lunch talk that helps teams in Pakistan
  replace networking nerves with confident, natural conversations and lasting professional connections."
- Buttons: **Request This Lunch Talk →** (→ `#lt-contact`) · **Browse Lunch Talk Topics** (→ hub, new tab, U11)
- **5 quick facts** (checklist): 30–120 Minutes · Onsite / Virtual / Hybrid · All Employee Levels · Customisable · Delivered Across Pakistan

**Checklist gaps:** the template strip has 4 facts (60–90 min, private team session, formats, customisable) → the 5 required facts.
- **Keep:** text left / photo bleeding off the right edge with a soft cream fade · 3 floating badges on the photo (Meet · Connect ·
  Follow Up, joined by a dotted line) · 3 benefit pills with coloured icon circles · white fact strip overlapping the hero base
- **Simplify:** the KTI logo sign in the photo background is not reproduced (it is part of the photo) · badges hidden ≤900px
- **Add:** 5th fact, "Delivered Across Pakistan"

**Layout:** 2 columns ~50/50 → stacked; photo hidden ≤767px (decision 6). Fact strip 5 in a row with dividers → 2 columns → 1.
**Icons:** chat (pill 1) · bar-chart (pill 2) · users (pill 3) · users / chat / handshake (badges) · clock · laptop · users · gear · map-pin (facts).
**Photo:** IMG-01, `fetchpriority="high"`, `object-position` keeps faces in frame (D10).

## 2. What is this lunch talk about? `#lt-about` ← Template 1 §02

**Content plan**
- Label: `ABOUT THIS LUNCH TALK`
- Heading: "What This Lunch Talk Is Really About"
- Definition (from the staging intro, rewritten): fear of networking is the knot of nerves many professionals feel before
  meeting new people, starting conversations and presenting themselves. In Pakistan's relationship-led business culture,
  where introductions, business lunches and events in Karachi, Lahore and Islamabad open doors to clients, partners and
  careers, overcoming it is a practical workplace skill, not a personality trait.
- **Also commonly known as** (5 chips): Networking Confidence · Confident Business Networking · Overcoming Networking Nervousness ·
  Professional Networking Skills · Networking Without Pressure
- **3 cards × 4 points** (from the staging objectives, new wording):
  - *Why it matters:* relationships, visibility and opportunities start with conversations · opens doors to clients, partners and
    mentors · strengthens your professional reputation · makes events and business lunches worth the time
  - *What gets in the way:* overthinking and fear of rejection · awkward openings and silences · not knowing how to join or
    leave a group · contacts that go cold after the first meeting
  - *What participants take away:* a calm, natural self-introduction · easy conversation starters and questions ·
    confident body language · simple follow-up habits that build lasting relationships

**Checklist gaps:** none in the template (it has chips + 3 cards); points expanded to 4 per card.
- **Keep:** heading + speech-bubble motif top-right · pastel chips in the palette tints · 3 tinted cards with a solid icon circle,
  title, text and a ghost icon bottom-right
- **Simplify:** card text as a short 4-point list instead of one sentence
- **Add:** 4 points per card

**Layout:** heading/intro/chips full width; 3 equal cards (1 column ≤640px). Peach-tint section.
**Icons:** bar-chart (Why) · head-lightbulb (In the way) · diamond (Take away); ghost icons users · signpost · sprout.

## 3. Framework `#lt-framework` ← Template 1 §03

**Content plan**
- Label: `OUR FRAMEWORK`
- Heading: "10 Ways to Overcome a Fear of Networking"
- Intro (new): "Ten practical shifts that take your people from networking nerves to confident, genuine connections, at
  business lunches, events and online."
- **The 10 ways = the staging post's 10 Talk Objectives** (short title + ~10-word line), in the order of Open question 1:
  Understand the Psychology of Networking Anxiety · Build Confidence and Self-Assurance · Master the Art of Small Talk ·
  Develop Authentic Connections · Navigate Cultural Etiquette in Pakistan · Set Clear Networking Goals · Follow Up Effectively ·
  Manage Anxiety in the Moment · Use Confident Body Language · Treat Networking as a Continuous Journey

**Checklist gaps:** none (10 numbered steps).
- **Keep:** 10 white cards 5×2, **numbered colour circle** top-left, a dot + **dotted line** across the top joining the cards,
  line icon in the card colour, short title + line
- **Simplify:** the winding dotted path between rows → a straight dotted line per row (hidden when cards stack)
- **Add:** nothing

**Layout:** 5 → 3 → 2 → 1 columns (container queries). Sky-tint section.
**Icons:** brain · shield-check · chat-question · handshake · globe/people · target · mail · breath/leaf · person-pose · bar-chart-rising.

## 4. Session formats `#lt-agenda` ← Template 2 §04

**Content plan**
- Label: `FLEXIBLE AGENDA. PRACTICAL LEARNING.`
- Heading: "Flexible Agenda. Practical Learning."
- Intro: "Choose 30, 45, 60, 90 or 120 minutes. Every option follows the same practical five-stage flow."
- **5-stage flow** (checklist names; template look): 1 **Open** (what makes networking feel uncomfortable?) · 2 **Understand**
  (move from performing to having useful conversations) · 3 **Practise** (introductions, questions and finding common ground) ·
  4 **Discuss** (real situations: joining a group, keeping a conversation going, leaving gracefully) · 5 **Commit** (a personal
  action plan and follow-up habits)
- **5 durations** (checklist names, 1 line each for this topic):
  30 *Awareness Boost* (why networking feels hard + three quick confidence wins; busy teams) ·
  45 *Explore and Discuss* (the 10 ways + a short introduction exercise; mixed teams) ·
  60 *Apply and Practise* · **Most popular** (conversation starters and paired practice; most teams) ·
  90 *Deepen and Develop* (practice rounds, body-language feedback, follow-up plans; client-facing teams) ·
  120 *Custom and Comprehensive* (a tailored workshop with personal networking plans; leaders and sales teams)

**Checklist gaps:** template shows only **60 and 90 min** → 5 durations with names and a "Most popular" badge on 60.
Template stage names (Arrive & Reset… Follow Through) → the checklist's Open · Understand · Practise · Discuss · Commit.
- **Keep:** 5 flow cards with **numbered colour circles on a dotted line** and an icon each · duration cards tinted in their colour
  with a big "60 MIN" number and a solid clock circle
- **Simplify:** 2 wide duration cards → 5 smaller tinted duration cards in one row
- **Add:** 30 / 45 / 120 cards, format names, "Most popular" badge

**Layout:** flow 5 → 3 → 1; durations 5 → 3 → 1. Cream section.
**Icons:** tea-cup (Open) · head-lightbulb (Understand) · chat-bubbles (Practise) · users (Discuss) · checklist-tick (Commit) · clock ×5.

## 5. Who should attend? `#lt-audience` ← Template 2 §05

**Content plan**
- Label: `WHO SHOULD ATTEND`
- Heading: "Who Will Get the Most from This Session?"
- Intro (new): "Useful for anyone whose work depends on meeting people, from new joiners to senior leaders."
- **5 groups** (1 line each): Early-Career Professionals · Sales & Client-Facing Teams · Managers & Emerging Leaders ·
  Project & Cross-Functional Teams · Conference & Event Participants

**Checklist gaps:** intro added (template has none).
- **Keep:** 5 tinted cards in a row, icon on top, centred title + line
- **Simplify:** nothing
- **Add:** intro line

**Layout:** 5 → 3 → 2 → 1. Peach section. **Icons:** person-briefcase · handshake · users · nodes · calendar.

## 6. Workplace application `#lt-workplace` ← Template 2 §06

**Content plan**
- Label: `WORKPLACE APPLICATION`
- Heading: "Turn Learning into Real Conversations"
- Intro (new): "Where your team will use these skills the week after the talk."
- **6 situations:** Industry Events & Conferences · Client Meetings · Internal Networking · Business Functions & Social Events ·
  Partner & Supplier Relationships · After the Event (1 line each, as the template's tone)
- **Card band:** "Want Real Workplace Examples?" + one line + **See How We Tailor It** (→ `#lt-customise`)

**Checklist gaps:** no intro and no card band in the template → added (D8).
- **Keep:** large photo on the left bleeding to the edge · 2×3 tinted situation cards on the right with solid icon circles
- **Simplify:** nothing
- **Add:** intro, card band

**Layout:** photo 50% / cards 50% (photo exactly as tall as the grid, U13) → stacked; photo hidden ≤767px. Sky section.
**Photo:** IMG-02. **Icons:** users · briefcase · nodes · glasses-toast · handshake · mail; band: lightbulb.

## 7. Delivery options `#lt-delivery` ← Template 3 §07

**Content plan**
- Label: `DELIVERY OPTIONS`
- Heading: "Choose How Your Team Joins"
- Intro (new): "The same practical session, delivered the way that suits your organisation."
- **3 modes**, each with a line + **2–3 ticks**: **Onsite** (at your workplace anywhere in Pakistan; shared practice, organisation-specific
  scenarios) · **Virtual** (live online; dispersed teams across cities; interactive breakouts) · **Hybrid** (onsite and remote
  together; one shared session for distributed organisations)
- Feature strip (optional, from fidelity "Add"): Private corporate lunch talk · Flexible timing · Designed around your organisation

**Checklist gaps:** image of a lunch talk in progress (template has none) → IMG-03 · benefit ticks added.
- **Keep:** **dark navy band** with white heading, speech-bubble motif, 3 light tinted cards with solid icon circles and ghost icons
- **Simplify:** nothing
- **Add:** IMG-03 beside the heading/intro, tick lists, feature strip

**Layout:** row 1 heading/intro 55% + photo 45%; row 2 3 cards (1 column ≤640px); strip below. Photo hidden ≤767px.
**Photo:** IMG-03. **Icons:** building · laptop · users; ghost users · wifi · users.

## 8. Customisable for you `#lt-customise` ← Template 3 §08

**Content plan**
- Label: `CUSTOMISABLE FOR YOU`
- Heading: "Built Around Your People"
- Intro (new): "We shape every session around your goals, your people and the situations they really face."
- **5 options:** Your Goals (business objective) · Your Audience (audience level) · Your Workplace Situations (real scenarios) ·
  Your Industry Context (industry examples) · Your Interaction Level (session length & interaction)
- **Card band:** "Need Something More Specific?" + the template's line about deeper practice and a tailored programme +
  **Explore Customisation Options** → `/customized-corporate-training-in-pakistan/` (new tab, U18)

**Checklist gaps:** the template's band has no button → button added (D8, U18).
- **Keep:** 3 + 2 tinted option cards with solid icon circles and ghost icons · the wide lightbulb band · gear speech-bubble motif
- **Simplify:** nothing
- **Add:** intro, band button

**Layout:** 3 + 2 (6-column grid) → 2 → 1. Cream section.
**Icons:** target · users · chat-window · briefcase · sliders; band: lightbulb.

## 9. Training across Pakistan `#lt-locations` ← Template 3 §09

**Content plan**
- Label: `LOCATIONS`
- Heading: "Lunch Talks Across Pakistan"
- Intro (as the template): onsite at your workplace in major cities, or live online for remote teams.
- **Map** (main element): accurate SVG of Pakistan from geoBoundaries, provinces as pale land with white lines, orange pins at true
  positions: Karachi · Hyderabad · Quetta · Multan · Faisalabad · Lahore · Gujranwala · Islamabad · Rawalpindi · Peshawar
  (Islamabad–Rawalpindi as a close pair). No neighbour or sea labels (U6).
- **5 region cards:** Karachi & Sindh (Karachi, Hyderabad) · Lahore & Central Punjab (Lahore, Faisalabad, Gujranwala) ·
  Islamabad–Rawalpindi · Khyber Pakhtunkhwa (Peshawar) · South Punjab & Balochistan (Multan, Quetta)
- **Card band** (D8) replacing the lone button: "Ask About Delivery in Your Location" + **Ask About Your Location →** (→ `#lt-contact`)

**Checklist gaps:** the template's lone button → card band (D8).
- **Keep:** text left / map right · orange pins with white-halo labels · dotted orbit decoration · 5 region cards with landmark icons
- **Simplify:** the hand-drawn outline → real borders (`../pakistan-map.json`; Rawalpindi, Gujranwala and Hyderabad to be
  geocoded with `shared/tools/make-map-data.py` in Step 2)
- **Add:** card band

**Layout:** 45 / 55 → stacked (map full width). Region cards 5 → 3 → 2 → 1. Sky section.
**Icons:** Mazar-e-Quaid dome (Karachi) · Minar-e-Pakistan (Lahore) · Faisal Mosque (Islamabad) · Peshawar fort gate (KP) · mountains (South Punjab & Balochistan).

## 10. Related topics `#lt-related` ← Template 4 §10

**Content plan**
- Label: `TOP 6 LUNCH TALKS` (decision 5)
- Heading: "Keep Building Better Connections"
- Intro (new): "Six popular lunch talks that build on networking confidence, each a practical session for teams in Pakistan."
- **The template's 6** (all checked 2026-11-20, publish, HTTP 200; they now link to their own pages, not the hub):
  1. Active Listening → `/active-listening-lunch-talk-in-pakistan/` (81997)
  2. Body Language Basics → `/body-language-basics-lunch-talk-in-pakistan/` (82025)
  3. Assertiveness & Self-Confidence → `/assertiveness-and-self-confidence-lunch-talk-in-pakistan/` (82007)
  4. Presentation Skills → `/presentation-skills-lunchtime-talk-in-pakistan/` (82161)
  5. Innovation Lunch & Learn → `/innovation-lunch-learn-talk-in-pakistan/` (82114)
  6. Administrative Support → `/administrative-support-lunch-talk-in-pakistan/` (82001)
- **Card band:** "Not Sure Which Topic Is Right for Your Team?" + **Browse Lunch Talk Topics** (→ hub, new tab)

**Checklist gaps:** 1 line per card + card band → added.
- **Keep:** 3×2 cards, tinted header with a solid icon circle, title and a short coloured underline, card title below
- **Simplify:** the illustrated people in each header → a big faint line icon (no images, no image prompts)
- **Add:** 1-line description + "View Lunch Talk →" · card band

**Layout:** 3 → 2 → 1. Cream section. Cards open in a new tab (D5).
**Icons:** ear · users · bar-chart · presentation-board · lightbulb · gear; band: compass.

## 11. FAQ `#lt-faq` ← Template 4 §11 (template order, decision 3)

**Content plan**
- Label: `FAQ`
- Heading: "Questions Pakistan Organisations Ask Before Booking"
- **10 numbered questions** (checklist set; answers = KTI's published answers, localised to Pakistan):
  1. What is the 10 Ways to Overcome a Fear of Networking Lunch Talk?
  2. What will participants learn? (the 10 ways from §3)
  3. Who is this lunch talk suitable for? (groups from §5)
  4. What are the duration options? (30–120 minutes, 60 most popular)
  5. Can you deliver it onsite, virtually or in a hybrid format?
  6. Can the content be customised for our organisation?
  7. What is the ideal group size, and can you run multiple sessions?
  8. Can you deliver outside Karachi, Lahore and Islamabad? (cities from §9)
  9. How far in advance should we book?
  10. How do we request a proposal? (the form or contact@knowlesti.sg, reply within one working day)

**Checklist gaps:** template has **20** questions → **10** (D7).
- **Keep:** two columns, colour number circles rotating through the palette, chevrons, tinted answer box, speech-bubble motif
- **Simplify:** 10 + 10 → 5 + 5, `<details name="lt-faq">`, all closed, one open at a time
- **Add:** nothing

**Layout:** 2 columns → 1 ≤900px. Peach section.

## 12. Take the next step (closing CTA) `#lt-cta` ← Template 4 §12

**Content plan**
- Label: `NEXT STEP`
- Heading: "Make Networking Feel More Natural, Not More Forced"
- Intro: "Give your people in Pakistan practical ways to start conversations, make meaningful connections and approach professional
  networking with greater confidence."
- Buttons: **Request This Lunch Talk →** (→ `#lt-contact`) · **Browse Lunch Talk Topics** (→ hub, new tab, U11; the template says
  "Explore More Lunch Talks")

**Checklist gaps:** none.
- **Keep:** light sky band, text left, photo right with a soft fade, the hero's two buttons side by side (U10)
- **Simplify:** nothing
- **Add:** "in Pakistan" in the intro (checklist: name the country's organisations)

**Layout:** 55 / 45 → stacked; photo hidden ≤767px. **Photo:** IMG-04 (no colour overlay, U16).

## 13. Get in touch `#lt-contact` ← Template 5 §13 (decision 4: full header)

**Content plan**
- Label: `GET IN TOUCH`
- Heading: "Tell Us About Your Team"
- Intro: "Share a few details and our training team will get back to you with a tailored recommendation. It's quick, and there's no obligation."
- **Form card (left, ~65%):** `[forminator_form id="84427"]` with the SOP fields only (Name, Email, Phone with 🇵🇰 +92 default,
  Team Size + "Others" specify, Message, Consent, reCAPTCHA, **Send Enquiry →**) + privacy line → `/privacy-policy/`
- **Right column (~35%):** 3 tinted promise cards: **Fast Response** (within one business day) · **No Obligation** · **Tailored
  Recommendation** · then a **"We're here to help"** panel (delivery format · scheduling · customisation) with
  contact@knowlesti.sg · then the **mini-map card** ("Suitable for onsite, virtual and hybrid delivery across Pakistan")

**Checklist gaps:** template form fields (Organisation, Lunch Talk of Interest, Preferred Format, Location/City, Preferred Date,
"What would you like participants to improve?") → **not used**: the SOP form only (`products/lunch-talks/rules/form-notes.md`). The template has no
"We're here to help" panel → added.
- **Keep:** white form card, bold labels with red asterisks, leading icons inside inputs (CSS only, if Forminator's markup allows),
  full-width orange 46px submit · 3 tall tinted promise cards with big solid icon circles · mini-map card · speech-bubble motif
- **Simplify:** the template's logo + link bar at the bottom → the global footer
- **Add:** "We're here to help" panel, privacy line

**Layout:** 65 / 35 → stacked (promises first, then form). Cream section.
**Icons:** lightning (Fast) · users (No obligation) · diamond (Tailored) · map-pin (mini-map) · user · mail · phone · users · chat (inputs).

## + Global footer `#lt-footer` (D12, `rules/footer.md`)
4 columns (Brand + Follow Us · Quick Links · Course Categories · Contact Us), orange accents, Pakistan localisation. URLs from
`../DOMAIN.md` (LinkedIn, Facebook, hub, Customized page, privacy) and the Customized DOMAIN.md (Quick links, course categories).

## Removed from the old staging content (kept in the backup)
The stray ChatGPT line, the old intro/sign-up paragraphs (reworded into §1–§2), "Duration: 60 minutes", the fees, the **WPForms**
form (id 84271) and the bottom hub link line (the hub is linked from §1, §10 and §12 instead).

---

## Open questions
1. **Framework order.** The staging post lists the objectives as 1 Psychology of anxiety · 2 Confidence · 3 Small talk ·
   4 Authentic connections · 5 Cultural barriers · 6 Goals · 7 Follow-up · 8 Managing anxiety · 9 Body language · 10 Continuous
   journey. Keep that order, or reorder into a before → during → after flow: 1 Psychology of anxiety → 2 Managing anxiety →
   3 Confidence → 4 Goals → 5 Small talk → 6 Body language → 7 Cultural etiquette → 8 Authentic connections → 9 Follow-up →
   10 Continuous journey? *Recommendation: reorder (Qatar did the same).*
2. **Fees.** The staging post shows ~~$1299.97~~ **USD 661.00**. The checklist has no price and Qatar dropped it. OK to drop it?
3. **Hero eyebrow.** Keep the template's two-part label "CORPORATE LUNCH TALK · NETWORKING CONFIDENCE", or the checklist's plain
   "LUNCH TALK"? *Recommendation: the template's label (it still says lunch talk).*
4. **FYI:** the site also has "Overcoming The Fear of Networking Lunch Talk in Pakistan" (82152) and "Networking Outside the
   Company" (82147), which compete with this page for the same searches. Not linked from §10. Nothing to do now.

### Answers (user, 2026-11-20: "Approve, use defaults")
1. **Reorder** the framework: Psychology of anxiety → Managing anxiety → Confidence → Goals → Small talk → Body language →
   Cultural etiquette → Authentic connections → Follow-up → Continuous journey.
2. **Drop the fees.**
3. Hero label: the template's **"CORPORATE LUNCH TALK · NETWORKING CONFIDENCE"**.
4. FYI only, nothing to do.

## Build status (Step 2, 2026-11-20)
- `build-page.py` (new, restyled from Qatar's) → `staging-copy.html`, pasted into staging 81992 (one Code Block), **Preview Changes only**.
- Page options set in the editor (saved on Update): 100% Width · title bar No · Show First Featured Image No · footer widgets/copyright No.
- Stand-ins: IMG-01 / IMG-03 → 83823, IMG-02 / IMG-04 → 81898. Form `[forminator_form id="84427"]`.
- Not done: Forminator leading icons inside inputs (template look; skipped, CSS can't add them cleanly to Forminator's markup).

## Final images + SEO (Step 5, 2026-11-20; saved only when the user clicks Update)
| Slot | Media ID | File | Focal point |
|---|---|---|---|
| IMG-01 | 84432 | fear-of-networking-lunch-talk-pakistan-hero.webp (1600×1200) | 58% 32% |
| IMG-02 | 84433 | …-workplace.webp (1600×1067) | 55% 30% |
| IMG-03 | 84431 | …-delivery.webp (1600×1000) | 50% 50% |
| IMG-04 | 84430 | …-cta.webp (1600×900) | 75% 25% |
- Alt text from `image-prompts.md` in the page HTML (the Media Library alt fields are still empty).
- Yoast (via `yoast-seo/editor`): SEO title = H1 "10 Ways to Overcome a Fear of Networking Lunch Talk in Pakistan" · focus keyphrase
  "fear of networking lunch talk" · meta description (134 chars) "Book the 10 Ways to Overcome a Fear of Networking Lunch Talk in
  Pakistan: practical tips that help teams network with real confidence." · breadcrumb title = H1 · Facebook + X image = 84432.
- Featured image `_thumbnail_id` = 84432 (hidden field, not the instant-save button) · Show First Featured Image = **no** ·
  template 100% Width · title bar no · footer widgets/copyright no.
