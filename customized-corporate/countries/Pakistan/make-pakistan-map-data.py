#!/usr/bin/env python3
"""Builds countries/Pakistan/pakistan-map.json from geoBoundaries gbOpen PAK ADM0 (OpenStreetMap/Wambacher 2017)
+ ADM1 (geoBoundaries/Wikipedia 2019, 7 units incl. Gilgit-Baltistan and Azad Kashmir = Pakistan's de facto extent)
and OpenStreetMap Nominatim city coordinates (looked up 2026-11-19).
Usage: python3 -I make-pakistan-map-data.py <adm0.geojson> <adm1.geojson> <out.json>"""
import json, sys, math

TOL = 0.02  # degrees (~2 km) Douglas-Peucker tolerance: ~0.5 px at the page's map size

def dp(pts, tol):
    if len(pts) < 3: return pts
    a, b = pts[0], pts[-1]
    dx, dy = b[0]-a[0], b[1]-a[1]; L = math.hypot(dx, dy) or 1e-12
    dmax, idx = 0, 0
    for i in range(1, len(pts)-1):
        p = pts[i]
        d = abs(dy*p[0] - dx*p[1] + b[0]*a[1] - b[1]*a[0]) / L if (dx or dy) else math.hypot(p[0]-a[0], p[1]-a[1])
        if d > dmax: dmax, idx = d, i
    if dmax > tol:
        return dp(pts[:idx+1], tol)[:-1] + dp(pts[idx:], tol)
    return [a, b]

def area(r):
    return abs(sum(r[i][0]*r[i+1][1]-r[i+1][0]*r[i][1] for i in range(len(r)-1)))/2

def rings(geom, min_area=0.01):
    polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
    out = []
    for poly in polys:
        outer = poly[0]
        if area(outer) < min_area: continue          # drop tiny islets
        s = dp([[round(x, 4), round(y, 4)] for x, y in outer], TOL)
        if len(s) >= 4: out.append(s)
    return out

adm0 = json.load(open(sys.argv[1])); adm1 = json.load(open(sys.argv[2]))
data = {
  "source": "geoBoundaries gbOpen PAK ADM0 (OSM/Wambacher 2017) + ADM1 (geoBoundaries/Wikipedia 2019); cities: OpenStreetMap Nominatim 2026-11-19",
  "tolerance_deg": TOL,
  "country": rings(adm0["features"][0]["geometry"]),
  "provinces": [{"name": f["properties"]["shapeName"], "rings": rings(f["geometry"])} for f in adm1["features"]],
  "places": {  # [lon, lat]
    "Peshawar": [71.5787, 34.0124], "Islamabad": [73.0652, 33.6938], "Lahore": [74.3142, 31.5657],
    "Faisalabad": [73.0791, 31.4187], "Multan": [71.4720, 30.1978], "Quetta": [67.0008, 30.1916],
    "Karachi": [67.0207, 24.8547]},
}
json.dump(data, open(sys.argv[3], "w"), separators=(",", ":"))
print(sum(len(r) for r in data["country"]), "country points;", sum(len(r) for p in data["provinces"] for r in p["rings"]), "province points")
