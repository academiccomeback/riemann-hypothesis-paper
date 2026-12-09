# Evidence for P2_S2_a (Part II, Section 2, chunk 1 of 3): units P2.S2.R01 to P2.S2.R16

Output: `E:/Riemann Hypothesis/paper/tex/sections/P2_S2_a.tex`. Units in file order: R01, R02, R03, R11, R08, R05, R07, R12, R13, R14, R15, R16 (12 units). No unit was Ready C or D, so no statement pass was required. Statements were nevertheless written from the Lean statements, unfolded to standard notions.

Revision 2 (repair after the referee report `tex/reviews/P2_S2_a.review.md`). The main change: R15 no longer rests on Gallagher's Theorem 7. It now follows the formal route: the far range from R12 (a), (b), (c), the near range from R13 (c), (b) and R01 (a), then gluing, then the passage from psi to pi. All units, labels, origin marks and Lean lines are kept. The answer to each finding is under REVIEW RESPONSES at the end.

General notes.
- Origin C/R units: the archive's own proofs of classical theorems are not reproduced (W4). For each, the printed proof is a reduction from a published statement, which is quoted in the proof in the form used. **All published forms are quoted from memory (no library or network access); RefCheck is pending for every one of them** (list at the end).
- Results used that are not in a unit's `deps` are listed per unit. All of them are earlier in file order or are Appendix A entries.
- The Lean lines list every `lean_roots` entry plus the Lean definitions unfolded in the statement. In the build, the only overfull boxes left come from long Lean names set in typewriter type inside `\Lean{...}`, which cannot be broken.
- Notation (W6, C.1): the fixed letters q, b, f, u, t, k, x, j, a (in p^a), r, n and epsilon (R02) are no longer reused. Renamings: moduli q -> N (N', N*); residue class b -> l_0 (also in the convention pi(X;N,l_0)); f -> h (R11 (b), R07, R15 Step 2); u -> y (R13, R14) and y' (R12 (b)); x -> y (R13); t -> v (R15 Step 2); k -> l (R13 (c), R14, R15); j -> h (R03, R05); r_chi -> E_chi (calligraphic), b(chi) -> B(chi) (R13); a_chi -> alpha_chi, n_1, n_2 -> N_1, N_2 (R12 (a)); b_0 -> omega_0 (R12 (c)); b_i -> w_i (R05); epsilon -> delta (R02, and "c(1) with delta = 1" in R15, R16); the indicator epsilon_chi of R15 -> iota_chi. To avoid a clash with moduli N, the zero count N(sigma,T,chi) is now written with a calligraphic N, and so is the weighted count of R12 (c). Kept: m_0 and a_0 in R16 (C.1 fixes m and a), because the consumers in P2_S3 use the triple (U, m_0, a_0) throughout; editors' decision. Also kept: K (a constant in R12 (a), and log(4(|A_0|+1)) in R16) and E (main term) although C.2 uses K, E for fields; they are not C.1 letters.
- W2: the section introduction now says that every constant called absolute is of level 0 (C.4).

## P2.S2.R01 Zero-free region; Landau-Page across moduli [Origin C]
Lean read:
- `Formalism.ZeroFreeDirichlet.ZFRDirichlet`, `InRegion`, `IsLZero`: STATEMENT-READ (definitions unfolded: closed region `1 - c/log(q(|t|+2)) <= Re s`; all characters mod q, imprimitive ones included; zero means `(chi != 1 or s != 1) and L = 0`; conclusion: real, non-principal, s real, `L' != 0`, unique pair).
- `Formalism.ZeroFreeDirichlet.zFRDirichlet`: STATEMENT-READ (proof term only lists the archive's lemmas).
- `Formalism.HermitianLattices.Ext.LogarithmicIntegralBounds.page_across`: PROOF-READ (re-read in revision 2), with its helpers `inRegion_of_lt` and `isLZero_changeLevel` (PROOF-READ). Part (b) follows this proof (c0 = c/3, lift to modulus M1*M2 <= Z^2 by change of level, uniqueness of (a)). The printed lift now uses (F0) twice instead of a factorisation through the imprimitive chi_i.
- `GlobalTheory.ExceptionalPair.main` and `GlobalTheory.Lin.IsExc`: STATEMENT-READ (part (d)).
- `GlobalTheory.ZeroFreePrincipal.zero_free`, `GlobalTheory.ZeroFreeComplex.zero_free_region`, `GlobalTheory.RealZeroNearOne.main`: STATEMENT-READ. Each is a special case of (a) with the same constant (the "In particular" sentence of (a)).
- `GlobalTheory.T.exists_dirichletLFunction_zero_gap_near_one`: STATEMENT-READ (part (c)).

Disagreements and remarks:
- The sketch is truncated ("in the region sigma > 1 - c/log(q(|t|+2)) ("). The statement printed here is the conjunction of the Lean roots.
- The Lean (d)(ii) bound is `c/(M^2 log M)`, which is weaker than the classical `q^{-1/2} log^{-2} q`. The proof derives (c) and (d) from the classical bound (EZ).
- W4: the Lean forms are not literally the published ones (imprimitive characters, closed region, extra packaging), and the printed proof is a short reduction. The tag Origin C is kept because the assignment requires the blueprint's origin marks to be kept. **Editors: relabel the unit R in results_part2.jsonl and list it in Appendix B.2.**
- Results used that are not in deps: P1.S1.R03 and P1.S1.R04 (through (F0) in the conventions paragraph), A.1.2 (L != 0 on Re s >= 1).
- Cited: (LP) Davenport ch. 14 / Montgomery-Vaughan §11.2; (EZ) Davenport ch. 14 (the bound from the class number formula). RefCheck pending.

## P2.S2.R02 Siegel's theorem [Origin C]
Lean read: `Formalism.ZeroFreeDirichlet.SiegelLower` and `ExcBound` (STATEMENT-READ, both for all real non-principal characters mod q, imprimitive ones included); `siegelLower`, `excBound`, `excBound_of_siegelLower` (STATEMENT-READ, proof terms only).
- The reduction from primitive to imprimitive characters is written out: Euler factors, and phi(N) >= 2^{-2^{1/delta}} N^{1-delta}, which is now proved in two lines in the text (no Hardy-Wright citation).
- The parameter is now called delta (epsilon is a fixed letter).
- Results used that are not in deps: P1.S1.R04, A.1.2.
- Users of `excBound`: `QH.stage`, `deuring_heilbronn_finish_turan`, `QH.twistK`, `etaOf_lower`. Only the uses in this chunk (P2.S2.R15, R16, both with delta = 1) were checked. The text says only "In this section (b) is used with delta = 1 only".
- W4: same remark as R01. Origin C is kept (assignment). **Editors: relabel R.**

## P2.S2.R03 A point of a segment far from N given points [Origin F]
Lean: `GlobalTheory.exists_prod_abs_sub_ge_on_segment`, PROOF-READ (42 lines). The written proof follows it: contradiction, the polynomial `P(t) = prod(e t + (a + delta/2 - x_i)/m)` with m = delta/(2e), Chebyshev's bound on the leading coefficient (Mathlib `Polynomial.Chebyshev.leadingCoeff_le_of_forall_abs_le_one`), then `e^N <= 2^(N-1) < e^N`. Letters renamed to respect C.1 (points y_i, left end alpha_0, point v).
- Revision 2: Chebyshev's bound is now proved in the text (Lagrange interpolation at the points cos(h pi/N), with T_N(cos h pi/N) = (-1)^h and the sign of w_h = prod_{i != h}(tau_h - tau_i) equal to (-1)^h). No Appendix A entry is needed any more. The Mathlib proof was not read; the printed proof is the standard one, checked here line by line.
- Density: the only Lean user is `GlobalTheory.PowerSumSecond.core` (inside the archive's proof of Turan's theorem, not reproduced). A one-line note after the proof says that the lemma is printed for completeness. Keeping or demoting it is the editors' decision.

## P2.S2.R11 Zero-density box [Origin R]
Lean read: `QH.count_bad` (PROOF-READ), `QH.count_bad_core` (PROOF-READ), `ZeroDensityBox` and `ZeroFreeBox` (STATEMENT-READ), `ZD.zero_density_box` (assembly line read; components not read), `Formalism.FX.divisor_weight_bound` (signature only; its only user is `zero_density_box`, so it is an internal step of the archive's proof).
- (b) follows the Lean proof (injectivity of q -> (hq, psi)); the cofactor is now called h.
- (a) is a reduction from Montgomery, Topics, Thm 12.2. The text now quotes one form, with exponent 3(1-sigma)/(2-sigma) <= 3(1-sigma), and no longer hedges between versions; the sentence that any exponent A'(1-sigma) with A' < 100/3 suffices is kept. The quoted form (exponent, power of log, theorem number) is from memory: RefCheck pending.
- The remark on the formal route (mollifier of length ceil(Q)^4, dyadic blocks, duality) is STATEMENT-READ from `CountZDefs.lean` (referee) and from the census (audit_C3#C3-R26).

## P2.S2.R08 Zero-density estimate for a single modulus (log-free) [Origin R]
Lean read: `Formalism...PrimesInProgressions.LogDensityM` (STATEMENT-READ, part (a)); `Dens.log_density_bound` (signature only); `GlobalTheory.Lin.LogFree.zero_density` (STATEMENT-READ, re-read in revision 2: `exists A C eta > 0`, the eta of the proof is `min eta (r0/2)`, no bound eta <= 1/2; Lean is unaffected for sigma <= 0 because its finsum is 0 there); `count_param` (STATEMENT-READ); `GlobalTheory.Lin.LogFree.count_le` (PROOF-READ, a measure-theoretic counting lemma); `principal_height` (STATEMENT-READ); `GlobalTheory.mertens_first_vonMangoldt` (STATEMENT-READ); `GlobalTheory.Lin.zerosBox` and `GlobalTheory.Lin.ord` (definitions read).
- Revision 2: (b) now takes eta = min(eta_G, 1/2), so sigma >= 1/2 > 0 on the range and (sum) applies; the statement says eta in (0, 1/2].
- **Root disagreement (editors):** the blueprint root `count_le` resolves in the index to an unrelated private theorem in `Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/RegularSemisimpleFibres/PCuspFrob.lean`. The intended declaration is `GlobalTheory.Lin.LogFree.count_le`, which is the name printed. The root in results_part2.jsonl should be corrected.
- The sketch states only (a). Part (b), the log-free statement of the second root, was added.
- `count_param`, `count_le`, `principal_height` and `mertens_first_vonMangoldt` each have a single user inside the archive's proof of `zero_density`, so they are internal steps and are not stated.
- (a) is reduced from (Mont) for sigma >= 4/5, and for 1/2 <= sigma < 4/5 from the unit-window zero count (W). (b) is reduced from Gallagher's log-free estimate (G6). The 1-separation hypothesis of (a) is not needed.
- **Deps (editors):** deps R01 and R11 are not used by this reduction. Used but not in deps: A.2.6 (W, the zero count in unit windows).

## P2.S2.R05 Turán's power-sum inequality [Origin R]
Lean read: `DHTuran2` and `turan_power_sum_bound` (STATEMENT-READ and PROOF-READ: C = 1600, A = 1, from `T2.turan2Main`); `T2.turan2Main` (statement and opening read); `GlobalTheory.T.turan_second_main_theorem_power_sums_unit_coefficients` and `GlobalTheory.powerSum_second_main` (PROOF-READ, C = 16e^2, normalisation by an element of largest modulus); `GlobalTheory.PowerSumSecond.core` (statement and opening read).
- Reduction from Montgomery, Ten Lectures, ch. 5, Thm 2 (Sós-Turán form with 8e and the factor 2), applied with w_i = 1 (coefficients renamed from b_i; the index j of the partial sums renamed h; the normalised points renamed tilde z_i). Part (b) follows the normalisation step of `powerSum_second_main`. RefCheck pending.
- Density: both forms are used by no printed proof; the closing note says so. Keeping the unit is the blueprint's decision (editors).

## P2.S2.R07 Deuring-Heilbronn repulsion (lossy form) [Origin R]
Lean read: `DeuringHeilbronnMB` (STATEMENT-READ, part (a)); `deuring_heilbronn_lossy` (assembly line read); `GlobalTheory.Lin.Repulsion.repulsion` (STATEMENT-READ plus the opening of the proof, part (b)); `power_step` and `der_pos` (STATEMENT-READ, internal steps); `deuring_heilbronn_finish_turan`, `_local`, `_hypergeometric`, `_prime_sum`, `_inequality` (names only, internal steps).
- The sketch gives only (a). Part (b), the second Lean statement, was added.
- Revision 2: the published form (DH) is now quoted in the weaker form usually printed: beta_1 exceptional (1 - beta_1 < c'/log(NT)) and L = log(NT) for zeros with |gamma| <= T. The text then derives the local form for every real zero beta_1 in [1/2,1) with L_0 = log(N(|gamma|+2)): shrink c_DH <= c' (shown to keep (DH) true), the case (1-beta_1) L_0 >= c_DH is trivial, otherwise apply (DH) with T = |gamma| + 2. The zero is written rho = beta' + i gamma, so beta no longer clashes with the exceptional zero of (b). The function f(L) is now h(L).
- Constants: c0 = 1/2, c1 = c2 = c_DH/2, B = 1 (unchanged). RefCheck pending (form and theorem numbers: Bombieri, Le grand crible; Iwaniec-Kowalski ch. 18).
- deps R01, R02, R08 and R05 belong to the archive's proof and are not used by the reduction.

## P2.S2.R12 Smoothed explicit formula, differencing, zero sum [Origin R]
Lean read: `ExplicitS` (STATEMENT-READ, (a)); `smoothed_explicit_formula` (first 54 lines of the proof read; re-read in revision 2: `C = max (max 4 C4) (max AL AW)` with C4 the window constant of `ex_box`); `SharpenS` (STATEMENT-READ, (b)); `differenced_explicit_formula` (first 40 lines read: same structure as the written proof, constant c = y(1+delta)/delta, zero term bound `2 delta y y^{Re rho - 1}`); `ZeroSumOfB` and `ZeroSum` (STATEMENT-READ, (c)); `zero_sum_bound_lossy` (first 40 lines read: kappa = min(c0, 1/20), the choices of eta0 and of the constants); `eOf`, `etaOf`, `excW`, `mainPsi`, `cZ` and `IsExcPair` (definitions read; they give e(M), eta(M) and the indicator 1_M of the text).
- Revision 2: in (a) the final constant is now C = max(3, C_W, ...), so that the window bound (W) is covered (as in Lean). The remark is corrected: only (c) is an implication in Lean (`ZeroSumOfB`); `SharpenS` is self-contained. The remark now says that the three parts are used in the printed proof of R15 (Step 1b). One display in (c) was split to remove an overfull box.
- (a) is proved by the classical contour argument with the kernel 1/(s(s-1)), from the local formula for L'/L and the unit-window count (A.2.6, Davenport ch. 15-16). This is a route written for this exposition. The formal proof's internal lemmas (`ex_choose`, `ex_box`, `exm_core`) were not read; "similar gap conditions" in the remark is INFERRED from the visible part of the proof.
- (b) is elementary. The written proof is complete and has the same structure as the Lean proof, with constants 3yE/delta, 3 delta y and 2(delta y + 1) log 2y, all below the Lean constants.
- (c) is proved by Gallagher's argument from R07(a) and R08(a), with R01(a) for the zero-free region, a maximal 1-separated subset to pass from the weighted count to the separated count, and a Stieltjes integral. This is a route written for this exposition; the Lean proof of (c) was read only partially (STATEMENT-READ).
- Sketch vs Lean: in (a) Lean asks only for a weight m >= 1 that equals 1 at simple zeros, while the sketch says "multiplicities". The order of vanishing is such a weight (remark in the text). The sketch's "(c) The zero sum is bounded using R07 and R08" is made precise with Lean's eOf, etaOf and excW. Lean's ZeroSum has kappa existential; the paper fixes kappa = min(c0, 1/20), which is the kappa of `zero_sum_bound_lossy`.
- Used but not in deps: P2.S2.R01 ((a) in step 3 of (c); c_star in the definition of the strong pair), P1.S1.R04, P1.S2.R01 (ramp sum).

## P2.S2.R13 Truncated explicit formula; zeros in unit windows [Origin R]
Lean read: `PI.ExplicitFormula`, `PI.ExplicitFormulaWith` and `PI.psi0` (STATEMENT-READ; `psi0` re-read in revision 2: the plain sum over n <= floor(u), not the normalised one; primitive chi, 2 <= T <= u, zeros with 0 < Re < 1, |Im| < T, error `C(u log^2(NuT)/T + log(Nu) + sum_{|gamma|<1} ord/|rho|)`); `PI.ZerosWindow`, `ZerosWindowWith` and `ZerosNear` (STATEMENT-READ); `explicitFormula_closed`, `zerosWindow_closed`, `explicitFormula_of` and `PI.EF.explicitFormula_main` (proof terms only); `GlobalTheory.ExplicitFormulaRight.explicit_formula_right` (STATEMENT-READ, re-read in revision 2; first 25 lines of proof read: reduction to the primitive character and `recip_bound`); `GlobalTheory.T.norm_psi0_add_zsum_le` with `Mem.An.zsum`, `zsumR` and `zerosIn` (STATEMENT-READ: the closed-|Im| <= T variant).
- Revision 2: the proof now says that Davenport's formula is for the normalised function psi^natural (weight 1/2 at a prime power), that |psi - psi^natural| <= (1/2) log y, and that this is absorbed by the term log y of the error (the constant C >= C_D + 2 + 3/log 2 still suffices). Davenport's constant is now C_D, so C_E (used in R14 and R15 for the constant of R13) no longer clashes. Variables renamed u, x -> y, k -> l, q -> N, r_chi -> calligraphic E_chi, b(chi) -> B(chi).
- The sketch gives (a) and (b). Part (c), from the root `explicit_formula_right` (all characters, zeros with Re >= 1/2, the term sqrt(y) N^3), and the closed variant of (a) were added.
- (a) and (b) are reductions from Davenport ch. 16, 17 and 19. (c) is derived from (a), (b), R01(c) and the functional equation. This follows the Lean route: `recip_bound` uses `exists_dirichletLFunction_zero_gap_near_one` = R01(c).
- Used but not in deps: P2.S2.R01(c), A.1.1 (functional equation). deps R08 is used only through (W), stated in R08's proof.

## P2.S2.R14 psi(y,chi) with conductor uniformity, no exceptional zero [Origin R]
Lean read: `QH.psi_thin` (PROOF-READ, assembly; statement re-read in revision 2); `QH.NoExc` (definition); `QH.pt_zero_free` (PROOF-READ); `QH.pt_zero_symm` (PROOF-READ); `QH.pt_core` (first 60 of 120 lines read: T = exp(sqrt(log u)), the same E, the same final constant `C7(5+C2)+C2`); `QH.pt_zero_sum` (first 60 of 170 lines read: windows by floor(|Im rho|), the weights `lam/ka` for small i and `2/(i+1)`).
- The written proof follows the Lean route in four steps. Step 3's constant differs slightly: 6 C_E (3/c_1 + 1) here against 6C(3/ka + 4) in Lean.
- Revision 2: a remark now says that the proof is not a reduction to a cited theorem but follows the formal proof step by step (W4). Origin R is kept (assignment); **editors may relabel F**. Variables renamed u -> y, k -> l.
- Used but not in deps: A.1.1 (functional equation, step 2).

## P2.S2.R15 Primes in progressions with relative error [Origin R]
Lean read:
- `PNTAPRelW` (STATEMENT-READ, re-read in revision 2; matches the sketch; Lean's main term uses `Re chi_1(b)`, which equals chi_1(b) for b coprime to M); `mainAP`, `piAP`, `liX` (the oriented interval integral from 2) and `IsExcPair` (definitions read).
- `pnt_progressions_relative_weak_holds` (assembly read: `prime_count_of_psi (glue_ranges psi_relative_near_range (psi_relative_far_range ExplicitS SharpenS (zero_sum_bound_lossy LogDensityM DH)))`).
- Definitions `PsiRel`, `PsiRelA`, `PsiRelB`, `PsiRelBOf`, `GlueOf`, `ExplicitS`, `SharpenS`, `ZeroSum`, `eOf`, `etaOf`, `mainPsi`, `excW`, `cZ`: read in full (revision 2).
- `psi_relative_far_range` (152 lines): PROOF-READ in revision 2, with its helpers `one_char`, `excT_sub_le`, `sum_excW_le`, `sum_excI_le`, `excI`, `card_char_le` (file PNTBAsmB, PROOF-READ) and `num_main`, `num_alg`, `inv_le_exp`, `logy_lt` (file PNTBAsmA, PROOF-READ). Choices: kappa from ZeroSum, C from ExplicitS, ZeroSum applied with C_1 = C and A_1 = 12, T = M^12, delta = M^{-5}, t = y^{-kappa/2}; bound M(4yE/delta + 4(delta y+1)log 2y) + 20 delta y + 2y t <= B y M^{-2} with B = 4C + 676CD + 8D + 22, D = 1 + cA^{-2}, C_0 = 5 + (26C+20)/kappa; M^{-1} <= exp(-c log y/log M) for c <= cA^2; final c = min(cz, cA^2), A = 22|Az| + B/c1. **Step 1b of the text follows this proof line by line, with the same constants.**
- `glue_ranges` (35 lines): PROOF-READ in revision 2. Step 1c follows it (c = min of the two, A = sum, C_0 of the far range).
- `psi_relative_near_range` (79 lines) with `rangeA_one_char`, `rangeA_far_term`, `rangeA_excZeros_empty`, `rangeA_excZeros_single`, `rangeA_card_char_le`: PROOF-READ in revision 2. Lean takes `psiChiBound cZ` (`Formalism.ZeroFreeDirichlet.PsiChiBound`, STATEMENT-READ: for every c1 in (0,1/20] there are c, C with |psi(x,chi) - delta x + sum_{beta in B} x^beta/beta| <= C x exp(-c sqrt(log x)) for q <= exp(c sqrt(log x)) and B the zeros in the region of constant c1; proved in the archive by `chebyshev_character_bound_of smoothChi gzPNT`, not read), cA = min(c/4, cZ), and `etaOf_lower` with eps = 1. **Step 1a of the text replaces psiChiBound by a derivation from R13(c), R13(b) and R01(a)** (route written for this exposition, every step shown in the text): T = exp(sqrt(log y)), c_A = c_Z/16, the strong pair is the only zero in the region R'_M (fact E2, which is Lean's `zero_in_region`), the non-strong exceptional term is bounded as in `rangeA_far_term`, and the factor M^2 is absorbed using eta(M) >= c_eta/M as in Lean.
- `zero_in_region` and `etaOf_lower` (PROOF-READ): facts (E2) and (E1) of the text.
- `prime_count_of_psi` (PROOF-READ at the top level in revision 1: eOf, etaOf_lower via Siegel with eps = 1, the range sqrt X <= y <= X, `pi_core`). `pi_core` was not read line by line; Step 2 of the text (psi to pi by partial summation) is written for this exposition and complete.
- `GlobalTheory.Lin.PrimesRel` (STATEMENT-READ in revision 2): a related statement for every M >= 3 and X >= M^{c2}, with its own exceptional data `ExcData`; it is not stated in R15 and is treated at P2.S2.R17 (chunk P2_S2_b). It stays on the Lean line because it is a `lean_roots` entry of R15 in the blueprint; **editors may move the root to R17**.
- Constants of the printed proof (all rechecked): c_A = c_Z/16; near range A_a = (16C_E+2)(32/(e c_Z))^4/c_eta with exponent c_Z/4 (uses w >= 4, log(MyT) <= 2w^2, sqrt(y) M^3 <= y e^{-w}, log(M(T+2)) <= 2w, the window count 4C_E w, sum of 1/|rho| <= 8C_E w^2, the non-strong term <= 2y e^{-w} since 1 - beta_1 > 8/w, v^4 e^{-alpha v} <= (4/(e alpha))^4); far range A_b = 22A_z + B/c_eta, c_b = min(c_z, c_A^2); c_4 = min(c_Z/4, c_b) <= 1, A_4 = A_a + A_b, C_4 = max(8, C_z, C_n); Step 2: C_0 = max(2C_4, 16, 8 log(480/(e c_eta))), c_3 = c_4^2/4, A_0 = 6A_4 + 1 (E_5 E >= (e c_eta/32) X^{9/16} uses c_4 <= 1 and log M >= 2).
- Statement: unchanged in content; the residue class is l_0 (b is a fixed letter); "absolute constants" with C_0 >= 16 added; a parenthesis shows X^{beta_1} >= X^{1/2} >= 2, so li(X^{beta_1}) is defined with the paper's li (Lean's liX is the oriented integral, which agrees for arguments >= 2).
- Results used: P2.S2.R01(a), R02(b), R12(a)(b)(c), R13(b)(c), A.1.2, (F0) of the conventions. R07 and R08 enter only through R12(c); P1.S2.R01 only through the ramp sums of R12. A.2.7 is mentioned in the remark only (the theorem is a form of Gallagher's theorem; it is not used). **No cited theorem is used directly any more, and Gallagher's Theorem 7 is no longer needed (former ledger item 1 is closed).**

## P2.S2.R16 Many primes in an admitted progression [Origin F]
Lean read, all PROOF-READ: `count_a`; `QH.admitted` (structure, 6 fields; re-read in revision 2: pos, eight, coprime, log_m, lo, hi; no condition U > 0 or Y > 0); `PPset` (definition); `count_pos`, `mainAP_lower`, `size_ineq`, `err_le_half`, `range_ok`, `piAP_le_card_PPset_add`, `liX_sub_ge`, `liX_two`, `liX_nonneg`, `exp_neg_le_one_sub_half`.
- The written proof follows the Lean proof step by step: the threshold Y_0(eps) is Lean's x_0 verbatim; then the range check, error <= E/2, E >= cU/(2 log U m_0^2), size comparison and conclusion.
- The hypothesis `Y^{eps/6} <= log U` (field `lo` of `admitted`, h6 of `count_a`) is not used by the proof. The statement says so.
- Lean allows any real U, and for U <= 0 the conclusion holds by library conventions (Mathlib's rpow of a negative base gives a non-positive right side). The paper assumes U > 0 and Y > 0 in the definition of "admitted"; the hypotheses force log U > 0. This is stated in a remark. **Consumers (P2_S3_a, P2_S3_b): every U they use is >= 2 (P2_S3_a (N1)), so the paper's condition U > 0 holds there; their writers should keep saying so.**
- Revision 2: the clause on effectivity was deleted from the closing remark (C.4, D5).

## Ledger / RefCheck items (cited forms quoted from memory; nothing else is missing)
1. (closed in revision 2) R15 no longer uses Gallagher 1970, Theorem 7.
2. R08(b): Gallagher 1970, Theorem 6 (log-free large-sieve density estimate), in the range 1 - eta_G <= sigma <= 1.
3. R11(a) and R08(a): Montgomery, Topics, Theorem 12.2 (quoted with exponent 3(1-sigma)/(2-sigma) and a power of log; the printed proof needs only an exponent A'(1-sigma) with A' < 100/3 for sigma >= 4/5).
4. R07: the Deuring-Heilbronn phenomenon in Linnik's form, quoted for an exceptional zero (1 - beta_1 < c'/log(NT)) and zeros up to height T, with the multiplicity convention "other than beta_1 counted once" (Bombieri, Le grand crible; Iwaniec-Kowalski ch. 18; theorem numbers not verified). The local form used is derived in the text.
5. R05: Montgomery, Ten Lectures, ch. 5, Theorem 2 (Sós-Turán, constant 8e, factor 2).
6. R01: (LP) and (EZ) from Davenport ch. 14. R02: Siegel's theorem in the form with zeros (Davenport ch. 21). R12(a) and R13: the local formula for L'/L, the unit-window count, and the explicit formula for the normalised psi with the bound for B(chi) (Davenport ch. 15-17 and 19).
7. (closed in revision 2) R03: Chebyshev's leading-coefficient bound is proved in the text. R02: the bound for phi(N) is proved in the text.

## Build
`python build_section.py sections/P2_S2_a.tex --name P2_S2_a` (revision 2): OK, **23 pages**, 0 undefined control sequences, 0 multiply defined labels, 21 undefined references (to other sections and Appendix A, as expected; P1.S1.R03 is new). The 20 overfull boxes over 10pt all come from long typewriter Lean names in `\Lean{...}` lines; the displays of R12 (c) and R15 were split so that no display is overfull.

## REVIEW RESPONSES
1. [major] R15, Gallagher's (G): fixed by following the formal route. Step 1a (log M <= c_A sqrt(log y)) is derived from R13(c), R13(b), R01(a) and eta(M) >= c_eta/M (R02); Step 1b (log M > c_A sqrt(log y)) follows `psi_relative_far_range` with R12(a)(b)(c); Step 1c glues as `glue_ranges`; Step 2 (psi to pi) is unchanged in structure. (G) is no longer used anywhere; the proof was rechecked line by line (constants listed under R15).
2. R15, normalisation of (G) (beta_G >= 1/2 missing): moot, the normalisation paragraph was removed with (G). Where the new proof divides by beta_1 it has beta_1 > 15/16, and every other zero divided by has real part >= 1/2.
3. R15, li(X^{beta_1}) and absolute constants: fixed. The statement now says absolute constants with C_0 >= 16 and contains a parenthesis proving X^{beta_1} >= X^{1/2} >= 2, so li(X^{beta_1}) is defined. Level 0 is stated once in the section introduction.
4. R15, `GlobalTheory.Lin.PrimesRel` on the Lean line: not removed, because it is a `lean_roots` entry of R15 in the blueprint and W1 and the assignment require every root on the Lean line. The evidence now says that it is a related statement with a wider range, treated at R17; editors may move the root.
5. R15, "The pair e is the same as the formalization's": fixed; the remark now says "The pair e is chosen by the same rule as in the formalization".
6. R12, C_W missing from the constant of (a): fixed; C = max(3, C_W, ...), as Lean's max includes C4 (`smoothed_explicit_formula` re-read).
7. R12, density/structure: fixed by the preferred route; R15 Step 1b now uses R12 (a), (b) and (c), so all three parts have a printed consumer. The textbook derivations of (a) and (c) are kept, as they prove the stated forms.
8. R12, remark "(b) and (c) are implications": fixed; the remark now says that only (c) is an implication in Lean (`ZeroSumOfB`) and that `SharpenS` is self-contained.
9. R08, eta = eta_G unbounded: fixed; eta = min(eta_G, 1/2), and the proof says why (sum) and (G6) apply. The statement now gives eta in (0, 1/2].
10. R08, root `count_le` and deps: confirmed (the bare name resolves to a private lemma in PCuspFrob.lean). The text prints `GlobalTheory.Lin.LogFree.count_le`. Editors: correct the root, drop deps R01 and R11, add A.2.6.
11. R01, W4 relabel to Origin R: not applied in the text, because the assignment requires the blueprint origin marks to be kept. The mismatch is confirmed (imprimitive characters, closed region, weak (d)(ii), proof is a reduction) and stated in the remark. Editors: relabel R and list it in Appendix B.2.
12. R01 (b), factorisation through imprimitive chi_i: fixed; (F0) is now applied twice (beta_i > 0 is a zero of L(s,chi_i*), and chi_i* also induces chi_i'), following `isLZero_changeLevel` in `page_across`.
13. R01, (F0) without P1.S1.R03: fixed; the conventions paragraph now says that each factor 1 - chi*(p)p^{-s} is holomorphic and non-zero in Re s > 0 and cites P1.S1.R03.
14. R02, W4 relabel to Origin R: not applied (assignment: keep origin marks); confirmed; editors: relabel R.
15. R02, phi(q) >> q^{1-eps} not in Appendix A: fixed; phi(N) >= 2^{-2^{1/delta}} N^{1-delta} is proved in two lines in the text.
16. R03, Chebyshev's bound not in Appendix A: fixed; the Lagrange-interpolation proof at the Chebyshev points is given in the text.
17. R03, density: kept, with a note after the proof that the lemma is used only inside the archive's proof of Turan's inequality and is printed for completeness; editors may demote it.
18. R05, density and the letter b_i: b_i renamed w_i (and the partial-sum index j renamed h, the normalised points tilde z_i). Density: kept; the closing note already says that no printed proof uses the unit; editors' decision.
19. R11, hedge on the cited exponent and the letter f: fixed; one form is quoted (exponent 3(1-sigma)/(2-sigma) <= 3(1-sigma)) without "according to the version". RefCheck is still pending (ledger 3), as no library is available. f renamed h.
20. R07, (DH) quoted for any real zero with local L_0; beta clash: fixed. (DH) is now quoted for an exceptional beta_1 (1 - beta_1 < c'/log(NT)) with L = log(NT), and the text derives the local form: shrinking c_DH <= c' keeps (DH) true (proved), the case (1-beta_1) L_0 >= c_DH is trivial, otherwise (DH) with T = |gamma|+2. The zero is written beta' + i gamma.
21. R13, Davenport's normalised psi: fixed; one sentence defines psi^natural, bounds |psi - psi^natural| <= (1/2) log y and says that this is absorbed by the term log y (`PI.psi0` re-read: plain sum).
22. R13, C_E clash: fixed; Davenport's constant is now C_D, and C_E is the constant of R13 as used in R14 and R15.
23. W6/C.1 across the chunk: fixed as listed in the general notes (q -> N, b -> l_0, f -> h, u -> y, t -> v, k -> l, x -> y, r_chi -> calligraphic E_chi, a_chi -> alpha_chi, n_i -> N_i, epsilon -> delta in R02; also j -> h, p^a -> p^l, b_0 -> omega_0, b(chi) -> B(chi), and the zero count written with a calligraphic N). m_0, a_0 in R16 are kept (consumers; editors).
24. R14, W4: fixed by the offered alternative; Origin R kept (assignment) and a remark added saying that the proof follows the formal proof step by step from R01(a) and R13, with a final constant of the same form. Editors may relabel F.
25. R16, effectivity clause: fixed; "for which an effective bound would suffice" deleted.
26. R16, U > 0 and Y > 0 added to "admitted": kept, with the remark (`QH.admitted` re-read: 6 fields, no positivity). The consumers' U are >= 2; noted under R16 for the P2_S3 writers (files of other agents, not edited).
27. Section introduction, "the section ends with R16": fixed; "This first part of the section ends with ...".
28. Section, W2 levels: fixed; the introduction now says that every constant called absolute in this section is of level 0 in the hierarchy of parameters.


## REVIEW 2 (PASS 3)

Proof-level second audit of all 12 numbered results in `P2_S2_a.tex` (`P2.S2.R01`, `R02`, `R03`, `R11`, `R08`, `R05`, `R07`, `R12`, `R13`, `R14`, `R15`, `R16`), including cross-verification of all cited Appendix A (`P15_S1.tex`, `P15_S2.tex`) and Part I (`P1_S1.tex`, `P1_S2.tex`) results, every line of every proof (signs, constants, exponents, quantifier order, domain hypotheses, edge cases, totality conventions), and batch verification of all 91 `\Lean{...}` declarations via `rhq.py sig` (all 91 exist; `0` inline `\LeanRef{...}` pointers occur in `P2_S2_a.tex`).

### Lean declarations read in Pass 3

- **All 91 `\Lean{...}` declarations in `P2_S2_a.tex`:** `STATEMENT-READ` via `rhq.py sig` (scratch file `build/scratch_rev2_P2_S2_a/sigs.txt`), all 91 resolved with exit code 0.
- **`P2.S2.R01`:**
  - `Formalism.ZeroFreeDirichlet.ZFRDirichlet`, `InRegion`, `IsLZero`, `GlobalTheory.Lin.IsExc`: `STATEMENT-READ` (full definition bodies via `rhq.py src`).
  - `Formalism.ZeroFreeDirichlet.zFRDirichlet`, `Formalism.HermitianLattices.Ext.LogarithmicIntegralBounds.page_across`, `GlobalTheory.ExceptionalPair.main`, `GlobalTheory.ZeroFreePrincipal.zero_free`, `GlobalTheory.ZeroFreeComplex.zero_free_region`, `GlobalTheory.RealZeroNearOne.main` (opening), `GlobalTheory.T.exists_dirichletLFunction_zero_gap_near_one`: `PROOF-READ`.
- **`P2.S2.R02`:**
  - `Formalism.ZeroFreeDirichlet.SiegelLower`, `ExcBound`: `STATEMENT-READ` (full definition bodies).
  - `Formalism.ZeroFreeDirichlet.siegelLower`, `excBound`: `PROOF-READ` (assembly terms).
- **`P2.S2.R03`:**
  - `GlobalTheory.exists_prod_abs_sub_ge_on_segment` (all 42 lines): `PROOF-READ`.
- **`P2.S2.R11`:**
  - `Formalism.HermitianLattices.Ext.PrimitiveCharacterCasts.ZeroDensityBox`, `Formalism.HermitianLattices.ZeroFreeRegionGL2.ZeroFreeBox`: `STATEMENT-READ` (full definition bodies).
  - `QH.count_bad`, `QH.count_bad_core`, `Formalism.HermitianLattices.Ext.PrimitiveCharacterCasts.ZD.zero_density_box` (assembly): `PROOF-READ`.
  - `Formalism.FX.divisor_weight_bound`: `STATEMENT-READ`.
- **`P2.S2.R08`:**
  - `Formalism.HermitianLattices.Ext.PrimesInProgressions.LogDensityM`, `GlobalTheory.Lin.zerosBox`, `GlobalTheory.Lin.ord`, `GlobalTheory.Lin.LogFree.count_param`, `count_le`, `principal_height`, `GlobalTheory.mertens_first_vonMangoldt`: `STATEMENT-READ`.
  - `Formalism.HermitianLattices.Ext.PrimesInProgressions.Dens.log_density_bound` (opening 40 lines), `GlobalTheory.Lin.LogFree.zero_density` (opening 40 lines): `PROOF-READ` (partially; printed proof reduces to `res:A.2.4` and `res:A.2.6`).
- **`P2.S2.R05`:**
  - `Formalism.HermitianLattices.Ext.PrimesInProgressions.DHTuran2`, `T2.turan2Main`, `GlobalTheory.T.turan_second_main_theorem_power_sums_unit_coefficients`, `GlobalTheory.PowerSumSecond.core`: `STATEMENT-READ`.
  - `Formalism.HermitianLattices.Ext.PrimesInProgressions.turan_power_sum_bound`, `GlobalTheory.powerSum_second_main` (all 27 lines): `PROOF-READ`.
- **`P2.S2.R07`:**
  - `Formalism.HermitianLattices.Ext.PrimesInProgressions.DeuringHeilbronnMB`, `deuring_heilbronn_finish_turan`, `_local`, `_hypergeometric`, `_prime_sum`, `_inequality`, `GlobalTheory.Lin.Repulsion.power_step`, `der_pos`: `STATEMENT-READ`.
  - `Formalism.HermitianLattices.Ext.PrimesInProgressions.deuring_heilbronn_lossy` (assembly), `GlobalTheory.Lin.Repulsion.repulsion` (opening 40 lines): `PROOF-READ` (partially; printed proof reduces to `res:A.2.5`).
- **`P2.S2.R12`:**
  - `Formalism.HermitianLattices.Ext.PrimesInProgressions.ExplicitS`, `SharpenS`, `ZeroSum`, `ZeroSumOfB`, `eOf`, `etaOf`, `excW`, `cZ`, `Formalism.HermitianLattices.Ext.LogarithmicIntegralBounds.IsExcPair`: `STATEMENT-READ` (full definition bodies).
  - `Formalism.HermitianLattices.Ext.PrimesInProgressions.smoothed_explicit_formula`, `differenced_explicit_formula` (full 88 lines), `zero_sum_bound_lossy` (full 164 lines): `PROOF-READ`.
- **`P2.S2.R13`:**
  - `PI.ExplicitFormula`, `PI.ExplicitFormulaWith`, `PI.ZerosWindow`, `PI.ZerosWindowWith`, `PI.psi0`, `explicitFormula_closed`, `zerosWindow_closed`, `explicitFormula_of`, `PI.EF.explicitFormula_main`, `GlobalTheory.T.norm_psi0_add_zsum_le`: `STATEMENT-READ`.
  - `GlobalTheory.ExplicitFormulaRight.explicit_formula_right` (full 60 lines): `PROOF-READ`.
- **`P2.S2.R14`:**
  - `QH.NoExc`: `STATEMENT-READ` (full definition body).
  - `QH.psi_thin` (full 37 lines), `QH.pt_zero_free`, `QH.pt_zero_symm`, `QH.pt_core` (first 50 lines), `QH.pt_zero_sum` (first 50 lines): `PROOF-READ`.
- **`P2.S2.R15`:**
  - `Formalism.HermitianLattices.Ext.LogarithmicIntegralBounds.PNTAPRelW`, `mainAP`, `piAP`, `liX`, `Formalism.HermitianLattices.Ext.PrimesInProgressions.PsiRel`, `PsiRelA`, `PsiRelBOf`, `GlobalTheory.Lin.PrimesRel`: `STATEMENT-READ` (full definition bodies).
  - `Formalism.HermitianLattices.Ext.PrimesInProgressions.pnt_progressions_relative_weak_holds`, `psi_relative_near_range`, `psi_relative_far_range`, `glue_ranges`, `prime_count_of_psi`, `etaOf_lower`, `zero_in_region`: `PROOF-READ`.
- **`P2.S2.R16`:**
  - `QH.admitted`, `Formalism.HermitianLattices.ZeroFreeRegionGL2.PPset`, `Formalism.HermitianLattices.Ext.LogarithmicIntegralBounds.piAP_le_card_PPset_add`, `liX_sub_ge`: `STATEMENT-READ` (full definition bodies / signatures).
  - `Formalism.HermitianLattices.Ext.LogarithmicIntegralBounds.count_a` (full 52 lines), `count_pos` (full 70 lines), `mainAP_lower` (full 88 lines), `size_ineq`, `err_le_half` (full 33 lines), `range_ok` (full 35 lines): `PROOF-READ`.

### Repairs made in `P2_S2_a.tex`

No numbered result statement was altered and no Ledger remark was needed. Five clean in-place repairs were applied:
1. **`P2.S2.R12` (a) proof (major):** Fixed the definition of $I_1, I_2, I_3$ in the contour-shift identity `= y^{-1}(I_1 + I_2 + I_3)` to explicitly include the factor $\frac1{2\pi i}$ and the correct signs (`$I_1$, $-I_2$ and $-I_3$ are $\frac1{2\pi i}$ times the integrals of $F(s)y^s/(s(s-1))$ over the tails $\re s=c_y$, $\abs{\im s}>T'$ (upwards), over the horizontal sides and over the left side, respectively, the latter two with the positive orientation of the boundary of the rectangle`), matching both the residue theorem and the factor $1/\pi$ in the bound for $\abs{I_1}/y$.
2. **`P2.S2.R12` (a) proof (minor):** Specified `$C_\zeta\ge0$` so the absorption into $(1+C_\zeta/\log 2)\log y$ is justified without assuming a sign.
3. **`P2.S2.R16` proof (minor):** Fixed `with $\varepsilon=1$` to `with $\delta=1$` when invoking `\cref{res:P2.S2.R02}~(b)` (avoiding a misnamed parameter and clash with the lemma's arbitrary parameter $\varepsilon>0$).
4. **`P2.S2.R16` proof (minor):** Fixed `$b=a_0$` to `$l_0=a_0$` when invoking `\cref{res:P2.S2.R15}` (matching R15's parameter name and avoiding the C.1 reserved letter $b$).
5. **`P2.S2.R07` proof (minor):** Renamed the local dummy variable `$a=(1-\beta_1)\log(NT)$` to `$\alpha$` (avoiding the C.1 reserved letter $a$).
6. **`P2.S2.R11` remark (minor):** Replaced raw UTF-8 `Halász` with `Hal\'asz` in the remark.

### Build verification (Pass 3)

`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P2_S2_a.tex" --name P2_S2_a_rev2`: OK, **23 pages**, `0` undefined control sequences, `0` multiply defined labels, `0` `"Missing character"` lines, `21` expected undefined cross-section references.
