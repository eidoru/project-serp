#!/usr/bin/env python3
"""Pre-paste checker for page-copy.html (Stage 2 → 3, every product).

  python3 -I shared/tools/check-page.py countries/<Country>/<product>/page-copy.html [--final] [--json]

Errors (exit 1): no © line with 2026–2027 (shared/rules/footer.md; user, 2026-11-24) · no `<prefix>-page` wrapper · not exactly one H1 · not 10 FAQs, or one open · the form ID differs from
DOMAIN.md · any email other than contact@knowlesti.sg · `url(data:…)` inside a style="" attribute (WordPress strips it)
· duplicate id="" · WPForms · "Lorem", "undefined", "NaN", "TBD" in the page text · with --final (Stage 6 and after):
any stand-in photo (data-standin) or placeholder review (data-placeholder) left.
Warnings: another country's name in the text · stand-ins / placeholders before Stage 6.
Written 2026-11-21 (shared/archive/RESTRUCTURE-PLAN.md D4; the theme fixes it checks for are in shared/rules/design-rules.md).
"""
import json, os, re, sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kti_build as kb

FORM_ROW = {"lunch-talks": "lunch talk form id", "customized-corporate": "customized form id",
            "corporate-training": "course form id"}
COPYRIGHT = "2026–2027"     # every page, product and domain (user, 2026-11-24); change it here and in shared/rules/footer.md
OTHER = ["Nigeria", "Seychelles", "Qatar", "Pakistan", "Malaysia", "Mongolia", "Croatia", "Austria", "Botswana",
         "Tanzania", "UAE", "United Arab Emirates", "Saudi Arabia", "Philippines", "Kenya", "Ghana"]


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 1:
        sys.exit(__doc__)
    path = os.path.abspath(args[0])
    html = open(path, encoding="utf-8").read()
    pdir = os.path.dirname(path)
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
    if len(faqs) != 10:
        errors.append(f"{len(faqs)} FAQs (<details>), need 10")
    if any(re.search(r"\sopen(\s|>|=)", d) for d in faqs):
        errors.append("an FAQ is open by default (all must start closed)")

    forms = re.findall(r'\[forminator_form id="(\d+)"\]', body)
    info["form ids"] = forms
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
    if not years or any(re.sub(r"\s", "", y).replace("-", "–") != COPYRIGHT for y in years):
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
