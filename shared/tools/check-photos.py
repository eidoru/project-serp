#!/usr/bin/env python3
"""Photo checker for a page's final images (Stage 4, every product).

  python3 -I shared/tools/check-photos.py countries/<Country>/<product> [--convert] [--map FILE] [--json]

Reads the expected file names and pixel sizes from `image-prompts.md` (**File name:** … / **Dimensions:** W×H px)
and checks every file in `images/`:
  errors   (exit 1): a prompted file is missing · wrong pixel size · not .webp · name not lowercase-hyphen ·
                     a prompted name without its image code (`-<code>.webp`) or with a code another page uses ·
                     a prompted name not yet on disk that is not generic (`kti-<slot>-<section>-<code>.webp`, 2026-12-16) ·
                     a stray image folder or file anywhere in the project (AGENTS.md rule 11: ChatGPT once left 34 PNGs
                     in generated_images/, 2026-11-26)
  warnings:          heavier than about 400 KB · a file no prompt asks for
--convert turns a .png/.jpg into .webp at quality 82 (needs `cwebp` from libwebp, or Pillow). The original stays.
--map FILE writes [{slot, file, alt}] from image-prompts.md for kti.finalPhotos (send it with the bridge, key images).
Written 2026-11-21 (shared/archive/RESTRUCTURE-PLAN.md D4); --map and the stray check 2026-11-26. The image-code check 2026-12-14.
"""
import json, pathlib, os, re, shutil, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kti_images import image_size
import importlib.util as _iu
_spec = _iu.spec_from_file_location("image_code", os.path.join(os.path.dirname(os.path.abspath(__file__)), "image-code.py"))
_ic = _iu.module_from_spec(_spec); _spec.loader.exec_module(_ic)
is_code = _ic.is_code

MAX_KB = 400
GENERIC = re.compile(r"kti-(img|bg)-\d{2}-[a-z]+-[a-z0-9]{6}\.webp")
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
IMG = (".png", ".jpg", ".jpeg", ".webp", ".gif")
ALLOWED = ("templates", "images", "reference", "map-src")   # folders where image files belong


def strays():
    """Image folders or files an image tool left in the project (never in a git-ignored bridge folder)."""
    out = [d for d in ("generated_images", "outputs", "output", "images") if os.path.isdir(os.path.join(ROOT, d))]
    for base, dirs, files in os.walk(ROOT):
        rel = os.path.relpath(base, ROOT)
        dirs[:] = [d for d in dirs if not d.startswith(".") and d not in ALLOWED and d not in ("__pycache__", "generated_images")]
        if rel == "." or rel.startswith("countries") or rel.startswith("products"):
            out += [os.path.join(rel, f) for f in files if f.lower().endswith(IMG)]
    return sorted(set(out))


def slot_map(pdir):
    """[{slot, file, alt}] in page order, from the ### IMG-xx / BG-xx blocks of image-prompts.md."""
    text, out, cur = open(os.path.join(pdir, "image-prompts.md"), encoding="utf-8").read(), [], None
    for line in text.splitlines():
        m = re.match(r"^#{2,4}\s+((?:IMG|BG)-\d+)", line)
        if m:
            cur = {"slot": m.group(1), "file": None, "alt": ""}
            out.append(cur)
            continue
        if cur is None:
            continue
        m = re.search(r"\*\*File name:\*\*\s*`?([\w.-]+)`?", line)
        if m:
            cur["file"] = m.group(1)
        m = re.search(r"\*\*Alt text:\*\*\s*(.+?)\s*$", line)
        if m:
            cur["alt"] = m.group(1).strip()
    for x in out:                       # a backdrop's alt stays empty (2026-12-15: "(empty: …)" notes were copied as alt)
        if x["slot"].startswith("BG-") or x["alt"].startswith("("):
            x["alt"] = ""
    return [x for x in out if x["file"]]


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
    argv = sys.argv[1:]
    if "--map" in argv:
        i = argv.index("--map"); argv = argv[:i] + argv[i + 2:]
    args = [a for a in argv if not a.startswith("--")]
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
    # Unique names (user, 2026-12-14): every prompted name ends in -<code>.webp, a code no other page uses
    codes = {}
    for name in want:
        m = re.search(r"-([a-z0-9]{6})\.webp$", name)
        if not (m and is_code(m.group(1))):
            errors.append(f"{name}: no image code at the end (`-<code>.webp`; a fresh one: python3 -I shared/tools/image-code.py)")
        else:
            codes[m.group(1)] = name
    # Generic names (user, 2026-12-16): kti-<slot>-<section>-<code>.webp, no country/topic words. Names already
    # on disk (uploaded before the rule) only warn.
    for name in want:
        country = os.path.basename(os.path.dirname(os.path.abspath(pdir))).lower()
        if not GENERIC.fullmatch(name) or country in name:
            msg = f"{name}: not the generic pattern kti-<slot>-<section>-<code>.webp (e.g. kti-img-01-hero-k7m2q9.webp)"
            (warnings if name in have else errors).append(msg + (" (uploaded before 2026-12-16: keep)" if name in have else ""))
    if codes:
        mine = os.path.realpath(os.path.join(pdir, "image-prompts.md"))
        for other in pathlib.Path(ROOT, "countries").glob("*/*/image-prompts.md"):
            if os.path.realpath(other) == mine:
                continue
            text = other.read_text(encoding="utf-8")
            for c, name in codes.items():
                if re.search(rf"-{c}\.webp\b", text):
                    errors.append(f"{name}: code {c} is also used in {os.path.relpath(other, ROOT)} (take a fresh one)")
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
    for x in strays():
        errors.append(f"stray image file or folder: {x} (move the .webp into its images/ folder, the rest to the trash)")
    if "--map" in sys.argv:
        dest = sys.argv[sys.argv.index("--map") + 1]
        json.dump(slot_map(pdir), open(dest, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        k = "-".join(pathlib.Path(pdir).resolve().parts[-2:]).lower() + "-images"   # per job: parallel sessions share the file and the browser
        warnings.append(f"wrote {dest}: bridge.py send {dest} --key {k} --site <site>, then kti.finalPhotos(ID, 'kti:{k}', …) (a per-job file name too: out/{k}.json)")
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
