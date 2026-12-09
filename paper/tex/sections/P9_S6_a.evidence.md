# P9_S6_a evidence (chunk P9_S6_a: Part IX, Section 6, units P9.S6.R01 and P9.S6.R04)

Output: `E:/Riemann Hypothesis/paper/tex/sections/P9_S6_a.tex` (body only; chunk 1 of 4 of Section 6 "Good towers", beginning with `\section{Good towers}`).

Build:
`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P9_S6_a.tex" --name P9_S6_a`
-> `OK  P9_S6_a  pages=18  pdf=E:\Riemann Hypothesis\paper\tex\build\P9_S6_a\main.pdf` (planned ~20.0 pages; ceiling ~32 pages); undefined control sequences: `0`; multiply defined labels: `0`; overfull boxes > 10pt: `0` (max `4pt`).
All `49` undefined references point to other sections of the paper (`res:P9.S1.R01`–`R05`, `R08`, `R14`, `R21`, `res:P9.S2.R24`, `res:P9.S4.R01`, `R06`, `R11`–`R13`, `res:P9.S5.R01`, `res:P9.S7.R21`, `res:P9.S8.R06`, `res:P9.S9.R11`, and `res:A.9.1`, `A.9.2`, `A.9.7`–`A.9.9`, `A.9.11`, `A.9.14`). Zero undefined internal references.

Evidence key:
- `PROOF-READ`: Lean declaration signature AND full proof body / definition body read directly.
- `STATEMENT-READ`: Lean signature (and unfolded structure/predicate definitions) read directly; proof body not read in full.

---

## Added helper results (`Split REQUIRED` on P9.S6.R01 and P9.S6.R04)
- `res:P9.S6.R01.D1` (Definition: Unitary PEL hosts, data, levels, moduli, and global models; Origin F) — unfolds `Tor.Host`, `Tor.Datum`, `Tor.Level`, `SAB`, `Tor.Moduli`, `Tor.Coeff`, `Tor.Model`, `LocalSystem`, `N2`, `Model.SplitFibres`, `Model.N3`, `Model.N4`, `Top.IsGlobal`, `SplitComps`.
- `res:P9.S6.R01.D2` (Definition: Analytic systems, realisations, and uniformisation; Origin F) — unfolds `FinHolAtlas`, `PB.AnSys`, `IsSingWeight`, `IsRegFamily`, `IsRegFamilyC2`, `PB.Realis`, `InFlagDomain`, `stepPot`, `IsPeriodChart`, `IsFlagImmersionAt`, `PB.IsUniformised`.
- `res:P9.S6.R01.D3` (Definition: Hodge compactifications, Lie-algebra flags, and Hodge root lines; Origin F) — unfolds `IsCptGen`, `LieModel`, `eigSp`, `LieModel.eigLat`, `LieModel.htOm`, `LieModel.htDual`, `LieModel.htW`, `HodgeCpt`, `HodgeCpt.OmVB`, `HodgeCpt.Flag`, `IsGenericFlag`, `Flag.rootLat`, `Flag.RootLines`, `Flag.IsHodgeLine`.
- `res:P9.S6.R04.L1` (Lemma: Reference geometry at a generic point; Origin F) — bundles `generic_points_finite_nonempty`, `isCptGen_residue_field_generic`, and `exists_reference_geometry_same_generic` (`exists_refGeo`) from the tracing queue.
- `res:P9.S6.R04.L2` (Lemma: Analytic system and holomorphic section on a reference geometry; Origin F) — bundles `exists_holomorphic_section_of_analytic` (`reference_geometry_holomorphic_inverse`, `An.of_local`, `An.local_bounds`, `An.central_chart`, `An.root_data`, `An.label_data`) from the tracing queue.
- `res:P9.S6.R04.L3` (Lemma: Degree polynomial of a uniformised system and effective weight section; Origin F) — bundles `uniformised_degree_polynomial_antisymmetric` (`anSys_proportional`, `t_per_int`, `t_per_point`, `levi_diagonal_of_isPeriodChart`), `exists_effective_weight_section` (`ExRefEff.exists_eff`, `bd_form`, `gap_polynomial_positive`, `PB.nefPol`), and `effective_scaled_weight_of_retraction` (`RefRoot.refRoot`, `TopTower.comp_data`).
- `res:P9.S6.R04.L4` (Lemma: Lifting to finite sets of primes; Origin F) — bundles `TopTower.level_data`, `root_origin_good_primes_finite` (`ChangeGeo.exists_cover`), and `root_origin_coords_over_field` (`root_model_on_cover`).

---

## Per-unit evidence and statement pass

### P9.S6.R01 (Definition: PEL data, root models, root towers, good origins; Origin F, Mode prove, Ready C, Split REQUIRED)
- `PROOF-READ` (complete structure/definition bodies read directly):
  - `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/BirationalGeometry/ToroidalCompactification/TwoWeightEqOneAddRoot.lean`: `Tor.Host`, `Tor.Datum`, `Tor.Level`, `Tor.Level.M'`, `Tor.Level.Dvd`, `Tor.Level.GoodAt`, `Tor.SAB`, `Tor.SABMap`.
  - `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/BirationalGeometry/ToroidalCompactification/PushInvertible.lean`: `Tor.zeta`, `Tor.KA`, `Tor.baseKA`, `Tor.Datum.dim`, `Tor.Moduli`, `Tor.Coeff`, `Tor.Model`, `Tor.Model.Descends`, `Tor.Model.LevelActs`, `Tor.Model.Extends`, `Tor.PushInvertible`, `Tor.IsTransition`, `Tor.Dominates`.
  - `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/BirationalGeometry/ToroidalCompactification/Clauses.lean`: `Tor.LocalSystem`, `Tor.Model.GoodRedExt`, `Tor.Model.LevelStructureConditions`, `Tor.SiegelCompare`, `Tor.N2`, `Tor.N6`.
  - `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/BirationalGeometry/ToroidalCompactification/UniformisationConclusion.lean`: `Tor.Model.SplitFibres`, `Tor.Model.N3`, `Tor.Model.N4`, `Tor.PartI`.
  - `Development/AutomorphicSpectrum/Definitions/MetricPeriods/IsTwiceDifferentiableAt.lean`: `PB.SamePot`, `PB.AnSys`, `PB.AnSys.open'`, `PB.AnSys.potT`, `PB.AnSys.potH`, `PB.AnSys.degNum`, `PB.AnSys.degPoly`, `PB.IsPeriodChart`, `PB.IsFlagImmersionAt`, `PB.IsUniformised`.
  - `Development/AutomorphicSpectrum/Definitions/MetricPeriods/MetricsProjectionFormulaNef.lean` and `PairRelationOfScaledRatio.lean`: `PB.Realis`, `PB.Realis.num`, `PB.Realis.limNum`, `PB.Realis.PB`, `PB.Realis.PBs`, `PB.Realis.PBwt`, `PB.formPoly`, `PB.gapX`, `PB.toWt`, `PB.toWtS`, `PB.NefAt`, `PB.VertClose`, `PB.Inputs`.
  - `ReciprocityTheory/AnalyticForms/LeviForms/IsRegFamilyInhabitStatement.lean`: `AnForm.P.bdry`, `AnForm.P.rW`, `AnForm.P.IsSingWeight`, `AnForm.P.IsRegFamily`, `AnForm.P.IsRegFamilyC2`.
  - `Development/AutomorphicSpectrum/Definitions/MetricPeriods/InFlagDomainOne.lean`: `PB.InFlagDomain`, `PB.stepPot`, `PB.gramOf`.
  - `Development/AutomorphicSpectrum/Definitions/GlobalGeometry/IsCptGen.lean` and `CoordsAt.lean`: `genPt`, `Cpt`, `genMap`, `regAt`, `unitAt`, `IsCptGen`, `InChart`, `CoordTie`, `CoordsAt`, `InFibre`.
  - `Development/AutomorphicSpectrum/Definitions/GlobalGeometry/LieModel.lean` and `EigLat.lean`: `LieModel`, `eigSp`, `LieModel.Extends`, `LieModel.lat`, `LieModel.omLat`, `LieModel.eigLat`.
  - `Development/AutomorphicSpectrum/Definitions/GlobalGeometry/MemEigSpOfMemHtDual.lean`: `FullTorsion`, `LieModel.IsHTAt`, `LieModel.htOm`, `LieModel.htDual`, `LieModel.htW`, `Lat.patch`.
  - `Development/AutomorphicSpectrum/Definitions/GlobalGeometry/IsHodgeLine.lean`: `CMType`, `labelEmb`, `labelRk`, `htLabel`, `HodgeCpt`, `HodgeCpt.emb`, `HodgeCpt.Vgen`, `HodgeCpt.dR`, `HodgeCpt.HT`, `HodgeCpt.V`, `HodgeCpt.Interior`, `HodgeCpt.Flag`, `HodgeCpt.rootIdx`, `HodgeCpt.rootSgn`, `HodgeCpt.Flag.rootLat`, `HodgeCpt.Flag.RootLines`, `HodgeCpt.Flag.IsHodgeLine`.
  - `Development/AutomorphicSpectrum/Definitions/GlobalGeometry/IsGenericFlag.lean`: `flagStep`, `Lat.IsFlagVBOn`, `Lat.gr`, `Lat.tens`, `IsGenericFlag`.
  - `Development/AutomorphicSpectrum/Definitions/GlobalGeometry/HodgeIPIffHodgeFormConj.lean`: `HodgeForm`, `HodgeIP`, `LieModel.GramAt`, `leadMinor`, `LieModel.IsGrNorm`, `SecNorm`.
  - `Development/AutomorphicSpectrum/Definitions/GlobalGeometry/SplitComps.lean`: `HodgeCpt.OmVB`, `SplitComps`.
  - `Development/AutomorphicSpectrum/Definitions/DivisibilityTowers/Birational.lean`: `Top.RootModel`, `Top.RootModel.line`, `Top.RootModel.coef`, `Top.RootModel.arMono`, `Top.RootModel.Converges`, `Top.RootModel.PP`, `Top.RootModel.geoMono`, `Top.RootModel.geoFun`, `Top.RootModel.ht`, `Top.RootModel.NefAt`, `Top.RootModel.NefFib`, `Top.RootModel.NefGen`, `Top.RootModel.Semipos`, `Top.RootModel.EffDiff`.
  - `Development/AutomorphicSpectrum/Definitions/DivisibilityTowers/Proportional.lean`: `Top.RootTower`, `Top.scale`, `Top.RootTower.InS`, `Top.RootTower.lamS`, `Top.RootTower.vol`, `Top.RootTower.volT`, `Top.RootTower.PPc`, `Top.RootTower.PPt`, `Top.RootTower.PBs`, `Top.RootTower.PB`, `Top.RootTower.mbarTop`, `Top.RootTower.mDeg`, `Top.RootTower.mbarHt`, `Top.RootTower.slope`, and predicates `Conv`, `Proportional`, `I1`, `I2`, `A1`, `ModelNefStatement`, `M2`, `ANef`, `I3`, `I5`, `I6`, `I7`, `I8`, `Prop6`, `PropA`, `PropF`, `VolEq`.
  - `Development/AutomorphicSpectrum/Definitions/DivisibilityTowers/CompactGapsGE.lean`: `Top.dimFl`, `Top.RP`, `Top.RPA`, `Top.Wt`, `Top.degFl`, `Top.linRoot`, `Top.flagDeg`, `Top.NefThreshold`, `Top.gap`.
  - `Development/AutomorphicSpectrum/Definitions/GlobalGeometry/TowerOrigin.lean`: `RootIx`, `FixedData`, `RootOrigin`, `TowerOrigin`.
  - `Development/AutomorphicSpectrum/Definitions/DivisibilityTowers/GoodOrigin.lean`, `RefLinked.lean`, `ArchBetween.lean`: `Top.IsGlobal`, `Top.realOf`, `Top.GoodOrigin`, `Top.Given`, `RealTower.Smooth`, `RealTower.Flat`, `Ht.AmpleQ`.
  - `Development/AutomorphicSpectrum/Statements/TowerExistence/GoodTowerExistsX.lean`: `Top.GoodOrigin.Extra`, `Top.GoodTowerExistsX`.
- `STATEMENT-READ`: `ReciprocityTheory.ChartRestriction.G.Geo.AnLogRes`, `ReciprocityTheory.AnForm.M.FinHolAtlas`, `GlobalTheory.CompanionTheory.Ar.Cmp.IsEmbedded`, `GlobalTheory.CompanionTheory.Ar.Cmp.IsSncModel`, `GlobalTheory.CompanionTheory.Ar.RefGeo`.
- Disagreements (sketch vs Lean):
  1. `results_part9.jsonl` says `GoodOrigin.Extra` gives "the constant `R p = 4` at primes of $S_B$"; verified in `GoodTowerExistsX.lean`: `GoodOrigin.Extra` is the conjunction of (i) existence of local holomorphic lifts $\lambda$ of `Fx.pt` whose affine coordinates are local immersions on every `(o.Sys a).X` and (ii) `(o.Or B a).𝔐.R p = 4` for all $B, a$ and $p \in o.S\ B$.
  2. `results_part9.jsonl` lists `hostRd` and `hostLval` in `audit_C14#C14-R11` (though not in `lean_roots` of `P9.S6.R01`), and `GoodOrigin.lean` defines `Top.Given`. Both are read; `hostRd` and `hostLval` belong to the Volume Theorem statement (`P9.S7.R21`), not `R01`.
- Extra deps used beyond `results_part9.jsonl` (`deps: []` for `P9.S6.R01`): `P9.S1.R01`, `P9.S1.R02`, `P9.S1.R03`, `P9.S1.R04`, `P9.S1.R05`, `P9.S1.R08`, `P9.S1.R14`, `P9.S1.R21`, `P9.S4.R01`, `P9.S4.R06`, `P9.S5.R01` (these earlier Part IX definitions and notions are referenced in unfolding `RootModel`, `HodgeCpt`, `PB.AnSys`, `PB.Realis`, and `IsGlobal`).
- STATEMENT PASS (Ready C): Unfolded `Tor.Host`, `Tor.Datum`, `Tor.Level`, `Tor.SAB`, `Tor.Moduli`, `Tor.Coeff`, `Tor.Model`, `Tor.LocalSystem`, `N2`, `Model.SplitFibres`, `Model.N3`, `Model.N4`, `Top.IsGlobal`, `SplitComps`, `PB.AnSys`, `PB.Realis`, `PB.IsUniformised`, `HodgeCpt`, `HodgeCpt.OmVB`, `HodgeCpt.Flag`, `Flag.RootLines`, `Flag.IsHodgeLine`, `Top.RootModel`, `Top.RootTower`, `FixedData`, `RootOrigin`, `TowerOrigin`, `Top.GoodOrigin`, and `GoodOrigin.Extra` completely into ordinary mathematical terms and earlier paper notions. Zero Lean identifiers appear in the printed statements or definitions. PASS.

### P9.S6.R04 (Theorem: Good towers exist; Origin F, Mode prove, Ready C, Split REQUIRED)
Split into helper lemmas `res:P9.S6.R04.L1`, `res:P9.S6.R04.L2`, `res:P9.S6.R04.L3`, `res:P9.S6.R04.L4`, followed by `res:P9.S6.R04`.
- `PROOF-READ`:
  - `Development/AutomorphicSpectrum/Proofs/GeometryProofs/ExistsGoodRootTower.lean`: `TopTower.comp_data`, `TopTower.level_data`, `TopTower.exists_good_tower` (`GlobalTheory.T.exists_good_root_tower`).
  - `Development/AutomorphicSpectrum/Proofs/GeometryProofs/GenericPointsFiniteNonempty.lean`: `Comps.finite_nonempty_maximal`.
  - `Development/AutomorphicSpectrum/Proofs/GeometryProofs/ExistsReferenceGeometrySameGeneric.lean`: `exists_refGeo` (lines 1–207).
  - `Development/WeilBound/CoreStatements/CentralCharts/ReferenceGeometryHolomorphicInverse.lean`: `reference_geometry_holomorphic_inverse` (lines 150–165), `An.central_chart`, `An.local_bounds`.
  - `Development/WeilBound/CoreStatements/CentralCharts/OneLeDimFl.lean`: `An.of_local`, `An.one_le_dimFl`.
  - `Development/WeilBound/CoreStatements/CentralCharts/ChartAnalytic.lean`: `An.label_data`, `An.root_data`.
  - `Development/AutomorphicSpectrum/Proofs/GeometryProofs/GlobalPairSumGramBound.lean`: `FramePeriods.exists_isFramePeriods` (lines 203–323).
  - `Development/AutomorphicSpectrum/Proofs/MetricProofs/UniformisedDegreePolynomialAntisymmetric.lean`: `PB.anSys_proportional`.
  - `Development/WeilBound/CoreStatements/PluriharmonicCharts/XPerInt.lean`: `PositivityTheory.Xgp.t_per_int`.
  - `Development/WeilBound/CoreStatements/PluriharmonicCharts/XPerPoint.lean`: `PositivityTheory.Xgp.t_per_point`.
  - `Development/WeilBound/CoreStatements/CentralCharts/GapPolynomialPositive.lean`: `AnalyticReference.gap_polynomial_positive`.
  - `Development/WeilBound/CoreStatements/CentralCharts/FlagImmersion.lean`: `AnalyticReference.unif_of`.
  - `Development/AutomorphicSpectrum/Proofs/MetricProofs/NefPolarization.lean`: `PB.nefPol`.
  - `Development/AutomorphicSpectrum/Proofs/GeometryProofs/ReferenceGeometryMultihomogForm.lean`: `ExRefEff.BdForm.bd_form` (lines 338–357).
  - `Development/AutomorphicSpectrum/Proofs/GeometryProofs/ExistsEffectiveWeightSection.lean`: `ExRefEff.isEff_of_data`, `ExRefEff.exists_eff` (lines 1–262).
  - `Development/AutomorphicSpectrum/Proofs/GeometryProofs/EffectiveScaledWeightOfRetraction.lean`: `RefRoot.stepLine`, `RefRoot.refModel`, `RefRoot.refFixed`, `RefRoot.refOrigin`, `RefRoot.refRoot` (lines 1–367).
  - `Development/AutomorphicSpectrum/Proofs/GeometryProofs/RootOriginGoodPrimesFinite.lean`: `ChangeGeo.exists_cover` (lines 1–126).
  - `Development/AutomorphicSpectrum/Proofs/GeometryProofs/RootOriginCoordsOverField.lean`: `root_model_on_cover` (lines 38–224).
  - `Development/AutomorphicSpectrum/Proofs/GeometryProofs/GenericCoordsDescendSubfield.lean`: `exists_sat_model` (lines 472–486).
  - `Development/AutomorphicSpectrum/Proofs/GeometryProofs/HodgeCptLabelBases.lean`: `HFlag.exists_flag_model` (lines 295–380).
  - `Development/AutomorphicSpectrum/Proofs/GeometryProofs/ExistsCoordsForComponent.lean`: `exists_eigBase` (lines 285–403).
  - `Development/AutomorphicSpectrum/Proofs/GeometryProofs/HodgeCptFlagXdeg.lean`: `HodgeLine.exists_hodgeLine` (lines 438–500).
  - `Development/WeilBound/CoreStatements/CentralCharts/IsCoeffAtOfSmul.lean`: `AnalyticReference.An.central` (lines 107–185).
  - `Development/AutomorphicSpectrum/Proofs/MetricProofs/AnalyticSystemRegularityProperties.lean` and `MongeAmpereSingularTotalMassDegree.lean`: `PB.anSys_open_basics`, `PB.AnSys.eventually_mInt_potT`, `PB.AnSys.mIntegrable_potH_and_mInt_eq_degNum`.
  - `Development/WeilBound/CoreStatements/PluriharmonicCharts/LeviDiagonalOfIsPeriodChart.lean` and `PeriodChartPotentialLeviForm.lean`: `levi_cellMat_potential_at_zero_eq_sum`, `levi_diagonal_of_isPeriodChart` (lines 1025–1085).
  - `Development/AutomorphicSpectrum/Proofs/GeometryProofs/ExistsFiniteExtensionPrimes.lean`: `ChgField.exists_field` (lines 81–115).
  - `Development/AutomorphicSpectrum/Proofs/GeometryProofs/HodgeCptProjectiveModel.lean`: `TopHodge.tors_weil` (lines 223–233), `TopHodge.exists_hodgeCpt_htFree` (lines 270–377).
  - `Development/AutomorphicSpectrum/Proofs/GeometryProofs/FlatZeroFromResolutionAndGaga.lean` and `FlatFirstFromResolutionAndGaga.lean`: `Flat.A0.flat_zero_of_resolution_gaga`, `Flat.FlatFirstTheorem.flat_first_of_resolution_gaga`.
- `STATEMENT-READ` (signatures read; full proof bodies not read):
  - `GlobalTheory.T.isCptGen_residue_field_generic` (`isCptGen_of_maximal`), `GlobalTheory.T.exists_coords_of_generic_point`, `GlobalTheory.T.coords_with_constants_map`, `GlobalTheory.T.lowerBound_height_on_boundary`, `GlobalTheory.T.ample_of_single_coord_block`, `GlobalTheory.T.holomorphic_atlas_coord_compat`, `GlobalTheory.T.holomorphic_inverse_chart_value`, `GlobalTheory.T.coords_after_finite_extension`, `GlobalTheory.T.exists_analytic_log_resolution`, `GlobalTheory.T.log_resolution_functorial_holomorphic`, `GlobalTheory.T.log_resolution_reindexed`, `GlobalTheory.T.positive_homogeneous_potential`, `GlobalTheory.T.uniformised_potential_integral_formula`.
- Disagreements (sketch vs Lean):
  1. `GlobalTheory.T.exists_good_root_tower` explicitly takes `Top.Given`, `Out.WeilSt`, `Flat.FlatLineGenerator`, and `Flat.FlatLineGeneratorComponent` as hypotheses; in the paper `FlatLineGenerator` and `FlatLineGeneratorComponent` are noted as derived from resolution and GAGA (`flat_zero_from_resolution_and_gaga`, `flat_first_from_resolution_and_gaga`), and the relevant components of `Top.Given` (`N_{1c}`, `ResKStatement`, `GagaSections`, `FarguesHodgeTate`, `PB.Inputs`, `siuZ`, `RegGlobalStatement`, etc.) are listed explicitly.
  2. `GlobalTheory.T.uniformised_degree_polynomial_antisymmetric` is listed in `results_part9.jsonl` under `P9.S6.R12`, but in Lean it is already used inside `P9.S6.R04` (via `AnalyticReference.gap_polynomial_positive` inside `exists_effective_weight_section`). It depends only on `PB.Inputs` (`P9.S1`/`P9.S2`), `\cref{res:A.9.14}`, and uniformisation, not on `RootTower` or `P9.S6.R06`. To respect the topological order rule (no forward citations), we prove it inside `res:P9.S6.R04.L3`~(i).
- Extra deps used beyond `results_part9.jsonl`: `P9.S1.R01`, `P9.S1.R02`, `P9.S1.R04`, `P9.S1.R14`, `P9.S1.R21`, `P9.S2.R24`, `P9.S4.R11`, `P9.S4.R12`, `P9.S4.R13`, `P9.S5.R01`, `A.9.1`, `A.9.2`, `A.9.9`, `A.9.11`, `A.9.14` (plus `P9.S6.R01` and `A.9.7`, `A.9.8` already in `deps`).
- STATEMENT PASS (Ready C): Unfolded `GoodOrigin.Extra`, `IsGlobal`, `SplitComps`, `Host`, `Datum`, `Level`, `Coeff`, `Model`, `RootTower`, `GoodOrigin`, and all components of `Top.Given` into earlier paper notions and standard mathematics. Zero Lean identifiers in printed statements. PASS.

---

## DELEGATED TO THE FORMALIZATION (via `\LeanRef{...}`)

1. `GlobalTheory.CompanionTheory.Ar.Comps.finite_nonempty_maximal` (`PROOF-READ`): routine Noetherian-space finiteness and non-emptiness of maximal points of a projective scheme over $\mathcal O_F$ given $X_o(l)\ne\emptyset$.
2. `GlobalTheory.CompanionTheory.Ar.isCptGen_of_maximal` (`STATEMENT-READ`): routine stalk-to-residue-field isomorphism and injectivity of specialisation maps at a maximal point of a normal scheme.
3. `GlobalTheory.T.exists_coords_for_component` (`PROOF-READ` via `exists_eigBase`): resolution, coherent eigenlattice projection, and vector-bundle refinement over $\Omega_0$ from `ResKStatement`; bundled inside `res:P9.S6.R04.L1` Step 1.
4. `GlobalTheory.T.coords_with_constants_map` (`STATEMENT-READ`): adjoining generic flag transition matrices over $\Omega_0$ and refining to an SNC model of dimension $d_{Fl}$; bundled inside `res:P9.S6.R04.L1` Step 2.
5. `GlobalTheory.T.generic_coords_descend_subfield` (`PROOF-READ` for top assembly `exists_sat_model`): descending flag coordinates to a saturated projective flag model with `Fl.RootLines`; bundled inside `res:P9.S6.R04.L1` Step 3.
6. `GlobalTheory.CompanionTheory.Ar.exists_refGeo` (`PROOF-READ`): routine Segre block reindexing to obtain `EmbedsGeneric` on the $k_0$-block.
7. `GlobalTheory.T.hodge_cpt_flag_xdeg` (`PROOF-READ` via `HodgeLine.exists_hodgeLine`): existence of conjugation-invariant Hermitian bundles $\mathrm{sing}_r$ (with logarithmic boundary singularities) representing the Hodge metric on `Fl.rootLat`.
8. `GlobalTheory.T.lowerBound_height_on_boundary` (`STATEMENT-READ`): application of analytic log resolution (`P9.S1.R14`(ii)) to produce $(R,L,\mathsf s)$ for an SNC boundary ideal.
9. `GlobalTheory.T.global_pair_sum_gram_bound` (`PROOF-READ` for `exists_isFramePeriods`) and `AnalyticReference.An.label_data` (`PROOF-READ`): local Hodge Gram matrix period bounds on SNC charts using flat-line generators; bundled inside `res:P9.S6.R04.L2` Step 1.
10. `AnalyticReference.An.root_data` (`PROOF-READ`): algebraic telescoping of leading-minor ratios along the Hodge flag on SNC charts.
11. `AnalyticReference.An.central` (`PROOF-READ`), `AnalyticReference.An.central_chart` (`PROOF-READ`), and `AnalyticReference.An.local_bounds` (`PROOF-READ`): comparing the top exterior wedge against the flat-line generator to obtain a unit-denominator chart ratio and determinant cancellation over all $N$ indices yielding pluriharmonicity at $i=N-1$.
12. `AnalyticReference.An.of_local` (`PROOF-READ`): shifting by Fubini--Study bundles and invoking `RegGlobalStatement` (\cref{res:A.9.14}) to assemble `Sys` and `Re` with $\pi_{\mathrm{Re}}=\mathrm{id}$.
13. `GlobalTheory.CompanionTheory.Ar.PB.anSys_open_basics` (`PROOF-READ`), `GlobalTheory.CompanionTheory.Ar.PB.AnSys.eventually_mInt_potT` (`PROOF-READ`), and `GlobalTheory.CompanionTheory.Ar.PB.AnSys.mIntegrable_potH_and_mInt_eq_degNum` (`PROOF-READ`): chart-nullity of the analytic boundary divisor $\{\mathsf s_S=0\}$, Stokes identity for $\phi_{p,t}$ on $X_S$, and signed Monge--Amp\`ere convergence (\cref{res:A.9.14}(a)(iii)) identifying the singular $\mathrm{potH}$ integrals with $P^{\deg}_S$.
14. `PositivityTheory.Xgp.per_diag.levi_diagonal_of_isPeriodChart` (`PROOF-READ`): unitary/cell decomposition modulo pluriharmonic terms and explicit differentiation of leading minors on $D_{N,j}$ diagonalising the Levi form of `stepPot`.
15. `PositivityTheory.Xgp.t_per_point` (`PROOF-READ`): determinant computation of the mixed Monge--Ampère density in the diagonal frame and strict positivity at the flag-immersion point.
16. `PositivityTheory.Xgp.t_per_int` (`PROOF-READ`): integration over a partition of unity on $X_S$ and weight change of variables $c_{\tau,i}=\lambda_{\tau,i}-\lambda_{\tau,i+1}$.
17. `GlobalTheory.CompanionTheory.Ar.ExRefEff.BdForm.bd_form` (`PROOF-READ`): routine dehomogenisation of an SNC boundary generator on a chart to obtain $\beta$.
18. `AnalyticReference.unif_of` (`PROOF-READ`): routine verification that `A.Sys` satisfies `IsUniformised` via local period charts of the universal family and Kodaira--Spencer non-degeneracy.
19. `AnalyticReference.gap_polynomial_positive` (`PROOF-READ`): routine evaluation of `anSys_proportional` on strictly decreasing $\nu$.
20. `GlobalTheory.CompanionTheory.Ar.PB.nefPol` (`PROOF-READ`): verification of generic nefness and application of `siuZ` (\cref{res:P9.S2.R24}) to obtain the global section $e$.
21. `GlobalTheory.CompanionTheory.Ar.ExRefEff.isEff_of_data` and `ExRefEff.exists_eff` (`PROOF-READ`): routine multidegree cancellation and chart-ring bookkeeping for $s_E$.
22. `GlobalTheory.T.ample_of_single_coord_block` (`STATEMENT-READ`): routine ampleness of $\cO_{k_0}(1)$ from `EmbedsGeneric`.
23. `GlobalTheory.T.holomorphic_atlas_coord_compat` and `GlobalTheory.T.holomorphic_inverse_chart_value` (`STATEMENT-READ`): routine chart compatibility and chain-rule transfer of injectivity of differentials along $\mathrm{inv}$.
24. `GlobalTheory.CompanionTheory.Ar.RefRoot.refRoot` (`PROOF-READ`) and `GlobalTheory.CompanionTheory.Ar.TopTower.comp_data` (`PROOF-READ`): routine packaging of `(Fx, R, o)` and `stepLine` telescoping.
25. `GlobalTheory.T.exists_finite_extension_primes` (`PROOF-READ` via `ChgField.exists_field`) and `GlobalTheory.T.coords_after_finite_extension` (`STATEMENT-READ`): finite field extension for $\mathsf p^4$-torsion and $\zeta_{\mathsf p^4}$, followed by resolution.
26. `GlobalTheory.T.hodge_cpt_projective_model` (`PROOF-READ` via `TopHodge.exists_hodgeCpt_htFree` and `tors_weil`): Weil-pairing pullbacks, Fargues Hodge--Tate coherence, coherent common blow-up, and Dedekind-different twist to produce a `HodgeCpt` with `HTFree` and `OmVB` over $S$.
27. `GlobalTheory.T.hodge_cpt_label_bases` (`PROOF-READ` for `exists_flag_model`) and `GlobalTheory.CompanionTheory.Ar.ChangeGeo.exists_cover` (`PROOF-READ`): flag pull-back and vector-bundle comparison over $S$.
28. `GlobalTheory.T.exists_analytic_log_resolution`, `GlobalTheory.T.log_resolution_functorial_holomorphic`, `GlobalTheory.T.log_resolution_reindexed` (`STATEMENT-READ`): existence and functoriality of analytic log resolutions (\cref{res:P9.S1.R14}(ii)).
29. `GlobalTheory.T.positive_homogeneous_potential` (`STATEMENT-READ`): constructing a smooth flat conjugation-invariant Hermitian bundle from a positive homogeneous real-analytic modulus.
30. `GlobalTheory.CompanionTheory.Ar.root_model_on_cover` (`PROOF-READ`): twisting Hermitian metrics and realisations by the flat correction bundles $T_r$.

---

## Ledger entries
None in `P9_S6_a.tex`. All top-level proofs and main arguments of `P9.S6.R01` and `P9.S6.R04` (`res:P9.S6.R01.D1`–`R01` and `res:P9.S6.R04.L1`–`R04`) are reconstructed from the `PROOF-READ` Lean files; the deeper sub-cones listed as `STATEMENT-READ` above are delegated by `\LeanRef{...}` with their Lean entry points recorded in `DELEGATED TO THE FORMALIZATION`.

---

## REVIEW RESPONSES
All blockers, majors, wrong/deviating statements, and minor issues identified in `E:/Riemann Hypothesis/paper/tex/reviews/P9_S6_a.review.md` were repaired in `E:/Riemann Hypothesis/paper/tex/sections/P9_S6_a.tex`:

1. **Conventions (`CoordTie`)**: Replaced the fabricated residue-map definition of `coordinate-tied over \Z` with the four exact fields of `GlobalTheory.CompanionTheory.Ar.CoordTie` (`CoordsAt.lean:15-23`): bijective generic stalk map and injective specialisation maps (`IsCptGen ξ`), Segre chart coverage on `Cpt(ξ)`, affine openness of each chart locus `{q \in X : \eta_\xi \rightsquigarrow q \text{ and } q \text{ admits chart } c'}`, and exact characterisation of intersection of `\mathcal R_\xi(\mathsf p)` over chart `c'` as the `\Z`-subalgebra generated by the Segre chart ratios.
2. **`res:P9.S6.R01.D1` (major / DEVIATION)**: Renamed the trace sum `\mathsf t` in `(b)` to `\mathsf T(a)` to remove the clash with `\mathsf t=(G,P)` in `(d)`; specified "principally polarised `\cO_E`-abelian scheme of Lie signature `(p,q)`" in `(d)` (`Tor.Obj`); replaced `l.A=1` with `A=1`, added the missing hypothesis that `l` is good at every prime `\mathsf p` (`GoodOrigin.lean:30`, `hg : \forall p, p.Prime \to l.GoodAt p`), and introduced `c_1 = F_1` explicitly in `(e)`.
3. **`res:P9.S6.R01.D2` (blocker / WRONG)**: Replaced the wrong dimension variable `e` in `r_W(y) := \exp(1) - 2\log\norm{\mathsf s_S(y)}_{L_S}` (`IsRegFamilyInhabitStatement.lean:15`); wrote out the explicit `formPoly` sum formula for `P^{\deg}_S` and `PB` together with the `gapX` linear substitution `x_{\tau,i} \mapsto x_{\tau,i}-x_{\tau,i+1}` (`0 \le i < N-1`) sending `PB` to `PBs` and (at `x_{\mathrm{none}}=0`) to `PBwt` (`PairRelationOfScaledRatio.lean:9-25`, `MetricsProjectionFormulaNef.lean:235-238`); polished `(a)` smoothness wording and replaced `\operatorname{diag}(-1^{N-j}, 1^j)` in `(c)` with `\operatorname{diag}(\underbrace{-1,\dots,-1}_{N-j},\underbrace{1,\dots,1}_{j})` and clarified `\Delta_0(g):=0` and the Maurer--Cartan differential.
4. **`res:P9.S6.R01.D3` (blocker / WRONG)**: Fixed `IsGrNorm` index shift (`\det\Gamma_{<k+1}/\det\Gamma_{<k}` with `\det\Gamma_{<0}:=1`, matching `leadMinor \Gamma s` on `<s`, `HodgeIPIffHodgeFormConj.lean:44-52`) and named the local frame `b'`; fixed `IsGenericFlag` from literal basis equality to equal `flagStep` spans (`IsGenericFlag.lean:37-47`); removed raw Lean syntax (`\Lambda_{\mathrm{Lie}}(M_{\mathrm{Lie}},\mathsf p)`, `s_Y\circ f\circ\xi`, `\iota_D(r)=(s_D(r),k_D(r))`); clarified geometric `FullTorsion`, `OmVB` restriction map `\mathrm{Li}^\vee \twoheadrightarrow V_{\mathrm{gen}}(s)^\vee`, local frameable flag `sub`, and closed points `z(\mathrm{pt})`.
5. **`res:P9.S6.R01` (major / DEVIATION)**: Replaced all Lean dot projections (`M.\mathrm{ar}_t`, `M(B,c).PP`, etc.) with subscripted functional notation and replaced `J_{\mathrm{Re}}=\top` with `J_{\mathrm{Re}}=(1)`; fixed `FixedData` (removed ungrounded continuity/homogeneity/nonnegativity on `h_f` and `k_A \ge 1`), `AmpleQ` (`\mathsf m_0, \ell \in \N` and non-vanishing at `L`-valued cone points over characteristic-`0` fields, renaming `\mathsf m` to avoid clashing with `Fx`), `Proportional` (added the third conjunct `\mathrm{geoFun}_{M(B,c)}=\mathrm{geoFun}_{M(B',c)}` on `RPA`), `EffDiff` (added `\mathsf n_a = \mathsf q\,\mathrm{coef}_M(\nu,-1)(a)\in\Z` and used `\Gamma^{\mathrm{int}}_1` to avoid clashing with `\nu`), `RootOrigin` (`fund_sing`, `ref_none`, and non-prime-fibre restriction in `eff`), and `I_1`–`Prop_F`.
6. **`res:P9.S6.R04.L1` (minor / DEVIATION)**: Added missing `\cref{res:A.9.9}` (existence/non-emptiness of `X_o(l)`), fixed italic `(Li',M',\rho')` to `(\mathrm{Li}',M',\rho')`, and noted the coherent eigenlattice projection onto `V_{\mathrm{gen}}(s)` + common projective refinement blow-up in Step 1 (`exists_eigBase`).
7. **`res:P9.S6.R04.L2` (major / DEVIATION)**: Fixed wrong citations in the statement header (`\cref{res:P9.S2.R22}` replaced by `\cref{res:P9.S1.R01,res:P9.S1.R02,res:P9.S1.R14,res:A.9.2,res:A.9.14}` + flat-line generators) and proof (`\cref{res:A.9.4}` replaced by `\cref{res:A.9.14}`); matched `(i)` to `exists_holomorphic_section_of_analytic` (`\exists\mathrm{inv}` with internal `X_{\mathrm{Sys}}=X_R, \pi_{\mathrm{Re}}=\mathrm{inv}=\mathrm{id}` noted parenthetically, quantified `x, z`, fixed `J_{\mathrm{Re}}=(1)`); removed false "smooth" claim from singular Hodge root bundles `\mathrm{sing}_r`; added `AnalyticReference.An.central` (`IsCoeffAtOfSmul.lean:107-185`) in Step 2 explaining the exterior-wedge / flat-line generator unit-denominator ratio.
8. **`res:P9.S6.R04.L3` (major / DEVIATION)**: Removed spurious `U_S^c`-null and `potH`-integrable hypotheses from `(i)`; inserted the missing proof bridge deriving them via `anSys_open_basics`, `AnSys.eventually_mInt_potT`, and `\cref{res:A.9.14}\textup{(a)(iii)}` (`AnSys.mIntegrable_potH_and_mInt_eq_degNum`), plus the unitary/cell decomposition behind `levi_diagonal_of_isPeriodChart`; resolved `v`/`\nu` (`\kappa` and `\mathsf D(x)`), `\mathsf k` (`i_1<i_2`), and `G` (`G_{\mathfrak M}`) clashes; fixed `(-r_2)`, `r_2=0`, and `J_{\mathrm{Re}}=\top`.
9. **`res:P9.S6.R04.L4` (minor / DEVIATION)**: Broadened hypotheses to arbitrary `(Y,\mathrm{Sys},\mathrm{Fx},R,o)` with `\deg(\mathrm{Fl})=1`, `R_{\mathrm{Re}}` embedded, and `\pi_{\mathrm{Re}}` bijective matching `TopTower.level_data`; fixed `J_{\mathrm{Re}'}=(1)`; unpacked `hodge_cpt_projective_model` (`tors_weil`, coherent `\Lambda^{\mathrm{HT},\vee}_{\mathsf p^4}`, blow-up, Dedekind twist) in Stage 1 and `positive_homogeneous_potential` in Stage 2.
10. **`res:P9.S6.R04` (minor / EXACT)**: Clarified flat-line-generator derivation in header and replaced `J_{\mathrm{Re},a}=\top` and `J_{\mathrm{Re}}=\top` with `(1)` in proof. Recompiled after all repairs with `--name P9_S6_a`: `18` pages, `0` undefined control sequences, `0` multiply defined labels, `0` overfull boxes > 10pt (`max 4pt`), `49` expected external undefined references.
