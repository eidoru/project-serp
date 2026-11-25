#!/usr/bin/env python3
"""FALLBACK ONLY (shared/PIPELINE.md → The bridge): compress a file for copying into the browser by hand, in checked
≤1100-character slices, when the bridge (shared/tools/bridge.py) cannot be used. Slow and costly: say so in the audit row.
Usage: python3 -I shared/tools/pack.py <file>   -> prints base64(gzip(file)) and its sha256[:16]"""
import base64, gzip, hashlib, sys
d = open(sys.argv[1], 'rb').read()
print(base64.b64encode(gzip.compress(d, 9)).decode())
print('# bytes', len(d), 'sha', hashlib.sha256(d).hexdigest()[:16], file=sys.stderr)
