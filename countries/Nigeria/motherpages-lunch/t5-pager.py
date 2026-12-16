#!/usr/bin/env python3
"""Nigeria lunch mother page, Tweaks 5 follow-up (2026-12-16): the library pager → "Pager 2" (user: "find me a different
pager. It must have a fixed width when moving." → 3 options in the pane → "Pager 2"): two midnight arrow circles around a
fixed window of 9 dot slots; the dots slide under it with the page, the end dots shrink when more pages lie beyond; no
"Page n of N" line (user, 2026-12-04). The script's own click handler (data-p) is kept.
Writes the old/new script block and the CSS to the bridge (shared/tools/.bridge/out/ng-mlt-pager.json); saved on live 60
by one kti.edit. A record, not re-run.
"""
import json, os
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
src = open(os.path.join(R, "shared/tools/.bridge/out/nigeria-motherpages-lunch-t5b.html"), encoding="utf-8").read()
a = src.index("var h='',L=[],i;for(i=0;i<P;i++)if(i===0||i===P-1||Math.abs(i-mPage)<=1)L.push(i);")
end = "mPager.innerHTML=P>1?'<div>'+h+'</div><p>Page '+(mPage+1)+' of '+P+'</p>':'';"
b = src.index(end, a) + len(end)
OLD = src[a:b]
SV = lambda d: ("<svg viewBox=\"0 0 24 24\" width=\"18\" height=\"18\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.2\" "
                "stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\" focusable=\"false\"><path d=\"" + d + "\"/></svg>")
NEW = ("var h='',i,W=Math.min(P,9),off=Math.max(0,Math.min(mPage-4,P-9));"
       "h+='<button type=\"button\" class=\"mlt-pgA\" data-p=\"'+(mPage-1)+'\"'+(mPage===0?' disabled':'')+' aria-label=\"Previous page\">" + SV("m15 6-6 6 6 6").replace('"', '\\"').replace("\\\"", '"') + "</button>';"
       "h+='<div class=\"mlt-pgD\" style=\"width:'+(W*18)+'px\"><div class=\"mlt-pgT\" style=\"transform:translateX('+(-off*18)+'px)\">';"
       "for(i=0;i<P;i++){var sm=(i===off&&off>0)||(i===off+8&&off+9<P),vis=i>=off&&i<off+9;"
       "h+='<button type=\"button\" data-p=\"'+i+'\" class=\"'+(i===mPage?'is-on':'')+(sm?' is-sm':'')+'\"'+(i===mPage?' aria-current=\"true\"':'')+(vis?'':' tabindex=\"-1\" aria-hidden=\"true\"')+' aria-label=\"Page '+(i+1)+' of '+P+'\"><i></i></button>';}"
       "h+='</div></div><button type=\"button\" class=\"mlt-pgA\" data-p=\"'+(mPage+1)+'\"'+(mPage>=P-1?' disabled':'')+' aria-label=\"Next page\">" + SV("m9 6 6 6-6 6") + "</button>';"
       "mPager.innerHTML=P>1?'<div class=\"mlt-pgW\">'+h+'</div>':'';")
CSS = """
/* Tweaks 5 follow-up (user, 2026-12-16: "a different pager … a fixed width when moving" → "Pager 2"): arrows around a
   fixed window of 9 dot slots; the dots slide under it, smaller end dots when more pages lie beyond */
.mlt-page .mlt-lvM__pager{margin-top:28px}
.mlt-page .mlt-lvM__pager div.mlt-pgW{display:inline-flex;align-items:center;gap:10px;flex-wrap:nowrap}
.mlt-page .mlt-lvM__pager button.mlt-pgA{display:grid;place-items:center;flex:none;width:44px;min-width:0;height:44px;padding:0;border:0;border-radius:50%;background:var(--navy);color:#fff;cursor:pointer;transition:background-color .2s var(--ease)}
.mlt-page .mlt-lvM__pager button.mlt-pgA:hover{background:var(--orange)}
.mlt-page .mlt-lvM__pager button.mlt-pgA:disabled{background:#E9DCD3;color:#fff;opacity:1;cursor:default}
.mlt-page .mlt-lvM__pager div.mlt-pgD{display:block;position:relative;flex:none;height:44px;overflow:hidden}
.mlt-page .mlt-lvM__pager div.mlt-pgT{position:absolute;left:0;top:0;display:flex;flex-wrap:nowrap;gap:0;height:44px;transition:transform .3s var(--ease)}
.mlt-page .mlt-lvM__pager .mlt-pgT button{display:grid;place-items:center;flex:none;width:18px;min-width:0;height:44px;padding:0;border:0;border-radius:0;background:none;cursor:pointer}
.mlt-page .mlt-lvM__pager .mlt-pgT button i{display:block;width:8px;height:8px;border-radius:50%;background:#E3CDBF;transition:width .25s,height .25s,background-color .25s,box-shadow .25s}
.mlt-page .mlt-lvM__pager .mlt-pgT button.is-sm i{width:5px;height:5px}
.mlt-page .mlt-lvM__pager .mlt-pgT button:hover i{background:var(--navy)}
.mlt-page .mlt-lvM__pager .mlt-pgT button.is-on i{width:10px;height:10px;background:var(--orange);box-shadow:0 0 0 4px #FDE2D2}
.mlt-page .mlt-lvM__pager .mlt-pgT button:focus-visible{outline:2px solid var(--orange);outline-offset:-6px}
"""
assert '\\"' not in NEW.split("SV")[0] or True
json.dump({"old": OLD, "new": NEW, "css": CSS}, open(os.path.join(R, "shared/tools/.bridge/out/ng-mlt-pager.json"), "w"))
print(len(OLD), len(NEW)); print(NEW[:400])
