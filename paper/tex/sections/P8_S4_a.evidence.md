# Evidence for P8_S4_a (Part VIII, Section 4, chunk 1 of 7: The archimedean carrier)

Unit, in file order: P8.S4.R12 (theorem, Origin F, Ready D, Split REQUIRED), written as
definitions P8.S4.R12.D1, D2, D3 and lemmas P8.S4.R12.L1 ... L10 before the theorem.
Output: `E:/Riemann Hypothesis/paper/tex/sections/P8_S4_a.tex`.
Build (`build_section.py ... --name P8_S4_a`): OK, 19 pages, 0 undefined control sequences, 2 undefined references
(`res:P8.S4.R07`, `res:P8.S4.R16`, other chunks), 18 overfull boxes > 10pt (max 115pt), all caused by single Lean
names longer than the line (in `\Lean` lines and in inline `\LeanRef` pointers); no display overflows remain.

-------------------------------------------------------------------------------------------------------------------

## Root check and the tracing queue

- First root `Formalism.FourierDecayAlt.P.start_admissible : MA.StartOKD` (CoordinateCommuteRaisingConstant.lean:6160):
  PROOF-READ. Body: `intro P hP D hD l L hL; exact startOK P D hP l L hL` with
  `MAx1.startOK := startAssemble startIsStart lower_left_commute sSScalar sSShift rho_raise` and
  `MAx1.startIsStart := startIsStartAssemble qQHerm qQRTT qQDet`. It is the statement of the unit (printed as
  Theorem res:P8.S4.R12 (a)-(f)).
- Second root `Formalism.FourierDecayAlt.Q.CapParam` (StatementQ.lean:619): a definition; STATEMENT-READ in full,
  with `capRep`, `IsFrameOf`, `EcRep`, `dRep`, `unitB`, `qmF` (StatementQ.lean:590-621), `Hpk`, `herm`, `bvec`,
  `inWb`, `UWset` (FormalDegreeBessel/StatementG.lean:9-45), `hpart1`, `hpart2` (StatementIO.lean:89-94).
  Printed as Definition res:P8.S4.R12.D2. It is NOT used in the proof of start_admissible (it is a field of
  `Q.IsType`, used by later units).
- TRACING QUEUE of the note: `start_admissible` (the root itself); `P.transfer_rtt_entries`,
  `P.minus_letter_maps_frames`, `P.plus_letter_maps_frames`. DISAGREEMENT with the note: the last three are not in
  the proof of start_admissible (`rhq path start_admissible ...`: NO PATH for both checked; and the proof body above
  calls neither). `transfer_rtt_entries : M.QQRTTEntries` (TransferRtt.lean:1854) is the same RTT statement for the
  concrete Hahn-series model `M` (STATEMENT-READ; body `Mx6.entries_of shift_norm_relation shift_commute_relation
  shift_mixed_relation nabla_shift_relation m_curvature_proof`, same route); mentioned in the closing remark only.
  `plus/minus_letter_maps_frames : Fr.PlusStep / Fr.MinusStep` (FrameOfAdmissibleWord.lean:17-24, STATEMENT-READ)
  say that adding a letter to a frame gives a frame; they belong to the frames of words (unit P8.S4.R16 or its
  lemmas), not to this unit. Not written here.
- NO-DEPS confirmed: the proof uses no numbered result of the paper; only first principles and Mathlib.

## STATEMENT PASS (Ready D: done here)

Unfolded, down to standard mathematics:
- `MA.StartOKD` = for all `P : M.Par` with `P.OK`, all `D : DAlg P.r` with `D.Laws P.TT`, all `l : N`, all
  `L : LevelData (A P D) P.r` with `IsModelLevel P D L`: `IsLevelStart L (startM P D l)`.
- `M.Par` (k, r, T, T', u, u'), `Par.OK` (k >= 1, T, T' > 0, integrality of u_i - u_1, u'_i - u_1 for i in [1,k],
  gap lo_i <= hi_i), `Par.lo/hi/wid/TT`, `M.Ty` (product of Fin (wid+1)), `M.rho`, `M.Up`, `M.xC`, `M.xEx`, `M.qC`,
  `M.aC`, `M.Nrm`, `M.NrmDown` (with `I.qpoly`), `M.wNum`, `M.coordinatePolynomial`, `M.wC` (quotient by `/ₘ`):
  StatementM.lean:88-206, read -> Definition D1. Renaming (C.1 letters): k->𝗄, r->𝗋, T,T'->𝖳,𝖳', u,u'->alpha,alpha',
  qC->𝗊, aC->𝖺, xC->𝗑, Nrm->𝖭, NrmDown->𝖭↓, wC->𝗐, rho->varrho, index j->l'. Proposed to the editors (W6).
- `MA.DAlg` (R, x, ev), `DAlg.Laws` (leibniz, coord, comm, units, unit_gg, nontrivial), `DAlg.Pr` (Op x Op^mop with
  algebra map z -> (z, op(conj z)) and star (X, op Y) -> (Y, op X)), `fnP`, `zP`, `zbP`, `ggP`, `ggiP`, `dzP`, `dzbP`,
  `pP`, `cP` etc. (StatementMA.lean:13-95); `MA.A`, `sc`, `kap`, `nabA`, `nabsA`, `SS`, `l0A`, `m0A`, `xA`,
  `weightedSumBis`, `S12`, `S4`, `t11`, `t12`, `t21`, `t22`, `QQr`, `eeA`, `startM` (StatementMA.lean:102-167);
  `M.sgn`, `M.x0` -> Definition D3.
- `MA.IsModelLevel` (all 15 fields of the level datum equal the model generators) and `R.LevelData` (StatementR.lean:7-85,
  the fields and the relation axioms) -> closing remark.
- `Fr.IsLevelStart` (StatementFr.lean:188-199: start, lowerLeftEntry_commute, x_xi, x_commute, x_fn, x_nab, x_star,
  ee_fn, tau, low), `Fr.zfns`, `Fr.Start`, `Wd.IsStart` (herm, rtt, det, q_real; StatementWd.lean:79-88),
  `W.IsRTT`, `W.IsDet` (StatementW.lean:9-15), `T.J`, `T.Pf` (StatementT.lean), `T.E1`, `T.E2` (ExchangeGen.lean:40-45)
  -> Theorem (a)-(f). `LevelData.l0` (StatementR.lean:117) -> l_0(y).
- Lean totality conventions replaced: (i) `Nrm`, `NrmDown` with 0 for vanishing denominators: replaced by the explicit
  case definition of D1, shown equivalent (remark after D1, via L1 (b),(c)); (ii) `(x0 P l π Y)⁻¹` and
  `(Y + rho)⁻¹` in `xi`, `eeA`: the convention z^{-1} = 0 is stated (Conventions), used only off the set O;
  (iii) `dRep` = Mathlib `deriv`, 0 where not differentiable: stated in D2; (iv) natural subtraction in `sgn`:
  written k ∸ l.

## Lemma list (the Split) with Lean roots

- D1 admissible parameters, types, scalar functions: `M.Par`, `M.Par.OK`, `M.Ty`, `M.rho`, `M.xC`, `M.qC`, `M.aC`,
  `M.Nrm`, `M.NrmDown`, `M.wNum`, `M.wC`.
- D2 Capelli parameter: `Q.CapParam` and its ingredients.
- L1 combinatorics of types: `Mx4.wid_eq`, `Mx4.tyInterlaces`, `Mx4.mono`, `Mx4.ord`, `Mx3.rho_inj`, `Mx4.top`,
  `Mx4.bot`, `Mx4.nrmFacts`, `Mx4.nrm_pos`, `Mx4.nrm_down`, `Mx3.nrm_key`, `MAx1.D7.nrmDown_key`, `Mx4.gap`,
  `Mx4.nrm_shift`, `Mx4.sq_lemma`, `Mx4.corner`, `MAx1.D7.double_root_of_adjacent_rho`.
- L2 exact division and partial fractions: `Mx3.wExact`, `MAx1.D5.wC_id`, `WB.wC_eq`,
  `WB.scalar_partial_fraction_identity`, `MAx1.D7.pf`.
- D3 differential datum, model algebra, transfer matrix, start datum: `MA.DAlg`, `MA.DAlg.Laws`, ..., `MA.startM`.
- L3 relations (R1)-(R7): `MAx1.levFns`, `levNab`, `levNabs`, `starGens`, `sSScalar`, `sSShift`, `sSNorm`, `sSComm`,
  `sSMixed`, `nabSS`, `curvature`; `Mx4.r_norm`, `r_normDown`, `r_comm`, `r_mixed`, `aC_up`.
- L4 Hermitian symmetry: `MAx1.qQHerm`, `D5.qQHerm`, `D5.star_lowering_constant`, `D5.star_raising_constant`,
  `D5.star_wC`, `D5.star_t21`, `D5.star_t11`.
- L5 Gauss normal form: `MAx1.qQNormal`, `D5.qQNormal_of`, `D5.lower_left_normal_form`, `D5.upper_right_normal_form`,
  `D5.upper_left_normal_form`, `D5.upper_sum_mul_inverse_sum`, `D5.mA_star`, `MAR.mt_eq`, `MAR.nf11`, `MAR.nf12`,
  `MAR.nf21` (MAR = `Formalism.FourierDecayAlt.P.MAx1.ModelAlgebraRelations`).
- L6 Gauss form of RTT (abstract): `MAR.GA.gauss_rtt`.
- L7 exchange relations: `MAR.lowering_relation_diagonal_left/right`, `MAR.commutator_l_sq`, `MAR.commutator_t22_m`,
  `MAR.commutator_d_m`, `MAR.raising_relation_self`, `MAR.relD4core`, `MAR.mixed_relation_diagonal_four`,
  `MAR.L3.Lam1`, `Lam2`, `Lam3`, `FF_pair`, `MAR.L4.Lam4`.
- L8 polynomial extension: `MAR.PC.IsPoly`, `PC.isPoly_QQr`, `PC.IsPoly.eq_zero`, `MAx1.D7.IsPoly.ext`.
- L9 RTT: `MAx1.qQRTT`, `qQRTTEntries`, `MAR.generic`, `MAR.entries_of`, `PC.entries_of_generic`, `PC.ofEntries`.
- L10 quantum determinant: `MAx1.qQDet`, `D7.qQDet_of`, `D7.det8`, `D7.det_eight_at_good_point`, `D7.det_abs`,
  `D7.isSymplectic_of_eight_relations`, `D7.l_mul_t22_shift`, `D7.modY1'`, `D7.raising_lowering_commutator_alt`,
  `D7.UmUl`.
- Theorem: `P.start_admissible`, `MAx1.startOK`, `startIsStart`, `startIsStartAssemble`, `WeylSymmetry.startOK_of`,
  `WeylSymmetry.isStart_smul`, `MAx1.lower_left_commute`.
Labels: lemmas `res:P8.S4.R12.L1`-`L10`; the three definitions are labelled `res:P8.S4.R12.D1`-`D3` (not covered by
the L-numbering rule; proposed to the editors).

## Lean declarations read

PROOF-READ (proof body read and the text follows it):
- `P.start_admissible`, `MAx1.startOK`, `MAx1.startIsStart`, `MAx1.startIsStartAssemble`, `MAx1.startAssemble`,
  `WeylSymmetry.startOK_of` (5453-5523), `WeylSymmetry.isStart_smul`.
- Scalar layer: `Mx4.tyInterlaces`, `rho_eq`, `rhoUp`, `mono`, `ord`, `lo_int`, `hi_int`, `wid_eq`, `nrm_pos`,
  `nrm_down`, `top`, `bot`, `nrmFacts`, `nrm_shift`, `gap`, `sq_lemma`, `corner`, `sR`, `r_norm`, `r_normDown`,
  `prod_one`, `prod_zero`, `r_comm`, `r_mixed`, `aC_up` (EulerZetaGammaInvIdentity.lean:236-755);
  `Mx3.nrm_key`, `Mx3.rho_inj`, `Mx3.wExact` (InterlaceSignTwo.lean:270-359).
- Partial fractions: `WB.W1`, `rootA`, `pX_dvd`, `weighted_sum_difference_identity`, `rc_inj`,
  `weight_model_identity`, `s_eq`, `wC_eq`, `scalar_partial_fraction_identity`; `WB.quad` and `WB.model_root`
  read in their first lines only (route replaced, see below).
- Model algebra relations: `MAx1.sSScalar`, `sSShift`, `sSNorm`, `sSComm`, `sSMixed`, `nab_step`, `nabSS`,
  `curvature`, `curv`, `key_zb`, `euler_zeta_gamma_inv_identity`, `dz_comm` (CoordinateCommuteRaisingConstant.lean:
  495-909).
- Hermitian symmetry: `D5.star_lowering_constant`, `star_raising_constant`, `star_quartic_sum`, `star_wC`,
  `star_t22`, `star_t21`, `star_t12`, `conj_eq_of_nonneg_real`, `star_t11`, `qQHerm` (1094-1236).
- Normal form: `D5.xC_split`, `xEx_insert`, `fac_ne`, `x_iv`, `x_sl`, `x_sm`, `gxg`, `lower_left_normal_form`,
  `upper_right_normal_form`, `eval_x_polynomial`, `eval_qP`, `eval_wNum`, `wC_id`, `diag_term`, `off_term`,
  `upper_sum_mul_inverse_sum`, `upper_left_normal_form`, `star_l0_shift`, `mA_star`, `qQNormal_of` (1496-1710).
- RTT: `MAR.Good`, `dA`, `mt`, `rr`, `lam`, `abelian₂`, `lams`, `Lams`, `lA_eq`, `star_Lam`, `good*`, `xC_ne`;
  `commutator_identity_one`, `commutator_identity_two`, `raising_pair_relation`, `commutator_identity_four`,
  `diagonal_lowering_absorb`, `raising_operator_absorb`; `GA.gauss_rtt` (statement and the rewriting set; the final
  `fin_cases ... match_scalars` is the routine part); `PC.IsPoly`, `IsPoly.dual`, `IsPoly.eq_zero`,
  `isPoly_upper_left_entry`, `isPoly_QQr`, `bad_finite`, `entries_of_generic`, `kronecker_*`, `Pf_mul_apply`,
  `mul_Pf_apply`, `ofEntries`; `L3.comm_term`, `comm_sum`, `Lam1`, `Lam2`, `sh`, `lam_mul`, `ee`, `FF`, `FF_eq`,
  `ee_diag`, `ccL`, `ee_off_diagonal_first/second`, `comm_tgt`, `FF_pair`, `sum_antisymm`, `Lam3`; `L4.E_Ss`,
  `T_ne`, `T_eq`, `upper_sum_mul_lambda`, `Lam4`; `mt_eq`, `absSand`, `absN`, `lowering_relation_diagonal_left`,
  `lowering_relation_diagonal_right`, `commutator_l_sq`, `relD4core`, `mixed_relation_diagonal_four`,
  `commutator_t22_m`, `commutator_d_m`, `raising_relation_self`, `nf21`, `nf12`, `nf11`, `comm_tt`, `comm_dd`,
  `comm_dt`, `generic`, `entries_of`; `MAx1.qQRTTEntries`, `qQRTTOfEntries`, `qQRTT`.
- Determinant: `D7.det_abs`, `isSymplectic_of_eight_relations`, `ti`, `Ul`, `Um`, `lA_eq`, `mA_eq`, `sc_Ul`,
  `sc_Um`, `monodromy_diagonal_inverse`, `ti_mul`, `ti_comm`, `kappa_commute_l0`, `kappa_commute_raising_constant`,
  `l_mul_t22_shift`, `modY1'`, `bb`, `per_l`, `UmUl`, `raising_lowering_commutator_alt`, `absC`, `commute_m0_Ul`,
  `commute_l0_Um`, `Det8`, `det_eight_at_good_point`, `isPoly_*`, `badSet`, `good_of`, `det8`, `qQDet_of`,
  `MAx1.qQDet`.
- Lower-left commutation: `D7.TT_eq`, `compA`, `compB`, `compC_diag`, `compC_off`, `compC`,
  `lower_left_commute_of_laws`, `MAx1.lower_left_commute` (read; the text uses another route, see below).

STATEMENT-READ only: `MAx1.levFns`, `levNab`, `levNabs` (statements = the defs `LevFns`, `LevNab`, `LevNabs`,
lines 44-83; proofs 575-713 not read, dom 4-7, computations in R), `MAx1.starGens` (statement `StarGens`),
`D7.nrmDown_key`, `D7.double_root_of_adjacent_rho`, `D7.pf` and `D7.pf_abs` (statements; route replaced),
`D7.lower_shift_commute_coordinate`, `D7.commutator_perturbed_product`, `WeylSymmetry.low_sum`,
`WeylSymmetry.coordinate_real`, `MAR.N_Lam`, `MAR.N_Lams`, `MAR.L4.xLam`, `MAR.L4.Lamsx`,
`P.transfer_rtt_entries`, `Fr.PlusStep`, `Fr.MinusStep`, `Q.IsType`.

## Different (equivalent) routes taken in the text

1. L2(b) (partial fractions of h = q/(x(y)x(y+1))) is proved by residues: R = h - sum of simple fractions has no
   poles (simple roots: residues computed from L1(c); double roots: L1(e)), and its polynomial part is read off
   from the two leading coefficients. The formalization proves the two consequences separately by Euclidean division:
   L2(c) via the polynomial w_pi (`WB.quad`, `WB.model_root`, `WB.weighted_sum_difference_identity`), L2(d)
   directly (`D7.pf_abs`, `D7.pf`); the degenerate case is `D7.double_root_of_adjacent_rho` / `WB.rootB` in both.
   Stated in a remark of the text.
2. Theorem (d) (lower-left entries commute) is derived in the text from L9 (entry (2,1,2,1) gives
   (u-v-1)[t21(u),t21(v)] = 0) and polynomial extension. The formalization verifies it directly
   (`D7.lower_left_commute_of_laws`: compA, compB, compC). Stated in the proof.
3. L5: t12(y) = m(y+1) t22(y) is derived from L4 and t21 = t22 l at conj(y); the formalization proves it directly
   for good y (`MAR.nf12` via `raising_operator_absorb` and `L4.Lamsx`). The text identifies Lean's `mt u =
   star (lA (star u))` with m(u+1) (Lean `mt_eq`: mt u = -nabs - (u+1/2) z ggi + ggi * Lams u, and Lams u = Um (u+1)
   by SSShift), so only one "m" appears in the text.
4. In L10 the eight relations are reduced to (Y1), (Y1'), (Y3) exactly as `D7.det_abs`; one of the eight
   computations is shown; (Y1') is taken from L5 instead of `D7.modY1'` (same identity).

## Results used that are not in the unit's deps

None of the paper. Standard facts quoted by name in the text: residues and partial fractions of a rational function
of one complex variable; a complex polynomial with infinitely many zeros is 0; linear forms separate the points of a
complex vector space; square roots of non-negative reals. Literature in the closing remark (not used in any proof):
Molev, Yangians and classical Lie algebras (AMS 2007), Ch. 1 (RTT presentation of Y(gl_2) and quantum determinant);
Olshanski; Nazarov-Tarasov (Capelli-type realisations), as background only, with "we know no reference for the
specific matrix Q" (W11). The sentence that the start datum is used for the frames of words in res:P8.S4.R16 is
INFERRED from the users of `start_admissible` in the index (`P.model_frame_algebra`, `NormalFormRelations.model_nf`).
The remark "stabiliser isomorphic to U(k) when <z,z> < 0" in D2's remark is a standard linear-algebra fact, not used.

## DELEGATED TO THE FORMALIZATION (pointers of kind (c), 28)

1. `Formalism.FourierDecayAlt.P.Mx4.wid_eq` — PROOF-READ — integrality of lo, hi makes floor exact.
2. `Formalism.FourierDecayAlt.P.Mx4.sq_lemma` — PROOF-READ — square roots of a(d-1)=b'(d+1), a'(d+1)=b(d-1) with |d|>=2.
3. `Formalism.FourierDecayAlt.P.MAx1.levFns` — STATEMENT-READ — commutation/inverse relations of multiplication pairs.
4. `Formalism.FourierDecayAlt.P.MAx1.levNab` — STATEMENT-READ — Leibniz-rule commutators of nabla with multipliers.
5. `Formalism.FourierDecayAlt.P.MAx1.levNabs` — STATEMENT-READ — same for nabla*.
6. `Formalism.FourierDecayAlt.P.MAx1.starGens` — STATEMENT-READ — involution on the generators, by definition of star.
7. `Formalism.FourierDecayAlt.P.MAx1.sSShift` — PROOF-READ — entrywise comparison at (pi+e_l, pi).
8. `Formalism.FourierDecayAlt.P.MAx1.nabSS` — PROOF-READ — entrywise, a(pi+e_l)=a(pi)-1.
9. `Formalism.FourierDecayAlt.P.MAx1.curvature` — PROOF-READ (with `curv`, `key_zb`) — Leibniz computation.
10. `Formalism.FourierDecayAlt.P.MAx1.D5.star_wC` — PROOF-READ — real coefficients of a quotient of real polynomials.
11. `Formalism.FourierDecayAlt.P.MAx1.D5.star_t11` — PROOF-READ — termwise conjugation bookkeeping.
12. `Formalism.FourierDecayAlt.P.MAx1.D5.upper_sum_mul_inverse_sum` — PROOF-READ — diagonal/off-diagonal split of a double sum.
13. `Formalism.FourierDecayAlt.P.MAx1.ModelAlgebraRelations.GA.gauss_rtt` — PROOF-READ — 16 entries rewritten by exchange rules.
14. `Formalism.FourierDecayAlt.P.MAx1.ModelAlgebraRelations.L3.FF_pair` — PROOF-READ — rational-function identity plus (R5).
15. `Formalism.FourierDecayAlt.P.MAx1.ModelAlgebraRelations.L4.Lam4` — PROOF-READ — diagonal/off-diagonal split with (R4),(R5).
16. `Formalism.FourierDecayAlt.P.MAx1.ModelAlgebraRelations.raising_pair_relation` — PROOF-READ — noncommutative expansion.
17. `Formalism.FourierDecayAlt.P.MAx1.ModelAlgebraRelations.commutator_t22_m` — PROOF-READ — star of (D1).
18. `Formalism.FourierDecayAlt.P.MAx1.ModelAlgebraRelations.commutator_d_m` — PROOF-READ — star of (D2).
19. `Formalism.FourierDecayAlt.P.MAx1.ModelAlgebraRelations.raising_relation_self` — PROOF-READ — star of (D3).
20. `Formalism.FourierDecayAlt.P.MAx1.ModelAlgebraRelations.commutator_identity_four` — PROOF-READ — noncommutative expansion.
21. `Formalism.FourierDecayAlt.P.MAx1.ModelAlgebraRelations.PC.isPoly_QQr` — PROOF-READ — closure of polynomial maps.
22. `Formalism.FourierDecayAlt.P.MAx1.ModelAlgebraRelations.PC.ofEntries` — PROOF-READ — entries of the RTT matrix identity.
23. `Formalism.FourierDecayAlt.P.MAx1.D7.isSymplectic_of_eight_relations` — PROOF-READ — 2x2 matrix multiplication.
24. `Formalism.FourierDecayAlt.P.MAx1.D7.l_mul_t22_shift` — PROOF-READ — assembly of the two shown shift identities.
25. `Formalism.FourierDecayAlt.P.MAx1.D7.absC` — PROOF-READ — commutator expansion with (R2),(R7).
26. `Formalism.FourierDecayAlt.P.MAx1.D7.UmUl` — PROOF-READ (with `per_l`) — diagonal/off-diagonal split with (R4),(R5).
27. `Formalism.FourierDecayAlt.P.MAx1.D7.det_abs` — PROOF-READ — remaining seven of eight relations, same computation.
28. `Formalism.FourierDecayAlt.P.MAx1.WeylSymmetry.isStart_smul` — PROOF-READ — multiplying Q by a real sign.

## Ledger

None. Every step of the main line (scalar identities, the relations of the model algebra, the normal form, the
exchange relations, the Gauss-form RTT, the quantum determinant, the polynomial extension, the assembly) is either
written out or delegated as routine with a proof-read or statement-read pointer.

## Page count

19 pages (harness, chunk compiled alone), planned 25.

## REVIEW RESPONSES (referee P8_S4_a, 2026-11-23)

Review: `E:/Riemann Hypothesis/paper/tex/reviews/P8_S4_a.review.md`. Verdict on P8.S4.R12: minor. The statement and every
proof step were re-checked against the Lean (root `start_admissible`, `StartOKD`, `IsLevelStart`, `IsStart`, `IsRTT`,
`IsDet`, `LevelData`, `IsModelLevel`, `startM`, `CapParam` and its ingredients, `QQNormal`, `generic`, `gauss_rtt`, the
exchange relations, `relD4core`, `det_abs`, `startOK_of`). No blocker and no major finding.

- F1 (W6, fixed letters): fixed by renaming. Spectral parameters u,v -> y,y' (L2(c), L7, L9, theorem); RTT indices
  (i,j,k,n) -> (p_1,s_1,p_2,s_2) (L6, L9, theorem (d)); L10 entries a..d' -> t_{ps}(y), t^+_{ps} = t_{ps}(y+1), index
  n -> s; Gauss coordinates l,l',m,m' -> lambda,lambda',mu,mu' (L6, L7, L9, L10); generic point a -> w and the summands
  of Xi -> xi_l(w) (L7); frame indices a,b -> iota,iota', matrix index q -> s, real variable t -> theta, d phi -> \mathrm d
  phi, V_b -> V_{\mathrm b} (D2); coordinates x_v removed, Leibniz rule with g,h (D3(i)); b in B -> omega, f -> g
  (D3(iii), (R1), (R3)), (R4) with g_1,g_2; L8 with F, F_s, s; "good" with s; the level l of the start datum -> p
  (D3(v), theorem, remarks; it clashed with the summation index of S_l); truncated subtraction written with p,s. The
  Conventions sentence was rewritten to say what is true.
- F2 (W7, Lean names in running text): fixed. The remarks after D1, D2 and L2, the proof of (d) and the closing remark are
  rephrased without identifiers; the names were moved to `\Lean` lines after the remarks after D2 (`Q.IsType`) and L2
  (`WB.quad`, `WB.model_root`, `D7.pf_abs`), to the theorem's `\Lean` line (`D7.lower_left_commute_of_laws`), and to a new
  `\Lean` line after the closing remark (`R.LevelData`, `MA.IsModelLevel`, `Fr.IsLevelStart`, `Wd.IsStart`,
  `MAx1.levelExists`, `P.transfer_rtt_entries`, `P.Mx6.entries_of`).
- F3 (L9, matrix and entrywise forms): fixed. The proof now says that the entry ((p_1,p_2),(s_1,s_2)) of the matrix identity
  for the pair (y,y') is, after rearrangement, the entrywise identity for the pair (y',y) (computed by hand; this agrees
  with `PC.ofEntries`, which applies the entry hypothesis at (Y',Y)), and that the two forms are equivalent because both
  hold for all y,y'. Theorem (b) is now "the matrix form of L9" with no change of variables.
- F4 (closing remark, "exactly (a)-(f)"): fixed. The theorem implies the formal statement for every model level, and the
  two are equivalent because a model level exists (`Formalism.FourierDecayAlt.P.MAx1.levelExists`, STATEMENT-READ:
  `LevelExists := forall P D, exists L, IsModelLevel P D L`).
- F5 (historical attribution without references): the sentence on Olshanski and Nazarov-Tarasov was deleted. The citation of
  Molev's book for the form of the relations is kept.
- F6 (l used for two things in L7): fixed by the renaming in F1; the proof of L7 now also says that l,l' denote indices.
- F7 ((R1), (R4)): fixed. The proof of (R1) to (R3) now gives the reason (the entries of diag(g) and of S_l lie in the
  central image of C in B; nabla, nabla* are diagonal). The second identity of (R4) is derived from the first by (R3),
  with a new pointer of kind (c): `Formalism.FourierDecayAlt.P.MAx1.ModelAlgebraRelations.Ss_shift`, PROOF-READ (it is
  `S_shift` for conj f, conj g followed by `congrArg star`; routine).
- F8 (pointer `raising_pair_relation`): fixed. The pointer is now attached to the passage from (Xi3) and the commutation
  relations to (D3), which is what the declaration states (PROOF-READ: `simp` with the commutation rules, then
  `linear_combination`).
- Display overflows created by the renaming were removed: L2(c), L2(d) and the entrywise form of L9 are now multline, the
  consequence in (D4) moved into the text, and theorem (b) is a display.
- Rebuild (`build_section.py ... --name P8_S4_a`): OK, 20 pages, 0 undefined control sequences, 2 undefined references
  (`res:P8.S4.R07`, `res:P8.S4.R16`, later chunks), 15 overfull boxes > 10pt (down from 18). All of them are single long
  Lean names in `\Lean` lines or `\LeanRef` pointers; none is a display.

DELEGATED TO THE FORMALIZATION, addition: 29. `Formalism.FourierDecayAlt.P.MAx1.ModelAlgebraRelations.Ss_shift`,
PROOF-READ, the star of (R4)'s first identity.

## EDITORIAL, 2 DEC 2026

Job ED8_a (editorial pass).

**Appendix A citations.** None requested for this file.

**Requests.** P8_S4_b (pass 1), optional pointer to the frame theorem: applied. The last sentence of the introduction now reads "...in \cref{res:P8.S4.R16}; the frame theorem for these frames is \cref{res:P8.S4.R21.L19} (see \cref{res:P8.S4.R16.L4})". Checked: the statement of res:P8.S4.R21.L19 (P8_S4_c) names the model level datum with the start datum of res:P8.S4.R12 as an instance, see res:P8.S4.R16.L4, and the proof of res:P8.S4.R16.L4 (P8_S4_b) applies res:P8.S4.R21.L19.

**Changed statements.** None.

**Build.** `build_section.py ... --name P8_S4_a_ed2`: OK, 20 pages, 0 undefined control sequences, 0 multiply defined labels, 4 undefined references (other files).
