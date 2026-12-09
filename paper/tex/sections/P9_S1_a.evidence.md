# Evidence Report: P9_S1_a

**Chunk:** `P9_S1_a` (Part IX, Section 1: *Arithmetic intersection numbers in the form used*, chunk 1 of 3)
**Units covered (12 units in file order, plus 3 helper lemmas):**
`P9.S1.R01` (+ `P9.S1.R01.L1`), `P9.S1.R02` (+ `P9.S1.R02.L1`), `P9.S1.R03`, `P9.S1.R04`, `P9.S1.R05` (+ `P9.S1.R05.L1`), `P9.S1.R06`, `P9.S1.R07`, `P9.S1.R13`, `P9.S1.R14`, `P9.S1.R08`, `P9.S1.R09`, `P9.S1.R10`.
**Compiled output:** `OK P9_S1_a pages=21` (`0` undefined control sequences, `0` multiply defined labels, `0` overfull boxes > 10pt; `12` undefined references to other sections/appendices as expected when compiled standalone).

---

## 1. Lean Declarations Read

### `P9.S1.R01` & `P9.S1.R01.L1`
- `ReciprocityTheory.ChartRestriction.G.Geo.IsArithVar` (`IsIntersectionFamily.lean:34-37`) — **PROOF-READ** (definition)
- `ReciprocityTheory.ChartRestriction.G.Geo.IsMultiProjPrime` (`IsIntersectionFamily.lean:28-30`) — **PROOF-READ** (definition)
- `ReciprocityTheory.ChartRestriction.G.Geo.mcPts` (`IsIntersectionFamily.lean:83-85`) — **PROOF-READ** (definition)
- `ReciprocityTheory.ChartRestriction.G.Geo.mCoordIdeal` (`ArithmeticHilbertSamuelLowerBound.lean:17-19`) — **PROOF-READ** (definition)
- `ReciprocityTheory.ChartRestriction.G.Geo.mConeMap` (`ArithmeticHilbertSamuelLowerBound.lean:14-16`) — **PROOF-READ** (definition)
- `ReciprocityTheory.ChartRestriction.G.Geo.Birational` (`ArithmeticHilbertSamuelLowerBound.lean:26-29`) — **PROOF-READ** (definition)
- `GroundTheory.Heights₂.Heights.HilbertSamuel.BlockBirational` (`StatementsArith.lean:137-141`) — **PROOF-READ** (definition)
- `ReciprocityTheory.ChartRestriction.G.AI.I2.ArithVarZeroStatement` (`ThmISt.lean:16-18`) — **PROOF-READ** (definition)
- `GroundTheory.Heights₂.Heights.Inter.arithVarZero` (`ArithVarZero.lean:97-173`) — **PROOF-READ**
- `GroundTheory.Heights₂.Heights.HilbertSamuel.BirationalModelExists.proof` (`PBirationalModelExists.lean:189-196`) — **PROOF-READ**
- `GlobalTheory.CompanionTheory.Ar.Giv.ResTop.charZero_of_horizontal` (`ResolutionExistsOfResolutionStatement.lean:37-46`) — **PROOF-READ**

### `P9.S1.R02` & `P9.S1.R02.L1`
- `ReciprocityTheory.ChartRestriction.G.Geo.HermLine` (`IsIntersectionFamily.lean:88-96`) — **PROOF-READ** (structure)
- `ReciprocityTheory.ChartRestriction.G.Geo.IsSmoothHerm` (`IsIntersectionFamily.lean:97-99`) — **PROOF-READ** (definition)
- `ReciprocityTheory.ChartRestriction.G.Geo.HermLine.tensor` (`IsIntersectionFamily.lean:100-110`) — **PROOF-READ** (definition)
- `ReciprocityTheory.ChartRestriction.G.Geo.HermLine.ofMetrics` (`IsIntersectionFamily.lean:157-168`) — **PROOF-READ** (definition)
- `ReciprocityTheory.ChartRestriction.G.Geo.logNorm` (`IsIntersectionFamily.lean:147-149`) — **PROOF-READ** (definition)
- `GroundTheory.Heights₂.Heights.HilbertSamuel.HermLine.zcomb` (`StatementsArith.lean:46-60`) — **PROOF-READ** (definition)
- `GroundTheory.Heights₂.Heights.HilbertSamuel.fsH` (`StatementsArith.lean:61-63`) — **PROOF-READ** (definition)
- `ReciprocityTheory.ChartRestriction.G.Geo.IsSemipositiveRel` (`ArithmeticHilbertSamuelLowerBound.lean:37-40`) — **PROOF-READ** (definition)
- `ReciprocityTheory.ChartRestriction.G.Geo.IsConjInvariantH` (`ArithmeticHilbertSamuelLowerBound.lean:44-46`) — **PROOF-READ** (definition)
- `ReciprocityTheory.ChartRestriction.G.Geo.MonomialsBounded` (`ArithmeticHilbertSamuelLowerBound.lean:76-78`) — **PROOF-READ** (definition)
- `ReciprocityTheory.ChartRestriction.G.Geo.leviForm` (`IsSemipositiveOn.lean:106-108`) — **PROOF-READ** (definition)
- `ReciprocityTheory.ChartRestriction.G.Geo.IsConeTangent` (`IsSemipositiveOn.lean:192-194`) — **PROOF-READ** (definition)
- `GroundTheory.Heights₂.Heights.HilbertSamuel.LeviCompHol.proof` (`PLeviCompHol.lean:11-61`) — **PROOF-READ**
- `GroundTheory.Heights₂.Heights.HilbertSamuel.LeviLogFlat.proof` (`PLeviLogFlat.lean:60-76`) — **PROOF-READ**
- `GroundTheory.Heights₂.Heights.HilbertSamuel.LeviHolPerturb.proof` (`PLeviHolPerturb.lean:169-181`) — **PROOF-READ**
- `GroundTheory.Heights₂.Heights.HilbertSamuel.LeviFSInvariant.proof` (`PLeviFSInvariant.lean:153-187`) — **PROOF-READ**
- `GroundTheory.Heights₂.Heights.HilbertSamuel.PerturbSemipos.proof` (`PPerturbSemipos.lean:45-74`) — **PROOF-READ**
- `GroundTheory.Heights₂.Heights.FsLineLevi.proof` (`PFsLineLevi.lean:44-74`) — **PROOF-READ**

### `P9.S1.R03`
- `ReciprocityTheory.ChartRestriction.G.Geo.divSupp` (`IsIntersectionFamily.lean:38-40`) — **PROOF-READ** (definition)
- `ReciprocityTheory.ChartRestriction.G.Geo.multAt` (`IsIntersectionFamily.lean:43-48`) — **PROOF-READ** (definition)
- `ReciprocityTheory.ChartRestriction.G.Geo.divCycle` (`IsIntersectionFamily.lean:52-60`) — **PROOF-READ** (definition)
- `ReciprocityTheory.ChartRestriction.G.Geo.charOf` (`IsIntersectionFamily.lean:61-63`) — **PROOF-READ** (definition)
- `ReciprocityTheory.ChartRestriction.G.Geo.geoNum` (`IsIntersectionFamily.lean:66-78`) — **PROOF-READ** (definition)
- `ReciprocityTheory.ChartRestriction.G.Geo.NefOnFibres` (`ArithmeticHilbertSamuelLowerBound.lean:47-51`) — **PROOF-READ** (definition)

### `P9.S1.R04`
- `ReciprocityTheory.ChartRestriction.G.Geo.maDensity` (`IsSemipositiveOn.lean:218-220`) — **PROOF-READ** (definition)
- `ReciprocityTheory.ChartRestriction.G.Geo.IsGoodProj` (`IsIntersectionFamily.lean:137-139`) — **PROOF-READ** (definition)
- `ReciprocityTheory.ChartRestriction.G.Geo.fibre` (`IsIntersectionFamily.lean:116-119`) — **PROOF-READ** (definition)
- `ReciprocityTheory.ChartRestriction.G.Geo.IsSheet` (`IsIntersectionFamily.lean:120-124`) — **PROOF-READ** (definition)
- `ReciprocityTheory.ChartRestriction.G.Geo.sheetDensity` (`IsIntersectionFamily.lean:125-132`) — **PROOF-READ** (definition)
- `ReciprocityTheory.ChartRestriction.G.Geo.ptsIntegralAt` (`IsIntersectionFamily.lean:133-136`) — **PROOF-READ** (definition)
- `ReciprocityTheory.ChartRestriction.G.Geo.ptsIntegral` (`IsIntersectionFamily.lean:140-146`) — **PROOF-READ** (definition)
- `ReciprocityTheory.ChartRestriction.G.Geo.arInt` (`IsIntersectionFamily.lean:150-152`) — **PROOF-READ** (definition)
- `ReciprocityTheory.ChartRestriction.G.Geo.geomDeg` (`ArithmeticHilbertSamuelLowerBound.lean:73-75`) — **PROOF-READ** (definition)
- `ReciprocityTheory.ChartRestriction.G.Geo.degC` (`ArithmeticHilbertSamuelLowerBound.lean:69-72`) — **PROOF-READ** (definition)
- `ReciprocityTheory.ChartRestriction.G.Geo.pot` (`InterSt.lean:9-12`) — **PROOF-READ** (definition)
- `ReciprocityTheory.ChartRestriction.G.Geo.IsSectionOn` (`InterSt.lean:13-16`) — **PROOF-READ** (definition)
- `ReciprocityTheory.ChartRestriction.G.Geo.LineTestStatement` (`InterSt.lean:119-121`) — **STATEMENT-READ**
- `ReciprocityTheory.ChartRestriction.G.Geo.ProjectiveLineHeightIntegral` (`InterSt.lean:113-115`) — **STATEMENT-READ**

### `P9.S1.R05` & `P9.S1.R05.L1`
- `ReciprocityTheory.ChartRestriction.G.Geo.chartLat` (`ArithmeticHilbertSamuelLowerBound.lean:55-61`) — **PROOF-READ** (definition)
- `ReciprocityTheory.ChartRestriction.G.Geo.chartLatNm` (`ArithmeticHilbertSamuelLowerBound.lean:62-68`) — **PROOF-READ** (definition)
- `ReciprocityTheory.ChartRestriction.G.Geo.secM` (`ArithmeticHilbertSamuelLowerBound.lean:52-54`) — **PROOF-READ** (definition)
- `ReciprocityTheory.ChartRestriction.G.Geo.IsSmallH` (`ArithmeticHilbertSamuelLowerBound.lean:20-25`) — **PROOF-READ** (definition)
- `GroundTheory.Heights₂.Heights.HilbertSamuel.IsBoundedH` (`StatementsArith.lean:39-45`) — **PROOF-READ** (definition)
- `ReciprocityTheory.ChartRestriction.G.Geo.smallSectionCount` (`PenVol.lean:32-34`) — **PROOF-READ** (definition)
- `ReciprocityTheory.ChartRestriction.G.Geo.arVolP` (`PenVol.lean:35-38`) — **PROOF-READ** (definition)
- `GroundTheory.Heights₂.Heights.Targets.ChartLatFull.proof` (`PChartLatFull.lean:61-84`) — **PROOF-READ**
- `GroundTheory.Heights₂.Heights.HilbertSamuel.SectionLatticeFinite.proof` (`PSectionLatticeFinite.lean:258-334`) — **PROOF-READ**
- `GroundTheory.Heights₂.Heights.HilbertSamuel.Conductor.proof` (`PConductor.lean:102-160`) — **PROOF-READ**
- `GroundTheory.Heights₂.Heights.Model.FiniteIntegralClosure.proof` (`PFiniteIntegralClosure.lean:9-17`) — **PROOF-READ**
- `GroundTheory.Heights₂.Heights.HilbertSamuel.SectionBounded.exists_form_of_mem_chartRingZ` (`PSectionBounded.lean:155-190`) — **PROOF-READ**

### `P9.S1.R06`
- `ReciprocityTheory.ChartRestriction.G.Geo.GoodProjExistsStatement` (`InterSt.lean:17-20`) — **STATEMENT-READ**
- `ReciprocityTheory.ChartRestriction.G.Geo.goodProjExists` (`InterGood.lean:67-148`) — **PROOF-READ**
- `ReciprocityTheory.ChartRestriction.G.Geo.forms_not_algebraicIndependent` (`InterGoodG.lean:107-128`) — **PROOF-READ**
- `ReciprocityTheory.ChartRestriction.G.Geo.FibreFiniteStatement` (`InterSt.lean:21-25`) — **STATEMENT-READ**
- `ReciprocityTheory.ChartRestriction.G.Geo.fibreFinite` (`InterFib.lean:145-158`) — **PROOF-READ**
- `ReciprocityTheory.ChartRestriction.G.Geo.segre_rel` (`InterFib.lean:80-144`) — **PROOF-READ**
- `GlobalTheory.CompanionTheory.Ar.Pub.Seg.GoodChartDim` (`IntersectionExistsOfPoincareLelong.lean:76-78`) — **PROOF-READ** (assembly)
- `GlobalTheory.CompanionTheory.Ar.Pub.Seg.GoodChartModel` (`IntersectionExistsOfPoincareLelong.lean:79-81`) — **PROOF-READ** (assembly)
- `GlobalTheory.CompanionTheory.Ar.Pub.Seg.PtsGenericCount` (`IntersectionExistsOfPoincareLelong.lean:82-84`) — **PROOF-READ** (assembly)
- `GroundTheory.Heights₂.Heights.PtsGenericCount.Statement` (`StPtsGenericCount.lean:12-19`) — **STATEMENT-READ**
- `GroundTheory.Heights₂.Heights.PtsGenericCount.proof` (`PPtsGenericCount.lean:49-110`) — **PROOF-READ**
- `GlobalTheory.CompanionTheory.Ar.SegreChart.Chart.PtsSheetSimpleNull` (`SegreChartIntegralHolds.lean:49-51`) — **PROOF-READ** (assembly)
- `GroundTheory.Heights₂.Heights.PtsSheetSimpleNull.proof` (`PPtsSheetSimpleNull.lean:55-61`) — **PROOF-READ**
- `GlobalTheory.CompanionTheory.Ar.SegreChart.Chart.PtsSheetOnlyNull` (`SegreChartIntegralHolds.lean:52-54`) — **PROOF-READ** (assembly)
- `GroundTheory.Heights₂.Heights.PtsSheetOnlyNull.proof` (`PPtsSheetOnlyNull.lean:317-354`) — **PROOF-READ**
- `GroundTheory.Heights₂.Heights.CriticalFibreInfinite.proof` (`PCriticalFibreInfinite.lean:12-171`) — **PROOF-READ** (lines 12–152)
- `ReciprocityTheory.ChartRestriction.G.Geo.SheetIndepStatement` (`InterSt.lean:50-59`) — **STATEMENT-READ**
- `ReciprocityTheory.ChartRestriction.G.Geo.sheetIndep_of` (`InterSheet.lean:115-123`) — **PROOF-READ**
- `ReciprocityTheory.ChartRestriction.G.Geo.badSet_null` (`InterSheetB.lean:111-171`) — **PROOF-READ**
- `ReciprocityTheory.ChartRestriction.G.Geo.osgood` (`InterOsgood.lean:9-25`) — **PROOF-READ**

### `P9.S1.R07`
- `GlobalTheory.CompanionTheory.Ar.Pub.CxAbs.ptsAbsIntegrable` (`IntegrableAbsFibreSumOfIsCxVar.lean:153-173`) — **PROOF-READ**
- `GlobalTheory.CompanionTheory.Ar.Pub.CxAbs.absFibreSum_eq_sum_components_ae` (`IntegrableAbsFibreSumOfIsCxVar.lean:34-96`) — **PROOF-READ**
- `GroundTheory.Heights₂.Heights.Inter.PtsAbsIntegrable.Statement` (`StPtsAbsIntegrable.lean:12-19`) — **STATEMENT-READ**
- `ReciprocityTheory.ChartRestriction.G.Geo.PtsIntegrableStatement` (`InterSt.lean:26-33`) — **STATEMENT-READ**
- `GroundTheory.Heights₂.Heights.PtsIntegrable.of_found` (`PtsIntegrable.lean:34-41`) — **PROOF-READ**
- `GroundTheory.Heights₂.Heights.PtsSumMeasurable.proof` (`PPtsSumMeasurable.lean:13-141`) — **PROOF-READ** (lines 13–102)
- `GroundTheory.Heights₂.Heights.ForSecondHalf.PtsIntegrable.of_resExists` (`PtsIntegrable.lean:74-80`) — **PROOF-READ**
- `GlobalTheory.CompanionTheory.Ar.Pub.Seg.SliceMassFinite` (`IntersectionExistsOfPoincareLelong.lean:118-120`) — **PROOF-READ** (assembly)
- `GlobalTheory.CompanionTheory.Ar.Short.ChowClosing.SectionPerfect.coneDimOfChowForm_full` (`DvdOfForallEmultiplicityLe.lean:80-82`) — **PROOF-READ** (assembly)
- `GroundTheory.Heights₂.Heights.Inter.PointsAbsIntegrable.abs_maDensity_le` (`PPtsAbsIntegrable.lean:46-91`) — **PROOF-READ**
- `GlobalTheory.CompanionTheory.Ar.Pub.CxPosMeas.cxPosDens_aemeasurable_of_finite` (`AemeasurableCxPosDensity.lean:243-381`) — **PROOF-READ** (lines 243–324)
- `GlobalTheory.CompanionTheory.Ar.Pub.CxChart.logNorm_mass_lt_top` (`LintegralFibreLogNormFinite.lean:124-186`) — **PROOF-READ**
- `GlobalTheory.CompanionTheory.Ar.Pub.CxChart.cell_mass_lt_top` (`LintegralFibreLogNormFinite.lean:78-119`) — **PROOF-READ**
- `GlobalTheory.CompanionTheory.Ar.Pub.CxChart.PolyLog.integrable_chartAbsDens_log` (`IntegrableChartAbsDensity.lean:238-286`) — **PROOF-READ**
- `GlobalTheory.CompanionTheory.Ar.Pub.CxChart.PolyLog.lintegral_lt_top` (`IntegrableChartAbsDensity.lean:179-237`) — **PROOF-READ**
- `GlobalTheory.CompanionTheory.Ar.Pub.CxChart.PolyLog.bounded_part_finite` (`IntegrableChartAbsDensity.lean:168-178`) — **PROOF-READ**
- `GlobalTheory.CompanionTheory.Ar.Pub.CxChart.PolyLog.slab_bound` (`IntegrableChartAbsDensity.lean:127-167`) — **PROOF-READ**
- `GlobalTheory.T.exists_smooth_metrics_nonneg_density` (`ExistsSmoothMetricsNonnegDensityStatement.lean:22-31`) — **STATEMENT-READ**
- `GlobalTheory.T.exists_goodProj_first_coordinate` (`ExistsGoodProjFirstCoordinateStatement.lean:22-28`) — **STATEMENT-READ**
- `GlobalTheory.T.integral_density_independent_projection` (`IntegralDensityIndependentProjectionStatement.lean:17-26`) — **STATEMENT-READ**
- `GlobalTheory.CompanionTheory.Ar.Pub.CxPosIndep.cx_posPart_indep` (`IntegralDensityIndependentProjection.lean:71-157`) — **PROOF-READ**
- `GlobalTheory.T.integrable_chartAbsDensity` (`IntegrableChartAbsDensityStatement.lean:22-30`) — **STATEMENT-READ**

### `P9.S1.R13`
- `FunctorialResolution.FunctorialResolutionCharZero` (`Statements.lean:35-153`) — **STATEMENT-READ** (all component definitions `BlowupSequence`, `IsResolutionRuleCharZero`, `IsSmoothFunctorialRule`, `IsFieldExtensionFunctorialRule`, `IsPullbackSequence` read in full)
- `FunctorialResolution.functorialResolutionCharZero` (`HasSimpleNormalCrossingsOfInStrictNormalCrossing.lean:15-19`) — **PROOF-READ** (top term)
- `FunctorialResolution.FunctorialPrincipalizationCharZero` (`Statements.lean:160-264`) — **STATEMENT-READ** (all component definitions `IsPrincipalizingSequence`, `HasSimpleNormalCrossings`, `HasSimpleNormalCrossingsWith`, etc. read in full)
- `FunctorialResolution.functorialPrincipalizationCharZero` (`HasSimpleNormalCrossingsOfInStrictNormalCrossing.lean:102-104`) — **PROOF-READ** (top term)
- `FunctorialResolution.EmbeddedResolution.strongResolutionOfSingularitiesCharZero` (`HironakaTheorem.lean:69-78`) — **PROOF-READ** (top term)
- `FunctorialResolution.EmbeddedResolution.canonicalAlgorithmRules_isCorrect` (`PrincipalizationWithRadicalCenters.lean:42-45`) — **STATEMENT-READ**

### `P9.S1.R14`
- `ReciprocityTheory.ChartRestriction.G.Geo.ResK.ResKStatement` (`BlowupProjStatement.lean:66-71`) — **STATEMENT-READ** (with `IsResInput`, `IsResWithCoords`, `HasSncCoords`, `IsCoords` at lines 19–59)
- `PositivityTheory.ResPlug.FromRes.resK` (`PlugResK.lean:7-9`) — **PROOF-READ**
- `PositivityTheory.ResPlug.resK_of_weak` (`WeakPair.lean:68-91`) — **PROOF-READ**
- `GlobalTheory.T.coords_statement` (`CoordsStatementStatement.lean:7-9`) — **STATEMENT-READ**
- `GlobalTheory.CompanionTheory.Hypotheses₂.exists_closed_in_prod` (`PrincipalizationOfPrincipalisation.lean:37-49`) — **PROOF-READ**
- `ReciprocityTheory.ChartRestriction.G.Geo.AnLogRes` (`InterRes.lean:18-57`) — **PROOF-READ** (structure)
- `ReciprocityTheory.ChartRestriction.G.Geo.ResExistsStatement` (`InterRes.lean:66-70`) — **STATEMENT-READ**
- `GlobalTheory.CompanionTheory.Ar.Giv.resExists_of_resK` (`ResolutionExistsOfResolutionStatement.lean:84-136`) — **PROOF-READ**
- `GlobalTheory.T.multihomogeneous_lift_to_join` (`MultihomogeneousLiftToJoinStatement.lean:10-12`) — **STATEMENT-READ**
- `GlobalTheory.CompanionTheory.Ar.Giv.exists_snc_model_iso` (`MultihomogeneousLiftToJoin.lean:346-400`) — **PROOF-READ**
- `GlobalTheory.CompanionTheory.Ar.Giv.snc_of_res_local` (`MultihomogeneousLiftToJoin.lean:197-263`) — **PROOF-READ**
- `GlobalTheory.T.snc_model_embedded_log_resolution` (`SncModelEmbeddedLogResolutionStatement.lean:9-11`) — **STATEMENT-READ**
- `GlobalTheory.CompanionTheory.Ar.Cmp.SncRes.isEmbedded_of_isSncModel` (`SncModelEmbeddedLogResolution.lean:162-220`) — **PROOF-READ** (assembly lines 162–220)
- `GlobalTheory.T.multihomogeneous_nonvanishing_on_join` (`MultihomogeneousNonvanishingOnJoinStatement.lean:10-12`) — **STATEMENT-READ**
- `GlobalTheory.CompanionTheory.Ar.Giv.anLogRes_of_embedded_join` (`MultihomogeneousNonvanishingOnJoin.lean:353-422`) — **PROOF-READ** (lines 353–422)
- `GlobalTheory.CompanionTheory.Hypotheses₂.PrincipalisationCharZero` (`NotSubsetOfDenseCompl.lean:57-67`) — **STATEMENT-READ**
- `GlobalTheory.CompanionTheory.Hypotheses₂.ResolutionCharZero` (`ConclusionOfSmooth.lean:53-59`) — **STATEMENT-READ**
- `PositivityTheory.ResPlug.WeightsCompactStabilizer.principalisation_closed` (`PrincipalisationClosed.lean:14-39`) — **PROOF-READ**
- `GlobalTheory.CompanionTheory.Hypotheses₂.CentreOver.isIntegral_of_seq` (`PrincipalisationOfCharZero.lean:58-67`) — **PROOF-READ**
- `GlobalTheory.CompanionTheory.Hypotheses₂.Resolution.IsBlowupSeq.isProjOver` (`ConclusionOfSmooth.lean:40-48`) — **PROOF-READ**

### `P9.S1.R08`
- `ReciprocityTheory.ChartRestriction.G.Geo.PtsIndepStatement` (`InterSt.lean:34-41`) — **STATEMENT-READ**
- `ReciprocityTheory.ChartRestriction.G.Geo.ptsIndep_of` (`InterRed.lean:33-37`) — **PROOF-READ**
- `ReciprocityTheory.ChartRestriction.G.Geo.ResBridgeStatement` (`InterRes.lean:71-79`) — **STATEMENT-READ**
- `GroundTheory.Heights₂.Heights.HilbertSamuel.AnResBridge.bridge` (`AnResBridge.lean:103-114`) — **PROOF-READ** (and `brBad_null`, `brFibreSum_ae`)
- `GroundTheory.Heights₂.Heights.PtsIntegralProjIndep.Statement` (`StPtsIntegralProjIndep.lean:14-20`) — **STATEMENT-READ**
- `GroundTheory.Heights₂.Heights.PtsIntegralProjIndep.proof` (`PPtsIntegralProjIndep.lean:37-88`) — **PROOF-READ**
- `GroundTheory.Heights₂.Heights.SegreChartIntegral.Statement` (`StSegreChartIntegral.lean:16-27`) — **STATEMENT-READ**
- `GroundTheory.Heights₂.Heights.SegreChartIntegral.proof` (`PSegreChartIntegral.lean:39-92`) — **PROOF-READ**
- `GroundTheory.Heights₂.Heights.SegreChart.Statement` (`StSegreChart.lean:14-28`) — **STATEMENT-READ**
- `GroundTheory.Heights₂.Heights.SegreChart.proof` (`PSegreChart.lean:36-98`) — **PROOF-READ**
- `GroundTheory.Heights₂.Heights.PtsIntegralSegreChartProj.Statement` (`StPtsIntegralSegreChartProj.lean:16-27`) — **STATEMENT-READ**
- `GroundTheory.Heights₂.Heights.HilbertSamuel.Closed.SegreCoordGoodProj` (`AssemblyBase.lean:864-866`) — **PROOF-READ** (assembly)
- `GroundTheory.Heights₂.Heights.HilbertSamuel.Closed.SegrePartition` (`AssemblyBase.lean:858-860`) — **PROOF-READ** (assembly)
- `GroundTheory.Heights₂.Heights.PtsBilinear.Statement` (`StPtsBilinear.lean:13-23`) — **STATEMENT-READ**
- `GroundTheory.Heights₂.Heights.PtsBilinear.proof` (`PPtsBilinear.lean:170-193`) — **PROOF-READ**
- `GroundTheory.Heights₂.Heights.Inter.PtsAddFirst.Statement` (`StPtsAddFirst.lean:11-19`) — **STATEMENT-READ**
- `GroundTheory.Heights₂.Heights.Inter.PtsAddFirst.proof` (`PPtsAddFirst.lean:89-107`) — **PROOF-READ**

### `P9.S1.R09`
- `ReciprocityTheory.ChartRestriction.G.Geo.StokesStatement` (`InterSt.lean:68-75`) — **STATEMENT-READ**
- `GroundTheory.Heights₂.Heights.StokesStatement.of_found` (`Stokes.lean:13-55`) — **PROOF-READ**
- `GroundTheory.Heights₂.Heights.StokesOnVariety.Statement` (`StatementsCurrent.lean:115-122`) — **STATEMENT-READ**
- `PositivityTheory.Tls2.Pl.stokesOnVariety` (`Development.lean:40-47`) — **PROOF-READ** (assembly)
- `GroundTheory.Heights₂.Heights.AutoClose.TubeDeepMass` (`FieldNumbersLocalIntegralClosureFinite.lean:120-122`) — **PROOF-READ** (assembly)
- `GroundTheory.Heights₂.Heights.AutoClose.TubeEuclMass` (`HilbertSamuelUnbranchedPartConnected.lean:40-42`) — **PROOF-READ** (assembly)
- `GroundTheory.Heights₂.Heights.AutoClose.TubeDeepAreaCount` (`NumbersDVRC3ResidualContractionComponent.lean:139-141`) — **PROOF-READ** (assembly)
- `GroundTheory.Heights₂.Heights.HilbertSamuel.Closed.SheetImageAreaSet` (`AssemblyBase.lean:873-875`) — **PROOF-READ** (assembly)

### `P9.S1.R10`
- `PositivityTheory.Tls2.Pl.lelongLimit` (`Development.lean:48-59`) — **PROOF-READ** (assembly)
- `PositivityTheory.Tls2.Pl.lelongPolyLimit` (`Development.lean:60-65`) — **PROOF-READ** (assembly)
- `GroundTheory.Heights₂.Heights.LelongLimit.Statement` (`StLelongLimit.lean:12-21`) — **STATEMENT-READ**
- `GroundTheory.Heights₂.Heights.Targets.LelongPolyLimit.Statement` (`StLelongPolyLimit.lean:12-24`) — **STATEMENT-READ**
- `GroundTheory.Heights₂.Heights.Targets.LelongPolyLimit.of_mult_weight` (`PVarIntGraphX.lean:100-103`) — **PROOF-READ** (assembly)
- `GroundTheory.Heights₂.Heights.Targets.VarIntGraphCompact.closed` (`PVarIntGraphX.lean:29-31`) — **PROOF-READ** (assembly)
- `GroundTheory.Heights₂.Heights.Targets.LocalMultComap.proof` (`PLocalMultComap.lean:11-72`) — **PROOF-READ**
- `GroundTheory.Heights₂.Heights.DivisorGeneralPointBranches.Statement` (`StDivisorGeneralPointBranches.lean:11-28`) — **STATEMENT-READ**
- `GlobalTheory.CompanionTheory.ComplexSets.divisorGeneralPointBranches` (`DivisorGeneralPointBranches.lean:27-38`) — **PROOF-READ** (assembly)
- `GroundTheory.Heights₂.Heights.LelongLimitAtBranches.Statement` (`StLelongLimitAtBranches.lean:12-29`) — **STATEMENT-READ**
- `GlobalTheory.CompanionTheory.Ar.Lelong.lelongLimitAtBranches` (`LelongLimitAtBranches.lean:14-17`) — **PROOF-READ** (assembly)
- `GroundTheory.Heights₂.Heights.LocalOrder.Statement` (`StatementsCurrent.lean:131-141`) — **STATEMENT-READ**
- `GlobalTheory.CompanionTheory.Heights.BranchOrder.localOrder` (`SliceReducedAwayZariski.lean:43-45`) — **PROOF-READ** (assembly)
- `GlobalTheory.CompanionTheory.VarLelong.regMassNearSmall` (`SheetIdentityAll.lean:397-414`) — **PROOF-READ** (assembly)
- `GlobalTheory.CompanionTheory.Ar.Branch.branchProperAtPoint` (`BranchProperAtPointHolds.lean:166-329`) — **PROOF-READ** (assembly)
- `GlobalTheory.CompanionTheory.Ar.chartDivisorCompare` (`ChartDivisorCompare.lean:11-16`) — **PROOF-READ** (assembly)

---

## 2. Sketch vs. Lean Disagreements

1. **`P9.S1.R01` / `P9.S1.R02` / `P9.S1.R05` helper lemmas:** The blueprint notes recorded lemmas (`ArithVarZeroStatement`, `BirationalModelExists.proof`, `charZero_of_horizontal`; the five Levi-form lemmas; `ChartLatFull.proof`, `Conductor.proof`, `SectionLatticeFinite.proof`) inside the definition units. Following rule W9/Split, they are presented as numbered helper lemmas `P9.S1.R01.L1`, `P9.S1.R02.L1`, and `P9.S1.R05.L1` with explicit proofs.
2. **`P9.S1.R04` (`IsSheet`, `ptsIntegral`):** In Lean (`IsSheet`), a local sheet $\gamma$ is defined on all of $\C^e$ and required to be holomorphic and satisfy $\gamma(y')\in X(\C)^{\mathrm{cone}}$, $\Psi(\operatorname{segre}(\gamma(y')))=(1,y')$ on a neighbourhood of $y$, and `sheetDensity` returns $0$ when no sheet exists. `ptsIntegral` picks a good projection by classical choice and returns $0$ if none exists (which never occurs for an arithmetic variety by `P9.S1.R06`).
3. **`P9.S1.R06` (`GoodProjExists`, `FibreFinite`, `PtsGenericCount`):** The blueprint sketch omitted the simple-sheet condition (`PtsSheetSimpleNull`) and cross-projection simple-sheet compatibility (`PtsSheetOnlyNull`); both are included in `P9.S1.R06`~(c) as stated in Lean. Also, the actual provers of `GoodProjExistsStatement` and `FibreFiniteStatement` are `ReciprocityTheory.ChartRestriction.G.Geo.goodProjExists` and `ReciprocityTheory.ChartRestriction.G.Geo.fibreFinite` (not under `GlobalTheory.CompanionTheory.Ar.Pub.Seg`).
4. **`P9.S1.R07` (`ptsAbsIntegrable` vs. `PtsIntegrableStatement`):** The blueprint sketch and note mention `P9.S3.R01` (bundling), whereas `PtsIntegrableStatement` and `PtsAbsIntegrable.Statement` depend only on notions from `P9.S1.R01`–`R04` (`IsArithVar`, `IsGoodProj`, `IsSmoothHerm`, `IsSectionOn`). The passage from absolute integrability (`ptsAbsIntegrable`) to signed integrability (`PtsIntegrableStatement`) goes via `PtsIntegrable.of_found` using `PtsSumMeasurable.proof`.
5. **`P9.S1.R13` (`FunctorialResolutionCharZero`, ROOT-CHECK):** Checked against `Statements.lean`: `FunctorialResolutionCharZero` (`dom=1121` on `functorialResolutionCharZero`) does not assume separatedness of $X$, and in `FunctorialPrincipalizationCharZero`, functoriality for smooth morphisms does not fix a relative dimension $r$, whereas `IsSmoothFunctorialRule` in resolution quantifies over a relative dimension $r$.
6. **`P9.S1.R14` (`ResExistsStatement`):** In `AnLogRes`, $R$ is a compact Hausdorff space with a finite holomorphic atlas $\mathcal A$ of complex dimension $e$ and local holomorphic lifts to the cone (not necessarily a single global lift). The auxiliary factor in `exists_snc_model_iso` is $\mathbb P^{\mathsf r}$ coming from `ResKStatement` applied to the Segre closure.
7. **`P9.S1.R10` (`DivisorGeneralPointBranches.Statement`, `LocalOrder.Statement`):** In Lean, part~(c) (branch decomposition at general points and $\mathsf m_W=\sum_\alpha\operatorname{ord}_\alpha$) is formulated for a **linear form** $\ell_{\mathsf u}\notin J$, not directly for a general polynomial $p$; general polynomials $p\notin J$ are handled in `LelongPolyLimit` via the graph embedding $Y_{N+1}=p$ and `LocalMultComap.proof`. Part~(c) of `P9.S1.R10` was corrected to match Lean faithfully.

---

## 3. Extra Dependencies (`deps`)

- `P9.S1.R01`: no extra deps (`P9.S1.R01.L1` is self-contained).
- `P9.S1.R02`: no extra deps (`P9.S1.R02.L1` is self-contained).
- `P9.S1.R04`: `P9.S1.R01`, `P9.S1.R02` (uses `X(\C)^{\mathrm{cone}}`, `HermLine`, `logNorm`).
- `P9.S1.R07`: uses `P9.S1.R02.L1`~(iv) (Fubini--Study semipositivity to dominate `MA(\bar L)` by `MA(\bar N)`).
- `P9.S1.R14`: `P9.S1.R14`~(ii) uses `P9.S1.R01.L1` (existence of a birational generic point of characteristic $0$).
- `P9.S1.R09`: `P9.S1.R09`~(b) uses `P9.S1.R08`~(b),(c),(d).
- `P9.S1.R10`: `P9.S1.R10`~(b) uses `P9.S1.R09`~(a) (via `LelongWeightLimit.proof` in `lelongPolyLimit`).

---

## 4. STATEMENT PASS (Ready C Units)

- **`P9.S1.R04`:** Unfolded `maDensity` (`mixedDisc`, `cxHessian`), `IsGoodProj` (`segre`), `fibre`, `IsSheet`, `sheetDensity`, `ptsIntegralAt`, `ptsIntegral`, `arInt` (`logNorm`), `geomDeg`, and `degC`. Normalisation verified against `LineTestStatement` ($1$) and `ProjectiveLineHeightIntegral` ($-1/2$).
- **`P9.S1.R13`:** Unfolded `FunctorialResolutionCharZero` (`ResolutionRuleCharZero`, `IsResolutionRuleCharZero`, `IsSmoothFunctorialRule`, `IsFieldExtensionFunctorialRule`, `BlowupSequence`, `IsStrictNormalCrossings`, `nonSmoothLocus`, `reducedPreimage`, `CentersOver`, `IsPullbackSequence`) and `FunctorialPrincipalizationCharZero` (`PrincipalizationRuleCharZero`, `IsPrincipalizationRuleCharZero`, `IsSmoothFunctorialPrincipalizationRule`, `IsFieldExtensionFunctorialPrincipalizationRule`, `IsPrincipalizingSequence`, `HasSimpleNormalCrossings`, `HasSimpleNormalCrossingsWith`, `exceptionalProduct`).
- **`P9.S1.R14`:** Unfolded `ResKStatement` (`IsResInput`, `IsResWithCoords`, `HasSncCoords`, `IsCoords` via Kähler differentials), `ResExistsStatement` (`AnLogRes`, `SameOrbit`, `affCoord`, `IsSNC`), `GlobalTheory.Published.Principalisation`, `PrincipalisationCharZero`, and `ResolutionCharZero`.
- **`P9.S1.R08`:** Unfolded `PtsIndepStatement`, `PtsIntegralProjIndep.Statement`, `ResBridgeStatement` (`mInt`, `potOf`), `SegrePartition.Statement`, `SegreChart.Statement`, `SegreChartIntegral.Statement`, `PtsBilinear.Statement`, and `PtsAddFirst.Statement`. No Lean identifiers remain in any printed statement.

---

## 5. DELEGATED TO THE FORMALIZATION

All `\LeanRef{...}` pointers in `P9_S1_a.tex`:

1. `GroundTheory.Heights₂.Heights.FsLineLevi.proof` — **PROOF-READ** — Routine verification that $\log h_{\mathrm{FS}}$ is smooth and is the sum of block Fubini--Study potentials, so its Levi form is non-negative by additivity of the Levi form over blocks.
2. `GroundTheory.Heights₂.Heights.Model.FiniteIntegralClosure.proof` — **PROOF-READ** — Routine commutative-algebra verification (Noether's theorem) that the integral closure of a finitely generated $\Z$-domain in its fraction field (or a finite extension) is a finitely generated module.
3. `GroundTheory.Heights₂.Heights.HilbertSamuel.SectionBounded.exists_form_of_mem_chartRingZ` — **PROOF-READ** — Routine induction on algebra generators of the chart ring $R_c(y)$ showing every element has the form $F_c(y)\prod_\kappa y_{\kappa,c_\kappa}^{-\mathsf d_{c,\kappa}}$ for a multihomogeneous form $F_c$.
4. `ReciprocityTheory.ChartRestriction.G.Geo.forms_not_algebraicIndependent` — **PROOF-READ** — Routine transcendence-degree counting showing that $r>e+1$ $\Q$-linear forms in the Segre monomials cannot be algebraically independent over $\Q$ when $\dim(\Z[\mathsf x]/\fp)=e+1+\abs K$.
5. `GlobalTheory.CompanionTheory.Ar.Pub.CxAbs.absFibreSum_eq_sum_components_ae` — **PROOF-READ** — Routine measure-zero excision of pairwise intersections of minimal primes $V(Q_\alpha)\cap V(Q_\beta)$ and splitting of the fibre sum over minimal primes.
6. `GroundTheory.Heights₂.Heights.Inter.PointsAbsIntegrable.abs_maDensity_le` — **PROOF-READ** — Routine algebraic mixed-discriminant bound $\abs{\mathrm{MA}(\bar L)}\le 3^e\mathrm{MA}(\bar N)$ for Hermitian positive semidefinite matrices $H_\C(\log h_{T_c})$ and $H_\C(\log h_{L_c\otimes T_c})$.
7. `GlobalTheory.CompanionTheory.Ar.Pub.CxPosMeas.cxPosDens_aemeasurable_of_finite` — **PROOF-READ** — Routine measurable exhaustion of simple-sheet neighbourhoods showing a.e.-measurability of the positive-part fibre sum.
8. `GlobalTheory.CompanionTheory.Ar.Pub.CxChart.PolyLog.slab_bound` — **PROOF-READ** — Routine reduction via the graph ideal `graphIdeal J f` and the $1$-Lipschitz coordinate drop `dropLast` to the Hausdorff slab bound `VarSlabMeasure.full`.
9. `GroundTheory.Heights₂.Heights.PtsSumMeasurable.proof` — **PROOF-READ** — Routine exhaustion by countably many local sheet balls proving a.e.-measurability of the signed fibre sum `sheetDensity`.
10. `GroundTheory.Heights₂.Heights.PtsIntegrable.of_found` — **PROOF-READ** — Routine triangle-inequality step deducing signed integrability (`PtsIntegrableStatement`) from absolute integrability (`PtsAbsIntegrable.Statement`) and measurability (`PtsSumMeasurable.proof`).
11. `GlobalTheory.CompanionTheory.Hypotheses₂.CentreOver.isIntegral_of_seq` — **PROOF-READ** — Routine induction along a smooth blow-up sequence verifying that integrality is preserved when the target is non-empty and smooth.
12. `GlobalTheory.CompanionTheory.Hypotheses₂.Resolution.IsBlowupSeq.isProjOver` — **PROOF-READ** — Routine induction along a blow-up sequence verifying that projectivity over the base is preserved under blow-ups.
13. `GlobalTheory.CompanionTheory.Hypotheses₂.exists_closed_in_prod` — **PROOF-READ** — Routine graph/diagonal argument embedding a scheme projective over $\mathbb P^M_\Bbbk$ as a closed subscheme of $\mathbb P^M_\Bbbk\times_\Bbbk\mathbb P^{\mathsf r}_\Bbbk$.
14. `GroundTheory.Heights₂.Heights.HilbertSamuel.Closed.SegrePartition` — **PROOF-READ** — Routine construction of a smooth $(\C^\times)^K$-invariant partition of unity on $U_{\mathrm{cone}}$ subordinate to dominance cones $\{\abs{\operatorname{segre}(z)_i}\ge\delta\norm{\operatorname{segre}(z)}_2\}$.
15. `GroundTheory.Heights₂.Heights.SegreChart.proof` — **PROOF-READ** — Routine restriction of $\mathsf u$ with a smooth compactly supported bump function $\chi$ on the affine Segre chart $\{w_i=1\}$ (applying `SegreChartIntegral.proof`).
16. `GroundTheory.Heights₂.Heights.Targets.LocalMultComap.proof` — **PROOF-READ** — Routine commutative-algebra verification that the surjective quotient $\C[Y_1,\dots,Y_{N+1}]\twoheadrightarrow\C[Y_1,\dots,Y_N]$ ($Y_{N+1}\mapsto p$) preserves local lengths at minimal primes.
17. `GroundTheory.Heights₂.Heights.Targets.VarIntGraphCompact.closed` — **PROOF-READ** — Routine verification (`VarIntGraphInt` + `ChartMassCompact`) that embedding $V(J)\hookrightarrow\C^{N+1}$ via the graph $\xi\mapsto(\xi,p(\xi))$ and pulling back finite projections along coordinate drop preserves `varInt` for compactly supported integrands smooth near the variety.
18. `GroundTheory.Heights₂.Heights.ChartMassCompare.proof` — **PROOF-READ** — Routine local comass bound (`SheetComass`) and area comparison (`SheetAreaCompare`) dominating the `closedBall` chart mass of any measurable function by Hausdorff measure $\mu_H^{2d}$.

---

## 6. Ledger Entries

- **`res:P9.S1.R14.ledger`** (inside `P9.S1.R14`):
  - `GlobalTheory.CompanionTheory.Ar.Giv.exists_snc_model_iso` / `GlobalTheory.T.multihomogeneous_lift_to_join`: construction of the smooth open chart locus and homogeneous divisor on the Segre closure.
  - `GlobalTheory.T.snc_model_embedded_log_resolution` (`GlobalTheory.CompanionTheory.Ar.Cmp.SncRes.isEmbedded_of_isSncModel`): chart-lifting embedding of an algebraic SNC model into an analytic log-resolution.
  - `GlobalTheory.T.multihomogeneous_nonvanishing_on_join` (`GlobalTheory.CompanionTheory.Ar.Giv.anLogRes_of_embedded_join`): descent off the auxiliary join factor $\mathbb P^{\mathsf r}$ away from $\{\beta\beta'=0\}$ inside `GlobalTheory.CompanionTheory.Ar.Giv.resExists_of_resK`.

---

## REVIEW RESPONSES

All issues raised in `E:/Riemann Hypothesis/paper/tex/reviews/P9_S1_a.review.md` were resolved in place in `E:/Riemann Hypothesis/paper/tex/sections/P9_S1_a.tex` after reading the corresponding Lean declarations and proofs:

1. **`P9.S1.R13` (Blocker — Fixed):** Corrected `IsStrictNormalCrossingsAt` in part~(a) from "generated by a subset of a regular system of parameters" to "generated by a product $\prod_{\nu\in S}\mathsf y_\nu$ of a subset $S$ of a regular system of parameters $(\mathsf y_1,\dots,\mathsf y_{\mathsf p})$", matching `Development/ResolutionOfSingularities/Statements.lean:20-25`.
2. **`P9.S1.R05.L1` (Major + C.1 — Fixed):** Removed the spurious blockwise non-zero hypothesis $\forall\,\kappa\in K,\,\exists\,i\in\iota_\kappa,\,y_{\kappa,i}\ne0$ from the shared lemma preamble (covering the degenerate zero-block case $\Gamma_\tau=\Omega$, $N=1$ in~(i)'s proof, matching `ChartLatFull.Statement`, `StatementsChartLatFull.lean:9-13`) and placed it on~(ii) and~(iii); aligned the universal hypotheses of~(iii) with `Conductor.proof : SecEq.Statement → KH.CondStatement` and `SectionLatticeFinite.proof : KH.CondStatement → SectionLatticeFinite.Statement` (`PConductor.lean:102-160`, `PSectionLatticeFinite.lean:258-334`) so the application to $(\Omega_y,y',\mathsf b)$ in~(iii) is completely justified; clarified $\tilde s\in\Omega_y$, birationality of $y'$, and finite generation of $M_{(1+l_0)\mathsf b}(y')$; replaced bare C.1 reserved `$t_c, t$` in~(i)'s proof with `$\xi_c, \xi$`.
3. **`P9.S1.R06` (Major — Fixed):** Removed the spurious guard `with $\Psi'(w)_0\ne0$` from part~(c) and instead concluded $\Psi'(w)_0\ne0$ for a.e. $y\in\C^e$, matching `PtsSheetOnlyNull.Statement` (`StPtsSheetOnlyNull.lean:12-18`); added the homogeneity-preservation note in~(a)'s proof; added the `exists_proj_ne_zero` coordinate-swap / rank argument (`PPtsSheetOnlyNull.lean:122-147`) and the dimension/finiteness justification on `I_\Psi` in~(c)'s proof; and clarified $\C$-differentiability in~(d)'s proof (`InterOsgood.lean:9-25`).
4. **`P9.S1.R08` (Major — Fixed):** Replaced $\ell^2$-norms in parts~(b), (c), and proofs with Mathlib's sup norm $\norm{\cdot}_\infty:=\max_{i'}\abs{w_{i'}}$ matching `StSegrePartition.lean:16`, `StSegreChart.lean:19`, and `PSegreChart.lean:58-73` (while preserving the $\ell^2$-quotient construction in~(b)'s proof via $\norm{w}_\infty\le\norm{w}_2$, matching `PSegrePartition.lean:21-27`); rewrote~(c) cleanly in ambient $\C^N$ with explicit chart lift $\lambda_i(w)_{\kappa,\nu}:=w_{i[\kappa\mapsto\nu]}$ (`chartLift`, `SegreChartObjects.lean:56-59`) and prime components $J_1,\dots,J_l$ of the vanishing ideal of $\{\operatorname{segre}(z):z\in X(\C)^{\mathrm{cone}},\,\operatorname{segre}(z)_i=1\}$; and noted the weight-bundle representation $g=\log\norm{1}_{(0,e^{-g})}$ (`HermLine.ofWeight`) in~(a) and~(d) so `R07` applies directly.
5. **`P9.S1.R10` (Major — Fixed):** Unified $\tau_0$ in part~(c) (eliminating `t_0`), defined the polydisc $B(0,\rho_\alpha)$ explicitly (`\rho_\alpha>0`), and stated `VanishesToOrder` explicitly as $(\ell_{\mathsf u}\circ\gamma_\alpha)(\tau)=\tau_0^{\operatorname{ord}_\alpha}H_\alpha(\tau)$ with holomorphic nowhere-vanishing $H_\alpha$ (`StatementsCurrent.lean:80-83`). Rewrote the proof of part~(b) in full following `LelongPolyLimit.proof_of_compact` (`PVarIntGraphX.lean:32-103`), `LelongWeightLimit.proof` (`PLelongWeightLimit.lean:20-91`), `LelongWeightDiff.proof` (`PLelongWeightDiff.lean:13-88`), and `abs_half_log_sub_le` (`PLelongWeightDiffLemmas.lean:16-32`): graph embedding via $F(\xi,\zeta)=\mathsf f(\xi)\chi(\zeta)$, `VarIntGraphCompact.closed` and `LocalMultComap.proof`, $C_c^\infty$ cutoff $\mathsf g=\theta\mathsf f$, double application of Stokes (`R09(a)`), discriminant avoidance on a finite projection, uniform bound $\abs{\Delta_\eta}\le\abs{\log\mathsf k}$, and dominated convergence via `ChartMassCompare.proof`.
6. **`P9.S1.R03`, `P9.S1.R04`, `P9.S1.R05` (Minor — Fixed):** Recorded all hidden Lean totality conventions explicitly (`Module.length.toNat` returning `0` when infinite and `geoNum=0` / `multAt=0` off relevant/prime ideals in `R03`; `Real.log 0:=0` and `ptsIntegral=0` if no good projection exists in `R04`; `Nat.card=0` when infinite, `\log 0:=0`, and `\limsup=0` when unbounded in `R05`).
7. **`P9.S1.R01`, `P9.S1.R01.L1`, `P9.S1.R02.L1`, `P9.S1.R07`, `P9.S1.R14`, `P9.S1.R09` (Minor / Polish — Fixed):** Polished `y` in `R01(c)`, added $\pi_l(\fp)\subseteq\fp$ and subfield closure of $\Omega$ in `R01.L1`, noted $\mathsf u$ is $C^2$ near $z$ in `R02.L1(iii)`, corrected the false "area formula" description on `cxPosDens_aemeasurable_of_finite` (`AemeasurableCxPosDensity.lean:243-290`) and added the `TorusInvLevi` compactness/chart-rescaling proof (`PTorusInvLevi.lean:206-321`) plus non-negativity of $G_i\,\mathrm{MA}(\bar N)$ and $s\notin J_\alpha$ (`ChartSectionNotMemComponentsStatement.lean:22-28`) in `R07`, fixed $1\le c\le\mathsf k_l$, standard affine coordinate immersion, "smooth centres mapping into $\operatorname{Supp}(\cO_Y/\mathcal I)$", and bare C.1 `$x, j$` $\to$ `$\tilde y, \alpha$` in `R14`, and noted compact support of $U$ in `R09(b)`.


---

## CLOSURE

Closing edit (job P9_S1_a+1). One Ledger remark before (`res:P9.S1.R14.ledger`), none after. Build `P9_S1_a_close`: 28 pages (was 23), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt; the undefined references all point to labels of other files that are in the label index (`res:A.9.1`, `res:A.9.4`, `res:A.9.5`, `res:P14.S8.R03`, `res:P9.S1.R11`, `res:P9.S1.R16`, `res:P9.S1.R21`, `res:P9.S2.R09`, `res:P9.S3.R02`, `res:P9.S9.R11`).

Per Ledger item of `res:P9.S1.R14.ledger` (in `P9.S1.R14`~(ii)):

1. **Smooth open chart locus and homogeneous divisor on the Segre closure** (`GlobalTheory.CompanionTheory.Ar.Giv.exists_snc_model_iso` / `GlobalTheory.T.multihomogeneous_lift_to_join`). Kind **(4)**. Written as two new lemmas placed before `R14`: `res:P9.S1.R14.L2` (smooth Segre chart controlled by a form $G=X_{c_0}G_1G_2$: generic smoothness, homogenisation of the smoothing element and of the dehomogenised $\beta$, transfer of polynomial identities to cone points) and `res:P9.S1.R14.L3` (resolution of the Segre closure by `R14`~(i) over $U=Y\cap\{G\ne0\}$; the $\mathbb P^{\mathsf r}$-coordinates $y'$ of the generic point; (b) equality of block function fields; (c) algebraic SNC boundary on every chart of the join; (d) local regularity of $y'_i/y'_l$ over $U$ turned into multihomogeneous forms $G_i$).
   Lean read: `exists_snc_model_iso` (PROOF-READ, `MultihomogeneousLiftToJoin.lean:346-400`); `snc_of_res_local` (PROOF-READ, lines 197-263); `exists_local_quot`, `local_of_hom` (PROOF-READ, lines 35-118); `exists_homog_poly`, `exists_homog_family`, `exists_adjoin_hom` (PROOF-READ, lines 120-195); `ker_ratio`, `exists_forms` (PROOF-READ, lines 277-345); `GlobalTheory.CompanionTheory.Ar.SncRes.exists_smooth`, `exists_form`, `snc_of_res` (PROOF-READ, `AdjoinCoordsArithVar.lean:102-189`); `GlobalTheory.CompanionTheory.Ar.SncRes.exists_segre_form` (PROOF-READ, `StandardSmoothChartOfNonzero.lean:182-219`); `GlobalTheory.T.standard_smooth_chart_of_nonzero`, `GlobalTheory.T.exists_standard_smooth_localization`, `SegreForm.vanish_of_value`, `SncRes.val_mem_field`, `SncRes.snc_transfer`, `GlobalTheory.T.snc_chart_of_smooth_coords`, `GlobalTheory.CompanionTheory.Ar.SegreChart.isSncModel_joinPt`, `GlobalTheory.CompanionTheory.Ar.SncRes.SncChart` (STATEMENT-READ). Statement notes: `R14.L2` is the composite of the two Lean roots `SncRes.exists_smooth` (which supplies the smoothing element from the arithmetic-variety hypothesis) and `SncRes.exists_form`, exactly as they are composed in `exists_snc_model_iso` lines 359-360. `R14.L3` gives the ideal explicitly as $J^+=\beta'\Z[\mathsf x^+]$ (the Lean statement only asserts existence of a $J$ with the listed properties; the proof constructs this one); this is said in the lemma. The Lean root takes `R14`~(i) (`ResKStatement`) as a hypothesis; the paper proves `R14`~(i) and cites it.
2. **Chart-lifting embedding of an algebraic SNC model into an analytic log-resolution** (`GlobalTheory.T.snc_model_embedded_log_resolution` / `GlobalTheory.CompanionTheory.Ar.Cmp.SncRes.isEmbedded_of_isSncModel`). Kind **(2)**: the classical fact that the complex points of a smooth projective variety form a compact complex manifold on which an SNC boundary is cut out by coordinate hyperplanes (Shafarevich, *Basic Algebraic Geometry* 2, Ch. VII; Griffiths--Harris, Ch. 0 §2; factoriality of regular local rings). Written as new lemma `res:P9.S1.R14.L1`, which also defines "algebraic SNC boundary" (Lean `IsSncModel`) and "embedded" (Lean `IsEmbedded`) in ordinary mathematics; its proof says that the formalization proves the fact from scratch and records the construction (compact quotient $R$ via $z\mapsto z_{\kappa,i}\bar z_{\kappa,j}/\norm{z_\kappa}^2$, affine charts, regular local rings of dimension $e$, regular systems of parameters cutting the boundary, Jacobian criterion and implicit function theorem, unit-times-monomial factorisation). Appendix A request 1 of the closure report.
   Lean read: `isEmbedded_of_isSncModel` (PROOF-READ, `SncModelEmbeddedLogResolution.lean:162-220`); `IsSncModel`, `IsEmbedded` (PROOF-READ, `IsSncModel.lean:15-42`); `AnLogRes` (PROOF-READ, `InterRes.lean:18-57`); `ReciprocityTheory.AnForm.R.AlgRes`, `SncData` (PROOF-READ, `IsOpenAlt.lean:23-110`); `SncRes.Pts`, `src`, `coord`, `ideal`, `lift`, `bd`, `rc`, `compIdeal`, `comp`, `ordAlong` (PROOF-READ, `FiniteMinimalPrimes.lean:15-73`); `GlobalTheory.T.snc_resolution_{compact_embedded, transition_polynomial, cover_and_cone, local_chart_polynomial, regular_local_ring, boundary_normal_crossing}` (STATEMENT-READ); `exists_isEmbedded_of_algRes` (STATEMENT-READ).
3. **Descent off the auxiliary join factor away from $\{\beta\beta'=0\}$** (`GlobalTheory.T.multihomogeneous_nonvanishing_on_join` / `GlobalTheory.CompanionTheory.Ar.Giv.anLogRes_of_embedded_join`). Kind **(4)**. Written as new lemma `res:P9.S1.R14.L4` (cross relations $z_{\ast,i}G_j=z_{\ast,j}G_i$ on the join cone; surjectivity, injectivity, immersion, normal crossings and nullity transferred from the embedded resolution of the join).
   Lean read: `anLogRes_of_embedded_join` (PROOF-READ, `MultihomogeneousNonvanishingOnJoin.lean:353-422`); `ResProj.cross_eval`, `ResProj.immersion_inl` (STATEMENT-READ).

Assembly: the proof of `R14`~(ii) was rewritten to cite `R01.L1`, `R14.L3`, `R14.L1`, `R14.L4` in this order, following `GlobalTheory.CompanionTheory.Ar.Giv.resExists_of_resK` (PROOF-READ, `ResolutionExistsOfResolutionStatement.lean:84-136`) and `GlobalTheory.CompanionTheory.Ar.Cmp.isArithVar_of_isAlgebraic_image` (STATEMENT-READ). The remark `res:P9.S1.R14.ledger` and its citation were removed. No printed statement of an existing result was changed.

Section C (flagged proofs): no statement audit file exists for Part IX §1; the referee's blocker on `R13` and the majors were repaired by the drafting writer (REVIEW RESPONSES above); nothing unrepaired was found. Section D (editors' items): the evidence file contains no line addressed to the editors. Section E (status sentences): none found in the printed text.

## DELEGATED TO THE FORMALIZATION (closure additions)

19. `GlobalTheory.CompanionTheory.Ar.Cmp.SncRes.isEmbedded_of_isSncModel` — PROOF-READ (assembly) — the classical manifold structure of `R14.L1`, proved from scratch in the formalization (pointer for a kind (2) result).
20. `GlobalTheory.T.snc_resolution_regular_local_ring` — STATEMENT-READ — base change of smoothness to regularity of the local rings at complex points; internal step of the classical `R14.L1`.
21. `GlobalTheory.T.snc_resolution_boundary_normal_crossing` — STATEMENT-READ — local SNC data and unit-times-monomial factorisation at complex points; internal step of the classical `R14.L1` (method on the page).
22. `GlobalTheory.T.exists_standard_smooth_localization` — STATEMENT-READ — generic smoothness of a finitely generated domain over $\Q$ (classical).
23. `GlobalTheory.CompanionTheory.Ar.SncRes.SegreForm.vanish_of_value` — STATEMENT-READ — transfer of a polynomial identity among Segre ratios to cone points by homogenisation (method on the page).
24. `GlobalTheory.CompanionTheory.Ar.SncRes.val_mem_field` — STATEMENT-READ — a regular function on a birational model lies in the function field.
25. `GlobalTheory.T.snc_chart_of_smooth_coords` — STATEMENT-READ — restriction of smooth coordinates and of the SNC boundary to an affine open set.
26. `GlobalTheory.CompanionTheory.Ar.SegreChart.isSncModel_joinPt` — STATEMENT-READ — the multiprojective chart algebras of the join coincide with the Segre-product chart algebras.
27. `GlobalTheory.CompanionTheory.Ar.Giv.exists_local_quot` — PROOF-READ — coordinates of an inverse isomorphism are regular near a point of the isomorphism locus.
28. `GlobalTheory.CompanionTheory.Ar.Giv.exists_forms` — PROOF-READ — homogenisation of the local expressions into multihomogeneous forms.
29. `GlobalTheory.CompanionTheory.Ar.Giv.ResProj.cross_eval` — STATEMENT-READ — a multihomogeneous element of the ideal vanishes on the cone.
30. `GlobalTheory.CompanionTheory.Ar.Giv.ResProj.immersion_inl` — STATEMENT-READ — chain rule for affine coordinates that are holomorphic functions of one another.
31. `GlobalTheory.CompanionTheory.Ar.Giv.anLogRes_of_embedded_join` — PROOF-READ — assembly of `R14.L4`.
32. `GlobalTheory.CompanionTheory.Ar.Cmp.isArithVar_of_isAlgebraic_image` — STATEMENT-READ — transcendence-degree count of the dimension of an arithmetic variety.
33. `GlobalTheory.CompanionTheory.Ar.Giv.resExists_of_resK` — PROOF-READ — assembly of `R14`~(ii).

## EDITORIAL, 2 DEC 2026

Editorial pass ED9_a (Appendix A citations; no requests were addressed to this file).

- `res:A.9.15` (complex points of smooth varieties, SNC charts, density, generic smoothness) cited:
  - part (a) three times in the proof of `res:P9.S1.R14.L1`: in the first sentence (the Shafarevich and Griffiths--Harris references, now carried by the entry, dropped); at "the Jacobian criterion and the holomorphic implicit function theorem"; at "regular, hence factorial (Auslander--Buchsbaum)". Hypotheses checked: each chart $Z_c$ is affine of finite type over $\C$, its local rings at closed points are regular of dimension $e$, and the zero set of $J$ is near each point a union of coordinate hyperplanes of a regular system of parameters; these are the hypotheses of (a).
  - part (c) in the proof of `res:P9.S1.R14.L2` at "by generic smoothness": $A$ is a finitely generated $\Q$-domain with fraction field of transcendence degree $e$, as (c) requires.
  - part (b) (Euclidean density) is not used in this file (its use is in `res:P9.S9.R10a.L10`).
- No printed statement changed. No Lean declaration read beyond the \Lean lines already present (citation-only edits).
- Build: `P9_S1_a_ed2`, 0 undefined control sequences, 0 multiply defined labels.
