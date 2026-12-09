# Statement audit, batch FA9_02 (2 Dec 2026)

Scope: the 43 labels listed in the batch scope: `sections/P9_S2_c.tex` (17), `sections/P9_S2_d.tex` (13), `sections/P9_S2_e.tex` (7), `sections/P9_S2_f.tex` (6). Each printed statement was compared with the Lean statement of the first root on its `\Lean` line (`rhq.py sig/src`). The structures and predicates in these statements were unfolded: `HSMDatum`, `HSMBlockDatum`, `IsSmallGeneratedDatum`, `IsNefBigDatum`, `IsSemipositiveRel` (which includes `IsSmoothHerm`), `IsSmallH`, `IsBoundedAt`/`secNormAt`, `IsBoundedHOver`, `KH.GeneratesOn`, `KH.AmpleV`/`GeneratedV`, `KH.NefOnF`, `NefOnFibres`, `NefOnGeneric`, `NefOnGenericDeg`, `Birational`, `BlockBirational`, `IsBlockImage`, `PtBoundOn`, `LiesOver`, `MonomialsBounded`, `IsZariskiDense`, `HeightsSet.height`, `smallSectionCount` (= `log Nat.card`), `genIndex`, `chartIndexLog`, `curveRing`/`curveMul`, `vertR`, `HermLattice` (`degree`, `slope`, `lineDegree`, `subDegree`, `normalise`), `dualLattice`, `dualEmbMatrix`, `dualLine`, `IsSmoothVolume` (a probability measure), `ResExistsStatement`. The base notions defined in other units (`IsArithVar`, `chartLat`/`chartLatNm`, `genDeg`/`geomDeg`, `IsIntersectionFamily`, `arVolP`, `blockChi`/`resChi`) were taken as matching their paper definitions (P9.S1, P9.S2.R01); they were not re-audited here. `AllFam`/`IsFamily` and `IntersectionSystem`/`IsIntersectionSystem` were checked to be the same type and predicate.

Files changed:
- `sections/P9_S2_c.tex`: no changes (byte-identical to `build/scratch_audit_FA9_02/orig/P9_S2_c.tex`).
- `sections/P9_S2_d.tex`: `res:P9.S2.R15`, `res:P9.S2.R16.L1`, `res:P9.S2.R19` (statements only).
- `sections/P9_S2_e.tex`: `res:P9.S2.R21.L2` (statement, plus `Ledger` remark `rem:P9.S2.R21.L2.ledger` after its proof), `res:P9.S2.R23` (the maps $\iota_\tau$ renamed $\gamma_\tau$ in statement and proof).
- `sections/P9_S2_f.tex`: `res:P9.S2.R26.L1` (statement only).
- Diffs: `build/scratch_audit_FA9_02/P9_S2_{d,e,f}.diff`; originals in `build/scratch_audit_FA9_02/orig/`.

Recompilation (`build_section.py`):
- `P9_S2_d_audit`: OK, 23 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (82 undefined cross-section references).
- `P9_S2_e_audit`: OK, 24 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (95 undefined cross-section references).
- `P9_S2_f_audit`: OK, 10 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (27 undefined cross-section references).

Counts: **43** audited; **37** `EXACT`; **3** `DEVIATION`; **3** `WRONG`; **0** `NOT CHECKED`; **6** statements corrected; **1** needing proof repair (`res:P9.S2.R21.L2`).

## Table

| id | first Lean root | verdict | what differed | what you changed |
|---|---|---|---|---|
| res:P9.S2.R08.L1 | `ReciprocityTheory.GeometryOfNumbersTheory.isLittleO_pow_of_doubling_and_increment_bounds` | EXACT (the Lean hypotheses "∀δ>0, eventually ≤ δ n^{D+1}" are the printed little-o) | -- | -- |
| res:P9.S2.R08.L2 | `…GeometryOfNumbersTheory.hilbertSamuelDefect_projectiveSpace_abs_le` | EXACT ((i) is the root; (ii) is `…_succ_sub_isLittleO`; `chiP`, `monoNormSq`, `hsDefect` match, $\mu_\alpha>0$ so no `log 0`) | -- | -- |
| res:P9.S2.R08.L3 | `…HilbertSamuel.SecondVeronese.Statement` | EXACT (stronger: the printed "projective space of dimension $\binom{D+2}{2}-1$" is the construction of the proof, index set $\mathrm{Idx}_D$) | -- | -- |
| res:P9.S2.R08 | `…HilbertSamuel.HilbertSamuelProjective.Statement` | EXACT (`hhOf I D` = $I(\mathbb P^D;\bar{\cO}(1)_{FS}^{D+1})$, all $D\in\N$) | -- | -- |
| res:P9.S2.R14 | `…HilbertSamuel.SupBoundCount.full` | EXACT (all five parts: (a) `L2GramLattice.Statement`, (b) `SupBoundCount.Statement`, (c) `SublatticeDegree.Statement`, (d) `SmallSectionsNonzero.Statement`, (e) `Targets.NumberFieldBoxCount.Statement`; `genIndex` = printed $[L:B]_{\mathrm{gen}}$) | nit: in (d) the parenthesis "meaning that … generate the unit ideal" follows "small of level 1" but describes the generation condition; both conditions are printed | -- |
| res:P9.S2.R09.L1 | `…HilbertSamuel.BlockMetricChange.Statement` | EXACT | -- | -- |
| res:P9.S2.R09.L2 | `…HilbertSamuel.BlockImageDatum.Statement` | EXACT (stronger, proved: $d_0$ has the Fubini–Study metric on block $k_0$ and $m'=$ `linPullMetric N` as built in `BlockImageDatum.proof`; (iv) is `BlockImageTop.Statement` + `BlockImageGenDeg.Statement`, whose hypotheses hold for these $d_0,d'$) | -- | -- |
| res:P9.S2.R09 | `PositivityTheory.LocalParametersCuspidal.MB.HSM.theoremHSMBlock` | EXACT (conclusion = `TheoremHSMBlock.Statement`; the root's hypotheses `ArithIntersectionSystemStatement`, `ResKStatement` are the cited existence theorems, not hypotheses of the paper statement; printed $C>0$ is a harmless strengthening of $\exists C\in\R$) | -- | -- |
| res:P9.S2.R10 | `…HilbertSamuel.KleimanScheme.proof` | EXACT (origin C; (a) `KleimanScheme.Statement` with `AmpleV`, `NefOnF`; (b) `NefAmpleFibre`; (c) `NefAmpleGeneric`; (d) `KH.KleimanNefFStatement` and `NefPlusAmpleDegree`, $q\in\N$) | -- | -- |
| res:P9.S2.R11.L1 | `…HilbertSamuel.LiftSpread.proof` | EXACT (stronger, proved: printed "for all $t\in\N$"; Lean has $\exists t_0$, and `LiftSpread.proof` takes $t_0=0$) | -- | -- |
| res:P9.S2.R11.L2 | `…HilbertSamuel.LiftAtPrime.proof` | EXACT | -- | -- |
| res:P9.S2.R11.L3 | `…HilbertSamuel.LiftBirationalAmple.full` | EXACT | -- | -- |
| res:P9.S2.R11 | `…HilbertSamuel.LiftModel.Statement` | EXACT | -- | -- |
| res:P9.S2.R13.L1 | `…HilbertSamuel.NmSectionsRankBound.proof` | EXACT ("free" follows from `Module.Finite` and torsion-freeness in $\Omega$) | -- | -- |
| res:P9.S2.R13.L2 | `…HilbertSamuel.SmallSectionsSeparated.proof` | EXACT (stronger, proved: (iii) for every non-zero $u$ is `GridSeparation.Statement`; Lean root only separates distinct small sections; (ii) follows from (i) and smallness) | -- | -- |
| res:P9.S2.R13.L3 | `…HilbertSamuel.Packing.proof` | EXACT (printed $\#S\le(3e^b)^r$ avoids the `log 0` of the Lean form; the log form is stated for $S\neq\emptyset$) | -- | -- |
| res:P9.S2.R13 | `GlobalTheory.T.packing'` | EXACT (`PackingStatement`) | -- | -- |
| res:P9.S2.R15.L1 | `…HilbertSamuel.SectionNormSqExtension.Statement` | EXACT (`secNormAt` = printed infimum) | -- | -- |
| res:P9.S2.R15.L2 | `…Targets.LiftBlockDatum.Statement` | EXACT (stronger, proved: $P_0=\fp_{\tilde y}$ as in `LiftBlockDatum.proof`; probability volume by `IsSmoothVolume`; (iv) is `PowerBlockTop.Statement`) | -- | -- |
| res:P9.S2.R15 | `…Targets.AmpleCountAlongMultiples.StatementAmple` | DEVIATION | Lean: $\forall I\ \forall\eps\ \exists b$, eventually in $k$; printed: $\forall\eps\ \exists b$, eventually in $k$, with "$\hat N^{D+1}=I(\dots)$ for every $I$" at the end, i.e. a threshold uniform in $I$ (true by a sup argument, not what Lean states nor what the proof shows) | quantifier "for every arithmetic intersection system $I$" moved before "every $\eps>0$"; $\hat N^{D+1}:=I(X;\bar N,\dots,\bar N)$ |
| res:P9.S2.R16.L1 | `…HilbertSamuel.G2.Statement` | WRONG | (ii) printed $\forall\eps\ \exists\delta\ \forall p,q\ \forall I$ (one $\delta$ for all $I$); Lean has $I$ quantified first; uniformity in $I$ is not proved. Also $e$ (the section) and $e^C$, $c\,e^{pnC}$ (exponentials) in one statement | (ii) now "for every $I$ and every $\eps>0$ there exists $\delta>0$ such that for all $p,q\ge1$ with $p/q<\delta$"; exponentials written $\exp(C)$, $c\exp(pnC)$ |
| res:P9.S2.R16 | `…Targets.NefBigCountAlongMultiples.Statement` | EXACT (with `G6.StatementB` for the volume inequality) | nit: $k$ both the dummy of $\prod_{k\in K}$ and the multiple | -- |
| res:P9.S2.R17.L1 | `…HilbertSamuel.SmallSectionPointHeight.Statement` | EXACT (stronger, proved: printed $f$ is chosen before $I$; the proof's $f=GH$ does not depend on $I$) | -- | -- |
| res:P9.S2.R17 | `PositivityTheory.Pf1.MbRank.ShiftVolumeBound.of_ais` | EXACT ((b) = `ShiftVolumeBound.Statement`; (a) = `DenseBoundedHeight.Statement`, printed with $C,\mathcal F$ uniform in $I$, which `DenseCurves.main` does produce: its witnesses $mC_0+C_1$ and $\mathcal F$ are chosen without $I$) | -- | -- |
| res:P9.S2.R18 | `…HilbertSamuel.ArithmeticVolumeBig.proof` | EXACT (main inequality = `ArithmeticVolumeBig.Statement`; the extra "$\hat A^{D+1}\le0\le\widehat{\mathrm{vol}}_1$ when $\deg_a=0$" is proved in the printed proof) | -- | -- |
| res:P9.S2.R19.L1 | `…Targets.CurveIndexLinear.proof` | EXACT (stronger, proved: number field, order, (i) are `CurveFieldNumber`, `CurveRingFinite`, `CurveClosedPointChart`) | -- | -- |
| res:P9.S2.R19.L2 | `…Targets.CurveVertIndex.proof` | EXACT (`vertR` sums $m_W\deg_\emptyset\log\operatorname{char}$ over the minimal primes, all vertical; plain index = `genIndex` since $s(y)B\subseteq\Gamma_1(y,d)$) | -- | -- |
| res:P9.S2.R19.L3 | `…Targets.CurveCountLower.Statement` | EXACT (stronger, proved: printed $C$ uniform in $I$; the proof's $C$ depends only on $\Omega$ and $B$) | -- | -- |
| res:P9.S2.R19 | `…Targets.MoriwakiBigCurve.Statement` | WRONG | the core inequality is a correctly proved strengthening (Lean also assumes semipositivity, fibre-nefness, generic nefness), but the parenthesis asserted that smoothness and conjugation-invariance "hold whenever $\bar A$ is semipositive …, fibre-nef, and generically nef", which is false for conjugation-invariance | parenthesis rewritten: no further positivity assumed; the statement covers such $\bar A$ that are moreover semipositive, fibre-nef, generically nef |
| res:P9.S2.R20 | `PositivityTheory.Pf1.HilbertSamuelMoriwaki.moriwakiBig_outright` | EXACT ((a) = `MoriwakiBigStatement` with `NefOnGeneric` supplied by `NefOnGenericOfSemipos`; (b) = `Geo.BirationalPullbackPushforwardFormula`) | -- | -- |
| res:P9.S2.R21.L1 | `…HilbertSamuel.SuccessiveMinimaSpan.Statement` | EXACT | -- | -- |
| res:P9.S2.R21.L2 | `…HilbertSamuel.PowerBlockDatum.Statement` | WRONG | (iii) printed the resolution "off a boundary $J'=(1)$" and the datum $(\dots,(1),R',dV)$; Lean's boundary $J'$ comes from `ResExistsStatement` ($J'\subseteq\top$, $J'\not\subseteq\fp$), not $(1)$, and an empty boundary is impossible for singular $X_{\mathrm{add}}(\C)$. Hypothesis "as in R21.L1" left smallness of $w_\ell$ implicit (Lean: `IsSmallGeneratedDatum`) | (iii): multihomogeneous $J'\not\subseteq\fp_{y_{\mathrm{add}}}$, log-resolution of $(X_{\mathrm{add}},J')$, smooth probability volume, datum with $J'$; $w_\ell$ now "small sections"; Ledger remark after the proof |
| res:P9.S2.R21.L3 | `…HilbertSamuel.EuclideanSections.Statement` | EXACT ($I$ is the system fixed by the chunk conventions; $\varphi_\tau$ does not depend on $I$) | -- | -- |
| res:P9.S2.R22 | `…HilbertSamuel.ArithmeticVolumeNef.Statement` | EXACT ((a) = `ArithmeticHilbertSamuelUpperBound`, (b) = `ArithmeticHilbertSamuelUpperBoundNumberField`; real limsup well defined by packing and $\log\#\ge0$) | -- | -- |
| res:P9.S2.R23 | `…HilbertSamuel.G3.Statement` | DEVIATION | mathematics matches (a) `G3.Statement` and (b) `ArithmeticVolumeMultiplicative.Statement`, but the letter $\iota$ had two meanings in one statement: index sets $\iota_\kappa$ and the maps $\iota_\tau$ | maps renamed $\gamma_\tau$ (and $\gamma'_\tau$) in statement and proof |
| res:P9.S2.R24 | `…HilbertSamuel.MixedKleiman.Statement` | EXACT ((b) = `ArithKleiman.Statement`) | -- | -- |
| res:P9.S2.R25 | `GlobalTheory.CompanionTheory.Ar.Giv.hsLinks_of_use` | EXACT ((a) `SuccessiveMinimaLowerBound`, (b) `SuccessiveMinimaUpperBound`, (c) `ArithmeticIntersectionNonneg`: three of the six conjuncts of the root, as designed by the blueprint; `ArithmeticVolumeLowerBound` is R20, `ZhangLowerX` is the height form of (a), `DimX` is not stated here) | -- | -- |
| res:P9.S2.R26.L1 | `GroundTheory.Heights₂.Heights.DualLatticeBasisExists.proof` | DEVIATION | mathematics matches (`DualLatticeBasisExists`, `DualEmbBijective`, `DualArithVar`, `DualPtsOnPlane`, `DualLineSemipositive`, `DualLineConj`, `NefOfNonneg`, `DualPointLineDegree`), but $T$ was both the index set of the basis and the indeterminates $T_1,\dots,T_i$ | indeterminates renamed $\mathsf t_1,\dots,\mathsf t_i$ |
| res:P9.S2.R26.L2 | `…Heights.DualTopMetricChange.proof` | EXACT (with `DualGeomDegStandard`; $g_{\mathrm{std}}$ = `geomDeg` of $\mathrm{Gr}(1,i)$) | -- | -- |
| res:P9.S2.R26.L3 | `…Heights.DualTopLatticeChange.proof` | EXACT (Lean has the factor $g_{\mathrm{std}}$ on $\widehat{\deg}(\bar F_{\mathrm{std}})$; $g_{\mathrm{std}}=1$ is justified in the proof via `GrassFibreDegree` and P9.S1.R12(a)) | -- | -- |
| res:P9.S2.R26.L4 | `…Heights.DualTopStandard.proof` | EXACT (stronger, proved: identification with $\mathbb P^{i-1}$ by `GrassLinesProj`, $g_{\mathrm{std}}=1$ by `GrassFibreDegree`) | -- | -- |
| res:P9.S2.R26.L5 | `…Heights.GrassHeightBound.proof` | EXACT (the case $f=j=1$, $m=i-1$ of the root: bound $(i)\cdot\tfrac12\log i\cdot g_{\mathrm{std}}$ with $g_{\mathrm{std}}=1$; the root's hypothesis is R25(b)) | -- | -- |
| res:P9.S2.R26 | `GlobalTheory.CompanionTheory.Ar.Giv.lineOfLargeDegree_of_use` | EXACT (`LineOfLargeDegree.Statement`; `slope`, `lineDegree`, `degree` = printed $\hat\mu$, $\widehat{\deg}_{\bar F}(K'v)$, $\widehat{\deg}$; the root's hypotheses are statements proved in the archive) | -- | -- |

## Details for DEVIATION and WRONG

### res:P9.S2.R15 (DEVIATION)

Lean (`GroundTheory.Heights₂.Heights.Targets.AmpleCountAlongMultiples.StatementAmple`):
```
∀ … (II : IntersectionSystem), 1 ≤ D → IsIntersectionSystem II → IsArithVar (mCoordIdeal y) (D + 1) → Birational y →
  P0 ≤ mCoordIdeal y → IsSemipositiveRel P0 (mCoordIdeal y) N → IsConjInvariantH N →
  KH.AmpleV ℚ (KH.genIdeal y) N.a → (∃ c : ℕ, 1 ≤ c ∧ KH.AmpleV ℚ (KH.genIdeal y) (c • N.a - fun _ => 1)) →
  (∀ ℓ : ℕ, ℓ.Prime → KH.AmpleV (ZMod ℓ) (fibreIdeal ℓ y) N.a) →
  ∀ ε : ℝ, 0 < ε → ∃ b : ℕ, 1 ≤ b ∧ ∀ᶠ k : ℕ in atTop,
    (II K ι (mCoordIdeal y) (D + 1) (fun _ => N) - ε) * (((b * k : ℕ) : ℝ) ^ (D + 1) / (D + 1)!) ≤
      smallSectionCount (IsSmallH (mCoordIdeal y) y N) (chartLat y N.a) (b * k)
```
The intersection system is quantified first; $b$ and the threshold in $k$ may depend on it. The printed statement placed "for every arithmetic intersection system $I$" after the inequality, which reads as one threshold for all $I$. That reading is true (take $I_0$ with $\hat N_{I_0}^{D+1}>\sup_I\hat N_I^{D+1}-\eps/2$; the supremum is finite by the packing bound), but neither Lean nor the printed proof (which applies P9.S2.R09 with one system) gives it. Corrected to Lean's order; the proof covers the corrected statement, and its consumer (proof of R16) uses a fixed $I$.

### res:P9.S2.R16.L1 (WRONG)

Lean (`GroundTheory.Heights₂.Heights.HilbertSamuel.G2.Statement`):
```
∀ … (II : IntersectionSystem), 1 ≤ D → IsIntersectionSystem II → IsArithVar (mCoordIdeal y) (D + 1) → Birational y →
  IsNefBigDatum P0 y D M →
  ∃ (k : ℕ) (e : Ω) (C : ℝ), 1 ≤ k ∧ 0 ≤ C ∧ e ≠ 0 ∧ e ∈ chartLat y ((k : ℤ) • M.a - 1) 1 ∧
    IsBoundedH (mCoordIdeal y) y (HermLine.zcomb M (fsH ι) k (-1)) 1 (Real.exp C) e ∧
    (∀ p q : ℕ, 0 < p → k * p < q → … ∧ ∀ (n : ℕ) (s : Ω), s ∈ chartLat y (…).a n →
       s * e ^ (p * n) ∈ chartLat y M.a (q * n) ∧
       ∀ c : ℝ, IsBoundedH … n c s → IsBoundedH (mCoordIdeal y) y M (q * n) (c * Real.exp ((p * n : ℕ) * C)) (s * e ^ (p * n))) ∧
    ∀ ε : ℝ, 0 < ε → ∃ δ : ℝ, 0 < δ ∧ ∀ p q : ℕ, 0 < p → 0 < q → (p : ℝ) / q < δ →
      |II … (zcomb M (fsH ι) (q - k*p) p) / q ^ (D + 1) - II … M| < ε ∧ |genDeg … / q ^ D - genDeg … M.a| < ε
```
Printed (ii) was "for every $\eps>0$ there exists $\delta>0$ such that for all $p,q\ge1$ with $p/q<\delta$ and every arithmetic intersection system $I$ …", i.e. one $\delta$ for all systems. The proof writes $I(X;\bar N_{q,p}^{D+1})/q^{D+1}$ as a polynomial in $p/q$ whose coefficients $I(X;\bar M^{D+1-j},\bar H_{\mathrm{FS}}^j)$ depend on $I$, so $\delta$ depends on $I$; uniformity over all systems is neither in Lean nor proved. Corrected to "for every $I$ and every $\eps>0$ there exists $\delta>0$ …". The objects $k_0,e,C$ stay before $I$ (they come from P9.S2.R12, which does not involve $I$: a correctly proved strengthening). Second fault: the letter $e$ denoted the section and the exponential ("$e$ is $e^C$-bounded", "$c\,e^{pnC}$-bounded" next to "$s\,e^{pn}$"); the exponentials are now written $\exp(C)$, $c\exp(pnC)$ (Lean `Real.exp C`, `Real.exp ((p*n)*C)`). The printed proof covers the corrected statement; no Ledger needed.

### res:P9.S2.R19 (WRONG)

Lean (`GroundTheory.Heights₂.Heights.Targets.MoriwakiBigCurve.Statement`):
```
∀ … (II : IntersectionSystem), IsIntersectionSystem II → IsArithVar (mCoordIdeal y) (0 + 1) → Birational y →
  P0 ≤ mCoordIdeal y → IsSemipositiveRel P0 (mCoordIdeal y) A → IsConjInvariantH A →
  NefOnFibres (mCoordIdeal y) A.a → NefOnGeneric (mCoordIdeal y) A →
  II K ι (mCoordIdeal y) (0 + 1) (fun _ => A) ≤ arVolP (IsSmallH (mCoordIdeal y) y A) (chartLat y A.a) 1 0
```
The printed theorem assumes only "smooth conjugation-invariant", a correctly proved strengthening (its proof uses P9.S2.R19.L3, whose Lean form `CurveCountLower.Statement` needs only `IsSmoothHerm` and `IsConjInvariantH`, and the packing bound). But the parenthesis said that this hypothesis "holds whenever $\bar A$ is semipositive relative to $\fp_0$, fibre-nef, and generically nef": semipositivity implies smoothness (`IsSemipositiveRel` contains `IsSmoothHerm`) but nothing implies conjugation-invariance, so the printed sentence is false and invites applying the theorem without conjugation-invariance. Rewritten: no further positivity is assumed; the statement covers such $\bar A$ that are moreover semipositive, fibre-nef and generically nef (vacuous here). Proof unaffected.

### res:P9.S2.R21.L2 (WRONG; proof repair needed)

Lean (`GroundTheory.Heights₂.Heights.HilbertSamuel.PowerBlockDatum.Statement`):
```
∀ … , 1 ≤ D → IsArithVar (mCoordIdeal y) (D + 1) → Birational y → IsSmallGeneratedDatum P0 y D A → IsConjInvariantH A →
  ∃ (m N : ℕ) (v : Fin N → Ω) (d : HSMBlockDatum D (Option K) (addIdx ι N) Ω) (μ : Measure _),
    1 ≤ m ∧ d.y = addBlock y v ∧ d.k₀ = none ∧ (∀ j, v j ∈ chartLat y A.a m) ∧ KH.GeneratesOn y (m * A.a) v ∧
    (norm identity) ∧ (∀ᶠ q in atTop, chartLat y A.a (m * q) = secM d.y (blockDeg none q)) ∧
    IsProbabilityMeasure μ ∧ μ (mcPts (mCoordIdeal y))ᶜ = 0 ∧ IsZariskiDenseMeasure (mCoordIdeal y) μ ∧
    ∀ q f, IsMultiHomog f (blockDeg none q) → sectionL2Norm μ y A (m * q) (aeval d.y f) = blockL2Norm d q f
```
`PowerBlockDatum.proof` builds `d.J := J'` from
```
obtain ⟨J', -, -, -, ⟨R'⟩⟩ := hE (Option K) (addIdx ι N) (mCoordIdeal (addBlock y v)) ⊤ D hArv …
```
with `ResExistsStatement`: `∃ J', J' ≤ J ∧ IsMultiHomogIdeal J' ∧ ¬ J' ≤ P ∧ Nonempty (AnLogRes P J' e)`. So the boundary is some $J'\not\subseteq\fp_{y_{\mathrm{add}}}$, not $(1)$; the printed "(iii) … off a boundary $J'=(1)$ … datum $(\dots,(1),R',dV)$" claims a resolution bijective over all of $X_{\mathrm{add}}(\C)^{\mathrm{cone}}$, which fails when $X_{\mathrm{add}}(\C)$ is singular. P9.S1.R14(ii), as printed, also only gives $J'\subseteq J$. Corrected (iii) to "a multihomogeneous ideal $J'\not\subseteq\fp_{y_{\mathrm{add}}}$, an analytic log-resolution $R'$ of $(X_{\mathrm{add}},J')$, a smooth probability volume $dV$ on $R'$ making $(y_{\mathrm{add}},\kappa_{\mathrm{new}},\bar B,\fp_{y_{\mathrm{add}}},J',R',dV)$ a block datum". (Taking $P_0=\fp_{y_{\mathrm{add}}}$ is legitimate: Lean's $P_0'\le\fp_{y_{\mathrm{add}}}$, and semipositivity relative to a smaller ideal implies it relative to $\fp_{y_{\mathrm{add}}}$, since cone tangents of $V(\fp_{y_{\mathrm{add}}})$ are cone tangents of $V(P_0')$.) Also made explicit that $w_1,\dots,w_{\mathsf q}$ are small (Lean `IsSmallGeneratedDatum.gen` includes `IsSmallH … 1 (w j)`; R21.L3 inherits these hypotheses and its proof uses the smallness). Ledger `rem:P9.S2.R21.L2.ledger`: Step 3 of the proof still uses $J'=(1)$ and must be rewritten with the $J'$ of P9.S1.R14(ii), running the Zariski-density argument through the lifts over $X_{\mathrm{add}}(\C)^{\mathrm{cone}}\setminus V(J')$ (dense since $J'\not\subseteq\fp_{y_{\mathrm{add}}}$).

### res:P9.S2.R23 (DEVIATION)

Lean (a) `GroundTheory.Heights₂.Heights.HilbertSamuel.G3.Statement` (hypotheses `IsNefBigDatum P0 y D M`, `IsSmallGeneratedDatum P0' y D L'`, `IsConjInvariantH L'`, `1 ≤ a`, `iota : ℕ → Ω →+ Ω` injective on `chartLat y M.a n` and mapping into `chartLat y L'.a n` for `a ∣ n`, and for every `η>0` an open `O` with `mcPts ⊆ closure (O ∩ mcPts)` on which `PtBoundOn … (Real.exp (n*η)) f (iota n f)`; conclusion `II … M ≤ II … L'`) and (b) `ArithmeticVolumeMultiplicative.Statement` (adds `F`-linearity of `iota n`, `LiesOver`, `Λ`, `t`, `IsBoundedHOver … Λ (w j)`, bound `Real.exp (n * (t sg + η))` over `LiesOver y sg`, conclusion with `(∑ t)/card(F →+* ℂ)`) match the printed (a), (b) hypothesis by hypothesis. The fault is notation: $X\subseteq\prod_\kappa\mathbb P^{\iota_\kappa-1}$, $O\subseteq\C^{\Sigma_\kappa\iota_\kappa}$ and "additive maps $\iota_\tau\colon\Omega\to\Omega$" in one statement. The maps are now $\gamma_\tau$ (and the auxiliary $\iota'_\tau$ of the proof $\gamma'_\tau$), replaced in statement and proof (8 lines, all inside R23; $\gamma$ is not otherwise used in R23).

### res:P9.S2.R26.L1 (DEVIATION)

Lean: `DualLatticeBasisExists.Statement` (`∃ T, Nonempty (Module.Basis T ℤ (dualLattice F))`), `DualEmbBijective.Statement`, `DualArithVar.Statement` (`1 ≤ i → IsArithVar (dualIdeal b) i`, with `dualLatticeCoord b p = ∑ j, C (b p.2 j) * X j` in `ProjField K i = FractionRing (MvPolynomial (Fin i) K)`), `DualPtsOnPlane.Statement`, `DualLineSemipositive.Statement` (`IsSemipositiveRel ⊥ (dualIdeal b) (dualLine F b hb)`), `DualLineConj.Statement`, `NefOfNonneg.Statement`, `DualPointLineDegree.Statement`. All four printed parts agree (uniqueness of $\sigma$ in (ii) follows from $R_{\mathcal B}(z)\ne0$). The fault is notation: $T$ is the index set of the basis ($\iota\in T$, $\mathbb P^{\abs T-1}$) and also the indeterminates $T_1,\dots,T_i$ in (ii). The indeterminates are now $\mathsf t_1,\dots,\mathsf t_i$ (they occur only in the statement).

## Notes (no change)

- res:P9.S2.R14 (d): the parenthesis "(meaning that … generate the unit ideal …)" stands after "small of level 1" but describes the generation of $\cO(a)$; both conditions are printed.
- res:P9.S2.R15, res:P9.S2.R16: the letter $k$ is the dummy of $\prod_{k\in K}$ and the multiple $k\in\N$ in the same statement (bound variable; not changed).
- res:P9.S2.R09, res:P9.S2.R17, res:P9.S2.R26: the first roots take classical existence statements (`ArithIntersectionSystemStatement`, `ResKStatement`, `HSUse`, `MoriwakiBigStatement`) as hypotheses; these are cited or proved elsewhere and are correctly not printed as hypotheses.
