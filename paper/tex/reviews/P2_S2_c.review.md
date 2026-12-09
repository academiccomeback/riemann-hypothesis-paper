# Referee report: P2_S2_c (Part II, Section 2, chunk 3 of 3)

File reviewed: `tex/sections/P2_S2_c.tex` (382 lines), with `P2_S2_c.evidence.md`.
Units (file order of `results_part2.jsonl`): P2.S2.R17l, R17m, R17n, R17o, R17p, R20, R22 (split into R22.L1, R22.L2, R22.L3, then R22), R23.

## Summary

The Lean statement, and the Lean proof body where there is one, were checked for every unit against the text. All 8 statements agree with Lean. Each is either exactly the Lean statement or a stronger version that implies it: R22 names the explicit family, L3(ii) sums over all ideals, and L3(v) holds for all p. I re-derived every proof step by step, including all the numerical constants. None of them has a mathematical gap.

- Blockers: 0. Majors: 0. Minors: 11.
- The findings concern four things: citations outside Appendix A (W3 bookkeeping), notation that is inconsistent with chunk b or reuses reserved letters (W6), the W9 process for the R22 split, and the lean_roots of R23 (census C18-R21) that are not covered.
- Build: `build_section.py ... --name P2_S2_c_ref` gives OK, 15 pages, 0 undefined control sequences, 0 multiply defined labels. There are 24 undefined references, all to other chunks or to Appendix A. There are 2 overfull boxes above 10pt (13.5pt in R22.L1(ii) near line 236; 11.0pt at the end of R23 near line 380).
- Completeness: all 8 units are present, in file order, labelled `res:<id>`, each with `\Origin{F}` and a `\Lean` line. There are no ledger remarks, and none is needed: every step was reconstructed.

## Per unit

### P2.S2.R17l: exceptional sets. Verdict: minor

- Evidence: `GlobalTheory.Hk.ShortInt.zeros`, read in full (TrivialClassShortInterval.lean 20-102). Statement: `∃ c₀ A c, 0<c₀≤1/20, 0<A, 0<c≤1, ∀𝓕 ∃Z, (∀χ, ExcZ χ c₀ (Z χ)) ∧ uniqueness ∧ ∀β∈Zχ, 3/4≤β ∧ c/B^A ≤ 1-β`. The proof steps `key`, `keyR`, `uniq`, `gap` and `ex` correspond to Steps 1 to 4 of the text. The constants are c₀ = min(1/20, c4, c5), A taken from R17k, and c = min(c9, 1), exactly as in Lean. `LFam.ExcZ` was unfolded and agrees with the definition in R17a. The added clause "Z_χ = ∅ unless χ is real" follows from Step 1, as the text states. The statement is correct and the proof is correct.
- Finding (minor, notation): the proof calls the constants of R17g, R17h and R17k "c_g", "c_h" and "(A_9, c_k)". Chunk b defines them as $c_{\mathrm{zf}}$ (R17g), $c_{\mathrm{ex}}$ (R17h), and $c_\beta$ with the explicit exponent 46 (R17k). The statement says "the exponent $A$ of R17k", but R17k has no letter $A$.
  Fix: write $c_0=\min(\frac1{20},c_{\mathrm{zf}},c_{\mathrm{ex}})$ and $c_9=\min(c_\beta,1)$, and replace "One may take for $A_9$ the exponent $A$ of R17k" by "One may take $A_9=46$ (Lemma R17k)". Then R20 gives $A=47$, as the blueprint sketch of R20 says.

### P2.S2.R17m: $F'/F$ minus the exceptional pole. Verdict: minor

- Evidence: `GlobalTheory.Hk.LogDerivHalf.logDeriv_sub_exceptional_le` (LogDerivSubExceptionalLe.lean 92-261) and its local lemmas `ell_le`, `exists_bound_LSeries`, `order_eq_one`, `norm_one_div_le`, `sum_le_of_card_le_one` were read in full. The Lean constant is `C₁ + 4C₁/c₀ + 10 + K + 3`, with K = 2Σ Λ(n) n^{-7/4}, which is identical to the text's $C_f+4C_f/c_0+K_0+13$. The case split is the same as Lean's: Re s ≥ 7/4, and then in the disc case three sub-cases (Z empty; β in Z_t, order 1; β outside Z_t, |s−β| ≥ 1/10). I checked $\ell(t')\le\ell+\log\frac{13}{10}\le\frac43\ell$ and $\re(s-w)>c_0/(4\ell)$. The added conclusion $F_\chi(s)\ne0$ correctly makes explicit Lean's total quotient `deriv F s / F s`. The statement is correct and the proof is correct.
- Finding (minor, notation): the text says "$C_f$ is the constant of R17f", but R17f names it $C_{\mathrm{loc}}$.
  Fix: replace $C_f$ by $C_{\mathrm{loc}}$ throughout R17m (in the statement and in the proof).

### P2.S2.R17n: truncated Perron. Verdict: minor

- Evidence: `GlobalTheory.PerronCoeff.truncated_perron_of_le_two_vonMangoldt` was read in full. Statement: ∃C>0 ∀c u T, ‖c n‖ ≤ 2Λ(n), 2 ≤ T ≤ u, then ‖Σ_{Icc 1 ⌊u⌋} c n − (1/2π)∫_{−T}^{T} LSeries c(σ_u+it) u^{σ_u+it}/(σ_u+it)‖ ≤ C(u log²u/T + log u). This is exactly the printed statement; Mathlib's `LSeries` ignores the term n=0, which matches $D_\gamma=\sum_{n\ge1}$. `GlobalTheory.PerronPsi.kernel_bound` was read: the case y=1 is handled through arctan, as in the text. I redid the far and near bookkeeping of the text. The far part is bounded by $12C_P(Lu/T)(1+2L)$. The near part is bounded by $24C_PL+48C_P(Lu/T)(1+L)$, using $\log(u/n)\ge k/(2u)$ on both sides and $k\le N$. The total is $C_P[(Lu/T)(120+144L)+48L]\le384C_P(uL^2/T+L)$. Everything is correct. The route differs from Lean's weight function `w` only in bookkeeping.
- Finding (minor, W3): the kernel bound (\ref{eq:P2S2c-K}) rests on Perron's lemma, cited as Davenport ch. 17. The statement is correct: Davenport's lemma holds with $C_P=1$ for all $c,T>0$, $y\ne1$. But it is not an Appendix A entry. The blueprint note says "no entry of Appendix A in this form; mode prove until the editors add one" (RefCheck pending). The archive proves the kernel bound in `GlobalTheory.PerronKernel.truncated_perron_kernel` (TruncatedPerronKernel.lean, 57-line statement, dom 13).
  Fix: either the editors add an Appendix A entry "Perron's lemma (Davenport, Multiplicative Number Theory, ch. 17, Lemma)" in mode cite and the text cites it, or the text proves the kernel bound following TruncatedPerronKernel.lean (`rect_right`, `rect_left`, `far_neg`, `far_pos`, `near`). Also, the `\Lean` line lists `PerronPsi.w`, `w_nonneg`, `harm` and `sum_w`, the archive's weight-function route, which the printed proof does not follow. Either drop them, or mark in the evidence that the printed bookkeeping differs.

### P2.S2.R17o: contour shift. Verdict: correct

- Evidence: `GlobalTheory.Hk.PsiExc.contour` (lines 181-356) was read in full. The hypotheses are `hc₀`, `hc₁`, `hC`, `ExcZ`, u ≥ 2, T ≥ 1, d = c₀/(8 ℓ(T)) and `hb` (the inequality of R17m with C). The conclusion matches the printed one, with η = d. Lean applies `shift` to ψ = F'/F − δ/(s−1), with residues −δ at 1 and 1 at the points of Z' = {β ∈ Z : β > σ}, and it chooses the line with `exists_line`. I checked against the text: the choice of σ ∈ [1−4η, 1−2η]; the claim that the zeros of F in R are exactly Z', all interior; that F(1) ≠ 0; the orientation of the four edges in the residue theorem; the edge bounds $|H_\pm|\le9M_Tu/T$ and $|V|\le4TM_Tu^\sigma$; the factor $1/(2\pi)\le1$; and the remaining zero, which costs $2u^{1-2\eta}$. The sign of $\sum u^\beta/\beta$ is correct. The added remark (no zero on a neighbourhood of $\partial R$) is correct and needed for the version of the residue theorem that is cited. No findings.

### P2.S2.R17p: ψ(u,χ) with the exceptional zero. Verdict: minor

- Evidence: `GlobalTheory.Hk.PsiExc.psi_exceptional` (lines 438-503), `total_le`, `const_le`, `rpow_le` and `norm_psi_le` were read. The constants agree with Lean: δ = c₀/32 (written ϑ in the text), c = δ/2 = c₀/64, K = 9C + 48/c₀, and C = 14 + (2P+22K+2)·24(2/δ)^4. I checked: T = e^{ϑW} ∈ [2, u]; ℓ(T) ≤ 3W; M_T ≤ KW^4; Y ≤ u/T²; and that the total is at most (2P+22K+2)R with R ≤ 24(64/c₀)^4 u e^{−cW}. The statement is correct and the proof is correct.
- Finding (minor, W3): in the case ϑW ≤ 1 the proof uses $\sum_{n\le y}\Lambda(n)\le2y$, cited to Rosser–Schoenfeld (1962, Thm 12). That citation is accurate, but it is not an Appendix A entry. The paper's own result P1.S4.R08 gives only $3y$, and the form used in A.1.4 is $\psi(y)\le3y$, "for orientation only". The constant 14 in C depends on the bound 2y. The archive proves 2y itself: `GlobalTheory.Mem.An.sum_vonMangoldt_le_two_mul` via `psi_le_two_mul`, which uses lcm(1..n) ≤ 4^n for n ≤ 100 by a kernel computation, θ(x) ≤ x log 4, and ψ − θ ≤ ψ(√x) + ψ(x^{1/3}) + ψ(x^{1/5}).
  Fix: either (a) cite P1.S4.R08(i). Then |ψ(u,χ)| ≤ 6u, the left side is ≤ 9u ≤ 18ue^{−cW}, and C becomes 18 + 24(64/c₀)^4(2P+22K+2). Or (b) have the editors extend P1.S4.R08/A.1.4 to ψ(y) ≤ 2y, proved following `psi_le_two_mul`.

### P2.S2.R20: short-interval theorem for L-families. Verdict: correct

- Evidence: TrivialClassShortInterval.lean was read in full (`trivialClass_shortInterval`, `sum_psi`, `sum_est`, `exc_le`, `sum_le_of_unique`, `err_le`). `GlobalTheory.T.exists_lam_zero_sum_shortInterval_ge` is an `exact` of it. The Lean sum over `Ioc ⌊X⌋₊ ⌊X(1+h)⌋₊` is the sum over the integers X < n ≤ X(1+h), as printed. The constants agree with Lean: A = A₉+1, c = min(1, c₇/(2(A₉+2)), c₇c₉/(24C₇)), c' = c₉/4. I checked: Bernoulli's inequality; $X^\beta\le X(1-\Delta_B/2)$, from $e^{\Delta}(1-\Delta/2)\ge1$ for $\Delta\le1$; the subtraction giving $|\mathcal G|S\ge hX\Delta_B/2-3BC_7XE$; and `err_le`, i.e. $12C_7B^{1+A_9}e^{-c_7W}\le c_9e^{-cW}\le c_9h$. The final step replaces $|\mathcal G|$ by $B$ using $S\ge0$. The remark on which axioms are used is correct: of the fields, the Lean proof uses only `B_ge`, `card_le` and `lam_nonneg`. No findings, apart from the explicit value A = 47, which comes with the fix to R17l.

### P2.S2.R22 with R22.L1 to R22.L3: the ray-class family. Verdict: minor

- Evidence: `GlobalTheory.Hk.exists_lFam_ray` (ExistsLFamRay.lean 73-129) was read. Lean states only that some L-family exists with B = 4dM² and λ(0,p) ≠ 0 ⇒ NormOne. The printed proposition (the explicit tuple $(\mathrm{Cl}_M,4dM^2,2\pi/(\sqrt dM^2),\alpha,\lambda)$) is the Lean construction, so it is stronger, and it implies the Lean statement. `GlobalTheory.Mem.RayData` and `rayData` were unfolded: they are the quotient of the nonzero integral ideals coprime to M by "(a)I = (b)J with a, b ≡ 1 mod M", with fields `cls_mul`, `cls_surj` and `cls_eq`. These are exactly the properties of the standard ray class group modulo M that the text uses. `GlobalTheory.Hk.rayCountTheta` was read. The F4 constant $(3\pi/16)d^2M^8t\le B^{10}t$ is the same as in Lean (`key`, `hpoly`).
  - L1: statements `GlobalTheory.T.abs_ncard_qForm_le_sub_pi_div_sqrt_mul_le_ten_sqrt` (with 1 ≤ α, γ and x ≥ 1) and `summable_and_abs_tsum_exp_neg_qForm_sub_le` (with 0 < α, γ, t) agree. I re-derived the error bound in (i): it is $<2R+3+2g(0)\le9\sqrt y$; the integral is $\pi y/\sqrt{\varrho_1\varrho_2}$. I also re-derived (ii): Poisson summation, $|\epsilon|\le s^2$, and the final combination. Both are correct.
  - L2: statement `GlobalTheory.Hk.RayForm.aRay_eq_ncard_qForm` agrees. I skimmed the Lean proof: `gen_bij`, `unit_eq_one`, `lattice_bij` and `plane_lattice_short_basis` follow the route of the text. I checked: the bijection $x\mapsto x\mathfrak b^{-1}$; $X_{\mathfrak b}=x_0+M\mathfrak b$; $\varrho_1\varrho_2=V^2/N(\mathfrak b)^2=dM^4/4$; $\varrho_1\ge M^2$, $\varrho_2\ge M^2\sqrt d/4$. All correct.
  - L3: compared with `card_ray_le` (≤ 4|D|M²), `lamRay_props`, `aRay_mul_log` and `RaySq.conv_real_char`. In (i) the text takes a different route (exact sequence, Minkowski, divisor sum), but it is valid and gives dM². In (ii) the text's version over all ideals is stronger than (F5). (iii) and (iv) are correct; I checked $r(C)\ge0$, $r(D^2)\ge1$ and the injection $D\mapsto D^2$. In (v), with s₁ = 2+2Mz₁+Mz₂ and s₂ = Mz₂, I checked $s_1^2+ds_2^2=4p$, $M\mid s_2$ and $2M\mid s_1-2-s_2$.
  - R22 (F1) to (F7): all checked, including κ ≥ 1/B and κ ≤ 4.
- Finding (minor, W9 process): the unit is "Split REQUIRED". The writer self-assigned the ids R22.L1 to R22.L3 and wrote the text in the same pass. W9 requires the editors to number the lemmas and re-run the order check first. In addition, the `deps` of R22 omit P2.S2.R17a. The writer reported this, and R17a precedes R22, so the order is valid.
  Fix: the editors assign blueprint ids (for example P2.S2.R21a to R21c, placed before R22), add R17a and the three lemmas to the deps of R22, and re-run the order check. The lemmas depend on nothing in the paper.
- Finding (minor, notation and citation):
  1. The notation paragraph and L3 use multiplicative notation, so (v) is stated for $\mathcal I(1,p)$. The proof of R22 then writes "$\mathcal I(0,p)\ne\emptyset$ … by L3(v)". Fix: say once in R22 that the class $1=[\cO_K]$ is written $0$ additively, or state L3(v) for the neutral class $[\cO_K]$.
  2. In L3(i), $\chi_{-d}$ is undefined. Fix: say "the Kronecker symbol $(\frac{-d}{\cdot})$".
  3. "Minkowski's bound" should cite its Appendix A entry (A.3.1 lists "Minkowski's discriminant bound"; the editors should confirm that it covers the ideal-norm bound $\frac2\pi\sqrt d$).
  4. In L1(ii) the step $\sum_{n\ne0}n^{-4}\le\sum_{n\ne0}n^{-2}$ is left implicit. Fix: write it.

### P2.S2.R23: norm primes in short intervals. Verdict: minor

- Evidence: `GlobalTheory.Hk.normPrimes_short_interval_lower` (lines 98-148), `sum_lam_zero_le_card_normPrimes` and `sqrt_le_short_main` were read. `UpperTheory.T3.ShortNorm` was unfolded: its count is `normPrimes d M X (X(1+h))`, defined as the primes in `Ioc ⌊X⌋₊ ⌊Y⌋₊` with NormOne, which is the printed set. The constants agree with Lean: K₁ = 8(C₁+1)/e_R, c = min(c_R, 1/(2(1+A)+2+K₁)), c' = e_R/8. I re-derived $K_1\sqrt XB^A\le Xe^{-s}\le hX$ and the final inequality. The value C₁ = 20 is correct: $2+12/\log2\approx19.3$. The statement is correct and the proof is correct. On totality: the hypotheses force log X ≥ 1, so the division by log X is legitimate. It would help to say this in the statement.
- Finding (minor, W3): "Chebyshev's bound $\sum_{p\le w}\log p\le2w$" has no reference. It is the same unresolved bound as in R17p.
  Fix: cite P1.S4.R08(i) ($\theta\le\psi\le3w$). Then $3\sqrt Y+3Y^{1/3}\cdot6Y^{1/6}/\log2\le29\sqrt Y$, so take $C_1=30$; nothing else changes, since c and c' are not given numerically. Alternatively, cite the bound adopted after the R17p fix. Also put `UpperTheory.T3.shortNorm`, the first lean_root, first in the `\Lean` line, and `ShortNorm` second.
- Finding (minor, coverage of lean_roots, editors): the unit merges census C3-R37 and C18-R21. The roots of C18-R21 are `GlobalTheory.EX.NormPrimes`, `LevelPrime`, `normPrimes_and_levelPrime_unconditional`, `levelPrime_unconditional` and `ModRow`. They are statements at a point of scale x: they quantify over `Scale`, `Ranks`, `RankVal` and `ModRow`, as I verified from their definitions. Printing them here would be a forward reference, so the writer was right to leave them out. A grep of all the results files confirms that `GlobalTheory.EX.NormPrimes` and `normPrimes_unconditional` appear in no other unit; `LevelPrime` and `levelPrime_unconditional` are roots of P6.S10.R07.
  Fix: the editors re-home `GlobalTheory.EX.NormPrimes` and `normPrimes_unconditional` to P2.S4.R02 (which carries `UpperTheory.T3.normPrimesN`), or to a corollary placed after ranks are defined, and remove the C18-R21 roots from R23's lean_roots.

## Findings that cut across units

- (minor, W6 and C.1) Reserved letters are reused locally:
  - $x$, $x_0$ (an element of $\mathfrak b$) and $\varepsilon_0$ in L2;
  - $\epsilon(s,\theta)$, $\epsilon_k$, $\epsilon'$ and $m$ in L1(ii);
  - $k$ in R17n (the near-range index), in L1 (the row index) and in the definition of $\Lambda_K$;
  - $f_1,f_2$ in L2;
  - $r(C)$ in L3(iv).
  Global symbols of C.2 are also reused as local constants: $E=e^{-c_7W}$ in R20 (C.2: host field), $W$ in R17p and R20 (C.2: window set), $K$, $K_0$, $K_1$ as constants in R17m, R17p and R23 (C.2 and this very section: $K=\Q(\sqrt{-d})$), and $R$ in R17o, R17p and L1 (C.2: row lattice). The letters $n,t,u$ come from the blueprint sketches themselves and may need an editors' dispensation for the analytic sections.
  Fix: rename the local objects to unreserved letters, for example $y,y_0$ for $x,x_0$ in L2 (with $\pm1$ written out instead of $\varepsilon_0$); $\varpi$ for $\epsilon$; $C_K$, $C_K'$ for the constants $K$, $K_1$; $\mathcal E$ for $E$; $V_u$ or $\varsigma$-free names for $W$; and $\mathcal R$ for the rectangle.
- (minor, build) Two overfull boxes above 10pt: R22.L1(ii) (the sentence "both series converging absolutely. Since $e^{-w}\le2/w^2$ …", near line 236) and the last paragraph of R23 (near line 380). Fix: display the inequality, or break the line.
