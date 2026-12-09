# P9_S9_a evidence (chunk P9_S9_a, units P9.S9.R04 to P9.S9.R10b)

Output: `E:/Riemann Hypothesis/paper/tex/sections/P9_S9_a.tex` (body only; chunk 1 of 4 of Part IX, section 9 "The covolume bound", with `\section{The covolume bound}` and one introductory paragraph plus standing conventions).
Build: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P9_S9_a.tex" --name P9_S9_a` -> `OK` (`pages=18`, `0` undefined control sequences, `0` multiply defined labels, `50` expected external undefined references, `5` overfull boxes `> 10pt`, max `32pt`). All external references point to Part I, Part III, Part V, Part IX (sections 4--8), and Appendix A labels outside this chunk; every `\cref` target was verified against `blueprint/results_part*.jsonl` and `blueprint.md` (Appendix A) with `0` missing targets and `0` forward references inside `P9_S9_a.tex`.

Evidence key: **PROOF-READ** = Lean proof body read directly (either in full or over the indicated line ranges); **STATEMENT-READ** = Lean signature and definitions read, proof body not read or only partly read; **INFERRED** = inferred without reading.

## Added results (split from `P9.S9.R04` as required; placed before `R04`)
- `res:P9.S9.R04.L1` CM eigenlattice degree difference and flat-line degree in the definite case (`cmObject_definite_lieEigenLattice_degree_difference`, `frameDeg_def`, `nonempty_flatSec`, `degLie_eq_neg_deg_flat`, `degLie_eq_neg_flatDegVal_at_last_index`, `flatExistsAt_last_index_of_fnAlgClosed`).
- `res:P9.S9.R04.L2` Fibre slope bound at a rational point in the definite case (`definiteCase_cuspForm_fibre_slope_ge_bound`, `slope_dualWeylFibreLattice_ge`, `ThetaDeg.main`, `dualWeyl_gramDeterminant_le_dim_pow_dim`).
- `res:P9.S9.R04.L3` Orbit-level descent to the eigenspace lattice and free action (`eigenlattice_slope_lower_bound_definite_case`, `exists_finite_group_actLev_char`, `OrbitGeo.slope_eig`, `free_action_framedPoints_of_unipotent_mod_two_primes`).

## P9.S9.R04 (Defect bound in the definite case $j=m$; Origin F, Ready C, Split REQUIRED)
- **PROOF-READ**:
  - `GlobalTheory.CovTop.DefCore.defect_bound_of_connected_alt` (`DefectBoundOfConnected.lean:21-31`), `GlobalTheory.CovTop.DefCore.lifts_two_mul_defBound_sub_unitE_le_muCore` (`DefectBoundOfConnected.lean:32-54`), `GlobalTheory.T.two_mul_defBound_sub_le_muCore_of_gramAt` (`DefectBoundOfConnected.lean:63-64`)
  - `GlobalTheory.CoreDesc.fnAlgClosed_core_alt` (`FnAlgClosedCore.lean:13-23`), `GlobalTheory.CoreDesc.isDefined_of_not_functionField_algClosed_alt` (`IsDefinedOfNotFunctionFieldAlgClosed.lean:14-18`)
  - `GlobalTheory.CovTop.DefLow.covering_low_defect_alt` and `GlobalTheory.T.lowDef_of_gram_of_anchor` (`CoveringLowDefectBound.lean:17-54`)
  - `GlobalTheory.DefCore.defCase_core_alt` (`DefCaseCore.lean:12-30`), `GlobalTheory.DefCoreLie.degLie_core_alt` (`DegLieCore.lean:16-30`), `GlobalTheory.DefFlat.flatExistsAt_core_alt` (`FlatExistsAtCore.lean:14-23`), `GlobalTheory.DefEig.exists_finite_group_lev_char_slope` (`EigSlopeLe.lean:40-90`)
  - `GlobalTheory.FlatCore.CMDiff0.cmDiff_definite` (`CmObjectDefiniteLieEigenLatticeDegreeDifference.lean:21-147`)
  - `GlobalTheory.DefCoreLie.frameDeg_def` (`ComponentPointLastIndex.lean:23-42`), `GlobalTheory.PtDeg.lineDeg_eq_deg_eigLat_sub` (`FlatLineDegreeEqEigenLatticeDegreeSub.lean:20-38`)
  - `GlobalTheory.DefFibre.fibreAt_defCase` (`DefiniteCaseCuspFormFibreSlopeGeBound.lean:42-148`)
  - `GlobalTheory.DefPt.OrbitGeo.slope_eig` (`LevelMoveEigenlatticeSlopeDefinite.lean:229-312`)
  - `GlobalTheory.DefPt.ReadsPt.exists_linearMap_reads` (`ExistsInjectiveDualWeylTensorCuspFormsRationalPo.lean:231-249`), `GlobalTheory.DefPt.IntNorm.integral_and_norm_le` (`IntegralCoordinatesFormsAndFibreNormBound.lean:269-285`), `GlobalTheory.DefPt.degLie_eq_neg_deg_flat` (`DegreeDualDetLieEqNegFlatSectionDegree.lean:14-37`)
  - `GlobalTheory.DefPt.ThetaDeg.lineDeg_le` (`ThetaLineDegreeGeHalfDetLieDefinitePoint.lean:261-309`), `GlobalTheory.DefPt.ThetaDeg.main` (`ThetaLineDegreeGeHalfDetLieDefinitePoint.lean:315-352`)
  - `GlobalTheory.LocMatSlope.slope_sq_locLat` (`LatticeSlopeSqLocalMatricesEqDeterminants.lean:1-279`)
  - `GlobalTheory.FibSlope.log_det_onMat_le` (`SlopeDualWeylFibreLatticeGe.lean:138-147`), `GlobalTheory.FibSlope.slope_fibre_ge` (`SlopeDualWeylFibreLatticeGe.lean:148-203`)
  - `GlobalTheory.DefArith.sum_laOf_eq`, `GlobalTheory.DefArith.two_defBound_ge` (`TwoDefiniteBoundGeAnchoredMainTermSubCrudeErrors.lean:12-98`)
  - `GlobalTheory.CovTop.DefSizes.spread_le`, `logDim_le`, `abs_lrd_le`, `sizes_at` (`WeightDimensionLogBound.lean:82-158, 171-241`), `GlobalTheory.CovTop.DefSizes.parameters_scale_rank_gap_bounds` (`ParametersScaleRankGapBounds.lean:24-41`)
  - `GlobalTheory.FlatCM.HomLat.lat_fg` (`CmLinearHomCoordinateLatticeFg.lean:15-61`), `GlobalTheory.FlatCM.HomLat.mem_lat_of_dual` (`MemCmCoordinateLatticeOfIntegralGramPairing.lean:15-61`), `GlobalTheory.FlatCM.ImageDeg.deg_images` (`DegreeImagesEigenLinesCmUnitaryShimuraObject.lean:122-162`)
  - `GlobalTheory.FlatCore.exists_cmPt_on_comp` (`ExistsCmGoodReductionPointOnComponent.lean:54-115`), `GlobalTheory.FlatLine.Definite.nonempty_flatSec` (`FlatSecInhabited.lean:31-103`)
  - `GlobalTheory.CovTop.WtShape.wtN_z` (`WtNZ.lean:17-28`), `GlobalTheory.DefFree.free_base_alt` (`FreeBase.lean:14-36`), `GlobalTheory.T.free_action_framedPoints_of_unipotent_mod_two_primes` (`FreeActionFramedPointsOfUnipotentModTwoPrimes.lean:48-101`)
- **STATEMENT-READ**:
  - Wrapper `*Statement.lean` declarations for `cmObject_definite_lieEigenLattice_degree_difference`, `degLie_eq_neg_flatDegVal_at_last_index`, `flatExistsAt_last_index_of_fnAlgClosed`, `finite_nonempty_components_and_dict_mem_dom`, `exists_finite_group_actLev_char`, `eigenlattice_slope_lower_bound_definite_case`, `definiteCase_cuspForm_fibre_slope_ge_bound`, `cmLinearHomCoordinateLattice_fg`, `mem_cmCoordinateLattice_of_integral_gramPairing`, `two_definiteBound_ge_anchoredMainTerm_sub_crude_errors`, `weight_dimension_log_bound'`, `flatLineDegree_eq_eigenLattice_degree_sub`, `degree_dualDetLie_eq_neg_flatSection_degree`, `dualWeyl_gramDeterminant_le_dim_pow_dim`, `slope_dualWeylFibreLattice_ge`, `latticeSlopeSq_localMatrices_eq_determinants` (inner proof `PROOF-READ`)
  - Supporting definitions and helper statements: `GlobalTheory.CM.CMObj`, `PAT`, `GlobalTheory.FlatCore.Laws`, `GlobalTheory.IndefiniteRowSideFullHecke.EigenvectorLieDegree.IsHostField`, `GlobalTheory.DefPt.defBound`, `FibreAt`, `DefCase`, `PtData`, `GlobalTheory.CovTop.WtNum`, `AnchorAt`, `unitE`, `muCore`, `laOf`, `anchor`, `GlobalTheory.WeylDimBound.dim_weyl_dual_bound` (`DualWeylDimFormulaDualityBound.lean:92-101`), `GlobalTheory.freeOrbit_projector_eigen` (`FreeOrbitProjectorEigen.lean:9-90`), `GlobalTheory.KeyFamClosing.keyFam_one` (`KeyFamOne.lean:12-14`), `GlobalTheory.FinalJoin.FieldAlg.fnAlgClosed_of_pins` (`FunctionFieldAlgClosedLevel.lean:25-39`).
- **Route**: Split as required into `R04.L1` (self-dual CM Hom-lattice degree identity + Serre-tensor Chowla--Selberg on CM elliptic curves -> definite Lie eigenlattice degree difference and flat-section existence/degree), `R04.L2` (semistandard dual Weyl tensor representation at a rational point + Hadamard unitary change-of-basis bound + Moret-Bailly key formula for $\deg_{\mathrm{th},P}$ -> fibre slope lower bound), `R04.L3` (idempotent orbit decomposition for free finite level-group actions -> eigenspace slope lower bound + unipotent CRT mod two primes for $P$ at $j=m$), and `R04` (part~(i): function-field connectedness from core pins $M=g_0 g_1>0, A=1$ killing the disconnected branch with $C_0=0$; part~(ii): exact sum unfolding + triangle inequality + $\log(2\pi)>0$; part~(iii): Weyl dimension bound + parameter size estimates giving $35\,\err$ and combining with anchor estimate via closed-property calculus).
- **Disagreements**: In `results_part9.jsonl`, `GlobalTheory.CovTop.DefLow.covering_low_defect_alt` / `GlobalTheory.T.lowDef_of_gram_of_anchor` was listed among the `lean_roots` of `P9.S9.R06`, whereas mathematically and in `CoveringLowDefectBound.lean` it is the anchored low-defect bound (part~(iii) of `P9.S9.R04`). It is therefore proved in `P9.S9.R04`(iii). Also `(p.κ i).n = D.R.nV` in `WtNum.cols` without assuming `n_V = r + t`, so `n := n_V` is printed directly.
- **STATEMENT PASS (Ready C)**: Unfolded `CMObj`, `FlatCore.Laws`, `LiftsCondition` (closedness on $\cls_{\mathrm{hyp}}$), `FnAlgClosed` (geometrically connected function-field components), `flatDegVal` ($-\frac{p}{2}\log\Om$), `defBound` ($\delta_{\mathrm{def}}$), `GramAt` (Gram-frame condition on $S_{\mathrm{cusp}}(\mathrm{Sh}_m,\kappa_m)$), `AnchorCondition`, `LowDefectCondition`, `WtNum`, `HostNum`, `dat`, and `unitE` ($\err$). Zero Lean identifiers appear in the printed statements or prose. PASS.
- **Results used not in blueprint `deps`**: `P1.S5.R09` (host datum), `P3.S1.R01`--`R02`, `P3.S1.R16` (framed Hermitian lattices and Gram formula), `P3.S4.R03`, `P3.S4.R09`--`R11` (working class $\cls_{\mathrm{hyp}}$ and closed properties), `P5.S1.R13`, `P5.S1.R20` (Steinitz index ideal and CM Chowla--Selberg), `P5.S2.R10`--`R11` (dual Weyl modules and bideterminant basis), `P9.S4.R01`, `P9.S6.R01`, `P9.S7.R15` (CM Hodge families, unitary PEL laws, flat-section degree comparisons), and Appendix A entries `A.3.6`, `A.8.5`, `A.8.8`, `A.9.1`, `A.9.3`, `A.9.5`--`A.9.7`, `A.10.6`.
- **Delegated**: pointers 1--11 below.

## P9.S9.R06 (From the lift lattice to the good lattice (Gram, Rec); Origin F, Ready A)
- **PROOF-READ**:
  - `GlobalTheory.CovTop.GramPt.hasGram_of_unif` (`RowNormHasGram.lean:25-37`), `GlobalTheory.CovTop.GoodWCore.goodW_core` (`RowGoodWeightDictionary.lean:24-83`)
  - `GlobalTheory.CovTop.latAll_fg_at_alt` (`LatAllFgAt.lean:15-31`), `GlobalTheory.CovTop.good_lattice_ne_bot_at_point` (`LatGoodNeBotAt.lean:12-25`)
  - `GlobalTheory.CovTop.recAt_of_gramAt_alt` (`RecAtOfGramAt.lean:17-46`)
  - `GlobalTheory.FrameRead.frames_read` (`LiftFormsFramesMajorantNormEqPetersson.lean:21-67`)
  - `GlobalTheory.CovolCore.lcv_div_le_neg_slope_sq` (`CovolumePerRankLeNegSlopeScaled.lean:58-137`)
- **STATEMENT-READ**:
  - `GlobalTheory.CovTop.GramAt`, `GlobalTheory.CovTop.RecAt` (`CovolXOfCovol.lean:53-60`), `GlobalTheory.CovTop.GramCondition`, `GlobalTheory.CovTop.LiftRecursive` (`LiftLambdaBound.lean:33-34`)
  - `GlobalTheory.CovTop.covering_gram_matrix_of_local_traces_alt` (`CoveringGramMatrixOfLocalTraces.lean:17-20`), `GlobalTheory.T.liftForms_frames_majorantNorm_eq_petersson`, `GlobalTheory.T.covolumePerRank_le_neg_slope_scaled`.
- **Route**: Part~(i) constructs the Gram frame for $\norm{\cdot}_R$ from unramified Hilbert-space embeddings, obtains finite generation of $\Lambda_{\mathrm{all}}$ and non-vanishing of $\Lambda_{\mathrm{good}}$ from $M_K$ and primitive row non-degeneracy, and builds the core Petersson Gram frame on $S_{\mathrm{cusp}}(\mathrm{Sh}_j,\kappa_j)$ via $L^2$-uniformisation scaling. Part~(ii) scales $X_{W,v}$ by $s=n_P^{-1/2}\in(0,1]$ to match $\norm{\cdot}_R$ and applies \cref{res:P3.S1.R02}(c) and (a).
- **Disagreements**: `covering_low_defect_alt` was removed from `R06` to `R04`(iii) as noted above.
- **STATEMENT PASS**: Unfolded `GramAt` and `RecAt` into explicit Hermitian Gram frame, finite generation, non-vanishing, core goodness, and $\lcv(X_W,M_j)/D_j\le -\slope(\norm{\cdot}_R,\Lambda_{\mathrm{good}})$ assertions. PASS.
- **Results used not in blueprint `deps`**: `P3.S1.R01`--`R02`, `P3.S4.R11`, `P5.S3.R14`, `P9.S8.R01`.
- **Delegated**: pointers 12--14 below.

## P9.S9.R10 (Type lattice versus core lattice (Meas, Rat); Origin F, Ready B)
- **PROOF-READ**:
  - `GlobalTheory.LevGeo.adelicProb_mul_volFund` (`AdelicProbabilityEqNormalisedFundamentalSets.lean:18-87`)
  - `GlobalTheory.CovTop.MeasUp.sizes_two` (`LogRatioUpperBound.lean:129-165`), `GlobalTheory.CovTop.MeasUp.ratAt_pos_le` (`LogRatioUpperBound.lean:166-216`)
  - `GlobalTheory.CovTop.MeasLow.nef_share_lower_bound_alt` (`CovolumeLowerBoundOfCover.lean:21-54`)
  - `GlobalTheory.CovTop.MeasRd.measAt_of` (`MeasAtOf.lean:28-47`), `GlobalTheory.CovTop.MeasRd.covering_measure_reduction_alt` (`CoveringMeasureReductionBound.lean:18-27`)
  - `GlobalTheory.CovTop.MeasRd.exactAt_of_rows_alt` (`ExactAtOfRows.lean:21-103`), `GlobalTheory.CoreSlope.coreLe_of_gram_meas_rat_alt` (`CoreLeOfGramMeasRat.lean:16-24`), `GlobalTheory.CoreSlope.coreAt_of` (`CoveringLeFromMeasure.lean:23-86`)
  - `GlobalTheory.CovTop.chi_mul_psi_inv_mem_core_alt` (`ChiMulPsiInvMemCore.lean:15-72`)
  - `GlobalTheory.SlopeExt.slope_sq_sub_le_slope_sq_span` (`SlopeSqSubLeSlopeSqSpan.lean:250-341`), `GlobalTheory.span_inf_span_eq_span_inf_of_rational` (`LatticeSpanInfRationalSubspaceIntegersExt.lean:6-76`)
- **STATEMENT-READ**:
  - `GlobalTheory.CovTop.MeasAt`, `RatAt`, `CoreAt` (`CovolXOfCovol.lean:81-95`), `OneMeasureSizes.OneMeasure`, `ratio`, `dimAt`, `ExactRatio`, `RatioBound` (`OneMeasureSizes.lean:15-97`), `Formalism.IndefR.Mult.dimK` (`ScalarOnPartsFull.lean:48-50`)
  - `GlobalTheory.CovTop.covering_rational_of_local_traces_alt`, `GlobalTheory.T.exactAt_of_oneMeasure`, `GlobalTheory.CovTop.rho_mem_WK` (`RationalCoverBound.lean:17-27`), `GlobalTheory.T.chi_mul_psi_inv_mem_range_algebraMap` (`ChiMulPsiInvMemCoreStatement.lean:11-12`; inner proof `PROOF-READ`), `GlobalTheory.T.rational_matrix_eigenspace_image_spanned_rational`, `GlobalTheory.T.exists_semilinear_emb_supLattice_onto_realisation`.
- **Route**: Part~(i) combines the adelic/fundamental-set probability integral identity with `OneMeasure`, bounding $\log C_{\mathrm{vol}}$ above by $244\,\err$ (at scale $2\Lx$) and below by $-(6C_T+3)\,\err$ (from `tamagawa_pairs_product` and $d_{K,j}(\tau)\ge 1$), setting $c_\sigma=\sqrt{C_{\mathrm{vol}}}$ and $C_M=(244+6C_T+3)/2$. Part~(ii) uses $J_0$-stability of $W_K$ and $F_c$-rationality of the character values to apply scalar extension for joint matrix eigenspaces and trace-dual projection on $\LL/F_c$. Part~(iii) transports a basis of $\Lambda_{\mathrm{type},K}$ through $\iota_{\mathrm{fw}}$ and compares Gram determinants and lattice heights via \cref{res:P3.S1.R16}(d) and \cref{res:P3.S1.R02}(a).
- **Disagreements**: None in substance; note `OneMeasure`, `dimAt`, and `ratAt` were unfolded directly from `OneMeasureSizes.lean` and `CovolumeLowerBoundOfCover.lean`.
- **STATEMENT PASS**: Unfolded `MeasAt`, `RatAt`, `CoreAt`, `OneMeasure`, and `dimAt` ($d_{K,j}(\tau)$). PASS.
- **Results used not in blueprint `deps`**: `P3.S1.R02`, `P3.S1.R16`, `P3.S4.R10`--`R11`, `P5.S3.R14`, `P9.S8.R01`, `A.4.3`, `A.8.6`, `A.9.6`.
- **Delegated**: pointers 15--20 below.

## P9.S9.R10b (Injectivity and descent of pull-backs of cusp forms along level covers; slopes under coefficient-field extension; Origin F, Ready C)
- **PROOF-READ**:
  - `GlobalTheory.LevModel.levCover_model` (`LevelCoverComplexModelsComponentsIsometriesDegre.lean:13-25`), `GlobalTheory.LevModel.over_comp` (`LevelCoverComponentOverBaseRationalIsometry.lean:104-201`), `GlobalTheory.LevModel.conj_arithGroup_le` (`ConjCoverArithmeticGroupLeFiniteIndex.lean:21-39`), `GlobalTheory.LevModel.cover_degree_const` (`LevelCoverComponentIndexSumEqConst.lean:13-49`)
  - `GlobalTheory.LevRingDesc.levRing_descent` and `span_integral_descent` (`LevelCoverCuspFormPullbackInjectiveDescent.lean:123-296`)
  - `GlobalTheory.LawsFieldChange.laws_fieldChange` (`ModuliLawsCoefficientFieldChange.lean:47-80`), `GlobalTheory.CoverPull.cusp_pullback_existsUnique` (`ExistsUniqueCuspFormPullbackGoodCover.lean:12-36`)
  - `GlobalTheory.CoreRing.slope_sq_latOver_sub_le` (`CuspFormLatticeSlopeSqGoodCoverLeCore.lean:18-129`)
  - `GlobalTheory.SlopeDifferent.slope_sq_sub_le_of_different_smul` (`SlopeSqSubLeOfDifferentSmul.lean:1-199`)
  - `GlobalTheory.span_rational_le_span_and_different_smul_le` (`GaloisStableLatticeRationalSpanInclusions.lean:12-52`)
- **STATEMENT-READ**:
  - `GlobalTheory.T.levelCover_complexModels_components_isometries_degree`, `GlobalTheory.T.levelCover_cuspForm_pullback_injective_descent`, `GlobalTheory.T.cuspFormLattice_slope_sq_goodCover_le_core`, `GlobalTheory.T.existsUnique_cuspForm_pullback_goodCover`
  - `GlobalTheory.CoverSec.section_pullback_existsUnique`, `GlobalTheory.CoverInt.pull_intAt_iff`, `GlobalTheory.T.cuspForm_iff_levelCover_pullback`, `GlobalTheory.T.peterssonNorm_eq_of_levelCover_pullback`, `GlobalTheory.T.section_constant_on_fibres_descends`.
- **Route**: Part~(a) lifts framed points over $k_2$ to produce rational isometries $\delta_{k_2}\in\GL_r(E)$, finite-index conjugated subgroups $\delta_{k_2}\Gamma_{2,k_2}\delta_{k_2}^{-1}\subseteq\Gamma_{\pi(k_2)}$, constant fibre-degree sum $N$, and unit gauge shifts $t_{k_2}^n$. Part~(b) builds $\pi^*$ from unique pull-backs over $c'$, checks Petersson isometry via the weighted sum of indices equalling $N$, checks fibre-constant descent, and applies Galois trace duality for $\mathfrak D_{\cO_{F_{c_2}}/\Z}$ to $\Gal(F_{c_2}/F_c)$-stable integral lattices. Part~(c) handles $\{0\}$ via $\slope(\{0\}) = -\log 2 + \frac{\log\abs{d_{\mathbb K}}}{[\mathbb K:\Q]}$ and otherwise compares $\operatorname{ht}(\Lambda_{\mathrm{over}}(Y,S))$ with $\operatorname{ht}(\Lambda_{\mathrm{core}}(S))^{[F_Y:F_c]}$ using $\mathfrak D_{\cO_{F_Y}/\Z}\Lambda_{\mathrm{over}}(Y,S)\subseteq L'$ and \cref{res:P3.S1.R04}(a), \cref{res:P3.S1.R16}(d), \cref{res:P3.S1.R02}(a).
- **Disagreements**: In `results_part9.jsonl`, `P9.S9.R10b` carries `[Origin R | Mode reduce | Evidence SR | Ready C | RefCheck pending]`. Per W4, since the formalization proves all four Lean roots directly in full (`LevModel.levCover_model`, `LevRingDesc.levRing_descent`, `CoreRing.slope_sq_latOver_sub_le`, `SlopeDifferent.slope_sq_sub_le_of_different_smul`) from the deep-cover axioms (\cref{res:P9.S8.R01}), Galois trace duality, and lattice height/index estimates without any classical reduction target, `P9.S9.R10b` is written with `\Origin{F}` and proved in full.
- **STATEMENT PASS (Ready C)**: Unfolded `DeltaDat`, `IsLev`, `GoodW`, `LawsJ`, `Dom a n`, `l.A = 1`, `rdU` (renamed `\mathrm{read}` to avoid clash with `\rd_E`), and `Y.Pull` into standard mathematical language; also avoided reusing `m` by writing `m_0` in part~(b)(v). PASS.
- **Results used not in blueprint `deps`**: `P3.S1.R02`, `P3.S1.R04`, `P3.S1.R16`, `P9.S8.R01`.
- **Delegated**: pointers 21--22 below.

## DELEGATED TO THE FORMALIZATION (22 `\LeanRef` pointers; 22 distinct declarations)
1. `GlobalTheory.T.cmLinearHomCoordinateLattice_fg` (`R04.L1`; **PROOF-READ** via `GlobalTheory.FlatCM.HomLat.lat_fg`): routine adjugate clearing $\overline{\det(g_P)}\,c\in\cO_E^p$ embedding $\Lambda$ into a finitely generated $\cO_E$-module.
2. `GlobalTheory.T.mem_cmCoordinateLattice_of_integral_gramPairing` (`R04.L1`; **PROOF-READ** via `GlobalTheory.FlatCM.HomLat.mem_lat_of_dual`): routine denominator clearing, $N$-torsion Weil-pairing verification, and complex-torus division descent.
3. `GlobalTheory.DefPt.degLie_eq_neg_deg_flat` (`R04.L1`; **PROOF-READ**): routine place-by-place comparison of valuations and frame determinants between a flat section $s$ and a rational framed point $P$ together with the product formula.
4. `GlobalTheory.DefPt.IntNorm.integral_and_norm_le` (`R04.L2`; **PROOF-READ**): routine local-valuation integrality check and Cauchy--Schwarz frame norm inequality on orthonormal frames.
5. `GlobalTheory.T.latticeSlopeSq_localMatrices_eq_determinants` (`R04.L2`; **PROOF-READ** via `GlobalTheory.LocMatSlope.slope_sq_locLat`): routine denominator clearing $\vartheta\cO_{F_c}^\iota\subseteq L$, local-basis index evaluation at finite places, Gram-determinant computation (\cref{res:P3.S1.R16}(d)), and product-formula cancellation identifying $\frac{1}{2}\slope$ with $\deg_{\det}(A,Y)/\abs{\iota}$.
6. `GlobalTheory.KeyFamClosing.keyFam_one` (`R04.L2`; **STATEMENT-READ**): trivial $1$-valued key-family instance fed into Moret-Bailly's key formula.
7. `GlobalTheory.T.degree_dualDetLie_eq_neg_flatSection_degree` (`R04.L2`; **STATEMENT-READ**; inner `degLie_eq_neg_deg_flat` **PROOF-READ**): routine algebraic unfolding equating $\deg_{\mathrm{Lie},P}(\tau)$ with $-\deg_{\mathrm{ad}}(s)$.
8. `GlobalTheory.freeOrbit_projector_eigen` (`R04.L3`; **STATEMENT-READ**): elementary finite group action orbit-representative decomposition of $\chi$-eigenvectors along component idempotents.
9. `GlobalTheory.T.finite_nonempty_components_and_dict_mem_dom` (`R04`; **PROOF-READ** via `GlobalTheory.DefCore.defCase_core_alt`): routine unpacking of the core moduli record at $j=m$ (fin/nonempty components, definite signature, dictionary image in flag domains).
10. `GlobalTheory.DefArith.sum_laOf_eq` (`R04`; **PROOF-READ**): routine finite-sum unfolding $\sum_{i=1}^p \lambda_{\tau,i} = \abs{\lambda^0_\tau} + pn/2$.
11. `GlobalTheory.CovTop.DefSizes.sizes_at` (`R04`; **PROOF-READ**): numeric parameter-hierarchy bookkeeping giving the explicit bound constant $35\,\err$.
12. `GlobalTheory.CovTop.GramPt.hasGram_of_unif` (`R06`; **PROOF-READ**): extracting a Hermitian Gram frame from finite-dimensional Hilbert-space realisation embeddings at infinite places.
13. `GlobalTheory.CovTop.latAll_fg_at_alt` (`R06`; **PROOF-READ**): finite generation of $\Lambda_{\mathrm{all}}$ from the finite generating set $M_K$.
14. `GlobalTheory.CovTop.good_lattice_ne_bot_at_point` (`R06`; **PROOF-READ**): non-vanishing of $\Lambda_{\mathrm{good}}$ from non-degeneracy of the primitive row lattice.
15. `GlobalTheory.CovTop.MeasUp.sizes_two` (`R10`; **PROOF-READ**): numeric bookkeeping verifying `OneMeasureSizes.Sizes` at scale $2\Lx$.
16. `GlobalTheory.CovTop.MeasRd.measAt_of` (`R10`; **PROOF-READ**): routine algebraic assembly setting $c_\sigma = \sqrt{C_{\mathrm{vol}}}$ and $C_M = (244 + 6C_T + 3)/2$.
17. `GlobalTheory.CovTop.rho_mem_WK` (`R10`; **STATEMENT-READ**): routine verification that the level action $\rho(u)$ preserves the $F_c$-rational subspace $W_K$ at row-trace points.
18. `GlobalTheory.T.chi_mul_psi_inv_mem_range_algebraMap` (`R10`; **PROOF-READ** via `GlobalTheory.CovTop.chi_mul_psi_inv_mem_core_alt`): routine verification that the twisted character values $(\chi\psi^{-1})(u)$ lie in $F_c$.
19. `GlobalTheory.T.rational_matrix_eigenspace_image_spanned_rational` (`R10`; **STATEMENT-READ**): elementary linear algebra showing joint eigenspaces of $F_c$-matrices over $\LL$ are spanned by $F_c$-rational eigenvectors.
20. `GlobalTheory.T.lattice_span_inf_rational_subspace_integers_ext` (`R10`; **PROOF-READ** via `span_inf_span_eq_span_inf_of_rational`): routine trace-dual basis identity $\OL M \cap \LL W_{\mathrm{type}} = \OL(M\cap W_{\mathrm{type}})$.
21. `GlobalTheory.LawsFieldChange.laws_fieldChange` (`R10b`; **PROOF-READ**): routine base-change invariance of moduli laws and Petersson norms along $F_c\subseteq F_{c'}$.
22. `GlobalTheory.CoverPull.cusp_pullback_existsUnique` (`R10b`; **PROOF-READ**): routine uniqueness and existence verification for cusp-form pull-backs along a good deep cover $Y$.

## Ledger (real arguments not reconstructed)
None. All real arguments of `P9.S9.R04` (including helper lemmas `L1`, `L2`, `L3`), `P9.S9.R06`, `P9.S9.R10`, and `P9.S9.R10b` are reconstructed in `P9_S9_a.tex`.

## Page count
Harness: `OK P9_S9_a pages=18` (planned ~20.9; ceiling ~33; `0` undefined control sequences, `0` multiply defined labels, `50` expected external undefined references, `5` overfull boxes `> 10pt`, max `32pt`).

## REVIEW RESPONSES
All referee findings from `E:/Riemann Hypothesis/paper/tex/reviews/P9_S9_a.review.md` were repaired in place:
1. **`P9.S9.R04.L1` (Statement, `\Lean`, and proof)**:
   - Corrected $A_+, A_-$ in Part~(a) from "CM elliptic curves" to principally polarised abelian schemes over $\operatorname{Spec}(\cO_{K_0})$ with $\cO_E$-action of signatures $(1,0)$ and $(0,1)$ (`PAT`), added `IsHostField H`, `IsKroneckerChar \chid`, `Splits E K_0`, $\rho^2=-d$ in $\cO_{K_0}$, and the actual complex-point surjectivity and Weil-adjointness conditions on $(\varphi_\alpha)_{1\le\alpha\le p}$.
   - Renamed the base field from $K$ to $K_0$ to eliminate the letter clash with $\Kd = \Q(\sqrt{-d})$, and renamed proof variables $a,n,x,d$ to $\alpha,N,v,z$.
   - Restored full `Laws U x` hypotheses in Part~(b) ($l.A=1$, good reduction at all primes, dominant character triviality, $\det=1$, cusp-form surjectivity, signature-$(1,0)$ datum existence), defined $\deg_{\mathrm{Lie},P}(\tau)$ in (b)(ii), added `GlobalTheory.FlatLine.Definite.nonempty_flatSec` and `GlobalTheory.DefPt.degLie_eq_neg_deg_flat` to `\Lean`, clarified Serre's tensor step from \cref{res:P5.S1.R20} in Part~(a)'s proof, and aligned Part~(b)'s proof with `nonempty_flatSec`, `frameDeg_def`, and `degLie_eq_neg_deg_flat`.
2. **`P9.S9.R04.L2` (Proof Step 2 & statement)**:
   - Replaced the false "strong approximation" claim in Step~2 (and pointer~5 of this file) with the actual proof verified in `LatticeSlopeSqLocalMatricesEqDeterminants.lean` (denominator clearing $\vartheta\cO_{F_c}^\iota\subseteq L$, local bases at finite places, \cref{res:P3.S1.R16}(d), and product-formula cancellation), upgrading pointer~5 to `PROOF-READ`.
   - Clarified the good-conjugate uniformisation norm notation $\norm{\varphi(y)}_{\mathrm{hom},U_{\sigma^\sharp},z}$ in (i) and Step~1.
3. **`P9.S9.R04.L3` (Statement & proof)**:
   - Added dictionary flag-domain membership to the first statement and the weight-numerator and host numerical conditions to the "Moreover..." statement; renamed orbit index $o\in O$ to $Z_0\in O$, vector $x$ in $(g-1)^r v$, and distinguished $\mathsf P$ from $P$.
4. **`P9.S9.R04` (Statement & proof)**:
   - Fixed Part~(ii) by binding dominant even $(a,n)$ ($\lambda^0_\tau\in\N^p$) and using $a^{(k_c)}_\tau := \lambda_{\tau,k_c}$ consistently throughout (ii) and its proof, eliminating the dangling parameter $k_c$.
   - Added weight-numerator/host hypotheses to Part~(i) and made the closed-property quantifier order of $C_A$ and all three `AnchorAt` clauses explicit in Part~(iii).
5. **`P9.S9.R06` (Evidence & notation)**:
   - Upgraded pointers~13 and~14 (`latAll_fg_at_alt`, `good_lattice_ne_bot_at_point`) to `PROOF-READ`, wrote $\mathsf P$ consistently, and broke the long scaling equation cleanly.
6. **`P9.S9.R10` (Proof sign error & statement)**:
   - Corrected the reversed sign in Proof~(i) from $-\log\prod_{\tau\in\Psi} d_{K,j}(\tau) \ge -fr^2\log(r+1)$ to $+\log\prod_{\tau\in\Psi} d_{K,j}(\tau) \ge 0 \ge -fr^2\log(r+1)$ (`CovolumeLowerBoundOfCover.lean:43`).
   - Clarified the `LiftsCondition` quantifier order for $C_M$ in (i), reworded (ii) to "integral forms in $M_K$", replaced `x` by `y` in Proof~(iii), and upgraded pointer~18 (`chi_mul_psi_inv_mem_range_algebraMap`) to `PROOF-READ`.
7. **`P9.S9.R10b` (Proof zero-lattice slope & statement)**:
   - Rewrote the $\Lambda_{\mathrm{over}}(Y,S)=\{0\}$ branch in Proof~(c) using the actual formula $\slope_{\mathbb K}(\{0\}) = -\log 2 + \log\abs{d_{\mathbb K}}/[\mathbb K:\Q]$ (`SlopeSqSubLeOfDifferentSmul.lean`), replacing the false claim that "both slopes agree".
   - Added the missing dominant even weight `(a,n)` and core uniformisation hypotheses to Part~(c); clarified $c'=c$ / base change and $g, z\in\mathrm{dom}$ in (a); sharpened `(b)(i)` and `(b)(iv)`; replaced $\mu_s$ by $\beta_s$ in Proof~(b)(v); cited \cref{res:P3.S1.R04}(a) and flatness of $\cO_{F_Y}/\cO_{F_c}$ in Proof~(c); upgraded pointers~21 and~22 to `PROOF-READ`.
