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
