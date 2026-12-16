#!/usr/bin/env python3
"""Nigeria lunch mother page, Tweaks 6 (2026-12-16): Qatar's 17 categories, Columbia's At a Glance.

User: *"Follow Qatar's categories and adjust accordingly. And in the At a Glance, follow how Columbia implements it"*.
1. **Areas:** the 8 merged areas (Czech Republic's grouping, from-czech.py) → Qatar's 17 (Qatar DESIGN.md → Areas: the
   kit's categories in the user's order and words), each talk placed by name from Qatar's talk-catalogue.md (the same
   talk set; Nigeria's UK spellings mapped). Everywhere the page lists areas: the hero's tiles (17 compact glass tiles,
   icon + label, rows of 9 · 6 · 4 · 3, the count only in the aria-label), the library's hidden area list (drives the
   area menu and the card heads), each talk's area, tone and search words. Tones: the theme's 8 area colours spread
   over the 17 so no two neighbours share one (as Columbia: one icon colour per area from the palette).
2. **At a Glance:** as Columbia's (build-page.py → facts, Tweaks 1 option A): H2 "230+ Topics. Countless Learning
   Possibilities." with the line "Short sessions. Practical ideas. Flexible delivery.", the profile grid kept (Nigeria's
   published facts), and the topic-area list replaced by **How a lunch talk works**: four numbered glass steps.
3. Counts: the Get in Touch trust line "8 topic areas" → 17; the library's stale "Show all 232 topics" → 231.

Input (bridge): shared/tools/.bridge/work/ng-lunch-60.html = live 60 as saved (sha 25683dcea907a814).
Output: shared/tools/.bridge/out/nigeria-motherpages-lunch-t6.html, saved by kti.elPut(60, …, {formId: 11887}).
A record of this paste, not a builder to re-run over later tweaks.

  python3 -I countries/Nigeria/motherpages-lunch/t6-areas.py
"""
import hashlib
import html
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
SRC = os.path.join(R, "shared/tools/.bridge/work/ng-lunch-60.html")
OUT = os.path.join(R, "shared/tools/.bridge/out/nigeria-motherpages-lunch-t6.html")
out = open(SRC, encoding="utf-8").read()
assert hashlib.sha256(out.encode()).hexdigest()[:16] == "25683dcea907a814"
NB = "&nbsp;"
esc = lambda t: html.escape(t, quote=False)


def sub1(old, new):
    global out
    assert out.count(old) == 1, (out.count(old), old[:120])
    out = out.replace(old, new)


# ---------------------------------------------------------------- Qatar's 17 areas and their talks
QA = {}
AREAS = []                      # (key, label, full name)
for m in re.finditer(r"^## \d+ · (.+?) \((\d+)\)\n.*?Key (\w+) · Chip \"(.+?)\"(.*?)(?=^## |\Z)",
                     open(os.path.join(R, "countries/Qatar/motherpages-lunch/talk-catalogue.md"), encoding="utf-8").read(),
                     re.M | re.S):
    full, n, key, chip, rows = m.groups()
    names = re.findall(r"^\| (.+?) \| `/", rows, re.M)
    assert len(names) == int(n), (full, len(names))
    AREAS.append((key, chip, full))
    for t in names:
        QA[t] = key
assert len(AREAS) == 17 and len(QA) == 232   # Nigeria: 231 of them
RENAME = {"Being Friendly but Staying Professional": "Being Friendly But Staying Professional",
          "Call Centre Training": "Call Center Training", "Contact Centre Training": "Contact Center Training",
          "Developing Corporate Behaviour": "Developing Corporate Behavior", "Organisational Skills": "Organizational Skills",
          "Building Rapport (Part II)": "Building Rapport Part II"}   # Qatar's spelling; Managing Workplace Anxiety: not on Nigeria's hub

# tones: theme A's 8 area colours (DESIGN.md → Areas, white text ≥ 4.7:1), no two neighbours alike in rows of 9 / 6 / 4 / 3
IND, TAN, GOLD, OCE, PLUM, TEAL, COCOA, BERRY = "#4A4FC7", "#B93E14", "#8F6400", "#1F6FA8", "#7A3E8E", "#0B7A70", "#7A4E2D", "#B4316B"
TONE = {"leadership": IND, "communication": TAN, "feedback": BERRY, "networking": TEAL, "productivity": GOLD,
        "learning": PLUM, "mindset": OCE, "wellbeing": TEAL, "hr": COCOA, "project": OCE, "sales": BERRY,
        "compliance": COCOA, "creativity": PLUM, "technology": IND, "ai": TEAL, "customer": TAN, "finance": GOLD}
# line glyphs (24px, the page's mlt-gl family: stroke 1.8, ".f" = the soft fill); 6 kept from the 8 areas
GL = {
    "leadership": '<path class="f" d="M2.5 20.5 9.5 9.5l3.6 5.6 2.4-3.4 6 8.8z"/><path d="M9.5 9.5V3"/><path d="M9.5 3.6h5.2l-1.4 2 1.4 2H9.5"/>',
    "communication": '<path class="f" d="M4.5 4h10a2.5 2.5 0 0 1 2.5 2.5v5a2.5 2.5 0 0 1-2.5 2.5H9.5L5.5 17v-3h-1A2.5 2.5 0 0 1 2 11.5v-5A2.5 2.5 0 0 1 4.5 4z"/><path d="M17 8.5h2.5A2.5 2.5 0 0 1 22 11v4.5a2.5 2.5 0 0 1-2.5 2.5H19v2.5L15.5 18h-3a2.5 2.5 0 0 1-2.2-1.3"/><path d="M6.5 9h.01M9.5 9h.01M12.5 9h.01"/>',
    "feedback": '<path class="f" d="M4 4h16a1.5 1.5 0 0 1 1.5 1.5v9.5a1.5 1.5 0 0 1-1.5 1.5h-9.5L6 20v-3.5H4A1.5 1.5 0 0 1 2.5 15V5.5A1.5 1.5 0 0 1 4 4z"/><path d="m12 6.8 1.2 2.4 2.6.4-1.9 1.8.45 2.6L12 12.8l-2.35 1.2.45-2.6-1.9-1.8 2.6-.4z"/>',
    "networking": '<circle class="f" cx="12" cy="5" r="2.5"/><circle class="f" cx="5" cy="18.5" r="2.5"/><circle class="f" cx="19" cy="18.5" r="2.5"/><path d="M10.8 7.2 6.2 16.3M13.2 7.2l4.6 9.1M7.5 18.5h9"/>',
    "productivity": '<circle class="f" cx="12" cy="13.5" r="7.5"/><path d="M10 2.5h4M12 2.5V6M12 13.5l3-3M18.6 6.9l1.4-1.4"/>',
    "learning": '<path class="f" d="M12 6.5C10 5 7 4.5 3 4.8v13.5c4-.3 7 .2 9 1.7 2-1.5 5-2 9-1.7V4.8c-4-.3-7 .2-9 1.7z"/><path d="M12 6.5V20"/>',
    "mindset": '<path d="M12 21v-8.5"/><path class="f" d="M12 12.5c0-4.2-2.8-6.8-7.5-6.8 0 4.6 3 6.8 7.5 6.8z"/><path class="f" d="M12 15c0-3.8 2.6-6.4 7.5-6.4 0 4.1-3 6.4-7.5 6.4z"/><path d="M7.5 21h9"/>',
    "wellbeing": '<path class="f" d="M12 20.5s-8.5-4.9-8.5-11A4.7 4.7 0 0 1 12 6.4a4.7 4.7 0 0 1 8.5 3.1c0 6.1-8.5 11-8.5 11z"/><path d="M6.5 12.5h3l1.5-2.5 2 4.5 1.5-2h3"/>',
    "hr": '<circle class="f" cx="9" cy="8" r="3.2"/><path class="f" d="M3 20c0-3.6 2.7-6 6-6s6 2.4 6 6z"/><path d="M15.5 5.2a3 3 0 0 1 0 5.6M17.5 14.3c2 .7 3.5 2.7 3.5 5.7"/>',
    "project": '<rect class="f" x="3" y="3.5" width="18" height="17" rx="2"/><path d="M9 3.5v17M15 3.5v17M5.5 7.5h1.5M11.25 7.5h1.5M17 7.5h1.5M5.5 11h1.5M11.25 11h1.5M5.5 14.5h1.5"/>',
    "sales": '<path d="M3 3.5v17h17.5"/><path class="f" d="M7 16.5V13M11.5 16.5v-5M16 16.5V10"/><path d="m6.5 9.5 4-4 3 3 5.5-5.5"/><path d="M15 3h4v4"/>',
    "compliance": '<path class="f" d="M12 2.8 19.2 6v5.6c0 4.5-3 8.2-7.2 9.6-4.2-1.4-7.2-5.1-7.2-9.6V6z"/><path d="m8.8 12 2.2 2.2 4.2-4.4"/>',
    "creativity": '<path class="f" d="M12 2.8a6.2 6.2 0 0 0-3.8 11.1c.7.6 1.1 1.4 1.2 2.3v.3h5.2v-.3c.1-.9.5-1.7 1.2-2.3A6.2 6.2 0 0 0 12 2.8z"/><path d="M9.5 19h5M10.5 21.5h3M12.6 6.8l-1.9 3.1h2.6l-1.9 3.1"/>',
    "technology": '<rect class="f" x="2.5" y="4" width="19" height="12.5" rx="1.8"/><path d="M8 20.5h8M12 16.5v4"/>',
    "ai": '<rect class="f" x="6" y="6" width="12" height="12" rx="2"/><rect x="9.5" y="9.5" width="5" height="5" rx="1"/><path d="M9.5 2.5V6M14.5 2.5V6M9.5 18v3.5M14.5 18v3.5M2.5 9.5H6M2.5 14.5H6M18 9.5h3.5M18 14.5h3.5"/>',
    "customer": '<path d="M4 14.5v-2.5a8 8 0 0 1 16 0v2.5"/><path class="f" d="M4 14.5A2.2 2.2 0 0 1 6.2 12.3H7.5v6.2H6.2A2.2 2.2 0 0 1 4 16.3zM20 14.5a2.2 2.2 0 0 0-2.2-2.2h-1.3v6.2h1.3a2.2 2.2 0 0 0 2.2-1.8z"/><path d="M18.5 18.5v.3a2.7 2.7 0 0 1-2.7 2.7h-2.3"/>',
    "finance": '<rect class="f" x="2.5" y="6" width="19" height="12" rx="2"/><circle cx="12" cy="12" r="2.8"/><path d="M6 9.5v5M18 9.5v5"/>',
}
assert set(GL) == set(TONE) == {k for k, _, _ in AREAS}
def gl(k, size):
    return (f'<svg class="mlt-gl" viewBox="0 0 24 24" width="{size}" height="{size}" fill="none" stroke="currentColor" '
            f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{GL[k]}</svg>')
AK = {k: f"a{i + 1}" for i, (k, _, _) in enumerate(AREAS)}

# ---------------------------------------------------------------- 1 · the talks: new area, tone and search words, grouped A–Z
LI = re.compile(r'<li data-area="a\d" data-s="[^"]*" style="--tone:#[0-9A-Fa-f]{6}">(<a href="[^"]+"[^>]*><span class="mlt-dn">00</span><span class="mlt-dt">([^<]*)</span>.*?</a>)</li>', re.S)
lis = list(LI.finditer(out))
assert len(lis) == 231
first, last = lis[0].start(), lis[-1].end()
assert all(lis[i].end() == lis[i + 1].start() for i in range(len(lis) - 1)), "the list is not one run"
by = {k: [] for k, _, _ in AREAS}
for m in lis:
    name = html.unescape(m.group(2))
    k = QA[RENAME.get(name, name)]
    by[k].append((name.lower(), m.group(1), name))
LAB = {k: (lab, full) for k, lab, full in AREAS}
rows = []
for k, _, _ in AREAS:
    lab, full = LAB[k]
    for _, a, name in sorted(by[k]):
        ds = esc(f"{name.lower()} {lab.lower()} {full.lower()}")
        rows.append(f'<li data-area="{AK[k]}" data-s="{ds}" style="--tone:{TONE[k]}">{a}</li>')
out = out[:first] + "".join(rows) + out[last:]
COUNT = {k: len(v) for k, v in by.items()}
assert sum(COUNT.values()) == 231 and min(COUNT.values()) >= 1, COUNT

# ---------------------------------------------------------------- 2 · the library's hidden area list (drives the menu, chips, card heads)
side = re.search(r'(<ul class="mlt-dir__side" aria-label="Talk areas"><li><button type="button" class="mlt-dir__fb is-on" data-area="all".*?</li>)(.*?)(</ul>)', out, re.S)
assert side.group(2).count("mlt-dir__fb") == 8
new_side = "".join(
    f'<li><button type="button" class="mlt-dir__fb" data-area="{AK[k]}" aria-pressed="false" data-short="{esc(lab)}" '
    f'style="--tone:{TONE[k]}">{gl(k, 24)}<span>{esc(lab)}</span><b>{COUNT[k]}</b></button></li>' for k, lab, _ in AREAS)
out = out[:side.start(2)] + new_side + out[side.end(2):]

# ---------------------------------------------------------------- 3 · the hero tiles: 17 compact glass tiles
ARROW = '<svg viewBox="0 0 24 24" width="16" height="16"'
hero = re.search(r'(<ul class="mlt-ac mlt-acA mlt-icB" aria-label="Browse by area">)(.*?)(</ul>)', out, re.S)
assert hero.group(2).count("mlt-atile") == 8
tiles = "".join(
    f'<li><button type="button" class="mlt-atile" data-area="{AK[k]}" style="--tone:{TONE[k]}" '
    f'aria-label="{esc(lab)}: {COUNT[k]} topics"><span class="mlt-aic">{gl(k, 26)}</span>'
    f'<span class="mlt-atx"><b>{esc(lab)}</b></span></button></li>' for k, lab, _ in AREAS)
out = out[:hero.start()] + '<ul class="mlt-ac mlt-acA mlt-icB mlt-ac17" aria-label="Browse by area">' + tiles + "</ul>" + out[hero.end():]

# ---------------------------------------------------------------- 4 · At a Glance as Columbia's
sub1('<p class="mlt-pill">At a Glance</p><h2 class="mlt-h2">Lunch &amp; Learn Talks in Nigeria</h2><span class="mlt-gl__rule"></span>',
     f'<p class="mlt-pill">At a Glance</p><h2 class="mlt-h2">230+{NB}Topics. Countless Learning Possibilities.</h2>'
     '<p class="mlt-gfd__p">Short sessions. Practical ideas. Flexible delivery.</p><span class="mlt-gl__rule"></span>')
glass = re.search(r'<p class="mlt-gl__sub">Topic areas</p><ul class="mlt-gglass">.*?</ul>', out, re.S)
assert glass and glass.group(0).count("mlt-atile") == 8
STEPS = [("Pick a topic", "Browse the library above or ask us for a shortlist."),
         ("Tell us about your team", "The group, the goals and the dates you have in mind."),
         ("We tailor the talk", "Examples and activities fitted to your industry and audience."),
         ("Your team meets", f"A 60-minute session, onsite or live online, anywhere in Nigeria.")]
out = out[:glass.start()] + ('<p class="mlt-gl__sub mlt-gl__sub--steps">How a lunch talk works</p><ol class="mlt-gsteps">'
                             + "".join(f"<li><b>{h}</b><span>{p}</span></li>" for h, p in STEPS) + "</ol>") + out[glass.end():]

# ---------------------------------------------------------------- 5 · counts
sub1("<span><b>231</b> lunch talks · <b>8</b> topic areas</span>", "<span><b>231</b> lunch talks · <b>17</b> topic areas</span>")
sub1(f"Show all 232{NB}topics", f"Show all 231{NB}topics")

# ---------------------------------------------------------------- 6 · CSS (Nigeria's layer, at the end of the style block)
CSS = """
/* Tweaks 6 (2026-12-16): Qatar's 17 areas as compact glass tiles in the hero, rows of 9 · 6 · 4 · 3 (the count in the
   aria-label only, as Qatar and Columbia) */
.mlt-page .mlt-ac.mlt-ac17{grid-template-columns:repeat(9,minmax(0,1fr));gap:10px}
.mlt-page .mlt-ac17 .mlt-atile{flex-direction:column;justify-content:flex-start;align-items:center;gap:10px;min-height:116px;padding:14px 6px 12px;text-align:center}
.mlt-page .mlt-ac17 .mlt-atile::after{height:3px}
.mlt-page .mlt-ac17 .mlt-aic{width:48px;height:48px;border-radius:14px}
.mlt-page .mlt-ac17 .mlt-gl{width:26px;height:26px}
.mlt-page .mlt-ac17 .mlt-atx{flex:none;align-items:center}
.mlt-page .mlt-ac17 .mlt-atx b{font-size:14px;font-weight:600;line-height:1.25;overflow-wrap:anywhere;hyphens:auto}
.mlt-page .mlt-ac17 .mlt-atile[aria-pressed=true]{background:rgba(255,255,255,.16);border-color:rgba(255,192,67,.55)}
@container (max-width:1100px){.mlt-page .mlt-ac.mlt-ac17{grid-template-columns:repeat(6,minmax(0,1fr))}}
@container (max-width:767px){.mlt-page .mlt-ac.mlt-ac17{grid-template-columns:repeat(4,minmax(0,1fr));gap:8px}.mlt-page .mlt-ac17 .mlt-atile{min-height:100px;padding:12px 4px 10px;gap:8px}.mlt-page .mlt-ac17 .mlt-aic{width:42px;height:42px;border-radius:12px}.mlt-page .mlt-ac17 .mlt-gl{width:22px;height:22px}.mlt-page .mlt-ac17 .mlt-atx b{font-size:13px}}
@container (max-width:480px){.mlt-page .mlt-ac.mlt-ac17{grid-template-columns:repeat(3,minmax(0,1fr))}.mlt-page .mlt-ac17 .mlt-atx b{font-size:12px}}
/* Tweaks 6: At a Glance as Columbia's: a line under the H2, then how a lunch talk works, four numbered glass steps
   under the profile grid (in place of the topic-area list) */
.mlt-page .mlt-gfd__p{margin:8px 0 0;font-size:17px;line-height:1.5;color:#DCE4F0}
.mlt-page .mlt-gl__sub--steps{margin-top:32px}
.mlt-page ol.mlt-gsteps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;counter-reset:g}
.mlt-page .mlt-gsteps li{counter-increment:g;display:grid;grid-template-columns:32px minmax(0,1fr);column-gap:12px;row-gap:2px;margin:0;padding:12px 14px 12px 10px;border:1px solid rgba(255,255,255,.18);border-radius:10px;background:rgba(255,255,255,.07);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px)}
.mlt-page .mlt-gsteps li::before{content:counter(g);grid-row:1 / 3;width:32px;height:32px;border-radius:50%;background:#FFC043;color:#111833;font:800 15px/32px var(--hf);text-align:center}
.mlt-page .mlt-gsteps b{font:700 15px/1.3 var(--hf);color:#fff}
.mlt-page .mlt-gsteps span{font-size:14px;line-height:1.45;color:#DCE4F0}
@container (max-width:560px){.mlt-page ol.mlt-gsteps{grid-template-columns:minmax(0,1fr)}}
"""
i = out.index("</style>")
out = out[:i] + CSS + out[i:]

assert out.count("<h1") == 1 and "mlt-gglass\"" not in out
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w", encoding="utf-8").write(out)
print("areas", [(lab, COUNT[k], TONE[k]) for k, lab, _ in AREAS])
print("bytes", len(out.encode()), "sha", hashlib.sha256(out.encode()).hexdigest()[:16])
