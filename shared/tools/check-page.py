#!/usr/bin/env python3
"""Checker for a builder's output before the first save (Stage 2, every product). Later saves run the same checks in
the browser (kti.lint in shared/tools/kti-browser.js), so a page is never checked against a local copy.

  python3 -I shared/tools/check-page.py <built file> [--dir countries/<Country>/<product>] [--final] [--json] [--no-form] [--faq N]

The built file is normally shared/tools/.bridge/out/<country>-<product>.html (kti_starter.out_path): the product folder
is then found from its name; otherwise give --dir (it holds the DOMAIN.md form ID to check against).

--faq N: the page needs N FAQs instead of 10 (also read from the wrapper's data-faq="N"; the lunch mother page from its own
mock-ups has none, 2026-12-08: --faq 0).
Errors (exit 1): no © line with 2026–2027 (shared/rules/footer.md; user, 2026-11-24; not needed when the wrapper has
data-site-footer: the site's own footer is the global KTI footer, Elementor sites, 2026-12-02) · no `<prefix>-page` wrapper · not exactly one H1 · not 10 FAQs, or one open · the form ID differs from
DOMAIN.md · any email other than contact@knowlesti.sg · `url(data:…)` inside a style="" attribute (WordPress strips it)
· duplicate id="" · WPForms · "Lorem", "undefined", "NaN", "TBD" in the page text · with --final (the final photos are in):
any stand-in photo (data-standin) or placeholder review (data-placeholder) left.
Warnings: another country's name in the text · stand-ins / placeholders before the final photos (Stage 4).
Written 2026-11-21 (shared/archive/RESTRUCTURE-PLAN.md D4; the theme fixes it checks for are in shared/rules/design-rules.md);
the bridge output and --dir 2026-11-26.
"""
import json, os, re, sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kti_build as kb

FORM_ROW = {"lunch-talks": "lunch talk form id", "customized-corporate": "customized form id",
            "corporate-training": "course form id", "motherpages-leadership": "enquiry form id",
            "motherpages-corporate": "enquiry form id", "motherpages-lunch": "enquiry form id",
            "about-us": "enquiry form id", "contact-us": "contact form id"}   # About: no form (--no-form), 2026-12-08
COPYRIGHT = "2026–2027"     # every page, product and domain (user, 2026-11-24); change it here and in shared/rules/footer.md
OTHER = ["Nigeria", "Seychelles", "Qatar", "Pakistan", "Malaysia", "Mongolia", "Croatia", "Austria", "Botswana",
         "Tanzania", "UAE", "United Arab Emirates", "Saudi Arabia", "Philippines", "Kenya", "Ghana"]


def main():
    argv = sys.argv[1:]
    given = None
    if "--dir" in argv:
        i = argv.index("--dir"); given = argv[i + 1]; argv = argv[:i] + argv[i + 2:]
    want_faq = None
    if "--faq" in argv:
        i = argv.index("--faq"); want_faq = int(argv[i + 1]); argv = argv[:i] + argv[i + 2:]
    args = [a for a in argv if not a.startswith("--")]
    if len(args) != 1:
        sys.exit(__doc__)
    path = os.path.abspath(args[0])
    html = open(path, encoding="utf-8").read()
    pdir = os.path.dirname(path)
    root = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
    m_out = re.match(r"(.+)-(lunch-talks|customized-corporate|corporate-training|motherpages-leadership|motherpages-corporate|motherpages-lunch)\.html$", os.path.basename(path))
    if given:
        pdir = os.path.abspath(given)
    elif m_out and not os.path.exists(os.path.join(pdir, "..", "DOMAIN.md")):
        cdir = next((d for d in os.listdir(os.path.join(root, "countries")) if d.lower() == m_out.group(1)), None)
        if cdir:
            pdir = os.path.join(root, "countries", cdir, m_out.group(2))
    product = os.path.basename(pdir)
    country = os.path.basename(os.path.dirname(pdir)).replace("-", " ")
    errors, warnings, info = [], [], {}

    m = re.search(r'class="([a-z]+)-page\b', html)
    if not m:
        errors.append("no <… class=\"<prefix>-page\"> wrapper")
    body = re.sub(r"<style>.*?</style>|<script\b.*?</script>", " ", html, flags=re.S)
    text = re.sub(r"<[^>]+>", " ", body)

    h1 = len(re.findall(r"<h1\b", body))
    if h1 != 1:
        errors.append(f"{h1} H1 headings (need exactly 1)")
    faqs = re.findall(r"<details\b[^>]*>", body)
    if want_faq is None:
        mf = re.search(r'class="[a-z]+-page\b[^>]*\sdata-faq="(\d+)"', html)
        want_faq = int(mf.group(1)) if mf else 10
    if len(faqs) != want_faq:
        errors.append(f"{len(faqs)} FAQs (<details>), need {want_faq}")
    if any(re.search(r"\sopen(\s|>|=)", d) for d in faqs):
        errors.append("an FAQ is open by default (all must start closed)")

    forms = re.findall(r'\[forminator_form id="(\d+)"\]', body)
    info["form ids"] = forms
    if "--no-form" in sys.argv:          # a page with no enquiry form (Seychelles corporate hub, user 2026-12-04: its buttons go to /contact/)
        if forms:
            errors.append(f"form ids {forms} on a --no-form page")
    else:
      try:
        want = str(kb.site(pdir).number(FORM_ROW[product]))
        if forms != [want]:
            errors.append(f"form ids {forms} ≠ DOMAIN.md {want}")
      except (KeyError, FileNotFoundError, OSError) as e:
        warnings.append(f"form id not checked against DOMAIN.md ({e})")
    if re.search(r"\[wpforms\b", body, re.I):
        errors.append("a WPForms shortcode (use Forminator)")

    plain = text.replace("&ndash;", "–").replace("&#8211;", "–").replace("&copy;", "©")
    years = re.findall(r"©\s*(\d{4}(?:\s*[–-]\s*\d{4})?)", plain)
    info["copyright"] = years
    # data-site-footer on the wrapper: the page builds no footer because the site's own footer is the global KTI footer
    # (Elementor sites, e.g. Nigeria; LEADERSHIP-PAGE.md, 2026-12-02). Then no © line is needed, but any © line must be right.
    site_footer = re.search(r'class="[a-z]+-page\b[^>]*\sdata-site-footer\b', html) is not None
    info["footer"] = "the site's own" if site_footer else "in the page"
    if (not years and not site_footer) or any(re.sub(r"\s", "", y).replace("-", "–") != COPYRIGHT for y in years):
        errors.append(f"footer copyright {years or 'missing'}: must be © {COPYRIGHT} (shared/rules/footer.md)")

    emails = sorted(set(re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+\.[A-Za-z.]{2,}", body)))
    bad = [e for e in emails if e.lower() != "contact@knowlesti.sg"]
    if bad:
        errors.append(f"emails other than contact@knowlesti.sg: {', '.join(bad)}")
    if re.search(r'style="[^"]*url\(\s*["\']?data:', html):
        errors.append('url(data:…) inside a style="" attribute (WordPress strips it: move it into <style>)')

    dup = [i for i, n in Counter(re.findall(r'\bid="([^"]+)"', body)).items() if n > 1]
    if dup:
        errors.append(f"duplicate ids: {', '.join(dup[:8])}")
    for word in ("Lorem", "undefined", "NaN", "TBD"):
        if re.search(rf"\b{word}\b", text):
            errors.append(f'"{word}" in the page text')

    standin, placeholder = html.count("data-standin"), html.count("data-placeholder")
    info["stand-ins"], info["placeholders"] = standin, placeholder
    if standin or placeholder:
        (errors if "--final" in sys.argv else warnings).append(
            f"{standin} stand-in photo(s), {placeholder} placeholder review(s) left")
    others = sorted({c for c in OTHER if c.lower() != country.lower() and re.search(rf"\b{re.escape(c)}\b", text)})
    if others:
        warnings.append(f"other country names in the text: {', '.join(others)} (fine only if meant, e.g. Singapore reviews)")
    info["bytes"] = len(html.encode())

    res = {"ok": not errors, "exit": 1 if errors else 0, "file": args[0], "errors": errors, "warnings": warnings,
           "info": info}
    if "--json" in sys.argv:
        print(json.dumps(res, ensure_ascii=False, indent=1))
    else:
        for e in errors:
            print("  ✗ " + e)
        for w in warnings:
            print("  ! " + w)
        print(("OK: " if not errors else f"{len(errors)} error(s): ") + ", ".join(f"{k} {v}" for k, v in info.items()))
    sys.exit(res["exit"])


if __name__ == "__main__":
    main()
