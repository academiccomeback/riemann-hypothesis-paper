#!/usr/bin/env python3
"""Wave C of the Claude session of 2 Dec 2026: the editorial pass.

  python -X utf8 wave_dec2c.py [--weight 30] [--max-files 8]

Per section file of Parts II to XIV and Appendices B, C (never Part 0 or I; never the generated P16_S15, P16_S13_c;
P16_S13_b has its own referee; Appendix A is handled by the merge and the citation check):
  build/scratch_appx/edit_for/<key>.md   the brief of that file:
      A. the new Appendix A entries to cite there (from build/scratch_appx/map_A<n>.json: an entry is listed for the
         files whose editors proposed it and for the files of its "used_at" labels);
      B. the requests addressed to it by the editors of other files (route_requests.py).
Files with an empty brief get no job. Writes workflows/args/editorial_dec2.json and workflows/editorial_dec2.js.
"""
import io, os, re, sys, glob, json, collections

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.dirname(HERE)
SEC = os.path.join(HERE, 'sections')
S = os.path.join(HERE, 'build', 'scratch_appx')
WF = os.path.join(PAPER, 'workflows')
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
KEY = re.compile(r'\bP(\d+)_S(\d+)(?:_([a-z]))?\b')
LAB = re.compile(r'(?:res|def|rem):[A-Za-z0-9_.\-]+')
WEIGHT = int(sys.argv[sys.argv.index('--weight') + 1]) if '--weight' in sys.argv else 30
MAXF = int(sys.argv[sys.argv.index('--max-files') + 1]) if '--max-files' in sys.argv else 8
NEVER = {'P16_S15', 'P16_S13_c', 'P16_S13_b'}
EXCL = set((sys.argv[sys.argv.index('--exclude') + 1] if '--exclude' in sys.argv else '').split(',')) - {''}   # files busy elsewhere
ONLY = set((sys.argv[sys.argv.index('--only') + 1] if '--only' in sys.argv else '').split(',')) - {''}
SUFFIX = sys.argv[sys.argv.index('--suffix') + 1] if '--suffix' in sys.argv else ''


def natural(key):
    return [int(t) if t.isdigit() else t for t in re.split(r'(\d+)', key)]


def part_of(key):
    return int(re.match(r'P(\d+)_', key).group(1))


keys, file_of = set(), {}
for p in glob.glob(os.path.join(SEC, '*.tex')):
    k = os.path.basename(p)[:-4]
    keys.add(k)
    for l in re.findall(r'\\label\{([^}]*)\}', open(p, encoding='utf-8', errors='replace').read()):
        file_of.setdefault(l, k)
# P16_S13_a (the concordance table B.1) is left as it is: by its own statement (and B.4's) it records the paper as it
# stood before the closing passes; the rows other editors asked to update are listed in requests_for/P16_S13_a.md.
ok = lambda k: k in keys and k not in NEVER and (2 <= part_of(k) <= 14 or k == 'P16_S14')

cites = collections.defaultdict(list)
n_entries = 0
for p in sorted(glob.glob(os.path.join(S, 'map_A*.json')), key=natural):
    for e in json.load(open(p, encoding='utf-8')).get('entries', []):
        n_entries += 1
        targets = set()
        for s in e.get('sources') or []:
            m = KEY.search(str(s))
            if m and m.group(0) in keys:
                targets.add(m.group(0))
        for u in e.get('used_at') or []:
            u = str(u)
            for l in LAB.findall(u):
                if l.rstrip('.') in file_of:
                    targets.add(file_of[l.rstrip('.')])
            for m in KEY.finditer(u):
                if m.group(0) in keys:
                    targets.add(m.group(0))
        for t in targets:
            if ok(t):
                cites[t].append(e)

# side findings of the Appendix A writers (their notes of 2 Dec), routed by the label they concern
EXTRAS = {
    'res:P12.S8.R40.L12': 'The new entry res:A.4.33 carries the hypothesis that the prime l does not divide the discriminant d_K (the statement fails for Q(sqrt(-3)) and l = 3). If this result cites res:A.4.33 or uses that classical fact, check that the hypothesis holds here and say why in one clause; if it does not hold, do not cite the entry and report it.',
    'res:P10.S3.R04.L2': 'The proof cites res:A.9.7 (g) for Zarhin\'s trick; the writer of Appendix A.9 reports that in res:A.9.7 Zarhin\'s trick is part (f). Read res:A.9.7 in P15_S9.tex and correct the letter if so.',
    'res:P13.S4.R10a.L5': 'It cites res:A.5.1 (b); the writer of Appendix A.5 reports that the result used here is the new entry res:A.5.26. Read both entries and cite the one that states what is used.',
    'res:P14.S2.R06.L12': 'In its proof (near line 112 of the file) an exponent is written (n-1)/2 where the classical statement has (1-n)/2 (reported by the writer of Appendix A.7; see the entry of A.7 proposed from "P14_S2_d #4" in build/scratch_appx/map_A7.json). Check against the Lean proof and the new entry, and correct the sign if it is a slip.',
    'res:P13.S2.R10.L9': 'The proof of (a)(iii) is reported to have a stray factor 256 in its formula for j (writer of Appendix A.8; see the notes of build/scratch_appx/map_A8.json). Check against the Lean and the new A.8 entry on the j-invariant, and correct it if it is a slip.',
    'res:P9.S9.R12': 'It cites res:A.8.5 for the irreducibility of lowest-alcove Weyl modules; the writer of Appendix A.8 reports that this fact is the new entry res:A.8.18. Read both and cite the one that states what is used.',
}
extras = collections.defaultdict(list)
for lab, text in EXTRAS.items():
    if lab in file_of:
        extras[file_of[lab]].append('`%s`: %s' % (lab, text))

reqs = json.load(open(os.path.join(S, 'requests_by_target.json'), encoding='utf-8'))
os.makedirs(os.path.join(S, 'edit_for'), exist_ok=True)
weight = {}
for k in sorted(keys, key=natural):
    if not ok(k) or k in EXCL or (ONLY and k not in ONLY):
        continue
    a, b, c = cites.get(k, []), reqs.get(k, []), extras.get(k, [])
    if not a and not b and not c:
        continue
    T = ['# Editorial brief for %s (2 Dec 2026)' % k, '']
    T.append('## A. NEW APPENDIX A ENTRIES TO CITE IN THIS FILE (%d)' % len(a))
    T.append('')
    for e in a:
        T.append('- `%s` : %s. Proposed by: %s. Places of use named: %s.%s' % (
            e.get('label'), e.get('title'), '; '.join(map(str, e.get('sources') or [])), '; '.join(map(str, e.get('used_at') or [])) or '(none named)',
            (' Note of the Appendix writer: ' + str(e['note'])) if e.get('note') else ''))
    T.append('')
    T.append('## B. REQUESTS ADDRESSED TO THIS FILE BY THE EDITORS OF OTHER FILES (%d)' % len(b))
    T.append('')
    for x in b:
        T.append('- FROM %s: %s' % (x['src'], x['text'].lstrip('-* ').strip()))
        T.append('')
    if c:
        T.append('## C. OTHER ITEMS, REPORTED BY THE WRITERS OF APPENDIX A (%d): verify each before changing anything' % len(c))
        T.append('')
        for x in c:
            T.append('- ' + x)
        T.append('')
    open(os.path.join(S, 'edit_for', k + '.md'), 'w', encoding='utf-8').write('\n'.join(T) + '\n')
    weight[k] = len(a) + len(b) + len(c)

jobs, cur, w = [], [], 0


def flush():
    global cur, w
    if cur:
        jobs.append({'id': 'ED%d_%s%s' % (part_of(cur[0]), chr(ord('a') + sum(1 for j in jobs if j['part'] == part_of(cur[0]))), SUFFIX), 'part': part_of(cur[0]),
                     'keys': cur, 'items': w})
    cur, w = [], 0


for k in sorted(weight, key=natural):
    if cur and (part_of(cur[0]) != part_of(k) or w + weight[k] > WEIGHT * 1.3 or len(cur) >= MAXF):
        flush()
    cur.append(k); w += weight[k]
    if w >= WEIGHT:
        flush()
flush()
json.dump(jobs, open(os.path.join(WF, 'args', 'editorial_dec2%s.json' % SUFFIX), 'w', encoding='utf-8'), indent=0)

JS = r'''export const meta = {
  name: 'rh-paper-editorial-dec2',
  description: 'Editorial pass: cite the new Appendix A entries at the places of use and apply the requests that the editors of other files addressed to each file',
  phases: [{ title: 'Edit', detail: 'one Opus xhigh editor per group of files of one Part' }],
}
const ROOT = 'E:/Riemann Hypothesis'
const BP = ROOT + '/paper/blueprint'
const TEX = ROOT + '/paper/tex'
const S = TEX + '/build/scratch_appx'
const JOBS = __JOBS__
const prompt = (j) => `
PROJECT CONTEXT
We are finishing ONE formal mathematics paper that presents, in ordinary mathematics, the Lean 4 proof of the Riemann Hypothesis and of GRH for Dirichlet L-functions formalized by L. Alpöge (READ-ONLY Lean source at ${ROOT}/lean-archive/lean/src; it is the only source of truth). The paper is about 300 body-only LaTeX files ${TEX}/sections/<key>.tex (Parts 0 to XIV = P0 to P14; Appendix A = P15_S1 to P15_S12, the classical results in the form used, labels res:A.<n>.<m>; Appendices B to D = P16). Every label of the paper: ${TEX}/reviews/label_index.tsv (columns: label, file key, environment, title; it was made before today's edits, so a label added today may be missing from it: then Grep the section files). To read a result, Grep its label in ${TEX}/sections/<file key>.tex and Read around that line. Notation: ${TEX}/macros.tex. Conventions and style rules: ${BP}/blueprint.md, headings "## CONVENTIONS" and "## STYLE RULES FOR WRITERS" (360 KB: Grep the heading, then Read with offset/limit).
LOOKUP TOOLS for the Lean (exact absolute paths):   python "${ROOT}/analysis/rhq.py" sig NAME | src NAME [--max N]     and     python -X utf8 "${ROOT}/analysis/rhx.py" show NAME | find SUBSTR
LEVEL OF DETAIL OF THE PAPER: statements exactly faithful to the Lean; in a proof a real argument is written out or sketched with its key steps, a classical result is cited precisely (an Appendix A entry), a routine verification gets one sentence and a pointer "(formalized as \\LeanRef{Full.Lean.name})".

YOUR ASSIGNMENT (editorial pass, job ${j.id}). Files: ${j.keys.map(k => `${TEX}/sections/${k}.tex`).join(' ; ')}. Each file has a brief ${S}/edit_for/<key>.md with two lists. Take the files one after another.
A. NEW APPENDIX A ENTRIES TO CITE. Today Appendix A received new entries for classical results that the text so far cited only by a name and a reference in the sentence. For each entry in list A: Read the entry (Grep its label in ${TEX}/sections/P15_S<n>.tex; <n> is the first number of the label) and find the place or places in your file where that result is used (the brief names the proposal and sometimes the labels; else Grep for the theorem's name, its author, or the sentence). Check that the entry states what the text uses there, under hypotheses available there. If it does, cite it by \\cref{res:A.<n>.<m>} at the place of use; keep the name of the theorem, shorten or drop a bibliographic reference that the entry now carries. If it does not (a hypothesis, a range, a normalization differs), do not cite it: say in your report exactly what differs. If the result is not used in your file after all, say so.
B. REQUESTS FROM OTHER FILES. Each item of list B is a request that the editor of ANOTHER file addressed to your file, on 30 Nov, 1 Dec or 2 Dec. Since then your file has been through one or two closing passes, a referee and statement audits, so many requests are already satisfied or obsolete: judge each against the file AS IT STANDS NOW. Then:
 - a wrong or outdated cross-reference, a sentence that says something is open, deferred or "in the Ledger" when the cited result is now proved (check the cited file), a missing citation of a result that now exists, a wording to align: apply it with a minimal edit, after checking the cited result as it stands;
 - a request that would change the printed statement of a numbered result: apply it only if the Lean confirms it (read the first root on the \\Lean line with sig, and unfold what it uses), with a minimal change, and list the label under CHANGED RESULTS. If the change would leave the printed proof incomplete, do not make it: record the request as "needs a writer";
 - a request for new mathematical content (a new definition unit, a list of the axioms of a structure, a proof): write it only if you can do so faithfully from the Lean within this run and it is short (a definition with its clauses, each read from the Lean structure with src); otherwise record it as "needs a writer", with the Lean entry points;
 - a request that concerns the blueprint, the label index, generated files, or a file not in this job: record it as "not for this file".
C. OTHER ITEMS (only some briefs have this list): slips that the writers of Appendix A noticed in your file while writing their entries. Verify each against the Lean and the entry named, then correct it or record why it stands.
 Never invent content to satisfy a request, and never weaken an honest statement of what is open. Do not rewrite text that has no fault. Keep all labels, origin marks and \\Lean lines, and the order of the results.
OUTPUT FILES: (i) the section files of this job, edited in place (keep each file's line ends as they are); (ii) for each file you changed, append to ${TEX}/sections/<key>.evidence.md a section "EDITORIAL, 2 DEC 2026" (what was cited, which requests were applied, the Lean declarations read for any changed statement); (iii) ONE report ${TEX}/reviews/editorial/${j.id}.editorial.md with the headings "## APPENDIX A CITATIONS" (per file and entry: cited at <label or line> / not cited, with the reason), "## REQUESTS" (table: file | from | request in a few words | applied / already satisfied / obsolete / needs a writer / not for this file | note), "## CHANGED RESULTS" (the labels of numbered results whose printed statement you changed or which you added, one per line, with a phrase; "none" if none), "## LEFT FOR THE CHIEF EDITOR". If a write under reviews/ is refused, write the report under the same file name in your scratch directory and say so in notes.
BUILD each file you changed until 0 undefined control sequences and 0 multiply defined labels:  python "${TEX}/build_section.py" "${TEX}/sections/<key>.tex" --name <key>_ed2   (undefined references to results of other files are expected when a file is compiled alone; a \\cref to a label that exists in no section file is an error: fix it).
RULES: edit only the section files of this job, their evidence files, the report and a scratch directory ${TEX}/build/scratch_ed2_${j.id}/. Never edit a file of Part 0 or Part I, an Appendix A file, the blueprint, macros.tex, preamble.tex or label_index.tsv. Never delete, move or rename anything; no git, no installs, no network; never touch a .claude folder; absolute paths; do not cd; never print a whole large file.
In the structured answer: cited = number of (file, entry) pairs of list A now cited; not_cited = those not cited; requests = number of items of list B; applied, already_satisfied (includes obsolete), needs_writer, not_for_file = how you disposed of them; changed_results = the labels under CHANGED RESULTS.`
const SCHEMA = { type: 'object', properties: { compiled: { type: 'boolean' }, files_changed: { type: 'number' }, cited: { type: 'number' }, not_cited: { type: 'number' }, requests: { type: 'number' }, applied: { type: 'number' }, already_satisfied: { type: 'number' }, needs_writer: { type: 'number' }, not_for_file: { type: 'number' }, changed_results: { type: 'array', items: { type: 'string' } }, notes: { type: 'string', description: 'at most 60 words' } }, required: ['compiled', 'cited', 'requests', 'applied', 'changed_results'] }
phase('Edit')
const res = await parallel(JOBS.map(j => () => agent(prompt(j), { model: 'opus', effort: 'xhigh', label: `edit:${j.id}`, phase: 'Edit', schema: SCHEMA }).then(r => { if (r) log(`${j.id}: cited ${r.cited}; requests ${r.requests}: applied ${r.applied}, already satisfied ${r.already_satisfied || 0}, needs a writer ${r.needs_writer || 0}; ${r.changed_results.length} statements changed; ${r.compiled ? 'compiled' : 'NOT COMPILED'}`); return r ? { id: j.id, ...r } : null })))
const ok = res.filter(Boolean)
const sum = (f) => ok.reduce((a, r) => a + (r[f] || 0), 0)
return { jobs: JOBS.length, done: ok.length, failed: JOBS.filter((j, i) => !res[i]).map(j => j.id), cited: sum('cited'), not_cited: sum('not_cited'), requests: sum('requests'), applied: sum('applied'), already_satisfied: sum('already_satisfied'), needs_writer: sum('needs_writer'), changed_results: ok.flatMap(r => r.changed_results), not_compiled: ok.filter(r => !r.compiled).map(r => r.id) }
'''
open(os.path.join(WF, 'editorial_dec2%s.js' % SUFFIX), 'w', encoding='utf-8').write(JS.replace('__JOBS__', json.dumps(jobs)))
os.makedirs(os.path.join(HERE, 'reviews', 'editorial'), exist_ok=True)
print('Appendix A entries in the maps:', n_entries, '| files with a brief:', len(weight), '| citations to place:', sum(len(v) for k, v in cites.items() if k in weight),
      '| requests routed to these files:', sum(len(reqs.get(k, [])) for k in weight))
print('jobs', len(jobs), '| by Part:', dict(collections.Counter(j['part'] for j in jobs)))
print('not routed to a section file (left for the handoff):', {t: len(v) for t, v in reqs.items() if not ok(t)})
