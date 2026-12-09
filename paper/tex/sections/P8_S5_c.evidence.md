# Evidence for P8_S5_c (unit P8.S5.R06, with lemmas P8.S5.R06.L1 to L11)

Chunk: section 5 of Part VIII ("Rows and Theorem S"), unit P8.S5.R06 "Mass data: volumes, normalising constants, the formula for scalar pairs". Tag [Origin F | Mode prove | Evidence INF | Ready C | Split REQUIRED].

## Root check and split

- First Lean root `GlobalTheory.CarrierGap.theoremS_leaves_of_carrierG` (OffK0Closed.lean:633-657): PROOF-READ in full. Statement: `CarrierP -> RowNGP -> RowsFinDim -> UniqGap -> SWXS -> TheoremSClosedHypotheses`. The conclusion is the conjunction of 19 leaves (`TheoremSClosedHypotheses`, PROOF-READ definition). It is the statement of the unit, printed as Proposition P8.S5.R06 with hypotheses (H1)-(H5) and items (1)-(19).
- Of the 19 leaves, items 1, 2, 3, 5, 7, 8, 9, 10, 12 are proved by other units (P8.S3.R14, P8.S5.R03, P8.S2.R05, P8.S2.R04, P6.S6.R43f, P6.S6.R43e) and items 4, 6 are hypotheses. The leaves proper to this unit are 11 (FinXC), 13 (ChoicesC), 14 (FormulaC), 15 (RowsSumC), 16 (RowFormAllP), 17 (MassDataHypAll), 18 (LinkAll), 19 (SplitAll). Split into lemmas:
  - L1 `res:P8.S5.R06.L1` definition: abstract mass datum `S3.MassData`, the 13 relations `MassDataHyp`, `EnergyLink`.
  - L2 lemma: stabiliser volumes from Siegel-Weil (`VolStabAt`, `volStabFromSW_of`).
  - L3 construction: the concrete datum `massDataY = bCF`.
  - L4 lemma: MassDataHypAll (13 relations for the concrete datum).
  - L5 lemma: LinkAll (Gamma_1 tie, scalar-pair formula, typing, d, D*).
  - L6 lemma: SplitAll.
  - L7 lemma: ChoicesC.
  - L8 lemma: FormulaC.
  - L9 lemma: VolumeOddGeneric (`volume_determined`).
  - L10 lemma: RowsSumC and RowFormAllP.
  - L11 lemma: FinXC.
- Tracing queue: `Formalism.L2.SG.Pf.FrameGlobalPatching.FStar.fStarC_of_leaves'` is dominated by `Formalism.L2.SG.Closed.CutLeavesDeep_outright` (rhx up), which is a Lean root of P8.S5.R03; it belongs to that unit, not here. `Formalism.L2.SG.Closed.volume_determined` is L9 (Ledger).

## Disagreements between sketch and Lean

1. The sketch says "the sum over scalar corank-one generic pairs equals Gamma_1 * Sig where Sig is expressed through a mass datum". In Lean `Sig := SigOf T` is DEFINED as that sum (`Formalism.L2.SG.MassDataConc.SigOf`, `pairSum_eq` is `rfl` after `subst`). The content of the "formula" is the tie Gamma_1(terms) = Gamma_1(datum) (`Gam1TieC_holds`) plus relations M2, M3 which tie Sig to the masses. Printed accordingly (L5 (ii) and the remark after the proposition).
2. The sketch lists `EnergyLink` among the conditions supplied. `EnergyLink` is not one of the 19 leaves; its clauses e1 = max(sd,1), delta = C(r+1)(C/Th)^f hold by definition (`energy_defs`, rfl), and IntN = jn (`EnergyLinkC`) is supplied with the carrier (`Formalism.L2.SG.Pf.Carrier.EnergyPf.intN_massDataY`, file CarrierEnergyTie). Recorded in the remark after the proposition.
3. Four of the 13 relations (InForm, InMass, InJacMod, InOrdinary) hold by construction: the datum defines KV := Sig/rho0, n0c := AA/rho0, IntN by the InJacMod formula, Mo := lambda0 muKo^2/(muSo muSo') (`bC`, `normalizedFourierDecayDatum`, PROOF-READ). Said explicitly in the text.
4. Lean roots 2-4 of the unit (`GlobalTheory.T.unfolding_genus_weights_sum_to_mass`, `GlobalTheory.T.rowWeights_localOrbits_sum_eq_genusMass`, `GlobalTheory.FamilyNormRational.familyGroupSumFactorsRowWeightAmplitude`) are NOT on the path of the first root (rhq path: NO PATH; they are consumed by `GlobalTheory.Unfold.GenusRows.rows_mass_genus`, `GlobalTheory.FinitePlaceMassFactors.tied_mass_law` -> `weightsFam_of`, `GlobalTheory.Core.One.rowGen1P_of_siegelWeil_of_points` -> diagonal row / `miStarRow_alt_alt`, all under `UpperTheory.Lit.nonempty_hyps_definite_side_of_closed_bound`). They are not established in this text (Ledger L6). Recommendation to the editors: move them to the unit of the diagonal row (P8.S6.R06) or of the multiplicity rows (P6.S6.R44), whichever consumes them.
5. Deps listed but not used: P1.S2.R01, P5.S2.R11, A.8.5 (no use found in the traced proof). Results used that are not in deps: P8.S4.R07 (carrier, as hypothesis), P8.S5.R11 (as a hypothesis stated in words, no cref, since it is later in file order), P6.S6.R43f is in deps; Appendix A.5.4 (Weil's Siegel formula) is cited in L2 and is not in deps (it is the content of the hypothesis SWXS). Gross, Algebraic modular forms, Prop. 1.4 cited for the mass formula in L4 (M9).

## STATEMENT PASS (Ready C)

Unfolded, with the meaning used in the text:
- `TheoremSClosedHypotheses` (PROOF-READ def): 19-fold conjunction; mapped item by item in the proposition.
- `S3.MassData` (PROOF-READ structure, 55 real fields + 14 functions) and `MassData.Pos, InForm, InMass, InJacMod, InNu, InInfinity, InVolumes, InLevelS, InMasses, InColumns, InOrdinary, InTyped, InIndices`, derived quantities `ga, Gam1, tt, muK, muKnat, muKpp, muS, muS', muSpp, muSpp', MM, unitLevelVolume, c0, c0', Dstar, AA` (PROOF-READ): printed verbatim as (M1)-(M13) in L1.
- `PB.MassDataHyp`, `PB.Link`, `PB.SplitInputs`, `PB.EnergyLink`, `PB.Terms` and its sets `genSet, sc, pairSum` (PROOF-READ defs).
- `massDataY = bCF = bCL ∘ bC ∘ normalizedFourierDecayDatum = bOf(...,locOf, anOf ...)`, `massDataOf`, `massDataPre` (PROOF-READ): field table of L3. `TypP`, `typSet`, `IsTyped` (typed places = places dividing g0 or g1), `gOf`, `glkC = |GL_k(Z/g)|`, `ukC = |U_k(Z/g)|` (upper unitriangular, `upUniG`), `nnC = #{IsN}`, `ggC = |GL_Idx(Z/g)|` with `Idx r k = Fin r ⊕ Mid k ⊕ Fin r`, `IsN` (block upper unitriangular, middle block identity) (PROOF-READ defs). `Kv`, `Kgv`, `Knatv`, `compSet`, `massCl`, `massH` (PROOF-READ defs). `covolBy` (0 if no fundamental domain) (PROOF-READ). `frameOf`, `levelUnitary`, `K2u` (PROOF-READ). `Frame.IsStd`, `F0`, `tupH`, `Ssub = uniFlag (F0 P)`, `Hsub = stabT (tupH P)` (PROOF-READ). `MeasG`, `MeasW` fields (PROOF-READ). `locOf` and its local volumes `MX, localVolumeUnit, ZZX, PPX, alX, aP` (STATEMENT-READ: the sets `OmTyp`, `OmOrd`, `ZZTyp`, `PPTyp`, `deepCongruenceVolume` were not unfolded; in the text they are described as "the local volumes fixed in the formalization", with the Lean line naming `locOf`).
- `RealObj`: `Disint`, `DisintegrationConstant`, `nuM` (density measure), `intOOe`, `intCe`, `IntOO`, `IntC`, `degX`, `InInfinityX`, `InNuX` (PROOF-READ defs). `kapN` (PROOF-READ).
- `ConcTie` (PROOF-READ def): printed as "concretely tied" in L4. `Cnt.Stand` (PROOF-READ def): printed as "standing hypotheses" in L3.
- `FormulaC`, `CntLocal.Formula`, `cExpl`, `GZ`, `sqrtAbsNormOfScaledGram`, `Ga`, `densP`, `cntE`, `EZ`, `nu` (PROOF-READ defs; `IsTerm`, `AdmWit`, `IsGeneric`, `FrameOK`, `ZhatL`, `wRow`, `massRows`, `cMass`, `lValEtaF` not unfolded: described in words in L8).
- `ChoicesC`, `NuQPin`, `PtRepExists`, `LocSp` (PROOF-READ defs; `IsPtRep`, `IsDFrameX`, `StInf`, `IsQuotMeasS` not unfolded).
- `RowsSumC`, `DataInst.RowsSum`, `rowVec` (PROOF-READ defs); `RowFormAllP`, `MassDataForm.RowFormC` (PROOF-READ defs; `rowNorm` not unfolded). `VIndepAtAllP` (PROOF-READ def; `RowForm.VIndepAtC` not unfolded).
- `VolPin.VolumeOddGeneric` (PROOF-READ def; `IsPinnedR`, `Vanish.Rset`, `ROinf`, `NormRep`, `volIdx` not unfolded: L9 states it with "the explicit index volume of the formalization").
- `FinXC`, `FinX` (PROOF-READ structure, 10 fields): printed in L11.
- `SWXS` = `SWa1 ∧ StabilizerFirstChernCompatibility` (PROOF-READ): printed as (SW1), (SW2) in L2. `VolStabAt`, `IsOmT`, `IsCompatT` (PROOF-READ defs).
- `RowNGP`, `RowsFinDim`, `UniqGap` (PROOF-READ defs): printed in words as (H2), (H3), (H4).

## Per lemma: declarations read

L1: `Formalism.FourierDecayAlt.S3.MassData` and its namespace (lines 436-647) PROOF-READ; `PB.MassDataHyp`, `PB.EnergyLink` PROOF-READ.

L2: `PI.VolStabS.volStabFromSW_of` PROOF-READ (structure of the conclusion followed exactly: mean = (mu F)^-1 int_F theta; unfold; positivity; cancel). `PI.VolStabS.Assembly.volStabFromSW_holds` and the assembly file PROOF-READ (composition). `SWeqOm`, `Unfold`, `PosTest`, `ExOmT`, `ExStab`, `ExFDStab` STATEMENT-READ (defs read). `unfold_holds` STATEMENT-READ (calls `witt_holds`, `finTheta_holds`, `invInv_holds`, `measOrb_holds`, `measGrp_holds`: Witt's theorem is INFERRED to be the content of `witt_holds` from the def `Witt`, which was read). `posTest_holds = posTest_of testNear_holds` STATEMENT-READ; the description of the test function in Step 3 is INFERRED. `sWeqOm_closed = sWeqOm_of densFibInf_holds densFibV_holds` STATEMENT-READ.

L3: definitions listed in the statement pass. The descriptions "Levi decomposition S = N ⋊ H" and "v^w_N archimedean measure of the fundamental set" are INFERRED from `muS = (muN × muH).map mul` (RealObj, read) and the names; "x_u K'' x_u^-1" from `K2u` (read).

L4: `massDataInputsAll_of` PROOF-READ; `massDataInputs_Y` PROOF-READ (InNu and InInfinity derivations followed: `lintegral_withDensity`-type step and `toReal_le_of_le_ofReal`); `inVolumes_of_compat` PROOF-READ; `PI.VolStabS.MassDataS.inVolumesAt_of_SWS` PROOF-READ; `MassDataVolumesW.inVolumesAt_of_w` PROOF-READ (three applications of `covol_eq_covolBy_w`, PROOF-READ, with a = 2rho+2 and a = 2rho+1; `stepSizeW` PROOF-READ: n >= 4rho+5). `massDataPosAll_of` PROOF-READ at top level (inputs: local Haar positivity, covolume positivity from SW, quotient volumes, dim positivity, ProdConv, Coo > 0, kapN > 0, sd >= 0). `massDataVolAll_of` PROOF-READ. `MassDataLevelSSteps.inLevelSAt_holds` PROOF-READ at top level (`inLevelSAt_of_parts` with levelSAll, kSpCompact, kSpOpen, cmInst, frameStd, latAdapted, prodNH, globFromParts, haarIdxLoc, haarIdxGlob, locLevi, globProd: STATEMENT-READ by name only). `inMassesAt_holds` / `massDataMasses_of'` PROOF-READ at top level (HinfCompact, KCompactOpen, ClassFinite, StrongApproxN, fundamental domain of compact open: names). `inColumnsAt_holds` / `massDataColumns_of'` PROOF-READ at top level (neatKu, ClassFin, classCountStep with stabilizers_trivial_of_neat, unfoldGen, idxCount). `Cols` (def of the column space) PROOF-READ. `inIndicesAt_holds = local_indices_at_instance` STATEMENT-READ. `typedAll_holds = typedAll_of_idx sTypIdx_holds`, `typedAll_of_idx` PROOF-READ (calls `SDL.sdLocX_holds`, `unramAt_of_cm`); `sTypIdx_holds` PROOF-READ (haarIdxLoc, locLevi, idxHp_eq, locRedH_of_rest). `LocTieX`, `TypFacts`, `TypLocAt`, `LocCompatX`, `tCongX`, `T_sub_one_dvd` PROOF-READ. The claim "K''_{u,v} contains K_v ∩ N(F_v)" in M8 is INFERRED (from `UnipotentInLevelSubgroup` imports and the factorisation used); "Lambda adapted to the frame" INFERRED from `latAdapted_holds`, `frameStd_holds`. The block description of the level subgroup at typed places in M13 was weakened in the text to what the identities say (index computations), since `local_indices_at_instance` was not read.

L5: `linkAll_holds`, `linkAll_of`, `exists_typ` PROOF-READ; `Gam1TieC_holds` STATEMENT-READ; `MassDataDstarX_holds` PROOF-READ (one line: `MassDataDstarX` with `finiteLevelVolume_of_measure`, `covolTie_of`); `kpp_volume_at_instance` PROOF-READ at top level (`massDataKppVol_of` with global_index_every_setting, locIdxAll, locPosAll, idxProdAll_of single_component_surjective); `DstC` PROOF-READ; `pairSum_eq` PROOF-READ.

L6: `splitAll_holds` PROOF-READ; `massDataY_tt` PROOF-READ; `idZero_tO` PROOF-READ (uses `idCellOffC_holds_of_vol`, P8.S2.R05).

L7: `choicesC_holds`, `choicesC_of`, `nuQPinExists_holds`, `locSpExists_holds` PROOF-READ; `nondegenerate_gram_tuple` PROOF-READ (first lines; n >= 2rho+2); `real_point_representative_exists` STATEMENT-READ; `rowLabelExists_holds` PROOF-READ (ScalarEquivG, ScalarRepFree).

L8: `formulaCT_holds`, `formulaCT_of` PROOF-READ (top level); `cExpl_pos'` PROOF-READ; `counting_iso_inverse`, `densAllAt_of`, `formulaExplicitAt_of`, `rational_pair_holds`, `frameBasisL_holds` STATEMENT-READ (names/signatures only). The attribution of (ii) to Siegel's mass formula (P5.S3.R08) and the local identity (P5.S3.R05) is INFERRED from the deps of the unit and the shape of the formula; it is stated as the structure of the proof and the step itself is in the Ledger.

L9: `volume_determined` PROOF-READ (one line: `volume_generic_odd_of_rep dictC_holds covolOne3C_holds`); the components not read. Ledger.

L10: `rowsSum_of_formula_volume` PROOF-READ (top level); `rowFormAllP_of` PROOF-READ (top level); `rowsSum_of_val`, `amplitude_lower_bound_real`, `rowFormC_of_leaves3`, `phaseTieC_holds`, `normRepExists_of` STATEMENT-READ; `vIndepAtAllP_ofG` read lines 494-518 of 126 (not reconstructed). Ledger.

L11: `finXC_of`, `finX_holds` PROOF-READ (composition); `finX_of_neat` and its inputs (`fibFin_holds`, `pairIndep_of`, `greal_holds`, `VolPosC_holds`, `finiteDimensional_HHX_of_hypotheses`) STATEMENT-READ by name. Ledger for the items below the composition.

Proposition: assembly `theoremS_leaves_of_carrierG` PROOF-READ; the mapping of each component to the units cited was checked against the units' lean_roots (`localModelAt_holds` P8.S3.R14; `densInputT_holds`, `rowsInputP_of_normProd`, `NormProd_holds`, `rowsDatumP_of_deep`, `CutLeavesDeep_outright` P8.S5.R03; `KppOffC_holds` P8.S2.R05; `kExpTiedS_holds` composes P8.S2.R04 roots; `FoldOKC_outright` P6.S6.R43f; `OOIntAllC_outright`, `AbsConvC_outright` P8.S2.R04; `wuDecayOfGap_of_uniqGap` P6.S6.R43e; `normalizing_constants_all`, `CovolRef_outright`, `realObj_inInfinityX_jsz` P8.S5.R24).

## DELEGATED TO THE FORMALIZATION (pointers of kind (c))

1. `PI.VolStabS.Assembly.sWeqOm_closed` — STATEMENT-READ (+ one-line proof) — identification of continuous densities of Gram push-forwards with fibre integrals (disintegration along a submersion).
2. `PI.VolStabS.unfold_holds` — STATEMENT-READ — measure-theoretic unfolding of the theta sum over one orbit (Tonelli); the idea is written in the text.
3. `PI.VolStabS.posTest_holds` — STATEMENT-READ — existence of a non-negative test function with non-zero orbit integral.
4. `PI.VolStabS.Assembly.exOmT_holds` — STATEMENT-READ — existence of the Siegel-Weil orbit measure and of the auxiliary objects.
5. `Formalism.L2.SG.PoincareAmplitudeLowerBounds.massDataPosAll_of` — PROOF-READ (top) — positivity of volumes, dimensions, constants.
6. `Formalism.L2.SG.MassDataConc.inForm_bC` — PROOF-READ — cancellation, KV := Sig/rho0.
7. `Formalism.L2.SG.MassDataConc.inMass_bC` — PROOF-READ — cancellation, n0c := AA/rho0.
8. `Formalism.L2.SG.MassDataConc.inJacMod_bCF` — PROOF-READ — rfl.
9. `Formalism.L2.SG.MassDataConc.inOrdinary_bC` — PROOF-READ — cancellation, definition of Mo.
10. `Formalism.L2.SG.SpectralTiesReal.massDataInputs_Y` — PROOF-READ — InNu: integral against a measure with density.
11. `MassDataLevelSSteps.inLevelSAt_holds` — PROOF-READ (top) — Haar measure of a semidirect product and factorisation of the compact open subgroups.
12. `Formalism.L2.SG.Pf.MassDataX.inMassesAt_holds` — PROOF-READ (top) — classical mass formula (Gross) and strong approximation for unipotent groups, verified in the setting.
13. `Formalism.L2.SG.Pf.MassDataX.inColumnsAt_holds` — PROOF-READ (top) — dimension = dim pi times class number at neat level, and index of compact open subgroups.
14. `Formalism.L2.SG.Pf.MassDataX.inIndicesAt_holds` — STATEMENT-READ — counts of matrices over F_g of fixed block shapes.
15. `Formalism.L2.SG.Pf.MassDataX.sTypIdx_holds` — PROOF-READ — local index of the frame stabilisers at typed places (same computation).
16. `Formalism.L2.SG.IntegralApproximation.Gam1TieC_holds` — STATEMENT-READ — matching two index sets and residue cardinalities.
17. `Formalism.L2.SG.PoincareAmplitudeLowerBounds.exists_typ` — PROOF-READ — cardinality bijection of typed places.
18. `kpp_volume_at_instance` — PROOF-READ (top) — global index of K'' in K_f is the product of local indices.
19. `Formalism.L2.SG.IntegralApproximation.MassDataDstarX_holds` — PROOF-READ — D*(B) equals the target dimension of the setting (definition and covolume tie).
20. `Formalism.L2.SG.PoincareAmplitudeLowerBounds.massDataY_tt` — PROOF-READ — two products of 2f factors agree.
21. `Formalism.L2.SG.RealObj.InfCut.real_point_representative_exists` — STATEMENT-READ — existence of real representatives and diagonal frames.
22. `Formalism.L2.SG.PoincareAmplitudeLowerBounds.nuQPinExists_holds` — PROOF-READ — existence/normalisation of Haar measures on stabilisers.
23. `Formalism.L2.SG.NGLeaves.nondegenerate_gram_tuple` — PROOF-READ (partly) — a non-degenerate tuple exists in dimension >= 2rho+2.
24. `Formalism.L2.SG.PoincareAmplitudeLowerBounds.locSpExists_holds` — PROOF-READ — completions of V with base change.
25. `Formalism.L2.SG.DataCut.rowLabelExists_holds` — PROOF-READ — numbering the classes of an equivalence relation.
26. `Formalism.L2.SG.Pf.Cnt.cExpl_pos'` — PROOF-READ — positivity of a product of positive constants.

(Two further `\LeanRef` occurrences, `Formalism.L2.SG.Pf.MassDataX.SDL.sdLocX_holds` and `Formalism.L2.SG.Pf.finX_of_neat`, are Ledger entry points, not delegations.)

## Ledger entries (real arguments not explained in the text)

- L1: local orbit-volume identity at typed places, first part of (M12). Entry: `Formalism.L2.SG.Pf.MassDataX.SDL.sdLocX_holds` (via `Formalism.L2.SG.Pf.MassDataX.typedAll_of`).
- L2: Formula C below its top level. Entries: `Formalism.L2.SG.Pf.Cnt.counting_iso_inverse`, `Formalism.L2.SG.Pf.Cnt.AtD.densAllAt_of`, `Formalism.L2.SG.Pf.formulaExplicitAt_of`, `Formalism.L2.SG.Pf.Cnt.DualityBasisChange.frameBasisL_holds`.
- L3: pinned volumes of generic terms. Entry: `Formalism.L2.SG.Closed.volume_determined`.
- L4: rows sum and row form below top level, real amplitude lower bound, independence VIndep. Entries: `Formalism.L2.SG.RowsAbsX.rowsSum_of_val`, `Formalism.L2.SG.Pf.amplitude_lower_bound_real`, `Formalism.L2.SG.Pf.rowFormC_of_leaves3`, `GlobalTheory.CarrierGap.vIndepAtAllP_ofG`.
- L5: finiteness items of FinX below the composition. Entry: `Formalism.L2.SG.Pf.finX_of_neat`.
- L6: the three extra blueprint roots not used by this proof. Entries: `GlobalTheory.T.rowWeights_localOrbits_sum_eq_genusMass`, `GlobalTheory.T.unfolding_genus_weights_sum_to_mass`, `GlobalTheory.FamilyNormRational.familyGroupSumFactorsRowWeightAmplitude`.

## Different route

None: L2 follows `volStabFromSW_of` step by step; L4 follows `massDataInputs_Y`; the proposition follows `theoremS_leaves_of_carrierG`.

## Build

`python build_section.py P8_S5_c.tex --name P8_S5_c`: OK, pages = 16, undefined control sequences 0, multiply defined labels 0, undefined references 56 (other chunks and Appendix A, expected), overfull boxes 70 (long monospace Lean names in the Lean lines and Ledger; cosmetic).

## REVIEW RESPONSES (referee of P8_S5_c, repairs made in place; see reviews/P8_S5_c.review.md)

1. L2 existence clauses (major): fixed. L2 now states (a) existence (standard character, Haar measure, Siegel-Weil measure, compatible stabiliser measure, both fundamental domains) and (b) the equality, as `VolStabAt` (AllSome chain, PROOF-READ). (SW1), (SW2) restated with their non-emptiness clauses and a ranging over all a with 2a<n (`exChar_holds` uses a=0, PROOF-READ). Existence of μ' moved to Ledger (L1); existence of F' delegated to `PI.VolStabS.exFDStab_holds`; M7 now says that the fundamental domains exist by L2(a) and cites `covol_eq_covolBy_w`.
2. L2 Step 3 (major): fixed; replaced by the argument of `PI.VolStabS.posTest_of` (PROOF-READ) with the test function of `testNear_holds` (PROOF-READ).
3. Tied / concretely tied (major): fixed. L3 defines a tied Hida setting as an archimedean tie datum of P8.S4.R07.L3(a) and lists its compatibilities (`STies` fields, PROOF-READ: autTie, measTie, ψ_char, ψ_std, measCompat, locCompat, hI). L4 lists all components of `ConcTie` (PROOF-READ), including the level conditions of P6.S6.R43a and `TFrameAt` (1 ≤ T_w κ_S^{2ρ}, κ_S = π/(v g0g1), from `S.Tr`, `S.Bridge.kaS`, `Host.ka`, `S.gg`, PROOF-READ).
4. Free auxiliary number s (major): fixed. L3 defines s(V_•,ϖ)=sd/∏α_{D,p} via (N7) before P8.S5.R03 and records that v_R, Q do not enter the datum (`MassDataConc.bC` overwrites KV, PROOF-READ). L4, L5, L6, L10(ii), items (17)-(19) now form the datum with s = s(V_•,ϖ) and quantify over V_•, ϖ as `MassDataHypAll`, `LinkAll`, `SplitAll`, `RowFormAllP` do.
5. L6 citations (major): fixed. (i) = P8.S2.R04(iv) (includes Γ1>0); (ii) norm expansion: cited to P8.S2.R06 Ledger and new Ledger item (L2) (`RowsConc.normExpSatTied_holds`); (iii) = P8.S2.R06 (v), (ii); (iv) = P8.S2.R06 (vii); ψ_v≠1 attributed to the typed reduction (`T.Y.psi_ne` in `splitAll_holds`, PROOF-READ).
6. L7(i) hidden argument (major): fixed; the construction is described (from `locMain`, `realize` statement and first 30 lines read) and filed as Ledger (L3).
7. L7(vi) hidden argument (major): fixed; equivalence and representative-independence of scalar-relatedness filed as Ledger (L4) (`scalar_equiv_general`, `scalar_rep_free`); the numbering delegated to `DataCut.rowLabelExists_of` (PROOF-READ).
8. L8 densities (major): fixed; dens_p(Z) = D_p(Z) of (N7), with Gr_p(Z) described as in `CntLocal.densP`, `GaPlus`, `GaLoc`, `phi`, `frFac`, `uP` (PROOF-READ defs).
9. L9 hypothesis and right side (major): fixed; K is a fundamental set for RO(t) on R(t) (`TermOp.ROinf`, `ROset`, `Vanish.Rset`, PROOF-READ defs) and vol_idx is the generalised index of `PairVal.volIdx` (PROOF-READ def; the subgroups stabAut, stabInt described in words, not unfolded).
10. L10 statement (major): fixed; row vectors c^{(c)}_ϱ of (N6) (matches `DataInst.rowVec`, PROOF-READ), rn(ϱ) defined (`MassDataForm.rowNorm`, PROOF-READ, with nc·∏alpD = c), Hyp_0 cited to P8.S4.R07.L3(d), basic ties of P (P3.S4.R08a (A1), `Formalism.BasicNotions.Ties` STATEMENT-READ) added to (ii), quantifier order of the thresholds made explicit, gap hypothesis/C≥0/Θ>0 removed, (UG) and SW stated as needed for (ii) only (`rowFormAllP_of` uses `normalizing_constants_all ... bSW`; `rowsSum_of_formula_volume` uses neither). The account of the proof of (ii) rewritten (K_V(B)=Σ/ρ0, so the identity is c0c0'Σ = A Σ rn).
11. Three uncovered roots (major): NOT REPAIRED beyond reclassification. Ledger item removed; new remark "Roots of the blueprint not covered by this unit" (rhx up: dominated by `UpperTheory.Lit.nonempty_hyps_definite_side_of_closed_bound`; users `rows_mass_genus`, `tied_mass_law`, `unfold_tied`, `rowGen1P_of_siegelWeil_of_points`). Statements need a separate statement pass; editorial decision required.
12. K_gs (major): fixed; no same-row condition (`MassDataConc.CokernelCountConstant`, `gsPairs`, PROOF-READ).
13. L1 totality and remark (minor): fixed (sentence on x/0=0; remark now says the main row consumes the datum through the thirteen relations, the energy link and the rows input, `PB.MainRow` STATEMENT-READ; M5 listed).
14. "Content through M2, M3" (minor): fixed in L5(ii) proof and the closing remark (content enters through the row form).
15. M1 positivity sources (minor): fixed (`MassDataX.covolH_pos`, `MassDataX.covolPosC_of` PROOF-READ; C_dis>0 cited to P8.S5.R24.L7(a), `cooOf_pos` PROOF-READ).
16. M8 lattice adaptation (minor): fixed to what `LatAdapted` and `Volumes.Adapted` say (PROOF-READ defs), pointer `latAdapted_holds`.
17. M5 pointer (minor): fixed (`Pf.realObj_inNuX` added).
18. L5, L6 hypotheses (minor): fixed (exact hypotheses of `LinkAll`, `SplitAll`; L6 allows degenerate X0).
19. Proposition (H2), (H4), (17)-(19) (minor): fixed ((H2) written as a displayed inequality with Γ1, truncated exponent max(k−2ρ−5,0), Hyp_0 and basic ties cited; (H4) = (UG) of P8.S5.R24.L7 for all k≥1, ρ≥0; items (17)-(19) no longer say "tied point").
20. L7 notation/references (minor): fixed (κ clash removed: pinned measure written with (v g0g1)^{-1} vol_C since ka/g/π = 1/(v g), `RealObj.muStab`, `Host.ka` PROOF-READ; X0 wording; P8.S4.R07.L3(e) cited).
21. Citations and format (minor): fixed (Weil section numbers and Gross Prop. 1.4 removed; P6.S6.R43a cited for Hida settings; Lean lines wrapped with break points; displays of L1 split; overfull boxes 70 → 10).
22. L8 proof attribution (minor): fixed; marked as a reading of the statements, not checked against the proofs.
23. Notation clashes (minor): fixed (system of terms 𝔗_{u,u'}; tied setting 𝖳).
24. Forward references (minor): fixed (P8.S4.R07.L3(e), (N7) before P8.S5.R03).

New pointers of kind (c) added by the referee (all checked with sig):
- `PI.VolStabS.exChar_holds` — PROOF-READ — standard character from the non-emptiness clause of SW2 at a=0.
- `PI.VolStabS.exFDStab_holds` — STATEMENT-READ (dom 7: discreteness `discHF_holds`, second countability `scha_holds`) — fundamental domain of a countable discrete subgroup.
- `PI.VolStabS.testNear_holds` — PROOF-READ — explicit positive test function and open set U.
- `Formalism.L2.SG.Pf.MassDataX.covolH_pos` — PROOF-READ — positivity of covol μH from the mass formula and positivity of the mass.
- `Formalism.L2.SG.Pf.MassDataX.covolPosC_of` — PROOF-READ — covolume positivity assembly (v_G = v_Ha via L2, v_B = v_G, v_Na = 1).
- `Formalism.L2.SG.Pf.realObj_inNuX` — PROOF-READ (first lines) — integral against a density measure.
- `MassDataLevelSSteps.latAdapted_holds` — PROOF-READ — lattice adapted to the frame.
- `MassDataVolumesW.covol_eq_covolBy_w` — PROOF-READ — covolume equality from VolStabAt.
- `Formalism.L2.SG.DataCut.rowLabelExists_of` — PROOF-READ — injective numbering of the classes (given Ledger (L4)).
Removed as delegations (now Ledger): `RealObj.InfCut.real_point_representative_exists` (L3), `DataCut.rowLabelExists_holds` (its inputs are L4). `PI.VolStabS.posTest_holds` replaced by the argument of `posTest_of` written out.

Build after repair: `build_section.py ... --name P8_S5_c`: OK, 22 pages, 0 undefined control sequences, 0 multiply defined labels, 85 undefined references (other chunks), 10 overfull boxes (max 88pt).

## CLOSURE (closing editor, job P8_S5_b+1, 2026-11-30)

The Ledger remark after Proposition P8.S5.R06 had 9 items (L1)-(L9) in the text (the evidence list above used another numbering; the text numbering is used here). Per item:

- (L1) Existence of a Haar measure on the stabiliser compatible with mu and the Siegel-Weil measure (L2 (a)). Kind (4) REAL ARGUMENT WRITTEN in the proof of L2 (a): properties (alpha) carried by the orbit, (beta) invariance, (gamma) finite on compacts, (delta) non-zero via the density bound 1+O(q^-2), then Weil's quotient theorem. Read: `PI.VolStabS.Assembly` file lines 1-80 (PROOF-READ: `volStabFromSW_holds` chain), `PI.VolStabS.exStab_of_nu`, `exStab_of_orb` (PROOF-READ, one line each), `PI.VolStabS.exStab_of_U` (PROOF-READ), `PI.VolStabS.nuNeZero_of_dens` (PROOF-READ, 69 lines), `PI.VolStabS.weil_orbit_u` (STATEMENT-READ), `PI.VolStabS.orbEmb_of` (STATEMENT-READ), defs `NuInv`, `NuFin`, `NuNeZero`, `ExStab`, `OrbTup`, `DensAA`, `ArchPos`, `LocPos`, `CntAA`, `VolAA`, `HensAA`, `IdxH`, `QvSum` (STATEMENT-READ). The adelic orbit statement `orbTup_holds` is proved in Lean by its own route (deps `PIW.AdelicOrbitU.stFix`, `stLam`, `stP`, `OrbR.orb_orth`); the text gives the mathematical argument (local Witt + integral Witt a.e., as in P8.S5.R24.L8 (ii)) and says that the formalization proves it separately.
- (L2) Norm expansions of the generic and non-generic set (L6 (ii)). Kind (1) WRITTEN ELSEWHERE: the norm expansion is defined in P8.S2.R06 (C), reduced there by Claim (i) to (N1)-(N3); the verification of (N1)-(N3) for the main line is the item of `res:P8.S2.R06.Ledger` in P8_S2_b, where it belongs (same Lean entry point `Formalism.L2.SG.RowsConc.normExpSatTied_holds`). L6 (ii) now cites P8.S2.R06 (C), (i) and that remark. If P8.S2.R06.Ledger is still open when the paper is assembled, this step of L6 inherits that open item (see REQUESTS TO OTHER FILES in the closure report).
- (L3) Real representatives with D-frame pairs (L7 (i)). Kind (4) REAL ARGUMENT WRITTEN in the proof of L7 (i), Steps 1-4 (invariants from G(Z)>0; the target vectors y_b with the hermitian equation X + X^* = Q solved under c^*X = 0 thanks to c^*Qc = 0; Witt's theorem over C; the D-frame pair (1, h') with h' a phase on w'_{i0}; the last condition from the orthogonal of the frames being span{w_i : i != i0}, by a dimension count). Read: `real_point_representative_exists`, `real_point_representative_diagonal` (PROOF-READ), `locMain` (PROOF-READ), `realize` (PROOF-READ, 93 lines), `dframe` (statement and lines 1-110 PROOF-READ; the non-vanishing of the i0-th coordinate of xi-prime is taken from it: STATEMENT-READ for that step), defs `PtRepExists`, `IsPtRep`, `IsDFrameX`, `IsDFrame` (STATEMENT-READ), and the paper's definition of D-frame pairs (P8.S4.R07.L3 (b), (e)). The dimension-count argument for the last D-frame condition is INFERRED by the editor (shorter than the 249-line computation of `dframe`; same conclusion).
- (L4) Scalar-relatedness is an equivalence relation and does not depend on representatives (L7 (vi)). Kind (4) REAL ARGUMENT WRITTEN as new Lemma `res:P8.S5.R06.L12` (placed before L7): (i) Gram determinant (-1)^{rho+1} G(F,F') and its consequences, (ii) reflexivity, symmetry, transitivity, (iii) transport by N_Lambda(F) x N_Lambda(F''). Read: `Formalism.L2.SG.Corank.ScalarEquivG`, `ScalarRepFree`, `ScalRel` (STATEMENT-READ defs); `PI.UnitaryGroupMassFormula.ScalEquivGen.scalarEquivG_holds` and the whole file ScalarFactorEqOneOfLe.lean (PROOF-READ: relReflQ, relSymmQ, relTransQ, thEqQ, the second-projection lemma, yliftMemQ, the primed variant, scalarSymmQ, pairTransQ); `PI.UnitaryGroupMassFormula.BetaLUniq.gram_matrix_nondegenerate` (PROOF-READ; Lean solves the linear system, the text computes the determinant: same content); `PI.UnitaryGroupMassFormula.ScalRelRepFree.scalRel_move` (PROOF-READ); defs `IsPair`, `IotaCompat`, `IsScalar`, `SgRel`, `ThPairs`, `Th`, `s0`, `UUE`, `Hp`, `Ylift`, `NLam`, `IsLift`, `LFlag`, `HSpace` (STATEMENT-READ).
  The notion of a "pair" (P1)-(P3) (Lean `IsPair`, including the compatibility `IotaCompat`) was not defined in the paper (P8.S2.R01 defines s_0 and "scalar" for a triple (F',F'',beta), and P8_S5_a speaks of "scalar pairs"); L12 now defines it.
- (L5) Local orbit-volume identity at typed places (first part of M12). Kind (5) STILL OPEN. Correction: the entry point named in the first draft, `SDL.sdLocX_holds`, only proves the local self-duality of the lattice (PROOF-READ, 4 lines); the identity is `Formalism.L2.SG.Pf.MassDataX.inTypedC_loc` (PROOF-READ, 18 lines), an application of `locMassTyp` (dom 359, cone 597), which is not reconstructed. Text of L4 (M12) and the Ledger corrected.
- (L6) Formula C below top level. Kind (5) STILL OPEN. Read: `formulaCT_holds`, `formulaCT_of` (PROOF-READ), `formulaExplicitAt_of` (PROOF-READ, 96 lines: inputs field dictionary, rational pair, perpendicular definition, local unimodularity, lattice groupoid count, Jordan mass `norm_mass_of_jordan`, gluing existence and gluing mass, density evaluation `densAllAt_of`, alpha_split, Euler products). Cone of `formulaCT_holds` about 5100 declarations. Ledger entry rewritten with this structure.
- (L7) Pinned volumes of generic terms (L9). Kind (5) STILL OPEN. Size added (volume_determined dom 284, cone 3949).
- (L8) Rows sum and row form below top level. Kind (5) STILL OPEN. Sizes added.
- (L9) Remaining finiteness statements of L11. Kind (5) STILL OPEN. Read: `finX_of_neat` (PROOF-READ), `finX_holds` (PROOF-READ), `fibFin_holds` (PROOF-READ: injection `phi` into the automorphism group of a row lattice, finite by `automorphism_lattice_finite`), `pairIndep_of` (PROOF-READ, via `pair_step` and `IotaKer`), `IotaKer` (STATEMENT-READ), `greal_holds` (PROOF-READ: G is self-conjugate), `VolPosC_holds` (one line), `sharp_bij_of_neat` (first 12 lines). Not written in this run; the Ledger entry names the three real components (fibres, independence via the Levi-label kernel, positivity of the volumes).

Summary: 9 items: 1 written elsewhere (kind 1), 3 real arguments written (kind 4), 0 classical, 0 routine, 5 still open (kind 5). The Ledger remark is kept with the five open items (numbering (L5)-(L9) kept so that the references in the proofs stay valid).

B: L2 (a), L6 (ii), L7 (i), L7 (vi) rewritten; the remaining "not reconstructed" sentences (L4 (M12), L8, L9, L10, L11) concern open items and stay.
C: no "proof repair" flag for P8.S5.R06 in audit_P8_e (all EXACT). Review: finding 11 (three uncovered blueprint roots) is the only one not repaired; it is blueprint-only (closure report, EDITORS' ITEMS).
D, E: see the closure report. No status sentence about unwritten Parts found; "proved later in this section" in (H2) refers to P8.S5.R11 (Theorem B, non-generic row), which exists (label in the index); it is an order statement and stays.

## DELEGATED TO THE FORMALIZATION (additions of the closing editor)

27. `PI.UnitaryGroupMassFormula.BetaLUniq.gram_matrix_nondegenerate` — PROOF-READ — linear-system form of the determinant computation written in L12 (i).
28. `PI.UnitaryGroupMassFormula.ScalRelRepFree.scalRel_move` — PROOF-READ — transport of a scalar pair by n in N_Lambda(F), m in N_Lambda(F''); the idea (both act trivially modulo the flags) is in the text; bookkeeping.
29. `PI.VolStabS.exStab_of_U` — PROOF-READ — assembly of (alpha)-(delta) with Weil's theorem.
30. `PI.VolStabS.orbTup_holds` — STATEMENT-READ — the fibre of T in the adelic tuples is one G(A)-orbit (local and integral Witt; argument in the text).
31. `PI.VolStabS.Assembly.nuInv_holds` — STATEMENT-READ (def NuInv; one-line proof read) — invariance of the Siegel-Weil measure (argument in the text).
32. `PI.VolStabS.nuFin_holds` — STATEMENT-READ — finiteness on compacts.
33. `PI.VolStabS.densAA_of_open`, `PI.VolStabS.cntAA_holds` — STATEMENT-READ — the local fibre volume of the integral tuples is 1 + O(q_v^-2) (Hensel + residue-field count); standard estimate whose method is stated.
34. `PI.VolStabS.archPos_holds`, `PI.VolStabS.locPos_holds` — STATEMENT-READ (defs) — existence of test functions with non-zero fibre integral.
35. `PI.VolStabS.nuNeZero_of_dens` — PROOF-READ — non-vanishing of the product (argument in the text).
36. `PI.VolStabS.orbEmb_of` — STATEMENT-READ — the orbit map from G(A)/B(A) is a continuous measurable embedding (lcsc groups).
37. `PI.VolStabS.weil_orbit_u` — STATEMENT-READ — Weil's quotient-measure theorem in the form used (classical; Bourbaki, Integration VII, section 2).
38. `Formalism.L2.SG.RealObj.InfCut.PtRepPf.realize` — PROOF-READ — construction of g (argument in the text).
39. `Formalism.L2.SG.RealObj.InfCut.PtRepPf.dframe` — STATEMENT-READ (and first 110 lines) — verification of the D-frame conditions.
40. `Formalism.L2.SG.RealObj.InfCut.real_point_representative_diagonal` — PROOF-READ — assembly over the places.
41. `Formalism.L2.SG.Pf.MassDataX.SDL.sdLocX_holds` — PROOF-READ — local self-duality of the lattice from global self-duality.
Not delegations (pointers to open items, said so in the text): `Formalism.L2.SG.RowsConc.normExpSatTied_holds` (owned by P8.S2.R06.Ledger), `Formalism.L2.SG.Pf.MassDataX.inTypedC_loc` (Ledger (L5)).

Build after closure: `build_section.py ... --name P8_S5_c_close`: OK, 26 pages, 0 undefined control sequences, 0 multiply defined labels, 93 undefined references (all in the label index, except `res:P8.S5.R24.L8`, the new lemma in P8_S5_b.tex, the other file of this job), 12 overfull boxes (max 88pt, long Lean names).


## DELEGATED TO THE FORMALIZATION (additions of Pass 2)

42. `LocMassOrdND.nondegenerate_lattice` — STATEMENT-READ — positivity of `mu_S0(K_v ∩ S_0)` from non-degeneracy of the lattice and primitivity of the frame.
43. `PI.LocMassTypW.weil_gen` — PROOF-READ — integration of indicator functions along cosets via Weil compatibility.
44. `PI.LocMassTypR.right_invariant_compact` — STATEMENT-READ — right invariance of Haar measure on `K_v` at the local place.
45. `PI.LocMassTypW.stepW_of`, `PI.LocMassTypW.kUnip1_of`, `PI.LocMassTypS.split_reduction`, `PI.LocMassTypL.congruence_lift_of_basis`, `PI.LocMassTypL.index_formula_of_split`, `PI.LocMassTypU.positivity_of_local_mass` — STATEMENT-READ / PROOF-READ (`kUnip1_of`, `stepCT_of`, `unitary_local_mass_identity`, `stepOm_ofK`, `arith` PROOF-READ) — local integral Witt lifting, split-basis congruence lifting, and unipotent index comparison in `locMassTyp` (`L13`).
46. `Formalism.L2.SG.Pf.Cnt.orbitFiniteR_of`, `counting_iso_inverse` — PROOF-READ (`counting_iso_inverse`, `formulaCT_of`) / STATEMENT-READ — finiteness of orbits of generic admissible flags via counting isomorphism (`L15 (i)`).
47. `Formalism.L2.SG.Pf.Cnt.rational_pair_holds`, `perpendicular_definition_holds`, `mmChar_of`, `lattice_groupoid_holds`, `glueExists_holds`, `gluing_mass_holds`, `PI.UnitaryGroupMassFormula.CntFormula.R6.norm_mass_of_jordan`, `Formalism.L2.SG.Pf.Cnt.AtD.densAllAt_of`, `DualityBasisChange.frameBasisL_holds`, `Asm.glueSet_eq_empty`, `Asm.alpha_split`, `Asm.hasProd_lF` — STATEMENT-READ / PROOF-READ (`formulaExplicitAt_of`, `densAllAt_of`) — intermediate links of the >5100-declaration Formula C chain (`L15`, `L8`).
48. `Formalism.L2.SG.Pf.VolPinAsm.dictC_holds`, `volume_dictionary_lu_decomposition`, `NGCut.StabilizerCovolume.covolOne3C_holds`, `covolOne3C_of`, `Formalism.L2.S.Pv.Chart.chartC_holds`, `LatBAsm.stabilizer_lattice_twisted_prod`, `VolPinAsm.volIdxFinP`, `StabilizerIndexVolumes.volume_index_b_stable`, `VolPinAsm.H_affine_combination_eq_of_quadratic_relation` — PROOF-READ (`dictC_holds` mostly, `volume_generic_odd_of`, `volume_generic_odd_of_rep`, `volume_determined`) / STATEMENT-READ — intermediate links of the >3900-declaration pinned-volume chain (`L16`, `L9`).
49. `Formalism.L2.SG.Pf.normRepExists_of`, `NormRepX.norm_representative_holds`, `formula_transport_of_condition`, `amplitude_lower_bound_real`, `GlobalTheory.CarrierGap.vIndepAtAllP_ofG`, `Formalism.L2.SG.Pf.sigRowsC_of`, `rowFormC_of_leaves3`, `rowFormC_of` — PROOF-READ (`amplitude_lower_bound_real`, `rowFormC_of_leaves3`, `vIndepAtAllP_ofG` tail) / STATEMENT-READ — intermediate links of the >2600/>4200/>15600-declaration row-form and `VIndep` chains (`L17`, `L10 (ii)`).
50. `Formalism.L2.SG.WConst.weightBound_holds`, `Formalism.L2.SG.RowsAbsX.exists_wRow_lb`, `Formalism.L2.SG.RowsAbsX.ptUniq_holds` — STATEMENT-READ (used in `rowsSum_of_val`) — point-weight comparison, positive lower bound on finite row weights, and uniqueness of the point of an eligible term (`L10 (i)`).
51. `Formalism.L2.SG.Pf.FinXP.cOf_spec`, `indW`, `phi`, `automorphism_lattice_finite`, `KernelOfEmbedding.act_of_dec`, `iota_act`, `Act.gamL_levi_bij`, `hFinite_holds`, `muN_pos_of`, `noCofinite_holds`, `muN_fin_of`, `neatKu_full`, `sharp_bij_of_neat`, `PoincareInHH.Cut.puLinear_holds`, `RowDictPf.finiteDimensional_HHX_of_hypotheses`, `FinXP.greal_holds`, `cd_haar_scaling` — PROOF-READ / STATEMENT-READ — steps of the fibre-finiteness, lift-independence, volume-positivity, and `FinX` assembly (`L14`, `L11`).

## CLOSURE (PASS 2)

Closing editor, Pass 2 (job P8_S5_c+2). All five remaining Ledger items (L5)–(L9) of `P8_S5_c.tex` have been resolved, and the Ledger remark has been removed (`ledger_remarks_before = 1`, `ledger_remarks_after = 0`):

- **(L5) Local orbit-volume identity at typed places (`locMassTyp`)**: Kind (4) REAL ARGUMENT WRITTEN as new Lemma `res:P8.S5.R06.L13` placed before `res:P8.S5.R06.L4`, following `PI.LocMassTypW.local_mass_type_formula` (PROOF-READ, cone ~600): Weil disintegration on the orbit product, congruence volume on $S(\mathbf P)$ and $S(\mathbf P')$, shear factorisation of the deep congruence volume and split-basis index identity, and algebraic cancellation (`arith`). `L4 (M12)` now cites `res:P8.S5.R06.L13` and removes the `\texttt{locMassTyp}` reference.
- **(L6) Formula C (`res:P8.S5.R06.L8`)**: Cone ~5100 (>1500). Resolved by writing the chain of intermediate statements as new Lemma `res:P8.S5.R06.L15` (before `L8`): (i) finiteness via counting isomorphism (`orbitFiniteR_of`, `counting_iso_inverse`), (ii) rational pair & lattice groupoid count (`rational_pair_holds`, `lattice_groupoid_holds`), (iii) gluing mass & Jordan determinant (`gluing_mass_holds`, `norm_mass_of_jordan`, `glueSet_eq_empty`), (iv) local density evaluation (`densAllAt_of`, `frameBasisL_holds`). `L8`'s proof is written from `L15` using `alpha_split`, `hasProd_lF`, `formulaExplicitAt_of`, `formulaCT_of` (all PROOF-READ).
- **(L7) Pinned volumes of generic terms (`res:P8.S5.R06.L9`)**: Cone ~3900 (>1500). Resolved by writing the chain of intermediate statements as new Lemma `res:P8.S5.R06.L16` (before `L9`): (i) volume dictionary (`volume_dictionary_lu_decomposition`, `dictC_holds`), (ii) rank-three covolume one (`covolOne3C_of`, `chartC_holds`, `stabilizer_lattice_twisted_prod`), (iii) finite relative indices in $\mathrm{St}_G(w)$ (`volume_index_b_stable`, `volIdxFinP`), (iv) comparison of fundamental domains (`H_affine_combination_eq_of_quadratic_relation`). `L9`'s proof cites `L16` and `volume_determined` (PROOF-READ).
- **(L8) Rows sum and row form (`res:P8.S5.R06.L10`)**: `rowsSum_of_val` (146 lines, cone ~900) was PROOF-READ in full and its complete argument is written in the proof of `L10 (i)`. The >1500-declaration components (`amplitude_lower_bound_real` ~2600, `rowFormC_of_leaves3` ~4200, `vIndepAtAllP_ofG` ~15600) are written as the chain of intermediate statements in new Lemma `res:P8.S5.R06.L17` (before `L10`), and `L10 (ii)` is proved from `L17` and `rowFormAllP_of`.
- **(L9) Remaining finiteness statements of `L11`**: Cones ~700, ~740, ~1000. Kind (4) REAL ARGUMENT WRITTEN as new Lemma `res:P8.S5.R06.L14` (before `L11`, covering `fibFin_holds`, `pairIndep_of` via `IotaKer_holds` / `iotaKer_core`, and `VolPosC_holds` via `volPos_of`, all PROOF-READ) together with the full proof of `L11` (`sharp_bij_of_neat`, `puLinear_holds`, `finiteDimensional_HHX_of_hypotheses`, `greal_holds`, `cd_haar_scaling`, `finX_of_neat`, `finX_holds`).
- **Request from `P8_S5_e` (`u != u'` in `L4, L5`)**: Checked `MassDataHypAll` and `LinkAll` in `TheoremSRecursion.lean`: both statements explicitly contain `u ≠ u'` in Lean, so `u ≠ u'` MUST stay in `L4` and `L5` per the strict statement rule. Added parenthetical remarks at the end of the proofs of `L4` and `L5` noting that `u ≠ u'` is carried by the bundled Lean predicates and is not used in their proofs (so the same verifications apply when `u = u'`, as used in `P8.S5.R11.L9`).

Build after Pass 2 closure: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P8_S5_c.tex" --name P8_S5_c_close`: OK, `pages=33` (+7 pages), `undefined control sequences: 0`, `multiply defined labels: 0`, `undefined references: 96` (all verified in `label_index.tsv` or local to the file).


## PASS 2 REFEREE

Independent Pass 2 referee audit completed (`reviews/closure/P8_S5_c.referee2.md`).
- Audited `res:P8.S5.R06.L13`--`L17` statements and proofs, plus updated proofs of `L4`, `L5`, `L8`, `L9`, `L10`, `L11`, against Lean (`locMassTyp`, `PI.LocMassTypW.local_mass_type_formula`, `PI.LocMassTypW.StepIdx`, `PI.LocMassTypW.arith`, `PI.LocMassTypU.positivity_of_local_mass`, `FinXP.fibFin_holds`, `FinXP.pairIndep_of`, `IotaKer_holds`, `Closed.VolPosC_holds`, `Pf.volPos_of`, `Pf.finX_of_neat`, `Cnt.orbitFiniteR_of`, `LocalDensityRatio.alphaStd`, `Asm.alpha_split`, `FormulaExplicitAtOfEta.lean`, `VolPinAsm.dictC_holds`, `DictProps`, `CovolOne3C`, `volume_generic_odd_of`, `amplitude_lower_bound_real`, `VIndepAtAllP`, `vIndepAtAllP_ofG`, `rowFormC_of_leaves3`, `rowsSum_of_val`).
- Repairs made in `P8_S5_c.tex`:
  1. `L13` Step 3 & Step 4: fixed reversed index identity $\mu_G(K^\natural_v)\,u=\mu_G(K_1)\,u_g$ to $\mu_G(K^\natural_v)\,u_g=\mu_G(K_1)\,u$, and noted `positivity_of_local_mass` proves $u>0\implies u_g>0$.
  2. `L15` (iii): removed erroneous `^{-1}` from $\alpha_{\rm std}(\mathfrak p,j)=\prod_{i=1}^j(1-\eta_{\mathfrak p}^i\,\mathrm N\mathfrak p^{-i})$; (ii): clarified $M(F_0,F')$ uses $g_S$-congruence generators at places dividing $g_S$.
  3. `L16` (i): changed "affine-linear shear" to "triangular linear shear".
- Build after repair: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P8_S5_c.tex" --name P8_S5_c_g`: OK, `pages=33`, `undefined control sequences: 0`, `multiply defined labels: 0`, `missing cref targets: 0`.

## EDITORIAL, 2 DEC 2026

- Appendix A citations. `res:A.4.38`~(b): in the proof of `res:P8.S5.R06.L2`, (alpha) (Witt at every place w, over E (x)_F F_w, the two tuples having the non-degenerate Gram matrix T) and Step~2 (Witt for E over F); in the proof of `res:P8.S5.R06.L7`~(i), Step~3 (C over R; Scharlau reference dropped). `res:A.6.13`~(b) and, for the orbit form, `res:A.8.22`~(b): the Weil step of the proof of `res:P8.S5.R06.L2`~(a) (Bourbaki reference dropped); hypotheses of A.8.22(b): (alpha)--(delta), B(A) closed, orbit map continuous and a measurable embedding (`PI.VolStabS.orbEmb_of`).
- Lean read: `PI.VolStabS.weil_orbit_u` (src; it is A.8.22(b) verbatim), `PI.VolStabS.exStab_of_U` (src), `PI.VolStabS.orbEmb_of` (src).
- Requests. FROM P8_S2_b: applied in the proof of `res:P8.S5.R06.L6`~(ii): the sentence sending the verification of (N1)--(N3) to the Ledger now cites `res:P8.S2.R06.L4` (read as it stands: (N1)--(N3) and the norm expansions for T_gen, T_ng, T_deg under the hypotheses of `res:P8.S2.R04`, which (i) already uses). FROM P8_S4_f (twice): entry I_N of the table kept (already satisfied). FROM P8_S5_a: none required. FROM P8_S5_e (u != u' in L4, L5): not applied; the Lean roots `Formalism.L2.SG.PoincareAmplitudeLowerBounds.MassDataHypAll` and `...LinkAll` (src) carry `u != u'`, so the printed hypothesis stays; the proofs already note that u != u' is not used, and P8_S5_e cites those notes for u = u'. FROM P8_S5_g (clauses of the concrete tie): already satisfied; the definition in L4 lists every conjunct of `Formalism.L2.SG.RowsConc.ConcTie` (src), including the local tie and the frame condition. FROM P8_S5_g pass 2: not for this file (the name ``concretely tied'' is already used here).
- No printed statement changed.
Build `--name P8_S5_c_ed2`: OK, 33 pages, 0 undefined control sequences, 0 multiply defined labels; every \cref target of the file exists in some section file (checked by script).
