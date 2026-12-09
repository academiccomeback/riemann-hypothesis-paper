#!/usr/bin/env python3
"""Regenerate, from the section files as they stand, the two appendix pieces that are pure bookkeeping:

  sections/P16_S15.tex    Appendix D: the gap ledger (what a Ledger remark is, what the closing pass did, the counts by
                          Part before and after, and the complete list of the remarks that remain, each by \\cref)
  sections/P16_S13_c.tex  Appendix B, supplement B.4: the numbered results added after the concordance table of B.1 was
                          made (closing pass and audits), each with the Lean declarations of its \\Lean line

  python -X utf8 appendix_BD.py [--out-dir DIR] [--date "30 November 2026"]

--out-dir writes the two files there instead of sections/ (a test). The "before" state is read from the build copies of
the working manuscript of 29 Nov 2026 (build/working_20261129/body*.tex); the kinds of the resolved items are read from
reviews/closure/closure_results.json (written by closure_collect.py from the workflow journals).
"""
import io, os, re, sys, glob, json, collections

HERE = os.path.dirname(os.path.abspath(__file__))
SEC = os.path.join(HERE, 'sections')
OLD = os.path.join(HERE, 'build', 'working_20261129')
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
LEDGER = re.compile(r'\\begin\{remark\}\[([^\]]*[Ll]edger[^\]]*)\](.*?)\\end\{remark\}', re.S)
ROMAN = {0: '0', 1: 'I', 2: 'II', 3: 'III', 4: 'IV', 5: 'V', 6: 'VI', 7: 'VII', 8: 'VIII', 9: 'IX', 10: 'X', 11: 'XI',
         12: 'XII', 13: 'XIII', 14: 'XIV', 15: 'A'}
NOT_A_GAP = {'res:P6.S5.R08', 'res:D.1'}   # remarks whose title contains the word but which record no gap


def opt(name, default=None):
    if name in sys.argv:
        return sys.argv[sys.argv.index(name) + 1]
    return default


def natural(key):
    return [int(t) if t.isdigit() else t for t in re.split(r'(\d+)', key)]


def part_of(key):
    return int(re.match(r'P(\d+)_', key).group(1))


def num(n):
    return '{:,}'.format(n).replace(',', '{,}')


def balanced(src, i):
    """src[i] == '{': return the content up to the matching brace."""
    depth, j = 0, i
    while j < len(src):
        if src[j] == '\\':
            j += 2
            continue
        if src[j] == '{':
            depth += 1
        elif src[j] == '}':
            depth -= 1
            if depth == 0:
                return src[i + 1:j]
        j += 1
    return src[i + 1:]


def top_split(text):
    """Split at commas that are not inside braces."""
    out, depth, cur, i = [], 0, [], 0
    while i < len(text):
        c = text[i]
        if c == '\\' and i + 1 < len(text):
            cur.append(text[i:i + 2]); i += 2
            continue
        if c == '{':
            depth += 1
        elif c == '}':
            depth -= 1
        if c == ',' and depth == 0:
            out.append(''.join(cur).strip()); cur = []
        else:
            cur.append(c)
        i += 1
    out.append(''.join(cur).strip())
    return [x for x in out if x]


def ledgers(src):
    """(label to cite, title, text length) for each gap remark of a file."""
    out = []
    for m in LEDGER.finditer(src):
        body = m.group(2)
        lab = re.search(r'\\label\{([^}]*)\}', body)
        if lab:
            cite = lab.group(1)
        else:
            prev = re.findall(r'\\label\{((?:res|rem):[^}]*)\}', src[:m.start()])
            cite = prev[-1] if prev else None
        if cite in NOT_A_GAP:
            continue
        out.append((cite, bool(lab), len(re.sub(r'\s+', ' ', body))))
    return out


date = opt('--date', '9 December 2026')
out_dir = opt('--out-dir', SEC)
os.makedirs(out_dir, exist_ok=True)

keys = sorted((os.path.basename(p)[:-4] for p in glob.glob(os.path.join(SEC, '*.tex'))), key=natural)
keys = [k for k in keys if part_of(k) <= 15]
src = {k: open(os.path.join(SEC, k + '.tex'), encoding='utf-8', errors='replace').read() for k in keys}

# ---- the state before the closing pass: the build copies of 29 Nov (same order of files as the natural order of keys)
old_labels, old_ledger = set(), collections.Counter()
old_keys = [k for k in keys]
all_keys_then = sorted((os.path.basename(p)[:-4] for p in glob.glob(os.path.join(SEC, '*.tex'))), key=natural)
all_keys_then = [k for k in all_keys_then if k != 'P16_S13_c']
have_old = os.path.isfile(os.path.join(OLD, 'body0.tex'))
if have_old:
    for i, k in enumerate(all_keys_then):
        p = os.path.join(OLD, 'body%d.tex' % i)
        if not os.path.isfile(p):
            continue
        s = open(p, encoding='utf-8', errors='replace').read()
        old_labels.update(re.findall(r'\\label\{([^}]*)\}', s))
        if part_of(k) <= 15:
            old_ledger[part_of(k)] += len(ledgers(s))

# ---- now
now = collections.OrderedDict()
per = collections.defaultdict(lambda: [0, 0, 0, 0, 0, 0])   # files, results, remarks, chars, pointers, files with remarks
for k in keys:
    s = src[k]
    L = ledgers(s)
    now[k] = L
    p = per[part_of(k)]
    p[0] += 1
    p[1] += len([l for l in re.findall(r'\\label\{res:([^}]*)\}', s) if not l.lower().endswith('ledger')])
    p[2] += len(L); p[3] += sum(x[2] for x in L); p[4] += len(re.findall(r'\\LeanRef\{', s)); p[5] += 1 if L else 0
tot = [sum(per[n][i] for n in per) for i in range(6)]
old_total = sum(old_ledger.values())

def read_kinds(rp):
    """Totals of one closing pass from its closure_results.json (None if the file is missing)."""
    if not os.path.isfile(rp):
        return None
    res = json.load(open(rp, encoding='utf-8'))
    k = {f: sum(int(r.get(f) or 0) for r in res) for f in ('items', 'written_elsewhere', 'classical', 'routine', 'real_argument_written')}
    k['jobs'] = len(res)
    k['files'] = sum(len(r.get('keys') or []) for r in res)
    k['before'] = sum(int(r.get('ledger_remarks_before') or 0) for r in res)
    k['after'] = sum(int(r.get('ledger_remarks_after') or 0) for r in res)
    return k


# Two closing passes: the first (30 Nov 2026) is kept in reviews/closure_pass1/, the second (1 and 2 Dec 2026) is in
# reviews/closure/. If closure_pass1/ does not exist, reviews/closure/ is the first and only pass.
P1 = os.path.join(HERE, 'reviews', 'closure_pass1', 'closure_results.json')
P2 = os.path.join(HERE, 'reviews', 'closure', 'closure_results.json')
two_passes = os.path.isfile(P1)
kinds = read_kinds(P1 if two_passes else P2)
kinds2 = read_kinds(P2) if two_passes else None
PASS1_DATE = opt('--pass1-date', '30 November 2026')
PASS2_DATE = opt('--pass2-date', '1 and 2 December 2026')

# ---- Appendix D
rows = []
for n in sorted(per):
    a = per[n]
    rows.append('%s & %d & %s & %s & %s & %s & %s \\\\' % (ROMAN[n], a[0], num(a[1]), num(old_ledger.get(n, 0)) if have_old else '--', num(a[2]), num(a[3]), num(a[4])))
open_rows = []
for k, L in now.items():
    for cite, own, size in L:
        where = 'Part~%s' % ROMAN[part_of(k)] if part_of(k) <= 14 else 'Appendix~A'
        open_rows.append('%s & %s & \\texttt{%s} & %s \\\\' % ('\\cref{%s}' % cite if cite else '(unlabelled)', where, k.replace('_', '\\_'), num(size)))

if kinds:
    done = kinds['written_elsewhere'] + kinds['classical'] + kinds['routine'] + kinds['real_argument_written']
    pass_text = (
        'The closing pass of %s went through the %s section files that carried such remarks, in %s jobs, and took every '
        'item of every remark on its own: %s items in all. Each was looked up in the formalization and treated as what it '
        'turned out to be. %s items had meanwhile been written elsewhere in the paper (a Part that did not exist when the '
        'remark was made) and are now cited there; %s are classical results, now cited by their Appendix~A entry or by a '
        'standard reference; %s are routine verifications, now one sentence with a pointer to the declaration that proves '
        'them; and %s are real arguments, now written out as numbered lemmas with proofs. That is %s items, or $%.0f\\%%$. '
        'The other %s items are real arguments that the pass did not reconstruct; they are what the remaining remarks '
        'record, each rewritten to say exactly what is left, with its entry points in the formalization and their size.'
        % (PASS1_DATE if two_passes else date, num(kinds['files']), num(kinds['jobs']), num(kinds['items']), num(kinds['written_elsewhere']), num(kinds['classical']),
           num(kinds['routine']), num(kinds['real_argument_written']), num(done), 100.0 * done / max(1, kinds['items']),
           num(max(0, kinds['items'] - done))))
    if kinds2:
        done2 = kinds2['written_elsewhere'] + kinds2['classical'] + kinds2['routine'] + kinds2['real_argument_written']
        pass_text += (
            ' A second closing pass, of %s, went through the %s section files that still carried a remark, file by file, '
            'with the report of the first pass in hand; the work of each editor was then read against the formalization '
            'by a referee or by a statement auditor. The editors split what was left into %s items and resolved %s of them: '
            '%s written elsewhere in the paper by then, %s classical, %s routine, and %s real arguments, now written out as '
            'numbered lemmas or, where the formal development under an item runs to thousands of declarations, as the chain '
            'of its intermediate statements with each link proved or delegated. Where a referee found that a proof written '
            'in this pass was only an outline, the remark was restored and says what the outline leaves open.'
            % (PASS2_DATE, num(kinds2['files']), num(kinds2['items']), num(done2), num(kinds2['written_elsewhere']), num(kinds2['classical']),
               num(kinds2['routine']), num(kinds2['real_argument_written'])))
else:
    pass_text = 'The closing pass of %s went through the section files that carried such remarks and resolved the items it could; the remaining remarks were rewritten to say exactly what is left.' % date

# ---- the third pass (5 to 7 Dec 2026), the independent check and the fourth pass (9 Dec 2026)
_CL = os.path.join(HERE, 'reviews', 'closure')
_load = lambda fn: json.load(open(os.path.join(_CL, fn), encoding='utf-8')) if os.path.isfile(os.path.join(_CL, fn)) else []
_sum = lambda rows, f: sum(int(r.get(f) or 0) for r in rows)
r3 = _load('closure_pass3_results.json')
if kinds and r3:
    stB = _load('stageB_review2_results.json')
    pass_text += (
        ' A third closing pass, of 5 to 7 December 2026, went through the %s section files that still carried a remark '
        '(%s remarks), each file by an editor and then by a referee of the same system: it wrote %s real arguments as '
        'numbered lemmas and left %s remarks%s.'
        % (num(len(r3)), num(_sum(r3, 'ledger_remarks_before')), num(_sum(r3, 'real_argument_written')), num(_sum(r3, 'ledger_remarks_after')),
           ('; a second reading of the proofs of Parts~II, III, V and~X in the same days put %s more, where a printed '
            'proof was an outline' % num(_sum(stB, 'ledger_after'))) if _sum(stB, 'ledger_after') else ''))
    d9 = []
    for fn in ('referee_w1_results.json', 'closure_pass4_run1_results.json', 'stage2_now_results.json', 'stage2_loop_results.json', 'stage2_last_results.json', 'stage2_x_results.json'):
        d9 += _load(fn)
    c4 = [r for r in d9 if str(r.get('label', '')).startswith('close4:')]
    f9 = [r for r in d9 if str(r.get('label', '')).startswith('referee4')]
    if f9:
        pass_text += (
            ' On 9 December 2026 independent referees, model runs of another system, read against the formalization what '
            'the third pass had written, step by step. Where a printed proof was an outline they completed it (%s proofs '
            'repaired) or put a remark that says what is not on the page (%s remarks put). So a remark in the table below '
            'may stand in a file that the third pass had left without one.'
            % (num(_sum(f9, 'proofs_repaired')), num(_sum(f9, 'ledger_restored'))))
    if c4:
        pass_text += (
            ' A fourth closing pass of the same day took the remarks then standing. What they name are finite developments '
            'of the formalization, each with a named entry point; in %s runs on %s section files the pass wrote out %s of '
            'them as numbered lemmas, and its lemmas were read by the same referees. The entry points that are still open '
            'are named in the remarks that remain.'
            % (num(len(c4)), num(len({str(r.get('label')).split(':')[1] for r in c4})), num(_sum(c4, 'entry_points_written'))))

D = []
D.append('% P16_S15.tex -- Appendix D: gap ledger, unit D.1 of blueprint/results_part16.jsonl.')
D.append('% GENERATED by paper/tex/appendix_BD.py from the section files; do not edit by hand, rerun the script.')
D.append('% Body only (no \\documentclass, no \\begin{document}).')
D.append('')
D.append('\\section{Appendix D: gap ledger}\\label{sec:P16.S15}')
D.append('')
D.append('This appendix lists every place of the paper where a real argument of the formal proof is used and not explained. '
         'There are %s such places, in %s of the %s section files of Parts~0 to~XIV and Appendix~A; each is a remark titled '
         '``Ledger\'\' that stands next to the result concerned. Everywhere else a step is either proved in the text, or cited '
         'from the literature, or is a routine verification delegated to the formalization by a pointer.'
         % (num(tot[2]), num(tot[5]), num(tot[0])))
D.append('')
D.append('\\begin{remark}[Gap ledger]\\label{res:D.1}\\Origin{F}')
D.append('\\emph{1. What is recorded.} The paper sorts the steps of a proof into three kinds. A \\emph{real argument} (an idea, a '
         'construction, an estimate that carries the proof, a case distinction that matters) is written out or sketched with '
         'its key steps. A \\emph{classical result} is cited. A \\emph{routine verification} gets one sentence and a pointer to '
         'the declaration of the formalization that proves it; there are %s such pointers in the paper, and they are '
         'justifications, not gaps. A remark titled ``Ledger\'\' records what falls outside these three: a real argument that '
         'the text names, with its entry points in the formalization, and does not explain. The statements of the paper do '
         'not depend on these remarks: every numbered statement is a statement of the formalization, which proves it; what a '
         'Ledger remark marks is a place where the reader must go to the formalization for the reason.' % num(tot[4]))
D.append('')
D.append('\\medskip\\noindent\\emph{2. The closing passes.} When the Parts were first drafted, one after another, they carried %s '
         'such remarks. %s In this edition %s remarks remain (%s characters of text), in %s files; the count includes the '
         'remarks that the statement audits added where a corrected statement is no longer covered by its printed proof.'
         % (num(old_total) if have_old else 'more', pass_text, num(tot[2]), num(tot[3]), num(tot[5])))
D.append('')
D.append('\\medskip\\noindent\\emph{3. Where they are.} \\Cref{tab:P16.S15.ledger} gives the counts by Part, and \\cref{tab:P16.S15.open} '
         'lists every remaining remark. A remark is cited by its own label where it has one, and otherwise by the result it '
         'follows.')
D.append('\\end{remark}')
D.append('{\\raggedright\\Lean{(none: the ledger is collected from the paper itself)}\\par}')
D.append('')
D.append('\\begin{table}[htbp]')
D.append('\\centering\\footnotesize\\setlength{\\tabcolsep}{5pt}')
D.append('\\begin{tabular}{@{}lrrrrrr@{}}')
D.append('\\toprule')
D.append('Part & Files & Results & Before & Now & Text (chars) & Pointers \\\\')
D.append('\\midrule')
D.extend(rows)
D.append('\\midrule')
D.append('All & %d & %s & %s & %s & %s & %s \\\\' % (tot[0], num(tot[1]), num(old_total) if have_old else '--', num(tot[2]), num(tot[3]), num(tot[4])))
D.append('\\bottomrule')
D.append('\\end{tabular}')
D.append('\\caption{Ledger remarks by Part, before the closing passes and in the edition of %s (A = Appendix~A). ``Before\'\' and ``Now\'\' count the Ledger remarks, ``Text\'\' the length of those that remain, ``Results\'\' the numbered results, ``Pointers\'\' the routine verifications delegated to the formalization.}\\label{tab:P16.S15.ledger}' % date)
D.append('\\end{table}')
D.append('')
if open_rows:
    D.append('{\\footnotesize\\setlength{\\tabcolsep}{5pt}')
    D.append('\\begin{longtable}{@{}>{\\raggedright\\arraybackslash}p{6.2cm}llr@{}}')
    D.append('\\caption{Every remaining Ledger remark, in the order of the paper. The last column is the length of the remark in characters.}\\label{tab:P16.S15.open}\\\\')
    D.append('\\toprule remark & where & file & chars \\\\ \\midrule \\endfirsthead')
    D.append('\\toprule remark & where & file & chars \\\\ \\midrule \\endhead')
    D.append('\\bottomrule \\endfoot')
    D.extend(open_rows)
    D.append('\\end{longtable}')
    D.append('}')
else:
    D.append('\\noindent No Ledger remark remains.\\label{tab:P16.S15.open}')
D.append('')
open(os.path.join(out_dir, 'P16_S15.tex'), 'w', encoding='utf-8').write('\n'.join(D))

# ---- Appendix B, supplement B.4
# Since stage F (7 Dec 2026) the table of B.1 is made again from the text: B.4 then lists only what B.1 does not have.
B1 = os.path.join(SEC, 'P16_S13_a.tex')
b1_labels = set(re.findall(r'cref\{(res:[^}]*)\}', open(B1, encoding='utf-8', errors='replace').read())) if os.path.isfile(B1) else set()
B1_CURRENT = len(b1_labels) > 3000 and '--b1-old' not in sys.argv
B1_DATE = opt('--b1-date', '7 December 2026')
added = []
ENVB = re.compile(r'\\begin\{(theorem|proposition|lemma|corollary|definition|construction|remark)\}')
for k in keys:
    s = src[k]
    for m in re.finditer(r'\\label\{(res:[^}]*)\}', s):
        lab = m.group(1)
        if lab in (b1_labels if B1_CURRENT else old_labels) or lab.lower().endswith('ledger') or not (have_old or B1_CURRENT):
            continue
        # the environment that carries the label, its end, and the \Lean line that follows it
        b = [x for x in ENVB.finditer(s, max(0, m.start() - 800), m.start())]
        env = b[-1].group(1) if b else ''
        e = s.find('\\end{%s}' % env, m.end()) if env else -1
        lean = ''
        if e >= 0:
            lm = re.compile(r'\\Lean\{').search(s, e, e + 400)
            if lm:
                lean = balanced(s, lm.end() - 1)
        names = top_split(re.sub(r'\s+', ' ', lean))
        first = names[0] if names else ''
        if first and (first.count('{') != first.count('}') or '%' in first or '\\par' in first or len(first) > 400):
            first = '(see the \\textsc{Lean} line of the result)'
        if first.startswith('('):
            cell = '\\emph{%s}' % first.strip('()')
        elif first:
            cell = '\\texttt{%s}%s' % (first, (' (+%d)' % (len(names) - 1)) if len(names) > 1 else '')
        else:
            cell = '\\emph{no \\textsc{Lean} line}'
        added.append((k, lab, env, cell))

B = []
B.append('% P16_S13_c.tex -- Appendix B, supplement B.4: results added after the concordance table of B.1 was made.')
B.append('% GENERATED by paper/tex/appendix_BD.py from the section files; do not edit by hand, rerun the script.')
B.append('% Body only. Not a \\section: it continues Appendix B.')
B.append('')
B.append('\\begin{remark}[Supplement to the concordance: results added in the closing passes]\\label{res:B.4}\\Origin{F}')
if B1_CURRENT:
    B.append('The table of \\cref{res:B.1} was made again from the text of the paper on %s, after the closing passes '
             '(\\cref{res:D.1}). This supplement, of %s, lists what is in the paper and not in that table: %s. '
             '%s' % (B1_DATE, date,
                     ('%s numbered results, most of them lemmas written after the table was made' % num(len(added))) if added else 'nothing',
                     ('\\Cref{tab:B4-added} lists them in the order of the paper, each with the first declaration of its '
                      '\\textsc{Lean} line and the number of further declarations on that line. Their evidence level is recorded '
                      'in the evidence file of the section, under the headings ``CLOSURE\'\' and ``REFEREE\'\'.') if added else
                     'Every numbered result of the paper has its row in the table of \\cref{res:B.1}.'))
else:
    B.append('The table of \\cref{res:B.1} was made before the closing passes (\\cref{res:D.1}) and records the paper as it stood '
             'then; this supplement is of %s. The closing passes, the audits after them and the merge of the proposed entries '
             'into Appendix~A added %s numbered results: most are lemmas that write out an argument which a Ledger remark had '
             'only named, the others classical results now stated in Appendix~A. \\Cref{tab:B4-added} lists them in the order of the paper, each with '
             'the first declaration of its \\textsc{Lean} line and the number of further declarations on that line. Their evidence '
             'level is recorded in the evidence file of the section, under the heading ``CLOSURE\'\'.' % (date, num(len(added))))
B.append('\\end{remark}')
B.append('{\\raggedright\\Lean{(none: bookkeeping collected from the paper itself)}\\par}')
B.append('')
if added:
    B.append('{\\fontsize{6.5}{7.8}\\selectfont\\setlength{\\tabcolsep}{3pt}')
    B.append('\\begin{longtable}{@{}>{\\raggedright\\arraybackslash}p{3.4cm}>{\\raggedright\\arraybackslash}p{1.6cm}>{\\raggedright\\arraybackslash}p{7.6cm}@{}}')
    B.append('\\caption{Numbered results added after the concordance of \\cref{res:B.1}.}\\label{tab:B4-added}\\\\')
    B.append('\\toprule paper result & kind & Lean declaration(s) \\\\ \\midrule \\endfirsthead')
    B.append('\\toprule paper result & kind & Lean declaration(s) \\\\ \\midrule \\endhead')
    B.append('\\bottomrule \\endfoot')
    for k, lab, env, cell in added:
        B.append('\\cref{%s} & %s & %s \\\\' % (lab, env, cell))
    B.append('\\end{longtable}')
    B.append('}')
B.append('')
open(os.path.join(out_dir, 'P16_S13_c.tex'), 'w', encoding='utf-8').write('\n'.join(B))

print('Appendix D: remarks before %s, now %d in %d files (%d chars); pointers %d; results %d in %d files' % (old_total if have_old else '?', tot[2], tot[5], tot[3], tot[4], tot[1], tot[0]))
print('per Part now:', {ROMAN[n]: per[n][2] for n in sorted(per) if per[n][2]})
print('unlabelled remarks cited by the preceding result:', sum(1 for L in now.values() for x in L if not x[1]))
print('Appendix B.4: results added since the concordance:', len(added))
print('kinds:', kinds)
print('written to', out_dir)
