# Evidence for P7_S3_b (Part VII, section 3, chunk 2 of 4)

Units, in file order: P7.S3.R08 (theorem, Ready C, Split REQUIRED) and P7.S3.R10 (theorem, Ready C, Split REQUIRED).
Both were split; the lemmas are printed before each unit with labels res:P7.S3.R08.L1 ... L11 and
res:P7.S3.R10.L1 ... L3, each with its own Lean line and complete proof. No ledger entries: every proof is complete.
Two remarks are added (existence of the law; uniqueness of c and unused hypotheses), labelled rem:P7S3b.lawexists and
rem:P7S3b.unique.

Note on the relayed user request ("done"): it carries no instruction for this chunk; the computed assignment was carried out.

---

## Shared conventions (paragraphs before R08.L1)

Recalled, not proved, from other units of the section (statements read in Lean):
- P7.S3.R03(a) Dwork's lemma = `Formalism.InvariantFactorPaths.G7.DworkMv` (STATEMENT-READ: finite variable set, sigma a ring
  endomorphism with |sigma a - a^p| <= 1/p on the unit ball, |p| = 1/p; no completeness).
- P7.S3.R03(c) rules for `Simeq` = `G7.SimeqRules` (STATEMENT-READ).
- P7.S3.R05(a) = `G7.OddLogRelation`, P7.S3.R05(c) = `G7.FrobExprG` (STATEMENT-READ), definitions `G7.lgF`, `G7.g0F`, `G7.Aser`,
  `G7.Aser'`, `G7.Gser`, `G7.at1`, `G7.frobVar` (read).
- P7.S3.R05(e) = `G7.RescaleCore` (STATEMENT-READ), P7.S3.R04 = `G7.InClass`, `G7.ClassChange`, `G7.ClassMul`, `G7.ClassSubst`
  (STATEMENT-READ), P7.S3.R01 = `G7.LogRescale`, `G7.LogRescaleUnique`, `G7.lamF`, `G7.altF` (STATEMENT-READ).
- "Frobenius congruence" (f^p == f^sigma(X^p) mod p for integral f) = `G7.DworkIntegrality.frob_congr` (PROOF-READ: truncation
  argument, which the text follows).
- Elementary facts quoted by name: Lucas's theorem, Kummer's theorem on v_p of binomial coefficients, Bezout's identity.

Local notation introduced in this chunk (proposed to the editors; not in macros.tex): cob_F (Lean `cob`), delta_F (Lean `d1`),
H^T (Lean `swap2`), Delta_sigma (Lean `DeS`), sans-serif H_{gamma,gamma'} (Lean `Hser`), conditions (D) (Lean `DivAB`),
(S) (Lean `SuppOK`), (beta1)-(beta4) (Lean `BetaHyp`), (Omega1)-(Omega3) (Lean `OmOK`), fraktur s_{s,theta} (Lean `sPos`),
L^X_e, L^Y_e (Lean `zLin`), sub_{varpi,mu} (Lean `fun x => C varpi * sSub om oms mu x`), c_s (Lean `uS`), sans-serif N
(Lean `ν`), Theta = [0,N_0) x [0,N_1) (Lean `Fin r0 × Fin r1`), E (Lean `EV ν r0 r1`). Letter changes forced by C.1/C.2:
formal variables x,y -> X,Y; the sketch's `ν` -> sans-serif N (ν is the page exponent \pg); matrix indices (a,b) -> theta
(a, b fixed letters); omega_r -> omega_v (r fixed); u_s -> c_s (u fixed); the sketch's sigma_{s,ab} -> fraktur s_{s,theta}
(sigma is the Frobenius lift); the Lean letters r0, r1 -> N_0, N_1 (as in the sketch of P7.S3.R17). The series names
L, g_0, A, A', G_{c,c'}, lambda, mu, varpi, hh, hh_1, hh_S follow the sketches of R01, R04, R05 (chunk P7_S3_a); g_0 and
mu clash with the level prime g_0 and the slope mu of C.2, which the editors may want to rename section-wide.

---

## P7.S3.R08 (theorem): Cocycles for the Lubin-Tate law are Gaussian

Root check: the first Lean root `Formalism.InvariantFactorPaths.G7.Top.betaIsG : BetaIsG` is the statement of the unit
(confirmed; `BetaIsG_of zeroCondition stepI stepII stepH stepIII stepIV swapRules simeqRules`).

### STATEMENT PASS (Ready C)
Unfolded: `BetaIsG` (K normed, ultrametric, char 0, complete; `UnrOK K p σ`; `∃ ζ, IsPrimitiveRoot ζ (p^2-1)`; `IsLawOfLog p F`;
`BetaHyp p F be`; conclusion `∃ c, ‖c‖ ≤ 1 ∧ σ (σ c) = c ∧ Simeq be (Gser p c (σ c))`).
- `G7.UnrOK`: p prime, 2 < p, ‖p‖ = 1/p, every nonzero a has ‖a‖ = p^k (k ∈ Z), ‖σ a − a^p‖ ≤ 1/p for ‖a‖ ≤ 1.
  Printed as: complete, p > 2, |p| = p^{-1}, |K^×| ⊆ p^Z, sigma a Frobenius lift.
- `IsLawOfLog p F`: constantCoeff F = 0, Integral F, `cob F (lgF K p) = 0` (cob F f = f(F) − f(X) − f(Y)).
- `lgF` = sum_j X^{p^{2j}}/p^j (coefficient formula with a finite sum over j ≤ n; injectivity of j ↦ p^{2j} since p ≥ 2).
- `BetaHyp`: `DivAB be` (coefficients with n0 = 0 or n1 = 0 vanish: no constant term, no pure-X, no pure-Y monomials);
  `Simeq (d1 F be) 0` with d1 F H = H(F(X0,X1),X2) − H(X0,X2) − H(X1,X2); `Simeq (d1 F (swap2 be)) 0` with
  swap2 H(X,Y) = H(Y,X), which unfolds to be(X2,F(X0,X1)) − be(X2,X0) − be(X2,X1); and for all ζ with ζ^{p^2−1} = 1,
  `Simeq (be(ζX, Y)) (be(X, ζ^p Y))`.
- `Simeq f g` = constantCoeff (f − g) = 0 ∧ Integral (mvExp (f − g)); `mvExp f = PowerSeries.subst f (exp K)`;
  `Integral` = all coefficients of norm ≤ 1. Totality: Mathlib's `subst` gives a junk value when the constant coefficient is
  not nilpotent; `Simeq` requires constant coefficient 0, so no junk value occurs. (p : K)⁻¹ is a genuine inverse since ‖p‖ ≠ 0.
- `Gser p c c' = C c * Aser − C c' * Aser'`, `Aser` = sum_{i ≤ j} X^{p^{2i}} Y^{p^{2j+1}}/p^{i+j+1}, `Aser'` its transpose.
No Lean identifier remains in the printed statement.

Disagreements sketch vs Lean: none of substance. The sketch's "K complete with a Frobenius lift σ (UnrOK)" omits that UnrOK
also contains p > 2, |p| = 1/p and the discreteness |K^×| ⊆ p^Z; these are printed. Remark rem:P7S3b.unique (2) records that
the proof never uses the discreteness and uses p > 2 only as p ≥ 2 (checked on every `obtain` of `hU` in the step proofs:
StepZero_of, StepI_of, StepII_of, LemmaOne_of, LemmaTwo_of, c_add_sigma_c_eq_zero, StepIV_of). Lean-root bookkeeping:
`Formalism.L2.Th1.Top.FrP.UnrOK` (listed in lean_roots) is a textually identical duplicate of `G7.UnrOK`; the statement uses
`G7.UnrOK`. `G7.DerivA` (listed in lean_roots) is NOT used by the proof of BetaIsG; its only users are `Top.derivA` and
`CoefficientSupportCongruences.derivIs_Gser` (non-vacuity `GcIsBeta`). `G7.LawExists` is not used by the proof either
(non-vacuity; Remark rem:P7S3b.lawexists).

### Lean declarations read (lemma by lemma)
- Assembly `G7.BetaIsG_of`: PROOF-READ. The proof of the theorem follows it line by line (G from StepZero; c from StepI for G,
  c' from StepI for swap2 G; StepII twice; StepH with (σc, σc'); StepIII twice; σσc = c by linear combination; StepIV;
  transitivity).
- R08.L1 (`G7.LawSymm`, `G7.formal_law_symmetric`): PROOF-READ. Helpers `FormalGroupLaws.law_unique`, `lgF_subst_inj`
  (= `Formalism.G.substInjective`, STATEMENT-READ), `map_law`, `lgF_subst_C_mul`, `coeff_subst_lgF_of_degree_one`:
  STATEMENT-READ (each a one-step fact proved in the text). Part (d), second half, = `LemOne.order_pow_sub_lin` /
  `LemOne.coeff_pow_top`: PROOF-READ.
- Remark rem:P7S3b.lawexists: `G7.formal_law_exists` PROOF-READ, `FormalGroupLaws.law_integral` PROOF-READ (it uses
  `Formalism.LT.funEqGroup` over Q_p, STATEMENT-READ, i.e. Hazewinkel's functional-equation lemma, then `map_law`,
  `law_unique`), `law_exists` STATEMENT-READ. Not used in any proof.
- R08.L2 (`G7.DivDeriv`, `G7.divided_derivative`): PROOF-READ; `DividedPowerNorms.bd_pow_incr` PROOF-READ (binomial
  expansion; `norm_scalar` STATEMENT-READ: |C(k+1,m+1) p^{m+1} c| ≤ 1/p given |(k+1)c| ≤ 1; the text proves it via
  C(N,w) = (N/w)C(N−1,w−1) and |p^w/w| ≤ 1/p).
- R08.L3 (`G7.DeIntegral`, `G7.DeIntegral_of`): PROOF-READ; `integral_pderiv_lgF` STATEMENT-READ; `frob_congr` PROOF-READ.
- R08.L4 (`G7.LemmaOne`, `G7.LemmaOne_of`, `LemOne.exists_limit`, `LemOne.good_zero`, `LemOne.good_succ`, `LemOne.correct`,
  `LemOne.low_up`, `LemOne.norm_coeff_of_pow`, `LemOne.norm_coeff_of_not_pow`, `LemOne.norm_coeff_mul_choose`,
  `LemOne.cob_rem_integral`, `LemOne.g_zero_low_coeff_norm`, `LemOne.lg_low`): all PROOF-READ.
  `LemOne.not_dvd_choose_pow_mul` (induction using Mathlib's Lucas congruence `Choose.choose_modEq_choose_mod_mul_choose_div_nat`)
  and `LemOne.padicValNat_choose_pow` (Mathlib's Kummer-type `emultiplicity_choose_prime_pow_add_emultiplicity`) PROOF-READ;
  the text quotes Lucas's and Kummer's theorems by name instead (equivalent route).
- R08.L5 (`G7.LemmaTwo`, `G7.LemmaTwo_of`): PROOF-READ (all four vanishing steps hA, hB, hC, hD and the final assembly);
  `LemTwo.sl`, `LemTwo.coeff_partial_coboundary`, `LemTwo.coeff_swap2`: STATEMENT-READ.
- R08.L6 (`G7.StepZero`, `G7.StepZero_of`, `G7.LamModule`, `G7.LamModule_of`): PROOF-READ;
  `TwoVariableSwapLemmas.partial_coboundary_subst_scale`, `subst_scale_two_comp`, `coeff_subst_scale_two`: STATEMENT-READ.
  Route: the text computes [X^iY^l]G = [X^iY^l]β · (geometric sum) exactly; Lean proves only the support condition from the
  same computation.
- R08.L7 (`G7.StepI`, `G7.StepI_of`, `G7.FirstDeriv`, `G7.FirstDeriv_of`, `G7.CobLin`, `G7.CobLin_of`,
  `GramFrameCompositionLinFacts.integral_lin`): all PROOF-READ. Helpers `subst_zero_left`, `subst_zero_pderiv`,
  `pderiv_subst2`, `norm_coeff_dlgF`, `constantCoeff_dlgF`: PROOF-READ or STATEMENT-READ (routine). The text merges the three
  Lean statements and `integral_lin` into one lemma.
- R08.L8 (`G7.StepII`, `G7.StepII_of`): PROOF-READ (the identity `key` is reproduced as the displayed computation).
  Lean's hypothesis `DivAB G` of StepII is unused in its proof (bound to `_`); the paper drops it.
- R08.L9 (`G7.StepH`, `G7.StepH_of`): PROOF-READ; `CoboundarySeries.suppOK_Hser`, `partial_coboundary_h_series`,
  `coeff_lg_lg_eq_zero`: PROOF-READ; `G7.SwapRules`, `G7.swap_rules`: STATEMENT-READ (the swap identities are stated in the
  notation paragraph and are immediate).
- R08.L10 (`G7.StepIII`, `G7.c_add_sigma_c_eq_zero`): PROOF-READ; `CoboundarySeries.eq_zero_of_div` PROOF-READ.
  The text needs only that sigma is a ring endomorphism.
- R08.L11 (`G7.StepIV`, `G7.StepIV_of`): PROOF-READ; `CoboundarySeries.map_Gser` STATEMENT-READ.
- Remark rem:P7S3b.unique (1): `G7.GcUnique_of`, `G7.g_c_unique`: PROOF-READ (Dwork + FrobExprG + coefficient of
  X Y^{p^{2i+1}}). `Top.gcUnique` exists (in the cone, dom 4); not used by R08 itself.

Results used that are not in the unit's deps: A.8.3 (Hazewinkel's functional-equation lemma) in Remark rem:P7S3b.lawexists
only; it is not used in any proof. Standard facts by name: Lucas's theorem, Kummer's theorem (in R08.L4).

Evidence summary: statement and every step PROOF-READ, except the helper facts marked STATEMENT-READ above, each of which
is a one-line computation proved in the text.

---

## P7.S3.R10 (theorem): Substitution theorem

Root check: the first Lean root `Formalism.InvariantFactorPaths.G7.theorem_s_uniform : ThmSUniform` is the statement of the
unit (confirmed; `ThmSUniform_of Top.betaIsG Top.theorem_s_from_k_one Top.mapSimeq`, PROOF-READ).

### STATEMENT PASS (Ready C)
Unfolded `ThmSUniform`: hypotheses of BetaIsG on K0 (as in R08), conclusion `∃ c, ‖c‖ ≤ 1 ∧ σ (σ c) = c ∧
Simeq be (Gser p c (σ c)) ∧ ∀ K j ν r0 r1 [NeZero ν], (∀ a, ‖j a‖ = ‖a‖) → ∀ om oms ϖ μ U0 Φ, ϖ^(p^2−1) = p → OmOK p ν om oms →
constantCoeff μ = 0 → subst μ (lamF p ϖ) = X → Integral U0 → constantCoeff Φ = 0 →
Simeq Φ (∑ e, subst (X(false,e), X(true,e)) (map j be)) → InClass p (hhS p (uS (j c) (j (σ c)))) (subst (fun x => C ϖ * sSub om oms μ x) (mvExp (−Φ) * U0))`.
- `OmOK`: |om|, |oms| ≤ 1; |om(s+1) − om(s)^p| ≤ 1/p and the same for oms; for a, b of the same parity (a.val % 2),
  Σ_r oms r a * om r b = [a = b]. Printed as (Ω1)–(Ω3).
- `EV ν r0 r1 = Fin ν × Fin r0 × Fin r1`, `ZV ν r0 r1 = ZMod (2ν) × Fin r0 × Fin r1`.
- `zLin om oms (false,e) = Σ_{s even} oms e.1 s · X(s, e.2)`, `zLin om oms (true,e) = Σ_{s odd} om e.1 s · X(s, e.2)`;
  `sSub om oms μ x = μ(zLin x)`.
- `sPos p s ab` = Σ_l (−1)^l X(s − 2l, ab)^{p^{2l}} (coefficientwise definition with l ≤ degree);
  `hhS p u = Σ_s C(u s) Σ_ab sPos(s,ab)^p sPos(s+1,ab)`; `uS c c' s = −c'` if s.val even, `c` if odd.
- `lamF p ϖ` = Σ_n ϖ^{n−1} lgF_n X^n (natural subtraction; n = 0 term is 0 since lgF_0 = 0), i.e. ϖ λ(X) = L(ϖX).
- `InClass pp hh F`: ∃ U : ℕ → series, all integral, with coeff_n F = Σ_{i ≤ deg n} pp^{-i} coeff_n(hh^i U_i).
No Lean identifier remains in the printed statement.

Disagreements sketch vs Lean: none of substance. The sketch's u_s ∈ {−c', c} is, in the uniform version, c_s = j(c) for odd
and −j(σ(c)) for even letters (Lean `uS (j c) (j (σ c))`); printed so. The sketch's "Uniform version: c depends only on
(F, β)" is the order of quantifiers of ThmSUniform (∃ c before ∀ K j ...); printed so, with uniqueness of c added from
Remark rem:P7S3b.unique.

### Lean declarations read
- R10.L1 (`G7.TwoSums`, `G7.two_sums`, `Top.twoSums`): PROOF-READ, with `TwoS.cg_two_sums`, `TwoS.hhS_eq`, `TwoS.sum_dual`,
  `TwoS.cg_mu_lin`, `TwoS.cg_mu_lin_pow`, `TwoS.cg_altF_lin`, `TwoS.cg_lin_pow`, `TwoS.cg_subst_of_small`,
  `TwoS.coeff_posW`, `TwoS.wE_step2`, `TwoS.wE'_step`, `TwoS.integral_sSub`, `TwoS.zLin_false`, `TwoS.zLin_true`,
  `TwoS.cg_frob_sum`, `TwoS.cg_frob2_sum`, `TwoS.cg_mul`, `TwoS.cg_pow`, `TwoS.val_add_one_mod_two`,
  `TwoS.val_add_two_mod_two`: PROOF-READ. `TwoS.norm_pow_sub_pow` (|a^k − b^k| ≤ 1/p): STATEMENT-READ (its body is an
  automation call to `Bl.general_b_fact_right'''.goal1`); the text proves it in one line in the conventions.
  Definitions `OmOK`, `zLin`, `sPos`, `hhS`, `uS`, `sSub`, `hh1`, `Gtot` read.
- R10.L2 (`G7.ThmSCore`, `Top.thmSCore`, `G7.ThmSCore_of`): PROOF-READ; `TwoS.subst_exp_Gtot`, `TwoS.subst_Gtot`,
  `TwoS.subst_mvExp`, `TwoS.constantCoeff_Gtot`: PROOF-READ. Inputs from other units: `Top.rescaleCore` (R05(e)),
  `Top.classSubst`, `Top.classChange`, `Top.classMul` (R04), `Top.logRescale`, `Top.logRescaleUnique` (R01): STATEMENT-READ.
- R10.L3 (`G7.CyclicPowerClassOfExpEquiv`, `Top.theorem_s_from_k_one`, `G7.theorem_s_from_k_one_of`): PROOF-READ.
- Theorem: `G7.ThmSUniform_of` PROOF-READ; `G7.MapSimeq`, `G7.mapSimeq_statement` PROOF-READ; `G7.norm_lift_le_one`
  PROOF-READ.
- `G7.ThmSFull` (statement, listed in lean_roots): STATEMENT-READ; same content as ThmSUniform without the clause
  `Simeq be (Gser …)`; `G7.ThmSFull_of` PROOF-READ; outside the cone.
- `G7.TraceDual` (listed in lean_roots): STATEMENT-READ; outside the cone (0 users in the cone); not printed. It supplies (Ω3)
  for Galois conjugates of a basis and its trace-dual basis.

Results used that are not in the unit's deps: P7.S3.R03(c) (rules for ≃: substitution, additivity, symmetry, transitivity)
in R10.L3 and in the base change of the theorem. Lean confirms the edge: `theorem_s_from_k_one_of` takes `simeqRules`.

Evidence summary: statement and every step PROOF-READ (helpers as marked); the cited inputs R01, R04, R05(e), R03 are used
exactly in the form of their Lean statements.

---

## Ledger entries
None.

## Build
`python build_section.py .../P7_S3_b.tex --name P7_S3_b`: OK, 15 pages, 0 undefined control sequences, 14 undefined
references (results of other chunks: R01, R03, R04, R05, A.8.3), 0 multiply defined labels. Remaining overfull boxes come
from unbreakable Lean names in \Lean lines (max 91pt) and two inline formulas of about 12pt.

---

## REVIEW RESPONSES (referee, review file reviews/P7_S3_b.review.md)

Referee verdicts: P7.S3.R08 minor, P7.S3.R10 minor; no blocker, no major; statements and proofs of both units and of all
14 lemmas re-checked against the Lean statements and bodies (list in the review file) and found correct.

- R08-1 (fixed letters a, b, k): fixed. a -> α in the conventions (congruent powers), in the definition of a Frobenius
  lift and in the hypothesis "|α| in p^Z for non-zero α" of the theorem; summation index a -> v in the proof of L1 (d);
  the family b -> φ in the proof of L7 (i)--(iii); h(X)k(Y) -> h_1(X)h_2(Y) in the notation paragraph and in L9.
- R08-2 (root DerivA not stated): fixed. New Remark rem:P7S3b.derivA states it (∂_X A - L'(X)g_0(Y) and ∂_X A'
  integral; hence ∂_X G_{c,c'} - c L'(X) g_0(Y) integral for c, c' in O) with the coefficient computation; Lean line
  `G7.DerivA`, `G7.derivative_a`, `G7.Top.derivA` (STATEMENT-READ for DerivA; the computation in the text was redone by
  the referee; the body of `derivative_a` is a coefficient comparison with the same case split i <= j / i > j, read in
  part). Not used in any proof.
- R08-3 (density, duplicated conventions): fixed. The Bezout re-derivation of |N| = p^{-v_p(N)} is cut and replaced by a
  citation of eq:P7S3a-normN (chunk a); K, p, O are now taken from the section conventions.
- R08-4 (support check in L9 omitted the term -G): fixed; H is written out and the clause "the monomials of G satisfy (S)
  by hypothesis" is added.
- R08-5 / R10-4 (unbreakable Lean lines): fixed; \allowbreak{} after every dot inside the \Lean lines, as in chunk a.
  A wide display in the new remark was split. Overfull boxes now at most 13pt (inline formulas).
- R08-6 / R10-5 (provisional lemma ids res:P7.S3.R08.L1--L11, res:P7.S3.R10.L1--L3): not repairable in the text;
  the editors must number the lemmas (W9) and re-run the order check. The lemma order in the file respects the Lean
  dependencies (checked: L1 < L2 < L3 < L4 < L5; L6 uses L1; L7 uses L1, L4; L8 uses L1, L2, L3; L9 uses L5;
  R10.L2 uses R10.L1; R10.L3 uses R10.L2).
- R10-1 (fixed letter j for the embedding): fixed; j -> ι throughout the statement and proof of R10, and the isometry
  condition is written |ι(α)| = |α|.
- R10-2 (E clashes with the host field; U_i, Y, Y_S, multi-index e overloaded): fixed. The index set is \mathcal E (as in
  R05 (e) of chunk a); the witnesses of the class definition are V_i and the multi-index there is γ; the recalled rules of
  R04 use U and H; the series Y_S of L1 is renamed H_S (statement, proof, and its use in L2); the multi-index in Step 1 of
  L1 is γ.
- R10-3 (roots TraceDual, ThmSFull not stated): fixed. New Remark rem:P7S3b.tracedual: (1) states TraceDual (for a finite
  Galois extension, Σ_v τ(ϑ*_v) τ'(ϑ_v) = [τ = τ'] for a basis and its trace-dual basis) with the two-line matrix proof,
  and explains that Galois conjugates give (Ω3); (2) states that ThmSFull is the weaker variant (K, ι, N, N_0, N_1 fixed
  before c; clause β ~ G_{c,σ(c)} omitted) which follows from the theorem. Lean line `G7.TraceDual`, `G7.ThmSFull`,
  `G7.ThmSFull_of` (STATEMENT-READ; both outside the cone). Not used in any proof.

Rebuild: `python build_section.py .../P7_S3_b.tex --name P7_S3_b`: OK, 16 pages, 0 undefined control sequences,
15 undefined references (other chunks: R01, R03, R04, R05, A.8.3, eq:P7S3a-normN), 0 multiply defined labels,
4 overfull boxes > 10pt (max 13pt).
