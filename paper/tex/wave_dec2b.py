#!/usr/bin/env python3
"""Wave B of the Claude session of 2 Dec 2026: the statement audit of Part VI after its second-pass closers.

  python -X utf8 wave_dec2b.py [--since "2026-12-02 15:00"]

For the files the Claude closers handled (P11_S5_d and the Part VI files of workflows/args/pass2_claude_jobs.json):
what their NEW closure report lists under CHANGED OR ADDED RESULTS (a report older than --since is a first-pass report
and is skipped, with a warning), plus, in every Part VI file, the statements the cross-audit of 1 Dec corrected
(rows DEVIATION or WRONG of reviews/audit_FA6_0*.md). Writes workflows/args/audit_wave_dec2b.json and
workflows/audit_wave_dec2b.js (statement_audit.js with the batches embedded; tags W2B6_a, ..., W2B11_a).
"""
import io, os, re, sys, glob, json, time, collections

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.dirname(HERE)
SEC = os.path.join(HERE, 'sections')
REV = os.path.join(HERE, 'reviews')
CLO = os.path.join(REV, 'closure')
WF = os.path.join(PAPER, 'workflows')
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
LAB = re.compile(r'(?:res|def|rem):[A-Za-z0-9_.\-]+')
since = sys.argv[sys.argv.index('--since') + 1] if '--since' in sys.argv else '2026-12-02 15:00'
since_t = time.mktime(time.strptime(since, '%Y-%m-%d %H:%M'))


def natural(key):
    return [int(t) if t.isdigit() else t for t in re.split(r'(\d+)', key)]


def part_of(key):
    return int(re.match(r'P(\d+)_', key).group(1))


def section(md, title):
    m = re.search(r'^##\s*' + re.escape(title) + r'.*?$(.*?)(?=^##\s|\Z)', md, re.S | re.M | re.I)
    return m.group(1) if m else ''


def read(p):
    return open(p, encoding='utf-8', errors='replace').read()


labels_of, file_of = {}, {}
for p in glob.glob(os.path.join(SEC, '*.tex')):
    k = os.path.basename(p)[:-4]
    labels_of[k] = re.findall(r'\\label\{([^}]*)\}', read(p))
    for l in labels_of[k]:
        file_of.setdefault(l, k)

jobs = json.load(open(os.path.join(WF, 'args', 'pass2_claude_jobs.json'), encoding='utf-8'))['jobs']
closer_keys = [k for j in jobs for k in j['keys']]
per_file, stale = collections.OrderedDict(), []
for k in sorted(closer_keys, key=natural):
    path = os.path.join(CLO, k + '.closure.md')
    if not os.path.isfile(path) or os.path.getmtime(path) < since_t:
        stale.append(k)
        continue
    have, out = set(labels_of[k]), []
    for lab in LAB.findall(section(read(path), 'CHANGED OR ADDED RESULTS')):
        lab = lab.rstrip('.')
        if lab in have and lab not in out and not lab.lower().endswith('ledger'):
            out.append(lab)
    per_file[k] = out
n_p2 = sum(len(v) for v in per_file.values())

fa6 = collections.defaultdict(list)
for p in sorted(glob.glob(os.path.join(REV, 'audit_FA6_0*.md'))):
    for ln in read(p).splitlines():
        if ln.startswith('|') and ln.count('|') > 3 and re.search(r'DEVIATION|WRONG', ln.split('|')[3]):
            m = LAB.search(ln.split('|')[1])
            if m and m.group(0).rstrip('.') in file_of:
                fa6[file_of[m.group(0).rstrip('.')]].append(m.group(0).rstrip('.'))
n_fa6 = sum(len(v) for v in fa6.values())
for k, labs in fa6.items():
    pos = {l: i for i, l in enumerate(labels_of[k])}
    per_file[k] = sorted(dict.fromkeys(per_file.get(k, []) + labs), key=lambda l: pos.get(l, 10 ** 9))
SKIP = set((sys.argv[sys.argv.index('--skip-keys') + 1] if '--skip-keys' in sys.argv else '').split(',')) - {''}
ONLY = set((sys.argv[sys.argv.index('--only-keys') + 1] if '--only-keys' in sys.argv else '').split(',')) - {''}
SUFFIX = sys.argv[sys.argv.index('--suffix') + 1] if '--suffix' in sys.argv else ''
per_file = collections.OrderedDict((k, per_file[k]) for k in sorted(per_file, key=natural) if per_file[k] and k not in SKIP and k not in stale and (not ONLY or k in ONLY))

NOTE = ('The results of this list are in it for one of two reasons. (1) They were changed or added on 2 Dec 2026 by the second closing '
        'pass of this file (report E:/Riemann Hypothesis/paper/tex/reviews/closure/<key>.closure.md, heading CHANGED OR ADDED RESULTS; '
        'section CLOSURE of the evidence file). Earlier audits of closing editors of the same kind found about one statement in seven '
        'needing a correction: a hypothesis of the Lean root dropped, a clause left out, a Lean totality convention carried into the '
        'statement, one letter with two meanings, an object not defined at that point. (2) Their statements were corrected on 1 Dec by '
        'a statement auditor of ANOTHER system (reports reviews/audit_FA6_01.md to audit_FA6_07.md). Those corrections were found right '
        'in substance where spot-checked, but the Lean those reports quote is not always verbatim (declaration names formed by analogy, '
        'two roots merged): confirm or correct each corrected statement against the Lean yourself. In both cases judge each result '
        'strictly and on its own evidence: unfold every structure and predicate of the first Lean root before deciding; what you did '
        'not unfold is NOT CHECKED, never EXACT. Do not touch anything outside the listed results. Never change a statement of Part 0 '
        'or Part I.')
N = 42
batches, cur, count, cur_part = [], collections.OrderedDict(), 0, None


def flush():
    global cur, count
    if cur:
        p = part_of(next(iter(cur)))
        tag = 'W2B%d_%s%s' % (p, chr(ord('a') + sum(1 for x in batches if x['part'] == p)), SUFFIX)
        batches.append({'tag': tag, 'part': p, 'keys': list(cur), 'n': count,
                        'only': '; '.join('%s: %s' % (k, ', '.join(v)) for k, v in cur.items()), 'note': NOTE, 'model': 'opus'})
    cur, count = collections.OrderedDict(), 0


for k, labs in per_file.items():
    if cur and (part_of(k) != cur_part or count + len(labs) > N * 1.25):
        flush()
    cur_part = part_of(k)
    cur[k] = labs
    count += len(labs)
    if count >= N:
        flush()
flush()
json.dump(batches, open(os.path.join(WF, 'args', 'audit_wave_dec2b%s.json' % SUFFIX), 'w', encoding='utf-8'), indent=0, ensure_ascii=False)

js = read(os.path.join(WF, 'statement_audit.js'))
old = 'const BATCHES = Array.isArray(args) ? args : []'
sent = 'They were changed or added by a later edit, after an earlier audit had found the rest exact: '
assert old in js and sent in js
js = js.replace(old, 'const BATCHES = ' + json.dumps(batches, ensure_ascii=False))
js = js.replace("name: 'rh-paper-statement-audit'", "name: 'rh-paper-audit-wave-dec2b'").replace(sent, 'Why each is in this batch is said in the note that follows the list: ')
open(os.path.join(WF, 'audit_wave_dec2b%s.js' % SUFFIX), 'w', encoding='utf-8').write(js)
print('files with a new closure report:', len(closer_keys) - len(stale), 'of', len(closer_keys), '| NOT YET (old or missing report):', stale)
print('changed or added by the second pass:', n_p2, '| corrected by the cross-audit of 1 Dec (Part VI):', n_fa6)
print('batches', len(batches), 'statements', sum(b['n'] for b in batches))
for b in batches:
    print('  %-8s n=%3d files=%d %s' % (b['tag'], b['n'], len(b['keys']), ' '.join(b['keys'])))
