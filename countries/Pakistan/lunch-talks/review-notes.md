# Review notes · Pakistan · fear-of-networking

## Round 1 (user, 2026-11-20)
| # | Request | Done | Status |
|---|---|---|---|
| 1 | Hero: remove the pills, fix the padding | pills removed; text column 40px top / 16px bottom, H1 → intro 20px, intro → buttons 30px | needs your check |
| 2 | About: another way to show "Also known as" | side card beside the definition (5 rows, "#" badges, dotted dividers); stacks under the intro ≤900px | needs your check |
| 3 | Agenda too similar to the framework; fix paddings | redesigned: card-less timeline with a gradient track + one segmented duration panel; vertical timeline and duration rows ≤900px | needs your check |
| 4 | Contact: whitespace below the form | promises moved into a row above; help panel now stretches to the form height (753px = 753px at 1440) with the map filling the rest | needs your check |
| + | Found while checking: colour rotation lost | colour helpers lost to component defaults, so cards/icons/numbers were all orange; fixed (`.lt-page .c-x`) | fixed |

Checked: 1440 / 768 / 375 (no sideways scroll, nothing overflowing). Preview only.

## Round 2 (user, 2026-11-20)
| # | Request | Done | Status |
|---|---|---|---|
| 1 | Remove the Meet / Connect / Follow Up circles in the hero | badges and their dotted line removed (markup + CSS) | needs your check |
| 2 | Increase the facts strip margins | 44px above and below (was 0 / 24: the list reset `.lt-page ul{margin:0}` cancelled the old margin) | needs your check |
| + | Found while fixing #2 | same reset had cancelled the framework grid's top padding and the agenda timeline's margins; restored (22px; 8px / 32px) | fixed |

**Layout signed off by the user, 2026-11-20** (sha 5d3565c738d8abc8, preview only). Next: Step 4 image prompts.

## Round 3 · after live (user, 2026-11-23)
| # | Request | Done | Status |
|---|---|---|---|
| 1 | Workplace: resize the image so it lines up with the lt-band | photo no longer bleeds to the page edge: left edge = heading and band edge (354px at 1440), corners rounded 16px, still the cards' height (470px at 1440). ≤900px unchanged (full width, 4:3) | needs your check |
| 2 | Move the CTA before the FAQ | order now … Related → CTA → FAQ → Get in touch | needs your check |
| 3 | Copyright at the bottom of the global footer | "© 2026–2027 Knowles Training Institute Pakistan. All rights reserved." centred under the 4 columns, thin line above | needs your check |

Checked: 1440 / 768 / 375 (no sideways scroll, nothing overflowing, 1 H1, FAQs closed). **Preview only** (sha f426a717bc4a33d8): the live page still shows 1efc95c88497a89d until the user clicks Update.
**Live, 2026-11-23:** the user clicked Update; live check passed (sha f426a717bc4a33d8).

## Tweaks 1 (user, 2026-11-26) · live, sha `cceec1b3d9b0b164`
| # | Request | Done | Status |
|---|---|---|---|
| 1 | Map: the Pakistan Customized page's map, as the course page has it (Pakistan only) | Locations map and the help-card map both = `kti_build.country_map("countries/Pakistan")` coloured by `kti_starter.map_css("lt", ROT, style=page.style)` (font set to Nunito Sans: the page has no `--bf`): pale green land, white province lines, 7 amber pins. Region cards → Punjab (Lahore, Faisalabad, Multan) · Sindh (Karachi) · Islamabad Capital Territory (Islamabad) · Khyber Pakhtunkhwa (Peshawar) · Balochistan (Quetta), icons and colours kept. FAQ 8 answer and both aria-labels name the same 7. Old `.lt-map text` / `.lt-help__map text` rules removed. Was 10 orange pins (+ Rawalpindi, Gujranwala, Hyderabad) and a 3-dot mini map | needs your check |

Checked live (logged out) at 320 / 375 / 768 / 1440 / 1920: no side scroll, rows even, 1 H1, 10 FAQs closed, form 84427 + reCAPTCHA; 7 pins in each map, no label overlaps (labels ≈ 17px at 1440, 10px on phones as before; help map 13.5px). `build-page.py` still draws the old map: it is only the first paste, never re-pasted.

## Tweaks 2 (user, 2026-11-26) · live, sha `75acc22875b41d04` → follow-up `c91b30e603aa8c78`
| # | Request | Done | Status |
|---|---|---|---|
| 1 | CTA: compact facts strip under the two buttons | `.lt-cfacts`: white card, 4 cells (icon in a tinted circle, bold label, muted line): 30–120 Minutes / 60 min most popular · Onsite / Virtual / or hybrid · All Levels / Any role or team · Customisable / To your goals (orange, blue, teal, purple; facts already on the page). One row of 4 down to 640px, 2 × 2 with a row divider on phones | needs your check |
| 2 | CTA: a bit taller, balanced spacing | text column 64px top and bottom (was 44), ≤900px 52 / 40 (was 36 / 20); intro → buttons and buttons → strip both 28px (intro was 24). Section 387 → 567px tall at 1440 (strip included) | needs your check |

Checked live (logged out) at 320 / 375 / 768 / 1440 / 1920: no side scroll, nothing too wide, rows even, 1 H1, 10 FAQs closed, form 84427 + reCAPTCHA, all images load. Every strip label on one line at 375 and up (one sub-line wraps at 320).

**Follow-up in the same session (user, 2026-11-26)**, sha `c91b30e603aa8c78`:
| # | Request | Done | Status |
|---|---|---|---|
| 3 | CTA strip: full section width, on the section's bottom edge | strip moved out of the text column to the end of `#lt-cta`: a white band across the whole section (1095px at 1440), bottom flush (0px), photo ends on its top edge; cells in the content column (first icon in line with the H2), icon left of the text, dividers between. ≤900px 2 × 2, ≤640px icons on top. Section 516px tall at 1440 | needs your check |
| 4 | Framework cards: hover moves the card only | the dot (`::before`) and dotted line (`::after`) belonged to the card, so they rose 3px with it and broke the line. Now they move down 3px on the same transition (`.35s cubic-bezier(.2,.7,.2,1)`): net zero, the line stays whole. Under reduced motion they don't animate at all | needs your check |

Checked live (logged out) at 320 / 375 / 768 / 1440 / 1920: no side scroll, nothing too wide, rows even, 1 H1, 10 FAQs closed, form 84427 + reCAPTCHA, all images load. Hover tested at 1440: card −3px, dot and line +3px.
