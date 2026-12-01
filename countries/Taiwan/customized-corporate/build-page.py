#!/usr/bin/env python3
"""Taiwan · Customised Corporate Training: the first paste (Stage 2, 2026-12-01), special run on a draft test page.

  python3 -I countries/Taiwan/customized-corporate/build-page.py [out.html]
  (default out: shared/tools/.bridge/out/taiwan-customized-corporate.html: the first paste only, never the repo)

Started from products/customized-corporate/tools/starter-build.py. Words: the live page 82690 (live-page.html, word for word,
UK spelling) as section-map.md lays them out (approved 2026-12-01: Q1–8 defaults, Q9 our form 82723). Look: DESIGN.md (palette
from its Build values; Inter 800 headings, Caveat notes, pastel cards, mist washes). Site facts: ../DOMAIN.md. Techniques (not
the look) from the closest finished Customized builder (job.py names it): container queries, subgrid cards, D11 photo hiding, the enquiry panel, the
two-column FAQ. After the first save the website is the only copy: never re-paste this over a page that has had tweaks
(shared/PIPELINE.md → Saving).
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "shared", "tools"))
import kti_build as kb
import kti_starter as ks

OUT = sys.argv[1] if len(sys.argv) > 1 else ks.out_path(HERE)
S = kb.site(HERE)                     # countries/Taiwan/DOMAIN.md
D = kb.design(HERE)                   # DESIGN.md → Build values: VARS, ROT, CARDS
X = "ct"
COUNTRY = os.path.basename(os.path.dirname(HERE)).replace("-", " ")
SITE = S.url_site
UP = SITE + "/wp-content/uploads/"
COURSES = S.url("corporate training courses hub")
REVIEWS = S.url("reviews")
FORM_ID = S.number("customized form id")
ext = kb.ext
TONES = ["n", "t", "d", "c", "r", "o", "p", "gr", "sr"]          # every --tone this page uses (VARS keys)
MAPROT = ["t", "sr", "p", "gr", "o"]                               # the map's 5 regions: one colour each (pins + list)

# photos: slot → (path under uploads, Media ID, width, height, alt). The live page's own photos are kept (section map → Images);
# alt "" = still a stand-in for Stage 4, which checks they fit their slots (or swaps in new ones where an approved change needs it).
PHOTOS = {"IMG-01": ("2026/11/customized-corporate-training-taiwan-hero.webp", 82684, 1344, 896, ""),
          "IMG-02": ("2026/11/tailored-training-planning-taiwan.webp", 82687, 663, 994, ""),
          "IMG-03": ("2026/11/taipei-101-dusk.webp", 82688, 1344, 896, "")}

# ---------------------------------------------------------------- icons (24x24)
_D = 'fill="currentColor" stroke="none" opacity=".2"'
_S = 'fill="currentColor" stroke="none"'
LINE = {
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "check": '<path d="M5 12.5l4.5 4.5L19 7"/>',
 "plus": '<path d="M12 5v14M5 12h14"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 "lock": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>',
 "shield": '<path d="M12 3l7.5 3v5.5c0 4.6-3.2 8.2-7.5 9.5-4.3-1.3-7.5-4.9-7.5-9.5V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
 "list": '<path d="M6 3h8.5L19 7.5V20a1 1 0 0 1-1 1H6a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1z"/><path d="M14 3v5h5M8.5 12.5h7M8.5 16h4.5"/>',
 "book": '<path d="M2.5 5.5c3.5-1.3 6.7-1 9.5 1.2v13c-2.8-2.2-6-2.5-9.5-1.2zM21.5 5.5c-3.5-1.3-6.7-1-9.5 1.2v13c2.8-2.2 6-2.5 9.5-1.2z"/>',
 "slide": '<path d="M3 6h18M3 12h18M3 18h18"/><circle cx="8" cy="6" r="2.3" fill="var(--hole,#fff)"/><circle cx="15.5" cy="12" r="2.3" fill="var(--hole,#fff)"/><circle cx="10" cy="18" r="2.3" fill="var(--hole,#fff)"/>',
 "bulb": '<path d="M12 3a6 6 0 0 1 3.6 10.8c-.7.5-1.1 1.3-1.1 2.1v.6h-5v-.6c0-.8-.4-1.6-1.1-2.1A6 6 0 0 1 12 3zM9.5 19.5h5M10.5 22h3"/>',
 "office": f'<path {_D} d="M4 21V5.5A1.5 1.5 0 0 1 5.5 4h8A1.5 1.5 0 0 1 15 5.5V21z"/><path d="M4 21V5.5A1.5 1.5 0 0 1 5.5 4h8A1.5 1.5 0 0 1 15 5.5V21M15 9.5h3.5A1.5 1.5 0 0 1 20 11v10M2.5 21h19M7.5 8h1M10.5 8h1M7.5 11.5h1M10.5 11.5h1M8.3 21v-4.5h2.4V21"/>',
 "live": f'<rect {_D} x="3" y="4" width="18" height="12.5" rx="2"/><rect x="3" y="4" width="18" height="12.5" rx="2"/><path d="M12 16.5V20M8 20.5h8"/><path {_S} d="M10.3 7.6v5.3l4.6-2.65z"/>',
 "blend": f'<circle {_D} cx="9" cy="12" r="6.5"/><circle {_D} cx="15" cy="12" r="6.5"/><circle cx="9" cy="12" r="6.5"/><circle cx="15" cy="12" r="6.5"/>',
 "books": f'<rect {_D} x="5" y="9.5" width="15" height="5" rx="1.2"/><rect x="3" y="15" width="18" height="5" rx="1.2"/><rect x="5" y="9.5" width="15" height="5" rx="1.2"/><rect x="4" y="4" width="14" height="5" rx="1.2"/><path d="M6.5 17.5h4M8.5 12h4M7.5 6.5h3"/>',
 "tune": f'<path d="M6 4v16M12 4v16M18 4v16"/><circle {_S} cx="6" cy="14.5" r="2.7"/><circle {_S} cx="12" cy="8" r="2.7"/><circle {_S} cx="18" cy="16" r="2.7"/>',
 "summit": f'<path {_D} d="M2.5 20l6.5-10 3.8 5.6 2.4-3.3L21.5 20z"/><path d="M2.5 20l6.5-10 3.8 5.6 2.4-3.3L21.5 20zM9 10V3.5"/><path {_S} d="M9 3.5l5 1.8-5 1.9z"/>',
 "chat2": f'<path {_D} d="M5.5 4h9A1.5 1.5 0 0 1 16 5.5v6a1.5 1.5 0 0 1-1.5 1.5H9.5L6 16v-3h-.5A1.5 1.5 0 0 1 4 11.5v-6A1.5 1.5 0 0 1 5.5 4z"/><path d="M5.5 4h9A1.5 1.5 0 0 1 16 5.5v6a1.5 1.5 0 0 1-1.5 1.5H9.5L6 16v-3h-.5A1.5 1.5 0 0 1 4 11.5v-6A1.5 1.5 0 0 1 5.5 4zM18.5 8.5A1.5 1.5 0 0 1 20 10v5.5a1.5 1.5 0 0 1-1.5 1.5H18v3l-3.5-3H11a1.5 1.5 0 0 1-1.5-1.5"/>',
 "pair": f'<path {_D} d="M2.5 20c0-3.3 2-5.5 4.8-5.5s4.8 2.2 4.8 5.5zM11.9 20c0-3.3 2-5.5 4.8-5.5s4.8 2.2 4.8 5.5z"/><circle cx="7.3" cy="8.5" r="2.8"/><circle cx="16.7" cy="8.5" r="2.8"/><path d="M2.5 20c0-3.3 2-5.5 4.8-5.5s4.8 2.2 4.8 5.5M11.9 20c0-3.3 2-5.5 4.8-5.5s4.8 2.2 4.8 5.5"/>',
 "growth": f'<path {_D} d="M3 20v-6l5-4 4 3 7.5-7.5V20z"/><path d="M3 14l5-4 4 3 7.5-7.5M15 5.5h4.5V10M3 20h18"/>',
 "headset": f'<path d="M4.5 13.5V12a7.5 7.5 0 0 1 15 0v1.5M19 18.5c0 1.7-2 2.7-5 2.7"/><rect {_D} x="3" y="12.5" width="4.5" height="6.5" rx="1.6"/><rect {_D} x="16.5" y="12.5" width="4.5" height="6.5" rx="1.6"/><rect x="3" y="12.5" width="4.5" height="6.5" rx="1.6"/><rect x="16.5" y="12.5" width="4.5" height="6.5" rx="1.6"/><circle {_S} cx="13" cy="21.2" r="1.3"/>',
 "puzzle": f'<path {_D} d="M4 8h4a2 2 0 1 1 4 0h4v4a2 2 0 1 1 0 4v4H4z"/><path d="M4 8h4a2 2 0 1 1 4 0h4v4a2 2 0 1 1 0 4v4H4z"/>',
 "sprout": f'<path {_D} d="M12 13.5c0-4.6-3-7.3-8-7.3 0 4.6 3 7.3 8 7.3zM12 11c0-3.6 2.6-6.2 7.5-6.2 0 3.6-2.6 6.2-7.5 6.2z"/><path d="M12 13.5c0-4.6-3-7.3-8-7.3 0 4.6 3 7.3 8 7.3zM12 11c0-3.6 2.6-6.2 7.5-6.2 0 3.6-2.6 6.2-7.5 6.2zM12 21V11M7.5 21h9"/>',
 "tiles": f'<rect {_S} x="3.5" y="3.5" width="7" height="7" rx="2"/><rect x="13.5" y="3.5" width="7" height="7" rx="2"/><rect x="3.5" y="13.5" width="7" height="7" rx="2"/><rect {_D} x="13.5" y="13.5" width="7" height="7" rx="2"/><rect x="13.5" y="13.5" width="7" height="7" rx="2"/>',
 "pins": f'<path {_D} d="M7.5 14s-4.5-4.2-4.5-7.5a4.5 4.5 0 0 1 9 0C12 9.8 7.5 14 7.5 14z"/><path d="M7.5 14s-4.5-4.2-4.5-7.5a4.5 4.5 0 0 1 9 0C12 9.8 7.5 14 7.5 14zM16.5 21s-4-3.8-4-6.8a4 4 0 0 1 8 0c0 3-4 6.8-4 6.8z"/><circle {_S} cx="7.5" cy="6.5" r="1.5"/><circle {_S} cx="16.5" cy="14.2" r="1.3"/>',
 "layers": f'<path {_D} d="M12 3.5l9 4.5-9 4.5-9-4.5z"/><path d="M12 3.5l9 4.5-9 4.5-9-4.5zM3 12l9 4.5 9-4.5M3 16l9 4.5 9-4.5"/>',
 "flag": f'<path {_D} d="M5 4h11l-2 4 2 4H5z"/><path d="M5 21V4h11l-2 4 2 4H5"/>',
}
FILL = {   # solid icons, as the mock-up's (white glyphs on a filled circle, or glyphs in the card's colour)
 "doc": '<path fill="currentColor" d="M6.5 2h8l5 5v13.5a1.5 1.5 0 0 1-1.5 1.5H6.5A1.5 1.5 0 0 1 5 20.5v-17A1.5 1.5 0 0 1 6.5 2z"/><path d="M14.5 2v5h5" fill="none" stroke="var(--hole,#fff)" stroke-width="1.2"/><path d="M8 11.5h8M8 14.5h8M8 17.5h5" stroke="var(--hole,#fff)" stroke-width="1.5" stroke-linecap="round"/>',
 "send": '<path fill="currentColor" d="M21.5 2.5L2.5 10.3l7 2.7 2.7 7z"/><path d="M9.5 13l12-10.5" stroke="var(--hole,#fff)" stroke-width="1.4"/>',
 "chat": '<path fill="currentColor" d="M12 2.5c5.5 0 10 3.5 10 8s-4.5 8-10 8c-.9 0-1.8-.1-2.6-.3L5 21.3l.4-4.4C3.3 15.4 2 13.1 2 10.5c0-4.5 4.5-8 10-8z"/><g fill="var(--hole,#fff)"><circle cx="7.7" cy="10.5" r="1.3"/><circle cx="12" cy="10.5" r="1.3"/><circle cx="16.3" cy="10.5" r="1.3"/></g>',
 "target": '<circle cx="12" cy="12" r="10" fill="currentColor"/><circle cx="12" cy="12" r="7" fill="var(--hole,#fff)"/><circle cx="12" cy="12" r="4.4" fill="currentColor"/><circle cx="12" cy="12" r="1.8" fill="var(--hole,#fff)"/>',
 "building": '<path fill="currentColor" d="M4 22V4.5A1.5 1.5 0 0 1 5.5 3h9A1.5 1.5 0 0 1 16 4.5V22zM16 9h3.5A1.5 1.5 0 0 1 21 10.5V22h-5z"/><g fill="var(--hole,#fff)"><rect x="7" y="6" width="2" height="2"/><rect x="11" y="6" width="2" height="2"/><rect x="7" y="10" width="2" height="2"/><rect x="11" y="10" width="2" height="2"/><rect x="7" y="14" width="2" height="2"/><rect x="11" y="14" width="2" height="2"/><rect x="8.5" y="18" width="3" height="4"/></g>',
 "team": '<g fill="currentColor"><circle cx="12" cy="6.5" r="3.3"/><circle cx="4.8" cy="8.8" r="2.3"/><circle cx="19.2" cy="8.8" r="2.3"/><path d="M6.3 19.5c0-4 2.3-7 5.7-7s5.7 3 5.7 7z"/><path d="M1 18c0-3 1.3-5.2 3.8-5.2.8 0 1.5.2 2 .6C5.5 14.7 4.9 16.3 4.8 18zM23 18c0-3-1.3-5.2-3.8-5.2-.8 0-1.5.2-2 .6 1.3 1.3 1.9 2.9 2 4.6z"/></g>',
 "person": '<g fill="currentColor"><circle cx="12" cy="7" r="4.2"/><path d="M4 21c0-5 3-8 8-8s8 3 8 8z"/></g>',
 "clockf": '<circle cx="12" cy="12" r="10" fill="currentColor"/><circle cx="12" cy="12" r="7.3" fill="var(--hole,#fff)"/><path d="M12 7.5V12l3 2" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
 "tree": '<g fill="currentColor"><circle cx="12" cy="4.8" r="2.8"/><circle cx="5" cy="19" r="2.8"/><circle cx="19" cy="19" r="2.8"/></g><path d="M12 7.6v4.6M5 16.2v-4h14v4" fill="none" stroke="currentColor" stroke-width="2"/>',
 "quote": '<path fill="currentColor" d="M3 19v-6c0-5 2.5-8.2 7-9.5l.8 1.9C8.2 6.5 7 8.4 6.9 11H10v8zm11 0v-6c0-5 2.5-8.2 7-9.5l.8 1.9c-2.6 1.1-3.8 3-3.9 5.6H21v8z"/>',
 "pin": '<path fill="currentColor" d="M12 22s-7.5-6.6-7.5-12a7.5 7.5 0 0 1 15 0c0 5.4-7.5 12-7.5 12z"/><circle cx="12" cy="10" r="2.7" fill="#fff"/>',
}
I = kb.icons(LINE, FILL)

# the hero photo's fade (U27): a smootherstep S-curve in 14 stops, transparent at 0, solid at 55% of the photo's width
FADE = "linear-gradient(90deg,transparent 0%,rgba(0,0,0,.004) 4.2%,rgba(0,0,0,.029) 8.5%,rgba(0,0,0,.084) 12.7%,rgba(0,0,0,.173) 16.9%,rgba(0,0,0,.291) 21.2%,rgba(0,0,0,.428) 25.4%,rgba(0,0,0,.572) 29.6%,rgba(0,0,0,.709) 33.8%,rgba(0,0,0,.827) 38.1%,rgba(0,0,0,.916) 42.3%,rgba(0,0,0,.971) 46.5%,rgba(0,0,0,.996) 50.8%,#000 55%)"
FADE_UP = FADE.replace("90deg", "180deg")

# ---------------------------------------------------------------- CSS (on top of kti_starter's base; every rule is .ct-page …)
CSS = r"""
.ct-page{--pad:64px;--line:#DCE7E5;--gut:max(32px,calc((100cqi - 1200px)/2 + 32px));--wash:radial-gradient(55% 70% at 100% 0%,color-mix(in srgb,var(--mist) 85%,transparent) 0%,transparent 70%);
 container:ct / inline-size;background:var(--bg);font-size:17px;line-height:1.6;overflow-x:clip;-webkit-font-smoothing:antialiased}
html:has(.ct-page){scroll-behavior:smooth}
body:has(.ct-page) #main{padding:0!important}
.ct-page h1,.ct-page h2{font-weight:800;letter-spacing:-.03em;line-height:1.05}
.ct-page h3{font-weight:700;letter-spacing:-.01em}
.ct-page cite,.ct-page blockquote{font-style:normal}
.ct-page p{text-wrap:pretty}
.ct-page .ct-section{padding:var(--pad) 0;scroll-margin-top:80px}
.ct-page .ct-wrap{position:relative;z-index:1}
.ct-page .ct-washed{background:var(--wash),var(--bg)}
.ct-page .ct-mint{background:linear-gradient(180deg,var(--mint) 0%,#F1FAF8 100%)}
@@TONES
.ct-page .ct-head{max-width:860px;margin-bottom:34px}
.ct-page .ct-eyebrow{font-size:12.5px;font-weight:600;letter-spacing:.22em;line-height:1.4;color:var(--t);margin:0 0 10px}
.ct-page .ct-h2{font-size:clamp(30px,3.9cqi,46px)!important;margin-bottom:0;text-wrap:balance}
.ct-page .ct-intro{font-size:18px;max-width:760px;margin:14px 0 0;color:var(--ink)}
.ct-page .ct-headrow{display:flex;justify-content:space-between;align-items:flex-start;gap:20px 40px}
.ct-page .ct-headrow .ct-head{flex:1 1 auto}
/* handwritten line (Caveat, U21: sections 1 · 5 · 8 · 11) */
.ct-page .ct-hand{flex:none;margin:4px 18px 0 0;transform:rotate(-6deg);font:500 29px/1.08 Caveat,cursive!important;color:var(--n);text-align:center}
.ct-page .ct-hand span{display:block}
.ct-page .ct-hand::after{content:"";display:block;width:86px;height:2px;margin:8px auto 0;border-radius:2px;background:var(--t);opacity:.55}
/* buttons (no arrows in the hero and CTA, U32) */
.ct-page .ct-btns{display:flex;gap:14px;flex-wrap:wrap}
.ct-page .ct-btn{justify-content:center;min-height:54px;padding:2px 26px 0;border-radius:10px;font-weight:600;font-size:16.5px;line-height:1.2;white-space:nowrap;border:2px solid transparent;transition:background .25s,border-color .25s,color .25s,transform .25s}
.ct-page .ct-btn:hover{transform:translateY(-2px)}
.ct-page .ct-btn--c{background:var(--c);color:#fff!important;box-shadow:0 12px 24px -14px color-mix(in srgb,var(--c) 80%,transparent)}
.ct-page .ct-btn--c:hover{background:#A82620}
.ct-page .ct-btn--o{background:#fff;color:var(--n)!important;border-color:var(--n)}
.ct-page .ct-btn--o:hover{background:var(--n);color:#fff!important}
.ct-page .ct-btn--line{background:transparent;color:#fff!important;border-color:rgba(255,255,255,.9)}
.ct-page .ct-btn--line:hover{background:#fff;color:var(--n)!important}
.ct-page .ct-hover{transition:transform .35s cubic-bezier(.2,.7,.2,1),box-shadow .35s cubic-bezier(.2,.7,.2,1)}
.ct-page .ct-dot{flex:none;display:flex;align-items:center;justify-content:center;border-radius:50%;background:var(--tone);color:#fff;--hole:var(--tone)}
.ct-page .ct-dot svg{width:52%;height:52%}

/* 1 HERO (T1 §01): copy left, the photo right fading into the page on its left edge (U27), the hand line under the buttons */
.ct-page #ct-hero{padding:0;background:radial-gradient(70% 90% at 0% 0%,#fff 0%,transparent 70%),var(--wash),var(--bg)}
.ct-page .ct-hero{--f:clamp(38px,4.3cqi,60px);position:relative;display:flex;align-items:center;min-height:clamp(480px,42cqi,600px)}
.ct-page .ct-hero__panel{position:relative;z-index:1;width:58%;padding:56px 0 104px var(--gut)}
.ct-page .ct-hero h1{font-size:var(--f)!important;max-width:11em;margin-bottom:18px;text-wrap:balance}
.ct-page .ct-hero__sub{color:var(--n);font-weight:600;font-size:clamp(18.5px,1.8cqi,21px);line-height:1.4;max-width:560px;margin:0 0 10px}
.ct-page .ct-hero__lead{font-size:17.5px;max-width:540px;margin:0 0 28px}
.ct-page .ct-hero .ct-hand{display:inline-block;margin:26px 0 0 6px;text-align:left}
.ct-page .ct-hero .ct-hand::after{margin-left:24px}
.ct-page .ct-hero__photo{position:absolute;top:0;right:0;bottom:0;left:42%;-webkit-mask-image:@@FADE;mask-image:@@FADE}
.ct-page .ct-hero__photo .ct-img{height:100%;border-radius:0}
/* 2 FORMATS: a white rounded card overlapping the hero's foot, five facts with teal circle icons and thin dividers, 3 + 2 (U30: no wrapping; five across never fit the 1200px column) */
.ct-page #ct-formats{padding:0;background:transparent;z-index:2}
.ct-page .ct-strip{position:relative;margin-top:-58px;display:grid;grid-template-columns:repeat(6,minmax(0,1fr));row-gap:14px;background:#fff;border:1px solid var(--line);border-radius:18px;padding:18px 26px;box-shadow:0 24px 46px -30px rgba(5,21,61,.38)}
.ct-page .ct-strip li{display:flex;align-items:center;gap:12px;padding:4px 20px;border-left:1px solid var(--line);font-weight:600;font-size:15.5px;line-height:1.3;color:var(--n);white-space:nowrap}
.ct-page .ct-strip li:first-child{border-left:0;padding-left:0}
.ct-page .ct-strip li:last-child{padding-right:0}
.ct-page .ct-strip li{grid-column:span 2}
.ct-page .ct-strip li:nth-child(n+4){grid-column:span 3}
.ct-page .ct-strip li:nth-child(4){border-left:0;padding-left:0}
.ct-page .ct-strip li:nth-child(3){padding-right:0}
.ct-page .ct-strip .ct-dot{width:46px;height:46px}
.ct-page .ct-strip .ct-dot svg{width:25px;height:25px}

/* 3 WHY (T1 §02 left, full width): four pastel speech bubbles with a big quote mark; three tinted promise rows with solid icons */
.ct-page #ct-why{padding-top:calc(var(--pad) + 8px)}
.ct-page .ct-quotes{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}
.ct-page .ct-quote{position:relative;margin:0 0 14px;border-radius:16px;background:var(--bgc);padding:22px 22px 26px}
.ct-page .ct-quote::after{content:"";position:absolute;left:30px;bottom:-13px;width:26px;height:26px;background:var(--bgc);clip-path:polygon(0 0,100% 0,0 100%)}
.ct-page .ct-quote svg{width:34px;height:34px;color:var(--tone);margin-bottom:10px}
.ct-page .ct-quote blockquote{font-size:17.5px;line-height:1.5;color:var(--n)}
.ct-page .ct-promises{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:26px}
.ct-page .ct-promise{display:grid;grid-template-columns:56px minmax(0,1fr);gap:16px;align-items:start;background:var(--bgc);border:1px solid color-mix(in srgb,var(--tone) 18%,transparent);border-radius:16px;padding:22px 22px 22px 20px}
.ct-page .ct-promise .ct-dot{width:56px;height:56px}
.ct-page .ct-promise h3{font-size:19px;line-height:1.25;margin:4px 0 6px}
.ct-page .ct-promise p{font-size:16px;line-height:1.5}

/* 4 ENQUIRY: the white form card (heading inside, T1 §02 right) + the deep-teal solid panel beside it, as tall as the card (U28) */
.ct-page .ct-enq{display:grid;grid-template-columns:minmax(0,1.45fr) minmax(0,1fr);gap:24px;align-items:stretch}
.ct-page .ct-formcard{background:#fff;border:1px solid var(--line);border-radius:20px;box-shadow:0 30px 60px -38px rgba(5,21,61,.45);padding:34px 36px 30px}
.ct-page .ct-formcard .ct-head{margin-bottom:24px}
.ct-page .ct-formcard .ct-h2{font-size:clamp(28px,3cqi,38px)!important}
.ct-page .ct-formcard .ct-intro{font-size:17px}
.ct-page .ct-panel{display:flex;flex-direction:column;justify-content:space-between;gap:20px;background:linear-gradient(160deg,var(--d) 0%,#044A52 100%);color:#fff;border-radius:20px;padding:34px 30px}
.ct-page .ct-panel h3{color:#fff;font-size:22px;line-height:1.25}
.ct-page .ct-panel ul{flex:1;display:flex;flex-direction:column;justify-content:space-evenly}
.ct-page .ct-panel li{display:grid;grid-template-columns:48px minmax(0,1fr);gap:16px;align-items:start;padding:16px 0;border-top:1px solid rgba(255,255,255,.16)}
.ct-page .ct-panel li:first-child{border-top:0}
.ct-page .ct-panel li i{width:48px;height:48px;border-radius:50%;background:rgba(255,255,255,.12);color:#9FE3DF;display:flex;align-items:center;justify-content:center}
.ct-page .ct-panel li i svg{width:23px;height:23px}
.ct-page .ct-panel h4{color:#fff;font-size:17.5px;line-height:1.3;margin:2px 0 4px}
.ct-page .ct-panel p{color:rgba(255,255,255,.84);font-size:15.5px;line-height:1.5;margin:0}
.ct-page .ct-panel a{color:#fff!important;font-weight:600;border-bottom:1px solid rgba(255,255,255,.5);overflow-wrap:anywhere}
.ct-page .ct-formnote{display:flex;gap:8px;align-items:flex-start;font-size:14px;line-height:1.5;color:var(--mut);margin:16px 0 0}
.ct-page .ct-formnote svg{flex:0 0 16px;width:16px;height:16px;margin-top:2px;color:var(--t)}
.ct-page .ct-formnote a{color:var(--t)!important;border-bottom:1px solid currentColor}
/* Forminator (our Customized form) */
.ct-page .ct-form{container:ctf / inline-size}
.ct-page .ct-form .forminator-ui.forminator-custom-form{margin:0!important;padding:0!important;background:none!important;border:0!important;display:grid!important;grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:16px}
.ct-page .ct-form .forminator-ui.forminator-custom-form>*{grid-column:1/-1}
.ct-page .ct-form .forminator-ui.forminator-custom-form>.forminator-row{margin:0 0 16px!important;gap:16px}
.ct-page .ct-form .forminator-ui.forminator-custom-form>.forminator-row>.forminator-col{padding:0!important}
.ct-page .ct-form .forminator-ui.forminator-custom-form>.forminator-row-last{margin-bottom:0!important}
.ct-page .ct-form .forminator-ui .forminator-row:has(#name-1),.ct-page .ct-form .forminator-ui .forminator-row:has(#email-1){display:contents!important}
.ct-page .ct-form .forminator-ui #name-1,.ct-page .ct-form .forminator-ui #phone-1,.ct-page .ct-form .forminator-ui #email-1,.ct-page .ct-form .forminator-ui #text-1{grid-column:auto;min-width:0;padding:0!important;margin:0 0 16px!important}
@container ctf (max-width:420px){.ct-page .ct-form .forminator-ui.forminator-custom-form{grid-template-columns:minmax(0,1fr)}}
.ct-page .ct-form .forminator-ui .forminator-label{display:block!important;font-size:14.5px!important;font-weight:600!important;color:var(--n)!important;margin:0 0 6px!important;font-family:var(--bf)!important}
.ct-page .ct-form .forminator-ui .forminator-required{color:var(--r)!important}
.ct-page .ct-form .forminator-ui input.forminator-input,.ct-page .ct-form .forminator-ui textarea.forminator-textarea,.ct-page .ct-form .forminator-ui .select2-selection{width:100%!important;height:48px!important;border:1px solid #CFDCDA!important;border-radius:10px!important;background:#fff!important;padding:2px 14px 0!important;font-size:15.5px!important;color:var(--n)!important;font-family:var(--bf)!important;box-shadow:none!important}
.ct-page .ct-form .forminator-ui textarea.forminator-textarea{height:auto!important;min-height:120px!important;padding:12px 14px!important}
.ct-page .ct-form .forminator-ui input.forminator-input:focus,.ct-page .ct-form .forminator-ui textarea.forminator-textarea:focus{border-color:var(--t)!important;box-shadow:0 0 0 3px rgba(4,126,129,.16)!important;outline:0!important}
.ct-page .ct-form .forminator-ui .iti{display:block!important;width:100%!important}
.ct-page .ct-form .forminator-ui .iti input[type=text],.ct-page .ct-form .forminator-ui .iti input[type=tel]{padding-left:92px!important}
.ct-page .ct-form .forminator-ui .forminator-checkbox-box{border-color:var(--t)!important}
.ct-page .ct-form .forminator-ui .forminator-checkbox__label,.ct-page .ct-form .forminator-ui .forminator-consent__label{font-family:var(--bf)!important}
.ct-page .ct-form .forminator-ui .forminator-button-submit{display:flex!important;align-items:center;justify-content:center;width:100%!important;height:54px!important;background:var(--c)!important;color:#fff!important;border:0!important;border-radius:10px!important;font-size:17.5px!important;font-weight:600!important;font-family:var(--bf)!important;transition:background .25s}
.ct-page .ct-form .forminator-ui .forminator-button-submit:hover{background:#A82620!important}
.ct-page .ct-form .forminator-module-edit-link{display:none!important}
.ct-page .ct-form .forminator-ui .forminator-field-textarea .forminator-description{display:none!important}
.ct-page .ct-form .forminator-g-recaptcha iframe{width:304px!important;max-width:none!important}
@container ctf (max-width:303px){.ct-page .ct-form .forminator-g-recaptcha{transform:scale(.8);transform-origin:0 0;width:243px!important;height:63px!important;overflow:visible!important}}

/* 5 APPROACH (T2 §01–02): three tinted cards, a round number badge and a line icon in the card's colour */
.ct-page .ct-ways{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.ct-page .ct-way{background:var(--bgc);border:1px solid color-mix(in srgb,var(--tone) 18%,transparent);border-radius:18px;padding:26px 26px 28px}
.ct-page .ct-way__top{display:flex;align-items:center;gap:16px;margin-bottom:18px}
.ct-page .ct-way__n{width:46px;height:46px;border-radius:50%;background:color-mix(in srgb,var(--tone) 18%,#fff);color:var(--tone);display:flex;align-items:center;justify-content:center;font-weight:800;font-size:18px}
.ct-page .ct-way__top svg{width:44px;height:44px;color:var(--tone);stroke-width:1.7}
.ct-page .ct-way h3{font-size:21px;line-height:1.25;margin-bottom:8px}
.ct-page .ct-way p{font-size:16.5px;line-height:1.55}
/* 6 FIT (T2 §02): the photo left, as tall as the 2 × 3 grid of white icon cards (U13) */
.ct-page .ct-fit{display:grid;grid-template-columns:minmax(0,44fr) minmax(0,56fr);gap:20px;align-items:stretch}
.ct-page .ct-fit__photo{position:relative;min-height:100%;border-radius:18px;overflow:hidden}
.ct-page .ct-fit__photo .ct-img{position:absolute;inset:0;border-radius:0}
.ct-page .ct-fitgrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-auto-rows:1fr;gap:14px}
.ct-page .ct-fititem{display:grid;grid-template-columns:40px minmax(0,1fr);gap:14px;align-items:start;background:#fff;border:1px solid var(--line);border-radius:14px;padding:20px 20px 20px 18px}
.ct-page .ct-fititem>svg{width:40px;height:40px;color:var(--tone);--hole:#fff}
.ct-page .ct-fititem h3{font-size:17.5px;line-height:1.25;margin:2px 0 5px}
.ct-page .ct-fititem p{font-size:15.5px;line-height:1.5}
/* 7 JOURNEY (T2 §03): four steps in a row, a solid numbered circle, STEP 0n, name and line; thin teal arrows on their own rail (U26) */
.ct-page .ct-steps{display:grid;grid-template-columns:minmax(0,1fr) 44px minmax(0,1fr) 44px minmax(0,1fr) 44px minmax(0,1fr);column-gap:14px;align-items:start}
.ct-page .ct-step{display:grid;grid-template-columns:minmax(0,1fr);gap:16px;align-items:start}
.ct-page .ct-step .ct-dot{width:60px;height:60px;font-weight:800;font-size:21px;letter-spacing:-.01em}
.ct-page .ct-step small{display:block;font-size:12.5px;font-weight:700;letter-spacing:.16em;color:var(--tone);margin:0 0 4px}
.ct-page .ct-step h3{font-size:18.5px;line-height:1.25;margin-bottom:6px}
.ct-page .ct-step p{font-size:15.5px;line-height:1.5}
.ct-page .ct-arrow{margin-top:20px;color:var(--t)}
.ct-page .ct-arrow svg{width:44px;height:20px}
/* 8 TOPICS (T3 §01): 4 × 2 white tiles with icon art (no photos), a side panel of other topics and the course-hub card */
.ct-page .ct-topics{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:20px;align-items:start}
.ct-page .ct-topicgrid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}
.ct-page .ct-topic{display:flex;flex-direction:column;background:#fff;border:1px solid var(--line);border-radius:14px;overflow:hidden;color:var(--n)!important}
.ct-page .ct-topic__art{flex:none;display:flex;align-items:center;justify-content:center;height:96px;color:var(--tone);background:color-mix(in srgb,var(--tone) 11%,#fff)}
.ct-page .ct-topic__art svg{width:50px;height:50px;stroke-width:1.5;transition:transform .35s cubic-bezier(.2,.7,.2,1)}
.ct-page .ct-topic:hover .ct-topic__art svg{transform:scale(1.08)}
.ct-page .ct-topic__body{flex:1;padding:14px 16px 16px;text-align:center}
.ct-page .ct-topic h3{font-size:16.5px;line-height:1.25;margin-bottom:5px}
.ct-page .ct-topic__body span{display:block;font-size:14.5px;line-height:1.45;color:var(--mut)}
.ct-page .ct-side{display:flex;flex-direction:column;gap:14px}
.ct-page .ct-other{background:#fff;border:1px solid var(--line);border-radius:14px;padding:20px 20px 14px}
.ct-page .ct-other h3{font-size:17.5px;margin-bottom:10px}
.ct-page .ct-other li a{display:flex;align-items:center;gap:10px;padding:7px 0;font-size:15.5px;color:var(--ink)!important;transition:color .2s}
.ct-page .ct-other li a:hover{color:var(--t)!important}
.ct-page .ct-other li svg{flex:none;width:18px;height:18px;padding:3px;border-radius:50%;background:var(--t);color:#fff;stroke-width:3}
.ct-page .ct-hubcard{display:grid;grid-template-columns:44px minmax(0,1fr);gap:14px;align-items:center;background:var(--mist);border:1px solid color-mix(in srgb,var(--t) 22%,transparent);border-radius:14px;padding:18px;color:var(--n)!important}
.ct-page .ct-hubcard svg{width:44px;height:44px;color:var(--t);--hole:var(--mist)}
.ct-page .ct-hubcard b{display:block;font-size:16.5px;line-height:1.3}
.ct-page .ct-hubcard span{display:block;font-size:14.5px;line-height:1.4;color:var(--ink)}
/* 9 LOCATIONS (T3 §02): heading, planning options, how we deliver and the region list left; the floating map right (no card) */
.ct-page .ct-loc{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:28px 40px;align-items:center}
.ct-page .ct-loc .ct-head{margin-bottom:24px}
.ct-page .ct-plans{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.ct-page .ct-plan{display:grid;grid-template-columns:40px minmax(0,1fr);gap:12px;align-items:center;background:var(--mint);border:1px solid color-mix(in srgb,var(--t) 16%,transparent);border-radius:12px;padding:12px 14px}
.ct-page .ct-plan svg{width:40px;height:40px;padding:8px;border-radius:50%;background:#fff;color:var(--t)}
.ct-page .ct-plan b{display:block;font-size:16px;line-height:1.25;color:var(--n)}
.ct-page .ct-plan span{display:block;font-size:14.5px;line-height:1.35;color:var(--ink)}
.ct-page .ct-how{margin:18px 0 0}
.ct-page .ct-how h3,.ct-page .ct-regions h3{font-size:16.5px;margin-bottom:10px}
.ct-page .ct-how ul{display:flex;flex-wrap:wrap;gap:8px}
.ct-page .ct-how li{display:inline-flex;align-items:center;gap:7px;padding:6px 12px 6px 8px;border-radius:999px;background:#fff;border:1px solid var(--line);font-size:14.5px;line-height:1.3;color:var(--n)}
.ct-page .ct-how li svg{width:18px;height:18px;padding:3px;border-radius:50%;background:var(--t);color:#fff;stroke-width:3}
.ct-page .ct-regions{margin-top:20px}
.ct-page .ct-regions ul{display:grid;grid-template-columns:minmax(0,1fr)}
.ct-page .ct-regions li{display:grid;grid-template-columns:26px 150px minmax(0,1fr);gap:8px;align-items:baseline;padding:8px 0;border-top:1px solid var(--line);font-size:15.5px;line-height:1.4}
.ct-page .ct-regions li svg{width:22px;height:22px;color:var(--tone);align-self:center}
.ct-page .ct-regions b{color:var(--n);font-weight:600}
.ct-page .ct-regions span{color:var(--ink)}
.ct-page .ct-map .kti-map{width:100%;max-width:520px;margin:0 auto}
/* 10 TESTIMONIALS (T3 §03): three white cards, a teal quote mark, the quote, logo + name (no stars, course or date) */
.ct-page .ct-testhead{display:flex;align-items:flex-end;justify-content:space-between;gap:14px 40px;flex-wrap:wrap;margin-bottom:34px}
.ct-page .ct-testhead .ct-head{margin-bottom:0;max-width:760px}
.ct-page .ct-testlink{display:inline-flex;align-items:center;gap:8px;flex:none;font-weight:600;font-size:16px;color:var(--t)!important;border-bottom:1.5px solid currentColor;padding-bottom:2px}
.ct-page .ct-testlink svg{width:16px;height:16px}
.ct-page .ct-tests{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.ct-page .ct-test{margin:0;background:#fff;border:1px solid var(--line);border-radius:18px;padding:26px 26px 22px;display:grid;grid-template-columns:minmax(0,1fr);row-gap:18px;align-content:start;box-shadow:0 22px 44px -36px rgba(5,21,61,.5)}
@supports (grid-template-rows:subgrid){.ct-page .ct-test{grid-row:span 3;grid-template-rows:subgrid}}
.ct-page .ct-test>svg{width:34px;height:34px;color:var(--t)}
.ct-page .ct-test blockquote{font-size:18px;line-height:1.55;color:var(--n)}
.ct-page .ct-test cite{display:grid;grid-template-columns:132px minmax(0,1fr);gap:14px;align-items:center;padding-top:16px;border-top:1px solid var(--line);font-size:15.5px;font-weight:600;line-height:1.35;color:var(--n)}
.ct-page .ct-test__logo{height:60px;border-radius:10px;border:1px solid var(--line);background:#fff;display:flex;align-items:center;justify-content:center;padding:8px 12px}
.ct-page .ct-test__logo img{max-width:100%;max-height:42px;width:auto;height:auto;object-fit:contain}
/* 11 FAQ (T4 §01): white rounded rows with a +, two columns of five; all closed, one open at a time */
.ct-page .ct-faqs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px 20px;align-items:start}
.ct-page .ct-faqcol{display:grid;grid-template-columns:minmax(0,1fr);gap:12px}
.ct-page .ct-faq{margin:0;border:1px solid var(--line);border-radius:12px;transition:box-shadow .3s}
.ct-page .ct-faq[open]{box-shadow:0 14px 28px -20px rgba(5,21,61,.45);border-color:color-mix(in srgb,var(--t) 35%,var(--line))}
.ct-page .ct-faq summary{justify-content:space-between;gap:16px;min-height:70px;padding:12px 18px 12px 20px;font-size:17px;font-weight:600;line-height:1.35;color:var(--n)}
.ct-page .ct-faq summary i{flex:0 0 32px;width:32px;height:32px;border-radius:50%;background:var(--mint);color:var(--t);display:flex;align-items:center;justify-content:center;transition:transform .3s,background .3s,color .3s}
.ct-page .ct-faq summary i svg{width:18px;height:18px;stroke-width:2.4}
.ct-page .ct-faq[open] summary i{transform:rotate(45deg);background:var(--t);color:#fff}
.ct-page .ct-faq__a{padding:0 56px 18px 20px;font-size:16.5px;color:var(--ink)}
/* 12 CTA (T4 §02): the live dusk photo, full bleed, under a deep-teal overlay (section map); white centred heading; a line of
   spaced capitals along the foot (U33: not like the hero's facts strip) */
.ct-page #ct-cta{position:relative;padding:0;overflow:hidden;background:var(--d);text-align:center}
.ct-page .ct-cta__bg{position:absolute;inset:0}
.ct-page .ct-cta__bg .ct-img{height:100%;border-radius:0}
.ct-page #ct-cta::before{content:"";position:absolute;inset:0;z-index:1;background:linear-gradient(180deg,rgba(5,101,110,.6) 0%,rgba(4,74,82,.68) 60%,rgba(3,52,58,.85) 100%)}
.ct-page .ct-cta{position:relative;z-index:2;padding:80px 32px 40px;max-width:900px;margin:0 auto}
.ct-page .ct-cta .ct-h2{color:#fff;font-size:clamp(31px,4.2cqi,48px)!important;margin-bottom:14px;text-shadow:0 2px 18px rgba(0,0,0,.25)}
.ct-page .ct-cta__lead{color:rgba(255,255,255,.94);font-size:18.5px;max-width:680px;margin:0 auto 30px}
.ct-page .ct-cta .ct-btns{justify-content:center}
.ct-page .ct-ctaline{position:relative;z-index:2;border-top:1px solid rgba(255,255,255,.2);padding:20px 32px 22px}
.ct-page .ct-ctaline ul{display:flex;justify-content:center;flex-wrap:wrap;gap:8px 0}
.ct-page .ct-ctaline li{font-size:12.5px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:rgba(255,255,255,.92);white-space:nowrap}
.ct-page .ct-ctaline li+li::before{content:"";display:inline-block;width:6px;height:6px;border-radius:50%;background:#F7B44A;margin:0 14px 2px;vertical-align:middle}

/* ---------- container breakpoints (side header: the page column is narrower than the window) ---------- */
@container ct (max-width:1180px){
 .ct-page .ct-topics{grid-template-columns:minmax(0,1fr)}
 .ct-page .ct-side{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);align-items:stretch}
 .ct-page .ct-other ul{columns:2;column-gap:20px}
}
@container ct (max-width:1060px){
 .ct-page .ct-quotes{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ct-page .ct-steps{grid-template-columns:repeat(2,minmax(0,1fr));gap:28px 32px}
 .ct-page .ct-arrow{display:none}
 .ct-page .ct-fitgrid{grid-template-columns:minmax(0,1fr);grid-auto-rows:auto}
}
@container ct (max-width:960px){
 .ct-page .ct-hero{display:block;min-height:0}
 .ct-page .ct-hero__panel{width:auto;padding:44px 32px 34px}
 .ct-page .ct-hero__photo{position:relative;left:auto;aspect-ratio:16/9;-webkit-mask-image:@@FADEUP;mask-image:@@FADEUP}
 .ct-page .ct-strip{margin-top:-44px}
 .ct-page .ct-enq,.ct-page .ct-ways,.ct-page .ct-tests,.ct-page .ct-promises,.ct-page .ct-loc{grid-template-columns:minmax(0,1fr)}
 .ct-page .ct-test{grid-row:auto;grid-template-rows:auto}
 .ct-page .ct-fit{grid-template-columns:minmax(0,1fr)}
 .ct-page .ct-fit__photo{min-height:0;aspect-ratio:16/9}
 .ct-page .ct-fitgrid{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ct-page .ct-topicgrid{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ct-page .ct-map .kti-map{max-width:440px}
 .ct-page .ct-headrow{flex-direction:column}
 .ct-page .ct-headrow .ct-hand{align-self:flex-end;margin-top:-6px}
}
@container ct (max-width:760px){
 .ct-page .ct-faqs{grid-template-columns:minmax(0,1fr)}
 .ct-page .ct-side{grid-template-columns:minmax(0,1fr)}
 .ct-page .ct-strip{grid-template-columns:minmax(0,1fr);padding:8px 20px}
 .ct-page .ct-strip li,.ct-page .ct-strip li:nth-child(n+4){grid-column:auto;border-left:0;border-top:1px solid var(--line);padding:11px 0}
 .ct-page .ct-strip li:first-child{border-top:0}
}
@container ct (max-width:640px){
 .ct-page{--pad:44px}
 .ct-page .ct-wrap{padding:0 18px}
 .ct-page .ct-intro{font-size:17px}
 .ct-page .ct-hero__panel{padding:36px 18px 30px}
 .ct-page .ct-btns{flex-direction:column;align-items:stretch}
 .ct-page .ct-btn{white-space:normal;text-align:center}
 .ct-page .ct-quotes,.ct-page .ct-fitgrid,.ct-page .ct-steps,.ct-page .ct-plans{grid-template-columns:minmax(0,1fr)}
 .ct-page .ct-formcard{padding:24px 18px 22px;border-radius:14px}
 .ct-page .ct-panel{padding:26px 20px;border-radius:14px}
 .ct-page .ct-other ul{columns:1}
 .ct-page .ct-regions li{grid-template-columns:24px minmax(0,1fr)}
 .ct-page .ct-regions li span{grid-column:2}
 .ct-page .ct-test{padding:22px 20px 20px}
 .ct-page .ct-faq summary{padding:12px 14px 12px 16px;font-size:16.5px}
 .ct-page .ct-faq__a{padding:0 16px 16px}
 .ct-page .ct-cta{padding:56px 18px 32px}
 .ct-page .ct-ctaline{padding:16px 18px 18px}
 .ct-page .ct-ctaline ul{flex-direction:column;align-items:center;gap:6px}
 .ct-page .ct-ctaline li+li::before{display:none}
 .ct-page .ct-hand{font-size:26px}
}
@container ct (max-width:440px){.ct-page .ct-strip li{white-space:normal}.ct-page .ct-strip .ct-dot{width:40px;height:40px;flex:none}}
@container ct (max-width:420px){
 .ct-page .ct-hero h1{font-size:35px!important}
 .ct-page .ct-topicgrid{grid-template-columns:minmax(0,1fr)}
 .ct-page .ct-topic{flex-direction:row}
 .ct-page .ct-topic__art{width:80px;height:auto;min-height:78px}
 .ct-page .ct-topic__art svg{width:40px;height:40px}
 .ct-page .ct-topic__body{text-align:left;padding:12px 14px}
 .ct-page .ct-test cite{grid-template-columns:minmax(0,1fr)}
 .ct-page .ct-test__logo{justify-self:start;width:150px}
 .ct-page .ct-hubcard{grid-template-columns:36px minmax(0,1fr)}
 .ct-page .ct-hubcard svg{width:36px;height:36px}
}
/* photos: hidden on phones (viewport ≤767px), except the hero (section map → Images); the starter's container rule must not hide them on narrow desktops */
@media (min-width:768px){.ct-page .ct-lowhide{display:block}}
@media (max-width:767px){.ct-page .ct-lowhide,.ct-page .ct-fit__photo,.ct-page .ct-cta__bg{display:none!important}}
@media (prefers-reduced-motion:reduce){.ct-page *{transition:none!important}html:has(.ct-page){scroll-behavior:auto}}
"""
CSS = (CSS.replace("@@TONES", "".join(f".ct-page .c-{k}{{--tone:var(--{k})}}" for k in TONES))
       .replace("@@FADEUP", FADE_UP).replace("@@FADE", FADE))

H = []
def head(label, h2, intro=None, cls=""):
    return f'<div class="ct-head{cls}">{ks.head(X, label, h2, intro)}</div>'
def hand(a, b):
    return f'<p class="ct-hand" aria-hidden="true"><span>{a}</span><span>{b}</span></p>'
def headrow(h, note): return f'<div class="ct-headrow">{h}{note}</div>'
def sec(sid, body, cls=""):
    H.append(f'<section id="{X}-{sid}" class="{X}-section{" " + cls if cls else ""}">{body}</section>')
def wrap(body): return f'<div class="ct-wrap">{body}</div>'
def photo(slot, hero=False, pos="center"): return ks.img(X, UP, slot, PHOTOS[slot], None, hero, pos)
def hero_photo(slot, pos):
    """The hero photo shows on phones too (section map → Images): no 1×1 source, no ct-lowhide."""
    src, mid, w, h, _ = PHOTOS[slot]
    return (f'<figure class="ct-img" data-img="{slot}"><img src="{UP}{src}" alt="" data-standin="{mid}" width="{w}" height="{h}" '
            f'fetchpriority="high" decoding="async" style="width:100%;height:100%;object-fit:cover;object-position:{pos}"></figure>')
def ask(text, cls="ct-btn--c"): return f'<a class="ct-btn {cls}" href="#ct-enquire">{text}</a>'
def browse(text, cls): return ext(COURSES, text, f"ct-btn {cls}")
def dot(i, c): return f'<span class="ct-dot c-{c}">{I(i)}</span>'

# ---------------------------------------------------------------- 1 HERO (no eyebrow, U23; the live kicker dropped)
sec("hero", f'''<div class="ct-hero"><div class="ct-hero__panel">
<h1>Customised Corporate Training in {COUNTRY}</h1>
<p class="ct-hero__sub">Tailored learning for high-performing organisations in {COUNTRY}.</p>
<p class="ct-hero__lead">Knowles Training Institute helps organisations shape training around their goals, challenges and teams, whether adapting an existing course or creating a tailored programme.</p>
<div class="ct-btns">{ask("Start Your Enquiry")}{browse("Browse Corporate Courses", "ct-btn--o")}</div>
{hand("People, capabilities", f"for a brighter {COUNTRY}")}
</div><div class="ct-hero__photo">{hero_photo("IMG-01", "62% 40%")}</div></div>''', "ct-washed")

# ---------------------------------------------------------------- 2 FORMATS STRIP (the live 5 facts, one line each)
strip = [("office", "In-house at your office"), ("live", f"Live online anywhere in {COUNTRY}"), ("blend", "Blended learning"),
         ("books", "1,500+ courses to draw from"), ("tune", "Tailored to your team and goals")]
sec("formats", wrap('<ul class="ct-strip" aria-label="Training formats">' + "".join(f'<li>{dot(i, "t")}<span>{t}</span></li>' for i, t in strip) + "</ul>"))

# ---------------------------------------------------------------- 3 WHY (the live quotes and promises; example statements, not testimonials)
quotes = [("pink", "r", "Our teams struggle with unclear communication between departments."),
          ("mint", "t", "Our new managers need practical support, not just theory."),
          ("cream", "o", "Our customer-facing teams often need stronger service habits."),
          ("lav", "p", "Our teams are adapting to change and AI, and we need practical guidance.")]
promises = [("mint", "t", "doc", "No training brief needed", "Describe the goal in a sentence or two. Working out the detail is our job, not yours."),
            ("cream", "o", "send", "Reply within one working day", "Your enquiry goes to our training consultants, who will come back to you directly."),
            ("pink", "r", "chat", "Ask before you commit", "Course content, formats, group sizes and scheduling can all be discussed before you ask for a quotation.")]
sec("why", wrap(
    head("Built around your reality", "Start with what you see at work",
         "Every organisation has different challenges. You do not need to diagnose the training need yourself: here are some common situations our clients share with us.")
    + '<div class="ct-quotes">' + "".join(f'<figure class="ct-quote c-{c}" style="--bgc:var(--{bg})">{I("quote")}<blockquote>“{q}”</blockquote></figure>' for bg, c, q in quotes) + "</div>"
    + '<ul class="ct-promises">' + "".join(f'<li class="ct-promise c-{c}" style="--bgc:var(--{bg})">{dot(i, c)}<div><h3>{t}</h3><p>{d}</p></div></li>' for bg, c, i, t, d in promises) + "</ul>"))

# ---------------------------------------------------------------- 4 ENQUIRY (form card with the heading inside + the deep-teal panel, live copy)
MAIL = '<a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a>'
panel = [("mail", "Email us", MAIL), ("clock", "Fast reply", "We reply within one working day."),
         ("shield", "No obligation", "Scope, format, timing and group size can all be discussed before any quotation."),
         ("list", "What to include", "Your goal, the team involved and your target dates. A short description is enough.")]
sec("enquire", wrap(f'''<div class="ct-enq"><div class="ct-formcard">
{head("Get started today", "What would you like your team to achieve?", "A short description is enough for us to understand your goals. Our training consultants will get back to you within one working day.")}
<div class="ct-form">[forminator_form id="{FORM_ID}"]</div>
<p class="ct-formnote">{I("lock")}<span>We use your details only to respond to this enquiry. See our {ext(SITE + "/privacy-policy/", "privacy policy")}.</span></p></div>
<aside class="ct-panel"><h3>Talk to our training consultants</h3><ul>{"".join(f'<li><i>{I(i)}</i><div><h4>{t}</h4><p>{d}</p></div></li>' for i, t, d in panel)}</ul></aside></div>'''), "ct-mint")

# ---------------------------------------------------------------- 5 APPROACH (✍ new: "Built around your people")
ways = [("mint", "t", "book", "Run an existing course", "Choose from our library of 1,500+ proven courses across key topics, with optional adjustments to fit your context."),
        ("cream", "o", "slide", "Customise a course", "Tailor an existing programme to your team's goals, industry and challenges."),
        ("lav", "p", "bulb", "Develop a bespoke programme", "Work with us to design a fully bespoke programme from the ground up, around your roles and desired outcomes.")]
sec("approach", wrap(
    headrow(head("Flexible ways to work together", "Three ways to build the right programme",
                 "Start from a proven course, adapt one to your team or build something new. We will help you choose the route that fits your goals, team and timeline."),
            hand("Built around", "your people"))
    + '<div class="ct-ways">' + "".join(
        f'<div class="ct-way ct-hover c-{c}" style="--bgc:var(--{bg})"><div class="ct-way__top"><span class="ct-way__n">{k + 1:02d}</span>{I(i)}</div><h3>{t}</h3><p>{d}</p></div>'
        for k, (bg, c, i, t, d) in enumerate(ways)) + "</div>"), "ct-washed")

# ---------------------------------------------------------------- 6 FIT (icon colours as T2 §02: DESIGN.md → CARDS)
fit = [("target", "Objectives and content", "Focus on the outcomes that matter most to your organisation."),
       ("building", "Examples and industry context", "Use real situations from your organisation, your sector and the Taiwanese market."),
       ("team", "Activities and scenarios", "Case studies, role plays and practical exercises built around your work."),
       ("person", "Roles and experience levels", "Tailor the depth and complexity for different roles and levels."),
       ("clockf", "Duration and format", "From short workshops to multi-day programmes, in person or live online."),
       ("tree", "Sequence and pathways", "Standalone sessions or a structured development pathway.")]
sec("fit", wrap(head("Tailored to you", "What we can fit to your team", "Customisation is a conversation, not a menu. Here are some of the areas we can adapt to suit your team.")
    + f'<div class="ct-fit"><div class="ct-fit__photo">{photo("IMG-02", pos="50% 40%")}</div><div class="ct-fitgrid">'
    + "".join(f'<div class="ct-fititem ct-hover c-{D["CARDS"][k]}">{I(i)}<div><h3>{t}</h3><p>{d}</p></div></div>' for k, (i, t, d) in enumerate(fit))
    + "</div></div>"), "ct-mint")

# ---------------------------------------------------------------- 7 JOURNEY (the live 4 steps; circles teal · orange · purple · green)
steps = [("Tell us your priorities", "Your goals, the audience, rough numbers, target dates and preferred location."),
         ("We clarify the requirement", "We review what you have sent and ask about anything that would shape the programme."),
         ("We recommend an approach", "Suggested topics, format and how much customisation the requirement really needs."),
         ("You review the proposal", "Content, format, timeline and investment, with time to consider it before anything is agreed.")]
ARROW = '<span class="ct-arrow" aria-hidden="true"><svg viewBox="0 0 44 20" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M1 10h40M34 3l7 7-7 7"/></svg></span>'
sec("journey", wrap(
    head("From enquiry to impact", "A clear next step at every stage", "From your first message to a training plan, we keep the process simple, collaborative and focused on your goals.")
    + '<ol class="ct-steps">' + ARROW.join(
        f'<li class="ct-step c-{D["ROT"][k]}"><span class="ct-dot">{k + 1:02d}</span><div><small>STEP {k + 1:02d}</small><h3>{t}</h3><p>{d}</p></div></li>'
        for k, (t, d) in enumerate(steps)) + "</ol>"), "ct-washed")

# ---------------------------------------------------------------- 8 TOPICS (the live tiles, lines and links; icons for the photos)
P = lambda slug: f"{SITE}/{slug}-training-course-in-taiwan/"
topics = [("summit", "t", "Leadership", "Lead teams with confidence, clarity and purpose.", P("leadership-and-influence")),
          ("chat2", "o", "Corporate Communication", "Communicate clearly with colleagues, clients and senior leaders.", P("communication-skills-for-business-executives")),
          ("pair", "p", "Interpersonal Communication", "Build trust and stronger working relationships.", P("interpersonal-communication-skills")),
          ("growth", "gr", "Sales", "Understand client needs and win more business.", P("sales-skills")),
          ("headset", "r", "Customer Service", "Deliver consistent service that keeps customers coming back.", P("customer-service-skills")),
          ("puzzle", "t", "Soft Skills", "Strengthen problem solving, adaptability and teamwork.", P("21st-century-skills-in-the-workplace")),
          ("sprout", "gr", "Personal Development", "Grow confidence, productivity and resilience at work.", P("personal-development-skills")),
          ("tiles", "p", "See all courses", "Browse 1,500+ courses across every skill area.", COURSES)]
other = [("Change Management", P("change-management-skills")), ("Time Management", P("time-management")),
         ("Emotional Intelligence", P("emotional-intelligence")), ("Critical Thinking", P("critical-thinking-skills")),
         ("Public Speaking", P("public-speaking-skill"))]
sec("topics", wrap(
    headrow(head("Training topics", "What does your team need to strengthen?", "Any of these can be customised for your organisation, or combined into a longer pathway."),
            hand("Local insights,", "lasting impact"))
    + '<div class="ct-topics"><div class="ct-topicgrid">' + "".join(
        f'<a class="ct-topic ct-hover c-{c}" href="{u}" target="_blank" rel="noopener"><span class="ct-topic__art">{I(i)}</span>'
        f'<span class="ct-topic__body"><h3>{t}</h3><span>{d}</span></span></a>' for i, c, t, d, u in topics) + "</div>"
    + '<div class="ct-side"><div class="ct-other"><h3>Other popular topics include:</h3><ul>'
    + "".join(f'<li>{ext(u, I("plus") + t)}</li>' for t, u in other) + "</ul></div>"
    + ext(COURSES, f'{I("books")}<span><b>Browse all 1,500+ courses</b><span>Explore our full range of courses for corporate teams.</span></span>', "ct-hubcard ct-hover")
    + "</div></div>"), "ct-mint")

# ---------------------------------------------------------------- 9 LOCATIONS (the country's one map: ../map/map-config.json → page, 17 places in 5 regions)
M = kb.country_map(os.path.join(HERE, ".."))
plans = [("pins", "Multi-site delivery", f"across {COUNTRY}"), ("layers", "Multiple cohorts", "and phased rollouts"),
         ("flag", "Pilot sessions", "before a full rollout"), ("blend", "In-person, virtual", "or blended delivery")]
how = ["In-house at your offices", "At an arranged venue", "Live online for distributed teams", "The same quality at every location",
       "One coordinated programme across your sites"]
sec("locations", wrap(f'''<div class="ct-loc"><div>
{head("Multi-site solutions", "Planning for several teams or sites?", f"We can deliver training in-house at your offices across {COUNTRY}, or live online for distributed teams, and help you plan the sequencing, group sizes and delivery mix.")}
<ul class="ct-plans">{"".join(f'<li class="ct-plan">{I(i)}<span><b>{t}</b><span>{d}</span></span></li>' for i, t, d in plans)}</ul>
<div class="ct-how"><h3>How we deliver across {COUNTRY}</h3><ul>{"".join(f'<li>{I("check")}{t}</li>' for t in how)}</ul></div>
<div class="ct-regions"><h3>Our training locations in {COUNTRY}: {len(M.cities)} locations in {len(M.regions)} regions</h3><ul>{"".join(f'<li class="c-{MAPROT[k]}">{I("pin")}<b>{r}</b><span>{", ".join(c)}</span></li>' for k, (r, c) in enumerate(M.regions))}</ul></div>
</div><div class="ct-map">{M.svg()}</div></div>'''), "ct-washed")

# ---------------------------------------------------------------- 10 TESTIMONIALS (word for word, as the live page; logo + name only)
tests = [("Yes, it is a very good course to understand how to handle customers and hope to have good service skills",
          "Alexandra Hospital", "2023/05/Alexandra-Hospital-200x75-1.png", 200, 75),
         ("Really an eye-opener. Many take away that I can implement &amp; awaken me of my current PRO role.",
          "Gammon Construction", "2023/05/Gammon-Pte-Ltd.png", 200, 96),
         ("Sharing of the experience as a mentor and mentee and being able to discuss how I could design the mentoring programme.",
          "Eu Yan Sang", "2023/05/Eu-Yan-Sang2-200x32-1.png", 200, 32)]
sec("testimonials", wrap(
    '<div class="ct-testhead">' + head("Our past clients", "What participants tell us",
        "Here are some of the comments we have received in writing from people who have attended our sessions, published word for word on our reviews page.")
    + ext(REVIEWS, f'Read more reviews {I("arrow")}', "ct-testlink") + "</div>"
    + '<div class="ct-tests">' + "".join(
        f'<figure class="ct-test ct-hover c-t">{I("quote")}<blockquote>“{q}”</blockquote>'
        f'<cite><span class="ct-test__logo"><img src="{UP}{logo}" alt="{org} logo" width="{w}" height="{h}" loading="lazy" decoding="async"></span><span>{org}</span></cite></figure>'
        for q, org, logo, w, h in tests) + "</div>"), "ct-mint")

# ---------------------------------------------------------------- 11 FAQ (the live 10, word for word; the locations answer names the map's places)
FAQS = [
 ("How do I know which training course is right for my team?", "You do not need to know before you contact us. Tell us what you are trying to achieve and we will suggest the most relevant courses, or a customised programme, based on your goals, team and situation."),
 (f"Where can the training be delivered in {COUNTRY}?", f"We deliver training at your premises or a venue of your choice across {COUNTRY}, including {M.sentence()}. Sessions can also run live online for teams in other locations."),
 ("Do you offer live online training as well as in-house training?", "Yes. Programmes can be delivered in person at your office, live online with an interactive trainer, or as a blended mix of both, depending on your team's schedule and locations."),
 ("How quickly can we get a response to our enquiry?", "We aim to reply within one working day with initial suggestions, and we can arrange a short call to discuss your requirements in more detail."),
 ("Can you train several teams or locations at the same time?", f"Yes. We can deliver across several sites in {COUNTRY}, schedule several cohorts or a phased rollout, and start with a pilot session so you can test and refine the approach before training the wider organisation."),
 ("What can be customised in a training programme?", "Almost every element can be tailored: the objectives and content, examples and industry context, activities and scenarios, the depth for different roles and experience levels, the duration and format, and how sessions are sequenced across cohorts."),
 ("Can you include industry-specific examples relevant to our business?", "Yes. We tailor the content, case studies and examples to match your industry, such as manufacturing and automotive, electronics and technology, financial services, pharmaceuticals and healthcare, retail and consumer goods, or hospitality and tourism, so the learning is practical and relevant to your team's daily work."),
 ("What factors affect the quotation and lead time?", "The main factors are the number of participants, the duration and number of sessions, the level of customisation, the delivery format and the location. Once we understand your requirements, we share a clear proposal covering content, format, timeline and investment."),
 ("How far in advance should we book a customised training programme?", "The earlier you get in touch, the easier it is to secure your preferred dates and trainer. Programmes based on an existing course can usually be arranged sooner, while fully bespoke programmes need more time for design and review. Share your target dates and we will confirm what is achievable."),
 ("Will participants receive a certificate?", "Yes. Participants who complete the training receive a certificate of completion from Knowles Training Institute."),
]
def faq(q, a):
    return f'<details class="ct-faq" name="ct-faq"><summary><span>{q}</span><i>{I("plus")}</i></summary><div class="ct-faq__a"><p>{a}</p></div></details>'
sec("faq", wrap(
    headrow(head("FAQ", "Questions we are asked most", f"Here are some of the common questions we receive about customised corporate training in {COUNTRY}. Something not covered here? Add it to your enquiry and we will answer it directly."),
            hand("Local insights,", "lasting impact"))
    + '<div class="ct-faqs">' + "".join('<div class="ct-faqcol">' + "".join(faq(q, a) for q, a in part) + "</div>" for part in (FAQS[:5], FAQS[5:])) + "</div>"), "ct-washed")

# ---------------------------------------------------------------- 12 CTA (the live words and buttons; the 4 benefits as a line of spaced capitals, U33)
bens = ["Tailored to your goals", "Practical and relevant learning", "Support from experienced consultants", "Results that make a difference"]
sec("cta", f'''<div class="ct-cta__bg">{photo("IMG-03", pos="center 35%")}</div><div class="ct-cta">
<h2 class="ct-h2">Shape the right programme for your team</h2>
<p class="ct-cta__lead">Whether you need to adapt an existing course or build a fully tailored programme, our consultants are here to help you get real results in {COUNTRY}.</p>
<div class="ct-btns">{ask("Enquire Now")}{browse("Explore All Corporate Courses", "ct-btn--line")}</div></div>
<div class="ct-ctaline"><ul aria-label="Why work with us">{"".join(f"<li>{b}</li>" for b in bens)}</ul></div>''')

# ---------------------------------------------------------------- GLOBAL FOOTER (shared/rules/footer.md): category links = hub tabs (as the Taiwan course page)
T = lambda tab: COURSES + S.tab(tab)
CATS = [("Leadership Training", T("Leadership & Management")), ("Communication Skills", T("Communication Skills")),
        ("Customer Service", T("Customer Service")), ("Soft Skills", T("Career Skills")),
        ("Problem Solving", T("Problem Solving & Decision Making")), ("Teamwork and Collaboration", T("Teamwork and Collaboration")),
        ("Personal Development", T("Personal Development")), ("Conflict Resolution", T("Conflict Resolution and Mediation"))]
H.append(ks.site_footer(X, S, CATS, spelling="UK"))   # the live Customized page 82690 is published: Quick Links include it

# U21: handwritten lines 2–3 sections apart (sections 1 · 5 · 8 · 11)
_at = [i for i, x in enumerate(H) if "ct-hand" in x]
assert [i + 1 for i in _at] == [1, 5, 8, 11] and all(b - a in (3, 4) for a, b in zip(_at, _at[1:])), f"U21: handwritten lines at sections {[i + 1 for i in _at]}"

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Caveat:wght@500&display=swap" rel="stylesheet">\n')
CSS = (ks.base_css(X, D["VARS"], D["ROT"], fonts=("Inter", "Inter")) + CSS
       + ks.map_css(X, MAPROT, style=M.page.get("style")) + ks.footer_css(X, "var(--t)", "var(--d)"))
n = ks.write_page(OUT, X, CSS, H, ks.base_js(X), FONTS)
print(f"{OUT}: {n} bytes")
