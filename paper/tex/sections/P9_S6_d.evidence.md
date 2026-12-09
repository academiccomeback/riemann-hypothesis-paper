# Evidence Report for Chunk `P9_S6_d` (Part IX, Section 6, Chunk 4 of 4)

- **Units covered (in FILE ORDER):** `P9.S6.R12`, `P9.S6.R12a` (preceded by split helper lemmas `P9.S6.R12a.L1`--`P9.S6.R12a.L4`), `P9.S6.R13`.
- **LaTeX output:** `paper/tex/sections/P9_S6_d.tex`
- **Review report:** `paper/tex/reviews/P9_S6_d.review.md`
- **Build check:** Recompiled after referee repair with `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P9_S6_d.tex" --name P9_S6_d` (see Section 7 below for post-repair status).

---

## 1. Lean Declarations Read

### Unit `P9.S6.R12` (*Proportionality*)
| Declaration | Evidence | Source Location |
|---|---|---|
| `GlobalTheory.T.good_tower_real_agreement` | PROOF-READ | `Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/GoodTowerRealAgreementStatement.lean:16-18` |
| `GlobalTheory.CompanionTheory.Relay.good_tower_real_agreement` | PROOF-READ | `Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/GoodTowerRealAgreement.lean:16-18` |
| `RootFieldNumerics.global_model_real_tower` | PROOF-READ | `Development/WeilBound/CoreStatements/FlagImmersions/GlobalModelRealTower.lean:30-37` |
| `RootFieldNumerics.Un.unif_of` | PROOF-READ | `Development/WeilBound/CoreStatements/FlagImmersions/FlagImmersion.lean:77-107` |
| `GlobalTheory.CompanionTheory.Ar.Top.RootTower.Proportional` | PROOF-READ | `Development/AutomorphicSpectrum/Definitions/DivisibilityTowers/Proportional.lean:67-70` |
| `GlobalTheory.CompanionTheory.Ar.Top.RootTower.vol` | PROOF-READ | `Development/AutomorphicSpectrum/Definitions/DivisibilityTowers/Proportional.lean:40-42` |
| `GlobalTheory.T.real_tower_proportional` | PROOF-READ | `Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/RealTowerProportionalStatement.lean:7-9` |
| `GlobalTheory.CompanionTheory.Ar.Top.rootTower_proportional_of_unif` | PROOF-READ | `Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/RealTowerProportional.lean:153-208` |
| `GlobalTheory.CompanionTheory.Ar.Top.RealProp.exists_geoFun_eq` | PROOF-READ | `Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/RealTowerProportional.lean:124-148` |
| `GlobalTheory.T.real_tower_geometric_agreement` | PROOF-READ | `Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/RealTowerGeometricAgreementStatement.lean:7-9` |
| `GlobalTheory.CompanionTheory.Ar.Top.geoFun_linA_pow_of_realTie` | PROOF-READ | `Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/RealTowerGeometricAgreement.lean:162-210` |
| `GlobalTheory.T.proportional'` | PROOF-READ | `Development/AutomorphicSpectrum/Proofs/MetricProofs/ProportionalStatement.lean:9-11` |
| `GlobalTheory.CompanionTheory.Ar.PB.proportional` | PROOF-READ | `Development/AutomorphicSpectrum/Proofs/MetricProofs/Proportional.lean:78-94` |
| `GlobalTheory.CompanionTheory.Ar.PB.TopProp.degFl_eq` | PROOF-READ | `Development/AutomorphicSpectrum/Proofs/MetricProofs/Proportional.lean:54-73` |
| `GlobalTheory.T.uniformised_degree_polynomial_antisymmetric` | PROOF-READ | `Development/AutomorphicSpectrum/Proofs/MetricProofs/UniformisedDegreePolynomialAntisymmetricStatement.lean:9-11` |
| `GlobalTheory.CompanionTheory.Ar.PB.anSys_proportional` | PROOF-READ | `Development/AutomorphicSpectrum/Proofs/MetricProofs/UniformisedDegreePolynomialAntisymmetric.lean:14-26` |
| `GlobalTheory.CompanionTheory.Ar.PB.proportional_on_uniformised` | PROOF-READ | `Development/AutomorphicSpectrum/Proofs/MetricProofs/UniformisedPotentialIntegralFormula.lean:13-15` |
| `PositivityTheory.Xgp.t_per_int` | PROOF-READ | `Development/WeilBound/CoreStatements/PluriharmonicCharts/XPerInt.lean:74-149` |
| `PositivityTheory.Xgp.t_per_point` | PROOF-READ | `Development/WeilBound/CoreStatements/PluriharmonicCharts/XPerPoint.lean:56-123` |
| `PositivityTheory.Xgp.t_poly_delta` | PROOF-READ | `Development/WeilBound/CoreStatements/PluriharmonicCharts/XPolyDelta.lean:41-57` |
| `GlobalTheory.T.vandermonde_product_weight_positive` | PROOF-READ | `Development/AutomorphicSpectrum/Proofs/MetricProofs/WeightMapAntisymmetricDeltaIdentityStatement.lean:7-9` |
| `GlobalTheory.T.monge_ampere_density_diagonal_levi` | STATEMENT-READ | `Development/AutomorphicSpectrum/Proofs/MetricProofs/MongeAmpereDensityDiagonalLeviStatement.lean:11-13` |
| `GlobalTheory.T.flag_variety_analytic_system_exists` | PROOF-READ | `Development/AutomorphicSpectrum/Proofs/MetricProofs/FlagVarietyAnalyticSystemExistsStatement.lean:7-9` |
| `GlobalTheory.CompanionTheory.Ar.PB.flagVarieties_flagSys` | PROOF-READ | `Development/AutomorphicSpectrum/Proofs/MetricProofs/FlagVarietyAnalyticSystemExists.lean:18-50` |
| `GlobalTheory.T.flag_variety_model_base_metric` | STATEMENT-READ | `Development/AutomorphicSpectrum/Proofs/MetricProofs/FlagVarietyModelBaseMetricStatement.lean:8-10` |
| `GlobalTheory.T.flag_variety_arithmetic` | STATEMENT-READ | `Development/AutomorphicSpectrum/Proofs/MetricProofs/FlagVarietyArithmeticStatement.lean:8-10` |
| `GlobalTheory.T.flag_analytic_data_fubini_study` | STATEMENT-READ | `Development/AutomorphicSpectrum/Proofs/MetricProofs/FlagAnalyticDataFubiniStudyStatement.lean:8-10` |
| `GlobalTheory.T.flag_cover_degree_one_realisation` | STATEMENT-READ | `Development/AutomorphicSpectrum/Proofs/MetricProofs/FlagCoverDegreeOneRealisationStatement.lean:8-10` |
| `GlobalTheory.T.flag_analytic_data_uniformised` | STATEMENT-READ | `Development/AutomorphicSpectrum/Proofs/MetricProofs/FlagAnalyticDataUniformisedStatement.lean:8-10` |
| `GlobalTheory.T.realisation_potential_degree_compatibility` | STATEMENT-READ | `Development/AutomorphicSpectrum/Proofs/MetricProofs/RealisationPotentialDegreeCompatibilityStatement.lean:7-9` |
| `GlobalTheory.T.flag_degree_linear_functionals` | STATEMENT-READ | `Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/FlagDegreeLinearFunctionalsStatement.lean:6-8` |
| `GlobalTheory.CompanionTheory.Ar.PB.gapX`, `toWt`, `gapS` | PROOF-READ | `Development/AutomorphicSpectrum/Definitions/MetricPeriods/PairRelationOfScaledRatio.lean:14-27` |
| `GlobalTheory.CompanionTheory.Ar.Top.linA`, `rhoWt`, `flagDeg`, `degFl` | PROOF-READ | `Development/AutomorphicSpectrum/Definitions/DivisibilityTowers/CompactGapsGE.lean:22-67` |
| `GlobalTheory.CompanionTheory.Ar.Top.RealTower`, `RealTie` | PROOF-READ | `Development/AutomorphicSpectrum/Definitions/DivisibilityTowers/RefLinked.lean:13-31` |
| `GlobalTheory.CompanionTheory.Ar.Top.GoodOrigin`, `Extra`, `IsGlobal`, `Given` | PROOF-READ | `Development/AutomorphicSpectrum/Definitions/DivisibilityTowers/GoodOrigin.lean:27-73` |

### Unit `P9.S6.R12a` (*The base setting and the slope of the test cycle*, plus `L1`--`L4`)
| Declaration | Evidence | Source Location |
|---|---|---|
| `GlobalTheory.T.base_setting_of_good_tower` | PROOF-READ | `Development/AutomorphicSpectrum/Proofs/GeometryProofs/BaseSettingOfGoodTowerStatement.lean:24-26` |
| `GlobalTheory.CompanionTheory.Ar.Cusp.TopBase.base_setting_of_good_origin` | PROOF-READ | `Development/AutomorphicSpectrum/Proofs/GeometryProofs/BaseSettingOfGoodTower.lean:45-107` |
| `GlobalTheory.CompanionTheory.Ar.Top.RootTower.HasBaseDegreeSetting` | PROOF-READ | `Development/AutomorphicSpectrum/Definitions/DivisibilityTowers/HasBaseDegreeSetting.lean:18-27` |
| `GlobalTheory.CompanionTheory.Ar.Top.RootTower.HasBaseDegreeSettingStrict` | PROOF-READ | `Development/AutomorphicSpectrum/Definitions/GlobalGeometry/HasBaseDegreeSettingStrict.lean:16-25` |
| `GlobalTheory.CompanionTheory.Ar.Top.StokesAt` | PROOF-READ | `Development/AutomorphicSpectrum/Definitions/GlobalGeometry/HasBaseDegreeSettingStrict.lean:9-15` |
| `GlobalTheory.CompanionTheory.Ar.Top.RootTower.SlopeLower` | PROOF-READ | `Development/AutomorphicSpectrum/Definitions/DivisibilityTowers/HeckeSectionsIsotropicCommutatorPairingPower.lean:67-71` |
| `GlobalTheory.T.slope_lower_base_settings` | PROOF-READ | `Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/SlopeLowerBaseSettingsStatement.lean:8-10` |
| `GlobalTheory.CompanionTheory.Ar.Top.slX_lower_of_stokesAt` | PROOF-READ | `Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/SlopeLowerBaseSettings.lean:16-75` |
| `GlobalTheory.CompanionTheory.Ar.Top.ppc_lower_of_setting` | PROOF-READ | `Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/SlopeLowerBaseSettings.lean:76-109` |
| `GroundTheory.Heights2.Heights.LowerBoundFree.ComponentData` | PROOF-READ | `GroundTheory/HeightsAndTheta/Heights/HodgeLowerBound/CoordinateIdeals.lean:166-226` |
| `GroundTheory.Heights2.Heights.LowerBoundFree.HodgeData`, `muLine`, `phMu` | PROOF-READ | `GroundTheory/HeightsAndTheta/Heights/HodgeLowerBound/FrameDefinitions/IsFrameOverLine.lean:60-100` |
| `GroundTheory.Heights2.Heights.LowerBoundFree.CuspData` | PROOF-READ | `GroundTheory/HeightsAndTheta/Heights/HodgeLowerBound/FrameDefinitions/EqZeroOfIsIsoSub.lean:32-56` |
| `GroundTheory.Heights2.Heights.LowerBoundFree.LogLogRegularisationSetting`, `BoundedRegularisationSetting`, `XModel`, `degMu`, `muTwDeg`, `muReg`, `arLimFun`, `arLim` | PROOF-READ | `GroundTheory/HeightsAndTheta/Heights/HodgeLowerBound/FrameDefinitions/Weights.lean:39-162` |
| `GroundTheory.Heights2.Heights.LowerBoundFree.cuspCorr`, `MUc`, `topMUc`, `geomDegMUc`, `htMUc` | PROOF-READ | `GroundTheory/HeightsAndTheta/Heights/HodgeLowerBound/FrameDefinitions/CpRegPhRegOfNonneg.lean:71-91` |
| `GroundTheory.Heights2.Heights.LowerBoundFree.NbarQ`, `topN`, `degN`, `omN`, `wSt`, `I0`, `Vb` | PROOF-READ | `GroundTheory/HeightsAndTheta/Heights/HodgeLowerBound/StatementsStokesGeo.lean:23-56` |
| `GroundTheory.Heights2.Heights.LowerBoundFree.abelian₂` | PROOF-READ | `GroundTheory/HeightsAndTheta/Heights/HodgeLowerBound/FrameDefinitions/PermFinTwoUniv.lean:65-66` |
| `GroundTheory.Heights2.Heights.LowerBoundFree.ZhangLowerX.Statement` | STATEMENT-READ | `GroundTheory/HeightsAndTheta/Heights/HodgeLowerBound/StatementsZhangLowerX.lean:11-18` |
| `GroundTheory.Heights2.Heights.LowerBoundFree.ComponentSetting`, `CuspBundlePos`, `HtInterior`, `HtBoundary`, `CuspMean`, `StokesLimit.Hyp`, `MUConjInvariant`, `slX` | PROOF-READ | `GroundTheory/HeightsAndTheta/Heights/HodgeLowerBound/FlagIndices.lean:19-119` |
| `GlobalTheory.CompanionTheory.Ar.CptOrigin`, `hostRd`, `hostLval` | PROOF-READ | `Development/AutomorphicSpectrum/Definitions/GlobalGeometry/{IsPeriodAtRestrict,TowerOrigin}.lean` |
| `GlobalTheory.CompanionTheory.Ar.Fl.FlatDegree` | PROOF-READ | `Development/AutomorphicSpectrum/Statements/GeometryStatements/FlatDegree.lean:12-20` |
| `ReciprocityTheory.ChartRestriction.G.Out.WeilSt` | PROOF-READ | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ExtensionDescent/GlobalSectionsRankAlgClosed.lean:103-112` |
| `GlobalTheory.CompanionTheory.Ar.Cmp.CmpSt` | PROOF-READ | `Development/AutomorphicSpectrum/Statements/GeometryStatements/CmpSt.lean:11-28` |
| `ReciprocityTheory.ChartRestriction.G.Geo.PtsIntegrableStatement` | PROOF-READ | `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/BirationalGeometry/InterSt.lean:26-33` |
| `GlobalTheory.T.exists_geometric_height_constants` | STATEMENT-READ | `Development/AutomorphicSpectrum/Proofs/GeometryProofs/ExistsGeometricHeightConstantsStatement.lean:14-16` |
| `GlobalTheory.CompanionTheory.Ar.Cusp.NineGeoU`, `PosU`, `ConjU`, `HtU`, `MeanU`, `corrW`, `admitted` | PROOF-READ | `Development/AutomorphicSpectrum/Statements/GeometryStatements/NineGeoU.lean:19-68` |
| `GlobalTheory.T.cusp_weight_regularisations_tied` | STATEMENT-READ | `Development/AutomorphicSpectrum/Proofs/GeometryProofs/CuspWeightRegularisationsTiedStatement.lean:22-24` |
| `GlobalTheory.CompanionTheory.Relay.corrected_weight_regularization` | PROOF-READ | `Development/AutomorphicSpectrum/Proofs/MetricProofs/CorrectedWeightRegularization.lean:482-504` |
| `GlobalTheory.T.intersection_degree_upper` | STATEMENT-READ | `Development/AutomorphicSpectrum/Proofs/GeometryProofs/IntersectionDegreeUpperStatement.lean:22-24` |
| `GlobalTheory.T.posU_of_full_intersection_system` | STATEMENT-READ | `Development/AutomorphicSpectrum/Proofs/MetricProofs/HeightBoundFullIntersectionSystemStatement.lean:12-14` |
| `GlobalTheory.CompanionTheory.Relay.intersection_degree_lower` | PROOF-READ | `Development/AutomorphicSpectrum/Proofs/GeometryProofs/IntersectionDegreeLower.lean:22-26` |
| `GlobalTheory.T.cusp_intersection_finite` | STATEMENT-READ | `Development/AutomorphicSpectrum/Proofs/GeometryProofs/CuspIntersectionFiniteStatement.lean:14-16` |
| `GlobalTheory.T.adapted_family_exists_on_eigenspace` | STATEMENT-READ | `Development/AutomorphicSpectrum/Proofs/MetricProofs/AdaptedFamilyExistsOnEigenspaceStatement.lean:7-9` |
| `GlobalTheory.CompanionTheory.Ar.Cusp.PtHt.g_height` (`cusp_intersection_height`) | PROOF-READ | `Development/AutomorphicSpectrum/Proofs/GeometryProofs/CuspIntersectionHeight.lean:162-427` |
| `GlobalTheory.T.abelian_part_integral_lattice` | STATEMENT-READ | `Development/AutomorphicSpectrum/Proofs/GeometryProofs/AbelianPartIntegralLatticeStatement.lean:11-13` |
| `GlobalTheory.T.abelian_part_integral_point` | STATEMENT-READ | `Development/AutomorphicSpectrum/Proofs/GeometryProofs/AbelianPartIntegralPointStatement.lean:14-16` |
| `GlobalTheory.CompanionTheory.Ar.Cusp.U4.flat_hermitian_fibre_signature` | PROOF-READ | `Development/AutomorphicSpectrum/Proofs/GeometryProofs/PhiDegFibLatLeOfIsOFamilyOfIsAdapted.lean:73-125` |
| `GlobalTheory.CompanionTheory.Ar.Cusp.U4.flat_saturation_of_degree` | PROOF-READ | `Development/AutomorphicSpectrum/Proofs/GeometryProofs/PhiDegFibLatLeOfIsOFamilyOfIsAdapted.lean:126-152` |
| `LevelTowerAlt.height_comparison_global_model` | PROOF-READ | `Development/WeilBound/CoreStatements/PlurisubharmonicCones/HeightComparisonGlobalModel.lean:80-246` |
| `GlobalTheory.T.cusp_height_upper` | STATEMENT-READ | `Development/AutomorphicSpectrum/Proofs/GeometryProofs/CuspHeightUpperStatement.lean:14-16` |
| `GlobalTheory.CompanionTheory.Ar.Cusp.TopHt.htU_of_given` | STATEMENT-READ | `Development/AutomorphicSpectrum/Proofs/GeometryProofs/CuspHeightUpper.lean:120-127` |
| `GlobalTheory.CompanionTheory.Ar.Cusp.TopMean.bracket_le` | PROOF-READ | `Development/AutomorphicSpectrum/Proofs/GeometryProofs/CuspVolumeSum.lean:18-43` |
| `GlobalTheory.CompanionTheory.Ar.Cusp.top_mean_cusp_weight` (`cusp_volume_sum`) | PROOF-READ | `Development/AutomorphicSpectrum/Proofs/GeometryProofs/CuspVolumeSum.lean:48-118` |
| `GlobalTheory.T.cusp_volume_left`, `cusp_volume_middle`, `ptsIntegral_eq_sum_ballDens_integrals` | STATEMENT-READ | `Development/AutomorphicSpectrum/Proofs/GeometryProofs/CuspVolume{Left,Middle,Right}Statement.lean` |
| `GlobalTheory.CompanionTheory.Ar.Cusp.group_mean_logPlus_le` (`first_minimum_integral_bound`) | PROOF-READ | `Development/AutomorphicSpectrum/Proofs/MetricProofs/FirstMinimumIntegralBound.lean:221-338` |
| `GlobalTheory.CompanionTheory.Ar.Cusp.lintegral_logPlus_le_of_mass` | PROOF-READ | `Development/AutomorphicSpectrum/Proofs/MetricProofs/FirstMinimumIntegralBound.lean:17-71` |
| `GlobalTheory.T.cusp_weight_integrable_on_fundamental_set` | STATEMENT-READ | `Development/AutomorphicSpectrum/Proofs/MetricProofs/CuspWeightIntegrableOnFundamentalSetStatement.lean:11-13` |
| `GlobalTheory.CompanionTheory.Ar.Cusp.arLim_exists_eq` (`height_comparison_between_models`) | PROOF-READ | `Development/AutomorphicSpectrum/Proofs/MetricProofs/HeightComparisonBetweenModels.lean:233-240` |
| `GlobalTheory.T.regularized_weight_psh_and_bounds` | STATEMENT-READ | `Development/AutomorphicSpectrum/Proofs/MetricProofs/RegularizedWeightPshAndBoundsStatement.lean:10-12` |
| `GlobalTheory.T.intersection_number_telescoping` | STATEMENT-READ | `Development/AutomorphicSpectrum/Proofs/MetricProofs/IntersectionNumberTelescopingStatement.lean:12-14` |
| `GlobalTheory.CompanionTheory.Ar.Giv.mixed_limit` (`top_mixed_limit_of_resolution`) | PROOF-READ | `Development/AutomorphicSpectrum/Proofs/MetricProofs/TopMixedLimitOfResolution.lean:232-262` |
| `GroundTheory.Heights2.Heights.LowerBoundFree.StokesStep.proof` | PROOF-READ | `GroundTheory/HeightsAndTheta/Heights/HodgeLowerBound/PStokesStep.lean:85-178` |
| `GroundTheory.Heights2.Heights.LowerBoundFree.StokesTelescope.proof` | PROOF-READ | `GroundTheory/HeightsAndTheta/Heights/HodgeLowerBound/PStokesTelescope.lean:265-293` |
| `GroundTheory.Heights2.Heights.LowerBoundFree.StokesLimitPos.proof` | PROOF-READ | `GroundTheory/HeightsAndTheta/Heights/HodgeLowerBound/PStokesLimit.lean:10-83` |
| `GroundTheory.Heights2.Heights.LowerBoundFree.StokesLimit{T,Tp,Eps}.proof` | STATEMENT-READ | `GroundTheory/HeightsAndTheta/Heights/HodgeLowerBound/PStokesLimit{T,Tp,Eps}.lean` |
| `GroundTheory.Heights2.Heights.NineStatements.NbarLeviChart.of_reg` | PROOF-READ | `GroundTheory/HeightsAndTheta/Heights/ElementarySymmetric/StNbarLeviChartReg.lean:37-40` |
| `GlobalTheory.T.measure_limit_statement_holds` | PROOF-READ | `Development/AutomorphicSpectrum/Proofs/MetricProofs/MeasureLimitStatementHoldsStatement.lean:6-8` |
| `ModelDimension.OrbitMargin.stokes_of_statements`, `ModelDimension.abelian_cm_stokes_identity` | PROOF-READ | `Development/WeilBound/CoreStatements/CommonZeroEvaluation/AbelianCmStokesIdentity.lean:83-121` |
| `GlobalTheory.CompanionTheory.Relay.intersection_final_estimate` | PROOF-READ | `Development/AutomorphicSpectrum/Proofs/GeometryProofs/IntersectionFinalEstimate.lean:11-13` |
| `LevelTowerAlt.Comparison2.replace`, `anCore` | PROOF-READ | `Development/WeilBound/CoreStatements/PlurisubharmonicCones/{SmoothLogSub,TendstoEpsT}.lean` |
| `GlobalTheory.T.block_extension_arith_var`, `common_resolution_potential_comparison`, `line_isomorphism_defect_function` | STATEMENT-READ | `Development/AutomorphicSpectrum/Proofs/{GeometryProofs,MetricProofs}/*Statement.lean` |
| `LevelTowerAlt.good_origin_tower_height` (`good_origin_intersection_relay`) | PROOF-READ | `Development/WeilBound/CoreStatements/PlurisubharmonicCones/GoodOriginTowerHeight.lean:30-32` |
| `GlobalTheory.CompanionTheory.Ar.Cusp.testPoly_eq_slX` (`good_origin_intersection_tower`) | PROOF-READ | `Development/AutomorphicSpectrum/Proofs/GeometryProofs/GoodOriginIntersectionTower.lean:38-123` |
| `GlobalTheory.CompanionTheory.Ar.Giv.ProjF.projFormula` | PROOF-READ | `Development/AutomorphicSpectrum/Proofs/MetricProofs/ProjectionFormulaOfArithSystem.lean:52-54` |
| `GlobalTheory.CompanionTheory.StokesCompare.degMu_nonneg` | PROOF-READ | `Development/AutomorphicSpectrum/Proofs/GeometryProofs/StokesLimitIffPosOfResK.lean:122-133` |
| `GlobalTheory.T.test_polynomial_shift_total` | STATEMENT-READ | `Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/TestPolynomialShiftTotalStatement.lean:11-13` |
| `GlobalTheory.T.full_intersection_generic_bound` | STATEMENT-READ | `Development/AutomorphicSpectrum/Proofs/GeometryProofs/FullIntersectionGenericBoundStatement.lean:12-14` |

### Unit `P9.S6.R13` (*Equal volumes of components*)
| Declaration | Evidence | Source Location |
|---|---|---|
| `SheetDecomposition.volEq_of_degPush` | PROOF-READ | `Development/WeilBound/CoreStatements/VolumeEquality/VolEqOfDegPush.lean:22-25` |
| `SheetDecomposition.volEq_of` | PROOF-READ | `Development/WeilBound/CoreStatements/VolumeEquality/VolEqOf.lean:57-98` |
| `SheetDecomposition.degMu_eq` | PROOF-READ | `Development/WeilBound/CoreStatements/VolumeEquality/VolEqOf.lean:20-56` |
| `GlobalTheory.CompanionTheory.Ar.Top.RootTower.VolEq` | PROOF-READ | `Development/AutomorphicSpectrum/Definitions/DivisibilityTowers/Proportional.lean:129-130` |
| `SheetDecomposition.BaseUnif`, `BallVolEq`, `DegPush` | PROOF-READ | `Development/WeilBound/CoreStatements/VolumeEquality/{RootBranches,BaseUnifEx2}.lean` |
| `SheetDecomposition.baseUnifEx2_of` | PROOF-READ | `Development/WeilBound/CoreStatements/VolumeEquality/BaseUnifAsm.lean:102-125` |
| `GlobalTheory.T.exists_group_dictionary`, `exists_fundamental_set`, `exists_lattice_embedding` | STATEMENT-READ | `Development/AutomorphicSpectrum/Proofs/MetricProofs/*Statement.lean` |
| `SheetDecomposition.normalise`, `exists_perm`, `ballVolEq_of` | PROOF-READ | `Development/WeilBound/CoreStatements/VolumeEquality/BallVolRed.lean:97-149` |
| `SheetDecomposition.stdModel_of` | PROOF-READ | `Development/WeilBound/CoreStatements/VolumeEquality/BallVolModel.lean:28-121` |
| `SheetDecomposition.levelDict` | PROOF-READ | `Development/WeilBound/CoreStatements/VolumeEquality/BallVolLevel.lean:113-181` |
| `SheetDecomposition.isotropic_of_sig`, `arithIdx` | PROOF-READ | `Development/WeilBound/CoreStatements/VolumeEquality/BallVolArith.lean:42-143` |
| `PositivityTheory.EqVol.levelIndexEq` | PROOF-READ | `Development/WeilBound/CoreStatements/EqualVolumeCompactOpens/LevelIndexEq.lean:14-16` |
| `SheetDecomposition.Moeb.core`, `moebVol` | PROOF-READ | `Development/WeilBound/CoreStatements/VolumeEquality/BallVolMoeb.lean:104-186` |
| `SheetDecomposition.famVol_of` | PROOF-READ | `Development/WeilBound/CoreStatements/VolumeEquality/BallVolFam.lean:78-142` |
| `SheetDecomposition.holNull` | PROOF-READ | `Development/WeilBound/CoreStatements/VolumeEquality/HolNull.lean:90-113` |
| `SheetDecomposition.chartMeets` | PROOF-READ | `Development/WeilBound/CoreStatements/VolumeEquality/ChartMeets.lean:39-178` |
| `SheetDecomposition.rootBranches` | PROOF-READ | `Development/WeilBound/CoreStatements/VolumeEquality/RootBr.lean:93-122` |
| `SheetDecomposition.coverRoots` | PROOF-READ | `Development/WeilBound/CoreStatements/VolumeEquality/CoverRoots.lean:248-262` |
| `SheetDecomposition.locInj` | PROOF-READ | `Development/WeilBound/CoreStatements/VolumeEquality/LocInj.lean:45-72` |
| `SheetDecomposition.exists_sheets` | PROOF-READ | `Development/WeilBound/CoreStatements/VolumeEquality/Pieces.lean:129-275` |
| `SheetDecomposition.onePiece` | PROOF-READ | `Development/WeilBound/CoreStatements/VolumeEquality/OnePiece.lean:67-189` |
| `SheetDecomposition.densU`, `transferU` | PROOF-READ | `Development/WeilBound/CoreStatements/VolumeEquality/SheetPiecesComponent.lean:16-91` |
| `SheetDecomposition.geoPF` | PROOF-READ | `Development/WeilBound/CoreStatements/VolumeEquality/DegPushPF.lean:103-140` |
| `SheetDecomposition.fibNum`, `trdegU` | PROOF-READ | `Development/WeilBound/CoreStatements/VolumeEquality/DegPushFib.lean:307-338` |
| `SheetDecomposition.muMass` | PROOF-READ | `Development/WeilBound/CoreStatements/VolumeEquality/DegPushMass.lean:25-46` |
| `SheetDecomposition.muLink` | PROOF-READ | `Development/WeilBound/CoreStatements/VolumeEquality/DegPushMuLink.lean:90-158` |
| `SheetDecomposition.fibLink` | PROOF-READ | `Development/WeilBound/CoreStatements/VolumeEquality/DegPushFibLink.lean:62-118` |
| `SheetDecomposition.numEq` | PROOF-READ | `Development/WeilBound/CoreStatements/VolumeEquality/DegPushNumEq.lean:165-176` |
| `SheetDecomposition.degPush_of`, `degPush` | PROOF-READ | `Development/WeilBound/CoreStatements/VolumeEquality/{DegPushAsm,DegPush}.lean` |

---

## 2. Disagreements Between Blueprint Sketches and Lean

1. **`P9.S6.R12` Origin `R` vs. `F`:** The blueprint tags `P9.S6.R12` as `Origin R | Mode reduce` citing `A.9.7`. In Lean, Mumford's good-metric proportionality (`A.9.10`, `P9.S8.R09`) is not used on root towers, and `A.9.7` enters only inside the ambient `Top.Given` package. Instead, Lean proves proportionality directly for every uniformised analytic system (`PositivityTheory.Xgp.t_per_point` and `t_per_int` -> `PB.proportional`) and transfers it to tower models (`GlobalTheory.T.good_tower_real_agreement` -> `GlobalTheory.T.real_tower_proportional`). Per rule W4, the theorem carries `\Origin{F}` and is proved following the archive (with deep imported constructions logged in `res:P9.S6.R12.Rem`).
2. **`P9.S6.R13` Origin `R` vs. `F`:** The blueprint tags `P9.S6.R13` as `Origin R | Mode reduce` citing `A.4.3`. In Lean, `A.4.3` (Landherr's theorem + Hasse norm theorem for quadratic extensions) is only one internal ingredient inside `SheetDecomposition.arithIdx`, while the equality of volumes itself is proved by comparing two expressions for $\deg_\mu$ (sheet decomposition `degMu_eq` vs. flag pushforward `degPush_of`) together with M\"obius invariance (`moebVol`, `BallVolEq`). Per rule W4, `P9.S6.R13` carries `\Origin{F}`, is proved following the archive (with deep imported sub-arguments logged in `res:P9.S6.R13.Rem`), and cites `\cref{res:A.4.3}`.
3. **Resolution of open question on `3q + 1 <= p + q` in `P9.S6.R13` and `P9.S6.R12a`:** Lean identifies both places precisely:
   - `SheetDecomposition.isotropic_of_sig` inside `SheetDecomposition.arithIdx` (`BallVolArith.lean:118,133`) uses `3 <= p + q` (supplied by `3q + 1 <= p + q` and `1 <= q`).
   - `GlobalTheory.CompanionTheory.Ar.Cusp.group_mean_logPlus_le` (`FirstMinimumIntegralBound.lean:270-291`) uses `3a <= k_a` ($a = 2\abs{\Psi}j'$, $k_a = 2\abs{\Psi}(j+j'-1)$), i.e. $3j'+1 \le N$.
4. **`HasBaseDegreeSettingStrict` vs. `HasBaseDegreeSetting` and `NineGeoU` in `P9.S6.R12a`:** `GlobalTheory.T.base_setting_of_good_tower` proves `RootTower.HasBaseDegreeSettingStrict` (including `StokesAt X B`) and takes `NineGeoU Ch Cu`, supplied by `GlobalTheory.T.exists_geometric_height_constants` (with explicit constant $C_u = 4$ in `top_mean_cusp_weight`, and $C_h \ge 0$ internally). Part (i) of `P9.S6.R12a` only needs $q \le p$, whereas part (ii) (`slope_lower_base_settings`) requires $3q + 1 \le p + q$.
5. **`FlatDegree` as an explicit hypothesis in `P9.S6.R12a`:** `GlobalTheory.T.exists_geometric_height_constants` takes `Fl.FlatDegree` as a hypothesis (proved later in `P9.S7.R15`).

---

## 3. Dependencies and Extra Dependencies

- **`P9.S6.R12`:** Blueprint lists `P9.S5.R01`, `P9.S6.R01`, `P9.S6.R06`, `A.9.7`. Used in text: `P9.S1.R02`, `P9.S1.R04`, `P9.S1.R08`, `P9.S1.R21`, `P9.S5.R01`, `P9.S6.R01`, `P9.S6.R06`, `P9.S6.R11`, `A.8.8`, `A.9.7`, `A.9.11`.
- **`P9.S6.R12a` (`L1`--`L4` + prop):** Used in text: `P9.S1.R03`, `P9.S1.R04`, `P9.S1.R06`, `P9.S1.R09`, `P9.S1.R14`, `P9.S1.R21`, `P9.S1.R22`, `P9.S1.R23`, `P9.S2.R25`, `P9.S5.R01`, `P9.S6.R01`, `P9.S6.R06`, `P9.S6.R09`, `P9.S6.R11`, `P9.S6.R12`, `A.9.7`. (Note wrong `P9.S1.R08` citations in `L2` and `L3` were corrected to `P9.S1.R22`~\textup{(b)} and `P9.S1.R23` during referee repair.)
- **`P9.S6.R13`:** Blueprint lists `P9.S1.R06`, `P9.S1.R08`, `P9.S6.R12`, `P9.S6.R12a`, `A.4.3`. Confirmed in Lean: `P9.S1.R06`, `P9.S6.R12`, `P9.S6.R12a` conventions, and `A.4.3`.

---

## 4. STATEMENT PASS (Ready C Unfolding)

Every Lean predicate and structure in the statements of `P9.S6.R12`, `P9.S6.R12a.L1`--`L4`, `P9.S6.R12a`, and `P9.S6.R13` is explicitly defined in the new *Base-setting conventions and definitions* block before `P9.S6.R12a.L1` and unfolded to ordinary mathematics without Lean identifiers in prose.

---

## 5. DELEGATED TO THE FORMALIZATION

Only genuinely routine verifications, algebraic/bookkeeping steps, or final wrappers whose argument was written out in prose appear as `(formalized as \LeanRef{...})` in `P9_S6_d.tex`:

| Lean Declaration | Evidence | Scope / Why Routine |
|---|---|---|
| `PositivityTheory.Xgp.t_per_point` | PROOF-READ | Algebraic diagonalisation of the Levi form on a period chart |
| `GlobalTheory.T.monge_ampere_density_diagonal_levi` | STATEMENT-READ | Direct determinant formula for Monge--Amp\`ere density of a diagonal Hermitian form |
| `PositivityTheory.Xgp.t_per_int` | PROOF-READ | Partition-of-unity integration of smooth pointwise densities over compact $X$ |
| `GlobalTheory.T.vandermonde_product_weight_positive` | PROOF-READ | Algebraic telescoping $\mathrm{toWt}(P_{\mathrm{deg}}) = v_S\,\Delta(\Psi,N)$ |
| `GlobalTheory.T.flag_variety_arithmetic` | STATEMENT-READ | Dimension verification $\abs{\Psi}\binom{N}{2} + 1$ for $X_{\mathrm{Fl}}$ |
| `GlobalTheory.T.flag_analytic_data_fubini_study` | STATEMENT-READ | Identification of Fubini--Study lines on trivial base with empty boundary |
| `GlobalTheory.T.flag_cover_degree_one_realisation` | STATEMENT-READ | Tautological degree-$1$ self-realisation of $X_{\mathrm{Fl}}$ |
| `GlobalTheory.T.real_tower_geometric_agreement` | PROOF-READ | Wrapper for `geoFun_linA_pow_of_realTie` |
| `GlobalTheory.CompanionTheory.Ar.Top.geoFun_linA_pow_of_realTie` | PROOF-READ | Multinomial bookkeeping matching $(L(\lambda)+s\,\mathsf{x}_{\mathrm{none}})^{d_{\mathrm{Fl}}}$ to $P_{\mathrm{deg}}(S_c)$ |
| `GlobalTheory.T.flag_degree_linear_functionals` | STATEMENT-READ | Homogeneity vanishing and $\R$-linearity of $\deg_{\mathrm{Fl}}$ |
| `GlobalTheory.CompanionTheory.Relay.corrected_weight_regularization` | PROOF-READ | Bundling of verified `CuspData` and bounds into a `ComponentSetting` |
| `GlobalTheory.T.adapted_family_exists_on_eigenspace` | STATEMENT-READ | Adapted orthogonal family and eigenbasis on an $\cO_L$-module |
| `GlobalTheory.T.cusp_intersection_height` | PROOF-READ | Bookkeeping identity equating $B$-twisted height + cusp weight to $-\phi_{\deg}$ |
| `GlobalTheory.T.cusp_height_upper` | PROOF-READ | Wrapper packaging interior/boundary height bounds into `HtU` |
| `GlobalTheory.CompanionTheory.Ar.Cusp.lintegral_logPlus_le_of_mass` | PROOF-READ | Routine invocation of layer-cake bound given $3a \le k_a$ |
| `GlobalTheory.CompanionTheory.Ar.Cusp.TopMean.bracket_le` | PROOF-READ | Elementary logarithm inequality $6 + \log(2\abs{\Psi}\mathrm{rd}_E) + \log(2\abs{\Psi}j'\mathrm{rd}_E) \le 4\Lambda_B$ proved in text |
| `GlobalTheory.CompanionTheory.Ar.Cusp.top_mean_cusp_weight` | PROOF-READ | Finite summation over pieces yielding `MeanU` with $C_u = 4$ |
| `GlobalTheory.T.intersection_number_telescoping` | STATEMENT-READ | Algebraic telescoping of mixed intersections (via `\cref{res:P9.S1.R22}`) |
| `GroundTheory.Heights2.Heights.LowerBoundFree.StokesTelescope.proof` | PROOF-READ | Finite sum induction over $0 \le i \le d_X$ given monotonicity step |
| `ModelDimension.abelian_cm_stokes_identity` | PROOF-READ | Wrapper packaging `StokesLimitPos.proof` into `StokesAt` |
| `GlobalTheory.T.test_polynomial_shift_total` | STATEMENT-READ | Positivity of $\mathrm{testDeg} > 0$ from Weyl formula |
| `GlobalTheory.CompanionTheory.Ar.Giv.ProjF.projFormula` | PROOF-READ | Application of `\cref{res:P9.S1.R23}` to block projection |
| `GlobalTheory.CompanionTheory.StokesCompare.degMu_nonneg` | PROOF-READ | Non-negativity of $\deg_\mu$ from plurisubharmonic local densities |
| `GlobalTheory.CompanionTheory.Ar.Cusp.testPoly_eq_slX` | PROOF-READ | Algebraic elimination of $\delta$ and $\mathrm{fib}$ proved in text |
| `GlobalTheory.CompanionTheory.Ar.Top.slX_lower_of_stokesAt` | PROOF-READ | Explicit deduction of $\mathrm{sl}(X,B)$ bound from Zhang + `StokesAt` + `CuspMean` proved in text |
| `GlobalTheory.CompanionTheory.Ar.Top.ppc_lower_of_setting` | PROOF-READ | Multiplication of $\mathrm{sl}(X,B)$ bound by $(d_X+1)\vol(c)\,\mathrm{testDeg}$ |
| `GlobalTheory.T.slope_lower_base_settings` | PROOF-READ | Finite sum over $c \in \mathcal{C}$ of `ppc_lower_of_setting` |
| `GlobalTheory.CompanionTheory.Ar.Cusp.TopBase.base_setting_of_good_origin` | PROOF-READ | Wrapper combining generic-fibre datum with `L1`--`L3` |
| `SheetDecomposition.normalise` | PROOF-READ | Complex-conjugation sign normalisation preserving ball measure |
| `SheetDecomposition.exists_perm` | PROOF-READ | Finite permutation alignment of CM types |
| `SheetDecomposition.isotropic_of_sig` | PROOF-READ | Explicit three-coordinate isotropic vector construction for $p+q \ge 3$ |
| `SheetDecomposition.ballVolEq` | PROOF-READ | Component-independence wrapper from equal fundamental-set measure |
| `SheetDecomposition.degMu_eq` | PROOF-READ | Finite sum over $[F_{c_0}:\Q]$ active pieces of multiplicity $d_{\mathrm{Or}}$ proved in text |
| `SheetDecomposition.fieldJoin`, `genIso` | PROOF-READ | Common field extension joining generic residue fields |
| `SheetDecomposition.numEq` | PROOF-READ | Invariance of algebraic intersection numbers under valuation-degree equivalence |
| `SheetDecomposition.testRelabel` | STATEMENT-READ | Invariance of $\mathrm{testDeg}$ under $\Psi \simeq \{0,\dots,\abs{\Psi}-1\}$ |
| `SheetDecomposition.degPush_of`, `degPush` | PROOF-READ | Field-degree cancellation and non-vanishing check proved in Step 4 |
| `SheetDecomposition.volEq_of_degPush`, `volEq_of` | PROOF-READ | Algebraic elimination of $\deg_\mu(\mathcal{H})$ between `degMu_eq` and `degPush_of` proved in text |

---

## 6. Ledger Entries

Deep imported sub-arguments not reconstructed step-by-step in prose are recorded in three explicit `[Ledger]` remarks:
- `res:P9.S6.R12.Rem`: base Fubini--Study metrics/uniformisation/potential compatibility on $X_{\mathrm{Fl}}$ (`flag_variety_model_base_metric`, `flag_analytic_data_uniformised`, `realisation_potential_degree_compatibility`), and construction of real-tower uniformisation over a good origin (`global_model_real_tower`, `Un.unif_of`).
- `res:P9.S6.R12a.Rem`: generic-fibre datum & cusp regularisations (`full_intersection_generic_bound`, `cusp_weight_regularisations_tied`, `exists_geometric_height_constants`); positivity criteria (`intersection_degree_upper`, `posU_of_full_intersection_system`, `intersection_degree_lower`); height comparison & lattice indices (`cusp_intersection_finite`, `abelian_part_integral_lattice`, `abelian_part_integral_point`, `flat_hermitian_fibre_signature`, `height_comparison_global_model`); ball-piece volume & cusp-weight integrability (`cusp_volume_left`, `cusp_volume_middle`, `ptsIntegral_eq_sum_ballDens_integrals`, `group_mean_logPlus_le`, `cusp_weight_integrable_on_fundamental_set`); regularised & double-limit Stokes convergence (`height_comparison_between_models`, `regularized_weight_psh_and_bounds`, `mixed_limit`, `NbarLeviChart.of_reg`, `StokesLimitTp.proof`, `StokesLimitT.proof`, `StokesLimitEps.proof`, `measure_limit_statement_holds`); common-resolution relay & potential replacement (`good_origin_tower_height`, `good_origin_intersection_relay`, `Comparison2.common`, `Comparison2.anCore`, `Comparison2.replace`, `block_extension_arith_var`, `common_resolution_potential_comparison`, `line_isomorphism_defect_function`).
- `res:P9.S6.R13.Rem`: joint complex uniformisation & adelic dictionaries (`baseUnifEx2`, `exists_group_dictionary`, `exists_fundamental_set`, `exists_lattice_embedding`, `stdModel_of`, `levelDict`); equal-index theorem for isotropic unitary neat subgroups & M\"obius measure invariance (`levelIndexEq`, `arithIdx`, `moebVol`, `Moeb.core`); separable-root sheet decomposition & connectedness (`coverRoots`, `locInj`, `rootBranches`, `chartMeets`, `holNull`, `exists_sheets`, `onePiece`, `densU`, `transferU`); valuation-degree links, product formula, base mass comparison & Pl\"ucker fibre intersection count (`muLink`, `fibLink`, `geoPF`, `muMass`, `geoTest`, `numMap`, `fibNum`, `trdegU`).

---

## 7. REVIEW RESPONSES

All issues raised in `paper/tex/reviews/P9_S6_d.review.md` were repaired in place in `P9_S6_d.tex` and synced with this evidence report:

1. **`P9.S6.R12` statement & proof:**
   - Expanded ambient hypotheses in the theorem statement to include the full foundational, extension, and convergence package of `\cref{res:P9.S6.R06}` and `\cref{res:P9.S6.R11}` (`Top.Given`). Harmonised notation with `\cref{res:P9.S5.R01}` and `\cref{res:P9.S6.R01}` ($d_{\mathrm{Fl}}, \deg_{\mathrm{Fl}}, RPA, \mathsf{x}_{\tau,i}, M(B,c).\mathrm{geoFun}$).
   - Replaced clashing local variables $p, c$ in Step~1 with $\alpha, u$; clarified continuity on $U$ via $C^2$-smoothness of the potentials $\varphi_\alpha$; expanded Step~3's uniformisation sketch; fixed the Step~3 constant-factor explanation (identifying $\mathrm{flagDeg} = c_f\Delta$ and $P_{\mathrm{Fl}} = c_{\mathrm{Fl}}\Delta$ before writing $\kappa_c = \vol(S_c)\,c_{\mathrm{Fl}}/(n_c c_f)$); added `\cref{res:P9.S6.R12.Rem}` for deep imported flag-variety and real-tower uniformisation inputs.

2. **Conventions & Definitions Block before `P9.S6.R12a.L1`:**
   - Added a complete `\paragraph{Base-setting conventions and definitions.}` defining in pure mathematics: host invariants $\mathrm{rd}_E, L_{\mathrm{val}}(H), \Lambda_B$; base component data $\mathcal{D}$ (including $S_{\mathcal{D}}, S_B, \bar{A}', K_{A'}, d_X, j'$); Hodge data $\mathcal{H}$ ($\mu, \varphi_\mu, \deg_\mu(\mathcal{H})$); compactification origins $\mathrm{Or}$ and admissibility at cutoff $B_1$ ($S_0, M'$); cusp weights $U$, $\mathrm{mean}_\mu(U)$, tied regularisations $S, S'$, component settings $X$, $I_{\mathrm{reg}}(X,B,t)$, $L(X,B)$, $\mathrm{sl}(X,B)$; and the $q'$-normalised invariants $\mathrm{ht}_{\mathrm{MU}_c}, \deg_{\mathrm{MU}_c}, \mathrm{top}_{\mathrm{MU}_c}, \deg_N, \mathrm{top}_N, \omega_N, w_{\mathrm{St}}, I_0, V_b$ for $\mathrm{MU}_c(B,p',q',t')$ and $\bar{N}_q(B,p',q',t)$.

3. **`P9.S6.R12a.L1`--`L4` and `P9.S6.R12a`:**
   - **`L1` & `R12a`:** Fixed the false hypothesis description *"Weil estimate inputs"* -> *"Weil-pairing compatibility axioms on polarised abelian schemes (\cref{res:A.9.7})"*; added full `Top.Given` / `Cmp.CmpSt` / `PB.AgreementPos` / `PtsIntegrableStatement` ambient hypotheses; eliminated the `(p', q')` letter clash by naming the Shimura signature $(p_0, q_0)$ in `FlatDegree`; replaced `K_A` with $K_{A'}$; standardised on $\mathrm{MU}_c(B,p',q',t')$; explained $3j'+1\le N,\, j'\ge 1 \implies N \ge 4 \implies B \ge 64$ in `L1` Step~3; changed *"fixed flag datum"* -> *"fixed datum"* in `L3` and `R12a`; harmonised $\mathrm{testDeg}(\Psi, N, j)$.
   - **`L2`:** Added missing ambient hypotheses; replaced erroneous $\mathrm{MA}(\bar{N}_q(t))^{d_X}$ in `(ii)` by $\mathrm{MA}(\log h_{\bar{N}_q(B,p',q',t)})$; changed `\cref{res:P9.S1.R08}` to `\cref{res:P9.S1.R22}~\textup{(b)}`; renamed local bundles $A, A'$ to $B_0, B_1$; replaced the faulty $\int v\,\mathrm{MA}(v,\dots) \le 0$ step by explicit integration by parts $\int_R v\,dd^c v \wedge \Omega_i = -\int_R dv \wedge d^c v \wedge \Omega_i \le 0$.
   - **`L3`:** Added missing `Cmp.CmpSt` / `PtsIntegrableStatement` / `PB.AgreementPos` hypotheses; rewrote Step~1 to state the `common`/`anCore`/`baseSide`/`replace` comparison structure accurately; fixed Step~2 projection formula citation `\cref{res:P9.S1.R08}` -> `\cref{res:P9.S1.R23}`.
   - **`L4`:** Explicitly required $\mathrm{rd} > 0$ (eliminating silent dependence on total `Real.log`) and separated `T.Proportional` onto `(ii)` matching `slX_lower_of_stokesAt` vs. `slope_lower_base_settings`; removed the false equation $\mathrm{MU}_q = q' \cdot \mathrm{MU}_c$ and undefined `h_I` in `(i)`'s proof, replacing them by the exact $1/q'$, $1/(q')^{d_X}$, and $1/(q')^{d_X+1}$ normalisations of the single bundle $\mathrm{MU}_c(B,p',q',t')$.
   - Added `\cref{res:P9.S6.R12a.Rem}` (`[Ledger]`) covering all non-routine imported sub-arguments in `L1`--`L3` and `R12a`.

4. **`P9.S6.R13` statement & proof:**
   - Updated the statement to inherit the full repaired ambient package of `\cref{res:P9.S6.R12}` together with `Cmp.CmpSt` and `PtsIntegrableStatement`.
   - Removed C.1/local notation clashes: eliminated $n := d_X$ in favour of $d_X$, replaced $d_{\mathrm{Fl}} \ge 1$ (`Fl.deg`) by $\deg(\mathrm{Fl}) \ge 1$, replaced undefined $d$ with $d_3 := [\Omega_3 : M(2,a).\Omega]$ and $n_2 := [\Omega_3 : \Omega_{\mathcal{D}}]$ ($n_2\deg(\mathrm{Fl}) = d_3 d_{\mathrm{Or}}$); clarified the $d_3 > 0$ cancellation and $U(\abs{\Psi},p,q) \neq 0$ check; sharpened `coverRoots` from *"finite \'etale"* to a $d_{\mathrm{Or}}$-sheeted cover parametrized by roots of a monic separable polynomial over $\cO_Y(U)$; aligned $\mathrm{testDeg}(\Psi, p+q, p)$; added `\cref{res:P9.S6.R13.Rem}` (`[Ledger]`).


---

## 8. CLOSURE (closing edit, 2026-11-30)

Ledger remarks before: 3. After: 1 (`res:P9.S6.R12a.Rem`, rewritten as the precise list of what remains). Labels `res:P9.S6.R12.Rem` and `res:P9.S6.R13.Rem` are kept on ordinary remarks ("Inputs of ...") because Appendix D (`P16_S13_a.tex`) cites them. Added results: `res:P9.S6.R12.L1`, `res:P9.S6.R12.L2`, `res:P9.S6.R12.L3`, `res:P9.S6.R13.L1` (plus the unnumbered paragraph "Riemann lattices and the ball"). No existing numbered statement changed. Build `P9_S6_d_close`: 30 pages, 0 undefined control sequences, 0 overfull boxes.

### Per Ledger item

**res:P9.S6.R12.Rem (i)** -- flag variety.
- Base metric over a point: kind 3. `GlobalTheory.T.flag_variety_model_base_metric` (STATEMENT-READ), `GlobalTheory.CompanionTheory.Ar.PB.flagModel_over_point`, `PositivityTheory.Xgp.t_c_fl_model` (PROOF-READ: builds `c_fl_model.model`, `c_fl_model.metric`; cut index N, base dimension 0). Action: sentence + pointer in the proof of R12.L2.
- Uniformisation: kind 4. `GlobalTheory.T.flag_analytic_data_uniformised` (STATEMENT-READ), `GlobalTheory.CompanionTheory.Relay.flag_analytic_data_uniformised` (PROOF-READ), `PositivityTheory.Xgp.c_unif.chart_over` (PROOF-READ), `GlobalTheory.CompanionTheory.Ar.PB.flagVarieties_flagSys` (PROOF-READ). Action: new lemma R12.L2(b), argument written for the flag variety (j = N, D_{N,N} = GL_N, Cauchy--Binet, big-cell section, strictly lower triangular Maurer--Cartan form).
- Potential/degree compatibility: kind 3. `GlobalTheory.T.realisation_potential_degree_compatibility` (STATEMENT-READ), `GlobalTheory.CompanionTheory.Ar.PB.re_pot`, `PositivityTheory.Xgp.t_re_pot`, `PositivityTheory.Xgp.re_pot.mass_eq`, `re_pot.samePot_line` (PROOF-READ: degree formula along pi_Re plus mass independence), `GlobalTheory.CompanionTheory.Ar.PB.TopProp.degFl_eq` (PROOF-READ), `TopProp.degFl_yLines` (PROOF-READ, first 30 lines: polarisation with xDeg/yDeg via `deg_abel`), `PB.degFlPoly`, `PB.yLineFl` (PROOF-READ). Action: R12.L2(c).

**res:P9.S6.R12.Rem (ii)** -- real-tower uniformisation: kind 4. `RootFieldNumerics.global_model_real_tower` (PROOF-READ), `RootFieldNumerics.Un.unif_of` (PROOF-READ), the propositions `Biholo`, `LocPer`, `Transport`, `FrameVals`, `PerMat`, `FlagImm`, `CountGen`, `PotLoc`, `PtsFam`, `GenRigid`, `RankLem`, `grLog`, `SameFl`, `IsFrames` (definitions PROOF-READ), `RootFieldNumerics.biholo_of` (PROOF-READ, lines 20--80), `RootFieldNumerics.countGen_of` (PROOF-READ), `RootFieldNumerics.flagImm_of` (PROOF-READ), `RootFieldNumerics.rankLem` (PROOF-READ: calls `GlobalTheory.CountableFibres.exists_injective_fderiv`), `ptsFam`, `locPer`, `frameVals`, `perMat_of`, `potLoc`, `genRigid_of`, `transport` (STATEMENT-READ). Action: new lemma R12.L3 with a six-step structured proof; R12 Step 3 cites it.

**res:P9.S6.R13.Rem (i)**.
- Joint ball uniformisation: kind 2. `SheetDecomposition.baseUnifEx2`, `BaseUnifEx2`, `BaseUnifEx`, `baseUnifEx`, `BaseUnif`, `BaseUnif.Locc`, `GlobalTheory.CompanionTheory.Ar.Cusp.UnivFam`, `Cusp.RiemLat`, `RiemLat.EqvBy`, `RiemLat.HasSig`, `UnivFam.Eqv`, `ballDom`, `ballPot`, `ballDens`, `SheetDecomposition.InLevel`, `GlobalTheory.CompanionTheory.Ar.FibreLat`, `FibreLatVec` (definitions PROOF-READ; the 175-declaration proof not read). Action: new lemma R12.L1 stating the form used, proof by citation (Shimura 1963, Deligne 1971, Kottwitz 1992, Mumford) + sentence that the formalization proves it; Appendix A request (a).
- Group dictionary and lattice embedding: kind 2. `GlobalTheory.T.exists_group_dictionary`, `GlobalTheory.CompanionTheory.Ar.Cusp.GroupDict` (STATEMENT-READ), `GlobalTheory.T.exists_lattice_embedding` (STATEMENT-READ). Action: R13 Step 1, classical realisation of the symmetric domain (Hua); Appendix A request (d).
- Fundamental set: kind 3. `GlobalTheory.T.exists_fundamental_set`, `UnivFam.IsFundSet`, `UnivFam.IsArith` (STATEMENT-READ). Action: R13 Step 1 sentence + pointer.
- Standard models, level dictionary: kind 3. `SheetDecomposition.stdModel_of`, `SheetDecomposition.levelDict` (STATEMENT-READ, sizes 4 and 17), `SheetDecomposition.famVol_of` (PROOF-READ, lines 78--121). Action: R13 Step 2(b) sentence + pointers.

**res:P9.S6.R13.Rem (ii)**.
- Equal index: kind 4. `PositivityTheory.EqVol.levelIndexEq`, `LevelIndexEq`, `levelIndexEq_of` (PROOF-READ), `indexEq`, `indexEq_of` (PROOF-READ), `master`, `unimod`, `fdEqual` (PROOF-READ), `IndexEq`, `CoSA`, `Divisible`, `LevelCO`, `LevelConj`, `LevelRat`, `Neat`, `IsIsotropicHermitianSetting`, `IsCO`, `rat`, `EqIdx`, `PowerScalar` (definitions PROOF-READ), `powerScalar` (PROOF-READ, first lines: z = det(g) scalar), `divisible` (PROOF-READ, first 30 lines: Eichler set of a hyperbolic pair), `coSA`, `saOpen` (STATEMENT-READ), `GlobalTheory.CompanionTheory.Ar.Cmp.levelGrp`, `adLevelGrp`, `congGrp`, `uGrp`, `AdGenus` (definitions PROOF-READ), `Cmp.relIndex_ratio_cocycle`, `Cmp.relIndex_inf_eq_of_mem_mul` (STATEMENT-READ), `SheetDecomposition.arithIdx`, `ArithIdx` (PROOF-READ), `GlobalTheory.selfDual_lattices_one_genus` (STATEMENT-READ). Action: new lemma R13.L1; R13 Step 2(c) applies it; genus via Jacobowitz (Appendix A request (b)); neatness of the level ideal by pointer.
- Moebius measure invariance: kind 3. `SheetDecomposition.MoebVol` (definition PROOF-READ), `moebVol` (STATEMENT-READ), `PositivityTheory.EqVol.fdEqual` (PROOF-READ). Action: R13 Step 2(d) sentence + pointer.

**res:P9.S6.R13.Rem (iii)**.
- `coverRoots`, `rootBranches`, `locInj`, `holNull`, `chartMeets`, `exists_sheets`: kind 3. Definitions `CoverRoots`, `RootBranches`, `LocInj`, `HolNull`, `ChartMeets` PROOF-READ; theorems STATEMENT-READ. Action: R13 Step 3, one sentence each.
- `onePiece`: kind 4. `OnePiece` (definition PROOF-READ), `onePiece` (PROOF-READ, lines 67--95: generic fibre via `generic_point_generic_fibre`, constant closure from split components, resolution of the generic fibre). Action: argument written in R13 Step 3.
- `densU`, `transferU`: kind 4. `transferU` (STATEMENT-READ), `SheetDecomposition.degMu_eq` (PROOF-READ). Action: invariant-volume-form argument written in R13 Step 3; finiteness of v by Borel--Harish-Chandra (Appendix A request (c)).

**res:P9.S6.R13.Rem (iv)**.
- `muLink`, `fibLink`, `numEq`, `numMap`, `geoTest`: kind 3. Definitions `MuLink`, `FibLink`, `NumEq`, `NumMap`, `GeoTest` PROOF-READ (first lines); `SheetDecomposition.degPush_of` PROOF-READ. Action: R13 Step 4 sentences + pointers.
- `geoPF`, `trdegU`, `fibNum`: kind 3. Definitions `GeoPF`, `TrdegU`, `FibNum` PROOF-READ. Action: R13 Step 4 sentences + pointers.
- `muMass`: kind 1. `SheetDecomposition.muMass` (PROOF-READ: tied regularisation from `cusp_weight_regularisations_tied`, limit by `height_comparison_between_models` and `measure_limit_statement_holds`, `generic_degree_eq_geometric_degree`, vertical twist at B = 0). Action: reduced to `res:P9.S6.R12a.L1`(i), `res:P9.S1.R12`, `res:A.9.14`(a)(iii); depends on the open item R12a.Rem (ii).

**res:P9.S6.R12a.Rem**.
- (iv) ball-piece decomposition: kind 1. `GlobalTheory.T.cusp_volume_left`, `ptsIntegral_eq_sum_ballDens_integrals` (STATEMENT-READ; `rhq path` shows they go through `SheetDecomposition.exists_sheets` and `transferU`). Action: L1 Step 3 cites R12.L1 and Step 3 of R13.
- (i), (ii), (iii), rest of (iv), (v), (vi): kind 5. Entry points STATEMENT-READ (`full_intersection_generic_bound`, `cusp_weight_regularisations_tied`, `intersection_system_weight_left`, `HodgeCpt.IsCuspWeight`, `Cusp.RiemLat.cuspW` (definition PROOF-READ), `exists_geometric_height_constants`, `height_comparison_between_models`, `Giv.mixed_limit`, `LogLogRegularisationSetting.IsTied`); sizes from the declaration index. Action: remark rewritten to state exactly what is not written out, with the definition of the cusp weight printed.

### DELEGATED TO THE FORMALIZATION (new pointers of this edit)

| Lean Declaration | Evidence | Why routine (or: classical result proved by the formalization) |
|---|---|---|
| `SheetDecomposition.baseUnifEx2` | STATEMENT-READ | classical complex uniformisation (kind 2), proved from scratch in the formalization; cited by literature in the text |
| `GlobalTheory.T.flag_variety_model_base_metric` | PROOF-READ (`t_c_fl_model`) | flag model over a point: base of dimension 0, unfolding of definitions |
| `GlobalTheory.T.flag_analytic_data_uniformised` | STATEMENT-READ | general version of the argument written in R12.L2(b) |
| `PositivityTheory.Xgp.c_unif.chart_over` | PROOF-READ | general version of the argument written in R12.L2(b) |
| `GlobalTheory.T.realisation_potential_degree_compatibility` | PROOF-READ (`t_re_pot`) | change of variables along a degree-1 holomorphic map and multilinearity |
| `GlobalTheory.CompanionTheory.Ar.PB.TopProp.degFl_eq` | PROOF-READ | polarisation identity for multidegrees, stated in the text |
| `RootFieldNumerics.biholo_of` | PROOF-READ (partial) | step (1) of R12.L3, idea in the text (ample sections express coordinates holomorphically) |
| `RootFieldNumerics.ptsFam` | STATEMENT-READ | reading off complex points from the realisation |
| `RootFieldNumerics.locPer` | STATEMENT-READ | local holomorphic families of fibre lattices from R12.L1(b) |
| `RootFieldNumerics.frameVals` | STATEMENT-READ | comparison of Hodge form and Riemann form in the Appell--Humbert uniformisation |
| `RootFieldNumerics.perMat_of` | STATEMENT-READ | construction of period matrices from frames; formula stated in the text |
| `RootFieldNumerics.potLoc` | STATEMENT-READ | potentials as sums of log Hodge norms of graded pieces, from the definition of the realisation |
| `RootFieldNumerics.genRigid_of`, `RootFieldNumerics.countGen_of` | STATEMENT-READ / PROOF-READ | countability argument written in step (5) of R12.L3 |
| `GlobalTheory.CountableFibres.exists_injective_fderiv` | STATEMENT-READ | constant rank theorem (classical; Appendix A request (e)) |
| `RootFieldNumerics.flagImm_of`, `RootFieldNumerics.Un.unif_of` | PROOF-READ | Gauss decomposition argument written in step (6); assembly |
| `PositivityTheory.EqVol.levelCO`, `levelConj`, `levelRat` | STATEMENT-READ | compactness/openness of level groups; conjugation of level groups by a genus element; neatness forces det 1 (argument in text) |
| `PositivityTheory.EqVol.coSA` | STATEMENT-READ | strong approximation (A.4.4(a)) applied to cosets |
| `GlobalTheory.CompanionTheory.Ar.Cmp.relIndex_inf_eq_of_mem_mul` | STATEMENT-READ | coset counting, argument in text |
| `GlobalTheory.CompanionTheory.Ar.Cmp.relIndex_ratio_cocycle` | STATEMENT-READ | index identity for commensurable subgroups |
| `PositivityTheory.EqVol.divisible` | PROOF-READ (partial) | Eichler generation of SU (classical; Appendix A request (f)) |
| `PositivityTheory.EqVol.powerScalar` | PROOF-READ | z = det(g) scalar, g^N = z s |
| `PositivityTheory.EqVol.unimod` | PROOF-READ | the modular-character argument written in R13.L1 step (3) |
| `GlobalTheory.T.exists_group_dictionary`, `GlobalTheory.T.exists_lattice_embedding` | STATEMENT-READ | classical symmetric-domain dictionary (Appendix A request (d)) |
| `GlobalTheory.T.exists_fundamental_set` | STATEMENT-READ | measurable fundamental set for a countable properly discontinuous action |
| `SheetDecomposition.stdModel_of`, `SheetDecomposition.levelDict` | STATEMENT-READ | coordinates for the group dictionary; congruence conditions in matrix form |
| `GlobalTheory.selfDual_lattices_one_genus` | STATEMENT-READ | Jacobowitz local classification + Landherr (Appendix A request (b)) |
| `PositivityTheory.EqVol.neat_of_split` | STATEMENT-READ (from its use in `famVol_of`) | neatness of the level ideal from M >= 3, m mbar = (M), m + mbar = O_E |
| `SheetDecomposition.arithIdx` | PROOF-READ | assembly of Step 2(c) |
| `SheetDecomposition.moebVol` | STATEMENT-READ | equal measure of fundamental domains of commensurable groups of equal index |
| `SheetDecomposition.coverRoots`, `rootBranches`, `locInj`, `holNull`, `chartMeets`, `exists_sheets` | STATEMENT-READ | primitive element; holomorphic implicit function theorem; free proper action; null zero sets; density; assembly |
| `SheetDecomposition.onePiece` | PROOF-READ (partial) | connectedness argument written in Step 3 |
| `SheetDecomposition.densU`, `SheetDecomposition.transferU` | STATEMENT-READ | invariant-volume-form argument written in Step 3 |
| `GlobalTheory.T.cusp_weight_integrable_on_fundamental_set` | STATEMENT-READ | integrability of rho_ball (finite covolume; Appendix A request (c)); the cusp-weight part stays open in R12a.Rem (iv) |
| `SheetDecomposition.muLink`, `fibLink`, `numEq`, `numMap`, `geoTest` | STATEMENT-READ | valuation-by-valuation comparison of generators; invariance and field-degree scaling of algebraic intersection numbers; expansion of the test polynomial |
| `SheetDecomposition.geoPF`, `trdegU`, `fibNum` | STATEMENT-READ | product formula for algebraically independent fibre coordinates; transcendence degree count; fibre number depends only on (|Psi|,p,q) |
| `SheetDecomposition.muMass` | PROOF-READ | reduction to L1(i), P9.S1.R12 and A.9.14(a)(iii), as written |
| `SheetDecomposition.degPush_of` | PROOF-READ | assembly of Step 4 (already narrated in the text) |
| `GlobalTheory.T.cusp_volume_left`, `GlobalTheory.T.ptsIntegral_eq_sum_ballDens_integrals` | STATEMENT-READ | same sheet decomposition and transfer as R13 Step 3 |

### Editors' items, flagged proofs, status sentences
No lines addressed to the editors in this evidence file; no Part 9 audit file; the referee review lists no unrepaired findings. One status phrase ("not yet written out") in the new remark was rephrased. The FlatDegree hypothesis of L1 is proved as `res:P9.S7.R15`; the printed hypothesis is kept as in the Lean root.

---

## CLOSURE (PASS 2)

Ledger remarks before Pass 2: 1 (`res:P9.S6.R12a.Rem`, 6 items). Ledger remarks after Pass 2: 0 (`res:P9.S6.R12a.Rem` rewritten as an ordinary remark "Inputs of \cref{res:P9.S6.R12a}" pointing to the six new lemmas `res:P9.S6.R12a.L5`--`res:P9.S6.R12a.L10`). Build `P9_S6_d_close`: 36 pages (was 30), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt.

### Per Ledger item resolved in Pass 2
- `res:P9.S6.R12a.Rem` (i) (`GlobalTheory.T.full_intersection_generic_bound`, `dom=114`): kind (4) real argument. PROOF-READ `FullIntersectionGenericBound.lean` (`exists_componentData_origin`) and `GlobalSncChartSystem.lean` (`exists_geo`, `exists_base`, `exists_patches_of_res`, `vb_shrink`, `toS0`). Added `res:P9.S6.R12a.L5`; cited in `res:P9.S6.R12a`~(i) and Step~3 of `res:P9.S6.R13`.
- `res:P9.S6.R12a.Rem` (ii) (`GlobalTheory.T.cusp_weight_regularisations_tied`, `dom=687`): kind (4) real argument. PROOF-READ `CuspWeightRegularisationsTied.lean`, `CuspIntersectionPositive.lean` (`near_all`, `chart_formula`, `point_formula`, `unit_factor`), `LogDetEigenFramePlurisubharmonic.lean`, `CuspIntersectionLimit.lean` (`near_bdd`, `logSize_le`), `RiemannFormLowerBoundNearCusp.lean` (`uLogBound`), `ExistsPhiNormSq.lean` (`lower_centre`), `ExistsRegularizationSetting.lean`, `ExistsTiedRegularSetting.lean`. Added `res:P9.S6.R12a.L6`; cited in `res:P9.S6.R12a.L1`~(i) and `res:P9.S6.R13.Rem`.
- `res:P9.S6.R12a.Rem` (iii) (`GlobalTheory.T.exists_geometric_height_constants`, `dom=569`): kind (4) real argument. PROOF-READ `ExistsGeometricHeightConstants.lean`, `IntersectionDegreeLower.lean`, `IntersectionDegreeUpper.lean`, `HodgeCompCoverCmSigns.lean`, `HeightBoundFullIntersectionSystem.lean` (`posU_of_nefOnFibres`), `CuspHeightUpper.lean` (`htU_of_given`), `PhiDegFibLatLeOfIsOFamilyOfIsAdapted.lean`, `HeightComparisonGlobalModel.lean`. Added `res:P9.S6.R12a.L7`; cited in `res:P9.S6.R12a.L1`~(ii)(a),(b).
- `res:P9.S6.R12a.Rem` (iv) (`GlobalTheory.CompanionTheory.Ar.Cusp.group_mean_logPlus_le` `dom=65`, `GlobalTheory.T.cusp_weight_integrable_on_fundamental_set` `dom=153`): kind (4) real argument. PROOF-READ `FirstMinimumIntegralBound.lean` (`group_mean_logPlus_le`, `lintegral_logPlus_le_of_mass`) and `CuspWeightIntegrableOnFundamentalSet.lean` (`fund_set_mean_cuspW`, `weighted_mean`). Added `res:P9.S6.R12a.L8`; cited in `res:P9.S6.R12a.L1` Step~3.
- `res:P9.S6.R12a.Rem` (v) (`GlobalTheory.T.height_comparison_between_models`, `Giv.mixed_limit`, `NbarLeviChart.of_reg`, `ModelDimension.abelian_cm_stokes_identity`): kind (4) real argument. PROOF-READ `HeightComparisonBetweenModels.lean`, `TopMixedLimitOfResolution.lean`, `StNbarLeviChartReg.lean`, `AbelianCmStokesIdentity.lean`, `PStokesLimit.lean`, `PStokesStep.lean`. Added `res:P9.S6.R12a.L9`; cited in `res:P9.S6.R12a.L2`~(i),(iii) and `res:P9.S6.R12a.L3` Step~2.
- `res:P9.S6.R12a.Rem` (vi) (`LevelTowerAlt.good_origin_tower_height`, `GlobalTheory.T.good_origin_intersection_relay`): kind (4) real argument. PROOF-READ `GoodOriginTowerHeight.lean`, `GoodOriginIntersectionRelay.lean`, `PullDegSum.lean` (`Comparison2.common`), `SmoothLogSub.lean` (`Comparison2.position_zero`, `replace`), `TendstoEpsT.lean` (`Comparison2.anCore`), `LvExtCancel.lean`, `PullCst.lean` (`Comparison2.tie_of`). Added `res:P9.S6.R12a.L10`; cited in `res:P9.S6.R12a.L3` Step~1.

### DELEGATED TO THE FORMALIZATION (Pass 2)

| Lean Declaration | Evidence | Scope / Why Routine |
|---|---|---|
| `GlobalTheory.CompanionTheory.Ar.GeoModel.exists_base` | PROOF-READ | Torsion-adjoined resolution and SNC model over $\Omega/\Omega_0$ paralleling `res:P9.S6.R04.L1` and `L4` |
| `GlobalTheory.T.hodge_cpt_projective_model` | STATEMENT-READ | Projective Hodge compactification lift over $S_0\cup S_1$ with $R=4$ |
| `GlobalTheory.T.lattice_eigen_vector_bundle`, `lattice_glue_over_primes` | STATEMENT-READ | Splitting of de Rham eigenlattices away from $\mathrm{disc}(E)$ and gluing with Hodge--Tate co-lattices over $S_0$ |
| `GlobalTheory.T.lattice_frames_away_prime`, `exists_block_refinement_lines`, `vertical_divisor_degree` | STATEMENT-READ | Frame-change determinant line bundle $\Delta_r$ at $r\in S_1$ and vertical divisor presentation on block refinement |
| `GlobalTheory.T.snc_model_boundary_coords`, `exists_torus_stable_snc_charts`, `exists_positive_hermitian_line`, `exists_chart_bundle`, `pair_lattice_degree_bound`, `component_data_intersection_sum` | STATEMENT-READ | Packaging SNC charts, ample bundle $\bar{A}'$, chart vector bundles, and Hodge datum $\mathcal H$ |
| `GlobalTheory.CompanionTheory.Ar.exists_componentData_origin` | PROOF-READ | Final record assembly for `ComponentData`, `HodgeData`, and `CptOrigin` |
| `GlobalTheory.T.intersection_system_weight_left` | STATEMENT-READ | Non-negativity, torus invariance, and conjugation invariance of $U$ from definition |
| `GlobalTheory.T.component_data_hodge_bound` | STATEMENT-READ | Local affine chart lift to holomorphic period family `ActPeriods` |
| `GlobalTheory.CompanionTheory.Ar.Cusp.CorrPsh.chart_formula` | PROOF-READ | Algebraic assembly of `point_formula` and `unit_factor` on a local chart |
| `GlobalTheory.T.cusp_submodules_locally_finite`, `log_det_cusp_frame_plurisubharmonic` | STATEMENT-READ | Local finiteness of $\mathrm{nz}_\sigma(I)\le 1$ and psh of $\log\det\mathrm{Gram}-\log\mathrm{nz}_\sigma(I)$ |
| `GlobalTheory.T.log_det_eigen_frame_plurisubharmonic` | PROOF-READ | Pointwise max of finitely many psh functions written in `L6` Step~1 |
| `GlobalTheory.T.riemann_form_lower_bound_near_cusp`, `LevelTowerAlt.lower_centre`, `exists_phiNormSq`, `psh_log_growth_bounded_near_puncture` | PROOF-READ / STATEMENT-READ | Logarithmic period bounds, monodromy limit positivity, and psh extension across punctures written in `L6` Step~2 |
| `GlobalTheory.T.exists_regularization_of_hodge_metric`, `exists_regularization_setting` | PROOF-READ | Log-singular regularisation (`res:A.9.14`) and chart mollification (`BoundedChartComparison`) |
| `GlobalTheory.T.intersection_datum_degree_sum`, `hodge_comp_cover_primes`, `hodge_comp_cover_cm_signs` | PROOF-READ / STATEMENT-READ | Expressing $\mu_{\mathrm{tw}}(B)$ as eigenlattice determinant and applying `res:P9.S6.R08` on a flag cover |
| `GlobalTheory.T.uniform_levi_positivity_on_charts`, `regularized_levi_lower_bound_eventually` | STATEMENT-READ | Uniform strict Levi positivity of $\bar{A}'$ and tied Levi lower tail of $S'$ |
| `GlobalTheory.T.small_points_over_number_field`, `sum_log_prime_div_pred_le_log` | STATEMENT-READ | Lifting arithmetic points to integral points and Mertens' prime-sum bound (`res:A.1.4`) |
| `GroundTheory.Heights2.Heights.FiniteCovolume.ArithmeticCovolumeFinite.full`, `ScalingLaw.full` | STATEMENT-READ | Finite covolume (Borel--Harish-Chandra) and Haar scaling homogeneity on $G_\infty$ |
| `GlobalTheory.T.first_minimum_attained_with_bounds`, `cm_field_small_integral_basis`, `fundamental_set_to_fundamental_domain`, `first_minimum_and_cusp_weight_bounds` | STATEMENT-READ | Short-vector count, small integral basis, quotient-measure transfer, and pointwise $U$ upper bound |
| `GlobalTheory.CompanionTheory.Ar.Cusp.BallMean.weighted_mean` | PROOF-READ | Probability-measure integrability and mean deduction from `group_mean_logPlus_le` |
| `GlobalTheory.T.intersection_number_metric_change`, `regularized_weight_psh_and_bounds` | STATEMENT-READ | Metric-change telescoping and chartwise psh/growth bounds for tied log-log regularisations |
| `GroundTheory.Heights2.Heights.LowerBoundFree.APrimeChartMargin.proof`, `NbarSemipos.proof`, `StokesLimitTp.proof`, `StokesLimitT.proof`, `StokesLimitEps.proof` | STATEMENT-READ / PROOF-READ | Velocity margin, chart semipositivity assembly, and the three limit steps written in `L9` |
| `LevelTowerAlt.Comparison2.join_normal`, `GlobalTheory.T.hodge_cpt_field_extension`, `hodge_cpt_multihomog_form`, `line_isomorphism_defect_function` | STATEMENT-READ | Common normal coordinate join, field extension of Hodge compactification, and interior form $\beta$ |
| `LevelTowerAlt.Comparison2.position_zero`, `root_eq`, `tie_of` | PROOF-READ | Single-slot defect convergence, flat-twist identification, and final relay assembly |

---

## PASS 2 REFEREE

- **Referee report:** `E:/Riemann Hypothesis/paper/tex/reviews/closure/P9_S6_d.referee2.md`.
- **Lean & label verification:** All 207 unique Lean names in `P9_S6_d.tex` verified in `decls.sqlite`; all Pass 2 added results (`res:P9.S6.R12a.L5`--`L10`, `res:P9.S6.R12a.Rem`) audited against `sig`/`src`.
- **Repairs applied in `P9_S6_d.tex`:**
  - `res:P9.S6.R12a.L5`: added the `IsCptGen` bijective-stalk/injective-specialisation conditions on $\xi_0$ and clarified `Or.𝔐.OmVB` as the Hodge--Tate co-lattice bundle condition over $S_0$.
  - `res:P9.S6.R12a.L6`: defined $\mathrm{nz}_\sigma(I)$ explicitly in the statement (`RiemLat.nz`/`nzOf`).
  - `res:P9.S6.R12a.L8`: strengthened $(a_i)$ to a $\Q$-basis $(a_i)_{i=1}^{[E:\Q]}$ of $E$ in $\cO_E$; renamed Haar measure $\mu$ to $\mu_{\mathrm{Haar}}$ to eliminate clash with the Hodge bundle $\mu$; defined $\lambda_1(R)$, $h$, and $\pi$; fixed proof exponent $(3t/\lambda_1)^a \to (3t/\lambda_1)^{a_{\mathrm{cnt}}}$.
  - `res:P9.S6.R12a.L9`: added missing `PtsIntegrableStatement` hypothesis (`\cref{res:P9.S1.R06}`).
- **Post-repair build (`P9_S6_d_g`):** OK, 36 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 0pt).

## EDITORIAL, 2 DEC 2026

Editorial pass ED9_a (Appendix A citations; no requests were addressed to this file).

- `res:A.1.11`(b) cited at the constant rank theorem in Step (6) of the proof of `res:P9.S6.R12.L3` (holomorphic map with countable fibres on a non-empty open set has a point of injective differential).
- `res:A.6.17` cited: (b) at Borel--Harish-Chandra in the proof of `res:P9.S6.R12a.L8`(i) (finite Haar covolume in $G_\infty$) and in Step 3 of the proof of `res:P9.S6.R13` (finite invariant volume of fundamental sets in the product of balls; Annals reference dropped); (a) in Step 1 of the proof of `res:P9.S6.R13` (Hua's realisation; the invariant density $\det(1-Z^*Z)^{-(p+q)}$ matches $\rho_{\mathrm{ball},k}$; Hua reference dropped).
- `res:A.4.40`(c),(d),(e) cited in Step 2(c) of the proof of `res:P9.S6.R13` (self-dual lattices for one form over $E$ with $E/E^+$ unramified at all finite places are locally isometric, hence in one genus; Jacobowitz reference shortened to the name). Part (e) is named because the formalization's self-duality is for the alternating trace form: Lean read `GlobalTheory.selfDual_lattices_one_genus` (src; its hypothesis `hdual` allows hermitian self-duality or unimodularity of the trace form `EFf xi G`), `SheetDecomposition.ArithIdx` and `SheetDecomposition.StdModel` (src; $G$ is Hermitian, `cc (G a b) = G b a`, and the PEL form is `EFf (-xi) G` with $\bar\xi=-\xi$). Observed, not changed (reported to the chief editor): Step 2(b) calls $G,G'$ "skew-Hermitian Gram matrices", whereas in the Lean $G$ is Hermitian (the skew-Hermitian matrix is $\xi G$), and `res:P9.S6.R13.L1` is applied with $J=G$, which requires $J^{T}=c(J)$.
- `res:A.4.41` cited in Step (3) of the proof of `res:P9.S6.R13.L1`; the text keeps its (formalized) generation by Eichler transformations attached to a hyperbolic pair, and the entry supplies the classical form used, generation by unipotent elements with $n$-th roots. Lean read: `PositivityTheory.EqVol.divisible` (src): it proves generation of $\SU(J)(F)$ by the Eichler set of a hyperbolic pair and divisibility, so the text's wording stands.
- No printed statement changed.
- Build: `P9_S6_d_ed2`, 0 undefined control sequences, 0 multiply defined labels.
