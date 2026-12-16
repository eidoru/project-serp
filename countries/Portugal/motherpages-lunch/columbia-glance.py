#!/usr/bin/env python3
"""Portugal · Lunch mother page · Tweaks 5 follow-up (2026-12-16): Columbia's "At a Glance" (a record of one change).

User, 2026-12-16 (the facts band marked on the page): *"Use Columbia's implementation"*. Columbia's facts inner
(countries/Columbia/motherpages-lunch/build-page.py § 5, after its Tweaks 1): the promo line as the head ("230+ Topics.
Countless Learning Possibilities." + "Short sessions. Practical ideas. Flexible delivery."), the profile grid with
full-colour icons on tint squares, and "How a lunch talk works" as four numbered glass steps instead of the area rows.
Portugal's own published figures stay (60 to 90 minutes, onsite / online / blended, 10+ locations, 500+ organisations).

  python3 -I countries/Portugal/motherpages-lunch/columbia-glance.py <saved.html> <out.html>
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "..", "shared", "tools")))
import kti_cardart as ca

SAVED, OUT = sys.argv[1:3]
s = open(SAVED, encoding="utf-8").read()
x, NB, N = "mlt", "&nbsp;", 232

def art(name, tone, size=26):
    return (f'<svg viewBox="0 0 100 100" width="{size}" height="{size}" aria-hidden="true" focusable="false">'
            f'{ca.ICONS[name](tone, ca.mix(tone, "#FFFFFF", .42), "#FFFFFF")}</svg>')

# Portugal's figures (section map, Tweaks 2) in Columbia's grid; tones from the page's area set (icon fills only)
FACTS = [("book", "#1736A8", "Topics", f"{N} practical, relevant talks"), ("clock", "#E8571E", "Session length", f"60 to 90{NB}minutes"),
         ("monitor", "#7C4DDB", "Delivery", "Onsite, online or blended"), ("map-pin", "#046A38", "Locations", "10+ across Portugal"),
         ("cap", "#D63A7A", "Presented by", "Industry experts"), ("bank", "#E8A21A", "Organisations trained", "500+")]
grid = "".join(f'<div style="--tone:{t}"><span class="{x}-gl__ic">{art(i, t)}</span><dt>{dt}</dt><dd>{dd}</dd></div>' for i, t, dt, dd in FACTS)
STEPS = [("Pick a topic", "Browse the library above or ask us for a shortlist."),
         ("Tell us about your team", "The group, the goals and the dates you have in mind."),
         ("We tailor the talk", "Examples and activities fitted to your industry and audience."),
         ("Your team meets", "A 60 to 90-minute session, onsite, online or blended, anywhere in Portugal.")]
INNER = (f'<div class="{x}-gfd__in"><p class="{x}-pill">At a Glance</p><h2 class="{x}-h2">230+{NB}Topics. Countless Learning Possibilities.</h2>\n'
         f'<p class="{x}-gfd__p">Short sessions. Practical ideas. Flexible delivery.</p><span class="{x}-gl__rule"></span><dl class="{x}-gl__grid">{grid}</dl>\n'
         f'<p class="{x}-gl__sub {x}-gl__sub--steps">How a lunch talk works</p><ol class="{x}-gsteps">'
         + "".join(f'<li><b>{h}</b><span>{p}</span></li>' for h, p in STEPS) + '</ol></div>')
a = s.index(f'<div class="{x}-gfd__in">')
b = s.index('</ul></div>', a) + len('</ul></div>')
assert s.count(f'<div class="{x}-gfd__in">') == 1 and f'{x}-gglass' in s[a:b] and "<section" not in s[a:b]
s = s[:a] + INNER + s[b:]

# CSS: Columbia's head line and steps (its amber circle → Portugal's light orange #F5914B: deep navy on it 7.3:1)
CSS = """
/* Tweaks 5 follow-up (2026-12-16): At a Glance: the promo line as the head, how a lunch talk works */
.mlt-page .mlt-gfd__p{margin:8px 0 0;font-size:17px;line-height:1.5;color:#DCE6F5}
.mlt-page .mlt-gfd .mlt-h2{text-wrap:balance}
.mlt-page .mlt-gl__sub--steps{margin-top:32px}
.mlt-page ol.mlt-gsteps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;counter-reset:g}
.mlt-page .mlt-gsteps li{counter-increment:g;display:grid;grid-template-columns:32px minmax(0,1fr);column-gap:12px;row-gap:2px;margin:0;padding:12px 14px 12px 10px;border:1px solid rgba(255,255,255,.18);border-radius:10px;background:rgba(255,255,255,.07)}
.mlt-page .mlt-gsteps li::before{content:counter(g);grid-row:1 / 3;width:32px;height:32px;border-radius:50%;background:var(--orange2);color:var(--deep);font:800 15px/32px var(--hf);text-align:center}
.mlt-page .mlt-gsteps b{font:700 15px/1.3 var(--hf);color:#fff}
.mlt-page .mlt-gsteps span{font-size:14px;line-height:1.45;color:#DCE6F5}
@container (max-width:560px){.mlt-page ol.mlt-gsteps{grid-template-columns:minmax(0,1fr)}}
"""
i = s.index("</style>")
assert "mlt-gsteps" not in s[:i]
s = s[:i].rstrip() + CSS + s[i:]
# the glass rows are gone: their rules go too
s = re.sub(r"[^{}]*mlt-gglass[^{}]*\{[^{}]*\}", "", s[:s.index("</style>")]) + s[s.index("</style>"):]
s = re.sub(r"@(?:container|media)[^{}]*\{\s*\}", "", s[:s.index("</style>")]) + s[s.index("</style>"):]
assert "gglass" not in s and s.count("[forminator_form") == 1
assert not re.search(r"(?i)colombia|columbia", s)
open(OUT, "w", encoding="utf-8").write(s)
print(f"{OUT}: {len(s)} bytes")
