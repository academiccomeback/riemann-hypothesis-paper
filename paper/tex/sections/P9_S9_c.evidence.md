# P9_S9_c evidence (chunk P9_S9_c, units P9.S9.R09b, P9.S9.R09c, P9.S9.R01, and P9.S9.R10a)

Output: `E:/Riemann Hypothesis/paper/tex/sections/P9_S9_c.tex` (body only; chunk 3 of 4 of Part IX, section 9 "The covolume bound", no `\section` header).
Build: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P9_S9_c.tex" --name P9_S9_c` -> `OK P9_S9_c pages=16` (planned ~22.0; ceiling ~35), `0` undefined control sequences, `0` multiply defined labels, `0` overfull boxes `> 10pt` (`max 7pt`). The `109` undefined references all point to other Part IX units, earlier parts (`P0`, `P2`, `P3`), or Appendix A (`A.4.3`, `A.8.8`, `A.9.1`--`A.9.3`, `A.9.5`--`A.9.8`, `A.9.10`--`A.9.12`); every `\cref` target in `P9_S9_c.tex` was verified against `results_part1..15.jsonl` and local labels (`Missing crefs: []`). Every `\Lean` (64 declarations) and `\LeanRef` (27 declarations) name and all 17 Ledger entry-point names were verified present in the Lean index via `rhq.py sig`.

Evidence key: **PROOF-READ** = Lean proof body read directly from the archive; **STATEMENT-READ** = Lean `sig` / definitions read directly without reading the full proof body; **INFERRED** = inferred without direct reading.

## Added helper lemmas (Split REQUIRED in blueprint; editors to number)
- `res:P9.S9.R09b.L1` Geometric conditions for quotient weights on good covers (`GlobalTheory.CovHt.GeomBound.geometric_height_bound_at_place`, `geom_of_prints_toroidal_deepGood_size`, `GlobalTheory.T.covHt_geom_of_siegel_toroidal_semiAbelian`). Placed before `R09b`.
- `res:P9.S9.R09b.L2` Error-budget bound for divided quotient weights (`GlobalTheory.CovHt.BudgetPf.budgetAt`, `budget_alt`, `GlobalTheory.T.budget_of_hostN_of_liftWeight_of_size`). Placed before `R09b`.
- `res:P9.S9.R09b.L3` Lower bound for Chow-form image heights from short generators (`GlobalTheory.ImageHeightNonneg.imageHeight_nonneg_of_divisor`, `imageHeight_add_log_nonneg`, `IsImageHeight.neg_log_le`, `GlobalTheory.CovHt.HtTopG.height_add_log_nonneg`, `formHeight_linSubst`, `formHeight_ge`). Placed before `R09b`.
- `res:P9.S9.R09b.L4` Volume comparison via carrying sections and nef image models (`GlobalTheory.CovHtCmp.compVol_le_volL_deep`, `compVol_le_volL`, `SelfIntersectionVolumeEstimates.ImageNefG.exists_nef_model_of_image`, `VolUpG.volume_line_bundle_le`, `GlobalTheory.CovHt.HtTopG.slope_le_height`, `GlobalTheory.T.image_admits_model`). Placed before `R09b`.
- `res:P9.S9.R01.L1` Descent of cusp-form slopes from a good cover to the core level (`GlobalTheory.CovTop.RingStep.ring_of_covering_descent_alt`, `GlobalTheory.T.covering_ring_of_prints_gram_deepGood`, `GlobalTheory.CovTop.RingAt`). Placed before `R01`.
- `res:P9.S9.R10a.L1` Non-vanishing on toroidal models of unitary Shimura varieties (`GlobalTheory.CompanionTheory.Ar.Rec.exists_nonvanishing_of_toroidal`, `PositivityTheory.Xj7N.NV`). Placed before `R10a`.
- `res:P9.S9.R10a.L2` Local unit-map surjectivity and archimedean bound for small cusp sections (`PositivityTheory.Xj7N.local_unit_map_surjective`, `weil_height_archimedean_contribution`, `norm_small_le`, `norm_genVal_le`, `GlobalTheory.HSApp.vanBd_le_space`, `fjZero`, `exists_arc_secZ'`). Placed before `R10a`.
- `res:P9.S9.R10a.L3` CDVR regularity and complex-point norm bound for small cusp sections (`ChowFormHeightComparison₂.SmallGenerators.fin_small_gen`, `RegularPointExistence.reg_of_val`, `weight_sections_cdvr_estimate`, `weight_sections_height_estimate`, `GenericDenseBound.norm_le_of_emb`, `weil_height_comparison_of_degree_bound`). Placed before `R10a`.
- `res:P9.S9.R10a.L4` Injectivity of small cusp sections into an image model (`PositivityTheory.Xj7N.small_sections_injective`, `Inj.small_sections_injective_of_self_intersection_bound`, `Inj.injectivity_weight_sections_of`, `Inj.exists_rat_small`, `SelfIntersectionVolumeEstimates.SmallSectionsInject`). Placed before `R10a`.
- `res:P9.S9.R10a.L5` Self-intersection bound for image models from Chow-form heights (`ChowFormHeightComparison₂.chow_form_height_comparison`, `chow_form_height_bound`, `PositivityTheory.UnitarySelfGeneration.weil_height_inequality`, `height_bound_of_chowFormHeight`, `volume_le_self_intersection`, `vuself_gen`, `SelfIntersectionVolumeEstimates.SelfIntersectionBound`). Placed before `R10a`.

---

## P9.S9.R09b Proposition: Heights of components (Origin F, Ready C, Split REQUIRED)
- **PROOF-READ**:
  - `SelfIntersectionVolumeEstimates.height_lower_bound_general_alt` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/HeightLowerBoundGeneral.lean`)
  - `GlobalTheory.CovHt.HtTopG.heightAt_eq_of_cover`, `slope_le_height`, `height_add_log_nonneg` (`HeightAddLogNonneg.lean`)
  - `GlobalTheory.CovHt.HtTopG.height_of_meanAll_bound` (`HeightOfSteps.lean`)
  - `GlobalTheory.ImageHeightNonneg.imageHeight_nonneg_of_divisor` (`ImageHeightNonnegOfDivisor.lean`), `imageHeight_add_log_nonneg`, `IsImageHeight.neg_log_le` (`ImageHeightAddLogNonneg.lean`)
  - `GlobalTheory.ImageHeightUnique.formHeight_linSubst` (`IsImageHeightUnique.lean:403-442`), `GlobalTheory.FormHtLower.formHeight_ge` (`MeasurePreservingRotBlock.lean:401-410`)
  - `GlobalTheory.CompHt.exists_isFrame`, `delPrime_eq` (`IsHomogeneousCompIdeal.lean:1-296`), `isImageHeight_imageHeight` (`AevalEqZeroOfMemConeIdeal.lean:200-420`)
  - `GlobalTheory.CovHtCmp.compVol_le_volL` (`WeightAbsEntrySumNonneg.lean:220-265`), `SelfIntersectionVolumeEstimates.VolUpG.volume_line_bundle_le` (`VolumeLineBundleLe.lean`), `SelfIntersectionVolumeEstimates.ImageNefG.exists_nef_model_of_image` (`ExistsNefModelOfImage.lean`), `GlobalTheory.T.image_admits_model` (`ExistsModelOfImage.lean:1-122`), `GlobalTheory.T.isNef_shifted_fubiniStudy_of_short_generators` (`IsNefShiftedFubiniStudyOfShortGeneratorsStatement.lean:11-13`)
  - `GlobalTheory.CovHt.GeomBound.geometric_height_bound_at_place`, `geom_of_prints_toroidal_deepGood_size`, `GlobalTheory.T.covHt_geom_of_siegel_toroidal_semiAbelian` (`GeometricOfHyp.lean`, both files)
  - `GlobalTheory.CovHt.BudgetPf.budgetAt`, `few_bad`, `log_rd`, `ell_le`, `htCost_le`, `pp_bounds`, `sizes` (`BudgetOfSizeAndWeight.lean`), `budget_alt` (`BudgetAltAlt.lean`), `budget_of_hostN_of_liftWeight_of_size` (`BudgetStatement.lean`)
  - `GlobalTheory.QuoWt.atPoint` (`WeightParameterStrictAntitone.lean:1-75`, plus `sig` 69-142)
  - `GlobalTheory.CovTop.HeightAt`, `DegAt`, `ShareAt`, `DeepGoodAt`, `SizeAt`, `Quo`, `lenT`, `zed`, `uPrime` (`CovolXOfCovol.lean:1-294`, `IsHomogeneousCompIdeal.lean:111-112`)
- **STATEMENT-READ**:
  - `GlobalTheory.CovHt.KeySection.cover_height_section_bound_alt`, `theta_function_le_bergman_kernel_alt` (`ExistsSectionBoundedByBergmanKernel.lean:24-116`)
  - `GlobalTheory.CovHtCmp.exists_scalar` (`WeightAbsEntrySumNonneg.lean:39-70`)
  - `GlobalTheory.DegTop.compDeg_le`, `GlobalTheory.T.covering_domain_lattice_regularity`, `GlobalTheory.T.birOn_wtOf_of_consecutive_gap_bound`, `GlobalTheory.T.proportionality_principle_compactification`, `GlobalTheory.T.countingVolume_le_selfIntersection_nefHermitianBundle`, `GlobalTheory.MeanTop.DividedSlope.g_pos`, `GlobalTheory.MeanTop.spread_le_at`
- **Route**: Split into `L1` (geometric conditions: Gram frame, finite generation, birationality, and $(1-\rho_B(u_1))\deg_Z(u_1)\le\deg'_Z(u_1)$ from `P9.S8.R08`, `R09`, `R11`), `L2` (error budget with explicit constant $83400$: $\le 15$ prime factors in $M'$, divided-weight gap $g>0$, bounds on $T\norm{u'}_1$, $B(u',g)$, $\ell_D$, $\mathrm{cost}_{\mathrm{HT}}(B)$, and row spread), `L3` (lower bound $h_Z(u_1)+\log\Lambda\ge 0$ via Gram frame, integral Chow form, unimodular base change, and Mahler-measure lower bound), `L4` (volume comparison using carrying sections, Hodge--Tate comparison, balanced scalar $\alpha$, nef shifted Fubini--Study image model, and nef arithmetic Hilbert--Samuel `A.9.6`(b)), and `R09b` combining `L1`--`L4` with `P9.S8.R06`, `R16`, `R17` to produce $C=C_s+C_m+C_b+C_0 C_b$ and close over $\clsA_{\mathrm{hyp}}$.
- **Sketch vs. Lean disagreements**:
  1. `P9.S9.R09b`'s TRACING QUEUE lists `GlobalTheory.CovHt.KeySection.cover_height_section_bound_alt` (241). Inspection of `ExistsSectionBoundedByBergmanKernel.lean` and `HeightLowerBoundGeneral.lean` shows that it is already discharged under `P9.S8.R16` (`Mult` / `MultAt`), whereas `height_lower_bound_general_alt` builds `GeometricCondition` (`R09b.L1`) and `ErrorBudgetCondition` (`R09b.L2`) before invoking `height_of_meanAll_bound`.
  2. `P9.S9.R09b`'s `lean_roots` lists `ChowFormHeightComparison₂.chow_form_height_comparison`, while `height_lower_bound_general_alt` actually takes `VolumeEstimateHypotheses` (`SelfIntersectionBound ∧ SmallSectionsInject`) as an input hypothesis, proved later in `P9.S9.R10a`. To preserve file order without forward references, `R09b` and `R09b.L4` state both volume-estimate bounds as explicit hypotheses, which are later discharged by `P9.S9.R10a`.
  3. Blueprint `$c_c$` = `R16`'s $c_{c,0}$ plus $\mathrm{cost}'_B=\mathrm{cost}_{\mathrm{HT}}(B)\norm{u'}_1$: confirmed (`heightAt_eq_of_cover`). Also $\bar\omega$ in `uPrime` is `hodgeWt Dw` ($\mathbf{1}_{<p_j}-\mathbf{1}_{\ge p_j}$), subtracted with coefficient $3r$.
- **Extra deps not in `deps` of `results_part9.jsonl`**: `P2.S4.R01b` ($m^2\le k$), `P3.S4.R11` (closedness conjunction), `A.9.1`, `A.9.2`, `A.9.5`, `A.9.6`, `A.9.10`, `A.9.11`, `A.9.12` (classical inputs of geometric and volume lemmas). Note: `P9.S9.R09` and `P9.S9.R10` listed in blueprint `deps` are not invoked inside `height_lower_bound_general_alt`.
- **STATEMENT PASS (`R09b` Ready C)**: Unfolded `HeightAt`, `Quo`, `DeepGoodAt`, `DegAt`, `ShortAt`, `GeomAt`, `MultAt`, `BudgetAt`, `SizeAt`, `zed` ($\zeta(u_1)$), `err`, `unitE`, `VolumeEstimateHypotheses`, and `Closed` on $\clsA_{\mathrm{hyp}}$ into explicit inequalities over $Z\in\mathrm{Comp}(Y)$ and quotient weights $u_1$. No Lean identifier appears in printed statements. PASS.

---

## P9.S9.R09c Proposition: Slope of the cusp lattice of a cover (Origin F, Ready A)
- **PROOF-READ**:
  - `GlobalTheory.CovTop.FromComp.core`, `atPoint` (`UniformLowerBoundOfSums.lean`)
  - `GlobalTheory.CovTop.FromComp.u_low_of_cover_hyps` (`ULowOf.lean`)
  - `Formalism.ExtensionFiltration.mean_height_sum_bound` (`DivisionInequalityWithCovolume.lean`), `CombinedAverageDegreeBound`, `CombinedAverageDegreeBoundOf.lean`, `sumComponents'` (`SumComponents.lean`)
  - `GlobalTheory.CovTop.UAt`, `ShareAt`, `DegAt`, `SumAt` (`CovolXOfCovol.lean`)
- **STATEMENT-READ**: `GlobalTheory.CovTop.HSAt`, `P9.S9.R09a` interface.
- **Route**: Part~(i) proves the elementary weighted averaging inequality (`core` / `sumComponents'`): bounding $\frac{1}{\#\mathcal{I}}\sum_c (h_c+c_s)\ge \mathsf{m}_0$, using $A_*\log(2+y)\le y + A_*\log\max(A_*,1)+2$ and $\abs{h_c}\le h_c+2c_s$ to linearise the $\widehat{\deg}_c$ lower bound, comparing total weights $W=\sum_c B_n\delta_c\le \sum_c \mathrm{rk}_c=S$ with $(1-\rho)W\le \mathsf{n} B_n\delta'$, and bounding the resulting negative shift by $(3C_1+C_2+4)E$. Part~(ii) instantiates $\mathcal{I}=\mathrm{Comp}(Y)$ via `P9.S8.R08`, `R11`, `R13`, `R17a`, `P9.S9.R09a`, `R09b` and closes over $\clsA_{\mathrm{hyp}}$.
- **Sketch vs. Lean disagreements**:
  - `QuoWt.atPoint` in `lean_roots` is used inside `GeometricOfHyp` and `BudgetOfSizeAndWeight` rather than directly in `UniformLowerBoundOfSums.lean`.
  - Notice the factor $2$ in $\mu\ge 2\sum_c \widehat{\deg}_c/\sum_c \mathrm{rk}_c$ reflects the archive's half-normalised `degC` relative to `slope_sq = 2 * slope`.
- **Extra deps not in `deps` of `results_part9.jsonl`**: `P3.S4.R11` (conjunction of closed conditions), `P9.S8.R17a` (`SizeAt`, $3d_{\mathrm{Fl}}+5\le T$, $z<1$, $\rho<1$).
- **STATEMENT PASS**: Ready A (explicit real averaging inequalities in (i); unfolded `UAt` in (ii)). PASS.

---

## P9.S9.R01 Theorem: Core slope for rows $j<m$ (Origin F, Ready C)
- **PROOF-READ**:
  - `GlobalTheory.CovTop.LowCover.lowAt_of_cover`, `numeric` (`LowerBoundOfAllEstimates.lean:1-106`)
  - `GlobalTheory.CovTop.LowCover.low_of_cover_hypotheses` (`LowOfCoverHypotheses.lean`), `liftLowBound_of_cover_estimates` (`LowOfCoverHypothesesStatement.lean`)
  - `GlobalTheory.CovTop.RingStep.ring_of_covering_descent_alt`, `covering_ring_of_prints_gram_deepGood` (`RingOfCoveringDescent.lean:1-64`)
  - `GlobalTheory.CovTop.LowAt`, `RingAt`, `MapsAt`, `RkAt`, `GminAt`, `FlatAt`, `UAt`, `SizeAt`, `kap`, `mainT` (`CovolXOfCovol.lean`)
- **STATEMENT-READ**:
  - `GlobalTheory.T.cuspFormLattice_slope_sq_goodCover_le_core` (`CuspFormLatticeSlopeSqGoodCoverLeCoreStatement.lean:7-9`)
  - `GlobalTheory.DescentFamily.descent` (`HtMapLeOfPoints.lean:69-144`)
- **Route**: Lemma `R01.L1` (`RingStep`) combines `P9.S9.R10b` with the good-cover field-size bound $\log\abs{d_{F_Y}}/[F_Y:\Q]\le 391\,z_0^2$ ($z_0=f r L_x$) and host-numeric bounds at $M=4$ ($z_0^2\le z_0^{12}\le x^A$, $391 x^A\le (x^A)^4\le b$) to deduce $\slope(B_Y)-2b\le \mu_{\mathrm{core}}$. Theorem `R01`~(i) applies the slope-descent inequality (`P3.S1.R13`) to $A_{\mathrm{lat}}=S_{\kappa_j-c_0\eta}(Y)_{\mathrm{int}}\to B_Y$ with $\alpha=b$, $\lambda=P_*\Pi_\kappa$, $\eta=b/(P_*\Pi_\kappa)$, $\theta=-\mathrm{cov}_j-(C_F+C_U)\err-2b$, chained by `numeric` to $-\mathrm{cov}_j-(2(C_F+C_U)+9)\err$. Part~(ii) combines this for $j<m$ with `P9.S9.R04` for $j=m$ to obtain `LowAt` for all $1\le j\le m$ with constant $\max(C_D,2(C_F+C_U)+9)$.
- **Sketch vs. Lean disagreements**:
  - Lean's `LowOfCoverHypotheses` proves `LowAt` for all $1\le j\le m$ (not only $j<m$) by incorporating `LowDefectCondition` (`P9.S9.R04`) for $j=m$ with constant $\max(C_D, 2(C_F+C_U)+9)$.
  - Blueprint `SizeAt` and `GminAt` write $\Pi\kappa$; in Lean (`CovolXOfCovol.lean`), `kap p i` is $\Pi_\kappa=\sum_{\tau,\ell}\abs{\kappa_{j,\tau,\ell}}$ (not $\kappa_j$), and in `RingOfCoveringDescent.lean` `zBase` is $f r L_x$ (not $f r^2 L_x$). Both are rendered faithfully.
- **Extra deps not in `deps` of `results_part9.jsonl`**: `P3.S4.R11` (closedness conjunction), `P9.S9.R04` (definite case $j=m$ in (ii)), `P9.S9.R06` (`GramCondition` in `R01.L1`).
- **STATEMENT PASS (`R01` Ready C)**: Unfolded `SizeAt`, `RingAt`, `MapsAt`, `RkAt`, `GminAt`, `FlatAt`, `UAt`, and `LowAt` into explicit norm, rank, slope, and parameter inequalities, with `P_* \Pi_\kappa` matching `CovolXOfCovol.lean`. No Lean identifier in printed statements. PASS.

---

## P9.S9.R10a Proposition: The volume-estimate hypotheses (Origin F, Ready D, Split REQUIRED)
- **PROOF-READ**:
  - `SelfIntersectionVolumeEstimates.VolumeEstimateHypotheses`, `SelfIntersectionBound`, `SmallSectionsInject` (`VolumeEstimateHypotheses.lean`)
  - `PositivityTheory.Xj7N.small_sections_injective` (`SmallSectionsInjective.lean`), `Inj.small_sections_injective_of_self_intersection_bound` (`SmallSectionsInjectiveOfSelfIntersectionBound.lean`), `Inj.injectivity_weight_sections_of`, `Inj.exists_rat_small`, `Inj.eq_zero_of_genVal'` (`InjectivityWeightSectionsOf.lean:1-148`)
  - `PositivityTheory.Xj7N.weil_height_comparison_of_degree_bound` (`WeilHeightComparisonOfDegreeBound.lean`), `weil_height_archimedean_contribution` (`WeilHeightArchimedeanContribution.lean`), `local_unit_map_surjective` (`LocalUnitMapSurjective.lean`), `norm_genVal_le` (`NormGenValLe.lean`), `NV` (`NV.lean`)
  - `GlobalTheory.CompanionTheory.Ar.Rec.exists_nonvanishing_of_toroidal`, `eventually_sec_of_ample_add` (`ExistsNonvanishingOfToroidal.lean`)
  - `ChowFormHeightComparison₂.weight_sections_cdvr_estimate`, `RegularPointExistence.reg_of_val`, `SmallGenerators.exists_val` (`WeightSectionsCdvrEstimate.lean:1-184`), `weight_sections_height_estimate` (`WeightSectionsHeightEstimate.lean`), `GenericDenseBound.norm_le_of_emb` (`FiniteTypeSections.lean:44-132`)
  - `ChowFormHeightComparison₂.chow_form_height_comparison`, `chow_form_height_bound`, `CF.chowFormHeight_of_arch` (`ChowFormHeightComparison.lean`, `ChowFormHeightOfArch.lean`)
  - `PositivityTheory.UnitarySelfGeneration.weil_height_inequality`, `height_bound_of_chowFormHeight`, `volume_le_self_intersection`, `vuself_gen` (`WeilHeightInequality.lean`, `HeightBoundOfHyp.lean`, `VolumeLeSelfIntersection.lean`, `VuSelfOf.lean`)
  - `PositivityTheory.UnitarySelfGeneration.VuOnto.tw_of_dec`, `exists_comb` (`VuOntoA.lean`, `VuOntoB.lean`, `VuOntoC.lean`)
  - `GlobalTheory.CuspFrom.exists_arc_secZ'` (`ExistsLaurentArcDegeneratingOnModelConvergence.lean:140-244`), `GlobalTheory.HSApp.vanBd_le_space`, `VanishingBound.fjZero` (`VanBdLeSpace.lean:29-125`)
  - `GlobalTheory.TopCovolSlim2Use` usage (`TopCovolSlim2Use.lean:21`, discharging `VolumeEstimateHypotheses`)
- **STATEMENT-READ**:
  - `ChowFormHeightComparison₂.SmallGenerators.fin_small_gen` (`CdvrPoint.lean:297-467`), `ChowFormHeightComparison₂.RegularPointExistence.exists_cdvr_point_gen` (`ExistsPointOfValGen.lean:79-287`), `GlobalTheory.Frames.FramedBaseChange.exists_frMap` (`ExistsFramedPointBaseChangeAlgebraMap.lean:60-90`)
  - `PositivityTheory.Xgn.t_xgz_height_r_vol_up_model_mat` (`XXgzHeightRVolUpModelMat.lean:104-153`), `PositivityTheory.UnitarySelfGeneration.UnitProductCombination.gen_all`, `isometric_fs` (`ValFUnitNeZero.lean`, `MulEqOneOfComb.lean`), `GlobalTheory.ZH.exists_isCl_isProjOver` (`ExistsProjectiveClosureIsProjOver.lean:93-132`), `GlobalTheory.ImageHeightUnique.imageHeight_eq` (`IsImageHeightUnique.lean:478-483`), `PositivityTheory.UnitarySelfGeneration.FrameHeightScaling.formHeight_smul` (`VuSelfA.lean:42-65`)
  - `GlobalTheory.NonDomVanish.eq_zero_of_lt`, `GlobalTheory.ArcCM.known_holds`, `GlobalTheory.Reg.genFrEx_and_genFromTest`, `PositivityTheory.Xj7N.fac_nsmul`
- **Route**: Split into 5 helper lemmas `L1`--`L5` matching the two conjuncts of `VolumeEstimateHypotheses := SelfIntersectionBound ∧ SmallSectionsInject`: `L1` constructs non-vanishing algebraic automorphic sections via ample boundary-twisting + Borel--Weil + Serre on toroidal flag bundles; `L2` derives the archimedean evaluation bound on $Z$ from local unit-map surjectivity (`i` in Ledger), frame Cauchy--Schwarz, and Bergman-kernel comparison; `L3` establishes CDVR regularity on charts and pointwise complex norm bounds for small cusp sections; `L4` proves injectivity of small cusp sections into small global sections of $\bar L_0(s)^{\otimes 8i}$; and `L5` proves the self-intersection bound $\alpha\le [K:\Q](d_{\mathrm{im}}+1)\delta(h_{\mathrm{im}}+s)$ via Chow-form scaling, projective closures, and arithmetic projection.
- **Sketch vs. Lean disagreements**:
  1. The blueprint sketch listed only `small_sections_injective` as a resolved root and described `SelfIntersectionBound` as bounded by "the mean volume slope up to $\mathrm{err}$". In Lean, `SelfIntersectionBound` is the deterministic Chow-form arithmetic self-intersection inequality $\alpha \le [K:\Q](D+1)\deg_{\mathrm{im}}(h_{\mathrm{im}}+t)$ (`chow_form_height_comparison`, no $\mathrm{err}$ term and no dependence on volume slopes), and `SmallSectionsInject` requires $[E:\Q]/2>2$, goodness, birationality, no base locus on model valuations, $\deg_Z(\lambda)>0$, and the toroidal non-vanishing property `NV` proved in `L1`.
  2. Both clauses together form `SelfIntersectionVolumeEstimates.VolumeEstimateHypotheses` (`SelfIntersectionBound ∧ SmallSectionsInject`), discharged cleanly at `TopCovolSlim2Use.lean:21`.
- **Extra deps not in `deps` of `results_part9.jsonl`**: `P9.S9.R09b.L1` / `R09b.L4` (weight regularity / image model framework), `A.9.10` / `A.9.12` via `GoodOn` / `BirOn`.
- **STATEMENT PASS (`R10a` Ready D)**: Unfolded `VolumeEstimateHypotheses`, `SelfIntersectionBound`, and `SmallSectionsInject` into explicit algebraic and Arakelov-geometric statements; no Lean identifiers appear in printed statements. PASS.

---

## DELEGATED TO THE FORMALIZATION (27 `\LeanRef` pointers; 27 distinct declarations)
1. `GlobalTheory.QuoWt.atPoint` (`R09b.L1`; **PROOF-READ**, lines 1--75 & `sig` 69--142): routine unfolding of quotient-weight floor inequalities showing $p_j,q_j\ge 1$, $[E:\Q]/2>2$, and consecutive gaps $\ge (d_{\mathrm{Fl}}+3)^2+2r$.
2. `GlobalTheory.DegTop.compDeg_le` (`R09b.L1`; **STATEMENT-READ**, `dom=7`, 9 lines): routine degree inequality comparing algebraic cusp-form degree to proportionality top degree for strictly antitone weights.
3. `GlobalTheory.CompHt.delPrime_eq` (`R09b.L1`; **PROOF-READ**, 4 lines): routine Vandermonde ratio identity $\deg'_Z(u_1)=(1-\rho_B(u_1))\deg_Z^{\mathrm{top}}(u_1)$.
4. `GlobalTheory.CovHt.BudgetPf.few_bad` (`R09b.L2`; **PROOF-READ**, 13 lines): finite prime-factor counting bound $\omega(g_0 g_1\cdot 15^e)\le 15$.
5. `GlobalTheory.MeanTop.DividedSlope.g_pos` (`R09b.L2`; **STATEMENT-READ**, 5 lines): positivity projection of divided-weight gap parameter $g>0$.
6. `GlobalTheory.CovHt.BudgetPf.pp_bounds` (`R09b.L2`; **PROOF-READ**, 12 lines): routine algebraic extraction $f^2 r^5\le P_*\le b$ from host-numeric bounds.
7. `GlobalTheory.CovHt.BudgetPf.sizes` (`R09b.L2`; **PROOF-READ**, 94 lines): routine arithmetic bounding divided-weight differences to get $T\norm{u'}_1\le 834 f m b$ and $1\le B(u',g)\le 132 b$.
8. `GlobalTheory.CovHt.BudgetPf.log_rd` (`R09b.L2`; **PROOF-READ**, 14 lines): elementary logarithmic division yielding $0\le\log\rd_E\le 2\Lx$.
9. `GlobalTheory.CovHt.BudgetPf.ell_le` (`R09b.L2`; **PROOF-READ**, 21 lines): elementary triangle inequality bounding $0\le \ell_D\le 9\Lx$.
10. `GlobalTheory.CovHt.BudgetPf.htCost_le` (`R09b.L2`; **PROOF-READ**, 37 lines): splitting $S_B$ into small and bad primes and applying Mertens' bound for $\mathrm{cost}_{\mathrm{HT}}(B)\le \log B+20+44\log\rd_E$.
11. `GlobalTheory.MeanTop.spread_le_at` (`R09b.L2`; **STATEMENT-READ**, 28 lines): elementary divided-weight difference bound $q_j\sum_\tau(\max_\alpha u'_{\tau,\alpha}-\min_\alpha u'_{\tau,\alpha})\le 6\norm{u'}_1$.
12. `GlobalTheory.CompHt.exists_isFrame` (`R09b.L3`; **PROOF-READ**, 41 lines): extracting an $\cO_K$-frame from finite generation and a conjugation-invariant Gram datum.
13. `GlobalTheory.CompHt.isImageHeight_imageHeight` (`R09b.L3`; **PROOF-READ**, 4 lines): projecting the chosen realiser `imageHeight` from `∃ x, IsImageHeight ... x`.
14. `GlobalTheory.CovHtCmp.exists_scalar` (`R09b.L4`; **STATEMENT-READ**, 31 lines): standard number-field Dirichlet-unit / weak-approximation lemma selecting $\alpha\in F_Y^\times$ matching prescribed finite and archimedean shifts up to a constant $C$.
15. `GlobalTheory.T.isNef_shifted_fubiniStudy_of_short_generators` (`R09b.L4`; **PROOF-READ**, `dom=19`): routine verification that shifting a Fubini--Study image model by $t\ge\log\Lambda$ yields a nef Hermitian line bundle.
16. `GlobalTheory.T.countingVolume_le_selfIntersection_nefHermitianBundle` (`R09b.L4`; **STATEMENT-READ**, 2 lines): direct interface translation of the nef arithmetic Hilbert--Samuel upper bound (\cref{res:A.9.6}~(b)).
17. `GlobalTheory.CovTop.LowCover.numeric` (`R01`; **PROOF-READ**, 34 lines): elementary real arithmetic chaining $\slope(B_Y)-2b\le\mu_{\mathrm{core}}$ and the descent bound into $-\mathrm{cov}_j-(2(C_F+C_U)+9)\err\le\mu_{\mathrm{core}}$.
18. `GlobalTheory.CompanionTheory.Ar.Rec.eventually_sec_of_ample_add` (`R10a.L1`; **STATEMENT-READ**, 17 lines): multiplying Serre's non-vanishing global sections of $\mathcal{P}_0^{\otimes N'}$ by powers of the canonical boundary section $s_B^{\mathsf{m}_0}$.
19. `GlobalTheory.Reg.genFrEx_and_genFromTest` (`R10a.L2`; **STATEMENT-READ**, 7 lines): unpacking existence of a generic framed test point on a component $Z$.
20. `PositivityTheory.Xj7N.fac_nsmul` (`R10a.L2`; **STATEMENT-READ**, `sig` verified): multiplicativity of the homogeneous scalar weight factor $\mathrm{fac}(\tau\lambda)=\mathrm{fac}(\lambda)^\tau>0$.
21. `PositivityTheory.Xj7N.norm_genVal_le` (`R10a.L2`; **PROOF-READ**, 13 lines): expanding an algebraic cusp form in the frame basis and applying Cauchy--Schwarz with the dual Gram matrix.
22. `ChowFormHeightComparison₂.SmallGenerators.exists_val` (`R10a.L3`; **PROOF-READ**, 30 lines): standard commutative-algebra criterion for regularity on a normal scheme via valuation subrings dominating a stalk.
23. `ChowFormHeightComparison₂.RegularPointExistence.reg_of_val` (`R10a.L3`; **PROOF-READ**, 40 lines): routine valuation bookkeeping translating $\nu(\mathrm{ev}_Z\phi)\le \nu(\mathrm{ev}_Z\eta)^{8i}$ via the model ratio identity into stalk regularity.
24. `PositivityTheory.Xj7N.Inj.exists_rat_small` (`R10a.L4`; **PROOF-READ**, 49 lines): standard rational-function presentation of global sections of $L_0^{\otimes 8i}$ divided by $s_0(w)^{8i}$.
25. `PositivityTheory.Xj7N.Inj.eq_zero_of_genVal'` (`R10a.L4`; **PROOF-READ**, 7 lines): combining zero generic evaluation on $Z$ with vanishing off $Z$ to deduce global vanishing.
26. `GlobalTheory.ImageHeightUnique.imageHeight_eq` (`R10a.L5`; **PROOF-READ**, 5 lines): uniqueness identification of `imageHeight` from any `IsImageHeight` witness.
27. `PositivityTheory.UnitarySelfGeneration.FrameHeightScaling.formHeight_smul` (`R10a.L5`; **STATEMENT-READ**, 23 lines): direct scaling calculation shifting `formHeight` by $(d_{\mathrm{im}}+1)\delta s$ when multiplying archimedean frame matrices by $e^s$.

---

## Ledger (real arguments not reconstructed)
Recorded in `Remark [Ledger]` (`\label{rem:P9.S9.R10a.ledger}`) inside `P9_S9_c.tex` for the Ready D unit `P9.S9.R10a` (`P9.S9.R10a.L2`, `L3`, `L5`):
1. `P9.S9.R10a.L2`~(i): dominant-weight vanishing (`GlobalTheory.NonDomVanish.eq_zero_of_lt`), twist-compatibility on toroidal flag models (`PositivityTheory.UnitarySelfGeneration.VuOnto.tw_of_dec`), local holomorphic reading on boundary charts (`PositivityTheory.UnitarySelfGeneration.VuOnto.exists_comb`), and Fourier--Jacobi vanishing along degenerating CM Laurent arcs (`GlobalTheory.T.extVan_section_has_cusp_form_match`, `GlobalTheory.HSApp.vanBd_le_space`, `GlobalTheory.CuspFrom.exists_arc_secZ'`, `GlobalTheory.ArcCM.known_holds`, `GlobalTheory.HSApp.VanishingBound.fjZero`).
2. `P9.S9.R10a.L3`: existence of complete-DVR specialisations of $\Omega(Z)$ and framed base change (`ChowFormHeightComparison₂.SmallGenerators.fin_small_gen`, `ChowFormHeightComparison₂.RegularPointExistence.exists_cdvr_point_gen`, `GlobalTheory.Frames.FramedBaseChange.exists_frMap`), and chart-by-chart archimedean estimate from complex embeddings (`ChowFormHeightComparison₂.GenericDenseBound.norm_le_of_emb`).
3. `P9.S9.R10a.L5`: Fubini--Study frame matrix, projective closure $Z_{\mathrm{proj}}$, and inner arithmetic B\'ezout / Mahler-measure Chow-height comparison (`PositivityTheory.Xgn.t_xgz_height_r_vol_up_model_mat`, `PositivityTheory.UnitarySelfGeneration.UnitProductCombination.gen_all`, `GlobalTheory.ZH.exists_isCl_isProjOver`, `ChowFormHeightComparison₂.CF.chowFormHeight_of_arch`, `PositivityTheory.UnitarySelfGeneration.UnitProductCombination.isometric_fs`).

---

## Page count
Harness: `OK P9_S9_c pages=16` (planned ~22.0; ceiling ~35; `0` undefined control sequences, `0` multiply defined labels, `0` overfull boxes `> 10pt`, max `7pt`).


---

## REVIEW RESPONSES

All issues identified in `E:/Riemann Hypothesis/paper/tex/reviews/P9_S9_c.review.md` (`blockers_found = 3`, `majors_found = 4`, `wrong_statements_fixed = 6`, plus 6 minor deviations) have been repaired in place in `E:/Riemann Hypothesis/paper/tex/sections/P9_S9_c.tex`:

### Summary of Fixes by Result
1. **`P9.S9.R09b.L1` (blocker -> fixed)**: Corrected $\bar{\omega} := -\mathbf{1}_{\ge p_j}$ (`GlobalTheory.CompHt.uPrime_apply` / `hodgeWt Dw`: $0$ for $\alpha<p_j$, $-1$ for $\alpha\ge p_j$, so $u'$ adds $+3r$ on $\alpha\ge p_j$ and leaves $\alpha<p_j$ unchanged). Moved closed `GlobalTheory.T.covHt_geom_of_siegel_toroidal_semiAbelian` to the first `\Lean` slot; added Grothendieck deformation (`A.9.7`), projective/point-separation inputs, and `SizeCondition`/`DeepGoodness` (`P9.S8.R08`, `P9.S8.R17a`); aligned `Closed` wording (`eventually at every point`); replaced undefined $\clsA_{\mathrm{hyp}}$ with $\clsA$.
2. **`P9.S9.R09b.L2` (major -> fixed)**: Fixed inherited $u'$ via corrected $\bar{\omega}$; moved closed `GlobalTheory.T.budget_of_hostN_of_liftWeight_of_size` to first `\Lean` slot; replaced $\clsA_{\mathrm{hyp}}$ with $\clsA$; wrote $\re\LdL{\chid}$ in $\ell_D$ (`Formalism.BasicNotions.dlogL D 1`) and $2\abs{d_E}M'$ in $S_B$; clarified $\abs{\log\Om}\le 3\Lx\implies \abs{\re\LdL{\chid}}\le 7\Lx$ in the proof.
3. **`P9.S9.R09b.L3` (minor -> fixed)**: Replaced `"integral unimodular base change"` in the proof with two-sided $\cO_K$-integral transition matrices between $N\times\mathsf{q}$ generating families for the same lattice $L$ (`formHeight_linSubst`); noted total complexity of $F_Y$ and conjugation-invariance of $\mathrm{Nm}_Z$.
4. **`P9.S9.R09b.L4` (major -> fixed)**: Moved `GlobalTheory.CovHt.HtTopG.slope_le_height` to first `\Lean` slot; restored complete explicit hypotheses of `SelfIntersectionBound` and `SmallSectionsInject` using `(X,p_{\mathrm{mod}},L_0,\iota_X,s_0)` and $\bar L_0(s)$; added $\Lambda\ge 1$; relaxed $B\ge 1$ to $B\in\R$ with $\mathrm{cost}'_B\ge 0$; added the $v(w)<\infty$ / no-base-locus side condition in Step 1 of the proof.
5. **`P9.S9.R09b` (major -> fixed)**: Added $\exists\,\delta'>0$ in `(i)` (`DegAt`); added closed family hypotheses (`P9.S8.R06`, `R08`, `R11`, `R17a`, `P9.S7.R15`) and explicit `x>\xF`, `x\ge x_0`, compatible realised points (`RowsTAlt`) in `(ii)`; replaced $\clsA_{\mathrm{hyp}}$ with $\clsA$; noted `P9.S7.R15` and `ReferenceWeight` in the proof of `(ii)`.
6. **`P9.S9.R09c` (minor -> fixed)**: Replaced $\clsA_{\mathrm{hyp}}$ with $\clsA$; clarified per-$(\Fam,\CH)$ quantifier scope of $(C_1,C_2)$ in `(ii)` (`u_low_of_cover_hyps`); noted $3D_{\mathrm{Fl}}+4=3(D_{\mathrm{Fl}}+1)+1$ in `(i)` proof.
7. **`P9.S9.R01.L1` (minor -> fixed)**: Replaced $\clsA_{\mathrm{hyp}}$ with $\clsA$ and specified $\slope(B_Y):=\slope(\norm{\cdot}_Y,B_Y)$.
8. **`P9.S9.R01` (minor -> fixed)**: Replaced $\clsA_{\mathrm{hyp}}$ with $\clsA$ and clarified per-$(\Fam,\CH)$ quantifier scope of $C_D\in\R$ and $C_F,C_U\ge 0$ in `(ii)` (`low_of_cover_hypotheses`).
9. **`P9.S9.R10a.L1` (minor -> fixed)**: Added evenness $\mathsf{n}\in 2\N$ (`Dom`); clarified central-component exponent $0$ on $w$ and $e_0$; harmonised $\mathrm{BD}$ notation.
10. **`P9.S9.R10a.L2` (blocker -> fixed)**: Replaced $1\le j$ with $j\in\N$; added no-base-locus hypothesis (noting it is carried solely to match `weil_height_archimedean_contribution`'s signature); quantified $s\in\R$; replaced `"model-valuation integrality"` with model-valuation smallness $\tau\,\mathrm{depth}_v(\lambda)\le v(\phi)$ (`smallL`); replaced $\sigma$ with all good complex embeddings $\sigma'\colon F_Y\hookrightarrow\C$ in the Bergman bound; explained $\sigma_0:=\mathrm{goodOf}(\sigma)$ in `(ii)` proof.
11. **`P9.S9.R10a.L3` (blocker -> fixed)**: Replaced first `\Lean` root `fin_small_gen` with `ChowFormHeightComparison₂.height_lower_bound_of_regulator`, `ChowFormHeightComparison₂.regulator_lower_bound`, and `PositivityTheory.Xj7N.weil_height_comparison_of_degree_bound` (listing `regulator_bound_all`, `norm_le_of_emb`, `bound_of_emb`, `fin_small_gen` afterward); quantified $s\in\R$ and cited $\mathrm{smallL}_Z(\lambda;8i,s)$; replaced false horizontal-point claim in `(i)` proof with `mem_of_forall_valuationSubring` + `exists_refine` (`reg_of_val`); explained why $v(w_{\beta_0})=\mathrm{depth}_v(\lambda)$; reconstructed `(ii)` (`norm_le_of_emb`, `bound_of_emb`) down to generic complex-point density (`exists_seq_emb`, `ratPrimeDense`); removed C.1 letter clashes (`a,m,k,n` -> `h_O,\mu,\gamma,\ell`) in `(ii)` proof.
12. **`P9.S9.R10a.L4` (minor -> fixed)**: Added `\cref{res:P9.S9.R10a.L1}` (`NV`) to statement & proof, replaced $1\le j$ with $j\in\N$, named $\mathrm{smallL}_Z(\lambda;8i,s)$.
13. **`P9.S9.R10a.L5` (correct -> unchanged)**: Confirmed exact against `chow_form_height_comparison` and `volume_le_self_intersection`.
14. **`P9.S9.R10a` (major -> fixed)**: Restored missing `SelfIntersectionBound` hypotheses (`V`, $\Omega/K$, `HasGram`, conjugation-invariance, `W.FG`, $KW=V$, `GenRatios`) in `(i)` and `SmallSectionsInject` hypotheses (`T`, $(e,o)$-goodness, explicit model triple $(S_\lambda(Z)_{\mathrm{int}},\mathrm{Nm}_Z,\mathrm{ev}_Z)$, $\mathrm{smallL}_Z(\lambda;8i,s)$, $j\in\N$) in `(ii)`.
15. **Ledger (`rem:P9.S9.R10a.ledger`)**: Updated item `(2)` to remove reconstructed `norm_le_of_emb` and retain only `fin_small_gen`, `exists_cdvr_point_gen`, `exists_frMap`, `exists_seq_emb`, and `ratPrimeDense`.

### Additional `DELEGATED TO THE FORMALIZATION` Entries Accounted After Repair (All 35 `\LeanRef` Pointers; 35 Distinct Declarations)
(Items 28--32 below were already cited in `P9_S9_c.tex` and omitted from the numbered list 1--27 above; items 33--35 were added during repair.)
28. `GlobalTheory.T.covering_domain_lattice_regularity` (`R09b.L1`; **STATEMENT-READ**, `CoveringDomainLatticeRegularity.lean:91-92`, 2 lines): direct translation of \cref{res:P9.S8.R08} to `GoodOn` / `GoodAt` at antitone quotient weight $u_1$ with boundary gap $\ge 1$.
29. `GlobalTheory.T.birOn_wtOf_of_consecutive_gap_bound` (`R09b.L1`; **STATEMENT-READ**, `WeightPrincipalisationBound.lean:33-34`, 2 lines): direct translation of \cref{res:P9.S8.R11} to `BirOn` from consecutive row gaps $\ge (d_{\mathrm{Fl}}+3)^2+2r$.
30. `GlobalTheory.T.proportionality_principle_compactification` (`R09b.L1`; **STATEMENT-READ**, `ProportionalityPrincipleCompactification.lean:40-41`, 2 lines): direct translation of \cref{res:P9.S8.R09} to `Proport` and positive proportionality constant.
31. `GlobalTheory.ImageHeightUnique.formHeight_linSubst` (`R09b.L3`; **PROOF-READ**, `IsImageHeightUnique.lean:403-442`, 39 lines): routine Gauss-norm invariance for Chow forms under two-sided $\cO_K$-integral frame substitution (`M_w` and `w'` both generating $L$).
32. `GlobalTheory.FormHtLower.formHeight_ge` (`R09b.L3`; **PROOF-READ**, `MeasurePreservingRotBlock.lean:401-410`, 9 lines): standard frame-norm Mahler-measure lower bound for non-zero multihomogeneous polynomials of degree $\delta$ in $d_{\mathrm{im}}+1$ blocks.
33. `ChowFormHeightComparison₂.RegularPointExistence.mem_of_forall_valuationSubring` (`R10a.L3`~(i); **PROOF-READ**, `MemOfForallValuationSubring.lean:7-22`): standard characterisation of membership in an integrally closed domain via all valuation subrings of its fraction field.
34. `ChowFormHeightComparison₂.RegularPointExistence.exists_refine` (`R10a.L3`~(i); **PROOF-READ**, `MemOfForallValuationSubring.lean:23-100`): standard valuation-subring refinement producing $O'\le O$ over $\cO_K$ strictly $<1$ on a height-one prime $\mathfrak{l}$ containing $\{a\in\cO_K:\nu_O(a)<1\}$.
35. `ChowFormHeightComparison₂.GenericDenseBound.bound_of_emb` (`R10a.L3`~(ii); **PROOF-READ**, `ContinuousAeval.lean:132-153`): pigeonhole on finite embeddings $K\hookrightarrow\C$ and continuous limit passage along generic complex embeddings $\rho_\ell\to\xi$ (invoking `exists_seq_emb` in Ledger~(2)).

### Additional Referee Lean Sources Read (`PROOF-READ`)
- `BudgetAt.lean:1-56`, `ErrorBudgetCondition.lean:20`, `IsHomogeneousCompIdeal.lean:109-119`, `VolumeEstimateHypotheses.lean:9-11`, `DataParams₂.lean:37-38, 69-72`, `SemiposAtOfPositive.lean:41-45, 86-106`, `HeightLowerBoundOfRegulator.lean:13-19`, `RegulatorLowerBound.lean:11-19`, `WeightSectionsHeightEstimate.lean:17-62`, `MemOfForallValuationSubring.lean:7-100`, `FiniteTypeSections.lean:44-132`, `ContinuousAeval.lean:14-153`, `SmallSectionsInjectiveOfSelfIntersectionBound.lean:20-74`, `IsModelOf.lean:21-44`, `MeasurePreservingRotBlock.lean:401-410`.


---

## CLOSURE (closing editor, job P9_S9_c, 2026-11-30)

Ledger remarks before: 1 (`rem:P9.S9.R10a.ledger`, three items with sub-items). After: 0. The remark is deleted (every sub-item resolved; no other file refers to its label; a copy of the removed text is kept in `build/scratch_close_P9_S9_c/removed_ledger_remark.tex`). Build `P9_S9_c_close`: OK, 26 pages (was 16), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt; all 139 undefined references point to labels of other files present in the label index; all 153 Lean names of the file exist in the declaration index.

New results (all `\Origin{F}`, placed before the result that uses them): `res:P9.S9.R10a.L6`, `L7`, `L8` (before `L2`), `L9`, `L10` (before `L3`). No printed statement of an existing result was changed. Proofs rewritten: `L2`~(i), the second paragraph of `L3`~(i), one sentence of `L3`~(ii), and the whole proof of `L5`.

### Item (1) -- `L2`~(i): holomorphic cusp sections versus algebraic cusp forms
- (1a) dominant-weight vanishing, `GlobalTheory.NonDomVanish.eq_zero_of_lt` (**PROOF-READ**, 148 lines, dom 25; with `lowerTriangularTwoBlock_mul_weylTwoBlock_eq_transvection` **PROOF-READ**, `poly_eq_zero_of_toLaurent_eq` STATEMENT-READ, `eq_zero_of_field` STATEMENT-READ, `GlobalTheory.FlagTan.exists_chart` STATEMENT-READ). Kind (4): new lemma `L6` (the SL_2/two-block argument: $p_1(z)=z^{e(\rho_0,i_0)-e(\rho_0,i_0+1)}p_2(z^{-1})$ forces $p_1=0$).
- (1b) twist compatibility, `PositivityTheory.UnitarySelfGeneration.VuOnto.tw_of_dec` (**PROOF-READ**, 61 lines; uses `GlobalTheory.Reg.exists_even_sec_evR_ne_zero` STATEMENT-READ, the key section and `L1`). Kind (3): Step 1 of `L7` states the construction ($g_y=h^{M_\lambda+1}\mathrm{key}_Y^{M_\lambda+1}$, $\mathbf a=\mathrm{wt}(\lambda,0)+\mathbf a_0$) with a pointer.
- (1c) local holomorphic reading, extension and algebraisation, `VuOnto.exists_comb` (**PROOF-READ**, dom 93), `VuOnto.open_secZ` (**PROOF-READ**), `VuOnto.open_holoZ` (STATEMENT-READ; its engine `differentiableAt_readsZ` **PROOF-READ**), `VuOnto.holoOn_bdZ` (**PROOF-READ**), `VuOnto.tendsto_arc_readsZ` (**PROOF-READ**), `DifferentiableLines.differentiableAt_of_lines`, `GlobalTheory.T.exists_holomorphicFrameOrbit_lift_of_arc`, `...unipotent_order_two`, `...trivial_monodromy_orbit_converges_symmetric_domain`, `...boundary_arc_lift_not_converges_symmetric_domain`, `...isotropic_vector_short`, `...normFactor_inv_le_pow_holomorphicOrbit_periodBound`, `GlobalTheory.ShFam.BdArc.tendsto_cusp`, `GlobalTheory.T.toroidal_flag_smooth_projective`, `GlobalTheory.AnRead.bijective_valC`, `GlobalTheory.T.holomorphic_extension_section_reading` (all STATEMENT-READ), `GlobalTheory.T.complex_section_finite_combination` (STATEMENT-READ; its proof `CompanionTheory.VanDescent.vanish_descent` read in part). Kind (4): new lemma `L7`, six-step structured proof (twist; section on the open flag variety; extension by zero across the boundary via Riemann extension along lines, lifted punctured discs, unipotent monodromy, cusp $\xi$ and cusp decay; GAGA \cref{res:A.9.2}~(d); descent from $\C$ to $F_Y$; readings).
- (1d) Fourier--Jacobi vanishing for sections vanishing on the boundary, `ModelDimension.cusp_form_extension_vanishing` (**PROOF-READ**), `GlobalTheory.T.extVan_section_has_cusp_form_match` (wrapper, **PROOF-READ**), `GlobalTheory.HSApp.vanBd_le_space` (**PROOF-READ**), `GlobalTheory.HSApp.VanishingBound.fjZero` (**PROOF-READ**), `VanishingBound.isSec` (**PROOF-READ**), `GlobalTheory.CuspOnTor.evR_mem_maximalIdeal`, `GlobalTheory.CuspFrom.freqNonneg`, `CuspFrom.isModerate`, `FJZero.mem_SS_of_isModerate`, `T.fourierJacobi_constant_term_eq_zero_of_flow_line`, `T.exists_supportedRule_of_flagComponentSection`, `T.isSec_reading_decreasing_integer_exponents`, `OntoDef.pull_inc₀_mem_vanBd`, `ModelDimension.evR_eq_of_sec₀_eq` (STATEMENT-READ). Kind (4): new lemma `L8`, four-step proof (restriction to the part over $Z$; holomorphy, using `L6`; constant Fourier--Jacobi terms from the Laurent expansion along a degenerating arc; Koecher's principle and boundedness).
- (1e) degenerating CM/Laurent arcs, `GlobalTheory.CuspFrom.exists_arc_secZ'` (**PROOF-READ**, 77 lines) and `GlobalTheory.ArcCM.known_holds` (its field `n5` is the holomorphic degeneration arc). Kind (1): written elsewhere, \cref{res:P9.S8.R06a}~(a) (holomorphic degeneration arcs; hypotheses as used: projective normal model, formal arc with uniformisation witness, family uniformisation), cited in Step 3 of `L8`; the construction of the degeneration datum from the cusp (Mumford) is described in one sentence with the pointer `GlobalTheory.CuspFrom.exists_arc_secZ`.
- `L2`~(i) proof rewritten: dominance by `L6`, then `L7` and `L8`; pointer to `local_unit_map_surjective` (**PROOF-READ**) and `extVan_section_has_cusp_form_match`; existence of a toroidal flag model `DifferentiableLines.nonempty_toroidal_flag_bundle` (STATEMENT-READ, from \cref{res:A.9.8}).

### Item (2) -- `L3`: CDVR specialisation, base change, generic density
- (2a) CDVR specialisation, `ChowFormHeightComparison₂.RegularPointExistence.exists_cdvr_point_gen` (**PROOF-READ**, 208 lines; identical statement and proof to `SmallGenerators.cdvr_point`, which is the copy on the path of `SmallGenerators.fin_small_gen`), `exists_point_of_val_gen` (**PROOF-READ**), `GlobalTheory.exists_mem_height_map_le_one`, `GlobalTheory.exists_valuationSubring_of_height_le_one`, `GlobalTheory.CompanionTheory.SmallFin.exists_prime_eq` (STATEMENT-READ), and `SmallGenerators.fin_small_gen` (**PROOF-READ**, 170 lines). Kind (4): new lemma `L9` (prime $\{\nu<1\}$, a height-one curve through a maximal ideal avoiding $D(\pi\theta)$, quasi-finiteness, valuation ring of a number field, completion, localisation); the contradiction argument of `L3`~(i) rewritten to use `L9` with the Borel factor $C_{G'}$ made explicit.
- (2b) base change of framed test points, `GlobalTheory.Frames.FramedBaseChange.exists_frMap` (read in part), and integrality after a finite extension, `GlobalTheory.IntegralFrameCheck.intAll_ramified` (STATEMENT-READ) from `GlobalTheory.CompanionTheory.SmallFin.intAll_all` (**PROOF-READ**, 9 lines; its engine `GlobalTheory.AnyLevelFrame.intFrExt` read at top level: auxiliary good level, projective model over the base, valuative criterion, extension of the semi-abelian scheme and theta frame). Kind (3) for the base change (pointer); the integrality step was not in the Ledger but was glossed over in the old text; it is now stated with its idea and a pointer (cf. \cref{res:A.9.7}~(e)).
- (2c) generic density, `ChowFormHeightComparison₂.GenericDenseBound.exists_seq_emb` (**PROOF-READ**), `generic_dense` (**PROOF-READ**: Baire), `ratPrimeDense` (**PROOF-READ** at top level: composition of `NoetherProjection`, `FiniteSeparatingModel`, `RootsLiftToZeros`, `RootsNear`, `RootsBounded`, `PolyNonvanishDense`, statements read). Kind (4): new lemma `L10` (Zariski-open sets are dense in the classical topology, classical: Mumford, Red Book, Ch. I §10, proved in the formalization; Baire; embeddings); `L3`~(ii) now cites `L10`.

### Item (3) -- `L5`: self-intersection versus Chow-form height
- (3a) Fubini--Study frame matrices and isometry, `PositivityTheory.Xgn.t_xgz_height_r_vol_up_model_mat`, `UnitarySelfGeneration.UnitProductCombination.gen_all`, `...isometric_fs`, `FrameHeightScaling.isometric_pull_fs` (STATEMENT-READ). Kind (3): Steps 1 and 5 of the new proof, pointers.
- (3b) projective closure and birational morphism, `GlobalTheory.ZH.exists_isCl_isProjOver`, `GlobalTheory.ZH.RatModel.IsCl.exists_isHom`, `ModelDimension.ModelDim.trdeg_eq` (STATEMENT-READ), chain `PositivityTheory.UnitarySelfGeneration.volume_le_self_intersection` and `weil_height_inequality` (**PROOF-READ**). Kind (4): Steps 2, 3, 5 of the new proof (the old text had the morphism in the wrong direction, $Z_{\mathrm{proj}}\to X$; corrected to $\pi\colon X\to Z_{\mathrm{proj}}$, as in `volume_le_self_intersection`, which applies the projection formula to $\pi$ from $X=M.Z$ to $Z_{\mathrm{proj}}$).
- (3c) arithmetic Bezout / Mahler-measure comparison, `ChowFormHeightComparison₂.CF.chowFormHeight_of_arch` (**PROOF-READ** at top level, 5 lines; dom 56; `chow_form_height_bound`, `chow_form_height_comparison` **PROOF-READ**), statement `PositivityTheory.UnitarySelfGeneration.ChowFormHeight` read. Kind (2): the classical identity (self-intersection of the Fubini--Study bundle on a projective arithmetic variety equals $[K:\Q]$ times Philippon's unit-sphere Chow-form height) cited as Bost--Gillet--Soulé (JAMS 7, 1994, §4) and Philippon (J. Math. Pures Appl. 74, 1995), with the sentence that the formalization proves it from \cref{res:A.9.5}~(a); Appendix A entry requested (closure report).

### DELEGATED TO THE FORMALIZATION (new pointers of this pass)
Pointers marked "step" point to the formalization of a step whose idea is written on the page (they are not the only justification); "routine" pointers are kind (c); "classical" pointers mark a classical theorem proved in the formalization.
1. `GlobalTheory.NonDomVanish.eq_zero_of_field` (STATEMENT-READ; routine: a rule vanishing at all framed points over fields is zero).
2. `GlobalTheory.FlagTan.exists_chart` (STATEMENT-READ; routine: existence of a universal chart through a framed point).
3. `GlobalTheory.NonDomVanish.lowerTriangularTwoBlock_mul_weylTwoBlock_eq_transvection` (PROOF-READ; routine $2\times2$ matrix identity).
4. `GlobalTheory.NonDomVanish.poly_eq_zero_of_toLaurent_eq` (STATEMENT-READ; routine comparison of exponents in a Laurent polynomial ring).
5. `GlobalTheory.Reg.exists_even_sec_evR_ne_zero` (STATEMENT-READ; routine: a section of purely central even weight not vanishing at a given point).
6. `PositivityTheory.UnitarySelfGeneration.VuOnto.tw_of_dec` (PROOF-READ; routine assembly of the twist written in Step 1 of L7).
7. `PositivityTheory.UnitarySelfGeneration.VuOnto.open_secZ` (PROOF-READ; step: descent of a Borel-equivariant function to the flag variety).
8. `PositivityTheory.UnitarySelfGeneration.VuOnto.open_holoZ` (STATEMENT-READ; step: holomorphy after twisting).
9. `PositivityTheory.UnitarySelfGeneration.VuOnto.holoOn_bdZ` (PROOF-READ; step: extension across the boundary, argument on the page).
10. `DifferentiableLines.differentiableAt_of_lines` (STATEMENT-READ; classical-type several-variable Riemann extension along lines, statement printed).
11. `PositivityTheory.UnitarySelfGeneration.VuOnto.tendsto_arc_readsZ` (PROOF-READ; step: decay along a disc meeting the boundary, argument on the page).
12. `GlobalTheory.T.exists_holomorphicFrameOrbit_lift_of_arc` (STATEMENT-READ; step: lifting a punctured disc to a frame orbit).
13. `GlobalTheory.T.exists_holomorphicFrameOrbit_unipotent_order_two` (STATEMENT-READ; step: quasi-unipotent monodromy).
14. `GlobalTheory.T.trivial_monodromy_orbit_converges_symmetric_domain` (STATEMENT-READ; step).
15. `GlobalTheory.T.boundary_arc_lift_not_converges_symmetric_domain` (STATEMENT-READ; step).
16. `GlobalTheory.T.holomorphicFrameOrbit_isotropic_vector_short` (STATEMENT-READ; step: transvection gives a cusp, linear growth towards it).
17. `GlobalTheory.T.normFactor_inv_le_pow_holomorphicOrbit_periodBound` (STATEMENT-READ; step: polynomial bound for the norm factor).
18. `GlobalTheory.ShFam.BdArc.tendsto_cusp` (STATEMENT-READ; step: cusp decay).
19. `GlobalTheory.T.toroidal_flag_smooth_projective` (STATEMENT-READ; routine: the flag bundle of a smooth projective model is smooth projective).
20. `GlobalTheory.AnRead.bijective_valC` (STATEMENT-READ; classical GAGA, \cref{res:A.9.2}~(d)).
21. `GlobalTheory.T.complex_section_finite_combination` (STATEMENT-READ, proof read in part; routine linear descent along $\sigma$).
22. `GlobalTheory.T.holomorphic_extension_section_reading` (STATEMENT-READ; routine bookkeeping of readings).
23. `PositivityTheory.UnitarySelfGeneration.VuOnto.exists_comb` (PROOF-READ; assembly of L7).
24. `GlobalTheory.CompanionTheory.Ar.OntoDef.pull_inc₀_mem_vanBd` (STATEMENT-READ; routine restriction of a boundary-vanishing section).
25. `GlobalTheory.T.exists_supportedRule_of_flagComponentSection` (STATEMENT-READ; routine extension by zero off an open and closed component).
26. `ModelDimension.evR_eq_of_sec₀_eq` (STATEMENT-READ, 20 lines; routine).
27. `GlobalTheory.T.isSec_reading_decreasing_integer_exponents` (STATEMENT-READ; step: holomorphy of readings of dominant-weight sections).
28. `GlobalTheory.HSApp.VanishingBound.isSec` (PROOF-READ; routine case split using L6).
29. `GlobalTheory.CuspFrom.exists_arc_secZ` (PROOF-READ via `exists_arc_secZ'`; step resting on \cref{res:P9.S8.R06a}~(a)).
30. `GlobalTheory.CuspOnTor.evR_mem_maximalIdeal` (STATEMENT-READ; step: boundary vanishing gives a value in the maximal ideal of $\C[[X]]$).
31. `GlobalTheory.CuspFrom.freqNonneg` (STATEMENT-READ; classical Koecher principle, proved in the formalization).
32. `GlobalTheory.T.fourierJacobi_constant_term_eq_zero_of_flow_line` (STATEMENT-READ; step: constant term from the flow-line expansion).
33. `GlobalTheory.CuspFrom.isModerate` (STATEMENT-READ; classical Koecher principle, moderate growth).
34. `GlobalTheory.FJZero.mem_SS_of_isModerate` (STATEMENT-READ; classical: moderate growth plus vanishing constant terms gives boundedness).
35. `GlobalTheory.HSApp.vanBd_le_space` (PROOF-READ; assembly of L8).
36. `DifferentiableLines.nonempty_toroidal_flag_bundle` (STATEMENT-READ; existence from \cref{res:A.9.8}).
37. `PositivityTheory.Xj7N.local_unit_map_surjective` (PROOF-READ; assembly of L2 (i)).
38. `GlobalTheory.T.extVan_section_has_cusp_form_match` (PROOF-READ wrapper; assembly).
39. `ChowFormHeightComparison₂.RegularPointExistence.exists_point_of_val_gen` (PROOF-READ; step 1 of L9, argument on the page).
40. `GlobalTheory.exists_mem_height_map_le_one` (STATEMENT-READ; standard dimension theory in Noetherian rings).
41. `GlobalTheory.exists_valuationSubring_of_height_le_one` (STATEMENT-READ; standard: quasi-finiteness at a height-one maximal ideal and Chevalley extension of valuations).
42. `GlobalTheory.CompanionTheory.SmallFin.exists_prime_eq` (STATEMENT-READ; routine: valuation rings of a number field over $\cO_K$ with a non-unit are localisations at primes).
43. `ChowFormHeightComparison₂.RegularPointExistence.exists_cdvr_point_gen` (PROOF-READ; assembly of L9).
44. `ChowFormHeightComparison₂.GenericDenseBound.ratPrimeDense` (PROOF-READ top level; classical density of Zariski-open sets, proved in the formalization).
45. `ChowFormHeightComparison₂.GenericDenseBound.generic_dense` (PROOF-READ; Baire argument written on the page).
46. `ChowFormHeightComparison₂.GenericDenseBound.exists_seq_emb` (PROOF-READ; assembly of L10).
47. `GlobalTheory.Frames.FramedBaseChange.exists_frMap` (read in part; routine base change of a framed point).
48. `GlobalTheory.IntegralFrameCheck.intAll_ramified` (STATEMENT-READ; step: integral framed point after a finite extension, idea stated).
49. `GlobalTheory.CompanionTheory.SmallFin.intAll_all` (PROOF-READ; the integrality property, from `AnyLevelFrame.intFrExt`).
50. `ChowFormHeightComparison₂.SmallGenerators.fin_small_gen` (PROOF-READ; the contradiction argument written in L3 (i)).
51. `PositivityTheory.UnitarySelfGeneration.UnitProductCombination.gen_all` (STATEMENT-READ; routine: generation and ratios of the model sections).
52. `PositivityTheory.Xgn.t_xgz_height_r_vol_up_model_mat` (STATEMENT-READ; routine linear algebra for the Fubini--Study matrices).
53. `PositivityTheory.UnitarySelfGeneration.UnitProductCombination.isometric_fs` (STATEMENT-READ; routine identification of the metric).
54. `GlobalTheory.ZH.exists_isCl_isProjOver` (STATEMENT-READ; standard projective closure of a point).
55. `ModelDimension.ModelDim.trdeg_eq` (STATEMENT-READ; positive image degree in dimension $d$ forces transcendence degree $d$).
56. `GlobalTheory.ZH.RatModel.IsCl.exists_isHom` (STATEMENT-READ; routine morphism to the projective closure).
57. `ChowFormHeightComparison₂.CF.chowFormHeight_of_arch` (PROOF-READ top level; classical Bost--Gillet--Soulé/Philippon identity, proved in the formalization).
58. `PositivityTheory.UnitarySelfGeneration.FrameHeightScaling.isometric_pull_fs` (STATEMENT-READ; routine isometry of pulled-back Fubini--Study metrics).
59. `PositivityTheory.UnitarySelfGeneration.volume_le_self_intersection` (PROOF-READ; chain of L5).
60. `PositivityTheory.UnitarySelfGeneration.weil_height_inequality` (PROOF-READ; chain of L5).

### Editors' items
- "Added helper lemmas (Split REQUIRED in blueprint; editors to number)": dismissed for the printed text; LaTeX numbers the lemmas automatically and the labels `res:P9.S9.R10a.L6`--`L10` continue the unit's numbering.

## EDITORIAL, 2 DEC 2026

Job ED9_b (editorial pass: new Appendix A entries; requests from other files: none for this file).

Cited:
- `res:A.9.15` (b) (Euclidean density of Zariski-open sets, in the Q-prime form) in Step 1 of the proof of `res:P9.S9.R10a.L10` (replaces the reference to Mumford's Red Book); the statement there is exactly the entry's first sentence of (b).
- `res:A.9.25` (Fubini--Study heights and Chow forms), last assertion, in Step 4 of the proof of `res:P9.S9.R10a.L5` (replaces the full Bost--Gillet--Soule and Philippon references; the names are kept). Applied to the point (theta_mu)_mu = (sum_nu g_{nu mu} ev(e_nu))_mu, with B_sigma = e^s M_sigma and e^s A_sigma in place of A_sigma: the condition of the entry is the identity of Step 1 multiplied by e^{2s}, the conjugation condition M_{bar sigma} = conj(M_sigma) U_sigma is that of the entry, Z_proj is integral, flat, projective of relative dimension d_im by Step 2, and F is a Chow form of the point (ev(e_nu))_nu. The norm convention |A_sigma v|_2^2 = sum_r |sum_nu (A_sigma)_{nu r} v_nu|^2 is the one the entry spells out (checked by the Appendix writer against `GlobalTheory.Adelic.archSize`).

No numbered statement changed. Build: `build_section.py ... --name P9_S9_c_ed2`: 0 undefined control sequences, 0 multiply defined labels.
