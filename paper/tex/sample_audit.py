#!/usr/bin/env python3
"""Draw a random sample of printed statements for a SAMPLE AUDIT against the Lean, and write the workflow script that
runs it (a copy of paper/workflows/statement_audit.js with the batches embedded).

  python -X utf8 sample_audit.py [--parts 4,5,9,10,12,15] [--n 90] [--seed 20261130] [--tag SG] [--model opus]

Sampled: numbered results (theorem, proposition, lemma, corollary, definition, construction) of the given Parts that
(a) existed before the closing pass of 30 Nov 2026 (labels of the build copies of 29 Nov), (b) were not changed or added
by that pass, (c) carry a \\Lean line. P15_S1 (Appendix A.1) is left out: it belongs to the audited Part 0 / Part I set.
The sample is stratified by Part in proportion to the number of eligible results, drawn file by file (about five per
file) so that an auditor opens few files. Two batches. Output: paper/workflows/sample_audit_<tag>.js and
paper/workflows/args/sample_audit_<tag>.json (the sample, for the record).
"""
import io, os, re, sys, glob, json, math, random, collections

HERE = os.path.dirname(os.path.abspath(__file__))
SEC = os.path.join(HERE, 'sections')
OLD = os.path.join(HERE, 'build', 'working_20261129')
WF = os.path.join(os.path.dirname(HERE), 'workflows')
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')


def opt(name, default=None):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


def natural(key):
    return [int(t) if t.isdigit() else t for t in re.split(r'(\d+)', key)]


parts = [int(x) for x in opt('--parts', '4,5,9,10,12,15').split(',')]
N = int(opt('--n', '90'))
seed = int(opt('--seed', '20261130'))
tag = opt('--tag', 'SG')
model = opt('--model', 'opus')
rng = random.Random(seed)

old_labels = set()
for p in glob.glob(os.path.join(OLD, 'body*.tex')):
    old_labels.update(re.findall(r'\\label\{([^}]*)\}', open(p, encoding='utf-8', errors='replace').read()))
touched = set()
cp = os.path.join(HERE, 'reviews', 'closure', 'closure_results.json')
if os.path.isfile(cp):
    for r in json.load(open(cp, encoding='utf-8')):
        for x in r.get('changed_or_added') or []:
            touched.update(re.findall(r'(?:res|def|rem):[A-Za-z0-9_.\-]+', x))
touched = {t.rstrip('.') for t in touched}
for p in glob.glob(os.path.join(HERE, 'reviews', 'closure', '*.closure.md')):
    md = open(p, encoding='utf-8', errors='replace').read()
    m = re.search(r'^##\s*CHANGED OR ADDED RESULTS.*?$(.*?)(?=^##\s|\Z)', md, re.S | re.M | re.I)
    if m:
        touched.update(t.rstrip('.') for t in re.findall(r'(?:res|def|rem):[A-Za-z0-9_.\-]+', m.group(1)))

ENV = re.compile(r'\\begin\{(theorem|proposition|lemma|corollary|definition|construction)\}')
elig = collections.OrderedDict()   # key -> labels
for path in sorted(glob.glob(os.path.join(SEC, '*.tex')), key=lambda p: natural(os.path.basename(p))):
    key = os.path.basename(path)[:-4]
    part = int(re.match(r'P(\d+)_', key).group(1))
    if part not in parts or key == 'P15_S1':
        continue
    s = open(path, encoding='utf-8', errors='replace').read()
    labs = []
    for m in ENV.finditer(s):
        lm = re.compile(r'\\label\{(res:[^}]*)\}').search(s, m.end(), m.end() + 500)
        if not lm:
            continue
        lab = lm.group(1)
        e = s.find('\\end{%s}' % m.group(1), lm.end())
        if e < 0 or '\\Lean{' not in s[e:e + 400]:
            continue
        if lab in old_labels and lab not in touched and not lab.lower().endswith('ledger'):
            labs.append(lab)
    if labs:
        elig[key] = labs

per_part = collections.Counter()
for k, v in elig.items():
    per_part[int(re.match(r'P(\d+)_', k).group(1))] += len(v)
total = sum(per_part.values())
quota = {p: max(1, round(N * per_part[p] / total)) for p in per_part}
sample = collections.OrderedDict()
for p in sorted(per_part):
    files = [k for k in elig if int(re.match(r'P(\d+)_', k).group(1)) == p]
    rng.shuffle(files)
    need = quota[p]
    nfiles = min(len(files), max(1, math.ceil(need / 5)))
    chosen = sorted(files[:nfiles], key=natural)
    per_file = math.ceil(need / nfiles)
    got = 0
    for k in chosen:
        take = min(per_file, need - got, len(elig[k]))
        picks = sorted(rng.sample(elig[k], take), key=lambda l: elig[k].index(l))
        if picks:
            sample[k] = picks
            got += len(picks)
    # top up from other files if a file was short
    rest = [k for k in files[nfiles:]]
    while got < need and rest:
        k = rest.pop()
        take = min(need - got, len(elig[k]))
        sample[k] = sorted(rng.sample(elig[k], take), key=lambda l: elig[k].index(l))
        got += take

keys = sorted(sample, key=natural)
half = sum(len(sample[k]) for k in keys) / 2
batches, cur, n = [], [], 0
for k in keys:
    cur.append(k)
    n += len(sample[k])
    if n >= half and not batches:
        batches.append(cur)
        cur = []
batches.append(cur)
NOTE = ('This is a SAMPLE AUDIT. The results below were drawn at random to measure how often a printed statement of these '
        'Parts differs from the Lean. Each was written by one model and reviewed once against the Lean by a second model; no '
        'separate audit pass has compared it with the Lean since. Judge each strictly and on its own evidence: read the first '
        'Lean root on its Lean line and unfold the definitions it uses as deep as needed. Report EXACT, DEVIATION or WRONG '
        'for each, and NOT CHECKED rather than a guess. Correct what you find, as the assignment says. Do not touch anything '
        'outside the listed results.')
out = []
for i, b in enumerate([x for x in batches if x]):
    out.append({'tag': '%s_%s' % (tag, 'ab'[i]), 'part': int(re.match(r'P(\d+)_', b[0]).group(1)), 'keys': b,
                'only': '; '.join('%s: %s' % (k, ', '.join(sample[k])) for k in b), 'note': NOTE, 'model': model})
json.dump({'seed': seed, 'parts': parts, 'eligible': dict(per_part), 'quota': quota, 'sample': sample, 'batches': out},
          open(os.path.join(WF, 'args', 'sample_audit_%s.json' % tag), 'w', encoding='utf-8'), indent=1)
js = open(os.path.join(WF, 'statement_audit.js'), encoding='utf-8').read()
old = 'const BATCHES = Array.isArray(args) ? args : []'
assert old in js
js = js.replace(old, 'const BATCHES = ' + json.dumps(out, ensure_ascii=False))
js = js.replace("name: 'rh-paper-statement-audit'", "name: 'rh-paper-sample-audit-%s'" % tag)
sent = 'They were changed or added by a later edit, after an earlier audit had found the rest exact: '
assert sent in js
js = js.replace(sent, 'They are a random sample of the results of these files: ')
open(os.path.join(WF, 'sample_audit_%s.js' % tag), 'w', encoding='utf-8').write(js)
print('eligible per Part:', dict(sorted(per_part.items())), 'total', total)
print('quota:', quota)
for b in out:
    print(b['tag'], 'files', len(b['keys']), 'results', sum(len(sample[k]) for k in b['keys']), b['keys'])
print('written:', os.path.join(WF, 'sample_audit_%s.js' % tag))
