# Evidence Log: `P9_S3_a` (`P9.S3.R01`–`P9.S3.R07`)

**Chunk:** `P9_S3_a` — Part IX, Section 3 (*Schemes over orders; effective slope bounds*), units `P9.S3.R01` to `P9.S3.R07` (plus split helper lemmas `P9.S3.R07.L1`–`P9.S3.R07.L4` and explanatory remark `P9.S3.R02.rem`).
**Compiled build (post-repair):** `OK` — **22 pages**, 0 undefined control sequences, 0 multiply defined labels, 11 unique external undefined references (`res:A.9.2`, `res:A.9.5`, `res:A.9.6`, `res:P9.S1.R01`, `res:P9.S1.R11`, `res:P9.S1.R14`, `res:P9.S1.R15`, `res:P9.S1.R21`, `res:P9.S1.R22`, `res:P9.S1.R23`, `res:P9.S1.R24`), 2 remaining overfull hboxes > 10pt (max 29pt).

---

## 1. Lean Declarations Read

### Definitions & Structures (STATEMENT-READ / full source read)
- `GlobalTheory.IsArithVar` (`ExistsIsClosedImmersionGenericPoint.lean:578-591`) — SOURCE READ
- `GlobalTheory.HermLB`, `HermLB.IsArithHeight`, `HermLB.IsSelfInter`, `HermLB.IsNef`, `HermLB.smallSec`, `HermLB.nsq`, `HermLB.logNorm`, `HermLB.shift`, `Weight.IsCInf`, `Weight.IsConj`, `Weight.SemiPosReg`, `AlgChart.hess`, `AlgChart.chernDens`, `Weight.chernPart`, `Weight.ChernIntegrableOn`, `Weight.chernInt` (`ExistsIsClosedImmersionGenericPoint.lean:180-950`) — SOURCE READ
- `ReciprocityTheory.L2DbarEstimates.cHess`, `leviV`, `wd`, `wdb` (`IsLocalHomeomorph.lean:1-60`) — SOURCE READ
- `GlobalTheory.ArInt.NefFib`, `gdeg`, `arVol`, `IsArFun`, `IsGeoFun`, `chInt`, `comb`, `zp`, `lin`, `fnB` (`NefFibOfIsNef.lean:1-58`) — SOURCE READ
- `GlobalTheory.IsNef` (`LineBundleGlobalSectionsDimCongrPicardClass.lean:40-45`) — STATEMENT-READ
- `GlobalTheory.Published.ArCalc`, `ArExists`, `ArChange`, `ArShift`, `ArMix`, `ArProj`, `ArIso`, `ArMetric` (`EqOfIsometricTrivShift.lean:115-162`) — SOURCE READ
- `GlobalTheory.Published.CycleHeights` (`ResidueDegreeOfIsClosedImmersion.lean:109-110`) — STATEMENT-READ
- `GlobalTheory.CompanionTheory.MPDict.IsHermRep` (`IsPullHermPullLine.lean:58-79`) — SOURCE READ
- `GlobalTheory.ArithmeticHeightTower.FormZ`, `MixZ` (`QpSndStr.lean:37-45`) — STATEMENT-READ
- `GlobalTheory.CompanionTheory.MixZ.HeightEq` (`IsSmoothHermCombLine.lean:174-178`) — STATEMENT-READ
- `GlobalTheory.HSNef.Le`, `HtNef`, `Total`, `SmallFam`, `IsFS`, `IsModel`, `boxFam`, `shiftA`, `GenAt`, `Regime`, `bound`, `AmpleHS`, `SemiPull` (`SmallFam.lean:1-82`) — SOURCE READ
- `GlobalTheory.VolBr.IsBallFam`, `Pair`, `Pair.loc`, `Pair.H`, `Pair.nu`, `Pair.Bl`, `Pair.lc`, `Pair.Rep`, `Pair.Good` (`CharZeroFunctionField.lean:1-241`) — SOURCE READ
- `GlobalTheory.Published.ArithHilbertSamuel`, `ArithHilbertSamuel.volNef` (`SmallSecTensTriv.lean:14-20, 89-97`) — PROOF-READ
- `GlobalTheory.Published.VolNef` (`VolHomog.lean:12-14`) — STATEMENT-READ
- `GlobalTheory.Published.VolGe` (`VolGe.lean:12-14`) — STATEMENT-READ
- `GlobalTheory.ChowHt.IsChowForm`, `formHeight`, `Adelic.HermSys`, `HermSys.IsHeight` (`PointHeight.lean:12-36`, `IsHeightIffOfDegreeEq.lean:118-127, 189-192`) — SOURCE READ
- `ReciprocityTheory.MultiplicativeHeights.blockSphereMean`, `gaussAbs` (`SphereLogIntegrableStatement.lean:28-38`) — SOURCE READ
- `ReciprocityTheory.GeometryOfNumbersTheory.HermFam`, `HermFam.gram`, `HermFam.nrm`, `degreeOfFamily`, `deg`, `arakelovDegree_eq_degreeOfFamily` (`ConjSymm.lean:1-59`, `ArakelovDegreeEqDegreeOfFamily.lean:1-60`) — PROOF-READ
- `GlobalTheory.MonoDeg` (`IsQuasiRegularSeqSelfIffLocalizationMaximal.lean:9-10`) — STATEMENT-READ
- `GlobalTheory.HSShort.ht`, `cst`, `Lat`, `HtMul`, `HtLow`, `GenK`, `gen`, `normForm`, `Primitive`, `IsCh`, `IsSection`, `ChowPower`, `HeightTie`, `SimpleAt`, `Bertini`, `BertiniNF`, `word`, `pw`, `coordP`, `Sys`, `Sys.Short`, `Sys.Hyp`, `Sys.Col`, `Sys.IsCo`, `Sys.det`, `Sys.Flat`, `Sys.Shape`, `Sys.ShortCols`, `Sys.deepRank`, `Sys.expo` (`HermSysHypOneLeLambdaZero.lean:1-241`) — SOURCE READ

### Theorems & Proofs Read
- **P9.S3.R02**:
  - `GlobalTheory.ArithmeticHeightTower.ArakelovDirectHeights.arCalc_direct`, `cycleHeights_direct` (`CycleHeightsDirect.lean:138-147`) — PROOF-READ
  - `GlobalTheory.ArithmeticHeightTower.FormZc.formZ_direct`, `GlobalTheory.CompanionTheory.MixZ.mixZ_direct`, `GlobalTheory.CompanionTheory.MPDict.height_eq_direct`, `projQ_direct` (`CycleHeightsDirect.lean:44-133`) — PROOF-READ
  - `GlobalTheory.ArithmeticHeightTower.Read1.bridge3`, `heights_of_form_mix` (`HeightsOfFormMix.lean:17-27`) — STATEMENT-READ
  - `GlobalTheory.MixHt.arCalc_of_principalisation` (`ArCalcOfPrincipalisation.lean:12-15`) — PROOF-READ
  - `GlobalTheory.T.arith_intersection_system_of_poincare_lelong`, `GlobalTheory.T.arithIntersectionCalculus_of_form_mixed_projection`, `GlobalTheory.Published.arExists_of_form_of_mix`, `arChange_of_arMix`, `arMetric_of_arMix`, `arProj_of_heightProjection`, `arIso_holds`, `cycleHeights_of_arCalc` — STATEMENT-READ
- **P9.S3.R03**:
  - `GlobalTheory.HSNef.ampleHS_of_principalisation` (`AmpleArithHilbertSamuelOfPrincipalisation.lean:26-105`) — PROOF-READ
  - `GlobalTheory.HSAmp.selfInter_canWeight_le` (`SelfIntersectionCanonicalWeightsTendstoZero.lean:15-67`) — PROOF-READ
  - `GlobalTheory.HSAmp.ChangeSing.count_change_of_principalisation` (`ArithHilbertSamuelSmallSectionsChangeOfMetric.lean:89-134`) — PROOF-READ
  - `GlobalTheory.HSAmp.lc_exp_bounds` (`SectionCountGrowthMetricNearGeneratorMax.lean:17-50`) — PROOF-READ
  - `GlobalTheory.HSAmp.NoethGens.exists_gens`, `exists_isCan_bdd` — PROOF-READ
  - `GlobalTheory.T.projArith_residueCharFibre_structure`, `exists_basepointFreeSectionTuple_ample_arith`, `fubiniStudy_log_sum_weight_uniformly_bounded`, `complexPointsSmoothAt_fubiniStudy_log_sum_weight`, `norm_basepointFree_sections_le_one_fubiniStudy`, `fubiniStudyWeightIncrement_semiPositive_curvature`, `finrank_functionField_quotientSubfield_eq_degree`, `hermLineBundleGeometricDegree_raiseWeight`, `count_growth_exponential_radii`, `arithHilbertSamuel_upperBound_count_rank_ample`, `arithHilbertSamuel_lowerBound_count_rank_ample`, `tendsto_logSectionCount_change_of_metric`, `supNormBall_count_asymptotic_gramDeterminant`, `tendsto_logDet_gram_change_semiPositive_metric` — STATEMENT-READ
- **P9.S3.R04**:
  - `GlobalTheory.SemiPullAll.semiPull_of_principalisation` (`SemiPullOfPrincipalisation.lean:35-56`) — PROOF-READ
  - `GlobalTheory.HSNef.arithHilbertSamuel_of_ampleHS` (`ArithHilbertSamuelNefOfAmple.lean:16-27`) — PROOF-READ
  - `GlobalTheory.KleimanNef.htNef_of_isNef` (`ArithKleimanHeightNefOfIsNef.lean:17-76`) — PROOF-READ
  - `GlobalTheory.KleimanStep.selfInter_nonneg` (`ArithKleimanSelfIntersectionNonneg.lean:17-31`) — PROOF-READ
  - `GlobalTheory.NefUpper.main` (`ArithNefVolumeUpperBound.lean:36-67`) — PROOF-READ
  - `GlobalTheory.SelfInterGrowth.main` (`TendstoSelfIntersectionPowTensorDivPow.lean:27-57`) — PROOF-READ
  - `GlobalTheory.HSNef.lc_le_bound` (`ArithLogSmallSectionsUpperBound.lean:18-86`) — PROOF-READ
  - `GlobalTheory.HSNefCore.key_ineq` (`NefHermitianSmallSectionsKeyInequality.lean:28-88`) — PROOF-READ
  - `GlobalTheory.HSNef.exists_good_pair_twist` (`ExistsGoodHermPairAdaptedTwist.lean:17-33`) — PROOF-READ
  - `GlobalTheory.HSLowerTwist.main` (`SmallSectionsLowerBoundAmpleMinusTwist.lean:14-29`) — PROOF-READ
  - `GlobalTheory.HSNef.LowerNef.main` (`ArithHilbertSamuelLowerBoundSemiPosNefOnFibres.lean:25-54`) — PROOF-READ
  - `GlobalTheory.HSNef.lowerBound_along_div` (`ArithHilbertSamuelLowerBoundNefPlusAmple.lean:19-39`) — PROOF-READ
  - `GlobalTheory.HSNef.lc_add_div_sub_le` (`SmallSectionCountLogTwistContinuityAbove.lean:34-76`) — PROOF-READ
  - `GlobalTheory.VolBr.volGe_of_hilbertSamuel` (`VolGeOfHilbertSamuel.lean:26-86`) — PROOF-READ
  - `GlobalTheory.VolBr.log_ncard_ball_one_ge_of_shift_nef`, `lc_add_A_le` — PROOF-READ
  - All supporting `GlobalTheory.T.*` declarations cited in R04 — STATEMENT-READ
- **P9.S3.R05**:
  - `GlobalTheory.HSShort.htMul` (`ExistsRightInvOfSpan.lean:26-40`) — PROOF-READ
  - `GlobalTheory.T.multiformHeight_lowerBound` — STATEMENT-READ
  - `GlobalTheory.HeightTieProof.heightTie` (`FormHeightEqHt.lean:41-78`) — PROOF-READ
- **P9.S3.R06**:
  - `GlobalTheory.HSShort.deg_ge_ht_det` (`LatticeDegreeGeHeightPolynomialVectorsDet.lean:91-122`, plus `DetTop.exists_rightInv`, `linSubst_det`, `arch` lines 17-88) — PROOF-READ
  - `GlobalTheory.HSShortDiv.pow_dvd_of_specialisations` (`PowDvdOfSpecialisations.lean:44-130`) — PROOF-READ
  - `GlobalTheory.T.coeff_det_mem_span_det_integral_polynomial_vectors`, `finiteHeight_sub_mean_le_degree_fullLattice_detIdeal`, `hadamard_ineq_complex_combinations_basis`, `MaxPoint.frameNorm_mulVec`, `HeightUnique.linSubst_ne_zero`, `linSubst_homog` — STATEMENT-READ
- **P9.S3.R07** (split into `P9.S3.R07.L1`–`.L4` and `P9.S3.R07`):
  - `GlobalTheory.HSShort.deepStep_finrank` (`FinrankDeepestFiltrationStepEqRational.lean:93-148`) — PROOF-READ
  - `GlobalTheory.T.hermitianMultiplicationFlat_columns_eval`, `HSShort.ColEval.columns_eval`, `T.symbols_of_evaluated_columns_hermitianMultSystem`, `HSShort.symbols_of_columns` — STATEMENT-READ (signatures and proof outlines checked)
  - `GlobalTheory.T.alternatingMap_det_filtration_with_symbols`, `FiltDet.det_filtration_symbols`, `T.linearIndependent_of_filtration_symbol_det_ne_zero`, `HSShort.det_symbolBlock` (`DetRationalSectionsEqPowProductLinearForms.lean:18-32`), `monomial_counts` (`MonomialCountsDegreeAndWeightedSum.lean:37-41`) — STATEMENT-READ / PROOF-READ
  - `GlobalTheory.HSShort.ChooseCols.exists_cols` (`ExistsShortColumnsDetNeZeroHilbertSamuel.lean:99-288`), `ChooseCols.avoid` (`:20-41`) — PROOF-READ
  - `GlobalTheory.HSShort.det_rational_eq_pow` (`DetRationalSectionsEqPowProductLinearForms.lean:33-151`) — PROOF-READ
  - `GlobalTheory.T.exists_basis_choice_det_ne_zero'`, `exists_block_word_of_type_prod`, `det_blockSymbolMatrix_ne_zero'`, `exists_independent_completion`, `det_columns_ne_zero_of_pointValues_independent` — STATEMENT-READ

---

## 2. Sketch vs. Lean Disagreements

1. **Missing index entry `GlobalTheory.Published.IsArFun` (`P9.S3.R01` note):** The census/blueprint note lists `GlobalTheory.Published.IsArFun`, which does not exist; the actual Lean declarations are `GlobalTheory.ArInt.IsArFun` and `GlobalTheory.ArInt.IsGeoFun` (`NefFibOfIsNef.lean:34-40`).
2. **Weight and metric normalisation (`P9.S3.R01`, `P9.S3.R02`):** In `HermLB`, $\varphi_{\sigma,i}$ normalises $\|s\|_\sigma^2 = |s_i|^2 e^{-\varphi_{\sigma,i}}$, whereas the multiprojective cone norm $h_A$ measures $\|s\|$ without the square. Thus `IsHermRep` (`IsPullHermPullLine.lean:76-78`) carries $\exp(\varphi_{\sigma_0,i}/2)$, constant shift adds $2t_\sigma$ to $\varphi$, and `ArChange`/`ArMetric` carry $+\tfrac{1}{2}\int u_\sigma c_1(\bar N)^D$.
3. **Geometric degree normalisation (`P9.S3.R01`, `R02`, `R03`, `R04`):** `GlobalTheory.ArInt.gdeg L D` sums $\int_{X_\sigma(\C)} c_1(\bar L)^D$ over all embeddings $\sigma \colon k \to \C$ (`NefFibOfIsNef.lean:29-32`), whereas the informal sketch writes $\deg L_\Q$; the paper uses $\operatorname{gdeg}(\bar L, D)$ as defined by this sum.
4. **Arith. Hilbert--Samuel with ample twist and finiteness (`P9.S3.R03`, `P9.S3.R04`):**
   - `AmpleHS` (`SmallFam.lean:69-74`) counts small sections of $L^m \otimes A$ for an *arbitrary* twist bundle $\bar A = P.A$ (taking $\bar A = \cO_X$ gives the sketch's $L^m$).
   - `ArithHilbertSamuel` (`SmallSecTensTriv.lean:14-20`) proves $\widehat{H}^0(X, \bar L^m \otimes \bar N)$ is finite for **all** $m \in \N$ (the statement uses `Eventually.of_forall` from `finite_smallSec_hermitian_line_bundle_arith_variety`), and `VolGe` assumes `NefFib L` + `L.SemiPos D` + `L.IsSelfInter a` to deduce `(a : EReal) ≤ arVol L D`.
   - `SemiPull` (`SmallFam.lean:76-79`) applies to morphisms between arithmetic varieties of possibly different relative dimensions $D$ and $E$ (`L.SemiPos D → (L.pull π hπ).SemiPos E`), not just equidimensional morphisms.
5. **False-positive forward references (`P9.S3.R02`, `R03`, `R04` notes):** The note warns of later notions (`P9.S6.R01`, `P13.S1.R03`, etc.) from bundling, but none of those predicates appear in the unfolded statements or proofs of `height_eq_direct`, `ArCalc`, `CycleHeights`, `AmpleHS`, `ArithHilbertSamuel`, `VolNef`, `VolGe`, or `SemiPull`. Also note that in Lean, `R02`, `R03`, and `R04` are all formally proved inside the repository from `P9.S1` (`PoincareLelong`, `ResKStatement`, and `Principalisation`), though retaining the blueprint's `\Origin{R}` tags and referencing \cref{res:A.9.5} / \cref{res:A.9.6} where appropriate.
6. **`ht` vs. `formHeight` harmonic correction (`P9.S3.R05`):** In `PointHeight.lean:30-36`, `formHeight \delta` includes the harmonic shift $+B \delta H_{N-1} / (2[F:\Q])$ per embedding $\sigma$, whereas `ht := formHeight 0` omits it; this accounts for the $-H_{N-1}/2$ offset in `HeightTie`. Moreover, in `FormHeightEqHt.lean:73-77`, the bound $H_{N-1} \le 1 + \log n$ follows from $N \le n$ (`w.col` spans $F^N$).
7. **Irreducibility hypothesis in `pow_dvd_of_specialisations` (`P9.S3.R06`):** Lean requires `Irreducible f` over the base field $F$ (`PowDvdOfSpecialisations.lean:46`), not geometric irreducibility as loosely phrased in the sketch.

---

## 3. Extra Dependencies

None beyond the `results_part9.jsonl` dependencies (`P9.S1.R11`, `P9.S1.R14`, `P9.S1.R21`–`R24`, `A.9.5`, `A.9.6`).

---

## 4. Statement Pass (Unfolding Ready C Units and Structures)

### `P9.S3.R02` (`height_eq_direct`, `IsHermRep`, `ArCalc`, `CycleHeights`)
- `IsArithVar`, `HermLB`, `IsArithHeight`, `IsSelfInter`, `gdeg`, `IsArFun`, `IsGeoFun`, `fnB`, `comb`, `chInt`, `archInt`, `ArchIntegrable`, `IsRatSec`, `HermLB.shift`, `HermLB.pull` — all unfolded in \cref{res:P9.S3.R01} and \cref{res:P9.S3.R02}.
- `IsHermRep M A` (`IsPullHermPullLine.lean:58-79`) — unfolded into cocycle-compatible units $u_{i,c}$ on overlaps $U_i \cap U_c^{\mathrm{mp}}$ and the identity $h_A(z) = \bigl(\prod_k |z^{(k)}_{c_k}|^{a_k}\bigr)|u_{i,c}(y)|\exp(\varphi_{\sigma_0,i}(y)/2)$.
- `ArCalc` (`EqOfIsometricTrivShift.lean:161-162`) — all seven conjuncts (`ArExists`, `ArChange`, `ArShift`, `ArMix`, `ArProj`, `ArIso`, `ArMetric`) unfolded completely in \cref{res:P9.S3.R02}(b)(i)–(vii); `CycleHeights` (`ArExists ∧ ArMix ∧ HeightProjection`) unfolded cleanly. Zero Lean identifiers remain in printed statements.

### `P9.S3.R07` (`Sys`, `Sys.Hyp`, `Sys.Flat`, `Sys.Col`, `Sys.Shape`, `Sys.ShortCols`, `Sys.deepRank`, `Sys.expo`, `exists_short_columns_det_ne_zero_hilbertSamuel`, `det_rational_eq_pow`)
- `Sys` and `Sys.Hyp` (`HermSysHypOneLeLambdaZero.lean:114-176`) — unfolded into conditions (H1)–(H6) (dimensions $1 \le D$, $D+1 \le T$, lattice frame $(w, \mathrm{fr}, \Lambda_A)$, commuting operators $\mathrm{mul}$, full stable lattices $M_j \subseteq V_j$, complex operator bound with $\sqrt{\beta}$, and short bases of $V_0, V_D, V_T$ bounded by $\Lambda_0, \Lambda_D, \Lambda_T$).
- `Sys.Col`, `coordP`, `Sys.det`, `Sys.IsCo` (`HermSysHypOneLeLambdaZero.lean:177-192`) — unfolded into column quadruples $\kappa = (j, t, \beta, x)$ ($j+t=T$), monomial evaluation polynomials $P_i(\kappa)$, and determinant $\det(c, \mathrm{col})$.
- `Sys.Flat` (`HermSysHypOneLeLambdaZero.lean:196-220`) — unfolded into $(E, A', s)$, semilinear basis-preserving $\iota \colon A \to A'$, compatible commuting action $\mathrm{mul}'$, nonzero points $y_0,\dots,y_{\delta-1} \in E^N$, surjective residue map $\mathrm{res}$ on $\operatorname{span}_E(\iota V_0)$, filtration $U_0 \supseteq \dots \supseteq U_{T-D}$, symbol maps $\mathrm{sym}_a$ with kernel $U_{a+1}$, monomial product evaluation formula, and deepest-step spanning property.
- `Sys.Shape`, `Sys.ShortCols`, `Sys.deepRank`, `Sys.expo`, `MonoDeg` (`HermSysHypOneLeLambdaZero.lean:226-241`) — all unfolded explicitly in the prelude to `P9.S3.R07.L1`–`.L4` and \cref{res:P9.S3.R07}. Zero Lean identifiers remain in printed statements.

---

## 5. DELEGATED TO THE FORMALIZATION

All 42 `\LeanRef{...}` pointers in `P9_S3_a.tex` correspond to routine verifications whose signatures were directly verified (`STATEMENT-READ` or `PROOF-READ`):

1. `GlobalTheory.Published.arExists\_of\_form\_of\_mix` | STATEMENT-READ | Inductive unpacking of height and functional existence from form existence and mixed recursion.
2. `GlobalTheory.Published.arChange\_of\_arMix` | STATEMENT-READ | Applying mixed recursion to rational section $r = 1$ of the trivial bundle with weight shift.
3. `GlobalTheory.Published.arMetric\_of\_arMix` | STATEMENT-READ | Same rational-section computation for $\bar M(u) \otimes \bar M^{-1}$.
4. `GlobalTheory.Published.arProj\_of\_heightProjection` | STATEMENT-READ | Translating the height projection formula into scaling of $\Phi$ and self-intersections.
5. `GlobalTheory.Published.arIso\_holds` | STATEMENT-READ | Unpacking isometry and $\Z$-linear combination invariance of heights and $\Phi$.
6. `GlobalTheory.Published.cycleHeights\_of\_arCalc` | STATEMENT-READ | Conjunction extraction of `ArExists`, `ArMix`, and `HeightProjection` from `ArCalc`.
7. `GlobalTheory.T.projArith\_residueCharFibre\_structure` | STATEMENT-READ | Standard dimension bound $\le D$ on fibres of a flat projective scheme over $\operatorname{Spec}\Z$ of dim $D+1$.
8. `GlobalTheory.T.complexPointsSmoothAt\_fubiniStudy\_log\_sum\_weight` | STATEMENT-READ | Smoothness of $\frac{1}{en}\log\sum \nu_{e,0}^{2n}$ away from common zeros by composition of $C^\infty$ functions.
9. `GlobalTheory.T.fubiniStudy\_log\_sum\_weight\_uniformly\_bounded` | STATEMENT-READ | Uniform upper/lower compactness bound for the basepoint-free sum of $2n$-th powers.
10. `GlobalTheory.T.fubiniStudyWeightIncrement\_semiPositive\_curvature` | STATEMENT-READ | Plurisubharmonicity ($\partial\bar\partial \ge 0$) of the Fubini--Study log-sum-powers metric.
11. `GlobalTheory.T.norm\_basepointFree\_sections\_le\_one\_fubiniStudy` | STATEMENT-READ | Direct pointwise normalization bound $\le 1$ and pigeonhole lower bound $\exp(-\log(D+1)/(2n))$.
12. `GlobalTheory.T.hermLineBundleGeometricDegree\_raiseWeight` | STATEMENT-READ | Stokes/invariance check that Chern integral of $c_1(\bar L')^D$ is unchanged under smooth metric shifts.
13. `GlobalTheory.T.count\_growth\_exponential\_radii` | STATEMENT-READ | Elementary algebraic squeeze of upper/lower lattice box counts at radius $e^{tm}$.
14. `GlobalTheory.T.exists\_opens\_etale\_generically\_finite\_dominant` | STATEMENT-READ | Generic \'etaleness of a dominant morphism of integral finite-type characteristic-$0$ varieties of equal dimension.
15. `GlobalTheory.T.semiPositive\_pullback\_generically\_etale` | PROOF-READ (used in `semiPull`) | Chart invariance of $\partial\bar\partial \ge 0$ on \'etale locus extended by continuity of smooth weights.
16. `GlobalTheory.T.semiPos\_pull\_of\_genericallySmooth` | STATEMENT-READ | Holomorphic chain rule preserves positive semidefiniteness of $\partial\bar\partial\varphi$ on smooth source charts.
17. `GlobalTheory.T.semiPos\_of\_pullback\_generically\_etale` | PROOF-READ (used in `semiPull`) | Descending positive semidefiniteness from a generically \'etale cover by openness and density.
18. `GlobalTheory.T.finite\_smallSec\_hermitian\_line\_bundle\_arith\_variety` | STATEMENT-READ | Compactness of $X_\sigma(\C)$ and finiteness of $\Z$-rank of $H^0(X, L)$ yield finite small-section balls.
19. `GlobalTheory.T.arithHeight\_nonneg\_vertical\_of\_nefOnFibres` | STATEMENT-READ | Immediate unpacking of `IsArithHeight.vertical` under `NefFib`.
20. `GlobalTheory.T.hermitianLineBundle\_isNef\_pullback` | STATEMENT-READ | Checking semiPos (via `SemiPull`), vertical, and horizontal nefness under pullback.
21. `GlobalTheory.SelfInterGrowth.main` | PROOF-READ | Polynomiality and continuity of $t \mapsto \Phi((X_0 + t X_1)^{D+1})$ as $t = 1/n \to 0$.
22. `GlobalTheory.T.isTranscendenceBasis\_functionField\_arithmeticVariety` | STATEMENT-READ | Transcendence degree of $K(X)/\Q$ (equivalently $K(X)/K(k)$) equals relative dimension $D$.
23. `GlobalTheory.T.tendsto\_hermLineBundleGeometricDegree\_pow\_tens\_div\_pow` | STATEMENT-READ | Polynomial expansion of $\operatorname{gdeg}(\bar L^m \otimes \bar G, D)/m^D \to \operatorname{gdeg}(\bar L, D)$.
24. `GlobalTheory.T.log\_ncard\_unitBall\_le\_of\_independent\_level\_bound` | STATEMENT-READ | Elementary pigeonhole/level counting over balls of radius $(2/q)^n$ for an AddSubgroup ball family.
25. `GlobalTheory.T.eventually\_le\_of\_smallSectionLogCountUpperBound` | STATEMENT-READ | Elementary asymptotic calculus choosing $q \to \infty$ slowly with $m$ in $\mathrm{bound}(D,q,\alpha_m,g_m)$.
26. `GlobalTheory.T.encard\_smallSections\_le\_of\_hermLBLeBySmallSection` | STATEMENT-READ | Pointwise norm comparison $B \le A$ directly gives $B.\mathrm{smallSec} \subseteq A.\mathrm{smallSec}$ (cardinal monotonicity).
27. `GlobalTheory.VolBr.log\_ncard\_ball\_one\_ge\_of\_shift\_nef` | STATEMENT-READ | Direct specialisation of `ArithHilbertSamuel` after metric shift at $t = 0$.
28. `GlobalTheory.HSShort.htMul` | PROOF-READ | Unpacking $\operatorname{ht}$ via Gauss-norm multiplicativity, unit-sphere log-integral additivity, injectivity of $w$, and the product formula.
29. `GlobalTheory.HSShort.DetTop.exists\_rightInv` | PROOF-READ | Linear algebra right inverse of a surjective matrix $w \in M_{N \times n}(F)$.
30. `GlobalTheory.HSShort.DetTop.linSubst\_det` | PROOF-READ | Ring homomorphism compatibility $\mathrm{linSubst}_w(\det P) = \det(\mathrm{linSubst}_w P)$.
31. `GlobalTheory.HeightUnique.linSubst\_ne\_zero` | STATEMENT-READ | Surjective linear substitution $w w' = I$ is injective on polynomials.
32. `GlobalTheory.T.coeff\_det\_mem\_span\_det\_integral\_polynomial\_vectors` | STATEMENT-READ | Multilinear expansion of $\det(P \circ w)$ lies in the $\cO_F$-span of basis determinants from $M$.
33. `GlobalTheory.MaxPoint.frameNorm\_mulVec` | STATEMENT-READ | Direct substitution $\norm{A^{-1}(A z)}_2 = \norm{z}_2$.
34. `GlobalTheory.T.hadamard\_ineq\_complex\_combinations\_basis` | STATEMENT-READ | Standard Gram--Schmidt / Hadamard inequality for a hermitian basis gram matrix.
35. `GlobalTheory.HSShort.det\_symbolBlock` | PROOF-READ | Determinant factoring of a block-diagonal matrix scaled by $w_p^e$.
36. `GlobalTheory.HSShort.monomial\_counts` | PROOF-READ | Standard stars-and-bars and hockey-stick binomial identities.
37. `GlobalTheory.T.exists\_basis\_choice\_det\_ne\_zero'` | STATEMENT-READ | Extracting an invertible $\delta \times \delta$ submatrix from a surjection $\operatorname{span}_E(\iota V_0) \to E^\delta$.
38. `GlobalTheory.HSShort.ChooseCols.avoid` | PROOF-READ | Avoiding finitely many hyperplanes $\langle l, y_p \rangle = 0$ over an infinite field $E$.
39. `GlobalTheory.T.exists\_block\_word\_of\_type\_prod` | STATEMENT-READ | Combinatorial construction of a word $\beta \colon \mathrm{Fin}\,t \to \mathrm{Fin}(D+1)$ of given multiplicity $\alpha$.
40. `GlobalTheory.T.det\_blockSymbolMatrix\_ne\_zero'` | STATEMENT-READ | Non-vanishing of block-diagonal product determinant when $\det R \ne 0$ and weights $\ne 0$.
41. `GlobalTheory.T.exists\_independent\_completion` | STATEMENT-READ | Steinitz exchange lemma completing an independent set inside $\operatorname{span}(w)$ to a basis.
42. `GlobalTheory.T.det\_columns\_ne\_zero\_of\_pointValues\_independent` | STATEMENT-READ | Non-vanishing of determinant polynomial at $(s_0, l)$ when evaluated vectors are linearly independent.

---

## 6. Ledger Entries

None. All real arguments of `P9.S3.R01`–`P9.S3.R07` are reconstructed or sketched with every intermediate step on the page (or cited via \cref{res:A.9.2}, \cref{res:A.9.5}, \cref{res:A.9.6}).

---

## REVIEW RESPONSES

All issues identified in `E:/Riemann Hypothesis/paper/tex/reviews/P9_S3_a.review.md` were repaired in place in `E:/Riemann Hypothesis/paper/tex/sections/P9_S3_a.tex`:

1. **`P9.S3.R01` (Statement WRONG $\to$ Fixed):**
   - Fixed global and rational section compatibility to $s_i = g_{ij} s_j$ and $r_i = g_{ij} r_j$ matching `ReciprocityTheory.ChartRestriction.G.Semi.LB.Sec.compat` (`CubeSymmetricSwapFirst.lean:45-47`) and `GlobalTheory.Cartier.IsRatSec` (`IsEqnIffGeneratesAtInv.lean:578-580`, SOURCE-READ).
   - Removed the false assumption that $X_\sigma(\C)$ comes with $D$-dimensional complex charts, and defined smoothness directly via `CxPts.CInfAt` (`ExistsIsClosedImmersionGenericPoint.lean:30-34`, SOURCE-READ); also added conjugation-invariant weight shifts `HermLB.shift`.
   - Unfolded `GlobalTheory.AlgChart` (`DetJacMatCoordsEqTransitionJacobianDet.lean:150-168`, SOURCE-READ), stated Radon-measure gluing of weighted Lebesgue pushforwards for $\mu_{\sigma,\pm}$, and corrected `GenSmooth` (`AnRead p σ D`) to require covering by $D$-dimensional **algebraic** charts.
   - Removed duplicate `|_Z` in `(d)`, replaced `X_i` by `T_i` in `(e)`, fixed `GlobalTheory.IsNef` (`LineBundleGlobalSectionsDimCongrPicardClass.lean:40-45`, SOURCE-READ) to schemes over a **field** $\Bbbk$, and specified locally Noetherian characteristic-$0$ horizontal closed integral curves in `HermLB.IsNef`.

2. **`P9.S3.R02` (Statement WRONG & Proof Major $\to$ Fixed):**
   - Separated hypotheses cleanly: part `(a)` (and the multiprojective construction of `(b)`) assumes \cref{res:P9.S1.R11} and \cref{res:P9.S1.R14}(i), while `(b)` alternatively follows from \cref{res:P9.S1.R14}(iii) (cf.\ \cref{res:A.9.5}).
   - Corrected `Geo.HermLine` multidegree to $a \in \Z^{m+1}$ and removed smoothness from the hypothesis on $A$ (since smoothness of $A$ is deduced from `IsHermRep M A` via `GlobalTheory.T.hermitian_line_bundle_smooth`, PROOF-READ); cited `\cref{res:P9.S1.R21,res:P9.S1.R23,res:P9.S1.R24}`.
   - Eliminated Lean `Option.elim` syntax `o \mapsto \bar B(u)` in `(b)(ii),(iv),(vii)` via index set $\{0\} \sqcup \iota$, added explicit Chern-integrability and bundle pairing in `(b)(vii)`, added the full statement of `GlobalTheory.Published.HeightProjection` (`ResidueDegreeOfIsClosedImmersion.lean:102-108`, SOURCE-READ) in `CycleHeights`, and corrected the proof summary of `FormZ`, `MixZ`, `ProjQ`, and `Read1.bridge3` (`ExistsMetricExtB.lean:116-187`, PROOF-READ).

3. **`P9.S3.R03` (Proof Major $\to$ Fixed):**
   - Replaced false `(\cref{res:A.9.5})` citation in Step 1 with ampleness + residue-characteristic fibre-dimension bound + prime avoidance (`NoethGens.exists_gens`, PROOF-READ).
   - Fixed the missing factor $[K(k):\Q]$ error in Steps 3 and 5: explained the field-degree identity $[K(X) : \Q(x_1^n/x_0^n,\dots,x_D^n/x_0^n)] = (en)^D \operatorname{gdeg}(\bar L, D)$ over $\Q$ via the projection formula and $\operatorname{gdeg}(\cO(1)_{\mathrm{FS}}, D) = [K(k):\Q]$, replacing the nontrivial `\LeanRef` on `finrank_functionField_quotientSubfield_eq_degree` (`FinrankFunctionFieldQuotientSubfieldEqDegree.lean:17-34`, PROOF-READ).
   - Restored the missing factor $\tfrac{1}{2}$ in Step 4 between the log-count limit $(a' - a)/(D+1)!$ and the $L^2$ Gram log-determinant limit $2(a' - a)/(D+1)!$ (`TendstoLogSectionCountChangeOfMetric.lean` & `TendstoLogDetGramChangeSemiPositiveMetric.lean:53-97`, PROOF-READ) via interpolation $\bar L(\theta u)$, $\theta \in [0, 1]$.

4. **`P9.S3.R04` (Statement Deviation & Proof Major $\to$ Fixed):**
   - Added `\cref{res:A.9.2}`(e) (`NefNumerics`) to the statement preamble and `GlobalTheory.arithHilbertSamuel_of_principalisation` (`ArithHilbertSamuelOfPrincipalisation.lean:11-15`, SOURCE-READ) to `\Lean`.
   - Added the $D=0$ case and the `height_generic_nonneg_of_ample` shift-and-section contradiction argument (`HeightGenericPointNonnegAmpleSemiPositive.lean:14-71`, PROOF-READ) in the arithmetic Kleiman proof.
   - Fixed transcendence basis phrasing (`K(X)/\Q`, equivalently `K(X)/K(k)`), removed circular `(\cref{res:A.9.6})` citation in `(b)` (invoking internal monotonicity `selfInter_mono_of_isNef` from \cref{res:P9.S3.R02}(b) and arithmetic Kleiman), and added the chain-peeling induction (`BoxFamilyMovingPartsChainBound.lean:35-118`, PROOF-READ) with `rank_le_fubiniStudy_boxFamily`.
   - Fixed the `(d)` (`VolGeOfHilbertSamuel`) argument (`VolGeOfHilbertSamuel.lean:26-86` and `lc_add_A_le`, `SmallSectionCountContinuousFromAbove.lean:36-89`, PROOF-READ): shifting $\bar L^n \otimes \bar A$ works for any $n \ge 1$ via `\cref{res:A.9.2}`(e), and the upper bound on $\log\#\widehat{H}^0(X, \bar L^{nm} \otimes \bar A^m)$ comes from controlling denominators after multiplying by $s^m$ using $t$ (`arith_small_sections_encard_mul_le_finite_level`, `mem_smallSectionBall_of_mul_pow_section`), not vice versa.

5. **`P9.S3.R05` (Statement Deviation & Minor $\to$ Fixed):**
   - Relaxed $B \in \N$, clarified $\sigma(w_{\cdot k}) \in \C^N$, avoided index clash $l \to r$, removed false `by \cref{res:A.9.5}` from the statement preamble, aligned `HeightTie` (`HermSysHypOneLeLambdaZero.lean:73-78` & `FormHeightEqHt.lean:41-78`, PROOF-READ) to $d' \ge 1$ and arbitrary $d \in \N$, added `\LeanRef{GlobalTheory.HSShort.htMul}` (`ExistsRightInvOfSpan.lean:26-40`, PROOF-READ) for `(a)`, and cited Philippon (1991, 1995) / Bost--Gillet--Soulé (1994, \S\S1.2, 4.1) (cf.\ \cref{res:A.9.5}(b)) for `(b)`.

6. **`P9.S3.R06` (Statement Deviation & Proof Major $\to$ Fixed):**
   - Added explicit $\cO_F$-finite generation to the definition of a full $\cO_F$-lattice, added $B \in \N$, and renamed bounds $B_k \to C_k$ to eliminate clash with block count $B$.
   - Removed Lean syntax `b.\det(v)` and replaced the erroneous $\sum \cO_F b_i \subseteq M$ index claim with the actual Lean argument (`FiniteHeightSubMeanLeDegreeFullLatticeDetIdeal.lean:73-147`, PROOF-READ): integral frame $v \in M^d$, $L = \sum \cO_F v_i \subseteq M$, $\delta = \det_b(v) \in F^\times$, fractional-ideal index $[B : \cO_F] \le [M : L]$, product formula for $\delta$, and $\det(\langle v_i, v_j\rangle_\sigma) = \abs{\sigma(\delta)}^2\det(\langle b_i, b_j\rangle_\sigma)$.

7. **`P9.S3.R07` Preamble, `L1`–`L4`, and `R07` (Wrong / Deviation / Proof Fixes $\to$ Fixed):**
   - Eliminated all Lean dot-notation leaks (`b.\mathrm{repr}\, x`, `.j`, `.x`, `.\beta`) by defining $c_i$ cleanly and unpacking $\kappa = (j(\kappa), t(\kappa), \beta(\kappa), x(\kappa))$; unified standard basis vectors as $\mathbf{1}_0,\dots,\mathbf{1}_{N-1}$; defined $\mathrm{word}, \mathrm{pw}$ over any $F$-algebra $E$ and defined $\langle u, v \rangle$ on $E^N$; corrected `ShortCols` norm thresholds (`\Lambda_0, \Lambda_D, \Lambda_T`).
   - Added missing `S.Hyp` (`(H1)--(H6)`) to `L2`, clarified $E/F$, $A'$, $s \in (E^N)^D$, and fixed `v(\kappa, u)` / `P_i(\kappa)` phrasing.
   - In `L3`: fixed typo `= e_i` $\to$ `= e_{i'}`, added `FiniteDimensional E (U_r)`, added local quantifiers $D, a, \delta, e \in \N$ and exact matrix entries $M_{(\alpha',p'),(\alpha,p)} = \mathbf{1}_{\alpha'=\alpha} w_{p'}^e R_{p',p}$ in `(c)` matching `det_symbolBlock` (`DetRationalSectionsEqPowProductLinearForms.lean:18-32`, PROOF-READ), fixed subscript `z_{\mathrm{ix}(a,i')}` $\to$ `z_{\mathrm{ix}(a,i)}` and reconstructed the dependent/independent case split and block-triangular matrix $N$ from `det_filtration_symbols` (`AlternatingMapDetFiltrationWithSymbols.lean:22-197`, PROOF-READ).
   - In `L4`: added field extension / $E$-module hypothesis and restored missing exponent `^{\abs{\operatorname{MonoDeg}(D,a)}}` on `\det R`.
   - In `R07`: restored missing $s \in (F^N)^D$ and full universal quantifiers for `(E, A', s, \Phi, y_p, \mathrm{col}, m, \mathrm{ix})` in `(b)`, fixed `(a)` witness phrasing, and fixed transposed $(p', p)$ entry in `B_a` (`\mathbf{1}_{\alpha'=\alpha}\,\mathrm{res}(\iota m_p)_{p'}`) matching `det_rational_eq_pow` (`DetRationalSectionsEqPowProductLinearForms.lean:33-151`, PROOF-READ).
   - Wrapped all `\Lean{...}` lines with `{\raggedright\sloppy ... \par}`, inserted `\allowbreak{}` across `\Lean` and `\LeanRef` names, added `\begingroup\setlength{\emergencystretch}{3em}% ... \endgroup`, and broke wide displays across `multline*` / `align*`, reducing overfull hboxes > 10pt from `73` (max `337pt`) to `2` (max `29pt`) with `0` undefined control sequences and `0` multiply defined labels.
