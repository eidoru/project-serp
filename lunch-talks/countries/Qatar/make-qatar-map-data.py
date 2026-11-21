#!/usr/bin/env python3
"""Builds countries/Qatar/qatar-map.json from geoBoundaries (gbOpen QAT ADM0 + ADM1, sources: OpenStreetMap/Wambacher,
Qatar Open Data Portal) and OpenStreetMap Nominatim coordinates (looked up 2026-11-18).
Usage: python3 make-qatar-map-data.py <adm0.geojson> <adm1.geojson> <out.json>"""
import json, sys, math

TOL = 0.0012  # degrees (~120 m) Douglas-Peucker tolerance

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

def rings(geom, min_area=2e-5):
    polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
    out = []
    for poly in polys:
        outer = poly[0]
        if area(outer) < min_area: continue          # drop tiny islets
        s = dp([[round(x, 5), round(y, 5)] for x, y in outer], TOL)
        if len(s) >= 4: out.append(s)
    return out

adm0 = json.load(open(sys.argv[1])); adm1 = json.load(open(sys.argv[2]))
GROUP = {"Doha": "Doha", "Al Rayyan": "Al Rayyan", "Al Wakra": "Al Wakrah & Al Daayen", "Al Daayen": "Al Wakrah & Al Daayen",
         "Al Khor and Al Thakhira": "Al Khor & Al Shamal", "Al Shamal": "Al Khor & Al Shamal",
         "Umm Slal": "Umm Salal & Al Shahaniya", "Al Sheehaniya": "Umm Salal & Al Shahaniya"}
data = {
  "source": "geoBoundaries gbOpen QAT ADM0 (OSM/Wambacher 2017) + ADM1 (Qatar Open Data Portal 2015); places: OpenStreetMap Nominatim 2026-11-18",
  "tolerance_deg": TOL,
  "country": rings(adm0["features"][0]["geometry"]),
  "municipalities": [{"name": f["properties"]["shapeName"], "group": GROUP[f["properties"]["shapeName"]], "rings": rings(f["geometry"])} for f in adm1["features"]],
  "places": {  # [lon, lat] from Nominatim (town/suburb/landmark nodes)
    "Doha": [51.5264, 25.2856], "West Bay": [51.5330, 25.3229], "Msheireb": [51.5256, 25.2828], "Al Sadd": [51.5019, 25.2782],
    "Al Rayyan": [51.4346, 25.2966], "Education City": [51.4362, 25.3175], "Aspire Zone": [51.4453, 25.2644], "Al Waab": [51.4704, 25.2591],
    "Al Wakrah": [51.6013, 25.1567], "Mesaieed": [51.5494, 24.9954], "Lusail": [51.5197, 25.4229], "Al Kheesa": [51.4768, 25.4206],
    "Al Khor": [51.5031, 25.6837], "Ras Laffan": [51.5332, 25.8977], "Madinat ash Shamal": [51.2157, 26.1183], "Al Ruwais": [51.2047, 26.1295],
    "Umm Salal Mohammed": [51.4068, 25.4136], "Al Shahaniya": [51.2271, 25.3717], "Dukhan": [50.7876, 25.4189], "Umm Bab": [50.8011, 25.2092]},
}
json.dump(data, open(sys.argv[3], "w"), separators=(",", ":"))
n = sum(len(r) for r in data["country"]) + sum(len(r) for m in data["municipalities"] for r in m["rings"])
print("country rings", len(data["country"]), "| municipalities", len(data["municipalities"]), "| points", n)
