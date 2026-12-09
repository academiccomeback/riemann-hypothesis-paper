# Evidence for chunk P7_S7_h (units P7.S7.R13a, P7.S7.R13b, P7.S7.R13c)

Output: `E:/Riemann Hypothesis/paper/tex/sections/P7_S7_h.tex` (body only, no `\section`).
Build: `python build_section.py sections/P7_S7_h.tex --name P7_S7_h` gives OK, 0 undefined control sequences, 0 multiply defined labels, 58 undefined references (all to results in other chunks), 7 overfull boxes over 10pt (max 18pt).

Note on provenance. Work on this chunk ran across a context reset. Lean declarations marked "(earlier)" were read in the first part of the session; their classification is the one I recorded then. Declarations marked "(re-read)" were opened again after the reset and checked against the text. Lean sources are under `lean-archive/lean/src/Formalism/SharpRestriction/GrowthBounds/` unless stated otherwise.

## P7.S7.R13a: The operator sublattice N_P (proposition; split into L1 to L6)

Labels: `res:P7.S7.R13a.L1` (walk in a cube of lattices), `.L2` (invariant factors, shift, length bound), `.L3` (defect in LP' is non-negative), `.L4` (lattice systems, statement only plus Ledger `res:P7.S7.R13a.L4.ledger`), `.L5` (counting statement for the product module), `.L6` (served sublattice inside the ramified part), `res:P7.S7.R13a` (proposition), `res:P7.S7.R13a.rem`.

- PROOF-READ (earlier): `admissible_family_no_kernel`, `gluing_statement_holds`, `stmt6G`, `LemmaVVolumeGeneral`, `RamifiedSublatticeVolumeOfAdmissible`, `coreT`, `core`, `WalkSharpP.main` (the abstract walk, source of L1), `inverse_shift`, `lengthFromAllBut`, `lengthPart2`, `esymm_clause`, `sat_clause`, `inj_clause`, `theta_kernel_expansion` (which is `instance_of_lemma_J` plus `restJAll`).
- STATEMENT-READ (earlier; these are the ledger entries): `latSys`, `piLattice₂`, `restLocD`, `restNat_proved`, `JDelta`, `jSmith`, `jStep1`, `jLocal`, `jRank`, `restJAll`, `mna_finite`, `restHfin`, `Formalism.L2.G.Model.operators_preserve_lattices`.
- Where the sketch and the Lean disagree:
  1. Clause (iii) (the valuation statement) is substantive in the sketch. For the root it is stated for the zero chain only, where it says nothing (chain constant 0). Remark R13a.rem (b) records this. The valuation statement for the true chain is P7.S7.R41c.
  2. The Lean root also repackages the admission conditions (adm1) to (adm9) together with (i) to (iii). This is recorded in Remark R13a.rem (a). The hypothesis on the local description of N_0 u in the formal statement is never used in its proof.
  3. Hypotheses (H1) to (H4) are named hypotheses. (H2) (operators preserve the lattices) is proved in the formalization; that proof is in the ledger.
- Results used that are not in the unit's deps: P7.S7.R39 (only through the ledger: Smith form in `jSmith`), P2.S4.R01b (m >= 2), P3.S4.R08a ((A2), (A3), (A6)), P7.S1.R03 (definition of N_P), P7.S7.R01.rem.
- Ledger: `res:P7.S7.R13a.L4.ledger` has entry points `latSys`, `piLattice₂`, `restLocD`, `restNat_proved`, `JDelta`, `jSmith`, `jStep1`, `jLocal`, `jRank`, `restJAll`, `mna_finite` and `restHfin`. (H2) is entered with entry point `Formalism.L2.G.Model.operators_preserve_lattices` (Remark R13a.rem (c)).

## P7.S7.R13b: Served-orbit inequality (proposition; Ready C; split into L1 to L6)

Labels: `res:P7.S7.R13b.L1` (numerical conditions (N1) to (N4), statement plus Ledger `res:P7.S7.R13b.L1.ledger`), `.L2` (elementary bounds), `.L3` (odd series), `.L4` (orbit gain bounds), `.L5` (the inequality at a point), `.L6` (from the inequality to the gain bound, plus the bound (eq. noop) for orbits that are not served), `res:P7.S7.R13b`, `res:P7.S7.R13b.rem`.

- PROOF-READ (re-read): `remainingCountingStatement_of_restStar` (LogarithmicSums.lean; C = C1 + 1 with C1 = max(C0, 3, 2K_dl1 + Ce + 1, 4K_dl2)), `caseD_arith` (statement and start of the proof; matches the case p < p0 in L5), `UpperTheory.even_addOrderOf_hP_of_pow_le` (used in L2 (f)).
- STATEMENT-READ (re-read): `NumStar` (all fields; these match (N1) to (N4), with hCD written as 2*3 + 4K_tII + 160C31 + 7 <= C), `StarAt`, `StarAll`, `GainBoundAt`, `GainBoundAll`, `GainBoundAtPairUniform`, `InWin`, `RestStar`, `RemainingCountingStatement`, `star_fam` (statement and first lines), `adm1`, `adm5`, `adm9`, and the definitions `dl`, `g0`, `gU`, `Pr`, `Dp`, `tv`, `tIIf`, `tIf`, `tauP`, `VV`, `Cand`, `Excl`, `capU`, `al`.
- PROOF-READ (earlier): `starAt_D`, `starAt_E`, `starAll_of`, `kinkHH`, `kink`, `gU_lower`, `ask_add_Mn`, `odd_top`, `tsum_pos_add_min`, `tsum_truncated_shift_le`, `noop`, `g_zero_ge_ask_sum`, `orbit_max_le`, `gain_bounds`, `gain_bound_at_of_star`, `gain_bound_all_of_star`, `gainBoundAll_add_one_of_gainBoundAllRequired`, `sum_dl_add_ep_le`, `card_reps_mul_le`, `basics`, `lo_ge_cp`.
- STATEMENT-READ (ledger): `numStar_ev`, `B.facts_ev`, `CStar`.
- STATEMENT PASS (Ready C): the statement was rebuilt from `star_fam` / `StarAt` (part (a)) and `remainingCountingStatement_of_restStar` / `GainBoundAt` (part (b)). Hypotheses were cut down to the clauses the proofs use: size conditions, parameter record, (adm1) with C31, (adm5) at delta = eps/48, (adm9) first clause, and N_m + 1 <= w_flat.
- Where the sketch and the Lean disagree:
  1. The sketch writes the star inequality with A^G. The Lean `StarAt` uses A^P (`askP`, the fills without the shift kappa_j) together with lo_C. A^G enters only in (b), at the cost of C -> C + 1 (`gainBoundAll_add_one_of_gainBoundAllRequired`, via P7.S1.R02).
  2. The sketch's "other orbits" bound is stated for A^G. The Lean bound (`noop`) is the sum of (A^P - lo) <= max(g0, 0) + dl (eq. noop in L6).
  3. The sketch's delta_p is dl(p, t0).
  4. The Lean family statements quantify over `AdmFam` (all admission conditions at every delta > 0). Only the clauses listed in the proposition are used, at delta = eps/48 (Remark R13b.rem).
- Results used that are not in the unit's deps: P7.S1.R01, P7.S1.R01.rem, P7.S1.R02, P7.S1.R03, P3.S4.R07a ((f), (g)), P3.S4.R04a ((Q7)), P3.S4.R03 ((S13), (S16)), P2.S4.R01a, P2.S4.R01b, P2.S1.R01 (frame: odd-order elements have order dividing o), P3.S4.R05, P3.S4.R09.
- Ledger: `res:P7.S7.R13b.L1.ledger` has entry points `numStar_ev` and `B.facts_ev` (the asymptotic proof of (N1) to (N4)).

## P7.S7.R13c: Mean bound for the bad share; existence of a good weight vector (proposition; Ready C)

Labels: `res:P7.S7.R13c.L1` (numerical conditions (M1) to (M6), with a full proof), `.L2` (Hyp_I at served candidates, statement plus Ledger `res:P7.S7.R13c.L2.ledger`), `.L3` (marginal sums over boxes), `res:P7.S7.R13c` ((a) mean bound, (b) good weight vector, (c) the numerical bound `size_alt_alt`), `res:P7.S7.R13c.rem`.

- PROOF-READ (re-read): `second_estimate_and_mean_along_family` (MeanNum.lean 662-686), `rest2`, `restW` (LogarithmicSums.lean), `slopeEstimate_of_lemmaB_slopeLine`, `kappa_nonneg_and_mean_bound`, `kapv_nonneg`, `Sig_nonneg`, `meanLoc_const_le`, `kapIIf_nonneg`, `inBand_of_inBand0`, `box_marg`, `sum_box_product_eq_mean`, `sum_kapv_le`, `sum_Sig_le`, `sum_cand_le`, `markov_ind`, `ZZ_le`, `meanEx_of`, `Icc_ceil_floor_nonempty`, `box_nonempty`, `boxLoc_nonempty` (all in SlopeEstimateOfLemmaBSlopeLine.lean), `weight_condition_of_mean_excess` (main step), `Formalism.L2.GlobalTheoryTheory.Loss7.size_alt_alt` (LocalToGlobal/GlobalTheory/LossRequirementsOfSmallShares.lean 173 onward).
- STATEMENT-READ (re-read): `MeanKappaBound`, `Conclusion2`, `WReq`, `WeightVectorExists`, `cands`, `MeanEx`, `NumMean` (fields kII, kI, second_level_lt_good_bound, Gp, winA, winB, tot, which are (M1) to (M6) here with winA and winB merged into (M5)), `RestHypI`, `HypI` (the fourteen inequalities (I1) to (I14)), `adm8`, `ArchimedeanSignatureMatching` (= (adm4)), `rho`, `rhoB`, `InBand0`, `kapLoc`, `kapv`, `kapIIf`, `Sig`, `winA`, `winB`, `box`, `boxLoc`, `meanLoc`, `FamilyFourthBound`, `RestW`, and the statements of `numMean_ev` and `restHypI_ev`.
- STATEMENT PASS (Ready C): (a) was rebuilt from `MeanKappaBound` / `Conclusion2` through `rest2`, and (b) from `WReq` / `WeightVectorExists` through `restW`. Hypotheses were cut down to those `second_estimate_and_mean_along_family` uses: (adm1), (adm4), (adm5) at eps/48, (adm8), and the size conditions together with the two extra clauses of `TypePrimeSizeConds`. (c) is `size_alt_alt` as stated.
- Where the sketch and the Lean disagree: none in content; the sketch and the Lean agree. The route differs in one place. L1 (`numMean_ev`) is proved here directly from (Z1), (Z2), (Z3), (Z8), the explicit G', M_0, N_1, L_1, L_2, r_G of P3.S4.R07a (f), and the lower bound on La in (adm5). The Lean proof uses asymptotic comparison lemmas (`ev_pow`, `ev_log`) instead (Remark R13c.rem (ii)). The bound used in (b) is NumMean.tot ((M6)), not `size_alt_alt`. (c) is a separate root, outside the proof of (a) and (b).
- Results used that are not in the unit's deps: P3.S4.R05 ((Z1), (Z2), (Z3), (Z8)), P3.S4.R07a ((f), (g): G', M_0, N_1, L_1, L_2, r_G, kappa_II, D_I), P2.S4.R01a, P7.S1.R01.rem, P7.S1.R03, and P7.S7.R13b.L2 (f) (proved in this chunk).
- Ledger: `res:P7.S7.R13c.L2.ledger` has entry point `restHypI_ev` (the proof of Hyp_I at the served candidates p >= p0).

## Ledger entries (summary)

1. P7.S7.R13a.L4 (lattice systems: finiteness of M^na, labels, inclusions, covering). Entry points: `latSys`, `piLattice₂`, `restLocD`, `restNat_proved`, `JDelta`, `jSmith`, `jStep1`, `jLocal`, `jRank`, `restJAll`, `mna_finite`, `restHfin`.
2. P7.S7.R13a (H2), edge operators preserve the lattices. Entry point: `Formalism.L2.G.Model.operators_preserve_lattices`.
3. P7.S7.R13b.L1 (numerical conditions (N1) to (N4)). Entry points: `Formalism.MainNotions.AuxBlock8.Pf.St.numStar_ev`, `Formalism.MainNotions.AuxBlock8.Pf.St.B.facts_ev`.
4. P7.S7.R13c.L2 (Hyp_I at the served candidates). Entry point: `Formalism.MainNotions.AuxBlock8.Pf.restHypI_ev`.

## Pages

Harness page count: 26 pages (`build/P7_S7_h/main.pdf`).

## REVIEW RESPONSES

Referee report: `paper/tex/reviews/P7_S7_h.review.md` (findings numbered as there). Lean re-read by the referee: PROOF-READ `admissible_family_no_kernel`, `gluing_statement_holds`, `stmt6G`, `coreT`, `WalkSharpP.main` (structure, `expo`, `accT`, `top`), `inverse_shift`, `kappa_nonneg`, `kappa_nonneg'`, `saturated_ramified_lattice`, `vKge_zero`, `star_fam`, `starAll_of`, `remainingCountingStatement_of_restStar`, `gainBoundAll_add_one_of_gainBoundAllRequired` (start), `second_estimate_and_mean_along_family`, `weight_condition_of_mean_excess`, `size_alt_alt`, `B.facts_ev` (first 120 lines); STATEMENT-READ `admG1`, `NP`, `yProd`, `vGeLat`, `LatInst.vKge`, `LemmaVVolumeGeneral`, `RamifiedSublatticeVolumeOfAdmissible`, `Conclusion1`, `RestWalk`, `RemainingCountingStatement` (LatticeSystems), `WalkSharp`, `AllButLE`, `prodIdealMap`, `monoOp`, `vertexLabel`, `InvShift`, `InvariantFactorsSubmodule`, `lengthFromAllBut`, `GAtP` (and `Places`, `Level`, `Mna`, `M`, `yv`, `d`, `dna`), `HidaSetting`, `IsEdge`, `LatTied`, `OrbitLatticeBounds`, `LatticeSandwich`, `MLatticeCond`, `adm12`, `AdmF`, `eventually_sizes_admitted`, `TypePrimeSizeConds`, `StarAt`, `StarAll`, `InWin`, `lo`, `fl`, `GainBoundAt`, `GainBoundAtPairUniform`, `GainBoundConstants`, `NumStar`, `CStar`, `SmallB`, `numStar_ev`, `noop`, `orbit_max_le`, `gain_bounds`, `gain_bound_all_of_star`, `adm1`, `adm5`, `adm8`, `adm9`, `ArchimedeanSignatureMatching`, `rho`, `rhoB`, `MeanKappaBound`, `meanLoc`, `boxLoc`, `box`, `winA`, `winB`, `WReq`, `WeightVectorExists`, `MeanEx`, `NumMean`, `numMean_ev`, `HypI`, `RestHypI`, `restHypI_ev`, `ioP`, `Sv`, `operators_preserve_lattices`.

1. (R13a, L4 in the ledger) NOT REPAIRED. L4 remains a declared ledger entry; its entry points (now all in the Lean line of L4: `restJAll`, `ja_restJ`, `latSys`, `piLattice₂`, `restLocD`, `restNat_proved`, `jDelta`, `jSmith`, `jStep1`, `jLocal`, `jRank`, `mna_finite`, `restHfin`) give the route for a later reconstruction (about 3700 lines of LatticeSystems.lean).
2. (notation paragraph) Fixed: completeness and the field of fractions are now derived from the local Frobenius datum of an orbit ((F4), standing assumptions of P7.S7.R01 (a)), with V_G non-empty because the lattice instance maps A to the orbits; |L_v/pL_v| = p^(n'k) cited from P7.S7.R01.rem (iii).
3. (ties) Fixed in (H3), in the conclusion and in the proof of R13a: "for every system of ties as in (A2) with respect to which Y_{x,i} is tied as in (A3)" (Lean: for every `hT : GatTies D` with `LatTied hT X Y`).
4. (Remark R13a.rem (a)) Fixed: the clause list now names the counting statement (L5) and the conclusion of L6 at every local gain datum; the AdmF conjunct is described as containing the size admissions derived from the family axioms. Also (iii) of R13a now says that the uniformiser may be any one.
5. (Lean names in remarks of R13a) Fixed: names removed from Remark R13a.L4.ledger and Remark R13a.rem (and "Lemma J"); the remarks point to the Lean lines; seven entry points added to the Lean line of L4.
6. (letters, R13a) Fixed: L1 uses sans-serif m, index l, cost ct, exponent E', coefficients alpha_g, element z_0; L2 uses N', varphi, xi, beta_l, gamma_l, z, z_*, alpha, sans-serif d, index i; L4, L5, L6 use sans-serif t for the thresholds; the saturation definition, the torsion argument of L5, (v) in the proof of R13a and the inclusion step of L6 use F, F', alpha; the commutation of the edge operators in the notation paragraph uses orbits v, v' (u is the word). Each changed proof was re-checked against `WalkSharpP.main`, `InvShift`/`inverse_shift`, `lengthFromAllBut`, `Conclusion1`, `coreT`.
7. (R13b.L1 in the ledger) Fixed: L1 now has a full proof (bounds (B1) on M_0, G', N_1, L_2, log_p a, D_I, eta, Delta, c_G, b'; then (N1)-(N4)); route follows `B.facts_ev` (comparison with exp(x^(23eps/48))). Ledger entry 3 of the summary above is withdrawn. Remark `res:P7.S7.R13b.L1.ledger` (label kept) is now a remark on the route; it records that the parameter record is not used. Evidence for the new proof: computation shown in the text (INFERRED from the definitions P2.S4.R01a, P3.S4.R03 (S16), P3.S4.R05 (Z1), (Z3), (Z5), (Z14), (Z17), P3.S4.R07a (f), (g) and adm5; same inputs as the Lean proof, STATEMENT-READ for `B.facts_ev` beyond its first 120 lines).
8. (R13b.L2 (a)) Fixed: 0 <= 2 kappa_j = k + (2j-1)(t+1) <= 2 N_m computed inline.
9. (Lean names in Remark R13b.L1.ledger) Fixed with 7.
10. (letters, R13b.L3 (c)) Fixed: i for the even element, lambda for the base, e for dm(y); the use in L5 updated.
11. (R13c.L2 in the ledger) Fixed: L2 now has a full proof of (I1)-(I14) from p >= p0 = k^2 x^26, p < X_flat, (adm4), (adm1) via (M3), (M4), (adm5), (B1) and the hypothesis 4 S_c <= La b'/k. Ledger entry 4 of the summary above is withdrawn. Remark `res:P7.S7.R13c.L2.ledger` (label kept) is now a remark on the route; it lists the hypotheses not used. Evidence: computation shown (INFERRED from the definitions; Lean `restHypI_ev` STATEMENT-READ).
12. (Lean names in Remark R13c.L2.ledger) Fixed with 11.
13. (letters, proof of R13c (b)) Fixed: vartheta = x^(eps/3), summation index l, bound L, M_flat = ceil(X_flat).
14. (duplication) Fixed: the proof of R13c.L1 cites (B1) of the proof of R13b.L1 for N_1, L_2, G' instead of repeating the computation.

Build after repair: `build_section.py sections/P7_S7_h.tex --name P7_S7_h`: OK, 28 pages, 0 undefined control sequences, 0 multiply defined labels, 64 undefined references (all to labels of other chunks), 7 overfull boxes over 10pt (max 18pt).

Ledger entries after repair: (1) P7.S7.R13a.L4 (unchanged); (2) (H2) of P7.S7.R13a, `Formalism.L2.G.Model.operators_preserve_lattices` (unchanged; it is a named hypothesis of R13a, so no proof of this chunk depends on it).


## CLOSURE (closing editor, job P7_S7_g+2, 2026-11-30)

Ledger remark `res:P7.S7.R13a.L4.ledger` (one item: the proof of Lemma R13a.L4).

| item | kind | Lean read | action |
|---|---|---|---|
| R13a.L4 (a): M^na finitely generated | (4) short argument | `mna_finite`, `mna_finite_of`, `RestHfin`, `restHfin` -- PROOF-READ | proof of (a) printed: evaluation at class representatives is injective; H^na(L) finitely generated by P7.S7.R40.L1(a), L2(b); O_G noetherian |
| R13a.L4 (b): the lattice system with (W1), (W2), (W6), the varpi^t inclusions and the covering property | (4) real argument | `restJAll`, `restJAll_of`, `ja_restJ` PROOF-READ (top level); `latSys`, `piLattice₂`, `sysOf`, `delta`, `JDelta`, `JStep1`, `JSmith`, `JBase`, `JLocal`, `JRank`, `RestJ`, `RestLocChain`, `RestNat`, `MBof`, `JBof`, `IsReps`, `predual` (UnramifiedQuadraticSetting.lean l.147), `Formalism.G0.vertexLabel` STATEMENT-READ; bodies of `restLocD`, `restNat_proved`, `jDelta`, `jSmith`, `jStep1`, `jLocal`, `jRank` NOT READ | structured proof of (b) printed in 8 steps following the Lean decomposition: assignment (slots HL, N_src, pre-dual of N_tgt); local chain from P7.S7.R40.L6, L7; (W6) from the integrality of the edge pairing; one-class functions (trivial stabilisers); rank count; Smith step from (LP1)-(LP4) via A.3.4(b) and the map Phi; edge step (y_v of a one-class function is the sum over the edges); local covering with the bad products; assembly by Nakayama. Steps reconstructed from the statements (INFERRED route, checked mathematically) |

The Ledger remark is replaced by the proofs of (a) and (b) and a non-ledger remark under the same label ("The formalization's route"). In R13a.rem (c) the sentence saying that the proof of (H2) is "entered in the ledger (Appendix D) together with R13a.L4.ledger" is rewritten: (H2) is a hypothesis of R13a, discharged in the proof of P7.S8.R08 (its ledger item (L8)). No printed statement changed.

### DELEGATED TO THE FORMALIZATION (new pointers)
- `Formalism.MainNotions.G.LatticeSystems.mna_finite_of` -- PROOF-READ -- argument printed; pointer only.
- `Formalism.MainNotions.G.LatticeSystems.restLocD`, `restNat_proved`, `jDelta`, `jRank`, `jSmith`, `jStep1`, `jLocal`, `ja_restJ` -- STATEMENT-READ (the Props they prove: RestLocChain, RestNat, JDelta, JRank, JSmith, JStep1, JLocal, RestJ) -- "formalized as" cross-references after printed arguments; no argument delegated.

### EDITORS' ITEMS
None addressed to the editors in this evidence file.

Build: `--name P7_S7_h_close`: OK, 30 pages, 0 undefined control sequences, 78 undefined references (other files), 7 overfull boxes > 10pt (max 18pt).

## EDITORIAL, 2 DEC 2026 (job ED7_b)

- **Appendix A:** no entry in the brief for this file.
- **Requests (list B).**
  - P7_S8 pass 2, `res:P7.S7.R13a.rem` (c): (H2) is proved in `res:P7.S8.R08.L7`: applied. The last sentence of (c) now reads "...in this paper it is a hypothesis of the proposition; it is proved for every local gain datum in \cref{res:P7.S8.R08.L7}, which discharges it for the families of Part XIV in the proof of \cref{res:P7.S8.R08}." Checked: R08.L7 asserts y_v M^na_G in M^na_G and y_v M_G in M_G for every v in V_G at every local gain datum (p >= 5), which is (H2); its Lean root `Formalism.L2.G.Model.operators_preserve_lattices` is on the Lean line of R13a.
  - P7_S8 pass 1 (same remark: (H2) as the open item (L4) of the R08 ledger): obsolete, superseded by the pass-2 request above.
  - P13_S6 pass 1 (optional), state clause (i) of `res:P7.S7.R13b.L6` under the weights-in-windows hypothesis alone: not applied (obsolete): the requester says P13.S6.R04.L3 carries this form and nothing depends on the change, and the printed statement has no fault. Lean read: `Formalism.MainNotions.AuxBlock8.Pf.gain_bounds` (sig; on the Lean line of L6) proves 0 <= gain <= 4|Top|a/p for every prime under `InWin` only, so the stronger form is confirmed if a writer wants it.
  - P7_S8 pass 1, (GC): obsolete (unfolded in `res:P7.S8.R08.D1`).
- **Printed statements changed:** none.
- **Build:** `build_section.py ... --name P7_S7_h_ed2`: OK, 30 pp., 0 undefined control sequences, 0 multiply defined labels; 79 undefined references (labels of other files; every cited label exists in some section file). Line ends kept CRLF.
