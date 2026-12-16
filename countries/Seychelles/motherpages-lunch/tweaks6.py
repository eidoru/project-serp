#!/usr/bin/env python3
"""Seychelles lunch mother page, Tweaks 6 (2026-12-16): draft 15384 as saved (sha d262317f40f610d9) → Qatar's 17 areas
and Columbia's At a Glance.

The user: *"Follow Qatar's categories and adjust accordingly. And in the At a Glance, follow how Columbia implements it"*.
1. Areas: Qatar's 17 (`countries/Qatar/motherpages-lunch/DESIGN.md` → Areas: the labels in the user's words, the icons),
   the talks assigned by name from the 17-area catalogue Columbia took from Qatar (`countries/Columbia/motherpages-lunch/
   talk-catalogue.md`: the same 232 talks; Seychelles' 4 UK spellings matched). On every part that shows areas: the hero's
   area tiles (17 compact tiles in centred rows of 9 · 6 · 4 · 3, no count, as Qatar's strip; Seychelles' own tile look:
   dark glass, a solid area-colour icon tile with the glyph in white, a colour foot line), the library pills (one row that
   scrolls sideways, arrow discs at both ends, as Qatar and Columbia) and the card labels (the short label). Colours: the
   page's 8 area tones in turn (no two neighbours alike in rows of 9).
2. At a Glance as Columbia draft 12875: H2 "230+ Topics. Countless Learning Possibilities." and the line under it, the
   six-fact grid (Topics · Session length · Delivery · Presented by · Locations · Reply time; Columbia's icons in this
   page's tones), and "How a lunch talk works" in four numbered glass steps in place of the topic-area list. The library's
   promo card said the same line, so it goes (Columbia has none).
3. The trust line of Get in Touch: 17 topic areas.

Input: shared/tools/.bridge/out/seychelles-motherpages-lunch-t6.html (the saved draft). Output:
shared/tools/.bridge/out/seychelles-motherpages-lunch-t6b.html, saved by kti.elPut(15384, …, {expectSha, formId: 15051}) (98b9b81866eab536), then a kti.edit of the 480px rule (a tile label
was cut at 320) → 37ef7686197c5c56: with the rule as below, this script gives that saved text. A record of this save, not a builder.

  python3 -I countries/Seychelles/motherpages-lunch/tweaks6.py
"""
import hashlib
import html as _h
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(R, "shared", "tools"))
import kti_cardart as ca  # noqa: E402

SRC = os.path.join(R, "shared/tools/.bridge/out/seychelles-motherpages-lunch-t6.html")
OUT = os.path.join(R, "shared/tools/.bridge/out/seychelles-motherpages-lunch-t6b.html")
out = open(SRC, encoding="utf-8").read()
assert hashlib.sha256(out.encode()).hexdigest()[:16] == "d262317f40f610d9"
NB = "&nbsp;"
e = lambda s: _h.escape(s, quote=False)
ea = lambda s: _h.escape(s, quote=True)


def sub1(old, new):
    global out
    assert out.count(old) == 1, (out.count(old), old[:120])
    out = out.replace(old, new)


# ---------------------------------------------------------------- the 17 areas (Qatar DESIGN.md → Areas)
TONES = ["#B12F67", "#4A4FC7", "#8A4B2A", "#5A6470", "#965400", "#1D68A0", "#7A3E8E", "#2A7348"]  # hibiscus indigo cinnamon granite amber ocean orchid palm
AREAS17 = [("leadership", "Leadership", "compass"), ("communication", "Communication", "chat"), ("feedback", "Feedback", "dialogue"),
           ("networking", "Networking", "network"), ("productivity", "Productivity", "hourglass"), ("learning", "Learning", "book"),
           ("mindset", "Mindset", "mindset"), ("wellbeing", "Well-being", "heart"), ("hr", "HR & Workplace", "people"),
           ("project", "Project Management", "kanban"), ("sales", "Sales", "chart"), ("compliance", "Compliance", "shield-check"),
           ("creativity", "Creativity", "bulb"), ("technology", "Technology", "monitor"), ("ai", "AI & Digital", "robot"),
           ("customer", "Customer Service", "headset"), ("finance", "Finance", "coins")]
cat = open(os.path.join(R, "countries/Columbia/motherpages-lunch/talk-catalogue.md"), encoding="utf-8").read()
CK, FULL = {}, {}
for blk in re.split(r"^## ", cat, flags=re.M)[1:]:
    head, *lines = blk.splitlines()
    m = re.match(r"\d+ · (.+?) \((\d+)\)", head)
    if not m:
        continue
    k = re.search(r"Key (\w+) · Chip", blk).group(1)
    FULL[k] = m.group(1)
    for ln in lines:
        if ln.startswith("| ") and "`" in ln:
            CK[ln.split("|")[1].strip()] = k
nz = lambda t: re.sub(r"[^a-z0-9]", "", t.lower().replace("centre", "center").replace("behaviour", "behavior").replace("organisational", "organizational"))
CKN = {nz(k): v for k, v in CK.items()}
assert len(CKN) == 232 and sorted(FULL) == sorted(k for k, _, _ in AREAS17)
AR = [dict(key=f"a{i + 1}", ck=k, name=lab, icon=icn, tone=TONES[i % 8]) for i, (k, lab, icn) in enumerate(AREAS17)]
BYCK = {a["ck"]: a for a in AR}

# ---- the talk list (the engine): new area, search words and tone; grouped in the 17 areas' order, A–Z inside
a0 = out.index('<ol class="mlt-dir__list" aria-label="Lunch talks">') + len('<ol class="mlt-dir__list" aria-label="Lunch talks">')
a1 = out.index("</ol>", a0)
LI = re.compile(r'<li data-area="a\d+" data-s="[^"]*" style="--tone:#[0-9A-Fa-f]{6}">(<a href="[^"]+" target="_blank" rel="noopener"><span class="mlt-dn">00</span><span class="mlt-dt">([^<]+)</span>.*?</a>)</li>', re.S)
items = LI.findall(out[a0:a1])
assert len(items) == 232 and LI.sub("", out[a0:a1]).strip() == "", len(items)
rows = []
for inner, name in items:
    a = BYCK[CKN[nz(_h.unescape(name))]]
    s = ea(f"{_h.unescape(name).lower()} {a['name'].lower()} {FULL[a['ck']].lower()}")
    rows.append((AR.index(a), _h.unescape(name).lower(), f'<li data-area="{a["key"]}" data-s="{s}" style="--tone:{a["tone"]}">{inner}</li>'))
for a in AR:
    a["n"] = sum(1 for r in rows if AR[r[0]] is a)
assert [a["n"] for a in AR] == [16, 17, 8, 21, 18, 25, 19, 19, 24, 18, 11, 9, 8, 4, 6, 6, 3], [a["n"] for a in AR]
rows.sort(key=lambda r: (r[0], r[1]))
out = out[:a0] + "".join(r[2] for r in rows) + out[a1:]


def art(name, g, g2, d, size):
    return (f'<svg viewBox="0 0 100 100" width="{size}" height="{size}" aria-hidden="true" focusable="false">'
            f'{ca.ICONS[name](g, g2, d)}</svg>')


tone_art = lambda name, t, size: art(name, t, ca.mix(t, "#FFFFFF", .42), "#FFFFFF", size)
# on the solid area tile (the tone at 72 % over white): the glyph white, its second tone light, cut-outs the tile's colour
white_art = lambda name, t, size: art(name, "#FFFFFF", ca.mix(t, "#FFFFFF", .62), ca.mix(t, "#FFFFFF", .28), size)

# ---- the engine's area buttons (hidden once the script runs; the pills are made from them: label, count, tone)
f0 = out.index('<ul class="mlt-dir__side" aria-label="Talk areas">')
f1 = out.index("</ul>", f0)
side = out[f0:f1]
ALLB = re.search(r'<li><button type="button" class="mlt-dir__fb is-on" data-area="all".*?</button></li>', side, re.S).group(0)
FB = "".join(f'<li><button type="button" class="mlt-dir__fb" data-area="{a["key"]}" aria-pressed="false" data-short="{e(a["name"])}" '
             f'style="--tone:{a["tone"]}">{tone_art(a["icon"], a["tone"], 24)}<span>{e(a["name"])}</span><b>{a["n"]}</b></button></li>' for a in AR)
out = out[:f0] + '<ul class="mlt-dir__side" aria-label="Talk areas">' + ALLB + FB + out[f1:]

# ---- the hero's area tiles: 17, compact, no count (as Qatar's strip)
h0 = out.index('<ul class="mlt-ac mlt-acA mlt-icB" aria-label="Browse by area">')
h1 = out.index("</ul>", h0) + 5
TILES = "".join(f'<li><button type="button" class="mlt-atile" data-area="{a["key"]}" style="--tone:{a["tone"]}" '
                f'aria-label="{ea(a["name"])}: {a["n"]} topics"><span class="mlt-aic">{white_art(a["icon"], a["tone"], 34)}</span>'
                f'<span class="mlt-atx"><b>{e(a["name"])}</b></span></button></li>' for a in AR)
out = out[:h0] + f'<ul class="mlt-ac mlt-acA mlt-icB mlt-ac17" aria-label="Browse by area">{TILES}</ul>' + out[h1:]

# ---- the library pills in one scrolling row with arrows (Qatar / Columbia)
CHEV = lambda d: (f'<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
                  f'stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="{d}"/></svg>')
sub1('<div class="mlt-lvM__chips" role="group" aria-label="Talk areas"></div>',
     f'<div class="mlt-lvM__row"><button type="button" class="mlt-lvM__arr" data-dir="-1" aria-label="Scroll the areas left">{CHEV("m15 18-6-6 6-6")}</button>'
     '<div class="mlt-lvM__chips" role="group" aria-label="Talk areas"></div>'
     f'<button type="button" class="mlt-lvM__arr" data-dir="1" aria-label="Scroll the areas right">{CHEV("m9 18 6-6-6-6")}</button></div>')
# the script: arrows, glide, the chosen pill brought into view
sub1("mShow=MM.querySelector('.mlt-lvM__show'),mPage=0;",
     "mShow=MM.querySelector('.mlt-lvM__show'),mPage=0,mRow=MM.querySelector('.mlt-lvM__row');\n"
     " function arrows(){var m=mChips.scrollWidth-mChips.clientWidth,x=mChips.scrollLeft,st=x<=2,en=x>=m-2;mRow.classList.toggle('is-start',st);mRow.classList.toggle('is-end',en);\n"
     "  [].forEach.call(mRow.querySelectorAll('.mlt-lvM__arr'),function(b){b.disabled=b.getAttribute('data-dir')==='-1'?st:en;});}\n"
     " function glide(x){x=Math.max(0,Math.min(x,mChips.scrollWidth-mChips.clientWidth));var s0=mChips.scrollLeft;if(Math.abs(x-s0)<2)return;mChips.scrollTo({left:x,behavior:still?'auto':'smooth'});\n"
     "  setTimeout(function(){if(Math.abs(mChips.scrollLeft-s0)<2)mChips.scrollTo({left:x,behavior:'instant'});arrows();},450);}")
sub1("[].forEach.call(mChips.children,function(b){var on=b.getAttribute('data-area')===area;b.classList.toggle('is-on',on);b.setAttribute('aria-pressed',on?'true':'false');});",
     "[].forEach.call(mChips.children,function(b){var on=b.getAttribute('data-area')===area;b.classList.toggle('is-on',on);b.setAttribute('aria-pressed',on?'true':'false');});\n"
     "  if(!keep){var on=mChips.querySelector('.is-on');if(on){var l=on.offsetLeft-mChips.offsetLeft,r=l+on.offsetWidth;if(l<mChips.scrollLeft||r>mChips.scrollLeft+mChips.clientWidth)glide(l-(mChips.clientWidth-on.offsetWidth)/2);}}")
sub1("mPager.innerHTML=P>1?'<div>'+h+'</div><p>Page '+(mPage+1)+' of '+P+'</p>':'';};",
     "mPager.innerHTML=P>1?'<div>'+h+'</div><p>Page '+(mPage+1)+' of '+P+'</p>':'';arrows();};")
sub1("mChips.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;area=b.getAttribute('data-area');q.value='';apply();});",
     "mChips.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;area=b.getAttribute('data-area');q.value='';apply();});\n"
     " mChips.addEventListener('scroll',arrows,{passive:true});\n"
     " mRow.addEventListener('click',function(e){var b=e.target.closest('.mlt-lvM__arr');if(!b||b.disabled)return;glide(mChips.scrollLeft+(+b.getAttribute('data-dir'))*Math.max(160,mChips.clientWidth*.7));});")
assert out.index("var still=") < out.index("function glide(")

# ---- the promo card goes (its line is the At a Glance heading now, as Columbia)
p0 = out.index('<aside class="mlt-promo">')
p1 = out.index("</aside>", p0) + len("</aside>")
out = out[:p0] + out[p1:]

# ---------------------------------------------------------------- At a Glance (Columbia draft 12875)
FACTS = [("book", "#B12F67", "Topics", "232 practical, relevant talks"), ("clock", "#965400", "Session length", f"60{NB}minutes, longer on request"),
         ("monitor", "#4A4FC7", "Delivery", "Onsite or live online"), ("cap", "#7A3E8E", "Presented by", "Industry experts"),
         ("map-pin", "#8A4B2A", "Locations", "25 places across Seychelles"), ("chat", "#2A7348", "Reply time", f"Within 1{NB}business day")]
GRID = "".join(f'<div style="--tone:{t}"><span class="mlt-gl__ic">{tone_art(i, t, 26)}</span><dt>{dt}</dt><dd>{dd}</dd></div>' for i, t, dt, dd in FACTS)
STEPS = [("Pick a topic", "Browse the library above or ask us for a shortlist."), ("Tell us about your team", "The group, the goals and the dates you have in mind."),
         ("We tailor the talk", "Examples and activities fitted to your industry and audience."), ("Your team meets", "A 60-minute session, onsite or live online, anywhere in Seychelles.")]
g0 = out.index('<div class="mlt-wrap"><div class="mlt-gfd__in"><p class="mlt-pill">At a Glance</p>')
g1 = out.index("</ul></div></div></section>", g0) + len("</ul></div></div>")
assert out[g0:g1].count("<section") == 0 and 'class="mlt-gglass"' in out[g0:g1]
out = out[:g0] + ('<div class="mlt-wrap"><div class="mlt-gfd__in"><p class="mlt-pill">At a Glance</p>'
                  f'<h2 class="mlt-h2">230+{NB}Topics. Countless Learning Possibilities.</h2>\n'
                  '<p class="mlt-gfd__p">Short sessions. Practical ideas. Flexible delivery.</p><span class="mlt-gl__rule"></span>'
                  f'<dl class="mlt-gl__grid">{GRID}</dl>\n'
                  '<p class="mlt-gl__sub mlt-gl__sub--steps">How a lunch talk works</p><ol class="mlt-gsteps">'
                  + "".join(f"<li><b>{h}</b><span>{p}</span></li>" for h, p in STEPS) + "</ol></div></div>") + out[g1:]

# ---- Get in Touch: the trust line
sub1("<b>232</b> lunch talks · <b>8</b> topic areas", "<b>232</b> lunch talks · <b>17</b> topic areas")

# ---------------------------------------------------------------- CSS (appended at the end of the page's style block)
CSS = """
/* Tweaks 6 (user, 2026-12-16: "Follow Qatar's categories and adjust accordingly. And in the At a Glance, follow how Columbia
   implements it"). The hero's area tiles: Qatar's 17, compact, centred rows of 9 (6 under 1100px of page, 4 under 768,
   3 under 480), no count; the tile look stays this page's (dark glass, a solid area-colour icon tile, a colour foot line) */
.mlt-page ul.mlt-ac17{display:flex;flex-wrap:wrap;justify-content:center;gap:12px}
.mlt-page ul.mlt-ac17>li{flex:none;width:calc((100% - 96px) / 9)}
.mlt-page ul.mlt-ac17 .mlt-atile{flex-direction:column;justify-content:flex-start;align-items:center;gap:10px;min-height:120px;padding:16px 6px 18px;text-align:center}
.mlt-page ul.mlt-ac17 .mlt-aic{width:56px;height:56px}
.mlt-page ul.mlt-ac17 .mlt-atx{flex:none;align-items:center}
.mlt-page ul.mlt-ac17 .mlt-atx b{font-size:14px;font-weight:600;line-height:1.25;color:#fff;overflow-wrap:break-word}
@container (max-width:1100px){.mlt-page ul.mlt-ac17>li{width:calc((100% - 60px) / 6)}}
@container (max-width:767px){.mlt-page ul.mlt-ac17{gap:8px}.mlt-page ul.mlt-ac17>li{width:calc((100% - 24px) / 4)}.mlt-page ul.mlt-ac17 .mlt-atile{min-height:104px;gap:8px;padding:12px 4px 14px}.mlt-page ul.mlt-ac17 .mlt-aic{width:48px;height:48px}.mlt-page ul.mlt-ac17 .mlt-aic svg{width:30px;height:30px}.mlt-page ul.mlt-ac17 .mlt-atx b{font-size:13px}}
@container (max-width:480px){.mlt-page ul.mlt-ac17>li{width:calc((100% - 16px) / 3)}.mlt-page ul.mlt-ac17 .mlt-atile{padding-left:2px;padding-right:2px}.mlt-page ul.mlt-ac17 .mlt-atx{max-width:100%}.mlt-page ul.mlt-ac17 .mlt-atx b{font-size:12px;-webkit-hyphens:auto;hyphens:auto}}
/* the library pills: one row that scrolls sideways, arrow discs at both ends, a fade where more lie beyond (Qatar) */
.mlt-page .mlt-lvM__row{display:flex;align-items:center;gap:8px;margin:20px 0 22px}
.mlt-page .mlt-lvM__row .mlt-lvM__chips{flex:1;min-width:0;margin:0;padding:2px 0;flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 36px,#000 calc(100% - 36px),transparent);mask-image:linear-gradient(90deg,transparent 0,#000 36px,#000 calc(100% - 36px),transparent)}
.mlt-page .mlt-lvM__row.is-start .mlt-lvM__chips{-webkit-mask-image:linear-gradient(90deg,#000 calc(100% - 36px),transparent);mask-image:linear-gradient(90deg,#000 calc(100% - 36px),transparent)}
.mlt-page .mlt-lvM__row.is-end .mlt-lvM__chips{-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 36px);mask-image:linear-gradient(90deg,transparent 0,#000 36px)}
.mlt-page .mlt-lvM__row.is-start.is-end .mlt-lvM__chips{-webkit-mask-image:none;mask-image:none}
.mlt-page .mlt-lvM__row .mlt-lvM__chips::-webkit-scrollbar{display:none}
.mlt-page .mlt-lvM__row .mlt-lvM__chips button{flex:none}
.mlt-page .mlt-lvM__arr{flex:none;display:grid;place-items:center;width:40px;height:40px;padding:0;border:1px solid #EBD7E0;border-radius:50%;background:#fff;color:#2D1B3D;box-shadow:0 4px 12px rgba(45,27,61,.06);cursor:pointer;transition:background-color .2s var(--ease),opacity .2s var(--ease)}
.mlt-page .mlt-lvM__arr:hover{background:#F8E9EF}
.mlt-page .mlt-lvM__arr:disabled{opacity:.35;cursor:default;background:#fff}
.mlt-page .mlt-lvM__arr:focus-visible{outline:2px solid #B12F67;outline-offset:2px}
@container (max-width:767px){.mlt-page .mlt-lvM__arr{width:36px;height:36px}}
/* At a Glance as Columbia: the heading and its line, the six facts, how a lunch talk works in four numbered glass steps
   (in place of the topic-area list) */
.mlt-page .mlt-gfd .mlt-h2{text-wrap:balance}
.mlt-page .mlt-gfd__p{margin:8px 0 0;font-size:17px;line-height:1.5;color:#DCE4F0}
.mlt-page .mlt-gl__sub--steps{margin-top:32px}
.mlt-page ol.mlt-gsteps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;counter-reset:g}
.mlt-page .mlt-gsteps li{counter-increment:g;display:grid;grid-template-columns:32px minmax(0,1fr);column-gap:12px;row-gap:2px;margin:0;padding:12px 14px 12px 10px;border:1px solid rgba(255,255,255,.18);border-radius:10px;background:rgba(255,255,255,.07)}
.mlt-page .mlt-gsteps li::before{content:counter(g);grid-row:1 / 3;width:32px;height:32px;border-radius:50%;background:#FFB547;color:#2D1B3D;font:800 15px/32px var(--hf);text-align:center}
.mlt-page .mlt-gsteps b{font:700 15px/1.3 var(--hf);color:#fff}
.mlt-page .mlt-gsteps span{font-size:14px;line-height:1.45;color:#DCE4F0}
@container (max-width:560px){.mlt-page ol.mlt-gsteps{grid-template-columns:minmax(0,1fr)}}
"""
s0 = out.index("<style")
s1 = out.index("</style>", s0)
out = out[:s1] + CSS + out[s1:]

# ---------------------------------------------------------------- checks
assert out.count('class="mlt-atile"') == 17 and out.count('class="mlt-dir__fb"') == 17
assert len(re.findall(r'<li data-area="a\d+" data-s=', out)) == 232
assert 'class="mlt-gglass"' not in out and '<aside class="mlt-promo">' not in out
assert "Topic areas</p>" not in out
open(OUT, "w", encoding="utf-8").write(out)
print({"out": os.path.relpath(OUT, R), "bytes": len(out.encode()), "sha": hashlib.sha256(out.encode()).hexdigest()[:16],
       "areas": [(a["name"], a["n"], a["tone"]) for a in AR]})
