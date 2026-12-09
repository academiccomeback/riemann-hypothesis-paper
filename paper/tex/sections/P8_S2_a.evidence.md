# Evidence for P8_S2_a (units P8.S2.R01, P8.S2.R04, P8.S2.R05)

Output: `E:/Riemann Hypothesis/paper/tex/sections/P8_S2_a.tex` (body only).
Section: "The relative trace formula for the Gram operators".

Evidence marks: PROOF-READ = the Lean proof body was read (through `rhq.py src` or a file-range read);
STATEMENT-READ = only the signature, or only part of the body, was read; INFERRED = not read in Lean,
reconstructed from the blueprint sketch or from surrounding statements.

## Shared material (standing data, (Y1)-(Y5), (O1)-(O9))

The notions of flags, frames, row lattices, lifts, admissibility, identity type, the invariant G,
relevance, corank s_0, carriers, terms, RO(t), the orbital operator a(t) and the system of terms are
restated in the section (they are formally introduced later in the paper as P14.S4.D01a, D01b, D02).

Lean read for these definitions:
- `Formalism/LocalToGlobal/SiegelLatticeTheory/ClosedLocalOrbits/TermOp.lean` lines 1-381: PROOF-READ
  (definitions `GTerm`, `GCar`, `GTerm.isId`, orbital operator, `KExpansion`, `AbsConvT`, `AmpWellDef`,
  `OOIntAll`, `OOFundIndep`, `FundExists`).
- `.../ClosedLocalOrbits/TermDef.lean` lines 1-260: PROOF-READ (`TermDef.Term`, `TermDef.PD`).
- `.../ClosedLocalOrbits/TermOpStmt.lean` lines 1-171: PROOF-READ (Gelfand-Graev value `gg`, `GG_diag`).
- `Formalism/SharpRestriction/CuspSpanNormBounds/IsPrimitiveSub.lean` 1-329, `BlockEnds.lean` 1-125,
  `FlagEEqHyperbolic.lean` 1-125: PROOF-READ (flags, frames, X_alpha, lifts, primitive sublattices).
- `.../HaarTransversals/PoincareInHH.lean` 1-268: PROOF-READ (`PoincareSetting`, `Kform`, `c0X`, `NOinf`,
  neatness cut `Cut.NeatKu`).
- `.../HaarTransversals/HidaSetting.lean` 203-360: PROOF-READ (`muN`, `muH`, `volK2`, `NinfU`, `NfinU`,
  `LevelSubgroupCharacter`, `LevelSubgroupNormalized`, `IsSFund`).
- `.../FlagStabilizerTensors/PoincareConstantEq.lean` 1-160: PROOF-READ (Poincare constant c_0).
- `.../ClosedLocalOrbits/GGMirabolic.lean` 1-40 and `GGMirabolic.gamProd`, `gam`, `IsUni`, `psiU`,
  `superdiag`: PROOF-READ (Gelfand-Graev sum).
- `Formalism.L2.SG.PackageTie.HS`, `hsEmb`: PROOF-READ (Hilbert-Schmidt norm convention).

## P8.S2.R01 (four-part decomposition of the system of terms)

Lean read:
- `Formalism.FourierDecayAlt.PB.Terms`, `PB.FourParts`, `PB.SplitSum`: PROOF-READ (statements are
  definitions/Props).
- `Formalism.FourierDecayAlt.P.four_parts`, `P.split_sum_alt`: PROOF-READ.
- `Formalism.FourierDecayAlt.P.GrowthPolynomialOperator.t_FourParts`
  (`HermitianCurvature/HermitianCurvatureProofs/GrowthOfBasic.lean` 324-366): PROOF-READ.
- `Formalism.FourierDecayAlt.P.GrowthPolynomialOperator.t_SplitSum` (same file, 560-601): PROOF-READ.
- `Formalism/HermitianCurvature/StatementPB.lean` 39-200: PROOF-READ (statement package).
- `.../ClosedLocalOrbits/FourParts.lean` 1-230: PROOF-READ (`gval_eq_zero_of_inSF`, part definitions).

STATEMENT PASS (R01): PASS. The printed (a) "the four parts id, deg, ng, gen partition the terms"
and (b) "K = K_0 + part(deg), K_0 = part(id) + part(ng) + part(gen)" agree with `PB.FourParts` and
`PB.SplitSum` as instantiated by `t_FourParts` / `t_SplitSum` for the system of terms of a word pair.
The printed statement uses the restated (O8) notion of a system of terms; no Lean identifiers occur in
the statement. Summation is unconditional with the convention "non-summable = 0", as in Lean (`tsum`).

Results used not in deps: none beyond the restated definitions.

## P8.S2.R04 (relative trace formula for the Gram operators)

Main line (all PROOF-READ unless noted):
- `Formalism.L2.SG.Closed.KExpansionC_holds`, `Closed.KExpansionC`, `Closed.OOIntAllC`, `Closed.AbsConvC`,
  `Closed.OOFundIndepC`, `Closed.AmpWellDefC`, `Closed.FundExistsC`, `Closed.OOIntAllC_outright`,
  `Closed.AbsConvC_outright`, `Closed.OOFundIndepC_holds`, `Closed.AmpWellDefC_holds`,
  `Closed.OOIntAllC_holds`, `Closed.AbsConvC_holds`, `Closed.OOLintSumC_holds`, `Closed.FoldOKC_outright`,
  `Closed.InHHC_holds`, `Closed.SlabCoverC_holds`, `Closed.NeatKu_holds`.
- `Formalism.L2.SG.Pf.kExpansionC_holds_of`, `Pf.kExpansion_of_steps`,
  `TermOp.KExpCut.kExpansion_of_steps`.
- `.../GaugeLatticeShifts/KExpCut.lean` lines 1-160, 286-460, 488-794: PROOF-READ (contains
  `absConvT_of`, `kExpansion_of_abs`, `kform_unfold`, `setIntegral_slab`, `dcTerms_of`, `idCellDiag_of`).
- `.../GaugeLatticeShifts/RegroupPf.lean` lines 1-691: PROOF-READ (`ph_col`, `termVal_of`,
  `reindex_tsum`, `inner_tsum_blk`, `regroup_of`); `RegroupPfAll.lean` 1-40 (`regroupC_all`);
  `Pf.RegroupPf.regroupC_of'`, `term_carrier_holds`, `stabilizer_of_neat_level`,
  `regrouping_of_neatness`, `TermCarC`, `termCarC_of`, `StabNC`, `stabNC_of`,
  `orbit_algebra_of_stabilizer`, `NStrongApproxC`, `nStrongApproxC_of`, `NDense`, `colCoverC_of`,
  `column_uniqueness`, `phase_well_defined_all_words`, `rational_isomorphism_holds`,
  `reduction_mod_g_holds`, `frame_congruence_holds` (read; 163 lines, ledgered as a real argument),
  `lattice_stabilizer_holds`, `flag_stabilizer_holds`, `orthogonal_stabilizer_of_neat`: PROOF-READ.
- `Pf.RegroupPf.orbitAlgC_of`: PROOF-READ for the first 140 of 159 lines.
- `Pf.RegroupPf.orbit_unfold`: STATEMENT-READ (signature and the last 22 lines).
- `Pf.RegroupPf.slabAbsC_of`: STATEMENT-READ.
- `.../GaugeLatticeShifts/RegroupPfTermCar.lean` 1-106, `RegroupPfStabN.lean` 1-45: PROOF-READ.
- `.../GaugeLatticeShifts/DoubleCosetSingleUnfolding.lean` lines 268-400, 550-640, 766-850, 972-980:
  PROOF-READ; `Pf.double_coset_single_unfolding` (alias): PROOF-READ; `Pf.Slab.double_coset_single_unfolding`
  (lines 81-189): STATEMENT-READ; `Pf.Slab.exists_NOcol_fund`, `Pf.Slab.fd_tiling`: PROOF-READ;
  `Pf.Slab.ooLintSum_of`, `Pf.termsLEC_of`: STATEMENT-READ; `Pf.rInvC_of`: PROOF-READ;
  `Pf.Slab.SlabCoverC`, `Pf.Slab.RegroupC`: PROOF-READ.
- `.../GaugeLatticeShifts/SlabCoverPf.lean` 1-145: PROOF-READ (`finite_infinite_injective`,
  `nStrongApprox_of`); `Pf.SlabCoverPf.nilradical_rational_lattice`: PROOF-READ;
  `Pf.SlabCoverPf.slab_covering_of_strong_approx`, `Pf.SlabNDensePf.nilradical_strong_approximation`:
  STATEMENT-READ.
- `Pf.Level.RatLevi`: PROOF-READ (definition); `Pf.Level.ratLevi_holds`: STATEMENT-READ (ledgered).
- `Pf.SlabCount.countC_holds`, `Pf.ooLintSumC_holds_slab`, `Pf.SlabMajPt.pointwise_majorant_by_columns`:
  STATEMENT-READ.
- `Pf.fundExistsC_holds`, `Pf.ooFundIndepC_of_nconj`, `Pf.ampWellDefC_of_nconj`,
  `Pf.chiTrivialC_of_nconj`, `NormCut.chiTrivialC_of_nilradicalConjLevel`, `Pf.ChiNHomPf.chiN_mul`,
  `NormCut.adm_norm_of_carrier` (ledgered), `TermOp.Vanish.ChiTrivialC`, `Pf.ChiTrivialC`,
  `TermOp.Vanish.NilradicalConjLevel`, `Pf.nilradical_conj_level'`: PROOF-READ.
- `Pf.nilradical_conj_level_of_mem`, `Pf.nlam_mul`, `Pf.nlam_inv`, `Pf.unipotent_in_level`: STATEMENT-READ;
  `Pf.RegroupPf.nlam_srat`, `Pf.psiProd_holds`, `Pf.pserMeas_holds`, `Pf.fundBridge_holds`: PROOF-READ.
- `PoincareInHH.Cut.UnipotentConjugateInLevel`, `PoincareInHH.Cut.NeatKu`: PROOF-READ (definitions).
- `fold_l2_bound_c` (root namespace, `PeriodIntegrals/OrbitalBoundsConclusion/PoincareSeriesInner.lean`
  6-8): PROOF-READ (a one-line application of `PI.PoincareSeriesInner.W.fold_L2_complex_of`, whose proof
  was not read); `PoincareSeriesSquareIntegrable.PoincareSeriesInner`, `.stab`, `.IsDoubleTransversal`:
  PROOF-READ (definitions).
- `WuDecay.FoldOK`, `WuDecay.WuDecay`, `Closed.level_subgroup_properties`: PROOF-READ.
- `TermOp.GG_diag`, `TermOp.gamma_one_pos`: PROOF-READ.

Lemmas introduced in the section (all Origin F, split from the sketch's REQUIRED list):
L1 (product formula for the characters on N_Lambda(F)), L2 (Godement double-coset unfolding for a
pair of subgroups), L3 (slab decomposition of a fundamental domain of S^rat(u)), L4 (support
reindexing, column uniqueness, admissibility of the target flag, stabiliser), L5 (orbit unfolding and
the value of a term), L6 (fundamental sets, independence, integrability, absolute convergence).

Results used not in deps: P6.S6.R43a (Hida setting, (C7), (C10), (C11), level conditions (D)),
P6.S6.R43b (column spaces and T -> T^sharp, (iii)), P6.S6.R43e (W1 and decay (b)), P6.S6.R43f and its
lemmas L1 (characters; L1(5) ledgered in rem:P6.S6.R43f.ledger), L3 (folding), L4 (folding data,
fundamental domain (e), right K_2 behaviour (b)), P3.S4.R02 (points), P4.S4.R00a (indefinite chain),
P14.S4.D01a, D01b, D02 (restated, not cited as prerequisites).

Disagreements / notes:
1. The identity is printed in the paper convention for inner products (linear in the first variable),
   i.e. as the complex conjugate of the Lean statement, which uses Mathlib's convention.
   The printed form is `varsigma <P_u T, P_u' T'> = <K T'^sharp, T^sharp>` with
   `varsigma = (c_0(u) c_0(u'))^{-1/2}`; Lean folds varsigma into the blocks of `Kform`.
2. G, relevance and genericity of a term are defined, as in Lean, through a fixed representative flag
   of the class (respectively the existence of a representative); constancy on classes is ledgered
   (rem:P8.S2.R05.ledger, item (5)).
3. Strong approximation for the unipotent group N(u) is cited (Platonov-Rapinchuk 7.1); Lean proves it
   directly (`Pf.SlabNDensePf.nilradical_strong_approximation`, STATEMENT-READ).
4. L6(iii) is proved through chi_N conjugation invariance (`chiN_mul` on the congruence subgroup and
   `chiTrivialC_of_nilradicalConjLevel`), matching the Lean route.

## P8.S2.R05 (identity cells, non-relevant terms, degenerate part off the diagonal, corank)

Lean read:
- `Closed.KppOffC_holds`, `RowsConc.KppOffC`, `RowsOther.kppOff_of_termZero`, `RowsConc.idOneC_holds`,
  `KappaOffDiagonal.corankPosC_holds`, `MainNotions.S.IdCellDiag`, `RowsOther.KppTermZero`,
  `RowsOther.KppOff`, `RowsConc.IdOneC`, `RowsConc.CorankPosC`, `RowsConc.ConcTie`, `RowsOther.IdOne`,
  `RowsConc.oneC`: PROOF-READ.
- `FixedDecomposition.kppOffC_of_steps0`, `FixedDecomposition.OOt_eq_zero0`,
  `FixedDecomposition.words_differ`, `FixedDecomposition.CovariantRepresentationZero`,
  `FixedDecomposition.SchurNFC`, `FixedDecomposition.relRepC`: PROOF-READ;
  `FixedDecomposition.covariantRepZero_of_lemmaV`: PROOF-READ of the statement and outline only
  (113 lines; ledgered).
- `KappaOffDiagonal.words_differ`, `KappaOffDiagonal.SchurNFC`, `schurNFC`: PROOF-READ (statement level;
  the proof `PI.SchurPlaces.schurNFC_of` is ledgered, not read).
- `Closed.LemmaVC_holds`, `Pf.lemmaVC_of_rest`, `TermOp.Vanish.AvgCore`, `TermOp.Vanish.avgCore`,
  `TermOp.Vanish.RationalCocompact`, `TermOp.Vanish.NonRelCharC`, `NonRelPf.NonRelCharC`,
  `NonRelPf.nonRelCharC_holds` (and `LieAveraging/NonRelCharCHolds.lean` 168-262): PROOF-READ.
- `Closed.IdCellDiagC_holds`, `Closed.IdCellOffC_holds`, `Pf.idCellOffC_holds_of_vol`,
  `Pf.idCellDiagC_of_steps3`, `Pf.idCellDiagC_of_steps`, `Pf.IdMeetC`, `Pf.idMeetC_of_steps3`,
  `Pf.IdMeetOneC`, `Pf.IdMeetPhaseC`, `Pf.IdMeetVolC`, `Pf.NeatC`, `Pf.PiIrrC`, `Pf.piIrrC_holds`,
  `TermOp.IdBlocks.idCellDiagC_of_steps`, `TermOp.IdBlocks.IdMeetC`, `IdMeetOne`, `IdMeetPhase`,
  `IdMeetRO`, `IdMeetVol`, `IdBlocks.NeatC`, `IdBlocks.PiIrrC`, `Pf.idCellOffC_of_conjLift`,
  `Pf.IdOffConjC`, `Pf.IdOffLiftC`, `Pf.IdOffConj`, `Pf.IdBlocks2.Geo.IdOffLift`,
  `TermOp.IdBlocks.idCellOffC_of_steps`, `Pf.idOffC_of_conjLift`, `TermOp.IdBlocks.IdOffConj`,
  `IdOffIneq`, `IdOffRO`, `IdOffC`, `Pf.IdBlocks2.Geo.idOffIneq_of_lift`: PROOF-READ.
- `Pf.idMeetOneC_holds`: PROOF-READ; `Pf.idOffConjC_holds`, `Pf.idOffLiftC_holds`: STATEMENT-READ (ledgered).
- `Pf.IdBlocks2.Geo.uS_ne`: PROOF-READ.
- `Pf.SatGram.corankPos_tO`, `Pf.SatGram.idDegenerate_tO`: PROOF-READ; `Pf.SatGram.gterm_G`: STATEMENT-READ.
- `Closed.CorankPosG_holds`, `Corank.finrank_VS`, `Corank.pair_corank_pos`, `Corank.CorankPosG`,
  `pair_corank_pos`, `PI.PairCorankPos.W.corankPosG`: PROOF-READ; `PI.PairCorankPos.W.linIndep`,
  `PI.PairCorankPos.W.finrank_orth_add_le`: STATEMENT-READ.
- `Closed.TermFun_holds`: PROOF-READ; `term_function_const`: STATEMENT-READ (ledgered).

STATEMENT PASS (R05): PASS, with the recorded strengthening in (c).
- (a) matches `TermOp.LemmaV` / `NonRelCharC` + `LemmaVC_holds`: non-relevant terms have zero operator.
- (b) matches `TermOp.IdCellDiag` / `IdCellDiagC_holds` (u = u': identity terms sum to the identity of
  CM(u)) and `TermOp.IdCellOff` / `IdCellOffC_holds` (u != u': they sum to 0), plus
  `idDegenerate_tO` (identity terms have G = 0).
- (c) printed for every u != u' under the hypotheses of R04; the Lean `KppOffC` is quantified over the
  constants of the size hypotheses of the second-moment theorem and assumes a tie `ConcTie`. Its proof
  uses only the level normalisation, `WuDecay` (b) and `words_differ`; `words_differ` is replaced in the
  text by `uS_ne` (distinct words have distinct Harish-Chandra types), which holds unconditionally.
  The printed statement therefore implies the Lean one (rem:P8.S2.R05.form). Restricted to T_deg as
  in Lean (only G = 0 is used).
- (d) matches `CorankPosC` / `corankPos_tO`: same row data and G != 0 imply s_0 >= 1.
No Lean identifiers occur in the printed statement.

Lemma introduced: R05.L1 (averaging against a non-trivial character), Origin F.

Results used not in deps: P8.S2.R04 (and L6(iii)), P6.S6.R43a (C10), (C11), P6.S6.R43e (W1),
A.6.7 (Schur orthogonality), P4.S4.R00a (dim V = k + 2 r_S + 1).

Disagreements / notes:
1. The averaging lemma R05.L1 is proved by Weil's formula on Gamma \ R \ G with R unimodular (it
   contains a cocompact lattice; Raghunathan, Remark 1.9). The archive's `avg_core`
   (`Formalism.L2.SG.AvgPf.avg_core`) was not proof-read; its route may differ.
2. The off-diagonal identity cell is proved along `idCellOffC_holds_of_vol`, which is unconditional on
   the path used.
3. Non-relevance gives the character ratio e^{pi i} = -1 at an explicit rational unipotent element,
   following `nonRelCharC_holds`.
4. False roots in the unit's metadata: `generic` (a private lemma in a ShiftPow file) and
   `GlobalTheory.CompanionTheory.InertLevi.aTerm` are unrelated to this unit and were not used.

## DELEGATED TO THE FORMALIZATION

All `\LeanRef` pointers in the text (each attached to a routine verification stated in one
sentence). After the referee's repair the text has 63 pointers: rows 1-34, 36-64 below (row 35 removed).

| # | Declaration | Mark | Why routine |
|---|---|---|---|
| 1 | Formalism.L2.SG.Pf.nlam_mul | STATEMENT-READ | N_Lambda(F) closed under products (lattice and flag conditions) |
| 2 | Formalism.L2.SG.Pf.nlam_inv | STATEMENT-READ | closure under inverses |
| 3 | Formalism.FourierDecayAlt.P.GrowthPolynomialOperator.t_FourParts | PROOF-READ | the four part predicates are exclusive and exhaustive by definition |
| 4 | Formalism.FourierDecayAlt.P.GrowthPolynomialOperator.t_SplitSum | PROOF-READ | splitting an absolutely convergent sum over a partition |
| 5 | Formalism.L2.SG.Pf.Slab.exists_NOcol_fund | PROOF-READ | existence of a strict fundamental set for a countable discrete group |
| 6 | Formalism.L2.SG.Pf.RegroupPf.nlam_srat | PROOF-READ | N_Lambda(F) lies in S^rat(u) |
| 7 | Formalism.L2.SG.Pf.nilradical_conj_level_of_mem | STATEMENT-READ | conjugate of a level element lies in K_2 |
| 8 | Formalism.L2.SG.Pf.psiProd_holds | PROOF-READ | product formula for psi on rational points |
| 9 | fold_l2_bound_c | PROOF-READ (wrapper) | Cauchy-Schwarz bound for the unfolded pairing |
| 10 | Formalism.L2.SG.Pf.Slab.double_coset_single_unfolding | STATEMENT-READ | Godement unfolding over a transversal |
| 11 | Formalism.L2.SG.Pf.SlabCoverPf.nStrongApprox_of | PROOF-READ | strong approximation applied to the slab cover |
| 12 | Formalism.L2.SG.Pf.SlabCoverPf.nilradical_rational_lattice | PROOF-READ | rational points of N(u) meet a lattice coset |
| 13 | Formalism.L2.SG.Pf.SlabCoverPf.finite_infinite_injective | PROOF-READ | injectivity of the finite/infinite component map |
| 14 | Formalism.L2.SG.Pf.Slab.fd_tiling | PROOF-READ | translates of a strict fundamental set tile |
| 15 | Formalism.L2.SG.TermOp.KExpCut.setIntegral_slab | PROOF-READ | integral over a product slab via Fubini |
| 16 | Formalism.L2.SG.Pf.RegroupPf.colCoverC_of | PROOF-READ | every support point lies in some column |
| 17 | Formalism.L2.SG.Pf.RegroupPf.column_uniqueness | PROOF-READ | uniqueness of the column (disjointness of double cosets) |
| 18 | Formalism.L2.SG.Pf.RegroupPf.reindex_tsum | PROOF-READ | reindexing a sum along a bijection |
| 19 | Formalism.L2.SG.Pf.RegroupPf.pd_of_tr | PROOF-READ | transversal gives a partition of the double cosets |
| 20 | Formalism.L2.SG.Pf.RegroupPf.reduction_mod_g_holds | PROOF-READ | adelic congruence passes to the localisations |
| 21 | Formalism.L2.SG.Pf.RegroupPf.stabNC_of | PROOF-READ | stabiliser assembled from the neatness input |
| 22 | Formalism.L2.SG.Pf.RegroupPf.orbitAlgC_of | PROOF-READ (140/159 lines) | orbit-stabiliser bookkeeping for the slab sum |
| 23 | Formalism.L2.SG.Pf.RegroupPf.orbit_unfold | STATEMENT-READ | unfolding a sum over an orbit into an integral over a fundamental set |
| 24 | Formalism.L2.SG.Pf.RegroupPf.ph_col | PROOF-READ | value of Ph_T on a column representative |
| 25 | Formalism.L2.SG.Pf.RegroupPf.termVal_of | PROOF-READ | value of a term from the transformation laws |
| 26 | Formalism.L2.SG.Pf.fundExistsC_holds | PROOF-READ | fundamental set for a countable discrete subgroup |
| 27 | Formalism.L2.SG.Pf.ChiNHomPf.chiN_mul | PROOF-READ | chi_N multiplicative on the congruence subgroup |
| 28 | Formalism.L2.SG.NormCut.chiTrivialC_of_nilradicalConjLevel | PROOF-READ | character identity from conjugation invariance |
| 29 | Formalism.L2.SG.Pf.ooFundIndepC_of_nconj | PROOF-READ | independence of the fundamental set (cut-and-paste) |
| 30 | Formalism.L2.SG.Pf.ampWellDefC_of_nconj | PROOF-READ | independence of the representative (characters cancel) |
| 31 | Formalism.L2.SG.Pf.termsLEC_of | STATEMENT-READ | assembling the term-wise bounds |
| 32 | Formalism.L2.SG.Pf.Slab.ooLintSum_of | STATEMENT-READ | summing the lintegral bounds over terms |
| 33 | Formalism.L2.SG.Pf.SlabMajPt.pointwise_majorant_by_columns | STATEMENT-READ | finite-dimensional majorant by basis columns |
| 34 | Formalism.L2.SG.Pf.rInvC_of | PROOF-READ | invariance of the majorant |
| 35 | (removed by the referee: Formalism.L2.SG.Closed.level_subgroup_properties derives the normalisation for every Hida setting from compactness, `AutKCompact_holds`; the text now keeps the normalisation as a hypothesis, no pointer) | - | - |
| 36 | Formalism.L2.SG.TermOp.KExpCut.absConvT_of | PROOF-READ | block norms bound the HS norm |
| 37 | Formalism.L2.SG.TermOp.GG_diag | PROOF-READ | Gelfand-Graev value at 1 |
| 38 | Formalism.L2.SG.TermOp.gamma_one_pos | PROOF-READ | positivity of a product of group orders |
| 39 | Formalism.L2.SG.TermOp.KExpCut.kExpansion_of_abs | PROOF-READ | absolutely convergent block series define the operator |
| 40 | Formalism.L2.SG.TermOp.KExpCut.kform_unfold | PROOF-READ | inner product as integral over a fundamental domain |
| 41 | Formalism.L2.SG.TermOp.KExpCut.dcTerms_of | PROOF-READ | double-coset unfolding instantiated |
| 42 | Formalism.L2.SG.Pf.pserMeas_holds | PROOF-READ | measurability of the Poincare series |
| 43 | Formalism.L2.SG.Pf.RegroupPf.slabAbsC_of | STATEMENT-READ | finiteness of the absolute slab integral |
| 44 | Formalism.L2.SG.Pf.RegroupPf.inner_tsum_blk | PROOF-READ | inner product commutes with an absolutely convergent sum |
| 45 | Formalism.L2.SG.Pf.RegroupPf.regroup_of | PROOF-READ | regrouping the block sums |
| 46 | Formalism.L2.SG.NonRelPf.nonRelCharC_holds | PROOF-READ | explicit character value e^{pi i} at exp(sY) |
| 47 | Formalism.L2.SG.Pf.lemmaVC_of_rest | PROOF-READ | applying the averaging lemma |
| 48 | Formalism.L2.SG.FourParts.gval_eq_zero_of_inSF | PROOF-READ | determinant computation G = 0 for identity type |
| 49 | Formalism.L2.SG.Pf.SatGram.idDegenerate_tO | PROOF-READ | identity terms are degenerate |
| 50 | Formalism.L2.SG.TermOp.IdBlocks.idCellDiagC_of_steps | PROOF-READ | assembling the diagonal identity cell from the steps |
| 51 | Formalism.L2.SG.Pf.piIrrC_holds | PROOF-READ | irreducibility of pi_u (from the Hida setting) |
| 52 | Formalism.L2.SG.TermOp.KExpCut.idCellDiag_of | PROOF-READ | identity blocks give the identity operator |
| 53 | Formalism.L2.SG.Pf.IdBlocks2.Geo.uS_ne | PROOF-READ | distinct words have distinct HC parameters |
| 54 | Formalism.L2.SG.Pf.idCellOffC_holds_of_vol | PROOF-READ | assembling the off-diagonal cell |
| 55 | Formalism.L2.SG.FixedDecomposition.OOt_eq_zero0 | PROOF-READ | zero integrand gives zero operator |
| 56 | Formalism.L2.SG.FixedDecomposition.kppOffC_of_steps0 | PROOF-READ | assembling (c) from (i), (ii) |
| 57 | PI.PairCorankPos.W.linIndep | STATEMENT-READ | Cramer-rule linear independence of the frame vectors |
| 58 | PI.PairCorankPos.W.finrank_orth_add_le | STATEMENT-READ | dimension count for an orthogonal complement |
| 59 | Formalism.L2.SG.Pf.SatGram.corankPos_tO | PROOF-READ | corank bound assembled |
| 60 | Formalism.L2.SG.Pf.rClosedC_holds | PROOF-READ (referee) | R is an intersection of a closed subgroup with the preimage of one under a continuous map |
| 61 | Formalism.L2.SG.Pf.psiInfChar_holds | PROOF-READ (referee) | N(u)_inf is a group and psi_{u,inf} is multiplicative on it (computation as in P6.S6.R43f.L1(1)) |
| 62 | Formalism.L2.SG.Closed.VolPosC_holds | STATEMENT-READ (referee; `noCofinite_holds`, `hFinite_holds` PROOF-READ) | positivity and finiteness of the volumes in c_0(u); the cocompactness input `noCocompactC_holds` is cited in the text as classical (Raghunathan, Ch. II) |
| 63 | Formalism.L2.SG.CovariantRepresentation.conj_of_decomp | STATEMENT-READ (referee; 11 lines, dom 5) | modulus of conjugation by n in R (unimodular) and by kappa with relatively compact powers is 1; argument written in the text |
| 64 | Formalism.L2.SG.CovariantRepresentation.shiftCore | STATEMENT-READ (referee) | Weil's formula for a left R-invariant function over strict fundamental sets of two cocompact lattices of equal covolume; argument written in the text |

## Ledger entries (real arguments not reconstructed; with Lean entry points)

R04 (rem:P8.S2.R04.ledger):
1. Neatness of Gamma(u) relative to K_u: `Formalism.L2.SG.PoincareInHH.Cut.neatKu_of_gamUnipKu` with
   `Cut.latOfLattice_holds`, `Cut.gamUnipKu_holds`; orthogonal part
   `Formalism.L2.SG.Pf.RegroupPf.orthogonal_stabilizer_of_neat`.
2. Rational Levi decomposition S^rat(u) = N(u)(F) Gamma(u) with level decomposition:
   `Formalism.L2.SG.Pf.Level.ratLevi_holds`, `Formalism.L2.SG.Pf.SlabCoverPf.PsiDdC`.
3. Counting statement in L6(ii): `Formalism.L2.SG.Pf.SlabCount.countC_holds`.
4. Admissibility witness / norm congruence: `Formalism.L2.SG.Pf.RegroupPf.frame_congruence_holds`,
   `Formalism.L2.SG.NormCut.adm_norm_of_carrier`.
5. Level fact P6.S6.R43f.L1(5) (recorded in rem:P6.S6.R43f.ledger): `Formalism.L2.SG.Pf.unipotent_in_level`.

R05 (rem:P8.S2.R05.ledger):
1. (narrowed by the referee) Realisation statement `PI.SchurPlaces.GeomB` (STATEMENT-READ), proved as
   `PI.SchurPlaces.Geo.geomB_of` (299 lines, not read); the Schur step `PI.SchurPlaces.SchurCoreA` is now
   written in the text (classical: Schur's lemma, theorem of the highest weight).
2. (narrowed by the referee) Decomposition h = kappa n: `Formalism.L2.SG.FixedDecomposition.fixedDecompositionZero_holds`
   (172 lines, dom 43, STATEMENT-READ). The main line of `covariantRepZero_of_lemmaV` (PROOF-READ by the
   referee, lines 625-737: case split on chi, R-invariance of F_h, `rHaarRel0_holds`, `shiftCore`) is now in the text.
3. Cocompactness of RO(t) in R: `Formalism.L2.SG.TermOp.Vanish.rational_cocompact_holds`.
4. Identity terms meeting a pair of columns: `Formalism.L2.SG.Pf.idMeetOneC_holds`, `idMeetPhaseC_holds`,
   `idMeetVolC_holds`, `idOffConjC_holds`, `idOffLiftC_holds`.
5. Constancy of G, relevance and genericity on flag classes: `term_function_const`.

## Build

`python "E:/Riemann Hypothesis/paper/tex/build_section.py" ".../P8_S2_a.tex" --name P8_S2_a`:
OK, undefined control sequences 0, multiply defined labels 0, undefined references 51 (other sections),
overfull boxes > 10pt: 17 (max 66pt).

Page count reported by the harness: 19.

After the referee's repair (harness name P8_S2_a): OK, 21 pages, undefined control sequences 0,
multiply defined labels 0, undefined references 51 (other sections), overfull boxes > 10pt: 2 (max 41pt).

## REVIEW RESPONSES

Referee review: `paper/tex/reviews/P8_S2_a.review.md`. One line per finding (numbering of the review).

1. (minor, R04 standing data) Fixed: added a sentence after (Y5) saying that clauses (4) and (8) of a reduction datum are unused and that the results hold for every reduction datum. INFERRED from the index: no file using `split`, `δ`, `M`, `agree` or `δ_pin` lies in the dependency cones of the roots; the only cone hits are the definitions `ConcTie` and `LocTied`, which belong to statements.
2. (minor, Cc definition) Fixed: Cc(rho,rho') is now the set of classes of Gamma^col for gamma ~ gamma' iff gamma^{-1}gamma' in S^rat(u') (Lean `colRel`, `ColCl`), and the false claim about right multiplication is removed.
3. (minor, R04 Inputs) Fixed: the `level_subgroup_properties` pointer is removed. The level normalisation stays a hypothesis, with a sentence that the formalization derives it for every Hida setting.
4. (minor, norms) Fixed: Hilbert-Schmidt norms are now used in (iv), in L6(ii) and in the conventions paragraph, and the block-sum bound is written explicitly.
5. (minor, format) Fixed: a local `\begingroup\emergencystretch=3em ... \endgroup` around the section. Overfull boxes > 10pt went from 17 to 2.
6. (MAJOR, R05(b) diagonal) Fixed: inserted the case V_{pi_u} = 0 and the step 0 < c_0(u) < ∞. The step uses mu_f(K_2) from the level conditions, the compactness of H(u)_inf, and the cocompactness of NO(u) in N(u)_inf (classical, Raghunathan Ch. II), with a pointer to `Closed.VolPosC_holds`.
7. (minor, R05(d)) Fixed: G(t) = G(F_u, F'_t) is now justified by the constancy on classes (Ledger item (5); Lean `gterm_G`).
8. (minor, R05(a)) Fixed: the closedness of R and the continuity and multiplicativity of chi now carry pointers to `rClosedC_holds` and `psiInfChar_holds` (PROOF-READ). RO(t) ⊆ R now cites the first step of L1, and its discreteness cites L6(i).
9. (minor, R05(c)(i)) Fixed: the main line of `covariantRepZero_of_lemmaV` (PROOF-READ, lines 625-737) is written out: the case split on chi, the R-invariance of F_h, the two integrals, the modulus argument (`conj_of_decomp`) and Weil's formula (`shiftCore`). Ledger item (2) is narrowed to `fixedDecompositionZero_holds`.
10. (minor, R05 Ledger (1)) Fixed: the Ledger now states `GeomB` precisely (STATEMENT-READ). The Schur step (`SchurCoreA`) is written in (c)(ii) as a classical argument: external tensor products of irreducibles, the theorem of the highest weight, Schur's lemma, and distinct HC parameters from `uS_ne`.

Also added to the `\Lean` line of R05: `FixedDecomposition.covariantRepZero_of_lemmaV`, `FixedDecomposition.CovariantRepresentationZero` and `KappaOffDiagonal.SchurNFC`.
Not repaired, because they are real arguments correctly ledgered: R04 Ledger items (1)-(5); R05 Ledger items (1) GeomB, (2) fixed decomposition, (3) cocompactness of RO(t) in R, (4) identity terms meeting columns, (5) constancy on classes.

## CLOSURE (closing editor, job P8_S2_a+1, 2026-11-30)

Ledger remarks before: 2 in this file (rem:P8.S2.R04.ledger, 5 items; rem:P8.S2.R05.ledger, 5 items). After: 1 (rem:P8.S2.R05.ledger, rewritten: the normal position of relevant degenerate pairs only).

### rem:P8.S2.R04.ledger (removed)
1. Neatness. Kind (1): cited res:P14.S2.R23.L5 (statement: h in H(u)_f, gamma in Gamma(u), h^{-1} gamma_f h in K_u imply gamma = 1; hypothesis (K): K_2 a group and chi_2 a unitary character, part of the level conditions) in the two facts of L3, in L3(ii), L4(iii), and in the new R05.L3(b), R06.L2. Lean read: `Cut.neatKu_of_gamUnipKu`, `Cut.gamUnipKu_holds`, `GU.gamUnipKu_of_projModG`, `GU.globStep_holds` (lines 382-533), `GU.coreOfProj`, `GU.projModG_holds`, `LemmaN.lemmaNcGlob_of_exists`, `Col.UnipMod.exists_pow_eq_one`, `ColsDim.StabTriv`, `Cut.GamUnipKu`, `Cut.NeatKu`: PROOF-READ; `Cut.gamFinKu_of`: PROOF-READ (first 60 of 78 lines). The argument of Step 2 of P14.S2.R23.L5 (ledgered in P14_S2_g) is forwarded to that file in the closure report.
2. Rational Levi decomposition. Kind (4): new res:P8.S2.R04.L7 (Levi component eta = identity on U_u and p_u o gamma on W_u; nu = gamma eta^{-1} in N(u)). Lean: `Pf.Level.ratLevi_holds` (lines 1758-1841), `Level.Hm`, `Hf`, `Hl`, `SRat` with `hE_G`, `inv_e`, `perp`, `sub_PW_mem`, `hE_H`, `HGL`, `NRat` (lines 1267-1440), `Cut.RatLevi`: PROOF-READ. The "level decomposition used with it" is Step 1 of res:P6.S6.R43f.L2 (kind (1), already cited); `Pf.PsiDd`, `psiDd_of_cores`: STATEMENT-READ (input of P6.S6.R43f.L1(5), see item 5).
3. Counting statement. Kind (4): new res:P8.S2.R04.L8 ((a) Levi finiteness: the elements of S^rat(u') mapping Lambda_2 onto Lambda_1 lie in finitely many cosets f N_{Lambda_2}(F_{u'}); (b) the counting bound with constant C_cnt). L6(ii) now cites L8(b). Lean: `Pf.SlabCount.countC_holds`, `countC_of_leviFin` (lines 38-205): PROOF-READ; `Pf.Slab.CountC`, `LeviFinC`, `LeviStabFinC`, `LeviWFinC`, `LeviPosC`, `Usp`, `Wsp`, `LW`, `srat_flag`: PROOF-READ (definitions); `levi_finite_index`, `leviFinC_of_pos`: PROOF-READ (top level); `levi_totally_positive_definite`: STATEMENT-READ.
4. Admissibility witness and norm congruence. Kind (4): new res:P8.S2.R04.L9 (frame congruences: (a) kappa in K_2 gives a witness, by approximating the adelic coefficients by elements of O_E modulo g; (b) a witness gives the flag congruence of kappa on e^0_a, z^0). L4(ii) and L6(iii) now cite it. Lean: `Pf.RegroupPf.frame_congruence_holds` (lines 37-200), `NormCut.adm_norm_of_carrier` (lines 137-260), `NormCut.NCong`, `NormCut.ModGAt`: PROOF-READ.
5. Level fact P6.S6.R43f.L1(5). Kind (1): the fact is the printed statement res:P6.S6.R43f.L1 (5), cited in the proof of L1 (its proof is an item of rem:P6.S6.R43f.ledger in P6_S6_g, another file).

### rem:P8.S2.R05.ledger (rewritten)
1. Realisation statement (GeomB). Kind (4) for the argument, written as res:P8.S2.R05.L4 (a) under the normal position (NP1)-(NP3) of (F_u, F'_t) (the three subspace identities of `NFRat`), in the stronger form "for every h in H_t", with Levi matrices M_v(h); the normal position for relevant pairs with G = 0 stays open (kind (5)). Lean: `PI.SchurPlaces.GeomB`, `CplxNF`, `LeviTens`, `WfrSpan`, `CplxKer`, `spanAt`: PROOF-READ (definitions); `PI.SchurPlaces.Geo.geomB_of`: PROOF-READ (lines 207-420 of 207-506); `cplxNF`, `cplxNF_of`, `NFRat`, `nfRat`: PROOF-READ; `Formalism.HermitianLatticeCounting.S6.NormalForm`, `NFFull`: STATEMENT-READ; `Final.S6.normalForm`, `P.existsNormalForm`: STATEMENT-READ (dominated subtree 35; file of 1713 lines).
2. Decomposition h = kappa n. Kind (4), written as res:P8.S2.R05.L4 (b) under normal position. Lean: `FixedDecomposition.fixedDecompositionZero_holds` (lines 402-480 of 402-574), `FixedDecompositionZero`, `KappaOffDiagonal.relRepC`, `KappaOffDiagonal.fixedSubspaceOfRepresentative`: PROOF-READ.
3. Cocompactness of RO(t) in R. Kind (2): cited (arithmetic subgroups of unipotent groups are cocompact; Raghunathan, Ch. II), with one sentence that the formalization proves it directly. Appendix A request filed. Lean: `TermOp.Vanish.rational_cocompact_holds` (top), `RCocompactC`, `RatMem`: PROOF-READ; `rCocompactC_of`, `ratApprox_holds`, `ratMem_holds`: STATEMENT-READ (dominated subtrees 11, 25, 29).
4. Identity terms meeting columns. Kind (4): new res:P8.S2.R05.L3 ((a) congruence of F'_t to F_u; (b) diagonal: rho = rho', gamma_t in N_Lambda(F_u), phase, RO(t) = N_rho, existence and uniqueness; (c) the volume identity by the homomorphism argument; (d) conjugation of S(u), N(u) and of the characters). The off-diagonal realisation is the identity case of R05.L4(a). Lean: `Pf.IdMeet.idMeetKeyC_holds`, `IdMeetKeyC`, `isId_rat`: PROOF-READ; `TermOp.IdBlocks.IdMeetOne`, `IdMeetPhase`, `IdMeetVol`, `IdMeetRO`, `IdOffConj`, `IdBlocks2.Geo.IdOffLift`: PROOF-READ (definitions); `Pf.idMeetOneC_holds`, `idMeetPhaseC_holds`, `idMeetVolC_holds`, `volColC_holds`, `idOffConjC_holds`, `idOffLiftC_holds`: PROOF-READ (top lines); `Pf.IdMeet.volColC_of` (lines 48-211): PROOF-READ, its ten inputs STATEMENT-READ through their uses; `IdBlocks2.Conj.idOffConj_all`: PROOF-READ (lines 340-400); `IdBlocks2.Lift.idOffLift_all`: STATEMENT-READ (204 lines; the text gives the general argument of R05.L4(a) instead).
5. Constancy on flag classes. Kind (4): new res:P8.S2.R05.L2 (G, relevance, and congruence to F_u are class invariants; identity type implies congruence). Constancy of genericity is not used in this file. Lean: `term_function_const`, `termFun_of`, `TermDef.TermFun`, `GFun`, `CellFun`, `RelFun`, `TermDef.PD`: PROOF-READ; `gFun_all`, `relFun_all`: PROOF-READ (top level); `PI.InSClassConstW.inSFun_all`: STATEMENT-READ; `FourParts.InSF`, `IsIdF`, `IsIdT`, `inSF_of_isIdF`, `gval_eq_zero_of_inSF`: PROOF-READ; `genericity_constant_double_cosets`: STATEMENT-READ (not needed).

Remaining (kind (5)): the normal position (NP1)-(NP3) for relevant terms with G(t) = 0. Entry points `PI.SchurPlaces.nfRat` (statement `NFRat`), `Formalism.HermitianLatticeCounting.P.existsNormalForm` (dominated subtree 35; file 1713 lines). Only R05 (c) depends on it, and the remark says so.

### Text changes (B, E)
- L3 proof: neatness cites res:P14.S2.R23.L5; L3(ii) cites R04.L7.
- L4(ii): admissibility by R04.L9(a). L4(iii): Levi decomposition, Step 1 of P6.S6.R43f.L2 and neatness.
- L6(ii): counting by R04.L8(b). L6(iii): congruence by R04.L9(b) (now on e^0_a, z^0, as in `NCong`; the old text also listed f^0_a).
- R05(a): cocompactness cited (classical, with the Lean pointer). R05(b): constancy by R05.L2; diagonal by R05.L3(b),(c); off diagonal by R05.L3(d) and the identity case of R05.L4(a), Harish-Chandra types from (C9). R05(c)(i),(ii): R05.L4 under normal position (Ledger). R05(d): R05.L2.
- No status sentence remains; "not reconstructed" occurs only in the remaining Ledger remark.

### Statements
Added: res:P8.S2.R04.L7, res:P8.S2.R04.L8, res:P8.S2.R04.L9, res:P8.S2.R05.L2, res:P8.S2.R05.L3, res:P8.S2.R05.L4. No existing printed statement changed.
For the auditor: L7, first root `ratLevi_holds` (statement `Cut.RatLevi`); the printed lemma also names the Levi component (Lean `Hm`). L8(a) is `LeviFinC`, L8(b) is `CountC` (finite constant independent of T, T', Lambda, the transversals and x). L9(a) is `FrameCongC` (via `frame_congruence_holds`), L9(b) is `adm_norm_of_carrier` (conclusion `NCong`). R05.L2 is `TermFun` restricted to G, relevance and `InSF`. R05.L3: (a) `isId_rat`/`inSF_of_isId`, (b) `IdMeetKeyC` with `IdMeetOne`, `IdMeetPhase`, `IdMeetRO`, (c) `VolColC`, (d) `IdOffConj`. R05.L4(a) is a stronger form of `GeomB` (for every h in H_t, with the matrices M_v(h)); its hypothesis is the normal position (the conclusions of `NFRat`) in place of "relevant and G = 0". R05.L4(b) is `FixedDecompositionZero` with the same replacement of hypotheses.

## DELEGATED TO THE FORMALIZATION (closure additions)

| Declaration | Mark | Why routine |
|---|---|---|
| Formalism.L2.SG.Pf.Level.ratLevi_holds | PROOF-READ | reading the rational identities of L7 at every place (argument written) |
| Formalism.L2.SG.Pf.RegroupPf.reduction_mod_g_holds | PROOF-READ (draft) | passage between the adelic congruence and the localisations at primes over g |
| Formalism.L2.SG.Pf.RegroupPf.frame_congruence_holds | PROOF-READ | approximation of the coefficients (argument written) |
| Formalism.L2.SG.NormCut.adm_norm_of_carrier | PROOF-READ | reading off the congruence (argument written) |
| Formalism.L2.SG.Pf.SlabCount.levi_finite_index | PROOF-READ (top) | assembly of L8(a) (argument written) |
| Formalism.L2.SG.Pf.SlabCount.countC_of_leviFin | PROOF-READ | fibre counting (argument written) |
| Formalism.L2.SG.TermOp.Vanish.rational_cocompact_holds | PROOF-READ (top) | classical result proved from scratch in the formalization (cited) |
| PI.TermAttrConst.UnitaryGroupMassFormula.gFun_all | PROOF-READ (top) | unitriangular substitutions keep leading minors |
| PI.TermAttrConst.UnitaryGroupMassFormula.relFun_all | PROOF-READ (top) | superdiagonal coefficients unchanged under unitriangular changes |
| PI.InSClassConstW.inSFun_all | STATEMENT-READ | transport of the congruence by N_Lambda(F_u) (argument written) |
| Formalism.L2.SG.FourParts.inSF_of_isIdF | PROOF-READ | two-line computation |
| Formalism.L2.SG.Pf.IdMeet.isId_rat | PROOF-READ | unfolding of the frame of F'_t |
| Formalism.L2.SG.Pf.IdMeet.idMeetKeyC_holds | PROOF-READ | the argument of L3(ii) applied to gamma^{-1} |
| Formalism.L2.SG.Pf.idMeetOneC_holds, Formalism.L2.SG.Pf.idMeetPhaseC_holds | PROOF-READ (top) | assembly from IdMeetKey (argument written) |
| Formalism.L2.SG.Pf.IdMeet.volColC_of | PROOF-READ | index and covolume bookkeeping (argument written) |
| Formalism.L2.SG.Pf.IdBlocks2.Conj.idOffConj_all | PROOF-READ (60 lines) | conjugation identities (computation written) |
| Formalism.L2.SG.Pf.IdBlocks2.Lift.idOffLift_all | STATEMENT-READ | identity case of R05.L4(a) (argument written there) |
| PI.SchurPlaces.LeviTens | PROOF-READ (definition) | formula (L) from (C9), (C10) (argument written) |
| PI.SchurPlaces.Geo.geomB_of | PROOF-READ (lines 207-420) | construction of h and of C_v (argument written) |
| Formalism.L2.SG.FixedDecomposition.fixedDecompositionZero_holds | PROOF-READ (lines 402-480) | construction of kappa and n (argument written) |

### Build (closure)
`build_section.py .../P8_S2_a.tex --name P8_S2_a_close`: OK, 27 pages (21 before), 0 undefined control sequences, 0 multiply defined labels, 62 undefined references (all to labels of other files, all in the label index), overfull boxes > 10pt: 2 (max 41pt, pre-existing).


## CLOSURE (PASS 2)

Ledger remarks before: 1 (`rem:P8.S2.R05.ledger`, 1 item: normal position of relevant degenerate pairs). After: 0 (removed).

- `rem:P8.S2.R05.ledger` (1 item, normal position (NP1)--(NP3) of $(F_u, F'_{\mathfrak t})$ for relevant $\mathfrak t$ with $G(\mathfrak t)=0$): Kind (4) real argument written as new lemma `res:P8.S2.R05.L5` ("Normal position of relevant degenerate pairs"), placed before `res:P8.S2.R05`.
  - Lean read (all PROOF-READ): `PI.SchurPlaces.nfRat` (`PI.SchurPlaces.NFRat`), `Formalism.HermitianLatticeCounting.Final.S6.normalForm`, `Formalism.HermitianLatticeCounting.P.existsNormalForm` (all 1458 lines of `ExistsHasLeadingCoeffOfMemSpanBelow.lean` leading to `existsNormalForm`: `isAnisotropicOfPosDef`, `normalFormDegenerateImpossible`, `normalFormMinorNeZero`, `signatureOneComplementOfMinorNeZero`, `existsScalarOfGramDefectZero`, `reverseCS_gen`, `negperp_gen`, `wedgeMapInLieAlgebra`, `memOfOrthogonalOrthogonal`, `normalFormStep`, `hasLevel_index_eq_of_mem_II`, `nFCaseA_of_lastVectorNotMemSup`, `leadingMinorNeZero`, `normSqScalarMulEq`, `jointSpanRadical`, `jointSpanComplement`, `nf_full`), `Formalism.HermitianLatticeCounting.S6.NormalForm`, `Formalism.HermitianLatticeCounting.S6.NFFull`, `Formalism.MainNotions.KappaEndpoints.nf_gen`, `Formalism.MainNotions.KappaEndpoints.nfH`, `nfF`, `nf_Dl`, `nf_G`, `nf_rel`, `nf_pos`, `nf_perp`, `Formalism.MainNotions.LatticeGluingRadicals.p_posX`, `p_posX_gen`, `Formalism.MainNotions.BridgeLemma.tie_Tu_pos`, `tie_trace`.
  - Proof summary: Step 1 (positivity and anisotropy from the signature $(k+r_S, r_S+1)$ of $V$); Step 2 ($z, z'\notin X(F)+X(F')$); Step 3 (split into $I=\{0\}$ giving $j=r_S$, $D_{r_S}\ne0$, and $z'-cz\in X(F)+X(F')$ via reverse Cauchy--Schwarz on signature $(+,\dots,+,-)$; and $I\ne\{0\}$ giving the Lie-algebra step via the rank-two skew-hermitian operator $Y_t$, descending induction on levels, minimal jump $j<r_S$, and $X(F)=X_j(F)\oplus I$); Step 4 ($D_j\ne0$, $c\bar c\,\Tu u=\Tu{u'}$, and (NP1)--(NP3)).
- Text updates (B, E): paragraph before `res:P8.S2.R05.L4` and proofs of `res:P8.S2.R05` (c)(i),(ii) now cite `res:P8.S2.R05.L5`; `rem:P8.S2.R05.ledger` removed. No new `\LeanRef` delegations added (all steps are written in full).
- Build: `build_section.py .../P8_S2_a.tex --name P8_S2_a_close`: OK, 30 pages (27 before), 0 undefined control sequences, 0 multiply defined labels, 64 undefined references (all to labels of other files), overfull boxes > 10pt: 2 (max 41pt, pre-existing).


## PASS 2 REFEREE

- Audited `res:P8.S2.R05.L5` against `PI.SchurPlaces.nfRat`, `PI.SchurPlaces.NFRat`, `Formalism.HermitianLatticeCounting.Final.S6.normalForm` (`existsNormalForm`), `S6.NormalForm`, `S6.NFFull`, `S6.NFShape`, and `Formalism.MainNotions.KappaEndpoints.nf_gen` (all PROOF-READ): verdict **EXACT**; label unique.
- Verified all four steps of the proof of `res:P8.S2.R05.L5`, updated citations in the normal-position paragraph and `res:P8.S2.R05`~(c)(i),(ii), and removal of `rem:P8.S2.R05.ledger`. No edits required.
- Build `P8_S2_a_g`: OK, 30 pages, 0 undefined control sequences, 0 multiply defined labels, 2 pre-existing overfull boxes > 10pt (max 41pt), 64 undefined cross-file references.

## EDITORIAL, 2 DEC 2026

Job ED8_a (editorial pass: new Appendix A entries, requests of other files).

**Appendix A citations.** `res:A.6.16`(b) (unipotent groups: arithmetic subgroups are discrete and cocompact in the real points, unimodularity, finite positive covolume of strict fundamental sets) is now cited at three places of the proof of `res:P8.S2.R05`:
- (a): cocompactness of RO(t) in R (the reference to Raghunathan, Ch. II, is replaced by the entry);
- (b), paragraph "Diagonal": cocompactness of NO(u) in N(u)_infty and 0 < mu_{N,u}(FN_u) < infty (Raghunathan, Ch. II, replaced);
- (c)(i): unimodularity of R (formerly "as in the proof of res:P8.S2.R05.L1").
Hypotheses checked: R and N(u)_infty are the points over E^+ (x)_Q R of unipotent groups over E^+ (conditions linear in rational vectors, inside the restriction of scalars of GL(V)); RO(t) is the stabiliser of the lattice Lambda_t in the rational points; NO(u) lies between N(u)(F) cap x_u K(g) x_u^{-1} and the stabiliser of x_u L, since K(g) <= K_2 <= K by the level conditions of res:P6.S6.R43a (D) (P6_S6_f), hence is commensurable with a lattice stabiliser.
Not cited at `res:P8.S2.R05.L1`: that lemma is stated for an abstract closed subgroup R of a second countable group, and its proof uses that such an R containing a discrete cocompact subgroup is unimodular; the entry states unimodularity only for U(F (x) R) with U unipotent (the general fact appears only in the entry's proof). The Raghunathan reference there is kept.

**Requests.** P8_S5_c (passes 1 and 2), definition of a pair of flags (P1)-(P3) in (O4): not applied, not for this file (the definition is in the statement of res:P8.S5.R06.L12 in P8_S5_c and is not used in this file; moving it needs an edit of P8_S5_c). P8_S5_h, neatness: already satisfied (the ledger remark res:P8.S2.R04.ledger no longer exists; the proof of res:P8.S2.R04.L3 cites res:P14.S2.R23.L5 for neatness). P8_S6_d, neatness as a numbered result: not for this file (this file states no separate neatness result; P8_S6_d can cite res:P14.S2.R23.L5 directly).

**Changed statements.** None. No Lean declaration read for a statement change.

**Build.** `build_section.py ... --name P8_S2_a_ed2`: OK, 30 pages, 0 undefined control sequences, 0 multiply defined labels, 67 undefined references (other files).
