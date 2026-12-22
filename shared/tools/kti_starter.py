"""The shared core of the starter builders (products/<product>/starter.py), Stage 2.

A new site's build-page.py starts as a copy of its product's starter. The starter keeps only the look and the words of
its page; this module holds what every page needs, with the known theme fixes built in
(shared/rules/core/design.md, shared/rules/child-pages/rules.md, DESIGN.md build notes):
  * full width: the theme's sidebar, row width and column padding are neutralised for the page (U2, U3)
  * the theme's list reset beats single classes → every list rule is written `.x-page .x-…` (and list-margins.py)
  * Avada's `.post-content h2` beats a bare class → headings are scoped `.x-page .x-h2`
  * blockquote reset (Avada styles blockquotes), box-sizing, figure margin
  * no `url(data:…)` inside style="" (WordPress strips it): images only in <style> or <img>/<source>
  * photos hidden and not downloaded on phones ≤767px (D11, via <picture> + a 1×1 GIF)
  * FAQs: <details name=…> exclusive, all closed on load (D7); smooth same-page scrolling (D6)
  * card hover: a 3px lift with a shadow in the card's colour (`--tone`), smooth on link cards too (D4, D4a)
  * the theme's footer, title bar and first-featured-image slideshow hidden for the page (a lost page option can't show them)
  * the global KTI footer (shared/rules/core/footer.md) and the country's one map (kti_build.country_map), the same markup on
    every product: footer() / footer_css() and map_css()
Finished builders keep their own CSS: pages are never rebuilt
from a builder after their first save (shared/pipeline.md → Saving).
"""
import html as _html
import re

import kti_build as kb


def base_css(x, vars_, rot, fonts=("Inter", "Inter")):
    """The base CSS for the page wrapper `.{x}-page`. vars_ / rot come from DESIGN.md → Build values."""
    body, head = fonts
    colours = "".join(f".{x}-page .c-{k}{{--tone:var(--{k})}}" for k in rot)   # --tone, not --c: a palette may have a key "c"
    return f"""
body:has(.{x}-page) #sidebar,body:has(.{x}-page) .fusion-footer,body:has(.{x}-page) .avada-page-titlebar-wrapper,body:has(.{x}-page) .fusion-page-title-bar,body:has(.{x}-page) .post-slideshow{{display:none!important}}
body:has(.{x}-page) #content{{width:100%!important;max-width:none!important;float:none!important;margin:0!important}}
body:has(.{x}-page) #main>.fusion-row,.fusion-fullwidth:has(.{x}-page),.fusion-fullwidth:has(.{x}-page) .fusion-builder-row{{max-width:none!important;width:100%!important;margin-left:0!important;margin-right:0!important;padding-left:0!important;padding-right:0!important}}
.fusion-layout-column:has(.{x}-page),.fusion-layout-column:has(.{x}-page)>.fusion-column-wrapper{{margin:0!important;padding:0!important;width:100%!important}}
.elementor-widget:has(>.elementor-widget-container>.{x}-page),.elementor-widget:has(>.{x}-page){{width:100%}}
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
.{x}-page .{x}-hover:hover{{transform:translateY(-3px);box-shadow:0 16px 30px -14px color-mix(in srgb,var(--tone,#888) 60%,transparent)}}
.{x}-page .{x}-btn{{display:inline-flex;align-items:center;gap:8px;padding:12px 22px;border-radius:8px;font-weight:600;background:var(--tone,#333);color:#fff}}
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


STAND = ("", 0, 1600, 900)          # a photo slot whose stand-in isn't chosen yet (mother pages: no alt)


def open_items(page, *maps):
    """Print what is still to set before the page is saved: photo slots without a photo (data-standin="0") and None values."""
    n = page.count('data-standin="0"')
    marks = sorted(set(re.findall(r'data-todo="([^"]+)"', page)))
    todo = ([f"{n} photo slot(s) without a stand-in photo"] if n else []) + marks + [k for m in maps for k, v in m.items() if v is None]
    if todo:
        print("STILL TO SET before saving: " + " · ".join(todo))


# ---------------------------------------------------------------- global footer (shared/rules/core/footer.md), every product
FOOT_ICONS = {
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.5 3.8 5.5 3.8 9s-1.3 6.5-3.8 9c-2.5-2.5-3.8-5.5-3.8-9S9.5 5.5 12 3z"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>',
}
FOOT_FILLED = {
    "linkedin": '<path fill="currentColor" d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.5h4V21H3zM9.5 9.5h3.8v1.6h.1c.5-1 1.8-2 3.8-2 4 0 4.8 2.6 4.8 6V21h-4v-5.1c0-1.2 0-2.8-1.7-2.8s-2 1.3-2 2.7V21h-4z"/>',
    "facebook": '<path fill="currentColor" d="M14 8.5V6.8c0-.8.2-1.3 1.4-1.3H17V2.3c-.3 0-1.3-.1-2.5-.1-2.5 0-4.2 1.5-4.2 4.3v2H7.6v3.6h2.7V21h3.7v-8.9h2.8l.4-3.6H14z"/>',
}
YEARS = "2026&ndash;2027"     # every page, product and domain; check-page.py checks it


def footer(x, *, country, site, quick, cats, hub, contact, logo, linkedin, facebook, domain_text, spelling="UK"):
    """The global footer: 4 columns + the full-width © bar. quick / cats: [(text, url)] (footer.md lists them; the URLs
    from DOMAIN.md, every one checked for content). logo: the site's logo URL. spelling: "US" → "organizations"."""
    I = kb.icons(FOOT_ICONS, FOOT_FILLED)
    links = lambda L: "<ul>" + "".join(f"<li>{kb.ext(u, t)}</li>" for t, u in L) + "</ul>"
    org = "organizations" if spelling == "US" else "organisations"
    social = (f'<a href="{linkedin}" target="_blank" rel="noopener" aria-label="Knowles Training Institute on LinkedIn (opens in a new tab)">{I("linkedin")}</a>'
              f'<a href="{facebook}" target="_blank" rel="noopener" aria-label="Knowles Training Institute on Facebook (opens in a new tab)">{I("facebook")}</a>')
    return (f'<footer id="{x}-footer" class="{x}-footer"><div class="{x}-wrap"><div class="{x}-fgrid">'
            f'<div class="{x}-fcol"><a class="{x}-flogo" href="{site}/" target="_blank" rel="noopener" aria-label="Knowles Training Institute {country} home">'
            f'<img src="{logo}" alt="" width="54" height="54" loading="lazy" decoding="async"><span><b>KNOWLES</b><span>Training Institute {country}</span></span></a>'
            f'<p>Empowering {org} in {country} with world-class corporate training solutions that build skills, drive performance and support business growth.</p>'
            f'<h3 class="{x}-follow">Follow Us</h3><div class="{x}-social">{social}</div></div>'
            f'<div class="{x}-fcol"><h3>Quick Links</h3>{links(quick)}</div>'
            f'<div class="{x}-fcol"><h3>Course Categories</h3>{links(cats)}{kb.ext(hub, "View All Categories " + I("arrow"), x + "-more")}</div>'
            f'<div class="{x}-fcol {x}-fcontact"><h3>Contact Us</h3><ul>'
            f'<li>{I("mail")}<a href="mailto:contact@knowlesti.sg">contact@knowlesti.sg</a></li>'
            f'<li>{I("globe")}{kb.ext(site + "/", domain_text)}</li>'
            f'<li>{I("pin")}<span>Training delivered across {country}, onsite or online</span></li>'
            f'<li>{I("clock")}<span>We reply in less than 1 working day</span></li></ul>'
            f'{kb.ext(contact, "Send an Enquiry " + I("arrow"), x + "-more")}</div>'
            f'</div></div><div class="{x}-fbar">© {YEARS} Knowles Training Institute {country}. All rights reserved.</div></footer>')


FOOT_CATEGORIES = ["Leadership Training", "Communication Skills", "Customer Service", "Soft Skills", "Problem Solving",
                   "Teamwork and Collaboration", "Personal Development", "Conflict Resolution"]   # footer.md, column 3


def site_footer(x, S, cats, spelling="UK", customized=None):
    """footer() filled from DOMAIN.md (kti_build.site): hubs, Customized page (left out while it isn't published),
    contact and about, logo, social links, domain text. cats: [(name, url)] for FOOT_CATEGORIES, each URL a page with
    content or a hub tab (DOMAIN.md → Category pages and hub tabs). customized: a URL to link "Customized Training" to
    anyway (the user asked for it before the page is published)."""
    import re as _re
    site = S.url_site
    country = S.product_dir_country
    urls = lambda v: _re.findall(r"https://[^\s)`|·]+", v)
    pair = urls(S.field("contact · about"))
    contact, about = (pair + [site + "/contact-us/", site + "/about-us/"][len(pair):])[:2]
    quick = [("Home", site + "/"), ("Corporate Training Courses", S.url("corporate training courses hub")),
             ("Lunch Talks", S.url("lunch talks hub"))]
    if customized:
        quick.append(("Customized Training", customized))
    else:
      try:
        cust = S.field("customized page")
        if urls(cust) and not _re.search(r"draft|not published|missing", cust, _re.I):
            quick.append(("Customized Training", urls(cust)[0]))
      except KeyError:
        pass
    quick += [("About Us", about), ("Contact Us", contact)]
    logo = S.field("site logo")
    logo = (urls(logo) or [site + _re.search(r"/wp-content/[^\s`)]+", logo).group(0)])[0]
    social = S.field("social")
    li = next((u for u in urls(social) if "linkedin" in u), "https://www.linkedin.com/company/knowles-training-institute/")
    fb = next((u for u in urls(social) if "facebook" in u), "https://www.facebook.com/KnowlesTrainingInstitute")
    return footer(x, country=country, site=site, quick=quick, cats=cats, hub=S.url("corporate training courses hub"),
                  contact=contact, logo=logo, linkedin=li, facebook=fb, domain_text=S.field("footer domain link text"),
                  spelling=spelling)


def out_path(here):
    """Where a builder writes the page: the bridge folder (shared/tools/.bridge/out/<country>-<product>.html), never the
    repo. It is only the first paste: after the first save, the website is the only copy."""
    import os as _os
    product = _os.path.basename(_os.path.normpath(here))
    country = _os.path.basename(_os.path.dirname(_os.path.normpath(here))).lower()
    out = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), ".bridge", "out")
    _os.makedirs(out, exist_ok=True)
    return _os.path.join(out, f"{country}-{product}.html")


def footer_css(x, accent="var(--a)", accent_dark=None):
    """The footer's CSS (white, 4 columns with grey dividers, accent icons and social squares, © bar edge to edge)."""
    dark = accent_dark or f"color-mix(in srgb,{accent} 80%,#000)"
    return f"""
.{x}-page .{x}-footer{{background:#fff;padding:28px 0 0}}
.{x}-page .{x}-fgrid{{display:grid;grid-template-columns:1.25fr 1fr 1.1fr 1.2fr}}
.{x}-page .{x}-fcol{{padding:20px 26px;border-left:1px solid #E3E3E3}}
.{x}-page .{x}-fcol:first-child{{border-left:0;padding-left:0}}
.{x}-page .{x}-fcol:last-child{{padding-right:0}}
.{x}-page .{x}-fcol h3{{font-family:var(--bf)!important;font-size:18px;letter-spacing:0;margin-bottom:14px}}
.{x}-page .{x}-fcol p,.{x}-page .{x}-fcol li{{font-size:15px;color:#5A6271;line-height:1.6}}
.{x}-page .{x}-fcol li{{margin-bottom:8px}}
.{x}-page .{x}-fcol a{{color:#5A6271!important;transition:color .2s;overflow-wrap:anywhere}}
.{x}-page .{x}-fcol a:hover{{color:{accent}!important}}
.{x}-page .{x}-flogo{{display:flex;align-items:center;gap:12px;margin-bottom:16px}}
.{x}-page .{x}-flogo img{{width:54px;height:54px;object-fit:contain}}
.{x}-page .{x}-flogo b{{display:block;font-family:var(--hf);font-size:24px;letter-spacing:.04em;color:var(--n);line-height:1}}
.{x}-page .{x}-flogo span span{{display:block;font-size:11px;letter-spacing:.17em;text-transform:uppercase;color:{accent};font-weight:600;line-height:1.3;margin-top:4px}}
.{x}-page .{x}-fcol .{x}-follow{{margin:18px 0 0}}
.{x}-page .{x}-social{{display:flex;gap:10px;margin-top:10px}}
.{x}-page .{x}-fcol .{x}-social a{{width:40px;height:40px;border-radius:8px;background:{accent};color:#fff!important;display:inline-flex;align-items:center;justify-content:center;transition:background .25s,transform .25s}}
.{x}-page .{x}-fcol .{x}-social a:hover{{background:{dark};transform:translateY(-2px)}}
.{x}-page .{x}-social svg{{width:19px;height:19px}}
.{x}-page .{x}-fcol .{x}-more{{display:inline-flex;align-items:center;gap:6px;color:{accent}!important;font-weight:700;font-size:15px}}
.{x}-page .{x}-fcol .{x}-more svg{{width:16px;height:16px}}
.{x}-page .{x}-fcontact li{{display:flex;gap:12px;align-items:flex-start}}
.{x}-page .{x}-fcontact li svg{{width:20px;height:20px;color:{accent};flex:none;margin-top:2px}}
.{x}-page .{x}-fbar{{margin-top:16px;padding:16px 32px 18px;border-top:1px solid #E3E3E3;font-size:14px;color:#5A6271;text-align:center}}
@container (max-width:960px){{.{x}-page .{x}-fgrid{{grid-template-columns:1fr 1fr}}.{x}-page .{x}-fcol{{border-left:0;border-top:1px solid #E3E3E3;padding:20px 0}}}}
@container (max-width:560px){{.{x}-page .{x}-fgrid{{grid-template-columns:1fr}}}}
"""


def map_css(x, rot, land="#EEE7DC", edge="#B8A88F", text="var(--n,#1b1b2f)", halo="#fff", style=None):
    """Colours for the country map (kti_build.country_map): the same map on every product, this page's palette.
    rot: DESIGN.md → ROT (one colour per region, in order). style: map-config.json → page.style, only where a country
    decided on one fixed look (one country only); None = this page's palette."""
    st = {"land": land, "edge": edge, "edge_w": 1.3, "borders": "#fff", "borders_w": 1.1, "borders_op": .85,
          "pin": None, "pin_stroke_w": 1.3, "label": text, "label_size": 17, "label_weight": 600, "halo": halo,
          "halo_w": 4.5, "font": "var(--bf)", "shadow": "#0A3442", "shadow_op": .26, "depth": None,
          "land2": None, "reef": "#5CC6CF", "reef_w": 14, "reef_op": .35, "dists": [], **(style or {})}
    if st["pin"]:
        regions = f".{x}-page .kti-map{{--km:{st['pin']}}}"
    else:
        regions = "".join(f".{x}-page .kti-map .km-r{i + 1}{{--km:var(--{k})}}" for i, k in enumerate(rot * 3))
    phone = "" if style else f"@container (max-width:480px){{.{x}-page .kti-map .km-label{{font-size:22px}}}}\n"
    return f"""
.{x}-page .kti-map{{width:100%;height:auto;max-width:560px;margin:0 auto;overflow:visible}}
.{x}-page .kti-map .km-land{{fill:{"url(#km-grad)" if st['land2'] else st['land']};stroke:{st['edge']};stroke-width:{st['edge_w']};stroke-linejoin:round}}
.{x}-page .kti-map .km-g1{{stop-color:{st['land']}}}
.{x}-page .kti-map .km-g2{{stop-color:{st['land2'] or st['land']}}}
.{x}-page .kti-map .km-reef{{fill:none;stroke:{st['reef']};stroke-width:{st['reef_w']};stroke-linejoin:round;opacity:{st['reef_op']}}}
.{x}-page .kti-map .km-dists path{{stroke:{st['edge']};stroke-width:{st['edge_w']};stroke-linejoin:round}}
{"".join(f".{x}-page .kti-map .km-d{i}{{fill:{c}}}" for i, c in enumerate(st['dists'], 1))}
.{x}-page .kti-map .km-shadow{{fill:{st['shadow']};opacity:{st['shadow_op']}}}
.{x}-page .kti-map .km-depth{{fill:{st['depth'] or st['edge']};stroke:{st['depth'] or st['edge']};stroke-width:{st['edge_w']};stroke-linejoin:round}}
.{x}-page .kti-map .km-borders{{fill:none;stroke:{st['borders']};stroke-width:{st['borders_w']};stroke-linejoin:round;opacity:{st['borders_op']}}}
.{x}-page .kti-map .km-pin,.{x}-page .kti-map .km-dot{{fill:var(--km);stroke:#fff;stroke-width:{st['pin_stroke_w']}}}
.{x}-page .kti-map .km-eye{{fill:#fff}}
.{x}-page .kti-map .km-ld{{stroke:{st['edge']};stroke-width:1.1;fill:none}}
.{x}-page .kti-map .km-label{{font:{st['label_weight']} {st['label_size']}px {st['font']};fill:{st['label']};paint-order:stroke;stroke:{st['halo']};stroke-width:{st['halo_w']}px;stroke-linejoin:round}}
{phone}{regions}
"""


def is_elementor(S):
    """True when DOMAIN.md → Page builder names Elementor. A row still holding the template's "(…)" stops the build."""
    try:
        v = S.field("page builder").strip()
    except KeyError:
        return False
    if v.startswith("("):
        raise SystemExit("DOMAIN.md → Page builder is not filled in: Avada or Elementor (shared/new-country.md N4)")
    return kb.is_elementor(v)


def write_page(out, x, css, sections, js, fonts_link="", attrs=""):
    """Join the page, run the same guards as shared/tools/check-page.py, and write it. attrs: extra wrapper attributes,
    e.g. ' data-site-footer' on an Elementor site (the site's own footer is the global one; no in-page footer)."""
    if "@@" in css:
        raise ValueError("an @@mark is left in the CSS")
    page = (fonts_link + f"<style>{css.strip()}</style>\n<div class=\"{x}-page\"{attrs}>\n" + "\n".join(sections)
            + "\n</div>\n" + js + "\n")
    return _guard_write(out, page)


def write_el_page(out, x, css, before, form, after, js, fonts_link="", attrs=""):
    """An Elementor page with a form (the Contact page; the pattern of the leadership mother page): three
    widgets joined by the markers kti.elCreate / kti.elPut read: HTML (the style + the sections before the form) ·
    shortcode (the form's section, the one [forminator_form]) · HTML (the sections after it + the script). Each part
    has its own wrapper (a widget cannot hold half an element); the first carries attrs and data-site-footer."""
    if "@@" in css:
        raise ValueError("an @@mark is left in the CSS")
    wrap = lambda secs, a="": f'<div class="{x}-page"{a}>\n' + "\n".join(secs) + "\n</div>"
    page = (fonts_link + f"<style>{css.strip()}</style>\n" + wrap(before, attrs + " data-site-footer")
            + "\n<!--kti:el:shortcode-->\n" + wrap(form) + "\n<!--kti:el:html-->\n" + (wrap(after) if after else "")
            + "\n" + js + "\n")
    parts = re.split(r"<!--kti:el:(?:shortcode|html)-->", page)
    assert len(parts) == 3 and parts[1].count("[forminator_form") == 1 and "[forminator_form" not in parts[0] + parts[2], \
        "the form only in the shortcode widget"
    return _guard_write(out, page)


def _guard_write(out, page):
    assert page.count("<h1") == 1, "exactly one H1"
    mf = re.search(r'class="[a-z]+-page\b[^>]*\sdata-faq="(\d+)"', page)      # data-faq="0": a page with no FAQ
    assert len(re.findall(r"<details\b", page)) == (int(mf.group(1)) if mf else 10), "the FAQ count (10, or the wrapper's data-faq)"
    assert not re.search(r'style="[^"]*url\(\s*["\']?data:', page), "url(data:) inside style=\"\""
    assert not re.search(r"\[(Country|Course|Cities|City)\]|\bTBD\b|Lorem|undefined", page), "placeholder text left"
    ids = re.findall(r'\sid="([^"]+)"', page)
    assert len(ids) == len(set(ids)), "duplicate ids"
    open(out, "w", encoding="utf-8").write(page)
    return len(page.encode())
