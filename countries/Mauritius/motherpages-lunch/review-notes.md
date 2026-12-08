# Mauritius · Lunch mother page · review notes

## Stage 2 · 2026-12-08 (draft 31356, sha 6f728c020492d278)
Compared with the mock-up slices (`templates/sections/`) at 1440. Report: `kti.layoutAt` at 320 / 375 / 768 / 1440 /
1920 clean (no sideways scroll, nothing too wide, no spill, out-of-box, dead space, form-side or text-start findings).

| Section | Verdict | Notes |
|---|---|---|
| Hero | matches | turquoise pill, H1 on two lines (the approved H1, not the mock-up's "100+ … for Your Team"), orange tagline, search with the square navy button, two buttons, the photo to the page edge with a slanted left edge. **Differs on purpose:** no arrow / download icons in the hero buttons (design rule U32); the second button is "Request a Proposal" → Get in Touch (open question 3) |
| Area strip | matches | one white panel, bright Style D icons over short names; **differs on purpose:** 2 rows of 8 (16 areas, no AI & Digital) |
| Library | matches | 4 × 4 white cards, icon + title + coloured count pill, orange numbers, 6 talks each, "View all n topics" opens the list in place; the promo as a full-width deep-navy band with the gold star, rule and turquoise wave (open question 4). **Differs on purpose:** two card titles shortened so every title of a row keeps two lines (U14): *Feedback & Hard Conversations* (catalogue: Feedback & Difficult Conversations) · *Projects & Business Skills* (Project Management & Business Skills); Customer Service and Finance (≤ 6 talks) end with "Suggest another topic" → Get in Touch |
| Help cards | matches | 3 white cards with tinted icon discs, the navy button to the Customized page. **Differs on purpose:** the cards and button sit in a pale aqua tray (design rules D8 and U29: a button in a card band, white cards need a second cue); cards 1 and 3 link to Get in Touch |
| Facts strip | matches | 7 columns with rules, solid colour circles with white icons (yellow darkened to `#C98A06`, U35). Published figures only: 230+, 30–120 mins, Onsite / Virtual / Blended, 500+ Organisations, 10+ Locations (open question 5) |
| Get in Touch | matches | form card with the three badges in a row and form 31355 (our fields win: Name · Email · Contact Number +230 · Message · Consent · reCAPTCHA · "Submit enquiry"); the pale aqua panel with green contact discs, the bar chart, the KTI mark and tagline, and the Port Louis strip 22287 at its foot (open question 6). Both columns end level (U28). The mock-up's "knowlessti" typo is fixed |

**Differs on purpose (checker findings):**
- `filterSizes`: a filtered card shows all its matching talks, so card heights change between filter states (the
  checklist: a search lists the matching talks under each card).
- `sectionPadding` varies (hero 40/44, areas 8/24, library 24/48, help 48/24, facts 24/48, enquiry 40/48): the
  mock-ups stack the white panels closely (strip under the hero, facts under the help cards).
- Link check: the report's burst of 232 requests got Cloudflare **522** on 197 talk links; rechecked one at a time
  (3 at once, 400 ms apart), see the audit log.

## Still open (each with its default; settled by the sign-off unless the user says otherwise)
1. Fonts: Plus Jakarta Sans 800 headings + Inter body (DESIGN.md default; not measured against the mock-up by U31).
2. The two shortened card titles (above) · or the full names on three lines.
3. The help cards' aqua tray (D8 / U29) · or the mock-up's cards straight on the page.
4. Stand-ins 22378 (hero) and 22287 (panel strip) until Stage 4.

## Stage 2 · second build, 2026-12-08 (draft 31356, sha 2ef39a4ce2c3b728)
Rebuilt from the ground up on the craft rules C1–C15 (`shared/rules/design-rules.md`, user 2026-12-08); the sections,
words and look above are unchanged. What the rules changed:
- **C4 / C5:** spacing from 4·8·12·16·24·32·48·64 only; sections 24px (hero 48, library top 32, enquiry 32/48, help band
  48); one box radius (16), controls 8, pills 6; one resting shadow and one tinted hover shadow on every lifted card.
- **C6 / U29 / D8:** the help cards' box-in-a-section became a full-width aqua band holding white cards and the button.
- **C7 / C14:** buttons 52px, labels never wrap (checked at 320, 768, 1440); the help button is "Explore Customised
  Training" (the mock-up's longer label wrapped at 320); inputs 50px with 16px text, submit 52px.
- **C8 / C9:** `:focus-visible` ring (2px blue, 2px offset) on every link, button, select and linked card (Tab tested);
  active 1px down; transitions name their properties, one easing (`cubic-bezier(.2,.7,.2,1)`), 200ms; reduced motion
  turns the smooth scroll off.
- **C2 / C3:** list text 15px, card titles 19px; `text-wrap:balance` on headings, `pretty` on paragraphs; intros
  52–65ch; numbers kept with their units (`232&nbsp;practical`, `30–120&nbsp;mins`, `1&nbsp;working day`).
- **C11:** meaning icons are all SVG Style D (the badges' bolt → paper plane; the contact discs' line icons →
  smartphone, envelope, globe); UI glyphs (search, arrow, chevron, funnel) one 2px line family.
- **Get in Touch:** form column 1.25 : 1; badge icons above their titles, so "Tailored Solutions" keeps one line.
- **Words** (`content-rules.md`): no machine-made words in our copy (the builder checks); the third help card's line is
  now "Let's plan a lunch & learn session that fits your team's week." (was "…delivers real value at work").

**Differs on purpose (checker findings):**
- `textStarts .mlt-wrap 19px` at 1440 / 1920: the form card and the help panel beside it. "Get in Touch" is larger than
  "We're Here to Help", as in the mock-up, so their first lines start at different heights.
- `filterSizes` and the section padding, as above.

**Still open** (each with its default):
1. Fonts: Plus Jakarta Sans 800 + Inter (not measured by U31).
2. The two shortened card titles · or the full names on three lines.
3. The help band (full-width aqua) · or the mock-up's cards straight on the page.
4. The help button "Explore Customised Training" · or the mock-up's "Explore Customised Corporate Training" (wraps at 320).
5. The KTI mark's tagline "Empowering Potential. Elevating Performance." keeps two words the content rules list (it is the
   checklist's fixed line) · or drop it.
6. Stand-ins 22378 and 22287 until Stage 4.
