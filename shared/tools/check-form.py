#!/usr/bin/env python3
"""Check a Forminator form before importing it (Stage 0 · N6, every product). make-form.py runs it by itself.

  python3 -I shared/tools/check-form.py <form.json> --country "<Country>" --iso2 xx --sender clyde@ssgc.group \
      [--subject "<expected subject>"] [--old "<source country>" --old-iso2 yy] [--json]

Errors (exit 1): a {{placeholder}} of the master is left · with --old / --old-iso2 (a form copied from another country):
its name, or its code as a quoted value ("yy"), is still in the file · any
`phone_international_country` ≠ --iso2 · `contact@knowlesti.sg` missing · "Knowles Training Institute <Country>"
missing · the sender address missing · another email address than those two (the fields' placeholder
"name@company.com" is allowed) · the subject missing (with --subject).
It reads the export's values, not its exact layout, so it works for the Lunch Talk, Customized and course forms.
The method is in shared/rules/core/forms.md.
"""
import argparse, json, re, sys


def strings(node):
    if isinstance(node, dict):
        for k, v in node.items():
            yield from ((k2, s) for k2, s in strings(v)) if isinstance(v, (dict, list)) else [(k, str(v))]
    elif isinstance(node, list):
        for v in node:
            yield from strings(v)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("file"); ap.add_argument("--country", required=True); ap.add_argument("--iso2", required=True)
    ap.add_argument("--sender", required=True); ap.add_argument("--old"); ap.add_argument("--old-iso2")
    ap.add_argument("--subject"); ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    raw = open(a.file, encoding="utf-8").read()
    try:
        data = json.loads(raw)
        pairs = list(strings(data))
    except ValueError:
        pairs = []                                           # not JSON: check the text only
    text = raw if not pairs else "\n".join(v for _, v in pairs)
    errors, info = [], {}
    left = sorted(set(re.findall(r"\{\{\w*", text)))
    if left:
        errors.append(f"placeholders left: {', '.join(left)}")
    hits = sorted(set(m.group(0) for m in re.finditer(re.escape(a.old), text, re.I))) if a.old else []
    if hits:
        errors.append(f"the old country is still in the form: {', '.join(hits)} ({len(re.findall(re.escape(a.old), text, re.I))}×)")
    if a.old_iso2 and re.search(rf'"{re.escape(a.old_iso2)}"', raw, re.I):
        errors.append(f'the old country code "{a.old_iso2}" is still a value in the file')
    phones = [v for k, v in pairs if k == "phone_international_country"]
    info["phone_international_country"] = sorted(set(phones))
    if any(p.lower() != a.iso2.lower() for p in phones):
        errors.append(f"phone_international_country {sorted(set(phones))} ≠ {a.iso2}")
    for need, what in (("contact@knowlesti.sg", "recipient"), (f"Knowles Training Institute {a.country}", "from name"),
                       (a.sender, "from address (the WP Mail SMTP sender)")):
        if need.lower() not in text.lower():
            errors.append(f"{what} missing: {need}")
    if a.subject and a.subject not in text:
        errors.append(f"subject missing: {a.subject}")
    emails = sorted(set(e.lower() for e in re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+\.[A-Za-z.]{2,}", text)))
    placeholders = {"name@company.com", "you@company.com", "email@example.com"}   # field placeholders (shared/rules/core/forms.md)
    other = [e for e in emails if e not in ("contact@knowlesti.sg", a.sender.lower()) and e not in placeholders]
    if other:
        errors.append(f"other email addresses: {', '.join(other)}")
    info["emails"] = emails
    res = {"ok": not errors, "exit": 1 if errors else 0, "errors": errors, "info": info}
    if a.json:
        print(json.dumps(res, ensure_ascii=False, indent=1))
    else:
        for e in errors:
            print("  ✗ " + e)
        print(("OK: " if not errors else f"{len(errors)} error(s): ") + json.dumps(info, ensure_ascii=False))
    sys.exit(res["exit"])


if __name__ == "__main__":
    main()
