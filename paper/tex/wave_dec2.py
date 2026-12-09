#!/usr/bin/env python3
"""Job lists and workflow script for the Claude session of 2 Dec 2026 (second closing pass, wave A).

  python -X utf8 wave_dec2.py

Writes
  paper/workflows/args/pass2_claude_jobs.json   {"jobs": [...], "note": "..."}: args for workflows/closure.js
                                                (one closing editor per file: P11_S5_d and the 21 Part VI files)
  paper/workflows/args/audit_wave_dec2.json     the referee jobs and audit batches embedded in the script below
  paper/workflows/audit_wave_dec2.js            referees of the 10 files whose second-pass closer (another system)
                                                finished without a referee, then statement audits:
                                                  FA*   the batches of full_audit_batches.json not yet audited
                                                        (Parts IV, V, IX, X, XII, Appendix A), with the second-pass
                                                        results of the same files merged in;
                                                  C2P*  what the second pass changed or added in Parts VII, VIII, XI,
                                                        XIII, XIV, plus the statements the cross-audit of 1 Dec
                                                        corrected in Parts VII and XIII (FC7_*, FC13_*).
No file is in two jobs. A batch that shares a file with a referee waits for that referee.
"""
import io, os, re, sys, glob, json, collections

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.dirname(HERE)
SEC = os.path.join(HERE, 'sections')
REV = os.path.join(HERE, 'reviews')
CLO = os.path.join(REV, 'closure')
CL1 = os.path.join(REV, 'closure_pass1')
WF = os.path.join(PAPER, 'workflows')
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
LEDGER = re.compile(r'\\begin\{remark\}\[([^\]]*[Ll]edger[^\]]*)\](.*?)\\end\{remark\}', re.S)
LAB = re.compile(r'(?:res|def|rem):[A-Za-z0-9_.\-]+')
NOT_GAP = {'Per-lift ledger', 'Gap ledger'}


def natural(key):
    return [int(t) if t.isdigit() else t for t in re.split(r'(\d+)', key)]


def part_of(key):
    return int(re.match(r'P(\d+)_', key).group(1))


def section(md, title):
    m = re.search(r'^##\s*' + re.escape(title) + r'.*?$(.*?)(?=^##\s|\Z)', md, re.S | re.M | re.I)
    return m.group(1) if m else ''


def read(p):
    return open(p, encoding='utf-8', errors='replace').read()


# ---------------------------------------------------------------- the files as they stand
labels_of, file_of, ledger = {}, {}, {}
for p in sorted(glob.glob(os.path.join(SEC, '*.tex')), key=lambda p: natural(os.path.basename(p))):
    k = os.path.basename(p)[:-4]
    src = read(p)
    labs = re.findall(r'\\label\{([^}]*)\}', src)
    labels_of[k] = labs
    for l in labs:
        file_of.setdefault(l, k)
    gaps = [(t, b) for t, b in LEDGER.findall(src) if t.strip() not in NOT_GAP]
    if gaps:
        ledger[k] = (len(gaps), sum(len(b) for _, b in gaps))

p2 = json.load(open(os.path.join(CLO, 'closure_pass2_results.json'), encoding='utf-8'))
p2keys = {k for r in p2 for k in r['keys']}
WAVE3 = ['P3_S4_a', 'P3_S4_b', 'P4_S3_b', 'P9_S7_d', 'P9_S8_d', 'P11_S5_a', 'P11_S5_b', 'P11_S5_c', 'P12_S8_b', 'P12_S8_h']
CLOSER_KEYS = sorted([k for k in ledger if k not in p2keys and k not in WAVE3 and part_of(k) in (6, 11)], key=natural)
FABLE = {'P6_S9_b', 'P6_S6_e', 'P6_S3', 'P6_S8_d'}


def changed(key):
    """labels listed under CHANGED OR ADDED RESULTS of the current closure report that really are labels of the file"""
    path = os.path.join(CLO, key + '.closure.md')
    if not os.path.isfile(path):
        return []
    out = []
    have = set(labels_of.get(key, []))
    for lab in LAB.findall(section(read(path), 'CHANGED OR ADDED RESULTS')):
        lab = lab.rstrip('.')
        if lab in have and lab not in out and not lab.lower().endswith('ledger'):
            out.append(lab)
    return out


def file_order(key, labs):
    pos = {l: i for i, l in enumerate(labels_of[key])}
    return sorted(dict.fromkeys(labs), key=lambda l: pos.get(l, 10 ** 9))


# ---------------------------------------------------------------- 1. closing editors (workflows/closure.js)
jobs = [{'id': k, 'part': part_of(k), 'keys': [k], 'ledger': ledger[k][0], 'chars': ledger[k][1],
         'model': 'fable' if k in FABLE else 'opus'} for k in CLOSER_KEYS]
NOTE = (
    'SECOND CLOSING PASS (2 Dec 2026). The numbers in the paragraph STATE OF THE PAPER above are those of 30 Nov; now 119 Ledger remarks '
    'remain, in 64 files, and the label index has 4,428 lines. A first closing editor (30 Nov) and, in Part VI, a statement auditor of '
    'another system (1 Dec) have been through your file. READ FIRST: E:/Riemann Hypothesis/paper/tex/reviews/closure_pass1/<key>.closure.md '
    '(the first closing editor\'s report: what it resolved, what it left and why) and the sections CLOSURE and AUDIT REPAIR of the evidence '
    'file. Do not redo what is resolved. What remains are real arguments the first editor could not put on the page in one run: spend the '
    'whole run on them, largest first. Where the Lean cone under an item has over about 1,500 declarations, write the chain of intermediate '
    'statements, each stated precisely, each link proved or delegated by a pointer of kind (c); an item is closed when every idea that '
    'carries it is on the page, not when every declaration is rendered. Parts VII to XIV were closed a second time on 1 Dec, and many '
    'objects that were missing on 30 Nov are defined now: Grep the label index again before you keep an item open. The guide on added '
    'pages in your assignment is doubled for this pass. Where the assignment says a job is one of the hardest, read it as: the open items '
    'of your file are among the largest of the paper (its review may or may not record a blocker). '
    'YOUR CLOSURE REPORT reviews/closure/<key>.closure.md REPLACES the first-pass report in that folder (its copy is kept in '
    'reviews/closure_pass1/, which you must not edit): list in it only what THIS pass did, and under CHANGED OR ADDED RESULTS only the '
    'results this pass changed or added. If a write under reviews/ is refused, write the report under the same file name in your scratch '
    'directory and say so in notes. '
    'STATEMENT AUDIT OF 1 DEC: the auditor corrected printed statements in the Part VI files (reports reviews/audit_FA6_*.md: Grep your '
    'unit ids). Keep those corrections unless the Lean shows one to be mistaken (then say so in the evidence file); the Lean blocks quoted '
    'in those reports are not always verbatim (some declaration names were formed by analogy), so read the declaration yourself (rhq.py '
    'src) before relying on one. The remark titled "Per-lift ledger" (res:P6.S5.R08, in P6_S5_b) is a numbered mathematical result, not a '
    'gap remark: leave it. Never change a statement of Part 0 or Part I; what they should change goes under REQUESTS TO OTHER FILES. '
    'FOR THE EDITOR OF P6_S7_c ONLY: the Setting (near line 53) still defines Fin(t, X) as "the conjunction of the finiteness conditions", '
    'while the corrected statements res:P6.S7.R18.L11, res:P6.S7.R18 and res:P6.S7.R19 assume SumOK(t, X_a), "written Fin in the proof"; '
    'the Lean hypothesis is the whole structure GlobalTheory.FunObj.GridChoice.SumOK (clauses flat, flatA, fin, ex, vec, indep, cls, gam, '
    'wts, br, read), not only its finiteness clauses. Make the file consistent: one name, defined once as that whole structure with a '
    'reference to res:P6.S6.R10a(d), and check that each proof uses only what it states. '
    'FOR THE EDITOR OF P6_S7_a ONLY: the audit found that (N5) "Definite theta pairs" and (N6) "Adelic realisations" of the Notation left '
    'out axioms that the Lean structures of a definite theta pair and of its realisation carry; the missing clauses were patched inside '
    'res:P6.S7.R02 and by references to it. Compare (N5) and (N6) with the Lean structures field by field, put the missing clauses into '
    '(N5) and (N6) themselves, simplify res:P6.S7.R02 accordingly without changing what it asserts, and check that res:P6.S7.R03.L1 states '
    'the same exactness clauses.')
os.makedirs(os.path.join(WF, 'args'), exist_ok=True)
json.dump({'jobs': jobs, 'note': NOTE}, open(os.path.join(WF, 'args', 'pass2_claude_jobs.json'), 'w', encoding='utf-8'), indent=0, ensure_ascii=False)

# ---------------------------------------------------------------- 2. referees of the ten closer-finished files
p1 = json.load(open(os.path.join(CL1, 'closure_results.json'), encoding='utf-8'))
p1after = {}
for r in (p1 if isinstance(p1, list) else p1.get('results', [])):
    if len(r.get('keys', [])) == 1:
        p1after[r['keys'][0]] = r.get('ledger_remarks_after')
refs = []
for k in WAVE3:
    labs = file_order(k, changed(k))
    refs.append({'key': k, 'part': part_of(k), 'n': len(labs), 'only': ', '.join(labs), 'ledger_now': ledger.get(k, (0, 0))[0]})
ref_labels = {r['key']: set(r['only'].split(', ')) for r in refs}

# ---------------------------------------------------------------- 3. audit batches
fa = json.load(open(os.path.join(WF, 'args', 'full_audit_batches.json'), encoding='utf-8'))
DONE = {'FA6_0%d' % i for i in range(1, 8)} | {'FC7_01', 'FC7_02', 'FC13_01'}


def parse_only(s):
    d = collections.OrderedDict()
    for chunk in s.split('; '):
        k, _, labs = chunk.partition(': ')
        d[k.strip()] = [x.strip() for x in labs.split(',') if x.strip()]
    return d


NOTE_FA = ('These results have never been compared with the Lean in a pass separate from their first review. A random sample of such '
           'results, audited on 30 Nov 2026, found one in seven needing a correction; the usual faults were a hypothesis of the Lean root '
           'dropped, a clause of the root left out, a Lean totality convention carried into the statement, and one letter with two '
           'meanings. Judge each result strictly and on its own evidence: read the first Lean root on its Lean line and unfold every '
           'structure and predicate in it before deciding; what you did not unfold is NOT CHECKED, never EXACT. Do not touch anything '
           'outside the listed results.')
NOTE_P2 = ('Results of this list were changed or added on 1 Dec 2026 by the second closing pass, whose closing editor and referee were '
           'models of ANOTHER system (reports E:/Riemann Hypothesis/paper/tex/reviews/closure/<key>.closure.md and <key>.referee2.md). '
           'Those reports are claims to verify, not facts: the Lean they quote is not always verbatim (declaration names formed by '
           'analogy, two roots merged), so read every declaration yourself. In a random sample of 30 Nov about one statement in six '
           'written by that system needed a correction after its own review; the usual faults were a hypothesis of the Lean root dropped, '
           'a clause of the root left out, a Lean totality convention carried into the statement, one letter with two meanings, an object '
           'not defined at that point, and a first Lean name on the Lean line that does not exist (check that it does). Judge each result '
           'strictly and on its own evidence: unfold every structure and predicate of the first Lean root before deciding; what you did '
           'not unfold is NOT CHECKED, never EXACT. The proofs of the added lemmas were written by that system too. You are not asked to '
           'referee them; but where your reading of the Lean shows that a printed proof proves a different statement, or rests on a step '
           'that is false, treat it as the brief treats a proof left incomplete by a correction: a remark titled "Ledger" directly after '
           'the proof and an entry under needs_proof_repair. Do not touch anything outside the listed results. Never change a statement '
           'of Part 0 or Part I.')
NOTE_FC = (' Some results of this list are in it for another reason: their statements were corrected on 1 Dec by a statement auditor of '
           'that other system (reports reviews/audit_FC7_01.md, audit_FC7_02.md, audit_FC13_01.md); confirm or correct each correction '
           'against the Lean in the same way.')

batches = []
for b in fa:
    if b['tag'] in DONE:
        continue
    per = parse_only(b['only'])
    after, merged = [], 0
    for k in list(per):
        if k in ref_labels:                       # the referee audits what the second pass changed or added there
            per[k] = [l for l in per[k] if l not in ref_labels[k]]
            if per[k]:
                after.append(k)
            else:
                del per[k]
        elif k in p2keys:                         # second-pass results of the same file: one auditor for the file
            extra = [l for l in changed(k) if l not in per[k]]
            merged += len(extra)
            per[k] = file_order(k, per[k] + extra)
    for k in per:
        per[k] = [l for l in per[k] if l in set(labels_of[k])]
    per = collections.OrderedDict((k, v) for k, v in per.items() if v)
    note = NOTE_FA + (' ALSO: ' + NOTE_P2 if merged else '')
    files = list(per.items())
    total = sum(len(v) for _, v in files)
    groups = [files]
    if total > 62:                                # split by files, greedy
        groups, cur, n = [], [], 0
        for kv in files:
            if cur and n + len(kv[1]) > total / 2 + 4:
                groups.append(cur); cur, n = [], 0
            cur.append(kv); n += len(kv[1])
        groups.append(cur)
    for i, g in enumerate(groups):
        tag = b['tag'] + ('' if len(groups) == 1 else 'ab'[i] if len(groups) == 2 else chr(ord('a') + i))
        batches.append({'tag': tag, 'part': b['part'], 'keys': [k for k, _ in g], 'n': sum(len(v) for _, v in g),
                        'only': '; '.join('%s: %s' % (k, ', '.join(v)) for k, v in g), 'note': note,
                        'after': [k for k in after if k in dict(g)], 'model': 'opus'})

# what the cross-audit of 1 Dec corrected in Parts VII and XIII (rows DEVIATION or WRONG of its tables)
fc = collections.defaultdict(list)
for tag in ('FC7_01', 'FC7_02', 'FC13_01'):
    for ln in read(os.path.join(REV, 'audit_%s.md' % tag)).splitlines():
        if ln.startswith('|') and re.search(r'DEVIATION|WRONG', ln.split('|')[3] if ln.count('|') > 3 else ''):
            m = LAB.search(ln.split('|')[1])
            if m and m.group(0) in file_of:
                fc[file_of[m.group(0)]].append(m.group(0))
fc_total = sum(len(v) for v in fc.values())

per_file = collections.OrderedDict()
for k in sorted(set(p2keys) | set(fc), key=natural):
    if part_of(k) in (7, 8, 11, 13, 14) and k not in WAVE3:
        labs = file_order(k, changed(k) + fc.get(k, []))
        if labs:
            per_file[k] = labs
N = 42
cur, count, cur_part = collections.OrderedDict(), 0, None


def flush():
    global cur, count
    if cur:
        p = part_of(next(iter(cur)))
        tag = 'C2P%d_%s' % (p, chr(ord('a') + sum(1 for x in batches if x['tag'].startswith('C2P%d_' % p))))
        has_fc = any(l in fc.get(k, []) for k, v in cur.items() for l in v)
        batches.append({'tag': tag, 'part': p, 'keys': list(cur), 'n': count,
                        'only': '; '.join('%s: %s' % (k, ', '.join(v)) for k, v in cur.items()),
                        'note': NOTE_P2 + (NOTE_FC if has_fc else ''), 'after': [], 'model': 'opus'})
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
batches.sort(key=lambda b: (1 if b['after'] else 0))      # batches that wait for a referee go last

# no file in two jobs
seen = collections.Counter(k for b in batches for k in b['keys'])
dup = [k for k, c in seen.items() if c > 1]
clash = [k for k in seen if k in CLOSER_KEYS]
assert not dup and not clash, (dup, clash)
for b in batches:
    assert all(k in ref_labels for k in b['after'])
json.dump({'referees': refs, 'batches': batches}, open(os.path.join(WF, 'args', 'audit_wave_dec2.json'), 'w', encoding='utf-8'), indent=0, ensure_ascii=False)

# ---------------------------------------------------------------- 4. the workflow script
sa = read(os.path.join(WF, 'statement_audit.js')).splitlines()
prompt_line = next(i for i, l in enumerate(sa) if l.startswith('const prompt = (b) => `'))
schema_line = next(i for i, l in enumerate(sa) if l.startswith('const SCHEMA = '))
audit_prompt = '\n'.join(sa[prompt_line:schema_line])
sent = 'They were changed or added by a later edit, after an earlier audit had found the rest exact: '
assert sent in audit_prompt
audit_prompt = audit_prompt.replace(sent, 'Why each is in this batch is said in the note that follows the list: ')
audit_schema = sa[schema_line]

REF_PROMPT = r'''const refPrompt = (r) => `
PROJECT CONTEXT
We are finishing ONE formal mathematics paper that presents, in ordinary mathematics, the Lean 4 proof of the Riemann Hypothesis and of GRH for Dirichlet L-functions formalized by L. Alpöge (READ-ONLY Lean source at ${ROOT}/lean-archive/lean/src; it is the only source of truth). The paper's design: ${BP}/blueprint.md (360 KB; never read it whole: Grep a heading, then Read with offset/limit; sections "## CONVENTIONS" and "## STYLE RULES FOR WRITERS" matter here) and ${BP}/results_part${r.part}.jsonl (one JSON line per planned result). Notation: ${TEX}/macros.tex. Meaning of the proof's objects and parameters: ${BP}/trace2/*.md. Every label of the paper: ${TEX}/reviews/label_index.tsv (columns: label, file key, environment, title); to read a result of another file, Grep its label in ${TEX}/sections/<file key>.tex and Read around that line.
LOOKUP TOOLS (exact absolute paths):   python "${ROOT}/analysis/rhq.py" sig NAME | src NAME [--max N] | file PATH [--from L] [--to L] | sql "SELECT ..."     and     python -X utf8 "${ROOT}/analysis/rhx.py" show NAME | deps NAME | kids NAME | find SUBSTR | users NAME
"sig" prints a statement, "src" the whole declaration with its proof. Much content hides in structures: unfold them. Directory and file names in the archive mean nothing.
LEVEL OF DETAIL OF THE PAPER (fixed by the user): a careful research paper, not a line-by-line rendering of the Lean. Statements are exactly faithful to the Lean. In a proof, (a) a REAL ARGUMENT (an idea, a construction, an estimate that carries the proof, a case distinction that matters, an interchange of limits that needs a reason, any step a specialist would not see at once) is written out, or sketched so that every key step and every intermediate statement is on the page; (b) a CLASSICAL RESULT is cited precisely (an Appendix A entry res:A.<n>.<m>, or a named theorem with a standard reference); (c) a ROUTINE VERIFICATION gets one sentence and a pointer "(formalized as \\LeanRef{Full.Lean.name})", which is a legitimate justification and not a gap, provided the declaration's statement says what the sentence says and no real argument hides in it.

YOUR ASSIGNMENT (second-pass referee of ONE section file). On 1 Dec 2026 a closing editor made the second closing pass on ${TEX}/sections/${r.key}.tex: it resolved remarks titled "Ledger" (the open items of the paper) by writing new lemmas, rewriting proofs and adding citations. That editor was a model of ANOTHER system; nobody has checked its work. You are the independent check, and you did not write this file. Its report: ${TEX}/reviews/closure/${r.key}.closure.md (headings ITEMS, CHANGED OR ADDED RESULTS, STILL OPEN, APPENDIX A REQUESTS, REQUESTS TO OTHER FILES, EDITORS' ITEMS). The first-pass report: ${TEX}/reviews/closure_pass1/${r.key}.closure.md. The evidence file: ${TEX}/sections/${r.key}.evidence.md (section CLOSURE). In a random sample audited on 30 Nov, about one statement in six written by that system differed from the Lean after its own review. Its usual faults: (a) a Lean totality convention (x/0 = 0, log 0 = 0, junk values, truncated subtraction on naturals) carried silently into a statement, or the case it covers silently dropped; (b) a hypothesis or a clause of the Lean root left out; (c) a neighbouring statement printed instead of the first Lean root, or a special case where the Lean is general; (d) one letter with two meanings inside a statement; (e) an object used in a statement that is not defined at that point of the paper; (f) "Lean evidence" quoted in its reports that is not verbatim (declaration names formed by analogy, two roots merged). Treat its report as a claim; read every declaration yourself.
The results this pass changed or added (${r.n}): ${r.only}
1. STATEMENT AUDIT. For each of these results: read the printed statement; check that the first name on its \\Lean line exists; read the Lean statement of that root (sig) and unfold the definitions and structures it uses (src) as deep as needed to know exactly what it says; then decide: EXACT (the printed statement says the same, or is a correctly proved stronger form: say which), DEVIATION (differs in a way that leaves it true: say how), WRONG (false, ill-defined at some point of its range, or not what the Lean proves), or NOT CHECKED (never guess: what you did not unfold is NOT CHECKED). Check every hypothesis, the order of quantifiers, every constant and range, the edge cases, and that each object is defined at that point. Correct each DEVIATION or WRONG statement in place (minimal change; keep labels, origin marks and \\Lean lines; no Lean identifier in a printed statement; Lean totality conventions made explicit).
2. PROOF REVIEW. For each result the pass ADDED, each proof it rewrote, and each Ledger item its report marks as resolved by a real argument: read the printed proof against the Lean proof body (src of the root and of the lemmas it calls, to the depth needed). Is every step correct, and justified by an earlier numbered result (look it up in the label index and read its printed statement: it must give what is used, under hypotheses available here), an Appendix A entry, or a computation shown? Does the proof prove the statement as it now stands? Redo the key computations. Check each new pointer \\LeanRef: the declaration exists, its statement says what the sentence says, and the step is in fact routine. For an item resolved as "written elsewhere": the cited result must state what the text uses. Severity: blocker = a wrong statement, a proof that is invalid or missing at an essential step, or a real argument hidden behind a pointer at the essential step; major = a real gap in a step, a missing hypothesis, a wrong constant, a wrong pointer or citation; minor = style, notation, exposition.
3. REPAIR IN PLACE every blocker and major that you can repair from the Lean in this run, to the LEVEL OF DETAIL above; re-check against the Lean whatever you change. What you cannot repair: put directly after the proof ONE remark titled "Ledger" that says exactly what remains unproved on the page, with the Lean entry points and their approximate size (number of declarations), and report the result under needs_proof_repair. If the editor removed a Ledger remark whose item is not in fact resolved on the page, restore it in that form. Never paper over a step: an honest open item is acceptable in the final paper, a false "complete" is not.
4. REMAINING LEDGER REMARKS (Grep "Ledger"): each must say exactly what is open, with Lean entry points and size, and list nothing that is resolved.
Do not rewrite text that has no fault, and change nothing outside what this pass touched, except a fault you prove against the Lean (record it).
OUTPUT FILES: (i) ${TEX}/sections/${r.key}.tex, edited in place (keep its line ends as they are); (ii) append to ${TEX}/sections/${r.key}.evidence.md a section "REFEREE 2" (per finding: the Lean declarations read, each PROOF-READ or STATEMENT-READ; what you changed); (iii) the report ${TEX}/reviews/closure/${r.key}.referee2.md with the headings "## STATEMENT AUDIT" (table: id | first Lean root | verdict before repair | what differed | fix applied), "## PROOF REVIEW" (per finding: unit, severity, the issue with the Lean evidence, the fix), "## LEDGER REMARKS" (what remains and why), "## CHANGED BY THE REFEREE" (the labels of results whose printed statement you changed or which you added, one per line), "## REQUESTS TO OTHER FILES". If a write under reviews/ is refused, write the report under the same file name in your scratch directory and say so in notes.
BUILD after editing, until 0 undefined control sequences:  python "${TEX}/build_section.py" "${TEX}/sections/${r.key}.tex" --name ${r.key}_ref2   (undefined references to results of OTHER files are expected when a file is compiled alone; a \\cref to a label that is in neither this file nor the label index is an error: fix it).
RULES: edit only those three files and a scratch directory ${TEX}/build/scratch_ref2_${r.key}/. Never edit the blueprint, macros.tex, preamble.tex, label_index.tsv or another section file. Never change a statement of Part 0 or Part I. Never delete, move or rename anything; no git, no installs, no network; never touch a .claude folder; absolute paths; do not cd; never print a whole large file.
In the structured answer: results_audited, exact, deviations, wrong, not_checked and blockers, majors, minors describe the editor's work BEFORE your repair; the closer_* fields are counts read from the ITEMS table of the editor's report (all items, and how many it gave kind (1) written elsewhere, (2) classical, (3) routine, (4) real argument written); ledger_remarks_after is the number of remarks titled "Ledger" in the file when you finish, still_open their labels, each with a phrase; changed_by_referee the labels of results whose statement you changed or which you added.`
const REF_SCHEMA = { type: 'object', properties: { compiled: { type: 'boolean' }, results_audited: { type: 'number' }, exact: { type: 'number' }, deviations: { type: 'number' }, wrong: { type: 'number' }, not_checked: { type: 'number' }, statements_corrected: { type: 'number' }, blockers: { type: 'number' }, majors: { type: 'number' }, minors: { type: 'number' }, proofs_repaired: { type: 'number' }, needs_proof_repair: { type: 'array', items: { type: 'object', properties: { file_key: { type: 'string' }, unit: { type: 'string' }, issue: { type: 'string' } }, required: ['file_key', 'unit', 'issue'] } }, ledger_remarks_after: { type: 'number' }, still_open: { type: 'array', items: { type: 'string' } }, closer_items: { type: 'number' }, closer_written_elsewhere: { type: 'number' }, closer_classical: { type: 'number' }, closer_routine: { type: 'number' }, closer_real_argument_written: { type: 'number' }, closer_appendix_requests: { type: 'number' }, changed_by_referee: { type: 'array', items: { type: 'string' } }, pages: { type: 'number' }, notes: { type: 'string', description: 'at most 60 words: what the chief editor must know' } }, required: ['compiled', 'results_audited', 'exact', 'deviations', 'wrong', 'blockers', 'majors', 'needs_proof_repair', 'ledger_remarks_after', 'still_open'] }
'''

BODY = r'''
phase('Referee')
log(`Wave of 2 Dec: ${REFS.length} second-pass referees, ${BATCHES.length} audit batches (${BATCHES.reduce((a, b) => a + b.n, 0)} statements); ${BATCHES.filter(b => b.after.length).length} batches wait for a referee`)
const refP = {}
for (const r of REFS) {
  refP[r.key] = agent(refPrompt(r), { model: 'opus', effort: 'xhigh', label: `referee2:${r.key}`, phase: 'Referee', schema: REF_SCHEMA })
    .then(x => { if (x) log(`referee2 ${r.key}: ${x.results_audited} audited, ${x.exact} exact, ${x.deviations} dev, ${x.wrong} wrong; ${x.blockers} blockers, ${x.majors} majors; Ledger now ${x.ledger_remarks_after}; ${x.compiled ? 'compiled' : 'NOT COMPILED'}`); return x ? { key: r.key, ...x } : null })
    .catch(() => null)
}
const aud = await parallel(BATCHES.map(b => async () => {
  if (b.after.length) await Promise.all(b.after.map(k => refP[k]))
  const x = await agent(prompt(b), { model: 'opus', effort: 'xhigh', label: `audit:${b.tag}`, phase: 'Audit', schema: SCHEMA })
  if (x) log(`${b.tag}: ${x.results_audited} audited, ${x.exact} exact, ${x.deviations} deviations, ${x.wrong} wrong, ${x.needs_proof_repair.length} need proof repair`)
  return x ? { tag: b.tag, ...x } : null
}))
const ref = await Promise.all(REFS.map(r => refP[r.key]))
const okA = aud.filter(Boolean), okR = ref.filter(Boolean)
const sum = (xs, f) => xs.reduce((a, r) => a + (r[f] || 0), 0)
return {
  referees: { jobs: REFS.length, done: okR.length, failed: REFS.filter((r, i) => !ref[i]).map(r => r.key), audited: sum(okR, 'results_audited'), exact: sum(okR, 'exact'), deviations: sum(okR, 'deviations'), wrong: sum(okR, 'wrong'), blockers: sum(okR, 'blockers'), majors: sum(okR, 'majors'), not_compiled: okR.filter(r => !r.compiled).map(r => r.key), repairs: okR.flatMap(r => r.needs_proof_repair.map(x => x.file_key + ' ' + x.unit)) },
  audit: { batches: BATCHES.length, done: okA.length, failed: BATCHES.filter((b, i) => !aud[i]).map(b => b.tag), audited: sum(okA, 'results_audited'), exact: sum(okA, 'exact'), deviations: sum(okA, 'deviations'), wrong: sum(okA, 'wrong'), not_checked: sum(okA, 'not_checked'), corrected: sum(okA, 'statements_corrected'), repairs: okA.flatMap(r => r.needs_proof_repair.map(x => x.file_key + ' ' + x.unit)) },
}
'''

HEAD = '''export const meta = {
  name: 'rh-paper-audit-wave-dec2',
  description: 'Second-pass referees of ten section files, then statement audits of the not yet audited Parts and of what the second closing pass changed or added',
  phases: [
    { title: 'Referee', detail: 'one Opus xhigh referee per file whose second-pass closer had no referee' },
    { title: 'Audit', detail: 'one Opus xhigh auditor per batch of about 45 statements; a batch that shares a file with a referee waits for it' },
  ],
}
const ROOT = 'E:/Riemann Hypothesis'
const BP = ROOT + '/paper/blueprint'
const TEX = ROOT + '/paper/tex'
'''
js = (HEAD + 'const REFS = ' + json.dumps(refs, ensure_ascii=False) + '\n'
      + 'const BATCHES = ' + json.dumps([{k: b[k] for k in ('tag', 'part', 'keys', 'n', 'only', 'note', 'after')} for b in batches], ensure_ascii=False) + '\n'
      + audit_prompt + '\n' + audit_schema + '\n' + REF_PROMPT + BODY)
open(os.path.join(WF, 'audit_wave_dec2.js'), 'w', encoding='utf-8').write(js)

# ---------------------------------------------------------------- 5. closure.js with the jobs and the note embedded
cj = read(os.path.join(WF, 'closure.js'))
a = 'const JOBS = Array.isArray(args) ? args : (args && args.jobs) || []'
b_ = "const NOTE = (args && !Array.isArray(args) && args.note) ? String(args.note) : ''"
assert a in cj and b_ in cj
cj = cj.replace(a, 'const JOBS = ' + json.dumps(jobs, ensure_ascii=False)).replace(b_, 'const NOTE = ' + json.dumps(NOTE, ensure_ascii=False))
cj = cj.replace("name: 'rh-paper-closure'", "name: 'rh-paper-closure-pass2'")
open(os.path.join(WF, 'closure_pass2_claude.js'), 'w', encoding='utf-8').write(cj)

# ---------------------------------------------------------------- summary
print('CLOSERS', len(jobs), 'files; Ledger remarks', sum(j['ledger'] for j in jobs), '; Fable:', sorted(FABLE))
print('REFEREES', len(refs), 'files;', sum(r['n'] for r in refs), 'results:', ', '.join('%s %d' % (r['key'], r['n']) for r in refs))
print('AUDIT BATCHES', len(batches), 'statements', sum(b['n'] for b in batches), '; cross-audit corrections re-checked (VII, XIII):', fc_total)
for b in batches:
    print('  %-9s part %2d  n=%3d  files=%2d  %s' % (b['tag'], b['part'], b['n'], len(b['keys']), ('after ' + ','.join(b['after'])) if b['after'] else ''))
print('script', os.path.join(WF, 'audit_wave_dec2.js'), len(js), 'bytes')
