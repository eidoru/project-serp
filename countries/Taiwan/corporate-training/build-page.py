#!/usr/bin/env python3
"""Course page builder for taiwan.knowlesti.com (Corporate Training Courses). Special run (user, 2026-12-01).

Usage:  python3 -I countries/Taiwan/corporate-training/build-page.py [out.html]
        (default out: shared/tools/.bridge/out/taiwan-corporate-training.html, the first paste only)

Special run: the live page 82163 keeps its words, facts, photos and map; this builder gives them the mock-ups' look and
is saved to a NEW DRAFT test page (DOMAIN.md → Test draft page), never to 82163.
Words: the *Course facts* JSON block of section-map.md, with `live_words` in place of fixed-content.json (user,
2026-12-01: "Live page words") · prices, form and URLs from DOMAIN.md · the country's one map (countries/Taiwan/map/).
Look (Tweaks 1, user 2026-12-01): the mock-ups' layouts in the live page's look and feel (white and pale-mint bands, deep
green, rust buttons, bordered cards with solid icon tiles), Merriweather headings (measured against the mock-ups, U31)
over Inter, no handwritten lines; DESIGN.md holds the values. Base CSS, theme fixes, footer and script: shared/tools/kti_starter.py. Techniques (never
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
# IMG-12: the live page's own §28 photo, back on the contact card (user, Tweaks 2: "Consider adding an image on the contact us card, refer to live web")
PHOTOS["IMG-12"] = ("2026/11/region-taichung.webp", 82703, 1344, 896, "The National Taichung Theater and green parkland in Taichung on a bright day")

# ---------------------------------------------------------------- helpers
E = ks.esc
CARDS = D["CARDS"]                   # r · b · gr · p · g · tl: cards and icons
ROT = D["ROT"]                       # t · gr · r · p · g: map regions (Northern · Central · Southern · Eastern · Islands)
def R(s): return s.replace("[Country]", COUNTRY).replace("[Course]", c["course"])
def col(i): return "c-" + CARDS[i % len(CARDS)]
def stack(n):
    return '<p class="ctc-stack" aria-hidden="true">' + "".join(f"<span>{E(x)}</span>" for x in c["side_labels"][str(n)]) + "<i></i></p>"
def paras(intro):
    return "".join(f'<p class="ctc-intro">{E(t)}</p>' for t in ([intro] if isinstance(intro, str) else intro) if t)
def head(label, h2, intro=None, note="", cls=""):
    s = f'<p class="ctc-eyebrow">{E(label)}</p><h2 class="ctc-h2">{E(h2)}</h2>' + (paras(intro) if intro else "")
    return f'<div class="ctc-top {cls}"><div class="ctc-head">{s}</div>{note}</div>'
def ti(name): return f'<span class="ctc-ti">{I(name)}</span>'                 # solid icon tile (the live page's cards)
def ri(name): return f'<span class="ctc-ri">{I(name)}</span>'                 # solid round icon (modules, panel headers)
def btn(href, text, kind=""):
    cls = "ctc-btn" + (f" ctc-btn--{kind}" if kind else "")
    return f'<a class="{cls}" href="{href}">{E(text)}</a>' if href.startswith("#") else kb.ext(href, E(text), cls)
def band(icon, h, line, buttons):
    return (f'<div class="ctc-band">{ri(icon)}<div class="ctc-band__t"><h3>{E(h)}</h3>' + (f'<p>{E(line)}</p>' if line else "")
            + f'</div><div class="ctc-btns">{buttons}</div></div>')
def card(icon, title, line, i, tag="div", cls="", top=""):
    """The one card: white on pale-mint sections, tinted on white ones (U29); a solid icon tile, title, line."""
    return f'<{tag} class="ctc-card ctc-hover {col(i)} {cls}">{top}{ti(icon)}<h3>{E(title)}</h3><p>{E(line)}</p></{tag}>'
def photo(slot, cls="", hero=False, pos="center"):
    s = ks.img(X, UP, slot, PHOTOS[slot], None, hero, pos)
    return s.replace(f'class="{X}-img {X}-lowhide', f'class="{X}-img {X}-lowhide {cls}') if cls else s
def split(slot, grid, side="l", pos="center"):
    """A photo beside a card grid: the grid's rows fill exactly the photo's height (U13)."""
    return f'<div class="ctc-split ctc-split--{side}">{photo(slot, pos=pos)}{grid}</div>'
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
def smoother(a=0, b=55, stops=14):
    """U27: a smootherstep fade, transparent at a% to solid at b% of the box's width, no kinks."""
    out = []
    for k in range(stops):
        t = k / (stops - 1)
        v = t ** 3 * (t * (t * 6 - 15) + 10)
        out.append(f"rgba(0,0,0,{v:.3f}) {a + (b - a) * t:.1f}%")
    return "linear-gradient(90deg," + ",".join(out) + ")"
HERO_URL = UP + PHOTOS["IMG-01"][0]

CSS = r"""
/* ---- page frame: the live page's feel (white and pale-mint bands, deep green, rust buttons, bordered white cards) */
#main:has(.ctc-page){padding:0!important}
.post-content:has(.ctc-page)>p:empty{display:none!important}
.ctc-page{--line:#E2E8F2;--sh:0 6px 18px rgba(15,51,85,.06);--ch:#993B22;container-name:ctc;background:#fff;color:var(--ink);letter-spacing:0}
.ctc-page svg{width:100%;height:100%}
.ctc-page svg .f{fill:currentColor;fill-opacity:.16}
.ctc-page p,.ctc-page li,.ctc-page cite,.ctc-page blockquote{font-family:var(--bf);letter-spacing:0}
.ctc-page .ctc-section{overflow:hidden;padding:var(--pad,64px) 0}
.ctc-page .ctc-wrap{position:relative;z-index:1;max-width:1240px;padding:0 var(--gut,40px)}
.ctc-page .ctc-white{background:#fff}
.ctc-page .ctc-mint{background:var(--sea)}
.ctc-page .c-r{--cc:var(--r);--ct:#FCECEA;--ck:#A82E1F;--cb:#D03A28;--cf:#fff}
.ctc-page .c-b{--cc:var(--b);--ct:#E8F0FB;--ck:#1D52A3;--cb:#2667C9;--cf:#fff}
.ctc-page .c-gr{--cc:var(--gr);--ct:#E6F3EC;--ck:#23704A;--cb:#23704A;--cf:#fff}
.ctc-page .c-p{--cc:var(--p);--ct:#F0EAF7;--ck:#56317F;--cb:#6B3FA0;--cf:#fff}
.ctc-page .c-g{--cc:var(--g);--ct:#FDF3E3;--ck:#86560A;--cb:var(--g);--cf:#fff}
.ctc-page .c-tl{--cc:var(--tl);--ct:#E3F2EE;--ck:#0B5E49;--cb:#0F7B5F;--cf:#fff}
.ctc-page .c-t{--cc:var(--t);--ct:#E3F1EE;--ck:#155E53;--cb:#1D7A6C;--cf:#fff}
/* ---- type: Merriweather 700 headings (measured against the mock-ups, U31), Inter body (the live page) */
.ctc-page h3{font-family:var(--bf)!important;font-size:17px!important;line-height:1.3!important;font-weight:700!important;letter-spacing:-.005em!important;color:var(--n)!important;margin:0!important}
.ctc-page h3.ctc-sf{font-family:var(--hf)!important;letter-spacing:-.01em!important}
/* ---- section header: label + hairline, H2, intro; a stacked side label at the right on 6 sections */
.ctc-page .ctc-top{display:flex;align-items:flex-start;justify-content:space-between;gap:16px 40px;margin-bottom:32px}
.ctc-page .ctc-head{flex:1 1 auto;min-width:0;max-width:860px}
.ctc-page .ctc-eyebrow{display:flex;align-items:center;gap:14px;font:600 12px/1.4 var(--bf)!important;letter-spacing:.2em!important;text-transform:uppercase;color:var(--t);margin:0}
.ctc-page .ctc-eyebrow::after{content:"";flex:none;width:36px;height:1px;background:currentColor;opacity:.6}
.ctc-page .ctc-h2{font-size:clamp(28px,3.2cqi,40px)!important;line-height:1.18!important;font-weight:700!important;letter-spacing:-.015em!important;color:var(--n)!important;margin:12px 0 0!important;text-wrap:balance}
.ctc-page .ctc-intro{font-size:17px;line-height:1.6;color:var(--ink);margin:12px 0 0;max-width:780px}
/* ---- shared parts */
.ctc-page .ctc-ti{flex:none;width:46px;height:46px;border-radius:12px;display:flex;align-items:center;justify-content:center;background:var(--cc,var(--t));color:var(--cf,#fff)}
.ctc-page .ctc-ti svg{width:24px;height:24px}
.ctc-page .ctc-ti svg .f,.ctc-page .ctc-ri svg .f{fill-opacity:.3}
.ctc-page .ctc-ri{flex:none;width:56px;height:56px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:var(--cc,var(--t));color:var(--cf,#fff)}
.ctc-page .ctc-ri svg{width:50%;height:50%}
.ctc-page .ctc-card{position:relative;display:flex;flex-direction:column;align-items:flex-start;gap:10px;min-width:0;padding:24px 22px 22px;border-radius:14px;background:#fff;border:1px solid var(--line);box-shadow:var(--sh)}
.ctc-page .ctc-white .ctc-card{background:var(--ct);border-color:color-mix(in srgb,var(--cc) 20%,transparent);box-shadow:none}
.ctc-page .ctc-card p{font-size:15px;line-height:1.5;color:var(--ink);margin:0}
.ctc-page .ctc-card .ctc-ti{margin-bottom:4px}
.ctc-page .ctc-ctr .ctc-card{align-items:center;text-align:center}
.ctc-page .ctc-k{position:absolute;right:18px;top:16px;font:700 13px/1 var(--bf);letter-spacing:.06em;color:var(--ck)}
.ctc-page .ctc-hover{transition:transform .35s cubic-bezier(.2,.7,.2,1),box-shadow .35s cubic-bezier(.2,.7,.2,1)}
.ctc-page .ctc-hover:hover{transform:translateY(-3px);box-shadow:0 18px 32px -18px color-mix(in srgb,var(--cc,#12403C) 60%,transparent)}
.ctc-page .ctc-grid{display:grid;grid-template-columns:minmax(0,1fr);gap:16px;margin:0}
.ctc-page .ctc-btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:50px;padding:10px 24px;border-radius:6px;border:1.5px solid var(--c);font:600 15.5px/1.2 var(--bf)!important;background:var(--c);color:#fff!important;text-align:center;white-space:nowrap;transition:background .2s,color .2s,border-color .2s,transform .2s}
.ctc-page .ctc-btn:hover{background:var(--ch);border-color:var(--ch);transform:translateY(-1px)}
.ctc-page .ctc-btn--out{background:#fff;border-color:var(--d);color:var(--d)!important}
.ctc-page .ctc-btn--out:hover{background:var(--d);border-color:var(--d);color:#fff!important}
.ctc-page .ctc-btn--ghost{background:transparent;border-color:rgba(255,255,255,.92)}
.ctc-page .ctc-btn--ghost:hover{background:#fff;border-color:#fff;color:var(--d)!important}
.ctc-page .ctc-btns{display:flex;flex-wrap:wrap;gap:12px}
/* card band (D8): deep green, white text, a white round icon, the rust button */
.ctc-page .ctc-band{display:flex;flex-wrap:wrap;align-items:center;gap:14px 22px;margin-top:24px;padding:20px 24px;background:var(--d);border-radius:14px;box-shadow:0 14px 30px -18px rgba(18,64,60,.55)}
.ctc-page .ctc-band .ctc-ri{background:#fff;color:var(--d)}
.ctc-page .ctc-band__t{flex:1 1 280px;min-width:0}
.ctc-page .ctc-band__t h3{font-size:19px!important;color:#fff!important}
.ctc-page .ctc-band__t p{font-size:15px;line-height:1.45;color:rgba(255,255,255,.88);margin:4px 0 0}
.ctc-page .ctc-img{position:relative;border-radius:14px;min-width:0;aspect-ratio:16/10;box-shadow:0 16px 34px -22px rgba(15,51,85,.45)}
.ctc-page .ctc-img picture{position:absolute;inset:0;display:block;border-radius:inherit;overflow:hidden}
.ctc-page .ctc-img img{display:block;max-width:none}
/* photo beside a card grid: the grid's rows fill exactly the photo's height (U13; Tweaks 1) */
.ctc-page .ctc-split{display:grid;grid-template-columns:minmax(0,1fr);gap:20px}
/* ---- 1 hero: the photo spans the hero's full height and fades into the page through a blur (Tweaks 1) */
.ctc-page .ctc-s-hero{padding:0;background:#fff}
.ctc-page .ctc-hero__main{position:relative}
.ctc-page .ctc-hero__copy{padding-top:36px;padding-bottom:32px}
.ctc-page .ctc-hero__inner{position:relative;z-index:2;max-width:640px}
.ctc-page .ctc-s-hero h1{font-size:clamp(34px,4.1cqi,52px)!important;line-height:1.12!important;font-weight:700!important;letter-spacing:-.02em!important;color:var(--n)!important;margin:16px 0 18px!important;text-wrap:balance}
.ctc-page .ctc-hero__sub{font:700 clamp(18px,1.8cqi,21px)/1.35 var(--hf)!important;color:var(--n);margin:0 0 10px!important}
.ctc-page .ctc-hero__lead{font-size:clamp(16.5px,1.6cqi,18px);line-height:1.6;color:var(--ink);margin:0 0 28px!important}
.ctc-page .ctc-hero__media{padding:0 var(--gut,40px) 40px}
.ctc-page .ctc-hero__media .ctc-img{aspect-ratio:16/9}
.ctc-page .ctc-hero__blur{display:none}
.ctc-page .ctc-facts{position:relative;z-index:2;background:var(--sea);border-top:1px solid #DCEBE8;border-bottom:1px solid #DCEBE8}
.ctc-page .ctc-fact{display:flex;flex-direction:column;gap:4px;padding:8px 0;min-width:0}
.ctc-page .ctc-fact .ctc-ti{width:26px;height:26px;border-radius:7px;background:var(--t)}
.ctc-page .ctc-fact .ctc-ti svg{width:16px;height:16px}

/* ---- 2 glance (Tweaks 1): text left, one fact sheet right */
/* ---- 3 why (Tweaks 1): heading left, 2×2 numbered cards right */
/* ---- 4 challenges (Tweaks 1): one table, challenge → capability → result */
/* ---- 5 outcomes */
/* ---- 6 apply: photo in the header row, a 3-column table */
.ctc-page .ctc-aphead,.ctc-page .ctc-audhead,.ctc-page .ctc-reshead{display:grid;grid-template-columns:minmax(0,1fr);gap:24px;margin-bottom:28px;align-items:center}
.ctc-page .ctc-aphead .ctc-top,.ctc-page .ctc-audhead .ctc-top,.ctc-page .ctc-reshead .ctc-top{margin:0}
/* ---- 7 framework, 27 process: step cards, › on its own rail in the gap (U26; Tweaks 1) */
/* ---- 8 curriculum */
.ctc-page .ctc-mods{display:grid;grid-template-columns:minmax(0,1fr);gap:14px}
.ctc-page .ctc-module .ctc-ri{width:52px;height:52px;margin-bottom:6px}
.ctc-page .ctc-module small{font:700 13.5px/1 var(--bf);color:var(--ck)}
/* ---- 9 scenarios */
.ctc-page .ctc-scen em{display:inline-flex;margin-top:auto;padding:5px 12px;border-radius:999px;background:#fff;font:600 13px/1.3 var(--bf);font-style:normal;color:var(--ck);border:1px solid color-mix(in srgb,var(--cc) 30%,transparent)}
/* ---- 11 audience */
.ctc-page .ctc-panels{display:grid;grid-template-columns:minmax(0,1fr);gap:16px}
.ctc-page .ctc-panel{min-width:0;padding:22px;border-radius:16px;background:var(--ct);border:1px solid color-mix(in srgb,var(--cc) 25%,transparent)}
.ctc-page .ctc-panel__h{display:flex;align-items:center;gap:14px;margin-bottom:16px}
.ctc-page .ctc-panel__h .ctc-ri{width:46px;height:46px}
.ctc-page .ctc-panel__h h3{font-size:20px!important}
.ctc-page .ctc-panel ul{display:grid;gap:8px}
.ctc-page .ctc-panel li{display:flex;align-items:center;gap:14px;padding:11px 14px;border-radius:12px;background:#fff;font:500 15.5px/1.35 var(--bf);color:var(--n)}
.ctc-page .ctc-panel li .ctc-ti{width:32px;height:32px;border-radius:9px}
.ctc-page .ctc-panel li .ctc-ti svg{width:17px;height:17px}
/* ---- 15 customisation: one column card */
.ctc-page .ctc-colc{display:flex;flex-direction:column;min-width:0;border-radius:16px;background:#fff;border:1px solid var(--line);box-shadow:var(--sh);overflow:hidden}
.ctc-page .ctc-colc__h{display:flex;align-items:center;gap:16px;padding:18px 22px;background:var(--ct)}
.ctc-page .ctc-colc__h h3{font-size:21px!important}
.ctc-page .ctc-rows{display:grid;grid-template-columns:minmax(0,1fr);padding:6px 22px 10px;column-gap:40px}
.ctc-page .ctc-rows li{display:flex;align-items:flex-start;gap:16px;padding:16px 0;border-top:1px solid var(--line)}
.ctc-page .ctc-rows li:first-child{border-top:0}
.ctc-page .ctc-rows .ctc-ti{width:38px;height:38px;border-radius:10px;background:var(--t);color:#fff}
.ctc-page .ctc-rows .ctc-ti svg{width:20px;height:20px}
.ctc-page .ctc-rows p{font-size:15px;line-height:1.45;color:var(--ink);margin:3px 0 0}
/* ---- 16 formats (Tweaks 1): photo left, four row cards right, filling its height */
.ctc-page .ctc-hcard{flex-direction:row;align-items:center;gap:18px;padding:18px 22px}
.ctc-page .ctc-hcard .ctc-ti{margin:0}
.ctc-page .ctc-hcard h3+p{margin-top:4px}
.ctc-page .ctc-mint .ctc-hcard.ctc-hl{background:var(--ct);border-color:color-mix(in srgb,var(--cc) 30%,transparent)}
/* ---- 18 agenda (Tweaks 1): two day cards, rows stretched so neither card has empty space */
.ctc-page .ctc-days{display:grid;grid-template-columns:minmax(0,1fr);gap:18px}
.ctc-page .ctc-day{display:flex;flex-direction:column;min-width:0;border-radius:16px;background:#fff;border:1px solid var(--line);box-shadow:var(--sh);overflow:hidden}
.ctc-page .ctc-day__h{display:flex;align-items:center;gap:16px;padding:18px 22px;background:var(--cc);color:var(--cf)}
.ctc-page .ctc-day__h .ctc-ti{background:rgba(255,255,255,.16);color:inherit}
.ctc-page .ctc-day__h h3{font-size:26px!important;color:inherit!important}
.ctc-page .ctc-day__h p{font-size:15.5px;color:inherit;opacity:.92;margin:2px 0 0}
.ctc-page .ctc-rowh,.ctc-page .ctc-row{display:grid;grid-template-columns:132px minmax(0,1fr);align-items:center}
.ctc-page .ctc-rowh{margin:12px 12px 0;padding:10px 0;border-radius:8px 8px 0 0;background:#F3F6F8;font:600 12px/1.2 var(--bf);letter-spacing:.14em;text-transform:uppercase;color:var(--ink)}
.ctc-page .ctc-rowh>*,.ctc-page .ctc-row>*{padding:0 16px}
.ctc-page .ctc-rows2{flex:1;display:flex;flex-direction:column;margin:0 12px 12px}
.ctc-page .ctc-row{flex:1 0 auto;min-height:50px;border-bottom:1px solid var(--line)}
.ctc-page .ctc-row:last-child{border-bottom:0}
.ctc-page .ctc-row time{font-size:15px;color:var(--n);white-space:nowrap;font-variant-numeric:tabular-nums}
.ctc-page .ctc-row div{padding-top:10px;padding-bottom:10px;font:500 15.5px/1.35 var(--bf);color:var(--n)}
.ctc-page .ctc-row small{display:block;font:600 11.5px/1.3 var(--bf);letter-spacing:.08em;text-transform:uppercase;color:var(--mut);margin-bottom:2px}
.ctc-page .ctc-row--brk{background:var(--sea)}
.ctc-page .ctc-row--lunch{background:var(--peach)}
.ctc-page .ctc-row--brk div{font-weight:700}
.ctc-page .ctc-bar{display:flex;align-items:center;gap:16px;margin-top:20px;padding:16px 22px;border-radius:14px;background:#fff;border:1px solid var(--line)}
.ctc-page .ctc-bar p{font-size:15.5px;line-height:1.45;color:var(--n);margin:0}
/* ---- 19 resources */
.ctc-page .ctc-notice{display:flex;align-items:center;gap:16px;margin-top:22px;padding:16px 22px;border-radius:14px;background:#FCECEA;border:1px solid #F3C9C2}
.ctc-page .ctc-notice p{font:600 16px/1.4 var(--bf);color:#9E2A1B;margin:0}
/* ---- 20 pricing (Tweaks 1): a coloured header per card, the price below, one quotation band */
/* ---- 22 reviews: every logo in one equal box */
.ctc-page .ctc-revs{display:grid;grid-template-columns:minmax(0,1fr);gap:16px}
.ctc-page .ctc-review{display:flex;flex-direction:column;margin:0;min-width:0;padding:26px 26px 22px;border-radius:16px;background:#fff;border:1px solid var(--line);box-shadow:var(--sh)}
.ctc-page .ctc-review>svg{width:38px;height:32px;color:var(--t)}
.ctc-page .ctc-review blockquote{flex:1;margin:14px 0 0!important;font:700 18px/1.55 var(--hf)!important;color:var(--n);font-style:normal}
.ctc-page .ctc-review figcaption{display:flex;align-items:center;gap:16px;margin-top:20px;padding-top:18px;border-top:1px solid var(--line)}
.ctc-page .ctc-logo{flex:none;width:128px;height:60px;display:flex;align-items:center;justify-content:center;padding:6px 10px;border-radius:10px;background:#fff;border:1px solid var(--line)}
.ctc-page .ctc-logo img{display:block;width:auto;height:auto;max-width:100%;max-height:100%;object-fit:contain}
.ctc-page .ctc-review cite{font:700 15.5px/1.35 var(--bf);font-style:normal;color:var(--n)}
/* ---- 23 faq */
.ctc-page .ctc-faqs{display:grid;grid-template-columns:minmax(0,1fr);gap:10px 18px}
.ctc-page .ctc-faqcol{display:grid;gap:10px;align-content:start;min-width:0}
.ctc-page .ctc-faq{margin:0;background:var(--sea);border:1px solid #DCEBE8;border-radius:14px;overflow:hidden}
.ctc-page .ctc-faq summary{gap:16px;min-height:68px;padding:10px 18px 10px 14px;font:600 16px/1.35 var(--bf);color:var(--n)}
.ctc-page .ctc-faq summary b{flex:none;width:38px;height:38px;border-radius:50%;background:#fff;border:1px solid #CFE3DF;color:var(--t);display:flex;align-items:center;justify-content:center;font:700 15px/1 var(--bf)}
.ctc-page .ctc-faq summary span{flex:1 1 auto;min-width:0}
.ctc-page .ctc-faq summary>svg{flex:none;width:20px;height:20px;color:var(--t);transition:transform .25s}
.ctc-page .ctc-faq[open] summary>svg{transform:rotate(180deg)}
.ctc-page .ctc-faq__a{padding:0 22px 18px 68px}
.ctc-page .ctc-faq__a p{font-size:15.5px;line-height:1.6;color:var(--ink)}
/* ---- 24 top 6 courses (Tweaks 1: no pill) */
/* ---- 25 locations (Tweaks 1): one roomy region list beside the map */
.ctc-page .ctc-loc{display:grid;grid-template-columns:minmax(0,1fr);gap:28px;align-items:center}
.ctc-page .ctc-reglist{border-radius:16px;background:var(--sea);border:1px solid #DCEBE8;padding:6px 24px}
.ctc-page .ctc-reglist li{display:flex;align-items:center;gap:18px;padding:16px 0}
.ctc-page .ctc-reglist li+li{border-top:1px solid #D5E6E2}
.ctc-page .ctc-reglist .ctc-ti{width:42px;height:42px;border-radius:50%}
.ctc-page .ctc-reglist .ctc-ti svg{width:22px;height:22px}
.ctc-page .ctc-reglist b{display:block;font:700 16.5px/1.3 var(--bf);color:var(--n)}
.ctc-page .ctc-reglist div span{display:block;font-size:15px;line-height:1.5;color:var(--ink);margin-top:2px}
.ctc-page .ctc-sites{margin-top:16px;padding:18px 24px;border-radius:16px;background:#fff;border:1px solid var(--line);box-shadow:var(--sh)}
.ctc-page .ctc-sites h3{margin-bottom:12px!important}
.ctc-page .ctc-sites ul{display:grid;grid-template-columns:minmax(0,1fr);gap:10px 24px}
.ctc-page .ctc-sites li{display:flex;align-items:flex-start;gap:10px;font-size:15px;line-height:1.45;color:var(--n)}
.ctc-page .ctc-sites li svg{flex:none;width:20px;height:20px;color:var(--t);margin-top:1px}
.ctc-page .ctc-map{width:100%;max-width:520px;margin:0 auto}
.ctc-page .ctc-map svg{height:auto}
/* ---- 26 cta: deep green, the photo fading in from the right, a compact numbered strip (U33; Tweaks 1) */
.ctc-page .ctc-s-cta{position:relative;padding:0;background:var(--d)}
.ctc-page .ctc-cta__bg{position:absolute!important;right:0;top:0;bottom:0;width:50%;border-radius:0!important;aspect-ratio:auto!important;box-shadow:none!important;-webkit-mask-image:@@FADE_CTA;mask-image:@@FADE_CTA}
.ctc-page .ctc-cta__bg picture{border-radius:0!important}
.ctc-page .ctc-s-cta>.ctc-wrap{padding-top:64px;padding-bottom:48px}
.ctc-page .ctc-cta__copy{position:relative;z-index:2}
.ctc-page .ctc-s-cta .ctc-eyebrow{color:#BFE0D9}
.ctc-page .ctc-s-cta .ctc-h2{color:#fff!important;font-size:clamp(30px,3.8cqi,46px)!important}
.ctc-page .ctc-s-cta .ctc-intro{color:rgba(255,255,255,.92);font-size:18px}
.ctc-page .ctc-s-cta .ctc-btns{margin-top:28px}
/* ---- 28 enquire: form card + an aside exactly as tall (U28; Tweaks 1) */
.ctc-page .ctc-enq{display:grid;grid-template-columns:minmax(0,1fr);gap:18px}
.ctc-page .ctc-fcard{min-width:0;padding:28px;border-radius:16px;background:#fff;border:1px solid var(--line);box-shadow:var(--sh)}
.ctc-page .ctc-fcard>h3{font-size:23px!important;margin-top:10px!important}
.ctc-page .ctc-fcard>p{font-size:15px;color:var(--mut);margin:4px 0 20px}
.ctc-page .ctc-fcard>p.ctc-eyebrow{font-size:12px;margin:0}
.ctc-page .ctc-fcard>p.ctc-priv{font-size:14px;margin:14px 0 0}
.ctc-page .ctc-priv a{color:var(--t);text-decoration:underline}
.ctc-page .ctc-aside{display:flex;flex-direction:column;min-width:0;border-radius:16px;background:#fff;border:1px solid var(--line);box-shadow:var(--sh);overflow:hidden}
.ctc-page .ctc-aside__h{display:flex;align-items:center;gap:14px;padding:18px 24px;background:var(--d)}
.ctc-page .ctc-aside__h .ctc-ti{width:40px;height:40px;background:rgba(255,255,255,.16);color:#fff}
.ctc-page .ctc-aside__h h3{font-size:19px!important;color:#fff!important}
.ctc-page .ctc-contact{display:flex;flex-direction:column;padding:2px 24px}
.ctc-page .ctc-contact li{display:flex;align-items:flex-start;gap:16px;padding:13px 0}
.ctc-page .ctc-contact li+li{border-top:1px solid var(--line)}
.ctc-page .ctc-contact .ctc-ti{width:40px;height:40px;border-radius:10px;background:var(--sea);color:var(--t)}
.ctc-page .ctc-contact .ctc-ti svg{width:21px;height:21px}
.ctc-page .ctc-contact h3{font-size:16.5px!important}
.ctc-page .ctc-contact p{font-size:15px;line-height:1.5;color:var(--ink);margin:3px 0 0;overflow-wrap:anywhere}
.ctc-page .ctc-contact a{color:var(--t);font-weight:600}
.ctc-page .ctc-aside__f{display:flex;align-items:center;gap:14px;padding:16px 24px;background:var(--sea);border-top:1px solid #DCEBE8}
.ctc-page .ctc-aside__f .ctc-ti{width:40px;height:40px;background:var(--t)}
.ctc-page .ctc-aside__f b{display:block;font:700 15.5px/1.3 var(--bf);color:var(--n)}
.ctc-page .ctc-aside__f div span{display:block;font-size:14.5px;line-height:1.4;color:var(--ink)}
.ctc-page .ctc-form{container:ctcf/inline-size}
.ctc-page .ctc-form .forminator-ui.forminator-custom-form{margin:0!important;padding:0!important;background:none!important;border:0!important;font-family:var(--bf)}
.ctc-page .ctc-form .forminator-ui .forminator-row{display:flex!important;gap:16px;margin:0 0 14px!important}
.ctc-page .ctc-form .forminator-ui .forminator-row>.forminator-col{flex:1 1 0;min-width:0;padding:0!important;margin:0!important}
.ctc-page .ctc-form .forminator-ui .forminator-label{display:block!important;font:600 14px/1.3 var(--bf)!important;color:var(--n)!important;margin:0 0 6px!important}
.ctc-page .ctc-form .forminator-ui .forminator-required{color:var(--c)!important}
.ctc-page .ctc-form .forminator-ui input.forminator-input,.ctc-page .ctc-form .forminator-ui textarea.forminator-textarea{width:100%!important;height:auto!important;min-height:44px;border:1px solid #CBD5DF!important;border-radius:6px!important;padding:10px 14px!important;font:400 15px/1.4 var(--bf)!important;color:var(--ink)!important;background:#fff!important;box-shadow:none!important}
.ctc-page .ctc-form .forminator-ui textarea.forminator-textarea{min-height:120px!important;resize:vertical}
.ctc-page .ctc-form .forminator-ui input.forminator-input:focus,.ctc-page .ctc-form .forminator-ui textarea.forminator-textarea:focus{border-color:var(--t)!important;box-shadow:0 0 0 3px rgba(29,122,108,.15)!important;outline:0!important}
.ctc-page .ctc-form .forminator-ui .iti{display:block!important;width:100%!important}
.ctc-page .ctc-form .forminator-ui .iti input.forminator-input{padding-left:92px!important}
.ctc-page .ctc-form .forminator-ui .iti input.forminator-input{height:44px!important;min-height:44px;padding-top:0!important;padding-bottom:0!important;line-height:42px!important}
.ctc-page .ctc-form .forminator-ui .iti__selected-dial-code{font:400 15px/42px var(--bf)!important;color:var(--n)!important}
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
@container ctc (min-width:560px){
.ctc-page .ctc-g2,.ctc-page .ctc-mods,.ctc-page .ctc-prices,.ctc-page .ctc-g6,.ctc-page .ctc-g4,.ctc-page .ctc-sites ul{grid-template-columns:repeat(2,minmax(0,1fr))}
.ctc-page .ctc-g5{grid-template-columns:repeat(6,minmax(0,1fr))}
.ctc-page .ctc-g5>*{grid-column:span 3}
.ctc-page .ctc-g5>:nth-child(-n+3){grid-column:span 2}
.ctc-page .ctc-rows--2{grid-template-columns:repeat(2,minmax(0,1fr))}
.ctc-page .ctc-rows--2 li:nth-child(4){border-top:0}
}
@container ctc (min-width:640px){
.ctc-page .ctc-s-hero .ctc-btns,.ctc-page .ctc-s-cta .ctc-btns{flex-wrap:nowrap}
}
@container ctc (min-width:760px){
.ctc-page .ctc-g3,.ctc-page .ctc-panels{grid-template-columns:repeat(2,minmax(0,1fr))}
.ctc-page .ctc-g3{grid-template-columns:repeat(3,minmax(0,1fr))}
.ctc-page .ctc-g6{grid-template-columns:repeat(3,minmax(0,1fr))}
.ctc-page .ctc-revs{grid-template-columns:repeat(3,minmax(0,1fr))}
.ctc-page .ctc-faqs{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@container ctc (max-width:899px){.ctc-page .ctc-cta__bg{display:none!important}}
@container ctc (min-width:900px) and (max-width:1079px){.ctc-page .ctc-s-hero .ctc-btns,.ctc-page .ctc-s-cta .ctc-btns{flex-wrap:wrap}}
@container ctc (min-width:900px){
.ctc-page .ctc-hero__copy{padding-top:44px;padding-bottom:32px}
.ctc-page .ctc-hero__inner{max-width:calc(48cqi - max(var(--gut,40px), (100cqi - 1240px) / 2 + var(--gut,40px)) - 32px)}
.ctc-page .ctc-hero__media{position:absolute;top:0;bottom:0;left:48%;right:0;padding:0;z-index:1}
.ctc-page .ctc-hero__media .ctc-img{position:absolute;inset:0;aspect-ratio:auto;border-radius:0;box-shadow:none;-webkit-mask-image:@@FADE_HERO;mask-image:@@FADE_HERO}
.ctc-page .ctc-hero__media .ctc-img picture{border-radius:0}
.ctc-page .ctc-hero__blur{display:block;position:absolute;top:-40px;bottom:-40px;left:36%;right:0;z-index:0;background:url(@@HERO) 60% 35%/cover no-repeat;filter:blur(26px) saturate(1.05);opacity:.9;-webkit-mask-image:@@FADE_BLUR;mask-image:@@FADE_BLUR}
.ctc-page .ctc-split{grid-template-columns:minmax(0,40fr) minmax(0,60fr);gap:24px}
.ctc-page .ctc-split>.ctc-img{aspect-ratio:auto;height:100%;min-height:100%}
.ctc-page .ctc-split>.ctc-grid{grid-auto-rows:1fr}
.ctc-page .ctc-split--r{grid-template-columns:minmax(0,60fr) minmax(0,40fr)}
.ctc-page .ctc-split--r>.ctc-img{order:2}
.ctc-page .ctc-aphead,.ctc-page .ctc-audhead,.ctc-page .ctc-reshead{grid-template-columns:minmax(0,58fr) minmax(0,42fr);gap:40px}
.ctc-page .ctc-aphead .ctc-img,.ctc-page .ctc-audhead .ctc-img,.ctc-page .ctc-reshead .ctc-img{aspect-ratio:16/9}
.ctc-page .ctc-loc{grid-template-columns:minmax(0,56fr) minmax(0,44fr);gap:48px}
.ctc-page .ctc-cta__copy{max-width:calc(50% - 32px)}
.ctc-page .ctc-enq{grid-template-columns:minmax(0,1.55fr) minmax(0,1fr);align-items:stretch}
.ctc-page .ctc-aside{contain:size}
}
@container ctc (min-width:1000px){
.ctc-page .ctc-mods{grid-template-columns:repeat(5,minmax(0,1fr))}
.ctc-page .ctc-g4,.ctc-page .ctc-prices{grid-template-columns:repeat(4,minmax(0,1fr))}
.ctc-page .ctc-g5{grid-template-columns:repeat(5,minmax(0,1fr))}
.ctc-page .ctc-g5>*,.ctc-page .ctc-g5>:nth-child(-n+3){grid-column:auto}
.ctc-page .ctc-sites ul{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@container ctc (min-width:1090px){
}
@container ctc (min-width:1250px){
.ctc-page .ctc-g6{grid-template-columns:repeat(3,minmax(0,1fr))}
}
/* ---- phones */
.ctc-page .ctc-lowhide{display:block}
@media (max-width:767px){.ctc-page .ctc-lowhide{display:none!important}.ctc-page .ctc-hero__media{display:none}}
@container ctc (max-width:767px){
.ctc-page .ctc-section{--pad:40px}
.ctc-page .ctc-wrap,.ctc-page .ctc-hero__media{--gut:20px}
.ctc-page .ctc-hero__copy{padding-top:40px;padding-bottom:36px}
.ctc-page .ctc-s-cta>.ctc-wrap{padding-top:44px;padding-bottom:32px}
.ctc-page .ctc-fcard{padding:22px 16px}
}
@container ctc (max-width:559px){
.ctc-page .ctc-btns .ctc-btn{width:100%}
.ctc-page .ctc-band .ctc-btns{flex:1 1 100%}
.ctc-page .ctc-rowh,.ctc-page .ctc-row{grid-template-columns:104px minmax(0,1fr)}
.ctc-page .ctc-rowh>*,.ctc-page .ctc-row>*{padding:0 10px}
.ctc-page .ctc-row time{font-size:13.5px}
.ctc-page .ctc-faq__a{padding-left:20px}
.ctc-page .ctc-day__h h3{font-size:23px!important}
.ctc-page .ctc-hcard{flex-direction:column;align-items:flex-start}
}
/* ---- Tweaks 2 */
.ctc-page .ctc-sheet{border-radius:16px;background:#fff;border:1px solid var(--line);box-shadow:var(--sh);overflow:hidden}
.ctc-page .ctc-sheet__h{display:flex;flex-wrap:wrap;align-items:center;gap:12px 14px;padding:14px 24px;background:var(--d)}
.ctc-page .ctc-sheet__h>.ctc-ti{width:40px;height:40px;background:rgba(255,255,255,.16);color:#fff}
.ctc-page .ctc-sheet__h h3{font-size:19px!important;color:#fff!important;margin-right:auto!important}
.ctc-page .ctc-sheet__f{display:flex;flex-wrap:wrap;gap:8px}
.ctc-page .ctc-sheet__f span{display:inline-flex;align-items:center;gap:8px;padding:6px 12px;border-radius:999px;background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.24);font:600 14px/1.2 var(--bf);color:#fff;white-space:nowrap}
.ctc-page .ctc-sheet__f svg{width:16px;height:16px;color:#BFE0D9}
.ctc-page .ctc-sheet__c{display:grid;grid-template-columns:minmax(0,1fr)}
.ctc-page .ctc-sheet__c li{display:flex;align-items:flex-start;gap:16px;padding:22px 24px}
.ctc-page .ctc-sheet__c li+li{border-top:1px solid var(--line)}
.ctc-page .ctc-sheet__c small{display:block;font:700 12px/1.2 var(--bf);letter-spacing:.14em;text-transform:uppercase;color:var(--ck);margin:2px 0 6px}
.ctc-page .ctc-sheet__c p{font:500 16px/1.5 var(--bf);color:var(--n);margin:0}
.ctc-page .ctc-state{display:flex;align-items:center;gap:22px;margin:32px 0 0!important;font:700 clamp(19px,2cqi,24px)/1.35 var(--hf);color:var(--n);text-align:center}
.ctc-page .ctc-state::before,.ctc-page .ctc-state::after{content:"";flex:1;min-width:24px;height:1px;background:linear-gradient(90deg,transparent,var(--t))}
.ctc-page .ctc-state::after{background:linear-gradient(90deg,var(--t),transparent)}
.ctc-page .ctc-pq{display:flex;flex-direction:column;min-width:0;border-radius:16px;background:#fff;border:1px solid var(--line);box-shadow:var(--sh);overflow:hidden}
.ctc-page .ctc-pq__h{display:flex;align-items:center;gap:12px;padding:14px 20px;background:var(--ct)}
.ctc-page .ctc-pq__h .ctc-ti{width:38px;height:38px;border-radius:10px}
.ctc-page .ctc-pq__h .ctc-ti svg{width:20px;height:20px}
.ctc-page .ctc-pq__h h3{font-size:13px!important;letter-spacing:.14em!important;text-transform:uppercase!important;color:var(--ck)!important}
.ctc-page .ctc-pq__b{flex:1;display:flex;flex-direction:column;padding:20px 22px 22px}
.ctc-page .ctc-pq b{display:block;font:700 clamp(22px,2.2cqi,26px)/1.25 var(--hf);color:var(--n)}
.ctc-page .ctc-pq p{flex:1;font-size:15px;line-height:1.5;color:var(--ink);margin:12px 0 0;padding-top:12px;border-top:1px solid var(--line)}
.ctc-page .ctc-ptab{display:grid;grid-template-columns:minmax(0,1fr);border-radius:18px;background:#fff;border:1px solid var(--line);box-shadow:var(--sh);overflow:hidden}
.ctc-page .ctc-price{position:relative;display:flex;flex-direction:column;min-width:0;padding:30px 24px 26px}
.ctc-page .ctc-price::before{content:"";position:absolute;left:0;right:0;top:0;height:4px;background:var(--cc)}
.ctc-page .ctc-price+.ctc-price{border-top:1px solid var(--line)}
.ctc-page .ctc-price__t{display:flex;align-items:center;gap:14px}
.ctc-page .ctc-price__t h3{font-size:21px!important}
.ctc-page .ctc-price p{flex:1;font-size:15px;line-height:1.5;color:var(--ink);margin:14px 0 18px}
.ctc-page .ctc-price b{display:block;padding-top:16px;border-top:1px solid var(--line);font:700 clamp(28px,2.6cqi,34px)/1.1 var(--hf);letter-spacing:-.01em;color:var(--n);white-space:nowrap}
.ctc-page .ctc-price b small{font:600 15px/1 var(--bf);letter-spacing:.04em;color:var(--mut);margin-right:6px}
.ctc-page .ctc-price>span{display:block;font:600 13px/1.3 var(--bf);letter-spacing:.06em;text-transform:uppercase;color:var(--ck);margin-top:6px}
.ctc-page .ctc-pts{position:relative;z-index:2;border-top:1px solid rgba(255,255,255,.16);background:rgba(4,30,28,.55)}
.ctc-page .ctc-tl{position:relative;display:grid;grid-template-columns:minmax(0,1fr);gap:18px}
.ctc-page .ctc-tl::before{content:"";position:absolute;left:21px;top:22px;bottom:22px;width:2px;background:linear-gradient(var(--t),#9FD2C8)}
.ctc-page .ctc-tl li{position:relative;display:grid;grid-template-columns:44px minmax(0,1fr);gap:18px;align-items:start}
.ctc-page .ctc-tl__n{position:relative;z-index:1;width:44px;height:44px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:#fff;border:2px solid var(--cc);font:700 15px/1 var(--bf);color:var(--ck)}
.ctc-page .ctc-tl__c{display:flex;flex-direction:column;align-items:flex-start;gap:10px;min-width:0;padding:20px 22px;border-radius:14px;background:var(--ct);border:1px solid color-mix(in srgb,var(--cc) 20%,transparent)}
.ctc-page .ctc-tl__c p{font-size:15px;line-height:1.5;color:var(--ink);margin:0}
.ctc-page .ctc-aside>.ctc-img{flex:none;aspect-ratio:16/9;border-radius:0;box-shadow:none}
.ctc-page .ctc-aside>.ctc-img picture{border-radius:0}
@container ctc (min-width:560px){
.ctc-page .ctc-ptab{grid-template-columns:repeat(2,minmax(0,1fr))}
.ctc-page .ctc-price+.ctc-price{border-top:0}
.ctc-page .ctc-price:nth-child(n+3){border-top:1px solid var(--line)}
.ctc-page .ctc-price:nth-child(even){border-left:1px solid var(--line)}
}
@container ctc (min-width:640px){.ctc-page .ctc-chg{grid-template-columns:repeat(2,minmax(0,1fr))}}
@container ctc (min-width:760px){
.ctc-page .ctc-sheet__c{grid-template-columns:repeat(3,minmax(0,1fr))}
.ctc-page .ctc-sheet__c li+li{border-top:0;border-left:1px solid var(--line)}
}
@container ctc (min-width:900px){
.ctc-page .ctc-aside>.ctc-img{flex:1 1 0;min-height:150px;aspect-ratio:auto}
}
@container ctc (min-width:1000px){
.ctc-page .ctc-ptab{grid-template-columns:repeat(4,minmax(0,1fr))}
.ctc-page .ctc-price:nth-child(n+3){border-top:0}
.ctc-page .ctc-price+.ctc-price{border-left:1px solid var(--line)}
.ctc-page .ctc-tl{grid-template-columns:repeat(5,minmax(0,1fr));gap:20px}
.ctc-page .ctc-tl::before{left:10%;right:10%;top:21px;bottom:auto;width:auto;height:2px;background:linear-gradient(90deg,var(--t),#9FD2C8)}
.ctc-page .ctc-tl li{display:flex;flex-direction:column;align-items:center;gap:18px}
.ctc-page .ctc-tl__c{flex:1;width:100%;align-items:center;text-align:center}
}
.ctc-page .ctc-facts ul{display:grid;grid-template-columns:minmax(0,1fr);gap:4px 28px;padding-top:12px;padding-bottom:12px}
@container ctc (min-width:560px){.ctc-page .ctc-facts ul{grid-template-columns:repeat(2,minmax(0,1fr))}}
@container ctc (min-width:900px){.ctc-page .ctc-facts ul{grid-template-columns:repeat(4,minmax(0,1fr));gap:0}.ctc-page .ctc-fact{padding:8px 20px}.ctc-page .ctc-fact:first-child{padding-left:0}.ctc-page .ctc-fact+.ctc-fact{border-left:1px solid #CFE3DF}}
/* ---- Tweaks 3 */
.ctc-page .ctc-cmp{display:grid;grid-template-columns:minmax(0,1fr)}
.ctc-page .ctc-cmp__h{display:none}
.ctc-page .ctc-cmp__l,.ctc-page .ctc-cmp__r{display:flex;align-items:center;gap:14px;min-width:0;padding:16px 20px;font-size:15.5px;line-height:1.45;color:var(--n)}
.ctc-page .ctc-cmp__l{background:#FCECEA;border-radius:14px 14px 0 0;font-weight:600}
.ctc-page .ctc-cmp__r{background:#E6F3EC;border-radius:0 0 14px 14px;margin-bottom:14px}
.ctc-page .ctc-cmp__l .ctc-ti,.ctc-page .ctc-cmp__r .ctc-ti{width:36px;height:36px;border-radius:10px}
.ctc-page .ctc-cmp__l .ctc-ti svg,.ctc-page .ctc-cmp__r .ctc-ti svg{width:19px;height:19px}
.ctc-page .ctc-cmp__r .ctc-ti{border-radius:50%}
.ctc-page .ctc-cmp__m{display:flex;align-items:center;justify-content:center;gap:10px;padding:10px 12px;background:#fff;border-left:1px solid var(--line);border-right:1px solid var(--line)}
.ctc-page .ctc-cmp__m i{display:none;width:20px;height:20px;color:#9AA9B5}
.ctc-page .ctc-cmp__s{display:inline-flex;padding:7px 14px;border-radius:999px;background:var(--ct);border:1px solid color-mix(in srgb,var(--cc) 28%,transparent);font:700 14px/1.2 var(--bf);color:var(--ck);white-space:nowrap}
@container ctc (min-width:760px){
.ctc-page .ctc-pq b{min-height:2.5em}
.ctc-page .ctc-cmp{grid-template-columns:minmax(0,1fr) auto minmax(0,1fr);border-radius:16px;overflow:hidden;border:1px solid var(--line);box-shadow:var(--sh)}
.ctc-page .ctc-cmp__h{display:flex;align-items:center;gap:12px;padding:14px 20px;font:700 13px/1.2 var(--bf);letter-spacing:.1em;text-transform:uppercase}
.ctc-page .ctc-cmp__h .ctc-ti{width:30px;height:30px;border-radius:8px}
.ctc-page .ctc-cmp__h .ctc-ti svg{width:17px;height:17px}
.ctc-page .ctc-cmp__l,.ctc-page .ctc-cmp__r{border-radius:0;margin:0;border-top:1px solid rgba(15,51,85,.07)}
.ctc-page .ctc-cmp__l.ctc-cmp__h{background:#F8D9D4;border-top:0;color:var(--ck)}
.ctc-page .ctc-cmp__r.ctc-cmp__h{background:#CFE8DA;border-top:0;color:var(--ck)}
.ctc-page .ctc-cmp__m.ctc-cmp__h{background:#F3F6F8;justify-content:center;color:var(--n)}
.ctc-page .ctc-cmp__m{border:0;border-top:1px solid var(--line);padding:10px 16px}
.ctc-page .ctc-cmp__m i{display:block}
}
@container ctc (min-width:1000px){
}
/* ---- Tweaks 4 */
.ctc-page .ctc-lead{max-width:920px;margin:-12px 0 28px}
.ctc-page .ctc-lead__p{font-size:19px;line-height:1.6;color:var(--ink);margin:0}
.ctc-page .ctc-lead__a{margin:16px 0 0;font:500 17px/2.05 var(--bf);color:var(--n)}
.ctc-page .ctc-sk{display:inline-block;margin:0 1px;padding:1px 11px;border-radius:999px;background:var(--ct);border:1px solid color-mix(in srgb,var(--cc) 28%,transparent);font:700 15px/1.6 var(--bf);color:var(--ck);white-space:nowrap}


.ctc-page .ctc-why2{display:grid;grid-template-columns:minmax(0,1fr);gap:20px 56px;align-items:center}
.ctc-page .ctc-why2 .ctc-top{margin:0}
.ctc-page .ctc-vlist{display:grid}
.ctc-page .ctc-vlist li{display:flex;align-items:flex-start;gap:20px;padding:20px 0}
.ctc-page .ctc-vlist li+li{border-top:1px solid var(--line)}
.ctc-page .ctc-vlist .ctc-ri{width:52px;height:52px}
.ctc-page .ctc-vlist p{font-size:15.5px;line-height:1.55;color:var(--ink);margin:4px 0 0}
.ctc-page .ctc-road{position:relative;display:grid;grid-template-columns:minmax(0,1fr);gap:24px}
.ctc-page .ctc-road::before{content:"";position:absolute;left:31px;top:32px;bottom:32px;width:2px;background:linear-gradient(var(--t),#B6DDD5)}
.ctc-page .ctc-road li{position:relative;display:flex;align-items:flex-start;gap:20px;min-width:0}
.ctc-page .ctc-road .ctc-ri{position:relative;z-index:1;width:64px;height:64px;box-shadow:0 0 0 6px #fff}
.ctc-page .ctc-road small{display:block;font:700 13px/1 var(--bf);letter-spacing:.12em;color:var(--ck);margin:4px 0 8px}
.ctc-page .ctc-road p{font-size:15px;line-height:1.5;color:var(--ink);margin:6px 0 0}
.ctc-page .ctc-crsg{grid-template-columns:minmax(0,1fr)}
.ctc-page .ctc-crs{display:flex;flex-direction:column;min-width:0;border-radius:16px;background:#fff;border:1px solid var(--line);overflow:hidden;color:var(--ink);box-shadow:var(--sh)}
.ctc-page .ctc-crs__top{position:relative;height:90px;background:var(--ct)}
.ctc-page .ctc-crs__top>svg{position:absolute;right:18px;top:8px;width:84px;height:84px;color:var(--cc);opacity:.28}
.ctc-page .ctc-crs__top>.ctc-ti{position:absolute;left:22px;bottom:-28px;width:56px;height:56px;border-radius:14px;box-shadow:0 0 0 5px #fff}
.ctc-page .ctc-crs__top>.ctc-ti svg{width:28px;height:28px}
.ctc-page .ctc-crs h3{font-size:20px!important;padding:42px 22px 0!important}
.ctc-page .ctc-crs p{font-size:15px;line-height:1.5;color:var(--ink);margin:0;padding:6px 22px 0}
.ctc-page .ctc-crs__go{display:flex;align-items:center;justify-content:space-between;margin:16px 22px 0;padding:14px 0 18px;border-top:1px solid var(--line);font:700 15px/1.3 var(--bf);color:var(--ck)}
.ctc-page .ctc-crs__go svg{flex:none;width:36px;height:36px;padding:8px;border-radius:50%;background:var(--ct);color:var(--ck);transition:transform .3s,background .3s,color .3s}
.ctc-page .ctc-crs:hover .ctc-crs__go svg{transform:translateX(4px);background:var(--cc);color:var(--cf)}
.ctc-page .ctc-pts ol{display:grid;grid-template-columns:minmax(0,1fr);gap:8px;padding-top:10px;padding-bottom:10px}
.ctc-page .ctc-pt{display:flex;align-items:flex-start;gap:12px;min-width:0;padding:8px 14px;border-radius:12px;background:rgba(255,255,255,.08)}
.ctc-page .ctc-pt__n{flex:none;width:28px;height:28px;margin-top:1px;border-radius:50%;display:flex;align-items:center;justify-content:center;border:1.5px solid #F3B14E;font:700 13px/1 var(--bf);color:#F3B14E}
.ctc-page .ctc-pt b{display:block;font:700 14.5px/1.3 var(--bf);color:#fff}
.ctc-page .ctc-pt div span{display:block;font-size:13px;line-height:1.35;color:rgba(255,255,255,.8);margin-top:1px}
.ctc-page .ctc-rowh,.ctc-page .ctc-row{grid-template-columns:112px minmax(0,1fr)}
.ctc-page .ctc-rowh>*,.ctc-page .ctc-row>*{padding:0 14px}
.ctc-page .ctc-row div{font-size:15px}
@container ctc (min-width:640px){.ctc-page .ctc-row div{white-space:nowrap}}
@container ctc (min-width:560px){.ctc-page .ctc-apg{row-gap:0}.ctc-page .ctc-apg .ctc-card{display:grid;grid-row:span 3;grid-template-rows:subgrid;row-gap:10px;align-content:start;margin-bottom:16px}}
@container ctc (min-width:760px){
.ctc-page .ctc-crsg{grid-template-columns:repeat(3,minmax(0,1fr));row-gap:0}
.ctc-page .ctc-crs{display:grid;grid-row:span 4;grid-template-rows:subgrid;row-gap:0;margin-bottom:16px}
.ctc-page .ctc-crs__go{align-self:end}
.ctc-page .ctc-pts ol{grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.ctc-page .ctc-cmp__m{display:grid;grid-template-columns:20px minmax(0,1fr) 20px;align-items:center;gap:10px}
.ctc-page .ctc-cmp__m .ctc-cmp__s{justify-self:center}
.ctc-page .ctc-cmp__m.ctc-cmp__h{display:flex}
}
@container ctc (min-width:900px){
.ctc-page .ctc-why2{grid-template-columns:minmax(0,40fr) minmax(0,60fr)}
}
@container ctc (min-width:1000px){
.ctc-page .ctc-road{grid-template-columns:repeat(5,minmax(0,1fr));gap:24px}
.ctc-page .ctc-road::before{left:10%;right:10%;top:31px;bottom:auto;width:auto;height:2px;background:linear-gradient(90deg,var(--t),#B6DDD5)}
.ctc-page .ctc-road li{flex-direction:column;align-items:center;text-align:center;gap:14px}
.ctc-page .ctc-road small{margin-top:0}
.ctc-page .ctc-road h3{min-height:2.6em}
}
@container ctc (min-width:1060px){
}
@container ctc (min-width:1090px){.ctc-page .ctc-days{grid-template-columns:repeat(2,minmax(0,1fr))}}
/* ---- Tweaks 6 */
.ctc-page .ctc-snap{display:grid;grid-template-columns:minmax(0,1fr);gap:28px 48px;align-items:center}
.ctc-page .ctc-snap .ctc-h2{font-size:clamp(28px,3cqi,36px)!important}
.ctc-page .ctc-snap .ctc-lead__p{margin-top:18px}
.ctc-page .ctc-snap__r{min-width:0;border-radius:16px;background:#fff;border:1px solid var(--line);box-shadow:var(--sh);overflow:hidden}
.ctc-page .ctc-snap__f{display:flex;flex-wrap:wrap;gap:8px;padding:16px 24px;background:#F3F8F7;border-bottom:1px solid var(--line)}
.ctc-page .ctc-snap__f span{display:inline-flex;align-items:center;gap:8px;padding:6px 12px;border-radius:999px;background:#fff;border:1px solid #D5E6E2;font:600 14px/1.2 var(--bf);color:var(--n);white-space:nowrap}
.ctc-page .ctc-snap__f svg{width:16px;height:16px;color:var(--t)}
.ctc-page .ctc-snap__r li{display:flex;align-items:flex-start;gap:16px;padding:20px 24px}
.ctc-page .ctc-snap__r li+li{border-top:1px solid var(--line)}
.ctc-page .ctc-snap__r small{display:block;font:700 12px/1.2 var(--bf);letter-spacing:.14em;text-transform:uppercase;color:var(--ck);margin:2px 0 6px}
.ctc-page .ctc-snap__r li p{font:500 16px/1.5 var(--bf);color:var(--n);margin:0}
.ctc-page .ctc-top--c{justify-content:center;text-align:center}
.ctc-page .ctc-top--c .ctc-head{margin:0 auto}
.ctc-page .ctc-top--c .ctc-eyebrow{justify-content:center}
.ctc-page .ctc-top--c .ctc-eyebrow::before{content:"";flex:none;width:36px;height:1px;background:currentColor;opacity:.6}
.ctc-page .ctc-top--c .ctc-intro{margin-left:auto;margin-right:auto}
.ctc-page .ctc-wpan{display:grid;grid-template-columns:minmax(0,1fr);border-radius:18px;background:#fff;border:1px solid var(--line);box-shadow:var(--sh);overflow:hidden}
.ctc-page .ctc-wpan li{display:flex;flex-direction:column;align-items:center;text-align:center;gap:10px;padding:28px 24px}
.ctc-page .ctc-wpan li+li{border-top:1px solid var(--line)}
.ctc-page .ctc-wpan .ctc-ti{width:52px;height:52px;border-radius:50%;margin-bottom:4px}
.ctc-page .ctc-wpan p{font-size:15px;line-height:1.55;color:var(--ink);margin:0}
.ctc-page .ctc-pts ol{display:grid;grid-template-columns:minmax(0,1fr);gap:10px 0;padding-top:12px;padding-bottom:12px}
.ctc-page .ctc-pt{display:flex;align-items:flex-start;gap:12px;min-width:0;padding:0;border-radius:0;background:none}
.ctc-page .ctc-pt__n{flex:none;width:auto;height:auto;margin:0;border:0;border-radius:0;font:700 20px/1.1 var(--hf);color:#F3B14E}
@container ctc (min-width:560px){.ctc-page .ctc-wpan{grid-template-columns:repeat(2,minmax(0,1fr))}.ctc-page .ctc-wpan li:nth-child(2){border-top:0}.ctc-page .ctc-wpan li:nth-child(even){border-left:1px solid var(--line)}}
@container ctc (min-width:760px){.ctc-page .ctc-pts ol{grid-template-columns:repeat(3,minmax(0,1fr))}.ctc-page .ctc-pt{padding:0 22px}.ctc-page .ctc-pt:first-child{padding-left:0}.ctc-page .ctc-pt+.ctc-pt{border-left:1px solid rgba(255,255,255,.2)}}
@container ctc (min-width:900px){
.ctc-page .ctc-snap{grid-template-columns:minmax(0,46fr) minmax(0,54fr)}
.ctc-page .ctc-facts ul{grid-template-columns:repeat(4,minmax(0,1fr));justify-content:normal;column-gap:32px;row-gap:4px}
.ctc-page .ctc-facts .ctc-fact,.ctc-page .ctc-facts .ctc-fact:first-child{display:grid;grid-row:span 2;grid-template-rows:subgrid;row-gap:4px;padding:8px 0;border-left:0}
}
@container ctc (min-width:1000px){.ctc-page .ctc-wpan{grid-template-columns:repeat(4,minmax(0,1fr))}.ctc-page .ctc-wpan li+li{border-top:0;border-left:1px solid var(--line)}}
/* ---- Tweaks 7 follow-up: the hero facts strip as on the other domains (user: "Follow what the facts strip look like in other
   domains"): a full-width deep-green bar, 4 facts in one row, a solid colour icon tile left, white title and line, thin
   dividers; titles and lines on shared rows so a wrapped title never pushes its line out of line */
.ctc-page .ctc-facts{background:linear-gradient(100deg,#1A5650 0,var(--d) 45%,#0D332F 100%);border:0}
.ctc-page .ctc-facts ul{display:grid;grid-template-columns:minmax(0,1fr);gap:4px 24px;padding-top:16px;padding-bottom:16px}
.ctc-page .ctc-facts .ctc-fact,.ctc-page .ctc-facts .ctc-fact:first-child{display:grid;grid-template-columns:40px minmax(0,1fr);grid-template-rows:auto auto;column-gap:10px;row-gap:2px;align-items:start;padding:10px 0;border:0;border-radius:0;background:none;box-shadow:none}
.ctc-page .ctc-facts .ctc-fact>.ctc-ti{grid-row:1/3;align-self:center;display:flex;align-items:center;justify-content:center;width:40px;height:40px;padding:0;border-radius:14px;background:var(--cc);color:#fff}
.ctc-page .ctc-fact>.ctc-ti svg{width:21px;height:21px}
.ctc-page .ctc-fact b{display:block;align-self:end;font:700 14.5px/1.3 var(--bf);color:#fff;white-space:nowrap}
.ctc-page .ctc-facts .ctc-fact>span:not(.ctc-ti){display:block;padding-left:0;font-size:13px;line-height:1.35;color:rgba(255,255,255,.82);white-space:nowrap}
@container ctc (min-width:560px){.ctc-page .ctc-facts ul{grid-template-columns:repeat(2,minmax(0,1fr))}}
@container ctc (min-width:1080px){.ctc-page .ctc-facts ul{grid-template-columns:repeat(4,minmax(0,1fr));gap:0}.ctc-page .ctc-facts .ctc-fact,.ctc-page .ctc-facts .ctc-fact:first-child{grid-row:span 2;grid-template-rows:subgrid;row-gap:2px;padding:8px 12px}.ctc-page .ctc-facts .ctc-fact:first-child{padding-left:0}.ctc-page .ctc-facts .ctc-fact+.ctc-fact{border-left:1px solid rgba(255,255,255,.2)}}
@media (prefers-reduced-motion:reduce){.ctc-page .ctc-hover,.ctc-page .ctc-btn{transition:none}.ctc-page .ctc-btn:hover{transform:none}}
""".replace("@@FADE_HERO", smoother(10, 56)).replace("@@FADE_BLUR", smoother(0, 32)).replace("@@FADE_CTA", smoother(0, 55)).replace("@@HERO", HERO_URL)

# ---------------------------------------------------------------- 1 hero (no chips or handwritten line, Tweaks 1; lower, Tweaks 2)
hc = c["hero"]
H.append(f'''<section id="ctc-hero" class="ctc-section ctc-s-hero"><div class="ctc-hero__main"><div class="ctc-hero__blur" aria-hidden="true"></div>
<div class="ctc-wrap ctc-hero__copy"><div class="ctc-hero__inner"><p class="ctc-eyebrow">Corporate Training Course</p><h1>{E(TITLE)}</h1>
<p class="ctc-hero__sub">{E(hc["subtitle"])}</p><p class="ctc-hero__lead">{E(hc["description"])}</p>
<div class="ctc-btns">{btn("#ctc-enquire", "Enquire About This Course")}{btn(HUB, "Explore Corporate Courses", "out")}</div></div></div>
<div class="ctc-hero__media">{photo("IMG-01", hero=True, pos="58% 35%")}</div></div>
<div class="ctc-facts"><ul class="ctc-wrap">{"".join(f'<li class="ctc-fact {col(i)}">{ti(n)}<b>{E(t)}</b><span>{E(l)}</span></li>' for i, ((t, l), n) in enumerate(zip(L["hero_facts_short"], ["cal", "users", "target", "pin"])))}</ul></div>
</section>''')

def SKILL_PILLS(s):
    """The glance answer with its five skills as inline pills (Tweaks 5); the words are unchanged."""
    for i, k in enumerate(["critical thinking", "communication", "collaboration", "adaptability", "digital fluency"]):
        assert k in s, k
        s = s.replace(k, f'<mark class="ctc-sk {col(i)}">{k}</mark>', 1)
    return s
# ---------------------------------------------------------------- 2 glance (Tweaks 6): heading and lead left; one white fact card right (3 rows + fact chips)
g = c["glance"]
ROWS = [("target", "Focus", g["facts"]["focus"], "c-r"), ("users", "Designed for", g["facts"]["designed_for"], "c-p"), ("chart", "Outcomes", g["facts"]["outcomes"], "c-gr")]
CHIPS = [("cal", L["hero_facts"][0][0]), ("users", L["hero_facts"][1][0]), ("pin", L["hero_facts"][3][0])]
sec("glance", "mint", f'''<div class="ctc-snap"><div class="ctc-snap__l"><p class="ctc-eyebrow">{E(g["label"])}</p><h2 class="ctc-h2">{E(R(g["heading"]))}</h2><p class="ctc-lead__p">{E(g["intro"])} {E(g["answer"])}</p></div>
<div class="ctc-snap__r"><div class="ctc-snap__f">{"".join(f"<span>{I(n)}{E(t)}</span>" for n, t in CHIPS)}</div>
<ul>{"".join(f'<li class="{k}">{ti(n)}<div><small>{t}</small><p>{E(x)}</p></div></li>' for n, t, x, k in ROWS)}</ul></div></div>''')

# ---------------------------------------------------------------- 3 why (Tweaks 6): a centred header, the 4 points as one white panel of 4 columns
w = c["why"]
assert not any(p["national_goal"] for p in w["points"])
sec("why", "white", f'''{head("Why it matters in " + COUNTRY, w["heading"], w["intro"])}
<ul class="ctc-wpan">{"".join(f'<li class="{col(i)}">{ti(p["icon"])}<h3>{E(p["title"])}</h3><p>{E(p["line"])}</p></li>' for i, p in enumerate(w["points"]))}</ul>''')

# ---------------------------------------------------------------- 4 challenges (Tweaks 3): a red challenge panel and a green result panel, the capability between them, row by row
ch = c["challenges"]
CH_ICONS = ["swap", "chat", "users", "search", "bulb", "laptop"]
ARR = f'<i aria-hidden="true">{I("arrow")}</i>'
def cmp_row(i):
    return (f'<div class="ctc-cmp__l c-r">{ti(CH_ICONS[i])}<span>{E(ch["challenges"][i])}</span></div>'
            f'<div class="ctc-cmp__m">{ARR}<span class="ctc-cmp__s {col(i + 1)}">{E(ch["skills"][i])}</span>{ARR}</div>'
            f'<div class="ctc-cmp__r c-gr">{ti("tick")}<span>{E(ch["outcomes"][i])}</span></div>')
sec("challenges", "mint", f'''{head(ch["label"], ch["heading"], ch["intro"])}
<div class="ctc-cmp"><div class="ctc-cmp__l ctc-cmp__h c-r">{ti("alert")}<b>Common challenge</b></div><div class="ctc-cmp__m ctc-cmp__h"><b>Builds this capability</b></div><div class="ctc-cmp__r ctc-cmp__h c-gr">{ti("chart")}<b>Typical result</b></div>
{"".join(cmp_row(i) for i in range(6))}</div>''')

# ---------------------------------------------------------------- 5 outcomes (Tweaks 2: the banner is a statement line, not a band)
o = c["outcomes"]
sec("outcomes", "white", f'''{head("What participants will be better able to do", o["heading"], o["intro"])}
<div class="ctc-grid ctc-g3 ctc-ctr">{"".join(card(x["icon"], x["title"], x["line"], i) for i, x in enumerate(o["items"]))}</div>
<p class="ctc-state"><span>{E(o["banner"])}</span></p>''')

# ---------------------------------------------------------------- 6 apply (Tweaks 4): photo in the header row, the 8 situations as 4×2 cards (situation + the skills it calls on)
a = c["apply"]
sec("apply", "mint", f'''<div class="ctc-aphead">{head("Where these skills make a difference", a["heading"], a["intro"])}{photo("IMG-02", pos="50% 40%")}</div>
<div class="ctc-grid ctc-g4 ctc-apg">{"".join(card(x["icon"], x["label"], x["help"], i) for i, x in enumerate(a["areas"]))}</div>''')

# ---------------------------------------------------------------- 7 framework (Tweaks 4): a road of 5 round icon stops on one line, the words under each, no boxes
fw = c["framework"]
sec("framework", "white", f'''{head(fw["label"], fw["heading"], fw["intro"])}
<ol class="ctc-road">{"".join(f'<li class="{col(i)}">{ri(n)}<div><small>{i + 1:02d}</small><h3>{E(b["name"])}</h3><p>{E(b["line"])}</p></div></li>' for i, (b, n) in enumerate(zip(fw["blocks"], ["sprout", "users", "laptop", "puzzle", "trend"])))}</ol>''')

# ---------------------------------------------------------------- 8 curriculum: 10 modules = the agenda's sessions
cu = c["curriculum"]
MODS = cu["modules"]
assert len(MODS) == 10 and len(cu["lines"]) == 10
MOD_ICONS = ["sprout", "chat", "users", "bulb", "laptop", "swap", "spark", "globe", "heart", "clock"]
MOD_COL = ["r", "b", "gr", "g", "p", "tl", "r", "b", "gr", "g"]
sec("curriculum", "mint", f'''{head("Course curriculum", cu["heading"], cu["intro"])}
<ol class="ctc-mods">{"".join(f'<li class="ctc-card ctc-module ctc-hover c-{MOD_COL[i]}" data-module="{E(m)}">{ri(MOD_ICONS[i])}<small>{i + 1:02d}</small><h3>{E(m)}</h3><p>{E(cu["lines"][i])}</p></li>' for i, m in enumerate(MODS))}</ol>
{band("cal", cu["band"]["heading"], cu["band"]["line"], btn("#ctc-agenda", "View detailed agenda"))}''')

# ---------------------------------------------------------------- 9 scenarios: 2×2 cards left, photo right, the same height
sc = c["scenarios"]
sec("scenarios", "white", f'''{head("Real workplace scenarios", sc["heading"], sc["intro"])}
{split("IMG-03", '<div class="ctc-grid ctc-g2">' + "".join(f'<div class="ctc-card ctc-scen ctc-hover {col(i)}">{ti(n)}<h3>{E(x["title"])}</h3><p>{E(x["line"])}</p><em>{E(x["skill"])}</em></div>' for i, (x, n) in enumerate(zip(sc["cards"], ["users", "chat", "laptop", "puzzle"]))) + "</div>", "r", "50% 35%")}''')

# ---------------------------------------------------------------- 10 why choose: photo left, 6 reason cards 2×3 filling its height (one intro paragraph, Tweaks 2)
cho = L["choose"]
sec("choose", "mint", f'''{head(cho["label"], cho["heading"], cho["intro"][0])}
{split("IMG-04", '<div class="ctc-grid ctc-g2">' + "".join(card(n, t, l, i) for i, ((t, l), n) in enumerate(zip(cho["reasons"], ["pin", "gear", "chart", "star", "sliders", "handshake"]))) + "</div>", "l", "50% 45%")}''')

# ---------------------------------------------------------------- 11 audience: photo top right, two tinted panels, band
au = L["audience"]
def panel(k, icon, title, items, icons):
    return (f'<div class="ctc-panel {k}"><div class="ctc-panel__h">{ri(icon)}<h3 class="ctc-sf">{E(title)}</h3></div><ul>'
            + "".join(f'<li class="{col(j)}">{ti(n)}{E(t)}</li>' for j, (t, n) in enumerate(zip(items, icons))) + "</ul></div>")
sec("audience", "white", f'''<div class="ctc-audhead">{head(au["label"], au["heading"], au["intro"])}{photo("IMG-05", pos="50% 30%")}</div>
<div class="ctc-panels">{panel("c-gr", "tick", "Ideal for", au["ideal_for"], ["person", "sprout", "users", "network", "cap"])}{panel("c-r", "target", "You may also consider this course if you want to", c["audience"]["goals"], ["swap", "share", "layers", "laptop", "heart"])}</div>
{band("chat", au["band"]["heading"], au["band"]["line"], btn("#ctc-enquire", au["band"]["help"]))}''')

# ---------------------------------------------------------------- 12 prerequisites (Tweaks 2): tinted header, the short answer large, the line (Language card left out, A7)
pr = L["prereq"]
PQ_BIG = ["None required", "Foundation to intermediate", "Bring real examples"]   # said short from the live lines
sec("prereq", "mint", f'''{head(pr["label"], pr["heading"], pr["intro"])}
<div class="ctc-grid ctc-g3">{"".join(f'<div class="ctc-pq ctc-hover {col(i)}"><div class="ctc-pq__h">{ti(n)}<h3>{E(t)}</h3></div><div class="ctc-pq__b"><b>{E(big)}</b><p>{E(l)}</p></div></div>' for i, ((t, l), n, big) in enumerate(zip(pr["points"], ["doc", "person", "bulb"], PQ_BIG)))}</div>''')

# ---------------------------------------------------------------- 13 assessment: photo left, 4 numbered cards filling its height
s_ = L["assess"]
sec("assess", "white", f'''{head(s_["label"], s_["heading"], s_["intro"])}
{split("IMG-06", '<ol class="ctc-grid ctc-g2">' + "".join(card(n, t, l, i, "li", top=f'<small class="ctc-k">{i + 1:02d}</small>') for i, ((t, l), n) in enumerate(zip(s_["steps"], ["clipboard", "search", "sliders", "chart"]))) + "</ol>", "l", "45% 35%")}''')

# ---------------------------------------------------------------- 14 adapting for Taiwan: photo left, 2×2 cards filling its height
lo = L["local"]
sec("local", "mint", f'''{head(lo["label"], lo["heading"], lo["intro"])}
{split("IMG-07", '<div class="ctc-grid ctc-g2">' + "".join(card(n, t, l, i + 1) for i, ((t, l), n) in enumerate(zip(lo["points"], ["building", "handshake", "doc", "flag"]))) + "</div>", "l", "50% 45%")}''')

# ---------------------------------------------------------------- 15 customisation: one column card, 6 rows in 2 columns; banner → Customized page (U18)
cs = L["custom"]
sec("custom", "white", f'''{head(cs["label"], cs["heading"], cs["intro"])}
<div class="ctc-colc c-g"><div class="ctc-colc__h">{ri("gear")}<h3 class="ctc-sf">Customisation options</h3></div>
<ul class="ctc-rows ctc-rows--2">{"".join(f'<li>{ti(n)}<div><h3>{E(t)}</h3><p>{E(l)}</p></div></li>' for (t, l), n in zip(cs["options"], ["target", "building", "users", "monitor", "layers", "headset"]))}</ul></div>
{band("sliders", cs["banner"]["heading"], cs["banner"]["line"], btn(CUSTOMIZED, cs["banner"]["button"]))}''')

# ---------------------------------------------------------------- 16 formats: photo left, 3 formats + facilitator matching as row cards
fm = L["formats"]
FM = list(zip(fm["formats"], ["building", "monitor", "pin", "users"]))
sec("formats", "mint", f'''{head(fm["label"], fm["heading"], fm["intro"])}
{split("IMG-08", '<div class="ctc-grid">' + "".join(f'<div class="ctc-card ctc-hcard ctc-hover {"c-p ctc-hl" if i == 3 else col(i)}">{ti(n)}<div><h3>{E(t)}</h3><p>{E(l)}</p></div></div>' for i, ((t, l), n) in enumerate(FM)) + "</div>", "l", "50% 40%")}''')

# ---------------------------------------------------------------- 17 how participants learn: 5 cards in a row
le = L["learn"]
sec("learn", "white", f'''{head(le["label"], le["heading"], le["intro"])}
<ol class="ctc-grid ctc-g5 ctc-ctr">{"".join(card(n, t, l, i, "li") for i, ((t, l), n) in enumerate(zip(le["steps"], ["book", "eye", "play", "puzzle", "mirror"])))}</ol>''')

# ---------------------------------------------------------------- 18 agenda: rows stretched so both days fill the same height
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
        name, tag = (m, f"Module {k + 1:02d}") if m else (x["name"], "")
        if name.startswith("Scenario practice: "):
            name, tag = name[19].upper() + name[20:], "Scenario practice"
        tag = f'<small>{tag}</small>' if tag else ""
        out.append((mins(x["start"]), f'<div class="ctc-row" data-session="{E(m or x["name"])}"><time>{x["start"]} – {x["end"]}</time><div>{tag}{E(name)}</div></div>'))
    for n, s0, s1 in BREAKS:
        out.append((mins(s0), f'<div class="ctc-row ctc-row--brk{" ctc-row--lunch" if "Lunch" in n else ""}" data-break="{n}"><time>{s0} – {s1}</time><div>{n}</div></div>'))
    return "".join(r for _, r in sorted(out))
def day(n, d, k):
    return (f'<div class="ctc-day {k}"><div class="ctc-day__h">{ti("cal")}<div><h3 class="ctc-sf">Day {n}</h3><p>{E(d["title"])}</p></div></div>'
            f'<div class="ctc-rowh"><span>Time</span><span>Session</span></div><div class="ctc-rows2">{rows(d)}</div></div>')
_found = [module_of(x["name"])[1] for dk in ("day1", "day2") for x in ag[dk]["sessions"]]
assert [m for m in _found if m] == MODS, "every module is one agenda session, in order"
sec("agenda", "mint", f'''{head("Two-day course agenda", ag["heading"], ag["intro"])}
<div class="ctc-days">{day(1, ag["day1"], "c-t")}{day(2, ag["day2"], "c-b")}</div>
<div class="ctc-bar c-t">{ti("users")}<p>{E(ag["foot"])}</p></div>''')

# ---------------------------------------------------------------- 19 resources: photo in the header row, 5 cards, red notice
rs = L["resources"]
sec("resources", "white", f'''<div class="ctc-reshead">{head(rs["label"], rs["heading"], rs["intro"])}{photo("IMG-09", pos="50% 45%")}</div>
<ul class="ctc-grid ctc-g5 ctc-ctr">{"".join(card(n, t, l, i, "li") for i, ((t, l), n) in enumerate(zip(rs["items"], ["book", "clipboard", "laptop", "doc", "cert"])))}</ul>
<div class="ctc-notice c-r">{ti("alert")}<p>{E(rs["notice"])}</p></div>''')

# ---------------------------------------------------------------- 20 pricing (Tweaks 2: one price table; DOMAIN.md: USD, never invented)
p = L["pricing"]
PR_COL = ["c-t", "c-b", "c-g", "c-p"]
sec("pricing", "mint", f'''{head(p["label"], p["heading"], p["intro"])}
<div class="ctc-ptab">{"".join(f'<div class="ctc-price {k}"><div class="ctc-price__t">{ti(n_)}<h3 class="ctc-sf">{E(n)}</h3></div><p>{E(l)}</p><b><small>USD</small>{v}</b><span>{E(u)}</span></div>' for (n, u, l), v, n_, k in zip(p["formats"], PRICES, ["cup", "clock", "cal", "layers"], PR_COL))}</div>
{band("tag", "Group discounts up to 40%", p["discounts"], btn("#ctc-enquire", p["band"]["button"]))}''')

# ---------------------------------------------------------------- 21 evidence: photo left, 4 proof cards filling its height
ev = L["evidence"]
sec("evidence", "white", f'''{head(ev["label"], ev["heading"], ev["intro"])}
{split("IMG-10", '<div class="ctc-grid ctc-g2">' + "".join(card(n, t, l, i + 2) for i, ((t, l), n) in enumerate(zip(ev["points"], ["star", "gear", "chart", "handshake"]))) + "</div>", "l", "50% 45%")}''')

# ---------------------------------------------------------------- 22 reviews: real, word for word; logo (one equal box) + company, no course, no date
LOGOS = {"KJ FEM Pte. Ltd.": (150, 150), "Singapore University of Social Sciences": (297, 166), "Pulau Sambu Singapore Pte Ltd": (200, 62)}
def review(r):
    w_, h_ = LOGOS[r["company"]]
    return (f'<figure class="ctc-review ctc-hover c-t">{I("quote")}<blockquote>“{E(r["quote"])}”</blockquote><figcaption>'
            f'<span class="ctc-logo"><img src="{r["logo"]}" alt="{E(r["company"])} logo" width="{w_}" height="{h_}" loading="lazy" decoding="async"></span>'
            f'<cite>{E(r["company"])}</cite></figcaption></figure>')
assert len(c["reviews"]["items"]) == 3
sec("reviews", "mint", f'''<div class="ctc-top"><div class="ctc-head"><p class="ctc-eyebrow">In their own words</p><h2 class="ctc-h2">Real feedback. Real impact.</h2><p class="ctc-intro">Written feedback from people who have attended Knowles Training Institute courses, published word for word on our {kb.ext(REVIEWS, "reviews page")}.</p></div></div>
<div class="ctc-revs">{"".join(review(r) for r in c["reviews"]["items"])}</div>''')

# ---------------------------------------------------------------- 23 faq (3 course + 7 fixed, the live words)
def MAILTO(s):   # the address as a link (so "contact@knowlesti.sg." never reads as one address with its full stop)
    return s.replace("contact@knowlesti.sg", '<a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a>')
fq = [(x["q"], x["a"]) for x in c["faq"]["course_answers"]] + [tuple(x) for x in L["faq_fixed"]]
assert len(fq) == 10
def faq(n, q, an):
    return (f'<details class="ctc-faq" name="ctc-faq"><summary><b>{n}</b><span>{E(q)}</span>{I("down")}</summary>'
            f'<div class="ctc-faq__a"><p>{MAILTO(E(an))}</p></div></details>')
sec("faq", "white", f'''{head("Frequently asked questions", c["faq"]["heading"], c["faq"]["intro"])}
<div class="ctc-faqs"><div class="ctc-faqcol">{"".join(faq(i + 1, *fq[i]) for i in range(5))}</div><div class="ctc-faqcol">{"".join(faq(i + 1, *fq[i]) for i in range(5, 10))}</div></div>''')

# ---------------------------------------------------------------- 24 top 6 courses (Tweaks 4): 3 per row, rows aligned across the cards (subgrid), so every line starts level
co = c["courses"]
def course(i, x):
    return (f'<a class="ctc-crs ctc-hover {col(i)}" href="{x["url"]}" target="_blank" rel="noopener">'
            f'<div class="ctc-crs__top">{I(x["icon"])}{ti(x["icon"])}</div><h3>{E(x["title"])}</h3><p>{E(x["line"])}</p>'
            f'<span class="ctc-crs__go">View course{I("arrow")}</span></a>')
assert len(co["cards"]) == 6
sec("courses", "mint", f'''{head(co["label"], co["heading"], co["intro"])}
<div class="ctc-grid ctc-crsg">{"".join(course(i, x) for i, x in enumerate(co["cards"]))}</div>
{band("book", "Looking for something else?", f"Browse the full list of corporate training courses in {COUNTRY}.", btn(HUB, "Browse all courses"))}''')

# ---------------------------------------------------------------- 25 locations: a roomy region list beside the country's one map
lc = L["locations"]
assert [r for r, _ in lc["regions"]] == [r for r, _ in M.regions], "the live regions = the map's regions"
REG_COL = ["c-" + k for k in ROT]
sec("locations", "white", f'''<div class="ctc-loc"><div>{head(lc["label"], lc["heading"], lc["intro"])}
<ul class="ctc-reglist">{"".join(f'<li class="{REG_COL[i]}">{ti("pin")}<div><b>{E(r)}</b><span>{" · ".join(E(x) for x in cs_)}</span></div></li>' for i, (r, cs_) in enumerate(lc["regions"]))}</ul></div>
<div class="ctc-map">{M.svg()}</div></div>
<div class="ctc-sites"><h3>{E(lc["side"]["heading"])}</h3><ul>{"".join(f"<li>{I('tick')}<span>{E(t)}</span></li>" for t in lc["side"]["ticks"])}</ul></div>''')

# ---------------------------------------------------------------- 26 cta: deep green, IMG-11 fading in, a compact one-line numbered strip (U33; Tweaks 2)
ct, lct = c["cta"], L["cta"]
H.append(f'''<section id="ctc-cta" class="ctc-section ctc-s-cta">{photo("IMG-11", "ctc-cta__bg", pos="50% 40%")}<div class="ctc-wrap"><div class="ctc-cta__copy">
<p class="ctc-eyebrow">{E(lct["label"])}</p><h2 class="ctc-h2">{E(ct["heading"])}</h2><p class="ctc-intro">{E(ct["intro"])}</p>
<div class="ctc-btns">{btn("#ctc-enquire", lct["buttons"][0])}{btn(HUB, lct["buttons"][1], "ghost")}</div></div></div>
<div class="ctc-pts"><ol class="ctc-wrap">{"".join(f'<li class="ctc-pt"><span class="ctc-pt__n">{i + 1:02d}</span><div><b>{E(t)}</b><span>{E(l)}</span></div></li>' for i, (t, l) in enumerate(lct["points"]))}</ol></div></section>''')

# ---------------------------------------------------------------- 27 process (Tweaks 2): numbered stops on a rail, a card under each (U26)
po = L["process"]
sec("process", "white", f'''{head(po["label"], po["heading"], po["intro"])}
<ol class="ctc-tl">{"".join(f'<li class="{col(i)}"><span class="ctc-tl__n">{i + 1:02d}</span><div class="ctc-tl__c ctc-hover">{ti(n)}<h3>{E(t)}</h3><p>{E(l)}</p></div></li>' for i, ((t, l), n) in enumerate(zip(po["steps"], ["mail", "chat", "clipboard", "users", "trend"])))}</ol>''')

# ---------------------------------------------------------------- 28 enquire (Tweaks 2): our Forminator form + a contact card with the live page's Taichung photo, as tall as the form
en = L["enquire"]
CT_ICONS = {"Office": "building", "Phone": "phone", "Email": "mail", "Business hours": "clock"}
def contact(t, v):
    if t == "Phone":
        v = f'<a href="tel:{v.replace(" ", "")}">{E(v)}</a>'
    elif t == "Email":
        v = '<a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a><br>' + E(v[len("contact@knowlesti.sg. "):])
    else:
        v = E(v)
    return f'<li>{ti(CT_ICONS[t])}<div><h3>{E(t)}</h3><p>{v}</p></div></li>'
sec("enquire", "mint", f'''{head(en["label"], en["heading"], en["intro"])}
<div class="ctc-enq"><div class="ctc-fcard"><p class="ctc-eyebrow">Enquiry form</p><h3 class="ctc-sf">Tell us your training requirements.</h3><p>We reply within one working day.</p>
<div class="ctc-form">[forminator_form id="{FORM_ID}"]</div>
<p class="ctc-priv">We use your details only to respond to your enquiry. See our {kb.ext(SITE + "/privacy-policy/", "privacy policy")}.</p></div>
<div class="ctc-aside">{photo("IMG-12", pos="50% 45%")}<div class="ctc-aside__h">{ti("chat")}<h3 class="ctc-sf">Contact us</h3></div>
<ul class="ctc-contact">{"".join(contact(t, v) for t, v in en["contact"])}</ul>
<div class="ctc-aside__f">{ti("pin")}<div><b>{E(L["hero_facts"][3][0])}</b><span>{E(L["hero_facts"][3][1])}</span></div></div></div></div>''')

# ---------------------------------------------------------------- footer (shared/rules/footer.md): hub tabs (DOMAIN.md)
CATS = [("Leadership Training", HUB + S.tab("Leadership & Management")), ("Communication Skills", HUB + S.tab("Communication Skills")),
        ("Customer Service", HUB + S.tab("Customer Service")), ("Soft Skills", HUB + S.tab("Career Skills")),
        ("Problem Solving", HUB + S.tab("Problem Solving & Decision Making")), ("Teamwork and Collaboration", HUB + S.tab("Teamwork and Collaboration")),
        ("Personal Development", HUB + S.tab("Personal Development")), ("Conflict Resolution", HUB + S.tab("Conflict Resolution and Mediation"))]
H.append(ks.site_footer(X, S, CATS, customized=CUSTOMIZED))   # the Customized page is published (DOMAIN.md → URLs)

assert not any("ctc-hand" in x for x in H), "no handwritten lines (user, Tweaks 1)"
assert not any("ctc-stack" in x for x in H), "no stacked side labels (user, Tweaks 2)"
H = [re.sub(r">[^<]*", lambda m: m.group(0).replace("'", "’"), x) for x in H]   # typographic apostrophes in text only
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Merriweather:wght@700&display=swap" rel="stylesheet">\n')
CSS = (ks.base_css(X, D["VARS"], ROT, ("Inter", "Merriweather")) + CSS
       + ks.map_css(X, ROT, style=M.page.get("style")) + ks.footer_css(X, "var(--t)"))
n = ks.write_page(OUT, X, re.sub(r"\n+", "\n", CSS), H, ks.base_js(X), FONTS)
print(f"{OUT}: {n} bytes")
