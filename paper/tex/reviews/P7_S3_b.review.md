# Referee report: P7_S3_b (Part VII, section 3, chunk 2 of 4)

File reviewed: `paper/tex/sections/P7_S3_b.tex` (writer's draft, 406 lines), evidence `P7_S3_b.evidence.md`.
Units (file order): P7.S3.R08 (theorem), P7.S3.R10 (theorem). Both Ready C, Split REQUIRED; the writer split them into
lemmas res:P7.S3.R08.L1--L11 and res:P7.S3.R10.L1--L3, each with a Lean line.

Referee build of the draft: `build_section.py ... --name P7_S3_b_ref`: OK, 15 pages, 0 undefined control sequences,
14 undefined references (other chunks, A.8.3), 0 multiply defined labels, 7 overfull boxes > 10pt (max 91pt).

## Method

Every statement was compared with the Lean statement (`rhq.py src`) of its root and of the definitions used, and every
proof with the Lean proof body. Read in full (statement and body): `BetaIsG`, `UnrOK`, `IsLawOfLog`, `BetaHyp`, `Simeq`,
`DivAB`, `SuppOK`, `d1`, `swap2`, `cob`, `in3`, `DeS`, `Hser`, `DerivIs`, `fLin`, `lgF`, `g0F`, `Aser`, `Gser`,
`BetaIsG_of`, `StepZero`/`StepZero_of`, `LamModule`/`LamModule_of`, `LawSymm`/`formal_law_symmetric`,
`DivDeriv`/`divided_derivative`, `DeIntegral`/`DeIntegral_of`, `LemmaOne`/`LemmaOne_of`, `LemOne.exists_limit`,
`good_zero`, `good_succ`, `correct`, `low_up`, `norm_coeff_of_pow`, `norm_coeff_of_not_pow`, `norm_coeff_mul_choose`,
`LemmaTwo`/`LemmaTwo_of`, `StepI`/`StepI_of`, `FirstDeriv`/`FirstDeriv_of`, `CobLin`/`CobLin_of`, `integral_lin`,
`StepII`/`StepII_of`, `StepH`/`StepH_of`, `suppOK_Hser`, `partial_coboundary_h_series`, `coeff_lg_lg_eq_zero`,
`StepIII`/`c_add_sigma_c_eq_zero`, `StepIV`/`StepIV_of`, `SwapRules`, `GcUnique`, `ThmSUniform`/`ThmSUniform_of`,
`theorem_s_uniform`, `CyclicPowerClassOfExpEquiv`/`theorem_s_from_k_one_of`, `ThmSCore`/`ThmSCore_of`, `TwoSums`/`two_sums`,
`TwoS.cg_two_sums`, `cg_mu_lin`, `cg_altF_lin`, `OmOK`, `zLin`, `sSub`, `sPos`, `hhS`, `uS`, `hh1`, `Gtot`, `MapSimeq`,
`norm_lift_le_one`; statements of the cited inputs `DworkMv`, `SimeqRules`, `OddLogRelation`, `FrobExprG`, `RescaleCore`,
`InClass`, `ClassChange`, `ClassMul`, `ClassSubst`, `LogRescale`, `LogRescaleUnique`, `lamF`, `altF`, and of the roots
`DerivA`, `TraceDual`, `ThmSFull`, `LawExists`, `law_exists`, `law_integral`, `Formalism.L2.Th1.Top.FrP.UnrOK`
(textually identical to `G7.UnrOK`). The key computations were redone by hand (support of the average in R08.L6;
the four vanishing steps of R08.L5; the inductive step of R08.L4 with the exact coefficients p^{-e-1} and p^{-e-1};
the identity (eq. II) of R08.L8; the coefficient of X Y^{p^{2i+1}} in R08.L10 and in the uniqueness remark; the identity
G_{c',c}(X^p,Y^p) - p G_{c,c'} = p(c' g0 L - c L g0) behind R08.L11; the trace-duality contraction of R10.L1).

## P7.S3.R08 (theorem): Cocycles for the Lubin--Tate law are Gaussian -- verdict: MINOR

Statement. Lean `Formalism.InvariantFactorPaths.G7.Top.betaIsG : BetaIsG`: for K a normed, ultrametric, characteristic 0,
complete field, `UnrOK K p σ` (p prime, 2 < p, |p| = 1/p, |a| in p^Z for a /= 0, |σa - a^p| <= 1/p on the unit ball),
a primitive (p^2-1)-th root of unity, `IsLawOfLog p F` (F(0)=0, F integral, L(F) = L(X)+L(Y)), `BetaHyp p F be`
(DivAB; d1 F be ~ 0; d1 F (swap2 be) ~ 0; be(ζX,Y) ~ be(X,ζ^pY) for ζ^{p^2-1}=1), there is c with |c| <= 1,
σσc = c and be ~ Gser p c (σc). The printed statement states exactly this, every hypothesis included (p > 2 and the
discreteness of |K^x| are printed although unused, as recorded in Remark rem:P7S3b.unique (2)); quantifier order and
the definitions of ~, A, A', G_{c,c'} agree with `Simeq`, `Aser`, `Aser'`, `Gser`. No Lean identifier is printed. Correct.

Proof. The assembly follows `BetaIsG_of` line by line; each lemma follows its Lean step:
L1 = `LawSymm` (proved more generally, without integrality of F; the proof is complete), L2 = `DivDeriv`,
L3 = `DeIntegral`, L4 = `LemmaOne` (Good/good_succ/exists_limit; the coefficient bookkeeping of Step 3 is right:
V'_{p^{2e+1}} = V_{p^{2e+1}} - κ p^e p^{-e-1} = 0, and the lower coefficients κ p^{e-i-1}, i < e, are integral),
L5 = `LemmaTwo` (hA..hD reproduced as (i)..(iv); checked), L6 = `StepZero` (with `LamModule` as "averaging"),
L7 = `StepI` with `FirstDeriv`, `CobLin`, `integral_lin` merged (checked: D(b)=0 uses F(X,0)=X and (D)),
L8 = `StepII` (the unused hypothesis DivAB of Lean is rightly dropped), L9 = `StepH`, L10 = `StepIII`
(the text's weaker hypothesis "σ a ring endomorphism" suffices: the Lean body uses only p >= 2 and |p| = 1/p),
L11 = `StepIV`. Every step is justified by an earlier result of the chunk, by R03 (a), (c), R05 (a), (c) of chunk a, or
by a computation shown. No later result is used. No gap found.

Findings (all minor):
- R08-1 (W6, C.1). Letters with fixed meaning are reused: `a` (conventions: "for a,a' in O"; definition of a Frobenius
  lift; the theorem's hypothesis "|a| in p^Z for every a in K^x"; the summation index a in the proof of L1 (d)),
  `b` (the family b = (b_i) in the proof of L7 (i)--(iii)), `k` (the identity delta_F(h(X)k(Y)) = ... in the notation
  paragraph and in the proof of L9). Fix: α (conventions, Frobenius lift, theorem), v (index in L1 (d)), φ (L7),
  h_1(X)h_2(Y) (notation, L9).
- R08-2 (W1, completeness of the Lean roots). The root `G7.DerivA` (|∂_X A - L'(X) g0(Y)| <= 1 and ∂_X A' integral)
  is listed in the theorem's Lean line but its statement is printed nowhere. It is not used by the proof (its users are
  `Top.derivA` and `derivIs_Gser`, the non-vacuity direction). Fix: add a remark stating it with the two-line
  coefficient computation (∂_X A - L' g0 = -Σ_{i>l} p^{i-l-1} X^{p^{2i}-1} Y^{p^{2l+1}}, ∂_X A' = Σ_{i<=l} p^{l-i} ...).
- R08-3 (density). The opening conventions re-derive |N| = p^{-v_p(N)} by Bezout's identity and redefine K, O,
  integrality, congruence mod p, all of which the section conventions of chunk a already fix (eq:P7S3a-normN).
  Fix: cite them and keep only what this chunk adds (multi-index notation, the rules for congruences, Frobenius
  congruence, Dwork's lemma recalled).
- R08-4 (exposition, proof of L9). The support check of H = H_{γ,γ'}G lists the monomials of (G^σ)^{(p)}, g0(X)L(Y)
  and L(X)g0(Y) but omits the term -G of Δ_σ G (whose monomials satisfy (S) by hypothesis). Fix: add the clause.
- R08-5 (format). The Lean lines have no break points (overfull boxes up to 91pt); chunk a uses \allowbreak{} after each
  dot. Fix: the same.
- R08-6 (process, W9). The lemma labels res:P7.S3.R08.L1--L11 are provisional; the editors must number them and re-run
  the order check. No change to the text possible here; recorded in the evidence.

## P7.S3.R10 (theorem): Substitution theorem -- verdict: MINOR

Statement. Lean `Formalism.InvariantFactorPaths.G7.theorem_s_uniform : ThmSUniform`: under the hypotheses of BetaIsG on
K0, ∃ c, |c| <= 1, σσc = c, be ~ Gser p c (σc), and ∀ K (normed, ultrametric, char 0), j : K0 -> K isometric ring
hom, ν >= 1, r0, r1, om, oms, ϖ, μ, U0, Φ with ϖ^{p^2-1} = p, `OmOK` ((Ω1)--(Ω3)), μ(0) = 0, lamF(μ) = X, U0 integral,
Φ(0) = 0, Φ ~ Σ_e (map j be)(X_(false,e), X_(true,e)): `InClass p (hhS p (uS (j c) (j (σc))))
(subst (x ↦ ϖ · μ(zLin x)) (exp(-Φ) U0))`. The printed statement matches: zLin(false,e) uses ω* on even letters and
zLin(true,e) uses ω on odd letters; sPos, hhS and uS (c_s = j(c) odd, -j(σc) even) are unfolded correctly; λ with
ϖλ(X) = L(ϖX) is lamF (n = 0 term vanishes); the order "∃ c before ∀ K, j, data" is printed as "c depends only on
(K0, σ, F, β)". No Lean identifier is printed. Correct.

Proof. Follows `ThmSUniform_of` (BetaIsG, CyclicPowerClassOfExpEquiv, MapSimeq); L1 = `TwoSums` (proof follows
`cg_two_sums`/`cg_mu_lin`/`cg_altF_lin`; the contraction by (Ω3) was checked: in T_θ the letters s and s'+1 are even,
in T'_θ the letters s'+1 and s are odd); L2 = `ThmSCore` (follows `ThmSCore_of`: R01 (b), (c) give μ = μ0, |ϖ| <= 1,
R05 (e), R04 (ii), (iii), (i) in this order); L3 = `CyclicPowerClassOfExpEquiv` (follows `theorem_s_from_k_one_of`).
The use of R03 (c) (not in deps) is real and reported by the writer. No gap found.

Findings (all minor):
- R10-1 (W6, C.1). The isometric embedding is called j, a letter with fixed meaning (lift index); the hypothesis
  "|j(a)| = |a| for all a" also reuses a. Fix: ι, and "|ι(α)| = |α|".
- R10-2 (W6). The finite index set {0..N-1} x Θ is called E, the host CM field of C.2; chunk a (R05 (e)) already uses
  \mathcal E for the same index set. The witnesses U_i of the class definition recalled in the notation paragraph clash
  with the theorem's U_0, and the series Y of the recalled rule R04 (i) and the series Y_S of L1 clash with the
  variables Y_e. In Step 1 of L1 the multi-index e clashes with e = (v,θ) of Step 3. Fix: \mathcal E; witnesses V_i;
  H, H_S; multi-index γ.
- R10-3 (W1, completeness of the Lean roots). `G7.TraceDual` and `G7.ThmSFull` are listed in the Lean line but not
  stated. Both are outside the cone (0 users). Fix: a remark stating TraceDual (Galois conjugates of a basis and of its
  trace-dual basis satisfy (Ω3)), with its two-line proof, and ThmSFull as the weaker variant (K, ι, N fixed before c,
  clause β ~ G omitted) that follows from the theorem.
- R10-4 (format). As R08-5.
- R10-5 (process, W9). As R08-6 for res:P7.S3.R10.L1--L3.

## Completeness, rules, ledger

- Both units present, in file order, labelled res:P7.S3.R08 and res:P7.S3.R10, with \Origin{F} and Lean lines whose
  first entries are the first lean_roots; all lean_roots appear in the units' Lean lines. Lemmas precede their units.
- No ledger remarks; none needed (every step was reconstructed and checked against the Lean).
- W3: no forbidden phrases; W4: origin F, mode prove, consistent; W5: the evidence marks are accurate (spot-checked
  against the bodies listed above); W7: no Lean names in running text; W10: British spelling, no em dashes, no footnotes;
  W11: attributions "the archive" only, no novelty claims.
- Density: apart from R08-3 the proofs are at research-paper density; none is too thin (the longest, R08.L4 and R08.L5,
  carry exactly the coefficient bookkeeping that the Lean needs).
- Local notation proposed to the editors by the writer (cob_F, δ_F, H^T, Δ_σ, sans-serif H, (D), (S), (β1)--(β4),
  (Ω1)--(Ω3), 𝔰, L^X, L^Y, sub, c_s, sans-serif N, Θ) is introduced before use; the clashes of g_0 (level prime),
  μ (slope), σ (selection), Φ (places), A (Galois group), λ (windows) with C.2 come from the section's own sketches
  (chunk a) and are left to the editors, as the writer requests.

## Tally (writer's draft)

Blockers 0, majors 0, minors 11 (R08-1..6, R10-1..5). Wrong statements: 0. Units fully correct (no finding): 0;
both units are mathematically correct.

## Repairs made by the referee

All findings except R08-6 / R10-5 (editorial numbering of the lemmas, W9) were repaired in the tex file; one line per
finding in the section "REVIEW RESPONSES" of the evidence file. New remarks: rem:P7S3b.derivA (DerivA),
rem:P7S3b.tracedual (TraceDual, ThmSFull). Final build under the name P7_S3_b: OK, 16 pages, 0 undefined control
sequences, 15 undefined references (other chunks), 0 multiply defined labels, overfull boxes at most 13pt.
