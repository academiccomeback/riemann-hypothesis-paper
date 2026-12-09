# Referee report: P2_S2_b.tex (units P2.S2.R17 to P2.S2.R17k)

Referee for chunk P2_S2_b (chunk 2 of 3 of P2.S2). I did not write this file. Every statement was compared with the Lean statement (`rhq.py sig/src`) and every proof with the Lean proof body (files listed per unit). Evidence marks are mine.

**Overall verdict:** no blocker, no major. All 12 units are present, in file order, labelled `res:<id>`, with origin marks ([C] for R17, [F] for the others) and `\Lean` lines containing every `lean_roots` entry. No ledger entries, and none are needed: every step can be reconstructed and is reconstructed. All statements agree with Lean, with the explicit constants of the Lean proofs. I redid all numerical steps (see below) and found no error. The findings are minor: notation (W6), one imprecise justification in R17e, editorial items for the blueprint (root order, deps, a statement that grew), and density.

**Build:** `build_section.py ... --name P2_S2_b_ref`: OK, 12 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 3pt). There are 3 undefined references to other chunks: `res:A.2.8`, `res:P2.S2.R15` (chunk a is not yet written) and `res:P2.S2.R20` (it is defined in P2_S2_c.tex).

---

## P2.S2.R17 (theorem, Origin C): verdict MINOR

Evidence:
- STATEMENT-READ `UpperTheory.T3.SmallOne` (`∃ A ≥ 1, ∀ M ≥ 2, ∃ p prime, p % M = 1 ∧ p ≤ M^A`) and `GlobalTheory.EX.SmallPrimeOne` (identical). Printed (i) matches.
- PROOF-READ `UpperTheory.T3.exists_three_primes_one_mod_le_rpow` (61 lines). Printed (ii) matches, with C8 = (1+(2A+(2A+2)A))A, the three chained applications at the moduli 15N, p·15N and N·p·p', and distinctness from p' % p = 1, q0 % p = 1, q0 % p' = 1. I redid the exponent bookkeeping (15N ≤ N², etc.).
- STATEMENT-READ `GlobalTheory.Published.Linnik` (= A.2.8: ∃ C, L > 0, ∀ coprime a, q ≥ 1, leastPrimeMod a q ≤ C q^L). The conversion in (i) is correct: c_L ≤ 2^{e_L} ≤ M^{e_L} for M ≥ 2.
- PROOF-READ `UpperTheory.T3.smallOne_of` and STATEMENT-READ `GlobalTheory.Lin.PrimesRel`, `IsExc`, `ExcData`, `Emain`, `Li`. The "route of the formalization" paragraph is accurate: K = N², Y = (4M)^K, a prime in (Y, 2Y], A = 3K+1, and p = 3 for M = 2.

Findings:
1. (minor, W1/W7, editorial) The first Lean root `GlobalTheory.Lin.primesRel_holds` states PrimesRel, not the printed statement. The printed (i) is `UpperTheory.T3.smallOne : SmallOne` and (ii) is `exists_three_primes_one_mod_le_rpow`. Fix (editors): reorder `lean_roots` so that the `\Lean` line starts with `UpperTheory.T3.smallOne, UpperTheory.T3.SmallOne, UpperTheory.T3.exists_three_primes_one_mod_le_rpow`. Move `primesRel_holds`, `primesInProgressions_relativeError`, `LogFree.zero_density`, `PsiRel.psiAP_relative`, `smallOne_of`, `smallPrimeOne_of_primesRel` to the unit that will print PrimesRel (R15, per its "state once" note) or to Appendix B. The deps P2.S2.R03 and P2.S2.R15 are not used by the printed (cited) proof.
2. (minor, W6) There are symbol clashes with the global notation:
   - $C_8$ in (ii) is an absolute exponent, but C.4 level 6 reserves $C_8$ for the host-supply constant, with $C_8\ge C_0'=J+o+8N_\psi$, which depends on $\psi$ and $\varepsilon$. In Lean the corollary's C8 feeds `UpperTheory.T3.levelData` as an absolute constant.
   - $e_L$ in the proof of (i) clashes with the level-0 exponent $e_L=0$ of C.2/C.4, and $c_L$ is close to $C_L=4$.
   - The route paragraph reuses the fixed letter $b$ ("$p\equiv b$") and $K$ ($=\mathbb Q(\sqrt{-d})$).

   Fix: rename the exponent of (ii) (for example $C_{\rm Lin}$) and let the editors state how the level-6 $C_8$ is chosen relative to it. Rename $e_L,c_L$ (for example $e',c'$), and rename $b$, $K$ in the paragraph (for example $b'$, $K'$).
3. (nit) Route paragraph: "In its range of X this is stronger than R15" is imprecise. Fix: write "it holds for every M ≥ 3 and every X ≥ M^{c_2}, a wider range than that of Theorem R15".

## P2.S2.R17a (definition, Origin F): verdict MINOR

Evidence: PROOF-READ `GlobalTheory.Hk.LFam` (21 fields, `LamIdealOfNotPrimePow.lean` 12-41) and `aChi`, `lamChi`, `res`, `mel`, `F`, `psi`, `ell`, `ExcZ`, `two_lt_ell`, `half_lt_re_of_region` (lines 48-86).
- (F1) to (F7) match the fields `B_ge … sq` exactly. (F3) runs over `Icc 1 ⌊x⌋₊`; (F4) is a `tsum` that includes n = 0, where a = 0; (F6) and (F7) are trivial at n = 0, so stating them for n ≥ 1 is correct; for real χ, `(χ g).re` = χ(g).
- `res`, `mel` and `F` match.
- The totality conventions are made explicit: F_χ and I_χ are defined on Re s > 1/2 only.
- ExcZ is restricted to 0 < c_0 ≤ 1. Lean has no restriction, but ExcZ has no users in the cone, and P2_S2_c uses c_0 ≤ 1/20, so this is harmless.
- I checked the bound α ≤ 14n (`RealChar.a_le`, `LFam.a_le_mul`) and the twisted count 10|G|√y (`LFam.norm_sum_aChi_sub_le`).

Finding:
4. (minor) $D_\chi(s)=\sum\lambda_\chi(n)n^{-s}$ is *defined* for Re s > 1, but its convergence is shown only later, in R17c(i). Fix: add one clause in R17a: "which converges absolutely, since $\abs{\lambda_\chi(n)}\le\sum_g\lambda(g,n)\le2\vM(n)$ by (F5)". R17c(i) can then cite it. (The remark after the definition, on which axioms are used where, is correct as checked against the proofs.)

## P2.S2.R17b (lemma, Origin F): verdict CORRECT

Evidence: STATEMENT- and PROOF-READ `GlobalTheory.Hk.RayCont.continuation_growth` (206-250): analyticity via `differentiableAt_mel`; (ii) via `LSeries_eq` (Abel summation) and `sum_norm_isBigO`; (iii) via ‖mel‖ ≤ 200B, ‖res‖ ≤ 4B and nlinarith; (iv) via `mel_conj`, `conj_res`.
- The printed proof gives the same constants: 10B/(σ−1/2) ≤ 200B at σ ≥ 11/20; 4B|s| + 200B|s||s−1| ≤ 204B(|s|+1)² ≤ 300B(|s|+1)².
- The partial summation and the identity $\sum\alpha_\chi n^{-s}=s\mathcal I_\chi+sr_\chi/(s-1)$ are correct.
- (iv) is restricted to Re s > 1/2 (Lean: all s), which is consistent with the definition.

## P2.S2.R17c (lemma, Origin F): verdict MINOR

Evidence: STATEMENT- and PROOF-READ `GlobalTheory.Hk.LogDeriv.logDeriv_F` (255-295) and `norm_ge_of_conv` (125-196): `eq_exp_of_conv` is applied to (aChi, lamChi) and to (1, Λ) through `vonMangoldt_sum`; the bound uses `LLower.norm_LSeries_le`.
- The printed proof follows it. I checked $(\mathcal L e^{-H})'=0$, the limit σ → ∞ with the bound $2^{2-\sigma}\sum|c_n|n^{-2}$, $|H|\le2\log\zeta(\sigma)$, $\zeta(\sigma)\le\sigma/(\sigma-1)$, and (iv).

Finding:
5. (minor, density/W3) The paper re-derives $\zeta(\sigma)=\exp(\sum\vM(n)(\log n)^{-1}n^{-\sigma})$ "by the same argument". This is a textbook fact, the Euler product. Fix: replace it with one line (Euler product: $\log\zeta(\sigma)=\sum_p\sum_{k\ge1}p^{-k\sigma}/k=\sum_n\vM(n)(\log n)^{-1}n^{-\sigma}$). Keep the exponential formula for $\mathcal L_\chi$, which has no Euler product. Also replace "Montgomery and Vaughan, Chapter 1" with precise theorem numbers, or with an Appendix A entry for the two Dirichlet-series facts.

## P2.S2.R17d (lemma, Origin F): verdict CORRECT

Evidence: STATEMENT- and PROOF-READ `GlobalTheory.Hk.LFamPos.positivity` (66-104), `hasSum_re`, `w_nonneg`, `pm_one`, `trig`.
- The statement matches, with Lean's ψ written χ'.
- The proof matches: termwise positivity, $3+4\cos\theta+\cos2\theta=2(1+\cos\theta)^2$, $(1+\chi(g))(1+\chi'(g))\ge0$. Only (F5) is used.

## P2.S2.R17e (lemma, Origin F): verdict MINOR

Evidence: STATEMENT- and PROOF-READ `GlobalTheory.LogDerivZeros.main` (125-242), `exists_factor`, `norm_logDeriv_le` (49-106), `norm_le_of_sphere`, `norm_one_sub_conj_mul`.
- The explicit constant $C=c_1^{-1}+\frac{8\rho_2}{(\rho_2-\rho_1)^2}(1+c_2/c_1)$ is Lean's `c1⁻¹ + A(1 + c1⁻¹c2)`.
- Steps 1 to 6 follow Lean line by line: Borel–Carathéodory on the circle of radius (R−r)/2 and the Cauchy estimate; the Blaschke-type factor (1 − w̄z); N c_1 ≤ L; the growth bound M(1−ρ_2)^{−N} = |φ(0)|e^{L+Nc_2}; K ≤ (1+c_2/c_1)(1+L). I redid all of them.

Findings:
6. (minor) Step 2: "$\mathcal Z$, a discrete subset of a compact set, is finite" is false as stated (compare {1/n}). The identity theorem also needs a connected open domain, not "the closed unit disc is connected". Fix: "φ is holomorphic on a disc $\abs z<1+\eta$ for some η > 0 (by compactness), which is connected, and φ ≢ 0 there; so its zeros have no accumulation point in that disc. Hence $\mathcal Z$, a closed set of isolated points of the compact disc $\abs z\le\rho_2$, is finite, and each zero has finite order."
7. (minor, W3/W6) External inputs are cited only at chapter level: Borel–Carathéodory ("Titchmarsh, The Theory of Functions, Chapter 5"; the theorem is §5.5). Give a precise reference or an Appendix A entry. Notation: $m_w$ reuses the fixed letter $m$ (number of lifts, C.1); $c_1,c_2$ clash with the level-7 constants $c_1,c_2$ of C.4; $K$ (Step 1, and later $K_{\rm zf}$ in R17g) clashes with $K=\mathbb Q(\sqrt{-d})$. Fix: write $\operatorname{ord}_w\phi$ for $m_w$ throughout, rename $c_1,c_2$ (for example $c_\rho,c'_\rho$), and rename $K$ (for example $\kappa_1$ or $H$).

## P2.S2.R17f (lemma, Origin F): verdict CORRECT

Evidence: STATEMENT-READ `GlobalTheory.HkLocal.logDeriv_local`; PROOF-READ lines 21-80 (affine map c + (7/10)z, radii (5/7, 6/7), M = 300B(|t|+3)², |φ(0)| ≥ (1/4)(1/25), constant 12C) and `analyticOrderNatAt_comp_affine` (orders preserved). The transport lines 80-157 are STATEMENT-READ only; the printed transport argument is the standard one and is correct.
- I redid the numbers: $100\cdot300\cdot\frac94\cdot\frac14=16875<8^5$; $X_t\ge8$ gives $X_t^2\cdot8^5\le X_t^7$ and $1+L\le8\ell(t)$; $\frac{10}7\cdot8=11.43\le12$.

## P2.S2.R17g (lemma, Origin F): verdict MINOR

Evidence: STATEMENT- and PROOF-READ `GlobalTheory.Hk.ZeroFree.re_LSeries_le` (40-102), `inv_le_ell` (143-284) and `zero_free_region` (286-311). K = 300C and c = 1/(4K+400) as printed.
- Part (i) generalises `re_LSeries_le` (σ−1 ≤ 3/4 instead of ≤ 1/2; the sum over S weighted by orders). The proof covers it, since |σ − 5/4| ≤ 1/2 iff 3/4 ≤ σ ≤ 7/4, and dropping the terms of $\mathcal Z_t\setminus S$ is allowed by positivity.
- Case 1 checked: $\frac14+\frac{31}{400}<\frac35$; $60y^2-4621y+54000$ is −7260 at y = 60 and −4621 at y = 61; $\frac{120}{4621}-\frac1{60}=\frac{2579}{277260}$; $554520/2579<216$.
- Case 2 checked: pole bounds 1/(156τ) under $\gamma^2\ge900\tau^2$, resp. $4\gamma^2\ge900\tau^2$; $\frac12+\frac5{156}-\frac47=-\frac{43}{1092}$; $9828/43<229$.
- Step B is checked.

Findings:
8. (minor, editorial) The printed statement adds a part (i), the weighted form of the carried root `re_LSeries_le`, which is not in the blueprint sketch. It is correct, and it is needed because R17h now uses it. Fix (editors): update the sketch of P2.S2.R17g and record that R17h depends on R17g.
9. (nit) "(The hypothesis Re s ≥ 3/4 is not needed.)" Under the paper's convention F_χ(s) is defined only for Re s > 1/2, so the hypothesis does carry the meaning of "F_χ(s) = 0". Fix: "(Of the hypothesis Re s ≥ 3/4 only Re s > 1/2 is used, so that F_χ(s) is defined.)"

## P2.S2.R17h (lemma, Origin F): verdict MINOR (editorial only)

Evidence: STATEMENT- and PROOF-READ `GlobalTheory.Hk.RealZero.main` (135-258), `exists_bound` (72-108), `term_lemma_3`, `le_order` and `false_of_le_of_mul_hundred_mul_add_one_eq_one`.
- Constants c = 1/(100(C_loc+1)) and σ = 1 + 2c/ℓ(0).
- The case analysis matches `main`: for χ = χ', two zeros or a double zero, using `le_order` with k = 2; for χ ≠ χ', one character trivial, or both non-trivial with the four-term inequality, where χχ' ≠ 1.
- The key inequality is checked: 1/c = 100(C+1) gives $50(C+1)+4C-\frac{200}3(C+1)<0$.
- (eq:R17h-bound) is R17g(i) at t = 0 with $P=\delta_\varphi\ell/(2c)$. This is equivalent to Lean's `exists_bound`.

Finding:
10. (minor, editorial) The proof uses R17g(i), which is not in the unit's `deps`. It precedes R17h in file order, so the order check is unaffected. Fix (editors): add P2.S2.R17g to the deps of P2.S2.R17h. No change to the text.

## P2.S2.R17i (lemma, Origin F): verdict CORRECT

Evidence: STATEMENT- and PROOF-READ `GlobalTheory.Hk.LFam.exp_sum_bounds` (255-291), `norm_theta_small`, `norm_theta_large`, `tsum_exp_eq_integral`, `integral_integral_exp_kernel`, `integral_theta`, `norm_aChi_le` and `res_eq_sum`. C = 2S+4 with S = 14 Σ n e^{−n/2}, as printed.
- I checked $tn\ge t/2+n/2$ via $(t-\frac12)(n-\frac12)\ge\frac14$, $e^{-t/2}\le2/t$, and the Tonelli bound 20B.
- The integral identity follows Lean's route, the kernel $te^{-ty}$ and Fubini.
- Integrability of $\vartheta_\chi$ is stated and proved in the paper; Lean's statement omits it (Bochner convention), and the paper states this in its evidence.

## P2.S2.R17j (proposition, Origin F): verdict MINOR

Evidence: STATEMENT- and PROOF-READ `GlobalTheory.Hk.RealChar.norm_F_one_ge` (343-422), `besW_le_integral` (176-201), `integral_le` (255-292), `kerW_le`, `besW_one_le`, `scale_integral`, `integrableOn_wt`, `min_le_sqrt` and `bRe_one`.
- A = 45, c = min(1, δ²w_0/8), δ = min(1, w_0/(2(C²K+1))) with K = ∫wt, s = δ/B^{22}, v = s².
- The printed proof matches step by step. I checked: $\mathcal K\le12y^{-3}$ (6·Γ(3)); $Q_0=2+\frac23=\frac83$; the lower bound uses only the first inequality of (F7) and c(1) = 1; the decomposition $\frac{r_1}v\vartheta_\chi+\mathcal R$; $Q_0E^2\sqrt v=Q_0C_\vartheta^2\delta_0\le w_0/2$; $vw_0/(2r_1)\ge\delta_0^2w_0B^{-45}/8$.

Finding:
11. (minor, style/W6) The sentence between the `\Lean` line and the proof ("Besides (F1) and (F2) … without a class number formula") is commentary placed before the proof. Fix: move it after the proof as an unnumbered sentence, and say there that only the first inequality of (F7) is used. Notation: $E=C_\vartheta B^{11}$ clashes with the host field $E$ (C.2), and $\mathcal J$ is close to $J$ of C.4 level 6. Fix: rename (for example $E_\vartheta$). Also state explicitly that $F_\chi(1)$ is real for real χ, since the upper bound compares it with real numbers (it follows from $\vartheta_\chi$ real and R17i(ii)).

## P2.S2.R17k (lemma, Origin F): verdict MINOR (cross-chunk consistency)

Evidence: STATEMENT- and PROOF-READ `GlobalTheory.Hk.LFam.real_zero_far_from_one` (47-76) and `norm_deriv_F_le_near_one` (11-45).
- (A, c) = (A'+1, c'/18000).
- The Cauchy estimate on circles of radius 1/10 uses Re w ≥ 13/20 and (|w|+1)² ≤ (47/20)² < 6, giving |F'| ≤ 18000B. The mean value inequality on [β, 1] then gives the result. The printed proof matches.

Finding:
12. (minor, cross-chunk) R17k prints the exponent as the number 46 and the constant as $c_\beta$. But P2_S2_c.tex (R17l) refers to "the exponent $A$ of R17k" and "(A, c) = (A_9, c_k)". It also calls the constants of R17g and R17h $c_g$ and $c_h$, where this chunk has $c_{\rm zf}$ and $c_{\rm ex}$. Fix: harmonise. Either name the exponent in R17k ($A_\beta:=46$) and have R17l use $c_{\rm zf},c_{\rm ex},c_\beta,A_\beta$, or edit R17l to say "$A_9=46$, $c_9=\min(c_\beta,1)$".

---

## Rules check (W1 to W12, density)

- W1/W5: an evidence file is present, and its PROOF-READ claims are consistent with what I read. The units marked Evidence SR in the blueprint (R17b to R17i) are now proof-read.
- W2: statements are precise, constants are explicit and absolute (level 0), and Lean totality is made explicit (R17a, R17b(iv), R17i(ii)).
- W3: no forbidden phrases, and no later results used in proofs. Textbook analysis inputs (Borel–Carathéodory, Cauchy estimate, holomorphic parameter integrals, Dirichlet-series algebra) are cited loosely (findings 5 and 7).
- W4: R17 is cited (A.2.8) and compared with `GlobalTheory.Published.Linnik`, with no mismatch. The others follow the formalization.
- W6: notation clashes (findings 2, 7, 11). The letters n, t, r_χ, ψ(y, χ), ℓ(t) are used as in the approved sketches; the editors have accepted them.
- W7: no Lean identifiers in the running text; root order of R17 (finding 1).
- W10: amsart environments, no em dashes, British spelling ("factorisation"; "formalization" as in the blueprint), no footnotes.
- W11: no novelty claims.
- Density: R17e is a classical lemma proved in full. This is legitimate in mode prove until an Appendix A entry exists (blueprint note); the editors may later cite it instead. Finding 5 (ζ exponential formula). No proof is too thin.
