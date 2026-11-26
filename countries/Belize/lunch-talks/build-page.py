#!/usr/bin/env python3
"""Belize Lunch Talk builder (Stage 2, 2026-11-26), started from products/lunch-talks/tools/starter-build.py.

  python3 -I countries/Belize/lunch-talks/build-page.py [out.html]
  (default out: shared/tools/.bridge/out/belize-lunch-talks.html: the first paste only, shared/PIPELINE.md → Stage 2)
Look: DESIGN.md (deep-teal hero and CTA bands, cream and pale-mint sections, coral buttons, solid colourful icons, the
thin teal connector line with ringed dots, Plus Jakarta Sans + Figtree + Caveat; Tweaks 1: full-height photos). Words: section-map.md (approved 2026-11-26, defaults).
Site facts: ../DOMAIN.md. Techniques (not the look) from countries/India/lunch-talks/build-page.py: scope(), clip-path
photo cuts, container queries (the site has a left side header). Every selector is prefixed with `.lt-page` by scope().
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "shared", "tools"))
import kti_build as kb
import kti_starter as ks

OUT = sys.argv[1] if len(sys.argv) > 1 else ks.out_path(HERE)
S = kb.site(HERE)                     # countries/Belize/DOMAIN.md
D = kb.design(HERE)                   # DESIGN.md → Build values: VARS, ROT
X = "lt"
COUNTRY = "Belize"
SITE = S.url_site
UP = SITE + "/wp-content/uploads/"
HUB = S.url("lunch talks hub")
COURSES = S.url("corporate training courses hub")
FORM_ID = S.number("lunch talk form id")
ROT = D["ROT"]                        # c b a g bl
ext = kb.ext
A = "&amp;"
CUSTOM = None                         # no Customized page published yet (section-map question 5): §8 button → the form

# ---------------------------------------------------------------- icons (24x24 line icons)
P = {
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c0-3.6 2.9-6 6.5-6s6.5 2.4 6.5 6"/><path d="M16 4.6a3.5 3.5 0 0 1 0 6.8"/><path d="M18 14.4c2.2.6 3.5 2.6 3.5 5.6"/>',
 "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.4 3.6-7 8-7s8 2.6 8 7"/>',
 "laptop": '<rect x="4" y="5" width="16" height="11" rx="1.5"/><path d="M2 19h20"/>',
 "gear": '<circle cx="12" cy="12" r="3.2"/><path d="M12 2.8v3M12 18.2v3M2.8 12h3M18.2 12h3M5.5 5.5l2.1 2.1M16.4 16.4l2.1 2.1M18.5 5.5l-2.1 2.1M7.6 16.4l-2.1 2.1"/>',
 "pin": '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
 "bulb": '<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/>',
 "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/>',
 "chat": '<path d="M12 4c5 0 9 3.3 9 7.5S17 19 12 19c-1.1 0-2.2-.2-3.2-.5L4 20.5l1.3-3.8C3.8 15.4 3 13.5 3 11.5 3 7.3 7 4 12 4z"/><path d="M8.5 11.5h.1M12 11.5h.1M15.5 11.5h.1"/>',
 "chats": '<path d="M3 5.5A1.5 1.5 0 0 1 4.5 4h10A1.5 1.5 0 0 1 16 5.5v6a1.5 1.5 0 0 1-1.5 1.5H8l-4 3v-3.2A1.5 1.5 0 0 1 3 11.5z"/><path d="M19 8.5h.5A1.5 1.5 0 0 1 21 10v6a1.5 1.5 0 0 1-1.5 1.5H19v3l-4-3h-3.5A1.5 1.5 0 0 1 10 16v-.5"/>',
 "handshake": '<path d="M2 11l4-5 4 2"/><path d="M22 11l-4-5-6 2-3.5 3.5a1.5 1.5 0 0 0 2.1 2.1L13 11.5l5.5 5.5"/><path d="M6 6l-4 5 6.5 6.5a1.5 1.5 0 0 0 2.1-2.1"/><path d="M10.6 15.4l1.4 1.4a1.5 1.5 0 0 0 2.1-2.1M14.1 14.7l1.4 1.4a1.5 1.5 0 0 0 2.1-2.1"/>',
 "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.5 3.8 5.5 3.8 9s-1.3 6.5-3.8 9c-2.5-2.5-3.8-5.5-3.8-9S9.5 5.5 12 3z"/>',
 "shield": '<path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
 "leaf": '<path d="M4 20c1-9 6-15 16-16 0 10-5 15-12 14"/><path d="M4 20c3-5 6-8 10-10"/>',
 "x": '<circle cx="12" cy="12" r="9"/><path d="M9 9l6 6M15 9l-6 6"/>',
 "question": '<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.7.3-1 .8-1 1.7M12 16.8v.1"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 "network": '<circle cx="12" cy="5" r="2.5"/><circle cx="5" cy="18" r="2.5"/><circle cx="19" cy="18" r="2.5"/><path d="M12 7.5v4M12 11.5l-5.2 4.6M12 11.5l5.2 4.6"/>',
 "brief": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M3 13h18"/>',
 "star": '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.9L12 16.9l-5.2 2.8 1-5.9-4.3-4.1 5.9-.8z"/>',
 "check": '<path d="M5 12.5l4.5 4.5L19 7"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "chev": '<path d="M6 9l6 6 6-6"/>',
 "chevr": '<path d="M9 6l6 6-6 6"/>',
 "building": '<rect x="5" y="3" width="14" height="18" rx="1"/><path d="M9 7h2M13 7h2M9 11h2M13 11h2M9 15h2M13 15h2M10 21v-3h4v3"/>',
 "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/><path d="M7.5 14h2M11 14h2M14.5 14h2M7.5 17.5h2M11 17.5h2"/>',
 "lock": '<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
 "bolt": '<path d="M13 2.5L4.5 13.5H11l-1 8 8.5-11H12z"/>',
 "doc": '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 16h6"/>',
 "screen": '<rect x="3" y="4" width="18" height="12" rx="1.5"/><path d="M9 20h6M12 16v4"/><circle cx="12" cy="8.5" r="1.8"/><path d="M8.5 13.5c.6-1.7 1.9-2.5 3.5-2.5s2.9.8 3.5 2.5"/>',
 "chart": '<path d="M4 20.5V15M9.5 20.5V11.5M15 20.5V8M20.5 20.5V4"/>',
 "ear": '<path d="M7 9.5a5.5 5.5 0 1 1 11 0c0 3.5-3 4.5-3.5 7.5-.4 2.4-1.7 3.8-3.5 3.8a3.3 3.3 0 0 1-3.2-2.5"/><path d="M9.8 10a2.7 2.7 0 1 1 5.2 1c-.5 1.3-2.3 1.6-2.3 3.3"/>',
 "door": '<path d="M14 4H6.5A1.5 1.5 0 0 0 5 5.5v13A1.5 1.5 0 0 0 6.5 20H14"/><path d="M10 12h10.5M17 8.3l3.5 3.7-3.5 3.7"/>',
 "idcard": '<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="8.7" cy="10.7" r="2"/><path d="M5.7 16c.4-1.7 1.6-2.5 3-2.5s2.6.8 3 2.5M14.5 10h3.5M14.5 13.5h3.5"/>',
 "heart": '<path d="M12 20.5S3.5 15.5 3.5 9.3A4.7 4.7 0 0 1 12 6.6a4.7 4.7 0 0 1 8.5 2.7c0 6.2-8.5 11.2-8.5 11.2z"/>',
 "trophy": '<path d="M8 4h8v5a4 4 0 0 1-8 0z"/><path d="M8 6H4.5c0 3 1.5 4.5 3.7 4.8M16 6h3.5c0 3-1.5 4.5-3.7 4.8M12 13v4M8.5 20.5h7M10 17h4v3.5h-4z"/>',
 "podium": '<circle cx="12" cy="5" r="2.2"/><path d="M8.5 11.5c.5-2 1.8-3 3.5-3s3 1 3.5 3"/><path d="M6 12h12M8 12v8M16 12v8M8 16h8"/>',
 "sprout": '<path d="M12 21v-9"/><path d="M12 12C12 7.5 9 5 4.5 5c0 4.5 3 7 7.5 7z"/><path d="M12 14c0-4 2.6-6.5 7.5-6.5 0 4-2.6 6.5-7.5 6.5z"/>',
}
FILLED = {
 "linkedin": '<path fill="currentColor" d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.5h4V21H3zM9.5 9.5h3.8v1.6h.1c.5-1 1.8-2 3.8-2 4 0 4.8 2.6 4.8 6V21h-4v-5.1c0-1.2 0-2.8-1.7-2.8s-2 1.3-2 2.7V21h-4z"/>',
 "facebook": '<path fill="currentColor" d="M14 8.5V6.8c0-.8.2-1.3 1.4-1.3H17V2.3c-.3 0-1.3-.1-2.5-.1-2.5 0-4.2 1.5-4.2 4.3v2H7.6v3.6h2.7V21h3.7v-8.9h2.8l.4-3.6H14z"/>',
}
# two-tone icons (Tweaks 1, 2026-11-26): closed shapes get a soft fill of the icon colour (CSS: .f, circle, rect)
P = {k: re.sub(r'<path d="([^"]*[zZ])"', r'<path class="f" d="\1"', v) for k, v in P.items()}
I = kb.icons(P, FILLED)

# ---------------------------------------------------------------- photos: slot → (path under uploads, Media ID, width, height, alt)
# alt "" = a stand-in (Stage 2, DOMAIN.md → Stand-in images); the final photos come at Stage 4 (image-prompts.md).
PHOTOS = {
 "IMG-01": ("2024/06/Leadership-Training-Courses-in-Belize.png", 84401, 2000, 1167, ""),
 "IMG-02": ("2024/06/Leadership-Training-Courses-in-Belize.png", 84401, 2000, 1167, ""),
 "IMG-03": ("2024/06/Leadership-Training-Courses-in-Belize.png", 84401, 2000, 1167, ""),
 "IMG-04": ("2024/06/Leadership-Training-Courses-in-Belize.png", 84401, 2000, 1167, ""),
}
# photo shapes (Tweaks 1, 2026-11-26): fade = full-bleed, full height of its band, the photo itself fading out (a mask, so
# no seam) into the band on its left (hero, CTA); plain = a rounded panel (§6 under the cards, §7 under the heading).
# No connector lines on photos (user, Tweaks 1 follow-up). Clip paths, where a shape has one, are objectBoundingBox.
CUT = {
 "fade": (None, "", []),
 "plain": (None, "", []),
}
DEFS = ('<svg class="lt-defs" width="0" height="0" aria-hidden="true" focusable="false"><defs>' + "".join(
    f'<clipPath id="lt-cp-{k}" clipPathUnits="objectBoundingBox"><path d="{v[0]}"/></clipPath>' for k, v in CUT.items() if v[0]) + '</defs></svg>')

def edge(k):
    return (f'<svg class="lt-edge" viewBox="0 0 1 1" preserveAspectRatio="none" aria-hidden="true"><path d="{CUT[k][1]}" vector-effect="non-scaling-stroke"/></svg>'
            + "".join(f'<i class="lt-dot" style="left:{x}%;top:{y}%"></i>' for x, y in CUT[k][2]))

def photo(slot, cut, pos="center", hero=False):
    src, mid, w, h, alt = PHOTOS[slot]
    tag = f'alt="{alt}" data-media="{mid}"' if alt else f'alt="" data-standin="{mid}"'
    load = 'fetchpriority="high"' if hero else 'loading="lazy"'
    return (f'<div class="lt-ph lt-ph--{cut} lt-lowhide"><figure class="lt-img" data-img="{slot}"><picture>'
            f'<source media="(max-width:767px)" srcset="{kb.GIF}"><img src="{UP}{src}" {tag} width="{w}" height="{h}" {load} '
            f'decoding="async" style="object-position:{pos}"></picture></figure>{edge(cut) if CUT[cut][1] else ""}</div>')

# the signature motif: a thin teal connector line with ringed dots (beside a heading, DESIGN.md)
WIRE = ('<svg class="lt-wire" viewBox="0 0 260 44" aria-hidden="true"><path d="M2 34C46 34 58 10 104 12S168 40 212 26S246 8 258 6"/>'
        '<circle cx="104" cy="12" r="6"/><circle cx="212" cy="26" r="6"/><circle class="i" cx="104" cy="12" r="2.2"/><circle class="i" cx="212" cy="26" r="2.2"/></svg>')

def hand(*lines):
    return f'<p class="lt-hand" aria-hidden="true">' + "<br>".join(lines) + "</p>"

def head(label, h2, intro=None, extra=""):
    s = f'<p class="lt-eyebrow"><i class="lt-lead"></i>{label}</p><h2 class="lt-h2">{h2}</h2>'
    if intro:
        s += f'<p class="lt-intro">{intro}</p>'
    return f'<div class="lt-head"><div>{s}</div>{extra}</div>'

acc = lambda t: f'<span class="lt-acc">{t}</span>'
def ic(name, cls=""):
    return f'<span class="lt-ic {cls}">{I(name)}</span>'

def band(icon, c, title, text, btn, href, external=False):
    t = ' target="_blank" rel="noopener"' if external else ""
    return (f'<div class="lt-band lt-hover c-{c}">{ic(icon, "lt-ic--lg")}<div class="lt-band__txt"><h3>{title}</h3><p>{text}</p></div>'
            f'<a class="lt-btn lt-btn--solid" href="{href}"{t}>{btn} {I("arrow")}</a></div>')

BTNS = (f'<div class="lt-btns"><a class="lt-btn lt-btn--solid" href="#lt-contact">Request This Lunch Talk {I("arrow")}</a>'
        f'{ext(HUB, "Browse Lunch Talk Topics " + I("arrow"), "lt-btn lt-btn--ghost")}</div>')

# ---------------------------------------------------------------- CSS
RAW = r"""
html:has(.lt-page){scroll-behavior:smooth}
body:has(.lt-page) .fusion-footer,body:has(.lt-page) .avada-page-titlebar-wrapper,body:has(.lt-page) .fusion-page-title-bar,body:has(.lt-page) #sidebar,body:has(.lt-page) .post-slideshow,body:has(.lt-page) .fusion-flexslider.post-slideshow{display:none!important}
body:has(.lt-page) #main{padding:0!important}
body:has(.lt-page) #content{width:100%!important;max-width:none!important;float:none!important;margin:0!important}
body:has(.lt-page) #main>.fusion-row,.fusion-fullwidth:has(.lt-page),.fusion-fullwidth:has(.lt-page) .fusion-builder-row{max-width:none!important;width:100%!important;margin-left:0!important;margin-right:0!important;padding-left:0!important;padding-right:0!important}
.fusion-fullwidth:has(.lt-page){padding-top:0!important;padding-bottom:0!important}
.fusion-layout-column:has(.lt-page),.fusion-layout-column:has(.lt-page)>.fusion-column-wrapper{margin:0!important;padding:0!important;width:100%!important}
.lt-page{@@VARS@@--pad:48px;--line:#D7E9E6;--mut:#5F7480;--hf:'Plus Jakarta Sans',system-ui,-apple-system,'Segoe UI',Arial,sans-serif;--bf:'Figtree',system-ui,-apple-system,'Segoe UI',Arial,sans-serif;container:lt / inline-size;position:relative;font-family:var(--bf);color:var(--ink);font-size:16.5px;line-height:1.55;overflow-x:clip;-webkit-font-smoothing:antialiased;background:var(--cr)}
.lt-page *,.lt-page *::before,.lt-page *::after{box-sizing:border-box}
.lt-page h1,.lt-page h2,.lt-page h3,.lt-page h4{font-family:var(--hf)!important;color:var(--n);margin:0;padding:0;letter-spacing:-.02em;line-height:1.2;text-transform:none;font-weight:800}
.lt-page p{margin:0 0 12px}
.lt-page p:last-child{margin-bottom:0}
.lt-page ul,.lt-page ol{margin:0;padding:0;list-style:none}
.lt-page li{margin:0}
.lt-page a{text-decoration:none;transition:color .2s,background .2s,border-color .2s}
.lt-page svg{display:block}
.lt-page img{max-width:100%;border:0}
.lt-page figure{margin:0}
.lt-page blockquote{background:transparent!important;border:0!important;margin:0!important;padding:0!important;box-shadow:none!important}
.lt-page .c-c{--cc:var(--c0);--dd:var(--c2);--tt:#FDEAE2}.lt-page .c-b{--cc:var(--b);--dd:#08808E;--tt:#DEF4F9}.lt-page .c-a{--cc:var(--a);--dd:#B0770C;--tt:#FDF3DD}.lt-page .c-g{--cc:var(--g);--dd:#23694B;--tt:#DCF2EB}.lt-page .c-bl{--cc:var(--bl);--dd:#2270AE;--tt:#E1EEFA}.lt-page .c-p{--cc:var(--p);--dd:#4A33AE;--tt:#ECE8FA}.lt-page .c-t{--cc:var(--t);--dd:var(--t);--tt:#DCF0EE}
"""
CSS = r"""
.lt-defs{position:absolute}
.lt-wrap{--gp:56px;--gut:calc(max(0px,(100cqi - 1168px - 2*var(--gp))/2) + var(--gp));max-width:calc(1168px + 2*var(--gp));margin:0 auto;padding:0 var(--gp);position:relative;z-index:1}
.lt-section{padding:var(--pad) 0;position:relative;scroll-margin-top:80px}
.lt-s1{background:var(--cr)}
.lt-s2{background:linear-gradient(180deg,#E6F5F3 0%,#F1F9F7 100%)}
/* header: small label with a short teal line, two-tone heading */
.lt-head{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:28px;align-items:end;margin:0 0 26px;position:relative}
.lt-eyebrow{font-size:13px!important;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:var(--t)!important;margin:0 0 8px!important;line-height:1.4!important;display:flex;align-items:center;gap:12px}
.lt-lead{display:block;width:34px;height:2px;border-radius:2px;background:var(--b);flex:none}
.lt-h2{font-size:clamp(30px,4.1cqi,48px)!important;font-weight:800!important;letter-spacing:-.032em!important;line-height:1.08!important;margin:0 0 10px!important;text-wrap:balance}
.lt-acc{color:var(--t)}
.lt-intro{font-size:18px;max-width:780px;line-height:1.55;text-wrap:pretty}
.lt-card p,.lt-band p{text-wrap:pretty}
.lt-hand{font-family:'Caveat','Segoe Script',cursive!important;font-weight:700;font-size:31px!important;line-height:1.02!important;color:var(--d);transform:rotate(-6deg);margin:0 10px 6px 0!important;white-space:nowrap;position:relative}
.lt-head>.lt-hand{align-self:start;margin-top:-10px!important}
.lt-hand::after{content:"";display:block;width:64px;height:0;margin:8px 0 0 auto;border-top:2.5px solid var(--b);border-radius:2px;transform:rotate(-4deg)}
.lt-wire{width:240px;height:44px;overflow:visible;margin:0 0 10px}
.lt-wire path{fill:none;stroke:var(--b);stroke-width:2;stroke-linecap:round}
.lt-wire circle{fill:#fff;stroke:var(--b);stroke-width:2.2}
.lt-wire circle.i{fill:var(--b);stroke:none}
/* icons */
.lt-ic{width:52px;height:52px;border-radius:50%;background:var(--cc,var(--t));color:#fff;display:inline-flex;align-items:center;justify-content:center;flex:none}
.lt-ic svg{width:26px;height:26px}
.lt-ic--sm{width:40px;height:40px}
.lt-ic--sm svg{width:21px;height:21px}
.lt-ic--lg{width:60px;height:60px}
.lt-ic--lg svg{width:30px;height:30px}
.lt-gl{color:var(--cc);display:block}
.lt-gl svg{width:50px;height:50px;margin:0 auto;stroke-width:2}
.lt-gl svg :is(circle,rect,.f),.lt-places svg :is(circle,rect,.f){fill:color-mix(in srgb,currentColor 26%,transparent)}
.lt-ic svg :is(circle,rect,.f){fill:rgba(255,255,255,.3)}
/* buttons */
.lt-btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:54px;padding:0 26px;border-radius:14px;font-family:var(--bf);font-weight:700;font-size:16.5px;line-height:1.2;border:1.5px solid var(--c0);white-space:nowrap}
.lt-btn svg{width:18px;height:18px;transition:transform .2s;flex:none}
.lt-btn:hover svg{transform:translateX(3px)}
.lt-btn--solid{background:var(--c0);color:#fff!important;box-shadow:0 12px 22px -14px rgba(210,65,44,.95)}
.lt-btn--solid:hover{background:var(--c2);border-color:var(--c2)}
.lt-btn--ghost{background:transparent;color:#fff!important;border-color:rgba(255,255,255,.7)}
.lt-btn--ghost:hover{background:#fff;color:var(--d)!important}
.lt-btns{display:flex;flex-wrap:nowrap;gap:14px}
/* cards */
.lt-card{background:#fff;border:1px solid #E2EFEC;border-radius:18px;padding:20px;position:relative;box-shadow:0 16px 34px -24px rgba(3,54,72,.4)}
.lt-tint{background:linear-gradient(180deg,var(--tt) 0%,color-mix(in srgb,var(--tt) 50%,#fff) 100%);border-color:color-mix(in srgb,var(--cc) 14%,#fff)}
.lt-hover{transition:transform .35s cubic-bezier(.2,.7,.2,1),box-shadow .35s cubic-bezier(.2,.7,.2,1)}
.lt-hover:hover{transform:translateY(-3px);box-shadow:0 18px 30px -14px color-mix(in srgb,var(--cc,var(--t)) 60%,transparent)}
.lt-grid{display:grid;gap:16px}
.lt-g3{grid-template-columns:repeat(3,minmax(0,1fr))}
.lt-g5{grid-template-columns:repeat(5,minmax(0,1fr))}
.lt-card h3{font-size:19px;font-weight:800;margin:0 0 6px;text-wrap:balance;line-height:1.18}
.lt-card p{font-size:15.5px;line-height:1.45}
.lt-band{display:flex;align-items:center;gap:20px;background:#DFF2F1;border:1px solid #C3E4E1;border-radius:18px;padding:18px 22px;margin-top:22px}
.lt-band h3{font-size:21px;margin:0 0 2px}
.lt-band p{font-size:15.5px;margin:0}
.lt-band__txt{flex:1 1 auto;min-width:0}
.lt-band .lt-btn{flex:none}
.lt-num{display:inline-flex;align-items:center;justify-content:center;width:38px;height:38px;border-radius:50%;background:var(--cc,var(--t));color:#fff;font-family:var(--hf);font-weight:700;font-size:17px;line-height:1;flex:none}
/* photos (curve-cut) */
.lt-ph{position:absolute;z-index:0}
.lt-img{position:absolute;inset:0;background:linear-gradient(135deg,#CFE9E6,#EAF6F4)}
.lt-img picture{display:block;width:100%;height:100%}
.lt-img img{display:block;width:100%;height:100%;object-fit:cover}
.lt-ph--fade,.lt-ph--plain{inset:0}
/* the photo fades itself out (mask): the band shows through, so there is no seam between colour and photo */
.lt-ph--fade .lt-img{background:none;-webkit-mask-image:linear-gradient(90deg,transparent 0%,rgba(0,0,0,.18) 14%,rgba(0,0,0,.6) 30%,#000 50%);mask-image:linear-gradient(90deg,transparent 0%,rgba(0,0,0,.18) 14%,rgba(0,0,0,.6) 30%,#000 50%)}
.lt-edge{position:absolute;inset:0;width:100%;height:100%;overflow:visible;pointer-events:none;transform:translate(-7px,0)}
.lt-edge path{fill:none;stroke:var(--b);stroke-width:2}
.lt-dot{position:absolute;width:16px;height:16px;border-radius:50%;margin:-8px 0 0 -15px;background:var(--b);border:3px solid #fff;box-shadow:0 0 0 1.5px var(--b)}

/* 1 HERO (deep-teal band) */
.lt-hero{--fh:38px;background:linear-gradient(0deg,var(--cr) var(--fh),transparent var(--fh)),radial-gradient(120% 90% at 0% 0%,#0B4F64 0%,var(--d) 55%,#022A38 100%);color:#D6ECEF;overflow:hidden;padding-bottom:0}
.lt-hero__grid{display:grid;grid-template-columns:minmax(0,1.08fr) minmax(0,.92fr);column-gap:40px}
.lt-hero__text{padding:6px 0 46px}
.lt-hero .lt-eyebrow{color:#7FD9D4!important;margin-bottom:12px!important}
.lt-hero .lt-lead{background:#7FD9D4}
.lt-hero h1{font-size:clamp(34px,4.5cqi,58px)!important;font-weight:800!important;letter-spacing:-.035em!important;line-height:1.04!important;margin:0 0 16px!important;color:#fff!important;text-wrap:balance}
.lt-hero h1 .lt-acc{color:var(--a)}
.lt-hero__desc{font-size:18px;line-height:1.5;max-width:600px;margin:0 0 28px!important;color:#D6ECEF}
/* the 3 benefits: white chips on the photo, lower right (Tweaks 1 follow-up: not above the buttons) */
.lt-bens{position:absolute;right:calc(var(--gut) + 4px);bottom:calc(var(--fh) + 30px);z-index:2;display:grid;justify-items:end;gap:10px;margin:0!important}
.lt-bens li{display:flex;align-items:center;gap:10px;padding:7px 16px 7px 7px;border-radius:40px;background:rgba(255,255,255,.95);box-shadow:0 12px 26px -12px rgba(0,0,0,.55);font-weight:700;font-size:15px;line-height:1.2;color:var(--n);white-space:nowrap}
.lt-bens .lt-ic{width:36px;height:36px}
.lt-bens .lt-ic svg{width:19px;height:19px}
/* the photo runs from the top of the band to the middle of the fact strip, full-bleed to the right edge (Tweaks 1) */
.lt-hero__ph{position:relative;margin:calc(-1*var(--pad)) calc(-1*var(--gut)) calc(-1*var(--fh)) -36px;min-height:440px}
.lt-facts{grid-column:1/-1;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));align-items:center;min-height:76px;background:#E4F4F2;border-radius:18px;padding:12px 6px;margin:0!important;position:relative;z-index:3;box-shadow:0 20px 36px -22px rgba(0,0,0,.55)}
.lt-facts li{display:flex;align-items:center;justify-content:center;gap:11px;padding:4px 10px;border-left:1.5px solid #C6E3E0;font-weight:700;font-size:15.5px;line-height:1.25;color:var(--n)}
.lt-facts li:first-child{border-left:0}
.lt-facts .lt-gl{color:var(--t)}
.lt-facts .lt-gl svg{width:30px;height:30px}

/* 2 ABOUT */
.lt-known{display:flex;align-items:center;gap:14px;margin:0 0 20px}
.lt-known h3{font-size:18px;white-space:nowrap}
.lt-pills{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:12px;flex:1}
.lt-pills li{background:var(--tt);border:1px solid color-mix(in srgb,var(--cc) 25%,#fff);border-radius:30px;min-height:48px;padding:8px 12px;display:flex;align-items:center;justify-content:center;text-align:center;font-weight:500;font-size:14.5px;line-height:1.25;color:var(--n);text-wrap:balance}
.lt-panel{padding:0;overflow:hidden}
.lt-ptop{display:flex;align-items:center;gap:14px;padding:14px 20px;background:var(--tt);border-bottom:1px solid color-mix(in srgb,var(--cc) 22%,#fff)}
.lt-card .lt-ptop h3{font-size:21px;margin:0}
.lt-plist{padding:8px 20px 14px}
.lt-plist li{display:flex;gap:12px;align-items:center;padding:10px 0;border-top:1px solid #EEF2F1;font-size:15.5px;line-height:1.35;color:var(--n)}
.lt-plist li:first-child{border-top:0}
.lt-plist .lt-ic{width:34px;height:34px}
.lt-plist .lt-ic svg{width:18px;height:18px}

/* 3 FRAMEWORK */
.lt-steps{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));grid-auto-rows:1fr;gap:30px 30px;position:relative}
.lt-step{text-align:center;padding:20px 16px 18px}
.lt-step>.lt-num{position:absolute;left:14px;top:14px}
.lt-step .lt-gl{margin:6px 0 10px}
.lt-step .lt-gl svg{width:44px;height:44px}
.lt-step h3{font-size:18px;line-height:1.15;margin-bottom:6px;min-height:2.3em;display:flex;align-items:center;justify-content:center}
.lt-step p{font-size:15px;line-height:1.4}
.lt-step::after,.lt-step::before{display:none;content:"";position:absolute;width:12px;height:12px;border-radius:50%;background:#fff;border:2.5px solid var(--b);box-shadow:0 0 0 3px #EAF6F4}
.lt-step::after{right:-22px;top:50%;margin-top:-6px}
.lt-step:nth-child(5n)::after{display:none}
.lt-step::before{left:50%;bottom:-22px;margin-left:-6px}
.lt-step:nth-child(n+6)::before{display:none}

/* 4 AGENDA */
.lt-flow{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:22px}
.lt-flow li{text-align:center;padding:18px 14px 20px}
.lt-flow li>.lt-num{position:absolute;left:14px;top:14px}
.lt-flow .lt-gl{margin:8px 0 10px}
.lt-flow h3{font-size:21px;margin-bottom:4px}
.lt-flow p{font-size:15px;line-height:1.4}
.lt-flow li:not(:last-child)::after{content:"";position:absolute;right:-19px;top:50%;margin-top:-8px;width:16px;height:16px;border-radius:50%;background:var(--t) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Cpath d='M6.5 4.5l3.5 3.5-3.5 3.5' fill='none' stroke='%23fff' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/16px no-repeat;z-index:2;box-shadow:0 0 0 3px var(--cr)}
.lt-durs{display:grid;grid-template-columns:150px repeat(5,minmax(0,1fr));gap:14px;margin-top:34px;position:relative}
.lt-durs__l{display:flex;flex-direction:column;justify-content:center;gap:8px;background:var(--d);color:#fff;border-radius:16px 34px 34px 16px;padding:16px 18px;font-family:var(--hf);font-weight:700;font-size:20px;line-height:1.15}
.lt-durs__l svg{width:28px;height:28px;color:#7FD9D4}
.lt-dur{background:var(--tt);border:1.5px solid color-mix(in srgb,var(--cc) 22%,#fff);border-radius:16px;padding:22px 12px 14px;text-align:center;position:relative}
.lt-dur::before{content:"";position:absolute;left:50%;top:-25px;width:14px;height:14px;margin-left:-7px;border-radius:50%;background:#fff;border:3px solid var(--cc);z-index:1}
.lt-durs::before{content:"";position:absolute;left:150px;right:0;top:-18px;height:2px;background:linear-gradient(90deg,var(--b),var(--t))}
.lt-dur b{display:block;font-family:var(--hf);font-weight:800;font-size:30px;line-height:1;color:var(--n)}
.lt-dur small{display:block;font-size:13.5px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--dd);margin-top:3px}
.lt-dur h3{font-size:17px;margin:10px 0 4px}
.lt-dur p{font-size:14.5px;line-height:1.35}
.lt-dur--pop{border-color:var(--cc);box-shadow:0 14px 26px -16px color-mix(in srgb,var(--cc) 90%,transparent)}
.lt-pop{position:absolute;left:50%;top:-12px;transform:translateX(-50%);white-space:nowrap;background:var(--c0);color:#fff;font-size:12.5px;font-weight:600;border-radius:20px;padding:4px 12px;line-height:1.2;z-index:2}

/* 5 AUDIENCE */
.lt-aud{text-align:center;padding:22px 14px 26px;overflow:hidden}
.lt-aud .lt-gl{margin:2px 0 12px}
.lt-aud .lt-gl svg{width:50px;height:50px}
.lt-card.lt-aud h3{font-size:18px;min-height:2.4em;display:flex;align-items:center;justify-content:center;margin-bottom:8px}
.lt-aud::after{content:"";position:absolute;left:0;right:0;bottom:0;height:6px;background:var(--cc)}

/* 6 WORKPLACE */
/* Tweaks 1 follow-up: a wide rounded photo under the heading; the 6 cards (their own natural size) overlap its foot */
.lt-wp{position:relative}
.lt-wp__photo{position:relative;height:clamp(240px,30cqi,360px);border-radius:24px;overflow:hidden;margin:0 0 -120px;box-shadow:0 22px 40px -28px rgba(3,54,72,.6)}
.lt-wp__photo .lt-img{position:relative;height:100%}
.lt-wp__photo::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(3,54,72,0) 45%,rgba(3,54,72,.45));pointer-events:none}
.lt-wp__cards{position:relative;z-index:1;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));grid-auto-rows:1fr;gap:16px;padding:0 28px}
.lt-wp__cards .lt-sit{box-shadow:0 18px 34px -20px rgba(3,54,72,.5)}
.lt-sit{text-align:center;padding:18px 14px}
.lt-sit .lt-gl{margin:0 0 8px}
.lt-sit .lt-gl svg{width:42px;height:42px}
.lt-sit h3{font-size:17.5px;line-height:1.15;margin-bottom:5px}
.lt-sit p{font-size:14.5px;line-height:1.4}


/* 7 DELIVERY */
.lt-del{display:grid}
/* Tweaks 1 follow-up: left = heading, tagline and one photo filling the rest of the column; right = the 3 cards */
.lt-del{grid-template-columns:minmax(0,.95fr) minmax(0,1.05fr)!important;gap:32px!important;align-items:stretch}
.lt-del__l{display:flex;flex-direction:column;min-width:0}
.lt-del__l .lt-head{margin-bottom:6px}
.lt-del__l>.lt-hand{align-self:flex-end;margin:0 14px 22px 0!important}
.lt-del__ph{position:relative;flex:1 1 auto;min-height:260px;border-radius:24px;overflow:hidden;box-shadow:0 22px 40px -28px rgba(3,54,72,.6)}
.lt-del__ph .lt-img{position:relative;height:100%}
.lt-card.lt-mode{padding:22px 26px}
.lt-mode .lt-ticks{display:flex;flex-wrap:wrap;gap:2px 18px}
.lt-mode .lt-ctop{display:flex;align-items:center;gap:14px;margin-bottom:10px}
.lt-card.lt-mode h3{font-size:27px;font-weight:800;margin:0}
.lt-mode .lt-sub{font-family:var(--hf);font-weight:600;font-size:17px;line-height:1.3;color:var(--t);margin:0 0 10px!important}
.lt-mode .lt-bar{display:block;width:84px;height:5px;border-radius:5px;background:linear-gradient(90deg,var(--cc),color-mix(in srgb,var(--cc) 30%,#fff));margin:14px 0}
.lt-ticks li{display:flex;gap:10px;align-items:center;padding:4px 0;font-size:15.5px;line-height:1.35;color:var(--n)}
.lt-ticks svg{width:22px;height:22px;padding:4px;border-radius:50%;background:var(--cc);color:#fff;flex:none;stroke-width:3.2}
.lt-del__r{display:grid;grid-auto-rows:1fr;gap:16px}

/* 8 CUSTOMISE */
.lt-opts{background:#fff;border:1px solid var(--line);border-radius:22px;padding:18px;position:relative}
.lt-opts .lt-grid{position:relative}
.lt-opts .lt-grid::before{content:"";position:absolute;left:8%;right:8%;top:62px;height:2px;background:var(--b);opacity:.55}
.lt-opt{text-align:center;padding:22px 14px 20px;display:flex;flex-direction:column}
.lt-opt .lt-ic{width:66px;height:66px;margin:0 auto 12px;box-shadow:0 0 0 6px #fff}
.lt-opt .lt-ic svg{width:32px;height:32px}
.lt-card.lt-opt h3{font-size:18.5px;min-height:2.4em;display:flex;align-items:center;justify-content:center;margin-bottom:6px}
.lt-opt p{flex:1;margin-bottom:16px!important}
.lt-slider{display:block;height:8px;border-radius:8px;background:color-mix(in srgb,var(--cc) 28%,#fff);position:relative;margin:0 6px}
.lt-slider::before{content:"";position:absolute;left:0;top:0;bottom:0;width:var(--v);border-radius:8px;background:var(--cc)}
.lt-slider::after{content:"";position:absolute;left:var(--v);top:50%;width:18px;height:18px;margin:-9px 0 0 -9px;border-radius:50%;background:#fff;border:3.5px solid var(--cc);box-shadow:0 2px 5px rgba(0,0,0,.2)}

/* 9 LOCATIONS */
.lt-loc{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:18px;align-items:stretch}
.lt-mapcard{display:flex;align-items:center;justify-content:center;padding:18px;background:radial-gradient(closest-side at 50% 50%,rgba(255,255,255,.85),transparent),linear-gradient(160deg,#D2EEF2,#EAF6F4)}
.lt-mapcard .kti-map{max-width:460px}
.lt-list{padding:0;overflow:hidden}
.lt-list .lt-ptop{background:#fff;border-bottom:1px solid var(--line)}
.lt-list .lt-ptop h3{color:var(--t)}
.lt-places{padding:4px 20px 8px}
.lt-places li{display:grid;grid-template-columns:auto minmax(0,1fr);gap:12px;align-items:center;padding:8px 0;border-top:1px solid #EEF2F1}
.lt-places li:first-child{border-top:0}
.lt-places svg{width:24px;height:24px;color:#FD6235}
.lt-places b{display:block;font-family:var(--hf);font-size:17px;font-weight:700;color:var(--n);line-height:1.2}
.lt-places span{display:block;font-size:14px;line-height:1.3;color:var(--mut)}

/* 10 RELATED */
.lt-rels{grid-auto-rows:1fr}
.lt-rel{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:12px 16px;align-items:center;align-content:start;padding:22px 20px;color:inherit}
.lt-rel__t{display:contents}
.lt-rel p{grid-column:1/-1}
.lt-rel .lt-ic{width:62px;height:62px;box-shadow:0 0 0 5px var(--tt)}
.lt-rel .lt-ic svg{width:30px;height:30px}
.lt-card.lt-rel h3{font-size:20px;margin:0 0 4px}
.lt-rel p{margin:0;color:var(--ink);font-size:15px}
.lt-go{width:40px;height:40px;border-radius:50%;background:#DFF2F1;color:var(--t);display:flex;align-items:center;justify-content:center;transition:background .2s,color .2s}
.lt-go svg{width:20px;height:20px;stroke-width:2.4}
.lt-rel:hover .lt-go{background:var(--t);color:#fff}

/* 11 CTA (deep-teal band) */
.lt-cta{background:radial-gradient(120% 120% at 0% 100%,#0B4F64 0%,var(--d) 55%,#022A38 100%);color:#D6ECEF;overflow:hidden;padding-bottom:0}
.lt-cta__grid{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);column-gap:40px}
.lt-cta__text{padding-bottom:44px}
.lt-cta .lt-eyebrow{color:#7FD9D4!important}
.lt-cta .lt-lead{background:#7FD9D4}
.lt-cta .lt-h2{color:#fff!important}
.lt-cta .lt-acc{color:#7FD9D4}
.lt-cta .lt-intro{color:#D6ECEF}
.lt-cta .lt-head{margin:0 0 22px}
/* the photo runs the full height of the band, the benefit strip lies across its foot (Tweaks 1) */
.lt-cta__ph{grid-column:2;grid-row:1/3;position:relative;margin:calc(-1*var(--pad)) calc(-1*var(--gut)) 0 -36px;min-height:360px}
.lt-cta .lt-btn--link{border:0;background:none;color:#fff!important;padding:0 6px;text-decoration:underline!important;text-underline-offset:5px}
.lt-cta .lt-btn--link:hover{color:#7FD9D4!important}
.lt-cben{grid-column:1/-1;grid-row:2;position:relative;z-index:3;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));margin:0 calc(-1*var(--gut))!important;padding:20px var(--gut)!important;background:rgba(2,36,48,.86);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);border-top:1px solid rgba(255,255,255,.14)}
.lt-cben li{display:flex;align-items:center;gap:12px;padding:0 16px;border-left:1px solid rgba(255,255,255,.18);font-size:15.5px;line-height:1.3;color:#fff}
.lt-cben li:first-child{border-left:0;padding-left:0}
.lt-cben .lt-ic{width:44px;height:44px}
.lt-cben .lt-ic svg{width:22px;height:22px}

/* 12 FAQ */
.lt-faqs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px 18px;align-items:start}
.lt-faqcol{display:grid;gap:10px}
.lt-faq{background:#fff;border:1px solid var(--line);border-radius:14px;box-shadow:0 8px 18px -16px rgba(3,54,72,.6);transition:box-shadow .25s,border-color .25s}
.lt-faq[open]{border-color:#9FD7D2;background:#F2FAF9}
.lt-faq summary{display:flex;align-items:center;gap:14px;padding:10px 16px;min-height:64px;cursor:pointer;list-style:none}
.lt-faq summary::-webkit-details-marker{display:none}
.lt-faq .lt-num{background:#DDF1EF;color:var(--t);width:34px;height:34px;font-size:15px}
.lt-faq__q{font-weight:600;font-size:16.5px;color:var(--n);line-height:1.3;flex:1}
.lt-faq summary>svg{width:20px;height:20px;color:var(--n);flex:none;transition:transform .25s}
.lt-faq[open] summary>svg{transform:rotate(180deg)}
.lt-faq__a{padding:0 18px 16px 64px;font-size:15.5px;line-height:1.5}
.lt-faq__a a{color:var(--t);font-weight:600;text-decoration:underline!important}

/* 13 CONTACT */
.lt-ct{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:26px;align-items:start}
.lt-form{padding:0;overflow:hidden}
.lt-form__top{display:flex;align-items:center;gap:16px;padding:20px 26px;background:linear-gradient(120deg,#DFF2F1,#F2FAF9)}
.lt-form__top .lt-ic{width:62px;height:62px}
.lt-form__top .lt-ic svg{width:30px;height:30px}
.lt-form__top .lt-eyebrow{margin:0 0 2px!important}
.lt-card .lt-form__top h3{font-size:27px;margin:0 0 2px}
.lt-form__top p{font-size:15px;margin:0}
.lt-form__body{padding:22px 26px 24px}
.lt-side{display:flex;flex-direction:column;gap:22px}
.lt-why{background:linear-gradient(180deg,#EAF6F4,#F6FBFA);padding:30px 30px 28px}
.lt-card.lt-why h3,.lt-direct h3{font-size:25px;margin:0 0 6px}
.lt-why>p{font-size:16px;line-height:1.5;margin-bottom:8px!important}
.lt-prom li{display:flex;gap:16px;align-items:flex-start;padding:18px 0;border-top:1px solid #D7E9E6;font-size:15.5px;line-height:1.45}
.lt-prom .lt-ic{width:50px;height:50px}
.lt-prom li:first-of-type{border-top:0}
.lt-prom b{display:block;font-family:var(--hf);font-size:18.5px;line-height:1.25;color:var(--n);margin-bottom:4px}
.lt-hlp{margin-top:8px;padding:20px 22px;background:#fff;border-radius:16px;box-shadow:0 10px 24px -20px rgba(3,54,72,.6)}
.lt-hlp h4{font-size:17.5px;margin:0 0 12px}
.lt-hlp ul{display:grid;gap:12px}
.lt-hlp li{display:flex;gap:12px;align-items:flex-start;font-size:15px;line-height:1.4}
.lt-hlp svg{width:22px;height:22px;color:var(--t);flex:none}
.lt-hlp b{color:var(--n)}
.lt-direct{background:#DFF2F1;border-color:#C3E4E1;padding:28px 30px}
.lt-direct>p{font-size:15.5px;margin-bottom:18px!important}
.lt-dir{display:grid;gap:16px}
.lt-dir li{display:flex;gap:14px;align-items:center;font-size:14px;line-height:1.3;color:var(--n);font-weight:600}
.lt-dir a{display:inline-block;margin-top:6px;background:#fff;border-radius:10px;padding:8px 14px;font-weight:700;font-size:16px;color:var(--t);overflow-wrap:anywhere;box-shadow:0 4px 10px -8px rgba(3,54,72,.6)}
.lt-dir a:hover{color:var(--c2)}
.lt-privacy{font-size:14px;color:var(--mut);margin:14px 0 0!important;display:flex;gap:10px;align-items:flex-start}
.lt-privacy svg{width:19px;height:19px;color:var(--t);flex:none}
.lt-privacy a{color:var(--t);text-decoration:underline!important}

/* Forminator (form 84934, imported from Qatar 90291) */
.lt-form .forminator-ui.forminator-custom-form{margin:0!important;padding:0!important;background:none!important;border:0!important}
.lt-form .forminator-ui .forminator-row{margin:0 -8px 15px!important}
.lt-form .forminator-ui .forminator-col{padding:0 8px!important}
.lt-form .forminator-ui .forminator-row-last{margin-bottom:0!important}
.lt-form .forminator-ui .forminator-label{display:block!important;font-size:13px!important;font-weight:700!important;color:var(--n)!important;margin:0 0 6px!important;line-height:1.3!important;font-family:var(--bf)!important}
.lt-form .forminator-ui .forminator-required{color:var(--c0)!important}
.lt-form .forminator-ui input.forminator-input,.lt-form .forminator-ui textarea.forminator-textarea{width:100%!important;height:42px!important;border:1px solid #C9DCD9!important;border-radius:6px!important;background:#fff!important;padding:0 12px!important;font-size:15px!important;color:var(--n)!important;font-family:var(--bf)!important;box-shadow:none!important;transition:border-color .2s,box-shadow .2s}
.lt-form .forminator-ui textarea.forminator-textarea{height:auto!important;min-height:140px!important;padding:10px 12px!important;resize:vertical}
.lt-form .forminator-ui input.forminator-input:focus,.lt-form .forminator-ui textarea.forminator-textarea:focus{border-color:var(--t)!important;box-shadow:0 0 0 3px rgba(10,99,112,.16)!important;outline:0!important}
.lt-form .forminator-ui .iti{display:block!important;width:100%!important}
.lt-form .forminator-ui .iti input[type=text],.lt-form .forminator-ui .iti input[type=tel]{padding-left:92px!important}
.lt-form .forminator-ui .forminator-description{margin-top:4px!important;font-size:12.5px!important;color:var(--mut)!important}
.lt-form .forminator-ui .forminator-field-textarea .forminator-description{display:none!important}
.lt-form .forminator-ui .forminator-error-message{margin-top:4px!important;padding:0!important;background:none!important;font-size:12.5px!important;color:var(--c2)!important}
.lt-form .forminator-ui .forminator-has_error .forminator-input,.lt-form .forminator-ui .forminator-has_error textarea,.lt-form .forminator-ui .forminator-has_error .select2-selection{border-color:var(--c2)!important}
.lt-form .forminator-ui .forminator-response-message{margin:0 0 14px!important;border-radius:8px!important;font-size:14px!important}
.lt-form .forminator-ui .select2-container{width:100%!important}
.lt-form .forminator-ui .select2-selection{height:42px!important;border:1px solid #C9DCD9!important;border-radius:6px!important;background:#fff!important;display:flex!important;align-items:center}
.lt-form .forminator-ui .select2-selection__rendered{padding:0 12px!important;font-size:15px!important;color:var(--n)!important;line-height:40px!important}
.lt-form .forminator-ui form,.lt-form form.forminator-ui{display:flex!important;flex-wrap:wrap;justify-content:space-between}
.lt-form form.forminator-ui>.forminator-row{flex:0 0 calc(100% + 16px);max-width:none!important}
.lt-form form.forminator-ui>.forminator-response-message{flex:0 0 100%}
.lt-form .forminator-ui .forminator-checkbox__label,.lt-form .forminator-ui .forminator-checkbox__label p{font-size:14px!important;color:var(--ink)!important;line-height:1.45!important;margin:0!important}
.lt-form .forminator-ui .forminator-checkbox__label{margin:0 0 0 10px!important}
.lt-form .forminator-ui .forminator-checkbox-box{border-color:var(--t)!important}
.lt-form .forminator-ui .forminator-button-submit,.lt-form .forminator-ui .forminator-button-submit:focus{display:flex!important;align-items:center;justify-content:center;width:100%!important;height:52px!important;margin:0!important;background:var(--c0)!important;color:#fff!important;border:0!important;border-radius:10px!important;padding:0 16px!important;font-size:17px!important;font-weight:700!important;font-family:var(--bf)!important;box-shadow:0 14px 24px -14px rgba(210,65,44,.95)!important;cursor:pointer;transition:background .2s}
.lt-form .forminator-ui .forminator-button-submit:hover{background:var(--c2)!important}
.lt-form .forminator-ui .forminator-button-submit::after{content:"\2192";margin-left:12px;font-size:20px}
.lt-form .forminator-module-edit-link{display:none!important}
.lt-form .forminator-g-recaptcha iframe{width:304px!important;max-width:none!important}
@media (max-width:767px){.lt-lowhide,.lt-wp__photo,.lt-del__ph,.lt-cta__ph,.lt-hero__ph{display:none!important}}

/* RESPONSIVE (container queries: left side header) */
@container lt (max-width:1200px){
.lt-hero .lt-btn,.lt-cta .lt-btn{padding:0 18px}
.lt-bens li{font-size:15px}
.lt-cta__grid{grid-template-columns:minmax(0,1.2fr) minmax(0,.8fr)}
}
@container lt (max-width:1060px){
.lt-wrap{--gp:36px}
.lt-hero__grid{grid-template-columns:minmax(0,1.25fr) minmax(0,.75fr)}
.lt-bens{grid-template-columns:minmax(0,1fr);gap:8px}
.lt-facts li{font-size:14.5px;gap:8px;padding:4px 6px}
.lt-facts .lt-ic{width:34px;height:34px}
.lt-facts .lt-ic svg{width:18px;height:18px}
.lt-wp__cards{grid-template-columns:repeat(2,minmax(0,1fr))}
.lt-del{grid-template-columns:minmax(0,1fr)!important}
.lt-del__ph{flex:none;aspect-ratio:16/7;min-height:0;margin-bottom:6px}
.lt-del__r{grid-template-columns:repeat(3,minmax(0,1fr))}
.lt-ct{grid-template-columns:minmax(0,1fr)}
.lt-side{display:grid;grid-template-columns:repeat(2,minmax(0,1fr))}
.lt-steps{gap:30px 26px}
.lt-step::after{right:-20px}
}
@container lt (max-width:980px){
.lt-g5,.lt-flow,.lt-facts,.lt-pills{grid-template-columns:repeat(6,minmax(0,1fr))}
.lt-facts{row-gap:12px}
.lt-flow{row-gap:22px}
.lt-g5>*,.lt-flow>li,.lt-facts>*,.lt-pills>*{grid-column:span 2}
.lt-g5>:nth-child(4),.lt-flow>li:nth-of-type(4),.lt-facts>:nth-child(4),.lt-pills>:nth-child(4){grid-column:2/span 2}
.lt-facts li:nth-child(4){border-left:0}
.lt-flow li::after,.lt-opts .lt-grid::before{display:none}
.lt-steps{grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.lt-step::after,.lt-step::before{display:none}
.lt-durs{grid-template-columns:repeat(6,minmax(0,1fr));row-gap:28px}
.lt-durs::before{display:none}
.lt-durs__l{grid-column:1/-1;flex-direction:row;align-items:center;border-radius:16px}
.lt-dur{grid-column:span 2}
.lt-dur::before{display:none}
.lt-dur:nth-child(5){grid-column:2/span 2}
.lt-known{flex-direction:column;align-items:flex-start}
.lt-pills{width:100%}
.lt-g3.lt-panels{grid-template-columns:minmax(0,1fr)}
.lt-aud h3,.lt-card.lt-opt h3{min-height:0}
.lt-rels{grid-template-columns:repeat(2,minmax(0,1fr))}
.lt-cben{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:16px}
.lt-cben li:nth-child(3){border-left:0;padding-left:0}
}
@container lt (max-width:920px){
.lt-head{grid-template-columns:minmax(0,1fr)}
.lt-head .lt-hand,.lt-head .lt-wire{display:none}
.lt-hero__grid,.lt-cta__grid,.lt-wp,.lt-loc{grid-template-columns:minmax(0,1fr)}
.lt-hero__text{padding-bottom:24px}
.lt-hero__ph{aspect-ratio:16/9;min-height:0}
.lt-cta__text{padding-bottom:24px}
.lt-cta__ph{grid-column:auto;grid-row:auto;aspect-ratio:16/9;min-height:0}
.lt-cben{grid-row:auto}
.lt-wp__photo{margin-bottom:-90px}
.lt-del__l>.lt-hand{display:none}
.lt-bens{right:16px;bottom:16px}
:is(.lt-hero__ph,.lt-cta__ph) .lt-img{-webkit-mask-image:none;mask-image:none;border-radius:20px;overflow:hidden}
.lt-hero__ph{margin:0 0 24px}
.lt-cta__ph{margin:0 0 28px}
.lt-faqs{grid-template-columns:minmax(0,1fr)}
.lt-fgrid{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@container lt (max-width:720px){
.lt-band{flex-wrap:wrap}
.lt-band__txt{flex:1 1 60%}
.lt-del__r,.lt-side{grid-template-columns:minmax(0,1fr)}
.lt-wp__cards{padding:0 16px}
.lt-rels{grid-template-columns:minmax(0,1fr)}
}
@container lt (max-width:600px){
.lt-section{padding:36px 0}
.lt-hero,.lt-cta{padding-bottom:0}
.lt-wrap{--gp:18px}
.lt-eyebrow{letter-spacing:.1em}
.lt-g3,.lt-g5,.lt-flow,.lt-steps,.lt-wp__cards,.lt-pills,.lt-durs,.lt-facts,.lt-cben{grid-template-columns:minmax(0,1fr)}
.lt-g5>*,.lt-g5>:nth-child(4),.lt-flow>li,.lt-flow>li:nth-of-type(4),.lt-dur,.lt-dur:nth-child(5),.lt-pills>*,.lt-pills>:nth-child(4),.lt-facts>*,.lt-facts>:nth-child(4){grid-column:auto}
.lt-steps,.lt-wp__cards{grid-auto-rows:auto}
.lt-durs{row-gap:14px}
.lt-pills li{min-height:42px}
.lt-facts{padding:6px 16px}
.lt-facts li{border-left:0;border-top:1.5px solid #fff;padding:10px 0;justify-content:flex-start}
.lt-facts li:first-child{border-top:0}
.lt-cben li{border-left:0;padding:0}
.lt-btns{flex-wrap:wrap}
.lt-btns .lt-btn{flex:1 1 100%}
.lt-btn{white-space:normal;text-align:center;padding:12px 20px}
.lt-band{flex-direction:column;align-items:flex-start}
.lt-band .lt-btn{width:100%}
.lt-form__top,.lt-form__body{padding-left:16px;padding-right:16px}
.lt-card.lt-mode h3{font-size:26px}
.lt-card.lt-mode{padding:22px 18px}
.lt-wp__cards{padding:0 12px}
.lt-rel{padding:18px 16px}
.lt-go{display:none}
.lt-faq__a{padding-left:18px}
.lt-mapcard{padding:12px 8px}
.lt-fgrid{grid-template-columns:minmax(0,1fr)}
}
@container lt (max-width:420px){
.lt-form .forminator-g-recaptcha{transform:scale(.84);transform-origin:0 0;width:256px!important;height:66px!important;overflow:visible!important}
.lt-card .lt-form__top h3{font-size:23px}
.lt-form__top .lt-ic{width:50px;height:50px}
}
@media (prefers-reduced-motion:reduce){.lt-page *{transition:none!important;scroll-behavior:auto!important}}
"""

def scope(css):
    """Prefix every selector with .lt-page (so the theme's own rules never win), inside @media/@container too."""
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    def rule(m):
        sels = [s.strip() for s in m.group(1).split(",")]
        return ",".join(s if s.startswith((".lt-page", "html", "body")) else ".lt-page " + s for s in sels) + "{" + m.group(2) + "}"
    out = re.sub(r"([^{}@;]+)\{([^{}]*)\}", lambda m: rule(m) if m.group(1).strip() else m.group(0), css)
    return re.sub(r"\n\s*", "\n", out).strip()

V = dict(D["VARS"]); V["c0"] = V.pop("c")          # --c would clash with the card-colour names: coral is --c0
CSS = scope(CSS)
RAW = kb.with_vars(RAW, V)

# the country's one map (countries/Belize/map/map-config.json → page; the same on every product, user 2026-11-26)
MAP = kb.country_map(os.path.dirname(HERE))
MAP_CSS = ks.map_css(X, ROT, style=MAP.page.get("style"))
CSS = RAW.strip() + "\n" + CSS + MAP_CSS + ks.footer_css(X, "var(--t)", "var(--d)")

# ---------------------------------------------------------------- sections
H = [DEFS]

# 1 HERO
bens = [("chat", "c", "Start conversations naturally"), ("users", "b", "Build rapport more easily"), ("chart", "a", "Follow up with confidence")]
facts = [("clock", "c", "30–120 Minutes"), ("laptop", "b", "Onsite / Virtual / Hybrid"), ("users", "a", "All Employee Levels"),
         ("gear", "g", "Customisable"), ("pin", "bl", "Delivered Across Belize")]
H.append(f'''<section id="lt-hero" class="lt-section lt-hero"><div class="lt-wrap">
<div class="lt-hero__grid"><div class="lt-hero__text">
<p class="lt-eyebrow"><i class="lt-lead"></i>Lunch Talk</p>
<h1>10 Ways to Overcome a Fear of <span class="lt-acc">Networking</span> Lunch Talk in Belize</h1>
<p class="lt-hero__desc">A practical lunch talk that helps your people in Belize start conversations, build rapport and follow up professionally.</p>
{BTNS}
</div>
<div class="lt-hero__ph">{photo("IMG-01", "fade", "50% 30%", hero=True)}<ul class="lt-bens">{"".join(f'<li class="c-{c}">{ic(i)}<span>{t}</span></li>' for i, c, t in bens)}</ul></div>
<ul class="lt-facts">{"".join(f'<li><span class="lt-gl">{I(i)}</span><span>{t}</span></li>' for i, c, t in facts)}</ul></div>
</div></section>''')

# 2 ABOUT
known = [("g", "Networking Confidence"), ("b", "Professional Networking Skills"), ("a", "Confident Networking"),
         ("c", "Networking Skills for Introverts"), ("g", "Building Professional Connections")]
why = [("door", "c", "Opens doors to new contacts and opportunities"), ("users", "b", "Builds collaboration across teams and organisations"),
       ("star", "a", "Raises professional visibility and trust"), ("chart", "g", "Supports career growth at every level")]
probs = [("x", "c", "Avoiding networking events due to anxiety or discomfort"), ("question", "a", "Not knowing how to start a conversation"),
         ("chat", "bl", "Awkward silences once the small talk runs out"), ("users", "g", "Finding it hard to join groups or follow up afterwards")]
able = [("target", "c", "Prepare for networking with a clear mindset and simple plan"), ("chat", "bl", "Open conversations naturally and confidently"),
        ("handshake", "a", "Build rapport and find common ground"), ("mail", "b", "Follow up professionally to turn conversations into opportunities")]
def panel(icon, c, title, items):
    return (f'<div class="lt-card lt-hover lt-panel c-{c}"><div class="lt-ptop">{ic(icon)}<h3>{title}</h3></div>'
            f'<ul class="lt-plist">{"".join(f"<li class=c-{k}>{ic(n)}<span>{t}</span></li>" for n, k, t in items)}</ul></div>')
H.append(f'''<section id="lt-about" class="lt-section lt-s1"><div class="lt-wrap">
{head("What is this lunch talk about?", f"Turn Networking Nerves Into {acc('Confident Connections')}", "Fear of networking is the nervousness many people feel when they meet new contacts, introduce themselves or join a group conversation at work. In Belize's close-knit, relationship-led business world, from tourism and banking to trade and public service, one good conversation often opens the next door. This lunch talk gives your people simple, practical techniques to prepare, start conversations, build rapport and follow up.")}
<div class="lt-known"><h3>Commonly known as:</h3><ul class="lt-pills">{"".join(f'<li class="c-{c}">{t}</li>' for c, t in known)}</ul></div>
<div class="lt-grid lt-g3 lt-panels">{panel("bulb", "b", "Why it matters", why)}{panel("users", "c", "Problems it addresses", probs)}{panel("target", "g", "Participants leave able to", able)}</div>
</div></section>''')

# 3 FRAMEWORK (the staging page's 10 objectives, before → during → after: section-map question 4)
steps = [("bulb", "Know Why Networking Matters", "See how new connections open doors, ideas and opportunities."),
         ("target", "Set Clear Objectives", "Decide who to meet and what you want from each event."),
         ("leaf", "Overcome Social Anxiety", "Calm nerves with breathing, positive self-talk and visualisation."),
         ("chats", "Communicate Effectively", "Listen actively and ask open questions that keep talk flowing."),
         ("handshake", "Build Rapport and Connection", "Use empathy, open body language and common ground."),
         ("users", "Navigate Group Conversations", "Join, contribute to and leave groups gracefully."),
         ("idcard", "Practise Networking Etiquette", "Make a professional impression and respect local customs."),
         ("shield", "Handle Rejection and Setbacks", "Treat a cool reception as learning, not failure."),
         ("mail", "Follow Up and Maintain Relationships", "Send a thoughtful note and keep in touch over time."),
         ("trophy", "Celebrate Success and Progress", "Notice each step forward and keep building.")]
H.append(f'''<section id="lt-framework" class="lt-section lt-s2"><div class="lt-wrap">
{head("Our framework", f"The 10-Step {acc('Networking Confidence Framework')}", "Ten practical steps, from preparing before an event to following up after it, built on the talk's objectives.")}
<ol class="lt-steps">{"".join(f'<li class="lt-card lt-hover lt-step c-{ROT[i % 5]}"><span class="lt-num">{i + 1}</span><span class="lt-gl">{I(n)}</span><h3>{t}</h3><p>{d}</p></li>' for i, (n, t, d) in enumerate(steps))}</ol>
</div></section>''')

# 4 AGENDA
flow = [("users", "Open", "Settle in and share what makes networking feel hard."),
        ("bulb", "Understand", "Learn the 10 steps and why the nerves happen."),
        ("chats", "Practise", "Try openers, listening and introductions in pairs."),
        ("network", "Discuss", "Talk through real situations from your workplace."),
        ("target", "Commit", "Choose one or two actions for your next event.")]
durs = [("30", "Awareness Boost", "A quick confidence lift for busy teams."),
        ("45", "Explore and Discuss", "The key ideas with guided discussion."),
        ("60", "Apply and Practise", "Practice in pairs plus Q&amp;A. Suits most teams."),
        ("90", "Deepen and Develop", "More practice rounds and real scenarios."),
        ("120", "Custom and Comprehensive", "A tailored workshop for leaders and client-facing teams.")]
DC = ["b", "bl", "a", "g", "c"]
H.append(f'''<section id="lt-agenda" class="lt-section lt-s1"><div class="lt-wrap">
{head("Flexible agenda. Practical learning.", f"Flexible Agenda. {acc('Practical Learning.')}", "Choose 30, 45, 60, 90 or 120 minutes, from a brief awareness session to a hands-on workshop. Every length follows the same five steps.", hand("Same Core Ideas.", "Flexible for Your Team."))}
<ol class="lt-flow">{"".join(f'<li class="lt-card lt-tint lt-hover c-{ROT[i]}"><span class="lt-num">{i + 1}</span><span class="lt-gl">{I(n)}</span><h3>{t}</h3><p>{d}</p></li>' for i, (n, t, d) in enumerate(flow))}</ol>
<div class="lt-durs"><div class="lt-durs__l">{I("clock")}<span>Choose the Right Duration</span></div>{"".join(f'<div class="lt-dur lt-hover c-{DC[i]}{" lt-dur--pop" if m == "60" else ""}">{"<span class=lt-pop>Most popular</span>" if m == "60" else ""}<b>{m}</b><small>Minutes</small><h3>{n}</h3><p>{d}</p></div>' for i, (m, n, d) in enumerate(durs))}</div>
</div></section>''')

# 5 AUDIENCE
aud = [("users", "c", "Team Members", "Build confidence and feel more comfortable starting conversations."),
       ("chat", "b", "Client-Facing Professionals", "Strengthen relationships and create more opportunities."),
       ("chart", "a", f"New Managers {A} Emerging Leaders", "Develop your presence and expand your professional network."),
       ("network", "g", f"Project {A} Cross-Functional Teams", "Collaborate more effectively across departments and perspectives."),
       ("handshake", "bl", f"Business Development {A} Relationship-Focused Roles", "Grow and nurture meaningful professional relationships.")]
H.append(f'''<section id="lt-audience" class="lt-section lt-s2"><div class="lt-wrap">
{head("Who should attend?", f"Who Will Get the Most {acc('From This Session?')}", "This lunch talk is designed for professionals at all levels who want to feel more confident in networking situations and build stronger, more genuine connections.")}
<div class="lt-grid lt-g5">{"".join(f'<div class="lt-card lt-tint lt-hover lt-aud c-{c}"><span class="lt-gl">{I(n)}</span><h3>{t}</h3><p>{d}</p></div>' for n, c, t, d in aud)}</div>
</div></section>''')

# 6 WORKPLACE
sits = [("podium", "c", f"Industry Events {A} Conferences", "Start and sustain meaningful conversations with confidence."),
        ("network", "b", "Internal Networking", "Build stronger relationships across your organisation."),
        ("chats", "a", f"Customer {A} Client Events", "Create positive connections that support long-term partnerships."),
        ("building", "g", "New Role or Organisation", "Meet new colleagues and quickly feel more at ease."),
        ("users", "c", "Professional Associations", "Expand your network and get involved in your industry."),
        ("mail", "bl", "Follow-Up Conversations", "Keep the momentum going and turn first chats into opportunities.")]
H.append(f'''<section id="lt-workplace" class="lt-section lt-s1"><div class="lt-wrap">
{head("Workplace application", f"From Lunch Talk to {acc('Real Conversations')}", "The skills and techniques from this session apply in many workplace situations in Belize, helping your people turn everyday interactions into valuable, lasting connections.")}
<div class="lt-wp"><div class="lt-wp__photo">{photo("IMG-02", "plain", "50% 35%")}</div>
<div class="lt-wp__cards">{"".join(f'<div class="lt-card lt-tint lt-hover lt-sit c-{c}"><span class="lt-gl">{I(n)}</span><h3>{t}</h3><p>{d}</p></div>' for n, c, t, d in sits)}</div>
</div>
{band("bulb", "a", "Want Real Workplace Examples?", "We build the practice around situations your team actually meets.", "See How We Tailor It", "#lt-customise")}
</div></section>''')

# 7 DELIVERY
CHECK = I("check")
def mode(icon, c, title, sub, text, ticks, cls=""):
    tk = f'<ul class="lt-ticks">{"".join(f"<li>{CHECK}<span>{t}</span></li>" for t in ticks)}</ul>' if ticks else ""
    return (f'<div class="lt-mtxt"><div class="lt-ctop">{ic(icon, "lt-ic--lg")}<h3>{title}</h3></div><p class="lt-sub">{sub}</p><p>{text}</p>'
            f'<i class="lt-bar"></i>{tk}</div>')
H.append(f'''<section id="lt-delivery" class="lt-section lt-s2"><div class="lt-wrap">
<div class="lt-del"><div class="lt-del__l">
{head("Delivery options", f"Choose How {acc('Your Team Joins')}", "We offer flexible delivery options, so you can choose the format that works best for your team, your location and your goals.")}
{hand("Practical Confidence.", "Real Conversations.")}
<div class="lt-del__ph">{photo("IMG-03", "plain", "50% 40%")}</div></div>
<div class="lt-del__r">
<div class="lt-card lt-tint lt-hover lt-mode c-c">{mode("users", "c", "Onsite", "Delivered at your workplace or arranged venue.", "We come to you and deliver the lunch talk in person, at your office, workplace or a suitable venue of your choice.", ["Engaging face-to-face sessions", "Ideal for team building", "Minimal setup required"])}</div>
<div class="lt-card lt-tint lt-hover lt-mode c-bl">{mode("laptop", "bl", "Virtual", "Delivered live online for distributed teams.", "Join from anywhere in Belize or around the world with an interactive online session.", ["Live, interactive session", "Easy for distributed teams"])}</div>
<div class="lt-card lt-tint lt-hover lt-mode c-a">{mode("screen", "a", "Hybrid", "Combines onsite and remote participation.", "Bring people together in the same room while others join live online.", ["In-room and online participants", "One connected experience"])}</div>
</div></div>
</div></section>''')

# 8 CUSTOMISE (button → the form until the Customized page is published: section-map question 5)
opts = [("target", "c", "Your Goals", "Focus on the business outcomes that matter most to your organisation.", "62%"),
        ("users", "bl", "Your Audience", "Tailored to your team's roles, experience levels and working style.", "56%"),
        ("building", "g", "Your Industry", "Relevant examples and insights for your sector and context.", "70%"),
        ("doc", "a", "Your Scenarios", "Practice built on real workplace situations your team can relate to.", "58%"),
        ("clock", "p", f"Your Timing {A} Interaction", "From 30 to 120 minutes, from a focused talk to a hands-on workshop.", "66%")]
H.append(f'''<section id="lt-customise" class="lt-section lt-s1"><div class="lt-wrap">
{head("Customisable for you", f"Built Around Your People {acc('and Context')}", "We tailor each lunch talk to your team's needs, your industry and the real situations your people meet at work.", WIRE)}
<div class="lt-opts"><div class="lt-grid lt-g5">{"".join(f'<div class="lt-card lt-tint lt-hover lt-opt c-{c}">{ic(n)}<h3>{t}</h3><p>{d}</p><i class="lt-slider" style="--v:{v}"></i></div>' for n, c, t, d, v in opts)}</div>
{band("chat", "b", "Need something more extensive?", "Ask us about customised corporate training for your organisation.", "Explore Customised Training", CUSTOM or "#lt-contact", external=bool(CUSTOM))}</div>
</div></section>''')

# 9 LOCATIONS: the country's one map
LINES = {"Belize City": "Business district and surrounding areas", "San Pedro": "Ambergris Caye", "Caye Caulker": "Island community, Belize District",
         "Orange Walk": "Northern Belize", "Belmopan": "Government and commercial organisations", "San Ignacio": "Cayo District and western Belize",
         "Dangriga": "Stann Creek District", "Placencia": "Southern coast, Stann Creek District", "Punta Gorda": "Toledo District"}
assert set(LINES) == set(MAP.cities), MAP.cities
H.append(f'''<section id="lt-locations" class="lt-section lt-s2"><div class="lt-wrap">
{head("Lunch talks across Belize", f"Lunch Talks Across {acc('Belize')}", "We deliver onsite at your premises, at an arranged venue, or live online wherever your team is based.")}
<div class="lt-loc"><div class="lt-card lt-mapcard">{MAP.svg()}</div>
<div class="lt-card lt-list"><div class="lt-ptop c-t">{ic("pin")}<h3>Our Delivery Locations</h3></div>
<ul class="lt-places">{"".join(f'<li>{I("pin")}<div><b>{c}</b><span>{LINES[c]}</span></div></li>' for c in MAP.cities)}</ul></div></div>
</div></section>''')

# 10 RELATED (decision 5: the mock-up's six, matched to real talks on the hub, all 200 with content 2026-11-26)
rel = [("chat", "c", "Communication Strategies", "Communicate more clearly, confidently and respectfully at work.", "communication-strategies-lunch-talk-in-belize"),
       ("users", "b", "Building Great Work Relationships", "Learn practical ways to build genuine, lasting workplace connections.", "building-great-work-relationships-lunch-talk-in-belize"),
       ("heart", "a", "Emotional Intelligence", "Understand emotions, build self-awareness and strengthen your interactions.", "emotional-intelligence-lunchtime-talk-in-belize"),
       ("trophy", "c", f"Assertiveness {A} Self-Confidence", "Speak up, share your ideas and express yourself with confidence.", "assertiveness-and-self-confidence-lunch-talk-in-belize"),
       ("ear", "b", "Active Listening", "Listen with intention, ask better questions and build deeper understanding.", "active-listening-lunch-talk-in-belize"),
       ("clock", "p", "Personal Productivity", "Plan your time, focus on what matters and work smarter every day.", "personal-productivity-in-belize")]
H.append(f'''<section id="lt-related" class="lt-section lt-s1"><div class="lt-wrap">
{head("Top 6 Lunch Talks for Belize", f"Keep Building Better {acc('Workplace Connections')}", "Explore more lunch talks that help your team communicate with confidence, build stronger relationships and create a more connected workplace.", hand("Practical Topics. Real Skills.", "A More Connected Belize."))}
<div class="lt-grid lt-g3 lt-rels">{"".join(f'<a class="lt-card lt-hover lt-rel c-{c}" href="{SITE}/{u}/" target="_blank" rel="noopener">{ic(n)}<span class="lt-rel__t"><h3>{t}</h3><span class="lt-go">{I("chevr")}</span><p>{d}</p></span></a>' for n, c, t, d, u in rel)}</div>
{band("question", "c", "Not Sure Which Topic Is Right for Your Team?", "Browse every lunch talk we deliver in Belize and find the right fit.", "View All Lunch Talk Topics", HUB, external=True)}
</div></section>''')

# 11 CTA (before the FAQ: default 3)
cben = [("users", "c", "Practical skills for real conversations"), ("chart", "b", "A more connected and collaborative team"),
        ("star", "a", "More confidence at every level"), ("heart", "p", "A more positive and inclusive workplace")]
H.append(f'''<section id="lt-cta" class="lt-section lt-cta"><div class="lt-wrap">
<div class="lt-cta__grid"><div class="lt-cta__text">
{head("Take the next step", f"Help Your People Network {acc('With More Confidence')}", "Give your organisation in Belize practical strategies for starting conversations, building rapport and creating stronger professional relationships.")}
<div class="lt-btns"><a class="lt-btn lt-btn--solid" href="#lt-contact">Request This Lunch Talk {I("arrow")}</a>{ext(HUB, "Browse Lunch Talk Topics " + I("arrow"), "lt-btn lt-btn--link")}</div></div>
<div class="lt-cta__ph">{photo("IMG-04", "fade", "60% 30%")}</div>
<ul class="lt-cben">{"".join(f'<li class="c-{c}">{ic(n)}<span>{t}</span></li>' for n, c, t in cben)}</ul></div>
</div></section>''')

# 12 FAQ (KTI's published Lunch Talk answers, localised)
cities = MAP.cities
faqs = [("What is the 10 Ways to Overcome a Fear of Networking Lunch Talk?", "A practical, interactive lunch talk of 30 to 120 minutes that helps teams in Belize build networking confidence, start conversations more naturally and create stronger professional relationships."),
        ("What will participants learn?", "The 10 steps: knowing why networking matters, setting clear objectives, overcoming social anxiety, communicating effectively, building rapport and connection, navigating group conversations, practising networking etiquette, handling rejection and setbacks, following up and maintaining relationships, and celebrating success and progress."),
        ("Who is this lunch talk suitable for?", "All employees, at any level or department, including team members, client-facing professionals, new managers and emerging leaders, project and cross-functional teams, and business development roles. No networking experience is needed, and the low-pressure approach suits quieter participants too."),
        ("What are the duration options?", "30, 45, 60, 90 or 120 minutes, with 60 minutes the most popular. Every format is interactive; the longer formats add more practice, discussion and action planning."),
        ("Can you deliver it onsite, virtually or in a hybrid format?", "Yes. We deliver at your workplace or an arranged venue in Belize, as a live virtual session, or as a hybrid session that brings onsite and online participants together."),
        ("Can the content be customised for our organisation?", "Yes. We tailor the session to your business objectives, your audience's level, examples from your industry, real scenarios from your workplace, and the session length and interaction level you choose."),
        ("What is the ideal group size, and can you run multiple sessions?", "We run the talk for small teams and large groups, onsite or virtual. Smaller groups allow more practice, and for larger teams we can run several sessions so every group stays interactive. Tell us your numbers and we will suggest a schedule."),
        ("Can you deliver Lunch Talks in Belize outside Belize City?", f"Yes. We deliver across Belize, including {', '.join(cities[:-1])} and {cities[-1]}, subject to logistics. Live virtual sessions reach teams anywhere in Belize."),
        ("How far in advance should we book?", "As early as you can, especially for onsite sessions, specific dates or sessions outside Belize City. Send an enquiry with your preferred dates and we will confirm availability."),
        ("How do we request a proposal?", 'Use the enquiry form below or email <a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a>, and tell us your team size, preferred format and session length. We will reply within 1 working day with a recommended setup.')]
def faq(i, q, a):
    return f'<details class="lt-faq" name="lt-faq"><summary><span class="lt-num">{i}</span><span class="lt-faq__q">{q}</span>{I("chev")}</summary><div class="lt-faq__a"><p>{a}</p></div></details>'
H.append(f'''<section id="lt-faq" class="lt-section lt-s2"><div class="lt-wrap">
{head("Frequently asked questions", f"Questions Belize Organisations Ask {acc('Before Booking')}", "Here are answers to the most common questions about our Lunch Talks, so you can book with confidence.")}
<div class="lt-faqs"><div class="lt-faqcol">{"".join(faq(i + 1, q, a) for i, (q, a) in enumerate(faqs[:5]))}</div><div class="lt-faqcol">{"".join(faq(i + 6, q, a) for i, (q, a) in enumerate(faqs[5:]))}</div></div>
</div></section>''')

# 13 CONTACT (default 4: full heading + intro + 3 promises)
prom = [("bolt", "g", "Fast Response", "We get back to you within 1 working day."), ("handshake", "a", "No Obligation", "Get expert recommendations with no commitment required."),
        ("users", "b", "Tailored Solution", "We recommend the right format for your team's needs, goals and context.")]
help_ = [("laptop", "Delivery format", "onsite, virtual or hybrid"), ("calendar", "Scheduling", "dates, times and multiple sessions"), ("gear", "Customisation", "goals, examples and scenarios")]
H.append(f'''<section id="lt-contact" class="lt-section lt-s1"><div class="lt-wrap">
{head("Get in touch", f"Tell Us What {acc('Your Team Needs')}", "Share a few details about your team and what you want to achieve, and we will recommend the right lunch talk for you.")}
<div class="lt-ct">
<div class="lt-card lt-form"><div class="lt-form__top c-c">{ic("mail")}<div><p class="lt-eyebrow"><i class="lt-lead"></i>Enquiry Form</p><h3>Send Us an Enquiry</h3><p>Tell us about your lunch talk. We reply within 1 working day.</p></div></div>
<div class="lt-form__body">
[forminator_form id="{FORM_ID}"]
<p class="lt-privacy">{I("lock")}<span>We use your details only to respond to this enquiry. See our {ext(SITE + "/privacy-policy/", "privacy policy")}.</span></p></div></div>
<div class="lt-side">
<div class="lt-card lt-why"><h3>Why Enquire With Us?</h3><p>You're in good hands. Here's what to expect when you reach out.</p>
<ul class="lt-prom">{"".join(f'<li class="c-{c}">{ic(n)}<span><b>{t}</b>{d}</span></li>' for n, c, t, d in prom)}</ul>
<div class="lt-hlp"><h4>We're here to help with</h4><ul>{"".join(f'<li>{I(n)}<span><b>{t}:</b> {d}</span></li>' for n, t, d in help_)}</ul></div></div>
<div class="lt-card lt-direct"><h3>Prefer to reach out directly?</h3><p>You can also contact us with the details below.</p>
<ul class="lt-dir"><li class="c-t">{ic("globe", "lt-ic--sm")}<span>Visit Our Website<br>{ext(SITE + "/", S.field("footer domain link text"))}</span></li>
<li class="c-t">{ic("mail", "lt-ic--sm")}<span>Email Us<br><a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a></span></li></ul></div>
</div></div>
</div></section>''')

# global footer (shared/rules/footer.md): the 8 category links from DOMAIN.md → pages with content, else hub tabs
CATS = [("Leadership Training", SITE + "/leadership-training-courses-in-belize/"),
        ("Communication Skills", COURSES + S.tab("Communication Skills")),
        ("Customer Service", COURSES + S.tab("Customer Service")),
        ("Soft Skills", SITE + "/interpersonal-communication-skills-training-courses-workshops-in-belize/"),
        ("Problem Solving", COURSES + S.tab("Problem Solving & Decision Making")),
        ("Teamwork and Collaboration", COURSES + S.tab("Teamwork and Collaboration")),
        ("Personal Development", COURSES + S.tab("Personal Development")),
        ("Conflict Resolution", COURSES + S.tab("Conflict Resolution and Mediation"))]
H.append(ks.site_footer(X, S, CATS))

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Caveat:wght@700&family=Figtree:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap" rel="stylesheet">\n')
# design rule U21 (user, 2026-11-25): 2 or 3 sections without a handwritten line between two that have one
_at = [i for i, x in enumerate(H) if f"{X}-hand" in x]
assert all(b - a in (3, 4) for a, b in zip(_at, _at[1:])), f"handwritten lines in sections {_at}"
n = ks.write_page(OUT, X, CSS, H, ks.base_js(X), FONTS)
print(f"{OUT}: {n} bytes")
