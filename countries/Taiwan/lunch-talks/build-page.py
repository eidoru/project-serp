#!/usr/bin/env python3
"""Lunch Talk builder for taiwan.knowlesti.com. Special run (2026-12-01): the live page's words, the mock-ups' look.

Usage:  python3 -I countries/Taiwan/lunch-talks/build-page.py [out.html]
        (default out: shared/tools/.bridge/out/taiwan-lunch-talks.html, the first paste only)

The live page 80126 (rebuilt 2026-11-30 outside this project) gives the WORDS (live-page.html; section-map.md says which
gaps the mock-ups fill); this builder gives them the look of the 5 Taiwan Lunch Talk mock-ups (DESIGN.md). Every save of
this run goes to a NEW DRAFT test page (DOMAIN.md → Lunch Talks → Test draft page), never to 80126 (section map, Q2).
Section order: checklist, … Related → CTA → FAQ → Get in touch (default 3). Form: our Lunch Talk form 82724 (Q7).
Base CSS, theme fixes, footer and script: shared/tools/kti_starter.py; the country's one map: countries/Taiwan/map/.
Techniques (never the look) from countries/Taiwan/corporate-training/build-page.py (same site, side header).
Spelling: UK. Written 2026-12-01 (Stage 2)."""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "shared", "tools"))
import kti_build as kb
import kti_starter as ks

OUT = sys.argv[1] if len(sys.argv) > 1 else ks.out_path(HERE)
S = kb.site(HERE)
D = kb.design(HERE)
X = "lt"
M = kb.country_map(os.path.join(HERE, ".."))          # the country's one map (17 places in 5 regions)

# ---------------------------------------------------------------- per country (DOMAIN.md)
COUNTRY = S.product_dir_country
SITE = S.url_site
UP = SITE + "/wp-content/uploads/"
HUB = S.url("lunch talks hub")
CHUB = S.url("corporate training courses hub")
CUSTOMIZED = S.url("customized page")
FORM_ID = S.number("lunch talk form id")
assert FORM_ID == 82724, FORM_ID                      # our Lunch Talk form (section map, answer 7), never 82708
TOPIC = "10 Ways to Overcome a Fear of Networking"
TITLE = f"{TOPIC} Lunch Talk in {COUNTRY}"
# photos: the live page's photos as stand-ins (section map → Images); final photos at Stage 4
PHOTOS = {"IMG-01": ("2026/11/lunch-talk-taiwan-hero.webp", 82704, 1344, 896, ""),
          "IMG-02": ("2026/11/lunch-talk-networking-taiwan.webp", 82705, 1344, 896, ""),
          "IMG-03": ("2026/11/lunch-talk-in-progress-taiwan.webp", 82706, 1344, 896, ""),
          "IMG-04": ("2026/11/taipei-101-dusk.webp", 82688, 1344, 896, "")}

# ---------------------------------------------------------------- helpers
E = ks.esc
ROT = D["ROT"]                       # t · r · g · p · b · gr
def col(i, rot=ROT): return "c-" + rot[i % len(rot)]
def split2(text):
    w = text.split()
    k = min(range(1, len(w)), key=lambda k: abs(len(" ".join(w[:k])) - len(" ".join(w[k:]))))
    return [" ".join(w[:k]), " ".join(w[k:])]
def hand(text, cls=""):
    return (f'<p class="lt-hand {cls}" aria-hidden="true">' + "".join(f"<span>{E(x)}</span>" for x in split2(text))
            + '<svg viewBox="0 0 90 10"><path d="M3 7C28 4 58 3 87 3" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"/></svg></p>')
def head(label, h2, intro=None, note="", cls=""):
    s = f'<p class="lt-eyebrow">{E(label)}</p><h2 class="lt-h2">{E(h2)}</h2>' + (f'<p class="lt-intro">{E(intro)}</p>' if intro else "")
    return f'<div class="lt-top {cls}"><div class="lt-head">{s}</div>{note}</div>'
def gi(name): return f'<span class="lt-gi">{I(name)}</span>'          # bright glyph, no circle
def ri(name): return f'<span class="lt-ri">{I(name)}</span>'          # solid round icon tile
def ti(name): return f'<span class="lt-ti">{I(name)}</span>'          # big round tinted icon (cards)
def btn(href, text, kind=""):
    cls = "lt-btn" + (f" lt-btn--{kind}" if kind else "")
    arrow = I("arrow")
    return f'<a class="{cls}" href="{href}">{E(text)}{arrow}</a>' if href.startswith("#") else kb.ext(href, E(text) + arrow, cls)
def band(icon, h, line, buttons):
    return (f'<div class="lt-band">{ri(icon)}<div class="lt-band__t"><h3>{E(h)}</h3>' + (f'<p>{E(line)}</p>' if line else "")
            + f'</div><div class="lt-btns">{buttons}</div></div>')
def photo(slot, cls="", hero=False, pos="center"):
    s = ks.img(X, UP, slot, PHOTOS[slot], None, hero, pos)
    return s.replace(f'class="{X}-img {X}-lowhide', f'class="{X}-img {X}-lowhide {cls}') if cls else s
def ticks(items): return "<ul class=\"lt-ticks\">" + "".join(f"<li>{I('tick')}<span>{E(t)}</span></li>" for t in items) + "</ul>"
H = []
def sec(sid, bg, body):
    H.append(f'<section id="{X}-{sid}" class="{X}-section {X}-s-{sid} {X}-{bg}"><div class="{X}-wrap">\n{body}\n</div></section>')

# ---------------------------------------------------------------- icons (24×24 line glyphs; class "f" shapes get a soft fill)
LINE = {
    'cal': '<rect class="f" x="3.5" y="5" width="17" height="15.5" rx="2"/><path d="M8 3v4M16 3v4M3.5 10h17M8 14h.01M12 14h.01M16 14h.01M8 17h.01M12 17h.01"/>',
    'users': '<circle class="f" cx="12" cy="8.5" r="3.2"/><path class="f" d="M6.5 19.5c.2-3.3 2.5-5.4 5.5-5.4s5.3 2.1 5.5 5.4z"/><path d="M7.3 5.3a2.5 2.5 0 1 0-1.6 4.6M2 17.3c.1-2.5 1.3-4.3 3.4-5M16.7 5.3a2.5 2.5 0 1 1 1.6 4.6M22 17.3c-.1-2.5-1.3-4.3-3.4-5"/>',
    'person': '<circle class="f" cx="12" cy="8" r="4"/><path class="f" d="M4.5 20.5c.3-4.3 3.4-7 7.5-7s7.2 2.7 7.5 7z"/>',
    'laptop': '<rect class="f" x="4.5" y="5" width="15" height="10.5" rx="1.4"/><path d="M2 19h20M10 19h4"/>',
    'monitor': '<rect class="f" x="3" y="4" width="18" height="12.5" rx="1.5"/><path d="M12 16.5V20M8 20h8"/>',
    'pin': '<path class="f" d="M12 21.5s7-6.3 7-11.5a7 7 0 0 0-14 0c0 5.2 7 11.5 7 11.5z"/><circle cx="12" cy="10" r="2.6"/>',
    'target': '<circle class="f" cx="11" cy="13" r="8"/><circle cx="11" cy="13" r="4"/><path d="M11 13 20 4M16.6 4.4v3h3"/>',
    'chart': '<path d="M3.5 20.5h17"/><path class="f" d="M5.5 20V14h3v6M10.5 20v-9.5h3V20M15.5 20V6h3v14"/>',
    'trend': '<path d="M3 17.5 9 11.5l4 4 8-8.5M15.5 7H21v5.5"/>',
    'flag': '<path d="M6 21.5v-19"/><path class="f" d="M6 3.5h12.5l-2.8 4.2 2.8 4.3H6"/>',
    'shield': '<path class="f" d="M12 2.8 4.5 5.5V11c0 5 3 8.6 7.5 10.2 4.5-1.6 7.5-5.2 7.5-10.2V5.5z"/><path d="m8.7 11.8 2.4 2.4 4.3-4.5"/>',
    'bulb': '<path class="f" d="M12 3a6.2 6.2 0 0 0-4 11c.8.7 1.2 1.5 1.2 2.2v.3h5.6v-.3c0-.7.4-1.5 1.2-2.2A6.2 6.2 0 0 0 12 3z"/><path d="M9.2 18.5h5.6M10.2 21h3.6"/>',
    'chat': '<path class="f" d="M12 4c-5 0-9 3.2-9 7.2 0 2 1 3.8 2.7 5.1L5 20l4-1.8c1 .3 2 .4 3 .4 5 0 9-3.2 9-7.2S17 4 12 4z"/><path d="M8.5 11.3h.01M12 11.3h.01M15.5 11.3h.01" stroke-width="2.6"/>',
    'swap': '<path d="M4 8h13M13.5 4.5 17 8l-3.5 3.5M20 16H7M10.5 12.5 7 16l3.5 3.5"/>',
    'puzzle': '<path class="f" d="M5 7h3.5a2 2 0 1 1 4 0H16v3.5a2 2 0 1 1 0 4V18h-3.5a2 2 0 1 0-4 0H5v-3.5a2 2 0 1 0 0-4z"/>',
    'share': '<circle class="f" cx="18" cy="5.5" r="2.8"/><circle class="f" cx="6" cy="12" r="2.8"/><circle class="f" cx="18" cy="18.5" r="2.8"/><path d="m8.5 10.7 7-3.9M8.5 13.3l7 3.9"/>',
    'clipboard': '<path class="f" d="M8 4.5H5.5v16h13v-16H16"/><rect x="8" y="2.8" width="8" height="3.7" rx="1"/><path d="m8.5 13.5 2.3 2.3 4.7-4.7"/>',
    'sprout': '<path d="M12 21v-9"/><path class="f" d="M12 12c0-4.2 3-6.8 8-6.8 0 4.8-3.2 6.8-8 6.8zM12 15.5c0-3-2.5-5.1-7-5.1 0 3.7 2.6 5.1 7 5.1z"/>',
    'spark': '<path class="f" d="M12 2.5 14 9l6.5 3-6.5 3-2 6.5-2-6.5-6.5-3L10 9z"/>',
    'globe': '<circle class="f" cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 2.8 4 6 4 9s-1 6.2-4 9c-3-2.8-4-6-4-9s1-6.2 4-9z"/>',
    'heart': '<path class="f" d="M12 20.5S3.5 15.3 3.5 9.2A4.6 4.6 0 0 1 12 6.6a4.6 4.6 0 0 1 8.5 2.6c0 6.1-8.5 11.3-8.5 11.3z"/>',
    'clock': '<circle class="f" cx="12" cy="12" r="9"/><path d="M12 7v5.2l3.4 2"/>',
    'building': '<path class="f" d="M5 21V5l7-2.5L19 5v16"/><path d="M3 21h18M9 9h1.5M13.5 9H15M9 13h1.5M13.5 13H15M10.5 21v-4h3v4"/>',
    'handshake': '<path d="m2 8.5 4-2.5 4.5 1 2.5-1 4.5.5 4.5 2.5M4 7l-2 8 3.5 3M20 7.5l2 7.5-3.5 3M8.5 11.5l3-2.5 7 6.5a1.5 1.5 0 0 1-2.1 2.1L13 14.5M16.3 17.7a1.5 1.5 0 0 1-2.1 2.1L11.5 17M14 19.7a1.5 1.5 0 0 1-2.1.4L8 17"/>',
    'star': '<path class="f" d="m12 3 2.7 5.8 6.3.8-4.6 4.4 1.2 6.3-5.6-3.1-5.6 3.1 1.2-6.3L3 9.6l6.3-.8z"/>',
    'sliders': '<path d="M4 7h9M18 7h2M4 12h3M12 12h8M4 17h10M19 17h1"/><circle class="f" cx="15.5" cy="7" r="2.2"/><circle class="f" cx="9.5" cy="12" r="2.2"/><circle class="f" cx="16.5" cy="17" r="2.2"/>',
    'layers': '<path class="f" d="m12 3 9 4.8-9 4.8-9-4.8z"/><path d="M3.5 12.2l8.5 4.5 8.5-4.5M3.5 16.5 12 21l8.5-4.5"/>',
    'network': '<rect class="f" x="9.5" y="3" width="5" height="4.5" rx="1"/><rect class="f" x="3" y="16" width="5" height="4.5" rx="1"/><rect class="f" x="16" y="16" width="5" height="4.5" rx="1"/><path d="M12 7.5v4M5.5 16v-4.5h13V16"/>',
    'mail': '<rect class="f" x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6.5 8.5 6.5 8.5-6.5"/>',
    'tick': '<path d="m5 12.5 4.5 4.5L19 7.5" stroke-width="2.4"/>',
    'tickc': '<circle class="f" cx="12" cy="12" r="9"/><path d="m8 12.3 2.8 2.8 5.2-5.4" stroke-width="2.2"/>',
    'arrow': '<path d="M4 12h15M13 6l6 6-6 6"/>',
    'down': '<path d="m6 9 6 6 6-6" stroke-width="2.2"/>',
    'alert': '<circle class="f" cx="12" cy="12" r="9"/><path d="M12 7v6M12 16.6h.01" stroke-width="2.4"/>',
    'info': '<circle class="f" cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.4h.01" stroke-width="2.4"/>',
    'cup': '<path class="f" d="M4 8h12v6.5a4.5 4.5 0 0 1-4.5 4.5h-3A4.5 4.5 0 0 1 4 14.5z"/><path d="M16 9.5h1.8a2.3 2.3 0 0 1 0 4.6H16M8 2.5c-.8 1 .8 2 0 3M12 2.5c-.8 1 .8 2 0 3"/>',
    'search': '<circle class="f" cx="11" cy="11" r="7"/><path d="m16.2 16.2 4.8 4.8"/>',
    'sad': '<circle class="f" cx="12" cy="12" r="9"/><path d="M8.3 16.2c1-1.3 2.2-1.9 3.7-1.9s2.7.6 3.7 1.9M9 9.6h.01M15 9.6h.01" stroke-width="2.4"/>',
    'ear': '<path class="f" d="M7 9.5a5.5 5.5 0 0 1 11 0c0 2.4-1.2 3.6-2.4 4.8-1 1-1.4 1.8-1.6 3.2-.3 2-1.6 3-3.2 3-1.7 0-3-1.2-3-2.8"/><path d="M10 10a2.5 2.5 0 0 1 5 0c0 1.4-1.3 1.9-1.8 2.8"/>',
    'card': '<rect class="f" x="2.5" y="6" width="19" height="12.5" rx="2"/><circle cx="8" cy="11.2" r="1.8"/><path d="M5.5 15.5c.5-1.2 1.4-1.8 2.5-1.8s2 .6 2.5 1.8M13.5 10.5h5M13.5 13.5h3.5"/>',
    'send': '<path class="f" d="M21 3 3 10.5l7 2.5 2.5 7z"/><path d="m10 13 4.5-4.5"/>',
}
def I(name):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true">{LINE[name]}</svg>')

# ---------------------------------------------------------------- CSS (this page's own look; the base CSS is in kti_starter)
def smoother(stops=14, end=55):
    """U27: a smootherstep fade, transparent at 0 to solid at `end`% of the photo's width, no kinks."""
    out = []
    for k in range(stops):
        t = k / (stops - 1)
        a = t ** 3 * (t * (t * 6 - 15) + 10)
        out.append(f"rgba(0,0,0,{a:.3f}) {end * t:.1f}%")
    return "linear-gradient(90deg," + ",".join(out) + ")"

CSS = r"""
/* ---- page frame */
#main:has(.lt-page){padding:0!important}
.post-content:has(.lt-page)>p:empty{display:none!important}
.lt-page{--pad:48px;--gut:40px;--line:#E3E8EA;--cl:#E4E9EA;--sh:0 12px 28px -18px rgba(11,22,34,.28);--ch:#A93020;container-name:lt;background:var(--cr);color:var(--ink);letter-spacing:0}
.lt-page svg{width:100%;height:100%}
.lt-page svg .f{fill:currentColor;fill-opacity:.16}
.lt-page p,.lt-page li,.lt-page q,.lt-page time{font-family:var(--bf);letter-spacing:0}
.lt-page .lt-section{overflow:hidden;padding:var(--pad) 0}
.lt-page .lt-wrap{position:relative;z-index:1;max-width:1240px;padding:0 var(--gut)}
.lt-page .lt-cream{background:var(--cr)}
.lt-page .lt-sea{background:var(--sea)}
.lt-page .c-r{--cc:var(--r);--ct:#FDECE9;--ck:#B3321F;--cf:#fff}
.lt-page .c-b{--cc:var(--b);--ct:#E6F1FD;--ck:#1565B5;--cf:#fff}
.lt-page .c-gr{--cc:var(--gr);--ct:#E7F3E9;--ck:#2B6B35;--cf:#fff}
.lt-page .c-p{--cc:var(--p);--ct:#F1EAFA;--ck:#6230A0;--cf:#fff}
.lt-page .c-g{--cc:var(--g);--ct:#FDF2DE;--ck:#8A5A06;--cf:#2B2205}
.lt-page .c-tl{--cc:var(--tl);--ct:#E3F2F1;--ck:#1D6B67;--cf:#fff}
.lt-page .c-t{--cc:var(--t);--ct:#E2EFEE;--ck:#0C5757;--cf:#fff}
/* ---- type: Outfit headings (tight), Inter body */
.lt-page h1,.lt-page h2{letter-spacing:-.015em!important}
.lt-page h3{font-family:var(--hf)!important;font-size:18px!important;line-height:1.25!important;font-weight:600!important;letter-spacing:-.005em!important;color:var(--n)!important;margin:0!important}
/* ---- section header: spaced label, H2, intro; a handwritten line at the right */
.lt-page .lt-top{display:flex;align-items:flex-start;justify-content:space-between;gap:16px 40px;margin-bottom:30px}
.lt-page .lt-head{flex:1 1 auto;min-width:0;max-width:860px}
.lt-page .lt-eyebrow{font:600 12px/1.4 var(--bf)!important;letter-spacing:.24em!important;text-transform:uppercase;color:var(--t);margin:0}
.lt-page .lt-h2{font-size:clamp(30px,3.5cqi,44px)!important;line-height:1.08!important;font-weight:700!important;color:var(--n)!important;margin:10px 0 0!important;text-wrap:balance}
.lt-page .lt-intro{font-size:17.5px;line-height:1.55;color:var(--ink);margin:12px 0 0;max-width:780px}
.lt-page .lt-hand{display:none;flex:none;margin:8px 14px 0 0;transform:rotate(-6deg);font:500 28px/1.1 Caveat,cursive!important;color:var(--n);text-align:center}
.lt-page .lt-hand span{display:block}
.lt-page .lt-hand svg{width:84px;height:10px;margin:6px auto 0;color:var(--g)}
/* ---- shared parts */
.lt-page .lt-gi{flex:none;display:block;width:42px;height:42px;color:var(--cc)}
.lt-page .lt-ri{flex:none;width:52px;height:52px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:var(--cc);color:var(--cf,#fff)}
.lt-page .lt-ri svg{width:50%;height:50%}
.lt-page .lt-ri svg .f{fill-opacity:.28}
.lt-page .lt-ti{flex:none;width:68px;height:68px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:var(--ct);color:var(--cc)}
.lt-page .lt-ti svg{width:46%;height:46%}
.lt-page .lt-hover{transition:transform .35s cubic-bezier(.2,.7,.2,1),box-shadow .35s cubic-bezier(.2,.7,.2,1)}
.lt-page .lt-hover:hover{transform:translateY(-3px);box-shadow:0 18px 32px -18px color-mix(in srgb,var(--cc,#0B1622) 60%,transparent)}
.lt-page .lt-grid{display:grid;grid-template-columns:minmax(0,1fr);gap:16px}
.lt-page .lt-card{position:relative;display:flex;flex-direction:column;gap:10px;min-width:0;padding:24px 22px;border-radius:16px;background:#fff;border:1px solid var(--cl);box-shadow:var(--sh)}
.lt-page .lt-card p{font-size:15px;line-height:1.5;color:var(--ink);margin:0}
.lt-page .lt-ctr .lt-card{align-items:center;text-align:center}
.lt-page .lt-btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:50px;padding:10px 24px;border-radius:8px;border:1.5px solid var(--c);font:600 15.5px/1.2 var(--bf)!important;background:var(--c);color:#fff!important;text-align:center;transition:background .2s,color .2s,border-color .2s,transform .2s}
.lt-page .lt-btn svg{flex:none;width:18px;height:18px}
.lt-page .lt-btn:hover{background:var(--ch);border-color:var(--ch);transform:translateY(-1px)}
.lt-page .lt-btn--out{background:transparent;border-color:var(--n);color:var(--n)!important}
.lt-page .lt-btn--out:hover{background:var(--n);border-color:var(--n);color:#fff!important}
.lt-page .lt-btn--ghost{background:transparent;border-color:rgba(255,255,255,.92)}
.lt-page .lt-btn--ghost:hover{background:#fff;border-color:#fff;color:var(--d)!important}
.lt-page .lt-btns{display:flex;flex-wrap:wrap;gap:12px}
.lt-page .lt-s-hero .lt-btn,.lt-page .lt-s-cta .lt-btn{white-space:nowrap}
.lt-page .lt-ticks li{display:flex;align-items:flex-start;gap:10px;font-size:15px;line-height:1.45;color:var(--ink);margin:0 0 8px}
.lt-page .lt-ticks li:last-child{margin-bottom:0}
.lt-page .lt-ticks svg{flex:none;width:18px;height:18px;margin-top:2px;color:var(--cc,var(--t))}
/* card band (D8): deep teal, white text, a white round icon, the red button */
.lt-page .lt-band{display:flex;flex-wrap:wrap;align-items:center;gap:14px 22px;margin-top:24px;padding:20px 24px;background:var(--d);border-radius:16px;box-shadow:0 14px 30px -18px rgba(7,66,68,.55)}
.lt-page .lt-band .lt-ri{background:#fff;color:var(--d)}
.lt-page .lt-band__t{flex:1 1 280px;min-width:0}
.lt-page .lt-band__t h3{font-size:20px!important;color:#fff!important}
.lt-page .lt-band__t p{font-size:15px;line-height:1.45;color:rgba(255,255,255,.88);margin:4px 0 0}
.lt-page .lt-img{position:relative;border-radius:18px;min-width:0;aspect-ratio:16/10;box-shadow:0 18px 38px -22px rgba(11,22,34,.5)}
.lt-page .lt-img picture{position:absolute;inset:0;display:block;border-radius:inherit;overflow:hidden}
.lt-page .lt-img img{display:block;max-width:none}
/* photo beside a card grid: exactly as tall as the grid (U13) */
.lt-page .lt-split{display:grid;grid-template-columns:minmax(0,1fr);gap:20px}
/* ---- 1 hero */
.lt-page .lt-s-hero{padding-bottom:0}
.lt-page .lt-hero__grid{display:grid;grid-template-columns:minmax(0,1fr);gap:28px;align-items:center}
.lt-page .lt-s-hero h1{font-size:clamp(36px,4.5cqi,58px)!important;line-height:1.06!important;font-weight:700!important;color:var(--n)!important;margin:14px 0 14px!important;text-wrap:balance}
.lt-page .lt-s-hero h1 span{color:var(--t)}
.lt-page .lt-tag{font:600 12.5px/1.5 var(--bf)!important;letter-spacing:.22em;text-transform:uppercase;color:var(--t);margin:0 0 14px!important}
.lt-page .lt-hero__lead{font-size:clamp(16.5px,1.6cqi,19px);line-height:1.55;color:var(--ink);max-width:600px;margin:0 0 26px!important}
.lt-page .lt-hero__photo{position:relative;min-width:0}
.lt-page .lt-hero__photo .lt-img{aspect-ratio:4/3;border-radius:22px}
.lt-page .lt-chips{display:flex;flex-wrap:wrap;gap:10px;margin:0;padding:0;list-style:none}
.lt-page .lt-chip{display:inline-flex;align-items:center;gap:10px;padding:9px 14px 9px 9px;border-radius:14px;background:#fff;box-shadow:0 12px 26px -14px rgba(11,22,34,.4);font:600 14.5px/1.2 var(--bf);color:var(--n)}
.lt-page .lt-chip .lt-ri{width:36px;height:36px}
.lt-page .lt-facts{position:relative;z-index:2;margin-top:44px;background:#E4F0EE;border-top:1px solid #D2E5E2}
.lt-page .lt-facts ul{display:grid;grid-template-columns:minmax(0,1fr);gap:4px 24px;padding-top:16px;padding-bottom:16px}
.lt-page .lt-fact{display:flex;align-items:center;gap:12px;padding:8px 0;min-width:0;font:600 15.5px/1.3 var(--bf);color:var(--n)}
.lt-page .lt-fact .lt-gi{width:30px;height:30px;color:var(--t)}
/* ---- 2 about: H2 + definition left, worry → reframe rows right, 3 cards below */
.lt-page .lt-about{display:grid;grid-template-columns:minmax(0,1fr);gap:28px 48px;margin-bottom:28px;align-items:center}
.lt-page .lt-about .lt-top{margin-bottom:0}
.lt-page .lt-aka{margin-top:22px}
.lt-page .lt-aka h3{font-family:var(--bf)!important;font-size:15px!important;margin-bottom:10px!important}
.lt-page .lt-pills{display:flex;flex-wrap:wrap;gap:8px}
.lt-page .lt-pills li{padding:7px 14px;border-radius:999px;background:#D3E7E4;font:500 13.5px/1.3 var(--bf);color:#20484A}
.lt-page .lt-refr{display:grid;gap:12px}
.lt-page .lt-refr li{display:grid;grid-template-columns:minmax(0,1fr);gap:8px;padding:8px;border-radius:16px;background:rgba(255,255,255,.55);border:1px solid #D2E5E2}
.lt-page .lt-worry,.lt-page .lt-better{display:flex;align-items:center;gap:14px;min-width:0;padding:14px 16px;border-radius:12px}
.lt-page .lt-worry{background:var(--ct)}
.lt-page .lt-worry .lt-gi{width:36px;height:36px}
.lt-page .lt-worry q{font:500 16px/1.35 var(--bf);color:var(--n)}
.lt-page .lt-better{background:#fff}
.lt-page .lt-better .lt-gi{width:34px;height:34px;color:var(--t)}
.lt-page .lt-better b{font:600 15.5px/1.35 var(--bf);color:var(--n)}
.lt-page .lt-refr__arr{display:flex;align-items:center;justify-content:center;color:var(--n)}
.lt-page .lt-refr__arr svg{width:22px;height:22px;transform:rotate(90deg)}
.lt-page .lt-pts .lt-card{gap:14px}
.lt-page .lt-pts .lt-ri{width:46px;height:46px}
/* ---- 3 framework: 10 cards, number top-left, big coloured icon */
.lt-page .lt-fw{display:grid;grid-template-columns:minmax(0,1fr);gap:14px}
.lt-page .lt-fwc{position:relative;display:flex;flex-direction:column;align-items:center;text-align:center;gap:8px;min-width:0;padding:22px 18px 22px;border-radius:16px;background:#fff;border:1px solid var(--cl);box-shadow:var(--sh)}
.lt-page .lt-fwc i{position:absolute;left:18px;top:16px;font:700 16px/1 var(--hf);font-style:normal;color:var(--t)}
.lt-page .lt-fwc .lt-gi{width:50px;height:50px;margin:6px 0 4px}
.lt-page .lt-fwc .lt-gi svg .f{fill-opacity:.3}
.lt-page .lt-fwc h3{font-size:17px!important}
.lt-page .lt-fwc p{font-size:14.5px;line-height:1.45;color:var(--ink);margin:0}
/* ---- 4 session formats: timeline rows, then the 5-step flow strip */
.lt-page .lt-tl{position:relative;padding:8px 22px;border-radius:18px;background:#fff;border:1px solid var(--cl);box-shadow:var(--sh)}
.lt-page .lt-tlr{position:relative;display:grid;grid-template-columns:52px minmax(0,1fr);grid-template-areas:"i w" "i t";gap:0 16px;align-items:start;padding:16px 0;border-top:1px solid var(--line)}
.lt-page .lt-tlr:first-child{border-top:0}
.lt-page .lt-tlr .lt-ri{grid-area:i}
.lt-page .lt-tlr>div{grid-area:t;min-width:0}
.lt-page .lt-dot{display:none}
.lt-page .lt-tlr time{grid-area:w;display:block;font:700 15px/1.2 var(--bf);color:var(--n);margin-bottom:4px}
.lt-page .lt-tlr h3{display:flex;flex-wrap:wrap;align-items:center;gap:6px 10px}
.lt-page .lt-tlr p{font-size:15px;line-height:1.45;color:var(--ink);margin:4px 0 0}
.lt-page .lt-tlr small{display:block;font-size:14px;line-height:1.4;color:var(--mut);margin-top:3px}
.lt-page .lt-pop{display:inline-block;padding:3px 10px;border-radius:999px;background:var(--c);color:#fff;font:600 12px/1.4 var(--bf);letter-spacing:.02em}
.lt-page .lt-flow{margin-top:20px;padding:22px 24px;border-radius:18px;background:#fff;border:1px solid var(--cl);box-shadow:var(--sh)}
.lt-page .lt-flow>h3{display:flex;align-items:center;gap:12px;font-size:20px!important;margin-bottom:18px!important}
.lt-page .lt-flow>h3 .lt-gi{width:32px;height:32px;color:var(--t)}
.lt-page .lt-steps{display:grid;grid-template-columns:minmax(0,1fr);gap:14px}
.lt-page .lt-step{display:flex;gap:14px;align-items:flex-start;min-width:0;padding:14px;border-radius:14px;background:var(--ct)}
.lt-page .lt-step .lt-sq{flex:none;width:48px;height:48px;border-radius:12px;display:flex;align-items:center;justify-content:center;background:#fff;color:var(--cc)}
.lt-page .lt-step .lt-sq svg{width:58%;height:58%}
.lt-page .lt-step small{display:block;font:600 12px/1.3 var(--bf);letter-spacing:.14em;text-transform:uppercase;color:var(--ck)}
.lt-page .lt-step h3{font-size:17px!important;margin:2px 0 4px!important}
.lt-page .lt-step p{font-size:14.5px;line-height:1.45;color:var(--ink);margin:0}
/* ---- 5 audience · 8 customise: white cards with a big round tinted icon */
.lt-page .lt-note{margin:22px auto 0;max-width:860px;text-align:center;font:500 16.5px/1.5 var(--bf);color:var(--n)}
/* ---- 6 workplace */
.lt-page .lt-wk .lt-card{align-items:center;text-align:center;padding:22px 18px}
/* ---- 7 delivery: header row with the photo, 3 tinted cards */
.lt-page .lt-dhead{display:grid;grid-template-columns:minmax(0,1fr);gap:24px;margin-bottom:28px;align-items:center}
.lt-page .lt-dhead .lt-top{margin:0}
.lt-page .lt-dels{display:grid;grid-template-columns:minmax(0,1fr);gap:16px}
.lt-page .lt-del{display:flex;flex-direction:column;gap:12px;min-width:0;padding:24px 22px 0;border-radius:18px;background:var(--ct);border:1px solid color-mix(in srgb,var(--cc) 22%,transparent);overflow:hidden}
.lt-page .lt-del__h{display:flex;align-items:center;gap:14px}
.lt-page .lt-del__h h3{font-size:22px!important}
.lt-page .lt-del__h small{display:block;font:500 14px/1.3 var(--bf);color:var(--ck);margin-top:3px}
.lt-page .lt-del>p{font-size:15px;line-height:1.5;color:var(--ink);margin:0}
.lt-page .lt-del .lt-ticks{flex:1}
.lt-page .lt-best{display:flex;align-items:center;gap:12px;margin:4px -22px 0;padding:16px 22px;border-top:1px solid color-mix(in srgb,var(--cc) 22%,transparent);background:rgba(255,255,255,.55);font-size:14.5px;line-height:1.45;color:var(--ink)}
.lt-page .lt-best .lt-gi{width:28px;height:28px}
.lt-page .lt-best b{color:var(--n)}
/* ---- 9 locations: the floating map left, region rows right */
.lt-page .lt-loc{display:grid;grid-template-columns:minmax(0,1fr);gap:28px;align-items:center}
.lt-page .lt-map{width:100%;max-width:500px;margin:0 auto}
.lt-page .lt-map svg{height:auto}
.lt-page .lt-map figcaption{text-align:center;font-size:13.5px;color:var(--mut);margin-top:6px}
.lt-page .lt-stats{display:flex;flex-wrap:wrap;gap:10px;margin-bottom:14px}
.lt-page .lt-stats span{display:inline-flex;align-items:baseline;gap:6px;padding:6px 14px;border-radius:999px;background:#fff;border:1px solid var(--cl);font:500 14px/1.3 var(--bf);color:var(--ink)}
.lt-page .lt-stats b{font:700 18px/1 var(--hf);color:var(--t)}
.lt-page .lt-regs{display:grid;gap:10px}
.lt-page .lt-reg{display:flex;align-items:center;gap:16px;min-width:0;padding:12px 16px;border-radius:14px;background:#fff;border:1px solid var(--cl);box-shadow:0 6px 16px -12px rgba(11,22,34,.25)}
.lt-page .lt-reg .lt-sq{flex:none;width:44px;height:44px;border-radius:12px;display:flex;align-items:center;justify-content:center;background:var(--ct);color:var(--cc)}
.lt-page .lt-reg .lt-sq svg{width:56%;height:56%}
.lt-page .lt-reg h3{font-size:17px!important}
.lt-page .lt-reg p{font-size:14.5px;line-height:1.45;color:var(--ink);margin:2px 0 0}
.lt-page .lt-info{display:flex;gap:10px;align-items:flex-start;margin-top:14px;font-size:14px;line-height:1.5;color:var(--ink)}
.lt-page .lt-info svg{flex:none;width:20px;height:20px;color:var(--b);margin-top:1px}
.lt-page .lt-sites{margin-top:16px;padding:18px 22px;border-radius:14px;background:#E4F0EE;border:1px solid #D2E5E2}
.lt-page .lt-sites h3{margin-bottom:10px!important}
.lt-page .lt-sites ul{display:grid;grid-template-columns:minmax(0,1fr);gap:8px 24px}
/* ---- 10 related: wave-header cards */
.lt-page .lt-talk{position:relative;display:flex;flex-direction:column;min-width:0;border-radius:18px;background:#fff;border:1px solid var(--cl);box-shadow:var(--sh);overflow:hidden;color:inherit}
.lt-page .lt-talk__top{position:relative;height:112px;background:var(--ct);display:flex;align-items:center;justify-content:flex-end;padding:0 26px 18px;color:var(--cc)}
.lt-page .lt-talk__top>svg:first-child{width:64px;height:64px;opacity:.35}
.lt-page .lt-wave{position:absolute;left:0;right:0;bottom:-1px;height:40px;color:#fff}
.lt-page .lt-talk .lt-ri{position:absolute;left:22px;top:74px;z-index:2;width:58px;height:58px;box-shadow:0 0 0 5px #fff}
.lt-page .lt-talk__b{display:grid;grid-template-columns:minmax(0,1fr) auto;grid-template-areas:"h a" "p a";gap:6px 14px;align-items:center;padding:30px 22px 22px}
.lt-page .lt-talk__b h3{grid-area:h;font-size:20px!important}
.lt-page .lt-talk__b p{grid-area:p;font-size:15px;line-height:1.45;color:var(--ink);margin:0}
.lt-page .lt-go{grid-area:a;flex:none;width:42px;height:42px;padding:10px;border-radius:50%;background:var(--ct);color:var(--ck);transition:transform .3s,background .3s,color .3s}
.lt-page .lt-talk:hover .lt-go{transform:translateX(4px);background:var(--cc);color:var(--cf)}
/* ---- 11 cta: deep teal, the photo fading in from the right */
.lt-page .lt-s-cta{position:relative;padding:0;background:var(--d)}
.lt-page .lt-cta__bg{position:absolute!important;right:0;top:0;bottom:0;width:50%;border-radius:0!important;aspect-ratio:auto!important;box-shadow:none!important;-webkit-mask-image:@@FADE;mask-image:@@FADE}
.lt-page .lt-cta__bg picture{border-radius:0!important}
.lt-page .lt-s-cta .lt-wrap{padding-top:60px;padding-bottom:56px}
.lt-page .lt-cta__copy{position:relative;z-index:2}
.lt-page .lt-s-cta .lt-eyebrow{color:#CFE6E3}
.lt-page .lt-s-cta .lt-h2{color:#fff!important;font-size:clamp(32px,4cqi,50px)!important}
.lt-page .lt-s-cta .lt-intro{color:rgba(255,255,255,.92);font-size:18px}
.lt-page .lt-s-cta .lt-btns{margin-top:28px}
.lt-page .lt-s-cta .lt-hand{margin:26px 0 0 6px;color:#fff;text-align:left}
.lt-page .lt-s-cta .lt-hand svg{margin-left:40px}
/* ---- 12 faq: two numbered columns */
.lt-page .lt-faqs{display:grid;grid-template-columns:minmax(0,1fr);gap:10px 18px}
.lt-page .lt-faqcol{display:grid;gap:10px;align-content:start;min-width:0}
.lt-page .lt-faq{margin:0;background:#fff;border:1px solid var(--cl);border-radius:14px;overflow:hidden;box-shadow:0 6px 16px -12px rgba(11,22,34,.25)}
.lt-page .lt-faq summary{gap:16px;min-height:68px;padding:10px 18px 10px 14px;font:600 16px/1.35 var(--bf);color:var(--n)}
.lt-page .lt-faq summary b{flex:none;width:38px;height:38px;border-radius:50%;background:#E4F0EE;color:var(--t);display:flex;align-items:center;justify-content:center;font:700 15px/1 var(--bf)}
.lt-page .lt-faq summary span{flex:1 1 auto;min-width:0}
.lt-page .lt-faq summary>svg{flex:none;width:20px;height:20px;color:var(--t);transition:transform .25s}
.lt-page .lt-faq[open] summary>svg{transform:rotate(180deg)}
.lt-page .lt-faq__a{padding:0 22px 18px 68px}
.lt-page .lt-faq__a p{font-size:15.5px;line-height:1.55;color:var(--ink)}
/* ---- 13 get in touch: form card left, promises + help + direct contact right */
.lt-page .lt-enq{display:grid;grid-template-columns:minmax(0,1fr);gap:18px}
.lt-page .lt-fcard{min-width:0;padding:28px;border-radius:18px;background:#fff;border:1px solid var(--cl);box-shadow:var(--sh)}
.lt-page .lt-fcard>h3{font-size:24px!important;margin-top:8px!important}
.lt-page .lt-fcard>p{font-size:15px;color:var(--mut);margin:4px 0 20px}
.lt-page .lt-fcard>p.lt-eyebrow{font-size:12px;margin:0}
.lt-page .lt-fcard>p.lt-priv{font-size:14px;margin:14px 0 0}
.lt-page .lt-priv a{color:var(--t);text-decoration:underline}
.lt-page .lt-side{display:flex;flex-direction:column;gap:12px;min-width:0}
.lt-page .lt-prom{display:flex;align-items:center;gap:16px;padding:18px 20px;border-radius:16px;background:var(--ct);border:1px solid color-mix(in srgb,var(--cc) 22%,transparent)}
.lt-page .lt-prom h3{font-size:19px!important}
.lt-page .lt-prom p{font-size:15px;line-height:1.45;color:var(--ink);margin:3px 0 0}
.lt-page .lt-help{padding:20px 22px;border-radius:16px;background:#fff;border:1px solid var(--cl);box-shadow:var(--sh)}
.lt-page .lt-help>h3{font-size:19px!important;margin-bottom:12px!important}
.lt-page .lt-help li{display:flex;gap:14px;align-items:flex-start;padding:10px 0;border-top:1px solid var(--line)}
.lt-page .lt-help li:first-child{border-top:0;padding-top:0}
.lt-page .lt-help li .lt-gi{width:30px;height:30px;color:var(--t)}
.lt-page .lt-help b{display:block;font:600 15.5px/1.3 var(--bf);color:var(--n)}
.lt-page .lt-help span{display:block;font-size:14.5px;line-height:1.45;color:var(--ink);margin-top:2px;overflow-wrap:anywhere}
.lt-page .lt-help a{color:var(--t);font-weight:600}
.lt-page .lt-form{container:ltf/inline-size}
.lt-page .lt-form .forminator-ui.forminator-custom-form{margin:0!important;padding:0!important;background:none!important;border:0!important;font-family:var(--bf)}
.lt-page .lt-form .forminator-ui .forminator-row{display:flex!important;gap:16px;margin:0 0 14px!important}
.lt-page .lt-form .forminator-ui .forminator-row>.forminator-col{flex:1 1 0;min-width:0;padding:0!important;margin:0!important}
.lt-page .lt-form .forminator-ui .forminator-label{display:block!important;font:600 14px/1.3 var(--bf)!important;color:var(--n)!important;margin:0 0 6px!important}
.lt-page .lt-form .forminator-ui .forminator-required{color:var(--c)!important}
.lt-page .lt-form .forminator-ui input.forminator-input,.lt-page .lt-form .forminator-ui textarea.forminator-textarea{width:100%!important;height:auto!important;min-height:44px;border:1px solid #CBD6D8!important;border-radius:8px!important;padding:10px 14px!important;font:400 15px/1.4 var(--bf)!important;color:var(--ink)!important;background:#fff!important;box-shadow:none!important}
.lt-page .lt-form .forminator-ui textarea.forminator-textarea{min-height:120px!important;resize:vertical}
.lt-page .lt-form .forminator-ui input.forminator-input:focus,.lt-page .lt-form .forminator-ui textarea.forminator-textarea:focus{border-color:var(--t)!important;box-shadow:0 0 0 3px rgba(12,87,87,.15)!important;outline:0!important}
.lt-page .lt-form .forminator-ui .iti{display:block!important;width:100%!important}
.lt-page .lt-form .forminator-ui .iti input.forminator-input{padding-left:92px!important}
.lt-page .lt-form .forminator-ui .forminator-checkbox-box{border-color:var(--t)!important}
.lt-page .lt-form .forminator-ui .forminator-description:has(>span[data-limit]:only-child),.lt-page .lt-form .forminator-ui .forminator-description>span[data-limit]{display:none!important}
.lt-page .lt-form .forminator-ui .forminator-error-message{margin-top:4px!important;padding:0!important;background:none!important;font-size:13px!important;color:#B23A1F!important}
.lt-page .lt-form .forminator-ui .forminator-button-submit{display:inline-flex!important;align-items:center;justify-content:center;width:100%;min-height:52px;height:auto!important;padding:10px 32px!important;border:0!important;border-radius:8px!important;background:var(--c)!important;color:#fff!important;font:600 16px/1.2 var(--bf)!important;text-transform:none!important;box-shadow:none!important;cursor:pointer}
.lt-page .lt-form .forminator-ui .forminator-button-submit:hover{background:var(--ch)!important}
.lt-page .lt-form .forminator-module-edit-link{display:none!important}
.lt-page .lt-form .forminator-g-recaptcha iframe{width:304px!important;max-width:none!important}
@container ltf (max-width:419px){.lt-page .lt-form .forminator-ui .forminator-row{flex-direction:column;gap:14px}}
@container ltf (max-width:303px){.lt-page .lt-form .forminator-g-recaptcha{transform:scale(.8);transform-origin:0 0;width:244px!important;height:63px!important;overflow:visible!important}}
/* ---- the mock-ups' strip, once, above the global footer */
.lt-page .lt-tagbar{background:#fff;border-top:1px solid #E3E3E3;padding:18px 20px 0;text-align:center;font:500 12.5px/1.5 var(--bf);letter-spacing:.26em;text-transform:uppercase;color:var(--n)}
.lt-page .lt-tagbar span{display:inline-flex;align-items:center;gap:18px}
.lt-page .lt-tagbar span::before,.lt-page .lt-tagbar span::after{content:"";width:44px;height:1px;background:currentColor;opacity:.45}
/* ---- wider pages */
@container lt (min-width:480px){
.lt-page .lt-refr li{grid-template-columns:minmax(0,1fr) 22px minmax(0,1fr);gap:4px;align-items:center}
.lt-page .lt-refr__arr svg{transform:none}
.lt-page .lt-fw{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@container lt (min-width:560px){
.lt-page .lt-g2,.lt-page .lt-g6,.lt-page .lt-sites ul,.lt-page .lt-facts ul{grid-template-columns:repeat(2,minmax(0,1fr))}
.lt-page .lt-g5,.lt-page .lt-steps{grid-template-columns:repeat(6,minmax(0,1fr))}
.lt-page .lt-g5>*,.lt-page .lt-steps>*{grid-column:span 3}
.lt-page .lt-g5>:nth-child(-n+3),.lt-page .lt-steps>:nth-child(-n+3){grid-column:span 2}
.lt-page .lt-steps .lt-step{flex-direction:column}
.lt-page .lt-tlr{grid-template-columns:22px 110px 52px minmax(0,1fr);grid-template-areas:"d w i t";align-items:center}
.lt-page .lt-tlr time{grid-area:w;margin:0}
.lt-page .lt-dot{display:block;grid-area:d;width:22px;height:22px;border-radius:50%;background:var(--ct);position:relative;z-index:1}
.lt-page .lt-dot::after{content:"";position:absolute;inset:6px;border-radius:50%;background:var(--cc)}
.lt-page .lt-tl::before{content:"";position:absolute;left:32px;top:40px;bottom:40px;width:1px;background:var(--line)}
}
@container lt (min-width:640px){
.lt-page .lt-s-hero .lt-btns,.lt-page .lt-s-cta .lt-btns{flex-wrap:nowrap}
}
@container lt (min-width:760px){
.lt-page .lt-g3,.lt-page .lt-dels,.lt-page .lt-g6{grid-template-columns:repeat(3,minmax(0,1fr))}
.lt-page .lt-faqs{grid-template-columns:repeat(2,minmax(0,1fr))}
.lt-page .lt-sites ul{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@container lt (max-width:899px){.lt-page .lt-cta__bg,.lt-page .lt-chips{display:none!important}}
@container lt (min-width:900px) and (max-width:1079px){.lt-page .lt-s-hero .lt-btns,.lt-page .lt-s-cta .lt-btns{flex-wrap:wrap}}
@container lt (min-width:900px){
.lt-page .lt-hand{display:block}
.lt-page .lt-hero__grid{grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:48px}
.lt-page .lt-hero__photo{padding:30px 0}
.lt-page .lt-chips{position:absolute;inset:0;pointer-events:none}
.lt-page .lt-chip{position:absolute;padding:12px 16px 12px 12px;max-width:190px;font-size:15px}
.lt-page .lt-chip .lt-ri{width:42px;height:42px}
.lt-page .lt-chip:nth-child(1){left:-34px;top:2%}
.lt-page .lt-chip:nth-child(2){right:-18px;top:6%}
.lt-page .lt-chip:nth-child(3){left:-34px;bottom:6%}
.lt-page .lt-chip:nth-child(4){right:-18px;bottom:16%}
.lt-page .lt-about{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
.lt-page .lt-split{grid-template-columns:minmax(0,38fr) minmax(0,62fr);gap:24px}
.lt-page .lt-split>.lt-img{aspect-ratio:auto;height:100%;min-height:100%}
.lt-page .lt-dhead{grid-template-columns:minmax(0,58fr) minmax(0,42fr);gap:40px}
.lt-page .lt-dhead .lt-img{aspect-ratio:16/9}
.lt-page .lt-loc{grid-template-columns:minmax(0,45fr) minmax(0,55fr);gap:40px}
.lt-page .lt-cta__copy{max-width:calc(50% - 24px)}
.lt-page .lt-enq{grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);align-items:start}
}
@container lt (min-width:1000px){
.lt-page .lt-fw{grid-template-columns:repeat(5,minmax(0,1fr))}
.lt-page .lt-g5,.lt-page .lt-steps{grid-template-columns:repeat(5,minmax(0,1fr))}
.lt-page .lt-g5>*,.lt-page .lt-g5>:nth-child(-n+3),.lt-page .lt-steps>*,.lt-page .lt-steps>:nth-child(-n+3){grid-column:auto}
.lt-page .lt-facts ul{grid-template-columns:repeat(5,auto);justify-content:space-between}
.lt-page .lt-fact{white-space:nowrap}
.lt-page .lt-fact+.lt-fact{padding-left:24px;border-left:1px solid #C9DEDB}
}
@container lt (min-width:1100px){
.lt-page .lt-wk{grid-template-columns:repeat(3,minmax(0,1fr))}
}
/* ---- phones */
.lt-page .lt-lowhide{display:block}
@media (max-width:767px){.lt-page .lt-lowhide{display:none!important}}
@container lt (max-width:767px){
.lt-page .lt-section{--pad:36px}.lt-page .lt-wrap{--gut:20px}
.lt-page .lt-s-hero{padding-bottom:0}
.lt-page .lt-s-cta .lt-wrap{padding-top:40px;padding-bottom:40px}
.lt-page .lt-fcard{padding:22px 16px}
}
@container lt (max-width:559px){
.lt-page .lt-btns .lt-btn{width:100%}
.lt-page .lt-band .lt-btns{flex:1 1 100%}
.lt-page .lt-faq__a{padding-left:20px}
.lt-page .lt-tl{padding:4px 16px}
}
@media (prefers-reduced-motion:reduce){.lt-page .lt-hover,.lt-page .lt-btn,.lt-page .lt-go{transition:none}.lt-page .lt-btn:hover{transform:none}}
""".replace("@@FADE", smoother())

# ---------------------------------------------------------------- 1 hero (live words; tagline and chips from the mock-up)
FACTS = [("clock", "30 to 120 minutes"), ("laptop", "Onsite, virtual or hybrid"), ("users", "All employee levels"),
         ("sliders", "Customisable"), ("pin", f"Delivered across {COUNTRY}")]
CHIPS = [("chat", "Start Conversations", "c-t"), ("search", "Ask Better Questions", "c-r"),
         ("ear", "Listen Actively", "c-p"), ("users", "Follow Up Naturally", "c-g")]
H.append(f'''<section id="lt-hero" class="lt-section lt-s-hero lt-cream"><div class="lt-wrap"><div class="lt-hero__grid"><div class="lt-hero__copy">
<p class="lt-eyebrow">Lunch Talk</p><h1>{E(TOPIC)} Lunch Talk in <span>{COUNTRY}</span></h1>
<p class="lt-tag">Confidence · Connection · Conversation</p>
<p class="lt-hero__lead">A practical Lunch Talk that helps people network with more confidence, cultural awareness and ease in workplace and business settings.</p>
<div class="lt-btns">{btn("#lt-contact", "Request This Lunch Talk")}{btn(HUB, "Browse Lunch Talk Topics", "out")}</div></div>
<div class="lt-hero__photo">{photo("IMG-01", hero=True, pos="40% 40%")}<ul class="lt-chips">{"".join(f'<li class="lt-chip {k}">{ri(n)}<span>{E(t)}</span></li>' for n, t, k in CHIPS)}</ul></div></div></div>
<div class="lt-facts"><ul class="lt-wrap">{"".join(f'<li class="lt-fact">{gi(n)}<span>{E(t)}</span></li>' for n, t in FACTS)}</ul></div></section>''')

# ---------------------------------------------------------------- 2 about: live words + the mock-up's reframes and aka pills
REFR = [("I don’t know what to say.", "bulb", "Use simple conversation openers", "c-r"),
        ("I don’t want to sound salesy.", "users", "Focus on curiosity and genuine connection", "c-p"),
        ("I’m worried about awkward silence.", "chat", "Use questions and listening to keep momentum", "c-g")]
AKA = ["Networking Confidence", "Overcoming Networking Anxiety", "Professional Networking Skills",
       "Building Confidence at Networking Events", "Business Networking Skills"]
PTS = [("star", "Why it matters", ["Builds professional relationships that last beyond the event", "Makes it easier to work with other teams and departments",
                                   "Opens doors to new ideas and opportunities", "Reduces unnecessary stress in professional settings"]),
       ("alert", "Problems it addresses", ["Not knowing what to say or how to start", "Worrying about awkward silences",
                                           "Finding it hard to approach new people", "Uncertainty about how to follow up"]),
       ("tickc", "Participants leave able to", ["Introduce themselves clearly and concisely", "Start conversations naturally and keep them flowing",
                                                "Exit conversations gracefully", "Follow up and stay connected"])]
sec("about", "sea", f'''<div class="lt-about"><div>{head("What is this Lunch Talk about?", "Network with confidence and cultural awareness.",
    f"This Lunch Talk explores practical ways to overcome the fear of networking, especially in professional and cross-cultural settings. Participants learn confidence-building strategies, effective communication tips and culturally aware approaches, so people in workplaces across {COUNTRY} can build meaningful professional relationships with greater ease.")}
<div class="lt-aka"><h3>Commonly known as:</h3><ul class="lt-pills">{"".join(f"<li>{E(x)}</li>" for x in AKA)}</ul></div></div>
<ul class="lt-refr">{"".join(f'<li><div class="lt-worry {k}">{gi("sad")}<q>{E(w)}</q></div><span class="lt-refr__arr" aria-hidden="true">{I("arrow")}</span><div class="lt-better">{gi(n)}<b>{E(b)}</b></div></li>' for w, n, b, k in REFR)}</ul></div>
<div class="lt-grid lt-g3 lt-pts">{"".join(f'<div class="lt-card lt-hover {col(i, ["t", "r", "gr"])}">{ri(n)}<h3>{E(h)}</h3>{ticks(L)}</div>' for i, (n, h, L) in enumerate(PTS))}</div>''')

# ---------------------------------------------------------------- 3 framework: the live 10 ways (Q4 default), the mock-up's cards
FW = [("globe", "Understand Cultural Norms", "Learn key cultural norms to feel more at ease."),
      ("sprout", "Build Confidence", "Develop a more positive mindset towards networking."),
      ("chat", "Communicate Effectively", "Use clear, respectful and engaging communication."),
      ("share", "Use Smart Networking Strategies", "Apply practical strategies to start and grow connections."),
      ("cup", "Make Small Talk Easier", "Learn simple techniques to start and sustain conversations."),
      ("card", "Exchange Business Cards Well", "Understand the etiquette and make a positive impression."),
      ("network", "Navigate Hierarchical Dynamics", "Be mindful of workplace hierarchies and show appropriate respect."),
      ("heart", "Show Cultural Sensitivity", "Build trust through awareness and inclusivity."),
      ("mail", "Follow Up Effectively", "Turn initial conversations into lasting professional relationships."),
      ("chart", "Grow Through Practice", "Build momentum and keep improving over time.")]
FW_COL = ["r", "gr", "b", "g", "p", "t", "r", "p", "b", "tl"]
sec("framework", "cream", f'''{head("The framework", "A simple framework for becoming more comfortable with networking.",
    "A 10-part framework for confident networking: practical, easy to apply and built to help people form stronger professional relationships.")}
<ol class="lt-fw">{"".join(f'<li class="lt-fwc lt-hover c-{FW_COL[i]}"><i>{i + 1:02d}</i>{gi(n)}<h3>{E(t)}</h3><p>{E(l)}</p></li>' for i, (n, t, l) in enumerate(FW))}</ol>''')

# ---------------------------------------------------------------- 4 session formats: timeline rows + the learning flow
FMT = [("30 minutes", "spark", "Awareness Boost", "A focused introduction to the ten ways and a few practical takeaways.", "Ideal for team meetings and awareness sessions."),
       ("45 minutes", "chat", "Explore and Discuss", "Go deeper with real networking situations and guided discussion.", "Great for building shared understanding."),
       ("60 minutes", "users", "Apply and Practise", "Combine the framework with conversation approaches and a short scenario.", "Our most popular format for balanced learning and interaction."),
       ("90 minutes", "trend", "Deepen and Develop", "More discussion and examples, with time for conversation practice.", "Ideal for teams who want to build lasting confidence."),
       ("120 minutes", "layers", "Custom and Comprehensive", "The framework in depth, with additional practice, reflection and action planning.", "Best for workshops and learning events.")]
FMT_COL = ["t", "g", "p", "r", "b"]
FLOW = [("cup", "Open", "Set the scene, share relatable examples and create a safe, friendly space."),
        ("search", "Understand", "Explore what makes networking feel challenging and what gets in the way."),
        ("chat", "Practise", "Try out conversation approaches and simple techniques to feel more confident."),
        ("users", "Discuss", "Talk through real scenarios and build confidence in a supportive way."),
        ("target", "Commit", "Turn insights into a personal action plan you can use at work.")]
FLOW_COL = ["r", "t", "p", "g", "b"]
def fmt(i, x):
    t, n, h, l, s = x
    pop = ' <span class="lt-pop">Most popular</span>' if t.startswith("60") else ""
    return (f'<li class="lt-tlr c-{FMT_COL[i]}"><span class="lt-dot" aria-hidden="true"></span><time>{E(t)}</time>{ri(n)}'
            f'<div><h3>{E(h)}{pop}</h3><p>{E(l)}</p><small>{E(s)}</small></div></li>')
sec("agenda", "sea", f'''{head("Flexible agenda. Practical learning.", "One Topic. Five Ways to Run the Session.",
    "A well-structured Lunch Talk that keeps things practical, interactive and relevant from start to finish. Choose 30, 45, 60, 90 or 120 minutes to suit your team.",
    hand("Small conversations build big opportunities."))}
<ol class="lt-tl">{"".join(fmt(i, x) for i, x in enumerate(FMT))}</ol>
<div class="lt-flow"><h3>{gi("clock")}A consistent learning flow</h3><ol class="lt-steps">{"".join(f'<li class="lt-step c-{FLOW_COL[i]}"><span class="lt-sq">{I(n)}</span><div><small>Step {i + 1:02d}</small><h3>{E(h)}</h3><p>{E(l)}</p></div></li>' for i, (n, h, l) in enumerate(FLOW))}</ol></div>''')

# ---------------------------------------------------------------- 5 who should attend: avatars → big round tinted icons (U22)
AUD = [("person", "Team Members", "Build confidence in everyday interactions."),
       ("users", "People Managers", "Strengthen team connections and create a more open culture."),
       ("handshake", "Customer-Facing Staff", "Build rapport with clients and create positive experiences."),
       ("network", "Project Teams", "Work more effectively across different functions and perspectives."),
       ("flag", "Leaders and Supervisors", "Model positive networking behaviour and inspire others.")]
AUD_COL = ["g", "t", "r", "p", "tl"]
sec("audience", "cream", f'''{head("Who should attend?", "Useful for people who want networking to feel less forced",
    "This Lunch Talk is designed for professionals at all levels who want to build more natural, confident and purposeful connections in their day-to-day work.")}
<div class="lt-grid lt-g5 lt-ctr">{"".join(f'<div class="lt-card lt-hover c-{AUD_COL[i]}">{ti(n)}<h3>{E(t)}</h3><p>{E(l)}</p></div>' for i, (n, t, l) in enumerate(AUD))}</div>
<p class="lt-note">You do not need to be naturally outgoing. The session uses practical techniques that work for all personality types, for all employee levels, in groups of 1 to 25 participants.</p>''')

# ---------------------------------------------------------------- 6 workplace: photo left as tall as the 6 cards, band → §8
WK = [("cal", "Meetings and Discussions", "Contribute more confidently and build constructive relationships."),
      ("network", "Cross-Team Collaboration", "Communicate more easily across teams and find common ground."),
      ("handshake", "Customer Conversations", "Create rapport, ask better questions and build longer-lasting relationships."),
      ("chat", "Feedback and Coaching", "Have more open and productive conversations, giving and receiving feedback."),
      ("puzzle", "Conflict Resolution", "Use communication strategies to stay calm, listen well and find positive solutions."),
      ("building", "Stakeholder Communication", "Build credibility and influence with a wide range of stakeholders.")]
WK_COL = ["t", "g", "r", "p", "tl", "g"]
sec("workplace", "sea", f'''{head("Workplace application", "Where networking confidence shows up at work",
    "The strategies and techniques shared in this Lunch Talk can be applied immediately in a wide range of professional situations.")}
<div class="lt-split">{photo("IMG-02", pos="45% 40%")}<div class="lt-grid lt-g2 lt-wk">{"".join(f'<div class="lt-card lt-hover c-{WK_COL[i]}">{ri(n)}<h3>{E(t)}</h3><p>{E(l)}</p></div>' for i, (n, t, l) in enumerate(WK))}</div></div>
{band("clipboard", "Want Real Workplace Examples?", "We build the session around the situations your people actually face, from client events to internal meetings.", btn("#lt-customise", "See How We Tailor It"))}''')

# ---------------------------------------------------------------- 7 delivery: 3 tinted cards, the in-progress photo in the header row
DEL = [("c-t", "users", "Onsite", f"At your office in {COUNTRY}", "We come to your workplace and deliver an engaging, interactive Lunch Talk for your team.",
        ["Face-to-face engagement", "Built around your workplace", "Ideal for internal programmes"], "building", "the group works from one main location."),
       ("c-p", "monitor", "Virtual", "For remote and distributed teams", "A live, interactive online session that brings your team together, wherever they are.",
        ["The same practical content", "Ideal for distributed and remote teams", "Easy to schedule across locations"], "pin", "participants are in different offices or cities."),
       ("c-g", "layers", "Hybrid", "The best of both worlds", "Bring together in-room and remote participants for a seamless and inclusive experience.",
        ["Inclusive and flexible", "One shared experience for everyone", "Ideal for teams split across sites"], "share", "some attendees are onsite and others join online.")]
sec("delivery", "cream", f'''<div class="lt-dhead">{head("Delivery options", "Choose the setting that works for your organisation",
    "The Lunch Talk can be delivered onsite at your office, virtually for remote teams, or in a hybrid format. Each option offers the same practical content and engaging, interactive experience.")}{photo("IMG-03", pos="50% 45%")}</div>
<div class="lt-dels">{"".join(f'<div class="lt-del lt-hover {k}"><div class="lt-del__h">{ri(n)}<div><h3>{E(t)}</h3><small>{E(s)}</small></div></div><p>{E(d)}</p>{ticks(tk)}<p class="lt-best">{gi(bn)}<span><b>Best when:</b> {E(b)}</span></p></div>' for k, n, t, s, d, tk, bn, b in DEL)}</div>''')

# ---------------------------------------------------------------- 8 customisation: 5 white cards, band → the Customized page
CU = [("target", "Business Objective", "Focus on the skills and behaviours that matter most to your team."),
      ("layers", "Audience Level", "Adapted for your team's experience, from early-career professionals to senior leaders."),
      ("building", "Industry Examples", "Relevant to your sector, market and professional environment."),
      ("clipboard", "Real Workplace Scenarios", "Real-world situations tailored to your business context."),
      ("clock", "Session Length and Interaction", "Choose 30, 45, 60, 90 or 120 minutes, with practical, interactive exercises that make the learning memorable.")]
CU_COL = ["t", "p", "r", "g", "tl"]
sec("customise", "sea", f'''{head("Customisation", "One topic. Your people. Your context.",
    "Every organisation is different. We tailor the Lunch Talk to your team's industry, experience level and networking goals, with practical examples and activities that are relevant to your real-world context.",
    hand("Your workplace. Your examples. Your conversation."))}
<div class="lt-grid lt-g5 lt-ctr">{"".join(f'<div class="lt-card lt-hover c-{CU_COL[i]}">{ti(n)}<h3>{E(t)}</h3><p>{E(l)}</p></div>' for i, (n, t, l) in enumerate(CU))}</div>
<p class="lt-note">We shape the Lunch Talk around your team's networking challenges. From specific situations to industry examples, we make the content practical, relevant and immediately useful in your professional context.</p>
{band("sliders", "Need a programme built around your team?", f"We also design customised corporate training for teams across {COUNTRY}.", btn(CUSTOMIZED, "Explore Customised Training"))}''')

# ---------------------------------------------------------------- 9 locations: the country's one map + region rows
assert sum(len(p) for _, p in M.regions) == 17 and len(M.regions) == 5
REG_ICON = ["building", "building", "building", "sprout", "globe"]
SITES = ["Consistent training quality across all locations", "Flexible scheduling to fit your business needs",
         "Onsite, online or hybrid delivery", "Content adapted to each team's roles and context", "One coordinated programme across your sites"]
sec("locations", "cream", f'''{head("Where we can deliver", f"Training across {COUNTRY}",
    f"We deliver this Lunch Talk onsite at your premises, at an arranged venue or live online for teams across {COUNTRY}, so it is easy to bring this practical session to your team.")}
<div class="lt-loc"><figure class="lt-map">{M.svg()}<figcaption>Dots mark the places where we deliver</figcaption></figure>
<div><p class="lt-stats"><span><b>5</b>Regions</span><span><b>17</b>Locations</span></p>
<div class="lt-regs">{"".join(f'<div class="lt-reg {col(i)}"><span class="lt-sq">{I("pin")}</span><div><h3>{E(r)}</h3><p>{E(", ".join(p))}</p></div></div>' for i, (r, p) in enumerate(M.regions))}</div>
<p class="lt-info">{I("info")}<span>Onsite delivery is subject to dates, venue requirements and facilitator availability. Virtual delivery is also available for teams across {COUNTRY}.</span></p>
<div class="lt-sites"><h3>Planning for several teams or sites?</h3>{ticks(SITES)}</div></div></div>''')

# ---------------------------------------------------------------- 10 top 6 lunch talks: the mock-up's six on this site (Q5 default)
TALKS = [("ear", "Active Listening", "Build stronger understanding in everyday conversations.", "/active-listening-lunch-talk-in-taiwan/"),
         ("chat", "Communication Strategies", "Help teams communicate clearly and confidently.", "/communication-strategies-lunch-talk/"),
         ("users", "Building Rapport", "Strengthen trust and connection at work.", "/building-rapport-lunch-talk/"),
         ("heart", "Emotional Intelligence", "Improve self-awareness and workplace relationships.", "/emotional-intelligence-lunchtime-talk/"),
         ("bulb", "Critical Thinking", "Make better decisions with clearer reasoning.", "/critical-thinking-lunch-talk/"),
         ("globe", "Digital Citizenship", "Work safely, respectfully and responsibly online.", "/digital-citizenship-lunch-and-learn/")]
TALK_COL = ["t", "r", "g", "p", "tl", "b"]
WAVE = '<svg class="lt-wave" viewBox="0 0 400 40" preserveAspectRatio="none" aria-hidden="true"><path d="M0 40V24C70 4 150 2 230 18s120 22 170 2v20z" fill="currentColor"/></svg>'
def talk(i, x):
    n, t, l, path = x
    inner = (f'<span class="lt-talk__top">{I(n)}{WAVE}</span>{ri(n)}<span class="lt-talk__b"><h3>{E(t)}</h3><p>{E(l)}</p>'
             f'<span class="lt-go">{I("arrow")}</span></span>')
    return kb.ext(SITE + path, inner, f"lt-talk lt-hover c-{TALK_COL[i]}")
sec("related", "sea", f'''{head(f"Top 6 Lunch Talks for {COUNTRY}", "Six Lunch Talks that complement networking confidence",
    "More Lunch Talks with practical tools, real-world examples and simple techniques that help professionals build stronger, more natural and more purposeful connections.")}
<div class="lt-grid lt-g6">{"".join(talk(i, x) for i, x in enumerate(TALKS))}</div>
{band("chat", "Not Sure Which Topic Is Right for Your Team?", f"Browse every Lunch Talk we run in {COUNTRY}.", btn(HUB, "View All Lunch Talk Topics"))}''')

# ---------------------------------------------------------------- 11 cta: deep teal, IMG-04 fading in from the right (U27)
H.append(f'''<section id="lt-cta" class="lt-section lt-s-cta">{photo("IMG-04", "lt-cta__bg", pos="50% 40%")}<div class="lt-wrap"><div class="lt-cta__copy">
<p class="lt-eyebrow">Take the next step</p><h2 class="lt-h2">Make networking feel more natural</h2>
<p class="lt-intro">Give your team in {COUNTRY} practical ways to approach people, start conversations and build professional relationships with greater confidence.</p>
<div class="lt-btns">{btn("#lt-contact", "Enquire About This Lunch Talk")}{btn(HUB, "Explore More Lunch Talks", "ghost")}</div>
{hand("Stronger conversations, better connections.")}</div></div></section>''')

# ---------------------------------------------------------------- 12 faq: the live 10, two numbered columns, all closed
FAQ = [("What is the 10 Ways to Overcome a Fear of Networking Lunch Talk?", "A practical, interactive session of 30 to 120 minutes that helps employees feel more confident in networking situations, using ten approachable ways they can repeat at work."),
       ("What will participants learn?", "Practical strategies, conversation techniques and simple behaviours to feel more comfortable and confident when networking, from preparing before you walk in and opening conversations naturally to exiting gracefully and following up meaningfully."),
       ("Who is this Lunch Talk suitable for?", "Professionals at all levels, including emerging professionals, individual contributors, customer-facing staff, managers and team leaders, and business development teams. Nobody needs to be naturally outgoing: the session uses practical techniques that work for all personality types."),
       ("What are the duration options?", "30, 45, 60, 90 or 120 minutes. Every format is interactive; the longer formats add more practice, discussion and action planning. The 60-minute format is our most popular."),
       ("Can you deliver this onsite, virtually or in a hybrid format?", f"Yes. We deliver at your premises or an arranged venue in {COUNTRY}, live online through an online meeting platform, or as a hybrid session with some participants onsite and others joining virtually."),
       ("Do you customise the content for our organisation?", "Yes. We tailor the session to your business objective, your audience's level, examples from your industry, real workplace scenarios such as internal meetings, conferences or client events, and the session length and interaction you choose."),
       ("What is the ideal group size, and can you run several sessions?", "Each session suits 1 to 25 participants, so everyone can take part in the practice. For larger teams we can run several sessions; tell us your numbers and we will suggest a schedule."),
       ("Do you deliver outside Taipei?", f"Yes. We deliver across {COUNTRY}, including New Taipei, Keelung, Taoyuan, Hsinchu, Yilan, Taichung, Changhua, Miaoli, Nantou, Chiayi, Tainan, Kaohsiung, Pingtung, Hualien, Taitung and Magong (Penghu), and live online for teams in other locations."),
       ("How far in advance should we book?", "As early as you can, especially for onsite sessions or specific dates. Send an enquiry with your preferred dates and we will confirm availability."),
       ("How do we request a proposal?", "Fill in the enquiry form below and tell us your team size, preferred format and session length. Our team will get back to you within 1 business day.")]
assert len(FAQ) == 10
def faq(n, q, a):
    return (f'<details class="lt-faq" name="lt-faq"><summary><b>{n:02d}</b><span>{E(q)}</span>{I("down")}</summary>'
            f'<div class="lt-faq__a"><p>{E(a)}</p></div></details>')
sec("faq", "cream", f'''{head("Frequent questions", "Questions Teams Ask Before Booking This Lunch Talk.", "Clear answers to the questions we hear most about this Lunch Talk.")}
<div class="lt-faqs"><div class="lt-faqcol">{"".join(faq(i + 1, *FAQ[i]) for i in range(5))}</div><div class="lt-faqcol">{"".join(faq(i + 1, *FAQ[i]) for i in range(5, 10))}</div></div>''')

# ---------------------------------------------------------------- 13 get in touch: our form 82724, 3 promises, the live help panel
PROM = [("c-t", "clock", "Quick Response", "We reply within 1 working day."),
        ("c-g", "shield", "No Obligation", "Ask your questions and get options before you decide."),
        ("c-r", "target", "Tailored Recommendation", "A format, length and focus matched to your team.")]
HELP = [("laptop", "Delivery Format", "Onsite, virtual or hybrid: we'll recommend what works best for your team."),
        ("cal", "Scheduling", "Flexible dates and times to fit your team's availability."),
        ("sliders", "Customisation", "We can tailor topics, examples and activities to your industry, team and objectives.")]
DIRECT = [("mail", "Email", '<a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a>'),
          ("globe", "Website", kb.ext(SITE + "/", S.field("footer domain link text"))),
          ("pin", COUNTRY, f"Training delivered across {COUNTRY}, onsite or online")]
sec("contact", "sea", f'''{head("Get in touch", "Tell us what your team needs.",
    f"Enquire about this Lunch Talk or discuss a customised session for your team or organisation in {COUNTRY}. Share a few details about your goals and we'll get back to you with practical recommendations, options and next steps.")}
<div class="lt-enq"><div class="lt-fcard"><p class="lt-eyebrow">Enquiry form</p><h3>Enquire About This Lunch Talk</h3><p>Share a few details about your team and we'll get back to you with a recommendation for your Lunch Talk.</p>
<div class="lt-form">[forminator_form id="{FORM_ID}"]</div>
<p class="lt-priv">We use your details only to respond to this enquiry. See our {kb.ext(SITE + "/privacy-policy/", "privacy policy")}.</p></div>
<div class="lt-side">{"".join(f'<div class="lt-prom {k}">{ri(n)}<div><h3>{E(t)}</h3><p>{E(l)}</p></div></div>' for k, n, t, l in PROM)}
<div class="lt-help"><h3>How we can help</h3><ul>{"".join(f'<li>{gi(n)}<div><b>{E(t)}</b><span>{E(l)}</span></div></li>' for n, t, l in HELP)}</ul></div>
<div class="lt-help"><h3>Get in touch directly</h3><ul>{"".join(f'<li>{gi(n)}<div><b>{E(t)}</b><span>{v}</span></div></li>' for n, t, v in DIRECT)}</ul></div></div></div>''')

# ---------------------------------------------------------------- the mock-ups' strip + the global footer (shared/rules/footer.md)
HUBT = lambda name: CHUB + S.tab(name)
CATS = [("Leadership Training", HUBT("Leadership & Management")), ("Communication Skills", HUBT("Communication Skills")),
        ("Customer Service", HUBT("Customer Service")), ("Soft Skills", HUBT("Career Skills")),
        ("Problem Solving", HUBT("Problem Solving & Decision Making")), ("Teamwork and Collaboration", HUBT("Teamwork and Collaboration")),
        ("Personal Development", HUBT("Personal Development")), ("Conflict Resolution", HUBT("Conflict Resolution and Mediation"))]
H.append(f'<div class="lt-tagbar" aria-hidden="true"><span>People / Skills / Opportunities / {COUNTRY}</span></div>'
         + ks.site_footer(X, S, CATS, customized=CUSTOMIZED))

_at = [i for i, x in enumerate(H) if "lt-hand" in x]   # U21: 2 or 3 sections without a handwritten line between two that have one
assert all(b - a in (3, 4) for a, b in zip(_at, _at[1:])), f"handwritten lines in sections {[i + 1 for i in _at]}"
assert [i + 1 for i in _at] == [4, 8, 11], [i + 1 for i in _at]
H = [re.sub(r">[^<]*", lambda m: m.group(0).replace("'", "’"), x) for x in H]   # typographic apostrophes in text only
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Caveat:wght@500&family=Inter:wght@400;500;600;700&family=Outfit:wght@600;700&display=swap" rel="stylesheet">\n')
CSS = (ks.base_css(X, D["VARS"], ROT, ("Inter", "Outfit")) + CSS
       + ks.map_css(X, ROT, style=M.page.get("style")) + ks.footer_css(X, "var(--t)"))
n = ks.write_page(OUT, X, re.sub(r"\n+", "\n", CSS), H, ks.base_js(X), FONTS)
print(f"{OUT}: {n} bytes")
