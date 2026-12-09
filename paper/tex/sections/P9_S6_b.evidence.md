# Evidence Report — Chunk `P9_S6_b`

- **Units covered (in file order)**:
  - `P9.S6.R06` (*Regularised metrics: convergence, coefficients, agreement, semipositivity*), together with helper lemmas `P9.S6.R06.L1`, `P9.S6.R06.L2`, `P9.S6.R06.L3`, `P9.S6.R06.L4` (tracing queue: `GlobalTheory.CompanionTheory.Ar.Giv.lemmaETailMass` and `GroundTheory.Heights₂.Heights.ForSecondHalf.RegSection.full`).
  - `P9.S6.R08` (*Fibrewise nefness (M1, M2, ANef, I7, I3)*), together with helper lemmas `P9.S6.R08.L1`, `P9.S6.R08.L2`, `P9.S6.R08.L3`, `P9.S6.R08.L4` (tracing queue: `GlobalTheory.T.eigen_flag_slope_bound`, `GlobalTheory.T.curve_lie_eigen_degree`, `GlobalTheory.T.function_field_degree_eq`).
- **Output files**:
  - `E:/Riemann Hypothesis/paper/tex/sections/P9_S6_b.tex`
  - `E:/Riemann Hypothesis/paper/tex/sections/P9_S6_b.evidence.md`
- **Compilation verification**:
  - Command: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P9_S6_b.tex" --name P9_S6_b`
  - Result: `OK  P9_S6_b  pages=22  pdf=E:\Riemann Hypothesis\paper\tex\build\P9_S6_b\main.pdf`
  - Diagnostics: `undefined references (expected for other sections): 65 | undefined control sequences: 0 | multiply defined labels: 0 | overfull boxes > 10pt: 0 (max 10pt)`
  - Page budget: **22 pages** compiled (expansion from 19 pre-repair pages due to reconstructing all full `RegChartData` axioms, `(ii)` of `P9.S6.R06.L1`, `t_lemma_v`, `geoNum_one_eq_coordDeg`, `curve_lattice_degree_formula`, and `root_origin_weight_identity` directly in the text rather than delegating them) vs. planned `18.0` pages (`10.0 + 8.0`).

---

## 1. Lean Declarations Inspected

### 1.1 Declarations for `P9.S6.R06` and Helper Lemmas `L1`–`L4`

| Declaration | Source Location | Inspection Status | Role |
|---|---|---|---|
| `GlobalTheory.T.mixed_integral_tendsto_off_divisor` | `Development/AutomorphicSpectrum/Proofs/MetricProofs/MixedIntegralTendstoOffDivisorStatement.lean:10-12` | `PROOF-READ` | Root statement in `lean_roots` (`P9.S6.R06.L2`) |
| `GlobalTheory.CompanionTheory.Ar.Giv.mixed_integral_tendsto_of_C2_off_divisor` | `Development/AutomorphicSpectrum/Proofs/MetricProofs/MixedIntegralTendstoOffDivisor.lean:213-338` | `PROOF-READ` | Inclusion–exclusion + chart exhaustion convergence (`P9.S6.R06.L2`) |
| `GlobalTheory.CompanionTheory.Ar.Giv.Conv.position_tail` | `Development/AutomorphicSpectrum/Proofs/MetricProofs/MixedIntegralTendstoOffDivisor.lean:53-113` | `PROOF-READ` | Uniform tail bound for each subset $T$ (`P9.S6.R06.L2`) |
| `GlobalTheory.CompanionTheory.Ar.Giv.conv_chart_integral` | `Development/AutomorphicSpectrum/Proofs/MetricProofs/MixedIntegralRegularizedConvergence.lean:50-214` | `PROOF-READ` | Exhaustion by $E_n$ + dominated convergence (`P9.S6.R06.L2`) |
| `GlobalTheory.CompanionTheory.Ar.Giv.conv_dens_of_open` | `Development/AutomorphicSpectrum/Proofs/MetricProofs/ConvDensOfOpen.lean:27-132` | `PROOF-READ` | Uniform convergence of Monge–Ampère densities on compact sets (`P9.S6.R06.L2`) |
| `GlobalTheory.T.mixed_energy_uniform_bound` | `Development/AutomorphicSpectrum/Proofs/MetricProofs/MixedEnergyUniformBoundStatement.lean:10-12` | `PROOF-READ` | Uniform tail log bound wrapper (`P9.S6.R06.L1`) |
| `GlobalTheory.CompanionTheory.Ar.Giv.tailLogProducts` | `Development/AutomorphicSpectrum/Proofs/MetricProofs/MixedEnergyUniformBound.lean:32-101` | `PROOF-READ` | Construction of $(L,s)$ + rescaling to `TailLogBound` (`P9.S6.R06.L1`) |
| `GroundTheory.Heights₂.Heights.ForSecondHalf.RegSection.full` | `GroundTheory/HeightsAndTheta/Heights/SemipositiveHeights/TailBound.lean:42-53` | `PROOF-READ` | Smooth potential & section from regular chart data (`P9.S6.R06.L1`) |
| `GroundTheory.Heights₂.Heights.ForSecondHalf.ListTailLog.of_lemmaETailMass` | `GroundTheory/HeightsAndTheta/Heights/SemipositiveHeights/TailBound.lean:59-62` | `PROOF-READ` | Converts tail mass decay to tail log decay (`P9.S6.R06.L1`) |
| `GlobalTheory.CompanionTheory.Ar.Giv.lemmaETailMass` | `Development/AutomorphicSpectrum/Proofs/MetricProofs/LemmaETailMass.lean:16-20` | `PROOF-READ` | Tracing-queue target (`P9.S6.R06.L1`) |
| `GroundTheory.Heights₂.Heights.AnalyticLimit.LemmaETailMass.proof` | `GroundTheory/HeightsAndTheta/Heights/AnalyticLimit/PLemmaETailMass.lean:13-55` | `PROOF-READ` | Main proof of tail mass bound (`P9.S6.R06.L1`) |
| `GroundTheory.Heights₂.Heights.AnalyticLimit.LemmaETrunc.proof` | `GroundTheory/HeightsAndTheta/Heights/AnalyticLimit/PLemmaETrunc.lean:14-104` | `PROOF-READ` | Smooth truncation $v_{R,i}$ (`P9.S6.R06.L1`) |
| `GroundTheory.Heights₂.Heights.AnalyticLimit.LemmaETruncMass.proof` | `GroundTheory/HeightsAndTheta/Heights/AnalyticLimit/PLemmaETruncMass.lean:36-204` | `PROOF-READ` | Monotone exhaustion and mass transfer (`P9.S6.R06.L1`) |
| `GroundTheory.Heights₂.Heights.AnalyticLimit.LemmaETruncTail.proof` | `GroundTheory/HeightsAndTheta/Heights/AnalyticLimit/PLemmaETruncTail.lean:33-145` | `PROOF-READ` | Combines barrier weight, rescaling, telescoping (`P9.S6.R06.L1`) |
| `GroundTheory.Heights₂.Heights.AnalyticLimit.LemmaEWeight.proof` | `GroundTheory/HeightsAndTheta/Heights/AnalyticLimit/PLemmaEWeight.lean:267-274` | `PROOF-READ` | Barrier weight $w_l$ existence (`P9.S6.R06.L1`) |
| `GroundTheory.Heights₂.Heights.AnalyticLimit.LemmaEScale.proof` | `GroundTheory/HeightsAndTheta/Heights/AnalyticLimit/PLemmaEScale.lean:69-115` | `PROOF-READ` | Rescaling by $M = C_1\log R_0 + 2$ (`P9.S6.R06.L1`) |
| `GroundTheory.Heights₂.Heights.AnalyticLimit.LemmaEEnergy.proof` | `GroundTheory/HeightsAndTheta/Heights/AnalyticLimit/PLemmaEEnergy.lean:46-94` | `PROOF-READ` | Telescoping Stokes bound (`P9.S6.R06.L1`) |
| `GlobalTheory.T.agreement_positive` | `Development/AutomorphicSpectrum/Proofs/MetricProofs/AgreementPositiveStatement.lean:8-10` | `PROOF-READ` | Root statement (`P9.S6.R06.L3`) |
| `GlobalTheory.CompanionTheory.Ar.PB.Agreement` | `Development/AutomorphicSpectrum/Statements/MetricStatements/AgreementIffGuarded.lean:43-51` | `PROOF-READ` | `Agreement` predicate in `lean_roots` |
| `GlobalTheory.CompanionTheory.Ar.PB.AgreementPos` | `Development/AutomorphicSpectrum/Statements/GeometryStatements/AgreementPos.lean:11-18` | `PROOF-READ` | `AgreementPos` predicate (`P9.S6.R06.L3`) |
| `GlobalTheory.CompanionTheory.Ar.PB.agreementPos` | `Development/AutomorphicSpectrum/Proofs/MetricProofs/AgreementPositive.lean:57-93` | `PROOF-READ` | Quantitative convergence and $O(s)$ agreement (`P9.S6.R06.L3`) |
| `GlobalTheory.CompanionTheory.Ar.PB.agree_cauchy` | `Development/AutomorphicSpectrum/Proofs/MetricProofs/AgreementPositive.lean:34-56` | `PROOF-READ` | Cauchy bound on `num_I` (`P9.S6.R06.L3`) |
| `GlobalTheory.CompanionTheory.Ar.PB.limRate` | `Development/AutomorphicSpectrum/Proofs/MetricProofs/LimRateMulLogSqLe.lean:22-78` | `PROOF-READ` | $(\log\log(1/t))^2/\log(1/t)\le 4s$ for $t=\exp(-1/s^2)$ |
| `GlobalTheory.CompanionTheory.Ar.PB.signed_rate` | `Development/AutomorphicSpectrum/Proofs/MetricProofs/MongeAmpereRegularizationLogLogBound.lean:143-305` | `PROOF-READ` | Inclusion–exclusion $L^1$ Monge–Ampère rate (`P9.S6.R06.L3`) |
| `GlobalTheory.CompanionTheory.Ar.PB.num_sub_num` | `Development/AutomorphicSpectrum/Proofs/MetricProofs/IntersectionDifferenceTelescopingIntegral.lean:143-208` | `PROOF-READ` | Telescoping formula for $\mathrm{num}_I(t,w)-\mathrm{num}_I(t',w)$ |
| `GlobalTheory.T.monge_ampere_regularization_log_log_bound` | `Development/AutomorphicSpectrum/Proofs/MetricProofs/MongeAmpereRegularizationLogLogBoundStatement.lean:9-11` | `STATEMENT-READ` | Wrapper for `PB.Inputs` component |
| `GlobalTheory.T.intersection_difference_telescoping_integral` | `Development/AutomorphicSpectrum/Proofs/MetricProofs/IntersectionDifferenceTelescopingIntegralStatement.lean:7-9` | `STATEMENT-READ` | Wrapper for `PB.Inputs` component |
| `GlobalTheory.T.coefficients'` | `Development/AutomorphicSpectrum/Proofs/MetricProofs/CoefficientsStatement.lean:7-9` | `PROOF-READ` | Wrapper for `PB.Coefficients` (`P9.S6.R06.L4`) |
| `GlobalTheory.CompanionTheory.Ar.PB.Coefficients` | `Development/AutomorphicSpectrum/Statements/MetricStatements/AgreementIffGuarded.lean:61-75` | `PROOF-READ` | `Coefficients` predicate (`P9.S6.R06.L4`) |
| `GlobalTheory.CompanionTheory.Ar.PB.Top.coefficients` | `Development/AutomorphicSpectrum/Proofs/MetricProofs/Coefficients.lean:26-83` | `PROOF-READ` | Coefficient height-independence proof (`P9.S6.R06.L4`) |
| `GlobalTheory.CompanionTheory.Ar.PB.abs_num_sub_num_le` | `Development/AutomorphicSpectrum/Proofs/MetricProofs/RealisationHeightIndependence.lean:294-365` | `PROOF-READ` | Vertical perturbation on `num_I` (`P9.S6.R06.L4`) |
| `GlobalTheory.T.realisation_height_independence` | `Development/AutomorphicSpectrum/Proofs/MetricProofs/RealisationHeightIndependenceStatement.lean:7-9` | `STATEMENT-READ` | Wrapper for `abs_num_sub_num_le` |
| `GlobalTheory.T.intersection_vertical_perturbation_bound` | `Development/AutomorphicSpectrum/Proofs/MetricProofs/IntersectionVerticalPerturbationBoundStatement.lean:7-9` | `STATEMENT-READ` | Wrapper for `PB.lemma_v_lines` (`P9.S6.R06.L4`) |
| `GlobalTheory.T.real_tower_conv_I2` | `Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/RealTowerConvI2Statement.lean:8-10` | `PROOF-READ` | Root statement in `lean_roots` (`P9.S6.R06` (a),(b)) |
| `GlobalTheory.CompanionTheory.Ar.Top.real_tower_convergence_I2` | `Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/RealTowerConvI2.lean:86-128` | `PROOF-READ` | Proof of `Conv ∧ I2` |
| `GlobalTheory.T.real_tower_I1` | `Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/RealTowerI1Statement.lean:8-10` | `PROOF-READ` | Root statement in `lean_roots` (`P9.S6.R06` (c)) |
| `GlobalTheory.CompanionTheory.Ar.Top.TowerOverReals.tower_I1_of_reference_linked` | `Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/RealTowerI1.lean:79-134` | `PROOF-READ` | Proof of `I1` from `RefLinked` |
| `GlobalTheory.T.real_tower_A1` | `Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/RealTowerA1Statement.lean:7-9` | `PROOF-READ` | Root statement in `lean_roots` (`P9.S6.R06` (d)) |
| `GlobalTheory.CompanionTheory.Ar.Top.tower_A1_of_real_tower` | `Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/RealTowerA1.lean:9-13` | `PROOF-READ` | Wrapper to `real_tower_mean_slope_condition` |
| `RootFieldNumerics.real_tower_mean_slope_condition` | `Development/WeilBound/CoreStatements/FlagImmersions/RealTowerMeanSlopeCondition.lean:148-230` | `PROOF-READ` | Main proof of `A1` (`P9.S6.R06` (d)) |
| `RootFieldNumerics.A1.comp_psh` | `Development/WeilBound/CoreStatements/FlagImmersions/RealTowerMeanSlopeCondition.lean:41-143` | `PROOF-READ` | Lifting psh property along resolution to cone |
| `RootFieldNumerics.A1.psh_sum_potentials_small_parameter` | `Development/WeilBound/CoreStatements/FlagImmersions/PshSumPotentialsSmallParameter.lean:48-126` | `PROOF-READ` | Base-level psh for small $s>0$ |
| `RootFieldNumerics.Levi.levi_nonneg` | `Development/WeilBound/CoreStatements/FlagImmersions/DifferentiableAtAffCoord.lean:170-235` | `PROOF-READ` | Cone-tangent Levi form lower bound |
| `GlobalTheory.CompanionTheory.Ar.Top.RootNum.arith_degrees` | `Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/RealTowerArithAgreement.lean:333-348` | `PROOF-READ` | Agreement identity between `ar_t` / `PP` and `FT_I` / `PB_I` |
| `GlobalTheory.T.real_tower_arith_agreement` | `Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/RealTowerArithAgreementStatement.lean:7-9` | `STATEMENT-READ` | Wrapper statement for `arith_degrees` |
| `GlobalTheory.CompanionTheory.Ar.Top.RealTower`, `PB.Inputs` | `RefLinked.lean:23-31`, `MetricsProjectionFormulaNef.lean:302-311` | `PROOF-READ` | Structure/def declarations |
| `GlobalTheory.CompanionTheory.Ar.Top.RootTower.{Conv,I1,I2,A1}` | `Development/AutomorphicSpectrum/Definitions/DivisibilityTowers/Proportional.lean:65-81` | `PROOF-READ` | Definitions in `lean_roots` |
| `GlobalTheory.T.arith_functional_lipschitz_weights`, `GlobalTheory.CompanionTheory.Ar.Top.linA_pow_continuous_lipschitz` | `ArithFunctionalLipschitzWeightsStatement.lean:6-8`, `ArithFunctionalLipschitzWeights.lean:9-11` | `STATEMENT-READ` | Checked scope: belongs to `P9.S7.R02` |

### 1.2 Declarations for `P9.S6.R08` and Helper Lemmas `L1`–`L4`

| Declaration | Source Location | Inspection Status | Role |
|---|---|---|---|
| `GlobalTheory.T.eigen_flag_slope_bound` | `Development/AutomorphicSpectrum/Proofs/AlgebraProofs/EigenFlagSlopeBoundStatement.lean:7-9` | `PROOF-READ` | Tracing-queue target (`P9.S6.R08.L1`) |
| `GlobalTheory.CompanionTheory.Ar.Crv.LmuDeg.lmuNum_nonneg_of_conjData` | `Development/AutomorphicSpectrum/Proofs/AlgebraProofs/EigenFlagSlopeBound.lean:46-77` | `PROOF-READ` | Combines Frobenius bound, conjugate eq, Abel (`P9.S6.R08.L1`) |
| `GlobalTheory.CompanionTheory.Ar.Crv.FrobEst.frob_estimate` | `Development/AutomorphicSpectrum/Proofs/AlgebraProofs/LieSubDegreeBoundByDual.lean:22-61` | `PROOF-READ` | $(p-2)\deg_{\mathcal L}(W)\le \deg(\mathcal L^\vee)$ |
| `GlobalTheory.CompanionTheory.Ar.Crv.ConjEq.subDeg_eig_conj`, `hodge_eq`, `conj_eq` | `Development/AutomorphicSpectrum/Proofs/AlgebraProofs/ConjugateEigenSubDegreeEq.lean:61-127` | `PROOF-READ` | Eigen-subbundle degree equality $\deg W_\tau(j) = \deg L_\tau(q)$ |
| `GlobalTheory.CompanionTheory.Ar.Crv.SubFrob.subDeg_frob` | `Development/AutomorphicSpectrum/Proofs/AlgebraProofs/LinearIndependentMapVec.lean:160-197` | `PROOF-READ` | Frobenius scaling of subbundle degree |
| `GlobalTheory.CompanionTheory.Ar.Crv.Chain.lmuNum_nonneg`, `abel_bound` | `Development/AutomorphicSpectrum/Proofs/MetricProofs/LmuNumNonneg.lean:9-69` | `PROOF-READ` | Abel summation + discriminant inequality (`P9.S6.R08.L1`) |
| `GlobalTheory.T.{lie_sub_degree_bound_by_dual,conjugate_eigen_sub_degree_eq,sub_degree_bot_and_max_exists,degree_sum_eigen_sub_degrees}` | `Development/AutomorphicSpectrum/Proofs/AlgebraProofs/*Statement.lean` | `STATEMENT-READ` | `GlobalTheory.T` wrapper statements used in `P9.S6.R08.L1` |
| `GlobalTheory.T.curve_lie_eigen_degree` | `Development/AutomorphicSpectrum/Proofs/GeometryProofs/CurveLieEigenDegreeStatement.lean:10-12` | `PROOF-READ` | Tracing-queue target (`P9.S6.R08.L2` (i)) |
| `GlobalTheory.CompanionTheory.Ar.Conj.TopH2.lieLat_conjData` | `Development/AutomorphicSpectrum/Proofs/GeometryProofs/CurveLieEigenDegree.lean:114-182` | `PROOF-READ` | Formal germ to `ConjData` on curve |
| `GlobalTheory.T.function_field_degree_eq` | `Development/AutomorphicSpectrum/Proofs/GeometryProofs/FunctionFieldDegreeEqStatement.lean:9-11` | `PROOF-READ` | Tracing-queue target (`P9.S6.R08.L2` (ii)) |
| `GlobalTheory.CompanionTheory.Ar.GeoDeg.geoNum_one_eq_coordDeg` | `Development/AutomorphicSpectrum/Proofs/GeometryProofs/FunctionFieldDegreeEq.lean:267-270` | `PROOF-READ` | Vertical degree = $\operatorname{coordDeg}_C$ |
| `GlobalTheory.T.hodge_cpt_global_nef_bound` | `Development/AutomorphicSpectrum/Proofs/GeometryProofs/HodgeCptGlobalNefBoundStatement.lean:11-13` | `PROOF-READ` | Root statement in `lean_roots` (`P9.S6.R08.L3`) |
| `GlobalTheory.CompanionTheory.Ar.Conj.hodge_cpt_global_nefness` | `Development/AutomorphicSpectrum/Proofs/GeometryProofs/HodgeCptGlobalNefBound.lean:15-20` | `PROOF-READ` | Assembly of `global_fibPF`, `drTie_of_hodgeCpt`, `m2Model_holds` |
| `GlobalTheory.CompanionTheory.Ar.GlobalFib.global_fibPF` | `Development/AutomorphicSpectrum/Proofs/GeometryProofs/GlobalModelPowerFree.lean:137-156` | `PROOF-READ` | Power-free fibres on global model |
| `GlobalTheory.CompanionTheory.Ar.Conj.HcptTie.drTie_of_hodgeCpt` | `Development/AutomorphicSpectrum/Proofs/GeometryProofs/RootLinesUnramifiedPrimes.lean:172-238` | `PROOF-READ` | De Rham tie datum at $p'\notin S$, $p'\nmid d_E$ |
| `GlobalTheory.CompanionTheory.Ar.Conj.m2Model_holds`, `m2Model_of_m2Curve` | `M2ModelEstablished.lean:12-13`, `M2ModelOfCurveBound.lean:166-245` | `PROOF-READ` | Reduction from model nefness to `m2Curve_holds` |
| `GlobalTheory.CompanionTheory.Ar.Conj.CurveDegreeNonneg.m2Curve_holds` | `Development/AutomorphicSpectrum/Proofs/GeometryProofs/M2CurveEstablished.lean:60-76` | `PROOF-READ` | Curve case of `M2` without `SemiAbelianLieSeminegative` |
| `GlobalTheory.T.{global_model_power_free,root_lines_unramified_primes,rootLineDeRhamModel_holds,curve_lattice_degree_formula,nef_threshold_gap_condition}` | `GeometryProofs/*Statement.lean`, `MetricProofs/*Statement.lean` | `STATEMENT-READ` | Wrappers used in `P9.S6.R08.L3` |
| `GlobalTheory.T.root_lines_weight_bound_of_free` | `Development/AutomorphicSpectrum/Proofs/GeometryProofs/RootLinesWeightBoundOfFreeStatement.lean:9-11` | `PROOF-READ` | Wrapper for `HT.rootModel_nefAt_of_hodgeCpt` (`P9.S6.R08.L4`) |
| `GlobalTheory.CompanionTheory.Ar.HT.rootModel_nefAt_of_hodgeCpt` | `Development/AutomorphicSpectrum/Proofs/GeometryProofs/RootLinesWeightBoundOfFree.lean:35-60` | `PROOF-READ` | Combines `trivFlagMod_rootLines_model` + `trivflag_nef` |
| `GlobalTheory.CompanionTheory.Ar.HT.trivFlagMod_rootLines_model` | `Development/AutomorphicSpectrum/Proofs/GeometryProofs/HodgeTateFreeTrivialFlagMod.lean:13-17` | `PROOF-READ` | Hodge–Tate trivial flag mod $p'$ |
| `PositivityTheory.HtPt.Ge.triv_flag_mod_of_hodge_tate_free_of_root_lines` | `Development/WeilBound/CoreStatements/HodgeTatePoints/TrivFlagModOfHodgeTateFreeOfRootLines.lean:21-95` | `PROOF-READ` | Chart transfer to mod-$p'$ trivial flag |
| `GlobalTheory.CompanionTheory.Ar.HT.Fargues.pointHT` | `Development/AutomorphicSpectrum/Proofs/GeometryProofs/PointHTOfFarguesHodgeTate.lean:50-65` | `PROOF-READ` | Pointwise Hodge–Tate comparison from Fargues (`A.9.11`) |
| `GlobalTheory.CompanionTheory.Ar.HT.hodgeTate_family_exists`, `trivflag_nef_fibre` | `HodgeTateFreeFlagLatticeLower.lean:14-16`, `TrivflagNefFibre.lean:11-13` | `PROOF-READ` | Wrapper lemmas in `HT` |
| `PositivityTheory.HtPt.Gf.{trivflag_nef,trivflag_deg,curve_sec_nef,abel_sum}` | `Development/WeilBound/CoreStatements/HodgeTatePoints/*.lean` | `PROOF-READ` | Minor/det sections + Abel summation (`P9.S6.R08.L4`) |
| `GlobalTheory.T.{hodge_tate_free_flag_lattice_lower,pointHT_of_fargues_hodge_tate}` | `GeometryProofs/*Statement.lean` | `STATEMENT-READ` | Wrapper signatures |
| `GlobalTheory.T.good_tower_M1_nef`, `Ar.Top.or_m1nef` | `GoodTowerM1NefStatement.lean:16-18`, `GoodTowerM1Nef.lean:19-25` | `PROOF-READ` | Root `(M1)` in `lean_roots` |
| `GlobalTheory.T.good_tower_M2`, `Ar.Top.m2_of_good_tower` | `GoodTowerM2Statement.lean:16-18`, `GoodTowerM2.lean:19-35` | `PROOF-READ` | Root `(M2)` in `lean_roots` |
| `GlobalTheory.T.root_model_nef_fibres`, `Ar.Top.rootModel_nefFib_zero_one_of_nonneg`, `RootFieldNumerics.root_model_nef_fibres_base` | `RootModelNefFibres*.lean`, `RootModelNefFibresBase.lean:36-46` | `PROOF-READ` | Root `(ANef)` in `lean_roots` |
| `GlobalTheory.T.real_tower_nef_general`, `Ar.Top.rt_nefgen`, `RootFieldNumerics.tower_nef_generic_dominant` | `RealTowerNefGeneral*.lean`, `TowerNefGenericDominant.lean:34-129` | `PROOF-READ` | Generic nefness part of `(I7)` |
| `GlobalTheory.T.good_tower_real_conditions`, `Ar.Top.effDiff_of_goodOrigin`, `RootFieldNumerics.global_model_tower_bounds` | `GoodTowerRealConditions*.lean`, `GlobalModelTowerBounds.lean:19-26` | `PROOF-READ` | Effectivity part of `(I7)` |
| `GlobalTheory.T.root_origin_weight_identity` | `Development/AutomorphicSpectrum/Proofs/MetricProofs/RootOriginWeightIdentityStatement.lean:11-13` | `STATEMENT-READ` | Explicit section identity for `EffDiff` |
| `GlobalTheory.T.tower_I3_of_semipositive_nef`, `RootTower.tower_I3_of_nef_inputs` | `TowerI3OfSemipositiveNefStatement.lean:10-12`, `TowerI3OfSemipositiveNef.lean:14-22` | `PROOF-READ` | Root `(I3)` in `lean_roots` |
| `GlobalTheory.CompanionTheory.Ar.Top.RootTower.nefFib_of_nefThreshold`, `curveDeg_linear_nef` | `GapNonnegOfDominant.lean:27-39`, `CurveDegreeLinearNefCone.lean:12-14` | `PROOF-READ` | Threshold monotonicity and nef cone linearity |
| `GlobalTheory.T.curve_degree_linear_nef_cone` | `CurveDegreeLinearNefConeStatement.lean:10-12` | `STATEMENT-READ` | Wrapper for `curveDeg_linear_and_nef` |
| `GlobalTheory.CompanionTheory.Ar.PB.nefPol` | `Development/AutomorphicSpectrum/Proofs/MetricProofs/NefPolarization.lean:33-65` | `PROOF-READ` | Uses `PB.NefPol` (`P9.S2.R24`) in `tower_nef_generic_dominant` |
| `GlobalTheory.CompanionTheory.Ar.Top.RootTower.{ModelNefStatement,M2,ANef,I7,I3}`, `GoodOrigin`, `GoodOrigin.Extra`, `IsGlobal`, `NefThreshold` | `Proportional.lean`, `GoodOrigin.lean`, `GoodTowerExistsX.lean`, `CompactGapsGE.lean` | `PROOF-READ` / `STATEMENT-READ` | Definitions in `lean_roots` and hypotheses (`NefThreshold` statement-read) |
| `GlobalTheory.T.good_tower_real_I6`, `GlobalTheory.CompanionTheory.Relay.good_tower_real_I6` | `GoodTowerRealI6Statement.lean:16-18`, `GoodTowerRealI6.lean:16-18` | `STATEMENT-READ` | Checked placement: uses `good_tower_M1_nef` (`P9.S6.R08`) |
| `GlobalTheory.Published.SemiAbelianLieSeminegative`, `GlobalTheory.Nef.semiAbelianLieSeminegative` | `InterNumDetNonposSplitTorus.lean:23-28`, `SemiAbelianLieSeminegativeBis.lean:22-29` | `PROOF-READ` | Checked via `rhq.py path`: NOT used in `P9.S6.R08` |

---

## 2. Sketch vs. Lean Disagreements & Dependency Findings

### 2.1 `P9.S6.R06`
1. **`RealTower` + `RefLinked` vs. `GoodOrigin` in `(I1)`**: The blueprint sketch says *"For a tower with good origin and a full intersection system: (I1) ... (Conv) ... (I2) ... (A1)"*. In Lean, `real_tower_conv_I2`, `real_tower_I1`, and `real_tower_A1` are all proved for an arbitrary `RootTower` equipped with `R : RealTower T`:
   - `real_tower_conv_I2` assumes `PB.AgreementPos` and `PB.Inputs` (and concludes `T.Conv II ∧ T.I2 II`);
   - `real_tower_A1` assumes `PB.Inputs`, `R.Smooth`, `R.Flat`, `R.Pos` (and concludes `T.A1`);
   - `real_tower_I1` assumes `PB.Coefficients`, `PB.AgreementPos`, `PB.Inputs`, and `R.RefLinked II` (and concludes `T.I1 II`).
   While a `GoodOrigin` directly induces `realOf o.toTowerOrigin` satisfying `Smooth`, `Flat`, and `Pos` (`RootFieldNumerics.global_model_real_tower_smooth`), the proof that `(realOf o.toTowerOrigin).RefLinked II` (`GlobalTheory.T.good_tower_real_I6` / `GlobalTheory.CompanionTheory.Relay.good_tower_real_I6`) invokes `GlobalTheory.T.good_tower_M1_nef`, which is part of **`P9.S6.R08`** (later in file order!). Following the Lean and respecting `deps: ["P9.S6.R01"]`, `P9.S6.R06` is therefore stated for `(T, R)` with `R : RealTower T`, assuming `R.RefLinked II` for `(I1)` and `R.Smooth`, `R.Flat`, `R.Pos` for `(A1)`, with the immediate corollary noted for a good origin (`(Conv)`, `(I2)`, `(A1)`). (Note also that `GlobalTheory.T.good_tower_real_I6` is not assigned to any `lean_roots` of `results_part9.jsonl`.)
2. **Lipschitz dependence belongs to `P9.S7.R02`**: The sketch mentions *"Also Lipschitz dependence of $\lambda \mapsto \Phi(L(\lambda)^d)$ on weights given bounded coefficients"*. In `results_part9.jsonl`, `GlobalTheory.T.arith_functional_lipschitz_weights` is in the `lean_roots` of `P9.S7.R02`, not `P9.S6.R06`. It is not duplicated here.
3. **Minor `(I2)` quantifier**: In `RootTower.I2`, Lean quantifies over `∀ abelian₂ : ℝ, ∃ s₀ > 0, ∃ C, ...` for `‖λ‖₁ ≤ abelian₂` and `Dominant (T.lamS lam s)` (even though `real_tower_convergence_I2` does not actually use `Dominant` in its proof). The printed statement keeps `Dominant (λ - sν)` faithfully to `RootTower.I2`.
4. **Foundational hypotheses (`PB.Inputs`, `PB.AgreementPos`, `PB.Coefficients`)**: Because `GlobalTheory.T.real_tower_{conv_I2, I1, A1}` take these bundled foundational metric/intersection predicates as explicit hypotheses (proved earlier in `P9.S1`–`P9.S2`), they are listed via `\cref{res:P9.S1.R13,res:P9.S1.R21,res:P9.S1.R22,res:P9.S2.R09,res:P9.S2.R24}`.

### 2.2 `P9.S6.R08`
1. **False dependency `A.9.12` (`SemiAbelianLieSeminegative`)**: Listed in `P9.S6.R08`'s `deps`, but `python "E:/Riemann Hypothesis/analysis/rhq.py" path` confirms `NO PATH` from any of `hodge_cpt_global_nef_bound`, `good_tower_M1_nef`, `good_tower_M2`, `root_model_nef_fibres`, `real_tower_nef_general`, `tower_I3_of_semipositive_nef` to `GlobalTheory.Published.SemiAbelianLieSeminegative` (or `GlobalTheory.Nef.semiAbelianLieSeminegative`). Inspection of `m2Curve_holds` shows `(M2)` is proved directly in characteristic $p'>2$ via Frobenius slope bounds (`frob_estimate`) and conjugate eigenspace symmetry (`subDeg_eig_conj`), without calling `SemiAbelianLieSeminegative`.
2. **Missing dependencies in `results_part9.jsonl` for `P9.S6.R08`**:
   - **`P9.S6.R06`**: `tower_I3_of_semipositive_nef` explicitly takes `T.A1` (proved in `P9.S6.R06`) as a hypothesis.
   - **`A.9.11` (`FarguesHodgeTate`)**: `good_tower_M1_nef` uses `Given`, which includes `FarguesHodgeTate` (passed into `root_lines_weight_bound_of_free` $\to$ `pointHT_of_fargues_hodge_tate`).
   - **`P9.S2.R24` (`SiuZStatement`)**: `real_tower_nef_general` takes `PB.NefPol` / `nefPol`, which invokes `SiuZStatement`.
3. **Unstated hypotheses in the sketch**: The blueprint sketch omits the hypotheses `IsAbelianGalois ℚ E`, `IsGlobal Xo l c Y`, `1 ≤ D.p`, `1 ≤ D.q`, `Given` (`PB.Inputs` + `FarguesHodgeTate`), and the fact that in `(I7)` the `EffDiff` conclusion comes from `good_tower_real_conditions` whose signature assumes `o.Extra` (even though the underlying `global_model_tower_bounds` ignores `o.Extra` in its proof body). All of these are made explicit in `P9.S6.R08`, and `M1`, `M2`, `ANef`, `NefGen`, `I3` do not require `o.Extra`.
4. **Cut index `j = D.p` in `(M2)`**: In `RootTower.M2`, the threshold uses `T.j`, which agrees with `D.p` from `TowerOrigin`; in `hodge_cpt_global_nef_bound`, the cut index is explicitly `D.p`. Both `P9.S6.R08.L3` (`\gap_p`) and `P9.S6.R08` (`\gap_j`) reflect this faithfully.

---

## 3. STATEMENT PASS (Unfolding of Lean Predicates & Structures)

All Lean predicates and structures in `P9.S6.R06` and `P9.S6.R08` (and helper lemmas `L1`–`L4`) have been unfolded to standard mathematics and earlier Part IX definitions:

- **`TailMassBound A Yo r u C₁ CE`** / **`TailLogBound A Yo r u CE`** (`Objects.lean`): mixed Monge–Ampère measure / $\log r$ tail integral bounds on $\{y\in Y_o : r(y)\ge R_0\}$ for $R_0\ge\exp(1)$ bounded by $C_E(\log R_0)^e/R_0$ and $C_E'(\log R_0)^{e+1}/R_0$.
- **`IsLemmaEPot A Θ L s C₁ u`** (`StLemmaETailLog.lean`): $\Omega$-plurisubharmonicity on $Y_o$, lower bound $-C_1\log r_{L,s}\le u_i\le 0$, and global smoothness or boundary divergence $u_i\to-\infty$ along $X\setminus Y_o$.
- **`RegChartData A`** (`StRegChartData`): open $Y_o\subseteq X$ with $X\setminus Y_o$ null in every chart, function $r\colon X\to\R$ with $r\ge 1$ on $Y_o$ and compact sublevels $\{x\in Y_o : r(x)\le R\}$.
- **`PB.AnSys D σ`** & **`PB.Realis S P`** (`IsTwiceDifferentiableAt.lean`, `PB`): analytic system $(X_S,\mathcal A,\Theta,(L,s),\mathrm{th}_a,\varphi_{a,t},t_0)$ of dimension $D$ and realisation $(R\to X,\pi\colon R\to X_S, d_{\mathrm{Re}}, \mathrm{ref}_a, \mathrm{line}_{a,t})$.
- **`PB.Agreement`** / **`PB.AgreementPos`** & **`PB.Coefficients`** (`AgreementIffGuarded.lean`, `AgreementPos.lean`): convergence of $\mathrm{num}_I(t,w)$ as $t\to 0^+$, $O(s)$ polynomial agreement at $t=\exp(-1/s^2)$, homogeneity and restriction of $\mathrm{PBs}_I,\mathrm{PBwt}_I$, and vertical-closeness coefficient perturbation bound $\le C_2\sum_{p\in T}\alpha_p\log p$.
- **`RootTower.Conv`**, **`I1`**, **`I2`**, **`A1`** (`Proportional.lean`): unfolded explicitly to convergence of $\mathrm{ar}_{B,c,t}$ as $t\to 0^+$, $\abs{PP_{B,c}(\mathfrak m)}\le C\log B$, $\abs{\bar m^{\mathrm{top}}(B,c,\lambda,s)-PP_{B,c}((L(\lambda-s\nu)+\tfrac{s}{k_A}A)^{d_{Fl}+1})}\le Cs$ at $t=\exp(-1/s^2)$, and semipositivity of the cone weight on $M(B,c)(\C)^{\mathrm{cone}}$.
- **`RealTower T`** (`RefLinked.lean`): family $(S_c, n_c, \mathrm{Re}_{B,c})$ realising $T$ with $\delta_{M(B,c)}=n_c d_{\mathrm{Re}_{B,c}}$, cumulative-sum rule, vanishing auxiliary perturbation $\varphi_{\ast,t}=0$, and $k_A$ independent of $B$; plus `Smooth`, `Flat`, `Pos`, and `RefLinked II` unfolded verbatim in `P9.S6.R06`.
- **`ConjData C p O d`**, **`GapCond p j q μ`**, **`lmuNum j q μ w l`** (`IsSplitGaussChars.lean`, `EigenFlagSlopeBound.lean`): vector bundles $\mathcal L,\mathcal H$ on $C$ in $K^d$ and $K^d\times K^d$ with $\cO$-actions and Hodge/Frobenius exact sequences; descending weights bounded by $M$ with gap $g$ at $j$ satisfying $4\abs{T}M\le(p-2)g$; and weighted flag slope sum bounded below by $0$.
- **`IsGlobal Xo l c Y`** (`GoodOrigin.lean`), **`HodgeCpt`**, **`HTFree`** (`RootLinesWeightBoundOfFreeStatement.lean`): integral global model dominating local systems $(Y_\ell(p'))$ with split fibres and property $N_3$ at all primes, Hodge compactification with torsion exponent $R_{\mathfrak M}(p')\ge 4$ and locally free Hodge–Tate lattice at $p'^{R_{\mathfrak M}(p')}$.
- **`RootTower.ModelNefStatement` (`M1`)**, **`M2`**, **`ANef`**, **`I7`**, **`I3`**, **`NefThreshold`** (`Proportional.lean`, `CompactGapsGE.lean`): unfolded to fibrewise nefness of $L(\mu)$ at $p'\in S_B$ (for dominant $\mu$) and at $p'\notin S_B$ (under $4\abs{\Psi}\norm{\mu}_\infty \le (p'-2)\gap_j(\mu,\tau)$), fibrewise nefness of $A$, generic nefness of $L(\lambda)$ and $A$, effectivity of $\nu$ (under the extra origin conditions of `P9.S6.R04`), and combined fibrewise nefness + analytic semipositivity of $L(\lambda-s\nu)+\frac{s}{k_A}A$ at $t=\exp(-1/s^2)$ for $\lambda-s\nu$ above the nef threshold at $B$.
- **`Given`** / **`PB.Inputs`**: unfolded to the foundational intersection, resolution, regularisation, Siu–Zhang bigness (`P9.S1.R14`, `P9.S1.R21`, `P9.S1.R22`, `P9.S2.R10`, `P9.S2.R24`, `P9.S2.R25`, `A.9.14`), and Fargues Hodge–Tate (`A.9.11`) hypotheses.

---

## 4. DELEGATED TO THE FORMALIZATION

All remaining `\LeanRef{...}` pointers in `P9_S6_b.tex` after the referee repair (every declaration had its `sig` read directly; proof bodies also read where noted; all satisfy $\mathrm{dom}\le 7$):

1. `GlobalTheory.CompanionTheory.Ar.Giv.conv_dens_of_open` — **PROOF-READ** — Standard $C^2$ continuity of the mixed complex-Hessian determinant on compact subsets of chart images.
2. `GlobalTheory.CompanionTheory.Ar.PB.limRate` — **PROOF-READ** — Elementary real-variable inequality $(\log\log(1/t))^2/\log(1/t) = 4s^2(\log s)^2 \le 4s$ for $t=\exp(-1/s^2)$ and $0<s\le 1$.
3. `GlobalTheory.T.polarization_polynomial_coeff_bound` — **PROOF-READ** (`PolarizationPolynomialCoeffBoundStatement.lean:6-8`, `PolarizationCoefficientsBound.lean:1-70`) — Elementary multilinear polarisation identity $\operatorname{coeff}_{\mathfrak m}(P_\ell)=(-1)^d\binom{d}{\mathfrak m}\Phi(x^{\mathfrak m})$.
4. `GlobalTheory.CompanionTheory.Ar.Crv.Chain.abel_bound` — **PROOF-READ** — Elementary induction for Abel summation of a non-increasing sequence against increments of a sequence bounded above by $P$.
5. `GlobalTheory.T.nef_threshold_gap_condition` — **PROOF-READ** (`NefThresholdGapCondition.lean:11-92`) — Algebraic translation between `NefThreshold` / root-model curve degree and `GapCond` / `lmuNum`.
6. `PositivityTheory.HtPt.Gf.abel_sum` — **PROOF-READ** — Elementary finite Abel summation for a non-increasing sequence against prefix-non-negative zero-sum weights.
7. `RootFieldNumerics.root_model_nef_fibres_base` — **PROOF-READ** — Routine check that a single-factor non-negative multidegree with $0$ root weights and positive auxiliary coefficient $1/k_A$ is fibrewise nef.
8. `RootFieldNumerics.abel_nonneg` — **PROOF-READ** — Finite Abel summation lemma on `Fin N` for generic nefness of dominant weights.
9. `GlobalTheory.CompanionTheory.Ar.Top.effDiff_of_goodOrigin` — **PROOF-READ** — Packages `root_origin_weight_identity` into `EffDiff T.nu` for `M(B,c)`.
10. `GlobalTheory.CompanionTheory.Ar.Top.RootTower.nefFib_of_nefThreshold` — **PROOF-READ** — Monotonicity of $(p'-2)\gap_j(\mu,\tau) \ge (B-2)\gap_j(\mu,\tau)$ for $p'\notin S_B$ ($p'>B$) when $\mu$ is dominant ($\gap_j\ge 0$).
11. `GlobalTheory.T.curve_degree_linear_nef_cone` — **STATEMENT-READ** (`CurveDegreeLinearNefConeStatement.lean:10-12`) — Linearity of the curve degree in $(\lambda,s)$ yielding the nefness cone property for $s\ge 0$.

---

## 5. Ledger

None. Both `P9.S6.R06` (with `L1`–`L4`) and `P9.S6.R08` (with `L1`–`L4`) are complete (`Ready B`), with all real arguments reconstructed faithfully from the Lean formalization.

---

## REVIEW RESPONSES

All issues identified in `E:/Riemann Hypothesis/paper/tex/reviews/P9_S6_b.review.md` have been resolved in place in `E:/Riemann Hypothesis/paper/tex/sections/P9_S6_b.tex`:

1. **`P9.S6.R06.L1` (Statement WRONG + improper `\LeanRef`s fixed)**: Replaced the stripped-down `RegChartData` condition in `(ii)` with the full `GroundTheory.Heights₂.Heights.Regular.RegChartData` axioms (nested `PotentialCharts` cover $(\psi_j,\mathrm{inner}_j,\mathrm{mid}_j,U_j)$, compatible local potential $P_0$ with smooth chart parts $q_j$, coordinate index sets $S_j$, radial formula $r=\exp(1)+f_j-\sum_{\nu\in S_j}\log\abs{z_\nu}^2$, plurisubharmonicity, log lower bound, and adapted gradient bound for $\varphi$), stated the continuous-bounded $f_j$ variant of `RegSection.full`, specified $dd^c\Theta>0$ (`IsPosPot`), and clarified $e=0$. Replaced both improper `\LeanRef` calls (`RegSection.full` and `mixed_energy_uniform_bound`) with explicit proof sketches reconstructed directly from `PRegSection.lean`, `PBdMetric.lean`, `PBdCocycle.lean`, `PBdWeight.lean`, `PBdComparison.lean`, `PBoundingKaehler.lean`, and `PTailLogOfMass.lean`.
2. **`P9.S6.R06.L2` (Statement WRONG + minor proof fix)**: Updated `(ii)` reference to the full `RegChartData` structure of `L1(ii)`, made `IsPosPot` (`dd^c\Theta>0` pointwise Levi positivity) and `$G$-integrable` (`MIntegrable`) explicit, and added the missing partition-cutoff factor $0\le c(x)\le 1$ in the tail bound $\abs{c(x)G_t(x)}\le\abs{G_t(x)}\le 2\abs{C}\log r(x)$.
3. **`P9.S6.R06.L3` (Statement DEVIATION fixed)**: Updated foundational `PB.Inputs` citations from `P9.S1.R13, P9.S2.R09` to `P9.S1.R14, P9.S1.R21, P9.S1.R22, P9.S2.R10, P9.S2.R24, P9.S2.R25, A.9.14`; eliminated internal letter clashes (`s` vs boundary section $\mathsf s_S$, `X` vs indeterminates $x_a$); aligned analytic-system and realisation notation with `P9.S6.R01.D2`; clarified $J_{\mathrm{Re}}\not\subseteq\fp$, `R.lift(x,x)`, $C_3>0$, and how `signed_rate` enlarges constants to cover the zero potential.
4. **`P9.S6.R06.L4` (Statement DEVIATION + improper `\LeanRef` fixed)**: Added `IsPotential` smoothness on $\theta_H$, stated `SamePot` accurately (local agreement up to $\re(G)$), spelled out all `VertClose` hypotheses without undefined $h,h'$ shorthands or $X$/$m$ clashes, added the `vertClose_tensor` metric-invariance explanation for $\mathrm{line}'_{a,t}\otimes H$ slots, and wrote out the full proof of `intersection_vertical_perturbation_bound` directly from `X_lemma_v.lean` (removing it as a routine `\LeanRef`).
5. **`P9.S6.R06` (Statement DEVIATION + notation clarity fixed)**: Updated `PB.Inputs` citations, clarified $L(\mu)+s\,x_{\ast}\in RPA$ vs formal bundle combination $L(\mu)+\frac{s}{k_A}A$ (matching `P9.S6.R01`, `P9.S6.R12`, and `P9.S7.R01`, identifying $\ast$ with `none`), added $\mathrm{ref}_{\ast}=A$ and $(X_{R_{B,c}},\pi_{B,c})$ on $\mathrm{Re}_{B,c}$, fixed `(c)` (`IsPotential`, `PBs`, `SamePot`, prime set $T_{\mathrm{pr}}$, explicit $X_{R_{\mathrm{Re}}}$ and $\pi_{\mathrm{Re}}$) and `(d)` (`dd^c\theta_\ast>0` pointwise strictly positive Levi form), wrote out the `arith_degrees` / word-polarisation agreement step cleanly without a non-routine `\LeanRef`, added the explicit `polarization_polynomial_coeff_bound` step in `(c)`, fixed tangent-vector phrasing in `(d)`, and clarified `GoodOrigin` vs `FixedData` in the final corollary.
6. **`P9.S6.R08.L1` (Minor fixes)**: Replaced Lean names `inr`/`fst` with $\iota_\vee$/$\mathrm{pr}_1$, clarified $k\hookrightarrow K$, multiplicative valuation convention, $\mathrm{Frob}_p^*\mathcal L$ span definition, integral eigenspace splitting, and removed redundant `(with p\ge 2)`.
7. **`P9.S6.R08.L2` (Statement WRONG + improper `\LeanRef` fixed)**: Added `PowFns t`, `CurveIn` generic/cofinite axioms, `∀ i, FibPF t (centre (x_i))`, `M.IsActOf r`, and the explicit definition of $\Lambda_Y(M,i)$ in `(i)`; introduced $B, (\iota_k)$, `IsFFCurve`, and `Birational w` in `(ii)`, fixed the broken `-v(w_{k,c})` formula to $\max_{c:w_{k,c}\ne 0}(-\operatorname{ord}_v(w_{k,c})) = \log_v(\sup_c v(w_{k,c}))$ in statement and proof, and wrote out the full argument of `geoNum_one_eq_coordDeg` (removing the improper `\LeanRef`).
8. **`P9.S6.R08.L3` (Statement DEVIATION + improper `\LeanRef` fixed)**: Introduced $F, S, d_E, \Psi, e$, accurately stated local systems $Y_{p',W}(l,c)$ over valuation subrings $W\subset\C$, clarified $\gap_p$ vs $p'$, replaced `inr`/`inl` with $\iota_\pm$, and wrote out `curve_lattice_degree_formula` (`CiIsDeg.lean`) directly (removing it as a routine `\LeanRef`).
9. **`P9.S6.R08.L4` (Statement DEVIATION fixed)**: Introduced $F, \cO, S, p, q, \Psi, e$, replaced the imprecise Hodge--Tate lattice phrasing with the exact Hodge--Tate co-lattice bundle condition (`HTFree`, matching `P9.S6.R01.D3`), and noted $\Z_{(p')}$ chart base in proof.
10. **`P9.S6.R08` (Statement WRONG + missing dependency + improper `\LeanRef`s fixed)**: Corrected the `(I7)` `EffDiff` sign and $k_A$ factor to $q_+=k_A q_0$, $n_\ast = -q_+/k_A = -q_0$, $n_r = -q_+\nu_r$ in both `(I7)` and the proof; fixed the `r=(\tau,i)` index typo and matched $\Gamma^{\mathrm{int}}_1$; added `\cref{res:P9.S6.R06}` and `PB.Inputs` citations; introduced $F$; removed the off-path `\LeanRef{...nefPol}`; and reconstructed the explicit section/integrality proof of `root_origin_weight_identity` directly from `RootOriginWeightIdentity.lean` (including the exact denominator exponent $(e(r)\prod_k y_{k,c'_k}^{\mathrm{xdeg}(r)_k})^{-\mathsf n_r}$, keeping only `\LeanRef{...effDiff_of_goodOrigin}` for packaging).

(All statements checked directly against Lean `STATEMENT-READ`/`PROOF-READ`.)
