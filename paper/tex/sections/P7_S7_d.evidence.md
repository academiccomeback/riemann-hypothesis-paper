# Evidence file: chunk P7_S7_d (unit P7.S7.R21, Local Theorem A)

Output: `paper/tex/sections/P7_S7_d.tex`. The unit was tagged `[Origin F | Mode prove | Evidence SR | Ready C | Split REQUIRED]`.
It is written as 18 split items `res:P7.S7.R21.L1` ... `L18` followed by the theorem `res:P7.S7.R21`.

## 1. Root check

- First Lean root `Formalism.MainNotions.G.GramWindowAlt.theorem_A_closed_form_holds (D : D7) : IntegralityFromMetricForLargeConstants D`
  (file `Formalism/SharpRestriction/GrowthBounds/FockGramWindow.lean:24-26`). PROOF-READ (term:
  `closed_of_minimal_vector D PI.exists_minimalNormVector diagonal_rank_bound (restWinE_proved D)`).
  It is the statement of the unit: confirmed by unfolding `IntegralityFromMetricForLargeConstants`,
  `TransportedAlt`, `IntegralityFromMetric`, `Conclusion1`, `admitted`, `HI`, `meanKapT`, `depthD`
  (all in `Formalism/SharpRestriction/GrowthBounds/FlipOneThree.lean`, lines 1-324, READ in full).

## 2. STATEMENT PASS (Ready C)

All predicates of the statement were unfolded to the definitions printed in L1-L5 (no Lean identifier remains in the
printed statement). Table: Lean object -> paper object -> where printed.

| Lean | meaning | paper |
|---|---|---|
| `flipOneThree.Inst` (fields L, hm, W, Qq, O, Kf, ring instances, iota, sigma, jO, w, std, j, m, xa, xb) | local segment instance: local datum, unramified quadratic setting, segment index, margin, window extensions | L1 |
| `ColumnSystems.Loc` (p, n', m, TT, aT, bT, a, b', Y, Yb, N1, G', bl, bh, ccl, DLP, cs, c); `Loc.k = m+1`, `N`, `Q`, `La`, `de`, `E0`, `J0`, `seg` | data (i) of L1; k = m+1 (so Lean `X.r = k-1`) | L1 |
| `UnramifiedQuadraticSetting`, `HidaSetting` (STATEMENT-READ, lines 1-36 of its file) | setting of P7.S7.R01 (W, sigma, O complete DVR, w^2=p, residue field p^{2n'}, integers are squares) | L1 (ii), cited to P7.S7.R01 |
| `vK`, `ordW`, `ramE` (ObjPol.lean 27-40) | valuation of K = Frac O normalised by v(p)=1 | L1 (ii) |
| `numSeg`, `segStart`, `segNext`, `cdist`, `segG`, `segDists`, `segS`, `segPos`, `segData`, `SegData` (`sigma`, `G`, `d`, `bTop`, `bPlus`, `a`, `Y`, `La`, `E0`), `SegData.P/Qj/t/A0`, `uTop` (ObjSeg.lean 111-337) | segments, positions, s^flat, t_seg, P_i, Q_beta, A_0, tie positions | L1 (iv),(v) |
| `Inst.winA` | window W | L1 (vi) |
| `lgA`, `kappaOneExponent`, `kappaZeroExponent`, `depthD` | lg, kappa_1, kappa_0, D(C) | L1 |
| `flipOneThree.HI`, `ColumnSystems.WindowHypotheses` (25 conjuncts), `CBound`, `InWin`, `Inst.InWinA` | (W1)-(W11), (CB), (H1)-(H4), "lies in the window" | L2 |
| `SegBlock`, `coarseA`, `coarseC`, `oEff`, `cap`, `Oplus`, `DigitsOK`, `Kept`, `specConst`, `segChain`, `segTies`, `segmentCapacities`, `blockBase`, `blockData`, `BlockData.withMargin` | blocks, coarse parts, capacities, compatibility, kept blocks, letters, ties, thresholds with margin | L3 |
| `fock`, `ChainLetters`, `chPol`/`Pol`, `glAct`, `chWt`, `chStable`, `YCond`, `Yjt`, `YjtZ`, `IntPol`, `BVar`, `chainEmb`, `xiVar`, `scalZ`, `scalS`, `BlockData.Ehat`, `BlockData.Eplus`, `XiPolZ`, `BlockData.LevelOK`, `BlockData.letterAt`, `BlockData.lettersAt`, `BlockData.gens`, `BlockData.SSZ`, `bbSpec`, `expFact`, `blockLat`, `blockRank`, `segLat`, `segForm`, `SatIn`, `PrimIn`, `GoodSub`, `vLE`, `GoodShare`, `badShare`, `kapT`, `meanKapT` | Fock form, letter spaces Y, block ring, levels, block lattice, segment lattice, good sublattices, bad share | L4 |
| `admitted` = adm1, adm2, adm3, `ArchimedeanSignatureMatching`, adm5, adm6, adm7, adm8, adm9, adm10, adm11 (FlipOneThree.lean 138-302); `PTool`, `chOps`, `chOps'`, `Inst.BlockLetters`; `GLOps`, `weightSp`, `IsGLRep`, `IsHWV`, `IsIrrHW`, `Dominant`, `ellWt`, `UZgens`, `UZmon`, `Umon`, `UZStable`, `UZLattice`, `Delta`, `Nabla`, `otherWts`, `isoSub`, `IsIsoProjSet` (ObjPol.lean 200-401); `HB`, `g0r`, `chiB`, `evalG`, `resMat`; `PPath`, `HStrip`, `colH`, `pEnd`, `wedgeR`, `contrR`, `colStep`, `letVec`, `Kcol`, `colRange`, `Psi`, `tabCol`, `IsSt` (ObjPol.lean 297-463); `kappaMarginBound`, `gaussianNumber`, `segRank`, `dimHH`, `VHH`, `hhWt`, `hhDeg`, `letterWt`, `nuOf`, `tensorLat`, `dualWeyl`; `rankOnDigits`, `dimMM`, `symDim`, `digitBlock` | (A1)-(A11) | L5 and Remark after L5 |

STATEMENT PASS notes:
- (A4)-(A7) are statements about all DVRs / fields of characteristic 0 and do not involve X; they are printed in condensed
  form. (A1)-(A11) are all printed because they are hypotheses of the Lean statement.
- The Lean statement has a parameter `D : Formalism.BasicNotions.D7` (a point of the global proof); every clause takes it
  as an unused argument (`_D`). The paper drops it (stated in a remark after L1).
- The theorem's constant C is existential in Lean; the proof read here produces the absolute value C = 2(31e^3+5)e^3
  (printed in a remark, not in the statement).

## 3. Disagreements between the statement_sketch and Lean

- Sketch: "(adm9) dimension counts by Gaussian binomials". Lean: an inequality with the Gaussian number
  `gaussianNumber (p^{n'}) (m+1) = (q^k-1)/(q-1)`, not a Gaussian binomial. Printed as in Lean.
- Sketch writes (r+1) for the rank; in the paper r+1 = k (Lean `Loc.k = m+1`, `X.r = m = k-1`). Same mathematics.
- The sketch does not mention the unused parameter D (point); see above.
- No other disagreement: quantifier order, thresholds T0, T1, T2, depth D = C Y^2 N1^2 (r+1)^2 lg + 2 kappa_0,
  kappa_0 = 2 N_t (r+1) log_p a, and the bound C (t_seg+1) N1 / Y agree with Lean.

## 4. Declarations read, by item

PROOF-READ = Lean proof body read and the printed proof follows it. STATEMENT-READ = only the statement read.

- L1-L5 (definitions): all Lean definitions listed in the table of section 2: STATEMENT-READ (definitions read in full).
- L6: `badShare_le_one`, `badShare_le_of_goodShare`, `finrank_le_of_le`, `vLE_mono`, `GoodSub_mono`, `segSub`,
  `segSub_good`, `blockForm`, `fock_zero_right'` (CountingStatementReduction.lean 2262-2390): PROOF-READ.
- L7: `kept_finite`, `rk_coarseA_le`, `rk_coarseC_le`, `rk_cap_le` (2496-2550), `rank_prod_dom`, `rank_pi_dom`
  (2557-2585), `finrank_segSub`, `finrank_segSub_zero`, `segLat_eq_segSub`, `rank_segSub` (STATEMENT-READ),
  `span_denominator`, `toSpan_loc`, `rank_eq_rank_span`, `finrank_eq_finrank_span`, `intPol_le_bbSpec`,
  `exists_smul_mem_intPol`, `span_inf_bbSpec`, `finrank_blockLat`, `restRk_proved`, `totalDegree_*`, `degBound`,
  `gens_totalDegree_le`, `span_SSZ_le`, `span_SSZ_finite` (3617-3835): PROOF-READ (except the four marked
  STATEMENT-READ; their content is the rank of a finite product, written from `rank_pi_dom`).
- L8: `keptSum`, `clSum`, `keptSum_eq_sum`, `clSum_eq_sum`, `keptSum_eq_classes` (2954-3026), `MCl` (3069),
  `Ev`, `mem_Ev`, `card_Ev`, `card_Ev_digits`, `symDim_eq`, `symDim_choose`, `symDim_digits`, `choose_ratio`,
  `fA`, `fC`, `cstM`, `mCl_factor`, `MCl_eq`, `restFlat_proved`, `Kflat_num`, `Kflat_le`, `restFlat_exp`
  (3184-3567): PROOF-READ.
- L9: `double_count` (2766-2836): PROOF-READ.
- L10: `card_box`, `meanBox`, `meanBox_mono`, `meanBox_one_le`, `meanKapT_eq`, `meanKapT_le_one`,
  `counting_statement_small_range`, `RemainingCountingStatement`, `counting_statement_of_block_form` (2393-2455),
  `shareB`, `BlockFormSegmentRemaining`, `block_form_of_segment_form`, `counting_statement_of_segment_form`
  (2687-2757), `realW`, `realW_top`, `realW_plus`, `realW_mem`, `DCl`, `digSet`, `clSet`, `Compat`, `mCl`, `bRank`,
  `box`, `rankOnDigits_eq`, `realise`, `rank_ge` (2903-3064), `DigitClassDimensionComparison`, `RestFlat`,
  `box_card`, `meanBox_eq`, `mean_of_classes`, `RestRk`, `ScaledSegmentRemaining`, `shareB_eq`,
  `segment_form_of_scaled_form`, `counting_theorem_of_remaining_sum` (3069-3175), `SegmentWeightedCountingBound`,
  `remaining_of_segment_bound`, `counting_statement_of_digit_class_rank_form`, `counting_statement_of_digit_class_form`
  (3570-3610), `counting_statement_of_digit_class_rank`, `thr_mono_ge`, `DigitClassRemaining`,
  `DigitClassRemainingUniform`, `counting_statement_uniform_of_digit_class` (3838-3877), `AdmNoK`,
  `admissible_without_key_of_admissible`, `thr_mono` (2456-2475): PROOF-READ. `segPos_inj`, `segPos_ne_next`:
  STATEMENT-READ (used for the extension map of the top inputs).
- L11: `HIFacts`, `hiFacts` (1620-1684), `SegFacts`, `segFacts` (CoarseCLower.lean 11-97), `p25`,
  `lgA_ge_one_facts`, `kap0A_nonneg_of_hiFacts` (KappaZeroNonneg.lean 50-69): PROOF-READ.
- L12 (definition): `gmL`, `gmT`, `gmB`, `Ljj`, `degFact`, `bejj`, `badLvl`, `badY`, `dimY`, `dXi`, `levels`, `gB`, `Lv`,
  `lv`, `bLvl`, `bY`, `rL`, `blockBadness`, `kapS`, `D1r`, `levelPassageLoss`, `cbox`, `topA`, `upd`, `idx`
  (BlockBoundUniformiser.lean 1-96); `Formalism.GM.tiePhi`, `tieE`, `tieF` (LevelSum.lean); `Formalism.GM.M.Letters`,
  `Pol`, `IntPol`, `PolZ`, `glAct`, `wt`, `GlStable`, `YCond`, `Y`, `YZ`, `fock`, `fockN`, `tiePhiAt`, `TieData`,
  `TieData.phi`, `goodCount`, `bad` (GoodCount.lean 1-101); `TieData.phis` (StatementTM.lean 20-22);
  `BlockData.phiAll` (LevelLattice.lean 18-26); `BlockData.SSZ`, `BlockData.lettersAt`, `XiPolZ`, `BlockData.LevelOK`
  (WithMargin.lean): STATEMENT-READ (definitions read). `mem_levels_iff`, `levelOK_gB`, `mem_lv`, `segChain_deg_even`,
  `segChain_deg_odd`, `segChain_deg_last`, `uTop_ge` (DigitsOKOfCompat.lean 13-76): PROOF-READ (used for (i)).
- L13: `digitsOK_of_compat`, `mem_cbox'`, `idx_sub`, `restFree_proved` (DigitsOKOfCompat.lean 78-191): PROOF-READ.
- L14: `ratio_num`, `topA_spec`, `upd_mem`, `prod_ratio`, `ratioCondition_of_segFacts` (RatioConditionOfSegFacts.lean
  9-210), `coarseC_lower`, `coarseA_upper`, `win_ge` (CoarseCLower.lean 103-133): PROOF-READ.
- L15: `depth_num`, `restDepth_proved` (KappaZeroNonneg.lean 9-90): PROOF-READ.
- L16: `assemble` (MonomialFactorials/Imports.lean 7-70): PROOF-READ.
- L17 (proposition, four level bounds): `BlockBoundUniformiser`, `RestPlus`, `RestTM`, `RestDir`, `RestFree`, `RestRatio`,
  `RestDepth` (BlockBoundUniformiser.lean 98-156), `RestOpen`, `RestOpenE` (ClosedOfOpenConditions.lean 26-32),
  `RestOpen4`, `RestOpen4E`, `thresholds_mono_normalized`, `openE_of_open4` (ThresholdsMonoNormalized.lean 13-48),
  `restTM_closed` (EpsilonBoundMConstant.lean 228-236), `restTM_exists` (RestTMExists.lean 14-18): statement and the
  assembly terms PROOF-READ (this fixes C_M = 1 and the form of L17); the proofs of the four bounds are NOT read
  (Ledger, section 6). Also STATEMENT-READ only: `RestOpen5/5E`, `directions_of_positive_part`,
  `RestOpen6/6E`, `positive_of_dimension_change`, `RestOpen7/7E`, `restricted_bounds_weaken_from_seven_to_six`,
  `RestOpen8/8E`, `restricted_bounds_weaken_from_eight_to_seven`, `RestOpen9/9E`,
  `restricted_bounds_weaken_from_nine_to_eight`, `theorem_A_closed_of_nine_open_bounds`, the chain
  `closed_of_minimal_vector` ... `closed_of_open_directions`, `RestWinE`, `symmetric_dims_of_windows` (PROOF-READ),
  `integralityFromMetric_of_orthBasisLat`, `restWinE_proved` (body read, its lemmas not), `restTMHyp_of` (partly read),
  `RestTMSize`, `alternative_mean_value_theorem` (body read: it is `theoremMV7` applied to the hypotheses).
- L18: `rank_le`, `mem_cbox`, `clSum_levels`, `claim2`, `digit_class_dimension_comparison_of_remaining_estimates`,
  `RestAll`, `segment_weighted_counting_bound_of_all_remaining_bounds`, `RestAllE`, `rest1DAE_of`,
  `theorem_A_closed_of_all_remaining_bounds` (SegmentWeightedCountingBoundOfAllRemainingBounds.lean 12-188),
  `thr_mono_seg`, `restAllE_of_open`, `closed_of_open_conditions` (ClosedOfOpenConditions.lean 10-46): PROOF-READ.
- Theorem `res:P7.S7.R21`: assembly from L17 and L18/L10 PROOF-READ (`closed_of_open_conditions`,
  `restAllE_of_open`, `theorem_A_closed_of_all_remaining_bounds`, `rest1DAE_of`,
  `counting_statement_uniform_of_digit_class`, `counting_statement_of_digit_class_rank`, `thr_mono_seg`,
  `thr_mono_ge`). Thresholds: those of L17 with T2 replaced by max(T2,2); constant
  C = max(2((30+C_M)e^3+5)e^3, 18(1+C_M)+20) with C_M = 1.

Census entry `audit_C7#C7-R49` read (one paragraph; matches the Lean statement).

## 5. Results used that are not in the unit's deps

- None from other units beyond the deps, except: the proof of L17 (not printed) uses P7.S7.R38 (MV7) and
  P7.S7.R39 (Smith normal form), both in deps. P1.S5.R09, P3.S4.R02, P3.S4.R03 (in deps) are not used: they enter
  the Lean statement only through the unused point parameter D.
- Standard facts quoted by name: rank of a module over a domain is invariant under localisation (Mathlib
  `IsLocalizedModule.rank_eq`); additivity of rank in exact sequences over a domain; elementary binomial identities.
- Route differences: none of substance. In L10 the five Lean reductions (`counting_statement_of_digit_class_rank`
  ... `counting_statement_of_block_form`) are merged into one proof; in L4 the segment lattice is written as a finite
  direct sum instead of a submodule of the product over all blocks (Remark after L4).

## 6. LEDGER

Ledger entry (in the paper: Remark "Ledger" after `res:P7.S7.R21.L17`). Not established in the paper:
Proposition `res:P7.S7.R21.L17` (the four level bounds (LB1)-(LB4) with C_M = 1, under the thresholds of
`RestOpenE`). Lean entry point: `Formalism.MainNotions.G.SymmetricFormBlocks.openE_of_open4` applied to the
`RestOpen4E` produced by the chain from `Formalism.MainNotions.G.GramWindowAlt.theorem_A_closed_form_holds`.
Components, with Lean entry points (proposed further lemma list for the editors, rule W9):
1. (LB3) `RestTM`: `restTM_closed` -> `restTM_exists` -> `restTM_of` (RestTMExists.lean 9-13) with
   `alternative_mean_value_theorem` = `Formalism.InvariantFactorPaths.MC.Top.theoremMV7` (P7.S7.R38, Ready D),
   `restTMHyp_of`, `restTMSize_proved` (RestTMSizeOf.lean), `restTMEps_proved` (EpsilonBoundMConstant.lean),
   instance `XMof`.
2. (LB1) `BlockBoundUniformiser`: `block_bound_of_dual_families` (BlockBoundOfDualFamilies.lean) applied to
   `block_valuation_over_Zp_holds` (BlockValuationOverZpHolds.lean, with BlockValuationZpOf*.lean) and `RestBCdim`
   (`restBCdim_of` from `RestBClvl`, MemLevelsIff.lean / RestBCdimOfYbc.lean); base change O <-> Z_p in
   StructureSheafH1BaseChange.lean, StructureSheafH2BaseChange.lean.
3. (LB2) `RestPlus`: `restPlus_of` (RestPlusOf.lean) with `RestPlusA` (`plusACondition`, PlusAWICondition.lean),
   `restRankL_proved` (RestRankLProved.lean), `RestPlusB` (`restPlusB_of` from `RestOrth`, `RestWin`,
   BejjSmulLeft.lean).
4. (LB4) `RestDir`: `restDir_of` (RestDirOf.lean) with `RestDirQ` (`restDirQ_of`, RestDirOfLvl.lean;
   `restSumSpan_proved`, RestSumSpan.lean) and `restDimBC_proved` (RestDimBCProved.lean).
5. The sources of `RestBClvl`, `RestOrth`, `RestWin`, `RestLvlDim`: `open_conditions_base_change`,
   `orthogonal_of_symmetric_finite`, `restYbc_of_funY`, `restFunY_proved` (RestDecompProved.lean),
   `symmetric_finite_of_windows`, `windows_of_symmetric_dims`, `symmCondition`, `orthLat_of'`, `orthBasisLat_of`,
   `freeLat_proved`, `goodLeSmall_of` (GoodLeSmallMat.lean), `orthSplit_of_min` (OrthSplitOfMin.lean),
   `PI.exists_minimalNormVector`, `diagonal_rank_bound`, `restWinE_proved` (`restWin_of_lvl`, `winLvl`,
   `restWinNum_proved`, `a_mem_win`), `Formalism.GM.Top.windowFullAP`, `Formalism.GM.smith_form_p_adic_integers`.
Size: dominated part about 2,700 lines under `closed_of_minimal_vector`, of which about 1,700 lines belong to MV7.
Consequently `res:P7.S7.R21` is proved in the paper conditionally on `res:P7.S7.R21.L17` only.

## 7. Notation proposals for the editors (W6)

Local symbols introduced in L1-L5, L12 (none is a macro of macros.tex): `\mathcal T_{loc}` (local top set, Lean TT),
`a_\theta, b_\theta` with residues `\theta` in Z/n' (Lean aT, bT; `\theta` used instead of `s`/`t` to avoid clashes),
segment index `\beta`, segment length `s`, `s^\flat` (Lean sigma), `t_{seg}`, `e_i` (segment distances, Lean d),
`\pi_i` (positions), `P_i, Q_\beta, A_0`, top inputs `\alpha`, last input `\alpha_+`, margin `\varrho` (Lean m),
window extensions `y_a, y_b` (Lean xa, xb), block components upright `o, w, g` (Lean o, w, sg) to avoid the fixed
letters o (order), the uniformiser w and g_0,g_1; `c_\star` (Lean cs) to separate it from the constant `C_s`;
`\kappa_T`, `\kappa_m`, `\kappa_S`, `\kappa_0`, `\kappa_1`, `\lambda_pass`, `D_1(C_M)`. The rank k is the integer
Lean stores as `m+1`; the polynomial variables have k-1 columns.

## 8. Build

`python paper/tex/build_section.py .../P7_S7_d.tex --name P7_S7_d`: OK, **22 pages**, 0 undefined control
sequences, 0 multiply defined labels, 4 undefined references (res:P7.S7.R01, res:P3.S4.R02, res:P7.S7.R38,
res:P7.S7.R39; other chunks), 34 overfull boxes (long Lean names in \Lean lines, max 162pt).

## REVIEW RESPONSES (referee P7_S7_d, repair pass)

Review: `paper/tex/reviews/P7_S7_d.review.md`. Each changed statement was re-checked against the Lean named there.

1. BLOCKER L17 (four level bounds not proved; Ledger only partly justified): NOT REPAIRED (size: about 1,000 readable Lean lines plus MV7). Added a Status line under L17; Ledger rewritten: states that `RestOpenE` has an existential `C_M` and that the value 1 comes from `restTM_exists`/`restTM_closed`/`openE_of_open4`; item (a) now says that (LB3) is a reduction to P7.S7.R38 that can be written now and lists its declarations (`restTM_of_rests`, `cbox_eq`, `Wl`, `box_of_fibres`, `fibre_ineq`, `XMof`, `restTMHyp_of`, `restTMSize_proved`, `lvlRoom_of`, `restTMEps_proved`); final paragraph says the remaining ~1,000 lines are readable and are the proof still to be written.
2. L7 proof cited a Mathlib lemma: fixed; replaced by an elementary argument (O- and K-independence coincide after clearing denominators; maximal O-independent family is a K-basis of K M); (c) now derived from the same characterisation (K(+M_b) = +K M_b).
3. L1 (ii) description of the setting: fixed; restated via P7.S7.R01 (a) with the Lean fields of `HidaSetting`/`UnramifiedQuadraticSetting` (p-adic completeness, `sigma^{n'} = id`, Frobenius congruence, O finite over W and complete, `w^2 = p`, `|O/w| = p^{2n'}`, integers squares, `K_f` a field of fractions of O, iota extends iota_0); K := K_f.
4. L1 (iv) distinctness of positions: fixed (one-line proof: positions are the odd elements with the given distances, theta_{beta+1} is even).
5. Totality conventions (window at Y = 0, logarithms outside (W)): fixed; the opening conventions paragraph states the formalization's conventions (log 0 = 0, log y = log|y|, a/(kY) = 0 at Y = 0) and that under (W) they never matter; L1 (vi) refers to it.
6. Remark after L1 named the Lean field `m`: fixed (identifier removed).
7. L4 (vii): fixed; L is an O-submodule of a K-vector space (torsion free), the bad share is defined for finite rank, the reason why 0 is good is given, and the formalization's value for infinite rank is recorded (does not occur, L7).
8. (A4)-(A7): fixed; HB defined for r' >= 0, (A4)-(A6) for r' >= 1, (A7) for r' >= 0, as in `ArchimedeanSignatureMatching`, `adm5`, `adm6`, `adm7`.
9. (A9): fixed; distinct k x k matrices of variables per (theta, +-) (`tensorLat`) and the dual Weyl space cited as D_{K_f}(nu) of P7.S7.R01 (c) (`dualWeyl`).
10. W6 clash n' (residue degree) vs functions n', r', m' of L9: fixed; renamed to sans-serif n, r, m in L9 and in its application in L10.
11. W6 clash g (polynomial factor, L4 (v), L12 (ii)) vs badness function (L10, L18): fixed; the function is now fraktur g; the sum G' in L10 step 2 (clash with the parameter G') renamed Gamma.
12. W6 clash Delta (digit classes) vs Delta(v) (A2): fixed; the set of digit classes is now Dig.
13. W6 reuse of letters with a fixed global meaning (block b, epsilon, x, xi, u, j, q, t_seg, o, f, d'): not changed in this pass (global notation decision); proposal to the editors: as in chunk P7_S7_b, sans-serif local letters (block bsf, epsilon_c -> esf, x -> xsf in L9/L16, xi_c -> omega_c, primitive vectors u -> usf, levels j -> jsf, threshold index q -> qsf).
14. L12 (iii) display overfull by 95pt: fixed (split into a gather).
15. Ledger cited scrambled file names: fixed; replaced by declaration names (`block_valuation_Zp_of_numeric_bound`, `restValNum_proved`).

16. (typesetting, found while rebuilding) text overfull boxes of 26-48pt (derived-quantities line of L1, L10 (ii), L16 proof, L18 statement and proof): fixed by displays; five text boxes of 13-17pt remain.

Build after repair: `build_section.py ... --name P7_S7_d`: OK, 23 pages, 0 undefined control sequences, 0 multiply defined labels, undefined references only to other chunks (P7.S7.R01, P3.S4.R02, P7.S7.R38, P7.S7.R39), 26 overfull boxes > 10pt (21 in `\Lean` lines with unbreakable long names, 5 text boxes of at most 17pt). All 241 names in the `\Lean` lines exist in the index.

## CLOSURE (closing editor, job P7_S7_d, 2026-11-30)

Ledger remarks before: 1 (`rem:P7S7R21-ledger`, under `res:P7.S7.R21.L17`). After: 0. The blocker of the review
(finding 1: proof of `res:P7.S7.R21.L17`, the four level bounds, missing) is repaired: L17 now has a complete proof,
prepared by six new numbered results `res:P7.S7.R21.L19` to `res:P7.S7.R21.L24` placed between the proof of L16 and
L17. The printed statement of L17 is unchanged; its `\Lean` line was extended (all earlier names kept). The label
`rem:P7S7R21-ledger` is kept on a remark now titled "On the proof of the level bounds", which records facts about the
proof (not open items).

Namespaces below: SFB = `Formalism.MainNotions.G.SymmetricFormBlocks`, GWA = `Formalism.MainNotions.G.GramWindowAlt`,
KP = `Formalism.InvariantFactorPaths.KP`, GM = `Formalism.GM`.

### Facts about the Lean proof found in this pass (all PROOF-READ)

- Root `GWA.theorem_A_closed_form_holds` = `closed_of_minimal_vector D PI.exists_minimalNormVector diagonal_rank_bound
  (restWinE_proved D)`; the chain `closed_of_*` / `RestOpen9E -> ... -> RestOpen4E -> openE_of_open4 -> RestOpenE`
  was read link by link; `RestOpen = BlockBoundUniformiser /\ RestPlus /\ RestTM /\ RestDir` are (LB1) to (LB4).
- The admissibility hypothesis of the formal statement (clauses (A1), (A2), (A3), (A8) to (A11), predicate `AdmNoK`)
  is carried by `RestOpenE` but is not used anywhere in the proof of the four bounds; only (HI) is used. The
  thresholds produced by the chain (`thresholds_mono_normalized`, `openE_of_open4`) are T_0 = T_1 = 1, T_2 = 2, and
  C_M = 1 (`restTM_exists`). The text states this (proof of L17, first lines; remark `rem:P7S7R21-ledger` (1), (2);
  `rem:P7S7R21-used-clauses`; `rem:P7S7R21-constants`).

### Per Ledger item

(a) (LB3) from the mean-value theorem MV7. Kind (4) for the reduction; MV7 itself kind (1), cited as
    `res:P7.S7.R38` (file P7_S7_b; hypotheses (a) to (e), kappa = 3(s+2) r^2 lg, D = floor(t(E+kappa)+kappa) read in
    the printed statement and matched with the instance `XMof`).
    PROOF-READ: `SFB.restTM_exists`, `restTM_closed`, `restTM_of_rests`, `fibre_ineq`, `lvlRoom_of`, `box_of_fibres`,
    `cbox_eq`, `XMof`, `cm`, `Nl`, `lLL_ovr`, `restTMHyp_of`, `restTMSize_of`, `restTMSize_proved`, `restSI_proved`,
    `Yl_bound`, `restTMEps_of`, `restTMEps_proved`, `epsFacts`, `flipOneThree.InstM`, `flipOneThree.ModelLatticeRank`,
    `CountingStatementReduction.alternative_mean_value_theorem` (it is `theoremMV7` restated).
    STATEMENT-READ: `S_bound`, `lower_bound_initial_multiplicity`. Not read: the proof of MV7 (belongs to P7_S7_b).
    Action: written in the proof of L17, part "(LB3)" (fibre decomposition of cbox(delta), eq:P7S7R21-fibre,
    application of `res:P7.S7.R38` with r = k-1, a = a, E = Y kappa_S, d = 1), with three pointers (below).

(b) (LB1). Kind (4).
    PROOF-READ: `SFB.block_bound_of_dual_families`, `block_dual_family_bound`, `block_valuation_over_Zp_holds`,
    `block_valuation_Zp_of_numeric_bound`, `block_valuation_Zp_of_valuation_bound`,
    `block_valuation_Zp_of_lattice_inclusion`, `restValNum_proved`, `loss_num`, `hypU_proved`, `hypTie_proved`,
    `gB_deg_le`, `gB_blockOK`, `restLL_of`, `blkZ_gen`, `Th`, `lvC`, `Th_fock`, `Th_orth`, `val_gen`, `lat_tie`,
    `decomp`, `restDecomp_proved`, `segChain_deg_le`, `KP.LL.LevelLattice_of`, `KP.LL.pair_induction_holds`,
    `KP.Top.levelLattice` (term), `GM.FockB.step_same`, `GM.FockB.step_orth`, `goodSub_of_dual` (first half of the
    body; the text gives its own complete proof of the statement, L23 (a)).
    STATEMENT-READ: `GM.ProjS.fh_P`, `GM.ProjS.eig_P`, `GM.F_pow_E_pow`, `GM.ProjS.fockForm_raiseAug_pow_augLift`,
    `GM.FockB.chain_main`, `chain_orth`, `goodA`, `KP.LL.harmonicProjection_expand`, `pst_scal_mem`,
    `factorial_choose_signed_sum_eq_zero`, `tieF_pow_apply_eq_zero_of_min_lt`, the predicates `PairStep`, `LatTie`,
    `PLLin`, `CommPL`, `ParamPL`, `MidTop`, `MidPEq`, `JoinCondition`, `PlusCondition`, `Mid`, `MidP`, `HypJoin`,
    `HypU`; `val_lvC_le`, `val_letters_le`, `dTot_le`, `SSZ_support`, `GM.fock_block_decomposition` (term).
    Not read (bodies): `stepTie`, `stepPlus`, `midTop`, `midPEq`, `fock_blocks_of_weights`.
    Action: L19 (objects), L20 (one tie; the sl_2 computation is written out in the text and proves (a) to (d)
    directly, so the statement-read Lean lemmas of this layer are matched by statement, not followed line by line),
    L21 (a), (b), (d), (e), L22, L23 (a), and the part "(LB1)" of the proof of L17.
    Note on L21 (d) (lattice comparison p^eta Theta_l(u) in SSZ_{Z_p}): the text's proof (Steps 1 to 3: expansion of
    the harmonic lift, integrality of (m!)^{-2} F^m on divided-power lattices with the loss counted by (V1), (V2),
    induction over the ties) follows `LevelLattice_of` / `pair_induction_holds` / `lat_tie` / `hypTie_proved` /
    `hypU_proved` (PROOF-READ) and uses the statements of `PairStep`, `LatTie` and their components (STATEMENT-READ);
    the bodies `stepTie`, `stepPlus`, `midTop`, `midPEq` were not read, the corresponding steps are argued directly
    in the text.

(c) (LB2). Kind (4).
    PROOF-READ: `SFB.restPlus_of`, `restPlusA_of`, `plusAW_of_blockOK` (second half), `restPlusB_of`, `RestOrth`,
    `RestWin`, `bad_le_sub`, `OrthLat`, `restOrth_of`, `orthCount_of`, `GWA.restWinE_proved`, `WinLvl`, `x0N`, `lgN`,
    `restWin_of_lvl`, `winLvl`, `int_lvl`, `bnd_phisB`, `phi_pair`, `cW_*`, `win_abs`, `bad_le_smith`,
    `gramWindow2_proved`, `restWinNum_proved`, `oplus_le_a` (first half), `first_coefficient_le_div`, `cap_le'`.
    STATEMENT-READ: `lead_bound`, `PI.LatMin`, `OrthMin`, `Formalism.GM.Top.windowFullAP` (it is the paper's
    `res:P7.S7.R38.L7`).
    Not read (bodies): `orthBasisLat_of`, `freeLat_proved`, `orthSplit_of_min`, `goodLeSmall_of`,
    `PI.exists_minimalNormVector`, `diagonal_rank_bound`, `symmCondition`, `phisB_selfAdj`, `restRankL_proved`,
    `finrank_Ljj_le`. The facts they provide are proved directly in the text: orthogonal basis of a symmetric form
    over Z_p, p odd, and the count n_1 <= rk L <= n_1 + bad (L23 (b), by a minimal-valuation vector and a rank
    argument modulo p); symmetry of the level forms (proof of L17, (LB2), from the adjointness of E and F);
    rk L_l = dim Y nu(l) (proof of L17, eq:P7S7R21-rkL).
    Action: L23 (b), L24 (a), (b), and the part "(LB2)" of the proof of L17.

(d) (LB4). Kind (4).
    PROOF-READ: `SFB.restDir_of`, `restDirQ_of`, `restSumSpan_proved`, `restDimBC_proved`, `restBCdim_of`,
    `lvlDimCondition`, `lvlDim_gen`, `sum_finrank_le_of_indep`, `GM.M.ss_direct`, `ss_sat`, `GM.M.SSD.absDirect`,
    `GM.M.topV`, `Q_of_top`.
    Action: L21 (c) (independence of the levels by the top S-degree), L22 (c), and the part "(LB4)" of the proof of
    L17.

(e) The predicates RestBCdim, RestOrth, RestWin, RestDirQ and the chain producing them. Kind (4).
    PROOF-READ: the reduction chain (files of `closed_of_minimal_vector`, `closed_of_splitting_matrix`,
    `closed_of_orthogonal_splitting`, `integralityFromMetric_of_orthBasisLat`, `closed_of_orthogonal_basis`,
    `closed_of_orthogonal_lattice`, `closed_of_symmetric_dims`, `closed_of_symmetric_windows`,
    `closed_of_coefficient_function`, `closed_of_symmetric_finite`,
    `integrality_from_metric_of_orthogonality_window`, `theorem_A_closed_of_nine_open_bounds`, ...,
    `closed_of_open_directions`, `thresholds_mono_normalized`, `openE_of_open4`), `BlockBoundUniformiser.lean` (all
    predicates), `restYbc_of_funY`, `restYbc_of`, `restBCdim_of`, `iotaX`, `finrank_span_blockData_gens` (most of the
    body), `li_map` (statement and first 14 lines).
    STATEMENT-READ: `RestFunY`, `RestClear`, `RestYbc` (definitions). Not read: body of `restFunY_proved`; the fact
    it provides (the highest-weight spaces over K are spanned by the images of those over Q_p, for exponent rows in
    a box) is proved in the text, L22 (a), by solving the defining linear system over Q_p.
    Action: L21 to L24 as above; the chain itself is bookkeeping and is not reproduced (the proof of L17 proves the
    four bounds directly from L19 to L24).

(e') Smith normal form over Z_p. Kind (2), classical; cited at the place of use (proof of L24 (a)) through the
    paper's own statement `res:P7.S7.R39` (ii) (file P7_S7_c; printed statement read: every Z in Mat_rho(Z_p) is
    U diag(alpha) V with U, V in GL_rho(Z_p)). PROOF-READ: `bad_le_smith`. No Appendix A request.

(e'') Valuation-window lemma. Kind (1): `res:P7.S7.R38.L7` (file P7_S7_b, Lean `Formalism.GM.Top.windowFullAP`,
    STATEMENT-READ; printed statement read and matched with its use in `gramWindow2_proved`, PROOF-READ). Cited in
    the proof of L24 (a), together with `res:P7.S7.R38.R1` (2) (good count through the Smith decomposition; printed
    text read).

(MV7) Kind (1): `res:P7.S7.R38`, see (a). Its own proof is the business of P7_S7_b (which has its own closing
    editor); L17 (LB3) depends on it as printed there.

### Statements added, with their first Lean root and the relation to it

- `res:P7.S7.R21.L19` (definition): objects only. (i) `GM.M.tieP`, `tieEh`, `tieFh`; (ii) `SFB.Th`, `bePhi`,
  `phisB`; (iii) `GM.M.BlockData.SSZ`, `SFB.bejj`, `degFact`, `lvC`, `Ljj`; (iv) `SFB.aBig`, `expU`, `GWA.x0N`,
  `lgN`; (v) `SFB.iotaX`. All PROOF-READ (definitions unfolded).
- `res:P7.S7.R21.L20`: (a) `KP.LL.harmonicProjection_expand`, (b) `GM.ProjS.fh_P`, (c) `GM.FockB.step_same`,
  (d) `GM.FockB.step_orth`. Stated for one tie over a field of characteristic 0; the Lean statements are for the tie
  variables of a block ring (`TieVars`, `ZSFree`, `BiHom`). Same content; the text's proof is self-contained.
- `res:P7.S7.R21.L21`: (a) `SFB.gB_deg_le` (with `gB_blockOK`), (b) `Th_orth`, `Th_fock`, (c) `GM.M.ss_direct` /
  `SSD.absDirect` in the form used by `restSumSpan_proved`, (d) `restLL_proved` / `KP.Top.levelLattice`,
  (e) `restVal_of_num` with `restValNum_proved`, `val_gen`. Hypotheses: (b), (c) need no size hypothesis; (a), (d),
  (e) are stated under (HI) with C_Ybar >= 1, C_E1, C_E2 >= 0, alpha in W^s, alpha_+ in W, b in K(alpha), which are
  the hypotheses of `gB_deg_le` and `restLL_of` (signatures re-read at the end of the pass).
- `res:P7.S7.R21.L22`: (a) `restYbc_of_funY` (stated for exponent rows J in {0..N'}^{q'}), (b) `restBCdim_of`,
  (c) `restDimBC_proved` and the compatibility of iota_p with the Fock form.
- `res:P7.S7.R21.L23`: (a) `SFB.goodSub_of_dual`; (b) `OrthLat` / `orthLat_of'` with `orthCount_of`. (b) is stated
  for a general Q_p-vector space and a finitely generated Z_p-submodule (the Lean statement is for the lattices
  L_l); a correctly proved more general form.
- `res:P7.S7.R21.L24`: (a) `GWA.winLvl` at the size parameter a^sharp (the Lean statement has a free parameter A
  bounding the sizes; the text takes A = a^sharp, which is how it is used); (b) `GWA.restWinE_proved` /
  `restWin_of_lvl` with `restWinNum_proved`, under (HI) and C_Ybar >= 2, C_b >= 1, C_D >= 0, C_E >= 0, C_M >= 1.

The elementary facts (V1), (V2) on v_p of factorials (paragraph before L19) are proved in the text from Legendre's
formula (three lines); the corresponding Lean estimates are `val_lvC_le`, `val_letters_le` (STATEMENT-READ) and
`loss_num` (PROOF-READ).

### Other changes to the text

- Introduction of the file: the sentence pointing to the Ledger replaced by a description of where the four bounds
  are proved.
- "Status." line under L17 removed; Ledger remark replaced by the proof and the remark described above.
- `rem:P7S7R21-used-clauses` and `rem:P7S7R21-constants`: sentences that leaned on the Ledger rewritten (which
  admissibility clauses the proof uses; thresholds; results of other sections used: `res:P7.S7.R38`,
  `res:P7.S7.R38.L7`, `res:P7.S7.R38.R1`, `res:P7.S7.R39`).
- No existing label, origin mark or `\Lean` line removed; order of the existing results unchanged.
- Editors' item (review finding 13, W6, letters with a global meaning reused locally): one sentence added to the
  conventions paragraph at the head of the file stating that these letters carry the local meanings of L1 to L5
  up to the end of the proof of `res:P7.S7.R21`; no renaming (reasons in the closure report).
- W6 in the new text: basis indices are a', a'' (not a, b, which are the size parameter and the block); the
  eigenvalues in the proof of L20 are n_w, n_e; the second bidegree in L20 is (o_2, n_2); the index set in the proof
  of L23 (b) is described in words ("shallow" indices) instead of by a letter.

### Build

`python paper/tex/build_section.py .../P7_S7_d.tex --name P7_S7_d_close`: OK, 37 pages (23 before), 0 undefined
control sequences, 0 multiply defined labels; 21 undefined references, all to labels of other files present in the
label index (`res:P3.S4.R02`, `res:P7.S7.R01`, `res:P7.S7.R38`, `res:P7.S7.R38.D1`, `res:P7.S7.R38.L7`,
`res:P7.S7.R38.R1`, `res:P7.S7.R39`); overfull boxes > 10pt only in `\Lean` lines (max 162pt) and five older text
boxes <= 17pt. All 380 names on `\Lean` lines and the 9 `\LeanRef` names were checked to exist in the declaration
index. About 14 pages were added (guide: 10); the excess is the length of the argument (about 1,000 Lean lines
outside MV7) plus the long `\Lean` lines.

## DELEGATED TO THE FORMALIZATION (closure pass)

New pointers "(formalized as \LeanRef{...})"; each statement was read and says what the sentence says.

1. `Formalism.MainNotions.G.SymmetricFormBlocks.gB_deg_le` (proof of L21 (a)); PROOF-READ; the size bounds
   deg(lambda), b^+, z_tau <= 2 a^sharp follow from the kept conditions and the window by adding inequalities.
2. `Formalism.MainNotions.G.SymmetricFormBlocks.restValNum_proved` (proof of L21 (e)); PROOF-READ; a numeric
   inequality between logarithmic quantities and lambda_pass, proved by estimates of logarithms under (HI).
3. `Formalism.MainNotions.G.SymmetricFormBlocks.li_map` (proof of L22 (c)); STATEMENT-READ (and the first 14 lines
   of the 25-line body); the coefficientwise map of polynomial rings induced by the field embedding iota_p sends
   Q_p-linearly independent families to K-linearly independent families; linear algebra (extension of scalars).
4. `Formalism.MainNotions.G.GramWindowAlt.int_lvl` (proof of L24 (a)); PROOF-READ (with `bnd_phisB`); the bound
   |p^{x^sharp} m_i(u,v)| <= 1 for the denominators of the forms m_i; bookkeeping of valuations with the estimates
   already made in the proof of L21 (d), (e).
5. `Formalism.MainNotions.G.GramWindowAlt.oplus_le_a` (proof of L24 (b)); PROOF-READ for the first half of the
   77-line body, the rest is of the same kind (the four terms of O_+(b) bounded separately by the kept conditions);
   STATEMENT-READ as a whole.
6. `Formalism.MainNotions.G.GramWindowAlt.restWinNum_proved` (proof of L24 (b)); PROOF-READ; the numeric
   inequalities which turn the bound of L24 (a) into 5/Y, from (HI).
7. `Formalism.MainNotions.G.SymmetricFormBlocks.restTMSize_proved` (proof of L17, (LB3)); PROOF-READ (with
   `restTMSize_of`, `restSI_proved`; `S_bound` STATEMENT-READ); the inequalities S_tau <= n^0_tau and the size
   bounds needed for hypotheses (d), (e) of MV7 at the instance attached to a fibre; comparison of the parameters
   under (HI). The two inequalities from which they follow are stated in the text.
8. `Formalism.MainNotions.G.SymmetricFormBlocks.restTMHyp_of` (same sentence of the proof of L17, (LB3));
   PROOF-READ; assembles the hypotheses of MV7 for that instance from the definitions (letter string, ties, window)
   and from `restTMSize_proved`; unfolding of definitions.
9. `Formalism.MainNotions.G.SymmetricFormBlocks.restTMEps_proved` (proof of L17, (LB3)); PROOF-READ (with
   `restTMEps_of`, `epsFacts`); the error terms theta_tau of MV7 are at most (30 + C_M)/Y; real-number estimates
   under (HI).


## AUDIT REPAIR

### `res:P7.S7.R21.L23` (`Formalism.MainNotions.G.SymmetricFormBlocks.goodSub_of_dual`)

- **Statement check**: Confirmed the auditor's corrected statement (`audit_FC7_01.md` item 5) against the Lean sources; no statement modification and no update to any auxiliary lemma in `P7_S7_d.tex` was needed.
- **Lean declarations read** (all PROOF-READ):
  - Part (a): `Formalism.MainNotions.G.SymmetricFormBlocks.goodSub_of_dual`, `Formalism.MainNotions.G.SymmetricFormBlocks.vK_le_zero_of_not_int`, `Formalism.MainNotions.G.SymmetricFormBlocks.vK_int_form`, `Formalism.MainNotions.G.SymmetricFormBlocks.nv_irr'`, `Formalism.MainNotions.G.SymmetricFormBlocks.vLE_ne_zero'`, `Formalism.MainNotions.G.SymmetricFormBlocks.be_sum_left` (`StructureSheafH1BaseChange.lean:14-188`), `Formalism.MainNotions.G.UniformizedDVR`, `Formalism.MainNotions.G.KK`, `Formalism.MainNotions.G.ramE`, `Formalism.MainNotions.G.ordW`, `Formalism.MainNotions.G.vK` (`ObjPol.lean:9-39`), `Formalism.MainNotions.G.vLE`, `Formalism.MainNotions.G.SatIn`, `Formalism.MainNotions.G.PrimIn`, `Formalism.MainNotions.G.GoodSub` (`ObjSeg.lean:214-253`), `Formalism.MainNotions.G.GLWeightTheory.valuation_nonneg_iff_integral`, `Formalism.MainNotions.G.GLWeightTheory.ramification_index_ne_zero`, `Formalism.MainNotions.G.GLWeightTheory.valuation_eq_of_fraction`, `Formalism.MainNotions.G.GLWeightTheory.valuation_mul_alt`, `Formalism.MainNotions.G.GLWeightTheory.ord_eq_order_sub_of_fraction`, `Formalism.MainNotions.G.GLWeightTheory.dvrOrderNat` (`ValuationNonnegIffIntegral.lean:13-267`).
  - Part (b): `Formalism.MainNotions.G.SymmetricFormBlocks.OrthLat` (`BePhiAddLeft.lean:9-18`), `Formalism.MainNotions.G.SymmetricFormBlocks.orthLat_of'`, `Formalism.MainNotions.G.SymmetricFormBlocks.orthCount_of` (`OrthCountOf.lean:44-76`), `Formalism.MainNotions.G.SymmetricFormBlocks.orthBasisLat_of`, `Formalism.MainNotions.G.SymmetricFormBlocks.freeLat_proved` (`OrthBasisLatOf.lean:28-70`), `Bl.FreeLattices.goal1` (`FreeLat.lean:30-43`), `Formalism.MainNotions.G.SymmetricFormBlocks.OrthMin`, `Formalism.MainNotions.G.SymmetricFormBlocks.SplitRank`, `Formalism.MainNotions.G.SymmetricFormBlocks.orthSplit_of`, `Formalism.MainNotions.G.SymmetricFormBlocks.splitRank_proved`, `Formalism.MainNotions.G.SymmetricFormBlocks.orthSplit_of_min` (`OrthSplitOfMin.lean:9-121`), `PI.exists_minimalNormVector` (`LatMin.lean:7-13`), `PI.LatMinWork.main` (`NormTwoEqOne.lean:50-111`), `Formalism.MainNotions.G.SymmetricFormBlocks.goodLeSmall_of` (`GoodLeSmallMat.lean:29-57`), `diagonal_rank_bound` (`DiagRank.lean:5-6`), `PI.UnitaryGroupMassFormula.DiagRank.diagRank`, `PI.UnitaryGroupMassFormula.DiagRank.det_one_sub_p_ne`, `PI.UnitaryGroupMassFormula.DiagRank.exists_int_mul` (`DetOneSubPNe.lean:9-111`).
- **What was added**:
  - Completed the proof of `res:P7.S7.R21.L23`~(a) for a general complete DVR $\cO$ with uniformiser $w$, field of fractions $K$, $0 \ne p \in w\cO$, and valuation $v$ normalised by $v(p) = 1$, following `goodSub_of_dual`, `vK_le_zero_of_not_int`, and `valuation_nonneg_iff_integral`: letting $\operatorname{ord}_w \colon K \to \Z \cup \{\infty\}$ be the discrete valuation of $\cO$ with $\operatorname{ord}_w(w) = 1$, $0 \ne p \in w\cO$ gives $\operatorname{ord}_w(p) \ge 1$ and $v = \operatorname{ord}_w / \operatorname{ord}_w(p)$, so $v(w) = 1/\operatorname{ord}_w(p) > 0$ and $\cO = \{t' \in K : v(t') \ge 0\}$; if $v(t_i) > 0$ for all $i$, then $\operatorname{ord}_w(t_i) \ge 1$ and $v(t_i) \ge v(w)$ for all $i$, so $t_i = w s_i$ with $s_i := t_i w^{-1} \in \cO$, contradicting primitivity of $u$. Also made explicit that $K \cdot \mathbf L_2 = \sum_i K x_i$ yields $\rk_{\cO}\mathbf L_2 = n$ directly over $\cO$. The printed proof of `(b)` already covers all primes $p \ne 2$ without change.
  - Removed the auditor's `Ledger` remark after the proof of `res:P7.S7.R21.L23`.
- **What remains**: Nothing (`ledger_kept`: empty).

### DELEGATED TO THE FORMALIZATION (audit repair)

None added (no new `\LeanRef` pointers; the repaired argument in `res:P7.S7.R21.L23`~(a) is written out in full).

### Build (audit repair)

`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P7_S7_d.tex" --name P7_S7_d_g`: OK, 37 pages, 0 undefined control sequences, 0 multiply defined labels, 22 undefined references (expected external section labels).
