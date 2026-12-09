"""Measure how much Lean the open Ledger remarks still cover.

For every written section file: the Lean roots of its numbered results (from the blueprint) and the Lean
names quoted inside its Ledger remarks. Territory of a blueprint root = its dominated subtree, cut at other
blueprint roots. Unreconstructed = dominated subtrees of ledger-named declarations (cut the same way).
"""
import io, os, re, sys, glob, json, sqlite3, collections
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
ROOT = r'E:\Riemann Hypothesis'
SEC = os.path.join(ROOT, 'paper', 'tex', 'sections')
BP = os.path.join(ROOT, 'paper', 'blueprint')
db = sqlite3.connect('file:' + os.path.join(ROOT, 'analysis', 'index', 'decls.sqlite').replace('\\', '/') + '?mode=ro', uri=True)

decl = {}          # id -> (name, kind, lines, dom, idom)
children = collections.defaultdict(list)
for i, name, kind, s, e, dom, idom in db.execute('SELECT id,name,kind,start,end,dom,idom FROM decls'):
    decl[i] = (name, kind, (e or 0) - (s or 0) + 1, dom or 0, idom)
    if idom is not None:
        children[idom].append(i)
by_name = collections.defaultdict(list)
for name, i in db.execute('SELECT name,id FROM names'):
    by_name[name].append(i)
for i, d in decl.items():
    by_name[d[0]].append(i)

by_last = collections.defaultdict(list)
for i, d in decl.items():
    by_last[d[0].rsplit('.', 1)[-1]].append(i)
AMBIG = collections.Counter()
def resolve(name):
    ids = set(by_name.get(name, []))
    if len(ids) == 1:
        return next(iter(ids))
    if not ids:
        cand = [i for i in by_last.get(name.rsplit('.', 1)[-1], []) if decl[i][0].endswith('.' + name)]
        if len(cand) == 1:
            return cand[0]
        if len(cand) > 1:
            AMBIG[name] += 1
    return None

# blueprint roots
unit_roots = {}    # unit id -> [decl ids]
unit_part = {}
for p in glob.glob(os.path.join(BP, 'results_part*.jsonl')):
    for line in open(p, encoding='utf-8'):
        line = line.strip()
        if not line:
            continue
        o = json.loads(line)
        ids = [resolve(n) for n in (o.get('lean_roots') or [])]
        unit_roots[o['id']] = [x for x in ids if x is not None]
        unit_part[o['id']] = o.get('part')
R_all = set(x for v in unit_roots.values() for x in v)
root_unit = {}
for u, v in unit_roots.items():
    for x in v:
        root_unit.setdefault(x, u)

def territory(r, stop):
    """dominated subtree of r, not entering other members of `stop`"""
    out, stack = set(), [r]
    while stack:
        x = stack.pop()
        if x in out:
            continue
        out.add(x)
        for c in children.get(x, ()):
            if c not in stop:
                stack.append(c)
    return out

LEDGER = re.compile(r'\\begin\{remark\}\[[^\]]*[Ll]edger[^\]]*\](.*?)\\end\{remark\}', re.S)
RES = re.compile(r'\\label\{res:([^}]*)\}')
NAME = re.compile(r'\\texttt\{([^}]*)\}')
LEAN = re.compile(r'\\Lean\{([^}]*)\}')

def part_of(key):
    m = re.match(r'P(\d+)_', key)
    return int(m.group(1)) if m else -1

stats = collections.defaultdict(lambda: dict(chars=0, files=0, T=set(), U=set(), waits=set(), stale=set(), unresolved=0, named=0, written_units=set()))
written_units = set()
per_file = {}
for path in glob.glob(os.path.join(SEC, '*.tex')):
    key = os.path.basename(path)[:-4]
    src = open(path, encoding='utf-8', errors='replace').read()
    src = re.sub(r'\\allowbreak(?:\{\})?', '', src)
    per_file[key] = src
    for lab in RES.findall(src):
        base = re.sub(r'\.(L\d+|ledger|Ledger|eta)$', '', lab)
        if base in unit_roots:
            written_units.add(base)

for key, src in per_file.items():
    st = stats[part_of(key)]
    st['files'] += 1
    st['chars'] += len(src)
    # roots of this file: blueprint roots of its units + names on \Lean lines
    roots = set()
    for lab in RES.findall(src):
        base = re.sub(r'\.(L\d+|ledger|Ledger|eta)$', '', lab)
        roots.update(unit_roots.get(base, []))
    for m in LEAN.finditer(src):
        for n in re.split(r'[,;\s]+', m.group(1).replace('\\_', '_')):
            x = resolve(n.strip())
            if x is not None:
                roots.add(x)
    for r in roots:
        st['T'] |= territory(r, R_all - {r})
    for m in LEDGER.finditer(src):
        for n in NAME.findall(m.group(1)):
            n = n.replace('\\_', '_').replace('\\allowbreak', '').replace(' ', '').strip()
            if '.' not in n:
                continue
            st['named'] += 1
            x = resolve(n)
            if x is None:
                st['unresolved'] += 1
                continue
            if x in R_all:
                u = root_unit[x]
                (st['stale'] if u in written_units else st['waits']).add(x)
            else:
                st['U'] |= territory(x, R_all)

lines = lambda S: sum(decl[i][2] for i in S)
print('Part files chars  territory_decls territory_lines | ledger: names unresolved | waits_for_unwritten_result  points_to_written_result | unreconstructed_decls unreconstructed_lines  share')
tot = dict(chars=0, T=set(), U=set(), waits=set(), stale=set())
for part in sorted(stats):
    st = stats[part]
    U = st['U']
    T = st['T'] | U
    share = lines(U) / max(1, lines(T))
    print(f"{part:>4} {st['files']:>5} {st['chars']:>8} {len(T):>9} {lines(T):>10} | {st['named']:>5} {st['unresolved']:>5} | {len(st['waits']):>5} {len(st['stale']):>5} | {len(U):>8} {lines(U):>9}  {share:6.1%}")
    tot['chars'] += st['chars']; tot['T'] |= T; tot['U'] |= U; tot['waits'] |= st['waits']; tot['stale'] |= st['stale']
print(f" all  chars {tot['chars']}  territory {len(tot['T'])} decls / {lines(tot['T'])} lines; unreconstructed {len(tot['U'])} decls / {lines(tot['U'])} lines = {lines(tot['U'])/max(1,lines(tot['T'])):.1%}; waits {len(tot['waits'])}; stale {len(tot['stale'])}")
# what the waiting ledger entries point to, by Part of the owning unit
c = collections.Counter(unit_part.get(root_unit[x]) for x in tot['waits'])
print('ledger entries that are roots of not-yet-written results, by Part of that result:', dict(sorted(c.items(), key=lambda kv: (kv[0] is None, kv[0]))))
allT = lines(set(decl))
print('whole index:', len(decl), 'decls,', allT, 'lines; blueprint roots resolved:', len(R_all), '; written units:', len(written_units), 'of', len(unit_roots))
# biggest unreconstructed entry points
big = []
for key, src in per_file.items():
    for m in LEDGER.finditer(src):
        for n in NAME.findall(m.group(1)):
            n = n.replace('\\_', '_').replace(' ', '')
            x = resolve(n) if '.' in n else None
            if x is not None and x not in R_all:
                big.append((lines(territory(x, R_all)), n, key))
seen = set()
for L, n, key in sorted(big, reverse=True):
    if n in seen:
        continue
    seen.add(n)
    if len(seen) <= 15:
        print(f'  {L:>7} lines  {n}  ({key})')
print('distinct unreconstructed entry points:', len(seen))
kinds = collections.Counter(decl[resolve(n)][1] for n in seen)
print('kinds of those entry points:', dict(kinds))
sizes = sorted((L for L, n, key in {(L, n, None) for L, n, key in big}), reverse=True)
import bisect
for lo, hi in [(2000, 10**9), (500, 2000), (100, 500), (0, 100)]:
    sel = [L for L in sizes if lo <= L < hi]
    print(f'  entry points with {lo}..{hi if hi < 10**9 else "+"} lines: {len(sel)}, total {sum(sel)}')
print('ambiguous short names (not counted):', len(AMBIG))
