# P9_S8_f evidence (chunk P9_S8_f, units P9.S8.R13 and P9.S8.R16)

Output: `E:/Riemann Hypothesis/paper/tex/sections/P9_S8_f.tex` (body only; chunk 6 of 8 of Part IX, section 8, no `\section` header).
Build: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P9_S8_f.tex" --name P9_S8_f` -> OK, `pages=22` (planned ~22.0; ceiling ~35), `0` undefined control sequences, `0` multiply defined labels, `0` overfull boxes `> 10pt`. All external `\cref` targets (`P3.S4.R02`, `P9.S2.R18`, `P9.S7.R15`, `P9.S8.R01`, `R06a`--`R06c`, `R08`, `R09`, `R11`, and Appendix A entries `A.4.3`, `A.8.8`, `A.9.1`--`A.9.3`, `A.9.6`--`A.9.8`, `A.9.10`, `A.9.12`) were verified against `blueprint/results_part3.jsonl`, `blueprint/results_part9.jsonl`, and `blueprint/results_part15.jsonl` (`0` missing targets, `0` forward references inside `P9_S8_f.tex`).

Evidence key: **PROOF-READ** = Lean proof body read directly (either in full or over the indicated line ranges); **STATEMENT-READ** = Lean signature and definitions read, proof body not read or only partly read; **INFERRED** = inferred without reading.

## Added results (not in `results_part9.jsonl`; editors to number)
- `res:P9.S8.R13.L1` Nefness of dominant weight line bundles on toroidal flag models (`weight_line_bundle_isNef`, `hodgeBundle_tailWeight_nef`, `hodgeBundle_headWeight_nef`, `hodgeBundle_unitWeight_nef`, `exists_lieFrame`, `exists_sub_isVB_lbIso_det`; split from `P9.S8.R13`). Placed before `R13`.
- `res:P9.S8.R13.L2` Intersection-theoretic lower and upper bounds for cusp-form ranks (`nef_share_lower_bound`, `choose_mul_compDeg_le`, `hodge_bundle_nef_and_big`, `jet_bundle_rank_le`, `finrank_cusp_le`, `globalSections_dim_le_of_intersection_bound`; split from `P9.S8.R13`). Placed before `R13`.
- `res:P9.S8.R13.L3` Binomial jet-count inequalities and flat-twist rank invariance (`share_bound_of_jet_count`, `choose_rank_ratio_le`, `exists_jet_order`, `flat_twist_rank_eq`, `twisted_flat_bundle_ranks`; split from `P9.S8.R13`). Placed before `R13`.
- `res:P9.S8.R16.L1` Column-polynomial local depth and global harmonic approximation (`exists_integral_germ_on_copies_same_value`, `exists_integral_germ_on_columns_same_value`, `exists_nabX_eq`, `exists_germ_close`, `nuLocOf_eq_nuP`, `exists_polyBetween`; split from `P9.S8.R16`). Placed before `R16`.
- `res:P9.S8.R16.L2` Prime-by-prime depth oscillation and base-locus bounds away from level primes (`formalGroupTypes`, `detDepth_lower`, `facBetween_fine`, `oscLe_eSmall_of_inert`, `oscLe_eOf`, `refExp_le_of_oscLe`, `iInf_thRule_le_nuLocOf`, `thRule_lower`; split from `P9.S8.R16`). Placed before `R16`.
- `res:P9.S8.R16.L3` Reference-weight prime sum on deep covers (`refinedSum_weight_of_size_alt`, `primeSum_eOf`, `sumAt_of_sizes`, `refCore_of_size_sumPt`, `refExp_vp_cover_le`, `refExp_vp_le_of_laws`, `refinedSum_weight_of_refinedTheta_alt`; split from `P9.S8.R16`). Placed before `R16`.
- `res:P9.S8.R16.L4` Archimedean Bergman-kernel lower bound and construction of the carrying section (`cover_height_section_bound_alt`, `theta_function_le_bergman_kernel_alt`, `bergman_kernel_bound_thin_part_alt`, `exp_neg_B_le_bergOn_of_mem_framesOn`, `PeakThick.peak`, `exists_twist`, `exists_section`; split from `P9.S8.R16`). Placed before `R16`.

## P9.S8.R13 (Ranks of cusp spaces on covers (Share, Rk); Origin F, Ready B, Split REQUIRED)
- **PROOF-READ**:
  - `GlobalTheory.NefWt.weight_line_bundle_isNef` (`BaseWeightLineBundleIsNef.lean`, 21--61)
  - `GlobalTheory.NefStep.isNef_hodgeBundle_tailWeight` (`IsNefHodgeBundleTailWeight.lean`, 15--20), `GlobalTheory.T.hodgeBundle_tailWeight_nef` (32--33)
  - `GlobalTheory.NefHodge.isNef_hodgeBundle_headWeight` (`IsNefHodgeBundleHeadWeight.lean`, 24--27), `GlobalTheory.T.hodgeBundle_headWeight_nef` (39--40)
  - `GlobalTheory.NefUnit.isNef_hodgeBundle_unitWeight` (`IsNefHodgeBundleUnitWeight.lean`, 26--31), `GlobalTheory.T.hodgeBundle_unitWeight_nef` (43--44)
  - `GlobalTheory.ChartLieFrame.exists_lieFrame` (`ExistsLieBundleFramesChartsChangeBasis.lean`, 153--158), `GlobalTheory.T.exists_lieBundle_frames_charts_change_basis` (9--11)
  - `GlobalTheory.SubGlue.exists_sub_isVB_lbIso_det` (`ExistsLocallyFreeSubsheafDetIso.lean`, 118--143), `GlobalTheory.T.exists_locallyFree_subsheaf_det_iso` (9--11)
  - `GlobalTheory.NefHodge.curveTest_stepEx`, `GlobalTheory.NefHodge.isNef_stepEx` (`HeadWeightLineNef.lean`, 191--221), `GlobalTheory.NefStep.isNef_pull_LL_stepEx` (`IsNefPullLLStepEx.lean`, 208--212)
  - `GlobalTheory.NefUnit.isGenerated_unitWt` (`TorusFlagUnitWeightBundlesNef.lean`, 248--264)
  - `GlobalTheory.NefWt.decomp` (`EqLastAddGaps.lean`, 58--90)
  - `GlobalTheory.CovTop.ShareRowsNef.share_alt_alt` (`ShareStatementOfKnownTheorems.lean`, 30--66)
  - `GlobalTheory.CovTop.ShareRowsNef.nef_share_lower_bound`, `GlobalTheory.CovTop.ShareRowsNef.nef_share_upper_bound` (`HodgeBundleWeights/ShareStatementOfKnownTheorems.lean`, 32--91)
  - `GlobalTheory.HSCore.CompShare.choose_mul_compDeg_le`, `GlobalTheory.HSCore.CompShare.share_of_data` (`ChooseMulComponentDegreeLeDimension.lean`, 23--36)
  - `GlobalTheory.HSCore.share_le` (`ArithHilbertSamuelRankDegreeShareLe.lean`, 21--24), `GlobalTheory.T.arithHilbertSamuel_rankDegree_share_le` (12--14)
  - `GlobalTheory.HSApp.exists_weight_sections_nonvanishing` (`ExistsWeightHodgeBundleGenerated.lean`, 22--53)
  - `GlobalTheory.HSApp.hodge_bundle_nef_and_big` (`HodgeBundleIsNefIsBigOfWeight.lean`, 18--101)
  - `GlobalTheory.HSApp.ratGen_of_birOn` (`CuspFormRatiosGenerateAtFlagSpaceGenericPoint.lean`, 57--131)
  - `GlobalTheory.HSApp.birational_of_ratGen` (`HilbertSamuelMapBirationalOfCuspFormsGenerate.lean`, 53--138)
  - `GlobalTheory.JetRank.jet_bundle_rank_le` (`JetRankComplexLe.lean`, 55--102), `GlobalTheory.T.jet_rank_complex_le` (119--120)
  - `GlobalTheory.JetRank.finrank_cusp_le`, `GlobalTheory.JetRank.globalSections_dim_le_of_intersection_bound`, `GlobalTheory.JetRank.exists_step`, `GlobalTheory.JetRank.topSelf_moving`, `GlobalTheory.JetRank.interNum_cons_le` (`RankComponentWeightInvariance.lean`, 144--283, 411--438, 490--532)
  - `GlobalTheory.NefCuspGrowth.topSelf_le_growthOn` (`TopSelfIntersectionNefLeCuspFormGrowth.lean`, 112--139), `GlobalTheory.T.topSelfIntersection_nef_le_cuspFormGrowth` (17--19)
  - `GlobalTheory.share_bound_of_jet_count`, `GlobalTheory.choose_mul_one_sub_le_choose` (`ChooseMulOneSubLeChoose.lean`, 8--101)
  - `GlobalTheory.choose_rank_ratio_le`, `GlobalTheory.exp_le_one_add_of_le_tenth`, `GlobalTheory.choose_add_le_pow_mul_choose_add` (`ChooseAddLePowMulChooseAdd.lean`, 17--119)
  - `GlobalTheory.CovTop.HodgeSteps.exists_jet_order`, `GlobalTheory.CovTop.HodgeSteps.rk_le_alt_alt` (`RankGrowthBoundSmallScale.lean`, 27--143), `GlobalTheory.T.rank_growth_bound_small_scale_alt_alt` (158--159)
  - `GlobalTheory.CovTop.covering_rank_of_descent_steps_alt` (`CoveringRankOfDescentSteps.lean`, 20--30)
  - `GlobalTheory.TwistRank.flat_twist_rank_eq` (`TwistedFlatBundleRanks.lean`, 27--78), `GlobalTheory.T.twisted_flat_bundle_ranks` (94--95)
  - `GlobalTheory.HSApp.birOn_u₁_u₂_alt_alt` (`HermitianPairingBilinearOnPair.lean`, 24--45), `GlobalTheory.T.birOn_weightPair_both_components_alt` (60--61)
  - `GlobalTheory.HSApp.wtBig_run_alt` (`WtBigRun.lean`, 13--67)
- **STATEMENT-READ**:
  - `GlobalTheory.CovTop.ShareAt`, `GlobalTheory.CovTop.RkAt`, `GlobalTheory.CovTop.uW`, `GlobalTheory.CovTop.uM`, `GlobalTheory.CovTop.Gs`, `GlobalTheory.CovTop.Gk`, `GlobalTheory.CovTop.zed`, `GlobalTheory.CovTop.binT`, `GlobalTheory.CovTop.lenT`, `GlobalTheory.CovTop.kap`, `GlobalTheory.CovTop.Quo`, `GlobalTheory.CovTop.SizeAt` (`CovolXOfCovol.lean`, 22--145)
  - `GlobalTheory.CovTop.Deep`, `GlobalTheory.CovTop.Deep.Good`, `GlobalTheory.CovTop.Deep.dg`, `GlobalTheory.CovTop.Deep.rkC`, `GlobalTheory.CovTop.Deep.rk`, `GlobalTheory.CovTop.cZero` (`NormNegCmConstantEqAtAllEmbeddings.lean`, 86--296)
  - `GlobalTheory.CovTop.HypothesesX`, `GlobalTheory.CovTop.PublishedHodgeBundleTheorems`, `GlobalTheory.CovTop.DeepGoodness`, `GlobalTheory.CovTop.SizeCondition`, `GlobalTheory.CovTop.FlatDegreeCondition`, `GlobalTheory.CovTop.CoverDegree`, `GlobalTheory.CovTop.ShareCondition`, `GlobalTheory.CovTop.CoverRank`
  - `GlobalTheory.CompHt.dimFlag`, `GlobalTheory.CompHt.compDeg`, `GlobalTheory.CompHt.topDeg`, `GlobalTheory.CompHt.rhoB`, `GlobalTheory.CompHt.uPrime`, `GlobalTheory.CompHS.WtPar`, `GlobalTheory.CompHS.WtPar.u₁`, `GlobalTheory.CompHS.WtPar.u₂`, `GlobalTheory.CompHS.WtPar.wt`, `GlobalTheory.CompHS.dimFlag_eq`, `GlobalTheory.MeanTop.Wts.IsDiv`
  - `GlobalTheory.NefStep.L₀_tailWt`, `GlobalTheory.NefStep.L₀_headWt` (`ExOfHeadWt.lean`, 68--75), `GlobalTheory.HSApp.gaps_u₁_u₂_of_wtBig` (`BirationalOnWeightParameters.lean`, 45--68), `GlobalTheory.T.covering_domain_lattice_regularity`, `GlobalTheory.T.componentImageDegree_between_of_proportionality`, `GlobalTheory.T.exists_twisted_section_with_deep_root` (`ExistsTwistedSectionWithDeepRoot.lean`, 37--38)
- **Route**: Split into three lemmas: `R13.L1` (chart Lie-bundle frames and subsheaf determinants via `exists_lieFrame` and `exists_sub_isVB_lbIso_det`; nefness of dominant weight line bundles via head-weight curve tests + \cref{res:A.9.12}, conjugation symmetry for tail weights, global generation for unit weights, and telescoping sum decomposition `decomp`), `R13.L2` (lower bound via nef/big bundle $L_0(u_2+d_{\mathrm{Fl}}u_1)$, birationality transfer, and arithmetic Hilbert--Samuel \cref{res:P9.S2.R18}; upper bound via Nadel/principalisation moving system \cref{res:A.9.5}, proportionality \cref{res:P9.S8.R09}, and hyperplane-cut double induction `exists_step` -> `globalSections_dim_le_of_intersection_bound`), and `R13.L3` (binomial share inequalities via `choose_mul_one_sub_le_choose` and `choose_rank_ratio_le`, plus flat-twist invariance via \cref{res:P9.S7.R15} and `flat_twist_rank_eq`), followed by `R13` proving both (\textsc{Share}) (`share_alt_alt`) and (\textsc{Rk}) for $s \in \{1, 2\}$ (`rk_le_alt_alt` -> `covering_rank_of_descent_steps_alt`).
- **Disagreements**: Minor notation expansion compared with the blueprint sketch: Lean's `share_alt_alt` uses $u_M = u_{\mathrm{wt}}(\kappa_{j+1}) - c_0\eta$ and quotient weight $u_1$ with $z(u_1) = 7(d_{\mathrm{Fl}}^2/T + d_{\mathrm{Fl}}\rho_B(u_1))$; Lean's `rank_growth_bound_small_scale_alt_alt` proves the sharper factor $1 + \min(\frac12, b/(P_*\Pi(\kappa_{j+1})))$ for both $s=1$ and $s=2$, and `covering_rank_of_descent_steps_alt` specialises $s=1$ to $1 + b/(P_*\Pi(\kappa_{j+1}))$ (`RkAt`). Both forms are printed in `R13`. Also `GlobalTheory.T.hodgeBundle_tailWeight_nef` (and its sub-cones `exists_lieBundle_frames_charts_change_basis`, `exists_locallyFree_subsheaf_det_iso`) from the TRACING QUEUE were read in full and reconstructed in `R13.L1`.
- **STATEMENT PASS**: Checked `GlobalTheory.CovTop.ShareAt`, `GlobalTheory.CovTop.RkAt`, `share_alt_alt`, and `covering_rank_of_descent_steps_alt`: unfolded `ShareCondition`, `CoverRank`, `CoversCondition`, `LiftsCondition`, `Quo`/`IsQuot`/`IsDiv`, `binT`, `zed`, `lenT`, `kap`, `uM`, `Gs`, and ambient `SizeCondition`/`FlatDegreeCondition`/`CoverDegree`/`DeepGoodness`/`HypothesesX`/`PublishedHodgeBundleTheorems` into standard mathematics. Zero Lean identifiers appear in the printed statement or prose. PASS.
- **Results used not in blueprint `deps`**: `P9.S2.R18` (arithmetic Hilbert--Samuel lower bound used inside `choose_mul_compDeg_le` / `arithHilbertSamuel_rankDegree_share_le`), `P9.S7.R15` (Chowla--Selberg flat lines used in `twisted_flat_bundle_ranks`), `A.9.5`, `A.9.6`, `A.9.10` (toroidal/Kodaira/Nadel/nefness inputs used in `hodge_bundle_nef_and_big`, `jet_bundle_rank_le`, `isGenerated_unitWt`, `weight_line_bundle_isNef`).
- **Delegated**: pointers 1--15 below.

## P9.S8.R16 (A carrying section of small cost; Origin F, Ready B, Split REQUIRED)
- **PROOF-READ**:
  - `GlobalTheory.CovMult.multC_of_refW_alt` (`MultCOfRefW.lean`, 21--29)
  - `GlobalTheory.CovMult.mult_of`, `GlobalTheory.CovMult.exists_spread`, `GlobalTheory.CovMult.exists_bound` (`CarryingSectionIntegralFrame.lean`, 53--96, 145--194)
  - `GlobalTheory.RefSum.refinedSum_weight_of_size_alt` (`RefinedSumWeightOfSizeLe.lean`, 16--17), `GlobalTheory.T.refW_of_prints_deepGood_size_flatDeg` (23--24)
  - `GlobalTheory.RefSum.ToWeight.refinedSum_weight_of_refinedTheta_alt` (`RefinedSumWeightOfRefinedTheta.lean`, 18--41)
  - `GlobalTheory.RefSum.refTheta_of_refCore_alt` (`RefThetaOfRefCore.lean`, 15--23)
  - `GlobalTheory.RefSum.refCore_of_size_sumPt` (`RefCoreOfSumPt.lean`, 15--37)
  - `GlobalTheory.RefSum.sumPt_of_sizes_alt` (`SumPtOfSizes.lean`, 20--24)
  - `GlobalTheory.RefSum.sumAt_of_sizes` (`SumPointOfWeightNumerical.lean`, 55--98)
  - `GlobalTheory.RefSum.DivWt.wtAt_of_wtNum` (`WeightPointOfSize.lean`, 78--171), `GlobalTheory.RefSum.NumSizes.numAt` (`NumericalPointOfSize.lean`, 133--198)
  - `GlobalTheory.SumBound.primeSum_eOf` (`WeightedPrimeLogSumOscillationBoundLe.lean`, 145--268)
  - `GlobalTheory.RefSum.refExp_vp_cover_le` (`MemSecOfMemCuspWWtZ.lean`, 30--65)
  - `GlobalTheory.RefSum.WFree.refExp_vp_le_of_laws` (`ReferenceExponentPrimeBound.lean`, 74--108), `refExp_padicVal_le_shift_of_weightFree` (`RefExpPadicValLeShiftOfWeightFree.lean`, 10--22)
  - `GlobalTheory.RefLevel.refExp_level_le_one` (`SupLatticeReferenceExponentThetaWeightLevelLeOne.lean`, 163--172)
  - `GlobalTheory.RefSum.oscLe_eOf` (`DepthOscillationLeBoundEveryPrime.lean`, 17--62), `GlobalTheory.RefSum.oscLe_eSmall_of_inert` (`DepthOscillationLeAtSmallOddInertPrime.lean`, 180--195), `GlobalTheory.RefSum.oscLe_two` (`DepthOscillationLeAtTwoCmField.lean`, 27--97), `GlobalTheory.OscSplit.oscLe_split` (`DepthOscillationLeOddSplitUnramifiedPrime.lean`, 57--97), `GlobalTheory.RefSum.InertOsc.oscLe_inert_large` (`DepthOscillationLargeInertPrime.lean`, 62--118), `GlobalTheory.RefSum.oscLe_zero_above_and_degree` (`DepthOscillationZeroAboveAndDegreeBound.lean`, 78--100)
  - `GlobalTheory.RefSum.facBetween_fine` (`FactorDepthBoundedOddInertPrimeCmType.lean`, 28--84), `GlobalTheory.DepthLow.detDepth_lower` (`DetDepthLowerBoundSaturatedEvenType.lean`, 199--284)
  - `GlobalTheory.PrimePart.formalGroupTypes` (`FormalGroupRootsOfUnityTypedLieRanks.lean`, 221--223), `GlobalTheory.T.formalGroup_rootsOfUnity_typed_lieRanks` (5--7)
  - `GlobalTheory.RefAway.refExp_le_of_oscLe` (`BaseLocusExponentLeOscillationNonTypePrime.lean`, 125--236)
  - `GlobalTheory.RefSum.iInf_thRule_le_nuLocOf` (`IInfThRuleLeNuLocOf.lean`, 25--94), `GlobalTheory.RefSum.LowP.thRule_lower` (`ThRuleLower.lean`, 26--81), `GlobalTheory.RefSum.TermLoc.harmonic_value_ge_local_depth` (`HarmonicValueGeLocalDepthPrimeToP.lean`, 24--63)
  - `GlobalTheory.RefSum.GlobalPoly.exists_polyBetween` (`ExistsHarmonicPolynomialLocalDepthBetween.lean`, 62--93)
  - `GlobalTheory.ColDepth.nuLocOf_eq_nuP` (`ColumnPolynomialLocalDepthEqPlaceDepth.lean`, 60--77)
  - `GlobalTheory.ColumnGerm.exists_nabX_eq`, `GlobalTheory.ColumnGerm.exists_germ_on_copies` (`ExistsIntegralGermOnCopiesSameValue.lean`, 47--116), `GlobalTheory.T.exists_integral_germ_on_copies_same_value` (12--14)
  - `GlobalTheory.ColApprox.exists_germ_close` (`SubstTwoPointsPowerSeriesZeroOfVanishFirstAxis.lean`, 331--429), `GlobalTheory.ColApprox.exists_germ_cols` (`ExistsIntegralGermOnColumnsSameValue.lean`, 90--167), `GlobalTheory.T.exists_integral_germ_on_columns_same_value` (12--14)
  - `GlobalTheory.CovHt.KeySection.cover_height_section_bound_alt`, `GlobalTheory.CovHt.KeySection.theta_function_le_bergman_kernel_alt` (`ExistsSectionBoundedByBergmanKernel.lean`, 24--116)
  - `GlobalTheory.ThinBerg.bergman_kernel_bound_thin_part_alt` (`BergmanKernelThinPartEstimate.lean`, 18--52), `GlobalTheory.T.thin_divisor_pivot_bound_alt` (`CardMulSuccLeTwoMulNcolCopy.lean`, 149--175)
  - `GlobalTheory.ThickBerg.exp_neg_B_le_bergOn_of_mem_framesOn` (`BergmanKernelThickPartEstimate.lean`, 16--81), `GlobalTheory.PeakThick.peak` (`ExistsCuspFormPeakAtInjectiveChartFrame.lean`, 27--122)
  - `GlobalTheory.CovHt.KeySection.exists_twist`, `GlobalTheory.CovHt.KeySection.exists_section`, `GlobalTheory.CovHt.KeySection.twist_cost_le` (`ExistsCarryingSectionOrders.lean`, 108--267, 319--341)
  - `GlobalTheory.ThetaSteep.tau_bound` (`ExistsNonzeroSectionWeightBound.lean`, 109--128), `GlobalTheory.BddCusp.mul_mem_cuspOn_of_bdd` (`MulMemCuspFormsOfBoundedSectionComponent.lean`, 14--18)
  - `GlobalTheory.CovTop.WtShape.wtN_z` (`WtNZ.lean`, 17--28)
- **STATEMENT-READ**:
  - `GlobalTheory.CovHt.Mult`, `GlobalTheory.CovHt.Carries`, `GlobalTheory.CovHt.FinBd`, `GlobalTheory.CovHt.InfBd`, `GlobalTheory.CovHt.NoBase`, `GlobalTheory.CovHt.cost`, `GlobalTheory.CovHt.depthOn` (`SemiposAtOfPositive.lean`, 26--71), `GlobalTheory.CovHt.MultAt` (`BudgetAt.lean`, 32--35)
  - `GlobalTheory.SlopeRec.HasPhi`, `GlobalTheory.SlopeRec.depthAt_vp`, `GlobalTheory.SlopeRec.refExp_vp` (`NonnegOfMemCStarSet.lean`, 244--275)
  - `GlobalTheory.AllWt.bergOn`, `GlobalTheory.AllWt.homN`, `GlobalTheory.AllWt.bergE`, `GlobalTheory.AllWt.cuspOn`, `GlobalTheory.AllWt.latOn` (`IsProbabilityMeasureMuPart.lean`, 570--754)
  - `GlobalTheory.RefSum.ReferenceWeight`, `GlobalTheory.RefSum.OscLe`, `GlobalTheory.RefSum.NuBetween`, `GlobalTheory.RefSum.FacBetween`, `GlobalTheory.RefSum.SumAt`, `GlobalTheory.RefSum.RefAt`, `GlobalTheory.RefSum.PrimeSum`, `GlobalTheory.RefSum.eOf`, `GlobalTheory.RefSum.eSmall`, `GlobalTheory.RefSum.Shape`, `GlobalTheory.RefSum.ExpBd`
  - `GlobalTheory.CovMult.budget_add`, `GlobalTheory.CovMult.depthOn_le` (`CarryingSectionIntegralFrame.lean`, 102--144, 195--197)
  - `GlobalTheory.ExpCoord.constantCoeff_dpolyN_eq_derivAt0`, `GlobalTheory.RefSum.OscInert.sum_bound_le`, `GlobalTheory.RefSum.InertOsc.big_bound`, `GlobalTheory.T.productDepth_sum_rounding_oscillation`, `GlobalTheory.T.exists_global_harmonic_congr_column_polynomial`, `GlobalTheory.T.localDepth_stable_under_prime_pow_perturbation`, `GlobalTheory.T.meanUpperBound_bigFactors_placeAboveTwo`, `GlobalTheory.T.factorDepth_upperBound_oddUnramifiedPrime`, `GlobalTheory.T.factorDepth_bounds_inert_prime`, `GlobalTheory.T.weightedPrimeLogSum_oscillationBound_le`, `GlobalTheory.T.supLatticeReferenceExponent_thetaWeight_level_le_one`, `GlobalTheory.T.eta_bound_length_unit_alt`, `GlobalTheory.T.cusp_form_bounded_on_frames_alt_alt`, `GlobalTheory.T.cuspForm_lower_bound_bergmanFunction_on_component`, `GlobalTheory.T.normSq_thetaConstant_spanning_classes_le_exp`, `GlobalTheory.T.isSec_reading_decreasing_integer_exponents`
- **Route**: Split into four helper lemmas (`R16.L1`: column-germ/copy-germ approximation `exists_nabX_eq`/`exists_germ_close` -> `nuLocOf_eq_nuP`, plus CRT + $p^N$-stability `exists_polyBetween`; `R16.L2`: Frobenius parity grading `formalGroupTypes`, small inert prime oscillation `oscLe_eSmall_of_inert` via `detDepth_lower`/`facBetween_fine`, five-case prime oscillation bound `oscLe_eOf`, and base-locus exponent comparison `refExp_le_of_oscLe` via `iInf_thRule_le_nuLocOf`/`thRule_lower`; `R16.L3`: prime-log weighted sum `primeSum_eOf`/`sumAt_of_sizes`, adjoining $\{g_0, g_1\}$ via `refExp_level_le_one`, pulling to $Y$ via `refExp_vp_cover_le`, and un-twisting to $u_1$ via `refExp_vp_le_of_laws` and \cref{res:P9.S7.R15}; `R16.L4`: thin/thick Bergman-kernel lower bounds `bergman_kernel_bound_thin_part_alt`/`exp_neg_B_le_bergOn_of_mem_framesOn` + `PeakThick.peak`, then constructing $\theta = (f_0^2)^{12} K S$ via `exists_twist`/`exists_section` with archimedean cost bounded by `twist_cost_le`), combined in `R16` via `exists_spread`, `exists_bound`, `mult_of`, and `multC_of_refW_alt`.
- **Disagreements**: None with the mathematical content of `results_part9.jsonl`. Notice the Lean `TRACING QUEUE` note remarked that Lean bundles notions introduced later (`P13.S1.R03`, `P11.S1.R01`, `P11.S1.R08`); by unfolding `Mult`, `MultAt`, `Carries`, `FinBd`, `InfBd`, `NoBase`, and `cost` directly from `SemiposAtOfPositive.lean` and `BudgetAt.lean`, every condition is stated purely in terms of cuspidal lattices, places/valuations of $F_Y$, Bergman kernels, and normalized norms from `P9.S8.R01`--`R08` and `P9.S8.R06a`--`R06c`, with zero forward references. Notice also that `GlobalTheory.T.formalGroup_rootsOfUnity_typed_lieRanks`, `GlobalTheory.T.exists_integral_germ_on_copies_same_value`, `GlobalTheory.T.depthOscillation_le_at_small_odd_inertPrime`, and `GlobalTheory.T.exists_integral_germ_on_columns_same_value` from the TRACING QUEUE were read in full and reconstructed in `R16.L1` and `R16.L2`. (And `GlobalTheory.RefSum` resolved in the index under `GlobalTheory.RefSum.refinedSum_weight_of_size_alt` / `ReferenceWeight`, while `Mult` is `GlobalTheory.CovHt.Mult`.)
- **STATEMENT PASS (Ready B / unfolded predicates)**: Unfolded `GlobalTheory.CovHt.MultAt`, `GlobalTheory.CovHt.Mult`, `GlobalTheory.CovHt.Carries`, `GlobalTheory.CovHt.FinBd`, `GlobalTheory.CovHt.InfBd`, `GlobalTheory.CovHt.NoBase`, `GlobalTheory.CovHt.cost`, `GlobalTheory.AllWt.homN`, `GlobalTheory.AllWt.bergOn`, `GlobalTheory.RefSum.ReferenceWeight`, `GlobalTheory.RefSum.RefAt`, and `GlobalTheory.SlopeRec.refExp_vp`. Zero Lean identifiers appear in the printed statements or running text. PASS.
- **Results used not in blueprint `deps`**: None beyond the `deps` already recorded in `results_part9.jsonl` (`P2.S1.R09`, `P3.S4.R11`, `P5.S1.R11`--`R20`, `P6.S4.R02a`, `P9.S7.R15`, `P9.S8.R01`, `P9.S8.R06a`, `P9.S8.R06c`, `P9.S8.R08`, `A.4.3`, `A.8.8`, `A.9.7`), plus `P9.S8.R06b` (canonical gauge vanishing used in `exists_germ_close`). Note that `P9.S8.R01`, `R06a`--`R06c`, `R08`, `P9.S7.R15`, `A.4.3`, `A.8.8`, `A.9.7` are explicitly cited in the LaTeX.
- **Delegated**: pointers 16--36 below.

## DELEGATED TO THE FORMALIZATION (39 `\LeanRef` pointers; 38 distinct declarations)
1. `GlobalTheory.ChartLieFrame.exists_lieFrame` (`R13.L1`; **PROOF-READ**): existence and overlap change-of-basis consistency of local Lie-bundle frames from integral chart trivialisations.
2. `GlobalTheory.NefStep.L₀_tailWt` (`R13.L1`; **STATEMENT-READ**): routine index identity equating the tail-weight line bundle with the conjugate-flipped step line bundle.
3. `GlobalTheory.NefWt.decomp` (`R13.L1`; **PROOF-READ**): elementary finite telescoping sum decomposition of a weight with non-negative gaps into head, tail, and unit weights.
4. `GlobalTheory.T.arithHilbertSamuel_rankDegree_share_le` (`R13.L2`; **PROOF-READ**): routine adapter transferring the Hilbert--Samuel rank-degree lower bound (\cref{res:P9.S2.R18}) to `compDeg`.
5. `GlobalTheory.choose_mul_one_sub_le_choose` (`R13.L3`; **PROOF-READ**): elementary binomial induction $\binom{N}{s}(1-s\xi) \le \binom{M}{s}$.
6. `GlobalTheory.choose_add_le_pow_mul_choose_add` (`R13.L3`; **PROOF-READ**): elementary binomial induction $\binom{a+n}{n} \le (1+y)^n \binom{b+n}{n}$.
7. `GlobalTheory.exp_le_one_add_of_le_tenth` (`R13.L3`; **PROOF-READ**): elementary third-order Taylor bound $e^x \le 1 + \frac{53}{50}x$ on $[0, 1/10]$.
8. `GlobalTheory.choose_rank_ratio_le` (`R13.L3`; **PROOF-READ**): elementary arithmetic combining items 6 and 7 to bound $\binom{a+D}{D} \le (1 + 7(D^2/T + D\rho))\binom{T-1}{D}$.
9. `GlobalTheory.T.exists_twisted_section_with_deep_root` (`R13.L3`; **STATEMENT-READ**): existence of a nowhere-vanishing deep-root twisting section on each component $Z$ (from flat lines and inverse-root sections).
10. `GlobalTheory.TwistRank.flat_twist_rank_eq` (`R13.L3`; **PROOF-READ**): routine assembly equating the global lattice rank of $G(s)$ with the component sum over shifted weights.
11. `GlobalTheory.HSApp.wtBig_run_alt` (`R13`; **PROOF-READ**): numerical parameter arithmetic verifying the large-gap threshold `WtBig` along quotient runs.
12. `GlobalTheory.HSApp.gaps_u₁_u₂_of_wtBig` (`R13`; **STATEMENT-READ**): routine extraction of consecutive gap lower bounds for $u_1$ and $u_2$ from `WtBig`.
13. `GlobalTheory.T.birOn_weightPair_both_components_alt` (`R13`; **PROOF-READ**): wrapper applying consecutive-gap birationality to the weight pair $(u_1, u_2)$ using item 12.
14. `GlobalTheory.T.covering_domain_lattice_regularity` (`R13.L2`; **STATEMENT-READ**): standard domain-regularity check verifying goodness of weights with consecutive gaps at least $1$.
15. `GlobalTheory.CovTop.ShareRowsNef.share_alt_alt` (`R13`; **PROOF-READ**): top-level assembly wiring the size/degree hypotheses into `nef_share_lower_bound` and `nef_share_upper_bound`.
16. `GlobalTheory.CovTop.covering_rank_of_descent_steps_alt` (`R13`; **PROOF-READ**): trivial specialisation $s = 1$ and $\min(\frac12, \dots) \le b/(P_*\Pi(\kappa_j))$ inside `rank_growth_bound_small_scale_alt_alt`.
17. `GlobalTheory.ExpCoord.constantCoeff_dpolyN_eq_derivAt0` (`R16.L1`; **STATEMENT-READ**): formal power-series identity identifying the constant term of the $\nabla$-polynomial operator with $\partial_0(P_H)$ after substitution.
18. `GlobalTheory.T.exists_global_harmonic_congr_column_polynomial` (`R16.L1`; **STATEMENT-READ**): standard Chinese remainder and harmonic interpolation lifting local column matrices modulo $p^N$ to a global harmonic polynomial.
19. `GlobalTheory.T.localDepth_stable_under_prime_pow_perturbation` (`R16.L1`; **STATEMENT-READ**): elementary valuation-stability check for $\nu_{\mathrm{loc}}(P_0 + p^N R) = \nu_{\mathrm{loc}}(P_0)$ when $B + \rho < N$.
20. `GlobalTheory.RefSum.oscLe_zero_above_and_degree` (`R16.L2`; **PROOF-READ**): trivial vanishing of local depths above $p > \mathsf{M}$ and degree upper bound $\sum \mathrm{rk}(\ell) \mathbf{c}(\ell)/(p-1)$.
21. `GlobalTheory.T.productDepth_sum_rounding_oscillation` (`R16.L2`; **STATEMENT-READ**): routine interval-rounding lemma adding $+1$ when passing from factor depths to the product depth $\nu_p(y, \mathbf{c})$.
22. `GlobalTheory.RefSum.OscInert.sum_bound_le` (`R16.L2`; **STATEMENT-READ**): algebraic rearrangement summing `boundFine` and `boundAll` over factors to match `eSmall`.
23. `GlobalTheory.RefSum.oscLe_eOf` (`R16.L2`; **PROOF-READ**): five-way prime-regime dispatch matching `eOf` to items 20, `oscLe_two`, `oscLe_split`, `oscLe_eSmall_of_inert`, and `oscLe_inert_large`.
24. `GlobalTheory.RefSum.InertOsc.big_bound` (`R16.L2`; **STATEMENT-READ**): elementary inequality bounding `boundInert` by $5 \mathsf{m} c / (p-1)$ when $\mathsf{k} \le \mathsf{m} p$ and $q_0 \le \mathsf{m}$.
25. `GlobalTheory.RefSum.DivWt.wtAt_of_wtNum` (`R16.L3`; **PROOF-READ**): elementary size arithmetic deriving `WtAt` bounds on divided weight gaps from quotient weight definitions.
26. `GlobalTheory.RefSum.NumSizes.numAt` (`R16.L3`; **PROOF-READ**): elementary logarithmic inequalities verifying parameter hypotheses `NumAt` for large scale $x$.
27. `GlobalTheory.RefSum.sumPt_of_sizes_alt` (`R16.L3`; **PROOF-READ**): glue combining items 25 and 26 into `sumAt_of_sizes`.
28. `GlobalTheory.T.supLatticeReferenceExponent_thetaWeight_level_le_one` (`R16.L3`; **PROOF-READ** via `RefLevel.refExp_level_le_one`): half-split level-prime bound at $\{g_0, g_1\}$ from \cref{res:P9.S8.R06c}.
29. `GlobalTheory.RefSum.refTheta_of_refCore_alt` (`R16.L3`; **PROOF-READ**): wrapper passing `refExp_vp_cover_le` across size and quotient-gap bounds.
30. `GlobalTheory.T.eta_bound_length_unit_alt` (`R16.L4`; **STATEMENT-READ**; 2 occurrences): elementary parameter inequalities relating $p_{16}$, analytic threshold $\mathrm{th}$, and $\err/T$.
31. `GlobalTheory.T.isSec_reading_decreasing_integer_exponents` (`R16.L4`; **STATEMENT-READ**): routine criterion verifying holomorphic reading of sections with decreasing exponents.
32. `GlobalTheory.BddCusp.mul_mem_cuspOn_of_bdd` (`R16.L4`; **PROOF-READ**): four-line deduction turning boundedness on frames of $Z$ and reading holomorphicity into cusp-form membership on $Z$.
33. `GlobalTheory.ThetaSteep.tau_bound` (`R16.L4`; **PROOF-READ**): semi-abelian model lift transferring the $5^4$-tau-rule valuation bound from `ExistsNonzeroSectionWeightBound.lean:109--128`.
34. `GlobalTheory.CovHt.KeySection.twist_cost_le` (`R16.L4`; **PROOF-READ**): elementary inequality $3r(2 f r \log(2\pi))/8 - 12 r (f \frac{p_j-q_j}{2}\omega_{\mathrm{cm}})/8 \le 10 P_*$ from $(f r \Lx)^{12} \le P_*$ and $\abs{\omega_{\mathrm{cm}}} \le 3\Lx$.
35. `GlobalTheory.CovTop.WtShape.wtN_z` (`R16`; **PROOF-READ**): elementary exponent comparison $3 \le x^{\eps/4}$ proving `LiftWeightNumerator`.
36. `GlobalTheory.CovMult.budget_add` (`R16`; **STATEMENT-READ**): trivial addition $T(a+b) \le (C_1 + C_2)u$ from $T b \le C_1 u$ and $T a \le C_2 u$.
37. `GlobalTheory.CovMult.depthOn_le` (`R16`; **STATEMENT-READ**): direct unpacking of `refExp_vp` to bound $\mathrm{depth}_v$ at an algebraic point with `HasPhi`.
38. `GlobalTheory.CovMult.multC_of_refW_alt` (`R16`; **PROOF-READ**): top-level assembly wiring `ReferenceWeight` (`R16.L3`) and `cover_height_section_bound_alt` (`R16.L4`) via `mult_of`.

## Ledger (real arguments not reconstructed)
None. All real arguments of `P9.S8.R13` and `P9.S8.R16` (and their 7 added helper lemmas) are reconstructed in `P9_S8_f.tex`.

## Page count
Harness: `OK P9_S8_f pages=22` (planned ~22.0; ceiling ~35; `0` undefined control sequences, `0` multiply defined labels, `0` overfull boxes `> 10pt`).

## REVIEW RESPONSES
All findings of `E:/Riemann Hypothesis/paper/tex/reviews/P9_S8_f.review.md` were repaired in place in `P9_S8_f.tex`:
- **Conventions & cross-cutting**: Added an introductory `\paragraph{Conventions of \cref{res:P9.S8.R13.L1}--\cref{res:P9.S8.R16}.}` fixing global reserved letters ($x, \eps, b, a, m, k, t, n, f, r, o, q, d, u, u_0, j$), stage indexing ($1 \le j < m$, signature $\sig{p_j}{q_j}$), lattice ranks ($\rk_Z$, $\rk_Y$), normalised valuations ($v_T/e_0$), and the `Closed FamHyp` / `CoversCondition` quantifier convention; eliminated bare C.1 reserved-letter reuses throughout (`R13.L2`, `R13.L3`, `R16.L1`--`R16.L4`, `R16`) and aligned all Appendix A citations (`\cref{res:A.9.1}` principalisation, `\cref{res:A.9.2}` Kleiman/Snapper/NefBigIff, `\cref{res:A.9.3}` Nadel vanishing, `\cref{res:A.9.8}` toroidal compactification).
- **`R13.L1`**: Dropped unassumed "abelian" and $p_0, q_0 \ge 1$; replaced geometric connectedness of $X_o$ with exact `FnAlgClosed` (algebraic closure of $F$ in $\Omega(Z)$ per component $Z$); restored missing $\mathcal{O}_S(V)$-linear independence on every $V \subseteq U_\alpha$, arbitrary scheme/$S$, arbitrary $\mathcal{O}_S$-module, and arbitrary rank $\mathsf{r}' \in \N$ in `(a)`; fixed Step 2 wording ("tautological rank-$(s+1)$ step subbundle") and Appendix A references (`A.9.2`, `A.9.8`).
- **`R13.L2`**: Resolved C.1 clash and unexplained $a_{\mathrm{f}}$ in `(a)`; removed extra `gap(u_2) \ge G_{\mathrm{wt}}` and all-run goodness assumptions (deduced from `WtBig` via `covering_domain_lattice_regularity`); stated integral lattice rank $\rk_Z$; fixed `\cref{res:A.9.8}`, `\cref{res:A.9.3}`, `\cref{res:A.9.1}`, `\cref{res:A.9.2}` in proof and removed bare `d, t, k_0` clashes in Step 2.
- **`R13.L3`**: Fixed `(a)(ii)` $\eta_0$ arithmetic bug by keeping $(1-\rho)(T-D_0) \ge \frac{27}{28}\cdot\frac{1999}{2000}T$ to derive $D_0\eta_0 \le \frac{4252}{53973} < \frac{1}{10}$ before weakening to $\frac{57}{80}T$; generalised `(b)` to arbitrary cutoff $k_{\mathrm{c}} \in \N$, explicit `FlatExistsAt`, and lattice ranks $\rk_Z, \rk_Y$, citing `exists_twisted_section_with_deep_root` and `flat_twist_rank_eq`.
- **`R13`**: Dropped unused $C \ge 0$, expressed exact `Closed` / `CoversCondition` and quotient-weight quantifiers cleanly, aligned to stage $1 \le j < m$, cited `\cref{res:P9.S8.R11}\textup{(a)}` in Step 1, and cleaned up `\LeanRef` calls.
- **`R16.L1` (blocker fixed)**: Corrected `Lt1 Dw` index set in `(a)` to all $\tau \in \Hom(E, \C)$ (not $\tau \in \Pl$), stated `IsCols` explicitly, fixed $\nabla_{k_0}$; removed the fictional global $P_B$ and fixed the quantifier order in `(b)` (`\exists P_1 \in \mathcal{H}_{\mathbf{a}}(\mathsf{n}_0)` uniform over all local $(T,\iota,e_0,y)$ above $\lambda$), corrected $\mathrm{cond}_N$, separated all-point lower vs algebraic upper bounds in `NuBetween`, and fixed `(U')^{k_0}` and $\mathrm{emb}_K \colon \cO_E \to F_0$ in the proof.
- **`R16.L2` (blocker fixed)**: Corrected $[E:\Q] = 2F_E$ ($[E:K] = F_E$, not $2F$) and dropped unassumed "abelian"; separated all-point $A_\ell$ vs algebraic $B_\ell$ and displayed $B_\ell$ in `(a)`; restored $\mathrm{vd} \ge 0$, `SplitPlaces`, $2 \in \mathcal{S}$, $d \in \mathcal{R}$, and $\ell \notin \mathcal{S}\cup\mathcal{R} \implies \ell \nmid \operatorname{disc}(E)$ in `(b)`; restored `LastPos`, `LawsM`, `ErrX`, stage $j$, and exact `JetNum` formula in `(c)` and its proof (distinguishing period-lattice rank $\rho_L \le 2fm$ from Vandermonde ratio $\rho_B$).
- **`R16.L3`**: Restored `Closed` / `CoversCondition` quantifiers; noted internal derivation of `refExp_{g_k} \le 1` via `refCore_of_size_sumPt`; fixed Step 1 $B_1 := \floor{8b/T}$, $\mathsf{M} := B_1+1$, $\mathcal{R} = \{q_H, d\}$; fixed Step 3 bad primes of $Y$ ($2 d \abs{\operatorname{disc}(E)} M'_{l_2}$) and clarified $\mathrm{different}_{v_p}(E) = v_p(\abs{\operatorname{disc}(E)})/[E:\Q]$.
- **`R16.L4` (blocker fixed)**: Restored missing factor $1/e_0$ on RHS of `(b)` (`v_T(\theta(y))/e_0`) and in Step 2(ii); restored `Closed` / `CoversCondition` quantifiers, $\mathsf{k} \in \N$ in `(a)`, Borel weight pair $G'$ in `(b)`, clarified $\phi_{\mathrm{FD}}$ in Step 1, and added `\LeanRef{...mul\_mem\_cuspOn\_of\_bdd}` and `\LeanRef{...tau\_bound}` in Step 2.
- **`R16`**: Restored `Closed` / `CoversCondition` quantifiers, $\mathsf{k} \in \N$ in `(b)(i)`, algebraic valuations in `(b)(ii)`, and $\R\cup\{\pm\infty\}$ / frame support in `(b)(iii)`; fixed prime $p \in \lambda \cap \N$ and missing $1/e_1$ on $v_{T'}(\theta(y'))/e_1 = v(\theta)$ in the proof.

## AUDIT REPAIR (job R1_P9_S8_f)

### P9.S8.R16.L2 (proof of (a) repaired; Ledger remark deleted)

Auditor's report: `paper/tex/reviews/audit_FA9_06.md` (R16.L2 row, the R16.L2 paragraph, and "Proof repair"). The corrected statement was kept unchanged: the Lean confirms it. `depthOscillation_le_at_small_odd_inertPrime` assumes `p ≠ 2`, `¬ p ∣ discr E`, `InertInK H p` and `1 ≤ M`, and has no `m p < k`. `OscLe` takes a natural-number lower end `A`.

Lean declarations read:
- `GlobalTheory.T.depthOscillation_le_at_small_odd_inertPrime`: PROOF-READ. It is a wrapper around `oscLe_eSmall_of_inert`.
- `GlobalTheory.RefSum.oscLe_eSmall_of_inert`: PROOF-READ. Per factor it uses `factor_depth_bounded_odd_inert_prime_cmType` when `IsBig ∧ 1 ≤ cx f`, and `[0, boundAll]` otherwise. It then rounds with `productDepth_sum_rounding_oscillation` and sums with `OscInert.sum_bound_le`.
- `GlobalTheory.T.productDepth_sum_rounding_oscillation`: PROOF-READ. It is a wrapper around `RefSum.nuBetween_sum_and_eLoc_le`.
- `GlobalTheory.RefSum.nuBetween_sum_and_eLoc_le`: PROOF-READ. The natural lower end is `n = ⌊max 0 (∑ A f)⌋₊`. The lower bound uses `nuP ≥ 0`, from the factor lower bounds `0`. The upper bound uses `max 0 s < n + 1`.
- `GlobalTheory.RefSum.OscInert.sum_bound_le`: PROOF-READ. It uses X, Y, the grouping by τ ∈ Ψ, the fiber bound `m+1`, `|Ψ| ≤ F`, and the small sum `≤ Sm/(p-1)`.
- `GlobalTheory.RefSum.OscInert.boundFine_le`: PROOF-READ (the three term-by-term inequalities).
- `GlobalTheory.RefSum.OscInert.card_big_fiber_le`: PROOF-READ (big indices over τ lie in `Ico (k-2) p`).
- `GlobalTheory.RefSum.OscInert.two_mul_card_psi_le`: PROOF-READ (complex conjugation injects Ψ into its complement).
- `GlobalTheory.T.factor_depth_bounded_odd_inert_prime_cmType` and `GlobalTheory.RefSum.facBetween_fine`: STATEMENT-READ. Their hypotheses are `p ≠ 2`, `p ∤ disc E`, `InertInK`, `InPsi`, `1 ≤ k`; there is no `m p < k`. The audit confirmed that the witnesses are the printed `A_ℓ`, `B_ℓ`.
- `GlobalTheory.T.factorDepth_between_zero_and_bound`: PROOF-READ. It is a wrapper around `RefSum.facBetween_zero_boundAll`.
- `GlobalTheory.RefSum.facBetween_zero_boundAll`: PROOF-READ.
- `GlobalTheory.T.formalGroupDeterminantPowDepth_bounds`: STATEMENT-READ. `GlobalTheory.FGDepth.detDepth_bounds`: PROOF-READ.
- `GlobalTheory.DetPowContent.content_detPow_bounds`: PROOF-READ, the upper half (Legendre bound together with the diagonal monomial `hdiag`).
- `GlobalTheory.T.differentialOperatorDepth_le_dividedPowerContent`: STATEMENT-READ.
- `GlobalTheory.RefSum.oscLe_zero_above_and_degree`: STATEMENT-READ. Its statement is a summed `OscLe`, not the per-factor interval, so the old pointer was replaced (see below).
- Definitions, STATEMENT-READ: `RefSum.OscLe`, `RefSum.NuBetween`, `RefSum.FacBetween`, `RefSum.eSmall`, `RefSum.ExpBd`, `RefSum.Shape`, `FactorDepthInertBounds.boundFine`, `FactorDepthInertBounds.boundAll`, `SplitQuadraticRamification.IsBig/IsSmall/IsSpread/sumSmallSpread/not_isBig_iff`, `FactorDepth.rk` (`= ι₀+1`), `FactorDepth.rk_le`, `FactorDepth.nuP` (sum of `nuFac`), `FactorDepth.nuFac`, `Datum.mult` (`p` on Ψ, `q` off Ψ).

What was added to the proof of (a):
- After the big-factor intervals, one sentence says that these use only that p is odd, unramified in E and inert in K.
- Per-factor interval `[0, rk(ℓ)c(ℓ)/(p-1)]` for every factor, with a sketch: integrality gives `≥ 0`; depth is at most the divided-power content; the diagonal monomial and Legendre's formula give `≤ rk·c/(p-1)`. The pointer is now `\LeanRef{GlobalTheory.T.factorDepth_between_zero_and_bound}`; it was `oscLe_zero_above_and_degree`, whose statement does not say this. `A_ℓ := 0` and `B_ℓ := rk c/(p-1)` for non-big factors and for big factors with `c(ℓ)=0`.
- "Summation of the factor intervals". It says that the summation needs only p odd, unramified in E, inert in K, and `M ≥ 1` (besides the standing hypotheses), and that there is no `m p < k`. The proof shows:
  - the rearranged formula for `B_ℓ - A_ℓ` and the term-by-term bound `≤ c(ℓ)X + Y`;
  - grouping by τ ∈ Ψ: at most `m+1` big indices over each τ, exponent sum `≤ M_b`, and `M_b ≥ 0`;
  - `|Ψ| ≤ F_E` and the small sum `≤ S_m/(p-1)`;
  - the total `≤ e_small(p)` (pointer `OscInert.sum_bound_le`).
- "Rounding the lower end to a natural number". The lower end of the summed depth interval is the natural number `A := ⌊max(0, Σ A_ℓ)⌋`. It works because `ν_p ≥ 0` and `ν_p ≤ max(0,s) + e_small < A + e_small + 1`. The proof explains the `+1` and points to `productDepth_sum_rounding_oscillation`.
- The phrase "when m p < k" was removed.
- The Ledger remark after the proof was deleted.

What remains: nothing for R16.L2. Parts (b) and (c) of the proof were not touched. Case (5) of (b) still says that "Part (a) handles m p < k". That remains true, since (a) now holds unconditionally.

Build: `build_section.py ... --name P9_S8_f_rep` reported OK, 24 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes. The 98 undefined references point to other files and are expected.
