#!/usr/bin/env python3
"""Write paper/tex/front_full.tex, the first pages of the whole paper, with the counts taken from the files.

  python -X utf8 front_full.py [--date "2 December 2026"] [--citations-checked]

Counts come from:
  the section files                                   numbered results, Ledger remarks, pointers
  reviews/closure_pass1/closure_results.json          the first closing pass (30 Nov 2026), per job
  reviews/closure_pass1/*.closure.md                  what it changed or added
  reviews/closure/closure_results.json                the second closing pass (1 and 2 Dec 2026), per file
  reviews/closure/*.closure.md, *.referee2.md         what it changed or added
  reviews/closure/audit_run1..3_results.json          audits of what the first pass changed or added
  reviews/closure/audit_runFA_results.json            labels audit:FA*: the Parts that had had no separate audit
                                                      (IV, V, VI, IX, X, XII, Appendix A.2 to A.12);
                                                      labels audit:FC*: first-pass lemmas in files of Parts VII and XIII
  reviews/closure/audit_run4_results.json             audits of what the second pass changed or added, and re-checks
  reviews/closure/repair_run4_results.json            proof repairs after those audits
  build/scratch_appx/map_A<n>.json                    the entries added to Appendix A in the merge of 2 Dec 2026
If reviews/closure_pass1/ does not exist, reviews/closure/ is taken as the only closing pass.
Run it after appendix_BD.py and before build_full.py. (The version before the second pass:
build/front_full.before_pass2_2026-12-02.py.)
"""
import io, os, re, sys, glob, json

HERE = os.path.dirname(os.path.abspath(__file__))
SEC = os.path.join(HERE, 'sections')
REV = os.path.join(HERE, 'reviews')
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
LEDGER = re.compile(r'\\begin\{remark\}\[([^\]]*[Ll]edger[^\]]*)\](.*?)\\end\{remark\}', re.S)
NOT_A_GAP = ('\\label{res:P6.S5.R08}', '\\label{res:D.1}')
LABRE = re.compile(r'(?:res|def|rem):[A-Za-z0-9_.\-]+')


def opt(name, default=None):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


def num(n):
    return '{:,}'.format(int(n)).replace(',', '{,}')


def load(p, default):
    return json.load(open(p, encoding='utf-8')) if os.path.isfile(p) else default


def tot(rows, k):
    return sum(int(r.get(k) or 0) for r in rows)


date = opt('--date', '9 December 2026')
cit = load(os.path.join(REV, 'closure', 'citations_A_results.json'), None)   # the citation check of Appendix A (2 Dec 2026), if it ran
files = results = pointers = ledger = ledger_files = 0
labels_of = {}
for p in glob.glob(os.path.join(SEC, '*.tex')):
    key = os.path.basename(p)[:-4]
    part = int(re.match(r'P(\d+)_', key).group(1))
    s = open(p, encoding='utf-8', errors='replace').read()
    labels_of[key] = set(re.findall(r'\\label\{([^}]*)\}', s))
    files += 1
    results += len([l for l in re.findall(r'\\label\{res:([^}]*)\}', s) if not l.lower().endswith('ledger')])
    pointers += len(re.findall(r'\\LeanRef\{', s))
    if part <= 15:
        n = len([m for m in LEDGER.finditer(s) if not any(x in m.group(2) for x in NOT_A_GAP)])
        ledger += n
        ledger_files += 1 if n else 0


def listed_in(folder, pattern, heading):
    """labels listed under a heading of the reports of a folder that really are labels of the file"""
    out = {}
    for p in glob.glob(os.path.join(REV, folder, pattern)):
        key = os.path.basename(p).split('.')[0]
        if key not in labels_of:
            continue
        md = open(p, encoding='utf-8', errors='replace').read()
        m = re.search(r'^##\s*' + heading + r'.*?$(.*?)(?=^##\s|\Z)', md, re.S | re.M | re.I)
        labs = {l.rstrip('.') for l in LABRE.findall(m.group(1) if m else '')}
        out[key] = {l for l in labs if l in labels_of[key] and not l.lower().endswith('ledger')}
    return out


two = os.path.isdir(os.path.join(REV, 'closure_pass1'))
clo1 = load(os.path.join(REV, 'closure_pass1' if two else 'closure', 'closure_results.json'), [])
clo2 = load(os.path.join(REV, 'closure', 'closure_results.json'), []) if two else []
listed1 = listed_in('closure_pass1' if two else 'closure', '*.closure.md', 'CHANGED OR ADDED RESULTS')
changed1 = sum(len(v) for v in listed1.values())
keys2 = {k for r in clo2 for k in (r.get('keys') or [])}
# the reports of the second pass: reviews/closure_pass2/ once a third pass has overwritten reviews/closure/
P2DIR = 'closure_pass2' if os.path.isdir(os.path.join(REV, 'closure_pass2')) else 'closure'
listed2 = {k: v for k, v in listed_in(P2DIR, '*.closure.md', 'CHANGED OR ADDED RESULTS').items() if k in keys2} if two else {}
for k, v in (listed_in(P2DIR, '*.referee2.md', 'CHANGED BY THE REFEREE').items() if two else []):
    listed2.setdefault(k, set()).update(v)
changed2 = sum(len(v) for v in listed2.values())
res = lambda rows: tot(rows, 'written_elsewhere') + tot(rows, 'classical') + tot(rows, 'routine') + tot(rows, 'real_argument_written')

aud1 = []
for n in (1, 2, 3):
    aud1 += load(os.path.join(REV, 'closure', 'audit_run%d_results.json' % n), [])
runFA = load(os.path.join(REV, 'closure', 'audit_runFA_results.json'), [])
audFA = [r for r in runFA if str(r.get('label', '')).startswith('audit:FA')]
audFC = [r for r in runFA if str(r.get('label', '')).startswith('audit:FC')]
aud4 = load(os.path.join(REV, 'closure', 'audit_run4_results.json'), [])
aud5 = load(os.path.join(REV, 'closure', 'audit_run5_results.json'), [])   # the last batch: re-checks of what was left NOT CHECKED, and the editors' changes
UNCHECKED_LEFT = 3                # res:A.8.1, res:A.12.5, res:A.12.8: NOT CHECKED on 2 Dec and not in the last batch (their files were in the citation check)
rep4 = load(os.path.join(REV, 'closure', 'repair_run4_results.json'), [])
repaired4 = sum(len(r.get('repaired') or []) for r in rep4)
appx = 0
for p in glob.glob(os.path.join(HERE, 'build', 'scratch_appx', 'map_A*.json')):
    appx += len(load(p, {}).get('entries', []))

# ---- 5 to 7 December 2026: the third closing pass and the stages B to E that went with it (one system; its own referee)
CL = os.path.join(REV, 'closure')
clo3 = load(os.path.join(CL, 'closure_pass3_results.json'), [])
stB = load(os.path.join(CL, 'stageB_review2_results.json'), [])
stC = load(os.path.join(CL, 'stageC_needs_writer_results.json'), [])
stD = load(os.path.join(CL, 'stageD_appendixA_results.json'), [])
stE = (load(os.path.join(CL, 'stageE_citations_results.json'), {}) or {}).get('jobs', [])
nlist = lambda rows, k: sum(len(r.get(k) or []) for r in rows)
# ---- 9 December 2026: the independent check of that work and the fourth closing pass (results of the workflow runs,
#      saved with wf_results.py --json; one object per agent, with its label)
W1 = load(os.path.join(CL, 'referee_w1_results.json'), [])           # referees and audits of files the fourth pass did not touch
d9 = list(W1)
for fn in ('closure_pass4_run1_results.json', 'stage2_now_results.json', 'stage2_loop_results.json', 'stage2_last_results.json', 'stage2_x_results.json', 'proofs_recheck_results.json'):
    d9 += load(os.path.join(CL, fn), [])
lab = lambda r: str(r.get('label', ''))
clo4 = [r for r in d9 if lab(r).startswith('close4:')]
ref9 = [r for r in d9 if lab(r).startswith('referee4')]
aud9 = [r for r in d9 if lab(r).startswith('audit:N4')]
ref9w1 = [r for r in W1 if lab(r).startswith('referee4')]                  # what the third pass wrote, and nothing else
files4 = {lab(r).split(':')[1] for r in clo4}
files9 = {lab(r).split(':')[1] for r in ref9}
corrected = lambda rows: tot(rows, 'deviations') + tot(rows, 'wrong')
LEDGER_AT_START_OF_PASS4 = 59
stageF = os.path.isfile(os.path.join(REV, 'P16_S13_a.review2.md')) and os.path.isfile(os.path.join(REV, 'P16_S13_b.review2.md'))

T = []
T.append('% Front matter of the whole paper. GENERATED by paper/tex/front_full.py; rerun it, do not edit by hand.')
T.append('\\thispagestyle{empty}')
T.append('\\begin{center}')
T.append('{\\Large\\bfseries The Lean proof of the Riemann hypothesis}\\\\[4pt]')
T.append('{\\large\\bfseries an exposition in ordinary mathematics}\\\\[14pt]')
T.append('{\\large Parts 0 to XIV and Appendices A to D}\\\\[10pt]')
T.append('{\\small Edition of %s}' % date)
T.append('\\end{center}')
T.append('')
T.append('\\bigskip')
T.append('\\noindent\\textbf{What this document is.}')
T.append('On 20 November 2026 L.~Alp\\"oge announced a proof of the Riemann hypothesis and of the generalised Riemann hypothesis for '
         'Dirichlet $L$-functions. The proof exists as a formalization in the proof assistant Lean~4. This document is an '
         'exposition of that proof in ordinary mathematical language: every numbered statement in it reproduces a statement of '
         'the formalization, and the proofs follow the formal proofs. What is publicly known about the verification of the '
         'formalization is reported, with sources, in part~(a) of \\cref{res:P0.S1.R12}.')
T.append('')
T.append('\\medskip')
T.append('\\noindent\\textbf{Who wrote it.}')
T.append('This text was prepared by machine, by AI systems of two makers, Claude (Anthropic) and Gemini (Google), working from '
         'the Lean source: some Parts were drafted and reviewed by models of the one, some by models of the other; the first '
         'closing pass described below was made with Claude, the second with models of both, the third with Gemini and the '
         'fourth with Claude; and the separate audits of the '
         'statements were made by independent runs, in large part by a model of the other maker than the one that had written '
         'the text. It was not '
         'written, read or endorsed by the authors of the proof, and no mathematician has refereed it. The Lean formalization is '
         'the authority: where this text and the Lean disagree, the Lean is right, and the error is in this text. Other accounts '
         'of the proof exist or are in preparation; this one makes no claim to be the first.')
T.append('')
T.append('\\medskip')
T.append('\\noindent\\textbf{What it contains.}')
T.append('Part~0 states the Main Theorem, its corollary and the six theorems A, B, C, D, V and G on which the proof is organised, '
         'derives the Main Theorem from them, and fixes the notation. Parts~I to~XIV prove those theorems. Appendix~A states the '
         'classical results that are used, in the form in which they are used; Appendix~B relates every numbered result to the '
         'declarations of the formalization; Appendix~C lists the parameters and constants; Appendix~D lists the places where an '
         'argument is named and not explained. In all there are %s numbered results in %s section files. Each Part is numbered '
         'on its own (sections 0.1, I.3, XIV.7, A.6), and a result carries the number of its section.' % (num(results), num(files)))
T.append('')
T.append('\\medskip')
T.append('\\noindent\\textbf{How a proof is written here.}')
T.append('A step of a proof is one of three things. A real argument is written out, or sketched with its key steps. A classical '
         'result is cited. A routine verification (bookkeeping, the unfolding of a definition, a direct computation) gets one '
         'sentence and a pointer to the declaration of the formalization that proves it; the document contains %s such pointers. '
         'The text does not try to reproduce the formalization line by line.' % num(pointers))
T.append('')
T.append('\\medskip')
T.append('\\noindent\\textbf{How it was checked.}')
T.append('The checking was done by AI models and is of different depth in different Parts.')
T.append('\\begin{itemize}\\setlength{\\itemsep}{1pt}')
T.append('\\item \\emph{Part~0, Part~I and the entries A.1.1 to A.1.7 of Appendix~A.} Every statement was compared with the Lean '
         'declaration it reproduces in '
         'a pass separate from the writing, and compared again after every later change; the proofs were checked against the '
         'formal proofs; the citations of the literature were checked against public sources.')
T.append('\\item \\emph{Parts~II, III, VII, VIII, XI, XIII and XIV.} Each section was written by one model run and refereed '
         'against the Lean by an independent run, which repaired what it found; then, in a separate pass, another model '
         'compared every printed statement with the Lean and corrected it. Proofs in these Parts were refereed once at that '
         'stage.')
s = ('\\item \\emph{Parts~IV, V, VI, IX, X and XII and Appendices~A.2 to~A.12 (the entries present before 2 December 2026).} Each '
     'section was written by one model and reviewed against the Lean, statements and proofs, by a second run or a second '
     'model, which repaired what it found.')
if audFA:
    s += (' On 1 and 2 December 2026 the printed statements of these Parts were then compared with the Lean in a separate pass, '
          'by a model of the other maker than the writer: %s statements, of which %s were corrected (%s had been wrong; the '
          'others differed from the Lean in a hypothesis, a range, a quantifier or a letter)%s.'
          % (num(tot(audFA, 'results_audited')), num(tot(audFA, 'statements_corrected')), num(tot(audFA, 'wrong')),
             ('; %s could not be checked in full' % num(tot(audFA, 'not_checked'))) if tot(audFA, 'not_checked') and not aud5 else ''))
else:
    s += ' There was no separate audit of the statements after that review.'
T.append(s)
T.append('\\item \\emph{Appendices~B and~C.} Written by one model and reviewed against the files by another.'
         + (' The tables of Appendix~B were made again from the text of this edition and reviewed again.' if stageF else
            ' The tables of Appendix~B were made again on 7~December 2026; they have not been reviewed since, and do not '
            'count the results added after that day.'))
if clo1:
    s = ('\\item \\emph{The first closing pass, of 30 November 2026.} The first drafts left %s remarks titled ``Ledger\'\', each '
         'naming arguments of the formal proof that the text did not explain. A closing pass took their %s items one by one '
         'and resolved %s of them (Appendix~D says how); in doing so it changed or added %s numbered results, definitions and '
         'remarks.' % (num(tot(clo1, 'ledger_remarks_before')), num(tot(clo1, 'items')), num(res(clo1)), num(changed1)))
    a = aud1 + audFC
    if a:
        s += (' Of these, %s were then compared with the Lean in batches of their own, by independent runs, which corrected %s '
              'of them (%s had been wrong); the others lie in Part~VI and were covered by the audit of that Part.'
              % (num(tot(a, 'results_audited')), num(tot(a, 'statements_corrected')), num(tot(a, 'wrong'))))
    T.append(s)
if clo2:
    s = ('\\item \\emph{The second closing pass, of 1 and 2 December 2026.} It went through the %s section files that still '
         'carried a Ledger remark, file by file: %s items, of which %s were resolved, most of them real arguments now written '
         'out as numbered lemmas. It changed or added %s numbered results, definitions and remarks. The work on each file was then '
         'read against the Lean by a referee or by a statement auditor.' % (num(len(keys2)), num(tot(clo2, 'items')), num(res(clo2)), num(changed2)))
    if aud4:
        s += (' In a separate pass independent runs then compared %s statements with the Lean (what this pass had changed or '
              'added in Parts~VI, VII, VIII, XI, XIII and XIV, and the statements that an earlier audit had corrected in '
              'Parts~VI, VII and XIII) and corrected %s of them (%s had been wrong)%s.'
              % (num(tot(aud4, 'results_audited')), num(tot(aud4, 'statements_corrected')), num(tot(aud4, 'wrong')),
                 ('; %s could not be checked in full and are marked so in the audit reports' % num(tot(aud4, 'not_checked'))) if tot(aud4, 'not_checked') and not aud5 else ''))
    if aud5:
        s += (' A last batch then took up the statements that the audits of these two days had left unchecked, together '
              'with the statements that the editorial pass had changed: %s statements, of which %s were corrected (%s had '
              'been wrong); %s.'
              % (num(tot(aud5, 'results_audited')), num(tot(aud5, 'statements_corrected')), num(tot(aud5, 'wrong')),
                 ('the %s that it left unchecked were checked on 7~December' if stD else '%s remain unchecked') % num(tot(aud5, 'not_checked') + UNCHECKED_LEFT)))
    if rep4:
        s += (' Where a correction of these audits left a printed proof incomplete, a further run completed the proof (%s '
              'proofs) or left a Ledger remark that says what is missing.' % num(repaired4))
    T.append(s)
if clo3:
    s = ('\\item \\emph{The third closing pass, of 5 to 7 December 2026.} It went through the %s section files that still '
         'carried a Ledger remark (%s remarks). Each file was edited by one model run and then refereed against the Lean by '
         'a second run of the same system, which unfolded the Lean before it read the editor\'s text. The pass wrote %s real '
         'arguments as numbered lemmas and changed or added %s numbered results, definitions and remarks; its referee '
         'compared %s of these statements with the Lean and corrected %s of them (%s had been wrong), and repaired or '
         're-opened the proofs in which it found a fault at an essential step (%s) or a gap (%s). It left %s Ledger remarks.'
         % (num(len(clo3)), num(tot(clo3, 'ledger_remarks_before')), num(tot(clo3, 'real_argument_written')), num(nlist(clo3, 'changed_or_added')),
            num(tot(clo3, 'referee_results_audited')), num(tot(clo3, 'referee_deviations') + tot(clo3, 'referee_wrong')), num(tot(clo3, 'referee_wrong')),
            num(tot(clo3, 'referee_blockers')), num(tot(clo3, 'referee_majors')), num(tot(clo3, 'ledger_remarks_after'))))
    if stB:
        s += (' In the same days the proofs of Parts~II, III, V and~X were read a second time against the formal proofs, by '
              'a model that had neither written nor refereed them: %s results, %s proofs repaired (%s faults '
              'at an essential step, %s gaps), %s pointers to the formalization corrected%s.'
              % (num(tot(stB, 'results_reviewed')), num(tot(stB, 'proofs_repaired')), num(tot(stB, 'blockers')), num(tot(stB, 'majors')), num(tot(stB, 'leanrefs_fixed')),
                 ('; where a printed proof turned out to be an outline, a Ledger remark was put (%s remarks)' % num(tot(stB, 'ledger_after'))) if tot(stB, 'ledger_after') else ''))
    if stC:
        s += (' Definitions that earlier editors had asked for (mostly structures of the formalization to be listed field '
              'by field) were written in %s files of Parts~VI, XI, XIII and~XIV (%s statements changed or added).'
              % (num(len(stC)), num(nlist(stC, 'statements_changed_or_added'))))
    if stD:
        s += (' The entries of Appendix~A added on 2~December were compared with the Lean and with the literature in the '
              'form used: %s entries checked, %s revised, %s added.'
              % (num(tot(stD, 'entries_checked')), num(tot(stD, 'entries_revised')), num(tot(stD, 'entries_added'))))
    if stE:
        s += (' The citations of the literature, in Appendix~A a second time and in Parts~II to~XIV for the first time, were '
              'compared with public sources: of %s citations, %s were confirmed together with the item cited, for %s only '
              'the work was confirmed, %s were wrong and were corrected, and %s %s not found.'
              % (num(tot(stE, 'total_rows')), num(tot(stE, 'verified')), num(tot(stE, 'partly')), num(tot(stE, 'wrong')),
                 num(tot(stE, 'not_found')), 'was' if tot(stE, 'not_found') == 1 else 'were'))
    T.append(s)
if ref9:
    s = ('\\item \\emph{The independent check of 9 December 2026.} The work of 5 to 7~December had been checked only by the '
         'system that made it. On 9~December independent referees, model runs of the other maker, went through the %s '
         'section files in which that work, and then the fourth closing pass (next item), had written new lemmas. Each unfolded the Lean before '
         'reading the printed statement, and read each proof against the formal proof with one question for every step: '
         'is it proved on the page, a numbered result, an entry of Appendix~A, or a routine verification with a pointer? '
         'They compared %s statements with the Lean and corrected %s of them (%s had been wrong; %s could not be checked '
         'in full), read %s proofs (%s were sound as printed; %s were outlines presented as proofs), repaired %s proofs in '
         'place, and put a Ledger remark where an argument that had been marked as written was not on the page (%s remarks).'
         % (num(len(files9)), num(tot(ref9, 'results_audited')), num(corrected(ref9)), num(tot(ref9, 'wrong')), num(tot(ref9, 'not_checked')),
            num(tot(ref9, 'proofs_reviewed')), num(tot(ref9, 'proofs_sound')), num(tot(ref9, 'outlines_found')), num(tot(ref9, 'proofs_repaired')),
            num(tot(ref9, 'ledger_restored'))))
    if clo4:
        s += (' These figures include the lemmas of the fourth closing pass.')
    if aud9:
        s += (' The statements that the work of 5 to 7~December had changed elsewhere (Parts~II, III, V and~X, Appendix~A and '
              'a few other files) were compared with the Lean in batches: %s statements, %s corrected (%s had been wrong); '
              '%s changed proofs were read, %s repaired.'
              % (num(tot(aud9, 'results_audited')), num(corrected(aud9)), num(tot(aud9, 'wrong')), num(tot(aud9, 'proofs_checked')), num(tot(aud9, 'proofs_repaired'))))
    T.append(s)
if clo4:
    T.append('\\item \\emph{The fourth closing pass, of 9 December 2026.} What the remaining Ledger remarks name are finite '
             'developments of the formalization, each with a named entry point. This pass took the %s Ledger remarks that '
             'stood at its start, and some of those that the referees put during the day: in %s runs on %s section files it '
             'wrote out %s of these developments as numbered lemmas, and changed or added %s numbered '
             'results, definitions and remarks. Each file was then read by a referee as described in the item before, for '
             'this pass a separate run of the same maker; the lemmas of this pass were refereed once. More remarks stand '
             'at the end of the day than at its start, because the referees re-opened more than this pass closed.'
             % (num(LEDGER_AT_START_OF_PASS4), num(len(clo4)), num(len(files4)), num(tot(clo4, 'entry_points_written')), num(nlist(clo4, 'changed_or_added'))))
if appx:
    T.append('\\item \\emph{Appendix~A, the entries added on 2 December 2026.} The closing editors proposed classical results for '
             'Appendix~A. %s entries were written from their proposals and placed at the end of the sections of Appendix~A, '
             'so that the earlier numbers did not move, and are cited where they are used. Each was written by one model run, '
             'which compared it with one place of use%s.'
             % (num(appx), ('. The references of these entries and of the older entries of A.2 to~A.12 were then compared '
                             'with public sources, as far as these could be opened: of %s citations, %s were confirmed together '
                             'with the item cited, for %s only the work was confirmed, %s were wrong and were corrected or marked, '
                             'and %s were not found. %s'
                             % (num(cit['citations']), num(cit['verified']), num(cit['partly']), num(cit['wrong']), num(cit['not_found']),
                                ('The statements of the new entries were compared with the Lean and with the literature on '
                                 '7~December (third closing pass, above), and those that this changed were compared with the Lean '
                                 'again on 9~December') if stD else
                                'The statements of the new entries have not been checked in a separate pass')) if cit else
                '; neither their statements nor their references have been checked in a separate pass'))
T.append('\\end{itemize}')
T.append('The formalization itself was not compiled or checked in the preparation of this text. Compiling this document checks '
         'its typesetting and its cross-references, nothing else.')
T.append('')
T.append('\\medskip')
T.append('\\noindent\\textbf{What it does not establish.}')
T.append('\\begin{itemize}\\setlength{\\itemsep}{1pt}')
T.append('\\item %s Ledger remarks remain, in %s section files. Each marks a place where a real argument of the formal proof is '
         'used and not explained, or where a printed proof does not cover the whole of a statement that an audit corrected, '
         'with its entry points in the formalization. Appendix~D (\\cref{res:D.1}) lists all of them. '
         'A result whose proof passes through such a remark is proved in this text only up to that remark.' % (num(ledger), num(ledger_files)))
T.append('\\item Outside Part~0 and Part~I the proofs were refereed once, by a model%s. The statements are the best-checked '
         'layer of the document; the proofs are less so. A reader who needs certainty about a step should read the declaration '
         'named on the \\textsc{Lean} line of the result.'
         % ((', with these exceptions: the proofs of Parts~II, III, V and~X were read a second time (5 to 7~December), and the '
             'lemmas written in the third closing pass were refereed twice, the second time by a model of the other maker. '
             'The lemmas written in the fourth closing pass were refereed once' if ref9 else '')))
if ref9w1:
    A9, C9 = tot(ref9w1, 'results_audited'), corrected(ref9w1)
    P9, O9 = tot(ref9w1, 'proofs_reviewed'), tot(ref9w1, 'outlines_found')
    T.append('\\item What a referee of the same system passes is not thereby right. In the files that only the third closing '
             'pass had touched, the independent referees of 9~December corrected %s of %s statements, about one in %d, after '
             'that pass\'s own referee had passed them, and found %s of %s proofs to be outlines. The fourth closing pass and '
             'the referees of 9~December are model runs too; faults of the same kinds should be expected in what they wrote.'
             % (num(C9), num(A9), max(1, round(A9 / max(1, C9))), num(O9), num(P9)))
allaud = audFA + aud4
if allaud:
    A, C = tot(allaud, 'results_audited'), tot(allaud, 'statements_corrected')
    T.append('\\item An audit corrects what it finds; it does not certify what it passes. In the statement audits of 1 and '
             '2~December %s of %s statements needed a correction, about one in %d, after the text had already been reviewed '
             'once. Some faults of the same kinds should be expected among the statements that those audits passed, and among '
             'the statements of the other Parts, which were audited once.' % (num(C), num(A), max(1, round(A / max(1, C)))))
T.append('\\item Outside Part~0, Part~I and the entries A.1.1 to A.1.7 the citations of the literature were written from '
         'memory. %s a theorem number may be off. The statements of the library Mathlib were not '
         'compared at the version to which the formalization is pinned.'
         % (('They were compared with public sources, in Appendix~A twice and in Parts~II to~XIV once; for many of them only '
             'the work could be confirmed and the numbered item cited was not seen in a source;') if (cit and stE) else
            'In Appendix~A they were compared with public sources once, and for most of them the numbered item cited was '
            'not seen in a source; in Parts~II to~XIV they have not been compared with the sources;' if cit else
            'They have not been compared with the sources;'))
if stageF:
    # reviews/P16_S13_a.review2.md, section 3 (9 Dec 2026): names on \Lean lines that the declaration index does not have as written
    T.append('\\item When the concordance of Appendix~B was made again for this edition, 17 declaration names on the '
             '\\textsc{Lean} lines of 13 results were found that the index of the formalization does not contain as written '
             '(some are mistakes in those lines, some differ only in a character); they have not been corrected in this '
             'edition. The evidence codes of that table are read off the reports of the passes by a script and are a guide, '
             'not a record.')
T.append('\\item Part~(d) of \\cref{res:P0.S1.R12} lists what Part~0 itself states without having established it.')
T.append('\\end{itemize}')
T.append('')
T.append('\\medskip')
T.append('\\noindent The current edition of this document is kept at \\nolinkurl{https://rh.academiccomeback.com/paper.pdf}.')
T.append('\\clearpage')
T.append('')
out = os.path.join(HERE, 'front_full.tex')
open(out, 'w', encoding='utf-8').write('\n'.join(T))
print('written', out)
print('files', files, 'results', results, 'pointers', pointers, 'ledger', ledger, 'in', ledger_files, 'files')
print('pass 1: jobs', len(clo1), 'remarks before', tot(clo1, 'ledger_remarks_before'), 'items', tot(clo1, 'items'), 'resolved', res(clo1), 'changed or added', changed1,
      '| audited in own batches', tot(aud1 + audFC, 'results_audited'), 'corrected', tot(aud1 + audFC, 'statements_corrected'), 'wrong', tot(aud1 + audFC, 'wrong'))
print('pass 2: files', len(keys2), 'items', tot(clo2, 'items'), 'resolved', res(clo2), 'changed or added', changed2)
print('audit FA: batches', len(audFA), 'audited', tot(audFA, 'results_audited'), 'corrected', tot(audFA, 'statements_corrected'), 'wrong', tot(audFA, 'wrong'), 'not checked', tot(audFA, 'not_checked'))
print('audit run 4: batches', len(aud4), 'audited', tot(aud4, 'results_audited'), 'corrected', tot(aud4, 'statements_corrected'), 'wrong', tot(aud4, 'wrong'), 'not checked', tot(aud4, 'not_checked'),
      '| repairs: jobs', len(rep4), 'proofs completed', repaired4, '| Appendix A entries added', appx)
