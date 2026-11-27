#!/usr/bin/env python3
"""Builds page-copy.html for the 'Customized Corporate Training in India' page (checklist sections 1-12 + footer).

  python3 -I countries/India/customized-corporate/build-page.py [out.html]   (default: page-copy.html here)
Started from products/customized-corporate/tools/starter-build.py; technique (subgrid cards, container queries, form
grid, map) from the first finished builder; the look is India's own mock-ups (DESIGN.md), the words section-map.md.
Site facts: ../DOMAIN.md · palette: DESIGN.md → Build values · backdrop images: BACKDROPS · map: ../map/india-map.json.
Spelling: US. First written 2026-11-25."""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "shared", "tools"))
sys.dont_write_bytecode = True
import kti_build as kb
import kti_starter as ks

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "..", "..", "shared", "tools", ".bridge", "out", "page.html")   # the bridge folder: no local copy (PIPELINE.md)
S = kb.site(HERE)
D = kb.design(HERE)
X = "ct"
COUNTRY = os.path.basename(os.path.dirname(HERE)).replace("-", " ")
SITE = S.url_site
UP = SITE + "/wp-content/uploads/"
COURSES = S.url("corporate training courses hub")
LUNCH = S.url("lunch talks hub")
CONTACT = S.url("contact · about")
REVIEWS = S.url("reviews")
FORM_ID = S.number("customized form id")
YEAR = "2026&ndash;2027"                     # shared/rules/footer.md
ext = kb.ext
esc = ks.esc

# photos: (path under uploads, Media ID, width, height, alt). alt "" = a stand-in (final photos at Stage 6)
PHOTOS = {"IMG-01": ("2026/11/customized-corporate-training-india-hero.webp", 82405, 1600, 1600, "A trainer in a maroon sari leading a customized workshop for three colleagues in an Indian office"),
          "IMG-02": ("2026/11/customized-corporate-training-india-fit.webp", 82406, 1600, 1600, "A trainer speaking with a team around a meeting table in a modern Indian office"),
          "IMG-03": ("2026/11/customized-corporate-training-india-cta.webp", 82404, 2400, 1000, "The Gateway of India on the Mumbai waterfront under a pink and violet dusk sky")}

# backdrop images (user, 2026-11-25): slot → final (path under uploads, Media ID, width, height); None = an empty slot with a faint
# wash until ChatGPT's image (no drawn scenery, design rule U22). White lines on black (screen): BG-01, BG-03. Grey lines on white (multiply): the others. The plain ground disappears.
BACKDROPS = {"BG-01": ("2026/11/customized-corporate-training-india-bg-01-hero.webp", 82418, 1000, 1000),
             "BG-02": ("2026/11/customized-corporate-training-india-bg-02-why.webp", 82417, 1600, 1000),
             "BG-03": ("2026/11/customized-corporate-training-india-bg-03-enquire.webp", 82416, 1600, 800),
             "BG-04": ("2026/11/customized-corporate-training-india-bg-04-approach.webp", 82415, 2400, 800),
             "BG-05": ("2026/11/customized-corporate-training-india-bg-05-journey.webp", 82414, 1600, 1000),
             "BG-06": ("2026/11/customized-corporate-training-india-bg-06-locations.webp", 82413, 2400, 800),
             "BG-07": ("2026/11/customized-corporate-training-india-bg-07-faq.webp", 82412, 2400, 800),
             # Tweaks 4 (user, 2026-11-26: "more backdrop images (subtle) … spaced out"): line art already in the library, white on black,
             # turned into blue-grey lines in CSS. BG-08 = the course page's floral corner, BG-09 = this page's hero mandala.
             "BG-08": ("2026/11/course-india-bg-01-cta.webp", 82444, 1600, 1000),
             "BG-09": ("2026/11/customized-corporate-training-india-bg-01-hero.webp", 82418, 1000, 1000)}

# ---------------------------------------------------------------- icons (24x24)
LINE = {
 "building": '<path d="M4 21V9h5v12M9 21V4h7v17M16 21v-9h4v9M2 21h20"/><path d="M11.5 7.5h2M11.5 11h2M11.5 14.5h2M6 12h1M6 15h1M18 15h0M18 18h0"/>',
 "screen": '<rect x="3" y="4" width="18" height="12" rx="1.5"/><path d="M2 4h20M12 16v4M8 20.5h8"/><path d="M7.5 12.5l3-3.5 2.5 2 3.5-4"/>',
 "people": '<circle cx="12" cy="7" r="3"/><circle cx="5" cy="9" r="2.3"/><circle cx="19" cy="9" r="2.3"/><path d="M6.5 20c0-3.4 2.4-6 5.5-6s5.5 2.6 5.5 6M1.5 18c0-2.6 1.5-4.4 3.5-4.4M22.5 18c0-2.6-1.5-4.4-3.5-4.4"/>',
 "books": '<path d="M4 4h4v16H4zM10 4h4v16h-4z"/><path d="M15.5 5.2l3.8-1 3 15.4-3.8 1z"/>',
 "target": '<circle cx="11" cy="13" r="8.5"/><circle cx="11" cy="13" r="4.8"/><circle cx="11" cy="13" r="1.3"/><path d="M11 13l8-8M17 3.5l.3 3.2 3.2.3 1.8-1.8-2.6-.8-.9-2.6z"/>',
 "check": '<path d="M5 12.5l4.5 4.5L19 7"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "plus": '<path d="M12 4v16M4 12h16"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.5 3.8 5.5 3.8 9s-1.3 6.5-3.8 9c-2.5-2.5-3.8-5.5-3.8-9S9.5 5.5 12 3z"/>',
 "pin": '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>',
 "lock": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
 "route": '<circle cx="12" cy="5" r="2.6"/><circle cx="5" cy="18" r="2.6"/><circle cx="19" cy="18" r="2.6"/><circle cx="12" cy="12.5" r="1.7"/><path d="M12 7.6v3.2M10.6 13.6l-3.6 2.8M13.4 13.6l3.6 2.8"/>',
 "headset": '<path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="13" width="4" height="6" rx="1.5"/><rect x="17" y="13" width="4" height="6" rx="1.5"/><path d="M19 19c0 1.5-2 2.5-5 2.5"/>',
}
FILL = {   # solid icons, as the mock-up's
 "doc": '<path fill="currentColor" d="M6.5 2h8l5 5v13.5a1.5 1.5 0 0 1-1.5 1.5H6.5A1.5 1.5 0 0 1 5 20.5v-17A1.5 1.5 0 0 1 6.5 2z"/><path d="M14.5 2v5h5" fill="none" stroke="#fff" stroke-width="1.2"/><path d="M8 11.5h8M8 14.5h8M8 17.5h5" stroke="#fff" stroke-width="1.5" stroke-linecap="round"/>',
 "bolt": '<path fill="currentColor" d="M13.5 1.5L4.5 13.6h6L9 22.5l10.5-13h-6.3l3-8z"/>',
 "chat": '<path fill="currentColor" d="M12 2.5c5.5 0 10 3.5 10 8s-4.5 8-10 8c-.9 0-1.8-.1-2.6-.3L5 21.3l.4-4.4C3.3 15.4 2 13.1 2 10.5c0-4.5 4.5-8 10-8z"/><g fill="#fff"><circle cx="7.7" cy="10.5" r="1.3"/><circle cx="12" cy="10.5" r="1.3"/><circle cx="16.3" cy="10.5" r="1.3"/></g>',
 "gear": '<path fill="currentColor" d="M10.3 2h3.4l.5 2.7 1.7.7 2.3-1.6 2.4 2.4-1.6 2.3.7 1.7 2.7.5v3.4l-2.7.5-.7 1.7 1.6 2.3-2.4 2.4-2.3-1.6-1.7.7-.5 2.7h-3.4l-.5-2.7-1.7-.7-2.3 1.6-2.4-2.4 1.6-2.3-.7-1.7L2 13.7v-3.4l2.7-.5.7-1.7-1.6-2.3 2.4-2.4 2.3 1.6 1.7-.7z"/><circle cx="12" cy="12" r="3.3" fill="var(--hole,#fff)"/>',
 "bulb": '<path fill="currentColor" d="M12 4.5a6 6 0 0 1 3.6 10.8c-.6.5-1 1.2-1 1.9v.8H9.4v-.8c0-.7-.4-1.4-1-1.9A6 6 0 0 1 12 4.5z"/><path fill="currentColor" d="M9.6 19h4.8v1.2a1.3 1.3 0 0 1-1.3 1.3h-2.2a1.3 1.3 0 0 1-1.3-1.3z"/><path d="M12 .8v1.7M4.1 3.9l1.2 1.2M19.9 3.9l-1.2 1.2M1.3 10.8H3M21 10.8h1.7" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>',
 "bars": '<g fill="currentColor"><rect x="3" y="13" width="4.6" height="8" rx=".8"/><rect x="9.7" y="8.5" width="4.6" height="12.5" rx=".8"/><rect x="16.4" y="3" width="4.6" height="18" rx=".8"/></g>',
 "rise": '<g fill="currentColor"><rect x="3" y="16" width="3.6" height="5.5" rx=".6"/><rect x="8" y="13" width="3.6" height="8.5" rx=".6"/><rect x="13" y="14.5" width="3.6" height="7" rx=".6"/><rect x="18" y="10" width="3.6" height="11.5" rx=".6"/></g><path d="M3 11.5l5.5-4.5 4.5 3.2 7-6.7M16 3h4.5v4.5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>',
 "team": '<g fill="currentColor"><circle cx="12" cy="6.5" r="3.3"/><circle cx="4.8" cy="8.8" r="2.3"/><circle cx="19.2" cy="8.8" r="2.3"/><path d="M6.3 19.5c0-4 2.3-7 5.7-7s5.7 3 5.7 7z"/><path d="M1 18c0-3 1.3-5.2 3.8-5.2.8 0 1.5.2 2 .6C5.5 14.7 4.9 16.3 4.8 18zM23 18c0-3-1.3-5.2-3.8-5.2-.8 0-1.5.2-2 .6 1.3 1.3 1.9 2.9 2 4.6z"/></g>',
 "person": '<g fill="currentColor"><circle cx="12" cy="7" r="4.2"/><path d="M4 21c0-5 3-8 8-8s8 3 8 8z"/></g>',
 "talk": '<path fill="currentColor" d="M3.5 3h12A1.5 1.5 0 0 1 17 4.5v8a1.5 1.5 0 0 1-1.5 1.5H8l-4 3.5V14h-.5A1.5 1.5 0 0 1 2 12.5v-8A1.5 1.5 0 0 1 3.5 3z"/><path fill="currentColor" opacity=".6" d="M19 8h1.5A1.5 1.5 0 0 1 22 9.5v7a1.5 1.5 0 0 1-1.5 1.5H20v3l-3.5-3h-5.5a1.5 1.5 0 0 1-1.3-.8l.9-.7h5.4a3 3 0 0 0 3-3z"/><g fill="#fff"><circle cx="6.5" cy="8.5" r="1.1"/><circle cx="9.7" cy="8.5" r="1.1"/><circle cx="12.9" cy="8.5" r="1.1"/></g>',
 "meet": '<g fill="currentColor"><circle cx="12" cy="4.5" r="2.5"/><circle cx="4.5" cy="11" r="2.3"/><circle cx="19.5" cy="11" r="2.3"/><path d="M8 11.5c0-2.4 1.6-4 4-4s4 1.6 4 4z"/><path d="M.8 19c0-3 1.4-5 3.7-5 1.7 0 3 1 3.5 2.7h8c.5-1.7 1.8-2.7 3.5-2.7 2.3 0 3.7 2 3.7 5z"/><rect x="8.7" y="13" width="6.6" height="2.3" rx="1"/></g>',
 "leaf": '<g fill="currentColor"><path d="M12.5 12.5c0-5 3.5-9 9.5-9.5.3 6-3 10-9.5 9.5z"/><path d="M11 15C10.5 10.5 7.5 7.5 2 7.5 2 13 5.5 15.8 11 15z"/></g><path d="M11 22c0-5 2-9 6-13M11 17.5C9.5 14.5 7.5 12.5 5 11" fill="none" stroke="var(--hole,#fff)" stroke-width="1"/><path d="M10.8 22c0-2.5.5-4.8 1.5-7" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/>',
 "head": '<g fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 14v-2a8 8 0 0 1 16 0v2"/><path d="M19 19c0 1.5-2 2.5-5 2.5"/></g><g fill="currentColor"><rect x="2.5" y="12.5" width="5" height="7" rx="1.8"/><rect x="16.5" y="12.5" width="5" height="7" rx="1.8"/></g>',
 "grid": '<g fill="currentColor"><rect x="3" y="3" width="4.8" height="4.8" rx="1"/><rect x="9.6" y="3" width="4.8" height="4.8" rx="1"/><rect x="16.2" y="3" width="4.8" height="4.8" rx="1"/><rect x="3" y="9.6" width="4.8" height="4.8" rx="1"/><rect x="9.6" y="9.6" width="4.8" height="4.8" rx="1"/><rect x="16.2" y="9.6" width="4.8" height="4.8" rx="1"/><rect x="3" y="16.2" width="4.8" height="4.8" rx="1"/><rect x="9.6" y="16.2" width="4.8" height="4.8" rx="1"/><rect x="16.2" y="16.2" width="4.8" height="4.8" rx="1"/></g>',
 "quote": '<path fill="currentColor" d="M3 19v-6c0-5 2.5-8.2 7-9.5l.8 1.9C8.2 6.5 7 8.4 6.9 11H10v8zm11 0v-6c0-5 2.5-8.2 7-9.5l.8 1.9c-2.6 1.1-3.8 3-3.9 5.6H21v8z"/>',
 "linkedin": '<path fill="currentColor" d="M4.980 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.5h4V21H3zM9.5 9.5h3.8v1.6h.1c.5-1 1.8-2 3.8-2 4 0 4.8 2.6 4.8 6V21h-4v-5.1c0-1.2 0-2.8-1.7-2.8s-2 1.3-2 2.7V21h-4z"/>',
 "facebook": '<path fill="currentColor" d="M14 8.5V6.8c0-.8.2-1.3 1.4-1.3H17V2.3c-.3 0-1.3-.1-2.5-.1-2.5 0-4.2 1.5-4.2 4.3v2H7.6v3.6h2.7V21h3.7v-8.9h2.8l.4-3.6H14z"/>',
}
I = kb.icons(LINE, FILL)

# ---------------------------------------------------------------- CSS (on top of kti_starter's base; every rule is .ct-page …)
CSS = r"""
.ct-page{--t2:#026D74;--g2:#9E6B06;--m3:#8B1249;--line:#E2E0D8;--mut:#56657A;--pad:48px;
 --hf:'Newsreader',Georgia,'Times New Roman',serif;--gut:max(32px,calc((100cqi - 1200px)/2 + 32px));
 container:ct / inline-size;background:var(--cr);font-size:17px;line-height:1.55;overflow-x:clip;-webkit-font-smoothing:antialiased}
html:has(.ct-page){scroll-behavior:smooth}
body:has(.ct-page) .fusion-footer{display:none!important}
body:has(.ct-page) #main{padding:0!important}
.ct-page h1,.ct-page h2,.ct-page h3{letter-spacing:-.018em}
.ct-page cite{font-style:normal}
.ct-page .ct-section{scroll-margin-top:80px}
.ct-page .ct-wrap{position:relative;z-index:1;padding:0 32px}
.ct-page .ct-white{background:#fff}
.ct-page .ct-blue{background:#EDF3F7}
.ct-page .ct-head{max-width:880px;margin-bottom:28px}
.ct-page .ct-eyebrow{font-size:13.5px;font-weight:700;letter-spacing:.15em;line-height:1.4;color:var(--m);margin:0 0 6px}
.ct-page .ct-h2{font-size:clamp(29px,3.9cqi,44px)!important;line-height:1.1;margin-bottom:0;text-wrap:balance}
.ct-page p{text-wrap:pretty}
.ct-page .ct-intro{font-size:18px;max-width:800px;margin:12px 0 0}
.ct-page .c-t{--c:var(--t2)}
.ct-page .c-b{--c:var(--b)}
.ct-page .ct-ic{color:var(--c)}
.ct-page .ct-ic svg{width:100%;height:100%}
/* backdrop images (BG-01…09): behind the content, no height of their own (U24); Tweaks 5 (user, 2026-11-27): the fades are back but light, the art stays clearly visible; .is-empty = a faint wash until the image arrives (U22) */
.ct-page .ct-bd{position:absolute!important;margin:0!important;pointer-events:none;mix-blend-mode:multiply}
.ct-page .ct-bd img{display:block;width:100%;height:100%;max-width:none;object-fit:cover;object-position:50% 100%}
.ct-page .ct-bd--hero{right:-70px;top:-110px;width:340px;height:340px;mix-blend-mode:screen;opacity:.16}
.ct-page .ct-bd--mon{right:0;bottom:-34px;width:var(--mw);aspect-ratio:16/10;opacity:.46}
.ct-page #ct-journey .ct-bd--mon{bottom:-14px}
.ct-page .ct-bd--enq{left:0;right:0;bottom:0;width:min(100%,480px);margin:0 auto!important;aspect-ratio:2/1;mix-blend-mode:screen;opacity:.28;-webkit-mask-image:linear-gradient(90deg,transparent,#000 12%,#000 88%,transparent);mask-image:linear-gradient(90deg,transparent,#000 12%,#000 88%,transparent)}
/* skyline strip: anchored at the section's foot behind the content; full strength for its bottom 70px, then fades out upwards by 190px */
.ct-page .ct-bd--strip{left:0;right:0;bottom:0;aspect-ratio:3/1;opacity:.4;-webkit-mask-image:linear-gradient(0deg,#000 70px,transparent 190px);mask-image:linear-gradient(0deg,#000 70px,transparent 190px)}
.ct-page .ct-bd.is-empty{mix-blend-mode:normal;opacity:1;-webkit-mask-image:none;mask-image:none}
.ct-page .ct-bd--hero.is-empty{background:radial-gradient(closest-side,rgba(143,176,207,.16),transparent)}
.ct-page .ct-bd--mon.is-empty{background:radial-gradient(closest-side,rgba(8,150,152,.1),transparent)}
.ct-page .ct-bd--enq.is-empty{width:auto;height:110px;aspect-ratio:auto;background:linear-gradient(0deg,rgba(143,176,207,.16),transparent)}
.ct-page .ct-bd--strip.is-empty{aspect-ratio:auto;height:72px;background:linear-gradient(0deg,rgba(0,38,65,.07),transparent)}
.ct-page .ct-wrap:has(.ct-bd--mon){z-index:auto;--mw:clamp(190px,25cqi,310px)}
/* BG-08 topics (floral corner, top right) · BG-09 reviews (mandala, right of the heading): placed away from the skylines at the foot of the
   sections above them (Tweaks 4). White-on-black art: inverted, then a blue-grey screened over it, so the lines match the other backdrops */
.ct-page #ct-topics,.ct-page #ct-testimonials{position:relative;overflow:clip}
.ct-page .ct-bd--corner,.ct-page .ct-bd--ring{isolation:isolate}
.ct-page .ct-bd--corner::after,.ct-page .ct-bd--ring::after{content:"";position:absolute;inset:0;background:#2F5675;mix-blend-mode:screen}
.ct-page .ct-bd--corner img,.ct-page .ct-bd--ring img{filter:invert(1)}
.ct-page .ct-bd--corner{right:0;top:0;width:clamp(280px,36cqi,440px);aspect-ratio:16/10;opacity:.64;-webkit-mask-image:linear-gradient(200deg,#000 42%,transparent 86%);mask-image:linear-gradient(200deg,#000 42%,transparent 86%)}
.ct-page .ct-bd--corner img{transform:rotate(180deg);object-position:0 100%}
.ct-page .ct-bd--ring{right:-150px;top:14px;width:clamp(300px,34cqi,420px);aspect-ratio:1;opacity:.36;-webkit-mask-image:radial-gradient(closest-side,#000 76%,transparent);mask-image:radial-gradient(closest-side,#000 76%,transparent)}
.ct-page .ct-headrow{position:relative;margin-bottom:30px}
.ct-page .ct-headrow .ct-head{position:relative;z-index:1;margin-bottom:0;padding-bottom:4px}
/* buttons */
.ct-page .ct-btns{display:flex;gap:14px;flex-wrap:wrap}
.ct-page .ct-btn{justify-content:center;gap:10px;min-height:52px;padding:2px 20px 0;border-radius:8px;font-weight:600;font-size:16.5px;line-height:1.2;white-space:nowrap;border:2px solid transparent;transition:background .25s,border-color .25s,color .25s,transform .25s}
.ct-page .ct-btn svg{width:18px;height:18px;margin-top:-2px;flex:none}
.ct-page .ct-btn:hover{transform:translateY(-2px)}
.ct-page .ct-btn--m{background:var(--m);color:#fff!important}
.ct-page .ct-btn--m:hover{background:var(--m3)}
.ct-page .ct-btn--w{background:#fff;color:var(--n)!important}
.ct-page .ct-btn--w:hover{background:#F3EEE2}
.ct-page .ct-btn--cream{background:#FFF3DC;color:var(--n)!important}
.ct-page .ct-btn--cream:hover{background:#fff}
.ct-page .ct-btn--line{background:transparent;color:#fff!important;border-color:rgba(255,255,255,.85)}
.ct-page .ct-btn--line:hover{background:rgba(255,255,255,.14)}
/* cards: base hover (D4) uses --c, the card's own colour */
.ct-page .ct-card{border:1px solid var(--line);border-radius:12px;padding:0;box-shadow:none}
.ct-page .ct-hover{transition:transform .35s cubic-bezier(.2,.7,.2,1),box-shadow .35s cubic-bezier(.2,.7,.2,1)}
.ct-page .ct-tick{flex:0 0 24px;width:24px;height:24px;border-radius:50%;background:var(--t2);color:#fff;display:flex;align-items:center;justify-content:center}
.ct-page .ct-tick svg{width:14px;height:14px;stroke-width:2.8}

/* 1 HERO */
.ct-page #ct-hero{padding:0;background:var(--n)}
.ct-page .ct-hero{display:grid;grid-template-columns:minmax(0,54fr) minmax(0,46fr);align-items:stretch}
.ct-page .ct-hero__panel{position:relative;overflow:hidden;padding:60px 36px 56px var(--gut)}
.ct-page .ct-hero__panel>*{position:relative}
.ct-page .ct-hero h1{color:#fff;font-size:clamp(38px,5.1cqi,64px)!important;line-height:1.03;margin-bottom:18px}
.ct-page .ct-hero h1 span{display:block;color:#F2A72B}
.ct-page .ct-hero__sub{color:#fff;font-size:clamp(18px,1.85cqi,21px);line-height:1.45;max-width:540px;margin:0 0 12px}
.ct-page .ct-hero__lead{color:rgba(255,255,255,.8);font-size:16.5px;max-width:540px;margin:0 0 28px}
.ct-page .ct-hero__photo{position:relative;min-height:100%}
.ct-page .ct-hero__photo .ct-img{position:absolute;inset:0;border-radius:0}
/* 2 FORMATS STRIP */
.ct-page #ct-formats{background:var(--n);padding:0;border-top:1px solid rgba(255,255,255,.14)}
.ct-page .ct-strip{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));padding:22px 0}
.ct-page .ct-strip li{display:flex;align-items:center;gap:13px;padding:2px 16px;border-left:1px solid rgba(255,255,255,.26);color:rgba(255,255,255,.86);font-size:15px;line-height:1.3}
.ct-page .ct-strip li:first-child{border-left:0;padding-left:0}
.ct-page .ct-strip li:last-child{padding-right:0}
.ct-page .ct-strip strong{display:block;color:#fff;font-weight:600;font-size:16px}
.ct-page .ct-strip .ct-ic{flex:0 0 36px;width:36px;height:36px;color:#F2A72B}

/* 3 WHY: speech bubbles */
.ct-page .ct-quotes{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px;margin-bottom:44px}
.ct-page .ct-quote{position:relative;border-radius:14px;background:var(--bg);padding:22px 20px 24px;display:flex;gap:10px;color:var(--c)}
.ct-page .ct-quote::after{content:"";position:absolute;left:30px;top:calc(100% - 1px);width:30px;height:18px;background:var(--bg);clip-path:polygon(0 0,100% 0,6% 100%)}
.ct-page .ct-quote>svg{flex:0 0 18px;width:18px;height:18px;margin-top:4px;color:var(--c)}
.ct-page .ct-quote blockquote{font-size:17.5px;line-height:1.5;color:var(--n);font-weight:500}
.ct-page .ct-promises{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));background:#fff;border:1px solid var(--line);border-radius:12px;padding:26px 8px;box-shadow:0 14px 34px -26px rgba(0,38,65,.5)}
.ct-page .ct-promise{display:flex;gap:18px;align-items:flex-start;padding:2px 22px;border-left:1px solid #CFD6DC}
.ct-page .ct-promise:first-child{border-left:0}
.ct-page .ct-promise .ct-ic{flex:0 0 42px;width:42px;height:42px}
.ct-page .ct-promise h3{font-size:20px;margin-bottom:4px}
.ct-page .ct-promise p{font-size:16px}

/* 4 ENQUIRY: navy panel beside the white form card */
.ct-page .ct-enq{display:grid;grid-template-columns:minmax(0,.86fr) minmax(0,1fr);gap:24px;align-items:stretch}
.ct-page .ct-enq__panel{position:relative;overflow:hidden;border-radius:16px;background:linear-gradient(165deg,#002641 0%,#063451 60%,#0B4464 100%);color:#fff;padding:48px 40px;display:flex;align-items:center}
.ct-page .ct-enq__panel>div{position:relative;z-index:1}
.ct-page .ct-enq__panel .ct-eyebrow{color:#F2A72B}
.ct-page .ct-enq__panel .ct-h2{color:#fff;font-size:clamp(30px,3.7cqi,42px)!important}
.ct-page .ct-enq__panel .ct-intro{color:rgba(255,255,255,.9);font-size:17.5px}
.ct-page .ct-enq__panel .ct-head{margin-bottom:24px}
.ct-page .ct-enq__list{display:grid;gap:14px}
.ct-page .ct-enq__list li{display:flex;gap:14px;align-items:center;font-size:17px;font-weight:500;line-height:1.3;color:#fff}
.ct-page .ct-enq__list i{flex:0 0 42px;width:42px;height:42px;border-radius:50%;background:rgba(255,255,255,.12);color:#F2A72B;display:flex;align-items:center;justify-content:center;--hole:#1d4561}
.ct-page .ct-enq__list i svg{width:21px;height:21px}
.ct-page .ct-enq__mail{display:flex;gap:10px;align-items:center;margin:22px 0 0!important;padding-top:18px;border-top:1px solid rgba(255,255,255,.2);font-size:16px;color:rgba(255,255,255,.86)}
.ct-page .ct-enq__mail svg{flex:none;width:20px;height:20px;color:#F2A72B}
.ct-page .ct-enq__mail a{color:#fff!important;font-weight:600;border-bottom:1px solid rgba(255,255,255,.5)}
.ct-page .ct-formcard{background:#fff;border:1px solid var(--line);border-radius:16px;box-shadow:0 18px 40px -30px rgba(0,38,65,.55);padding:30px 32px}
.ct-page .ct-formhead{margin-bottom:18px}
.ct-page .ct-formlabel{display:flex;align-items:center;gap:12px;font-size:13px;font-weight:700;letter-spacing:.15em;text-transform:uppercase;color:var(--m);margin:0 0 8px}
.ct-page .ct-formlabel::before{content:"";width:28px;height:2px;background:var(--g)}
.ct-page .ct-formhead h3{font-size:25px;margin-bottom:4px}
.ct-page .ct-formhead p{margin:0}
.ct-page .ct-formhead p:last-child{font-size:15.5px;color:var(--mut)}
.ct-page .ct-formnote{display:flex;gap:8px;align-items:flex-start;font-size:14px;line-height:1.5;color:var(--mut);margin:14px 0 0}
.ct-page .ct-formnote svg{flex:0 0 16px;width:16px;height:16px;margin-top:2px}
.ct-page .ct-formnote a{color:var(--m)!important;border-bottom:1px solid currentColor}
/* Forminator (form 82395) */
.ct-page .ct-form{container:ctf / inline-size}
.ct-page .ct-form .forminator-ui.forminator-custom-form{margin:0!important;padding:0!important;background:none!important;border:0!important;display:grid!important;grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:14px}
.ct-page .ct-form .forminator-ui.forminator-custom-form>*{grid-column:1/-1}
.ct-page .ct-form .forminator-ui.forminator-custom-form>.forminator-row{margin:0 0 14px!important;gap:14px}
.ct-page .ct-form .forminator-ui.forminator-custom-form>.forminator-row>.forminator-col{padding:0!important}
.ct-page .ct-form .forminator-ui.forminator-custom-form>.forminator-row-last{margin-bottom:0!important}
/* the two field pairs stay side by side on tablets too (Forminator stacks them below 783px) and stack in a narrow card */
.ct-page .ct-form .forminator-ui .forminator-row:has(#name-1),.ct-page .ct-form .forminator-ui .forminator-row:has(#email-1){display:contents!important}
.ct-page .ct-form .forminator-ui #name-1,.ct-page .ct-form .forminator-ui #phone-1,.ct-page .ct-form .forminator-ui #email-1,.ct-page .ct-form .forminator-ui #text-1{grid-column:auto;min-width:0;padding:0!important;margin:0 0 14px!important}
@container ctf (max-width:330px){.ct-page .ct-form .forminator-ui.forminator-custom-form{grid-template-columns:minmax(0,1fr)}}
.ct-page .ct-form .forminator-ui .forminator-label{display:block!important;font-size:14.5px!important;font-weight:600!important;color:var(--n)!important;margin:0 0 6px!important;font-family:var(--bf)!important}
.ct-page .ct-form .forminator-ui .forminator-required{color:#C4162A!important}
.ct-page .ct-form .forminator-ui input.forminator-input,.ct-page .ct-form .forminator-ui textarea.forminator-textarea{width:100%!important;height:46px!important;border:1px solid #C9D0D6!important;border-radius:6px!important;background:#fff!important;padding:2px 14px 0!important;font-size:15.5px!important;color:var(--n)!important;font-family:var(--bf)!important;box-shadow:none!important}
.ct-page .ct-form .forminator-ui textarea.forminator-textarea{height:auto!important;min-height:108px!important;padding:12px 14px!important}
.ct-page .ct-form .forminator-ui input.forminator-input:focus,.ct-page .ct-form .forminator-ui textarea.forminator-textarea:focus{border-color:var(--m)!important;box-shadow:0 0 0 3px rgba(169,25,90,.14)!important;outline:0!important}
.ct-page .ct-form .forminator-ui .iti{display:block!important;width:100%!important}
.ct-page .ct-form .forminator-ui .iti input[type=text],.ct-page .ct-form .forminator-ui .iti input[type=tel]{padding-left:92px!important}
.ct-page .ct-form .forminator-ui .forminator-checkbox-box{border-color:var(--m)!important}
.ct-page .ct-form .forminator-ui .forminator-checkbox__label,.ct-page .ct-form .forminator-ui .forminator-consent__label{font-family:var(--bf)!important}
.ct-page .ct-form .forminator-ui .forminator-button-submit{display:flex!important;align-items:center;justify-content:center;width:100%!important;height:52px!important;background:var(--m)!important;color:#fff!important;border:0!important;border-radius:8px!important;font-size:17.5px!important;font-weight:600!important;font-family:var(--bf)!important;transition:background .25s}
.ct-page .ct-form .forminator-ui .forminator-button-submit:hover{background:var(--m3)!important}
.ct-page .ct-form .forminator-ui .forminator-button-submit::after{content:"\2192";margin-left:10px}
.ct-page .ct-form .forminator-module-edit-link{display:none!important}
.ct-page .ct-form .forminator-ui .forminator-field-textarea .forminator-description{display:none!important}
.ct-page .ct-form .forminator-g-recaptcha iframe{width:304px!important;max-width:none!important}
@container ctf (max-width:303px){.ct-page .ct-form .forminator-g-recaptcha{transform:scale(.8);transform-origin:0 0;width:243px!important;height:63px!important;overflow:visible!important}}

/* 5 APPROACH: number + pill / title / text + icon rows are shared by the three cards (subgrid) */
.ct-page .ct-head--mid{max-width:none;text-align:center}
.ct-page .ct-head--mid .ct-eyebrow{display:flex;align-items:center;justify-content:center;gap:22px}
.ct-page .ct-head--mid .ct-eyebrow::before,.ct-page .ct-head--mid .ct-eyebrow::after{content:"";width:64px;height:1px;background:#8FA0B2}
.ct-page .ct-head--mid .ct-intro{max-width:760px;margin:12px auto 0}
.ct-page .ct-ways{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.ct-page .ct-way{border-radius:14px;background:var(--bg);padding:24px 24px 22px 26px;display:grid;grid-template-columns:minmax(0,1fr) 60px;gap:8px 12px;align-content:start}
@supports (grid-template-rows:subgrid){.ct-page .ct-way{grid-row:span 3;grid-template-rows:subgrid}}
.ct-page .ct-way__top,.ct-page .ct-way h3{grid-column:1/-1}
.ct-page .ct-way__top{display:flex;align-items:center;gap:8px 14px;flex-wrap:wrap}
.ct-page .ct-way__n{font-family:var(--hf);font-weight:700;font-size:56px;line-height:1;letter-spacing:-.02em;color:var(--num)}
.ct-page .ct-way__tag{font-size:15px;font-weight:600;line-height:1.2;color:var(--n);background:var(--pill);border-radius:20px;padding:7px 14px 6px;font-family:var(--hf);white-space:nowrap}
.ct-page .ct-way h3{font-size:24px}
.ct-page .ct-way p{font-size:16.5px;margin:0}
.ct-page .ct-way__ic{justify-self:end;align-self:end;width:60px;height:60px;border-radius:50%;background:var(--pill);color:var(--num);display:flex;align-items:center;justify-content:center;--hole:var(--pill)}
.ct-page .ct-way__ic svg{width:31px;height:31px}
.ct-page .ct-band{display:flex;align-items:center;gap:14px 20px;flex-wrap:wrap;margin-top:22px;padding:16px 18px 16px 22px;border-radius:12px;background:#fff;border:1px solid var(--line)}
.ct-page .ct-band .ct-ic{flex:0 0 40px;width:40px;height:40px}
.ct-page .ct-band p{flex:1 1 260px;margin:0;font-size:16.5px;line-height:1.4}
.ct-page .ct-band strong{display:block;font-family:var(--hf);font-size:21px;letter-spacing:-.015em;color:var(--n)}

/* 6 FIT: the photo is exactly as tall as the cards (U13) */
.ct-page .ct-fit{display:grid;grid-template-columns:minmax(0,44fr) minmax(0,56fr);gap:18px;align-items:stretch}
.ct-page .ct-fit__photo{position:relative;min-height:100%}
.ct-page .ct-fit__photo .ct-img{position:absolute;inset:0;border-radius:12px}
.ct-page .ct-fitgrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-auto-rows:1fr;gap:14px}
.ct-page .ct-fitcard{border-color:color-mix(in srgb,var(--c) 26%,#fff);background:color-mix(in srgb,var(--c) 4%,#fff);padding:20px 18px;display:flex;gap:16px;align-items:center}
.ct-page .ct-fitcard .ct-ic{flex:0 0 40px;width:40px;height:40px}
.ct-page .ct-fitcard h3{font-size:19px;margin-bottom:4px}
.ct-page .ct-fitcard p{font-size:15.8px;line-height:1.5}

/* 7 JOURNEY */
.ct-page .ct-steps{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;text-align:center}
.ct-page .ct-step{position:relative;display:grid;grid-template-columns:minmax(0,1fr);align-content:start}
@supports (grid-template-rows:subgrid){.ct-page .ct-step{grid-row:span 3;grid-template-rows:subgrid;row-gap:0}}
.ct-page .ct-step__n{width:92px;height:92px;border-radius:50%;background:var(--c);color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;margin:0 auto 16px;font-family:var(--hf);line-height:1}
.ct-page .ct-step__n small{font-size:14px;font-weight:600;letter-spacing:.06em;margin-bottom:3px}
.ct-page .ct-step__n b{font-size:32px;font-weight:600}
.ct-page .ct-step:not(:last-child)::after{content:"";position:absolute;top:46px;left:calc(50% + 66px);right:calc(-50% + 52px);border-top:1.5px solid #5F7489}
.ct-page .ct-step:not(:last-child)::before{content:"";position:absolute;top:41.5px;right:calc(-50% + 53px);width:9px;height:9px;border:solid #5F7489;border-width:1.5px 1.5px 0 0;transform:rotate(45deg)}
.ct-page .ct-step h3{font-size:21.5px;margin-bottom:6px}
.ct-page .ct-step p{font-size:16.5px;max-width:250px;margin:0 auto}

/* 8 TOPICS (Tweaks 5, user 2026-11-27: redesign, an arrow instead of "Explore courses"): white card, a top rule in the topic's colour,
   a soft circle top right, the icon on a colour tile, name and one line, then the number, a hairline and a round arrow button that fills
   on hover / focus. The whole card is the link (aria-label names it); See all is the navy card with gold */
.ct-page .ct-topicgrid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}
.ct-page .ct-topic{position:relative;display:flex;flex-direction:column;overflow:hidden;background:#fff;border-color:color-mix(in srgb,var(--c) 22%,var(--line));border-radius:14px;padding:24px 22px 18px;color:var(--n)!important;box-shadow:0 14px 30px -26px rgba(0,38,65,.5)}
.ct-page .ct-topic::before{content:"";position:absolute;left:0;right:0;top:0;height:4px;background:var(--c)}
.ct-page .ct-topic::after{content:"";position:absolute;right:-56px;top:-56px;width:160px;height:160px;border-radius:50%;background:color-mix(in srgb,var(--c) 8%,transparent);transition:transform .45s cubic-bezier(.2,.7,.2,1)}
.ct-page .ct-topic>*{position:relative;z-index:1}
.ct-page .ct-topic:hover{transform:translateY(-5px);box-shadow:0 22px 40px -22px color-mix(in srgb,var(--c) 65%,transparent)}
.ct-page .ct-topic:hover::after{transform:scale(1.3)}
.ct-page .ct-topic:focus-visible{outline:3px solid var(--c);outline-offset:3px}
.ct-page .ct-topic__ic{width:56px;height:56px;border-radius:14px;background:var(--c);color:#fff;--hole:var(--c);display:flex;align-items:center;justify-content:center;margin-bottom:18px;box-shadow:0 12px 22px -14px var(--c);transition:transform .35s cubic-bezier(.2,.7,.2,1)}
.ct-page .ct-topic__ic svg{width:30px;height:30px}
.ct-page .ct-topic:hover .ct-topic__ic{transform:rotate(-5deg) scale(1.05)}
.ct-page .ct-topic h3{font-family:var(--hf)!important;font-size:20.5px;font-weight:700;letter-spacing:-.01em;line-height:1.15;margin:0 0 6px;color:var(--n)}
.ct-page .ct-topic__txt{font-size:15.2px;line-height:1.45;color:var(--mut)}
.ct-page .ct-topic__foot{display:flex;align-items:center;gap:12px;margin-top:auto;padding-top:18px}
.ct-page .ct-topic__foot::before{content:"";order:1;flex:1;height:1px;background:color-mix(in srgb,var(--c) 25%,var(--line))}
.ct-page .ct-topic__no{font-family:var(--hf);font-weight:700;font-size:17px;line-height:1;letter-spacing:.02em;color:var(--c)}
.ct-page .ct-topic__go{order:2;flex:none;width:42px;height:42px;border-radius:50%;border:1.5px solid color-mix(in srgb,var(--c) 50%,#fff);color:var(--c);display:flex;align-items:center;justify-content:center;transition:background .25s,border-color .25s,color .25s}
.ct-page .ct-topic__go svg{width:19px;height:19px;transition:transform .25s}
.ct-page .ct-topic:hover .ct-topic__go,.ct-page .ct-topic:focus-visible .ct-topic__go{background:var(--c);border-color:var(--c);color:#fff}
.ct-page .ct-topic:hover .ct-topic__go svg{transform:translateX(3px)}
.ct-page .ct-topic--all{background:linear-gradient(160deg,#0A3352,#002641);border-color:var(--n)}
.ct-page .ct-topic--all::before{background:#F2A72B}
.ct-page .ct-topic--all::after{background:rgba(255,255,255,.06)}
.ct-page .ct-topic--all .ct-topic__ic{background:#F2A72B;color:var(--n);--hole:#F2A72B;box-shadow:none}
.ct-page .ct-topic--all h3{color:#fff}
.ct-page .ct-topic--all .ct-topic__txt{color:rgba(255,255,255,.78)}
.ct-page .ct-topic--all .ct-topic__no{font-family:inherit;font-size:14.5px;font-weight:600;letter-spacing:0;color:#F2A72B}
.ct-page .ct-topic--all .ct-topic__foot::before{background:rgba(255,255,255,.2)}
.ct-page .ct-topic--all .ct-topic__go{border-color:#F2A72B;color:#F2A72B}
.ct-page .ct-topic--all:hover .ct-topic__go,.ct-page .ct-topic--all:focus-visible .ct-topic__go{background:#F2A72B;color:var(--n)}

/* 9 LOCATIONS */
.ct-page .ct-loc{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.6fr) minmax(0,1.1fr);gap:26px;align-items:center}
.ct-page .ct-loc__count{display:block;font-family:var(--hf);font-weight:700;font-size:27px;line-height:1.15;letter-spacing:-.015em;color:var(--n);margin:0 0 12px}
.ct-page .ct-loc__count span{display:block;font-family:var(--bf);font-weight:500;font-size:16.5px;letter-spacing:0;line-height:1.4;color:var(--ink);margin-top:4px}
.ct-page .ct-loclist{border-top:1px solid #CFD6DC}
.ct-page .ct-loclist li{display:grid;gap:1px;padding:8px 0 6px;border-bottom:1px solid #E2E5E4;font-size:15.8px;line-height:1.35}
.ct-page .ct-loclist b{font-weight:600;color:var(--n)}
.ct-page .ct-loclist b::before{content:"";display:inline-block;width:9px;height:9px;border-radius:50%;background:var(--km,var(--m));margin:0 8px 1px 0}
.ct-page .ct-plans{display:grid;gap:20px}
.ct-page .ct-plan{display:flex;gap:14px;align-items:flex-start}
.ct-page .ct-plan h3{font-size:19px;margin:0 0 3px}
.ct-page .ct-plan p{font-size:15.8px;line-height:1.5}

/* 10 REVIEWS (Tweaks 5, user 2026-11-27: "more polished and cohesive"): white cards with a top rule in the rotation colour; logo with a
   round quote mark, the quote, then the name under a hairline with a short colour dash. Logo / quote / name rows shared by the three (subgrid) */
.ct-page .ct-tests{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px}
.ct-page .ct-test{position:relative;overflow:hidden;background:#fff;border:1px solid #D6E1E9;border-radius:16px;padding:28px 28px 24px;display:grid;grid-template-columns:minmax(0,1fr);row-gap:20px;align-content:start;box-shadow:0 22px 44px -34px rgba(0,38,65,.55)}
@supports (grid-template-rows:subgrid){.ct-page .ct-test{grid-row:span 3;grid-template-rows:subgrid}}
.ct-page .ct-test::before{content:"";position:absolute;left:0;right:0;top:0;height:4px;background:var(--c)}
.ct-page .ct-test:hover{transform:translateY(-4px);box-shadow:0 26px 46px -30px rgba(0,38,65,.6)}
.ct-page .ct-test__top{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:58px}
.ct-page .ct-test__top img{max-width:128px;max-height:56px;width:auto;height:auto;object-fit:contain}
.ct-page .ct-test__top svg{flex:none;width:46px;height:46px;padding:12px;border-radius:50%;background:color-mix(in srgb,var(--c) 11%,#fff);color:var(--c)}
.ct-page .ct-test blockquote{font-size:17.2px;line-height:1.6;color:var(--ink);margin:0}
.ct-page .ct-test cite{display:flex;align-items:center;gap:12px;padding-top:16px;border-top:1px solid #E3E9EE;font-size:15.5px;font-weight:600;line-height:1.35;color:var(--n)}
.ct-page .ct-test cite::before{content:"";flex:none;width:22px;height:3px;border-radius:2px;background:var(--c)}
.ct-page .ct-srcnote{font-size:15px;color:var(--ink);margin:18px 0 0}
.ct-page .ct-srcnote a{color:var(--m)!important;border-bottom:1px solid currentColor}

/* 11 FAQ: two columns of five (user, 2026-11-25); every closed row has the same height */
.ct-page .ct-faqs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px 18px;align-items:start}
.ct-page .ct-faqcol{display:grid;grid-template-columns:minmax(0,1fr);gap:10px}
.ct-page .ct-faq{margin:0;border:1px solid var(--line);border-radius:8px;transition:box-shadow .3s}
.ct-page .ct-faq[open]{box-shadow:0 12px 26px -18px rgba(0,38,65,.45)}
.ct-page .ct-faq summary{justify-content:space-between;gap:16px;min-height:64px;padding:12px 20px 10px;font-size:17.5px;font-weight:500;line-height:1.3;color:var(--n)}
.ct-page .ct-faq summary svg{flex:0 0 18px;width:18px;height:18px;stroke-width:2.6;transition:transform .3s}
.ct-page .ct-faq[open] summary svg{transform:rotate(45deg)}
.ct-page .ct-faq__a{padding:0 54px 18px 20px;font-size:16.5px}
.ct-page .ct-faq__a a{color:var(--m)!important;font-weight:600}

/* 12 CTA */
.ct-page #ct-cta{padding:0;overflow:hidden;background:linear-gradient(180deg,#991B57,#7B1B4C)}
.ct-page .ct-cta__bg{position:absolute;inset:0}
.ct-page .ct-cta__bg .ct-img{height:100%;border-radius:0}
.ct-page #ct-cta::after{content:"";position:absolute;inset:0;pointer-events:none;background:linear-gradient(90deg,rgba(146,24,82,.97) 0%,rgba(139,24,80,.94) 44%,rgba(123,27,76,.66) 74%,rgba(123,27,76,.5) 100%)}
.ct-page .ct-cta{position:relative;z-index:1;padding:64px 32px 64px var(--gut);max-width:calc(var(--gut) + 680px)}
.ct-page .ct-cta .ct-eyebrow{color:#FFD58A}
.ct-page .ct-cta .ct-h2{color:#fff;font-size:clamp(31px,4.2cqi,48px)!important;margin-bottom:14px}
.ct-page .ct-cta__lead{color:rgba(255,255,255,.94);font-size:18.5px;max-width:560px;margin:0 0 22px}
.ct-page .ct-cta__ben{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px 24px;margin:0 0 30px}
.ct-page .ct-cta__ben li{display:flex;gap:11px;align-items:center;font-weight:500;font-size:16.8px;line-height:1.3;color:#fff}
.ct-page .ct-cta__ben .ct-tick{background:#FFF3DC;color:var(--m)}

/* GLOBAL FOOTER (shared/rules/footer.md): the © line spans the whole footer */
.ct-page .ct-footer{background:#fff;padding:28px 0 0}
.ct-page .ct-fgrid{display:grid;grid-template-columns:1.25fr 1fr 1.1fr 1.2fr}
.ct-page .ct-fcol{padding:20px 26px;border-left:1px solid #E3E3E3}
.ct-page .ct-fcol:first-child{border-left:0;padding-left:0}
.ct-page .ct-fcol:last-child{padding-right:0}
.ct-page .ct-fcol h3{font-family:var(--bf)!important;font-size:18px;letter-spacing:0;margin-bottom:14px}
.ct-page .ct-fcol p,.ct-page .ct-fcol li{font-size:15px;color:#5A6271;line-height:1.6}
.ct-page .ct-fcol li{margin-bottom:8px}
.ct-page .ct-fcol a{color:#5A6271!important;transition:color .2s;overflow-wrap:anywhere}
.ct-page .ct-fcol a:hover{color:var(--m)!important}
.ct-page .ct-flogo{display:flex;align-items:center;gap:12px;margin-bottom:16px}
.ct-page .ct-flogo img{width:54px;height:54px;object-fit:contain}
.ct-page .ct-flogo b{display:block;font-family:var(--hf);font-size:24px;letter-spacing:.04em;color:var(--n);line-height:1}
.ct-page .ct-flogo span span{display:block;font-size:11px;letter-spacing:.17em;text-transform:uppercase;color:var(--m);font-weight:600;line-height:1.3;margin-top:4px}
.ct-page .ct-fcol .ct-follow{margin:18px 0 0}
.ct-page .ct-social{display:flex;gap:10px;margin-top:10px}
.ct-page .ct-fcol .ct-social a{width:40px;height:40px;border-radius:8px;background:var(--m);color:#fff!important;display:inline-flex;align-items:center;justify-content:center;transition:background .25s,transform .25s}
.ct-page .ct-fcol .ct-social a:hover{background:var(--m3);color:#fff!important;transform:translateY(-2px)}
.ct-page .ct-social svg{width:19px;height:19px}
.ct-page .ct-fcol .ct-more{display:inline-flex;align-items:center;gap:6px;color:var(--m)!important;font-weight:700;font-size:15px}
.ct-page .ct-fcol .ct-more svg{width:16px;height:16px}
.ct-page .ct-fcontact li{display:flex;gap:12px;align-items:flex-start}
.ct-page .ct-fcontact li svg{width:20px;height:20px;color:var(--m);flex:none;margin-top:2px}
.ct-page .ct-fbar{margin-top:16px;padding:16px 32px 18px;border-top:1px solid #E3E3E3;font-size:14px;color:#5A6271;text-align:center}

/* ---------- container breakpoints (side header: page column about 1095px at 1440) ---------- */
@container ct (max-width:1150px){
 .ct-page .ct-hero{grid-template-columns:minmax(0,57fr) minmax(0,43fr)}
 .ct-page .ct-hero__panel{padding-right:20px}
 .ct-page .ct-btns{gap:12px}
 .ct-page .ct-strip li{padding:2px 12px;gap:11px;font-size:14.5px}
 .ct-page .ct-strip strong{font-size:15.5px}
 .ct-page .ct-strip .ct-ic{flex-basis:32px;width:32px;height:32px}
 .ct-page .ct-btn{font-size:16px;padding:2px 17px 0}
 .ct-page .ct-promise{padding:2px 18px;gap:14px}
 .ct-page .ct-promise h3{font-size:19px}
}
@container ct (max-width:960px){
 .ct-page .ct-hero{grid-template-columns:minmax(0,1fr)}
 .ct-page .ct-bd--mon{opacity:.3}
 .ct-page .ct-bd--corner{opacity:.48}
 .ct-page .ct-bd--ring{opacity:.28}
 .ct-page .ct-faq summary{min-height:74px}
 .ct-page .ct-hero__panel{padding:48px 32px 44px}
 .ct-page .ct-hero__photo{min-height:0;aspect-ratio:16/9}
 .ct-page .ct-strip{grid-template-columns:repeat(6,minmax(0,1fr));row-gap:16px}
 .ct-page .ct-strip li{grid-column:span 2}
 .ct-page .ct-strip li:nth-child(n+4){grid-column:span 3}
 .ct-page .ct-strip li:nth-child(4){border-left:0;padding-left:0}
 .ct-page .ct-quotes{grid-template-columns:repeat(2,minmax(0,1fr));gap:34px 20px}
 .ct-page .ct-promises{grid-template-columns:minmax(0,1fr);padding:8px 20px}
 .ct-page .ct-promise{border-left:0;border-top:1px solid #DDE2E6;padding:18px 0}
 .ct-page .ct-promise:first-child{border-top:0}
 .ct-page .ct-enq,.ct-page .ct-ways,.ct-page .ct-tests{grid-template-columns:minmax(0,1fr)}
 .ct-page .ct-way{grid-row:auto;grid-template-rows:auto;column-gap:16px}
 .ct-page .ct-way__top,.ct-page .ct-way h3{grid-column:1}
 .ct-page .ct-way__ic{grid-column:2;grid-row:1/4;align-self:center}
 .ct-page .ct-test{grid-row:auto;grid-template-rows:auto}
 .ct-page .ct-fit{grid-template-columns:minmax(0,1fr)}
 .ct-page .ct-fit__photo{min-height:0;aspect-ratio:16/9}
 .ct-page .ct-steps{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:34px}
 .ct-page .ct-step:nth-child(2)::after,.ct-page .ct-step:nth-child(2)::before{display:none}
 .ct-page .ct-topicgrid{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ct-page .ct-loc{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ct-page .ct-map{grid-column:1/-1;grid-row:1}
 .ct-page .ct-loc{align-items:start}
 .ct-page .ct-cta{padding:56px 32px;max-width:760px}
 .ct-page .ct-fgrid{grid-template-columns:repeat(3,minmax(0,1fr));row-gap:12px}
 .ct-page .ct-fcol:first-child{grid-column:1/-1;padding-right:0}
 .ct-page .ct-fcol:nth-child(2){padding-left:0;border-left:0}
 .ct-page .ct-fcol{padding:20px}
}
@container ct (max-width:719px){.ct-page .ct-faqs{grid-template-columns:minmax(0,1fr)}}
@container ct (max-width:640px){
 .ct-page{--pad:36px}
 .ct-page .ct-section{--pad:36px}
 .ct-page .ct-wrap{padding:0 18px}
 .ct-page .ct-intro{font-size:17px}
 .ct-page .ct-hero__panel{padding:40px 18px 36px}
 .ct-page .ct-btns{flex-direction:column;align-items:stretch}
 .ct-page .ct-btn{white-space:normal;text-align:center}
 .ct-page .ct-strip{grid-template-columns:minmax(0,1fr);padding:8px 0;row-gap:0}
 .ct-page .ct-strip li,.ct-page .ct-strip li:nth-child(n+4){grid-column:auto;border-left:0;border-top:1px solid rgba(255,255,255,.16);padding:11px 0}
 .ct-page .ct-strip li:first-child{border-top:0}
 .ct-page .ct-quotes,.ct-page .ct-fitgrid,.ct-page .ct-topicgrid,.ct-page .ct-steps,.ct-page .ct-loc,.ct-page .ct-cta__ben,.ct-page .ct-fgrid{grid-template-columns:minmax(0,1fr)}
 .ct-page .ct-quotes{margin-bottom:38px;gap:32px}
 .ct-page .ct-step::after,.ct-page .ct-step::before{display:none!important}
 .ct-page .ct-topicgrid{gap:12px}
 .ct-page .ct-topic{display:grid;grid-template-columns:48px minmax(0,1fr) 40px;column-gap:14px;align-items:center;padding:18px 16px 16px}
 .ct-page .ct-topic__ic{grid-column:1;grid-row:1/3;width:48px;height:48px;border-radius:12px;margin:0}
 .ct-page .ct-topic__ic svg{width:26px;height:26px}
 .ct-page .ct-topic h3{grid-column:2;font-size:18.5px;margin:0 0 2px;align-self:end}
 .ct-page .ct-topic__txt{grid-column:2;font-size:14.5px;align-self:start}
 .ct-page .ct-topic__foot{grid-column:3;grid-row:1/3;padding:0;margin:0}
 .ct-page .ct-topic__foot::before,.ct-page .ct-topic__no{display:none}
 .ct-page .ct-topic__go{width:40px;height:40px}
 .ct-page .ct-enq__panel{padding:36px 22px;border-radius:12px}
 .ct-page .ct-formcard{padding:22px 18px;border-radius:12px}
 .ct-page .ct-head--mid .ct-eyebrow{gap:12px}
 .ct-page .ct-head--mid .ct-eyebrow::before,.ct-page .ct-head--mid .ct-eyebrow::after{width:34px}
 .ct-page .ct-way{padding:22px 20px 20px}
 .ct-page .ct-way__n{font-size:52px}
 .ct-page .ct-band .ct-btn{flex:1 1 100%}
 .ct-page .ct-test{padding:24px 20px 20px;row-gap:16px}
 .ct-page .ct-test__top svg{width:40px;height:40px;padding:10px}
 .ct-page .ct-faq summary{min-height:76px;padding:12px 16px 10px;font-size:17px}
 .ct-page .ct-faq__a{padding:0 16px 16px}
 .ct-page .ct-cta{padding:48px 18px}
 .ct-page .ct-fcol,.ct-page .ct-fcol:nth-child(2){padding:20px 0;border-left:0;border-top:1px solid #E3E3E3}
 .ct-page .ct-fcol:first-child{padding-top:0;border-top:0}
 .ct-page .ct-fbar{padding:16px 18px 18px}
}
@container ct (max-width:400px){
 .ct-page .ct-hero h1{font-size:35px!important}
}
/* photos: hidden on phones (viewport ≤767px) only; the starter's container rule must not hide them on narrow desktops */
@media (min-width:768px){.ct-page .ct-lowhide{display:block}}
@media (max-width:767px){.ct-page .ct-lowhide,.ct-page .ct-hero__photo,.ct-page .ct-fit__photo,.ct-page .ct-cta__bg,.ct-page .ct-bd{display:none!important}}
@media (prefers-reduced-motion:reduce){.ct-page *{transition:none!important}html:has(.ct-page){scroll-behavior:auto}}
"""

H = []
def head(label, h2, intro=None, cls=""):
    return f'<div class="ct-head{cls}">{ks.head(X, label, h2, intro)}</div>'
def sec(sid, body, cls=""):
    H.append(f'<section id="{X}-{sid}" class="{X}-section{" " + cls if cls else ""}">{body}</section>')
def wrap(body): return f'<div class="ct-wrap">{body}</div>'
def photo(slot, hero=False, pos="center"): return ks.img(X, UP, slot, PHOTOS[slot], None, hero, pos)
def bd(slot, cls):
    """A decorative image behind a section's content: never read out, hidden and not downloaded on phones."""
    b = BACKDROPS[slot]
    if not b:
        return f'<figure class="ct-bd ct-bd--{cls} is-empty" data-img="{slot}" data-standin="empty" aria-hidden="true"></figure>'
    return (f'<figure class="ct-bd ct-bd--{cls}" data-img="{slot}" aria-hidden="true"><picture><source media="(max-width:767px)" srcset="{kb.GIF}">'
            f'<img src="{UP}{b[0]}" alt="" data-media="{b[1]}" width="{b[2]}" height="{b[3]}" loading="lazy" decoding="async"></picture></figure>')
def ask(cls): return f'<a class="ct-btn {cls}" href="#ct-enquire">Get a Custom Proposal {I("arrow")}</a>'
def browse(cls): return ext(COURSES, f'Browse Corporate Courses {I("arrow")}', f"ct-btn {cls}")

# ---------------------------------------------------------------- 1 HERO
sec("hero", f'''<div class="ct-hero"><div class="ct-hero__panel">{bd("BG-01", "hero")}
<h1>Customized Corporate Training <span>in {COUNTRY}</span></h1>
<p class="ct-hero__sub">Practical, industry-relevant training programs built around your team’s goals, challenges and real workplace situations.</p>
<p class="ct-hero__lead">Knowles helps organizations run existing courses, customize proven programs or build bespoke learning.</p>
<div class="ct-btns">{ask("ct-btn--m")}{browse("ct-btn--w")}</div>
</div><div class="ct-hero__photo">{photo("IMG-01", hero=True, pos="50% 30%")}</div></div>''')

# ---------------------------------------------------------------- 2 FORMATS STRIP
strip = [("building", "In-house", "at your office"), ("screen", "Live online", f"anywhere in {COUNTRY}"),
         ("people", "Blended learning", "in person and online"), ("books", "1,500+ courses", "to run or adapt"),
         ("target", "Tailored", "to your team and goals")]
sec("formats", wrap('<ul class="ct-strip" aria-label="Training formats">' + "".join(
    f'<li><span class="ct-ic">{I(i)}</span><span><strong>{t}</strong>{d}</span></li>' for i, t, d in strip) + "</ul>"))

# ---------------------------------------------------------------- 3 WHY (example statements, not testimonials: no names or companies)
quotes = [("m", "#FCE0E7", "Our new supervisors need more confidence to lead their teams."),
          ("t", "#DDF1F8", "We want our team to communicate better across functions."),
          ("g", "#FCEFD0", "Our people need practical skills they can use immediately."),
          ("n", "#DFF1E3", "We’re looking for training that fits our industry and real work situations.")]
promises = [("doc", "m", "No training brief needed", "Just tell us what you’re looking for in a few lines. We’ll take it from there."),
            ("bolt", "t", "Reply within one working day", "Get a tailored proposal with relevant program options."),
            ("chat", "g", "Ask before you commit", "Talk it through with our team first. No obligation.")]
sec("why", wrap(
    '<div class="ct-headrow">' + head("Why customized training", "Start with what you see at work",
         "You don’t need to diagnose the training need yourself. From day-to-day challenges to bigger goals, we design training that fits your team’s reality.")
    + bd("BG-02", "mon") + "</div>"
    + '<div class="ct-quotes">' + "".join(f'<figure class="ct-quote c-{c}" style="--bg:{bg}">{I("quote")}<blockquote>{q}”</blockquote></figure>' for c, bg, q in quotes) + "</div>"
    + '<div class="ct-promises">' + "".join(f'<div class="ct-promise c-{c}"><span class="ct-ic">{I(i)}</span><div><h3>{t}</h3><p>{d}</p></div></div>' for i, c, t, d in promises) + "</div>"))

# ---------------------------------------------------------------- 4 ENQUIRY
MAIL = '<a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a>'
needs = [("team", "Your team"), ("target", "Your goals"), ("rise", "The skills you want to build")]
sec("enquire", wrap(f'''<div class="ct-enq"><div class="ct-enq__panel"><div>
{head("Enquire", "What would you like your team to achieve?", "Tell us about your team, your goals and the skills you want to build. We’ll share a tailored proposal with relevant program options.")}
<ul class="ct-enq__list">{"".join(f'<li><i>{I(i)}</i><span>{t}</span></li>' for i, t in needs)}</ul>
<p class="ct-enq__mail">{I("mail")}<span>Prefer email? {MAIL}</span></p>
</div>{bd("BG-03", "enq")}</div>
<div class="ct-formcard"><div class="ct-formhead"><p class="ct-formlabel">Enquiry form</p><h3>Tell us your training requirements.</h3><p>We reply within one working day.</p></div>
<div class="ct-form">[forminator_form id="{FORM_ID}"]</div>
<p class="ct-formnote">{I("lock")}<span>We use your details only to respond to this enquiry. See our {ext(SITE + "/privacy-policy/", "privacy policy")}.</span></p></div></div>'''))

# ---------------------------------------------------------------- 5 APPROACH
ways = [("01", "m", "#FCEBEE", "#F7CFD9", "var(--m)", "Ready to go", "Run an existing course", "doc", "Choose from 1,500+ proven courses that can be delivered for your team."),
        ("02", "t", "#E6F6F5", "#BFE8E5", "var(--t2)", "Adapt to your needs", "Customize a course", "gear", "Tailor the content, examples and format to your sector, team and objectives."),
        ("03", "g", "#FCF3DA", "#F8E0A6", "var(--g)", "Create something new", "Develop a bespoke program", "bulb", "Partner with us to design a unique solution for your specific challenges.")]
sec("approach", wrap(
    head("Our approach", "Three ways to build the right program", "Start from a course that already exists, or start from a blank page. Most organizations land somewhere in the middle, and that is fine.", " ct-head--mid")
    + '<div class="ct-ways">' + "".join(
        f'<div class="ct-way ct-hover c-{c}" style="--bg:{bg};--pill:{pill};--num:{num}"><div class="ct-way__top"><span class="ct-way__n">{n}</span><span class="ct-way__tag">{tag}</span></div><h3>{t}</h3><p>{d}</p><span class="ct-way__ic">{I(i)}</span></div>'
        for n, c, bg, pill, num, tag, t, i, d in ways) + "</div>"
    + f'<div class="ct-band c-m"><span class="ct-ic">{I("chat")}</span><p><strong>Not sure which route fits?</strong>Tell us the goal and we will recommend one.</p>{ask("ct-btn--m")}</div>') + bd("BG-04", "strip"))

# ---------------------------------------------------------------- 6 FIT
fit = [("target", "m", "Objectives &amp; content", "Focus on the outcomes that matter to you."),
       ("bars", "b", "Examples &amp; industry context", "Use relevant, real-world examples from your sector and the Indian market."),
       ("team", "g", "Activities &amp; scenarios", "Include practical exercises and case studies."),
       ("person", "m", "Roles &amp; experience levels", "Adapt for different roles and seniority levels."),
       ("clock", "b", "Duration &amp; format", "Choose the right length and delivery mode."),
       ("route", "t", "Sequence &amp; pathways", "Build a journey across multiple topics.")]
sec("fit", wrap(
    head("Made to fit", "What we can fit to your team", "Customization is a conversation, not a menu. These are the parts most often adapted, and we work out together which ones matter for your program.")
    + f'<div class="ct-fit"><div class="ct-fit__photo">{photo("IMG-02", pos="62% 30%")}</div><div class="ct-fitgrid">'
    + "".join(f'<div class="ct-fitcard ct-card ct-hover c-{c}"><span class="ct-ic">{I(i)}</span><div><h3>{t}</h3><p>{d}</p></div></div>' for i, c, t, d in fit) + "</div></div>"), "ct-white")

# ---------------------------------------------------------------- 7 JOURNEY
steps = [("m", "Tell us your priorities", "Talk to us about your goals, team and context."),
         ("t", "We clarify the requirement", "We ask about anything that would shape the program."),
         ("g", "We recommend an approach", "We suggest the best approach and options."),
         ("n", "You review the proposal", "Content, format, timeline and investment, before anything is agreed.")]
sec("journey", wrap(
    '<div class="ct-headrow">' + head("How it works", "A clear next step at every stage", "You will always know what happens next, and nothing is committed until you have seen the scope and the cost.")
    + bd("BG-05", "mon") + "</div>"
    + '<ol class="ct-steps">' + "".join(f'<li class="ct-step c-{c}"{" style=--c:var(--g2)" if c == "g" else ""}><span class="ct-step__n"><small>STEP</small><b>{k + 1:02d}</b></span><h3>{t}</h3><p>{d}</p></li>' for k, (c, t, d) in enumerate(steps)) + "</ol>"))

# ---------------------------------------------------------------- 8 TOPICS (pages and hub tabs with content, section-map.md §8)
HUB = lambda tab: COURSES + S.tab(tab)
LEAD = SITE + "/leadership-training-courses-in-india/"
# Tweaks 4 (2026-11-26): a number, one line on what the area covers; Sales blue (was navy, next to the navy See all).
# Tweaks 5 (2026-11-27): a round arrow button instead of "Explore courses"; the link's aria-label says where it goes
topics = [("team", "m", "Leadership", LEAD, "Lead, coach and make decisions with confidence."),
          ("talk", "t", "Corporate Communication", HUB("Communication"), "Clear messages, meetings and presentations."),
          ("meet", "g", "Interpersonal Communication", SITE + "/interpersonal-communication-skills-training-courses-workshops-in-india/", "Listening, feedback and stronger working relationships."),
          ("bars", "b", "Sales", HUB("Sales"), "Prospecting, negotiation and closing skills."),
          ("head", "t", "Customer Service", HUB("Customer Service"), "Service standards, complaints and customer care."),
          ("leaf", "g", "Soft Skills", HUB("Career"), "Problem solving, time management and teamwork."),   # no Soft Skills tab on the hub: closest match
          ("rise", "m", "Personal Development", HUB("Personal Development"), "Confidence, resilience and personal growth.")]
def tile(i, c, t, u, txt, n=None, cls=""):
    st = ' style="--c:var(--g2)"' if c == "g" else ""
    no = f"{n:02d}" if n else "All courses"
    lab = "See all courses" if cls else f"Explore {t} courses"
    return (f'<a class="ct-topic ct-card ct-hover c-{c}{cls}"{st} href="{u}" target="_blank" rel="noopener" aria-label="{lab} (opens in a new tab)">'
            f'<span class="ct-topic__ic">{I(i)}</span><h3>{t}</h3><span class="ct-topic__txt">{txt}</span>'
            f'<span class="ct-topic__foot"><span class="ct-topic__no">{no}</span><span class="ct-topic__go" aria-hidden="true">{I("arrow")}</span></span></a>')
sec("topics", bd("BG-08", "corner") + wrap(
    head("Training topics", "What does your team need to strengthen?", "Any of these areas can be customized for your organization, or combined into a longer pathway.")
    + '<div class="ct-topicgrid">' + "".join(tile(*t, n=k + 1) for k, t in enumerate(topics))
    + tile("grid", "n", "See all", COURSES, f"Every corporate training course we run in {COUNTRY}.", cls=" ct-topic--all") + "</div>"), "ct-blue")

# ---------------------------------------------------------------- 9 LOCATIONS (the country's one map: ../../map/map-config.json → page,
# the Lunch Talk's 16 cities in 5 regions, state borders: user, Tweaks 3, 2026-11-26)
M = kb.country_map(os.path.join(HERE, ".."))
MAPROT = D["ROT"] + ["b"]                                   # 5 regions: magenta · teal · gold · navy · blue
svg = M.svg()
plans = [(f"Multi-site delivery across {COUNTRY}", "One program, delivered at your offices in different cities."),
         ("Multiple cohorts and phased rollouts", "Several groups across training dates, or a rollout in phases."),
         ("Pilot sessions", "Start with one session before committing to the full program."),
         ("In-person, virtual or blended", "Choose the mix that suits each team and location.")]
sec("locations", wrap(
    head(f"Across {COUNTRY}", "Planning across teams and locations?", f"We deliver training programs across multiple cities in {COUNTRY}, customized for your teams. Tell us where your people are based, and we will plan the groups, dates and delivery mix with you.")
    + f'''<div class="ct-loc"><div><p class="ct-loc__count">{len(M.cities)} cities<span>in five regions of {COUNTRY}</span></p><ul class="ct-loclist">{"".join(f'<li style="--km:var(--{MAPROT[i]})"><b>{r}</b><span>{" · ".join(c)}</span></li>' for i, (r, c) in enumerate(M.regions))}</ul></div>
<div class="ct-map">{svg}</div>
<ul class="ct-plans">{"".join(f'<li class="ct-plan"><span class="ct-tick">{I("check")}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for t, d in plans)}</ul></div>''') + bd("BG-06", "strip"))

# ---------------------------------------------------------------- 10 REVIEWS (word for word from this site's reviews page, read 2026-11-25; the course is the record only:
# cards show logo, quote and name, no course, no date (user, Tweaks 3, 2026-11-26))
tests = [("The trainer is open to engaging participants on a work level to discuss real-life challenges while enhancing the use of concepts taught.",
          "Balanced Scorecard Course", "Singapore Institute of Management Group Limited",
          "2023/05/Singapore-Institute-of-Management-Group-Limited-200x96-1.png", 200, 96),
         ("The Trainer has been an excellent Coach who brought life to his training … I was totally engaged in his training and was able to pick up the theoretical information from his excellent communication skill.",
          "Critical Thinking Course", "FrieslandCampina Development Centre AMEA Pte Ltd", "2023/05/Friesland.png", 200, 132),
         ("Sharing of the experience as a mentor and mentee and being able to discuss how I could design the mentoring programme.",
          "Mentoring Course", "Eu Yan Sang", "2023/05/Eu-Yan-Sang2-200x32-1.png", 200, 32)]
sec("testimonials", bd("BG-09", "ring") + wrap(
    head("Client reviews", "What clients say", "Post-course feedback from organizations we have trained, published word for word on our reviews page.")
    + '<div class="ct-tests">' + "".join(
        f'<figure class="ct-test ct-card ct-hover" style="--c:{c}"><div class="ct-test__top"><img src="{UP}{logo}" alt="{org} logo" width="{w}" height="{h}" loading="lazy" decoding="async">{I("quote")}</div>'
        f'<blockquote>{q}</blockquote><cite>{org}</cite></figure>'
        for (q, course, org, logo, w, h), c in zip(tests, ("var(--m)", "var(--t2)", "var(--g2)"))) + "</div>"
    + f'<p class="ct-srcnote">Read more on our {ext(REVIEWS, "client reviews page")}.</p>'), "ct-blue")

# ---------------------------------------------------------------- 11 FAQ (answers from KTI's published information)
FAQS = [
 ("How do we choose the right course?", "Start with the goal and the people involved. We hold a pre-course consultation to understand your goals and context, then recommend an existing course, a customized version or a bespoke program."),
 (f"Where in {COUNTRY} do you deliver training?", f"We deliver at your premises across {COUNTRY}, including {M.sentence()}, or at an arranged venue that we can recommend for you."),
 ("Do you offer live online and in-house training?", "Yes. We deliver in-house at your premises, and as interactive, facilitator-led virtual sessions with the same activities as the in-person format. The two can be combined into a blended program."),
 ("How quickly will you reply to our enquiry?", f"We reply in less than 1 working day. Your enquiry goes to our training consultants, who come back to you directly. You can also email {MAIL}."),
 ("Can you train several teams or locations at once?", "Yes. We can run several cohorts across different dates and cities, roll a program out in phases, or start with a pilot session. For interactive workshops the ideal group is 5 to 15 participants."),
 ("What can be customized?", "Duration, depth and emphasis are tailored to your objectives without diluting the core capability: the content, examples, activities, level, format and the order of topics."),
 ("Can you use examples from our industry?", "Yes. We adapt the examples, terminology, activities and action plans to your sector."),
 ("What affects the quote and the lead time?", "Mainly the number of participants, the duration, the delivery format and location, and how much customization is needed. You see the scope, schedule and quotation before anything is agreed."),
 ("How far in advance should we book?", "Send your preferred dates as early as you can, especially for on-site or multi-city training. We reply within one working day to confirm availability."),
 ("Will participants receive a certificate?", "Yes. Each participant receives a certificate of training completion."),
]
def faq(q, a):
    return f'<details class="ct-faq" name="ct-faq"><summary><span>{q}</span>{I("plus")}</summary><div class="ct-faq__a"><p>{a}</p></div></details>'
sec("faq", wrap(
    head("FAQ", "Questions we are asked most", f"Quick answers about customizing, delivering and booking corporate training in {COUNTRY}. Something not covered here? Add it to your enquiry.")
    + '<div class="ct-faqs">' + "".join('<div class="ct-faqcol">' + "".join(faq(q, a) for q, a in part) + "</div>" for part in (FAQS[:5], FAQS[5:])) + "</div>") + bd("BG-07", "strip"))

# ---------------------------------------------------------------- 12 CLOSING CTA
bens = ["Tailored to your goals", "Practical and relevant learning", f"Support for teams across {COUNTRY}", "Results that make a difference"]
sec("cta", f'''<div class="ct-cta__bg">{photo("IMG-03", pos="75% center")}</div><div class="ct-cta">
<p class="ct-eyebrow">Next step</p><h2 class="ct-h2">Let us shape your team’s next step</h2>
<p class="ct-cta__lead">Partner with us for customized corporate training programs that build skills and drive performance.</p>
<ul class="ct-cta__ben">{"".join(f'<li><span class="ct-tick">{I("check")}</span><span>{b}</span></li>' for b in bens)}</ul>
<div class="ct-btns">{ask("ct-btn--cream")}{browse("ct-btn--line")}</div></div>''')

# ---------------------------------------------------------------- GLOBAL FOOTER (shared/rules/footer.md)
quick = [("Home", SITE + "/"), ("Corporate Training Courses", COURSES), ("Lunch Talks", LUNCH),
         ("Customized Training", f"{SITE}/{S.field('page slug', 'product').strip('`')}/"), ("About Us", SITE + "/about-us/"), ("Contact Us", CONTACT)]
cats = [("Leadership Training", LEAD), ("Communication Skills", HUB("Communication")), ("Customer Service", HUB("Customer Service")),
        ("Soft Skills", HUB("Career")), ("Problem Solving", HUB("Problem Solving & Decision Making")), ("Teamwork and Collaboration", HUB("Teamwork")),
        ("Personal Development", HUB("Personal Development")), ("Conflict Resolution", HUB("Conflict Resolution"))]
links = lambda L: "<ul>" + "".join(f"<li>{ext(u, t)}</li>" for t, u in L) + "</ul>"
H.append(f'''<footer id="ct-footer" class="ct-footer"><div class="ct-wrap"><div class="ct-fgrid">
<div class="ct-fcol"><a class="ct-flogo" href="{SITE}/" target="_blank" rel="noopener" aria-label="Knowles Training Institute {COUNTRY} home"><img src="{UP}2021/02/Knowles-Training-Institute-India-logo.png" alt="" width="54" height="54" loading="lazy" decoding="async"><span><b>KNOWLES</b><span>Training Institute {COUNTRY}</span></span></a>
<p>Empowering organizations in {COUNTRY} with world-class corporate training solutions that build skills, drive performance and support business growth.</p>
<h3 class="ct-follow">Follow Us</h3><div class="ct-social"><a href="https://www.linkedin.com/company/knowles-training-institute/" target="_blank" rel="noopener" aria-label="Knowles Training Institute on LinkedIn (opens in a new tab)">{I("linkedin")}</a><a href="https://www.facebook.com/KnowlesTrainingInstitute" target="_blank" rel="noopener" aria-label="Knowles Training Institute on Facebook (opens in a new tab)">{I("facebook")}</a></div></div>
<div class="ct-fcol"><h3>Quick Links</h3>{links(quick)}</div>
<div class="ct-fcol"><h3>Course Categories</h3>{links(cats)}{ext(COURSES, "View All Categories " + I("arrow"), "ct-more")}</div>
<div class="ct-fcol ct-fcontact"><h3>Contact Us</h3><ul>
<li>{I("mail")}{MAIL}</li>
<li>{I("globe")}{ext(SITE + "/", S.field("footer domain link text"))}</li>
<li>{I("pin")}<span>Training delivered across {COUNTRY}, onsite or online</span></li>
<li>{I("clock")}<span>We reply in less than 1 working day</span></li></ul>
{ext(CONTACT, "Send an Enquiry " + I("arrow"), "ct-more")}</div>
</div></div>
<div class="ct-fbar">© {YEAR} Knowles Training Institute {COUNTRY}. All rights reserved.</div></footer>''')

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Hind:wght@400;500;600;700&family=Newsreader:opsz,wght@6..72,600;6..72,700&display=swap" rel="stylesheet">\n')
CSS = (ks.base_css(X, D["VARS"], D["ROT"], fonts=("Hind", "Newsreader")) + CSS
       + ks.map_css(X, MAPROT, land="#D9E3E6", edge="#93A6B0", halo="#FCFBF7")
       + "@container (min-width:481px){.ct-page .kti-map .km-label{font-size:20px}}\n")         # the map's column is narrower here than on the Lunch Talk
n = ks.write_page(OUT, X, CSS, H, ks.base_js(X), FONTS)
print(f"{OUT}: {n} bytes")
