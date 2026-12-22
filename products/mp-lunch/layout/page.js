(function(){
if(window.mltInit)return;window.mltInit=1;
var root=document.querySelector('.mlt-page');if(!root)return;root.classList.add('mlt-js');
var still=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function go(t){var bar=document.getElementById('wpadminbar'),off=(bar?bar.offsetHeight:0)+12;window.scrollTo({top:t.getBoundingClientRect().top+window.pageYOffset-off,behavior:still?'auto':'smooth'});}
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('.mlt-page a[href^="#mlt-"]');if(!a)return;var t=document.getElementById(a.getAttribute('href').slice(1));if(!t)return;e.preventDefault();go(t);});
var AREAS=@@AREAS@@,AK={};AREAS.forEach(function(a){AK[a.k]=a;});
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function norm(s){return (s||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[\u2019]/g,"'").replace(/&/g,'and').replace(/\s+/g,' ').trim();}
var ARW='<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M5 12h14M13 6l6 6-6 6"/></svg>';
var CHL='<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="m15 18-6-6 6-6"/></svg>',CHR=CHL.replace('m15 18-6-6 6-6','m9 18 6-6-6-6');
var TALKS=[].map.call(root.querySelectorAll('.mlt-src li'),function(li){var a=li.querySelector('a');return {n:li.querySelector('.mlt-tt').textContent,u:a.href,k:li.getAttribute('data-area'),s:norm(li.getAttribute('data-s')),d:li.getAttribute('data-d')||''};});
var N=TALKS.length,lib=document.getElementById('mlt-topics');
/* the library, drawn from the plain list ol.mlt-src: fixed-size cards, area pills in one scrolling row, numbered pages */
var SHAPES=@@SHAPES@@,mArea='all',LIBS=[];
function hash(s){var h=0;for(var i=0;i<s.length;i++)h=(h*31+s.charCodeAt(i))>>>0;return h;}
function cnt(k){return k==='all'?N:TALKS.filter(function(x){return x.k===k;}).length;}
var LIST=[{k:'all',n:'All topics',t:'var(--brand)'}].concat(AREAS);
function Lib(M){var mq=M.querySelector('.mlt-mq'),mChips=M.querySelector('.mlt-lvM__chips'),mRow=M.querySelector('.mlt-lvM__row'),mGrid=M.querySelector('.mlt-lvM__grid'),mPager=M.querySelector('.mlt-lvM__pager'),mShow=M.querySelector('.mlt-lvM__show'),mPage=0;
 mChips.innerHTML=LIST.map(function(a){return '<button type="button" data-area="'+a.k+'" style="--tone:'+a.t+'" aria-pressed="false"><i></i>'+esc(a.n)+' <b>'+cnt(a.k)+'</b></button>';}).join('');
 function arrows(){var m=mChips.scrollWidth-mChips.clientWidth,x=mChips.scrollLeft,st=x<=2,en=x>=m-2;mRow.classList.toggle('is-start',st);mRow.classList.toggle('is-end',en);
  [].forEach.call(mRow.querySelectorAll('.mlt-lvM__arr'),function(b){b.disabled=b.getAttribute('data-dir')==='-1'?st:en;});}
 function glide(x){x=Math.max(0,Math.min(x,mChips.scrollWidth-mChips.clientWidth));var s0=mChips.scrollLeft;if(Math.abs(x-s0)<2)return;mChips.scrollTo({left:x,behavior:still?'auto':'smooth'});
  setTimeout(function(){if(Math.abs(mChips.scrollLeft-s0)<2)mChips.scrollTo({left:x,behavior:'instant'});arrows();},450);}
 function render(keep){var t=norm(mq.value),sh=TALKS.filter(function(x){return (mArea==='all'||x.k===mArea)&&(!t||x.s.indexOf(t)!==-1);}),pp=M.clientWidth<700?6:12,P=Math.max(1,Math.ceil(sh.length/pp));
  if(!keep)mPage=0;mPage=Math.min(mPage,P-1);
  [].forEach.call(mChips.children,function(b){var on=b.getAttribute('data-area')===mArea;b.classList.toggle('is-on',on);b.setAttribute('aria-pressed',on?'true':'false');});
  if(!keep){var on=mChips.querySelector('.is-on');if(on){var l=on.offsetLeft-mChips.offsetLeft,r=l+on.offsetWidth;if(l<mChips.scrollLeft||r>mChips.scrollLeft+mChips.clientWidth)glide(l-(mChips.clientWidth-on.offsetWidth)/2);}}
  mShow.innerHTML=sh.length?'Showing <b>'+(mPage*pp+1)+'–'+Math.min(sh.length,mPage*pp+pp)+'</b> of '+sh.length+(sh.length===1?' topic':' topics'):'No topic matches';
  mGrid.innerHTML=sh.length?sh.slice(mPage*pp,mPage*pp+pp).map(function(x){var a=AK[x.k],s=SHAPES[a.b][hash(x.n)%6];
   return '<li><a class="mlt-mc" href="'+esc(x.u)+'" target="_blank" rel="noopener" style="--tone:'+a.bt+';--bbg:'+a.bb+';--blab:'+a.bl+'"><span class="mlt-mc__hd"><span class="mlt-mc__a">'+esc(a.n)+'</span><span class="mlt-mc__sh">'+s+'</span></span>'+
   '<span class="mlt-mc__bd"><span class="mlt-mc__t">'+esc(x.n)+'</span>'+(x.d?'<span class="mlt-mc__d">'+esc(x.d)+'</span>':'')+'<span class="mlt-mc__btn">View Talk '+ARW+'</span></span></a></li>';}).join('')
   :'<li class="mlt-lvM__none">No topic matches your search. <button type="button" class="mlt-reset">Show all '+N+' topics</button></li>';
  var SL=P<=7?Array.apply(null,Array(P)).map(function(_,k){return k;}):mPage<4?[0,1,2,3,4,-1,P-1]:mPage>P-5?[0,-1,P-5,P-4,P-3,P-2,P-1]:[0,-1,mPage-1,mPage,mPage+1,-1,P-1];
  function arr(dd){var p=mPage+dd,dis=dd<0?mPage===0:mPage>=P-1;return '<button type="button" class="mlt-pg__arr" data-p="'+p+'"'+(dis?' disabled':'')+' aria-label="'+(dd<0?'Previous':'Next')+' page">'+(dd<0?CHL:CHR)+'</button>';}
  function nums(){return SL.map(function(p){return p<0?'<span class="mlt-pg__gap">…</span>':'<button type="button" data-p="'+p+'"'+(p===mPage?' class="is-on" aria-current="page"':'')+' aria-label="Page '+(p+1)+' of '+P+'">'+(p+1)+'</button>';}).join('');}
  mPager.innerHTML=P>1?arr(-1)+'<span class="mlt-pg__row">'+nums()+'</span>'+arr(1):'';arrows();}
 mChips.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;setArea(b.getAttribute('data-area'),false);});mChips.addEventListener('scroll',arrows,{passive:true});
 mRow.addEventListener('click',function(e){var b=e.target.closest('.mlt-lvM__arr');if(!b||b.disabled)return;glide(mChips.scrollLeft+(+b.getAttribute('data-dir'))*Math.max(160,mChips.clientWidth*.7));});
 mq.addEventListener('input',function(){mArea='all';strip.forEach(function(b){b.setAttribute('aria-pressed','false');});render();});
 M.addEventListener('click',function(e){var b=e.target.closest('.mlt-lvM__pager button');if(!b||b.disabled)return;mPage=+b.getAttribute('data-p');render(true);if(M.getBoundingClientRect().top<0)go(M);});
 mGrid.addEventListener('click',function(e){if(e.target.closest('.mlt-reset'))setArea('all',false);});
 var rw=M.clientWidth;window.addEventListener('resize',function(){if(M.clientWidth!==rw){rw=M.clientWidth;render(true);}else arrows();});
 return {M:M,render:render,clear:function(){mq.value='';}};}
/* one chosen area for the whole page: the area strip and the library's pills */
var strip=[].slice.call(root.querySelectorAll('.mlt-cats .mlt-atile'));
function setArea(k,scroll){mArea=k;LIBS.forEach(function(l){l.clear();});
 strip.forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-area')===k?'true':'false');});
 LIBS.forEach(function(l){l.render();});if(scroll)go(lib);}
root.addEventListener('click',function(e){var t=e.target.closest('.mlt-atile');if(!t)return;setArea(t.getAttribute('aria-pressed')==='true'?'all':t.getAttribute('data-area'),true);});
[].forEach.call(root.querySelectorAll('.mlt-lvM'),function(M){LIBS.push(Lib(M));});
LIBS.forEach(function(l){l.render();});
})();
(function(){
/* the phone's dial code drawn as an input on the number's baseline: font, line box, padding and
   height copied from the number field at each fit; padding 0 inline (the phone plugin pads every input by the flag) */
if(window.mltDialInit)return;window.mltDialInit=1;
function fit(){document.querySelectorAll('.mlt-page .mlt-form .iti').forEach(function(it){var dc=it.querySelector('.iti__selected-dial-code'),num=it.querySelector('input.forminator-input');if(!dc||!num)return;var o=it.querySelector('input.mlt-dial');
 if(!o){o=document.createElement('input');o.type='text';o.className='mlt-dial';o.readOnly=true;o.tabIndex=-1;o.setAttribute('aria-hidden','true');it.appendChild(o);it.classList.add('mlt-dialx');new MutationObserver(fit).observe(dc,{childList:true,characterData:true,subtree:true});}
 var cs=getComputedStyle(num);['fontFamily','fontSize','fontWeight','lineHeight','letterSpacing'].forEach(function(k){o.style[k]=cs[k];});
 o.style.setProperty('padding-left','0','important');o.style.setProperty('padding-right','0','important');o.style.paddingTop=cs.paddingTop;o.style.paddingBottom=cs.paddingBottom;
 o.style.height=num.offsetHeight+'px';o.style.top=(num.getBoundingClientRect().top-it.getBoundingClientRect().top)+'px';
 o.value=dc.textContent.trim();var ir=it.getBoundingClientRect(),r=dc.getBoundingClientRect();o.style.left=(r.left-ir.left)+'px';o.style.width=(r.width+4)+'px';});}
var n=0,iv=setInterval(function(){fit();if(document.querySelector('.mlt-page .mlt-form input.mlt-dial')||++n>60)clearInterval(iv);},250);
window.addEventListener('load',fit);window.addEventListener('resize',fit);if(document.fonts&&document.fonts.ready)document.fonts.ready.then(fit);
})();
