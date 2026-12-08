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
