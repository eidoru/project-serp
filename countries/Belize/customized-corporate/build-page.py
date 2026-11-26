#!/usr/bin/env python3
"""Belize · Customized Corporate Training: the first paste (Stage 2, 2026-11-26).

  python3 -I countries/Belize/customized-corporate/build-page.py [out.html]
  (default out: shared/tools/.bridge/out/belize-customized-corporate.html: the first paste only, never the repo)

Started from products/customized-corporate/tools/starter-build.py. Words: section-map.md (approved 2026-11-26, defaults).
Look: DESIGN.md (palette from its Build values). Site facts: ../DOMAIN.md. Techniques (not the look) from
the reference Customized builder (CUSTOMIZED-PAGE.md): container queries, subgrid cards, D11 photo hiding, the enquiry panel,
the two-column FAQ, the backdrop figure. After the first save the website is the only copy: never re-paste this over a
page that has had tweaks (shared/PIPELINE.md → Saving).
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "shared", "tools"))
import kti_build as kb
import kti_starter as ks

OUT = sys.argv[1] if len(sys.argv) > 1 else ks.out_path(HERE)
S = kb.site(HERE)                     # countries/Belize/DOMAIN.md
D = kb.design(HERE)                   # DESIGN.md → Build values: VARS, ROT
X = "ct"
COUNTRY = os.path.basename(os.path.dirname(HERE)).replace("-", " ")
SITE = S.url_site
UP = SITE + "/wp-content/uploads/"
COURSES = S.url("corporate training courses hub")
REVIEWS = S.url("reviews")
FORM_ID = S.number("customized form id")
ext = kb.ext

# photos: slot → (path under uploads, Media ID, width, height, alt). alt "" = a stand-in (DOMAIN.md → Stand-in images);
# the final photos come at Stage 4 (section-map.md → Photos: 4; IMG-04, the sea backdrop, is slot BG-01 so the checks treat it as a backdrop, U24).
PHOTOS = {"IMG-01": ("2024/06/Leadership-Training-Courses-in-Belize.png", 84401, 2000, 1167, ""),
          "IMG-02": ("2024/03/Corporate-Courses-in-Belize.png", 83583, 300, 200, ""),
          "IMG-03": ("2024/02/Corporate-Lunch-Time-Lunch-and-Learn-Talks-in-Belize.png", 82458, 300, 200, ""),
          "BG-01": ("2024/06/Leadership-Training-Courses-in-Belize.png", 84401, 2000, 1167, "")}

# ---------------------------------------------------------------- icons (24x24)
LINE = {
 "screen": '<rect x="3" y="4" width="18" height="12" rx="1.5"/><path d="M2 4h20M12 16v4M8 20.5h8"/>',
 "target": '<circle cx="11" cy="13" r="8.5"/><circle cx="11" cy="13" r="4.8"/><circle cx="11" cy="13" r="1.3"/><path d="M11 13l8-8M17 3.5l.3 3.2 3.2.3 1.8-1.8-2.6-.8-.9-2.6z"/>',
 "check": '<path d="M5 12.5l4.5 4.5L19 7"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "chev": '<path d="M6 9l6 6 6-6"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 "lock": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>',
 "route": '<circle cx="12" cy="5" r="2.6"/><circle cx="5" cy="18" r="2.6"/><circle cx="19" cy="18" r="2.6"/><circle cx="12" cy="12.5" r="1.7"/><path d="M12 7.6v3.2M10.6 13.6l-3.6 2.8M13.4 13.6l3.6 2.8"/>',
}
FILL = {   # solid icons, as the mock-up's
 "doc": '<path fill="currentColor" d="M6.5 2h8l5 5v13.5a1.5 1.5 0 0 1-1.5 1.5H6.5A1.5 1.5 0 0 1 5 20.5v-17A1.5 1.5 0 0 1 6.5 2z"/><path d="M14.5 2v5h5" fill="none" stroke="#fff" stroke-width="1.2"/><path d="M8 11.5h8M8 14.5h8M8 17.5h5" stroke="#fff" stroke-width="1.5" stroke-linecap="round"/>',
 "clockf": '<circle cx="12" cy="12" r="10" fill="currentColor"/><circle cx="12" cy="12" r="7.3" fill="var(--hole,#fff)"/><path d="M12 7.5V12l3 2" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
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
 "laptop": '<path fill="currentColor" d="M4.5 4h15A1.5 1.5 0 0 1 21 5.5V16H3V5.5A1.5 1.5 0 0 1 4.5 4z"/><rect x="5" y="6" width="14" height="8" rx=".5" fill="var(--hole,#fff)"/><path fill="currentColor" d="M1 17h22v.8a2.2 2.2 0 0 1-2.2 2.2H3.2A2.2 2.2 0 0 1 1 17.8z"/>',
 "quote": '<path fill="currentColor" d="M3 19v-6c0-5 2.5-8.2 7-9.5l.8 1.9C8.2 6.5 7 8.4 6.9 11H10v8zm11 0v-6c0-5 2.5-8.2 7-9.5l.8 1.9c-2.6 1.1-3.8 3-3.9 5.6H21v8z"/>',
}
I = kb.icons(LINE, FILL)

# ---------------------------------------------------------------- CSS (on top of kti_starter's base; every rule is .ct-page …)
CSS = r"""
.ct-page{--c2:#D9461A;--c3:#E4501F;--g2:#A86F00;--b:#2F80D1;--gr:#2E9E5B;--pu:#7B4FD6;--or:#F08A24;--line:#E3E8E6;--mut:#56677A;--pad:60px;
 --hf:'Source Serif 4',Georgia,'Times New Roman',serif;--gut:max(32px,calc((100cqi - 1200px)/2 + 32px));
 container:ct / inline-size;background:var(--cr);font-size:17px;line-height:1.55;overflow-x:clip;-webkit-font-smoothing:antialiased}
html:has(.ct-page){scroll-behavior:smooth}
body:has(.ct-page) .fusion-footer{display:none!important}
body:has(.ct-page) #main{padding:0!important}
.ct-page h1,.ct-page h2,.ct-page h3{letter-spacing:-.018em}
.ct-page cite,.ct-page blockquote{font-style:normal}
.ct-page .ct-section{scroll-margin-top:80px}
.ct-page .ct-wrap{position:relative;z-index:1;padding:0 32px}
.ct-page .ct-sea{background:var(--sea)}
.ct-page .ct-white{background:#fff}
.ct-page .ct-head{max-width:880px;margin-bottom:30px}
.ct-page .ct-eyebrow{font-size:13.5px;font-weight:600;letter-spacing:.16em;line-height:1.4;color:var(--n);margin:0 0 8px}
.ct-page .ct-h2{font-size:clamp(30px,3.9cqi,44px)!important;line-height:1.1;margin-bottom:0;text-wrap:balance}
.ct-page p{text-wrap:pretty}
.ct-page .ct-intro{font-size:18px;max-width:800px;margin:12px 0 0}
.ct-page .c-c{--tone:var(--c)}.ct-page .c-t2{--tone:var(--t2)}.ct-page .c-g{--tone:var(--g)}.ct-page .c-n{--tone:var(--n)}
.ct-page .c-b{--tone:var(--b)}.ct-page .c-gr{--tone:var(--gr)}.ct-page .c-pu{--tone:var(--pu)}.ct-page .c-or{--tone:var(--or)}
.ct-page .ct-ic{color:var(--tone)}
.ct-page .ct-ic svg{width:100%;height:100%}
.ct-page .ct-hand{font-family:'Caveat',cursive;font-weight:600;font-size:clamp(27px,2.7cqi,32px);line-height:1.1;color:var(--t2);margin:24px 0 0!important;transform:rotate(-2deg);transform-origin:left center}
/* backdrop photo (IMG-04): behind the content, faint, no height of its own (U24); hidden and not downloaded on phones */
.ct-page .ct-bd{position:absolute!important;inset:0;margin:0!important;pointer-events:none;overflow:hidden}
.ct-page .ct-bd img{display:block;width:100%;height:100%;max-width:none;object-fit:cover;opacity:.22}
.ct-page .ct-bd::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(222,241,244,.55),rgba(222,241,244,.2) 55%,rgba(222,241,244,.7))}
/* buttons */
.ct-page .ct-btns{display:flex;gap:14px;flex-wrap:wrap}
.ct-page .ct-btn{justify-content:center;gap:10px;min-height:54px;padding:2px 22px 0;border-radius:8px;font-weight:600;font-size:16.5px;line-height:1.2;white-space:nowrap;border:2px solid transparent;transition:background .25s,border-color .25s,color .25s,transform .25s}
.ct-page .ct-btn svg{width:18px;height:18px;margin-top:-2px;flex:none}
.ct-page .ct-btn:hover{transform:translateY(-2px)}
.ct-page .ct-btn--c{background:var(--c3);color:#fff!important}
.ct-page .ct-btn--c:hover{background:var(--c2)}
.ct-page .ct-btn--o{background:#fff;color:var(--n)!important;border-color:var(--t)}
.ct-page .ct-btn--o:hover{background:var(--sea)}
.ct-page .ct-btn--line{background:transparent;color:#fff!important;border-color:rgba(255,255,255,.85)}
.ct-page .ct-btn--line:hover{background:rgba(255,255,255,.14)}
/* cards */
.ct-page .ct-card{border:1px solid var(--line);border-radius:12px;padding:0;box-shadow:0 10px 26px -22px rgba(7,40,79,.45)}
.ct-page .ct-hover{transition:transform .35s cubic-bezier(.2,.7,.2,1),box-shadow .35s cubic-bezier(.2,.7,.2,1)}
.ct-page .ct-tick{flex:0 0 24px;width:24px;height:24px;border-radius:50%;background:var(--tk,var(--t2));color:#fff;display:flex;align-items:center;justify-content:center}
.ct-page .ct-tick svg{width:14px;height:14px;stroke-width:2.8}

/* 1 HERO: cream panel, photo with a curved edge */
.ct-page #ct-hero{padding:0;background:linear-gradient(180deg,#FBF8F0,var(--cr))}
.ct-page .ct-hero{display:grid;grid-template-columns:minmax(0,54fr) minmax(0,46fr);align-items:stretch}
.ct-page .ct-hero__panel{position:relative;padding:64px 36px 58px var(--gut)}
.ct-page .ct-hero h1{font-size:clamp(40px,5.2cqi,64px)!important;line-height:1.04;margin-bottom:18px}
.ct-page .ct-hero__sub{color:var(--n);font-size:clamp(18.5px,1.9cqi,21px);line-height:1.45;max-width:560px;margin:0 0 12px}
.ct-page .ct-hero__lead{color:var(--ink);font-size:17px;max-width:540px;margin:0 0 28px}
.ct-page .ct-hero__photo{position:relative;min-height:100%}
.ct-page .ct-hero__photo .ct-img{position:absolute;inset:0;border-radius:0;clip-path:ellipse(100% 125% at 100% 50%)}
/* 2 FORMATS STRIP */
.ct-page #ct-formats{background:var(--sea);padding:0}
.ct-page .ct-strip{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));padding:24px 0}
.ct-page .ct-strip li{display:flex;align-items:center;gap:13px;padding:2px 16px;border-left:1px solid #B9D9DE;color:var(--ink);font-size:15px;line-height:1.3}
.ct-page .ct-strip li:first-child{border-left:0;padding-left:0}
.ct-page .ct-strip li:last-child{padding-right:0}
.ct-page .ct-strip strong{display:block;color:var(--n);font-weight:600;font-size:16px}
.ct-page .ct-strip .ct-ic{flex:0 0 36px;width:36px;height:36px;--hole:var(--sea)}

/* 3 WHY: pastel quote cards, then three white promise cards */
.ct-page .ct-quotes{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px;margin-bottom:22px}
.ct-page .ct-quote{border-radius:12px;background:var(--bg);border:1px solid color-mix(in srgb,var(--tone) 22%,transparent);padding:22px 20px 22px;display:grid;grid-template-columns:22px minmax(0,1fr);gap:10px;align-content:start}
.ct-page .ct-quote>svg{width:20px;height:20px;margin-top:3px;color:var(--tone)}
.ct-page .ct-quote blockquote{font-size:17px;line-height:1.5;color:var(--n);font-weight:500}
.ct-page .ct-promises{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.ct-page .ct-promise{background:#fff;display:flex;gap:18px;align-items:flex-start;padding:22px 22px 20px}
.ct-page .ct-promise .ct-ic{flex:0 0 46px;width:46px;height:46px}
.ct-page .ct-promise h3{font-size:20px;margin-bottom:4px}
.ct-page .ct-promise p{font-size:16px}

/* 4 ENQUIRY: deep-teal panel beside the white form card */
.ct-page .ct-enq{display:grid;grid-template-columns:minmax(0,.86fr) minmax(0,1fr);gap:24px;align-items:stretch}
.ct-page .ct-enq__panel{position:relative;overflow:hidden;border-radius:16px;background:linear-gradient(160deg,#023F52 0%,var(--t) 55%,#0A6A78 100%);color:#fff;padding:48px 40px;display:flex;align-items:center}
.ct-page .ct-enq__panel>div{position:relative;z-index:1}
.ct-page .ct-enq__panel .ct-eyebrow{color:#FFC74D}
.ct-page .ct-enq__panel .ct-h2{color:#fff;font-size:clamp(30px,3.7cqi,42px)!important}
.ct-page .ct-enq__panel .ct-intro{color:rgba(255,255,255,.92);font-size:17.5px}
.ct-page .ct-enq__panel .ct-head{margin-bottom:24px}
.ct-page .ct-enq__list{display:grid;gap:14px}
.ct-page .ct-enq__list li{display:flex;gap:14px;align-items:center;font-size:17px;font-weight:500;line-height:1.3;color:#fff}
.ct-page .ct-enq__list i{flex:0 0 42px;width:42px;height:42px;border-radius:50%;background:rgba(255,255,255,.13);color:#FFC74D;display:flex;align-items:center;justify-content:center;--hole:#1f5f6e}
.ct-page .ct-enq__list i svg{width:21px;height:21px}
.ct-page .ct-enq__mail{display:flex;gap:10px;align-items:center;margin:22px 0 0!important;padding-top:18px;border-top:1px solid rgba(255,255,255,.22);font-size:16px;color:rgba(255,255,255,.88)}
.ct-page .ct-enq__mail svg{flex:none;width:20px;height:20px;color:#FFC74D}
.ct-page .ct-enq__mail a{color:#fff!important;font-weight:600;border-bottom:1px solid rgba(255,255,255,.5);overflow-wrap:anywhere}
.ct-page .ct-formcard{background:#fff;border:1px solid var(--line);border-radius:16px;box-shadow:0 18px 40px -30px rgba(7,40,79,.55);padding:30px 32px}
.ct-page .ct-formhead{margin-bottom:18px}
.ct-page .ct-formlabel{display:flex;align-items:center;gap:12px;font-size:13px;font-weight:700;letter-spacing:.15em;text-transform:uppercase;color:var(--t);margin:0 0 8px}
.ct-page .ct-formlabel::before{content:"";width:28px;height:2px;background:var(--c)}
.ct-page .ct-formhead h3{font-size:25px;margin-bottom:4px}
.ct-page .ct-formhead p{margin:0}
.ct-page .ct-formhead p:last-child{font-size:15.5px;color:var(--mut)}
.ct-page .ct-formnote{display:flex;gap:8px;align-items:flex-start;font-size:14px;line-height:1.5;color:var(--mut);margin:14px 0 0}
.ct-page .ct-formnote svg{flex:0 0 16px;width:16px;height:16px;margin-top:2px;color:var(--n)}
.ct-page .ct-formnote a{color:var(--t)!important;border-bottom:1px solid currentColor}
/* Forminator (form 84933) */
.ct-page .ct-form{container:ctf / inline-size}
.ct-page .ct-form .forminator-ui.forminator-custom-form{margin:0!important;padding:0!important;background:none!important;border:0!important;display:grid!important;grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:14px}
.ct-page .ct-form .forminator-ui.forminator-custom-form>*{grid-column:1/-1}
.ct-page .ct-form .forminator-ui.forminator-custom-form>.forminator-row{margin:0 0 14px!important;gap:14px}
.ct-page .ct-form .forminator-ui.forminator-custom-form>.forminator-row>.forminator-col{padding:0!important}
.ct-page .ct-form .forminator-ui.forminator-custom-form>.forminator-row-last{margin-bottom:0!important}
.ct-page .ct-form .forminator-ui .forminator-row:has(#name-1),.ct-page .ct-form .forminator-ui .forminator-row:has(#email-1){display:contents!important}
.ct-page .ct-form .forminator-ui #name-1,.ct-page .ct-form .forminator-ui #phone-1,.ct-page .ct-form .forminator-ui #email-1,.ct-page .ct-form .forminator-ui #text-1{grid-column:auto;min-width:0;padding:0!important;margin:0 0 14px!important}
@container ctf (max-width:330px){.ct-page .ct-form .forminator-ui.forminator-custom-form{grid-template-columns:minmax(0,1fr)}}
.ct-page .ct-form .forminator-ui .forminator-label{display:block!important;font-size:14.5px!important;font-weight:600!important;color:var(--n)!important;margin:0 0 6px!important;font-family:var(--bf)!important}
.ct-page .ct-form .forminator-ui .forminator-required{color:var(--c2)!important}
.ct-page .ct-form .forminator-ui input.forminator-input,.ct-page .ct-form .forminator-ui textarea.forminator-textarea{width:100%!important;height:46px!important;border:1px solid #C9D3D6!important;border-radius:6px!important;background:#fff!important;padding:2px 14px 0!important;font-size:15.5px!important;color:var(--n)!important;font-family:var(--bf)!important;box-shadow:none!important}
.ct-page .ct-form .forminator-ui textarea.forminator-textarea{height:auto!important;min-height:108px!important;padding:12px 14px!important}
.ct-page .ct-form .forminator-ui input.forminator-input:focus,.ct-page .ct-form .forminator-ui textarea.forminator-textarea:focus{border-color:var(--t2)!important;box-shadow:0 0 0 3px rgba(26,153,170,.18)!important;outline:0!important}
.ct-page .ct-form .forminator-ui .iti{display:block!important;width:100%!important}
.ct-page .ct-form .forminator-ui .iti input[type=text],.ct-page .ct-form .forminator-ui .iti input[type=tel]{padding-left:92px!important}
.ct-page .ct-form .forminator-ui .forminator-checkbox-box{border-color:var(--t)!important}
.ct-page .ct-form .forminator-ui .forminator-checkbox__label,.ct-page .ct-form .forminator-ui .forminator-consent__label{font-family:var(--bf)!important}
.ct-page .ct-form .forminator-ui .forminator-button-submit{display:flex!important;align-items:center;justify-content:center;width:100%!important;height:52px!important;background:var(--c3)!important;color:#fff!important;border:0!important;border-radius:8px!important;font-size:17.5px!important;font-weight:600!important;font-family:var(--bf)!important;transition:background .25s}
.ct-page .ct-form .forminator-ui .forminator-button-submit:hover{background:var(--c2)!important}
.ct-page .ct-form .forminator-ui .forminator-button-submit::after{content:"\2192";margin-left:10px}
.ct-page .ct-form .forminator-module-edit-link{display:none!important}
.ct-page .ct-form .forminator-ui .forminator-field-textarea .forminator-description{display:none!important}
.ct-page .ct-form .forminator-g-recaptcha iframe{width:304px!important;max-width:none!important}
@container ctf (max-width:303px){.ct-page .ct-form .forminator-g-recaptcha{transform:scale(.8);transform-origin:0 0;width:243px!important;height:63px!important;overflow:visible!important}}

/* 5 APPROACH: number + tag/title row and icon + text row shared by the three cards (subgrid) */
.ct-page .ct-ways{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.ct-page .ct-way{background:#fff;padding:24px 24px 24px;display:grid;grid-template-columns:58px minmax(0,1fr);gap:16px 16px;align-content:start}
@supports (grid-template-rows:subgrid){.ct-page .ct-way{grid-row:span 2;grid-template-rows:subgrid}}
.ct-page .ct-way__n{width:54px;height:54px;border-radius:50%;background:var(--num);color:#fff;display:flex;align-items:center;justify-content:center;font-family:var(--hf);font-weight:700;font-size:26px;line-height:1}
.ct-page .ct-way__tag{display:block;font-size:13px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--tag);margin:2px 0 5px}
.ct-page .ct-way h3{font-size:23px;line-height:1.15}
.ct-page .ct-way__ic{width:58px;height:58px;border-radius:50%;background:var(--pill);color:var(--ico);display:flex;align-items:center;justify-content:center;--hole:var(--pill)}
.ct-page .ct-way__ic svg{width:30px;height:30px}
.ct-page .ct-way p{font-size:16.5px;margin:0;align-self:center}
.ct-page .ct-band{display:flex;align-items:center;gap:14px 20px;flex-wrap:wrap;margin-top:22px;padding:16px 18px 16px 22px;border-radius:12px;background:#fff;border:1px solid var(--line)}
.ct-page .ct-band .ct-ic{flex:0 0 40px;width:40px;height:40px}
.ct-page .ct-band p{flex:1 1 260px;margin:0;font-size:16.5px;line-height:1.4}
.ct-page .ct-band strong{display:block;font-family:var(--hf);font-size:21px;letter-spacing:-.015em;color:var(--n)}

/* 6 FIT: the photo bleeds to the page edge and is exactly as tall as the cards (U13) */
.ct-page .ct-fit{display:grid;grid-template-columns:minmax(0,42fr) minmax(0,58fr);gap:20px;align-items:stretch;padding-right:var(--gut)}
.ct-page .ct-fit__photo{position:relative;min-height:100%}
.ct-page .ct-fit__photo .ct-img{position:absolute;inset:0;border-radius:0 14px 14px 0}
.ct-page .ct-fitgrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));grid-auto-rows:1fr;gap:14px}
.ct-page .ct-fitcard{background:#fff;padding:20px 18px}
.ct-page .ct-fitcard__top{display:flex;gap:12px;align-items:center;margin-bottom:10px}
.ct-page .ct-fitcard .ct-ic{flex:0 0 40px;width:40px;height:40px;border-radius:50%;background:color-mix(in srgb,var(--tone) 13%,#fff);display:flex;align-items:center;justify-content:center;--hole:color-mix(in srgb,var(--tone) 13%,#fff)}
.ct-page .ct-fitcard .ct-ic svg{width:22px;height:22px}
.ct-page .ct-fitcard h3{font-size:18.5px;line-height:1.2}
.ct-page .ct-fitcard p{font-size:15.8px;line-height:1.5}

/* 7 JOURNEY: four circles on one colour-changing line */
.ct-page .ct-steps{position:relative;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;text-align:center}
.ct-page .ct-steps::before{content:"";position:absolute;top:35px;left:12.5%;right:12.5%;height:5px;border-radius:3px;background:linear-gradient(90deg,var(--t2),var(--g) 33%,var(--c) 66%,var(--n))}
.ct-page .ct-step{position:relative;display:grid;grid-template-columns:minmax(0,1fr);align-content:start}
@supports (grid-template-rows:subgrid){.ct-page .ct-step{grid-row:span 3;grid-template-rows:subgrid;row-gap:0}}
.ct-page .ct-step__n{width:74px;height:74px;border-radius:50%;background:var(--tone);color:#fff;display:flex;align-items:center;justify-content:center;margin:0 auto 18px;font-family:var(--hf);font-size:27px;font-weight:700;line-height:1;box-shadow:0 0 0 6px var(--sea)}
.ct-page .ct-step h3{font-size:21px;margin-bottom:6px}
.ct-page .ct-step p{font-size:16.5px;max-width:250px;margin:0 auto}

/* 8 TOPICS: 4×2 icon tiles + the coral tick list */
.ct-page .ct-topics{display:grid;grid-template-columns:minmax(0,1fr) 290px;gap:30px;align-items:start}
.ct-page .ct-topicgrid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.ct-page .ct-topic{background:#fff;display:flex;flex-direction:column;overflow:hidden;color:var(--n)!important}
.ct-page .ct-topic__art{height:96px;display:flex;align-items:center;justify-content:center;background:color-mix(in srgb,var(--tone) 13%,#fff)}
.ct-page .ct-topic__ic{width:72px;height:72px;border-radius:50%;background:#fff;color:var(--tone);display:flex;align-items:center;justify-content:center;--hole:#fff;transition:transform .35s cubic-bezier(.2,.7,.2,1)}
.ct-page .ct-topic__ic svg{width:38px;height:38px}
.ct-page .ct-topic:hover .ct-topic__ic{transform:scale(1.06)}
.ct-page .ct-topic h3{display:flex;align-items:center;justify-content:center;flex:1;min-height:66px;padding:10px 12px;font-size:17px;line-height:1.25;text-align:center}
.ct-page .ct-topic--all{background:var(--n)}
.ct-page .ct-topic--all .ct-topic__art{background:rgba(255,255,255,.08)}
.ct-page .ct-topic--all .ct-topic__ic{background:rgba(255,255,255,.12);color:#FFC74D}
.ct-page .ct-topic--all h3{color:#fff}
.ct-page .ct-goals{display:grid;gap:11px}
.ct-page .ct-goals li{display:flex;gap:11px;align-items:flex-start;font-size:16px;line-height:1.4;color:var(--n)}
.ct-page .ct-goals .ct-tick{--tk:var(--c3);flex-basis:22px;width:22px;height:22px;margin-top:1px}
.ct-page .ct-goals .ct-tick svg{width:13px;height:13px}
.ct-page .ct-topics__side .ct-btn{margin-top:22px;width:100%;white-space:normal;text-align:center;font-size:15.5px}
.ct-page .ct-topics__side .ct-btn svg{color:var(--t2)}

/* 9 LOCATIONS: text · map · tick card, on pale sea with the IMG-04 backdrop */
.ct-page #ct-locations{background:var(--sea);overflow:hidden}
.ct-page .ct-loc{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.05fr) minmax(0,.95fr);gap:28px;align-items:center}
.ct-page .ct-loc .ct-head{margin-bottom:18px}
.ct-page .ct-loc .ct-h2{font-size:clamp(28px,3.1cqi,38px)!important}
.ct-page .ct-loc__count{display:block;font-family:var(--hf);font-weight:700;font-size:24px;line-height:1.15;letter-spacing:-.015em;color:var(--n);margin:0 0 10px}
.ct-page .ct-loclist{border-top:1px solid #BCD8DC}
.ct-page .ct-loclist li{display:grid;gap:1px;padding:7px 0 6px;border-bottom:1px solid #CFE3E6;font-size:15.5px;line-height:1.35}
.ct-page .ct-loclist b{font-weight:600;color:var(--n)}
.ct-page .ct-loclist b::before{content:"";display:inline-block;width:9px;height:9px;border-radius:50%;background:var(--c);margin:0 8px 1px 0}
.ct-page .ct-map .kti-map{max-width:400px}
.ct-page .ct-plans{background:#fff;border-radius:14px;padding:22px 22px;display:grid;gap:16px;box-shadow:0 18px 40px -30px rgba(7,40,79,.55)}
.ct-page .ct-plan{display:flex;gap:13px;align-items:flex-start}
.ct-page .ct-plan h3{font-size:18.5px;margin:0 0 2px}
.ct-page .ct-plan p{font-size:15.5px;line-height:1.45}

/* 10 REVIEWS: quote / logo rows shared by the three cards (subgrid) */
.ct-page .ct-tests{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.ct-page .ct-test{background:#fff;padding:26px 26px 22px;display:grid;grid-template-columns:minmax(0,1fr);row-gap:16px;align-content:start;--tone:var(--t2)}
@supports (grid-template-rows:subgrid){.ct-page .ct-test{grid-row:span 2;grid-template-rows:subgrid}}
.ct-page .ct-test__q{display:grid;grid-template-columns:34px minmax(0,1fr);gap:12px;align-items:start}
.ct-page .ct-test__q>svg{width:34px;height:34px;color:#BFE3E8}
.ct-page .ct-test blockquote{font-family:var(--hf);font-size:18px;line-height:1.5;color:var(--n)}
.ct-page .ct-test cite{display:grid;grid-template-columns:104px minmax(0,1fr);gap:16px;align-items:center;padding-top:16px;border-top:1px solid #DCE5E7;font-size:15px;font-weight:600;line-height:1.35;color:var(--n)}
.ct-page .ct-test cite img{max-width:104px;max-height:58px;width:auto;height:auto;object-fit:contain;justify-self:start}
.ct-page .ct-srcnote{font-size:15px;color:var(--ink);margin:18px 0 0}
.ct-page .ct-srcnote a{color:var(--t)!important;border-bottom:1px solid currentColor}

/* 11 FAQ: two columns of five (user, 2026-11-25); every closed row has the same height */
.ct-page .ct-faqs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px 18px;align-items:start}
.ct-page .ct-faqcol{display:grid;grid-template-columns:minmax(0,1fr);gap:10px}
.ct-page .ct-faq{margin:0;border:1px solid var(--line);border-radius:8px;transition:box-shadow .3s}
.ct-page .ct-faq[open]{box-shadow:0 12px 26px -18px rgba(7,40,79,.45)}
.ct-page .ct-faq summary{justify-content:space-between;gap:16px;min-height:66px;padding:12px 20px 10px;font-size:17px;font-weight:500;line-height:1.3;color:var(--n)}
.ct-page .ct-faq summary svg{flex:0 0 20px;width:20px;height:20px;stroke-width:2.4;color:var(--n);transition:transform .3s}
.ct-page .ct-faq[open] summary svg{transform:rotate(180deg)}
.ct-page .ct-faq__a{padding:0 54px 18px 20px;font-size:16.5px}
.ct-page .ct-faq__a a{color:var(--t)!important;font-weight:600}

/* 12 CTA: deep-teal band, IMG-03 fading in from the right */
.ct-page #ct-cta{padding:0;overflow:hidden;background:var(--t)}
.ct-page .ct-cta__bg{position:absolute;top:0;bottom:0;right:0;width:52%}
.ct-page .ct-cta__bg .ct-img{height:100%;border-radius:0}
.ct-page #ct-cta::after{content:"";position:absolute;inset:0;pointer-events:none;background:linear-gradient(90deg,var(--t) 0%,var(--t) 46%,rgba(3,77,100,.78) 62%,rgba(3,77,100,.12) 100%)}
.ct-page .ct-cta{position:relative;z-index:1;padding:66px 32px 66px var(--gut);max-width:calc(var(--gut) + 680px)}
.ct-page .ct-cta .ct-eyebrow{color:#FFC74D}
.ct-page .ct-cta .ct-h2{color:#fff;font-size:clamp(31px,4.2cqi,48px)!important;margin-bottom:14px}
.ct-page .ct-cta__lead{color:rgba(255,255,255,.94);font-size:18.5px;max-width:560px;margin:0 0 22px}
.ct-page .ct-cta__ben{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px 24px;margin:0 0 30px}
.ct-page .ct-cta__ben li{display:flex;gap:11px;align-items:center;font-weight:500;font-size:16.8px;line-height:1.3;color:#fff}
.ct-page .ct-cta__ben .ct-tick{--tk:#fff;color:var(--t)}

/* ---------- container breakpoints (side header: the page column is narrower than the window) ---------- */
@container ct (max-width:1150px){
 .ct-page .ct-hero__panel{padding-right:22px}
 .ct-page .ct-strip li{padding:2px 12px;gap:11px;font-size:14.5px}
 .ct-page .ct-strip strong{font-size:15.5px}
 .ct-page .ct-strip .ct-ic{flex-basis:32px;width:32px;height:32px}
 .ct-page .ct-btn{font-size:16px;padding:2px 18px 0}
 .ct-page .ct-promise{padding:20px 18px;gap:14px}
 .ct-page .ct-promise h3{font-size:19px}
 .ct-page .ct-topics{grid-template-columns:minmax(0,1fr)}
 .ct-page .ct-topics__side{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:16px 30px;align-items:end}
 .ct-page .ct-goals{grid-template-columns:repeat(2,minmax(0,1fr));gap:10px 24px}
 .ct-page .ct-topics__side .ct-btn{width:auto;margin-top:0}
 .ct-page .ct-fitgrid{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@container ct (max-width:960px){
 .ct-page .ct-loc{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
 .ct-page .ct-loc__text{grid-column:1/-1}
 .ct-page .ct-loc__text .ct-loclist{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:24px}
 .ct-page .ct-hero{grid-template-columns:minmax(0,1fr)}
 .ct-page .ct-hero__panel{padding:48px 32px 44px}
 .ct-page .ct-hero__photo{min-height:0;aspect-ratio:16/9}
 .ct-page .ct-hero__photo .ct-img{clip-path:ellipse(120% 100% at 50% 100%)}
 .ct-page .ct-faq summary{min-height:74px}
 .ct-page .ct-strip{grid-template-columns:repeat(6,minmax(0,1fr));row-gap:16px}
 .ct-page .ct-strip li{grid-column:span 2}
 .ct-page .ct-strip li:nth-child(n+4){grid-column:span 3}
 .ct-page .ct-strip li:nth-child(4){border-left:0;padding-left:0}
 .ct-page .ct-quotes{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ct-page .ct-promises{grid-template-columns:minmax(0,1fr);gap:12px}
 .ct-page .ct-enq,.ct-page .ct-ways,.ct-page .ct-tests{grid-template-columns:minmax(0,1fr)}
 .ct-page .ct-way,.ct-page .ct-test{grid-row:auto;grid-template-rows:auto}
 .ct-page .ct-fit{grid-template-columns:minmax(0,1fr);padding:0 32px}
 .ct-page .ct-fit__photo{min-height:0;aspect-ratio:16/9}
 .ct-page .ct-fit__photo .ct-img{border-radius:14px}
 .ct-page .ct-steps{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:34px}
 .ct-page .ct-steps::before{display:none}
 .ct-page .ct-step{grid-row:auto;grid-template-rows:auto}
 .ct-page .ct-step__n{box-shadow:none}
 .ct-page .ct-topicgrid{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ct-page .ct-cta__bg{width:100%;opacity:.35}
 .ct-page #ct-cta::after{background:linear-gradient(90deg,var(--t) 0%,rgba(3,77,100,.92) 60%,rgba(3,77,100,.75) 100%)}
 .ct-page .ct-cta{padding:56px 32px;max-width:760px}
}
@container ct (max-width:719px){
 .ct-page .ct-faqs{grid-template-columns:minmax(0,1fr)}
 .ct-page .ct-loc,.ct-page .ct-loc__text .ct-loclist,.ct-page .ct-goals,.ct-page .ct-topics__side{grid-template-columns:minmax(0,1fr)}
 .ct-page .ct-topics__side .ct-btn{width:100%}
}
@container ct (max-width:640px){
 .ct-page{--pad:40px}
 .ct-page .ct-section{--pad:40px}
 .ct-page .ct-wrap,.ct-page .ct-fit{padding:0 18px}
 .ct-page .ct-intro{font-size:17px}
 .ct-page .ct-hero__panel{padding:40px 18px 36px}
 .ct-page .ct-btns{flex-direction:column;align-items:stretch}
 .ct-page .ct-btn{white-space:normal;text-align:center}
 .ct-page .ct-strip{grid-template-columns:minmax(0,1fr);padding:8px 0;row-gap:0}
 .ct-page .ct-strip li,.ct-page .ct-strip li:nth-child(n+4){grid-column:auto;border-left:0;border-top:1px solid #C3DEE2;padding:11px 0}
 .ct-page .ct-strip li:first-child{border-top:0}
 .ct-page .ct-quotes,.ct-page .ct-fitgrid,.ct-page .ct-steps,.ct-page .ct-cta__ben{grid-template-columns:minmax(0,1fr)}
 .ct-page .ct-fitgrid{grid-auto-rows:auto}
 .ct-page .ct-topicgrid{gap:12px}
 .ct-page .ct-topic__art{height:80px}
 .ct-page .ct-topic__ic{width:56px;height:56px}
 .ct-page .ct-topic__ic svg{width:30px;height:30px}
 .ct-page .ct-topic h3{font-size:16px;min-height:60px;padding:8px}
 .ct-page .ct-enq__panel{padding:36px 22px;border-radius:12px}
 .ct-page .ct-formcard{padding:22px 18px;border-radius:12px}
 .ct-page .ct-way{padding:22px 20px;grid-template-columns:50px minmax(0,1fr);column-gap:14px}
 .ct-page .ct-way__n{width:48px;height:48px;font-size:23px}
 .ct-page .ct-way__ic{width:50px;height:50px}
 .ct-page .ct-way__ic svg{width:26px;height:26px}
 .ct-page .ct-band .ct-btn{flex:1 1 100%}
 .ct-page .ct-test{padding:22px 20px 20px}
 .ct-page .ct-test__q{grid-template-columns:minmax(0,1fr)}
 .ct-page .ct-test__q>svg{width:28px;height:28px}
 .ct-page .ct-faq summary{min-height:76px;padding:12px 16px 10px;font-size:16.5px}
 .ct-page .ct-faq__a{padding:0 16px 16px}
 .ct-page .ct-cta{padding:48px 18px}
}
@container ct (max-width:400px){
 .ct-page .ct-test cite{grid-template-columns:minmax(0,1fr)}
 .ct-page .ct-hero h1{font-size:36px!important}
 .ct-page .ct-topicgrid{grid-template-columns:minmax(0,1fr)}
 .ct-page .ct-topic{flex-direction:row}
 .ct-page .ct-topic__art{flex:0 0 80px;height:auto;min-height:64px}
 .ct-page .ct-topic h3{justify-content:flex-start;text-align:left;padding:8px 16px}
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
def bd(slot):
    """A photo behind a section's content (U24): never read out, hidden and not downloaded on phones."""
    src, mid, w, h, _ = PHOTOS[slot]
    return (f'<figure class="ct-bd" data-img="{slot}" aria-hidden="true"><picture><source media="(max-width:767px)" srcset="{kb.GIF}">'
            f'<img src="{UP}{src}" alt="" data-standin="{mid}" width="{w}" height="{h}" loading="lazy" decoding="async"></picture></figure>')
def ask(cls="ct-btn--c"): return f'<a class="ct-btn {cls}" href="#ct-enquire">Get a Custom Proposal {I("arrow")}</a>'
def browse(cls): return ext(COURSES, f'Browse Corporate Courses {I("arrow")}', f"ct-btn {cls}")

# ---------------------------------------------------------------- 1 HERO (no eyebrow, U23)
sec("hero", f'''<div class="ct-hero"><div class="ct-hero__panel">
<h1>Customized Corporate Training in {COUNTRY}</h1>
<p class="ct-hero__sub">Practical, relevant training that helps your team grow, perform and make a bigger impact.</p>
<p class="ct-hero__lead">Knowles helps organizations run existing courses, customize proven programs or build bespoke learning.</p>
<div class="ct-btns">{ask()}{browse("ct-btn--o")}</div>
<p class="ct-hand">Stronger people, brighter {COUNTRY}</p>
</div><div class="ct-hero__photo">{photo("IMG-01", hero=True, pos="60% 40%")}</div></div>''')

# ---------------------------------------------------------------- 2 FORMATS STRIP
strip = [("team", "c", "In-house training", f"at your office in {COUNTRY}"), ("laptop", "t2", "Live online", f"anywhere in {COUNTRY}"),
         ("team", "g", "Blended learning", "in person and online"), ("gear", "n", "1,500+ courses", "to choose from or customize"),
         ("target", "c", "Tailored", "to your team and goals")]
sec("formats", wrap('<ul class="ct-strip" aria-label="Training formats">' + "".join(
    f'<li><span class="ct-ic c-{c}">{I(i)}</span><span><strong>{t}</strong>{d}</span></li>' for i, c, t, d in strip) + "</ul>"))

# ---------------------------------------------------------------- 3 WHY (example statements, not testimonials: no names or companies)
quotes = [("b", "#E6F1FB", "Our new supervisors were promoted for their technical skills, not for leading people."),
          ("g", "#FDF3DA", "Our front-line staff need more confidence with difficult customers."),
          ("t2", "#DFF3F1", "Our teams in different districts don’t communicate well with each other."),
          ("c", "#FDE8E3", "We want training our people can use at work the next day.")]
promises = [("doc", "c", "No training brief needed", "Just tell us what you’re looking for in a few lines. We’ll take it from there."),
            ("clockf", "b", "We reply within one working day", "Your enquiry goes straight to our training consultants."),
            ("chat", "t2", "Ask before you commit", "Discuss with our team, get your questions answered, and explore options. No obligation.")]
sec("why", wrap(
    head("Why customized training", "Start with what you see at work",
         "Tell us what’s getting in the way and we’ll help you find the right training or a program design that fits your team, your goals and your budget. You don’t need to diagnose the training need yourself.")
    + '<div class="ct-quotes">' + "".join(f'<figure class="ct-quote c-{c}" style="--bg:{bg}">{I("quote")}<blockquote>{q}</blockquote></figure>' for c, bg, q in quotes) + "</div>"
    + '<div class="ct-promises">' + "".join(f'<div class="ct-promise ct-card ct-hover c-{c}"><span class="ct-ic">{I(i)}</span><div><h3>{t}</h3><p>{d}</p></div></div>' for i, c, t, d in promises) + "</div>"))

# ---------------------------------------------------------------- 4 ENQUIRY (the reference layout: a solid panel beside the form card; the panel copy from the mock-up)
MAIL = '<a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a>'
needs = [("bulb", "Ideas for your team"), ("grid", "Program options"), ("target", "A custom recommendation")]
sec("enquire", wrap(f'''<div class="ct-enq"><div class="ct-enq__panel"><div>
{head("Enquire", "What would you like your team to achieve?", "Share a few details and we’ll get back to you with ideas, options or a custom recommendation, with no obligation.")}
<ul class="ct-enq__list">{"".join(f'<li><i>{I(i)}</i><span>{t}</span></li>' for i, t in needs)}</ul>
<p class="ct-enq__mail">{I("mail")}<span>Prefer email? {MAIL}</span></p>
</div></div>
<div class="ct-formcard"><div class="ct-formhead"><p class="ct-formlabel">Enquiry form</p><h3>Tell us your training requirements.</h3><p>We reply within one working day.</p></div>
<div class="ct-form">[forminator_form id="{FORM_ID}"]</div>
<p class="ct-formnote">{I("lock")}<span>We use your details only to respond to this enquiry. See our {ext(SITE + "/privacy-policy/", "privacy policy")}.</span></p></div></div>'''), "ct-sea")

# ---------------------------------------------------------------- 5 APPROACH
ways = [("1", "var(--n)", "var(--t)", "#E6F1FB", "var(--b)", "Ready to use", "Run an existing course", "doc", "Choose from 1,500+ proven courses, ready to deliver."),
        ("2", "var(--g)", "var(--g2)", "#E3F4E9", "var(--gr)", "Blend and adapt", "Customize a course", "gear", "Tailor the content to your sector, team and objectives."),
        ("3", "var(--c3)", "var(--c2)", "#FDF3DA", "var(--g)", "Fully customized", "Develop a bespoke program", "bulb", "Work with our team to design a learning solution from scratch.")]
sec("approach", wrap(
    head("Program options", "Three ways to build the right program", "Start from what fits: a proven course, a tailored version or a program built from scratch.")
    + '<div class="ct-ways">' + "".join(
        f'<div class="ct-way ct-card ct-hover" style="--num:{num};--tag:{tag};--pill:{pill};--ico:{ico};--tone:{num}"><span class="ct-way__n">{n}</span>'
        f'<div><span class="ct-way__tag">{tg}</span><h3>{t}</h3></div><span class="ct-way__ic">{I(i)}</span><p>{d}</p></div>'
        for n, num, tag, pill, ico, tg, t, i, d in ways) + "</div>"
    + f'<div class="ct-band c-t2"><span class="ct-ic">{I("chat")}</span><p><strong>Not sure which fits?</strong>Tell us the goal and we will recommend one.</p>{ask()}</div>'), "ct-sea")

# ---------------------------------------------------------------- 6 FIT
fit = [("target", "c", "Objectives and content", "Focus on the outcomes that matter to you."),
       ("bars", "b", "Examples and industry context", f"Use relevant, real-world examples from your sector and the {COUNTRY} market."),
       ("team", "gr", "Activities and scenarios", "Include practical exercises and case studies."),
       ("person", "g", "Roles and experience levels", "Adapt for different roles and seniority levels."),
       ("clock", "pu", "Duration and format", "Choose the right length and delivery mode."),
       ("route", "or", "Sequence and pathways", "Build a journey across multiple topics.")]
sec("fit", wrap(head("Who it’s for", "What we can fit to your team", f"Every program is designed and delivered with {COUNTRY} in mind."))
    + f'<div class="ct-fit"><div class="ct-fit__photo">{photo("IMG-02", pos="50% 35%")}</div><div class="ct-fitgrid">'
    + "".join(f'<div class="ct-fitcard ct-card ct-hover c-{c}"><div class="ct-fitcard__top"><span class="ct-ic">{I(i)}</span><h3>{t}</h3></div><p>{d}</p></div>' for i, c, t, d in fit)
    + "</div></div>")

# ---------------------------------------------------------------- 7 JOURNEY
steps = [("t2", "Tell us your priorities", "Talk to us about your goals, team and context."),
         ("g", "We clarify the requirement", "We ask about anything that would shape the program."),
         ("c", "We recommend an approach", "We suggest the best approach and options."),
         ("n", "You review the proposal", "Content, format, timeline and investment, before anything is agreed.")]
sec("journey", wrap(
    head("How it works", "A clear next step at every stage", "From the first conversation to the proposal, we keep the process simple and supportive.")
    + '<ol class="ct-steps">' + "".join(f'<li class="ct-step c-{c}"><span class="ct-step__n">{k + 1:02d}</span><h3>{t}</h3><p>{d}</p></li>' for k, (c, t, d) in enumerate(steps)) + "</ol>"), "ct-sea")

# ---------------------------------------------------------------- 8 TOPICS (pages and hub tabs with content, section-map.md §8; never the empty category pages)
HUB = lambda tab: COURSES + S.tab(tab)
topics = [("team", "c", "Leadership", SITE + "/leadership-training-courses-in-belize/"),
          ("talk", "t2", "Communication", HUB("Communication Skills")),
          ("meet", "g", "Interpersonal Communication", SITE + "/interpersonal-communication-skills-training-courses-workshops-in-belize/"),
          ("head", "n", "Customer Service", HUB("Customer Service")),
          ("rise", "c", "Sales &amp; Business Development", HUB("Sales")),
          ("person", "t2", "Personal Effectiveness", HUB("Personal Development")),
          ("leaf", "g", "Soft Skills", HUB("Career Skills"))]          # no Soft Skills tab on the hub: Career Skills (Q2, approved)
def tile(i, c, t, u, cls=""):
    return (f'<a class="ct-topic ct-card ct-hover c-{c}{cls}" href="{u}" target="_blank" rel="noopener"><span class="ct-topic__art"><span class="ct-topic__ic">{I(i)}</span></span>'
            f'<h3>{t}</h3></a>')
goals = ["Build a high-performing team", "Improve service and client satisfaction", "Strengthen leadership, communication and collaboration",
         "Increase productivity and accountability", "Support change and innovation", "Develop future leaders",
         "Create a positive workplace culture", f"Address industry-specific needs in {COUNTRY}"]
sec("topics", wrap(
    head("Training topics", "What does your team need to strengthen?", f"Pick a starting point. Every topic can be tailored to your team in {COUNTRY}.")
    + '<div class="ct-topics"><div class="ct-topicgrid">' + "".join(tile(*t) for t in topics) + tile("grid", "n", "See all courses", COURSES, " ct-topic--all") + "</div>"
    + '<div class="ct-topics__side"><ul class="ct-goals">' + "".join(f'<li><span class="ct-tick">{I("check")}</span><span>{g}</span></li>' for g in goals) + "</ul>"
    + f'<a class="ct-btn ct-btn--o" href="#ct-enquire">{I("doc")}Request a Customized Training Plan</a></div></div>'))

# ---------------------------------------------------------------- 9 LOCATIONS (the country's one map: ../map/map-config.json → page, 9 cities in 5 districts)
M = kb.country_map(os.path.join(HERE, ".."))
plans = [(f"Multi-site delivery across {COUNTRY}", "One program, delivered at your offices in different towns."),
         ("Multiple cohorts and phased rollouts", "Several groups across training dates, or a rollout in phases."),
         ("Pilot sessions", "Start with one session before committing to the full program."),
         ("In-person, virtual or blended", "Choose the mix that suits each team and location.")]
sec("locations", bd("BG-01") + wrap(
    f'''<div class="ct-loc"><div class="ct-loc__text">{head(f"Across {COUNTRY}", "Planning for several teams or sites?", f"We can design a multi-site rollout across {COUNTRY}. Whether your teams are in Belize City, San Pedro, Belmopan, Dangriga or Punta Gorda, we’ll tailor the program to your structure, schedule and goals.")}
<p class="ct-loc__count">{len(M.cities)} locations across {len(M.regions)} districts</p><ul class="ct-loclist">{"".join(f'<li><b>{r}</b><span>{" · ".join(c)}</span></li>' for r, c in M.regions)}</ul></div>
<div class="ct-map">{M.svg()}</div>
<ul class="ct-plans">{"".join(f'<li class="ct-plan"><span class="ct-tick">{I("check")}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for t, d in plans)}</ul></div>'''))

# ---------------------------------------------------------------- 10 REVIEWS (word for word from this site's reviews page 72688, read 2026-11-26; Singapore clients, Q1 approved;
# cards show logo, quote and name, no course, no date: shared/rules/content-rules.md → Testimonial card format)
tests = [("Good if can also tailor to the level of participants in the workshop (similar to how it was conducted today). The trainer is very flexible!",
          "Singapore Institute of Management Group Limited", "2023/05/Singapore-Institute-of-Management-Group-Limited-200x96-1.png", 200, 96),
         ("It’s a great session with Karan, really appreciate the well-planned training materials and his facilitating skills",
          "Global PSA Singapore", "2023/05/Global-PSA-Singapore.png", 168, 81),
         ("The Trainer has been an excellent Coach who brought life to his training … I was totally engaged in his training and was able to pick up the theoretical information from his excellent communication skill.",
          "FrieslandCampina Development Centre AMEA Pte Ltd", "2023/05/Friesland.png", 200, 132)]
sec("testimonials", wrap(
    head("Client reviews", "What clients say", "Feedback from organizations we have trained, published word for word on our reviews page.")
    + '<div class="ct-tests">' + "".join(
        f'<figure class="ct-test ct-card ct-hover"><div class="ct-test__q">{I("quote")}<blockquote>{q}</blockquote></div>'
        f'<cite><img src="{UP}{logo}" alt="{org} logo" width="{w}" height="{h}" loading="lazy" decoding="async"><span>{org}</span></cite></figure>'
        for q, org, logo, w, h in tests) + "</div>"
    + f'<p class="ct-srcnote">Read more on our {ext(REVIEWS, "client reviews page")}.</p>'), "ct-white")

# ---------------------------------------------------------------- 11 FAQ (answers from KTI's published information: section-map.md → Facts)
FAQS = [
 ("How do we choose the right course?", "Start with the goal and the people involved. We hold a pre-course consultation to understand your goals and context, then recommend an existing course, a customized version or a bespoke program."),
 (f"Where in {COUNTRY} do you deliver training?", f"We deliver at your premises across {COUNTRY}, including {M.sentence()}, or at an arranged venue that we can recommend for you."),
 ("Do you offer live online and in-house training?", "Yes. We deliver in-house at your premises, and as interactive, facilitator-led virtual sessions with the same activities as the in-person format. The two can be combined into a blended program."),
 ("How quickly will you reply to our enquiry?", f"We reply in less than 1 working day. Your enquiry goes to our training consultants, who come back to you directly. You can also email {MAIL}."),
 ("Can you train several teams or locations at once?", "Yes. We can run several cohorts across different dates and towns, roll a program out in phases, or start with a pilot session. For interactive workshops the ideal group is 5 to 15 participants."),
 ("What can be customized?", "Duration, depth and emphasis are tailored to your objectives without diluting the core capability: the content, examples, activities, level, format and the order of topics."),
 ("Can you use examples from our industry?", "Yes. We adapt the examples, terminology, activities and action plans to your sector."),
 ("What affects the quote and the lead time?", "Mainly the number of participants, the duration, the delivery format and location, and how much customization is needed. You see the scope, schedule and quotation before anything is agreed."),
 ("How far in advance should we book?", "Send your preferred dates as early as you can, especially for on-site or multi-site training. We reply within one working day to confirm availability."),
 ("Will participants receive a certificate?", "Yes. Each participant receives a certificate of training completion."),
]
def faq(q, a):
    return f'<details class="ct-faq" name="ct-faq"><summary><span>{q}</span>{I("chev")}</summary><div class="ct-faq__a"><p>{a}</p></div></details>'
sec("faq", wrap(
    head("FAQ", "Questions we are asked most", f"Quick answers about customizing, delivering and booking corporate training in {COUNTRY}. Something not covered here? Add it to your enquiry.")
    + '<div class="ct-faqs">' + "".join('<div class="ct-faqcol">' + "".join(faq(q, a) for q, a in part) + "</div>" for part in (FAQS[:5], FAQS[5:])) + "</div>"))

# ---------------------------------------------------------------- 12 CLOSING CTA (buttons = the hero's; no handwritten line: U21 spacing, and it would sit by the photo)
bens = ["Tailored to your goals", "Practical and relevant learning", f"Support for teams across {COUNTRY}", "Results that make a difference"]
sec("cta", f'''<div class="ct-cta__bg">{photo("IMG-03", pos="center")}</div><div class="ct-cta">
<p class="ct-eyebrow">Next step</p><h2 class="ct-h2">Let us help you take your next step</h2>
<p class="ct-cta__lead">Talk to our team about your goals. We’re ready to design a training solution that makes a real difference in {COUNTRY}.</p>
<ul class="ct-cta__ben">{"".join(f'<li><span class="ct-tick">{I("check")}</span><span>{b}</span></li>' for b in bens)}</ul>
<div class="ct-btns">{ask()}{browse("ct-btn--line")}</div></div>''')

# ---------------------------------------------------------------- GLOBAL FOOTER (shared/rules/footer.md): category links = pages or hub tabs with content
CATS = [("Leadership Training", SITE + "/leadership-training-courses-in-belize/"),
        ("Communication Skills", SITE + "/interpersonal-communication-skills-training-courses-workshops-in-belize/"),
        ("Customer Service", HUB("Customer Service")), ("Soft Skills", HUB("Career Skills")),
        ("Problem Solving", HUB("Problem Solving & Decision Making")), ("Teamwork and Collaboration", HUB("Teamwork and Collaboration")),
        ("Personal Development", HUB("Personal Development")), ("Conflict Resolution", HUB("Conflict Resolution and Mediation"))]
H.append(ks.site_footer(X, S, CATS, spelling="US"))

# U21: handwritten lines 2–3 sections apart (only the hero has one here)
_at = [i for i, x in enumerate(H) if "ct-hand" in x]
assert all(b - a in (3, 4) for a, b in zip(_at, _at[1:])), f"U21: handwritten lines at sections {_at}"

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Caveat:wght@600&family=Inter:wght@400;500;600;700&family=Source+Serif+4:opsz,wght@8..60,600;8..60,700&display=swap" rel="stylesheet">\n')
CSS = (ks.base_css(X, D["VARS"], D["ROT"], fonts=("Inter", "Source Serif 4")) + CSS
       + ks.map_css(X, D["ROT"], style=M.page.get("style")) + ks.footer_css(X, "var(--t)"))
n = ks.write_page(OUT, X, CSS, H, ks.base_js(X), FONTS)
print(f"{OUT}: {n} bytes")
