# Referee report: P2_S2_a.tex (units P2.S2.R01 to P2.S2.R16)

Referee for chunk P2_S2_a (chunk 1 of 3 of P2.S2). I did not write this file. Every printed statement was compared with the Lean statement (`rhq.py sig/src`), and every proof with the Lean proof body where the unit follows the formalization (F) or with the cited theorem in the form quoted (C, R). I redid every computation of the printed proofs. Evidence marks below are mine.

**Overall verdict:** no blocker, one major, minor findings otherwise.
- All 12 units are present in file order (R01, R02, R03, R11, R08, R05, R07, R12, R13, R14, R15, R16). Each is labelled `res:<id>`, carries the blueprint origin mark (C, C, F, R, R, R, R, R, R, R, R, F) and has a `\Lean` line with every `lean_roots` entry. The Lean lines also list the unfolded definitions.
- Every printed statement agrees with Lean, or is a stronger form that the proof establishes: one constant where Lean has several existentials; the order of vanishing where Lean has a weight m ≥ 1; integers where Lean has naturals. The Lean totality conventions are made explicit: s = 1 for principal characters, Mathlib's ζ(1), and the finsums.
- No ledger entries are filed, and none are needed: every step is either written out or rests on a cited Appendix A theorem.
- The one major is R15. Its proof stands or falls with a quoted-from-memory form (G) of Gallagher's Theorem 7 that includes the Deuring–Heilbronn factor. The formal route is available and is not used.

**Build:** `build_section.py ... --name P2_S2_a_ref`: OK, 20 pages, 0 undefined control sequences, 0 multiply defined labels. There are 20 undefined references, all expected: Appendix A entries A.1.1, A.1.2 and A.2.1 to A.2.7, and the Part I results P1.S1.R02, P1.S1.R04 and P1.S2.R01. There are 20 overfull boxes over 10pt (max 110pt). All of them are in the `\Lean{...}` lines except one of 3.6pt at body line 286 to 287 (the display in R12 (c), Case η(M) < η*).

**Cross-chunk use (density context):** later sections cite only R01, R11, R14, R15 and R16 (P2_S3_a, P2_S3_b). R03 and R05 are cited by no printed proof. R07 and R08 (a) feed only R12 (c). R12 is cited by no printed proof: R15 uses only the definitions of e(M) and η(M) from R12 (c).

---

## P2.S2.R01 (theorem, Origin C): verdict MINOR

Evidence:
- STATEMENT-READ `Formalism.ZeroFreeDirichlet.ZFRDirichlet`, `InRegion` (closed region `1 - c/log(q(|Im s|+2)) ≤ Re s`) and `IsLZero` (`(χ ≠ 1 ∨ s ≠ 1) ∧ L = 0`). The conclusion reads: χ² = 1, χ ≠ 1, Im s = 0, L' ≠ 0, and the pair is unique among all characters mod q. Printed (a) matches.
- PROOF-READ `page_across` (30 lines): c0 = c/3, lift to modulus M1·M2 ≤ Z², uniqueness from ZFR. Printed (b) follows it. Lean quantifies over natural n coprime to M1M2. The printed "every integer l" is equivalent, since the induced characters agree on units.
- STATEMENT-READ `exists_dirichletLFunction_zero_gap_near_one` (= (c)), `GlobalTheory.ExceptionalPair.main` and `GlobalTheory.Lin.IsExc` (= (d); `IsExc` uses `L(χ.primitiveCharacter, β) = 0`, matching the printed `L(β,χ*) = 0`), and `ZeroFreePrincipal.zero_free`, `ZeroFreeComplex.zero_free_region`, `RealZeroNearOne.main` (= the "In particular" sentence of (a)).
- I redid the reductions (a) to (d) from (LP) and (EZ): log(2q) ≤ 3 log Z, c_g = min(c_*, c_EZ), q^{3/2} ≥ log 3q, c_e = min(c_*/2, 1/8), c = min(c_*, c1, c_g/2) and log 3M ≤ 2 log M. All correct.

Findings:
1. (minor, W4) The Lean forms differ from the published ones (imprimitive characters, closed region, a weakened (d)(ii)), and the printed proof is a reduction. By W4 the unit is then origin R, not C. Fix: relabel `\Origin{R}` and list the unit in Appendix B.2. The remark already says this in substance.
2. (minor, W3) In (b), the factorisation of L(s,χ_i') in terms of L(s,χ_i), with χ_i imprimitive, is not the statement of P1.S1.R04, which factorises through χ* only. Fix: say "β_i > 0 is a zero of L(s,χ_i*) by (F0), and χ_i* also induces χ_i', so β_i is a zero of L(s,χ_i') by (F0)".
3. (minor, W3) (F0) in the conventions paragraph should cite P1.S1.R03 (Euler factors do not vanish for Re s > 0), not only the vanishing locus of the factors.
4. (minor, W6/C.1) The letter q is used for a modulus, but q is fixed (auxiliary primes q ≡ 3 mod 8). Fix: use N or N' as in R13 and R14. The same applies throughout the chunk; see the W6 item under R13.

## P2.S2.R02 (theorem, Origin C): verdict MINOR

Evidence: STATEMENT-READ `SiegelLower` (∀ε ∃c ∀q ∀χ real non-principal mod q, imprimitive included: c q^{-ε} ≤ ‖L(1,χ)‖) and `ExcBound` (every real β with L(β,χ) = 0, β ≤ 0 included, satisfies β ≤ 1 − c q^{-ε}). The proof terms `siegelLower` and `excBound` only list archive lemmas. Printed (a) and (b) match, with one c(ε) where Lean has two existentials (a stronger statement, and it is proved). I redid the reduction: |L(1,χ)| ≥ C(ε/2) q*^{-ε/2} φ(q)/q; the case β ≤ 0 uses c(ε) ≤ 1; and q*^{-ε} ≥ q^{-ε}. All correct. The remark that (b) is used here with ε = 1 only is accurate (R15, R16).

Findings:
1. (minor, W4) Relabel the unit to origin R, for the same reason as R01.1.
2. (minor, W3) "φ(q) ≥ c'(ε) q^{1−ε} (Hardy and Wright, Theorem 327)" is not an Appendix A entry. Fix: add it to Appendix A (group A.1), or prove it in two lines.
3. (minor, W6) ε has a fixed meaning (C.1). Fix: state Siegel's theorem with δ.

## P2.S2.R03 (lemma, Origin F): verdict MINOR

Evidence: PROOF-READ `GlobalTheory.exists_prod_abs_sub_ge_on_segment` (42 lines). The printed proof follows it exactly: N = 0 handled separately; the polynomial ∏(eτ + (a+δ/2−x_i)/m) with m = δ/(2e); its leading coefficient is e^N; the bound |P| < 1 on [−1,1]; then `Polynomial.Chebyshev.leadingCoeff_le_of_forall_abs_le_one`, giving e^N ≤ 2^{N−1} < e^N. The statement matches, with letters renamed to respect C.1.

Findings:
1. (minor, W3) Chebyshev's leading-coefficient bound (cited as Rivlin, Thm 2.1, theorem number unverified) is not an Appendix A entry. Fix: add an Appendix A entry, or give the Lagrange-interpolation proof at the Chebyshev nodes (four lines).
2. (minor, density, editorial) The only Lean user is `GlobalTheory.PowerSumSecond.core`, inside the archive's own proof of Turán's theorem, which the paper does not reproduce (see the note after R05). So R03 is used by no printed proof. Either keep it, as the blueprint requires, with a one-line note that it is printed for completeness, or have the editors demote it.

## P2.S2.R11 (theorem, Origin R): verdict MINOR

Evidence:
- STATEMENT-READ `ZeroDensityBox`: a Σ-type set of primitive characters of modulus N+1 ≤ Q, each with a zero with Re > 1 − 1/400 and |Im| ≤ Q; conclusion card ≤ C Q^{1/4}. Also STATEMENT-READ `ZeroFreeBox`.
- PROOF-READ `QH.count_bad` (9 lines) and `QH.count_bad_core` (42 lines): C replaced by max(C,0); injectivity of q ↦ (fq, ψ) from q prime, q > F ≥ f' ≥ 1 (with f ≥ 1 forced by `NeZero (f*q)`). Printed (b) follows it.
- STATEMENT-READ the assembly `ZD.zero_density_box` and the definitions in `CountZDefs.lean`: `pY Q = ⌈Q⌉^4`, `MollId`, `Detect`, `BlockCount`, `DivisorBound`. The remark on the formal route is therefore STATEMENT-READ, not merely inferred from the census.
- I redid (a) from (Mont) with Q' = T = Q and σ0 = 1 − 1/400: |S| ≤ C_M Q^{9/400}(2 log Q)^{B_M}, and log Q ≤ (400B_M/91) Q^{91/(400B_M)}. This gives C = C_M(800B_M/91)^{B_M}. The threshold A' < 100/3 is also correct.

Findings:
1. (minor, exposition) The sentence "the published exponent, 3(1−σ)/(2−σ) or 2(1−σ)/σ according to the version" hedges on the cited statement. After RefCheck, quote the exact form and range of Montgomery, Topics, Thm 12.2 once.
2. (minor, W6) f is a fixed letter (f = 2n). Fix: use h, or N', for the cofactor in (b).

## P2.S2.R08 (theorem, Origin R): verdict MINOR

Evidence:
- STATEMENT-READ `LogDensityM`: ∃A B C (unsigned) ∀M ≥ 3, T ≥ 2, σ ≥ 1/2, finite S of pairs with `IsLZero`, Re ≥ σ, |Im| ≤ T, 1-separated per character; conclusion |S| ≤ C(MT)^{A(1−σ)} log^B(MT). Printed (a) matches, with signs added and proved.
- STATEMENT-READ `GlobalTheory.Lin.LogFree.zero_density` with `zerosBox` (σ ≤ Re < 1, |Im| ≤ T) and `ord` (= `analyticOrderNatAt`). Printed (b) matches.
- STATEMENT-READ `principal_height`, `mertens_first_vonMangoldt`, `count_param` and `GlobalTheory.Lin.LogFree.count_le`. The root disagreement reported by the writer is confirmed: the bare `count_le` of the blueprint resolves to an unrelated private lemma in `PCuspFrob.lean`.
- I redid (a): ⌈T⌉ + 1 ≤ 2T; M(T+2) ≤ (MT)²; 10(1−σ) > 2 for σ < 4/5. This gives A_d = 10, B_d = max(B_M, 1), C_d = max(C_M, 4C_W). For (b), Q = max(q,T) ≤ qT. All correct.

Findings:
1. (minor, missing condition on a constant) (b) takes η = η_G, with nothing said about its size. If η_G ≥ 1, the range 1 − η ≤ σ contains σ ≤ 0. There (sum), which needs σ > 0, fails, and the printed left side is infinite for imprimitive χ (trivial zeros on Re s = 0). The Lean finsum is 0 there, so Lean is not affected. Fix: put η = min(η_G, 1/2).
2. (minor, blueprint) Confirm to the editors that the root `count_le` must read `GlobalTheory.Lin.LogFree.count_le`. Also, deps R01 and R11 are not used by this reduction, and A.2.6 (W) is used but not listed.

## P2.S2.R05 (theorem, Origin R): verdict MINOR

Evidence: STATEMENT-READ and PROOF-READ `DHTuran2`, `turan_power_sum_bound` (C = 1600, A = 1 from `T2.turan2Main`), `GlobalTheory.T.turan_second_main_theorem_power_sums_unit_coefficients` and `GlobalTheory.powerSum_second_main` (27 lines: C = 16e²; the case z_{i1} = 0; normalisation by an element of largest modulus; the result follows from `core`). Printed (a) and (b) match. In (a), "max |z_i| = 1" is exactly the two Lean hypotheses; in (b), N ≥ 1 is forced in Lean by i0 : Fin N. I redid the reduction from Sós–Turán with b_i = 1: 8e < 1600, 2 ≥ 1, 8e ≤ 16e², |z_{i0}| ≤ R. Correct.

Findings:
1. (minor, W6) b_i in the quoted Sós–Turán theorem reuses the fixed letter b. Fix: write w_i or β_i.
2. (minor, density, editorial) Both forms are used by no printed proof; the closing note says so. As for R03, this is a blueprint decision.

## P2.S2.R07 (theorem, Origin R): verdict MINOR

Evidence: STATEMENT-READ `DeuringHeilbronnMB`: c0, c1, c2 > 0 and B ∈ ℕ; M ≥ 3, T ≥ 2; χ1 real non-principal with L(χ1,β1) = 0 and 1 − c1/log(MT) < β1 < 1; `IsLZero χ ρ`, Re ρ ≥ 1 − c0, |Im ρ| ≤ T, (χ,ρ) ≠ (χ1,β1). Printed (a) matches. STATEMENT-READ `GlobalTheory.Lin.Repulsion.repulsion` (= printed (b); the case condition is `χ ≠ χ1 ∨ ρ ≠ β ∨ 2 ≤ ord χ1 β`, and L ≥ log(q(|Im ρ|+2))). I redid the monotonicity lemma (g decreasing, the case f(L) ≤ 0 trivial) and (a): c0 = 1/2, c1 = c2 = c_DH/2, B = 1, β1 > 1/2, L0 ≤ log(2MT) ≤ 2 log(MT) for T ≥ 2 and MT ≥ 6. Correct, given (DH).

Findings:
1. (minor, RefCheck) (DH) is quoted for every real zero β1 ∈ [1/2,1), and in terms of the local L0 = log(q(|γ|+2)). Published forms (Bombieri; Iwaniec–Kowalski) often assume β1 exceptional (β1 > 1 − c'/log q) and use L = log(qT). If so, add the reduction. Shrink c_DH ≤ c'. If (1 − β1) L0 ≥ c_DH, the right side is ≤ 0 and there is nothing to prove. Otherwise β1 > 1 − c_DH/L0 ≥ 1 − c'/log q, and the published form applies.
2. (minor, notation) In (DH) the letter β denotes Re ρ, but in (b) it denotes the exceptional zero. Fix: write ρ = β' + iγ in (DH).

## P2.S2.R12 (proposition, Origin R): verdict MINOR

Evidence:
- STATEMENT-READ `ExplicitS` (∃ Z, m, K, with m ≥ 1 and m = 1 where L' ≠ 0), `SharpenS`, `ZeroSumOfB` (= LogDensityM → DeuringHeilbronnMB → ZeroSum), `ZeroSum`, `eOf`, `etaOf`, `excW`, `IsExcPair`, `cZ` (= min(choose zFRDirichlet, 1/20)), `Schi` and `psiChi`. Printed (a), (b) and (c) match. The printed (a) fixes m = order of vanishing, which is one admissible m, so (a) implies the Lean statement.
- Partly PROOF-READ `smoothed_explicit_formula`. It chooses σ1 and T' by gap conditions (`ex_choose`) and takes Z = {σ1 < Re, |Im| < T'}, as the printed proof does; its constant C includes the window constant C4.
- PROOF-READ `differenced_explicit_formula`: c = y(1+δ)/δ ≤ 3y/(2δ), zero term ≤ 2δy·y^{Re ρ−1}.
- Partly PROOF-READ `zero_sum_bound_lossy`: κ = min(c0, 1/20), η0 = min(cZ/2, c1/(A1+2)), c = cZ/(4(A1+2)). The printed (c) has the same structure.
- I redid all of (a): the counts n1, n2; g1, g2; the three contour integrals; the residue y(log y − 1) + a_χ y; the final C. I redid (b): T_ρ, 0 ≤ c_δℓ − y ≤ δy, |T_ρ| ≤ 2.75 δy y^{Re ρ−1}. I redid (c): Steps 1 to 4, both cases, w ≥ 1 and b0^w ≤ b0. All correct.

Findings:
1. (minor, constant) In (a), the window bound of Z is (W) with constant C_W, but the final C = max(3, …) does not include C_W. Fix: C = max(3, C_W, …), as Lean's max includes C4.
2. (minor, density/structure) R12 (about 2.5 pages, with full textbook derivations of (a) by the contour method and of (c) by Gallagher's argument) is used by no printed proof. R15 uses only the definitions of e(M) and η(M). Fix, preferred: route R15 through R12, as the formalization does (see R15.1); this both uses R12 and removes R15's dependence on (G). Otherwise, condense (a) to a reduction to a published smoothed explicit formula.
3. (minor, accuracy of the remark) "(b) and (c) are stated as implications between named statements" is accurate only for (c) (`ZeroSumOfB`). `SharpenS` is a self-contained statement proved directly. Fix the sentence.

## P2.S2.R13 (proposition, Origin R): verdict MINOR

Evidence:
- STATEMENT-READ `PI.ExplicitFormula` and `ExplicitFormulaWith` (primitive χ; 2 ≤ T ≤ u; `ZerosBelow` = 0 < Re < 1, |Im| < T; zeros counted with `analyticOrderNatAt`; error C(u log²(NuT)/T + log(Nu) + Σ_{|γ|<1} ord/|ρ|)), and `PI.psi0`.
- STATEMENT-READ `PI.ZerosWindow`, `ZerosWindowWith` and `ZerosNear`.
- STATEMENT-READ `GlobalTheory.ExplicitFormulaRight.explicit_formula_right` (all χ mod q; `zerosBox χ (1/2) T`; bound C(u/T + √u q³) log²(quT)).
- STATEMENT-READ `GlobalTheory.T.norm_psi0_add_zsum_le` (closed |Im| ≤ T on the left, and also |Im| ≤ 1 in the last term). The printed variant keeps |γ| < 1 on the right. It is therefore stronger, and the proof (the zeros on |γ| = T cost ≤ u/T each) gives it.
- I redid (a): |r_χ| ≤ log x + |b(χ)| + 2, and C ≥ C_E + 2 + 3/log 2 suffices. I redid (c): ω(q) ≤ 2 log q; 4(1 + log T) ≤ 10 log(qT) for T ≥ 2; β ≥ c_g/(q² log 3q) for |γ| < 1 from R01 (c) and the functional equation; the final collection. All correct.

Findings:
1. (minor, W3) Davenport's explicit formula (ch. 17, 19) is for the normalised ψ0(x) (mean value at prime powers), while the display uses ψ(x,χ) = Σ_{l ≤ x}. The difference is ≤ ½ log x and is absorbed in the log x term, but this must be said.
2. (minor, notation) In the proof, C_E denotes Davenport's error constant. R14 then uses "C_E" for the constant C of this proposition. Fix: rename one of them (for example C_D for Davenport's).
3. (minor, W6/C.1, whole chunk) Fixed letters of C.1 are reused: q (moduli: R01, R02, R08 (b), R13 (c)); b (residue class in R15; b_i in R05); f (R11 (b)); u (R13, R14); t (R15 Step 2); k (R13 (c), R14 Step 3); x (Davenport's formula here); r and a (r_χ, and a_χ in R12 (a)); n (n1, n2 in R12 (a)); ε (R02). Fix: rename, for example q → N, b → l0, f → h, u → y, t → v, k → l, x → y, r_χ → \mathcal E_χ, a_χ → α_χ, n_i → N_i, ε → δ in R02.

## P2.S2.R14 (proposition, Origin R): verdict MINOR

Evidence: PROOF-READ `QH.psi_thin` (assembly, 38 lines). Its constants are C = C7(5 + C2) + C2 with C2 = 6C(3/(c/3) + 4) and c = min(c/3, 1). It uses `pt_zero_free`, `pt_zero_symm` (1 − ρ is a zero of L(·, χ⁻¹)) and `pt_zero_sum`. STATEMENT-READ `QH.NoExc`, `pt_core` and `pt_zero_sum`. The printed statement matches. I redid Steps 1 to 4: λ + log 5 ≤ 3λ; 2C_E(λ + log(T+2)) ≤ 6C_E(λ + log T) for T ≥ 1; T + 3 ≤ e²T; cv/(λ+w) ≤ w; uΦ ≥ 1; the final constant C_E(5 + C2) + C2. All correct.

Findings:
1. (minor, W4) The printed proof is not a reduction to a cited theorem. It follows the formal proof from R01 (a) and R13, step for step. Fix: relabel as origin F, or keep R and say in a remark that the proof follows the formalization.
2. (minor) The C_E naming clash with R13 (see R13.2).

## P2.S2.R15 (theorem, Origin R): verdict MAJOR

Evidence:
- STATEMENT-READ `PNTAPRelW`, `mainAP` (uses Re χ1(b), equal to χ1(b) here), `piAP`, `liX` (the oriented interval integral from 2), `IsExcPair`, `PsiRel` and `mainPsi`. The printed statement matches; Lean's b ∈ ℕ is equivalent to the printed integer b.
- STATEMENT-READ the assembly `pnt_progressions_relative_weak_holds` = `prime_count_of_psi (glue_ranges psi_relative_near_range (psi_relative_far_range ExplicitS SharpenS (zero_sum_bound_lossy LogDensityM DH)))`, and `PsiRelA` (near range log M ≤ c_A √log y). STATEMENT-READ `Formalism.ZeroFreeDirichlet.PsiChiBound` (the single-character bound with exceptional zeros, for q ≤ exp(c √log x)).
- Step 1 of the printed proof is exactly Lean's `PsiRel`, with e = e(M). Assuming (G), I redid the whole proof: the normalisation; uniqueness through R01 (a), (b); cases (i) and (ii); the last term 2M log M log y ≤ y η(M) e^{…}; θ vs ψ (≤ 3√t log t); the partial summation; E′ ≤ 3√X; the total ≤ 11.5√X (printed 15√X); E ≥ η X/(2φ log X); 15√X ≤ E5 E; and c3 = c_G²/16, A0 = 6A4 + 1. All correct apart from finding 2.

Findings:
1. (MAJOR, essential step rests on an unverified non-standard citation) The whole proof rests on (G). This is Gallagher (1970), Thm 7, quoted from memory in a specific form: with the multiplicative factor η_T = (1 − β_G) log T, the range exp(√log x) ≤ T ≤ x^{1/C_G}, and T ≥ 3. The factor η_T is indispensable: without it the relative-error conclusion fails when χ1(b) = 1 and β1 is very close to 1. The writer flags this only in the evidence file (ledger item 1); nothing in the paper marks it. Fix, either of:
   - (i) Verify the published Theorem 7, including the factor (1 − β1) log T and its range, before release.
   - (ii) Follow the formal route, all of whose pieces are at hand. The far range log M > c_A √log y follows from R12 (a), (b), (c), which are proved in full here. The near range log M ≤ c_A √log y follows from the classical single-character bound ψ(x,χ) = δ_χ x − x^{β1}/β1 + O(x exp(−c √log x)) for conductor ≤ exp(c √log x) (Davenport ch. 20; it should become an Appendix A.2.6/A.2.7 item), together with η(M) ≥ c_η/M ≥ c_η exp(−c_A √log y) from R02. Then pass from ψ to π by the printed Step 2, which is independent of (G).

   Route (ii) also gives R12 a consumer (R12.2).
2. (minor, false inequality as written; constant only) In the normalisation, "x^{β_G}/β_G ≤ 2x e^{−c_G′ log x/log T}" needs β_G ≥ 1/2. With c_G ∈ (0,1] and T ≥ 3 one only has β_G > 1 − 1/log 3 ≈ 0.09, so 1/β_G < 12. Fix: replace A_G + 2 by A_G + 12, or first record from (G) that exceptional zeros satisfy β_G ≥ 1/2. This changes only the absolute constant A4.
3. (minor, statement) E uses li(X^{β1}), but li is defined only for arguments ≥ 2. Lean's `liX` is the oriented integral. Fix: add "(the hypotheses imply X^{β1} ≥ 2)" (true for the C0 of the proof, since C0 ≥ 2C4 ≥ 32), or define li(X) for X > 1 as the oriented integral. Also say that c3, A0 and C0 are absolute (W2, level 0).
4. (minor, Lean line) `GlobalTheory.Lin.PrimesRel` is in the Lean line but is not stated here. Its range X ≥ M^{c2} for all M ≥ 3 is wider than the printed range; P2_S2_b treats it under R17. Fix: drop it from the Lean line, or add "(the related statement GlobalTheory.Lin.PrimesRel is discussed at R17)" in the evidence only.
5. (minor, remark) "The pair e is the same as the formalization's" is not literally true. Lean's c_Z is built from the constant chosen in `zFRDirichlet`, while the paper's comes from c_*; and when there is no strong pair, both make an arbitrary choice. Fix: "e is chosen by the same rule as in the formalization".

## P2.S2.R16 (lemma, Origin F): verdict MINOR

Evidence: PROOF-READ `count_a` (52 lines; x0 = exp(320 + 4|C0|(5 + ε/5) + |4K/c3| + |4K²/c3| + |log(320/min(c0,1))|) with K = log(4(|A0|+1)); the hypothesis h6, Y^{ε/6} ≤ log X, is not passed to `count_pos`). Also PROOF-READ the structure `QH.admitted` (6 fields) and `PPset` (primes q ≤ ⌊X⌋, q ≡ a0 mod m0, X^{1/2} < q). The printed statement matches. Y0(ε) is Lean's x0, and it is correct that the condition Y^{ε/6} ≤ log U is not used. I redid every inequality: L ≥ 320; 𝒰 ≥ 80L and 𝒰 ≥ 80Λ0; log(Λ0+2) ≤ L(5 + ε/5); the bound c3𝒰/Λ0, √(c3𝒰) ≥ K; e^{−w} ≤ 1 − w/2; the split U = e^{9𝒰/10} e^{𝒰/20} e^{𝒰/40} e^{𝒰/40}; c e^{𝒰/20} ≥ 320. All correct.

Findings:
1. (minor, blueprint rule C.4 / R.1 D5) The closing remark says "for which an effective bound would suffice". The blueprint says nothing is to be printed about effectivity until it has been traced. Fix: delete that clause.
2. (minor) The printed definition of "admitted" adds U > 0 and Y > 0, which Lean's `QH.admitted` does not have. The remark covers the conclusion. Fix: the consumers in P2_S3 should note that their U are positive (they are).

## Section-level

1. (minor) The introduction says "The section ends with the lower bound … (R16)", but the section continues in P2_S2_b and P2_S2_c (R17 to R23). Fix: "This first part of the section ends with …", or describe the whole section.
2. (minor, W2) Constants are called "absolute" but are not given their level (level 0 of C.4). Fix: add "(level 0)" once in the section introduction.
3. RefCheck items, all in the evidence ledger: Montgomery, Topics Thm 12.2 (R11, R08); Gallagher Thm 6 (R08 (b)) and Thm 7 (R15, decisive); the Deuring–Heilbronn form (R07); Sós–Turán (R05); Davenport ch. 14, 15–17, 19, 21 (R01, R02, R12 (a), R13).
