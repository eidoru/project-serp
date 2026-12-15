# Fidelity — capture the soul and essence, not a pixel copy

User, 2026-11-18: *"It does not have to be necessary to completely recreate the templates, but just
the soul and essence of it."*
Proof: compare the Seychelles templates (`~/Downloads/Seychelles/Template 1–5.png`) with the finished page
https://seychelles.knowlesti.com/10-ways-to-overcome-a-fear-of-networking-lunch-talk-in-seychelles/

> ⚠ **Seychelles shows how far a page may move away from its template. It is not a design to copy.**
> Never reuse Seychelles' look (teal/coral palette, handwritten taglines, wave cards, map style…) on
> another domain (user, 2026-11-18). Each domain's own templates decide its look. The Seychelles
> examples below only show the *kind* of decisions to make.

**Formula:** the **template** gives the *feel* · the **staging post** gives the *topic and copy* ·
the **SOP checklist** gives the *content structure* · the
**design rules** give the *behaviour*. When an exact copy would be slow or fragile, build a clean,
simpler equivalent that still feels like the template.

## Section order and section set: the mock-ups' (every product, user 2026-12-04)
User, 2026-12-04 (Nigeria mother pages): *"It seems we did not follow the template's order of sections. If there are
missing sections we did not include in the templates, please include them"*, then: *"The mock-up order and 21 sections
are based on the templates. So for new countries, always follow their respective mock-up's section order."*
- **Exception, the leadership mother page** (user, 2026-12-15): its mock-ups are design only; the checklist's sections
  and order and the live page's content rule (`products/motherpages-leadership/LEADERSHIP-PAGE.md`).
- **Order:** a page's sections come in its own mock-ups' order (their numbers, or top to bottom across `template-1…n`).
  The section map lists them in that order and the builder's order follows the section map. A reference page (e.g. the
  Afghanistan leadership page) may give a section its layout, never the page its order.
- **Set:** every section the mock-ups show is built (simplified if need be: SIMPLIFY below); a section the mock-ups do
  not have is not added, except what the product's checklist requires (the enquiry form, the site footer). Nigeria's
  mother pages dropped a reference's logo strip and their own category / benefit cards for this.
- **A product without mock-ups** (the corporate mother page; the lunch mother page before 2026-12-08) takes the order and
  the sections of the page whose mock-ups it copies (the domain's leadership mother page): its checklist maps each of its
  sections to that page's. Since 2026-12-08 the lunch mother page has mock-ups of its own (user) and follows them.
- Not a pixel rule: a section's own layout still only needs the template's feel (below).

## KEEP — this is the "soul" (someone should recognise the template at a glance)
1. **Palette and mood.** The template's colour family, used the same way. Seychelles: teal + coral + amber
   on navy text, with pale-teal gradient sections **alternating** with white ones.
2. **Typography character.** Heavy, tightly tracked headings (Plus Jakarta Sans, navy) + clean body
   (Inter). Pick fonts with the same personality as the template.
3. **Section header pattern.** Small letter-spaced UPPERCASE label with a short line before it, then a
   big heading and a 1–2 sentence intro. (Section number removed, D1.)
4. **The overall layout of each section.** Text-left/photo-right hero with a 5-fact strip below, card
   counts and grid rhythm (3 / 5 / 6 / 2×5…), photo beside a card grid, map + list, 2-column FAQ,
   form + side panel.
5. **Iconography style.** Colour-coded icons in soft tinted circles/squares, rotating through the palette.
6. **One or two signature motifs.** Seychelles kept the **handwritten tagline** ("People Connections,
   Brighter Futures", Caveat font) as accents in a few sections. Pick the template's most recognisable
   touch and repeat it lightly.
7. **Button styles.** Solid primary (coral) + outlined secondary in the hero, and white buttons on dark bands.

## SIMPLIFY or DROP — allowed and expected
| Template detail | What Seychelles did instead |
|---|---|
| Section numbers "01 ——" | Removed (D1). Label + line only |
| Decorative scenery: beach/island art, palm leaves, wavy dotted connector lines, photo collages | Dropped. Clean gradients instead |
| Illustrated 3D island map | Flat, accurate map with coloured location dots + legend + a full location list (25 places) |
| Framework as a winding numbered path | Simple 2×5 grid of numbered cards |
| Agenda as chevrons / connected timeline | 5 step cards + a durations row with a "Most popular" badge |
| Many photos (hero, workplace, delivery collage, CTA, contact) | **Only 4 photos**: hero, workplace, delivery, CTA. Everything else is icons/SVG |
| Related-talk cards with big 3D icons | SVG-style "wave banner" cards (style A) with "View Lunch Talk →" |
| 20 FAQs, plus icons | 10 FAQs, numbered, chevron accordion, 2 columns (D7) |
| FAQ → CTA → form order | CTA → FAQ → form (D9) |
| Template enquiry form fields | SOP Forminator form + "We're here to help" + "Get in touch directly" panels |
| Photo above the form | Dropped. A trust strip (3 promises) instead |

## ADD — what the template lacks but the SOP requires
- **Card bands** with a button, matched to the section (D8): "Want Real Workplace Examples?",
  "We'll Customise It for Your Team.", "Not Sure Which Topic Is Right for Your Team?".
- Checklist content the template skipped (e.g. 3–4 bullet points per §2 card, benefit ticks on
  delivery cards, a 6th customisation option).
- A feature strip under delivery options (Seychelles: a teal band with "Private corporate lunch talk ·
  Flexible timing · Designed around your organisation").

## How to apply this in the workflow
- In `section-map.md` (Stage 1), give every section 3 short lines: **Keep** (soul) · **Simplify**
  (and to what) · **Add** (SOP gaps). The user approves this before any HTML is written.
- Aim for **about 4 photos per page** (hero, workplace application, delivery, CTA). Only those get
  image prompts. Everything else is CSS/SVG.
- Good enough = the page reads as the same family as the template, meets the checklist, and is
  clean, fast and responsive. It isn't a screenshot-perfect copy.
