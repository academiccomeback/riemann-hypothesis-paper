# Referee report: chunk P2_S3_a (Part II, Section 3, units P2.S3.R01 to P2.S3.R07)

Files: `tex/sections/P2_S3_a.tex` (317 lines), `tex/sections/P2_S3_a.evidence.md`.
Build: `build_section.py ... --name P2_S3_a_ref`: **OK**, 15 pages, 0 undefined control sequences, 16 undefined references (all to other chunks: P1.S4.R08, P2.S2.R01, R15, R16, P2.S3.R08, R09, P2.S5.R09, A.2.10), 0 multiply defined labels. The log has 6 overfull boxes. The largest are 10.6pt (proof of R07 (a), source lines 302 to 304), 7.2pt (R07 (f), line 297) and 6.0pt (R03 Step 5, lines 106 to 108).

Completeness: all 7 units are present in file order (R01, R02, R03, R04, R05, R06, R07). Each is labelled `res:<id>`, carries `\Origin{F}` (as in the blueprint) and has a `\Lean` line. Every Lean name I checked exists in the index (rhq sql). There are no Ledger remarks in this chunk. No forbidden phrases (W3) occur, and there is no em-dash punctuation.

Overall: **no blocker, no major.** Every statement matches its first Lean root, sometimes in a stronger, explicit form that the written proof establishes. I redid every key computation. The findings are 11 minors.

---

## P2.S3.R01 (Admissible pairs): **correct**
Lean `UpperTheory.Top.WinPair` (10 fields) has q prime, q%8=3, Y^{ε/5}/2 < log q ≤ Y^{ε/5}, d prime, d%16=7, z'/2 < log d ≤ z' with z' = Y^{ε/5}log²Y, q | d+1, and p | d+1 for every prime p ≠ 2 with p ≤ Y^{ε/5}. The text states exactly this. The Lean definition allows all real ε and Y; the restriction to ε>0, Y>1 is as in the sketch and is harmless. `oddM`, `primePairSetFirst`, `primeSetTwoBounds` and `Rows` (also in the Lean line) are used in R02.

## P2.S3.R02 (Elementary consequences): **correct**
- (a)(i) to (iii) are `UpperTheory.Top.pairHyp`, PROOF-READ. The proof is `jac_neg_of_dvd` plus reciprocity for n ≡ 3 (4). The text's derivation (q_* ≡ 3 (4) gives (q_*/v) = (−1/v)(v/q_*)) is correct, including the case q_* | v. (a)(iv): if q=3 then z < 2log3 < 4, which is correct.
- (b) is `QH.exists_coprime_primePairSetSecond_eq_PPset`. `PPset m0 a0 X` = primes q in Icc 1 ⌊X⌋ with q%m0 = a0%m0 and X^{1/2} < q. The CRT argument is correct, and gcd(a0,M) | gcd(a0,a0+1) is correct. Note that M = q∏p may contain q², and the text is consistent with `oddM`. The claim "a0 depends only on m0(y,q)" is stronger than the Lean quantifier order, but it is what the proof gives.
- (c) is `QH.log_oddM`: hypotheses 0 ≤ z, 0 < q; constant log 4. This is correct.
- (d) is `QH.rows_of_mem` (hypotheses 0<z, 2z ≤ z'). The last sentence (Rows implies WinPair when log²Y ≥ 2) is correct.

## P2.S3.R03 (Prime sums of Jacobi symbols with one exceptional modulus): **minor**
Lean `QH.twistK`: ∀ε A B>0 ∃Y0 ∀Y≥Y0 ∀(U,m0,a0) admitted ∃n*∈ℕ ∀s, 1<s, odd, squarefree, coprime to m0, s ≤ Y^A, s ≠ n* → |Σ_{q∈PPset}(q/s)| ≤ Y^{−B}|P|. The text's (a) is this statement verbatim. (b) is `...jacobi_class` (hypotheses 8 | m0, a0 coprime to m0, N>0; conclusion for primes q ≡ a0 with N<q), stated exactly.

Proof, PROOF-READ against `twistK` lines 148 to 354 and `final_ineqK`:
- L0 and Y0 = max(Y16, Y2, e^{L0}) are exactly Lean's `max (max x₁ x₂) (exp L₀)`, with K_* the constant of `eventually_log_cube` and Q_A = 32(|A0|+1).
- (1.1) to (1.4) and N1 to N4 are the four conjuncts of `final_ineqK`. I re-derived each: N1 via |C0|log(log M+2) ≤ L_Y²/8; N2 via c0L_Y²/8 ≥ (ε/5+2+B)L_Y + log128 and 16/128 = 1/8; N3 via 2|A0| ≤ Q_A/16; N4 via (2/5)L_U ≥ 8(B+1)L_Y. All hold, and |A0| and |C0| are handled correctly (the Lean constants may be negative).
- (E) and (S) are `jacobi_separate`. Both arguments are correct, including l coprime to s1 s2.
- Step 3 uses P2.S2.R01 (b) exactly in the form `page_across` (χ²=1, χ≠1, M_i ≤ Z, 1 − c0/log Z < β_i < 1).
- Step 4 is `twist_decomp` (clsB = 𝒱), and Step 5 is `main_twist_bound` with `liX_pow_le`. The main-term bound 2ϖΣ|E_v|, li X ≤ 2X and li U ≥ U/(2L_U) for U ≥ 4 are correct.
- Step 6: the final bound (η/4)(1+η/4)|P| + (η/4)|P| ≤ η|P| is correct.

Finding R03-1 (minor, exposition). P2.S2.R15 only asserts that *some* e ∈ {none} ∪ {(χ1,β1)} exists for each M. When e ≠ none, other exceptional pairs (β > 1 − 1/(8 log M)) are not excluded. The notion "bad" in Step 3 and "the exceptional pair modulo M" in Steps 4 and 5 must refer to one fixed choice e(M); Lean fixes it by `choose E hE using H'`. The text writes "P2.S2.R15 ... provides an exceptional pair" and "the exceptional pair", which is ambiguous. **Fix:** at the start of Step 3 add: "For every integer M with 8 | M fix an element e(M) as in P2.S2.R15. In what follows 'the exceptional pair modulo M' means e(M) when e(M) ≠ none." Then define bad s through e(M_s).

## P2.S3.R04 (Mean square over prime moduli): **minor**
Lean `QH.meanSqK`: ∃C>0 ∀ε∈(0,1] ∀K≥1 ∃Y0 ∀Y≥Y0 ∀ admitted (U,m0,a0) whose prime factors p satisfy p ≤ Y^{ε/5} or p > (Y^K)^400: `MeanSq C ((Y^K)^400) (PPset m0 a0 U) [Y,Y^K]`. `MeanSq` and `S` are as defined in the text, with cN y n = Λ(n)min(1,y/n), sP = Σ_p and RR = Σ_*. The text's statement is the Lean statement with the existential C replaced by an explicit C_* = C3 + 25C1² + 36 + 60C1 + C4². This is a strengthening, and the written proof establishes it.

Proof: the structure is `meanSq_abs` and `pairs_one`/`pairs_r` (PROOF-READ): Step 1 is `hq`, Steps 2 to 4 are `meansq_expand`, `abs_pair_sum_eq` and `meansq_split` with s0 = max(n*,2), and the thresholds Y1, Y2, Y3 = Y0(ε,800K,K+1) and 3 are Lean's. The four elementary bounds are the paper's own derivations, and I recomputed them all:
- (5.1) Σ_p ≤ log y + 2 log p ≤ 3 log y.
- (5.2) For the tail, ∫_y^∞(2log v −1)v^{−2}dv = (2log y+1)/y, which gives 4 log4 · log y/y. With 18 + 18log4 + 16log4 this gives C3 = 18 + 34 log 4.
- (5.3) The Abel summation identity is correct, and Σ min(1,y/l²) ≤ 3√y. This gives C1 = 3(log4+4)+3.
- (5.4) Using P1.S4.R08 (ii) and log Z ≥ log 2 gives C4 = 3 + 4/log 2.
- Step 6 is correct: z log y ≤ 4√y, and η(Σc)² ≤ C4² y.

Finding R04-1 (minor). Remark `rem:R04-largesieve` is inaccurate. In this range (moduli q > Z², |P| ≍ U/log U with log U ≥ Y^{ε/6}) the classical (multiplicative or quadratic) large sieve gives a bound of order (|P| log U + Z)Σ|a_n|², which is useless here. The large sieve also admits arbitrary coefficients, so "which is why the coefficients κ may be arbitrary" is a non sequitur. **Fix:** replace the remark by: "The bound is not deduced from the large sieve (A.2.10): the proof uses orthogonality in the modulus, through the cancellation of \cref{res:P2.S3.R03} in prime sums of Jacobi symbols." Editors: drop A.2.10 from the deps of P2.S3.R04 (it is unused, as the evidence says) and add P1.S4.R08 (used in (5.3) and (5.4)).

## P2.S3.R05 (Maximal inequality and share of bad moduli): **correct**
Lean `QH.bad_share`: ∀C≥0, τ>0, η>0 ∃Y0 ∀Y≥Y0 ∀X Z P B κ (|κ| ≤ 1, MeanSq C Z P [Y,X], B ⊆ P, every q∈B bad) → |B| ≤ η|P|. This is equivalent to (c). (a) is `bs_block` (1 ≤ Y ≤ W ≤ 2Y, w(q) ∈ [Y,W], conclusion 4CY log(2Y)|P|) and (b) is `bs_markov` (Y ≥ 2, conclusion 32C/τ · Y^{−τ}|P|). Both are exact.

Proof, PROOF-READ:
- vD_q(v) = S_q(v;Z,κ·1_{n>v}) is correct, and so is the identity min(1,y2/n) − min(1,y1/n) = ∫ n^{−1}1_{v<n}.
- Cauchy–Schwarz with y−Y ≤ Y is correct, and (a) follows.
- (b): log(2Y) ≤ 2log Y ≤ 2Y^τ/τ, and 4·8 = 32.
- (c): the dyadic blocks [2^hY, min(2^{h+1}Y,X)] are Lean's, and the geometric sum is correct.
- The explicit description of Y0 is valid because the factor is non-increasing in Y (C ≥ 0).

## P2.S3.R06 (Contour bound in a zero-free box): **minor**
The Lean statements match:
- (b) `tail_contour` (δ ∈ (0,1/800], ∃K ≥ 0, χ ≠ 1, 2 ≤ Q, N ≤ Q, ZeroFreeBox Q χ, z ≥ 1, 0 < η ≤ 1; negLD = −L'/L) is the text's (b).
- (a) `tail_box_negLD` (any δ > 0, Re s ≥ 1 − 1/400 + δ, |Im s| ≤ Q−1) is (a).
- (c) `tail_diff_schi` (any χ, z ≥ 1, h > 0) is (c).
- `ZeroFreeBox Q χ` := ∀s, Re s > 1−1/400 and |Im s| ≤ Q imply L(s,χ) ≠ 0. This is the text's definition.

Proof: the route is Lean's: `tail_shift_identity` is eq:R06-id, followed by the four contour pieces, `tc_left_int`, `tc_log_bound` and `tail_box_negLD`. I recomputed:
- the residue −(L'/L)(1)y and the orientation of eq:R06-id (correct);
- |I_∞| ≤ 16(1+C_R)z²/Q, |I_±| ≤ 16K_B L_Q z²/Q and |I_0(y1) − I_0(z)| ≤ 40K_B L_Q² η z^{σ1} (using 1+400Q ≤ Q^{10});
- the final constants 12, 11 and 7 after dividing by 2π;
- (L1) (C_R is finite because −ζ'/ζ(σ) − 1/(σ−1) → −γ, and |1/L| ≤ σ/(σ−1));
- (L2): with r = 11/20, zeros in radius 11/40, validity radius 11/80 ≥ 47/540, and |L| ≤ 2N|w| on Re w ≥ 1/2 (all correct);
- (a) (log(N(|τ|+2)) ≤ 3L_Q, and Re ρ ≤ 1 − 1/400 for ρ ∈ 𝒵_τ).

The form of Landau's lemma quoted (Titchmarsh §3.9 Lemma α) is the published one.

Finding R06-1 (minor, W3). The classical inputs (Landau's lemma, Jensen's formula, the kernel formula) are cited directly to textbooks and not through an Appendix A entry. **Fix:** cite A.2.6, whose "partial fractions of L'/L" (Davenport ch. 16, MV Lemma 12.1) gives exactly the local expansion and zero count of (L2), or ask the editors for an Appendix A entry "Landau's lemma (Titchmarsh §3.9 Lemma α)". The "Davenport ch. 17" reference for the kernel 1/(w(w−1)) needs checking (Davenport uses the kernel 1/w there). The computation is shown in the text, so nothing rests on the reference.

Finding R06-2 (minor, C.1(6)). "χ has no zero in the box of height Q" is defined for every Dirichlet character, but for principal χ the point s = 1 ∈ 𝓑_Q is a pole, and C.1(6) requires that it be excluded explicitly. "χ ≠ 1" is used for "non-principal" (see "(so N ≥ 3)"). **Fix:** define the notion only for non-principal χ (every use, here and in P2.S3.R07 and R08, is non-principal), and write "non-principal" in place of "χ ≠ 1" in R06 and R07.

## P2.S3.R07 (What a zero-free box gives): **minor**
The Lean statements match:
- (a) is `QH.kappa4_loglog` (∃C, l0 ≥ 1: l0 ≤ log Q and GoodC Q χ imply |L'/L(1)| ≤ 1000 log log Q + C), with `GoodC` = χ ≠ 1, N ≤ Q, ZeroFreeBox. The text gives explicit l0 = 20000 and C_a = 2K_{1/4000}+804.
- (b) is `QH.kappa4` (0 < ε < 1/52, A > 0).
- (c) is `QH.tailK`, and its second sentence is `QH.kappaC`.
- (d) is `finite_splitting_of_group` (GFiniteSplit: Gchi = −Sz − x·tailL for 0<x≤z).
- (e) is `QH.box_of_S`: Box = GoodC, |L'/L(1)| ≤ C log Y, |Gchi| ≤ y^{1/2+τ} on [Y,Y^K]. Here χ(n) = κ(n)J q n; the text restricts to odd q and n ≥ 1, which is harmless and covers the only use.
- (f) is `Deduction.mertens_upper` (Σ_{n≤y} Λ(n)/n ≤ log y + 2, y ≥ 1).

Proof, PROOF-READ: the parameters are Lean's. In (a): δ = 1/4000, z = L_Q^{1000}, η = L_Q^{−5}. In (c): δ = ε/(1600K), η = Y^{−2K}, Z = Y^{400K}, h = Y^{398K}, with the three conditions of `tailK_num`. Thresholds of (e) = `box_of_S`'s max(Y1,Y2,16). I recomputed:
- (a): z^{σ−1} = L_Q^{−9/4} and L_Q^{1006} ≤ Q at l0 = 20000, so |T_z| ≤ 2K+802.
- (b): 200ε + 2/13 ≤ 4, and l/26000 − log l > 0 at 4·10^5.
- (c): Z^{σ−1} = Y^{−K+ε/4}, the second term ≤ K_δY^{404K}e^{−Y^{ε/6}}, the third ≤ 802, and the |L'/L| ≤ 403 log Y step.
- (d): the identity holds.
- (e): 2Y^ε ≤ Y^{1/2} for Y ≥ 16.
- (f): the Legendre-identity reduction to Ψ(N')+1+log N' ≤ 3N'. The case N' ≥ 25 gives 2.39s'² + 2.06s' + 1.78 ≤ 3s'². The case N' ≤ 24 needs the concave quadratic −N'²/16 + 2.095N' − 5.56, which is positive at N' = 3 and at N' = 24.

Finding R07-1 (minor, notation). In the proof of (a), "K := K_δ" clashes with K ≥ 1 (the window exponent) of (c) and (e) in the same proposition. **Fix:** write K_{1/4000} throughout the proof of (a).

Finding R07-2 (minor, interface). The threshold of (e), max{Y0^{(c)}(ε,1), Y0^{(c)}(ε,K), 16}, is not named, but P2.S3.R08 (chunk b) cites "the threshold of P2.S3.R07 (e) for (ε,K)". **Fix:** define Y0^{(e)}(ε,K) := max{...} in the statement of (e).

Finding R07-3 (minor, density, optional). (f) re-derives a Mertens bound in 10 lines. P1.S4.R08 (ii) (≤ log M + log4 + 4) would suffice, with C_a := 2K_{1/4000} + 806 + log 4 and 403 replaced by 407; R08 (chunk b) quotes C = 403 and would follow. Keeping (f) is defensible, since `Deduction.mertens_upper` is a Lean root of this unit. If kept, nothing changes.

Finding R07-4 (minor, typesetting). Overfull boxes: 10.6pt (proof of (a), "Here z^{σ−1} = ..."), 7.2pt (proof of (f)), and 6.0pt in R03 Step 5. **Fix:** display the three-term estimates.

---

## Section-level findings

Finding S-1 (minor, W3/W7/C.1(9)). The conventions paragraph justifies ∏_{p≤N}p ≤ 4^N by "(Mathlib, \texttt{primorial\_le\_4\_pow})". This puts a Lean/Mathlib identifier in the running text and gives a justification that is neither a numbered result nor an Appendix A entry. The bound is used in R02 (c), R04 (5.2) and R07 (f). **Fix:** "(proved in Step 1 of the proof of \cref{res:P1.S4.R08}; cf. A.1.4)".

Finding S-2 (minor, W6). Notation:
- n (fixed letter of C.1: n = |A|) is used as the summation variable throughout (S_q, R05 to R07). P1.S2 and P2.S2_a use l, but P2.S2_b and P2.S3_b also use n, so a paper-wide editorial decision is needed.
- σ (C.2: the selection of automorphic realisations) is used as a sign in R03 (b).
- The section introduction cites "(C.2)", a blueprint label that does not exist in the paper.
- P(U;m0,a0) is written with semicolons, while P2.S2.R16 writes P(U,m0,a0).

**Fix:** the editors fix the summation letter. Rename the sign in R03 (b) (for example ϵ_0). Replace "(C.2)" by a reference to the notation section of Part 0. Use one spelling of P(U,m0,a0).

Finding S-3 (minor, deps, editor action). Add P1.S4.R08 to the deps of P2.S3.R04 and P2.S3.R07 (R07 uses it only if R07-3 is adopted). Add P2.S3.R04 to the deps of P2.S3.R07 (for the notation S_q in (e)). Drop A.2.10 from the deps of P2.S3.R04. The deps of P2.S3.R06 are empty, as confirmed. All the additions are consistent with file order.

## Evidence discipline
The claims in the evidence file match what I read: R03 (twistK, final_ineqK, page_across, jacobi_class, jacobi_separate, twist_one, twist_decomp, liX_pow_le), R04 (meanSqK, meanSq_abs, MeanSq, S, sP, RR), R05 (the whole of BadShare: bad_share, bs_block, bs_markov), R06 (tail_contour, tail_box_negLD, tail_shift_identity, tc_left_int, tail_diff_schi), and R07 (kappa4_loglog, kappa4, kappaC, tailK, tailK_num, box_of_S, mertens_upper, GoodC, Box, Gchi, tailL). The statement-read items (R04's Lean helper lemmas, the classical inputs of R06) are replaced in the text by computations that are shown or by cited classical statements, as W4 and W5 allow.
