#!/usr/bin/env python3
"""Nigeria lunch mother page, Tweaks 6 follow-up (2026-12-16): the area tiles in a section of their own, centred.

User: *"Put the category cards in its own section, not the hero, and center align them."*
The 17 tiles leave the midnight hero (where they sat as dark glass, Tweaks 2–3 of the Czech layout) for a page-width
white band under it, as Qatar's and Columbia's strips: a 3px tangerine-and-sunflower rule on top, a line under it, white
tiles (the solid tone icon tile, navy label, the 3px tone foot), **centred** rows of 9 + 8 (6 · 4 · 3 on smaller pages:
flex-wrap, justify-content:center, so a short last row sits in the middle). The hero ends under its buttons (64px, 40px
on phones). The library script took the tiles' icons from `.mlt-hero .mlt-atile`: now `.mlt-areas .mlt-atile`.

Prints the kti.edit pairs as JSON for the bridge (key ng-t6b); find strings from the saved page (sha 3e809bce319f46c7).
  python3 -I countries/Nigeria/motherpages-lunch/t6-areas-section.py
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
SRC = os.path.join(R, "shared/tools/.bridge/out/nigeria-motherpages-lunch-t6.html")   # = live 60 at 3e809bce319f46c7
OUT = os.path.join(R, "shared/tools/.bridge/out/nigeria-t6b-edits.json")
s = open(SRC, encoding="utf-8").read()

CSS = """
/* Tweaks 6 follow-up (user, 2026-12-16: "Put the category cards in its own section, not the hero, and center align
   them"): the 17 tiles in a page-width white band under the hero, as Qatar's and Columbia's strips; centred rows */
@container (min-width:768px){.mlt-page .mlt-hero .mlt-hero__top{padding-bottom:64px}}
@container (max-width:767px){.mlt-page .mlt-hero .mlt-hero__top{padding-bottom:40px}}
.mlt-page section.mlt-areasS{position:relative;z-index:auto;margin:0;padding:44px 0 48px;background:#fff;border-bottom:1px solid var(--line)}
.mlt-page section.mlt-areasS::before{content:"";position:absolute;left:0;right:0;top:0;height:3px;background:linear-gradient(90deg,#C8461B 0 62%,#FFC043 62% 100%)}
.mlt-page .mlt-areasS .mlt-ac.mlt-ac17{display:flex;flex-wrap:wrap;justify-content:center;gap:12px;margin:0;padding:0;list-style:none}
.mlt-page .mlt-areasS .mlt-ac17>li{flex:none;width:calc((100% - 96px) / 9)}
.mlt-page .mlt-areasS .mlt-ac17 .mlt-atile{background:#fff;border:1px solid var(--line);box-shadow:0 10px 24px -18px rgba(27,36,64,.45)}
.mlt-page .mlt-areasS .mlt-ac17 .mlt-atile:hover{background:#FFFAF6;box-shadow:0 14px 28px -16px color-mix(in srgb,var(--tone) 45%,transparent)}
.mlt-page .mlt-areasS .mlt-ac17 .mlt-atx b{color:var(--navy)}
.mlt-page .mlt-areasS .mlt-ac17 .mlt-atile[aria-pressed=true]{background:color-mix(in srgb,var(--tone) 8%,#fff);border-color:var(--tone)}
.mlt-page .mlt-areasS .mlt-ac17 .mlt-atile:focus-visible{outline:2px solid var(--orange);outline-offset:2px}
@container (max-width:1100px){.mlt-page .mlt-areasS .mlt-ac17>li{width:calc((100% - 60px) / 6)}}
@container (max-width:767px){.mlt-page section.mlt-areasS{padding:32px 0 36px}.mlt-page .mlt-areasS .mlt-ac.mlt-ac17{gap:8px}.mlt-page .mlt-areasS .mlt-ac17>li{width:calc((100% - 24px) / 4)}}
@container (max-width:480px){.mlt-page .mlt-areasS .mlt-ac17>li{width:calc((100% - 16px) / 3)}}
/* labels whole: no break inside a word ("Communicatio-n" at 1440 in the try) */
.mlt-page .mlt-areasS .mlt-ac17 .mlt-atile{padding-left:4px;padding-right:4px}
.mlt-page .mlt-areasS .mlt-ac17 .mlt-atx{width:100%}
.mlt-page .mlt-areasS .mlt-ac17 .mlt-atx b{overflow-wrap:normal;word-break:normal;hyphens:manual;font-size:13.5px}
@container (max-width:767px){.mlt-page .mlt-areasS .mlt-ac17 .mlt-atx b{font-size:13px}}
@container (max-width:480px){.mlt-page .mlt-areasS .mlt-ac17 .mlt-atx b{font-size:12px}}
@container (max-width:360px){.mlt-page .mlt-areasS .mlt-ac17 .mlt-atx b{font-size:11px}}
"""
PAIRS = [
    ('</picture></figure></div>\n<div id="mlt-areas" class="mlt-areas mlt-aoA"><div class="mlt-wrap"><ul class="mlt-ac mlt-acA mlt-icB mlt-ac17" aria-label="Browse by area">',
     '</picture></figure></div>\n</section>\n<section id="mlt-areas" class="mlt-section mlt-areas mlt-areasS" aria-label="Browse by area"><div class="mlt-wrap"><ul class="mlt-ac mlt-icB mlt-ac17" aria-label="Browse by area">'),
    ('<b>Finance</b></span></button></li></ul></div></div></section>\n<section id="mlt-topics"',
     '<b>Finance</b></span></button></li></ul></div></section>\n<section id="mlt-topics"'),
    ("tile=root.querySelector('.mlt-hero .mlt-atile[data-area=\"'+k+'\"] .mlt-aic')",
     "tile=root.querySelector('.mlt-areas .mlt-atile[data-area=\"'+k+'\"] .mlt-aic')"),
    ("@container (max-width:560px){.mlt-page ol.mlt-gsteps{grid-template-columns:minmax(0,1fr)}}\n</style>",
     "@container (max-width:560px){.mlt-page ol.mlt-gsteps{grid-template-columns:minmax(0,1fr)}}\n" + CSS + "</style>"),
]
for a, _ in PAIRS:
    assert s.count(a) == 1, (s.count(a), a[:80])
json.dump({"pairs": PAIRS, "css": CSS}, open(OUT, "w", encoding="utf-8"))
print(OUT, len(json.dumps(PAIRS)))
