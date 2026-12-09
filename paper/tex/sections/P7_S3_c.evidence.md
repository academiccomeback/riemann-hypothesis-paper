# Evidence for P7_S3_c (Part VII, Section 3, chunk 3 of 4): units P7.S3.R11, P7.S3.R12, P7.S3.R13, P7.S3.R14

All four units are Origin F. Every statement and every proof step below was checked against the Lean
statement and proof body (PROOF-READ unless marked otherwise). No ledger entries.

## Notation choices (proposal to the editors, rule W6)

Lean / sketch letters that clash with the never-reused letters of C.1 were replaced, inside this chunk only:
matrix sizes `r0, r1` -> `\mathsf r_0, \mathsf r_1`; matrix indices `a, b` -> `v, w`; coefficients `u_s` -> `\mathsf u_s`;
monomial multi-indices `n` -> `\mathsf n`, `m` -> `\mathsf m`; degrees `d^A, d^B, D, E` -> `\mathsf d^A, \mathsf d^B, \mathsf D, \mathsf E`;
coefficients `a^A, a^B` -> `\mathsf a^A, \mathsf a^B`; Hasse shift variables `t_k` -> `\mathsf t_\kappa`; direction index `k` -> `\kappa`;
direction vectors (Lean `b`) -> `\delta_\kappa`; per-direction vectors (Lean `ξ k` in MinorHits) -> `\eta_\kappa`;
top shift (Lean `tpS`) -> `\theta_{s,v,w}`; multinomial index (Lean `k : Φ ⊕ κ ⊕ Fin 2 → ℕ`) -> bold `\mathbf k` with
components `\mathbf k_Z, \mathbf k_Y`; pieces index `j` -> `\iota`; the gain exponent of R14 -> `\mathcal G` (to avoid the Hodge
exponent Δ); top letters TT -> `\Top`; truncated series hh_T (Lean `hhT`). Index sets of R12: `\mathcal I^A_E`, `\mathcal I^B_E`
(Lean `PhiI`, `KapI`; Φ avoided because `\Pl`=Φ). The sketches' `Λ`, `al_s`, `ls_s`, `hh_S`, `γ_p`, `ρ_p`, `lg` are kept.
The writers of R10 (which defines hh_S) and R15-R17 (which use R11-R14) should align on these.

## P7.S3.R11 (Jet pairing, directional Hasse derivatives, minors), Ready C

STATEMENT PASS. Unfolded: `jetPair P F = Σ_{κ ∈ supp P} coeff κ P · mfact κ · coeff κ F`, `mfact κ = ∏ κ_i!`;
`JetPairLin` (linear substitution, with `linP`, `linP'`); `linS c = Σ_x c_x X_x`; `shiftPoly b Q = Q(X + Σ_k t_k b_k)` in
`MvPolynomial κ (MvPolynomial ι K)`; `hasseDir b β Q = coeff_β (shiftPoly b Q)`; `colDir s ξ b` = vector with ξ_a at (s,a,b);
`minorAt s T I = det(Σ_a T_{i a} X_{(s,a,I c)})`. No Lean identifier remains in the printed statement.
Printed parts: (a) definition and the two derivative identities (helper lemmas `jetPair_mul_X`, `jetPair_X_mul`); (b) JetPairLin;
(c) JetPairingHasseIdentity; (d) HasseDerivIntegralHomogeneous + HasseDegree; (e) HasseDerivProdVanish; (f1) MinorHits;
(f2) HitsCapPos and HitsColumnsPos; (f3) MinorProdDegree.

Declarations read:
- `Formalism.DworkPowerSeriesWeights.jet_pair_linearity` (first root, proof of `JetPairLin`): PROOF-READ. Lean route: reduce to
  monomial F via `coeff_subst`, then `jetPair_poly` (induction on P with `jetPair_mul_X`, `pderiv_aeval_linP`). Printed route: same
  induction on P for polynomial G; for general F I truncate F at degree deg P instead of expanding into monomials (equivalent; noted).
- `JetPairLin`, `jetPair`, `mfact`, `linP`, `linP'`, `jetPair_poly`, `jetPair_mul_X`, `jetPair_eq_sum`, `jetPair_C_left`: PROOF-READ/STATEMENT-READ (defs).
- `G7.JetPairingHasseIdentity` (statement), `G7.Top.e_one_identity`, `G7.e_one_identity_of` (induction on β via `finsupp_step_induction`,
  `jetPair_linS_mul`, `hasseDir_dirD`, `shiftPoly_dirD`, `jetPair_X_mul`): PROOF-READ.
- `G7.HasseDerivIntegralHomogeneous`, `G7.Top.e_one_integral`, `G7.e_one_integral_of` (`shiftPoly_mem_biInt`, `biHom_shiftPoly`): PROOF-READ.
- `G7.HasseDegree`, `G7.Top.hasseDegree`, `G7.hasseDerivSupport` (`BiLe` calculus): PROOF-READ.
- `G7.HasseDerivProdVanish`, `G7.Top.e_one_vanish`, `G7.e_one_vanish_of` (induction on C, `hasseDir_mul`): PROOF-READ. Printed via "S-degree" (same content).
- `G7.MinorHits`, `G7.Top.minorHits`, `G7.minor_hits`, `G7.hits_col` (`degLE_minor_col`, non-injective I gives det 0),
  `G7.hits_row` (`degLE_minor_row`, `degLE_det_rankOne`: row operations on a rank-one perturbation): PROOF-READ. Printed Claims 1, 2 follow these.
- `G7.HitsCapPos`, `G7.Top.hitsCapPos`, `G7.HitsCapPos_of`; `G7.HitsColumnsPos`, `G7.Top.hitsColumnsPos`, `G7.HitsColumnsPos_of`: PROOF-READ.
- `G7.MinorProdDegree`, `G7.Top.minorProdDegree`, `G7.minorProdBlockDegree` (`minorAt_posWt`, weighted homogeneity): PROOF-READ.
- Census audit_C7#C7-R21: read; consistent.

Disagreements sketch vs Lean: the sketch writes `⟨∏L_k^{β_k}G, Q⟩`; Lean has the polynomial first: `jetPair Q (∏ linS^β · G) = β! jetPair (hasseDir β Q) G`.
Printed as in Lean. The Lean `MinorHits` allows an arbitrary type of letters; printed with a finite set (all uses are Z/2ν).
Results used not in deps: none (deps empty; only Mathlib-level facts: Leibniz expansion, multinomial theorem, chain rule).

## P7.S3.R12 (Decomposition of hh_S along top directions), Ready B

Declarations read:
- `G7.decomposition_of_hh` (first root): PROOF-READ (whole proof, EDecomp.lean 498-547).
- `G7.HhDecomp` (statement), `G7.Top.hhDecomp`, `G7.zSub`, `G7.aAof`, `G7.dAof`, `G7.aBof`, `G7.dBof`, `G7.bBof`, `G7.pairFirst`,
  `G7.pairSecond`, `G7.hhS`, `G7.sPos`, `G7.ZV`, `G7.TpV`, `G7.PhiI`, `G7.KapI`, `G7.topMonoS`, `G7.lowLin`, `G7.lowDeg`: STATEMENT-READ (defs, unfolded).
- Helpers, PROOF-READ: `EDec.sT`, `EDec.hhT`, `EDec.low_sPos_sub`, `EDec.low_pow_sub`, `EDec.low_hh_sub`, `low_subst_of_low`,
  `EDec.subst_sT`, `EDec.subst_hhT`, `EDec.cg_frob_add_pow`, `EDec.cg_first` (uses p odd), `EDec.cg_second`, `EDec.exists_of_cg`,
  `TwoS.Cg`, `TwoS.cg_frob_add`, `TwoS.cg_frob_sum`, `TwoS.cg_mul`, `TwoS.cg_pow`, `EDec.Zs1/Ts1/Zs2/Ts2/Zs2'`, `EDec.split_lin`,
  `EDec.sort_prod`, `EDec.A_term`, `EDec.A_eq`, `EDec.lowLin_bBof`, `EDec.B_term`, `EDec.B_eq` (reindexing s = s'+2i),
  `EDec.low_order_first_sum`, `EDec.low_order_second_sum_variant`, `EDec.integral_*`.
- Census audit_C7#C7-R22: read; consistent.

Printed proof follows Lean step by step (truncation at E, Frobenius congruences mod p, sorting, A and B terms).
Sketch vs Lean: the sketch's `ℓ_κ a linear form at the letter k+2i+1` is made explicit: `ℓ_κ = Σ_v ξ_s(v)^{p^{2i+1}} z_{s+2i+1,v,w}`
for κ=(s,i,w); a^A, a^B are printed explicitly (sketch only says "a^A=0 unless both letters are tops"). The Lean statement has no
"|ξ| ≤ 1 ⇒ |a|,|δ| ≤ 1" clause; I added it as a last sentence (immediate; used by R13/R14, where Lean proves it inline in `EntryStar_of`).
hh_S is recalled from P7.S3.R10 (not in deps; used only to identify the series, which is defined in the statement).

## P7.S3.R13 (Term bound), Ready B

Declarations read:
- `G7.TermBound_of` (first root): PROOF-READ. `G7.TermBound` (statement), `G7.Top.termBound`: STATEMENT-READ/PROOF-READ.
- `G7.ETerm.term_bound`: PROOF-READ. Helpers PROOF-READ: `ETerm.jn`, `ETerm.jetPair_topLow`, `ETerm.support_topLow`, `ETerm.hasseDir_topLow`,
  `ETerm.shiftPoly_topMonoP`, `ETerm.shiftPoly_lowPoly`, `ETerm.lin_s_extend_zero`, `ETerm.Agree`, `ETerm.agree_mul/pow`,
  `ETerm.piece`, `ETerm.sum_piece`, `ETerm.prod_piece`, `ETerm.dTot`, `ETerm.cTot`, `ETerm.fact_dvd`, `ETerm.closure_sum`,
  `ETerm.lowGe_mul/pow`, `ETerm.valid`, `ETerm.bnd`; `G7.InClass` (def), `Formalism.DworkPowerSeriesWeights.Integral` (def).
- Census audit_C7#C7-R23: read; consistent.

Sketch vs Lean: the Lean statement carries the hypothesis `constantCoeff h = 0`, which the proof never uses (bound as `_`); the
printed lemma omits it (a stronger statement). Lean states homogeneity as `Q.IsHomogeneous dQ` with `|e| + dQ = D`; printed as
"homogeneous of degree D − |e| ≥ 0" (equivalent). All other clauses match the sketch.
Results used: R04 (definition of the class; in deps), R11 (c), (d) (in deps).

## P7.S3.R14 (Jet valuation in the Gaussian class), Ready C

STATEMENT PASS. Unfolded `EntryHyp` (p prime, 2<p, |p|=1/p, |u_s|≤1, `InClass p (hhS p u) F`, |ξ|≤1, |T_c|≤1, e vanishes off TT),
`entryOp = (∏_x topForm ξ x ^ e x) · lowOp`, `topForm ξ (s,b) = Σ_a ξ_s(a) X_{(s,a,b)}`, `lowOp = ∏_c minorAt (sf c) (T c) (I c)`,
`alN e s = Σ_b e(s,b)`, `lsN l sf s = Σ_{c: sf c = s} l c`, `deLoss = Σ_s (r1 lgN(al s) + r0 r1 lgN(ls s)) + Σ_{s∈TT} lgN(al s)^2`,
`lgN p x = 0 if x=0 else Nat.log p x + 1`, `gamP p = p/(p^2−1)`, `rhoP p = 1/(p^2−1)`, `hasseDir (bBof p ξ) β lowOp`, `dAof`, `dBof`,
`pairFirst`, `pairSecond`. The conclusion `‖jetPair entryOp F‖ ≤ p^{−(…)}` is printed as `|⟨Q,F⟩| ≤ p^{−𝒢}`. No Lean identifier
remains in the printed statement.

Declarations read:
- `G7.Top.entryStar` (first root; = `EntryStar_of termBound hhDecomp classSubst jet_pair_linearity starArith hasseDegree minorProdDegree`): PROOF-READ.
- `G7.EntryStar` (statement), `G7.EntryHyp`, `G7.entryOp`, `G7.topForm`, `G7.lowOp`, `G7.alN`, `G7.lsN`, `G7.capN`, `G7.deLoss`, `G7.lgN`,
  `GrowthSums.gamP`, `GrowthSums.rhoP`: STATEMENT-READ (defs).
- `G7.EntryStar_of`: PROOF-READ (E := D+1 with D = |e| + Σ ls; R12, ClassSubst, JetPairLin with `StarEntryOperators.Amat`, R13, HasseDegree, MinorProdDegree, star_norm).
- `G7.StarEntryOperators.lowOp_int`, `lowOp_deg`, `lowOp_hom`, `Amat`, `zSub_eq`, `img_inr`, `img_inl`, `aeval_entry`, `cc_zSub`, `cc_hhS`,
  `int_zSub`, `norm_nat`, `norm_prod_fact`, `norm_le_of_dvd`, `star_norm`: PROOF-READ.
- `G7.StarArith` (statement), `G7.Top.starArith`, `G7.gainFactorialInequality`: PROOF-READ; helpers `G7.sum_factorial_ge`, `G7.sum_lgN_le`,
  `G7.lgN_mono`, `G7.factorialValuationLowerBound` (= `FactorialLg`, Legendre), `G7.digits_sum_le_lgN`, `GrowthSums.oddPowerInvSumIdentity`: PROOF-READ/STATEMENT-READ.
- `G7.ClassSubst` (statement), `G7.Top.classSubst`, `G7.class_substitution`: STATEMENT-READ (proof belongs to R04).
- `Formalism.DworkPowerSeriesWeights.JetPairLin`, `G7.HhDecomp`, `G7.HasseDegree`: statements of R11/R12 (above).
- Census audit_C7#C7-R24: read; consistent.

Disagreements / root issues:
- Lean root `Formalism.FourierDecayAlt.LE.TermBound` listed in `lean_roots` is an UNRELATED declaration (a bound in the Hermitian-curvature
  formalism, `Formalism/HermitianCurvature/StatementLE.lean`); it was picked up by name. The term bound used here is
  `Formalism.InvariantFactorPaths.G7.TermBound` (unit P7.S3.R13). Not printed in the Lean line.
- The `StarArith` inequality (also a root of P7.S3.R02) is not cited as a numbered result: its proof (Lean `gainFactorialInequality`) is
  reproduced inside Step 4 of the proof of R14, citing P7.S3.R02 only for the bound v_p(N!) ≥ N/(p−1) − lg_p(N) (Lean `FactorialLg`), with
  the Legendre one-line justification. In Lean, `star_norm` applies `StarArith` with i(s,e') = Σ_b β(s,e',b); printed identically (β_{s,i}).
- The printed statement adds the interpretation ⟨Q,F⟩ = (Q(∂)F)(0) (char K = 0, shown in the Conventions); Lean states it for `jetPair`.
- Sketch lists "∃ E"; the proof takes E = |e| + Σ_s ls_s + 1 (as Lean); statement keeps the existential (as Lean).
Results used not in deps: none beyond deps (R02, R04, R11, R12, R13); R10 only for the name of hh_S (via R12).

## Ledger
None.

## Build
`build_section.py` on P7_S3_c.tex: OK, pages=13, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt;
6 undefined references, all to other chunks (res:P7.S3.R02, res:P7.S3.R04, res:P7.S3.R10).

## REVIEW RESPONSES
(Referee report: paper/tex/reviews/P7_S3_c.review.md. Fixed by the referee. Every changed statement and proof was re-checked against the Lean statements cited there.)
1. R11(a), "char 0" restriction: fixed. The identity ⟨P,F⟩ = (P(∂)F)(0) is now stated for every K; the proof shows (∂^n X^m)(0) = n! δ_{mn} with integer coefficients, and R14 now cites R11(a) directly (no characteristic detour).
2. R11(e), "S-degrees add": fixed. The text now says the S-degree of a product is at most the sum of the S-degrees.
3. R11(f2), s_0 clashes with C.4 level 4: fixed. Renamed s_* in the statement and the proof.
4. σ_{s,v,w} clashes with global σ (C.2) and with the Frobenius σ of R03/R10: fixed. Now ς_{s,v,w} (\varsigma), as in R15 (chunk d). Cross-chunk choices are left to the editors: u_s/υ_s/c_s, r_0,r_1/N_0,N_1, [N] = {1..N}/{0..N−1}, Γ_c/T_c, δ_κ/b_κ, θ (top shift here, matrix index in R10).
5. R13, dropped hypothesis h(0)=0 (Lean `constantCoeff h = 0`): fixed. Restored, because R04 defines the class only for hh(0)=0. R14 Step 1 now records that hh_S^♮ has no constant term, and Step 2 cites this when applying R13.
6. R14 Step 4, Legendre re-derivation: fixed. Cut; the bound v_p(N!) ≥ N/(p−1) − lg_p(N) is cited as R02(a).
7. R14 statement, "hh_S is the series of R12": fixed. It now reads "the series defined before R12".
8. Conventions paragraph, duplication of the section conventions and the slip in the char argument (ℓ = p forgotten): fixed. The paragraph now refers to the section conventions of P7_S3_a (characteristic 0, eq:P7S3a-normN, integrality, ≡ mod p, ord, substitution) and keeps only the new notation (multi-indices, supp, order, lg_p, γ_p, ρ_p, C(p,hh) for hh(0)=0, [N]). The note "where a statement says only 'let K be a field', no absolute value is assumed" was added.
9. Printed sentence "Rule W10's budget lines do not apply in Part VII.": fixed, deleted from the paper. Note for the editors: W10's budget lines do not apply to Part VII (family-free p-adic calculus).
Rebuild with `build_section.py ... --name P7_S3_c`: OK, 13 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes; 7 undefined references, all to other chunks (R02, R04, R10, and eq:P7S3a-normN of P7_S3_a).
