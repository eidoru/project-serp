#!/usr/bin/env python3
"""Write a ctcBackup() result to disk (the reverse of products/lunch-talks/tools/pack.py).

  python3 -I tools/unpack.py <out.html> [<expected sha>] < b64.txt     (or paste the b64 as the 3rd argument)

ctcBackup() (tools/ctc-browser-helpers.js) returns {b64, sha, bytes}: b64 = base64(gzip(raw post content)),
sha = sha256[:16] of the raw content. This writes the raw content and checks the sha. Never overwrites a file.
"""
import base64, gzip, hashlib, sys
from pathlib import Path

if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
    print(__doc__)
    sys.exit(2)
out = Path(sys.argv[1])
want = sys.argv[2] if len(sys.argv) > 2 else None
b64 = sys.argv[3] if len(sys.argv) > 3 else sys.stdin.read()
if out.exists():
    sys.exit(f"error: {out} exists; backups are never overwritten (use the next letter: …b, …c)")
data = gzip.decompress(base64.b64decode(b64.strip()))
sha = hashlib.sha256(data).hexdigest()[:16]
if want and sha != want:
    sys.exit(f"error: sha {sha} ≠ expected {want}; nothing written")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_bytes(data)
print(f"wrote {out} ({len(data)} bytes, sha {sha})")
