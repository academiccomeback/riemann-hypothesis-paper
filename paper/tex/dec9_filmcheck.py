#!/usr/bin/env python
"""Film check after the pass of 9 Dec 2026: Parts 0 and I and the entries res:A.1.1 to res:A.1.7 must be unchanged.

  python -X utf8 paper/tex/dec9_filmcheck.py
Compares sections/P0_*.tex and P1_*.tex byte for byte with build/before_pass4/ (the files as they stood before this
session; they carry the dates of 30 Nov and 2 Dec, the edition the two films rest on), and the statements and proofs
of res:A.1.1 .. res:A.1.7 in P15_S1.tex with build/before_stageD/P15_S1.tex (2 Dec) and build/before_pass4/.
"""
import hashlib, os, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dec9_diff as D

ok = True
for p in sorted(glob.glob(os.path.join(D.SEC, 'P0_*.tex')) + glob.glob(os.path.join(D.SEC, 'P1_*.tex'))):
    k = os.path.basename(p)
    a = open(p, 'rb').read()
    b = open(os.path.join(D.TEX, 'build', 'before_pass4', k), 'rb').read()
    same = a == b
    ok &= same
    print('%-12s %s  sha256 %s' % (k, 'IDENTICAL' if same else 'CHANGED', hashlib.sha256(a).hexdigest()[:16]))
now, _ = D.parse(open(os.path.join(D.SEC, 'P15_S1.tex'), encoding='utf-8', errors='replace').read())
for snap in ('before_stageD', 'before_pass4'):
    old, _ = D.parse(open(os.path.join(D.TEX, 'build', snap, 'P15_S1.tex'), encoding='utf-8', errors='replace').read())
    for i in range(1, 8):
        l = 'res:A.1.%d' % i
        same = l in now and l in old and now[l]['body'] == old[l]['body'] and now[l]['proof'] == old[l]['proof']
        ok &= same
        print('%-12s vs %-14s %s' % (l, snap, 'IDENTICAL' if same else 'CHANGED'))
print('FILM CHECK:', 'PASS (Parts 0 and I and A.1.1 to A.1.7 unchanged)' if ok else 'FAIL')
