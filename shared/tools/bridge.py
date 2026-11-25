#!/usr/bin/env python3
"""Move text between disk and the browser without it passing through the agent's context (written 2026-11-26).

  python3 -I shared/tools/bridge.py serve [--port 8765]          the local server (Claude: preview_start "kti-bridge")
  python3 -I shared/tools/bridge.py send <file> --site <URL> [--key K]   stage a file; prints the short URL to open
  python3 -I shared/tools/bridge.py take <key> <dest> [--sha S]   copy a received payload into the project
  python3 -I shared/tools/bridge.py list                          what is staged and received

Why: a browser tab on the site cannot fetch from a local server (tested 2026-11-18, -20, -21), so pages, backups and
forms were copied by hand in checked 1100-character slices (dozens of tool calls, and an 8.9 KB copy once went wrong).
A top-level page load of localhost does work (New Zealand, 2026-11-24), and a URL fragment (#…) is never sent to any
server. So:
  disk → browser: `send` stages the file; open http://127.0.0.1:<port>/send/<key>; that page jumps to
                  <site>/robots.txt#kti=<key>.<sha>.<gzip-b64>; there, `kti.receive()` (or the short snippet in
                  shared/PIPELINE.md → The bridge) unpacks it, checks the sha and keeps it in localStorage['kti:<key>']
                  (key ktiTools: installs the browser helpers).
  browser → disk: in a site tab, `kti.toDisk('<key>', text)` jumps to http://127.0.0.1:<port>/recv#<key>.<sha>.<b64>;
                  that page posts the fragment to this server (same origin), which checks the sha and keeps it in the
                  inbox; `take` copies it into place.
Only 127.0.0.1. Payloads live in shared/tools/.bridge/ (git-ignored). Nothing here touches a website.
"""
import argparse, base64, gzip, hashlib, html, json, os, re, shutil, subprocess, sys, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BOX = HERE / ".bridge"
OUT, INBOX = BOX / "out", BOX / "in"
KEY = re.compile(r"^[A-Za-z0-9_-]{1,40}$")
MAX = 8 * 1024 * 1024


def sha16(data):
    return hashlib.sha256(data).hexdigest()[:16]


def pack(data):
    return base64.b64encode(gzip.compress(data, 9)).decode()


def unpack(b64):
    return gzip.decompress(base64.b64decode(b64))


PAGE = """<!doctype html><meta charset="utf-8"><title>{title}</title>
<body style="font:15px system-ui;margin:40px;max-width:760px">{body}</body>"""

RECV_JS = """<script>
(async () => {
  const h = location.hash.slice(1), out = document.getElementById('out');
  if (!h) { out.textContent = 'waiting: nothing in the fragment'; document.title = 'kti-bridge: empty'; return; }
  const r = await fetch('/recv', {method: 'POST', body: h});
  const j = await r.json();
  history.replaceState(null, '', location.pathname);
  out.textContent = JSON.stringify(j);
  document.title = (j.ok ? 'kti-bridge: saved ' : 'kti-bridge: FAILED ') + (j.key || '') + ' ' + (j.sha || j.error || '');
})();
</script>"""


class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        sys.stderr.write("bridge: " + fmt % args + "\n")

    def reply(self, code, body, ctype="text/html; charset=utf-8"):
        data = body.encode() if isinstance(body, str) else body
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        path = urlparse(self.path).path
        if path in ("/", "/index.html"):
            staged = sorted(p.stem for p in OUT.glob("*.json")) if OUT.exists() else []
            got = sorted(p.name for p in INBOX.iterdir()) if INBOX.exists() else []
            return self.reply(200, PAGE.format(title="kti-bridge", body=(
                "<h1>kti-bridge</h1><p>Running on 127.0.0.1. Staged: " + (", ".join(staged) or "none")
                + ". Received: " + (", ".join(got) or "none") + ".</p>")))
        m = re.fullmatch(r"/send/([A-Za-z0-9_-]{1,40})", path)
        if m:
            f = OUT / f"{m.group(1)}.json"
            if not f.exists():
                return self.reply(404, PAGE.format(title="kti-bridge: not staged", body="Not staged: run bridge.py send"))
            d = json.loads(f.read_text())
            target = f"{d['site'].rstrip('/')}/robots.txt#kti={d['key']}.{d['sha']}.{d['b64']}"
            return self.reply(200, PAGE.format(title=f"kti-bridge: sending {d['key']}", body=(
                f"<p>Sending {html.escape(d['key'])} ({d['bytes']} bytes, sha {d['sha']}) to {html.escape(d['site'])} …</p>"
                f"<script>location.replace({json.dumps(target)})</script>")))
        if path == "/recv":
            return self.reply(200, PAGE.format(title="kti-bridge: receiving", body="<pre id=out>…</pre>" + RECV_JS))
        return self.reply(404, "not found", "text/plain")

    def do_POST(self):
        if urlparse(self.path).path != "/recv":
            return self.reply(404, "not found", "text/plain")
        n = int(self.headers.get("Content-Length") or 0)
        if n > MAX:
            return self.reply(413, json.dumps({"ok": False, "error": "too big"}), "application/json")
        try:
            key, sha, b64 = self.rfile.read(n).decode().split(".", 2)
            if not KEY.match(key):
                raise ValueError("bad key")
            data = unpack(b64)
            got = sha16(data)
            if got != sha:
                raise ValueError(f"sha {got} ≠ {sha}")
            INBOX.mkdir(parents=True, exist_ok=True)
            (INBOX / key).write_bytes(data)
            res = {"ok": True, "key": key, "sha": got, "bytes": len(data)}
        except Exception as e:                                  # noqa: BLE001 (report any failure to the page)
            res = {"ok": False, "error": str(e)[:200]}
        self.reply(200, json.dumps(res), "application/json")


def cmd_serve(a):
    OUT.mkdir(parents=True, exist_ok=True)
    INBOX.mkdir(parents=True, exist_ok=True)
    print(f"kti-bridge on http://127.0.0.1:{a.port}/ (payloads in {BOX.relative_to(ROOT)})", flush=True)
    ThreadingHTTPServer(("127.0.0.1", a.port), Handler).serve_forever()


def cmd_send(a):
    src = Path(a.file)
    data = src.read_bytes()
    if len(data) > MAX:
        sys.exit(f"{src} is {len(data)} bytes; the limit is {MAX}")
    key = a.key or re.sub(r"[^A-Za-z0-9_-]", "-", src.stem)[:40]
    if not KEY.match(key):
        sys.exit(f"bad key {key!r}: letters, digits, - and _ only, at most 40")
    site = a.site.rstrip("/")
    if not re.fullmatch(r"https://[a-z0-9.-]+", site):
        sys.exit(f"--site must be https://<host>, got {site!r}")
    d = {"key": key, "sha": sha16(data), "bytes": len(data), "site": site, "b64": pack(data),
         "file": str(src), "at": time.strftime("%Y-%m-%d %H:%M:%S")}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{key}.json").write_text(json.dumps(d))
    print(json.dumps({"key": key, "sha": d["sha"], "bytes": d["bytes"], "url_chars": len(d["b64"]) + len(site) + 40,
                      "open": f"http://127.0.0.1:{a.port}/send/{key}",
                      "then": f"in that tab (now on {site}): kti.receive() → localStorage['kti:{key}']"}))


def cmd_take(a):
    src = INBOX / a.key
    if not src.exists():
        sys.exit(f"nothing received under {a.key!r} (bridge.py list)")
    data = src.read_bytes()
    got = sha16(data)
    if a.sha and got != a.sha:
        sys.exit(f"sha {got} ≠ expected {a.sha}; nothing written")
    dest = Path(a.dest).resolve()
    if ROOT not in dest.parents:
        sys.exit(f"{dest} is outside the project")
    if dest.exists():
        if dest.name != "live-page.html":
            sys.exit(f"{a.dest} exists; only live-page.html is ever replaced (pass a new path)")
        dirty = subprocess.run(["git", "-C", str(ROOT), "status", "--porcelain", "--", str(dest)],
                               capture_output=True, text=True).stdout
        if dirty.strip():
            sys.exit(f"{a.dest} has changes git doesn't have yet: commit it first")
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dest)
    print(json.dumps({"wrote": str(dest.relative_to(ROOT)), "bytes": len(data), "sha": got}))


def cmd_list(a):
    staged = [{k: v for k, v in json.loads(p.read_text()).items() if k != "b64"} for p in sorted(OUT.glob("*.json"))] \
        if OUT.exists() else []
    got = [{"key": p.name, "bytes": p.stat().st_size, "sha": sha16(p.read_bytes())} for p in sorted(INBOX.iterdir())] \
        if INBOX.exists() else []
    print(json.dumps({"staged": staged, "received": got}, indent=1))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sp = ap.add_subparsers(dest="cmd", required=True)
    s = sp.add_parser("serve"); s.add_argument("--port", type=int, default=8765)
    se = sp.add_parser("send"); se.add_argument("file"); se.add_argument("--site", required=True)
    se.add_argument("--key"); se.add_argument("--port", type=int, default=8765)
    t = sp.add_parser("take"); t.add_argument("key"); t.add_argument("dest"); t.add_argument("--sha")
    sp.add_parser("list")
    a = ap.parse_args()
    {"serve": cmd_serve, "send": cmd_send, "take": cmd_take, "list": cmd_list}[a.cmd](a)


if __name__ == "__main__":
    main()
