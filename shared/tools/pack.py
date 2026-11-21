#!/usr/bin/env python3
"""Compress a file (or a shared/tools/mkdiff.py JSON diff) for sending into the browser (run JS in the editor tab).
Usage: python3 -I shared/tools/pack.py <file>   -> prints base64(gzip(file)) and its sha256[:16]"""
import base64, gzip, hashlib, sys
d = open(sys.argv[1], 'rb').read()
print(base64.b64encode(gzip.compress(d, 9)).decode())
print('# bytes', len(d), 'sha', hashlib.sha256(d).hexdigest()[:16], file=sys.stderr)
