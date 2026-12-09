# Statement audit, batch P8_c

Files audited:
- `E:/Riemann Hypothesis/paper/tex/sections/P8_S4_a.tex` (`14` numbered results: `P8.S4.R12.D1`, `D2`, `L1`, `L2`, `D3`, `L3`–`L10`, `P8.S4.R12`; excludes `rem:P8.S4.R12.Nconv` and unlabelled remarks).
- `E:/Riemann Hypothesis/paper/tex/sections/P8_S4_b.tex` (`13` numbered results: `P8.S4.R16.D1`–`D3`, `L1`, `L2`, `D4`, `L3`, `D6`, `D5`, `L4`–`L6`, `P8.S4.R16`; excludes unlabelled remarks and `res:P8.S4.R16.ledger`).

Total: **27** numbered results (`14` in `P8_S4_a.tex`, `13` in `P8_S4_b.tex`).

Source of truth: `E:/Riemann Hypothesis/lean-archive/lean/src` (read-only), checked directly in the Lean source files (`StatementM.lean`, `StatementQ.lean`, `StatementMA.lean`, `StatementLE.lean`, `StatementFr.lean`, `StatementWd.lean`, `StatementR.lean`, `StatementW.lean`, `StatementI.lean`, `StatementE.lean`, `LetterProductDoubleDegreeCount.lean`, `StatementT.lean`) and via `analysis/rhq.py`.

Totals:
- **EXACT**: `23` (`13` in `P8_S4_a.tex`, `10` in `P8_S4_b.tex`).
- **DEVIATION**: `4` (`P8.S4.R12.D3`, `P8.S4.R16.D1`, `P8.S4.R16.D6`, `P8.S4.R16.D5`).
- **WRONG**: `0`.
- **Statements corrected**: `4` `DEVIATION` statements minimally fixed for Lean faithfulness and intra-statement symbol disambiguation (`P8.S4.R12.D3`, `P8.S4.R16.D1`, `P8.S4.R16.D6`, `P8.S4.R16.D5`), plus notation-only C.1 fixed-letter repairs (`a, b, f, j_0, m, n, q, u`) applied across `6` statements judged mathematically `EXACT` (`P8.S4.R16.D2`, `D4`, `L3`, `L4`, `L6`, `P8.S4.R16`) and matching unlabelled preambles, remarks, and proofs in `P8_S4_b.tex`.
- **Proofs needing repair (`needs_proof_repair`)**: `none` (`[]`; all printed proofs remain complete for their edited statements).

Recompilation after final edits (`python -X utf8 "E:/Riemann Hypothesis/paper/tex/build_section.py" "<file>" --name <key>_audit`):
- `P8_S4_a_audit` (`P8_S4_a.tex`): `OK`, `20` pages, `0` undefined control sequences, `0` multiply defined labels, `2` expected cross-file undefined references (`res:P8.S4.R07`, `res:P8.S4.R16`), `15` pre-existing overfull boxes > 10pt (`max 115pt`, all single long Lean identifiers; `0` on edited lines).
- `P8_S4_b_audit` (`P8_S4_b.tex`): `OK`, `19` pages, `0` undefined control sequences, `0` multiply defined labels, `7` expected cross-file undefined references (all `res:P8.S4.R12`), `0` overfull boxes > 10pt (`max 0pt`).

Pre-edit backups and audit scripts: `E:/Riemann Hypothesis/paper/tex/build/scratch_audit_P8_c/` (`P8_S4_a.tex.orig`, `P8_S4_b.tex.orig`, `strict_math_scan.py`).

Verdict rubric:
- **EXACT**: matches the first Lean root and underlying definitions (or states a stronger / equivalent unbundled form proved in print, or omits unused Boolean labels/level-data quantifiers as explicitly declared in the text). Notation-only edits aligning C.1 fixed letters leave verdict `EXACT`.
- **DEVIATION**: differs from Lean in domain, edge cases, silent totality conventions, ambiguous indexing, or intra-statement symbol reuse (faults `(a)`, `(d)`, `(e)`), while remaining true on its intended domain.
- **WRONG**: false as stated, ill-defined on intended range, or contradicted by Lean.

---

## 1. Summary Table

### `P8_S4_a.tex` (14 numbered results)

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P8.S4.R12.D1 | `Formalism.FourierDecayAlt.M.Par` | EXACT | Matches `M.Par`, `Par.OK`, `lo`, `hi`, `wid`, `Ty`, `rho`, `Up`, `xC`, `xEx`, `qC`, `aC`, `wNum`, `coordinatePolynomial`, `wC`; `rem:P8.S4.R12.Nconv` explains `Nrm`/`NrmDown` totality (`0` on zero denominator, matching piecewise form for admissible `P`) and `0`-based type indexing (`u, u' : ℕ → ℝ` only read at indices `≥ 1`). | none |
| P8.S4.R12.D2 | `Formalism.FourierDecayAlt.Q.CapParam` | EXACT | Matches `Q.CapParam`, `Q.capRep`, `Q.IsFrameOf`, `Q.EcRep`, `Q.dRep` (`deriv`, `0` if non-differentiable), `Q.unitB`, `Q.qmF` (foldr composition order), `Hpk`, `herm`, `inWb`, `hpart1`, `hpart2`. | none |
| P8.S4.R12.L1 | `Formalism.FourierDecayAlt.P.Mx4.wid_eq` | EXACT | `(a)`–`(e)` match `wid_eq`, `tyInterlaces`, `mono`, `ord`, `rho_inj`, `top`, `bot`, `nrmFacts`, `nrm_pos`, `nrm_down`, `nrm_key`, `nrmDown_key`, `gap`, `nrm_shift`, `sq_lemma`, `corner`, `double_root_of_adjacent_rho`. | none |
| P8.S4.R12.L2 | `Formalism.FourierDecayAlt.P.Mx3.wExact` | EXACT | Matches `wExact`, `wC_id`, `wC_eq`, `scalar_partial_fraction_identity`, `pf`. `(b)` and `(c)` are stronger than Lean's `scalar_partial_fraction_identity` (requiring only `\mathsf x(y)\mathsf x(y+1)\ne 0` rather than `Good`), proved in full in the text. | none |
| P8.S4.R12.D3 | `Formalism.FourierDecayAlt.MA.DAlg` | DEVIATION | Fault `(a)`: `D3` quantifies over an arbitrary parameter `\mathsf P` (not assumed admissible), yet `(iii)` wrote `(\mathsf S_l)_{\pi'\pi}=\sqrt{\mathsf N_l(\pi)}` without `Real.sqrt`'s `\max(\cdot,0)` truncation (negative for non-admissible `\mathsf P` with `\mathsf T\mathsf T'<0`) or `rem:P8.S4.R12.Nconv`'s zero-denominator convention for non-admissible `\mathsf P`. (Note `0^{-1}=0` is already declared in Conventions for `(v)`.) | Changed `\sqrt{\mathsf N_l(\pi)}` to `\sqrt{\max(\mathsf N_l(\pi),0)}` in `(iii)` and noted `rem:P8.S4.R12.Nconv` for vanishing denominators when `\mathsf P` is not admissible. |
| P8.S4.R12.L3 | `Formalism.FourierDecayAlt.P.MAx1.levFns` | EXACT | `(R1)`–`(R7)` match `levFns`, `levNab`, `levNabs`, `starGens`, `sSScalar`, `sSShift`, `sSNorm`, `sSComm`, `sSMixed`, `nabSS`, `curvature`, `r_norm`, `r_normDown`, `r_comm`, `r_mixed`, `aC_up`. | none |
| P8.S4.R12.L4 | `Formalism.FourierDecayAlt.P.MAx1.qQHerm` | EXACT | Matches `qQHerm`, `star_lowering_constant`, `star_raising_constant`, `star_wC`, `star_t21`, `star_t11`. | none |
| P8.S4.R12.L5 | `Formalism.FourierDecayAlt.P.MAx1.qQNormal` | EXACT | Matches `qQNormal_of`, `lower/upper_left/right_normal_form`, `mA_star`, `mt_eq`, `nf11`, `nf12`, `nf21`. | none |
| P8.S4.R12.L6 | `Formalism.FourierDecayAlt.P.MAx1.ModelAlgebraRelations.GA.gauss_rtt` | EXACT | Matches `GA.gauss_rtt` (`16` identities under `D \in \C \setminus \{0,1,-1\}` and Gauss commutator relations). | none |
| P8.S4.R12.L7 | `Formalism.FourierDecayAlt.P.MAx1.ModelAlgebraRelations.lowering_relation_diagonal_left` | EXACT | Matches `lowering_relation_diagonal_left/right`, `commutator_l_sq`, `commutator_t22_m`, `commutator_d_m`, `raising_relation_self`, `relD4core`, `mixed_relation_diagonal_four`. | none |
| P8.S4.R12.L8 | `Formalism.FourierDecayAlt.P.MAx1.ModelAlgebraRelations.PC.IsPoly` | EXACT | `(a)`–`(b)` match `PC.IsPoly`, `isPoly_QQr`, `PC.IsPoly.eq_zero`, `D7.IsPoly.ext`. | none |
| P8.S4.R12.L9 | `Formalism.FourierDecayAlt.P.MAx1.qQRTT` | EXACT | Matches `qQRTT`, `qQRTTEntries`, `PC.entries_of_generic`, `PC.ofEntries` (`\mathsf Q^{(1)} = \mathsf Q\otimes 1`, `\mathsf Q^{(2)} = 1\otimes\mathsf Q`, flip `\mathsf P_{12}`). | none |
| P8.S4.R12.L10 | `Formalism.FourierDecayAlt.P.MAx1.qQDet` | EXACT | Matches `qQDet`, `D7.qQDet_of`, `D7.isSymplectic_of_eight_relations`. | none |
| P8.S4.R12 | `Formalism.FourierDecayAlt.P.start_admissible` | EXACT | `(a)`–`(f)` match `MA.StartOKD`, `Fr.IsLevelStart`, `Wd.IsStart`, `W.IsRTT`, `W.IsDet`, `MA.startM`, `M.sgn`, `M.x0`; closing remark notes the equivalence of dropping `∀ L, IsModelLevel` via `levelExists`. | none |

### `P8_S4_b.tex` (13 numbered results)

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P8.S4.R16.D1 | `Formalism.FourierDecayAlt.M.Par` | DEVIATION | Fault `(a)`: (1) `"model parameter"` required `\mathsf k\ge 1` whereas Lean `M.Par` allows `\mathsf k\ge 0` (`\mathsf k\ge 1` is in `Par.OK`); (2) `[\zeta]^{-1}, [\bar\zeta]^{-1}, D^{-1}, \bar D^{-1}` were claimed as multiplications and formal adjoints for arbitrary real `\mathsf T,\mathsf T'`, though `\zeta=0\in\mathcal Q` when `\mathsf T\mathsf T'<0` (Lean `DAlg.inv` uses `Ring.inverse`, giving `0`); (3) `C_l(Y)=(-1)^{\mathsf k-l}C(Y)` omitted `(1\le l\le \mathsf k)`. Fault `(d)`: inside `D1`, `$a$` meant both an element of `\mathcal A_P` and row index `1,2`, plus C.1 letters `a,b,f,m,t,x`. | Moved `\mathsf k\ge 1` from model parameter to admissible; stated `0` fallback for `[\zeta]^{-1},[\bar\zeta]^{-1},D^{-1},\bar D^{-1}` when `\mathsf T\mathsf T'<0`; added `(1\le l\le \mathsf k)` for `C_l`; renamed `a\in\mathcal A_P` to `M`, `t_{ab}` to `\mathsf t_{ps}` (`p,s\in\{1,2\}`), `f,g` to `\mathsf f,\mathsf g`, `l_0,m_0` to `\mathsf l_0,\mathsf m_0`, `x_\pi,\mathrm x` to `\mathsf x_\pi,\mathsf X` (also `v(Y)^*_p` in following remark). |
| P8.S4.R16.D2 | `Formalism.FourierDecayAlt.MA.JDecay` | EXACT | Matches `MA.JDecay`, `MA.JAdj`, `MA.JEigen`, `LE.Cut`, `MA.chiJ`, `MA.cutoffEnergyForm`, `LE.Sys.admitted`, `LE.Sys.size` (omitting unused Boolean labels, explained in following remark). | Notation only (C.1): `m\mapsto\mathsf m`, `q,q'\mapsto\mathsf q,\mathsf q'`, `u\mapsto\eta`, `b\mapsto\mathsf b`, `n\mapsto\mathsf n`. |
| P8.S4.R16.D3 | `Formalism.FourierDecayAlt.LE.Base` | EXACT | Matches `LE.Base`, `LE.Step`, `LE.Step.Imports` (`(H1)`–`(H12)`), `LE.JetLocal`, `LE.PolyS`, `LE.th`, `LE.C7` (harmlessly assumes `\sigma,C_R,C_d,C_P\ge 0` in predicate; satisfied in `L2, L3, L5, R16`). | Preamble preceding `D3`: `u\mapsto\eta`, `m\mapsto\mathsf m`, `q\mapsto\mathsf q` (`D3` body unchanged). |
| P8.S4.R16.L1 | `Formalism.FourierDecayAlt.P.LEx2.leibniz` | EXACT | Matches `LE.Leibniz` (`G>0` in `Base`). | none in statement (proof: `q\mapsto\mathsf q`, `m\mapsto\mathsf m`). |
| P8.S4.R16.L2 | `Formalism.FourierDecayAlt.P.LEx2.stepClaim` | EXACT | Matches `LE.StepClaim` (combining `P.cauchy_theta_identity : E.CauchyTheta` and `P.markov_inequality_vector : E.MarkovVector`). | none in statement (proof: `q\mapsto\mathsf q`, `a,b\mapsto A_1,A_2`, `f\mapsto\mathsf p`). |
| P8.S4.R16.D4 | `Formalism.FourierDecayAlt.LE.Sys` | EXACT | Matches `LE.Sys`, `LE.Fam`, `LE.Fam.Imports` (`(F1)`–`(F6)`), `Sys.box`, `Sys.OnBoxes`, `Sys.jn`; `(N\ge 1, \alpha<\beta, L>0)` is a harmless specialisation forced by `L3`'s hypotheses and assumed in `D5`. | Notation only (C.1): `u\mapsto\mathsf v`, `a\mapsto\iota`, `n\mapsto\mathsf n`, `j_0\mapsto\mathsf j_0`. |
| P8.S4.R16.L3 | `Formalism.FourierDecayAlt.P.le_E_proof` | EXACT | Label-free specialisation of `LE.LemmaE` (implied by Lean as noted after `D2`; hypotheses force `N\ge 1`, `L>0`, `\alpha<\beta`). | Notation only (C.1): `u\mapsto\mathsf v`, `j_0\mapsto\mathsf j_0` (plus `\iota, \mathsf n_0` in proof). |
| P8.S4.R16.D6 | `Formalism.FourierDecayAlt.Fr.FrameData` | DEVIATION | Faults `(a),(d),(e)`: (1) shared words preamble indexed bit `e_y` / `e_Y` by real point value `y`, ill-defined when an arbitrary sequence `\mathbf y` has equal terms (as allowed in `D5`), and divided without stating `0^{-1}:=0` (`z/0:=0`) until inside `D6`; (2) inside `D6`, `$j$` had two meanings (`i,j\in\{0,1\}` matrix indices and summation index `j=1..\mathsf k-1` in `\mathsf e(Z)`), plus C.1 letters `a,b,j,m,n,t,u,x`. | Preamble: indexed bits by slot `e_{\mathsf a}`, stated `0^{-1}:=0` (`z/0:=0`) before recursive formulas. `D6`: renamed `i,j\mapsto p_1,p_2`, `m\mapsto M`, `\mathsf e(Z)` index `j\mapsto\iota`, `a,b\mapsto\mathsf a,\mathsf b`, `t\mapsto w`, `u_{\mathbf y}\mapsto\mathsf u_{\mathbf y}`, `l_{\mathbf y'},l_0\mapsto\mathsf l_{\mathbf y'},\mathsf l_0`, `x_0,x^e_{\mathbf y}\mapsto\mathsf x_0,\mathsf x^e_{\mathbf y}`, `n\mapsto\mathsf n`. |
| P8.S4.R16.D5 | `Formalism.FourierDecayAlt.MA.sysQ` | DEVIATION | Fault `(a)`: `stepQ` (`gL`, `gstL`) and `famPre` (`gw`) act on arbitrary functions via `toSm` (`0` if a component is not `C^\infty(\mathcal Q)`), whereas `D5` wrote the differential expressions on an arbitrary `X`. Fault `(d)`: literally wrote `P = P_\lambda` while `P` is already the model parameter (`Let P be admissible...`), plus C.1 letters `a,b,n,u`. | Added explicit `C^\infty(\mathcal Q)` truncation-to-`0` rule for non-smooth inputs; replaced `P=P_\lambda` with `the step polynomial is P_\lambda`; renamed `b\mapsto\mathsf b`, `n\mapsto\mathsf n`, `u\mapsto\mathsf v`, `J_a\mapsto J_\iota`. |
| P8.S4.R16.L4 | `Formalism.FourierDecayAlt.P.model_frame_analytic` | EXACT | `(a)`–`(d)` match `MA.ModelFrameAn`, `MA.FrameConcl`, `P.model_words` (`MA.ModelWordsD`), `P.MAx3.F.Xw_eq`. | Notation only (C.1): `n\mapsto\mathsf n` (and `\mathsf u_{\mathbf y}`, `\mathsf b`, `\mathsf l_0` in proof). |
| P8.S4.R16.L5 | `Formalism.FourierDecayAlt.P.induction_imports` | EXACT | Matches `MA.StepImportsQ` (`MA.Hyps`, `MA.ForSteps`) with constants from `P.MAx3.R.residues`, `P.MAx3.R.weightRatio`, `PRatioQ` (`exp 3`), and `IsModelLevel` dropped equivalently (`D1` remark). | none in statement (proof: `\mathsf n, \mathsf l_0, \mathsf f, \upsilon_l^\pm, \mathsf b, \mathsf x_0, \mathsf x_\pi, \mathsf x^e_{\mathbf y}` and slot-indexed `\phi,\psi`). |
| P8.S4.R16.L6 | `Formalism.FourierDecayAlt.P.family_imports` | EXACT | `(a)`–`(d)` match `MA.FamImportsQ`, `MA.EnergyPolynomialInPoints` (label-free specialisation of `Sys.I1`), `MA.ThmPQ`, `MA.SourceSquareIntegrable`, `MA.JnNorm`. | Notation only (C.1): `j_0\mapsto\mathsf j_0` in `(d)` (plus `\iota, \mathsf g, \mathsf h` in proof). |
| P8.S4.R16 | `Formalism.FourierDecayAlt.P.lemma_model` | EXACT | Matches `MA.LemmaEModel` (`P.lemma_model_of_parts` supplies the printed witnesses `C_7`, `C_2`, `C_6`, `0 < C_2, C_6`), omitting `IsModelLevel` (`D1` remark) and unused Boolean labels (remark after `D2`). | Notation only (C.1): `n\mapsto\mathsf n` (and `\mathsf j_0` in proof). |

---

## 2. Lean Evidence for DEVIATION Results

### `P8.S4.R12.D3` (`P8_S4_a.tex`, DEVIATION — fault `(a)` totality on non-admissible `\mathsf P`)

Printed `D3` opens (`P8_S4_a.tex:152`) `"Let \mathsf P be a parameter."` (without admissibility `M.Par.OK`) and defined (`P8_S4_a.tex:165`):
`(\mathsf S_l)_{\pi'\pi}=\sqrt{\mathsf N_l(\pi)}` if `\pi'=\pi+e_l`, `0` otherwise.

In `Formalism/HermitianCurvature/StatementMA.lean:131-132`:
```lean
def SS (l : ℕ) : A P D :=
  Matrix.of fun π' π => if M.Up P l π π' then algebraMap ℂ D.Pr ((Real.sqrt (M.Nrm P l π) : ℝ) : ℂ) else 0
```
And `M.Nrm` (`Formalism/HermitianCurvature/StatementM.lean:139-142`):
```lean
def Nrm (l : ℕ) (π : Ty P) : ℝ :=
  -I.qpoly P.k P.T P.T' P.u P.u' (-rho P π l - 1) /
    ((∏ j ∈ (Icc 1 (P.k - 1)).erase l, (rho P π j - rho P π l)) *
      ∏ j ∈ (Icc 1 (P.k - 1)).erase l, (rho P π j - rho P π l - 1))
```
When `\mathsf P` is not admissible (e.g., `\mathsf T < 0 < \mathsf T'`), `\mathsf N_l(\pi)` can be strictly negative when `\pi + e_l \in \mathcal I`, or its denominator can vanish; Lean uses `Real.sqrt` (`= 0` on `ℝ_{\le 0}`) and `x / 0 = 0`, whereas `Conventions of this chunk` (`P8_S4_a.tex:9`) only declared `z^{-1}=0` and `p \dot- s`.

Correction (`P8_S4_a.tex:165-167`): wrote `\sqrt{\max\bigl(\mathsf N_l(\pi),\,0\bigr)}` in `(iii)` and noted `rem:P8.S4.R12.Nconv` for vanishing denominators on non-admissible `\mathsf P`. In `L3` `(R5)` (`P8_S4_a.tex:204, 214`), `\mathsf P` is admissible (`\mathsf N_l(\pi) > 0` by `L1(c)`), so all proofs remain intact.

---

### `P8.S4.R16.D1` (`P8_S4_b.tex`, DEVIATION — faults `(a)` and `(d)`)

1. **`k \ge 0` vs `k \ge 1` (`StatementM.lean:88-94, 108-115`):**
```lean
structure Par where
  k : ℕ
  r : ℕ
  T : ℝ
  T' : ℝ
  u : ℕ → ℝ
  u' : ℕ → ℝ

structure OK : Prop where
  k_pos : 1 ≤ P.k
  T_pos : 0 < P.T
  T'_pos : 0 < P.T'
```
Printed `D1` required `\mathsf k \ge 1` inside `"model parameter"` rather than in `"admissible"`.

2. **`[\zeta]^{-1}`, `[\bar\zeta]^{-1}`, `D^{-1}`, `\bar D^{-1}` when `\mathsf T\mathsf T' < 0` (`StatementMA.lean:31, 74-82, 189, 560-565`):**
```lean
def inv (f : D.R) : D.R := Ring.inverse f
...
def ziP : D.Pr := D.fnP (D.inv (D.x M.vz)) (D.inv (D.x M.vzb))
...
def Qset (r : ℕ) (TT : ℝ) : Set (E r) := {x | (∀ l, x.1 l ≠ 0) ∧ TT < Complex.normSq x.2}
...
def AnLaws : Prop := ∀ (r : ℕ) (TT : ℝ), 0 ≤ TT → (anQ r TT).Laws TT
```
For arbitrary `\mathsf T,\mathsf T'\in\R`, if `\mathsf T\mathsf T'<0`, then `(c,0) \in \mathcal Q`, so `\zeta` vanishes on `\mathcal Q`, `D.x M.vz` is not a unit in `SmQ P.r P.TT`, and `DAlg.inv (D.x M.vz) = 0`. Added explicit `0` assignment for `\mathsf T\mathsf T' < 0`.

3. **`1 \le l \le \mathsf k` in `C_l(Y)` (`StatementM.lean:225`):**
`def sgn (l : ℕ) : ℂ := (-1) ^ (P.k - l)` uses `ℕ` subtraction `P.k - l`; added `(1 \le l \le \mathsf k)` where `C_l(Y)` is introduced (`P8_S4_b.tex:64`).

4. **Fault `(d)` inside `D1`:** `$a$` denoted both a matrix `a \in \mathcal A_P` (`a^*`, `af`) and the matrix row index `a \in \{1,2\}` (`t_{ab}`, `\sum_{a,b} v(Y)_a^* Q(Y)_{ab} v(Y)_b`), alongside C.1 letters `a,b,f,m,t,x`. Disambiguated (`M \in \mathcal A_P`, `p,s \in \{1,2\}`, `\mathsf t_{ps}`, `\mathsf f,\mathsf g`, `\mathsf l_0,\mathsf m_0`, `\mathsf x_\pi, \mathsf X`).

---

### `P8.S4.R16.D6` (`P8_S4_b.tex`, DEVIATION — faults `(a)`, `(d)`, `(e)`)

1. **Bit indexing on arbitrary words `\mathbf y` (`StatementMA.lean:377-384`, `StatementFr.lean:227-235`):**
```lean
def wordS : (w : List (Bool × ℝ)) → List (Letter ℂ (Fin w.length))
  | [] => []
  | x :: w => ⟨x.1, Fin.last w.length, (x.2 : ℂ)⟩ ::
      (wordS w).map fun lt => ⟨lt.plus, lt.intersection_update_fsHerm_neg_one.castSucc, lt.pt⟩

def cs (x0 q0 : ℂ → ℂ) : List (Letter ℂ S) → Ix S → ℂ
  | [], _ => 1
  | l :: w, e => cs x0 q0 w e *
      (if l.plus then (if e l.intersection_update_fsHerm_neg_one = 0 then qw q0 w l.pt / xs x0 w e (l.pt + 1) else xs x0 w e l.pt)
       else ...)
```
Lean indexes the Boolean vector `e : Ix (Fin w.length) = Fin w.length → Fin 2` by slot position (`Fin.last |\mathbf y'|` for the head letter `Y`, and `\mathsf a - 1 - i` for the `i`-th entry of `\mathbf y'`). Printed prose wrote `"assigns a bit e_y to each letter y"` and `(e_Y=0)/(e_Y=1)`, which is ambiguous when `\mathbf y` has repeated entries (arbitrary `\mathbf Y \in \R^{N'}` in `D5`), and omitted `0^{-1}:=0` (`z/0:=0`) until inside `D6`.

2. **Fault `(d)` inside `D6`:** `$j$` stood for both `i,j \in \{0,1\}` (`\mathfrak e^{(a)}_{ij}`, `m_{ij}`, `\Theta_a`) and the type summation index `\sum_{j=1}^{\mathsf k-1}` in `\mathsf e(Z)` on the same line, alongside C.1 letters `a,b,j,m,n,t,u,x`. Renamed `p_1, p_2 \in \{0,1\}`, `\iota = 1^{\mathsf k-1}`, `M = (M_{p_1 p_2})`, `\mathsf a, \mathsf b`, `w`, `\mathsf u_{\mathbf y}`, `\mathsf n`, `\mathsf x_0, \mathsf x^e_{\mathbf y}, \mathsf l_{\mathbf y'}`.

---

### `P8.S4.R16.D5` (`P8_S4_b.tex`, DEVIATION — faults `(a)` and `(d)`)

1. **`toSm` totality for non-smooth inputs (`StatementMA.lean:387, 391-393, 407-416, 452`):**
```lean
def toSm (u : Qp P.r P.TT → ℂ) : SmQ P.r P.TT := if h : u ∈ smSub P.r P.TT then ⟨u, h⟩ else 0

def wordModuleApply {N : ℕ} (b : SlopeTestRemainingChoices (Fin N) (A P (DQ P))) (X : Qp P.r P.TT → Iota P N → ℂ) :
    Qp P.r P.TT → Iota P N → ℂ :=
  fun q i => ∑ e', ∑ π', evQ P (((b (ixOf P N i).1 e') (ixOf P N i).2 π').1 (toSm P fun q' => X q' (iotaOf P N e' π'))) q
```
In `stepQ` (`gL`, `gstL`) and `famPre` (`gw`), the underlying functions `X`, `U`, `\mathsf v'` are arbitrary functions on `\mathcal Q \times \cdot`, mapped to `0` per component by `toSm` when not in `C^\infty(\mathcal Q)`. Printed `D5` omitted this restriction/truncation while applying the differential operators `\hat A(Y), \hat R(Y)`. Added the `C^\infty(\mathcal Q)` smoothness hypothesis / `0` truncation on non-smooth components.

2. **Fault `(d)` inside `D5`:** `D5` opened `"Let P be admissible..."` and then wrote `"P = P_\lambda"` (`step.P`), reusing `P` for both the model parameter and the step polynomial of `D3` (plus C.1 letters `a,b,n,u`). Replaced `"P = P_\lambda"` with `"the step polynomial is P_\lambda"`, and renamed `\mathsf b, \mathsf n, \mathsf v, \iota`.

---

## 3. Notes on Notation-Only Repairs and Specialisations on `EXACT` Results

- **`P8_S4_b.tex` C.1 compliance (`D2`–`R16`):** Following Chunk 1 (`P8_S4_a.tex`, where C.1 fixed letters are excluded from local mathematical notation), the remaining C.1 fixed-letter reuses in `P8_S4_b.tex` (`a, b, f, j_0, m, n, q, u` across statements and `a, b, f, m, n, q, t, x` inside proofs/remarks) were disambiguated in place (`D2, D4, L3, L4, L6, R16` statements, plus remarks and proofs). A post-edit math-mode scan confirms zero occurrences of `x, \varepsilon, b, a, m, k, t, n, f, r, o, q, u, j` in `P8_S4_b.tex` (with `d` appearing only in differential notation `d\mu, d\mu_0, d\eta` and subscript `C_d`).
- **Equivalent omissions and specialisations recorded in the text:** `P8.S4.R12`, `P8.S4.R16.L5`, `P8.S4.R16` drop Lean's quantifier over `L : LevelData` satisfying `IsModelLevel` (equivalent via `P.level_exists_alt` and `P.MAx3.F.level_unique`, noted in `P8_S4_a.tex:428` and `P8_S4_b.tex:72`); `P8.S4.R16.L3`, `P8.S4.R16.L6(b)`, `P8.S4.R16` omit unused Boolean labels on words (implied by Lean, noted at `P8_S4_b.tex:93`); `P8.S4.R16` prints the explicit proof witnesses `C_2, C_6` (`P.lemma_model_of_parts`) rather than existential `∃ C_2 C_6 > 0`. None of these alter truth or Lean equivalence.
