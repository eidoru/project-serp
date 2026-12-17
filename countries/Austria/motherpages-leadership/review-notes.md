# Austria · Leadership mother page · review notes

Draft 81528 (preview https://austria.knowlesti.com/?page_id=81528&preview=true); live 79330 untouched.

## Tweaks 1 · 2026-12-17 (session *MP Leadership Training · Tweaks 1*)
The user's 13-item list (layout and styling; copy only where an item says so). No tweak had been saved on the draft, so
the list went into `build-page.py` and the build was re-put on the draft (`kti.elPut`, expectSha 3d47fa0fa745530c), then
checked and corrected in three more re-puts (side-card widths, a second title step for phones, card columns at 1024).
Final sha **c2071ac502a931ea**. Widths: ~1200 = the ≤1180 container rules start at 1180, ~992 = the ≤1000 rules, ~600 = the ≤767 phone rules.
1. **Hero:** the photo runs to the screen's right edge (`margin-right: calc(-1 * (max(0px, (100cqw - 1240px) / 2) + 32px))`,
   the section already clips) and the full row height (`align-self: stretch`, `min-height: min(80vh, 680px)`); 12px white
   card border on the three inner sides, 18px left corners, cover, centred; the gold frame (`::before`, 20px radius) peeks
   out 24px left, top and bottom; the second gold shape dropped; the ribbon `z-index: 3`; `loading="eager"
   fetchpriority="high"`; alt stays empty (decorative, as built). ≤1000: photo under the copy, still flush right, 16:9.
   Phones: hidden (the D11 1×1 GIF, as before).
2. **Card bands:** gold diagonal and its 12 % / 9 % text indent removed (and the phones' gold top border, its stand-in);
   padding 22px 28px. Instances: §3 "Not sure which course fits the problem?", §9 "From Knowledge to Capability",
   §13 "Not sure which format fits?", §20 "Still have a question?".
3. **Directory:** `--area-accent` / `--area-tint` per area; the open area 8 % of its accent (fallback hex), border 20 %;
   closed rows white. Leadership Foundations wine `#8E192A` · Core Leadership Skills teal `#1F6F72` · Strategy &
   Transformation gold `#B8862E` · People & Culture wine `#8E192A` · Enterprise Leadership teal `#1F6F72`.
4. **Paths:** "Senior Leaders & Executives" → "Senior Executives"; shared `.ml-t1` (one line, the script steps the size
   down 10 %, on phones ≤480 20 %, before the ellipsis) and `.ml-d3` (3 lines, min-height 3 lines); cards stretch.
5. **Legend:** pill above its line (column, gap 8px), lines clamped to 2 (`.ml-d2`); label left and 3 groups side by side
   down to ~992; stacked on phones.
6. **Compare:** the corner cell reads "Compare" on the row labels' tint `#EEF5F5` in their type.
7. **Journey:** the head now spans the width; one row: timeline | The Outcomes (aligned with the cards' tops, same
   height); stage lines clamped to 3; list tightened (14px, 4px rows). **Could not make the cards set the height:** the six
   outcomes need 311px at 1440 even tightened and with a wider column (2.2fr : 1fr), the 3-line cards 195px, so the cards
   stretch to the Outcomes card (contents centred) rather than clip text.
8. **Skills:** "Lead Change and Create Impact" → "Drive Change and Impact"; `.ml-t1` on the six titles (no wrap; step
   down before the ellipsis; no title ends in an ellipsis from 375 to 1920).
9. **Local:** one row 58 / 42 (gap 32): cards 2 × 2 + the two fact tiles left, the map right, centred, scaled to its column,
   the swoosh tucked under it; section padding 72 → 52px. ≤1000 one column (cards, facts, map ≤620px); phones: cards one
   column, map full width, then the facts.
10. **Delivery:** head spans the width; one row: steps (2.2fr) | What You Can Expect (1fr); stage lines clamped to 3; the
    card tightened (12px padding, 4px gaps, 14px items): it fits the 211px the cards set, no text cut.
11. **Custom five:** lines clamped to 2 with a 2-line min-height; all fit in 2 lines as written: **no wording changed**.
12. **Related:** card = column (content row, then "View Courses" at its foot, aligned with the text), same baseline in all
    six; decorative inline SVG rings top right in the card's own tone at 13 % (`aria-hidden`, `focusable="false"`, wrapper
    absolute, clipped, no network).
13. **Formats (Columbia's structure):** dash before the eyebrow; table card with a 9 % teal head, row hairlines only (the
    column lines removed), 18px cells, fixed column widths, plain durations, grey delivery pills, the key benefit as one
    pill in the row's colour (text unchanged); a teal "Programme Formats at a Glance" card with 4 points taken from the
    table: "From 60–90 minutes to several weeks" (Duration), "Onsite, virtual or blended delivery" (Delivery Options),
    "From quick team input to sustained development" (Best For), "A custom pathway for specific goals" (Custom Pathway
    row); 24px between table, card and band. ≤1000: all 5 columns kept, tighter cells, glance 2 × 2. Phones: **stacked
    labelled cards** (one per format), glance stacked, band stacked with the button full width.

Checks (`kti.layoutAt` 320–1920 + item probes 375 / 600 / 992 / 1200 / 1440 / 1920): no side scroll, 1 H1, FAQs closed;
the "cut off" flags are the requested clamps. Seen, not changed (outside the list): at 1024 the featured cards' nowrap
audience · level row is ~8px wider than the card (clipped).
Written down: `DESIGN.md` (bands without the diagonal, hero, §5 tint, §11, §13, §19). The rest is one-off (this page).
