#!/usr/bin/env python3
"""Batches for the SEPARATE STATEMENT AUDIT of the Parts that never had one (IV, V, VI, IX, X, XII, Appendix A.2 to
A.12), plus the statements of the closing pass of 30 Nov 2026 that were not audited (the files Fable closed in Parts VII
and XIII).

  python -X utf8 full_audit_batches.py [--size 42]

Left out: results already audited on 30 Nov (the closing-pass audits and the random sample). A file is never split over
two batches and never appears in two batches, so batches can run at the same time without two auditors editing one
file. Output: paper/workflows/args/full_audit_batches.json = list of
  {"tag", "part", "keys": [file keys], "n", "only": "KEY: label, label; KEY: ..."}
"""
import io, os, re, sys, glob, json, collections

HERE = os.path.dirname(os.path.abspath(__file__))
SEC = os.path.join(HERE, 'sections')
ARGS = os.path.join(os.path.dirname(HERE), 'workflows', 'args')
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
SIZE = int(sys.argv[sys.argv.index('--size') + 1]) if '--size' in sys.argv else 42
LABRE = re.compile(r'(?:res|def|rem):[A-Za-z0-9_.\-]+')


def natural(key):
    return [int(t) if t.isdigit() else t for t in re.split(r'(\d+)', key)]


def part_of(key):
    return int(re.match(r'P(\d+)_', key).group(1))


done = set()
for p in glob.glob(os.path.join(ARGS, 'closure_audit_[0-9].json')):
    for b in json.load(open(p, encoding='utf-8')):
        done.update(LABRE.findall(b.get('only', '')))
sp = os.path.join(ARGS, 'sample_audit_SG.json')
if os.path.isfile(sp):
    for labs in json.load(open(sp, encoding='utf-8')).get('sample', {}).values():
        done.update(labs)

batches = []


def add(tag_prefix, part, files):
    """files: list of (key, labels); pack whole files into batches of about SIZE results."""
    cur, n, k = [], 0, 0
    for key, labs in files:
        if not labs:
            continue
        if cur and n + len(labs) > SIZE * 1.3:
            k += 1
            batches.append({'tag': '%s%d_%02d' % (tag_prefix, part, k), 'part': part, 'keys': [c[0] for c in cur], 'n': n,
                            'only': '; '.join('%s: %s' % (c[0], ', '.join(c[1])) for c in cur)})
            cur, n = [], 0
        cur.append((key, labs)); n += len(labs)
    if cur:
        k += 1
        batches.append({'tag': '%s%d_%02d' % (tag_prefix, part, k), 'part': part, 'keys': [c[0] for c in cur], 'n': n,
                        'only': '; '.join('%s: %s' % (c[0], ', '.join(c[1])) for c in cur)})


keys = sorted((os.path.basename(p)[:-4] for p in glob.glob(os.path.join(SEC, '*.tex'))), key=natural)
for part in (4, 5, 6, 9, 10, 12, 15):
    files = []
    for key in [k for k in keys if part_of(k) == part and k != 'P15_S1']:
        s = open(os.path.join(SEC, key + '.tex'), encoding='utf-8', errors='replace').read()
        labs = [('res:' + l) for l in re.findall(r'\\label\{res:([^}]*)\}', s) if not l.lower().endswith('ledger')]
        files.append((key, [l for l in labs if l not in done]))
    add('FA', part, files)

# statements of the closing pass in the files Fable closed (Parts VII and XIII; Part VI is covered above)
cp = os.path.join(HERE, 'reviews', 'closure', 'closure_results.json')
if os.path.isfile(cp):
    fable = sorted({k for r in json.load(open(cp, encoding='utf-8')) if r.get('model') == 'fable' for k in r.get('keys', [])}, key=natural)
    by_part = collections.defaultdict(list)
    for key in fable:
        if part_of(key) in (4, 5, 6, 9, 10, 12, 15):
            continue
        md_path = os.path.join(HERE, 'reviews', 'closure', key + '.closure.md')
        tex = open(os.path.join(SEC, key + '.tex'), encoding='utf-8', errors='replace').read()
        have = set(re.findall(r'\\label\{([^}]*)\}', tex))
        md = open(md_path, encoding='utf-8', errors='replace').read() if os.path.isfile(md_path) else ''
        m = re.search(r'^##\s*CHANGED OR ADDED RESULTS.*?$(.*?)(?=^##\s|\Z)', md, re.S | re.M | re.I)
        labs = []
        for l in LABRE.findall(m.group(1) if m else ''):
            l = l.rstrip('.')
            if l in have and l not in labs and not l.lower().endswith('ledger'):
                labs.append(l)
        by_part[part_of(key)].append((key, labs))
    for part in sorted(by_part):
        add('FC', part, by_part[part])

out = os.path.join(ARGS, 'full_audit_batches.json')
json.dump(batches, open(out, 'w', encoding='utf-8'), indent=1)
per = collections.Counter(); cnt = collections.Counter()
for b in batches:
    per[b['tag'].split('_')[0]] += b['n']; cnt[b['tag'].split('_')[0]] += 1
print('batches:', len(batches), 'results:', sum(b['n'] for b in batches))
for t in sorted(per, key=natural):
    print('  %-6s batches %2d results %4d' % (t, cnt[t], per[t]))
seen = collections.Counter(k for b in batches for k in b['keys'])
print('files in more than one batch:', [k for k, v in seen.items() if v > 1])
print('largest batch:', max(b['n'] for b in batches), 'smallest:', min(b['n'] for b in batches))
print('written:', out)
