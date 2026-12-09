# Evidence for P6_S7_a (section 7, first part: units R01, R02, R03, R05, R06)

Output: `E:/Riemann Hypothesis/paper/tex/sections/P6_S7_a.tex` (body only).
Build: `build_section.py ... --name P6_S7_a` gives OK, 22 pages, 0 undefined control sequences,
0 multiply defined labels, 0 overfull boxes above 10pt (max 9pt); 45 undefined references,
all to results of other sections (every `\cref` target was checked against the blueprint ids:
none unknown).

Labels written: `res:P6.S7.R01`, `res:P6.S7.R01.rem`, `res:P6.S7.R02`, `res:P6.S7.R02.ledger`,
`res:P6.S7.R03`, `res:P6.S7.R03.rem`, `res:P6.S7.R03.ledger`, `res:P6.S7.R05.L1`,
`res:P6.S7.R05.L2`, `res:P6.S7.R05.L2.rem`, `res:P6.S7.R05`, `res:P6.S7.R05.ledger`,
`res:P6.S7.R06`, `res:P6.S7.R06.ledger`.

Evidence labels: PROOF-READ = statement and Lean proof read and followed in the text;
STATEMENT-READ = only the Lean statement read, used in the form stated (listed in a Ledger
remark); INFERRED = my reading, not checked against Lean.

## Unit P6.S7.R01 (Non-vanishing of the grid L-values), Origin R, Ready C

* STATEMENT PASS done: the hypotheses (H1) to (H4) and the conclusions (a), (b) were compared
  clause by clause with `GlobalTheory.SqTop.LNe` and `GlobalTheory.LValNe.heckeL_ne_zero_int`.
* PROOF-READ: `GlobalTheory.SqTop.lNe_of_functionalEquation`, `GlobalTheory.SqTop.lNe_square`,
  `GlobalTheory.SqTop.squareBottomHalfRankDiff_le_halfRank` (the inequality e_ij <= hr_ij of (N1)).
* STATEMENT-READ: `GlobalTheory.LValNe.exists_heckeL`, `GlobalTheory.SqTop.FieldDat`,
  `GlobalTheory.Published.HeckeFunctionalEquationAbs`,
  `GlobalTheory.HeckeStrip.completedLBoundedInStrips` (strip bounds; the reduction to the
  functional equation of Appendix A.4.6 is the content of the unit).
* The proof (four steps) is complete relative to A.4.6; remark `res:P6.S7.R01.rem` records that
  only "E is CM" and "Phi is a CM type" of the field data are used and that (H2), (H3) are
  hypotheses of the formal statement (Appendix B.2 reduction). No Ledger needed.
* The bound kappa_rho >= g_C + 1 > hr_ij (Step 3 (v)) is derived in the text from the
  Harish-Chandra inequalities of `res:P3.S4.R01` and the gap g_C >= 2N^3 + 2(r+6) + 3.
  P3.S4.R01 is cited but is not in the blueprint deps of R01 (only A.4.6 is).

## Unit P6.S7.R02 (Petersson norms of definite lifts), Origin F, Ready B

* Lean statement: `GlobalTheory.NormRatio.theta_lift_petersson_norm_eq_rallis_integral`
  (STATEMENT-READ, top-level proof PROOF-READ), with definitions `mass`, `vacNorm`, `locNorm`,
  `GoodMod`, `FunObj.SqNum.IsStdDatum`, `NormExact.IsMaxLevel`, `NormExact.IsExact`,
  `NormDict.IsDict`, `fockIp`, `NormSum.minorPol`, `FunPr.ThetaLocalInputs` (definitions read).
* PROOF-READ: the assembly (Steps 1 to 7) and `GlobalTheory.NormRatio.finite_data` at top level,
  `GlobalTheory.NormRatio.ip_fock`, `GlobalTheory.NormRatio.volQ_eq_mass`.
* STATEMENT-READ (Ledger `res:P6.S7.R02.ledger`): doubling datum
  `GlobalTheory.T.exists_thetaDoublingPairData_identity_cartan`; the four sub-lemmas of
  `finite_data` (about 96 declarations); `thetaCosetIndicatorReading_normSq_eq_absNorm_inv_mul_vacuum`,
  `thetaLineReading_adelicNorm_eq_torusMeanSquare`,
  `card_transversal_congruence_mul_norm_eq_localNorm`, `NormExact.IsExact.reads_om`;
  `FockIsometry.ipO_pureTensorO`, `FockCoefSplit.pair_eq_inf`;
  `weilRep_real_fixes_fock_maximal_minors`,
  `doublingIntegrand_integrable_of_coefficient_const_compact`;
  `integral_definiteUnitaryQuotient_eq_classSum`.
* Disagreements / issues for the orchestrator:
  - The blueprint lean root `GlobalTheory.RawLift.GoodMod` is a mis-resolution; the modulus
    predicate used is `GlobalTheory.NormRatio.GoodMod` (that name is on the Lean line).
  - Order: through `NormExact.IsExact.reads_om` (missed by the textual index), the proof of R02
    uses `GlobalTheory.T.weil_datum_finite_part_moves_vacuum_as_theta_model`, which the blueprint
    lists as a root of the later unit R05. The equivariance of readings is therefore used in
    R02 in the form stated, and cited as such in both Ledgers; it should be placed before R02
    (or in P6.S6) by whoever owns the ordering.
  - The local computation of #R in Step 2 from the split structure is written for this
    exposition (the Lean input is the index statement itself); flagged in the Ledger.

## Unit P6.S7.R03 (Norms of bottom theta pairs), Origin F, Ready C

* STATEMENT PASS done against `GlobalTheory.NormRatio.petersson_norm_bottom_theta_lift_eq`,
  `GlobalTheory.SqTop.NormBig` / `GlobalTheory.NormBigProof.normBig_alt`,
  `GlobalTheory.NormRatio.big_theta_petersson_norm_ratio_eq`,
  `GlobalTheory.T.big_theta_lift_ne_zero_of_petersson_norm`,
  `GlobalTheory.NormBigNe.big_theta_petersson_norm_ne_zero`,
  `GlobalTheory.T.localIndex_localNorm_normalizingFactor_eq_partial` /
  `GlobalTheory.NormRatio.locIdx_mul_locNorm_mul_dSfun`, `FunObj.SqNum.IsBottom`.
  Statement (a) (norm formula), (b) (ratio of norms), (c) (non-vanishing).
* PROOF-READ: the assembly Steps 1 to 7, including Step 5 (index times local norm times the
  normalising factor equals the partial d^S; the local Euler factor computation, the
  uniqueness of the prime of m above each v of S from m + conj(m) = O_E, and the cancellation
  of powers of Nw are written out) and Step 6 (the range of L-values 1 - e_ij .. h_ij).
* STATEMENT-READ (Ledger `res:P6.S7.R03.ledger`): `SqTop.modT_sup_conj`,
  `BotPairSmallTw.modT_isCoprime_two_q` (inside `NormRatio.goodMod_modT`);
  `NormExact.exact_dictionary` (about 68) and `NormExact.isCongLevel_of_isBlockLevel`;
  `heckeCharEq_of_finitePart_power_inverse`,
  `squareNu_unramified_off_pair_partial_L_primitive`; `StdLoc.relIndex_blockLevel`;
  `BottomReal.bottom_real_eq`; `NormRatio.std_mass_ne_zero`, `NormRatio.fockSum_ne_zero`,
  `VacuumNorm.vacNorm_ne_zero`, `LFun.dSfun_ne_zero_of_re_pos`.
* Disagreement: `NormSmall` appears in the blueprint sketch and in `lean_roots`, but in the
  formalization it is defined and never proved or used. It is not asserted in the text;
  remark `res:P6.S7.R03.rem` says so.
* The quadratic character of E/F is written eta_{E/F} (in (N2) and Step 5) to keep it distinct
  from the level character eta of `res:P4.S3.R11d`.

## Unit P6.S7.R05 (Bottom formula), Origin F, Ready B, Split REQUIRED

Split into `res:P6.S7.R05.L1` (theta integral over a definite space is a class sum),
`res:P6.S7.R05.L2` (kernel of a bottom triangle at finite points, with remark
`res:P6.S7.R05.L2.rem`), then `res:P6.S7.R05` with (a) large rank, (b) small rank,
(c) matching of minors.

* PROOF-READ: `GlobalTheory.T.theta_bottom_formula_large` /
  `GlobalTheory.BotFormula.rallis_bottom_formula_large_rank`,
  `GlobalTheory.T.theta_bottom_formula_small` /
  `GlobalTheory.BotFormula.rallis_bottom_formula_small_rank`,
  `GlobalTheory.T.rallis_bottom_minor_matching` / `GlobalTheory.BotMatch.theta_bottom_minor_match`
  (assembly), `GlobalTheory.T.bottom_thetaIntegral_classSum_formula` /
  `GlobalTheory.BotFormula.bottom_thetaIntegral_eq_classSum`,
  `GlobalTheory.T.bottom_classSum_smallStage_eq`, `GlobalTheory.T.bottomTheta_kernel_finiteDimensional`
  / `GlobalTheory.KerFin.bottomTheta_kernel_finite`, and the signed permutation
  `GlobalTheory.BotMatch.exists_signed_perm` (Step 3 of (c)).
* STATEMENT-READ (Ledger `res:P6.S7.R05.ledger`): kernel invariances
  `bottom_large_level_kernel`, `bottom_kernel_real_invariant`,
  `definiteBottomTriple_thetaKernel_left_rational_invariant`,
  `integral_fundamentalDomain_eq_vol_mul_classSum`; `theta_parameters_match` (contains
  `StdExpand.conj_stdFst_eq_sum`, the tracing queue item), `BotWeights.weights_const`,
  `bottomTriple_thetaKernel_minors_eq_const_conjJet`,
  `weil_datum_finite_part_moves_vacuum_as_theta_model` (about 166),
  `smallStage_bottomKernel_eq_term` (about 177); in (c) `twisted_local_factors_match`,
  `twisted_square_theta_integrals_eq`, `definiteBottom_dictionary_frames_exponents_kernel`,
  `theta_bottom_finite_place_matching`, `triple_weil_transfer_matching`,
  `theta_integral_vanishes_on_finite_relations`,
  `theta_lift_vanishes_of_irreducible_defect`, `bottom_degree_match_real_quotient`.
* The constant xi_0 = -1/(N c_K sqrt(-d)) in L2 is read from the statements of
  `theta_parameters_match` and the conjJet lemma (STATEMENT-READ).
* Results cited not in the blueprint deps: `res:P4.S1.R04` (rationality of theta kernels, in
  L1), `res:P6.S7.R02` (class-sum integration, earlier in this section).

## Unit P6.S7.R06 (Stage calculus in the Witt tower), Origin F, Ready C

* STATEMENT PASS done: (a) `GlobalTheory.T.exists_factor_of_isStageC` /
  `GlobalTheory.StageFactor.theta_tower_stage_norm_factorization`; (b)
  `GlobalTheory.T.witt_tower_norm_step_of_small_rank` / `GlobalTheory.SqStep.theta_tower_norm_step_small_rank`;
  (c) `GlobalTheory.T.witt_tower_norm_step_of_large_rank` /
  `GlobalTheory.SqStepBig.theta_tower_norm_step_large_rank`; (d) `GlobalTheory.SqTower.descent`;
  (e) `GlobalTheory.T.witt_tower_top_stage_theta_norm_formula` /
  `GlobalTheory.SqTower.theta_tower_top_stage_norm_eq`; (f)
  `GlobalTheory.T.witt_tower_constant_ratio_eq_bottom`; definitions `SqTower.IsStageC`,
  `Square.StepRatio`, `Square.IsAwayUnit`, `ConstRatio.Factor`.
* PROOF-READ: (d) in full; (F1) `ConstRatio.Factor.eq_mul`, (F2) `ConstRatio.Factor.isConst`;
  the top-level assembly of (a), (b), (c), (e), (f); the away-unit closure arguments (inverse,
  product) are written out in (c) and (f).
* STATEMENT-READ (Ledger `res:P6.S7.R06.ledger`): (a) `theta_integral_stage_convergent`,
  `theta_stage_kernel_characterization`, `theta_stage_liftable`,
  `theta_small_rank_stage_holds`, `StageFactor.factor_of_parts` (about 240 together), with the
  transport of Theorem K `SquareAgree.twisted_theta_integrals_agree`,
  `SquareLM.twisted_square_local_matching` (through `SquareSt.ThetaIntegralsAgree`,
  `SquareSt.LocalMatching`, not opened); (b) `seesaw_first_reduction_level` (about 75);
  (c) `SqStepBig.theta_tower_step_norm_identity` (about 84); (b), (c)
  `thetaStepFactor_ratio_unit_gaussSumQuotient` (about 57),
  `partialHeckeLFunction_square_eq_primitive`; (e) `exists_grid_of_square_tower`,
  `theta_square_norm_comparison`; (f) the four transport statements (about 234).
* Disagreements: the blueprint sketch of (a) is imprecise (it presents the factor as coming
  directly from Theorem K; in Lean it is assembled from four stage statements, each in grid
  form, which rest on Theorem K transported to the square). The census resolutions of
  `kap_add`, `Factor`, `descent`, `locNorm` were re-resolved to the names on the Lean lines.
  The rank bound in (b) is 2e = t+r+6-2(p'_j-p)+2(q'_j-q-1) >= t+r+7-m > 0 (corrected from
  the sketch).

## Results used that are not in the blueprint deps, and order issues

* R01: `res:P3.S4.R01` (Harish-Chandra inequalities).
* R05: `res:P4.S1.R04`, `res:P6.S7.R02`.
* Notation subsection: `res:P2.S4.R01b`, `res:P3.S4.R01`, `res:P3.S4.R02`, `res:P6.S6.R10a`
  (grid choices, Weil data, coset vectors), and context pointers to later units
  `res:P6.S7.R07`, `res:P6.S7.R22`, `res:P13.S5.R06`, `res:P14.S4.R07` (not used logically).
* Standing hypothesis (Inp): its proof is `res:P6.S9.R01` (later; `GlobalTheory.NormSum.inp_all`).
  R02, R03 state (Inp) as a hypothesis, so no circularity in this file.
* (BS) (smallness of the bottom data) is discharged in the formalization by
  `GlobalTheory.SqTop.BotSmallProof.botSmall_holds`, which belongs to no unit; flagged.
* R02 uses the equivariance of readings (root of R05): see R02 above.

## Notation proposals

Grid, level, pair and triangle objects are defined in no earlier unit (only in P13.S5,
P14.S2/S4). The file therefore opens with an unnumbered subsection "Notation and standing
hypotheses" (N1) to (N9) listing exactly the properties used: (N1) grid numerology
(rk_ij, N, p'_j, q'_j, e_ij, h_ij, hr_ij, gap g_C, cen); (N2) Hecke characters, entire and
completed L-functions, gamma_n, d^S, eta_{E/F}; (N3) level characters, grid datum, grid
characters nu, alpha, beta, loc, tw, Q^tw, m_t, S(t); (N4) grid form and (Rec); (N5) definite
theta pairs, class-sum coordinates, norm, Fock form, mass; (N6) to (N9) good modulus, standard
datum, block level, bottom pairs, dictionaries, triangles, theta integrals, factors, constants,
stages, step ratios, away-units, square constants; standing hypotheses (TLI), (Inp), (TK), (BS).
Proposal: whoever writes P6.S6 / P13.S5 should own these definitions, and this subsection can
then be replaced by references.

## Ledger entries (summary)

* `res:P6.S7.R02.ledger`: doubling datum, finite-vector sub-lemmas (about 96), Fock isometry,
  real-place integrability, class-sum integration; entry point
  `GlobalTheory.NormRatio.theta_lift_petersson_norm_eq_rallis_integral`.
* `res:P6.S7.R03.ledger`: modulus coprimality, exact dictionary (about 68), character identity
  and partial = primitive L, index formula, real data, non-vanishing of the factors; entry
  point `GlobalTheory.NormRatio.petersson_norm_bottom_theta_lift_eq`.
* `res:P6.S7.R05.ledger`: kernel invariances, parameter matching, weights, conjJet,
  equivariance of readings (about 166), small-stage kernel (about 177), the eight matching
  statements of (c); entry point `GlobalTheory.BotMatch.theta_bottom_minor_match`.
* `res:P6.S7.R06.ledger`: stage factor parts (about 240), seesaw reduction (about 75), large
  step identity (about 84), step-factor ratio (about 57), top-stage comparison, bottom
  transport (about 234); entry point `GlobalTheory.SqTower.descent`.

## Page count

Harness: OK, pages = 22 (planned about 23.9, ceiling about 38).

## REVIEW RESPONSES

Referee pass (review file `E:/Riemann Hypothesis/paper/tex/reviews/P6_S7_a.review.md`). Each line: finding, then how it was fixed. All changed statements were re-checked against the Lean declarations named in the review.

* M1 (major, (N5)): "unkilled two-torsion point" now defined as in Lean `GL3Theta.IsTwoTorsionPointUnkilled` = admissible two-torsion point of `res:P6.S2.R03.rem` ($2t_0\in\Lambda$, $w_0t_0\notin\Lambda$, $(1-w_0)t_0\notin\Lambda$); the presentation condition of $F_{\mathcal P}$ now states Lean `NormSum.Pres` exactly (points $Q\,\mathrm{pt}(z_l)\in\mathrm{La}_0$, $Q^{\mathsf a\mathsf d}r_l$ integral, $(\sum_l|\varsigma(r_l)|)^2\le Q^{\mathsf a\mathsf d}$).
* M2 (major, R06 statement): header rewritten so that the thresholds of the grid form are uniform in $\mathbf W$, $\mathsf S$, $i$, $j$, $(\Lambda_{\mathfrak t})$ (Lean `GBig fun G => ∀ W S ... i j ... Lf`); (d) stated at a single point with its own data; $e\in\N$ stated; (f) with thresholds $0$ (Lean `theta_tower_bottom_constant_ratio` uses $c_F^0=C_0=x_0=0$).
* M3 (major, (N9) (BS)): (BS) now states Lean `SqTop.BotSmall` exactly: grid level $Q_G=\prod_{v\in S_0}Nv^{c_v}$ good (`GoodLevel`, `SplitIn`), $\mathrm{tw}(\mathfrak t_0)=\emptyset$, all bottom pairs (any square, twist, modulus) small of size $(N,w_{\max})$ (`Pair.Small`, `maxWt`, `wtA`, `wtA'`), with "good", "small" and $w_{\max}$ defined there.
* M4 (major, R06(a) proof): the four inputs (S1) to (S4) are now stated as in Lean (`theta_integral_stage_convergent`, `theta_stage_kernel_characterization`, `theta_stage_liftable`, `theta_small_rank_stage_holds`), and the construction of the factor (Lean `StageFactor.factor_of_parts`, quotient by the common kernel) is written out; `factor_of_parts` moved from "not reproduced" to "proof-read" in the Ledger.
* M6 (minor, representatives): (N5) now fixes one representative per class of each $\mathrm{Cl}_{\mathsf n}(J)$ (Lean `Quotient.out`); sums over classes are over these representatives.
* m1 (minor, R01 remark): corrected: (H2) is also proved in the formalization (`HeckeStrip.completedLBoundedInStrips`), only (H3) is a published input; (H1) proved for types $2m'$ (the case used), (H4) for all unitary characters.
* m2 (minor, R03 closing sentence): now lists (H2), (H3) of A.4.6 and the CM hypothesis of R01 among the hypotheses of the grid-form claim.
* m3 (minor, R03 Step 7 and Ledger): $N_{\rm vac}\ne0$ now cited to the Ledger (`vacNorm_ne_zero` via `thetaZeroNormSq_ne_zero_cmLattice`, which needs admissibility); the other non-vanishing facts are proved in Step 7 and the Ledger says so.
* m4 (minor, letter $C$): gap constant renamed $c_{\rm g}$ in (N1), (N3), (N4), R01 statement and proof.
* m5 (minor, (N8)): square constant and non-zero square now defined as Lean `FunObj.IsSquareConst`, `SquareNonzero` (combination $z$, its degree, points $g,g_1$, integrability, $K_{\rm big}$ on $\U(V_{i+1,j+1})$, $K_{\rm small}$ on $\U(V_{ij})$).
* m6 (minor, (N7)): Bochner convention for $I_{\mathfrak t}$ stated.
* m7 (minor, R05 Ledger): added `BotClassSumSmall.classSum_smallStage` (with `bottom_layer_finite_level`, `minor_kernel_real_invariant`, `standardLattice_doubleCosetClasses_stabilisers`) for the second identity of L1, and `T.squareBottomPairs_weights_eq` for Step 4 of (c) (now cited in the text).
* m8 (minor, R06 (b), (c)): step factors now referred to `res:P4.S7.R19` instead of the undefined "stepFac"; the bound $e\ge2$ in (c) computed ($2e\ge t+r+9-m\ge t+9$).
* m9 (minor, R06(e) proof): the top triangle is obtained from $\mathbf W,i,j$ (not from $\mathfrak r$); only $\varkappa_T$ depends on $\mathfrak r$.
* m10 (minor, (N5) indices): row index of $\Delta_\Sigma$ renamed $\alpha$, column range $1\le c\le\mathsf a$; offset of a standard datum renamed $\mathsf o$; generic rank in (N5) renamed $\mathsf n$ (the letter $N$ is the grid number of (N1)).
* m11 (minor, C.1 letter reuse of $t_0$, $q$, $x$, $u$, $k'$, $n$, $m'$, $r$): NOT repaired; the notation $t_0$ and the stage indices $(p,q)$ are shared with `P6_S9_a.tex` and `P6_S7_b.tex`, which refer to (N5) and (N7); a cross-file rename is for the editors.
* m12 (minor, (TLI), (Inp)): (TLI) now described as the conjunction of the 53 published statements of Lean `FunPr.ThetaLocalInputs`; (Inp) as the properties listed in `res:P6.S9.R01.ledger` (Lean `NormSum.Inp`), proved in `res:P6.S9.R01`.
* m13 (minor, R05.L2): the dependence of $u_{\mathfrak s},u'_{\mathfrak s}$ on the level and the bottom pair is stated.
* m14 (minor, R06(f) thresholds): fixed with M2.
* m15 (minor, found during repair: one letter, two meanings): the maps $p,p'$ of a factor and $q,q'$ of R05(c) collided with the stage indices $(p,q)$ and the integers $p'_j,q'_j$; renamed $\varpi,\varpi'$ in (N7), (F1), (F2), R06(a) and R05(c).

Build after repair: `build_section.py ... --name P6_S7_a` gives OK, 23 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes above 10pt (max 9pt); 51 undefined references, all to results of other sections (new targets `res:P6.S2.R03.rem`, `res:P6.S9.R01.ledger` exist in `P6_S2.tex`, `P6_S9_a.tex`).


## CLOSURE

Closing editor, job P6_S7_a (2026-11-30). Ledger remarks before: 4. After: 2 (`res:P6.S7.R05.ledger`, `res:P6.S7.R06.ledger`, rewritten to list only what remains). The labels `res:P6.S7.R02.ledger` and `res:P6.S7.R03.ledger` are kept on ordinary remarks ("Formal sources ..."). Build `P6_S7_a_close`: OK, 30 pages (was 23), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes above 10pt; 61 undefined references, all to labels present in `label_index.tsv` (other files). Added results: `res:P6.S7.R02.L1`, `res:P6.S7.R02.L2`, `res:P6.S7.R03.L1`. No printed statement of an existing numbered result was changed.

Evidence key as above: PROOF-READ = proof body read and followed; STATEMENT-READ = statement read; INFERRED = my reading.

### res:P6.S7.R02.ledger (13 items)
1. Step 1 doubling datum, `T.exists_thetaDoublingPairData_identity_cartan` = `NormRatio.exists_ipPair_one` (PROOF-READ): kind (3); one sentence + pointer in Step 1.
2. Step 2(a) self-dual lattice and sphericity of vacuum readings, `T.exists_selfDualLattice_vacuumReading` = `NormRatio.vacLat_of_reads` (PROOF-READ: scaled standard lattice; uniqueness of the vacuum line `ThetaLine.theta_line`): kind (3); stated as `res:P6.S7.R02.L2`(a) with pointer.
3. `T.thetaCosetIndicatorReading_spherical_off_modulus` (STATEMENT-READ): kind (3); sentence + pointer in Step 2.
4. `T.weilRep_keeps_spherical_of_lattice_stabilizer` = `SphMove.isSphOff_om` (STATEMENT-READ, dom 2): kind (3); sentence + pointer.
5. Orthogonality of translates, `T.cosetVector_orthogonal_translate_finite_point` -> `NormRatio.ip_om_cosetVec_eq_zero` -> `CosetOrth.ip_eq_zero` (PROOF-READ), `CosetOrth.ip_eq_zero_of_heis_eigen` (PROOF-READ), `CosetOrth.mem_of_char_eq` (PROOF-READ at top level; valuation bookkeeping STATEMENT-READ): kind (4); new `res:P6.S7.R02.L2`(b), Steps 1 to 4. The choice of test points u in Step 4 and the valuation count are described from the proof of `mem_of_char_eq` (wording partly INFERRED; the count is delegated by pointer).
6. `T.thetaCosetIndicatorReading_normSq_eq_absNorm_inv_mul_vacuum` = `NormRatio.CosetNorm.ip_cosetVec` (read in part): kind (3); sentence + pointer.
7. `T.thetaLineReading_adelicNorm_eq_torusMeanSquare` = `VacNormMean.ip_eq_normSq` (read in part): kind (3); sentence + pointer.
8. `T.card_transversal_congruence_mul_norm_eq_localNorm` (STATEMENT-READ, dom 2): kind (3); pointer (the count was already written).
9. Equivariance of readings `NormExact.IsExact.reads_om` (PROOF-READ) with `T.weil_datum_finite_part_moves_vacuum_as_theta_model` = `VacMoveFin.vacuum_move_reads` (PROOF-READ), `VacLine.moved_vacuum_reads` (PROOF-READ), `VacTriv.vacuum_const_trivial` (PROOF-READ), `InertSuppChar.char_eq_one`, `InertSuppChar.eq_one_at_inert` (PROOF-READ), `InertChar.char_eq_one_of_nonSplit` (read in part), `SplitVacMove.reads_om_split` (PROOF-READ at top level), `VacInertMove.inert_vacuum_reads`, `VacLine.eq_smul_of_lift`, `T.movedThetaFunctions_read_of_movedVacuum_reads` (STATEMENT-READ): kind (4); new `res:P6.S7.R02.L1`, structured proof Steps 0 to 5 (the lattice-model computation at the non-inert primes, about 53 declarations, and the inert integral case, about 17, are delegated with their method stated).
10. Step 3 `FockIsometry.ipO_pureTensorO`, `FockCoefSplit.pair_eq_inf` (STATEMENT-READ): kind (3); pointers.
11. Step 4 `T.weilRep_real_fixes_fock_maximal_minors` = `NormDict.om_real_fock_eq` (PROOF-READ): kind (3); sentence (det powers cancel) + pointer.
12. Step 4 `T.doublingIntegrand_integrable_of_coefficient_const_compact` (STATEMENT-READ, dom 3): kind (3); pointer.
13. Step 6 `T.integral_definiteUnitaryQuotient_eq_classSum` (STATEMENT-READ): kind (1); cited `res:P6.S5.R11.L2` (same formula for a measured level of volume one; the identification of the double cosets with Cl_N and of the groups Gamma_l with Gamma(x) is stated) + pointer.

### res:P6.S7.R03.ledger (8 items)
1. Step 1 `SqTop.modT_sup_conj`, `BotPairSmallTw.modT_isCoprime_two_q` (PROOF-READ): kind (3); sentences + pointers.
2. Step 2 exact dictionary `NormExact.exact_dictionary` (PROOF-READ) with `exists_isExact`, `exists_stdFrame`, `IsExact.isDictWt`, `IsExact.upConv`, `IsExact.norm_const`, `IsExact.norm_eq` (PROOF-READ), `norm_mul_eq`, `classFun_B` (read in part), `lift_eq` (STATEMENT-READ), `Core.Rk.IP.UpConv` (definition read): kind (4); new `res:P6.S7.R03.L1` with proofs of (a) to (e). It is the case c = O_K of the Lean statement (the only case defined in (N5)).
3. Step 2 `NormExact.isCongLevel_of_isBlockLevel` (PROOF-READ): kind (3).
4. Step 3 `T.heckeCharEq_of_finitePart_power_inverse` (STATEMENT-READ): kind (3).
5. Step 3 `T.squareNu_unramified_off_pair_partial_L_primitive` = `NuOffPair.main` (PROOF-READ in part: unramified off S(t), ramified above S(t)): kind (3); sentence + pointer.
6. Step 5 `StdLoc.relIndex_blockLevel` (STATEMENT-READ): kind (3).
7. (c) `BottomReal.bottom_real_eq` (PROOF-READ): kind (3).
8. Step 7, N_vac non-zero: `VacuumNorm.vacNorm_ne_zero`, `ConjJet.thetaZeroNormSq_ne_zero_cmLattice` (PROOF-READ), `OddThetaNorm.odd_theta_norm_sigma_star` (STATEMENT-READ): kind (4); argument written in Step 7 (sigma-function formula for a lattice of discriminant 1; t0 not in Lambda by admissibility).

### res:P6.S7.R05.ledger (13 items)
1. L1 large-level invariance `T.bottom_large_level_kernel` = `BotBigLevel.bottom_kernel_mul_large_level` (read at top level): kind (3).
2. L1 real invariance `T.bottom_kernel_real_invariant` (read in part): kind (3).
3. L1 left rational invariance `T.definiteBottomTriple_thetaKernel_left_rational_invariant` (STATEMENT-READ): kind (3) (citation of `res:P4.S1.R04` kept).
4. L1 class-sum integration `T.integral_fundamentalDomain_eq_vol_mul_classSum` (STATEMENT-READ): kind (1), `res:P6.S5.R11.L2` with the rescaling of the Haar measure written.
5. L1 second identity `BotClassSumSmall.classSum_smallStage`, `T.bottom_layer_finite_level`, `T.minor_kernel_real_invariant`, `T.standardLattice_doubleCosetClasses_stabilisers` (STATEMENT-READ; the writer had proof-read `classSum_smallStage`): kind (3).
6. L2 (i) matching of parameters `T.theta_parameters_match` (about 232, including `StdExpand.conj_stdFst_eq_sum`, about 54): kind (5).
7. L2 (ii) constancy of weights `BotWeights.weights_const` (read in part): kind (3).
8. L2 (iii) conjugate jet formula `T.bottomTriple_thetaKernel_minors_eq_const_conjJet`: kind (5).
9. Equivariance of readings `T.weil_datum_finite_part_moves_vacuum_as_theta_model`: kind (1), now `res:P6.S7.R02.L1` (remark `res:P6.S7.R05.L2.rem` rewritten; the Lean statement is in the generality of an arbitrary Weil datum with standard setup, and the printed proof uses only that).
10. Small-member kernel `T.smallStage_bottomKernel_eq_term` (about 177): kind (5).
11. (c) Step 1 inputs (transport of Theorem K and local matching: `SquareLM.twisted_square_local_matching`, `SquareAgree.twisted_theta_integrals_agree`, `BotDict.bottom_dictionary`, `T.theta_bottom_finite_place_matching` about 81, `TripleWeilTransfer.triple_exists_matching`, `T.theta_integral_vanishes_on_finite_relations`, `T.theta_lift_vanishes_of_irreducible_defect`; all STATEMENT-READ): kind (5).
12. (c) Step 4 degree matching `T.bottom_degree_match_real_quotient` (about 162): kind (5).
13. (c) Step 4, weights of P and P' equal, `T.squareBottomPairs_weights_eq` (STATEMENT-READ, dom 3): kind (3).

### res:P6.S7.R06.ledger (7 items)
1. (a) S1 to S4 with the transport of Theorem K (about 240): kind (5).
2. (b) `T.seesaw_first_reduction_level` (about 75): kind (5).
3. (c) `SqStepBig.theta_tower_step_norm_identity` (about 84): kind (5).
4. (b), (c) `T.thetaStepFactor_ratio_unit_gaussSumQuotient` (about 57): kind (5).
5. (b), (c) partial = primitive at integers >= 2, `T.partialHeckeLFunction_square_eq_primitive` = `SqStep.charL_chs_eq` (STATEMENT-READ): kind (3); sentence + pointer.
6. (e) `T.exists_grid_of_square_tower`, `T.theta_square_norm_comparison` (about 365 with item 1): kind (5).
7. (f) four transport statements (about 234): kind (5).

Other changes: the (N9) sentence on (Inp) now cites `res:P6.S7.R02.L1` and `res:P6.S7.R05.ledger`; every "(Ledger)" in the proofs is replaced by the resolution or by the numbered item of the remaining Ledger remark; `\LeanRef` arguments carry break points. No status sentences (not yet written, later, planned) were found. Editors' items: the order item of the evidence file ("the equivariance of readings is used in R02 but belongs to the root of R05; it should be placed before R02") is APPLIED: it is now `res:P6.S7.R02.L1`, before R02. The m11 letter-reuse item (cross-file rename of t_0, (p,q)) is DISMISSED here (cross-file; no clash inside a statement of this file was introduced). The blueprint items (mis-resolved root `RawLift.GoodMod`, deps lists, `NormSmall`, (BS) owner) are blueprint-only: not acted on.

## DELEGATED TO THE FORMALIZATION

Pointers added in this pass (declaration; evidence; why routine):
- `GlobalTheory.T.readsGaussian_smul_const_unique`; STATEMENT-READ; uniqueness of the vector read (injectivity of readings).
- `GlobalTheory.NormExact.heisO_finPt_reads`; STATEMENT-READ; compatibility of readings with Heisenberg translates.
- `GlobalTheory.T.exists_adelicTheta_reads_curveThetaFunction`; STATEMENT-READ; construction of the reading.
- `GlobalTheory.T.movedThetaFunctions_read_of_movedVacuum_reads`; STATEMENT-READ; linear extension from the vacuum along Heisenberg translates.
- `GlobalTheory.VacLine.eq_smul_of_lift`; STATEMENT-READ; uniqueness of the vacuum line of the moved lattice in the matrix model.
- `GlobalTheory.T.weilOperator_normalisingVector_ne_zero`; STATEMENT-READ; non-vanishing of a moved vacuum.
- `GlobalTheory.T.weilDatum_splitSupported_eq_intertwiner_mul_halfDetChar`, `GlobalTheory.SplitVacMove.reads_om_split`; STATEMENT-READ / PROOF-READ at top level; explicit lattice-model formula at the non-inert primes and comparison of characters.
- `GlobalTheory.VacInertMove.inert_vacuum_reads`; STATEMENT-READ; lattice stabilisers fix lattice vacua on both sides.
- `GlobalTheory.InertChar.char_eq_one_of_nonSplit`, `GlobalTheory.InertSuppChar.char_eq_one`; read in part / PROOF-READ; classical fact on characters of unramified unitary groups (proved in the Lean); assembly over primes.
- `GlobalTheory.T.exists_selfDualLattice_vacuumReading`; PROOF-READ; scaled standard lattice, vacuum-line uniqueness.
- `GlobalTheory.CosetOrth.ip_eq_zero_of_heis_eigen`; PROOF-READ; eigenvectors of a unitary operator.
- `GlobalTheory.T.integral_of_completedLattice_selfDual_rankOne`, `GlobalTheory.T.addChar_trace_unitBlock_trivial_of_moves`, `GlobalTheory.T.unitaryFinitePoint_congr_one_of_inv_conj_congr`, `GlobalTheory.CosetOrth.mem_of_char_eq`; STATEMENT-READ (the last PROOF-READ at top level); conductor of the standard character and valuation bookkeeping.
- `GlobalTheory.T.exists_thetaDoublingPairData_identity_cartan`; PROOF-READ; axioms reduce to identity matrices.
- `GlobalTheory.T.thetaCosetIndicatorReading_normSq_eq_absNorm_inv_mul_vacuum`; read in part; norm of a normalised average of orthogonal translates.
- `GlobalTheory.T.thetaLineReading_adelicNorm_eq_torusMeanSquare`; read in part; unfolding of the adelic integral to the torus.
- `GlobalTheory.T.card_transversal_congruence_mul_norm_eq_localNorm`; STATEMENT-READ; order of GL_a(O/m).
- `GlobalTheory.T.thetaCosetIndicatorReading_spherical_off_modulus`, `GlobalTheory.T.weilRep_keeps_spherical_of_lattice_stabilizer`; STATEMENT-READ; local sphericity checks.
- `GlobalTheory.FockIsometry.ipO_pureTensorO`, `GlobalTheory.FockCoefSplit.pair_eq_inf`; STATEMENT-READ; Fock isometry; factorisation of coefficients of pure tensors.
- `GlobalTheory.T.weilRep_real_fixes_fock_maximal_minors`; PROOF-READ (`NormDict.om_real_fock_eq`); determinant powers cancel.
- `GlobalTheory.T.doublingIntegrand_integrable_of_coefficient_const_compact`; STATEMENT-READ; bounded function supported on a set of finite measure.
- `GlobalTheory.T.integral_definiteUnitaryQuotient_eq_classSum`; STATEMENT-READ; instance of `res:P6.S5.R11.L2`.
- `GlobalTheory.NormRatio.theta_lift_petersson_norm_eq_rallis_integral`, `GlobalTheory.NormRatio.finite_data`; PROOF-READ; named as sources in the remark.
- `GlobalTheory.NormExact.exists_isExact`; PROOF-READ; assembly of standard data from existence lemmas.
- `GlobalTheory.NormExact.norm_period_sq`; STATEMENT-READ; |period|^2 = area/pi by the normalisation of the scale.
- `GlobalTheory.T.hasInfinityExponent_of_finitePartPower`; STATEMENT-READ; infinity exponent from the finite part.
- `GlobalTheory.T.fockVector_minorProduct_origin_eq_periods_jet`; STATEMENT-READ; Fock evaluation at the origin (differentiation in the Fock model).
- `GlobalTheory.NormExact.IsExact.isDictWt`, `GlobalTheory.NormExact.lift_eq`, `GlobalTheory.NormExact.IsExact.upConv`, `GlobalTheory.NormExact.norm_mul_eq`, `GlobalTheory.NormExact.sum_lift_mul_real`, `GlobalTheory.T.levelMeasure_eq_relIndex_smul`; PROOF-READ (isDictWt, upConv) / read in part (norm_mul_eq) / STATEMENT-READ (others); assembly, class-sum integration, invariance of the sum over minors under the real points, index of Haar measures.
- `GlobalTheory.SqTop.modT_sup_conj`, `GlobalTheory.BotPairSmallTw.modT_isCoprime_two_q`, `GlobalTheory.NormExact.isCongLevel_of_isBlockLevel`; PROOF-READ; ideal coprimality, congruence level.
- `GlobalTheory.T.heckeCharEq_of_finitePart_power_inverse`; STATEMENT-READ; density of E^x at infinity.
- `GlobalTheory.T.squareNu_unramified_off_pair_partial_L_primitive`; PROOF-READ in part; comparison of Euler products.
- `GlobalTheory.StdLoc.relIndex_blockLevel`; STATEMENT-READ; index of a parabolic congruence subgroup.
- `GlobalTheory.OddThetaNorm.odd_theta_norm_sigma_star`, `GlobalTheory.ConjJet.thetaZeroNormSq_ne_zero_cmLattice`, `GlobalTheory.VacuumNorm.vacNorm_ne_zero`; STATEMENT-READ / PROOF-READ / PROOF-READ; sigma-function computation done in the Lean, and assembly.
- `GlobalTheory.BottomReal.bottom_real_eq`, `GlobalTheory.BotWeights.weights_const`, `GlobalTheory.T.squareBottomPairs_weights_eq`; PROOF-READ / read in part / STATEMENT-READ; weights from infinity exponents.
- `GlobalTheory.NormRatio.petersson_norm_bottom_theta_lift_eq`, `GlobalTheory.NormBigNe.big_theta_petersson_norm_ne_zero`, `GlobalTheory.NormBigProof.normBig_alt`; PROOF-READ by the writer and referee; named as sources in the remark.
- `GlobalTheory.T.integral_fundamentalDomain_eq_vol_mul_classSum`, `GlobalTheory.T.definiteBottomTriple_thetaKernel_left_rational_invariant`, `GlobalTheory.T.bottom_kernel_real_invariant`, `GlobalTheory.T.bottom_large_level_kernel`, `GlobalTheory.BotClassSumSmall.classSum_smallStage`, `GlobalTheory.T.bottom_layer_finite_level`, `GlobalTheory.T.minor_kernel_real_invariant`, `GlobalTheory.T.standardLattice_doubleCosetClasses_stabilisers`; STATEMENT-READ (some read in part); invariance checks and class-sum integration.
- `GlobalTheory.T.weil_datum_finite_part_moves_vacuum_as_theta_model`; PROOF-READ at top level; cited for the generality of `res:P6.S7.R02.L1`.
- `GlobalTheory.T.partialHeckeLFunction_square_eq_primitive`; STATEMENT-READ; comparison of absolutely convergent Euler products.
- `GlobalTheory.SqTower.descent`, `GlobalTheory.ConstRatio.Factor.eq_mul`, `GlobalTheory.ConstRatio.Factor.isConst`, `GlobalTheory.StageFactor.factor_of_parts`; PROOF-READ (writer); the arguments are printed in the text, the pointers only name the sources.
- `GlobalTheory.NormExact.area_pos`, `GlobalTheory.NormExact.normConst_pos`, `GlobalTheory.NormExact.IsExact.norm_const`; PROOF-READ; positivity of lattice area and normalising constant, and product cancellation with `norm_period_sq`.
- `GlobalTheory.NormExact.exists_stdFrame`; PROOF-READ (with `GlobalTheory.T.exists_standardPositiveDefinite_hermitianSpace_rank`, `GlobalTheory.T.exists_finiteAdelicEmbedding_standardUnitaryGroup`, `GlobalTheory.T.exists_openCompactLevel_of_standardCongruenceLevel`, `GlobalTheory.T.exists_volumeOne_measure_definite_openCompact` STATEMENT-READ); assembly of standard definite spaces, finite-adelic embeddings, congruence levels and volume-one Haar measures.
- `GlobalTheory.AdelicU.exists_isInfFam`, `GlobalTheory.StdAdelicChar.exists_isStdChar`; PROOF-READ; projection archimedean family and standard additive character of sign `-1`.
- `GlobalTheory.T.exists_normScale_curveIdeal`; PROOF-READ (`GlobalTheory.NormRatio.exists_mul_conj` via `GlobalTheory.QNorm.hasseNormSt`); Hasse norm argument written out in the text, pointer names the formal statement.
- `GlobalTheory.T.exists_heckeCharacter_of_thetaModelCharacter`; PROOF-READ (`GlobalTheory.HeckeUChar.exists_hecke_of_heckeU`, `GlobalTheory.HeckeSignEta.resEta_of_sign`); construction of splitting Hecke characters from `HeckeU` written out in the text, pointer names the formal statement.
- `GlobalTheory.Unf.Inhab.exists_weil`; PROOF-READ; instantiation of `res:A.5.1` for standard `ψ` and splitting characters.
- `GlobalTheory.T.invDifferentLatticeProductHermitian_isSelfDual`; STATEMENT-READ; self-duality of `(r_X c_K O_E)^a` under `r_X conj(r_X) N(c_K) = 1` (algebraic check shown in text).
- `GlobalTheory.T.exists_nonzero_standardThetaLine_read_adelic`; PROOF-READ (`GlobalTheory.VacRead.exists_vac_reads`); rescaling of the archimedean restriction of the lattice vacuum to a non-zero vector of `Th(T_{O_K,delta}, O_E^a, O_E^d)`.
- `GlobalTheory.ThetaSpan.theta_span`, `GlobalTheory.T.heisenbergFinitePoint_reads_classicalTranslation`; STATEMENT-READ; rational Heisenberg translates span `T_P` and commute with readings up to the model phase.
- `GlobalTheory.T.isFockVacuum_of_readsGaussianEntire`; PROOF-READ in part (`IsFockVacuumOfReadsGaussianEntire.lean`, `NormPeriodSq.Hf_scale`); reading of an entire function with the scaled Gaussian is a Fock vacuum at every real place.
- `GlobalTheory.NormExact.IsExact.reads_om`; PROOF-READ; equivariance of readings from exactness and definite-pair axioms alone (without assuming dictionary properties beforehand).

## AUDIT REPAIR

Audit batch `audit_FA6_05` (repair of `res:P6.S7.R03` and alignment of in-file helper `res:P6.S7.R03.L1`, 2026-12-01).

### `res:P6.S7.R03.L1` (in-file helper aligned with `GlobalTheory.NormExact.exact_dictionary`)
- Statement: aligned with `GlobalTheory.NormExact.exact_dictionary` and `GlobalTheory.NormExact.IsExact` (case `cc = ⊤`, `c = O_K`). Specifically:
  - Assumed `P` is a definite theta pair as in `res:P6.S7.R02` (`Pair D ⊤ δ t0 Q`, supplying `oddE0`, `HeckeU`, `WeilO`).
  - Defined `X` exact for `P` with scale `r_X in E` (`IsExact P X r`) with all supplemented exactness clauses of `res:P6.S7.R02`: standard frames at finite points (`IsStdFrame`), standard additive character `ψ` of sign `-1` (`IsStdChar D ψ (-1)`), admissible archimedean family `ϑ = (ϑ_ρ)` continuous on `A_{E^+,∞}` and extending `ι_ρ` on `E` (`IsInfFam`), unitary Hecke characters `χ_A, χ_B` trivial on `E^×` with restrictions `η_{E/E^+}^a, η_{E/E^+}^d` and finite parts `χ_P^ς, χ'_P^{-ς'}` (`IsWeilDatumO`, `HasFinPart`), scale relation `r_X conj(r_X) N(c_K) = 1` (`IsScale D ⊤ r`), reading of `F_P` by `vac_X` as in `res:P6.S7.R02` (`Reads`), and period formula `c_1 = prod_ρ per(δ, r_X, ρ)^{a w_ρ}` with `per(δ, r_X, ρ) = δ ι_ρ(r_X) / sqrt(2π |φ_0(ξ_0)|)`.
  - Clarified quantifier structure matching `exact_dictionary`: existence of `(X, r_X, K_0, μ_0)`, and for every `(X, r_X, K_0, μ_0)` satisfying those exactness and maximal-level conditions (without assuming `c_1 ≠ 0`, the real Fock-vacuum property, or the dictionary properties beforehand), part (a) establishes `c_1 ≠ 0`, `vac_X` a Fock vacuum at every real place, and `X` a dictionary for `P` (hence an exact dictionary as in `res:P6.S7.R02`), alongside (b)–(e).
- Lean declarations read:
  - PROOF-READ: `GlobalTheory.NormExact.exact_dictionary`, `GlobalTheory.NormExact.exists_isExact`, `GlobalTheory.NormExact.exists_stdFrame`, `GlobalTheory.NormExact.IsExact.isDictWt`, `GlobalTheory.NormExact.IsExact.reads_om`, `GlobalTheory.NormExact.IsExact.om_fock`, `GlobalTheory.NormExact.IsExact.norm_const`, `GlobalTheory.NormExact.normConst_pos`, `GlobalTheory.NormExact.IsExact.upConv`, `GlobalTheory.NormExact.IsExact.norm_eq`, `GlobalTheory.NormExact.lift_classSum`, `GlobalTheory.NormExact.lift_eq`, `GlobalTheory.NormExact.sum_lift_mul_real`, `GlobalTheory.NormExact.norm_mul_eq` (`IsCongLevelOfIsBlockLevel.lean`); `GlobalTheory.NormExact.area_pos`, `GlobalTheory.NormExact.xiR_pos`, `GlobalTheory.NormExact.normSq_scale`, `GlobalTheory.NormExact.norm_period_sq`, `GlobalTheory.NormExact.Hf_scale`, `GlobalTheory.NormExact.reads_iff` (`NormPeriodSq.lean`); `ReciprocityTheory.ChartRestriction.G.PullbackSections.PfModelDataX.xiR_facts`; `GlobalTheory.MomDict.area_lamOf`; `GlobalTheory.AdelicU.exists_isInfFam`; `GlobalTheory.StdAdelicChar.exists_isStdChar`; `GlobalTheory.T.exists_normScale_curveIdeal` / `GlobalTheory.NormRatio.exists_mul_conj` (`ExistsNormScaleCurveIdeal.lean`); `GlobalTheory.T.exists_heckeCharacter_of_thetaModelCharacter` / `GlobalTheory.HeckeUChar.exists_hecke_of_heckeU` (`ExistsHeckeCharacterOfThetaModelCharacter.lean`) and `GlobalTheory.T.heckeChar_restricts_eta_pow_of_sign` / `GlobalTheory.HeckeSignEta.resEta_of_sign` (`HeckeCharRestrictsEtaPowOfSign.lean`); `GlobalTheory.Unf.Inhab.exists_weil`; `GlobalTheory.T.exists_adelicTheta_reads_curveThetaFunction` / `GlobalTheory.NormExact.ReadEx.exists_reads` (`ExistsAdelicThetaReadsCurveThetaFunction.lean`); `GlobalTheory.T.exists_nonzero_standardThetaLine_read_adelic` / `GlobalTheory.VacRead.exists_vac_reads` (`ExistsNonzeroStandardThetaLineReadAdelic.lean`, `MemLsB.lean`); `GlobalTheory.T.fockVector_minorProduct_origin_eq_periods_jet` (`FockVectorMinorProductOriginEqPeriodsJet.lean`, read in part); `GlobalTheory.T.isFockVacuum_of_readsGaussianEntire` (`IsFockVacuumOfReadsGaussianEntire.lean`, read in part).
  - Definitions read: `GlobalTheory.NormExact.IsExact`, `IsStdFrame`, `IsMaxLevel`, `IsScale`, `Reads`, `Setup`, `HasFinPart`, `IsCongLevel`, `period`, `normConst`, `IsDictWt`, `GlobalTheory.NormDict.Data`, `Frame`, `IsFrame`, `IsWeilOf`, `IsDict`, `GlobalTheory.NormSum.Pair`, `Formalism.IndefR.Datum.IsWeilDatumO`, `Formalism.L2.Pj.xiR`, `GlobalTheory.Core.Rk.IP.UpConv`, `GlobalTheory.VacRead.lsB`.
  - STATEMENT-READ: `GlobalTheory.T.exists_standardPositiveDefinite_hermitianSpace_rank`, `GlobalTheory.T.exists_finiteAdelicEmbedding_standardUnitaryGroup`, `GlobalTheory.T.exists_openCompactLevel_of_standardCongruenceLevel`, `GlobalTheory.T.exists_volumeOne_measure_definite_openCompact`, `GlobalTheory.QNorm.hasseNormSt`, `GlobalTheory.T.invDifferentLatticeProductHermitian_isSelfDual`, `GlobalTheory.T.inv_smul_mem_rationalHomLatticeScaled_of_normScale`, `GlobalTheory.VacRead.theta_of_unit_vacuum`, `GlobalTheory.ThetaSpan.theta_span`, `GlobalTheory.T.heisenbergFinitePoint_reads_classicalTranslation`, `GlobalTheory.T.hasInfinityExponent_of_finitePartPower`, `GlobalTheory.T.levelMeasure_eq_relIndex_smul`, `GlobalTheory.T.memL2_of_continuous_automorphic`, `GlobalTheory.T.realPoints_mix_maximalMinorFockVectors_unitary`.
- What was added:
  - Positivity `area(Λ) = (1/2)|δ|^2 sqrt(d) > 0` (`area_pos`, `normConst_pos`).
  - Full proof of `Existence` (`exists_isExact`): standard spaces, embeddings, congruence levels and Haar measures (`exists_stdFrame`); projection archimedean family `ϑ` (`exists_isInfFam`) and standard additive character `ψ` of sign `-1` (`exists_isStdChar`); existence of `r_X in E^×` with `r_X conj(r_X) N(c_K) = 1` from `(c_K O_E) conj(c_K O_E) = (N c_K) O_E`, unramifiedness of `E/E^+` (`res:P2.S1.R06`), quadratic local norm criterion (`res:A.4.12`), and the Hasse norm theorem (`res:A.4.3`, `exists_normScale_curveIdeal`); construction of the Hecke characters `χ_A, χ_B` from `χ_P, χ'_P` using the `HeckeU` axioms of `res:P6.S7.R02` and quadratic class field theory (`res:A.4.12`, `exists_heckeCharacter_of_thetaModelCharacter`), and Weil representation (`res:A.5.1`, `exists_weil`); reading `vac_X` of `F_P` from the self-dual lattice `(r_X c_K O_E)^a` (`invDifferentLatticeProductHermitian_isSelfDual`, `exists_nonzero_standardThetaLine_read_adelic`, `theta_span`, `heisenbergFinitePoint_reads_classicalTranslation`, `exists_adelicTheta_reads_curveThetaFunction`).
  - Explicit computation in (d) of `|per(δ, r_X, ρ)|^2 = area(Λ)/π` from `|φ_0(ξ_0)| = (N(c_K) sqrt(d))^{-1}` and `r_X conj(r_X) N(c_K) = 1` (`norm_period_sq`, `IsExact.norm_const`).
  - Explicit justification in (a) of the Fock-vacuum property (`Hf_scale`, `isFockVacuum_of_readsGaussianEntire`) and non-circularity of equivariance of readings (`IsExact.reads_om`, noting that the proof of `res:P6.S7.R02.L1` uses only exactness and definite-pair axioms and none of the dictionary conditions).
- What remains: nothing.

### `res:P6.S7.R03` (proof completed; auditor's `Ledger` remark deleted)
- Statement: unchanged (verified against `GlobalTheory.NormRatio.petersson_norm_bottom_theta_lift_eq`, `GlobalTheory.NormBigNe.big_theta_petersson_norm_ne_zero`, `GlobalTheory.NormBigProof.normBig_alt`, `GlobalTheory.SqTop.NormBig`).
- Lean declarations read:
  - PROOF-READ: `GlobalTheory.NormRatio.petersson_norm_bottom_theta_lift_eq`, `GlobalTheory.NormRatio.big_theta_petersson_norm_ratio_eq`, `GlobalTheory.T.theta_lift_petersson_norm_ratio_formula`, `GlobalTheory.NormBigNe.big_theta_petersson_norm_ne_zero`, `GlobalTheory.T.big_theta_lift_ne_zero_of_petersson_norm`, `GlobalTheory.NormBigProof.normBig_alt`, `GlobalTheory.NormRatio.goodMod_modT`, `GlobalTheory.NormExact.isCongLevel_of_isBlockLevel`, `GlobalTheory.T.heckeCharEq_of_finitePart_power_inverse` / `GlobalTheory.NormRatio.ChrFin.chrEq_of_finPart`, `GlobalTheory.ChrEqUnique.hchar_unique`, `GlobalTheory.NormRatio.locIdx_mul_locNorm_mul_dSfun` / `GlobalTheory.T.localIndex_localNorm_normalizingFactor_eq_partial`, `GlobalTheory.BottomReal.bottom_real_eq` / `GlobalTheory.BottomReal.pair_real_eq` / `exps_eq_of` (`AlphaHFinIdlIncU.lean`).
  - Definitions read: `GlobalTheory.SqTop.NormBig`, `GlobalTheory.SqTop.Rec`, `GlobalTheory.SqTop.GBig`, `GlobalTheory.FunObj.SqNum.IsBottom`, `GlobalTheory.FunObj.SqNum.IsStdDatum`, `GlobalTheory.NormRatio.GoodMod`, `GlobalTheory.NormRatio.normFactor`, `GlobalTheory.NormRatio.vacNorm`, `GlobalTheory.NormRatio.fockSum`.
  - STATEMENT-READ: `GlobalTheory.T.squareNu_unramified_off_pair_partial_L_primitive` (already proof-read in part in earlier pass).
- What was added:
  - Step 2: applied the aligned `res:P6.S7.R03.L1` to `P` (using that `P` is a definite theta pair as in `res:P6.S7.R02`) to obtain `N_c(a, w) > 0`, an exact dictionary `X` with scale `r_X in E` satisfying all supplemented exactness clauses of `res:P6.S7.R02` (including `χ_B` a unitary Hecke character with finite part `χ'_P^{-ς'}`), and `(K_0, μ_0)` of maximal level.
  - Step 3: corrected notation typo `ε'` -> `ς'` for the sign of `χ'_P` and matched `chrEq_of_finPart` (`χ_B` agrees with `ν_{t,i,j}` at every finite place, and globally).
  - Step 4: verified all hypotheses of the supplemented `res:P6.S7.R02` on `(P, X, r_X, K_0, μ_0, m_t, 0)`, including `1 <= a < d` from `1 <= ρ^-_{ij} < ρ^+_{ij}` in `(N1)`.
  - Part (c) and grid form: explicitly tied `ς' n'_ρ` (and hence `w_ρ`) to the `HeckeU.aut` relation `χ'_P(α) prod_ρ (ι_ρ(α)/|ι_ρ(α)|)^{n'_ρ} = 1` of `res:P6.S7.R02` (`BottomReal.bottom_real_eq`), and aligned the grid-form closing sentence with the hypotheses stated on line 280.
  - Deleted the auditor's temporary `Ledger` remark after `\end{proof}`. New routine pointers are listed at the end of `## DELEGATED TO THE FORMALIZATION` above.
- What remains: nothing (`res:P6.S7.R03` and `res:P6.S7.R03.L1` are complete; the pre-existing `Ledger` remarks `res:P6.S7.R05.ledger` and `res:P6.S7.R06.ledger` on later units are untouched).
- Build: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P6_S7_a.tex" --name P6_S7_a_g` -> OK, 33 pages, 0 undefined control sequences, 0 multiply defined labels, 73 undefined cross-section references (every newly cited label `res:P2.S1.R05`, `res:P2.S1.R06`, `res:P2.S5.R05`, `res:A.4.3`, `res:A.4.12`, `res:A.5.1` verified in `label_index.tsv`), 0 new overfull boxes > 10pt (only the 2 pre-existing ones at lines 187–188).


## CLOSURE (second closing pass, 2 Dec 2026)

Closing editor, job P6_S7_a, second pass. Ledger remarks before: 2 (`res:P6.S7.R05.ledger` with 5 items, `res:P6.S7.R06.ledger` with 6 items). After: 2 (same labels), rewritten to list only what remains: R05.ledger 4 items, R06.ledger 3 items (the transport of Theorem K is recorded once, item (3) of R05.ledger, and referred to by item (1) of R06.ledger). Build `P6_S7_a_close2`: OK, 39 pages (was 33), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes above 10pt; 82 undefined references, all to labels present in `label_index.tsv`.

### Editors' item for P6_S7_a: (N5), (N6) against the Lean structures
Lean structures read field by field (definitions read): `GlobalTheory.NormSum.Pair` (crv, pt0, a, d, a_le, d_even, e0, vac, W, n, wt, F, pres, fix, J, J_le, idx_ne, idx_le, eig), `Formalism.MainNotions.StandardLatticesGL3.oddE0`, `.WeilO` (nz, chV, chV', ep, ep', ep_pm, Om, maps, add, smul, one, mul, lift, inert, split), `.HeckeU` (f, n, unitary, cont, aut, norm, par, unr), `.ThetaVectorUpToUnits`, `.LocForm`, `.TT`, `.CloseTo`, `.IhE`, `.SuppInert`, `.SuppSplit`, `.ZeroAt`, `.TrivAt`, `.InertQ`, `.Moves`, `.IntU`, `Formalism.MainNotions.TaylorLogMetric.Th`, `.normSq`, `.CoefIn`, `.Iop`; `GlobalTheory.NormDict.Frame`, `.IsFrame`, `.Data`, `.IsWeilOf`, `.IsDict`; `GlobalTheory.NormExact.IsExact`, `.IsStdFrame`, `.IsMaxLevel`, `.IsScale`, `.Reads`, `.HasFinPart`, `.period`; `Formalism.IndefR.Datum.IsWeilDatumO`; `Formalism.IndefR.Links.IsMeasDef`, `Formalism.IndefR.Lev.IsMeasLevDef`; `GlobalTheory.BotFormula.IsFinPt`; `Formalism.L2.Theta.IsInfFam`.
- (N5) now lists (P1) to (P8) = all fields of `Pair` with `oddE0`, `WeilO`, `HeckeU` unfolded; the material patched into `res:P6.S7.R02` by the 1 Dec audit is moved there (notation of the matrix model, vacuum, characters, Weil operators). `vartheta_{t_0}` now cited to `res:P6.S2.R06b`.
- CORRECTION found in this comparison (the Lean shows the audited text mistaken): the audited clause "trivial ... on Ô_E^×-elements equal to 1 at every conjugation-inert rational prime" inverts `HeckeU.unr`, which requires `ZeroAt q (u-1)` for every prime q with `¬ InertQ q`, i.e. u = 1 at every prime that is NOT conjugation-inert (u supported at the inert primes). (P4) now states it correctly. (The clauses `WeilO.inert` (P5)(ii) and `WeilO.split` (P5)(iii) were already correct.)
- (N6) now defines the tuple X (= `Data`), admissible frame (F1)-(F4) (= `IsFrame`), standard at the finite points (= `IsStdFrame`), the Weil axioms (= `IsInfFam` + `IsWeilDatumO`, including standard ψ of sign -1 and the restrictions η^a, η^d), "reads with scale r" (= `Reads`), per(δ,r,ρ) (= `period`), dictionary (= `IsDict` = `IsFrame` + `IsWeilOf`: theta vacuum, Fock vacuum at real places, c_1 ≠ 0, kernel identity, fixA, eigB, infB), exact with scale r_X (= `IsExact`, which does NOT contain the dictionary conditions: the old (N6) said "exact if moreover", wrongly making exactness presuppose the dictionary), exact dictionary (both).
- `res:P6.S7.R02`: the "supplementing (N5) and (N6)" block and its three bullets are deleted; the statement now reads "X an exact dictionary for P with scale r_X" with (N5), (N6) carrying all clauses. Assertion unchanged except the corrected `unr` clause (now in (N5)).
- `res:P6.S7.R03.L1`: its inline definition of exactness is replaced by a reference to (N6), whose exactness clauses are the same (std frame, Weil axioms with standard ψ and Hecke characters with restrictions η^a, η^d, finite parts, scale, reading, c_1); "(as in res:P6.S7.R02)" replaced by "(N5)". Proof references to "items of R02" now point to (P3), (P4), (P5).
- `res:P6.S7.R02.L1`: statement aligned with its first Lean root `GlobalTheory.NormExact.IsExact.reads_om` (PROOF-READ by pass 1; statement re-read): X exact with scale r_X (not necessarily a dictionary), G ∈ 𝒯_P, reading with scale r_X. Previously it assumed an exact dictionary (weaker); R03.L1(a) now cites it directly.
- `res:P6.S7.R05.L2.rem`: references to R02 replaced by (P3)-(P5) of (N5) and the reading of (N6).

### res:P6.S7.R06.ledger (6 items before)
1. (a) S1-S4 and the transport: kind (5), kept as item (1) (merged with the realisation step of (b), (c)). Declarations: STATEMENT-READ (names and sizes) only in this pass.
2. (b) seesaw reduction `T.seesaw_first_reduction_level` = `SqStepK.seesaw_first_reduction` (PROOF-READ), `T.tower_stage_successor_coefficients_alt` and `HermitianSkewAdaptation.tower_stage_successor_relation_alt` (PROOF-READ at top level: shared base, fit, plane_herm/plane_skew, const_pair_alt, cast_rank), `T.quadratic_tower_step_stage_induction`, `SqStepK.IsStepB`, `SqStepK.HasConstR`, `SqStepK.exists_stepFac_twist`, `SqStepK.val_quot_pow` (STATEMENT-READ), matrix Theorem K `WeilTensorModels.ThetaIntegralsAgree` (definition read: Decay, OneConst, Coinv, StepBeta, StepAlpha): kind (4) for the chain (Steps 1, 3, 4, 5 written in the proof of R06(b)); its Step 2 (realisation in the matrix framework) is item (1) of the remaining Ledger. The construction of 𝔞 in Step 4 (weak approximation) is INFERRED from the statement of `exists_stepFac_twist` (its proof was not read); delegated.
3. (c) step identity `SqStepBig.theta_tower_step_norm_identity` (PROOF-READ): kind (4) for the chain (written after (c)); Step 2 (`SqStepBig.theta_tower_step_pair_real_part`, `T.tower_stage_fit_factor_alt`) is item (1) of the remaining Ledger. The constant C is described qualitatively (Lean: C₀·λ(t₀)·cb/(db·c(t₀))).
4. (b), (c) ratio of step factors `T.thetaStepFactor_ratio_unit_gaussSumQuotient` -> `SqStepArith.stepFac_ratio` -> `SqStepArith.stepFac_ratio_core` (PROOF-READ), `T.base_place_character_factor` -> `SqStepArith.base_place_factor_zero` (PROOF-READ), `SqStepArith.factor_ram` (PROOF-READ), `SqStepArith.factor_unr`, `GaussDiv.gauss_dvd_pow`, `T.twistPlace_stepFactor_inverse_awayUnit`, `T.squareStepChar_idealValue_eq_base_mul_rootOfUnity` (STATEMENT-READ), `WeilTensorModels.stepFac`, `.eps` (definitions read), `SqStep.chs`, `SqStep.BaseFits` (definitions read): kind (4); new `res:P6.S7.R06.L1` with proof (Steps 1-4). The twist-place step (Step 3) follows the statement of `twistPlace_stepFactor_inverse_awayUnit` and the Gauss-sum lemma; its proof body was not read (INFERRED mechanism: |g|² = N^c).
5. (e) square tower and comparison: kind (5), kept as item (2).
6. (f) bottom transports: kind (5), kept as item (3).

### res:P6.S7.R05.ledger (5 items before)
1. (i) matching of theta parameters `T.theta_parameters_match` (~232): kind (5), kept as item (1).
2. (iii) conjugate jet formula `T.bottomTriple_thetaKernel_minors_eq_const_conjJet` -> `BotFormula.ConjJet.ker_minorF_eq_conj_jet` (PROOF-READ), `NormDictEx.Jets.fock_minorPol_zero` (STATEMENT-READ), `AdForm.xiN`, `Formalism.L2.Ker.HV`, `AdForm.realPt` (definitions read), `FockRealMove.om_fin_fockVac`, `OrientedHeis.om_fin_pureTensorO`, `CjNeg.theta_negS'`, `FockNegSubst.pureTensorO_negSp_map_conj` (read at the place of use): kind (4); new `res:P6.S7.R05.L3` with proof; R05.L2 proof (iii) cites it.
3. small-member kernel `T.smallStage_bottomKernel_eq_term` (~177): kind (5), kept as item (2).
4. (c) Step 1 inputs: `BotMatch.theta_bottom_minor_match` (PROOF-READ, lines 27-145), `SquareSt.ThetaIntegralsAgree`, `SquareSt.LocalMatching` (definitions read), `SquareAgree.twisted_theta_integrals_agree` (PROOF-READ at top level), `BotDict.bottom_dictionary`, `TripleWeilTransfer.triple_exists_matching`, `T.theta_integral_vanishes_on_finite_relations`, `T.theta_lift_vanishes_of_irreducible_defect`, `T.theta_bottom_finite_place_matching` (STATEMENT-READ through their use): kind (4) for the derivation of (i)-(iii) from LM_h, TK_h, finite matching and irreducibility (written as "Proof of (i) to (iii)" in R05(c)); kind (5) for LM_h, TK_h, finite matching and the irreducibility statement: item (3).
5. (c) Step 4 degree matching `T.bottom_degree_match_real_quotient` -> `BotMatch.real_quotient_complement_minor` (PROOF-READ), `T.real_quotient_bottom_invariants_equiv` (STATEMENT-READ), `T.realQuotient_minor_eq_const_smul_complementMinor` (STATEMENT-READ; proof = `SchurQuot.quot_minor_eq_const_smul_compl`, not read): kind (5), kept as item (4), now with its two layers described.

### Other
- No status sentences found. No `\texttt` in printed statements added or changed.
- Order: new lemmas are placed before their first use (R05.L3 before R05.L2; R06.L1 before R06).

## DELEGATED TO THE FORMALIZATION (second closing pass)
- `GlobalTheory.Square.isAwayUnit_closure`; STATEMENT-READ; away-units closed under products and inverses, roots of unity are away-units.
- `GlobalTheory.T.squareStepChar_idealValue_eq_base_mul_rootOfUnity`; STATEMENT-READ; values of a finite-order character with values in σ₀(L).
- `GlobalTheory.SqStepArith.factor_unr`; STATEMENT-READ; twist by a character trivial on units changes ε only at the uniformiser.
- `GlobalTheory.GaussDiv.gauss_dvd_pow`; STATEMENT-READ; Gauss sum is σ₀ of an integer of L dividing N^c (classical |g|² = N^c, proved in the Lean).
- `GlobalTheory.SqStepArith.eps_mul_of_condExp`; STATEMENT-READ through use in `factor_ram`; ε/g ratio for equal conductor exponents.
- `GlobalTheory.SqStepArith.factor_ram`, `GlobalTheory.SqStepArith.stepFac_ratio_core`; PROOF-READ; assembly.
- `GlobalTheory.T.twistPlace_stepFactor_inverse_awayUnit`; STATEMENT-READ; inverse of a ramified local factor at a twist place is an away-unit (Gauss-sum computation of Step 2(b)).
- `GlobalTheory.T.quadratic_tower_step_stage_induction`, `GlobalTheory.T.exists_hyperbolicPlane_split_hermitianLatticeSpace`, `GlobalTheory.T.skewHermitian_selfDual_lattice_hyperbolic_plane_splitting`, `GlobalTheory.T.quadratic_tower_exists`, `GlobalTheory.T.adaptedHyperbolicPlane_rescale_rebasis`; STATEMENT-READ; splitting a hyperbolic plane off a self-dual lattice (classical, proved in the Lean) and restriction of triangle data.
- `GlobalTheory.SqStepK.val_quot_pow`, `GlobalTheory.SqStepK.exists_stepFac_twist`; STATEMENT-READ; finite-order character values absorbed into the ideal of the step factor (weak approximation).
- `GlobalTheory.SqStepK.seesaw_first_reduction`, `GlobalTheory.SqStepBig.theta_tower_step_norm_identity`; PROOF-READ; elimination of auxiliary constants (the arguments are printed).
- `GlobalTheory.FockRealMove.om_fin_fockVac`, `GlobalTheory.OrientedHeis.om_fin_pureTensorO`; STATEMENT-READ (through use); finite elements act on the finite factor and preserve real Fock vacua.
- `GlobalTheory.CjNeg.theta_negS'`, `GlobalTheory.FockNegSubst.pureTensorO_negSp_map_conj`; STATEMENT-READ (through use); complex conjugation exchanges (−A, W) and (A, W).
- `GlobalTheory.NormDictEx.Jets.fock_minorPol_zero`; STATEMENT-READ; Fock evaluation of a homogeneous polynomial against a vacuum = constant times derivatives of the reading (Bargmann-type computation, as for the periods of R03.L1(a)).
- `GlobalTheory.BotDict.bottom_dictionary`, `GlobalTheory.TripleWeilTransfer.triple_exists_matching`; STATEMENT-READ (through use); unfolding of bottom triangles as matched hermitian triples.
- `GlobalTheory.T.theta_integral_vanishes_on_finite_relations`; STATEMENT-READ (through use); invariance of Haar measure under right translation.
- `GlobalTheory.BotMatch.theta_bottom_minor_match`; PROOF-READ; assembly of (i)-(iii) (printed).

## EDITORIAL, 2 DEC 2026

Job ED6_c.

Appendix A citation: res:A.4.34 cited in Step 1 of the proof of res:P6.S7.R01 at (H2) (boundedness in vertical strips) and in res:P6.S7.R01.rem. Setting checked: unitary Hecke character of the CM field of non-zero infinity type with respect to a CM type, completed L-function of type n as in res:A.4.6 (b).

Requests applied:
- From P6_S7_b (pass 1): (N8) now points to (N12) of the notation before res:P6.S7.R13.L1 for "matched" pairs (the notion was used undefined in this file).
- From P6_S6_a (pass 2): (N3) grid datum: the places datum is cited as res:P6.S6.R08.D1 (a) (with its depths and modulus, distinguished from m_t), the vertices as res:P6.S6.R08.D1 (c). Checked: the Lean GridData (BasePlaceNotMemChiGridBadPlaces.lean, line 335) has fields pl : Places, ch : Chars, sp : Vertices, which are (a), (b), (c) of R08.D1; rk_ij = r + jt + i(r+6) agrees with (V1).
- From P6_S9_a (pass 2): the embedding Qbar -> C in (P7) renamed sigma (varsigma keeps only the meaning "sign" in (N5)).
- From P13_S5_c (passes 1 and 2): res:P6.S7.R01.rem cites res:A.4.34.
Already satisfied: P6_S9_a (pass 1) ((N5) lists (P3) vacuum with LocForm, (P5) Weil axioms, W_z with its phase).
Needs a writer: P13_S5_a (passes 1 and 2) (clauses Q_pl, Q_ram of the level characters, exponent of nu_{t0,i,j}, and the grid-form field-data lemma GlobalTheory.SqTop.fieldDat; the clause "no place of Q(t) lies above v_0" is now available through res:P6.S6.R08.D1 (a), (P4)).
No numbered statement changed. Build P6_S7_a_ed2: 0 undefined control sequences, 0 multiply defined labels.


## CLOSURE (PASS 3)

Closing editor, job `P6_S7_a`, third closing pass (6 Dec 2026). Ledger remarks before: 2 (`res:P6.S7.R05.ledger` with 4 items, `res:P6.S7.R06.ledger` with 3 items). After: 0 (both labels `res:P6.S7.R05.ledger` and `res:P6.S7.R06.ledger` are preserved on brief non-Ledger remarks `Formal sources of ...`, so cross-file citations from `P13_S5_b.tex` remain valid with 0 dangling references). Added 11 numbered helper lemmas: `res:P6.S7.R05.L4` through `res:P6.S7.R05.L10` and `res:P6.S7.R06.L2` through `res:P6.S7.R06.L5`. Build `P6_S7_a_close3`: OK, 59 pages (was 39, +20 pages), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 9pt), 0 Missing character entries in `main.log`, 0 non-ASCII characters in `P6_S7_a.tex`, CRLF line endings preserved (774 CRLF, 0 bare LF), 325/325 unique Lean names verified in the Lean index, 0 invalid `\cref` targets.

### Editorial context checks
- `(N5)` and `(N6)` re-verified field by field against Lean structures (DEFINITIONS READ): `GlobalTheory.NormSum.Pair`, `Formalism.MainNotions.StandardLatticesGL3.{Crv, oddE0, WeilO, HeckeU}`, `GlobalTheory.NormSum.Pres`, `GlobalTheory.FunObj.SqNum.{IsBottom, IsStdDatum}`, `GlobalTheory.NormDict.{Frame, IsFrame, Data, IsWeilOf, IsDict}`, `GlobalTheory.NormExact.{IsExact, IsStdFrame, IsMaxLevel, IsScale, Reads, HasFinPart}`, `Formalism.IndefR.Datum.IsWeilDatumO`. All fields and axioms match the printed text of `(N5)` and `(N6)` accurately.
- `GlobalTheory.FunObj.SqNum.Model.isValChar_nu` (PROOF-READ), `GlobalTheory.FunObj.SqNum.Model.isValChar_twist` (STATEMENT-READ), `GlobalTheory.SqTop.FieldDat` (DEFINITION READ), `GlobalTheory.IndefiniteRowSideFullHecke.ClassZetaValuationBounds.IsFieldData` (DEFINITION READ), and `GlobalTheory.SqTop.fieldDat` (PROOF-READ): noted in `res:P6.S7.R01.rem` that `FieldDat` holds in grid form with all thresholds $0$ from `(Rec)` (`GlobalTheory.SqTop.fieldDat`) and that `isValChar_nu` packages the infinity-type and conductor properties of the base and $\delta/\delta'$-twisted grid characters for $0\le s\le\mathrm{hr}_{ij}$.

### `res:P6.S7.R05.ledger` (4 items before; all 4 closed)
1. Matching of theta parameters (item 1 of Pass 2 Ledger): kind (4) — closed by new lemma `res:P6.S7.R05.L4` (first Lean root `GlobalTheory.T.theta_parameters_match`).
   - PROOF-READ: `GlobalTheory.T.theta_parameters_match`, `GlobalTheory.ReadMatch.bottom_layer_parameters_match`, `GlobalTheory.T.exists_bottom_stratum_intertwiner`, `GlobalTheory.BotIntertw.bottom_stratum_intertwining`, `GlobalTheory.T.standard_module_bottom_datum_exists`, `GlobalTheory.StdRead.standard_module_bottom_datum`, `GlobalTheory.StdRead.exists_const`, `GlobalTheory.StdRead.reads_std`, `GlobalTheory.StdExpand.conj_stdFst_eq_sum`, `GlobalTheory.T.normalisedVacua_ratio_algebraicUnit_everyPrime`, `GlobalTheory.VacRatio.vacuum_ratio_isAlgUnit`.
   - STATEMENT-READ: `GlobalTheory.T.adelicVacuum_standardLattices_readsTheta`, `GlobalTheory.T.schrodingerModel_complexConjugate_negForm`, `GlobalTheory.T.unitDetCharacter_integralFrame_pow_eq_one`, `GlobalTheory.T.idealIndicator_reads_norm_pow_mul_intertwinedVacuum`, `GlobalTheory.T.cosetIndicator_reads_as_translate_curveTheta`, `GlobalTheory.T.integral_action_unit_character_eigen`, `GlobalTheory.T.weilAction_integralPoint_cosetVector_eq`, `GlobalTheory.SqTop.Qn`.
2. Small-member kernel (item 2 of Pass 2 Ledger): kind (4) — closed by new lemma `res:P6.S7.R05.L5` (first Lean root `GlobalTheory.T.smallStage_bottomKernel_eq_term`).
   - PROOF-READ: `GlobalTheory.T.smallStage_bottomKernel_eq_term`, `GlobalTheory.BotSmallDict.bottomKernel_eq_classSum_term`, `GlobalTheory.BotSmallDict.vac_const`, `GlobalTheory.BotSmallDict.vac_read`, `GlobalTheory.BotSmallDict.reads_datum`, `GlobalTheory.BotSmallDict.stdSnd_eq_sum`, `GlobalTheory.BotSmallDict.ker'_eq`, `GlobalTheory.BotSmallTransl.reads_transl`.
   - STATEMENT-READ: `GlobalTheory.T.level_indicator_reads_norm_power_unit_vector`, `GlobalTheory.T.conjIdealIndicator_unitBlockTranslate_reads_weilOperator`, `GlobalTheory.SkewLevel.reads_level` (read in part).
3. Transport of local matching and Theorem K to hermitian triples, finite-place matching, and vanishing on an irreducible quotient (item 3 of Pass 2 Ledger): kind (4) — closed by new lemmas `res:P6.S7.R05.L6` (`LM_h`), `res:P6.S7.R05.L7` (`TK_h` and irreducible vanishing), and `res:P6.S7.R05.L8` (finite-place matching for bottom and stage triangles), preceded by the unfolded definition paragraph of admissible hermitian triples and matching quotients.
   - DEFINITIONS READ: `GlobalTheory.SquareSt.LocalMatching`, `GlobalTheory.SquareSt.ThetaIntegralsAgree`, `GlobalTheory.SquareComm.{IsTriple, IsMatch, ModInt}`, `GlobalTheory.IndefiniteRowSideFullHecke.MatchingAdjoints.IsCoinvMap`.
   - PROOF-READ: `GlobalTheory.SquareLM.twisted_square_local_matching`, `GlobalTheory.T.twisted_quotient_real`, `GlobalTheory.RealQuot.twist_quotient_isReal`, `GlobalTheory.SquareLM.productForm`, `GlobalTheory.dixmier_commutant_scalar`, `GlobalTheory.T.twist_triple_matches`, `GlobalTheory.TripleRead.triple_exists_matching`, `GlobalTheory.SquareAgree.twisted_theta_integrals_agree`, `GlobalTheory.SquareAgree.CoinvPass.coinv_passage`, `GlobalTheory.SquareAgree.theta_kernels_agree_up_to_scalar`, `GlobalTheory.DefIrred.theta_vanish_all_of_irreducible`, `GlobalTheory.T.theta_lift_vanishes_of_irreducible_defect`, `GlobalTheory.DefiniteSmallIrred.definite_small_irreducible_lie_derivative` (and `vanishing_of_definite_small_irreducible`), `GlobalTheory.T.theta_bottom_finite_place_matching`, `GlobalTheory.BotFinMatch.theta_bottom_finite_match`, `GlobalTheory.T.theta_bottomLevel_matches_finiteData`, `GlobalTheory.BotFinRef.exists_matching_finiteData_bottomLevel`, `GlobalTheory.T.fockF_image_eq_zero_or_exists_eq_smul`, `GlobalTheory.BotMatch.bottom_matching_of_triangle`, `GlobalTheory.BotMatch.local_pair`, `GlobalTheory.T.theta_bottomLevel_uniqueness`, `GlobalTheory.BotUniqT.bottomLevel_unique_of_triple`, `GlobalTheory.T.theta_finiteData_match_each_stage`, `GlobalTheory.StageFinMatch.theta_bottom_finite_match`, `GlobalTheory.T.finite_place_theta_matching`, `GlobalTheory.T.theta_stage_nonzero_at_finite_places`, `GlobalTheory.StageFinNonzero.theta_stage_finite_part_ne_zero`.
   - STATEMENT-READ: `GlobalTheory.T.weilRepresentation_square_comm`, `GlobalTheory.T.exists_darboux_coordinates_triple`, `GlobalTheory.T.exists_matching_triple_for_theta_lift`, `GlobalTheory.T.orientedPair_fockMaps_lie_equivariant`, `GlobalTheory.T.exists_stable_complement_of_irreducible_span_intertwiners`, `GlobalTheory.T.simple_quotients_iso_of_intertwined_semisimple`, `GlobalTheory.T.exists_placewise_seesaw_triple_over_hermitian`, `GlobalTheory.T.twisted_theta_kernels_agree_up_to_scalar`, `GlobalTheory.T.theta_integral_moderate_growth_of_bounded_kernel`, `GlobalTheory.T.oneParamSubgroup_fockOrbit_finiteDimensional`, `GlobalTheory.T.theta_stage_unique`.
4. Degree matching of the bottom quotient (item 4 of Pass 2 Ledger): kind (4) — closed by new lemmas `res:P6.S7.R05.L9` (real-quotient equivariances) and `res:P6.S7.R05.L10` (complementary-minor identity).
   - DEFINITIONS READ: `GlobalTheory.MinorFrame.{colSub, rowSub, inv}`, `GlobalTheory.BotMatch.complTup`.
   - PROOF-READ: `GlobalTheory.T.real_quotient_bottom_invariants_equiv`, `GlobalTheory.RealQuotBot.real_quotient_invariants_equiv`, `GlobalTheory.WeightNat.weight_nat`, `GlobalTheory.T.bottom_degree_match_real_quotient`, `GlobalTheory.T.realQuotient_minor_eq_const_smul_complementMinor`, `GlobalTheory.SchurQuot.quot_minor_eq_const_smul_compl`, `GlobalTheory.SchurQuot.exists_const_of_equivariant`, `GlobalTheory.MinorFrame.inv_le_span_prodMinors`, `GlobalTheory.BotMatch.complementary_minor_map`, `GlobalTheory.PluckerStar.exists_star`, `GlobalTheory.MinorFrame.RowIrr.inv_irreducible` (read in part).
   - STATEMENT-READ: `GlobalTheory.T.definiteBottomTriple_weight_natural`, `GlobalTheory.T.columnSubstitution_unitary_of_kills_lieCoinvariants`, `GlobalTheory.T.definite_bottom_row_transport_contragredient`, `GlobalTheory.T.fockPairing_linearSubstitution_adjoint`, `GlobalTheory.T.cauchyBinet_columnFrame_prodDetPow_eq_sum`, `GlobalTheory.T.exists_complementaryMinor_map_realPlaces`, `GlobalTheory.T.fockDetCharInvariants_rowSubstitution_irreducible`, `GlobalTheory.T.exists_detCharInvariant_same_value_twisted`.

### `res:P6.S7.R06.ledger` (3 items before; all 3 closed)
1. Stage inputs (S1)–(S4) and matrix-framework realisation for Step 2 of (b), (c) (item 1 of Pass 2 Ledger): kind (4) — closed by new lemmas `res:P6.S7.R06.L2` (stage inputs (S1)–(S4)) and `res:P6.S7.R06.L3` (realisation of stage triangles in the matrix framework).
   - DEFINITIONS READ: `GlobalTheory.SqStepBig.{Fit, Over}`.
   - PROOF-READ: `GlobalTheory.T.theta_integral_stage_convergent`, `GlobalTheory.StageConv.theta_stage_converges`, `GlobalTheory.T.theta_stage_kernel_characterization`, `GlobalTheory.StageKer.theta_stage_kernel_eq`, `GlobalTheory.T.theta_stage_liftable`, `GlobalTheory.StageLift.theta_stage_lift_exists`, `GlobalTheory.T.theta_small_rank_stage_holds`, `GlobalTheory.StageSmall.theta_stage_of_small_rank`, `GlobalTheory.StageSmallNz.smallStage_thetaIntegral_of_ne_zero`, `GlobalTheory.DefThetaNZ.exists_algebraic_function_definite_theta_ne_zero`, `GlobalTheory.DefThetaNZ.exists_algebraic_vector_definite_theta_ne`, `GlobalTheory.StageSmallBig.smallStage_thetaIntegral_of_large_rank`, `GlobalTheory.GoodFock.exists_admissible_fock_polynomial`, `GlobalTheory.ConvThetaNe.convergent_theta_integral_ne_zero`, `GlobalTheory.T.exists_realEmbeddings_sharedBase_towerStage`, `GlobalTheory.T.tower_stage_fit_factor_alt`, `GlobalTheory.SqStepBig.quadratic_tower_large_step_stage_dictionary`, `GlobalTheory.T.exists_good_geometry_over_carried_frames`, `GlobalTheory.T.pivot_reduction_divisibility`, `GlobalTheory.StageGeo.geometric_stage_constant_ratio`, `GlobalTheory.ReBase.rebase_ratio_real_part`, `GlobalTheory.T.divisibility_along_quadratic_tower`, `GlobalTheory.HermitianSkewAdaptation.const_pair_alt`, `GlobalTheory.SqStepBig.theta_tower_step_pair_real_part` (read in part).
   - STATEMENT-READ: `GlobalTheory.T.towerStage_thetaDictionary_exists`, `GlobalTheory.T.towerStage_seesawDictionary_framesSignatures`, `GlobalTheory.T.twisted_theta_integral_converges`, `GlobalTheory.T.triple_weil_transfer_matching`, `GlobalTheory.T.thetaIntegrals_agree_of_convergence`, `GlobalTheory.T.integrableOn_thetaKernel_definiteSeesawStage`, `GlobalTheory.T.polynomialFock_dense_archimedeanSchwartz`, `GlobalTheory.T.pure_theta_integral_continuous_orthogonal`, `GlobalTheory.T.definite_theta_lift_ne_zero`, `GlobalTheory.T.smallStage_thetaIntegral_nonzero_case`, `GlobalTheory.GoodFock.killed_capelli`, `GlobalTheory.T.thetaKernel_integrableOn_fundamentalDomain`, `GlobalTheory.T.fock_model_admissible_polynomial_exists`, `GlobalTheory.ConvThetaNe.hasDerivAt_large_parameter_theta_integral`, `GlobalTheory.T.smallStage_thetaIntegral_large_rank_case`, `GlobalTheory.T.thetaIntegral_factors_through_kType`, `GlobalTheory.T.cartan_involution_systems_conj_archimedean_unitary`, `GlobalTheory.T.skewHermitian_cartanInvolutionSystems_conjugate_archimedean`, `GlobalTheory.T.tower_stage_successor_coefficients_alt`.
2. Top stage triangle and comparison of square constants (item 2 of Pass 2 Ledger): kind (4) — closed by new lemma `res:P6.S7.R06.L4`.
   - DEFINITIONS READ: `GlobalTheory.SqTower.{TopGrid, RegConst}`.
   - PROOF-READ: `GlobalTheory.T.exists_grid_of_square_tower`, `GlobalTheory.SqTower.TopGridExists.square_tower_grid_exists`, `GlobalTheory.T.theta_square_norm_comparison`, `GlobalTheory.SqCompare.theta_square_comparison`, `GlobalTheory.T.exists_tied_theta_pair`, `GlobalTheory.GridFrameExistence.exists_tied_pair`, `GlobalTheory.GridFrameExistence.exists_tied_pair_of_standing_hypotheses`, `GlobalTheory.GridFrameExistence.tied_pair_square_relation`, `GlobalTheory.T.theta_real_places_separation`, `GlobalTheory.RealSep.realPlace_theta_matching`, `GlobalTheory.RealSep.exists_scalar_of_realStandingData`, `GlobalTheory.T.regConst_eq_away_unit_mul_factor`, `GlobalTheory.ThetaRegularizationComparison.regulator_constant_eq`, `GlobalTheory.T.thetaFlip_involutive_correspondence`, `GlobalTheory.TopFlip.exists_move`.
   - STATEMENT-READ: `GlobalTheory.RealSep.exists_nullSpace_realPlace`, `GlobalTheory.T.bigRoute_kernel_integrableOn_unitary_quotient`, `GlobalTheory.T.theta_parameter_dictionary_bijective`, `GlobalTheory.T.unitVacuum_eq_smul_arrowVacua_product`.
3. Four bottom transports (item 3 of Pass 2 Ledger): kind (4) — closed by new lemma `res:P6.S7.R06.L5`.
   - PROOF-READ: `GlobalTheory.T.definiteBottom_stage_transport_same_constants`, `GlobalTheory.TriMove.transport_bottom`, `GlobalTheory.T.definiteBottom_lattice_change_constants_awayUnit`, `GlobalTheory.SqTower.bottom_lattices`, `GlobalTheory.T.moved_vacua_scalar_multiples_reference_tuple`, `GlobalTheory.BotScal.moved_vacua_scal`, `GlobalTheory.T.definiteBottom_framesChange_stageZero`, `GlobalTheory.BottomFrames.frames_change`, `GlobalTheory.T.definiteBottom_tower_constants_differ_by_factor`, `GlobalTheory.SqTower.bottom_const_normal` (including `ker_eq`, `ker'_eq`).
   - STATEMENT-READ: `GlobalTheory.T.exists_isometry_posDef_hermitian_same_rank`, `GlobalTheory.T.isConst_seesawTriple_transport_isometries`, `GlobalTheory.FinPl.BasePoint.exists_base`, `GlobalTheory.T.exists_unitaryStabilizer_transition_selfDualFrames`, `GlobalTheory.T.standardThetaPair_first_frameChange_unitTranslate`, `GlobalTheory.T.standardThetaPair_second_frameChange_unitTranslate`.

### DELEGATED TO THE FORMALIZATION (third closing pass)
Every new `\LeanRef` pointer added in Pass 3 (declaration; evidence; why routine / role):
- `GlobalTheory.SqTop.fieldDat`, `GlobalTheory.FunObj.SqNum.Model.isValChar_nu`; PROOF-READ; editorial pointers in `res:P6.S7.R01.rem`.
- `GlobalTheory.BotIntertw.bottom_stratum_intertwining`, `GlobalTheory.T.exists_bottom_stratum_intertwiner`, `GlobalTheory.T.standard_module_bottom_datum_exists`, `GlobalTheory.ReadMatch.bottom_layer_parameters_match`, `GlobalTheory.StdRead.exists_const`, `GlobalTheory.StdRead.reads_std`, `GlobalTheory.StdExpand.conj_stdFst_eq_sum`, `GlobalTheory.T.normalisedVacua_ratio_algebraicUnit_everyPrime`; PROOF-READ; arguments printed in `res:P6.S7.R05.L4`, pointers name formal sources.
- `GlobalTheory.T.adelicVacuum_standardLattices_readsTheta`, `GlobalTheory.T.schrodingerModel_complexConjugate_negForm`, `GlobalTheory.T.unitDetCharacter_integralFrame_pow_eq_one`, `GlobalTheory.T.idealIndicator_reads_norm_pow_mul_intertwinedVacuum`, `GlobalTheory.T.cosetIndicator_reads_as_translate_curveTheta`, `GlobalTheory.T.integral_action_unit_character_eigen`, `GlobalTheory.T.weilAction_integralPoint_cosetVector_eq`; STATEMENT-READ; routine matrix-model reading, conjugation of place model, determinant root-of-unity check, and Heisenberg translate evaluations in `res:P6.S7.R05.L4`.
- `GlobalTheory.BotSmallDict.{bottomKernel_eq_classSum_term, vac_const, vac_read, reads_datum, stdSnd_eq_sum, ker'_eq}`; PROOF-READ; arguments printed in `res:P6.S7.R05.L5`.
- `GlobalTheory.T.level_indicator_reads_norm_power_unit_vector`, `GlobalTheory.T.conjIdealIndicator_unitBlockTranslate_reads_weilOperator`; STATEMENT-READ (latter proof-read as `BotSmallTransl.reads_transl`); routine place-model reading of indicator and block translate in `res:P6.S7.R05.L5`.
- `GlobalTheory.SquareLM.{twisted_square_local_matching, productForm}`, `GlobalTheory.RealQuot.twist_quotient_isReal`, `GlobalTheory.TripleRead.triple_exists_matching`, `GlobalTheory.dixmier_commutant_scalar`; PROOF-READ; arguments printed in `res:P6.S7.R05.L6`.
- `GlobalTheory.T.weilRepresentation_square_comm`, `GlobalTheory.T.exists_darboux_coordinates_triple`, `GlobalTheory.T.exists_matching_triple_for_theta_lift`, `GlobalTheory.T.orientedPair_fockMaps_lie_equivariant`, `GlobalTheory.T.exists_stable_complement_of_irreducible_span_intertwiners`, `GlobalTheory.T.simple_quotients_iso_of_intertwined_semisimple`; STATEMENT-READ; standard Weil/Darboux dictionary transport and module-theoretic semisimplicity bookkeeping in `res:P6.S7.R05.L6`.
- `GlobalTheory.SquareAgree.{twisted_theta_integrals_agree, CoinvPass.coinv_passage}`, `GlobalTheory.T.{vanishing_of_definite_small_irreducible, theta_lift_vanishes_of_irreducible_defect}`; PROOF-READ; arguments printed in `res:P6.S7.R05.L7`.
- `GlobalTheory.T.exists_placewise_seesaw_triple_over_hermitian`, `GlobalTheory.T.twisted_theta_kernels_agree_up_to_scalar` (proof-read as `theta_kernels_agree_up_to_scalar`), `GlobalTheory.T.theta_integral_moderate_growth_of_bounded_kernel`, `GlobalTheory.DefiniteSmallIrred.definite_small_irreducible_lie_derivative`, `GlobalTheory.T.oneParamSubgroup_fockOrbit_finiteDimensional`; STATEMENT-READ / PROOF-READ; placewise dictionary construction, moderate-growth integration bound, and differentiation under the compact integral / finite-dimensional compact orbit in `res:P6.S7.R05.L7`.
- `GlobalTheory.T.{theta_bottom_finite_place_matching, theta_finiteData_match_each_stage, theta_stage_nonzero_at_finite_places, finite_place_theta_matching, theta_bottomLevel_uniqueness, theta_stage_unique}`, `GlobalTheory.BotMatch.{bottom_matching_of_triangle, local_pair}`; PROOF-READ (except `theta_stage_unique` STATEMENT-READ, parallel to proof-read `theta_bottomLevel_uniqueness`); arguments printed in `res:P6.S7.R05.L8`.
- `GlobalTheory.RealQuotBot.real_quotient_invariants_equiv`, `GlobalTheory.T.definiteBottomTriple_weight_natural` (proof-read as `WeightNat.weight_nat`), `GlobalTheory.T.columnSubstitution_unitary_of_kills_lieCoinvariants`, `GlobalTheory.T.definite_bottom_row_transport_contragredient`; PROOF-READ / STATEMENT-READ; Lie-to-group integration on compact unitary groups in `res:P6.S7.R05.L9`.
- `GlobalTheory.SchurQuot.{quot_minor_eq_const_smul_compl, exists_const_of_equivariant}`, `GlobalTheory.T.bottom_degree_match_real_quotient`, `GlobalTheory.MinorFrame.inv_le_span_prodMinors`, `GlobalTheory.PluckerStar.exists_star`, `GlobalTheory.T.exists_complementaryMinor_map_realPlaces`, `GlobalTheory.T.fockDetCharInvariants_rowSubstitution_irreducible`; PROOF-READ; arguments printed in `res:P6.S7.R05.L10`.
- `GlobalTheory.T.fockPairing_linearSubstitution_adjoint`, `GlobalTheory.T.cauchyBinet_columnFrame_prodDetPow_eq_sum`, `GlobalTheory.T.exists_detCharInvariant_same_value_twisted`; STATEMENT-READ; elementary linear algebra (Fock adjoint, Cauchy--Binet, Haar averaging on compact $\prod\U(\mathsf a)$) in `res:P6.S7.R05.L10`.
- `GlobalTheory.StageConv.theta_stage_converges`, `GlobalTheory.StageKer.theta_stage_kernel_eq`, `GlobalTheory.StageLift.theta_stage_lift_exists`, `GlobalTheory.T.{smallStage_thetaIntegral_nonzero_case, smallStage_thetaIntegral_large_rank_case, definite_theta_lift_ne_zero, fock_model_admissible_polynomial_exists}`, `GlobalTheory.ConvThetaNe.convergent_theta_integral_ne_zero`; PROOF-READ; arguments printed in `res:P6.S7.R06.L2`.
- `GlobalTheory.T.{towerStage_thetaDictionary_exists, towerStage_seesawDictionary_framesSignatures, twisted_theta_integral_converges, triple_weil_transfer_matching, thetaIntegrals_agree_of_convergence, integrableOn_thetaKernel_definiteSeesawStage, polynomialFock_dense_archimedeanSchwartz, pure_theta_integral_continuous_orthogonal, thetaKernel_integrableOn_fundamentalDomain, thetaIntegral_factors_through_kType}`, `GlobalTheory.GoodFock.killed_capelli`, `GlobalTheory.ConvThetaNe.hasDerivAt_large_parameter_theta_integral`; STATEMENT-READ; routine stage-dictionary unfolding, Weil/Siegel-set integrability, Schwartz density, continuity on compact quotients, and differentiation under a convergent integral in `res:P6.S7.R06.L2`.
- `GlobalTheory.T.{exists_realEmbeddings_sharedBase_towerStage, exists_good_geometry_over_carried_frames, pivot_reduction_divisibility, divisibility_along_quadratic_tower, tower_stage_successor_coefficients_alt}`, `GlobalTheory.SqStepBig.{quadratic_tower_large_step_stage_dictionary, theta_tower_step_pair_real_part}`, `GlobalTheory.StageGeo.geometric_stage_constant_ratio`, `GlobalTheory.ReBase.rebase_ratio_real_part`, `GlobalTheory.HermitianSkewAdaptation.const_pair_alt`; PROOF-READ (except `tower_stage_successor_coefficients_alt` STATEMENT-READ, assembly of `const_pair_alt` and `tower_stage_fit_factor_alt`); arguments printed in `res:P6.S7.R06.L3`.
- `GlobalTheory.T.cartan_involution_systems_conj_archimedean_unitary`, `GlobalTheory.T.skewHermitian_cartanInvolutionSystems_conjugate_archimedean`; STATEMENT-READ; classical conjugacy of Cartan involutions on real unitary groups in `res:P6.S7.R06.L3`.
- `GlobalTheory.SqTower.TopGridExists.square_tower_grid_exists`, `GlobalTheory.SqCompare.theta_square_comparison`, `GlobalTheory.GridFrameExistence.tied_pair_square_relation`, `GlobalTheory.T.{exists_tied_theta_pair, theta_real_places_separation, thetaFlip_involutive_correspondence}`, `GlobalTheory.RealSep.exists_scalar_of_realStandingData`, `GlobalTheory.TopFlip.exists_move`, `GlobalTheory.ThetaRegularizationComparison.regulator_constant_eq`; PROOF-READ; arguments printed in `res:P6.S7.R06.L4`.
- `GlobalTheory.RealSep.exists_nullSpace_realPlace`, `GlobalTheory.T.{bigRoute_kernel_integrableOn_unitary_quotient, theta_parameter_dictionary_bijective, unitVacuum_eq_smul_arrowVacua_product}`; STATEMENT-READ; routine big-route integrability, frame-change polynomial bijection, and vacuum uniqueness in `res:P6.S7.R06.L4`.
- `GlobalTheory.TriMove.transport_bottom`, `GlobalTheory.SqTower.{bottom_lattices, bottom_const_normal}`, `GlobalTheory.BotScal.moved_vacua_scal`, `GlobalTheory.BottomFrames.frames_change`; PROOF-READ; arguments printed in `res:P6.S7.R06.L5`.
- `GlobalTheory.T.{exists_isometry_posDef_hermitian_same_rank, isConst_seesawTriple_transport_isometries, exists_unitaryStabilizer_transition_selfDualFrames, standardThetaPair_first_frameChange_unitTranslate, standardThetaPair_second_frameChange_unitTranslate}`, `GlobalTheory.FinPl.BasePoint.exists_base`; STATEMENT-READ; positive definite isometry existence, isometry transport of triangle axioms, transitivity on self-dual lattices, and local frame-change transitions in `res:P6.S7.R06.L5`.
- `GlobalTheory.BotFormula.{rallis_bottom_formula_large_rank, rallis_bottom_formula_small_rank}`, `GlobalTheory.StageFactor.theta_tower_stage_norm_factorization`, `GlobalTheory.SqStep.theta_tower_norm_step_small_rank`, `GlobalTheory.SqStepBig.theta_tower_norm_step_large_rank`, `GlobalTheory.SqTower.theta_tower_top_stage_norm_eq`, `GlobalTheory.T.witt_tower_constant_ratio_eq_bottom`; PROOF-READ by writer/referee; named as formal sources in the closing non-Ledger remarks `res:P6.S7.R05.ledger` and `res:P6.S7.R06.ledger`.


## REFEREE 3

Independent blind-unfolding referee pass on Pass 3 closure of `P6_S7_a.tex` (6 Dec 2026). Private blind unfolding notes written strictly before reading `P6_S7_a.tex`, `P6_S7_a.closure.md`, or `P6_S7_a.evidence.md` at `E:/Riemann Hypothesis/paper/tex/build/scratch_ref3_P6_S7_a/blind_lean_notes.md`. Full report written at `E:/Riemann Hypothesis/paper/tex/reviews/closure/P6_S7_a.referee3.md`.

### Summary of findings (before repair) and repairs applied
- **Mechanical integrity check** (`diff_changed_labels.py P6_S7_a`): 0 deleted non-Ledger labels, 0 lost `\Origin`/`\Lean` lines, Ledger remarks `2 -> 0` (labels `res:P6.S7.R05.ledger` and `res:P6.S7.R06.ledger` preserved on ordinary remarks); 18 audit items (14 numbered results with `\Lean` lines + 4 remarks without `\Lean` lines).
- **Statement audit (18 items)**: 16 `EXACT`, 1 `DEVIATION`, 1 `WRONG`, 0 `NOT CHECKED`:
  - `res:P6.S7.R05.L8` (`DEVIATION` -> repaired): symbol clash in `(b)`, where $p$ denoted both the matching-datum linear map from `(a)` and the stage index $(p,q)$. Renamed stage indices in `(b)` and Steps 1–2 of the proof to $(a_0,b_0)$ (matching Lean `finite_place_theta_matching`).
  - `res:P6.S7.R06.L3` (`WRONG` -> repaired): (i) umbrella sentence bound $p,q,X$ while `(c)` rebound $X$ to stages $(p,q+1)$ and $(p+1,0)$; (ii) `(a)` and `(b)` omitted the `EmbCM Bs` clause of `SqStepBig.Fit` ($\varphi_\rho=\overline{\iota_\rho}$); (iii) `(c)` used circular forward references to Step 1 of `res:P6.S7.R06`(b)/(c) instead of stating the lattice-adapted hyperbolic-plane splitting predicate (`SqStepK.PlaneSplit`) and the $(p+1,0)$ adapted splitting of $(V_0,W_0)$, and omitted $\rk\mathsf A=\rk\mathsf A'+2e$ in the $(p+1,0)$ clause. Moved $p,q,X$ into `(a)` and `(b)`, stated $\varphi_\rho=\overline{\iota_\rho}$ and $\rk\mathsf A+\rk\mathsf A'<m_\alpha(w)-m_\beta(w)$ explicitly, and split `(c)` into self-contained `(c1)` and `(c2)` (avoiding record-dot notation in printed statements); updated Step 2 of `res:P6.S7.R06`(b),(c) to cite `(c1)` and `(c2)`.
- **Proof review (0 blockers, 4 majors, 4 minors — all repaired in place)**:
  - **Major 1 (`res:P6.S7.R05.L10` Step 1)**: swapped slots in the Fock inner product $\langle\cdot,\cdot\rangle_{\rm F}$ (copied Lean `Formalism.L2.DIV.fockS`, which is conjugate-linear in the 1st slot, against `(N5)`, which is linear in the 1st slot and conjugate-linear in the 2nd). Repaired to $c_{\rm F}P(x_0)=\langle P(x_0\,\cdot),D\rangle_{\rm F}=\langle P,D(x_0^*\,\cdot)\rangle_{\rm F}=\sum_\Sigma\langle P,\Delta_\Sigma\rangle_{\rm F}\,\Delta_\Sigma(x_0)$.
  - **Major 2 (`res:P6.S7.R06.L3`(b) Step 2)**: falsely claimed $\Gamma$ and $\Gamma_2=\mathrm{reG}(\Gamma,V,V',Z)$ differ only in archimedean Cartan involutions and real matching maps, whereas `GlobalTheory.ThK.reS` changes both archimedean Cartan involutions `θ` and local split bases `bas` at $v\in B.P$, and the finite-adelic transition idele $k_0=\mathrm{kapId}$ comes from the finite basis change (`ReBase.rebase_finite_scalar`, ramified zeta-integral criterion `res:P4.S6.R06`). Rewrote Step 2 to present both the finite basis change (`ReBase.rebase_finite_scalar`) and the archimedean Cartan conjugation (`ReBase.real_maps_transport`, `ReBase.real_maps_unique`, `ReBase.rebase_constants_agree`), and updated `(c)` proof for `(c1)`/`(c2)`.
  - **Major 3 (`res:P6.S7.R06.L4`(b) Step 3)**: compressed `T.thetaFlip_involutive_correspondence` (`dom=289`) into a summary sentence omitting `TopFlip.zeta_std`, `TopFlip.thetaFlip_tuple_match`, `TopFlip.MeasW.exists_ratio`, `TopFlip.MeasLevel.measure_mul_levVol`, and `TopFlipNu.nu_arith`, and loosely describing the measure-scaled relation. Expanded Step 3 with the four explicit finite sub-steps and the exact factorisation of $u(\mathfrak t)/u(\mathfrak t_0)$.
  - **Major 4 (`res:P6.S7.R06.L5`(c))**: inaccurately stated that $c_1(\mathfrak t)=\nu_{\mathfrak t,i,j}(x_{1,\mathfrak t})\beta_{ij}(y_{\mathfrak t})^{-1}$ and $c_2(\mathfrak t)=\nu_{\mathfrak t,i,j}(x_{2,\mathfrak t})\alpha_{\mathfrak t,i,j}(y_{\mathfrak t})^{-1}$ are individually roots of unity in $\sigma_0(\LL)$, whereas `RowTest.CharsIn` only requires `ValuesIn (1/2) σ η` (not `LocIn σ η`) and Lean (`BottomFrames.frames_change`) cancels $\eta^{\rk_{ij}\bmod 2}$ in the ratio $v_2(\mathfrak t)=c_1(\mathfrak t)/c_2(\mathfrak t)=\nu_{\mathfrak t,i,j}(x_{1,\mathfrak t})\nu_{\mathfrak t,i,j}(y_{\mathfrak t})\nu_{\mathfrak t,i,j}(x_{2,\mathfrak t})^{-1}$ before invoking `T.gridSquareCharQuotient_finiteUnitIdele_rootOfUnity`. Repaired `(c)` to match Lean.
  - **Minors (all repaired)**: (1) `res:P6.S7.R05.L4` Step 2: noted $\abs v=1$ from equal $L^2$-norm $N_{\rm vac}(\mathsf a,\mathsf d)$, giving $\overline v=v^{-1}$ everywhere $p$-adic unit; (2) `res:P6.S7.R05.L5` Step 2: fixed typo $\bar{\mathfrak m}\bar{\mathfrak m}^{-1}$ to $\bar{\mathfrak m}$-coset at $0$; (3) preamble before `res:P6.S7.R05.L6` `(T4)`: clarified half-integer `HasInfExp` convention $(z/\abs z)^{2a_\rho}$ in $\vartheta_\rho$; (4) `res:P6.S7.R06`(b) Step 2: fixed index slip `$p_1=p$, $q_1+1=q$` to negative indices $(p,q+1)$ and $(p,q)$ with $V_1=V$.
- **Cross-file reference check**: `P13_S5_b.tex` lines 106 and 153 still refer to `item~(3) of \cref{res:P6.S7.R05.ledger}`, though `res:P6.S7.R05.ledger` is now a single-paragraph non-Ledger remark (recorded in `## REQUESTS TO OTHER FILES` of `P6_S7_a.referee3.md`; `P13_S5_b.tex` not modified).

### Lean declarations independently audited in Referee 3
- **DEFINITION-READ**: `GlobalTheory.SqTop.{GBig, BotSmall, Rec, Qn}`, `GlobalTheory.FunObj.SqNum.IsBottom`, `GlobalTheory.NormSum.Pair`, `GlobalTheory.BotFormula.{IsFinPt, minorF}`, `GlobalTheory.BotMatch.complTup`, `GlobalTheory.SquareSt.{LocalMatching, ThetaIntegralsAgree}`, `GlobalTheory.SquareComm.{IsTriple, IsMatch, finRel, ModInt}`, `GlobalTheory.MinorFrame.{colSub, rowSub, detChar, inv, prodMinors}`, `GlobalTheory.SqTower.{IsStageC, TopGrid, RegConst}`, `GlobalTheory.ConstRatio.Factor`, `GlobalTheory.Square.{StepRatio, IsAwayUnit}`, `GlobalTheory.SqStepBig.{Fit, Over, OverH, OverW, EmbCM}`, `GlobalTheory.SqStep.{chs, BaseFits}`, `GlobalTheory.SqStepK.{IsStepB, PlaneSplit, HasConstR}`, `GlobalTheory.RowTest.{NumbersIn, CharsIn}`, `Formalism.L2.DIV.fockS`, `Formalism.L2.Theta.HasInfExp`, `GlobalTheory.ThK.{reS, reG}`, `GlobalTheory.IndefiniteRowSideFullHecke.UnitCharTriangle.{Tri, Rig}`, `GlobalTheory.IndefiniteRowSideFullHecke.WeilTensorModels.{Base, Geo, Chars, Spc, Plane, IsMatched, IsConst, Coinv, StepBeta, StepAlpha}`.
- **PROOF-READ**: `GlobalTheory.ReadMatch.bottom_layer_parameters_match`, `GlobalTheory.StdExpand.conj_stdFst_eq_sum`, `GlobalTheory.BotSmallDict.{bottomKernel_eq_classSum_term, stdSnd_eq_sum}`, `GlobalTheory.BotFormula.{rallis_bottom_formula_large_rank, rallis_bottom_formula_small_rank}`, `GlobalTheory.BotMatch.theta_bottom_minor_match`, `GlobalTheory.RealQuot.twist_quotient_isReal`, `GlobalTheory.SquareLM.productForm`, `GlobalTheory.SquareAgree.CoinvPass.coinv_passage`, `GlobalTheory.MinorFrame.inv_le_span_prodMinors`, `GlobalTheory.PluckerStar.exists_star`, `GlobalTheory.MinorFrame.RowIrr.inv_irreducible`, `GlobalTheory.StageKer.theta_stage_kernel_eq`, `GlobalTheory.StageLift.theta_stage_lift_exists`, `GlobalTheory.StageSmall.theta_stage_of_small_rank`, `GlobalTheory.GoodFock.{killed_capelli, exists_admissible_fock_polynomial}`, `GlobalTheory.ConvThetaNe.convergent_theta_integral_ne_zero`, `GlobalTheory.T.exists_realEmbeddings_sharedBase_towerStage`, `GlobalTheory.T.adaptedHyperbolicPlane_rescale_rebasis`, `GlobalTheory.ReBase.{rebase_finite_scalar, rebase_constants_agree}`, `GlobalTheory.HermitianSkewAdaptation.{tower_stage_successor_relation_alt, const_pair_alt}`, `GlobalTheory.SqStepBig.{theta_tower_step_pair_real_part, theta_tower_step_norm_identity}`, `GlobalTheory.GridFrameExistence.tied_pair_square_relation`, `GlobalTheory.RealSep.exists_scalar_of_realStandingData`, `GlobalTheory.T.thetaFlip_involutive_correspondence`, `GlobalTheory.TopFlip.{exists_move, zeta_std, thetaFlip_tuple_match, MeasW.exists_ratio, MeasLevel.measure_mul_levVol}`, `GlobalTheory.TopFlipNu.nu_arith`, `GlobalTheory.BottomFrames.frames_change`, `GlobalTheory.T.gridSquareCharQuotient_finiteUnitIdele_rootOfUnity`, `GlobalTheory.FockPos.norm_embedding_xi0_eq`, `GlobalTheory.SqTop.fieldDat`, `GlobalTheory.FunObj.SqNum.Model.isValChar_nu`.
- **STATEMENT-READ**: all 101 `\Lean`-line declarations across the 14 numbered results and all 250 unique `\LeanRef` declarations verified present in the Lean DB (0 missing).

### Build after Referee 3 repair
- `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P6_S7_a.tex" --name P6_S7_a_g`: OK, `pages=61`, `0` undefined control sequences, `0` multiply defined labels, `0` overfull boxes > 10pt (max 9pt), `0` `Missing character` lines in `main.log`, `0` non-ASCII characters in `P6_S7_a.tex`, `786/786` CRLF lines preserved, `250/250` unique `\LeanRef`s verified in Lean DB, `69/69` unique `\cref` targets valid, `0` Ledger remarks remaining.


## STAGE C (NEEDS_WRITER)

Stage C editorial backlog pass on `P6_S7_a.tex` (7 Dec 2026). Full report with verbatim `rhq.py` excerpts written at `E:/Riemann Hypothesis/paper/tex/reviews/editorial/P6_S7_a.stageC.md`. Backup before edits: `E:/Riemann Hypothesis/paper/tex/build/scratch_stageC_P6_S7_a/P6_S7_a.before_stageC.tex`.

### Assigned rows from `NEEDS_WRITER.md`
- **Line 65 (`[ED6_c]`, from `P13_S5_a` p1)** — "print level-character and grid clauses; grid-form field-data lemma" -> **`WRITTEN`**:
  - `GlobalTheory.ChiGrid.Places` (including `levelPlace_ne_basePlace`) and `GlobalTheory.ChiGrid.Chars` were already unfolded in `res:P6.S6.R08.D1`~(a),~(b) (`P6_S6_a.tex`); `Formalism.IndefR.Links.LevCh`, `LevCh.Is` (all 19 clauses, including `Q_pl` = `IsTwistPlaces` with prime residue norm $Nw\notin w^2$ distinct from $g_0,g_1$ and non-conjugacy, and `Q_ram`) were unfolded in Pass 3 in `res:P6.S6.R08.D2`~(a),~(e) (`P6_S6_a.tex`, over `CharFrame` in `res:P4.S3.R11d`~(a)); and `GlobalTheory.SqTop.FieldDat`/`fieldDat` was proved unconditionally with thresholds $0,0,0$ in Pass 3 as `res:P13.S5.R05.L22` (`P13_S5_a.tex`, audited `EXACT` in `P13_S5_a.referee3.md`; Pass 1/Pass 2 request withdrawn in `P13_S5_a.closure.md`).
  - Added numbered lemma **`res:P6.S7.R01.L1`** (`[Conductor exponents and valuation-character properties of the base grid characters]`, `\Origin{F}`, first Lean root `GlobalTheory.FunObj.SqNum.Model.isValChar_nu`) proving $v_0\notin S_1$, $\operatorname{ord}_v(\mathfrak f_G)$, shifted grid exponents $\kappa^{(s)}_{c_{\rm g},\rho}(i,j)>0$ for $0\le s\le\mathrm{hr}_{ij}$, conductor exponents of $\theta\chi_l^{-1}$, and valuation-character properties of $\nu_{\mathfrak t_0,i,j}\xi$ and in particular $\nu_{\mathfrak t_0,i,j}$, $\nu_{\mathfrak t_0,i,j}\delta$, $\nu_{\mathfrak t_0,i,j}\delta'$.
  - Completed non-statement paragraphs `(N2)` (defining `level \le h`, `tame`, `conductor exponent h`) and `(N3)` (printing `Q_pl`, `Q_ram`, unramifiedness of $\mu_j$ off $\{g_0,g_1\}$, `levelPlace_ne_basePlace`, the `wild` clause of `(G1)`, and the base conductor ideal $\mathfrak f_G=\prod_{v\in S_0}v^{c_v}$, with `\cref` pointers to `res:P6.S6.R08.D2`~(a),~(e), `res:P6.S6.R08.D1`~(a),~(b),~(c), `res:P4.S3.R11d`~(a), and `res:P6.S7.R01.L1`~(a)).
  - Updated Step 3 of `res:P6.S7.R01` (preserving `(i)`–`(v)` labels cited by `P13_S5_a.tex`) to cite `res:P6.S7.R01.L1`, and updated `res:P6.S7.R01.rem` to cite both `res:P13.S5.R05.L22` and `res:P6.S7.R01.L1`.
- **Line 66 (`[ED6_c]`, from `P13_S5_a` p2)** — "same as p1" -> **`WRITTEN`** (same resolution as line 65).

### Lean declarations read (`rhq.py sig`/`src`/`file`)
- **DEFINITION-READ**: `GlobalTheory.SqTop.{FieldDat, Rec, GBig}`, `GlobalTheory.IndefiniteRowSideFullHecke.ClassZetaValuationBounds.{IsFieldData, IsIntLattice}`, `GlobalTheory.CMVal.{IsBaseCond, IsValChar, OF, TrivOnF, HasInf, HasInfRatio, ExpAt}`, `GlobalTheory.ChiGrid.{Places, Chars, GridData, S1, cen}`, `GlobalTheory.FunObj.SqNum.{kap, condF, condExp, nuH, delOf, halfRank}`, `Formalism.IndefR.Links.{LevCh, LevCh.Is}`, `Formalism.IndefR.Lev.{IsTwistPlaces, IsConjPl}`, `Formalism.L2.Host.{CharFrame, IsMu0, IsDelta, IsEtaT}`, `Formalism.L2.Host.HChar.{LevelLe, TameAt, UnrAt, OrderDvd}`, `Formalism.BasicNotions.{Host, D7, HCParam}`, `Formalism.HC.HostRaw.F`.
- **PROOF-READ**: `GlobalTheory.SqTop.{fieldDat, lNe_square, lNe_of_functionalEquation}`, `GlobalTheory.ChiGrid.Chars.basePlace_not_mem_chiGridBadPlaces`, `GlobalTheory.FunObj.SqNum.Model.{e_add_v, gap_le, kap_add, expIn_condF, expAt_div, isValChar_twist, isValChar_nu}`, `GlobalTheory.TypeValues.inf_eq_one`, `GlobalTheory.ChrEqUnique.isUnitary_of_chrEq`.
- **STATEMENT-READ**: `GlobalTheory.SqTop.Model.rec_iff`, `Formalism.HC.HostAx.isCMField_hostE`.

### Build & integrity
- `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P6_S7_a.tex" --name P6_S7_a_stC`: OK, `pages=63`, `0` undefined control sequences, `0` multiply defined labels, `0` overfull boxes > 10pt (max 9pt), `0` `Missing character:` lines in `main.log`, `0` non-ASCII characters in `P6_S7_a.tex`, `808/808` CRLF lines preserved, `73/73` unique `\cref` targets valid, `0` deleted labels, `1` added label (`res:P6.S7.R01.L1`), `0` lost `\Origin`/`\Lean` lines, `0` Ledger remarks remaining (`ledger_delta = 0`).


## STAGE C REFEREE

Independent blind-unfolding referee pass (Rule 6) on the Stage C edits to `P6_S7_a.tex` (7 Dec 2026). Private blind unfolding notes written strictly prior to reading `P6_S7_a.tex`, `P6_S7_a.stageC.md`, or the Stage C section above, at `E:/Riemann Hypothesis/paper/tex/build/scratch_ref_stageC_P6_S7_a/blind_lean_notes.md`. Full report with verbatim `rhq.py` evidence at `E:/Riemann Hypothesis/paper/tex/reviews/editorial/P6_S7_a.stageC_ref.md`.

- **Integrity check** (`before_stageC/P6_S7_a.tex` vs current `P6_S7_a.tex`): `0` deleted non-Ledger labels (`0` deleted total; `1` added label `res:P6.S7.R01.L1`), `0` lost `\Origin`/`\Lean` lines (`23 -> 24`), `0` Ledger remarks before and after.
- **Statement audit (pre-repair, 2 items):** `1` `EXACT`, `1` `DEVIATION`, `0` `WRONG`, `0` `NOT CHECKED`, `1` statement corrected in place:
  - `res:P6.S7.R01.L1` (`DEVIATION` -> repaired): all hypotheses, quantifiers, totality conventions, indices, conjugate CM type $\Phi=\overline{(\iota_\rho)}$, factor of $2$ in `CMVal.HasInf`, and conclusions match Lean (`isValChar_nu`, `isValChar_twist`, `expAt_div`, `expIn_condF`, `kap_add`, `gap_le`, `e_add_v`, `Chars.basePlace_not_mem_chiGridBadPlaces`, `kap`, `condF`, `condExp`, `CMVal.IsValChar`, `TypeValues.inf_eq_one`). Repaired two minor statement slips: (1) inverted `in particular` connective in (b) (`\kappa \ge \mathfrak g+1 > \mathrm{hr}_{ij}` now stated before `and hence \kappa^{(s)} > 0` and `\kappa^{(s)} + s = \kappa`); (2) pre-binding of $\chi$ inside the $\xi$-quantifier in (d) (moved specialization to $\xi \in \{1,\delta,\delta'\}$ to the closing sentence).
  - `res:P6.S7.R01.rem` (`EXACT`): all claims verified verbatim against Lean (`FieldDat`, `fieldDat`, `lNe_of_functionalEquation`, `isValChar_nu`, `HeckeFunctionalEquationAbs`, `completedLBoundedInStrips`, `exists_heckeL`, `IsHeckeL.ne_zero_nat`, `IsFieldData`) and against `res:P13.S5.R05.L22` and `res:P6.S7.R01.L1`.
- **Proof review:** `0` blockers, `0` majors, `3` minors (all repaired in place): (1) clarified `\LeanRef{...gap_le}` in proof (b) to note Lean's `gap_le` records `\ge \mathfrak g`; (2) justified that $\Phi$ is a CM type of $E$ in proof (d) via `res:P2.S1.R05`~(e) (`GlobalTheory.SqTop.FieldDatPf.isCMType_cmPhi`) to match the preamble of `res:P13.S5.R05.D2`~(c); (3) listed all four hypotheses explicitly for $\xi = 1$ in proof (d). Also verified `(N2)`, `(N3)`, and Step 3 of `res:P6.S7.R01`.
- **Lean declarations independently audited (`rhq.py sig`/`src`/`file`):**
  - **DEFINITION-READ (field-by-field):** `Formalism.BasicNotions.{D7, Ranks, HCParam, Host, Rows.Data}`, `Formalism.HC.{Frame, HostRaw, HostDer, HostAx}`, `Formalism.L2.Host.{hcharSub, HChar, CharFrame, IsMu0, IsDelta, IsEtaT, IsChiPsi, PiBar, Omg, OverP, embPsi, embTau, eExp, HChar.LevelLe, HChar.UnrAt, HChar.TameAt, HChar.IsUnitary, HChar.OrderDvd, HChar.HasInf, HChar.HasInfQ, HChar.TrivOn}`, `Formalism.IndefR.Links.{LevCh, LevCh.Is}`, `Formalism.IndefR.Lev.{IsTwistPlaces, IsConjPl}`, `Formalism.L2.DIV.primesOf`, `GlobalTheory.ChiGrid.{Consts, Places, Chars, Vertices, GridData, S1, sLen, nRk, bigN, rankV, cloudLen, GapBound, gap, cen, num}`, `GlobalTheory.SignedHC.{GridData, GridData.a, GridData.mid, GridData.extend, GridData.ofHCParam}`, `GlobalTheory.CMVal.{IsCMType, Over, expIn, ExpAt, HasInfRatio, HasInf, TrivOnF, OF, IsValChar}`, `GlobalTheory.FunObj.SqNum.{halfRank, cmPhi, kap, condExp, condF, delOf, nuH}`, `GlobalTheory.SqTop.{FieldDat, LNe}`, `GlobalTheory.IndefiniteRowSideFullHecke.ClassZetaValuationBounds.IsFieldData`, `GlobalTheory.Published.HeckeFunctionalEquationAbs`.
  - **PROOF-READ:** `GlobalTheory.FunObj.SqNum.Model.{e_add_v, gap_le, kap_add, expIn_condF, expAt_div, isValChar_twist, isValChar_nu}`, `GlobalTheory.ChiGrid.Chars.basePlace_not_mem_chiGridBadPlaces`, `GlobalTheory.ChiGrid.{isLeast_gap, S1_mem_OmF, odd_sLen}`, `GlobalTheory.TypeValues.inf_eq_one`, `Formalism.L2.Host.HChar.isUnitary_of_order`, `GlobalTheory.ChrEqUnique.isUnitary_of_chrEq`, `GlobalTheory.SignedHC.GridData.ofHCParam_spec`, `GlobalTheory.SqTop.{fieldDat, lNe_of_functionalEquation}`, `GlobalTheory.SqTop.FieldDatPf.isCMType_cmPhi`, `GlobalTheory.HeckeStrip.completedLBoundedInStrips`, `GlobalTheory.LValNe.{exists_heckeL, heckeL_ne_zero_int}`, `GlobalTheory.CMVal.{IsHeckeL.ne_zero_nat, heckeL_ne_zero_nat}`.
- **Build (`P6_S7_a_stCref`):** `OK`, `pages=63`, `0` undefined control sequences, `0` multiply defined labels, `0` overfull boxes > 10pt (max `9pt`), `0` `Missing character:` lines in `main.log`, `0` non-ASCII bytes in `P6_S7_a.tex`, `808/808` CRLF lines preserved, `73/73` unique `\cref` targets valid, `11/11` unique `\LeanRef` targets in lines 115–170 verified in Lean DB.


## REFEREE 4

Independent referee of the third closing pass (9 Dec 2026). Report: `E:/Riemann Hypothesis/paper/tex/reviews/closure/P6_S7_a.referee4.md`. Scratch: `E:/Riemann Hypothesis/paper/tex/build/scratch_ref4_P6_S7_a/` (`leanrefs.py`, `blockdiff.py`, `check_refs.py`). Build `P6_S7_a_ref4`: OK, 67 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt; 0 non-ASCII bytes; 818 CRLF, 0 bare LF; all `\cref` targets in the file or the label index; all 276 printed Lean names exist.

### Findings and declarations read

- **res:P6.S7.R01.L1** (EXACT; SOUND). STATEMENT-READ: `GlobalTheory.FunObj.SqNum.Model.{isValChar_nu, isValChar_twist, expAt_div, expIn_condF, kap_add, gap_le, e_add_v}`, `GlobalTheory.ChiGrid.Chars.basePlace_not_mem_chiGridBadPlaces`, `GlobalTheory.CMVal.{IsValChar, HasInf, HasInfRatio, ExpAt, expIn}`, `GlobalTheory.FunObj.SqNum.{kap, condF, condExp, halfRank, nuH, cmPhi}`, `GlobalTheory.ChiGrid.Places.S0`, `GlobalTheory.TypeValues.inf_eq_one`. PROOF-READ: `isValChar_twist`, `isValChar_nu`. No change.
- **res:P6.S7.R01**, **res:P6.S7.R01.rem** (EXACT; SOUND). STATEMENT-READ: `GlobalTheory.SqTop.{FieldDat, fieldDat}` (PROOF-READ `fieldDat`), `res:P13.S5.R05.L22` read. No change.
- **res:P6.S7.R05.L4** (EXACT; SOUND). STATEMENT-READ: `GlobalTheory.T.theta_parameters_match`, `GlobalTheory.SqTop.{Qn, modT, GBig, BotSmall}`. PROOF-READ: `GlobalTheory.ReadMatch.bottom_layer_parameters_match`, `GlobalTheory.StdRead.{standard_module_bottom_datum, reads_std}`; sizes of `exists_bottom_stratum_intertwiner` (8), `standard_module_bottom_datum_exists` (220), `conj_stdFst_eq_sum` (54), `integral_action_unit_character_eigen` (27). No change.
- **res:P6.S7.R05.L5** (EXACT; SOUND). STATEMENT-READ: `GlobalTheory.T.smallStage_bottomKernel_eq_term`, `GlobalTheory.NormSum.Pair.term`. PROOF-READ: `GlobalTheory.BotSmallDict.bottomKernel_eq_classSum_term`. No change.
- **res:P6.S7.R05.L2**, **res:P6.S7.R05.L2.rem** (SOUND; EXACT). STATEMENT-READ: `GlobalTheory.T.weil_datum_finite_part_moves_vacuum_as_theta_model`. Diff against 2 Dec: only citations of L4, L5. No change.
- **res:P6.S7.R05.L6** (EXACT; OPEN, blocker for (i), major in Step 2 repaired). STATEMENT-READ: `GlobalTheory.SquareSt.LocalMatching`, `GlobalTheory.SquareComm.{IsTriple, IsMatch, IsFinF, fockF}`, `GlobalTheory.WeilParts.{UnramAt, NonSplitAt}`, `Formalism.L2.Theta.HasInfExp`, `GlobalTheory.ChainFr.Fr`, `GlobalTheory.RealQuot.{HoweCond, rad}`. PROOF-READ: `GlobalTheory.SquareLM.twisted_square_local_matching`, `GlobalTheory.TripleRead.triple_exists_matching`, `GlobalTheory.T.exists_matching_triple_for_theta_lift`, `GlobalTheory.RealQuot.SemisimpleSpan.exists_stab_compl` (whole file), `GlobalTheory.T.{exists_stable_complement_of_irreducible_span_intertwiners, simple_quotients_iso_of_intertwined_semisimple, howe_condition_of_fock_coinvariants}`; deps of `GlobalTheory.TripleAssembly.triple_exists_matching`. Changed: Step 2 written out (Howe condition gives rad proper and maximal; semisimplicity by the minimal-module argument; every beta_f kills rad; Schur gives e_0); Step 1 flagged as Ledger item (3a).
- **res:P6.S7.R05.L7** (EXACT; OPEN, blocker). STATEMENT-READ: `GlobalTheory.SquareSt.ThetaIntegralsAgree`, `GlobalTheory.SquareComm.{ModInt, finRel, thetaInt}`, `Formalism.L2.Theta.GfC`, `GlobalTheory.T.{vanishing_of_definite_small_irreducible, theta_lift_vanishes_of_irreducible_defect}`. PROOF-READ: `GlobalTheory.SquareAgree.{twisted_theta_integrals_agree, theta_kernels_agree_up_to_scalar}`, `GlobalTheory.T.exists_placewise_seesaw_triple_over_hermitian`. Changed: Steps 1 and 2 flagged as items (3b), (3c).
- **res:P6.S7.R05.L8** (EXACT; OPEN, blocker). STATEMENT-READ: `GlobalTheory.T.{theta_bottom_finite_place_matching, theta_finiteData_match_each_stage, theta_stage_nonzero_at_finite_places}`. PROOF-READ: `GlobalTheory.T.theta_bottomLevel_uniqueness`, `GlobalTheory.BotUniqT.{bottomLevel_unique_of_triple, bottomLevel_ker_left}`, `GlobalTheory.BotMatch.local_pair`; paths to `GlobalTheory.T.theta_subspace_kernel_maximal`. Changed: Steps 1 and 2 flagged as items (3c), (3d).
- **res:P6.S7.R05.L9** (EXACT; SOUND). STATEMENT-READ: `GlobalTheory.T.real_quotient_bottom_invariants_equiv` (whole statement), `GlobalTheory.MinorFrame.{colSub, rowSub, inv, detChar}`. No change.
- **res:P6.S7.R05.L10** (EXACT; SOUND, minor repaired). STATEMENT-READ: `GlobalTheory.T.bottom_degree_match_real_quotient`. Changed: Step 4 takes z in C^1 not a root of unity and treats the a'-minors of Sigma^c explicitly.
- **res:P6.S7.R05** (SOUND). Diff against 2 Dec read; (a), (b) recomputed. No change.
- **res:P6.S7.R05.ledger** (WRONG -> restored as Ledger). Changed: remark retitled "Ledger" with items (3a)-(3d), entry points and sizes from `rhq.py sql` (dom).
- **res:P6.S7.R06.L2** (EXACT; OPEN, major). STATEMENT-READ: `GlobalTheory.T.{theta_integral_stage_convergent, theta_stage_kernel_characterization, theta_stage_liftable, theta_small_rank_stage_holds}`, `res:A.5.2`, `res:A.6.7`. PROOF-READ: `GlobalTheory.StageSmall.theta_stage_of_small_rank`, `GlobalTheory.DefThetaNZ.exists_algebraic_function_definite_theta_ne_zero`, `GlobalTheory.T.thetaKernel_integrableOn_fundamentalDomain`; STATEMENT-READ `GlobalTheory.T.fock_model_admissible_polynomial_exists`. Changed: (S4) q >= 1 flagged as item (1b); q = 0 pointer tagged with item (3b).
- **res:P6.S7.R06.L3** (EXACT; OPEN, blocker). STATEMENT-READ: `GlobalTheory.T.{exists_realEmbeddings_sharedBase_towerStage, tower_stage_fit_factor_alt, tower_stage_successor_coefficients_alt}`, `GlobalTheory.SqStepBig.{Fit, EmbCM, Over, quadratic_tower_large_step_stage_dictionary, theta_tower_step_pair_real_part}`, `GlobalTheory.ThK.reG`, `GlobalTheory.HermitianSkewAdaptation.cast_rank`. PROOF-READ: `GlobalTheory.HermitianSkewAdaptation.tower_stage_successor_relation_alt`, `GlobalTheory.SqStepBig.theta_tower_step_norm_identity` (lines 76-143). Changed: (b) Steps 1, 2 and (c) flagged as item (1c).
- **res:P6.S7.R06.L4** (EXACT; OPEN, blocker). STATEMENT-READ: `GlobalTheory.T.{theta_square_norm_comparison, exists_grid_of_square_tower}`, `GlobalTheory.SqTower.TopGrid`. PROOF-READ: `GlobalTheory.SqTower.TopGridExists.square_tower_grid_exists` (start); path `T.exists_tied_theta_pair` -> `T.theta_subspace_kernel_maximal`. Changed: (b) Step 1 flagged as item (2a) (resting on (3c)), Step 3 as item (2b).
- **res:P6.S7.R06.L5** (EXACT; SOUND). STATEMENT-READ: the four `GlobalTheory.T.definiteBottom_*` statements, `GlobalTheory.BotScal.moved_vacua_scal`. PROOF-READ: `GlobalTheory.SqTower.bottom_lattices`; deps of `GlobalTheory.TriMove.transport_bottom`. No change.
- **res:P6.S7.R06** (SOUND). Diff against 2 Dec read. No change.
- **res:P6.S7.R06.ledger** (WRONG -> restored as Ledger). Changed: remark retitled "Ledger" with items (1a)-(1c), (2a)-(2b).
