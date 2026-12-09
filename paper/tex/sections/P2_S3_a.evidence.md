# Evidence file, chunk P2_S3_a (Part II, section 3, units P2.S3.R01 to P2.S3.R07)

Output: `tex/sections/P2_S3_a.tex` (body only). Built after the repair of the referee report (`tex/reviews/P2_S3_a.review.md`) with `build_section.py ... --name P2_S3_a`: OK, 16 pages, 0 undefined control sequences, 25 undefined references (all to results of other chunks or Appendix A: P0.S2.R06, P1.S4.R08, P2.S2.R01, P2.S2.R15, P2.S2.R16, P2.S3.R08, P2.S3.R09, P2.S5.R09, A.1.4, A.2.6, A.2.10), 0 multiply defined labels, 0 overfull boxes.

Evidence labels: PR = Lean proof body read and the text follows it; SR = statement read only; INF = inferred.
No unit of this chunk was tagged Ready C or D, none carried "Split REQUIRED" or a TRACING QUEUE; no statement pass was required. All units: Origin F.

Global notes.
- Letters: to respect C.1 no reserved letter (k, r, t, u, m, f, x, ...) is used as a local variable. Renamings relative to the Lean and to some sketches: log Y = L_Y, log U = L_U (Lean `x`, `X`, `L`, `u`); Lean `k`, `r` in `twistK` are written alpha_1 and varpi; the residue classes of `clsB` are v in the set V; Lean `soutPart m0 N` is s_{m0}(N); Lean `sP`, `RR` are Sigma_p and Sigma_*; Lean `w` (the bound for prime factors of m0) is z = Y^{eps/5}; the imaginary part in P2.S3.R06 is tau. The letter n is declared a summation variable at the head of the section; q is always an element of a set P of candidate auxiliary primes (or an odd modulus in P2.S3.R07 (e)), consistent with C.2.
- Chebyshev's psi is written Psi (psi is reserved for characters); theta is written vartheta.
- References written from memory, to be verified with theorem numbers: Ireland-Rosen section 5.2 (Jacobi symbol); Davenport, Multiplicative Number Theory, Chapters 15 and 16 (zero count in unit windows and the local formula for L'/L of a primitive L-function, cited through Appendix A entry A.2.6, in the same form as in P2_S2_a, (W) and eq:P2S2a-loc). After the repair the references to Titchmarsh 3.9 Lemma alpha, Montgomery-Vaughan Lemma 6.3 (Landau's lemma), Jensen's formula and Davenport ch. 17 (kernel 1/(w(w-1))) are removed: the kernel formula is now computed in the text.
- Letter C_L of the first version (R06) is renamed C_loc, because C.2 reserves C_L for a constant of the tied package. The sign sigma of R03 (b) is renamed epsilon_0 (\epsilon_0), because C.2 reserves sigma for the selection of automorphic realisations. P(U;m0,a0) is written P(U,m0,a0) as in P2.S2.R16 (all occurrences, including P(e^z,8,3)).

## P2.S3.R01 (definition, Admissible pairs)
- PR (definitions read): `UpperTheory.Top.WinPair` (10 fields), `QH.Rows`, `QH.primePairSetFirst` (= `PPset 8 3 (exp z)`), `QH.primeSetTwoBounds`, `Formalism.HermitianLattices.ZeroFreeRegionGL2.oddM`, `...PPset`.
- Statement = `WinPair` with z = Y^{eps/5}, z' = z log^2 Y. Lean allows all real eps, Y; the paper keeps eps > 0, Y > 1 (sketch). The sets P(e^z;8,3) and P_2 are defined in P2.S3.R02 (as in the sketch of R02).
- Disagreements: none.

## P2.S3.R02 (lemma, Elementary consequences)
- PR: `UpperTheory.Top.pairHyp` with private `jac_neg_of_dvd`, `jac_neg_recip`; `QH.exists_coprime_primePairSetSecond_eq_PPset` with private `oddM_odd`, `chineseRemainder_finiteCover`; `QH.log_oddM`; `QH.rows_of_mem`; `QH.pairEx` lines 131-142 (Rows implies WinPair, used for the last sentence of (d)).
- (a)(iv) is not a Lean lemma; it is the inline argument of `UpperTheory.T3.supplyOfAdmOf` (per trace2 P2S3_P2S4; the argument printed is the obvious one: z/2 < log q, log 3 < 2). SR for that location (not re-read here).
- (c): Lean uses Mathlib `primorial_le_4_pow`; the text now justifies the bound prod_{p<=l} p <= 4^l (and theta(X) <= X log 4) by Steps 1 and 2 of the proof of P1.S4.R08 (cf. A.1.4), in the conventions paragraph of the section; no Lean or Mathlib name remains in the running text.
- Small change: the last sentence of (d) now states eps > 0, Y > 1 explicitly (the sketch left them implicit).
- Results used not in deps: P1.S4.R08 (proof, Steps 1 and 2: the primorial bound), via the conventions paragraph. Editors: add P1.S4.R08 to the deps of P2.S3.R02 (consistent with file order: Part I precedes).

## P2.S3.R03 (lemma, Prime sums of Jacobi symbols with one exceptional modulus)
- PR: `QH.twistK` (whole, lines 148-354), private `QH.final_ineqK` (whole), `...twist_one`, `...twist_decomp` and all of `MSqTwistA.lean` (`clsB`, `smallCnt`, `sum_jacobiSym_eq_sum_residueClass`, `cnt_add_small`, `sum_small_le`, `sum_cnt_le`, `main_le_two_pi`, `twist_decomposition_bound_of_sum_bounds`), `MSqTwistB.lean` (`coprime_of_cls`, `sum_clsB_mul_mod_eq_sum`, `jacobiSym_mul_mod_eq_mul`, `exists_jacobiSym_neg_one_in_residue_class`, `sum_jac_cls_eq_zero`, `main_twist_bound`), `...liX_pow_le`, `liX_lower`, `liX_upper`, `...page_across` with `inRegion_of_lt`, `isLZero_changeLevel`, `...jacobi_separate` with private `dvd_of_jacobiSym_agree_on_residue_class` and `exists_jacobi_neg_one`, `...jacobi_class` with `jacobi_class_congr`, `jacobi_class_prod`, `jacobi_prime_in`, `jacobi_prime_out`, the `soutPart_*` lemmas, `eventually_log_cube`. Definitions read: `PNTAPRelW`, `IsExcPair`, `piAP`, `mainAP`, `liX`, `QH.admitted`, `ZFRDirichlet`, `InRegion`, `IsLZero`.
- SR: `count_a` (= P2.S2.R16), `zFRDirichlet` (P2.S2.R01), `pnt_progressions_relative_weak_holds` (P2.S2.R15), `excBound` (P2.S2.R02, used inside `count_a` only).
- Statement: (a) = `twistK` verbatim (U > 1 is automatic in the paper since log U >= Y^{eps/6}; Lean also treats U <= 0, where P is empty). Part (b) is ADDED relative to the sketch: it is the root `jacobi_class` (with the definition `soutPart`), a reciprocity statement used in the proof of P2.S3.R04 (via `abs_pair_sum_eq`); the sketch did not state it.
- The threshold Y_0 is printed explicitly (eq. R03-Y0), read off `twistK` lines 172-176 (L_0, x_2) and `count_a`.
- Route: follows Lean step by step (bad moduli, uniqueness by Landau-Page across moduli and `jacobi_separate`; decomposition into classes; main term via `main_twist_bound`; numerical inequalities N1-N4 = the four conclusions of `final_ineqK`). The final combination of constants is the one of lines 333-353.
- Results used: P2.S2.R01 (Landau-Page across moduli, form `page_across`), P2.S2.R15, P2.S2.R16 (in deps); P2.S2.R02 (in deps) is used only inside P2.S2.R16 (`count_a` takes `excBound`), not directly here.
- Ledger: none.

## P2.S3.R04 (lemma, Mean square of twisted von Mangoldt sums over prime moduli)
- PR: `QH.meanSqK` (whole) with private `ev_log`, `sizes`; `QH.meanSq_abs` (whole); `meansq_expand`, `meansq_split`, `abs_pair_sum_eq`, `abs_sum_jacobi_le`, `cN_nonneg`, `cN_primePow`; `MSqPairs.lean` (`pairs_one`, `pairs_r`, `pairs_r_prime`, `pairs_r_not_prime`, `soutPart_prime_pow`, `soutPart_mul_of_coprime`, `soutPart_same`, `soutPart_diff`, `tPart`, `aW`, `gW` and helpers); `QH.RR_le` (whole); `QH.exists_primePowerSum_le_mul_log` with private `primePowerSum_le_log_mul_sum_min`, `sum_min_le_div`; `QH.sPsq_le` with private `sum_sP_sq_large_primes_le`, `sum_sP_sq_small_primes_le_of_bound`, `sum_log_primes_le_mul_log_four`; `QH.sum_cN_le`; `dA_sum_min_pow`. Definitions read: `QH.S`, `QH.MeanSq`, `cN` (= Lambda(n) min(1, y/n)), `sP`, `RR`, `soutPart`.
- SR only (the paper proves these elementary facts by its own short arguments): `dA_tail_geo`, `dA_vM_major` (Abel summation with Psi(n) <= (log 4 + 4) n; the paper writes the summation by parts), `dA_sum_min_sq`, `sP_cN_le_log_div`, `sum_log_sq_div_sq_primes_tail_le` (the paper uses a Stieltjes partial summation with vartheta(v) <= v log 4, giving 4 log 4 log y / y instead of the Lean bound 4 log 4 (log Y + 2 log 2)/Y), `Formalism.HermitianLattices.Ext.BoxTail.tail_mertens` (existential constant).
- Statement: the sketch's "absolute C" is printed explicitly as C_* = C_3 + 25 C_1^2 + 36 + 60 C_1 + C_4^2. Lean: C3 + 25 C1^2 + 4 C2^2 + 20 C1 C2 + C4^2 with C2 = 3 (so 4C2^2 = 36, 20 C1 C2 = 60 C1) and C1 = 3(log 4 + 4) + 3 = 3 log 4 + 15 (same as the paper). Differences: C_3 = 18 + 34 log 4 in the paper (Lean: 36 + 114 log 4, from a coarser split); C_4 = 3 + 4/log 2 in the paper from P1.S4.R08 (ii) (Lean: C_tailmertens + 1, existential). Same structure of proof (three classes of pairs, `pairs_one`, `pairs_r`), different but equivalent derivations of the four elementary bounds.
- The notation S_q(y;Z,kappa) and "mean square at most C on I" (`QH.S`, `QH.MeanSq`) is defined in this unit, as the sketch of P2.S3.R05 says.
- Results used not in deps: P1.S4.R08 (i), (ii) (Chebyshev and Mertens bounds) and Steps 1-2 of its proof (theta(v) <= v log 4, in (5.2)). The deps entry A.2.10 (large sieve) is NOT used by the proof (Lean does not use it); it is mentioned only in Remark rem:R04-largesieve, which now says that the bound is not deduced from it. Editors: drop A.2.10 from the deps of P2.S3.R04 and add P1.S4.R08.
- The constant C_* is explicit and stronger than Lean's existential C; the four elementary bounds (5.1)-(5.4) are the paper's own derivations (the Lean helpers dA_*, sum_log_sq_div_sq_primes_tail_le are SR only). Chunk b (P2.S3.R08) calls this constant C_m; for consistency it should refer to it as C_* of P2.S3.R04 (no change made here; not my file).
- Ledger: none.

## P2.S3.R05 (lemma, Maximal inequality in y and the share of bad primes)
- PR: whole file `Development/AutomorphicArithmetic/MeanSquareBounds/BadShare.lean` (321 lines): `bsD`, `bs_continuous_S`, `bs_measurable_D`, `bs_norm_D_le`, `bs_intervalIntegrable_D`, `bs_hasDeriv_min`, `bs_hasDeriv_S`, `bs_S_sub_S`, `bs_mul_D_eq_S`, `bs_sq_integral_le`, `bs_normSq_S_le`, `bs_sum_D_le`, `bs_block`, `bs_markov`, `bad_share`.
- Statement = sketch: (a) `bs_block`, (b) `bs_markov`, (c) `bad_share` (Lean quantifies over subsets B all of whose elements are bad; equivalent). The explicit description of Y_0 in (c) is read off the proof (Lean takes Y_0 from a limit, `hlim`). The paper writes the fundamental theorem of calculus for the piecewise linear function y -> S_q(y) directly as min(1,y2/n) - min(1,y1/n) = int 1/n 1_{v<n} dv (Lean: right derivative `bs_hasDeriv_S` and `integral_eq_sub_of_hasDeriv_right`); equivalent.
- Dyadic index written h (Lean: i).
- Results used: P2.S3.R04 (notation only). Ledger: none.

## P2.S3.R06 (lemma, Contour bound in a zero-free box)
- PR: `Formalism.HermitianLattices.Ext.BoxTail.tail_contour` (whole), `tail_box_negLD` (whole, with `tail_box_log`, `tail_box_sum`), `tail_shift_identity` (with `tail_shift_alg`), all of `TailContourB.lean` (`tc_left_pt`, `tc_cont`, `tc_right_pt`, `tc_horiz_pt`, `tc_left_int`, `tc_norm_comb`, `tc_log_bound`), all of `TailDiff.lean` (`tail_diff_split`, `tail_diff_identity`, `tail_diff_term`, `tail_diff_schi`), `Formalism.ZeroFreeDirichlet.l_log_deriv_right` (reduces to `Formalism.ZF.logDerivBoundRightHalfPlane`, not read). Definitions read: `Schi`, `negLD`, `Fchi`, `ZeroFreeBox`, `LLogDerivRight`, `LGrowth`, `LInvBound`, `PerronChi`, `RectShiftChi`.
- SR only (classical theorems re-proved in the archive; per W4 the paper cites the classical statements instead of reproducing the archive's proofs): `Formalism.ZeroFreeDirichlet.landau_lemma_lfunction_zeros`, `landau_local3`, `lfunction_polynomial_growth`, `inverseBound`, `perron_formula_character`, `rectangle_contour_shift_character`, `Formalism.ZF.norm_integral_compl_le`.
- Statement: (b) = `tail_contour`, (c) = `tail_diff_schi`; part (a) (= `tail_box_negLD`, a root of the unit) is stated explicitly, which the sketch did not do. The notion "no zero in the box of height Q" (`ZeroFreeBox`) is defined here, now for non-principal chi only (every use, in R06, R07 and R08, has chi non-principal: Lean hypothesis `χ ≠ 1`, i.e. not the trivial Dirichlet character, in `tail_contour`, `tail_box_negLD` and `GoodC`); it is used by P2.S3.R07 and P2.S3.R08.
- Route differences: (i) for the local expansion of L'/L near a point of the box the archive proves and uses its own Landau lemma (`landau_lemma_lfunction_zeros`, `landau_local3`, SR). The paper (after the repair) cites instead the classical zero count and local formula for primitive L-functions (A.2.6; Davenport ch. 15-16), in the form already used in P2_S2_a, and reduces the imprimitive case to it in the text (L(s,chi) = L(s,chi*) prod_{p|N}(1 - chi*(p)p^{-s}); the extra logarithmic derivative is at most (5/2) log N for sigma >= 1/2). The multiset Z_tau is now the zeros with 0 < Re rho < 1, |Im rho - tau| < 1; the proof of (a) only needs |Im rho| < |tau| + 1 <= Q, which this gives. The constants K_B(delta), K_delta keep their shape, with C_loc = C_W + 3. Per W4 the archive's proof of the classical input is not reproduced. (ii) The bounds |L(w,chi)| <= 2N|w| and 1/|L(s,chi)| <= sigma/(sigma-1) of the first version (Lean: `LGrowth`, `LInvBound`) were needed only for Landau's lemma and are removed. (iii) C_R: Lean takes it from `logDerivBoundRightHalfPlane`; the paper defines it as an upper bound of -zeta'/zeta(sigma) - 1/(sigma-1) on (1,infinity) (continuity argument). (iv) Constants: the paper's estimates of the four contour pieces are slightly sharper than Lean's (Lean: 2 pi * 8(1+C0) z^2/Q for the tails, 4 M eta z^sigma per point on the left line); K_delta = 11 K_B(delta) + 12(1 + C_R) in the paper versus 160 K_B + 32(1 + C_0) in Lean, with K_B(delta) = 3 C_L (1 + 1/delta) + (10 + C_R)/log 2 (Lean's K_B has the same shape with the explicit Landau constants).
- Results used: none numbered; Appendix A entry A.2.6 (zero count and local formula for L'/L, primitive characters). Editors: add A.2.6 to the deps of P2.S3.R06. Other classical inputs, used by name only: the residue theorem, Euler products, the Laurent expansion of zeta at 1. The Perron kernel formula (1/(2 pi i)) int X^w dw/(w(w-1)) = (X-1)_+ is now computed in the text (shift of the contour with the bounds of the horizontal and far sides).
- Ledger: none.

## P2.S3.R07 (proposition, What a zero-free box gives)
- PR: whole `Kappa4Loglog.lean` (`kappa4_num`, `kappa4_loglog`, `kappa4`), whole `TailKExp.lean` (`tailK_exp`, `tailK_num`, `tailK`), `QH.kappaC` (whole), `Formalism.HermitianLattices.ZeroFreeRegionGL2.finite_splitting_of_group` (whole), whole `BoxOfS.lean` (`num_box`, `box_of_S`), whole `mertensUpper.lean` (`mertens_upper_sum_log`, `mertens_upper_log_le`, `mertens_upper_psi_bound`, `mertens_upper_nat`, `mertens_upper`), `tail_num_third`. Definitions read: `QH.GoodC`, `QH.Box`, `tailL`, `logDerivLAtOne`, `Gchi`, `GFiniteSplit`, `Sz`, `QH.J`.
- SR: `tail_num_rpow`, `tail_num_alg` (algebraic identities, recomputed in the text); Mathlib `Chebyshev.psi_le` (form psi(x) <= x log 4 + 2 sqrt(x) log x INFERRED from its use in `psi_le_three`; the paper does not rely on it: it derives this bound in one line from vartheta(x) <= x log 4).
- Statement: (a)-(e) as in the sketch, with explicit constants: (a) l_0 = 20000 (Lean: an eventual threshold with l_0 >= 81), C_a = 2K_{1/4000} + 804 (Lean: 2K + 802 + 2 with Lean's K); (b) Y_0 explicit (Lean: eventual conditions, the same three: Y^{eps/6} >= l_0, log log Y <= log Y/26000, 13(1000 log A + C) <= log Y); (c) Y_0 described by the same three conditions as Lean's `tailK_num` (3A <= Y^{eps/4}, 3*802 <= Y^eps, A Y^{404K} exp(-Y^{eps/6}) <= 1/3, Y >= 3). ADDED: in (c) the second sentence (= `kappaC`, |L'/L(1,chi)| <= 403 log Y), which the sketch's (e) uses; and part (f) (= root `Deduction.mertens_upper`), not in the sketch.
- (d) is stated under the standing box hypothesis (which gives L(1,chi) != 0); Lean's `GFiniteSplit` holds for every chi with Lean's conventional values. Its only user is `box_of_S`, under the box hypothesis.
- (e): hypothesis chi(n) = kappa(n)(n/q) for n >= 1 (Lean: for all n in N including 0; the proof uses only 1 <= n <= Z, so the paper's hypothesis is weaker and the proof is the same); q odd added (Lean: any natural q; Mathlib's Jacobi symbol is total).
- Route differences: in (a) the third term is bounded directly by 2002 L_Q^{-4} (Lean: `tail_num_third` after the substitution x = (log Q)^{5/2}); in `kappaC` the paper uses (f) (Mertens with constant 2) instead of `tail_mertens` (existential constant), so C' = 403 (Lean: 400 C0 + 1). In (f) the paper follows `mertens_upper_psi_bound` but derives psi(N) <= N log 4 + 2 sqrt(N) log N from vartheta instead of citing Mathlib.
- After the repair: (e) names its threshold Y_0^{(e)}(eps,K) := max{Y_0^{(c)}(eps,1), Y_0^{(c)}(eps,K), 16} (= Lean `box_of_S`'s max (max Y1 Y2) 16, with Y1 from `kappaC`, Y2 from `tailK`; PR), which P2.S3.R08 (chunk b) cites; the proof of (a) writes K_{1/4000} (no local K); chi is "non-principal" throughout; (f) cites Legendre's identity as P1.S4.R08 (iii).
- Results used not in deps: P2.S3.R04 (the notation S_q(y;Z,kappa) in (e); Lean `QH.S`) and P1.S4.R08 ((iii) and Steps 1-2 of its proof, in (f)). Editors: add P2.S3.R04 and P1.S4.R08 to the deps of P2.S3.R07 (consistent with the file order).
- Ledger: none.

## Page count
Harness: OK, pages = 16 (planned 15.5).

## REVIEW RESPONSES
(Referee report `tex/reviews/P2_S3_a.review.md`; 12 findings, all minor. Lean re-read for each: `QH.twistK` (choose E hE, bad via E (m0*s)), `ZeroFreeBox`, `GoodC`, `Box`, `tail_contour`, `tail_box_negLD` statements, `QH.box_of_S`.)
- R03-1 (choice of e(M)): FIXED. Step 3 now fixes e(M) as in P2.S2.R15 for every M with 8 | M (Lean `choose E hE using H'`), says "the exceptional pair modulo M" means e(M), and defines bad s through e(M_s); Steps 4 and 5 use e(M) = none / e(M) = (chi_1, beta_1) and note M = M_s. Proof re-checked.
- R04-1 (large-sieve remark; deps): FIXED in the text. The remark now says the bound is not deduced from the large sieve (A.2.10) and that the proof uses orthogonality in the modulus through the cancellation of P2.S3.R03. Editor action: drop A.2.10 from the deps of P2.S3.R04, add P1.S4.R08.
- R06-1 (W3, classical inputs cited to textbooks): FIXED. (L2) now cites A.2.6 (Davenport ch. 15-16) in the primitive form and reduces the imprimitive case in the text; Landau's lemma, Jensen's formula and the Titchmarsh/Montgomery-Vaughan references are gone. The Davenport ch. 17 reference for the kernel 1/(w(w-1)) is dropped and the kernel formula is computed in full. Proof of (a) re-checked (same K_B(delta) shape). Editor action: add A.2.6 to the deps of P2.S3.R06.
- R06-2 (principal chi and the pole at 1): FIXED. "No zero in the box of height Q" is defined only for non-principal chi; "non-principal" replaces "chi != 1" in the statements of R06 and R07 and in the proof of R06 (b).
- R07-1 (K := K_delta clash): FIXED. The proof of (a) writes K_{1/4000} throughout, with delta = 1/4000 passed to P2.S3.R06 (b).
- R07-2 (unnamed threshold of (e)): FIXED. (e) defines Y_0^{(e)}(eps,K) := max{Y_0^{(c)}(eps,1), Y_0^{(c)}(eps,K), 16}, as cited by P2.S3.R08.
- R07-3 (density of (f), optional): KEPT (f), as the reviewer allows: `Deduction.mertens_upper` is a Lean root of the unit, and keeping it leaves C_a = 2K_{1/4000}+804 and the constant 403 (quoted by chunk b) unchanged. Only a citation of P1.S4.R08 (iii) for Legendre's identity and displays were added.
- R07-4 (overfull boxes): FIXED. The estimates in the proof of R07 (a), in R07 (f), in R07 (d), in R03 Step 5, in R05 (a) and in R06 were displayed or split; the build has 0 overfull boxes.
- S-1 (Mathlib name in running text): FIXED. The conventions paragraph now reads "proved in Steps 1 and 2 of the proof of P1.S4.R08; cf. A.1.4". Editor action: add P1.S4.R08 to the deps of P2.S3.R02 (and R04, R07 as above).
- S-2 (notation): PARTLY FIXED. The sign in R03 (b) is renamed epsilon_0; "(C.2)" in the introduction is replaced by a reference to the table of principal symbols (P0.S2.R06); P(U;m0,a0) is written P(U,m0,a0) everywhere, as in P2.S2.R16 (the chunk's own set P_2(y,y';q) keeps its notation). Also renamed C_L -> C_loc (C.2 reserves C_L). Not changed: the summation letter n (fixed letter n = |A| of C.1); the review leaves this to a paper-wide editorial decision (P1.S2, P2.S2_a use l; P2.S2_b, P2.S3_b use n).
- S-3 (deps of R07): EDITOR ACTION, not a text change: add P2.S3.R04 and P1.S4.R08 to the deps of P2.S3.R07 (P1.S4.R08 is now used in (f) through (iii) even though R07-3 was not adopted); see also R04-1, R06-1, S-1.
- R04-2 (explicit C_* vs Lean's existential C; chunk b calls it C_m): NO CHANGE here, as recommended. The derivations (5.1)-(5.4) stand (re-derived by the referee). Chunk b (P2.S3.R08, not my file) should refer to the constant as C_* of P2.S3.R04.


## REVIEW 2 (PASS 3)

Independent Stage B proof-level second read of `P2_S3_a.tex` (units `P2.S3.R01` to `P2.S3.R07`).

### Lean declarations audited in Pass 3

- **P2.S3.R01**:
  - `UpperTheory.Top.WinPair` — PROOF-READ (structure, all 10 fields read in full)
  - `QH.Rows` — PROOF-READ (structure, all 10 fields read in full)
  - `QH.primePairSetFirst` — PROOF-READ (definition read in full)
  - `QH.primeSetTwoBounds` — PROOF-READ (definition read in full)
  - `Formalism.HermitianLattices.ZeroFreeRegionGL2.oddM` — PROOF-READ (definition read in full)
  - `Formalism.HermitianLattices.ZeroFreeRegionGL2.PPset` — PROOF-READ (definition read in full)
- **P2.S3.R02**:
  - `UpperTheory.Top.pairHyp` (plus private `jac_neg_of_dvd`, `jac_neg_recip`) — PROOF-READ
  - `Formalism.FrobeniusOrbits.HostHyp` — PROOF-READ (definition)
  - `QH.exists_coprime_primePairSetSecond_eq_PPset` (plus private `oddM_odd`, `chineseRemainder_finiteCover`) — PROOF-READ
  - `QH.log_oddM` — PROOF-READ
  - `QH.rows_of_mem` — PROOF-READ
- **P2.S3.R03**:
  - `QH.admitted` — PROOF-READ (structure)
  - `QH.twistK` — PROOF-READ
  - `QH.final_ineqK` — PROOF-READ
  - `Formalism.HermitianLattices.Ext.LogarithmicIntegralBounds.twist_one` — PROOF-READ
  - `Formalism.HermitianLattices.Ext.LogarithmicIntegralBounds.twist_decomp` (plus full `MSqTwistA.lean`: `clsB`, `smallCnt`, `sum_jacobiSym_eq_sum_residueClass`, `cnt_add_small`, `sum_card_filter_mod_le_card`, `sum_small_le`, `sum_cnt_le`, `abs_jac_le`, `main_le_two_pi`, `twist_decomposition_bound_of_sum_bounds`) — PROOF-READ
  - Full `MSqTwistB.lean` (`coprime_of_cls`, `sum_clsB_mul_mod_eq_sum`, `jacobiSym_mul_mod_eq_mul`, `exists_jacobiSym_neg_one_in_residue_class`, `sum_jac_cls_eq_zero`, `main_twist_bound`, `twist_one`) — PROOF-READ
  - `Formalism.HermitianLattices.Ext.LogarithmicIntegralBounds.jacobi_class` (plus full `MSqJac.lean`: `soutPart_pos`, `soutPart_squarefree`, `soutPart_coprime`, `soutPart_odd`, `soutPart_dvd`, `soutPart_le`, `jacobiSym_prod_left`, `jacobiSym_prod_right`, `recip_sign_congr`, `gcd_prime_lt`, `jacobi_prime_in`, `jacobi_prime_out`, `jacobi_class_prod`, `jacobi_class_congr`) — PROOF-READ
  - `Formalism.HermitianLattices.Ext.LogarithmicIntegralBounds.jacobi_separate` (plus `MSqOrth.lean` lines 1-150: `jacobi_congr`, `sum_perm`, `exists_jacobi_neg_one`, `dvd_of_jacobiSym_agree_on_residue_class`) — PROOF-READ
  - `Formalism.HermitianLattices.Ext.LogarithmicIntegralBounds.liX_pow_le` — PROOF-READ
  - `Formalism.HermitianLattices.Ext.LogarithmicIntegralBounds.page_across` — PROOF-READ
  - `Formalism.HermitianLattices.Ext.LogarithmicIntegralBounds.PNTAPRelW`, `IsExcPair`, `piAP`, `mainAP`, `liX` — PROOF-READ (definitions)
- **P2.S3.R04**:
  - `QH.S`, `QH.MeanSq`, `Formalism.HermitianLattices.ZeroFreeRegionGL2.cN` — PROOF-READ (definitions)
  - `QH.meanSqK` — PROOF-READ
  - `QH.meanSq_abs` — PROOF-READ
  - `Formalism.HermitianLattices.Ext.LogarithmicIntegralBounds.abs_pair_sum_eq` — PROOF-READ
  - `Formalism.HermitianLattices.Ext.LogarithmicIntegralBounds.soutPart`, `sP`, `RR` — PROOF-READ (definitions)
  - `MSqPairs.lean` lines 1-250 (`soutPart_prime_pow`, `soutPart_mul_of_coprime`, `primePow_data`, `tPart`, `soutPart_same`, `tPart_prime_pow_eq_soutPart`, `soutPart_diff`, `aW`, `gW`, `pairs_r_prime`, `pairs_r_not_prime`) — PROOF-READ
  - `QH.sPsq_le` — PROOF-READ
  - `QH.RR_le` — PROOF-READ
- **P2.S3.R05**:
  - Whole `Development/AutomorphicArithmetic/MeanSquareBounds/BadShare.lean` (`bsD`, `bs_continuous_S`, `bs_measurable_D`, `bs_norm_D_le`, `bs_intervalIntegrable_D`, `bs_hasDeriv_min`, `bs_hasDeriv_S`, `bs_S_sub_S`, `bs_mul_D_eq_S`, `bs_sq_integral_le`, `bs_normSq_S_le`, `bs_sum_D_le`, `bs_block`, `bs_markov`, `bad_share`) — PROOF-READ
- **P2.S3.R06**:
  - `Formalism.HermitianLattices.ZeroFreeRegionGL2.ZeroFreeBox` — PROOF-READ (definition)
  - `Formalism.ZeroFreeDirichlet.Schi`, `negLD`, `Fchi`, `LLogDerivRight` — PROOF-READ (definitions)
  - `Formalism.ZeroFreeDirichlet.l_log_deriv_right` — PROOF-READ
  - `Formalism.HermitianLattices.Ext.BoxTail.tail_box_negLD` — PROOF-READ
  - `Formalism.HermitianLattices.Ext.BoxTail.tail_shift_identity` (plus `tail_shift_alg`) — PROOF-READ
  - Full `TailContourB.lean` (`tc_left_pt`, `tc_cont`, `tc_right_pt`, `tc_horiz_pt`, `tc_left_int`, `tc_norm_comb`, `tc_log_bound`) — PROOF-READ
  - `Formalism.HermitianLattices.Ext.BoxTail.tail_contour` — PROOF-READ
  - Full `TailDiff.lean` (`tail_diff_split`, `tail_diff_identity`, `tail_diff_term`, `tail_diff_schi`) — PROOF-READ
- **P2.S3.R07**:
  - `QH.GoodC`, `QH.Box`, `QH.J`, `Formalism.HermitianLattices.ZeroFreeRegionGL2.Gchi`, `Sz`, `tailL`, `logDerivLAtOne`, `GFiniteSplit` — PROOF-READ (definitions)
  - Full `Kappa4Loglog.lean` (`kappa4_num`, `kappa4_loglog`, `kappa4`) — PROOF-READ
  - Full `kappaC.lean` (`kappaC`) — PROOF-READ
  - Full `TailKExp.lean` (`tailK_exp`, `tailK_num`, `tailK`) — PROOF-READ
  - `Formalism.HermitianLattices.ZeroFreeRegionGL2.finite_splitting_of_group` — PROOF-READ
  - Full `BoxOfS.lean` (`num_box`, `box_of_S`) — PROOF-READ
  - `mertensUpper.lean` (`mertens_upper_sum_log`, `mertens_upper_log_le`, `mertens_upper_psi_bound`, `mertens_upper_nat`, `Deduction.mertens_upper`) — PROOF-READ (`mertens_upper` sig verified via `rhq.py sig`; `mertens_upper_nat` lines 72-91 read in full alongside `mertens_upper_sum_log`, `mertens_upper_log_le`, `mertens_upper_psi_bound`)
- All 49 `\Lean{...}` root declarations across R01–R07 batch-checked via `rhq.py sig` (49/49 resolved, `rc=0`).
- `\LeanRef{...}` pointers in `P2_S3_a.tex`: 0 present (all proofs are written out directly).

### Repairs made in Pass 3 (all minor, proof-only; 0 statements changed)

1. `res:P2.S3.R02` (b): Specified `a unique integer $a_0\in\{0,\dots,16M-1\}$` and noted `since $M=m_0(y,q)/16$, it depends only on $m_0(y,q)$`.
2. `res:P2.S3.R04` Step 5 (5.3): Repaired the false set equality `the squares $l^2$ of the prime powers $l=p^\beta\le N$` to `the squares $l^2$ of the prime powers $l=p^\beta\le\sqrt N$` and specified $M'=\floor{\sqrt N}\ge1$ when invoking the Abel-summation bound.
3. `res:P2.S3.R05` (c): Changed `decreases in $Y$` to `is non-increasing in $Y$` to cover $C=0$.
4. `res:P2.S3.R06` (L2): Explicitly noted that $C_W\ge1$ is taken to be the larger of the constants $C_W,C_W'$ of `\cref{res:A.2.6}`.
5. `res:P2.S3.R06` (b) Perron: Added `$\abs{w(w-1)}\ge\max(c(c-1),(\im w)^2)$` on $\re w=c$ (ruling out any singularity at $\im w=0$) and clarified `each contributes at most ... to the contour integral` for the two horizontal sides in both $X\ge1$ and $X<1$ (resolving the factor-of-2 ambiguity relative to the left/right side contour bounds $\pi/R$ and $\pi X^R/(R-1)$).

### Build check (Pass 3)
`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P2_S3_a.tex" --name P2_S3_a_rev2`:
OK, 16 pages, 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character` lines, 0 overfull boxes, 0 non-ASCII characters in `P2_S3_a.tex`, 26 undefined references (all strictly to verified external labels in `label_index.tsv`).
