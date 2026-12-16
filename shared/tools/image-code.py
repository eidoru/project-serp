#!/usr/bin/env python3
"""A fresh image code for one round of final photos (every product).

  python3 -I shared/tools/image-code.py

Prints a 6-character code (lowercase letters and digits, at least one of each, e.g. `k7m2q9`) that no image file and
no `image-prompts.md` in the project uses yet. Every **File name** written in that round of `image-prompts.md` ends
with it: `kti-<slot>-<section>-<code>.webp` (e.g. `kti-img-01-hero-k7m2q9.webp`; generic since 2026-12-16). So a new
upload never shares a name with an older one in the Media Library (WordPress would add `-1`, `kti.finalPhotos` would
find two uploads, and Cloudflare would go on serving a deleted file under the same URL), and searching the code in the
Media Library shows that round's photos. Rule: `shared/rules/image-prompt-rules.md` → File names (user, 2026-12-14).
"""
import os, re, secrets, string

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
CODE = re.compile(r"-([a-z0-9]{6})\.webp\b")


def is_code(s):
    """6 lowercase letters/digits with at least one letter and one digit (so no slot word such as 'assess' is one)."""
    return bool(re.fullmatch(r"[a-z0-9]{6}", s)) and any(c.isdigit() for c in s) and any(c.isalpha() for c in s)


def used():
    out = set()
    for base, dirs, files in os.walk(os.path.join(ROOT, "countries")):
        dirs[:] = [d for d in dirs if not d.startswith(".")]
        for f in files:
            if f.endswith(".webp"):
                out.update(m for m in CODE.findall(f) if is_code(m))
            if f == "image-prompts.md":
                text = open(os.path.join(base, f), encoding="utf-8").read()
                out.update(m for m in CODE.findall(text) if is_code(m))
    return out


def new_code(taken=None):
    taken = used() if taken is None else taken
    abc = string.ascii_lowercase + string.digits
    while True:
        c = "".join(secrets.choice(abc) for _ in range(6))
        if is_code(c) and c not in taken:
            return c


if __name__ == "__main__":
    print(new_code())
