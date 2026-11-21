#!/usr/bin/env python3
"""Read a page, or save a preview of page-copy.html, straight from disk through the WordPress REST API (Stage 3).

  python3 -I shared/tools/wp-page.py status   <Country> <product>              public read, no password needed
  python3 -I shared/tools/wp-page.py auth     <Country>                        checks the Application Password
  python3 -I shared/tools/wp-page.py fetch    <Country> <product>              saved content → P/live-page.html
  python3 -I shared/tools/wp-page.py preview  <Country> <product> --user-ok    page-copy.html → a preview (autosave)
  products: lunch-talks · customized-corporate · corporate-training           add --json for one JSON object

Why: the browser pane cannot reach a local server (tested 2026-11-18, -20 and -21), so pages were hand-copied into the
editor in checked 1100-character slices. This replaces that (shared/archive/RESTRUCTURE-PLAN.md D7).

Password: a WordPress **Application Password** that the USER creates (wp-admin → Users → Profile → Application
Passwords) and saves in `shared/secrets/<country>.json` as {"user": "<login>", "app_password": "xxxx xxxx …"}. That
folder is git-ignored. The agent never types, prints or asks for the password in chat.

Safety:
  * `preview` runs only with --user-ok (the user said yes in chat for this page, this time).
  * It writes ONLY an autosave (POST /wp/v2/pages/<ID>/autosaves) and never calls the plain page endpoint, so a
    published page stays exactly as it is (checked before and after). On a DRAFT page, WordPress saves the autosave
    into the draft itself (= Save Draft), which the rules allow; a published page is never touched.
  * The post ID comes from DOMAIN.md; the saved page must have exactly one Avada Code Block (the first paste of a
    page with old builder content is still done in the editor: products/corporate-training/WORKFLOW.md Stage 3).
  * Yoast and Avada page options are NOT sent (set them in the editor with kti.seo at Stage 6).
"""
import argparse, base64, hashlib, json, os, re, subprocess, sys, urllib.error, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import kti_build as kb

ID_ROW = {"lunch-talks": "staging post id", "customized-corporate": "page post id",
          "corporate-training": "course staging post id"}
UA = "kti-wp-page/1.0 (+python urllib)"


def sha16(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()[:16]


def code_block(raw):
    blocks = re.findall(r"\[fusion_code[^\]]*\]([\s\S]*?)\[/fusion_code\]", raw or "")
    return blocks


def decode(b64):
    return base64.b64decode(b64.strip()).decode("utf-8")


class WP:
    def __init__(self, site, auth=None):
        self.site, self.auth = site.rstrip("/"), auth

    def call(self, method, path, body=None):
        url = f"{self.site}/wp-json/wp/v2/{path}"
        if method == "POST" and not re.fullmatch(r"pages/\d+/autosaves", path.split("?")[0]):
            raise SystemExit(f"refused: this tool only POSTs to pages/<ID>/autosaves, not {path}")
        data = json.dumps(body).encode() if body is not None else None
        h = {"User-Agent": UA, "Accept": "application/json"}
        if data:
            h["Content-Type"] = "application/json"
        if self.auth:
            h["Authorization"] = "Basic " + base64.b64encode(f"{self.auth[0]}:{self.auth[1]}".encode()).decode()
        req = urllib.request.Request(url, data=data, method=method, headers=h)
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            msg = e.read(300).decode("utf-8", "replace")
            raise SystemExit(f"HTTP {e.code} from {path.split('?')[0]}: {msg}")


def secrets(country_dir):
    name = os.path.basename(country_dir).lower()
    path = os.path.join(ROOT, "shared", "secrets", f"{name}.json")
    if not os.path.exists(path):
        raise SystemExit(f"no {os.path.relpath(path, ROOT)}: the user creates an Application Password and saves it there "
                         '({"user": "<login>", "app_password": "<the password>"}). Never in chat.')
    d = json.load(open(path, encoding="utf-8"))
    return d["user"], d["app_password"]


def setup(a, need_auth):
    country_dir = os.path.join(ROOT, "countries", a.country.replace(" ", "-"))
    if not os.path.isdir(country_dir):
        hits = [d for d in os.listdir(os.path.join(ROOT, "countries")) if d.lower() == a.country.replace(" ", "-").lower()]
        if not hits:
            raise SystemExit(f"no countries/{a.country}/")
        country_dir = os.path.join(ROOT, "countries", hits[0])
    pdir = os.path.join(country_dir, getattr(a, "product", "") or "")
    product = getattr(a, "product", None)
    site = kb.site(pdir if product else os.path.join(country_dir, "lunch-talks"))
    pid = site.number(ID_ROW[product]) if product else None
    return WP(site.url_site, secrets(country_dir) if need_auth else None), pdir, pid


def out(res, as_json):
    if as_json:
        print(json.dumps(res, ensure_ascii=False, indent=1))
    else:
        for k, v in res.items():
            print(f"{k}: {v}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sp = ap.add_subparsers(dest="cmd", required=True)
    for name in ("status", "fetch", "preview"):
        p = sp.add_parser(name); p.add_argument("country"); p.add_argument("product", choices=list(ID_ROW))
        p.add_argument("--json", action="store_true")
    sp.choices["preview"].add_argument("--user-ok", action="store_true")
    au = sp.add_parser("auth"); au.add_argument("country"); au.add_argument("--json", action="store_true")
    a = ap.parse_args()

    if a.cmd == "auth":
        wp, _, _ = setup(a, True)
        me = wp.call("GET", "users/me?context=edit&_fields=id,name,roles")
        return out({"ok": True, "user": me.get("name"), "roles": me.get("roles")}, a.json)

    if a.cmd == "status":
        wp, pdir, pid = setup(a, False)
        p = wp.call("GET", f"pages/{pid}?_fields=id,status,modified,template,link,title")
        return out({"id": pid, "status": p.get("status"), "modified": p.get("modified"), "template": p.get("template"),
                    "link": p.get("link"), "title": (p.get("title") or {}).get("rendered")}, a.json)

    wp, pdir, pid = setup(a, True)
    page = wp.call("GET", f"pages/{pid}?context=edit&_fields=id,status,modified,content,link")
    raw = page["content"]["raw"]
    blocks = code_block(raw)
    live_sha = sha16(decode(blocks[0])) if len(blocks) == 1 else None

    if a.cmd == "fetch":
        dst = os.path.join(pdir, "live-page.html")
        if os.path.exists(dst):
            dirty = subprocess.run(["git", "-C", ROOT, "status", "--porcelain", "--", dst], capture_output=True, text=True).stdout
            if dirty.strip():
                raise SystemExit(f"{os.path.relpath(dst, ROOT)} has changes git doesn't have yet: commit it first")
        open(dst, "w", encoding="utf-8").write(raw)
        return out({"wrote": os.path.relpath(dst, ROOT), "bytes": len(raw.encode()), "status": page["status"],
                    "modified": page["modified"], "code_blocks": len(blocks), "code_block_sha": live_sha,
                    "next": "commit it (git add + commit) before pasting"}, a.json)

    # preview
    if not a.user_ok:
        raise SystemExit("preview needs --user-ok: ask the user first (in chat), for this page, this time")
    if len(blocks) != 1:
        raise SystemExit(f"the saved page has {len(blocks)} Code Blocks (need exactly 1): do the first paste in the editor")
    new = open(os.path.join(pdir, "page-copy.html"), encoding="utf-8").read()
    b64 = base64.b64encode(new.encode("utf-8")).decode()
    new_raw = re.sub(r"(\[fusion_code[^\]]*\])[\s\S]*?(\[/fusion_code\])", lambda m: m.group(1) + b64 + m.group(2), raw, count=1)
    wp.call("POST", f"pages/{pid}/autosaves", {"content": new_raw})
    after = wp.call("GET", f"pages/{pid}?context=edit&_fields=id,status,modified,content")
    autos = wp.call("GET", f"pages/{pid}/autosaves?context=edit")
    auto_raw = (autos[0]["content"]["raw"] if autos else "") if page["status"] != "draft" else after["content"]["raw"]
    ab = code_block(auto_raw)
    saved_sha = sha16(decode(ab[0])) if len(ab) == 1 else None
    unchanged = page["status"] == "draft" or (after["content"]["raw"] == raw and after["modified"] == page["modified"])
    res = {"id": pid, "mode": "draft saved" if page["status"] == "draft" else "preview only", "sha": sha16(new),
           "saved_sha": saved_sha, "ok": saved_sha == sha16(new), "live_unchanged": unchanged,
           "preview_url": f"{page['link']}{'&' if '?' in page['link'] else '?'}preview=true"}
    if not unchanged:
        res["WARNING"] = "the live page changed: tell the user at once"
    out(res, a.json)
    sys.exit(0 if res["ok"] and unchanged else 1)


if __name__ == "__main__":
    main()
