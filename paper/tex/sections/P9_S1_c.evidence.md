# P9_S1_c evidence (chunk P9_S1_c: Part IX, Section 1, units P9.S1.R12, R22, R23, R24, R25)

Output: `E:/Riemann Hypothesis/paper/tex/sections/P9_S1_c.tex` (body only; chunk 3 of 3 of Section 1 "Arithmetic intersection numbers in the form used", no `\section` header).

Build (after referee repair):
`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P9_S1_c.tex" --name P9_S1_c`
-> `OK  P9_S1_c  pages=21` (planned ~11.9 pages; ceiling ~19 pages, expanded cleanly to 21 pages to eliminate all blocks/omitted arguments and resolve all >10pt overfull boxes); undefined control sequences: `0`; multiply defined labels: `0`; overfull boxes > 10pt: `0` (`max 5pt`).
All `66` undefined references (`16` unique targets) point to other sections of the paper (`res:P9.S1.R01`, `res:P9.S1.R01.L1`, `res:P9.S1.R02`, `res:P9.S1.R02.L1`, `res:P9.S1.R03`, `res:P9.S1.R04`, `res:P9.S1.R06`–`R08`, `R14` from `P9_S1_a.tex`; `res:P9.S1.R15`, `R16`, `R18`, `R20`, `R21` from `P9_S1_b.tex`; and `res:A.9.5` from `P15_S9.tex`). Zero undefined internal references.

Evidence key:
- `PROOF-READ`: Lean declaration signature AND full proof body / definition body read directly.
- `STATEMENT-READ`: Lean signature (and unfolded structure/predicate definitions) read directly; proof body not read in full.

---

## Added helper results (TRACING QUEUE on P9.S1.R23 and P9.S1.R24)
- `res:P9.S1.R23.L1` (Lemma: Contraction vanishing for purely pulled-back bundles; Origin F) — reconstructs `GroundTheory.Heights₂.Heights.Targets.Contract.of_found` / `ReciprocityTheory.ChartRestriction.G.AI.I4.ContractStatement` (along with `RatioAlgDep.proof`, `pointFormRank_holds.proof`, `pointFormEuler_holds.proof`, and `ProjectivePointVertical.proof`).
- `res:P9.S1.R23.L2` (Lemma: Equidimensional pushforward of intersection numbers and cycles; Origin F) — covers `GroundTheory.Heights₂.Heights.Inter.PushforwardArithIntersection.proof`, `IntersectionWithSection.proof`, `ArithmeticIntersectionIntegral.proof`, `ArithmeticIntersectionCycle.proof`, `ArithmeticIntersectionHorizontal.proof`, `ArithmeticIntersectionVertical.proof`, `PFCoord.of_found`, `ChartRankAdjoin.proof`, `GenFibreChartDeg.proof`, `CoordFibreDeg.proof`, and `CoordRatioDeg.proof`, paired with `res:P9.S1.R23.L2.ledger`.
- `res:P9.S1.R23.L3` (Lemma: Graph variety and graph isometry; Origin F) — covers `GlobalTheory.CompanionTheory.Ar.Giv.graphIdeal_isArithVar`, `GrDeg.graph_generic_fibre_ptDeg`, `GlobalTheory.T.graph_statement_holds`, and `GroundTheory.Heights₂.Heights.HilbertSamuel.GraphIsometric.proof`.
- `res:P9.S1.R24.L1` (Lemma: Pointwise vanishing of mixed Monge--Ampère densities of excess pulled-back forms; Origin F) — reconstructs `PFIntZero.proof`, `eulerDirs_finrank`, `mixedDisc_eq_zero_of_ker`, and `PFIntZero.maDensity_eq_zero`.
- `res:P9.S1.R24.L2` (Lemma: Mixed vanishing over a field; Origin F) — reconstructs `GroundTheory.Heights₂.Heights.Targets.contractMixedField` (`ContractMixedField.intNum_eq_zero` and `ContractMixedField.component`).

---

## Per-unit evidence and statement pass

### P9.S1.R12 (Proposition: The top Chern integral is the algebraic degree and is conserved in fibres; Origin F, Mode prove, Ready A)
- `PROOF-READ`:
  - `GroundTheory/HeightsAndTheta/Heights/Intersections/ConservationDegreeFormOfExistence.lean`: `Conservation.statement_holds`
  - `GroundTheory/HeightsAndTheta/Heights/OrbitLimits/PFibreDegreeSum.lean`: `FibreDegreeSum.proof`
  - `GroundTheory/HeightsAndTheta/Heights/HilbertSamuel/PGenDegGeomDeg.lean` (via `helpers_src.txt`): `GenDegGeomDeg.proof`
  - `GroundTheory/HeightsAndTheta/Heights/HilbertSamuel/PNefOnGenericOfSemipos.lean`: `NefOnGenericOfSemipos.proof`
  - `GroundTheory/HeightsAndTheta/Heights/Intersections/PConsequences.lean`: `InductiveIntersectionFormula.proof`
- `STATEMENT-READ`:
  - `GlobalTheory.CompanionTheory.Ar.Giv.degree_of_system`, `ReciprocityTheory.ChartRestriction.G.Geo.DegreeStatement`, `GroundTheory.Heights₂.Heights.Inter.DegreeGeneric.Statement`, `GlobalTheory.CompanionTheory.Ar.Giv.degreeGeneric_of_degree`, `ReciprocityTheory.ChartRestriction.G.AI.I2.ConservationStatement`, `ReciprocityTheory.ChartRestriction.G.Geo.maDensity_one`.
- Route:
  - `(a)` Conservation in special fibres via `R21`~(iii) applied to the constant bundle $\bar B_p=(0,p)$ with sections $s=p$ (all components of $\operatorname{div}_X(p)$ are vertical of characteristic $p$, archimedean integral vanishes) and $s=1$ ($\operatorname{div}_X(1)=\emptyset$, $\log\norm{1}_{\bar B_p}=-\log p$).
  - `(b)` Generic degree equality proved directly by localising at $p$, comparing $I_\Q$ and $\sum_{V\in\operatorname{div}_X(p)}\mathsf m_V(p)\deg(V)$ via Snapper polynomial invariance over $\operatorname{Spec}\Z_{(p)}$ (`FibreDegreeSum.proof`), then combining with `(a)` (`GenDegGeomDeg.proof`, `DegreeGeneric.Statement`).
  - `(c)` Non-negativity on $2$-dimensional subvarieties (`dim_C = 1`) via relative semipositivity differentiation along a local holomorphic sheet $\gamma$, pullback of Levi form (`R02.L1`), and $\mathrm{MA}(\varphi)=\frac{2}{\pi}\mathrm{Levi}(\varphi)(1)$ (`maDensity_one`).
- Disagreements (sketch vs Lean):
  1. `results_part9.jsonl` lists `ReciprocityTheory.ChartRestriction.G.AI.I4.GenDegStatement` in `lean_roots` of `P9.S1.R12`. Inspecting `ContractMixedFieldStatement.lean` shows `GenDegStatement` is actually the coordinate-free *projection formula* (`I K' ι' P' d L' = J (fibreIdeal κ G) 0 Fin.elim0 * I K ι (imageZ v P') d L`), which belongs to `P9.S1.R23` (`GlobalTheory.T.generic_degree_of_arith_system` / `PFCoord`). The actual generic algebraic degree theorem of `R12` is `GroundTheory.Heights₂.Heights.Inter.DegreeGeneric.Statement` (`degreeGeneric_of_degree` and `GenDegGeomDeg.proof`), so `\Lean{...}` replaces `AI.I4.GenDegStatement` with `GroundTheory.Heights₂.Heights.Inter.DegreeGeneric.Statement`.
- Extra deps used beyond `results_part9.jsonl`: `P9.S1.R02.L1`, `P9.S1.R06`, `P9.S1.R16`, `P9.S1.R20` (`P9.S1.R01`–`R04`, `R21` are in `deps`).
- STATEMENT PASS: Checked against `DegreeStatement`, `ConservationStatement`, `DegreeGeneric.Statement`, and `NefOnGenericOfSemipos.Statement`. Unfolds `IsArithVar`, `IsSmoothHerm`, `IsSemipositiveRel`, `intNum`, `geomDeg`. PASS.

### P9.S1.R22 (Proposition: Calculus of the intersection numbers; Origin F (Mode reduced directly in multiprojective framework), Ready B)
- `PROOF-READ`:
  - `GroundTheory/HeightsAndTheta/Heights/Intersections/PConsequences.lean`: `RatR.proof`, `InductiveIntersectionFormula.proof`
  - `GroundTheory/HeightsAndTheta/Heights/HeightKernels/PTelescope.lean`: `Telescope.proof`
  - `GroundTheory/HeightsAndTheta/Heights/HilbertSamuel/PTopConstantTwist.lean`: `TopConstantTwist.proof`
  - `GroundTheory/HeightsAndTheta/Heights/HilbertSamuel/PIsomInvariance.lean`: `IsomInvariance.snoc_eq`, `IsomInvariance.proof`
  - `GroundTheory/HeightsAndTheta/Heights/HilbertSamuel/PZCombExpand.lean` & `PZCombLimit.lean`: `ZCombExpand.proof`, `ZCombLimit.proof`
- `STATEMENT-READ`:
  - `ReciprocityTheory.ChartRestriction.G.AI.I2.{RatRStatement, MetricChangeStatement, TelescopeStatement, ConservationStatement, MetricLocalStatement, VerticalStatement}`, `GroundTheory.Heights₂.Heights.Inter.ae_eval_ne_zero`, `ReciprocityTheory.ChartRestriction.G.Geo.{metricChange, ptsLocal}`, `GroundTheory.Heights₂.Heights.ForSecondHalf.MetricLocal.full`, `GroundTheory.Heights₂.Heights.HilbertSamuel.ConstantShift.{ptsIntegral_add_const, full, proof}`, `ShiftIntersectionPolynomial.{full, proof}`, `ZCombExpand.full`, `ZCombLimit.full`.
- Route: Proved directly in the multiprojective framework of `R21` (with cross-reference to `res:A.9.5`~(a)): `(a)` by twisting with $\bar B=\overline{\mathcal O}(\beta)_{\mathrm{FS}}$; `(b)` via $\bar W_u=(0,e^{-u})$ and telescoping (`Telescope.proof`, `ConstantShift`, `TopConstantTwist`, and `R12`~(a)); `(c)` by induction on $\dim X$ and local equality of potentials on sheets (`MetricLocal`); `(d)` via rational-section reduction `(a)` and length multiplicativity (`IsomInvariance`); `(e)` directly from `(a)`; `(f)` by multilinearity and symmetry (`ZCombExpand`, `ShiftIntersectionPolynomial`, `ZCombLimit`).
- Disagreements (sketch vs Lean):
  1. **Sign in constant shift `(b)`**: `results_part9.jsonl` sketch wrote $+\,(D+1)\,t\,\deg_A X_\Q$. In Lean (`ConstantShift.Statement` and `TopConstantTwist.Statement`), `HermLine.constShift A η` multiplies $h_A$ by $e^{-\eta}$ (since $h_A$ is the inverse metric on $\mathcal O(-a)$), giving $I(X;\bar A(\eta)^{D+1}) = I(X;\bar A^{D+1}) - (D+1)\,\eta\,\deg_{\mathsf a(\bar A)}(X_\Q)$ with a **minus sign**. Our statement follows Lean.
  2. **Origin tag**: Tagged `Origin C | Mode cite` in `results_part9.jsonl`, citing `A.9.5`. Because the Lean statements are proved in the custom multiprojective `IsIntersectionFamily` framework (with inverse metric convention, and with `(c)` `MetricLocalStatement`, `(e)` `VerticalStatement`, and `(f)` `ZCombExpand`/`ZCombLimit` proved directly rather than imported from `A.9.5`), `\Origin{F}` is used and `res:A.9.5`~(a) is noted for comparison.
  3. **Audit discrepancy**: `audit_C13#C13-R22` additionally listed `IntegralAgainstPositive.full`; that declaration (`ptsIntegral P (pot L) g <= 0`) belongs to Section 2 (`HilbertSamuel`) and is not part of `R22`'s `lean_roots`.
- Extra deps used: `P9.S1.R01`, `P9.S1.R02`, `P9.S1.R07`, `P9.S1.R12`, `P9.S1.R16`, `A.9.5` (`P9.S1.R21` is in `deps`).
- STATEMENT PASS: Checked against all eight `AI.I2.*Statement` defs and `ConstantShift`, `TopConstantTwist`, `IsomInvariance`, `ShiftIntersectionPolynomial`, `ZCombExpand`, `ZCombLimit`. Note `ZCombExpand.Statement` also contains a minor variant with slot $0$ fixed to $M$ (subsumed by full multilinearity stated in the text). PASS.

### P9.S1.R23 (Theorem: Projection formula and change of model; Origin F, Mode prove, Ready D/A, TRACING QUEUE)
Decomposed into helper lemmas `res:P9.S1.R23.L1`, `res:P9.S1.R23.L2` (with `res:P9.S1.R23.L2.ledger`), `res:P9.S1.R23.L3`, followed by `res:P9.S1.R23`.
- `PROOF-READ`:
  - `GroundTheory/HeightsAndTheta/Heights/Intersections/PRatioAlgDep.lean`: `RatioAlgDep.proof`
  - `GroundTheory/HeightsAndTheta/Heights/Intersections/EqZeroOfEventuallyEval.lean`: `pointFormRank_holds.proof`
  - `GroundTheory/HeightsAndTheta/Heights/Intersections/PullWMemFibre.lean`: `IntersectionWithSection.proof`
  - `GroundTheory/HeightsAndTheta/Heights/Intersections/PtsIntegralLogNormRat.lean`: `ArithmeticIntersectionIntegral.proof`
  - `GroundTheory/HeightsAndTheta/Heights/Intersections/ImportsBis.lean`: `ArithmeticIntersectionDivisorPushforward.proof`
  - `GroundTheory/HeightsAndTheta/Heights/HilbertSamuel/PChangeOfModel.lean`: `ChangeOfModel.proof`
  - `Development/AutomorphicSpectrum/Proofs/MetricProofs/DegreeAndCoordinatesOfResolution.lean`: `genDeg_and_pfCoord`
  - `GroundTheory/HeightsAndTheta/Heights/OrbitLimits/{Contract.lean, PFCoord.lean, ChangeOfModel.lean}`
- `STATEMENT-READ`:
  - `IsBlockMap`, `IsPullHerm.{isSmoothHerm, tensor}`, `imageArith`, `ProjContract.full`, `ProjectivePointVertical.proof`, `pointFormEuler_holds.proof`, `mixedDisc_eq_zero_of_mulVec`, `fibreDim`, `projDeg_all`, `VerticalDegree.{Statement, full}`, `ArithmeticIntersectionCycle.proof`, `PushforwardArithIntersection.{Statement, proof}`, `CoordFibreDeg.proof`, `CoordRatioDeg.proof`, `graphIdeal_isArithVar`, `GrDeg.graph_generic_fibre_ptDeg`, `graph_statement_holds`, `GraphIsometric.{divCycle_eq_of_local, proof}`, `PFCoord.of_found`, `ChangeOfModel.of_found`, `PFCoordStatement`, `ChangeOfModelStatement`, `HasPFCoord`, `degree_and_coordinates_of_resolution`, `generic_degree_of_arith_system`, plus the 8 Ledger items (`pullbackPushforward_holds.full`, `pullbackBadImage_holds.full`, `PullbackDegreeCount.of_remaining`, `pullbackDensity_holds.proof`, `ArithmeticIntersectionHorizontal.proof`, `ArithmeticIntersectionVertical.of_remaining`, `SemilocRank.of_remaining`, `SemilocLength.of_remaining`).
- Disagreements (sketch vs Lean):
  1. `results_part9.jsonl` tags `R23` as `Origin R | Mode reduce`. Since `R23` is actually proved directly in the custom multiprojective `IsBlockMap`/`IsPullHerm`/`GenFibre`/`graphIdeal` setting in Lean (with `res:A.9.5`~(a)(iv) cited only for comparison), `\Origin{F}` is used per W4.
  2. In `R23.L2`, the internal proofs of the 8 analytic-resolution pushforward and semilocal divisor-pushforward lemmas require substantial machinery not reconstructed in full; they are explicitly logged in `res:P9.S1.R23.L2.ledger`.
- Extra deps used: `P9.S1.R01.L1`, `P9.S1.R07`, `P9.S1.R16`, `P9.S1.R22`, `A.9.5` (`P9.S1.R01`, `R02`, `R04`, `R06`, `R08`, `R14`, `R15`, `R21` are in `deps`).
- STATEMENT PASS (Ready C/D unfolding): Unfolded `IsBlockMap` (injection $\kappa$, injection $v$ preserving blocks and surjective onto $\iota'_{\kappa(\lambda)}$), `IsPullHerm` ($\mathsf a'=\kappa_!\mathsf a$, $h_{A'}(z')=h_A(z'\circ v)$), `GenFibre` (field extension $\Phi\hookrightarrow\Phi'$ with $\ker(\Z[\mathsf x]\to\Phi)=v^{-1}(\fp')$, $\Phi=\operatorname{Frac}(\Z[\mathsf x]/v^{-1}(\fp'))$, $\ker(\Z[\mathsf x']\to\Phi')=\fp'$, and $\mathsf z'_{v(p)}=\iota(\mathsf z_p)$), `fibreIdeal`, `graphIdeal`, `IsBasePtFree`, `PFCoordStatement`, and `ChangeOfModelStatement` (no Lean identifiers in printed statements). PASS (after referee repair).

### P9.S1.R24 (Theorem: Mixed vanishing; Origin F, Mode prove, Ready A, TRACING QUEUE)
Decomposed into helper lemmas `res:P9.S1.R24.L1` and `res:P9.S1.R24.L2`, followed by `res:P9.S1.R24`.
- `PROOF-READ`:
  - `GroundTheory/HeightsAndTheta/Heights/OrbitLimits/ContractMixed.lean`: `ContractMixed.aux`, `ContractMixed.of_found`
  - `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArithmeticIntersection/MixedFieldContraction/ContractMixedField.lean` (via `ContractMixedFieldStatement.lean` & `helpers_src.txt`): `ContractMixedField.{isMultiProjPrime_imageVar, component, intNum_eq_zero}`, `contractMixedField`
  - `GroundTheory/HeightsAndTheta/Heights/Intersections/PPFVert.lean`: `PFVert.geoNum_mixed_eq_zero`, `PFVert.proof`
- `STATEMENT-READ`:
  - `PFIntZero.{maDensity_eq_zero, proof}`, `eulerDirs_finrank`, `mixedDisc_eq_zero_of_ker`, `Contract.pulledBackForms_topDensity_vanish`, `contractMixed_closed`, `HasContractMixed`, `ContractMixedStatement`.
- Route: Strong induction on $m=\dim X'$ with $d>d_0$ fixed. If $n<d$ ($n=m-1$), then $m=d$ and `R23.L1` applies directly. If $n\ge d$, Fubini--Study twist reduces to $\mathsf a(\bar C')\in\N^{K'}$ with coordinate monomial section $s$; in `R21`~(iii), the archimedean integral vanishes by `R24.L1` (applied with $\dim X=d_0$ by restricting to the first $d_0\ge 1$ pulled-back bundles plus $n-d_0$ remaining bundles, matching `ContractMixed.arInt_eq_zero`), horizontal components vanish by induction ($d_W\le d_0<d$), and vertical components vanish by `R24.L2` over $\F_p$ (`PFVert.proof`).
- Disagreements: None between `results_part9.jsonl` (`R24`) and Lean (`ContractMixedStatement`), though the initial draft of helper lemma `R24.L1` needed correction from `$\dim X=d_0<d$` to `$\dim X=d$` to match `PFIntZero.Statement`.
- Extra deps used: `P9.S1.R16`, `P9.S1.R23.L1` (`P9.S1.R01`, `R02`, `R04`, `R06`, `R15`, `R21`, `R23` are in `deps`).
- STATEMENT PASS: Checked against `ContractMixedStatement` and `ContractMixed.aux`. PASS.

### P9.S1.R25 (Remark: Normalisation checks (off the main path); Origin F, Mode prove, Ready C)
- `PROOF-READ`: Checked definitions in `InterSt.lean` and `ThmISt.lean` and queried incoming edges in the declaration graph: all 5 declarations (`ProjectiveLineRationalSectionExample`, `DimensionOneRationalSectionExample`, `PointTestStatement`, `LineTestStatement`, `ProjectiveLineHeightIntegral`) are `def : Prop` declarations with `0` incoming edges (unproved off-cone normalisation test statements).
- Route: Summarises the test values for $I(\operatorname{Spec}\Z;\bar A)$, $I(\mathbb P^1_\Z;\overline{\mathcal O}(1)_{\mathrm{FS}}^2)=\frac{1}{2}$, and $\int_{[1:2]}\log\norm{\mathsf x_0}_{\mathrm{FS}}=-\frac{\log 5}{2}$, explicitly stating their off-cone status as statement definitions without proof terms.
- Extra deps used: `P9.S1.R18`, `P9.S1.R22` (`P9.S1.R02`, `R04`, `R21` are in `deps`).
- STATEMENT PASS (Ready C): Unfolded all 5 test statement defs; zero Lean identifiers in printed remark. PASS (after referee repair).

---

## DELEGATED TO THE FORMALIZATION (`\LeanRef`, 58 pointers across 58 distinct declarations)

1. `GroundTheory.Heights₂.Heights.Inter.Conservation.statement_holds` (`P9.S1.R12`~(a); PROOF-READ) — routine algebraic assembly of `R21`~(iii) with $\bar B_p=(0,p)$ and sections $p$ and $1$.
2. `GroundTheory.Heights₂.Heights.Targets.FibreDegreeSum.proof` (`P9.S1.R12`~(b); PROOF-READ) — routine localisation to $\Z_{(p)}$ and Snapper Hilbert polynomial equality `R16`~(a)--(b).
3. `GroundTheory.Heights₂.Heights.HilbertSamuel.GenDegGeomDeg.proof` (`P9.S1.R12`~(b); PROOF-READ) — routine specialisation $\bar L_j=\bar A$ and identification of generic-point degree notation.
4. `ReciprocityTheory.ChartRestriction.G.Geo.maDensity_one` (`P9.S1.R12`~(c); STATEMENT-READ) — direct computation of the $1\times 1$ Monge--Ampère density $\frac{2}{\pi}\mathrm{Levi}(\varphi)(1)$.
5. `GroundTheory.Heights₂.Heights.HilbertSamuel.NefOnGenericOfSemipos.proof` (`P9.S1.R12`~(c); PROOF-READ) — routine integration of the non-negative sheet density over $\C$.
6. `GroundTheory.Heights₂.Heights.Inter.ae_eval_ne_zero` (`P9.S1.R22`~(a); STATEMENT-READ) — standard measure-zero non-vanishing of a multihomogeneous section $h\notin\fp$ on projection fibres.
7. `GroundTheory.Heights₂.Heights.Inter.RatR.proof` (`P9.S1.R22`~(a); PROOF-READ) — routine subtraction of the two Fubini--Study-twisted recursion identities.
8. `ReciprocityTheory.ChartRestriction.G.Geo.metricChange` (`P9.S1.R22`~(b); STATEMENT-READ) — direct application of last-slot additivity and recursion with section $1$ on $\bar W_{\mathsf u}$.
9. `GroundTheory.Heights₂.Heights.Telescope.proof` (`P9.S1.R22`~(b); PROOF-READ) — finite telescoping sum using symmetry and metric change.
10. `GroundTheory.Heights₂.Heights.HilbertSamuel.ConstantShift.ptsIntegral_add_const` (`P9.S1.R22`~(b); STATEMENT-READ) — shifting potentials by constants leaves the complex Hessian unchanged.
11. `GroundTheory.Heights₂.Heights.HilbertSamuel.ConstantShift.proof` (`P9.S1.R22`~(b); PROOF-READ) — evaluation of constant telescoping terms as $\eta\deg_{\mathsf a(\bar A)}(X_\Q)$.
12. `GroundTheory.Heights₂.Heights.HilbertSamuel.TopConstantTwist.proof` (`P9.S1.R22`~(b); PROOF-READ) — repackaging of `ConstantShift` for the $(0,\dots,0)$ vs constant line convention.
13. `ReciprocityTheory.ChartRestriction.G.Geo.ptsLocal` (`P9.S1.R22`~(c); PROOF-READ) — local equality of sheet complex Hessians and section norms when $h_{M_j}=h_{M'_j}$ on $X(\C)^{\mathrm{cone}}$.
14. `GroundTheory.Heights₂.Heights.ForSecondHalf.MetricLocal.full` (`P9.S1.R22`~(c); PROOF-READ) — inductive bookkeeping across the recursion components.
15. `GroundTheory.Heights₂.Heights.HilbertSamuel.IsomInvariance.snoc_eq` (`P9.S1.R22`~(d); PROOF-READ) — last-slot equality under isometric bundle replacement via coordinate monomial rational sections.
16. `GroundTheory.Heights₂.Heights.HilbertSamuel.IsomInvariance.proof` (`P9.S1.R22`~(d); PROOF-READ) — finite slot-by-slot induction using `snoc_eq` and symmetry.
17. `GroundTheory.Heights₂.Heights.Inter.InductiveIntersectionFormula.proof` (`P9.S1.R22`~(e); PROOF-READ) — direct cancellation of horizontal cycle and archimedean terms from `(a)`.
18. `GroundTheory.Heights₂.Heights.HilbertSamuel.ZCombExpand.proof` (`P9.S1.R22`~(f); PROOF-READ) — algebraic binomial expansion from multilinearity and symmetry.
19. `GroundTheory.Heights₂.Heights.HilbertSamuel.ShiftIntersectionPolynomial.proof` (`P9.S1.R22`~(f); PROOF-READ) — evaluation of the binomial sum at $\mathsf p=1$ as a real polynomial in $\mathsf q$.
20. `GroundTheory.Heights₂.Heights.HilbertSamuel.ZCombLimit.proof` (`P9.S1.R22`~(f); PROOF-READ) — passage to the limit $\mathsf p/\mathsf q\to 0^+$ in the polynomial expansion of $I$ and $I_\Q$.
21. `GroundTheory.Heights₂.Heights.Inter.IsPullHerm.isSmoothHerm` (`P9.S1.R23.L1`; PROOF-READ) — chain-rule smoothness of $z'\mapsto h_A(z'\circ v)$ under blockwise surjectivity of $v$.
22. `GroundTheory.Heights₂.Heights.Inter.IsPullHerm.tensor` (`P9.S1.R23.L1`; STATEMENT-READ) — routine additivity of $\kappa_!$ and multiplicativity of $h$ under tensor product.
23. `GroundTheory.Heights₂.Heights.ConeTrdeg.proof` (`P9.S1.R23.L1`; PROOF-READ) — birationality algebraicity of $\Omega[T_\lambda]$ over $\operatorname{Frac}(\Z[\mathsf x]/v^{-1}(\fp'))$ giving $\operatorname{trdeg}_\Z(\Omega)+\abs{K}=d+\abs{K}-1$.
24. `GroundTheory.Heights₂.Heights.Inter.RatioAlgDep.proof` (`P9.S1.R23.L1`; PROOF-READ) — algebraic dependence of $d$ coordinate ratios in transcendence degree $d-1$ and multihomogenisation into $v^{-1}(\fp')$.
25. `GroundTheory.Heights₂.Heights.Inter.pointFormRank_holds.proof` (`P9.S1.R23.L1`; PROOF-READ) — local inverse/open-mapping contradiction on an analytic sheet from a non-zero vanishing polynomial.
26. `GroundTheory.Heights₂.Heights.Inter.pointFormEuler_holds.proof` (`P9.S1.R23.L1`; PROOF-READ) — second-order holomorphic chain rule along an Euler direction differentiating $(\C^\times)^K$-invariance.
27. `GroundTheory.Heights₂.Heights.Inter.mixedDisc_eq_zero_of_mulVec` (`P9.S1.R23.L1`; PROOF-READ) — multilinear algebra fact that matrices sharing a non-zero right kernel vector have mixed discriminant $0$.
28. `GroundTheory.Heights₂.Heights.imageArith` (`P9.S1.R23.L1`, `P9.S1.R23.L2`; PROOF-READ) — checking preimage prime, multihomogeneity, and relevance of $v^{-1}(W')$.
29. `GroundTheory.Heights₂.Heights.Targets.ProjContract.full` (`P9.S1.R23.L1`, `P9.S1.R23.L2`; PROOF-READ) — inductive vertical cutting step over $\F_p$ showing pulled-back field intersection numbers vanish when $\dim_{\mathrm{rel}}\overline{v^{-1}(W')}<n$.
30. `GroundTheory.Heights₂.Heights.Inter.ProjectivePointVertical.proof` (`P9.S1.R23.L1`; PROOF-READ) — unpacking vertical degree $I_{\F_p}$ vanishing for $\overline{W'}$.
31. `GlobalTheory.CompanionTheory.Ar.Giv.fibreDim` (`P9.S1.R23.L2`; STATEMENT-READ) — transcendence degree / Krull dimension verification that $\mathfrak f_G$ has relative dimension $0$ over $\Phi$.
32. `GroundTheory.Heights₂.Heights.Inter.IntersectionWithSection.proof` (`P9.S1.R23.L2`; PROOF-READ) — routine fiberwise summation on $R$ combining the analytic pushforward/degree-count lemmas.
33. `GroundTheory.Heights₂.Heights.Inter.ArithmeticIntersectionIntegral.proof` (`P9.S1.R23.L2`; PROOF-READ) — routine twisting by $\overline{\mathcal O}(\beta)_{\mathrm{FS}}$ to reduce rational sections to regular sections.
34. `GroundTheory.Heights₂.Heights.Inter.ArithmeticIntersectionHorizontal.proof` (`P9.S1.R23.L2`; PROOF-READ) — horizontal component minimal-prime dimension check via `R15`~(b) and induction (`R23.L1` when $d_W<n$).
35. `GroundTheory.Heights₂.Heights.Inter.ArithmeticIntersectionVertical.proof` (`P9.S1.R23.L2`; PROOF-READ) — vertical case assembly from strict minimal-prime dimension drop (`ProjContract.full`) when $W\notin\operatorname{div}_X(s)$ and the Ledger mod-$p$ projection/degree lemmas when $W\in\operatorname{div}_X(s)$.
36. `GroundTheory.Heights₂.Heights.Inter.ArithmeticIntersectionDivisorPushforward.proof` (`P9.S1.R23.L2`; PROOF-READ) — unpacking `dimOneTorsionFreeFormula` and `Ring.ord` once `SemilocRank` and `SemilocLength` are supplied.
37. `GroundTheory.Heights₂.Heights.Inter.ArithmeticIntersectionCycle.proof` (`P9.S1.R23.L2`; PROOF-READ) — grouping the cycle sum over $W'\in\operatorname{div}_{X'}(v^*s)$ by $W=v^{-1}(W')$ using horizontal, vertical, and divisor pushforward.
38. `GroundTheory.Heights₂.Heights.Inter.PushforwardArithIntersection.proof` (`P9.S1.R23.L2`; PROOF-READ) — subtracting the archimedean and cycle identities in `R22`~(a).
39. `GroundTheory.Heights₂.Heights.Inter.ChartRankAdjoin.proof` (`P9.S1.R23.L2`; PROOF-READ) — identifying the affine chart algebra of $\mathfrak f_G$ with the adjoined ratio field $\Phi(S)\subseteq\Phi'$.
40. `GroundTheory.Heights₂.Heights.Inter.ChartScalingIndep.full` (`P9.S1.R23.L2`; PROOF-READ) — algebraic independence of the block scaling coordinates $(t_\lambda)$ over block ratios using multihomogeneity of $\fp'$.
41. `GroundTheory.Heights₂.Heights.Inter.AdjoinIndepRelfinrank.full` (`P9.S1.R23.L2`; PROOF-READ) — base-change invariance of relative field degree $[F_1\vee E:F_0\vee E]=[F_1:F_0]$ when $E=\Q(t_\lambda)$ is algebraically independent over $F_1$.
42. `GroundTheory.Heights₂.Heights.Targets.GenFibreChartDeg.proof` (`P9.S1.R23.L2`; PROOF-READ) — algebraic assembly identifying $[\Phi(S):\Phi]=[\Phi_{\mathrm{blk}}(\mathsf z'):\Phi_{\mathrm{blk}}(\mathsf z'\circ v)]$ (reconstructed in Step~3).
43. `GroundTheory.Heights₂.Heights.Targets.CoordFibreDeg.proof` (`P9.S1.R23.L2`; PROOF-READ) — composing `ChartRankAdjoin`, `GenFibreChartDeg`, and `CoordRatioDeg`.
44. `GroundTheory.Heights₂.Heights.Targets.CoordRatioDeg.proof` (`P9.S1.R23.L2`; PROOF-READ) — transporting field-extension degree along $\operatorname{Frac}(\Z[\mathsf x']/\fp_y)\hookrightarrow\Phi'$ and $\operatorname{Frac}(\Omega[T_{\lambda'}])$.
45. `GlobalTheory.CompanionTheory.Ar.Giv.graphIdeal_isArithVar` (`P9.S1.R23.L3`~(a); PROOF-READ) — direct verification of primality, multihomogeneity, relevance, and Krull dimension of $\Gamma$.
46. `GlobalTheory.CompanionTheory.Ar.Giv.GrDeg.graph_generic_fibre_ptDeg` (`P9.S1.R23.L3`~(a); PROOF-READ) — chart elimination of $\mathsf y_{\kappa_2,j}/\mathsf y_{\kappa_2,j(\kappa_2)}$ in $\mathfrak f_G$ showing degree $1$.
47. `GroundTheory.Heights₂.Heights.HilbertSamuel.GraphIsometric.divCycle_eq_of_local` (`P9.S1.R23.L3`~(b); STATEMENT-READ) — equality of divisor cycles from local unit-proportionality $p_W f - q_W g\in\Gamma$.
48. `GroundTheory.Heights₂.Heights.HilbertSamuel.GraphIsometric.proof` (`P9.S1.R23.L3`~(b); PROOF-READ) — verification of the graph isometry conditions using the $2\times 2$ minor equations.
49. `GroundTheory.Heights₂.Heights.HilbertSamuel.ChangeOfModel.proof` (`P9.S1.R23`~(b); PROOF-READ) — direct 25-line assembly of graph variety, projection formula, and isometric invariance.
50. `GroundTheory.Heights₂.Heights.Inter.eulerDirs_finrank` (`P9.S1.R24.L1`; PROOF-READ) — complementary-subspace dimension inequality $\dim_\C E+d>D$.
51. `GroundTheory.Heights₂.Heights.Inter.mixedDisc_eq_zero_of_ker` (`P9.S1.R24.L1`; PROOF-READ) — linear-algebra pigeonhole vanishing of mixed discriminant when $d$ matrices share a kernel of dimension $>D-d$.
52. `GroundTheory.Heights₂.Heights.Inter.PFIntZero.maDensity_eq_zero` (`P9.S1.R24.L1`; PROOF-READ) — applying `mixedDisc_eq_zero_of_ker` to the complex Hessian matrices along a sheet.
53. `GroundTheory.Heights₂.Heights.Inter.PFIntZero.proof` (`P9.S1.R24.L1`; PROOF-READ) — integrating the zero sheet density.
54. `GroundTheory.Heights₂.Heights.Targets.ContractMixedField.intNum_eq_zero` (`P9.S1.R24.L2`; PROOF-READ) — permuted inductive formulation for arbitrary slots with $>d_0$ pulled-back degrees.
55. `GroundTheory.Heights₂.Heights.Targets.ContractMixedField.isMultiProjPrime_imageVar` (`P9.S1.R24.L2`; STATEMENT-READ) — verification that $v^{-1}(W')$ is a multiprojective prime over $F$.
56. `GroundTheory.Heights₂.Heights.Targets.ContractMixedField.component` (`P9.S1.R24.L2`; PROOF-READ) — strict inclusion $V\subsetneq v^{-1}(W')$ and relative-dimension drop $d_1<d_0$ over $F$.
57. `GroundTheory.Heights₂.Heights.Targets.ContractMixed.aux` (`P9.S1.R24`; PROOF-READ) — outer strong induction on ambient dimension $m$ with $d>d_0$ fixed.
58. `GroundTheory.Heights₂.Heights.Inter.PFVert.proof` (`P9.S1.R24`; PROOF-READ) — reduction mod $p$ and invocation of `contractMixedField` for vertical components.

---

## Ledger (real arguments not reconstructed)

- **`res:P9.S1.R23.L2.ledger`** (in `P9.S1.R23.L2`, Equidimensional pushforward of intersection numbers and cycles):
  1. Analytic pushforward / exceptional-locus nullity on the complex log-resolution $R$: `GroundTheory.Heights₂.Heights.Inter.pullbackPushforward_holds.full` (`GroundTheory/HeightsAndTheta/Heights/Intersections/Assembly.lean:444-446`) and `GroundTheory.Heights₂.Heights.Inter.pullbackBadImage_holds.full` (`Assembly.lean:420-422`).
  2. Generic fibre degree counting on $R$ over projection fibres: `GroundTheory.Heights₂.Heights.Inter.PullbackDegreeCount.of_remaining` (`Assembly.lean:618-623`).
  3. Local sheet Monge--Ampère density pullback comparison on $R$: `GroundTheory.Heights₂.Heights.Inter.pullbackDensity_holds.proof` (`GroundTheory/HeightsAndTheta/Heights/Intersections/ExistsSheetPullW.lean:224-234`).
  4. Mod-$p$ vertical projection formula and vertical chart-degree comparison inside `ArithmeticIntersectionVertical.of_remaining` (`Assembly.lean:536-540`): `GroundTheory.Heights₂.Heights.ForSecondHalf.projDeg_all` (`GroundTheory/HeightsAndTheta/Heights/SemipositiveHeights/SemilocResidueDegOfFibreIncomp.lean:33-44`) and `GroundTheory.Heights₂.Heights.Inter.VerticalDegree.full` (`Assembly.lean:318-320`, `ImportsRest.lean:14-34`, `ChartCongr.lean:22-119`).
  5. Semilocal generic rank and length identification for the divisor pushforward over a $1$-dimensional local domain $A_W$: `GroundTheory.Heights₂.Heights.Inter.SemilocRank.of_remaining` (`Assembly.lean:561-566`) and `GroundTheory.Heights₂.Heights.Inter.SemilocLength.of_remaining` (`Assembly.lean:579-585`).

---

## REVIEW RESPONSES

Repairs applied following [P9_S1_c.review.md](file:///E:/Riemann%20Hypothesis/paper/tex/reviews/P9_S1_c.review.md):

1. **`P9.S1.R23.L2` (`GenFibre` definition & Step 3 proof — blocker)**:
   - Corrected the definition of a generic-fibre datum $G$ to match `GenericFibreKerTarget.lean:39-55`: $\Phi\hookrightarrow\Phi'$ is a field extension with $\Phi=\operatorname{Frac}(\Z[\mathsf x]/v^{-1}(\fp'))$ (NOT $\Phi_{\mathrm{blk}}(x)$) and compatibility $\mathsf z'_{v(p)}=\iota_{\Phi\hookrightarrow\Phi'}(\mathsf z_p)$.
   - Replaced the false Step 3 statement `$J(\mathfrak f_G;\emptyset)=[\Phi':\Phi]$` with `$[\Phi(S):\Phi]$` (`ChartRankAdjoin.proof`), wrote out the real algebraic scaling-variable proof of `GenFibreChartDeg.proof` (`t_\lambda$, $E=\Q(t_\lambda)$, `ChartScalingIndep.full`, `AdjoinIndepRelfinrank.full`), and explained `CoordRatioDeg.proof` accurately.
   - Reconstructed `ArithmeticIntersectionHorizontal.proof` (`IsHorizontalImageZ.lean:121-152`) and the strict minimal-prime dimension-drop step of `ArithmeticIntersectionVertical.proof` (`ImportsAlt.lean:13-91`) in Step 2, moving `ArithmeticIntersectionHorizontal.proof` out of `res:P9.S1.R23.L2.ledger` and moving the genuinely non-routine mod-$p$ ingredients (`projDeg_all`, `VerticalDegree.full`) into `res:P9.S1.R23.L2.ledger`.
   - Fixed intra-proof `$y$` clash in Step 2 ($\xi_W=\bar s/\bar s_0$), `pullPt` phrasing in Step 1, and eliminated both `>10pt` overfull hboxes.
2. **`P9.S1.R24.L1` (`PFIntZero.Statement` — blocker) & `P9.S1.R24`**:
   - Fixed the statement hypothesis of `R24.L1` from `$\dim X=d_0<d$` to `$\dim X=d$` (`StatementsPFIntZero.lean:11-20`), updated the `eulerDirs` proof accordingly, renamed the tuple $\Phi$ to $\bar{\mathcal M}$, and updated `R24`'s invocation of `R24.L1` to restrict to the first $d_0$ pulled-back bundles plus $n-d_0$ remaining bundles (matching `ContractMixed.arInt_eq_zero`), citing `R01.L1`~(i) for $d_0\ge 1$.
3. **`P9.S1.R23.L1` (pullback definition & `RatioAlgDep` — major)**:
   - Removed smoothness from the definition of pullback (`IsPullHerm` does not require it; `IsPullHerm.isSmoothHerm` derives smoothness for pullbacks of smooth bundles).
   - Fixed the reversed `RatioAlgDep.proof` implication (`P_0` annihilating the generic ratios multihomogenises into $v^{-1}(\fp')$, forcing $P_0(r)=0$ on the sheet), explained $\operatorname{trdeg}_\Z(\Omega)=d-1$ via `ConeTrdeg.proof`, and eliminated the $c$ vs $c_\lambda$ clash.
4. **`P9.S1.R23` (`PFCoord` & `ChangeOfModel` — major)**:
   - Quantified $\Omega$ (`\operatorname{char}\Omega=0`) and $y\in\Omega^{\Sigma_{\lambda'}\iota'_{\lambda'}}$ in `(a)`; stated `(b)`'s hypotheses directly without inheriting $\bar B_1,\bar B$ from `R23.L3`~(b); removed the unformalized/undefined morphic birationality parenthetical from the theorem statement; and changed `\pi_1(V(\Gamma))=X` to `\pi_1^{-1}(\Gamma)=\fp` in the proof.
5. **`P9.S1.R25` (norm notation & `LineTestStatement` — major)**:
   - Replaced invalid `$-\log\norm{1(1)}_{\bar A}$` with `$-\log(\abs{1^\alpha}/(\abs{1^\beta}h_A(1)))=\log h_A(1)$`, noted that `LineTestStatement` is evaluated in the test suite on the hyperplane $V(\mathsf x_2)\subseteq\mathbb P^2_\Z$, and renamed $r,u$ in `(b)` to $\rho,\tau$.
6. **`P9.S1.R12`, `P9.S1.R22`, `P9.S1.R23.L3` (minors & C.1 cleanup)**:
   - Defined $\overline{\mathcal O}(\beta)_{\mathrm{FS}}$ inline (`R22`~(a)); clarified the minus sign in `(b)` telescoping, totality vs a.e. in `(d)`–`(e)`, and the `R01.L1`~(ii)--(iii) generic-point reduction in `(f)` and `R12`~(b); added the fraction-field step for `graphIdeal_isArithVar` and fixed `(e_{\mathrm{inl},\kappa}-e_{\mathrm{inr},\kappa})`, $p_W,q_W$, and $z'=(z_1,z_2)$ in `R23.L3`~(b); eliminated bare C.1 letters $x, u, k$ throughout the chunk.
   - All newly inspected proof declarations (`RatR.proof`, `InductiveIntersectionFormula.proof`, `ConstantShift.proof`, `TopConstantTwist.proof`, `MetricLocal.full`, `ptsLocal`, `ShiftIntersectionPolynomial.proof`, `IsPullHerm.isSmoothHerm`, `ConeTrdeg.proof`, `pointFormEuler_holds.proof`, `mixedDisc_eq_zero_of_mulVec`, `ProjectivePointVertical.proof`, `ProjContract.full`, `ArithmeticIntersectionHorizontal.proof`, `ArithmeticIntersectionVertical.proof`, `ArithmeticIntersectionCycle.proof`, `ChartRankAdjoin.proof`, `ChartScalingIndep.proof`, `AdjoinIndepRelfinrank.proof`, `GenFibreChartDeg.proof`, `CoordFibreDeg.proof`, `CoordRatioDeg.proof`, `graphIdeal_isArithVar`, `graph_generic_fibre_ptDeg`, `GraphIsometric.proof`) verified directly against the Lean source (`PROOF-READ`).


---

## CLOSURE

Closing edit (job P9_S1_a+1). One Ledger remark before (`res:P9.S1.R23.L2.ledger`), none after. Build `P9_S1_c_close`: 28 pages (was 21), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt; all undefined references point to labels of other files that are in the label index.

New lemmas, placed before `res:P9.S1.R23.L2`: `res:P9.S1.R23.L4` (points of $X'$ over a general point of $X$), `res:P9.S1.R23.L5` (pushforward along an analytic log-resolution), `res:P9.S1.R23.L6` (semilocal rank and length), `res:P9.S1.R23.L7` (projection formula over a field and vertical degrees). The proof of `R23.L2` now cites them in Step 1 (bullets rewritten), Step 2 vertical bullet, and Step 2 last paragraph; the remark `res:P9.S1.R23.L2.ledger` and its three citations were removed. No printed statement of an existing result was changed.

Per Ledger item of `res:P9.S1.R23.L2.ledger`:

1. **Analytic pushforward and nullity of the exceptional set on $R$** (`GroundTheory.Heights₂.Heights.Inter.pullbackPushforward_holds.full`, `pullbackBadImage_holds.full`). Kind **(4)**. Written as `R23.L5`~(a),(b) with proof: generic finiteness of $X'\to X$ (`BlockGenFinite`, from the algebraic relations of `BlockRatioAlg`), non-degeneracy of the Jacobian of $q$ by the rank theorem against finiteness of fibres (`not_flat_pull`), non-vanishing of $\Psi_0$ by the coordinate exchange (`projection_pullback_zeroSet_null`), nullity of analytic zero sets (`ram_pull_null`), finiteness of fibres via isolated points of algebraic sets (`FibreIsolFinite`, `pullFib_finite`), Sard (`pullbackBadImage_holds.proof`).
   Lean read: `pullbackPushforward_holds.Statement`, `pullbackBadImage_holds.Statement`, `pullBad`, `pullQ`, `pullW`, `pullPt` (PROOF-READ, `PullBad.lean:17-47`); `pullbackPushforward_holds.proof` (PROOF-READ); `pullBad_null`, `not_flat_pull`, `projection_pullback_zeroSet_null`, `ram_pull_null` (PROOF-READ, `ProjectionPullbackZeroSetNull.lean:24-239`); `pullbackBadImage_holds.proof` (PROOF-READ, `DetRestrictScalarsEqZero.lean:75-121`); `BlockGenFinite.proof` (PROOF-READ, lines 45-84 of `PBlockGenFinite.lean`); `BlockGenFinite.Statement`, `FibreIsolFinite.Statement`, `BlockRatioAlg.Statement`, `pullFib_finite`, `analyticAt_pullQ` (STATEMENT-READ).
2. **Generic fibre degree count on $R$** (`GroundTheory.Heights₂.Heights.Inter.PullbackDegreeCount.of_remaining`). Kind **(4)**. Written as `R23.L4` (primitive element, spreading out over $R_E$, specialisation at $\psi_w$; `ChartSpecCount.proof`, `ChartNormPts.proof`, `ChartNormCount.proof`) and `R23.L5`~(c) (discarding the null sets of `R23.L5`~(b), of `PullbackVanishingOfNullCycle`, and of $\{E=0\}$; bijection of $R$ off $V(J')$ with orbits of $X'$).
   Lean read: `PullbackDegreeCount.proof` (PROOF-READ, `NormSegreSameOrbit.lean:86-124`); `ChartNormCount.proof` (PROOF-READ, `Imports.lean:13-103`); `ChartSpecCount.Statement`, `ChartNormPts.Statement`, `ChartNormCount.Statement`, `GenericPointsCount.Statement`, `PullbackVanishingOfNullCycle.Statement` (STATEMENT-READ); `PullbackVanishingOfNullCycle.proof` (PROOF-READ, `ImportsFurther.lean:13-44`); `AutoClose.chart_norm_count` (STATEMENT-READ).
3. **Local sheet Monge--Ampère density comparison on $R$** (`GroundTheory.Heights₂.Heights.Inter.pullbackDensity_holds.proof`). Kind **(4)**. Written as `R23.L5`~(d): inverse function theorem gives a sheet $\gamma_\xi$; potentials differ by a pluriharmonic function; Jacobian factor $\abs{\det}^{-2}$; independence of the sheet (`R06`~(d)).
   Lean read: `pullbackDensity_holds.proof` (PROOF-READ, `ExistsSheetPullW.lean:224-234`); `pullbackDensity_holds.Statement` (PROOF-READ); `exists_sheet_pullW` (STATEMENT-READ, 186 lines); `ReciprocityTheory.AnForm.M.pushDens`, `locDens` (PROOF-READ); `ReciprocityTheory.ChartRestriction.G.Geo.pushForward_null` (STATEMENT-READ); `IntersectionWithSection.proof` (PROOF-READ, assembly of Step 1).
4. **Mod-$p$ algebraic projection formula** (`GroundTheory.Heights₂.Heights.ForSecondHalf.projDeg_all`). Kind **(2)**: the classical projection formula for intersection numbers under a generically finite morphism of projective varieties of the same dimension (Fulton, *Intersection Theory*, Ch. 2 and §1.4), proved from scratch in the formalization. Written as `R23.L7`~(a), with the rank $\operatorname{fd}(v,V',i')$ (Lean `fnDeg`) defined in the statement. Appendix A request 2 of the closure report.
   Lean read: `projDeg_all` (PROOF-READ, `SemilocResidueDegOfFibreIncomp.lean:33-44`); `ProjDegStatement`, `fnDeg`, `chartMap`, `IsFieldIntersection`, `IsProjVarF`, `IsChart`, `chartIdeal`, `ptDeg`, `imageVar`, `pullDeg`, `IsBlockMap` (PROOF-READ, `IsFieldIntersection.lean`, `ExistsUniqueStatement.lean:42-48`).
5. **Vertical chart-degree comparison** (`GroundTheory.Heights₂.Heights.Inter.VerticalDegree.full`). Kind **(4)**. Written as `R23.L7`~(b): the scaling-variable computation of Step 3 of `R23.L2` in characteristic $p$.
   Lean read: `VerticalDegree.proof` (PROOF-READ, `ImportsRest.lean:14-34`); `VerticalDegreeAfterAdjoining.proof` (PROOF-READ, `ChartCongr.lean:22-119`); `VerticalDegree.Statement`, `VerticalDegreeAfterAdjoining.Statement`, `FibreDimensionZero.Statement`, `FnDegAdjoin.Statement`, `RankAdjoinFrac.Statement`, `ChartRankAdjoin.Statement`, `ChartScalingIndep.Statement`, `AdjoinIndepRelfinrank.Statement` (STATEMENT-READ); `ArithmeticIntersectionVertical.proof` (PROOF-READ, `ImportsAlt.lean:13-91`) for the use in Step 2.
6. **Semilocal generic rank and length over $A_W$** (`GroundTheory.Heights₂.Heights.Inter.SemilocRank.of_remaining`, `SemilocLength.of_remaining`). Kind **(4)**. Written as `R23.L6`: (a) integrality by the valuative criterion (`ValCentreZ`, `CentreOverW`), finiteness by Nagata's theorem (`LocRingIntClosureFinite`), rank by `SemilocRankFrac`/`SemilocRankAdjoin` and the scaling computation; (b) incomparability and dimension of the primes over $W$ (`FibreIncomp.full`, `FibreDivSupp`), maximal ideals and localisations (`SemilocMaxIdeals`), length formula (`SemilocLengthSum`), dehomogenisation of multiplicities (`regularityDehomogenization_holds`), residue degrees (`semilocResidueDeg_of_fibreIncomp`).
   Lean read: `SemilocRank.Statement`, `SemilocLength.Statement`, `SemilocLengthSum.Statement`, `SemilocMaxIdeals.Statement`, `SemilocResidueDeg.Statement`, `FibreIncomp.Statement`, `SemilocRankFrac.Statement`, `SemilocFinite.Statement`, `SemilocIntegral.Statement`, `ValCentreZ.Statement`, `CentreOverW.Statement`, `LocRingIntClosureFinite.Statement`, `LocRingDimOne.Statement`, `SemilocRankAdjoin.Statement`, `FibreDivSupp.Statement`, `regularityDehomogenization_holds.Statement`, `ArithmeticIntersectionDivisorPushforward.Statement` (STATEMENT-READ); `SemilocFinite.proof` (PROOF-READ, `PSemilocFinite.lean:21-49`); `FibreIncomp.full` (PROOF-READ, `FibreIncomp.lean:116-160`); `semilocResidueDeg_of_fibreIncomp`, `Assembly.lean:536-602`, `genDeg_of_resExists` (PROOF-READ: the remaining hypotheses are discharged); `semiLocRing`, `fibreOver`, `locRing`, `locIdeal`, `semiMaxIdeal` (PROOF-READ, definitions).

Section C (flagged proofs): no statement audit exists for Part IX §1; the two blockers and three majors of the referee were repaired by the drafting writer (REVIEW RESPONSES above); nothing unrepaired found. Section D (editors' items): no line addressed to the editors. Section E (status sentences): none in the printed text.

## DELEGATED TO THE FORMALIZATION (closure additions)

59. `GroundTheory.Heights₂.Heights.Inter.ChartSpecCount.proof` — STATEMENT-READ — the spreading-out and specialisation of a finite separable extension (method on the page).
60. `GroundTheory.Heights₂.Heights.Inter.ChartNormPts.proof` — STATEMENT-READ — dehomogenisation/homogenisation of the ideal in the fibre blocks.
61. `GroundTheory.Heights₂.Heights.Inter.ChartNormCount.proof` — PROOF-READ — assembly of `R23.L4`.
62. `GroundTheory.Heights₂.Heights.Inter.pullbackPushforward_holds.analyticAt_pullQ` — STATEMENT-READ — holomorphy of $q$ in charts where $\Psi_0\ne0$.
63. `GroundTheory.Heights₂.Heights.HilbertSamuel.Closed.Inter.BlockGenFinite` — STATEMENT-READ — generic finiteness (method on the page).
64. `GroundTheory.Heights₂.Heights.Inter.BlockRatioAlg.proof` — STATEMENT-READ — fibre ratios are algebraic over the function field of $X$ (transcendence-degree count and clearing denominators).
65. `GroundTheory.Heights₂.Heights.Inter.pullbackPushforward_holds.not_flat_pull` — PROOF-READ — rank-theorem contradiction (written on the page).
66. `GroundTheory.Heights₂.Heights.Inter.pullbackPushforward_holds.projection_pullback_zeroSet_null` — PROOF-READ — coordinate exchange (written on the page).
67. `GroundTheory.Heights₂.Heights.Inter.pullbackPushforward_holds.ram_pull_null` — PROOF-READ — nullity of analytic zero sets.
68. `GroundTheory.Heights₂.Heights.HilbertSamuel.Closed.Inter.FibreIsolFinite` — STATEMENT-READ — finitely many isolated points of an algebraic set (classical).
69. `GroundTheory.Heights₂.Heights.Inter.pullbackPushforward_holds.pullFib_finite` — STATEMENT-READ — finiteness of fibres off Bad (method on the page).
70. `GroundTheory.Heights₂.Heights.Inter.pullbackBadImage_holds.proof` — PROOF-READ — Sard and images of null sets.
71. `GlobalTheory.CompanionTheory.Ar.Giv.fibreDim` — STATEMENT-READ — relative dimension $0$ of the fibre ideal.
72. `GroundTheory.Heights₂.Heights.Inter.ChartRankAdjoin.proof` — STATEMENT-READ — chart degree of a zero-dimensional ideal equals the degree of the adjoined ratios.
73. `GroundTheory.Heights₂.Heights.Inter.PullbackVanishingOfNullCycle.proof` — PROOF-READ — elimination and null image.
74. `GroundTheory.Heights₂.Heights.Inter.GenericPointsCount.proof` — STATEMENT-READ — passage from normalised points to orbits for almost every $y$.
75. `GroundTheory.Heights₂.Heights.Inter.PullbackDegreeCount.proof` — PROOF-READ — assembly of `R23.L5`~(c).
76. `GroundTheory.Heights₂.Heights.Inter.pullbackDensity_holds.exists_sheet_pullW` — STATEMENT-READ — the inverse-function and change-of-variables argument written in `R23.L5`~(d).
77. `GroundTheory.Heights₂.Heights.Inter.pullbackDensity_holds.proof` — PROOF-READ — assembly of `R23.L5`~(d).
78. `ReciprocityTheory.ChartRestriction.G.Geo.pushForward_null` — STATEMENT-READ — change of variables for a map that is a local biholomorphism with finite fibres off a null set (classical).
79. `GroundTheory.Heights₂.Heights.Inter.LocRingDimOne.proof` — STATEMENT-READ — $A_W$ is a one-dimensional Noetherian local domain.
80. `GroundTheory.Heights₂.Heights.Inter.ValCentreZ.proof`, `CentreOverW.proof` — STATEMENT-READ — valuative criterion and position of the centre.
81. `GroundTheory.Heights₂.Heights.Inter.LocRingIntClosureFinite.proof` — STATEMENT-READ — finiteness of integral closure (Nagata; classical).
82. `GroundTheory.Heights₂.Heights.Inter.SemilocRankFrac.proof`, `SemilocRankAdjoin.proof`, `SemilocRank.proof` — STATEMENT-READ — rank equals the degree of fraction fields, then the scaling computation.
83. `GroundTheory.Heights₂.Heights.ForSecondHalf.FibreIncomp.full` — PROOF-READ — dimension count (written on the page).
84. `GroundTheory.Heights₂.Heights.Inter.FibreDivSupp.proof` — STATEMENT-READ — primes over $W$ are the components over $W$.
85. `GroundTheory.Heights₂.Heights.Inter.SemilocMaxIdeals.proof` — STATEMENT-READ — maximal ideals of $B_W$ and localisations.
86. `GroundTheory.Heights₂.Heights.Inter.SemilocLengthSum.proof` — STATEMENT-READ — length formula for a finite semilocal extension (classical).
87. `GroundTheory.Heights₂.Heights.HilbertSamuel.Closed.Inter.regularityDehomogenization_holds`, `GroundTheory.Heights₂.Heights.Inter.SemilocLength.proof` — STATEMENT-READ — multiplicity as a length in the homogeneous localisation.
88. `GroundTheory.Heights₂.Heights.ForSecondHalf.semilocResidueDeg_of_fibreIncomp` — STATEMENT-READ — residue degrees via the scaling computation.
89. `GroundTheory.Heights₂.Heights.ForSecondHalf.projDeg_all` — PROOF-READ (assembly) — classical projection formula over a field, proved from scratch (pointer for a kind (2) result).
90. `GroundTheory.Heights₂.Heights.Inter.FibreDimensionZero.proof`, `FnDegAdjoin.proof`, `RankAdjoinFrac.proof`, `ChartScalingIndep.proof`, `AdjoinIndepRelfinrank.proof`, `VerticalDegreeAfterAdjoining.proof` — STATEMENT-READ (the last PROOF-READ) — steps of the scaling computation of `R23.L7`~(b).

## EDITORIAL, 2 DEC 2026

Editorial pass ED9_a (Appendix A citations; no requests were addressed to this file).

- `res:A.1.11` (several variables) cited: (a), (b), (c), (e) in the opening paragraph of the proof of `res:P9.S1.R23.L5` (null zero sets, rank theorem, Sard; critical set of a holomorphic map = zeros of the complex Jacobian); (c), (e) at "by Sard's theorem" in part (b) of that proof; (d), (e) in Step 1 of the proof of `res:P9.S1.R23.L2` (change of variables for a map with finite fibres off a null set, applied chart by chart on the open set $\{\Psi_0\ne0\}$, real Jacobian $\abs{\det D(q\circ\phi^{-1})}^2$). Hypotheses checked: null set $\mathrm{Bad}$, finite fibres off it (`res:P9.S1.R23.L5`(a)), $q$ holomorphic where $\Psi_0\ne0$.
- `res:A.9.16` (valuative criterion) cited, part (b), in the integrality step of the proof of `res:P9.S1.R23.L6`(a): $X'$ is integral and proper over $\Z$ with function field $\operatorname{Frac}(B_W)$ (a short parenthesis saying so was added).
- `res:A.9.17` cited: (a) at the primitive element theorem in Step 1 of `res:P9.S1.R23.L4` (characteristic 0, $\Z$-linear combination); (b) and (c) in the proof of `res:P9.S1.R23.L6`(a) (replacing the Atiyah--Macdonald and Matsumura references, which the entry carries; a clause notes that the function-field extension is finite because $X'$ and $X$ have the same dimension, the hypothesis of (c)); (d) in Step 3 of `res:P9.S1.R23.L6`(b) (length over a finite algebra over the local ring $A_W$); (f) in part (a) of the proof of `res:P9.S1.R23.L5` (finitely many Euclidean-isolated points).
- `res:A.9.24` cited, parts (a) and (b), in the proof of `res:P9.S1.R23.L7`(a), replacing the Fulton reference: the projection of $V'$ onto the blocks $\kappa(K)$ is a morphism (the block map is bijective on the blocks it hits) mapping $V'$ onto $V$ and pulling $\cO(\mathsf a)$ back to $\cO(\kappa_!\mathsf a)$; $I_F$, $I'_F$ are the Chern degrees by (b).
- No printed statement changed; no Lean declaration read (citation-only edits).
- Build: `P9_S1_c_ed2`, 0 undefined control sequences, 0 multiply defined labels.
