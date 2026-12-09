# Referee report: chunk P8_S5_e (unit P8.S5.R11, non-generic row, "Theorem B" pinned form)

Files reviewed: `paper/tex/sections/P8_S5_e.tex` (unit P8.S5.R11 with its lemmas L1 to L9 and the Ledger remark),
`paper/tex/sections/P8_S5_e.evidence.md`. Build before repair: `build_section.py ... --name P8_S5_e_ref`: OK,
21 pages, 0 undefined control sequences, 37 undefined references (other chunks, expected).

## Verdict

Unit P8.S5.R11: **major** (no blocker). The statement of the theorem is faithful to `Formalism.L2.SG.RowsPos.RowNGP`
(quantifier order, constants, hypotheses, the Siegel–Weil hypothesis of `GlobalTheory.rowNGP_of_siegelWeil`, the
truncated exponent made harmless by k ≥ 4ρ+7). The abstract part (L1 to L3) is correct apart from one wrong
constant. The concrete part has one real gap (L7), one imprecise lemma statement (L4), one use of lemmas outside their
hypotheses (u = u', L8/L9), one forward reference (R14), and its essential analytic inputs are Ledger entries.

## Checks performed (Lean read)

- Main statement: `RowNGP` (src), `Cnt.Hyp0`, `Cnt.Stand`, `StandingHypotheses`, `StandingNumericalData`, `ConcTie`,
  `TFrameAt`, `S.Tr`, `Bridge.kaS` (= `Host.ka / gg` = (π/(rd_E/2))/(g_0g_1) = 2π/(rd_E g_0 g_1)), `epsNG`, `mR`,
  `ddC`, `duC`, `DstC`, `PB.Terms.RowNG/pairSum/one/ngSet/AbsConv`, `HidaSetting.g_eq` (g = g_0 g_1), `Ranks.rS`
  (m = 2ρ+2). Proof chain read: `rowNGP_of_siegelWeil`, `rowNGP_of_siegelWeil_of_stepChoice`,
  `corankOneNonGenericRowBound_closed`, `NGRowClose.close`, `rowNGP_of_formNGVanish`, `rowNGP_of_leaves`,
  `NGRow.rowNG_of_cut2P`, `NGRow.ngCut2P_of_steps`, `NGRow.stepAnalyticP_of_steps`, `NGCut2P`, `StepAnalyticConstantsP`,
  `StepAnalyticP`, `StepThmBPinnedP/C`.
- L1 to L3: all of `StatementPN.lean` lines 16 to 326 (LocalNG and predicates, MeanAmpJoint, ClassSquaresSum, ClassCS,
  FirstBracket, SecondBracket, NGData, grp, Occ, IsPt, the nine inputs, NormInputs, FrameInputs, NormBound,
  FramePassage, NormRe, NGSizes, NGNumbers, NGInputs, RowNGAbstract, RowNGJoint), `t_RowNGJoint`, `B.mean`, `S4.Step4`,
  `S4.OmCount`, `t_NGNumbers`, `D3.core`, `blockMinorWeight`, `BlockEndMinorsIntegral`, `IndexedMinorEntry`,
  `ParitySign`, `BlockMinorSumPowSixtyFour`, `IdealInversePowerSum`, and the route of `ideal_sum_estimate_second_holds`
  (`IdealNormProductLowerBound`, `SeparatedSetSumBound`, `IsNormSeparated`, `separated_set_sum_bound_of_disjoint_integral`,
  `InversePowerIntegralPi`). The mass identity (Step 5) and the frame passage (Step 6) were recomputed by hand from
  (M1)–(M13) of P8.S5.R06.L1: correct.
- L4: `local_nongeneric_bound_record_family` (src), `NonGenericLocalBound`, `Conclusion1`, `Loc.LocE`, `Loc.SplitG`,
  `Loc.Model`, `Model.OK`, `Model.HaarOK`, `Model.R`, `Model.modK`, `Loc.HermSp`, `HermSp.Zhat/Dl/Gdet/X/Xp/perp/Wb/mkW/
  MMfam/Admissible/iotaGraph`, `Loc.Term`, `Loc.Pt`, `LocNG.theta`, `FrameD` (+ `e`, `z`, `Fj`, `NSet`, `N`, `coefSum`,
  `psiOf`, `psiN`, `prF`, `IsInner`, `LamStd`), `FPair` (+ `Dm`, `Gv`, `St`, `IsPoint`, `NormsOK`, `RelG`, `UW0`, `K0`,
  `ends`, `MMgen`, `Hp`, `PrimeTo`), `Datum` (+ `Moves`, `Rel`, `Stab`, `wt`), `volRel`, `Aut`, `mu`, `om`, `IsTermOver`,
  `TRel`, `IsTransv`, `Reps`, `amp`, `sumSq`, `nn`, `BBne`, `NGAt`; top layers `HL.AbstractBound.ngAt`,
  `HL.NonzeroDefect.ampSq_nonzero_defect`.
- L5: `NGData.NOf2/nmlOf/NRat/Jw/J2of/grpC/a2C`, `RowsConc.TauC/clsOf/ptPN/toPts/endMin/endIdx/DlastPt/DrPt/GPt/NGPt/
  NDPt/HPt/nPt`, `PairVal.ptOf/junkPoint`, `TermDef.AtPt`, `S.Point/ptMat/ptEntry/IsInCell`, `TermOp.OO`,
  `RealObj.IsPtRep/gamW`.
- L6: `NGCut.Ctx/StepSizes/StepClass/StepNormals/StepPoints/StepHeight/StepNormOne/SizesRec/CorankOneEquivalence`,
  `sizes_of_hypotheses` (src), `corankOne_equivalence_holds` (src), `NmlInv`, `NormCount`, `PG`.
- L7: `StepLocGenPinnedC`, `StepLocPinnedC`, `LocalInputLe`, `stepLocGenPinnedC_of_loc` (src), `localInput_of_le` (src),
  `stepLocPinnedC_of_fam` (src), `StepFamC`, `stepFamC_of_globalLeaves`, `FamDefs.stepFamC_of` (src), `famOKS_of`
  (first 60 lines), `FamOK`, `OrbitFamilyIdentityAt`.
- L8: `Pinned`, `StepPinExists`, `FormNGC`, `StepThmBPinnedC`, the path `analytic_pinnedTheoremB_uniform` →
  `CompanionTheory.WaveGrid.weighted_bound_rotated_uniform` (length 1).
- L9: `MassDataAdmissible`, `StepChoiceConstantsC`, `kapU`, `unscale`, `bkU`, `MassDataConc.kapN`,
  `stepChoiceDataC_of_siegelWeil_inInfinity`, `choice_massData`, `stepChoiceDataC_of_leavesG` (src),
  `MassDataLemmas.massDataValid_bk_of` (sig), `MassDataLemmas.OnTied`, `PoincareAmplitudeLowerBounds.MassDataHypAll`
  (it has the hypothesis u ≠ u').
- Pointers: every `\LeanRef` of the draft exists and states what its sentence says (sig checked for all 33).

## Findings (as found in the writer's draft)

### F1 (major, wrong constant) L3 (b), Step 7 of its proof, Step 1 of the theorem
The draft states C_n = 17 + C_St + 12C_T + C_g(A+1) + C_B. The Lean constant (`t_NGNumbers`, `D3.core`) is
2 + C_St + 1 + 12 + 12C_T + C_gA + C_B + 1 + C_g = **16** + C_St + 12C_T + C_g(A+1) + C_B. The draft's own list of
exponents in Step 7 (2, C_St, 1, 12, 12C_T, C_gA, 1, C_g) sums to 16 + ..., so the displayed equality
"b^{(...)M} e^{C_B M log b} = e^{C_n M log b}" is false. (The stated bound with 17 is still true, being weaker since
log b > 0.) Consequently C_4 = 16 + C_St + 12C_T^s + 87C_g^s + C_B, not 17 + .... Fix: replace 17 by 16 in L3 (b), in
the theorem's Step 1, and in the evidence.

### F2 (major, gap) L7, proof, last sentence of "Reduction to local families"
The draft concludes "(N5) holds with ngen(w) = ng_tot". But ng_tot is attached to the local family chosen for the pair
(w, S), so it is not a function of w; (N5) needs one function ngen with ngen(w) = ng_tot(L) for every S. The Lean
(`stepLocGenPinnedC_of_loc`, `localInput_of_le`) defines ngen(w) := 2 A_re Ht(w)^{e_N} gm(w) and, for each local family
(where 0 < ng_tot ≤ ngen(w)), replaces V_0 by tV_0, t = ngen(w)/ng_tot ≥ 1: unfolding and basicness persist, a²_L and
H_tot do not involve V_0, and the new ng_tot equals ngen(w); then (N7) holds with equality and e_1 = 2 (gm ≥ 0). Fix:
write this step.

### F3 (major, imprecise statement) L4 and the local notation before it
(a) Λ_A(L) is used ("lattice n Λ_A(L)") but never defined; Lean `FrameD.LamStd`: the O_E-span of the v with
h(v, f^∨_a), h(v, f_a) ∈ O_E (a < r) and pr_A(v) = v − Σ h(v,f^∨_a) f_a − Σ h(v,f_a) f^∨_a ∈ X(A)^⊥ with class in L.
(b) "inner lattices ... in which the last frame vector is primitive" omits two conditions of `FrameD.IsInner`: L is
finitely generated and self-dual (x ∈ L iff h(x, L) ⊆ O_E).
(c) "admissible with graph d" and "reduction graph" are undefined (`HermSp.Admissible`: f'_b − f_b ∈ 𝗀Λ; `iotaGraph`).
(d) The weights are misdescribed: Lean `LocNG.mu t = 1 / volRel (St ⊓ Aut Λ) K0` and `Datum.wt d0 d = 1 / volRel
(Stab d) (Stab d0)` with `volRel K K0 = [K : K∩K0]/[K0 : K∩K0]`, i.e. μ(t) = vol(K_0)/vol(St ∩ Aut Λ), the reciprocal
of "the relative volume of N(A)∩N(B)∩Aut(Λ) against K_0"; K_0, Stab d and the group of the transversal (UW0) are not
defined. (e) The terms over d must also have (T, T') = (T_A, T_B) (`IsTermOver`), and the conclusion holds for all
representatives R and all base data d_0 (`NGAt`); amp is a `tsum` (value 0 if not summable), not said.
Fix: state these definitions.

### F4 (major, lemma used outside its hypotheses) L9 proof ("Admissibility") and L8 (i)
The theorem covers u = u' ("possibly u = u'"), but the lemmas cited for the admissibility of B, P8.S5.R06.L4, L5
(and P8.S5.R06.L7 (ii), cited for the existence of pinned measures in L8 (i)), are stated in P8_S5_c only for u ≠ u'
(their formal root `PoincareAmplitudeLowerBounds.MassDataHypAll` has the hypothesis `u ≠ u'`; R06.L7 also needs
T_u ≡ T_{u'} mod g_S² and 2ρ+2+f+5 ≤ k). The formal route of this unit (`MassDataLemmas.massDataValid_bk_of`, whose
inputs are `OnTied` statements quantified over all u, u'; `NGPin.stepPinExists`) has no hypothesis u ≠ u'. Fix: say
so, and for u = u' rest on the formal statements, recorded in the Ledger (items 4 and 6).

### F5 (major, order) L8 (iv)
The proof uses P8.S5.R14 ("Theorem B rotated"), which comes after P8.S5.R11 in file order (rule W3). Confirmed: path of
length 1 from `analytic_pinnedTheoremB_uniform` to `CompanionTheory.WaveGrid.weighted_bound_rotated_uniform` (first root
of R14); the deps of R14 (P2.S4.R01a, P3.S4.R01, P3.S4.R03, P5.S2.R10, P5.S2.R11, P7.S1.R01, P8.S4.R12, P8.S4.R21,
P8.S4.R30, A.6.11, A.8.5) do not contain R11. Fix (editors): move P8.S5.R14 before P8.S5.R11 in
`results_part8.jsonl` and re-run the order check. Not repairable inside this chunk.

### F6 (major, completeness) Ledger items (1) to (6)
The essential analytic inputs are not proved on the page: the local non-generic bound L4 (the source of the saving
2^{-(k-2ρ-5)}; only its top two layers are sketched), the six statements on tied local families in L7, the
factorisation and existence of pinned measures L8 (i), (ii), the pinned Theorem B L8 (iv), the point and normal
statements L6 (ii)–(iv), and the first frame relation of L9. They are honestly declared as Ledger entries with their
intermediate statements and entry points, and none of them is a routine verification (dominated subtrees 72 to 452
declarations; the tracing queue of the blueprint, 12.9 pp, is inside item (1)), so they are correctly filed; but the unit
is not finished in the sense of W5. Fix: a tracing pass of `GlobalTheory.HL.*` (with the tracing queue),
`GlobalTheory.SnFam.*`, `GlobalTheory.WeightsFamPf.weightsFam_of`, `FamilyNormRational.*`,
`RowRest.stepThmBPinnedC_ofN`. Not repairable within this review.

### F7 (minor, pointer without method) L3 (a), Step 3
"a lattice-point count for O_E in ∏C" (pointer `ideal_sum_estimate_second_holds`) gives no method. The Lean route:
distinct x, x' ∈ O_E have ∏_v |x−x'|_v = |N(x−x')|^{1/2} ≥ 1, so polydiscs of radius 1/2 are disjoint; comparison with
∫_C (1+|z|²)^{-2} = π (factor 4 inside a disc) gives 16^f. Fix: state it.

### F8 (minor, W3/W5) evidence markers in the running text
"read in full", "read at its top level", "read at statement level", "read at the level of its top two layers" (proofs
of L4, L7, L8, L9). Fix: remove from the text (they stay in the evidence file).

### F9 (minor, W6) notation reuse
ε is used for the sign ε(s) (L1), for the dual frame vectors ε_i (local notation), and for a unit (L6), besides the
global ε (C.1, and \eps_{NG}); 𝒜 (the letter of the inert count \ASK) is reused for the set of non-empty subsets of Ω
(L2). Fix: sg(s), f^∨_i, ζ, 𝒫_Ω. (Index letters a, b and frame vectors f_a follow the usage of P8.S2.R01; unchanged.)

### F10 (minor) L9: κ_N used without definition; wrong name of the mass datum
Fix: refer to P8.S5.R06.L3 and give κ_N = rd_E^{2ρ(ρ+1)(k−1)f} g^{−2fρ(ρ+1)} (`MassDataConc.kapN`); the datum is
B(𝖳, u, u', X_0) with 𝖳 the tied Hida setting (notation of R06.L3), not B(Σ, u, u', X_0) (Σ is one of the numbers of a
mass datum in R06.L1).

### F11 (minor) L6 (ii): "PG ≥ 1" asserted
PG(w) = rd_E^{2ρ(ρ+1)f} NG(w) ≥ 1 needs rd_E ≥ 1 (|d_E| ≥ 1). Fix: add.

### F12 (minor, unverified remark) remark after L5
"A term is generic exactly when its local lattices at the level places are of the shape prescribed in (O3) ..." is not
checked and is inaccurate: genericity in P8.S2.R01 is a condition at every place (𝔓 | g and 𝔓 ∤ g). Fix: replace by a
correct pointer to the definition.

### F13 (minor, totality) truncated subtraction and naturals
The exponent k−1 in the frame relations and in A_re (L3 (b), `abelian₂`) and in gm (L5, `nPt`) is k ∸ 1 in Lean; not
said (harmless: k ≥ 16 in the application). The q_p of a local datum are natural numbers, not "integers". Fix: extend
the conventions sentence; say "natural numbers".

### F14 (minor, W1/W7) Lean line of the theorem
It lists `GlobalTheory.local_nongeneric_bound_record_family` first although the theorem states `RowNGP` (the first
root states L4, as the evidence file reports). Fix: list `RowNGP` first in the theorem's Lean line; editors to reorder
`lean_roots`.

### F15 (minor, wording) concentration tie
"the additive-character tie": the Lean clauses are `IsCharAF ψ`, `IsStdChar ψ` and `MeasCompatψ X ψ`, the last called
"the measure compatibility of ψ" in P8.S5.R06.L3. Fix: use that name.

## Per lemma

- L1 (definition): correct against `StatementPN` (LocalNG, Basic, NGAt, MassRatioAt, Unfold, NGData, grp, Occ, IsPt,
  (N1)–(N9) = ClassInput … PointSumInput, blockMinorWeight, BlockEndMinorsIntegral). Minor F9, F13.
- L2: correct (`MeanAmpJoint`, `B.mean`, `Step4` with H_p = 1, c = 0; constants e_7, 32 ≤ H_p^5 checked). Minor F9.
- L3: statement faithful to `RowNGAbstract` (a) and `RowNGJoint` (b) except F1; proof correct (Steps 1–7 redone).
- L4: statement imprecise (F3); proof is a Ledger sketch (F6); top layers agree with `ngAt` and `ampSq_nonzero_defect`
  (constants 98, 4, 39, absorption checked).
- L5: faithful to `NOf2` and `RowsConc` (all exponents checked; no truncation occurs since e_α ≤ ρ+1). Minor F12, F13.
- L6: (i), (v) correct and routine as delegated; (ii) count argument correct (8f² from w ≤ 2φ(w)², φ(w) ≤ 2f; 64f⁴ ≤
  T^{4f} as T ≥ 9); F11; (iii), (iv) partly Ledger.
- L7: statement faithful to `StepLocGenPinnedC` with C_1 = 39, C_0^n = 9, e_1 = 2; gap F2; Ledger (F6).
- L8: statements faithful (`StepPinExists`, `FormNGC`, `measureInput_sc`, `nuQOK_sc`, `StepThmBPinnedC`); F4, F5, F6.
- L9: faithful to `StepChoiceConstantsC` + `massDataValid_unscale` (thresholds 29, 16; auxiliary choice checked); F4,
  F10.
- Theorem: statement correct; proof correct given the lemmas, apart from F1 in the constant.
- Density: the abstract part is at research-paper density; no textbook re-derivation to cut.

## Repair (done by the referee in the chunk and its evidence file)

F1, F2, F3, F7 to F15 fixed in place; F4 fixed as far as this chunk allows (the text now says that R06.L4, L5, L7 are
stated for u ≠ u' and that the case u = u' rests on the formal statements, Ledger items 4 and 6); F5 (order of R14) and
F6 (Ledger items are essential steps) are not repairable here. All units, labels, origin marks and Lean lines kept.
Rebuilt as `P8_S5_e`: OK, 22 pages, 0 undefined control sequences, 0 multiply defined labels, 43 undefined references
(all to other chunks or to Appendix A). Responses: section "REVIEW RESPONSES" of the evidence file.
