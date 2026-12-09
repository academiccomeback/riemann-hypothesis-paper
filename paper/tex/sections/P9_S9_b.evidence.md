# Evidence Report — Chunk `P9_S9_b` (`P9.S9.R08` through `P9.S9.R09a`)

## Build Check
- Command: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P9_S9_b.tex" --name P9_S9_b`
- Outcome: **OK** (`exit code 0`), **13 pages** (planned ~23.1 pp, below the 37 pp ceiling).
- Diagnostics: `undefined control sequences: 0`, `multiply defined labels: 0`, `overfull boxes > 10pt: 0 (max 0pt)`, `undefined references (expected for other sections): 37`.
- Units written: 3 main numbered propositions (`P9.S9.R08`, `P9.S9.R09`, `P9.S9.R09a`), together with 8 helper lemmas (`P9.S9.R08.L1`–`L4` for `P9.S9.R08`, and `P9.S9.R09a.L1`–`L4` for `P9.S9.R09a`) required by `Split REQUIRED`.

---

## Unit 1: `P9.S9.R08` — *The isotypic cut and its bad part* (Ready A; Origin F)

### Lean declarations read
- **PROOF-READ**:
  - `GlobalTheory.CovTop.CutAt` (`Development/AbelianVarietyTheory/Definitions/Divisors/CovolXOfCovol.lean:61-68`)
  - `GlobalTheory.CovTop.BadAt` (`Development/AbelianVarietyTheory/Definitions/Divisors/CovolXOfCovol.lean:69-72`)
  - `GlobalTheory.CovTop.covering_bad_locus_of_descent_steps_alt` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/CoveringBadLocusOfDescentSteps.lean:21-40`)
  - `GlobalTheory.CovTop.covering_cut_of_local_traces_alt` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/CoveringCutOfLocalTraces.lean:18-21`)
  - `GlobalTheory.CovTop.cutAt_of_rows_alt` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/CutAtOfRows.lean:18-26`)
  - `GlobalTheory.TieIdem.tied_good_idem_alt` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/TiedGoodIdem.lean:14-21`)
  - `GlobalTheory.TieIdem.idemOf_props` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/GroupIdempotentCoefficients.lean:17-36`)
  - `GlobalTheory.CovTop.two_log_card_levels_le_alt` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/TwoLogCardLevelsLe.lean:13-87`)
  - `GlobalTheory.CovTop.definite_bad_place_lift_alt` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/ExistsLiftAtDefiniteBadPlaces.lean:21-53`)
  - `GlobalTheory.DefHalf.halfH_acts_freely_on_internal_sum_decomposition` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/FreeHalfOfDeformationSpace.lean:26-56`)
  - `GlobalTheory.BadIndef.bad_components_indefinite_alt` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/BadComponentsIndefinite.lean:24-54`)
  - `GlobalTheory.BadCount.bad_part_le_locShare` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/BadPartDimLeSumLocalSharesWhittaker.lean:12-35`)
  - `GlobalTheory.BadCount.one_sub_goodTypeIdempotent_eq_badTupleSums` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/OneSubGoodIdempotentEqBadTupleSums.lean:161-167`)
  - `GlobalTheory.BadCount.finrank_eig_inf_ker_le` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/FinrankCharacterEigenspaceInfKerLe.lean:25-85`)
  - `GlobalTheory.BadCount.finrank_eig_inf_ker_le_of_isSplit` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/FinrankEigenInfKerLeOfSemidirectSplit.lean:139-176`)
  - `GlobalTheory.BadCount.finrank_range_idem_le_of_embReg` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/FinrankRangeIdempotentLeOfEmbedsInRegular.lean:8-58`)
  - `GlobalTheory.BadCount.embReg_of_free_permuted_summands` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/EmbedsInRegularRepresentationCopiesOfFreePermute.lean:6-147`)
  - `GlobalTheory.BadCount.card_mul_finrank_eig_of_free` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/CardMulFinrankCharacterSpaceOfFreePermutedSumman.lean:17-61`)
  - `GlobalTheory.CovTop.BadRep.badRep_at` (`Development/AutomorphicArithmetic/LocalEmbeddings/BadRepAt.lean:26-55`)
  - `GlobalTheory.T.cover_type_lattice_comparison_alt` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/CoverTypeLatticeComparison.lean:21-25`)
  - `GlobalTheory.BadEmb.regular_embeddings_cover_bad_embedding_locus_alt` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/RegularEmbeddingsCoverBadEmbeddingLocus.lean:38-86`)
  - `GlobalTheory.BadEmb.embReg_deep` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/CoveringRepresentationTypeFrame.lean:185-209`)
  - `GlobalTheory.CovTop.LocShareNum.local_share_count_le_exp_alt` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/LocalShareCountLeExp.lean:31-56`)
  - `GlobalTheory.CovTop.LocShareNum.locShare_eUk_le_Wg` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/LocalShareSumBound.lean:46-152`)
  - `GlobalTheory.CovTop.LocShareNum.wg_sum_le` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/LocalShareSumBound.lean:271-283`)
  - `GlobalTheory.GLq.lemmaL_series_weights_of_greenCuspidalParametrisation` (`Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/LemmaLSeriesWeightsOfGreenCuspidalParametrisatio.lean:30-57`)
  - `Formalism.IrreducibleCountingLemmas.GaloisIrreducibility.dominant_numbers_sharp_holds` (`Formalism/PadicSubsetSums/StableGradedCounts/DominantNumbersEighthOfSharp.lean:9-50`)
- **STATEMENT-READ**:
  - `GlobalTheory.T.lifts_badAt_last_of_green_cuspidal` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/ExistsLiftAtDefiniteBadPlaces.lean:67-68`)
  - `GlobalTheory.T.covers_badAt_of_deep_good_size_flat_degree` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/BadComponentsIndefinite.lean:69-70`)
  - `GlobalTheory.T.halfH_free_action_and_isInternal_repAt_mem` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/FreeHalfOfDeformationSpace.lean:71-77`)
  - `GlobalTheory.T.bad_embedding_locus_covered_by_regular_alt` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/RegularEmbeddingsCoverBadEmbeddingLocus.lean:101-102`)
  - `GlobalTheory.T.deformation_class_has_representative_alt` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/ExistsRepresentativeOfDeformationClass.lean:51-52`)
  - `GlobalTheory.T.freePt_lev2_halfH_at_last_index` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/ExistsFreeHalfLiftOfNeat.lean:55-58`)
  - `GlobalTheory.T.exists_isInternal_free_permuted_thirdPlace` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/ExistsSplitDeformationLift.lean:88-93`)
  - `GlobalTheory.T.twistedProjector_idempotent_of_groupAlgebra_idem` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/TwistedProjectorIdempotentOfGroupAlgebraIdemStatement.lean:7-14`)
  - `GlobalTheory.T.twistedProjector_orthogonal_of_unitary_action` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/TwistedProjectorOrthogonalOfUnitaryActionStatement.lean:7-16`)
  - `GlobalTheory.T.card_smul_twistedProjector_mem_integralForms` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/CardSmulTwistedProjectorMemIntegralFormsStatement.lean:7-16`)
  - `GlobalTheory.T.weight_upperUnitriangularIdempotent_indep_character` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/WeightUpperUnitriangularIdempotentIndepCharacterStatement.lean:6-8`)

### Sketch vs Lean & Extra Dependencies
- **Exact constant**: The definite branch gives regular-embedding ratio $c = 1$, while the indefinite branch ($j < m$) gives $c = 3/2$ (via `P9.S8.R13` `RkAt` at shift $2c_0\eta$); both are absorbed uniformly into $3 \exp(-x^{\eps_z/7})$ via $c \le 3/2 \le 3$ as stated in `BadAt`.
- **Extra deps**: Uses `A.7.3` (Green's cuspidal parametrisation for $\GL_r(\F_q)$, invoked via `lemmaL_series_weights_of_greenCuspidalParametrisation`) and `P8.S7.R05` (`dominant_numbers_sharp_holds`), which are not listed in the `deps` JSON array of `P9.S9.R08`.

### DELEGATED TO THE FORMALIZATION (`P9.S9.R08` & `L1`–`L4`)
- `GlobalTheory.TieIdem.idemOf_props` (`GroupIdempotentCoefficients.lean:17-36`; **PROOF-READ**): four standard algebraic identities (idempotence, centrality, $\Z$-integrality of $\abs{G_p} c(\gamma)$, conjugation symmetry) for the sum of central primitive character idempotents.
- `GlobalTheory.TieIdem.tied_good_idem_alt` (`TiedGoodIdem.lean:14-21`; **PROOF-READ**): transports `idemOf_props` to the family/point parameter record.
- `GlobalTheory.T.twistedProjector_idempotent_of_groupAlgebra_idem` (`TwistedProjectorIdempotentOfGroupAlgebraIdemStatement.lean:7-14`; **STATEMENT-READ**), `GlobalTheory.T.twistedProjector_orthogonal_of_unitary_action` (`TwistedProjectorOrthogonalOfUnitaryActionStatement.lean:7-16`; **STATEMENT-READ**), and `GlobalTheory.T.card_smul_twistedProjector_mem_integralForms` (`CardSmulTwistedProjectorMemIntegralFormsStatement.lean:7-16`; **STATEMENT-READ**): routine linear-algebraic transport of group-algebra idempotent identities to the unitary $\LL[G_p]$-module of lifts.
- `GlobalTheory.CovTop.two_log_card_levels_le_alt` (`TwoLogCardLevelsLe.lean:13-87`; **PROOF-READ**): elementary bound $2\log\abs{G_p} \le 4 f r^2 (9\Lx + 1) \le 40 x^{A_h} \le (x^{A_h})^3 \le b$.
- `GlobalTheory.BadCount.finrank_range_idem_le_of_embReg` (`FinrankRangeIdempotentLeOfEmbedsInRegular.lean:8-58`; **PROOF-READ**) and `GlobalTheory.BadCount.finrank_eig_inf_ker_le` (`FinrankCharacterEigenspaceInfKerLe.lean:25-85`; **PROOF-READ**): finite-dimensional trace/rank bookkeeping on regular representations $\C[\widetilde{H}_\alpha]^{\ell_\alpha}$ and intersection with $\ker\rho(\iota(e_0))$.
- `GlobalTheory.GLq.lemmaL_series_weights_of_greenCuspidalParametrisation` (`LemmaLSeriesWeightsOfGreenCuspidalParametrisatio.lean:30-57`; **PROOF-READ**): rewrites Green's cuspidal Gelfand--Graev series weights (\cref{res:A.7.3}) into the normalised form summed in `locShare`.
- `GlobalTheory.CovTop.LocShareNum.locShare_eUk_le_Wg` (`LocalShareSumBound.lean:46-152`; **PROOF-READ**): finite-sum reindexing and non-negativity monotonicity bounding $\mathrm{locShare}_\alpha(S_\alpha) \le W_g$.
- `GlobalTheory.CovTop.LocShareNum.wg_sum_le` (`LocalShareSumBound.lean:271-283`; **PROOF-READ**) and `Formalism.IrreducibleCountingLemmas.GaloisIrreducibility.dominant_numbers_sharp_holds` (`DominantNumbersEighthOfSharp.lean:9-50`; **PROOF-READ**): asymptotic dominance $W_g(\dots,g_0) + W_g(\dots,g_1) \le \exp(-x^{\eps_z/7})$ from the size parameters (`P8.S7.R05`).
- `GlobalTheory.T.freePt_lev2_halfH_at_last_index` (`ExistsFreeHalfLiftOfNeat.lean:55-58`; **STATEMENT-READ**), `GlobalTheory.T.exists_isInternal_free_permuted_thirdPlace` (`ExistsSplitDeformationLift.lean:88-93`; **STATEMENT-READ**), `GlobalTheory.DefHalf.halfH_acts_freely_on_internal_sum_decomposition` (`FreeHalfOfDeformationSpace.lean:26-56`; **PROOF-READ**): unpacking neat-level free orbit permutation at the definite place $j=m$.
- `GlobalTheory.BadCount.embReg_of_free_permuted_summands` (`EmbedsInRegularRepresentationCopiesOfFreePermute.lean:6-147`; **PROOF-READ**) and `GlobalTheory.BadCount.card_mul_finrank_eig_of_free` (`CardMulFinrankCharacterSpaceOfFreePermutedSumman.lean:17-61`; **PROOF-READ**): standard orbit-stabiliser linear algebra identifying an $\widetilde{H}_\alpha$-permuted free sum with $\C[\widetilde{H}_\alpha]^{\ell_\alpha}$ and computing $\abs{\widetilde{P}_b}\dim V^{\widetilde{P}_b,\widetilde{\lambda}} = \dim V$.
- `GlobalTheory.T.deformation_class_has_representative_alt` (`ExistsRepresentativeOfDeformationClass.lean:51-52`; **STATEMENT-READ**), `GlobalTheory.CovTop.BadRep.badRep_at` (`BadRepAt.lean:26-55`; **PROOF-READ**), and `GlobalTheory.T.cover_type_lattice_comparison_alt` (`CoverTypeLatticeComparison.lean:21-25`; **STATEMENT-READ**): module-rank comparison matching $\rk_{\OL}(\Lambda^{\mathrm{type}}_j)$ and $\rk_{\OL}(\Lambda^{\mathrm{bad}}_j)$ with $\dim_\C V^{\widetilde{P}_b,\widetilde{\lambda}}$ and its $\ker\rho(\iota(e_0))$-subspace.
- `GlobalTheory.BadEmb.embReg_deep` (`CoveringRepresentationTypeFrame.lean:185-209`; **PROOF-READ**) and `GlobalTheory.BadEmb.regular_embeddings_cover_bad_embedding_locus_alt` (`RegularEmbeddingsCoverBadEmbeddingLocus.lean:38-86`; **PROOF-READ**): assembling the multiplication-by-$F_{\mathrm{reg}}$ regular-representation embedding with `RkAt` from \cref{res:P9.S8.R13}.
- `GlobalTheory.CovTop.covering_cut_of_local_traces_alt` (`CoveringCutOfLocalTraces.lean:18-21`; **PROOF-READ**): combines `CutAt` across rows with closedness.
- `GlobalTheory.BadCount.one_sub_goodTypeIdempotent_eq_badTupleSums` (`OneSubGoodIdempotentEqBadTupleSums.lean:161-167`; **PROOF-READ**) and `GlobalTheory.T.weight_upperUnitriangularIdempotent_indep_character` (`WeightUpperUnitriangularIdempotentIndepCharacterStatement.lean:6-8`; **STATEMENT-READ**): inclusion-exclusion $1-e_0 = b_0+b_1-b_0b_1$ on two primes and invariance of `locShare` under changing the primitive additive character $\psi$.
- `GlobalTheory.CovTop.definite_bad_place_lift_alt` (`ExistsLiftAtDefiniteBadPlaces.lean:21-53`; **PROOF-READ**), `GlobalTheory.BadIndef.bad_components_indefinite_alt` (`BadComponentsIndefinite.lean:24-54`; **PROOF-READ**), and `GlobalTheory.CovTop.covering_bad_locus_of_descent_steps_alt` (`CoveringBadLocusOfDescentSteps.lean:21-40`; **PROOF-READ**): case split assembling $j=m$ and $j<m$ into the closed family property `BadAt`.

---

## Unit 2: `P9.S9.R09` — *Maximal slope of all integral lifts* (Ready A; Origin F)

### Lean declarations read
- **PROOF-READ**:
  - `GlobalTheory.CovTop.LamAt` (`Development/AbelianVarietyTheory/Definitions/Divisors/CovolXOfCovol.lean:73-74`)
  - `GlobalTheory.CovTop.LamAll.covering_lambda_all_places_alt` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/CoveringLambdaInvariantBound.lean:21-37`)
  - `GlobalTheory.CovTop.LamAll.slopeMax_all_le` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/LambdaBoundFromMeasure.lean:42-66`)
  - `UpperTheory.Lit.Tam.integral_cusp_slope_power_bound_alt_alt` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/IntegralCuspSlopePowerBound.lean:115-123`)
  - `UpperTheory.Lit.Tam.slopeMax_sq_latW_le_pow_mul` (`Development/AutomorphicArithmetic/ThetaCorrespondence/FockModels/TamagawaPeterssonLambdaSqNonneg.lean:596-671`)
  - `UpperTheory.Lit.Tam.tamagawa_local_volume_factor` (`Development/AutomorphicArithmetic/ThetaCorrespondence/FockModels/TamagawaPeterssonLambdaSqNonneg.lean:43-121`)
  - `UpperTheory.Lit.Tam.petersson_norm_local_factor_eq` (`Development/AutomorphicArithmetic/ThetaCorrespondence/FockModels/TamagawaPeterssonLambdaSqNonneg.lean:306-328`)
  - `UpperTheory.Lit.Tam.petersson_norm_tamagawa_formula` (`Development/AutomorphicArithmetic/ThetaCorrespondence/FockModels/TamagawaPeterssonLambdaSqNonneg.lean:240-294`)
  - `UpperTheory.Lit.Tam.finrank_cuspW_le_supConst2` (`Development/AutomorphicArithmetic/ThetaCorrespondence/FockModels/TamagawaPeterssonLambdaSqNonneg.lean:144-226`)
  - `GlobalTheory.lamSup_of_laws` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/MeanLogSupNormLowerBoundPrincipalLevel.lean:28-107`)
  - `GlobalTheory.cmPoint_lowerBound_free` (`Development/AbelianVarietyTheory/Proofs/CubicalLineBundles/CmPointLowerBoundFree.lean:13-16`)
  - `Formalism.L2.Pj.abelian₂.cm_frame_of_eq` (`Formalism/LocalToGlobal/ProjectiveLattices/RosatiLatticeNorms/CmFrameOfEq.lean:15-30`)
  - `GlobalTheory.CovTop.RecTied.core_size` (`Development/AbelianVarietyTheory/Definitions/Divisors/CovolXOfCovol.lean:165-175`)
- **STATEMENT-READ** (+ proof tail of `comp_bound` lines 75–81):
  - `GlobalTheory.T.maxSlope_sq_le_of_no_short_vector` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/MaxSlopeSqLeOfNoShortVectorStatement.lean:8-10`)
  - `GlobalTheory.T.maxSlope_sq_fieldExtension_le_comparable_norms` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/MaxSlopeSqFieldExtensionLeComparableNormsStatement.lean:8-10`)
  - `MainStatements.Tam.Plug.supremum_constant_log_bound_alt` (`Development/WeilBound/RepresentationTheoryGL/TubeMeasures/DisjointTubes/ConstantSupremum/SupremumConstantLogBound.lean:28-97`)
  - `GlobalTheory.T.meanLogSupNormLoss_le_linear_in_weight` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/MeanLogSupNormLossLeLinearInWeightStatement.lean:9-11`)
  - `GlobalTheory.T.meanLogSupNorm_lowerBound_cmFrame_nonvanishing` (`Development/AbelianVarietyTheory/Proofs/CubicalLineBundles/MeanLogSupNormLowerBoundCmFrameNonvanishingStatement.lean:18-20`)
  - `GlobalTheory.T.adelicProbability_eq_normalised_fundamentalSets` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/AdelicProbabilityEqNormalisedFundamentalSetsStatement.lean:11-13`)
  - `GlobalTheory.SupModel.comp_bound` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/WeightedFrameSumPositive.lean:56-81`)

### Sketch vs Lean & Extra Dependencies
- **Explicit exponent**: Lean defines $A_0 := (2A_h + 4) + (A_h + 1) + \ceil{2 C_m}$ inside `covering_lambda_all_places_alt`.
- **Extra deps**: In addition to `P3.S1.R19`, `P5.S2.R08a`, `P5.S3.R17`, `P9.S9.R10`, `A.4.3`, `A.8.6`, the proof explicitly invokes `A.3.1` (Minkowski's bound via `P3.S1.R16`), `P5.S1.R20` / `P9.S7.R15` (CM-period degree identity), and `P9.S8.R17a` (`HostNAlt` numerical bounds).

### DELEGATED TO THE FORMALIZATION (`P9.S9.R09`)
- `GlobalTheory.SupModel.comp_bound` (`WeightedFrameSumPositive.lean:56-81`; **STATEMENT-READ** with proof lines 75–81): majorant pointwise-supremum vs fundamental-set $L^2$ integral bound on each complex component.
- `GlobalTheory.T.adelicProbability_eq_normalised_fundamentalSets` (`AdelicProbabilityEqNormalisedFundamentalSetsStatement.lean:11-13`; **STATEMENT-READ**): identity relating adelic probability integrals on $\mu_{Q_1}$ to normalised fundamental-set integrals.
- `UpperTheory.Lit.Tam.tamagawa_local_volume_factor` (`TamagawaPeterssonLambdaSqNonneg.lean:43-121`; **PROOF-READ**): combines the component supremum bound, the adelic fundamental-set measure comparison, and `Plug.comp` (\cref{res:P5.S3.R17,res:A.8.6}).
- `UpperTheory.Lit.Tam.finrank_cuspW_le_supConst2` (`TamagawaPeterssonLambdaSqNonneg.lean:144-226`; **PROOF-READ**) and `GlobalTheory.Bergman.finite_and_finrank_le_of_pointwise` (`FiniteAndFinrankLeOfPointwise.lean:303-313`; **PROOF-READ**): elementary dimension bound $\dim \mathrm{cusp}_W \le K_{\sup}$ via the $L^2(\mu_{Q_1})$ inner product and Hilbert--Schmidt trace in an orthonormal basis.
- `Formalism.L2.Pj.abelian₂.cm_frame_of_eq` (`CmFrameOfEq.lean:15-30`; **PROOF-READ**), `GlobalTheory.T.meanLogSupNorm_lowerBound_cmFrame_nonvanishing` (`MeanLogSupNormLowerBoundCmFrameNonvanishingStatement.lean:18-20`; **STATEMENT-READ**), and `GlobalTheory.lamSup_of_laws` (`MeanLogSupNormLowerBoundPrincipalLevel.lean:28-107`; **PROOF-READ**): non-vanishing CM frame selection near a supremum point and CM-point evaluation log-lower bound (via `cmPoint_lowerBound_free` and \cref{res:P9.S7.R15,res:P5.S1.R20}).
- `UpperTheory.Lit.Tam.petersson_norm_tamagawa_formula` (`TamagawaPeterssonLambdaSqNonneg.lean:240-294`; **PROOF-READ**): combines $-\lambda_{\sup}$ with $\sup^2 \le K_{\sup} \norm{\cdot}_{\mathrm{Pet}}^2$ across all embeddings.
- `GlobalTheory.T.maxSlope_sq_le_of_no_short_vector` (`MaxSlopeSqLeOfNoShortVectorStatement.lean:8-10`; **STATEMENT-READ**) and `UpperTheory.Lit.Tam.petersson_norm_local_factor_eq` (`TamagawaPeterssonLambdaSqNonneg.lean:306-328`; **PROOF-READ**): transfers Minkowski's Hermitian slope bound (\cref{res:A.3.1,res:P3.S1.R16,res:P3.S1.R19}) to $\Lambda_W$.
- `MainStatements.Tam.Plug.supremum_constant_log_bound_alt` (`SupremumConstantLogBound.lean:28-97`; **PROOF-READ**), `GlobalTheory.T.meanLogSupNormLoss_le_linear_in_weight` (`MeanLogSupNormLossLeLinearInWeightStatement.lean:9-11`; **STATEMENT-READ**), and `GlobalTheory.CovTop.RecTied.core_size` (`CovolXOfCovol.lean:165-175`; **PROOF-READ**): explicit polynomial/logarithmic estimates on $K_{\sup}$, $\lambda_{\sup}$, and $\log\rd_{F_{\mathrm{core}}}$.
- `UpperTheory.Lit.Tam.slopeMax_sq_latW_le_pow_mul` (`TamagawaPeterssonLambdaSqNonneg.lean:596-671`; **PROOF-READ**) and `UpperTheory.Lit.Tam.integral_cusp_slope_power_bound_alt_alt` (`IntegralCuspSlopePowerBound.lean:115-123`; **PROOF-READ**): algebraic assembly bounding $\mumax(\Lambda_W, \norm{\cdot}_{\mathrm{Pet}}) \le x^{2A_h+4}b$ from host size bounds.
- `GlobalTheory.T.maxSlope_sq_fieldExtension_le_comparable_norms` (`MaxSlopeSqFieldExtensionLeComparableNormsStatement.lean:8-10`; **STATEMENT-READ**) and `GlobalTheory.CovTop.LamAll.slopeMax_all_le` (`LambdaBoundFromMeasure.lean:42-66`; **PROOF-READ**): Galois scalar-extension maximal slope comparison under norm comparability $c_\sigma$.
- `GlobalTheory.CovTop.LamAll.unitE_le` (`LambdaBoundFromMeasure.lean:67-97`; **PROOF-READ**), `GlobalTheory.CovTop.LamAll.le_rpow_of_add` (`LambdaBoundFromMeasure.lean:98-128`; **PROOF-READ**), and `GlobalTheory.CovTop.LamAll.covering_lambda_all_places_alt` (`CoveringLambdaInvariantBound.lean:21-37`; **PROOF-READ**): numerical inequalities $\err \le x^{A_h+1}b$, $x^{2A_h+4}b + 2C_M x^{A_h+1}b \le x^{A_0}b$, and closedness packaging.

---

## Unit 3: `P9.S9.R09a` — *Effective Hilbert–Samuel for components* (Ready C; Origin F)

### Lean declarations read
- **PROOF-READ**:
  - `GlobalTheory.CovTop.HSAt` (`Development/AbelianVarietyTheory/Definitions/Divisors/CovolXOfCovol.lean:153-157`)
  - `GlobalTheory.CovTop.ShortRoad.hilbertSamuel_of_component_estimates_alt` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/HilbertSamuelLowerBoundOfComponents.lean:25-113`)
  - `GlobalTheory.HSShortRun.hsClaim_short_alt_alt` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/ExistsDegreeParametersBound.lean:34-70`)
  - `GlobalTheory.HSShortRun.hilbertSamuel_estimate_at_level` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/HodgeBundleWeights/ExistsDegreeParametersBound.lean:33-76`)
  - `GlobalTheory.HSShort.hsClaimS_component_geo` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/HilbertSamuelComponentShortBasisBound.lean:26-38`)
  - `GlobalTheory.HSApp.geometric_hypothesis_of_components` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/HodgeBundleWeights/HermitianGeometricHypothesisHolds.lean:19-47`)
  - `GlobalTheory.FrameBerg.bergman_frames_of_short_range_alt` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/HilbertSamuelBergmanFrameBound.lean:26-174`)
  - `UpperTheory.Lit.Tam.tamagawa_number_formula` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/HodgeBundleWeights/IntegralCuspSlopePowerBound.lean:100-150`)
  - `GlobalTheory.CovTop.DgLog.log_degree_le_of_covering_range_alt` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/LogDegreeLeOfCoveringRange.lean:27-50`)
  - `GlobalTheory.HSApp.wtBig_run_alt` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/WtBigRun.lean:13-67`)
  - `GlobalTheory.TwistRank.flat_twist_rank_eq` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/HodgeBundleWeights/TwistedFlatBundleRanks.lean:27-78`)
  - `GlobalTheory.TwistDeg.degree_twist_ge` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/HodgeBundleWeights/TwistedBundleDegreeLowerBound.lean:19-63`)
  - `GlobalTheory.CovHSNum.deg_bound_of_claim_numbers` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/DegBoundOfClaimNumbers.lean:9-130`)
  - `GlobalTheory.CovNum.deg_lower_of_claim` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/HilbertSamuelDegreeRatioLowerBoundRearranged.lean:34-76`)
  - `GlobalTheory.hilbertSamuel_ALogA_le` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/HilbertSamuelALogALe.lean:5-56`)
- **STATEMENT-READ**:
  - `GlobalTheory.T.exists_degree_parameters_bound_alt_alt` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/ExistsDegreeParametersBound.lean:84-85`)
  - `GlobalTheory.T.hilbertSamuel_component_short_basis_bound` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/HilbertSamuelComponentShortBasisBoundStatement.lean:17-19`)
  - `GlobalTheory.T.arithmeticHilbertSamuelBound` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/ArithHilbertSamuelBoundOfQuotedTheoremsStatement.lean:13-15`)
  - `GlobalTheory.T.hermitian_geometric_hypothesis_holds` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/HodgeBundleWeights/HermitianGeometricHypothesisHolds.lean:61-62`)
  - `GlobalTheory.T.exists_weight_hodge_bundle_generated` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/HodgeBundleWeights/ExistsWeightHodgeBundleGenerated.lean:68-69`)
  - `GlobalTheory.T.hodge_bundle_isNef_isBig_of_weight` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/HodgeBundleWeights/HodgeBundleIsNefIsBigOfWeight.lean:115-116`)
  - `GlobalTheory.HSApp.generated_weights_mul_stable_and_bounded` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/HodgeBundleWeights/GeneratedWeightsMulStableAndBounded.lean:16-77`)
  - `GlobalTheory.T.cuspForm_ratios_generate_at_flagSpace_genericPoint` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/CuspFormRatiosGenerateAtFlagSpaceGenericPointStatement.lean:24-26`)
  - `GlobalTheory.HSApp.shortFamily_of_spanning` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/ShortFamilyOfSpanning.lean:19-34`)
  - `GlobalTheory.T.birOn_weightPair_both_components_alt` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/HermitianPairingBilinearOnPair.lean:60-61`)
  - `GlobalTheory.T.hilbertSamuel_bergman_frame_bound_alt` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/HilbertSamuelBergmanFrameBound.lean:189-190`)
  - `GlobalTheory.T.short_vectors_span_cusp_lattice_alt` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/ShortVectorsSpanCuspLattice.lean:135-136`)
  - `GlobalTheory.T.short_path_weight_bound_alt` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/ShortVectorWeightBound.lean:118-119`)
  - `GlobalTheory.T.log_dg_u1_le_of_flatDeg` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/LogDegreeLeOfCoveringRange.lean:65-66`)
  - `GlobalTheory.T.short_generator_norm_comparison` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/HodgeBundleWeights/ShortGeneratorNormComparison.lean:117-118`)
  - `UpperTheory.Lit.Tam.tamagawaPeterssonLambdaSq_nonneg` (`Development/AutomorphicArithmetic/ThetaCorrespondence/FockModels/TamagawaPeterssonLambdaSqNonneg.lean:371-441`)
  - `GlobalTheory.T.twisted_flat_bundle_ranks` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/HodgeBundleWeights/TwistedFlatBundleRanks.lean:94-95`)
  - `GlobalTheory.T.twisted_bundle_degree_lower_bound` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/HodgeBundleWeights/TwistedBundleDegreeLowerBound.lean:78-79`)
  - `GlobalTheory.T.hilbertSamuel_degree_ratio_lower_bound_rearranged` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/HilbertSamuelDegreeRatioLowerBoundRearrangedStatement.lean:25-27`)

### STATEMENT PASS (Ready C Unfolding for `P9.S9.R09a`)
- `HSAt` (`CovolXOfCovol.lean:153-157`) unfolds as: for `j < m`, for every good cover `Y`, every quotient weight `u₁` (`Quo` from `P9.S8.R17a`), setting `T = lenT p j P_* = ceil(P_*^2 d_Fl^2 k / m)` and `z = zed p j Y u₁ = 7(d_Fl^2/T + d_Fl ρ_B(u₁))`, there exist `α_HS > 0` and `R_HS ≥ 0` with `α_HS log max(α_HS, 1) + R_HS ≤ C_HS err` such that every component `Z` of `Y` satisfies `binT T d_Fl * deg_Z(u₁) * (T h_Z - 3(d_Fl + 1)|h_Z| - α_HS log(2 + |h_Z|) - R_HS) ≤ deg_C(u_M, Z)`.
- In `hilbertSamuel_of_component_estimates_alt`, the existential constants are explicitly `α_HS = 26(26 d_Fl^2 + 2 z T)`, `R_HS = 4000 b + 2 C_p z_base^2` (with `z_base = f r L_x` and `C_p = 120` from `degree_twist_ge`), and `C_HS = 10000 + 2 C_p`.
- `WtPar` (`⟨uW, c_0, k-2, T⟩`): induced weights `u₁, u₂` and path `wt(s) = κ_tan + u₂ + (d_Fl + s) u₁` (`0 ≤ s ≤ T`), where `wt(T)` equals `u_M` up to the parallel flat weight twist `parWt(w)`.

### Sketch vs Lean & Extra Dependencies
- **Exact constants**: Lean explicitly proves `C_p = 120` in `degree_twist_ge`, wraps it existentially in `twisted_bundle_degree_lower_bound`, and sets `C_HS = 10000 + 2 * C_p`.
- **`J_HS` in `R09a.L2`**: `hilbertSamuel_estimate_at_level` instantiates the `s=0` log-norm bound `J_HS := d_Fl P_* (κ_j/T + 1) = log Λ_0` directly into `HSClaimS 26`, and `hsClaim_short_alt_alt` verifies `J_HS ≤ 4(d_Fl P_*(κ_j/T + 1) + T P_*) + 2 P_*(κ_j/T) d_Fl`.
- **Size inequality in `bergman_frames_of_short_range_alt`**: Instead of setting $P_* = C_P z_{\mathrm{base}}^{12}$, Lean uses $z_{\mathrm{base}}^{12} \le P_*$ (`size_bounds_for_family_alt`) and $2C_1 + C_2 + 1 \le z_{\mathrm{base}}$ eventually (`family_sizes_eventually_large`), yielding $C_1 z_{\mathrm{base}}^3, C_2 z_{\mathrm{base}}^3, 2 C_1 z_{\mathrm{base}}^5 \le P_*$.
- **Extra deps**: Uses `P9.S8.R17a` (parameter/quotient weight bounds `SizeAt`) and `P9.S3.R10` (via `hsClaimS_component_geo` / `arithmeticHilbertSamuelBound`, resting on `A.9.3`, `A.9.5`, `A.9.6`).

### DELEGATED TO THE FORMALIZATION (`P9.S9.R09a` & `L1`–`L4`)
- `GlobalTheory.T.exists_weight_hodge_bundle_generated` (`ExistsWeightHodgeBundleGenerated.lean:68-69`; **STATEMENT-READ**), `GlobalTheory.T.hodge_bundle_isNef_isBig_of_weight` (`HodgeBundleIsNefIsBigOfWeight.lean:115-116`; **STATEMENT-READ**), `GlobalTheory.T.cuspForm_ratios_generate_at_flagSpace_genericPoint` (`CuspFormRatiosGenerateAtFlagSpaceGenericPointStatement.lean:24-26`; **STATEMENT-READ**): geometric realisation of automorphic line bundles on the toroidal flag cover and generic generation from birationality.
- `GlobalTheory.HSApp.generated_weights_mul_stable_and_bounded` (`GeneratedWeightsMulStableAndBounded.lean:16-77`; **STATEMENT-READ**), `GlobalTheory.HSApp.shortFamily_of_spanning` (`ShortFamilyOfSpanning.lean:19-34`; **STATEMENT-READ**), `GlobalTheory.HSApp.geometric_hypothesis_of_components` (`HermitianGeometricHypothesisHolds.lean:19-47`; **PROOF-READ**): translates frame/Bergman/spanning data into `GeoHyp` for \cref{res:P9.S3.R10}.
- `GlobalTheory.HSShort.hsClaimS_component_geo` (`HilbertSamuelComponentShortBasisBound.lean:26-38`; **PROOF-READ**) and `GlobalTheory.HSShortRun.hilbertSamuel_estimate_at_level` (`ExistsDegreeParametersBound.lean:33-76`; **PROOF-READ**): invokes `arithmeticHilbertSamuelBound` (\cref{res:P9.S3.R10}) and unpacks component degree, height, rank, and Arakelov degree into `HSClaimS 26`.
- `GlobalTheory.HSApp.wtBig_run_alt` (`WtBigRun.lean:13-67`; **PROOF-READ**) and `GlobalTheory.T.birOn_weightPair_both_components_alt` (`HermitianPairingBilinearOnPair.lean:60-61`; **STATEMENT-READ**): derives `WtBig(w)` from gap size bounds and birationality of `(u₁, u₂)` from \cref{res:P9.S8.R13}.
- `UpperTheory.Lit.Tam.tamagawa_number_formula` (`IntegralCuspSlopePowerBound.lean:100-150`; **PROOF-READ**), `UpperTheory.Lit.Tam.tamagawaPeterssonLambdaSq_nonneg` (`TamagawaPeterssonLambdaSqNonneg.lean:371-441`; **STATEMENT-READ**), `GlobalTheory.T.short_generator_norm_comparison` (`ShortGeneratorNormComparison.lean:117-118`; **STATEMENT-READ**), and `GlobalTheory.FrameBerg.bergman_frames_of_short_range_alt` (`HilbertSamuelBergmanFrameBound.lean:26-174`; **PROOF-READ**): extracts short frames `(f₁, f₂)` and Bergman bound `β` with logarithmic bounds in `P_*` from \cref{res:P9.S9.R09} and `P9.S8.R17a`.
- `GlobalTheory.CovTop.DgLog.log_degree_le_of_covering_range_alt` (`LogDegreeLeOfCoveringRange.lean:27-50`; **PROOF-READ**): proves $\log\deg_Z(u_1) \le P_*$ from `Share` and the Tamagawa rank bound.
- `GlobalTheory.T.short_vectors_span_cusp_lattice_alt` (`ShortVectorsSpanCuspLattice.lean:135-136`; **STATEMENT-READ**), `GlobalTheory.T.short_path_weight_bound_alt` (`ShortVectorWeightBound.lean:118-119`; **STATEMENT-READ**), and `GlobalTheory.HSShortRun.hsClaim_short_alt_alt` (`ExistsDegreeParametersBound.lean:34-70`; **PROOF-READ**): produces short spanning bases along `wt(s)` and assembles the existential claim parameters in `L2`.
- `GlobalTheory.TwistRank.flat_twist_rank_eq` (`TwistedFlatBundleRanks.lean:27-78`; **PROOF-READ**), `GlobalTheory.TwistDeg.degree_twist_ge` (`TwistedBundleDegreeLowerBound.lean:19-63`; **PROOF-READ**), `GlobalTheory.T.weight_parameter_strict_antitone_alt` (`WeightsAtPointStatement.lean:19-20`; **PROOF-READ**), and `GlobalTheory.T.covering_domain_lattice_regularity` (`CoveringDomainLatticeRegularity.lean:91-92`; **STATEMENT-READ**): weight-run shift $u_M = \mathrm{wt}(T) + \widetilde{w}$, goodness preservation, and multiplication by nowhere-vanishing flat sections (`P9.S7.R15`) preserving rank and bounding degree shift by $C_p z_{\mathrm{base}}^2$ ($C_p = 120$).
- `GlobalTheory.hilbertSamuel_ALogA_le` (`HilbertSamuelALogALe.lean:5-56`; **PROOF-READ**), `GlobalTheory.CovNum.deg_lower_of_claim` (`HilbertSamuelDegreeRatioLowerBoundRearranged.lean:34-76`; **PROOF-READ**), and `GlobalTheory.CovHSNum.deg_bound_of_claim_numbers` (`DegBoundOfClaimNumbers.lean:9-130`; **PROOF-READ**): elementary algebraic expansion of `HSClaimS 26` and numerical term-by-term bounds showing $\alpha_{\mathrm{HS}}\log\alpha_{\mathrm{HS}} \le 6000 b$ and remainder $\le 4000 b$.

---

## Ledger entries
None. All real mathematical arguments across `P9.S9.R08`, `P9.S9.R09`, and `P9.S9.R09a` (together with helper lemmas `P9.S9.R08.L1`–`L4` and `P9.S9.R09a.L1`–`L4`) are reconstructed in `P9_S9_b.tex`.


---

## REVIEW RESPONSES
- **Refereed and repaired against Lean source** (`P9_S9_b.review.md`), pre-repair tallies: `0` blockers, `10` majors, `1` minor (`5` `WRONG`, `6` `DEVIATION`).
- **`P9.S9.R08.L1`**: Added missing `PointConditions'`, `RecTied`, and `HostNum ... 3` clauses (`1 \le \log\log x`, `[E:\Q] = 2f`, `\log n_V \le \Lx`, `\log d \le \Lx`, `\gcd(15, g_0 g_1) = 1`), removed spurious `\eps < 1/52` restriction, noted the $r=0$ vs $r\ge 1$ branch in (iv), harmonised $\Lambda^{\mathrm{type}}_j \to \Lambda_{\mathrm{type},j}$, and renamed $c(\gamma) \to c_\gamma$.
- **`P9.S9.R08.L2`**: Replaced undefined "Whittaker datum on $\mathcal G_p$ compatible with $H_0, H_1$" and unused $\psi$ with arbitrary $P_b, H_0, H_1 \le \mathcal G_p$ and $\lambda \colon P_b \to \C^\times$; declared $e_0, B_0, B_1 \in \C[\mathcal G_p]$ cleanly (avoiding clash with scale $b$); clarified direct product $\iota(\mathcal G_p) \times \ker\pi$ and commutation of $\iota(B_\alpha)$ with $\tilde p$; moved `bad_part_le_locShare` and `one_sub_goodTypeIdempotent_eq_badTupleSums` to `P9.S9.R08`.
- **`P9.S9.R08.L3`**: Added `PublishedHodgeBundleTheorems`, Green's cuspidal parametrisation (\cref{res:A.7.3}), $0 < \eps \le \frac{1}{52}$, $\clsA_{\mathrm{hyp}}$ closedness, and exact quantifier order (fixing $\psi_0^{(\alpha)}$ as existentially supplied and defining $\operatorname{wt}_\alpha$ explicitly). Corrected the false proof claims: $\operatorname{wt}_\alpha(e_U^{(\alpha)}, h)$ vanishes off monic degree-$r$ polynomials with $h(0)\neq 0$, sums to $1$ over *all* monic degree-$r$ polynomials, and equals $\prod_{Q \mid h}(g_\alpha^{\deg Q}-1)^{-1}$ on squarefree $h$ with $h(0) \neq 0$; replaced false $f \le x^2$ with $x^2 \le f \le x^6$, $m \le x^6$, $100 \le r \le 2k \le x^6$.
- **`P9.S9.R08.L4`**: Defined $V := \C \otimes_{F_Y} V_Y(\kappa_j)$ in (b); defined Whittaker datum $(P_b, \lambda, \psi)$ and half-subgroups $H_0, H_1$; added required ambient hypotheses and closedness quantifier; put `GlobalTheory.T.deformation_class_has_representative_alt` first on `\Lean` (covering full definite (a), alongside `cover_type_lattice_comparison_alt` and `regular_embeddings_cover_bad_embedding_locus_alt` for (b)). Corrected the inverted proof description of $\widetilde{H}_\alpha$ (`IsHalf`: upper-unitriangular at $g_{1-\alpha}$, unrestricted at $g_\alpha$) and clarified the two regular cusp forms $F_{\mathrm{reg}}^{(0)}, F_{\mathrm{reg}}^{(1)}$ in `embReg_deep`.
- **`P9.S9.R08`**: Added all 15 ambient classical/internal hypotheses and closedness quantifier on $\clsA_{\mathrm{hyp}}$; moved `bad_part_le_locShare` and `one_sub_goodTypeIdempotent_eq_badTupleSums` here; harmonised notation ($\Lambda_{\mathrm{type},j}, \Lambda_{\mathrm{bad},j}, B_0, B_1$).
- **`P9.S9.R09`**: Added `PublishedHodgeBundleTheorems`, `GramCondition`, and `MeasureCondition` plus closedness quantifier; replaced $f_{\mathrm{core}}$ with $f = [E:\Q]/2$ inside $w, s_{\mathrm{anch}}, \log K_{\sup}, \lambda_{\sup}$; replaced broken Step 1 "image of evaluation map" claim with the exact $L^2(\mu_{Q_1})$ orthonormal-basis Bergman-trace argument (`GlobalTheory.Bergman.finite_and_finrank_le_of_pointwise`, **PROOF-READ**); made $\lambda_{\sup}$ bound explicit and replaced `absA` / `t_{\mathrm{wt}}` cleanly; fixed `\norm{\iota(F)}_{R,\sigma}` and `C_m \to C_M`; corrected false intermediate inequality `\err \le x^{A_h} b` to `\err \le x^{A_h+1} b` (`GlobalTheory.CovTop.LamAll.unitE_le`, **PROOF-READ**) and $1+2C_M \le x^{\ceil{2C_M}}$ (`GlobalTheory.CovTop.LamAll.le_rpow_of_add`, **PROOF-READ**).
- **`P9.S9.R09a.L1`–`L4` & `P9.S9.R09a`**: Unfolded `WtBig` explicitly; replaced reused scalar $\kappa_j$ with $\Pi_\kappa := \sum_{\tau,\ell} \abs{\kappa_{j,\tau,\ell}}$; aligned `L1` and `L2` parameterisations with `hilbertSamuel_estimate_at_level` and `exists_degree_parameters_bound_alt_alt` (removing false $J_{\mathrm{HS}} \ge 1$ and self-contradictory `:=` clause in `L2`); added missing $\delta_Z \ge 1$, $r_Z > 0$, $\Pi_\kappa \ge 0$ in `L4`; fixed wrong sign in `L3` proof ($u_M = \mathrm{wt}(T) + \widetilde{w}$ via `GlobalTheory.T.weight_parameter_strict_antitone_alt`, **PROOF-READ**); replaced forbidden Lean identifiers (`GeoHyp`, `arithmeticHilbertSamuelBound`, `HSClaimS 26`, `parWt`, `fieldSz`) and reserved letter clash $o \to \mathfrak{o}$; added all required ambient hypotheses to `L1`, `L2`, `L3`, and `R09a`; verified `GlobalTheory.T.covering_domain_lattice_regularity` (**STATEMENT-READ**) for `R09a`.

- **Post-repair build**: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P9_S9_b.tex" --name P9_S9_b` succeeded (`exit code 0`), `15 pages`, `undefined control sequences: 0`, `multiply defined labels: 0`, `overfull boxes > 10pt: 0 (max 0pt)`, `undefined references (expected for other sections): 79`; all 95 unique `\Lean` / `\LeanRef` targets verified against Lean via `rhq.py sig` (`0` missing).
