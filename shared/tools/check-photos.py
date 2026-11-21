#!/usr/bin/env python3
"""Photo checker for a page's final images (Stage 5 → 6, every product).

  python3 -I shared/tools/check-photos.py countries/<Country>/<product> [--convert] [--json]

Reads the expected file names and pixel sizes from `image-prompts.md` (**File name:** … / **Dimensions:** W×H px)
and checks every file in `images/`:
  errors   (exit 1): a prompted file is missing · wrong pixel size · not .webp · name not lowercase-hyphen
  warnings:          heavier than about 400 KB · a file no prompt asks for
--convert turns a .png/.jpg into .webp at quality 82 (needs `cwebp` from libwebp, or Pillow). The original stays.
Written 2026-11-21 (shared/archive/RESTRUCTURE-PLAN.md D4).
"""
import json, os, re, shutil, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kti_images import image_size

MAX_KB = 400


def prompts(pdir):
    path = os.path.join(pdir, "image-prompts.md")
    if not os.path.exists(path):
        sys.exit(f"{path} not found")
    text, want, name = open(path, encoding="utf-8").read(), {}, None
    for line in text.splitlines():
        m = re.search(r"\*\*File name:\*\*\s*`?([\w.-]+)`?", line)
        if m:
            name = m.group(1)
        m = re.search(r"\*\*Dimensions:\*\*\s*(\d+)\s*[×x]\s*(\d+)", line)
        if m and name:
            want[name] = (int(m.group(1)), int(m.group(2)))
            name = None
    return want


def to_webp(src):
    dst = os.path.splitext(src)[0] + ".webp"
    if os.path.exists(dst):
        return f"skip {os.path.basename(dst)} (exists)"
    if shutil.which("cwebp"):
        subprocess.run(["cwebp", "-quiet", "-q", "82", src, "-o", dst], check=True)
        return f"wrote {os.path.basename(dst)} (cwebp)"
    try:
        from PIL import Image
    except ImportError:
        return "cannot convert: install `cwebp` (libwebp) or Pillow, or ask ChatGPT for a .webp"
    Image.open(src).save(dst, "WEBP", quality=82, method=6)
    return f"wrote {os.path.basename(dst)} (Pillow)"


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 1:
        sys.exit(__doc__)
    pdir = args[0].rstrip("/")
    want = prompts(pdir)
    idir = os.path.join(pdir, "images")
    have = sorted(os.listdir(idir)) if os.path.isdir(idir) else []
    errors, warnings, rows = [], [], []
    for name in want:
        if name not in have:
            errors.append(f"missing: {name} (prompted {want[name][0]}×{want[name][1]})")
    for name in have:
        path = os.path.join(idir, name)
        kb_ = os.path.getsize(path) // 1024
        try:
            w, h = image_size(path)
        except ValueError as e:
            errors.append(str(e)); continue
        rows.append({"file": name, "size": f"{w}×{h}", "kb": kb_})
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*\.[a-z]+", name):
            errors.append(f"{name}: name must be lowercase words joined by hyphens")
        if not name.endswith(".webp"):
            stem = os.path.splitext(name)[0] + ".webp"
            (warnings if stem in have else errors).append(
                f"{name}: not .webp" + (" (a .webp of it is also here)" if stem in have else ""))
            if "--convert" in sys.argv:
                warnings.append(f"{name}: {to_webp(path)}")
        elif name not in want:
            warnings.append(f"{name}: no prompt in image-prompts.md asks for it")
        if name in want and (w, h) != want[name]:
            errors.append(f"{name}: {w}×{h}, prompted {want[name][0]}×{want[name][1]}")
        if kb_ > MAX_KB:
            warnings.append(f"{name}: {kb_} KB (aim for under about {MAX_KB} KB)")
    res = {"ok": not errors, "exit": 1 if errors else 0, "folder": pdir, "prompted": len(want), "files": rows,
           "errors": errors, "warnings": warnings}
    if "--json" in sys.argv:
        print(json.dumps(res, ensure_ascii=False, indent=1))
    else:
        for e in errors:
            print("  ✗ " + e)
        for w in warnings:
            print("  ! " + w)
        print(f"{'OK' if not errors else str(len(errors)) + ' error(s)'}: {len(want)} prompted, {len(have)} in images/")
    sys.exit(res["exit"])


if __name__ == "__main__":
    main()
