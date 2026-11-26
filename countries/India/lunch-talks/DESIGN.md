# India design system (india.knowlesti.com) · Lunch Talks

**India only.** Draft from this site's own 5 Lunch Talk mock-ups (2026-11-25), colours read from the PNGs. The current look only.

## Site setup that shapes the layout
- **Left side header** (about 330 px, Customized session 2026-11-25: page column about 1095 px at 1440) → container queries
  (`.lt-page{container:lt / inline-size}`), no viewport `@media`. Measure again at Stage 3.
- Fonts (user, 2026-11-25): **Newsreader** 600/700 headings · **Hind** 400–700 body · **Caveat** handwritten accents.

## Look
Current build: `build-page.py`, final images, live 2026-11-25 (sha 87fddc2b3b71324f), then tweaked on the site (Tweaks 4 and 5, 2026-11-26: sha ae117517ea555367).
| Element | India choice |
|---|---|
| Mood | warm cream pages, white and pastel cards, soft watercolour India; friendly and editorial |
| Palette | cream `#FCF8F0` · navy-black headings `#040C26` · body `#36425A` · rust `#C8501C` (buttons, labels; `#B84512` for small text) · teal `#046C74` · coral `#E2474D` · amber `#D89B2A` · purple `#5C3CA4` · peach chip `#FCD8B8` |
| Icon rotation | rust → teal → coral → amber → purple: **solid circles with white line icons** (amber and coral only behind white icons, never as text colour) |
| Card tints | green `#E4F0EA` · pink `#FDE5DF` · blue `#E0F0F8` · amber `#FDF0D2` · lilac `#E8E3F5` · peach `#FBE4D6` (as built: green `#E0EFE9`, pink `#FDE1DC`, blue `#DDEEF8`, amber `#FDEDC8`; deepened from the mock-ups so they show on cream, D3) |
| Extra blue | `#2E86C1` (mock-up §5), one card in §4, §5, §8 and §10 · white numbers use deeper tones (amber `#A06706`, coral `#CB3640`) |
| Section backgrounds | cream, alternating with a slightly deeper cream; a thin peach line between sections |
| Headings | bold tight serif, one colour; small letter-spaced UPPERCASE rust label above · 1–2 line intro. **Label, heading and intro share one left edge** (user, 2026-11-25): the line and dots (`.lt-lead`) hang in the left margin, 14px from the label (6px and a smaller dot on phones) |
| Side margins | `--gp`: 74px at a 1061px column and wider, 40px below, 18px on phones, so the hanging line and dots have room (2026-11-25). Text block 1144px at most |
| Signature motifs | (1) **thin rust connector line with coloured dots** (SVG), in the label lines, hero, CTA, §4 and §10; **not** in the framework or workplace sections (user, 2026-11-25) · (2) **handwritten Caveat tagline** with a short rust underline, in **hero, audience, locations and FAQ** (sections 1 · 5 · 9 · 12: always 2 or 3 sections without one in between, user, 2026-11-25; the builder stops if this breaks), words from the mock-ups, never over a photo or backdrop; in FAQ and Locations it sits at the top of the heading block, level with the H2 (user, 2026-11-26), elsewhere at its base · (3) **decorations on the plain sections** (Tweaks 5, user: "some of them are bland", 2026-11-26), CSS only: the connector rail with coloured dots through the card row at icon height (§5, §7; column ≥1061px), a peach offset frame behind the §6 photo. **No soft tint blobs, no big glyph accents, no dot-grid patches** (user: "ugly" / "I don't like", 2026-11-26) |
| Photo shape | flowing **curve-cut edge** (hero, CTA) · §6 workplace is a plain rounded rectangle, 16px corners like the cards (user, 2026-11-25) |
| Buttons | solid rust with "→", white with a navy outline, 12 px radius |
| Skyline | images only: BG-01 hero, BG-03 framework, BG-07 CTA |
| Backdrop images | **No drawn (SVG) scenery at all** (user, 2026-11-25): every backdrop is a ChatGPT watercolour on white, `mix-blend-mode:multiply` into the cream (tested locally with mock-up crops). Eight slots: **scenes** beside the heading, right edge, base tucked 20px behind the cards, left and bottom faded, the whole picture always shown by height, 34% (22% in a column ≤1060px): BG-02 About (Gateway of India) · BG-04 Formats (India Gate) · BG-05 Customise (Taj) · BG-06 Related (palace) · BG-08 Get in touch (Gateway). **Strips** along the base, 28%, fading upwards, no extra height (U24): BG-01 hero (**the section's base, full width**, behind the fact strip and photo, painting scaled to the full width, max 62% of the section; shown down to 768: user, 2026-11-26) · BG-03 framework (full width, behind the cards) · BG-07 CTA (left 64%). Headings run at full width beside them. Neighbouring sections (hero/About/framework/Formats, Related/CTA) go against U19 on purpose: the user asked to replace every one. Scenes hidden in a column ≤920px, all on phones. Prompts: `image-prompts.md` |
| Section spacing | 48px top and bottom, 36px on phones (user, 2026-11-25) |
| Photos on phones | all hidden ≤767px (user, 2026-11-25) |
| Dropped | logo/menu bar (U1), section numbers (D1; the line + dot stay), lotus and palms, template footer |

## Sections
| Section | Layout from the mock-up |
|---|---|
| Hero | text left (**plain label "Lunch Talk"** (U23) like the section labels, not a pill; H1, 1 sentence, 2 buttons, **24px** to the fact strip at every width; no benefit phrases: user, 2026-11-25), curve-cut photo right; white 5-fact strip overlapping the bottom |
| About | heading left; white "also known as" card with 5 pills; 3 cards |
| Framework | 10 white cards 5×2, number discs overhang the top, no connector lines or dots (user, 2026-11-25) |
| Formats | 5 flow cards with overhanging circles on a wavy line; white strip of 5 tinted duration tiles |
| Audience | 5 tinted cards, centred |
| Workplace | 2×3 white cards left, rectangular photo card right, as tall as the cards and ending at the text block's right edge |
| Delivery | 3 tinted cards with a white benefit panel; one photo |
| Customise | 5 tinted cards, text left; white card band |
| Locations | heading full width; map in a pale blue card left, one white list of 5 regions right (solid pin circle, name, cities as tinted pills), 3 tinted delivery tiles under it; both columns end level (user asked for another layout, 2026-11-25); **no card band** (user, 2026-11-25) |
| Related | 3×2 tinted cards, icon, title, round arrow; **icons stay, no photos** on the cards (user, 2026-11-25) |
| CTA | cream band, photo right, 2 buttons; **white 5-fact strip** overlapping the photo's base like the hero (reply in 1 business day, no obligation, tailored, formats, across India: user, 2026-11-26) |
| FAQ | 2 columns, solid number circles |
| Get in touch | white form card left (message box 140px, **reCAPTCHA above the full-width Send button**: user, 2026-11-25), side panel right (form 1.5 : side 1), **airy** (user: too crowded, 2026-11-26): 3 promises as plain rows with dashed rules, "We can advise on" as 3 white chips (titles only), peach contact panel to the card's edges; both cards end level. One column below a 1061px column, with the side panel's lists in 3 columns (user: use the whitespace better, 2026-11-25) |

## Build values (read by `build-page.py`)
| Name | Value (JSON) | What it is |
|---|---|---|
| `VARS` | `{"n": "#040C26", "ink": "#36425A", "mut": "#5B6576", "k": "#C8501C", "k2": "#B84512", "t": "#046C74", "c": "#E2474D", "a": "#D89B2A", "p": "#5C3CA4", "cr": "#FCF8F0", "pe": "#FCD8B8"}` | the page wrapper's colour variables |
| `ROT` | `["k", "t", "c", "a", "p"]` | icon / card colour rotation |
