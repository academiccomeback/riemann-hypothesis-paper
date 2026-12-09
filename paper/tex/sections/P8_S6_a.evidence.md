# Evidence for P8_S6_a (unit P8.S6.R05, "Type bound and the degenerate diagonal part")

Chunk 1 of 4 of section P8.S6. One unit, written as: Definition `res:P8.S6.R05.D1` (objects and hypotheses), Lemmas `res:P8.S6.R05.L1`..`L7`, Theorem `res:P8.S6.R05`, Ledger remark `rem:P8.S6.R05.ledger` (9 items).
Build: `build_section.py` OK, **19 pages**, 0 undefined control sequences, 0 overfull boxes > 10pt, 46 undefined references (other sections, expected).

## Root check and disagreements with the sketch

- First Lean root `GlobalTheory.rowsPos_typeP : Formalism.L2.SG.RowsPos.TypeP` states the **type bound** (TypeP), not the bound on K''. The bound ||K''(u,u)||^2 <= d_u e^{-kf log k} of the sketch is the second root `Formalism.L2.SG.RowsPos.KppDiagP`, proved by `kernel_diagonal_positive (hTy : TypeP)`. The theorem prints both: (i) = TypeP, (ii) = KppDiagP. PROOF-READ (both top proofs).
- In Lean `d_u` is `duC X Y u = dim C_u` (column space of X); it equals `D.duS u` by the concentration tie. Printed as `dim C_u = d_u`.
- Theorem (i) prints "there is C_0^# >= 0"; the Lean statement TypeP only says "there is C_0". The stronger form is what the proof gives (`typeBound_of_amplitude_pairs` takes C_0 from AmpP, which has `0 <= C_0`). Recorded in the text only through the statement.
- Census C10-R37 (GG positivity, row orthogonality, corank positivity, norm expansion on the degenerate set) is confirmed by `diagonalBound_pos_of_degreeCutoff` (PROOF-READ). The census says the Schur bound `GlobalTheory.Amp.SchurNorm.lintegral_hsNormSq_ampJ_le` feeds the amplitude bounds: INFERRED (it is listed in the Lean line and in Ledger item (4); I did not locate its call site).
- Sketch/Lean agree otherwise. The hypotheses of both roots are: `Ties D` (basic ties), `KTwoHypotheses` (= Hyp0 and seven parameter conditions), `ConcTie X Y`, and for (ii) `AbsConv` of the diagonal orbital system; constants `0 < cb`, `0 < cT`.

## STATEMENT PASS (Ready C)

All Lean predicates of the printed statements were unfolded (STATEMENT-READ unless noted):
| Lean | printed as |
|---|---|
| `Formalism.L2.SG.RowsPos.TypeP`, `GlobalTheory.TypeAsm.TypeP` (identical) | Theorem (i), quantifier order kept |
| `Formalism.L2.SG.KappaOffDiagonal.TypeAt` (DimFormC.lean:40-45) | TB_u(C_H,C_s,C,C_h,C_p), (T4) |
| `GTu`, `jT`, `labT`, `relSet`, `dpiC`, `massC`, `H1C` | (T1)-(T3): terms of X_{u,u}, jump index, label, Rel(u), dim V_{pi_u}, M(u), H_1 = b^{C_H m} |
| `KappaEndpoints.k2a`, `k2e`, `k2Del`, `k2S`, `k2sg`, `k2ends`; `MainNotions.S.Nloc`, `absReal`, `frameExp`, `ddS`; `Hb` (b^{C m^2 f}) | kappa_a, kappa_e, Delta_j, S_j, sigma_tau, e(l), H(c) (T3) |
| `Cnt.massRows`, `S.wRow` | M(u) = sum of w_u(Lambda), w_u = 1/|A_F(Lambda)| (via (O2) of P8_S2_a) |
| `RowsOther.KppDiag`, `PB.Terms.part`, `degSet` | ||K''(u,u)||^2 <= d_u e^{-kf log k}, K'' = part(T_deg) |
| `KTwoHypotheses` = `Hyp0 ∧ KTwoParameterConditions` | KH = Hyp_0 (P8.S4.R07.L3 (d)) and (K1)-(K7); each clause of `KTwoParameterConditions` printed |
| `Formalism.HermitianLatticesTheory.IsCMUnram` | (K7) "CM unramified" |
| `RowsConc.ConcTie` (13 clauses, read at one level), `TFrameAt` | "concentration tie" (T5); inner predicates (LevelSubgroupNormalized, NeatKu, WuDecay, MeasTie, IsCharAF, IsStdChar, MeasCompatψ, LocCompatX, LocTied) named in words, not unfolded (as in P14_S4_g) |
| `Formalism.BasicNotions.Ties` | basic ties of P3.S4.R08a (A1) |
| `Formalism.L2.SG.Full.Full` | reduction datum (P14.S4.D01b, (Y1)-(Y5) of P8_S2_a) |
| `RowsConc.PgC` | P_g = prod_v (1+3/|F_v|) |
No Lean identifier remains in the printed statements of D1 and of the theorem. Lemmas L6, L7 introduce normal forms, index weight, lattice weight, dat, pb, definite quotient model, data and triples in words (from `GlobalTheory.DegCnt.NF`, `NF.om`, `HL.invVol`, `DegAsm.Adapt`, `DegAsm.omI`, `TermOp.wt`, `DegAsm.datBd`, `DegAsm.pairBd`, `DegAsm.IsEmb`, `DegAsm.lat0`, `DegCnt.IsDat`, `DegCnt.Trip`); the normal-form structure has more fields than printed (stated as "with the orthogonality relations of the Lean structure"); the size functions l_a of the tail bound are not unfolded (said so in the text).

## Declarations read, per lemma

Theorem: `GlobalTheory.rowsPos_typeP` PR; `GlobalTheory.T.typeBound_of_largeGap_discreteSeries_bessel` PR; `GlobalTheory.TypeAsm.TopGap.typeBound_of_gap` PR; `GlobalTheory.TypeAsm.typeBound_of_amplitude_pairs` PR; `GlobalTheory.GapIn.hyp_of_uniqGap` PR; `GlobalTheory.GapIn.Hyp`, `UniqGap`, `Formalism.L2.SG.LocWSOf.BesselOfW` SR; `Formalism.L2.SG.RowsPos.kernel_diagonal_positive` PR; `diagonalBound_pos_of_degreeCutoff` PR; `pairs_degree_bound` PR; `KppDiagP`, `PairsDegCutP`, `TypeP` SR (file RowsPos.lean read 1-220).
L1: `IrrVecC_holds`, `irrVec_nohyp` PR; `JPosC_holds`, `one_le_index_of_relevant` PR; `isIdentity_of_equal_flags` SR; `DelC_holds`, `delta_pos_le_height_sq` PR; `cosetsC_holds`, `kloostermanCosetSum_le` PR; `cosets_sum_gen` PR (first 80 of 83 lines); `KTwoCosetCount.wl`, `Rl`, `S_rpow_le` SR; `LatticeSumConvergence.LatSum_holds` SR (dom 19); `DimFormC` SR; `kappa_off_diagonal_dim_form_C`, `PI.UnitaryDimensionFormula.dimFormC_of_three` PR (wiring only); `transport_holds`, `stabBound_holds`, `indexGe` SR; `PgLe.pgLeC_of` PR; `SatGram.tt_eq'` SR.
L2: `RowsConc.NormExpDegC` SR; `Pf.normExpDegC_holds`, `normExpDegC_of_leaves`, `normExpDegC_of` PR (wiring); `NormCut.normExpansionOn_tOf` PR (top, wiring to `normExp_abs`); `SatGram.satGram_of` PR.
L3: `RowsOther.kppDiag_of_pairs`, `pairsDeg_of_amp`, `pairAbs_le_ampSum` PR; `PB.Terms` and its definitions (StatementPB.lean 15-200) SR.
L4: `fin_bound`, `rank_bound`, `label_sum` PR; `k2A1` SR.
L5: `rank_contribution_le` PR (40/63 lines); `k2A`, `k2B`, `k2Cf`, `k2C0` SR; `final_bound_closes` PR; `S6.FinalSum` SR; `P.final_sum_bound` PR (top; `fs_sizes`, `fs_sum`, `fs_arith` not opened).
L6: `amplitudeBound_at_terms_of_localData`, `AmpTerms.amplitudeBound_of_localData_of_tailBound` PR (whole proof, lines 113-226); `AmpTerms.chain`, `AmpTerms.sizes`, `prod_bound` PR; `AmpP`, `AmpAt`, `TailP`, `LocDatC`, `FactC`, `CovTC`, `CovNC`, `FundC`, `ProdC`, `GapC` SR; `covN`, `trI`, `FundR`, `gamT` SR; `amplitude_arithmetic` SR; `amplitude_hsNorm_le_degreeBound_realPlace` SR; `Amp.sqrt_hsNormSq_amplitude_le_degBd` PR; `Amp.DegConv.deg_core` PR (top level only, its sub-lemmas not opened); `Amp.degBd`, `Amp.TailBd` SR; `DegAsm.WeightInf.main` PR (first 12 lines); `DegCnt.NF` (structure) SR; `NF.om`, `HL.invVol`, `DegAsm.Adapt`, `omI` SR; `TermOp.wt` SR.
L7: `termPairCountBound_of_siegelMassRatios`, `TypeAsm.pair_count_bound_of_siegel_mass` PR; `relevantTerm_norms_ge_one_and_bounded` SR; `weightedTermPairs_sum_le_via_rows_genusMeans` SR; `genusMean_embeddedPairs_le_mass_mul_pairBound`, `PairsRow.main` PR (wiring); `DegCnt.PairMean.main` PR (first 70 of 118 lines); `TypeAsm.perRowC` PR (top level; `termData`, `pairTrip`, `sum_pairs_le_classes`, `sum_classes_le` not opened); `TypeAsm.rowsMean` PR; `PerRowC`, `RowsMeanC`, `RowsOrbC`, `HostC`, `EmbC`, `LatticeNormalizationCondition` SR; `Mass.MaxMass`, `SiegelMassRatio`, `Mass.lamMax` SR; `Mass.MaxFormula.main` PR (top; `lamG_eq_lamMax` not read); `DegAsm.sum_pairBd_mul_datBd_le` SR + first 25 lines; `DegAsm.pairBd`, `datBd`, `DegCnt.Trip`, `IsDat` SR; `isometricEmbeddedDatumPairs_encard_isometry_smul` SR; `S6.MinkowskiBound`, `KappaEndpoints.mk_core` SR.

Routes and inferences flagged in the text: the descriptions of Steps 5-7 of L6 (covolume comparison, unfolding of O_t, dyadic local estimate) and of the fibre bound in L7 Step 4 are INFERRED from the statements and top-level proofs and are explicitly marked "not reconstructed" with Ledger items. In L7 Step 5 the three classes of isometries and their roles are PROOF-READ at the top of `PairMean.main`; that they produce the three summands of pb is INFERRED (stated as "are bounded by").

## Results used that are not in the unit's deps

P8.S2.R01 (setting (O1)-(O9), Y1-Y5), P8.S2.R05 (a), (d), P8.S2.R06 (ii), (v), (vii) and its norm-expansion equation, P8.S3.R01.D1 and Steps 1 and 4 of the proof of P8.S3.R01, P8.S4.R07.L3 (d) (definition of Hyp_0), P8.S4.R31 and A.6.8 (context of the tail bound), P6.S6.R43e (decay of W_u, a clause of the concentration tie), P3.S4.R02, P3.S4.R03, P3.S4.R08a, P2.S4.R01b, P14.S4.D01b (reduction datum), P14.S4.R06 (only in the opening paragraph), A.3.5 (Minkowski's bound; used in `PairMean.main` through `count_isometry_pairs_with_given_fixed_space`). Deps of the unit not visible at the level reconstructed here (they sit inside the Ledger cones): P3.S1.R16, P3.S1.R07, P3.S1.R19, P4.S4.R00a, P5.S2.R08a, P5.S2.R11, P5.S3.R03, P5.S3.R05, P7.S1.R01, A.4.3, A.8.5 (P5.S3.R03/R05 enter through `massConst_all` in `MaxFormula.main`, INFERRED). P5.S3.R08 and P6.S6.R43a/b/d are cited.

## DELEGATED TO THE FORMALIZATION (24 pointers of kind (c))

1. `Formalism.L2.SG.KappaOffDiagonal.irrVec_nohyp` — PROOF-READ; vec(t) is a multiple of O_t, which vanishes by P8.S2.R05 (a).
2. `Formalism.L2.SG.KappaOffDiagonal.delta_pos_le_height_sq` — PROOF-READ; product formula and an elementary bound, argument written in the text.
3. `Formalism.L2.SG.KappaOffDiagonal.cosets_sum_gen` — PROOF-READ (lattice sum `LatSum` STATEMENT-READ); grouping by supports and a lattice-point count in boxes.
4. `Formalism.L2.SG.KappaOffDiagonal.kloostermanCosetSum_le` — PROOF-READ; numerical comparison of 2^j(64B)^{2fj} with H(C_c)^{C_c r_S}.
5. `Formalism.L2.SG.Pf.SatGram.tt_eq'` — STATEMENT-READ; the residue fields of the typed reduction are f copies of F_{g_0} and of F_{g_1}.
6. `Formalism.L2.SG.KappaOffDiagonal.PgLe.pgLeC_of` — PROOF-READ; (1+3/g)^f <= e^{1/4}.
7. `Formalism.L2.SG.RowsOther.kppDiag_of_pairs` — PROOF-READ; chaining of the abstract steps of P8.S3.R01.
8. `Formalism.L2.SG.RowsOther.pairAbs_le_ampSum` — PROOF-READ; Cauchy-Schwarz termwise.
9. `Formalism.L2.SG.KappaOffDiagonal.fin_bound` — PROOF-READ (with `rank_bound`, `label_sum`); fibrewise summation, argument written.
10. `Formalism.MainNotions.KappaEndpoints.rank_contribution_le` — PROOF-READ; comparison of exponents.
11. `Formalism.HermitianLatticeCounting.P.final_sum_bound` — PROOF-READ (top); elementary exponent count, written.
12. `GlobalTheory.TypeAsm.AmpTerms.sizes` — PROOF-READ; size consequences of KH.
13. `GlobalTheory.DegAsm.WeightInf.main` — PROOF-READ (top); positivity of relative covolumes and infimum property.
14. `GlobalTheory.T.strict_fundamentalSet_integralStabilizer_exists` — STATEMENT-READ (dom 3); existence of a strict fundamental set of a discrete group.
15. `GlobalTheory.DegVol.StabQuot.exists_sigmaFinite_quot` — STATEMENT-READ (dom 2); existence of quotient measures.
16. `GlobalTheory.TypeAsm.AmpTerms.chain` — PROOF-READ; chaining of five real inequalities.
17. `GlobalTheory.amplitude_arithmetic` — STATEMENT-READ (dom 5, 38 lines of real arithmetic); the cancellation v^{k(r_S-j)f}A_0^f = v^{-jkf}2^{r_S^2 f} checked by hand.
18. `GlobalTheory.T.unitaryHostFieldArithmeticConditions` — STATEMENT-READ (dom 1); arithmetic facts on the host collected from the point.
19. `GlobalTheory.T.definite_quotient_model_exists` — STATEMENT-READ (dom 16); a definite complement of X(F_u) in X(F_u)^perp.
20. `GlobalTheory.T.isometricEmbeddedDatumPairs_encard_isometry_smul` — STATEMENT-READ (dom 26); transport of structure by an isometry.
21. `GlobalTheory.TypeAsm.rowsMean` — PROOF-READ; the genus-by-genus argument written in the text (the orbit-sum identity itself is Ledger item 7).
22. `GlobalTheory.TypeAsm.PairsSum.pairs_sum_le` — STATEMENT-READ (dom 3); combination of the per-row count and the rows-mean bound.
23. `GlobalTheory.DegAsm.sum_pairBd_mul_datBd_le` — STATEMENT-READ (+ first 25 lines; dom 9); explicit numerical inequality.
24. `Formalism.MainNotions.KappaEndpoints.final_bound_closes` — PROOF-READ; instantiation of the final sum bound.

## Ledger entries (real arguments not reconstructed), with Lean entry points

1. Dimension inequality Gamma_1 M(u) dim V_pi <= d_u — `kappa_off_diagonal_dim_form_C` (dom 222).
2. Norm expansion on the degenerate set — `Formalism.L2.SG.Pf.normExpDegC_holds` (same mechanism as the Ledger of P8.S2.R06).
3. Volume statements of the amplitude bound — `GlobalTheory.T.integralUnipotent_covolume_finite_bounded` (55), `GlobalTheory.T.integralStabiliser_covolume_le_indexWeight` (84) with `GlobalTheory.T.covolume_referenceLattice_stabiliser_bounds` (194), `GlobalTheory.T.termAmplitude_le_covolume_localAmplitudes` (57).
4. Archimedean estimates — tail bound `GlobalTheory.T.localDataTailBound_closedForm_largeGaps` (41; inputs `GlobalTheory.GapIn.Hyp`), local degenerate amplitude `GlobalTheory.T.amplitude_hsNorm_le_degreeBound_realPlace` (294), product over places `GlobalTheory.T.localBound_productOverPlaces_label` (13).
5. Integrality of the minors of relevant terms — `GlobalTheory.TypeAsm.PairsLab.norms_of_relevant` (16).
6. Per-row count via embeddings — `GlobalTheory.TypeAsm.perRowC` (599).
7. Row sums versus genus sums — `GlobalTheory.T.rowsGenus_weightedSumComparison` (in `rowsMeanC_holds`, 191).
8. Genus mean of the triples — `GlobalTheory.DegCnt.PairMean.main` (134), with `GlobalTheory.Mass.MaxFormula.main` (25).
9. Normal forms of relevant degenerate terms — `exists_nfFull_of_relevant_of_G_eq_zero`, `isIdentity_of_equal_flags`, `GlobalTheory.T.exists_adaptedNormalForm_relevantTerm` (20), `adaptedNormalForm_normsMinors_eq_label`, `GlobalTheory.T.adaptedNormalForm_gives_real_normal_form` (63).

Page count reported by the harness: **19**.

## REVIEW RESPONSES (referee, 2026-11-23)

Build after repair: `build_section.py ... --name P8_S6_a`: OK, 20 pages, 0 undefined control sequences, 48 undefined references (other sections only).

- M1 (normal forms, Ref_N, L_N, R_N, omega_N incomplete or wrong): fixed. Definitions written out from `GlobalTheory.DegCnt.NF` (fields ist_e, ist_e', normalForm_dual_orthogonal_last, ist_iso, posdef), `NF.P0`, `NF.Ref`, `NF.Wn`, `NF.aa`, `NF.R`, `FlagD.InN`, `HermLat.latL` (= (Lambda+X(F)) cap (X(F)+X(F'))^perp), `HL.invVol` (infinite index read as 0). STATEMENT-READ.
- M2 (definite quotient model): fixed. Now (X(F_u)+E z_u)^perp = W (+) X(F_u) with W totally positive definite, per `DegAsm.IsEmb` and `Mass.PD` (SR).
- M3 (L6 Step 3, positivity wrongly attributed to `WeightInf.main`): fixed. Replaced by the three facts `WeightInf.main` states and the proof uses (0 <= omega(t) <= omega_N, infimum property). SR.
- M4 (concentration tie: "finite adeles"; local redefinition): fixed. Refers to the definition before res:P8.S5.R11.L6 and recalls psi on the full adele ring A_F (`IsCharAF`: continuous, unitary, trivial on F, non-trivial; `IsStdChar`: archimedean normalisation). SR.
- m1 (L1(d), lattice-sum method): fixed. Method rewritten (cells of side 1/2, product separation, coordinatewise sum <= 18R per real coordinate); pointer `Formalism.MainNotions.LatticeSumConvergence.LatSum_holds` added (PROOF-READ via `WeightedLatticeSum.latSum`).
- m2 (L1(d), integrality of labels; unused hypothesis log f <= r_S^2): fixed. Reason and pointer `labFacts_conc` (PR; via `minorInt_conc`, unimodular row lattice). Hypotheses actually used by `final_arith` listed.
- m3 (D_b upper bound filed in the Ledger): fixed. One sentence with pointers `localNorm_le_height_sq` (PR), `PairsLab.norms_of_relevant` (PR). Ledger (5) is restricted to the lower bounds (entry `DegCnt.Absorb.exists_absorbing_ideal`).
- m4 (identity-type argument hidden in Ledger (9)): fixed. Steps (2)-(4) written with pointers `BridgeLemma.id_unit` (PR, Kronecker), `id_cong` (PR, pairing with z_u), `id_root` (SR). Steps (1) `id_scal` and (5) `id_lift` stay in Ledger (9), now named there.
- m5 (C_0^sharp >= 0 stronger than TypeP; explicit vs chosen threshold): fixed. Remark `rem:P8.S6.R05.form` added.
- m6 (totality conventions): fixed. Sentence in (T1) on non-summable `part`; remark after D1 on natural subtraction in e(l), the negative base for C<0 (never used), and 0 <= j(t) <= r_S.
- m7 (Trip without j): fixed ("both with j = r_S", per `PerRowC`).
- m8 (wrong cross-reference "normal forms used in L3"): fixed. Distinguishes the pair normal form `S6.NFFull` (property D_j != 0 used in (c)) from the term normal forms of L6.
- m9 (L1(e) main line): fixed. Fibre bound Gamma_1 w_u(Lambda) <= #fibre(Lambda) stated (from `dimFormC_of`, PR).
- m10 (notation/exposition): fixed. (S3) with Id; K'' described as the sum over all degenerate terms; stray ";," removed in Ledger (4); source of N(d) = rd_E^{2f} given (d_E = d_F^2 in the numerical data; `PFHost_of_data`, PR).

### DELEGATED TO THE FORMALIZATION (additions by the referee)
25. `Formalism.L2.SG.KappaOffDiagonal.labFacts_conc` — PROOF-READ; integrality of the label entries (pairings of vectors of a unimodular lattice), delta_0 = 1, vanishing beyond j.
26. `Formalism.MainNotions.LatticeSumConvergence.LatSum_holds` — PROOF-READ (via `WeightedLatticeSum.latSum`); cell counting for a product-separated point set, coordinatewise geometric sums.
27. `Formalism.MainNotions.BridgeLemma.id_unit` — PROOF-READ; integrality of c, then Kronecker's theorem.
28. `Formalism.MainNotions.BridgeLemma.id_cong` — PROOF-READ; one pairing computation with z_u and primality of P.
29. `Formalism.MainNotions.BridgeLemma.id_root` — STATEMENT-READ (30 lines); roots of unity congruent to 1 modulo primes over two distinct rational primes.
30. `Formalism.L2.SG.KappaOffDiagonal.localNorm_le_height_sq` — PROOF-READ; the L1(c) estimate at an index l of the support.

## CLOSURE (closing editor, job P8_S5_h+1, 2026-11-30)

Ledger remark `rem:P8.S6.R05.ledger` had 9 items. Three are resolved by new lemmas (kind 4): old (1) by
`res:P8.S6.R05.L8`, old (5) by `res:P8.S6.R05.L9`, old (7) by `res:P8.S6.R05.L10` and `res:P8.S6.R05.L11`.
Six remain open; the remark was rewritten (items renumbered (1) to (6): old (2)->(1), (3)->(2), (4)->(3),
(6)->(4), (8)->(5), (9)->(6)), with sizes, and all in-file references were renumbered. The proof of
`res:P8.S6.R05.L2` was rewritten to reduce the norm expansion to the criterion `res:P8.S2.R06` (i) and to prove
the stability of the degenerate set; it no longer cites the label `res:P8.S2.R06.Ledger` of another file.
No printed statement of an existing result was changed. Build: 27 pages (was 20), 0 undefined control sequences.

### Old item (1): dimension inequality Gamma_1 M(u) dim V_pi <= d_u — kind (4), REAL ARGUMENT WRITTEN
- New `res:P8.S6.R05.L8` (fibre bound Gamma_1 w_u(Lambda) <= |Cl_u(Lambda)|), placed before L1; L1(e) now sums it.
- Statement = Lean `PI.UnitaryDimensionFormula.FibreBound` (STATEMENT-READ): under `ConcTie X Y`, for Lambda in R(u),
  `Gam1 Y.TR * wRow D (X.Fu u) Lambda <= #fib`. Exactly the printed hypotheses (concentration tie).
- Lean read: `fibreBound_of` (PROOF-READ), `dimFormC_of_steps`, `dimFormC_of_three`, `dimFormC_of` (PROOF-READ),
  `orbitCount`, `kuStab` (PROOF-READ), `fibreCover` (PROOF-READ), `Transport`, `StabBound`, `IndexGe`, `KuStab`,
  `OrbitCount`, `fib`, `latS` (STATEMENT-READ), `transport_holds` (first 15 lines + statement), `stabBound_holds`
  (PROOF-READ), `indexGe` (PROOF-READ, wiring), `indexGe_of` (PROOF-READ), `gamma_one_eq_card` (PROOF-READ),
  `idxHom` (PROOF-READ), `NormCutK.Good`, `NormCutK.Par` (STATEMENT-READ), `NormCutK.colGood` (PROOF-READ, top),
  `NormCutK.colStab` (PROOF-READ), `NormCutK.levi_mul`, `NormCutK.unitriangular_reduction_of_mem_level`
  (STATEMENT-READ), `idxSurj_of_frame` (PROOF-READ), `idxSurj_of` (PROOF-READ), `IdxDAlg`, `IdxDAd`, `IdxDJacE`,
  `IdxDInt`, `fixV`, `epsX`, `IdxDFrame`, `IdxDMat`, `IdxDLevi`, `IdxDSig`, `IsSplitFrame`, `sMat` (STATEMENT-READ),
  `idxDFrame_of` (PROOF-READ, top), `S.wRow`, `autLz` (STATEMENT-READ), `Full` (structure, STATEMENT-READ).
- Not read: the proofs of `par_of_stab` (dom 19), `levi_mul`, `unitriangular_reduction_of_mem_level`, the instances
  `idxDMat_of`, `idxDLevi`, `frGram`. Step 3 (iii) of L8 describes the construction in `idxSurj_of` (split frame,
  integral matrices C, C' with C'C = 1, the element sMat) as read there; the existence of the split frame
  (`idxDFrame`) and of the integral lift (`IdxDMat`) are stated as the formalization provides them, with the reason
  for the lift (a lift of an invertible residue matrix has unit determinant).

### Old item (2): norm expansion on T_deg — kind (5), STILL OPEN (narrowed; now item (1))
- Lean read: `Pf.normExpDegC_holds`, `Pf.normExpDegC_of_leaves` (PROOF-READ), `NormCut.degLeftAct_of_PD`,
  `NormCut.degRightAct_holds`, `NormCut.leftActC'_of_PD`, `NormCut.rightActC'_holds`, `NormCut.colFreeAll`
  (PROOF-READ, wiring), `SatGram.LeftAct`, `SatGram.RightAct`, `SatGramActL.LeftActC'`, `SatGramActL.SMemLeft`,
  `Saturated.AutF` (STATEMENT-READ), `SatGramActL.left_action_of_local_data` (PROOF-READ, wiring).
  Not read: `left_action_three_families` (dom 16), `right_action_three_families` (dom 11), `sMemLeft_holds` (72 lines).
- Action: the proof of L2 now applies `res:P8.S2.R06` (i) (printed criterion, proved there), says that (N1), (N2) do
  not involve S, and proves the stability of T_deg under the actions (Z-hat(F_u, beta F') = Z-hat(F_u, F') since
  beta fixes e_a, z_u; conjugation of N_Lambda(F_u) by beta; invariance under unitriangular frame changes; pointer
  `sMemLeft_holds`, STATEMENT-READ, argument written). What remains is (N1), (N2) and the construction of the two
  actions for the column data of u, which are the same as for T_gen and T_ng (the open item recorded in P8_S2_b).

### Old items (3), (4), (6), (8), (9) — kind (5), STILL OPEN (now items (2), (3), (4), (5), (6))
- Rewritten with entry points and sizes (dominated subtree and cone, from `rhx.py show` and `rhq.py reachcount`):
  volumes (`integralUnipotent_covolume_finite_bounded` dom 55, `integralStabiliser_covolume_le_indexWeight` dom 84,
  `covolume_referenceLattice_stabiliser_bounds` dom 194, `termAmplitude_le_covolume_localAmplitudes` dom 57);
  archimedean (`localDataTailBound_closedForm_largeGaps` dom 41, cone 4070; `amplitude_hsNorm_le_degreeBound_realPlace`
  dom 294; `localBound_productOverPlaces_label` dom 13); per-row count (`perRowC` dom 599, cone 2172); genus mean
  (`PairMean.main` dom 134, `Mass.MaxFormula.main` dom 25); normal forms (`Final.S6.normalForm` cone 124,
  `isIdentity_of_equal_flags` with `id_scal` cone 44 and `id_lift` cone 429, `exists_adaptedNormalForm_relevantTerm`
  cone 719, `adaptedNormalForm_gives_real_normal_form` dom 63). Not resolvable in this run (size).

### Old item (5): lower bounds 1 <= Delta(t), 1 <= D_b(t) — kind (4), REAL ARGUMENT WRITTEN
- New `res:P8.S6.R05.L9` (integrality of the minors), placed after L1; L7 Step 2 cites it.
- Lean first root `GlobalTheory.TypeAsm.PairsLab.norms_of_relevant` (PROOF-READ): under HostC, NFExC, LabC, TermC
  and KTwoHypotheses, for t in relSet: 1 <= k2Del, 1 <= DbL, and the two upper bounds. The printed L9 is a correctly
  proved stronger form of the lower bounds: (a) and 1 <= D_b(t) need nothing beyond (T1); 1 <= Delta(t) needs
  Delta(t) != 0, which L1(c) gives under KH. The upper bounds stay in L1(c) and L7 Step 2 (unchanged).
- Route differs from the Lean (said in the proof): the Lean computes with an adapted normal form
  (`DegCnt.Absorb.exists_absorbing_ideal`, PROOF-READ first 40 lines; `exists_ideal`, PROOF-READ;
  `Dl_mul_mem_one_of_mem_ipow`, PROOF-READ; `prod_mul_Dl_mul_star_prod_mem_one`, STATEMENT-READ (private);
  `HermLat.IsFramed`, `IsFrame`, `lead`, `NF`, `NF.aa`, `NF.IsTerm`, `TypeAsm.LabC`, `NFExC`, `TermC` STATEMENT-READ);
  the paper applies the same determinant computation directly to the frames of F_u and F'_t, using only the frame
  condition (iii) of (O2) for both flags in Lambda_t (row lattice; carrier) and the unimodularity of Lambda_t.

### Old item (7): rows versus genus sums — kind (4), REAL ARGUMENT WRITTEN
- New `res:P8.S6.R05.L10` (gluing along a primitive vector; general lattice statement) and `res:P8.S6.R05.L11`
  (row lattices and the genus of the definite part), placed before L7; L7 Steps 3 and 5 cite them.
- L10 = Lean `GlobalTheory.Mass.RowMean.main` (PROOF-READ): hypotheses IsCMUnram K, h hermitian, T prime with every
  P | T of norm T and T not in P^2, h z z = -T, U = z^perp, PD(h|U), L0 integral with dual/L0 = O/T, phi invariant;
  conclusion orbSum over Stab(z) = (T-1)^{fDeg K} orbSum over the genus. Printed (b) is this statement; printed (a)
  is `fibre_card` (PROOF-READ). Sub-lemmas: `cyclic_of_genus`, `card_classes`, `orbSum_fibre_equiv`, `resZ_bijective`,
  `orbSum` (STATEMENT-READ); `glue_spec`, `exists_eq_glue` (seen in `fibre_card`, not opened). The count (T-1)^f of
  b mod T with b b-bar = c is written (splitting of O_E/T into f pairs of F_T exchanged by the involution).
- L11 (b) = Lean `GlobalTheory.T.rowsGenus_weightedSumComparison` (statement `TypeAsm.RowsOrbC`, STATEMENT-READ),
  proof `GlobalTheory.RowsOrb.rowsOrbC` (PROOF-READ); L11 (a) = `GlobalTheory.T.base_lattice_construction_holds`
  (statement `LatticeNormalizationCondition`, STATEMENT-READ). Hypotheses: Std (= KH for some constants), a definite
  quotient model (IsEmb), phi invariant, Lambda_0 in R(u); exactly as printed.
- Sub-lemmas read: `RowsOrb.Wb`, `hb`, `zb`, `Ub`, `Lmap`, `Gz` (STATEMENT-READ, HbApply.lean);
  `Basic.lmap_basic` (PROOF-READ), `Basic.lmap_unimod` (PROOF-READ, first 30 of 94 lines: uses the splitting
  `Y.split`), `exists_row_of_unimod` (PROOF-READ), `Glue.glue_isLattice_unimodular` (PROOF-READ),
  `ExGenus.mem_genus_of_isUnimodular` (PROOF-READ), `Mass.UnimodLoc.exists_isom_of_isUnimodularAt` (STATEMENT-READ;
  local uniqueness of unimodular hermitian lattices, Jacobowitz), `rows_eq_of_conj` (PROOF-READ),
  `card_autLz`, `exists_gz_lmap`, `anisotropicOrthogonal_isometric_definiteModel`,
  `definiteQuotientLattice_eq_image_anisotropicPart`, `Saturated.IsSplitRow`, `Full.split` (STATEMENT-READ).
  Not read: proofs of `card_autLz` (dom 24) and `exists_gz_lmap` (dom 10); the paper's arguments for them (Step 3,
  case Lambda_1 = Lambda_2, and the first sentence of Step 2) are written from the construction in `rows_eq_of_conj`
  and the definition of autLz; that this is also the Lean route of `card_autLz` is INFERRED, the mathematics is
  written in full.
- The splitting of the row lattices is clause (4) of the reduction datum (`res:P14.S4.D01b`), available in (T1).

### Items addressed to the editors (D)
None in this evidence file (no line addressed to "the editors").

### Flagged proofs (C)
None: audit_P8_f has `needs_proof_repair: none` for P8.S6.R05; the referee report's findings were all repaired.

### DELEGATED TO THE FORMALIZATION (additions by the closing editor)
31. `PI.UnitaryDimensionFormula.kuStab` — PROOF-READ — K_u preserves the lattice of h (one line of group algebra).
32. `PI.UnitaryDimensionFormula.transport_holds` — STATEMENT-READ (+15 lines) — Lambda(gamma_f h) = gamma Lambda(h).
33. `PI.UnitaryDimensionFormula.fibreCover` — PROOF-READ — uniqueness of the representative in R(u).
34. `PI.UnitaryDimensionFormula.stabBound_holds` — PROOF-READ — injectivity of gamma -> induced map (argument written).
35. `PI.UnitaryDimensionFormula.NormCutK.colGood` — PROOF-READ (top; `par_of_stab` STATEMENT-READ) — orthogonality modulo g.
36. `PI.UnitaryDimensionFormula.NormCutK.levi_mul`, `PI.UnitaryDimensionFormula.idxHom` — STATEMENT-READ / PROOF-READ — block multiplicativity.
37. `PI.UnitaryDimensionFormula.NormCutK.unitriangular_reduction_of_mem_level` — STATEMENT-READ (35 lines) — K_2 is unitriangular modulo g on the beta block.
38. `PI.UnitaryDimensionFormula.indexGe_of`, `gamma_one_eq_card`, `orbitCount`, `fibreBound_of`, `dimFormC_of` — PROOF-READ — counting steps written in the text.
39. `PI.UnitaryDimensionFormula.idxDFrame`, `idxSurj_of`, `idxSurj_of_frame` — STATEMENT-READ / PROOF-READ — the construction of the lift is written in the text (the idea is on the page; not a routine pointer).
40. `Formalism.L2.SG.Pf.SatGramActL.sMemLeft_holds` — STATEMENT-READ (72 lines) — invariance of G and of identity type (argument written).
41. `GlobalTheory.Mass.RowMean.cyclic_of_genus` — STATEMENT-READ (95 lines) — the discriminant module is a genus invariant.
42. `GlobalTheory.Mass.RowMean.fibre_card`, `card_classes`, `resZ_bijective`, `orbSum_fibre_equiv`, `main` — PROOF-READ / STATEMENT-READ — gluing count and orbit-stabiliser (arguments written).
43. `GlobalTheory.T.anisotropicOrthogonal_isometric_definiteModel`, `definiteQuotientLattice_eq_image_anisotropicPart` — STATEMENT-READ — projection along X(F_u) between two complements (argument written).
44. `GlobalTheory.T.orbit_lattice_unimodular_and_primitive`, `base_lattice_construction_holds`, `exists_row_of_unimodular_lattice_primitive_vector`, `rows_eq_of_stabilizer_conjugate_lattices`, `card_row_automorphisms_eq_lattice_stabilizer`, `GlobalTheory.RowsOrb.exists_gz_lmap`, `Glue.glue_isLattice_unimodular`, `ExGenus.mem_genus_of_isUnimodular`, `rowsOrbC` — see above — arguments written in L11.
45. `GlobalTheory.Mass.UnimodLoc.exists_isom_of_isUnimodularAt` — STATEMENT-READ — classical (Jacobowitz 1962), proved in the formalization; Appendix A request filed.

### Build after closure
`build_section.py ... --name P8_S6_a_close`: OK, 27 pages, 0 undefined control sequences, 0 multiply defined
labels, 0 overfull boxes > 10pt; 58 undefined references (other files; every \cref target is in the label index
or in this file).


## CLOSURE (PASS 2)

Ledger remark `rem:P8.S6.R05.ledger` had 6 open items at the end of Pass 1:
- **Old item (1)** (`normExpDegC_holds`): **RESOLVED, kind (1) WRITTEN ELSEWHERE**. Proved in Pass 2 of
  `P8_S2_b.tex` as `res:P8.S2.R06.L4` (incorporating `res:P8.S2.R06.L1`–`L3`), explicitly including
  $S=\mathfrak T_{\deg}$. Verified in `P8_S2_b.tex` and `P8_S2_a.tex` (`res:P8.S2.R04`) that `(T1)` +
  concentration tie `(T5)` + reduction datum clause `(1)` of `res:P14.S4.D01b` (`LevelSubgroupCharacter`)
  satisfy all hypotheses of `res:P8.S2.R04`. Rewrote proof of `res:P8.S6.R05.L2` to cite `res:P8.S2.R06.L4`
  and dropped old item (1).
- **Old item (2)** (three volume statements of `L6` Steps 2, 5, 6): **STILL OPEN, narrowed to item (1)**.
  Added explicit entry-point links in `L6` Steps 2, 5, 6 (cones 862 to 2,692).
- **Old item (3)** (archimedean estimates of `L6` Steps 1, 7, 8): **PARTIALLY RESOLVED -> narrowed to item (2)**.
  Resolved Step 8 (`GlobalTheory.T.localBound_productOverPlaces_label`, cone 979) in full as new Lemma
  `res:P8.S6.R05.L15` ("Product bound over the archimedean places", kind 4). Narrowed Ledger item (2) to
  Steps 1 and 7 (`localDataTailBound_closedForm_largeGaps` cone 4,070;
  `amplitude_hsNorm_le_degreeBound_realPlace` cone 2,434).
- **Old item (4)** (per-row count `perRowC` in `L7` Step 4): **STILL OPEN, renumbered item (3)** (dom 599,
  cone 2,172).
- **Old item (5)** (genus mean of triples and maximal-lattice mass formula in `L7` Step 5): **RESOLVED,
  kind (4) REAL ARGUMENT WRITTEN**. Added `res:P8.S6.R05.L16` ("Mass formula for maximal hermitian lattices",
  `MaxFormula.main`) and `res:P8.S6.R05.L17` ("Genus mean of embedded datum triples", `PairMean.main` /
  `PairsRow.main`, cone 1,169). Updated `L7` Step 5 to cite `L16` and `L17`; dropped old item (5).
- **Old item (6)** (normal forms of relevant degenerate terms in `L1(b)` and `L6` Steps 3–4): **RESOLVED,
  kind (4) REAL ARGUMENT WRITTEN**. Added `res:P8.S6.R05.L12` ("Normal forms of a pair of flags and
  equal-flag identity"), `res:P8.S6.R05.L13` ("Adapted normal forms of relevant degenerate terms"), and
  `res:P8.S6.R05.L14` ("Real normal forms at the archimedean places"). Updated `L1(b)` and `L6` Steps 3–4;
  dropped old item (6).

### Lean declarations read in Pass 2
- PROOF-READ: `Formalism.L2.SG.RowsConc.ConcTie`, `Formalism.L2.SG.RowsConc.normExpSatTied_holds`,
  `Formalism.L2.SG.Pf.normExpDegC_holds`, `Formalism.L2.SG.KappaOffDiagonal.exists_nfFull_of_relevant_of_G_eq_zero`,
  `Formalism.HermitianLatticeCounting.P.existsNormalForm`, `P.normalFormMeetNeBot`, `P.nFCaseA_of_lastVectorNotMemSup`,
  `Formalism.L2.SG.KappaOffDiagonal.isIdentity_of_equal_flags` (complete, lines 20–70),
  `Formalism.MainNotions.BridgeLemma.id_scal` + `scal_step` + `scal_alg`,
  `Formalism.MainNotions.BridgeLemma.id_lift` + `lift_gen` (lines 39–239),
  `GlobalTheory.TypeAsm.NFEx.nfExC` + `decomp` + `toPt`, `GlobalTheory.DegCnt.RatNormal.exists_nf`,
  `GlobalTheory.DegAsm.adapt_invariants`, `GlobalTheory.TypeAsm.labC`,
  `GlobalTheory.TypeAsm.frameC_holds` (complete, lines 165–517),
  `GlobalTheory.TypeAsm.prodC_holds` + `prod_degBd_le_explicit` + `prod_fold_inv_le` + `const_loss_le` + `size_loss_le`,
  `GlobalTheory.Mass.MaxFormula.main` + `localMassFactor_eq_of_mem_badPrimes` + `lamG_eq_lamMax`,
  `Formalism.HermitianLattices.Ext.L3.massConst_all`,
  `GlobalTheory.PairsRow.main`, `GlobalTheory.DegCnt.PairMean.main` (complete), `GlobalTheory.DegCnt.PrimGenus.main`,
  `GlobalTheory.Mass.PrimMean.main`, `GlobalTheory.DegCnt.FixDisc.main` + `FixDisc.core`,
  `GlobalTheory.IsoCount.isoCnt`, `GlobalTheory.DegCnt.FixedSpaceCount.main` + `dat_count` + `sub_count`,
  `GlobalTheory.PairNoFix.main`, `GlobalTheory.TypeAsm.rowsMean`.
- STATEMENT-READ: `Formalism.HermitianLattices.Ext.L3.localMassFactor_of_valuation_eq_zero`,
  `Formalism.L2.SG.Pf.Cnt.jordan_splitting_exists`,
  `GlobalTheory.T.jordan_exponents_maximal_hermitian_lattice_bad_prime`,
  `GlobalTheory.T.discriminantModule_isometries_eq_normOne_residues`,
  `GlobalTheory.T.hermitianGenusMass_eq_orbitStabilizerMass`,
  `GlobalTheory.T.few_orbits_subspaces_hermitian_lattice_discriminant`,
  `GlobalTheory.T.orbitStabilizerMass_subspace_cyclicDiscriminant_le`,
  `GlobalTheory.T.mass_integralLattices_discriminantOrder_le`,
  `GlobalTheory.T.mass_genus_cyclicDiscriminant_splitPrime`,
  `Formalism.HermitianLatticeCounting.S6.NFFull`, `NFShape`,
  `GlobalTheory.DegVol.IsFrameOf`, `GlobalTheory.Amp.IsNormal0`, `DeOK`, `degBd`, `sgV`, `Dj`, `BlockAnti`,
  `GlobalTheory.Mass.qIn`, `badP`, `lamMax`, `IsMaxLat`, `GlobalTheory.DegCnt.Trip`, `IsDat`.

### DELEGATED TO THE FORMALIZATION (Pass 2 additions)
46. `Formalism.MainNotions.BridgeLemma.l_frame`, `l_iso`, `l_adj` — STATEMENT-READ — localisation
    integrality of $U_0$, isotropic integral retraction $P$, and formal $h$-adjoint $N_1$ of $N_0$ on
    the unimodular lattice $\Lambda$.
47. `GlobalTheory.T.realPointGramMinorsAgree_proof` — STATEMENT-READ — equality of local archimedean
    Gram minor norms in coordinates $\mathcal C$ with $\rd_E^{-2e(l)}|\tau(D_l)|$.
48. `Formalism.HermitianLattices.Ext.L3.localMassFactor_of_valuation_eq_zero` — STATEMENT-READ — local
    mass factor equals $1$ at every prime where $M$ is unimodular.
49. `Formalism.L2.SG.Pf.Cnt.jordan_splitting_exists`, `GlobalTheory.T.jordan_exponents_maximal_hermitian_lattice_bad_prime`,
    `GlobalTheory.T.discriminantModule_isometries_eq_normOne_residues` — STATEMENT-READ — Jordan splitting
    of maximal integral lattices at an inert bad prime (one valuation-$1$ block of rank $1$, automorphism
    order $q_{\mathfrak P}+1$).
50. `GlobalTheory.T.few_orbits_subspaces_hermitian_lattice_discriminant`,
    `orbitStabilizerMass_subspace_cyclicDiscriminant_le`, `mass_integralLattices_discriminantOrder_le`,
    `mass_genus_cyclicDiscriminant_splitPrime`, `hermitianGenusMass_eq_orbitStabilizerMass` — STATEMENT-READ —
    orbit bound $n^{1+\log_2(2f)}$, subspace/orthogonal splitting of orbit sums, and discriminant mass
    bounds feeding Steps~3--4 of `res:P8.S6.R05.L17`.

### Build after Pass 2
`build_section.py ... --name P8_S6_a_close`: OK, 33 pages (+6 over Pass 1's 27 pages), 0 undefined control
sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 4pt), 73 undefined references (all
external or new cross-refs to `P8_S2_b`, `P5_S3`, `P14_S4_d`).


## PASS 2 REFEREE

Pass 2 referee checked all Pass 2 added/changed results (`res:P8.S6.R05.L12`, `res:P8.S6.R05.L1`, `res:P8.S6.R05.L2`, `res:P8.S6.R05.L13`, `res:P8.S6.R05.L14`, `res:P8.S6.R05.L15`, `res:P8.S6.R05.L6`, `res:P8.S6.R05.L16`, `res:P8.S6.R05.L17`, `res:P8.S6.R05.L7`, `rem:P8.S6.R05.ledger`) against the Lean source (`exists_nfFull_of_relevant_of_G_eq_zero`, `NFFull`, `NFShape`, `id_scal`, `id_lift`, `l_frame`, `l_iso`, `l_adj`, `isIdentity_of_equal_flags`, `exists_adaptedNormalForm_relevantTerm`, `adaptedNormalForm_normsMinors_eq_label`, `adapt_invariants`, `adaptedNormalForm_gives_real_normal_form`, `FrameC`, `IsFrameOf`, `IsNormal0`, `localBound_productOverPlaces_label`, `ProdC`, `prodC_holds`, `degBd`, `MaxFormula.main`, `PairMean.main`, `PairsRow.main`, `FixedSpaceCount.main`, `PairNoFix.main`, `PrimGenus.main`, `FixDisc.main`, `pairBd`).

Repairs applied in `P8_S6_a.tex`:
- `res:P8.S6.R05.L12` (b): clarified "relevant pair of flags $(F,F')$".
- `res:P8.S6.R05.L14`: fixed "conjugating by $n_{2,\tau}$" -> "left multiplication by $n_{2,\tau}$", fixed the inverted exponents on $2\mathsf v$ to match `IsFrameOf`, and changed `up to a unit scalar \tau(c_N)` to `up to a scalar c\in\C with \abs{c}=1` (`IsNormal0`).
- `res:P8.S6.R05.L15` and `res:P8.S6.R05.L6` Steps 8–9: resolved the symbol clash on $P$ (point vs $\sqrt{\Delta(\mathfrak t)}$) by renaming the scalar to $P_\Delta$, and removed the forward reference into the proof of `L6` by defining $\mathrm{dB}_\tau$ explicitly in `L15`.

Post-repair build `P8_S6_a_g`: OK, 33 pages, 0 undefined control sequences, 0 multiply defined labels.


## AUDIT REPAIR (job R1_P8_S6_a, 2026-12-02)

Scope: the two Ledger remarks left by the statement audit C2P8_c (`reviews/audit_C2P8_c.md`) after `res:P8.S6.R05.L12` and `res:P8.S6.R05.L14`. Both proofs now cover the corrected statements; both Ledger remarks (`rem:P8.S6.R05.L12.ledger`, `rem:P8.S6.R05.L14.ledger`) were deleted. The statements were not changed (the auditor's corrections agree with the Lean read below). No other result of the file was touched.

### res:P8.S6.R05.L12 (a): the clauses on V_0

Lean read:
- `Formalism.L2.SG.KappaOffDiagonal.exists_nfFull_of_relevant_of_G_eq_zero` — PROOF-READ (calls `Final.S6.normalForm` with positivity `nf_pos`/`p_posX`, relevance `nf_rel`, `nf_G`).
- `Formalism.HermitianLatticeCounting.S6.NFFull`, `NFShape`, `V0`, `II`, `FlagD`, `FlagD.Aniso`, `FlagD.PosDefAt`, `Dl`, `Gval`, `JointSpanRadical`, `JointSpanComplement`, `NFDj`, `NFAbsC` — STATEMENT-READ (definitions; `V0 = X + X' + span{z, z'}`, no intersection with I^perp, as the audit says).
- `Formalism.HermitianLatticeCounting.Final.S6.normalForm`, `Formalism.HermitianLatticeCounting.P.existsNormalForm` — PROOF-READ (both cases end in `nf_full`).
- `Formalism.HermitianLatticeCounting.P.nf_full` — PROOF-READ: NFFull is derived from NFShape plus anisotropy of both flags via `leadingMinorNeZero`, `normSqScalarMulEq`, `jointSpanRadical` (applied to (F,F') and to (F',F) with c^{-1}), `jointSpanComplement` (both orders), `Dl_swap`, `II_comm`, `jointSpan_comm`.
- `Formalism.HermitianLatticeCounting.P.jointSpanRadical` — PROOF-READ (V0 = (X+X') + Ez by `jointSpan_eq`; radical via `Dl_injL` on the X_j(F') component and pairing with z; dimension via X+X' = X + X_j(F'), X ∩ X_j(F') = 0, z not in X+X').
- `Formalism.HermitianLatticeCounting.P.jointSpanComplement` — PROOF-READ (solve with `Dl_solveL`, then `perp_sup`, `pairing_lastVector_right_eq_zero`).
- `Formalism.HermitianLatticeCounting.P.lastVectorNotMemSup` — PROOF-READ.
- `Formalism.HermitianLatticeCounting.P.leadingMinorNeZero`, `normSqScalarMulEq` — PROOF-READ (these give D_j != 0 and c c̄ T = T', already in the printed proof).
- `Formalism.HermitianLatticeCounting.P.isAnisotropicOfPosDef` — PROOF-READ; `Formalism.MainNotions.LatticeGluingRadicals.p_posX`, `Formalism.MainNotions.KappaEndpoints.nf_pos` — STATEMENT-READ (positivity of every lifted flag of positive level).
- `Formalism.HermitianLatticeCounting.P.Dl_solveL`, `Dl_injL`, `Dl_zeroL`, `Dl_swap`, `pairing_eq_zero_of_mem_jointSpan`, `pairing_lastVector_right_eq_zero`, `jointSpan_eq` — PROOF-READ (short).

Added to the proof of (a): a paragraph "The clauses on V_0" with (i) anisotropy (cited as Step 1 of the proof of `res:P8.S2.R05.L5`, which uses only the signature of V at a complex place and positivity of the level; pointers `p_posX`, `isAnisotropicOfPosDef`), (ii) z not in X+X' (computation shown); then dimension r_S+j+1, the orthogonality characterisations in X(F_u) and X(F'_t), the radical (= I), and the two congruences, each with its computation; final pointers `jointSpanRadical`, `jointSpanComplement`, `nf_full`. Remarked that these are (NP1)-(NP3) of `res:P8.S2.R05.L5` plus the X(F'_t) analogue. The L12 argument is written directly rather than by citing `res:P8.S2.R05.L5`, because that lemma is stated under the hypotheses of `res:P8.S2.R04`, which (T1) does not include.

Remains: nothing for the V_0 clauses. (The rest of the printed proof of (a), (b), (c) is unchanged; the audit found no gap there beyond the V_0 clauses.)

### res:P8.S6.R05.L14: (Fr1)-(Fr5)

Lean read:
- `GlobalTheory.T.adaptedNormalForm_gives_real_normal_form` — PROOF-READ (= `frameC_holds`).
- `GlobalTheory.TypeAsm.FrameC` — STATEMENT-READ; `GlobalTheory.TypeAsm.frameC_holds` — PROOF-READ in full (lines 165-517): dual frames by `L_duals` twice (second time with c_N iota_b), orthogonality of the duals to z, `L_ratIso` twice (m2 for N_F, mA for gamma^{-1} N_F'), matrices `nOf` by `L_mat`, n1 = [mA^{-1}], g = [mA][gamma^{-1}][m2^{-1}], n2 = [m2], membership in Nset by `L_nset`, (Fr3) from `L_frame`, (Fr2) from `zTr`, c = tau(c_N)^{-1}, BlockAnti from `L_block` after computing Zr(g) on the j x j block. Neither relevance of t nor the hypothesis `Std` is used.
- `GlobalTheory.DegVol.IsFrameOf`, `GlobalTheory.DegVol.IsReal`, `GlobalTheory.Amp.IsNormal0`, `GlobalTheory.Amp.BlockAnti`, `GlobalTheory.Amp.Zr`, `GlobalTheory.Amp.XstJ`, `Formalism.QuantumDeterminants.Nset`, `Hpk`, `herm`, `UH`, `eI`, `esI`, `inWb`, `Tz`, `GlobalTheory.DegCnt.NF`, `GlobalTheory.DegAsm.Adapt`, `SameGr`, `GlobalTheory.TypeAsm.AdT`, `phiV`, `gamT`, `Formalism.L2.SG.LocWSOf.zB`, `ZTr`, `Formalism.MainNotions.S.Loc.Pt`, `Pt.mat`, `ptEntryL` — STATEMENT-READ (definitions).
- `GlobalTheory.T.dualVectors_normalForm_mem_secondFlag` = `GlobalTheory.dual_vectors_in_second_flag` — PROOF-READ.
- `GlobalTheory.T.exists_isometry_hermFrame_unipotent` = `GlobalTheory.RatIsoFrame.exists_isometry_frame_unipotent` — PROOF-READ (top level; construction `rmap` = frame map on span(e',f',z') plus w -> w - sum h(w,f_b) e_b on the complement, read from `crd`, `nil`, `rmap`; the lemmas `rmap_isom`, `rmap_vals`, `rmap_perp`, `tri_map`, `tri_span` STATEMENT-READ).
- `GlobalTheory.T.realMatrix_mem_besselUnipotent_of_frame` = `GlobalTheory.DegVol.FrameUnip.mem_Nset` — PROOF-READ (projection P(u) = u - sum H(u, Phi e_a) Phi f_a for the middle columns).
- `GlobalTheory.T.exists_blockAntidiagonal_scaled_pairing_matrix` = `GlobalTheory.Amp.BlockFrame.blockAnti_scaled_pairing` — PROOF-READ (beta = block index below j, sup+1 above; Z = diag * (S W^T)^sigma * diag).
- `GlobalTheory.SgLoc.PtAlg.isUnit_det` — STATEMENT-READ.
- `GlobalTheory.TypeAsm.GramPf.phiV_add`, `phiV_smul`, `phiV_herm`, `phiV_span`, `gamT_act`, `gamT_mem` — PROOF-READ (short).
- `GlobalTheory.T.besselModel_hyperbolicBasis_scaled` = `GlobalTheory.TypeAsm.FramePf.phiV_frame` — PROOF-READ (from the defining property of the coordinate choice `C.isT`).
- `GlobalTheory.T.besselModel_linearMap_matrix_exists` — STATEMENT-READ.
- `Formalism.L2.SG.Pf.zTr`, `Formalism.L2.SG.Pf.Choice.zTr_of` — PROOF-READ (T_z = Tu u from h(z_u,z_u) = -Tu u).
- `Formalism.L2.SG.LoopTerm.embS_star'` — STATEMENT-READ (tau commutes with conjugation; no KH hypothesis).

Replaced the proof sketch by a complete proof in five steps: Step 0 properties (C1)-(C5) of the coordinate choice ((C1)-(C4) routine pointers to the construction; (C5), matrices of rational isometries satisfying (U) lie in N_{k,r_S}, argued with the projection P); Step 1 dual frames f^N, f^M (written out, invertibility of the pairing block from the block anti-diagonal shape of the local point, `res:P8.S5.R14.D1` (d)); Step 2 the extension property (written out: frame map on U', w -> w - sum h(w,f_b)e_b on U'^perp, condition (U) for m and m^{-1}) applied to give m2 and mA; Step 3 the matrices and gamma_tau^{-1} = n1 g n2; Step 4 (Fr1)-(Fr4) by computation (c = tau(c_N)^{-1}); Step 5 beta and (Fr5) by the computation Z_ab = (2v)^{-(2r_S-a-b)} tau(w_N(b,a)) s_a. The proof says that relevance and KH are not used, so the parenthetical "every term" is covered.

Remains: nothing. The properties (C1)-(C4) of the coordinate choice are stated with pointers to the Lean lemmas that derive them from the construction of the coordinates (the paper's statement of L14 introduces the coordinate choice only in words; this was already the case before the repair).

### Build
`build_section.py ... --name P8_S6_a_rep`: OK, 38 pages, 0 undefined control sequences, 0 multiply defined labels, 1 overfull box > 10pt (53pt, the pre-existing display of dB_tau in L15), 78 undefined references (all to other files; the only one not in `label_index.tsv` is the pre-existing `eq:P8.S2.R06.normexp`).

## EDITORIAL, 2 DEC 2026

- Appendix A citation. `res:A.4.40`~(c), and (d) for the genus, in Step~2 of the proof of `res:P8.S6.R05.L11` (Jacobowitz bibliographic reference dropped, name kept); hypotheses: E/E^+ CM and unramified at the finite places (K7), unimodular = self-dual.
- Requests. FROM P8_S2_a pass 2: applied: the proof of `res:P8.S6.R05.L12`~(a) now states that its first clauses (D_j != 0, X(F) = X_j(F) + I for both flags, z' - c z in X + X', c cbar = 1) are `res:P8.S2.R05.L5` for u' = u. Lean read: `Formalism.L2.SG.KappaOffDiagonal.exists_nfFull_of_relevant_of_G_eq_zero` and `PI.SchurPlaces.nfRat` (src): both rest on `Formalism.HermitianLatticeCounting.Final.S6.normalForm` with no analytic hypothesis; the printed proof of R05.L5 uses only `res:P8.S2.R05.L2` and the signature. FROM P8_S2_a pass 1: already satisfied (Ledger item (6) is now L12). FROM P8_S2_b: already satisfied (the proof of `res:P8.S6.R05.L2` applies `res:P8.S2.R06.L4` with S = T_deg).
- No printed statement changed.
Build `--name P8_S6_a_ed2`: OK, 38 pages, 0 undefined control sequences, 0 multiply defined labels; every \cref target of the file exists in some section file (checked by script).


## CLOSURE (PASS 3)

Pass 3 closing editor (2026-12-05). Ledger remark `rem:P8.S6.R05.ledger` entered Pass 3 with 3 open items `(1)`--`(3)`. Items `(1)`, the Step~7 half of `(2)`, and `(3)` are now completely closed by eight new numbered lemmas `res:P8.S6.R05.L18`--`res:P8.S6.R05.L25` (kind 4, real arguments written). Only the Step~1 half of old item `(2)` (the local Bessel data and two-sided majorant-length tail bound \eqref{eq:P8S6-tail}, cone 4,070) remains open in the narrowed single-item Ledger remark `rem:P8.S6.R05.ledger`. No existing printed theorem/lemma statement was altered.

### Old item (1): three volume statements of `res:P8.S6.R05.L6` (Steps 2, 5, 6) — kind (4), REAL ARGUMENT WRITTEN (CLOSED)
- Added `res:P8.S6.R05.L18` (*Covolume of the reference-lattice stabiliser*, first Lean root `GlobalTheory.T.covolume_referenceLattice_stabiliser_bounds`), `res:P8.S6.R05.L19` (*Covolumes of the integral unipotent group and integral term stabiliser*, first Lean root `GlobalTheory.T.integralUnipotent_covolume_finite_bounded`, part (b) `GlobalTheory.T.integralStabiliser_covolume_le_indexWeight`), and `res:P8.S6.R05.L20` (*Factorisation of the term amplitude*, first Lean root `GlobalTheory.T.termAmplitude_le_covolume_localAmplitudes`). Placed before `res:P8.S6.R05.L6`; updated Steps 2, 4, 5, 6, 9 of the proof of `L6`.
- Lean read:
  * PROOF-READ: `GlobalTheory.T.covolume_referenceLattice_stabiliser_bounds`, `GlobalTheory.DegVol.RefCov.covol_ref` (complete, lines 99--291), `GlobalTheory.T.integralUnipotent_covolume_finite_bounded`, `GlobalTheory.TypeAsm.covNC_holds` (complete, lines 61--118), `GlobalTheory.TypeAsm.covN_muNB_one`, `GlobalTheory.TypeAsm.covN_arith`, `GlobalTheory.T.integralStabiliser_covolume_le_indexWeight`, `GlobalTheory.TypeAsm.covTC_holds` (complete, lines 23--79), `GlobalTheory.T.hermitian_stabiliser_covolume_le`, `GlobalTheory.DegVol.Cov.cov_le` (complete, lines 52--127), `GlobalTheory.Amp.StabHaar.normalFormStabilizerMeasure_eq_any_normalForm`, `GlobalTheory.Amp.StabHaar.normalFormStabilizerMeasure_scalar_le`, `GlobalTheory.Amp.StabHaar.le_of_conj`, `GlobalTheory.T.termAmplitude_le_covolume_localAmplitudes`, `GlobalTheory.TypeAsm.factC_holds`, `GlobalTheory.TypeAsm.factC_of` (complete, lines 19--91), `GlobalTheory.T.normalisingConstantsProductHyp_proof`, `GlobalTheory.LocalConst.constC` (complete, lines 15--81), `GlobalTheory.T.orbitalIntegralTensorBoundHyp_proof`, `GlobalTheory.TensHS.tensC_holds`, `GlobalTheory.T.localHaarMeasures_pullback_realGroup`, `GlobalTheory.PullbackComparison.pullC_holds` (lines 333--422).
  * STATEMENT-READ: `GlobalTheory.DegVol.IsFrameOf`, `IsPlaces`, `realPts`, `IsFund`, `RP`, `GlobalTheory.Amp.lebR0`, `GlobalTheory.HermLat.IsUnimodMod`, `uPerp`, `dual`, `GlobalTheory.TypeAsm.CovNC`, `CovTC`, `FactC`, `PullC`, `TensC`, `ConstC`, `covN`, `FundR`, `GoodLoc`, `lossV`, `Std`, `Formalism.L2.SG.LocWSOf.muNB`, `Formalism.L2.SG.Pf.FormAllC`, `Formalism.QuantumDeterminants.conjM`, `GlobalTheory.IdealFund.exists_fund_ipow`, `GlobalTheory.SkewFund.exists_fund_skew`, `GlobalTheory.T.exists_fundamental_set_rows_middleSpace`, `GlobalTheory.T.measure_commonStabilizerCoords_box_image`, `GlobalTheory.T.layer_covolume_product_pow_two_sided_bounds`, `GlobalTheory.T.existsUnique_mul_mem_box_triangular_layers`, `GlobalTheory.DegVol.Cov.covol_of_act`.

### Old item (2): tail bound and local dyadic estimate of `res:P8.S6.R05.L6` (Steps 1 and 7) — PARTIALLY RESOLVED
- **Step 7 (`GlobalTheory.T.amplitude_hsNorm_le_degreeBound_realPlace`, dom 294) — kind (4), REAL ARGUMENT WRITTEN (CLOSED):**
  * Added preparatory paragraph (*Majorant lengths, flag Gram numbers, and normal-form stabiliser measures*) plus `res:P8.S6.R05.L21` (*Fibre volume of the unipotent group over the normal-form stabiliser*, first Lean root `GlobalTheory.T.fibreVolume_normalFormStabiliser`) and `res:P8.S6.R05.L22` (*Local dyadic amplitude bound at a real place*, first Lean root `GlobalTheory.T.amplitude_hsNorm_le_degreeBound_realPlace`). Updated Step 7 of `res:P8.S6.R05.L6`. Confirmed via `rhx.py users` that `GlobalTheory.Amp.SchurNorm.lintegral_hsNormSq_ampJ_le` is not used in `P8_S6_a` (its sole user is `GlobalTheory.T.lintegral_hilbertSchmidtNormSq_besselAmplitude_le`); corrected Step 7 accordingly.
  * Lean read:
    - PROOF-READ: `GlobalTheory.T.amplitude_hsNorm_le_degreeBound_realPlace`, `GlobalTheory.Amp.sqrt_hsNormSq_amplitude_le_degBd`, `GlobalTheory.T.amplitude_degenerate_operatorNorm_le_realPlace`, `GlobalTheory.Amp.DegConv.deg_core` (complete, lines 165--258), `GlobalTheory.Amp.DegConv.arith`, `GlobalTheory.T.amplification_degenerate_side_piece_bound`, `GlobalTheory.Amp.DegSide.side_bound` (complete, lines 111--231), `GlobalTheory.T.fibreVolume_normalFormStabiliser`, `GlobalTheory.Amp.FibreVolume.fibre_volume` (lines 79--140), `GlobalTheory.T.flagUnipotent_gramNull_and_fibreVolume_normalForm`, `GlobalTheory.Amp.FibreNormal.fibre_volume` (complete, lines 88--181), `GlobalTheory.Amp.GramVol.vol_gram`, `GlobalTheory.Amp.ExtPow.gram_mul_minor_le`.
    - STATEMENT-READ: `Formalism.MainNotions.S.lA`, `LocS`, `LocS.J`, `GoodW`, `GoodS`, `ampJ`, `Formalism.QuantumDeterminants.Dmin`, `Zhat`, `GlobalTheory.Amp.Yj`, `Dj`, `Eset0`, `fibVol0`, `Sg`, `Sg2`, `DeOK`, `SubCut`, `IsNormal0`, `IsNormalFormStabilizerMeasure`, `OneSide`, `TailBd`, `Hcom`, `Xsp`, `Ppos`, `gramProj`, `GlobalTheory.T.flagGram_eq_gramDetProjection_normalForm`, `GlobalTheory.Amp.GramVol.vol_le`, `GlobalTheory.T.lintegral_flagUnipotent_eq_stabilizer_times_section`, `GlobalTheory.T.siegel_height_bound_section`, `GlobalTheory.T.flagGramNumber_mul_leadingMinor_le_two_pow`, `GlobalTheory.Amp.ExtPow.bound_of_split`, `GlobalTheory.T.leading_minors_gram_number_le_majorant_lengths`, `GlobalTheory.T.dyadic_summation_with_decay`, `GlobalTheory.T.integrable_and_norm_amplitude_le_of_pairings`, `GlobalTheory.T.amplitude_one_side_unfolding`, `GlobalTheory.T.amplitude_one_side_of_good_local_data`, `GlobalTheory.Amp.box_volume_arith`.
- **Step 1 (`GlobalTheory.T.localDataTailBound_closedForm_largeGaps`, dom 41, cone 4,070; `GlobalTheory.TypeAsm.locDatC_of_besselOfW`) — kind (5), STILL OPEN (narrowed as the sole remaining item in `rem:P8.S6.R05.ledger`):**
  * Lean read (to determine exact open scope and cross-file coverage): `GlobalTheory.TypeAsm.TailTopGap.tailP_of_gap` (PR), `GlobalTheory.TypeAsm.locDatC_of_besselOfW` (PR), `GlobalTheory.TwoSidedMomentsGap.two_sided_moments_gap` (PR, lines 206--262), `GlobalTheory.GapIn.Hyp` (SR), `GlobalTheory.GapIn.hyp_of_uniqGap` (PR), `GlobalTheory.Amp.LocalSetupGap.exists_setup_both` (PR), `GlobalTheory.MomOneGap.oneLength_moment_lowestType_largeGap` (PR, lines 62--120), `Gp91.GlobalTheory.Moment.moment_first_length` (PR), `Gp91.GlobalTheory.RatioMoment.ratio_moment` (PR, lines 109--148), `Gp91.GlobalTheory.MomMass.mom_mass` (PR), `Gp91.GlobalTheory.BesselDegree.schur_fdeg` (PR), `GlobalTheory.T.majorantLengthTailBound_of_moments` (SR), `GlobalTheory.T.majorantLengthTailBound_primed_of_unprimed` (SR).
  * Verified that `BranchingSupport.HypsG` is already proved in `res:P8.S5.R14.L4` (`P8_S5_f.tex`) and `GlobalTheory.GapIn.UniqGap` in `res:P6.S6.R43d`; updated Step 1 of `L6` and `rem:P8.S6.R05.ledger` accordingly.

### Old item (3): per-row count of Step 4 of `res:P8.S6.R05.L7` — kind (4), REAL ARGUMENT WRITTEN (CLOSED)
- Added preparatory paragraph (*Normal-form term lattices, indices, and frame classes*) plus `res:P8.S6.R05.L23` (*Weight sum over a fixed normal form and datum*, first Lean root `GlobalTheory.T.hermFrame_weightSum_sameDatum_le`), `res:P8.S6.R05.L24` (*Frame-class weight bound per datum*, first Lean root `GlobalTheory.T.sum_frameClassWeights_le_datumBound`), and `res:P8.S6.R05.L25` (*Per-row pair count via embeddings into the definite quotient*, first Lean root `GlobalTheory.TypeAsm.perRowC`). Placed before `res:P8.S6.R05.L7`; updated Step 4 of the proof of `L7`.
- Lean read:
  * PROOF-READ: `GlobalTheory.TypeAsm.perRowC` (complete, lines 55--214), `GlobalTheory.TypeAsm.PerRow.termData`, `pairTrip`, `sum_pairs_le_classes`, `sum_pairs_le_classes_pf` (complete, lines 23--91), `sum_classes_le`, `sum_clsOm_le_datBd` (complete, lines 23--79), `GlobalTheory.DegAsm.sum_weights_per_datum` (complete, lines 204--271), `GlobalTheory.DegAsm.PerDat.one_class` (lines 120--175), `GlobalTheory.DegAsm.FixedForm.main` (lines 44--96), `GlobalTheory.DegCnt.omSum_sameDat_le` (complete, lines 48--118), `GlobalTheory.DegCnt.OmCount.main` (lines 237--290), `GlobalTheory.DegCnt.OmCount.numeric`, `GlobalTheory.DegCnt.SplitLift.main` (complete, lines 148--187), `GlobalTheory.DegCnt.NormalPos.exists_near` (complete, lines 143--175), `GlobalTheory.DegCnt.Weight.om_le` (complete, lines 35--77).
  * STATEMENT-READ: `GlobalTheory.DegCnt.NF.IsTerm`, `SameDat`, `gI`, `iI`, `bI`, `omSum`, `Split`, `Near`, `IsDat`, `Trip`, `GlobalTheory.HermLat.IsLatMod`, `IsUnimod`, `IsModIso`, `IsFrame`, `IsAdm`, `IsFramed`, `flagPairDefinitePartLattice`, `iotaGraph`, `latLa`, `latTh`, `bOne`, `GlobalTheory.DegAsm.datOf`, `IsH`, `FrEqv`, `datBd`, `trip_of_terms`, `GlobalTheory.TypeAsm.PerRowC`, `DbL`, `FibC`, `InjC`, `FibCardC`, `PerRow.frCls`, `PerRow.clsOm`, `GlobalTheory.sum_pairs_weight_mul_class_le_mul_sum`, `GlobalTheory.T.flagPairDefiniteThetaLattice_le_fixed_index_bound`, `GlobalTheory.T.card_sublattices_definiteQuotient_normalForm_le`, `GlobalTheory.T.encard_lattices_near_reference_lattice_le`, `GlobalTheory.T.encard_unimodular_hermGluings_le`, `GlobalTheory.T.signedBlockAntidiag_with_leadingMinors_encard_le`, `GlobalTheory.DegCnt.NormOneCount.main`, `GlobalTheory.T.hermFramePair_scalar_eq_quot_ideals_norm_le`, `GlobalTheory.T.hermFramePairNormalForm_unique_up_to_unipotent`, `GlobalTheory.T.card_innerLattices_with_definite_trace_le_norm`, `GlobalTheory.T.equivFramesSameSecondLatticeFiber_proof`, `GlobalTheory.T.term_determined_by_frameClass_and_isometry`, `GlobalTheory.T.frameClass_termCount_le_card_aut`.

### DELEGATED TO THE FORMALIZATION (Pass 3 additions)
51. `GlobalTheory.IdealFund.exists_fund_ipow`, `GlobalTheory.SkewFund.exists_fund_skew`, `GlobalTheory.T.exists_fundamental_set_rows_middleSpace` — STATEMENT-READ — standard geometry-of-numbers fundamental sets and covolumes for scaled ideal powers, purely imaginary ideal lattices, and unimodular middle-space lattices in `res:P8.S6.R05.L18`.
52. `GlobalTheory.T.existsUnique_mul_mem_box_triangular_layers`, `GlobalTheory.T.measure_commonStabilizerCoords_box_image`, `GlobalTheory.T.layer_covolume_product_pow_two_sided_bounds` — STATEMENT-READ — triangular-filtration unique reduction, Fubini product volume, and elementary exponent bookkeeping in `res:P8.S6.R05.L18`.
53. `GlobalTheory.TypeAsm.covN_muNB_one`, `GlobalTheory.TypeAsm.covN_arith`, `GlobalTheory.T.measure_eq_of_strictFundamentalSetsPlacewise`, `GlobalTheory.DegVol.Cov.covol_of_act` — PROOF-READ / STATEMENT-READ — unipotent measure scaling, exponent check, equality of fundamental-domain volumes, and finite-index coset decomposition in `res:P8.S6.R05.L19`.
54. `GlobalTheory.T.unipotentHaar_eq_const_mul_transported_product`, `GlobalTheory.T.haarMeasure_besselUnitary_eq_pullback_product`, `GlobalTheory.T.prod_localQuotientMass_eq_measureRatio`, `Formalism.L2.SG.Pf.LocJEq.locJ_map_eq'` — STATEMENT-READ (called in `constC` and `factC_of`, both PROOF-READ) — Haar-measure scalar comparisons and transport of local Bessel integrals in `res:P8.S6.R05.L20`.
55. `GlobalTheory.T.iwasawa_decomposition_isotropic_flag`, `GlobalTheory.T.flagUnipotentLebesgueMeasure_isHaarOn`, `GlobalTheory.T.unimodular_besselSubgroups_UW_N`, `GlobalTheory.T.flagGramNumberNormalized_invariance`, `GlobalTheory.T.two_sided_size_function_pos_invariant_continuous`, `GlobalTheory.Amp.box_volume_arith` — STATEMENT-READ — standard Iwasawa factorisation, unimodularity of $N_{k,r_S}$, left/right invariances, and box-volume arithmetic in `res:P8.S6.R05.L21`.
56. `GlobalTheory.T.amplitude_one_side_of_good_local_data`, `GlobalTheory.Amp.hsNormSq_le_finrank_target_mul`, `GlobalTheory.T.integrable_and_norm_amplitude_le_of_pairings`, `GlobalTheory.T.cutoff_computes_besselQuotientIntegral`, `GlobalTheory.T.stabilizer_measure_normalisation_symm`, `GlobalTheory.Amp.DegConv.arith` — PROOF-READ / STATEMENT-READ — unpacking local Bessel data, finite-rank Hilbert--Schmidt inequality, operator-norm duality, quotient cutoff, inversion symmetry, and dyadic arithmetic in `res:P8.S6.R05.L22`.
57. `GlobalTheory.T.commonUnipotent_stabiliser_preserves_terms_and_datum`, `GlobalTheory.DegCnt.Weight.invVol_three`, `GlobalTheory.DegCnt.OmCount.idx_dual_le`, `GlobalTheory.DegCnt.OmCount.numeric`, `GlobalTheory.T.card_sublattices_definiteQuotient_normalForm_le`, `GlobalTheory.T.encard_lattices_near_reference_lattice_le`, `GlobalTheory.T.encard_unimodular_hermGluings_le` — PROOF-READ / STATEMENT-READ — $R_N$-invariance, three-layer relative-covolume multiplicativity, sublattice/near-lattice/gluing counts, and exponent arithmetic in `res:P8.S6.R05.L23`.
58. `GlobalTheory.T.signedBlockAntidiag_with_leadingMinors_encard_le`, `GlobalTheory.DegCnt.NormOneCount.main`, `GlobalTheory.T.hermFramePair_scalar_eq_quot_ideals_norm_le`, `GlobalTheory.T.hermFramePairNormalForm_unique_up_to_unipotent`, `GlobalTheory.T.card_innerLattices_with_definite_trace_le_norm`, `GlobalTheory.T.embeddedDatum_invariant_under_unipotent`, `GlobalTheory.DegAsm.PerDat.finrank_wt` — STATEMENT-READ (invoked in `sum_weights_per_datum`, `one_class`, `FixedForm.main`, all PROOF-READ) — finite counts and unipotent transport in `res:P8.S6.R05.L24`.
59. `GlobalTheory.T.exists_definiteSpace_isometry_of_adapted_pair`, `GlobalTheory.T.termsOverRow_compatible`, `GlobalTheory.DegAsm.trip_of_terms`, `GlobalTheory.T.equivFramesSameSecondLatticeFiber_proof`, `GlobalTheory.T.frameClass_termCount_le_card_aut`, `GlobalTheory.T.term_determined_by_frameClass_and_isometry`, `GlobalTheory.sum_pairs_weight_mul_class_le_mul_sum`, `GlobalTheory.TypeAsm.PerRow.sum_le_encard_fibres` — PROOF-READ / STATEMENT-READ — definite-quotient transport, row compatibility, frame-class fibre bounds, and fibre summation in `res:P8.S6.R05.L25`.

### Build after Pass 3
`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P8_S6_a.tex" --name P8_S6_a_close3`:
- Result: `OK  P8_S6_a_close3  pages=56` (+18 over pre-Pass-3 38 pages)
- `undefined control sequences: 0`, `multiply defined labels: 0`, `Missing character: 0`, non-ASCII bytes: `0`
- `overfull boxes > 10pt: 1` (only the pre-existing 53pt display in `L15`; 0 new overfull boxes > 10pt)
- All 460/461 unique Lean refs verified in the Lean declaration index (the 1 unmatched token is pre-existing `Hb` in `D1`); every new `\cref` target exists in `P8_S6_a.tex` or `label_index.tsv`.


## REFEREE 3

Independent blind-unfolding Pass 3 referee audit (`2026-12-05`). Created scratch directory `paper/tex/build/scratch_ref3_P8_S6_a/` and recorded verbatim `rhq.py` blind unfoldings of all 10 audited results (`res:P8.S6.R05.L18`--`L25`, `L6`, `L7`) in `blind_lean_notes.md` strictly before reading `P8_S6_a.closure.md`, `CLOSURE (PASS 3)` of this evidence file, or the printed statements in `P8_S6_a.tex`.

### Lean declarations read by Referee 3
- **STATEMENT-READ (blind unfolding + verification):** `Formalism.HermitianLatticeCounting.S6.HermSpace`, `FlagD`, `Formalism.HermitianLatticesTheory.IsCMUnram`, `fDeg`, `vInv`, `GlobalTheory.DegCnt.NF`, `cf`, `NF.Ref`, `NF.Gam`, `NF.om`, `NF.IsTerm`, `NF.SameDat`, `NF.omSum`, `NF.gI`, `NF.Wt`, `NF.nD`, `NF.Del`, `NF.Db`, `NF.NT`, `GlobalTheory.HL.invVol`, `GlobalTheory.DegVol.IsPlaces`, `IsFrameOf`, `IsFund`, `RP`, `GlobalTheory.Amp.lebN`, `rEl`, `lebR0`, `IsNormal0`, `IsNormalFormStabilizerMeasure`, `DeOK`, `SubCut`, `Ppos`, `Eset0`, `fibVol0`, `TailBd`, `sgV`, `degBd`, `GlobalTheory.TypeAsm.CovNC`, `CovTC`, `lossV`, `covN`, `FactC`, `AmpP`, `AmpAt`, `PerRowC`, `PairsP`, `PairsAt`, `PerRow.frCls`, `PerRow.clsOm`, `Formalism.MainNotions.KappaEndpoints.k2a`, `GlobalTheory.DegAsm.datBd`, `GlobalTheory.DegCnt.IsDat`, `Trip`, `GlobalTheory.Mass.discN`, `idxN`, `GlobalTheory.HermLat.lamOne`, `cardB`, `GlobalTheory.DegCnt.MidLayer.row`, `GlobalTheory.GapIn.Hyp`, `Formalism.MainNotions.DiscreteSeriesWeylDimension.LowKMultOneG`, `Formalism.L2.SG.Pf.SzHypFD.DsigHC`, `GlobalTheory.T.commonUnipotent_stabiliser_preserves_terms_and_datum`, `GlobalTheory.T.relIndex_congruence_subgroup_le_absNorm_pow`, `GlobalTheory.T.flagPairInnerLattice_indices_and_generators`, `GlobalTheory.T.signedBlockAntidiag_with_leadingMinors_encard_le`.
- **PROOF-READ (Step 3 proof & Ledger audit):** `GlobalTheory.T.covolume_referenceLattice_stabiliser_bounds`, `GlobalTheory.DegVol.RefCov.covol_ref`, `GlobalTheory.DegVol.TopLayer.top_layer`, `GlobalTheory.T.refLatticeStabilizer_middle_bottom_layers`, `GlobalTheory.TypeAsm.covNC_holds`, `GlobalTheory.TypeAsm.covTC_holds`, `GlobalTheory.DegVol.Cov.cov_le`, `GlobalTheory.Amp.StabHaar.normalFormStabilizerMeasure_eq_any_normalForm`, `normalFormStabilizerMeasure_scalar_le`, `le_of_conj`, `GlobalTheory.TypeAsm.factC_of`, `GlobalTheory.LocalConst.constC`, `GlobalTheory.TensHS.tensC_holds`, `GlobalTheory.Amp.FibreVolume.fibre_volume`, `GlobalTheory.Amp.FibreNormal.fibre_volume`, `GlobalTheory.Amp.RadConj.lebN_split`, `GlobalTheory.Amp.SecBound.section_coord_le`, `GlobalTheory.T.flagGram_eq_gramDetProjection_normalForm`, `GlobalTheory.Amp.GramVol.vol_le`, `vol_gram`, `GlobalTheory.Amp.DegSide.side_bound`, `GlobalTheory.Amp.DegConv.deg_core`, `GlobalTheory.Amp.sqrt_hsNormSq_amplitude_le_degBd`, `GlobalTheory.Amp.ExtPow.bound_of_split`, `GlobalTheory.DegCnt.omSum_sameDat_le`, `GlobalTheory.DegCnt.OmCount.main`, `GlobalTheory.DegCnt.OmCount.om_smul`, `GlobalTheory.DegCnt.Weight.om_le`, `GlobalTheory.DegCnt.FixIdx.main`, `GlobalTheory.DegCnt.invVol_top_layer_le`, `GlobalTheory.DegCnt.WtSkew.invVol_skew_le`, `GlobalTheory.DegCnt.MidLayer.invVol_mid_layer_le`, `GlobalTheory.TypeAsm.PerRow.sum_clsOm_le_datBd`, `GlobalTheory.DegAsm.sum_weights_per_datum`, `GlobalTheory.DegAsm.PerDat.one_class`, `GlobalTheory.DegCnt.NormOneCount.main`, `GlobalTheory.TypeAsm.perRowC`, `GlobalTheory.TypeAsm.PerRow.sum_pairs_le_classes_pf`, `GlobalTheory.TypeAsm.AmpTerms.amplitudeBound_of_localData_of_tailBound`.
- **Mechanical checks:** All 133 new `\LeanRef`s and 118 new `\Lean` block tokens exist in the Lean declaration index (0 missing); 0 missing `\cref` targets; 0 deleted non-Ledger labels; 0 lost `\Origin`/`\Lean` lines; 0 non-ASCII bytes; CRLF preserved on all 895 lines.

### Findings and repairs applied in `P8_S6_a.tex`
1. **Added preparatory paragraph *Normal-form unipotent coordinates and stabiliser measures* before `res:P8.S6.R05.L18`:** Defined $G_{\mathrm{std}}$, $R_{k,r_S}(\gamma)$, $R_\tau(\gamma_\tau^{-1})$, $u_{\mathrm{emb}}(u)$, $p(B,s,t)$, $\mathrm{leb}_N$, $\mathrm{leb}_{R_0}(k,r_S,j,\beta)$, complete scale-$s$ normal-form stabiliser measures (restoring the omitted `IsNormal0` clause $\beta_a=\beta_b\iff a\ge j$ whenever $b\ge j$), real points $\Gamma_{\rm real}$, and strict fundamental sets.
2. **`res:P8.S6.R05.L18` (blocker statement + major proof):** Referenced the new definitions in the statement; expanded the proof to explain the root, Eichler, and skew-hermitian transvections realising the four layers and the CM unramified comparison giving $[(8\mathsf v)^{-f},(8\mathsf v)^f]$ on the skew diagonal.
3. **`res:P8.S6.R05.L19` (blocker statement + minor proof):** Referenced the complete stabiliser-measure definition and allowed $\beta'_\tau$ to depend on $\tau$ in part (b); replaced `$D(\varepsilon_m)\to 0$` by `diagonal dilations $D(\varepsilon_m)$ ($\varepsilon_m\to 0^+$)` in Step 1.
4. **`res:P8.S6.R05.L20` (blocker statement + notation consistency in proof & `L6` Step 1):** Resolved the symbol clash on $\Phi_\tau$ (coordinate map in `L14`/`L18`/`L19` vs local Bessel function in `L20`/`L6`) by renaming the local Bessel function to $\Phi^{\mathrm{loc}}_\tau$; explicitly introduced $W_\tau,\nu_{S,\tau},R_\tau(\gamma_\tau^{-1})$ and the non-integrable Bochner integral $=0$ convention in `L20`.
5. **`res:P8.S6.R05.L21` (blocker statement + major proof):** Fixed $\mathcal P^+$ from $x^{-1}(\dots)$ to linear preimage $\{v:xv\in\dots\}$ (`Ppos` uses `Submodule.comap`), removed the duplicate incomplete stabiliser-measure definition, added Step 2's unit-Jacobian block/radical splitting justification, and passed to a $d$-dimensional subspace $\mathcal P'_0\subseteq\mathcal P_0$ in Step 4.
6. **`res:P8.S6.R05.L22` (blocker statement + major proof):** Inherited the repaired scale-$s$ stabiliser-measure definition and added the integrability/Bochner-$0$ convention note in the statement; rewrote Step 2(a) to match Lean's actual `ExtPow.bound_of_split` bilinear $H_{p,k}$-pairing identity $\abs{H_{p,k}(\gamma y_1,y_2)}=\abs{\langle p',p\rangle-H_{p,k}(h,h')}\le 2\norm{p}\norm{p'}$ and Gram-determinant inequality for $(Z^{-1})^{\mathsf T}$ instead of inaccurate "exterior powers / Hadamard/Cauchy--Binet".
7. **`res:P8.S6.R05.L6` Step 1 & `rem:P8.S6.R05.ledger` (minor):** Cited `\cref{res:A.6.1}~(b), (e)` for `LowKMultOneG` and `DsigHC` in `GlobalTheory.GapIn.Hyp`, updated $\Phi_\tau$ to $\Phi^{\mathrm{loc}}_\tau$ in Step 1, and split \eqref{eq:P8S6-tail} across two aligned lines to avoid an overfull box.
8. **`res:P8.S6.R05.L23` (major statement deviation + major proof):** Added "finite-dimensional" to $(V,h)$ in the preparatory paragraph and statement; in the proof, wrote out the index chain via $\Lambda_1$ and $c_B$ giving $g_I i_I^2 b_I^2\le\Delta_N$, separated $\omega_N$-invariance (`GlobalTheory.DegCnt.OmCount.om_smul`) from `commonUnipotent_stabiliser_preserves_terms_and_datum`, and wrote out the congruence-subgroup ($\bmod\mathfrak c^{3e+11}$ on $P_N\cap V_0$ and $\bmod\mathfrak c^{3e+10}$ on $P_N$) and Eichler row-coordinate mechanisms in Step 1(b).
9. **`res:P8.S6.R05.L24` (major statement deviation + major proof) & `res:P8.S6.R05.L25` (major statement deviation):** Extended the pair-count preparatory definitions of $\mathrm{dat}(\dots;x)$ to $x\in\N$ (with $y/0:=0$) and of $L_\Lambda$, `IsDat`, and $\mathrm{Trip}(L_0;x,x')$ to arbitrary $\cO_E$-submodules $\Lambda\subseteq V$, $L_0\subseteq W$ (with discriminant $[L_0^\vee:L_0^\vee\cap L_0]$); updated `L24` and `L25` statements to accept an $\cO_E$-submodule $\Lambda\subseteq V$; in `L24`'s proof, fixed the conjugation contradiction with `L13(b)` by replacing leading minors $\overline{\delta_l}$ with $\delta_l$ (noting Lean's transposed form conjugates them).

### Build after Referee 3 repairs
`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P8_S6_a.tex" --name P8_S6_a_g`:
- Result: `OK  P8_S6_a_g  pages=58`, `0 undefined control sequences`, `0 multiply defined labels`, `0 Missing character`, `0 non-ASCII bytes`, `1 overfull box > 10pt` (pre-existing 53pt display in `L15`; 0 new overfull boxes > 10pt).


## CLOSURE (fourth pass, 9 Dec 2026)

Fourth-pass closing editor (2026-12-09). The single Ledger remark `rem:P8.S6.R05.ledger` entered this pass with one item: the local Bessel data and the two-sided majorant-length tail bound used in Step 1 of `res:P8.S6.R05.L6`, with two entry points:
- EP-A `GlobalTheory.TypeAsm.LocDatC` (proved by `GlobalTheory.TypeAsm.locDatC_of_besselOfW`, via `Formalism.L2.SG.Pf.LocF.locFactor_holds`);
- EP-B `GlobalTheory.TypeAsm.TailP` (proved by `GlobalTheory.TypeAsm.TailTopGap.tailP_of_gap`, statement wrapper `GlobalTheory.T.localDataTailBound_closedForm_largeGaps`).

Both entry points are now written out as nine numbered lemmas `res:P8.S6.R05.L26`--`res:P8.S6.R05.L34`, with three definition paragraphs and a remark `rem:P8.S6.R05.local`, all placed before `res:P8.S6.R05.L6`. The Ledger remark is removed. Step 1 and the "Choice of the constants" paragraph of the proof of `L6` were rewritten to cite `L33` and `L34`. No existing printed statement was changed. Existing labels, origin marks and `\Lean` lines are all kept, in their old order; this was checked by a line diff against a backup in the scratch directory.

### Entry points: kind (4), real argument written (both CLOSED)
- Chain for EP-B (smallest first):
  * `L26`: Bessel--Plancherel identity and isometry.
  * `L27`: Pieri decomposition of $\sigma\otimes$ dual standard, the transfer scalar $\kappa_s$, and the lowering bound $\abs{\kappa_s}^2d_\eta/d_{\eta_s}\le T_z\beta_0^4$.
  * `L28`: Cayley operators; the $\mathfrak{gl}_N$-module structure, level $+2$, $\sum\norm{E_{ac}w}^2\le\beta^4\norm w^2$, and the dual-projection bound $(6v_0)^{2(2r_S+2)}$.
  * `L29`: moments of $l_0$, by induction on $q$.
  * `L30`: moments of $l_{a+1}/l_a$, by the root-vector derivative.
  * `L31`: two-sided moments for the lowest $K$-type, by the Schur reduction to a highest weight vector and the Hoelder inequality.
  * `L32`: two-sided moments of good local Bessel data, by torus rescaling of the character, a Pieri family through $\sigma$, $B_t=c'\mathcal L_0$, and the size arithmetic giving $H_1=b^{C_Hm}$ with $C_H=2\abs{C_g}+2+\abs{C_T}+10\max(2,C_u)$.
  * `L34`: (a) Chebyshev's inequality turns the moments into `TailBd`; (b) the `TailP` statement with $C'_0=0$, $C_{l,0}=\max(1000,C_1)$, $q=C_1kr_S$, and the primed data handled by swap symmetry.
- Chain for EP-A: the paragraph *Coordinate choices* (transport matrices $Q_\tau$, $y_\tau$, Bessel-subgroup measures, transported local factors, local factorisation conditions), followed by `L33`:
  * Step 1: existence of the choice.
  * Step 2: local factorisation, from `res:P6.S6.R43e.L2`, `L3`, `L5`, (C11), and transport plus Weil uniqueness for the $L^2$ condition.
  * Step 3: Bessel maps from `res:P6.S6.R43d`(ii).
  * Step 4: (G1)--(G8).
- The paragraph *Local Bessel data* defines good local Bessel data (G1)--(G8) explicitly. These are the notions already used in `L20`/`L22`.

Lean statements quoted (pasted from `rhq.py` output):
```
def LocDatC : Prop :=
  ∀ (D : D7) (X : HidaSetting D), Nonempty D.what₂.Word → Formalism.L2.SG.ConcreteSettingExists.GapHyp D → Formalism.BasicNotions.dsigTie D →
    ∃ (C : Choice X 1) (hB : WuBessel C), GoodLoc C hB
```
```
def TailAt (D : D7) (large₂ : SizeData₂ D) (CH : ℝ) (C₁ : ℕ) : Prop :=
  ∀ (τ : D.what₂.Tau) (u : D.what₂.Word) (W : LocW D.R.k D.R.rS), GoodW D τ u u 1 W →
    ∀ A : LocS W, GoodS D (lamD D τ) A →
      TailBd W.z W.νS A.Φ (C₁ * D.R.k * D.R.rS) (large₂.sc.b ^ (CH * (D.R.m : ℝ))) ∧
      TailBd W.z' W.νS' A.Φ' (C₁ * D.R.k * D.R.rS) (large₂.sc.b ^ (CH * (D.R.m : ℝ)))
```
```
  refine ⟨2 * |Cg| + 2 + |CT| + 10 * max 2 Cu, by positivity, ?_⟩
```
(the last line is from the proof of `GlobalTheory.TwoSidedMomentsGap.two_sided_moments_gap`; it is the source of the value of $C_H$ printed in `L32`).

Statement checks:
- First Lean roots and the hypotheses they carry:
  * `L32`: `GlobalTheory.T.majorantLength_twoSidedMoments_largeGap` (hypotheses `HypZ`, `1000 ≤ Cl`, `GoodW D τ w w 1 W`, `GoodS D (lamD D τ) A`, `q ≤ k*m^3`).
  * `L33`: `GlobalTheory.TypeAsm.locDatC_of_besselOfW` / `LocDatC`.
  * `L34`(b): `GlobalTheory.TypeAsm.TailP` (basic ties, `KTwoHypotheses`, frame condition `1 ≤ Tr D w * kaS D ^ (2 rS)`).
  * `L29`, `L30`: `Gp91.GlobalTheory.T.family_setup_cayley_recursion`, `family_setup_cayley_bound`.
  * `L31`: `GlobalTheory.T.oneMajorantLength_moment_lowestKType`, `inverseMajorantLength_moment_largeGap`.
  * `L28`(c), (d): `unitaryGlModule_level_sum_norm_sq_le`, `unitaryGl_projection_level_sum_sq_le`.
- The hypothesis packages `GlobalTheory.GapIn.Hyp` / `BranchingSupport.Hyps(G)` are stated as discharged in the text; `rem:P8.S6.R05.local` explains this. `PI.KFinSmooth` is a component of `Hyps`, as `moment_step` shows (`have hK : PI.KFinSmooth := hH.1.2.2.1`).
- All 202 Lean names cited in the new text (`\Lean` and `\LeanRef`) exist in the declaration index. Two wrong namespaces were found and corrected: `Formalism.L2.SG.Pf.Choice.transpC_exists` and `Formalism.L2.SG.Pf.Choice.y_exists`.

Lean declarations read in this pass. Honesty note: part of this pass ran before a context reset. Declarations whose proofs I re-read after the reset are marked PROOF-READ; the others are marked STATEMENT-READ even where the proof structure was consulted earlier.
- PROOF-READ:
  * `GlobalTheory.lev_gl_size` (complete, lines 11--57);
  * `GlobalTheory.lev_E_add_two` (complete, lines 134--162);
  * `GlobalTheory.cloud_node_projection_norm` (complete, lines 94--207);
  * `GlobalTheory.lev_io_pr_single` (complete);
  * `Formalism.L2.SG.Pf.GoodS.l2SG_phiOf_ne_zero_and_lt_infty` (complete, lines 125--149);
  * `GlobalTheory.TensExists.tens_exists` (lines 232--271);
  * `GlobalTheory.PieriBound.lowering_bound` (lines 43--81);
  * `GlobalTheory.TwoSidedMomentsGap.two_sided_moments_gap` (lines 206--234);
  * `GlobalTheory.TypeAsm.TailTopGap.tailP_of_gap` (lines 22--50);
  * `GlobalTheory.TypeAsm.AmpTerms.amplitudeBound_of_localData_of_tailBound` (lines 113--175, the use of `LocDatC` and `TailP` in `L6`);
  * `Formalism.L2.SG.Pf.Choice.y_exists` (lines 406--444);
  * `Formalism.L2.SG.Pf.Choice.transpC_exists` (lines 511--521).
  * Also PROOF-READ in pass 3 and relied on here: `locDatC_of_besselOfW`, `exists_setup_both`, `oneLength_moment_lowestType_largeGap`, `moment_first_length`, `ratio_moment`, `mom_mass`, `schur_fdeg`, `hyp_of_uniqGap`.
- STATEMENT-READ:
  * Definitions: `BranchingSupport.Num`, `IsMod`, `casG`, `HypsG`, `Rep.IsE`, `lenA`; `Formalism.REAL.IsUnitary`, `Cas`, `sgn`, `qdet`; `Formalism.QuantumDeterminants.rhoStd`; `Formalism.MainNotions.S.lA`, `GoodW`, `GoodS`, `LocS`, `kapN`, `psiS`, `IsFdeg`, `haarLie`, `Bridge.kaS`; `Formalism.BasicNotions.dsigTie`; `Formalism.L2.SG.ConcreteSettingExists.GapHyp`; `GlobalTheory.TypeAsm.LocDatC`, `GoodLoc`, `TailP`, `TailAt`; `GlobalTheory.Amp.TailBd`, `MomBd`; `PI.KFinSmooth`.
  * `Formalism.L2.SG.LocWSOf`: `frS`, `zB`, `sigB`, `piB`, `wT`, `muNB`, `muGB`.
  * Lemmas: `GlobalTheory.T.unitary_glModule_proj_dual_tensor_level_add_two`, `cloudNode_projection_norm_lowLevel`, `invariantHermitianForm_nonneg_of_cloud_eigen`, `unitary_glModule_proj_components_level_add_two`, `sum_norm_hhJ_self_le_of_orthogonal`, `unitaryGl_projection_level_sum_sq_le`, `dual_tensor_cayley_weighted`, `exists_lie_unitary_element_simple_root`, `momentPieriNumerics_of_sizeHyps`, `majorantLength_twoSidedMoments_largeGap`, `gapC_holds`; `GlobalTheory.MomentPointwise.pointwise`; `GlobalTheory.MomNum.mom_num`; `GlobalTheory.isMod_smooth_of_isDS`; `GlobalTheory.Amp.RangeModel.sizes_of`; `Gp91.GlobalTheory.T.bessel_functional_l2_bound_and_isometry`; `BranchingSupport.TensInh.lenA_eq_lA`; `Formalism.MainNotions.S.Inh.obj_cayleyU_rows`.

### DELEGATED TO THE FORMALIZATION (fourth-pass additions)
60. `GlobalTheory.BesselNorm.InnerIntegralSquares.double_integral`, `GlobalTheory.BesselNorm.GrowthIntegrability.integrable_GS`, `GlobalTheory.BesselDegree.schur_fdeg`. Status: INFERRED (the role was taken from dependency listings before the context reset; `schur_fdeg` was PROOF-READ in pass 3; existence of all names was checked in the index). Content: expanding the square of the Bessel integral, the exponent arithmetic for integrability, and Schur's relations in the normalisation of `res:P8.S6.R05.L26`.
61. Capelli and branching computations in `res:P8.S6.R05.L27`. Status: INFERRED (the roles were taken from dependency listings and statements read before the context reset, and not re-read; existence was checked in the index). Declarations:
    * `GlobalTheory.T.frameW_conj_matrix_units`, `quantum_determinant_eigenvalue`, `casimir_scalar_of_capelliDeterminant_eigenvalue`, `splitCasimir_eigenvalue_on_dualTensor_summand`, `capelliComatrix_picks_splitCasimir_eigencomponent`, `glRelation_row_steps_functional_eigen`, `besselColumnSteps_functional_eigen`, `capelli_projector_entry_value`;
    * `GlobalTheory.FamilyDegreeRatio.degree_ratios`;
    * `GlobalTheory.DualStepBound.dual_step_bound`.
62. `GlobalTheory.PieriBound.lowering_bound`. Status: PROOF-READ (lines 43--81). Content: the numerical estimate of a quotient of products of differences under `Num` in `L27`(c).
63. Weight, Casimir and resolvent estimates in `res:P8.S6.R05.L28`. Status: INFERRED from their use inside the PROOF-READ proofs of `lev_gl_size`, `lev_E_add_two` and `cloud_node_projection_norm`. Declarations:
    * `GlobalTheory.T.weightNear_diagonalOperators_bounds`, `unitaryGlModule_level_offDiag_normSq_le`, `splitCasimir_resolvent_circle_bounds`;
    * `GlobalTheory.TensOp.casKLe_tensor_operator`;
    * `GlobalTheory.card_filter_le_succ_and_sq_sum_le_pow`.
64. `GlobalTheory.T.sum_norm_sq_herm_translates_orthonormal`, `GlobalTheory.TensLen.lengths`, `GlobalTheory.T.quotientMeasure_ae_mem_and_measurable_besselModel`. Status: INFERRED (from dependency listings before the context reset; existence was checked). Content: the orthonormal-row identity for $l_0$ and the measure carried by $G_{\rm std}$ in `res:P8.S6.R05.L29`.
65. `GlobalTheory.T.derivedAction_expand_matrixUnits`, `GlobalTheory.T.frechetContinuous_continuousOn_orbit_hasDerivAt`. Status: INFERRED (from dependency listings before the context reset; the conclusion they serve, `MomentPointwise.pointwise`, is STATEMENT-READ). Content: expanding $d\sigma$ in Cayley operators and differentiating smooth orbits in `res:P8.S6.R05.L30`.
66. `GlobalTheory.MomOne.lintegral_rmul`, `GlobalTheory.MomOne.lenA_mul_unitary`, `GlobalTheory.T.lintegral_prod_pow_le_of_moments_mass_le_one`, `GlobalTheory.MomNum.mom_num`. Status: `mom_num` is STATEMENT-READ; the others are INFERRED from dependency listings. Content: right invariance, the Hoelder inequality for products, and the numerics behind $\mathrm{Hs}$ in `res:P8.S6.R05.L31`.
67. Size arithmetic and transport by the torus in `res:P8.S6.R05.L32`. Status: `sizes_of` and `momentPieriNumerics_of_sizeHyps` are STATEMENT-READ, and their use is seen in the PROOF-READ part of `two_sided_moments_gap`; the others are INFERRED from dependency listings. Declarations:
    * `GlobalTheory.Amp.RangeModel.sizes_of`;
    * `GlobalTheory.TwoSidedMoments.rd_le_b`, `hypTT_self`, `size_bound_inv`;
    * `GlobalTheory.T.momentPieriNumerics_of_sizeHyps`, `exists_unitaryTorus_scale_besselCharacter`;
    * `GlobalTheory.AmpMoments.lenA_mul`, `lintegral_translate`, `size_bound`;
    * `GlobalTheory.ThA.capParam_of_isHCTypeW`;
    * `GlobalTheory.BesselMoveGap.bessel_move_gap`.
68. Coordinate choices and transport bookkeeping in `res:P8.S6.R05.L33`. Status: `y_exists` and `transpC_exists` are PROOF-READ in part, and `l2SG_phiOf_ne_zero_and_lt_infty` is PROOF-READ completely (it shows the use of `zTr`, `haarTr`, `colsTypeTr` and `l2RightTranslation_thm`); `obj_cayleyU_rows` is STATEMENT-READ; the rest are INFERRED from dependency listings. Declarations:
    * `Formalism.L2.SG.Pf.Choice.transpC_exists`, `Formalism.L2.SG.Pf.Choice.y_exists`;
    * `Formalism.MainNotions.S.Inh.obj_cayleyU_rows`;
    * `Formalism.L2.SG.Pf.choiceExists`;
    * `Formalism.L2.SG.Pf.LocF.local_dictionary_all`, `local_continuity_all`;
    * `Formalism.L2.SG.Pf.EquivPf.local_equivalence_all`;
    * `Formalism.L2.SG.Pf.dsTr`, `haarTr`, `colsTypeTr`, `zTr`;
    * `Formalism.L2.SG.Pf.WuBL.parameter_gap_of_hypothesis`, `l2RightTranslation_thm`;
    * `Formalism.L2.SG.Pf.WuDec.lowSmoothSK`;
    * `Formalism.L2.SG.Pf.GoodS.goodSRest_of`.
69. `GlobalTheory.Amp.TailTwo.tailBd_of_moments`, `Formalism.FourierDecayAlt.P.DDSmoothness.ae_UH_of_quot`, `GlobalTheory.T.amplitude_one_side_of_good_local_data`, `GlobalTheory.TypeAsm.goodW_swap`, `GlobalTheory.TypeAsm.goodS_swap`. Status: INFERRED (from dependency listings before the context reset; `tailP_of_gap` is PROOF-READ in part). Content: measurability, null sets, continuity of $\Phi$ on $G_{\rm std}$, and swap symmetry in `res:P8.S6.R05.L34`.

### Build after the fourth pass
`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P8_S6_a.tex" --name P8_S6_a_close4`:
- Result: `OK  P8_S6_a_close4  pages=77` (+19 over the 58 pages before this pass).
- Errors: 0 undefined control sequences and 0 multiply defined labels.
- Characters: 0 non-ASCII bytes, and CRLF line endings throughout (1146 lines).
- Overfull boxes > 10pt: 1, the pre-existing 53pt display in `L15`. The new text adds none.
- Undefined references: 139, all to other sections. Of the 53 distinct targets, all but `eq:P8.S2.R06.normexp` (pre-existing; defined in `P8_S2_b.tex`) appear in `label_index.tsv`.

## REFEREE 4 (independent check, 9 Dec 2026)

Scope: `res:P8.S6.R05.L18`--`L25` (pass 3), `res:P8.S6.R05.L7` (proof), `res:P8.S6.R05.L26`--`L34`, `rem:P8.S6.R05.local` and `res:P8.S6.R05.L6` (pass 4). Statement audit done blind (sig of the root, then src of the predicates) before reading the printed text. Backup of the file before this referee: `build/scratch_referee4_P8_S6_a/P8_S6_a.before_ref4.tex`.

### Lean declarations read

STATEMENT-READ (root and the predicates it uses, unfolded):
- L18: `GlobalTheory.T.covolume_referenceLattice_stabiliser_bounds`; `GlobalTheory.DegVol.IsFrameOf`, `GlobalTheory.Amp.IsNormal0`, `GlobalTheory.DegVol.IsPlaces`, `GlobalTheory.DegVol.RP`, `GlobalTheory.DegVol.realPts`, `GlobalTheory.DegVol.IsFund`, `GlobalTheory.HermLat.IsUnimodMod`, `GlobalTheory.HermLat.IsLatMod`, `GlobalTheory.HermLat.dual`, `GlobalTheory.DegCnt.NF.Gam`, `.R`, `.Ref`, `.om`, `GlobalTheory.HL.invVol`, `Formalism.HermitianLatticesTheory.vInv`.
- L19: `GlobalTheory.TypeAsm.CovNC`, `GlobalTheory.TypeAsm.CovTC`, `GlobalTheory.TypeAsm.Std`, `GlobalTheory.TypeAsm.covN`, `GlobalTheory.TypeAsm.lossV`, `Formalism.L2.SG.LocWSOf.muNB`, `Formalism.MainNotions.S.haarLie`, `Formalism.MainNotions.S.kapN`, `GlobalTheory.TypeAsm.covN_muNB_one`, `GlobalTheory.TypeAsm.trI`, `GlobalTheory.TypeAsm.FundR`, `GlobalTheory.TypeAsm.AdT`, `GlobalTheory.TypeAsm.gamT`, `GlobalTheory.Amp.IsNormalFormStabilizerMeasure`.
- L20: `GlobalTheory.TypeAsm.FactC`, `GlobalTheory.TypeAsm.GoodLoc`, `Formalism.L2.SG.LocWSOf.Choice`.
- L21: `GlobalTheory.T.fibreVolume_normalFormStabiliser`, `GlobalTheory.Amp.SubCut`.
- L22: `GlobalTheory.T.amplitude_hsNorm_le_degreeBound_realPlace`, `GlobalTheory.Amp.degBd`, `GlobalTheory.Amp.TailBd`, `Formalism.MainNotions.S.LocS.J`.
- L23: `GlobalTheory.T.hermFrame_weightSum_sameDatum_le`, `GlobalTheory.DegCnt.NF.omSum`, `.Del`, `.NT`; `GlobalTheory.T.flagPairDefiniteThetaLattice_le_fixed_index_bound` (gives the printed extra clause `g_I >= 1`).
- L24: `GlobalTheory.T.sum_frameClassWeights_le_datumBound`. L25: `GlobalTheory.TypeAsm.PerRowC`.
- L26: `GlobalTheory.T.bessel_integral_l2_norm_eq_div_formal_degree`, `GlobalTheory.T.isIsoB_sqrt_fdeg_smul_of_gap`, `Gp91.GlobalTheory.T.bessel_functional_l2_bound_and_isometry`, `GlobalTheory.MomMass.mom_mass`; `BranchingSupport.SideG`, `.IsBeL`, `.IsIsoB`, `.NzOn`, `.Setup`, `.SetupG`, `.IsFam`, `.IsFamG`, `.SideFam`, `.Num`, `.Hyps`, `.HypsG`, `Rep.IsDG` (file `IsDSOfIsDG.lean`), `Formalism.FourierDecayAlt.ThreeDimData.GapOK`, `.be`, `.beInt`, `PI.BesselPeriodGGP.fdegH`, `.l2SG`, `Formalism.FourierDecayAlt.Q.CapParam`, `BranchingSupport.Rep`, `Rep.TK`.
- L27: `GlobalTheory.T.pieri_tensor_decomposition`, `GlobalTheory.T.bessel_tensor_projection_scalar_and_adjoint`, `GlobalTheory.T.lowering_scalar_sq_mul_degree_ratio_le`, `GlobalTheory.T.tensor_bessel_transfer`; `BranchingSupport.TensH`, `.TensRaw`, `.hh`, `.ev`, `.tm`, `.flat`, `.dualM`, `Formalism.QuantumDeterminants.herm`, `.fvec`, `.Hpk`.
- L28: `GlobalTheory.T.cayley_endomorphisms_modular`, `GlobalTheory.lev_E_add_two`, `GlobalTheory.T.unitaryGlModule_level_sum_norm_sq_le`, `GlobalTheory.T.unitaryGl_projection_level_sum_sq_le`, `GlobalTheory.T.dual_tensor_cayley_weighted`; `BranchingSupport.Lev`, `.Shape`, `.IsMod`, `.AlgTens`, `.CasKLe`, `.WtNear`, `.casG`, `Rep.IsE`, `Formalism.REAL.IsUnitary`, `.GlRel`, `.Cas`, `.CasK`, `.ckv`, `Formalism.QuantumDeterminants.lowK`.
- L29, L30: `Gp91.GlobalTheory.T.family_setup_cayley_recursion`, `GlobalTheory.T.family_setup_cayley_recursion`, `Gp91.GlobalTheory.T.family_setup_cayley_bound`; `BranchingSupport.lenA`, `Formalism.MainNotions.S.lA`.
- L31: `GlobalTheory.T.oneMajorantLength_moment_lowestKType`, `GlobalTheory.T.inverseMajorantLength_moment_largeGap`, `BranchingSupport.Hsq`.
- L32: `GlobalTheory.T.majorantLength_twoSidedMoments_largeGap`, `GlobalTheory.Amp.HypZ`, `GlobalTheory.Amp.MomBd`; `GlobalTheory.GapIn.Hyp`, `GlobalTheory.GapIn.hyp_of_uniqGap`.
- L33: `GlobalTheory.TypeAsm.locDatC_of_besselOfW`, `GlobalTheory.TypeAsm.LocDatC`, `Formalism.L2.SG.LocWSOf.BesselOfW`, `Formalism.MainNotions.S.GoodW`, `Formalism.MainNotions.S.GoodS`.
- L34: `GlobalTheory.T.majorantLengthTailBound_of_moments`, `GlobalTheory.T.localDataTailBound_closedForm_largeGaps`, `GlobalTheory.TypeAsm.TailP`, `GlobalTheory.TypeAsm.TailAt`.
- L6: `GlobalTheory.TypeAsm.AmpP`, `GlobalTheory.TypeAsm.AmpAt`, `GlobalTheory.T.amplitudeBound_at_terms_of_localData`.

PROOF-READ:
- `GlobalTheory.DegVol.RefCov.covol_ref` (L18; with the statements of `TopLayer.top_layer`, `T.refLatticeStabilizer_middle_bottom_layers`, `T.existsUnique_mul_mem_box_triangular_layers`, `SkewFund.exists_fund_skew`, `T.exists_fundamental_set_rows_middleSpace`, `T.exists_unimodular_trace_on_middleSpace_lift`).
- `GlobalTheory.UnitW.prod_l2SG_eq` (L20 Step 3; uses `X.Wu_spec` for `\int ||W_u||^2 d nu_u = 1` and `X.nuQ_weil`).
- `GlobalTheory.T.siegel_height_bound_section` -> `GlobalTheory.Amp.SecBound.section_coord_le` (L21 Step 3(ii); input `GlobalTheory.T.moved_dual_vector_pairing_bounded_majorant`, STATEMENT-READ).
- `GlobalTheory.PieriBound.lowering_bound`, `GlobalTheory.PieriBound.bound_cast`, `Formalism.HermitianLatticeCounting.P.first_operator_norm_bound` (L27(c) ratio estimate).
- `GlobalTheory.hhJ_nonneg_of_cloud_eigen`, `GlobalTheory.cloud_node_projection_norm`, `GlobalTheory.cloud_node_projector_bound` (L28(d)); STATEMENT-READ `GlobalTheory.T.splitCasimir_resolvent_circle_bounds`, `GlobalTheory.T.splitCasimir_offDiagonal_norm_sq_le_of_level`, `GlobalTheory.shape_position`, `GlobalTheory.splitCas_eigenvalue_summand`, `GlobalTheory.T.unitaryGlModule_level_offDiag_normSq_le`.
- `GlobalTheory.UnipotentElement.exists_element` (L30; with `Formalism.HermitianLatticeCounting.ExpansionTerms.rankTwoSkewMatrix`, `.SkewVectorChoice`, `.majorantHermitianForm`).
- `GlobalTheory.TwoSidedMomentsGap.two_sided_moments_gap` (L32, value of C_H), `GlobalTheory.TypeAsm.TailTopGap.tailP_of_gap` (L34(b), thresholds 0 and max(1000, C_1)), `GlobalTheory.BesselPeriodNonzeroGap` file `ExistsKFiniteBesselPeriodNeZeroGap.lean` lines 23-200 and `GlobalTheory.BesselIsometry.besselQuotientMass_eq_const_mul_norm_sq_translates` (opening, closability route) (L32 Step 4).
- Diff of L6 and L7 against `build/before_pass4` and `build/before_pass3`.

### Statement audit

All 18 lemmas and the remark agree with the Lean: EXACT. Notes:
- L23 prints the extra clause `g_I >= 1`, proved by `flagPairDefiniteThetaLattice_le_fixed_index_bound` (`0 < N.gI g Λ`).
- L28(a) is the special case `epsilon = epsilon^natural` of `cayley_endomorphisms_modular`.
- L32 and L34(b) print the values of the existential constants. These are the witnesses in `two_sided_moments_gap` (`2 * |Cg| + 2 + |CT| + 10 * max 2 Cu`) and in `tailP_of_gap` (`0`, `max 1000 C₁`).
- Inner-product conventions were checked against Mathlib's `inner` (conjugate-linear in the first slot): `be`/`beInt`, `IsBeL` (`innerSL`), `hh`, `ev`, `IsUnitary`.

### Findings and changes in `P8_S6_a.tex`

1. L27(c), MAJOR, REPAIRED. The bound of the quotient of products by `beta_0^4` was asserted, with a pointer to `lowering_bound`. The real argument is in `first_operator_norm_bound` (235 lines). It is now written out:
   - the pairing of numerator and denominator factors along the interlacing;
   - each paired ratio is `<= exp(4|eta_a|/varsigma)`;
   - at most 3 (resp. 2) factors are left unpaired, each `<= 4 beta_0`;
   - the denominators are non-zero integers;
   - the result is `e(4beta_0)^3 <= beta_0^4`.
2. L28(d), BLOCKER (outline at the essential step), REPAIRED. The proof gave three claims as a pointer plus one phrase: the non-negativity of the transported form on the cloud summands, the norm `18/13`, and the node bound `3(6v_0)^{N-k}`. The description "gaps >= v_0/2" between node eigenvalues was also inaccurate: node eigenvalues are only 1 apart. The written argument follows `cloud_node_projection_norm`, `cloud_node_projector_bound` and `hhJ_nonneg_of_cloud_eigen`:
   - the spectral positions from `shape_position`;
   - the off-diagonal and resolvent bounds on the circle `|zeta + v_0/16| = 9v_0/16`;
   - the Riesz projection giving `18/13`;
   - the Lagrange factors giving `6v_0` each;
   - coordinatewise the eigen-equation gives `sum_{-} ||x_a||^2 <= ||x||^2/225`, hence `hh' >= 0`.
3. L28(c), MINOR, CLARIFIED. The off-diagonal sum is now written as the identity `<w,(2C_K - sum E_aa^2 - Cas)w>`, and the sharper Lean form `N * sum <= (v_0/16)^2 ||w||^2` (at level `<= 4N^2+2`) is stated; (d) needs it.
4. L29, MINOR, FIXED. The displayed chain contained a placeholder `\cdots`. It is replaced by `sum_d |H(rho(x)^{-1} omega, q_d)|^2 = ||rho(x)^{-1} omega||^2`, with the reason.
5. L30, MAJOR, REPAIRED. The Lie element `X` was described only as "a root vector normalised by Gram--Schmidt data". The construction of `exists_element` is now given, with the three pointers:
   - `X = e'v'^* H - v'e'^* H`;
   - `e'` is the residual of `x^{-1} hat e_a`;
   - `v'` is the unit vector with the prescribed `H`-pairings;
   - the bound `||X||_F <= 2 l_a`, and `xXx^{-1}` is nilpotent in `Lie N`.
6. L32 Step 1, MAJOR (wrong citation), FIXED. `Num` was justified by "the gaps (K3)", but L32 assumes only `Hyp_0`. `momentPieriNumerics_of_sizeHyps` uses `HypZ` = `Hyp_0`. The text now cites the clauses of `Hyp_0` (`res:P8.S4.R07.L3`(d)).
7. L32 Step 4, MAJOR, REPAIRED. Two faults:
   - The identity `int ||B_t(sigma(y)v)||^2 = c||v||^2` was justified by L26(a), which concerns rank-one functionals, and was stated only for translates. The pairing argument needs it on the span of the translates. The closed-intertwiner/Schur argument (A.6.24(a)) is now given, with polarization.
   - The double integral was garbled. It is now `F(g,y) = conj<sigma(g)v_0,v_0> <B_t(sigma(y)sigma(g)v_0), B_t(sigma(y)v_0)>`, evaluated in both orders: Schur orthogonality in one order; unfolding to a rank-one Bessel operator, which vanishes if `L_0` vanishes on K-finite vectors, in the other.
8. L20 Step 3, MAJOR, REPAIRED. The identity `prod_tau ||Phi^loc_tau||^2 = c_N c_H` was given without its key input. It is now derived from Weil's formula for `nu_u` with local cut-offs, `W_u = (x)_v W_{u,v}` and `int ||W_u||^2 d nu_u = 1` (Hida setting, R43a), following `UnitW.prod_l2SG_eq`.
9. L21 Step 3(ii), MINOR, CLARIFIED. Added the intermediate pairing bound `moved_dual_vector_pairing_bounded_majorant`, from which the box is read off.
10. Paragraph "Bessel setting, rank-one functionals and Pieri families", MINOR (one letter, two conventions), FIXED. Pass 4 declares `H_{p,k}(x,y) = conj(x)^T H y`, conjugate-linear in `x` as in R43d and consistent with the Lean (`herm v w = star w ⬝ᵥ (H *ᵥ v)`, `flat`, `ev`). L14--L22 use the form linear in the first variable. A parenthesis now says so.

No other text was changed. The proofs of L18, L19, L22--L26, L31, L33, L34, L6, L7 were checked against the Lean. They are research-level sketches whose key steps and intermediate statements are on the page, with pointers to declarations of moderate size, so they were left unchanged.

### Ledger

- No remark titled "Ledger" is in the file before or after this referee.
- The pass-4 removal of `rem:P8.S6.R05.ledger` is upheld. Its two items, the good local Bessel data and the two-sided tail bound, are on the page in L26--L34 after the repairs above.
- Nothing was restored.

### Build after Referee 4

`python build_section.py ... --name P8_S6_a_ref4` gives:
- `OK pages=78`;
- 0 undefined control sequences and 0 multiply defined labels;
- 147 undefined references, all to other sections (every `\cref` target is in the file or in `label_index.tsv`, except the pre-existing `eq:P8.S2.R06.normexp`, which is defined in `P8_S2_b.tex`);
- 0 non-ASCII bytes, CRLF kept.
