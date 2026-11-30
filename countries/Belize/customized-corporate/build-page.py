#!/usr/bin/env python3
"""Belize · Customized Corporate Training: the first paste (Stage 2, 2026-11-26).

  python3 -I countries/Belize/customized-corporate/build-page.py [out.html]
  (default out: shared/tools/.bridge/out/belize-customized-corporate.html: the first paste only, never the repo)

Started from products/customized-corporate/tools/starter-build.py. Words: section-map.md (approved 2026-11-26, defaults).
Look: DESIGN.md (palette from its Build values). Site facts: ../DOMAIN.md. Techniques (not the look) from
the reference Customized builder (CUSTOMIZED-PAGE.md): container queries, subgrid cards, D11 photo hiding, the enquiry panel,
the two-column FAQ, the backdrop figure. After the first save the website is the only copy: never re-paste this over a
page that has had tweaks (shared/PIPELINE.md → Saving).
Tweaks 1 (2026-11-27) was made here and saved whole (the saved page still equalled this file's output, sha a3651850544e319d),
so this file = the page after Tweaks 1. Tweaks 2 (2026-11-27) the same way (sha c70ca88f9f15cdb4 → 7c8cb11350c633c4) and
Tweaks 3 (→ 6a9cd1674bdc1e61), Tweaks 4 (→ 18f3126efa5b1d3b)
Tweaks 5 (→ 88783c4c105a4472) and Tweaks 6 (→ f146ad7d6e958b17 = this file's output). Any later round: kti.edit on the saved page, unless its sha is still this output's.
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
# the final photos come at Stage 4 (section-map.md → Photos). Tweaks 2 (2026-11-27): the locations backdrop BG-01 (IMG-04) is gone.
PHOTOS = {"IMG-01": ("2024/06/Leadership-Training-Courses-in-Belize.png", 84401, 2000, 1167, ""),
          "IMG-02": ("2024/03/Corporate-Courses-in-Belize.png", 83583, 300, 200, ""),
          "IMG-03": ("2024/02/Corporate-Lunch-Time-Lunch-and-Learn-Talks-in-Belize.png", 82458, 300, 200, ""),
          # Tweaks 1 (user, 2026-11-27): the enquiry section is image-led, with template-1 §3's beach and pier (Stage 4 photo)
          "BG-02": ("2024/06/Leadership-Training-Courses-in-Belize.png", 84401, 2000, 1167, "")}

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
 "pin": '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
}
# Duotone set (Tweaks 1, 2026-11-27): one line weight, a 20% tint of the same tone inside, solid accents. Strip, why, enquiry,
# topics and planning icons all come from here, so the page reads as one set.
_D = 'fill="currentColor" stroke="none" opacity=".2"'
_S = 'fill="currentColor" stroke="none"'
LINE.update({
 "office": f'<path {_D} d="M4 21V5.5A1.5 1.5 0 0 1 5.5 4h8A1.5 1.5 0 0 1 15 5.5V21z"/><path d="M4 21V5.5A1.5 1.5 0 0 1 5.5 4h8A1.5 1.5 0 0 1 15 5.5V21M15 9.5h3.5A1.5 1.5 0 0 1 20 11v10M2.5 21h19M7.5 8h1M10.5 8h1M7.5 11.5h1M10.5 11.5h1M8.3 21v-4.5h2.4V21"/>',
 "live": f'<rect {_D} x="3" y="4" width="18" height="12.5" rx="2"/><rect x="3" y="4" width="18" height="12.5" rx="2"/><path d="M12 16.5V20M8 20.5h8"/><path {_S} d="M10.3 7.6v5.3l4.6-2.65z"/>',
 "blend": f'<circle {_D} cx="9" cy="12" r="6.5"/><circle {_D} cx="15" cy="12" r="6.5"/><circle cx="9" cy="12" r="6.5"/><circle cx="15" cy="12" r="6.5"/><path {_S} opacity=".55" d="M12 6.23a6.5 6.5 0 0 1 0 11.54a6.5 6.5 0 0 1 0-11.54z"/>',
 "books": f'<rect {_D} x="5" y="9.5" width="15" height="5" rx="1.2"/><rect x="3" y="15" width="18" height="5" rx="1.2"/><rect x="5" y="9.5" width="15" height="5" rx="1.2"/><rect x="4" y="4" width="14" height="5" rx="1.2"/><path d="M6.5 17.5h4M8.5 12h4M7.5 6.5h3"/>',
 "sliders": f'<path d="M6 4v16M12 4v16M18 4v16"/><circle {_S} cx="6" cy="14.5" r="2.7"/><circle {_S} cx="12" cy="8" r="2.7"/><circle {_S} cx="18" cy="16" r="2.7"/><g fill="var(--hole,#fff)" stroke="none"><circle cx="6" cy="14.5" r="1"/><circle cx="12" cy="8" r="1"/><circle cx="18" cy="16" r="1"/></g>',
 "summit": f'<path {_D} d="M2.5 20l6.5-10 3.8 5.6 2.4-3.3L21.5 20z"/><path d="M2.5 20l6.5-10 3.8 5.6 2.4-3.3L21.5 20zM9 10V3.5"/><path {_S} d="M9 3.5l5 1.8-5 1.9z"/>',
 "chat2": f'<path {_D} d="M5.5 4h9A1.5 1.5 0 0 1 16 5.5v6a1.5 1.5 0 0 1-1.5 1.5H9.5L6 16v-3h-.5A1.5 1.5 0 0 1 4 11.5v-6A1.5 1.5 0 0 1 5.5 4z"/><path d="M5.5 4h9A1.5 1.5 0 0 1 16 5.5v6a1.5 1.5 0 0 1-1.5 1.5H9.5L6 16v-3h-.5A1.5 1.5 0 0 1 4 11.5v-6A1.5 1.5 0 0 1 5.5 4zM18.5 8.5A1.5 1.5 0 0 1 20 10v5.5a1.5 1.5 0 0 1-1.5 1.5H18v3l-3.5-3H11a1.5 1.5 0 0 1-1.5-1.5"/><g {_S}><circle cx="7.6" cy="8.5" r="1"/><circle cx="10" cy="8.5" r="1"/><circle cx="12.4" cy="8.5" r="1"/></g>',
 "pair": f'<path {_D} d="M2.5 20c0-3.3 2-5.5 4.8-5.5s4.8 2.2 4.8 5.5zM11.9 20c0-3.3 2-5.5 4.8-5.5s4.8 2.2 4.8 5.5z"/><circle cx="7.3" cy="8.5" r="2.8"/><circle cx="16.7" cy="8.5" r="2.8"/><path d="M2.5 20c0-3.3 2-5.5 4.8-5.5s4.8 2.2 4.8 5.5M11.9 20c0-3.3 2-5.5 4.8-5.5s4.8 2.2 4.8 5.5M10.4 5.3q1.6-1.5 3.2 0"/>',
 "headset": f'<path d="M4.5 13.5V12a7.5 7.5 0 0 1 15 0v1.5M19 18.5c0 1.7-2 2.7-5 2.7"/><rect {_D} x="3" y="12.5" width="4.5" height="6.5" rx="1.6"/><rect {_D} x="16.5" y="12.5" width="4.5" height="6.5" rx="1.6"/><rect x="3" y="12.5" width="4.5" height="6.5" rx="1.6"/><rect x="16.5" y="12.5" width="4.5" height="6.5" rx="1.6"/><circle {_S} cx="13" cy="21.2" r="1.3"/>',
 "growth": f'<path {_D} d="M3 20v-6l5-4 4 3 7.5-7.5V20z"/><path d="M3 14l5-4 4 3 7.5-7.5M15 5.5h4.5V10M3 20h18"/>',
 "focus": f'<circle {_D} cx="11" cy="13" r="8.5"/><circle cx="11" cy="13" r="8.5"/><circle cx="11" cy="13" r="4.6"/><circle {_S} cx="11" cy="13" r="1.6"/><path d="M11 13l8.5-8.5M16 4.5h3.5V8"/>',
 "heart": f'<path {_D} d="M12 20s-7.5-4.6-7.5-10A4.1 4.1 0 0 1 12 7.6 4.1 4.1 0 0 1 19.5 10c0 5.4-7.5 10-7.5 10z"/><path d="M12 20s-7.5-4.6-7.5-10A4.1 4.1 0 0 1 12 7.6 4.1 4.1 0 0 1 19.5 10c0 5.4-7.5 10-7.5 10zM12 2.8v1.6M6.2 4.3l1 1.1M17.8 4.3l-1 1.1"/>',
 "tiles": f'<rect {_S} x="3.5" y="3.5" width="7" height="7" rx="2"/><rect x="13.5" y="3.5" width="7" height="7" rx="2"/><rect x="3.5" y="13.5" width="7" height="7" rx="2"/><rect {_D} x="13.5" y="13.5" width="7" height="7" rx="2"/><rect x="13.5" y="13.5" width="7" height="7" rx="2"/>',
 "pins": f'<path {_D} d="M7.5 14s-4.5-4.2-4.5-7.5a4.5 4.5 0 0 1 9 0C12 9.8 7.5 14 7.5 14z"/><path d="M7.5 14s-4.5-4.2-4.5-7.5a4.5 4.5 0 0 1 9 0C12 9.8 7.5 14 7.5 14zM16.5 21s-4-3.8-4-6.8a4 4 0 0 1 8 0c0 3-4 6.8-4 6.8z"/><circle {_S} cx="7.5" cy="6.5" r="1.5"/><circle {_S} cx="16.5" cy="14.2" r="1.3"/>',
 "layers": f'<path {_D} d="M12 3.5l9 4.5-9 4.5-9-4.5z"/><path d="M12 3.5l9 4.5-9 4.5-9-4.5zM3 12l9 4.5 9-4.5M3 16l9 4.5 9-4.5"/>',
 "sprout": f'<path {_D} d="M12 13.5c0-4.6-3-7.3-8-7.3 0 4.6 3 7.3 8 7.3zM12 11c0-3.6 2.6-6.2 7.5-6.2 0 3.6-2.6 6.2-7.5 6.2z"/><path d="M12 13.5c0-4.6-3-7.3-8-7.3 0 4.6 3 7.3 8 7.3zM12 11c0-3.6 2.6-6.2 7.5-6.2 0 3.6-2.6 6.2-7.5 6.2zM12 21V11M7.5 21h9"/>',
 "note": f'<path {_D} d="M6 3h8.5L19 7.5V20a1 1 0 0 1-1 1H6a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1z"/><path d="M6 3h8.5L19 7.5V20a1 1 0 0 1-1 1H6a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1zM14 3v5h5M8.5 12.5h7M8.5 16h4.5"/>',
 "clockd": f'<circle {_D} cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>',
 "chatd": f'<path {_D} d="M12 3c5 0 9 3.3 9 7.5S17 18 12 18c-.9 0-1.7-.1-2.5-.3L5 20.5l.8-4C4 15 3 12.9 3 10.5 3 6.3 7 3 12 3z"/><path d="M12 3c5 0 9 3.3 9 7.5S17 18 12 18c-.9 0-1.7-.1-2.5-.3L5 20.5l.8-4C4 15 3 12.9 3 10.5 3 6.3 7 3 12 3z"/><g {_S}><circle cx="8.2" cy="10.5" r="1.1"/><circle cx="12" cy="10.5" r="1.1"/><circle cx="15.8" cy="10.5" r="1.1"/></g>',
 "bulbd": f'<path {_D} d="M12 3a6 6 0 0 1 3.6 10.8c-.7.5-1.1 1.3-1.1 2.1v.6h-5v-.6c0-.8-.4-1.6-1.1-2.1A6 6 0 0 1 12 3z"/><path d="M12 3a6 6 0 0 1 3.6 10.8c-.7.5-1.1 1.3-1.1 2.1v.6h-5v-.6c0-.8-.4-1.6-1.1-2.1A6 6 0 0 1 12 3zM9.5 19.5h5M10.5 22h3"/>',
})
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
 --hf:'Merriweather',Georgia,'Times New Roman',serif;--gut:max(32px,calc((100cqi - 1200px)/2 + 32px));
 container:ct / inline-size;background:var(--cr);font-size:17px;line-height:1.55;overflow-x:clip;-webkit-font-smoothing:antialiased;font-size-adjust:ex-height .53}
html:has(.ct-page){scroll-behavior:smooth}
body:has(.ct-page) .fusion-footer{display:none!important}
body:has(.ct-page) #main{padding:0!important}
.ct-page h1,.ct-page h2,.ct-page h3{letter-spacing:-.008em;font-size-adjust:none}
.ct-page h1,.ct-page h2{font-variation-settings:'opsz' 72}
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
.ct-page .c-b{--tone:var(--b)}.ct-page .c-gr{--tone:var(--gr)}.ct-page .c-pu{--tone:var(--pu)}.ct-page .c-or{--tone:var(--or)}.ct-page .c-t{--tone:var(--t)}
.ct-page .ct-ic{color:var(--tone)}
.ct-page .ct-ic svg{width:100%;height:100%}
/* the tinted icon tile shared by the why, planning, topics and goal cards */
.ct-page .ct-tile{flex:none;display:flex;align-items:center;justify-content:center;border-radius:13px;color:var(--tone);background:linear-gradient(145deg,color-mix(in srgb,var(--tone) 17%,#fff),color-mix(in srgb,var(--tone) 6%,#fff));box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--tone) 16%,transparent);--hole:#fff}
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
.ct-page .ct-btn--o{background:#fff;color:var(--n)!important;border-color:#52B5BD}
.ct-page .ct-btn--o:hover{background:var(--sea)}
.ct-page .ct-btn--line{background:transparent;color:#fff!important;border-color:rgba(255,255,255,.85)}
.ct-page .ct-btn--line:hover{background:rgba(255,255,255,.14)}
/* cards */
.ct-page .ct-card{border:1px solid var(--line);border-radius:12px;padding:0;box-shadow:0 10px 26px -22px rgba(7,40,79,.45)}
.ct-page .ct-hover{transition:transform .35s cubic-bezier(.2,.7,.2,1),box-shadow .35s cubic-bezier(.2,.7,.2,1)}
.ct-page .ct-tick{flex:0 0 24px;width:24px;height:24px;border-radius:50%;background:var(--tk,var(--t2));color:#fff;display:flex;align-items:center;justify-content:center}
.ct-page .ct-tick svg{width:14px;height:14px;stroke-width:2.8}

/* 1 HERO (template-1 §1): cream panel; the photo fills the right side, its left edge cut by the panel's big curve */
.ct-page #ct-hero{padding:0;background:radial-gradient(120% 95% at 0% 0%,#FFFDF7 0%,#FBF6EA 55%,var(--cr) 100%)}
.ct-page .ct-hero{--f:clamp(40px,5.6cqi,68px);--split:max(44%,calc(var(--gut) + var(--f)*9.1 + 6px));position:relative;display:flex;align-items:center;min-height:clamp(440px,38cqi,500px)}
.ct-page .ct-hero__panel{position:relative;z-index:1;width:var(--split);padding:52px 0 34px var(--gut)}
.ct-page .ct-hero h1{font-size:var(--f)!important;line-height:1.06;letter-spacing:-.012em;max-width:9.1em;margin-bottom:20px}
.ct-page .ct-hero h1 span{display:block}
.ct-page .ct-hero__sub{color:var(--n);font-size:clamp(18.5px,1.9cqi,21.5px);line-height:1.45;max-width:540px;margin:0 0 12px}
.ct-page .ct-hero__lead{color:var(--ink);font-size:17px;max-width:500px;margin:0 0 30px}
.ct-page .ct-hero__photo{position:absolute;top:0;right:0;bottom:0;left:var(--split)}
.ct-page .ct-hero__photo .ct-img{position:absolute;inset:0;-webkit-mask-image:radial-gradient(90% 118% at -72% 54%,transparent 99.4%,#000 100%);mask-image:radial-gradient(90% 118% at -72% 54%,transparent 99.4%,#000 100%)}
/* 2 FORMATS STRIP: five facts, each an icon tile + a title line + one short line (all the same height) */
/* the fact strips' palette (Tweaks 5): @@STRIP */
.ct-page #ct-formats{background:var(--sb);padding:0;border-top:1px solid var(--sbd);border-bottom:1px solid var(--sbd)}
.ct-page .ct-strip{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));padding:22px 0}
.ct-page .ct-strip li{display:flex;align-items:center;gap:12px;min-width:0;padding:3px 14px;border-left:1px solid var(--sl)}
.ct-page .ct-strip li:first-child{border-left:0;padding-left:0}
.ct-page .ct-strip li:last-child{padding-right:0}
.ct-page .ct-strip .ct-tile{width:46px;height:46px;background:var(--stb);box-shadow:none;--hole:var(--sb)}
.ct-page .ct-strip .ct-tile svg{width:26px;height:26px}
.ct-page .ct-strip b{display:block;white-space:nowrap;color:var(--st);font-weight:600;font-size:15.5px;line-height:1.3}
.ct-page .ct-strip small{display:block;white-space:nowrap;color:var(--ss);font-size:14px;line-height:1.35}
.ct-page .ct-strip small a{color:var(--sa)!important;font-weight:600}
.ct-page .ct-ctastrip{position:relative;z-index:1;background:var(--sb);border-top:1px solid var(--sbd)}
.ct-page .ct-strip.ct-strip--cta{grid-template-columns:repeat(3,minmax(0,1fr))}
.ct-page .ct-strip--cta li{justify-content:center}
.ct-page .ct-strip--cta li:first-child{padding-left:14px}
.ct-page .ct-strip--cta li:last-child{padding-right:14px}

/* 3 WHY (template-1 §3; Tweaks 2: no board, bubbles or shadows): heading; a row of four flat pastel statements; a row of
   three white promise cards, a solid icon at their left */
.ct-page .ct-examples{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.ct-page .ct-example{margin:0;border-radius:12px;background:var(--bg);border:1px solid var(--bd);padding:20px 20px 22px}
.ct-page .ct-example blockquote{font-size:17px;line-height:1.5;color:var(--n)}
.ct-page .ct-promises{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:16px}
.ct-page .ct-promise{display:grid;grid-template-columns:50px minmax(0,1fr);gap:16px;align-items:start;background:#fff;border:1px solid var(--line);border-radius:12px;padding:22px 22px 22px 20px}
.ct-page .ct-promise .ct-ic{width:50px;height:50px}
.ct-page .ct-promise h3{font-size:18.5px;line-height:1.25;margin:2px 0 5px}
.ct-page .ct-promise p{font-size:16px;line-height:1.5}

/* 4 ENQUIRY: image-led (BG-02: the template's beach and pier at Stage 4) under a deep-teal wash; the text straight on the wash
   (Tweaks 4: no frosted card) beside
   the white form card (the form itself unchanged). Dark and photographic, so it never blends into its pale neighbours. */
.ct-page #ct-enquire{background:linear-gradient(135deg,#02394A 0%,var(--t) 60%,#0A6A78 100%);padding:calc(var(--pad) + 26px) 0;overflow:hidden}
.ct-page .ct-bd--photo img{opacity:1}
.ct-page .ct-bd--photo::after{background:linear-gradient(90deg,rgba(2,50,66,.9) 0%,rgba(3,62,82,.7) 40%,rgba(3,77,100,.3) 72%,rgba(3,77,100,.16) 100%),linear-gradient(0deg,rgba(2,50,66,.35),rgba(2,50,66,0) 45%)}
.ct-page .ct-enq{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1fr);gap:36px;align-items:stretch}
.ct-page .ct-enq__panel{position:relative;align-self:center;max-width:520px;color:#fff}
.ct-page .ct-enq__panel .ct-eyebrow{color:#FFC74D}
.ct-page .ct-enq__panel .ct-h2{color:#fff;font-size:clamp(30px,3.7cqi,42px)!important}
.ct-page .ct-enq__panel .ct-intro{color:rgba(255,255,255,.92);font-size:17.5px}
.ct-page .ct-enq__panel .ct-head{margin-bottom:24px}
.ct-page .ct-enq__list{display:flex;flex-direction:column;border-top:1px solid rgba(255,255,255,.2);border-bottom:1px solid rgba(255,255,255,.2)}
.ct-page .ct-enq__list li{display:flex;gap:16px;align-items:center;padding:16px 0;font-size:18px;font-weight:500;line-height:1.3;color:#fff}
.ct-page .ct-enq__list li+li{border-top:1px solid rgba(255,255,255,.14)}
.ct-page .ct-enq__list i{flex:0 0 46px;width:46px;height:46px;border-radius:50%;background:rgba(255,255,255,.13);color:#FFC74D;display:flex;align-items:center;justify-content:center;--hole:#1f5f6e}
.ct-page .ct-enq__list i svg{width:23px;height:23px}
.ct-page .ct-enq__mail{display:flex;gap:10px;align-items:center;margin:20px 0 0!important;font-size:16px;color:rgba(255,255,255,.88)}
.ct-page .ct-enq__mail svg{flex:none;width:20px;height:20px;color:#FFC74D}
.ct-page .ct-enq__mail a{color:#fff!important;font-weight:600;border-bottom:1px solid rgba(255,255,255,.5);overflow-wrap:anywhere}
.ct-page .ct-formcard{background:#fff;border:1px solid var(--line);border-radius:18px;box-shadow:0 30px 60px -30px rgba(0,20,30,.65);padding:30px 32px}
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

/* 5 APPROACH (Tweaks 2): each card a tinted head (number circle, tag, title) over a white body with the description; heads and
   bodies line up across the three cards (subgrid) */
.ct-page .ct-ways{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.ct-page .ct-way{background:#fff;overflow:hidden;display:grid;grid-template-columns:minmax(0,1fr);align-content:start}
@supports (grid-template-rows:subgrid){.ct-page .ct-way{grid-row:span 2;grid-template-rows:subgrid;row-gap:0}}
.ct-page .ct-way__head{display:grid;grid-template-columns:52px minmax(0,1fr);gap:16px;align-items:center;padding:20px 22px;background:color-mix(in srgb,var(--num) 11%,#fff);border-bottom:1px solid color-mix(in srgb,var(--num) 20%,#fff)}
.ct-page .ct-way__n{width:52px;height:52px;border-radius:50%;background:var(--num);color:#fff;display:flex;align-items:center;justify-content:center;font-family:var(--hf);font-weight:700;font-size:24px;line-height:1}
.ct-page .ct-way__tag{display:block;font-size:13px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--tag);margin:0 0 4px}
.ct-page .ct-way h3{font-size:21px;line-height:1.2}
.ct-page .ct-way p{font-size:17px;line-height:1.55;margin:0;padding:20px 22px 24px}
.ct-page .ct-band{display:flex;align-items:center;gap:14px 20px;flex-wrap:wrap;margin-top:22px;padding:16px 18px 16px 22px;border-radius:12px;background:#fff;border:1px solid var(--line)}
.ct-page .ct-band .ct-ic{flex:0 0 40px;width:40px;height:40px}
.ct-page .ct-band p{flex:1 1 260px;margin:0;font-size:16.5px;line-height:1.4}
.ct-page .ct-band strong{display:block;font-family:var(--hf);font-size:21px;letter-spacing:-.015em;color:var(--n)}

/* 6 FIT (Tweaks 2): the photo card beside one white panel of six elements (2 × 3, hairline dividers, icon tile + title + line,
   every cell the same height and the text aligned on one edge); the photo is as tall as the panel (U13) */
.ct-page .ct-fit{display:grid;grid-template-columns:minmax(0,40fr) minmax(0,60fr);gap:18px;align-items:stretch}
.ct-page .ct-fit__photo{position:relative;min-height:100%;border-radius:16px;overflow:hidden;box-shadow:0 10px 26px -22px rgba(7,40,79,.45)}
.ct-page .ct-fit__photo .ct-img{position:absolute;inset:0}
.ct-page .ct-fitgrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-auto-rows:1fr;background:#fff;border:1px solid var(--line);border-radius:16px;overflow:hidden;box-shadow:0 18px 36px -30px rgba(7,40,79,.5)}
.ct-page .ct-fititem{display:grid;grid-template-columns:48px minmax(0,1fr);gap:16px;align-items:center;padding:24px 24px 24px 22px;border-top:1px solid var(--line)}
.ct-page .ct-fititem:nth-child(-n+2){border-top:0}
.ct-page .ct-fititem:nth-child(even){border-left:1px solid var(--line)}
.ct-page .ct-fititem .ct-tile{width:48px;height:48px}
.ct-page .ct-fititem .ct-tile svg{width:26px;height:26px}
.ct-page .ct-fititem h3{font-size:18.5px;line-height:1.25;margin:2px 0 5px}
.ct-page .ct-fititem p{font-size:16px;line-height:1.5}

/* 7 JOURNEY (Tweaks 2): four white step cards; a big numeral in the step's tone and an icon tile on top, title and line
   below (aligned across the cards: subgrid); a chevron in each gap leads to the next step */
.ct-page .ct-steps{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:26px}
.ct-page .ct-step{position:relative;background:#fff;border:1px solid var(--line);border-radius:14px;padding:22px 22px 24px;display:grid;grid-template-columns:minmax(0,1fr);align-content:start;box-shadow:0 14px 30px -26px rgba(7,40,79,.5)}
@supports (grid-template-rows:subgrid){.ct-page .ct-step{grid-row:span 3;grid-template-rows:subgrid;row-gap:0}}
.ct-page .ct-step__top{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:16px;padding-bottom:14px;border-bottom:2px solid color-mix(in srgb,var(--tone) 30%,#fff)}
.ct-page .ct-step__n{font-family:var(--hf);font-weight:700;font-size:40px;line-height:1;letter-spacing:-.02em;color:var(--tone);font-variation-settings:'opsz' 72;font-size-adjust:none}
.ct-page .ct-step .ct-tile{width:46px;height:46px}
.ct-page .ct-step .ct-tile svg{width:25px;height:25px}
.ct-page .ct-step h3{font-size:19px;line-height:1.25;margin-bottom:6px}
.ct-page .ct-step p{font-size:16px;line-height:1.5}
.ct-page .ct-step:not(:last-child)::after{content:"";position:absolute;top:50%;right:-19px;width:10px;height:10px;border-top:2.5px solid var(--n);border-right:2.5px solid var(--n);transform:translateY(-50%) rotate(45deg);opacity:.4}

/* 8 TOPICS (Tweaks 2): 4 × 2 cards, each a tinted art area filled by the topic's icon (no pattern or scenery: checklist 8),
   then the title, a short line and a round arrow button (Tweaks 3); See all in the same style (U25). The plan button sits in a card band below (no goals list) */
.ct-page .ct-topicgrid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px}
.ct-page .ct-topic{display:flex;flex-direction:column;background:#fff;border-radius:14px;overflow:hidden;color:var(--n)!important}
.ct-page .ct-topic__art{flex:none;display:flex;align-items:center;justify-content:center;height:124px;color:var(--tone);background:color-mix(in srgb,var(--tone) 13%,#fff);border-bottom:1px solid color-mix(in srgb,var(--tone) 18%,#fff);--hole:color-mix(in srgb,var(--tone) 13%,#fff)}
.ct-page .ct-topic__art svg{width:64px;height:64px;stroke-width:1.5;transition:transform .35s cubic-bezier(.2,.7,.2,1)}
.ct-page .ct-topic:hover .ct-topic__art svg{transform:scale(1.08)}
.ct-page .ct-topic__body{flex:1;display:grid;grid-template-columns:minmax(0,1fr) 38px;gap:4px 12px;align-items:center;padding:16px 16px 18px 18px}
.ct-page .ct-topic h3{font-size:18px;line-height:1.25}
.ct-page .ct-topic__sub{grid-column:1;font-size:15px;line-height:1.4;color:var(--mut)}
.ct-page .ct-topic__go{grid-column:2;grid-row:1/3;width:38px;height:38px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:color-mix(in srgb,var(--tone) 13%,#fff);color:var(--tone);transition:background .3s,color .3s}
.ct-page .ct-topic__go svg{width:17px;height:17px;transition:transform .3s}
.ct-page .ct-topic:hover .ct-topic__go{background:var(--tone);color:#fff}
.ct-page .ct-topic:hover .ct-topic__go svg{transform:translateX(2px)}

/* 9 LOCATIONS (Tweaks 2: no backdrop photo; Tweaks 4: a bigger map, a smaller side card; Tweaks 5: heading back on top, the
   options card and, under it, the count + districts card left; the map card right) */
.ct-page #ct-locations{background:var(--sea)}
.ct-page .ct-loc{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.3fr);gap:24px;align-items:stretch}
.ct-page .ct-loc__side{display:flex;flex-direction:column;justify-content:space-between;gap:16px}
.ct-page .ct-mapcard{display:flex;flex-direction:column;background:#fff;border:1px solid #D2E6E8;border-radius:18px;overflow:hidden;box-shadow:0 22px 44px -36px rgba(7,40,79,.6)}
.ct-page .ct-map{flex:1;display:flex;align-items:center;justify-content:center;padding:26px 28px 14px}
.ct-page .ct-map .kti-map{width:100%;max-width:560px}
.ct-page .ct-mapfoot{padding:18px 20px 10px;background:#fff;border:1px solid #D2E6E8;border-radius:16px;box-shadow:0 18px 36px -30px rgba(7,40,79,.55)}
.ct-page .ct-loc__count{display:flex;align-items:center;gap:26px;margin:0 0 10px!important}
.ct-page .ct-loc__count span{display:flex;align-items:baseline;gap:8px;font-size:15px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--mut)}
.ct-page .ct-loc__count b{font-family:var(--hf);font-size:32px;font-weight:700;line-height:1;letter-spacing:0;color:var(--c2);font-size-adjust:none}
.ct-page .ct-loc__count span+span{padding-left:26px;border-left:1px solid #CFE0E1}
.ct-page .ct-loclist{display:grid;grid-template-columns:minmax(0,1fr)}
.ct-page .ct-loclist li{display:flex;justify-content:space-between;align-items:baseline;gap:16px;padding:8px 0;border-top:1px solid #DCEBEC;font-size:15.5px;line-height:1.35}
.ct-page .ct-loclist b{flex:none;display:flex;align-items:center;gap:9px;font-weight:600;color:var(--n)}
.ct-page .ct-loclist b::before{content:"";width:8px;height:8px;border-radius:50%;background:var(--c)}
.ct-page .ct-loclist span{text-align:right;color:var(--mut)}
.ct-page .ct-plans{display:grid;grid-template-columns:minmax(0,1fr);background:#fff;border:1px solid #D2E6E8;border-radius:16px;padding:2px 20px;box-shadow:0 18px 36px -30px rgba(7,40,79,.55)}
.ct-page .ct-plan{display:grid;grid-template-columns:40px minmax(0,1fr);gap:14px;align-items:center;padding:13px 0}
.ct-page .ct-plan+.ct-plan{border-top:1px solid var(--line)}
.ct-page .ct-plan .ct-tile{width:40px;height:40px;border-radius:11px}
.ct-page .ct-plan .ct-tile svg{width:22px;height:22px}
.ct-page .ct-plan h3{font-size:16.5px;line-height:1.25;margin:0 0 2px}
.ct-page .ct-plan p{font-size:15px;line-height:1.4}

/* 10 REVIEWS: warm sand band; a coloured quote badge on each card, logo plate + name rows shared by the cards (subgrid) */
.ct-page #ct-testimonials{background:linear-gradient(180deg,#FCF3E1 0%,#FBF8F1 100%)}
.ct-page .ct-testhead{display:flex;align-items:flex-end;justify-content:space-between;gap:14px 40px;flex-wrap:wrap;margin-bottom:48px}
.ct-page .ct-testhead .ct-head{margin-bottom:0;max-width:700px}
.ct-page .ct-testlink{display:inline-flex;align-items:center;gap:8px;flex:none;font-weight:600;font-size:16px;line-height:1.3;color:var(--t)!important;border-bottom:1.5px solid currentColor;padding-bottom:2px}
.ct-page .ct-testlink svg{width:16px;height:16px}
.ct-page .ct-tests{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:40px 20px}
.ct-page .ct-test{position:relative;margin:0;background:#fff;border:1px solid #EEE4CF;border-radius:18px;padding:40px 26px 22px;display:grid;grid-template-columns:minmax(0,1fr);row-gap:20px;align-content:start;box-shadow:0 24px 44px -34px rgba(7,40,79,.55)}
@supports (grid-template-rows:subgrid){.ct-page .ct-test{grid-row:span 2;grid-template-rows:subgrid}}
.ct-page .ct-test__mark{position:absolute;top:-23px;left:24px;width:46px;height:46px;border-radius:50%;background:var(--tone);color:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 6px #FCF4E3}
.ct-page .ct-test__mark svg{width:21px;height:21px}
.ct-page .ct-test blockquote{font-family:var(--hf);font-weight:400;font-size:19.5px;line-height:1.5;color:var(--n)}
.ct-page .ct-test cite{display:grid;grid-template-columns:128px minmax(0,1fr);gap:14px;align-items:center;padding-top:18px;border-top:1px solid #EFE8DA;font-size:15.5px;font-weight:600;line-height:1.35;color:var(--n)}
.ct-page .ct-test__logo{height:58px;border-radius:10px;border:1px solid #E6ECEB;background:#fff;display:flex;align-items:center;justify-content:center;padding:8px 10px}
.ct-page .ct-test__logo img{max-width:100%;max-height:40px;width:auto;height:auto;object-fit:contain}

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

/* 12 CTA: deep-teal band, IMG-03 fading in from the right; the benefits stay within the buttons' width; the hero's fact strip
   right under the buttons (Tweaks 2) */
.ct-page #ct-cta{padding:0;overflow:hidden;background:var(--t)}
.ct-page .ct-cta__main{position:relative}
.ct-page .ct-cta__main::after{content:"";position:absolute;inset:0;pointer-events:none;background:linear-gradient(90deg,var(--t) 0%,var(--t) 44%,rgba(3,77,100,.975) 50%,rgba(3,77,100,.92) 56%,rgba(3,77,100,.84) 62%,rgba(3,77,100,.72) 69%,rgba(3,77,100,.55) 77%,rgba(3,77,100,.34) 86%,rgba(3,77,100,.12) 100%)}
/* the photo fades out by its own mask: an overlay alone left its hard left edge showing (Tweaks 9) */
.ct-page .ct-cta__bg{position:absolute;top:0;bottom:0;right:0;width:52%;-webkit-mask-image:linear-gradient(90deg,transparent 0%,rgba(0,0,0,.03) 6%,rgba(0,0,0,.1) 13%,rgba(0,0,0,.22) 21%,rgba(0,0,0,.38) 29%,rgba(0,0,0,.56) 37%,rgba(0,0,0,.73) 45%,rgba(0,0,0,.87) 53%,rgba(0,0,0,.96) 61%,#000 70%);mask-image:linear-gradient(90deg,transparent 0%,rgba(0,0,0,.03) 6%,rgba(0,0,0,.1) 13%,rgba(0,0,0,.22) 21%,rgba(0,0,0,.38) 29%,rgba(0,0,0,.56) 37%,rgba(0,0,0,.73) 45%,rgba(0,0,0,.87) 53%,rgba(0,0,0,.96) 61%,#000 70%)}
.ct-page .ct-cta__bg .ct-img{height:100%;border-radius:0}
.ct-page .ct-cta{position:relative;z-index:1;padding:66px 32px 40px var(--gut);max-width:calc(var(--gut) + 700px)}
.ct-page .ct-cta .ct-eyebrow{color:#FFC74D}
.ct-page .ct-cta .ct-h2{color:#fff;font-size:clamp(31px,4.2cqi,48px)!important;margin-bottom:14px}
.ct-page .ct-cta__lead{color:rgba(255,255,255,.94);font-size:18.5px;max-width:560px;margin:0 0 24px}
.ct-page .ct-cta__act{display:grid;width:max-content;max-width:100%;gap:26px}
.ct-page .ct-cta__ben{width:0;min-width:100%;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:11px 18px}
.ct-page .ct-cta__ben li{display:flex;gap:10px;align-items:center;font-weight:500;font-size:16px;line-height:1.3;color:#fff}
.ct-page .ct-cta__ben .ct-tick{--tk:#fff;color:var(--t)}

/* ---------- container breakpoints (side header: the page column is narrower than the window) ---------- */
@container ct (max-width:1150px){
 .ct-page .ct-btn{font-size:16px;padding:2px 18px 0}
 .ct-page .ct-fit{grid-template-columns:minmax(0,1fr) minmax(0,1.6fr)}
}
@container ct (max-width:1060px){
 .ct-page .ct-strip{grid-template-columns:repeat(6,minmax(0,1fr));row-gap:16px}
 .ct-page .ct-strip li{grid-column:span 2}
 .ct-page .ct-strip li:nth-child(n+4){grid-column:span 3}
 .ct-page .ct-strip li:nth-child(4){border-left:0;padding-left:0}
 .ct-page .ct-strip li:nth-child(3){padding-right:0}
 .ct-page .ct-strip.ct-strip--cta{grid-template-columns:repeat(3,minmax(0,1fr))}
 .ct-page .ct-strip.ct-strip--cta li{grid-column:auto}
 .ct-page .ct-examples{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ct-page .ct-steps{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:22px}
 .ct-page .ct-step{grid-row:auto;grid-template-rows:auto}
 .ct-page .ct-step:not(:last-child)::after{display:none}
}
@container ct (max-width:960px){
 .ct-page .ct-hero{display:block;min-height:0}
 .ct-page .ct-hero__panel{width:auto;padding:44px 32px 32px}
 .ct-page .ct-hero__photo{position:relative;left:auto;aspect-ratio:16/9}
 .ct-page .ct-hero__photo .ct-img{-webkit-mask-image:radial-gradient(75% 55% at 50% -28%,transparent 99.4%,#000 100%);mask-image:radial-gradient(75% 55% at 50% -28%,transparent 99.4%,#000 100%)}
 .ct-page .ct-faq summary{min-height:74px}
 .ct-page .ct-loc,.ct-page .ct-promises{grid-template-columns:minmax(0,1fr)}
 .ct-page .ct-loc{gap:20px}
 .ct-page .ct-promise{grid-template-columns:50px minmax(0,1fr);gap:16px}
 .ct-page .ct-enq,.ct-page .ct-ways,.ct-page .ct-tests{grid-template-columns:minmax(0,1fr)}
 .ct-page .ct-way,.ct-page .ct-test{grid-row:auto;grid-template-rows:auto}
 .ct-page .ct-fit{grid-template-columns:minmax(0,1fr)}
 .ct-page .ct-fit__photo{min-height:0;aspect-ratio:16/9}
 .ct-page .ct-topicgrid{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ct-page .ct-cta__bg{width:100%;opacity:.35;-webkit-mask-image:none;mask-image:none}
 .ct-page .ct-cta__main::after{background:linear-gradient(90deg,var(--t) 0%,rgba(3,77,100,.92) 60%,rgba(3,77,100,.75) 100%)}
 .ct-page .ct-cta{padding:56px 32px 36px;max-width:760px}
}
@container ct (max-width:719px){
 .ct-page .ct-faqs{grid-template-columns:minmax(0,1fr)}
}
@container ct (max-width:640px){
 .ct-page{--pad:40px}
 .ct-page .ct-section{--pad:40px}
 .ct-page .ct-wrap{padding:0 18px}
 .ct-page .ct-intro{font-size:17px}
 .ct-page .ct-hero__panel{padding:36px 18px 28px}
 .ct-page .ct-btns{flex-direction:column;align-items:stretch}
 .ct-page .ct-btn{white-space:normal;text-align:center}
 .ct-page .ct-strip{grid-template-columns:minmax(0,1fr);padding:8px 0;row-gap:0}
 .ct-page .ct-strip li,.ct-page .ct-strip li:nth-child(n+4){grid-column:auto;border-left:0;border-top:1px solid var(--sl);padding:11px 0}
 .ct-page .ct-strip li:first-child{border-top:0}
 .ct-page .ct-examples,.ct-page .ct-fitgrid,.ct-page .ct-steps,.ct-page .ct-loclist{grid-template-columns:minmax(0,1fr)}
 .ct-page .ct-strip.ct-strip--cta{grid-template-columns:minmax(0,1fr)}
 .ct-page .ct-strip--cta li{justify-content:flex-start}
 .ct-page .ct-strip--cta li:first-child,.ct-page .ct-strip--cta li:last-child{padding-left:0;padding-right:0}
 .ct-page .ct-promise{padding:18px 16px}
 .ct-page .ct-fitgrid{grid-auto-rows:auto}
 .ct-page .ct-fititem{padding:18px 16px}
 .ct-page .ct-fititem:nth-child(2){border-top:1px solid var(--line)}
 .ct-page .ct-fititem:nth-child(even){border-left:0}
 .ct-page .ct-topicgrid{gap:12px}
 .ct-page .ct-topic__art{height:96px}
 .ct-page .ct-topic__art svg{width:52px;height:52px}
 .ct-page .ct-topic__body{padding:13px 12px 14px 14px;grid-template-columns:minmax(0,1fr) 32px;column-gap:8px}
 .ct-page .ct-topic__go{width:32px;height:32px}
 .ct-page .ct-topic h3{font-size:16.5px}
 .ct-page .ct-topic__sub{font-size:14px}
 .ct-page .ct-plans{padding:2px 18px}
 .ct-page .ct-map{padding:16px 14px 6px}
 .ct-page .ct-mapfoot{padding:14px 16px 8px}
 .ct-page .ct-formcard{padding:22px 18px;border-radius:12px}
 .ct-page .ct-way__head{padding:18px 18px;grid-template-columns:46px minmax(0,1fr);gap:14px}
 .ct-page .ct-way__n{width:46px;height:46px;font-size:21px}
 .ct-page .ct-way p{padding:16px 18px 20px}
 .ct-page .ct-band .ct-btn{flex:1 1 100%}
 .ct-page .ct-test{padding:36px 20px 20px}
 .ct-page .ct-test blockquote{font-size:18px}
 .ct-page .ct-faq summary{min-height:76px;padding:12px 16px 10px;font-size:16.5px}
 .ct-page .ct-faq__a{padding:0 16px 16px}
 .ct-page .ct-cta{padding:48px 18px 32px}
 .ct-page .ct-cta__act{width:auto}
}
@container ct (max-width:400px){
 .ct-page .ct-test cite{grid-template-columns:minmax(0,1fr)}
 .ct-page .ct-test__logo{justify-self:start;width:140px}
 .ct-page .ct-hero h1{font-size:36px!important}
 .ct-page .ct-cta__ben{grid-template-columns:minmax(0,1fr)}
 .ct-page .ct-topicgrid{grid-template-columns:minmax(0,1fr)}
 .ct-page .ct-topic{flex-direction:row}
 .ct-page .ct-topic__art{width:84px;height:auto;min-height:76px;border-bottom:0;border-right:1px solid color-mix(in srgb,var(--tone) 18%,#fff)}
 .ct-page .ct-topic__art svg{width:42px;height:42px}
 .ct-page .ct-topic__body{padding:12px 14px 12px 16px}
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
def bd(slot, cls=""):
    """A photo behind a section's content (U24): never read out, hidden and not downloaded on phones."""
    src, mid, w, h, _ = PHOTOS[slot]
    return (f'<figure class="ct-bd{" " + cls if cls else ""}" data-img="{slot}" aria-hidden="true"><picture><source media="(max-width:767px)" srcset="{kb.GIF}">'
            f'<img src="{UP}{src}" alt="" data-standin="{mid}" width="{w}" height="{h}" loading="lazy" decoding="async"></picture></figure>')
def ask(cls="ct-btn--c"): return f'<a class="ct-btn {cls}" href="#ct-enquire">Get a Custom Proposal {I("arrow")}</a>'
def browse(cls): return ext(COURSES, f'Browse Corporate Courses {I("arrow")}', f"ct-btn {cls}")
def tl(i): return f'<span class="ct-tile">{I(i)}</span>'

# ---------------------------------------------------------------- 1 HERO (no eyebrow, U23; no handwritten line: not in the template, Tweaks 1)
sec("hero", f'''<div class="ct-hero"><div class="ct-hero__panel">
<h1>Customized Corporate Training <span>in {COUNTRY}</span></h1>
<p class="ct-hero__sub">Practical, relevant training that helps your team grow, perform and make a bigger impact.</p>
<p class="ct-hero__lead">Knowles helps organizations run existing courses, customize proven programs or build bespoke learning.</p>
<div class="ct-btns">{ask()}{browse("ct-btn--o")}</div>
</div><div class="ct-hero__photo">{photo("IMG-01", hero=True, pos="60% 40%")}</div></div>''')

# ---------------------------------------------------------------- 2 FORMATS STRIP (two short lines each, so every fact is the same height)
strip = [("office", "c", "In-house training", "at your workplace"), ("live", "t2", "Live online", f"anywhere in {COUNTRY}"),
         ("blend", "g", "Blended learning", "in person + online"), ("books", "n", "1,500+ courses", "to run or customize"),
         ("sliders", "t", "Tailored", "to your team and goals")]
sec("formats", wrap('<ul class="ct-strip" aria-label="Training formats">' + "".join(
    f'<li class="c-{c}">{tl(i)}<span><b>{t}</b><small>{d}</small></span></li>' for i, c, t, d in strip) + "</ul>"))

# ---------------------------------------------------------------- 3 WHY (example statements, not testimonials: no names or companies)
quotes = [("#E6F1FB", "#CFE2F4", "Our new supervisors were promoted for their technical skills, not for leading people."),
          ("#FDF3DA", "#F2DFAE", "Our front-line staff need more confidence with difficult customers."),
          ("#DFF3F1", "#BDE3DE", "Our teams in different districts don’t communicate well with each other."),
          ("#FDE8E3", "#F5CDC3", "We want training our people can use at work the next day.")]
promises = [("doc", "c", "No training brief needed", "Just tell us what you’re looking for in a few lines. We’ll take it from there."),
            ("clockf", "b", "We reply within one working day", "Your enquiry goes straight to our training consultants."),
            ("chat", "t2", "Ask before you commit", "Discuss with our team, get your questions answered, and explore options. No obligation.")]
# Tweaks 2 (2026-11-27): the template's layout again: four flat pastel statements in a row, three white promise cards below
sec("why", wrap(
    head("Why customized training", "Start with what you see at work",
         "Tell us what’s getting in the way and we’ll help you find the right training or a program design that fits your team, your goals and your budget. You don’t need to diagnose the training need yourself.")
    + '<div class="ct-examples">' + "".join(f'<figure class="ct-example" style="--bg:{bg};--bd:{bd_}"><blockquote>“{q}”</blockquote></figure>' for bg, bd_, q in quotes) + "</div>"
    + '<ul class="ct-promises">' + "".join(f'<li class="ct-promise c-{c}"><span class="ct-ic">{I(i)}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for i, c, t, d in promises) + "</ul>"))

# ---------------------------------------------------------------- 4 ENQUIRY (image-led, Tweaks 1: BG-02 under a teal wash; the glass panel's copy from the mock-up; form unchanged)
MAIL = '<a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a>'
needs = [("bulbd", "Ideas for your team"), ("tiles", "Program options"), ("focus", "A custom recommendation")]
sec("enquire", bd("BG-02", "ct-bd--photo") + wrap(f'''<div class="ct-enq"><div class="ct-enq__panel">
{head("Enquire", "What would you like your team to achieve?", "Share a few details and we’ll get back to you with ideas, options or a custom recommendation, with no obligation.")}
<ul class="ct-enq__list">{"".join(f'<li><i>{I(i)}</i><span>{t}</span></li>' for i, t in needs)}</ul>
<p class="ct-enq__mail">{I("mail")}<span>Prefer email? {MAIL}</span></p>
</div>
<div class="ct-formcard"><div class="ct-formhead"><p class="ct-formlabel">Enquiry form</p><h3>Tell us your training requirements.</h3><p>We reply within one working day.</p></div>
<div class="ct-form">[forminator_form id="{FORM_ID}"]</div>
<p class="ct-formnote">{I("lock")}<span>We use your details only to respond to this enquiry. See our {ext(SITE + "/privacy-policy/", "privacy policy")}.</span></p></div></div>'''))

# ---------------------------------------------------------------- 5 APPROACH
ways = [("1", "var(--n)", "var(--t)", "Ready to use", "Run an existing course", "Choose from 1,500+ proven courses, ready to deliver."),
        ("2", "var(--g)", "var(--g2)", "Blend and adapt", "Customize a course", "Tailor the content to your sector, team and objectives."),
        ("3", "var(--c3)", "var(--c2)", "Fully customized", "Develop a bespoke program", "Work with our team to design a learning solution from scratch.")]
sec("approach", wrap(
    head("Program options", "Three ways to build the right program", "Start from what fits: a proven course, a tailored version or a program built from scratch.")
    + '<div class="ct-ways">' + "".join(
        f'<div class="ct-way ct-card ct-hover" style="--num:{num};--tag:{tag};--tone:{num}"><div class="ct-way__head"><span class="ct-way__n">{n}</span>'
        f'<div><span class="ct-way__tag">{tg}</span><h3>{t}</h3></div></div><p>{d}</p></div>'
        for n, num, tag, tg, t, d in ways) + "</div>"
    + f'<div class="ct-band c-t2"><span class="ct-ic">{I("chat")}</span><p><strong>Not sure which fits?</strong>Tell us the goal and we will recommend one.</p>{ask()}</div>'), "ct-sea")

# ---------------------------------------------------------------- 6 FIT
fit = [("target", "c", "Objectives and content", "Focus on the outcomes that matter to you."),
       ("office", "b", "Examples and industry context", f"Use real-world examples from your sector and the {COUNTRY} market."),
       ("bulbd", "gr", "Activities and scenarios", "Include practical exercises and case studies."),
       ("layers", "g", "Roles and experience levels", "Adapt for different roles and seniority levels."),
       ("clockd", "pu", "Duration and format", "Choose the right length and delivery mode."),
       ("route", "or", "Sequence and pathways", "Build a journey across multiple topics.")]
sec("fit", wrap(head("Who it’s for", "What we can fit to your team", f"Every program is designed and delivered with {COUNTRY} in mind.")
    + f'<div class="ct-fit"><div class="ct-fit__photo">{photo("IMG-02", pos="50% 35%")}</div><div class="ct-fitgrid">'
    + "".join(f'<div class="ct-fititem c-{c}">{tl(i)}<div><h3>{t}</h3><p>{d}</p></div></div>' for i, c, t, d in fit)
    + "</div></div>"))

# ---------------------------------------------------------------- 7 JOURNEY
steps = [("t2", "chatd", "Tell us your priorities", "Talk to us about your goals, team and context."),
         ("g", "focus", "We clarify the requirement", "We ask about anything that would shape the program."),
         ("c", "bulbd", "We recommend an approach", "We suggest the best approach and options."),
         ("n", "note", "You review the proposal", "Content, format, timeline and investment, before anything is agreed.")]
sec("journey", wrap(
    head("How it works", "A clear next step at every stage", "From the first conversation to the proposal, we keep the process simple and supportive.")
    + '<ol class="ct-steps">' + "".join(f'<li class="ct-step c-{c}"><div class="ct-step__top"><span class="ct-step__n">{k + 1:02d}</span>{tl(i)}</div><h3>{t}</h3><p>{d}</p></li>' for k, (c, i, t, d) in enumerate(steps)) + "</ol>"), "ct-sea")

# ---------------------------------------------------------------- 8 TOPICS (pages and hub tabs with content, section-map.md §8; never the empty category pages)
HUB = lambda tab: COURSES + S.tab(tab)
# Tweaks 3 (2026-11-27): a short line under each title (what the topic covers); a round arrow button, no "Explore" label
topics = [("summit", "c", "Leadership", "Lead people, decisions and change", SITE + "/leadership-training-courses-in-belize/"),
          ("chat2", "t2", "Communication", "Speak, write and present clearly", HUB("Communication Skills")),
          ("pair", "g", "Interpersonal Communication", "Build trust in working relationships", SITE + "/interpersonal-communication-skills-training-courses-workshops-in-belize/"),
          ("headset", "n", "Customer Service", "Listen, serve and resolve issues", HUB("Customer Service")),
          ("growth", "c", "Sales &amp; Business Development", "Win clients and grow accounts", HUB("Sales")),
          ("focus", "t2", "Personal Effectiveness", "Time, focus and personal impact", HUB("Personal Development")),
          ("heart", "g", "Soft Skills", "Everyday skills for work and career", HUB("Career Skills"))]          # no Soft Skills tab on the hub: Career Skills (Q2, approved)
def tile(i, c, t, sub, u):
    return (f'<a class="ct-topic ct-card ct-hover c-{c}" href="{u}" target="_blank" rel="noopener"><span class="ct-topic__art">{I(i)}</span>'
            f'<span class="ct-topic__body"><h3>{t}</h3><span class="ct-topic__sub">{sub}</span><span class="ct-topic__go" aria-hidden="true">{I("arrow")}</span></span></a>')
# Tweaks 2 (2026-11-27): no goals checklist; the plan button in a card band (as the approach section's)
sec("topics", wrap(
    head("Training topics", "What does your team need to strengthen?", f"Pick a starting point. Every topic can be tailored to your team in {COUNTRY}.")
    + '<div class="ct-topicgrid">' + "".join(tile(*t) for t in topics) + tile("tiles", "t", "See all courses", "1,500+ courses on our course hub", COURSES) + "</div>"
    + f'<div class="ct-band c-c"><span class="ct-ic">{I("note")}</span><p><strong>One plan for several goals</strong>Tell us which goals matter most and we’ll map the right topics to them.</p>'
    + f'<a class="ct-btn ct-btn--c" href="#ct-enquire">Request a Customized Training Plan {I("arrow")}</a></div>'))

# ---------------------------------------------------------------- 9 LOCATIONS (the country's one map: ../map/map-config.json → page, 9 cities in 5 districts)
M = kb.country_map(os.path.join(HERE, ".."))
plans = [("pins", "c", f"Multi-site delivery across {COUNTRY}", "One program, delivered at your offices in different towns."),
         ("layers", "t2", "Multiple cohorts and phased rollouts", "Several groups across training dates, or a rollout in phases."),
         ("sprout", "g", "Pilot sessions", "Start with one session before committing to the full program."),
         ("blend", "n", "In-person, virtual or blended", "Choose the mix that suits each team and location.")]
# Tweaks 2 (2026-11-27): no backdrop photo. Tweaks 4: a bigger map, a compact options card. Tweaks 5: heading on top, options left, map right
sec("locations", wrap(
    head(f"Across {COUNTRY}", "Planning for several teams or sites?", f"We can design a multi-site rollout across {COUNTRY}. Whether your teams are in Belize City, San Pedro, Belmopan, Dangriga or Punta Gorda, we’ll tailor the program to your structure, schedule and goals.")
    + f'''<div class="ct-loc"><div class="ct-loc__side"><ul class="ct-plans">{"".join(f'<li class="ct-plan c-{c}">{tl(i)}<div><h3>{t}</h3><p>{d}</p></div></li>' for i, c, t, d in plans)}</ul>
<div class="ct-mapfoot"><p class="ct-loc__count"><span><b>{len(M.cities)}</b>locations</span><span><b>{len(M.regions)}</b>districts</span></p><ul class="ct-loclist">{"".join(f'<li><b>{r}</b><span>{", ".join(c)}</span></li>' for r, c in M.regions)}</ul></div></div>
<div class="ct-mapcard"><div class="ct-map">{M.svg()}</div></div>
</div>'''))

# ---------------------------------------------------------------- 10 REVIEWS (word for word from this site's reviews page 72688; Tweaks 1, 2026-11-27: three of similar
# length. Records: Customer Service Skills Course, February 11, 2021 · Resilience in Business Course, December 11, 2020 · Mentoring
# Course, March 18, 2021. Cards show logo, quote and name only: shared/rules/content-rules.md → Testimonial card format)
tests = [("c", "Yes, it is a very good course to understand how to handle customers and hope to have good service skills",
          "Alexandra Hospital", "2023/05/Alexandra-Hospital-200x75-1.png", 200, 75),
         ("t2", "It’s a great session with Karan, really appreciate the well-planned training materials and his facilitating skills",
          "Global PSA Singapore", "2023/05/Global-PSA-Singapore.png", 168, 81),
         ("g", "Sharing of the experience as a mentor and mentee and being able to discuss how I could design the mentoring programme.",
          "Eu Yan Sang", "2023/05/Eu-Yan-Sang2-200x32-1.png", 200, 32)]
sec("testimonials", wrap(
    '<div class="ct-testhead">' + head("Client reviews", "What clients say", "Feedback from organizations we have trained, published word for word on our reviews page.")
    + ext(REVIEWS, f'Read more client reviews {I("arrow")}', "ct-testlink") + "</div>"
    + '<div class="ct-tests">' + "".join(
        f'<figure class="ct-test ct-hover c-{c}"><span class="ct-test__mark">{I("quote")}</span><blockquote>{q}</blockquote>'
        f'<cite><span class="ct-test__logo"><img src="{UP}{logo}" alt="{org} logo" width="{w}" height="{h}" loading="lazy" decoding="async"></span><span>{org}</span></cite></figure>'
        for c, q, org, logo, w, h in tests) + "</div>"))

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

# ---------------------------------------------------------------- 12 CLOSING CTA (buttons = the hero's; no handwritten line). Tweaks 1: the benefits shortened to stay
# within the two buttons' width (user: "shorten it or remove items if needed"); a quiet strip at the foot (published facts only)
bens = ["Tailored to your goals", "Practical learning", f"Support across {COUNTRY}", "Results that matter"]
# Tweaks 2 (2026-11-27): the strip looks like the hero's fact strip; Tweaks 3: it is the section's full-width foot band, right under the buttons
facts = [("clockd", "c", "Quick reply", "within 1 working day"), ("mail", "t2", "Email us", MAIL), ("pins", "g", f"Across {COUNTRY}", "in-house + live online")]
sec("cta", f'''<div class="ct-cta__main"><div class="ct-cta__bg">{photo("IMG-03", pos="center")}</div><div class="ct-cta">
<p class="ct-eyebrow">Next step</p><h2 class="ct-h2">Let us help you take your next step</h2>
<p class="ct-cta__lead">Talk to our team about your goals. We’re ready to design a training solution that makes a real difference in {COUNTRY}.</p>
<div class="ct-cta__act"><ul class="ct-cta__ben">{"".join(f'<li><span class="ct-tick">{I("check")}</span><span>{b}</span></li>' for b in bens)}</ul>
<div class="ct-btns">{ask()}{browse("ct-btn--line")}</div></div></div></div>
<div class="ct-ctastrip">{wrap('<ul class="ct-strip ct-strip--cta" aria-label="How to reach us">' + "".join(f'<li class="c-{c}">{tl(i)}<span><b>{t}</b><small>{d}</small></span></li>' for i, c, t, d in facts) + "</ul>")}</div>''')

# ---------------------------------------------------------------- GLOBAL FOOTER (shared/rules/footer.md): category links = pages or hub tabs with content
CATS = [("Leadership Training", SITE + "/leadership-training-courses-in-belize/"),
        ("Communication Skills", SITE + "/interpersonal-communication-skills-training-courses-workshops-in-belize/"),
        ("Customer Service", HUB("Customer Service")), ("Soft Skills", HUB("Career Skills")),
        ("Problem Solving", HUB("Problem Solving & Decision Making")), ("Teamwork and Collaboration", HUB("Teamwork and Collaboration")),
        ("Personal Development", HUB("Personal Development")), ("Conflict Resolution", HUB("Conflict Resolution and Mediation"))]
# Tweaks 6 (user, 2026-11-27): "Customized Training" in Quick Links even while this page is a draft (its slug, DOMAIN.md;
# a 404 for visitors until it is published, as on the Belize course page)
H.append(ks.site_footer(X, S, CATS, spelling="US", customized=SITE + "/" + S.field("page slug", "product").strip("` ") + "/"))

# U21: handwritten lines 2–3 sections apart (none on this page since Tweaks 1)
_at = [i for i, x in enumerate(H) if "ct-hand" in x]
assert all(b - a in (3, 4) for a, b in zip(_at, _at[1:])), f"U21: handwritten lines at sections {_at}"

# The fact strips' palette (Tweaks 5): hero strip and CTA strip, each sb band · sbd edge · sl dividers · stb icon tile · st title ·
# ss small line · sa link; `light` = icon tones brightened for a dark band
_DARK = dict(sl="rgba(255,255,255,.16)", stb="rgba(255,255,255,.1)", st="#fff", ss="rgba(255,255,255,.76)", sa="#FFC74D", light=True)
_WHITE = dict(sl="#E3E8E6", stb="tint", st="var(--n)", ss="var(--ink)", sa="var(--t)", light=False)
STRIPS = {"navy": ({**_DARK, "sb": "#07284F", "sbd": "#07284F"}, {**_DARK, "sb": "#07284F", "sbd": "#07284F"}),
          "teal": ({**_DARK, "sb": "#034D64", "sbd": "#034D64"}, {**_DARK, "sb": "#022F3E", "sbd": "#022F3E"}),
          "white": ({**_WHITE, "sb": "#fff", "sbd": "#E3E8E6"}, {**_WHITE, "sb": "#fff", "sbd": "#E3E8E6"})}
STRIP = "navy"                    # the user's pick for both strips (Tweaks 5, from A navy · B teal · C white)
def _strip_css(sel, v):
    out = f'{sel}{{{";".join(f"--{k}:{x}" for k, x in v.items() if k != "light" and x != "tint")}}}'
    if v["stb"] == "tint":                       # the tile takes its own tone (a variable set on the band could not)
        out += f"\n{sel} .ct-tile{{background:color-mix(in srgb,var(--tone) 13%,#fff)}}"
    if v["light"]:
        out += f"\n{sel} .c-n,{sel} .c-t{{--tone:#8FD8E0}}\n{sel} .c-t2{{--tone:#4FC6D3}}\n{sel} .c-c{{--tone:#FF8A5E}}"
    return out
CSS = CSS.replace("/* the fact strips' palette (Tweaks 5): @@STRIP */",
                  f"/* the fact strips' palette (Tweaks 5): {STRIP} */\n" + _strip_css(".ct-page #ct-formats", STRIPS[STRIP][0]) + "\n" + _strip_css(".ct-page .ct-ctastrip", STRIPS[STRIP][1]))

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Merriweather:opsz,wght@18..144,400;18..144,700&family=Source+Sans+3:wght@400;500;600;700&display=swap" rel="stylesheet">\n')
CSS = (ks.base_css(X, D["VARS"], D["ROT"], fonts=("Source Sans 3", "Merriweather")) + CSS
       + ks.map_css(X, D["ROT"], style=M.page.get("style")) + ks.footer_css(X, "var(--t)"))
n = ks.write_page(OUT, X, CSS, H, ks.base_js(X), FONTS)
print(f"{OUT}: {n} bytes")
