# Portugal · Lunch mother page · review notes

## Stage 2 · second build, 2026-12-08 · draft 9255 (sha 01558c0f3c350929)
Rebuilt from the ground up on the craft rules C1–C15 and rule U37 (`shared/rules/design-rules.md`; user: "rebuild with
the new commits in mind"), as the Mauritius lunch mother page was. The sections, words, talks and photos are as below;
what changed:
- **U37 (sections never all share one background):** hero (white → page colour) · area strip (plain: white tiles on the
  page colour, no band) · **library on a pale azulejo-blue floating panel** · help cards (plain, the azulejo corner
  faint at the top right; the old tinted box is gone) · **facts on a deep navy panel** (white discs with the mock-up's
  coloured icons, white figures) · **Get in Touch on a warm sand panel** (red roofs, limestone; the pale-blue "We're Here
  to Help" panel sits on it). Panels inset 24px (8px on phones), 32px corners (22px), 48px inside (32px). The check is in
  the builder (no two neighbours of the same kind).
- **C4 / C5:** gaps from 4·8·12·16·24·32·48·64 only; boxes 16px, controls 8px, panels 32px; one resting shadow and one
  tinted hover shadow on every lifted card.
- **C6:** boxes two deep at most: the "tell us" rows in the enquiry card are ruled lines, no longer boxes in a box in a
  panel.
- **C7:** buttons 52px, labels never wrap (checked at 320, 768, 1440, 1920). The help button keeps the mock-up's
  "Explore Customised Corporate Training" and drops "Corporate" (and the arrow, ≤420px) on phones. **The main enquiry
  button reads "Request a Proposal" everywhere** (`content-rules.md`): the hero's and the enquiry card's (was "Send an
  Enquiry").
- **C8 / C9:** `:focus-visible` ring (2px blue, 2px offset) on every link, button, select and linked card (Tab tested);
  active 1px down; transitions name their properties, one easing, 200ms; reduced motion: no smooth scroll.
- **C2 / C3:** `text-wrap:balance` on headings, `pretty` on paragraphs; intros 46–65ch; numbers kept with their units
  (`232 practical`, `90 minutes`, `1 working day`, the phone number); the facts' "mins" set smaller than "60–90" so the
  figure fits its column.
- **C11:** meaning icons are all SVG Style D (badges: paper plane, shield, set square; "tell us" rows: clipboard,
  people, map pin; contact discs: smartphone, envelope, globe as white glyphs on solid discs); UI glyphs (search, arrow,
  chevron, funnel, star) one 2px line family.
- **U14:** the count pill moved under the card title (it sat beside it), so every title keeps 2 lines and the 16 lists
  start level (two titles ran to 3 lines beside the pill).
- **Help cards:** every card links (section map: "the first card links to Get in Touch"): 1 and 3 → Get in Touch,
  2 → the Customized page (new tab), each with a short cue line.
- **Words** (`content-rules.md`): no machine-made words in our copy (the builder checks; the KTI tagline is the
  checklist's fixed line).

Saved: `kti.elPut` fc27994930501c37 → 07f29bd292a16ae9 → ae73732d0752982d (count pill under the title) →
12208a6966af3fb4 ("mins" smaller) → **01558c0f3c350929** (the help button's label in one piece). `kti.layoutAt` at
320 / 375 / 768 / 1440 / 1920 clean (no findings). Tested: the area tile (Productivity: 18 talks), a search
("conflict": 1 talk), the reset, the Tab ring; no button wraps at 320.

**Differs from the mock-ups on purpose (new):** the facts strip is a navy panel and Get in Touch a sand panel (the
mock-ups: pale bands, white) because of U37; the area strip has no band of its own; the count pill sits under the card
title.

### Still open (each with its default; the list below still holds)
5. **Section backgrounds** (U37): library pale blue · facts navy · Get in Touch sand (default) · or other colours you name.
6. **Enquiry button label** "Request a Proposal" everywhere (default) · or "Send an Enquiry" everywhere.
7. **Help card cues** ("Ask us for a recommendation", "See customised training", "Plan a session with us") (default) ·
   or the cards without links, as the mock-up.

## Stage 2 · first build, 2026-12-08 · draft 9255 (sha fc27994930501c37)
Built by `build-page.py` from the mock-ups' slices (no kti_mother); one Elementor HTML widget, no form, the site's own
footer. Checks: `check-page.py --no-form` OK · `kti.layoutAt` 320 / 375 / 768 / 1440 / 1920 clean (no sideways scroll,
spill, out-of-box, dead space, uneven rows or text starts) · one H1 · Yoast title, description (128 chars), keyphrase and
breadcrumb printed · all 235 page links answer 200 directly (one at a time; the report's parallel link check got 522s
from the site under load). By hand: an area tile (Productivity → its card with all 18 talks, scrolled to the library) ·
a search that finds a talk in another area ("storytelling" after a Productivity filter → Business Storytelling,
filter back to all) · the area filter (Finance) · "View all 25 topics" / "Show fewer" · the hero search ("feedback" →
the library) · the no-match message and its reset · talk links open in a new tab.

| Section | Mock-up | Verdict |
|---|---|---|
| Hero | T1 s01 | **matches**: pill, slab H1 on two lines, gold tagline, search with the orange button, two buttons, curved photo, azulejo tiles. *Differs on purpose:* no arrow in the hero buttons (design rule U32); "Request a Proposal" (no topic-list file) opens the Contact page; the intro says 60 to 90 minutes (the hub's), not 30–120 |
| Area strip | T1 s02 | **matches**: white icon tiles on a pale band, each area's colour. *Differs on purpose:* 16 tiles in 2 rows of 8 (no AI & Digital: no talk) |
| Library | T1 s03–s04 | **matches**: eyebrow, slab H2 with the count, search + filter, 3 columns of area cards with orange numbered circles, cream count pills, "View all n topics", the navy promo tile with the star and the Lisbon skyline. *Differs on purpose:* the promo tile is last and two columns wide (section map Q6); the talks are the hub's real ones, A–Z (the mock-up's are invented); cards with 6 or fewer talks (Customer Service, Finance) end with "Suggest another topic" (Contact page) instead of "View all"; the Filter is a drop-down of the 16 areas |
| Help cards | T2 s01 | **matches**: 3 white cards, big flat icons (gold people, teal gears, orange calendar), slab H3s, the centred navy button to the Customized page, the azulejo corner |
| Facts strip | T2 s02 | **matches**: 7 columns with rules, white icon circles, slab figures. *Differs on purpose:* published figures only (230+ topics, 60–90 mins, Onsite / Online / Blended, 500+ organisations, 10+ locations across Portugal: section map Q5) |
| Get in Touch | T2 s03 | **matches**: big slab heading, the 3 badges, the "We're Here to Help" panel (phone, email, the domain), the bar chart, the KTI mark and tagline, the skyline photo at its foot, the azulejo corner. *Differs on purpose:* **no form** (user, Build command): a card with three things to tell us and a **Send an Enquiry** button to `/contact-us/` (new tab) in the form's place; the panel's web line shows portugal.knowlesti.com (not www.knowlesti.sg) |

Not ours (seen on the page): the site footer's logo image is broken ("knowles logo"), and the Joinchat / Tawk.to chat
buttons sit over the page's lower right corner, as on every page of the site.

### Still open (each with its default)
1. **Contact link:** the buttons go to `/contact-us/`, because `/contact/` redirects to a lunch talk page on this site
   (default: `/contact-us/`; recorded in `DOMAIN.md` → Notes and the Lunch part).
2. **Promo tile photo:** its own slot IMG-03 with the same stand-in as IMG-02 (default: one Lisbon skyline image serves both at Stage 4).
3. **Cards with ≤ 6 talks** end with "Suggest another topic" → Contact page (default) · or no footer line.
4. **The site footer's broken logo** is the theme's, outside this page (default: left as it is; a site change needs your OK).
