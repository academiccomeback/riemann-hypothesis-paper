#!/usr/bin/env python3
"""Draw a random sample of the statements that Gemini's third closing pass (waves 1 and 2, 5 Dec 2026) changed or
added, for a READ-ONLY sample audit by another system. Writes paper/workflows/args/sample_audit_N3.json only.

  python -X utf8 sample_audit_N3.py [--n 45] [--seed 20261206]

Eligible: labels res:... listed under changed_or_added of a record of closure_pass3_results.json whose file has a
referee3 report, that stand in the file now inside a statement environment followed by a Lean line. Strata by Part
(IV, XII and Appendix A together), quota in proportion to the eligible count, about five per file, files and labels
drawn at random. For the proof look, the two longest printed proofs of each batch are marked (NOT random).
"""
import io, os, re, sys, json, math, random, collections

HERE = os.path.dirname(os.path.abspath(__file__))
SEC = os.path.join(HERE, 'sections')
WF = os.path.join(os.path.dirname(HERE), 'workflows')
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')


def opt(name, default=None):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


N = int(opt('--n', '45'))
seed = int(opt('--seed', '20261206'))
rng = random.Random(seed)
LAB = re.compile(r'res:[A-Za-z0-9_.\-]+')
ENV = re.compile(r'\\begin\{(theorem|proposition|lemma|corollary|definition|construction)\}')
NEXT = re.compile(r'\\begin\{(theorem|proposition|lemma|corollary|definition|construction|remark)\}')

recs = json.load(open(os.path.join(HERE, 'reviews', 'closure', 'closure_pass3_results.json'), encoding='utf-8'))
elig = collections.OrderedDict()   # key -> list of dicts
info = {}
for r in recs:
    key = r['id']
    if not os.path.isfile(os.path.join(HERE, 'reviews', 'closure', key + '.referee3.md')):
        continue
    want = set()
    for x in r.get('changed_or_added') or []:
        want.update(t.rstrip('.') for t in LAB.findall(x))
    byref = set()
    for x in r.get('changed_by_referee') or []:
        byref.update(t.rstrip('.') for t in LAB.findall(x))
    s = open(os.path.join(SEC, key + '.tex'), encoding='utf-8', errors='replace').read()
    rows = []
    for m in ENV.finditer(s):
        lm = re.compile(r'\\label\{(res:[^}]*)\}').search(s, m.end(), m.end() + 500)
        if not lm:
            continue
        lab = lm.group(1)
        if lab not in want or lab.lower().endswith('ledger'):
            continue
        e = s.find('\\end{%s}' % m.group(1), lm.end())
        if e < 0 or '\\Lean{' not in s[e:e + 400]:
            continue
        nx = NEXT.search(s, e)
        stop = nx.start() if nx else len(s)
        pb = s.find('\\begin{proof}', e, stop)
        plen = 0
        if pb >= 0:
            pe = s.find('\\end{proof}', pb)
            plen = (pe - pb) if pe > 0 else 0
        rows.append({'label': lab, 'kind': m.group(1), 'line': s.count('\n', 0, m.start()) + 1,
                     'statement_chars': e - m.start(), 'proof_chars': plen, 'changed_by_referee': lab in byref})
    if rows:
        elig[key] = rows
    info[key] = {'run': r.get('run'), 'listed': len(want), 'eligible': len(rows)}


def stratum(key):
    p = int(re.match(r'P(\d+)_', key).group(1))
    return {9: 'IX', 11: 'XI', 8: 'VIII', 7: 'VII'}.get(p, 'IV+XII+A')


per = collections.Counter()
for k, v in elig.items():
    per[stratum(k)] += len(v)
total = sum(per.values())
quota = {s: max(1, round(N * per[s] / total)) for s in per}
sample = collections.OrderedDict()
for s in ['IV+XII+A', 'IX', 'XI', 'VII', 'VIII']:
    files = [k for k in elig if stratum(k) == s]
    rng.shuffle(files)
    need = quota[s]
    nfiles = min(len(files), max(1, math.ceil(need / 5)))
    chosen = files[:nfiles]
    per_file = math.ceil(need / nfiles)
    got = 0
    for k in chosen:
        take = min(per_file, need - got, len(elig[k]))
        picks = rng.sample(elig[k], take)
        picks.sort(key=lambda d: d['line'])
        if picks:
            sample[k] = picks
            got += len(picks)
    rest = files[nfiles:]
    while got < need and rest:
        k = rest.pop()
        take = min(need - got, len(elig[k]))
        picks = rng.sample(elig[k], take)
        picks.sort(key=lambda d: d['line'])
        sample[k] = picks
        got += take

groups = [('N3_a', ['IV+XII+A', 'IX']), ('N3_b', ['XI', 'VII']), ('N3_c', ['VIII'])]
batches = []
for tag, strata in groups:
    keys = [k for k in sample if stratum(k) in strata]
    rows = [(k, d) for k in keys for d in sample[k]]
    cand = sorted([x for x in rows if x[1]['kind'] != 'definition' and x[1]['proof_chars'] > 0],
                  key=lambda x: -x[1]['proof_chars'])[:2]
    batches.append({'tag': tag, 'keys': keys,
                    'only': '; '.join('%s: %s' % (k, ', '.join(d['label'] for d in sample[k])) for k in keys),
                    'proofs': '; '.join('%s in %s' % (d['label'], k) for k, d in cand),
                    'n': len(rows)})
json.dump({'seed': seed, 'n': N, 'eligible_per_stratum': dict(per), 'quota': quota, 'files': info,
           'sample': sample, 'batches': batches},
          open(os.path.join(WF, 'args', 'sample_audit_N3.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('records', len(recs), 'files with eligible results', len(elig), 'eligible', total, dict(per))
print('quota', quota)
for b in batches:
    print(b['tag'], b['n'], 'results in', b['keys'])
    print('   only  :', b['only'])
    print('   proofs:', b['proofs'])
ref = sum(1 for k in sample for d in sample[k] if d['changed_by_referee'])
print('sampled', sum(len(v) for v in sample.values()), 'of which changed by the Gemini referee:', ref)
