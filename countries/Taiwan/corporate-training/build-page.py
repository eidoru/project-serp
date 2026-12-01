#!/usr/bin/env python3
"""Course page builder for taiwan.knowlesti.com (Corporate Training Courses). Special run (user, 2026-12-01).

Usage:  python3 -I countries/Taiwan/corporate-training/build-page.py [out.html]
        (default out: shared/tools/.bridge/out/taiwan-corporate-training.html, the first paste only)

Special run: the live page 82163 keeps its words, facts, photos and map; this builder gives them the mock-ups' look and
is saved to a NEW DRAFT test page (DOMAIN.md → Test draft page), never to 82163.
Words: the *Course facts* JSON block of section-map.md, with `live_words` in place of fixed-content.json (user,
2026-12-01: "Live page words") · prices, form and URLs from DOMAIN.md · the country's one map (countries/Taiwan/map/).
Look: DESIGN.md (cream and pale-teal bands, Source Serif 4 headings, Inter body, Caveat notes, pastel cards with bright
icons, stacked side labels). Base CSS, theme fixes, footer and script: shared/tools/kti_starter.py. Techniques (never
the look) from the closest finished course builder (job.py names it). Spelling: UK.
Markup contract: shared/tools/kti-browser.js → kti.check. Written 2026-12-01 (Stage 2)."""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "shared", "tools"))
import kti_build as kb
import kti_starter as ks

OUT = sys.argv[1] if len(sys.argv) > 1 else ks.out_path(HERE)
S = kb.site(HERE)
D = kb.design(HERE)
X = "ctc"
_m = re.search(r"^## Course facts.*?^```json\n(.*?)^```", open(os.path.join(HERE, "section-map.md"), encoding="utf-8").read(), re.S | re.M)
if not _m:
    sys.exit("section-map.md has no '## Course facts' JSON block")
c = json.loads(_m.group(1))
L = c["live_words"]                                   # the live page's words for the checklist's fixed sections (Q1)
M = kb.country_map(os.path.join(HERE, ".."))          # the country's one map (17 places in 5 regions)

# ---------------------------------------------------------------- per country (DOMAIN.md)
COUNTRY = S.product_dir_country
SITE = S.url_site
UP = SITE + "/wp-content/uploads/"
HUB = S.url("corporate training courses hub")
REVIEWS = S.url("reviews (real")
CUSTOMIZED = S.url("customized page")
FORM_ID = S.number("course form id")
PRICES = re.findall(r"USD (\d+\.\d\d)", S.field("prices", "product"))   # Lunch Talk · Half Day · Full Day · 2 Days
assert len(PRICES) == 4, PRICES
TITLE = f'{c["course"]} Training Course in {COUNTRY}'
# photos: the 11 live photos, kept (user, 2026-12-01, A3): slot → (path under uploads, Media ID, w, h, alt from the live page)
ALT = {"IMG-01": "Four colleagues gathered around a laptop in a bright Taipei office, one explaining an idea, with Taipei 101 through the window",
       "IMG-02": "Three colleagues talking through a project in a glass-walled Taichung meeting room, with the city outside",
       "IMG-03": "Four colleagues talking through a problem at a whiteboard with sticky notes that read Problem, Options, Next Step, in a Taipei office",
       "IMG-04": "A riverside park in Taipei with a bridge, city towers and green mountains on a bright day",
       "IMG-05": "A team leader talking with three colleagues at different career stages around a laptop in a bright Kaohsiung office",
       "IMG-06": "A facilitator holding up a Skills Check: Before and After chart for four colleagues around a table in a Taipei office",
       "IMG-07": "A historic temple with an ornate roof beside a red-brick street in Tainan on a bright day",
       "IMG-08": "A facilitator leading an interactive training session beside a flip chart that reads Think, Connect, Adapt, in a Taipei training room",
       "IMG-09": "A participant writing notes in her 21st Century Skills Workbook, with a Learner Guide beside it, at a desk in a Taipei office",
       "IMG-10": "The Love River in Kaohsiung with bridges and modern buildings on a bright day",
       "IMG-11": "Taipei 101 and the Taipei skyline at dusk, with the city lights coming on"}
PHOTOS = {k: ("2026/11/" + f, mid, 1344, 896, ALT[k]) for k, (mid, f) in L["images"].items()}
assert len(PHOTOS) == 11

# ---------------------------------------------------------------- helpers
E = ks.esc
CARDS = D["CARDS"]                   # r · b · gr · p · g · tl: cards and icons, as the mock-ups' icon rows
ROT = D["ROT"]                       # t · gr · r · p · g: map regions (Northern · Central · Southern · Eastern · Islands)
def R(s): return s.replace("[Country]", COUNTRY).replace("[Course]", c["course"])
def col(i): return "c-" + CARDS[i % len(CARDS)]
def split2(text):
    """A handwritten line in two lines of about the same length."""
    w = text.split()
    best = min(range(1, len(w)), key=lambda k: abs(len(" ".join(w[:k])) - len(" ".join(w[k:]))))
    return [" ".join(w[:best]), " ".join(w[best:])]
def hand(n, cls=""):
    lines = split2(c["hand"][str(n)])
    return (f'<p class="ctc-hand {cls}" aria-hidden="true">' + "".join(f"<span>{E(x)}</span>" for x in lines)
            + '<svg viewBox="0 0 90 10"><path d="M3 7C28 4 58 3 87 3" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"/></svg></p>')
def stack(n):
    return '<p class="ctc-stack" aria-hidden="true">' + "".join(f"<span>{E(x)}</span>" for x in c["side_labels"][str(n)]) + "<i></i></p>"
def paras(intro):
    return "".join(f'<p class="ctc-intro">{E(t)}</p>' for t in ([intro] if isinstance(intro, str) else intro) if t)
def head(label, h2, intro=None, note="", cls=""):
    s = f'<p class="ctc-eyebrow">{E(label)}</p><h2 class="ctc-h2">{E(h2)}</h2>' + (paras(intro) if intro else "")
    return f'<div class="ctc-top {cls}"><div class="ctc-head">{s}</div>{note}</div>'
def gi(name): return f'<span class="ctc-gi">{I(name)}</span>'                 # bright glyph, no circle (DESIGN motif 4)
def ri(name): return f'<span class="ctc-ri">{I(name)}</span>'                 # solid round icon tile (modules, prices, headers)
def btn(href, text, kind=""):
    cls = "ctc-btn" + (f" ctc-btn--{kind}" if kind else "")
    return f'<a class="{cls}" href="{href}">{E(text)}</a>' if href.startswith("#") else kb.ext(href, E(text), cls)
def band(icon, h, line, buttons):
    return (f'<div class="ctc-band">{ri(icon)}<div class="ctc-band__t"><h3>{E(h)}</h3>' + (f'<p>{E(line)}</p>' if line else "")
            + f'</div><div class="ctc-btns">{buttons}</div></div>')
def pc(icon, title, line, i, tag="div", cls=""):
    """The pastel card (one style for every card set that has no special parts): tint, bright glyph, title, line."""
    return f'<{tag} class="ctc-pc ctc-hover {col(i)} {cls}">{gi(icon)}<h3>{E(title)}</h3><p>{E(line)}</p></{tag}>'
def photo(slot, cls="", hero=False, pos="center"):
    s = ks.img(X, UP, slot, PHOTOS[slot], None, hero, pos)
    return s.replace(f'class="{X}-img {X}-lowhide', f'class="{X}-img {X}-lowhide {cls}') if cls else s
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
    'gear': '<circle cx="12" cy="12" r="3.2"/><path class="f" d="M10.2 3h3.6l.6 2.5 1.7.9 2.4-.9 1.8 3.1-1.8 1.8v2.2l1.8 1.8-1.8 3.1-2.4-.9-1.7.9-.6 2.5h-3.6l-.6-2.5-1.7-.9-2.4.9-1.8-3.1 1.8-1.8v-2.2L3.7 8.6l1.8-3.1 2.4.9 1.7-.9z"/>',
    'sprout': '<path d="M12 21v-9"/><path class="f" d="M12 12c0-4.2 3-6.8 8-6.8 0 4.8-3.2 6.8-8 6.8zM12 15.5c0-3-2.5-5.1-7-5.1 0 3.7 2.6 5.1 7 5.1z"/>',
    'spark': '<path class="f" d="M12 2.5 14 9l6.5 3-6.5 3-2 6.5-2-6.5-6.5-3L10 9z"/>',
    'globe': '<circle class="f" cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 2.8 4 6 4 9s-1 6.2-4 9c-3-2.8-4-6-4-9s1-6.2 4-9z"/>',
    'heart': '<path class="f" d="M12 20.5S3.5 15.3 3.5 9.2A4.6 4.6 0 0 1 12 6.6a4.6 4.6 0 0 1 8.5 2.6c0 6.1-8.5 11.3-8.5 11.3z"/>',
    'clock': '<circle class="f" cx="12" cy="12" r="9"/><path d="M12 7v5.2l3.4 2"/>',
    'book': '<path class="f" d="M12 6.5C10 5 7 4.3 3 4.3v14c4 0 7 .7 9 2.2 2-1.5 5-2.2 9-2.2v-14c-4 0-7 .7-9 2.2z"/><path d="M12 6.5v14"/>',
    'doc': '<path class="f" d="M6 3h8l4 4.2V21H6z"/><path d="M13.7 3v4.5H18M9 12h6M9 15.5h6"/>',
    'cert': '<circle class="f" cx="12" cy="9" r="6"/><path d="m8.5 14-1.5 7.5 5-2.8 5 2.8L15.5 14M9.7 9l1.7 1.7 3-3.2"/>',
    'building': '<path class="f" d="M5 21V5l7-2.5L19 5v16"/><path d="M3 21h18M9 9h1.5M13.5 9H15M9 13h1.5M13.5 13H15M10.5 21v-4h3v4"/>',
    'handshake': '<path d="m2 8.5 4-2.5 4.5 1 2.5-1 4.5.5 4.5 2.5M4 7l-2 8 3.5 3M20 7.5l2 7.5-3.5 3M8.5 11.5l3-2.5 7 6.5a1.5 1.5 0 0 1-2.1 2.1L13 14.5M16.3 17.7a1.5 1.5 0 0 1-2.1 2.1L11.5 17M14 19.7a1.5 1.5 0 0 1-2.1.4L8 17"/>',
    'star': '<path class="f" d="m12 3 2.7 5.8 6.3.8-4.6 4.4 1.2 6.3-5.6-3.1-5.6 3.1 1.2-6.3L3 9.6l6.3-.8z"/>',
    'sliders': '<path d="M4 7h9M18 7h2M4 12h3M12 12h8M4 17h10M19 17h1"/><circle class="f" cx="15.5" cy="7" r="2.2"/><circle class="f" cx="9.5" cy="12" r="2.2"/><circle class="f" cx="16.5" cy="17" r="2.2"/>',
    'layers': '<path class="f" d="m12 3 9 4.8-9 4.8-9-4.8z"/><path d="M3.5 12.2l8.5 4.5 8.5-4.5M3.5 16.5 12 21l8.5-4.5"/>',
    'cap': '<path class="f" d="M12 4.5 1.8 9.3 12 14.1l10.2-4.8z"/><path d="M6 11.5v4.3c0 1.6 2.7 2.9 6 2.9s6-1.3 6-2.9v-4.3M22 9.5v5.5"/>',
    'network': '<rect class="f" x="9.5" y="3" width="5" height="4.5" rx="1"/><rect class="f" x="3" y="16" width="5" height="4.5" rx="1"/><rect class="f" x="16" y="16" width="5" height="4.5" rx="1"/><path d="M12 7.5v4M5.5 16v-4.5h13V16"/>',
    'mail': '<rect class="f" x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6.5 8.5 6.5 8.5-6.5"/>',
    'phone': '<path class="f" d="M6.8 3h3l1.4 4.6-2.2 1.8a13 13 0 0 0 5.6 5.6l1.8-2.2 4.6 1.4v3c0 1.8-1.5 3.1-3.3 2.9A16 16 0 0 1 3.9 6.3C3.7 4.5 5 3 6.8 3z"/>',
    'tick': '<path d="m5 12.5 4.5 4.5L19 7.5" stroke-width="2.4"/>',
    'tickc': '<circle class="f" cx="12" cy="12" r="9"/><path d="m8 12.3 2.8 2.8 5.2-5.4" stroke-width="2.2"/>',
    'arrow': '<path d="M4 12h15M13 6l6 6-6 6"/>',
    'chev': '<path d="m9 5 7 7-7 7" stroke-width="2.2"/>',
    'down': '<path d="m6 9 6 6 6-6" stroke-width="2.2"/>',
    'tag': '<path class="f" d="M3 12.6V4.5A1.5 1.5 0 0 1 4.5 3h8.1l8.4 8.4-9.6 9.6z"/><circle cx="8" cy="8" r="1.6"/>',
    'alert': '<circle class="f" cx="12" cy="12" r="9"/><path d="M12 7v6M12 16.6h.01" stroke-width="2.4"/>',
    'play': '<circle class="f" cx="12" cy="12" r="9"/><path d="M10 8.3v7.4l6-3.7z"/>',
    'eye': '<path class="f" d="M2 12s3.6-6.5 10-6.5S22 12 22 12s-3.6 6.5-10 6.5S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    'mirror': '<path d="M12 3v18M9 7 3.5 17H9zM15 7l5.5 10H15z"/>',
    'cup': '<path class="f" d="M4 8h12v6.5a4.5 4.5 0 0 1-4.5 4.5h-3A4.5 4.5 0 0 1 4 14.5z"/><path d="M16 9.5h1.8a2.3 2.3 0 0 1 0 4.6H16M8 2.5c-.8 1 .8 2 0 3M12 2.5c-.8 1 .8 2 0 3"/>',
    'fork': '<path d="M6 3v6a2.5 2.5 0 0 0 5 0V3M8.5 3v18M17.5 21V3c-2.2 1.5-3.5 4.2-3.5 7.5V14h3.5"/>',
    'search': '<circle class="f" cx="11" cy="11" r="7"/><path d="m16.2 16.2 4.8 4.8"/>',
    'headset': '<path d="M4.5 14v-2a7.5 7.5 0 0 1 15 0v2"/><rect class="f" x="3" y="13" width="4" height="6" rx="1.5"/><rect class="f" x="17" y="13" width="4" height="6" rx="1.5"/><path d="M19 19c0 1.5-1.5 2.5-4.5 2.5"/>',
    'brain': '<path class="f" d="M12 5.5A3 3 0 0 0 6.5 5 3.2 3.2 0 0 0 4 9.5a3.5 3.5 0 0 0 .3 5.3A3.3 3.3 0 0 0 7.5 19a3 3 0 0 0 4.5 1zM12 5.5A3 3 0 0 1 17.5 5 3.2 3.2 0 0 1 20 9.5a3.5 3.5 0 0 1-.3 5.3 3.3 3.3 0 0 1-3.2 4.2 3 3 0 0 1-4.5 1"/><path d="M12 5.5v14.5"/>',
}
FILL = {'quote': '<path d="M10 5C5.8 6.5 3 10 3 14.6V19h7v-7H6.6c.5-2.5 2-4.3 4.2-5.3zM21 5c-4.2 1.5-7 5-7 9.6V19h7v-7h-3.4c.5-2.5 2-4.3 4.2-5.3z"/>'}
def I(name):
    if name in FILL: return f'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{FILL[name]}</svg>'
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
FADE = smoother()

CSS = r"""
/* ---- page frame */
#main:has(.ctc-page){padding:0!important}
.post-content:has(.ctc-page)>p:empty{display:none!important}
.ctc-page{--pad:64px;--gut:40px;--line:#E3E8EA;--cl:#E6EAEC;--sh:0 12px 28px -18px rgba(11,22,34,.28);--ch:#A93020;container-name:ctc;background:var(--cr);color:var(--ink);letter-spacing:0}
.ctc-page svg{width:100%;height:100%}
.ctc-page svg .f{fill:currentColor;fill-opacity:.16}
.ctc-page p,.ctc-page li,.ctc-page cite,.ctc-page blockquote,.ctc-page td,.ctc-page th{font-family:var(--bf);letter-spacing:0}
.ctc-page .ctc-section{overflow:hidden;padding:var(--pad) 0}
.ctc-page .ctc-wrap{position:relative;z-index:1;max-width:1240px;padding:0 var(--gut)}
.ctc-page .ctc-cream{background:var(--cr)}
.ctc-page .ctc-sea{background:var(--sea)}
.ctc-page .ctc-white{background:#fff}
.ctc-page .ctc-peach{background:var(--peach)}
.ctc-page .c-r{--cc:var(--r);--ct:#FDECE9;--ck:#B3321F;--cb:#C93B2A;--cf:#fff}
.ctc-page .c-b{--cc:var(--b);--ct:#E6F1FD;--ck:#1565B5;--cb:#1A6FC4;--cf:#fff}
.ctc-page .c-gr{--cc:var(--gr);--ct:#E7F3E9;--ck:#2B6B35;--cb:#2F7A3B;--cf:#fff}
.ctc-page .c-p{--cc:var(--p);--ct:#F1EAFA;--ck:#6230A0;--cb:#7340B8;--cf:#fff}
.ctc-page .c-g{--cc:var(--g);--ct:#FDF2DE;--ck:#8A5A06;--cb:#F0A21E;--cf:#2B2205}
.ctc-page .c-tl{--cc:var(--tl);--ct:#E3F2F1;--ck:#1D6B67;--cb:#1F7A75;--cf:#fff}
.ctc-page .c-t{--cc:var(--t);--ct:#E2EFEE;--ck:#0C5757;--cb:#0C5757;--cf:#fff}
/* ---- type */
.ctc-page h3{font-family:var(--bf)!important;font-size:17px!important;line-height:1.3!important;font-weight:700!important;letter-spacing:-.005em!important;color:var(--n)!important;margin:0!important}
.ctc-page h3.ctc-sf{font-family:var(--hf)!important;letter-spacing:-.01em!important}
/* ---- section header: label + hairline, serif H2, intro; a handwritten note or a stacked side label at the right */
.ctc-page .ctc-top{display:flex;align-items:flex-start;justify-content:space-between;gap:16px 40px;margin-bottom:32px}
.ctc-page .ctc-head{flex:1 1 auto;min-width:0;max-width:860px}
.ctc-page .ctc-eyebrow{display:flex;align-items:center;gap:14px;font:500 12px/1.4 var(--bf)!important;letter-spacing:.24em!important;text-transform:uppercase;color:var(--n);margin:0}
.ctc-page .ctc-eyebrow::after{content:"";flex:none;width:36px;height:1px;background:currentColor;opacity:.6}
.ctc-page .ctc-h2{font-size:clamp(30px,3.6cqi,46px)!important;line-height:1.08!important;font-weight:700!important;letter-spacing:-.01em!important;color:var(--n)!important;margin:12px 0 0!important;text-wrap:balance}
.ctc-page .ctc-intro{font-size:17.5px;line-height:1.55;color:var(--ink);margin:12px 0 0;max-width:780px}
.ctc-page .ctc-intro a{color:var(--t);text-decoration:underline}
.ctc-page .ctc-hand{display:none;flex:none;margin:6px 12px 0 0;transform:rotate(-6deg);font:500 27px/1.1 Caveat,cursive!important;color:var(--n);text-align:center}
.ctc-page .ctc-hand span{display:block}
.ctc-page .ctc-hand svg{width:84px;height:10px;margin:6px auto 0;color:var(--g)}
.ctc-page .ctc-stack{display:none;flex:none;margin:6px 0 0;font:500 12px/1.65 var(--bf);letter-spacing:.24em;text-transform:uppercase;color:var(--n)}
.ctc-page .ctc-stack span{display:block}
.ctc-page .ctc-stack i{display:block;width:34px;height:2px;margin-top:8px;background:var(--g)}
/* ---- shared parts */
.ctc-page .ctc-gi{flex:none;display:block;width:42px;height:42px;color:var(--cc)}
.ctc-page .ctc-ri{flex:none;width:56px;height:56px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:var(--cc);color:var(--cf,#fff)}
.ctc-page .ctc-ri svg{width:50%;height:50%}
.ctc-page .ctc-ri svg .f{fill-opacity:.28}
.ctc-page .ctc-pc{position:relative;display:flex;flex-direction:column;align-items:flex-start;gap:10px;min-width:0;padding:24px 22px 22px;border-radius:16px;background:var(--ct);border:1px solid color-mix(in srgb,var(--cc) 20%,transparent)}
.ctc-page .ctc-pc p{font-size:15px;line-height:1.45;color:var(--ink);margin:0}
.ctc-page .ctc-pc .ctc-gi{margin-bottom:4px}
.ctc-page .ctc-ctr .ctc-pc{align-items:center;text-align:center}
.ctc-page .ctc-hover{transition:transform .35s cubic-bezier(.2,.7,.2,1),box-shadow .35s cubic-bezier(.2,.7,.2,1)}
.ctc-page .ctc-hover:hover{transform:translateY(-3px);box-shadow:0 18px 32px -18px color-mix(in srgb,var(--cc,#0B1622) 60%,transparent)}
.ctc-page .ctc-grid{display:grid;grid-template-columns:minmax(0,1fr);gap:16px}
.ctc-page .ctc-btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:50px;padding:10px 24px;border-radius:6px;border:1.5px solid var(--c);font:600 15.5px/1.2 var(--bf)!important;background:var(--c);color:#fff!important;text-align:center;transition:background .2s,color .2s,border-color .2s,transform .2s}
.ctc-page .ctc-btn:hover{background:var(--ch);border-color:var(--ch);transform:translateY(-1px)}
.ctc-page .ctc-btn--out{background:#fff;border-color:var(--t);color:var(--t)!important}
.ctc-page .ctc-btn--out:hover{background:var(--t);border-color:var(--t);color:#fff!important}
.ctc-page .ctc-btn--ghost{background:transparent;border-color:rgba(255,255,255,.92)}
.ctc-page .ctc-btn--ghost:hover{background:#fff;border-color:#fff;color:var(--d)!important}
.ctc-page .ctc-btns{display:flex;flex-wrap:wrap;gap:12px}
.ctc-page .ctc-s-hero .ctc-btn,.ctc-page .ctc-s-cta .ctc-btn,.ctc-page .ctc-price .ctc-btn{white-space:nowrap}
/* card band (D8): one style everywhere: deep teal, white text, a white round icon, the red button */
.ctc-page .ctc-band{display:flex;flex-wrap:wrap;align-items:center;gap:14px 22px;margin-top:24px;padding:20px 24px;background:var(--d);border-radius:16px;box-shadow:0 14px 30px -18px rgba(7,66,68,.55)}
.ctc-page .ctc-band .ctc-ri{background:#fff;color:var(--d)}
.ctc-page .ctc-band__t{flex:1 1 280px;min-width:0}
.ctc-page .ctc-band__t h3{font-size:19px!important;color:#fff!important}
.ctc-page .ctc-band__t p{font-size:15px;line-height:1.45;color:rgba(255,255,255,.88);margin:4px 0 0}
.ctc-page .ctc-img{position:relative;border-radius:18px;min-width:0;aspect-ratio:16/10;box-shadow:0 18px 38px -22px rgba(11,22,34,.5)}
.ctc-page .ctc-img picture{position:absolute;inset:0;display:block;border-radius:inherit;overflow:hidden}
.ctc-page .ctc-img img{display:block;max-width:none}
/* photo beside a card grid: exactly as tall as the grid (U13) */
.ctc-page .ctc-split{display:grid;grid-template-columns:minmax(0,1fr);gap:20px}
/* ---- 1 hero */
.ctc-page .ctc-s-hero{padding-bottom:0}
.ctc-page .ctc-hero__grid{display:grid;grid-template-columns:minmax(0,1fr);gap:28px;align-items:center}
.ctc-page .ctc-s-hero .ctc-eyebrow{color:var(--t)}
.ctc-page .ctc-s-hero h1{font-size:clamp(36px,4.6cqi,60px)!important;line-height:1.06!important;font-weight:700!important;letter-spacing:-.015em!important;color:var(--n)!important;margin:16px 0 18px!important;text-wrap:balance}
.ctc-page .ctc-hero__sub{font:700 clamp(19px,1.9cqi,22px)/1.3 var(--hf)!important;color:var(--n);margin:0 0 8px!important}
.ctc-page .ctc-hero__lead{font-size:clamp(16.5px,1.6cqi,18.5px);line-height:1.55;color:var(--ink);max-width:600px;margin:0 0 26px!important}
.ctc-page .ctc-s-hero .ctc-hand{margin:26px 0 0 4px;text-align:left}
.ctc-page .ctc-s-hero .ctc-hand svg{margin-left:30px}
.ctc-page .ctc-hero__photo{position:relative;min-width:0}
.ctc-page .ctc-hero__photo .ctc-img{aspect-ratio:3/2;border-radius:22px}
.ctc-page .ctc-chips{display:flex;flex-wrap:wrap;gap:10px;margin:18px 0 0;padding:0;list-style:none}
.ctc-page .ctc-chip{display:inline-flex;align-items:center;gap:9px;padding:9px 14px 9px 10px;border-radius:12px;background:#fff;box-shadow:0 10px 24px -12px rgba(11,22,34,.35);font:600 14.5px/1.2 var(--bf);color:var(--n)}
.ctc-page .ctc-chip .ctc-gi{width:26px;height:26px}
.ctc-page .ctc-facts{position:relative;z-index:2;margin-top:44px;background:#E4F0EE;border-top:1px solid #D2E5E2}
.ctc-page .ctc-facts ul{display:grid;grid-template-columns:minmax(0,1fr);gap:4px 28px;padding-top:18px;padding-bottom:18px}
.ctc-page .ctc-fact{display:flex;align-items:flex-start;gap:14px;padding:8px 0;min-width:0}
.ctc-page .ctc-fact .ctc-gi{width:36px;height:36px;color:var(--t)}
.ctc-page .ctc-fact div{padding-top:3px;min-width:0}
.ctc-page .ctc-fact b{display:block;font:700 16.5px/1.25 var(--bf);color:var(--n)}
.ctc-page .ctc-fact span{display:block;font-size:14.5px;line-height:1.35;color:var(--ink);margin-top:3px}
/* ---- 2 glance: H2 left, paragraphs right, 3 tiles */
.ctc-page .ctc-glx{display:grid;grid-template-columns:minmax(0,1fr);gap:16px 56px;margin-bottom:32px}
.ctc-page .ctc-glx .ctc-intro:first-child{margin-top:0}
.ctc-page .ctc-glx .ctc-stack{margin-top:26px}
.ctc-page .ctc-tile{display:flex;flex-direction:column;align-items:center;text-align:center;gap:10px;min-width:0;padding:0 0 24px;border-radius:16px;background:#fff;border:1px solid var(--cl);box-shadow:var(--sh);overflow:hidden}
.ctc-page .ctc-tile__top{align-self:stretch;display:flex;justify-content:center;padding:22px 0 18px;background:var(--ct)}
.ctc-page .ctc-tile__top .ctc-gi{width:52px;height:52px}
.ctc-page .ctc-tile h3{font-size:22px!important;margin-top:8px!important;padding:0 20px}
.ctc-page .ctc-tile p{font:500 16px/1.5 var(--bf);color:var(--ink);margin:0;padding:0 24px;max-width:380px}
/* ---- 4 challenges: From → To pairs */
.ctc-page .ctc-pairs{display:grid;grid-template-columns:minmax(0,1fr);gap:16px}
.ctc-page .ctc-pair{display:grid;grid-template-columns:minmax(0,1fr);gap:8px;padding:10px;border-radius:18px;background:#fff;border:1px solid var(--cl);box-shadow:var(--sh);min-width:0}
.ctc-page .ctc-ft{display:flex;flex-direction:column;align-items:flex-start;gap:4px;padding:16px;border-radius:12px;background:var(--ct);min-width:0}
.ctc-page .ctc-ft .ctc-gi{width:32px;height:32px;margin-bottom:6px}
.ctc-page .ctc-ft small{font:500 13.5px/1.2 var(--bf);color:var(--ink)}
.ctc-page .ctc-ft b{font:700 16.5px/1.3 var(--bf);color:var(--n)}
.ctc-page .ctc-ft em{margin-top:8px;padding:4px 10px;border-radius:999px;background:#fff;font:600 12.5px/1.3 var(--bf);font-style:normal;color:var(--ck);border:1px solid color-mix(in srgb,var(--cc) 30%,transparent)}
.ctc-page .ctc-ft__arr{display:flex;align-items:center;justify-content:center;color:var(--t)}
.ctc-page .ctc-ft__arr span{width:24px;height:24px;transform:rotate(90deg)}
/* ---- 5 outcomes */
.ctc-page .ctc-banner{display:flex;align-items:center;gap:18px;margin-top:22px;padding:18px 24px;border-radius:14px;background:#E4F0EE;border:1px solid #D2E5E2}
.ctc-page .ctc-banner .ctc-gi{width:40px;height:40px;color:var(--t)}
.ctc-page .ctc-banner p{font:600 18px/1.4 var(--bf);color:var(--n);margin:0}
/* ---- 6 apply: photo in the header row, a 3-column table */
.ctc-page .ctc-aphead{display:grid;grid-template-columns:minmax(0,1fr);gap:24px;margin-bottom:28px;align-items:center}
.ctc-page .ctc-aphead .ctc-top{margin:0}
.ctc-page .ctc-tbl{display:grid;gap:8px}
.ctc-page .ctc-tr{display:grid;grid-template-columns:minmax(0,1fr);gap:4px;padding:14px 16px;border-radius:12px;background:#fff;border:1px solid var(--cl);box-shadow:0 6px 16px -12px rgba(11,22,34,.25)}
.ctc-page .ctc-tr--h{display:none}
.ctc-page .ctc-td{min-width:0;font-size:15px;line-height:1.4;color:var(--ink)}
.ctc-page .ctc-td small{display:block;font:600 12px/1.3 var(--bf);letter-spacing:.08em;text-transform:uppercase;color:var(--mut);margin-bottom:2px}
.ctc-page .ctc-td--s{display:flex;align-items:center;gap:14px;font:600 16px/1.3 var(--bf);color:var(--n);margin-bottom:6px}
.ctc-page .ctc-td--s .ctc-gi{width:30px;height:30px}
/* ---- 7 framework: chevron cards */
.ctc-page .ctc-chev{display:grid;grid-template-columns:minmax(0,1fr);gap:10px}
.ctc-page .ctc-chev li{position:relative;display:flex;align-items:center;gap:16px;min-width:0;padding:22px 22px 34px;background:var(--ct);clip-path:polygon(0 0,100% 0,100% calc(100% - 16px),50% 100%,0 calc(100% - 16px))}
.ctc-page .ctc-chev li .ctc-gi{width:40px;height:40px}
.ctc-page .ctc-chev p{font-size:14.5px;line-height:1.4;color:var(--ink);margin:4px 0 0}
.ctc-page .ctc-chev li:first-child{border-radius:14px 14px 0 0}
/* ---- 8 curriculum: white module cards on a pale tray */
.ctc-page .ctc-tray{padding:14px;border-radius:22px;background:#EEF4F3;border:1px solid #DCE8E6}
.ctc-page .ctc-mods{display:grid;grid-template-columns:minmax(0,1fr);gap:12px}
.ctc-page .ctc-module{display:flex;flex-direction:column;align-items:flex-start;gap:8px;min-width:0;padding:22px 20px;border-radius:14px;background:#fff;border:1px solid var(--cl);box-shadow:0 8px 20px -16px rgba(11,22,34,.35)}
.ctc-page .ctc-module .ctc-ri{width:52px;height:52px;margin-bottom:6px}
.ctc-page .ctc-module small{font:700 14px/1 var(--bf);color:var(--ck)}
.ctc-page .ctc-module p{font-size:14.5px;line-height:1.45;color:var(--ink);margin:0}
/* ---- 9 scenarios */
.ctc-page .ctc-scen em{display:inline-flex;margin-top:auto;padding:5px 12px;border-radius:999px;background:#fff;font:600 13px/1.3 var(--bf);font-style:normal;color:var(--ck);border:1px solid color-mix(in srgb,var(--cc) 30%,transparent)}
.ctc-page .ctc-scen p{margin-bottom:6px!important}
/* ---- 10 choose */
.ctc-page .ctc-chrow{display:grid;grid-template-columns:minmax(0,1fr);gap:24px;align-items:center;margin-bottom:28px}
.ctc-page .ctc-chrow .ctc-intro:first-child{margin-top:0}
/* ---- 11 audience: photo top right, two tinted panels */
.ctc-page .ctc-audhead{display:grid;grid-template-columns:minmax(0,1fr);gap:24px;align-items:center;margin-bottom:28px}
.ctc-page .ctc-audhead .ctc-top{margin:0}
.ctc-page .ctc-panels{display:grid;grid-template-columns:minmax(0,1fr);gap:16px}
.ctc-page .ctc-panel{min-width:0;padding:22px;border-radius:18px;background:var(--ct);border:1px solid color-mix(in srgb,var(--cc) 25%,transparent)}
.ctc-page .ctc-panel__h{display:flex;align-items:center;gap:14px;margin-bottom:16px}
.ctc-page .ctc-panel__h .ctc-ri{width:46px;height:46px}
.ctc-page .ctc-panel__h h3{font-size:21px!important}
.ctc-page .ctc-panel ul{display:grid;gap:8px}
.ctc-page .ctc-panel li{display:flex;align-items:center;gap:14px;padding:12px 16px;border-radius:12px;background:#fff;font:500 15.5px/1.35 var(--bf);color:var(--n)}
.ctc-page .ctc-panel li .ctc-gi{width:28px;height:28px}
/* ---- 13 assess: numbered cards */
.ctc-page .ctc-num{flex:none;width:42px;height:42px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:#fff;border:1.5px solid color-mix(in srgb,var(--cc) 45%,transparent);font:700 15px/1 var(--bf);color:var(--ck)}
/* ---- 15 customisation, 16 formats: column cards with a tinted round-icon header */
.ctc-page .ctc-colc{display:flex;flex-direction:column;min-width:0;border-radius:18px;background:#fff;border:1px solid var(--cl);box-shadow:var(--sh);overflow:hidden}
.ctc-page .ctc-colc__h{display:flex;align-items:center;gap:16px;padding:20px 22px;background:var(--ct)}
.ctc-page .ctc-colc__h h3{font-size:22px!important}
.ctc-page .ctc-colc__h p{font-size:15px;line-height:1.45;color:var(--ink);margin:4px 0 0}
.ctc-page .ctc-rows{display:grid;grid-template-columns:minmax(0,1fr);padding:6px 22px 10px;column-gap:40px}
.ctc-page .ctc-rows li{display:flex;align-items:flex-start;gap:16px;padding:16px 0;border-top:1px solid var(--line)}
.ctc-page .ctc-rows li:first-child{border-top:0}
.ctc-page .ctc-rows .ctc-gi{width:32px;height:32px;color:var(--t)}
.ctc-page .ctc-rows p{font-size:15px;line-height:1.45;color:var(--ink);margin:3px 0 0}
.ctc-page .ctc-fmts{display:grid;grid-template-columns:minmax(0,1fr);gap:18px}
.ctc-page .ctc-match{flex:1;display:flex;flex-direction:column;justify-content:center;align-items:flex-start;gap:12px;padding:24px 22px}
.ctc-page .ctc-match p{font-size:16px;line-height:1.5;color:var(--ink);margin:0}
.ctc-page .ctc-fmts>.ctc-img{aspect-ratio:4/3}
/* ---- 18 agenda */
.ctc-page .ctc-days{display:grid;grid-template-columns:minmax(0,1fr);gap:18px}
.ctc-page .ctc-day{display:flex;flex-direction:column;min-width:0;border-radius:18px;background:#fff;border:1px solid var(--cl);box-shadow:var(--sh);overflow:hidden}
.ctc-page .ctc-day__h{display:flex;align-items:center;gap:16px;padding:18px 20px;background:var(--ct)}
.ctc-page .ctc-day__h .ctc-gi{width:44px;height:44px;color:var(--cc)}
.ctc-page .ctc-day__h h3{font-size:28px!important}
.ctc-page .ctc-day__h p{font-size:16px;color:var(--n);margin:2px 0 0}
.ctc-page .ctc-rowh,.ctc-page .ctc-row{display:grid;grid-template-columns:130px minmax(0,1fr);align-items:center}
.ctc-page .ctc-rowh{margin:12px 12px 0;padding:10px 0;border-radius:8px 8px 0 0;background:#F1F4F5;font:600 12.5px/1.2 var(--bf);letter-spacing:.14em;text-transform:uppercase;color:var(--ink)}
.ctc-page .ctc-rowh>*,.ctc-page .ctc-row>*{padding:0 16px}
.ctc-page .ctc-rows2{margin:0 12px 12px}
.ctc-page .ctc-row{min-height:50px;border-bottom:1px solid var(--line)}
.ctc-page .ctc-row:last-child{border-bottom:0}
.ctc-page .ctc-row time{font-size:15px;color:var(--n);white-space:nowrap;font-variant-numeric:tabular-nums}
.ctc-page .ctc-row div{padding-top:10px;padding-bottom:10px;font:500 15.5px/1.35 var(--bf);color:var(--n)}
.ctc-page .ctc-row small{display:block;font:600 12px/1.3 var(--bf);letter-spacing:.06em;text-transform:uppercase;color:var(--mut);margin-bottom:2px}
.ctc-page .ctc-row--brk{background:var(--sea)}
.ctc-page .ctc-row--lunch{background:var(--peach)}
.ctc-page .ctc-row--brk div{font-weight:700}
.ctc-page .ctc-bar{display:flex;align-items:center;gap:16px;margin-top:20px;padding:16px 22px;border-radius:14px;background:#fff;border:1.5px solid #CFE4E1}
.ctc-page .ctc-bar .ctc-gi{width:36px;height:36px;color:var(--t)}
.ctc-page .ctc-bar p{font-size:15.5px;line-height:1.45;color:var(--n);margin:0}
/* ---- 19 resources */
.ctc-page .ctc-reshead{display:grid;grid-template-columns:minmax(0,1fr);gap:24px;align-items:center;margin-bottom:28px}
.ctc-page .ctc-reshead .ctc-top{margin:0;flex-direction:column}
.ctc-page .ctc-reshead .ctc-hand{margin:8px 0 0 18px}
.ctc-page .ctc-notice{display:flex;align-items:center;gap:16px;margin-top:22px;padding:16px 22px;border-radius:14px;background:#FCE9E6;border:1px solid #F5C9C2}
.ctc-page .ctc-notice .ctc-gi{width:36px;height:36px;color:var(--r)}
.ctc-page .ctc-notice p{font:600 16px/1.4 var(--bf);color:#9E2A1B;margin:0}
/* ---- 20 pricing */
.ctc-page .ctc-prices{display:grid;grid-template-columns:minmax(0,1fr);gap:16px}
.ctc-page .ctc-price{display:flex;flex-direction:column;align-items:center;text-align:center;min-width:0;padding:26px 22px 22px;border-radius:18px;background:#fff;border:1px solid #F0E2D4;box-shadow:0 14px 30px -18px rgba(11,22,34,.3)}
.ctc-page .ctc-price .ctc-ri{width:76px;height:76px;background:var(--ct);color:var(--cc)}
.ctc-page .ctc-price .ctc-ri svg .f{fill-opacity:.2}
.ctc-page .ctc-price h3{font-size:24px!important;margin-top:16px!important}
.ctc-page .ctc-price p{flex:1;font-size:15px;line-height:1.45;color:var(--ink);margin:10px 0 0;padding-bottom:16px;border-bottom:1px solid var(--line);align-self:stretch}
.ctc-page .ctc-price b{display:block;margin-top:16px;font:700 clamp(28px,2.6cqi,34px)/1.1 var(--hf);letter-spacing:-.01em;color:var(--n);white-space:nowrap}
.ctc-page .ctc-price span{display:block;font-size:14px;color:var(--mut);margin:4px 0 16px}
.ctc-page .ctc-price .ctc-btn{align-self:stretch;padding:10px 12px;background:var(--cb);border-color:var(--cb);color:var(--cf)!important}
.ctc-page .ctc-price .ctc-btn:hover{background:var(--ck);border-color:var(--ck);color:#fff!important}
.ctc-page .ctc-disc{display:flex;flex-wrap:wrap;align-items:center;gap:12px 22px;margin-top:20px;padding:18px 24px;border-radius:14px;background:#E4F0EE;border:1px solid #D2E5E2}
.ctc-page .ctc-disc .ctc-gi{width:34px;height:34px;color:var(--d)}
.ctc-page .ctc-disc b{flex:1 1 320px;font:700 17px/1.4 var(--bf);color:var(--n)}
.ctc-page .ctc-disc span{flex:1 1 260px;font-size:15.5px;line-height:1.45;color:var(--ink)}
/* ---- 22 reviews: white cards on a pale tray, every logo in one equal box */
.ctc-page .ctc-revs{display:grid;grid-template-columns:minmax(0,1fr);gap:14px}
.ctc-page .ctc-review{display:flex;flex-direction:column;margin:0;min-width:0;padding:26px 26px 22px;border-radius:16px;background:#fff;border:1px solid var(--cl);box-shadow:0 8px 20px -16px rgba(11,22,34,.35)}
.ctc-page .ctc-review>svg{width:40px;height:34px;color:var(--tl)}
.ctc-page .ctc-review blockquote{flex:1;margin:14px 0 0!important;font:500 19px/1.5 var(--hf)!important;color:var(--n);font-style:normal}
.ctc-page .ctc-review figcaption{display:flex;align-items:center;gap:16px;margin-top:20px;padding-top:18px;border-top:1px solid var(--line)}
.ctc-page .ctc-logo{flex:none;width:128px;height:60px;display:flex;align-items:center;justify-content:center;padding:6px 10px;border-radius:10px;background:#fff;border:1px solid var(--cl)}
.ctc-page .ctc-logo img{display:block;width:auto;height:auto;max-width:100%;max-height:100%;object-fit:contain}
.ctc-page .ctc-review cite{font:700 15.5px/1.35 var(--bf);font-style:normal;color:var(--n)}
.ctc-page .ctc-revnote{margin-top:18px!important;font-size:15.5px;color:var(--ink)}
.ctc-page .ctc-revnote a{color:var(--t);text-decoration:underline}
/* ---- 23 faq */
.ctc-page .ctc-faqs{display:grid;grid-template-columns:minmax(0,1fr);gap:10px 18px}
.ctc-page .ctc-faqcol{display:grid;gap:10px;align-content:start;min-width:0}
.ctc-page .ctc-faq{margin:0;background:#fff;border:1px solid var(--cl);border-radius:14px;overflow:hidden;box-shadow:0 6px 16px -12px rgba(11,22,34,.25)}
.ctc-page .ctc-faq summary{gap:16px;min-height:68px;padding:10px 18px 10px 14px;font:600 16px/1.35 var(--bf);color:var(--n)}
.ctc-page .ctc-faq summary b{flex:none;width:38px;height:38px;border-radius:50%;background:#E4F0EE;color:var(--t);display:flex;align-items:center;justify-content:center;font:700 15px/1 var(--bf)}
.ctc-page .ctc-faq summary span{flex:1 1 auto;min-width:0}
.ctc-page .ctc-faq summary>svg{flex:none;width:20px;height:20px;color:var(--t);transition:transform .25s}
.ctc-page .ctc-faq[open] summary>svg{transform:rotate(180deg)}
.ctc-page .ctc-faq__a{padding:0 22px 18px 68px}
.ctc-page .ctc-faq__a p{font-size:15.5px;line-height:1.55;color:var(--ink)}
.ctc-page .ctc-faq__a a{color:var(--t);text-decoration:underline}
/* ---- 24 top 6 courses: tinted header with a big icon, icon tile, title, line, round arrow */
.ctc-page .ctc-crs{display:flex;flex-direction:column;min-width:0;border-radius:18px;background:#fff;border:1px solid var(--cl);overflow:hidden;color:var(--ink);box-shadow:var(--sh)}
.ctc-page .ctc-crs__top{position:relative;flex:none;height:104px;background:var(--ct);overflow:hidden}
.ctc-page .ctc-crs__top>svg{position:absolute;right:18px;top:12px;width:96px;height:96px;color:var(--cc);opacity:.32}
.ctc-page .ctc-crs__top small{position:absolute;left:20px;top:16px;padding:4px 10px;border-radius:999px;background:#fff;font:600 11.5px/1.3 var(--bf);letter-spacing:.12em;text-transform:uppercase;color:var(--ck)}
.ctc-page .ctc-crs__b{position:relative;flex:1;display:flex;flex-direction:column;gap:6px;padding:40px 22px 20px}
.ctc-page .ctc-crs__ic{position:absolute;left:20px;top:-30px;width:58px;height:58px;border-radius:14px;display:flex;align-items:center;justify-content:center;background:var(--cc);color:var(--cf);box-shadow:0 0 0 5px #fff}
.ctc-page .ctc-crs__ic svg{width:28px;height:28px}
.ctc-page .ctc-crs__ic svg .f{fill-opacity:.3}
.ctc-page .ctc-crs h3{font-size:21px!important}
.ctc-page .ctc-crs p{font-size:15px;line-height:1.45;color:var(--ink);margin:0}
.ctc-page .ctc-crs__go{display:flex;align-items:center;justify-content:space-between;margin-top:auto;padding-top:14px;font:700 15px/1.3 var(--bf);color:var(--ck)}
.ctc-page .ctc-crs__go svg{flex:none;width:38px;height:38px;padding:9px;border-radius:50%;background:var(--ct);color:var(--ck);transition:transform .3s,background .3s,color .3s}
.ctc-page .ctc-crs:hover .ctc-crs__go svg{transform:translateX(4px);background:var(--cc);color:var(--cf)}
/* ---- 25 locations: region cards left, the floating map right */
.ctc-page .ctc-loc{display:grid;grid-template-columns:minmax(0,1fr);gap:28px;align-items:center}
.ctc-page .ctc-regs{display:grid;grid-template-columns:minmax(0,1fr);gap:12px}
.ctc-page .ctc-reg{display:flex;flex-direction:column;align-items:center;text-align:center;gap:6px;min-width:0;padding:18px 14px;border-radius:14px;background:var(--ct);border:1px solid color-mix(in srgb,var(--cc) 22%,transparent)}
.ctc-page .ctc-reg .ctc-gi{width:34px;height:34px}
.ctc-page .ctc-reg h3{font-size:16px!important}
.ctc-page .ctc-reg p{font-size:14.5px;line-height:1.55;color:var(--ink);margin:2px 0 0}
.ctc-page .ctc-sites{margin-top:16px;padding:18px 22px;border-radius:14px;background:#fff;border:1px solid var(--cl);box-shadow:var(--sh)}
.ctc-page .ctc-sites h3{margin-bottom:10px!important}
.ctc-page .ctc-sites ul{display:grid;grid-template-columns:minmax(0,1fr);gap:8px 24px}
.ctc-page .ctc-sites li{display:flex;align-items:flex-start;gap:10px;font-size:15px;line-height:1.4;color:var(--n)}
.ctc-page .ctc-sites li svg{flex:none;width:20px;height:20px;color:var(--t);margin-top:1px}
.ctc-page .ctc-map{width:100%;max-width:520px;margin:0 auto}
.ctc-page .ctc-map svg{height:auto}
/* ---- 26 cta: deep teal, the photo fading in from the right, a numbered strip along the bottom edge (U33) */
.ctc-page .ctc-s-cta{position:relative;padding:0;background:var(--d)}
.ctc-page .ctc-cta__bg{position:absolute!important;right:0;top:0;bottom:0;width:50%;border-radius:0!important;aspect-ratio:auto!important;box-shadow:none!important;-webkit-mask-image:@@FADE;mask-image:@@FADE}
.ctc-page .ctc-cta__bg picture{border-radius:0!important}
.ctc-page .ctc-s-cta .ctc-wrap{padding-top:64px;padding-bottom:40px}
.ctc-page .ctc-cta__copy{position:relative;z-index:2}
.ctc-page .ctc-s-cta .ctc-eyebrow{color:#CFE6E3}
.ctc-page .ctc-s-cta .ctc-h2{color:#fff!important;font-size:clamp(32px,4cqi,50px)!important}
.ctc-page .ctc-s-cta .ctc-intro{color:rgba(255,255,255,.92);font-size:18px}
.ctc-page .ctc-s-cta .ctc-btns{margin-top:28px}
.ctc-page .ctc-pts{position:relative;z-index:2;border-top:1px solid rgba(255,255,255,.16);background:rgba(3,40,42,.55)}
.ctc-page .ctc-pts ol{display:grid;grid-template-columns:minmax(0,1fr);gap:16px 0;padding-top:22px;padding-bottom:22px}
.ctc-page .ctc-pt{display:flex;align-items:baseline;gap:16px;min-width:0}
.ctc-page .ctc-pt i{flex:none;font:700 30px/1 var(--hf);font-style:normal;color:var(--g)}
.ctc-page .ctc-pt b{display:block;font:700 16.5px/1.3 var(--bf);color:#fff}
.ctc-page .ctc-pt span{display:block;font-size:14.5px;line-height:1.4;color:rgba(255,255,255,.84);margin-top:3px}
/* ---- 27 process: numbered cards, › on its own rail in the gap (U26) */
.ctc-page .ctc-proc{display:grid;grid-template-columns:minmax(0,1fr);gap:36px;max-width:640px;margin:0 auto}
.ctc-page .ctc-proc>li{position:relative;min-width:0}
.ctc-page .ctc-proc .ctc-pc{height:100%;padding-top:26px}
.ctc-page .ctc-proc .ctc-num{position:absolute;right:16px;top:16px}
.ctc-page .ctc-proc__arr{position:absolute;left:50%;top:100%;width:36px;height:36px;display:flex;align-items:center;justify-content:center;transform:translateX(-50%) rotate(90deg);color:var(--t)}
.ctc-page .ctc-proc__arr svg{width:24px;height:24px}
/* ---- 28 enquire: form card + contact panel, the panel exactly as tall as the form card (U28) */
.ctc-page .ctc-enq{display:grid;grid-template-columns:minmax(0,1fr);gap:18px}
.ctc-page .ctc-fcard{min-width:0;padding:28px;border-radius:18px;background:#fff;border:1px solid var(--cl);box-shadow:var(--sh)}
.ctc-page .ctc-fcard>h3{font-size:24px!important;margin-top:10px!important}
.ctc-page .ctc-fcard>p{font-size:15px;color:var(--mut);margin:4px 0 20px}
.ctc-page .ctc-fcard>p.ctc-eyebrow{font-size:12px;margin:0;color:var(--t)}
.ctc-page .ctc-fcard>p.ctc-priv{font-size:14px;margin:14px 0 0}
.ctc-page .ctc-priv a{color:var(--t);text-decoration:underline}
.ctc-page .ctc-contact{display:flex;flex-direction:column;min-width:0;padding:10px 26px;border-radius:18px;background:#E4F0EE;border:1px solid #D2E5E2}
.ctc-page .ctc-contact li{flex:1;display:flex;align-items:center;gap:18px;padding:20px 0;border-top:1px solid #C9DEDB}
.ctc-page .ctc-contact li:first-child{border-top:0}
.ctc-page .ctc-contact .ctc-gi{width:38px;height:38px;color:var(--t)}
.ctc-page .ctc-contact h3{font-size:18px!important}
.ctc-page .ctc-contact p{font-size:15px;line-height:1.5;color:var(--ink);margin:3px 0 0;overflow-wrap:anywhere}
.ctc-page .ctc-contact a{color:var(--t);font-weight:600}
.ctc-page .ctc-form{container:ctcf/inline-size}
.ctc-page .ctc-form .forminator-ui.forminator-custom-form{margin:0!important;padding:0!important;background:none!important;border:0!important;font-family:var(--bf)}
.ctc-page .ctc-form .forminator-ui .forminator-row{display:flex!important;gap:16px;margin:0 0 14px!important}
.ctc-page .ctc-form .forminator-ui .forminator-row>.forminator-col{flex:1 1 0;min-width:0;padding:0!important;margin:0!important}
.ctc-page .ctc-form .forminator-ui .forminator-label{display:block!important;font:600 14px/1.3 var(--bf)!important;color:var(--n)!important;margin:0 0 6px!important}
.ctc-page .ctc-form .forminator-ui .forminator-required{color:var(--c)!important}
.ctc-page .ctc-form .forminator-ui input.forminator-input,.ctc-page .ctc-form .forminator-ui textarea.forminator-textarea{width:100%!important;height:auto!important;min-height:44px;border:1px solid #CBD6D8!important;border-radius:6px!important;padding:10px 14px!important;font:400 15px/1.4 var(--bf)!important;color:var(--ink)!important;background:#fff!important;box-shadow:none!important}
.ctc-page .ctc-form .forminator-ui textarea.forminator-textarea{min-height:120px!important;resize:vertical}
.ctc-page .ctc-form .forminator-ui input.forminator-input:focus,.ctc-page .ctc-form .forminator-ui textarea.forminator-textarea:focus{border-color:var(--t)!important;box-shadow:0 0 0 3px rgba(12,87,87,.15)!important;outline:0!important}
.ctc-page .ctc-form .forminator-ui .iti{display:block!important;width:100%!important}
.ctc-page .ctc-form .forminator-ui .iti input.forminator-input{padding-left:92px!important}
.ctc-page .ctc-form .forminator-ui .forminator-checkbox-box{border-color:var(--t)!important}
.ctc-page .ctc-form .forminator-ui .forminator-description:has(>span[data-limit]:only-child),.ctc-page .ctc-form .forminator-ui .forminator-description>span[data-limit]{display:none!important}
.ctc-page .ctc-form .forminator-ui .forminator-error-message{margin-top:4px!important;padding:0!important;background:none!important;font-size:13px!important;color:#B23A1F!important}
.ctc-page .ctc-form .forminator-ui .forminator-button-submit{display:inline-flex!important;align-items:center;justify-content:center;width:100%;min-height:50px;height:auto!important;padding:10px 32px!important;border:0!important;border-radius:6px!important;background:var(--c)!important;color:#fff!important;font:600 16px/1.2 var(--bf)!important;text-transform:none!important;box-shadow:none!important;cursor:pointer}
.ctc-page .ctc-form .forminator-ui .forminator-button-submit:hover{background:var(--ch)!important}
.ctc-page .ctc-form .forminator-module-edit-link{display:none!important}
.ctc-page .ctc-form .forminator-g-recaptcha iframe{width:304px!important;max-width:none!important}
@container ctcf (max-width:419px){.ctc-page .ctc-form .forminator-ui .forminator-row{flex-direction:column;gap:14px}}
@container ctcf (max-width:303px){.ctc-page .ctc-form .forminator-g-recaptcha{transform:scale(.8);transform-origin:0 0;width:244px!important;height:63px!important;overflow:visible!important}}
/* ---- wider pages */
@container ctc (min-width:480px){
.ctc-page .ctc-pair{grid-template-columns:minmax(0,1fr) 22px minmax(0,1fr);gap:4px}
.ctc-page .ctc-ft__arr span{transform:none}
}
@container ctc (min-width:560px){
.ctc-page .ctc-g2,.ctc-page .ctc-mods,.ctc-page .ctc-prices,.ctc-page .ctc-g6,.ctc-page .ctc-g4,.ctc-page .ctc-sites ul{grid-template-columns:repeat(2,minmax(0,1fr))}
.ctc-page .ctc-g5{grid-template-columns:repeat(6,minmax(0,1fr))}
.ctc-page .ctc-g5>*{grid-column:span 3}
.ctc-page .ctc-g5>:nth-child(-n+3){grid-column:span 2}
.ctc-page .ctc-regs{grid-template-columns:repeat(6,minmax(0,1fr))}
.ctc-page .ctc-reg{grid-column:span 2}
.ctc-page .ctc-reg:nth-child(n+4){grid-column:span 3}
.ctc-page .ctc-facts ul{grid-template-columns:repeat(2,minmax(0,1fr))}
.ctc-page .ctc-rows--2{grid-template-columns:repeat(2,minmax(0,1fr))}
.ctc-page .ctc-rows--2 li:nth-child(4){border-top:0}
}
@container ctc (min-width:640px){
.ctc-page .ctc-s-hero .ctc-btns,.ctc-page .ctc-s-cta .ctc-btns{flex-wrap:nowrap}
.ctc-page .ctc-tr{grid-template-columns:minmax(0,1.1fr) minmax(0,1fr) minmax(0,1fr);align-items:center;gap:0;padding:0;border-radius:10px}
.ctc-page .ctc-tr--h{display:grid;background:#DDEDEA;border-color:#CFE4E1;box-shadow:none}
.ctc-page .ctc-tr--h>div{padding:14px 18px;font:700 15.5px/1.3 var(--bf);color:var(--n)}
.ctc-page .ctc-td{padding:14px 18px;height:100%;display:flex;align-items:center}
.ctc-page .ctc-td+.ctc-td{border-left:1px solid var(--line)}
.ctc-page .ctc-td small{display:none}
.ctc-page .ctc-td--s{margin:0}
}
@container ctc (min-width:760px){
.ctc-page .ctc-g3,.ctc-page .ctc-panels,.ctc-page .ctc-days,.ctc-page .ctc-revs3,.ctc-page .ctc-pairs{grid-template-columns:repeat(2,minmax(0,1fr))}
.ctc-page .ctc-g3{grid-template-columns:repeat(3,minmax(0,1fr))}
.ctc-page .ctc-g6{grid-template-columns:repeat(3,minmax(0,1fr))}
.ctc-page .ctc-revs{grid-template-columns:repeat(3,minmax(0,1fr))}
.ctc-page .ctc-faqs{grid-template-columns:repeat(2,minmax(0,1fr))}
.ctc-page .ctc-pts ol{grid-template-columns:repeat(3,minmax(0,1fr))}
.ctc-page .ctc-pt+.ctc-pt{padding-left:24px;border-left:1px solid rgba(255,255,255,.22)}
.ctc-page .ctc-pt{padding-right:20px}
.ctc-page .ctc-fmts{grid-template-columns:repeat(2,minmax(0,1fr))}
.ctc-page .ctc-fmts>.ctc-img{grid-column:1/-1;aspect-ratio:21/9}
}
@container ctc (max-width:899px){.ctc-page .ctc-cta__bg{display:none!important}}
@container ctc (min-width:900px) and (max-width:1079px){.ctc-page .ctc-s-hero .ctc-btns,.ctc-page .ctc-s-cta .ctc-btns{flex-wrap:wrap}}
@container ctc (min-width:900px){
.ctc-page .ctc-hand{display:block}
.ctc-page .ctc-hero__grid{grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:44px}
.ctc-page .ctc-hero__photo{padding:24px 0}
.ctc-page .ctc-chips{position:absolute;inset:0;margin:0;pointer-events:none}
.ctc-page .ctc-chip{position:absolute;flex-direction:column;gap:8px;width:118px;padding:14px 10px;text-align:center;font-size:14px}
.ctc-page .ctc-chip .ctc-gi{width:34px;height:34px}
.ctc-page .ctc-chip:nth-child(1){left:-30px;top:6%}
.ctc-page .ctc-chip:nth-child(2){right:22%;top:0}
.ctc-page .ctc-chip:nth-child(3){left:-38px;top:44%}
.ctc-page .ctc-chip:nth-child(4){right:-14px;top:38%}
.ctc-page .ctc-chip:nth-child(5){right:6%;bottom:0}
.ctc-page .ctc-glx{grid-template-columns:minmax(0,44fr) minmax(0,56fr);margin-bottom:36px}
.ctc-page .ctc-split{grid-template-columns:minmax(0,40fr) minmax(0,60fr);gap:24px}
.ctc-page .ctc-split>.ctc-img{aspect-ratio:auto;height:100%;min-height:100%}
.ctc-page .ctc-split--r>.ctc-img{order:2}
.ctc-page .ctc-split--r{grid-template-columns:minmax(0,60fr) minmax(0,40fr)}
.ctc-page .ctc-aphead,.ctc-page .ctc-audhead,.ctc-page .ctc-reshead{grid-template-columns:minmax(0,58fr) minmax(0,42fr);gap:40px}
.ctc-page .ctc-aphead .ctc-img,.ctc-page .ctc-audhead .ctc-img,.ctc-page .ctc-reshead .ctc-img{aspect-ratio:16/9}
.ctc-page .ctc-chrow{grid-template-columns:minmax(0,40fr) minmax(0,60fr);gap:40px}
.ctc-page .ctc-chrow .ctc-img{aspect-ratio:16/10}
.ctc-page .ctc-loc{grid-template-columns:minmax(0,58fr) minmax(0,42fr);gap:40px}
.ctc-page .ctc-fmts{grid-template-columns:minmax(0,1.2fr) minmax(0,1fr) minmax(0,1fr);align-items:stretch}
.ctc-page .ctc-fmts>.ctc-img{grid-column:auto;aspect-ratio:auto;height:100%;min-height:100%}
.ctc-page .ctc-cta__copy{max-width:calc(50% - 32px)}
.ctc-page .ctc-enq{grid-template-columns:minmax(0,1.55fr) minmax(0,1fr);align-items:stretch}
.ctc-page .ctc-contact{contain:size}
}
@container ctc (min-width:1000px){
.ctc-page .ctc-stack{display:block}
.ctc-page .ctc-mods{grid-template-columns:repeat(5,minmax(0,1fr))}
.ctc-page .ctc-g4,.ctc-page .ctc-prices{grid-template-columns:repeat(4,minmax(0,1fr))}
.ctc-page .ctc-g5{grid-template-columns:repeat(5,minmax(0,1fr))}
.ctc-page .ctc-g5>*,.ctc-page .ctc-g5>:nth-child(-n+3){grid-column:auto}
.ctc-page .ctc-chev{grid-template-columns:repeat(5,minmax(0,1fr));gap:8px}
.ctc-page .ctc-chev li{flex-direction:column;align-items:flex-start;gap:10px;padding:22px 34px 22px 32px;clip-path:polygon(0 0,calc(100% - 22px) 0,100% 50%,calc(100% - 22px) 100%,0 100%,22px 50%)}
.ctc-page .ctc-chev li:first-child{padding-left:22px;border-radius:14px 0 0 14px;clip-path:polygon(0 0,calc(100% - 22px) 0,100% 50%,calc(100% - 22px) 100%,0 100%)}
.ctc-page .ctc-proc{grid-template-columns:repeat(5,minmax(0,1fr));gap:20px 40px;max-width:none}
.ctc-page .ctc-proc .ctc-pc{align-items:center;text-align:center;padding-top:62px}
.ctc-page .ctc-proc .ctc-num{right:auto;left:50%;top:14px;transform:translateX(-50%)}
.ctc-page .ctc-proc__arr{left:100%;top:50%;width:40px;transform:translateY(-50%)}
}
@container ctc (min-width:1100px){
.ctc-page .ctc-pairs{grid-template-columns:repeat(3,minmax(0,1fr))}
.ctc-page .ctc-g6{grid-template-columns:repeat(6,minmax(0,1fr));gap:12px}
.ctc-page .ctc-g6 .ctc-pc{padding:22px 16px}
.ctc-page .ctc-regs{grid-template-columns:repeat(5,minmax(0,1fr))}
.ctc-page .ctc-reg,.ctc-page .ctc-reg:nth-child(n+4){grid-column:auto}
.ctc-page .ctc-outc{grid-template-columns:repeat(6,minmax(0,1fr));gap:12px}
.ctc-page .ctc-outc .ctc-pc{padding:22px 14px}
}
@container ctc (min-width:1250px){
.ctc-page .ctc-facts ul{grid-template-columns:repeat(4,auto);justify-content:space-between}
.ctc-page .ctc-fact b,.ctc-page .ctc-fact span{white-space:nowrap}
.ctc-page .ctc-fact+.ctc-fact{padding-left:28px;border-left:1px solid #C9DEDB}
}
/* ---- phones */
.ctc-page .ctc-lowhide{display:block}
@media (max-width:767px){.ctc-page .ctc-lowhide{display:none!important}}
@container ctc (max-width:767px){
.ctc-page .ctc-section{--pad:40px}.ctc-page .ctc-wrap{--gut:20px}
.ctc-page .ctc-s-hero{padding-bottom:0}
.ctc-page .ctc-s-cta .ctc-wrap{padding-top:44px;padding-bottom:32px}
.ctc-page .ctc-fcard{padding:22px 16px}
.ctc-page .ctc-contact{padding:6px 18px}
}
@container ctc (max-width:559px){
.ctc-page .ctc-btns .ctc-btn{width:100%}
.ctc-page .ctc-band .ctc-btns{flex:1 1 100%}
.ctc-page .ctc-rowh,.ctc-page .ctc-row{grid-template-columns:104px minmax(0,1fr)}
.ctc-page .ctc-rowh>*,.ctc-page .ctc-row>*{padding:0 10px}
.ctc-page .ctc-row time{font-size:13.5px}
.ctc-page .ctc-faq__a{padding-left:20px}
.ctc-page .ctc-day__h h3{font-size:24px!important}
}
@media (prefers-reduced-motion:reduce){.ctc-page .ctc-hover,.ctc-page .ctc-btn{transition:none}.ctc-page .ctc-btn:hover{transform:none}}
""".replace("@@FADE", FADE)

# ---------------------------------------------------------------- 1 hero
hc = c["hero"]
CHIPS = list(zip(hc["chips"], ["bulb", "chat", "users", "trend", "laptop"], ["c-g", "c-b", "c-gr", "c-p", "c-r"]))
H.append(f'''<section id="ctc-hero" class="ctc-section ctc-s-hero ctc-cream"><div class="ctc-wrap"><div class="ctc-hero__grid"><div class="ctc-hero__copy">
<p class="ctc-eyebrow">Corporate Training Course</p><h1>{E(TITLE)}</h1>
<p class="ctc-hero__sub">{E(hc["subtitle"])}</p><p class="ctc-hero__lead">{E(hc["description"])}</p>
<div class="ctc-btns">{btn("#ctc-enquire", "Enquire About This Course")}{btn(HUB, "Explore Corporate Courses", "out")}</div>{hand(1)}</div>
<div class="ctc-hero__photo">{photo("IMG-01", hero=True, pos="55% 35%")}<ul class="ctc-chips" aria-label="Skills this course builds">{"".join(f'<li class="ctc-chip {k}">{gi(n)}{E(t)}</li>' for t, n, k in CHIPS)}</ul></div></div></div>
<div class="ctc-facts"><ul class="ctc-wrap">{"".join(f'<li class="ctc-fact">{gi(n)}<div><b>{E(t)}</b><span>{E(l)}</span></div></li>' for (t, l), n in zip(L["hero_facts"], ["cal", "users", "target", "pin"]))}</ul></div>
</section>''')

# ---------------------------------------------------------------- 2 glance: H2 left (+ stacked label), paragraphs right, 3 tiles
g = c["glance"]
TILES = [("target", "Focus", g["facts"]["focus"]), ("users", "Designed for", g["facts"]["designed_for"]), ("chart", "Outcomes", g["facts"]["outcomes"])]
sec("glance", "cream", f'''<div class="ctc-glx"><div class="ctc-head"><p class="ctc-eyebrow">{E(g["label"])}</p><h2 class="ctc-h2">{E(R(g["heading"]))}</h2>{stack(2)}</div>
<div>{paras([g["intro"], g["answer"]])}</div></div>
<div class="ctc-grid ctc-g3">{"".join(f'<div class="ctc-tile ctc-hover {k}"><div class="ctc-tile__top">{gi(n)}</div><h3 class="ctc-sf">{t}</h3><p>{E(x)}</p></div>' for (n, t, x), k in zip(TILES, ["c-r", "c-p", "c-gr"]))}</div>''')

# ---------------------------------------------------------------- 3 why (no named national goal, user A4)
w = c["why"]
assert not any(p["national_goal"] for p in w["points"])
sec("why", "sea", f'''{head("Why it matters in " + COUNTRY, w["heading"], w["intro"])}
<div class="ctc-grid ctc-g4">{"".join(pc(p["icon"], p["title"], p["line"], i) for i, p in enumerate(w["points"]))}</div>''')

# ---------------------------------------------------------------- 4 challenges: From → To pairs, the capability as a chip
ch = c["challenges"]
CH_ICONS = [("swap", "trend"), ("chat", "chat"), ("users", "users"), ("search", "tickc"), ("bulb", "spark"), ("laptop", "laptop")]
CH_COLS = [("c-g", "c-b"), ("c-r", "c-gr"), ("c-p", "c-b"), ("c-r", "c-gr"), ("c-g", "c-p"), ("c-p", "c-tl")]
def pair(i):
    (fi, ti), (fc, tc) = CH_ICONS[i], CH_COLS[i]
    return (f'<div class="ctc-pair ctc-hover"><div class="ctc-ft {fc}">{gi(fi)}<small>From</small><b>{E(ch["challenges"][i])}</b></div>'
            f'<div class="ctc-ft__arr" aria-hidden="true"><span>{I("arrow")}</span></div>'
            f'<div class="ctc-ft {tc}">{gi(ti)}<small>To</small><b>{E(ch["outcomes"][i])}</b><em>{E(ch["skills"][i])}</em></div></div>')
sec("challenges", "cream", f'''{head(ch["label"], ch["heading"], ch["intro"], hand(4))}
<div class="ctc-pairs">{"".join(pair(i) for i in range(6))}</div>''')

# ---------------------------------------------------------------- 5 outcomes
o = c["outcomes"]
sec("outcomes", "white", f'''{head("What participants will be better able to do", o["heading"], o["intro"])}
<div class="ctc-grid ctc-g3 ctc-outc ctc-ctr">{"".join(pc(x["icon"], x["title"], x["line"], i) for i, x in enumerate(o["items"]))}</div>
<div class="ctc-banner">{gi("chart")}<p>{E(o["banner"])}</p></div>''')

# ---------------------------------------------------------------- 6 apply: photo in the header row, the 3-column table
a = c["apply"]
cols = a["columns"]
def trow(i, x):
    return (f'<div class="ctc-tr c-{CARDS[i % 6]}" role="row"><div class="ctc-td ctc-td--s" role="cell">{gi(x["icon"])}<span>{E(x["label"])}</span></div>'
            f'<div class="ctc-td" role="cell"><div><small>{E(cols[1])}</small>{E(x["help"])}</div></div>'
            f'<div class="ctc-td" role="cell"><div><small>{E(cols[2])}</small>{E(x["result"])}</div></div></div>')
sec("apply", "cream", f'''<div class="ctc-aphead">{head("Where these skills make a difference", a["heading"], a["intro"])}{photo("IMG-02", pos="50% 40%")}</div>
<div class="ctc-tbl" role="table" aria-label="{E(a["heading"])}"><div class="ctc-tr ctc-tr--h" role="row">{"".join(f'<div role="columnheader">{E(t)}</div>' for t in cols)}</div>{"".join(trow(i, x) for i, x in enumerate(a["areas"]))}</div>''')

# ---------------------------------------------------------------- 7 framework: chevron cards
fw = c["framework"]
sec("framework", "sea", f'''{head(fw["label"], fw["heading"], fw["intro"], hand(7))}
<ol class="ctc-chev">{"".join(f'<li class="{col(i)}">{gi(n)}<div><h3>{E(b["name"])}</h3><p>{E(b["line"])}</p></div></li>' for i, (b, n) in enumerate(zip(fw["blocks"], ["sprout", "users", "laptop", "puzzle", "trend"])))}</ol>''')

# ---------------------------------------------------------------- 8 curriculum: 10 modules = the agenda's sessions
cu = c["curriculum"]
MODS = cu["modules"]
assert len(MODS) == 10 and len(cu["lines"]) == 10
MOD_ICONS = ["sprout", "chat", "users", "bulb", "laptop", "swap", "spark", "globe", "heart", "clock"]
MOD_COL = ["r", "b", "gr", "g", "p", "tl", "r", "b", "gr", "g"]
sec("curriculum", "cream", f'''{head("Course curriculum", cu["heading"], cu["intro"], stack(8))}
<div class="ctc-tray"><ol class="ctc-mods">{"".join(f'<li class="ctc-module ctc-hover c-{MOD_COL[i]}" data-module="{E(m)}">{ri(MOD_ICONS[i])}<small>{i + 1:02d}</small><h3>{E(m)}</h3><p>{E(cu["lines"][i])}</p></li>' for i, m in enumerate(MODS))}</ol></div>
{band("cal", cu["band"]["heading"], cu["band"]["line"], btn("#ctc-agenda", "View detailed agenda"))}''')

# ---------------------------------------------------------------- 9 scenarios: 2×2 cards left, photo right
sc = c["scenarios"]
sec("scenarios", "white", f'''{head("Real workplace scenarios", sc["heading"], sc["intro"])}
<div class="ctc-split ctc-split--r">{photo("IMG-03", pos="50% 35%")}<div class="ctc-grid ctc-g2">{"".join(f'<div class="ctc-pc ctc-scen ctc-hover {col(i)}">{gi(n)}<h3>{E(x["title"])}</h3><p>{E(x["line"])}</p><em>{E(x["skill"])}</em></div>' for i, (x, n) in enumerate(zip(sc["cards"], ["users", "chat", "laptop", "puzzle"])))}</div></div>''')

# ---------------------------------------------------------------- 10 why choose: photo + intro row, 6 reason cards
cho = L["choose"]
sec("choose", "cream", f'''{head(cho["label"], cho["heading"], None, hand(10))}
<div class="ctc-chrow">{photo("IMG-04", pos="50% 45%")}<div>{paras(cho["intro"])}</div></div>
<div class="ctc-grid ctc-g6 ctc-ctr">{"".join(pc(n, t, l, i) for i, ((t, l), n) in enumerate(zip(cho["reasons"], ["pin", "gear", "chart", "star", "sliders", "handshake"])))}</div>''')

# ---------------------------------------------------------------- 11 audience: photo top right, two tinted panels, band
au = L["audience"]
def panel(k, icon, title, items, icons):
    return (f'<div class="ctc-panel {k}"><div class="ctc-panel__h">{ri(icon)}<h3 class="ctc-sf">{E(title)}</h3></div><ul>'
            + "".join(f'<li class="{col(j)}">{gi(n)}{E(t)}</li>' for j, (t, n) in enumerate(zip(items, icons))) + "</ul></div>")
sec("audience", "sea", f'''<div class="ctc-audhead">{head(au["label"], au["heading"], au["intro"], stack(11))}{photo("IMG-05", pos="50% 30%")}</div>
<div class="ctc-panels">{panel("c-gr", "tick", "Ideal for", au["ideal_for"], ["person", "sprout", "users", "network", "cap"])}{panel("c-r", "target", "You may also consider this course if you want to", c["audience"]["goals"], ["swap", "share", "layers", "laptop", "heart"])}</div>
{band("chat", au["band"]["heading"], au["band"]["line"], btn("#ctc-enquire", au["band"]["help"]))}''')

# ---------------------------------------------------------------- 12 prerequisites (Language card left out, A7)
pr = L["prereq"]
sec("prereq", "cream", f'''{head(pr["label"], pr["heading"], pr["intro"])}
<div class="ctc-grid ctc-g3">{"".join(pc(n, t, l, i) for i, ((t, l), n) in enumerate(zip(pr["points"], ["doc", "person", "bulb"])))}</div>''')

# ---------------------------------------------------------------- 13 assessment: photo left, 4 numbered cards
s_ = L["assess"]
sec("assess", "white", f'''{head(s_["label"], s_["heading"], s_["intro"], hand(13))}
<div class="ctc-split">{photo("IMG-06", pos="45% 35%")}<ol class="ctc-grid ctc-g2">{"".join(f'<li class="ctc-pc ctc-hover {col(i)}"><span class="ctc-num">{i + 1:02d}</span><h3>{E(t)}</h3><p>{E(l)}</p></li>' for i, (t, l) in enumerate(s_["steps"]))}</ol></div>''')

# ---------------------------------------------------------------- 14 adapting for Taiwan: photo left, 2×2 cards
lo = L["local"]
sec("local", "cream", f'''{head(lo["label"], lo["heading"], lo["intro"])}
<div class="ctc-split">{photo("IMG-07", pos="50% 45%")}<div class="ctc-grid ctc-g2">{"".join(pc(n, t, l, i + 1) for i, ((t, l), n) in enumerate(zip(lo["points"], ["building", "handshake", "doc", "flag"])))}</div></div>''')

# ---------------------------------------------------------------- 15 customisation: one column card, 6 rows in 2 columns; banner → Customized page (U18)
cs = L["custom"]
sec("custom", "sea", f'''{head(cs["label"], cs["heading"], cs["intro"])}
<div class="ctc-colc c-g"><div class="ctc-colc__h">{ri("gear")}<div><h3 class="ctc-sf">Customisation options</h3></div></div>
<ul class="ctc-rows ctc-rows--2">{"".join(f'<li>{gi(n)}<div><h3>{E(t)}</h3><p>{E(l)}</p></div></li>' for (t, l), n in zip(cs["options"], ["target", "building", "users", "monitor", "layers", "headset"]))}</ul></div>
{band("sliders", cs["banner"]["heading"], cs["banner"]["line"], btn(CUSTOMIZED, cs["banner"]["button"]))}''')

# ---------------------------------------------------------------- 16 formats: delivery formats · facilitator matching · photo
fm = L["formats"]
(f1, f2, f3, f4) = fm["formats"]
sec("formats", "cream", f'''{head(fm["label"], fm["heading"], fm["intro"], hand(16))}
<div class="ctc-fmts"><div class="ctc-colc c-t"><div class="ctc-colc__h">{ri("laptop")}<div><h3 class="ctc-sf">Delivery formats</h3></div></div>
<ul class="ctc-rows">{"".join(f'<li>{gi(n)}<div><h3>{E(t)}</h3><p>{E(l)}</p></div></li>' for (t, l), n in zip((f1, f2, f3), ["building", "monitor", "pin"]))}</ul></div>
<div class="ctc-colc c-p"><div class="ctc-colc__h">{ri("users")}<div><h3 class="ctc-sf">{E(f4[0])}</h3></div></div><div class="ctc-match">{gi("target")}<p>{E(f4[1])}</p></div></div>
{photo("IMG-08", pos="50% 40%")}</div>''')

# ---------------------------------------------------------------- 17 how participants learn: 5 cards in a row
le = L["learn"]
sec("learn", "white", f'''{head(le["label"], le["heading"], le["intro"])}
<ol class="ctc-grid ctc-g5">{"".join(pc(n, t, l, i, "li") for i, ((t, l), n) in enumerate(zip(le["steps"], ["book", "eye", "play", "puzzle", "mirror"])))}</ol>''')

# ---------------------------------------------------------------- 18 agenda: sessions = the 10 modules, fixed breaks
ag = c["agenda"]
BREAKS = [("Morning break", "10:30", "10:45"), ("Lunch break", "12:15", "13:15"), ("Afternoon break", "14:45", "15:00")]
def mins(t): return int(t[:2]) * 60 + int(t[3:])
def module_of(name):
    for k, m in enumerate(MODS):
        if name.lower().startswith(m.lower()):
            return k, m
    return None, None
def rows(d):
    out = []
    for x in d["sessions"]:
        k, m = module_of(x["name"])
        tag = f'<small>Module {k + 1:02d}</small>' if m else ""
        out.append((mins(x["start"]), f'<div class="ctc-row" data-session="{E(m or x["name"])}"><time>{x["start"]} – {x["end"]}</time><div>{tag}{E(x["name"])}</div></div>'))
    for n, s0, s1 in BREAKS:
        out.append((mins(s0), f'<div class="ctc-row ctc-row--brk{" ctc-row--lunch" if "Lunch" in n else ""}" data-break="{n}"><time>{s0} – {s1}</time><div>{n}</div></div>'))
    return "".join(r for _, r in sorted(out))
def day(n, d, k):
    return (f'<div class="ctc-day {k}"><div class="ctc-day__h">{gi("cal")}<div><h3 class="ctc-sf">Day {n}</h3><p>{E(d["title"])}</p></div></div>'
            f'<div class="ctc-rowh"><span>Time</span><span>Session</span></div><div class="ctc-rows2">{rows(d)}</div></div>')
_found = [module_of(x["name"])[1] for dk in ("day1", "day2") for x in ag[dk]["sessions"]]
assert [m for m in _found if m] == MODS, "every module is one agenda session, in order"
sec("agenda", "cream", f'''{head("Two-day course agenda", ag["heading"], ag["intro"])}
<div class="ctc-days">{day(1, ag["day1"], "c-t")}{day(2, ag["day2"], "c-b")}</div>
<div class="ctc-bar">{gi("users")}<p>{E(ag["foot"])}</p></div>''')

# ---------------------------------------------------------------- 19 resources: photo in the header row, 5 cards, red notice
rs = L["resources"]
sec("resources", "sea", f'''<div class="ctc-reshead">{head(rs["label"], rs["heading"], rs["intro"], hand(19))}{photo("IMG-09", pos="50% 45%")}</div>
<ul class="ctc-grid ctc-g5">{"".join(pc(n, t, l, i, "li") for i, ((t, l), n) in enumerate(zip(rs["items"], ["book", "clipboard", "laptop", "doc", "cert"])))}</ul>
<div class="ctc-notice">{gi("alert")}<p>{E(rs["notice"])}</p></div>''')

# ---------------------------------------------------------------- 20 pricing (DOMAIN.md: USD, never invented)
p = L["pricing"]
PR_COL = ["c-t", "c-b", "c-g", "c-p"]
sec("pricing", "peach", f'''{head(p["label"], p["heading"], p["intro"], stack(20))}
<div class="ctc-prices">{"".join(f'<div class="ctc-price ctc-hover {k}">{ri(n_)}<h3 class="ctc-sf">{E(n)}</h3><p>{E(l)}</p><b>USD {v}</b><span>{E(u)}</span>{btn("#ctc-enquire", p["band"]["button"])}</div>' for (n, u, l), v, n_, k in zip(p["formats"], PRICES, ["cup", "clock", "cal", "layers"], PR_COL))}</div>
<div class="ctc-disc">{gi("tag")}<b>{E(p["discounts"].split(". ")[0])}.</b><span>{E(p["discounts"].split(". ", 1)[1])}</span></div>''')

# ---------------------------------------------------------------- 21 evidence: photo left, 4 proof cards
ev = L["evidence"]
sec("evidence", "cream", f'''{head(ev["label"], ev["heading"], ev["intro"])}
<div class="ctc-split">{photo("IMG-10", pos="50% 45%")}<div class="ctc-grid ctc-g2">{"".join(pc(n, t, l, i + 2) for i, ((t, l), n) in enumerate(zip(ev["points"], ["star", "gear", "chart", "handshake"])))}</div></div>''')

# ---------------------------------------------------------------- 22 reviews: real, word for word; logo (one equal box) + company, no course, no date
LOGOS = {"KJ FEM Pte. Ltd.": (150, 150), "Singapore University of Social Sciences": (297, 166), "Pulau Sambu Singapore Pte Ltd": (200, 62)}
def review(r):
    w_, h_ = LOGOS[r["company"]]
    return (f'<figure class="ctc-review ctc-hover c-tl">{I("quote")}<blockquote>“{E(r["quote"])}”</blockquote><figcaption>'
            f'<span class="ctc-logo"><img src="{r["logo"]}" alt="{E(r["company"])} logo" width="{w_}" height="{h_}" loading="lazy" decoding="async"></span>'
            f'<cite>{E(r["company"])}</cite></figcaption></figure>')
assert len(c["reviews"]["items"]) == 3
sec("reviews", "white", f'''{head("In their own words", "Real feedback. Real impact.", None, hand(22))}
<div class="ctc-tray"><div class="ctc-revs">{"".join(review(r) for r in c["reviews"]["items"])}</div></div>
<p class="ctc-revnote">Written feedback from people who have attended Knowles Training Institute courses, published word for word on our {kb.ext(REVIEWS, "reviews page")}.</p>''')

# ---------------------------------------------------------------- 23 faq (3 course + 7 fixed, the live words)
fq = [(x["q"], x["a"]) for x in c["faq"]["course_answers"]] + [tuple(x) for x in L["faq_fixed"]]
assert len(fq) == 10
def faq(n, q, an):
    return (f'<details class="ctc-faq" name="ctc-faq"><summary><b>{n}</b><span>{E(q)}</span>{I("down")}</summary>'
            f'<div class="ctc-faq__a"><p>{MAILTO(E(an))}</p></div></details>')
def MAILTO(s):   # the address as a link (so "contact@knowlesti.sg." never reads as one address with its full stop)
    return s.replace("contact@knowlesti.sg", '<a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a>')
sec("faq", "cream", f'''{head("Frequently asked questions", c["faq"]["heading"], c["faq"]["intro"], stack(23))}
<div class="ctc-faqs"><div class="ctc-faqcol">{"".join(faq(i + 1, *fq[i]) for i in range(5))}</div><div class="ctc-faqcol">{"".join(faq(i + 1, *fq[i]) for i in range(5, 10))}</div></div>''')

# ---------------------------------------------------------------- 24 top 6 courses (6 popular course pages, A5)
co = c["courses"]
def course(i, x):
    k = col(i)
    return (f'<a class="ctc-crs ctc-hover {k}" href="{x["url"]}" target="_blank" rel="noopener">'
            f'<div class="ctc-crs__top"><small>Training course</small>{I(x["icon"])}</div>'
            f'<div class="ctc-crs__b"><span class="ctc-crs__ic">{I(x["icon"])}</span><h3>{E(x["title"])}</h3><p>{E(x["line"])}</p>'
            f'<span class="ctc-crs__go">View course{I("arrow")}</span></div></a>')
assert len(co["cards"]) == 6
sec("courses", "sea", f'''{head(co["label"], co["heading"], co["intro"])}
<div class="ctc-grid ctc-g6x ctc-g3">{"".join(course(i, x) for i, x in enumerate(co["cards"]))}</div>
{band("book", "Looking for something else?", f"Browse the full list of corporate training courses in {COUNTRY}.", btn(HUB, "Browse all courses"))}''')

# ---------------------------------------------------------------- 25 locations: region cards left, the country's one map right
lc = L["locations"]
assert [r for r, _ in lc["regions"]] == [r for r, _ in M.regions], "the live regions = the map's regions"
REG_COL = ["c-" + k for k in ROT]
sec("locations", "cream", f'''<div class="ctc-loc"><div>{head(lc["label"], lc["heading"], lc["intro"], hand(25))}
<div class="ctc-regs">{"".join(f'<div class="ctc-reg {REG_COL[i]}">{gi("pin")}<h3>{E(r)}</h3><p>{"<br>".join(E(x) for x in cs_)}</p></div>' for i, (r, cs_) in enumerate(lc["regions"]))}</div>
<div class="ctc-sites"><h3>{E(lc["side"]["heading"])}</h3><ul>{"".join(f"<li>{I('tick')}<span>{E(t)}</span></li>" for t in lc["side"]["ticks"])}</ul></div></div>
<div class="ctc-map">{M.svg()}</div></div>''')

# ---------------------------------------------------------------- 26 cta: deep teal, IMG-11 fading in, numbered strip (U33)
ct, lct = c["cta"], L["cta"]
H.append(f'''<section id="ctc-cta" class="ctc-section ctc-s-cta">{photo("IMG-11", "ctc-cta__bg", pos="50% 40%")}<div class="ctc-wrap"><div class="ctc-cta__copy">
<p class="ctc-eyebrow">{E(lct["label"])}</p><h2 class="ctc-h2">{E(ct["heading"])}</h2><p class="ctc-intro">{E(ct["intro"])}</p>
<div class="ctc-btns">{btn("#ctc-enquire", lct["buttons"][0])}{btn(HUB, lct["buttons"][1], "ghost")}</div></div></div>
<div class="ctc-pts"><ol class="ctc-wrap">{"".join(f'<li class="ctc-pt"><i>{i + 1:02d}</i><div><b>{E(t)}</b><span>{E(l)}</span></div></li>' for i, (t, l) in enumerate(lct["points"]))}</ol></div></section>''')

# ---------------------------------------------------------------- 27 process: 5 numbered cards, › between
po = L["process"]
sec("process", "white", f'''{head(po["label"], po["heading"], po["intro"], stack(27))}
<ol class="ctc-proc">{"".join(f'<li>' + f'<div class="ctc-pc ctc-hover {col(i)}"><span class="ctc-num">{i + 1:02d}</span>{gi(n)}<h3>{E(t)}</h3><p>{E(l)}</p></div>' + (f'<span class="ctc-proc__arr" aria-hidden="true">{I("chev")}</span>' if i < 4 else "") + "</li>" for i, ((t, l), n) in enumerate(zip(po["steps"], ["mail", "chat", "clipboard", "users", "trend"])))}</ol>''')

# ---------------------------------------------------------------- 28 enquire: our Forminator form + the live contact panel
en = L["enquire"]
CT_ICONS = {"Office": "building", "Phone": "phone", "Email": "mail", "Business hours": "clock"}
def contact(t, v):
    if t == "Phone":
        v = f'<a href="tel:{v.replace(" ", "")}">{E(v)}</a>'
    elif t == "Email":
        v = '<a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a>' + E(v[len("contact@knowlesti.sg"):])
    else:
        v = E(v)
    return f'<li>{gi(CT_ICONS[t])}<div><h3>{E(t)}</h3><p>{v}</p></div></li>'
sec("enquire", "cream", f'''{head(en["label"], en["heading"], en["intro"], hand(28))}
<div class="ctc-enq"><div class="ctc-fcard"><p class="ctc-eyebrow">Enquiry form</p><h3 class="ctc-sf">Tell us your training requirements.</h3><p>We reply within one working day.</p>
<div class="ctc-form">[forminator_form id="{FORM_ID}"]</div>
<p class="ctc-priv">We use your details only to respond to this enquiry. See our {kb.ext(SITE + "/privacy-policy/", "privacy policy")}.</p></div>
<ul class="ctc-contact">{"".join(contact(t, v) for t, v in en["contact"])}</ul></div>''')

# ---------------------------------------------------------------- footer (shared/rules/footer.md): hub tabs (DOMAIN.md)
CATS = [("Leadership Training", HUB + S.tab("Leadership & Management")), ("Communication Skills", HUB + S.tab("Communication Skills")),
        ("Customer Service", HUB + S.tab("Customer Service")), ("Soft Skills", HUB + S.tab("Career Skills")),
        ("Problem Solving", HUB + S.tab("Problem Solving & Decision Making")), ("Teamwork and Collaboration", HUB + S.tab("Teamwork and Collaboration")),
        ("Personal Development", HUB + S.tab("Personal Development")), ("Conflict Resolution", HUB + S.tab("Conflict Resolution and Mediation"))]
H.append(ks.site_footer(X, S, CATS, customized=CUSTOMIZED))   # the Customized page is published (DOMAIN.md → URLs)

_at = [i for i, x in enumerate(H) if "ctc-hand" in x]   # U21: 2 or 3 sections without a handwritten line between two that have one
assert all(b - a in (3, 4) for a, b in zip(_at, _at[1:])), f"handwritten lines in sections {[i + 1 for i in _at]}"
assert [i + 1 for i in _at] == [int(k) for k in c["hand"]], [i + 1 for i in _at]
_st = [i + 1 for i, x in enumerate(H) if "ctc-stack" in x]
assert _st == [int(k) for k in c["side_labels"]] and not set(_st) & set(i + 1 for i in _at), _st
H = [re.sub(r">[^<]*", lambda m: m.group(0).replace("'", "’"), x) for x in H]   # typographic apostrophes in text only
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Caveat:wght@500&family=Inter:wght@400;500;600;700&family=Source+Serif+4:opsz,wght@8..60,600;8..60,700&display=swap" rel="stylesheet">\n')
CSS = (ks.base_css(X, D["VARS"], ROT, ("Inter", "Source Serif 4")) + CSS
       + ks.map_css(X, ROT, style=M.page.get("style")) + ks.footer_css(X, "var(--t)"))
n = ks.write_page(OUT, X, re.sub(r"\n+", "\n", CSS), H, ks.base_js(X), FONTS)
print(f"{OUT}: {n} bytes")
