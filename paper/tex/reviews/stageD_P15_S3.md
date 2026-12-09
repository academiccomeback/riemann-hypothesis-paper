# Stage D Audit Report: Appendix A.3 (`P15_S3.tex`)

Date: 2026-12-07
Target file: `E:/Riemann Hypothesis/paper/tex/sections/P15_S3.tex`
Evidence file: `E:/Riemann Hypothesis/paper/tex/sections/P15_S3.evidence.md`
Build: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P15_S3.tex" --name P15_S3_stD` — `OK`, 14 pages, `0` undefined control sequences, `0` multiply defined labels, `0` `Missing character:` lines, `0` overfull boxes `> 10pt` (`max 3pt`), `0` non-ASCII characters, `38` expected external undefined references.

## SUMMARY

- **Entries audited (Task (i)):** 9 (`res:A.3.8` through `res:A.3.16`, all entries added on 2 Dec 2026 per `map_A3.json`).
- **Verdicts:** 6 `EXACT`, 3 `REVISED` (`res:A.3.8`, `res:A.3.12`, `res:A.3.16`), 0 added, 0 not checked.
- **Label/metadata integrity:** All 16 existing labels `res:A.3.1`--`res:A.3.16`, all `\Origin` tags, and all `\Lean` lines preserved unchanged.
- **Proposals & citation-review items (Tasks (ii)--(iv)):** 0 `not_written`, 0 Pass 3 requests, 0 `P6_S9_b` items; item 5 of `citations_A3_A7_A8.md` (three requests from `P14_S2_e` Pass 2) verified already merged into Appendix A.4 (`res:A.4.14`, `res:A.4.25`, `res:A.4.43`) and cited in `P14_S2_e.tex`.
- **Extra unchecked statements (Task (v)):** none.

## TASK (i): 2-DEC ENTRIES AUDIT

All 15 Lean declarations in `\Lean{...}` across `res:A.3.8`--`res:A.3.16` (plus supporting `Prop` definitions `GaussPoissonBound.Statement`, `PI.TransferenceMinima`, `PI.succMin`, `PI.dualZ`, `PI.TermsAtPtFiniteW.ShortFin`, `Formalism.FourierDecayAlt.S6.DualSubset`, `S6.NormIdl`, `Formalism.UG.HasSignature`, `Formalism.IncomingBounds.LemmaFa`, `Formalism.L2.SG.Pf.NcVal.CondAll`) were verified via `rhq.py sig`/`src`, and every citing passage across all `sections/*.tex` files was inspected read-only.

| Label | Verdict | Citing check & notes |
|---|---|---|
| `res:A.3.8` | `REVISED` | Callers: `res:P13.S2.R10.L6` (`P13_S2_a.tex:401`), `res:P13.S4.R23.L6`~(b) (`P13_S4_b.tex:811`), `res:P3.S1.R19`~(c) (`P3_S1_b.tex:325`), `res:P8.S5.R24.L1` (`P8_S5_b.tex:128`), and proof of `res:A.3.11` (`P15_S3.tex:156`). Previously restricted to $N\ge1$, leaving an $N=0$ gap for `P13_S4_b.tex:811` (where $V_\R=(\mathbb K\otimes_\Q\R)^n$ is not explicitly bounded below by $1$) and `res:A.3.11` ($s=\rk(\Lambda\cap P)$ may be $0$), while `GlobalTheory.ThetaSupPair.covolume_eq_one` holds without $N\ge1$. Revised to $N\ge0$ with the $N=0$ convention ($\vol(\{0\})=1$, empty determinants $1$) in (b) and explicit $\covol(\Gamma)>0$ in the proof of (c). |
| `res:A.3.9` | `EXACT` | Caller: `res:P9.S6.R09.L6`~(ii) (`P9_S6_c.tex:262`, where $\mathsf g\ge1$). Signs, determinant factor $\abs{\det B}^{-1}$, dual lattice $B^{-\mathsf T}\Z^N$, Fourier phase $e^{2\pi\mathrm i\,\mu\cdot y}=e^{2\pi\mathrm i\,\ell'\cdot w}$, and absolute convergence all verified; matches `GroundTheory.Heights₂.Heights.GaussPoissonBound.Statement` and `.proof`. |
| `res:A.3.10` | `EXACT` | Callers: `res:P6.S10.R13`~(b) (`P6_S10_a.tex:587`), `res:P13.S2.R10.L10` (`P13_S2_a.tex:768`), `res:P13.S4.R15.L18` (`P13_S4_a.tex:528`), `res:P13.S4.R23.L31`~(a) (`P13_S4_b.tex:283`), `res:P13.S4.R23.L33`~(a) (`P13_S4_b.tex:418`), `res:P13.S4.R02.L6`~(2b) (`P13_S4_c.tex:533`). Constant $N$ for all $1\le i\le N$, attainment via `res:A.3.1`~(a), and $i=1,N$ consequences verified against Banaszczyk (1993, Thm.~2.1) and `PI.TransferenceMinima` / `transference_successive_minima` (`PI.succMin`, `PI.dualZ`). |
| `res:A.3.11` | `EXACT` | Callers: `res:P8.S5.R03.L9` Step~4 (`P8_S5_a.tex:210`) and `res:P8.S5.R03.L16` Step~1 (`P8_S5_a.tex:399`). Statement, CM total-positivity remark, and rational-kernel PSD argument ($c^{\mathsf T}Gc>0$ on $\Q^s\setminus\{0\}\implies G\succeq0$ over $\R\implies\{x:x^{\mathsf T}Gx=0\}=\ker_\R G=\ker_\Q G\otimes_\Q\R=0$) verified completely sound; matches `PI.TermsAtPtFiniteW.ShortFin` / `shortFin_holds`. |
| `res:A.3.12` | `REVISED` | Callers: `res:P8.S5.R07.L3`~(i) (`P8_S5_d.tex:116`), `res:P8.S5.R07.L4` Step~1 (`P8_S5_d.tex:135`), `P13_S2_a.tex:764`, and `P8_S5_b.tex:128, 480, 718` (`res:P8.S5.R24.L1`, `L13`, `L16`). Global statements (a)--(c) and proofs are exact, matching `dual_lattice_subset`, `scaledIdealNorm`, `sqrt_absNorm_le_prod`. However, `P8_S5_b.tex:480, 718` cite `res:A.3.12` for the local inverse-different conductor $\mathfrak d_v^{-1}$ at finite places $v\mid p$ (Lean `Formalism.L2.SG.Pf.conductor_inverse_different`). Added the local complementary-module identity $\{y\in E_v:\operatorname{Tr}_{E_v/\Q_p}(y\cO_{E,v})\subseteq\Z_p\}=\mathfrak d_v^{-1}:=\mathfrak d^{-1}\cO_{E,v}$ to (a) with its tensor-product proof. |
| `res:A.3.13` | `EXACT` | Callers: `res:P8.S5.R03.L8` (`P8_S5_a.tex:107`), `res:P8.S5.R03.L9` Step~4 (`P8_S5_a.tex:210`), `res:P8.S5.R03.L16` Step~1 (`P8_S5_a.tex:399`). Congruence $P^*GP$ holds under either sesquilinearity convention (taking $\bar P$ if linear in the first slot); parts (a)--(c) and proofs are completely sound (including $\dim W=0$ and $U=W$); matches `PI.CntNotPosW.card_le_of_negFamily` and `Formalism.UG.HasSignature`. |
| `res:A.3.14` | `EXACT` | Caller: `res:P13.S2.R10.L3` (`P13_S2_a.tex:301`, which handles $\mathsf a=0$ separately and applies SVD with $1\le N_1=\mathsf a\le N_2=\mathsf b$). Identities $AA^*=UD^2U^*$ and $\sum s_i^2=\operatorname{tr}(AA^*)=\sum\abs{A_{\alpha\beta}}^2$ verified; Horn--Johnson 2nd ed.\ \S2.6 verified; matches `GlobalTheory.JetBlock.exists_sing`. |
| `res:A.3.15` | `EXACT` | Caller: `res:P13.S2.R10.L4` Step~2 (`P13_S2_a.tex:350`). Parts (a) and (b), empty-set cases ($I=\varnothing$, $\Upsilon=\varnothing$), and telescoping proof verified completely sound; Horn--Johnson 2nd ed.\ \S7.5 verified; matches `GlobalTheory.LvT.PtNorm.psd_prod`. |
| `res:A.3.16` | `REVISED` | Callers: `res:P7.S4.R09.L1`~(a) (`P7_S4_b.tex:119`) and `res:P7.S4.R11.L7` (`P7_S4_b.tex:1203`). Weak duality, strong duality, and Farkas-lemma boundedness implication (c) are mathematically exact, but the hypothesis $s_1,s_2\ge1$ silently excluded $\mathsf n=1$ in `P7_S4_b.tex:1203` (which invokes `res:A.3.16` for every $\mathsf n\ge1$, matching `UpperTheory.exists_maxFlow_attained_and_isOptDual`, where $O_1=\varnothing$ gives $s_2=0$). Extended to $s_1,s_2\ge0$ (with $\R^0=\{0\}$ and empty sums $0$) and verified the degenerate cases $s_2=0$ and $s_1=0$ in the proof. |

## TASK (ii)-(iv): PROPOSALS & STATEMENTS TO REVIEW

- **`not_written` in `map_A3.json`:** none (0 items).
- **Pass 3 `## APPENDIX A REQUESTS` routed to A.3:** none (0 items).
- **`P6_S9_b` Pass 2 proposals routed to A.3:** none (0 items).
- **`citations_A3_A7_A8.md` `## STATEMENTS TO REVIEW` relevant to A.3:**
  - **Item 5 (`P15_S3`, from `P14_S2_e` Pass 2 — three Appendix A entries proposed under `APPENDIX A REQUESTS`):** Inspected `reviews/closure_pass2/P14_S2_e.closure.md` (lines 28--34): the three proposals were (1) structure of tame inertia (proposed for A.4), (2) Steinitz's theorem on embeddings into $\C$ (proposed for A.1 or A.4), and (3) Zariski density of rational points of a unitary group (proposed for A.3 or A.5). Inspected `reviews/closure/P14_S2_e.closure.md` (Pass 3, line 29), `sections/P15_S4.tex` (lines 161, 277, 455), and `sections/P14_S2_e.tex` (lines 97, 123, 216, 319): all three were already merged on 2 Dec 2026 into Appendix A.4 (`res:A.4.25`~(a)--(b), `res:A.4.14`~(c)--(d), and `res:A.4.43`~(b)) and are already cited in `P14_S2_e.tex`. None belongs in Appendix A.3. Closed with no addition to `P15_S3.tex`.
  - Items 1--4 and 6 of `citations_A3_A7_A8.md` concern `P15_S7`, `P15_S8`, and `P15_S12` only (outside A.3).

## TASK (v): EXTRA UNCHECKED STATEMENTS

None routed to `P15_S3`.

## CHANGED OR ADDED RESULTS

res:A.3.8
res:A.3.12
res:A.3.16
