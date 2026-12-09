# Audit N4Q_a (9 Dec 2026): proof-level check, P2_S1_a to P2_S3_a

Scope: no statement was in scope for this batch (results audited: 0). This batch is the proof-level check only. Each proof below was diffed against `build/before_stageB/<key>.tex` (2 Dec). Each changed passage was read in context and checked: is the step correct, does the proof still prove the printed statement, does each new citation point to the right entry. Where a passage carries mathematics, it was also compared with the Lean proof body. No `\LeanRef` was added or changed in any of these passages.

Result: 25 proofs checked. All 5 to 7 Dec repairs are correct as written. No Ledger was needed. One edit was made, in P2.S2.R22.L1: a pointer to the exactly matching Appendix A entry was added next to the corrected literature citation. P2_S2_c was recompiled (`P2_S2_c_audit4`): 0 undefined control sequences, 0 multiply defined labels, 28 undefined references to other files (expected).

## Table

| id | first Lean root | verdict on the 5-7 Dec proof change | what changed (5-7 Dec) | what I changed |
|---|---|---|---|---|
| res:P2.S1.R02 | Formalism.HC.ModData.exists_gen | correct | (iii): $\eta$ given its index, $\eta_\pg$ (notation) | nothing |
| res:P2.S1.R03 | Formalism.HC.ModData.art_surj | correct | Preliminaries: the identity of $A$ is written $0$ in $A$ and $1$ in $H_\pg\times B$. This matches the uses in (a5) and (a6) and in \cref{res:P2.S1.R02}(v). (The Lean writes $A$ multiplicatively.) | nothing |
| res:P2.S1.R06 | Formalism.HC.Der.frob_any | correct | (viii): new sentence deriving "E/E^+ unramified at all finite primes" from $c_E\notin I(\mathfrak P)$, using Gal(E/E^+)={1,c_E} (R05(d)) and ANT7 | nothing |
| res:P2.S1.R08 | Formalism.HC.Der.diffSupport | correct | (iii): $\mathfrak b\ne0$ because $\mathfrak D\ne0$, and the description of $\bar{\mathfrak b}^{-1}$ is justified; this follows the Lean proof of `unimodular` step by step. (iv): the sign of disc E is now argued as "det real, so disc E $\ge0$" instead of claiming "$>0$" | nothing |
| res:P2.S1.R09 | Formalism.HC.Der.Rd.log_rd | correct | (c1), (c2): the undefined letter $t$ is replaced by $g_A$ (the $A$-coordinate) | nothing |
| res:P2.S1.R11 | Formalism.HC.AnyGrp.theta_mem | correct | (P1) now says $\xi=\mathrm{pr}_B\circ\eta$, as in the statement (formerly "the definition of $\xi$ in R02", where no $\xi$ is defined) | nothing |
| res:P2.S1.R12a | UpperTheory.V.isCMField_of_isChiField | correct | Step 3: added $\operatorname{lcm}(\cond,N_E/p)=N_E$. Checked by $v_p$: $\gcd=\cond/p$ and $\operatorname{lcm}=N_E$ when $v_p(N_E)=v_p(\cond)\ge1$ | nothing |
| res:P2.S2.R05 | Formalism.HermitianLattices.Ext.PrimesInProgressions.turan_power_sum_bound | correct (citation only) | Montgomery, Ten Lectures, Ch. 5: Theorem 2 changed to Theorem 4. This now agrees with \cref{res:A.2.3} ("Chapter 5, Theorem 4 (p. 94)"). The book was not consulted (no network) | nothing |
| res:P2.S2.R07 | Formalism.HermitianLattices.Ext.PrimesInProgressions.deuring_heilbronn_lossy | correct | auxiliary letter $a$ renamed $\alpha$; the monotonicity argument ($v\log(v/\alpha)$ increasing for $v\ge\alpha/e$) was re-checked | nothing |
| res:P2.S2.R12 | Formalism.HermitianLattices.Ext.PrimesInProgressions.smoothed_explicit_formula | correct (a genuine repair) | (a): $C_\zeta\ge0$, which is needed for $\log y+C_\zeta\le(1+C_\zeta/\log2)\log y$ in the final constant. Signs of $I_2$, $I_3$ fixed. Re-derived: the line integral equals the tails, plus the sum of the residues, minus $\frac1{2\pi i}$ times the other three sides taken with positive orientation. So $\Sramp{\chi}=I_1+\sum\mathrm{res}+I_2+I_3$ with $-I_2$, $-I_3$ as now printed. The old text had the opposite sign. The bounds on $\abs{I_j}$ are unaffected | nothing |
| res:P2.S2.R16 | Formalism.HermitianLattices.Ext.LogarithmicIntegralBounds.count_a | correct | $b=a_0$ changed to $l_0=a_0$ (the letter used in R15); "with $\varepsilon=1$" changed to "with $\delta=1$" (the letter used in R02) | nothing |
| res:P2.S2.R17b | GlobalTheory.Hk.RayCont.continuation_growth | correct | the partial sums now run over $1\le n\le Y$, which excludes $n=0$ | nothing |
| res:P2.S2.R17c | GlobalTheory.Hk.LogDeriv.logDeriv_F | correct | Holomorphy and termwise differentiation now via uniform convergence and Weierstrass (\cref{res:A.1.6}(j)), the right entry. The Euler product for real $\sigma>1$ is derived by expanding finite products ("cf." \cref{res:A.1.2}) | nothing |
| res:P2.S2.R17e | GlobalTheory.LogDerivZeros.main | correct | Step 1: the Borel–Carathéodory bound is now proved: $g=h/(2H-h)$, $\abs g\le1$, Schwarz-type bound via \cref{res:A.1.6}(i) and the maximum principle, then $h=2Hg/(1+g)$. Cauchy's estimate is applied on a disc where $h$ is holomorphic (\cref{res:A.1.6}(k)). Step 2 cites (h). All re-checked | nothing |
| res:P2.S2.R17f | GlobalTheory.HkLocal.logDeriv_local | correct | the case $\chi\ne1$ of $\abs{s_t-1}^{\delta_\chi}\ge\frac14$ is now stated | nothing |
| res:P2.S2.R17h | GlobalTheory.Hk.RealZero.main | correct | "order $\ge2$" when $F_\chi'(\beta)=0$ is now justified ($F_\chi$ holomorphic, not identically $0$) | nothing |
| res:P2.S2.R17i | GlobalTheory.Hk.LFam.exp_sum_bounds | correct | (F2) is cited for $n=0$. Termwise integration now cites \cref{res:A.1.6}(c); its hypothesis $\sum_n\abs{\alpha_\chi(n)}e^{-tn}<\infty$ is checked | nothing |
| res:P2.S2.R17k | GlobalTheory.Hk.LFam.real_zero_far_from_one | correct (citation only) | Cauchy's estimate now cites \cref{res:A.1.6}(k) | nothing |
| res:P2.S2.R17n | GlobalTheory.PerronCoeff.truncated_perron_of_le_two_vonMangoldt | correct | (d) now cites "(a) and (b)", since (b) closes with "With (a): ..."; wording of $\Delta$ changed | nothing |
| res:P2.S2.R22.L1 | GlobalTheory.Hk.qForm_count | correct (citation only) | Stein–Shakarchi, Fourier Analysis, Ch. 5: §§3–4 changed to §3, which is the Poisson summation section (§4 is the uncertainty principle) | **added** the pointer \cref{res:A.1.10} for $\mathsf g=1$ (matrix $\sqrt{s/\pi}$, shift $\theta$). This entry gives exactly the printed identity, $\sum_l e^{-s(l+\theta)^2}=\sqrt{\pi/s}\sum_z e^{-\pi^2z^2/s}e^{2\pi iz\theta}$ |
| res:P2.S2.R22.L3 | GlobalTheory.Hk.card_ray_le | correct | Minkowski is now cited as \cref{res:A.3.1}(c), the class-group bound (its Lean line lists `GlobalTheory.exists_ideal_in_class_of_norm_le_sqrt_discr`, as R22.L3 does); "$0^0=1$" made explicit | nothing |
| res:P2.S3.R02 | UpperTheory.Top.pairHyp | correct | (b): $a_0$ is the unique residue in $\{0,\dots,16M-1\}$, which proves "depends only on $m_0(y,q)$" via $M=m_0/16$. Lean (b) is the existential `QH.exists_coprime_primePairSetSecond_eq_PPset` (below). The printed dependence clause is the stronger form, and this proof supplies it | nothing |
| res:P2.S3.R04 | QH.meanSqK | correct | (5.3): even exponents are the squares of prime powers $l\le\sqrt N$; the summation-by-parts bound is applied with $M'=\floor{\sqrt N}\ge1$ (the old text left $M'$ implicit) | nothing |
| res:P2.S3.R05 | QH.bad_share | correct | "decreases" changed to "non-increasing" in $Y$, which also covers $C=0$ | nothing |
| res:P2.S3.R06 | Formalism.HermitianLattices.Ext.BoxTail.tail_contour | correct | (L2): $C_W$ is the larger of $C_W$ and $C_W'$ of \cref{res:A.2.6}, which has exactly these two constants. Perron: $\abs{w(w-1)}\ge\max(c(c-1),(\im w)^2)$ gives integrability near $\im w=0$ (the old bound $(\im w)^2$ alone did not). The side contributions are now stated per side; re-checked | nothing |

Changes outside the list (seen in the diffs, not counted): the accent in the remark after P2.S2.R11 (P2_S2_a, line 102), and "$w\in\cO_K\setminus\{0\}$" in the notation block before P2.S2.R22.L2 (P2_S2_c). Both are correct.

## Details

There is no DEVIATION or WRONG result (no statement was in scope, and no proof change was found faulty). Lean consulted for the passages with mathematical content (pasted from `rhq.py`):

P2.S1.R06 (viii):
```
[theorem] Formalism.HC.Der.unramEF  (Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/InertiaGaloisSymmetry/CycGrp.lean:604-623, outside-cone)
   604| theorem unramEF : ∀ (P : Ideal (𝓞 H.E)), P.IsPrime → P ≠ ⊥ → ¬ ∀ x : 𝓞 H.E, H.conj • x - x ∈ P
```
The Lean statement is $c_E\notin I(\mathfrak P)$. The new sentence derives the "that is" clause of the printed (viii) from it with ANT7.

P2.S1.R08 (iii):
```
[theorem] Formalism.HC.Der.unimodular  (Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/InertiaGaloisSymmetry/KcDiffSmulMem.lean:188-225, outside-cone)
   188| theorem unimodular : ∀ 𝔟 : Ideal (𝓞 H.E), differentIdeal (𝓞 H.K) (𝓞 H.E) = 𝔟 * (H.conj • 𝔟) → ∀ x : H.E,
   189|     x ∈ ((𝔟 : FractionalIdeal (nonZeroDivisors (𝓞 H.E)) H.E)⁻¹) ↔
   190|       ∀ y ∈ ((𝔟 : FractionalIdeal (nonZeroDivisors (𝓞 H.E)) H.E)⁻¹),
   191|         Algebra.trace H.K H.E (x * H.conj y) ∈ (algebraMap (𝓞 H.K) H.K).range
```
```
[theorem] Formalism.HC.Der.kc_mem_inv_smul  (Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/InertiaGaloisSymmetry/KcDiffSmulMem.lean:155-187, outside-cone)
   155| theorem kc_mem_inv_smul (σ : H.E ≃ₐ[ℚ] H.E) (B : Ideal (𝓞 H.E))
   156|     (hB : B ≠ ⊥) (y : H.E) :
   157|     σ y ∈ ((σ • B : Ideal (𝓞 H.E)) :
   158|         FractionalIdeal (𝓞 H.E)⁰ H.E)⁻¹ ↔
   159|       y ∈ ((B : FractionalIdeal (𝓞 H.E)⁰ H.E))⁻¹
```
The Lean proof first gets $\mathfrak b\ne\bot$ from `differentIdeal_ne_bot`. It then computes the dual of $(\bar{\mathfrak b})^{-1}$ as $\mathfrak b^{-1}$ and uses the lemma above. The repaired paper text follows the same steps.

P2.S1.R08 (iv): the Lean proof of `Formalism.HC.Der.discr_sq` takes the sign from `sign_discr`, with an even number of complex places. The paper's argument (the determinant is real, so disc E $\ge0$) is a valid alternative route.

P2.S3.R02 (b):
```
[theorem] QH.exists_coprime_primePairSetSecond_eq_PPset  (Development/AutomorphicArithmetic/MeanSquareBounds/ExistsCoprimePrimePairSetSecondEqPPset.lean:56-67, dom=3)
    56| theorem exists_coprime_primePairSetSecond_eq_PPset :
    57|     ∀ (z z' : ℝ) (q : ℕ), q.Prime → q ≠ 2 → ∃ a₀ : ℕ, a₀.Coprime (16 * oddM z q) ∧
    58|       primeSetTwoBounds z z' q = PPset (16 * oddM z q) a₀ (Real.exp z')
```
The Lean proof obtains $a_0$ from `chineseRemainder_finiteCover` applied to `oddM z q`. The paper's choice (the unique residue in $\{0,\dots,16M-1\}$) gives the printed "depending only on $m_0(y,q)$".

## Edit made

P2_S2_c.tex, proof of res:P2.S2.R22.L1 (ii): "(Stein and Shakarchi, ... Chapter 5, \S3)" became "(\cref{res:A.1.10} for $\mathsf g=1$, applied to the $1\times1$ matrix $\sqrt{s/\pi}$ and the shift $\theta$; Stein and Shakarchi, ... Chapter 5, \S3)". Rebuilt as `P2_S2_c_audit4`: OK, 0 undefined control sequences, 0 multiply defined labels.

Scratch notes: `E:/Riemann Hypothesis/paper/tex/build/scratch_audit_N4Q_a/notes.md`.
