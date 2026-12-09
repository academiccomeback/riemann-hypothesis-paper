# The Lean proof of the Riemann hypothesis

An exposition in ordinary mathematics.

**[paper.pdf](paper.pdf)**: the edition of 9 December 2026, 9,408 pages, 54 MB.
GitHub does not preview a file of this size; download it from the link above, or read the same file at
<https://rh.academiccomeback.com/paper.pdf>.

## What this is

On 20 November 2026 L. Alpöge announced a proof of the Riemann hypothesis and of the generalised Riemann hypothesis
for Dirichlet L-functions. The proof exists as a formalization in the proof assistant Lean 4. This paper presents that
proof in ordinary mathematical language.

## Who wrote it

The text was prepared by machine, by AI systems of two makers, Claude (Anthropic) and Gemini (Google), working from
the Lean source. It was not written, read or endorsed by the authors of the proof. The Lean formalization is the
authority: where the paper and the Lean disagree, the Lean is right.

## What the file contains now

The edition of 9 December 2026 contains Parts 0–XIV and Appendices A–D in 9,408 pages. Earlier drafts named 2,365
arguments of the formal proof without explaining them; four closing passes wrote out or cited most of these, and
independent referees then re-opened those that had been marked as written but were not on the page. The 77 remarks
that still mark an unexplained argument are listed in Appendix D; Parts 0 to V, Part X and Appendix A have none. The
printed statements of Parts 0 to XIV have each been compared with the Lean formalization in a pass separate from the
writing. The first pages say how each Part was checked and what the document does not establish. The appendices also
include a concordance to Lean declarations and a guide to the parameters.

## Where else to find it

- The paper's page: <https://rh.academiccomeback.com>
- Candidate new ideas in the proof, each compared with the nearest published work:
  <https://rh.academiccomeback.com/new-mathematics>

## What is in this repository

| Path | What it is |
|---|---|
| `paper.pdf` | The paper, edition of 9 December 2026. |
| `paper/tex/sections/` | The LaTeX source: 301 section files (`P0_*` to `P14_*` are Parts 0 to XIV, `P15_*` is Appendix A, `P16_*` is Appendices B to D). Beside each is an `.evidence.md` file: the writer's notes on which Lean declarations were read for each result, and how far. |
| `paper/tex/*.tex` | Preamble, macros and the generated first pages. |
| `paper/tex/reviews/` | The review record, about 1,850 files: referee reports per section file, statement audits against the Lean, citation checks, the reports of the four closing passes (`closure_pass1/` to `closure_pass3/`, and `closure/` for the latest), and the result files the first pages take their counts from. |
| `paper/tex/*.py` | The scripts that assemble and check the paper: build, label index, dangling references, the generated appendices and first pages, and the bookkeeping of each pass. |
| `paper/workflows/` | The scripts that ran the writing and refereeing agents, with the instructions each agent was given, and their job lists (`args/`). |
| `paper/blueprint/results_part*.jsonl` | The list of results per Part that fixes the order of the build. |

The folder layout is the one the scripts and reports assume, so a path such as `paper/tex/sections/P3_S4_a.tex` in a
report is the path in this repository.

The reports are published as they were written, including the ones that found errors. A report describes the text as
it stood on its date; later passes changed many of the passages they discuss. The first pages of the paper and
Appendix D say what is still open.

### Building the PDF

`python paper/tex/build_full.py` builds the whole paper with [Tectonic](https://tectonic-typesetting.github.io/). The
build has not been tested from a fresh copy of this repository: it was run inside a larger working folder, and the
last step, which adds the PDF outline, needs PyMuPDF. The agent scripts in `paper/workflows/` call lookup tools over a
local index of the Lean source (`analysis/rhq.py`, `analysis/rhx.py`); those and the Lean source itself are not part
of this repository.

### What was left out or changed

- Not included: build snapshots and intermediate files, early drafts, the working log, the site's code, and the Lean
  source.
- In three files a path on the machine the work was done on showed its account name; the name is replaced by `USER`.
  Nothing else differs from the working copies.

## This edition

| | |
|---|---|
| Edition | 9 December 2026 |
| Pages | 9,408 |
| File size | 53,950,632 bytes |
| SHA-256 | `19a0b3eac38ba1bbdbdf177d890b5797bc0989d0351ea7a0282e82259f8f4a23` |
