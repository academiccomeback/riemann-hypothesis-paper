# Evidence for P2_S2_b.tex (units P2.S2.R17 to P2.S2.R17k, file order)

Chunk 2 of 3 of P2.S2 "Prime number theory in the form used". 12 units. No unit of the chunk is Ready C or D, none carries "Split REQUIRED" or a tracing queue, so no STATEMENT PASS and no split lemmas were needed. No ledger entries: every step of every printed proof was reconstructed.

Marks: PROOF-READ = Lean proof body read and the text follows it; STATEMENT-READ = only the statement read; INFERRED = not read.

---

## P2.S2.R17 (theorem, Origin C, mode cite) A small prime = 1 mod M

- PROOF-READ: `UpperTheory.T3.exists_three_primes_one_mod_le_rpow` (whole, 61 lines: the corollary (ii), with C8 = (1 + (2A + (2A+2)A)) A; the printed proof of (ii) follows it step by step); `UpperTheory.T3.smallOne` (1 line, `smallOne_of primesInProgressions_relativeError`); `UpperTheory.T3.smallOne_of` (whole, 91 lines; used only for the unnumbered paragraph "route of the formalization": K = N0^2, Y = (4M)^K, prime in (Y, 2Y], A = 3K + 1, p = 3 for M = 2); `GlobalTheory.Lin.primesRel_holds` (whole, 30 lines: assembly of `GlobalTheory.T.exceptionalDirichletZero_unique_zeroFreeRegion`, `GlobalTheory.T.chebyshevPsiProgression_relative_error`, `GlobalTheory.T.primeCount_relative_error_of_psi_relative_error`); `UpperTheory.Lit.linnik` (whole; off the SmallOne path).
- STATEMENT-READ: `UpperTheory.T3.SmallOne`, `GlobalTheory.EX.SmallPrimeOne` (identical definitions); `GlobalTheory.Lin.PrimesRel`, `GlobalTheory.Lin.IsExc`, `GlobalTheory.Lin.ExcData`, `Formalism.HermitianLattices.GL2PrimeSums.Emain`, `...GL2PrimeSums.Li` (= integral from 2 to X of 1/log), `...GL2PrimeSums.rhoErr`, `...GL2PrimeSums.PrimesAPInterval`; `GlobalTheory.Lin.primesAPInterval_of_primesRel`, `GlobalTheory.EX.smallPrimeOne_of_primesRel`, `GlobalTheory.T.primesInProgressions_relativeError`, `GlobalTheory.Lin.LogFree.zero_density`, `GlobalTheory.Lin.PsiRel.psiAP_relative`, `GlobalTheory.Published.Linnik`.
- Comparison with the cited theorem (W4): `GlobalTheory.Published.Linnik` is "exists C, L > 0, for all coprime a, q >= 1: least prime = a mod q is <= C q^L", Linnik's theorem as published (A.2.8). The Lean statement `SmallOne` (exists A >= 1, for all M >= 2, a prime p = 1 mod M with p <= M^A) follows from it by the conversion printed in the proof (A = max(1, L + max(0, log2 C))). No mismatch; origin C kept.
- DISAGREEMENT (root check, W1/W7): the first Lean root `GlobalTheory.Lin.primesRel_holds` states `PrimesRel` (prime number theorem in progressions with relative error, all M >= 3, X >= M^{c2}, one exceptional real character, 1 - beta >= cS/(M^2 log M)), not the statement of the sketch. Following the note of P2.S2.R15 ("state once"), PrimesRel is not printed as a numbered statement in this chunk; it is described precisely in the unnumbered paragraph after the proof. Editors: decide whether PrimesRel is to be printed (in R15 or here). Also `LogFree.zero_density` and `PsiRel.psiAP_relative` are internal to the proof of PrimesRel and are not used by the printed (cited) proof.
- deps listed but not used in the printed proof: P2.S2.R03, P2.S2.R15 (R15 is only mentioned in the paragraph on the formal route). Results used not in deps: none.
- Notation (after review): the exponent of (ii) is printed as C_Lin (Lean `C8` of `exists_three_primes_one_mod_le_rpow`), absolute. STATEMENT-READ `UpperTheory.T3.levelData` (the only user in the cone): its `C8` is existential before `eps`, i.e. absolute (level 0), whereas C.4 level 6 calls C_8 a host-supply constant >= C_0' = J + o + 8 N_psi. Editors: state how the level-6 C_8 is chosen relative to C_Lin (e.g. C_8 >= max(C_Lin, C_0')); not checked here. Linnik's constants are c', L' (exponent e'); the constants of PrimesRel in the route paragraph are c_E (Lean c1 <= 1/8), c_X (c2), c_R (c3), c_S (cS); residue b', square K' (Lean K = N^2).
- \Lean line reordered (after review): it now starts with `UpperTheory.T3.smallOne` (the statement (i)), `UpperTheory.T3.SmallOne`, `UpperTheory.T3.exists_three_primes_one_mod_le_rpow` ((ii)); all ten lean_roots are kept.

## P2.S2.R17a (definition, Origin F)

- PROOF-READ (definitions read in full): `GlobalTheory.Hk.LFam` (21 fields), `.aChi`, `.lamChi`, `.res`, `.mel`, `.F`, `.psi`, `.ell`, `.ExcZ`, `.two_lt_ell`, `.half_lt_re_of_region` (file `.../GlobalTwisting/LamIdealOfNotPrimePow.lean` lines 1-88); `GlobalTheory.Hk.RealChar.a_le` (proof: alpha(g,n) <= 14n, printed as (eq:R17a-14n)); `GlobalTheory.Hk.RayCont.norm_rem_le` (proof: the twisted count bound 10 B sqrt(y), printed as (eq:R17a-count) in the form 10|G| sqrt(y) <= 10 B sqrt(y)).
- Lean totality made explicit: `mel`, `F` are defined in the paper on Re s > 1/2 only; (F4) uses `tsum` in Lean, the series converges by (eq:R17a-14n); `ExcZ` has no restriction on the constant c, the paper restricts to 0 < c0 <= 1 as in the sketch. (F6), (F7) are stated for n >= 1 (trivial at n = 0 in Lean).
- Sketch and Lean agree. The remark after the definition (which axioms are used where in this chunk) is checked against the proofs of R17b-R17k read below; only the first inequality of (F7) is used (in R17j, `(𝓕.sq χ hχ n).1`).

## P2.S2.R17b (lemma, Origin F)

- PROOF-READ: whole file `RayClassLFunctionFamilyContinuationGrowth.lean` lines 1-250: `mellin_indicator_eq`, `norm_indicator_le`, `differentiableAt_integral`, `norm_integrand_le`, `integrableOn_integrand`, `norm_integral_le`, `res_eq`, `norm_rem_le`, `measurable_rem`, `differentiableAt_mel`, `norm_mel_le`, `sum_norm_isBigO`, `LSeries_eq`, `norm_res_le`, `conj_res`, `conj_aChi`, `mel_conj`, `continuation_growth`. `GlobalTheory.T.rayClassLFunctionFamily_continuation_growth` is an `exact` restatement (read).
- Route: Lean proves holomorphy via Mathlib's `mellin_differentiableAt_of_isBigO_rpow`; the paper quotes the theorem on holomorphic parameter integrals with an integrable majorant (equivalent). Abel summation (Lean: `LSeries_eq_mul_integral'`) is written out. Constants as in Lean (|mel| <= 10B/(Re s - 1/2) <= 200B, |res| <= 4B, 204 <= 300).
- (iv) is stated in Lean for all s (total functions); the paper restricts to Re s > 1/2.
- The sketch's INFERRED "only (F1)-(F3) are used" is confirmed.

## P2.S2.R17c (lemma, Origin F)

- PROOF-READ: whole file `RayClassFamilyLogDerivReGtOne.lean` (297 lines): `absc_lt`, `hasDerivAt_of_conv`, `logMul_div`, the two private summability lemmas, `absc_div_lt`, `eq_exp_of_conv`, `summable_of_le`, `norm_ge_of_conv`, `norm_lamChi_le`, `aChi_one`, `conv_chi`, `logDeriv_F`; `GlobalTheory.LLower.norm_LSeries_le` (proof read). STATEMENT-READ: `GlobalTheory.LLower.tsum_one_div_rpow_le` (zeta(sigma) <= sigma/(sigma-1)).
- The sketch's INFERRED route is confirmed: L-series = exp(sum lambda_chi(n)/log n n^{-s}) (`eq_exp_of_conv`: derivative of L e^{-H} vanishes, limit sigma -> infinity), |H| <= 2 log zeta(sigma), zeta(sigma) = exp(sum Lambda/log n n^{-sigma}) by the same lemma with (1, Lambda) and `vonMangoldt_sum`.
- References (after review): Apostol, Introduction to Analytic Number Theory, Theorem 11.12 (holomorphy and termwise differentiation of a Dirichlet series in its half-plane of convergence), Theorem 11.5 (product of absolutely convergent Dirichlet series), Theorem 11.7 (Euler product). Theorem numbers quoted from memory: RefCheck pending (editors to verify against the book).
- Different but equivalent route (after review): log zeta(sigma) = sum Lambda(n)/log n n^{-sigma} is now taken from the Euler product (one line) instead of Lean's re-use of `eq_exp_of_conv` with (1, Lambda) and `vonMangoldt_sum`; the bound zeta(sigma) <= sigma/(sigma-1) is Lean's `LLower.norm_LSeries_le` / `tsum_one_div_rpow_le`. The exponential formula for L_chi (which has no Euler product) still follows Lean.
- (i) now cites R17a, where the absolute convergence of D_chi and |lambda_chi(n)| <= 2 Lambda(n) (Lean `norm_lamChi_le`, PROOF-READ) are proved (eq:R17a-lam).

## P2.S2.R17d (lemma, Origin F)

- PROOF-READ: whole file `RayClassLFunctionFamilyLogDerivPositivity.lean` (106 lines): `norm_lamChi_le`, `summable_lamChi`, `hasSum_re`, `hasSum_re₀`, `w_nonneg`, `pm_one`, `trig`, `positivity`. `GlobalTheory.T.rayClassLFunctionFamily_logDeriv_positivity` is an `exact` restatement.
- Sketch confirmed (only (F5) is used).

## P2.S2.R17e (lemma, Origin F)

- PROOF-READ: whole file `NormOneSubConjMul.lean` (244 lines): `exists_factor_one`, `exists_factor`, `norm_logDeriv_le`, `norm_le_of_sphere`, `norm_one_sub_conj_mul`, `main`. STATEMENT-READ: `GlobalTheory.FactorOrderExistence.exists_factor_order` (factorisation at a zero of finite order; Mathlib level).
- The constant is printed explicitly as in Lean: C = 1/c1 + A(1 + c2/c1), c1 = -log rho2, c2 = -log(1 - rho2), A = 8 rho2/(rho2 - rho1)^2. Mathlib inputs used by Lean and quoted by name in the text: Borel-Caratheodory (`Complex.borelCaratheodory_zero`), Cauchy's estimate (`Complex.norm_deriv_le_of_forall_mem_sphere_norm_le`), maximum modulus, identity theorem.
- RefCheck pending (from the note): the lemma is classical (Landau; Titchmarsh, Montgomery-Vaughan Lemma 6.3, references quoted from memory in the blueprint note, not verified); the paper proves it in full following Lean, so no Appendix A entry is needed. Borel-Caratheodory is now cited as Titchmarsh, The Theory of Functions, 2nd ed., section 5.5 (section number from the referee and from memory; to verify), in its closed-disc form, applied on |u| <= R'' < R' with R'' -> R' (Mathlib's `Complex.borelCaratheodory_zero` is the open-ball form used by Lean).
- Step 2 (after review): finiteness and finite orders now argued on a disc |z| < 1 + eta (compactness), connected and open, with phi not identically 0, then Bolzano-Weierstrass on |z| <= rho_2. Lean (PROOF-READ, `main` lines 143-155) uses `AnalyticOnNhd` on the preconnected closed ball (`preimage_zero_mem_codiscreteWithin`, `finite_sdiff_of_mem_codiscreteWithin`, `analyticOrderAt_ne_top_of_isPreconnected`): equivalent.
- Function renamed phi (f is a reserved letter, C.1). Notation (after review): ord_w phi throughout (no m_w), constants c_rho, c'_rho (Lean c1, c2), the growth exponent H (Lean K).

## P2.S2.R17f (lemma, Origin F)

- PROOF-READ: whole file `RayClassLFunctionLogDerivLocalFormula.lean` lines 1-157 (`analyticOrderNatAt_comp_affine`, `logDeriv_local`), including the 80 lines on the transport of zeros and orders not read by the statement pass. `GlobalTheory.T.rayClassLFunction_logDeriv_local_formula` is an `exact` restatement.
- Constant: C_loc = 12 C(5/7, 6/7) as in Lean; the numerical steps (|phi(0)| >= 1/100, M/|phi(0)| <= X^7, 1 + L <= 8 ell(t), factor 10/7 * 8 <= 12) follow Lean.
- Note for the editors (from the unit's note, unchanged): ROOT CONFLICT, `GlobalTheory.HkLocal.logDeriv_local` is wrongly listed as a root of P1.S2.R13.

## P2.S2.R17g (lemma, Origin F)

- PROOF-READ: whole file `RayClassLFunctionZeroFreeRegion.lean` (314 lines): `re_one_div`, `re_le_one`, `one_le_order`, `re_LSeries_le`, `one_le_ell`, `ell_zero_le`, `ell_two_le`, `pole_le`, the private norm lemma, `inv_le_ell` (142 lines, not read by the statement pass), `zero_free_region`. `GlobalTheory.T.rayClassLFunction_zero_free_region` is an `exact` restatement.
- STATEMENT CHANGE (carried root): part (i) prints the root `re_LSeries_le` in a slightly more general form: sigma - 1 in (0, 3/4] instead of a in (0, 1/2], and the sum over S weighted by the orders. Lean's proof uses a <= 1/2 only to get |sigma - 5/4| <= 1/2, which holds for sigma - 1 <= 3/4, and drops the orders using ord >= 1 (`one_le_order`); the weighted form is what the proof gives before that step. The general form contains `GlobalTheory.Hk.RealZero.exists_bound` (root of R17h) as the case t = 0. Part (ii) is the sketch's statement.
- Constants as in Lean: K = 300 C_loc, c = 1/(4K + 400), printed C_zf (renamed from K_zf after review: K is the imaginary quadratic field) and c_zf. Step A is `inv_le_ell` (cases chi real with |gamma| < 30 tau: conjugate zero, sigma = 1 + 60 tau, 60/(4621 tau) lower bound; otherwise sigma = 1 + 6 tau, the 3-4-1 inequality, pole bound 1/(156 tau)); the paper writes the resulting numerical factors (216, 229) explicitly, both <= 300 as in Lean. Step B is `zero_free_region`. The hypothesis Re s >= 3/4 is unused (bound with `_` in Lean); kept in the statement.
- Local letters: tau, eta instead of Lean's epsilon, delta (epsilon is reserved, delta_chi is the Kronecker symbol).

## P2.S2.R17h (lemma, Origin F)

- PROOF-READ: whole file `RayClassLFunctionUniqueSimpleExceptionalZero.lean` (261 lines): `order_ne_top`, `le_order`, `re_le_one`, the two private lemmas, `exists_bound`, `term_lemma_3`, `false_of_le_of_mul_hundred_mul_add_one_eq_one`, `main` (124 lines, of which the statement pass read 65). `GlobalTheory.T.rayClassLFunction_unique_simple_exceptional_zero` is an `exact` restatement.
- Constants as in Lean: c = 1/(100(C_loc + 1)), sigma = 1 + 2c/ell(0); the case analysis (chi = chi' with a double zero or two zeros; chi != chi' with one trivial; both non-trivial with the four-term inequality) follows `main`.
- Different but equivalent route: (eq:R17h-bound) (Lean `exists_bound`, proved there directly from R17f and R17c) is obtained as the case t = 0 of R17g (i), whose proof is the same argument. RESULT USED NOT IN deps: P2.S2.R17g (it precedes R17h in file order, so the order check is not affected).
- Derivative written (F_chi)'(beta) to separate it from the second character chi'.

## P2.S2.R17i (lemma, Origin F)

- PROOF-READ: whole file `ExpSumBounds.lean` (294 lines): `integral_mul_exp_neg_Ioi`, `tsum_exp_eq_integral`, `integral_mul_exp_neg_sq`, `integral_integral_exp_kernel`, `LFam.a_le_mul`, `summable_nat_mul_exp_neg`, `LFam.norm_chi`, `LFam.norm_aChi_le`, `LFam.res_eq_sum`, `LFam.summable_norm_aChi_exp`, `LFam.norm_theta_large`, `LFam.norm_theta_small`, `LFam.norm_sum_aChi_sub_le`, `LFam.integral_theta`, `LFam.exp_sum_bounds`. `GlobalTheory.T.tsum_exp_mul_aChi_bounds` is an `exact` restatement.
- Constant as in Lean: C = 2S + 4, S = 14 sum n e^{-n/2}.
- The sketch's INFERRED route for the integral identity ("convergence from (F3) by partial summation") is replaced by Lean's actual route: theta_chi(t) = integral of A_chi(y) t e^{-ty} over (1, infinity) (`tsum_exp_eq_integral`), then Fubini with the kernel (`integral_integral_exp_kernel`, integrable since |A_chi(y)| <= 10B sqrt y).
- Integrability of theta_chi on (0, infinity) is not asserted by the Lean statement (Bochner integral convention); the paper states it and proves it by Tonelli-Fubini from the same majorant (Lean obtains it at the place of use, `RealChar.integrableOn_of_bounds`, read).

## P2.S2.R17j (proposition, Origin F)

- PROOF-READ: whole file `NormRayClassFamilyFOneGeOfRealCharacter.lean` (427 lines), including `hasSum_pairs` and the rewriting lemmas of lines 110-170 not read by the statement pass: `kerW`, `besW`, `kerW_pos`, `kerW_le`, `integrableOn_kerW`, `besW_nonneg`, `besW_le`, `besW_one_le`, `besW_one_pos`, `scale_eq`, `scale_integrable`, `scale_integral`, `th`, `summable_th`, `hasSum_pairs`, `besW_le_integral`, `wt`, `integrableOn_wt`, `min_le_sqrt`, `integrableOn_of_bounds`, `integral_le`, `bRe`, `chi_real`, `aChi_eq`, `a_le`, `bRe_le`, `bRe_one`, `th_eq`, `norm_F_one_ge`. `GlobalTheory.T.norm_rayClassFamily_F_one_ge_of_real_character` is an `exact` restatement.
- Lean statement: exists A, c > 0 with c/B^A <= |F_chi(1)|; the proof takes A = 45, c = min(1, delta^2 w0/8), delta = min(1, w0/(2(C^2 K + 1))), K = integral of wt. The paper prints the exponent 45 explicitly (sketch: "The proof gives A = 45"), and computes K = Q0 = 8/3 (Lean leaves it as an integral; the value is not used). Kernel bound K(y) <= 12/y^3 (Lean: G = 6 Gamma(3)).
- Only the first inequality of (F7) is used (`(𝓕.sq χ hχ n).1`).
- After review: E renamed E_theta (E is the host field); the commentary sentence moved after the proof; F_chi(1) stated to be real (Lean `hF`: F chi 1 = ((integral of th (bRe F chi)) : C), a real integral; PROOF-READ lines 393-397).

## P2.S2.R17k (lemma, Origin F)

- PROOF-READ: whole file `ExistsRayClassLFunctionRealZeroFarFromOne.lean` (79 lines): `LFam.norm_deriv_F_le_near_one`, `LFam.real_zero_far_from_one`. `GlobalTheory.T.exists_rayClassLFunction_real_zero_far_from_one` is an `exact` restatement.
- Lean statement: exists A, c; the proof takes (A' + 1, c'/18000) with (A', c') from R17j; the paper prints A_beta = 46 (named after review) and c_beta = c_F/18000 (sketch agrees).

---

## Summary for the editors

- Disagreements sketch/Lean: R17 (first root states PrimesRel, see above); R17g (part (i) added, carried root `re_LSeries_le`, generalised to also contain R17h's `exists_bound`).
- Results used not in deps: R17h uses R17g (i).
- deps not used: R17 does not use P2.S2.R03, P2.S2.R15.
- Notation choices: phi for the function of R17e (f reserved); tau, eta for the small parameters of R17g (epsilon reserved); constants named C_Lin (R17), c_rho, c'_rho, H (R17e), C_loc (R17f), C_zf, c_zf (R17g), c_ex (R17h), C_theta (R17i), c_F, E_theta (R17j), c_beta, A_beta = 46 (R17k); kernel calligraphic K, Q0 = 8/3, w0 = K(1) in R17j. The letters n, t, r_chi, ell(t), psi(y, chi) are used as in the approved sketches although n, t, r, psi have fixed meanings in C.1/C.2.
- Cross-chunk (for the writer of P2_S2_c and the editors; not editable here): P2_S2_c.tex (R17l and later) calls the constants of this chunk C_f (R17f; here C_loc), c_g (R17g; here c_zf), c_h (R17h; here c_ex), (A, c) = (A_9, c_k) of R17k (here A_beta = 46, c_beta). It should read: C_loc, c_zf, c_ex, and "A_9 = A_beta = 46, c_9 = min(c_beta, 1)".
- Ledger entries: none.
- Build: `build_section.py` OK, 0 undefined control sequences, 0 multiply defined labels, undefined references only to other chunks (res:A.2.8, res:P2.S2.R15 (twice), res:P2.S2.R20), no overfull box above 10pt (max 8pt).

Page count reported by the harness: 13 pages.

---

## REVIEW RESPONSES (review P2_S2_b.review.md, 12 findings)

1. R17 root order: FIXED in the text: the \Lean line now starts with `UpperTheory.T3.smallOne, UpperTheory.T3.SmallOne, UpperTheory.T3.exists_three_primes_one_mod_le_rpow` (signatures re-read: `smallOne : SmallOne`, `SmallOne` = exists A >= 1, all M >= 2, prime p, p % M = 1, p <= M^A); all ten roots kept. EDITORIAL (blueprint, not editable here): reorder lean_roots accordingly; move `primesRel_holds`, `primesInProgressions_relativeError`, `LogFree.zero_density`, `PsiRel.psiAP_relative`, `smallOne_of`, `smallPrimeOne_of_primesRel` to the unit printing PrimesRel (R15) or Appendix B; drop deps P2.S2.R03, P2.S2.R15 (unused by the cited proof).
2. R17 W6 clashes: FIXED. C_8 -> C_Lin (stated absolute), e_L, c_L -> e', c' (and Linnik's exponent L -> L'), b -> b', K -> K' in the route paragraph; the PrimesRel constants c_1, c_2, c_3 there (which also clash with the level-7 c_1, c_2 of C.4) renamed c_E, c_X, c_R. Relation of the level-6 C_8 to C_Lin left to the editors (Lean `levelData` takes C8 absolute; see R17 entry).
3. R17 route paragraph range: FIXED, with a more precise wording than the one proposed. The proposed "a wider range than that of R15" is not literally true: PrimesRel needs X >= M^{c_X}, R15 needs log X >= C_0 log M log(log M + 2), and the former contains the latter only when C_0 log(log M + 2) >= c_X (constants existential; e.g. not for small M if c_X is large). The text now says: valid for every M >= 3 (not only 8 | M) and every X >= M^{c_X}; this range contains that of R15 for every M with C_0 log(log M + 2) >= c_X. (Re-read: `GlobalTheory.Lin.PrimesRel`, `IsExc`, `ExcData`, `Emain`, `Li`.)
4. R17a convergence of D_chi: FIXED. R17a now proves absolute convergence for Re s > 1 via (eq:R17a-lam) |lambda_chi(n)| <= sum_g lambda(g,n) <= 2 Lambda(n) <= 2 log n (re-read Lean `norm_lamChi_le`, field `lam_le`) and lambda_chi(1) = 0; R17c(i) cites it.
5. R17c density/W3: FIXED. The zeta re-derivation is replaced by one line from the Euler product (log zeta(sigma) = sum_p sum_k p^{-k sigma}/k = sum Lambda(n)/log n n^{-sigma}); the exponential formula for L_chi is kept. References now Apostol Theorems 11.12, 11.5, 11.7 (no Appendix A entry exists for these; the blueprint is not editable here; numbers from memory, RefCheck pending).
6. R17e Step 2: FIXED as proposed: holomorphy on |z| < 1 + eta by compactness, connected open disc, phi not identically 0, zeros without accumulation point and of finite order; Z finite by Bolzano-Weierstrass in |z| <= rho_2. Re-read Lean `main` lines 143-156.
7. R17e reference and notation: FIXED. Borel-Caratheodory cited as Titchmarsh, The Theory of Functions, 2nd ed., section 5.5 (with the passage from the closed-disc form to the open disc made explicit); m_w -> ord_w phi everywhere; c_1, c_2 -> c_rho, c'_rho; K -> H in R17e, and K_zf -> C_zf in R17g. Re-read `norm_logDeriv_le` (uses `Complex.borelCaratheodory_zero`, Cauchy estimate on radius (R - r)/2).
8. R17g part (i) not in sketch: EDITORIAL, no text change (as requested). Editors: add part (i) (weighted form of `re_LSeries_le`, 1 < sigma <= 7/4, S subset of Z_t) to the sketch of P2.S2.R17g. Re-read `re_LSeries_le`: proof covers sigma - 1 <= 3/4 (it only uses |sigma - 5/4| <= 1/2).
9. R17g parenthesis: FIXED: "(Of the hypothesis Re s >= 3/4 only Re s > 1/2 is used, so that F_chi(s) is defined.)" Re-read `zero_free_region`: the hypothesis is bound with `_`.
10. R17h deps: EDITORIAL, no text change (as requested). Editors: add P2.S2.R17g to the deps of P2.S2.R17h (file order unaffected).
11. R17j: FIXED. Commentary sentence moved after the proof, now stating that only the first inequality of (F7) is used; E -> E_theta; added that F_chi(1) is real (theta_chi real-valued, F_chi(1) = integral of theta_chi by R17i(ii)). The calligraphic J(v) is kept (distinct from the level-6 J of C.4 by its font; local to the proof).
12. R17k cross-chunk: FIXED on this side: the exponent is named A_beta = 46 and the statement reads 1 - beta >= c_beta B^{-A_beta}. P2_S2_c.tex is another agent's file and was not edited; required edit there: use C_loc, c_zf, c_ex, c_beta, A_beta (R17l: A_9 = A_beta = 46, c_9 = min(c_beta, 1)).


---

## REVIEW 2 (PASS 3)

Independent proof-level second read of all 12 numbered results (`res:P2.S2.R17` to `res:P2.S2.R17k`), auditing every Lean root, proof body, intermediate bound, numerical constant, domain/totality convention, cross-reference, and `\LeanRef` pointer. All 47 `\Lean` roots were batch-checked via `rhq.py sig` (0 invalid); there are 0 `\LeanRef` pointers in `P2_S2_b.tex`, 0 non-ASCII characters, and 0 missing cross-references (all 23 unique referenced labels verified locally or in `label_index.tsv`).

### Lean declarations read in Pass 3

- **P2.S2.R17**:
  - PROOF-READ: `UpperTheory.T3.exists_three_primes_one_mod_le_rpow` (lines 10-71), `UpperTheory.T3.smallOne` (lines 7-8), `UpperTheory.T3.smallOne_of` (lines 8-99), `GlobalTheory.Lin.primesRel_holds` (lines 22-52).
  - STATEMENT-READ: `UpperTheory.T3.SmallOne`, `GlobalTheory.EX.SmallPrimeOne`, `GlobalTheory.EX.smallPrimeOne_of_primesRel`, `GlobalTheory.T.primesInProgressions_relativeError`, `GlobalTheory.Lin.PrimesRel`, `GlobalTheory.Lin.IsExc`, `GlobalTheory.Lin.ExcData`, `GlobalTheory.Lin.LogFree.zero_density`, `GlobalTheory.Lin.PsiRel.psiAP_relative`, `GlobalTheory.Published.Linnik`, `Formalism.HermitianLattices.GL2PrimeSums.Emain`, `Formalism.HermitianLattices.GL2PrimeSums.Li`.
- **P2.S2.R17a**:
  - PROOF-READ: `GlobalTheory.Hk.LFam` (all 21 fields), `.aChi`, `.lamChi`, `.res`, `.mel`, `.F`, `.psi`, `.ell`, `.ExcZ`, `.two_lt_ell`, `.half_lt_re_of_region` (`LamIdealOfNotPrimePow.lean` lines 12-87).
- **P2.S2.R17b**:
  - PROOF-READ: entire file `RayClassLFunctionFamilyContinuationGrowth.lean` (lines 1-251: `mellin_indicator_eq`, `norm_indicator_le`, `differentiableAt_integral`, `norm_integrand_le`, `integrableOn_integrand`, `norm_integral_le`, `res_eq`, `norm_rem_le`, `measurable_rem`, `differentiableAt_mel`, `norm_mel_le`, `sum_norm_isBigO`, `LSeries_eq`, `norm_res_le`, `conj_res`, `conj_aChi`, `mel_conj`, `continuation_growth`) and `GlobalTheory.T.rayClassLFunctionFamily_continuation_growth`.
- **P2.S2.R17c**:
  - PROOF-READ: entire file `RayClassFamilyLogDerivReGtOne.lean` (lines 1-296: `absc_lt`, `hasDerivAt_of_conv`, `logMul_div`, `norm_div_log_natCast_le_norm_div_log_two`, `LSeriesSummable_div_log_of_LSeriesSummable`, `absc_div_lt`, `eq_exp_of_conv`, `summable_of_le`, `norm_ge_of_conv`, `norm_lamChi_le`, `aChi_one`, `conv_chi`, `logDeriv_F`), `GlobalTheory.T.rayClassFamily_logDeriv_re_gt_one`, and `GlobalTheory.LLower.norm_LSeries_le`.
- **P2.S2.R17d**:
  - PROOF-READ: entire file `RayClassLFunctionFamilyLogDerivPositivity.lean` (lines 1-105: `norm_lamChi_le`, `summable_lamChi`, `hasSum_re`, `hasSum_re₀`, `w_nonneg`, `pm_one`, `trig`, `positivity`) and `GlobalTheory.T.rayClassLFunctionFamily_logDeriv_positivity`.
- **P2.S2.R17e**:
  - PROOF-READ: entire file `NormOneSubConjMul.lean` (lines 1-243: `exists_factor_one`, `exists_factor`, `norm_logDeriv_le`, `norm_le_of_sphere`, `norm_one_sub_conj_mul`, `main`) and `GlobalTheory.FactorOrderExistence.exists_factor_order` (lines 7-40).
- **P2.S2.R17f**:
  - PROOF-READ: entire file `RayClassLFunctionLogDerivLocalFormula.lean` (lines 1-158: `analyticOrderNatAt_comp_affine`, `logDeriv_local`) and `GlobalTheory.T.rayClassLFunction_logDeriv_local_formula`.
- **P2.S2.R17g**:
  - PROOF-READ: entire file `RayClassLFunctionZeroFreeRegion.lean` (lines 1-313: `re_one_div`, `re_le_one`, `one_le_order`, `re_LSeries_le`, `one_le_ell`, `ell_zero_le`, `ell_two_le`, `pole_le`, `norm_ofReal_add_mul_I_le_abs_add_abs`, `inv_le_ell`, `zero_free_region`) and `GlobalTheory.T.rayClassLFunction_zero_free_region`.
- **P2.S2.R17h**:
  - PROOF-READ: entire file `RayClassLFunctionUniqueSimpleExceptionalZero.lean` (lines 1-260: `order_ne_top`, `le_order`, `re_le_one`, `sum_real_zeros_div_sub_le_re_finsum_div_sub`, `neg_re_le_neg_add_of_norm_sub_le_of_le_re`, `exists_bound`, `term_lemma_3`, `false_of_le_of_mul_hundred_mul_add_one_eq_one`, `main`) and `GlobalTheory.T.rayClassLFunction_unique_simple_exceptional_zero`.
- **P2.S2.R17i**:
  - PROOF-READ: entire file `ExpSumBounds.lean` (lines 1-293: `integral_mul_exp_neg_Ioi`, `tsum_exp_eq_integral`, `integral_mul_exp_neg_sq`, `integral_integral_exp_kernel`, `LFam.a_le_mul`, `summable_nat_mul_exp_neg`, `LFam.norm_chi`, `LFam.norm_aChi_le`, `LFam.res_eq_sum`, `LFam.summable_norm_aChi_exp`, `LFam.norm_theta_large`, `LFam.norm_theta_small`, `LFam.norm_sum_aChi_sub_le`, `LFam.integral_theta`, `LFam.exp_sum_bounds`) and `GlobalTheory.T.tsum_exp_mul_aChi_bounds`.
- **P2.S2.R17j**:
  - PROOF-READ: entire file `NormRayClassFamilyFOneGeOfRealCharacter.lean` (lines 1-426: `kerW`, `besW`, `kerW_pos`, `kerW_le`, `measurable_kerW`, `integrableOn_kerW`, `besW_nonneg`, `besW_le`, `besW_one_le`, `besW_one_pos`, `scale_eq`, `scale_integrable`, `scale_integral`, `th`, `measurable_th`, `summable_th`, `hasSum_pairs`, `besW_le_integral`, `wt`, `wt_nonneg`, `integrableOn_wt`, `min_le_sqrt`, `integrableOn_of_bounds`, `integral_le`, `bRe`, `chi_real`, `aChi_eq`, `a_le`, `bRe_le`, `bRe_one`, `th_eq`, `norm_F_one_ge`) and `GlobalTheory.T.norm_rayClassFamily_F_one_ge_of_real_character`.
- **P2.S2.R17k**:
  - PROOF-READ: entire file `ExistsRayClassLFunctionRealZeroFarFromOne.lean` (lines 1-78: `LFam.norm_deriv_F_le_near_one`, `LFam.real_zero_far_from_one`) and `GlobalTheory.T.exists_rayClassLFunction_real_zero_far_from_one`.

### Repairs made in `P2_S2_b.tex` (proof-only; 0 statements changed, 0 Ledger remarks needed)

1. **`res:P2.S2.R17c` (major):** Removed unverified/misnumbered textbook citations `(Apostol, Theorems 11.12 and 11.5)` and `(Apostol, loc. cit., Theorem 11.7)` (previously flagged `RefCheck pending`; Theorem 11.7 in Apostol is not the Euler product). Replaced them with self-contained justifications: uniform convergence on $\re s \ge \sigma_0 > 1$ plus Weierstrass's theorem (`\cref{res:A.1.6}~(j)`) for holomorphy and termwise differentiation, absolute-convergence rearrangement for Dirichlet convolution, and finite-product expansion via unique factorisation (cf. `\cref{res:A.1.2}`) for the Euler product of $\zeta(\sigma)$.
2. **`res:P2.S2.R17b` (minor):** Changed `\sum_{n\le Y}` to `\sum_{1\le n\le Y}` in the two partial-summation formulas so $n=0$ is explicitly excluded from $n^{-\sigma}$ and $n^{-s}$.
3. **`res:P2.S2.R17e` (minor):** Added the 3-line self-contained proof of the Borel-Caratheodory bound via $g(u)=h(u)/(2H-h(u))$ and the maximum principle (citing `\cref{res:A.1.6}~(i)` for the removable singularity of $g(u)/u$ at $0$, alongside Titchmarsh \S5.5), and linked Cauchy's estimate, the identity theorem, and finite-order factorisation explicitly to `\cref{res:A.1.6}~(k)` and `\cref{res:A.1.6}~(h)`.
4. **`res:P2.S2.R17f` (minor):** Added `(and $|s_t-1|^0=1\ge\frac14$ when $\chi\ne1$)` to the justification of $|s_t-1|^{\delta_\chi}\ge\frac14$.
5. **`res:P2.S2.R17h` (minor):** Tightened the Case $\chi=\chi'$ split to read `If $\beta\ne\beta'$, let $T=\{\beta,\beta'\}$; otherwise $\beta=\beta'$ and $(F_\chi)'(\beta)=0$, so $\beta$ is a zero of order $\ge2$ (\cref{res:P2.S2.R17b}~(i), \cref{res:P2.S2.R17c}~(iii)), and let $T=\{\beta\}$.`
6. **`res:P2.S2.R17i` (minor):** Added `(F2) (for $n=0$)` to the bound $|\alpha_\chi(n)|\le 14Bn$ for $n\ge 0$, and cited `\cref{res:A.1.6}~(c)` (with $\alpha_\chi(0)=0$) for termwise integration.
7. **`res:P2.S2.R17k` (minor):** Cited `\cref{res:A.1.6}~(k)` for Cauchy's estimate.

### Build verification (Pass 3)

`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P2_S2_b.tex" --name P2_S2_b_rev2`: OK, 13 pages, 0 undefined control sequences, 0 multiply defined labels, 0 `"Missing character"` lines, 0 overfull boxes > 10pt (max 8pt); all 12 undefined references are cross-section labels (`res:A.1.2`, `res:A.1.6`, `res:A.2.8`, `res:P2.S2.R15`, `res:P2.S2.R20`) verified in `label_index.tsv`.
