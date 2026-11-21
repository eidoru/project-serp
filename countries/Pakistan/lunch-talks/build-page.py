#!/usr/bin/env python3
"""Generates countries/Pakistan/lunch-talks/page-copy.html (the exact block pasted into the Avada Code Block).
Usage: python3 -I build-page.py <out.html>
Look: countries/Pakistan/DESIGN.md (navy + orange, Outfit/Nunito Sans, speech-bubble motif, numbered dotted circles).
Behaviour (container queries, Avada overrides, D11 photo hiding, FAQ JS, footer) comes from countries/Qatar/.../build-page.py."""
import json, math, os, sys

OUT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://pakistan.knowlesti.com"
HUB = SITE + "/lunch-talks-in-pakistan/"
CUSTOM = SITE + "/customized-corporate-training-in-pakistan/"
COURSES = SITE + "/corporate-training-courses-in-pakistan/"
UP = SITE + "/wp-content/uploads/"
FORM_ID = 84427
GIF = "data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7"
TAB = {"cs": "#tab-71c77aff1ee6eda6508", "sales": "#tab-2e8a1b482ba5be537cb", "ps": "#tab-00648c0cedb1c9c94d5",
       "team": "#tab-2a50de5ad2da7f3d9cf", "pd": "#tab-f932085f08a537d2624", "conf": "#tab-973aa04b98330fb13e3"}

# ---------------------------------------------------------------- icons (24x24 line icons)
P = {
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c0-3.6 2.9-6 6.5-6s6.5 2.4 6.5 6"/><path d="M16 4.6a3.5 3.5 0 0 1 0 6.8"/><path d="M18 14.4c2.2.6 3.5 2.6 3.5 5.6"/>',
 "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.4 3.6-7 8-7s8 2.6 8 7"/>',
 "userbag": '<circle cx="9" cy="7" r="3.5"/><path d="M2.5 20c0-3.6 2.9-6 6.5-6 1.3 0 2.4.3 3.4.8"/><rect x="13" y="13.5" width="9" height="7" rx="1.2"/><path d="M15.5 13.5v-1.5h4v1.5M13 16.5h9"/>',
 "laptop": '<rect x="4" y="5" width="16" height="11" rx="1.5"/><path d="M2 19h20"/>',
 "gear": '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>',
 "pin": '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
 "bulb": '<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/>',
 "headbulb": '<path d="M6 21v-3.5A7.5 7.5 0 1 1 18.5 12l1.5 3h-2v3a2 2 0 0 1-2 2h-2v1"/><path d="M11.5 13.5h2M12.5 6a2.8 2.8 0 0 0-1.6 5.1v1.4h3.2v-1.4A2.8 2.8 0 0 0 12.5 6z"/>',
 "brain": '<path d="M12 5.5A3 3 0 0 0 6.5 5 3 3 0 0 0 4 8.5a3 3 0 0 0 0 5A3 3 0 0 0 6.5 18 3 3 0 0 0 12 18.5z"/><path d="M12 5.5A3 3 0 0 1 17.5 5 3 3 0 0 1 20 8.5a3 3 0 0 1 0 5 3 3 0 0 1-2.5 4.5 3 3 0 0 1-5.5.5"/><path d="M8.5 9.5c1 0 1.8.6 2 1.5M15.5 9.5c-1 0-1.8.6-2 1.5M8 14.5h1.5M16 14.5h-1.5"/>',
 "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/>',
 "chat": '<path d="M4 4.5h16v11H9.5L4 20z"/><path d="M8 9h8M8 12h5"/>',
 "chats": '<path d="M3 4h12v8H7.5L3 15.5z"/><path d="M9 15.5v.5h7.5l4.5 3.5V9.5h-3"/>',
 "chatq": '<path d="M12 3.5a8.5 8.5 0 0 1 0 17c-1.4 0-2.7-.3-3.9-.9L3.5 20.5l1-4.1A8.5 8.5 0 0 1 12 3.5z"/><path d="M10 9.6a2.1 2.1 0 1 1 3 1.9c-.6.3-1 .8-1 1.5M12 15.6v.2"/>',
 "handshake": '<path d="M2 11l4-5 4 2"/><path d="M22 11l-4-5-6 2-3.5 3.5a1.5 1.5 0 0 0 2.1 2.1L13 11.5l5.5 5.5"/><path d="M6 6l-4 5 6.5 6.5a1.5 1.5 0 0 0 2.1-2.1"/><path d="M10.6 15.4l1.4 1.4a1.5 1.5 0 0 0 2.1-2.1M14.1 14.7l1.4 1.4a1.5 1.5 0 0 0 2.1-2.1"/>',
 "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.5 3.8 5.5 3.8 9s-1.3 6.5-3.8 9c-2.5-2.5-3.8-5.5-3.8-9S9.5 5.5 12 3z"/>',
 "lotus": '<path d="M12 20c-5 0-9-2.6-9-7 3 0 6 1.4 9 4.6 3-3.2 6-4.6 9-4.6 0 4.4-4 7-9 7z"/><path d="M12 17.5c-2.2-3-2.2-8.4 0-12.5 2.2 4.1 2.2 9.5 0 12.5z"/>',
 "shield": '<path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
 "body": '<circle cx="12" cy="4.5" r="2"/><path d="M5 9l7 1 7-1M12 10v5l-3 6M12 15l3 6"/>',
 "network": '<circle cx="12" cy="5" r="2.5"/><circle cx="5" cy="18" r="2.5"/><circle cx="19" cy="18" r="2.5"/><path d="M12 7.5v4M12 11.5l-5.2 4.6M12 11.5l5.2 4.6"/>',
 "briefcase": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M3 13h18"/>',
 "chart": '<path d="M4 20h16"/><path d="M6 16v-4M10.5 16V9M15 16v-6M19.5 16V5"/>',
 "rising": '<path d="M3 20h18"/><path d="M4 16l5-5 4 3 7-7"/><path d="M15 7h5v5"/>',
 "seedling": '<path d="M12 21v-9"/><path d="M12 12c0-4-3-7-8-7 0 4 3 7 8 7zM12 12c0-3 2.5-6 7-6 0 3.5-2.5 6-7 6z"/>',
 "cup": '<path d="M4 9h13v4a6 6 0 0 1-6 6h-1a6 6 0 0 1-6-6z"/><path d="M17 10.5h1.5a2.5 2.5 0 0 1 0 5H16.5M8 3v3M12 3v3"/>',
 "send": '<path d="M21.5 2.5L11 13M21.5 2.5l-6.5 19-4-8.5-8.5-4z"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 "check": '<path d="M5 12.5l4.5 4.5L19 7"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "chev": '<path d="M6 9l6 6 6-6"/>',
 "building": '<rect x="5" y="3" width="14" height="18" rx="1"/><path d="M9 7h2M13 7h2M9 11h2M13 11h2M9 15h2M13 15h2M10 21v-3h4v3"/>',
 "sliders": '<path d="M4 6h9M17 6h3M4 12h3M11 12h9M4 18h11M19 18h1"/><circle cx="15" cy="6" r="2"/><circle cx="9" cy="12" r="2"/><circle cx="17" cy="18" r="2"/>',
 "compass": '<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>',
 "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/><path d="M7.5 14h2M11 14h2M14.5 14h2M7.5 17.5h2M11 17.5h2"/>',
 "window": '<rect x="3" y="4" width="18" height="14" rx="2"/><path d="M8 20h8"/><path d="M7.5 11h.1M12 11h.1M16.5 11h.1"/>',
 "clipcheck": '<rect x="5" y="4.5" width="14" height="17" rx="2"/><path d="M9 3h6v3H9z"/><path d="M8.5 13l2.5 2.5 4.5-5"/>',
 "diamond": '<path d="M6.5 4h11L21 9l-9 11L3 9z"/><path d="M3 9h18M9.5 4L8 9l4 11 4-11-1.5-5"/>',
 "signpost": '<path d="M12 3v18M8 21h8"/><path d="M5 6h11l3 2.5-3 2.5H5zM19 13H9l-3 2.5L9 18h10z"/>',
 "lightning": '<path d="M13 2.5L4.5 13.5H11l-1 8 8.5-11H12z"/>',
 "ear": '<path d="M7 9a5 5 0 1 1 10 0c0 3-2.5 4-3 6.5-.4 2.3-1.8 3.5-3.7 3.5A3.3 3.3 0 0 1 7 15.7"/><path d="M10 9.2a2 2 0 1 1 3.6 1.2c-.6.8-1.6 1.2-1.6 2.6"/>',
 "board": '<rect x="3" y="3.5" width="18" height="12" rx="1.5"/><path d="M12 15.5v3M8 21l4-2.5 4 2.5"/><path d="M7 11.5l3-3 2.5 2 4.5-4"/>',
 "wifi": '<path d="M2.5 9a14 14 0 0 1 19 0M5.5 12.5a9.5 9.5 0 0 1 13 0M8.5 16a5 5 0 0 1 7 0"/><circle cx="12" cy="19.2" r="1"/>',
 "toast": '<path d="M7 3h5l-.6 6a2 2 0 0 1-3.8 0zM12 3h5l.6 6a2 2 0 0 1-3.8 0z"/><path d="M9.5 11v7M7 21h5M14.5 11v7M12 21h5"/>',
 # landmark icons for the region cards
 "dome": '<path d="M5 20h14M6.5 20v-6.5h11V20"/><path d="M7.5 13.5a4.5 4.5 0 0 1 9 0"/><path d="M12 9V6.5M12 6.5l1.2.8"/><path d="M10 20v-3.5a2 2 0 0 1 4 0V20"/>',
 "minar": '<path d="M12 2.5v2M10.8 4.5h2.4l.6 5h-3.6zM10.2 9.5h3.6l.8 6h-5.2zM9.4 15.5h5.2l1.2 5H8.2z"/><path d="M6 20.5h12"/>',
 "mosque": '<path d="M3 20.5h18"/><path d="M5 20.5V8M5 8l.8-2 .8 2M19 20.5V8M19 8l-.8-2-.8 2"/><path d="M8 20.5v-6l4-5 4 5v6"/><path d="M11 20.5v-3a1 1 0 0 1 2 0v3"/>',
 "fort": '<path d="M3 20.5h18M4.5 20.5V7h3v2h2V7h5v2h2V7h3v13.5"/><path d="M10 20.5v-5a2 2 0 0 1 4 0v5"/>',
 "mountain": '<path d="M2.5 19.5l6.5-11 4 6.5 2.5-3.5 6 8z"/><path d="M7.4 11.2l1.6 1.3 1.4-1.3"/>',
}
FILLED = {
 "linkedin": '<path fill="currentColor" d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.5h4V21H3zM9.5 9.5h3.8v1.6h.1c.5-1 1.8-2 3.8-2 4 0 4.8 2.6 4.8 6V21h-4v-5.1c0-1.2 0-2.8-1.7-2.8s-2 1.3-2 2.7V21h-4z"/>',
 "facebook": '<path fill="currentColor" d="M14 8.5V6.8c0-.8.2-1.3 1.4-1.3H17V2.3c-.3 0-1.3-.1-2.5-.1-2.5 0-4.2 1.5-4.2 4.3v2H7.6v3.6h2.7V21h3.7v-8.9h2.8l.4-3.6H14z"/>',
}

def I(name):
    if name in FILLED:
        return f'<svg viewBox="0 0 24 24" aria-hidden="true">{FILLED[name]}</svg>'
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{P[name]}</svg>')

COL = {"o": "#D2612E", "t": "#1E8A72", "b": "#2F6BA8", "a": "#E0A030", "p": "#7B4A80"}
ROT = ["o", "t", "b", "a", "p"]

def ext(href, text, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<a{c} href="{href}" target="_blank" rel="noopener">{text}</a>'

def deco():
    """Signature motif: two translucent speech bubbles + dotted orbit + two dots (hidden <=900px)."""
    return ('<svg class="lt-deco" viewBox="0 0 220 130" aria-hidden="true">'
            '<path d="M58 14a40 40 0 1 1-10 78l-16 10 5-17A40 40 0 0 1 58 14z" fill="#F2C29E" opacity=".45"/>'
            '<path d="M112 6a46 46 0 1 1 6 91l11 17-21-11A46 46 0 1 1 112 6z" fill="#9FCBBF" opacity=".5"/>'
            '<path d="M70 108c30 26 110 22 136-14 10-14-4-38-36-46" fill="none" stroke="#14243A" stroke-width="1.6" stroke-dasharray="3 5" stroke-linecap="round" opacity=".55"/>'
            '<circle cx="70" cy="108" r="6.5" fill="#1E8A72"/><circle cx="206" cy="94" r="6.5" fill="#D2612E"/></svg>')

def head(label, h2, intro=None, c="o", motif=True, h1=False):
    tag = "h1" if h1 else "h2"
    s = f'<p class="lt-eyebrow c-{c}">{label}</p><{tag} class="lt-h2">{h2}</{tag}>'
    if intro: s += f'<p class="lt-intro">{intro}</p>'
    return f'<div class="lt-head">{deco() if motif else ""}{s}</div>'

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
    return (f'<div class="lt-band lt-hover c-{c}"><span class="lt-ic lt-ic--lg">{I(icon)}</span>'
            f'<div class="lt-band__txt"><h3>{title}</h3><p>{text}</p></div>{a}{btn} {I("arrow")}</a></div>')

# stand-ins (Media Library has few people photos; swapped in Step 5)
SI_A = ("2024/06/Leadership-Training-Courses-in-Pakistan.png", 83823, 2000, 1167)
SI_B = ("2024/02/Lunch-and-Learn-Pakistan-1.png", 81898, 1152, 672)
# final images (Step 5, 2026-11-20; image-prompts.md)
FIN = {k: f"2026/11/fear-of-networking-lunch-talk-pakistan-{k}.webp" for k in ("hero", "workplace", "delivery", "cta")}

# ---------------------------------------------------------------- CSS
CSS = r"""
.lt-page{--n:#14243A;--ink:#3B4656;--mut:#6B7280;--o:#D2612E;--o2:#B24E21;--t:#1E8A72;--b:#2F6BA8;--a:#E0A030;--p:#7B4A80;
 --cream:#FBF7F1;--peach:#F8EFE4;--sky:#EEF4F5;--band:#10233F;--line:#E8E1D6;
 container:lt / inline-size;font-family:'Nunito Sans',system-ui,-apple-system,'Segoe UI',Arial,sans-serif;color:var(--ink);font-size:16px;line-height:1.6;overflow-x:clip;scroll-behavior:smooth;-webkit-font-smoothing:antialiased;background:#fff}
html:has(.lt-page){scroll-behavior:smooth}
/* this page shows only its own footer (rules/footer.md); also hidden via Avada page options */
body:has(.lt-page) .fusion-footer{display:none!important}
/* sections span the full content width (U3) */
body:has(.lt-page) #main{padding:0!important}
body:has(.lt-page) #main>.fusion-row,.fusion-fullwidth:has(.lt-page),.fusion-fullwidth:has(.lt-page) .fusion-builder-row{max-width:none!important;width:100%!important;margin-left:0!important;margin-right:0!important;padding-left:0!important;padding-right:0!important}
.fusion-layout-column:has(.lt-page),.fusion-layout-column:has(.lt-page)>.fusion-column-wrapper{margin:0!important;padding:0!important;width:100%!important}
.lt-page *,.lt-page *::before,.lt-page *::after{box-sizing:border-box}
.lt-page h1,.lt-page h2,.lt-page h3,.lt-page h4{font-family:'Outfit','Nunito Sans',Arial,sans-serif!important;color:var(--n);margin:0;padding:0;letter-spacing:-.02em;line-height:1.15;text-transform:none;font-weight:700}
.lt-page p{margin:0 0 12px}
.lt-page p:last-child{margin-bottom:0}
.lt-page ul,.lt-page ol{margin:0;padding:0;list-style:none}
.lt-page a{text-decoration:none;transition:color .2s,background .2s,border-color .2s}
.lt-page svg{display:block}
.lt-page img{max-width:100%;border:0}
.lt-page figure{margin:0}
.lt-wrap{max-width:1200px;margin:0 auto;padding:0 24px;position:relative;z-index:1}
.lt-section{padding:24px 0;position:relative;overflow:hidden;scroll-margin-top:80px}
.lt-bg-cream{background:var(--cream)}.lt-bg-peach{background:linear-gradient(180deg,#FAF2E8 0%,var(--peach) 100%)}.lt-bg-sky{background:linear-gradient(180deg,#F2F7F7 0%,var(--sky) 100%)}
/* colour helpers */
/* scoped under .lt-page so they beat each component's default --c (.lt-card, .lt-step, .lt-tl li, .lt-known li b…) */
.lt-page .c-o{--c:#D2612E}.lt-page .c-t{--c:#1E8A72}.lt-page .c-b{--c:#2F6BA8}.lt-page .c-a{--c:#E0A030}.lt-page .c-p{--c:#7B4A80}
/* header pattern: coloured dot + dotted line + uppercase label (D1: no number) */
.lt-head{position:relative;margin-bottom:26px;padding-right:200px}
.lt-eyebrow{--c:var(--o);display:flex!important;align-items:center;gap:12px;font-size:12px!important;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--n)!important;margin:0 0 12px!important;line-height:1.4!important}
.lt-eyebrow::before{content:"";order:-2;width:14px;height:14px;border-radius:50%;background:var(--c);flex:none;box-shadow:0 0 0 4px color-mix(in srgb,var(--c) 18%,transparent)}
.lt-eyebrow::after{content:"";order:-1;width:44px;height:0;border-top:2.5px dotted var(--c);flex:none}
.lt-h2{font-size:clamp(28px,4cqi,46px)!important;font-weight:800!important;letter-spacing:-.025em!important;margin:0 0 12px!important}
.lt-intro{font-size:17px;max-width:720px}
.lt-deco{position:absolute;right:0;top:-6px;width:200px;height:auto;pointer-events:none}
.lt-dark .lt-deco path[stroke]{stroke:#fff}
/* icons */
.lt-ic{width:52px;height:52px;border-radius:50%;background:var(--c,#D2612E);color:#fff;display:inline-flex;align-items:center;justify-content:center;flex:none}
.lt-ic svg{width:26px;height:26px}
.lt-ic--sm{width:42px;height:42px}.lt-ic--sm svg{width:21px;height:21px}
.lt-ic--lg{width:62px;height:62px}.lt-ic--lg svg{width:30px;height:30px}
.lt-ghost{position:absolute;right:14px;bottom:12px;width:58px;height:58px;color:var(--c);opacity:.28;pointer-events:none}
.lt-ghost svg{width:100%;height:100%}
/* buttons */
.lt-btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:52px;padding:0 26px;border-radius:8px;font-family:'Outfit',sans-serif;font-weight:700;font-size:16px;line-height:1.2;border:2px solid var(--o);cursor:pointer;white-space:nowrap}
.lt-btn svg{width:18px;height:18px;transition:transform .2s}
.lt-btn:hover svg{transform:translateX(3px)}
.lt-page .lt-btn--solid{background:var(--o);color:#fff;box-shadow:0 10px 22px -12px rgba(210,97,46,.9)}
.lt-page .lt-btn--solid:hover{background:var(--o2);border-color:var(--o2);color:#fff}
.lt-page .lt-btn--outline{background:#fff;border-color:var(--n);color:var(--n)}
.lt-page .lt-btn--outline:hover{background:var(--n);color:#fff}
.lt-btns{display:flex;flex-wrap:nowrap;gap:14px}
.lt-btns .lt-btn{flex:0 0 auto}
/* cards */
.lt-card{--c:var(--o);background:#fff;border:1px solid var(--line);border-radius:14px;padding:22px;position:relative;box-shadow:0 10px 26px -20px rgba(20,36,58,.45)}
.lt-tinted{background:color-mix(in srgb,var(--c) 9%,#fff);border-color:color-mix(in srgb,var(--c) 22%,#fff)}
.lt-page .lt-hover{transition:transform .35s cubic-bezier(.2,.7,.2,1),box-shadow .35s cubic-bezier(.2,.7,.2,1),border-color .35s ease,color .2s;will-change:transform}
.lt-hover:hover{transform:translateY(-3px);box-shadow:0 16px 30px -14px color-mix(in srgb,var(--c,#D2612E) 60%,transparent)}
.lt-grid{display:grid;gap:20px}
.lt-g2{grid-template-columns:repeat(2,minmax(0,1fr))}.lt-g3{grid-template-columns:repeat(3,minmax(0,1fr))}.lt-g5{grid-template-columns:repeat(5,minmax(0,1fr))}
.lt-card h3{font-size:20px;margin-bottom:6px}
.lt-card p{font-size:15px;color:var(--ink)}
.lt-bul li{position:relative;padding-left:18px;margin:0 0 6px;font-size:15px;line-height:1.5}
.lt-bul li::before{content:"";position:absolute;left:2px;top:.6em;width:7px;height:7px;border-radius:50%;background:var(--c,var(--o))}
.lt-ticks li{display:flex;gap:8px;align-items:flex-start;font-size:14.5px;margin:0 0 6px;line-height:1.45}
.lt-ticks svg{width:18px;height:18px;color:var(--c,var(--o));flex:none;margin-top:2px}
/* card band */
.lt-band{--c:var(--o);display:flex;align-items:center;gap:20px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:20px 24px;margin-top:26px;box-shadow:0 12px 28px -20px rgba(20,36,58,.5)}
.lt-band h3{font-size:21px;margin-bottom:2px}
.lt-band p{margin:0;font-size:15px}
.lt-band__txt{flex:1 1 auto;min-width:0;border-left:1.5px solid var(--line);padding-left:20px}
.lt-band .lt-btn{flex:none}
/* numbered circles on a dotted line (framework, flow) */
.lt-num{width:40px;height:40px;border-radius:50%;background:var(--c,#D2612E);color:#fff;display:inline-flex;align-items:center;justify-content:center;font-family:'Outfit',sans-serif;font-weight:700;font-size:17px;flex:none;box-shadow:0 0 0 5px #fff}
.lt-img{position:relative;overflow:hidden;background:linear-gradient(135deg,#F3E6D9,#E3EEEE);border-radius:16px}
.lt-img img{display:block}
/* phones (decision 6, all photos hidden <=767px): the <source> above stops the download */
@media (max-width:767px){
 .lt-lowhide,.lt-hero__media,.lt-wp__photo,.lt-del__photo,.lt-cta__photo{display:none!important}
}

/* 1 HERO */
.lt-hero{padding-top:24px;background:linear-gradient(180deg,var(--cream) 0%,#fff 100%)}
.lt-hero>.lt-wrap{position:static}
.lt-hero__grid{display:grid;grid-template-columns:minmax(0,54%) minmax(0,1fr);align-items:center}
.lt-hero__text{position:relative;z-index:2;padding:40px 0 16px}
.lt-hero .lt-eyebrow{letter-spacing:.12em;margin-bottom:16px!important}
.lt-hero h1{font-size:clamp(32px,4.5cqi,56px)!important;font-weight:800!important;letter-spacing:-.03em!important;line-height:1.04!important;margin:0 0 20px!important}
.lt-hero__desc{font-size:18px;margin:0 0 30px!important;max-width:540px;color:var(--ink)}
.lt-hero__media{position:absolute;top:0;bottom:0;right:0;width:50%;z-index:0}
.lt-hero__media .lt-img{border-radius:0;height:100%;aspect-ratio:auto!important;-webkit-mask-image:linear-gradient(90deg,transparent 0%,#000 26%);mask-image:linear-gradient(90deg,transparent 0%,#000 26%)}
.lt-facts{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));background:#fff;border-radius:14px;box-shadow:0 18px 40px -22px rgba(20,36,58,.45);border:1px solid var(--line);padding:22px 12px;position:relative;z-index:3}
.lt-page .lt-facts{margin:44px 0 20px}
.lt-facts li{--c:var(--o);display:flex;align-items:center;gap:12px;padding:6px 18px;border-left:1px solid var(--line);font-weight:700;color:var(--n);font-size:15px;line-height:1.3}
.lt-facts li:first-child{border-left:0}
.lt-facts svg{width:30px;height:30px;color:var(--c);flex:none}

/* 2 ABOUT: definition left, "also known as" card right */
.lt-about__top{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:32px;align-items:center;margin-bottom:26px}
.lt-about__top .lt-head{padding-right:0;margin-bottom:0}
.lt-known{--c:var(--t);position:relative;background:#fff;border:1px solid var(--line);border-radius:16px;padding:20px 22px 14px;box-shadow:0 14px 30px -22px rgba(20,36,58,.5)}
.lt-known::before{content:"";position:absolute;left:22px;right:22px;top:0;height:4px;border-radius:0 0 4px 4px;background:linear-gradient(90deg,var(--t),var(--b),var(--o),var(--p),var(--a))}
.lt-known__label{display:flex;align-items:center;gap:10px;font-family:'Outfit',sans-serif;font-weight:700;font-size:17px;color:var(--n);margin:4px 0 8px!important}
.lt-known__label svg{width:24px;height:24px;color:var(--t)}
.lt-known li{display:flex;align-items:center;gap:12px;padding:9px 0;border-top:1.5px dotted #D5CEC3;font-weight:700;font-size:15px;color:var(--n)}
.lt-known li:first-child{border-top:0}
.lt-known li b{--c:var(--o);display:inline-flex;align-items:center;justify-content:center;width:28px;height:28px;border-radius:8px;background:color-mix(in srgb,var(--c) 14%,#fff);color:var(--c);font-family:'Outfit',sans-serif;font-size:15px;flex:none}
.lt-about__card{padding:24px 24px 64px}
.lt-about__card .lt-card__top{display:flex;align-items:center;gap:14px;margin-bottom:14px}
.lt-about__card h3{margin:0;font-size:21px}

/* 3 FRAMEWORK */
.lt-steps{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:44px 20px}
.lt-page .lt-steps{padding-top:22px}
.lt-step{--c:var(--o);text-align:center;padding:30px 16px 20px}
.lt-step::before{content:"";position:absolute;top:-28px;left:50%;width:12px;height:12px;margin-left:-6px;border-radius:50%;background:var(--c);z-index:1}
.lt-step::after{content:"";position:absolute;top:-23px;left:-11px;right:-11px;border-top:2px dotted #B8C2CC}
.lt-step .lt-num{position:absolute;left:14px;top:-18px}
.lt-step>svg{width:40px;height:40px;color:var(--c);margin:0 auto 10px}
.lt-step h3{font-size:17px;line-height:1.25;margin-bottom:6px}
.lt-step p{font-size:14px;line-height:1.5}

/* 4 AGENDA: a timeline track (no cards, unlike the framework) + one segmented duration panel */
.lt-tl{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:0 20px;position:relative}
.lt-page .lt-tl{margin:8px 0 32px}
.lt-tl::before{content:"";position:absolute;left:10%;right:10%;top:30px;height:4px;border-radius:4px;background:linear-gradient(90deg,var(--o),var(--t),var(--b),var(--a),var(--p))}
.lt-tl li{--c:var(--o);position:relative;text-align:center}
.lt-tl__ic{width:64px;height:64px;border-radius:50%;background:var(--c);color:#fff;display:flex;align-items:center;justify-content:center;margin:0 auto 14px;position:relative;z-index:1;box-shadow:0 0 0 7px var(--cream),0 12px 24px -12px color-mix(in srgb,var(--c) 80%,transparent)}
.lt-tl__ic svg{width:30px;height:30px}
.lt-tl__step{display:block;font-size:11.5px;font-weight:800;letter-spacing:.16em;text-transform:uppercase;color:var(--c);margin-bottom:2px}
.lt-tl h3{font-size:20px;margin-bottom:6px}
.lt-tl p{font-size:14.5px;line-height:1.5;max-width:220px;margin:0 auto}
.lt-dpanel{background:#fff;border:1px solid var(--line);border-radius:18px;padding:22px 24px 24px;box-shadow:0 18px 40px -26px rgba(20,36,58,.5)}
.lt-dpanel__head{display:flex;align-items:center;gap:16px;padding-bottom:18px;margin-bottom:6px;border-bottom:1.5px dashed var(--line)}
.lt-dpanel__head h3{font-size:21px;margin-bottom:2px}
.lt-dpanel__head p{font-size:15px}
.lt-dgrid{display:grid;grid-template-columns:repeat(5,minmax(0,1fr))}
.lt-dcol{--c:var(--o);position:relative;padding:20px 18px 16px;border-left:1px solid var(--line)}
.lt-dcol:first-child{border-left:0}
.lt-dcol__min{display:block;font-family:'Outfit',sans-serif;font-weight:800;font-size:44px;line-height:1;letter-spacing:-.03em;color:var(--c);margin-bottom:10px}
.lt-dcol__min small{font-size:14px;font-weight:700;letter-spacing:.06em;margin-left:4px;color:var(--ink);text-transform:uppercase}
.lt-dcol h4{font-size:17px;margin-bottom:4px}
.lt-dcol p{font-size:14px;line-height:1.45}
.lt-dcol--pop{background:color-mix(in srgb,var(--o) 8%,#fff);border-radius:12px;border-left-color:transparent;box-shadow:inset 0 4px 0 var(--o)}
.lt-dcol--pop+.lt-dcol{border-left-color:transparent}
.lt-pop{position:absolute;top:14px;right:12px;background:var(--o);color:#fff;font-size:10.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;padding:3px 9px;border-radius:20px}

/* 5 AUDIENCE */
.lt-aud{text-align:center;padding:24px 16px}
.lt-aud>svg{width:46px;height:46px;color:var(--c);margin:0 auto 12px}
.lt-aud h3{font-size:18px;line-height:1.25}
.lt-aud p{font-size:14.5px;line-height:1.5}

/* 6 WORKPLACE */
.lt-wp{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:24px;align-items:stretch}
.lt-wp__photo{position:relative;min-height:380px;margin-left:calc(-1 * max(24px,(100cqi - 1200px)/2 + 24px))}
.lt-wp__photo .lt-img{position:absolute;inset:0;height:100%;aspect-ratio:auto!important;border-radius:0 16px 16px 0}
.lt-wp__cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;align-content:center}
.lt-sit{display:flex;gap:14px;align-items:flex-start;padding:18px}
.lt-sit h3{font-size:17px;margin-bottom:4px;line-height:1.25}
.lt-sit p{font-size:14px;line-height:1.5}

/* 7 DELIVERY (dark navy band) */
.lt-dark{background:var(--band);color:#DCE3EC}
.lt-dark .lt-h2,.lt-dark .lt-eyebrow{color:#fff!important}
.lt-dark .lt-intro{color:#DCE3EC}
.lt-dark .lt-card{color:var(--ink)}
.lt-del__top{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:28px;align-items:center;margin-bottom:26px}
.lt-del__top .lt-head{margin-bottom:0;padding-right:0}
.lt-del__top .lt-deco{display:none}
.lt-del__photo .lt-img{box-shadow:0 20px 40px -20px rgba(0,0,0,.6)}
.lt-modes{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.lt-mode{padding:22px 22px 60px;border:0;background:color-mix(in srgb,var(--c) 11%,#fff)}
.lt-mode__top{display:flex;align-items:center;gap:14px;margin-bottom:12px}
.lt-mode h3{font-size:24px;margin:0}
.lt-mode>p{font-size:15.5px}
.lt-mode .lt-ticks{margin-top:10px}
.lt-strip{display:flex;flex-wrap:wrap;justify-content:center;gap:12px 40px;border:1px solid rgba(255,255,255,.18);border-radius:12px;padding:14px 24px;margin-top:22px;font-weight:700;color:#fff}
.lt-strip span{display:flex;align-items:center;gap:10px}
.lt-strip svg{width:22px;height:22px;color:#F2B48F}

/* 8 CUSTOMISE */
.lt-opts{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:18px}
.lt-opt{grid-column:span 2;display:flex;gap:16px;align-items:flex-start;padding:22px 22px 54px}
.lt-opt:nth-child(4),.lt-opt:nth-child(5){grid-column:span 3}
.lt-opt h3{font-size:19px;margin-bottom:6px;line-height:1.2}
.lt-opt p{font-size:14.5px;line-height:1.5}

/* 9 LOCATIONS */
.lt-loc{display:grid;grid-template-columns:minmax(0,.85fr) minmax(0,1.15fr);gap:28px;align-items:center}
.lt-loc .lt-head{padding-right:0}
.lt-loc .lt-deco{display:none}
.lt-loc__how li{display:flex;gap:12px;align-items:center;margin-bottom:12px;font-weight:600;color:var(--n)}
.lt-loc__how .lt-ic{width:38px;height:38px}.lt-loc__how .lt-ic svg{width:19px;height:19px}
.lt-mapwrap{position:relative}
.lt-map{width:100%;height:auto;max-width:560px;margin:0 auto;display:block;overflow:visible}
.lt-map text{font-family:'Nunito Sans',Arial,sans-serif;font-size:14px;font-weight:800;fill:#14243A;paint-order:stroke;stroke:#fff;stroke-width:4px;stroke-linejoin:round}
.lt-regions{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:14px;margin-top:22px}
.lt-region{text-align:center;padding:18px 12px}
.lt-region .lt-ic{margin:0 auto 10px}
.lt-region h3{font-size:16px;line-height:1.25;margin-bottom:4px}
.lt-region p{font-size:14px;line-height:1.4}

/* 10 RELATED */
.lt-rel{display:flex;flex-direction:column;color:inherit;padding:0;overflow:hidden;background:#fff}
.lt-rel__top{position:relative;background:color-mix(in srgb,var(--c) 12%,#fff);padding:20px 22px 18px;min-height:150px;overflow:hidden}
.lt-rel__top .lt-ic{margin-bottom:12px}
.lt-rel h3{font-size:22px;max-width:70%;position:relative;z-index:1}
.lt-rel__u{display:block;width:34px;height:3px;border-radius:2px;background:var(--c);margin-top:10px}
.lt-rel__big{position:absolute;right:-8px;bottom:-14px;width:120px;height:120px;color:var(--c);opacity:.16;transition:opacity .35s ease,transform .35s cubic-bezier(.2,.7,.2,1)}
.lt-rel__big svg{width:100%;height:100%}
.lt-rel:hover .lt-rel__big{opacity:.24;transform:translateY(-3px)}
.lt-rel__body{padding:16px 22px 20px;display:flex;flex-direction:column;gap:8px;flex:1}
.lt-rel__body p{font-size:15px}
.lt-rel__more{display:inline-flex;align-items:center;gap:6px;font-weight:800;color:var(--o);font-size:15px;margin-top:auto}
.lt-rel__more svg{width:16px;height:16px;transition:transform .2s}
.lt-rel:hover .lt-rel__more svg{transform:translateX(3px)}

/* 11 FAQ */
.lt-faqs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;align-items:start}
.lt-faqcol{display:grid;gap:12px}
.lt-faq{--c:var(--o);background:#fff;border:1px solid var(--line);border-radius:12px;transition:box-shadow .2s,border-color .2s}
.lt-faq[open]{border-color:color-mix(in srgb,var(--c) 40%,#fff);box-shadow:0 12px 28px -18px color-mix(in srgb,var(--c) 70%,transparent)}
.lt-faq summary{display:flex;align-items:center;gap:14px;padding:14px 16px;cursor:pointer;list-style:none}
.lt-faq summary::-webkit-details-marker{display:none}
.lt-faq summary::marker{content:""}
.lt-faq .lt-num{width:34px;height:34px;font-size:15px;box-shadow:none}
.lt-faq__q{font-weight:700;font-size:16px;color:var(--n);line-height:1.35;flex:1}
.lt-faq summary>svg{width:20px;height:20px;color:var(--n);flex:none;transition:transform .25s}
.lt-faq[open] summary>svg{transform:rotate(180deg)}
.lt-faq__a{margin:0 14px 14px;padding:12px 16px;border-radius:10px;background:color-mix(in srgb,var(--c) 8%,#fff);font-size:15px}

/* 12 CTA */
.lt-cta{padding:0;background:linear-gradient(180deg,#F2F7F7 0%,var(--sky) 100%)}
.lt-cta__grid{display:grid;grid-template-columns:minmax(0,58%) minmax(0,1fr);align-items:center;position:relative;min-height:340px}
.lt-cta__text{padding:44px 24px 44px max(24px,calc((100cqi - 1200px)/2 + 24px));position:relative;z-index:2}
.lt-cta .lt-head{padding-right:0;margin-bottom:0}
.lt-cta .lt-deco{display:none}
.lt-cta .lt-intro{margin-bottom:24px!important}
.lt-cta__photo{position:absolute;top:0;bottom:0;right:0;width:46%;z-index:0}
.lt-cta__photo .lt-img{border-radius:0;height:100%;aspect-ratio:auto!important;-webkit-mask-image:linear-gradient(90deg,transparent 0%,#000 32%);mask-image:linear-gradient(90deg,transparent 0%,#000 32%)}

/* 13 CONTACT: promises row, then form + a full-height help panel (no whitespace beside the form) */
.lt-promises{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-bottom:20px}
.lt-promise{display:flex;gap:16px;align-items:center;padding:18px 20px}
.lt-promise h3{font-size:19px;margin-bottom:2px}
.lt-promise p{font-size:14.5px;line-height:1.45}
.lt-ct{display:grid;grid-template-columns:minmax(0,1.6fr) minmax(0,1fr);gap:20px;align-items:stretch}
.lt-form{padding:28px 28px 24px}
.lt-help{--c:var(--p);display:flex;flex-direction:column;padding:26px 24px 22px;background:linear-gradient(180deg,color-mix(in srgb,var(--p) 9%,#fff) 0%,#fff 70%);border-color:color-mix(in srgb,var(--p) 20%,#fff)}
.lt-help>h3{font-size:24px;margin-bottom:6px}
.lt-help>p{font-size:15px;margin-bottom:16px!important}
.lt-help li{display:flex;gap:12px;align-items:flex-start;margin-bottom:14px;font-size:14.5px;line-height:1.45}
.lt-help li .lt-ic{width:38px;height:38px}.lt-help li .lt-ic svg{width:19px;height:19px}
.lt-help li strong{display:block;color:var(--n);font-size:15.5px}
.lt-help__direct{display:grid;gap:8px;padding:14px 0;margin-top:4px;border-top:1.5px dashed var(--line);border-bottom:1.5px dashed var(--line)}
.lt-help__direct a{display:inline-flex;align-items:center;gap:10px;font-weight:800;color:var(--o)!important;font-size:15.5px}
.lt-help__direct a:hover{color:var(--o2)!important}
.lt-help__direct svg{width:20px;height:20px}
.lt-help__map{flex:1;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:10px;padding-top:16px;text-align:center}
.lt-help__map svg{width:100%;max-width:250px;height:auto;overflow:visible}
.lt-help__map text{font-family:'Nunito Sans',Arial,sans-serif;font-weight:800;font-size:30px;fill:#14243A;paint-order:stroke;stroke:#fff;stroke-width:8px;stroke-linejoin:round}
.lt-help__map p{display:flex;gap:8px;align-items:flex-start;font-size:14.5px;font-weight:700;color:var(--n);line-height:1.45;max-width:280px;text-align:left}
.lt-help__map p svg{width:22px;height:22px;color:var(--p);flex:none}
.lt-privacy{font-size:13px;color:var(--mut);margin:14px 0 0!important}
.lt-privacy a{color:var(--o);text-decoration:underline!important}
/* Forminator (form 84427), structure from rules/reference/seychelles-form.css, Pakistan palette */
.lt-page .lt-form .forminator-ui.forminator-custom-form{margin:0!important;padding:0!important;background:none!important;border:0!important}
.lt-page .lt-form .forminator-ui .forminator-row{margin:0 -8px 16px!important}
.lt-page .lt-form .forminator-ui .forminator-col{padding:0 8px!important}
.lt-page .lt-form .forminator-ui .forminator-row-last{margin-bottom:0!important}
.lt-page .lt-form .forminator-ui .forminator-label{display:block!important;font-size:14px!important;font-weight:800!important;color:var(--n)!important;margin:0 0 6px!important;line-height:1.3!important;font-family:'Nunito Sans',sans-serif!important}
.lt-page .lt-form .forminator-ui .forminator-required{color:#C8372D!important}
.lt-page .lt-form .forminator-ui input.forminator-input,.lt-page .lt-form .forminator-ui textarea.forminator-textarea{width:100%!important;height:48px!important;border:1px solid #D9D4CB!important;border-radius:8px!important;background:#fff!important;padding:0 14px!important;font-size:15px!important;color:var(--n)!important;font-family:'Nunito Sans',sans-serif!important;box-shadow:none!important;transition:border-color .2s,box-shadow .2s}
.lt-page .lt-form .forminator-ui textarea.forminator-textarea{height:auto!important;min-height:140px!important;padding:12px 14px!important;resize:vertical}
.lt-page .lt-form .forminator-ui input.forminator-input:focus,.lt-page .lt-form .forminator-ui textarea.forminator-textarea:focus{border-color:var(--o)!important;box-shadow:0 0 0 3px rgba(210,97,46,.16)!important;outline:0!important}
.lt-page .lt-form .forminator-ui .iti{display:block!important;width:100%!important}
.lt-page .lt-form .forminator-ui .iti input[type=text],.lt-page .lt-form .forminator-ui .iti input[type=tel]{padding-left:92px!important}
.lt-page .lt-form .forminator-ui .forminator-description{margin-top:4px!important;font-size:12.5px!important;color:var(--mut)!important}
.lt-page .lt-form .forminator-ui .forminator-field-textarea .forminator-description{display:none!important}
.lt-page .lt-form .forminator-ui .forminator-error-message{margin-top:4px!important;padding:0!important;background:none!important;font-size:12.5px!important;color:#C8372D!important}
.lt-page .lt-form .forminator-ui .forminator-has_error .forminator-input,.lt-page .lt-form .forminator-ui .forminator-has_error textarea,.lt-page .lt-form .forminator-ui .forminator-has_error .select2-selection{border-color:#C8372D!important}
.lt-page .lt-form .forminator-ui .forminator-response-message{margin:0 0 14px!important;border-radius:8px!important;font-size:14px!important}
.lt-page .lt-form .forminator-ui .select2-container{width:100%!important}
.lt-page .lt-form .forminator-ui .select2-selection{height:48px!important;border:1px solid #D9D4CB!important;border-radius:8px!important;background:#fff!important;display:flex!important;align-items:center}
.lt-page .lt-form .forminator-ui .select2-selection__rendered{padding:0 14px!important;font-size:15px!important;color:var(--n)!important;line-height:46px!important}
.lt-page .lt-form .forminator-ui .forminator-checkbox__label,.lt-page .lt-form .forminator-ui .forminator-checkbox__label p{font-size:14px!important;color:var(--ink)!important;line-height:1.45!important;margin:0!important}
.lt-page .lt-form .forminator-ui .forminator-checkbox__label{margin:0 0 0 10px!important}
.lt-page .lt-form .forminator-ui .forminator-checkbox-box{border-color:var(--o)!important}
.lt-page .lt-form .forminator-ui .forminator-button-submit,.lt-page .lt-form .forminator-ui .forminator-button-submit:focus{display:flex!important;align-items:center;justify-content:center;width:100%!important;height:54px!important;margin:6px 0 0!important;background:var(--o)!important;color:#fff!important;border:0!important;border-radius:8px!important;padding:0 16px!important;font-size:18px!important;font-weight:700!important;font-family:'Outfit',sans-serif!important;box-shadow:0 12px 24px -14px rgba(210,97,46,.9)!important;cursor:pointer;transition:background .2s}
.lt-page .lt-form .forminator-ui .forminator-button-submit:hover{background:var(--o2)!important}
.lt-page .lt-form .forminator-ui .forminator-button-submit::after{content:"\2192";margin-left:12px;font-size:20px}
.lt-page .lt-form .forminator-module-edit-link{display:none!important}
.lt-page .lt-form .forminator-g-recaptcha iframe{width:304px!important;max-width:none!important}
@container lt (max-width:420px){.lt-page .lt-form .forminator-g-recaptcha{transform:scale(.84);transform-origin:0 0;width:256px!important;height:66px!important;overflow:visible!important;margin-bottom:0}}

/* FOOTER (rules/footer.md) */
.lt-footer{background:#fff;border-top:1px solid var(--line);padding:24px 0}
.lt-fgrid{display:grid;grid-template-columns:1.25fr 1fr 1.1fr 1.15fr}
.lt-fcol{padding:20px 28px;border-left:1px solid var(--line)}
.lt-fcol:first-child{border-left:0;padding-left:0}
.lt-fcol h3{font-size:18px;letter-spacing:0;margin-bottom:16px}
.lt-fcol p,.lt-fcol li{font-size:15px;color:#5D6475;line-height:1.6}
.lt-fcol li{margin-bottom:8px}
.lt-fcol a{color:#5D6475}
.lt-fcol a:hover{color:var(--o)}
.lt-logo{display:flex;align-items:center;gap:12px;margin-bottom:16px}
.lt-logo img{width:54px;height:54px;object-fit:contain}
.lt-logo b{display:block;font-family:'Outfit',sans-serif;font-size:24px;letter-spacing:.04em;color:var(--n);line-height:1}
.lt-logo span{display:block;font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:var(--o);font-weight:700;margin-top:4px}
.lt-social{display:flex;gap:10px;margin-top:10px}
.lt-social a{width:40px;height:40px;border-radius:8px;background:var(--o);color:#fff!important;display:inline-flex;align-items:center;justify-content:center}
.lt-social a:hover{background:var(--o2)}
.lt-social svg{width:19px;height:19px}
.lt-fcol .lt-more{color:var(--o);font-weight:800}
.lt-fcontact li{display:flex;gap:12px;align-items:flex-start}
.lt-fcontact svg{width:20px;height:20px;color:var(--o);flex:none;margin-top:3px}

/* RESPONSIVE (container queries: left side header) */
/* page column is ~1095px at a 1440px window (left side header): keep 5 across down to 1000px */
@container lt (max-width:1000px){
 .lt-steps{grid-template-columns:repeat(2,minmax(0,1fr))}
 /* 5-item rows become an even, centred 3 + 2 */
 .lt-regions,.lt-g5,.lt-facts{grid-template-columns:repeat(6,minmax(0,1fr))}
 .lt-regions>*,.lt-g5>*,.lt-facts>*{grid-column:span 2}
 .lt-regions>:nth-child(4),.lt-g5>:nth-child(4),.lt-facts>:nth-child(4){grid-column:2/span 2}
 .lt-dcol{padding:18px 14px 14px}.lt-dcol__min{font-size:36px}
 .lt-facts{row-gap:14px}
 .lt-facts li:nth-child(4){border-left:0}
 }
@container lt (max-width:900px){
 .lt-head{padding-right:0}
 .lt-deco, .lt-hero__grid{grid-template-columns:1fr}
 .lt-hero__media{position:relative;width:100%;top:auto;bottom:auto;margin-top:6px}
 .lt-hero__media .lt-img{border-radius:16px;height:auto;aspect-ratio:4/3!important;-webkit-mask-image:none;mask-image:none}
 .lt-g3{grid-template-columns:repeat(2,minmax(0,1fr))}
 .lt-g3>:last-child:nth-child(odd){grid-column:1/-1}
 .lt-wp,.lt-del__top,.lt-loc,.lt-ct{grid-template-columns:minmax(0,1fr)}
 .lt-wp__photo{margin-left:0;min-height:0}
 .lt-wp__photo .lt-img{position:relative;inset:auto;height:auto;aspect-ratio:4/3!important;border-radius:16px}
 .lt-modes{grid-template-columns:1fr;max-width:620px}
 .lt-opts{grid-template-columns:repeat(2,minmax(0,1fr))}
 .lt-opt,.lt-opt:nth-child(4),.lt-opt:nth-child(5){grid-column:auto}
 .lt-opt:nth-child(5){grid-column:1/-1}
 .lt-cta__grid{grid-template-columns:1fr;min-height:0}
 .lt-cta__photo{position:relative;width:100%;height:320px}
 .lt-cta__photo .lt-img{-webkit-mask-image:linear-gradient(180deg,transparent 0%,#000 30%);mask-image:linear-gradient(180deg,transparent 0%,#000 30%)}
 .lt-cta__text{padding:36px 24px 20px}
 .lt-faqs{grid-template-columns:1fr}
 .lt-about__top{grid-template-columns:1fr;gap:20px}
 /* agenda timeline turns vertical; durations become rows */
 .lt-tl{grid-template-columns:1fr;gap:22px}
 .lt-tl::before{left:30px;right:auto;top:10px;bottom:10px;width:4px;height:auto;background:linear-gradient(180deg,var(--o),var(--t),var(--b),var(--a),var(--p))}
 .lt-tl li{text-align:left;padding-left:84px;min-height:64px}
 .lt-tl__ic{position:absolute;left:0;top:0;margin:0}
 .lt-tl p{max-width:none;margin:0}
 .lt-dgrid{grid-template-columns:1fr}
 .lt-dcol{display:grid;grid-template-columns:110px minmax(0,1fr);column-gap:14px;align-items:center;border-left:0;border-top:1px solid var(--line);padding:16px 12px}
 .lt-dcol:first-child,.lt-dcol--pop+.lt-dcol{border-top-color:transparent}
 .lt-dcol__min{grid-row:span 2;margin:0}
 .lt-dcol--pop{box-shadow:inset 4px 0 0 var(--o)}
 .lt-pop{position:static;justify-self:start;grid-column:2;margin-bottom:4px}
 .lt-fgrid{grid-template-columns:repeat(2,minmax(0,1fr))}
 .lt-fcol:nth-child(3){border-left:0;padding-left:0}
 .lt-fcol:nth-child(n+3){border-top:1px solid var(--line)}
}
@container lt (max-width:640px){
 .lt-wrap{padding:0 18px}
 .lt-facts{grid-template-columns:1fr;row-gap:0;padding:6px 16px}
 .lt-facts li{border-left:0;border-top:1px solid var(--line);padding:12px 0}
 .lt-facts li:first-child{border-top:0}
 .lt-btns{flex-wrap:wrap}
 .lt-btns .lt-btn{flex:1 1 100%}
 .lt-btn{white-space:normal;text-align:center}
 .lt-g2,.lt-g3,.lt-g5,.lt-steps,.lt-wp__cards,.lt-opts,.lt-regions,.lt-promises{grid-template-columns:1fr}
 .lt-g3>:last-child:nth-child(odd),.lt-opt:nth-child(5){grid-column:auto}
 .lt-regions>*,.lt-g5>*,.lt-facts>*{grid-column:auto!important}
 .lt-step::after{display:none}
 .lt-dcol{grid-template-columns:84px minmax(0,1fr)}.lt-dcol__min{font-size:32px}
 .lt-dpanel{padding:18px 16px}
 .lt-help{padding:22px 18px}
 .lt-band{flex-direction:column;align-items:flex-start;padding:20px}
 .lt-band__txt{border-left:0;padding-left:0}
 .lt-band .lt-btn{width:100%}
 .lt-map{width:calc(100% + 36px);max-width:none;margin:0 -18px}
 .lt-fgrid{grid-template-columns:1fr}
 .lt-fcol{border-left:0!important;padding:18px 0!important;border-top:1px solid var(--line)}
 .lt-fcol:first-child{border-top:0}
 .lt-form{padding:22px 18px}
}
@media (prefers-reduced-motion:reduce){.lt-page *{transition:none!important;scroll-behavior:auto!important}}
"""

# ---------------------------------------------------------------- sections
H = []

# 1 HERO
facts = [("clock", "o", "30–120 Minutes"), ("laptop", "b", "Onsite / Virtual / Hybrid"), ("users", "t", "All Employee Levels"),
         ("gear", "p", "Customisable"), ("pin", "a", "Delivered Across Pakistan")]
H.append(f'''<section id="lt-hero" class="lt-section lt-hero">
<div class="lt-wrap"><div class="lt-hero__grid"><div class="lt-hero__text">
<p class="lt-eyebrow c-o">Corporate Lunch Talk · Networking Confidence</p>
<h1>10 Ways to Overcome a Fear of Networking Lunch Talk in Pakistan</h1>
<p class="lt-hero__desc">A practical corporate lunch talk that helps teams in Pakistan replace networking nerves with confident, natural conversations and lasting professional connections.</p>
<div class="lt-btns"><a class="lt-btn lt-btn--solid" href="#lt-contact">Request This Lunch Talk {I("arrow")}</a>{ext(HUB, "Browse Lunch Talk Topics", "lt-btn lt-btn--outline")}</div>
</div><div class="lt-hero__media">{img("IMG-01", "4/3", FIN["hero"], 84432, 1600, 1200, hero=True, pos="58% 32%", alt="Pakistani professionals chatting confidently at a business networking lunch in a modern Lahore venue")}</div></div>
<ul class="lt-facts">{"".join(f'<li class="c-{c}">{I(ic)}<span>{t}</span></li>' for ic, c, t in facts)}</ul>
</div></section>''')

# 2 ABOUT
known = [("t", "Networking Confidence"), ("b", "Confident Business Networking"), ("o", "Overcoming Networking Nervousness"),
         ("p", "Professional Networking Skills"), ("a", "Networking Without Pressure")]
cards2 = [("chart", "t", "users", "Why It Matters", ["Relationships, visibility and opportunities start with conversations", "Opens doors to clients, partners and mentors", "Strengthens your professional reputation", "Makes events and business lunches worth the time"]),
          ("headbulb", "o", "signpost", "What Gets in the Way", ["Overthinking and fear of rejection", "Awkward openings and silences", "Not knowing how to join or leave a group", "Contacts that go cold after the first meeting"]),
          ("diamond", "b", "seedling", "What Participants Take Away", ["A calm, natural self-introduction", "Easy conversation starters and questions", "Confident body language", "Simple follow-up habits that build lasting relationships"])]
H.append(f'''<section id="lt-about" class="lt-section lt-bg-peach">
<div class="lt-wrap">
<div class="lt-about__top">{head("About this lunch talk", "What This Lunch Talk Is Really About", "Fear of networking is the knot of nerves many professionals feel before meeting new people, starting conversations and presenting themselves. In Pakistan's relationship-led business culture, where introductions, business lunches and events in Karachi, Lahore and Islamabad open doors to clients, partners and careers, overcoming it is a practical workplace skill, not a personality trait.", "t", motif=False)}
<aside class="lt-known"><p class="lt-known__label">{I("chats")}Also commonly known as</p><ul>{"".join(f'<li><b class="c-{c}">#</b>{t}</li>' for c, t in known)}</ul></aside></div>
<div class="lt-grid lt-g3">{"".join(f'<div class="lt-card lt-tinted lt-hover lt-about__card c-{c}"><div class="lt-card__top"><span class="lt-ic">{I(ic)}</span><h3>{t}</h3></div><ul class="lt-bul">{"".join(f"<li>{x}</li>" for x in pts)}</ul><span class="lt-ghost">{I(gh)}</span></div>' for ic, c, gh, t, pts in cards2)}</div>
</div></section>''')

# 3 FRAMEWORK (order: section-map answer 1)
steps = [("brain", "Understand Networking Anxiety", "See where networking nerves come from, so they stop running the room."),
         ("lotus", "Manage Anxiety in the Moment", "Simple breathing and focus techniques to stay calm and present."),
         ("shield", "Build Confidence and Self-Assurance", "Shift your mindset and prepare, so you walk in ready."),
         ("target", "Set Clear Networking Goals", "Decide who to meet and why, so every event has a purpose."),
         ("chats", "Master the Art of Small Talk", "Open easy conversations and break the ice without a script."),
         ("body", "Use Confident Body Language", "Posture, eye contact and listening that signal confidence."),
         ("globe", "Navigate Cultural Etiquette", "Respect the greetings, titles and norms of networking in Pakistan."),
         ("handshake", "Develop Authentic Connections", "Build genuine relationships that go beyond the business card."),
         ("send", "Follow Up Effectively", "Turn a good first meeting into a lasting professional relationship."),
         ("rising", "Keep Networking Growing", "Treat networking as an ongoing habit of curiosity and growth.")]
H.append(f'''<section id="lt-framework" class="lt-section lt-bg-sky">
<div class="lt-wrap">
{head("Our framework", "10 Ways to Overcome a Fear of Networking", "Ten practical shifts that take your people from networking nerves to confident, genuine connections, at business lunches, events and online.", "p")}
<ol class="lt-steps">{"".join(f'<li class="lt-card lt-hover lt-step c-{ROT[i % 5]}"><span class="lt-num">{i + 1}</span>{I(ic)}<h3>{t}</h3><p>{d}</p></li>' for i, (ic, t, d) in enumerate(steps))}</ol>
</div></section>''')

# 4 AGENDA
flow = [("cup", "Open", "Arrive and reset: what makes networking feel uncomfortable?"),
        ("headbulb", "Understand", "Move from performing to having useful conversations."),
        ("chats", "Practise", "Introductions, easy questions and finding common ground."),
        ("users", "Discuss", "Real situations: joining a group, keeping a conversation going, leaving gracefully."),
        ("clipcheck", "Commit", "A personal action plan and simple follow-up habits.")]
durs = [("30", "Awareness Boost", "Why networking feels hard, plus three quick confidence wins. Suits busy teams."),
        ("45", "Explore and Discuss", "The 10 ways plus a short introduction exercise. Suits mixed teams."),
        ("60", "Apply and Practise", "Conversation starters and paired practice. Suits most teams."),
        ("90", "Deepen and Develop", "Practice rounds, body-language feedback and follow-up plans. Suits client-facing teams."),
        ("120", "Custom and Comprehensive", "A tailored workshop with personal networking plans. Suits leaders and sales teams.")]
H.append(f'''<section id="lt-agenda" class="lt-section lt-bg-cream">
<div class="lt-wrap">
{head("Flexible agenda. Practical learning.", "Flexible Agenda. Practical Learning.", "Choose 30, 45, 60, 90 or 120 minutes. Every option follows the same practical five-stage flow.", "t")}
<ol class="lt-tl">{"".join(f'<li class="c-{ROT[i]}"><span class="lt-tl__ic">{I(ic)}</span><span class="lt-tl__step">Stage {i + 1}</span><h3>{t}</h3><p>{d}</p></li>' for i, (ic, t, d) in enumerate(flow))}</ol>
<div class="lt-dpanel"><div class="lt-dpanel__head"><span class="lt-ic c-t">{I("clock")}</span><div><h3>Choose your duration</h3><p>Every length follows the same five stages; longer sessions add more practice and discussion.</p></div></div>
<div class="lt-dgrid">{"".join(f'<div class="lt-dcol lt-hover c-{ROT[i]}{" lt-dcol--pop" if m == "60" else ""}"><span class="lt-dcol__min">{m}<small>min</small></span>{"<span class=lt-pop>Most popular</span>" if m == "60" else ""}<div><h4>{n}</h4><p>{d}</p></div></div>' for i, (m, n, d) in enumerate(durs))}</div></div>
</div></section>''')

# 5 AUDIENCE
aud = [("userbag", "t", "Early-Career Professionals", "Build confidence in professional settings from the first job onwards."),
       ("handshake", "o", "Sales &amp; Client-Facing Teams", "Meet prospects, clients and partners more naturally."),
       ("users", "b", "Managers &amp; Emerging Leaders", "Build broader relationships across the organisation."),
       ("network", "p", "Project &amp; Cross-Functional Teams", "Connect beyond your immediate department."),
       ("calendar", "a", "Conference &amp; Event Participants", "Make better use of exhibitions, forums and professional events.")]
H.append(f'''<section id="lt-audience" class="lt-section">
<div class="lt-wrap">
{head("Who should attend", "Who Will Get the Most from This Session?", "Useful for anyone whose work depends on meeting people, from new joiners to senior leaders. No networking experience is needed.", "o")}
<div class="lt-grid lt-g5">{"".join(f'<div class="lt-card lt-tinted lt-hover lt-aud c-{c}">{I(ic)}<h3>{t}</h3><p>{d}</p></div>' for ic, c, t, d in aud)}</div>
</div></section>''')

# 6 WORKPLACE
sits = [("users", "t", "Industry Events &amp; Conferences", "Start conversations and move beyond introductions."),
        ("briefcase", "o", "Client Meetings", "Build rapport before moving into business."),
        ("network", "b", "Internal Networking", "Build relationships outside your normal team."),
        ("toast", "p", "Business Functions &amp; Social Events", "Navigate informal professional conversations."),
        ("handshake", "a", "Partner &amp; Supplier Relationships", "Strengthen external professional connections."),
        ("mail", "b", "After the Event", "Follow up without sounding transactional or forced.")]
H.append(f'''<section id="lt-workplace" class="lt-section lt-bg-sky">
<div class="lt-wrap">
{head("Workplace application", "Turn Learning into Real Conversations", "Where your team will use these skills the week after the talk, wherever they meet people in Pakistan.", "b")}
<div class="lt-wp"><div class="lt-wp__photo">{img("IMG-02", "4/3", FIN["workplace"], 84433, 1600, 1067, pos="55% 30%", alt="A Pakistani professional introducing herself to new contacts over tea at an industry event in Karachi")}</div>
<div class="lt-wp__cards">{"".join(f'<div class="lt-card lt-tinted lt-hover lt-sit c-{c}"><span class="lt-ic lt-ic--sm">{I(ic)}</span><div><h3>{t}</h3><p>{d}</p></div></div>' for ic, c, t, d in sits)}</div></div>
{band("bulb", "t", "Want Real Workplace Examples?", "We build the practice around situations your team actually meets.", "See How We Tailor It", "#lt-customise")}
</div></section>''')

# 7 DELIVERY
modes = [("building", "t", "users", "Onsite", "Delivered at your workplace anywhere in Pakistan. Best when you want shared team interaction and organisation-specific scenarios.", ["Live practice in pairs and small groups", "Scenarios from your own workplace"]),
         ("laptop", "o", "wifi", "Virtual", "Live online. Good for dispersed teams and participants joining from different cities.", ["No travel or room booking", "Interactive breakout practice"]),
         ("users", "p", "users", "Hybrid", "Combine onsite and remote participants in one session. Useful for distributed organisations.", ["One shared experience", "Flexible for every location"])]
H.append(f'''<section id="lt-delivery" class="lt-section lt-dark">
<div class="lt-wrap">
<div class="lt-del__top">{head("Delivery options", "Choose How Your Team Joins", "The same practical, interactive session, delivered the way that suits your organisation: onsite, virtual or hybrid.", "a")}
<div class="lt-del__photo">{img("IMG-03", "16/10", FIN["delivery"], 84431, 1600, 1000, pos="50% 50%", alt="A trainer leading a networking lunch talk for a team in an Islamabad office, with remote colleagues joining on screen")}</div></div>
<div class="lt-modes">{"".join(f'<div class="lt-card lt-hover lt-mode c-{c}"><div class="lt-mode__top"><span class="lt-ic">{I(ic)}</span><h3>{t}</h3></div><p>{d}</p><ul class="lt-ticks">{"".join(f"<li>{I(chr(99) + chr(104) + chr(101) + chr(99) + chr(107))}<span>{b}</span></li>" for b in bs)}</ul><span class="lt-ghost">{I(gh)}</span></div>' for ic, c, gh, t, d, bs in modes)}</div>
<div class="lt-strip"><span>{I("briefcase")}Private corporate lunch talk</span><span>{I("calendar")}Flexible timing</span><span>{I("building")}Designed around your organisation</span></div>
</div></section>''')

# 8 CUSTOMISE
opts = [("target", "t", "chart", "Your Goals", "Confidence, introductions, relationship building, client networking and more."),
        ("users", "o", "users", "Your Audience", "Adapt language and complexity to participant roles and levels."),
        ("window", "b", "clipcheck", "Your Workplace Situations", "Practise with realistic networking scenarios from your organisation."),
        ("briefcase", "p", "building", "Your Industry Context", "Adapt examples and vocabulary to your sector."),
        ("sliders", "a", "chart", "Your Interaction Level", "Choose session length and a more presentation-led or practice-led format.")]
H.append(f'''<section id="lt-customise" class="lt-section lt-bg-cream">
<div class="lt-wrap">
{head("Customisable for you", "Built Around Your People", "We shape every session around your goals, your people and the situations they really face.", "t")}
<div class="lt-opts">{"".join(f'<div class="lt-card lt-tinted lt-hover lt-opt c-{c}"><span class="lt-ic">{I(ic)}</span><div><h3>{t}</h3><p>{d}</p></div><span class="lt-ghost">{I(gh)}</span></div>' for ic, c, gh, t, d in opts)}</div>
{band("bulb", "t", "Need Something More Specific?", "This lunch talk can connect into more customised corporate training, with deeper practice, additional topics or a tailored programme for your team.", "Explore Customisation Options", CUSTOM, external=True)}
</div></section>''')

# 9 LOCATIONS: accurate map (../map/pakistan-map.json: geoBoundaries + Nominatim)
MAP = json.load(open(os.path.join(HERE, "..", "map", "pakistan-map.json")))
LON0, LAT0, K = 60.6, 37.3, 33.0
CX = math.cos(math.radians(30.5))
def xy(lon, lat): return ((lon - LON0) * CX * K, (LAT0 - lat) * K)
def mpath(rings):
    out = []
    for r in rings:
        pts = [tuple(round(v) for v in xy(*p)) for p in r]
        s, (px, py) = [f"M{pts[0][0]},{pts[0][1]}"], pts[0]
        for x, y in pts[1:]:
            if (x, y) == (px, py): continue
            s.append(f"l{x - px},{y - py}"); px, py = x, y
        out.append("".join(s) + "z")
    return "".join(out)
MW = round((77.4 - LON0) * CX * K) + 20
MH = round((LAT0 - 23.5) * K) + 10
# label placement: side, extra dy (Islamabad/Rawalpindi and Lahore/Gujranwala/Faisalabad are close)
LBL = {"Peshawar": ("l", 0), "Islamabad": ("r", -6), "Rawalpindi": ("r", 10), "Gujranwala": ("r", 0), "Lahore": ("r", 4),
       "Faisalabad": ("l", 0), "Multan": ("r", 0), "Quetta": ("r", 0), "Karachi": ("l", 4), "Hyderabad": ("r", 0)}
def pmap():
    pins = []
    for name, (side, dy) in LBL.items():
        x, y = xy(*MAP["places"][name])
        tx, anchor = (x + 11, "start") if side == "r" else (x - 11, "end")
        pins.append(f'<path d="M{x:.1f},{y:.1f}c-1.5-4-6.4-7.4-6.4-12a6.4 6.4 0 0 1 12.8 0c0 4.6-4.9 8-6.4 12z" fill="#D2612E" stroke="#fff" stroke-width="1.4"/>'
                    f'<circle cx="{x:.1f}" cy="{y - 12:.1f}" r="2.4" fill="#fff"/>'
                    f'<text x="{tx:.1f}" y="{y - 7 + dy:.1f}" text-anchor="{anchor}">{name}</text>')
    return (f'<svg class="lt-map" viewBox="-10 -10 {MW + 20} {MH + 20}" role="img" aria-label="Map of Pakistan showing Karachi, Hyderabad, Quetta, Multan, Faisalabad, Lahore, Gujranwala, Islamabad, Rawalpindi and Peshawar">'
            f'<path d="{mpath(MAP["country"])}" fill="#DCEBE2" stroke="#8DB8A6" stroke-width="1.4" stroke-linejoin="round"/>'
            + "".join(f'<path d="{mpath(p["rings"])}" fill="none" stroke="#fff" stroke-width="1.2" stroke-linejoin="round"/>' for p in MAP["provinces"])
            + "".join(pins) + '</svg>')
REG = [("dome", "t", "Karachi &amp; Sindh", "Karachi, Hyderabad"),
       ("minar", "o", "Lahore &amp; Central Punjab", "Lahore, Faisalabad, Gujranwala"),
       ("mosque", "b", "Islamabad–Rawalpindi", "Islamabad, Rawalpindi"),
       ("fort", "p", "Khyber Pakhtunkhwa", "Peshawar"),
       ("mountain", "a", "South Punjab &amp; Balochistan", "Multan, Quetta")]
how = [("building", "t", "Onsite at your workplace"), ("pin", "o", "At a venue we arrange in your city"), ("laptop", "b", "Live online for remote teams")]
H.append(f'''<section id="lt-locations" class="lt-section lt-bg-sky">
<div class="lt-wrap">
<div class="lt-loc"><div>{head("Locations", "Lunch Talks Across Pakistan", "We deliver this lunch talk for organisations across major cities in Pakistan, both onsite at your workplace and online for remote teams.", "p")}
<ul class="lt-loc__how">{"".join(f'<li><span class="lt-ic c-{c}">{I(ic)}</span>{t}</li>' for ic, c, t in how)}</ul></div>
<div class="lt-mapwrap">{pmap()}</div></div>
<div class="lt-regions">{"".join(f'<div class="lt-card lt-tinted lt-hover lt-region c-{c}"><span class="lt-ic">{I(ic)}</span><h3>{t}</h3><p>{d}</p></div>' for ic, c, t, d in REG)}</div>
{band("pin", "o", "Ask About Delivery in Your Location", "Anywhere in Pakistan, onsite or online. Tell us where your team is based.", "Ask About Your Location", "#lt-contact")}
</div></section>''')

# 10 RELATED (decision 5: the template's Top 6, each linked to its own page; checked 2026-11-20)
rel = [("ear", "t", "Active Listening", "Listen fully and respond in ways that build trust.", "active-listening-lunch-talk-in-pakistan"),
       ("users", "a", "Body Language Basics", "Read and use non-verbal signals with confidence.", "body-language-basics-lunch-talk-in-pakistan"),
       ("chart", "b", "Assertiveness &amp; Self-Confidence", "Speak up clearly and respectfully at work.", "assertiveness-and-self-confidence-lunch-talk-in-pakistan"),
       ("board", "p", "Presentation Skills", "Present ideas with structure, clarity and presence.", "presentation-skills-lunchtime-talk-in-pakistan"),
       ("bulb", "o", "Innovation Lunch &amp; Learn", "Spark fresh ideas and creative problem-solving in teams.", "innovation-lunch-learn-talk-in-pakistan"),
       ("gear", "p", "Administrative Support", "Organise work, communicate clearly and support teams well.", "administrative-support-lunch-talk-in-pakistan")]
H.append(f'''<section id="lt-related" class="lt-section">
<div class="lt-wrap">
{head("Top 6 lunch talks", "Keep Building Better Connections", "Six popular lunch talks that build on networking confidence, each a practical session for teams in Pakistan.", "o")}
<div class="lt-grid lt-g3">{"".join(f'<a class="lt-card lt-hover lt-rel c-{c}" href="{SITE}/{u}/" target="_blank" rel="noopener"><div class="lt-rel__top"><span class="lt-ic">{I(ic)}</span><h3>{t}</h3><span class="lt-rel__u"></span><span class="lt-rel__big" aria-hidden="true">{I(ic)}</span></div><div class="lt-rel__body"><p>{d}</p><span class="lt-rel__more">View Lunch Talk {I("arrow")}</span></div></a>' for ic, c, t, d, u in rel)}</div>
{band("compass", "o", "Not Sure Which Topic Is Right for Your Team?", "Browse every lunch talk we deliver in Pakistan and find the right fit.", "Browse Lunch Talk Topics", HUB, external=True)}
</div></section>''')

# 11 FAQ (decision 3: FAQ before the CTA; answers = KTI's published answers, localised)
faqs = [("What is the 10 Ways to Overcome a Fear of Networking Lunch Talk?", "A practical, interactive lunch talk of 30 to 120 minutes that helps teams in Pakistan build networking confidence, start conversations more naturally and create stronger professional relationships."),
        ("What will participants learn?", "The 10 ways: understanding networking anxiety, managing anxiety in the moment, building confidence, setting clear networking goals, mastering small talk, using confident body language, navigating cultural etiquette in Pakistan, developing authentic connections, following up effectively and keeping networking growing as a habit."),
        ("Who is this lunch talk suitable for?", "All employees, at any level or department, including early-career professionals, sales and client-facing teams, managers and emerging leaders, project and cross-functional teams, and anyone attending conferences and events. No networking experience is needed, and the low-pressure approach suits quieter participants too."),
        ("What are the duration options?", "30, 45, 60, 90 or 120 minutes, with 60 minutes the most popular. Every format is interactive; the longer formats add more practice, discussion and action planning."),
        ("Can you deliver it onsite, virtually or in a hybrid format?", "Yes. We deliver at your workplace or an arranged venue in Pakistan, as a live virtual session, or as a hybrid session that brings onsite and online participants together."),
        ("Can the content be customised for our organisation?", "Yes. We tailor the session to your business objectives, your audience's level, examples from your industry, real scenarios from your workplace, and the session length and interaction level you choose."),
        ("What is the ideal group size, and can you run multiple sessions?", "We run the talk for small teams and large groups, onsite or virtual. Smaller groups allow more practice, and for larger teams we can run several sessions so every group stays interactive. Tell us your numbers and we will suggest a schedule."),
        ("Can you deliver outside Karachi, Lahore and Islamabad?", "Yes. We deliver across Pakistan, including Karachi, Hyderabad, Lahore, Faisalabad, Gujranwala, Islamabad, Rawalpindi, Peshawar, Multan and Quetta, subject to logistics. Live virtual sessions reach teams anywhere in Pakistan."),
        ("How far in advance should we book?", "As early as you can, especially for onsite sessions, specific dates or sessions outside the main cities. Send an enquiry with your preferred dates and we will confirm availability."),
        ("How do we request a proposal?", 'Use the enquiry form below or email <a href="mailto:contact@knowlesti.sg" style="color:#D2612E;font-weight:800">contact@knowlesti.sg</a>, and tell us your team size, preferred format and session length. We will reply within one working day with a recommended setup.')]
def faq(i, q, a): return f'<details class="lt-faq c-{ROT[(i - 1) % 5]}" name="lt-faq"><summary><span class="lt-num">{i}</span><span class="lt-faq__q">{q}</span>{I("chev")}</summary><div class="lt-faq__a"><p>{a}</p></div></details>'
H.append(f'''<section id="lt-faq" class="lt-section lt-bg-peach">
<div class="lt-wrap">
{head("FAQ", "Questions Pakistan Organisations Ask Before Booking", None, "t")}
<div class="lt-faqs"><div class="lt-faqcol">{"".join(faq(i + 1, q, a) for i, (q, a) in enumerate(faqs[:5]))}</div><div class="lt-faqcol">{"".join(faq(i + 6, q, a) for i, (q, a) in enumerate(faqs[5:]))}</div></div>
</div></section>''')

# 12 CTA
H.append(f'''<section id="lt-cta" class="lt-section lt-cta">
<div class="lt-cta__grid"><div class="lt-cta__text">
{head("Next step", "Make Networking Feel More Natural, Not More Forced", "Give your people in Pakistan practical ways to start conversations, make meaningful connections and approach professional networking with greater confidence.", "p")}
<div class="lt-btns"><a class="lt-btn lt-btn--solid" href="#lt-contact">Request This Lunch Talk {I("arrow")}</a>{ext(HUB, "Browse Lunch Talk Topics", "lt-btn lt-btn--outline")}</div>
</div><div class="lt-cta__photo">{img("IMG-04", "3/2", FIN["cta"], 84430, 1600, 900, pos="75% 25%", alt="Two Pakistani colleagues greeting each other warmly at a business lunch reception")}</div></div>
</section>''')

# 13 CONTACT (decision 4: full heading + intro + 3 promises)
prom = [("lightning", "t", "Fast Response", "We reply within one business day."),
        ("users", "o", "No Obligation", "Enquiry and initial discussion are obligation-free."),
        ("diamond", "b", "Tailored Recommendation", "We help shape the session around your audience and goals.")]
help_ = [("laptop", "Delivery format", "Onsite, virtual or hybrid: we'll help you choose."),
         ("calendar", "Scheduling", "Dates, times and multiple sessions that fit your calendar."),
         ("sliders", "Customisation", "Objectives, examples and scenarios for your organisation.")]
def _mm(n, f, side):
    x, y = xy(*MAP["places"][n])
    tx, anc = (x + 26, "start") if side == "r" else (x - 26, "end")
    return (f'<circle cx="{x:.0f}" cy="{y:.0f}" r="15" fill="{f}" stroke="#fff" stroke-width="6"/>'
            f'<text x="{tx:.0f}" y="{y + 10:.0f}" text-anchor="{anc}">{n}</text>')
minimap = (f'<svg viewBox="-10 -10 {MW + 20} {MH + 20}" role="img" aria-label="Map of Pakistan with Islamabad, Lahore and Karachi marked">'
           f'<path d="{mpath(MAP["country"])}" fill="#DCEBE2" stroke="#8DB8A6" stroke-width="3" stroke-linejoin="round"/>'
           + "".join(f'<path d="{mpath(p["rings"])}" fill="none" stroke="#fff" stroke-width="2.5"/>' for p in MAP["provinces"])
           + _mm("Islamabad", "#1E8A72", "r") + _mm("Lahore", "#7B4A80", "r") + _mm("Karachi", "#D2612E", "l") + '</svg>')
H.append(f'''<section id="lt-contact" class="lt-section lt-bg-cream">
<div class="lt-wrap">
{head("Get in touch", "Tell Us About Your Team", "Share a few details and our training team will get back to you with a tailored recommendation. It's quick, and there's no obligation.", "p")}
<div class="lt-promises">{"".join(f'<div class="lt-card lt-tinted lt-hover lt-promise c-{c}"><span class="lt-ic lt-ic--lg">{I(ic)}</span><div><h3>{t}</h3><p>{d}</p></div></div>' for ic, c, t, d in prom)}</div>
<div class="lt-ct">
<div class="lt-card lt-form">[forminator_form id="{FORM_ID}"]
<p class="lt-privacy">We use your details only to respond to this enquiry. See our {ext(SITE + "/privacy-policy/", "privacy policy")}.</p></div>
<aside class="lt-card lt-help"><h3>We're here to help</h3><p>Not sure what to choose yet? We'll guide you on:</p>
<ul>{"".join(f'<li><span class="lt-ic c-p">{I(ic)}</span><div><strong>{t}</strong>{d}</div></li>' for ic, t, d in help_)}</ul>
<div class="lt-help__direct"><a href="mailto:contact@knowlesti.sg">{I("mail")}contact@knowlesti.sg</a>{ext(SITE + "/", I("globe") + "pakistan.knowlesti.com")}</div>
<div class="lt-help__map">{minimap}<p>{I("pin")}<span>Suitable for onsite, virtual and hybrid delivery across Pakistan.</span></p></div>
</aside></div></div></section>''')

# FOOTER (rules/footer.md, Pakistan URLs from the Customized DOMAIN.md)
quick = [("Home", SITE + "/"), ("Corporate Training Courses", COURSES), ("Lunch Talks", HUB), ("Customized Training", CUSTOM),
         ("About Us", SITE + "/about-us/"), ("Contact Us", SITE + "/contact-us/")]
cats = [("Leadership Training", SITE + "/leadership-training-courses-in-pakistan/"),
        ("Communication Skills", SITE + "/communication-skills-training-courses-workshops-in-pakistan/"),
        ("Customer Service", COURSES + TAB["cs"]), ("Soft Skills", COURSES + TAB["team"]), ("Problem Solving", COURSES + TAB["ps"]),
        ("Teamwork and Collaboration", COURSES + TAB["team"]), ("Personal Development", COURSES + TAB["pd"]), ("Conflict Resolution", COURSES + TAB["conf"])]
H.append(f'''<footer id="lt-footer" class="lt-footer"><div class="lt-wrap"><div class="lt-fgrid">
<div class="lt-fcol"><div class="lt-logo"><img src="{UP}2021/02/Knowles-Training-Institute-Pakistan-logo.png" alt="Knowles Training Institute Pakistan logo" width="54" height="54" loading="lazy"><div><b>KNOWLES</b><span>Training Institute Pakistan</span></div></div>
<p>Empowering organisations in Pakistan with world-class corporate training solutions that build skills, drive performance and support business growth.</p>
<h3 style="margin:18px 0 0">Follow Us</h3><div class="lt-social"><a href="https://www.linkedin.com/company/knowles-training-institute/" target="_blank" rel="noopener" aria-label="LinkedIn">{I("linkedin")}</a><a href="https://www.facebook.com/KnowlesTrainingInstitute" target="_blank" rel="noopener" aria-label="Facebook">{I("facebook")}</a></div></div>
<div class="lt-fcol"><h3>Quick Links</h3><ul>{"".join(f"<li>{ext(h, t)}</li>" for t, h in quick)}</ul></div>
<div class="lt-fcol"><h3>Course Categories</h3><ul>{"".join(f"<li>{ext(h, t)}</li>" for t, h in cats)}<li>{ext(COURSES, "View All Categories &rarr;", "lt-more")}</li></ul></div>
<div class="lt-fcol lt-fcontact"><h3>Contact Us</h3><ul>
<li>{I("mail")}<a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a></li>
<li>{I("globe")}{ext(SITE + "/", "pakistan.knowlesti.com")}</li>
<li>{I("pin")}<span>Training delivered across Pakistan, onsite or online</span></li>
<li>{I("clock")}<span>We reply in less than 1 working day</span></li>
<li>{ext(SITE + "/contact-us/", "Send an Enquiry &rarr;", "lt-more")}</li></ul></div>
</div></div></footer>''')

JS = r"""<script>
(function(){var root=document.querySelector('.lt-page');if(!root)return;
root.addEventListener('click',function(e){var a=e.target.closest('a[href^="#lt-"]');if(!a)return;var t=document.getElementById(a.getAttribute('href').slice(1));if(!t)return;e.preventDefault();t.scrollIntoView({behavior:'smooth',block:'start'});if(history.replaceState)history.replaceState(null,'',a.getAttribute('href'));});
var faqs=root.querySelectorAll('details.lt-faq');faqs.forEach(function(d){d.open=false;d.addEventListener('toggle',function(){if(d.open)faqs.forEach(function(o){if(o!==d&&o.open)o.open=false;});});});
})();
</script>"""

html = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
        '<link href="https://fonts.googleapis.com/css2?family=Nunito+Sans:wght@400;600;700;800&family=Outfit:wght@600;700;800&display=swap" rel="stylesheet">\n'
        f'<style>{CSS.strip()}</style>\n<div class="lt-page">\n' + "\n".join(H) + '\n</div>\n' + JS + "\n")
open(OUT, "w", encoding="utf-8").write(html)
print(len(html.encode()), "bytes")
