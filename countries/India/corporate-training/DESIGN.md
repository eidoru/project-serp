# India design system (india.knowlesti.com) · Corporate Training Courses

Written 2026-11-25 (Stage 1) from this course's mock-ups (`templates/template-1…8.png`). Colours sampled from the mock-ups'
solid shapes (PNG pixels) and `pick-colours.py`. The current look only (first build 2026-11-25).

## Build values (read by `build-page.py`)
| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"n": "#0A0D1C", "ink": "#2B3344", "mut": "#5B6374", "rs": "#AA2755", "rsh": "#8C1E45", "rose": "#C34A6D", "tl": "#07858C", "tld": "#045F64", "am": "#D99630", "in": "#6F6DC4", "bg": "#FAF7F3", "cream": "#F9F4ED", "mist": "#EFF0F0", "line": "#E6E1DC", "pk": "#FBE9EF", "mt": "#E4F3F3", "ap": "#FBF0DD", "ip": "#ECECFB"}` | the page wrapper's colour variables |
| `ROT` | `["rs", "tl", "am", "in"]` | icon / card colour rotation: raspberry · teal · amber · indigo |

## Site setup that shapes the layout
- **Left side header** (330 px at 1440, as the Customized session measured) → container queries on `.ctc-page`.
- **Fonts:** Figtree 700/800 headings and 300–600 body (close to the mock-ups' rounded grotesque); Kalam 400 for handwritten lines.
  The site's own font is Raleway. Load the page's own from Google Fonts (section map, Q6).
- **Spelling** UK. **Photos** hidden on phones ≤767px.

## Look
| Element | India choice |
|---|---|
| Mood | warm and bright: cream and pale grey bands with **a deep band about every five sections** so the page does not read as one pale stretch from afar (user, Tweaks 4, 2026-11-26: "looking from afar it looks bland"): §5 teal · §10 navy (India Gate photo behind, right) · §15 raspberry · §21 indigo · §26 raspberry CTA · §28 teal enquiry; four icon colours |
| Headings | 800, near-black navy `#0A0D1C`, tight tracking, H2 about 30–40px |
| Spacing | 48px section padding (36px in a column ≤767px); content 1180px wide, 44px side gutter. **Every section keeps the same content line** (528–1708 px at 1920, 374–1381 at 1440): no section widens past it, backdrop or not (user, 2026-11-26: "Some sections have gone way beyond the supposed padding line … It does not look cohesive anymore"; the Tweaks 5 wide-band rule was taken out) |
| Bands | white · cream `#F9F4ED` · mist `#E6EEEE` (deeper since Tweaks 4, so it differs from cream at a distance) alternate; deep bands `.ctc-teal` / `.ctc-navy` / `.ctc-indigo` / `.ctc-rasp`: white heading, amber eyebrow (teal: pale teal), near-white cards; tints are a little stronger on cream and mist so cards stand out (D3) |
| Section header | thin raspberry vertical rule on the left + letter-spaced teal UPPERCASE label (**no number**, D1) · H2 · intro |
| Icons | white line glyph in a solid circle, rotating through `ROT` |
| Cards | tinted 12px-radius panels, no border: pink / mint / amber / indigo tints |
| Buttons | primary solid raspberry `#AA2755` (hover `#8C1E45`), white, 4px radius, arrow; secondary white with a dark outline |
| Motifs (lightly) | handwritten line with a short amber underline in **9 sections (§2 5 8 11 15 18 21 24 27): always 2 or 3 sections without one between two that have one** (user, 2026-11-25; the builder stops if this breaks) · raspberry wedge on photos (§9 11 only; **none on the hero photo**: user, 2026-11-25; **no teal tag block** with words: user, Tweaks 3, 2026-11-26) |
| Backdrop images | **ChatGPT line-art images, never vector drawings** (user, 2026-11-25): BG-01 CTA (floral, left) · BG-02 §28 heading (Taj + trees, right) · BG-03 §28 panel foot (landmarks). `BACKDROPS` in the builder (82444, 82443, 82442; BG-01 and BG-03 at 30%, BG-02 at 60% of its pale lines, U24). **Photo backdrops BG-04…08** (user, Tweaks 4, 2026-11-26: "I don't want line drawings"): soft high-key ChatGPT photos (prompts in `image-prompts.md`), multiplied at about 60% into §7 · §17 · §20 · §23 (top right, beside the heading); **§3 has none** (user, Tweaks 5 follow-up, 2026-11-26: "remove the backdrop image … I don't like the look and feel"; BG-04, Media 82461, unused); sections with a handwritten line are skipped (U21), none adjacent (U19). In since 2026-11-26 (`BACKDROPS`: 82461, 82460, 82459, 82458, 82457), anchored top right (`object-position`). A backdrop never sits under body text: where a section has no free space, make room for it (user, 2026-11-26). The line-art BG-01…03 stay on the CTA and §28 unless the user says otherwise White lines on black = `screen`, grey on white = `multiply`, so no transparency is needed. §2 has **no** backdrop (user, 2026-11-25). Hidden ≤767px; BG-02 and BG-03 only in a column ≥900px |
| Hero photo | right column from 900px, **fades into the cream with no visible edge** (user, 2026-11-26: "make the fade seamless"): a long eased left fade (0 → full over 44% of the photo) and a soft bottom fade (22%), two masks intersected; the photo stays inside its column so no text sits over it |
| Photos | clear, slightly warm daylight, cream and pale-grey offices with light wood, green plants and one plain warm-amber wall panel; black, beige and navy blazers, light-blue shirts, beige kurta-style tops (the mock-ups' own photos, 2026-11-25). No words, boards, lanyards or badges |
| Teal band | §5 outcomes: deep teal with white cards |
| CTA | raspberry panel left, photo right |
| Glance cards (§2) | the three facts wrap to the same number of lines on wide screens: keep each to about 60 characters (user, 2026-11-25) |
| Reviews (§22) | quote, logo and company name only; no course title or date (user, 2026-11-25). **Three equal cards, no featured one** (user, Tweaks 4, 2026-11-26): white, coloured top edge, logo chip + company on top over a rule, the quote below, a large faint quote mark filling the foot so short quotes don't leave a bare card |
| Why it matters (§3) | **numbered list beside the heading** (user picked option C of three, Tweaks 5 follow-up, 2026-11-26): heading and intro left (44%), the four points right as rows 01–04, the number large in the row's colour, title + line, a tinted icon chip at the end, thin rules between rows and a raspberry → teal → amber → indigo bar on the left; no cards, no backdrop. Phones: numbers smaller, icons hidden |
| Prerequisites (§12) | **one spec panel** (Tweaks 4, 2026-11-26): cream panel, three cells with a large value (None · All levels · 1–25) under the label and a short line, the "how the course adapts" note as an indigo foot band. Not three roomy cards |
| Top 6 courses (§24) | **course tiles, not strips** (Tweaks 4, 2026-11-26): white card, coloured gradient head (icon chip, "Training courses", a large faint icon), name, tagline, "Explore courses →" foot line; 3 / 2 / 1 per row |
| Agenda | teal (Day 1) and pink (Day 2) panels, white rows, both the same height |
| Pricing | tinted head, white body, pink discount band |
| Enquiry panel | solid teal gradient, content vertically centred; white form card |
| Map | sand land with white state lines, pins coloured by region at true positions (Delhi NCR = dots with leader lines), five region cards. **Cities = the Lunch Talk's 16, its regions and order** (user, Tweaks 3, 2026-11-26) |

## Sections (checklist order) → mock-up source
See `section-map.md`.
