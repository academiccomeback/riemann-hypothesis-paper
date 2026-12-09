# Evidence for P9_S2_b (chunk P9_S2_b, units P9.S2.R05, P9.S2.R06, P9.S2.R07)

Output: `E:/Riemann Hypothesis/paper/tex/sections/P9_S2_b.tex` (body only; chunk 2 of 6 of Section 2 "Arithmetic Hilbert--Samuel and its consequences", beginning directly with the first helper lemma and wrapped in `\begingroup\setlength{\emergencystretch}{3em}...\endgroup`).

Build:
```
python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P9_S2_b.tex" --name P9_S2_b
```
Result: **OK, 20 pages** (planned ~24.0 pages, ceiling ~38 pages), **0 undefined control sequences**, **0 multiply defined labels**, **0 overfull boxes > 10pt (max 10pt)**, 32 undefined references (all pointing to earlier units `res:P0.S2.R01`, `res:P9.S1.R01`, `R01.L1`, `R02`, `R03`, `R05`, `R15`, `R16`, `R21`, `R23` and `res:P9.S2.R01`, `R03`, `R04`).

Evidence key: **PROOF-READ** = Lean statement and proof body read directly from source files; **STATEMENT-READ** = Lean signature/statement inspected via `rhq.py sig` (and surrounding definitions read), proof body not opened in full.

---

## Added helper lemmas (for `Split REQUIRED` units)

1. `res:P9.S2.R05.L1` (Lemma: *Two-block model and self-intersection numbers*; Lean: `TwoBlockTop.Statement`, `TwoBlockTop.proof`, `TwoBlockFnField.proof`, `CoordArithOfFnField.proof`, `MetricTransportSmooth.proof`).
2. `res:P9.S2.R05.L2` (Lemma: *Telescoping and vertical-cycle identity for nested lattices*; Lean: `TwoBlockCoeffCycle.Statement`, `TwoBlockCoeffCycle.proof`, `TwoBlockHorizDiv.proof`, `TwoBlockCycleExpand.Statement`, `TwoBlockCycleExpand.proof`, `TwoBlockChainSum.proof`).
3. `res:P9.S2.R05.L3` (Lemma: *Graded pieces of intermediate lattices and multigraded Hilbert asymptotics*; Lean: `TwoBlockPieceCycle.Statement`, `TwoBlockPieceCycle.proof`, `TwoBlockPieceIndex.proof`, `TwoBlockModuleFinite.proof`, `ModulePieceHilbert.proof`, `TwoBlockModuleCycle.proof`).
4. `res:P9.S2.R06.L1` (Lemma: *Existence of a rational projective frame and transport of Hilbert--Samuel data*; Lean: `FrameChange.Statement`, `ResChiIndex.Statement`, `RatNoetherFrame.Statement`, `HSMTransport.Statement`, `FrameChange.proof`, `RatNoetherFrame.full`, `HSMTransport.proof`, `ResChiIndex.full`).
5. `res:P9.S2.R06.L2` (Lemma: *Basepoint-freeness, degree, trace integrality, and rank asymptotics of a projective frame*; Lean: `ProjFrameBasePtFree.full`, `ProjFrameImage.full`, `ProjFrameGraphDeg.Statement`, `ProjFrameGraphDeg.proof`, `ProjDegGenDeg.Statement`, `ProjDegGenDeg.full`, `exists_indep_sections`, `secTrace_mem`, `eq_zero_of_secTrace_mul_eq_zero`, `exists_sec_eq_mul`, `finrank_sec_asymp`).
6. `res:P9.S2.R06.L3` (Lemma: *Determinant comparison and Gram sandwich for pulled-back Fubini--Study metrics*; Lean: `neg_log_det_le`, `ResChiBounds.Statement`, `ResChiBounds.proof`, `ResChiSandwich.lower`, `ResChiSandwich.upper`, `ResSym.det_resGram`, `ProjDegGenDeg.full`).
7. `res:P9.S2.R07.L1` (Lemma: *Smooth semipositive extension of the pulled-back Fubini--Study metric*; Lean: `PullFSExtension.full`, `PullFSExtension.proof`).
8. `res:P9.S2.R07.L2` (Lemma: *Top self-intersection of a pulled-back Fubini--Study metric*; Lean: `TopPullFS.Statement`, `TopPullFS.proof`, `ProjDegGenDeg.full`).

---

## P9.S2.R05 Proposition: Change of integral coordinates (change of lattice)
- **Origin / Status**: `F` / `CLASSICAL-VARIANT` (census `audit_C13#C13-R30`; `Split REQUIRED`).

### Lean declarations read
- `GroundTheory.Heights₂.Heights.HilbertSamuel.ChangeOfLattice.Statement`, `latLogIndex` (`StatementsArith.lean:123-135`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.ChangeOfLattice.proof`, `log_relIndex_cocycle`, `exists_clear_den` (`PChangeOfLattice.lean`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.ChangeOfLatticeNested.Statement` (`StatementsNestedLattice.lean`), `ChangeOfLatticeNested.proof` (`PChangeOfLatticeNested.lean`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.TwoBlockChainSum.proof` (`PTwoBlockChainSum.lean`), `StatementsTwoBlockChainSum.lean`: **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.TwoBlockStepLocal.proof` (`PTwoBlockStepLocal.lean`), `TwoBlockStepBound.proof` (`PTwoBlockStepBound.lean`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.TwoBlockTop.Statement`, `TwoBlockTop.proof` (`PTwoBlockTop.lean`), `TwoBlockModel.lean`: **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.TwoBlockCoeffCycle.proof` (`PTwoBlockCoeffCycle.lean`), `TwoBlockCycleExpand.proof` (`PTwoBlockCycleExpand.lean`), `TwoBlockCycle.lean`: **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.TwoBlockHorizDiv.proof`, `multAt_eq_of_mul` (`PTwoBlockHorizDiv.lean:18-190`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.TwoBlockPieceIndex.proof` (`PTwoBlockPieceIndex.lean`), `TwoBlockPieceCycle.proof` (`PTwoBlockPieceCycle.lean`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.TwoBlockModuleFinite.proof` (`PTwoBlockModuleFinite.lean`), `StatementsTwoBlockModuleFinite.lean`, `TwoBlockModule.lean`: **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.TwoBlockModuleCycle.proof` (`PTwoBlockModuleCycle.lean`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.ModulePieceHilbert.Statement` (`StatementsModulePieceHilbert.lean:13-24`), `ModulePieceHilbert.proof` (`PModulePieceHilbert.lean`), `exists_relFiltration`, `length_loc_rel` (`PModulePieceHilbertChain.lean:1-261`): **PROOF-READ**.
- `ReciprocityTheory.ChartRestriction.G.ArakelovGeometry.hasymp_all` (`HasympAll.lean:130-159`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.GridSum.proof` (`PGridSum.lean:73-176`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.MetricTransportSmooth.proof` (`PMetricTransportSmooth.lean:23-35`), `TwoBlockFnField.proof` (`PTwoBlockFnField.lean:47-68`), `CoordArithOfFnField.proof` (`PCoordArithOfFnField.lean:65-82`): **PROOF-READ** (upgraded during refereeing from `STATEMENT-READ`).

### Disagreements between blueprint sketch and Lean
1. **Critical sign reversal in `statement_sketch`**: The blueprint sketch wrote $\log[M_n(x):M_n(x)\cap M_n(x')] - \log[M_n(x'):M_n(x)\cap M_n(x')] = (\hat h_{x',m'}-\hat h_{x,m})n^{D+1}/(D+1)! + O(n^D)$, which has the wrong sign on the left-hand side. In Lean (`StatementsArith.lean:123-125`), `latLogIndex x x' n` is
   `Real.log ((sec ℤ x n).toAddSubgroup.relIndex (sec ℤ x' n).toAddSubgroup) - Real.log ((sec ℤ x' n).toAddSubgroup.relIndex (sec ℤ x n).toAddSubgroup)`,
   where in Mathlib `H.relIndex K = [K : H ∩ K]`. Confirmed in `PChangeOfLatticeNested.lean:48` (where `M_n(x) ≤ M_n(x')` forces `(sec ℤ x' n).relIndex (sec ℤ x n) = 1` and leaves `log[M_n(x') : M_n(x)] = (top x' m' - top x m) n^{D+1}/(D+1)! + O(n^D)`). `P9_S2_b.tex` follows Lean (`\log[M_n(x'):M_n(x)\cap M_n(x')] - \log[M_n(x):M_n(x)\cap M_n(x')]`).
2. **Range of $D$**: `ChangeOfLattice.Statement` holds for all $D \in \N$ ($D \ge 0$), not only $D \ge 1$.
3. **Metric transport hypothesis**: Lean assumes only `m' (matAct B z) = m z` for all `z`, and proves smoothness of `m'` (`MetricTransportSmooth.proof`) from smoothness of `m` and invertibility of `B`.

### Extra dependencies not listed in `deps`
In addition to `P9.S1.R21`, `P9.S1.R22`, `P9.S1.R23` (already in `deps`): uses `P0.S2.R01(4)` ($\log 0 := 0$ convention), `P9.S1.R01` (arithmetic varieties, $\Gamma$), `P9.S1.R02` (cone metrics), `P9.S1.R03` ($\operatorname{div}_\Gamma$, vertical degrees), `P9.S1.R05` ($M_n(x) = (\operatorname{span}_\Z\{x_i\})^n$), `P9.S1.R15` (dimension $D+2$ of components of $\operatorname{div}_\Gamma(s)$), and `P9.S1.R16` (multilinearity and symmetry of `geoNum`, Hilbert function $\rk M_n(x)=O(n^D)$). All are strictly earlier than `P9.S2.R05`.

### STATEMENT PASS (P9.S2.R05)
| Lean identifier | Meaning in `res:P9.S2.R05` |
|---|---|
| `IsArithVar (coordIdeal ℤ x) D` | $X = V(\fp_x) \subset \mathbb{P}^{\abs{\kappa}-1}_\Z$ arithmetic variety of dim $D+1$, $D \in \N$, $x\colon \kappa \to \Omega$ $\Z$-linearly independent |
| `IsInvMat B`, `x' = matAct B x` | $B \in \GL_\kappa(\Q)$ and $x'_i = \sum_j B_{ij} x_j$ |
| `IsSmoothMetric m`, `m' (B ·) = m ·` | $m, m'$ smooth cone metrics on $\C^\kappa \setminus \{0\}$ with $m'(Bz) = m(z)$ |
| `latLogIndex x x' n` | $\log[M_n(x'):M_n(x)\cap M_n(x')] - \log[M_n(x):M_n(x)\cap M_n(x')]$ |
| `top I x m - top I x' m'` | written cleanly as $(\hat h_{x',m'}-\hat h_{x,m})n^{D+1}/(D+1)! + O(n^D)$ |

PASS.

---

## P9.S2.R06 Proposition: Noether frames and projection bounds
- **Origin / Status**: `F` / `CLASSICAL-VARIANT` (census `audit_C13#C13-R31`; `Split REQUIRED`).

### Lean declarations read
- `GroundTheory.Heights₂.Heights.HilbertSamuel.ProjectionBounds.Statement`, `FrameChange.Statement` (`StatementsArith.lean:210-255`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.ProjectionBounds.full` (`Assembly.lean:20-25`) and `.proof` (`PProjectionBounds.lean`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.FrameChange.proof` (`PFrameChange.lean`), `RatNoetherFrame.full` (`PRatNoetherFrame.lean`), `HSMTransport.proof` (`PHSMTransport.lean`), `ResChiIndex.full` (`PResChiIndex.lean`, `ResChiIndexLattice.lean`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.ProjFrameBasePtFree.full` (`PProjFrameBasePtFree.lean`), `ProjFrameImage.full` (`PProjFrameImage.lean`), `ProjFrameGraphDeg.proof` (`PProjFrameGraphDeg.lean`), `ProjFrameFibrePt.lean`, `ProjFrameFibreDeg.lean`, `ProjDegGenDeg.full` (`ElementarySymmetric/PProjDegGenDeg.lean`): **PROOF-READ**.
- `ReciprocityTheory.ChartRestriction.G.ArakelovGeometry.exists_indep_sections`, `secTrace_mem`, `eq_zero_of_secTrace_mul_eq_zero`, `exists_sec_eq_mul`, `finrank_sec_asymp`, `exists_isDiscr` (`ProjDefs.lean`, `EqZeroOfSecTraceMulEqZero.lean`, `XZeroPowDvdOfIsHomogeneousAeval.lean`, `BasisOfLinearIndependentOfCardEqFinrank.lean`, `ChooseLePowDivFactorial.lean`, `SectionModuleEqSpanPow.lean`, `FibreSt.lean`, `FibreStE.lean`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.ResChiBounds.full` (`Assembly.lean:23`), `ResChiBounds.proof` (`PResChiBounds.lean`), `ResChiSandwich.lower` (`ResChiSandwichLower.lean`), `ResChiSandwich.upper` (`ResChiSandwichUpper.lean`), `ResSym.det_resGram` (`ResSymMeasure.lean`, `ResSymGram.lean`, `ExistsNatMulMemConeRingIntFin.lean`): **PROOF-READ**.
- `ReciprocityTheory.GeometryOfNumbersTheory.neg_log_det_le` (`HadZSt.lean`), `CSandwichStA.lean`, `CSandwichStB.lean`, `CSandwichStD.lean`, `CSandwichStE.lean`, `CSandwichStF.lean`, `MonoNormSq.lean`, `MonomSt.lean`, `SupStMonoNormSqPos.lean`, `ChiPSt.lean`: **PROOF-READ**.

### Disagreements between blueprint sketch and Lean
1. **Structure of the result**: In Lean, `FrameChange.Statement` (rational coordinate change to a projective frame plus exact index equality $\hat\chi_{\mathfrak D'}(n)-\hat\chi_{\mathfrak D}(n) = \text{latLogIndex}$) and `ProjectionBounds.Statement` (parts `(i)`–`(vii)` for an already-chosen projective frame with pulled-back Fubini--Study metric) are two separate statements; `P9_S2_b.tex` combines them into parts `(a)` and `(b)` of `res:P9.S2.R06` with `res:P9.S2.R06.L1` supplying `FrameChange` in full.
2. **Exact `FrameChange` index identity**: The sketch omitted the index formula linking $\hat\chi_{\mathfrak D'}(n)$ and $\hat\chi_{\mathfrak D}(n)$; in Lean (`ResChiIndex.full`) this is an exact equality for every $n \ge 0$, using `log_relIndex_cocycle`.
3. **Formulation of `(b)(v)` and `(b)(vi)`**: In Lean (`StatementsArith.lean:231-237`), `(v)` takes any homogeneous $f \in \Z[X_i]$ of degree $n$ and $g \in \Z[Y_0,\dots,Y_D]$ of degree $n+k$ with $g(x\circ e) = \operatorname{Tr}_{n+k}(f(x) E_l(x))$, and relates the sup norms on $X(\C)^{\mathrm{cone}}$ and $\C^{D+1}\setminus\{0\}$; `(vi)` uses the linear combinations $\sum_{l=1}^r Q_l(X\circ e)E_l(X)$ for $n \ge k$ with sum bound $C\sum_{l=1}^r c_l$; `(vii)` holds for all $n \ge k+1$.
4. **Dimension hypothesis**: `FrameChange.Statement` and `ProjectionBounds.Statement` assume `HSMDatum D Ω κ`, which includes `one_le : 1 ≤ D`.

### Extra dependencies not listed in `deps`
The `results_part9.jsonl` entry lists only `["P9.S1.R01", "P9.S1.R02"]`. The Lean proof of `P9.S2.R06` (`Assembly.lean:23`, `ResChiBounds.proof`, `ResChiSandwichUpper.lean`) additionally uses:
- **`P9.S2.R04`** (`ResolutionSupBound.full`), invoked directly in `ResChiBounds.proof` for the upper bound in `ResChiSandwich.upper`. (This unit precedes `P9.S2.R06` in file order, so topological ordering holds, but `P9.S2.R04` is missing from `P9.S2.R06.deps` in `results_part9.jsonl` — flagged per rule W8.)
- **`P9.S2.R01`** (`HSMDatum`, `resChi`, `chiP`), **`P9.S1.R05`** (`M_n`), **`P9.S1.R16`** (`genDeg` and Hilbert polynomial of $X_\Q$), **`P9.S1.R21`** (intersection numbers in `ProjFrameGraphDeg`), and **`P9.S1.R23`** (projection formula in `ProjDegGenDeg`).

### STATEMENT PASS (P9.S2.R06)
| Lean identifier | Meaning in `res:P9.S2.R06` |
|---|---|
| `HSMDatum D Ω κ` | one-block Hilbert--Samuel datum $\mathfrak D=(x,m,\fp_0,J,R,dV)$ of dimension $D+1$ ($D\ge 1$) |
| `FrameChange.Statement` | part (a): $B\in\GL_\kappa(\Q)$, transported $\mathfrak D'$, injective $e\colon\{0,\dots,D\}\to\kappa$ forming a projective frame ($\fp_{x'\circ e}=(0)$ and integrality of $x'_i T$ over $\Z[(x'\circ e)T]$), and $\hat\chi_{\mathfrak D'}(n)-\hat\chi_{\mathfrak D}(n)=\log[M_n(x'):M_n(x)\cap M_n(x')]-\log[M_n(x):M_n(x)\cap M_n(x')]$ |
| `IsProjFrame x e`, `IsPullFS x e m` | $e$ is a projective frame for $x$, and $m(z)=(\sum_{j=0}^D\abs{z_{e(j)}}^2)^{1/2}$ on $X(\C)^{\mathrm{cone}}$ |
| `genDeg x` (`r`) | generic algebraic degree $\deg(X_\Q)$ |
| `ProjectionBounds.Statement` clauses (1)–(7) | part (b)(i)–(vii): $k\in\N$, degree-$k$ forms $E_1,\dots,E_r\in\Z[X_i]$, $C\ge 0$, $\Q(x\circ e)$-independence, $\operatorname{Tr}_{n+k}$-integrality, trace non-degeneracy, rank asymptotic $\abs{\rk_\Z M_n(x)-rn^D/D!}\le C(n+1)^{D-1}$, sup-norm trace bound $\le Cc$, sup-norm representation bound $\le C\sum c_l$, and `resChi` sandwich $r\chi_{\mathbb P}(D,n-k)-Cn^D\log(n+1)\le\hat\chi_{\mathfrak D}(n)\le r\chi_{\mathbb P}(D,n+k)+Cn^D\log(n+1)$ for $n\ge k+1$ |

PASS.

---

## P9.S2.R07 Proposition: Reduction of the defect to projective space
- **Origin / Status**: `F` / `NOVEL` (census `audit_C13#C13-R32`).

### Lean declarations read
- `GroundTheory.Heights₂.Heights.HilbertSamuel.ReductionToProjective.Statement`, `PullFSExtension.Statement`, `TopPullFS.Statement`, `MetricToFS.Statement`, `TheoremHSM.Statement` (`StatementsArith.lean:256-315`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.ReductionToProjective.proof` (`PReductionToProjective.lean`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.PullFSExtension.full` (`Assembly.lean:25`), `PullFSExtension.proof` (`PPullFSExtension.lean`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.TopPullFS.proof` (`PTopPullFS.lean`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.MetricToFS.proof` (`PMetricToFS.lean`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.DefectMetricChange.Statement` (`StatementsDefectMetricChange.lean:18-26`), `DefectMetricChange.proof` (`PDefectMetricChange.lean:14-79`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.GenDegMatAct.proof` (`PGenDegMatAct.lean:1-175`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.TheoremHSM.of_open` (`AssemblyConditional.lean:72-120`): **PROOF-READ** (opened lines 1-120).
- `ReciprocityTheory.GeometryOfNumbersTheory.exists_chiP_succ_sub_le` (`ChiPSt.lean:404-481`): **PROOF-READ**.

### Disagreements between blueprint sketch and Lean
None in substance: part (i) of `res:P9.S2.R07` states `ReductionToProjective.Statement` ($O(n^D\log(n+1))$ error for pulled-back Fubini--Study metrics on a projective frame), and part (ii) states `MetricToFS.Statement` ($o(n^{D+1})$ error for an arbitrary one-block `HSMDatum`, which implies `TheoremHSM.Statement` conditional on `HilbertSamuelProjective.Statement` as in `TheoremHSM.of_open`). Note `HSMDatum` enforces $D \ge 1$.

### Extra dependencies not listed in `deps`
In addition to `P9.S1.R23`, `P9.S2.R03`, `P9.S2.R05`, `P9.S2.R06` (in `deps`): uses `P9.S1.R02` (semipositivity of Fubini--Study in all ambient directions in `res:P9.S2.R07.L1`), `P9.S1.R21` (arithmetic intersection system $I$), and `P9.S2.R01` (one-block `HSMDatum`, $\delta_{X,m}$, $\hat h_D$, $\chi_{\mathbb P}$). All precede `P9.S2.R07`.

### STATEMENT PASS (P9.S2.R07)
| Lean identifier | Meaning in `res:P9.S2.R07` |
|---|---|
| `ReductionToProjective.Statement` | part (i): for a one-block `HSMDatum` ($D\ge 1$), projective frame $e$ with $m=\norm{\cdot\circ e}_2$ on $X(\C)^{\mathrm{cone}}$, and intersection system $I$, $\delta_{X,m}(n)-\deg(X_\Q)\,\delta_{\mathbb P^D,\mathrm{FS}}(n)=O(n^D\log(n+1))$ |
| `MetricToFS.Statement` | part (ii): for any one-block `HSMDatum` ($D\ge 1$) and intersection system $I$, $\delta_{X,m}(n)-\deg(X_\Q)\,\delta_{\mathbb P^D,\mathrm{FS}}(n)=o(n^{D+1})$ |
| `TheoremHSM.of_open` | noted at the end of the proof (`reach=0`, outside the cone): part (ii) reduces the one-block arithmetic Hilbert--Samuel asymptotic $\delta_{X,m}(n)=o(n^{D+1})$ to $\delta_{\mathbb P^D,\mathrm{FS}}(n)=o(n^{D+1})$ |

PASS.

---

## DELEGATED TO THE FORMALIZATION (16 distinct pointers, `\LeanRef`)

1. `GroundTheory.Heights₂.Heights.HilbertSamuel.MetricTransportSmooth.proof` (`PMetricTransportSmooth.lean:23-35`): **PROOF-READ**; pullback of a smooth function by an invertible linear map $B \in \GL_\kappa(\Q)$ is smooth.
2. `GroundTheory.Heights₂.Heights.HilbertSamuel.TwoBlockFnField.proof` (`PTwoBlockFnField.lean:47-68`): **PROOF-READ**; elementary rational-function identity $\Q(x,x') = \Q(x) = \Q(x')$ for $x'=Bx$.
3. `GroundTheory.Heights₂.Heights.HilbertSamuel.CoordArithOfFnField.proof` (`PCoordArithOfFnField.lean:65-82`): **PROOF-READ**; Krull dimension formula $\dim(\Z[X]/\fp) = |K| + 1 + \operatorname{tr.deg}_\Q \Q(\text{generic point})$ identifying arithmetic varieties from their function field transcendence degree.
4. `GroundTheory.Heights₂.Heights.HilbertSamuel.TwoBlockHorizDiv.multAt_eq_of_mul` (`PTwoBlockHorizDiv.lean:45-58`): **PROOF-READ**; localisation isomorphism $(R/J_1)_W \cong (R/(J_1+J_2))_W \cong (R/J_2)_W$ and equality of lengths when elements outside $W$ multiply each ideal into the other.
5. `GroundTheory.Heights₂.Heights.HilbertSamuel.exists_relFiltration` (`PModulePieceHilbertChain.lean:78-107`): **PROOF-READ**; standard Noetherian prime filtration between multihomogeneous ideals $J_2 \subseteq J_1$ obtained by taking maximal colon ideals $(F:f)$.
6. `GroundTheory.Heights₂.Heights.HilbertSamuel.length_loc_rel` (`PModulePieceHilbertChain.lean:235-261`): **PROOF-READ**; induction on filtration length computing the localisation length difference $\len((R/J_2)_W) - \len((R/J_1)_W)$ as the number of steps with prime factor $W$.
7. `ReciprocityTheory.ChartRestriction.G.ArakelovGeometry.hasymp_all` (`HasympAll.lean:130-159`): **PROOF-READ**; inductive proof of the multigraded Hilbert--Samuel asymptotic for homogeneous prime quotients over $\F_p$ from hyperplane cutting and symmetry of `geoNum`.
8. `GroundTheory.Heights₂.Heights.HilbertSamuel.GridSum.proof` (`PGridSum.lean:73-176`): **PROOF-READ**; elementary binomial-coefficient sandwich and Chu--Vandermonde summation showing $\sum_{b=0}^{n-1} \frac{(n-1-b)^i b^{D-i}}{i!(D-i)!} = \frac{n^{D+1}}{(D+1)!} + O(n^D)$.
9. `GroundTheory.Heights₂.Heights.HilbertSamuel.ChangeOfLattice.log_relIndex_cocycle` (`PChangeOfLattice.lean:153-169`): **PROOF-READ** (cited twice, in `R05` and `R06.L1`); multiplicativity of subgroup relative indices for $M \subseteq L \cap L'$ giving $\log[L':L\cap L']-\log[L:L\cap L']=\log[L':M]-\log[L:M]$.
10. `GroundTheory.Heights₂.Heights.HilbertSamuel.ProjFrameGraphDeg.proof` (`PProjFrameGraphDeg.lean:13-28`): **PROOF-READ**; unfolding the graph generic fibre degree to equate it with $[\Q(x):\Q(x\circ e)]$.
11. `GroundTheory.Heights₂.Heights.HilbertSamuel.ResSym.det_resGram` (`ResSymGram.lean:253-271`): **PROOF-READ**; identification of the real conjugation-symmetrised Gram determinant $\det\mathrm{Gram}_{\mathfrak D,n}(b)$ with the $L^2(\mu_{\mathrm{sym}})$ hermitian Gram determinant on $X(\C)^{\mathrm{cone}}$.
12. `ReciprocityTheory.GeometryOfNumbersTheory.sum_mono_sq_div` (`SupStMonoNormSqPos.lean:38-43`): **PROOF-READ**; multinomial identity $\sum_{\abs{\alpha}=N}\mu(\alpha)^{-1}\abs{t^\alpha}^2 = \binom{N+D}{D}\norm{t}_2^{2N}$.
13. `ReciprocityTheory.GeometryOfNumbersTheory.chiP_succ_sub_nonneg` (`ChiPSt.lean:279-288`): **PROOF-READ**; elementary non-negativity $\chi_{\mathbb P}(D, N+1) - \chi_{\mathbb P}(D, N) \ge 0$ from $0 < \mu(\alpha) \le 1$ and $\mu(\alpha + e_0) \le \mu(\alpha)$.
14. `ReciprocityTheory.ChartRestriction.G.ArakelovGeometry.exists_isDiscr` (`FibreSt.lean:69-131`): **PROOF-READ**; standard algebraic expression of the field trace $\operatorname{Tr}_{\Q(x)/\Q(x\circ e)}$ as a sum over the $r$ fibre points away from the discriminant locus $\{\Delta = 0\}$.
15. `ReciprocityTheory.GeometryOfNumbersTheory.exists_chiP_succ_sub_le` (`ChiPSt.lean:404-481`): **PROOF-READ**; elementary bound $\chi_{\mathbb P}(D, n+1) - \chi_{\mathbb P}(D, n) \le C n^D\log(n+1)$ from splitting $\abs{\beta}=n+1$ into $\beta_0 \ge 1$ and $\beta_0 = 0$.
16. `GroundTheory.Heights₂.Heights.HilbertSamuel.GenDegMatAct.proof` (`PGenDegMatAct.lean:163-172`): **PROOF-READ**; invariance of the Hilbert function and hence generic degree $\deg(X_\Q)$ under an invertible linear change of coordinates $B \in \GL_\kappa(\Q)$.

---

## Ledger (real arguments not reconstructed)
None (all real arguments reconstructed).


---

## REVIEW RESPONSES

All issues raised in `E:/Riemann Hypothesis/paper/tex/reviews/P9_S2_b.review.md` were addressed in `P9_S2_b.tex` and this evidence file:

1. **Statements & `\Lean` first roots aligned to Lean**:
   - `res:P9.S2.R05.L1` and `res:P9.S2.R05`: relaxed redundant smoothness assumption on $m'$ and explicit `Nonempty κ` assumption so hypotheses match `TwoBlockTop.Statement` and `ChangeOfLattice.Statement`; recalled $\hat h_{x,m}:=I(X;\bar{\mathcal O}(1)_m^{D+1})$ in `res:P9.S2.R05`.
   - `res:P9.S2.R05.L2` and `res:P9.S2.R05.L3`: placed `TwoBlockCoeffCycle.Statement` (plus `TwoBlockCycleExpand.Statement`, `TwoBlockChainSum.proof`) and `TwoBlockPieceCycle.Statement` first on their `\Lean` lines (rule W1), noted $x_c\ne0$ from $\Z$-linear independence in `R05.L2`, and clarified the $D=0$ interpretation $C(a+b+1)^D/(a+b+1)$ in `R05.L3`.
   - `res:P9.S2.R06.L1`: added `ResChiIndex.Statement`, `RatNoetherFrame.Statement`, and `HSMTransport.Statement` alongside `FrameChange.Statement`, noting how the exact identity \eqref{eq:P9S2-resChiIndex} implies the `=o(n^{D+1})` asymptotic of `FrameChange.Statement`.
   - `res:P9.S2.R06.L2`: added `ProjFrameGraphDeg.Statement` and `ProjDegGenDeg.Statement` to `\Lean`.
   - `res:P9.S2.R06.L3`: changed $r'\le r$ in part `(a)` from positive integers to non-negative integers ($0\le r'\le r$, matching `neg_log_det_le`); added `ResChiBounds.Statement` and `ProjDegGenDeg.full` in `(b)` and wrote $r=\deg(X_\Q)=[\Q(x):\Q(x\circ e)]$.
   - `res:P9.S2.R06`: added `FrameChange.Statement` (for part `(a)`) and `ProjDegGenDeg.full` to `\Lean`, wrote $r=\deg(X_\Q)=[\Q(x):\Q(x\circ e)]$, and defined $\norm{\cdot}_{\bar A^n}$ and $\norm{\cdot}_{\mathrm{FS}^N}$ inline in part `(b)`.
   - `res:P9.S2.R07.L1`: aligned hypotheses to `PullFSExtension.Statement` ($D\in\N$, `IsProjFrame x e`, noting the arithmetic-variety case as an instance).
   - `res:P9.S2.R07.L2`: aligned hypotheses to `TopPullFS.Statement` ($D\in\N$, `IsArithVar`, no `LinearIndependent ℤ x`), stated $\hat h_{x,m}=[\Q(x):\Q(x\circ e)]\,\hat h_D=\deg(X_\Q)\,\hat h_D$, and added `ProjDegGenDeg.full` to `\Lean`.
   - `res:P9.S2.R07`: wrote $r:=[\Q(x):\Q(x\circ e)]=\deg(X_\Q)$ in `(i)` and added `ProjDegGenDeg.full` to `\Lean`; noted that `TheoremHSM.of_open` (`reach=0`, outside the cone) packages this reduction with `HilbertSamuelProjective` into `TheoremHSM` (proved later).
2. **Proof & cross-reference fixes**:
   - `res:P9.S2.R05.L2`: replaced the false `\cref{res:P9.S1.R04}` reference for $\log 0 := 0$ with `\cref{res:P0.S2.R01}~(4)` (and in the extra-dependencies list above), noting $z_{0,c}=0 \implies s_{\mathrm{num}}(z)=0$ and measure zero of $\{z_{0,c}=0\}$.
   - `res:P9.S2.R05.L3`: fixed `1<D+3` to `1<D+2`, added the shift step $(\mathbf a+\mathbf 1-\mathbf c_r)\to\mathbf a$ (`appr_shift`), and explained why horizontal primes drop out of \eqref{eq:P9S2-hilbpiece} via $N_{\mathrm{den}}\notin W \implies m_W(J_2)=m_W(J_1)$ (plus Lean's $\log p_W=\log 0:=0$, \cref{res:P0.S2.R01}~(4)).
   - `res:P9.S2.R06.L1`: fixed $B'\in\GL_\kappa(\Q)$ conjugation commutativity, replaced unintroduced `\mathrm{levi}_z` with `\mathrm{Levi}(\log m')_z(w)` (`\cref{res:P9.S1.R02}~(c)`), and clarified vanishing of $b'_k(Bx)-\sum_l T_{kl} b_l(x)$ on $X(\C)^{\mathrm{cone}}$ via homogeneity and vanishing at $x$.
   - `res:P9.S2.R06.L2`: removed redundant `(if D\ge 1)` and noted UFD coprimality of $Y_0,Y_1$.
   - `res:P9.S2.R06.L3`: replaced the inaccurate description of $\operatorname{norm}(z)$ ("first non-zero coordinate $1$") with Lean's actual `ResSym.normPt` definition using $k(z)=\min\{k\le\abs{\kappa} : \forall j\ge k,\,z_j\ne0\}$ (`ResSymMeasure.lean:24-38`), justified $(r_n-r')\log\lambda\le r_n\log\lambda$ from $\lambda\ge 1$ and $r'\ge 0$, cited `\cref{res:P9.S2.R04}~(b)` precisely, and noted integral representatives $F_j\in\Z[X_i]$ and denominator-clearing for $\Q$-injectivity of $M_{\mathrm{tr}}$.
   - `res:P9.S2.R06`: explained why $x_{e(0)}^{k_\chi}\in\Omega^\times$ preserves $\Q(x\circ e)$-linear independence and why $X(\C)^{\mathrm{cone}}\ne\emptyset$ (and $\C^{D+1}\setminus\{0\}\ne\emptyset$) forces $c\ge 0$ in `(v)` and $c_l\ge 0$ in `(vi)`.
   - `res:P9.S2.R07.L1`: replaced the inaccurate citation to `R06.L2(i)` for non-emptiness with the empty/non-empty case split matching `PPullFSExtension.lean:232-238`.
   - `res:P9.S2.R07.L2`: unified `\cO` to `\mathcal O` and invoked the change-of-model projection formula `\cref{res:P9.S1.R23}~(b)` directly.
   - `res:P9.S2.R07`: added the explicit $(n+j)^D\log(n+j+1)\le 2^{D+1}n^D\log(n+1)$ estimate for $j\le k\le n$ in `(i)`, and specified `\cref{res:P9.S2.R03}~(b)` in `(ii)`.
3. **Evidence audit completed**: upgraded `MetricTransportSmooth.proof`, `TwoBlockFnField.proof`, and `CoordArithOfFnField.proof` from `STATEMENT-READ` to `PROOF-READ` (all 16 `\LeanRef` targets are now `PROOF-READ`).

## AUDIT REPAIR (job R1_P9_S2_b+2, 2026-12-02)

### res:P9.S2.R07.L2 (Top self-intersection of a pulled-back Fubini--Study metric)

Trigger: statement audit `reviews/audit_FA9_01.md` (WRONG; the parenthetical "forcing $D\ge1$" was removed, so $D=0$ and non-independent $x$ are allowed). The old proof cited `res:P9.S2.R06.L2`(i), stated only for $\Z$-linearly independent $x$ and $D\ge1$.

Lean declarations read:
- `GroundTheory.Heights₂.Heights.HilbertSamuel.TopPullFS.Statement` STATEMENT-READ; `TopPullFS.proof` PROOF-READ (inputs: `ChangeOfModelStatement`, `ProjFrameBasePtFree`, `ProjFrameImage`, `ProjFrameGraphDeg`; no $D\ge1$, no linear independence).
- `…HilbertSamuel.ProjFrameBasePtFree.Statement` STATEMENT-READ; `ProjFrameBasePtFree.proof`, `.pow_mem`, `.rename_mem_span`, `.linForm_projMat` PROOF-READ.
- `…HilbertSamuel.ProjFrameImage.Statement` STATEMENT-READ; `ProjFrameImage.proof`, `.coneEval_graphMap` PROOF-READ.
- `…HilbertSamuel.ProjFrameGraphDeg.Statement` STATEMENT-READ; `ProjFrameGraphDeg.proof` PROOF-READ; `ProjFrameFibrePt.Statement`, `ProjFrameFibreDeg.Statement` STATEMENT-READ; `ProjFrameFibreDeg.proof` PROOF-READ.
- `…HilbertSamuel.ProjDegGenDeg.Statement` STATEMENT-READ; `HilbertSamuel.ProjDegGenDeg.proof`, `Swarm.ProjDegGenDeg.proof`, `ProjDegGenDeg.full` PROOF-READ; `RankOfSections.Statement` STATEMENT-READ.
- `ReciprocityTheory.ChartRestriction.G.ArakelovGeometry.finrank_sec_asymp`, `le_finrank_sec`, `finrank_sec_le`, `secTrace_mem` PROOF-READ; `TraceNormBounds.trace_mem_sec`, `TraceNormBounds.X_zero_pow_dvd_of_isHomogeneous_aeval`, `TraceNormBounds.mem_sec_of_charts` PROOF-READ (the case $D=0$ is the `rcases Nat.eq_zero_or_pos D` branch); `exists_indep_sections`, `eq_zero_of_secTrace_mul_eq_zero` STATEMENT-READ; definitions `IsProjFrame`, `fnField`, `projDeg` read.

Paper results now cited (printed statements read): `res:P9.S1.R23` (a) last clause and (b); `res:P9.S1.R23.L1` (block map); `res:P9.S1.R23.L2` (generic-fibre datum); `res:P9.S1.R23.L3` (a), (b) (graph ideal, base-point freeness); `res:P9.S1.R16` (a); `res:P9.S1.R01` (c) (multi-block $\fp_y$); `res:P9.S1.R02` (a) (Fubini--Study bundle); `res:P9.S2.R06.L1` (i)--(ii) (frame definition).

What was added: the proof was rewritten in five steps that use only the two frame properties. Step 1: homogeneous integral equation $F_i\in\fp_x$, hence $X_i^N\in\fp_x+(X_{e(0)},\dots,X_{e(D)})$ (base-point freeness in the sense of R23.L3(b)). Step 2: $\Q(x)/\Q(x\circ e)$ finite, basis $\varepsilon_l\in M_{k_0}(x)$. Step 3: the graph ideal equals $\fp_{(x,x\circ e)}$ (injectivity of $T_1\mapsto S$, $T_2\mapsto ST$); image $\pi_2^{-1}(\Gamma)=(0)$, so $X_2=\mathbb P^D_\Z$ is an arithmetic variety of dimension $D+1$ (also for $D=0$); an explicit generic-fibre datum; its degree is $[\Phi_{\mathrm{blk}}(x,x\circ e):\Phi_{\mathrm{blk}}(x\circ e)]=r$ by the coordinate clause of R23(a). Step 4: R23(b) gives $\hat h_{x,m}=r\hat h_D$. Step 5: $r=\deg(X_\Q)$ via trace integrality (with the $D=0$ case written separately), the injections $\alpha_n,\beta_n$, rank sandwich $r\binom{n-k_0+D}{D}\le\rk M_n(x)\le r\binom{n+k_0+D}{D}$, and comparison with the Hilbert polynomial (R16(a)). Classical inputs cited: Atiyah--Macdonald Prop. 5.15; Lang, Algebra VI §5; Hilbert--Serre. The Ledger remark `rem:P9.S2.R07.L2.ledger` was deleted (no other file references it).

Difference from the formalization (route, not content): Lean proves the generic fibre degree through `ProjFrameFibrePt`/`ProjFrameFibreDeg` (chart rank of the fibre ideal, `RatioFieldDeg`, `TranscRatioDeg`); the paper uses the coordinate formula of R23(a) after identifying the graph ideal with the coordinate ideal of $(x,x\circ e)$.

What remains: nothing for the proof. One editorial point for the statement owner (statement not changed, per the job rules): the closing parenthetical of the statement, "(by \cref{res:P9.S2.R06.L2}(i))", points to a result stated only for $D\ge1$ and $\Z$-independent $x$; Step 5 of the proof now proves the identity $r=\deg(X_\Q)$ in the generality of R07.L2 and says so. A future statement pass may replace that parenthetical by "(see Step 5 of the proof)".

Build: `build_section.py … P9_S2_b.tex --name P9_S2_b_rep`: OK, 22 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt, 41 undefined references (all to results of other files).
