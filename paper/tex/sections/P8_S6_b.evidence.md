# P8_S6_b — evidence file (Part VIII, section 6, chunk 2 of 4)

Unit: `P8.S6.R06` (Diagonal main row ("Theorem B", global form) and the diagonal bound). Tag `[Origin F | Mode prove | Evidence PR | Ready C]`.
Output: `E:/Riemann Hypothesis/paper/tex/sections/P8_S6_b.tex`.
Printed results: `res:P8.S6.R06.L1` (lemma: generic row bound from point data), `res:P8.S6.R06.L2` (lemma: normalisation),
`res:P8.S6.R06` (theorem, parts (a), (b)), Ledger remark `rem:P8.S6.R06.ledger`.
Census entry read: `audit_C10#C10-R38` (and C10-R24 to R37 for context: R34 = P8.S5.R11, R35 = P8.S5.R18, R26 = P8.S3.R01).

## Lean declarations read

PROOF-READ (text follows the proof body):
- `GlobalTheory.rowMainEqP_of_siegelWeil` (first root): `SiegelWeilUnitaryConvergent → RowMainEqP`, via
  `GlobalTheory.rowMainEqP_of_siegelWeil_of_stepChoice` applied to `GlobalTheory.St.stepChoiceDataC_of_siegelWeil_inInfinity h (realObj_inInfinityX_jsz uniqGap_holds ...)` and `bDat_theoremB_global`.
- `GlobalTheory.rowMainEqP_of_siegelWeil_of_stepChoice`, `GlobalTheory.T.equalWordGenericBound_of_normalisedSteps`,
  `GlobalTheory.SnPos.rowMainEqP_of_pinned`, `GlobalTheory.T.equalWordGenericBound_of_cutBound_positive`,
  `GlobalTheory.SnPos.rowMainEqP_of_cut`, `GlobalTheory.T.generic_height_bound_of_local_estimates`,
  `GlobalTheory.SnPos.genCutP_of_steps`, `GlobalTheory.T.analyticGenericBound_of_choiceStep_positive`,
  `GlobalTheory.T.analyticConstantGenericBound_of_normalisedSteps`, `GlobalTheory.SnPos.stepAnalyticCGP_of_steps`,
  `GlobalTheory.T.equalWords_nonGeneric_estimates_chain`, `GlobalTheory.closed_steps_equal_words`,
  `GlobalTheory.T.genericFamilyStep_of_siegelWeil`, `GlobalTheory.T.normalCount_genericRow` (assembly level: which step
  supplies which input).
- `Formalism.L2.SG.Pf.MainEqCut.rowGenAbstract_of` (= L1), `Formalism.L2.SG.Pf.MainEqCut.rowGenJoint_of` (= L1 + L2 +
  numerics, Step 3 of (a)), `genT`, `genT_ngSet`, `genT_one`, `genT_pairSum`, `step1G`, `sum_prodG`,
  `meanAmplitudeGeneric_holds` (Step 2 of (a)), `sqrt_add_sq_le`, `forty_le_exp`, `pg_le`.
- `Formalism.L2.SG.Pf.MainEqSteps.classInputG_of`, `ampInputG_of_vanish`, `stepHeightG_of_normOne`, `g_ge_three`.
- `Formalism.FourierDecayAlt.P.HermitianFormNormLemmas.A.t_NormOfLemmas`, `A.t_NormRe`, `A.t_FramePassage` (L2),
  `B.finish`, `D1.t_FirstBracket`, `D1.t_ExponentSum`, `D3.t_NGNumbers` (top level: explicit `Cn`).
- `Formalism.FourierDecayAlt.P.norm_chain`, `NormChainLemmas.nGChain`, `NormChainLemmas.exactCores`, the `Final.pn_*`
  wrappers and the one-line `P.*` aliases in `UnipotentBlockMeasure.lean:1115-1151`.
- (b): `Formalism.L2.SG.RowsPos.diagonal_positive_final`, `Formalism.L2.SG.RowsPos.diagLP_of_rows`,
  `Formalism.L2.SG.RowsOther.diag_of_abstract`, `noId`, `noId_idSet`, `noId_idZero`, `nonIdentity_K0`,
  `Formalism.L2.SG.Pf.diagNumC_holds`, `Formalism.L2.SG.Pf.diagNumC_of`, `Formalism.L2.SG.Pf.typedCountC_of`,
  `Formalism.L2.SG.Pf.typedCountC_holds`, `Formalism.L2.SG.RowsConc.dd_nonneg`,
  `Formalism.L2.SG.RowsConc.normExpSatTied_holds` (assembly only), `Formalism.L2.SG.KappaOffDiagonal.corankPosC_holds`,
  `Formalism.L2.SG.RowsConc.idOneC_holds` (assembly only), `Formalism.L2.SG.Closed.TermsGGBound_holds` (assembly only).
- `Formalism.MainStatements.RowRest.bDat_theoremB_global`, `Formalism.MainStatements.RowRest.stepThmBG_ofN` (body read;
  its inputs not reconstructed: Ledger item (2)).
- `Formalism.HermitianLatticeCounting.P.block_minor_sum_pow_sixty_four`,
  `...P.blockMinorSumPowSixtyFour_of_blockMinorSumExplicit` (the 64 bound from the explicit bound).

STATEMENT-READ (definitions unfolded for the statement pass, or statements of inputs):
- `Formalism.L2.SG.RowsPos.RowMainEqP`, `GlobalTheory.SnPos.RowMainEqP` (textually identical duplicate),
  `Formalism.L2.SG.RowsPos.DiagLP`, `RowNGP`, `Formalism.L2.SG.RowsOther.DiagRow`, `IdOne`,
  `Formalism.L2.SG.RowsConc.{duC, DstC, ddC, oneC, PgC, mR, epsL, epsNG, gamB, TFrameAt, ConcTie, DiagNumC,
  NormExpSatTied, CorankPosC, IdOneC, ptPN, NGPt, NDPt, nPt, HPt, GPt, DlastPt, DrPt, endMin, endIdx, toPts}`,
  `Formalism.L2.SG.NGData.{nmlOf, NuC, J2of}`, `Formalism.L2.SG.Pf.MainEqCut.{clsG, grpGC, a2GC, NOfG, ampGen,
  weightedGenericAmplitudeSq, ZAt, MeanAmpGen, LocalInputG, GenInputs, RowGenAbstract, RowGenJoint, GenCutC,
  TypedCountC}`, `Formalism.L2.SG.Pf.MainEqSteps.{ScalEquivOn, AmpVanishG, StepClassG, StepNormalsG, StepPointsG,
  StepHeightG, StepNormOneG, StepAnalyticG}`, `GlobalTheory.SnPos.StepAnalyticGP`,
  `Formalism.L2.SG.NGAnalytic.{StepChoiceConstantsC, TieOfCtx}`, `Formalism.L2.SG.NGCut.{Ctx, MassDataAdmissible}`,
  `Formalism.L2.SG.Pf.BDat.StepThmBG`.
- `Formalism.FourierDecayAlt.PN` (all of `StatementPN.lean`, lines 1-375): `NormInputs`, `NormBound`, `abelian₂`,
  `FrameInputs`, `FramePassage`, `NormRe`, `LocalNG` and its `ampNG, a2, Htot, ngenTot, Basic, NGAt, MassRatioAt,
  Unfold`, `e7`, `MeanAmpJoint`, `ClassSquaresSum`, `ClassCS`, `FirstBracket`, `SecondBracket`, `Pts`, `NGData`, `grp`,
  `Occ`, `IsPt`, `ClassInput`, `AmpInput`, `NormalsInput`, `PointsInput`, `LocalInput`, `MeasureInput`, `eN`,
  `GenMassInput`, `HeightInput`, `PointSumInput`, `ExactCores`, `RowFromClasses`, `RowNGAbstract`, `ExponentSum`,
  `NGSizes`, `NGNumbers`, `NGInputs`, `NGChain`, `RowNGJoint`, `PairBoundFromLocalNG`.
- `Formalism.HermitianLatticeCounting.ExpansionTerms.{ParitySign, IndexedMinorEntry, blockMinorWeight,
  BlockEndMinorsIntegral, BlockMinorSumPowSixtyFour, BlockMinorSumExplicit}`.
- `Formalism.MainNotions.S.Cnt.{Hyp, Hyp0, Stand}`, `Formalism.MainNotions.S.{vand, uS, lamS, Tr}`,
  `Formalism.MainNotions.S.Bridge.kaS`, `Formalism.BasicNotions.Host.{v, ka}`,
  `Formalism.MainNotions.NonGenericAndKTwoTheorems.{KTwoParameterConditions, KTwoHypotheses}`,
  `Formalism.HermitianLatticesTheory.IsCMUnram`, `Formalism.BasicNotions.Ties` (fields), `Formalism.L2.SG.Full.Full`
  (fields), `Formalism.L2.SG.Full.Full.tO`, `Formalism.L2.SG.PairVal.ptOf`, `Formalism.L2.SG.TermDef.{Term.atPt, AtPt}`,
  `Formalism.MainNotions.S.Point`, `Formalism.FourierDecayAlt.S3.MassData.{unitLevelVolume, InJacMod, AA}`,
  `HeckeCharacterZeroLocus.SiegelWeilU.SiegelWeilUnitaryConvergent`,
  `Formalism.L2.SG.Pf.SatGramLoc.{SplitPrimeLoc, RedCore}`.

## Root check; disagreements between sketch and Lean (Lean followed)
1. First root `GlobalTheory.rowMainEqP_of_siegelWeil` is the statement of part (a) (`RowMainEqP`), but CONDITIONAL on
   `SiegelWeilUnitaryConvergent` (Weil's Siegel formula in the convergent range, Appendix A.5.4). The sketch omits this;
   the printed (a) assumes it (cited as `res:A.5.4`). On the main line it is discharged from the literature record
   (`siegelWeilU_unitary_convergent_of_literature`, P14.S8.R03).
2. `DiagLP` (part (b)) is a Prop with no Siegel–Weil premise; its proof `diagonal_positive_final` takes `RowNGP` and
   `RowMainEqP` as premises, both proved from Siegel–Weil. The printed (b) is stated "under the same assumption".
3. Sketch (a): `γ_B = e^{C_B m^5 f x^ε}-type`: Lean `gamB = exp(CB·mR^5·f·log b)`, mR = 2 r_S + 2 = m, log b = L_x = x^ε.
   Consistent; printed as `γ_B(C_B) = e^{C_B m^5 f log b}`.
4. Sketch (b): `‖K(u,u) − K''(u,u) − 1‖² ≤ Γ d_u²/D^*`: Lean concludes `‖K0 − one‖² ≤ GamP · ddC` (DiagRow). Printed
   as the Lean form, with the equivalent sketch form via K = K_0 + K'' (P8.S2.R01 (b), P8.S2.R05 (b)).
5. Sketch omits all hypotheses: `Ties`, `Cnt.Hyp` (u,u), `KTwoParameterConditions` (only in (b)), `ConcTie`, `AbsConv`,
   `CGam = CG`, and the two loop row bounds `RowBig`, `RowNotScalar` (premises of `DiagLP`, not discharged inside the
   unit; supplied by P8.S5.R18 in the assembly). All printed as (T), (H), (K), (C), (AC) and the loop row hypotheses.
6. Quantifier order printed as in Lean: (a) ∀ (C_g, c_b, C_w, c'_T, C_T, C'_0, C_rat), c_b, c'_T > 0 → ∃ C_B ≥ 0 ∃ C'_*,
   C_{l,*} ∀ C' ≥ C'_*, C_l ≥ C_{l,*} ∀ data; (b) ∃ C_B, C_4 ≥ 0 ∀ C_Γ ≥ max(C_B,C_4)+1 ∃ thresholds (they do not in fact
   depend on C_Γ: `diagLP_of_rows` uses max(C'_1,C'_2,C'_4) with C'_4 = 0 from `diagNumC_of`).
7. In `Cnt.Hyp` for (u,u) the clauses `T'/T ≤ A ∧ T/T' ≤ A` become `1 ≤ C_rat` (T = T_u ≥ 3 by `Stand`); the
   Vandermonde clause is printed literally (`V_u(τ) ≤ C_rat^k V_u(τ)`).
8. Index false-negative (W8): `PN.PairBoundFromLocalNG` and several `PN.*` are marked outside-cone; the diagonal row
   uses `PN.NGChain` components through `rowGenJoint_of`.

## STATEMENT PASS (Ready C)
- `RowMainEqP` / `DiagLP` unfolded: `D7` → point P (P3.S4.R02); `SizeData₂` → size data L (P3.S4.R03), `large₂.CGam` →
  C_Γ of (S21), `(D.mem u).A.GamP` → Γ_u = exp(C_Γ m^5 f L_x) (`large₂.Gam_eq`); `HidaSetting D` + `Full X` → Hida
  setting with completion (reduction data (Y1)-(Y5) of P8.S2 + local models above g: fields `hK, TR, psi_ne, what₂,
  rowsOK, split, cs, colReps, Dt, reps, FN, FN_fund, δ, M, agree, δ_pin`); `Y.tO u u` → orbital system X_{u,u} (O8)
  (`tOf`); `Formalism.BasicNotions.Ties` → (T) "P is tied" (P3.S4.R08a); `Cnt.Hyp` → (H) = Hyp_0 of P8.S4.R07.L3 (d) +
  `Stand` (standing hypotheses of P8.S5.R06.L3 for (u,u)) + the five extra clauses; `KTwoParameterConditions` → (K)
  (all seven clauses; `lamS` = entries v_1..v_{k−1}, −b_1..−b_m of λ(τ), r = k+m−1 entries; `IsCMUnram` → unramified
  CM condition P3.S4.R01a (b)); `ConcTie` → (C) (fields: `LevelSubgroupNormalized`, `NeatKu`, `duC = duS`,
  `DstC = Dstar`, `WuDecay`, `Integrable ph`, ∃ bridge iso and standard character with `MeasTie`, `IsCharAF`,
  `IsStdChar`, `MeasCompatψ`, `LocCompatX`, `LocTied`, and `TFrameAt`: 1 ≤ T_w κ_S^{2r_S}, κ_S = ka/g = (π/𝗏)/g =
  2π/(g rd_E)); `AbsConv` → (AC) = (S1) of P8.S3.R01; `RowMain θ dd` → 𝖲(Π_1^sc(𝔗_gen)) ≤ θ·dd; `RowBig/RowNotScalar`
  → |𝖲|(Π_{≥2}(𝔗_nz)), |𝖲|(Π_1^ns(𝔗_gen)) ≤ ε_L dd; `ddC` → d_u²/D^*(X) with d_u = dim C_u; `oneC` → id of CM(u);
  `epsL`, `epsNG`, `gamB` → ε_L, ε_NG(C_4), γ_B(C_B). No Lean identifier remains in the printed statements.
- L1 unfolds `RowGenAbstract` with `PN.NGData` (classes, points `Pts` = Σ compositions of 𝗋+1 with E-entries, normals,
  `a2, J2loc, jacobianSquareBound, n, NG, ND, Hh, ngen` → am, J, J^♯, N_0, N_G, N_D, H, M), `grp, Occ, IsPt` →
  grp/occurs/occupied, the nine inputs → (G1)-(G9) (`LocalInputG` replaced by its consequence (G5), see route 2),
  `blockMinorWeight` → ω, `BlockEndMinorsIntegral` → integral, `IndexedMinorEntry` with `ParitySign` → m_a.
- L2 unfolds `NormRe` with `NormInputs` = (M1), (M4)-(M13) of P8.S5.R06.L1 (`Pos, InJacMod, InNu, InInfinity,
  InVolumes, InLevelS, InMasses, InColumns, InOrdinary, InTyped, InIndices`), `FrameInputs` = the three frame identities
  (`unitLevelVolume` = λ, `volZZ` = v_Z, `IntC` = I_C), `abelian₂ rd r k f` = rd^{2r(r+1)(k−1)f}, `AA` = 𝖠.

## Route (different but equivalent; recorded)
1. Lean passes through `genT X` (generic and non-generic swapped; s_0 := 1 on scalar corank-one pairs, 2 elsewhere) to
   reuse `PN.RowFromClasses`; the text states L1 directly for generic terms and scalar corank-one pairs (genT_pairSum
   cited as a pointer).
2. In Lean, `LocalInputG` (local data) is a hypothesis of `RowGenAbstract` and `MeanAmpGen` is applied inside it; the
   text puts the consequence (local mean bound) as (G5) of L1 and proves it from the local data in Step 2 of (a), with
   e_* arbitrary in L1 (Lean: e7 C1 C0 r).
3. `rowGenJoint_of` = L1 + L2 (= `NormRe` from `NormBound` and `FramePassage`) + `NGNumbers`; the text gives L2 as a
   lemma and the numerics in Step 3 of (a) with the explicit constant C_B = C_B^{(1)} + C_St + 12 C_T^s + C_g^s(A+1) + 16
   read off `t_NGNumbers` (`2 + CSt + 1 + 12 + 12CT + Cg·A + CB + 1 + Cg`).
4. The mass computation in L2 is written via the identities (i)-(iii) of Step 6 of P8.S5.R07 (same relations), rather
   than via the S3 lemmas `JacobianConstant`, `LocalProduct`, `Columns` used by `t_NormOfLemmas`.

## Results used that are not in the unit's deps
P8.S3.R01.D1 and P8.S3.R01 (abstract pair bound, "R26" of the census); P8.S2.R01 (b), P8.S2.R05 (b), (d); P8.S2.R06 (v),
(vii) and its Ledger `res:P8.S2.R06.Ledger` (norm expansion); P8.S4.R07.L3 (d) (Hyp_0); P8.S5.R06.L1 (mass datum and
(M1)-(M13)), P8.S5.R06.L3 (standing hypotheses, mass datum of a pair of words), P8.S5.R06.L4 (concretely tied, measure
ties); P8.S5.R07 (Step 6 identities); P8.S5.R18 (loop rows, as the source of the loop-row hypotheses of (b));
P3.S4.R01, P3.S4.R01a, P3.S4.R02, P3.S4.R03, P3.S4.R08a; P6.S6.R43a, R43b, R43e; A.5.4.
Deps not cited in the text: P1.S2.R01, P5.S2.R08a, P5.S2.R11, P5.S3.R05, P5.S3.R08, P8.S5.R24, A.4.3, A.8.5 (they enter
only inside the ledgered concrete inputs: mass datum, A' at infinity, Siegel mass formula).

## DELEGATED TO THE FORMALIZATION (kind (c) pointers; 19 in the text)
1. `Formalism.FourierDecayAlt.P.HermitianFormNormLemmas.C.t_ClassSquaresSum` — STATEMENT-READ (dom 3, 60 lines) —
   squared norm of an absolutely summable family regrouped by classes (Fubini).
2. `...HermitianFormNormLemmas.E.t_RowFromClasses` — STATEMENT-READ (dom 1, 50 lines) — pair sum over a class relation
   equals Γ_1 Σ_c ‖class sum‖²; bookkeeping.
3. `Formalism.L2.SG.Pf.MainEqCut.genT_pairSum` — PROOF-READ — relabelling identity of pair sets.
4. `...HermitianFormNormLemmas.C.t_ClassCS` — STATEMENT-READ (dom 2, 45 lines) — weighted Cauchy–Schwarz.
5. `...HermitianFormNormLemmas.D1.t_FirstBracket` — PROOF-READ — grouping by γ and the count bound.
6. `...HermitianFormNormLemmas.D2.t_SecondBracket` — STATEMENT-READ (dom 1, 70 lines) — chain of elementary
   inequalities (written out in Step 4 of L1).
7. `...HermitianFormNormLemmas.A.t_FramePassage` — PROOF-READ — exponent bookkeeping (computation shown).
8. `...HermitianFormNormLemmas.A.t_NormOfLemmas` — PROOF-READ — mass computation (main steps shown in the text).
9. `Formalism.L2.SG.Pf.MainEqSteps.classInputG_of` — PROOF-READ — classes of an equivalence relation.
10. `Formalism.L2.SG.Pf.MainEqSteps.stepHeightG_of_normOne` — PROOF-READ — g^{-(2r+1)f} ≤ g^f.
11. `Formalism.L2.SG.Pf.MainEqCut.meanAmplitudeGeneric_holds` — PROOF-READ — product of sums (computation shown).
12. `...HermitianFormNormLemmas.D1.t_ExponentSum` — PROOF-READ — polynomial inequality in r.
13. `...HermitianFormNormLemmas.D3.t_NGNumbers` — PROOF-READ (top; its `core` lemma STATEMENT-READ) — exponent
    comparison of powers of b.
14. `Formalism.L2.SG.Pf.MainEqCut.rowGenJoint_of` — PROOF-READ — assembly calc (written out in Step 3).
15. `Formalism.L2.SG.RowsOther.nonIdentity_K0` — PROOF-READ — K_0 of the system without identity terms.
16. `Formalism.L2.SG.RowsConc.dd_nonneg` — PROOF-READ — non-negativity of d_u²/D^*.
17. `Formalism.L2.SG.RowsOther.diag_of_abstract` — PROOF-READ — application of P8.S3.R01 (a).
18. `Formalism.L2.SG.Pf.typedCountC_holds` — PROOF-READ (wrapper; `SplitPrimeLoc`, `RedCore` STATEMENT-READ, 17 and 90
    lines) — standard algebraic number theory: f primes of E^+ over a completely split g_i, residue field F_{g_i}.
19. `Formalism.L2.SG.Pf.diagNumC_of` — PROOF-READ — the numerical chain (written out in the text).

## Ledger entries (real arguments not explained in the text; remark `rem:P8.S6.R06.ledger`)
1. Lattice-point bound Σ ω(γ)^{-1} ≤ 64^{f(𝗋+1)} over finite sets of integral points: entry point
   `Formalism.HermitianLatticeCounting.P.block_minor_sum_explicit` (dom 37; `ideal_sum_estimate_second_holds` dom 23).
   Shared with P8.S5.R11 (`hE5` of `RowNGAbstract`); if the writer of P8.S5.R11 proves it, replace by a reference.
2. The concrete inputs (1)-(4) of Step 1 of (a), entry points `GlobalTheory.SnPos.genCutP_of_steps` and
   `GlobalTheory.SnPos.stepAnalyticCGP_of_steps`: `Formalism.L2.SG.Pf.stepClassG_holds` (dom 15),
   `GlobalTheory.stepNormalsG_holds`, `Formalism.L2.SG.Pf.MainEqPoints.stepPointsG_of_leaves`,
   `Formalism.L2.SG.NGCut.LeadingMinorIntegrality.Gen.stepNormOneG_of_leaves`, `Formalism.L2.SG.NGCut.sizes_of_hypotheses`,
   `Formalism.L2.SG.NGAnalytic.tieOfCtx_of`, `GlobalTheory.St.stepChoiceDataC_of_siegelWeil_inInfinity`,
   `Formalism.L2.SG.NGPin.stepPinExists`, `Formalism.L2.SG.Pf.MainEqVanish.stepTermVanishG_of_form`,
   `Formalism.L2.SG.Pf.stepLocGenPinnedG_of_loc`, `Formalism.L2.SG.Pf.stepLocPinnedG_of_fam`,
   `GlobalTheory.local_nongeneric_bound_record_family` (first root of P8.S5.R11), `GlobalTheory.SnFamTop.stepFamG_of_SWXS`,
   and "Theorem B" global form `Formalism.MainStatements.RowRest.bDat_theoremB_global` (a root of this unit) =
   `stepThmBG_ofN` (57 lines) applied to `Formalism.L2.SG.Pf.ThmBChain.theoremB_uniform_rotated`
   (`CompanionTheory.WaveGrid.weighted_bound_rotated_uniform`, P8.S5.R14), `CompanionTheory.Lime.BM.ampUnif_holds`
   (dom 314), `Formalism.L2.SG.PointUniformity.ptUnifG`, `Formalism.MainStatements.RowRest.rowDataUnifN_of_6`
   (`besselOfW_holds`, `uniform_restriction_bound`).
   The statements of the inputs are printed (items (1)-(4) and the point data); their derivations are not.
3. (Not new; recorded elsewhere) the norm expansion (S2) used in (b): `res:P8.S2.R06.Ledger`
   (`Formalism.L2.SG.RowsConc.normExpSatTied_holds`).

INFERRED (marked here, not presented as fact in the text beyond what is stated): the description of `pt 𝔱` as a point
whose cell contains the normalised Gram matrix of a representative flag (from `ptOf`/`AtPt`/`IsInCell`; `IsInCell`,
`ZhatOM`, `ZhatL` not unfolded); `J_ν(γ)` as the squared HS norm of the archimedean orbital operator at a represented
point (from `J2of`; `Jw`, `IsPtRep` not unfolded); "local models at the places above g" for the fields `δ, M, agree,
δ_pin` of `Full`.

## Page count
Harness: `OK P8_S6_b pages=8` (last page about half full; 0 undefined control sequences; 43 undefined references, all to
other chunks; 3 overfull boxes, max 21pt, in a long inline Lean pointer). Planned about 2 pages; above the ~6 page
guideline because the unit carries the whole generic row argument (L1, L2, point data, Theorem B global form) in
addition to the diagonal assembly; the routine layers are delegated and the concrete inputs ledgered.

## REVIEW RESPONSES (referee pass, 2026-11-23; report `E:/Riemann Hypothesis/paper/tex/reviews/P8_S6_b.review.md`)
- F1 (major, Ledger item (2) partly unjustified): fixed. Step 1 of (a) now cites P8.S5.R11.L9 for input (1) (rescaled
  datum B' = Lean `bkU`; same `stepChoiceDataC_of_siegelWeil_inInfinity`, `tieOfCtx_of`), P8.S5.R11.L6 (v) for the
  sizes f, b, rd_E, g, T_u^2 (same `NGCut.sizes_of_hypotheses`), P8.S5.R11.L6 (ii) for the count of normal classes
  (same `NormalCount.NormCount_holds`; only the generic invariant `nmlInvG_of` stays ledgered), P8.S5.R11.L8 (i) for
  the pinned measures (same `NGPin.stepPinExists`) and (iii) for (G6) with c_St = b^{C_St m^3 f}
  (`MainEqAna.measureInputG_sc`, PROOF-READ). Made explicit from `stepLocGenPinnedG_of_loc` (PROOF-READ): e_1 = 2 and
  M = 2 alpha H^{e_N} N_0, (G7) with equality, V_0 rescaled (`MainEqLoc.localInputG_of_le`, PROOF-READ). The Ledger
  item now lists only the generic-specific statements.
- F2 (minor, Ledger item (1)): fixed. Step 3 of L1 cites eq:P8S5R11-64 (proof of P8.S5.R11.L3, Step 3), omega = bw;
  Ledger item deleted.
- F3 (major, main line of "Theorem B" global form): fixed. New paragraph in Step 1 of (a) summarising `stepThmBG_ofN`
  (PROOF-READ at top level): P8.S5.R14 with (A_w, C_h) = (A, |C_T| + 1/8 + 2|C_g|), thresholds C_l >= 8,
  C_l >= 128 max(C_{g,0}, 0), the three uniform inputs (C_a, point tie, C_n), matching of weights, constant
  C_B^{(1)} = max(0,C_b) max(2,C_w) + |C_a| + |C_n|; sub-inputs listed in Ledger item (2).
- F4 (minor, wrong claim numbers): fixed. (S3) cites P8.S2.R06 (ii), (S4) cites P8.S2.R06 (iii).
- F5 (minor, vague definition of pt): fixed. Point data replaced by the reference to P8.S5.R11.L5 (i)-(iv) for (u,u)
  with T = T_u^2 (Lean `NOfG` and `NOf2` share `ptPN, nmlOf, J2of, NGPt, NDPt, HPt, nPt`); the INFERRED description is
  no longer printed.
- F6 (minor, density): fixed in part. L1's proof now points to P8.S5.R11.L3 (a) and merges Steps 2 and 3 (citing
  eq:P8S5R11-CS, eq:P8S5R11-64); L2's proof cites eq:P8S5R11-norm for the mass inequality; the point-data display is
  gone. The new sources and Theorem B paragraphs add text, so the page count is 9 (was 8).
- F7 (minor, wording/notation): fixed. L1 hypothesis list rephrased ((G1), (G2) global; (G3)-(G8) at occupied points;
  (G9)); absolute values specified; g_S replaced by g in (H); HS subscript added in the display of (b); P8.S2.R04 (v)
  cited for K(u,u) = sum_t a(t) in the statement and at the end of the proof.
- F8 (minor, conditional pointer): fixed. L2 now points to `Formalism.FourierDecayAlt.P.pn_norm_bound` (NormBound;
  body: `norm_of_lemmas` applied to three S3 lemmas, STATEMENT-READ, dom 5) instead of `t_NormOfLemmas`.
- F9 (minor, build): fixed. `abelian\textsubscript{2}` in the Lean line of L2; pointer sentence of Step 1 of L1
  rebroken. Harness: `OK P8_S6_b pages=9`, 0 undefined control sequences, 0 overfull boxes > 10pt (one of 4pt).

DELEGATED TO THE FORMALIZATION, changes after review: removed `HermitianFormNormLemmas.A.t_NormOfLemmas`; added
`Formalism.FourierDecayAlt.P.pn_norm_bound` (STATEMENT-READ; two-line application of the S3 mass lemmas, the
computation is the cited eq:P8S5R11-norm), `Formalism.L2.SG.Pf.MainEqAna.measureInputG_sc` (PROOF-READ; rescaling a
measure by s with s^2 <= c multiplies J by s^2), `Formalism.L2.SG.Pf.MainEqLoc.localInputG_of_le` (PROOF-READ;
rescaling V_0 by a factor >= 1).


## CLOSURE (closing editor, job P8_S6_b+3, 2026-11-30)

Ledger remark `rem:P8.S6.R06.ledger`: kept (one remark), rewritten to contain only what remains. Items:

(1a) equivalence of the scalar corank-one relation on generic terms: kind (5) STILL OPEN. Read: `Formalism.L2.SG.Pf.stepClassG_holds` PROOF-READ (= `stepClassG_of_liftIota liftIotaEqC_holds`), `Formalism.L2.SG.Pf.stepClassG_of_liftIota` PROOF-READ, `Formalism.L2.SG.Pf.MainEqClass.pairOfRowC_of` PROOF-READ, `LiftIotaEqC`, `PairOfRowC`, `Formalism.L2.SG.Pf.MainEqSteps.StepClassG` read; the real content is the compatibility of the lifts of the Levi labels (`liftIotaEqC_holds`), which unfolds into the machinery of P8.S2 (dominated subtree 15).
(1b) invariant of normal classes (generic): kind (5) STILL OPEN; `Formalism.L2.SG.Pf.nmlInvG_of` (dom 2), `GlobalTheory.stepNormalsG_holds` (dom 5) STATEMENT-READ (sizes only).
(1c) integrality of block-end minors: kind (5) STILL OPEN; `Formalism.L2.SG.Pf.MainEqPoints.stepPointsG_of_leaves` (dom 2, an assembly of leaves).
(1d) N_G, N_D >= 1: kind (5) STILL OPEN; `Formalism.L2.SG.NGCut.LeadingMinorIntegrality.Gen.stepNormOneG_of_leaves` (dom 2).
(1e) vanishing of generic group sums where J = 0: kind (5) STILL OPEN; `Formalism.L2.SG.Pf.MainEqVanish.stepTermVanishG_of_form` (dom 1).
(1f) local families of the generic row: kind (5) STILL OPEN; `Formalism.L2.SG.Pf.stepLocPinnedG_of_fam`, `GlobalTheory.SnFamTop.stepFamG_of_SWXS` (16), `GlobalTheory.local_nongeneric_bound_record_family` (461).
(2a) the rotated form of P8.S5.R14 (`Formalism.L2.SG.Pf.ThmBChain.theoremB_uniform_rotated`, PROOF-READ: it is the identity on `WeightedBoundRotatedUniform`): kind (1), it is \cref{res:P8.S5.R14}, already applied in the text; dropped from the Ledger.
(2b) the hypotheses of P8.S5.R14 from the standing hypothesis (`Formalism.MainNotions.BridgeLemma.stdOfHyp_rec`, PROOF-READ at top level: a list of comparisons of exponents using std_sizes, std_kaS, std_interlace, std_position, std_cutW): kind (3); pointer added in the text.
(2c) uniform amplitude bound `CompanionTheory.Lime.BM.ampUnif_holds` (314): kind (5) STILL OPEN.
(2d) uniform tie of the points `Formalism.L2.SG.PointUniformity.ptUnifG` (3): kind (5) STILL OPEN.
(2e) uniform row-data bound `Formalism.MainStatements.RowRest.rowDataUnifN_of_6` with `besselOfW_holds` (33), `uniform_restriction_bound` (54): kind (5) STILL OPEN.
(2f) joint amplitude factorisation at the rotated point and matching of weights: kind (5) STILL OPEN. Correction: the former Ledger named `Formalism.L2.SG.Pf.ThmBChainG.jointAmplitudeRotated_generic` and `Formalism.L2.SG.ThmBUseR.pointSum_of_B3R`, which the index places OUTSIDE the dependency cone of the main theorem; the in-cone route is `Formalism.MainStatements.RowRest.stepThmBG_ofN` with `Formalism.MainStatements.RowRest.ties_coreN` (deps read with rhx.py), and the rewritten Ledger names these.
(N) the norm expansion (S2) used in (b), formerly cited with the Ledger of another file: kind (1); now cited as \cref{res:P8.S2.R06} in the form asserted in \cref{res:P8.S5.R06.L6}(ii); the reference to the other file's Ledger label is removed (that label may disappear when that file is closed). Request filed in the closure report.

Sentences of the proof that lean on the Ledger ("Not reconstructed here (... item (1))", "(... item (2))") are kept, since those items remain open; they point to the rewritten remark.

### DELEGATED TO THE FORMALIZATION (new pointers of this closure)
- `Formalism.MainNotions.BridgeLemma.stdOfHyp_rec`; PROOF-READ (top level); comparisons of exponents in the size data giving the hypotheses of P8.S5.R14.

### Editors' items
None addressed to the editors in this evidence file beyond the referee's (all repaired earlier).

Harness after closure (`--name P8_S6_b_close`): OK, 9 pages, 0 undefined control sequences, 0 overfull boxes > 10pt.


## CLOSURE (PASS 2) (closing editor, job P8_S6_b+1, 2026-12-01)

Ledger remark `rem:P8.S6.R06.ledger`: REMOVED (all remaining items resolved).

1. (1a)-(1e) generic-row geometric, normal, integrality, and vanishing inputs: kind (4) real argument written in full as new Lemma `res:P8.S6.R06.L3` (following `stepClassG_of_liftIota`, `iotaDict_fwd`, `iotaBridgeARC_holds`, `adFull_of_adTriv`, `gUnramC_holds`, `BetaFree_holds`, `stepClassG_of_pair_unram`, `nmlInvG_of`, `stepNormalsG_of`, `stepPointsG_of`, `stepNormOneG_of`, `formGC_of_rel`, `stepTermVanishG_of_form`, citing `res:P8.S5.R11.L6`, `L11`, `L12` and `res:P8.S5.R06.L12`). All Lean statements and proof bodies read.
2. (1f) local families of the generic row: kind (4) real argument written in full as new Lemma `res:P8.S6.R06.L4` (symmetry/transitivity of scalar corank-one via `scal_symm`, `scalar_pair_trans`, `scalar_of_same_coset` giving `genFam`/`famGen`, combined with tied local families `res:P8.S5.R11.L14` (ii)-(iii), local bound `res:P8.S5.R11.L4`, `stepFamG_of_fam`, `localLeG_of_fam`, `stepLocPinnedG_of_fam`, `localInputG_of_le`). All Lean statements and proof bodies read.
3. (2c) uniform amplitude bound: kind (4) real argument written as new Lemma `res:P8.S6.R06.L5` (following `ampUnif_gap` / `ampUnif_of_parts` through `ampOrbNV` / `ampOrb0`, `rootCmp_of_parts`, `ampNZ_of_parts` via `ampOrbCoefDD_of` and `betaInfCoefNZ_of_limits`).
4. (2d)-(2f) point uniformity, uniform restriction bound, and global Theorem B: kind (4) real argument written as new Lemma `res:P8.S6.R06.L6` (following `rowPt_of` / `ptUnifG`, `uniform_restriction_of_energy` / `covariance_formula` / `uniqOfPin` (`use_7`) / `energyFin` (`realObj_inInfinityX_jsz`) / `besselOfW_holds` (`res:P6.S6.R43d`) / `rowDataUnifN_of_6`, and `ties_coreN` / `stepThmBG_ofN` / `bDat_theoremB_global` via `res:P8.S5.R14`).
5. Citation of (S2) in `res:P8.S6.R06` (b) updated to `\cref{res:P8.S2.R06.L4}` per the closure report of `P8_S2_b`.

### DELEGATED TO THE FORMALIZATION (new pointers of Pass 2)
- `Formalism.L2.SG.Pf.IotaDictPf.iotaOf_split`, `Formalism.L2.SG.Pf.iotaBridgeARC_holds`, `Formalism.L2.SG.Pf.BridgeAd.adFull_of_adTriv`, `Formalism.L2.SG.Pf.iotaDict_fwd`, `Formalism.L2.SG.Pf.MainEqClass.pairOfRowC_of`, `Formalism.L2.SG.Pf.MainEqClass.gUnramC_holds`, `Formalism.L2.SG.Closed.BetaFree_holds`, `Formalism.L2.SG.Pf.stepClassG_of_pair_unram`, `Formalism.L2.SG.Pf.stepClassG_of_liftIota`, `Formalism.L2.SG.Pf.stepClassG_holds`, `Formalism.L2.SG.Pf.MainEqSteps.classInputG_of`; PROOF-READ; components of Lemma L3 (i), written in the text.
- `Formalism.L2.SG.TermOp.Vanish.ooVanish_of`, `Formalism.L2.SG.Pf.MainEqPoints.stepPointsG_of`, `stepPointsG_of_leaves`, `Formalism.L2.SG.NGCut.LeadingMinorIntegrality.Gen.stepNormOneG_of`, `stepNormOneG_of_leaves`, `Formalism.L2.SG.Pf.nmlInvG_of`, `Formalism.L2.SG.NGCut.NormalCount.NormCount_holds`, `Formalism.L2.SG.NGCut.NormalInvariants.Gen.stepNormalsG_of`, `GlobalTheory.stepNormalsG_holds`; PROOF-READ (NormCount_holds STATEMENT-READ); components of Lemma L3 (ii)-(iii), written in the text.
- `Formalism.L2.SG.Pf.formGC_of_rel`, `formGC_holds`, `Formalism.L2.SG.Pf.MainEqVanish.stepTermVanishG_of_form`, `MainEqAna.ampVanishG_of_term`, `ampVanishG_sc`, `MainEqSteps.ampInputG_of_vanish`; PROOF-READ; components of Lemma L3 (iv), written in the text.
- `GlobalTheory.ScalSymm.scal_symm`, `GlobalTheory.ScalTrans.scalar_pair_trans`, `GlobalTheory.SnFamCoset.scalar_of_same_coset`, `GlobalTheory.SnFamGen.genFam`, `GlobalTheory.SnFamGenAll.famGen`, `GlobalTheory.SnFam.Gen.stepFamG_of_fam`, `GlobalTheory.SnFamTop.stepFamG_of_SWXS`, `Formalism.L2.SG.Pf.MainEqFam.localLeG_of_fam`, `Formalism.L2.SG.Pf.stepLocPinnedG_of_fam`, `Formalism.L2.SG.Pf.MainEqLoc.localInputG_of_le`, `Formalism.L2.SG.Pf.stepLocGenPinnedG_of_loc`; PROOF-READ; components of Lemma L4, written in the text.
- `Formalism.MainNotions.S.Pv.LemmaJ.window_pow`, `Formalism.L2.S.Pv.AmpFinal.ampUnif_of_parts`, `Formalism.MainNotions.S.Pv.LemmaJ.ampUnif_of`, `Formalism.MainNotions.S.Pv.AmpDD.KDense`, `Formalism.L2.S.Pv.NonVacuity.nvHyp0`, `Formalism.L2.SG.AmpOrbPf.BM.ls_pair`, `ampOrbNV`, `ampOrb0`, `Formalism.L2.S.Pv.AmpCell.cell_representation`, `Formalism.MainNotions.S.Pv.AmpTrans.amplitude_transport`, `PI.AmpRootHaarW.rootHaar_main`, `Formalism.MainNotions.S.Pv.LemmaJ.rootJac_holds`, `exists_orbQuot₂`, `relAtPt_holds`, `Formalism.L2.S.Pv.AmpFinal.rootCmp_of_parts`, `Formalism.L2.S.Pv.AmpOrbCoef.BM.ampOrbCoefDD_of`, `Formalism.MainNotions.S.Pv.LemmaJ.big_cell_eq`, `PI.BICNZ.betaInfCoefNZ_of_limits`, `Formalism.MainNotions.S.Pv.BetaCut.betaInfCoef_ne_zero`, `Formalism.MainNotions.S.Pv.LemmaJ.ampNZ_of_parts`, `Formalism.L2.S.Pv.AmpOrbCoef.BM.ampUnif_gap`, `CompanionTheory.Lime.BM.ampUnif_holds`; PROOF-READ (top/main bodies; `big_cell_eq`, `rootJac_holds` STATEMENT-READ); components of Lemma L5, written in the text.
- `Formalism.MainNotions.LatticeGluingRadicals.b_G_pos`, `Formalism.L2.SG.PointUniformity.rowPt_of`, `ptUnifG`, `Formalism.MainStatements.RowRest.goodS_deg`, `Formalism.L2.SG.RealObj.EnergyConvJ.BM.realObj_inInfinityX_jsz`, `energyFin`, `covariance_formula`, `use₇`, `uniqOfPin`, `norm_eq`, `uniform_restriction_of_energy`, `uniform_restriction_bound`, `ooCorePK_of`, `jFactPK_of_core`, `rowDataUnifN_of_6`, `ampInOf`, `locOk_locB`, `jointAmplitude_bound_rotated`, `normTie_bdOf`, `ties_coreN`, `stepThmBG_ofN`, `bDat_theoremB_global`, `GlobalTheory.SnPos.genCutP_of_steps`, `stepAnalyticCGP_of_steps`; PROOF-READ (`realObj_inInfinityX_jsz` STATEMENT-READ/kids inspected); components of Lemma L6, written in the text.

Harness after Pass 2 closure (`--name P8_S6_b_close`): OK, 14 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt.


## PASS 2 REFEREE (2026-12-01; report `E:/Riemann Hypothesis/paper/tex/reviews/closure/P8_S6_b.referee2.md`)

Audited all Pass 2 changed/added results (`res:P8.S6.R06.L3`, `L4`, `L5`, `L6`, `res:P8.S6.R06`) against Lean (`sig`/`src`). Repairs applied in `E:/Riemann Hypothesis/paper/tex/sections/P8_S6_b.tex`:
- `res:P8.S6.R06.L3`: quantified `C_{\mathrm{rat}}\in\R` so `(H)` has no unbound parameter (thresholds still depend only on `(C_g,c_b,C_w,c'_T,C_T,C'_0)`); fixed typo `\gamma_\gamma` $\to$ `g_\gamma` in proof (iv).
- `res:P8.S6.R06.L4`: quantified `C_{\mathrm{rat}}\in\R` (thresholds depend only on `(C_g,c_b,C_w,c'_T,C_T,C'_0)`).
- `res:P8.S6.R06.L5`: added `\paragraph{Local Bessel data and rotated points.}` defining `good local choice datum W`, `good local representation datum A`, `L(W,A)`, `J_A(\nu,\gamma)`, `\mathrm{MM}_v`, `rotated local point p`, and `root quotient measure \nu_R` via `\cref{res:P8.S5.R14.D1,res:P8.S5.R14.D2}`; eliminated raw Lean identifiers (`W.z`, `W.z'`, `A.J`, `j^2(f,\mu_{\mathrm{sec}})`, `\mathrm{orbSq}_O`); renamed `f` $\to$ `F` and `K` $\to$ `c_0` (with $c_0=1$ in the proof) to avoid clashing with global $f=[E^+:\Q]$ and compact subgroup $K$.
- `res:P8.S6.R06.L6`: quantified `C_{\mathrm{rat}}\in\R`; in (i) renamed point $w$ $\to$ $\gamma$, added $G_T(\gamma)\ne0$ and defined $G_T(\gamma)_v:=G_{\Tu u,\Tu u}(\gamma_v)$ via `\cref{res:P8.S5.R14.D2}`~(b); in (ii) replaced opaque shorthand with explicit mathematical statements; in (iii) spelled out hypotheses explicitly.

Harness after Pass 2 referee (`--name P8_S6_b_g`): OK, 15 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 4pt).
