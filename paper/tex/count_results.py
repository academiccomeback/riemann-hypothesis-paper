import json, re, glob, os, sys, collections
ROOT = r'E:\Riemann Hypothesis'
RES = re.compile(r'\\label\{res:([^}]*)\}')
nat = lambda k: [int(t) if t.isdigit() else t for t in re.split(r'(\d+)', k)]
out = {}
for part in [int(a) for a in sys.argv[1:]]:
    rows = []
    for p in sorted(glob.glob(os.path.join(ROOT, 'paper', 'tex', 'sections', f'P{part}_*.tex')), key=lambda p: nat(os.path.basename(p))):
        key = os.path.basename(p)[:-4]
        src = open(p, encoding='utf-8', errors='replace').read()
        n = len([l for l in RES.findall(src) if not l.lower().endswith('ledger')])
        rev = os.path.exists(os.path.join(ROOT, 'paper', 'tex', 'reviews', key + '.review.md'))
        rows.append((key, n, rev))
    print(f'Part {part}: {len(rows)} files, {sum(n for _, n, _ in rows)} results;', ' '.join(f'{k}={n}{"" if r else "(no review)"}' for k, n, r in rows))
    # greedy batches of about 40 results, in file order
    batches, cur, tot = [], [], 0
    for k, n, r in rows:
        if cur and tot + n > 46:
            batches.append(cur); cur, tot = [], 0
        cur.append(k); tot += n
    if cur:
        batches.append(cur)
    cnt = dict((k, n) for k, n, _ in rows)
    args = [{'tag': f'P{part}_{chr(97 + i)}', 'part': part, 'keys': b} for i, b in enumerate(batches)]
    for a in args:
        print('   ', a['tag'], sum(cnt[k] for k in a['keys']), a['keys'])
    out[part] = args
    os.makedirs(os.path.join(ROOT, 'paper', 'workflows', 'args'), exist_ok=True)
    json.dump(args, open(os.path.join(ROOT, 'paper', 'workflows', 'args', f'audit_P{part}.json'), 'w', encoding='utf-8'), indent=1)
