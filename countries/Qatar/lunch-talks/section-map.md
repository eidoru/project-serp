# Section Map: 10 Ways to Overcome a Fear of Networking Lunch Talk in Qatar

Step 1 (Intake), 2026-11-18. **Approved by the user 2026-11-18 ("Approve, use defaults").** See *Answers* at the end.

- **Staging post:** 79666 · backup of its current content: `backups/backup-2026-11-18.html` (11,344 chars, exact copy)
- **Templates (design only):** `templates/template-1–5.png` (they show an "Active Listening" talk; that topic and copy are ignored)
- **Content basis (staging post):** H1, 2 intro paragraphs (Qatar business culture, Doha, lunchtime
  networking nerves), **10 Talk Objectives** (title + 1 line each), 2 sign-up paragraphs,
  "Duration: 60 minutes", fees (~~$1299.97~~ USD 679.97), contact@knowlesti.sg, an old **WPForms** form
  (id 87554) and a footer link to the hub.
- **FAQ source:** KTI's published FAQ for this same talk (Seychelles page, 10 Q&As), localised to Qatar.
- **Links found on the site:** hub `https://qatar.knowlesti.com/lunch-talks-in-qatar/` ·
  contact `/contact-us/` · privacy `/privacy-policy/` · about `/about-us/` ·
  corporate courses `/corporate-training-courses-in-qatar/` · LinkedIn
  `linkedin.com/company/knowles-training-institute/` · Facebook `facebook.com/KnowlesTrainingInstitute`.
  Customised training page: **not found** (Open question 3).

---

## The template's soul (applies to every section)

| Element | What we keep |
|---|---|
| Palette (hex approximate, fine-tuned at build) | Maroon `#7B1E3A` (primary, buttons, bands) · deep maroon `#5A1229` (hover/gradient) · navy `#14213D` (headings) · gold `#C9962B` (accent rule, bullets) · pale lavender-grey section tint `#F3F4F9` alternating with white |
| Icon rotation | maroon · royal blue `#1F4FA3` · gold · teal-green `#0F7B6C` · purple `#5B2A86`, in **solid circles with white line icons** (also the D4 hover-shadow colour) |
| Typography | Heavy, tight **serif** headings (bold transitional serif, e.g. Source Serif 4 700; check the site's fonts first) · clean sans body (Inter or the theme's sans) |
| Header pattern | `—— LABEL` small letter-spaced uppercase eyebrow (number removed, D1) → big heading → 1–2 sentence intro → **short gold rule** |
| Signature motifs | **Two-tone headings** (one line maroon, one navy) · **maroon diagonal corner triangles** at section edges (CSS `clip-path`, no images) · cards with a **maroon top-left corner bracket** |
| Buttons | Solid maroon + outlined maroon (hero, CTA); white + outlined-white on maroon bands |
| Dropped everywhere | Section numbers (D1), skyline/palm line-art, Islamic lattice patterns, logo/menu bar (U1), template emails |

**Photos: 4 in total** (fidelity.md). All other visuals are inline SVG/CSS.

| Slot | Section | Ratio | Description (staging topic, set in Qatar) | Stand-in |
|---|---|---|---|---|
| IMG-01 | 1 Hero | 3:2 | Qatari and expat professionals in Gulf/Western business attire chatting easily over a business lunch in a bright Doha office, West Bay towers through the window. One person mid-introduction, others smiling | chosen in Step 2 |
| IMG-02 | 6 Workplace | 4:5 | A Qatari professional confidently introducing herself to a new contact at a Doha industry event/reception, handshake or business-card moment, colleagues in soft focus | Step 2 |
| IMG-03 | 7 Delivery | 16:9 | A lunch talk in progress in a Doha meeting room: facilitator at a screen, a seated team with light lunch, a few joining on a video wall (hybrid feel). Never an empty room | Step 2 |
| IMG-04 | 11 CTA | 16:9 | Doha skyline at golden hour from the Corniche with a traditional dhow (right side; left half is covered by the maroon gradient + text) | Step 2 |

---

## 1. Hero `#lt-hero` ← Template 1 §01

**Content plan**
- Label: `LUNCH TALK`
- **H1 (only one on the page):** "10 Ways to Overcome a Fear of Networking **Lunch Talk in Qatar**" (topic in maroon, "Lunch Talk in Qatar" in navy, as in the template)
- Tagline (3 short phrases, new): "Feel prepared. Start conversations. Build real connections."
- Description (1 sentence, condensed from staging intro): "A practical corporate lunch talk that helps teams in Qatar replace networking nerves with confident, genuine conversations."
- Buttons: **Request This Lunch Talk →** (→ `#lt-contact`) · **Browse Lunch Talk Topics** (→ hub, new tab)
- 5 quick facts (checklist, replaces the template's): 30–120 minutes · Onsite / Virtual / Hybrid · All employee levels · Customisable · Delivered across Qatar

**Checklist gaps:** template facts ("Corporate Lunch Talk", "Practical Workplace Session") → replaced by the 5 required facts.
- **Keep:** text left ~45% / photo right ~55% bleeding to the top-right edge · white fact strip overlapping the photo's bottom · maroon diagonal corner bottom-right · gold rule under the tagline
- **Simplify:** the photo's white fade into the text becomes a CSS gradient; the arched/lattice décor is dropped
- **Add:** nothing beyond the checklist facts

**Layout:** 2 columns 45/55 → stacked on mobile (photo below text, D11 hides it on low-end devices). Fact strip: 5 items in a row with dividers → 2-col grid on mobile.
**Components:** 2 buttons · 5-item fact strip.
**Photo:** IMG-01 (3:2), `fetchpriority="high"`, `object-position` keeps faces in frame (D10).
**Icons:** clock (duration) · laptop-and-people (formats) · users (levels) · gear (customisable) · map-pin (Qatar).

## 2. What is this lunch talk about? `#lt-about` ← Template 1 §02

**Content plan**
- Label: `ABOUT THIS LUNCH TALK`
- Heading: "What overcoming a fear of networking **really means at work**"
- Definition (rewritten from staging paragraphs 1–2): networking fear is the nervousness many professionals feel about meeting new people, starting conversations and presenting themselves. It matters in Qatar because business here is relationship-led: lunches, events and introductions in Doha often open the door to partnerships, careers and clients.
- **Commonly known as** (5): Networking Confidence · Professional Networking Skills · Overcoming Networking Anxiety · Business Relationship Building · Confident Small Talk
- **3 cards × 4 points** (from the staging objectives, plus new wording):
  - *Why it matters:* builds a stronger professional network · opens doors to clients, partners and opportunities · strengthens your visibility and reputation · makes events and business lunches productive
  - *Problems it addresses:* nerves before events and introductions · not knowing how to start or end a conversation · awkward silences and self-doubt · contacts that go cold after the first meeting
  - *Participants leave able to:* introduce themselves with a clear personal pitch · start and sustain natural conversations · read and use body language with confidence · follow up and turn contacts into relationships

**Checklist gaps:** "Commonly known as" + cards' points are new (staging has none).
- **Keep:** intro left, 3 cards with coloured icon + title + gold bullets, "Commonly known as" as a framed panel of chips with coloured icons
- **Simplify:** the octagon frame → rounded panel with a maroon hairline border; skyline/palms dropped; the template's staggered card placement → an even 3-card row
- **Add:** a 4th point where the template card had 5 (checklist says 3–4)

**Layout:** row 1: definition (60%) + "Commonly known as" panel (40%); row 2: 3 equal cards. Pale tint section, white cards (D3).
**Icons:** lightbulb (Why) · target (Problems) · trophy (Participants) · chips: handshake, users, shield-calm, link, chat.

## 3. Framework `#lt-framework` ← Template 1 §03

**Content plan**
- Label: `FRAMEWORK`
- Heading: "10 ways to **overcome a fear of networking**"
- Intro (new): "Ten practical steps that take you from networking nerves to confident, genuine connections, at lunch, at events and online."
- **The 10 steps = the staging post's 10 Talk Objectives** (title + its 1 line, shortened to ~15 words):
  1 Understand the Power of Networking · 2 Cultivate Conversation Skills · 3 Navigate Cultural Nuances · 4 Develop a Personal Elevator Pitch · 5 Master Non-Verbal Communication · 6 Overcome Anxiety through Mindfulness · 7 Identify Common Networking Challenges · 8 Foster Genuine Connections · 9 Utilise Technology for Networking · 10 Create an Actionable Networking Plan
  (order: see Open question 1)
- Ring centre (5 words, new): Prepare · Connect · Converse · Follow up · Grow

**Checklist gaps:** none (10 numbered steps present).
- **Keep:** the **10-segment colour ring with icons and a maroon centre circle** (the template's most recognisable visual), text-left / ring-right
- **Simplify:** labels drawn around the ring with leader lines → ring carries only numbers + icons; the names and lines sit in a **numbered 2×5 card grid** below (stacks to 1 column on mobile). Ring = one inline SVG, scales cleanly
- **Add:** a 1-line description per step (template shows names only)

**Layout:** row 1: heading/intro 40% + ring 60% (ring centred above the grid on mobile, max 320px); row 2: 5×2 cards (2 cols tablet, 1 col phone).
**Icons (one per step):** rocket/growth · chat-bubbles · globe/handshake · id-badge/mic · body/eye · lotus/breath · warning-triangle · heart-link · smartphone-network · checklist-map. Ring colours rotate through the 5-colour palette twice.

## 4. Session formats `#lt-agenda` ← Template 2 §04

**Content plan**
- Label: `FLEXIBLE AGENDA. PRACTICAL LEARNING.`
- Heading: "A flexible lunch talk that **fits the working day**"
- Intro: "Choose 30, 45, 60, 90 or 120 minutes. Every option follows the same practical five-stage flow."
- **5 durations** (checklist names; 1 line each, written for this topic):
  - 30 *Awareness Boost*: why networking feels hard and three quick confidence wins · suits busy teams
  - 45 *Explore and Discuss*: the 10 ways plus a short pitch exercise · suits mixed teams
  - 60 *Apply and Practise* · **Most popular**: conversation starters and role-play in pairs · suits most teams
  - 90 *Deepen and Develop*: practice rounds, body-language feedback and follow-up plans · suits client-facing teams
  - 120 *Custom and Comprehensive*: a tailored workshop with personal networking plans · suits leaders and sales teams
- **5-stage flow:** Open · Understand · Practise · Discuss · **Commit** (1 line each, new, about networking)

**Checklist gaps:** template stage 5 "Apply" → **"Commit"** (checklist). Template durations show minutes only → add format name + line + "Most popular" badge.
- **Keep:** heading left + "Flexible durations" callout card right · maroon arrow tag "CHOOSE YOUR DURATION" · coloured clock icons per duration · **coloured chevron stage headers** with icon + description below
- **Simplify:** the single duration strip → 5 small duration cards (needed to hold name + line); chevrons stack vertically on mobile with flat ends
- **Add:** "Most popular" badge on 60

**Layout:** row 1: 60/40; row 2: tag + 5 duration cards; row 3: 5 chevron columns (1 col on phone).
**Icons:** clock ×5 (palette) · book-open (Open) · lightbulb (Understand) · gear (Practise) · users (Discuss) · target (Commit).

## 5. Who should attend? `#lt-audience` ← Template 2 §05

**Content plan**
- Label: `WHO SHOULD ATTEND`
- Heading: "Who gets the **most value** from this session?"
- Intro (new): "For anyone who meets new people for work, and anyone who would rather not. No networking experience needed."
- **5 groups (1 line each):** Team Members · People Managers · Sales & Business Development Teams · Customer-Facing Staff · New Joiners & Emerging Leaders
- Central message (optional, kept): "Confident connections create stronger careers"

**Checklist gaps:** none.
- **Keep:** heading/intro left, the 5 cards with large solid colour-circle icons around a **central message tile**
- **Simplify:** the hexagon hub with connector lines → a 3×2 grid where the middle tile is the central message (maroon tint); skyline dropped
- **Add:** nothing

**Layout:** intro 35% / grid 65% → grid 2 cols tablet, 1 col phone (message tile first).
**Icons:** users · user-tie · chart-up · headset · seedling/star · centre: users-group.

## 6. Workplace application `#lt-workplace` ← Template 2 §06

**Content plan**
- Label: `WORKPLACE APPLICATION`
- Heading: "Where networking confidence **changes the working day**"
- Intro (new): "The skills apply the very next day, wherever your team meets people in Qatar."
- **6 situations (name + 1 line, new):** Industry Events & Conferences · Business Lunches & Receptions · Client Meetings · Internal Events & Town Halls · Cross-Team Collaboration · Professional Follow-Ups (incl. LinkedIn, from staging objective 9)
- **Card band (D8):** "Want Real Workplace Examples?" + 1 line + button **See How We Tailor It** (→ `#lt-customise`)

**Checklist gaps:** template has no card band → added.
- **Keep:** one large photo carrying the section, 6 callout cards with coloured circle icons
- **Simplify:** cards floating over the photo with pin lines → photo left (45%) + 2×3 card grid right; pins dropped
- **Add:** card band

**Layout:** 45/55 → stacked on mobile. **Photo:** IMG-02 (4:5).
**Icons:** podium/badge · cup/plate · briefcase · megaphone · users-arrows · send/linkedin-style envelope · band: lightbulb-briefcase.

## 7. Delivery options `#lt-delivery` ← Template 3 §07

**Content plan**
- Label: `DELIVERY OPTIONS`
- Heading: "Run it where **your team works best**"
- Intro: "Onsite at your premises in Qatar, live online, or hybrid. Same practical session."
- **3 modes (description + 2–3 benefit ticks, new):**
  - Onsite: at your workplace or an arranged venue in Qatar · face-to-face practice · great for team bonding
  - Virtual: live online anywhere in Qatar · breakout-room practice · no travel
  - Hybrid: in-room and remote together · everyone practises · one shared experience
- Feature strip (optional, kept light): Private corporate session · Flexible timing · Designed around your organisation

**Checklist gaps:** benefit ticks missing in template → added.
- **Keep:** heading left / photo right with the **slanted (parallelogram) cut edges**, 3 columns with large solid colour-circle icons overlapping the photo's bottom edge
- **Simplify:** 3-photo collage (onsite / virtual / hybrid) → **one** photo (IMG-03) with the slanted edges
- **Add:** benefit ticks, feature strip

**Layout:** row 1: 40/60; row 2: 3 cards (1 col phone). **Photo:** IMG-03 (16:9).
**Icons:** users (Onsite, maroon) · laptop (Virtual, blue) · screen-and-people (Hybrid, gold) · tick ×.

## 8. Customisable for you `#lt-customise` ← Template 3 §08

**Content plan**
- Label: `CUSTOMISATION`
- Heading: "Shape the conversation **around your organisation**"
- Intro: "Every session is tailored to your goals, your people and the networking situations they really face."
- **5 options (checklist) with static slider bars + end labels:**
  - Business objectives (Awareness ↔ Behaviour change)
  - Audience level (Mixed ↔ Manager and above)
  - Industry examples (General ↔ Industry specific)
  - Real workplace scenarios (Typical ↔ Your own situations)
  - Session length & interaction (Shorter, guided ↔ Longer, highly interactive)
- **Card band:** "We'll Customise It for Your Team." + **Explore Customisation Options** (→ `#lt-contact`, same page, smooth scroll)

**Checklist gaps:** template's "Session duration" + "Interaction level" merge into one option, and "Industry examples" is added (checklist's 5).
- **Keep:** gear callout card top-right · 5 columns with coloured icon, title, **coloured static slider** with end labels, 1 line · framed panel with maroon corner brackets
- **Simplify:** sliders are static CSS bars, not inputs (layout-rules)
- **Add:** card band

**Layout:** 5 columns → 2+3 tablet → 1 col phone.
**Icons:** target · users · building/briefcase · scenario-chat · clock-sliders · callout: gears.

## 9. Training across Qatar `#lt-locations` ← Template 3 §09

**Content plan**
- Label: `LOCATIONS`
- Heading: "Fear of Networking **Lunch Talks across Qatar**"
- Intro: "Onsite at your premises, at a venue we arrange, or live online, anywhere in Qatar."
- **Map (main element):** inline SVG of Qatar from real borders, 20 pins at true positions, labelled
- **Location list by region (from the template, also in DOMAIN.md):**
  - Doha: Doha, West Bay, Msheireb, Al Sadd
  - Al Rayyan: Al Rayyan, Education City, Aspire Zone, Al Waab
  - Al Wakrah & Al Daayen: Al Wakrah, Mesaieed, Lusail, Al Kheesa
  - Al Khor & Al Shamal: Al Khor, Ras Laffan, Madinat ash Shamal, Al Ruwais
  - Umm Salal & Al Shahaniya: Umm Salal Mohammed, Al Shahaniya, Dukhan, Umm Bab
- **Card band (D8):** "Ask About Delivery in Your Location" (template's lone button → band) → `#lt-contact`

**Checklist gaps:** template's lone button breaks D8 → card band.
- **Keep:** text left / map centre / 5 region cards right with coloured pins + gold bullets
- **Simplify:** illustrated map → flat accurate SVG, pins coloured by region (legend = region cards); skyline dropped
- **Add:** card band

**Layout:** 30 / 35 / 35 → map above region cards on tablet, all stacked on phone.
**Icons:** map-pin (5 region colours) · band: location-chat.

## 10. Related topics `#lt-related` ← Template 4 §10

**Content plan**
- Label: `TOP 6 LUNCH TALKS FOR QATAR` (user, 2026-11-19; was "Related lunch talks")
- Heading: "Six essential talks for **every team in Qatar**" (2026-11-19)
- Intro: "Core workplace skills, from communication and emotional intelligence to stress, time, teamwork and leadership, each delivered as a practical, engaging lunch talk."
- **Top 6 Qatar lunch talks (user, 2026-11-19: chosen by Claude from the hub's "Lunch Talk Topics in Qatar" list,
  which is alphabetical with no ranking, so picked as the broadest-demand topics, one per skill area; all URLs checked 200):**
  1. Communication Strategies → `/communication-strategies-lunch-talk-in-qatar/` (chat)
  2. Emotional Intelligence → `/emotional-intelligence-lunchtime-talk-in-qatar/` (heart)
  3. Stress Management → `/stress-management-lunch-talk-in-qatar/` (lotus)
  4. Time Management → `/time-management-lunch-talk-in-qatar/` (clock)
  5. Teamwork and Team Building → `/teamwork-and-team-building-lunch-talk-in-qatar/` (users)
  6. Leadership and Influence → `/leadership-and-influence-lunch-and-learn-in-qatar/` (usertie)
- **Card band:** "Not Sure Which Topic Is Right for Your Team?" + **View All Lunch Talk Topics** (→ hub)

**Checklist gaps:** template has no card band → added.
- **Keep:** 3×2 card grid, each card with a maroon icon + serif title top-left, the **maroon corner bracket** and a maroon diagonal corner bottom-right
- **Simplify:** photo/3D art inside each card → tinted card with a large faded line-icon on the right (no photos); skyline photo in the header dropped. (SVG styles A/B/C only if you ask.)
- **Add:** "View Lunch Talk →" link line, card band

**Layout:** 3 cols → 2 → 1. **Icons:** handshake · sparkle/star · shield-user · body-pose · bow/etiquette (tie) · chat-strategy · band: compass.

## 11. Take the next step (closing CTA) `#lt-cta` ← Template 4 §12 (moved before the FAQ, D9)

**Content plan**
- Label: `NEXT STEP`
- Heading: "Confident networking starts with **one good conversation.**"
- Intro: "Bring the Fear of Networking Lunch Talk to your team and help your organisation in Qatar build stronger professional relationships."
- Buttons: **Request This Lunch Talk →** (→ `#lt-contact`) · **Browse All Lunch Talks** (→ hub)

**Checklist gaps:** none.
- **Keep:** full-width maroon band, gradient into the photo on the right, white serif heading, white + outlined-white buttons
- **Simplify:** nothing major
- **Add:** nothing

**Layout:** text 55% over the gradient / photo right 45% (photo behind the gradient on mobile, or hidden per D11). **Photo:** IMG-04 (16:9).

## 12. FAQ `#lt-faq` ← Template 4 §11

**Content plan**
- Label: `FAQ`
- Heading: "Before you book: questions **Qatar organisations** usually ask"
- **10 numbered questions** (checklist set; answers = KTI's published Seychelles answers, localised to Qatar):
  1. What is the 10 Ways to Overcome a Fear of Networking Lunch Talk?
  2. What will participants learn? (answer lists the 10 ways from §3)
  3. Who is this lunch talk suitable for? (groups from §5)
  4. What are the duration options? (30–120, 60 most popular)
  5. Can you deliver this onsite, virtually or in a hybrid format?
  6. Can the content be customised for our organisation?
  7. What is the ideal group size, and can you run multiple sessions?
  8. Can you deliver outside Doha? (cities from §9: Al Rayyan, Lusail, Al Wakrah, Al Khor, Dukhan…)
  9. How far in advance should we book?
  10. How do we request a proposal? (form or contact@knowlesti.sg, reply within one working day)

**Checklist gaps:** template has **20** questions → **10** (D7).
- **Keep:** white cards with **maroon numbered circle badges**, serif maroon question text, chevrons
- **Simplify:** list-left / answers-right tab layout → plain `<details name="lt-faq">` accordion in **2 columns (5 + 5)**, all closed, one open at a time
- **Add:** nothing

**Layout:** 2 cols → 1 col below 900px. **Icons:** chevron.

## 13. Get in touch `#lt-contact` ← Template 5 §13

**Content plan**
- Label: `GET IN TOUCH`
- Heading: "Start the conversation **with us**"
- Intro: "Tell us about your team and we'll recommend the right Fear of Networking session for you."
- **3 promises:** Fast Response (within 1 business day) · No Obligation · Tailored Recommendation
- **Form (right, ~60%):** label "Enquiry Form" + "Tell us about your lunch talk." + `[forminator_form id="<new ID>"]`
  with exactly the SOP fields (Name, Email, Phone +974, Team Size + "Others" specify, Message, Consent, reCAPTCHA, **Send Enquiry**) + privacy line → `/privacy-policy/`
- **Side panel (left, ~40%):** "Let's build stronger connections **in Qatar**" · **We're here to help:** delivery format, scheduling, customisation · **Get in touch directly:** contact@knowlesti.sg · qatar.knowlesti.com

**Checklist gaps:** template form fields (Organisation, Participants, Delivery format, Session length, "improve") → **not used** (SOP set only). Template email `contact@knowlestii.sg` → **contact@knowlesti.sg**.
- **Keep:** promises strip with 3 large coloured icons and dividers · tinted left panel + white form card with maroon left bar on its title · maroon 46px "Send Enquiry →" button · leading icons inside inputs (CSS only, if Forminator's markup allows)
- **Simplify:** the photo at the top (repeat of the hero) and the skyline photo in the side panel → dropped
- **Add:** "We're here to help" panel, privacy line

**Layout:** promises 3 cols (1 col phone) · panel 40 / form 60 → stacked.
**Icons:** clock-chat (Fast) · handshake (No obligation) · clipboard-gear (Tailored) · mail · globe · format/calendar/sliders in the help panel.

## + Global footer `#lt-footer` (D12, `rules/footer.md`)
4 columns (Brand + Follow Us · Quick Links · Course Categories · Contact Us), maroon accents, Qatar localisation.
Known URLs: LinkedIn/Facebook (above), `/contact-us/`, `/about-us/`, `/corporate-training-courses-in-qatar/`, hub.
Category URLs: looked up in Step 2.

## Removed from the old staging content (kept in the backup)
Old intro/sign-up paragraphs (reworded into §1–§2), "Duration: 60 minutes", fees, the **WPForms** form
(id 87554) and the bottom hub link line (the hub is linked from §1, §10 and §11 instead).

---

## Open questions (answered 2026-11-18: defaults approved)
1. **Framework order.** Keep the staging post's order of the 10 objectives, or reorder them into a
   fear-first flow (1 Power of Networking → 2 Anxiety & Mindfulness → 3 Common Challenges → 4 Elevator Pitch →
   5 Conversation Skills → 6 Non-Verbal → 7 Cultural Nuances → 8 Genuine Connections → 9 Technology →
   10 Action Plan)? *Recommendation: reorder; it reads more logically.*
2. **Fees.** The staging post shows ~~$1299.97~~ **USD 679.97**. The checklist has no price, and
   Seychelles shows none. OK to drop it?
3. **Customised training page.** I couldn't find one on qatar.knowlesti.com. Which URL should
   "Explore Customisation Options" (§8) point to? (Fallback: `/contact-us/`.)
4. **Theme footer.** Our in-page footer will sit above the Avada theme footer. Hide the theme footer
   on this page (Avada page option), or keep both? (footer.md says to ask.)
5. **Related talks.** OK with the 6 picked in §10? Note: the site also has a separate
   "Overcoming The Fear of Networking Lunch Talk in Qatar" page (`/overcoming-the-fear-of-networking-lunch-talk-in-qatar/`),
   which competes with this one for the same search terms. I left it out of §10. FYI only.

### Answers (user, 2026-11-18: "Approve, use defaults")
1. **Reorder** the framework into the fear-first flow above.
2. **Drop the fees.**
3. "Explore Customisation Options" → **https://qatar.knowlesti.com/customized-corporate-training-in-qatar/** in a new tab (user, 2026-11-18, final; replaces the earlier choice to scroll to the form).
4. **Keep the theme footer** (no OK to hide it was given). Our in-page footer sits above it; revisit in review.
5. The **6 related talks** in §10 are approved.

## Build status (Step 2, 2026-11-18)
- Built on staging post 79666 through Avada Builder (one 100%-width container → 1/1 column → Code Block).
  Exact pasted HTML: `staging-copy.html` (generator: `build-page.py`, run `python3 build-page.py staging-copy.html`).
- Editor changes, **not saved** (user clicks Update): page template 100% Width, title bar Hide.
- Forminator form **90291** embedded in §13.

| Slot | Section | Ratio | Stand-in (Media ID) |
|---|---|---|---|
| IMG-01 | Hero | 1:1 prompt (fills hero height on desktop, 4:3 on phones) | 90157 qatar-office-banner.webp |
| IMG-02 | Workplace | 4:5 | 90224 qatar-21st-century-skills-hero-doha-corniche-west-bay.webp |
| IMG-03 | Delivery | 16:9 | 87855 meeting-4784909_1280.jpg |
| IMG-04 | CTA | 16:9 | 90160 doha-waterfront-hero.webp |

## Final images (swapped in 2026-11-18)
| Slot | Media ID | File |
|---|---|---|
| IMG-01 | 90296 | fear-of-networking-lunch-talk-qatar-hero.webp (1600×1600) |
| IMG-02 | 90297 | fear-of-networking-lunch-talk-qatar-workplace.webp (1200×1500) |
| IMG-03 | 90295 | fear-of-networking-lunch-talk-qatar-delivery.webp (1600×900) |
| IMG-04 | 90294 | fear-of-networking-lunch-talk-qatar-cta.webp (1600×900) |
Alt text is in the page HTML and, since 2026-11-18, also in the Media Library alt field of all 4 images (from image-prompts.md).

## Changes after review (user, 2026-11-18)
- Order is now … Related → **FAQ → CTA** → Get in touch (overrides D9).
- §13 Get in touch: heading, intro, gold rule and 3-promise strip removed; only the "GET IN TOUCH" label stays.

## Step 5: SEO and featured image (set in the editor 2026-11-18; saved when the user clicks Update)
| Field | Value |
|---|---|
| SEO title | 10 Ways to Overcome a Fear of Networking Lunch Talk in Qatar (60 chars, Yoast width: good) |
| Focus keyphrase | fear of networking lunch talk |
| Meta description | Book the 10 Ways to Overcome a Fear of Networking Lunch Talk in Qatar: 30–120 minutes, onsite or online, to build networking confidence. (136 chars) |
| Breadcrumb title | 10 Ways to Overcome a Fear of Networking Lunch Talk in Qatar |
| Facebook + X image | hero, media 90296 |
| Featured image | hero, media 90296 (set via the `_thumbnail_id` form field, not the instant-save "Set featured image" button) |
Yoast SEO score 84 (green). Remaining red checks are copy-level: keyphrase not in the first paragraph, low keyphrase density, not in H2/H3 subheadings.
Note: the live post was updated at 14:18 from another editor with an older build and the Site Width template. The pane's editor holds the latest build and all settings.

## Published (2026-11-18, 16:40, by Claude at the user's explicit request)
- Update 1 published the final build + 100% Width + hidden title bar/theme footer + Yoast + featured image.
  Side effect: Avada showed the featured image as a big slideshow above the hero.
- Update 2 (~16:42) set "Show First Featured Image" = No; the slideshow is gone (checked live at 1440px, no sideways scroll).
