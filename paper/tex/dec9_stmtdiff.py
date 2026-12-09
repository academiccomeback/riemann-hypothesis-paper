#!/usr/bin/env python
"""Word-level diff of the printed statement of given labels between the 2 Dec edition and now.
  python -X utf8 paper/tex/dec9_stmtdiff.py LABEL [LABEL ...]"""
import difflib, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dec9_diff as D

idx = {}
for line in open(os.path.join(D.TEX, 'reviews', 'label_index.tsv'), encoding='utf-8', errors='replace'):
    p = line.rstrip('\n').split('\t')
    if len(p) >= 2:
        idx[p[0]] = p[1]
for lab in sys.argv[1:]:
    key = idx.get(lab)
    if not key:
        print(lab, 'NOT IN INDEX'); continue
    snap, sp = D.earliest_snapshot(key)
    now, _ = D.parse(open(os.path.join(D.SEC, key + '.tex'), encoding='utf-8', errors='replace').read())
    old, _ = D.parse(open(sp, encoding='utf-8', errors='replace').read()) if sp else ({}, [])
    a = (old.get(lab) or {}).get('body', '').split()
    b = (now.get(lab) or {}).get('body', '').split()
    print('=====', lab, key, 'words', len(a), '->', len(b))
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            continue
        ctx = ' '.join(a[max(0, i1 - 6):i1])
        print('  ...%s  [-%s-]  {+%s+}' % (ctx[-60:], ' '.join(a[i1:i2])[:260], ' '.join(b[j1:j2])[:260]))
