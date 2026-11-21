#!/usr/bin/env python3
"""Generates page-copy.html: the exact block pasted into the Avada Code Block of the
'Customized Corporate Training in Pakistan' draft page.
Usage: python3 -I build-page.py page-copy.html
Technique from countries/Qatar/lunch-talks/build-page.py; look from countries/Pakistan/customized-corporate/DESIGN.md.
Content: rules/customized-checklist.md (the user's checklist, 2026-11-19, supersedes the template copy).
Spelling: US throughout (customized / program / organization), matching the page title and slug."""
import json, math, os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "page-copy.html"
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://pakistan.knowlesti.com"
UP = SITE + "/wp-content/uploads/"
COURSES = SITE + "/corporate-training-courses-in-pakistan/"
GIF = "data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7"
FORM_ID = 84407       # Forminator "Customized Training Enquiry (Pakistan)": Nigeria form 8531 localised (user, 2026-11-19)
YEAR = "2026&ndash;2027"   # footer © range (user, 2026-11-20)
# course hub tabs (Avada tabs open from the URL hash, checked 2026-11-19)
TAB = {"cs": "#tab-71c77aff1ee6eda6508", "sales": "#tab-2e8a1b482ba5be537cb", "ps": "#tab-00648c0cedb1c9c94d5",
       "team": "#tab-2a50de5ad2da7f3d9cf", "pd": "#tab-f932085f08a537d2624", "conf": "#tab-973aa04b98330fb13e3"}

# ---------------------------------------------------------------- icons (24x24 line icons)
P = {
 "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c0-3.6 2.9-6 6.5-6s6.5 2.4 6.5 6"/><path d="M16 4.6a3.5 3.5 0 0 1 0 6.8"/><path d="M18 14.4c2.2.6 3.5 2.6 3.5 5.6"/>',
 "gear": '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>',
 "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/>',
 "sprout": '<path d="M12 21v-9"/><path d="M12 12c0-4-3-7-8-7 0 4 3 7 8 7zM12 12c0-3 2.5-6 7-6 0 3.5-2.5 6-7 6z"/>',
 "doc": '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 15.5h6M9 19h4"/>',
 "bulb": '<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/>',
 "laptop": '<rect x="4" y="5" width="16" height="11" rx="1.5"/><path d="M2 19h20"/>',
 "chat": '<path d="M4 4.5h16v11H9.5L4 20z"/><path d="M8 9h8M8 12h5"/>',
 "handshake": '<path d="M2 11l4-5 4 2"/><path d="M22 11l-4-5-6 2-3.5 3.5a1.5 1.5 0 0 0 2.1 2.1L13 11.5l5.5 5.5"/><path d="M6 6l-4 5 6.5 6.5a1.5 1.5 0 0 0 2.1-2.1"/><path d="M10.6 15.4l1.4 1.4a1.5 1.5 0 0 0 2.1-2.1M14.1 14.7l1.4 1.4a1.5 1.5 0 0 0 2.1-2.1"/>',
 "people": '<circle cx="12" cy="7" r="3"/><circle cx="5" cy="9" r="2.3"/><circle cx="19" cy="9" r="2.3"/><path d="M6.5 20c0-3.4 2.4-6 5.5-6s5.5 2.6 5.5 6M1.5 18c0-2.6 1.5-4.4 3.5-4.4M22.5 18c0-2.6-1.5-4.4-3.5-4.4"/>',
 "pin": '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
 "check": '<path d="M5 12.5l4.5 4.5L19 7"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "plus": '<path d="M12 5v14M5 12h14"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 "building": '<path d="M4 21V5l8-2v18M12 8h8v13M2 21h20M7 8h2M7 12h2M7 16h2M15 12h2M15 16h2"/>',
 "monitor": '<rect x="3" y="4" width="18" height="12" rx="1.5"/><path d="M8 20h8M12 16v4"/><path d="M10.5 8l3.5 2-3.5 2z"/>',
 "layers": '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 12.5l9 5 9-5M3 16.5l9 5 9-5"/>',
 "books": '<path d="M4 4h4v16H4zM10 4h4v16h-4z"/><path d="M15.5 5.2l3.8-1 3 15.4-3.8 1z"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "cal": '<rect x="3.5" y="5" width="17" height="15" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4"/>',
 "pen": '<path d="M4 20l1-4L16 5l3 3L8 19z"/><path d="M14 7l3 3"/>',
 "question": '<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6v.6"/><path d="M12 17h.01"/>',
 "route": '<circle cx="6" cy="18" r="2.5"/><circle cx="18" cy="6" r="2.5"/><path d="M8.5 18H15a3 3 0 0 0 0-6H9a3 3 0 0 1 0-6h6.5"/>',
 "briefcase": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5h6v2M3 12.5h18"/>',
 "puzzle": '<path d="M5 8h3.2a2 2 0 1 1 3.6 0H15v3.2a2 2 0 1 1 0 3.6V19h-3.2a2 2 0 1 0-3.6 0H5v-4.2a2 2 0 1 0 0-3.6z"/>',
 "megaphone": '<path d="M3 10v4h3l7 4V6l-7 4z"/><path d="M16.5 9a4 4 0 0 1 0 6M19 6.5a7.5 7.5 0 0 1 0 11"/>',
 "headset": '<path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="13" width="4" height="6" rx="1.5"/><rect x="17" y="13" width="4" height="6" rx="1.5"/><path d="M19 19c0 1.5-2 2.5-5 2.5"/>',
 "grid": '<rect x="4" y="4" width="7" height="7" rx="1"/><rect x="13" y="4" width="7" height="7" rx="1"/><rect x="4" y="13" width="7" height="7" rx="1"/><rect x="13" y="13" width="7" height="7" rx="1"/>',
 "flag": '<path d="M5 21V4M5 4h11l-2 4 2 4H5"/>',
 "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.5 3.8 5.5 3.8 9s-1.3 6.5-3.8 9c-2.5-2.5-3.8-5.5-3.8-9S9.5 5.5 12 3z"/>',
 "lock": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
 "spark": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M5.6 5.6l2.8 2.8M15.6 15.6l2.8 2.8M5.6 18.4l2.8-2.8M15.6 8.4l2.8-2.8"/>',
}
FILLED = {
 "linkedin": '<path fill="currentColor" d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.5h4V21H3zM9.5 9.5h3.8v1.6h.1c.5-1 1.8-2 3.8-2 4 0 4.8 2.6 4.8 6V21h-4v-5.1c0-1.2 0-2.8-1.7-2.8s-2 1.3-2 2.7V21h-4z"/>',
 "facebook": '<path fill="currentColor" d="M14 8.5V6.8c0-.8.2-1.3 1.4-1.3H17V2.3c-.3 0-1.3-.1-2.5-.1-2.5 0-4.2 1.5-4.2 4.3v2H7.6v3.6h2.7V21h3.7v-8.9h2.8l.4-3.6H14z"/>',
 # hero strip: solid icons like the template's strip (user, 2026-11-19: "I don't like the icon set")
 "s-office": '<g fill="currentColor"><path d="M3 21V6.2c0-.5.3-.9.8-1L12 3v18z"/><path d="M13.5 8.5h6.2c.7 0 1.3.6 1.3 1.3V21h-7.5z"/><rect x="1.5" y="20.2" width="21" height="1.6" rx=".8"/></g><g fill="#fff"><rect x="5.4" y="7.4" width="2" height="2" rx=".4"/><rect x="8.4" y="7.4" width="2" height="2" rx=".4"/><rect x="5.4" y="11.1" width="2" height="2" rx=".4"/><rect x="8.4" y="11.1" width="2" height="2" rx=".4"/><rect x="5.4" y="14.8" width="2" height="2" rx=".4"/><rect x="8.4" y="14.8" width="2" height="2" rx=".4"/><rect x="15.8" y="11.4" width="2" height="2" rx=".4"/><rect x="15.8" y="15.1" width="2" height="2" rx=".4"/></g>',
 "s-live": '<g fill="currentColor"><rect x="2" y="3" width="20" height="14.5" rx="2.2"/><path d="M9.3 21.2h5.4l-.7-3.7h-4z"/><rect x="7.5" y="20.3" width="9" height="1.6" rx=".8"/></g><g fill="#fff"><circle cx="12" cy="8.7" r="2.6"/><path d="M7.4 15.3c.6-2.4 2.4-3.7 4.6-3.7s4 1.3 4.6 3.7z"/><circle cx="18.6" cy="6" r="1.2"/></g>',
 "s-blend": '<g fill="currentColor"><path d="M3 9.4c0-.8.6-1.4 1.4-1.4h9.2c.8 0 1.4.6 1.4 1.4V16H3z"/><path d="M1 17.1h16c0 1-.8 1.9-1.8 1.9H2.8C1.8 19 1 18.1 1 17.1z"/><circle cx="19.3" cy="6.3" r="2.6"/><path d="M15.7 15.2c.2-3.1 1.6-5.1 3.6-5.1s3.4 2 3.6 5.1z"/></g><path d="M6.2 12l1.9 1.7 3.5-3.4" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>',
 "s-books": '<g fill="currentColor"><rect x="2.5" y="3.5" width="4.8" height="17" rx="1"/><rect x="8.6" y="5.6" width="4.6" height="14.9" rx="1"/><path d="M14.8 7.2l3.8-1c.5-.1 1.1.2 1.2.7l3 12.3c.1.5-.2 1.1-.7 1.2l-3.8 1c-.5.1-1.1-.2-1.2-.7l-3-12.3c-.1-.5.2-1.1.7-1.2z"/></g><g fill="#fff"><rect x="2.5" y="6.6" width="4.8" height="1.4"/><rect x="2.5" y="16" width="4.8" height="1.4"/><rect x="8.6" y="8.6" width="4.6" height="1.4"/><rect x="8.6" y="16" width="4.6" height="1.4"/><path d="M15.9 10.3l4-1 .35 1.36-4 1z"/></g>',
 "s-target": '<g fill="currentColor"><circle cx="11" cy="13" r="9"/></g><circle cx="11" cy="13" r="6.2" fill="#fff"/><g fill="currentColor"><circle cx="11" cy="13" r="3.9"/><path d="M17.2 3.4l.5 2.9 2.9.5 2.1-2.1-2.3-.6-.6-2.3z"/></g><circle cx="11" cy="13" r="1.5" fill="#fff"/><path d="M11 13l8-8" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/>',
 "quote": '<path fill="currentColor" d="M3 18.5V13c0-5 2.6-8.2 7-9.5l.9 1.9C8.3 6.5 7 8.4 6.9 11H10v7.5zm11 0V13c0-5 2.6-8.2 7-9.5l.9 1.9c-2.6 1.1-3.9 3-4 5.6H21v7.5z"/>',
}

def I(name):
    if name in FILLED:
        return f'<svg viewBox="0 0 24 24" aria-hidden="true">{FILLED[name]}</svg>'
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{P[name]}</svg>')

def ext(href, text, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<a{c} href="{href}" target="_blank" rel="noopener">{text}</a>'

def head(label, h2, intro=None, extra=""):
    s = f'<p class="ct-eyebrow">{label}</p><h2 class="ct-h2">{h2}</h2>'
    if intro: s += f'<p class="ct-intro">{intro}</p>'
    return f'<div class="ct-head{extra}">{s}</div>'

def img(slot, ratio, src, mid, w, h, hero=False, pos="center", alt=None, cls=""):
    """alt=None -> stand-in (empty alt, data-standin); alt given -> final image (data-media)."""
    load = 'fetchpriority="high" decoding="async"' if hero else 'loading="lazy" decoding="async"'
    tag = f'alt="" data-standin="{mid}"' if alt is None else f'alt="{alt}" data-media="{mid}"'
    st = f' style="aspect-ratio:{ratio}"' if ratio else ""
    return (f'<figure class="ct-img ct-lowhide {cls}" data-img="{slot}"{st}>'
            f'<picture><source media="(max-width:767px)" srcset="{GIF}">'
            f'<img src="{UP}{src}" {tag} width="{w}" height="{h}" {load} '
            f'style="width:100%;height:100%;object-fit:cover;object-position:{pos}"></picture></figure>')

def checks(items, cls="ct-checks"):
    return f'<ul class="{cls}">' + "".join(f'<li><span class="ct-tick">{I("check")}</span><span>{t}</span></li>' for t in items) + '</ul>'

# stand-ins (Media Library, DOMAIN.md)
S_MEET = ("2024/06/Leadership-Training-Courses-in-Pakistan.png", 83823, 2000, 1167)
S_TEAM = ("2024/03/Corporate-Courses-in-Pakistan.png", 82865, 300, 200)
# final ChatGPT images (uploaded by the user 2026-11-19; alt text from image-prompts.md)
F_HERO = ("2026/11/customized-corporate-training-pakistan-hero.png", 84423, 1254, 1254)   # v2, readable whiteboard (user upload 2026-11-20; 84417 deleted)
F_FIT = ("2026/11/customized-corporate-training-pakistan-fit.webp", 84416, 1600, 1600)
F_CTA = ("2026/11/customized-corporate-training-pakistan-cta.webp", 84415, 2400, 1000)
A_HERO = "A facilitator leading a customized training workshop for a team of Pakistani professionals in a modern Islamabad office"
A_FIT = "Pakistani colleagues and a trainer planning a tailored training program together around a table in a Lahore office"
F_ENQ = ("2026/11/customized-corporate-training-pakistan-enquiry.webp", 84435, 1200, 1800)   # user upload 2026-11-20
A_ENQ = "Minar-e-Pakistan rising above the lawns of Greater Iqbal Park in Lahore under a clear sky"
A_CTA = "The Faisal Mosque and the Margalla Hills above Islamabad at golden hour"

# ---------------------------------------------------------------- CSS
CSS = r"""
.ct-page{--gd:#0D4239;--g:#0B6A5B;--g2:#075247;--a:#D9961A;--a2:#BD7F0E;--at:#B97A12;--n:#14243A;--ink:#3E4A57;--mut:#66707B;
 --line:#E4E1D8;--cream:#F7F6F2;--tint:#EFEDE6;--beige:#EDE8DC;--b:#316295;--o:#D34E1E;--p:#844473;
 --gut:max(32px,calc((100cqi - 1200px)/2 + 32px));
 container:ct / inline-size;font-family:'Source Sans 3','Source Sans Pro',system-ui,-apple-system,'Segoe UI',Arial,sans-serif;color:var(--ink);font-size:17px;line-height:1.55;
 background:var(--cream);overflow-x:clip;-webkit-font-smoothing:antialiased}
html:has(.ct-page){scroll-behavior:smooth}
/* this page shows only its own footer (the global KTI footer, built in-page); also hidden via Avada page options */
body:has(.ct-page) .fusion-footer{display:none!important}
/* sections span the full content width: remove theme padding, site width and column spacing */
body:has(.ct-page) #main{padding:0!important}
body:has(.ct-page) #main>.fusion-row,.fusion-fullwidth:has(.ct-page),.fusion-fullwidth:has(.ct-page) .fusion-builder-row{max-width:none!important;width:100%!important;margin-left:0!important;margin-right:0!important;padding-left:0!important;padding-right:0!important}
.fusion-layout-column:has(.ct-page),.fusion-layout-column:has(.ct-page)>.fusion-column-wrapper{margin:0!important;padding:0!important;width:100%!important}
.ct-page *,.ct-page *::before,.ct-page *::after{box-sizing:border-box}
.ct-page h1,.ct-page h2,.ct-page h3,.ct-page h4{font-family:'Source Serif 4',Georgia,'Times New Roman',serif!important;color:var(--n);margin:0;padding:0;letter-spacing:-.015em;line-height:1.15;text-transform:none;font-weight:700}
.ct-page p{margin:0 0 12px}
.ct-page p:last-child{margin-bottom:0}
.ct-page ul,.ct-page ol{margin:0;padding:0;list-style:none}
.ct-page li{margin:0}
.ct-page a{text-decoration:none}
.ct-page svg{display:block}
.ct-page img{max-width:100%;border:0}
.ct-page figure{margin:0}
/* Avada styles every blockquote with a grey (#f6f6f6) box: ours sit on tinted cards, so reset it */
.ct-page blockquote{background:transparent!important;border:0!important;margin:0!important;padding:0!important;box-shadow:none!important;quotes:none}
.ct-page blockquote::before,.ct-page blockquote::after{content:none!important}
.ct-page cite{font-style:normal}
.ct-wrap{max-width:1200px;margin:0 auto;padding:0 32px;position:relative;z-index:1}
.ct-section{padding:60px 0;position:relative;scroll-margin-top:80px}
.ct-tint{background:var(--tint)}
.ct-white{background:#fff}
/* header pattern */
.ct-head{max-width:860px;margin-bottom:30px}
.ct-eyebrow{font-size:14px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--at);margin:0 0 8px!important}
/* (0,2,0) so it beats Avada's '.post-content h2' size */
.ct-page .ct-h2{font-size:clamp(28px,3.6cqi,42px)}
.ct-intro{font-size:18.5px;color:var(--ink);margin:12px 0 0!important}
/* buttons */
.ct-btns{display:flex;gap:14px;flex-wrap:wrap}
.ct-btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:52px;padding:0 24px;border-radius:6px;font-weight:700;font-size:17px;line-height:1.2;border:2px solid transparent;transition:background .25s,border-color .25s,color .25s,transform .25s;white-space:nowrap}
.ct-btn svg{width:18px;height:18px}
.ct-btn--amber{background:var(--a);color:#fff!important;border-color:var(--a)}
.ct-btn--amber:hover{background:var(--a2);border-color:var(--a2)}
.ct-btn--ghost{background:transparent;color:#fff!important;border-color:rgba(255,255,255,.85)}
.ct-btn--ghost:hover{background:rgba(255,255,255,.12)}
.ct-btn--green{background:var(--g);color:#fff!important;border-color:var(--g)}
.ct-btn--green:hover{background:var(--g2);border-color:var(--g2)}
.ct-btn:hover{transform:translateY(-2px)}
/* cards + hover (D4, D4a) */
.ct-card{background:#fff;border:1px solid var(--line);border-radius:10px}
.ct-page .ct-hover{transition:transform .35s cubic-bezier(.2,.7,.2,1),box-shadow .35s cubic-bezier(.2,.7,.2,1)}
.ct-page .ct-hover:hover{transform:translateY(-3px);box-shadow:0 14px 28px -14px var(--ic,rgba(20,36,58,.35))}
.c-g{--ic:#0B6A5B}.c-b{--ic:#316295}.c-o{--ic:#D34E1E}.c-p{--ic:#844473}.c-a{--ic:#D9961A}
.ct-ic{color:var(--ic)}
.ct-ic svg{width:100%;height:100%}
.ct-checks li{display:flex;gap:12px;align-items:flex-start;margin-bottom:10px}
.ct-tick{flex:0 0 24px;width:24px;height:24px;border-radius:50%;background:var(--a);color:#fff;display:flex;align-items:center;justify-content:center;margin-top:1px}
.ct-tick svg{width:15px;height:15px;stroke-width:2.6}

/* 1 HERO */
#ct-hero{padding:0;background:var(--gd);position:relative}
.ct-hero{position:relative;display:grid;grid-template-columns:56% 44%;min-height:0}
.ct-hero__panel{position:relative;z-index:2;background:var(--gd);padding:64px 56px 104px var(--gut);clip-path:polygon(0 0,100% 0,90% 100%,0 100%);margin-right:-8%}
.ct-hero__eyebrow{font-size:14px;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:#E2A93A;margin:0 0 14px!important}
.ct-page .ct-hero h1{color:#fff;font-size:clamp(36px,5cqi,60px);line-height:1.06;margin-bottom:16px}
.ct-hero__sub{font-family:'Source Serif 4',Georgia,serif;font-style:italic;font-weight:500;color:#F0C25E;font-size:clamp(19px,2cqi,23px);line-height:1.3;margin:0 0 16px!important}
.ct-hero__lead{color:rgba(255,255,255,.92);font-size:clamp(17px,1.7cqi,19px);max-width:560px;margin:0 0 28px!important}
.ct-hero__photo{position:absolute;top:0;right:0;bottom:0;width:50%;z-index:1}
.ct-hero__photo .ct-img{height:100%;aspect-ratio:auto!important}
/* hero v2 (2026-11-20): medium shot, the whiteboard sits at the far right edge, so no zoom and the crop is anchored
   right (the left side is window + plant, under the panel diagonal). Wide slots crop top/bottom: keep the board and faces. */
.ct-hero__photo img{object-position:100% 30%!important}
/* 2 FORMATS STRIP */
.ct-strip{position:relative;z-index:3;margin-top:-48px;padding-bottom:28px;background:linear-gradient(180deg,transparent 48px,var(--cream) 48px)}
.ct-strip ul{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));background:#fff;border-radius:10px;box-shadow:0 16px 36px -18px rgba(13,66,57,.45);padding:20px 6px}
.ct-strip li{display:flex;align-items:center;gap:12px;padding:4px 16px;border-left:1px solid var(--line);font-size:14.5px;color:var(--mut);line-height:1.3}
.ct-strip li strong{display:block;font-size:16px;font-weight:700;color:var(--n)}
.ct-strip li:first-child{border-left:0}
.ct-strip .ct-ic{flex:0 0 38px;width:38px;height:38px}


/* 3 WHY: quote rows share one grid (subgrid), so every card's cite sits on the same line */
.ct-quotes{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px;margin-bottom:40px}
.ct-quote{border-radius:10px;padding:24px 24px 20px;display:flex;flex-direction:column;gap:14px}
.ct-quote--g{background:#E4ECE8}.ct-quote--o{background:#F7ECE1}.ct-quote--b{background:#E6EDF3}.ct-quote--p{background:#F1E7EE}
.ct-quote__mark{width:34px;height:34px;color:var(--ic)}
.ct-quote blockquote{font-family:'Source Serif 4',Georgia,serif;font-style:italic;font-size:19px;line-height:1.42;color:var(--n)}
.ct-quote cite{display:block;padding-top:12px;border-top:1px solid color-mix(in srgb,var(--ic) 28%,transparent);font-size:14.5px;line-height:1.4;color:var(--ink);font-family:'Source Sans 3',sans-serif}
.ct-quote cite b{display:block;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--ic);margin-bottom:2px}
@supports (grid-template-rows:subgrid){
 .ct-quote{display:grid;grid-row:span 3;grid-template-rows:subgrid;row-gap:14px}
 .ct-quote cite{align-self:start}
}
.ct-benefits{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}
.ct-benefit{display:flex;gap:18px;align-items:flex-start}
.ct-benefit .ct-bub{flex:0 0 52px;width:52px;height:52px;border-radius:50%;background:var(--ic);color:#fff;display:flex;align-items:center;justify-content:center}
.ct-benefit .ct-bub svg{width:26px;height:26px}
.ct-benefit h3{font-size:21px;margin-bottom:4px}
.ct-benefit p{color:var(--ink);font-size:16.5px}

/* 4 ENQUIRE: solid green panel + form (as on the Nigeria Customized page) */
#ct-enquire{padding:0;background:var(--tint)}
.ct-enq{--fade:160px;--pr:56px;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);align-items:stretch;background:#E4ECE8}
/* fade into the form side (user, 2026-11-20): the panel runs --fade px under the form column (like the hero's overlap)
   and a mask fades it out to the sage behind, so the form card sits over the fade. The fade starts 8px right of the
   tiles (--pr = the panel's right padding), so none of the copy fades. Stacked (≤900) it fades downwards. */
.ct-enq__panel{position:relative;overflow:hidden;display:flex;align-items:center;padding:64px calc(var(--pr) + var(--fade)) 64px var(--gut);margin-right:calc(-1 * var(--fade));-webkit-mask-image:linear-gradient(90deg,#000 calc(100% - var(--fade) - var(--pr) + 8px),transparent);mask-image:linear-gradient(90deg,#000 calc(100% - var(--fade) - var(--pr) + 8px),transparent);background:linear-gradient(160deg,#0D4239 0%,#0B5A4D 100%);color:#fff}
/* IMG-03 landmark photo under a deep-green wash (user, 2026-11-20: option A): solid green behind the copy, thinning
   towards the base so the landmark shows below the tiles. The gradient above stays as the phone / no-photo fallback. */
.ct-enq__bg{position:absolute;inset:0;z-index:0}
.ct-enq__bg .ct-img{height:100%;aspect-ratio:auto!important;width:calc(100% + var(--fade));margin-left:calc(-1 * var(--fade))}  /* keeps the tower centred on the visible column */
.ct-enq__panel::after{content:"";position:absolute;inset:0;z-index:0;pointer-events:none;background:linear-gradient(180deg,rgba(13,66,57,.95) 0%,rgba(13,66,57,.9) 55%,rgba(13,66,57,.74) 80%,rgba(13,66,57,.42) 100%)}
.ct-enq__in{position:relative;z-index:1;max-width:520px}
.ct-enq__panel .ct-eyebrow{color:#E2A93A}
.ct-page .ct-enq__panel .ct-h2{color:#fff;font-size:clamp(30px,3.8cqi,44px)}
.ct-enq__panel .ct-intro{color:rgba(255,255,255,.9)}
.ct-enq__panel .ct-head{margin-bottom:26px}
/* focus areas: a 2-column grid of tiles, "And more" as a dashed full-width tile (user, 2026-11-19) */
.ct-page .ct-enq__list{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin:0;padding:0}
.ct-page .ct-enq__list li{display:flex;gap:12px;align-items:center;margin:0;min-height:58px;padding:12px 16px;border-radius:10px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);font-size:16.5px;font-weight:600;color:#fff;line-height:1.3;transition:background .25s,border-color .25s}
.ct-page .ct-enq__list li:hover{background:rgba(255,255,255,.11);border-color:rgba(240,194,94,.55)}
.ct-enq__list .ct-tick{flex:0 0 26px;width:26px;height:26px;margin:0}
.ct-page .ct-enq__list li.ct-enq__more,.ct-page .ct-enq__list li.ct-enq__more:hover{grid-column:1/-1;min-height:0;padding:6px 0 0;gap:14px;justify-content:center;background:none;border:0;border-radius:0;font-style:italic;font-weight:500;color:rgba(255,255,255,.78)}
.ct-enq__more::before,.ct-enq__more::after{content:"";flex:1;height:1px;background:rgba(255,255,255,.22)}

.ct-enq__formside{position:relative;z-index:1;display:flex;align-items:center;padding:56px var(--gut) 56px 48px}
.ct-formcard{width:100%;background:#fff;border:1px solid var(--line);border-radius:12px;box-shadow:0 18px 40px -24px rgba(20,36,58,.35);padding:28px}
.ct-formnote{display:flex;gap:8px;align-items:flex-start;font-size:14px;color:var(--mut);margin:14px 0 0!important}
.ct-formnote svg{flex:0 0 16px;width:16px;height:16px;margin-top:2px}
.ct-formnote a{color:var(--g)!important;border-bottom:1px solid currentColor}
/* form card header, as on the Nigeria Customized page (user, 2026-11-19) */
.ct-formhead{margin-bottom:18px}
.ct-formhead .ct-formlabel{display:flex;align-items:center;gap:12px;font-size:13px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--n);margin:0 0 10px!important}
.ct-formhead .ct-formlabel::before{content:"";width:28px;height:2px;background:var(--a)}
.ct-formhead h3{font-size:24px;margin-bottom:4px}
.ct-formhead p{font-size:15.5px;color:var(--mut);margin:0!important}
/* Forminator */
.ct-page .ct-form .forminator-ui.forminator-custom-form{margin:0!important;padding:0!important;background:none!important;border:0!important}
.ct-page .ct-form .forminator-ui .forminator-row{margin:0 -7px 14px!important}
.ct-page .ct-form .forminator-ui .forminator-col{padding:0 7px!important}
.ct-page .ct-form .forminator-ui .forminator-label{display:block!important;font-size:14px!important;font-weight:600!important;color:var(--n)!important;margin:0 0 6px!important;font-family:'Source Sans 3',sans-serif!important}
.ct-page .ct-form .forminator-ui .forminator-required{color:var(--o)!important}
.ct-page .ct-form .forminator-ui input.forminator-input,.ct-page .ct-form .forminator-ui textarea.forminator-textarea{width:100%!important;height:46px!important;border:1px solid #D5D1C6!important;border-radius:6px!important;background:#fff!important;padding:0 14px!important;font-size:15.5px!important;color:var(--n)!important;font-family:'Source Sans 3',sans-serif!important;box-shadow:none!important}
.ct-page .ct-form .forminator-ui textarea.forminator-textarea{height:auto!important;min-height:110px!important;padding:12px 14px!important}
.ct-page .ct-form .forminator-ui input.forminator-input:focus,.ct-page .ct-form .forminator-ui textarea.forminator-textarea:focus{border-color:var(--g)!important;box-shadow:0 0 0 3px rgba(11,106,91,.15)!important;outline:0!important}
.ct-page .ct-form .forminator-ui .iti{display:block!important;width:100%!important}
.ct-page .ct-form .forminator-ui .iti input[type=text],.ct-page .ct-form .forminator-ui .iti input[type=tel]{padding-left:92px!important}
.ct-page .ct-form .forminator-ui .forminator-checkbox-box{border-color:var(--g)!important}
.ct-page .ct-form .forminator-ui .forminator-button-submit{display:flex!important;align-items:center;justify-content:center;width:100%!important;height:52px!important;background:var(--g)!important;color:#fff!important;border:0!important;border-radius:6px!important;font-size:18px!important;font-weight:700!important;font-family:'Source Sans 3',sans-serif!important}
.ct-page .ct-form .forminator-ui .forminator-button-submit:hover{background:var(--g2)!important}
.ct-page .ct-form .forminator-ui .forminator-button-submit::after{content:"\2192";margin-left:10px}
.ct-page .ct-form .forminator-module-edit-link{display:none!important}
/* hide Forminator's "0 / 1000" character counter under Training needs (reviewer 2026-11-20); the limit itself stays */
.ct-page .ct-form .forminator-ui .forminator-field-textarea .forminator-description{display:none!important}
/* field pairs (user 2026-11-20: form too tall): Name | Email, Phone | Participants, Company full width. The first three
   Forminator rows dissolve into one 2-column grid (also on tablets, where Forminator itself stacks below 783 px);
   the form stacks to one column when it is narrower than 330 px (phones). Browsers without :has() keep Forminator's rows. */
.ct-page .ct-form{container:ctf / inline-size}
.ct-page .ct-form .forminator-ui.forminator-custom-form{display:grid!important;grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:14px}
.ct-page .ct-form .forminator-ui.forminator-custom-form>*{grid-column:1/-1;order:9}
.ct-page .ct-form .forminator-ui.forminator-custom-form>.forminator-row{margin:0 0 14px!important;gap:14px}
.ct-page .ct-form .forminator-ui.forminator-custom-form>.forminator-row>.forminator-col{padding:0!important}
.ct-page .ct-form .forminator-ui.forminator-custom-form>.forminator-row-last{margin-bottom:0!important}
.ct-page .ct-form .forminator-ui .forminator-row:has(#name-1),.ct-page .ct-form .forminator-ui .forminator-row:has(#email-1),.ct-page .ct-form .forminator-ui .forminator-row:has(#number-1){display:contents!important}
.ct-page .ct-form .forminator-ui .forminator-response-message{order:0}
.ct-page .ct-form .forminator-ui #name-1,.ct-page .ct-form .forminator-ui #email-1,.ct-page .ct-form .forminator-ui #phone-1,.ct-page .ct-form .forminator-ui #number-1,.ct-page .ct-form .forminator-ui #text-1{grid-column:auto;min-width:0;padding:0!important;margin:0 0 14px!important}
.ct-page .ct-form .forminator-ui #name-1{order:1}
.ct-page .ct-form .forminator-ui #email-1{order:2}
.ct-page .ct-form .forminator-ui #phone-1{order:3}
.ct-page .ct-form .forminator-ui #number-1{order:4}
.ct-page .ct-form .forminator-ui #text-1{order:5;grid-column:1/-1}
@container ctf (max-width:329px){.ct-page .ct-form .forminator-ui.forminator-custom-form{grid-template-columns:minmax(0,1fr)}}
.ct-page .ct-form .forminator-g-recaptcha iframe{width:304px!important;max-width:none!important}
@container ct (max-width:420px){.ct-page .ct-form .forminator-g-recaptcha{transform:scale(.84);transform-origin:0 0;width:256px!important;height:66px!important;overflow:visible!important}}

/* 5 APPROACH: cards share two grid rows (subgrid), so the icons line up whatever the heading length */
.ct-ways{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
/* card = top row (number + icon) / tag / title / text; the four rows are shared by all cards (subgrid), so every text starts on the same line */
.ct-way{padding:24px 24px 26px;display:grid;grid-template-columns:minmax(0,1fr);row-gap:8px;align-content:start}
@supports (grid-template-rows:subgrid){.ct-way{grid-row:span 4;grid-template-rows:subgrid}}
.ct-way__top{display:flex;align-items:center;justify-content:space-between;gap:16px;padding-bottom:16px;margin-bottom:8px;border-bottom:1px solid var(--line)}
.ct-way__n{font-family:'Source Serif 4',Georgia,serif;font-weight:700;font-size:52px;line-height:1;color:var(--ic)}
.ct-way__tag{font-size:13px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--ic);margin:0!important;align-self:end}
.ct-way h3{font-size:22px;align-self:start}
.ct-way__ic{flex:0 0 56px;width:56px;height:56px;border-radius:50%;background:color-mix(in srgb,var(--ic) 12%,#fff);color:var(--ic);display:flex;align-items:center;justify-content:center}
.ct-way__ic svg{width:28px;height:28px}
.ct-way .ct-way__d{color:var(--ink);font-size:16.5px;margin:4px 0 0!important}
.ct-band{display:flex;align-items:center;justify-content:space-between;gap:16px 28px;flex-wrap:wrap;margin-top:22px;padding:14px 16px 14px 24px;border-radius:10px;background:var(--gd);color:#fff}
.ct-band .ct-btn{min-height:46px}
.ct-band p{margin:0!important;font-size:18px;color:rgba(255,255,255,.92)}
.ct-band strong{color:#fff;font-family:'Source Serif 4',Georgia,serif;font-size:21px;margin-right:6px}

/* 6 FIT */
.ct-fit{display:grid;grid-template-columns:44% 1fr;gap:20px;align-items:stretch}
.ct-fit__photo{position:relative;border-radius:10px;overflow:hidden;min-height:100%}
.ct-fit__photo .ct-img{position:absolute;inset:0;aspect-ratio:auto!important}
/* zoom on the group (user 2026-11-19), per slot shape: portrait on laptops (too narrow to zoom below 3:5), square on wide screens, 16:9 on tablets */
.ct-fit__photo{container:ct-fp / size}
.ct-fit__photo img{--z:1;--o:52% 45%;object-position:var(--o)!important;transform:scale(var(--z));transform-origin:var(--o)}
@container ct-fp (min-aspect-ratio:3/5){.ct-fit__photo img{--z:1.05;--o:55% 40%}}
@container ct-fp (min-aspect-ratio:7/10){.ct-fit__photo img{--z:1.23;--o:55% 37%}}
@container ct-fp (min-aspect-ratio:4/5){.ct-fit__photo img{--z:1.4;--o:55% 41%}}
@container ct-fp (min-aspect-ratio:9/10){.ct-fit__photo img{--z:1.5;--o:56% 43%}}
@container ct-fp (min-aspect-ratio:6/5){.ct-fit__photo img{--o:57% 46%}}
.ct-fitgrid{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.ct-fitcard{padding:18px;display:flex;gap:14px;align-items:flex-start}
.ct-fitcard .ct-ic{flex:0 0 40px;width:40px;height:40px}
.ct-fitcard h3{font-size:19px;margin-bottom:4px}
.ct-fitcard p{font-size:15.5px;color:var(--ink)}

/* 7 JOURNEY */
.ct-steps{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;text-align:center;position:relative}
.ct-step{position:relative}
.ct-step__n{width:58px;height:58px;border-radius:50%;background:var(--ic);color:#fff;display:flex;align-items:center;justify-content:center;font-family:'Source Serif 4',Georgia,serif;font-weight:700;font-size:24px;margin:0 auto 16px;position:relative;z-index:1;box-shadow:0 0 0 6px var(--cream)}
.ct-step:not(:last-child)::after{content:"";position:absolute;top:29px;left:calc(50% + 40px);right:calc(-50% + 32px);height:2px;background:var(--ic)}
.ct-step h3{font-size:22px;margin-bottom:6px}
.ct-step p{font-size:16.5px;color:var(--ink);max-width:250px;margin:0 auto}

/* 8 TOPICS */
.ct-topicgrid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.ct-topic{display:flex;flex-direction:column;overflow:hidden;color:var(--n)!important}
.ct-topic__art{height:96px;background:color-mix(in srgb,var(--ic) 11%,#fff);display:flex;align-items:center;justify-content:center;color:var(--ic);position:relative;overflow:hidden}
.ct-topic__art svg{width:46px;height:46px;position:relative;z-index:1}
.ct-topic__art::after{content:"";position:absolute;width:120px;height:120px;border-radius:50%;background:color-mix(in srgb,var(--ic) 9%,transparent);right:-30px;bottom:-50px}
.ct-topic__body{padding:16px 16px 18px;flex:1;display:flex;flex-direction:column}
.ct-topic h3{font-size:19px;margin-bottom:4px}
.ct-topic p{font-size:15px;color:var(--ink);flex:1}
.ct-topic__go{display:inline-flex;align-items:center;gap:6px;margin-top:10px;font-size:14px;font-weight:700;color:var(--ic)}
.ct-topic__go svg{width:16px;height:16px;transition:transform .25s}
.ct-topic:hover .ct-topic__go svg{transform:translateX(3px)}
.ct-topic--all{background:var(--gd);border-color:var(--gd)}
.ct-topic--all .ct-topic__art{background:rgba(255,255,255,.08);color:#F0C25E}
.ct-topic--all .ct-topic__art::after{background:rgba(255,255,255,.05)}
.ct-page .ct-topic--all h3{color:#fff}
.ct-topic--all p{color:rgba(255,255,255,.85)}
.ct-topic--all .ct-topic__go{color:#F0C25E}

/* 9 LOCATIONS */
#ct-locations{background:linear-gradient(180deg,#fff 0%,var(--cream) 100%)}
.ct-loc{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.05fr);gap:36px;align-items:end}
.ct-plans{display:grid;gap:14px}
.ct-plan{display:flex;gap:16px;align-items:flex-start;padding:16px 18px}
.ct-plan .ct-ic{flex:0 0 40px;width:40px;height:40px;border-radius:50%;background:color-mix(in srgb,var(--ic) 12%,#fff);padding:9px}
.ct-plan h3{font-size:19px;margin-bottom:2px}
.ct-plan p{font-size:15.5px;color:var(--ink)}
.ct-mapcard{padding:22px 24px 20px}
.ct-map svg{width:100%;height:auto;overflow:visible}
.ct-map text{font-family:'Source Sans 3',sans-serif;font-weight:700;font-size:15px;fill:var(--n);paint-order:stroke;stroke:#fff;stroke-width:4px;stroke-linejoin:round}
.ct-locsum{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap;margin:14px 0 10px!important;padding-top:14px;border-top:1px solid var(--line);font-size:15px;color:var(--mut)}
.ct-locsum strong{font-family:'Source Serif 4',Georgia,serif;font-size:21px;color:var(--n)}
.ct-loclist{display:grid;grid-template-columns:1fr 1fr;gap:6px 22px;font-size:15px;line-height:1.4}
.ct-loclist li{display:flex;gap:8px;align-items:baseline}
.ct-loclist b{color:var(--n);flex:0 0 auto}
.ct-loclist span{color:var(--ink)}
.ct-loclist i{flex:0 0 9px;width:9px;height:9px;border-radius:50%;background:var(--a);transform:translateY(-1px)}

/* 10 TESTIMONIALS: logo / quote / cite rows shared across cards (subgrid) */
.ct-tests{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.ct-test{padding:24px 26px;position:relative;display:flex;flex-direction:column;gap:16px}
@supports (grid-template-rows:subgrid){.ct-test{display:grid;grid-row:span 3;grid-template-rows:subgrid;row-gap:16px}}
.ct-test__logo{height:56px;display:flex;align-items:center}
.ct-test__logo img{max-height:56px;max-width:150px;width:auto;height:auto;object-fit:contain}
.ct-test__mark{position:absolute;top:20px;right:22px;width:40px;height:40px;color:#E7E3D8}
.ct-test blockquote{font-size:18px;line-height:1.5;color:var(--n)}
.ct-test cite{display:block;padding-top:14px;border-top:1px solid var(--line);font-size:15px;line-height:1.45;color:var(--mut)}
.ct-test cite strong{display:block;color:var(--n);font-size:16px}
.ct-test cite span{display:block}
.ct-srcnote{font-size:14.5px;color:var(--mut);margin-top:18px!important}
.ct-srcnote a{color:var(--b)!important;border-bottom:1px solid currentColor}

/* 11 FAQ: every closed row has the same height (room for two lines) */
.ct-faqs{display:grid;grid-template-columns:1fr 1fr;gap:14px 20px;align-items:start}
.ct-faqcol{display:grid;gap:14px}
.ct-faq{background:#fff;border:1px solid var(--line);border-radius:8px;transition:box-shadow .3s}
.ct-faq[open]{box-shadow:0 10px 24px -16px rgba(20,36,58,.4)}
.ct-faq summary{list-style:none;cursor:pointer;display:flex;gap:14px;align-items:center;justify-content:space-between;min-height:72px;padding:12px 20px;font-family:'Source Serif 4',Georgia,serif;font-size:18px;color:var(--n);font-weight:600;line-height:1.3}
.ct-faq summary::-webkit-details-marker{display:none}
.ct-faq summary svg{flex:0 0 20px;width:20px;height:20px;color:var(--n);transition:transform .3s}
.ct-faq[open] summary svg{transform:rotate(45deg)}
.ct-faq__a{padding:0 20px 18px;color:var(--ink);font-size:16.5px}
.ct-faq__a a{color:var(--g)!important;font-weight:600}

/* 12 CTA: skyline photo as the section background */
#ct-cta{background:var(--gd);color:#fff;padding:0;overflow:hidden}
.ct-cta__bg{position:absolute;inset:0;z-index:0}
.ct-cta__bg .ct-img{height:100%;aspect-ratio:auto!important}
#ct-cta::after{content:"";position:absolute;inset:0;z-index:0;background:linear-gradient(90deg,rgba(13,66,57,.97) 0%,rgba(13,66,57,.92) 42%,rgba(13,66,57,.55) 72%,rgba(13,66,57,.3) 100%)}
.ct-cta{position:relative;z-index:1;padding:76px 32px 76px var(--gut);max-width:calc(var(--gut) + 640px)}
.ct-cta .ct-eyebrow{color:#E2A93A}
.ct-page .ct-cta h2{color:#fff;font-size:clamp(30px,3.8cqi,46px);margin-bottom:14px}
.ct-cta__lead{color:rgba(255,255,255,.9);font-size:19px;max-width:540px;margin:0 0 22px!important}
.ct-cta__ben{display:grid;grid-template-columns:1fr 1fr;gap:10px 24px;margin:0 0 30px!important}
.ct-cta__ben li{display:flex;gap:10px;align-items:center;margin:0;font-weight:600;font-size:16.5px;color:#fff;line-height:1.3}

/* 13 GLOBAL FOOTER (same as Nigeria + Qatar, localised; user, 2026-11-19) */
.ct-footer{background:#fff;border-top:1px solid var(--line);padding:28px 0 0}
.ct-fgrid{display:grid;grid-template-columns:1.25fr 1fr 1.1fr 1.15fr}
.ct-fcol{padding:20px 28px;border-left:1px solid var(--line)}
.ct-fcol:first-child{border-left:0;padding-left:0}
.ct-page .ct-fcol h3{font-family:'Source Sans 3',sans-serif!important;font-size:18px;letter-spacing:0;margin-bottom:16px}
.ct-fcol p,.ct-fcol li{font-size:15px;color:#5D6475;line-height:1.6}
.ct-fcol li{margin-bottom:8px}
.ct-fcol a{color:#5D6475!important;transition:color .2s}
.ct-fcol a:hover{color:var(--g)!important}
.ct-flogo{display:flex;align-items:center;gap:12px;margin-bottom:16px;color:inherit!important}
.ct-flogo img{width:54px;height:54px;object-fit:contain}
.ct-flogo b{display:block;font-family:'Source Serif 4',Georgia,serif;font-size:24px;letter-spacing:.04em;color:var(--n);line-height:1}
.ct-flogo span{display:block;font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:var(--g);font-weight:600;margin-top:4px}
.ct-page .ct-fcol .ct-follow{margin:18px 0 0}
.ct-social{display:flex;gap:10px;margin-top:10px}
.ct-fcol .ct-social a{width:40px;height:40px;border-radius:8px;background:var(--g);color:#fff!important;display:inline-flex;align-items:center;justify-content:center;transition:background .25s,transform .25s}
.ct-fcol .ct-social a:hover{background:var(--g2);color:#fff!important;transform:translateY(-2px)}
.ct-social svg{width:19px;height:19px}
.ct-fcol .ct-more{display:inline-flex;align-items:center;gap:6px;color:var(--g)!important;font-weight:700}
.ct-fcol .ct-more svg{width:16px;height:16px}
.ct-fcontact li{display:flex;gap:12px;align-items:flex-start}
.ct-fcontact li svg{width:20px;height:20px;color:var(--g);flex:none;margin-top:3px}
.ct-fbar{margin-top:16px;padding:16px 0 20px;border-top:1px solid var(--line);font-size:14px;color:#5D6475;text-align:center}

/* ---------- container breakpoints (side header: page column ~1080px at 1440) ---------- */
@container ct (max-width:1100px){
 .ct-strip ul{padding:16px 4px}
 .ct-strip li{padding:4px 10px;gap:10px;font-size:13.5px}
 .ct-strip li strong{font-size:15px}
 .ct-strip .ct-ic{flex-basis:32px;width:32px;height:32px}
 .ct-quotes{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ct-enq{--pr:40px}
 .ct-enq__formside{padding-left:32px}
 .ct-fcol{padding:20px 20px}
}
@container ct (max-width:900px){
 .ct-section{padding:48px 0}
 .ct-hero{grid-template-columns:1fr}
 .ct-hero__panel{clip-path:none;margin-right:0;padding:48px 32px 92px}
 .ct-hero__photo{display:none}
 .ct-strip ul{grid-template-columns:repeat(3,minmax(0,1fr));row-gap:14px}
 .ct-strip li:nth-child(4){border-left:0}
 .ct-benefits,.ct-ways,.ct-tests{grid-template-columns:1fr}
 .ct-enq{grid-template-columns:1fr}
 .ct-enq{--fade:96px}
 .ct-enq__panel{padding:52px 32px calc(52px + var(--fade));margin:0 0 calc(-1 * var(--fade));-webkit-mask-image:linear-gradient(180deg,#000 calc(100% - var(--fade)),transparent);mask-image:linear-gradient(180deg,#000 calc(100% - var(--fade)),transparent)}
 .ct-enq__bg .ct-img{width:100%;margin-left:0}
 .ct-enq__in{max-width:640px}
 .ct-enq__formside{padding:40px 32px 52px}
 .ct-fit{grid-template-columns:1fr}
 .ct-fit__photo{min-height:0;aspect-ratio:16/9}
 .ct-topicgrid{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ct-steps{grid-template-columns:1fr 1fr;row-gap:32px}
 .ct-step:nth-child(2)::after{display:none}
 .ct-loc{grid-template-columns:1fr}
 .ct-faqs{grid-template-columns:1fr}
 .ct-cta{padding:60px 32px;max-width:none}
 .ct-fgrid{grid-template-columns:repeat(3,minmax(0,1fr));row-gap:12px}
 .ct-fcol:first-child{grid-column:1/-1;padding-right:0}
 .ct-fcol:nth-child(2){padding-left:0;border-left:0}
 #ct-cta::after{background:linear-gradient(90deg,rgba(13,66,57,.95),rgba(13,66,57,.82))}
 .ct-enq__panel::after{background:linear-gradient(180deg,rgba(13,66,57,.93),rgba(13,66,57,.84))}
}
@container ct (max-width:640px){
 .ct-wrap{padding:0 18px}
 .ct-hero__panel{padding:40px 18px 88px}
 .ct-btns{flex-direction:column;align-items:stretch}
 .ct-btn{white-space:normal}
 .ct-strip ul{grid-template-columns:1fr;padding:8px}
 .ct-strip li{border-left:0;border-top:1px solid var(--line);padding:10px 12px}
 .ct-strip li:first-child{border-top:0}
 .ct-quotes,.ct-fitgrid,.ct-topicgrid,.ct-steps,.ct-loclist,.ct-cta__ben{grid-template-columns:1fr}
 .ct-step::after{display:none!important}
 .ct-way__n{font-size:44px}
 .ct-page .ct-enq__list{grid-template-columns:minmax(0,1fr)}
 .ct-band{padding:16px 18px}
 .ct-enq__panel{padding:44px 18px calc(44px + var(--fade))}
 .ct-enq__formside{padding:32px 18px 44px}
 .ct-formcard{padding:18px}
 .ct-faq summary{min-height:68px;font-size:17px}
 .ct-cta{padding:48px 18px}
 .ct-fgrid{grid-template-columns:1fr}
 .ct-fcol,.ct-fcol:nth-child(2){padding:20px 0;border-left:0;border-top:1px solid var(--line)}
 .ct-fcol:first-child{padding-top:0;border-top:0}
}
/* phones (≤767px viewport): no photos at all (D11 + Pakistan DESIGN.md) */
@media (max-width:767px){
 .ct-lowhide,.ct-hero__photo,.ct-fit__photo,.ct-cta__bg,.ct-enq__bg{display:none!important}
}
@media (prefers-reduced-motion:reduce){.ct-page *{transition:none!important}html:has(.ct-page){scroll-behavior:auto}}
"""

H = []

# ---------------------------------------------------------------- 1 HERO + 2 FORMATS STRIP
strip = [("s-office", "g", "In-house", "at your office"), ("s-live", "b", "Live online", "anywhere in Pakistan"),
         ("s-blend", "o", "Blended learning", "in-person and online"), ("s-books", "p", "1,500+ courses", "to draw from"),
         ("s-target", "a", "Tailored", "to your team and goals")]
H.append(f'''<section id="ct-hero" class="ct-section">
<div class="ct-hero">
 <div class="ct-hero__panel">
  <p class="ct-hero__eyebrow">Knowles Training Institute</p>
  <h1>Customized Corporate Training in Pakistan</h1>
  <p class="ct-hero__sub">Tailored learning for high-performing organizations in Pakistan.</p>
  <p class="ct-hero__lead">Knowles helps organizations run an existing course, customize a proven program, or build bespoke learning around their goals. Delivered in-house, live online or blended, so it fits your people and the way you work.</p>
  <div class="ct-btns"><a class="ct-btn ct-btn--amber" href="#ct-enquire">Start Your Enquiry {I("arrow")}</a>{ext(COURSES, "Browse Corporate Courses " + I("arrow"), "ct-btn ct-btn--ghost")}</div>
 </div>
 <div class="ct-hero__photo">{img("IMG-01", None, *F_HERO, hero=True, pos="70% center", alt=A_HERO)}</div>
</div>
</section>
<div class="ct-strip" id="ct-formats"><div class="ct-wrap"><ul aria-label="Training formats">{"".join(f'<li class="c-{c}"><span class="ct-ic">{I(i)}</span><span><strong>{t}</strong>{d}</span></li>' for i, c, t, d in strip)}</ul></div></div>''')

# ---------------------------------------------------------------- 3 START WITH WHAT YOU SEE AT WORK
# Example statements (checklist: problems a manager might describe), not testimonials: no names, no companies.
quotes = [("g", "Our new supervisors were promoted for technical skill, not for leading people.", "Supervisory leadership"),
          ("o", "Handovers between our teams keep breaking down.", "Teamwork and collaboration"),
          ("b", "Our client conversations sound different depending on who picks up.", "Customer communication"),
          ("p", "We want training that reflects how we actually work, not generic examples.", "A customized program")]
promises = [("pen", "g", "No training brief needed", "Describe the goal in a sentence or two. Working out the detail is our job, not yours."),
            ("clock", "b", "Reply within one working day", "Your enquiry goes to our training consultants, who come back to you directly."),
            ("question", "o", "Ask before you commit", "Discuss content, formats, group sizes and scheduling before you ask for a quotation.")]
H.append(f'''<section id="ct-why" class="ct-section">
<div class="ct-wrap">
{head("From workplace signals to training needs", "Start with what you see at work", "You don’t need to diagnose the training need yourself. Describe the behavior, skill or conversation that needs to improve, and we will help translate it into a practical training requirement.")}
<div class="ct-quotes">{"".join(f'<figure class="ct-quote ct-quote--{c} c-{c}"><span class="ct-quote__mark">{I("quote")}</span><blockquote>“{q}”</blockquote><cite><b>Training need</b>{need}</cite></figure>' for c, q, need in quotes)}</div>
<div class="ct-benefits">{"".join(f'<div class="ct-benefit c-{c}"><span class="ct-bub">{I(i)}</span><div><h3>{t}</h3><p>{d}</p></div></div>' for i, c, t, d in promises)}</div>
</div>
</section>''')

# ---------------------------------------------------------------- 4 ENQUIRY
areas = ["Leadership and management", "Communication", "Team collaboration", "Problem solving and decision making",
         "Sales and customer service", "Change and transformation", "And more"]
form = f'<div class="ct-form">[forminator_form id="{FORM_ID}"]</div>'
H.append(f'''<section id="ct-enquire" class="ct-section">
<div class="ct-enq">
 <div class="ct-enq__panel"><div class="ct-enq__bg">{img("IMG-03", None, *F_ENQ, pos="center 80%", alt=A_ENQ)}</div><div class="ct-enq__in">
  {head("Enquire about our programs", "What would you like your team to achieve?", "Share a few details, and we’ll connect with you to discuss the right training program for your goals.")}
  <ul class="ct-enq__list">{"".join(f'<li><span class="ct-tick">{I("check")}</span><span>{t}</span></li>' for t in areas[:-1])}<li class="ct-enq__more">{areas[-1]}</li></ul>
 </div></div>
 <div class="ct-enq__formside"><div class="ct-formcard"><div class="ct-formhead"><p class="ct-formlabel">Enquiry form</p><h3>Tell us your training requirements.</h3><p>We reply within one working day.</p></div>{form}<p class="ct-formnote">{I("lock")}<span>We use your details only to respond to this enquiry. See our {ext(SITE + "/privacy-policy/", "privacy policy")}.</span></p></div></div>
</div>
</section>''')

# ---------------------------------------------------------------- 5 THREE WAYS
ways = [("01", "g", "Ready to run", "Run an existing course", "doc", "The fastest route when one of our 1,500+ course outlines already matches what your team needs."),
        ("02", "b", "Shaped for your team", "Customize a course", "gear", "Keep a proven course and adapt it to your sector, your team and your objectives."),
        ("03", "o", "Built from scratch", "Develop a bespoke program", "bulb", "When no outline fits, we design the program around your roles, challenges and outcomes.")]
H.append(f'''<section id="ct-approach" class="ct-section ct-tint">
<div class="ct-wrap">
{head("Choose your starting point", "Three ways to build the right program", "Start from a course that already exists, or start from a blank page. Most organizations land somewhere in the middle, and that is fine.")}
<div class="ct-ways">{"".join(f'<div class="ct-way ct-card ct-hover c-{c}"><div class="ct-way__top"><span class="ct-way__n">{n}</span><span class="ct-way__ic">{I(i)}</span></div><p class="ct-way__tag">{tag}</p><h3>{t}</h3><p class="ct-way__d">{d}</p></div>' for n, c, tag, t, i, d in ways)}</div>
<div class="ct-band"><p><strong>Not sure which route fits?</strong>Tell us the goal and we will recommend one.</p><a class="ct-btn ct-btn--amber" href="#ct-enquire">Start Your Enquiry {I("arrow")}</a></div>
</div>
</section>''')

# ---------------------------------------------------------------- 6 FIT
fit = [("target", "g", "Objectives and content", "Focus the modules on the skills and behaviors your organization wants to develop."),
       ("briefcase", "b", "Examples and industry context", "Use terminology, case studies and situations from your sector and the Pakistan market."),
       ("puzzle", "o", "Activities and scenarios", "Build exercises around the real decisions, tasks and conversations your people face."),
       ("users", "p", "Roles and experience levels", "Adjust depth and pace for individual contributors, managers and senior leaders."),
       ("clock", "a", "Duration and format", "Choose the session length, schedule, group size and in-person, online or blended delivery."),
       ("route", "g", "Sequence and pathways", "Combine topics and order them into a development pathway, not a single workshop.")]
H.append(f'''<section id="ct-fit" class="ct-section">
<div class="ct-wrap">
{head("Make it relevant", "What we can fit to your team", "Customization is a conversation, not a menu. These are the parts most often adapted, and we work out together which ones matter for your program.")}
<div class="ct-fit">
 <div class="ct-fit__photo">{img("IMG-02", None, *F_FIT, pos="center 55%", alt=A_FIT)}</div>
 <div class="ct-fitgrid">{"".join(f'<div class="ct-fitcard ct-card ct-hover c-{c}"><span class="ct-ic">{I(i)}</span><div><h3>{t}</h3><p>{d}</p></div></div>' for i, c, t, d in fit)}</div>
</div>
</div>
</section>''')

# ---------------------------------------------------------------- 7 JOURNEY
steps = [("g", "Tell us your priorities", "Share your goals, the audience, rough numbers, target dates and preferred location."),
         ("b", "We clarify the requirement", "We review what you have shared and ask about anything that would shape the program."),
         ("o", "We recommend an approach", "Suggested topics, format and how much customization the requirement really needs."),
         ("p", "You review the proposal", "Content, format, timeline and investment, with time to consider it before anything is agreed.")]
H.append(f'''<section id="ct-journey" class="ct-section ct-white">
<div class="ct-wrap">
{head("From first message to training plan", "A clear next step at every stage", "You will always know what happens next, and nothing is committed until you have seen the scope and the cost.")}
<ol class="ct-steps">{"".join(f'<li class="ct-step c-{c}"><span class="ct-step__n">{i+1:02d}</span><h3>{t}</h3><p>{d}</p></li>' for i, (c, t, d) in enumerate(steps))}</ol>
</div>
</section>''')

# ---------------------------------------------------------------- 8 TOPICS (real category pages or hub category tabs)
topics = [("people", "g", "Leadership", "Lead teams and make confident decisions.", "/leadership-training-courses-in-pakistan/"),
          ("megaphone", "b", "Corporate Communication", "Share clear, consistent messages at work.", "/communication-skills-training-courses-workshops-in-pakistan/"),
          ("chat", "o", "Interpersonal Communication", "Listen well and build trust with others.", "/interpersonal-communication-skills-training-courses-workshops-in-pakistan/"),
          ("handshake", "p", "Sales", "Understand client needs and show value.", "/corporate-training-courses-in-pakistan/" + TAB["sales"]),
          ("headset", "a", "Customer Service", "Deliver professional service every time.", "/corporate-training-courses-in-pakistan/" + TAB["cs"]),
          ("puzzle", "b", "Soft Skills", "Work well together and solve problems.", "/corporate-training-courses-in-pakistan/" + TAB["team"]),
          ("sprout", "g", "Personal Development", "Grow confidence, resilience and good habits.", "/corporate-training-courses-in-pakistan/" + TAB["pd"])]
tiles = "".join(f'<a class="ct-topic ct-card ct-hover c-{c}" href="{SITE}{u}" target="_blank" rel="noopener"><span class="ct-topic__art">{I(i)}</span><div class="ct-topic__body"><h3>{t}</h3><p>{d}</p><span class="ct-topic__go">View courses {I("arrow")}</span></div></a>' for i, c, t, d, u in topics)
tiles += f'<a class="ct-topic ct-topic--all ct-card ct-hover c-a" href="{COURSES}" target="_blank" rel="noopener"><span class="ct-topic__art">{I("grid")}</span><div class="ct-topic__body"><h3>See all corporate courses</h3><p>Browse 1,500+ courses to run or adapt.</p><span class="ct-topic__go">See all {I("arrow")}</span></div></a>'
H.append(f'''<section id="ct-topics" class="ct-section">
<div class="ct-wrap">
{head("Where teams usually start", "What does your team need to strengthen?", "Any of these areas can be customized for your organization, or combined into a longer pathway.")}
<div class="ct-topicgrid">{tiles}</div>
</div>
</section>''')

# ---------------------------------------------------------------- 9 LOCATIONS (accurate map)
MAP = json.load(open(os.path.join(HERE, "..", "map", "pakistan-map.json")))
LON0, LAT0, K = 60.6, 37.3, 33.0
CX = math.cos(math.radians(30.5))
def xy(lon, lat): return ((lon - LON0) * CX * K, (LAT0 - lat) * K)
def path(rings):
    """Relative integer path (1 unit = 1px at full size): small and gzip-friendly."""
    out = []
    for r in rings:
        pts = [tuple(round(v) for v in xy(*p)) for p in r]
        s, (px, py) = [f"M{pts[0][0]},{pts[0][1]}"], pts[0]
        for x, y in pts[1:]:
            if (x, y) == (px, py): continue
            s.append(f"l{x-px},{y-py}"); px, py = x, y
        out.append("".join(s) + "z")
    return "".join(out)
W = round((77.4 - LON0) * CX * K) + 20
Hh = round((LAT0 - 23.5) * K) + 10
LBL = {"Peshawar": "l", "Islamabad": "r", "Lahore": "r", "Faisalabad": "l", "Multan": "r", "Quetta": "r", "Karachi": "r"}
pins = []
for name in LBL:  # the 7 cities on this page (the map file has more)
    lon, lat = MAP["places"][name]
    x, y = xy(lon, lat)
    side = LBL[name]
    tx, anchor = (x + 13, "start") if side == "r" else (x - 13, "end")
    pins.append(f'<g><path d="M{x:.1f},{y:.1f}c-1.6-4.4-7-8.2-7-13.2a7 7 0 0 1 14 0c0 5-5.4 8.8-7 13.2z" fill="#D9961A" stroke="#fff" stroke-width="1.5"/>'
                f'<circle cx="{x:.1f}" cy="{y-13.2:.1f}" r="2.6" fill="#fff"/>'
                f'<text x="{tx:.1f}" y="{y-8:.1f}" text-anchor="{anchor}">{name}</text></g>')
svg = (f'<svg viewBox="0 0 {W} {Hh}" role="img" aria-label="Map of Pakistan showing Peshawar, Islamabad, Lahore, Faisalabad, Multan, Quetta and Karachi">'
       f'<path d="{path(MAP["country"])}" fill="#D3E5DD" stroke="#7FAE9D" stroke-width="1.4" stroke-linejoin="round"/>'
       + "".join(f'<path d="{path(p["rings"])}" fill="none" stroke="#fff" stroke-width="1.1" stroke-linejoin="round" opacity=".9"/>' for p in MAP["provinces"])
       + "".join(pins) + '</svg>')
plans = [("pin", "g", "Multi-site delivery across Pakistan", "One program delivered at your offices, plants or project sites in different cities."),
         ("layers", "b", "Multiple cohorts and phased rollouts", "Several groups across training dates, or a company-wide rollout in phases."),
         ("flag", "o", "Pilot sessions", "Start with a pilot session before committing to the full program."),
         ("monitor", "p", "In-person, virtual or blended", "Choose the delivery mix that suits each team and location.")]
regions = [("Punjab", "Lahore · Faisalabad · Multan"), ("Sindh", "Karachi"), ("Islamabad Capital Territory", "Islamabad"),
           ("Khyber Pakhtunkhwa", "Peshawar"), ("Balochistan", "Quetta")]
H.append(f'''<section id="ct-locations" class="ct-section">
<div class="ct-wrap"><div class="ct-loc">
 <div>
  {head("Beyond a single workshop", "Planning across teams and locations?", "Training for several sites, cohorts or departments? Tell us how your organization is structured and where your people are based, and we will plan the sequencing, group sizes and delivery mix with you.")}
  <div class="ct-plans">{"".join(f'<div class="ct-plan ct-card c-{c}"><span class="ct-ic">{I(i)}</span><div><h3>{t}</h3><p>{d}</p></div></div>' for i, c, t, d in plans)}</div>
 </div>
 <div class="ct-mapcard ct-card">
  <div class="ct-map">{svg}</div>
  <p class="ct-locsum"><strong>7 locations</strong>across 4 provinces and the Islamabad Capital Territory</p>
  <ul class="ct-loclist">{"".join(f'<li><i></i><span><b>{r}:</b> {c}</span></li>' for r, c in regions)}</ul>
 </div>
</div></div>
</section>''')

# ---------------------------------------------------------------- 10 TESTIMONIALS (real, verbatim from KTI Pakistan's reviews page)
tests = [("Yes. The trainer is good and teaches you to put the skills into practice.", "Negotiation Skills Course", "Singapore Police Force", "February 23–24, 2021",
          "2023/05/Singapore-Police-Force-150x150-1.png", 150, 150),
         ("The trainer is open to engaging participants on a work level to discuss real-life challenges while enhancing the use of concepts taught.", "Balanced Scorecard Course",
          "Singapore Institute of Management Group Limited", "April 06, 2021", "2023/05/Singapore-Institute-of-Management-Group-Limited-200x96-1.png", 200, 96),
         ("Yes. Increase awareness and problem-solving skills within the company", "Resilience in Business Course", "Global PSA Singapore", "December 11, 2020",
          "2023/05/Global-PSA-Singapore.png", 168, 81)]
H.append(f'''<section id="ct-testimonials" class="ct-section ct-tint">
<div class="ct-wrap">
{head("In their own words", "What clients say", "Post-course feedback from organizations we have trained, published word for word on our reviews page.")}
<div class="ct-tests">{"".join(f'<figure class="ct-test ct-card ct-hover"><span class="ct-test__mark">{I("quote")}</span><span class="ct-test__logo"><img src="{UP}{logo}" alt="{org} logo" width="{w}" height="{h}" loading="lazy" decoding="async"></span><blockquote>“{q}”</blockquote><cite><strong>{org}</strong><span>{course}</span><span>{date}</span></cite></figure>' for q, course, org, date, logo, w, h in tests)}</div>
<p class="ct-srcnote">Read more on our {ext(SITE + "/knowles-training-institute-reviews-pakistan/", "client reviews page")}.</p>
</div>
</section>''')

# ---------------------------------------------------------------- 11 FAQ (answers from KTI's published FAQ: Nigeria Customized page + KTI Pakistan pages)
MAIL = '<a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a>'
FAQS = [
 ("How do we choose the right course?", "Start with the goal and the people involved. We hold a pre-course consultation to understand your goals and context, then recommend an existing course, a customized version or a bespoke program."),
 ("Where in Pakistan do you deliver training?", "We deliver at your premises across Pakistan, including Karachi, Lahore, Islamabad, Faisalabad, Multan, Peshawar and Quetta, or at an arranged venue that we can recommend for you."),
 ("Do you offer live online and in-house training?", "Yes. We deliver in-house at your premises, and as interactive, facilitator-led virtual sessions with the same activities as the in-person format. The two can be combined into a blended program."),
 ("How quickly will you reply to our enquiry?", f"We reply in less than 1 working day. Your enquiry goes to our training consultants, who come back to you directly. You can also email {MAIL}."),
 ("Can you train several teams or locations at once?", "Yes. We can run several cohorts across different dates and cities, roll a program out in phases, or start with a pilot session. For interactive workshops the ideal group is 5 to 15 participants."),
 ("What can be customized?", "Duration, depth and emphasis are tailored to your objectives without diluting the core capability: the content, examples, activities, level, format and the order of topics."),
 ("Can you use examples from our industry?", "Yes. We adapt the examples, terminology, activities and action plans to your sector."),
 ("What affects the quote and the lead time?", "Mainly the number of participants, the duration, the delivery format and location, and how much customization is needed. You see the scope, schedule and quotation before anything is agreed."),
 ("How far in advance should we book?", "Send your preferred dates as early as you can, especially for on-site or multi-city training. We reply within one working day to confirm availability."),
 ("Will participants receive a certificate?", "Yes. Each participant receives a certificate of training completion."),
]
def faq(q, a): return f'<details class="ct-faq" name="ct-faq"><summary><span>{q}</span>{I("plus")}</summary><div class="ct-faq__a"><p>{a}</p></div></details>'
H.append(f'''<section id="ct-faq" class="ct-section">
<div class="ct-wrap">
{head("Before you enquire", "Questions we are asked most", "Quick answers about customizing, delivering and booking corporate training in Pakistan. Something not covered here? Add it to your enquiry.")}
<div class="ct-faqs"><div class="ct-faqcol">{"".join(faq(q, a) for q, a in FAQS[0::2])}</div><div class="ct-faqcol">{"".join(faq(q, a) for q, a in FAQS[1::2])}</div></div>
</div>
</section>''')

# ---------------------------------------------------------------- 12 CLOSING CTA (skyline photo as background; promises removed, user 2026-11-19)
bens = ["Tailored to your goals", "Practical and relevant learning", "Support from Pakistan-based experts", "Results that make a difference"]
H.append(f'''<section id="ct-cta" class="ct-section">
<div class="ct-cta__bg">{img("IMG-04", None, *F_CTA, pos="center", alt=A_CTA)}</div>
<div class="ct-cta">
 <p class="ct-eyebrow">Let’s shape your team’s next step</p>
 <h2>Shape the right program for your team</h2>
 <p class="ct-cta__lead">Tell us what your people need to strengthen, and we will help you build the right learning response.</p>
 {checks(bens, "ct-checks ct-cta__ben")}
 <div class="ct-btns"><a class="ct-btn ct-btn--amber" href="#ct-enquire">Start Your Enquiry {I("arrow")}</a>{ext(COURSES, "Browse Corporate Courses " + I("arrow"), "ct-btn ct-btn--ghost")}</div>
</div>
</section>''')

# ---------------------------------------------------------------- 13 GLOBAL FOOTER (Nigeria/Qatar common footer, shared/rules/footer.md)
quick = [("Home", SITE + "/"), ("Corporate Training Courses", COURSES), ("Lunch Talks", SITE + "/lunch-talks-in-pakistan/"),
         ("Customized Training", SITE + "/customized-corporate-training-in-pakistan/"), ("About Us", SITE + "/about-us/"), ("Contact Us", SITE + "/contact-us/")]
cats = [("Leadership Training", SITE + "/leadership-training-courses-in-pakistan/"),
        ("Communication Skills", SITE + "/communication-skills-training-courses-workshops-in-pakistan/"),
        ("Customer Service", COURSES + TAB["cs"]), ("Sales Skills", COURSES + TAB["sales"]), ("Problem Solving", COURSES + TAB["ps"]),
        ("Teamwork and Collaboration", COURSES + TAB["team"]), ("Personal Development", COURSES + TAB["pd"]), ("Conflict Resolution", COURSES + TAB["conf"])]
H.append(f'''<footer id="ct-footer" class="ct-footer"><div class="ct-wrap"><div class="ct-fgrid">
<div class="ct-fcol"><a class="ct-flogo" href="{SITE}/" aria-label="Knowles Training Institute Pakistan home"><img src="{UP}2021/02/Knowles-Training-Institute-Pakistan-logo.png" alt="" width="54" height="54" loading="lazy" decoding="async"><span><b>KNOWLES</b><span>Training Institute Pakistan</span></span></a>
<p>Empowering organizations in Pakistan with world-class corporate training solutions that build skills, drive performance and support business growth.</p>
<h3 class="ct-follow">Follow Us</h3><div class="ct-social"><a href="https://www.linkedin.com/company/knowles-training-institute/" target="_blank" rel="noopener" aria-label="Knowles Training Institute on LinkedIn (opens in a new tab)">{I("linkedin")}</a><a href="https://www.facebook.com/KnowlesTrainingInstitute" target="_blank" rel="noopener" aria-label="Knowles Training Institute on Facebook (opens in a new tab)">{I("facebook")}</a></div></div>
<div class="ct-fcol"><h3>Quick Links</h3><ul>{"".join(f"<li>{ext(h, t)}</li>" for t, h in quick)}</ul></div>
<div class="ct-fcol"><h3>Course Categories</h3><ul>{"".join(f"<li>{ext(h, t)}</li>" for t, h in cats)}</ul>{ext(COURSES, "View All Categories " + I("arrow"), "ct-more")}</div>
<div class="ct-fcol ct-fcontact"><h3>Contact Us</h3><ul>
<li>{I("mail")}<a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a></li>
<li>{I("globe")}{ext(SITE + "/", "pakistan.knowlesti.com")}</li>
<li>{I("pin")}<span>Training delivered across Pakistan, onsite or online</span></li>
<li>{I("clock")}<span>We reply in less than 1 working day</span></li></ul>
{ext(SITE + "/contact-us/", "Send an Enquiry " + I("arrow"), "ct-more")}</div>
</div>
<div class="ct-fbar">© {YEAR} Knowles Training Institute Pakistan. All rights reserved.</div>
</div></footer>''')

JS = r"""<script>
(function(){var root=document.querySelector('.ct-page');if(!root)return;
root.addEventListener('click',function(e){var a=e.target.closest('a[href^="#ct-"]');if(!a)return;var t=document.getElementById(a.getAttribute('href').slice(1));if(!t)return;e.preventDefault();t.scrollIntoView({behavior:'smooth',block:'start'});if(history.replaceState)history.replaceState(null,'',a.getAttribute('href'));});
var faqs=root.querySelectorAll('details.ct-faq');faqs.forEach(function(d){d.open=false;d.addEventListener('toggle',function(){if(d.open)faqs.forEach(function(o){if(o!==d&&o.open)o.open=false;});});});
})();
</script>"""

html = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
        '<link href="https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@400;600;700&family=Source+Serif+4:ital,opsz,wght@0,8..60,600;0,8..60,700;1,8..60,500&display=swap" rel="stylesheet">\n'
        f'<style>{CSS.strip()}</style>\n<div class="ct-page">\n' + "\n".join(H) + '\n</div>\n' + JS + "\n")
open(OUT, "w").write(html)
print(len(html), "bytes")
