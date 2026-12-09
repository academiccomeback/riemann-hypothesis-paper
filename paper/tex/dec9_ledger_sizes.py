#!/usr/bin/env python
"""One line per open Ledger remark: file, label, length, the sizes it declares.
Run from the project root:  python -X utf8 paper/tex/dec9_ledger_sizes.py [--text KEY]
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dec9_diff as D

rows = json.load(open(os.path.join(D.ROOT, 'paper', 'workflows', 'args', 'dec9_diff.json'), encoding='utf8'))
want = sys.argv[sys.argv.index('--text') + 1] if '--text' in sys.argv else None
out = []
for r in rows:
    if not r['ledger'] or r['key'] == 'P16_S15':
        continue
    t = open(os.path.join(D.SEC, r['key'] + '.tex'), encoding='utf-8').read()
    now, _ = D.parse(t)
    for l in r['ledger']:
        b = now[l]['body']
        nums = re.findall(r'([\d,]{2,})\s+(?:declarations|lines)', b)
        items = len(re.findall(r'\\item', b))
        out.append(dict(key=r['key'], label=l, chars=len(b), items=items, sizes=nums[:8], title=now[l]['title']))
        if want == r['key']:
            print('=====', l, '\n', b, '\n')
        elif want is None:
            print(r['key'], '|', l, '|', len(b), 'ch |', items, 'items | sizes:', ','.join(nums[:8]), '|', now[l]['title'][:60])
json.dump(out, open(os.path.join(D.ROOT, 'paper', 'workflows', 'args', 'dec9_ledger.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=0)
