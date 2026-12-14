# SVG-Style Cards — the replacement for tedious template parts

Sources: the user (2026-11-18) + SOP tab *SVG Style Guide*.

## When to use it
- **Only on the user's explicit request**, naming the section (and the cards) to convert. For example:
  *"Apply SVG style banners on the Related Topics cards, use the attached image as reference."*
- Typical targets: Top 6 Courses cards, Course Overview, Benefits, and other card-based sections
  (on Lunch Talks: Related Topics, Who Should Attend, Workplace Application, Delivery Options…).
- Change **only the named section**. Everything else stays as built.
- The user attaches a reference image, which is one of the styles below or a new one. Match that style.
- A card converted to SVG style has **no photo**, so its `IMG-xx` slot (and stand-in image) and its image prompt are
  removed (renumbering isn't needed; mark the ID as "retired" in `image-prompts.md`).

## The reference styles (`shared/rules/reference/`)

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

### Style D — Icon scene banner (`svg-style-d-hills.png`, `svg-style-d-city.png`; user, 2026-12-03, for every product)
- **Shared by every product** (user, 2026-12-04): Lunch Talks, Customized, course pages and the three mother
  pages (leadership, corporate, lunch). Each job guide's Defaults table and `PROMPT.md` point here.
- **The shared folder: `shared/icons/`** (user, 2026-12-04) — `gallery.html` (open it in a browser), `svg/<name>.svg`
  (each icon alone, 100×100), `icons.json` (sets, keywords, colours, palettes) and a `README.md` on using and
  recolouring them. Written by `python3 -I shared/tools/kti_cardart.py export`: never edit them by hand; after an icon
  change run it, commit the folder and republish the gallery artifact
  (https://claude.ai/artifact/L7qdbEPLLmBsh1UFq5Qa4j, the user's private page; they share it from claude.ai).
- The card's top band is a **drawn backdrop** in one deep colour with **one big flat topic icon** in the centre:
  rolling **hills** (layered hills in a mid tone and a warm ground accent, small clouds, dot columns at both edges),
  a **city** (low building silhouettes with window dots and a ground wave) or **waves** (faint rings behind the icon
  and two waves: no scenery). Faint horizontal light bands across the sky.
- The icon: a white or cream glyph, a pale second tone (beige, lilac, pale coral) for its secondary parts, cut-outs
  in the backdrop colour. Meaningful to the card (chess = strategy, hourglass = time, heart + pulse = emotional
  intelligence, shield ! = crisis, lock = cybersecurity, network = AI… in the references).
- A **category pill** at the top left (pale glass, small icon dot + label) is HTML text, never text inside the SVG.
- White body: bold title, a line or two of grey description, a coloured "View talk / View course" link (and an arrow
  at the right in the references).
- Suited to topic / talk / course link grids on **any product** (Related Topics, Top 6 Courses, the leadership
  catalogue, the corporate hub's categories, the lunch hub's talk areas).
- **The icons are a guide, not the set** (user, 2026-12-03: "I don't want you to use these SVG icons as the
  definitive icons … just use them as a reference or a guide"). The 156 icons in `shared/icons/` (drawn by
  `shared/tools/kti_cardart.py`) show the style: big flat glyph, two tones, cut-outs, the little spark strokes. **Set 2** (36, user's
  request 2026-12-03) is drawn independently of the reference cards (key, anchor, lighthouse, magnifier, paper plane,
  ladder, signpost, funnel, briefcase, ID badge, org chart, medal, thumbs-up, umbrella, battery, magnet, telescope,
  map + pin, cloud, phone, robot, coffee, lunch cloche, folder, cube, infinity, balanced stones, moon, dumbbell,
  eye, fingerprint, sticky notes, hard hat, first-aid kit, truck, price tag); in set 1, ten icons (◆ in the gallery)
  redraw the reference cards' own motifs, so lean on the rest. **Set 3** (40, user's request 2026-12-03) is independent of the
  references and of sets 1–2 (balloon, ballot box, bank, bell, bridge, calculator, camera, campfire, capsule,
  clapper, database, dice, factory, flask, gavel, gem, gift, raised hand, ship's helm, house, kanban board, kite,
  layers, lectern, magic wand, microscope, paint palette, piggy bank, sailboat, shopping bag, stethoscope, storefront,
  sun, tent, tools, traffic light, wallet, water drop, wifi, wind turbine). A new set must not repeat a subject or
  motif already in the gallery (`SET2`, `SET3`, `SET4` and the rest of `ICONS` list them).
  **Set 5 — Greek** (53, user's request 2026-12-14, Greece leadership page: *"Change all existing SVG icons with
  Greek-inspired icons. Scaffold high quality SVG icons for this."*): `shared/tools/kti_greek.py` (registered in
  `kti_cardart.py` → ICONS), Greek subjects new to the gallery (Ionic column, Parthenon, amphora, laurel, Corinthian helmet,
  hoplite shield, trireme, lyre, scroll, torch, labyrinth, sundial, discus, Delphic tripod, winged sandal, rod of Asclepius,
  caduceus, ostrakon, meander tile, abacus, theatre masks, clepsydra, philosopher bust, phalanx, oil lamp, dolphin, mosaic,
  lever, Antikythera mechanism, wax tablet, bronze mirror, pomegranate, chorus, salpinx, Cycladic chapel, beacon, bow,
  dialogue, ouroboros, column chart, Olympus, olive tree, herm, constellation, dexiosis stele, anvil, astrolabe, kylix,
  Herakles knot, krepis, phoenix, stoa, drachma); `MEANING` there says what each stands for. For a Greek page (or any page
  that asks for a Greek look) draw from this set (`kti_greek.SUBJECT` maps the older subjects, people · layers · target …, to
  their Greek counterparts as the Greece leadership page did, so a second page of the site gives the same subject the same
  icon: Greece corporate mother page, Tweaks 1, 2026-12-14); check a new icon on a rendered sheet (`rsvg-convert`) on a light and a
  dark ground before it goes on a page.
  **Set 4** (40, user's request 2026-12-03: "independent of the gallery designs and its color palette") is new
  subjects again (apple, backpack, bicycle, butterfly, chain, cupcake, open door, fire extinguisher, flower, gamepad,
  gauge, glasses, honeycomb, inbox tray, lifebuoy, mouse, music notes, newspaper, noodle bowl, office chair, owl,
  paperclip, party popper, passport, pizza, planet, plug, printer, QR code, rainbow, satellite, scissors, set square,
  snowflake, stamp, thermometer, ticket, toggle, tree, watering can) in **four palettes of its own** (`PRESETS4`):
  ink + saffron, plum + rose, slate + lime and a light **daylight** look (pale sky, dark navy icons, coral second
  tone, pale cut-outs), which shows that `palette(deep, ground, glyph, glyph2)` also works light-on-dark reversed.
  The second tone in these palettes is a vivid accent, not a pale one. For each card, **draw
  an icon for that card's own topic** in this style, in the page's builder, and pass it to the module; reuse a
  library icon as it is only when it truly fits that card. `pick_icon(title)` is a suggestion to look at, never the
  answer.
- **`shared/tools/kti_cardart.py`** draws the rest: the three scenes, `palette(deep, ground)` from the domain's
  colours, `svg(icon, …)` / `banner(icon, …, tag=…)` (`icon` = a library name or the page's own function
  `f(g, g2, d)` → markup in a 100×100 box) and `css(scope)`. Check a new palette or icon with
  `python3 -I shared/tools/kti_cardart.py gallery <scratch>.html <deep> <ground>` (never inside `countries/`).
- **Design rule U22 does not apply inside a Style D banner** (user, 2026-12-03: the reference cards' hills and
  city are part of the requested look). It still applies everywhere else on the page; the `waves` scene keeps U22.
- One scene and one palette per card set (U25): only the icon and the pill change from card to card.

## Build rules (all styles)
- **Inline SVG** in the HTML (no image files and nothing to download), with a `viewBox`, so it scales.
  Decorative SVGs get `aria-hidden="true"`.
- Flat shapes only: rounded corners, 2–3 tints of one hue per card, no gradients inside the shapes
  (gradients only for the banner background in A, C and D), no outlines except line icons.
- Colours come from the **domain's palette** (adapt the reference hues), with enough contrast for
  text (design rule D3).
- Icon badges use the card's deep colour, which also drives the **hover shadow colour** (D4).
- Keep the motif meaningful to the card topic (A, B) or abstract but distinct per card (C).
- Card grids stay even at every width (320–1920px). Banners keep their aspect ratio.
- Cards that link to other pages open in a new tab (D5).
