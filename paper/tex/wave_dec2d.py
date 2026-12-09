#!/usr/bin/env python3
"""Wave D of the Claude session of 2 Dec 2026: the last statement audit.

  python -X utf8 wave_dec2d.py [--size 30]

Batches of (1) the results that the auditors of 2 Dec marked NOT CHECKED (rows of reviews/audit_FA*.md of that day,
audit_C2P*.md, audit_W2B*.md) and (2) the results that the editorial pass changed or added (heading CHANGED RESULTS of
reviews/editorial/*.editorial.md). Writes workflows/args/audit_wave_dec2d.json and workflows/audit_wave_dec2d.js
(statement_audit.js with the batches embedded; tags W2D<part>_<letter>).
"""
import io, os, re, sys, glob, json, collections

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.dirname(HERE)
SEC = os.path.join(HERE, 'sections')
REV = os.path.join(HERE, 'reviews')
WF = os.path.join(PAPER, 'workflows')
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
ID = re.compile(r'(?:(?:res|def|rem):)?(P\d+\.S\d+\.[A-Za-z0-9_.\-]+|[ABCD]\.\d+(?:\.[0-9a-z]+)?)')
LAB = re.compile(r'(?:res|def|rem):[A-Za-z0-9_.\-]+')
N = int(sys.argv[sys.argv.index('--size') + 1]) if '--size' in sys.argv else 30


def natural(key):
    return [int(t) if t.isdigit() else t for t in re.split(r'(\d+)', key)]


def part_of(key):
    return int(re.match(r'P(\d+)_', key).group(1))


def read(p):
    return open(p, encoding='utf-8', errors='replace').read()


labels_of, file_of = {}, {}
for p in glob.glob(os.path.join(SEC, '*.tex')):
    k = os.path.basename(p)[:-4]
    labels_of[k] = re.findall(r'\\label\{([^}]*)\}', read(p))
    for l in labels_of[k]:
        file_of.setdefault(l, k)


def resolve(i):
    for cand in (i, 'res:' + i, 'rem:' + i, 'def:' + i):
        if cand in file_of:
            return cand
    return None


per, n_nc, n_ed, lost = collections.defaultdict(list), 0, 0, []
DONE_BEFORE = {'FA6_0%d' % i for i in range(1, 8)}
for p in sorted(glob.glob(os.path.join(REV, 'audit_FA*.md')) + glob.glob(os.path.join(REV, 'audit_C2P*.md')) + glob.glob(os.path.join(REV, 'audit_W2B*.md'))):
    if os.path.basename(p)[6:-3] in DONE_BEFORE:
        continue
    for ln in read(p).splitlines():
        if not ln.lstrip().startswith('|'):
            continue
        cells = [c.strip() for c in ln.strip().strip('|').split('|')]
        if len(cells) < 3 or 'NOT CHECKED' not in ' '.join(cells[2:4]).upper():
            continue
        m = ID.search(cells[0].replace('`', ''))
        lab = resolve(m.group(0).rstrip('.')) if m else None
        if lab:
            if lab not in per[file_of[lab]]:
                per[file_of[lab]].append(lab); n_nc += 1
        elif m:
            lost.append(m.group(0))
for p in sorted(glob.glob(os.path.join(REV, 'editorial', '*.editorial.md'))):
    m = re.search(r'^##\s*CHANGED RESULTS.*?$(.*?)(?=^##\s|\Z)', read(p), re.S | re.M | re.I)
    firsts = [LAB.search(line) for line in (m.group(1) if m else '').splitlines()]      # the first label of each line: the result changed
    for l in [x.group(0) for x in firsts if x]:
        l = l.rstrip('.')
        if l in file_of and not l.lower().endswith('ledger') and l not in per[file_of[l]]:
            per[file_of[l]].append(l); n_ed += 1

SKIP_PARTS = set(int(x) for x in (sys.argv[sys.argv.index('--skip-parts') + 1] if '--skip-parts' in sys.argv else '').split(',') if x)
skipped = {k: v for k, v in per.items() if part_of(k) in SKIP_PARTS}
per = collections.defaultdict(list, {k: v for k, v in per.items() if part_of(k) not in SKIP_PARTS})
if skipped:
    print('left out (--skip-parts):', {k: v for k, v in skipped.items()})

NOTE = ('The results of this list are in it for one of two reasons. (1) An auditor of 2 Dec 2026 left them NOT CHECKED, because unfolding '
        'them is long: large definitions, structures with many fields, statements with long hypothesis lists (see the reports '
        'E:/Riemann Hypothesis/paper/tex/reviews/audit_*.md of that day: Grep the id to see what was not unfolded). You have the whole run '
        'for few results: unfold every structure and predicate of the first Lean root completely, field by field, and decide; NOT '
        'CHECKED is acceptable only for a result whose root you can show does not exist. (2) An editor of 2 Dec changed or added them '
        'while applying requests of other files (reports reviews/editorial/*.editorial.md, heading CHANGED RESULTS). Judge each strictly '
        'and on its own evidence. Do not touch anything outside the listed results. Never change a statement of Part 0 or Part I.')
batches, cur, count, cur_part = [], collections.OrderedDict(), 0, None


def flush():
    global cur, count
    if cur:
        p = part_of(next(iter(cur)))
        batches.append({'tag': 'W2D%d_%s' % (p, chr(ord('a') + sum(1 for x in batches if x['part'] == p))), 'part': p, 'keys': list(cur), 'n': count,
                        'only': '; '.join('%s: %s' % (k, ', '.join(v)) for k, v in cur.items()), 'note': NOTE, 'model': 'opus'})
    cur, count = collections.OrderedDict(), 0


order = sorted(per, key=natural)
for i, k in enumerate(order):
    pos = {l: j for j, l in enumerate(labels_of[k])}
    labs = sorted(per[k], key=lambda l: pos.get(l, 10 ** 9))
    if cur and (count + len(labs) > N * 1.25 or (part_of(k) != cur_part and count >= N // 2)):
        flush()
    cur_part = part_of(k)
    cur[k] = labs
    count += len(labs)
    if count >= N:
        flush()
flush()
for b in batches:                                   # a batch may span neighbouring Parts: its tag carries the first
    b['part'] = part_of(b['keys'][0])
json.dump(batches, open(os.path.join(WF, 'args', 'audit_wave_dec2d.json'), 'w', encoding='utf-8'), indent=0, ensure_ascii=False)
js = read(os.path.join(WF, 'statement_audit.js'))
old = 'const BATCHES = Array.isArray(args) ? args : []'
sent = 'They were changed or added by a later edit, after an earlier audit had found the rest exact: '
assert old in js and sent in js
js = js.replace(old, 'const BATCHES = ' + json.dumps(batches, ensure_ascii=False))
js = js.replace("name: 'rh-paper-statement-audit'", "name: 'rh-paper-audit-wave-dec2d'").replace(sent, 'Why each is in this batch is said in the note that follows the list: ')
open(os.path.join(WF, 'audit_wave_dec2d.js'), 'w', encoding='utf-8').write(js)
print('NOT CHECKED results found:', n_nc, '| changed by the editorial pass:', n_ed, '| ids not resolved to a label:', len(lost), lost[:8])
print('batches', len(batches), 'statements', sum(b['n'] for b in batches))
for b in batches:
    print('  %-8s n=%3d files=%2d' % (b['tag'], b['n'], len(b['keys'])))
