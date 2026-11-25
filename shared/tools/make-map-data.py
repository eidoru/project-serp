#!/usr/bin/env python3
"""Accurate §9 map data for ANY country (generalised from countries/Qatar/make-qatar-map-data.py, 2026-11-19).

Usage:  python3 -I shared/tools/make-map-data.py countries/<Country>/map/map-config.json [--out FILE] [--cache DIR]

map-config.json (example: countries/Qatar/map/map-config.json):
  {
    "iso3": "QAT",                 # geoBoundaries country code
    "iso2": "qa",                  # Nominatim countrycodes filter
    "out": "qatar-map.json",       # written next to the config unless --out is given
    "tolerance_deg": 0.0012,       # optional Douglas-Peucker tolerance (default: country extent / 1600)
    "min_area": 2e-5,              # optional: drop islets smaller than this (deg^2; default: extent^2 * 5e-6)
    "clip": [166, -48, 179.5, -34],  # optional [W, S, E, N]: drop outlying islands outside this box (NZ: Chathams)
    "groups": {"Al Wakra": "Al Wakrah & Al Daayen"},   # optional: ADM1 shapeName -> region card name
    "places": {"Doha": [51.5264, 25.2856], "Lusail": null}   # [lon, lat]; null = look it up
  }

What it does:
  1. Downloads geoBoundaries gbOpen ADM0 + ADM1 GeoJSON once into <cache> (default: map-src/ next to the config).
  2. Looks up every place whose value is null on OpenStreetMap Nominatim (generic User-Agent, 1 request/s),
     prints each hit (name, class/type) so you can CHECK it is the town/suburb and not a road or a centroid,
     and writes the coordinates back into map-config.json.
  3. Simplifies the borders and writes <out> in the same shape as qatar-map.json
     (country, municipalities[{name, group, rings}], places) plus bbox + mid_lat for the projection.
"""
import json, math, os, sys, time, urllib.parse, urllib.request

UA = {"User-Agent": "kti-map-builder/1.0"}
# One map per country, the same on every product (user, 2026-11-26): this writes the data; the drawn map (cities, labels,
# projection) is the `page` block of map-config.json, drawn by shared/tools/kti_build.py → country_map.

def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return r.read()

def boundary(iso3, level, cache):
    """The geoBoundaries GeoJSON, downloaded once. An empty or broken file is never kept as if it were good (India,
    2026-11-25: a first download came back empty and was reused): it is checked, and downloaded again up to 3 times."""
    path = os.path.join(cache, f"geoBoundaries-{iso3}-{level}.geojson")
    def good():
        try:
            return os.path.getsize(path) > 0 and json.load(open(path, encoding="utf-8")).get("features")
        except (OSError, ValueError):
            return False
    for attempt in range(3):
        if good():
            break
        meta = json.loads(get(f"https://www.geoboundaries.org/api/current/gbOpen/{iso3}/{level}/"))
        os.makedirs(cache, exist_ok=True)
        open(path, "wb").write(get(meta["gjDownloadURL"]))
        print(f"downloaded {level}: {meta.get('boundarySource')} ({meta.get('boundaryYearRepresented')})")
    if not good():
        if os.path.exists(path):
            os.remove(path)
        sys.exit(f"the {level} download is empty or broken three times: try later, or download it by hand into {cache}")
    return json.load(open(path, encoding="utf-8"))

def geocode(name, iso2):
    q = urllib.parse.urlencode({"q": name, "countrycodes": iso2, "format": "jsonv2", "limit": 5, "accept-language": "en"})
    hits = json.loads(get("https://nominatim.openstreetmap.org/search?" + q))
    time.sleep(1.1)  # Nominatim policy: max 1 request/s
    # Prefer a real settlement node over an admin-boundary centroid or a road of the same name.
    best = next((h for h in hits if h["category"] == "place" and h["type"] in PLACE_TYPES), hits[0] if hits else None)
    for h in hits:
        mark = "→" if h is best else " "
        print(f" {mark} {name!r}: {h['category']}/{h['type']} · {h['display_name'][:90]} · [{float(h['lon']):.4f}, {float(h['lat']):.4f}]")
    return [round(float(best["lon"]), 4), round(float(best["lat"]), 4)] if best else None

PLACE_TYPES = {"city", "town", "village", "suburb", "quarter", "neighbourhood", "hamlet", "borough", "locality", "island"}

def dp(pts, tol):
    if len(pts) < 3: return pts
    a, b = pts[0], pts[-1]
    dx, dy = b[0]-a[0], b[1]-a[1]; L = math.hypot(dx, dy)
    dmax, idx = 0, 0
    for i in range(1, len(pts)-1):
        p = pts[i]
        d = abs(dy*p[0] - dx*p[1] + b[0]*a[1] - b[1]*a[0]) / L if L else math.hypot(p[0]-a[0], p[1]-a[1])
        if d > dmax: dmax, idx = d, i
    return dp(pts[:idx+1], tol)[:-1] + dp(pts[idx:], tol) if dmax > tol else [a, b]

def area(r):
    return abs(sum(r[i][0]*r[i+1][1]-r[i+1][0]*r[i][1] for i in range(len(r)-1)))/2

CLIP = None   # [W, S, E, N] from the config: rings not fully inside are left out
def outers(geom):
    rs = [p[0] for p in (geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]])]
    if not CLIP: return rs
    w, s, e, n = CLIP
    return [r for r in rs if all(w <= x <= e and s <= y <= n for x, y in r)]

def rings(geom, tol, min_area):
    out = []
    for outer in outers(geom):
        if area(outer) < min_area: continue
        s = dp([[round(x, 5), round(y, 5)] for x, y in outer], tol)
        if len(s) >= 4: out.append(s)
    return out

def main():
    global CLIP
    args = sys.argv[1:]
    if not args: sys.exit(__doc__)
    cfg_path = args[0]; base = os.path.dirname(os.path.abspath(cfg_path))
    opt = dict(zip(args[1::2], args[2::2]))
    cfg = json.load(open(cfg_path, encoding="utf-8"))
    cache = opt.get("--cache", os.path.join(base, "map-src"))
    out = opt.get("--out", os.path.join(base, cfg["out"]))

    CLIP = cfg.get("clip")
    adm0 = boundary(cfg["iso3"], "ADM0", cache); adm1 = boundary(cfg["iso3"], "ADM1", cache)
    pts = [pt for f in adm0["features"] for o in outers(f["geometry"]) for pt in o]
    bbox = [min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)]
    extent = max(bbox[2]-bbox[0], bbox[3]-bbox[1])
    if bbox[2]-bbox[0] > 180: print("WARNING: the country crosses the antimeridian; shift longitudes before drawing")
    tol = cfg.get("tolerance_deg", round(extent/1600, 5)); min_area = cfg.get("min_area", extent**2 * 5e-6)

    missing = [n for n, v in cfg["places"].items() if v is None]
    if missing:
        print(f"geocoding {len(missing)} places (check every hit):")
        for n in missing: cfg["places"][n] = geocode(n, cfg["iso2"])
        json.dump(cfg, open(cfg_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        print("coordinates written back to", cfg_path, "· fix any wrong hit there and re-run")
    lost = [n for n, v in cfg["places"].items() if v is None]
    if lost: print("NOT FOUND (add [lon, lat] by hand):", ", ".join(lost))

    groups = cfg.get("groups", {})
    names = [f["properties"]["shapeName"] for f in adm1["features"]]
    unknown = [n for n in names if groups and n not in groups]
    if unknown: print("ADM1 names not in groups (kept as their own region):", ", ".join(unknown))
    data = {
        "source": f"geoBoundaries gbOpen {cfg['iso3']} ADM0 + ADM1; places: OpenStreetMap Nominatim / config ({time.strftime('%Y-%m-%d')})",
        "tolerance_deg": tol,
        "bbox": [round(v, 4) for v in bbox],
        "mid_lat": round((bbox[1]+bbox[3])/2, 2),   # equirectangular: x = (lon-bbox0)*K*cos(mid_lat), y = (bbox3-lat)*K
        "country": [r for f in adm0["features"] for r in rings(f["geometry"], tol, min_area)],
        "municipalities": [{"name": f["properties"]["shapeName"], "group": groups.get(f["properties"]["shapeName"], f["properties"]["shapeName"]),
                            "rings": rings(f["geometry"], tol, min_area)} for f in adm1["features"]],
        "places": {n: v for n, v in cfg["places"].items() if v},
    }
    json.dump(data, open(out, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    n = sum(len(r) for r in data["country"]) + sum(len(r) for m in data["municipalities"] for r in m["rings"])
    print(f"wrote {out} | country rings {len(data['country'])} | regions {len(data['municipalities'])} | points {n} | places {len(data['places'])}")

main()
