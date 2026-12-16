#!/usr/bin/env python3
"""Nigeria lunch mother page, Tweaks 6 follow-up (2026-12-16): the Get in Touch side card, option A, numbers centred.

User (after the three options in the pane, t6-es-options.js): *"Option A but center align the numbers."*
Option A · Timeline: the light card as before, "What happens next" down the card instead of across it, each step a cream
card (1px line, 12px corners) with its number in a tangerine circle **centred on the card's height**, the step's name and
one line on what happens (published facts only: reply within 1 working day, examples from your workplace); the card's
blocks spread evenly (22–24px at 1440) instead of two 124px gaps.

Prints the kti.edit pairs (find strings from the saved page, sha 4c9277685c7d533f) as JSON for the bridge (key ng-esA).
  python3 -I countries/Nigeria/motherpages-lunch/t6-es-a.py
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
SRC = os.path.join(R, "shared/tools/.bridge/work/ng-lunch-60-t6b.html")   # = live 60 at 4c9277685c7d533f
OUT = os.path.join(R, "shared/tools/.bridge/out/nigeria-t6-esA-edits.json")
s = open(SRC, encoding="utf-8").read()

STEPS = [("Tell us your goals", "Who’s attending, the date and what you want them to take away."),
         ("We suggest topics", "A shortlist of talks that fit your team, within 1 working day."),
         ("Book your lunch session", "Pick a date; we tailor the talk with examples from your workplace.")]
CSS = """
/* Tweaks 6 follow-up (user, 2026-12-16: "Option A but center align the numbers"): the side card's steps down the card,
   each a cream card with its number centred on it; the card's blocks spread evenly (no 124px gaps) */
.mlt-page .mlt-esA .mlt-es__body{justify-content:space-between;gap:22px;padding:22px 30px 0}
.mlt-page .mlt-esA .mlt-es__steps{margin:0;padding:0}
.mlt-page .mlt-esA p.mlt-es__trust{margin:0;padding:0 0 18px}
.mlt-page .mlt-esA .mlt-es__steps ol{grid-template-columns:minmax(0,1fr);gap:10px}
.mlt-page .mlt-esA .mlt-es__steps ol::before{display:none}
.mlt-page .mlt-esA .mlt-es__steps li{display:grid;grid-template-columns:34px minmax(0,1fr);column-gap:14px;row-gap:2px;align-items:start;padding:14px 16px 14px 12px;border:1px solid var(--line);border-radius:12px;background:#FFF8F2;text-align:left}
.mlt-page .mlt-esA .mlt-es__steps li span{grid-row:1 / 3;align-self:center;box-shadow:none}
.mlt-page .mlt-esA .mlt-es__steps li b{font:700 15px/1.3 var(--hf);color:var(--navy)}
.mlt-page .mlt-esA .mlt-es__steps li small{font:400 14px/1.45 var(--bf);color:var(--muted)}
@container (max-width:480px){.mlt-page .mlt-esA .mlt-es__body{padding:20px 20px 0}}
"""
OLD_STEPS = ('<div class="mlt-es__steps"><p class="mlt-es__h">What happens next</p><ol><li><span>1</span>Tell us your goals</li>'
             '<li><span>2</span>We suggest topics</li><li><span>3</span>Book your lunch session</li></ol></div>')
NEW_STEPS = ('<div class="mlt-es__steps"><p class="mlt-es__h">What happens next</p><ol>'
             + "".join(f"<li><span>{i + 1}</span><b>{h}</b><small>{p}</small></li>" for i, (h, p) in enumerate(STEPS)) + "</ol></div>")
END = "@container (max-width:360px){.mlt-page .mlt-areasS .mlt-ac17 .mlt-atx b{font-size:11px}}\n</style>"
PAIRS = [('<aside class="mlt-es" aria-label="Contact details">', '<aside class="mlt-es mlt-esA" aria-label="Contact details">'),
         (OLD_STEPS, NEW_STEPS),
         (END, END.replace("</style>", CSS.lstrip("\n") + "</style>"))]
for a, _ in PAIRS:
    assert s.count(a) == 1, (s.count(a), a[:80])
json.dump(PAIRS, open(OUT, "w", encoding="utf-8"))
print(OUT)
