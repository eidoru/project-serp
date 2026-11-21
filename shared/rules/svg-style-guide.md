# SVG-Style Cards — the replacement for tedious template parts

Sources: the user (2026-11-18) + SOP tab *SVG Style Guide*.

## When to use it
- **Only on the user's explicit request**, naming the section (and the cards) to convert. For example:
  *"Apply SVG style banners on the Related Topics cards, use the attached image as reference."*
- Typical targets: Top 6 Courses cards, Course Overview, Benefits, and other card-based sections
  (on Lunch Talks: Related Topics, Who Should Attend, Workplace Application, Delivery Options…).
- Change **only the named section**. Everything else stays as built.
- The user attaches a reference image, which is one of the three styles below or a new one. Match that style.
- A card converted to SVG style has **no photo**, so its `IMG-xx` slot (and stand-in image) and its image prompt are
  removed (renumbering isn't needed; mark the ID as "retired" in `image-prompts.md`).

## The three reference styles (`shared/rules/reference/`)

### Style A — Wave banner (`svg-style-a-wave-banner.png`)
- The card's top ~45% is a **soft gradient banner** in a pale tint of the card colour, with a
  **wavy bottom edge** (SVG path) cutting into the card body.
- Inside the banner, aligned right: **flat, rounded illustration shapes** in a mid-tone of the same
  colour (e.g. speech bubble + two people; target + rising bar chart). No outlines and no detail.
- Card body: an even paler tint of the same colour · **solid circular icon badge** (deep colour,
  white line icon) on the left · bold dark title · one-line grey description.
- Rounded card (~14px) with a hairline border. Each card has its own colour family (gold, indigo…).

### Style B — Scene tile (`svg-style-b-scene-tile.png`)
- A white card holding an **inset rounded panel** (pale tint) with a **small centred flat scene**
  sitting on a thin "ground" line: e.g. bars + flag (Leadership), a radiating microphone
  (Communication), speech bubbles (Interpersonal), bars + trend arrow + coin (Sales), a review card
  with stars (Customer Service), overlapping circles (Soft Skills), a plant in a pot (Personal
  Development), stacked cards + plus (See all).
- Footer row: **circular icon badge** (deep colour, white line icon) + title in a **serif** font.
- The palette rotates through **maroon, gold and deep teal** (good for brand-maroon domains like Qatar).
- Compact grid tiles (4 per row), suited to category / topic grids.

### Style C — Course card (`svg-style-c-course-card.png`)
- The card's top band is a **diagonal gradient** in one pastel hue (blue, peach, mint, lavender,
  pink, teal, purple, sand). A tiny letter-spaced **KNOWLES TRAINING INSTITUTE** eyebrow and a **bold
  title** sit on the left.
- Right side: **one simple abstract geometric motif** per card (bars, concentric target, overlapping
  circles, triangle, dot grid, quarter-circle, waves, rotated rounded square), in a deeper shade of the hue.
- White body: a one-line description + a full-width outlined **"View Course →"** button.
- Suited to course/topic link cards (e.g. Related Topics).

## Build rules (all styles)
- **Inline SVG** in the HTML (no image files and nothing to download), with a `viewBox`, so it scales.
  Decorative SVGs get `aria-hidden="true"`.
- Flat shapes only: rounded corners, 2–3 tints of one hue per card, no gradients inside the shapes
  (gradients only for the banner background in A and C), no outlines except line icons.
- Colours come from the **domain's palette** (adapt the reference hues), with enough contrast for
  text (design rule D3).
- Icon badges use the card's deep colour, which also drives the **hover shadow colour** (D4).
- Keep the motif meaningful to the card topic (A, B) or abstract but distinct per card (C).
- Card grids stay even at every width (320–1920px). Banners keep their aspect ratio.
- Cards that link to other pages open in a new tab (D5).
