#!/usr/bin/env python3
"""Seychelles lunch mother page, Tweaks 6 follow-up (2026-12-16): draft 15384 as saved (sha 37ef7686197c5c56 = the output of
tweaks6.py) → the 17 area tiles in a section of their own.

The user: *"The category cards are not to be integrated into the hero section. Put it in its own that has page width
background."* The tiles leave the plum hero for their own page-width band under it (`#mlt-areas`, as Columbia's Tweaks 1):
white, a 3px hibiscus-and-mango rule on top, a line under it; the tiles light (white card, line, soft shadow, the colour
foot line, plum label; the solid area-colour icon tile with the white glyph stays). A hidden H2 names the section.

Input: shared/tools/.bridge/out/seychelles-motherpages-lunch-t6b.html. Output: …-t6c.html, saved by
kti.elPut(15384, …, {expectSha, formId: 15051}). A record of this save, not a builder.

  python3 -I countries/Seychelles/motherpages-lunch/tweaks6b.py
"""
import hashlib
import os

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
SRC = os.path.join(R, "shared/tools/.bridge/out/seychelles-motherpages-lunch-t6b.html")
OUT = os.path.join(R, "shared/tools/.bridge/out/seychelles-motherpages-lunch-t6c.html")
out = open(SRC, encoding="utf-8").read()
assert hashlib.sha256(out.encode()).hexdigest()[:16] == "37ef7686197c5c56"

a0 = out.index('\n<div id="mlt-areas" class="mlt-areas mlt-aoA"><div class="mlt-wrap"><ul class="mlt-ac mlt-acA mlt-icB mlt-ac17"')
a1 = out.index("</ul></div></div></section>", a0)
ul = out[out.index("<ul ", a0):a1 + 5].replace('class="mlt-ac mlt-acA mlt-icB mlt-ac17"', 'class="mlt-ac mlt-icB mlt-ac17"', 1)
out = (out[:a0] + "</section>\n"
       + '<section id="mlt-areas" class="mlt-section mlt-areas mlt-aband"><div class="mlt-wrap"><h2 class="mlt-sr">Browse by area</h2>'
       + ul + "</div></section>" + out[a1 + len("</ul></div></div></section>"):])
assert out.count('id="mlt-areas"') == 1 and "mlt-acA" not in out.split("<style")[0] + out.split("</style>")[1]

CSS = """
/* Tweaks 6 follow-up (user, 2026-12-16: "The category cards are not to be integrated into the hero section. Put it in its
   own that has page width background"): the 17 tiles in their own page-width white band under the hero, a 3px
   hibiscus-and-mango rule on top and a line under it; light tiles (white card, line, soft shadow, colour foot line) */
.mlt-page .mlt-hero .mlt-hero__top{padding-bottom:56px}
.mlt-page .mlt-section.mlt-aband{margin:0;padding:40px 0 36px;background:#fff;border-bottom:1px solid #EBD7E0}
.mlt-page .mlt-aband::before{content:"";position:absolute;left:0;right:0;top:0;height:3px;background:linear-gradient(90deg,#B12F67 0 62%,#FFB547 62% 100%)}
.mlt-page .mlt-aband+.mlt-topics{border-top:0}
.mlt-page .mlt-aband ul.mlt-ac17 .mlt-atile{background:#fff;border:1px solid #EBD7E0;box-shadow:0 1px 2px rgba(45,27,61,.05),0 8px 20px rgba(45,27,61,.06)}
.mlt-page .mlt-aband ul.mlt-ac17 .mlt-atile:hover{background:#fff;box-shadow:0 1px 2px rgba(45,27,61,.06),0 14px 28px color-mix(in srgb,var(--tone) 26%,transparent)}
.mlt-page .mlt-aband ul.mlt-ac17 .mlt-atx b{color:#2D1B3D}
.mlt-page .mlt-aband .mlt-atile:focus-visible{outline:2px solid #B12F67;outline-offset:2px}
@container (max-width:767px){.mlt-page .mlt-hero .mlt-hero__top{padding-bottom:32px}.mlt-page .mlt-section.mlt-aband{padding:28px 0 24px}}
"""
s1 = out.index("</style>")
out = out[:s1] + CSS + out[s1:]
open(OUT, "w", encoding="utf-8").write(out)
print({"out": os.path.relpath(OUT, R), "bytes": len(out.encode()), "sha": hashlib.sha256(out.encode()).hexdigest()[:16]})
