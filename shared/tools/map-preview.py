#!/usr/bin/env python3
"""Draw a country's one map (the `page` block of its map-config.json) to check it by eye, once per country (Stage 0 · N7).

  python3 -I shared/tools/map-preview.py "<Country>" [--out DIR] [--config FILE]

Writes <out>/<country>-map-preview.svg and, when rsvg-convert is installed, a .png beside it (default out: the bridge
folder, so nothing lands in the repo). Prints the cities by region. The colours are neutral: each page colours the map
with its own palette (shared/tools/kti_starter.py → map_css). Written 2026-11-26 (one map for every product).
"""
import argparse, json, os, shutil, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kti_build as kb

CSS = ("<style>.km-land{fill:#E9E4DA;stroke:#9A8F7E;stroke-width:1.3;stroke-linejoin:round}"
       ".km-borders{fill:none;stroke:#fff;stroke-width:1;stroke-linejoin:round}"
       ".km-pin{stroke:#fff;stroke-width:1.3}.km-eye{fill:#fff}.km-dot{stroke:#fff;stroke-width:.8}"
       ".km-ld{stroke:#6b6255;stroke-width:1.1;fill:none}"
       ".km-label{font:600 17px sans-serif;fill:#1b1b2f;paint-order:stroke;stroke:#fff;stroke-width:4.5px;stroke-linejoin:round}"
       + "".join(f".km-r{i} .km-pin,.km-r{i} .km-dot{{fill:{c}}}" for i, c in
                 enumerate(["#C0392B", "#1F7A8C", "#7D3C98", "#D68910", "#2E86C1", "#28B463", "#B03A2E", "#5D6D7E"], 1))
       + "</style>")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("country"); ap.add_argument("--out"); ap.add_argument("--config")
    a = ap.parse_args()
    root = HERE.parents[1] / "countries"
    folder = next((d for d in root.iterdir() if d.name.lower() == a.country.replace(" ", "-").lower()), None)
    if not folder:
        sys.exit(f"no countries/{a.country}/")
    src = folder
    if a.config:                                       # try a page block before writing it into the real config
        tmp = Path(tempfile.mkdtemp()) / folder.name
        (tmp / "map").mkdir(parents=True)
        cfg = json.load(open(a.config, encoding="utf-8"))
        shutil.copy(folder / "map" / cfg["out"], tmp / "map" / cfg["out"])
        (tmp / "map" / "map-config.json").write_text(json.dumps(cfg))
        src = tmp
    m = kb.country_map(str(src))
    out = Path(a.out or HERE / ".bridge" / "out")
    out.mkdir(parents=True, exist_ok=True)
    svg = m.svg().replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1).replace(">", ">" + CSS, 1)
    f = out / f"{folder.name.lower()}-map-preview.svg"
    f.write_text(svg, encoding="utf-8")
    print(f"wrote {f} ({len(svg)} bytes)")
    if shutil.which("rsvg-convert"):
        png = f.with_suffix(".png")
        subprocess.run(["rsvg-convert", "-w", "900", "-b", "white", str(f), "-o", str(png)], check=True)
        print(f"wrote {png}")
    for name, cs in m.regions:
        print(f"  {name}: {', '.join(cs)}")
    print(f"{len(m.cities)} cities · borders {'on' if m.page.get('borders') else 'off'} · approved: {m.page.get('approved', 'not yet')}")


if __name__ == "__main__":
    main()
