#!/usr/bin/env python3
"""Diff two versions of staging-copy.html for the browser.
Usage: python3 -I tools/mkdiff.py old.html new.html > diff.json
Output: {"ops":[[start,end,text],... (descending)], "len":N, "sha":sha256[:16] of the new file}
Apply with ltApply() from tools/lt-browser-helpers.js. Use `timeout 600` for big changes."""
import difflib, json, sys, hashlib
a=open(sys.argv[1],encoding='utf-8').read(); b=open(sys.argv[2],encoding='utf-8').read()
ops=[]
sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag!='equal': ops.append([i1,i2,b[j1:j2]])
print(json.dumps({"ops":ops[::-1],"len":len(b),"sha":hashlib.sha256(b.encode()).hexdigest()[:16]},ensure_ascii=False))
