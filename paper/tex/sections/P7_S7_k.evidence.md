# Evidence for P7_S7_k (units P7.S7.R41b, P7.S7.R41c)

File: `E:/Riemann Hypothesis/paper/tex/sections/P7_S7_k.tex`. Numbered items written, in order:
`res:P7.S7.R41b.L1` (lemma), `res:P7.S7.R41b` (proposition), `res:P7.S7.R41b.rem`, `res:P7.S7.R41c.D1` (definition),
`res:P7.S7.R41c.L1`, `res:P7.S7.R41c.L2`, `res:P7.S7.R41c.L3` (lemmas), `res:P7.S7.R41c.L3.ledger` (Ledger),
`res:P7.S7.R41c` (theorem), `res:P7.S7.R41c.rem`.
A "Conventions" paragraph opens the chunk: it recalls the local gain data, lattice instances and their ties (P3.S4.R08a (A2), (A3)),
defines "chain valuation", "system of (twisted) local chains" and the instances Y_mu, and recalls from P7.S7.R41a the notions used
(local operator system, pending data, "carries the lower term", I_prod, the system numbers g_v, g_{0,v}, pi_v, and the three
facts R1 = clause adm11 of admissibility, R2 = VolumeRatio2, R3 = LowTermBound). EDITORS: these recalls must be reconciled with the
text of the chunk that writes P7.S7.R41a (not yet written when this chunk was written); the formulas for g_v, g_{0,v}, pi_v, de, lsz,
cap, nu, dSet are transcribed from `Formalism.MainNotions.FormalGroupSystem` (Numbers section, lines 23-87) and are exact.

## Unit P7.S7.R41b (Unit bound at twisted places)

Root check: the first Lean root `Formalism.MainNotions.G.Joints.unit_bound_of_sum_over_primes` (JointsTw.lean 243-271) concludes
`WeilJacquetShalikaLaw.unitBoundAtTwistedPlaces`, which unfolds (via `UAt`) to the printed conclusion. Confirmed.

PROOF-READ (body read, text follows it):
- `Formalism.MainNotions.G.Joints.unit_bound_of_sum_over_primes`: uses `hS.1` (R41a: admitted => Conclusion2) to extract
  VolumeRatio2 (`hP.2.2.2.2.2.1`), LowTermBound (`hP.2.2.2.2.2.2.2.2.2.2`) and adm11 (`hA.2...` last clause); then calls
  `unit_bound_of_local_system`.
- `Formalism.MainNotions.G.Joints.unit_bound_of_local_system`, `Formalism.MainNotions.G.Joints.UAt_of` (JointsTw.lean 23-214): the
  definitions of Gn, PRn, G0n, S, BB, the checks c1, c2, c3, membership hmem, the inequalities hI, hII, hj (e1, e2, e3), hTB and
  the final rounding with `eO_eq_vUnit`, `scale_pow_mono`. The printed proof follows it step by step.
- `Formalism.MainNotions.G.TopChoiceBounds.hLarge_proved` (TopChoiceBounds.lean 4226-4373) and its helpers `bl_Nm_le_Sc`,
  `w''_le₂`, `two_b'_le_a₂`, `kappa_le_Sc`, `fill_nonneg₂`, `bl_Nv_le`, `sq_sub_one_pos_and_mul_le` -> Lemma R41b.L1.
- `Formalism.MainNotions.FormalGroupSystem.lowAt_max`, `Pend.LowAt.mono`, `Pend.geC_mono`, `Joints.eO_eq_vUnit`,
  `Joints.scale_pow_mono`, `TopChoiceBounds.bg_vGe_iff`.
STATEMENT-READ: `WeilJacquetShalikaLaw.unitBoundAtTwistedPlaces`, `UAt`, `lowS`, `TwLoc`, `TwLoc.Yt`, `G.yProd`, `G.LatInst`,
`G.LatInst.vKge`, `G.vGeLat`, `G.vUnit`, `G.scale`, `G.LatTied` (all clauses), `Joints.SysUAt`, `AuxBlock8.UnitBoundLowTerm`,
`FormalGroupSystem.Sys` (fields), `Pend` (fields), `Pend.LowAt`, `Pend.geC`, `Sys.Iprod`, `LowTermBound`, `VolumeRatio₂`, `adm11`,
`admitted` (13 clauses, names only), `Stmt`, `SmallResidueCharComparison`, `NumCmp` (outside the cone; the on-path form is
`SmallResidueCharComparison`, identical except for the hypothesis `1 <= logb p (2a)`), the number definitions `gB`, `gA`, `Pr`,
`de`, `al`, `cap`, `lsz`, `nu`, `lamI`, `NN`, `dSet`, `lgp`, `gam`; size fields `SizeData₂.aT_win`, `bT_ge`, `Sc_eq`, `etaSz_pos`;
parameter-record fields `ParameterChoice'.kS_le`, `Del_ge`.

Disagreements sketch vs Lean (Lean followed):
- The sketch omits the hypotheses of the Lean root: the twisted-local-system hypothesis (`h5`, printed (T)), the numerical
  comparison (`hNum`, printed (N), on-path form with p <= 2a), the R41a statement (`hS`, used as \cref{res:P7.S7.R41a}) and the
  large-prime bound (`hLarge`, proved as Lemma R41b.L1 under K >= 0, K_Pr1 >= 1 and a parameter record, which are the hypotheses
  of `hLarge_proved`). The conditions (A8) (`ErrDefs`) are a premise of both (T) and the conclusion in Lean; printed once (equivalent).
- Formula of the bound and of low_S agree with the sketch.

Results used that are not in deps (all definitions of Parts II, III, VII): P2.S4.R01a, P2.S4.R01b (ranks m>=2, k>=m+3),
P3.S4.R01e, P3.S4.R03 (S2), (S16), P3.S4.R04a (Q7), P3.S4.R06 (E2), P3.S4.R07a (f), P3.S4.R08a (A2), (A3), (A8),
P7.S1.R01, P7.S1.R01.rem, P7.S1.R03 (1), (2), (8), P7.S6.R01 (a) (labels, Q(mu)). No later result is used.

Route: identical to Lean. The only structural change is that the statement names "Y_mu is tau-tied" through "Y is tau-tied"
(equivalent by `LatTied_congr`/`LatTied_tw`) and states (N) for Y (equivalent for Y_mu, `num_re` is `id`).

## Unit P7.S7.R41c (Column valuations with served orbits)

Root check: `Formalism.MainNotions.Pk.sum_over_primes_service` (SumOverPrimesHypotheses.lean 187-222):
`Closed 𝒞 (DGamSize) -> SumOverPrimesHypotheses 𝒞 -> Closed 𝒞 (ServF)`. This is part (a) of the printed theorem. The root
`Formalism.L2.G.ServT.closed_servF_of_servT_of_dGamSize` (GServT.lean 31-33) is part (b) (via `sumOverPrimesService_of_servT`).

### STATEMENT PASS (Ready C): Lean predicate -> printed meaning
- `Closed 𝒞 P` -> "closed on C" (P3.S4.R10).
- `DGamSize Fm` (= ∃ C x0, ∀ x ≥ x0, ∀ i, `FactDGam`) -> "F has D_Gamma of the right size" (P3.S4.R12 (c)); `FactDGam D C` ->
  log D_Gamma(u) <= C f N_m log(f N_m) for all u.
- `SumOverPrimesHypotheses.twU` -> hypothesis (Tw): ∃ x0 ∀ x ≥ x0, x > x_F, ∀ i, ∃ LC (a system of local chains),
  `CmpV` (printed (Cmp), D1 (a)) ∧ `SysTw ... 1` (printed (T) of R41b with sp = 1, premised on (A8)).
  `reY Y LC` / `reW Y LC` -> the instance Y' of the proof of the theorem (levels and chain of LC at mu(w)); `reW` is a twisted
  system for `reY`.
- `SumOverPrimesHypotheses.pdv` -> hypothesis (Pdv): ∃ x0 ∀ x ≥ x0, x > x_F, ∀ i, ∃ E : KerEnt, (K1)-(K10) of P7.S5.R13.D1:
  `E.UnUnit`=(K1), `KmapRat`=(K2), `KFi`=(K3), `Stab0`=(K4), `EvenConditionsInert`=(K5), `EvenConditionsAtC`=(K6),
  `OrbitBoundWithoutOperator`=(K7), `JetIntegralityBis`=(K8), `ThetaKernelShapeAtD`=(K9), `Shape`=(K10)
  (correspondence as in the Lean line of P7.S5.R13.D1).
- `ServF Fm` = ∃ C ≥ 0, ∃ x0, ∀ x ≥ x0, x > x1, ∀ i, `Serv ... C` with the family's data
  (`Fm.Gx`, `Fm.Gy`, `Fm.GK`, `(Fm.ex x hx i).cmp/.tw/.lev/.errX`, `Fm.X x i`, `Fm.cX.err`) -> conclusion (a).
- `Serv` = `TypePrimeSizeConds C` ∧ `Conclusion1 ... 1` ∧ `ColumnValuationAwayFromTypePrimes ... 1` -> "served with constant C"
  (D1 (f)).
- `TypePrimeSizeConds D L K ce C` -> D1 (e): (E1) `ctD` sum bound, (E2) `FactDGam D C`, (E3) sum over primes of
  log p (EatI - max 0 FkindA), with `FkindA D j p` = (1/n_p) Σ_{z ∈ kindA} FOrb = (1/n_p) Σ_{z ∈ K_A(p)} F^orb.
- `Conclusion1` -> D1 (c); `Ties9` -> "the ties" D1 (b) (LatTied + `LatCmp.VramDef` + `FDef`); `ErrDefs` -> (A8);
  `InNP` -> the two alternatives in D1 (c); `totS` -> tot_S; `ColGe` -> "column valuation >= s at (w, mu)" (P7.S6.R02.L1);
  `LT.Sram` -> S^ram_w(u); `GIdx` -> "(u,w) carries a local gain datum"; `DV.Used` -> used label; `Dx.Qp` -> Q(mu);
  `Exc D p` -> p | Q_S q d g_0 g_1.
- `ColumnValuationAwayFromTypePrimes` -> D1 (d).
- `SelectionServed 𝒞 sel` with `TwistSelection` -> part (b), stated abstractly with a selection of kernel entry data
  E^σ_{x,i} on points x > x_F, x >= x_σ(F) (only the entry datum `((sel Fm hc).2 x hx h0 i).T.ker.ent` is used); this avoids
  a forward reference to P14.S2.R30ba in the statement (mentioned only in the remark).
No Lean identifier remains in the printed statements.

### Lemma list (Split REQUIRED) decided after reading the proof
- D1 (definition of the service statements).
- L1 = numerical comparison eventually: `G.num_closed` (whose hypothesis `_hN : NumericalComparisonUniform` is UNUSED; the
  comparison comes from `numCmpF_fixed`), `numCmpF_fixed`, `rG_lt_k`, `FormalGroupSystem.Pf.numeric_comparison_of_constants`
  and its cone.
- L2 = column statements from the admitted package: `WeilJacquetShalikaLaw.Proof.stmt_proved` (dom 35).
- L3 = size conditions: `Pk.admissible_size_family` (dom 86).
- Theorem = assembly (`sum_over_primes_service`) and part (b).

PROOF-READ:
- Assembly: `Pk.sum_over_primes_service`, `Pk.closed_large_pos` (the largeness for the zero threshold is not used by the body:
  `hL` unused), `Pk.three_le_split`, `Pk.typeG_ne_d` (with `ParameterChoice'.level_split` and `primeClass`), `Pk.serv_re`,
  `Pk.num_re`, `Pk.reY`, `Pk.reW`, `WeilJacquetShalikaLaw.serv_of`, `WeilJacquetShalikaLaw.local_theorem_of_statement`,
  `OrbitPlaces.cLarge_of_fixed`, `OrbitPlaces.CLarge`, `J.four_orbit_conditions_of_proof`,
  `L2.G.ServT.sumOverPrimesService_of_servT`, `L2.G.ServT.closed_imp_class`, `L2.G.ServT.closed_servF_of_servT_of_dGamSize`.
- L2: `Proof.stmt_proved`, `Proof.stmt_of_rest`, `Proof.statements_of_remaining_bound`, `Proof.first_clause_cases`,
  `Proof.first_in_local_models`, `Proof.baseChange_preserves_unitary_of`, `Proof.totS_eq`, `Proof.restComp_proved`,
  `Proof.remaining_primes_of_admitted` (uses `chain_ge`, `sum_bounds`, `card_lifts`, `base_map_mem_local_lattice`: statements
  only; chain composition is P7.S6.R02.L1), `Proof.not_exc_of_gIdx`, `kernel_valuation_served`, `zero_gain_of_no_served_orbit`,
  `ColGe_mono`, `VGe_mono`, `gainP_nonneg'`, `TopChoiceBounds.bg_gain_le`, `bg_vGe_smul`, `bg_vGe_mono`, `bg_yProd_smul`,
  `bg_iter_smul`, `bg_VV_sub`.
- L1: `numCmpF_fixed`, `rG_lt_k`, `numeric_comparison_of_constants`, `nc_loc`, `nc_ties` (full), `nc_gU_eq`,
  `growth_exclusion_sum_eq`, `nc_excl`, `nc_gB_ge`, `nc_gA_ge`, `nc_min`, `nc_pos`, `nc_geom`, `nc_geomc`, `nc_summable_min`,
  `nc_abs_min_le`, `lw_de`, `lw_de_le`, `lw_size`, `lw_c_le`, `lw_eta_le`, `lw_aT_le`, `nd_lsz_le`, `nd_lam_le`, `nd_N_le`,
  `nd_c_le_w`, `ne_bT_le`, `ne_w_top`, `ne_w_non`, `ne_b_top`, `ne_sum_le`, `ne_Nm`, `ne_lamI_last`, `price_bound_large_primes`,
  `price_bound_small_primes`, `ne_abs`, `price_sum_single_edge`, `price_linear_combination_le`,
  `priceBound_of_largePrimes_of_smallPrimes`.
- L3: `Pk.admissible_size_family`, `Pk.szCt_fam`, `Pk.szEatI_fam` (bodies: they only instantiate `sz_constant_term`,
  `sz_eat_identity` with the family's constant lists), `J.factDGam_mono`.
STATEMENT-READ: `nd_al_le`, `nc_lgp_le`, `nc_a_ge`, `nd_w''_le`, `nd_b'_le`, `ne_lamI_le`, `nc_topsOn`, `nc_isV`, `nc_capU`,
`nc_tsum_odd`, `nc_iota_inj`, `nc_n_eq`, `ne_nP`, `nc_notSg` (used as the reindexing facts of Step 1 of L1; their content is
derived in the text from P7.S1.R01.rem (ii), (iii) and the tie (A3)); `sz_constant_term`, `sz_eat_identity`, `PI.SzCt.SzCt`,
`PI.SzEatI.SzEatI`, `PI.SzCt.Uni`, dominator children of `sz_constant_term` (szCt_of, rowA, rowB, rowC, sizeFacts, placeFacts,
blocks_le, ...) and of `sz_eat_identity` (`UpperTheory.G2.szEatI_of_stepA`, `PI.SzEatI.W.stepA`); `FactDGam`, `DGamSize`,
`Closed`, `BasicNotions.Eval`, `FvalP`, `ErrDefs` (fields), `LatCmp.VramDef`, `G.NP`, `G.gainP`, `G.Sv`, `L2.TwistSelection`,
`L2.TwistSelectionFunctions`, `L2.G.ServT.SelectionServed`, `Pk.SumOverPrimesHypotheses`, `Pk.SysTw`,
`OrbitPlaces.lift_bounds_of_essential` (= P7.S6.R02), `DIV.Lemmas.OrbitEntryBounds.orbit_entry_bounds_hold` (= P7.S4.R11),
`DIV.Bridge.DworkPowerSeriesWeights.split_bound_eleven_one` (= P7.S4.R09), `OrbitPlaces.kform_of_ker`,
`DIV.Lemmas.theta_isometry_facts_hold` (= P7.S6.R01, L1), `DIV.Inh.orbit_admissible_of_split_bound` (= P7.S5.R13.L1),
`FormalGroupSystem.Pf.stmt_proved`, `stmtAt_proved` (= P7.S7.R41a).

Disagreements sketch vs Lean (Lean followed):
- The sketch states the conclusions "eventually, for every member" of "the families of C18" with no hypotheses; Lean states
  closedness on an arbitrary class under (DG) and the sum-over-primes hypotheses (Tw), (Pdv). Printed as in Lean.
- Sketch (i) "for every x in N_P (or in S_ram when no orbit is served)": in Lean the first alternative is cmp_G(x) ∈ N_P(u,w)
  (through the comparison map of (A6)), as printed.
- The sketch's (iii) lists the three size clauses correctly (E1)-(E3).
- Unused hypotheses in Lean, recorded: `num_closed` ignores `NumericalComparisonUniform` (so `FormalGroupSystem.Pf.stmtNumE`,
  passed to it, is dead); `statements_of_remaining_bound` discards the clause `SmallInertPrimeSmallOrderLengthBound` of
  `WeilJacquetShalikaLaw.admitted` (supplied in `sum_over_primes_service` by `local_theorem_of_statement` from R41a); the
  restriction `sp ∈ {0,1}` of `WeilJacquetShalikaLaw.Stmt` is not used by its proof; `kernel_valuation_served` takes `hExc` but
  does not use it; `closed_large_pos`'s zero-threshold largeness is not used.
- "Notions introduced later" (blueprint note: P11.S1.R01, P11.S1.R08): they enter only through the twisted forms T in
  `ColGe` (column valuations), which are taken as in P7.S6.R01 (a) and P7.S6.R02.L1; no later result is used in a proof.

Different but equivalent routes (recorded):
- L3 (E3): X♭♭ >= 1 is obtained directly from X♭♭ = x n X♭ (x > 1, n >= 1, X♭ >= 1) instead of Lean's `one_le_Xpp`
  (which uses the size condition `SizeXpp` and positivity of the weights).
- L1 Step 5 (small primes): the bound Σ_{i=k+1-r_G}^{k} λ̃(s,i) <= r_G c is derived directly from r_G < k (so i = 1 never occurs)
  instead of via `ne_sum_le` with its indicator term; same inequality.
- L2 (C4): the span induction of `first_in_local_models` is replaced by (CV1) (the elements of chain valuation >= g form a
  submodule); same content.

Results used that are not in deps (R41c and its lemmas): P2.S4.R01b; P3.S4.R03 (S2), (S13), (S16); P3.S4.R04a (Q7) and the
level-split clause of the parameter record; P3.S4.R05 (Z3), (Z5), (Z10), (Z11), (Z14), (Z17); P3.S4.R06; P3.S4.R07a (f);
P3.S4.R08a; P3.S4.R09 (F2), (F6), (F9), (F10), (F11), (F14); P3.S4.R10; P3.S4.R11 (i)-(iii); P3.S4.R12 (c);
P7.S1.R01 and its remark; P7.S1.R03 and its remark; P7.S5.R13.D1, P7.S5.R13.L1; P7.S6.R01.L1; P7.S6.R02.L1. All earlier.
Forward reference only in Remark res:P7.S7.R41c.rem: P14.S7.R07b (the user).

Ledger entries:
- `res:P7.S7.R41c.L3.ledger`: the uniform size estimates (E1) [Lean entry point `sz_constant_term`, via
  `PI.SzCt.UnitaryGroupMassFormula.szCt_of`, `rowA`, `rowB`, `rowC`, `sizeFacts`, `placeFacts`, `blocks_le`, `ct_le`] and
  (E3) [Lean entry point `sz_eat_identity`, via `UpperTheory.G2.szEatI_of_stepA`, `PI.SzEatI.W.stepA`] are not reconstructed
  (about 550 lines of Lean; elementary estimates on the explicit ledgers). (E2), the assembly of the constants and thresholds of
  L3, and all of L1, L2 and the theorem are proved.

Build: `python build_section.py P7_S7_k.tex --name P7_S7_k` -> OK, 16 pages, 0 undefined control sequences,
67 undefined references (other sections, expected), 0 multiply defined labels, 2 overfull boxes > 10pt (max 22pt).

Page count reported by the harness: 16.

## REVIEW RESPONSES (referee, review file `E:/Riemann Hypothesis/paper/tex/reviews/P7_S7_k.review.md`)

- M1 (theorem Step 2, missing (D_Gamma) and (FE)): fixed. Step 2 now assumes (A8) (and (A7) for (No), (Med), (Disc)), which is all that
  L2 requires; (D_Gamma) of P7.S6.R01 is the D_Gamma-clause of (A8); (K1)-(K4) of P7.S5.R13.D1 are named as (U), (Rat), (F), (S) of
  P7.S6.R01 (e); (Int) is derived directly from the lift law and (K8), as in the proof of P7.S6.R02 (e); (FE) of P7.S6.R02.L4 is checked
  from (A7), (A8). PROOF-READ against `KForm` (premise `DGamDef`), `kform_of_ker`, `OrbitPlaces.admitted`, `IntegralKernelValuation`
  (premise `DGamDef`), `OrbitsWithoutOperator`, `MediumInertPrimeLengthBound`, `LossAtDiscriminant` (premises `FDef`, `ErrDefs`).
- M2 (ledger of L3): partly fixed. (E1) is now proved in the proof of L3 for x >= 3 (PROOF-READ: `szCt_of` (threshold 3), `ct_le`,
  `rowA`, `rowB`, `rowC`, `blocks_le`, `nuAbs_split`, `cloudU_le`, `first_coordinate_le_three_scale`; STATEMENT-READ: `sizeFacts`,
  `placeFacts`, field `ParameterChoice'.cloud_place_bound` = (Q5)). Paper inputs: P3.S4.R01 (a)-(c), (S17), (S18), (Q5), (Z5), (Z10),
  (Z11), (Z14), (Z17), P2.S5.R05 (top/thick/thin places), P2.S1.R01 (tau_1, tau_2). Route differs from Lean only in a sharper block
  bound (m(t+1)eta instead of 2m(t+1)eta) and the use of (Q5)+(S18) for u_1 <= 3S_c (Lean: the same field). (E3) is NOT reconstructed and
  stays in the ledger `res:P7.S7.R41c.L3.ledger`, now describing (E3) alone, with entry points `sz_eat_identity`, `szEatI_of_stepA`,
  `stepA`, `UpperTheory.sum_log_mul_max_zero_le_of_odd_addOrderOf`. L3's threshold is now max(3, x_e, x_d).
- m1 (R41a recall not reconciled with P7_S7_j): fixed. Local operator system written X; Low(j,v,g) of R41a.D2 replaces "carries the lower
  term"; (R1) = R41a.D3 (A11), (R2) = R41a (6), (R3) = R41a (11), the conclusion of R41a.L10 (b); I_prod is that of R41a.D1 (l); a
  dictionary sentence (gamma_p = varpi_p, cap_{v,j}, lsz_{v,j}, d_v, lg, lambda_v) follows the system numbers.
- m2 (reused fixed letters r, q, a, b; K_G): fixed. rk(G) is written sans-serif r (as in P7_S7_j); q -> h in R41c.L1 Step 3; the a', b
  of the old lower-term definition are gone; the field of fractions of O_G is written Frac O_G.
- m3 (base weights in Z^k and k, t in the system numbers only under ties): fixed by explicit sentences (lg(G) = k-1 under a tie datum,
  P3.S4.R08a (A2)(a); the numbers are applied only to fills with step t' = t).
- m4 (R41b.L1 Step 2, b_t >= b'): fixed, (S2) cited.
- m5 (x for elements of V_0(u), v for v_p(D_Gamma(u)), "split in \Kd"): fixed: y, v_Gamma, "of split class". D1 also notes that the
  column valuation of P7.S6.R02.L1 applies to every element of V_0(u) (as `ColGe` in Lean).
- m6 (L2 (C3)(i), p = d versus the class ramified at d): fixed, P3.S4.R06 (F) cited.

Rebuild after repair: `python build_section.py .../P7_S7_k.tex --name P7_S7_k` -> OK, 18 pages, 0 undefined control sequences,
89 undefined references (other sections, expected), 0 multiply defined labels, 2 overfull boxes > 10pt (max 22pt). All cross-references
resolve to labels existing in the paper; all 152 Lean names of the Lean lines exist in the index.

## CLOSURE

Closing edit (job P7_S7_j+1). One remark titled "Ledger" was in the file (`res:P7.S7.R41c.L3.ledger`, the estimate (E3)); it is resolved. Its label is kept on a retitled remark "On the estimate (E3)"; no remark titled "Ledger" remains.

### Ledger res:P7.S7.R41c.L3.ledger (estimate (E3))
- Kind (4), REAL ARGUMENT WRITTEN: new lemmas `res:P7.S7.R41c.L4` (primes of type Cs: p = +-1 mod 2^{nu+2}, 2^{nu+2} <= p+1, and |A| <= o 2^nu) and `res:P7.S7.R41c.L5` ((E3) with the explicit constant C_3 = 45 + 13|c_6| for x >= x_3(eps, K_dl1, K_dl2), at every point with size data satisfying the size conditions), placed between L2 and L3; the (E3) paragraph of the proof of L3 now cites L5 (constants renamed C_3, x_3, to avoid the clash with the extra constant C_e of P3.S4.R07).
- Proof structure (follows the Lean): one prime bounded by (12+4|c_6|) f b log p/p + f R_* + log p E_X(j,p) (P3.S4.R06 (E2) expanded; windows (S17), (Z5), (Z10), (Z11), (Z14), (Z17)); the Cs primes lie in the classes +-1 modulo M = 2^{nu+2} >= 4x^2 ((Z1), (S13), L4) and k <= x^5 ((Z3)), so k Sum log p/p^3 <= 2; Sum log p/p <= log X_bb + log 4 (A.1.4 (d)); #S <= X_bb; X_bb R_* <= b and log X_bb >= 1 for x >= x_3 (explicit size computation from P2.S4.R01a, (Z1), (Z17)).
- Lean read: `sz_eat_identity`, `UpperTheory.G2.szEatI_of_stepA` PROOF-READ; `PI.SzEatI.SzEatI` (def) read; `PI.SzEatI.W.prime_weighted_remainder_bound` PROOF-READ (helpers `i_real`, `ii_real`, `iii_real`, `iv_real`, `gam_le`, `card_kindBC_le`, `card_topsBC_le` STATEMENT-READ through their use); `PI.SzEatI.W.StepA`, `Rt`, `rest`, `c1`, `StepW`, `StepP` (defs) read; `PI.SzEatI.W.stepA` PROOF-READ in part (SizeDel.lean lines 121-240 of 121-344; the rest of my size computation is my own, same structure); `PI.SzEatI.W.stepW` STATEMENT-READ (I use the cruder bound w_j <= 4b from the windows); `UpperTheory.sum_log_mul_max_zero_le_of_odd_addOrderOf` PROOF-READ (file lines 1-171); `UpperTheory.sum_log_div_cube_le_of_two_pow_dvd` STATEMENT-READ (replaced by my own estimate 64 log M/M^3); `UpperTheory.two_pow_dvd_sub_or_add_one_of_odd_addOrderOf_hP` PROOF-READ; `UpperTheory.HF.frob_h_order`, `UpperTheory.HF.frobG_spec` STATEMENT-READ (replaced by axiom (RH7) and P2.S4.R01d (2)); `Formalism.HC.Frame.even_orderOf_of_hH_ne_one`, `Formalism.HC.Frame.ord_le_o_mul_two_pow` PROOF-READ; `sum_log_p_over_p` / `PI.PrimeLogOverP` STATEMENT-READ (the Lean has Sum log p/p <= log X; the paper uses the weaker A.1.4 (d)); `PI.SzEatI.W.card_le_of_le` STATEMENT-READ.
- Paper results used: P1.S5.R09 (frames, H_nu), P2.S1.R01 and the axioms (RH1)-(RH9) recalled after it, P2.S4.R01d, P2.S4.R01a, P3.S4.R03 (S13), (S17), P3.S4.R05 (Z1), (Z3), (Z5), (Z10), (Z11), (Z14), (Z17), P3.S4.R06 (E2), A.1.4 (d).
- Statement of L5 against its first root `sz_eat_identity`: the root gives some C >= 0 and x0 depending on eps, C_t, C_Gamma, C_c, C_T2, the 23 parameter constants, the gain and the extra constants, for points with a parameter record carrying these constants (`Uni`); L5 gives the explicit C_3 and an x_3 depending only on eps, K_dl1, K_dl2, and needs only the size conditions: a stronger form, said after the Lean line.

### Flagged proofs, editors' items, status sentences
- audit_P7_i.md: no proof repair for P7.S7.R41b, P7.S7.R41c. Review "Not repaired": (E3), now resolved.
- Editors' item (evidence, opening paragraph): "these recalls must be reconciled with the text of the chunk that writes P7.S7.R41a". Applied as a check: the Conventions block of the file now matches `res:P7.S7.R41a.D1`-`D3` (I_prod is D1 (l); the system numbers are those of D1 (k), as the block says; (R1) = (A11), (R2) = theorem (6), (R3) = theorem (11) = L10 (b), with the hypotheses (LT1)-(LT4) equal to those of (11)); no change needed.
- No status sentence remains.

### DELEGATED TO THE FORMALIZATION
None added (no new LeanRef pointers).

### Build
`build_section.py ... --name P7_S7_k_close`: OK, 20 pages, 0 undefined control sequences, 0 multiply defined labels, 98 undefined references (41 distinct labels, all in other files and all present in label_index.tsv), 3 overfull boxes (max 29 pt).

## EDITORIAL, 2 DEC 2026

Job ED7_c (editorial pass; brief `build/scratch_appx/edit_for/P7_S7_k.md`). List A empty.

### Requests
- From P7_S8 (pass 1), records of (GC): obsolete; the records are now unfolded in `res:P7.S8.R08.D1` and the ledger items of `res:P7.S8.R08.ledger` are proved in P7_S8 (L7 to L10). No change here.

### Alignment made with the P7_S7_j edit
- In the introductory paragraph "Local operator systems" (line 15, before `res:P7.S7.R41b.L1`), "(R1) the clause (A11) of the admissibility (res:P7.S7.R41a.D3): Low(j,v,0)" -> "the clause (A9)". In `res:P7.S7.R41a.D3` the clauses are printed (A1) to (A9) (with (A2b), (A2c), (A3b), (A5b)) and Low(j,v,0) is (A9) (Lean conjunct `Formalism.MainNotions.FormalGroupSystem.adm11`, read: for all v and j < mm, LowAt j v 0); P7_S5_e also calls it (A9). Cross-reference fix only, no statement changed.

### Build
`build_section.py ... --name P7_S7_k_ed2`: OK, 20 pages, 0 undefined control sequences, 0 multiply defined labels, 98 undefined references (other files).
