# Referee Report: `P9_S2_d` (`P9.S2.R15`--`P9.S2.R20`)

**Reviewed files:**
- TeX: [P9_S2_d.tex](file:///E:/Riemann%20Hypothesis/paper/tex/sections/P9_S2_d.tex) (pre-repair, 494 lines)
- Evidence: [P9_S2_d.evidence.md](file:///E:/Riemann%20Hypothesis/paper/tex/sections/P9_S2_d.evidence.md) (pre-repair, 135 lines)
- Blueprint: [results_part9.jsonl](file:///E:/Riemann%20Hypothesis/paper/blueprint/results_part9.jsonl) (`P9.S2.R15`--`P9.S2.R20` in file order)

**Pre-repair build check:**
`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P9_S2_d.tex" --name P9_S2_d_ref`
- Exit code `0`, `pages=21`, `undefined control sequences: 0`, `multiply defined labels: 0`, `overfull boxes > 10pt: 0 (max 0pt)`, `undefined references (expected for other sections): 52`.

---

## STATEMENT AUDIT (strict check of every numbered result against its first Lean root)

All 13 numbered results (`P9.S2.R15.L1` through `P9.S2.R20`) were checked against the first declaration on their `\Lean{...}` line (and its unfolded Lean definitions/hypotheses) as well as all remaining declarations listed on `\Lean{...}` and `\LeanRef{...}` (131 declarations total; 131 found in the archive index, 0 missing).

| ID | First Lean root | Verdict | What differed |
|---|---|---|---|
| `P9.S2.R15.L1` | `GroundTheory.Heights₂.Heights.HilbertSamuel.SectionNormSqExtension.Statement` | **DEVIATION** | (1) Internal 3-way letter clash on $c$: chart tuples $c=(c_k)$, torus element $c\in(\C^\times)^K$ in `(i)`, and bound variable $c\ge 0$ in `(ii)`; (2) uses undefined operator $\mathcal L$ instead of $\mathrm{Levi}$ (\cref{res:P9.S1.R02}~(c)); (3) `(ii)` omits `"multihomogeneous forms g,h\in\Z[x]"`; (4) `(i)` omits domain restriction $x\in U$ (avoiding Lean division-by-zero junk outside $U$); (5) requires $m\ge 1$ whereas Lean takes $m\in\N$. |
| `P9.S2.R15.L2` | `GroundTheory.Heights₂.Heights.Targets.LiftBlockDatum.Statement` | **DEVIATION** | `(iii)` omits the boundary ideal $J\not\subseteq\fp_{\tilde y}$ and the **probability** condition on $dV$ (`IsSmoothVolume`), writes a 5-tuple $(\tilde y,\tilde A,\fp_{\tilde y},R,dV)$ instead of the 7-tuple $(\tilde y,\infty,\tilde A,\fp_{\tilde y},J,\mathcal R,dV)$ of \cref{res:P9.S2.R01}, and quantifies universally over resolutions $R$ rather than stating existence of $(J,\mathcal R,dV)$ as in `LiftBlockDatum.Statement` (though `ResVolume.proof` constructs $dV$ on any non-empty compact complex manifold $\mathcal R$). |
| `P9.S2.R15` | `GroundTheory.Heights₂.Heights.Targets.AmpleCountAlongMultiples.StatementAmple` | **DEVIATION** | Writes `"s is small for \bar N"` without the section-smallness level $bk$ required by \cref{res:P9.S1.R05}~(b) (`IsSmallH (mCoordIdeal y) y N (b * k) s`). |
| `P9.S2.R16.L1` | `GroundTheory.Heights₂.Heights.HilbertSamuel.G2.Statement` | **DEVIATION** | (1) Omits level tags on $c$-boundedness (`of level 1` / `n` / `qn`, \cref{res:P9.S1.R05}~(b)); (2) defines $\bar N_{q,p}$ only inside `(i)` under $q>k_0 p$ while using $\bar N_{q,p}$ in `(ii)` for $p/q<\delta$ without restricting $\delta\le 1/k_0$ or defining $\bar N_{q,p}$ unconditionally via \cref{res:P9.S1.R02}~(a); (3) writes $n\ge 1$ in `(i)` whereas Lean quantifies $n\in\N$; (4) leaves quantification over $I$ for $\hat M^{D+1}$ implicit. |
| `P9.S2.R16` | `GroundTheory.Heights₂.Heights.Targets.NefBigCountAlongMultiples.Statement` | **DEVIATION** | Writes undefined $\widehat{\mathrm{vol}}(\bar A;\Gamma)$ missing subscript $1$ (\cref{res:P9.S1.R05}~(c)); omits level $b_0 k$ on `"small for \bar A"`; leaves universal quantification `"for every arithmetic intersection system I"` implicit in $\hat A^{D+1}$. |
| `P9.S2.R17.L1` | `GroundTheory.Heights₂.Heights.HilbertSamuel.SmallSectionPointHeight.Statement` | **DEVIATION** | Writes $W\subset X$ instead of $W\subseteq X$ (excluding $W=X$ when $D=0$, whereas Lean `mCoordIdeal y ≤ W` permits equality); writes `"small for \bar B^{\otimes\tau}"` instead of `"small of level \tau for \bar B"` (\cref{res:P9.S1.R05}~(b)). |
| `P9.S2.R17` | `PositivityTheory.Pf1.MbRank.ShiftVolumeBound.of_ais` | **WRONG** | `(a)` uses wrong/undefined denominator $\deg(W_\Q)$ instead of $\deg_\C(W)$ (\cref{res:P9.S1.R04}~(c), Lean `degC W`), writes $W\subset X$ instead of $W\subseteq X$ (excluding $W=X$ when $D=0$), and leaves universal quantification over $I$ implicit; `(b)` omits subscript $1$ on $\widehat{\mathrm{vol}}$. |
| `P9.S2.R18` | `GroundTheory.Heights₂.Heights.HilbertSamuel.ArithmeticVolumeBig.proof` | **DEVIATION** | First Lean root is `.proof` (which has type `ArithmeticVolumeBig.Statement`); omits subscript $1$ on $\widehat{\mathrm{vol}}$; leaves quantification `"for every arithmetic intersection system I"` implicit. |
| `P9.S2.R19.L1` | `GroundTheory.Heights₂.Heights.Targets.CurveIndexLinear.proof` | **DEVIATION** | First Lean root is `.proof` (whose type is `CurveIndexLinear.Statement`); uses undefined $y_p$ in $\Z[y_p/y_{k,c_k}]$ before $p=(k,i)$ is introduced; should state explicitly that $B$ is an order and $\Gamma_\tau(y,a)$, $u_\tau(c,a)B$ are full-rank finite $\Z$-modules in $\Omega$ so the generalised index is well-defined. |
| `P9.S2.R19.L2` | `GroundTheory.Heights₂.Heights.Targets.CurveVertIndex.proof` | **DEVIATION** | Uses undefined $\deg_0(W)$ instead of $\deg_\emptyset(W)$ (\cref{res:P9.S1.R03,res:P9.S1.R18}); writes $\mathrm{divSupp}_{\fp_y}(s)$ instead of $\operatorname{divSupp}(\fp_y,s)$ (\cref{res:P9.S1.R03}). First Lean root is `.proof` (type `CurveVertIndex.Statement`). |
| `P9.S2.R19.L3` | `GroundTheory.Heights₂.Heights.Targets.CurveCountLower.Statement` | **DEVIATION** | Omits section-smallness level $\tau$ in `"small for \bar A"`. |
| `P9.S2.R19` | `GroundTheory.Heights₂.Heights.Targets.MoriwakiBigCurve.Statement` | **DEVIATION** | Uses undefined phrase `"generically nef"` in the parenthetical remark; omits subscript $1$ on $\widehat{\mathrm{vol}}$; states the sharper result actually proved in `MoriwakiBigCurve.proof` (`IsSmoothHerm`, `IsConjInvariantH`) while noting the four unused hypotheses in `MoriwakiBigCurve.Statement` (`P0 ≤ mCoordIdeal y`, `IsSemipositiveRel`, `NefOnFibres`, `NefOnGeneric`). |
| `P9.S2.R20` | `PositivityTheory.Pf1.HilbertSamuelMoriwaki.moriwakiBig_outright` | **WRONG** | Misstates `NefOnGeneric` as `"generic nefness I(W;\bar A)\ge 0 for all arithmetic curves W\subseteq X"` assumed when $D=0$ and falsely claimed to hold automatically when $D\ge 1$ by \cref{res:P9.S1.R12} (false under constant shifts $\bar A(\eta)$!). In Lean (`MoriwakiSt.lean:12-13`), `NefOnGeneric` is $\int_{W(\C)} c_1(\bar A)\ge 0$ for all $2$-dimensional arithmetic subvarieties $W\subseteq X$, which follows from relative semipositivity by \cref{res:P9.S1.R12}~(c) for all $D\ge 0$ (vacuously when $D=0$). Also omits subscript $1$ on $\widehat{\mathrm{vol}}$ and leaves the smooth-generic-fibre specialisation (`ArithmeticVolumeLowerBound`) unmentioned despite listing it on `\Lean`. |

**Statement Audit Totals (before repair):** `EXACT: 0`, `DEVIATION: 11`, `WRONG: 2`, `NOT CHECKED: 0` (13 numbered results total).

---

## SUMMARY & TALLIES (BEFORE REPAIR)

- **Completeness & ordering:** All 6 units of `results_part9.jsonl` from `P9.S2.R15` to `P9.S2.R20` are present in exact file order with `\Origin` and `\Lean` lines, labelled `\label{res:<id>}` (plus helper lemmas `.L1`--`.L3`). No `Ledger` remarks appear, and none are needed (all real arguments are reconstructed in full and every `\LeanRef` points to a routine auxiliary step verified against the Lean archive).
- **Conventions & macros:** Part IX locally uses $a,b,d,f,j,k,m,n,q,r,u,x$ for multidegrees, dimensions, indices, and forms in continuity with `P9_S1_a`--`P9_S2_c`, while `P9_S2_d` lacked a chunk-level notation paragraph defining $\widehat{\mathrm{vol}}(\bar A;\Gamma):=\widehat{\mathrm{vol}}_1(\bar A;\Gamma)$ and $\hat A^{D+1}:=I(X;\bar A,\dots,\bar A)$ and had internal variable clashes (especially $c$ and $p$ in `P9.S2.R15.L1`), undefined $\mathcal L$, undefined $\deg_0$, and wrong $\deg(W_\Q)$. British spelling and punctuation rules (W10, W11) are satisfied (no US spellings or em-dashes found).
- **Unit-level verdicts (6 units):**
  - **Blockers:** `1` (`P9.S2.R20`)
  - **Majors:** `4` (`P9.S2.R15`, `P9.S2.R16`, `P9.S2.R17`, `P9.S2.R19`)
  - **Minors:** `1` (`P9.S2.R18`)
  - **Correct:** `0`

---

## PER-UNIT REFEREE AUDIT

### Unit 1: `P9.S2.R15` (`P9.S2.R15.L1`, `P9.S2.R15.L2`, `P9.S2.R15`) — Verdict: **MAJOR**

- **Lean evidence:**
  - `PROOF-READ`: `SectionNormSqExtension.{proof, ExistsFormOfMemChartRingZ.norm_eval_rep, val_spec, secNormAt_eq, exists_chartData, exists_G_ne, levi_identity}`, `Pointwise.{Sf, Qf, Rf, Ef, Sf_pos, Sf_smul, Sf_conj, Sf_value}`, `LiftBlockDatum.proof`, `LiftGraphPoints.proof`, `LiftGraphMetric.proof`, `LiftGraphFactor.proof`, `PowerBlockTop.proof`, `AddBlockIsometric.proof`, `ResVolume.proof`, `AmpleCountAlongMultiples.proofAmple`, `LiftCountAlongMultiples.proof`, `LiftBlockGraph.isArithVar_addBlock`, `LiftBlockSections.{secM_le_chartLat, isSmallH_of_lift}`, `ArithmeticVolumeResolution.error_isLittleO`.
  - `STATEMENT-READ`: `SectionNormSqExtension.Statement`, `LiftBlockDatum.Statement`, `AmpleCountAlongMultiples.StatementAmple`, `LiftCountAlongMultiples.Statement`.

- **Findings:**
  1. **`R15.L1` statement:** Internal 3-way clash on $c$ (charts, $(\C^\times)^K$-scalars, norm infimum), undefined $\mathcal L$ instead of $\mathrm{Levi}$, missing `"multihomogeneous g,h\in\Z[x]"` in `(ii)`, missing $x\in U$ in `(i)`, and $m\ge 1$ vs Lean $m\in\N$.
  2. **`R15.L1` proof (line 34 mathematical gap):** Splitting into $\mathfrak m_c(x)\ne 0$ and $\mathfrak m_c(x)=0$ fails when $y_{k,c_k}\ne 0$ for all $k$ yet $d_{c,k}=0$ at an index $k$ with $x_{k,c_k}=0$ (then $\mathfrak m_c(x)=0$ does not imply $\mathfrak m_c^{d_c}(x)=0$, so $G_{c,j}(x)=0$ does not follow). In Lean (`Sf_value` via `norm_eval_rep`, `val_spec`, `secNormAt_eq`), one takes a single auxiliary representation $g_1(y)=v_j h_1(y)$ with $h_1(x)\ne 0$ (e.g.\ $G_{c_0,j},\mathfrak m_{c_0}^{d_{c_0}}$), proves $\norm{v_j}_{\bar A^{\otimes m}}(x)=\abs{g_1(x)}/(\abs{h_1(x)}h_A(x)^m)$, and obtains $\abs{G_{c,j}(x)}=\norm{v_j}_{\bar A^{\otimes m}}(x)\abs{\mathfrak m_c^{d_c}(x)}h_A(x)^m$ uniformly for **every** chart $c$ (even when $\mathfrak m_c^{d_c}(x)=0$ or $y_{k,c_k}=0$).
  3. **`R15.L1` proof typos/clashes:** Line 55 has $G_{c,j}H-G_{c_0,j}\mathfrak m_c^{d_{c_0}}$ instead of $\mathfrak m_c^{d_c}$ (should also explain equal multidegree $d_c+d_{c_0}+ma$); lines 24 and 30 reuse $p$ both for generators $p\in F$ and index pairs $p=(k,i)$ in $y_p/y_{k,c_k}$ without introducing $p=(k,i)$; line 20 should choose $d_{c,k}\ge 1+\max(0,-ma_k)$ when $y_{k,c_k}=0$ for some $k$ so $\mathfrak m_c^{d_c}(y)=0$; line 63 should justify $\lambda\ne 0$ (from $z_{\infty,j_1}\ne 0$ for some $j_1$ since $z\in\tilde X(\C)^{\mathrm{cone}}$); replace $\mathcal L$ by $\mathrm{Levi}$.
  4. **`R15.L2` statement & proof:** Statement `(iii)` omits boundary ideal $J\not\subseteq\fp_{\tilde y}$ and probability requirement on $dV$, writes a 5-tuple instead of 7-tuple, and over-quantifies over arbitrary $R$. Proof line 120 calls $(1)=\Z[x]$ `"the trivial ideal"` (should be `"the unit ideal $(1)$"`) and omits probability normalisation $dV = dV_0 / \int_{\mathcal R} dV_0$. Proof of `(iv)` (lines 128--134) switches abruptly from $(j,c_0,e_0,G_0)$ to undefined symbols $G_{c,i_0}, G_{c,i}, e_{c,i_0}, \varepsilon_i, \delta_i, D_t$ without defining them or showing $(x_{\infty,j}\mathfrak m_{c_0}^{e_0})/G_0 = (x_{\infty,i_0}\mathfrak m_c^{e_{c,i_0}})/G_{c,i_0}$ on $\tilde X$.
  5. **`R15` statement & proof:** Statement and proof omit `"of level bk"` (resp.\ `"of level n"`) on section smallness; proof line 167 should note that forms of multidegree $n e_\infty$ only involve $x_{\infty,j}$ (and give $1$ at $n=0$), and line 179 should state why $\norm{v_j}_{\bar N^{\otimes b}}(w)>0$ (from $z_{\infty,j}\ne 0$ and $\norm{v_j}h_{\tilde A}(z)=\abs{z_{\infty,j}}$).

- **Exact fixes:** Applied in `P9_S2_d.tex` lines for `R15.L1`--`R15` as detailed above.

---

### Unit 2: `P9.S2.R16` (`P9.S2.R16.L1`, `P9.S2.R16`) — Verdict: **MAJOR**

- **Lean evidence:**
  - `PROOF-READ`: `HilbertSamuel.G2.proof`, `SectionProduct.proof`, `PerturbSemipos.proof`, `NefAmpleGeneric.proof`, `NefAmpleFibre.proof`, `ZCombLimit.proof`, `Targets.NefBigCountAlongMultiples.{proof, along_of_shift}`, `AmpleCountAlongMultiples.statementB`, `NefCountAlongMultiples.{count_shift_le, le_arithmeticVolume_of_alongMultiples, num_bound}`.
  - `STATEMENT-READ`: `G2.Statement`, `SectionProduct.full`, `NefBigCountAlongMultiples.Statement`, `G6.StatementB`.

- **Findings:**
  1. **`R16` statement:** Uses undefined $\widehat{\mathrm{vol}}(\bar A;\Gamma)$ missing subscript $1$, omits level $b_0 k$ on `"small"`, and leaves quantification over $I$ implicit.
  2. **`R16.L1` statement & proof:** Omits `"of level ..."` on $c$-boundedness; defines $\bar N_{q,p}$ inside `(i)` under $q>k_0 p$ while using $\bar N_{q,p}$ in `(ii)` for $p/q<\delta$ without bounding $\delta\le 1/k_0$ or defining $\bar N_{q,p}$ for all $p,q\ge 1$; restricts `(i)` to $n\ge 1$ instead of $n\in\N$; proof line 206 writes $q-k_0 p\ge 0$ when $q-k_0 p\ge 1$; proof lines 210--212 use undefined bracket powers $\bar M^{[D+1-j]}$, $a^{[D-j]}$. Note `G2.Statement` also proves `(ii)` using `HermLine.zcomb` for arbitrary integer $q-k_0 p$, so defining $\bar N_{q,p}$ unconditionally matches Lean literally.
  3. **`R16` proof & `evidence.md`:** Lines 240, 242, 252 write undefined `\deg N'` instead of `a(\bar N')`; lines 242, 252, 254 omit smallness levels; `P9_S2_d.evidence.md` line 87 has typo `e^{pj}`, `e^{-pjC}` instead of `e^{bj}`, `e^{-bjC}`. Computation check on line 250 matches `NefCountAlongMultiples.num_bound` exactly:
     $\hat N'^{D+1}-\frac\eps4 q^{D+1} = \hat N^{D+1} - (D+1)C\deg_{a(\bar N)}(X_\Q)-\frac\eps4 q^{D+1} > (\hat A^{D+1}-\eps)q^{D+1}$.

- **Exact fixes:** Add chunk notation paragraph defining $\widehat{\mathrm{vol}}:=\widehat{\mathrm{vol}}_1$, write $\widehat{\mathrm{vol}}_1$ in statements, fix `R16.L1` definition scope/levels/`n\in\N`/power notation, fix `a(\bar N')`, and note typo in `P9_S2_d.evidence.md`.

---

### Unit 3: `P9.S2.R17` (`P9.S2.R17.L1`, `P9.S2.R17`) — Verdict: **MAJOR**

- **Lean evidence:**
  - `PROOF-READ`: `DenseBoundedHeight.main`, `denseBoundedHeight`, `DenseCurves.main`, `HeightComparison.{main, proof}`, `SmallSectionPointHeight.{proof, full, vertR_le}`, `SectionOrderAtPoint.{proof, locLen_le_of_rel}`, `ShiftSectionSeparation.proof`, `SeparatedSmallCount.proof`, `ShiftSectionsRankB.of_degreeGeneric`, `ShiftVolumeBound.{of_ais, of_upper}`.
  - `STATEMENT-READ`: `DenseBoundedHeight.Statement`, `SmallSectionPointHeight.Statement`, `SectionOrderAtPoint.Statement`, `ShiftSectionsRankB.Statement`, `ShiftVolumeBound.Statement`.

- **Findings:**
  1. **`R17`~(a) statement WRONG:** Writes wrong/undefined $\deg(W_\Q)$ instead of $\deg_\C(W)$ (\cref{res:P9.S1.R04}~(c), Lean `degC W`); writes $W\subset X$ instead of $W\subseteq X$ (excluding $W=X$ when $D=0$, whereas Lean allows $W=X$); omits universal quantification over $I$. (`R17`~(b) also omits subscript $1$ on $\widehat{\mathrm{vol}}$.)
  2. **`R17.L1` statement & proof:** Statement writes $W\subset X$ instead of $W\subseteq X$ (`P ≤ W` allows $W=X$ when $D=0$) and `"small for \bar B^{\otimes\tau}"` instead of `"small of level \tau for \bar B"`. Proof lines 273, 274, 288 use undefined $\deg_0(V)$ instead of $\deg_\emptyset(V)$; lines 284--287 should explicitly state that $\mathfrak m_{c'}^{e_\pm}\notin V$ becomes a unit in $(\Z[x]/W)_V$ so $\len((\Z[x]/(W+(A_0)))_V)=m_V(G)$ and similarly for $B_0,H$.
  3. **`R17`~(a) proof vs `\Origin{R}`:** Citing \cref{res:A.9.6} accords with the blueprint (`results_part9.jsonl`), while the formalization actually proves `DenseBoundedHeight.Statement` without classical axioms (`denseBoundedHeight`, `DenseCurves.main`). Clarify in prose that `(a)` matches \cref{res:A.9.6} and is proved directly in Lean by the displayed Noether-normalisation and roots-of-unity argument.
  4. **`R17`~(b) proof:** Line 316 uses wrong $\deg(W_\Q)$ instead of $\deg_\C(W)$ (also note $\deg_\C(W)\ge 1$ by \cref{res:P9.S1.R18}~(a) and $I(W;(0,c_1))=(\log c_1)\deg_\C(W)$ by \cref{res:P9.S1.R22}~(b)); line 326 omits level $n$; line 330 places `\LeanRef{...ShiftSectionsRankB.of_degreeGeneric}` on the $\Q$-embedding clause rather than the `limsup` (actually limit) sentence (`OfDegreeGeneric.lean:21-85` proves the limit of $\rk_\Z\Gamma_n/(n^D/D!)$ equals $\deg_{qa+\mathbf 1}(X_\Q)$); line 338 introduces $C:=2(C_2+1)(D+1)$ without noting that $(C_2+1)(D+1)$ already works and `2(C_2+1)(D+1)` matches Lean's `ShiftVolumeBound.of_upper`.

- **Exact fixes:** Fix $\deg_\C(W)$, $W\subseteq X$, $\deg_\emptyset(V)$, $\widehat{\mathrm{vol}}_1$, levels, `R17.L1` localisation-unit note, and Step 3 wording/`\LeanRef` placement.

---

### Unit 4: `P9.S2.R18` — Verdict: **MINOR**

- **Lean evidence:**
  - `PROOF-READ`: `ArithmeticVolumeBig.proof`, `ArithmeticVolumeDegreeZero.{proof, coeff_le_of_eval_le_mul, arithmeticVolume_nonneg}`, `ShiftNefBig.proof`, `ShiftIntersectionPolynomial.proof`, `ShiftDegreePolynomial.proof`.
  - `STATEMENT-READ`: `ArithmeticVolumeBig.Statement`, `ArithmeticVolumeDegreeZero.Statement`, `ShiftIntersectionPolynomial.full`, `ShiftDegreePolynomial.full`.

- **Findings:**
  1. Statement omits subscript $1$ on $\widehat{\mathrm{vol}}$ and leaves quantification `"for every arithmetic intersection system I"` implicit; first Lean root is `ArithmeticVolumeBig.proof` (whose type is `ArithmeticVolumeBig.Statement`).
  2. Proof line 352 cites `\cref{res:P9.S1.R12}` for $\deg_a(X_\Q)\ge 0$ when $\bar A$ is semipositive relative to $\fp_0$; however, \cref{res:P9.S1.R12}~(c) is stated only for $2$-dimensional subvarieties $W\subseteq X$, whereas general $D\ge 1$ requires \cref{res:P9.S2.R10}~(c),(d) (nefness of $a$ from \cref{res:P9.S1.R12}~(c) on curves gives $\deg_a(X_\Q)\ge 0$). Note that `ArithmeticVolumeBig.proof` itself simply branches on $0<\deg_a(X_\Q)$ vs $\deg_a(X_\Q)\le 0$.

- **Exact fixes:** Write $\widehat{\mathrm{vol}}_1$, add explicit quantifier over $I$, and cite \cref{res:P9.S2.R10}~(c),(d) together with \cref{res:P9.S1.R12}~(c) on line 352.

---

### Unit 5: `P9.S2.R19` (`P9.S2.R19.L1`, `P9.S2.R19.L2`, `P9.S2.R19.L3`, `P9.S2.R19`) — Verdict: **MAJOR**

- **Lean evidence:**
  - `PROOF-READ`: `CurveFieldNumber.proof`, `RegularityFunctionFieldNumber.proof`, `CurveRingFinite.proof`, `CurveClosedPointChart.proof`, `ClosedPointChart.proof`, `ChartLatFull.proof`, `CurveIndexLinear.{proof, add}`, `InvertibleIndexMul.proof`, `LocallyPrincipalCoprimeField.proof`, `InvertibleProductRep.proof`, `LocalGenFamily.proof`, `LiftBirationalAmple.chartLat_form`, `CurveSectionQuotFinite.proof`, `CurveVertIndex.proof`, `CurveVertPointResidue.proof`, `CurveVertPointChart.proof`, `CurveVertPointInj.proof`, `CurveVertPointSurj.proof`, `CurveSectionQuotLocal.proof`, `CurveVertPointNagata.proof`, `CurveVertPointMultChart.proof`, `CurveVertPointLength.proof`, `regularityPointsSum_holds.proof`, `CurveEmbedOrbit.proof`, `CurveDegreeVert.proof`, `CurveBoxSmall.proof`, `CurveBoxLattice.proof`, `CurveBoxCount.proof`, `LatticeCountVolume.proof`, `MixedBoxCount.proof`, `NumberFieldBoxCount.proof_closed`, `CurveCountLower.proof`, `MoriwakiBigCurve.proof`.
  - `STATEMENT-READ`: `CurveIndexLinear.Statement`, `CurveVertIndex.Statement`, `CurveVertPointResidue.Statement`, `CurveCountLower.Statement`, `CurveBoxSmall.Statement`, `CurveBoxLattice.Statement`, `NumberFieldBoxCount.Statement`, `MoriwakiBigCurve.Statement`.

- **Findings:**
  1. **`R19.L1` proof error (line 385):** Claims *"for any other chart $c''$, $y_{k,c'_k}/y_{k,c''_k}\in B_{\mathfrak m}$, so $g_a(c')$ belongs locally to $M_{a,\mathfrak m}$"*. **False**: by `(i)`, $y_{k,c''_k}/y_{k,c'_k}\in B_{\mathfrak m}$ (with $c'$ in the denominator!), NOT $y_{k,c'_k}/y_{k,c''_k}\in B_{\mathfrak m}$, which can have a pole at $\mathfrak m$ when $y_{k,c''_k}\equiv 0\pmod{\mathfrak m}$! In Lean (`CurveIndexLinearAlt.local_gen` in `PCurveIndexLinear.lean:190-217`), for every valid chart $c''$, $y_{k,c'_k}/y_{k,c''_k}\in R_{c''}(y)$ directly as a chart generator while its inverse $y_{k,c''_k}/y_{k,c'_k}$ lies in $B_{\mathfrak m}$ by `(i)`; hence $(y_{k,c'_k}/y_{k,c''_k})^{a_k}\in B_{\mathfrak m} R_{c''}(y)$ for all $a_k\in\Z$, and clearing the $\mathfrak m$-prime denominators over the finitely many valid charts $c''$ gives $b\in B\setminus\mathfrak m$ with $b\,g_a(c')\in M_a$.
  2. **`R19.L1` proof & statement minor gaps:** Line 367 uses $y_p$ before defining $p=(k,i)$; line 381 gives no reason why $B\subseteq\cO_\Omega$ (`PCurveRingFinite.lean:35-54` chooses at each finite place $v$ a chart maximising $\abs{y_{k,i}}_v$ so $R_c(y)\subseteq\cO_v$, and `ChartLatFull` gives $\Q\cdot B=\Omega$); line 383 uses $W$ for a valuation subring right before $W$ denotes prime ideals in `R19.L2` (rename to $V$).
  3. **`R19.L2` proof error & typo (line 410):** Writes $B_{\mathfrak m}$ instead of $B_{\mathfrak m_W}$, and falsely states that for an arbitrary chart $c$ outside $W$, \cref{res:P9.S2.R19.L1}~(i) directly yields $y_p/y_{k,c_k}\in B_{\mathfrak m_W}$. In Lean (`CurveVertPointChart.proof`, `PCurveVertPointChart.lean:30-67`), `R19.L1`~(i) gives some chart $c'$ with $y_p/y_{k,c'_k}\in B_{\mathfrak m_W}$; writing $y_{k,c_k}/y_{k,c'_k}=a_k/b_k$ ($a_k,b_k\in B$, $b_k\notin\mathfrak m_W$), the chart criterion shows $a_k\notin\mathfrak m_W$ because $x_{k,c_k}\notin W$, whence $y_{k,c'_k}/y_{k,c_k}=b_k/a_k\in B_{\mathfrak m_W}$ and every $y_p/y_{k,c_k}\in B_{\mathfrak m_W}$. And in `CurveVertPointResidue.proof`, $\Theta\colon B\to\Z[x]/(W+(x_{k,c_k}-1)_k)$ is shown surjective using `R19.L1`~(i) at $\ker\Theta$, and then $\ker\Theta=\mathfrak m_W$.
  4. **`R19.L2` & `R19.L3` undefined $\deg_0$:** Lines 393, 396, 410, 419, 434 use undefined $\deg_0(W)$; replace with $\deg_\emptyset(W)$ (\cref{res:P9.S1.R03,res:P9.S1.R18}). Also replace $\mathrm{divSupp}_{\fp_y}(s)$ with $\operatorname{divSupp}(\fp_y,s)$ (\cref{res:P9.S1.R03}).
  5. **`R19.L3` proof:** Line 432 defines $r(t)$ without justifying why $t_{k,c_k}\ne 0$ on $X(\C)^{\mathrm{cone}}$ ($x_{k,c_k}\notin\fp_y$ and $\dim X_\C=0$ by \cref{res:P9.S1.R18}~(a) / `CurveDegreeVert.proof:113-120`); lines 426, 447, 457, 460 omit smallness level $\tau$; line 453 should mark $[\Lambda'_\tau:B]_{\mathrm{gen}}$ as generalised index.
  6. **`R19` statement & proof:** Line 465 uses undefined `"generically nef"`; line 467 omits subscript $1$ on $\widehat{\mathrm{vol}}$; line 473 omits `"of level \tau"` on smallness and refers to `"generic nefness"`. Note `MoriwakiBigCurve.Statement` carries `(P0 ≤ mCoordIdeal y, IsSemipositiveRel, NefOnFibres, NefOnGeneric)` while `MoriwakiBigCurve.proof` ignores them.

- **Exact fixes:** Applied across `R19.L1`--`R19` in `P9_S2_d.tex`.

---

### Unit 6: `P9.S2.R20` — Verdict: **BLOCKER**

- **Lean evidence:**
  - `PROOF-READ`: `moriwakiBig_outright`, `moriwakiBig_of_classicalTheorems`, `MoriwakiBig.of_found`, `BigLineBundleMoriwaki.of_moriwakiBig`, `big_line_implies_height_positivity`, `selfIntersection_le_volNm_of_moriwakiBig`, `NefOnGenericOfSemipos.proof`, `chartLat_le_chartLatNm`, `smallSectionCount_mono_lattice`.
  - `STATEMENT-READ`: `MoriwakiBigStatement`, `ArithmeticVolumeLowerBound`, `BirationalPullbackPushforwardFormula`, `NefOnGeneric` (`MoriwakiSt.lean:12-13`), `MoriwakiHSStatement` & `ArithmeticHilbertSamuelLowerBound` (verified outside cone / not used).

- **Findings:**
  1. **BLOCKER — Wrong definition & mathematically false claim for `NefOnGeneric` (lines 478, 490):**
     - Line 478 writes: `"(and, when D=0, assume in addition generic nefness I(W;\bar A)\ge 0 for all arithmetic curves W\subseteq X, which holds automatically when D\ge 1 by \cref{res:P9.S1.R12})"` and line 490 repeats that `NefOnGenericOfSemipos` uses $D\ge 1$.
     - **Why false:** In Lean (`MoriwakiSt.lean:12-13`), `NefOnGeneric P A` is `∀ W, IsArithVar W 2 → P ≤ W → 0 ≤ geomDeg W A 1`, meaning $\int_{W(\C)} c_1(\bar A)\ge 0$ for every **$2$-dimensional** arithmetic subvariety $W\subseteq X$ (a curve over $\Q$), NOT $I(W;\bar A)\ge 0$ for $1$-dimensional arithmetic curves $W\subseteq X$! Moreover, $I(W;\bar A)\ge 0$ for arithmetic curves does **not** hold for general relatively semipositive fibre-nef conjugation-invariant bundles when $D\ge 1$ (constant twists $\bar A(\eta)$ shift $I(W;\bar A)$ by $-\eta\deg_\C(W)$ and can be arbitrarily negative while preserving all hypotheses!). Furthermore, \cref{res:P9.S1.R12}~(c) proves `NefOnGeneric` from relative semipositivity for **all $D\ge 0$** (vacuously when $D=0$, since no $2$-dimensional prime $W$ contains $1$-dimensional $\fp_y$), so `NefOnGeneric` is completely redundant even at $D=0$.
  2. **Missing subscript $1$ & smooth-generic-fibre specialisation:** Lines 480, 483, 492 omit subscript $1$ on $\widehat{\mathrm{vol}}$ (and proof line 492 omits `"of level \tau"`); `\Lean` line 487 includes `ArithmeticVolumeLowerBound` (`SmoothGenericFibreM y`, `IsSemipositiveH (mCoordIdeal y) A`, $1\le D$) and `BigLineBundleMoriwaki.of_moriwakiBig`, whose specialisation ($\fp_0=\fp_y$ and smooth generic fibre on standard affine charts) should be noted briefly in the proof.

- **Exact fixes:** Replace the false generic-nefness parenthetical in the statement of `P9.S2.R20` with the accurate unfolding of `NefOnGeneric` ($\int_{W(\C)} c_1(\bar A)\ge 0$ for every $2$-dimensional arithmetic subvariety $W\subseteq X$, automatic from relative semipositivity for all $D\ge 0$ by \cref{res:P9.S1.R12}~(c) and vacuous for $D=0$), rewrite proof line 490 accordingly, mention `ArithmeticVolumeLowerBound`, and fix $\widehat{\mathrm{vol}}_1$ and smallness level.
