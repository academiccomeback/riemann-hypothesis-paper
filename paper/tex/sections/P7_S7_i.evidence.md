# Evidence for P7_S7_i (units P7.S7.R13d, P7.S7.R13e, P7.S7.R41)

Chunk 9 of 11 of Part VII, Section 7. File: `paper/tex/sections/P7_S7_i.tex`.
Numbered items written: `res:P7.S7.R13d.L1` (definition: admission conditions), `res:P7.S7.R13d.L1.rem`, `res:P7.S7.R13d.L2`, `res:P7.S7.R13d.L3`, `res:P7.S7.R13d.L4`, `res:P7.S7.R13d` (theorem); `res:P7.S7.R13e.L1`, `res:P7.S7.R13e.L2`, `res:P7.S7.R13e` (proposition), `res:P7.S7.R13e.rem`; `res:P7.S7.R41.L1` (+ ledger remark `res:P7.S7.R41.L1.ledger`), `res:P7.S7.R41.L2`, `res:P7.S7.R41.L3`, `res:P7.S7.R41.L4`, `res:P7.S7.R41` (proposition), `res:P7.S7.R41.ledger`.
Two notation paragraphs precede the units (window, boxes, narrow band, rho; local gain data and the lattices M_G, M^na_G).

---------------------------------------------------------------------------

## P7.S7.R13d  Prime-by-prime gain link (theorem; Origin F; Ready C)

### Lean declarations read
- `Formalism.MainNotions.AuxBlock8.Pf.stmtF` PROOF-READ (= stmtF_of_stmtEF Fm (stmtEF Fm)).
- `...Pf.stmtEF` PROOF-READ; `...Pf.stmtEF_of` PROOF-READ (delta(x)=x^(-eps/2), components g1' with aL,bL via inWin).
- `...Pf.stmtF_of_stmtEF` PROOF-READ.
- `...AuxBlock8.KudlaFamilyStatement`, `AdmF`, `ConclusionOnFamily`, `FamilyClosedForm`, `Stmt`, `ClosedFormOfAdmitted`, `Conclusion1`, `Conclusion2`, `Conclusion0`, `Conclusion₂`, `admitted`, `AConsts`, `adm1`..`adm9`, `HypI`, `ArchimedeanSignatureMatching`, `UnitBoundLowTerm`, `lowU`, `unitBoundAtTwistedPlaces`, `admG1`, `TypePrimeSizeConds`, `BTT`, `primesResidueBelow`, `WReq`, `PointsLemma`, `WeightVectorExists`, `WeightedPrimeSumBound`: all STATEMENT-READ (whole file SmallOrderPrimes.lean read).
- `...Pf.RemainingCountingStatement`, `FamilyAskBounds`, `FamilyFourthBound`, `RestW`, `FamilyFifthBound`, `RestT`, `eps_pos`: STATEMENT-READ / PROOF-READ.
- `...Pf.remainingCountingStatement_of_restStar` PROOF-READ (constant C1=max(C0,3,2K_dl1+Ce+1,4K_dl2), C=C1+1).
- `...Pf.RestStar`, `...Pf.restStar` (= St.star_fam) STATEMENT-READ; `St.star_fam` not opened (it is the content of R13b).
- `...Pf.eventually_adm_of_admFam` PROOF-READ (delta=1, x>x_F).
- `...Pf.gain_bound_all_of_star` PROOF-READ; `...Pf.gain_bound_at_of_star` PROOF-READ (110 lines, all cases).
- `...Pf.As.gainBoundAll_add_one_of_gainBoundAllRequired` PROOF-READ; `As.lo_succ` PROOF-READ (partly, statement + first 40 lines); `As.fl_succ` PROOF-READ.
- NotSingularOfCentral.lean: `GainBoundConstants`, `basics`, `fill_top`, `fill_top_ge`, `fill_ge_one`, `kaJ_nonneg`, `capU_bounds`, `a_bounds`, `two_le_a`, `logb_facts`, `dl_nonneg`, `mem_TT_of_topsOn`, `gam_facts`, `gU_le`, `g_zero_le_gamma_sum`, `Pr_nonneg`, `sum_reps`, `VV_subset_reps`, `bs_nsmul`, `bs_bs`, `card_reps_mul_le`, `card_reps_mul_nP_le`, `sum_Nv`, `card_TT_le_f`, `sum_dl_le`, `fl_nonneg`, `sum_dl_add_ep_le`, `La_nonneg`, `lo_ge_cp`, `lo_nonneg`, `g_zero_ge_ask_sum`, `card_lifts`, `noop`, `orbit_max_le`, `gain_bounds`, `top_small`, `excl_small_of_ge`, `not_excl_of_sg`, `not_singular_of_central`, `hypothesis₂`, `sum_TTP_served`, `hP_ne_zero_of_cand`: all PROOF-READ.
- Conclusion1OfGainBoundAll.lean: `InWin`, `GainBoundAtPairUniform`, `GainBoundAllUniform`, `GainBoundAt`, `GainBoundAll`, `RequiresAll`, `StarAt`, `StarAll`, `inWin_sizeData`, `AdmFam`, `Nm_le_Sc`, `kaJ_le`, `w''_le`, `two_b'_le_a`, `X'_le_X''`, `cand_of_VV_ne`: PROOF-READ.
- TsumTruncatedShiftLe.lean: `summable_geo`, `summable_if_of_le`, `summable_odd`, `tsum_odd`, `max_add_min_eq`, `tsum_pos_add_min`, `tsum_pos_le`, `tsum_truncated_shift_le`: PROOF-READ.
- `Formalism.MainNotions.G.lo`, `G.fl`, `G.cG`, `G.Nm`, `G.La`, `G.L1`, `G.rG`, `G.TTP`, `G.askG`, `G.askP`, `G.gainP`, `G.tauP`, `G.ioP`, `G.Cand`, `G.InBand`, `G.InBand0`, `G.rho`, `G.rhoB`, `G.Nstar`, `G.NplusF`, `G.winA`, `G.winB`, `G.box`, `G.meanLoc`, `G.c0num`, `G.Gp`, `G.goodG'`, `G.goodU`, `G.N1`, `G.hG`, `G.KG`, `G.L2`, `G.Qp`, `G.IsResidueClassZero`, `G.IsSg`, `Formalism.BasicNotions.Scale`, `Scale.A`: STATEMENT-READ.
- `Formalism.MainNotions.loG`, `flG` (the gain-link versions): STATEMENT-READ.

### Disagreements sketch vs Lean
1. The first Lean root `stmtF` states the whole local package `KudlaFamilyStatement` (six conclusions). The sketch states only `Conclusion1`. Following the file order (R13e comes after and has `Conclusion₂` among its roots), the theorem printed is Conclusion1 in the stronger form the proof gives: for every pair of weights in the window (Lean `GainBoundAll`), with delta(x)=x^(-eps/2) explicitly; the full package is stated in Remark `res:P7.S7.R13e.rem`.
2. The "lo" of Conclusion1 is `G.lo`, NOT the `loG` of the gain link P3.S4.R17: G.lo has (c_G+eta) where loG has (S_c+k+eta); G.lo's middle-range pr term is b'/x+eta+C w log x/delta1 + b_o (only one term multiplied by C) where loG has C(b'/x+eta+S_c+(w+t)log x/delta1)+b_o; G.lo uses La(K) and L_1(p) where loG uses La_G and the least power exponent lambda_p. The theorem therefore defines its own `lo°_{C,b_o}` (printed in the statement). fl agrees (`G.fl` = `flG`). The passage from lo° to the gain link's lo is the business of the gain link unit (P7.S8), not of this chunk.
3. The constant C depends on K and (C31, Ce, Cm): RestStar quantifies C0 after all three admission constants; the sketch says nothing; printed "depending only on K and (C31,Ce,Cm)".
4. The sketch's "bo = b^{delta(x)}, delta(x)->0" is made explicit: delta(x)=x^{-eps/2}.

### STATEMENT PASS
- `AuxBlock8.admitted` -> Definition `res:P7.S7.R13d.L1`, clauses (Adm1)..(Adm12) unfolded one by one: adm1 (good orbits: N_v bounds with C31, next top within G', fewer than r_G back-tops), adm2 (|T| window and the bad-top sum BTT), adm3, ArchimedeanSignatureMatching (5 inequalities, printed as 3; the dropped one rho<=x^-2 is implied; Remark (i)), adm5(delta), adm6 (LP' for small primes, all 9 numerical conditions written out), adm7 + HypI (13 conditions written out), adm8, adm9 (a)+(b), unitBoundAtTwistedPlaces (= UnitBoundLowTerm with lowU = -m v_p(D_Gamma(u)); the two-set quantifier VV' ⊆ VVs ⊆ reps is equivalent to V' ⊆ reps because the sum splits back), admG1, TypePrimeSizeConds.
- `AdmF` / `AdmFam` -> "admitted with constants (C31,Ce,Cm)" (end of the Definition).
- `IsBaseWeight`, `IsDominant` -> "dominant base weight for (T,alpha,beta) with slack c" (in the Definition).
- `IsGoodOrbit n' TT L2 KG rG delta1 hG x` -> "good pattern" with parameters (L2,K_G,r_G;delta1,h_G,x) of P2.S4.R05a (2).
- `LPprime` -> LP' of P7.S7.R01 (not unfolded here; defined there).
- `UnramifiedQuadraticSetting`, `HidaSetting` -> P7.S7.R01 (PROOF-READ definitions: Hida = W DVR, p uniformiser, residue p^{n'}, complete, Frobenius congruence, sigma^{n'}=1, iota compatible, j finite, O complete, w^2=p; unramified quadratic = Hida + w irreducible + |O/w| = p^{2n'} + square roots of integers).
- `LatInst.vKge`, `vGeLat`, `vUnit`, `yProd`, `lowFE` -> chain valuation clause of (Adm10), (Adm11): "image under the m-th chain map lies in varpi^{ceil(g v_G(p))} times the integral lattice of level m" (STATEMENT-READ).
- `GAtP`, `Places`, `Level`, `Level.funMod`, `GAtP.M`, `GAtP.Mna`, `Htup`, `HtupW`, `Dl0`, `HtenW`, `deltaL`, `deltaLTw`: unfolded into the notation paragraph "Local gain data and their lattices" (STATEMENT-READ). `H0`/`nablaL` were not displayed by the index; their form is INFERRED by symmetry from `Dl0`/`deltaL` and from the proof of `weylSandwich_of_model` (which unfolds both).
- `M_G` is identified with "the module of integral lattice functions of P7.S1.R03 (8)" — INFERRED (P7.S1 names it so; the Lean `GAtP.M` is what both use).
- Remaining Lean bundles referred to, not unfolded here: the lattice instance, ties, fills, levels, chain (P3.S4.R08a), the local gain datum (P3.S4.R01e (X9)), LP' (P7.S7.R01), the edge operators y_v (P7.S1.R03 (8), Lean `GAtP.yv`/`Level.yv`, read).

### Results used that are not in the unit's deps (deps: P7.S1.R02, P7.S7.R13b, P7.S7.R13c)
P2.S4.R01b (m>=2, k>=m+3), P2.S4.R05a (good patterns), P3.S4.R01e, P3.S4.R03 (S2),(S16), P3.S4.R04a (Q7), P3.S4.R05 (a),(b), P3.S4.R07, P3.S4.R07a, P3.S4.R08a, P3.S4.R09, P3.S4.R16b, P3.S4.R17 (fl), P7.S1.R01 (+ rem), P7.S1.R03 (+ rem), P7.S7.R01. P7.S7.R13c is not used by the proof of R13d (only by the Remark on the local package).

### Route
Follows Lean. The use of R13b is in the Lean form `RestStar`/`StarAt` (sum of A^P, all good orbits of candidates, with +dl on the right); the sketch of R13b writes A^G and "served orbits". The per-orbit-to-per-prime assembly (Lean roots of R13b: `gain_bound_all_of_star`, `gain_bounds`, `orbit_max_le`, and `noop` which is in no unit's roots) is written out here as Lemmas L2-L4 because R13b's sketch states only the per-orbit inequality. If R13b's writer also prints that assembly, Lemmas L3-L4 duplicate it and the editors may cut one copy.
Non-negativity of Sig(p) (needed only in R13e) is taken from P3.S4.R26 (c) instead of Lean's `second_estimate_and_mean_along_family` (.2.1); equivalent.

### Ledger: none for R13d (complete relative to R13b as cited).

---------------------------------------------------------------------------

## P7.S7.R13e  Summed forms inside the local package (proposition; Origin F; Ready C)

### Lean declarations read
- `...Pf.rest3` PROOF-READ; `...Pf.restT` PROOF-READ; `...Pf.G5.latticeChain_succ_of_partial` PROOF-READ; `sum_low` PROOF-READ; `sum_high` PROOF-READ; `inWin_of_box` PROOF-READ; `mul_bound`, `rpow_neg_le_inv`, `rpow_le_inv_of_le_neg_two` PROOF-READ.
- SecondConstantNonneg.lean: `lX`, `PrimeSumNumericFacts`, `first/second/fourth_constant_nonneg`, `cfl_nonneg`, `one_le_X'`, `Sets`, `E1`, `low_le` PROOF-READ.
- DfcHigh.lean: `dropI`, `WReq_iff`, `mem_candF`, `cand_of_mem`, `lp_nonneg`, `Dfc`, `io_le`, `TTP_subset`, `sdiff_le`, `dfc_le`, `dfc_high` PROOF-READ.
- PrimeRpowNegLevelLe.lean: `ceil_bound`, `fin_arith`, `sv_le` (full), `c1`..`c4`, `cfl`, `p0_pos`, `third_constant_nonneg`, `prime_rpow_neg_level_le` PROOF-READ; `lo_bounds`, `fl_bounds` STATEMENT-READ (the bound is re-derived in Lemma L2 (d) directly from the definition of G.lo).
- SummableAndTsumLeTwoMulDivOfLeDivPow.lean: `thW`, `thW_bounds`, `k_ge`, `inWin_le`, `ask_bounds`, `X''_eq`, `thS`, `thS_bounds`, `thS_key`, `ask_high` PROOF-READ; `Sc_facts`, `fillG_ge` STATEMENT-READ (+ first lines).
- PrimeSums.lean: `prB`, `mem_prB`, `card_prB_le`, `sum_log_prB` (Mathlib `Chebyshev.theta_le_log4_mul_x`), `sum_logdiv_prB` PROOF-READ.
- PrimeSumNumericFacts.lean: `NumG5'` STATEMENT-READ, `prime_sum_facts_eventually` STATEMENT-READ (first 60 of 340 lines), `prime_sum_facts_of_scaled` PROOF-READ, `prime_sum_facts_along_family` PROOF-READ.
- ThirdEstimateOfNumericFacts.lean: `NumT` STATEMENT-READ, `inWin_of_boxT`, `sum_le_count`, `third_estimate_of_numeric_facts` PROOF-READ, `third_estimate_along_family` PROOF-READ, `numT_ev` STATEMENT-READ only.
- `Formalism.L2.G.linkG_without_kernels` PROOF-READ (uses components 1, 2, 5 of Conclusion₂: confirms the census note).
- `Formalism.L2.G.packet_statement_closed` PROOF-READ.

### Disagreements sketch vs Lean
1. Sketch: "for a,b in the boxes with WReq: Sum log p max(0, ...) <= 5m|TT|a/x over sets S of inertClass primes" — agrees; Lean's PointsLemma is conditional on GainBoundAll (FamilyFifthBound), printed as hypothesis of (a).
2. Sketch: "for p > X'': Sum log p Sum A^G <= m|TT| a x^{-16}" — Lean requires S of primes of signal or inert class with p > X''; the class is not used in the proof. Printed as in Lean.
3. Sketch: "the floor and offset sums are <= b x^{-100}": the "offset sum" is Sum log p * C(c_G+eta) log_p(2a) (the first summand of lo°), printed explicitly.
4. Root `Conclusion₂` (the six-fold package) is covered by Remark `res:P7.S7.R13e.rem` (assembly of R02, R13c, R13d, R13e; Lean `stmtEF_of`, PROOF-READ).

### STATEMENT PASS
- `PointsLemma` -> (a) of the proposition; `WReq` -> "weight requirement" (Sum over candidates of (log p/p)(2[Sig>x^{-eps}]+4 Sig) <= x^{-9}; `cands` = all candidates since candidates are < X'); `box D (winA)`, `box D (winB)` -> Box_A(W_A), Box_A(W_B) with W_A, W_B of P3.S4.R16b (5) (checked: winA = Icc ceil(a) floor(a+a/(k x^13)), winB = Icc ceil(b') floor(b'+N* x^eps La b'/k)).
- `WeightedPrimeSumBound` -> (b).
- `InWin` -> "in the window" (notation paragraph).

### Route
Follows Lean (low/high split, per-prime bound E1, eight sums, Chebyshev and Mertens-type bounds). Differences: (i) the numerical facts (Lean `prime_sum_facts_eventually`, 340 lines, and `numT_ev`, 216 lines, both only STATEMENT-READ) are proved in Lemma L1 by a different but elementary route: everything is bounded by powers of Upsilon = exp(x^{eps/2}) using the facts of P3.S4.R25a.L2 (Upsilon^20 <= b', k,n,c_G <= Upsilon, X'^{G'} <= Upsilon, ...), plus (Z1),(Z3),(Z8),(Z14) and explicit growth conditions (N1)-(N8). Lean used (Adm5) with delta = eps/48 for La(K); the paper bounds La(K) directly from N_1 <= C_orb log x, so (Adm5) is not needed. (ii) The constants are combined ((c_1+c_fl)(X''+2) bounded once instead of separately). (iii) Sig >= 0 from P3.S4.R26 (c).

### Results used not in deps (deps: P3.S4.R17, P7.S7.R13a, P7.S7.R13c, P7.S7.R13d)
P1.S4.R08 (Chebyshev bound, Step 1), P3.S4.R03, P3.S4.R05, P3.S4.R09, P3.S4.R16b, P3.S4.R25a.L1 (C_orb), P3.S4.R25a.L2, P3.S4.R26 (c), P7.S1.R02, P7.S1.R03. P7.S7.R13a is not used.

### Ledger: none.

---------------------------------------------------------------------------

## P7.S7.R41  Orbit lattice bounds and the lattice sandwich (proposition; Origin F; Ready C; Split REQUIRED)

### Split (lemma list decided from the proof of `linkG_fam_noKer`, lines 253-267)
- L1 = LP' under finite base change (Lean `LPBaseChange`, proof `Model.lpBaseChange`): statement only, LEDGER.
- L2 = orbit lattice bounds at one point (Lean `Joints.linear_programming_input_of_hypotheses`): full proof.
- L3 = exponent bound (Lean `Joints.expBound_of` + `EpDef.le` + spread bound `columnWeight_spread_le`, `gat_ell_le`, `gat_ellWt_le`, `gat_ellWt_lamAt_le`): full proof.
- L4 = lattice sandwich at one point from the model sandwich (Lean `Joints.weyl_sandwich_of_factors`, `weylSandwich_of_model`, `sandwich_of_exponent_clause`): full proof, the model sandwich being a hypothesis.
- Proposition = the three `have`s hLP, h9, hEp of `linkG_fam_noKer`.

### Lean declarations read
- `Formalism.L2.G.linkG_fam_noKer` PROOF-READ; `linkG_without_kernels` PROOF-READ; `admissible_family_no_kernel` PROOF-READ; `zeroCh`, `chainK_zero`, `vKge_zero` PROOF-READ; `hypIAt_ev` PROOF-READ (structure only; its inputs not opened).
- `Joints.linear_programming_input_of_hypotheses` PROOF-READ (88 lines).
- `CornerGLContinuity.OrbitLatticeBounds`, `LatticeSandwich`, `ServiceLowerValuation`, `IMP`, `LatticeGrowthBound'`, `FamilyWindowLogBound`, `WindowLogBound` STATEMENT-READ.
- `TopChoiceBounds.sandwich_of_exponent_clause` STATEMENT-READ (it is adm9 (b) restricted to GatTies; immediate).
- `Joints.StdSubAt`, `LPBaseChange`, `Joints.HypIAt`, `Joints.HypIIAt`, `G.CbLarge`, `G.rho_le_rhoB` (PROOF-READ), `Joints.inBand_of_inBand0` (PROOF-READ), `G.LatTied`, `G.Fills`, `G.LatInst`, `G.Places`, `G.Level`, `G.GAtP`, `G.HidaSetting`, `G.UnramifiedQuadraticSetting`, `G.LPprime`, `G.IsBaseWeight`, `G.IsDominant`, `G.EpDef`: STATEMENT-READ.
- `Joints.weyl_sandwich_of_factors` PROOF-READ; `Joints.weylSandwich_of_model` PROOF-READ; `Joints.WeylSandwichG`, `ModelSandwichG`, `ExpBoundG`, `wExp` STATEMENT-READ; `tensorLat_smul`, `tenV_smul`, `funMod_smul` PROOF-READ; `fk_logb_ge_one` PROOF-READ.
- `Joints.expBound_of` PROOF-READ; `Formalism.BasicNotions.gat_ellWt_lamAt_le`, `gat_ellWt_le`, `gat_ell_le`, `columnWeight_spread_le`, `columnWeight_spread_at_top`, `columnWeight_spread_off_top`, `columnWeight_spread_eq` PROOF-READ (the last: statement and the use of hcW_first/hcW_last); `ParameterChoice'.k_le_a`, `four_le_a`, `Sc_ge`, `kSc_le_a`, `bT_le'`, `SizeData₂.aT_le'` PROOF-READ.
- `Model.modelSandwichG_of_ties` PROOF-READ (= modelSandwichG_of_places of gatHasPlaces_of_ties); `Model.sandwich` (dom 66), `Model.sandwichO` (dom 62): names and dominator sizes only.
- `Model.lpBaseChange` PROOF-READ at top level (splits into lpAt_dom / lpAt_nondom); `lpAt_dom` (130 lines, dom 33) not opened.
- `Joints.hypIIAt_fam` STATEMENT-READ (= hypIIAt_fam_of Fm hCN (family_uniform_constant_holds Fm)); not opened further.

### Disagreements sketch vs Lean
1. Sketch (a): "from R48, R50, the mean bound for kappa and the standard sublattice, the orbit lattice bounds hold". Lean's actual inputs are adm6 (R33 = R50), adm7 (from kapIDefF, i.e. the definition of kappa_I as an infimum, plus R13 = R48), StdSubAt, LPBaseChange, HypIAt, HypIIAt and CbLarge (rho <= rho_B). The mean bound for kappa (adm8) is NOT an input of the orbit lattice bounds. Printed as in Lean.
2. Sketch (b): "e_p <= (C_e+1) f k^2 log_p a with p^{e_p} M^na ⊆ M ⊆ M^na" — agrees with adm9 (a),(b); the exponent is ep(p) = ceil(C_e f k^2 log_p a)_+ (family axiom), C_e >= 1 is a hypothesis (Lean hCe : 1 <= Fm.cX.Ce).
3. The sketch lists deps P2.S1.R07, P2.S4.R03 — not used by the proof as written (the splitting facts are packaged in the ties of P3.S4.R08a; no Behrend set enters). P5.S2.R11 / A.8.5 are used for Delta ⊆ nabla in the model sandwich (ledger item (ii)). P7.S7.R13e is not used.

### STATEMENT PASS
- `OrbitLatticeBounds` -> "orbit lattice bounds" (statement of L2): for tied data, every (u,w,G), every served orbit t0: LP'(r_G(G), ceil(tv)_+, D_p, kappa_v, 8(D_p+1)) for the Hida setting of v(t0) with base weight lambda_{v(t0)}.
- `LatticeSandwich` -> p^{ep(p)} M^na_G ⊆ M_G ⊆ M^na_G (in (Adm9)(b) and (b)).
- `StdSubAt` -> "standard subrings" (hypothesis of L2, unfolded).
- `LPBaseChange` -> statement of L1, unfolded.
- `HypIAt` -> (HI); `HypIIAt` -> (HII) (= the list of numerical hypotheses of (Adm6)), unfolded.
- `CbLarge`/`WindowLogBound` -> N_1 <= K_CN log x.
- `ModelSandwichG`/`WeylSandwichG` -> "model sandwich" p^{e_p(m,lambda)} nabla_O(lambda) ⊆ Delta_O(lambda) ⊆ nabla_O(lambda); `wExp p m lam = N0(m+1) * deF p (m+1) (ellWt lam)` with N0(k)=k(k-1)/2 and deF p k l = Nat.log p (l+k-1) (unfolded in expBound_of) -> e_p(m',lambda) = floor((m'+1)m'/2) floor(log_p(l(lambda)+m')).
- `ExpBoundG` -> first inequality of L3.

### Results used not in deps (deps: P2.S1.R07, P2.S4.R03, P5.S2.R11, P7.S7.R13e, A.8.5)
P3.S4.R01d (I4), P3.S4.R01e (X9), P3.S4.R03 (S3),(S18), P3.S4.R04a (Q3),(Q5),(Q7), P3.S4.R07a (f),(g), P3.S4.R08a (ties, A5), P3.S4.R09, P3.S4.R25a.L1, P7.S7.R01, P7.S7.R13d.L1 (Adm6),(Adm7),(Adm9), P7.S7.R13d.L3 (a), P7.S1.R01, P7.S1.R03.
INFERRED (not checked in Lean beyond `columnWeight_spread_eq`): that the first-minus-last entry of lambda^u_0(rho) is u_1(rho)-u_k(rho)-(k-1) is the content of P3.S4.R01d (I4) as written by that chunk.

### Ledger entries (R41)
1. LP' under finite base change (Lemma `res:P7.S7.R41.L1`): proof not reproduced. Entry point `Formalism.L2.G.Model.lpBaseChange` -> `Formalism.L2.G.Model.lpAt_dom` (130 lines, 33 dominated decls) and `lpAt_nondom`.
2. The model sandwich over O_G: p^{e_p(m_G,lambda)} nabla ⊆ Delta (index bound) for local gain data with tied data; Delta ⊆ nabla is the base change of P5.S2.R11 / A.8.5. Entry point `Formalism.L2.G.Model.modelSandwichG_of_ties` -> `modelSandwichG_of_places`, `Formalism.L2.G.Model.sandwich` (dom 66), `sandwichO` (dom 62).
3. (HII) eventually from the window log bound and the uniform constant of (Adm1): kept as a hypothesis of (a); entry point `Formalism.MainNotions.G.Joints.hypIIAt_fam` -> `hypIIAt_fam_of` (dom 15).
4. (HI) eventually: kept as a hypothesis of (a); discharged in Lean by `Formalism.L2.G.hypIAt_ev` (uses `TopChoiceBounds.family_uniform_constant_holds`, `family_band_ratio_statement`, `family_sizes_bound`, `numMean_ev`, `restHypI_ev`, `windows_of`) inside the proof of the gain link; not a root of this unit.
Also: (Adm6), (Adm7) eventually and the standard subrings eventually are hypotheses of (a) as in Lean (discharged by R33, R13 and the family axiom `Fam.stdSub`).

---------------------------------------------------------------------------

## Build
`python build_section.py .../P7_S7_i.tex --name P7_S7_i`: OK, pages=21, undefined control sequences 0, multiply defined labels 0, undefined references 69 (all to other chunks: P1-P5, P7.S1, P7.S7.R01/R13b/R13c, A.8.5), overfull boxes > 10pt: 8 (max 21pt).
Page count reported by the harness: 21.

---------------------------------------------------------------------------

## REVIEW RESPONSES (referee, review file `paper/tex/reviews/P7_S7_i.review.md`)
- F1 (major, R13d constant): statement now "C >= 0 depending only on eps, K, C31 and Ce"; proof takes C_star = C_star(eps,K,C31) of R13b (a). PROOF-READ: `Pf.St.star_fam` (C0 = max (CStar eps K C31) 0), `remainingCountingStatement_of_restStar` (C = max(C0,3,2K_dl1+Ce+1,4K_dl2)+1).
- F2 (R13b hypotheses, two losses): proof of R13d now derives the hypotheses of R13b (size conditions, N_m+1 <= w_flat, (Adm1) with C31, (Adm5) at delta = eps/48, (Adm9) with Ce, parameter record) from admission at delta = eps/48 and x > x_F, as `star_fam` does; it states that lo_{C,bo} of R13b equals lo° at every candidate (both defined by the same cases for inert p < X_flat).
- F3 (lo° cases): pr° now has cases p < p0 / p0 <= p < X_flat / (p >= p0 and p >= X_flat), or° has p < p0 and p < X_flat / p0 <= p < X_flat / p >= X_flat, exactly as `G.lo`; added: lo° = lo of R13b at p < X_flat, larger by C r_G b' log x when X_flat <= p < p0; proof of R13e.L2 (d) adapted (or° = 0 for p >= X_flat).
- F4 (duplication with chunk h): Lemma R13d.L2 cut (it was R13b.L3 (a),(b)); its two uses now cite R13b.L3 (a) (with the remark that a subseries of a series of non-negative terms is smaller) and R13b.L3 (b); its Lean names moved to the Lean line of R13d.L3. L3, L4 and the proof of R13d kept: chunk h's R13b (b) and R13b.L6 duplicate them, and the editors should cut one copy only (cutting here while chunk h is under separate review could remove both).
- F5 (Remark L1.rem (iii)): rewritten with the correct routing of the twelve clauses.
- F6 (notation): "narrow band" -> "inner band", "in the window" -> "in the windows", HypI -> Hyp_I, as in chunk h; Box_A identified with the box of chunk h.
- F7 (log 0): Hyp_I now says "with log 0 := 0, so that the fifth condition reads 0 <= La(K) when N = 0" (Lean `Real.log 0 = 0`).
- F8 (kappa_I): notation paragraph now says kappa_I is the component of the gain instance X (P3.S4.R07a (c)), fixed in a family by (A5).
- F9 (R13e.L1 route): proof now says the formal verification is a different computation (La(K) through (Adm5)) and that the printed one is self-contained; and that the facts of P3.S4.R25a.L2 used do not involve gain constants. All inequalities of L1 re-verified by the referee.
- F10 (major, Sig >= 0): replaced the appeal to P3.S4.R26 (c)/(A5) (valid only for the family's own instance) by the Lean route (`rest3` <- `second_estimate_and_mean_along_family`.2.1 = `MeanEx`.1 <- `meanEx_of`, adm8, `numMean_ev`, `restHypI_ev`): (Adm8) at candidates p >= p0, with (M3),(M4) of R13c.L1, (Adm4), Hyp_I from R13c.L2 and |tp| = N_v from R13b.L2 (f); kappa_II >= 0 for p < p0. x0 of R13e now also exceeds the thresholds of R13c.L1, R13c.L2 and of admission at delta = eps/48. New dependencies: R13c.L1, R13c.L2 (ledger lemma of chunk h), R13b.L2. Lean line of R13e extended by `second_estimate_and_mean_along_family`, `MeanEx` (STATEMENT-READ; proof structure PROOF-READ).
- F11 (Remark R13e.rem): thresholds now named correctly (admission gives N_m+1 <= w_flat for P7.S1.R02 and the hypotheses of R13c).
- F12 (R41.L2 citation): N_v = |tp| now cited from R13b.L2 (f) (Lean `Nv_eq_card`).
- F13 (ledgers): all Lean names in the ledger remarks written in full; R41 ledger now names `Joints.hypIIAt_ev` and `TopChoiceBounds.family_uniform_constant_holds` and says how (HII) could be reconstructed (PROOF-READ `hypIIAt_fam_of`).
- F14 (overfull boxes): two long inline formulas displayed, `\sloppy` in the two ledger remarks; 3 overfull boxes > 10pt remain (max 16pt).
- F15 (forward use of lo°): definition of lo° moved to a paragraph before R13d.L3; the theorem refers to it.
- Build after repair: `build_section.py ... --name P7_S7_i`: OK, 21 pages, 0 undefined control sequences, 0 multiply defined labels, 87 undefined references (other chunks only).


## CLOSURE (closing editor, job P7_S7_g+2, 2026-11-30)

Ledger remarks: `res:P7.S7.R41.L1.ledger` (1 item) and `res:P7.S7.R41.ledger` (3 items).

| Ledger label | item | kind | Lean read | action |
|---|---|---|---|---|
| R41.L1.ledger | proof of R41.L1 (LP' under finite base change) | (4) real argument | `LPBaseChange` STATEMENT-READ; `lpBaseChange`, `lpAt_dom` PROOF-READ (all 130 lines); `bc_Hten`, `bc_Vsp`, `dual_mem`, `span_muV_top`, `lpAt_nondom` STATEMENT-READ through their use | proof printed: the coefficient map mu sends the P7.S7.R40.L4 bases of HL(L), HL(e) (built from bideterminants with integer coefficients) to the corresponding bases; dual map delta; transfer of N_src, N_tgt, (LP3), (LP4). The remark is kept under the same label, retitled "The formalization's route" |
| R41.ledger | (i) LP' under base change | (4) | as above | now proved (R41.L1) |
| R41.ledger | (ii) model sandwich p^{e_p} nabla in Delta in nabla | (1) written elsewhere | statement of P7.S7.R40.L23 read (label present in P7_S7_e.tex; not yet in label_index.tsv) | proof of R41 (b) cites P7.S7.R40.L23 with h = n = m_G+1, nu = lambda - lambda_last, l = ell(lambda); the exponent is e_p(m_G,lambda); O_G is local with p not a unit (integrality over W_v) |
| R41.ledger | (iii) derivation of (HII) | (3) routine verification | `hypIIAt_fam_of`, `hypIIAt_fam` PROOF-READ; `hypIIAt_ev` PROOF-READ (top level); `HypIIAt`, `numII_ev`, `windows_at`, `CbLarge`, `WindowLogBound`, `FamilyWindowLogBound`, `family_uniform_constant_holds` STATEMENT-READ | new Lemma R41.L5: (HII) holds eventually if eventually N_1 <= K_CN log x and (Adm1) holds with some C_31 > 0; proof one paragraph with pointers |

R41.ledger is retitled "On the inputs of the orbit lattice bounds and the sandwich" (label kept: P7_S8.tex cites it for (HII)) and now says what is proved where. The sentence after the Lean line of R41 is updated.

### DELEGATED TO THE FORMALIZATION (new pointers)
- `Formalism.MainNotions.G.Joints.hypIIAt_ev` -- PROOF-READ (top level: asymptotic comparisons `ev_pow`, `ev_log`, and the two lemmas below) -- eventual inequalities between explicit powers of x and of log x.
- `Formalism.MainNotions.G.Joints.numII_ev` -- STATEMENT-READ (250 lines; NumII from the size conditions, n' >= x^{eps/4} and N >= n' delta_1/(C_31 log x)) -- numerical comparisons.
- `Formalism.MainNotions.G.Joints.windows_at` -- STATEMENT-READ (52 lines) -- standard weights at the tops lie in the windows with the margins, from the size conditions and rho <= 1/7.

### EDITORS' ITEMS
- Duplication of R13d.L3/L4 (this file) with R13b.L2/L6 (P7_S7_h): dismissed -- the closing pass keeps all labels; the two copies are correct and not identical (R13d.L3 uses lo°).

Build: `--name P7_S7_i_close`: OK, 23 pages, 0 undefined control sequences, 105 undefined references (other files), 4 overfull boxes > 10pt (max 19pt).
