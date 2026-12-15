#!/usr/bin/env python3
"""Generates countries/Qatar/lunch-talks/page-copy.html (the exact block pasted into the Avada Code Block)."""
import math, os, sys

OUT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "shared", "tools"))
import kti_build as kb
S = kb.site(HERE)   # site facts: countries/<Country>/DOMAIN.md
D = kb.design(HERE)  # colours: DESIGN.md → Build values
SITE = S.url_site
HUB = S.url("lunch talks hub")
GIF = kb.GIF
UP = SITE + "/wp-content/uploads/"

# ---------------------------------------------------------------- icons (24x24 line icons)
P = {
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c0-3.6 2.9-6 6.5-6s6.5 2.4 6.5 6"/><path d="M16 4.6a3.5 3.5 0 0 1 0 6.8"/><path d="M18 14.4c2.2.6 3.5 2.6 3.5 5.6"/>',
 "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.4 3.6-7 8-7s8 2.6 8 7"/>',
 "usertie": '<circle cx="12" cy="7" r="4"/><path d="M4 21c0-4.4 3.6-7 8-7s8 2.6 8 7"/><path d="M12 14l-1.5 2 1.5 4 1.5-4z"/>',
 "laptop": '<rect x="4" y="5" width="16" height="11" rx="1.5"/><path d="M2 19h20"/>',
 "hybrid": '<rect x="3" y="3.5" width="18" height="12" rx="1.5"/><path d="M8 20h8M12 15.5V20"/><circle cx="12" cy="8.5" r="2"/><path d="M8.5 13.5c.6-1.4 1.9-2.2 3.5-2.2s2.9.8 3.5 2.2"/>',
 "gear": '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>',
 "pin": '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
 "bulb": '<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/>',
 "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/>',
 "trophy": '<path d="M8 4h8v5a4 4 0 0 1-8 0V4z"/><path d="M8 6H5a3 3 0 0 0 3 4M16 6h3a3 3 0 0 1-3 4"/><path d="M12 13v4M8 21h8M9.5 17h5"/>',
 "chat": '<path d="M4 4.5h16v11H9.5L4 20z"/><path d="M8 9h8M8 12h5"/>',
 "chats": '<path d="M3 4h12v8H7.5L3 15.5z"/><path d="M9 15.5v.5h7.5l4.5 3.5V9.5h-3"/>',
 "handshake": '<path d="M2 11l4-5 4 2"/><path d="M22 11l-4-5-6 2-3.5 3.5a1.5 1.5 0 0 0 2.1 2.1L13 11.5l5.5 5.5"/><path d="M6 6l-4 5 6.5 6.5a1.5 1.5 0 0 0 2.1-2.1"/><path d="M10.6 15.4l1.4 1.4a1.5 1.5 0 0 0 2.1-2.1M14.1 14.7l1.4 1.4a1.5 1.5 0 0 0 2.1-2.1"/>',
 "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.5 3.8 5.5 3.8 9s-1.3 6.5-3.8 9c-2.5-2.5-3.8-5.5-3.8-9S9.5 5.5 12 3z"/>',
 "mic": '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3M9 21h6"/>',
 "eye": '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 "lotus": '<path d="M12 20c-5 0-9-2.6-9-7 3 0 6 1.4 9 4.6 3-3.2 6-4.6 9-4.6 0 4.4-4 7-9 7z"/><path d="M12 17.5c-2.2-3-2.2-8.4 0-12.5 2.2 4.1 2.2 9.5 0 12.5z"/>',
 "alert": '<path d="M12 3.5l9.5 17h-19z"/><path d="M12 10v4.5M12 17.6v.2"/>',
 "heart": '<path d="M12 20s-8-4.6-8-10.2A4.3 4.3 0 0 1 12 7a4.3 4.3 0 0 1 8 2.8C20 15.4 12 20 12 20z"/>',
 "phone": '<rect x="7" y="2.5" width="10" height="19" rx="2"/><path d="M11 18h2"/>',
 "plan": '<rect x="5" y="4.5" width="14" height="17" rx="2"/><path d="M9 3h6v3H9z"/><path d="M8.5 12l2 2 4-4M8.5 17.5h7"/>',
 "network": '<circle cx="12" cy="5" r="2.5"/><circle cx="5" cy="18" r="2.5"/><circle cx="19" cy="18" r="2.5"/><path d="M12 7.5v4M12 11.5l-5.2 4.6M12 11.5l5.2 4.6"/>',
 "book": '<path d="M2 5c3-1 6-1 10 1 4-2 7-2 10-1v14c-3-1-6-1-10 1-4-2-7-2-10-1z"/><path d="M12 6v14"/>',
 "briefcase": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M3 13h18"/>',
 "chart": '<path d="M3 20h18"/><path d="M4 16l5-5 4 3 7-7"/><path d="M15 7h5v5"/>',
 "headset": '<path d="M4 15v-3a8 8 0 0 1 16 0v3"/><rect x="3" y="14" width="4" height="6" rx="1.5"/><rect x="17" y="14" width="4" height="6" rx="1.5"/><path d="M19 20c0 1-1.5 1.5-4 1.5"/>',
 "star": '<path d="M12 3l2.8 5.7 6.2.9-4.5 4.4 1 6.2-5.5-2.9-5.5 2.9 1-6.2L3 9.6l6.2-.9z"/>',
 "seedling": '<path d="M12 21v-9"/><path d="M12 12c0-4-3-7-8-7 0 4 3 7 8 7zM12 12c0-3 2.5-6 7-6 0 3.5-2.5 6-7 6z"/>',
 "badge": '<rect x="4" y="6" width="16" height="15" rx="2"/><path d="M9.5 3h5v4h-5z"/><circle cx="12" cy="12" r="2.5"/><path d="M8 18c.8-1.7 2.2-2.5 4-2.5s3.2.8 4 2.5"/>',
 "cup": '<path d="M4 9h13v4a6 6 0 0 1-6 6h-1a6 6 0 0 1-6-6z"/><path d="M17 10.5h1.5a2.5 2.5 0 0 1 0 5H16.5M8 3v3M12 3v3"/>',
 "megaphone": '<path d="M3 10v4h4l9 5V5l-9 5z"/><path d="M19 9a4 4 0 0 1 0 6"/>',
 "swap": '<path d="M4 8h14l-3-3M20 16H6l3 3"/>',
 "send": '<path d="M21.5 2.5L11 13M21.5 2.5l-6.5 19-4-8.5-8.5-4z"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 "check": '<path d="M5 12.5l4.5 4.5L19 7"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "chev": '<path d="M6 9l6 6 6-6"/>',
 "building": '<rect x="5" y="3" width="14" height="18" rx="1"/><path d="M9 7h2M13 7h2M9 11h2M13 11h2M9 15h2M13 15h2M10 21v-3h4v3"/>',
 "sliders": '<path d="M4 6h9M17 6h3M4 12h3M11 12h9M4 18h11M19 18h1"/><circle cx="15" cy="6" r="2"/><circle cx="9" cy="12" r="2"/><circle cx="17" cy="18" r="2"/>',
 "compass": '<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>',
 "shield": '<path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
 "body": '<circle cx="12" cy="4.5" r="2"/><path d="M5 9l7 1 7-1M12 10v5l-3 6M12 15l3 6"/>',
 "tie": '<path d="M10 3h4l-1 3 2 10-3 4-3-4 2-10z"/>',
 "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
 "scenario": '<rect x="3" y="4" width="18" height="13" rx="2"/><path d="M8 21h8M12 17v4"/><path d="M7 9h4M7 12h7"/><circle cx="16.5" cy="9.5" r="1.5"/>',
 "gears": '<circle cx="9" cy="9" r="2.4"/><path d="M9 3.5v2M9 12.5v2M3.5 9h2M12.5 9h2M5.1 5.1l1.4 1.4M11.5 11.5l1.4 1.4M5.1 12.9l1.4-1.4M11.5 6.5l1.4-1.4"/><circle cx="16.5" cy="16.5" r="2"/><path d="M16.5 12v1.5M16.5 19.5V21M12 16.5h1.5M19.5 16.5H21M13.3 13.3l1 1M18.7 18.7l1 1M13.3 19.7l1-1M18.7 14.3l1-1"/>',
 "chatclock": '<path d="M12 3a9 9 0 1 1-7.8 13.5L3 21l4.4-1.2A9 9 0 0 1 12 3z"/><path d="M12 7.5V12l3 2"/>',
 "clipcheck": '<rect x="5" y="4.5" width="14" height="17" rx="2"/><path d="M9 3h6v3H9z"/><path d="M8.5 13l2.5 2.5 4.5-5"/>',
}
FILLED = {
 "linkedin": '<path fill="currentColor" d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.5h4V21H3zM9.5 9.5h3.8v1.6h.1c.5-1 1.8-2 3.8-2 4 0 4.8 2.6 4.8 6V21h-4v-5.1c0-1.2 0-2.8-1.7-2.8s-2 1.3-2 2.7V21h-4z"/>',
 "facebook": '<path fill="currentColor" d="M14 8.5V6.8c0-.8.2-1.3 1.4-1.3H17V2.3c-.3 0-1.3-.1-2.5-.1-2.5 0-4.2 1.5-4.2 4.3v2H7.6v3.6h2.7V21h3.7v-8.9h2.8l.4-3.6H14z"/>',
}

I = kb.icons(P, FILLED)

COL = D["COL"]
ROT = D["ROT"]

def ext(href, text, cls=""):
    return f'<a class="{cls}" href="{href}" target="_blank" rel="noopener">{text}</a>'

def head(label, h2, intro=None, rule=True, extra=""):
    s = f'<p class="lt-eyebrow">{label}</p><h2 class="lt-h2">{h2}</h2>'
    if intro: s += f'<p class="lt-intro">{intro}</p>'
    if rule: s += '<span class="lt-rule" aria-hidden="true"></span>'
    return f'<div class="lt-head{extra}">{s}</div>'

def img(slot, ratio, src, mid, w, h, hero=False, pos="center", alt=None):
    """alt=None -> stand-in (empty alt, data-standin); alt given -> final image (data-media)."""
    load = 'fetchpriority="high" decoding="async"' if hero else 'loading="lazy" decoding="async"'
    tag = f'alt="" data-standin="{mid}"' if alt is None else f'alt="{alt}" data-media="{mid}"'
    return (f'<figure class="lt-img lt-lowhide" data-img="{slot}" style="aspect-ratio:{ratio}">'
            f'<picture><source media="(max-width:767px)" srcset="{GIF}">'
            f'<img src="{UP}{src}" {tag} width="{w}" height="{h}" {load} '
            f'style="width:100%;height:100%;object-fit:cover;object-position:{pos}"></picture></figure>')

def band(icon, c, title, text, btn, href, external=False):
    a = (f'<a class="lt-btn lt-btn--solid" href="{href}" target="_blank" rel="noopener">' if external
         else f'<a class="lt-btn lt-btn--solid" href="{href}">')
    return (f'<div class="lt-band lt-hover c-{c}"><span class="lt-ic">{I(icon)}</span>'
            f'<div class="lt-band__txt"><h3>{title}</h3><p>{text}</p></div>{a}{btn} {I("arrow")}</a></div>')

# ---------------------------------------------------------------- CSS
CSS = r"""
.lt-page{@@VARS@@
 container:lt / inline-size;font-family:'Inter',system-ui,-apple-system,'Segoe UI',Arial,sans-serif;color:var(--ink);font-size:16px;line-height:1.6;overflow-x:clip;scroll-behavior:smooth;-webkit-font-smoothing:antialiased}
html:has(.lt-page){scroll-behavior:smooth}
/* this page shows only its own footer (user, 2026-11-18); also hidden via Avada page options */
body:has(.lt-page) .fusion-footer{display:none!important}
/* sections span the full content width (user, 2026-11-18): remove theme padding, site width and column spacing around the page */
body:has(.lt-page) #main{padding:0!important}
body:has(.lt-page) #main>.fusion-row,.fusion-fullwidth:has(.lt-page),.fusion-fullwidth:has(.lt-page) .fusion-builder-row{max-width:none!important;width:100%!important;margin-left:0!important;margin-right:0!important;padding-left:0!important;padding-right:0!important}
.fusion-layout-column:has(.lt-page),.fusion-layout-column:has(.lt-page)>.fusion-column-wrapper{margin:0!important;padding:0!important;width:100%!important}
.lt-page *,.lt-page *::before,.lt-page *::after{box-sizing:border-box}
.lt-page h1,.lt-page h2,.lt-page h3,.lt-page h4{font-family:'Source Serif 4',Georgia,'Times New Roman',serif!important;color:var(--n);margin:0;padding:0;letter-spacing:-.015em;line-height:1.15;text-transform:none;font-weight:700}
.lt-page p{margin:0 0 12px}
.lt-page p:last-child{margin-bottom:0}
.lt-page ul,.lt-page ol{margin:0;padding:0;list-style:none}
.lt-page a{text-decoration:none;transition:color .2s,background .2s,border-color .2s}
.lt-page svg{display:block}
.lt-page img{max-width:100%;border:0}
.lt-page figure{margin:0}
.lt-wrap{max-width:1200px;margin:0 auto;padding:0 24px;position:relative;z-index:1}
.lt-section{padding:24px 0;position:relative;overflow:hidden;scroll-margin-top:80px}
.lt-tint{background:linear-gradient(180deg,#F6F6FA 0%,#EEF0F7 100%)}
.lt-m{color:var(--m)}
/* header pattern */
.lt-eyebrow{display:flex!important;align-items:center;gap:14px;font-size:12px!important;font-weight:600;letter-spacing:.22em;text-transform:uppercase;color:var(--n)!important;margin:0 0 12px!important;line-height:1.4!important}
.lt-eyebrow::before{content:"";width:56px;height:1.5px;background:var(--m);flex:none}
.lt-h2{font-size:clamp(28px,3.8cqi,46px)!important;margin:0 0 12px!important}
.lt-intro{font-size:17px;max-width:680px}
.lt-rule{display:block;width:56px;height:3px;background:var(--g);margin-top:18px}
.lt-head{margin-bottom:28px}
.lt-center{text-align:center}.lt-center .lt-eyebrow{justify-content:center}.lt-center .lt-intro{margin-left:auto;margin-right:auto}.lt-center .lt-rule{margin-left:auto;margin-right:auto}
/* colour helpers */
.c-m{--c:#7B1E3A}.c-b{--c:#1F4FA3}.c-g{--c:#C9962B}.c-t{--c:#0F7B6C}.c-p{--c:#5B2A86}
.lt-ic{--c:var(--m);width:52px;height:52px;border-radius:50%;background:var(--c);color:#fff;display:inline-flex;align-items:center;justify-content:center;flex:none}
.lt-ic svg{width:26px;height:26px}
.lt-ic--soft{background:color-mix(in srgb,var(--c) 12%,#fff);color:var(--c)}
.lt-ic--sm{width:42px;height:42px}.lt-ic--sm svg{width:21px;height:21px}
.lt-ic--lg{width:64px;height:64px}.lt-ic--lg svg{width:30px;height:30px}
/* buttons */
.lt-btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:50px;padding:0 26px;border-radius:4px;font-weight:600;font-size:16px;line-height:1.2;border:2px solid var(--m);cursor:pointer;white-space:nowrap}
.lt-btn svg{width:18px;height:18px;transition:transform .2s}
.lt-btn:hover svg{transform:translateX(3px)}
.lt-page .lt-btn--solid{background:var(--m);color:#fff}
.lt-page .lt-btn--solid:hover{background:var(--m2);border-color:var(--m2);color:#fff}
.lt-page .lt-btn--outline{background:#fff;color:var(--m)}
.lt-page .lt-btn--outline:hover{background:#FBF2F5;color:var(--m2)}
.lt-page .lt-btn--white{background:#fff;border-color:#fff;color:var(--m)}
.lt-page .lt-btn--white:hover{background:#F7EDF0;color:var(--m2)}
.lt-page .lt-btn--ghost{background:transparent;border-color:rgba(255,255,255,.85);color:#fff}
.lt-page .lt-btn--ghost:hover{background:rgba(255,255,255,.12);color:#fff}
.lt-btns{display:flex;flex-wrap:nowrap;gap:12px}
.lt-btns .lt-btn{padding:0 20px;font-size:15px;flex:0 0 auto}
/* cards */
.lt-card{--c:var(--m);background:#fff;border:1px solid var(--line);border-radius:10px;padding:22px;position:relative}
/* smooth lift on every card, links included (.lt-page a would otherwise override the transition) */
.lt-page .lt-hover{transition:transform .35s cubic-bezier(.2,.7,.2,1),box-shadow .35s cubic-bezier(.2,.7,.2,1),border-color .35s ease,color .2s;will-change:transform}
.lt-hover:hover{transform:translateY(-3px);box-shadow:0 14px 28px -12px color-mix(in srgb,var(--c,#7B1E3A) 60%,transparent)}
.lt-bracket::before{content:"";position:absolute;left:-1px;top:-1px;width:38px;height:38px;border-left:4px solid var(--m);border-top:4px solid var(--m);border-top-left-radius:10px;pointer-events:none}
.lt-grid{display:grid;gap:20px}
.lt-g2{grid-template-columns:repeat(2,minmax(0,1fr))}.lt-g3{grid-template-columns:repeat(3,minmax(0,1fr))}.lt-g5{grid-template-columns:repeat(5,minmax(0,1fr))}
.lt-card h3{font-size:20px;margin-bottom:6px}
.lt-card p{font-size:15px;color:var(--ink)}
.lt-bul li{position:relative;padding-left:18px;margin:0 0 7px;font-size:15px}
.lt-bul li::before{content:"";position:absolute;left:2px;top:.62em;width:7px;height:7px;border-radius:50%;background:var(--g)}
.lt-ticks li{display:flex;gap:8px;align-items:flex-start;font-size:14.5px;margin:0 0 6px}
.lt-ticks svg{width:18px;height:18px;color:var(--c,var(--m));flex:none;margin-top:3px}
/* card band */
.lt-band{--c:var(--m);display:flex;align-items:center;gap:20px;background:#fff;border:1px solid var(--line);border-left:5px solid var(--m);border-radius:10px;padding:20px 24px;margin-top:28px;box-shadow:0 8px 24px -16px rgba(20,33,61,.35)}
.lt-band h3{font-size:22px;margin-bottom:2px}
.lt-band p{margin:0;font-size:15px}
.lt-band__txt{flex:1 1 auto;min-width:0}
.lt-band .lt-btn{flex:none}
/* signature diagonal corners */
.lt-corner-br::after,.lt-corner-tr::after,.lt-corner-bl::after{content:"";position:absolute;width:clamp(56px,11cqi,170px);height:clamp(56px,11cqi,170px);background:linear-gradient(135deg,var(--m) 0%,var(--m2) 100%);z-index:0;pointer-events:none}
.lt-corner-br::after{right:0;bottom:0;clip-path:polygon(100% 0,100% 100%,0 100%)}
.lt-corner-tr::after{right:0;top:0;clip-path:polygon(0 0,100% 0,100% 100%)}
.lt-corner-bl::after{left:0;bottom:0;clip-path:polygon(0 0,100% 100%,0 100%)}
.lt-img{position:relative;overflow:hidden;background:linear-gradient(135deg,#EDE3E7,#E4E7F1);border-radius:12px}
.lt-img img{display:block}
/* mobile (user, 2026-11-19): no photos on phones (the <source> above stops the download), and the hero facts become a one-per-row list */
@media (max-width:767px){
 .lt-lowhide,.lt-hero__media,.lt-wp__photo,.lt-del__photo,.lt-cta__photo{display:none!important}
 .lt-page .lt-facts{grid-template-columns:1fr;row-gap:0;padding:6px 18px}
 .lt-page .lt-facts li{grid-column:auto;border-left:0;border-top:1px solid var(--line);padding:12px 0}
 .lt-page .lt-facts li:first-child{border-top:0}
 .lt-page .lt-facts li br{display:none}
}

/* 1 HERO */
.lt-hero{padding-top:24px;background:#fff}
.lt-hero>.lt-wrap{position:static}
.lt-hero__text{position:relative;z-index:1}
.lt-hero__grid{display:grid;grid-template-columns:minmax(0,54%) minmax(0,1fr);align-items:center;min-height:clamp(420px,36cqi,540px)}
.lt-hero__text{padding:24px 0}
.lt-hero h1{font-size:clamp(32px,4.9cqi,60px)!important;line-height:1.05!important;margin:0 0 18px!important}
.lt-hero h1 .lt-m{display:block}
.lt-hero__tag{font-size:clamp(19px,2cqi,24px);color:var(--n);line-height:1.35;margin:0!important}
.lt-hero__desc{font-size:17px;margin:18px 0 26px!important;max-width:520px}
.lt-hero__media{position:absolute;top:0;bottom:0;right:0;width:52%;z-index:0}
.lt-hero__media .lt-img{border-radius:0;height:100%;aspect-ratio:auto!important}
.lt-hero__media::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#fff 0%,rgba(255,255,255,.55) 14%,rgba(255,255,255,0) 32%);pointer-events:none}
.lt-facts{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));background:#fff;border-radius:12px;box-shadow:0 14px 40px -18px rgba(20,33,61,.35);border:1px solid var(--line);padding:24px 12px;position:relative;z-index:2;margin:28px 0 0}
.lt-facts li{display:flex;align-items:center;gap:14px;padding:8px 20px;border-left:1px solid var(--line);font-weight:600;color:var(--n);font-size:15px;line-height:1.3}
.lt-facts li:first-child{border-left:0}
.lt-facts .lt-ic{width:42px;height:42px}.lt-facts .lt-ic svg{width:21px;height:21px}

/* 2 ABOUT */
.lt-about__top{display:grid;grid-template-columns:minmax(0,1.45fr) minmax(0,1fr);gap:36px;align-items:start;margin-bottom:28px}
.lt-about__def p{font-size:16.5px}
.lt-known{border:1.5px solid color-mix(in srgb,var(--m) 35%,#fff);border-radius:16px;padding:22px;background:rgba(255,255,255,.65)}
.lt-known h3{text-align:center;font-size:20px;margin-bottom:14px}
.lt-chips{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.lt-chip{--c:var(--m);display:flex;align-items:center;gap:10px;background:#fff;border:1px solid var(--line);border-radius:10px;padding:10px 12px;font-weight:600;font-size:14.5px;color:var(--c);line-height:1.25}
.lt-chip:last-child{grid-column:1/-1;justify-content:center}
.lt-chip .lt-ic{width:34px;height:34px}.lt-chip .lt-ic svg{width:18px;height:18px}
.lt-about__card .lt-card__top{display:flex;align-items:center;gap:12px;margin-bottom:14px}
.lt-about__card h3{color:var(--m);margin:0}

/* 3 FRAMEWORK */
.lt-fw__top{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:32px;align-items:center;margin-bottom:28px}
.lt-ring{width:100%;max-width:470px;margin:0 auto;height:auto}
.lt-ring .seg{transition:transform .25s ease;transform-origin:210px 210px}
.lt-ring .seg:hover{transform:scale(1.03)}
.lt-steps{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:16px;counter-reset:none}
.lt-step{--c:var(--m);background:#fff;border:1px solid var(--line);border-top:4px solid var(--c);border-radius:10px;padding:18px 16px}
.lt-step__n{display:flex;align-items:center;gap:10px;margin-bottom:10px}
.lt-step__n b{font-family:'Source Serif 4',Georgia,serif;font-size:28px;line-height:1;color:var(--c)}
.lt-step .lt-ic{width:38px;height:38px}.lt-step .lt-ic svg{width:19px;height:19px}
.lt-step h3{font-size:17px;margin-bottom:6px}
.lt-step p{font-size:14px;line-height:1.5}

/* 4 AGENDA */
.lt-ag__top{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);gap:32px;align-items:center;margin-bottom:24px}
.lt-callout{display:flex;gap:16px;align-items:flex-start}
.lt-callout h3{font-size:20px;color:var(--m);margin-bottom:4px}
.lt-durs{display:grid;grid-template-columns:150px repeat(5,minmax(0,1fr));gap:14px;align-items:stretch;margin-bottom:28px}
.lt-tag{display:flex;align-items:center;background:linear-gradient(135deg,var(--m),var(--m2));color:#fff;font-weight:700;font-size:13px;letter-spacing:.12em;text-transform:uppercase;line-height:1.35;padding:14px 28px 14px 18px;clip-path:polygon(0 0,calc(100% - 16px) 0,100% 50%,calc(100% - 16px) 100%,0 100%);border-radius:6px 0 0 6px}
.lt-dur{--c:var(--m);background:#fff;border:1px solid var(--line);border-radius:10px;padding:16px 14px;position:relative}
.lt-dur__top{display:flex;align-items:center;gap:10px;margin-bottom:8px}
.lt-dur__top svg{width:36px;height:36px;color:var(--c);flex:none}
.lt-dur__min{font-family:'Source Serif 4',Georgia,serif;font-weight:700;font-size:30px;line-height:1;color:var(--n)}
.lt-dur__min small{display:block;font-family:'Inter',sans-serif;font-weight:500;font-size:13px;color:var(--mut);margin-top:2px}
.lt-dur h3{font-size:16px;color:var(--c);margin-bottom:4px}
.lt-dur p{font-size:13.5px;line-height:1.45}
.lt-dur--pop{border:2px solid var(--g);box-shadow:0 10px 26px -14px rgba(201,150,43,.7)}
.lt-pop{position:absolute;top:-11px;right:12px;background:var(--g);color:#fff;font-size:11px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;padding:3px 10px;border-radius:20px}
.lt-flowtag{display:inline-block;background:linear-gradient(135deg,var(--m),var(--m2));color:#fff;font-weight:700;font-size:13px;letter-spacing:.14em;text-transform:uppercase;padding:9px 40px 9px 18px;clip-path:polygon(0 0,100% 0,calc(100% - 18px) 100%,0 100%);margin-bottom:14px}
.lt-flow{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:4px}
.lt-flow li{--c:var(--m);display:flex;flex-direction:column}
.lt-chev{display:flex;align-items:center;gap:10px;background:var(--c);color:#fff;padding:12px 26px 12px 30px;min-height:66px;clip-path:polygon(0 0,calc(100% - 20px) 0,100% 50%,calc(100% - 20px) 100%,0 100%,20px 50%)}
.lt-flow li:first-child .lt-chev{clip-path:polygon(0 0,calc(100% - 20px) 0,100% 50%,calc(100% - 20px) 100%,0 100%);padding-left:16px;border-radius:6px 0 0 6px}
.lt-chev .lt-ic{background:#fff;color:var(--c);width:40px;height:40px}.lt-chev .lt-ic svg{width:20px;height:20px}
.lt-chev h3{color:#fff!important;font-size:18px}
.lt-flow p{background:#fff;border:1px solid var(--line);border-top:0;border-radius:0 0 8px 8px;padding:14px 16px;font-size:14px;line-height:1.5;margin:0 6px 0 0;flex:1}

/* 5 AUDIENCE */
.lt-aud{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,2fr);gap:32px;align-items:center}
.lt-aud__grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.lt-aud__card{display:flex;flex-direction:column;gap:10px}
.lt-aud__card h3{color:var(--c);font-size:19px;margin:0}
.lt-aud__card p{font-size:14.5px}
.lt-msg{background:linear-gradient(150deg,var(--m) 0%,var(--m2) 100%);color:#fff;border-radius:12px;padding:22px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:12px}
.lt-msg .lt-ic{background:rgba(255,255,255,.14)}
.lt-msg p{font-family:'Source Serif 4',Georgia,serif;font-weight:700;font-size:21px;line-height:1.25;color:#fff;margin:0}
.lt-msg span.lt-rule{margin-top:0}

/* 6 WORKPLACE */
.lt-wp{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:28px;align-items:stretch}
.lt-wp__photo{position:relative;min-height:360px}
.lt-wp__photo .lt-img{position:absolute;inset:0;height:100%;aspect-ratio:auto!important}
.lt-wp__photo::before{content:"";position:absolute;left:-12px;bottom:-12px;width:55%;height:55%;border-left:4px solid var(--m);border-bottom:4px solid var(--m);border-radius:0 0 0 14px}
.lt-wp__cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;align-content:center}
.lt-sit{display:flex;gap:14px;align-items:flex-start}
.lt-sit h3{font-size:18px;color:var(--c);margin-bottom:4px}
.lt-sit p{font-size:14.5px;line-height:1.5}

/* 7 DELIVERY */
.lt-del__top{display:grid;grid-template-columns:minmax(0,.85fr) minmax(0,1.15fr);gap:32px;align-items:center}
.lt-del__photo .lt-img{border-radius:0;clip-path:polygon(7% 0,100% 0,93% 100%,0 100%)}
.lt-modes{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;margin-top:-6px;position:relative;z-index:2}
.lt-mode{text-align:center;padding-top:44px;margin-top:34px}
.lt-mode .lt-ic{position:absolute;top:-34px;left:50%;transform:translateX(-50%);box-shadow:0 0 0 6px #fff}
.lt-mode h3{font-size:24px;margin-bottom:8px}
.lt-mode>p{font-size:15px}
.lt-mode .lt-ticks{display:inline-block;text-align:left;margin-top:8px}
.lt-strip{display:flex;flex-wrap:wrap;justify-content:center;gap:12px 40px;background:linear-gradient(135deg,var(--m),var(--m2));color:#fff;border-radius:10px;padding:16px 24px;margin-top:24px;font-weight:600}
.lt-strip span{display:flex;align-items:center;gap:10px}
.lt-strip svg{width:22px;height:22px;color:#F2D18A}

/* 8 CUSTOMISE */
.lt-cu__top{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);gap:32px;align-items:center;margin-bottom:24px}
.lt-cu__note{display:flex;gap:16px;align-items:center;font-size:16px;color:var(--n)}
.lt-cu__note svg{width:54px;height:54px;color:var(--m);flex:none}
.lt-opts{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));background:#fff;border:1px solid var(--line);border-radius:12px;position:relative;padding:8px 0}
.lt-opts::before{content:"";position:absolute;left:-1px;top:-1px;width:44px;height:44px;border-left:4px solid var(--m);border-top:4px solid var(--m);border-top-left-radius:12px}
.lt-opts::after{content:"";position:absolute;right:-1px;bottom:-1px;width:44px;height:44px;border-right:4px solid var(--m);border-bottom:4px solid var(--m);border-bottom-right-radius:12px}
.lt-opt{--c:var(--m);padding:20px 18px;border-left:1px solid var(--line);text-align:center;transition:transform .22s,box-shadow .22s;border-radius:10px}
.lt-opt:first-child{border-left:0}
.lt-opt>svg{width:44px;height:44px;color:var(--c);margin:0 auto 10px}
.lt-opt h3{font-size:18px;line-height:1.2;min-height:2.4em;display:flex;align-items:center;justify-content:center;margin-bottom:12px}
.lt-slider{position:relative;height:8px;border-radius:8px;background:#E6E8EF;margin:16px 6px 8px}
.lt-slider i{position:absolute;left:0;top:0;bottom:0;border-radius:8px;background:var(--c)}
.lt-slider b{position:absolute;top:50%;width:20px;height:20px;margin:-10px 0 0 -10px;border-radius:50%;background:#fff;border:3px solid var(--c);box-shadow:0 2px 6px rgba(0,0,0,.15)}
.lt-ends{display:flex;justify-content:space-between;gap:8px;font-size:12px;color:var(--mut);line-height:1.3;margin-bottom:12px}
.lt-ends span:last-child{text-align:right}
.lt-opt p{font-size:14px;line-height:1.5;text-align:left}

/* 9 LOCATIONS */
.lt-loc{display:grid;grid-template-columns:minmax(0,.85fr) minmax(0,1.15fr) minmax(0,1.1fr);gap:28px;align-items:center}
.lt-map{width:100%;height:auto;max-width:500px;margin:0 auto;display:block;overflow:visible}
.lt-map text{font-family:'Inter',Arial,sans-serif;font-size:15px;font-weight:600;fill:#14213D;paint-order:stroke;stroke:#fff;stroke-width:3.5px;stroke-linejoin:round}
.lt-map .lt-map__sm{font-size:13.5px}
.lt-map .lt-map__inset-title{font-size:13px;font-weight:700;fill:#7B1E3A;letter-spacing:.12em}
.lt-map .lt-map__sea{font-size:13px;font-style:italic;font-weight:500;fill:#7D8BA8;stroke:none}
.lt-map .lt-map__caps{font-style:normal;letter-spacing:.2em;font-size:11px}
.lt-regions{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.lt-region{padding:14px 16px}
.lt-region:last-child{grid-column:1/-1}
.lt-region h3{display:flex;align-items:center;gap:8px;font-size:17px;color:var(--c);margin-bottom:8px}
.lt-region h3 svg{width:26px;height:26px;flex:none}
.lt-region .lt-bul li{font-size:14px;margin-bottom:3px}
.lt-region:last-child .lt-bul{columns:2}

/* 10 RELATED */
.lt-rel{display:block;color:inherit;overflow:hidden;padding:24px 22px 22px;min-height:190px}
.lt-rel::after{content:"";position:absolute;right:0;bottom:0;width:46px;height:46px;background:var(--m);clip-path:polygon(100% 0,100% 100%,0 100%)}
.lt-rel__top{display:flex;align-items:center;gap:12px;margin-bottom:10px;position:relative;z-index:1}
.lt-rel__top svg{width:34px;height:34px;color:var(--m);flex:none}
.lt-rel h3{font-size:21px;margin:0}
.lt-rel p{position:relative;z-index:1;max-width:80%}
.lt-rel__more{display:inline-flex;align-items:center;gap:6px;font-weight:600;color:var(--m);font-size:15px;margin-top:6px;position:relative;z-index:1}
.lt-rel__more svg{width:16px;height:16px;transition:transform .2s}
.lt-rel:hover .lt-rel__more svg{transform:translateX(3px)}
.lt-rel__ghost{position:absolute;right:14px;bottom:26px;width:96px;height:96px;color:var(--m);opacity:.08;transition:opacity .35s ease,transform .35s cubic-bezier(.2,.7,.2,1)}
.lt-rel:hover .lt-rel__ghost{opacity:.13;transform:translateY(-2px)}
.lt-rel__ghost svg{width:100%;height:100%}

/* 11 CTA */
.lt-cta{background:#F3F4F9;color:var(--ink);display:flex;align-items:center}
.lt-cta__grid{display:grid;grid-template-columns:minmax(0,58%) minmax(0,1fr);align-items:center;gap:0;width:100%}
.lt-cta__text{padding:48px 32px 48px max(24px,calc((100cqi - 1200px)/2 + 24px));position:relative;z-index:2}
.lt-cta .lt-eyebrow{color:var(--n)!important}
.lt-cta h2{color:var(--n)!important;font-size:clamp(28px,3.6cqi,44px)!important;margin:0 0 12px!important}
.lt-cta h2 .lt-gold{color:var(--m)}
.lt-cta p{color:var(--ink);font-size:17px;max-width:560px;margin-bottom:24px!important}
/* photo fills the band's full height, edge to edge, and fades seamlessly into the maroon */
.lt-cta__photo{position:absolute;inset:0;z-index:0}
.lt-cta__photo{overflow:hidden}
.lt-cta__photo .lt-img{border-radius:0;background:none;height:100%;aspect-ratio:auto!important}
/* the whole photo is blurred evenly (scaled slightly so the blurred edges never show) */
.lt-cta__photo img{filter:blur(3px);transform:scale(1.04)}
/* CTA text and transparent button: soft light shadow keeps them readable on the photo */
.lt-cta .lt-eyebrow,.lt-cta h2,.lt-cta p{text-shadow:0 0 16px rgba(255,255,255,.9),0 0 4px rgba(255,255,255,.8)}
.lt-page .lt-cta .lt-btn--outline{background:rgba(255,255,255,.55);-webkit-backdrop-filter:blur(10px) saturate(140%);backdrop-filter:blur(10px) saturate(140%);border:1.5px solid rgba(123,30,58,.65);color:var(--m);box-shadow:0 6px 18px -8px rgba(20,33,61,.45),inset 0 1px 0 rgba(255,255,255,.6)}
.lt-page .lt-cta .lt-btn--outline:hover{background:rgba(255,255,255,.75);border-color:var(--m);color:var(--m2)}

/* 12 FAQ */
.lt-faqs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;align-items:start}
.lt-faqcol{display:grid;gap:14px}
.lt-faq{background:#fff;border:1px solid var(--line);border-radius:10px;transition:box-shadow .2s,border-color .2s}
.lt-faq[open]{border-color:color-mix(in srgb,var(--m) 35%,#fff);box-shadow:0 12px 28px -18px rgba(123,30,58,.55)}
.lt-faq summary{display:flex;align-items:center;gap:14px;padding:16px 18px;cursor:pointer;list-style:none}
.lt-faq summary::-webkit-details-marker{display:none}
.lt-faq summary::marker{content:""}
.lt-faq__n{width:36px;height:36px;border-radius:50%;border:2px solid var(--m);color:var(--m);display:inline-flex;align-items:center;justify-content:center;font-weight:700;font-size:13px;flex:none;transition:background .2s,color .2s}
.lt-faq[open] .lt-faq__n{background:var(--m);color:#fff}
.lt-faq__q{font-family:'Source Serif 4',Georgia,serif;font-weight:700;font-size:17.5px;color:var(--n);line-height:1.3;flex:1}
.lt-faq[open] .lt-faq__q{color:var(--m)}
.lt-faq summary svg{width:20px;height:20px;color:var(--m);flex:none;transition:transform .25s}
.lt-faq[open] summary svg{transform:rotate(180deg)}
.lt-faq__a{padding:0 18px 18px 68px;font-size:15px}

/* 13 CONTACT */
.lt-promises{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));background:#fff;border:1px solid var(--line);border-radius:12px;box-shadow:0 14px 34px -22px rgba(20,33,61,.4);padding:18px 6px;margin-bottom:24px}
.lt-promise{--c:var(--m);display:flex;gap:16px;align-items:center;padding:6px 22px;border-left:1px solid var(--line)}
.lt-promise:first-child{border-left:0}
.lt-promise>svg{width:50px;height:50px;color:var(--c);flex:none}
.lt-promise h3{font-size:20px;margin-bottom:2px}
.lt-promise p{font-size:14.5px;line-height:1.45}
.lt-ct{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:24px;align-items:stretch}
.lt-ct__side{background:linear-gradient(170deg,#EEF0F8 0%,#F7EEF1 100%);border-radius:14px;padding:30px 28px;border:1px solid var(--line);position:relative;overflow:hidden}
.lt-ct__side>h3{font-size:clamp(26px,2.8cqi,34px);line-height:1.12}
.lt-ct__side .lt-rule{margin:16px 0 20px}
.lt-ct__side h4{font-size:19px;margin:22px 0 12px}
.lt-help li,.lt-direct li{display:flex;gap:14px;align-items:flex-start;margin-bottom:14px}
.lt-help li>div>strong,.lt-direct li>div>strong{display:block;color:var(--n);font-size:15.5px}
.lt-help li>div>span,.lt-direct li>div>span{font-size:14.5px;color:var(--ink)}
.lt-direct a{color:var(--m);font-weight:600;font-size:16px}
.lt-direct a:hover{color:var(--m2)}
.lt-form{background:#fff;border:1px solid var(--line);border-radius:14px;padding:30px 30px 26px;box-shadow:0 18px 40px -26px rgba(20,33,61,.45)}
.lt-form__title{border-left:4px solid var(--m);padding-left:16px;margin-bottom:22px}
.lt-form__title .lt-eyebrow{margin-bottom:6px!important}
.lt-form__title .lt-eyebrow::before{display:none}
.lt-form__title h3{font-size:clamp(24px,2.6cqi,32px);color:var(--m)}
.lt-form__title p{margin:6px 0 0;font-size:15.5px}
.lt-privacy{font-size:13px;color:var(--mut);margin:14px 0 0!important}
.lt-privacy a{color:var(--m);text-decoration:underline!important}
/* Forminator (form 90291), structure from rules/reference/seychelles-form.css, Qatar palette */
.lt-page .lt-form .forminator-ui.forminator-custom-form{margin:0!important;padding:0!important;background:none!important;border:0!important}
.lt-page .lt-form .forminator-ui .forminator-row{margin:0 -7px 14px!important}
.lt-page .lt-form .forminator-ui .forminator-col{padding:0 7px!important}
.lt-page .lt-form .forminator-ui .forminator-row-last{margin-bottom:0!important}
.lt-page .lt-form .forminator-ui .forminator-label{display:block!important;font-size:13.5px!important;font-weight:700!important;color:var(--n)!important;margin:0 0 6px!important;line-height:1.3!important;font-family:'Inter',sans-serif!important}
.lt-page .lt-form .forminator-ui .forminator-required{color:var(--m)!important}
.lt-page .lt-form .forminator-ui input.forminator-input,.lt-page .lt-form .forminator-ui textarea.forminator-textarea{width:100%!important;height:46px!important;border:1px solid #D7DAE4!important;border-radius:6px!important;background:#fff!important;padding:0 14px!important;font-size:15px!important;color:var(--n)!important;font-family:'Inter',sans-serif!important;box-shadow:none!important;transition:border-color .2s,box-shadow .2s}
.lt-page .lt-form .forminator-ui textarea.forminator-textarea{height:auto!important;min-height:140px!important;padding:12px 14px!important;resize:vertical}
.lt-page .lt-form .forminator-ui input.forminator-input:focus,.lt-page .lt-form .forminator-ui textarea.forminator-textarea:focus{border-color:var(--m)!important;box-shadow:0 0 0 3px rgba(123,30,58,.14)!important;outline:0!important}
.lt-page .lt-form .forminator-ui .iti{display:block!important;width:100%!important}
.lt-page .lt-form .forminator-ui .iti input[type=text],.lt-page .lt-form .forminator-ui .iti input[type=tel]{padding-left:92px!important}
.lt-page .lt-form .forminator-ui .forminator-description{margin-top:4px!important;font-size:12.5px!important;color:var(--mut)!important}
.lt-page .lt-form .forminator-ui .forminator-field-textarea .forminator-description{display:none!important}
.lt-page .lt-form .forminator-ui .forminator-error-message{margin-top:4px!important;padding:0!important;background:none!important;font-size:12.5px!important;color:#B4233F!important}
.lt-page .lt-form .forminator-ui .forminator-has_error .forminator-input,.lt-page .lt-form .forminator-ui .forminator-has_error textarea,.lt-page .lt-form .forminator-ui .forminator-has_error .select2-selection{border-color:#B4233F!important}
.lt-page .lt-form .forminator-ui .forminator-response-message{margin:0 0 14px!important;border-radius:8px!important;font-size:14px!important}
.lt-page .lt-form .forminator-ui .select2-container{width:100%!important}
.lt-page .lt-form .forminator-ui .select2-selection{height:46px!important;border:1px solid #D7DAE4!important;border-radius:6px!important;background:#fff!important;display:flex!important;align-items:center}
.lt-page .lt-form .forminator-ui .select2-selection__rendered{padding:0 14px!important;font-size:15px!important;color:var(--n)!important;line-height:44px!important}
.lt-page .lt-form .forminator-ui .forminator-checkbox__label,.lt-page .lt-form .forminator-ui .forminator-checkbox__label p{font-size:14px!important;color:var(--ink)!important;line-height:1.45!important;margin:0!important}
.lt-page .lt-form .forminator-ui .forminator-checkbox__label{margin:0 0 0 10px!important}
.lt-page .lt-form .forminator-ui .forminator-checkbox-box{border-color:var(--m)!important}
.lt-page .lt-form .forminator-ui .forminator-button-submit,.lt-page .lt-form .forminator-ui .forminator-button-submit:focus{display:flex!important;align-items:center;justify-content:center;width:100%!important;height:50px!important;margin:6px 0 0!important;background:var(--m)!important;color:#fff!important;border:0!important;border-radius:6px!important;padding:0 16px!important;font-size:16px!important;font-weight:700!important;font-family:'Inter',sans-serif!important;box-shadow:none!important;cursor:pointer;transition:background .2s}
.lt-page .lt-form .forminator-ui .forminator-button-submit:hover{background:var(--m2)!important}
.lt-page .lt-form .forminator-ui .forminator-button-submit::after{content:"\2192";margin-left:10px;font-size:18px}
.lt-page .lt-form .forminator-module-edit-link{display:none!important}
.lt-page .lt-form .forminator-g-recaptcha iframe{width:304px!important;max-width:none!important}
@container lt (max-width:420px){.lt-page .lt-form .forminator-g-recaptcha{transform:scale(.84);transform-origin:0 0;width:256px!important;height:66px!important;overflow:visible!important;margin-bottom:0}}

/* FOOTER */
.lt-footer{background:#fff;border-top:1px solid var(--line);padding:24px 0}
.lt-fgrid{display:grid;grid-template-columns:1.25fr 1fr 1.1fr 1.15fr}
.lt-fcol{padding:20px 28px;border-left:1px solid var(--line)}
.lt-fcol:first-child{border-left:0;padding-left:0}
.lt-fcol h3{font-family:'Inter',sans-serif!important;font-size:18px;letter-spacing:0;margin-bottom:16px}
.lt-fcol p,.lt-fcol li{font-size:15px;color:#5D6475;line-height:1.6}
.lt-fcol li{margin-bottom:8px}
.lt-fcol a{color:#5D6475}
.lt-fcol a:hover{color:var(--m)}
.lt-logo{display:flex;align-items:center;gap:12px;margin-bottom:16px}
.lt-logo img{width:54px;height:54px;object-fit:contain}
.lt-logo b{display:block;font-family:'Source Serif 4',Georgia,serif;font-size:24px;letter-spacing:.04em;color:var(--n);line-height:1}
.lt-logo span{display:block;font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:var(--m);font-weight:600;margin-top:4px}
.lt-social{display:flex;gap:10px;margin-top:10px}
.lt-social a{width:40px;height:40px;border-radius:8px;background:var(--m);color:#fff;display:inline-flex;align-items:center;justify-content:center}
.lt-social a:hover{background:var(--m2);color:#fff}
.lt-social svg{width:19px;height:19px}
.lt-fcol .lt-more{color:var(--m);font-weight:700}
.lt-fcontact li{display:flex;gap:12px;align-items:flex-start}
.lt-fcontact svg{width:20px;height:20px;color:var(--m);flex:none;margin-top:3px}
/* footer © bar: the home page's details (user, 2026-12-15) */
.lt-footer .lt-fbar{margin:20px 0 -8px;padding:16px 24px 0;border-top:1px solid var(--line);font-size:14px;color:#5D6475;text-align:center;line-height:1.9}
.lt-footer .lt-fbar>*{display:inline-block}
.lt-footer .lt-fbar>*+*::before{content:"|";margin:0 10px;color:#C9CCD3}
.lt-footer .lt-fbar a{color:inherit;text-decoration:none}
.lt-footer .lt-fbar a:hover{color:var(--m);text-decoration:underline}

/* RESPONSIVE */
@container lt (max-width:1100px){
 .lt-steps{grid-template-columns:repeat(3,minmax(0,1fr))}
 .lt-durs{grid-template-columns:repeat(3,minmax(0,1fr))}
 .lt-tag{grid-column:1/-1;clip-path:none;border-radius:6px;justify-content:center}
 .lt-flow{grid-template-columns:repeat(3,minmax(0,1fr));row-gap:14px}
 .lt-loc{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
 .lt-loc>.lt-head{grid-column:1/-1;margin-bottom:0}
 .lt-opts{grid-template-columns:repeat(3,minmax(0,1fr))}
 .lt-opt:nth-child(4){border-left:0}
 .lt-aud{grid-template-columns:1fr}
}
@container lt (max-width:900px){
 .lt-hero__grid{grid-template-columns:1fr;min-height:0}
 .lt-hero__media{position:relative;width:100%;margin-top:4px;top:auto;bottom:auto}
 .lt-hero__media::after{display:none}
 .lt-hero{min-height:0}
 .lt-hero__media .lt-img{border-radius:12px;height:auto;aspect-ratio:4/3!important}
 .lt-facts{grid-template-columns:repeat(3,minmax(0,1fr));row-gap:20px;margin-top:28px}
 .lt-facts li:nth-child(4){border-left:0}
 .lt-about__top,.lt-fw__top,.lt-ag__top,.lt-del__top,.lt-cu__top{grid-template-columns:1fr;gap:20px}
 .lt-g3{grid-template-columns:repeat(2,minmax(0,1fr))}
 .lt-g3>:last-child:nth-child(odd){grid-column:1/-1}
 .lt-wp{grid-template-columns:1fr}
 .lt-wp__photo{max-width:520px;min-height:0}
 .lt-wp__photo .lt-img{position:relative;inset:auto;height:auto;aspect-ratio:4/5!important}
 .lt-modes{grid-template-columns:1fr;max-width:560px;margin-left:auto;margin-right:auto}
 .lt-cta__grid{grid-template-columns:1fr}
 .lt-cta__text{padding:36px 24px}
 .lt-cta{display:block}
 .lt-faqs{grid-template-columns:1fr}
 .lt-promises{grid-template-columns:1fr;padding:6px 18px}
 .lt-promise{border-left:0;border-top:1px solid var(--line);padding:16px 4px}
 .lt-promise:first-child{border-top:0}
 .lt-ct{grid-template-columns:minmax(0,1fr)}
 .lt-fgrid{grid-template-columns:repeat(2,minmax(0,1fr))}
 .lt-fcol:nth-child(3){border-left:0;padding-left:0}
 .lt-fcol:nth-child(n+3){border-top:1px solid var(--line)}
}
@container lt (max-width:640px){
 .lt-wrap{padding:0 18px}
 .lt-facts{grid-template-columns:repeat(2,minmax(0,1fr))}
 .lt-facts li{border-left:0;padding:6px 10px}
 .lt-facts li:last-child{grid-column:1/-1}
 .lt-btns{flex-wrap:wrap}
 .lt-btns .lt-btn{flex:1 1 100%}
 .lt-chips{grid-template-columns:1fr}
 /* mobile (user, 2026-11-19): the last "Commonly known as" chip and the delivery strip items sit left, not centred */
 .lt-chip:last-child{justify-content:flex-start;text-align:left}
 .lt-strip{flex-direction:column;align-items:flex-start;justify-content:flex-start;text-align:left;gap:12px}
 .lt-g2,.lt-g3,.lt-steps,.lt-durs,.lt-flow,.lt-aud__grid,.lt-wp__cards,.lt-opts,.lt-loc,.lt-regions{grid-template-columns:1fr}
 .lt-g3>:last-child:nth-child(odd){grid-column:auto}
 .lt-opt{border-left:0;border-top:1px solid var(--line)}
 .lt-opt:first-child{border-top:0}
 .lt-chev,.lt-flow li:first-child .lt-chev{clip-path:none;border-radius:8px 8px 0 0;padding-left:16px}
 .lt-flow p{margin:0}
 .lt-band{flex-direction:column;align-items:flex-start;padding:20px}
 .lt-band .lt-btn{width:100%;white-space:normal}
 .lt-btn{white-space:normal;text-align:center}
 .lt-faq__a{padding-left:18px}
 .lt-region:last-child .lt-bul{columns:1}
 .lt-map{width:calc(100% + 36px);max-width:none;margin:0 -18px}
 .lt-fgrid{grid-template-columns:1fr}
 .lt-fcol{border-left:0!important;padding:18px 0!important;border-top:1px solid var(--line)}
 .lt-fcol:first-child{border-top:0}
 .lt-form{padding:22px 18px}
 .lt-ct__side{padding:24px 20px}
 .lt-rel p{max-width:100%}
}
@media (prefers-reduced-motion:reduce){.lt-page *{transition:none!important;scroll-behavior:auto!important}}
"""
CSS = kb.with_vars(CSS, D["VARS"])   # palette: DESIGN.md → Build values

# ---------------------------------------------------------------- sections
H = []

# 1 HERO
facts = [("clock", "30–120<br>minutes"), ("hybrid", "Onsite / Virtual<br>/ Hybrid"), ("users", "All employee<br>levels"),
         ("gear", "Fully<br>customisable"), ("pin", "Delivered<br>across Qatar")]
H.append(f'''<section id="lt-hero" class="lt-section lt-hero lt-corner-br">
<div class="lt-wrap"><div class="lt-hero__grid"><div class="lt-hero__text">
<p class="lt-eyebrow">Lunch Talk</p>
<h1><span class="lt-m">10 Ways to Overcome a Fear of Networking</span> Lunch Talk in Qatar</h1>
<p class="lt-hero__tag">Feel prepared. Start conversations.<br>Build real connections.</p>
<span class="lt-rule" aria-hidden="true"></span>
<p class="lt-hero__desc">A practical corporate lunch talk that helps teams in Qatar replace networking nerves with confident, genuine conversations.</p>
<div class="lt-btns"><a class="lt-btn lt-btn--solid" href="#lt-contact">Request This Lunch Talk {I("arrow")}</a>{ext(HUB, "Browse Lunch Talk Topics", "lt-btn lt-btn--outline")}</div>
</div><div class="lt-hero__media">{img("IMG-01", "1/1", "2026/11/fear-of-networking-lunch-talk-qatar-hero.webp", 90296, 1600, 1600, hero=True, pos="50% 62%", alt="Qatari and international professionals chatting confidently over a business lunch in a Doha office overlooking West Bay")}</div></div>
<ul class="lt-facts">{"".join(f'<li class="c-{ROT[i]}"><span class="lt-ic lt-ic--soft">{I(ic)}</span><span>{t.replace("<br>", " <br>")}</span></li>' for i,(ic,t) in enumerate(facts))}</ul>
</div></section>''')

# 2 ABOUT
known = [("network","Networking Confidence"),("handshake","Professional Networking Skills"),("lotus","Overcoming Networking Anxiety"),
         ("heart","Business Relationship Building"),("chats","Confident Small Talk")]
cards2 = [("bulb","m","Why it matters",["Builds a stronger professional network","Opens doors to clients, partners and opportunities","Strengthens your visibility and reputation","Makes events and business lunches productive"]),
          ("target","b","Problems it addresses",["Nerves before events and introductions","Not knowing how to start or end a conversation","Awkward silences and self-doubt","Contacts that go cold after the first meeting"]),
          ("trophy","g","Participants leave able to",["Introduce themselves with a clear personal pitch","Start and sustain natural conversations","Read and use body language with confidence","Follow up and turn contacts into relationships"])]
H.append(f'''<section id="lt-about" class="lt-section lt-tint">
<div class="lt-wrap">
<div class="lt-about__top"><div class="lt-about__def">{head("About this lunch talk", 'What overcoming a fear of networking <span class="lt-m">really means at work</span>', rule=False)}
<p>A fear of networking is the nervousness many professionals feel about meeting new people, starting conversations and presenting themselves, whether at a conference, a client lunch or a company event. This lunch talk turns that fear into practical, repeatable habits.</p>
<p>It matters in Qatar because business here is built on relationships. Lunches, events and introductions in Doha and beyond often open the door to partnerships, careers and new clients, so confident networking is an everyday work skill.</p></div>
<div class="lt-known"><h3>Commonly known as</h3><div class="lt-chips">{"".join(f'<span class="lt-chip c-{ROT[i]}"><span class="lt-ic lt-ic--soft">{I(ic)}</span>{t}</span>' for i,(ic,t) in enumerate(known))}</div></div></div>
<div class="lt-grid lt-g3">{"".join(f'<div class="lt-card lt-bracket lt-hover lt-about__card c-{c}"><div class="lt-card__top"><span class="lt-ic lt-ic--soft">{I(ic)}</span><h3>{t}</h3></div><ul class="lt-bul">{"".join(f"<li>{x}</li>" for x in pts)}</ul></div>' for ic,c,t,pts in cards2)}</div>
</div></section>''')

# 3 FRAMEWORK
steps = [("network","Understand the Power of Networking","See how building connections fuels personal and professional growth, and shift from fear to enthusiasm."),
 ("lotus","Overcome Anxiety through Mindfulness","Use simple mindfulness techniques to calm nerves and stay present during networking lunches."),
 ("alert","Identify Common Networking Challenges","Name the usual fears and obstacles of networking, and learn practical ways past each one."),
 ("mic","Develop a Personal Elevator Pitch","Craft a clear, concise introduction that shows your skills and leaves a lasting impression."),
 ("chats","Cultivate Conversation Skills","Start and sustain meaningful conversations so you feel at ease in any social setting."),
 ("eye","Master Non-Verbal Communication","Use body language and facial expressions that convey confidence and approachability."),
 ("globe","Navigate Cultural Nuances","Respect Qatar's etiquette, gestures and communication styles for a culturally sensitive approach."),
 ("heart","Foster Genuine Connections","Build authentic relationships that go beyond immediate, transactional professional gains."),
 ("phone","Utilise Technology for Networking","Use digital tools and platforms to extend your network and keep connections alive."),
 ("plan","Create an Actionable Networking Plan","Turn what you learned into a personal plan for future networking opportunities in Qatar.")]

def ring():
    cx = cy = 210; R, r = 200, 114; out = []
    def pt(rad, a): return (cx + rad*math.cos(math.radians(a)), cy + rad*math.sin(math.radians(a)))
    for i,(ic,t,_) in enumerate(steps):
        mid = -90 + i*36; a0, a1 = mid-17.2, mid+17.2
        (x0,y0),(x1,y1),(x2,y2),(x3,y3) = pt(R,a0),pt(R,a1),pt(r,a1),pt(r,a0)
        col = COL[ROT[i % 5]]
        ix, iy = pt(170, mid); nx, ny = pt(132, mid)
        out.append(f'<g class="seg"><title>{i+1}. {t}</title><path d="M{x0:.1f} {y0:.1f}A{R} {R} 0 0 1 {x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}A{r} {r} 0 0 0 {x3:.1f} {y3:.1f}Z" fill="{col}"/>'
                   f'<svg x="{ix-15:.1f}" y="{iy-15:.1f}" width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">{P[ic]}</svg>'
                   f'<text x="{nx:.1f}" y="{ny+5:.1f}" text-anchor="middle" font-family="Source Serif 4,Georgia,serif" font-weight="700" font-size="16" fill="#fff">{i+1:02d}</text></g>')
    words = ["Prepare","Connect","Converse","Follow up","Grow"]
    txt = "".join(f'<text x="{cx}" y="{cy-44+i*24}" text-anchor="middle" font-family="Source Serif 4,Georgia,serif" font-weight="700" font-size="19" fill="#fff">{w}</text>' for i,w in enumerate(words))
    dots = "".join(f'<circle cx="{cx-52}" cy="{cy-50+i*24}" r="3" fill="#C9962B"/>' for i in range(5))
    return (f'<svg class="lt-ring" viewBox="0 0 420 420" role="img" aria-label="Ring diagram of the 10 ways to overcome a fear of networking">'
            f'<defs><radialGradient id="ltRingC" cx="50%" cy="40%" r="65%"><stop offset="0" stop-color="#9A2A4D"/><stop offset="1" stop-color="#5A1229"/></radialGradient></defs>'
            f'{"".join(out)}<circle cx="{cx}" cy="{cy}" r="104" fill="url(#ltRingC)"/><circle cx="{cx}" cy="{cy}" r="96" fill="none" stroke="#C9962B" stroke-width="1" stroke-opacity=".6"/>{txt}</svg>')

H.append(f'''<section id="lt-framework" class="lt-section">
<div class="lt-wrap">
<div class="lt-fw__top">{head("Framework", '10 ways to <span class="lt-m">overcome a fear of networking</span>', "Ten practical steps that take you from networking nerves to confident, genuine connections, at lunch, at events and online. The steps build on each other: first understand what networking can do for you and what holds you back, then prepare a simple introduction, start easy conversations and read the room with confidence. Finally, use technology and a clear plan to turn new contacts into lasting professional relationships in Qatar.")}
{ring()}</div>
<ol class="lt-steps">{"".join(f'<li class="lt-step lt-hover c-{ROT[i%5]}"><div class="lt-step__n"><b>{i+1:02d}</b><span class="lt-ic">{I(ic)}</span></div><h3>{t}</h3><p>{d}</p></li>' for i,(ic,t,d) in enumerate(steps))}</ol>
</div></section>''')

# 4 AGENDA
durs = [("30","Awareness Boost","Why networking feels hard, plus three quick confidence wins. Suits busy teams."),
        ("45","Explore and Discuss","The 10 ways plus a short elevator-pitch exercise. Suits mixed teams."),
        ("60","Apply and Practise","Conversation starters and role-play in pairs. Suits most teams."),
        ("90","Deepen and Develop","Practice rounds, body-language feedback and follow-up plans. Suits client-facing teams."),
        ("120","Custom and Comprehensive","A tailored workshop ending in personal networking plans. Suits leaders and sales teams.")]
flow = [("book","Open","Set the scene, surface the fears people bring and create a safe space to share."),
        ("bulb","Understand","Learn the 10 ways and why small, prepared habits beat natural charisma."),
        ("gear","Practise","Try pitches, openers and body language in short, low-pressure pair exercises."),
        ("users","Discuss","Share real networking moments from work in Qatar and learn from each other."),
        ("target","Commit","Choose one networking action to take this month and plan the follow-up.")]
H.append(f'''<section id="lt-agenda" class="lt-section lt-tint lt-corner-tr">
<div class="lt-wrap">
<div class="lt-ag__top">{head("Flexible agenda. Practical learning.", 'A flexible lunch talk that <span class="lt-m">fits the working day</span>', "Choose 30, 45, 60, 90 or 120 minutes. Every option follows the same practical five-stage flow, so teams build real confidence whatever the time available.")}
<div class="lt-card lt-bracket lt-callout"><span class="lt-ic lt-ic--soft lt-ic--lg">{I("clock")}</span><div><h3>Flexible durations</h3><p>Available as 30, 45, 60, 90 or 120 minutes. All options follow the same proven structure and can be tailored to your goals.</p></div></div></div>
<div class="lt-durs"><div class="lt-tag">Choose your duration</div>{"".join(f'<div class="lt-dur lt-hover c-{ROT[i]}{" lt-dur--pop" if m=="60" else ""}">{"<span class=lt-pop>Most popular</span>" if m=="60" else ""}<div class="lt-dur__top">{I("clock")}<div class="lt-dur__min">{m}<small>minutes</small></div></div><h3>{n}</h3><p>{d}</p></div>' for i,(m,n,d) in enumerate(durs))}</div>
<div class="lt-flowtag">Five-stage practical learning flow</div>
<ol class="lt-flow">{"".join(f'<li class="c-{ROT[i]}"><div class="lt-chev"><span class="lt-ic">{I(ic)}</span><h3>{i+1}. {t}</h3></div><p>{d}</p></li>' for i,(ic,t,d) in enumerate(flow))}</ol>
</div></section>''')

# 5 AUDIENCE
aud = [("users","m","Team Members","Feel ready for events and introductions, and contribute with more confidence."),
       ("usertie","b","People Managers","Grow internal and external networks and model confident networking for the team."),
       ("chart","g","Sales &amp; Business Development","Open conversations naturally, build trust faster and follow up with purpose."),
       ("headset","t","Customer-Facing Staff","Build rapport quickly with clients and partners from many cultures."),
       ("seedling","p","New Joiners &amp; Emerging Leaders","Build the relationships that shape a career in Qatar, starting from day one.")]
def audcard(a): ic,c,t,d = a; return f'<div class="lt-card lt-hover lt-aud__card c-{c}"><span class="lt-ic">{I(ic)}</span><h3>{t}</h3><p>{d}</p></div>'
msg = f'<div class="lt-msg"><span class="lt-ic lt-ic--lg">{I("users")}</span><p>Confident connections create stronger careers</p><span class="lt-rule" aria-hidden="true"></span></div>'
H.append(f'''<section id="lt-audience" class="lt-section">
<div class="lt-wrap"><div class="lt-aud">
{head("Who should attend", 'Who gets the <span class="lt-m">most value</span> from this session?', "For anyone who meets new people for work, and anyone who would rather not. No networking experience is needed, and the low-pressure approach suits quieter people too.")}
<div class="lt-aud__grid">{audcard(aud[0])}{audcard(aud[1])}{audcard(aud[2])}{audcard(aud[3])}{msg}{audcard(aud[4])}</div>
</div></div></section>''')

# 6 WORKPLACE
sits = [("badge","m","Industry Events &amp; Conferences","Walk into a busy hall in Doha, introduce yourself and leave with real contacts."),
        ("cup","b","Business Lunches &amp; Receptions","Turn a shared meal into an easy, respectful conversation that builds trust."),
        ("briefcase","g","Client Meetings","Open warmly, find common ground and set up the next conversation."),
        ("megaphone","t","Internal Events &amp; Town Halls","Meet colleagues beyond your own team and become a familiar face."),
        ("swap","p","Cross-Team Collaboration","Reach out to people you don't know yet and get work moving faster."),
        ("send","m","Professional Follow-Ups","Follow up by email or LinkedIn so a first meeting becomes a relationship.")]
H.append(f'''<section id="lt-workplace" class="lt-section lt-tint">
<div class="lt-wrap">
{head("Workplace application", 'Where networking confidence <span class="lt-m">changes the working day</span>', "The skills apply the very next day, wherever your team meets people in Qatar.")}
<div class="lt-wp"><div class="lt-wp__photo">{img("IMG-02", "4/5", "2026/11/fear-of-networking-lunch-talk-qatar-workplace.webp", 90297, 1200, 1500, pos="50% 40%", alt="A Qatari professional introducing herself to a new contact at a business networking event in Doha")}</div>
<div class="lt-wp__cards">{"".join(f'<div class="lt-card lt-hover lt-sit c-{c}"><span class="lt-ic lt-ic--sm">{I(ic)}</span><div><h3>{t}</h3><p>{d}</p></div></div>' for ic,c,t,d in sits)}</div></div>
{band("bulb", "m", "Want Real Workplace Examples?", "We build the practice around situations your team actually meets.", "See How We Tailor It", "#lt-customise")}
</div></section>''')

# 7 DELIVERY
modes = [("users","m","Onsite","Delivered at your workplace or a venue we arrange in Qatar, for a focused, face-to-face session.",["Live practice in pairs and small groups","Great for team bonding"]),
         ("laptop","b","Virtual","Live online, anywhere in Qatar, with the same interactive approach and breakout-room practice.",["No travel or room booking","Ideal for spread-out teams"]),
         ("hybrid","g","Hybrid","In-room and remote participants together in one connected session, so everyone practises.",["One shared experience","Flexible for every location"])]
H.append(f'''<section id="lt-delivery" class="lt-section">
<div class="lt-wrap">
<div class="lt-del__top">{head("Delivery options", 'Run it where <span class="lt-m">your team works best</span>', "Our Fear of Networking Lunch Talk can be delivered onsite, virtually or in a hybrid format, giving you the flexibility to suit your team, wherever they work.")}
<div class="lt-del__photo">{img("IMG-03", "16/9", "2026/11/fear-of-networking-lunch-talk-qatar-delivery.webp", 90295, 1600, 900, pos="50% 50%", alt="A trainer leading a lunch talk on networking confidence for a team in a Doha meeting room, with remote colleagues joining on screen")}</div></div>
<div class="lt-modes">{"".join(f'<div class="lt-card lt-hover lt-mode c-{c}"><span class="lt-ic lt-ic--lg">{I(ic)}</span><h3>{t}</h3><p>{d}</p><ul class="lt-ticks">{"".join(f"<li>{I(chr(99)+chr(104)+chr(101)+chr(99)+chr(107))}<span>{b}</span></li>" for b in bs)}</ul></div>' for ic,c,t,d,bs in modes)}</div>
<div class="lt-strip"><span>{I("briefcase")}Private corporate lunch talk</span><span>{I("calendar")}Flexible timing</span><span>{I("building")}Designed around your organisation</span></div>
</div></section>''')

# 8 CUSTOMISE
opts = [("target","m","Business objectives",42,"Awareness","Behaviour change","Align the session with the networking results you want to see."),
        ("users","b","Audience level",55,"Mixed","Manager and above","Adapt the content to your team's roles, experience and seniority."),
        ("building","g","Industry examples",60,"General","Industry specific","Use examples from your sector, from energy to hospitality."),
        ("scenario","t","Real workplace scenarios",70,"Typical","Your own situations","Practise with the events, clients and meetings your people really face."),
        ("sliders","p","Session length &amp; interaction",50,"Shorter, guided","Longer, highly interactive","Set the time and how much discussion and practice you want.")]
H.append(f'''<section id="lt-customise" class="lt-section lt-tint lt-corner-bl">
<div class="lt-wrap">
<div class="lt-cu__top">{head("Customisation", 'Shape the conversation <span class="lt-m">around your organisation</span>', "Every session is tailored to your goals, your people and the networking situations they really face.")}
<div class="lt-card lt-bracket lt-cu__note">{I("gears")}<p>A practical and flexible session designed around your organisation's needs.</p></div></div>
<div class="lt-opts">{"".join(f'<div class="lt-opt lt-hover c-{c}">{I(ic)}<h3>{t}</h3><div class="lt-slider" aria-hidden="true"><i style="width:{v}%"></i><b style="left:{v}%"></b></div><div class="lt-ends"><span>{a}</span><span>{z}</span></div><p>{d}</p></div>' for ic,c,t,v,a,z,d in opts)}</div>
{band("gears", "m", "We'll Customise It for Your Team.", "Tell us your goals, audience and scenarios, and we'll shape the session around them.", "Explore Customisation Options", SITE + "/customized-corporate-training-in-qatar/", external=True)}
</div></section>''')

# 9 LOCATIONS: map drawn from real boundary data (countries/Qatar/map/qatar-map.json, from countries/Qatar/map/map-config.json via shared/tools/make-map-data.py)
import json as _json, os as _os
MAPDATA = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "map", "qatar-map.json")))
REG = [("Doha","m",["Doha","West Bay","Msheireb","Al Sadd"]),
       ("Al Rayyan","g",["Al Rayyan","Education City","Aspire Zone","Al Waab"]),
       ("Al Wakrah &amp; Al Daayen","t",["Al Wakrah","Mesaieed","Lusail","Al Kheesa"]),
       ("Al Khor &amp; Al Shamal","b",["Al Khor","Ras Laffan","Madinat ash Shamal","Al Ruwais"]),
       ("Umm Salal &amp; Al Shahaniya","p",["Umm Salal Mohammed","Al Shahaniya","Dukhan","Umm Bab"])]
LL = {k: tuple(v) for k, v in MAPDATA["places"].items()}
K = 420.0; KX = K * math.cos(math.radians(25.3))       # equirectangular, true scale at 25.3°N
mx = lambda lon: 12 + (lon - 50.74) * KX
my = lambda lat: 10 + (26.19 - lat) * K
CLUSTER = ["Lusail","Al Kheesa","Umm Salal Mohammed","West Bay","Education City","Al Rayyan","Doha","Msheireb","Al Sadd","Aspire Zone","Al Waab"]
# label offsets from the pin's head centre: (dx, dy, anchor)
MAIN_LBL = {"Al Ruwais":(-10,-4,"end"),"Madinat ash Shamal":(10,6,"start"),"Ras Laffan":(10,5,"start"),"Al Khor":(10,5,"start"),
            "Al Shahaniya":(-10,5,"end"),"Dukhan":(10,5,"start"),"Umm Bab":(10,5,"start"),"Al Wakrah":(10,5,"start"),"Mesaieed":(10,5,"start")}

def _dp(pts, tol):
    if len(pts) < 3: return pts
    (ax, ay), (bx, by) = pts[0], pts[-1]
    dx, dy = bx-ax, by-ay; L = math.hypot(dx, dy)
    dmax, idx = 0, 0
    for i in range(1, len(pts)-1):
        px, py = pts[i]
        d = abs(dy*px - dx*py + bx*ay - by*ax)/L if L else math.hypot(px-ax, py-ay)
        if d > dmax: dmax, idx = d, i
    return _dp(pts[:idx+1], tol)[:-1] + _dp(pts[idx:], tol) if dmax > tol else [pts[0], pts[-1]]

def _path(rings, tol=1.1):
    out = []
    for r in rings:
        p = _dp([(mx(x), my(y)) for x, y in r], tol)
        if len(p) < 4: continue
        out.append("M" + " ".join(f"{x:.1f} {y:.1f}" for x, y in p[:-1]) + "Z")
    return "".join(out)

def _pin(x, y):
    return (f'<path d="M{x:.1f} {y:.1f}c-1.6-3.9-6.6-7.2-6.6-11.6a6.6 6.6 0 1 1 13.2 0c0 4.4-5 7.7-6.6 11.6z" fill="#7B1E3A"/>'
            f'<circle cx="{x:.1f}" cy="{y-11.6:.1f}" r="2.6" fill="#fff"/>')

def qmap():
    country = _path(MAPDATA["country"])
    munis = "".join(f'<path d="{_path(m["rings"])}"><title>{m["name"]}</title></path>' for m in MAPDATA["municipalities"])
    W, Hh = 510, 748
    s = [f'<svg class="lt-map" viewBox="0 0 {W} {Hh}" role="img" aria-label="Map of Qatar showing the 20 locations where we deliver this lunch talk">',
         '<defs><linearGradient id="ltLand" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#EEF2FA"/><stop offset="1" stop-color="#D5DCEC"/></linearGradient></defs>',
         f'<path d="{country}" transform="translate(5 8)" fill="#C3CCE0" opacity=".75"/>',
         f'<g fill="url(#ltLand)" stroke="#fff" stroke-width="1.3" stroke-linejoin="round">{munis}</g>',
         f'<path d="{country}" fill="none" stroke="#8D9DBF" stroke-width="1.2" stroke-linejoin="round"/>',
         ]
    # Greater Doha: dots at true positions; labels in two columns (west / east) with leader lines
    pts = [(n, mx(LL[n][0]), my(LL[n][1])) for n in CLUSTER]
    xs = [p[1] for p in pts]; ys = [p[2] for p in pts]
    s.append(f'<rect x="{min(xs)-9:.1f}" y="{min(ys)-9:.1f}" width="{max(xs)-min(xs)+18:.1f}" height="{max(ys)-min(ys)+18:.1f}" rx="10" fill="none" stroke="#7B1E3A" stroke-width="1.1" stroke-dasharray="4 3"/>')
    WEST = ["Umm Salal Mohammed", "Education City", "Al Rayyan", "Aspire Zone"]
    cols = [(sorted([p for p in pts if p[0] in WEST], key=lambda t: t[2]), 248, "end"),
            (sorted([p for p in pts if p[0] not in WEST], key=lambda t: t[2]), 364, "start")]
    y0, step = 266, 17
    s.append(f'<text class="lt-map__inset-title" x="364" y="{y0-22}">GREATER DOHA</text>')
    lines, dots, labels = [], [], []
    for group, colx, anc in cols:
        for i, (n, x, y) in enumerate(group):
            ly = y0 + i*step; ex = colx - 6 if anc == "start" else colx + 6
            lines.append(f'<path d="M{x:.1f} {y:.1f}L{ex} {ly-4:.1f}"/>')
            dots.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.3"/>')
            labels.append(f'<text x="{colx}" y="{ly:.1f}" text-anchor="{anc}" class="lt-map__sm">{n}</text>')
    s.append('<g fill="none" stroke="#8C97B3" stroke-width=".8">' + "".join(lines) + '</g>')
    s.append('<g fill="#7B1E3A" stroke="#fff" stroke-width="1.2">' + "".join(dots) + '</g>')
    s.append("".join(labels))
    for n, (dx, dy, anc) in MAIN_LBL.items():
        x, y = mx(LL[n][0]), my(LL[n][1])
        s.append(_pin(x, y) + f'<text x="{x+dx:.1f}" y="{y-11.6+dy:.1f}" text-anchor="{anc}">{n}</text>')
    s.append('</svg>')
    return "".join(s)

H.append(f'''<section id="lt-locations" class="lt-section">
<div class="lt-wrap">
<div class="lt-loc">
{head("Locations", 'Fear of Networking <span class="lt-m">Lunch Talks across Qatar</span>', "We deliver onsite at your premises, at a venue we arrange, or live online, so teams anywhere in Qatar can join this practical, engaging session.")}
<div>{qmap()}</div>
<div class="lt-regions">{"".join(f'<div class="lt-card lt-hover lt-region c-{c}"><h3>{I("pin")}{n}</h3><ul class="lt-bul">{"".join(f"<li>{p}</li>" for p in ps)}</ul></div>' for n,c,ps in REG)}</div>
</div>
{band("pin", "m", "Ask About Delivery in Your Location", "Anywhere in Qatar, onsite or online. Tell us where your team is based.", "Ask About Your Location", "#lt-contact")}
</div></section>''')

# 10 RELATED
rel = [("chat","Communication Strategies","Get your message across clearly in any work conversation.","communication-strategies-lunch-talk-in-qatar"),
       ("heart","Emotional Intelligence","Understand and manage emotions to work better with others.","emotional-intelligence-lunchtime-talk-in-qatar"),
       ("lotus","Stress Management","Practical ways to stay calm, focused and productive under pressure.","stress-management-lunch-talk-in-qatar"),
       ("clock","Time Management","Prioritise what matters and take control of the working day.","time-management-lunch-talk-in-qatar"),
       ("users","Teamwork and Team Building","Build trust and collaboration so teams achieve more together.","teamwork-and-team-building-lunch-talk-in-qatar"),
       ("usertie","Leadership and Influence","Lead with confidence and inspire people to follow your direction.","leadership-and-influence-lunch-and-learn-in-qatar")]
H.append(f'''<section id="lt-related" class="lt-section lt-tint">
<div class="lt-wrap">
{head("Top 6 Lunch Talks for Qatar", 'Six essential talks for <span class="lt-m">every team in Qatar</span>', "Core workplace skills, from communication and emotional intelligence to stress, time, teamwork and leadership, each delivered as a practical, engaging lunch talk.")}
<div class="lt-grid lt-g3">{"".join(f'<a class="lt-card lt-bracket lt-hover lt-rel" href="{SITE}/{u}/" target="_blank" rel="noopener"><div class="lt-rel__top">{I(ic)}<h3>{t}</h3></div><p>{d}</p><span class="lt-rel__more">View Lunch Talk {I("arrow")}</span><span class="lt-rel__ghost" aria-hidden="true">{I(ic)}</span></a>' for ic,t,d,u in rel)}</div>
{band("compass", "m", "Not Sure Which Topic Is Right for Your Team?", "Browse every lunch talk we deliver in Qatar and find the right fit.", "View All Lunch Talk Topics", HUB, external=True)}
</div></section>''')

# 12 FAQ
faqs = [("What is the 10 Ways to Overcome a Fear of Networking Lunch Talk?","A practical, interactive lunch talk of 30 to 120 minutes that helps teams in Qatar build networking confidence, start conversations more naturally and create stronger professional relationships."),
 ("What will participants learn?","The 10 ways: understanding the power of networking, overcoming anxiety through mindfulness, identifying common networking challenges, developing a personal elevator pitch, cultivating conversation skills, mastering non-verbal communication, navigating cultural nuances, fostering genuine connections, using technology for networking, and creating an actionable networking plan."),
 ("Who is this lunch talk suitable for?","All employees, at any level or department, including team members, people managers, sales and business development teams, customer-facing staff, new joiners and emerging leaders. No networking experience is needed, and the low-pressure strategies suit quieter participants too."),
 ("What are the duration options?","30, 45, 60, 90 or 120 minutes, with 60 minutes the most popular. Every format is interactive; the longer formats add more practice, discussion and action planning."),
 ("Can you deliver this onsite, virtually or in a hybrid format?","Yes. We deliver at your workplace or an arranged venue in Qatar, as a live virtual session, or as a hybrid session that brings onsite and online participants together."),
 ("Can the content be customised for our organisation?","Yes. We tailor the session to your business objectives, your audience's level, examples from your industry, real scenarios from your workplace, and the session length and interaction level you choose."),
 ("What is the ideal group size, and can you run multiple sessions?","We run the talk for small teams and large groups, onsite or virtual. Smaller groups allow more practice, and for larger teams we can run several sessions so every group stays interactive. Tell us your numbers and we will suggest a schedule."),
 ("Can you deliver outside Doha?","Yes. We deliver across Qatar, from Doha, West Bay and Lusail to Al Rayyan, Al Wakrah, Mesaieed, Al Khor, Ras Laffan, Al Shahaniya and Dukhan, subject to logistics. Live virtual sessions reach teams anywhere in Qatar."),
 ("How far in advance should we book?","As early as you can, especially for onsite sessions, specific dates or sessions outside Doha. Send an enquiry with your preferred dates and we will confirm availability."),
 ("How do we request a proposal?",'Use the enquiry form below or email <a href="mailto:contact@knowlesti.sg" style="color:#7B1E3A;font-weight:600">contact@knowlesti.sg</a>, and tell us your team size, preferred format and session length. We will reply within one working day with a recommended setup.')]
def faq(i,q,a): return f'<details class="lt-faq" name="lt-faq"><summary><span class="lt-faq__n">{i:02d}</span><span class="lt-faq__q">{q}</span>{I("chev")}</summary><div class="lt-faq__a"><p>{a}</p></div></details>'
H.append(f'''<section id="lt-faq" class="lt-section">
<div class="lt-wrap">
{head("FAQ", 'Before you book: questions <span class="lt-m">Qatar organisations</span> usually ask', None)}
<div class="lt-faqs"><div class="lt-faqcol">{"".join(faq(i+1,q,a) for i,(q,a) in enumerate(faqs[:5]))}</div><div class="lt-faqcol">{"".join(faq(i+6,q,a) for i,(q,a) in enumerate(faqs[5:]))}</div></div>
</div></section>''')

# 11 CTA
H.append(f'''<section id="lt-cta" class="lt-section lt-cta">
<div class="lt-cta__grid"><div class="lt-cta__text">
<p class="lt-eyebrow">Next step</p>
<h2>Confident networking starts with <span class="lt-gold">one good conversation.</span></h2>
<p>Bring the Fear of Networking Lunch Talk to your team and help your organisation in Qatar build stronger professional relationships.</p>
<div class="lt-btns"><a class="lt-btn lt-btn--solid" href="#lt-contact">Request This Lunch Talk {I("arrow")}</a>{ext(HUB, "Browse Lunch Talk Topics", "lt-btn lt-btn--outline")}</div>
</div><div class="lt-cta__photo">{img("IMG-04", "16/9", "2026/11/fear-of-networking-lunch-talk-qatar-cta.webp", 90294, 1600, 900, pos="50% 62%", alt="Doha's West Bay skyline and a traditional dhow on the Corniche at golden hour")}</div></div>
</section>''')

# 13 CONTACT
prom = [("chatclock","m","Fast Response","We reply within one business day."),
        ("handshake","g","No Obligation","Share your needs and get expert guidance with no commitment."),
        ("clipcheck","b","Tailored Recommendation","We'll recommend the best format for your team's goals.")]
help_ = [("hybrid","Delivery format","Onsite, virtual or hybrid: we'll help you choose."),
         ("calendar","Scheduling","Dates, times and multiple sessions that fit your calendar."),
         ("sliders","Customisation","Objectives, examples and scenarios for your organisation.")]
H.append(f'''<section id="lt-contact" class="lt-section lt-tint lt-corner-bl">
<div class="lt-wrap">
<p class="lt-eyebrow">Get in touch</p>
<div class="lt-ct">
<div class="lt-ct__side"><h3>Let's build stronger connections <span class="lt-m">in Qatar</span></h3><span class="lt-rule" aria-hidden="true"></span>
<p>Whether you have a question, want to discuss your team's needs or are ready to book, we're here to help.</p>
<h4>We're here to help</h4><ul class="lt-help">{"".join(f'<li><span class="lt-ic lt-ic--sm lt-ic--soft c-m">{I(ic)}</span><div><strong>{t}</strong><span>{d}</span></div></li>' for ic,t,d in help_)}</ul>
<h4>Get in touch directly</h4><ul class="lt-direct">
<li><span class="lt-ic lt-ic--sm c-m">{I("mail")}</span><div><strong>Email us</strong><a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a></div></li>
<li><span class="lt-ic lt-ic--sm c-m">{I("globe")}</span><div><strong>Visit our website</strong>{ext(SITE + "/", "qatar.knowlesti.com")}</div></li></ul></div>
<div class="lt-form"><div class="lt-form__title"><p class="lt-eyebrow">Enquiry form</p><h3>Tell us about your lunch talk.</h3><p>Complete the form below and we'll be in touch shortly.</p></div>
[forminator_form id="{S.number('lunch talk form id')}"]
<p class="lt-privacy">We use your details only to respond to this enquiry. See our {ext(SITE + "/privacy-policy/", "privacy policy")}.</p></div>
</div></div></section>''')

# FOOTER
CC = S.url("corporate training courses hub").rstrip("/") + "/"
quick = [("Home", SITE + "/"),("Corporate Training Courses", CC),("Lunch Talks", HUB),("Customized Training", SITE + "/customized-corporate-training-in-qatar/"),
         ("About Us", SITE + "/about-us/"),("Contact Us", SITE + "/contact-us/"),("Download Course Brochure", SITE + "/download-2021-brochure/")]
# the home page's footer details (user, 2026-12-15: "use the footer details instead in the home page"; DOMAIN.md → Footer details)
cats = [(c, f"{SITE}/{sl}-training-courses-in-qatar/") for c, sl in [("Leadership Training","leadership"),("Management Training","management"),
        ("Corporate Communication","corporate-communication"),("Sales Training","sales"),("Negotiation Skills","negotiation-skills"),
        ("Customer Service","customer-service"),("Soft Skills","soft-skills"),("HR Management","human-resource-management")]]
PHONE_I = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
           '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>')
FBAR = ('<div class="lt-fbar"><span>Copyright © 2026&ndash;2027</span>' + ext(SITE + "/", "Knowles Training Institute Qatar") + '<span>All Rights Reserved</span>'
        + ext("https://knowlesti.sg/privacy-policy/", "Privacy Policy") + ext("https://knowlesti.sg/terms-conditions/", "Terms and Conditions")
        + ext("https://knowlesti.sg/cookies/", "Cookies") + '</div>')
H.append(f'''<footer id="lt-footer" class="lt-footer"><div class="lt-wrap"><div class="lt-fgrid">
<div class="lt-fcol"><div class="lt-logo"><img src="{UP}2025/03/Knowles-Training-Institute-Qatar-Retina-Mobile-Logo-200x200-1.png" alt="Knowles Training Institute Qatar logo" width="54" height="54" loading="lazy"><div><b>KNOWLES</b><span>Training Institute Qatar</span></div></div>
<p>Empowering organisations in Qatar with world-class corporate training solutions that build skills, drive performance and support business growth.</p>
<h3 style="margin:18px 0 0">Follow Us</h3><div class="lt-social"><a href="https://www.linkedin.com/company/knowles-training-institute/" target="_blank" rel="noopener" aria-label="LinkedIn">{I("linkedin")}</a><a href="https://www.facebook.com/KnowlesTrainingInstitute" target="_blank" rel="noopener" aria-label="Facebook">{I("facebook")}</a></div></div>
<div class="lt-fcol"><h3>Quick Links</h3><ul>{"".join(f"<li>{ext(h,t)}</li>" for t,h in quick)}</ul></div>
<div class="lt-fcol"><h3>Course Categories</h3><ul>{"".join(f"<li>{ext(h,t)}</li>" for t,h in cats)}<li>{ext(CC, "View All Categories &rarr;", "lt-more")}</li></ul></div>
<div class="lt-fcol lt-fcontact"><h3>Contact Us</h3><ul>
<li>{PHONE_I}<a href="tel:+6567146663">+65 6714 6663</a></li>
<li>{I("mail")}<a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a></li>
<li>{I("globe")}{ext(SITE + "/", "qatar.knowlesti.com")}</li>
<li>{I("pin")}<span>Training delivered across Qatar, onsite or online</span></li>
<li>{I("clock")}<span>We reply in less than 1 working day</span></li>
<li>{ext(SITE + "/contact-us/", "Send an Enquiry &rarr;", "lt-more")}</li></ul></div>
</div></div>{FBAR}</footer>''')

JS = r"""<script>
(function(){var root=document.querySelector('.lt-page');if(!root)return;
root.addEventListener('click',function(e){var a=e.target.closest('a[href^="#lt-"]');if(!a)return;var t=document.getElementById(a.getAttribute('href').slice(1));if(!t)return;e.preventDefault();t.scrollIntoView({behavior:'smooth',block:'start'});if(history.replaceState)history.replaceState(null,'',a.getAttribute('href'));});
var faqs=root.querySelectorAll('details.lt-faq');faqs.forEach(function(d){d.open=false;d.addEventListener('toggle',function(){if(d.open)faqs.forEach(function(o){if(o!==d&&o.open)o.open=false;});});});
})();
</script>"""

html = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
        '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Source+Serif+4:opsz,wght@8..60,600;8..60,700&display=swap" rel="stylesheet">\n'
        f'<style>{CSS.strip()}</style>\n<div class="lt-page">\n' + "\n".join(H) + '\n</div>\n' + JS + "\n")
open(OUT, "w").write(html)
print(len(html), "bytes")
