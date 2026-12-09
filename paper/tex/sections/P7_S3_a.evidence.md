# Evidence for P7_S3_a (Part VII, Section 3, chunk 1 of 4: units P7.S3.R01 to P7.S3.R05)

Output: `paper/tex/sections/P7_S3_a.tex`. All Lean names are under `Formalism.InvariantFactorPaths.G7` unless written in full.
Marks: PROOF-READ = Lean proof body read and the text follows it; STATEMENT-READ = statement only.

## General decisions (for the editors)

- **Letters.** C.1 letters that occur in the sketches were renamed: power-series variables `x, y` became `X, Y` (`X_e, Y_e`); the index `j` became `l`; multi-index `n` became `alpha`, one-variable degrees `n`/`a` became `N`; the series `f` became `g` or `h` (R02, R03); the unit `epsilon` of R09 became `kappa` (R02); the formal parameter `t(z)` became `\mathsf t(Z)` (sans-serif, since `t` is reserved); Lean's index type `E` became `\mathcal E` (the host field is `E`).
- **Kept from the sketches although C.2 gives the letter another meaning elsewhere** (to keep the four chunks of the section consistent): `K` for the ultrametric field (C.2: `K = Q(sqrt(-d))`; the section says so explicitly and writes `Q(sqrt(-d))` for the quadratic field), `lambda`, `mu` (C.2: lambda-windows, slope), `g_0`, `A`, `A'` (C.2: level prime `g_0`, group `A`). Please decide globally.
- **Local symbols introduced** (all defined where used): `\mathcal O`, `ord`, `\mathcal V`, `\mathcal W`, summable families, `alt`, `Fr`, `lg_p`, `rho_p`, `gamma_p`, `w(i,l)`, `G_tot`, `G_1`, `G_hi`, `\mathcal B` (a ring in the inverse function argument), `\Xi`, `\mathcal G` (Dwork proof).
- `rho_p = 1/(p^2-1)`, `gamma_p = p/(p^2-1)` and `lg_p` are first defined in R02 (Lean `Formalism.GrowthSums.rhoP`, `gamP`, `G7.lgN`); later units of Part VII use them.
- No ledger entries: every step of every proof was reconstructed.

## P7.S3.R01 Rescaling the logarithm (lemma, Origin F, Ready B)

Root check: `G7.LogRescale` (via `Top.logRescale = log_rescale_alt = LogarithmEquivalence.logRescale`) is exactly (a), (b); `G7.LogRescaleUnique` is (c). Agrees with the sketch.

Read:
- PROOF-READ: `LogRescale`, `LogRescaleUnique`, `lamF`, `altF`, `lgF` (definitions); `Top.logRescale`, `log_rescale_alt`, `LogarithmEquivalence.logRescale` (64-line body), `log_rescale_unique`, `LogarithmEquivalence.logRescaleUnique`; helpers in `LogarithmEquivalence`: `subst_lgF_scale`, `coeff_lamF`, `constantCoeff_lamF`, `coeff_one_lamF`, `norm_lamF_sub`, `geom_sum_mul_pred`, `right_inv_eq`, `altR`, `map_altR`, `coeff_altR_pow`, `coeff_altR_of_not`, `constantCoeff_altR`, `altR_add_expand`, `altR_pow`, `subst_altR`, `mem_span_p_iff`, `charP_quot`, `map_mk_eq_zero_iff`, `ballRing`; `coeff_lgF_pow`, `coeff_lgF_ne_zero` (TopsChoicePartA).
- STATEMENT-READ (Mathlib): `PowerSeries.substInvOfIsUnit` and `subst_substInvOfIsUnit_left/right`, `MvPowerSeries.map_iterateFrobenius_expand`.

Route: Lean takes the compositional inverse from Mathlib (`substInvOfIsUnit`); the paper gives the recursive construction in three lines (standard, equivalent). The paper also records that `lambda` has integer coefficients `p^{e_l - l}`, which is the computation of `norm_lamF_sub` / `geom_sum_mul_pred`. The mod-p identification of `mu` follows `right_inv_eq` + `subst_altR` (Frobenius on `O/pO[[X]]`). Uniqueness (c): Lean proves it over any field with `(p:K) != 0`, any `varpi`; the paper states it in the setting and notes the generality.

Deps: none; none added.

## P7.S3.R02 One-variable gain (corollary, Origin F, Ready B, Evidence INF in the blueprint)

Root check / disagreement: the first root `factorialValuationLowerBound` proves only `FactorialLg` (the second inequality of (a)). **No Lean declaration states the corollary (c)**, as the census says. The paper states (a) [`FactorialLg`, `GammaIdentity`], (b) [`PiFactorial`] and (c) [assembled]. The proof of (c) is written for this exposition from R01 (PROOF-READ) and P7.S2.R09 (statement `Formalism.L2.Th1.CM.CM3` read): it is complete, but it is not a formalized statement.

Read:
- PROOF-READ: `factorialValuationLowerBound`, `FactorialLg`, `lgN` (G7 version: digits count), `digits_sum_le_lgN`; `PiFactorial`, `pi_factorial`; `Formalism.GrowthSums.GammaIdentity`, `oddPowerInvSumIdentity`, `gamP`, `rhoP`.
- STATEMENT-READ: `Formalism.L2.Th1.CM.CM3` (statement of P7.S2.R09: exists eps in the maximal unramified extension, |eps| = 1, all coefficients of `uSer g2 g3 (eps * ltLog)` integral), `Formalism.L2.Th1.CM.ltLog` (= `lgF`), `Formalism.L2.Th1.CM.uSer` (= X * wpNum / wpDen, constant term 0), `GlobalTheory.HondaCM3.cm3` (signature only).
- STATEMENT-READ, not used: `G7.StarArith` (lean root of this unit). It is the multi-letter gain arithmetic (tops, `al`, `ls`, `deLoss`); its proof `gainFactorialInequality` (81 lines) was not read. It is also a lean root of P7.S3.R14, where its notation lives, so it was **not stated here and was removed from the Lean line**; the editors should make sure R14 states and proves it.

Results used not in deps: P7.S2.R05 (only to name the series `t(Z)`; earlier in file order). Deps P7.S2.R09 and P7.S3.R01 are used as stated.

## P7.S3.R03 Dwork's lemma and integral exponentials (theorem, Origin C, Ready B)

Root check: `Top.dworkMv : DworkMv` is (a); `ExpIntegral` is (b); `Simeq`, `SimeqRules` is (c). Agrees with the sketch.

Comparison with the published form (W4): the Lean form is more general than the textbook Dwork lemma: K is any ultrametric normed field with |p| = 1/p (not complete), sigma is any ring endomorphism of K with |sigma(c) - c^p| <= 1/p on the unit ball (not assumed an automorphism or continuous), several (finitely many) variables, additive form. Because of this mismatch the full classical proof is printed (it is also the archive's route). **Recommend re-tagging the unit Origin F** (or R); the printed proof does not depend on the citation. RefCheck of the theorem number in the A.8.3 references was not done by me.

Read:
- PROOF-READ: `DworkMv`, `Top.dworkMv`, `dwork_multivariable` (body); in `DworkIntegrality`: `PhiH`, `PhiH_apply`, `PhiH_mvExp`, `frob_congr`, `exp_small`, `norm_fact_bound`, `small_of_exp`, `int_of_frob`, `bd_of_mul`, `constantCoeff_mvExp`, `low_exp_sub`; `ExpIntegral`, `exp_integral`, `Formalism.DworkPowerSeriesWeights.exponential_weight_le`; `Simeq`, `SimeqRules`, `equivalence_rules`, `LogarithmEquivalence.simeqRules` and helpers `integral_iff_lift`, `integral_mul'`, `integral_one'`, `integral_subst'`, `integral_of_mul_eq_one`, `mvExp_zero'`, `constantCoeff_mvExp'`, `subst_mvExp'`, `exp_integral_add`; `mvExp_add` (TopsChoicePartB); `Formalism.DworkPowerSeriesWeights.Integral`, `mvExp` (definitions).
- STATEMENT-READ: `frob_finset` (polynomial case of the Frobenius congruence), `mvExp_natMul`, `Formalism.DworkPowerSeriesWeights.norm_natCast_eq_pow_padicValNat`, `Formalism.IncomingBounds.padicValFactorialBounds`.

Routes: step (v) uses the inverse of the unit F^p in O[[X]] where Lean's `bd_of_mul` argues by induction on degree (equivalent). Step (iii) "<=" follows `small_of_exp` (same identity). Step (vi) follows `int_of_frob` (same decomposition F = F_< + H). (b): Lean specialises a weighted lemma (`exponential_weight_le`, zero weights); the paper writes the specialised estimate directly (same bound v_p(i!) <= (i-1)/(p-1)).
Lean detail kept: in (c) the first four rules hold for any set of variables, substitution needs finitely many variables.

Deps: A.8.3 (cited as context); none added.

## P7.S3.R04 The class C(p,hh) (lemma, Origin F, Ready B)

Root check: `InClass` is the definition; `ClassChange`, `ClassMul`, `ClassSubst`, `ClassExp` are (i)-(iv), proved by `classChange_statement`, `class_multiplication`, `class_substitution`, `class_exponential` (full names resolved: all in `Formalism.InvariantFactorPaths.G7`, file TopsChoicePartB / TopsChoicePartA; `Top.classChange` etc. in FinalS.lean are one-line aliases). Agrees with the sketch.

Read:
- PROOF-READ: `InClass`, `ClassChange`, `ClassMul`, `ClassSubst`, `ClassExp` (definitions); `class_multiplication`, `class_substitution`, `classChange_statement`, `class_exponential` (bodies); `inClass_iff`, `clSum`, `coeff_clSum`, `low_sum`, `low_pow_mul`, `chT`, `chU`, `low_chT`, `low_chU`, `integral_chU`, `sum_triangle`, `term_change`; `coeff_mvExp` (TopsChoicePartA); `pi_factorial`.
- STATEMENT-READ: `Formalism.DworkPowerSeriesWeights.low_subst_of_low`, `Formalism.FG.IntegralSubstitution.integralSubstV`, `integral_mul` (standard facts, quoted in the Conventions).

Disagreements / precision: Lean's `InClass pp hh F` allows an arbitrary element `pp` and arbitrary `hh`; the paper defines C(p,hh) only for pp = p and hh(0) = 0. All four rules assume hh(0) = 0, and of the 22 users of `InClass` in the cone, those whose statements I read (`RescaleCore`, `ThmSCore`, `CyclicPowerClassOfExpEquiv`, `TermBound`, `EntryHyp`, `GaussBK`, `Formalism.MainNotions.FormalGroupSystem.Pf.ea_BrClass`) all have pp = p (the other 15 were not checked), except the transport lemma `EGauss.inClass_map` (InClass pp hh G implies InClass (phi pp) (map phi hh) (map phi G) for a ring map phi), stated for general pp and needed by a later chunk, not here. (`ClassChange` assumes pp != 0 and ||pp|| <= 1; the second hypothesis is unused in its proof.) The paper adds the equivalent summable-series form F = sum p^{-i} hh^i U_i (Lean's `inClass_iff` is its truncated form). Lean's `Y` in `ClassChange` is written `H`.

Results used not in deps: **P7.S3.R02(b)** (`PiFactorial`) in (iv): a genuine Lean edge (`class_exponential` calls `pi_factorial`) missed by the index; R02 precedes R04 in file order.

## P7.S3.R05 The Gaussian prototype (lemma, Origin F, Ready B)

Root check: (a) `OddLogRelation`, (b) `IdentityB`, (c) `FrobExprG`, (d) `ValTable`, (e) `RescaleExact` and `RescaleCore`. **`RescaleExact`/`RescaleCore` are not in the unit's lean_roots** but are part (e) of the sketch and of the census entry C7-R18; they were added to the Lean line. The last clause "for every integral U" is `RescaleCore` + `ClassMul` (no separate Lean statement). (c) is stated exactly as Lean: G_{c',c}(X^p,Y^p) - p G_{c,c'}(X,Y) = p (c' g_0(X) L(Y) - c L(X) g_0(Y)) (constants swapped on the left); the sketch gives no formula.

Read:
- PROOF-READ: `g0F`, `Aser`, `Aser'`, `Gser`, `Gtot`, `hh1`, `frobVar`, `at1` (definitions); `OddLogRelation`, `IdentityB`, `FrobExprG`, `ValTable`, `RescaleExact`, `RescaleCore` (definitions); `g_zero_relation_holds`, `identity_b`, `frobVar_AA_eq`, `frobenius_expression_g`, `valuation_table`, `RescaleExact_of`, `RescaleCore_of`; helpers `AA`, `coeff_AA_of`, `coeff_AA_ne_zero`, `coeff_frobVar_AA_of`, `coeff_frobVar_AA_ne_zero`, `coeff_g0F_of`, `coeff_g0F_ne_zero`, `coeff_product_single_variables`, `leadT`, `leadT_eq`, `wt_AA`, `G1`, `weight_ge_g_one`, `subst_leadT`, `subst_g_series_eq`, `constant_coeff_hh_zero`, `norm_unif`; FinalS one-liners `Top.g_zero_relation`, `Top.identityB`, `Top.frobExprG`, `Top.valTable`, `Top.rescaleExact`, `Top.rescaleCore`.
- STATEMENT-READ: `Formalism.DworkPowerSeriesWeights.substitution_weight_bound` (signature only).

Route: in (e) Lean bounds the coefficients of G1(varpi X, varpi Y) through the weighted substitution lemma (weight 1/(p^2-1) per variable, `norm_unif`); the paper computes each coefficient directly as c or -c' times varpi^{p^{2i}+p^{2l+1}} p^{-(i+l+1)} and applies (d); same estimate. Lean's (d) is real arithmetic for integer p >= 2; the identification with coefficient valuations is `wt_AA`.

Deps: P7.S3.R03 (b) and P7.S3.R04 (ii), (iv) used; none added.

## STATEMENT PASS

Not required (all five units are Ready B). No Lean identifier remains in any printed statement.

## Ledger

None.

## Build

`build_section.py ... --name P7_S3_a`: OK, **10 pages**, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt; 9 undefined references, all to results of other chunks or sections (P7.S2.R05, P7.S2.R09, P7.S3.R08, P7.S3.R10, P7.S4.R03, A.8.3).

## REVIEW RESPONSES

Referee report: `paper/tex/reviews/P7_S3_a.review.md` (0 blockers, 0 majors, 8 minors). Referee's checks: all statements re-checked against the Lean roots (sig/src), the proof bodies `LogarithmEquivalence.logRescale`, `factorialValuationLowerBound`, `pi_factorial`, `oddPowerInvSumIdentity`, `dwork_multivariable` with `DworkIntegrality.frob_congr`, `exp_small`, `small_of_exp`, `int_of_frob`, `exp_integral`, `classChange_statement`, `class_substitution`, `class_multiplication`, `class_exponential`, `RescaleExact_of`, `RescaleCore_of` PROOF-READ; all 69 Lean-line names resolve.

- M1 (R03 origin mark): fixed. `\Origin{C}` changed to `\Origin{F}` (W4: the form used differs from the published lemma and the printed proof follows the formalization); the opening of the proof now says that A.8.3 is the classical source only. **Editors:** the blueprint note of P7.S3.R03 should read Origin F, Mode prove (census estimate for the full proof 3 pp).
- M2 (conventions, characteristic): fixed; the case of characteristic p (p = 0, |p| = 0) is now stated.
- M3 (conventions, letter psi): fixed; the further family in the substitution rule is now phi'.
- M4 (R01(c), "inverse function theorem"): fixed; now "the two-sided inverse of lambda in XK[[X]] given by the inversion in (b) over the ring B = K".
- M5 (R01(b), textbook inversion): fixed; compressed to one sentence (recursion for a right inverse, then P = (P o Q) o Q' = Q'). Statement unchanged.
- M6 (R02(c), description of t): fixed; t = t_{g_2,g_3} of P7.S2.R05(b) for the model, i.e. the formal exponential of the Weierstrass equation of P7.S2.R05 with these (g_2,g_3).
- M7 (R02 Lean line without `StarArith`): no change in the text (justified: `StarArith` is stated and proved with P7.S3.R14 in chunk c). **Editors:** drop `StarArith` from the lean_roots of P7.S3.R02.
- M8 (letters K, lambda, mu, g_0, A, w, sigma with other global meanings; `\Kd` = K): not repaired in this chunk; chunks b to d use the same letters, so this needs a section-wide decision of the editors (P7.S2 uses \mathcal K for an ultrametric field, which would be the natural replacement for K).

Rebuild after repair (`--name P7_S3_a`): OK, 10 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes; 11 undefined references, all to other sections (the two added ones are P7.S2.R05 and A.8.3).
