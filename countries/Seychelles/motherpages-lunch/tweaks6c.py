#!/usr/bin/env python3
"""Seychelles lunch mother page, Tweaks 6 follow-up 2 (2026-12-16): draft 15384 as saved (sha 0976a5f0224746f8 = the output of
tweaks6b.py) → Qatar's pager, and the Get in Touch step titles on one line.

The user: *"Follow Qatar's pager as well."* and, on the third step of the side card ("Book your lunch session", marked):
*"1 line only"*.
- **Pager B** as Qatar (`countries/Qatar/motherpages-lunch/DESIGN.md` → Library; the code as Columbia's copy of it): white
  arrow discs (44px) ringed in the primary colour either side of borderless plum numbers, the current page a hibiscus disc,
  "…" for gaps, never "Page n of N"; one fixed width on every page: always 7 number slots of 40px (26px under 480px of
  page): first, last, the current page and its neighbours, gaps as slots. The old pager's CSS (pills, "‹ Prev", the
  "Page n of N" line) goes.
- **Steps:** each title on one line (`white-space:nowrap`); the third reads "Book your talk" (the old words need 167px,
  the column has 130 at 1440).

Input: shared/tools/.bridge/out/seychelles-motherpages-lunch-t6c.html. Output: …-t6d.html, saved by
kti.elPut(15384, …, {expectSha, formId: 15051}). A record of this save, not a builder.

  python3 -I countries/Seychelles/motherpages-lunch/tweaks6c.py
"""
import hashlib
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
SRC = os.path.join(R, "shared/tools/.bridge/out/seychelles-motherpages-lunch-t6c.html")
OUT = os.path.join(R, "shared/tools/.bridge/out/seychelles-motherpages-lunch-t6d.html")
out = open(SRC, encoding="utf-8").read()
assert hashlib.sha256(out.encode()).hexdigest()[:16] == "0976a5f0224746f8"


def sub1(old, new):
    global out
    assert out.count(old) == 1, (out.count(old), old[:120])
    out = out.replace(old, new)


# ---- the steps: one line each
sub1("<b>Book your lunch session</b>", "<b>Book your talk</b>")

# ---- the pager: Qatar's Pager B (script)
p0 = out.index("  var h='',L=[],i;for(i=0;i<P;i++)")
p1 = out.index("mPager.innerHTML=P>1?'<div>'+h+'</div><p>Page '+(mPage+1)+' of '+P+'</p>':'';arrows();};", p0)
p1 = out.index("};", p1) + 2
out = out[:p0] + (
    "  var SL=P<=7?Array.apply(null,Array(P)).map(function(_,k){return k;}):mPage<4?[0,1,2,3,4,-1,P-1]:mPage>P-5?[0,-1,P-5,P-4,P-3,P-2,P-1]:[0,-1,mPage-1,mPage,mPage+1,-1,P-1];\n"
    "  function arr(dd){var p=mPage+dd,dis=dd<0?mPage===0:mPage>=P-1;return '<button type=\"button\" class=\"mlt-pg__arr\" data-p=\"'+p+'\"'+(dis?' disabled':'')+' aria-label=\"'+(dd<0?'Previous':'Next')+' page\">'+(dd<0?CHL:CHR)+'</button>';}\n"
    "  function nums(){return SL.map(function(p){return p<0?'<span class=\"mlt-pg__gap\">…</span>':'<button type=\"button\" data-p=\"'+p+'\"'+(p===mPage?' class=\"is-on\" aria-current=\"page\"':'')+' aria-label=\"Page '+(p+1)+' of '+P+'\">'+(p+1)+'</button>';}).join('');}\n"
    "  mPager.innerHTML=P>1?arr(-1)+'<span class=\"mlt-pg__row\">'+nums()+'</span>'+arr(1):'';arrows();};") + out[p1:]
sub1("function mHash(s){",
     "var CHL='<svg viewBox=\"0 0 24 24\" width=\"18\" height=\"18\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.2\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\" focusable=\"false\"><path d=\"m15 18-6-6 6-6\"/></svg>',CHR=CHL.replace('m15 18-6-6 6-6','m9 18 6-6-6-6');\n"
     "function mHash(s){")
assert "Page '+(mPage+1)+' of '+P" not in out and "‹ Prev" not in out

# ---- the old pager CSS out (eight plain rules, none grouped)
st0, st1 = out.index("<style"), out.index("</style>")
st = out[st0:st1]
st, k = re.subn(r"\.mlt-page \.mlt-lvM__pager(?: div| button| button:hover| button\.is-on| button:disabled| span| p)?\{[^}]*\}\n?", "", st)
assert k == 8, k
CSS = """
/* Tweaks 6 follow-up 2 (user, 2026-12-16: "Follow Qatar's pager as well"): Pager B, white arrow discs ringed in hibiscus
   either side of borderless plum numbers, the current page a hibiscus disc; one fixed width on every page (7 slots of 40px,
   26px under 480px of page), so the arrows never move. The Get in Touch step titles on one line ("1 line only") */
.mlt-page .mlt-lvM__pager{--slot:40px;display:flex;align-items:center;justify-content:center;gap:8px;flex-wrap:nowrap;margin-top:30px}
.mlt-page .mlt-lvM__pager button{display:inline-grid;place-items:center;margin:0;padding:0;border:0;background:none;cursor:pointer;font:700 14px/1 var(--hf);color:#2D1B3D;transition:background-color .2s var(--ease),color .2s var(--ease)}
.mlt-page .mlt-lvM__pager button:disabled{opacity:.35;cursor:default}
.mlt-page .mlt-lvM__pager button:focus-visible{outline:2px solid #B12F67;outline-offset:2px}
.mlt-page .mlt-lvM__pager .mlt-pg__arr{width:44px;height:44px;border:1.5px solid #B12F67;border-radius:50%;background:#fff;color:#B12F67;box-shadow:0 4px 12px rgba(45,27,61,.06)}
.mlt-page .mlt-lvM__pager .mlt-pg__arr:not(:disabled):hover{background:#F8E9EF}
.mlt-page .mlt-lvM__pager .mlt-pg__row{display:inline-flex;align-items:center;justify-content:center;gap:4px;width:calc(7 * var(--slot) + 24px)}
.mlt-page .mlt-lvM__pager .mlt-pg__row button,.mlt-page .mlt-lvM__pager .mlt-pg__gap{flex:none;width:var(--slot);height:40px;border-radius:50%}
.mlt-page .mlt-lvM__pager .mlt-pg__gap{display:inline-grid;place-items:center;color:#6B6070;font-weight:700}
.mlt-page .mlt-lvM__pager .mlt-pg__row button:hover{background:#F8E9EF;color:#A12A5D}
.mlt-page .mlt-lvM__pager .mlt-pg__row button.is-on{background:#B12F67;color:#fff}
@container (max-width:480px){.mlt-page .mlt-lvM__pager{--slot:26px;gap:6px}.mlt-page .mlt-lvM__pager button{font-size:13px}.mlt-page .mlt-lvM__pager .mlt-pg__arr{width:36px;height:36px}.mlt-page .mlt-lvM__pager .mlt-pg__row{gap:2px;width:calc(7 * var(--slot) + 12px)}.mlt-page .mlt-lvM__pager .mlt-pg__row button,.mlt-page .mlt-lvM__pager .mlt-pg__gap{height:34px}}
.mlt-page .mlt-gt__steps li b{white-space:nowrap}
"""
out = out[:st0] + st + CSS + out[st1:]
open(OUT, "w", encoding="utf-8").write(out)
print({"out": os.path.relpath(OUT, R), "bytes": len(out.encode()), "sha": hashlib.sha256(out.encode()).hexdigest()[:16]})
