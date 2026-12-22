#!/usr/bin/env python3
"""Make a country's enquiry form from the engine's master (Stage 0 · N6, every product with a form).

  python3 -I shared/tools/make-form.py <product> "<Country>" --brand "#0B6A5B" [--accent "#C93B2A"] [--phone-example "300 1234567"]
  python3 -I shared/tools/make-form.py <product> "<Country>" --brand … --compare <re-export.json>

The master is shared/forms/<master>.json; which one, the form's name, the subject and the email's title come from
products/<product>/product.json ("enquiry"). From countries/<Country>/DOMAIN.md: the country's name (its H1), the
sender (Form "From"), the phone's country and example (Phone default) and the privacy page (Privacy · Terms; "draft" or
"404" beside it, or no link → plain words). --brand colours the notification email (DESIGN.md, or the mock-up's main
colour while there is none); --accent is its second colour (default: the brand).

Writes shared/tools/.bridge/form-<country>-<product>.json (or --out), ready for `bridge.py send … --key form`, after
check-form.py passes. --compare writes nothing: it checks a form exported from the site after the import against
what the master gives; the same options must be passed. Exit 0 = ready / the same · 1 = a missing value or a difference.
"""
import argparse, html, json, re, subprocess, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kti_products import PRODUCTS, ROOT                                                              # noqa: E402

HEX = re.compile(r"#[0-9A-Fa-f]{6}")
LEFT = re.compile(r"\{\{\w*\}?\}?")


def die(msgs):
    sys.exit("\n".join("  ✗ " + m for m in msgs))


def domain_file(country):
    want = country.strip().replace(" ", "-").lower()
    alias = ROOT / "countries" / "aliases.json"
    if alias.exists():
        want = json.loads(alias.read_text(encoding="utf-8")).get(want, want)
    for d in (ROOT / "countries").glob("*/DOMAIN.md"):
        if d.parent.name.lower() == want:
            return d
    die([f"no countries/{country.strip().replace(' ', '-')}/DOMAIN.md: do Stage 0 first (shared/new-country.md)"])


def facts(path):
    """The country's values and what is missing, from the country part of DOMAIN.md."""
    text, bad = path.read_text(encoding="utf-8"), []

    def row(name):
        m = re.search(rf"^\|\s*{name}[^|]*\|(.*)\|\s*$", text, re.M | re.I)
        return m.group(1).strip() if m else ""
    head = re.search(r"^# Domain:\s*(.+?)\s*$", text, re.M)
    country = head.group(1) if head else ""
    if not country or "<" in country:
        bad.append("DOMAIN.md: no country in the heading '# Domain: …'")
    senders = sorted(set(re.findall(r"[\w.+-]+@[\w-]+\.[\w.]*\w", row('Form "From"'))))
    if len(senders) != 1:
        bad.append(f'DOMAIN.md, row Form "From": one sender address needed, found {senders or "none"}')
    phone = row("Phone default")
    iso = re.search(r"(?<![\w<])([a-z]{2})`?\s*\+\d", phone)
    if not iso:
        bad.append('DOMAIN.md, row Phone default: the country code and dial code needed, e.g. "pk +92"')
    example = re.search(r'placeholder "([^"]+)"', phone)
    priv = row("Privacy")
    if not priv:
        bad.append('DOMAIN.md, row Privacy · Terms: empty; write the address, or "none"')
    url = re.search(r"(https?://[^\s·|)]*privacy[^\s·|)]*)([^·|]*)", priv)
    url = url.group(1) if url and not re.search(r"404|draft", url.group(2), re.I) else ""
    return {"country": country, "sender": senders[0] if senders else "", "iso2": iso.group(1) if iso else "",
            "phone_example": example.group(1) if example else "", "privacy": url}, bad


def build(product, f, brand, accent):
    e = PRODUCTS[product]["enquiry"]
    own = {k: e[k].replace("<Country>", f["country"]) for k in ("name", "subject", "title")}
    link = f'<a href="{html.escape(f["privacy"])}" target="_blank" rel="noopener">privacy policy</a>' if f["privacy"] else "privacy policy"
    values = {**f, **own, "brand": brand, "accent": accent, "privacy_policy": link,
              "slug": re.sub(r"[^a-z0-9]+", "-", own["name"].lower()).strip("-")}

    def put(node, key=""):
        if isinstance(node, dict):
            return {k: put(v, k) for k, v in node.items()}
        if isinstance(node, list):
            return [put(v) for v in node]
        if not isinstance(node, str):
            return node
        safe = (lambda v: html.escape(v, quote=False)) if key == "email-editor" else (lambda v: v)
        return re.sub(r"\{\{(\w+)\}\}", lambda m: safe(values[m[1]]) if m[1] in values else m[0], node)
    form = put(json.loads((ROOT / "shared" / "forms" / f'{e["master"]}.json').read_text(encoding="utf-8")))
    return form, own


def flat(node, path=""):
    if isinstance(node, (dict, list)):
        out = {}
        for k, v in node.items() if isinstance(node, dict) else enumerate(node):
            out.update(flat(v, f"{path}/{k}"))
        return out
    return {path: node}


def same_html(s):
    """WordPress rewrites HTML on import (attribute order, <br>, non-breaking spaces): the same markup → the same text."""
    s = str(s).replace("&nbsp;", " ").replace("\u00a0", " ").replace("<br />", "<br>")
    return re.sub(r"<(\w+)((?:\s+[\w-]+=\"[^\"]*\")+)\s*/?>",
                  lambda m: f"<{m[1]} {' '.join(sorted(re.findall(r'[\w-]+=\"[^\"]*\"', m[2])))}>", s)


def compare(want, got):
    a, b, skip = flat(want), flat(got), re.compile(r"client_id$|previous_status$|/version$")
    out = []
    for k in sorted({*a, *b}):
        x, y = same_html(a.get(k, "")), same_html(b.get(k, ""))
        if x != y and not skip.search(k):
            i = max(0, next((i for i, (p, q) in enumerate(zip(x, y)) if p != q), min(len(x), len(y))) - 20)
            out.append(f"{k}: master {x[i:i + 80]!r} ≠ site {y[i:i + 80]!r}")
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("product"); ap.add_argument("country"); ap.add_argument("--brand", required=True)
    ap.add_argument("--accent"); ap.add_argument("--phone-example"); ap.add_argument("--out"); ap.add_argument("--compare")
    a = ap.parse_args()
    if a.product not in PRODUCTS:
        die([f"unknown product {a.product}: {', '.join(PRODUCTS)}"])
    if not PRODUCTS[a.product].get("enquiry"):
        die([f"{a.product} has no form (products/{a.product}/product.json)"])
    dom = domain_file(a.country)
    f, bad = facts(dom)
    if a.phone_example:
        f["phone_example"] = a.phone_example
    accent = a.accent or a.brand
    bad += [f"not a colour like #0B6A5B: {c}" for c in {a.brand, accent} if not HEX.fullmatch(c)]
    if bad:
        die(bad)
    form, own = build(a.product, f, a.brand, accent)
    text = json.dumps(form, ensure_ascii=False)
    if LEFT.search(text):
        die([f"placeholders left: {sorted(set(LEFT.findall(text)))}"])
    if a.compare:
        got = Path(a.compare).read_text(encoding="utf-8")
        diff = compare(form, json.loads(got))
        print("\n".join("  ✗ " + d for d in diff) if diff else "OK: the form on the site is what the master gives")
        sys.exit(1 if diff else 0)
    out = Path(a.out) if a.out else ROOT / "shared" / "tools" / ".bridge" / f"form-{dom.parent.name.lower()}-{a.product}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    r = subprocess.run([sys.executable, "-I", "-B", str(Path(__file__).with_name("check-form.py")), str(out), "--country", f["country"],
                        "--iso2", f["iso2"], "--sender", f["sender"], "--subject", own["subject"]], capture_output=True, text=True)
    print((r.stdout + r.stderr).rstrip())
    if r.returncode:
        out.unlink()
        sys.exit(1)
    print(f'form: {own["name"]} · subject: {own["subject"]}')
    print(f'privacy page: {f["privacy"] or "none, so plain words without a link"} · phone example: {f["phone_example"] or "none (the plugin shows its own)"}')
    print(f"ready: {out}")


if __name__ == "__main__":
    main()
