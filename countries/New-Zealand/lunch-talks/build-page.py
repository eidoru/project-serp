#!/usr/bin/env python3
"""Generates countries/New-Zealand/lunch-talks/page-copy.html (the exact block pasted into the Avada Code Block).
Usage: python3 -I countries/New-Zealand/lunch-talks/build-page.py [out.html]
Look: DESIGN.md (airy aqua, navy bands, wave lines, name badges, wave-cut photos). Words: section-map.md (approved 2026-11-24).
Container queries: the site has a left side header. Every selector below is prefixed with `.lt-page` by scope(), so the
theme's list, heading and blockquote rules never win."""
import json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "shared", "tools"))
import kti_build as kb
import kti_starter as ks

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "page-copy.html")
YEAR = "2026"
S = kb.site(HERE)
D = kb.design(HERE)
SITE, HUB, CUSTOM, COURSES = S.url_site, S.url("lunch talks hub"), S.url("customized page"), S.url("corporate training courses hub")
UP = SITE + "/wp-content/uploads/"
FORM_ID = S.number("lunch talk form id")
ROT = D["ROT"]
ext = kb.ext
A = "&amp;"

# ---------------------------------------------------------------- icons (24x24 line icons)
P = {
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c0-3.6 2.9-6 6.5-6s6.5 2.4 6.5 6"/><path d="M16 4.6a3.5 3.5 0 0 1 0 6.8"/><path d="M18 14.4c2.2.6 3.5 2.6 3.5 5.6"/>',
 "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.4 3.6-7 8-7s8 2.6 8 7"/>',
 "userplus": '<circle cx="9.5" cy="8" r="3.7"/><path d="M2.5 20.5c0-3.8 3-6.5 7-6.5s7 2.7 7 6.5"/><path d="M19 7v6M16 10h6"/>',
 "laptop": '<rect x="4" y="5" width="16" height="11" rx="1.5"/><path d="M2 19h20"/>',
 "gear": '<circle cx="12" cy="12" r="3.2"/><path d="M12 2.8v3M12 18.2v3M2.8 12h3M18.2 12h3M5.5 5.5l2.1 2.1M16.4 16.4l2.1 2.1M18.5 5.5l-2.1 2.1M7.6 16.4l-2.1 2.1"/>',
 "pin": '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
 "bulb": '<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/>',
 "head": '<path d="M6 21v-3.5A7.5 7.5 0 1 1 18.5 12l1.5 3h-2v3a2 2 0 0 1-2 2h-2v1"/><path d="M9 9.5a2.5 2.5 0 1 1 3.5 2.3c-.7.3-1 .7-1 1.5M11.5 16v.1"/>',
 "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/>',
 "chat": '<path d="M12 4c5 0 9 3.3 9 7.5S17 19 12 19c-1.1 0-2.2-.2-3.2-.5L4 20.5l1.3-3.8C3.8 15.4 3 13.5 3 11.5 3 7.3 7 4 12 4z"/><path d="M8.5 11.5h.1M12 11.5h.1M15.5 11.5h.1"/>',
 "handshake": '<path d="M2 11l4-5 4 2"/><path d="M22 11l-4-5-6 2-3.5 3.5a1.5 1.5 0 0 0 2.1 2.1L13 11.5l5.5 5.5"/><path d="M6 6l-4 5 6.5 6.5a1.5 1.5 0 0 0 2.1-2.1"/><path d="M10.6 15.4l1.4 1.4a1.5 1.5 0 0 0 2.1-2.1M14.1 14.7l1.4 1.4a1.5 1.5 0 0 0 2.1-2.1"/>',
 "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.5 3.8 5.5 3.8 9s-1.3 6.5-3.8 9c-2.5-2.5-3.8-5.5-3.8-9S9.5 5.5 12 3z"/>',
 "shield": '<path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
 "leaf": '<path d="M4 20c1-9 6-15 16-16 0 10-5 15-12 14"/><path d="M4 20c3-5 6-8 10-10"/>',
 "warn": '<path d="M12 4l9 16H3z"/><path d="M12 10v4.5M12 17.3v.1"/>',
 "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2.5M12 19v2.5M2.5 12H5M19 12h2.5M5.3 5.3L7 7M17 17l1.7 1.7M18.7 5.3L17 7M7 17l-1.7 1.7"/>',
 "wave": '<path d="M2.5 9c2.4-2.6 4.7-2.6 7.1 0s4.7 2.6 7.1 0 3.5-2.4 4.8-1.6M2.5 15.5c2.4-2.6 4.7-2.6 7.1 0s4.7 2.6 7.1 0 3.5-2.4 4.8-1.6"/>',
 "repeat": '<path d="M4 11a8 8 0 0 1 14-4.5L20.5 9M20.5 4v5h-5M20 13a8 8 0 0 1-14 4.5L3.5 15M3.5 20v-5h5"/>',
 "mega": '<path d="M4 10v4h3l8 5V5l-8 5z"/><path d="M18.5 9a4.5 4.5 0 0 1 0 6M8 14v5h3v-3"/>',
 "body": '<circle cx="12" cy="4.5" r="2"/><path d="M5 9l7 1 7-1M12 10v5l-3 6M12 15l3 6"/>',
 "phone": '<rect x="7" y="2.5" width="10" height="19" rx="2"/><path d="M11 18.5h2"/>',
 "call": '<path d="M6 3.5h3.5l1.5 4.5-2.2 1.6a12 12 0 0 0 5.6 5.6l1.6-2.2 4.5 1.5V18a2.5 2.5 0 0 1-2.7 2.5A16 16 0 0 1 3.5 6.2 2.5 2.5 0 0 1 6 3.5z"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 "network": '<circle cx="12" cy="5" r="2.5"/><circle cx="5" cy="18" r="2.5"/><circle cx="19" cy="18" r="2.5"/><path d="M12 7.5v4M12 11.5l-5.2 4.6M12 11.5l5.2 4.6"/>',
 "brief": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M3 13h18"/>',
 "star": '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.9L12 16.9l-5.2 2.8 1-5.9-4.3-4.1 5.9-.8z"/>',
 "cup": '<path d="M4 9h13v4a6 6 0 0 1-6 6h-1a6 6 0 0 1-6-6z"/><path d="M17 10.5h1.5a2.5 2.5 0 0 1 0 5H16.5M8 3v3M12 3v3"/>',
 "book": '<path d="M12 6.5C9.5 5 6.5 4.5 3 5v13c3.5-.5 6.5 0 9 1.5 2.5-1.5 5.5-2 9-1.5V5c-3.5-.5-6.5 0-9 1.5zM12 6.5v13"/>',
 "check": '<path d="M5 12.5l4.5 4.5L19 7"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "chev": '<path d="M6 9l6 6 6-6"/>',
 "building": '<rect x="5" y="3" width="14" height="18" rx="1"/><path d="M9 7h2M13 7h2M9 11h2M13 11h2M9 15h2M13 15h2M10 21v-3h4v3"/>',
 "sliders": '<path d="M4 6h9M17 6h3M4 12h3M11 12h9M4 18h11M19 18h1"/><circle cx="15" cy="6" r="2"/><circle cx="9" cy="12" r="2"/><circle cx="17" cy="18" r="2"/>',
 "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/><path d="M7.5 14h2M11 14h2M14.5 14h2M7.5 17.5h2M11 17.5h2"/>',
 "lock": '<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
 "bolt": '<path d="M13 2.5L4.5 13.5H11l-1 8 8.5-11H12z"/>',
 "form": '<rect x="5" y="3.5" width="14" height="17.5" rx="2"/><path d="M9 8.5h6M9 12.5h6M9 16.5h3"/>',
 "mount": '<path d="M2.5 19.5l6.5-11 4 6.5 2.5-3.5 6 8z"/><path d="M7.4 11.2l1.6 1.3 1.4-1.3"/>',
 "gift": '<rect x="4" y="9" width="16" height="4"/><path d="M5.5 13v7.5h13V13M12 9v11.5M12 9c-2 0-4.5-.8-4.5-2.7S10.5 3.5 12 9c1.5-5.5 4.5-4.6 4.5-2.7S14 9 12 9z"/>',
 "screen": '<rect x="3" y="4" width="18" height="12" rx="1.5"/><path d="M9 20h6M12 16v4"/><circle cx="12" cy="8.5" r="1.8"/><path d="M8.5 13.5c.6-1.7 1.9-2.5 3.5-2.5s2.9.8 3.5 2.5"/>',
}
FILLED = {
 "linkedin": '<path fill="currentColor" d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.5h4V21H3zM9.5 9.5h3.8v1.6h.1c.5-1 1.8-2 3.8-2 4 0 4.8 2.6 4.8 6V21h-4v-5.1c0-1.2 0-2.8-1.7-2.8s-2 1.3-2 2.7V21h-4z"/>',
 "facebook": '<path fill="currentColor" d="M14 8.5V6.8c0-.8.2-1.3 1.4-1.3H17V2.3c-.3 0-1.3-.1-2.5-.1-2.5 0-4.2 1.5-4.2 4.3v2H7.6v3.6h2.7V21h3.7v-8.9h2.8l.4-3.6H14z"/>',
}
I = kb.icons(P, FILLED)

# ---------------------------------------------------------------- motifs
def waves(c1, c2, n=5, op=.55):
    """Thin flowing contour lines as an SVG data URI (used in <style> only)."""
    ps = []
    for i in range(n):
        k = i*6
        ps.append(f"%3Cpath stroke='{(c1 if i % 2 else c2).replace('#', '%23')}' d='M0 {58+k}C140 {10-k} 250 {120+k} 400 {66-k//2}S650 {8+k} 800 {44+k}'/%3E")
    return (f"url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 800 130' preserveAspectRatio='none' "
            f"fill='none' stroke-width='1.3' opacity='{op}'%3E{''.join(ps)}%3C/svg%3E\")")

# wave-cut photo shapes (objectBoundingBox units): (closed clip path, the open edge drawn as thin lines)
CUT = {
 "hero": ("M.03 0C-.03 .2 .03 .38 .13 .53C.25 .72 .3 .985 .48 .998C.62 1 .7 .72 1 .68L1 0Z", "M.03 0C-.03 .2 .03 .38 .13 .53C.25 .72 .3 .985 .48 .998C.62 1 .7 .72 1 .68"),
 "wp": ("M0 .03C.25 -.02 .6 0 .78 .04C.95 .08 1 .22 1 .4C1 .66 .86 1 .62 1C.38 1 .27 .68 0 .61Z", "M0 .03C.25 -.02 .6 0 .78 .04C.95 .08 1 .22 1 .4C1 .66 .86 1 .62 1C.38 1 .27 .68 0 .61"),
 "del": ("M0 0C.02 .3 .1 .5 .22 .66C.34 .82 .44 .98 .58 1C.74 1.01 .84 .8 1 .74L1 0Z", "M0 0C.02 .3 .1 .5 .22 .66C.34 .82 .44 .98 .58 1C.74 1.01 .84 .8 1 .74"),
 "cta": ("M.04 0C-.02 .14 0 .34 .1 .5C.22 .68 .34 .97 .54 .99C.74 1 .82 .78 1 .74L1 0Z", "M.04 0C-.02 .14 0 .34 .1 .5C.22 .68 .34 .97 .54 .99C.74 1 .82 .78 1 .74"),
}
DEFS = ('<svg class="lt-defs" width="0" height="0" aria-hidden="true"><defs>' + "".join(
    f'<clipPath id="lt-cp-{k}" clipPathUnits="objectBoundingBox"><path d="{v[0]}"/></clipPath>' for k, v in CUT.items()) + '</defs></svg>')

def edge(k):
    p = f'<path d="{CUT[k][1]}" vector-effect="non-scaling-stroke"/>'
    return f'<svg class="lt-edge" viewBox="0 0 1 1" preserveAspectRatio="none" aria-hidden="true">{p}</svg><svg class="lt-edge lt-edge--2" viewBox="0 0 1 1" preserveAspectRatio="none" aria-hidden="true">{p}</svg>'

def divider():
    """The navy wave that a dark band sends up into the section above it."""
    return '<svg class="lt-divider" viewBox="0 0 1200 24" preserveAspectRatio="none" aria-hidden="true"><path d="M0 24V9C180 -6 330 22 560 17S940 -7 1200 12V24Z"/></svg>'

def hand(*lines, cls=""):
    return f'<p class="lt-hand {cls}" aria-hidden="true">' + "<br>".join(lines) + "</p>"

def head(label, h2, intro=None, extra=""):
    s = f'<p class="lt-eyebrow">{label}</p><h2 class="lt-h2">{h2}</h2>'
    if intro: s += f'<p class="lt-intro">{intro}</p>'
    return f'<div class="lt-head"><div>{s}</div>{extra}</div>'

PHOTOS = {  # stand-ins from the Media Library (DOMAIN.md); final photos at Stage 6: (path, Media ID, w, h, alt)
 "IMG-01": ("2026/10/knowles-corporate-team-training-new-zealand-hero.webp", 86868, 1536, 1024, ""),
 "IMG-02": ("2026/10/knowles-leadership-training-new-zealand.webp", 86903, 800, 1000, ""),
 "IMG-03": ("2026/10/knowles-team-training-discussion-new-zealand.webp", 86893, 1536, 1024, ""),
 "IMG-04": ("2026/10/knowles-corporate-training-new-zealand-hero-wide.webp", 86872, 1536, 1024, ""),
}
def photo(slot, cut, pos="center", hero=False):
    src, mid, w, h, alt = PHOTOS[slot]
    tag = f'alt="{alt}" data-media="{mid}"' if alt else f'alt="" data-standin="{mid}"'
    load = 'fetchpriority="high"' if hero else 'loading="lazy"'
    return (f'<div class="lt-ph lt-ph--{cut} lt-lowhide"><figure class="lt-img" data-img="{slot}"><picture>'
            f'<source media="(max-width:767px)" srcset="{kb.GIF}"><img src="{UP}{src}" {tag} width="{w}" height="{h}" {load} '
            f'decoding="async" style="object-position:{pos}"></picture></figure>{edge(cut)}</div>')

def ic(name, cls=""):
    return f'<span class="lt-ic {cls}">{I(name)}</span>'

def band(icon, c, title, text, btn, href, external=False):
    t = ' target="_blank" rel="noopener"' if external else ""
    return (f'<div class="lt-band lt-hover c-{c}">{ic(icon, "lt-ic--lg")}<div class="lt-band__txt"><h3>{title}</h3><p>{text}</p></div>'
            f'<a class="lt-btn lt-btn--solid" href="{href}"{t}>{btn} {I("arrow")}</a></div>')

BTNS = (f'<div class="lt-btns"><a class="lt-btn lt-btn--solid" href="#lt-contact">Request This Lunch Talk {I("arrow")}</a>'
        f'{ext(HUB, "Browse Lunch Talk Topics", "lt-btn lt-btn--outline")}</div>')

# ---------------------------------------------------------------- CSS
RAW = r"""
html:has(.lt-page){scroll-behavior:smooth}
body:has(.lt-page) .fusion-footer,body:has(.lt-page) .avada-page-titlebar-wrapper,body:has(.lt-page) .fusion-page-title-bar,body:has(.lt-page) #sidebar{display:none!important}
body:has(.lt-page) #main{padding:0!important}
body:has(.lt-page) #content{width:100%!important;max-width:none!important;float:none!important;margin:0!important}
body:has(.lt-page) #main>.fusion-row,.fusion-fullwidth:has(.lt-page),.fusion-fullwidth:has(.lt-page) .fusion-builder-row{max-width:none!important;width:100%!important;margin-left:0!important;margin-right:0!important;padding-left:0!important;padding-right:0!important}
.fusion-fullwidth:has(.lt-page){padding-top:0!important;padding-bottom:0!important}
.fusion-layout-column:has(.lt-page),.fusion-layout-column:has(.lt-page)>.fusion-column-wrapper{margin:0!important;padding:0!important;width:100%!important}
.lt-page{@@VARS@@--pad:48px;--lab:#14755A;--line:#D5E6EA;--hf:'Plus Jakarta Sans',system-ui,-apple-system,'Segoe UI',Arial,sans-serif;container:lt / inline-size;position:relative;font-family:'Inter',system-ui,-apple-system,'Segoe UI',Arial,sans-serif;color:var(--ink);font-size:16px;line-height:1.6;overflow-x:clip;-webkit-font-smoothing:antialiased;background:#fff}
.lt-page *,.lt-page *::before,.lt-page *::after{box-sizing:border-box}
.lt-page h1,.lt-page h2,.lt-page h3,.lt-page h4{font-family:var(--hf)!important;color:var(--n);margin:0;padding:0;letter-spacing:-.02em;line-height:1.2;text-transform:none;font-weight:700}
.lt-page p{margin:0 0 12px}
.lt-page p:last-child{margin-bottom:0}
.lt-page ul,.lt-page ol{margin:0;padding:0;list-style:none}
.lt-page li{margin:0}
.lt-page a{text-decoration:none;transition:color .2s,background .2s,border-color .2s}
.lt-page svg{display:block}
.lt-page img{max-width:100%;border:0}
.lt-page figure{margin:0}
.lt-page .c-g{--c:var(--g);--t:#E6F7F2}.lt-page .c-b{--c:var(--b);--t:#EAF5FD}.lt-page .c-a{--c:var(--a);--t:#FFF6E0}.lt-page .c-c{--c:var(--c0);--t:#FEEFEB}.lt-page .c-p{--c:var(--p);--t:#F1EEFD}
"""
CSS = r"""
.lt-defs{position:absolute}
.lt-wrap{max-width:1200px;margin:0 auto;padding:0 28px;position:relative;z-index:1}
.lt-section{padding:var(--pad) 0;position:relative;scroll-margin-top:80px}
.lt-t1{background:linear-gradient(180deg,#F6FCFD 0%,#E9F6F9 100%)}
.lt-t2{background:linear-gradient(180deg,#E4F3F7 0%,#F0FAFC 100%)}
.lt-w{background:#fff}
.lt-wv::before{content:"";position:absolute;right:0;top:0;width:min(46%,680px);height:56px;background:@@WAVE@@ no-repeat right top/100% 100%;pointer-events:none}
.lt-wvb::after{content:"";position:absolute;left:0;bottom:0;width:100%;height:56px;background:@@WAVE@@ no-repeat center/100% 100%;pointer-events:none;opacity:.8}
/* header: small label + heavy heading (fern removed: user, 2026-11-24) */
.lt-head{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:24px;align-items:start;margin:0 0 24px;position:relative}
.lt-eyebrow{font-size:12.5px!important;font-weight:700;letter-spacing:.15em;text-transform:uppercase;color:var(--lab)!important;margin:0 0 6px!important;line-height:1.5!important}
.lt-h2{font-size:clamp(27px,3.7cqi,42px)!important;font-weight:800!important;letter-spacing:-.03em!important;line-height:1.14!important;margin:0 0 8px!important;text-wrap:balance}
.lt-intro{font-size:17px;max-width:760px;line-height:1.55;text-wrap:pretty}
.lt-card p,.lt-hero__desc,.lt-band p{text-wrap:pretty}
.lt-hand{font-family:'Caveat','Segoe Script',cursive!important;font-weight:600;font-size:27px!important;line-height:1.05!important;color:#2F74AE;transform:rotate(-7deg);margin:6px 16px 0 0!important;white-space:nowrap;position:relative}
.lt-hand::after{content:"";display:block;width:62%;height:8px;margin:2px 0 0 18%;border-bottom:2px solid currentColor;border-radius:0 0 60% 40%;opacity:.75}
/* icons */
.lt-ic{width:52px;height:52px;border-radius:50%;background:var(--c,var(--g));color:#fff;display:inline-flex;align-items:center;justify-content:center;flex:none}
.lt-ic svg{width:27px;height:27px}
.lt-ic--sm{width:42px;height:42px}
.lt-ic--sm svg{width:22px;height:22px}
.lt-ic--lg{width:62px;height:62px}
.lt-ic--lg svg{width:31px;height:31px}
/* buttons */
.lt-btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:50px;padding:0 24px;border-radius:12px;font-family:var(--hf);font-weight:700;font-size:15.5px;line-height:1.2;border:1.5px solid var(--k);white-space:nowrap}
.lt-btn svg{width:18px;height:18px;transition:transform .2s;flex:none}
.lt-btn:hover svg{transform:translateX(3px)}
.lt-btn--solid{background:linear-gradient(95deg,var(--k),#0E6E5F);color:#fff;box-shadow:0 12px 22px -14px rgba(6,60,67,.9)}
.lt-btn--solid:hover{background:var(--k2);border-color:var(--k2);color:#fff}
.lt-btn--outline{background:#fff;color:var(--k)}
.lt-btn--outline:hover{background:var(--k);color:#fff}
.lt-btns{display:flex;flex-wrap:nowrap;gap:14px}
/* cards */
.lt-card{background:#fff;border:1px solid var(--line);border-radius:16px;padding:20px;position:relative;box-shadow:0 10px 26px -18px rgba(10,40,57,.4)}
.lt-tint{background:var(--t);border-color:color-mix(in srgb,var(--c) 28%,#fff)}
.lt-hover{transition:transform .35s cubic-bezier(.2,.7,.2,1),box-shadow .35s cubic-bezier(.2,.7,.2,1)}
.lt-hover:hover{transform:translateY(-3px);box-shadow:0 18px 30px -14px color-mix(in srgb,var(--c,var(--g)) 62%,transparent)}
.lt-grid{display:grid;gap:16px}
.lt-g3{grid-template-columns:repeat(3,minmax(0,1fr))}
.lt-g5{grid-template-columns:repeat(5,minmax(0,1fr))}
.lt-card h3{font-size:18px;margin:0 0 6px;text-wrap:balance}
.lt-card p{font-size:15px;line-height:1.5}
.lt-ticks li{display:flex;gap:9px;align-items:flex-start;font-size:15px;line-height:1.45;margin:0 0 8px}
.lt-ticks li:last-child{margin-bottom:0}
.lt-ticks svg{width:18px;height:18px;padding:3px;border-radius:50%;background:var(--g);color:#fff;flex:none;margin-top:2px;stroke-width:3.4}
.lt-band{display:flex;align-items:center;gap:20px;background:linear-gradient(95deg,#DDF3EC,#EDF8FB);border:1px solid #B9DFD3;border-radius:16px;padding:18px 22px;margin-top:20px;box-shadow:0 12px 26px -20px rgba(10,40,57,.5)}
.lt-band h3{font-size:20px;margin:0 0 2px}
.lt-band p{font-size:15px;margin:0}
.lt-band__txt{flex:1 1 auto;min-width:0}
.lt-band .lt-btn{flex:none}
.lt-num{display:inline-flex;align-items:center;justify-content:center;width:32px;height:32px;border-radius:50%;background:color-mix(in srgb,var(--c) 20%,#fff);color:var(--n);font-family:var(--hf);font-weight:700;font-size:15px;flex:none}
/* wave-cut photos */
.lt-ph{position:absolute;z-index:0}
.lt-img{position:absolute;inset:0;background:linear-gradient(135deg,#CFE9EC,#E6F3F6)}
.lt-img picture{display:block;width:100%;height:100%}
.lt-img img{display:block;width:100%;height:100%;object-fit:cover}
.lt-ph--hero .lt-img{clip-path:url(#lt-cp-hero)}.lt-ph--wp .lt-img{clip-path:url(#lt-cp-wp)}.lt-ph--del .lt-img{clip-path:url(#lt-cp-del)}.lt-ph--cta .lt-img{clip-path:url(#lt-cp-cta)}
.lt-edge{position:absolute;inset:0;width:100%;height:100%;overflow:visible;pointer-events:none}
.lt-edge path{fill:none;stroke:#7FC4BE;stroke-width:2.5}
.lt-edge--2{transform:translate(-9px,8px)}
.lt-ph--wp .lt-edge--2{transform:translate(8px,8px)}
.lt-edge--2 path{stroke:#8CBBE3;stroke-width:1.2}

/* 1 HERO */
.lt-hero{background:linear-gradient(180deg,#fff 0%,#E9F6F9 100%);overflow:hidden}
.lt-hero__top{position:relative;margin-top:calc(-1*var(--pad));padding-top:var(--pad)}
.lt-ph--hero{right:0;top:0;bottom:0;width:49.5%}
.lt-hero__text{width:60%;padding:0 0 34px}
.lt-hero h1{font-size:clamp(32px,4.1cqi,52px)!important;font-weight:800!important;letter-spacing:-.035em!important;line-height:1.08!important;margin:0 0 16px!important;max-width:min(80%,46cqi);text-wrap:balance}
.lt-hero__desc{font-size:18px;line-height:1.55;max-width:min(74%,520px);margin:0 0 20px!important}
.lt-page .lt-pills{display:flex;flex-wrap:wrap;gap:12px;max-width:96%;margin:0 0 24px}
.lt-pills li{flex:1 1 150px;display:flex;align-items:center;gap:10px;background:var(--t);border:1px solid color-mix(in srgb,var(--c) 24%,#fff);border-radius:26px;padding:9px 14px 9px 9px;font-size:14px;line-height:1.3;font-weight:600;color:var(--n)}
.lt-pills .lt-ic{width:36px;height:36px}
.lt-pills .lt-ic svg{width:20px;height:20px}
.lt-page .lt-facts{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));background:#fff;border:1px solid var(--line);border-radius:18px;box-shadow:0 20px 40px -24px rgba(10,40,57,.5);padding:18px 8px;margin:16px 0 0}
.lt-facts li{display:flex;align-items:center;gap:11px;padding:4px 10px 4px 13px;border-left:1px solid var(--line);font-family:var(--hf);font-weight:700;font-size:15px;line-height:1.3;color:var(--n)}
.lt-facts li:first-child{border-left:0}
.lt-facts .lt-ic{width:40px;height:40px}
.lt-facts .lt-ic svg{width:21px;height:21px}
.lt-hero__hand{position:absolute!important;right:4px;bottom:0;z-index:2;font-size:25px!important}

/* 2 ABOUT */
.lt-about__grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr)) minmax(0,.86fr);gap:16px}
.lt-known__t{font-size:12.5px!important;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--lab);margin:0 0 20px!important}
.lt-page .lt-known{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:16px;margin:0 0 34px;padding:0 4px}
.lt-badge{background:#fff;border-radius:14px;box-shadow:0 14px 26px -16px rgba(10,40,57,.5);border:1px solid color-mix(in srgb,var(--c) 34%,#fff);display:flex;flex-direction:column;position:relative;rotate:-1.6deg;text-align:center}
.lt-badge:nth-child(even){rotate:1.5deg;translate:0 7px}
.lt-badge::before{content:"";position:absolute;left:50%;top:-9px;width:34px;height:16px;margin-left:-17px;border-radius:5px;background:linear-gradient(180deg,#C9D6DC,#93A7B1);box-shadow:0 2px 3px rgba(10,40,57,.25);z-index:1}
.lt-badge b{display:block;background:var(--c);color:#fff;border-radius:13px 13px 0 0;padding:14px 8px 7px;font-family:var(--hf);font-weight:800;font-size:17px;letter-spacing:.14em;line-height:1.1}
.lt-badge.c-a b,.lt-badge.c-c b{color:var(--n)}
.lt-badge small{display:block;font-family:'Inter',sans-serif;font-size:12px;font-weight:600;letter-spacing:0;margin-top:3px}
.lt-badge span{flex:1;display:flex;align-items:center;justify-content:center;min-height:80px;padding:10px 12px;font-family:'Caveat','Segoe Script',cursive;font-weight:600;font-size:26px;line-height:1.02;color:var(--n);border-bottom:7px solid var(--c);border-radius:0 0 13px 13px;text-wrap:balance}
.lt-ctop{display:flex;align-items:center;gap:13px;margin-bottom:14px}
.lt-ctop h3{margin:0}
.lt-ctx{padding:0;overflow:hidden;display:flex;flex-direction:column}
.lt-ctx svg{width:100%;height:104px;background:linear-gradient(180deg,#D4ECF5,#EEF8F8);flex:none}
.lt-ctx div{padding:16px 18px 18px}
.lt-ctx h3{padding-bottom:9px;border-bottom:3px solid var(--g);border-image:linear-gradient(90deg,var(--g) 34px,transparent 34px) 1;margin-bottom:10px}
.lt-ctx p{font-size:14.5px}

/* dark bands (framework, CTA, footer) */
.lt-dark{background:linear-gradient(180deg,#0A2839 0%,#0B3347 100%);color:#D7E6EC}
.lt-dark::before{content:"";position:absolute;right:0;top:0;width:min(50%,760px);height:66px;background:@@WAVED@@ no-repeat right top/100% 100%;pointer-events:none}
.lt-divider{position:absolute;left:0;bottom:calc(100% - 1px);width:100%;height:22px;z-index:2;pointer-events:none}
.lt-divider path{fill:#0A2839}
.lt-dark .lt-h2,.lt-dark .lt-intro{color:#fff!important}
.lt-dark .lt-eyebrow{color:#7FD6B5!important}
.lt-dark .lt-intro{color:#D7E6EC!important}
.lt-dark .lt-card{color:var(--ink);border-color:transparent}

/* 3 FRAMEWORK */
.lt-step{text-align:center;padding:16px 14px 18px}
.lt-step .lt-num{position:absolute;left:12px;top:12px}
.lt-step .lt-ic{margin:0 auto 10px}
.lt-step h3{font-size:16.5px;line-height:1.25;margin-bottom:5px}
.lt-step p{font-size:14.5px;line-height:1.45}
.lt-take{display:flex;align-items:center;justify-content:center;gap:14px;border:1.5px solid rgba(127,196,190,.6);border-radius:30px;background:rgba(10,40,57,.6);padding:11px 24px;margin:18px 0 0!important;color:#fff;font-size:15.5px;line-height:1.45}
.lt-take svg{width:26px;height:26px;color:#7FD6B5;flex:none}

/* 4 AGENDA */
.lt-flow{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:16px;position:relative}
.lt-flow li{text-align:center;padding:16px 14px 18px}
.lt-flow .lt-num{position:absolute;left:12px;top:12px}
.lt-flow .lt-ic{width:58px;height:58px;margin:0 auto 10px}
.lt-flow li:not(:last-child)::after{content:"";position:absolute;left:calc(50% + 40px);top:43px;width:calc(100% - 64px);height:22px;background:@@JOIN@@ no-repeat center/100% 100%;z-index:2}
.lt-flow h3{font-size:18px;margin-bottom:4px}
.lt-flow p{font-size:14.5px;line-height:1.45}
.lt-sub{font-size:12.5px!important;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--lab);margin:24px 0 12px!important}
.lt-dur{padding:16px}
.lt-dur__top{display:flex;align-items:center;gap:11px;margin-bottom:8px}
.lt-dur__top .lt-ic{width:40px;height:40px}
.lt-dur__top .lt-ic svg{width:24px;height:24px}
.lt-dur__top b{font-family:var(--hf);font-size:19px;color:var(--n);letter-spacing:-.02em}
.lt-dur h3{font-size:16px;margin-bottom:4px}
.lt-dur p{font-size:14px;line-height:1.45}
.lt-dur--pop{border:2px solid var(--a);box-shadow:0 16px 30px -18px rgba(190,130,20,.8)}
.lt-pop{position:absolute;right:12px;top:-12px;background:var(--k);color:#fff;font-size:12px;font-weight:700;letter-spacing:.02em;border-radius:20px;padding:4px 11px;line-height:1.3}

/* 5 AUDIENCE */
.lt-aud{text-align:center;padding:20px 16px}
.lt-aud .lt-ic{width:58px;height:58px;margin:0 auto 12px}
.lt-aud h3{font-size:17px;line-height:1.25}

/* 6 WORKPLACE */
.lt-wp{display:grid;grid-template-columns:minmax(0,.92fr) minmax(0,1fr);gap:30px;position:relative}
.lt-wp__photo{position:relative}
.lt-ph--wp{top:0;bottom:0;right:0;left:min(-28px,calc((1200px - 100cqi)/2 - 28px))}
.lt-wp__photo .lt-hand{position:absolute!important;left:calc(min(-28px,(1200px - 100cqi)/2 - 28px) + 12px);bottom:0;z-index:2;margin:0!important}
.lt-wp__cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
.lt-sit{display:flex;gap:13px;align-items:flex-start;padding:17px 16px}
.lt-sit h3{font-size:16.5px;line-height:1.25;margin-bottom:4px}
.lt-sit p{font-size:14.5px;line-height:1.45}

/* 7 DELIVERY */
.lt-del{overflow:hidden}
.lt-ph--del{right:0;top:0;width:42cqi;height:368px}
.lt-del .lt-head{max-width:58%;min-height:232px;align-content:center}
.lt-mode{padding:20px 20px 108px;overflow:hidden}
.lt-mode .lt-ctop h3{font-size:21px}
.lt-mode .lt-ctop small{display:block;font-family:'Inter',sans-serif;font-size:14.5px;font-weight:500;letter-spacing:0;color:var(--ink)}
.lt-page .lt-mode .lt-ticks{margin-top:10px}
.lt-mode .lt-ticks svg{background:var(--c)}
.lt-mode__art{position:absolute;left:0;bottom:0;width:100%;height:96px;color:color-mix(in srgb,var(--c) 78%,#0A2839)}
.lt-strip{display:flex;flex-wrap:wrap;justify-content:center;gap:8px 0;background:#fff;border:1px solid var(--line);border-radius:18px;box-shadow:0 14px 28px -20px rgba(10,40,57,.5);padding:13px 10px;margin:20px 0 0}
.lt-strip span{display:flex;align-items:center;gap:10px;padding:0 28px;border-left:1.5px solid #B9CBD3;font-weight:600;font-size:15px;color:var(--n)}
.lt-strip span:first-child{border-left:0}
.lt-strip svg{width:22px;height:22px;color:var(--k);flex:none}

/* 8 CUSTOMISE */
.lt-opt .lt-ic{width:56px;height:56px;margin-bottom:12px}
.lt-opt h3{font-size:17px;line-height:1.25}

/* 9 LOCATIONS */
.lt-locs{background:linear-gradient(180deg,#D8EDF6 0%,#E7F5F3 100%)}
.lt-loc{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:28px;align-items:center}
.lt-loc .lt-head{margin-bottom:18px}
.lt-how li{display:flex;gap:13px;align-items:center;margin:0 0 12px;font-weight:600;color:var(--n)}
.lt-loc .lt-hand{display:inline-block;margin:14px 0 0 18px!important}
.lt-map{width:100%;height:auto;max-width:500px;margin:0 auto;overflow:visible}
.lt-map text{font-family:'Inter',Arial,sans-serif;font-size:18.5px;font-weight:700;fill:#0B1030;paint-order:stroke;stroke:#F3FAFC;stroke-width:5px;stroke-linejoin:round}
.lt-map .pn{fill:var(--c);stroke:#fff;stroke-width:1.6}
.lt-region{display:grid;grid-template-columns:auto minmax(0,1fr);gap:4px 11px;padding:16px 15px;align-content:start}
.lt-regions{margin-top:20px}
.lt-region>svg{width:26px;height:26px;color:var(--c);fill:color-mix(in srgb,var(--c) 22%,#fff)}
.lt-region h3{font-size:16px;line-height:1.25;margin:1px 0 4px}
.lt-region p{grid-column:2;font-size:14.5px;line-height:1.55}

/* 10 RELATED */
.lt-rel{display:grid;grid-template-columns:92px minmax(0,1fr);padding:0;overflow:hidden;color:inherit}
.lt-rel__side{background:linear-gradient(160deg,color-mix(in srgb,var(--c) 16%,#fff),color-mix(in srgb,var(--c) 34%,#fff));display:flex;align-items:center;justify-content:center;position:relative}
.lt-rel__side::after{content:"";position:absolute;inset:auto 0 0 0;height:46px;background:@@WAVEW@@ no-repeat center/160% 100%}
.lt-rel__body{padding:18px 18px 16px;display:flex;flex-direction:column}
.lt-rel__body p{margin-bottom:10px}
.lt-rel__go{align-self:flex-end;margin-top:auto;width:34px;height:34px;border-radius:50%;background:#CDEEE4;color:var(--k);display:flex;align-items:center;justify-content:center;transition:background .25s,color .25s}
.lt-rel__go svg{width:18px;height:18px}
.lt-rel:hover .lt-rel__go{background:var(--k);color:#fff}

/* 11 CTA */
.lt-cta__layer{position:absolute;inset:0;overflow:hidden}
.lt-ph--cta{right:0;top:0;width:50%;height:calc(100% - 96px)}
.lt-cta__text{width:54%;padding:0 0 28px;min-height:330px}
.lt-cta .lt-intro{margin:0 0 20px!important;max-width:540px}
.lt-cta .lt-h2{max-width:520px}
.lt-cta .lt-head{margin:0}
.lt-cta .lt-btn--solid{background:linear-gradient(95deg,#178062,#2AA97F);border-color:#59C9A2}
.lt-cta .lt-btn--solid:hover{background:#0E6E5F}
.lt-cta .lt-btn--outline{background:transparent;border-color:#fff;color:#fff}
.lt-cta .lt-btn--outline:hover{background:#fff;color:var(--k)}
.lt-feats{display:grid;grid-template-columns:repeat(3,minmax(0,1fr))}
.lt-feats li{display:flex;gap:15px;align-items:center;padding:4px 22px;border-left:1px solid rgba(255,255,255,.3);font-size:15px;line-height:1.45}
.lt-feats li:first-child{border-left:0;padding-left:0}
.lt-feats b{display:block;font-family:var(--hf);font-size:17.5px;color:#fff}

/* 12 FAQ */
.lt-faqs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px 16px;align-items:start}
.lt-faqcol{display:grid;gap:10px}
.lt-faq{background:#fff;border:1px solid var(--line);border-radius:14px;transition:box-shadow .25s,border-color .25s}
.lt-faq[open]{border-color:color-mix(in srgb,var(--c) 55%,#fff);box-shadow:0 14px 28px -18px color-mix(in srgb,var(--c) 80%,transparent)}
.lt-faq summary{display:flex;align-items:center;gap:14px;padding:12px 16px;min-height:70px;cursor:pointer;list-style:none}
.lt-faq summary::-webkit-details-marker{display:none}
.lt-faq__q{font-weight:600;font-size:16px;color:var(--n);line-height:1.35;flex:1}
.lt-faq summary>svg{width:20px;height:20px;color:var(--n);flex:none;transition:transform .25s}
.lt-faq[open] summary>svg{transform:rotate(180deg)}
.lt-faq__a{margin:0 14px 14px;padding:12px 16px;border-radius:10px;background:var(--t);font-size:15px}
.lt-faq__a a{color:var(--k);font-weight:700;text-decoration:underline!important}

/* 13 CONTACT */
.lt-ct{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:18px;align-items:stretch}
.lt-form{padding:24px 26px}
.lt-form .lt-ctop h3{font-size:24px}
.lt-form .lt-ctop p{margin:2px 0 0}
.lt-side{display:flex;flex-direction:column;gap:16px}
.lt-side>div{padding:22px 20px;flex:1 1 auto;display:flex;flex-direction:column}
.lt-side .lt-eyebrow{font-size:12px!important;margin-bottom:4px!important}
.lt-side h3{font-size:23px;margin-bottom:14px}
.lt-prom{display:grid;gap:10px}
.lt-prom li{display:flex;gap:14px;align-items:center;background:var(--t);border:1px solid color-mix(in srgb,var(--c) 24%,#fff);border-radius:12px;padding:12px 14px;font-size:14.5px;line-height:1.4}
.lt-prom b,.lt-hlp b{display:block;font-family:var(--hf);font-size:16px;color:var(--n)}
.lt-page .lt-hlp{margin-top:16px;padding-top:14px;border-top:1.5px dashed var(--line)}
.lt-hlp li{display:flex;gap:11px;align-items:flex-start;margin:0 0 9px;font-size:14.5px;line-height:1.4}
.lt-hlp svg{width:22px;height:22px;color:var(--lab);flex:none;margin-top:1px}
.lt-hlp b{display:inline;font-size:15px}
.lt-dir{display:flex;flex-direction:column;justify-content:space-evenly;flex:1}
.lt-dir li{display:flex;gap:14px;align-items:center;padding:10px 0;border-top:1px solid var(--line);font-size:14px;line-height:1.35}
.lt-dir li:first-child{border-top:0}
.lt-dir .lt-ic{background:color-mix(in srgb,var(--c) 20%,#fff);color:color-mix(in srgb,var(--c) 65%,#0A2839);width:48px;height:48px}
.lt-dir a{display:block;font-family:var(--hf);font-weight:700;font-size:17px;color:var(--n);overflow-wrap:anywhere}
.lt-dir a:hover{color:var(--k)}
.lt-form .lt-privacy{font-size:13px;color:var(--mut);margin:14px 0 0!important}
.lt-privacy a{color:var(--k);text-decoration:underline!important}

/* FOOTER (shared/rules/footer.md; navy: section map) */
.lt-footer{background:#0A2839;color:#C9DAE2;padding:26px 0 18px;position:relative}
.lt-fgrid{display:grid;grid-template-columns:1.25fr 1fr 1.1fr 1.2fr}
.lt-fcol{padding:12px 26px;border-left:1px solid rgba(255,255,255,.16)}
.lt-fcol:first-child{border-left:0;padding-left:0}
.lt-fcol h3{font-size:18px;letter-spacing:0;margin-bottom:14px;color:#fff}
.lt-fcol p,.lt-fcol li{font-size:15px;line-height:1.55;color:#C9DAE2}
.lt-fcol li{margin:0 0 8px}
.lt-fcol a{color:#C9DAE2}
.lt-fcol a:hover{color:#fff}
.lt-logo{display:flex;align-items:center;gap:12px;margin-bottom:14px}
.lt-logo img{width:56px;height:56px;object-fit:contain;background:#fff;border-radius:12px;padding:4px}
.lt-logo b{display:block;font-family:var(--hf);font-size:22px;letter-spacing:.04em;color:#fff;line-height:1}
.lt-logo span{display:block;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:#7FD6B5;font-weight:700;margin-top:5px;line-height:1.4}
.lt-fcol h3.lt-fol{margin:16px 0 10px}
.lt-social{display:flex;gap:10px}
.lt-social a{width:40px;height:40px;border-radius:10px;background:var(--g);color:#fff;display:inline-flex;align-items:center;justify-content:center}
.lt-social a:hover{background:#2AA97F}
.lt-social svg{width:19px;height:19px}
.lt-fcol .lt-more{color:#7FD6B5;font-weight:700}
.lt-fcon li{display:flex;gap:12px;align-items:flex-start}
.lt-fcon svg{width:20px;height:20px;color:#7FD6B5;flex:none;margin-top:2px}
.lt-fbar{margin-top:18px;padding:16px 0 0;border-top:1px solid rgba(255,255,255,.16);font-size:14px;color:#C9DAE2;text-align:center}

/* Forminator (form 87048) */
.lt-form .forminator-ui.forminator-custom-form{margin:0!important;padding:0!important;background:none!important;border:0!important}
.lt-form .forminator-ui .forminator-row{margin:0 -8px 15px!important}
.lt-form .forminator-ui .forminator-col{padding:0 8px!important}
.lt-form .forminator-ui .forminator-row-last{margin-bottom:0!important}
.lt-form .forminator-ui .forminator-label{display:block!important;font-size:14px!important;font-weight:600!important;color:var(--n)!important;margin:0 0 6px!important;line-height:1.3!important;font-family:'Inter',sans-serif!important}
.lt-form .forminator-ui .forminator-required{color:#C8372D!important}
.lt-form .forminator-ui input.forminator-input,.lt-form .forminator-ui textarea.forminator-textarea{width:100%!important;height:48px!important;border:1px solid #C3D3DB!important;border-radius:10px!important;background:#fff!important;padding:0 14px!important;font-size:15px!important;color:var(--n)!important;font-family:'Inter',sans-serif!important;box-shadow:none!important;transition:border-color .2s,box-shadow .2s}
.lt-form .forminator-ui textarea.forminator-textarea{height:auto!important;min-height:270px!important;padding:12px 14px!important;resize:vertical}
.lt-form .forminator-ui input.forminator-input:focus,.lt-form .forminator-ui textarea.forminator-textarea:focus{border-color:var(--k)!important;box-shadow:0 0 0 3px rgba(10,90,81,.16)!important;outline:0!important}
.lt-form .forminator-ui .iti{display:block!important;width:100%!important}
.lt-form .forminator-ui .iti input[type=text],.lt-form .forminator-ui .iti input[type=tel]{padding-left:92px!important}
.lt-form .forminator-ui .forminator-description{margin-top:4px!important;font-size:12.5px!important;color:var(--mut)!important}
.lt-form .forminator-ui .forminator-field-textarea .forminator-description{display:none!important}
.lt-form .forminator-ui .forminator-error-message{margin-top:4px!important;padding:0!important;background:none!important;font-size:12.5px!important;color:#C8372D!important}
.lt-form .forminator-ui .forminator-has_error .forminator-input,.lt-form .forminator-ui .forminator-has_error textarea,.lt-form .forminator-ui .forminator-has_error .select2-selection{border-color:#C8372D!important}
.lt-form .forminator-ui .forminator-response-message{margin:0 0 14px!important;border-radius:10px!important;font-size:14px!important}
.lt-form .forminator-ui .select2-container{width:100%!important}
.lt-form .forminator-ui .select2-selection{height:48px!important;border:1px solid #C3D3DB!important;border-radius:10px!important;background:#fff!important;display:flex!important;align-items:center}
.lt-form .forminator-ui .select2-selection__rendered{padding:0 14px!important;font-size:15px!important;color:var(--n)!important;line-height:46px!important}
.lt-form .forminator-ui .forminator-checkbox__label,.lt-form .forminator-ui .forminator-checkbox__label p{font-size:14px!important;color:var(--ink)!important;line-height:1.45!important;margin:0!important}
.lt-form .forminator-ui .forminator-checkbox__label{margin:0 0 0 10px!important}
.lt-form .forminator-ui .forminator-checkbox-box{border-color:var(--k)!important}
.lt-form .forminator-ui .forminator-button-submit,.lt-form .forminator-ui .forminator-button-submit:focus{display:flex!important;align-items:center;justify-content:center;width:100%!important;height:54px!important;margin:6px 0 0!important;background:linear-gradient(95deg,#0A5A51,#0E6E5F)!important;color:#fff!important;border:0!important;border-radius:12px!important;padding:0 16px!important;font-size:17px!important;font-weight:700!important;font-family:'Plus Jakarta Sans',sans-serif!important;box-shadow:0 14px 24px -14px rgba(6,60,67,.9)!important;cursor:pointer;transition:background .2s}
.lt-form .forminator-ui .forminator-button-submit:hover{background:#063C43!important}
.lt-form .forminator-ui .forminator-button-submit::after{content:"\2192";margin-left:12px;font-size:20px}
.lt-form .forminator-module-edit-link{display:none!important}
.lt-form .forminator-g-recaptcha iframe{width:304px!important;max-width:none!important}

@media (max-width:767px){.lt-lowhide,.lt-wp__photo{display:none!important}}

/* RESPONSIVE (container queries: left side header; the column is ~1095px at a 1440px window) */
@container lt (max-width:980px){
.lt-g5,.lt-flow{grid-template-columns:repeat(6,minmax(0,1fr))}
.lt-page .lt-known,.lt-page .lt-facts{grid-template-columns:repeat(6,minmax(0,1fr));row-gap:22px}
.lt-g5>*,.lt-flow>*,.lt-known>*,.lt-facts>*{grid-column:span 2}
.lt-g5>:nth-child(4),.lt-flow>:nth-child(4),.lt-known>:nth-child(4),.lt-facts>:nth-child(4){grid-column:2/span 2}
.lt-facts li:nth-child(4){border-left:0}
.lt-steps{grid-template-columns:repeat(2,minmax(0,1fr))}
.lt-steps>*,.lt-steps>:nth-child(4){grid-column:auto}
.lt-flow li::after{display:none}
.lt-about__grid{grid-template-columns:repeat(2,minmax(0,1fr))}
.lt-hero__text{width:64%}
}
@container lt (max-width:860px){
.lt-head{grid-template-columns:minmax(0,1fr)}
.lt-head .lt-hand,.lt-hero__hand,.lt-loc .lt-hand,.lt-wp__photo .lt-hand{display:none}
.lt-hero__text,.lt-cta__text{width:100%;min-height:0;padding:10px 0 16px}
.lt-hero h1,.lt-hero__desc,.lt-page .lt-pills{max-width:none}
.lt-ph{position:relative;left:auto;right:auto;top:auto;bottom:auto;width:100%;height:auto;aspect-ratio:16/9}
.lt-ph--hero,.lt-ph--cta,.lt-ph--del{margin:0;height:auto}
.lt-ph--hero .lt-img,.lt-ph--cta .lt-img,.lt-ph--del .lt-img,.lt-ph--wp .lt-img{clip-path:none;border-radius:20px 20px 90px 20px;overflow:hidden}
.lt-ph--hero,.lt-ph--del{width:calc(100% - 56px);margin:0 28px}
.lt-edge{display:none}
.lt-del .lt-head{max-width:none;min-height:0}
.lt-ph--del{margin:0 28px 20px}
.lt-wp,.lt-loc,.lt-ct{grid-template-columns:minmax(0,1fr);gap:20px}
.lt-g3{grid-template-columns:repeat(2,minmax(0,1fr))}
.lt-modes{grid-template-columns:minmax(0,1fr)}
.lt-cta__layer{position:relative;inset:auto;padding:0 28px}
.lt-cta__text{padding-top:20px}
.lt-faq summary{min-height:58px}
.lt-feats{grid-template-columns:minmax(0,1fr);gap:12px}
.lt-feats li{border-left:0;padding:0}
.lt-faqs{grid-template-columns:minmax(0,1fr)}
.lt-map{max-width:460px}
.lt-fgrid{grid-template-columns:repeat(2,minmax(0,1fr))}
.lt-fcol:nth-child(3){border-left:0;padding-left:0}
.lt-fcol:nth-child(n+3){border-top:1px solid rgba(255,255,255,.16);padding-top:20px;margin-top:8px}
}
@container lt (max-width:720px){
.lt-band{flex-wrap:wrap}
.lt-band__txt{flex:1 1 60%}
}
@container lt (max-width:600px){
.lt-section{padding:36px 0}
.lt-hero__top{margin-top:-36px;padding-top:36px}
.lt-wrap{padding:0 18px}
.lt-g3,.lt-g5,.lt-flow,.lt-steps,.lt-about__grid,.lt-wp__cards{grid-template-columns:minmax(0,1fr)}
.lt-g5>*,.lt-g5>:nth-child(4),.lt-flow>*,.lt-flow>:nth-child(4),.lt-steps>*,.lt-steps>:nth-child(4){grid-column:auto}
.lt-pills li{flex:1 1 100%}
.lt-page .lt-facts{grid-template-columns:minmax(0,1fr);row-gap:0;padding:6px 16px}
.lt-facts>*,.lt-facts>:nth-child(4){grid-column:auto}
.lt-facts li{border-left:0;border-top:1px solid var(--line);padding:11px 0}
.lt-facts li:first-child{border-top:0}
.lt-page .lt-known{grid-template-columns:repeat(2,minmax(0,1fr));gap:22px 14px}
.lt-known>*,.lt-known>:nth-child(4){grid-column:auto}
.lt-known>:nth-child(5){grid-column:1/-1;width:calc(50% - 7px);justify-self:center}
.lt-btns{flex-wrap:wrap}
.lt-btns .lt-btn{flex:1 1 100%}
.lt-btn{white-space:normal;text-align:center;padding:12px 20px}
.lt-band{flex-direction:column;align-items:flex-start}
.lt-band .lt-btn{width:100%}
.lt-regions{grid-template-columns:minmax(0,1fr)}
.lt-strip{flex-direction:column;align-items:flex-start;padding:14px 8px}
.lt-strip span{border-left:0;padding:0 14px}
.lt-take{border-radius:18px;padding:14px 16px;align-items:flex-start}
.lt-form{padding:20px 16px}
.lt-form .lt-ctop{align-items:flex-start}
.lt-fgrid{grid-template-columns:minmax(0,1fr)}
.lt-fcol,.lt-fcol:first-child{border-left:0;padding:16px 0;margin:0}
.lt-fcol+.lt-fcol{border-top:1px solid rgba(255,255,255,.16)}
.lt-wv::before,.lt-dark::before{height:80px;width:80%;opacity:.6}
}
@container lt (max-width:420px){
.lt-form .forminator-g-recaptcha{transform:scale(.84);transform-origin:0 0;width:256px!important;height:66px!important;overflow:visible!important}
}
@container lt (max-width:860px){
.lt-form .forminator-ui textarea.forminator-textarea{min-height:140px!important}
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

JOIN = "url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 120 22' preserveAspectRatio='none' fill='none'%3E%3Cpath d='M2 5C40 -4 66 24 118 16' stroke='%233FA9A0' stroke-width='2.5' stroke-linecap='round'/%3E%3C/svg%3E\")"
V = dict(D["VARS"]); V["c0"] = V.pop("c")          # --c is the card colour in this CSS, so coral is --c0
MARKS = {"WAVED": waves("#2E8C93", "#3F7FB0", 6, .6), "WAVEW": waves("#FFFFFF", "#FFFFFF", 4, .8), "WAVE": waves("#7FC4BE", "#8CBBE3"),
         "JOIN": JOIN}
# the motifs go in as custom properties, once each (url(data:) stays inside <style>)
CSS = re.sub(r"@@(WAVED|WAVEW|WAVE|JOIN)@@", lambda m: f"var(--m-{m.group(1).lower()})", scope(CSS))
RAW = kb.with_vars(RAW, V).replace("--lab:", "".join(f"--m-{k.lower()}:{v};" for k, v in MARKS.items()) + "--lab:", 1)
CSS = RAW.strip() + "\n" + CSS

# ---------------------------------------------------------------- sections
H = [DEFS]

# 1 HERO
pills = [("chat", "g", "Start conversations with ease"), ("shield", "b", "Build confidence in any room"),
         ("handshake", "a", "Turn introductions into connections")]
facts = [("clock", "g", "30–120 Minutes"), ("laptop", "b", "Onsite / Virtual / Hybrid"), ("users", "a", "All Employee Levels"),
         ("gear", "c", "Customisable"), ("pin", "p", "Delivered Across New Zealand")]
H.append(f'''<section id="lt-hero" class="lt-section lt-hero lt-wvb">
<div class="lt-hero__top"><div class="lt-wrap"><div class="lt-hero__text">
<p class="lt-eyebrow">Lunch Talk · Networking Confidence</p>
<h1>10 Ways to Overcome a Fear of Networking Lunch Talk in New Zealand</h1>
<p class="lt-hero__desc">A practical corporate lunch talk that helps teams in New Zealand swap networking nerves for confident, genuine conversations.</p>
<ul class="lt-pills">{"".join(f'<li class="c-{c}">{ic(i)}<span>{t}</span></li>' for i, c, t in pills)}</ul>
{BTNS}
</div></div>
{photo("IMG-01", "hero", "60% 40%", hero=True)}{hand("Real people", "Real conversations", cls="lt-hero__hand")}</div>
<div class="lt-wrap"><ul class="lt-facts">{"".join(f'<li class="c-{c}">{ic(i)}<span>{t}</span></li>' for i, c, t in facts)}</ul></div>
</section>''')

# 2 ABOUT
known = ["Networking Confidence", "Overcoming Networking Nerves", "Confident Business Networking", "Professional Networking Skills", "Networking Without Pressure"]
about = [("leaf", "g", "Why it matters", ["Relationships and opportunities begin with a conversation", "Opens doors to clients, partners and mentors", "Strengthens your professional reputation", "Makes events and business lunches worth the time"]),
         ("warn", "c", "Problems it helps address", ["Nerves before events and introductions", "Not knowing how to start or join a conversation", "Awkward silences and closed body language", "Contacts that go cold after the first meeting"]),
         ("bulb", "p", "Participants will learn to", ["Approach networking with a positive mindset", "Introduce themselves with a clear elevator pitch", "Break the ice and show open body language", "Follow up and keep connections going"])]
HILLS = ('<svg viewBox="0 0 260 104" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><path d="M0 72L44 42l26 18 38-34 40 34 32-20 80 40v52H0z" fill="#A9CFD8"/><path d="M96 37l12-11 13 11-7 4-6-4-5 4z" fill="#fff"/>'
         '<path d="M0 84c50-18 90-6 130 0s90 6 130-10v30H0z" fill="#6FB3A8"/><path d="M0 96c60-10 110 4 170 0s60-4 90-6v14H0z" fill="#3E97A8"/><path d="M14 98c34 4 60-6 96 0m40-2c30 4 60-4 92 0" fill="none" stroke="#fff" stroke-width="1.3" opacity=".7"/></svg>')
H.append(f'''<section id="lt-about" class="lt-section lt-t2 lt-wv">
<div class="lt-wrap">
{head("What is this lunch talk about?", "Confident Networking Starts Before You Walk In", "Fear of networking is the nervousness many professionals feel before meeting new people, introducing themselves and keeping a conversation going. In New Zealand's close-knit business communities, where one conversation often leads to the next opportunity, overcoming it is a practical workplace skill.")}
<p class="lt-known__t">Commonly known as</p>
<ul class="lt-known">{"".join(f'<li class="lt-badge lt-hover c-{ROT[i]}"><b>HELLO<small>I\'m also called</small></b><span>{t}</span></li>' for i, t in enumerate(known))}</ul>
<div class="lt-about__grid">{"".join(f'<div class="lt-card lt-hover c-{c}"><div class="lt-ctop">{ic(i)}<h3>{t}</h3></div><ul class="lt-ticks">{"".join(f"<li>{I('check')}<span>{x}</span></li>" for x in pts)}</ul></div>' for i, c, t, pts in about)}
<div class="lt-card lt-hover lt-ctx c-b">{HILLS}<div><h3>A New Zealand workplace context</h3><p>In many New Zealand industries people know each other, and a good first conversation is remembered. This lunch talk helps your team introduce themselves in a natural, down-to-earth way.</p></div></div></div>
</div></section>''')

# 3 FRAMEWORK (before → during → after: section-map question 2)
steps = [("sun", "Build a Positive Mindset", "Swap worry for curiosity before you arrive."),
         ("wave", "Manage Networking Anxiety", "Name common fears and use simple ways to settle them."),
         ("repeat", "Practise Before You Go", "Rehearse real situations with exercises and role play."),
         ("mega", "Craft Your Elevator Pitch", "Say who you are and what you do, clearly and briefly."),
         ("chat", "Break the Ice", "Open conversations smoothly and help others feel welcome."),
         ("body", "Use Confident Body Language", "Show openness and confidence before you speak."),
         ("handshake", "Build Authentic Connections", "Be genuine, listen actively and find shared interests."),
         ("globe", "Widen Your Network", "Connect across backgrounds, industries and experiences."),
         ("phone", "Use Technology Well", "Let social media and digital tools support connections."),
         ("mail", "Follow Up with Purpose", "Keep in touch so good conversations continue.")]
H.append(f'''<section id="lt-framework" class="lt-section lt-dark">{divider()}
<div class="lt-wrap">
{head("The framework", "10 Ways to Overcome a Fear of Networking", "Ten practical steps from nerves before an event to genuine connections after it.")}
<ol class="lt-grid lt-g5 lt-steps">{"".join(f'<li class="lt-card lt-hover lt-step c-{ROT[i % 5]}"><span class="lt-num">{i + 1}</span>{ic(n)}<h3>{t}</h3><p>{d}</p></li>' for i, (n, t, d) in enumerate(steps))}</ol>
<p class="lt-take">{I("gift")}<span><b>Participant takeaway:</b> 10 practical ways to walk into any event, business lunch or online meeting with more confidence.</span></p>
</div></section>''')

# 4 AGENDA
flow = [("book", "Open", "Settle in and explore what makes networking feel uncomfortable."),
        ("head", "Understand", "See where the nerves come from and the 10 ways to handle them."),
        ("gear", "Practise", "Try introductions, icebreakers and elevator pitches in pairs."),
        ("users", "Discuss", "Talk through real situations from your own workplace."),
        ("target", "Commit", "Choose one or two actions for the next event or meeting.")]
durs = [("30", "Awareness Boost", "Why networking feels hard, plus quick confidence wins. Suits busy teams."),
        ("45", "Explore and Discuss", "The 10 ways and a short introduction exercise. Suits mixed teams."),
        ("60", "Apply and Practise", "Icebreakers, pitches and paired practice. Suits most teams."),
        ("90", "Deepen and Develop", "More practice rounds and follow-up plans. Suits client-facing teams."),
        ("120", "Custom and Comprehensive", "A tailored session with personal networking plans. Suits leaders and sales.")]
H.append(f'''<section id="lt-agenda" class="lt-section lt-w lt-wv">
<div class="lt-wrap">
{head("Flexible agenda. Practical learning.", "Built to Fit the Time You Have", "Choose 30, 45, 60, 90 or 120 minutes. Every length follows the same five practical steps.", hand("Same practical structure.", "Different depth.", "Lasting impact."))}
<ol class="lt-flow">{"".join(f'<li class="lt-card lt-tint lt-hover c-{ROT[i]}"><span class="lt-num">{i + 1}</span>{ic(n)}<h3>{t}</h3><p>{d}</p></li>' for i, (n, t, d) in enumerate(flow))}</ol>
<p class="lt-sub">Choose a duration to suit your team</p>
<div class="lt-grid lt-g5">{"".join(f'<div class="lt-card lt-tint lt-hover lt-dur c-{ROT[i]}{" lt-dur--pop" if m == "60" else ""}">{"<span class=lt-pop>Most popular</span>" if m == "60" else ""}<div class="lt-dur__top">{ic("clock")}<b>{m} min</b></div><h3>{n}</h3><p>{d}</p></div>' for i, (m, n, d) in enumerate(durs))}</div>
</div></section>''')

# 5 AUDIENCE
aud = [("userplus", "Early-Career Professionals", "Feel comfortable in professional settings from the first job onwards."),
       ("chat", f"Sales {A} Client-Facing Teams", "Meet prospects, clients and partners more naturally."),
       ("user", "People Managers", "Build wider relationships and help new team members do the same."),
       ("network", f"Project {A} Cross-Functional Teams", "Connect with people beyond your immediate department."),
       ("star", f"Leaders {A} Supervisors", "Represent your organisation with ease at events and functions.")]
H.append(f'''<section id="lt-audience" class="lt-section lt-t1">
<div class="lt-wrap">
{head("Who should attend?", "Useful Wherever New Conversations Matter", "For anyone whose work depends on meeting people, from new joiners to senior leaders. No networking experience is needed.")}
<div class="lt-grid lt-g5">{"".join(f'<div class="lt-card lt-hover lt-aud c-{ROT[i]}">{ic(n)}<h3>{t}</h3><p>{d}</p></div>' for i, (n, t, d) in enumerate(aud))}</div>
</div></section>''')

# 6 WORKPLACE
sits = [("calendar", "g", f"Industry Events {A} Conferences", "Start conversations and move beyond introductions."),
        ("brief", "b", "Client Meetings", "Build rapport before moving into business."),
        ("network", "a", "Internal Networking", "Build relationships outside your usual team."),
        ("cup", "c", f"Business Lunches {A} Functions", "Feel at ease in informal professional conversations."),
        ("handshake", "p", f"Partner {A} Stakeholder Relationships", "Strengthen connections beyond your organisation."),
        ("mail", "b", "After the Event", "Follow up in a way that feels natural, not forced.")]
H.append(f'''<section id="lt-workplace" class="lt-section lt-t2 lt-wv">
<div class="lt-wrap">
{head("Workplace application", "Put Networking Confidence Into Everyday Work", "Practical techniques people can use straight away in New Zealand workplaces.")}
<div class="lt-wp"><div class="lt-wp__photo">{photo("IMG-02", "wp", "50% 25%")}{hand("Real skills", "Real situations", "Real results", cls="lt-lowhide")}</div>
<div class="lt-wp__cards">{"".join(f'<div class="lt-card lt-hover lt-sit c-{c}">{ic(n, "lt-ic--sm")}<div><h3>{t}</h3><p>{d}</p></div></div>' for n, c, t, d in sits)}</div></div>
{band("bulb", "g", "Want Real Workplace Examples?", "We build the practice around situations your team actually meets.", "See How We Tailor It", "#lt-customise")}
</div></section>''')

# 7 DELIVERY (small line illustrations like the mock-up's)
def person(x, y, s=1):
    return f'<circle cx="{x}" cy="{y}" r="{7 * s:g}"/><path d="M{x - 11 * s:g} {y + 25 * s:g}v-{6 * s:g}a{9 * s:g} {9 * s:g} 0 0 1 {9 * s:g}-{9 * s:g}h{4 * s:g}a{9 * s:g} {9 * s:g} 0 0 1 {9 * s:g} {9 * s:g}v{6 * s:g}z"/>'
ART = {
 "on": person(70, 42) + person(98, 42) + person(126, 42) + '<path d="M170 67V24l44-12v55zM148 67V38h22v29z" opacity=".55"/><path d="M180 28h7M196 25h7M180 38h7M196 36h7M180 48h7M196 48h7M157 46v15" stroke="#fff" stroke-width="3.5" fill="none"/><circle cx="232" cy="42" r="12" opacity=".75"/><path d="M230.5 50h3v17h-3z"/>',
 "vi": '<rect x="92" y="10" width="84" height="54" rx="5" fill="none" stroke="currentColor" stroke-width="4"/><path d="M78 66h112l-6 6H84z"/>' + person(134, 28) + person(214, 46, .7) + person(236, 46, .7),
 "hy": person(78, 38) + person(108, 38) + '<rect x="134" y="12" width="92" height="50" rx="4" fill="none" stroke="currentColor" stroke-width="4"/><path d="M180 12v50M180 62v9M164 72h32" fill="none" stroke="currentColor" stroke-width="3"/>' + person(157, 30, .9) + person(203, 30, .9),
}
def art(k):
    return f'<svg class="lt-mode__art" viewBox="0 0 300 96" preserveAspectRatio="xMidYMax meet" aria-hidden="true"><path d="M-400 78C-200 60 60 56 150 58s350 8 550 22v40H-400z" fill="currentColor" opacity=".16"/><g fill="currentColor">{ART[k]}</g></svg>'
modes = [("users", "g", "on", "Onsite", "In your workplace", "We come to you, so your team can practise together in familiar surroundings.", ["Live practice in pairs and small groups", "Scenarios from your own workplace"]),
         ("screen", "b", "vi", "Virtual", "Live online", "The same interactive session, delivered live to teams anywhere in New Zealand.", ["No travel or room booking", "Breakout practice and discussion"]),
         ("network", "a", "hy", "Hybrid", "The best of both", "Onsite and online participants join one shared session, wherever they are based.", ["One experience for the whole team", "Flexible for every location"])]
H.append(f'''<section id="lt-delivery" class="lt-section lt-w lt-del">
{photo("IMG-03", "del", "50% 35%")}
<div class="lt-wrap">
{head("Delivery options", "Three Ways to Bring the Conversation to Your Team", "Choose the format that works best for your people and your workplace. Each one is practical, interactive and tailored to your context.")}
<div class="lt-grid lt-g3 lt-modes">{"".join(f'<div class="lt-card lt-tint lt-hover lt-mode c-{c}"><div class="lt-ctop">{ic(n)}<h3>{t}<small>{s}</small></h3></div><p>{d}</p><ul class="lt-ticks">{"".join(f"<li>{I('check')}<span>{b}</span></li>" for b in bs)}</ul>{art(k)}</div>' for n, c, k, t, s, d, bs in modes)}</div>
<div class="lt-strip"><span>{I("lock")}Private for your organisation</span><span>{I("clock")}30–120 minutes</span><span>{I("gear")}Customisable</span></div>
</div></section>''')

# 8 CUSTOMISE
opts = [("target", "g", "Focus on Your Outcomes", "We shape the session around your business goals and what you want people to do differently."),
        ("users", "c", "Adapt to Your Audience", "Language, pace and depth to suit your team's roles and levels."),
        ("brief", "b", "Use Your Industry Examples", "Examples and vocabulary your people recognise from their own sector."),
        ("chat", "p", "Bring Your Workplace Situations", "Practise with the real events, meetings and introductions your team faces."),
        ("sliders", "a", f"Choose the Length {A} Interaction", "From 30 to 120 minutes, with as much practice and discussion as you like.")]
H.append(f'''<section id="lt-customise" class="lt-section lt-t1 lt-wv">
<div class="lt-wrap">
{head("Customisable for you", "Your Team. Your Context. Your Conversation.", "Every organisation is different. We tailor the lunch talk to your people, your workplace and the outcomes that matter most to you.")}
<div class="lt-grid lt-g5">{"".join(f'<div class="lt-card lt-hover lt-opt c-{c}">{ic(n)}<h3>{t}</h3><p>{d}</p></div>' for n, c, t, d in opts)}</div>
{band("bulb", "g", "Need Something Beyond a Lunch Talk?", "We also design customised corporate training around your goals, with deeper practice and more topics.", "Explore Customisation Options", CUSTOM, external=True)}
</div></section>''')

# 9 LOCATIONS: real borders (../map/new-zealand-map.json: geoBoundaries + Nominatim)
MAP = json.load(open(os.path.join(HERE, "..", "map", "new-zealand-map.json")))
LON0, LAT0, K = 166.2, -34.2, 60.0
xy, CX = kb.projection(LON0, LAT0, K, MAP["mid_lat"])
def dp(pts, tol):
    """Douglas–Peucker, so the outline stays true but light."""
    if len(pts) < 3: return pts
    (x1, y1), (x2, y2) = pts[0], pts[-1]
    L = math.hypot(x2 - x1, y2 - y1)
    best, bi = 0, 0
    for i in range(1, len(pts) - 1):
        x, y = pts[i]
        dist = abs((x2 - x1)*(y1 - y) - (x1 - x)*(y2 - y1))/L if L else math.hypot(x - x1, y - y1)
        if dist > best: best, bi = dist, i
    if best <= tol: return [pts[0], pts[-1]]
    return dp(pts[:bi + 1], tol)[:-1] + dp(pts[bi:], tol)
def mpath(rings, tol, close=True):
    out = []
    for r in rings:
        pts = [xy(*p) for p in r]
        if len(pts) > 4:
            h = max(range(len(pts)), key=lambda i: math.hypot(pts[i][0] - pts[0][0], pts[i][1] - pts[0][1]))
            pts = dp(pts[:h + 1], tol)[:-1] + dp(pts[h:], tol)
        pts = [(round(x), round(y)) for x, y in pts]
        s, (px, py) = [f"M{pts[0][0]} {pts[0][1]}"], pts[0]
        for x, y in pts[1:]:
            if (x, y) == (px, py): continue
            s.append(f"l{x - px} {y - py}".replace(" -", "-")); px, py = x, y
        if len(s) > 2: out.append("".join(s) + "z")
    return "".join(out)
REG = [("Auckland &amp; Northland", ["Whangarei", "Auckland"]), ("Waikato &amp; Bay of Plenty", ["Hamilton", "Tauranga", "Rotorua"]),
       ("East, Central &amp; Lower North Island", ["Gisborne", "New Plymouth", "Napier", "Palmerston North", "Wellington"]),
       ("Upper &amp; Central South Island", ["Nelson", "Christchurch"]), ("Otago &amp; Southland", ["Queenstown", "Dunedin", "Invercargill"])]
SHOW = {"Whangarei": "Whangārei"}
LEFT = {"Hamilton", "New Plymouth", "Nelson", "Auckland", "Queenstown"}
def nzmap():
    pins = []
    for i, (_, cities) in enumerate(REG):
        g = []
        for n in cities:
            x, y = xy(*MAP["places"][n])
            tx, an = (x - 14, ' text-anchor="end"') if n in LEFT else (x + 14, "")
            g.append(f'<path class="pn" d="M{x:.0f} {y:.0f}c-2-6-10-10.5-10-18a10 10 0 0 1 20 0c0 7.5-8 12-10 18z"/>'
                     + f'<circle cx="{x:.0f}" cy="{y - 18:.0f}" r="3.6" fill="#fff"/><text x="{tx:.0f}" y="{y - 9:.0f}"{an}>{SHOW.get(n, n)}</text>')
        pins.append(f'<g class="c-{ROT[i]}">{"".join(g)}</g>')
    names = ", ".join(SHOW.get(n, n) for _, c in REG for n in c)
    return (f'<svg class="lt-map" viewBox="-30 6 690 790" role="img" aria-label="Map of New Zealand showing {names}">'
            f'<path d="{mpath(MAP["country"], 1.1)}" fill="#B9DCCB" stroke="#6FAE98" stroke-width="1.6" stroke-linejoin="round"/>'
            f'<path d="{mpath([r for m in MAP["municipalities"] for r in m["rings"] if len(r) > 12], 1.6)}" fill="none" stroke="#fff" stroke-width="1.3" stroke-linejoin="round" opacity=".85"/>'
            + "".join(pins) + "</svg>")
how = [("building", "g", "Onsite at your workplace"), ("pin", "b", "At a venue we arrange in your city"), ("laptop", "p", "Live online, anywhere in New Zealand")]
H.append(f'''<section id="lt-locations" class="lt-section lt-locs">
<div class="lt-wrap">
<div class="lt-loc"><div>{head("Locations", "Lunch Talks Across New Zealand", "From Whangārei to Invercargill, we bring this lunch talk to organisations in the main centres and the regions, so teams in different places can share the same practical session.")}
<ul class="lt-how">{"".join(f'<li>{ic(n, f"lt-ic--sm c-{c}")}{t}</li>' for n, c, t in how)}</ul>{hand("Real people. Real places.", "Better conversations.")}</div>
{nzmap()}</div>
<div class="lt-grid lt-g5 lt-regions">{"".join(f'<div class="lt-card lt-hover lt-region c-{ROT[i]}">{I("pin")}<h3>{t}</h3><p>{"<br>".join(SHOW.get(n, n) for n in cs)}</p></div>' for i, (t, cs) in enumerate(REG))}</div>
{band("pin", "b", "Ask About Delivery in Your Location", "Anywhere in New Zealand, onsite or online. Tell us where your team is based.", "Ask About Your Location", "#lt-contact")}
</div></section>''')

# 10 RELATED (decision 5; pages checked 2026-11-24, DOMAIN.md)
rel = [("chat", "g", "Communication Strategies", "Speak clearly, listen well and build stronger working relationships.", "communication-strategies"),
       ("users", "b", "Teamwork and Team Building", "Create trust, collaboration and a culture where everyone contributes.", "teamwork-and-team-building"),
       ("star", "a", "Social Intelligence", "Read people and situations, and respond thoughtfully.", "social-intelligence"),
       ("mount", "c", "Change Management", "Stay open, resilient and positive through change.", "change-management"),
       ("bulb", "p", "Creative Problem-Solving", "Approach challenges with curiosity and fresh ideas.", "creative-problem-solving"),
       ("handshake", "g", "Conflict Resolution", "Turn challenging conversations into progress.", "conflict-resolution")]
H.append(f'''<section id="lt-related" class="lt-section lt-t1 lt-wv">
<div class="lt-wrap">
{head("Top 6 lunch talks for New Zealand", "Keep the Conversation Going", "Six practical lunch talks that build on networking confidence, for teams across New Zealand.")}
<div class="lt-grid lt-g3">{"".join(f'<a class="lt-card lt-hover lt-rel c-{c}" href="{SITE}/{u}-lunch-talk-in-new-zealand/" target="_blank" rel="noopener"><span class="lt-rel__side">{ic(n, "lt-ic--lg")}</span><div class="lt-rel__body"><h3>{t}</h3><p>{d}</p><span class="lt-rel__go">{I("arrow")}</span></div></a>' for n, c, t, d, u in rel)}</div>
{band("bulb", "a", "Not Sure Which Topic Is Right for Your Team?", "Browse every lunch talk we deliver in New Zealand and find the right fit.", "View All Lunch Talk Topics", HUB, external=True)}
</div></section>''')

# 11 CTA (before the FAQ: section-map question 1)
feats = [("gear", "g", "Practical", "Simple techniques people can use in real conversations."),
         ("calendar", "b", "Flexible", "Delivered onsite, virtually or in a hybrid format."),
         ("users", "a", "Tailored", "Customised to your people, goals and workplace.")]
H.append(f'''<section id="lt-cta" class="lt-section lt-dark lt-cta">{divider()}
<div class="lt-cta__layer">{photo("IMG-04", "cta", "70% 35%")}</div>
<div class="lt-wrap"><div class="lt-cta__text">
{head("Take the next step", "Help Your Team Walk Into Any Room with Confidence", "Give people in your New Zealand organisation practical ways to start conversations, make a good first impression and build connections that last.")}
{BTNS}</div>
<ul class="lt-feats">{"".join(f'<li class="c-{c}">{ic(n)}<span><b>{t}</b>{d}</span></li>' for n, c, t, d in feats)}</ul>
</div></section>''')

# 12 FAQ (KTI's published Lunch Talk answers, localised)
cities = [SHOW.get(n, n) for _, c in REG for n in c]
faqs = [("What is the 10 Ways to Overcome a Fear of Networking Lunch Talk?", "A practical, interactive lunch talk of 30 to 120 minutes that helps teams in New Zealand build networking confidence, start conversations more naturally and create stronger professional relationships."),
        ("What will participants learn?", "The 10 ways: building a positive mindset, managing networking anxiety, practising before you go, crafting an elevator pitch, breaking the ice, using confident body language, building authentic connections, widening your network, using technology well and following up with purpose."),
        ("Who is this lunch talk suitable for?", "All employees, at any level or department, including early-career professionals, sales and client-facing teams, people managers, project and cross-functional teams, leaders and supervisors. No networking experience is needed, and the low-pressure approach suits quieter participants too."),
        ("What are the duration options?", "30, 45, 60, 90 or 120 minutes, with 60 minutes the most popular. Every format is interactive; the longer formats add more practice, discussion and action planning."),
        ("Can you deliver it onsite, virtually or in a hybrid format?", "Yes. We deliver at your workplace or an arranged venue in New Zealand, as a live virtual session, or as a hybrid session that brings onsite and online participants together."),
        ("Can the content be customised for our organisation?", "Yes. We tailor the session to your business objectives, your audience's level, examples from your industry, real scenarios from your workplace, and the session length and interaction level you choose."),
        ("What is the ideal group size, and can you run multiple sessions?", "We run the talk for small teams and large groups, onsite or virtual. Smaller groups allow more practice, and for larger teams we can run several sessions so every group stays interactive. Tell us your numbers and we will suggest a schedule."),
        ("Can you deliver outside Auckland, Wellington and Christchurch?", f"Yes. We deliver across New Zealand, including {', '.join(cities[:-1])} and {cities[-1]}, subject to logistics. Live virtual sessions reach teams anywhere in New Zealand."),
        ("How far in advance should we book?", "As early as you can, especially for onsite sessions, specific dates or sessions outside the main cities. Send an enquiry with your preferred dates and we will confirm availability."),
        ("How do we request a proposal?", 'Use the enquiry form below or email <a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a>, and tell us your team size, preferred format and session length. We will reply within one working day with a recommended setup.')]
def faq(i, q, a):
    return f'<details class="lt-faq c-{ROT[(i - 1) % 5]}" name="lt-faq"><summary><span class="lt-num">{i}</span><span class="lt-faq__q">{q}</span>{I("chev")}</summary><div class="lt-faq__a"><p>{a}</p></div></details>'
H.append(f'''<section id="lt-faq" class="lt-section lt-t1">
<div class="lt-wrap">
{head("Frequently asked questions", "Questions New Zealand Organisations Ask Before Booking")}
<div class="lt-faqs"><div class="lt-faqcol">{"".join(faq(i + 1, q, a) for i, (q, a) in enumerate(faqs[:5]))}</div><div class="lt-faqcol">{"".join(faq(i + 6, q, a) for i, (q, a) in enumerate(faqs[5:]))}</div></div>
</div></section>''')

# 13 CONTACT (decision 4: full heading + intro + 3 promises)
prom = [("bolt", "g", "Fast Response", "We reply within 1 business day."), ("users", "a", "No Obligation", "Enquiries and first discussions are obligation-free."),
        ("gear", "p", "Tailored Recommendation", "We suggest the right format and approach for your team.")]
help_ = [("laptop", "Delivery format", "onsite, virtual or hybrid"), ("calendar", "Scheduling", "dates, times and multiple sessions"), ("sliders", "Customisation", "goals, examples and situations")]
H.append(f'''<section id="lt-contact" class="lt-section lt-t2 lt-wv">
<div class="lt-wrap">
{head("Get in touch", "Tell Us About Your Team", "Share a few details and our training team will come back to you with a tailored recommendation. It's quick, and there's no obligation.")}
<div class="lt-ct">
<div class="lt-card lt-form"><div class="lt-ctop c-g">{ic("form")}<div><h3>Lunch Talk Enquiry Form</h3><p>Fill in the form below and our team will get back to you.</p></div></div>
[forminator_form id="{FORM_ID}"]
<p class="lt-privacy">We use your details only to respond to this enquiry. See our {ext(SITE + "/privacy-policy/", "privacy policy")}.</p></div>
<aside class="lt-side"><div class="lt-card"><p class="lt-eyebrow">We're here to help</p><h3>A Simple Way to Get Started</h3>
<ul class="lt-prom">{"".join(f'<li class="c-{c}">{ic(n)}<span><b>{t}</b>{d}</span></li>' for n, c, t, d in prom)}</ul>
<ul class="lt-hlp">{"".join(f'<li>{I(n)}<span><b>{t}:</b> {d}</span></li>' for n, t, d in help_)}</ul></div>
<div class="lt-card"><p class="lt-eyebrow">Prefer to reach out directly?</p><h3>We'd Love to Hear from You</h3>
<ul class="lt-dir"><li class="c-g">{ic("call")}<span>Call us<a href="tel:+6567146663">+65 6714 6663</a></span></li><li class="c-b">{ic("mail")}<span>Email us<a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a></span></li><li class="c-a">{ic("globe")}<span>Visit our website{ext(SITE + "/", "newzealand.knowlesti.com")}</span></li></ul></div></aside>
</div></div></section>''')

# FOOTER (shared/rules/footer.md; URLs from DOMAIN.md)
quick = [("Home", SITE + "/"), ("Corporate Training Courses", COURSES), ("Lunch Talks", HUB), ("Customized Training", CUSTOM),
         ("About Us", SITE + "/about-us/"), ("Contact Us", SITE + "/contact-us/")]
cp = lambda s: f"{SITE}/{s}-training-courses-in-new-zealand/"
cats = [("Leadership Training", cp("leadership")), ("Communication Skills", cp("corporate-communication")), ("Customer Service", cp("customer-service")),
        ("Soft Skills", cp("soft-skills")), ("Problem Solving", COURSES + S.tab("Problem Solving & Decision Making")),
        ("Teamwork and Collaboration", COURSES + S.tab("Teamwork and Collaboration")), ("Personal Development", cp("personal-development")),
        ("Conflict Resolution", COURSES + S.tab("Conflict Resolution"))]
H.append(f'''<footer id="lt-footer" class="lt-footer">{divider()}<div class="lt-wrap"><div class="lt-fgrid">
<div class="lt-fcol"><div class="lt-logo"><img src="{UP}2021/02/Knowles-Training-Institute-New-Zealand-logo.png" alt="Knowles Training Institute New Zealand logo" width="56" height="56" loading="lazy"><div><b>KNOWLES</b><span>Training Institute New Zealand</span></div></div>
<p>Empowering organisations in New Zealand with world-class corporate training solutions that build skills, drive performance and support business growth.</p>
<h3 class="lt-fol">Follow Us</h3><div class="lt-social"><a href="https://www.linkedin.com/company/knowles-training-institute/" target="_blank" rel="noopener" aria-label="LinkedIn">{I("linkedin")}</a><a href="https://www.facebook.com/KnowlesTrainingInstitute" target="_blank" rel="noopener" aria-label="Facebook">{I("facebook")}</a></div></div>
<div class="lt-fcol"><h3>Quick Links</h3><ul>{"".join(f"<li>{ext(h, t)}</li>" for t, h in quick)}</ul></div>
<div class="lt-fcol"><h3>Course Categories</h3><ul>{"".join(f"<li>{ext(h, t)}</li>" for t, h in cats)}<li>{ext(COURSES, "View All Categories &rarr;", "lt-more")}</li></ul></div>
<div class="lt-fcol lt-fcon"><h3>Contact Us</h3><ul>
<li>{I("mail")}<a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a></li>
<li>{I("globe")}{ext(SITE + "/", "newzealand.knowlesti.com")}</li>
<li>{I("pin")}<span>Training delivered across New Zealand, onsite or online</span></li>
<li>{I("clock")}<span>We reply in less than 1 working day</span></li>
<li>{ext(SITE + "/contact-us/", "Send an Enquiry &rarr;", "lt-more")}</li></ul></div>
</div><div class="lt-fbar">© {YEAR} Knowles Training Institute New Zealand. All rights reserved.</div></div></footer>''')

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Caveat:wght@600&family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@700;800&display=swap" rel="stylesheet">\n')
n = ks.write_page(OUT, "lt", CSS, H, ks.base_js("lt"), FONTS)
print(f"{OUT}: {n} bytes")
