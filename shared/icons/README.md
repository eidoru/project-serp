# Shared icons — SVG Style D (every product)

The icon library and card art of **SVG Style D**, shared by every product: Lunch Talks, Customized, course pages and
the three mother pages (leadership, corporate, lunch). User, 2026-12-04: "moving it to the shared folder … so it is
accessible to all products".

**A style guide, not the icons to use** (user, 2026-12-03): draw each card's icon for its own topic in this style.
Use a library icon as it is only when it truly fits that card. The rules: `shared/rules/core/icons.md` → Style D.

## What is here
| File | What it is |
|---|---|
| `gallery.html` | Not in Git: write it with `export` (below), then open it in a browser: sample cards and every icon, on the hills / city / waves backdrops, in every palette. Also published as the user's private artifact page (the link is in the style guide) |
| `svg/<name>.svg` | Each icon alone: a 100×100 box, no backdrop, drawn in three colours (below). 209 icons (set 5: 53 Greek subjects, `shared/tools/kti_greek.py`, 2026-12-14) |
| `icons.json` | The index: each icon's name, set (1–4), file, the title keywords that suggest it, and whether it redraws the user's reference cards; the file colours; every palette |

The two reference images the style came from: `shared/rules/reference/svg-style-d-hills.png` and `svg-style-d-city.png`.

## The three colours
Every icon uses three roles. In the files they are the light "daylight" palette, so the icons show on white and dark:

| Role | In the files | On a page |
|---|---|---|
| `g` (glyph) | `#1D3557` | the icon's main colour (white or cream on a dark backdrop) |
| `g2` (second tone) | `#E76F51` | its secondary parts |
| `d` (cut-outs) | `#CEE8F3` | holes and details: the backdrop's colour |

To recolour a file, replace those three values. Three icons (cube, palette, rainbow) also blend two of them, so for
those, and whenever Python is at hand, draw it with the module instead.

## Using it in a builder
```python
import os, sys
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "shared", "tools"))
import kti_cardart as ca
pal = ca.palette("#0A4D5C", "#F35C46")          # the domain's deep colour + ground accent (DESIGN.md)
ca.banner(my_icon, pal, "hills", tag="Strategic")  # my_icon(g, g2, d) → markup, drawn for this card's topic
ca.css(".xx-page")                               # the banner + pill CSS, scoped to the page wrapper
```
`ca.svg("owl", pal, "waves")` draws a library icon by name; `ca.pick_icon(title)` only suggests one.

## Changing it
Never edit these files by hand: they are written by `shared/tools/kti_cardart.py`. After adding or changing an icon
(or a palette) there:
```bash
python3 -I shared/tools/kti_cardart.py export
```
then commit `shared/icons/` and republish the gallery artifact from `shared/icons/gallery.html`. A new set must not
repeat a subject or motif already in the gallery.
