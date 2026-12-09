# P9_S1_b evidence (chunk P9_S1_b: Part IX, Section 1, units P9.S1.R11, R15, R16, R17, R18, R19, R20, R21)

Output: `E:/Riemann Hypothesis/paper/tex/sections/P9_S1_b.tex` (body only; chunk 2 of 3 of Section 1 "Arithmetic intersection numbers in the form used", no `\section` header).

Build (final post-repair):
`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P9_S1_b.tex" --name P9_S1_b`
-> `OK  P9_S1_b  pages=24` (planned ~21.5 pages; ceiling ~34 pages); undefined control sequences: `0`; multiply defined labels: `0`; overfull boxes > 10pt: `0 (max 3pt)`.
All `49` undefined references point to other sections of the paper (`res:P9.S1.R01`–`R04`, `res:P9.S1.R01.L1`, `res:P9.S1.R02.L1`, `res:P9.S1.R06`–`R10` from chunk `P9_S1_a`, and `res:A.9.2`, `res:A.9.4`, `res:A.9.5` from Part XV Section 9 `P15_S9.tex`). Zero undefined internal references.

Evidence key:
- `PROOF-READ`: Lean declaration signature AND full proof body / definition body read directly.
- `STATEMENT-READ`: Lean signature (and unfolded structure/predicate definitions) read directly; proof body not read in full.

---

## Added helper results (Split REQUIRED on P9.S1.R19)
- `res:P9.S1.R19.L1` (Lemma: Regularisation limits and semipositive monotonicity; Origin F) — bundles `HorizNotMem`, `PtsMonoSemiPos`, `SheetHessPSD`, and `PtsRegLimit`.
- `res:P9.S1.R19.L2` (Lemma: Curvature lower bound for regularised sections and semipositive twisting; Origin F) — bundles `TorusInvLevi`, `RegCurvBound`, and `SemiPosTwist`.
- `res:P9.S1.R19.L3` (Lemma: One-sided inequality and slot additivity for $\operatorname{De}$; Origin F) — bundles `DeLeSemiPos` and `DeSlotAdd`.

---

## Per-unit evidence and statement pass

### P9.S1.R11 (Theorem: Poincaré–Lelong formula; Origin F, Mode reduce, Ready A)
- `PROOF-READ`: `PositivityTheory.Tls2.Pl.poincareLelong_of_leaves`, `PositivityTheory.Tls2.Pl.poincareLelong_of`, `PositivityTheory.Tls2.Pl.poincareLelong`, `GroundTheory.Heights₂.Heights.Targets.PoincareLelongAlt.of_found`, `GroundTheory.Heights₂.Heights.Targets.PoincareLelongRegularised.proof`, `GroundTheory.Heights₂.Heights.Targets.PoincareLelongLimit.proof`, `GroundTheory.Heights₂.Heights.Targets.LelongSectionLimit.proof`, `GroundTheory.Heights₂.Heights.Targets.LelongChartLimit.proof`, `PositivityTheory.Tls2.Pl.ptsAbsMeasurable`, `GroundTheory.Heights₂.Heights.Targets.log_regLine_tensor`, `GroundTheory.Heights₂.Heights.Inter.ptsIntegral_add_first_log`, `GroundTheory.Heights₂.Heights.Targets.LocalMultComap.proof`.
- `STATEMENT-READ`: `ReciprocityTheory.ChartRestriction.G.Geo.ArithmeticPoincareLelongFormula`, `GlobalTheory.CompanionTheory.Hypotheses₂.PoincareLelongInv`, `GroundTheory.Heights₂.Heights.Targets.regLine`, `PositivityTheory.Tls2.Pl.stokesOnVariety`, `PositivityTheory.ResPlug.FromRes.resK` (verified unused).
- Route: Follows the resolution-free proof in the formalization directly from `P9.S1.R07`–`R10` via the regularised bundle $\bar R_\tau(\bar A,s)$, Stokes's theorem (`R09`~(b)) at $\tau>0$, dominated convergence (`R07`) on the left, additivity (`R08`~(d)) and Segre-chart reduction (`R08`~(b),(c)) to the polynomial Lelong limit (`R10`~(b)) on the right. Notes `res:A.9.4`~(a) as the conjugation-invariant classical counterpart.
- Disagreements (sketch vs Lean):
  1. `results_part9.jsonl` lists `PositivityTheory.ResPlug.FromRes.resK` in `lean_roots`, but `PoincareLelong/Development.lean` proves `poincareLelong_of_leaves` and `poincareLelong` cleanly from `PtsIntegrableStatement`, `PtsAddStatement`, `StokesStatement`, and `AffineLimitStatement` without any resolution of singularities; `resK` is not in the proof cone and is excluded from `\Lean{...}`.
  2. `PoincareLelongInv` adds `IsConjInvariantH` on the Hermitian bundles and immediately applies `ArithmeticPoincareLelongFormula`; stated as the concluding sentence of the theorem.
- Extra deps used beyond `results_part9.jsonl`: `A.9.4` (classical orientation), `P9.S1.R07`, `P9.S1.R08` (all others in `deps`).
- STATEMENT PASS: `ArithmeticPoincareLelongFormula` and `poincareLelong` require `IsArithVar P (D+2)`, `IsSmoothHerm` on `L_j, A, B` with `B.a = 0`, and `IsSectionOn P A s`. Matches printed statement (cone domain / `{s=0}` null locus clarified as in `R04`). PASS.

### P9.S1.R15 (Lemma: Avoidance and components; Origin F, Mode prove, Ready B)
- `PROOF-READ`: `GroundTheory.Heights₂.Heights.Inter.AvoidRing.exists_form_avoid`, `ReciprocityTheory.ChartRestriction.G.AI.I2.AvoidStatement`, `ReciprocityTheory.ChartRestriction.G.Geo.DivSuppArithStatement`, `GlobalTheory.CompanionTheory.Ar.Pub.fibreComp`, `ReciprocityTheory.ChartRestriction.G.AI.I2.FibreCompStatement`, `ReciprocityTheory.ChartRestriction.G.Geo.isMultiHomogIdeal_of_mem_minimalPrimes`, `ReciprocityTheory.ChartRestriction.G.Geo.mvPolynomialInt_dimFormula`.
- `STATEMENT-READ`: `ReciprocityTheory.ChartRestriction.G.Geo.divSuppArith`.
- Route: (a) Prime avoidance over any `CommRing` proved by reducing $\mathcal S=\emptyset$ vacuously ($s=0$) and for $\mathcal S\ne\emptyset$ to maximal elements $\mathcal T\subseteq\mathcal S$, forming separating products $c_W=\prod_{W'\ne W}g_{W,W'}$ and multiplying by non-vanishing monomials $\mathsf m_W$. (b) Multihomogeneity of minimal primes over homogeneous ideals + domain non-zeroness $\overline W\ne(0)$ with Krull PIT ($\operatorname{ht}(\overline W)=1$) + dimension formula over $\Z$, plus reduction mod $p=\operatorname{char}(W)$.
- Disagreements: Sketch states (a) over $\Z$; Lean (`AvoidRing.exists_form_avoid`) states and proves it over an arbitrary `CommRing`. Printed statement keeps the full `CommRing` generality.
- Extra deps used: none (`P9.S1.R01`, `R03` are in `deps`).
- STATEMENT PASS: Checked against `AvoidStatement`, `AvoidRing.exists_form_avoid`, `DivSuppArithStatement`, `FibreCompStatement`. PASS.

### P9.S1.R16 (Theorem: Intersection numbers over a field and vertical degrees; Origin C, Mode cite, Ready C)
- `PROOF-READ`: `GroundTheory.Heights₂.Heights.Targets.ExistsUnique.full`, `GroundTheory.Heights₂.Heights.Inter.GeoNumCut.full` (`PGeoNumCut.lean`), `ReciprocityTheory.ChartRestriction.G.Geo.geoNum` (definition), `GroundTheory.Heights₂.Heights.geoNumStatement`.
- `STATEMENT-READ`: `ReciprocityTheory.ChartRestriction.G.AI.I1.IsFieldIntersection`, `ReciprocityTheory.ChartRestriction.G.AI.I1.ExistsUniqueStatement`, `GroundTheory.Heights₂.Heights.Targets.existsUniqueAll`, `GroundTheory.Heights₂.Heights.Targets.SymmStatement.of_type`, `ReciprocityTheory.ChartRestriction.G.AI.I1.MultilinStatement`, `GroundTheory.Heights₂.Heights.Inter.GeoNumCut.Statement`, `GroundTheory.Heights₂.Heights.NumbersDVR.intNum`, `GroundTheory.Heights₂.Heights.HilbertSamuel.genDeg`.
- Route: Classical citation (`res:A.9.2`~(e); Snapper–Kleiman / Fulton) for existence, uniqueness, symmetry, multilinearity, and generic degree of $I_F$ over a field $F$ (noting chart independence in $D=0$ from uniqueness); plus Lean identification $\deg_{\mathsf a}(V)=I_{\F_p}(\overline V;\mathsf a)$ (`geoNumStatement`) and the vertical cutting formula (`GeoNumCut.full`).
- Disagreements: None. The auxiliary `intNum` in `NumbersDVR` / `HilbertSamuel` and `genDeg` match the Snapper polynomial mixed-difference characterization; `geoNum` matches `I_{\F_p}` via `geoNumStatement`.
- Extra deps used: `A.9.2` (classical citation). (`P9.S1.R03` is in `deps`.)
- STATEMENT PASS (Ready C): Unfolded `ReciprocityTheory.ChartRestriction.G.AI.I1.IsFieldIntersection` (`MRingOver F ι`, `IsProjVarF V d` = `IsMultiProjPrime V` + `ringKrullDim = d + |K|`, base case $D=0$ via `Module.finrank F (MRingOver F ι ⧸ chartIdeal V i)`, inductive step via `ratDiv V g_1 g_2 = divCycle V g_1 - divCycle V g_2` for multidegrees $\alpha - \beta = \mathsf a_D$), `geoNum`, `SymmStatement.of_type`, `I1.MultilinStatement`, `GeoNumCut.Statement`, `genDeg`. Zero Lean identifiers in printed statement. PASS.

### P9.S1.R17 (Proposition: Commutativity of proper intersections of two divisors; Origin F, Mode prove, Ready B)
- `PROOF-READ`: `GroundTheory.Heights₂.Heights.Inter.SwapCycles.full`, `GroundTheory.Heights₂.Heights.Inter.SwapCycles.proof`, `ReciprocityTheory.ChartRestriction.G.ArakelovGeometry.card_le_dim`, `ReciprocityTheory.ChartRestriction.G.AI.dimOneFormula`, `ReciprocityTheory.ChartRestriction.G.AI.length_coker_eq_ker_add_dimOneOrderSum`, `ReciprocityTheory.ChartRestriction.G.AI.length_ker_swap`, `ReciprocityTheory.ChartRestriction.G.AI.length_ker_ne_top`, `ReciprocityTheory.ChartRestriction.G.AI.length_quotient_pair_formula`, `ReciprocityTheory.ChartRestriction.G.AI.length_two_generator_quotient`, `ReciprocityTheory.ChartRestriction.G.AI.LocalLengthMultiplicativity` (def).
- `STATEMENT-READ`: `GroundTheory.Heights₂.Heights.Inter.SwapCycles.Statement`.
- Route: Case $D=1$ gives both sides $0$ using $\dim(\Z[\mathsf x]/U)\ge\abs{K}$ (`card_le_dim`). Case $D\ge2$: (Step 1) `s' ∉ W` by height $\le1$, common minimal primes of $\fp+(s,s')$ by strict-inclusion Krull dimension drop (\cref{res:P9.S1.R15}~(b)); (Step 2) localisation to the $2$-dimensional Noetherian local domain $\mathcal O_U=(\Z[\mathsf x]/\fp)_{U/\fp}$; (Step 3) full Noetherian prime-filtration proof of the $1$-dimensional length identity (following `length_coker_eq_ker_add_dimOneOrderSum`; cf.\ Fulton, *Intersection Theory*, Lemma A.2.7) and symmetric kernel isomorphism (`length_ker_swap`, `length_ker_ne_top`).
- Disagreements: None (`P9.S1.R15` is used for component dimensions, though not listed in `deps` of `R17`).
- Extra deps used: `P9.S1.R15` (removed spurious `A.9.5` citation).
- STATEMENT PASS: Matches `SwapCycles.Statement` (`IsArithVar P D`, $D\ge1$, `IsMultiHomog` and non-membership for `s, s'`, disjoint `divSupp`). PASS.

### P9.S1.R18 (Proposition: Dimension one: product formula; Origin F, Mode prove, Ready B)
- `PROOF-READ`: `GroundTheory.Heights₂.Heights.AutoClose.Inter_R1Indep`, `GroundTheory.Heights₂.Heights.Inter.RegularityIndependence.proof`, `RegularityProductFormula.proof`, `RegularityLocalProduct.proof`, `RegularityFormula.proof`, `RegularityLocal.proof`, `RegularityFunctionFieldNumber.proof`, `RegularityFunctionFieldNumber.card_add_two_le`, `RegularityValuationCentre.proof`, `RegularityIntegral.proof`, `RegularityDenominator.proof`, `LocRingPow.proof`, `RegularityOrder.order_of_integral`, `RegularityLocalPrime.proof`, `RegularityLocalize.proof`, `LocRingInj.le_of_locRing_eq`, `LocRingInj.proof`, `RegularityMaximalSurjective.proof`, `RegularityMaximalSpectrum.proof`, `regularityDehomogenization_holds.proof`, `regularityLocalDimension_holds.proof`, `regularityLocalResidue_holds.proof`, `regularityLocalResidue_holds.chart_field_card`, `regularityLocalCardinality_holds.proof`, `regularityEmbedding_holds.proof`, `ReciprocityTheory.ChartRestriction.G.AI.index_thm`.
- `STATEMENT-READ`: `ReciprocityTheory.ChartRestriction.G.AI.IndexStatement`, `ReciprocityTheory.ChartRestriction.G.AI.I2.DimensionOneRationalSectionIndependence`, `ReciprocityTheory.ChartRestriction.G.AI.I2.DimensionOneRationalSectionsFromIndex`.
- Route: First proves `(b)` (index theorem $\#(\mathcal O/c\mathcal O)=\abs{N_{F/\Q}(c)}$ via determinant of multiplication on $\mathcal O\otimes_\Z\Q=F$). Then proves `(a)`: all divisor components are vertical (`R15`~(b) + `R01.L1`~(i)), $s,s'$ never vanish on $W(\C)^{\mathrm{cone}}$, $\int_{W(\C)}$ at $e=0$ equals sum over orbit representatives $R_\C$ (`R04`~(d), `R06`); Step 1 proves the multihomogeneous function field $K(W)$ is a number field (`card_add_two_le`), and $\mathcal O(W)=\bigcap_v R_v$ is a full-rank $\Z$-order (`RegularityValuationCentre` + `RegularityDenominator`); Step 2 establishes $R_v=\mathcal O(W)_{\mathfrak q_v}$ and the bijection $v\leftrightarrow\mathfrak q_v$ with $\operatorname{MaxSpec}\mathcal O(W)$ (`RegularityLocalize` + `RegularityLocalPrime` + `LocRingInj` + `RegularityMaximalSurjective`); Step 3 applies `(b)` to $\xi c,c\in\mathcal O(W)$ ($\xi=\bar s/\bar s'$), identifies local quotients with $\mathsf m_v(s)\deg_\emptyset(v)\log\operatorname{char}(v)$ via flat base change, $\dim R_v=1$, and $R_v/\mathfrak m_v\cong\mathbf k(v)$ (`regularityDehomogenization_holds` + `regularityLocalDimension_holds` + `regularityLocalResidue_holds`), and identifies complex embeddings $K(W)\hookrightarrow\C$ with $R_\C$ (`regularityEmbedding_holds`).
- Disagreements (sketch vs Lean):
  1. `ReciprocityTheory.ChartRestriction.G.AI.I2.DimensionOneRationalSectionsFromIndex` (listed in `lean_roots`) is an unproved `Prop` (`IndexStatement -> DimensionOneRationalSectionIndependence`, `reach=0`). The actual proved theorem in Lean is `GroundTheory.Heights₂.Heights.AutoClose.Inter_R1Indep`, which is what we reconstruct.
  2. `DimensionOneRationalSectionIndependence` does not require $\bar A$ to be smooth (`A : HermLine ι`); printed statement drops the superfluous smooth hypothesis, defines $\mathbf k(v)$ without notation clash against $\kappa\in K$, and restricts $g$-invariance to $W(\C)^{\mathrm{cone}}$.
- Extra deps used: `P9.S1.R01.L1`, `P9.S1.R06`, `P9.S1.R15` (plus `R01`, `R03`, `R04` already in `deps`).
- STATEMENT PASS: Statement covers `DimensionOneRationalSectionIndependence` (as `(a)`, adding the intermediate orbit sum `R_\C` and non-vanishing properties proved along the way) and `IndexStatement` (as `(b)`). PASS.

### P9.S1.R19 (Proposition: Reciprocity law for two sections; Origin F, Mode prove, Ready A, Split REQUIRED)
Split into helper lemmas `res:P9.S1.R19.L1`, `res:P9.S1.R19.L2`, `res:P9.S1.R19.L3`, followed by `res:P9.S1.R19`.
- `PROOF-READ`:
  - `Inter/InterSt.lean`: `De` definition, `De_swap`
  - `Inter/HorizNotMem.lean` (`HorizNotMem.full`), `Inter/StPtsMonoSemiPos.lean` (`PtsMonoSemiPos.of_remaining`), `Inter/SheetHessPSD.lean` (`SheetHessPSD.proof`), `Inter/PLelongSectionLimit.lean` (`PtsRegLimit.proof`), `ReciprocityTheory.AnForm.M.hessC_posSemidef`, `ReciprocityTheory.AnForm.hessC_eq_leviC`
  - `Inter/PTorusInvLevi.lean` (`TorusInvLevi.proof`), `Inter/RegularizedCurvature.lean` (`RegularizedCurvature.log_sum_ineq`, `log_norm_pluriharmonic`), `Inter/StRegCurvBound.lean` (`RegCurvBound.full`), `GroundTheory.Heights₂.Heights.HilbertSamuel.Closed.Inter.SemiPosTwist`, `isSmoothHerm_regLine`, `logNorm_le_log_regLine_h`
  - `Inter/PDeLeSemiPos.lean` (`DeLeSemiPos.proof`, `ptsIntegral_add_first_log`), `Inter/PRSlotAdd.lean` (`DeSlotAdd.proof`), `Inter/NotLtLtOfMemMinimalPrimes.lean` (`ptsIntegral_comp_perm`), `Inter/DeEqZeroOfSemiPosOff.lean` (`De_eq_zero_of_semiPos_off`), `Inter/ProjectiveLineTwo.lean` (`ProjectiveLineTwo.proof`)
  - `ReciprocityTheory.ChartRestriction.G.Geo.SectionSpaceSymmetry` (proof body read in `ProjectiveLineTwo` / assembly)
- `STATEMENT-READ`: `HorizNotMem.Statement`, `PtsMonoSemiPos.Statement`, `PtsRegLimit.Statement`, `TorusInvLevi.Statement`, `RegCurvBound.Statement`, `SemiPosTwist.Statement`, `DeLeSemiPos.Statement`, `DeSlotAdd.Statement`, `SectionSpaceSymmetry`.
- Disagreements: Note `PSemiposTwist.lean` (`HilbertSamuel.SemiposTwist.proof`) takes an unused extra semipositivity hypothesis on `L` relative to `P0`; the unconditional bundle-twisting statement `SemiPosTwist.Statement` used by `ProjectiveLineTwo.proof` is proved in `Closed.Inter.SemiPosTwist` (and `SemiPosTwist.full`), and follows directly in 3 lines from `TorusInvLevi.proof`. Our `R19.L2`~(a) proves the unconditional statement cleanly from `TorusInvLevi`.
- Extra deps used: `P9.S1.R02`, `P9.S1.R02.L1`, `P9.S1.R06`, `P9.S1.R07`, `P9.S1.R08`, `P9.S1.R09`, `P9.S1.R15` (plus `R03`, `R04`, `R11` already in `deps`).
- STATEMENT PASS: Checked against `HorizNotMem.Statement`, `PtsMonoSemiPos.Statement`, `PtsRegLimit.Statement` (`Q=V(\mathfrak q)`, multihomogeneous $s,s',s_0\notin\mathfrak q$), `TorusInvLevi.Statement`, `RegCurvBound.Statement`, `SemiPosTwist.Statement` ($\overline{\mathcal O}(\alpha)_{\mathrm{FS}}$ defined), `DeLeSemiPos.Statement`, `DeSlotAdd.Statement`, `SectionSpaceSymmetry`. PASS.

### P9.S1.R20 (Proposition: Independence of the section in the recursion; Origin F, Mode prove, Ready A)
- `PROOF-READ`: `Inter/ArIntMul.lean` (`arInt_mul`), `Inter/NotIsHorizontalOfDimOne.lean` (`divCycle_mul'`), `Inter/PSwapCycles.lean` (`Swap.of_cycles`), `Inter/RPositionAdd.lean`, `Inter/PRSlotAdd.lean` (`geoNum_snoc_tensor`, `maDensity_snoc_tensor`), `Inter/WellDefined.lean`, `Inter/NotLtLtOfMemMinimalPrimes.lean` (`comap_eq_of_vertical`, `ptsIntegral_comp_perm`), `Assembly.lean` (`Swap.of_remaining`, `RPositionAdd.of_remaining`, `WellDefined.of_remaining`, `RMul.proof`).
- `STATEMENT-READ`: `Swap.Statement`, `RPositionAdd.Statement`, `WellDefined.Statement`, `RMulStatement`.
- Route: (a) Multiplicativity in the section via `divCycle_mul'` + `arInt_mul`. (b)(i) Swap of $(s,\bar A)$ and $(s',\bar A')$ in $R_I$ via `R15`, `R16`~(b), `R17`, and `R19`. (b)(ii) Next-to-last-slot additivity via `I`-additivity on horizontal components, `geoNum_snoc_tensor` on vertical components, and `maDensity_snoc_tensor` on the archimedean integral (`R06`, `R07`). (b)(iii) Independence of $s$ via prime avoidance (`R15`~(a)) with $\bar H=\overline{\mathcal O}(c_0,\dots,c_0)_{\mathrm{FS}}$, (b)(ii), and (b)(i).
- Disagreements: Sketch emphasizes `(b)(iii)` as the main statement; Lean factors the argument into three named statements `Swap.Statement`, `RPositionAdd.Statement`, `WellDefined.Statement` plus `RMulStatement`, all four of which we state explicitly (noting which hypothesis each sub-item uses).
- Extra deps used: `P9.S1.R03`, `P9.S1.R04`, `P9.S1.R06`, `P9.S1.R07`, `P9.S1.R15`, `P9.S1.R16` (plus `R17`, `R18`, `R19` in `deps`).
- STATEMENT PASS: Checked against `Swap.Statement`, `RPositionAdd.Statement`, `WellDefined.Statement`, `RMulStatement`. PASS.

### P9.S1.R21 (Theorem: Existence and uniqueness of the intersection numbers; Origin F, Mode reduce, Ready C)
- `PROOF-READ`: `Inter/ThmIExistsFamily.lean` (`ThmIExists.famI`, `secOf`, `famI_eq_diff`, `lastAddAt_famI`, `all_dims`, `isRFamily_famI`, `ThmIExists.isSmoothHerm_segreLine`, `ThmIExists.isSectionOn_up`, `ThmIExists.isSectionOn_segre`, `ThmIExists.proof`), `Inter/PThmISymm.lean` (`swap_last`, `addX`, `swap_half`, `lastFix`, `ThmISymm.proof`), `Inter/PThmIUnique.lean` (`ThmIUnique.coordMonomial_not_mem`, `ThmIUnique.proof`), `Targets/ArithIntersectionSystem.lean` (`multilin_of_isFamily`).
- `STATEMENT-READ`: `GlobalTheory.CompanionTheory.Ar.Pub.thmIExists`, `ReciprocityTheory.ChartRestriction.G.Geo.IsIntersectionFamily`, `ExistsStatement`, `UniqueStatement`.
- Route: Direct multiprojective inductive construction matching `famI`, simultaneous induction for `(WD, R, Add)` from `R18`~(a) (`D_0=0`) and `R20`~(b)(iii) (`D_0 -> D_0+1`), symmetry via adjacent transpositions (`swap_last` using `R15`~(a) and `R20`~(b)(i),(ii); `lastFix` using `R16`~(b), `ptsIntegral_comp_perm`, and induction), full multilinearity from `lastAdd` + symmetry, and uniqueness by induction using Fubini–Study twists $\overline{\mathcal O}(\beta)_{\mathrm{FS}}$ and coordinate monomial sections. Notes Segre/Bost–Gillet–Soulé (`res:A.9.5`~(a), `res:A.9.2`) as alternative route.
- Disagreements: None in substance (`Origin F` reflects that the text presents the direct multiprojective construction of the formalization in full).
- Extra deps used: `P9.S1.R01.L1`, `P9.S1.R15`, `P9.S1.R16`, `P9.S1.R18`, `P9.S1.R20`, `A.9.2`, `A.9.5`.
- STATEMENT PASS (Ready C): Unfolded `IsIntersectionFamily`, `ExistsStatement`, `UniqueStatement`. Zero Lean identifiers in printed statement. PASS.

---

## DELEGATED TO THE FORMALIZATION (`\LeanRef`, 31 pointers across 28 distinct declarations, all `PROOF-READ`)

1. `PositivityTheory.Tls2.Pl.ptsAbsMeasurable` (`P9.S1.R11`; PROOF-READ) — routine measurability of the finite fibre sum of absolute values.
2. `GroundTheory.Heights₂.Heights.Targets.log_regLine_tensor` (`P9.S1.R11`; PROOF-READ) — algebraic identity $\log h_{\bar R_\tau(\bar A,s)}+\log h_A=\frac12\log(\abs{s}^2+\tau h_A^2)$ on $U_{\mathrm{cone}}$.
3. `GroundTheory.Heights₂.Heights.Inter.ptsIntegral_add_first_log` (`P9.S1.R11`; PROOF-READ) — unpacking additivity of the Monge--Amp\`ere integral in the first potential.
4. `GroundTheory.Heights₂.Heights.Targets.LocalMultComap.proof` (`P9.S1.R11`; PROOF-READ) — preservation of localisation lengths under surjective quotient maps matching chart ideals to global minimal primes.
5. `ReciprocityTheory.ChartRestriction.G.Geo.isMultiHomogIdeal_of_mem_minimalPrimes` (`P9.S1.R15`; PROOF-READ) — standard homogeneous core lemma showing minimal primes of a multihomogeneous ideal are multihomogeneous.
6. `ReciprocityTheory.ChartRestriction.G.Geo.mvPolynomialInt_dimFormula` (`P9.S1.R15`; PROOF-READ) — standard Krull dimension formula $\dim(\Z[\mathsf x]/W)+\operatorname{ht}(W/\fp)=\dim(\Z[\mathsf x]/\fp)$ for polynomial quotients over $\Z$.
7. `GroundTheory.Heights₂.Heights.geoNumStatement` (`P9.S1.R16`; PROOF-READ) — unpacking of the recursive coordinate-chart vertical degree `geoNum` to match $I_{\F_p}$.
8. `GroundTheory.Heights₂.Heights.Inter.GeoNumCut.full` (`P9.S1.R16`; PROOF-READ) — reduction mod $p$ and recursive section-cutting identity for vertical degrees.
9. `ReciprocityTheory.ChartRestriction.G.ArakelovGeometry.card_le_dim` (`P9.S1.R17`; PROOF-READ) — standard lower bound $\dim(\Z[\mathsf x]/U)\ge\abs{K}$ for any relevant multihomogeneous prime ideal.
10. `ReciprocityTheory.ChartRestriction.G.AI.length_ker_swap` (`P9.S1.R17`; PROOF-READ) — direct module isomorphism $(y_1R:y_2)/y_1R \cong (y_1R\cap y_2R)/(y_1y_2R) \cong (y_2R:y_1)/y_2R$.
11. `ReciprocityTheory.ChartRestriction.G.AI.length_ker_ne_top` (`P9.S1.R17`; PROOF-READ) — finite length of the multiplication-by-$y_2$ kernel from finite length of $R/(y_1,y_2)$.
12. `ReciprocityTheory.ChartRestriction.G.AI.length_two_generator_quotient` (`P9.S1.R17`; PROOF-READ) — algebraic subtraction of the finite symmetric kernel length from the $1$-dimensional length formula.
13. `ReciprocityTheory.ChartRestriction.G.AI.index_thm` (`P9.S1.R18`; PROOF-READ) — index-determinant formula $\#(\mathcal O/c\mathcal O)=\abs{N_{F/\Q}(c)}$ for a full-rank $\Z$-order.
14. `GroundTheory.Heights₂.Heights.Inter.De_swap` (`P9.S1.R19` setup; PROOF-READ) — immediate antisymmetry of $\operatorname{De}$ under $(s,\bar A)\leftrightarrow(s',\bar A')$.
15. `GroundTheory.Heights₂.Heights.Inter.RegularizedCurvature.log_sum_ineq` (`P9.S1.R19.L2`; PROOF-READ) — elementary convexity inequality $\log(\xi+\tau)-l\log\xi\ge\log(\xi_0+\tau)-l\log\xi_0$ for $\xi,\xi_0,\tau>0$.
16. `GroundTheory.Heights₂.Heights.Inter.RegularizedCurvature.log_norm_pluriharmonic` (`P9.S1.R19.L2`; PROOF-READ) — vanishing of the Levi form of $\log\abs{s_0}$ for nowhere-vanishing analytic $s_0$.
17. `GroundTheory.Heights₂.Heights.Inter.isSmoothHerm_regLine` (`P9.S1.R19.L3`; PROOF-READ) — smoothness and degree-$0$ property of $\bar R_\tau(\bar A,s)$.
18. `GroundTheory.Heights₂.Heights.Inter.logNorm_le_log_regLine_h` (`P9.S1.R19.L3`; PROOF-READ) — pointwise inequality $\log\norm{s}_{\bar A}\le\frac12\log(\norm{s}_{\bar A}^2+\delta)$ for $\delta>0$.
19. `GroundTheory.Heights₂.Heights.Inter.ptsIntegral_add_first_log` (`P9.S1.R19.L3`; PROOF-READ) — unpacking additivity in the first potential (`R08`~(d)), same declaration as #3.
20. `GroundTheory.Heights₂.Heights.Inter.ptsIntegral_comp_perm` (`P9.S1.R19.L3`; PROOF-READ) — permutation invariance of the mixed Monge--Amp\`ere integral under permuting curvature slots.
21. `GroundTheory.Heights₂.Heights.Inter.divCycle_mul'` (`P9.S1.R20`; PROOF-READ) — multiplicativity of divisor cycle $\operatorname{div}_X(ss')=\operatorname{div}_X(s)+\operatorname{div}_X(s')$ on an integral arithmetic variety.
22. `GroundTheory.Heights₂.Heights.Inter.arInt_mul` (`P9.S1.R20`; PROOF-READ) — additivity of the archimedean Monge--Amp\`ere integral under multiplying sections and tensoring bundles.
23. `GroundTheory.Heights₂.Heights.Inter.comap_eq_of_vertical` (`P9.S1.R20`; PROOF-READ) — equality of prime characteristics for $W\subseteq U$ when $W$ is vertical.
24. `GroundTheory.Heights₂.Heights.Inter.ptsIntegral_comp_perm` (`P9.S1.R20`; PROOF-READ) — permutation invariance of the mixed Monge--Amp\`ere integral, same declaration as #20.
25. `GroundTheory.Heights₂.Heights.Inter.geoNum_snoc_tensor` (`P9.S1.R20`; PROOF-READ) — additivity of vertical degree in the last multidegree slot under tensor product.
26. `GroundTheory.Heights₂.Heights.Inter.maDensity_snoc_tensor` (`P9.S1.R20`; PROOF-READ) — linearity of the mixed Monge--Amp\`ere density in the last complex Hessian slot.
27. `GroundTheory.Heights₂.Heights.Inter.ThmIExists.isSmoothHerm_segreLine` (`P9.S1.R21`; PROOF-READ) — smoothness of the Fubini--Study line bundle $\overline{\mathcal O}(M,\dots,M)_{\mathrm{FS}}$.
28. `GroundTheory.Heights₂.Heights.Inter.ThmIExists.isSectionOn_up` (`P9.S1.R21`; PROOF-READ) — coordinate monomial non-membership checking $\prod_\kappa \mathsf x_{\kappa,i_\kappa}^{\alpha_\kappa}\notin\fp$ for $\bar A\otimes\bar H_{\bar A}$.
29. `GroundTheory.Heights₂.Heights.Inter.ThmIExists.isSectionOn_segre` (`P9.S1.R21`; PROOF-READ) — coordinate monomial non-membership checking for $\bar H_{\bar A}$.
30. `GroundTheory.Heights₂.Heights.Inter.ptsIntegral_comp_perm` (`P9.S1.R21`; PROOF-READ) — permutation invariance of the archimedean integral, same declaration as #20.
31. `GroundTheory.Heights₂.Heights.Inter.ThmIUnique.coordMonomial_not_mem` (`P9.S1.R21`; PROOF-READ) — coordinate monomial non-membership checking for $\bar B$ and $\bar A\otimes\bar B$ in the uniqueness proof.

---

## Ledger (real arguments not reconstructed)
None. Every real mathematical argument in the eight assigned units (`P9.S1.R11`, `R15`–`R21`) and the three split helper lemmas (`R19.L1`–`L3`) is reconstructed in the text (with classical citations via `res:A.9.2`, `res:A.9.4`, `res:A.9.5` and routine verifications delegated via `\LeanRef` above).

---

## REVIEW RESPONSES

All issues identified in `E:/Riemann Hypothesis/paper/tex/reviews/P9_S1_b.review.md` (`0` blockers, `6` majors, `2` statement deviations, plus chunk-wide notation/typesetting minors) have been repaired in `P9_S1_b.tex` and reconciled above:

1. **Chunk-wide conventions and typesetting (`P9_S1_b.tex`)**:
   - Wrapped the section chunk in `\begingroup\setlength{\emergencystretch}{3em}% ... \endgroup` matching `P9_S1_a.tex` and `P9_S1_c.tex`.
   - Standardised polynomial rings and variables from $\Z[y_{\kappa,i}]$ / $\Z[y]$ / $\F_p[y]$ / $F[y]$ to $\Z[\mathsf x_{\kappa,i}]$ / $\Z[\mathsf x]$ / $\F_p[\mathsf x]$ / $F[\mathsf x]$ (matching `P9_S1_a.tex` Conventions), eliminated local $y$-notation clashes, converted US spellings (`localization`, `specialization`, `Dehomogenizing`) to British spellings (`localisation`, `specialisation`, `Dehomogenising`) while preserving literal `"formalized as \LeanRef{...}"`, and broke all wide displays into `multline*`/`align*` (reducing overfull boxes > 10pt from `34` [max `216.06pt`] to **`0` [max `3pt`]**).
2. **`P9.S1.R11` (major)**: Changed `\Origin{R}` to `\Origin{F}`; updated opening prose to reflect the resolution-free proof from `R07`–`R10` (citing `res:A.9.4`~(a) as the conjugation-invariant classical counterpart); tightened the Segre-chart step using $g_i$ and the bump radius $\{\norm{w}_2\le\delta^{-1}+1\}$ of `R08`~(c) together with `R10`~(b); fixed phantom `regLine`/`stokes_of_leaves` names in `.evidence.md`.
3. **`P9.S1.R15` (minor)**: Added explicit handling of $\mathcal S=\emptyset$ (and $\#\mathcal T=1$) in `(a)` and justified $\overline W\ne(0)$ ($\operatorname{ht}(\overline W)\ge1$) in `(b)` via the domain $\Z[\mathsf x]/\fp$; fixed `divSupp_arith` -> `ReciprocityTheory.ChartRestriction.G.Geo.divSuppArith` in `.evidence.md`.
4. **`P9.S1.R16` (minor)**: Added explicit chart-independence remark for `(a)(i)` from uniqueness of $I_F$; fixed wrong namespaces and `divCycleF` -> `ratDiv` in `.evidence.md`.
5. **`P9.S1.R17` (major)**: Replaced `"catenary"` in Step 1 by strict Krull-dimension drop on `Z[\mathsf x]` quotients (`R15`~(b)); removed the false `\cref{res:A.9.5}` citation and non-routine `\LeanRef{...dimOneFormula}` in Step 3, replacing them with the complete Noetherian prime-filtration proof following `length_coker_eq_ker_add_dimOneOrderSum` (noting Fulton, *Intersection Theory*, Lemma~A.2.7); renamed `z\mapsto y_2 z` to `c\mapsto y_2 c`; fixed lowercase `localLengthMultiplicativity` -> `LocalLengthMultiplicativity` in `.evidence.md`.
6. **`P9.S1.R18` (major, statement `DEVIATION`)**: Fixed `(a)` statement by removing the superfluous `smooth` hypothesis on $\bar A$, replacing $\kappa(v)$ with the defined residue field $\mathbf k(v):=\Z[\mathsf x]/(v+(\mathsf x_{\kappa,i_\kappa}-1)_{\kappa\in K})$, and specifying $(\C^\times)^K$-invariance of $g$ on $W(\C)^{\mathrm{cone}}$. In the proof: fixed $y_s(v)\in R_v^\times$ to $s_v,s'_v\in R_v\cap K(W)^\times$ (since $s_v\in\mathfrak m_v$ at $v\in\operatorname{div}_W(s)$), replaced `y\mapsto cy` with `w\mapsto cw`, and reconstructed in full Steps 1–3 (`K(W)` number field via `card_add_two_le`, integrality via valuation centres, common denominators & order rank, `MaxSpec O(W)` bijection & `R_v = O(W)_{\mathfrak q_v}`, flat dehomogenisation + `R_v` dimension $1$ + `\#\mathbf k(v)=p_v^{\deg_\emptyset(v)}`, and complex embedding bijection), removing the eight heavyweight `STATEMENT-READ` `\LeanRef`s.
7. **`P9.S1.R19` setup & `P9.S1.R19.L1` (major, statement `DEVIATION`)**: Fixed setup typo $W'\in\operatorname{div}_X(s')$; fixed `R19.L1` statement to name $Q=V(\mathfrak q)$ and state multihomogeneous $s,s',s_0\in\Z[\mathsf x]\setminus\mathfrak q$; replaced `\langle v,\operatorname{Hess}_\C(\dots)v\rangle` and `d\gamma_y` with `P9_S1_a`'s $\bar v^T H_\C(\log h_{M_i}\circ\gamma)(y)\,v=\mathrm{Levi}(\log h_{M_i})_{\gamma(y)}(D\gamma_y(\bar v))$ matching `hessC_posSemidef`; dropped redundant `\LeanRef{...ptsAbsIntegrable}`.
8. **`P9.S1.R19.L2` (minor)**: Defined $\overline{\mathcal O}(\alpha)_{\mathrm{FS}}$ in `(a)`; made $\Phi_\kappa(z,v)$ consistent; eliminated $\tau$/$y$ reuse ($\sigma$, $\psi_\tau$, $\zeta$, $\xi_0$, $\xi$); dropped redundant `(see also \LeanRef{...SemiPosTwist.full})`.
9. **`P9.S1.R19.L3` (major)**: In `(b)`, removed the false `log 0 = 0` convention (`s'\in W`) by citing `R19.L1`~(a) ($s'\notin W$, $s\notin W'$) and added explicit permutation of slot $i$ to first position via `ptsIntegral_comp_perm` before applying `R08`~(d).
10. **`P9.S1.R19` (minor)**: Standardised polynomial notation to $\Z[\mathsf x_{\kappa,i}]$.
11. **`P9.S1.R20` (minor)**: Added explicit well-definedness sentence for $R_I$ (`R15`~(b), `R16`~(b), `R07`) and hypothesis-split parenthetical in `(b)`; fixed overfull displays.
12. **`P9.S1.R21` (major)**: Changed `\Origin{R}` to `\Origin{F}` and adjusted opening prose; renamed `s_y, s_x, s_{x'}` to `g_0, g_1, g_2` (eliminating reserved C.1 `x` reuse); broke remaining overfull displays.

All `28` distinct `\LeanRef` targets (`31` occurrences) in the repaired `P9_S1_b.tex` and all `54` `\Lean` header names have been checked via `rhq.py` (`PROOF-READ`). Final compilation of `P9_S1_b` succeeded on `24` pages with `0` undefined control sequences, `0` multiply defined labels, `0` undefined internal references, `49` expected external references, and `0` overfull boxes > 10pt (max `3pt`).

## EDITORIAL, 2 DEC 2026

Editorial pass ED9_a (Appendix A citations; no requests were addressed to this file).

- `res:A.9.24` (Fulton: projection formula, Snapper numbers, pseudo-divisors, Whitney sum) cited, part (b), twice in the proof of `res:P9.S1.R16`: in the first sentence (replacing the bibliographic reference "Fulton, Intersection Theory, Ch. 2, 2.4 and Example 2.4.7", which the entry now carries; the names Snapper and Kleiman and `res:A.9.2`(e) kept), and at the rational-section recursion (ii) (the Snapper number is the degree of $c_1(L_{\mathsf a_1})\cdots c_1(L_{\mathsf a_D})\cap[V]$). Hypotheses checked: the entry is stated for a $D$-dimensional multiprojective variety over a field and $\mathsf a_i\in\Z^K$, the notion of `res:P9.S1.R16`.
- `res:P9.S1.R17` (commutativity of two divisors) is proved directly in the file and does not use `res:A.9.24`(c); no citation added there.
- No printed statement changed; no Lean declaration read (citation-only edits).
- Build: `P9_S1_b_ed2`, 0 undefined control sequences, 0 multiply defined labels.
