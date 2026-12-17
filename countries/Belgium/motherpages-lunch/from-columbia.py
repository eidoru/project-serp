#!/usr/bin/env python3
"""Columbia lunch mother page (live 595, sha a000f424067e5b82, signed off 2026-12-16) -> Belgium draft, Stage 2 (2026-12-17).

Why a copy: the Belgian mock-ups draw the same six parts as Columbia's (hero, category strip, library, help cards, facts,
Get in Touch), and the user's rules for this page (job command 2026-12-17, DESIGN.md -> The user's rules) take three of
them from Columbia as signed off (the library, At a Glance, the form card) and the polished category tiles; so the page is
Columbia's saved page converted (LUNCH-MOTHER-PAGE.md -> Stage 2: "copy the signed-off page as saved and convert it"),
with these changes:
  * talk links matched by name (talk-catalogue.md, the same 232 talks), site links, stand-ins 13742 / 13743, form 14696
  * the colours: a map from Columbia's palette to Belgium's (DESIGN.md -> Build values), tints recomputed
  * the category icons: a section of their own (section#mlt-areas), Qatar's 17 Style D glyphs (kti_cardart) in the
    Belgian strip's colours, on a pale sky band with a navy-and-gold rule (user rule 1)
  * the help cards: the Belgian mock-up's three cards (large icon on top, centred title and two lines) and the centred
    navy button under them
  * the side card: Qatar's (Option B, live 79516 as saved: navy head, contact tiles, what happens next, the motto strip),
    renamed mlt-sd, in navy and gold, no trust line (user rule 4)
  * the hero: a thin gold curve along the photo's left edge (the mock-up's) in place of Columbia's green hills
  * a short layer of Belgium's own look at the end of the style block
Input (bridge, kti.toDisk): shared/tools/.bridge/work/co-lunch-595.html and qa-lunch-79516.html (Qatar live, sha
0e5b50c5dcf0cf3f). Output: shared/tools/.bridge/out/belgium-motherpages-lunch.html. A record of the first paste, never
re-run over later tweaks (PIPELINE.md -> Saving).

  python3 -I countries/Belgium/motherpages-lunch/from-columbia.py
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(R, "shared", "tools"))
import kti_cardart as ca

W = os.path.join(R, "shared/tools/.bridge/work/")
OUT = os.path.join(R, "shared/tools/.bridge/out/belgium-motherpages-lunch.html")
out = open(W + "co-lunch-595.html", encoding="utf-8").read()
QA = open(W + "qa-lunch-79516.html", encoding="utf-8").read()
CO, BE = "https://columbia.knowlesti.com", "https://belgium.knowlesti.com"
CUST = f"{BE}/customized-corporate-training-in-belgium/"
x = "mlt"


def sub1(old, new, n=1):
    global out
    assert out.count(old) == n, (out.count(old), old[:140])
    out = out.replace(old, new)


def cut(start, end, new, what):
    """Replace from `start` to the first `end` after it (inclusive)."""
    global out
    assert out.count(start) == 1, (what, out.count(start))
    i = out.index(start)
    j = out.index(end, i) + len(end)
    out = out[:i] + new + out[j:]


# ---- 1 · talk links by talk name (the same 232 talks; Belgian slugs)
def cat(cn):
    dd = {}
    for line in open(os.path.join(R, f"countries/{cn}/motherpages-lunch/talk-catalogue.md"), encoding="utf-8"):
        mm = re.match(r"\| (.+?) \| `(/[^`]+)` \|", line)
        if mm:
            dd[mm.group(1)] = mm.group(2).rstrip("/") + "/"
    return dd


co, be = cat("Columbia"), cat("Belgium")
assert set(co) == set(be) and len(co) == 232, set(co) ^ set(be)
n_talk = 0
for name, p in co.items():
    k = out.count(f'"{CO}{p}"')
    assert k >= 1, name
    n_talk += k
    out = out.replace(f'"{CO}{p}"', f'"{BE}{be[name]}"')
assert n_talk == 232, n_talk

# ---- 2 · site links, stand-ins, form
sub1(f"{CO}/customized-corporate-training-in-colombia/", CUST)
UP = f"{BE}/wp-content/uploads/2026/11/"
HERO = "fear-of-networking-lunch-talk-belgium-colleagues-lunch-antwerp"
BG = "fear-of-networking-lunch-talk-belgium-gravensteen-ghent"
out, n = re.subn(r'<img src="https://columbia\.knowlesti\.com/wp-content/uploads/2026/11/fear-of-networking-lunch-talk-colombia-santa-marta-lunch-talk\.webp"'
                 r' srcset="[^"]+" sizes="([^"]+)" alt="" data-standin="9865" width="1913" height="822"',
                 lambda m: (f'<img src="{UP}{HERO}.webp" srcset="{UP}{HERO}-768x576.webp 768w, {UP}{HERO}-1024x768.webp 1024w, '
                            f'{UP}{HERO}.webp 1448w" sizes="{m.group(1)}" alt="" data-standin="13742" width="1448" height="1086"'), out)
assert n == 1
out, n = re.subn(r'<img src="https://columbia\.knowlesti\.com/wp-content/uploads/2026/12/cocora-valley-wax-palms\.webp"'
                 r' srcset="[^"]+" sizes="100vw" alt="" data-standin="9915" width="1344" height="896"',
                 f'<img src="{UP}{BG}.webp" srcset="{UP}{BG}-768x512.webp 768w, {UP}{BG}-1024x683.webp 1024w, {UP}{BG}.webp 1536w" '
                 f'sizes="100vw" alt="" data-standin="13743" width="1536" height="1024"', out)
assert n == 1
sub1("object-position:50% 45%", "object-position:60% 40%")
sub1('[forminator_form id="12858"]', '[forminator_form id="14696"]')

# ---- 3 · words (section-map.md)
sub1("Lunch &amp; Learn Talks <span>in Columbia</span>", "Lunch &amp; Learn Talks <span>in Belgium</span>")
sub1("Teams across Colombia can choose", "Teams across Belgium can choose")
sub1("<dd>38 cities across Colombia</dd>", "<dd>25 cities across Belgium</dd>")
sub1("A 60-minute session, onsite or online, anywhere in Colombia.", "A 60-minute session, onsite or online, anywhere in Belgium.")
sub1("Let’s talk about Lunch &amp; Learn sessions for your team in Colombia and how we can support its growth.",
     "Let’s talk about Lunch &amp; Learn sessions for your team in Belgium.")

# ---- 4 · the help cards: the Belgian mock-up's three cards + the centred button under them
ARROW = re.search(r'<a class="mlt-btn mlt-btn--fill" href="' + re.escape(CUST) + r'"[^>]*>.*?(<svg.*?</svg>)</a>', out, re.S).group(1)


def art(name, tone, size, sparks=None):
    g, g2 = tone, ca.mix(tone, "#FFFFFF", .45)
    extra = ca.sparks(76, 18, sparks) if sparks else ""
    return (f'<svg viewBox="0 0 100 100" width="{size}" height="{size}" aria-hidden="true" focusable="false">'
            f'{ca.ICONS[name](g, g2, "#FFFFFF")}{extra}</svg>')


GOLD = "#D1952B"
HELP = [("magnifier", "#1F7EDE", "Can’t find the right topic?",
         "Tell us what your team needs to learn, and we’ll shortlist the right topics.", "Get a shortlist"),
        ("calendar", "#E0675B", "Need a customised topic?",
         "Shape a session around your learning goals, industry and audience.", "Ask for a custom topic"),
        ("people", "#3E9F48", "Ready to bring learning to your team?",
         "Let’s plan a practical Lunch &amp; Learn for your team in Belgium.", "Plan a session")]
cards = "".join(f'<li style="--tone:{t}"><a class="{x}-h3c__card" href="#{x}-enquire"><span class="{x}-h3c__ic">{art(i, t, 84, GOLD)}</span>'
                f'<b>{h}</b><span class="{x}-h3c__p">{p}</span><span class="{x}-h3c__go">{g}{ARROW}</span></a></li>'
                for i, t, h, p, g in HELP)
HELP_SEC = (f'<section id="{x}-help" class="{x}-section {x}-help"><div class="{x}-wrap"><h2 class="{x}-sr">How we can help</h2>'
            f'<ul class="{x}-h3c">{cards}</ul><p class="{x}-h3c__cta"><a class="{x}-btn {x}-btn--fill" href="{CUST}" target="_blank" '
            f'rel="noopener"><span>Explore Customised <span class="{x}-wide">Corporate </span>Training</span>{ARROW}</a></p></div></section>')
cut(f'<section id="{x}-help" ', "</section>", HELP_SEC, "help section")

# ---- 5 · the category icons: a section of their own, Qatar's 17 glyphs in the Belgian strip's colours
D = open(os.path.join(HERE, "DESIGN.md"), encoding="utf-8").read()
AREAS = json.loads(re.search(r"\| `AREAS` \| `(\[.*?\])` \|", D).group(1))
assert len(AREAS) == 17
COUNTS = dict(re.findall(r'aria-label="([^"]+): (\d+) topics"', out))


def art_on(name, tone, on, size=40):
    g, g2, d = ("#FFFFFF", ca.mix(tone, "#FFFFFF", .55), tone) if on else (tone, ca.mix(tone, "#FFFFFF", .45), "#FFFFFF")
    return (f'<svg class="{x}-aic__{"on" if on else "off"}" viewBox="0 0 100 100" width="{size}" height="{size}" aria-hidden="true" '
            f'focusable="false">{ca.ICONS[name](g, g2, d)}</svg>')


tiles = []
for i, (_k, lab, icn, tone) in enumerate(AREAS, 1):
    la = lab.replace("&", "&amp;")
    tiles.append(f'<li><button type="button" class="{x}-atile" data-area="a{i}" style="--tone:{tone}" aria-pressed="false" '
                 f'aria-label="{la}: {COUNTS[la]} topics"><span class="{x}-aic">{art_on(icn, tone, False)}{art_on(icn, tone, True)}</span>'
                 f'<span class="{x}-atl">{la}</span></button></li>')
cut(f'<ul class="{x}-cats">', "</ul>", f'<ul class="{x}-cats">{"".join(tiles)}</ul>', "tiles")
sub1(f'</div>\n<div id="{x}-areas" class="{x}-areas"><div class="{x}-wrap"><h2 class="{x}-sr">Lunch talk areas</h2>',
     f'</div></section>\n<section id="{x}-areas" class="{x}-section {x}-areas"><div class="{x}-wrap"><h2 class="{x}-sr">Lunch talk areas</h2>')
sub1(f'</ul></div></div></section>\n<section id="{x}-topics"', f'</ul></div></section>\n<section id="{x}-topics"')
sub1(f'class="{x}-section {x}-topics {x}-panel {x}-panel--aqua"', f'class="{x}-section {x}-topics {x}-panel {x}-panel--page"')
# the script's area table: the tile colour of every area (the banner colours follow the palette map below)
m = re.search(r"var AREAS=(\[.*?\]),AK=", out)
tab = json.loads(m.group(1))
for a, (_k, lab, _i, tone) in zip(tab, AREAS):
    assert a["n"] == lab, (a["n"], lab)
    a["t"] = tone
out = out[:m.start(1)] + json.dumps(tab, ensure_ascii=False) + out[m.end(1):]

# ---- 6 · the hero: a thin gold curve along the photo's left edge (the mock-up's) for Columbia's hills
cut(f'<svg class="{x}-wave {x}-wave--hero"', "</svg>",
    f'<svg class="{x}-hcurve" viewBox="0 0 100 600" preserveAspectRatio="none" aria-hidden="true" focusable="false">'
    f'<path d="M86 -4C40 150 22 330 30 604" fill="none" stroke="{GOLD}" stroke-width="3" vector-effect="non-scaling-stroke" '
    f'stroke-linecap="round"/></svg>', "hero hills")

# ---- 7 · the side card: Qatar's (live 79516), renamed mlt-sd, in navy and gold
side = re.search(r'<aside class="mlt-help mlt-help--b".*?</aside>', QA, re.S).group(0)
side, n = re.subn(r'<p class="mlt-trust">.*?</p>', "", side, flags=re.S)
assert n == 1
for a, b in [('class="mlt-help mlt-help--b"', 'class="mlt-sd"'), ("mlt-help__ic", "mlt-sd__ic"), ("mlt-hb__", "mlt-sd__"),
             ('class="mlt-reply"', 'class="mlt-sd__reply"'), ('class="mlt-motto"', 'class="mlt-sd__motto"'),
             ('class="mlt-next__h"', 'class="mlt-sd__nh"'),
             ("Tell us who’s attending and how much time you have. We’ll suggest topics that fit your team’s goals and schedule.",
              "Tell us about your team and we’ll help you choose the right Lunch &amp; Learn topics."),
             ("We reply within 1 business day", "We reply in less than 1 working day"),
             ('href="https://qatar.knowlesti.com/" target="_blank" rel="noopener">qatar.knowlesti.com</a>',
              f'href="{BE}/" target="_blank" rel="noopener">belgium.knowlesti.com</a>'),
             ("#8F0E35", "#0D375D"), ("#BE738A", ca.mix("#0D375D", "#FFFFFF", .45))]:
    assert a in side, a
    side = side.replace(a, b)
assert "qatar" not in side.lower() and "mlt-help" not in side
cut(f'<aside class="{x}-hp">', "</aside>", side, "side card")

# ---- 8 · the colours: Columbia's palette -> Belgium's (DESIGN.md -> Build values), tints recomputed
BASE = {"#061E3C": "#041E40", "#0B2A48": "#0D375D", "#12304E": "#14406B", "#0C6642": "#1F6FB2", "#127254": "#175A93",
        "#4E9C72": GOLD, "#E49000": GOLD, "#EA9600": "#E59908", "#9A5F0A": "#8A5A0E", "#C07818": "#B87C1D",
        "#FCFAF9": "#F9FBFB", "#F2EFE5": "#E2F1FB", "#F6F4ED": "#E9F4FC", "#FAF8F4": "#F2F8FD", "#E2DED4": "#D7E3EE",
        "#E7E2D7": "#D7E3EE", "#E4EBFB": "#E9F4FC", "#E3F2EA": "#E2F1FB", "#E8EEF6": "#F8F5F0", "#46536A": "#46566E",
        "#007242": "#3E9F48", "#D23036": "#E0675B", "#7818C0": "#5872E8", "#005AB4": "#1F7EDE", "#06907E": "#0E9C9B",
        "#F03C8A": "#EA7165", "#127E00": "#42AF4C"}
KEEP = {"#FFFFFF", "#3D4A4F", "#DCE6F5", "#C3CCDA", "#DCE4F0", "#415970"} | {a[3].upper() for a in AREAS} \
    | {v.upper() for v in BASE.values()} | {"#0D375D", ca.mix("#0D375D", "#FFFFFF", .45).upper()}
rgb = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def tint_of(h):
    """(base, t) when h = base mixed with white at t (each channel within 3), else None."""
    c = rgb(h)
    best = None
    for b in BASE:
        bb = rgb(b)
        k = max(range(3), key=lambda i: abs(bb[i] - 255))
        if abs(bb[k] - 255) < 40:
            continue
        t = (c[k] - bb[k]) / (255 - bb[k])
        if not 0 < t < 1:
            continue
        err = max(abs(bb[i] + t * (255 - bb[i]) - c[i]) for i in range(3))
        if err <= 3 and (best is None or err < best[2]):
            best = (b, t, err)
    return best


def recolour(text, skip=()):
    seen = {h.upper() for h in re.findall(r"#[0-9A-Fa-f]{6}\b", text)}
    left = []
    mp = {}
    for h in seen:
        if h in BASE:
            mp[h] = BASE[h]
        elif h in KEEP or h in skip:
            continue
        else:
            tb = tint_of(h)
            if tb:
                mp[h] = ca.mix(BASE[tb[0]], "#FFFFFF", tb[1]).upper()
            else:
                left.append(h)
    text = re.sub(r"#[0-9A-Fa-f]{6}\b", lambda m: mp.get(m.group(0).upper(), m.group(0)), text)
    return text, left


# the new parts (tiles, help art, side card) are already Belgian: keep their colours out of the map
NEW = [f'<ul class="{x}-cats">', f'<section id="{x}-help" ', '<aside class="mlt-sd"']
holes = []
for start, end in zip(NEW, ["</ul>", "</section>", "</aside>"]):
    i = out.index(start)
    j = out.index(end, i) + len(end)
    holes.append(out[i:j])
    out = out[:i] + f"@@HOLE{len(holes) - 1}@@" + out[j:]
out, left = recolour(out)
print("colours left as they were:", sorted(left))
for a, b in [("rgba(6,30,60", "rgba(4,30,64"), ("rgba(12,102,66", "rgba(31,111,178"), ("rgba(18,114,84", "rgba(23,90,147"),
             ("rgba(228,144,0", "rgba(209,149,43")]:
    out = out.replace(a, b)
for k, h in enumerate(holes):
    sub1(f"@@HOLE{k}@@", h)

# ---- 9 · Belgium's layer (DESIGN.md -> One row per section), at the end of the style block
LAYER = """
/* ===== Belgium (from-columbia.py, 2026-12-17): the mock-ups' near-white page, pale sky bands, navy and gold ===== */
.mlt-page .mlt-pill{background:var(--amber);color:var(--deep)}
.mlt-page .mlt-libhead .mlt-h2 em{color:var(--amber2)}
/* hero: the photo to the page edge with the mock-up's thin gold curve along its left edge */
.mlt-page .mlt-hero{padding-bottom:0}
.mlt-page .mlt-hcurve{position:absolute;top:0;bottom:0;right:calc(50% - 36px);width:120px;height:100%;z-index:1;pointer-events:none;overflow:visible}
@container (max-width:1100px){.mlt-page .mlt-hcurve{right:calc(42% - 36px)}}
@container (max-width:767px){.mlt-page .mlt-hcurve{display:none}}
/* the category icons: a section of their own on a pale sky band (user rule 1) */
.mlt-page section.mlt-areas{padding:0;margin:0!important;background:linear-gradient(180deg,#E9F4FC 0,#E2F1FB 100%);border-bottom:1px solid var(--line)}
.mlt-page section.mlt-areas::before{background:linear-gradient(90deg,var(--navy) 0 62%,var(--amber) 62% 100%)}
.mlt-page .mlt-cats .mlt-atile{color:var(--deep)}
/* the library on the page colour */
.mlt-page .mlt-panel--page{background:var(--bg);border-bottom:1px solid var(--line)}
/* help cards: the Belgian mock-up's (large icon on top, centred), the button under them */
.mlt-page section.mlt-help{background:#F8F5F0}
.mlt-page ul.mlt-h3c{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;margin:0;padding:0;list-style:none}
.mlt-page .mlt-h3c>li{margin:0;display:flex}
.mlt-page .mlt-h3c__card{flex:1;display:flex;flex-direction:column;align-items:center;gap:10px;padding:32px 28px 28px;border-radius:16px;background:#fff;box-shadow:0 6px 22px rgba(4,30,64,.08);text-align:center;color:var(--ink);transition:transform .35s var(--ease),box-shadow .35s var(--ease)}
.mlt-page .mlt-h3c__card:hover{transform:translateY(-3px);box-shadow:0 18px 32px -16px color-mix(in srgb,var(--tone) 70%,transparent)}
.mlt-page .mlt-h3c__ic{display:grid;place-items:center;width:112px;height:112px;margin-bottom:6px;border-radius:50%;background:radial-gradient(circle,color-mix(in srgb,var(--tone) 12%,#fff) 0 62%,transparent 63%)}
.mlt-page .mlt-h3c__card b{font:800 clamp(21px,2cqi,25px)/1.2 var(--hf);letter-spacing:-.02em;color:var(--deep)}
.mlt-page .mlt-h3c__p{font-size:16px;line-height:1.55;color:var(--muted);max-width:30ch}
.mlt-page .mlt-h3c__go{margin-top:auto;padding-top:6px;display:inline-flex;align-items:center;gap:6px;font:700 15px/1.3 var(--bf);color:var(--navy)}
.mlt-page .mlt-h3c__go svg{width:16px;height:16px;transition:transform .25s var(--ease)}
.mlt-page .mlt-h3c__card:hover .mlt-h3c__go svg{transform:translateX(3px)}
.mlt-page .mlt-h3c__card:focus-visible{outline:2px solid var(--blue);outline-offset:3px}
.mlt-page p.mlt-h3c__cta{margin:32px 0 0;text-align:center}
.mlt-page .mlt-h3c__cta .mlt-btn{background:var(--navy);color:#fff}
@container (max-width:960px){.mlt-page ul.mlt-h3c{grid-template-columns:minmax(0,1fr);gap:16px}.mlt-page .mlt-h3c__card{flex-direction:row;flex-wrap:wrap;text-align:left;align-items:center;column-gap:20px;padding:22px}
.mlt-page .mlt-h3c__ic{width:84px;height:84px;margin:0}.mlt-page .mlt-h3c__ic svg{width:64px;height:64px}.mlt-page .mlt-h3c__card b{flex:1 1 200px}
.mlt-page .mlt-h3c__p{flex:1 1 100%;max-width:none}.mlt-page .mlt-h3c__go{margin-top:0}}
@container (max-width:767px){.mlt-page section.mlt-help{padding:32px 0}.mlt-page p.mlt-h3c__cta{margin-top:24px}.mlt-page .mlt-h3c__cta .mlt-btn{width:100%;justify-content:center}}
/* the side card: Qatar's (user rule 4), in navy and gold, as tall as the form */
.mlt-page aside.mlt-sd{min-width:0;display:flex;flex-direction:column;overflow:hidden;border:1px solid var(--line);border-radius:16px;background:#fff;box-shadow:0 6px 22px rgba(4,30,64,.08)}
.mlt-page .mlt-sd__top{padding:26px 30px 24px;background:linear-gradient(135deg,var(--navy),var(--deep));color:#fff}
.mlt-page .mlt-sd__ic{display:grid;place-items:center;width:48px;height:48px;border-radius:14px;background:#fff;margin-bottom:12px}
.mlt-page .mlt-sd h3{font-size:clamp(24px,2.6cqi,30px)!important;letter-spacing:-.03em;color:#fff!important}
.mlt-page .mlt-sd__top>p{margin:10px 0 16px;font-size:16px;color:#DCE6F5}
.mlt-page .mlt-sd__top p.mlt-sd__reply{display:inline-flex;align-items:center;gap:8px;margin:0;padding:6px 14px;border-radius:999px;background:rgba(255,255,255,.12);border:1px solid rgba(209,149,43,.55);font:600 14px/1.3 var(--bf);color:#fff}
.mlt-page .mlt-sd__reply svg{color:var(--amber);flex:none}
.mlt-page .mlt-sd__body{flex:1;display:flex;flex-direction:column;padding:20px 30px 22px}
.mlt-page ul.mlt-sd__tiles{display:grid;gap:8px;margin:0;padding:0;list-style:none}
.mlt-page .mlt-sd__tiles li{display:flex;align-items:center;gap:12px;margin:0;padding:9px 12px;border:1px solid var(--line);border-radius:14px;background:#fff;transition:border-color .2s var(--ease),background-color .2s var(--ease)}
.mlt-page .mlt-sd__tiles li:hover{border-color:#B9D3EC;background:#F4F9FE}
.mlt-page .mlt-sd__ic,.mlt-page .mlt-sd__tiles .mlt-sd__ic{flex:none}
.mlt-page .mlt-sd__tiles .mlt-sd__ic{width:38px;height:38px;margin:0;border-radius:11px;background:#E2F1FB;color:var(--navy)}
.mlt-page .mlt-sd__tiles small{display:block;font:700 12px/1.2 var(--bf);letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
.mlt-page .mlt-sd__tiles a{font:600 16px/1.3 var(--bf);color:var(--navy);overflow-wrap:anywhere}
.mlt-page .mlt-sd__steps{margin-top:auto;padding-top:22px}
.mlt-page .mlt-sd__nh{margin:0 0 16px;font:800 13px/1.2 var(--hf);letter-spacing:.14em;text-transform:uppercase;color:var(--amber2)!important}
.mlt-page .mlt-sd__steps ol{position:relative;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin:0;padding:0;list-style:none}
.mlt-page .mlt-sd__steps ol::before{content:"";position:absolute;left:16.6%;right:16.6%;top:17px;border-top:2px dashed #E9C98C}
.mlt-page .mlt-sd__steps li{position:relative;display:flex;flex-direction:column;align-items:center;gap:10px;margin:0;text-align:center;font:600 14px/1.3 var(--bf);color:var(--navy);white-space:nowrap}
.mlt-page .mlt-sd__steps li span{display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:var(--amber);color:var(--deep);font:800 15px/1 var(--hf);box-shadow:0 0 0 5px #fff}
.mlt-page .mlt-sd>.mlt-sd__motto{margin:0;padding:14px 20px;background:#FBF3E3;border-top:1px solid #F1DFBC;text-align:center;font:700 16px/1.3 var(--hf);color:var(--amber2)}
@container (min-width:961px){.mlt-page .mlt-sd__steps li{font-size:clamp(12px,1.25cqi,14px)}}
@container (max-width:480px){.mlt-page .mlt-sd__top{padding:24px 20px}.mlt-page .mlt-sd__body{padding:20px 20px 22px}
.mlt-page .mlt-sd__steps ol{grid-template-columns:minmax(0,1fr);gap:14px}.mlt-page .mlt-sd__steps ol::before{display:none}
.mlt-page .mlt-sd__steps li{flex-direction:row;text-align:left}}
"""
sub1("</style>", LAYER.strip() + "\n</style>")

# the source pages' names in CSS / script comments: the family's words (a grep for another country must come back empty)
out = re.sub(r"/\*.*?\*/", lambda m: re.sub(r"(?i)\b(columbia|colombia|qatar)(['’]s)?\b", "the family's", m.group(0)), out, flags=re.S)
for bad in ("columbia", "colombia", "qatar", "Cocora"):
    hits = [m.start() for m in re.finditer(bad, out, re.I)]
    assert not hits, (bad, out[hits[0] - 80:hits[0] + 80])
open(OUT, "w", encoding="utf-8").write(out)
print(OUT, len(out.encode()), "bytes;", n_talk, "talk links")
