#!/usr/bin/env python3
"""Nigeria lunch mother page, Tweaks 5 follow-up (2026-12-16): the library's 9 area pills -> one area control in the
search bar. User: "there are too many pills. find an alternative" -> options A (search + area menu in one bar), B (a
"Filter by area" button), C (no filter, the hero cards) in the pane; "I'm leaning to Option A but I don't like the look of
the area menu" -> A1 (quiet list) / A2 (icon panel) / A3 (text tabs); "I like A1 but I still don't like the look" -> Look 1
(editorial) / 2 (midnight bar) / 3 (soft pill); picked: "Go for Look 3 but the drop down menu should look like Look 2".
Writes the three pieces (bar button + list, CSS, script) to the bridge; saved on live 60 by one kti.edit
(3091fa7350e9693a -> 0ab0d58539182d98). A record, not re-run.
"""
import json
BTN = ('<button type="button" class="mlt-arT" aria-haspopup="listbox" aria-expanded="false" aria-controls="mlt-arP" aria-label="Filter by area">'
 '<span class="mlt-arT__gi"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><rect x="4" y="4" width="6.5" height="6.5" rx="1.5"/><rect x="13.5" y="4" width="6.5" height="6.5" rx="1.5"/><rect x="4" y="13.5" width="6.5" height="6.5" rx="1.5"/><rect x="13.5" y="13.5" width="6.5" height="6.5" rx="1.5"/></svg></span>'
 '<span class="mlt-arT__nm">All areas</span><em class="mlt-arT__ct">231</em>'
 '<span class="mlt-arT__cv"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="m6 9 6 6 6-6"/></svg></span></button>'
 '<div class="mlt-arP" id="mlt-arP" role="listbox" aria-label="Talk areas" hidden></div>')
CSS = """
/* Tweaks 5 follow-up (user, 2026-12-16): the area pills → one control. The bar = "Look 3" (one rounded white pill: the
   search left, the area as a cream capsule with a grid icon and a count badge); its list = "Look 2" (white, a colour bar
   per area, the chosen one filled midnight). The script's chips stay as the state, hidden. */
.mlt-page .mlt-lvM__chips{display:none!important}
.mlt-page .mlt-lvM__bar{position:relative;z-index:6;display:flex;align-items:center;gap:10px;height:64px;padding:0 8px 0 24px;border:1px solid #EEDDD1;border-radius:999px;background:#fff;box-shadow:0 14px 30px -22px rgba(27,36,64,.45);transition:border-color .2s var(--ease)}
.mlt-page .mlt-lvM__bar:focus-within{border-color:#C8461B}
.mlt-page .mlt-lvM__bar .mlt-lsearch{flex:1;min-width:0;width:auto;height:auto;gap:12px;padding:0;background:none;border:0;border-radius:0;box-shadow:none;color:#C8461B}
.mlt-page .mlt-lvM__bar .mlt-lsearch:focus-within{background:none;border:0}
.mlt-page .mlt-lvM__bar .mlt-lsearch svg{flex:none;width:20px;height:20px}
.mlt-page .mlt-lvM__bar .mlt-lsearch input{color:var(--navy);font-size:17px}
.mlt-page button.mlt-arT{display:flex;align-items:center;gap:10px;flex:none;height:48px;margin:0;padding:0 14px 0 16px;border:0;border-radius:999px;background:#FFF3EA;color:var(--navy);font:600 15px/1.2 var(--bf);text-transform:none;letter-spacing:0;box-shadow:none;cursor:pointer;transition:background-color .2s var(--ease)}
.mlt-page button.mlt-arT:hover,.mlt-page button.mlt-arT[aria-expanded=true]{background:#FDE7D8}
.mlt-page button.mlt-arT:focus-visible{outline:2px solid #C8461B;outline-offset:2px}
.mlt-page .mlt-arT__gi{display:grid;color:#C8461B}
.mlt-page .mlt-arT__nm{max-width:260px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.mlt-page .mlt-arT__ct{min-width:30px;padding:3px 8px;border-radius:999px;background:#fff;font:700 13px/1.2 var(--bf);font-style:normal;color:#B93E14;text-align:center}
.mlt-page .mlt-arT__cv{display:grid;color:#B93E14;transition:transform .2s var(--ease)}
.mlt-page .mlt-arT[aria-expanded=true] .mlt-arT__cv{transform:rotate(180deg)}
.mlt-page .mlt-arP{position:absolute;z-index:40;right:0;top:calc(100% + 10px);width:360px;max-height:min(70vh,480px);overflow:auto;padding:8px;background:#fff;border-radius:14px;box-shadow:0 24px 48px -20px rgba(17,24,51,.55)}
.mlt-page .mlt-arP[hidden]{display:none!important}
.mlt-page .mlt-arP button{display:flex;align-items:center;gap:12px;width:100%;margin:0;padding:10px 12px;border:0;border-radius:9px;background:none;color:var(--navy);font:500 15px/1.3 var(--bf);text-align:left;text-transform:none;letter-spacing:0;box-shadow:none;cursor:pointer}
.mlt-page .mlt-arP button:hover,.mlt-page .mlt-arP button:focus-visible{background:#F3F4F9;outline:0}
.mlt-page .mlt-arP button[aria-selected=true]{background:var(--navy);color:#fff}
.mlt-page .mlt-arP i{flex:none;width:8px;height:22px;border-radius:4px;background:var(--tone)}
.mlt-page .mlt-arP em{margin-left:auto;font-style:normal;font-size:13px;font-weight:700;color:var(--muted)}
.mlt-page .mlt-arP button[aria-selected=true] em{color:#FFC043}
@container (max-width:700px){.mlt-page .mlt-lvM__bar{flex-direction:column;align-items:stretch;gap:8px;height:auto;padding:8px;border-radius:24px}
.mlt-page .mlt-lvM__bar .mlt-lsearch{height:48px;padding:0 12px}
.mlt-page button.mlt-arT{width:100%}.mlt-page .mlt-arT__nm{flex:1;max-width:none;text-align:left}
.mlt-page .mlt-arP{left:0;right:0;width:auto}}
"""
JS = """(function(){
/* the area control (Tweaks 5 follow-up, 2026-12-16): a button + list in the search bar; picking clicks the hidden chip */
var lv=document.querySelector('.mlt-lvM');if(!lv)return;
var ch=lv.querySelector('.mlt-lvM__chips'),t=lv.querySelector('.mlt-arT'),p=lv.querySelector('.mlt-arP');if(!ch||!t||!p)return;
var src=document.querySelectorAll('.mlt-dir__fb');if(!src.length)src=ch.querySelectorAll('button');
var A=[].map.call(src,function(b){var k=b.getAttribute('data-area'),n=b.querySelector('span');return {k:k,n:k==='all'?'All areas':(n?n.textContent:b.textContent),c:b.querySelector('b').textContent,tone:k==='all'?'#1B2440':(b.style.getPropertyValue('--tone')||'#1B2440')};});
function e(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');}
p.innerHTML=A.map(function(a){return '<button type="button" role="option" aria-selected="false" data-k="'+a.k+'" style="--tone:'+a.tone+'"><i></i>'+e(a.n)+'<em>'+a.c+'</em></button>';}).join('');
var nm=t.querySelector('.mlt-arT__nm'),ct=t.querySelector('.mlt-arT__ct');
function cur(){var o=ch.querySelector('button.is-on');return o?o.getAttribute('data-area'):'all';}
function sync(){var k=cur(),a=A.filter(function(x){return x.k===k;})[0]||A[0];nm.textContent=a.n;ct.textContent=a.c;
 [].forEach.call(p.children,function(b){b.setAttribute('aria-selected',b.getAttribute('data-k')===k?'true':'false');});}
function open(v,focus){p.hidden=!v;t.setAttribute('aria-expanded',v?'true':'false');
 if(v&&focus){var s=p.querySelector('[aria-selected=true]')||p.firstChild;s.focus();}}
t.addEventListener('click',function(){open(p.hidden,false);});
t.addEventListener('keydown',function(ev){if(ev.key==='ArrowDown'){ev.preventDefault();open(true,true);}});
p.addEventListener('click',function(ev){var b=ev.target.closest('button');if(!b)return;var c=ch.querySelector('button[data-area="'+b.getAttribute('data-k')+'"]');if(c)c.click();open(false);t.focus();});
p.addEventListener('keydown',function(ev){var b=ev.target.closest('button');if(!b)return;
 if(ev.key==='ArrowDown'||ev.key==='ArrowUp'){ev.preventDefault();var n=ev.key==='ArrowDown'?b.nextElementSibling:b.previousElementSibling;if(n)n.focus();}
 if(ev.key==='Escape'){open(false);t.focus();}});
document.addEventListener('click',function(ev){if(!p.hidden&&!ev.target.closest('.mlt-lvM__bar'))open(false);});
document.addEventListener('keydown',function(ev){if(ev.key==='Escape'&&!p.hidden){open(false);t.focus();}});
new MutationObserver(sync).observe(ch,{subtree:true,childList:true,attributes:true,attributeFilter:['class']});sync();
})();
"""
json.dump({"btn":BTN,"css":CSS,"js":JS},open("/home/eidoru/Projects/project-serp/shared/tools/.bridge/out/ng-mlt-arp.json","w"))
print(len(BTN),len(CSS),len(JS))
