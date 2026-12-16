#!/usr/bin/env python3
"""Nigeria lunch mother page, after the sign-off (2026-12-16): richer icons on the 17 area tiles.

User: *"Can you beautify the category icons real quick?"*
The tiles carried thin 24px line glyphs (stroke 1.8, a 22% fill) in white on a solid tone gradient. Now the **SVG Style
D** icons (`shared/tools/kti_cardart.py` ICONS, the set Qatar's strip uses, same names: compass, chat, dialogue, …):
filled, two-tone, in each area's tone (main colour, a 42%-lighter second tone, white details), 34px on a 56px soft tile
of the tone (12% tint, a 24% hairline, 16px corners, a soft tone glow); hover deepens the tint and lifts the icon a
little; the chosen tile's icon tile takes a 20% tint. Phones: 46px tile, 28px icon. Only the tiles change: the library's
card heads draw their own marks.

Prints the kti.edit pairs (find strings from the saved page, sha 4e907ebad3048168 = 4c9277685c7d533f + t6-es-a.py) as JSON
for the bridge (key ng-ic).
  python3 -I countries/Nigeria/motherpages-lunch/t6-icons.py
"""
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(R, "shared", "tools"))
import kti_cardart as ca

s = open(os.path.join(R, "shared/tools/.bridge/work/ng-lunch-60-t6b.html"), encoding="utf-8").read()
for a, b in json.load(open(os.path.join(R, "shared/tools/.bridge/out/nigeria-t6-esA-edits.json"), encoding="utf-8")):
    assert s.count(a) == 1
    s = s.replace(a, b)
assert hashlib.sha256(s.encode()).hexdigest()[:16] == "4e907ebad3048168"
open(os.path.join(R, "shared/tools/.bridge/work/ng-lunch-60-esA.html"), "w", encoding="utf-8").write(s)

ICON = ["compass", "chat", "dialogue", "network", "hourglass", "book", "mindset", "heart", "people", "kanban", "chart",
        "shield-check", "bulb", "monitor", "robot", "headset", "coins"]          # a1…a17, Qatar's order and icons
m = re.search(r'<ul class="mlt-ac mlt-icB mlt-ac17" aria-label="Browse by area">.*?</ul>', s, re.S)
old_ul = m.group(0)
tiles = re.findall(r'<li><button type="button" class="mlt-atile" data-area="a(\d+)" style="--tone:(#[0-9A-F]{6})"[^>]*>'
                   r'<span class="mlt-aic"><svg class="mlt-gl".*?</svg></span>', old_ul, re.S)
assert len(tiles) == 17 and [int(n) for n, _ in tiles] == list(range(1, 18))
new_ul = old_ul.replace('class="mlt-ac mlt-icB mlt-ac17"', 'class="mlt-ac mlt-icD mlt-ac17"')
for n, tone in tiles:
    art = (f'<svg class="mlt-sd" viewBox="0 0 100 100" width="34" height="34" aria-hidden="true" focusable="false">'
           f'{ca.ICONS[ICON[int(n) - 1]](tone, ca.mix(tone, "#FFFFFF", .42), "#FFFFFF")}</svg>')
    new_ul, k = re.subn(rf'(data-area="a{n}" style="--tone:{tone}"[^>]*><span class="mlt-aic">)<svg class="mlt-gl".*?</svg>',
                        lambda mm: mm.group(1) + art, new_ul, count=1, flags=re.S)
    assert k == 1, n
CSS = """
/* the area tiles' icons (user, 2026-12-16: "beautify the category icons"): Style D, two-tone in the area's tone, on a
   soft tile of the tone */
.mlt-page .mlt-icD .mlt-aic{width:56px;height:56px;border-radius:16px;background:color-mix(in srgb,var(--tone) 12%,#fff);box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--tone) 24%,#fff),0 8px 18px -12px color-mix(in srgb,var(--tone) 70%,transparent);transition:background-color .2s var(--ease),transform .2s var(--ease)}
.mlt-page .mlt-icD .mlt-sd{width:34px;height:34px;transition:transform .2s var(--ease)}
.mlt-page .mlt-icD .mlt-atile:hover .mlt-aic{background:color-mix(in srgb,var(--tone) 18%,#fff)}
.mlt-page .mlt-icD .mlt-atile:hover .mlt-sd{transform:translateY(-2px) scale(1.06)}
.mlt-page .mlt-icD .mlt-atile[aria-pressed=true] .mlt-aic{background:color-mix(in srgb,var(--tone) 20%,#fff)}
@container (max-width:767px){.mlt-page .mlt-icD .mlt-aic{width:46px;height:46px;border-radius:13px}.mlt-page .mlt-icD .mlt-sd{width:28px;height:28px}}
"""
END = "@container (max-width:480px){.mlt-page .mlt-esA .mlt-es__body{padding:20px 20px 0}}\n</style>"
PAIRS = [(old_ul, new_ul), (END, END.replace("</style>", CSS.lstrip("\n") + "</style>"))]
for a, _ in PAIRS:
    assert s.count(a) == 1, a[:80]
OUT = os.path.join(R, "shared/tools/.bridge/out/nigeria-t6-icons.json")
json.dump({"pairs": PAIRS, "ul": new_ul, "css": CSS}, open(OUT, "w", encoding="utf-8"))
print(OUT, len(old_ul), len(new_ul))
