#!/usr/bin/env python3
"""FALLBACK ONLY: write page content copied out of the browser by hand to disk (the reverse of shared/tools/pack.py).
Normally the bridge does this with no copying: kti.toDisk(…) + bridge.py take (shared/pipeline.md → The bridge).

  python3 -I shared/tools/unpack.py <P>/live-page.html [<expected sha>] < b64.txt     (or the b64 as the 3rd argument)

The browser helpers (kti.backup(), kti.current() packed) give {b64, sha, bytes}: b64 = base64(gzip(raw content)),
sha = sha256[:16] of the raw content. This writes the raw content and checks the sha.
It replaces `live-page.html` only when git has the old one (AGENTS.md rule 4); any other existing file is never
overwritten.
"""
import base64, gzip, hashlib, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kti_git import unsaved                                                                        # noqa: E402

if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
    print(__doc__)
    sys.exit(2)
out = Path(sys.argv[1])
want = sys.argv[2] if len(sys.argv) > 2 else None
b64 = sys.argv[3] if len(sys.argv) > 3 else sys.stdin.read()
if out.exists():
    if out.name != "live-page.html":
        sys.exit(f"error: {out} exists; only live-page.html is ever replaced")
    if unsaved(out):
        sys.exit(f"error: {out} {unsaved(out)}: commit it first")
data = gzip.decompress(base64.b64decode(b64.strip()))
sha = hashlib.sha256(data).hexdigest()[:16]
if want and sha != want:
    sys.exit(f"error: sha {sha} ≠ expected {want}; nothing written")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_bytes(data)
print(f"wrote {out} ({len(data)} bytes, sha {sha}). Now commit it.")
