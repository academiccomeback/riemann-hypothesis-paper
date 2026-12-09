# Statement audit, batch FA9_01 (2 Dec 2026)

Scope: the 54 labels listed in the batch scope across `sections/P9_S1_a.tex` (15), `sections/P9_S1_b.tex` (11), `sections/P9_S1_c.tex` (10), `sections/P9_S2_a.tex` (7) and `sections/P9_S2_b.tex` (11). Each printed statement was compared with the Lean statement of the first root on its `\Lean` line (`rhq.py sig/src`), and with the further roots where the printed result carries several parts. The definitions, structures and predicates in those statements were unfolded (`HermLine`, `IsSemipositiveRel`, `leviForm`, `IsConeTangent`, `geoNum`, `multAt`, `divSupp`, `ptsIntegral`/`ptsIntegralAt`/`sheetDensity`/`maDensity`/`mixedDisc`/`cxHessian`, `IsSheet`, `IsSimpleSheetPt`, `AnLogRes`, `IsSNC`, `FinHolAtlas`, `mInt`, `chartLat`/`chartLatNm`/`chartRingZ`/`secM`, `IsSmallH`, `arVolP`, `recR`, `IsIntersectionFamily`, `IsRFamily`, `De`, `IsSemiPosHerm`, `regLine`, `GenFibre`, `fibreIdeal`, `IsPullHerm`/`pullDeg`, `graphIdeal`, `IsBasePtFree`, `IsIsometricOn`, `AnRes`, `IsSmoothVolume`, `HSMDatum`, `HSMBlockDatum`, `blockGram`/`blockChi`/`resGram`/`resChi`, `IsSecBasis(M)`, `HolLineBundle`, `Weight`, `SmoothVolume`, `bergman`, `bergmanDens`, `chiGram`, `IsProjFrame`, `projDeg`/`fnField`/`fnTrace`/`secTrace`, `IsPullFS`, `twoBlockIdeal`/`blockLine`/`twoBlockCoeff`/`twoBlockVert`, `latLogIndex`, `hsDefect`, `chiP`, `hhOf`, `top`, among others).

Files changed:
- `sections/P9_S1_a.tex`: `res:P9.S1.R04`, `res:P9.S1.R14`, `res:P9.S1.R08`.
- `sections/P9_S1_b.tex`: no changes.
- `sections/P9_S1_c.tex`: no changes.
- `sections/P9_S2_a.tex`: definition sentence of $B_n$ inside `res:P9.S2.R02` (the fix for `res:P9.S2.R03.L1`).
- `sections/P9_S2_b.tex`: `res:P9.S2.R06.L2`, `res:P9.S2.R07.L2` (plus `Ledger` remark `rem:P9.S2.R07.L2.ledger`).

Recompilation (`build_section.py`):
- `P9_S1_a_audit`: OK, 28 pages, 0 undefined control sequences, 0 multiply defined labels (12 undefined cross-section references).
- `P9_S2_a_audit`: OK, 15 pages, 0 undefined control sequences, 0 multiply defined labels (19 undefined cross-section references).
- `P9_S2_b_audit`: OK, 20 pages, 0 undefined control sequences, 0 multiply defined labels (31 undefined cross-section references).

Counts: **54** audited; **48** EXACT; **3** DEVIATION; **3** WRONG; **0** NOT CHECKED; **6** statements corrected; **1** needing proof repair (`res:P9.S2.R07.L2`).

## Table

| id | first Lean root | verdict | what differed | what you changed |
|---|---|---|---|---|
| res:P9.S1.R01 | `ReciprocityTheory.ChartRestriction.G.Geo.IsArithVar` | EXACT (`Nonempty K` of `IsArithVar` is the section convention $K\ne\emptyset$; `IsMultiProjPrime`, `mcPts`, `mCoordIdeal`, `Birational`, `BlockBirational` with `blockDeg` match) | -- | -- |
| res:P9.S1.R01.L1 | `...G.AI.I2.ArithVarZeroStatement` | EXACT ((ii) `BirationalModelExists.Statement`, (iii) `charZero_of_horizontal`) | -- | -- |
| res:P9.S1.R02 | `...G.Geo.HermLine` | EXACT (the definitions restrict `IsSemipositiveRel`/`MonomialsBounded` to $\fp_0\subseteq\fp$, $\mathsf a(\bar A)=\mathsf a$; every Lean use satisfies this) | -- | -- |
| res:P9.S1.R02.L1 | `...HilbertSamuel.LeviCompHol.proof` | EXACT; (iv) is a correctly proved stronger form (the explicit Levi formula is added to `LeviFSInvariant`; checked by hand and in the printed proof); last claim = `PerturbSemipos` | -- | -- |
| res:P9.S1.R03 | `...G.Geo.divSupp` | EXACT (`multAt` toNat/0 conventions, `geoNum` recursion with `Fin.last`/`Fin.init`, `charOf`, `NefOnFibres` match) | -- | -- |
| res:P9.S1.R04 | `...G.Geo.maDensity` | DEVIATION | (d) left the integral undefined where Lean's `ptsIntegralAt` uses the Bochner value $0$ (non-integrable integrand), the finite-sum value $0$ (`∑ᶠ`, infinite support), and `fderiv`$=0$ inside `maDensity` for non-$C^2$ potentials; (d) is stated for arbitrary $\varphi_c$ but $\mathrm{MA}$ was defined in (c) only for $C^2$ functions | added the three conventions explicitly in (d) |
| res:P9.S1.R05 | `...G.Geo.chartLat` | EXACT (`arVolP` limsup convention: sequence is $\ge0$, so "unbounded" = unbounded above, as stated) | -- | -- |
| res:P9.S1.R05.L1 | `...Targets.ChartLatFull.proof` | EXACT; (ii) is a correctly proved pointwise strengthening of `Conductor.proof` (whose hypothesis `SecEq.Statement` is used only at the same $(\Omega,y,\mathsf a)$); (iii) hypothesis = `KH.CondStatement` | -- | -- |
| res:P9.S1.R06 | `...G.Geo.GoodProjExistsStatement` | EXACT (`FibreFiniteStatement`, `PtsGenericCount`, `PtsSheetSimpleNull`, `PtsSheetOnlyNull` with `IsSimpleSheetPt`, `SheetIndepStatement` with `IsSectionOn`) | -- | -- |
| res:P9.S1.R07 | `GlobalTheory.CompanionTheory.Ar.Pub.CxAbs.ptsAbsIntegrable` | EXACT | -- | -- |
| res:P9.S1.R13 | `FunctorialResolution.functorialResolutionCharZero` | EXACT (rule, `BlowupSequence`, `IsResolutionRuleCharZero`, both functorialities; principalisation `IsPrincipalizingSequence`) | -- | -- |
| res:P9.S1.R14 | `...G.Geo.ResK.ResKStatement` | WRONG (not what Lean proves) | (ii): the strict-normal-crossings clause asserted monomial form "locally in charts of $\mathcal A$"; `AnLogRes.snc`/`IsSNC` gives it only in holomorphic charts compatible with $\mathcal A$ (domain inside $U_\xi$), and with global components and multiplicities $(\mathsf m_\nu,Z_\nu)$ that the paper omitted. (i), (iii) match `ResKStatement`, `ResolutionCharZero`, `PrincipalisationCharZero`, `Published.Principalisation` | replaced the clause by the unfolded `IsSNC` |
| res:P9.S1.R08 | `...G.Geo.PtsIndepStatement` | DEVIATION | (a) listed $g=\log\norm{s}_{\bar A}$ as an instance of a smooth invariant function (false: it is singular on $s=0$); the identity for $\log\norm{s}_{\bar A}$ is the first root itself, for smooth invariant $g$ it is `PtsIntegralProjIndep`. (d) second sentence introduced $\mathsf v$ without using it and did not say which slot is fixed; Lean `PtsBilinear` | (a): $g$ is either smooth invariant or $\log\norm{s}_{\bar A}$; (d): the two identities of `PtsBilinear` written out |
| res:P9.S1.R09 | `...Heights.StokesOnVariety.Statement` | EXACT (with `StokesStatement`) | -- | -- |
| res:P9.S1.R10 | `PositivityTheory.Tls2.Pl.lelongLimit` | EXACT (hypotheses of the root are proved; `LelongPolyLimit`, `DivisorGeneralPointBranches`, `LocalOrder`, `VarBranch`, `VanishesToOrder` match) | -- | -- |
| res:P9.S1.R11 | `PositivityTheory.Tls2.Pl.poincareLelong_of_leaves` | EXACT (= `ArithmeticPoincareLelongFormula`; conj-invariant variant `PoincareLelongInv`) | -- | -- |
| res:P9.S1.R15 | `...Inter.AvoidRing.exists_form_avoid` | EXACT (`DivSuppArithStatement`, `FibreCompStatement`, `IsProjVarF`) | -- | -- |
| res:P9.S1.R16 | `...Targets.ExistsUnique.full` | EXACT (`IsFieldIntersection`, `GeoNumStatement`, `GeoNumCut.Statement`) | -- | -- |
| res:P9.S1.R17 | `...Inter.SwapCycles.full` | EXACT | -- | -- |
| res:P9.S1.R18 | `...AutoClose.Inter_R1Indep` | EXACT (= `DimensionOneRationalSectionIndependence` via `recR`, $n=0$; `IndexStatement`) | -- | -- |
| res:P9.S1.R19.L1 | `...Inter.HorizNotMem.full` | EXACT (`PtsMonoSemiPos`, `IsSemiPosHerm`, `PtsRegLimit`, `regLine`) | -- | -- |
| res:P9.S1.R19.L2 | `...Inter.TorusInvLevi.proof` | EXACT; (a) second sentence is a correctly proved stronger form of `SemiPosTwist` (specific $\bar T=\overline{\mathcal O}(C,\dots,C)_{\mathrm{FS}}$); (b) = `RegCurvBound` | -- | -- |
| res:P9.S1.R19.L3 | `...Inter.DeLeSemiPos.proof` | EXACT (`De` unfolded; `DeSlotAdd`) | -- | -- |
| res:P9.S1.R19 | `...G.Geo.SectionSpaceSymmetry` | EXACT | -- | -- |
| res:P9.S1.R20 | `...Inter.Swap.of_cycles` | EXACT (`recR`, `HasRAt`, `AddAt`, `Swap`, `RPositionAdd`, `WellDefined`, `RMulStatement`) | -- | -- |
| res:P9.S1.R21 | `GlobalTheory.CompanionTheory.Ar.Pub.thmIExists` | EXACT (`ExistsStatement`/`IsIntersectionFamily`, `UniqueStatement`/`IsRFamily`) | -- | -- |
| res:P9.S1.R12 | `...Ar.Giv.degree_of_system` | EXACT (`DegreeStatement`, `DegreeGeneric`, `NefOnGenericOfSemipos`/`NefOnGeneric`) | -- | -- |
| res:P9.S1.R22 | `...Inter.RatR.proof` | EXACT (`RatRStatement`/`recRRat`, `MetricChange`, `Telescope`, `Conservation`, `MetricLocal`, `Vertical`, `IsomInvariance`/`IsIsometricOn`, `ZCombExpand`, `ShiftIntersectionPolynomial`, `ZCombLimit`, `TopConstantTwist`, `ConstantShift`/`constShift`) | -- | -- |
| res:P9.S1.R23.L1 | `...Targets.Contract.of_found` | EXACT (= `I4.ContractStatement`; `IsBlockMap`, `IsPullHerm`, `pullDeg`) | -- | -- |
| res:P9.S1.R23.L2 | `...Inter.PushforwardArithIntersection.proof` | EXACT (= `GenDegStatement`; `GenFibre`, `fibreIdeal`; coordinate form via `CoordFibreDeg`) | -- | -- |
| res:P9.S1.R23.L3 | `GlobalTheory.T.graph_statement_holds` | EXACT (`GraphStatement`, `graphIdeal`, `GraphIsometric`, `IsBasePtFree`) | -- | -- |
| res:P9.S1.R23 | `GlobalTheory.T.degree_and_coordinates_of_resolution` | EXACT (`GenDegStatement ∧ PFCoordStatement`; `ChangeOfModelStatement`) | -- | -- |
| res:P9.S1.R24.L1 | `...Inter.PFIntZero.proof` | EXACT (Lean needs neither smooth $\bar N_j,\bar A'$ nor a form $s$; the paper's extra hypotheses only weaken it) | -- | -- |
| res:P9.S1.R24.L2 | `...Targets.contractMixedField` | EXACT | -- | -- |
| res:P9.S1.R24 | `...Ar.Pub.contractMixed_closed` | EXACT (= `ContractMixedStatement`) | -- | -- |
| res:P9.S1.R25 | `...G.AI.I2.ProjectiveLineRationalSectionExample` | EXACT (remark; the four values were recomputed by hand: $\log h_A(1)$, $1$, $-\tfrac12$, $\tfrac12$, $-\tfrac12\log5$) | -- | -- |
| res:P9.S2.R01 | `...HilbertSamuel.AnRes` | EXACT (`AnRes`, `IsSmoothVolume`, `HSMDatum`, `HSMBlockDatum`, `blockGram`/`resGram`, `blockChi`/`resChi`, `IsSecBasis(M)`, `hsDefect`, `hhOf`, `chiP`/`monoNormSq`; the $L^2$ norm is extended from integral to complex forms, a harmless extension) | -- | -- |
| res:P9.S2.R02 | `...HilbertSamuel.UniformBergmanBound.full` | EXACT ((a), (b) unchanged) | the definition sentence of $B_n$ said $n\ge1$; Lean `bergman` is defined for all $n$ and \cref{res:P9.S2.R03.L1} uses $n=0$ | "For $n\ge1$" → "For $n\in\N$" in the definition of $B_n$ (needed by R03.L1) |
| res:P9.S2.R03.L1 | `...HilbertSamuel.GramChiDerivative.full` | WRONG (ill-defined at $n=0$) | stated for $n\in\N$ (as Lean) but used $B_n$, which \cref{res:P9.S2.R02} defined only for $n\ge1$; positive definiteness of $G(t)$ is a correctly proved addition | fixed through the $B_n$ definition in R02 (statement of R03.L1 itself unchanged) |
| res:P9.S2.R03.L2 | `...HilbertSamuel.MetricChange.full` | EXACT | -- | -- |
| res:P9.S2.R03.L3 | `...HilbertSamuel.ResolutionMetricPair.Statement` | EXACT (block form `BlockResolutionMetricPair`; (b) `BlockResolutionSupBound`, `BlockRealGramComparison`; extra hypothesis conj-invariance of $\bar A'$ only weakens) | -- | -- |
| res:P9.S2.R03 | `...HilbertSamuel.MetricChange.full` | EXACT; (c) $O(n^D\log n)$ is a correctly proved strengthening of `BlockMeasureChange` ($o(n^{D+1})$); (b) via `BlockDefectMetricChange` | -- | -- |
| res:P9.S2.R04 | `...HilbertSamuel.SupBoundBlock.full` | EXACT; (b) is a correctly proved strengthening of `ResolutionSupBound` (no semipositivity, conj-invariance or $\Z$-independence used); (c) = `SectionSupBound` | -- | -- |
| res:P9.S2.R05.L1 | `...HilbertSamuel.TwoBlockTop.Statement` | EXACT | -- | -- |
| res:P9.S2.R05.L2 | `...HilbertSamuel.TwoBlockCoeffCycle.Statement` | EXACT (per-$i$ identity of the root combined with `TwoBlockCycleExpand`; `twoBlockList`/`twoBlockCoeff` match $c_i$ by symmetry) | -- | -- |
| res:P9.S2.R05.L3 | `...HilbertSamuel.TwoBlockPieceCycle.Statement` | EXACT (`twoBlockStep` via `relIndex`) | -- | -- |
| res:P9.S2.R05 | `...HilbertSamuel.ChangeOfLattice.Statement` | EXACT (`latLogIndex`) | -- | -- |
| res:P9.S2.R06.L1 | `...HilbertSamuel.FrameChange.Statement` | EXACT; the exact identity for every $n$ is a correctly proved strengthening (`FrameChange.proof` gets it from `ResChiIndex`; `datumTr` has $\fp_0=\fp_{x'}$, same $dV$) | -- | -- |
| res:P9.S2.R06.L2 | `...HilbertSamuel.ProjFrameBasePtFree.full` | DEVIATION | $r:=[\Q(x):\Q(x\circ e)]$ used the notation $\Q(x)$, defined only inside the proof of R05.L1 as the field of block ratios (Lean `fnField`, `projDeg`); with the standard meaning $\Q(x_i:i\in\kappa)$ the value of $r$ can change (e.g. $x=(\sqrt2,\sqrt2t,2t)$) and (i) $r=\deg(X_\Q)$ can fail | defined $\Q(\mathsf w)$ as the ratio field in the statement |
| res:P9.S2.R06.L3 | `ReciprocityTheory.GeometryOfNumbersTheory.neg_log_det_le` | EXACT ((b) = `ResChiBounds`, `IsPullFS`) | -- | -- |
| res:P9.S2.R06 | `...HilbertSamuel.ProjectionBounds.full` | EXACT | -- | -- |
| res:P9.S2.R07.L1 | `...HilbertSamuel.PullFSExtension.full` | EXACT | -- | -- |
| res:P9.S2.R07.L2 | `...HilbertSamuel.TopPullFS.Statement` | WRONG (false) | the parenthetical "(forcing $D\ge1$ by R01.L1)" is false: R01.L1 only excludes dimension $0$, and $D=0$ occurs ($\kappa=\{*\}$, $x=1$, $e(0)=*$); Lean has no $D\ge1$ | parenthetical replaced by "(the case $D=0$ is allowed)"; Ledger remark added |
| res:P9.S2.R07 | `...HilbertSamuel.ReductionToProjective.Statement` | EXACT | -- | -- |

## Details for DEVIATION and WRONG

### res:P9.S1.R04 (DEVIATION)
Lean (`IsIntersectionFamily.lean`): `ptsIntegralAt P Ψ φ g := ∫ y, ∑ᶠ w ∈ fibre P Ψ y, sheetDensity P Ψ φ g y w` (Bochner integral, value $0$ for a non-integrable integrand; `∑ᶠ` is $0$ for infinite support), `sheetDensity ... := g (γ y) * maDensity (fun j y' => φ j (γ y')) y`, and `maDensity`/`cxHessian` are built from `fderiv ℝ (fderiv ℝ φ)`, which is $0$ where the function is not differentiable. The printed (c) defined $H_\C$ and $\mathrm{MA}$ only for $C^2$ functions, while (d) applies them to arbitrary $\varphi_c$, and the printed integral had no value in the non-integrable case. Principle C.1.6 requires the totality conventions to be explicit. Added to (d): MA by the formula of (c) with Fréchet derivatives $0$ at points of non-differentiability; fibre sum $0$ if infinitely many non-zero summands; integral $0$ if not Lebesgue integrable. No proof depends on this.

### res:P9.S1.R14 (WRONG)
Lean (`InterRes.lean`): `ResExistsStatement` returns `AnLogRes P J' e`, whose field
`snc : ∀ f a, f ∉ P → IsMultiHomog f a → (∀ z ∈ mcPts P, eval z f = 0 → z ∈ mcPts J) → ∃ r m W, IsSNC A ⟨U, …⟩ (fun x y => eval (lift x y) f) m W`,
with `IsSNC` (`IsPotentialOfFun.lean:152`): for every `x` there is `ψ` with `IsCompatChart A ψ`, `x ∈ ψ.source ⊆ U x`, an injective `σ : Fin r → Option (Fin e)`, `W k ∩ ψ.source = {y | ∃ i, σ k = some i ∧ ψ y i = 0}`, and a holomorphic non-vanishing `u` with `s x y = u y * ∏ k, (ψ y (σ k))^(m k)`. The printed clause "locally in charts of $\mathcal A$, a monomial in the coordinates times a non-vanishing holomorphic function" asks for the monomial form in the atlas charts themselves, which neither Lean nor the printed construction (R14.L1: charts adapted at their centre points only) provides, and it dropped the global components $W_k$ and multiplicities $m_k$. The clause now states `IsSNC` unfolded (letters $\mathsf t,\mathsf m_\nu,Z_\nu,\mathcal W,\psi,\sigma,\vartheta$, none reused in R14). The proof of (ii) goes through R14.L1–L4, whose printed arguments already produce adapted local coordinates and multiplicities independent of the point, so no Ledger was added.

### res:P9.S1.R08 (DEVIATION)
(a) Lean first root `PtsIndepStatement`: `IsSectionOn P A s → ptsIntegralAt P Ψ (pot L) (logNorm A s) = ptsIntegralAt P Ψ' (pot L) (logNorm A s)`; separately `PtsIntegralProjIndep.Statement` for `IsDegZeroSmooth g` (smooth on `U_cone` and invariant). The printed "(in particular $g=\log\norm{s}_{\bar A}$ …)" presented `logNorm` as a smooth invariant function, which is false at $s=0$. The conclusion is true for both classes, so the statement now lists them as alternatives. (d) Lean `PtsBilinear.Statement`: `ptsIntegral P (Fin.cons v (pot L)) (∑ u t) = ∑ ptsIntegral P (Fin.cons v (pot L)) (u t)` and `ptsIntegral P (Fin.cons (∑ u t) (pot L)) v = ∑ ptsIntegral P (Fin.cons (u t) (pot L)) v`. The printed sentence named $\mathsf v$ but never placed it, and "additive in $g=\sum\mathsf u_\alpha$ and in $\varphi=\sum\mathsf u_\alpha$" did not say what the other slot is. Replaced by the two displayed identities. The printed proof of (a) and (d) covers both forms.

### res:P9.S2.R03.L1 (WRONG, corrected in R02's definition)
Lean `GramChiDerivative.Statement`: `∀ … (n : ℕ) (V …) …, HasDerivAt (fun s => chiGram (W₀.lerp W₁ s) dV n e) ((n/2) * ∫ x, Weight.diff W₁ W₀ x * bergman (W₀.lerp W₁ t) dV V n x ∂dV.μ) t`, for all `n : ℕ` including $0$, with `bergman` (`BergmanObjects.lean:98`) defined for every `n`. The printed lemma says "Let $n\in\N$" and uses $B_n(V,W_t,dV)$, but R02 defined $B_n$ only "for $n\ge1$", so the formula was undefined at $n=0$. Fix: R02's definition sentence now reads "For $n\in\N$". R02(a), (b) keep their explicit $n\ge1$, and the printed proofs of R02 and R03.L1 work for $n=0$ unchanged.

### res:P9.S2.R06.L2 (DEVIATION)
Lean: `projDeg x e := IntermediateField.relfinrank (fnField (x ∘ e)) (fnField x)` with `fnField x := IntermediateField.adjoin ℚ {t | ∃ i j, t = x i / x j}`, and `fnTrace` is the trace from `fnField x` to `fnField (x ∘ e)`. The statement used $\Q(x)$, which is defined only in the proof of R05.L1. With the usual meaning (the field generated by the entries $x_i$) the degree can differ: for $x=(\sqrt2,\sqrt2t,2t)$, $t$ transcendental, $e=(0,1)$ is a projective frame, the ratio fields give $[\Q(t,\sqrt2):\Q(t)]=2=\deg(X_\Q)$, while $[\Q(\sqrt2,t):\Q(\sqrt2,t)]=1$. Added the definition of $\Q(\mathsf w)$ as the ratio field to the statement. Later uses (R06.L3, R06, R07.L2) follow R06.L2.

### res:P9.S2.R07.L2 (WRONG; needs proof repair)
Lean `TopPullFS.Statement`: `∀ D Ω κ I x m e, I.IsFamily → IsArithVar (coordIdeal ℤ x) (D + 1) → IsSmoothMetric m → IsProjFrame x e → IsPullFS x e m → top I x m D = projDeg x e * hhOf I D`, with no hypothesis $D\ge1$. The printed "(forcing $D\ge1$ by R01.L1)" is false: R01.L1(i) excludes only arithmetic varieties of dimension $0$, and $X=V((0))\subseteq\mathbb P^0_\Z$ ($\kappa=\{*\}$, $x=1$) is an arithmetic variety of dimension $1$ ($D=0$) with projective frame $e(0)=*$. Replaced by "(the case $D=0$ is allowed)". The printed proof cites R06.L2(i), which is stated only for $\Z$-linearly independent $x$ and $D\ge1$; R07.L2 assumes neither, and the Lean lemmas behind R06.L2(i) (`ProjFrameBasePtFree`, `ProjFrameImage`, `ProjFrameGraphDeg`, `ProjDegGenDeg`) need neither. The `Ledger` remark `rem:P9.S2.R07.L2.ledger` after the proof records this: basepoint-freeness, surjectivity, generic fibre degree and $r=\deg(X_\Q)$ must be supplied in that generality, including $D=0$.

## Notes (no change)
- res:P9.S1.R04(c): the "$\mathbb P^1$" test value $\int c_1=1$ corresponds in Lean to `LineTestStatement`, posed on the line $V(\mathsf x_2)\subseteq\mathbb P^2_\Z$ (outside the cone, statement only). The paper's value for $\mathbb P^1$ was recomputed and is correct.
- res:P9.S1.R11: "(the integrands with $\log\norm{s}_{\bar A}$ being defined outside the measure-zero locus where $s=0$)" is compatible with R04's $\log0:=0$, since the locus is null for the sheet integral.
- Several printed results add hypotheses that Lean does not need (for example conj-invariance in R03.L3(a), smoothness of $\bar N_j,\bar A'$ in R24.L1, and $\mathsf b\ge1$ in R05(c)). These only weaken the printed statements and were left unchanged.
