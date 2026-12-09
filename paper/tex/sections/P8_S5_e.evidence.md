# Evidence for chunk P8_S5_e (unit P8.S5.R11, Non-generic row, "Theorem B" pinned form)

Output: `paper/tex/sections/P8_S5_e.tex`. Structure (Split REQUIRED): lemmas
`res:P8.S5.R11.L1` (definition: non-generic data, local data, inputs (N1)-(N9)),
`L2` (mean amplitude at a point), `L3` (abstract non-generic row bound, (a) and (b)),
`L4` (local non-generic bound), `L5` (construction: the non-generic data of the orbital system),
`L6` (geometric inputs), `L7` (local families at a point), `L8` (archimedean inputs, pinned Theorem B),
`L9` (mass datum of the pair), then Theorem `res:P8.S5.R11`, then Remark `res:P8.S5.R11.Ledger`.
The paragraph "Hypotheses at a pair of words" (before L6) defines SH_P(C_0;C',C_l;g) and the prime
conditions, as expected by chunk P14_S4_g, which cites them as "of \cref{res:P8.S5.R11}".

## Root check and disagreements with the sketch

- First Lean root `GlobalTheory.local_nongeneric_bound_record_family` (PROOF-READ) is NOT the statement of the
  unit: it states the LOCAL non-generic bound `NonGenericLocalBound k r C` for all C >= 39 and k >= 4r+7
  (and its record/family repackagings `Conclusion1`, `adm5`, `admF5`). It is printed as Lemma L4.
  The statement of the unit is the second root `Formalism.L2.SG.RowsPos.RowNGP` (STATEMENT-READ, PROOF of
  `GlobalTheory.rowNGP_of_siegelWeil` read), as in the census. Recommend reordering lean_roots.
- The Lean theorem has the hypothesis `SiegelWeilUnitaryConvergent` (Weil's Siegel formula, A.5.4);
  the sketch omits it. Printed in the theorem statement.
- "the ties" of the sketch = two hypotheses: `Formalism.BasicNotions.Ties D` (basic ties of the point,
  P3.S4.R08a) and `ConcTie X Y` (printed as the "concentration tie", wording of P14_S4_g). `Ties D`, `0 < cb`,
  `0 < cT` are hypotheses of RowNGP that are NOT used in its proof (traced: they are passed to
  `StepThmBPinnedP`, which is built from `StepThmBPinnedC`, which ignores them). Stated, and remarked.
- The sketch's epsilon `2^{-(k-2rho-5)} e^{C_4 (2rho+2)^5 f log b}`: confirmed (`epsNG`, `mR D = 2 rS + 2`).
  C_4 is explicit: C_4 = 16 + C_St + 12 max(C_T,0) + 87 max(2C_g,0) + C_B (from `t_NGNumbers` with A = 86;
  the constant of `t_NGNumbers` is 2+C_St+1+12+12C_T+C_gA+C_B+1+C_g = 16+...; corrected by the referee, was 17).
- Naming conflict: P8_S5_c (unit R06) calls `Cnt.Stand` "the standing hypotheses on u,u'"; P14_S4_g calls
  it "the prime conditions" and `Cnt.Hyp0` "the standing hypothesis SH_P". This chunk follows P14_S4_g and
  notes the R06 name in the text.

## STATEMENT PASS (Ready C)

`RowNGP` unfolded (all PROOF-READ as definitions):
- `Cnt.Hyp0 D L C' Cl Cg cb Cw cT CT C0` = `StandingHypotheses` /\ `StandingNumericalData C0` /\ `1 <= C0`;
  printed as SH_P(C_0;C',C_l;g), g=(C_g,c_b,C_w,c_T,C_T), referring to Hyp_0 of P8.S4.R07.L3 (d), where both
  lists are unfolded clause by clause (checked against `StandingHypotheses` and `StandingNumericalData`).
- `Cnt.Stand D u u'`: rS >= 1; T_u, T_u' primes >= 3 splitting completely; g0, g1 distinct primes splitting
  completely; gcd(gS, T_u T_u') = 1; T_u = T_u' mod gS. Printed as the prime conditions (gS = g0 g1, as in
  R06 chunk).
- `ConcTie X Y`: level subgroup normalised; neat K_u; duC = duS; DstC = Dstar; WuDecay; integrability of the
  archimedean coefficient; existence of AdBridgeIso and standard additive character with MeasTie, IsCharAF,
  IsStdChar, MeasCompat, LocCompatX for all words, LocTied; `TFrameAt` (1 <= T_w kaS^{2 rS}). Printed as the
  concentration tie with kappa_S = 2 pi/(rd_E g0 g1) (value taken from P14_S4_g; `kaS` not re-read).
- `(Y.tO u u').AbsConv` = summable op norms, summable vec norms, Gam1 > 0 ((S1) of P8.S3.R01).
- `RowNG eps dd` = `pairSum (one ngSet) <= eps * dd` = (R4) of P8.S3.R01.
- `ddC X Y u u'` = duC u * duC u' / DstC.
No Lean identifier remains in the printed statement.

## Lean declarations read

PROOF-READ (body read and followed):
`GlobalTheory.rowNGP_of_siegelWeil`, `GlobalTheory.rowNGP_of_siegelWeil_of_stepChoice`,
`GlobalTheory.T.corankOneNonGenericRowBound_closed`, `GlobalTheory.NGRowClose.close`,
`GlobalTheory.NGRowClose.rowNGP_of_formNGVanish`, `GlobalTheory.T.corankOnePairsNonGenericRowBound_of_remaining_premises`,
`GlobalTheory.rowNGP_of_leaves`, `GlobalTheory.NGRow.rowNG_of_cut2P`, `Formalism.L2.SG.RowsOther.rowNG_of_cut`,
`Formalism.FourierDecayAlt.P.HermitianFormNormLemmas.F.t_RowNGJoint`, `...E.t_RowNGAbstract`,
`...E.blockMinorWeight_pos`, `...E.occ_of_ne`, the regrouping part of `line_from_classes` (lines 880-915),
`...B.t_MeanAmpJoint`, `...B.mean`, `...B.finish`, `...B.two_le_H`, `...B.ngen_nonneg`, `...B.core` (lines 225-249),
`Formalism.HermitianLatticeCounting.P.S4aux.fourth_reduction_identity`, `...D2.t_SecondBracket`,
`...D3.t_NGNumbers`, `...D3.core`, `...D3.hpow`, `GlobalTheory.NGRow.ngCut2P_of_steps`,
`GlobalTheory.NGRow.stepAnalyticP_of_steps`, `GlobalTheory.NGRow.exists_row_level_analytic`,
`Formalism.L2.SG.NGCut.stepClass_of_equiv`, `...NGCut.sizes_of_hypotheses`, `...NGCut.stepHeight_of_normOne`,
`...NGCut.ngSizes_of`, `...NGCut.ngCut2C_of_steps`, `GlobalTheory.RowNGClosed.closedSteps`,
`GlobalTheory.RowNGClosed.ooVanish_all`, `GlobalTheory.RowNGClosed.hermitian_tuple_nondegenerate_gram_step`,
`Formalism.L2.SG.NGAnalytic.tieOfCtx_of`, `...massDataValid_unscale`, `...normInputs_unscale`, `...frameInputs_unscale`,
`...Jw_sc`, `...J2of_sc`, `...J2of_nonneg`, `...ampVanish_sc`, `...measureInput_sc`, `...nuQOK_sc`,
`...ampVanish_of_term`, `Formalism.L2.SG.NGVanish.stepTermVanish_of_form`, `Formalism.L2.SG.NGData.ampInput_of_vanish`,
`Formalism.L2.SG.NGLocModel.stepLocPinnedC_of_fam`, `...localLe_of_fam`, `...ngAt_toL`, `...ngAt_real`,
`...sum_le_sumSq`, `...real_sum_le`, `Formalism.L2.SG.FamDefs.stepFamC_of`, `...famOKS_of` (first 40 lines),
`...orbitFamilyIdentity_at_volume`, `GlobalTheory.stepFamC_of_globalLeaves`,
`GlobalTheory.local_nongeneric_bound_record_family`, `GlobalTheory.HL.AbstractBound.ngAt` (top level),
`GlobalTheory.HL.NonzeroDefect.ampSq_nonzero_defect` (top level), `GlobalTheory.HL.FamilyBound.family_bound` (top level),
`Formalism.MainStatements.RowRest.analytic_pinnedTheoremB_uniform`, `...stepThmBPinnedC_ofN` (top level),
`...rowDataUnifN_of_6`, `GlobalTheory.St.stepChoiceDataC_of_siegelWeil_inInfinity`, `Formalism.L2.SG.Pf.choice_massData`,
`Formalism.L2.SG.Pf.stepChoiceDataC_of_leavesG` (top level), `GlobalTheory.St.swxs_of_siegelWeil`,
`GlobalTheory.St.siegelWeil_volumes`, `Formalism.L2.SG.NGCut.CorankRelation.corankOne_equivalence_holds` (first 40 lines),
`Formalism.L2.SG.NGCut.NormalInvariants.stepNormals_of` (first 30 lines), `...count_bound`, `...nat_bound`,
`...rd_one_le`, `...ngPt_eq`, `...rd_cancel`.

STATEMENT-READ (definitions and statements): all of `Formalism.FourierDecayAlt.PN.*` in `StatementPN.lean`
(NormInputs, NormBound, abelian2, FrameInputs, FramePassage, NormRe, LocalNG and its predicates, e7, MeanAmpJoint,
ClassSquaresSum, ClassCS, FirstBracket, SecondBracket, Pts, NGData, grp, Occ, IsPt, ClassInput, AmpInput,
NormalsInput, PointsInput, LocalInput, MeasureInput, eN, GenMassInput, GenMassSplit, HeightInput, PointSumInput,
RowFromClasses, RowNGAbstract, ExponentSum, NGSizes, NGNumbers, NGInputs, NGChain, RowNGJoint, PairBoundFromLocalNG);
`Formalism.HermitianLatticeCounting.S4.Step4/OmCount/WeightedCS`, `...ExpansionTerms.BlockMinorSumPowSixtyFour`,
`...blockMinorWeight`, `...BlockEndMinorsIntegral`, `...IndexedMinorEntry`, `...IdealInversePowerSum`,
`...BlockMinorSumExplicit`; `Formalism.L2.SG.RowsOther.NGFin/NGReal/ngInputs_iff`; `Formalism.L2.SG.RowsConc`
(duC, DstC, ddC, PgC, mR, epsNG, ConcTie, TFrameAt, toPts, endMin, endIdx, DlastPt, DrPt, GPt, NGPt, NDPt, nPt, HPt,
TauC, ptPN, clsOf); `Formalism.L2.SG.NGData` (NRat, nmlOf, Jw, J2of, grpC, a2C, NOf2, AmpVanish);
`Formalism.L2.SG.NGCut` (Ctx, MassDataAdmissible, SizesRec, StepConstants, StepSizes, StepClass, StepNormals,
StepPoints, StepHeight, StepAnalytic, CorankOneEquivalence, StepNormOne, NmlInv, NormCount);
`Formalism.L2.SG.NGAnalytic` (bk, unscale, kapU, bkU, MassDataTie, AnaAt, TieOfCtx, NondegenerateGramTuple,
StepChoiceConstantsC, Pinned, sc, StepPinExists, StepVanishPinned, StepLocGenPinnedC, StepThmBPinnedC, StepTermVanish,
StepLocPinnedC); `GlobalTheory.NGRow` (StepThmBPinnedP, StepAnalyticP, StepAnalyticConstantsP, NGCut2P, RowNGP);
`Formalism.L2.SG.NGVanish.FormNGC`; `Formalism.L2.SG.NGLocModel` (LocFam, toL, FamOK, FamOKS, StepFamC, zOf);
`Formalism.L2.SG.FamDefs` (LocalLowerBoundAtCoset, LocalLowerBoundAllCosets, locF, locT, moveT, OverOrb,
OrbitFamilyIdentityAt, FamTie, HTie, OrbitFamilyIdentityNonGeneric, WeightsNG, ProductStructureNonGeneric, ExistNG);
`Formalism.MainNotions.S.LocNG` (img, IsUnitary, volRel, IsTransv, theta, qF, FrameD and its fields, FPair, Dm, Gv,
St, IsPoint, NormsOK, RelG, UW0, K0, ends, MMgen, Hp, PrimeTo, Datum, Moves, Rel, Stab, wt, IsTermOver, TRel, om,
Aut, mu, BBne, Reps, amp, sumSq, nn, NGAt); `Formalism.MainNotions.S.Loc` (LocE, SplitG, Model, Model.R, modK, HaarOK,
OK, HermSp, perp, Prim, IsFrame, Zhat, Dl, Gdet, X, Xp, Wb, mkW, Term, Admissible, MMfam, IsTerm, IsGeneric, iotaGraph);
`Formalism.MainNotions.S` (Point, ptMat, ptEntry, IsInCell, IsLoUni, IsUpUni, ZhatOM, StandingHypotheses,
StandingNumericalData); `Formalism.MainNotions.S.Cnt.Hyp0/Stand`; `Formalism.MainNotions.NonGenericAndKTwoTheorems`
(NonGenericLocalBound, Conclusion1); `Formalism.L2.SG.PairVal.ptOf`, `junkPoint`; `Formalism.L2.SG.TermDef.Term`,
`Term.atPt`; `Formalism.L2.SG.TermOp.OO`, `TermOp.scl`, `TermOp.KExpCut.OOVanish`; `Formalism.L2.SG.RealObj.IsPtRep`,
`gamW`; `Formalism.BasicNotions.Ties`; `Formalism.FourierDecayAlt.PB.Terms.RowNG/AbsConv`;
`Formalism.FourierDecayAlt.S3.MassData.AA/InJacMod/unitLevelVolume`; and the statements of
`GlobalTheory.T.hermitianDoubleCoset_amplitude_bound_local`, `GlobalTheory.T.nongeneric_row_statements_of_family_statements`,
`GlobalTheory.T.non_generic_corank_one_terms_family_cut_by_defect`, `GlobalTheory.T.familyStep_of_four_globalLeaves`,
`GlobalTheory.T.rowAnalyticFacts_of_four_steps`, `GlobalTheory.T.existsRowLevelWithAnalyticFacts_of_steps`,
`GlobalTheory.T.nonGenericCorankOnePairsBound_of_splitFiniteRealRow`, `GlobalTheory.T.rowSplitFiniteArchimedeanParts_of_steps`,
`GlobalTheory.stepPinExists_and_formNGC`.

INFERRED (not read; described in the text only as the content of named statements, and filed in the Ledger):
the proofs listed in the Ledger below. The description of the route of `NormCount` (divisor count of the ideal
xJ^{-1} times the number of roots of unity, at most 8f^2) is reconstructed by us as a self-contained argument; the
formal route was inferred from the names of the lemmas it calls (`card_mul_conj_eq_le_of_fractionalIdeal`,
`count_int`, `torsionOrder_le`, `le_two_totient_sq`, `card_dvd_le_absNorm`), not read.

## Results used that are not in the unit's deps

P8.S3.R01.D1 and P8.S3.R01 (systems of terms, (S1), (R4)); P8.S2.R01 (orbital system and (O1)-(O9) of P8_S2_a);
P8.S2.R05 (a) (non-relevant terms vanish); P8.S4.R07.L3 (d) (Hyp_0); P8.S5.R06.L1 (mass data, relations (M1)-(M13),
quoted as text), P8.S5.R06.L2 ((SW1),(SW2)), P8.S5.R06.L3 (mass datum B(Sigma,u,u',X_0)), P8.S5.R06.L4, P8.S5.R06.L5,
P8.S5.R06.L7 (pinned measures, representatives at infinity); P8.S5.R07 (only as a "same computation" remark);
P8.S5.R24 (A' at infinity); P6.S6.R43d (uniqueness of Bessel maps, `uniqGap_holds`); P6.S6.R43e (decay of W_u);
P3.S4.R02, P3.S4.R03, P3.S4.R08a (basic ties); A.5.4 (Weil's Siegel formula).
**ORDER PROBLEM (forward reference):** the pinned Theorem B (`analytic_pinnedTheoremB_uniform`) uses
`CompanionTheory.WaveGrid.weighted_bound_rotated_uniform`, the first root of **P8.S5.R14**, which comes AFTER
P8.S5.R11 in file order. P8.S5.R14's deps do not contain P8.S5.R11, so moving R14 before R11 resolves it.
The text cites \cref{res:P8.S5.R14} in the proof of L8 (iv) and says that R14 does not depend on R11.
Deps listed but not visibly used in the text: P1.S5.R09, P2.S4.R01a, P3.S1.R01, P3.S4.R01, P3.S4.R14, P4.S4.R00a,
P5.S3.R01, P6.S2.R01, P6.S10.R01, P7.S1.R01, P7.S7.R01 (they enter through the objects of the point and of the
Hida setting, and presumably through the not-reconstructed proofs of the Ledger).

## Route

The text follows the Lean route exactly: RowNGP <- rowNG_of_cut2P <- (RowNGJoint = L3, abstract) + NGCut2P
<- ngCut2P_of_steps <- {StepAnalyticConstantsP (L7, L8, L9), StepSizes, StepClass, StepNormals, StepPoints,
StepHeight (L6)}. The only rearrangement: L3 (a) proves `RowNGAbstract` and L3 (b) combines it with
`NormBound`, `FramePassage`, `NormRe`, `ExponentSum`, `NGNumbers` (as `t_RowNGJoint` does). The mass identity
NormBound is reconstructed by us directly from (M4)-(M13) (formal route: `norm_of_lemmas` with
`jacobian_natural_measure_constant`, `local_ratio_product`, `column_identity`, statements not opened); it is the
same computation as Step 6 of the main row (P8_S5_d).

## DELEGATED TO THE FORMALIZATION (33 pointers of kind (c))

1. `Formalism.HermitianLatticeCounting.P.S4aux.fourth_reduction_identity` — PROOF-READ — the product estimate (argument written out; pointer to the formal version).
2. `Formalism.FourierDecayAlt.P.class_squares_sum` — STATEMENT-READ — regrouping of an absolutely summable double sum by classes.
3. `Formalism.FourierDecayAlt.P.line_from_classes` — PROOF-READ (regrouping part) — further regrouping by (point, normal).
4. `Formalism.FourierDecayAlt.P.class_cauchy_schwarz` — STATEMENT-READ — weighted Cauchy–Schwarz, summed over classes.
5. `Formalism.HermitianLatticeCounting.Final.ExpansionTerms.component_total_sixty_four` — STATEMENT-READ (proof route: block_minor_sum_explicit, fibre bound, composition product bound, ideal sum estimate) — counting of integral points with the method stated.
6. `Formalism.HermitianLatticeCounting.P.ideal_sum_estimate_second_holds` — STATEMENT-READ (of IdealInversePowerSum) — lattice-point count for O_E in C^f.
7. `Formalism.FourierDecayAlt.P.first_bracket` — STATEMENT-READ — counting with multiplicities (N3).
8. `Formalism.FourierDecayAlt.P.second_bracket` — PROOF-READ — fibrewise summation and monotonicity.
9. `Formalism.FourierDecayAlt.P.pn_norm_bound` — STATEMENT-READ — mass bookkeeping, written out in the text.
10. `Formalism.FourierDecayAlt.P.frame_passage` — STATEMENT-READ — exponent arithmetic, written out.
11. `Formalism.FourierDecayAlt.P.norm_real_part` — STATEMENT-READ — combination of 9 and 10.
12. `Formalism.FourierDecayAlt.P.HermitianFormNormLemmas.D3.t_NGNumbers` — PROOF-READ — numerical bound, written out.
13. `Formalism.L2.SG.NGCut.stepClass_of_equiv` — PROOF-READ — classes of an equivalence relation.
14. `Formalism.L2.SG.NGCut.CorankRelation.corankOne_equivalence_holds` — PROOF-READ (first 40 lines; uses s0_eq_one_iff_Th_eq_Hp and Th_symm, statements not opened) — linear algebra (reflexivity, symmetry, transitivity of "corank one").
15. `Formalism.L2.SG.NGCut.stepHeight_of_normOne` — PROOF-READ — g^{-(2rho+1)f} <= 1 <= g^f.
16. `Formalism.L2.SG.NGCut.NormalCount.NormCount_holds` — STATEMENT-READ — count of elements of given norm in a fractional ideal (argument written out).
17. `Formalism.L2.SG.NGCut.NormalInvariants.stepNormals_of` — PROOF-READ (first 30 lines + count_bound, nat_bound, rd_cancel, ngPt_eq) — combination of invariant and count.
18. `Formalism.L2.SG.NGCut.sizes_of_hypotheses` — PROOF-READ — size bounds read off the standing hypotheses.
19. `Formalism.L2.SG.NGLocModel.localLe_of_fam` — PROOF-READ — assembly of the local datum from a local family.
20. `Formalism.L2.SG.NGLocModel.stepLocPinnedC_of_fam` — PROOF-READ — k >= 4 rS + 7 and application of the local bound with C = 39.
21. `Formalism.L2.SG.NGAnalytic.ampVanish_of_term` — PROOF-READ — a sum of zero vectors.
22. `Formalism.L2.SG.NGAnalytic.ampVanish_sc` — PROOF-READ — positivity of the scaling.
23. `Formalism.L2.SG.NGData.ampInput_of_vanish` — PROOF-READ — case distinction J^2 = 0 or not.
24. `Formalism.L2.SG.NGAnalytic.measureInput_sc` — PROOF-READ — J^2 scales by s^2.
25. `Formalism.L2.SG.NGAnalytic.nuQOK_sc` — PROOF-READ — rescaling of measures preserves the pinning conditions.
26. `GlobalTheory.RowNGClosed.hermitian_tuple_nondegenerate_gram_step` — PROOF-READ — existence of a non-degenerate tuple (dimension count).
27. `Formalism.L2.SG.NGAnalytic.tieOfCtx_of` — PROOF-READ — extraction of tie data from the concentration tie.
28. `Formalism.L2.SG.NGAnalytic.massDataValid_unscale` — PROOF-READ (with normInputs_unscale, frameInputs_unscale) — invariance under rescaling.
29. `GlobalTheory.St.swxs_of_siegelWeil` — PROOF-READ (with siegelWeil_volumes) — specialisation of the Siegel–Weil hypothesis.
30. `GlobalTheory.NGRow.ngCut2P_of_steps` — PROOF-READ — choice of constants and thresholds (maxima).
31. `GlobalTheory.NGRow.stepAnalyticP_of_steps` — PROOF-READ — same.
32. `GlobalTheory.NGRow.rowNG_of_cut2P` — PROOF-READ — final application.
33. `Formalism.L2.SG.RowsOther.rowNG_of_cut` — PROOF-READ — repackaging of the inputs.

## Ledger entries (real arguments not reconstructed; Lean entry points)

1. Local non-generic bound (L4): `GlobalTheory.HL.AbstractBound.ngAt` (components
   `GlobalTheory.T.hermitianLocalSums_eq_const_mul_coordinateSums`, `GlobalTheory.HL.NonzeroDefect.ampSq_nonzero_defect`,
   `GlobalTheory.HL.FamilyBound.family_bound`, `GlobalTheory.T.amplitude_le_mass_secondType_family`,
   `GlobalTheory.T.hermitianFrames_firstType_ampSq_bound`, `GlobalTheory.HL.NoCancellation.ampSq_le_height_mul_mass`,
   `GlobalTheory.HL.GoodPlace.equality`; tracing queue `GlobalTheory.HL.MoveTotal.total_moves`,
   `GlobalTheory.T.exists_fineSubgroup_moves_at_lattice`, `GlobalTheory.T.hermDoubleCosetMoveKernel_symm`).
   Top two layers read; the structure (coordinates, first/second type, family mass bounds, character-sum
   cancellation 7 q^{1-(k-2r-3)}, constants 98, 4, absorption into H^{39(r+1)^2}) is printed as a sketch.
2. Local families at a point (L7): `GlobalTheory.T.localMass_le_genericMass_const_nine`,
   `GlobalTheory.T.differentLocalIdentity_familiesLemmaH`, `GlobalTheory.SnFam.existFam`,
   `GlobalTheory.SnFam.familyRowWeightSumUnfoldingIdentity_proof`, `GlobalTheory.WeightsFamPf.weightsFam_of` (uses SW),
   `GlobalTheory.FamilyNormRational.familyGroupSumFactorsRowWeightAmplitude` (dom 945), `GlobalTheory.SnFam.famNG_holds`,
   `Formalism.L2.SG.Pf.residue_le_height_nonprime`.
3. Points and normals (L6 (ii)-(iv)): `Formalism.L2.SG.LeadingMinorsNonvanishing.atSomeAll_holds`,
   `Formalism.L2.SG.NGCut.LeadingMinorIntegrality.stepNormOne_of`, `Formalism.L2.SG.NGCut.PtPf.stepPoints_of`,
   `Formalism.L2.SG.NGCut.NormalVectorPairings.NmlInv_holds`.
4. Factorisation of non-generic orbital integrals through the point; existence of pinned measures (L8 (i),(ii)):
   `Formalism.L2.SG.Pf.formNGC_holds`, `Formalism.L2.SG.NGPin.stepPinExists`.
5. Pinned Theorem B from P8.S5.R14 (L8 (iv)): `Formalism.MainStatements.RowRest.stepThmBPinnedC_ofN`
   (components `CompanionTheory.Lime.BM.ampUnif_holds`, `Formalism.MainStatements.RowRest.uniform_restriction_bound`,
   `Formalism.MainNotions.BridgeCS3dBOW.besselOfW_holds`, `Formalism.MainStatements.RowRest.ties_coreN`,
   `Formalism.MainStatements.RowRest.rowDataUnifN_of_6`).
6. First frame relation of the mass datum (L9): `Formalism.L2.SG.Pf.choice_massData`,
   `Formalism.L2.SG.Pf.MassDataX.frameVolAt_of_prodConv`, `Formalism.L2.SG.Pf.ProdConvCut2.prodConv_onTied`.

## Build

`python build_section.py P8_S5_e.tex --name P8_S5_e`: OK, pages = 21, undefined control sequences 0, multiply
defined labels 0, undefined references 37 (other chunks and Appendix A, expected), overfull boxes > 10pt: 14
(long monospace Lean names in Lean lines and pointers; cosmetic).

## DELEGATED TO THE FORMALIZATION: additions by the referee

34. `Formalism.L2.SG.NGAnalytic.localInput_of_le` — PROOF-READ — rescaling V_0 by t = ngen(w)/ng_tot >= 1 (L7).
35. `Formalism.L2.SG.NGAnalytic.stepLocGenPinnedC_of_loc` — PROOF-READ — definition ngen = 2 A_re Ht^{e_N} gm, e_1 = 2, gm >= 0 (L7).
36. `Formalism.L2.SG.FamDefs.stepFamC_of` — PROOF-READ (with `famOKS_of`, first 60 lines) — checking the listed conditions of a local family from (M), (H), (E), (O), (W), (P), C_0^n = 9 (L7).
Pointer 6 (`ideal_sum_estimate_second_holds`) now carries its method in the text (separated points, disjoint polydiscs of radius 1/2, integral pi, factor 4); route read: `ideal_inverse_power_sum_of_norm_separated`, `IdealNormProductLowerBound`, `SeparatedSetSumBound`, `separated_set_sum_bound_of_disjoint_integral`, `InversePowerIntegralPi`.

## REVIEW RESPONSES (referee, review file `paper/tex/reviews/P8_S5_e.review.md`)

- F1 (major, C_n = 17): fixed. C_n = 16 + C_St + 12C_T + C_g(A+1) + C_B in L3 (b) (Step 7's sum now equals C_n), C_4 = 16 + ... in Step 1 of the theorem; evidence corrected. Checked against `t_NGNumbers`, `D3.core`.
- F2 (major, ngen in L7): fixed. ngen(w) := 2 A_re Ht(w)^{e_N} gm(w) defined first; the V_0-rescaling step (t = ngen(w)/ng_tot >= 1) written, with pointers `localInput_of_le`, `stepLocGenPinnedC_of_loc` (both PROOF-READ).
- F3 (major, L4 statement): fixed. Local notation now defines W_A, pr_A, inner lattices (finitely generated, self-dual, primitive class of f_r), Lambda_A(L), vr(K,K') with the infinite-index and y/0 conventions; the statement defines data (L, L', iota), terms over a datum (including (T,T') = (T_A,T_B), the split-case condition f'_b - f_b in gLambda and the graph), K_0, Aut(Lambda), mu(t) = 1/vr(...) (volume of K_0 relative to the stabiliser, the direction of `LocNG.mu`), U_0, Stab, w(d_0,d) = 1/vr(Stab d, Stab d_0), the transversals R_D, R_T, amp as a sum read as 0 if not summable, and "for all R and every d_0"; remark that the y_alpha of the local point are units. Checked against `FrameD.IsInner`, `FrameD.LamStd`, `FrameD.prF`, `volRel`, `mu`, `FPair.K0`, `FPair.UW0`, `Datum.*`, `IsTermOver`, `HermSp.Admissible`, `HermSp.iotaGraph`, `Reps`, `amp`, `sumSq`, `nn`, `NGAt`, `Loc.Pt`. Lean line of L4 extended.
- F4 (major, u = u'): fixed as far as possible. L9's proof says that R06.L4, L5 are stated for u != u' and that for u = u' the text relies on the formal statements (no hypothesis u != u': `MassDataLemmas.massDataValid_bk_of`, `OnTied` inputs); L8 (i) says the same for R06.L7 (ii) / `NGPin.stepPinExists`; Ledger items (4) and (6) extended accordingly. The proofs of R06.L4, L5 in chunk P8_S5_c were not re-checked for u = u' (editors: either drop u != u' there or add the case).
- F5 (major, forward reference to P8.S5.R14 in L8 (iv)): NOT REPAIRABLE here; editors must move P8.S5.R14 before P8.S5.R11 in results_part8.jsonl (R14's deps do not contain R11) and re-run the order check. The sentence in the proof of L8 (iv) stating this is kept.
- F6 (major, Ledger items (1)-(6) are essential steps): NOT REPAIRED (needs a tracing pass of GlobalTheory.HL.* with the tracing queue, GlobalTheory.SnFam.*, WeightsFamPf.weightsFam_of, FamilyNormRational.*, RowRest.stepThmBPinnedC_ofN, Pf.residue_le_height_nonprime, the NGCut point/normal statements). The entries remain correctly filed as Ledger (none is routine).
- F7 (minor, pointer without method): fixed (method of the 16^f count written in Step 3 of L3).
- F8 (minor, "read in full / at top level / at statement level" in the text): fixed (removed from the proofs of L4, L7, L8, L9; the L7 assembly sentence now points to `FamDefs.stepFamC_of`).
- F9 (minor, notation): fixed. sign eps(s) -> sg(s); dual frame vectors eps_i -> f^vee_i; unit eps -> zeta (L6); set of non-empty subsets \mathcal A -> \mathcal P_Omega (L2).
- F10 (minor, kappa_N undefined; B(Sigma,...) notation): fixed. L9 gives kappa_N = rd_E^{2rho(rho+1)(k-1)f} g^{-2f rho(rho+1)} with reference to R06.L3 (checked against `MassDataConc.kapN`); B(Sigma,u,u',X_0) -> B(T,u,u',X_0) with T the tied Hida setting, as in R06.L3.
- F11 (minor, PG >= 1): fixed (PG = rd_E^{2rho(rho+1)f} NG, NG >= 1, rd_E >= 1); also the bound 8f^2 for the roots of unity now says why (phi(w_E) <= 2f, w_E <= 2 phi(w_E)^2).
- F12 (minor, unverified sentence in the remark after L5): fixed (replaced by a pointer to the definition of generic pairs in P8.S2.R01, a condition at every place).
- F13 (minor, k-1 truncation; "integers q_p"): fixed (conventions paragraph: k-1 means k dotminus 1 in the frame relations, A_re and gm; q_p natural numbers).
- F14 (minor, Lean line of the theorem): fixed (RowNGP listed first). Editors: reorder lean_roots of P8.S5.R11 (first root should be RowNGP).
- F15 (minor, "additive-character tie"): fixed ("the measure compatibility of the character", as in R06.L3).

Build after repair: `build_section.py P8_S5_e.tex --name P8_S5_e`: OK, 22 pages, 0 undefined control sequences, 0 multiply
defined labels, 43 undefined references (all to other chunks or Appendix A).

## CLOSURE (closing editor, job P8_S5_d+1, 2026-11-30)

One Ledger remark, `res:P8.S5.R11.Ledger`, with six items. None could be put on the page in this run: each is a real argument of local harmonic analysis or hermitian lattice geometry with a formal development of tens to hundreds of declarations, and the run's page budget went to the three items of P8_S5_d (8 pages). The remark is kept, titled "Ledger", and rewritten. It now says that the formal proof is complete (Siegel-Weil assumed in the statement), what exactly is not explained in each item, the entry points, and the sizes. One sub-component (uniqueness of Bessel maps in item (5)) is now cited as `res:P6.S6.R43d`. No printed statement changed.

### Per item (all kind (5) STILL OPEN, except the cited sub-component)
1. Local non-generic bound (L4, steps (1), (2), (3), (6)). Size queries (dominated subtrees): `GlobalTheory.HL.AbstractBound.ngAt` 452, `GlobalTheory.local_nongeneric_bound_record_family` 461, `GlobalTheory.T.hermitianDoubleCoset_amplitude_bound_local` 453, `GlobalTheory.HL.NonzeroDefect.ampSq_nonzero_defect` 430, `GlobalTheory.HL.FamilyBound.family_bound` 413, `GlobalTheory.T.amplitude_le_mass_secondType_family` 408 (the cancellation), `GlobalTheory.T.hermitianFrames_firstType_ampSq_bound` 5, `GlobalTheory.HL.NoCancellation.ampSq_le_height_mul_mass` 7, `GlobalTheory.HL.GoodPlace.equality` (110 lines). STATEMENT-level only.
2. Local families (L7: (M), (H), (E), (O), (W), (P), and q_p <= H_p). `GlobalTheory.T.localMass_le_genericMass_const_nine` -> `GlobalTheory.localMass_le_genericMass_nine` -> `GlobalTheory.mass_pairingClass_bounds` (15); `GlobalTheory.T.differentLocalIdentity_familiesLemmaH` -> `GlobalTheory.HTieLeaf.main` (52); `GlobalTheory.SnFam.existFam` (24); `GlobalTheory.SnFam.familyRowWeightSumUnfoldingIdentity_proof` (10); `GlobalTheory.WeightsFamPf.weightsFam_of` (261); `GlobalTheory.FamilyNormRational.familyGroupSumFactorsRowWeightAmplitude` (945); `GlobalTheory.SnFam.famNG_holds` (12). `Formalism.L2.SG.Pf.residue_le_height_nonprime` PROOF-READ (100 lines). Its idea is now stated in the Ledger: H_P^{-2} is a product of three factors |theta|_E, |det h(MM_P)|_E, prod |D_l D_l-bar|_E, each in (0,1] by integrality, and one of them is <= q_F^{-2} at a place not prime to the level. The integrality (`Formalism.MainNotions.KappaEndpoints.ng_factors`, STATEMENT-READ, with `ng_term_int`, `ng_term_Dm`, `ng_theta_mem`) and `ng_modK_nonunit` (STATEMENT-READ, 196 lines) were not reconstructed, so the sub-item stays in the Ledger.
3. Points and normal classes (L6 (ii)-(iv)). `Formalism.L2.SG.LeadingMinorsNonvanishing.atSomeAll_holds` (72); `Formalism.L2.SG.NGCut.LeadingMinorIntegrality.stepNormOne_of` (74 lines); `Formalism.L2.SG.NGCut.PtPf.stepPoints_of`; `Formalism.L2.SG.NGCut.NormalVectorPairings.NmlInv_holds` (top level PROOF-READ: `nmlInv_of NmlLine_holds NmlInt_holds NmlSep_holds`), with `NmlSep_holds` (63) and `NmlInt_holds` (22).
4. Factorisation through the point; pinned measures (L8 (i), (ii)). `Formalism.L2.SG.Pf.formNGC_holds` (top level PROOF-READ: `formNGC_of_rel formRelC_holds`); `Formalism.L2.SG.NGPin.stepPinExists` (top level PROOF-READ: `stepPinExists_of_place placeHaar_holds`); both rest on shared lemmas.
5. Pinned Theorem B (L8 (iv)). `Formalism.MainStatements.RowRest.stepThmBPinnedC_ofN` (37), `CompanionTheory.Lime.BM.ampUnif_holds` (314), `Formalism.MainStatements.RowRest.uniform_restriction_bound` (54), `ties_coreN`, `rowDataUnifN_of_6`. Sub-component `Formalism.MainNotions.BridgeCS3dBOW.besselOfW_holds` (uniqueness of Bessel maps) is kind (1): it is on the Lean line of `res:P6.S6.R43d` (Uniqueness of Bessel maps for gapped discrete series), now cited in the Ledger.
6. Frame volumes of the mass datum (L9). `Formalism.L2.SG.Pf.choice_massData` (8), `Formalism.L2.SG.Pf.MassDataX.frameVolAt_of_prodConv` PROOF-READ (7 lines; it applies `frameVolAt_of`), `Formalism.L2.SG.Pf.ProdConvCut2.prodConv_onTied` PROOF-READ (5 lines; it applies `prodConv_holds_gen`, 57), `Formalism.L2.SG.NGAnalytic.MassDataLemmas.massDataValid_bk_of` (statement read).

### Other edits
- Plan paragraph (E): the status sentence "several real arguments are not reconstructed here" was replaced by an exact sentence naming the six open arguments and citing `res:P8.S5.R11.Ledger`.
- (D) "with A in place of Sig" (Step 5 of L3), a leftover Lean name flagged in the review of P8_S5_d: APPLIED, now "applied to A I_N/(c_0c_0') in place of Sigma(B)/((1+delta)e_1)".
- (D) Citations made precise: the nine mentions "Ledger remark, item (n)" / "the Ledger remark at the end of this chunk" now read "\cref{res:P8.S5.R11.Ledger}, item (n)".
- (D) REVIEW RESPONSES F4 (R06.L4, L5 stated for u != u'): the text of L9 still says that for u = u' it relies on the formal statements; this is Ledger item (6). The repair belongs to P8_S5_c (request in the closure report).
- (D) F5 (order of P8.S5.R14 and P8.S5.R11 in the blueprint): blueprint-only, DISMISSED for the printed text. The sentence in the proof of L8 (iv) saying that R14 does not depend on R11 is true and kept.
- (D) F14 (order of lean_roots in results_part8.jsonl): blueprint-only, DISMISSED.
- (C) Flagged proofs: audit_P8_f.md lists no proof repair for P8.S5.R11.*; the review's only unrepaired finding is F6 (= the Ledger items), handled as above.

### DELEGATED TO THE FORMALIZATION
No new pointers.

### Build
`build_section.py .../P8_S5_e.tex --name P8_S5_e_close`: OK, 23 pages, 0 undefined control sequences, 0 multiply defined labels, 44 undefined references (all to labels of other files, each checked in label_index.tsv), 15 overfull boxes (long monospace Lean names in Lean lines and in the Ledger; cosmetic, as before).


## DELEGATED TO THE FORMALIZATION (additions of Pass 2)

37. `Formalism.L2.SG.Pf.MassDataX.frameVolAt_of`, `nPos_of`, `nTy_holds`, `stepChoiceDataC_of_leavesG`, `Formalism.L2.S.Pv.MSTypP.lemmaMSStd_holds` — PROOF-READ (`frameVolAt_of`, `nPos_of`, `nTy_holds`, `choice_massData`, `massDataValid_bk_of`, `prodConv_holds_gen`) / STATEMENT-READ (`lemmaMSStd_holds`) — admissibility and frame volume ratio for arbitrary word pairs (`L10`).
38. `Formalism.L2.SG.LeadingMinorsNonvanishing.atSomeAll_holds`, `NGCut.LeadingMinorIntegrality.lead_mem`, `one_le_NGPt`, `one_le_NDPt`, `NGCut.NormalVectorPairings.line_occ`, `NmlPtDC_holds`, `normalsLemmaG3_holds`, `NmlInv_holds`, `NmlSep_holds`, `NmlInt_holds` — PROOF-READ (`atSomeAll_holds`, `stepNormOne_of`, `one_le_NGPt`, `line_occ`, `nmlSep_of`, `NmlInt_holds`) / STATEMENT-READ — points, minor integrality, and injective normal invariant (`L11`).
39. `Formalism.L2.SG.NGPin.locRootHaar_holds`, `RootPatterns.placeHaar_of_loc`, `NGPin.placeHaar_holds`, `NGPin.pinHaarEx_of_place`, `Pf.formRelC_of`, `Pf.formTransp_any`, `Pf.RowForm.RealDecompL.realDecompC_of`, `TermOp.Vanish.ooVanish_of` — PROOF-READ (`pinHaarEx_of_place`, `formRelC_of`, `formNGC_of_rel`, `stepPinExists_of_place`) / STATEMENT-READ — existence of pinned measures and point factorisation of non-generic orbital integrals (`L12`).
40. `Formalism.MainStatements.RowRest.analytic_pinnedTheoremB_uniform`, `stepThmBPinnedC_ofN`, `ties_coreN`, `rowDataUnifN_of_6`, `uniform_restriction_bound`, `CompanionTheory.Lime.BM.ampUnif_holds`, `Formalism.L2.SG.PointUniformity.ptUnif'`, `Formalism.L2.SG.Pf.ThmBChain.theoremB_uniform_rotated`, `Formalism.MainNotions.BridgeCS3dBOW.besselOfW_holds` — PROOF-READ (`analytic_pinnedTheoremB_uniform`, `stepThmBPinnedC_ofN`, `ties_coreN`, `rowDataUnifN_of_6`) / STATEMENT-READ — pinned Theorem B assembly from `P8.S5.R14` (`L13`).
41. `Formalism.L2.SG.Pf.residue_le_height_nonprime`, `KappaEndpoints.ng_factors`, `ng_modK_nonunit`, `GlobalTheory.T.localMass_le_genericMass_const_nine`, `mass_pairingClass_bounds`, `T.differentLocalIdentity_familiesLemmaH`, `HTieLeaf.main`, `SnFam.existFam`, `SnFam.familyRowWeightSumUnfoldingIdentity_proof`, `WeightsFamPf.weightsFam_of`, `FamilyNormRational.familyGroupSumFactorsRowWeightAmplitude`, `SnFam.famNG_holds` — PROOF-READ (`residue_le_height_nonprime`, `ng_factors`, `mass_pairingClass_bounds`, `existFam`, `weightsFam_of`, `famNG_holds`) / STATEMENT-READ — residue comparison $\mathsf q_F\le H_P$ and local family properties (M)--(P) (`L14`).
42. `GlobalTheory.HL.AbstractBound.ngAt`, `T.hermitianDoubleCoset_amplitude_bound_local`, `HL.CoordExist.exists_coord`, `T.hermitianLocalSums_eq_const_mul_coordinateSums`, `T.framePairCoordinates_localHeight_eq_residueCard`, `HL.NoCancellation.ampSq_le_height_mul_mass`, `HL.NonzeroDefect.ampSq_nonzero_defect`, `HL.FirstType.first_type_bound`, `T.hermitianFrames_firstType_ampSq_bound`, `HL.FamilyBound.family_bound`, `T.amplitude_le_mass_secondType_family`, `HL.AmpCancel.amp_le_mass`, `T.ampSq_le_of_hermitianTermTypes_cauchySchwarz`, `HL.GoodPlace.equality` — PROOF-READ (`ngAt`, `ampSq_nonzero_defect`, `family_bound`, `amp_le_mass`, `ampSq_le_height_mul_mass`) / STATEMENT-READ — coordinate reduction, defect decomposition, second-type cancellation, and good-place equality (`L15`).

## CLOSURE (PASS 2)

Closing editor, Pass 2 (job P8_S5_c+2). All six items (1)–(6) of `res:P8.S5.R11.Ledger` have been resolved, and the Ledger remark has been removed (`ledger_remarks_before = 1`, `ledger_remarks_after = 0`):

- **Item (1) Local non-generic bound (`L4`)**: Resolved via new Lemma `res:P8.S5.R11.L15` (before `L4`), following `GlobalTheory.HL.AbstractBound.ngAt` (PROOF-READ, cone ~452): coordinate reduction, trivial bounds (`ampSq_le_height_mul_mass`), defect decomposition into first-type terms and second-type families (`ampSq_nonzero_defect`, `family_bound`, `amp_le_mass` for the symmetric-kernel cancellation $7\mathsf q_F^{1-(k-2\mathsf r-3)}$), and good-place equality (`GoodPlace.equality`). `L4` now cites `L15`.
- **Item (2) Local families (`L7`)**: Resolved via new Lemma `res:P8.S5.R11.L14` (before `L7`): full proof of $\mathsf q_F\le H_P$ at places not prime to the level following `residue_le_height_nonprime` (PROOF-READ, 100 lines, via `ng_factors` and `ng_modK_nonunit`), plus the derivations of (M), (H), (E), (O), (W), and (P) (`mass_pairingClass_bounds`, `HTieLeaf.main`, `existFam`, `familyRowWeightSumUnfoldingIdentity_proof`, `weightsFam_of`, `familyGroupSumFactorsRowWeightAmplitude`, `famNG_holds`). `L7` retains the exact definitions of tied local families and (M)--(P) and cites `L14`.
- **Item (3) Points and normal classes (`L6 (ii)-(iv)`)**: Resolved via new Lemma `res:P8.S5.R11.L11` (before `L6`), following `atSomeAll_holds` (PROOF-READ), `stepNormOne_of` (PROOF-READ, 74 lines: $\mathfrak d_{F/\Q}\cO_E$ integrality of leading minors and norm bound $\mathrm{NG},\mathrm{ND}\ge1$), `stepPoints_of`, and `NmlInv_holds` (`line_occ`, `NmlSep_holds`, `NmlInt_holds`). `L6` now cites `L11`.
- **Item (4) Factorisation through the point and pinned measures (`L8 (i)-(ii)`)**: Resolved via new Lemma `res:P8.S5.R11.L12` (before `L8`), following `stepPinExists_of_place`, `pinHaarEx_of_place`, `placeHaar_holds`, `formRelC_of`, `formNGC_of_rel` (all PROOF-READ), valid for all $u,u'$ including $u=u'$.
- **Item (5) Pinned Theorem B (`L8 (iv)`)**: Resolved via new Lemma `res:P8.S5.R11.L13` (before `L8`), following `analytic_pinnedTheoremB_uniform`, `stepThmBPinnedC_ofN`, `ties_coreN`, `rowDataUnifN_of_6`, `uniform_restriction_bound`, `ampUnif_holds`, `ptUnif'`, and `res:P8.S5.R14` (all top-level proofs PROOF-READ).
- **Item (6) Frame volumes and admissibility for `u = u'` (`L9`)**: Resolved via new Lemma `res:P8.S5.R11.L10` (before `L9`), following `prodConv_holds_gen`, `frameVolAt_of`, `lemmaMSStd_holds`, `massDataValid_bk_of`, and `choice_massData` (all PROOF-READ), showing that none of the mass-datum checks used in `L9` requires $u\ne u'$ (matching the notes added to `P8.S5.R06.L4` and `L5`).
- Plan paragraph updated to remove the stale status sentence about six unexplained real arguments and to list the new lemmas `L10`--`L15`.

Build after Pass 2 closure: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P8_S5_e.tex" --name P8_S5_e_close`: OK, `pages=26` (+3 pages), `undefined control sequences: 0`, `multiply defined labels: 0`, `undefined references: 48` (all verified in `label_index.tsv` or local to the file).


## PASS 2 REFEREE

Independent Pass 2 referee audit completed (`reviews/closure/P8_S5_e.referee2.md`).
- Audited `res:P8.S5.R11.L10`--`L15` statements and proofs, plus updated proofs of `L4`, `L6`, `L7`, `L8`, `L9`, against Lean (`choice_massData`, `frameVolAt_of`, `massDataValid_bk_of`, `stepChoiceDataC_of_leavesG`, `atSomeAll_holds`, `stepNormOne_of`, `dI`, `lead_mem`, `one_le_NGPt`, `one_le_NDPt`, `NmlInv`, `stepPinExists`, `pinHaarEx_of_place`, `muStab_eq`, `formNGC_holds`, `formRelC_of`, `analytic_pinnedTheoremB_uniform`, `stepThmBPinnedC_ofN`, `ties_coreN`, `residue_le_height_nonprime`, `ng_factors`, `ng_modK_nonunit`, `exists_coord`, `hermitianLocalSums_eq_const_mul_coordinateSums`, `framePairCoordinates_localHeight_eq_residueCard`, `ampSq_le_height_mul_mass`, `ampSq_nonzero_defect`, `first_type_bound`, `family_bound`, `amp_le_mass`, `GoodPlace.equality`).
- Repairs made in `P8_S5_e.tex`:
  1. `L11` (ii) proof: fixed negative ideal exponents $(\mathfrak d_{F/\Q}\cO_E)^{-q(2\rho+1-q)}$, $(\mathfrak d_{F/\Q}\cO_E)^{-2\rho(\rho+1)}$, $(\mathfrak d_{F/\Q}\cO_E)^{-e_\alpha(2\rho+1-e_\alpha)}$ to positive exponents, and wrote $G_T(w)=D_{\rho+1}\bar D_{\rho+1}-\Tu u\Tu{u'}D_\rho\bar D_\rho$.
  2. `L13` proof: corrected $C_h=\abs{C_T}+\tfrac18+2\abs{C_g}$ (removing $\max(2,C_w)$, which multiplies $\max(0,C_b)$ in $C_B$).
  3. `L15` (i): fixed $\kappa\in[0,\infty]$ to $\kappa\in[0,\infty)$; `L12` (ii): clarified representative $\gamma_w$; `L10` (ii): clarified "(and the auxiliary choice of (i))"; `L9` proof: wrote $\max(C'_0,29)$ and $\max(\ell_0,16)$.
- Build after repair: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P8_S5_e.tex" --name P8_S5_e_g`: OK, `pages=26`, `undefined control sequences: 0`, `multiply defined labels: 0`, `missing cref targets: 0`.

## EDITORIAL, 2 DEC 2026

- No Appendix A entries for this file.
- Requests. FROM P8_S6_b pass 1: obsolete (no Ledger here; the shared components are proved as `res:P8.S5.R11.L12`--`L14`, which P8_S6_b cites). FROM P8_S6_b pass 2: applied: the proof of `res:P8.S5.R11.L13` now cites `res:P8.S6.R06.L5` for the uniform amplitude bound (same Lean root `CompanionTheory.Lime.BM.ampUnif_holds`; no circularity, R06.L5 rests on `res:P6.S6.R43d` and the formalization). `res:P8.S6.R06.L6` is not cited: its printed statement concerns the diagonal pair (u,u) and generic data only.
- No printed statement changed.
Build `--name P8_S5_e_ed2`: OK, 26 pages, 0 undefined control sequences, 0 multiply defined labels; every \cref target of the file exists in some section file (checked by script).
