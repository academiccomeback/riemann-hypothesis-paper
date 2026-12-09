#!/usr/bin/env python3
"""Job list for the closing pass (paper/workflows/closure.js): which section files still carry Ledger remarks,
grouped into jobs of one heavy file or a few light files of the same Part (--limits heavy_chars,heavy_count,group_max,group_chars).

Usage:  python -X utf8 closure_jobs.py [--parts 6,7] [--fable KEY,KEY,...] [--out FILE.json]
Prints a summary; writes the job list (JSON) to --out (default paper/workflows/args/closure_jobs.json).
A job: {"id": "P6_S9_b", "part": 6, "keys": ["P6_S9_b"], "ledger": 9, "chars": 17000, "model": "opus" | "fable"}
"""
import io, os, re, sys, glob, json, collections

HERE = os.path.dirname(os.path.abspath(__file__))
SEC = os.path.join(HERE, 'sections')
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
LEDGER = re.compile(r'\\begin\{remark\}\[[^\]]*[Ll]edger[^\]]*\](.*?)\\end\{remark\}', re.S)


def arg(name, default=None):
    if name in sys.argv:
        return sys.argv[sys.argv.index(name) + 1]
    return default


def natural(key):
    return [int(t) if t.isdigit() else t for t in re.split(r'(\d+)', key)]


def part_of(key):
    return int(re.match(r'P(\d+)_', key).group(1))


parts = arg('--parts')
parts = set(int(x) for x in parts.split(',')) if parts else None
fable = set((arg('--fable') or '').split(',')) - {''}
out = arg('--out', os.path.join(os.path.dirname(HERE), 'workflows', 'args', 'closure_jobs.json'))
HEAVY_CHARS, HEAVY_COUNT, GROUP_MAX, GROUP_CHARS = [int(x) for x in (arg("--limits") or "6000,6,4,9000").split(",")]

files = []
for path in sorted(glob.glob(os.path.join(SEC, '*.tex')), key=lambda p: natural(os.path.basename(p))):
    key = os.path.basename(path)[:-4]
    if parts is not None and part_of(key) not in parts:
        continue
    src = open(path, encoding='utf-8', errors='replace').read()
    items = LEDGER.findall(src)
    if items:
        files.append({'key': key, 'part': part_of(key), 'ledger': len(items), 'chars': sum(len(i) for i in items)})

jobs, group = [], []


def flush():
    global group
    if group:
        jobs.append({'id': group[0]['key'] + ('+' + str(len(group) - 1) if len(group) > 1 else ''), 'part': group[0]['part'],
                     'keys': [g['key'] for g in group], 'ledger': sum(g['ledger'] for g in group),
                     'chars': sum(g['chars'] for g in group), 'model': 'opus'})
        group = []


for f in files:
    heavy = f['chars'] >= HEAVY_CHARS or f['ledger'] >= HEAVY_COUNT or f['key'] in fable
    if heavy:
        flush()
        jobs.append({'id': f['key'], 'part': f['part'], 'keys': [f['key']], 'ledger': f['ledger'], 'chars': f['chars'],
                     'model': 'fable' if f['key'] in fable else 'opus'})
        continue
    if group and (group[0]['part'] != f['part'] or len(group) >= GROUP_MAX or sum(g['chars'] for g in group) + f['chars'] > GROUP_CHARS):
        flush()
    group.append(f)
flush()
jobs.sort(key=lambda j: natural(j['keys'][0]))

os.makedirs(os.path.dirname(out), exist_ok=True)
json.dump(jobs, open(out, 'w', encoding='utf-8'), indent=0)
per = collections.defaultdict(lambda: [0, 0, 0, 0])
for j in jobs:
    p = per[j['part']]
    p[0] += 1; p[1] += len(j['keys']); p[2] += j['ledger']; p[3] += 1 if j['model'] == 'fable' else 0
print('Part  jobs  files  ledger  fable')
for p in sorted(per):
    print(f'{p:>4}  {per[p][0]:>4}  {per[p][1]:>5}  {per[p][2]:>6}  {per[p][3]:>5}')
print(' all ', len(jobs), sum(len(j['keys']) for j in jobs), sum(j['ledger'] for j in jobs), sum(1 for j in jobs if j['model'] == 'fable'))
print('missing fable keys (no Ledger remark in them):', sorted(fable - {k for j in jobs for k in j['keys']}))
print('written:', out)
