#!/usr/bin/env python3
"""Route the items of reviews/requests_to_other_files_all.md (made by collect_requests.py) to the files they address.

  python -X utf8 route_requests.py

Writes build/scratch_appx/requests_by_target.json: {target: [{"src": "P6_S3 (pass 1)", "text": "..."}]}, where a target
is a section file key, or "P15" (Appendix A in general), "P16" (Appendices B to D), "editors" (blueprint, chief editor)
or "unrouted". An item is one bullet (or numbered point, or table row) of a report; its targets are the file keys named
in its head (the text before the first colon), else the files of the labels named in the head, else those named
anywhere in the item. Also writes one text file per target, build/scratch_appx/requests_for/<target>.md.
"""
import io, os, re, sys, json, glob, collections

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'build', 'scratch_appx')
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
KEY = re.compile(r'\bP(\d+)_S(\d+)(?:_([a-z]))?\b')
LAB = re.compile(r'(?:res|def|rem):[A-Za-z0-9_.\-]+')

file_of, keys = {}, set()
for p in glob.glob(os.path.join(HERE, 'sections', '*.tex')):
    k = os.path.basename(p)[:-4]
    keys.add(k)
    for l in re.findall(r'\\label\{([^}]*)\}', open(p, encoding='utf-8', errors='replace').read()):
        file_of.setdefault(l, k)


def found_keys(s):
    out = []
    for m in KEY.finditer(s):
        k = m.group(0)
        if k in keys:
            out.append(k)
        elif m.group(3) is None:                       # "P6_S4" for a section split into P6_S4_a, P6_S4_b
            out += sorted(x for x in keys if x.startswith(k + '_'))
    return out


def targets(item, src):
    head = item.split(':', 1)[0] if ':' in item[:400] else item[:200]
    for scope in (head, item):
        t = found_keys(scope)
        if not t:
            t = [file_of[l.rstrip('.')] for l in LAB.findall(scope) if l.rstrip('.') in file_of]
        t = [k for k in dict.fromkeys(t) if k != src]
        if t:
            return t
        low = scope.lower()
        if re.search(r'\bp15\b|appendix~?\s*a\b', low):
            return ['P15']
        if re.search(r'\bp16\b|appendix~?\s*[bcd]\b', low):
            return ['P16']
        if re.search(r'editor|blueprint', low):
            return ['editors']
    return ['unrouted']


text = open(os.path.join(HERE, 'reviews', 'requests_to_other_files_all.md'), encoding='utf-8').read()
parts = re.split(r'^### ([^\n]+)\n', text, flags=re.M)
by = collections.defaultdict(list)
n_items = 0
for i in range(1, len(parts) - 1, 2):
    src_head, body = parts[i].strip(), parts[i + 1].strip()
    src = src_head.split(' ')[0]
    items = [x.strip() for x in re.split(r'\n(?=\s*(?:[-*]\s|\d+[.)]\s|\|\s*[`P]))', '\n' + body) if x.strip()]
    for it in items:
        if re.match(r'^\|\s*[-:| ]+\|?\s*$', it) or len(it) < 20 or re.match(r'^\W*(none|no requests?)\b', it, re.I):
            continue
        n_items += 1
        for t in targets(it, src):
            by[t].append({'src': src_head, 'text': it})
os.makedirs(os.path.join(OUT, 'requests_for'), exist_ok=True)
json.dump(by, open(os.path.join(OUT, 'requests_by_target.json'), 'w', encoding='utf-8'), indent=0, ensure_ascii=False)
for t, lst in by.items():
    open(os.path.join(OUT, 'requests_for', t + '.md'), 'w', encoding='utf-8').write(
        '# Requests addressed to %s by the editors of other files\n\n' % t + '\n\n'.join('- FROM %s: %s' % (x['src'], x['text'].lstrip('-* ')) for x in lst) + '\n')
per = collections.Counter()
for t, lst in by.items():
    m = re.match(r'P(\d+)_', t)
    per['Part %s' % m.group(1) if m else t] += len(lst)
print('items', n_items, '| targets', len(by), '| section files addressed', sum(1 for t in by if t in keys))
print(sorted(per.items(), key=lambda kv: -kv[1]))
print('largest:', sorted(((len(v), k) for k, v in by.items()), reverse=True)[:14])
