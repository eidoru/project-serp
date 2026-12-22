# Craft rules: finish and polish (every page)

**They rank below everything else:** `design.md`, `fidelity.md`, the mock-ups and the page's `DESIGN.md` win. They polish
how a section is finished; they never change a mock-up's layout, palette, fonts or section order. A live page changes
only through a tweak list.

| # | Rule | How to check |
|---|---|---|
| C1 | **One lead per section:** one thing the eye lands on first, the rest steps back. Headings clearly out-size what is under them (H2 from ~36px at 1440, card titles from ~1.25× the body), unless the mock-up differs | Blur a 1440 screenshot: each section shows one clear shape |
| C2 | **Readable text:** body 16px or more (cards 15px), line-height 1.5–1.7, lines up to ~70 characters (`max-width:65ch`); headings 1.1–1.25. Bold stresses a word, never whole card text | Measure an intro's line at 1920 |
| C3 | **Clean line breaks:** `text-wrap:balance` on headings, `pretty` on paragraphs; no heading or intro ends on one short word at 1440 or 375; a number and its unit never split (`2&nbsp;days`) | 200% zoom on the hero, a card row, the CTA |
| C4 | **One spacing scale:** 4 · 8 · 12 · 16 · 24 · 32 · 48 · 64. The same relationship gets the same gap in every section; tight inside a group, looser between groups. A child's margin never adds to the section's own spacing | Compare heading → content gaps |
| C5 | **One radius and one shadow system.** Inner radius = outer radius − padding. One resting and one hover shadow per page, soft, never a hard dark drop | Every card set uses the same two shadows |
| C6 | **Boxes two deep at most:** section → card, or tray → card | |
| C7 | **Buttons** 44–52px tall, label 15–17px; **a label never wraps from 320 to 1920**. One filled style per page, the second button quieter. The label is a verb and an object ("Request a Proposal"), never "Learn more" | `kti.layoutAt` at 320 and 768 |
| C8 | **Every link, button and linked card has its states:** hover, `:focus-visible` (2px outline, 2px offset, 3:1), active. Transitions name their properties, **never `transition:all`**. A hover never moves its neighbours | Tab through the page |
| C9 | **Motion:** hover 150–250ms, lifts 2–4px, one easing, no bounce. Entrance effects play once, and the content shows without JavaScript and under `prefers-reduced-motion` | Load with JavaScript off |
| C10 | **Contrast:** body text 4.5:1; large text, icons, borders and focus rings 3:1. No grey text on a coloured surface: a darker shade of that colour, or white | Measure the CTA label and the lightest text on each tint |
| C11 | **Icons:** one family, one stroke width, on the optical centre of the text beside them; no emoji. Decorative SVGs `aria-hidden="true"`, meaningful ones an `aria-label` | |
| C12 | **Layout that does not break:** `min-width:0` on shrinking children; no `100vw`; `overflow-x:clip`, not `hidden`; every `<img>` has a size or its slot's `aspect-ratio`; no fixed height that clips text | `kti.layoutAt`: no sideways scroll, no `spill` |
| C13 | **Neighbours differ where we choose the layout:** a simplified section does not repeat the one next to it. The mock-up's own layouts are not changed for this | One word per screen: three the same in a row is a template |
| C14 | **Form finish:** inputs 44–52px tall and as tall as the submit button, 16px text on phones, a visible label above every field, errors under their field | At 375 a tapped field does not zoom |
| C15 | **Craft pass at review:** the blur test (C1), 200% zoom (C3), one word per screen (C13), the tab test (C8). Findings go into the review notes or the next tweak list, never straight into a save | |
