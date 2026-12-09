#!/usr/bin/env python3
"""Cut reviews/appendix_requests_all.md (made by collect_requests.py) into chunk files for the classifiers of the
Appendix A merge, and write an index of the existing Appendix A entries.

  python -X utf8 appendix_chunks.py [--size 55000]

Writes build/scratch_appx/requests_chunk_<i>.md, build/scratch_appx/appendix_index.md and
build/scratch_appx/manifest.json (block heading -> chunk). A block that is already in the manifest with the same text
stays in its chunk; new or changed blocks go into NEW chunk files, so the script can be rerun after more closure
reports arrive without disturbing classifications already made. Prints the chunks written by this run.
"""
import io, os, re, sys, json, glob, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'build', 'scratch_appx')
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
SIZE = int(sys.argv[sys.argv.index('--size') + 1]) if '--size' in sys.argv else 55000
os.makedirs(OUT, exist_ok=True)

text = open(os.path.join(HERE, 'reviews', 'appendix_requests_all.md'), encoding='utf-8').read()
parts = re.split(r'^(### [^\n]+)\n', text, flags=re.M)
blocks = [(parts[i].strip(), parts[i + 1].strip()) for i in range(1, len(parts) - 1, 2)]

mp = os.path.join(OUT, 'manifest.json')
man = json.load(open(mp, encoding='utf-8')) if os.path.isfile(mp) else {}
nxt = 1 + max([v['chunk'] for v in man.values()] or [0])
new, cur, size = [], [], 0


def flush():
    global cur, size, nxt
    if cur:
        path = os.path.join(OUT, 'requests_chunk_%d.md' % nxt)
        open(path, 'w', encoding='utf-8').write('\n\n'.join('%s\n\n%s' % (h, b) for h, b in cur) + '\n')
        for h, b in cur:
            man[h] = {'chunk': nxt, 'sha': hashlib.sha1(b.encode('utf-8')).hexdigest()}
        new.append((nxt, len(cur), size))
        nxt += 1
    cur, size = [], 0


for h, b in blocks:
    sha = hashlib.sha1(b.encode('utf-8')).hexdigest()
    if h in man and man[h]['sha'] == sha:
        continue
    if cur and size + len(b) > SIZE:
        flush()
    cur.append((h, b)); size += len(b)
flush()
json.dump(man, open(mp, 'w', encoding='utf-8'), indent=0, ensure_ascii=False)

# index of the existing entries
rows = []
for n in range(1, 13):
    p = os.path.join(HERE, 'sections', 'P15_S%d.tex' % n)
    s = open(p, encoding='utf-8', errors='replace').read()
    head = next((l for l in s.splitlines()[:6] if l.startswith('%') and 'Appendix A' in l), '%% Appendix A.%d' % n)
    rows.append('## A.%d  (file P15_S%d.tex)  %s' % (n, n, head.lstrip('% ').strip()))
    for m in re.finditer(r'\\begin\{(\w+)\}(?:\[([^\]]*)\])?\s*\\label\{(res:A\.%d\.[0-9a-z]+)\}' % n, s):
        rows.append('- %s  [%s]  %s' % (m.group(3), m.group(1), (m.group(2) or '').strip()))
    rows.append('')
open(os.path.join(OUT, 'appendix_index.md'), 'w', encoding='utf-8').write('\n'.join(rows))
print('blocks', len(blocks), '| new chunks:', new, '| index entries:', sum(1 for r in rows if r.startswith('- ')))
