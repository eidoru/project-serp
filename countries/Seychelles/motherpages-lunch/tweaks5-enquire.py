#!/usr/bin/env python3
"""Seychelles lunch mother page, Tweaks 5 follow-up (2026-12-16): draft 15384 as saved (sha 0c3ab149a50a49b3 = the output of
from-czech.py, no change since) → the hero without its search, and Qatar's Get in Touch section with form 15051.

The user: *"Remove the search bar on the hero, since the adjacent section has a search bar. Include the enquiry section.
Steal from Qatar"*.
- Hero: the search field and its suggestions go (markup and script); the library's search stays.
- Get in Touch: Qatar live 79516's section as signed off (eyebrow, H2, three badges, the form, the note; side card Option B:
  a dark head with the reply pill, contact tiles, "What happens next" across, a trust line, the motto strip), read from the
  public page 2026-12-16. Its classes are renamed `mlt-gt…` (Qatar's `.mlt-help` is this page's help-cards section), its
  colours are Seychelles theme A (flat: the head plum, no gradient), and its words are Seychelles' own: no phone tile (the
  site publishes no number: DOMAIN.md → Contact details), no "1,000+ satisfied clients" (not published here), the site's
  own domain. The form is Seychelles' lunch form 15051 in an Elementor shortcode widget (HTML · shortcode · HTML, as Czech
  Republic live 86). The family's form CSS and dial-code script were already in the page (kept by from-czech.py).
- Every enquiry link (hero "Help Me Choose a Talk", help cards 1 and 3) goes to `#mlt-enquire` again, in the page.

Input: shared/tools/.bridge/out/seychelles-motherpages-lunch-t5.html (the saved draft). Output:
shared/tools/.bridge/out/seychelles-motherpages-lunch-t5b.html, saved by kti.elPut(15384, …, {expectSha, formId: 15051}).
A record of this save, not a builder.

  python3 -I countries/Seychelles/motherpages-lunch/tweaks5-enquire.py
"""
import hashlib
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
SRC = os.path.join(R, "shared/tools/.bridge/out/seychelles-motherpages-lunch-t5.html")
OUT = os.path.join(R, "shared/tools/.bridge/out/seychelles-motherpages-lunch-t5b.html")
out = open(SRC, encoding="utf-8").read()
assert hashlib.sha256(out.encode()).hexdigest()[:16] == "0c3ab149a50a49b3"
SC, CONTACT, FORM = "https://seychelles.knowlesti.com", "https://seychelles.knowlesti.com/contact/", 15051


def sub1(old, new, n=1):
    global out
    assert out.count(old) == n, (out.count(old), old[:120])
    out = out.replace(old, new)


# ---- 1 · the hero search out (markup + its script; the library search stays)
out, k = re.subn(r'<div class="mlt-hs"><form class="mlt-hsearch".*?</div></div>\n(?=<div class="mlt-btns">)', "", out, flags=re.S)
assert k == 1
a = out.index("/* hero search suggestions", out.index("<script>"))   # (the CSS has a comment of the same name)
b = out.index("})();\n(function(){\n/* the phone's dial code", a)
i_esc = out.index("function esc(", a)
ESC = out[i_esc:out.index("\n", i_esc) + 1]          # the library's cards use esc() too: kept (a hoisted declaration)
assert ESC.startswith("function esc(s){") and ESC.endswith("[c];});}\n")
out = out[:a] + "/* esc(): kept from the hero search (removed 2026-12-16), the library's cards use it */\n" + ESC + out[b:]
sub1("var top=document.getElementById('mlt-topics'),hq=document.getElementById('mlt-hq');",
     "var top=document.getElementById('mlt-topics');")
assert "mlt-hq" not in out and "mlt-hsug" not in out and not re.search(r"\bhq\b", out[out.index("<script>"):])

# ---- 2 · enquiry links back in the page
NEWTAB = f'href="{CONTACT}" target="_blank" rel="noopener"'
assert out.count(NEWTAB) == 3, out.count(NEWTAB)
out = out.replace(NEWTAB, 'href="#mlt-enquire"')

# ---- 3 · Get in Touch (Qatar's section, Seychelles' words and colours), its own shortcode widget
def ic(paths, size=20, sw=1.9):
    return (f'<svg viewBox="0 0 24 24" width="{size}" height="{size}" fill="none" stroke="currentColor" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{paths}</svg>')


I = {"bolt": '<path d="M13 2 4 14h7l-1 8 9-12h-7l1-8z"/>',
     "shield": '<path d="M12 3 5 6v5c0 4.5 3 8.2 7 10 4-1.8 7-5.5 7-10V6l-7-3z"/><path d="m9 12 2 2 4-4"/>',
     "sliders": '<path d="M4 6h10M18 6h2M4 12h4M12 12h8M4 18h12M20 18h0"/><circle cx="16" cy="6" r="2"/><circle cx="10" cy="12" r="2"/><circle cx="18" cy="18" r="2"/>',
     "chat": '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/><path d="M8.5 11h.01M12 11h.01M15.5 11h.01"/>',
     "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
     "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
     "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
     "award": '<circle cx="12" cy="9" r="6"/><path d="m8.5 13.8-1.5 7.2 5-3 5 3-1.5-7.2"/>'}
BADGES = [("bolt", "#965400", "Fast Response"), ("shield", "#2A7348", "No Obligation"), ("sliders", "#4A4FC7", "Tailored Solutions")]
NEXT = ["Tell us your goals", "We suggest topics", "Book your lunch session"]
TILES = [("mail", "Email us", '<a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a>'),
         ("globe", "Visit our website", f'<a href="{SC}/" target="_blank" rel="noopener">seychelles.knowlesti.com</a>')]
SECTION = f"""<section id="mlt-enquire" class="mlt-section mlt-enquire mlt-gtq"><div class="mlt-wrap mlt-gt"><div class="mlt-gt__main"><p class="mlt-eyebrow">Plan your lunch talk</p><h2 class="mlt-h2">Get in Touch</h2>
<ul class="mlt-gt__badges">{"".join(f'<li style="--tone:{c}">{ic(I[i], 20, 1.8)}{t}</li>' for i, c, t in BADGES)}</ul>
<div class="mlt-form">[forminator_form id="{FORM}"]</div><p class="mlt-gt__note">We use your details only to respond to this enquiry.</p></div>
<aside class="mlt-gt__side" aria-label="Contact details"><div class="mlt-gt__top"><span class="mlt-gt__ic">{ic(I["chat"], 26, 1.9)}</span><h3>We’re Here to Help</h3>
<p>Tell us who’s attending and how much time you have. We’ll suggest topics that fit your team’s goals and schedule.</p><p class="mlt-gt__reply">{ic(I["clock"], 16, 2)}We reply within 1 business day</p></div>
<div class="mlt-gt__body"><ul class="mlt-gt__tiles">{"".join(f'<li><span class="mlt-gt__tic">{ic(I[i], 20, 1.9)}</span><span><small>{lab}</small>{a}</span></li>' for i, lab, a in TILES)}</ul>
<div class="mlt-gt__steps"><p class="mlt-gt__nh">What happens next</p><ol>{"".join(f'<li><span>{n}</span>{t}</li>' for n, t in enumerate(NEXT, 1))}</ol></div>
<p class="mlt-gt__trust">{ic(I["award"], 16, 2)}<span><b>232</b> lunch talks · <b>8</b> topic areas</span></p></div><p class="mlt-gt__motto">Empowering Potential. Elevating Performance.</p></aside></div></section>"""
i = out.index("<script>")
assert out[:i].endswith("</section>\n</div>\n"), repr(out[i - 40:i])
out = out[:i] + f'<!--kti:el:shortcode-->\n<div class="mlt-page">\n{SECTION}\n</div>\n<!--kti:el:html-->\n<div class="mlt-page">\n</div>\n' + out[i:]

CSS = """
/* Get in Touch (Tweaks 5 follow-up, 2026-12-16, user: "Include the enquiry section. Steal from Qatar"): Qatar live 79516's
   section (side card Option B) in theme A, flat; classes mlt-gt… (Qatar's .mlt-help is this page's help cards) */
.mlt-page .mlt-gtq{--wine:#B12F67;background:#FCF7F2;padding:72px 0}
.mlt-page .mlt-gt{display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);gap:64px;align-items:stretch}
.mlt-page .mlt-gt__main .mlt-h2{margin:0}
.mlt-page ul.mlt-gt__badges{display:flex;flex-wrap:wrap;gap:12px 26px;margin:16px 0 28px;padding:0;list-style:none}
.mlt-page .mlt-gt__badges li{display:flex;align-items:center;gap:8px;margin:0;font-weight:600;font-size:15px;color:var(--navy)}
.mlt-page .mlt-gt__badges svg{color:var(--tone)}
.mlt-page .mlt-gt__note{margin:12px 0 0;font-size:14px;color:var(--muted)}
.mlt-page .mlt-gt__side{display:flex;flex-direction:column;padding:0;overflow:hidden;border:1px solid var(--line);border-radius:var(--r);background:#fff;box-shadow:var(--sh)}
.mlt-page .mlt-gt__top{padding:26px 30px 24px;background:var(--navy);color:#fff}
.mlt-page .mlt-gt__ic{display:grid;place-items:center;width:48px;height:48px;margin-bottom:12px;border-radius:15px;background:#fff;color:var(--wine)}
.mlt-page .mlt-gt__top h3{margin:0;font:800 clamp(24px,2.6cqi,30px)/1.15 var(--hf);letter-spacing:-.035em;color:#fff!important}
.mlt-page .mlt-gt__top>p{margin:10px 0 16px;font-size:16px;color:#EBD7E0}
.mlt-page .mlt-gt__top p.mlt-gt__reply{display:inline-flex;align-items:center;gap:8px;margin:0;padding:6px 14px;border-radius:999px;background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.28);font:600 14px/1.3 var(--bf);color:#fff}
.mlt-page .mlt-gt__reply svg{color:#FFB547}
.mlt-page .mlt-gt__body{flex:1;display:flex;flex-direction:column;padding:20px 30px 0}
.mlt-page ul.mlt-gt__tiles{display:grid;gap:8px;margin:0;padding:0;list-style:none}
.mlt-page .mlt-gt__tiles li{display:flex;align-items:center;gap:12px;margin:0;padding:9px 12px;border:1px solid var(--line);border-radius:14px;background:#fff;transition:border-color .2s var(--ease),background-color .2s var(--ease)}
.mlt-page .mlt-gt__tiles li:hover{border-color:#E5CCD8;background:#FDF9FA}
.mlt-page .mlt-gt__tic{display:grid;place-items:center;flex:none;width:38px;height:38px;border-radius:11px;background:#F8E9EF;color:var(--wine)}
.mlt-page .mlt-gt__tiles small{display:block;font:700 12px/1.2 var(--bf);letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
.mlt-page .mlt-gt__tiles a{font:600 16px/1.3 var(--bf);color:var(--navy);text-decoration:none;overflow-wrap:anywhere}
.mlt-page .mlt-gt__steps{margin-top:auto;padding-top:20px}
.mlt-page .mlt-gt__nh{margin:0 0 16px;font:800 13px/1.2 var(--hf);letter-spacing:.14em;text-transform:uppercase;color:#A12A5D!important}
.mlt-page .mlt-gt__steps ol{position:relative;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:0;padding:0;list-style:none}
.mlt-page .mlt-gt__steps ol::before{content:"";position:absolute;left:16.6%;right:16.6%;top:17px;border-top:2px dashed #E5CCD8}
.mlt-page .mlt-gt__steps li{position:relative;display:flex;flex-direction:column;align-items:center;gap:10px;margin:0;text-align:center;font:600 14px/1.3 var(--bf);color:var(--navy)}
.mlt-page .mlt-gt__steps li span{display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:var(--wine);color:#fff;font:800 15px/1 var(--hf);box-shadow:0 0 0 5px #fff}
.mlt-page .mlt-gt__body p.mlt-gt__trust{display:flex;align-items:center;justify-content:center;gap:8px;margin:auto 0 0;padding:16px 0;font-size:14px;color:var(--muted)}
.mlt-page .mlt-gt__trust svg{flex:none;color:var(--wine)}
.mlt-page .mlt-gt__trust b{font-weight:700;color:var(--navy)}
.mlt-page .mlt-gt__motto{margin:0;padding:14px 20px;background:#F8E9EF;text-align:center;font:700 16px/1.3 var(--hf);color:#A12A5D}
@container (max-width:1150px){.mlt-page .mlt-gt{gap:40px}.mlt-page .mlt-gt__top{padding:24px 26px}.mlt-page .mlt-gt__body{padding:20px 26px 0}}
@container (max-width:960px){.mlt-page .mlt-gt{grid-template-columns:minmax(0,1fr)}.mlt-page .mlt-gt__steps{margin-top:0}}
@container (max-width:767px){.mlt-page .mlt-gtq{padding:48px 0}}
@container (max-width:480px){.mlt-page .mlt-gt__top{padding:24px 20px}.mlt-page .mlt-gt__body{padding:20px 20px 0}
 .mlt-page .mlt-gt__steps ol{grid-template-columns:minmax(0,1fr);gap:14px}.mlt-page .mlt-gt__steps ol::before{display:none}
 .mlt-page .mlt-gt__steps li{flex-direction:row;text-align:left}}
"""
i = out.index("</style>")
out = out[:i] + CSS + out[i:]
assert "gradient" not in CSS and out.count("<h1") == 1 and out.count("[forminator_form") == 1
assert 'href="#mlt-enquire"' in out and CONTACT not in out
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w", encoding="utf-8").write(out)
print("bytes", len(out.encode()), "sha", hashlib.sha256(out.encode()).hexdigest()[:16])
