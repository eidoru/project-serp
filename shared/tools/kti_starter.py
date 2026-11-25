"""The shared core of the starter builders (products/<product>/tools/starter-build.py), Stage 2.

A new site's build-page.py starts as a copy of its product's starter. The starter keeps only the look and the words of
its page; this module holds what every page needs, with the known theme fixes built in
(shared/rules/design-rules.md, customized-checklist.md → Styling rules, DESIGN.md build notes):
  * full width: the theme's sidebar, row width and column padding are neutralised for the page (U2, U3)
  * the theme's list reset beats single classes → every list rule is written `.x-page .x-…` (and list-margins.py)
  * Avada's `.post-content h2` beats a bare class → headings are scoped `.x-page .x-h2`
  * blockquote reset (Avada styles blockquotes), box-sizing, figure margin
  * no `url(data:…)` inside style="" (WordPress strips it): images only in <style> or <img>/<source>
  * photos hidden and not downloaded on phones ≤767px (D11, via <picture> + a 1×1 GIF)
  * FAQs: <details name=…> exclusive, all closed on load (D7); smooth same-page scrolling (D6)
  * card hover: a 3px lift with a shadow in the card's colour, smooth on link cards too (D4, D4a)
Written 2026-11-21 (shared/archive/RESTRUCTURE-PLAN.md D6). The four older builders keep their own CSS (so their pages don't change).
"""
import html as _html
import re

import kti_build as kb


def base_css(x, vars_, rot, fonts=("Inter", "Inter")):
    """The base CSS for the page wrapper `.{x}-page`. vars_ / rot come from DESIGN.md → Build values."""
    body, head = fonts
    colours = "".join(f".{x}-page .c-{k}{{--c:var(--{k})}}" for k in rot)
    return f"""
body:has(.{x}-page) #sidebar{{display:none!important}}
body:has(.{x}-page) #content{{width:100%!important;max-width:none!important;float:none!important;margin:0!important}}
body:has(.{x}-page) #main>.fusion-row,.fusion-fullwidth:has(.{x}-page),.fusion-fullwidth:has(.{x}-page) .fusion-builder-row{{max-width:none!important;width:100%!important;margin-left:0!important;margin-right:0!important;padding-left:0!important;padding-right:0!important}}
.fusion-layout-column:has(.{x}-page),.fusion-layout-column:has(.{x}-page)>.fusion-column-wrapper{{margin:0!important;padding:0!important;width:100%!important}}
.{x}-page{{{kb.css_vars(vars_)}--bf:'{body}',system-ui,sans-serif;--hf:'{head}',system-ui,sans-serif;font-family:var(--bf);color:var(--ink,#3d4a4f);font-size:16px;line-height:1.6;container-type:inline-size;scroll-behavior:smooth}}
.{x}-page *,.{x}-page *::before,.{x}-page *::after{{box-sizing:border-box}}
.{x}-page h1,.{x}-page h2,.{x}-page h3,.{x}-page h4{{font-family:var(--hf)!important;color:var(--n,#111);margin:0;padding:0;line-height:1.2;text-transform:none;font-weight:700}}
.{x}-page p{{margin:0 0 12px}}
.{x}-page p:last-child{{margin-bottom:0}}
.{x}-page ul,.{x}-page ol{{margin:0;padding:0;list-style:none}}
.{x}-page li{{margin:0}}
.{x}-page a{{text-decoration:none}}
.{x}-page svg{{display:block}}
.{x}-page img{{max-width:100%;border:0}}
.{x}-page figure{{margin:0}}
.{x}-page blockquote{{background:transparent!important;border:0!important;margin:0!important;padding:0!important;box-shadow:none!important;quotes:none;font-size:inherit}}
.{x}-page blockquote::before,.{x}-page blockquote::after{{content:none!important}}
{colours}
.{x}-page .{x}-section{{position:relative;padding:var(--pad,24px) 0}}
.{x}-page .{x}-wrap{{max-width:1200px;margin:0 auto;padding:0 32px}}
.{x}-page .{x}-eyebrow{{font-size:12px;font-weight:600;letter-spacing:.2em;text-transform:uppercase;margin:0 0 10px}}
.{x}-page .{x}-h2{{font-size:clamp(26px,3.2cqi,40px)!important;line-height:1.15;margin-bottom:12px}}
.{x}-page .{x}-intro{{font-size:17px;max-width:68ch}}
.{x}-page .{x}-grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:20px;margin-top:24px}}
.{x}-page .{x}-card{{background:#fff;border-radius:14px;padding:22px;box-shadow:0 1px 3px rgba(0,0,0,.08)}}
.{x}-page .{x}-hover{{transition:transform .25s ease,box-shadow .25s ease}}
.{x}-page .{x}-hover:hover{{transform:translateY(-3px);box-shadow:0 16px 30px -14px color-mix(in srgb,var(--c,#888) 60%,transparent)}}
.{x}-page .{x}-btn{{display:inline-flex;align-items:center;gap:8px;padding:12px 22px;border-radius:8px;font-weight:600;background:var(--c,#333);color:#fff}}
.{x}-page .{x}-img{{border-radius:14px;overflow:hidden}}
.{x}-page .{x}-faq{{background:#fff;border-radius:10px;margin:0 0 10px;border:1px solid rgba(0,0,0,.08)}}
.{x}-page .{x}-faq summary{{display:flex;align-items:center;min-height:64px;padding:12px 18px;cursor:pointer;font-weight:600;list-style:none}}
.{x}-page .{x}-faq summary::-webkit-details-marker{{display:none}}
.{x}-page .{x}-faq__a{{padding:0 18px 16px}}
@container (max-width:767px){{.{x}-page .{x}-lowhide{{display:none}}.{x}-page .{x}-wrap{{padding:0 18px}}}}
@media (prefers-reduced-motion:reduce){{.{x}-page .{x}-hover{{transition:none}}.{x}-page .{x}-hover:hover{{transform:none}}}}
"""


def base_js(x):
    return ("<script>\n(function(){var root=document.querySelector('." + x + "-page');if(!root)return;\n"
            "root.addEventListener('click',function(e){var a=e.target.closest('a[href^=\"#" + x + "-\"]');if(!a)return;"
            "var t=document.getElementById(a.getAttribute('href').slice(1));if(!t)return;e.preventDefault();"
            "t.scrollIntoView({behavior:'smooth',block:'start'});});\n"
            "var faqs=root.querySelectorAll('details." + x + "-faq');faqs.forEach(function(d){d.open=false;"
            "d.addEventListener('toggle',function(){if(d.open)faqs.forEach(function(o){if(o!==d&&o.open)o.open=false;});});});\n"
            "})();\n</script>")


def esc(s):
    return _html.escape(s, quote=False)


def head(x, label, h2, intro=None, level="h2"):
    eb = f'<p class="{x}-eyebrow">{label}</p>' if label else ""        # no label: no eyebrow (Customized hero, design rule U23)
    s = f'{eb}<{level} class="{x}-{level}">{h2}</{level}>'
    return s + (f'<p class="{x}-intro">{intro}</p>' if intro else "")


def img(x, up, slot, photo, ratio=None, hero=False, pos="center"):
    """photo = (path under uploads, media ID, width, height, alt). alt "" = a stand-in (data-standin), else final (data-media)."""
    src, mid, w, h, alt = photo
    tag = f'alt="{esc(alt)}" data-media="{mid}"' if alt else f'alt="" data-standin="{mid}"'
    load = 'fetchpriority="high" decoding="async"' if hero else 'loading="lazy" decoding="async"'
    st = f' style="aspect-ratio:{ratio}"' if ratio else ""
    return (f'<figure class="{x}-img {x}-lowhide" data-img="{slot}"{st}><picture>'
            f'<source media="(max-width:767px)" srcset="{kb.GIF}">'
            f'<img src="{up}{src}" {tag} width="{w}" height="{h}" {load} '
            f'style="width:100%;height:100%;object-fit:cover;object-position:{pos}"></picture></figure>')


def faq(x, n, q, a):
    return (f'<details class="{x}-faq" name="{x}-faq"><summary><b>{n}.&nbsp;</b><span>{esc(q)}</span></summary>'
            f'<div class="{x}-faq__a"><p>{esc(a)}</p></div></details>')


def write_page(out, x, css, sections, js, fonts_link=""):
    """Join the page, run the same guards as shared/tools/check-page.py, and write it."""
    if "@@" in css:
        raise ValueError("an @@mark is left in the CSS")
    page = (fonts_link + f"<style>{css.strip()}</style>\n<div class=\"{x}-page\">\n" + "\n".join(sections)
            + "\n</div>\n" + js + "\n")
    assert page.count("<h1") == 1, "exactly one H1"
    assert len(re.findall(r"<details\b", page)) == 10, "exactly 10 FAQs"
    assert not re.search(r'style="[^"]*url\(\s*["\']?data:', page), "url(data:) inside style=\"\""
    assert not re.search(r"\[(Country|Course|Cities|City)\]|\bTBD\b|Lorem|undefined", page), "placeholder text left"
    ids = re.findall(r'\sid="([^"]+)"', page)
    assert len(ids) == len(set(ids)), "duplicate ids"
    open(out, "w", encoding="utf-8").write(page)
    return len(page.encode())
