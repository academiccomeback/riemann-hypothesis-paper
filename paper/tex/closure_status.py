#!/usr/bin/env python3
"""State of the closing pass, read from paper/tex/reviews/closure/<key>.closure.md and the section files.

  python -X utf8 closure_status.py                  per Part: reports written, Ledger remarks left, results changed or added
  python -X utf8 closure_status.py --batches N      also write audit batches of about N results (default 40) to
                                                    paper/workflows/args/closure_audit.json for statement_audit.js
            [--skip KEY,KEY]                        files to leave out of the batches (for example files closed by Fable)
            [--parts 7,13]                          only these Parts
A label listed under "## CHANGED OR ADDED RESULTS" counts only if it really is a \\label of that section file.
"""
import io, os, re, sys, glob, json, collections

HERE = os.path.dirname(os.path.abspath(__file__))
SEC = os.path.join(HERE, 'sections')
CLO = os.path.join(HERE, 'reviews', 'closure')
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
LEDGER = re.compile(r'\\begin\{remark\}\[[^\]]*[Ll]edger[^\]]*\](.*?)\\end\{remark\}', re.S)
LAB = re.compile(r'(?:res|def|rem):[A-Za-z0-9_.\-]+')


def natural(key):
    return [int(t) if t.isdigit() else t for t in re.split(r'(\d+)', key)]


def part_of(key):
    return int(re.match(r'P(\d+)_', key).group(1))


def opt(name, default=None):
    if name in sys.argv:
        i = sys.argv.index(name)
        return sys.argv[i + 1] if i + 1 < len(sys.argv) and not sys.argv[i + 1].startswith('--') else True
    return default


def section(md, title):
    m = re.search(r'^##\s*' + re.escape(title) + r'.*?$(.*?)(?=^##\s|\Z)', md, re.S | re.M | re.I)
    return m.group(1) if m else ''


skip = set(str(opt('--skip', '') or '').split(',')) - {''}
parts = opt('--parts')
parts = set(int(x) for x in str(parts).split(',')) if parts else None
per = collections.defaultdict(lambda: [0, 0, 0, 0, 0])   # reports, ledger left, changed/added, still-open lines, appendix requests
changed = collections.OrderedDict()
missing = []
for path in sorted(glob.glob(os.path.join(CLO, '*.closure.md')), key=lambda p: natural(os.path.basename(p))):
    key = os.path.basename(path)[:-len('.closure.md')]
    tex = os.path.join(SEC, key + '.tex')
    if not os.path.isfile(tex) or (parts is not None and part_of(key) not in parts):
        continue
    md = open(path, encoding='utf-8', errors='replace').read()
    src = open(tex, encoding='utf-8', errors='replace').read()
    labels = set(re.findall(r'\\label\{([^}]*)\}', src))
    listed = []
    for lab in LAB.findall(section(md, 'CHANGED OR ADDED RESULTS')):
        lab = lab.rstrip('.')
        if lab in labels:
            if lab not in listed and not lab.lower().endswith('ledger'):
                listed.append(lab)
        else:
            missing.append((key, lab))
    changed[key] = listed
    so = [l for l in section(md, 'STILL OPEN').splitlines() if re.search(r'(res|rem):', l)]
    ap = len(re.findall(r'^\s*(?:###|\*\*|-\s*\*\*|\d+\.)', section(md, 'APPENDIX A REQUESTS'), re.M))
    p = per[part_of(key)]
    p[0] += 1; p[1] += len(LEDGER.findall(src)); p[2] += len(listed); p[3] += len(so); p[4] += ap

print('Part  reports  ledger_left  changed_or_added  still_open_lines  appendix_requests')
for n in sorted(per):
    a = per[n]
    print(f'{n:>4}  {a[0]:>7}  {a[1]:>11}  {a[2]:>16}  {a[3]:>16}  {a[4]:>17}')
t = [sum(per[n][i] for n in per) for i in range(5)]
print(f' all  {t[0]:>7}  {t[1]:>11}  {t[2]:>16}  {t[3]:>16}  {t[4]:>17}')
print('labels listed in a report but not found in its file:', len(missing), missing[:12])

n = opt('--batches')
if n:
    n = 40 if n is True else int(n)
    batches, cur, count = [], collections.OrderedDict(), 0
    cur_part = None

    def flush():
        global cur, count
        if cur:
            p = part_of(next(iter(cur)))
            tag = 'CL%d_%s' % (p, chr(ord('a') + sum(1 for b in batches if b['part'] == p)))
            batches.append({'tag': tag, 'part': p, 'keys': list(cur), 'n': count,
                            'only': '; '.join('%s: %s' % (k, ', '.join(v)) for k, v in cur.items())})
        cur, count = collections.OrderedDict(), 0

    for key, labs in changed.items():
        if not labs or key in skip:
            continue
        if cur and (part_of(key) != cur_part or count + len(labs) > n * 1.25):
            flush()
        cur_part = part_of(key)
        cur[key] = labs
        count += len(labs)
        if count >= n:
            flush()
    flush()
    out = os.path.join(os.path.dirname(HERE), 'workflows', 'args', 'closure_audit.json')
    json.dump(batches, open(out, 'w', encoding='utf-8'), indent=0)
    print('audit batches:', len(batches), 'results:', sum(b['n'] for b in batches), 'written:', out)
    print('skipped files:', sorted(skip & set(changed)))
