#!/usr/bin/env python3
"""Taiwan · Customised Corporate Training: the first paste (Stage 2, 2026-12-01), special run on a draft test page.

  python3 -I countries/Taiwan/customized-corporate/build-page.py [out.html]
  (default out: shared/tools/.bridge/out/taiwan-customized-corporate.html: the first paste only, never the repo)

Tweaks 1 (2026-12-01) was made here and saved whole (the saved page still equalled this file's output, f8c98da50d27a11b),
so this file = the page after Tweaks 1 (sha 52dbaefc720eeff2), and after Tweaks 2–5 the same way. Signed off 2026-12-01 and saved over the live page 82690 (same sha);
from then on: kti.edit on 82690, never a re-paste of this file.
Stage 4 (2026-12-01): the live photos approved as final; on the page they carry data-media and their Media Library alt
texts (sha 359405597b00f3ff), which this file's PHOTOS (alt "") no longer shows. Any later round: kti.edit on the saved page, unless its sha is still this output's.
Started from products/customized-corporate/tools/starter-build.py. Words: the live page 82690 (live-page.html, word for word,
UK spelling) as section-map.md lays them out (approved 2026-12-01: Q1–8 defaults, Q9 our form 82723, since 2026-12-01 82785). Look: DESIGN.md (palette
from its Build values; Inter 800 headings in deep teal, pastel cards, white and pale-mint bands). Site facts: ../DOMAIN.md. Techniques (not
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
          "IMG-02": ("2026/11/training-enquiry-consultant-taiwan.webp", 82689, 663, 994, ""),   # Tweaks 1: the enquiry aside
          "IMG-03": ("2026/11/tailored-training-planning-taiwan.webp", 82687, 663, 994, ""),
          "IMG-04": ("2026/11/taipei-101-dusk.webp", 82688, 1344, 896, ""),
          "BG-01": ("2026/11/region-taipei.webp", 82686, 1344, 896, "")}           # Tweaks 2: behind the enquiry section (U24)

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
 "award": f'<circle {_D} cx="12" cy="9" r="6"/><circle cx="12" cy="9" r="6"/><path d="M8.5 13.8L7 21l5-2.6 5 2.6-1.5-7.2M10 9l1.5 1.5L14.5 7.5"/>',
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
.ct-page .ct-mint{background:var(--mint)}
.ct-page .ct-white{background:#fff}
@@TONES
.ct-page .ct-head{max-width:860px;margin-bottom:34px}
.ct-page .ct-eyebrow{font-size:12.5px;font-weight:700;letter-spacing:.2em;line-height:1.4;color:var(--t);margin:0 0 10px}
.ct-page .ct-eyebrow::before{content:"";display:block;width:34px;height:3px;border-radius:2px;background:var(--t);margin:0 0 14px}
.ct-page .ct-h2{font-size:clamp(30px,3.9cqi,46px)!important;margin-bottom:0;text-wrap:balance}
.ct-page .ct-intro{font-size:18px;max-width:760px;margin:14px 0 0;color:var(--ink)}
/* buttons (no arrows in the hero and CTA, U32) */
.ct-page .ct-btns{display:flex;gap:14px;flex-wrap:wrap}
.ct-page .ct-btn{justify-content:center;min-height:54px;padding:2px 26px 0;border-radius:10px;font-weight:600;font-size:16.5px;line-height:1.2;white-space:nowrap;border:2px solid transparent;transition:background .25s,border-color .25s,color .25s,transform .25s}
.ct-page .ct-btn:hover{transform:translateY(-2px)}
.ct-page .ct-btn--c{background:var(--c);color:#fff!important;box-shadow:0 12px 24px -14px color-mix(in srgb,var(--c) 80%,transparent)}
.ct-page .ct-btn--c:hover{background:#963820}
.ct-page .ct-btn--o{background:#fff;color:var(--n)!important;border-color:var(--n)}
.ct-page .ct-btn--o:hover{background:var(--n);color:#fff!important}
.ct-page .ct-btn--line{background:transparent;color:#fff!important;border-color:rgba(255,255,255,.9)}
.ct-page .ct-btn--line:hover{background:#fff;color:var(--n)!important}
.ct-page .ct-hover{transition:transform .35s cubic-bezier(.2,.7,.2,1),box-shadow .35s cubic-bezier(.2,.7,.2,1)}
.ct-page .ct-dot{flex:none;display:flex;align-items:center;justify-content:center;border-radius:50%;background:var(--tone);color:#fff;--hole:var(--tone)}
.ct-page .ct-dot svg{width:52%;height:52%}

/* 1 HERO (T1 §01): copy left, the photo right fading into the page on its left edge (U27) */
.ct-page #ct-hero{padding:0;background:radial-gradient(70% 90% at 0% 0%,#fff 0%,transparent 70%),var(--wash),var(--bg)}
.ct-page .ct-hero{--f:clamp(38px,4.3cqi,60px);position:relative;display:flex;align-items:center;min-height:clamp(400px,32cqi,480px)}
.ct-page .ct-hero__panel{position:relative;z-index:1;width:58%;padding:52px 0 36px var(--gut)}
.ct-page .ct-hero h1{font-size:var(--f)!important;max-width:11em;margin:0 0 22px -.035em;text-wrap:balance;text-box:trim-both cap alphabetic}
.ct-page .ct-hero__sub{color:var(--n);font-weight:600;font-size:clamp(18.5px,1.8cqi,21px);line-height:1.4;max-width:560px;margin:0 0 10px}
.ct-page .ct-hero__lead{font-size:17.5px;max-width:540px;margin:0 0 30px}
.ct-page .ct-hero__photo{position:absolute;top:0;right:0;bottom:0;left:42%;-webkit-mask-image:@@FADE;mask-image:@@FADE}
.ct-page .ct-hero__photo .ct-img{height:100%;border-radius:0}
/* 2 FORMATS (Tweaks 1 #2, Tweaks 2 #2, Tweaks 3 #1): a slim full-width band right under the hero; five equal columns inside the content width, the icon beside its line */
.ct-page #ct-formats{padding:0;background:#fff;border-top:1px solid var(--line);border-bottom:1px solid var(--line);box-shadow:0 18px 36px -34px rgba(18,64,60,.5)}
.ct-page .ct-strip{display:grid;grid-template-columns:repeat(5,minmax(0,1fr))}
.ct-page .ct-strip li{display:flex;align-items:center;justify-content:center;gap:12px;padding:13px 16px;border-left:1px solid var(--line);font-weight:600;font-size:14.5px;line-height:1.3;color:var(--n)}
.ct-page .ct-strip li:first-child{border-left:0}
.ct-page .ct-strip .ct-dot{width:38px;height:38px;flex:none}
.ct-page .ct-strip .ct-dot svg{width:20px;height:20px}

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
.ct-page .ct-panel{display:flex;flex-direction:column;gap:18px;background:linear-gradient(165deg,var(--d) 0%,#0B3F44 100%);color:#fff;border-radius:20px;padding:16px 16px 22px}
.ct-page .ct-panel__photo{position:relative;flex:1 1 240px;min-height:240px;border-radius:14px;overflow:hidden}
.ct-page .ct-panel__photo .ct-img{position:absolute;inset:0;border-radius:0}
.ct-page .ct-panel__body{padding:0 10px}
.ct-page .ct-panel h3{color:#fff;font-size:21px;line-height:1.25;margin:4px 0 6px}
.ct-page .ct-panel li{display:grid;grid-template-columns:38px minmax(0,1fr);gap:14px;align-items:start;padding:12px 0;border-top:1px solid rgba(255,255,255,.16)}
.ct-page .ct-panel li:first-child{border-top:0}
.ct-page .ct-panel li i{width:38px;height:38px;border-radius:50%;background:rgba(255,255,255,.12);color:#9FE3DF;display:flex;align-items:center;justify-content:center}
.ct-page .ct-panel li i svg{width:19px;height:19px}
.ct-page .ct-panel h4{color:#fff;font-size:16.5px;line-height:1.3;margin:0 0 2px}
.ct-page .ct-panel p{color:rgba(255,255,255,.84);font-size:15px;line-height:1.45;margin:0}
.ct-page .ct-panel a{color:#fff!important;font-weight:600;border-bottom:1px solid rgba(255,255,255,.5);overflow-wrap:anywhere}
.ct-page .ct-formnote{display:flex;gap:8px;align-items:flex-start;font-size:14px;line-height:1.5;color:var(--mut);margin:16px 0 0}
.ct-page .ct-formnote svg{flex:0 0 16px;width:16px;height:16px;margin-top:2px;color:var(--t)}
.ct-page .ct-formnote a{color:var(--t)!important;border-bottom:1px solid currentColor}
/* the enquiry backdrop BG-01 (Tweaks 2 #3): behind the cards, no height of its own (U24), fading out at the top and bottom
   edges into the neighbouring bands; hidden and not downloaded on phones */
.ct-page #ct-enquire{overflow:hidden}
.ct-page .ct-bd{position:absolute!important;inset:0;margin:0!important;pointer-events:none;overflow:hidden;z-index:0;-webkit-mask-image:linear-gradient(180deg,transparent 0%,#000 16%,#000 84%,transparent 100%);mask-image:linear-gradient(180deg,transparent 0%,#000 16%,#000 84%,transparent 100%)}
.ct-page .ct-bd img{display:block;width:100%;height:100%;max-width:none;object-fit:cover;object-position:center 60%;opacity:.42}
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
.ct-page .ct-form .forminator-ui .iti input[type=text],.ct-page .ct-form .forminator-ui .iti input[type=tel]{padding:0 14px 0 90px!important}
.ct-page .ct-form .forminator-ui .iti__selected-dial-code{font-size:15.5px!important;line-height:1!important;color:var(--n)!important;font-family:var(--bf)!important}
.ct-page .ct-form .forminator-ui .forminator-checkbox-box{border-color:var(--t)!important}
.ct-page .ct-form .forminator-ui .forminator-checkbox__label,.ct-page .ct-form .forminator-ui .forminator-consent__label{font-family:var(--bf)!important}
.ct-page .ct-form .forminator-ui .forminator-button-submit{display:flex!important;align-items:center;justify-content:center;width:100%!important;height:54px!important;background:var(--c)!important;color:#fff!important;border:0!important;border-radius:10px!important;font-size:17.5px!important;font-weight:600!important;font-family:var(--bf)!important;transition:background .25s}
.ct-page .ct-form .forminator-ui .forminator-button-submit:hover{background:#963820!important}
.ct-page .ct-form .forminator-module-edit-link{display:none!important}
.ct-page .ct-form .forminator-ui .forminator-field-textarea .forminator-description{display:none!important}
.ct-page .ct-form .forminator-g-recaptcha iframe{width:304px!important;max-width:none!important}
@container ctf (max-width:303px){.ct-page .ct-form .forminator-g-recaptcha{transform:scale(.8);transform-origin:0 0;width:243px!important;height:63px!important;overflow:visible!important}}

/* 5 APPROACH (Tweaks 1 #4): white cards, a coloured top edge, a solid icon circle and a large outlined number; text aligned across cards */
.ct-page .ct-ways{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px}
.ct-page .ct-way{position:relative;background:#fff;border:1px solid var(--line);border-top:4px solid var(--tone);border-radius:14px;padding:26px 26px 28px;box-shadow:0 18px 36px -32px rgba(18,64,60,.55);display:grid;grid-template-columns:minmax(0,1fr);align-content:start}
@supports (grid-template-rows:subgrid){.ct-page .ct-way{grid-row:span 3;grid-template-rows:subgrid;row-gap:0}}
.ct-page .ct-way__top{display:flex;align-items:center;justify-content:space-between;margin-bottom:18px}
.ct-page .ct-way__top .ct-dot{width:54px;height:54px}
.ct-page .ct-way__top .ct-dot svg{width:27px;height:27px;stroke-width:2}
.ct-page .ct-way__n{font-weight:800;font-size:44px;line-height:1;letter-spacing:-.04em;color:color-mix(in srgb,var(--tone) 22%,#fff)}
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
/* 7 JOURNEY (Tweaks 1 #5): numbered stops on a rail above four white step cards (U26); cards the same height */
.ct-page .ct-steps{position:relative;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:24px}
.ct-page .ct-steps::before{content:"";position:absolute;top:29px;left:12.5%;right:12.5%;height:2px;background:linear-gradient(90deg,var(--t),var(--sr),var(--p),var(--gr));opacity:.45}
.ct-page .ct-step{position:relative;display:flex;flex-direction:column;align-items:center}
.ct-page .ct-step>.ct-dot{width:60px;height:60px;font-weight:800;font-size:20px;box-shadow:0 0 0 7px var(--bg)}
.ct-page .ct-step__card{flex:1;width:100%;margin-top:22px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:22px 22px 24px;box-shadow:0 18px 36px -32px rgba(18,64,60,.55)}
.ct-page .ct-step__card::before{content:"";display:block;width:34px;height:3px;border-radius:2px;background:var(--tone);margin:0 0 14px}
.ct-page .ct-step small{display:block;font-size:12.5px;font-weight:700;letter-spacing:.16em;color:var(--tone);margin:0 0 4px}
.ct-page .ct-step h3{font-size:18.5px;line-height:1.25;margin-bottom:6px}
.ct-page .ct-step p{font-size:15.5px;line-height:1.5}
/* 8 TOPICS (Tweaks 1 #6): 4 × 2 compact cards (icon tile + arrow, title, line), no art band; the other topics and the
   course-hub link in one full-width band below (no side column, no empty space) */
.ct-page .ct-topicgrid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.ct-page .ct-topic{position:relative;display:flex;flex-direction:column;background:#fff;border:1px solid var(--line);border-radius:14px;overflow:hidden;color:var(--n)!important}
.ct-page .ct-topic__hd{position:relative;height:84px;flex:none;color:var(--tone);background:linear-gradient(135deg,color-mix(in srgb,var(--tone) 14%,#fff),color-mix(in srgb,var(--tone) 5%,#fff))}
.ct-page .ct-topic__hd svg{position:absolute;inset:0;width:100%;height:100%}
.ct-page .ct-topic__go{position:absolute;top:14px;right:14px;width:34px;height:34px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:#fff;color:var(--tone);box-shadow:0 4px 10px -6px rgba(18,64,60,.5);transition:background .3s,color .3s}
.ct-page .ct-topic__go svg{position:static;width:16px;height:16px}
.ct-page .ct-topic:hover .ct-topic__go{background:var(--tone);color:#fff}
.ct-page .ct-topic__body{flex:1;display:flex;flex-direction:column;gap:6px;padding:0 20px 22px}
.ct-page .ct-topic__ic{width:54px;height:54px;margin:-27px 0 10px;border-radius:14px;display:flex;align-items:center;justify-content:center;color:var(--tone);background:#fff;border:1px solid color-mix(in srgb,var(--tone) 22%,#fff);box-shadow:0 8px 16px -10px rgba(18,64,60,.45);position:relative}
.ct-page .ct-topic__ic svg{width:28px;height:28px}
.ct-page .ct-topic h3{font-size:17.5px;line-height:1.25}
.ct-page .ct-topic__body>span:last-child{font-size:15px;line-height:1.45;color:var(--mut)}
.ct-page .ct-more{display:flex;align-items:center;flex-wrap:wrap;gap:12px 24px;margin-top:18px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:18px 22px}
.ct-page .ct-more p{flex:1 1 380px;margin:0;font-size:16px;line-height:1.6;color:var(--ink)}
.ct-page .ct-more p b{color:var(--n)}
.ct-page .ct-more p a{color:var(--t)!important;font-weight:600;border-bottom:1.5px solid transparent;transition:border-color .2s}
.ct-page .ct-more p a:hover{border-bottom-color:currentColor}
.ct-page .ct-more .ct-btn{min-height:48px;font-size:16px}
/* 9 LOCATIONS (Tweaks 1 #7): heading on top; the region list and the floating map side by side; the four planning
   options in a row below, with the delivery chips under them (room to breathe) */
/* Tweaks 4: the map beside the heading, from the top of the section, so the planning options follow the region cards */
.ct-page .ct-loc{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:28px 48px;align-items:start}
.ct-page .ct-loc .ct-head{margin-bottom:26px}
.ct-page .ct-loc>.ct-map{align-self:center}   /* Tweaks 5: a bit lower, centred on the left column */
.ct-page .ct-stats{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:0 0 18px}
.ct-page .ct-stats span{display:flex;align-items:baseline;gap:10px;padding:14px 18px;border-radius:14px;background:var(--mint);font-size:13.5px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--mut)}
.ct-page .ct-stats b{font-size:36px;font-weight:800;letter-spacing:-.03em;line-height:1;color:var(--t)}
.ct-page .ct-rgrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.ct-page .ct-rg{background:#fff;border:1px solid var(--line);border-left:4px solid var(--tone);border-radius:12px;padding:13px 16px 14px}
.ct-page .ct-rg:last-child:nth-child(odd){grid-column:1/-1}
.ct-page .ct-rg__hd{display:flex;align-items:center;gap:8px;margin-bottom:4px}
.ct-page .ct-rg__hd svg{flex:none;width:20px;height:20px;color:var(--tone)}
.ct-page .ct-rg__hd b{flex:1;font-size:16px;line-height:1.3;color:var(--n)}
.ct-page .ct-rg__hd em{font-style:normal;font-size:12.5px;font-weight:700;line-height:1.5;color:var(--tone);background:color-mix(in srgb,var(--tone) 12%,#fff);border-radius:999px;padding:1px 9px}
.ct-page .ct-rg>span{display:block;font-size:14.5px;line-height:1.45;color:var(--ink)}
.ct-page .ct-map .kti-map{width:100%;max-width:440px;margin:0 auto}
.ct-page .ct-plans{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin-top:36px}
.ct-page .ct-plan{display:flex;align-items:center;gap:14px;background:#fff;border:1px solid var(--line);border-top:3px solid var(--t);border-radius:14px;padding:18px 18px;box-shadow:0 18px 36px -32px rgba(18,64,60,.55)}
.ct-page .ct-plan svg{flex:none;width:46px;height:46px;padding:10px;border-radius:12px;background:var(--mint);color:var(--t)}
.ct-page .ct-plan b{display:block;font-size:16.5px;line-height:1.25;color:var(--n)}
.ct-page .ct-plan span span{display:block;font-size:15px;line-height:1.35;color:var(--ink)}
.ct-page .ct-how{display:grid;grid-template-columns:minmax(0,130px) minmax(0,1fr);gap:12px 24px;align-items:center;margin-top:16px;padding:14px 22px;border-radius:14px;background:var(--mint);border:1px solid color-mix(in srgb,var(--t) 14%,transparent)}
.ct-page .ct-how h3{font-size:16px;line-height:1.3}
.ct-page .ct-how ul{display:grid;grid-template-columns:repeat(5,auto);justify-content:space-between}
.ct-page .ct-how li{display:flex;align-items:center;gap:10px;padding:2px 14px;border-left:1px solid color-mix(in srgb,var(--t) 20%,transparent);font-size:14px;font-weight:500;line-height:1.35;color:var(--n)}
.ct-page .ct-how li:first-child{border-left:0;padding-left:0}
.ct-page .ct-how li svg{flex:none;width:24px;height:24px;color:var(--t)}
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
/* 12 CTA (Tweaks 1: the live page's look): deep teal, the dusk photo fading in from the right by its own mask (U27, no
   overlay over the photo: U16); copy left; the hero's buttons; the 4 benefits as ticks in two columns (U33: not the hero strip) */
.ct-page #ct-cta{position:relative;padding:0;overflow:hidden;background:linear-gradient(120deg,#0B3F44 0%,var(--d) 55%)}
.ct-page .ct-cta__bg{position:absolute;top:0;right:0;bottom:0;width:56%;-webkit-mask-image:@@FADE;mask-image:@@FADE}
.ct-page .ct-cta__bg .ct-img{height:100%;border-radius:0}
.ct-page .ct-cta{position:relative;z-index:1;padding:76px 32px 72px var(--gut);max-width:calc(var(--gut) + 640px)}
.ct-page .ct-cta .ct-h2{color:#fff;font-size:clamp(31px,4cqi,46px)!important;margin-bottom:14px}
.ct-page .ct-cta__lead{color:rgba(255,255,255,.92);font-size:18px;max-width:580px;margin:0 0 28px}
.ct-page .ct-cta__ben{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px 20px;margin-top:30px!important;max-width:560px}
.ct-page .ct-cta__ben li{display:flex;gap:10px;align-items:center;font-weight:500;font-size:16px;line-height:1.3;color:#fff}
.ct-page .ct-cta__ben svg{flex:none;width:24px;height:24px;padding:5px;border-radius:50%;background:#fff;color:var(--d);stroke-width:3}

/* ---------- container breakpoints (side header: the page column is narrower than the window) ---------- */
@container ct (max-width:1060px){
 .ct-page .ct-quotes{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ct-page .ct-steps{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:30px}
 .ct-page .ct-steps::before{display:none}
 .ct-page .ct-fitgrid{grid-template-columns:minmax(0,1fr);grid-auto-rows:auto}
 .ct-page .ct-topicgrid{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ct-page .ct-plans{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ct-page .ct-how{grid-template-columns:minmax(0,1fr)}
}
@container ct (max-width:960px){
 .ct-page .ct-hero{display:block;min-height:0}
 .ct-page .ct-hero__panel{width:auto;padding:44px 32px 34px}
 .ct-page .ct-hero__photo{position:relative;left:auto;aspect-ratio:16/9;-webkit-mask-image:@@FADEUP;mask-image:@@FADEUP}
 .ct-page .ct-strip{grid-template-columns:repeat(6,minmax(0,1fr))}
 .ct-page .ct-strip li{grid-column:span 2}
 .ct-page .ct-strip li:nth-child(n+4){grid-column:span 3;border-top:1px solid var(--line)}
 .ct-page .ct-strip li:nth-child(4){border-left:0}
 .ct-page .ct-enq,.ct-page .ct-ways,.ct-page .ct-tests,.ct-page .ct-promises,.ct-page .ct-loc{grid-template-columns:minmax(0,1fr)}
 .ct-page .ct-way,.ct-page .ct-test{grid-row:auto;grid-template-rows:auto}
 .ct-page .ct-panel{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1fr);align-items:stretch}
 .ct-page .ct-panel__photo{min-height:300px}
 .ct-page .ct-fit{grid-template-columns:minmax(0,1fr)}
 .ct-page .ct-fit__photo{min-height:0;aspect-ratio:16/9}
 .ct-page .ct-fitgrid{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ct-page .ct-loc__main{display:contents}
 .ct-page .ct-loc .ct-head{order:-2;margin-bottom:0}
 .ct-page .ct-map{order:-1}
 .ct-page .ct-map .kti-map{max-width:400px}
 .ct-page #ct-cta{display:flex;flex-direction:column}
 .ct-page .ct-cta{max-width:none;padding:56px 32px 30px}
 .ct-page .ct-cta__bg{position:relative;order:2;width:100%;aspect-ratio:16/7;-webkit-mask-image:@@FADEUP;mask-image:@@FADEUP}
}
@container ct (max-width:760px){
 .ct-page .ct-faqs{grid-template-columns:minmax(0,1fr)}
 .ct-page .ct-panel{display:flex}
 .ct-page .ct-how ul{grid-template-columns:repeat(2,minmax(0,1fr));gap:16px 0}
 .ct-page .ct-how li:nth-child(odd){border-left:0;padding-left:0}
}
@container ct (max-width:640px){
 .ct-page{--pad:44px}
 .ct-page .ct-wrap{padding:0 18px}
 .ct-page .ct-intro{font-size:17px}
 .ct-page .ct-hero__panel{padding:36px 18px 30px}
 .ct-page .ct-btns{flex-direction:column;align-items:stretch}
 .ct-page .ct-btn{white-space:normal;text-align:center}
 .ct-page .ct-strip{grid-template-columns:minmax(0,1fr);padding:6px 0}
 .ct-page .ct-strip li,.ct-page .ct-strip li:nth-child(n+4){grid-column:auto;flex-direction:row;text-align:left;gap:14px;border-left:0;border-top:1px solid var(--line);padding:12px 0}
 .ct-page .ct-strip li:first-child{border-top:0}
 .ct-page .ct-strip li,.ct-page .ct-strip li:nth-child(n+4){justify-content:flex-start}
 .ct-page .ct-quotes,.ct-page .ct-fitgrid,.ct-page .ct-steps,.ct-page .ct-plans{grid-template-columns:minmax(0,1fr)}
 .ct-page .ct-formcard{padding:24px 18px 22px;border-radius:14px}
 .ct-page .ct-panel{padding:20px 16px;border-radius:14px}
 .ct-page .ct-test{padding:22px 20px 20px}
 .ct-page .ct-faq summary{padding:12px 14px 12px 16px;font-size:16.5px}
 .ct-page .ct-faq__a{padding:0 16px 16px}
 .ct-page .ct-cta{padding:48px 18px 30px}
 .ct-page .ct-cta__ben{grid-template-columns:minmax(0,1fr)}
 .ct-page .ct-more{padding:16px}
 .ct-page .ct-rgrid{grid-template-columns:minmax(0,1fr)}
 .ct-page .ct-rg:last-child:nth-child(odd){grid-column:auto}
 .ct-page .ct-how{padding:18px 16px}
 .ct-page .ct-how ul{grid-template-columns:minmax(0,1fr)}
 .ct-page .ct-how li{border-left:0;padding:0}
 .ct-page .ct-more .ct-btn{flex:1 1 100%}
}
@container ct (max-width:420px){
 .ct-page .ct-hero h1{font-size:35px!important}
 .ct-page .ct-topicgrid{grid-template-columns:minmax(0,1fr)}
 .ct-page .ct-test cite{grid-template-columns:minmax(0,1fr)}
 .ct-page .ct-test__logo{justify-self:start;width:150px}
}
/* photos: hidden on phones (viewport ≤767px), except the hero (section map → Images); the starter's container rule must not hide them on narrow desktops */
@media (min-width:768px){.ct-page .ct-lowhide{display:block}}
@media (max-width:767px){.ct-page .ct-lowhide,.ct-page .ct-fit__photo,.ct-page .ct-cta__bg,.ct-page .ct-panel__photo,.ct-page .ct-bd{display:none!important}}
@media (prefers-reduced-motion:reduce){.ct-page *{transition:none!important}html:has(.ct-page){scroll-behavior:auto}}
"""
CSS = (CSS.replace("@@TONES", "".join(f".ct-page .c-{k}{{--tone:var(--{k})}}" for k in TONES))
       .replace("@@FADEUP", FADE_UP).replace("@@FADE", FADE))

H = []
def head(label, h2, intro=None, cls=""):
    return f'<div class="ct-head{cls}">{ks.head(X, label, h2, intro)}</div>'
def sec(sid, body, cls=""):
    H.append(f'<section id="{X}-{sid}" class="{X}-section{" " + cls if cls else ""}">{body}</section>')
def wrap(body, before=""): return f'{before}<div class="ct-wrap">{body}</div>'
def bd(slot):
    """A photo behind a section's content (U24): never read out, hidden and not downloaded on phones."""
    src, mid, w, h, _ = PHOTOS[slot]
    return (f'<figure class="ct-bd" data-img="{slot}" aria-hidden="true"><picture><source media="(max-width:767px)" srcset="{kb.GIF}">'
            f'<img src="{UP}{src}" alt="" data-standin="{mid}" width="{w}" height="{h}" loading="lazy" decoding="async"></picture></figure>')
def photo(slot, hero=False, pos="center"): return ks.img(X, UP, slot, PHOTOS[slot], None, hero, pos)
def hero_photo(slot, pos):
    """The hero photo shows on phones too (section map → Images): no 1×1 source, no ct-lowhide."""
    src, mid, w, h, _ = PHOTOS[slot]
    return (f'<figure class="ct-img" data-img="{slot}"><img src="{UP}{src}" alt="" data-standin="{mid}" width="{w}" height="{h}" '
            f'fetchpriority="high" decoding="async" style="width:100%;height:100%;object-fit:cover;object-position:{pos}"></figure>')
def ask(text, cls="ct-btn--c"): return f'<a class="ct-btn {cls}" href="#ct-enquire">{text}</a>'
def browse(text, cls): return ext(COURSES, text, f"ct-btn {cls}")
def dot(i, c): return f'<span class="ct-dot c-{c}">{I(i)}</span>'

# ---------------------------------------------------------------- 1 HERO (no eyebrow, U23; the live kicker dropped; Tweaks 1: no handwritten line)
sec("hero", f'''<div class="ct-hero"><div class="ct-hero__panel">
<h1>Customised Corporate Training in {COUNTRY}</h1>
<p class="ct-hero__sub">Tailored learning for high-performing organisations in {COUNTRY}.</p>
<p class="ct-hero__lead">Knowles Training Institute helps organisations shape training around their goals, challenges and teams, whether adapting an existing course or creating a tailored programme.</p>
<div class="ct-btns">{ask("Start Your Enquiry")}{browse("Browse Corporate Courses", "ct-btn--o")}</div>
</div><div class="ct-hero__photo">{hero_photo("IMG-01", "62% 40%")}</div></div>''', "ct-washed")

# ---------------------------------------------------------------- 2 FORMATS STRIP (the live 5 facts; Tweaks 1: a full-width band, five equal columns)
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
<aside class="ct-panel"><div class="ct-panel__photo">{photo("IMG-02", pos="50% 22%")}</div><div class="ct-panel__body"><h3>Talk to our training consultants</h3>
<ul>{"".join(f'<li><i>{I(i)}</i><div><h4>{t}</h4><p>{d}</p></div></li>' for i, t, d in panel)}</ul></div></aside></div>''', bd("BG-01")), "ct-mint")

# ---------------------------------------------------------------- 5 APPROACH (Tweaks 1: no handwritten line; white cards with a coloured top edge)
ways = [("mint", "t", "book", "Run an existing course", "Choose from our library of 1,500+ proven courses across key topics, with optional adjustments to fit your context."),
        ("cream", "o", "slide", "Customise a course", "Tailor an existing programme to your team's goals, industry and challenges."),
        ("lav", "p", "bulb", "Develop a bespoke programme", "Work with us to design a fully bespoke programme from the ground up, around your roles and desired outcomes.")]
sec("approach", wrap(
    head("Flexible ways to work together", "Three ways to build the right programme",
         "Start from a proven course, adapt one to your team or build something new. We will help you choose the route that fits your goals, team and timeline.")
    + '<div class="ct-ways">' + "".join(
        f'<div class="ct-way ct-hover c-{c}"><div class="ct-way__top">{dot(i, c)}<span class="ct-way__n">{k + 1:02d}</span></div><h3>{t}</h3><p>{d}</p></div>'
        for k, (bg, c, i, t, d) in enumerate(ways)) + "</div>"), "ct-white")

# ---------------------------------------------------------------- 6 FIT (icon colours as T2 §02: DESIGN.md → CARDS)
fit = [("target", "Objectives and content", "Focus on the outcomes that matter most to your organisation."),
       ("building", "Examples and industry context", "Use real situations from your organisation, your sector and the Taiwanese market."),
       ("team", "Activities and scenarios", "Case studies, role plays and practical exercises built around your work."),
       ("person", "Roles and experience levels", "Tailor the depth and complexity for different roles and levels."),
       ("clockf", "Duration and format", "From short workshops to multi-day programmes, in person or live online."),
       ("tree", "Sequence and pathways", "Standalone sessions or a structured development pathway.")]
sec("fit", wrap(head("Tailored to you", "What we can fit to your team", "Customisation is a conversation, not a menu. Here are some of the areas we can adapt to suit your team.")
    + f'<div class="ct-fit"><div class="ct-fit__photo">{photo("IMG-03", pos="50% 40%")}</div><div class="ct-fitgrid">'
    + "".join(f'<div class="ct-fititem ct-hover c-{D["CARDS"][k]}">{I(i)}<div><h3>{t}</h3><p>{d}</p></div></div>' for k, (i, t, d) in enumerate(fit))
    + "</div></div>"), "ct-mint")

# ---------------------------------------------------------------- 7 JOURNEY (the live 4 steps; circles teal · orange · purple · green)
steps = [("Tell us your priorities", "Your goals, the audience, rough numbers, target dates and preferred location."),
         ("We clarify the requirement", "We review what you have sent and ask about anything that would shape the programme."),
         ("We recommend an approach", "Suggested topics, format and how much customisation the requirement really needs."),
         ("You review the proposal", "Content, format, timeline and investment, with time to consider it before anything is agreed.")]
sec("journey", wrap(
    head("From enquiry to impact", "A clear next step at every stage", "From your first message to a training plan, we keep the process simple, collaborative and focused on your goals.")
    + '<ol class="ct-steps">' + "".join(
        f'<li class="ct-step c-{D["ROT"][k]}"><span class="ct-dot">{k + 1:02d}</span><div class="ct-step__card"><small>STEP {k + 1:02d}</small><h3>{t}</h3><p>{d}</p></div></li>'
        for k, (t, d) in enumerate(steps)) + "</ol>"), "ct-white")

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
# Tweaks 2 (2026-12-01): an abstract SVG header on every card (shapes in the card's colour; no scenery, U22); the other topics as plain links
HD = '<svg viewBox="0 0 320 84" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><circle cx="292" cy="6" r="62" fill="currentColor" opacity=".13"/><circle cx="292" cy="6" r="40" fill="none" stroke="currentColor" stroke-width="1.5" opacity=".3"/><path d="M0 64C54 50 104 80 160 66S262 48 320 60V84H0z" fill="currentColor" opacity=".12"/><path d="M0 72C60 60 110 86 168 74S270 58 320 68" fill="none" stroke="currentColor" stroke-width="1.5" opacity=".28"/><circle cx="150" cy="16" r="1.8" fill="currentColor" opacity=".38"/><circle cx="162" cy="16" r="1.8" fill="currentColor" opacity=".38"/><circle cx="174" cy="16" r="1.8" fill="currentColor" opacity=".38"/><circle cx="186" cy="16" r="1.8" fill="currentColor" opacity=".38"/><circle cx="198" cy="16" r="1.8" fill="currentColor" opacity=".38"/><circle cx="150" cy="27" r="1.8" fill="currentColor" opacity=".38"/><circle cx="162" cy="27" r="1.8" fill="currentColor" opacity=".38"/><circle cx="174" cy="27" r="1.8" fill="currentColor" opacity=".38"/><circle cx="186" cy="27" r="1.8" fill="currentColor" opacity=".38"/><circle cx="198" cy="27" r="1.8" fill="currentColor" opacity=".38"/><circle cx="150" cy="38" r="1.8" fill="currentColor" opacity=".38"/><circle cx="162" cy="38" r="1.8" fill="currentColor" opacity=".38"/><circle cx="174" cy="38" r="1.8" fill="currentColor" opacity=".38"/><circle cx="186" cy="38" r="1.8" fill="currentColor" opacity=".38"/><circle cx="198" cy="38" r="1.8" fill="currentColor" opacity=".38"/></svg>'
sec("topics", wrap(
    head("Training topics", "What does your team need to strengthen?", "Any of these can be customised for your organisation, or combined into a longer pathway.")
    + '<div class="ct-topicgrid">' + "".join(
        f'<a class="ct-topic ct-hover c-{c}" href="{u}" target="_blank" rel="noopener"><span class="ct-topic__hd">{HD}<span class="ct-topic__go" aria-hidden="true">{I("arrow")}</span></span>'
        f'<span class="ct-topic__body"><span class="ct-topic__ic">{I(i)}</span><h3>{t}</h3><span>{d}</span></span></a>' for i, c, t, d, u in topics) + "</div>"
    + '<div class="ct-more"><p><b>Other popular topics include:</b> ' + ", ".join(ext(u, t) for t, u in other[:-1]) + " and " + ext(other[-1][1], other[-1][0]) + ".</p>"
    + browse("Browse all 1,500+ courses", "ct-btn--c") + "</div>"), "ct-mint")

# ---------------------------------------------------------------- 9 LOCATIONS (the country's one map: ../map/map-config.json → page, 17 places in 5 regions)
M = kb.country_map(os.path.join(HERE, ".."))
plans = [("pins", "Multi-site delivery", f"across {COUNTRY}"), ("layers", "Multiple cohorts", "and phased rollouts"),
         ("flag", "Pilot sessions", "before a full rollout"), ("blend", "In-person, virtual", "or blended delivery")]
how = [("office", "In-house at your offices"), ("pins", "At an arranged venue"), ("live", "Live online for distributed teams"),
       ("award", "The same quality at every location"), ("layers", "One coordinated programme across your sites")]   # Tweaks 2: icons, no check pills
sec("locations", wrap('<div class="ct-loc"><div class="ct-loc__main">' + head("Multi-site solutions", "Planning for several teams or sites?", f"We can deliver training in-house at your offices across {COUNTRY}, or live online for distributed teams, and help you plan the sequencing, group sizes and delivery mix.")
    + f'''<div class="ct-regions"><p class="ct-stats"><span><b>{len(M.cities)}</b>locations</span><span><b>{len(M.regions)}</b>regions</span></p>
<ul class="ct-rgrid">{"".join(f'<li class="ct-rg c-{MAPROT[k]}"><div class="ct-rg__hd">{I("pin")}<b>{r}</b><em>{len(c)}</em></div><span>{", ".join(c)}</span></li>' for k, (r, c) in enumerate(M.regions))}</ul></div></div>
<div class="ct-map">{M.svg()}</div></div>
<ul class="ct-plans">{"".join(f'<li class="ct-plan">{I(i)}<span><b>{t}</b><span>{d}</span></span></li>' for i, t, d in plans)}</ul>
<div class="ct-how"><h3>How we deliver across {COUNTRY}</h3><ul>{"".join(f'<li>{I(i)}<span>{t}</span></li>' for i, t in how)}</ul></div>'''), "ct-white")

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
    head("FAQ", "Questions we are asked most", f"Here are some of the common questions we receive about customised corporate training in {COUNTRY}. Something not covered here? Add it to your enquiry and we will answer it directly.")
    + '<div class="ct-faqs">' + "".join('<div class="ct-faqcol">' + "".join(faq(q, a) for q, a in part) + "</div>" for part in (FAQS[:5], FAQS[5:])) + "</div>"), "ct-washed")

# ---------------------------------------------------------------- 12 CTA (the live words; Tweaks 1: the hero's button labels, the live page's look)
bens = ["Tailored to your goals", "Practical and relevant learning", "Support from experienced consultants", "Results that make a difference"]
sec("cta", f'''<div class="ct-cta__bg">{photo("IMG-04", pos="center 35%")}</div><div class="ct-cta">
<h2 class="ct-h2">Shape the right programme for your team</h2>
<p class="ct-cta__lead">Whether you need to adapt an existing course or build a fully tailored programme, our consultants are here to help you get real results in {COUNTRY}.</p>
<div class="ct-btns">{ask("Start Your Enquiry")}{browse("Browse Corporate Courses", "ct-btn--line")}</div>
<ul class="ct-cta__ben">{"".join(f'<li>{I("check")}<span>{b}</span></li>' for b in bens)}</ul></div>''')

# ---------------------------------------------------------------- GLOBAL FOOTER (shared/rules/footer.md): category links = hub tabs (as the Taiwan course page)
T = lambda tab: COURSES + S.tab(tab)
CATS = [("Leadership Training", T("Leadership & Management")), ("Communication Skills", T("Communication Skills")),
        ("Customer Service", T("Customer Service")), ("Soft Skills", T("Career Skills")),
        ("Problem Solving", T("Problem Solving & Decision Making")), ("Teamwork and Collaboration", T("Teamwork and Collaboration")),
        ("Personal Development", T("Personal Development")), ("Conflict Resolution", T("Conflict Resolution and Mediation"))]
H.append(ks.site_footer(X, S, CATS, spelling="UK"))   # the live Customized page 82690 is published: Quick Links include it

# Tweaks 1 (user, 2026-12-01: "Remove all handwritten taglines"): none left
assert not any("ct-hand" in x for x in H), "a handwritten line is back"

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">\n')
CSS = (ks.base_css(X, D["VARS"], D["ROT"], fonts=("Inter", "Inter")) + CSS
       + ks.map_css(X, MAPROT, style=M.page.get("style")) + ks.footer_css(X, "var(--t)", "var(--d)"))
n = ks.write_page(OUT, X, CSS, H, ks.base_js(X), FONTS)
print(f"{OUT}: {n} bytes")
