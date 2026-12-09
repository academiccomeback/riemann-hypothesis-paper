#!/usr/bin/env python3
"""Collect, from the closure reports of both passes and the second-pass referee reports, the sections
"## APPENDIX A REQUESTS" and "## REQUESTS TO OTHER FILES".

  python -X utf8 collect_requests.py

Writes  reviews/appendix_requests_all.md        (one block per report that has a request; pass 1 first, then pass 2)
        reviews/requests_to_other_files_all.md  (the same for requests to other files)
A pass-2 report replaces the pass-1 report of the same file in reviews/closure/; the pass-1 copy is in
reviews/closure_pass1/. Both are read. A report identical in both folders is read once (pass 1).
"""
import io, os, re, sys, glob, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
REV = os.path.join(HERE, 'reviews')
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
EMPTY = re.compile(r'^\W*(none|no requests?|nothing|n/a|not applicable|no appendix a requests?|no new requests?)\b[^\n]{0,200}$', re.I)


def natural(key):
    return [int(t) if t.isdigit() else t for t in re.split(r'(\d+)', key)]


def section(md, title):
    m = re.search(r'^##\s*' + re.escape(title) + r'.*?$(.*?)(?=^##\s|\Z)', md, re.S | re.M | re.I)
    return m.group(1).strip() if m else ''


def reports():
    seen = {}
    for folder, tag, pat in (('closure_pass1', 'pass 1', '*.closure.md'), ('closure', 'pass 2', '*.closure.md'), ('closure', 'referee 2', '*.referee2.md')):
        for p in sorted(glob.glob(os.path.join(REV, folder, pat)), key=lambda p: natural(os.path.basename(p))):
            key = os.path.basename(p).split('.')[0]
            md = open(p, encoding='utf-8', errors='replace').read()
            h = hashlib.sha1(md.encode('utf-8')).hexdigest()
            if seen.get((key, pat)) == h:
                continue
            seen[(key, pat)] = h
            yield key, tag, md


for title, out in (('APPENDIX A REQUESTS', 'appendix_requests_all.md'), ('REQUESTS TO OTHER FILES', 'requests_to_other_files_all.md')):
    blocks, n = [], 0
    for key, tag, md in reports():
        s = section(md, title)
        if not s or EMPTY.match(s.strip()) or len(s.strip()) < 25:
            continue
        n += 1
        blocks.append('### %s (%s)\n\n%s\n' % (key, tag, s))
    text = '# %s, collected from the closure reports of both passes\n\n' % title + '\n'.join(blocks)
    open(os.path.join(REV, out), 'w', encoding='utf-8').write(text)
    print('%-26s reports with a request: %3d   %7d characters   -> reviews/%s' % (title, n, len(text), out))
