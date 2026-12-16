#!/usr/bin/env python3
"""Nigeria lunch mother page, Tweaks 5 follow-up (2026-12-16) on live 60 (sha 82f625869e9d4a39 = from-czech.py's output).

User: *"Remove the search bar on the hero, since the adjacent section already has a search bar. Include the enquiry
section. You may steal from Qatar for inspiration."*
  1. Hero: the search bar and its suggestions go (the script's hero-search block returns when the field is absent); the
     buttons move up and Qatar's Option A fills the space (Qatar Tweaks 2): a thin rule, then 4 facts in 2 × 2 with line
     icons, the figures in sunflower (all published: 231 talks in 8 areas · 60-minute talks · onsite or live online · the
     hub's 34 cities).
  2. Get in Touch is back (overrides the 2026-12-04 "Remove all enquiry sections" for this page): Qatar's section
     (eyebrow, H2, 3 badges, the form left; the side card: a head with the reply line, contact tiles, "What happens next"
     across, a trust line, the motto strip) in Nigeria's theme A: midnight head, tangerine steps, tangerine tints. The
     form is the lunch form 11887 ("Lunch Talk Enquiry (Nigeria)"). No phone tile (Nigeria publishes no number); trust
     line = the real counts (no clients figure). Every "#mlt-enquire" link points here again.
  Elementor: three widgets again (HTML · shortcode with the form · HTML with the script).

Input: shared/tools/.bridge/out/nigeria-motherpages-lunch-t5.html (= live 60 82f625869e9d4a39). Output:
shared/tools/.bridge/out/nigeria-motherpages-lunch-t5b.html, saved by kti.elPut (formId 11887). A record, not re-run.
"""
import hashlib
import os

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
SRC = os.path.join(R, "shared/tools/.bridge/out/nigeria-motherpages-lunch-t5.html")
OUT = os.path.join(R, "shared/tools/.bridge/out/nigeria-motherpages-lunch-t5b.html")
out = open(SRC, encoding="utf-8").read()
assert hashlib.sha256(out.encode()).hexdigest()[:16] == "82f625869e9d4a39"
NG, CONTACT, FORM = "https://nigeria.knowlesti.com", "https://nigeria.knowlesti.com/contact/", 11887


def sub1(old, new, n=1):
    global out
    assert out.count(old) == n, (out.count(old), old[:120])
    out = out.replace(old, new)


def ic(paths, size=20, sw=1.9):
    return (f'<svg viewBox="0 0 24 24" width="{size}" height="{size}" fill="none" stroke="currentColor" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{paths}</svg>')


I = {
    "book": '<path d="M4 19.5V5a2 2 0 0 1 2-2h14v15H6a2 2 0 0 0-2 2zM8 7h8M8 11h6"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "screen": '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "bolt": '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
    "shield": '<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/>',
    "sliders": '<path d="M4 6h10M18 6h2M4 12h4M12 12h8M4 18h12"/><circle cx="16" cy="6" r="2"/><circle cx="10" cy="12" r="2"/><circle cx="18" cy="18" r="2"/>',
    "chat": '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20.5l1.4-4.9A8 8 0 1 1 21 12z"/><path d="M8.5 11h.01M12 11h.01M15.5 11h.01"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6.5 8.5 6.5 8.5-6.5"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/>',
    "award": '<circle cx="12" cy="9" r="6"/><path d="m8.5 13.8-1.5 7.2 5-3 5 3-1.5-7.2"/>',
}

# ---- 1 · hero: search out, facts row (Qatar Option A) in place of the chip row
a = out.index('<div class="mlt-hs">')
b = out.index('</div></div>\n', a) + len('</div></div>\n')
assert out[a:b].count('id="mlt-hq"') == 1 and 'id="mlt-hsug"' in out[a:b]
out = out[:a] + out[b:]
c = out.index('<ul class="mlt-hmC">')
d = out.index("</ul>", c) + len("</ul>")
FACTS = [("book", "<b>231</b> talks in 8 areas"), ("clock", "<b>60</b>-minute talks, longer on request"),
         ("screen", "Onsite or live online"), ("pin", "<b>34</b> cities across Nigeria")]
out = out[:c] + '<ul class="mlt-hfacts">' + "".join(f"<li>{ic(I[k], 20, 1.9)}<span>{t}</span></li>" for k, t in FACTS) + "</ul>" + out[d:]
sub1("\nvar sug=document.getElementById('mlt-hsug'),", "\nif(!hq)return;   /* the hero search was removed (Tweaks 5 follow-up) */\nvar sug=document.getElementById('mlt-hsug'),")

# ---- 2 · the "#mlt-enquire" links come back from /contact/
NEWTAB = f'href="{CONTACT}" target="_blank" rel="noopener"'
sub1(f'<a class="mlt-btn mlt-btn--line" {NEWTAB}>Help Me Choose a Talk</a>', '<a class="mlt-btn mlt-btn--line" href="#mlt-enquire">Help Me Choose a Talk</a>')
sub1(f'<a class="mlt-hx__card mlt-box" {NEWTAB}>', '<a class="mlt-hx__card mlt-box" href="#mlt-enquire">', 2)
sub1(f"if(o.k==='ask'){{window.open('{CONTACT}','_blank','noopener');return;}}", "if(o.k==='ask'){go(document.getElementById('mlt-enquire'));return;}")
assert CONTACT not in out

# ---- 3 · Get in Touch (Qatar's, in theme A) in its own shortcode widget; the script in a third widget
BADGES = [("bolt", "#8F6400", "Fast Response"), ("shield", "#0B7A70", "No Obligation"), ("sliders", "#4A4FC7", "Tailored Solutions")]
STEPS = ["Tell us your goals", "We suggest topics", "Book your lunch session"]
TILES = [("mail", "Email us", '<a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a>'),
         ("globe", "Visit our website", f'<a href="{NG}/" target="_blank" rel="noopener">nigeria.knowlesti.com</a>')]
ENQ = f"""<section id="mlt-enquire" class="mlt-section mlt-enquire mlt-panel mlt-panel--sand"><div class="mlt-wrap mlt-enq__grid">
<div class="mlt-box mlt-ecard"><p class="mlt-eyebrow">Plan your lunch talk</p><h2 class="mlt-h2 mlt-h2--xl">Get in Touch</h2>
<ul class="mlt-benefits">{"".join(f'<li style="--tone:{t}">{ic(I[k], 20, 1.8)}{n}</li>' for k, t, n in BADGES)}</ul>
<p class="mlt-ecard__lead">Tell us about your team, your goals and your dates — we’ll reply within 1&nbsp;working day with topics that fit.</p>
<div class="mlt-form">[forminator_form id="{FORM}"]</div>
<p class="mlt-note">We use your details only to respond to this enquiry.</p></div>
<aside class="mlt-es" aria-label="Contact details"><div class="mlt-es__top"><span class="mlt-es__chat">{ic(I["chat"], 26, 1.9)}</span><h3>We’re Here to Help</h3>
<p>Tell us who’s attending and how much time you have. We’ll suggest topics that fit your team’s goals and schedule.</p>
<p class="mlt-es__reply">{ic(I["clock"], 16, 2)}We reply within 1 working day</p></div>
<div class="mlt-es__body"><ul class="mlt-es__tiles">{"".join(f'<li><span class="mlt-es__ic">{ic(I[k], 20, 1.9)}</span><span><small>{lab}</small>{lnk}</span></li>' for k, lab, lnk in TILES)}</ul>
<div class="mlt-es__steps"><p class="mlt-es__h">What happens next</p><ol>{"".join(f'<li><span>{i}</span>{t}</li>' for i, t in enumerate(STEPS, 1))}</ol></div>
<p class="mlt-es__trust">{ic(I["award"], 16, 2)}<span><b>231</b> lunch talks · <b>8</b> topic areas</span></p></div>
<p class="mlt-es__motto">Empowering Potential. Elevating Performance.</p></aside>
</div></section>"""
k = out.index("</div>\n<script>")
out = (out[:k] + "</div>\n<!--kti:el:shortcode-->\n<div class=\"mlt-page\">\n" + ENQ + "\n</div>\n<!--kti:el:html-->\n<div class=\"mlt-page\">\n</div>\n<script>"
       + out[k + len("</div>\n<script>"):])

CSS = """
/* Tweaks 5 follow-up (2026-12-16): the hero facts row in place of the search (Qatar Option A) */
.mlt-page ul.mlt-hfacts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px 28px;max-width:560px;margin:28px 0 0;padding:24px 0 0;border-top:1px solid rgba(255,255,255,.18);list-style:none}
.mlt-page .mlt-hfacts li{display:flex;align-items:center;gap:12px;margin:0;font-size:15px;line-height:1.4;color:#E9EBF4}
.mlt-page .mlt-hfacts svg{flex:none;color:#FFC043}
.mlt-page .mlt-hfacts b{font:800 18px/1 var(--hf);color:#FFC043}
@container (max-width:560px){.mlt-page ul.mlt-hfacts{grid-template-columns:minmax(0,1fr);gap:12px;margin-top:22px;padding-top:20px}}
/* Get in Touch (Qatar's section and side card, in theme A) */
.mlt-page ul.mlt-benefits{display:flex;flex-wrap:wrap;gap:10px 24px;margin:12px 0 18px;padding:0;list-style:none}
.mlt-page .mlt-benefits li{display:flex;align-items:center;gap:8px;margin:0;font-weight:600;font-size:15px;color:var(--navy)}
.mlt-page .mlt-benefits svg{flex:none;color:var(--tone)}
.mlt-page .mlt-ecard>.mlt-eyebrow{margin:0 0 8px}
.mlt-page aside.mlt-es{display:flex;flex-direction:column;min-width:0;overflow:hidden;border:1px solid var(--line);border-radius:var(--r);background:#fff;box-shadow:var(--sh)}
.mlt-page .mlt-es__top{padding:26px 30px 24px;background:radial-gradient(70% 90% at 100% 0,rgba(200,70,27,.28),transparent 70%),linear-gradient(135deg,var(--navy),var(--deep));color:#fff}
.mlt-page .mlt-es__chat{display:grid;place-items:center;width:48px;height:48px;margin-bottom:12px;border-radius:14px;background:#fff;color:var(--orange)}
.mlt-page .mlt-es__top h3{margin:0;font:800 clamp(24px,2.6cqi,30px)/1.15 var(--hf);letter-spacing:-.03em;color:#fff!important}
.mlt-page .mlt-es__top>p{margin:10px 0 16px;font-size:16px;line-height:1.55;color:#E6E8F2}
.mlt-page .mlt-es__top p.mlt-es__reply{display:inline-flex;align-items:center;gap:8px;margin:0;padding:6px 14px;border-radius:999px;background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.26);font:600 14px/1.3 var(--bf);color:#fff}
.mlt-page .mlt-es__reply svg{color:#FFC043}
.mlt-page .mlt-es__body{flex:1;display:flex;flex-direction:column;padding:20px 30px 0}
.mlt-page ul.mlt-es__tiles{display:grid;gap:8px;margin:0;padding:0;list-style:none}
.mlt-page .mlt-es__tiles li{display:flex;align-items:center;gap:12px;margin:0;padding:9px 12px;border:1px solid var(--line);border-radius:14px;background:#fff;transition:border-color .2s var(--ease),background-color .2s var(--ease)}
.mlt-page .mlt-es__tiles li:hover{border-color:#EBCDBE;background:#FFFAF6}
.mlt-page .mlt-es__ic{display:grid;place-items:center;flex:none;width:38px;height:38px;border-radius:11px;background:#FDEEE3;color:#B93E14}
.mlt-page .mlt-es__tiles small{display:block;font:700 12px/1.2 var(--bf);letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
.mlt-page .mlt-es__tiles a{font:600 16px/1.3 var(--bf);color:var(--navy);overflow-wrap:anywhere;text-decoration:none}
.mlt-page .mlt-es__tiles a:hover{color:#B93E14}
.mlt-page .mlt-es__steps{margin-top:auto;padding-top:22px}
.mlt-page .mlt-es__h{margin:0 0 16px;font:800 13px/1.2 var(--hf);letter-spacing:.14em;text-transform:uppercase;color:#B93E14!important}
.mlt-page .mlt-es__steps ol{position:relative;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:0;padding:0;list-style:none}
.mlt-page .mlt-es__steps ol::before{content:"";position:absolute;left:16.6%;right:16.6%;top:17px;border-top:2px dashed #EBCDBE}
.mlt-page .mlt-es__steps li{position:relative;display:flex;flex-direction:column;align-items:center;gap:10px;margin:0;text-align:center;font:600 14px/1.3 var(--bf);color:var(--navy)}
.mlt-page .mlt-es__steps li span{display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:var(--orange);color:#fff;font:800 15px/1 var(--hf);box-shadow:0 0 0 5px #fff}
.mlt-page .mlt-es__body p.mlt-es__trust{display:flex;align-items:center;justify-content:center;gap:8px;margin:auto 0 0;padding:16px 0;font-size:14px;color:var(--muted)}
.mlt-page .mlt-es__trust svg{flex:none;color:#B93E14}
.mlt-page .mlt-es__trust b{font-weight:700;color:var(--navy)}
.mlt-page .mlt-es__motto{margin:0;padding:14px 20px;background:#FDEEE3;text-align:center;font:700 16px/1.3 var(--hf);color:#B93E14}
@container (max-width:960px){.mlt-page .mlt-es__steps{margin-top:0}}
@container (max-width:480px){.mlt-page .mlt-es__top{padding:24px 20px}.mlt-page .mlt-es__body{padding:20px 20px 0}
.mlt-page .mlt-es__steps ol{grid-template-columns:minmax(0,1fr);gap:14px}.mlt-page .mlt-es__steps ol::before{display:none}
.mlt-page .mlt-es__steps li{flex-direction:row;text-align:left}}
"""
i = out.index("</style>")
out = out[:i] + CSS + out[i:]

assert out.count('id="mlt-enquire"') == 1 and out.count(f'[forminator_form id="{FORM}"]') == 1
assert 'id="mlt-hq"' not in out and out.count("<h1") == 1
parts = out.split("<!--kti:el:shortcode-->")
assert len(parts) == 2 and "<!--kti:el:html-->" in parts[1]
open(OUT, "w", encoding="utf-8").write(out)
print("bytes", len(out.encode()))
