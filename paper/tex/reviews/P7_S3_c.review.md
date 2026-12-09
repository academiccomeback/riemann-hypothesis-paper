# Referee report: P7_S3_c (Part VII, Section 3, chunk 3 of 4), units P7.S3.R11 to P7.S3.R14

Files: `paper/tex/sections/P7_S3_c.tex`, `paper/tex/sections/P7_S3_c.evidence.md`.
Read first: blueprint STYLE RULES W1 to W12 and CONVENTIONS C.1 to C.4; the section conventions at the head of `P7_S3_a.tex`
(R01 to R05), R02 and R04 as written in `P7_S3_a.tex`, R10 in `P7_S3_b.tex`, and R15 in `P7_S3_d.tex` (the user of R14).
Every statement was compared with its Lean statement (`rhq.py src`), and every proof with the Lean proof body.

Build of the draft (`build_section.py ... --name P7_S3_c_ref`): OK, 13 pages, 0 undefined control sequences, 0 multiply
defined labels, 0 overfull boxes; 6 undefined references, all to other chunks (R02, R04, R10). Every name in the four
`\Lean` lines exists (checked with `rhq.py sig`, one by one).

Completeness: all 4 units are present, in file order (R11, R12, R13, R14), labelled `res:<id>`, with `\Origin{F}` and a
`\Lean` line. There are no Ledger remarks. The first root of each unit is the declaration whose statement is printed
(R11: `jet_pair_linearity` = `JetPairLin`, part (b); R12: `decomposition_of_hh` = `HhDecomp`; R13: `TermBound_of` =
`TermBound`; R14: `Top.entryStar` = `EntryStar`). The root `Formalism.FourierDecayAlt.LE.TermBound` in the R14 line of
the blueprint really is an unrelated declaration (HermitianCurvature/StatementLE); the writer was right to leave it out
and to report it.

Overall: the mathematics is correct. I redid every computation (Hasse identity induction, rank-one row reduction,
truncation order, Frobenius congruences, the A and B reindexing, the multinomial bound in R13, and all of the factorial
arithmetic in R14) and found no error in a statement or a proof. All findings are minor: duplication and a slip in the
local conventions, a meta-sentence about the writers' rules printed in the paper, a hypothesis dropped in R13 that
makes the statement depend on a definition R04 does not give, notation clashes, and two textbook re-derivations.

---

## P7.S3.R11 (Jet pairing, directional Hasse derivatives, minors). Verdict: minor

Evidence.
- (a) `DworkPowerSeriesWeights.jetPair P F = Σ_{κ∈supp P} coeff κ P · mfact κ · coeff κ F`, `mfact κ = ∏ κ_i!`: matches.
  `jetPair_mul_X` (`jetPair (P·X_i) F = jetPair P (∂_i F)`) and `G7.jetPair_X_mul` (`jetPair Q (X_x·G) = jetPair (∂_x Q) G`):
  match, and the printed computations are right.
- (b) `JetPairLin` (ι, ι' finite, A : ι → ι' → K; subst `X_j ↦ Σ_i A_{ij} X_i` in F; aeval `X_i ↦ Σ_j A_{ij} X_j` in P):
  matches exactly. Proof: the Lean proof (`jet_pair_linearity`) reduces to monomial F with `coeff_subst` and then uses
  `jetPair_poly` (induction on P, `jetPair_mul_X`, `pderiv_aeval_linP`). The printed proof does the same induction for a
  polynomial G and then truncates F at degree deg P. I checked the truncation step: (F−G)^A has order > N because the
  substituted series are linear forms, and P_A has degree ≤ N. Correct.
- (c) `JetPairingHasseIdentity`: `jetPair Q ((∏_k linS(b k)^{β k})·G) = (∏ β_k!)·jetPair (hasseDir b β Q) G`, with
  `hasseDir b β Q = coeff_β (shiftPoly b Q)` and `shiftPoly b Q = Q(X + Σ_k t_k b_k)`: matches, with the polynomial
  first (the blueprint sketch has the arguments in the other order; the writer followed Lean and reported it). Proof by
  induction on β (`e_one_identity_of`): I redid ∂Q^♯/∂t_κ = (D_κQ)^♯ ⇒ ∂^{[β]}(D_κQ) = (β_κ+1)∂^{[β+1_κ]}Q. Correct.
- (d) `HasseDerivIntegralHomogeneous` (integrality; homogeneity of degree d − Σβ; vanishing for d < Σβ) and `HasseDegree`
  (support bookkeeping): match. The Lean integrality clause needs no normalisation |p| = 1/p; the printed one assumes it
  through the conventions, which is weaker and enough.
- (e) `HasseDerivProdVanish`: matches. The proof by "S-degree" is equivalent to the Lean induction on C.
- (f1) `MinorHits` (with `colDir`, `minorAt`): matches, all three clauses. Claims 1 and 2 follow `hits_col` and
  `hits_row`/`degLE_det_rankOne`; the case analysis follows `minor_hits` line by line. Correct.
- (f2) `HitsCapPos`, `HitsColumnsPos`: match. The proofs follow `HitsCapPos_of` and `HitsColumnsPos_of` (choice of m_c,
  injectivity of col on S'). Correct.
- (f3) `MinorProdDegree`: matches.

Findings.
1. (minor, exposition) (a) says "If K has characteristic 0, then ⟨P,F⟩ = (P(∂)F)(0)". The identity holds in every
   characteristic, because (∂^{n}X^{m})(0) = n! if m = n and 0 otherwise, as an identity with integer coefficients. The
   restriction is harmless but makes R14 argue through characteristic 0 for no reason. Fix: state it for every K and
   drop the detour in R14.
2. (minor, wording) Proof of (e): "S-degrees add under products" is too strong. What holds, and what is used, is that the
   S-degree of a product is at most the sum of the S-degrees. Fix: say that.
3. (minor, notation W6) (f2) uses the letter s_0, which C.4 (level 4) fixes for the point s_0 with Re s_0 > 1/2. Fix:
   rename it s_*.

## P7.S3.R12 (Decomposition of hh_S along top directions). Verdict: minor

Evidence. `HhDecomp`: p prime, 2 < p, |p| = 1/p, |u_s| ≤ 1, |ξ| ≤ 1, D < p^{2E} ⇒ there are integral Z, Y, with every
monomial of Z of low degree ≥ p, such that `subst (zSub TT ξ) (hhS p u)` agrees in total degree ≤ D with
Σ_φ aAof·T^{dAof} + Σ_k aBof·T^{dBof}·lowLin(bBof) + Z + pY. I unfolded `zSub`, `aAof`, `dAof`, `aBof`, `dBof`, `bBof`,
`pairFirst`, `pairSecond`, `hhS`, `sPos`, `PhiI`, `KapI`: every printed formula is exact. That includes the letter
s+2i+1 of ℓ_κ, the factor u_{s+2i}(−1)^i of a^B, and the exponents p^{1+2i}, p^{2i'}. `sPos` is defined coefficientwise
by a sum over l ≤ deg n of indicators; since l ↦ p^{2l} is injective, it is the series Σ_l (−1)^l z_{s−2l}^{p^{2l}}, as
the text says. Proof: `decomposition_of_hh` with `low_hh_sub`/`low_subst_of_low` (truncation at (p^2)^E),
`cg_first` (uses p odd), `cg_second`, `exists_of_cg`, `sort_prod` (with `Zs2'`), `A_eq`, `B_eq` (reindexing s = s'+2i).
The printed Steps 1 to 4 follow this exactly. I redid the orders, the congruences and both reindexings, and the case
E = 0. The added last sentence (|a^A|, |a^B|, |δ| ≤ 1) is not part of `HhDecomp`. It is immediate, and R14 needs it
(Lean proves it inline in `EntryStar_of`). Correct.

Findings.
4. (minor, notation W6 / C.1(1)) The alternating series are written σ_{s,v,w}. σ has a global meaning (C.2: the
   selection of automorphic realisations), and in the same section it is the Frobenius lift of R03/R10. The neighbouring
   chunks write the same series as 𝔰_{s,θ} (R10, chunk b) and ς_{s,v,w} (R15, chunk d). Fix: write ς_{s,v,w}, as in R15.
   For the editors: further cross-chunk differences, not repaired here because they are a section-wide choice:
   weights u_s here, υ_s in chunk d, c_s in R10; sizes r_0, r_1 here, N_0, N_1 in chunk d; [N] = {1,…,N} here,
   {0,…,N−1} in chunk d; minor matrices Γ_c here, T_c in chunk d; directions δ_κ here, b_κ in chunk d (b is a fixed
   letter of C.1); θ is the top shift here and a matrix index in R10.

## P7.S3.R13 (Term bound). Verdict: minor

Evidence. `TermBound`: finite Tp, Lw, Φ, κ; p prime, |p| = 1/p, `constantCoeff h = 0`, `InClass p h g`; |aA|, |aB|,
|b| ≤ 1; Z, Y integral; low degree of Z ≥ p; h agrees with the decomposition in degree ≤ D; Q integral and homogeneous of
degree dQ with |e| + dQ = D. Then jetPair (T^e·Q) g = 0, or there are α, β, i2, n with n ∈ supp hasseDir b β Q,
the support conditions, Σα·dA + Σβ·dB ≤ e, p·i2 ≤ |n|, and the bound p^{Σα+Σβ+i2}|e!||(Σβ)!||n!|. The printed
conclusion matches clause by clause. Proof: `TermBound_of` (reduction to the decomposition through `agree_mul/pow`,
multinomial expansion, `closure_sum`) and `ETerm.term_bound` (the Hasse identity on Tp ⊔ Lw with `ext0 b`,
`hasseDir_topLow`, `jetPair_topLow`, `fact_dvd`, the norms). The printed Steps 1 to 5 follow it. I redid the identity
|p^{-i}p^{k_Y}| = p^{|α|+|β|+k_Z} and the divisibility of binom(i,k)·β! by (|β|)!. Correct.

Findings.
5. (minor, statement) The Lean hypothesis `constantCoeff h = 0` is dropped. It is not used in the Lean proof (it is bound
   as `_`), so the printed statement is formally stronger. But the class C(p,h) is defined in R04 only for hh with
   hh(0) = 0, so for h(0) ≠ 0 the printed lemma uses a notion that R04 does not define. Only the chunk's local
   convention silently extends it. Fix: restore h(0) = 0 (it holds in the application R14, where h = hh_S^♮).

## P7.S3.R14 (Jet valuation in the Gaussian class). Verdict: minor

Evidence. `EntryStar` with `EntryHyp` (p prime, 2 < p, |p| = 1/p, |u_s| ≤ 1, `InClass p (hhS p u) F`, |ξ| ≤ 1, |T_c| ≤ 1,
e = 0 off TT), `entryOp = ∏_x topForm ξ x^{e x} · lowOp`, `topForm ξ (s,b) = Σ_a ξ_s(a) X_{(s,a,b)}`,
`lowOp = ∏_c minorAt`, `alN`, `lsN`, `deLoss`, `lgN` (0 at 0, else Nat.log p x + 1), `gamP = p·rhoP`,
`rhoP = 1/(p^2−1)`. Conclusion: 0, or E, α, β with the support conditions, Σα·dA + Σβ·dB ≤ e,
hasseDir (bBof p ξ) β lowOp ≠ 0, and ‖jetPair‖ ≤ p^{−(γΣ_TT al − Σα − Σβ − deLoss + ρΣ(al+ls))}. The printed statement
matches exactly, with no Lean identifier. Proof: `EntryStar_of` (E = D+1 with D = |e| + Σ ls; `HhDecomp`; `ClassSubst`;
`JetPairLin` with `Amat`; `aeval_entry`; `TermBound`; `HasseDegree`; `lowOp_deg`; `star_norm`, which feeds `StarArith`
with i(s,e') = Σ_b β(s,e',b)). The printed Steps 1 to 4 follow this. I checked that the inequality (∗) is exactly
`StarArith` after the cancellation of i0 and Σi, and I redid (B1) to (B4), including the bound
Σ_i lg(β_{s,i}) ≤ lg(al_s)^2 (only i < lg(al_s) can contribute). Correct.

Findings.
6. (minor, density) Step 4 re-derives, in a parenthesis, the bound v_p(N!) ≥ N/(p−1) − lg_p(N) through Legendre's
   formula. That bound is R02(a), proved there. Fix: cite R02(a) only.
7. (minor, reference) The statement says "hh_S is the series of R12", but hh_S is defined in the unnumbered paragraph
   before R12 (recalled from R10), not in R12. Fix: "the series hh_S defined before R12".

## Whole chunk (conventions paragraph)

8. (minor, density and a slip) The opening "Conventions" paragraph re-derives material that the section conventions at
   the head of P7_S3_a already state: characteristic 0, |N| = p^{−v_p(N)}, integrality, congruence mod p, order,
   substitution. Its version of the characteristic argument also has a slip: "in characteristic ℓ > 0 … |p| would be 1"
   forgets ℓ = p, where p = 0 in K and |p| = 0. Fix: refer to the section conventions and keep only the notation that is
   new in this chunk.
9. (minor, W-rules) The printed sentence "Rule W10's budget lines do not apply in Part VII." refers to the writers' rules,
   which the reader of the paper never sees. Fix: delete it from the paper; it belongs in the evidence file.

No blocker, no major. W1 to W12: origin marks, `\Lean` lines after the results, no Lean names in the running text, no
forbidden phrases, no em dashes, British spelling: all satisfied, apart from the findings above. Apart from findings 6
and 8, the proofs have research-paper density. The long R11 proof is needed, because no textbook covers the minor
bookkeeping (f).

---

## Repair (done by the referee)

All 9 findings were repaired in `P7_S3_c.tex`. Every statement and proof that changed was re-checked against the Lean
statements above, and a section "REVIEW RESPONSES" was appended to `P7_S3_c.evidence.md`. The file was rebuilt under
the name P7_S3_c: OK, 13 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes; 7 undefined
references, all to other chunks (the extra one is eq:P7S3a-normN of P7_S3_a). Only the cross-chunk notation items listed
under finding 4 are left to the editors.
