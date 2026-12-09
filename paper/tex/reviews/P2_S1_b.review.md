# Referee report: chunk P2_S1_b (Part II, Section 1, units P2.S1.R09 to P2.S1.R12a)

Text reviewed: `paper/tex/sections/P2_S1_b.tex` (243 lines), evidence `P2_S1_b.evidence.md`.
Method: every statement compared with the Lean statement (`rhq.py sig/src`), every proof compared with the Lean proof body; key computations redone by hand. All 125 Lean names in the six Lean lines resolve in the index (script check).

**Overall verdict: no blocker, no major.** All six statements are correct, and so are all six proofs. Nine minor findings follow (notation, density, one wrong parenthetical justification, bookkeeping of Lean lines). Units fully correct: P2.S1.R12. Wrong statements: 0.

## Build

`python build_section.py .../P2_S1_b.tex --name P2_S1_b_ref`: OK, 13 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 6pt). There are 41 undefined references, all to labels defined in other chunks: res:P2.S1.R02/R03/R05/R06/R07/R08 (in `P2_S1_a.tex`) and res:P1.S2.R02 (a Part I section not yet written). No label typos.

## Completeness

- All 6 units are present, in file order: R09, R10, R11, R11a, R12, R12a.
- Each is labelled `res:<id>` and carries `\Origin{F}`, which matches the blueprint tags.
- Each has a Lean line whose first entry is the first root: `log_rd`, `norm_mu`, `theta_mem`, `AbF`, `fieldChi`, `isCMField_of_isChiField`.
- No Ledger remarks. None are needed: every step was reconstructed.
- Each unit uses only earlier results: R01 to R06, R11, R11a and P1.S2.R02.

---

## P2.S1.R09: Root discriminant of E (proposition). Verdict: MINOR

**Statement.**
- (a) First equality: matches `Formalism.HC.Der.Rd.log_rd`. Its hypothesis `hU` is "σ ζ = ζ^{u.val} → (σ fixes E ↔ u ∈ U)", which the text renders as U = {u : σ_u|_E = id}; this is equivalent. The definition δ_u = addOrderOf(u−1) is rendered correctly.
- (a) Second equality: matches `abel`. The definitions of ρ_U (`rho`) and S_U (`SS`) match `KK`, `rho`, `SS`.
- (b1) matches `rho_le`, `half_le_rho` and `rho_le_half`. Lean's hypothesis "u,v ∈ KK, u,v ∉ U ⇒ uv ∈ U" is written as index ≤ 2. The two are equivalent, and the text then uses the index form consistently.
- (b2) matches `log_index_le`, (b3) matches `SS_le` (all hypotheses present: 2 | N, q ≠ d odd primes dividing N, the two ρ ≤ 1/2), and (b4) matches `le_SS` (2^{ν+2} | N, d odd prime dividing N, U ⊆ ±1 mod 2^{ν+2}, ρ(N/d) ≥ 1/2).
- (c1) to (c3) match `discr_primes`, `rd_ge`, `rd_le` and `rd_sq_ge`, where `φ.ord` = |A| (`natCard_GG` gives 4·ord) and `HostRaw.rd` = |disc E|^{1/[E:Q]}.
- The Lean versions take `C : HostCore H`. That structure bundles the derived facts of R05 and R06 (art surjective, the d-sign, inertia, inertia_d), which the text cites. This is legitimate.

**Proof.**
- (a): follows `log_discr_tower`, `absNorm_diff`, `log_discr_sub`, `log_norm_weight` and `log_rd`. Rechecked: (i) the different of L/E′ is Π′(ζ) because O_L = O_{E′}[ζ]; (ii) the different is transitive in towers; (iii) |N(ζ−ζ^u)| = φ(N)Λ(δ_u)/φ(δ_u). (iv) The derivation of Φ_β(1) = e^{Λ(β)} via ∏_{1<β′|β}Φ_{β′}(1) = β with positivity is correct.
- (a), weights identity (`weight_sum`): recomputed. For δ_0 = p^κ both sides equal p^{s−κ}φ(N_1) log p, and both vanish when δ_0 is not a prime power.
- (a), equivalence δ_u | δ ⇔ u ∈ Γ_{N/δ}: correct.
- (b2): follows `log_index_le` exactly. This covers the least f with Γ_f ⊆ U, the step Γ_gcd = Γ_δΓ_δ′ (`KK_gcd`), and the computation log f_U = Σ_{f∤N/δ} Λ(δ) via the divisor sum.
- (b3): recomputed: S ≤ ½log q + ½log d + (log N − log q − log d) − log 2.
- (b4): recomputed, including the edge cases ν = 0 (both sides 0) and ν = 1 (3/2).
- (c):
  - F_d: R06 (ii) at ℓ = d together with R06 (v) gives art(Γ_{Q_S q}) = {1, ι_d}. Lean `rho_d` uses (RH8) instead; the text's version is valid.
  - F_q: the cyclicity argument is that of `rho_q`.
  - 2 | disc E: the choice u ≡ 3 mod 2^s is valid, since 2^{ν+2} ≥ 16.
  - Primes dividing disc E divide N: obtained from the tower identity.

**Findings.**
- (m1, density) The four-line derivation of Φ_β(1) = exp Λ(β) and of the positivity of Φ_β(1) is a textbook fact.
  Fix: replace it by a citation (e.g. Washington, *Introduction to Cyclotomic Fields*, Ch. 2, the values of cyclotomic polynomials at 1), keeping one sentence.
- (m2, W6) Notation collides with other uses in the section:
  - η denotes ζ^{1−u} in (a), while R11 in the same section uses η for the map of R02. R10 Step 1 again uses η for a primitive d-th root.
  - κ is used for three different objects in (a), (b1) and (b4).
  - g(β′) clashes with the level primes g_0, g_1.

  Fix: rename the local root of unity (e.g. ω_u). Use distinct letters for the p-exponent, the index [Γ_δ:Γ_δ∩U] and κ_β. Rename g, e.g. to λ.

## P2.S1.R10: Roots of unity (lemma). Verdict: MINOR

**Statement.** It matches `Formalism.HC.Der.norm_mu`: ∀ x ∈ E with x^m = 1 for some m > 0, Algebra.norm K x = 1, where K = `HostRaw.K` = ℚ⟮sqd⟯ = Q(y). The roots `MuPM` and `muPM` are correctly omitted (the note says they have no user).

**Proof.** It follows the Lean proof:
- `kc_no_root_d`: the text uses total ramification in Q(η) instead of `mu_le_ram`; both give e ≥ d−1 > 2 = |I(P)|.
- `kc_iod_fix`: the text's geometric-sum argument is `kc_eq_of_pow_eq_one`.
- `kc_conj_mul_self`.
- `norm_mu`: s_0 = c_E κ_d with gal(s_0) = (−1,1,0) ∈ Φ and s_0² = 1, s_0 ≠ 1, followed by the involution σ ↦ σs_0 in the norm product.

All steps are correct. R05 (c) and R06 (v) are cited correctly.

**Findings.**
- (m3, W6) The summation index i in Step 2 is reserved for the Tate twist (W6), and K = Q(y) is defined a second time (it is already fixed in the text before R07).
  Fix: use another index (e.g. λ); replace "let K = Q(y) ⊆ E" by a reference to the definition before R07.

## P2.S1.R11: Characters of Gal(E/Q) as Dirichlet characters; kept and bounded characters (lemma). Verdict: MINOR

**Statement.**
- (i) is `AnyGrp.theta_mem`, `prim_theta` and `keptInXp`. Lean `theta` = thetaA ∘ (snd · w∘chQ), rendered as θ^{(χ)}(g_1,g_2,t) = χ_B(pr_B(t + w(g_1))); this is correct.
- (ii) is `exceptional_character_condition`, with `Level.ofSub` giving psK = none and hence ¬Kept S psC, where psC: g ↦ g_1.
- (iii) is `UpperTheory.Top.twistAny`, whose statement `TwistForm` is: ξ ∈ zpowers ψ, i, j ∈ Fin 2, θ(ι_d) = (−1)^j, dirAt θ a = ξ(a)(a/q)^i(a/d)^j. The rendering is faithful.
- Kept, Bounded, χ_θ and Λ_Ξ match `HostRaw.Kept`, `Bounded`, `prim`/`dir`/`IsPrimOf`/`An.Induces` and `Level.ofSub.KEPT` (the image of PChar.of on Ξ).
- (iv) is not a Lean statement; the text says so.

**Proof.**
- (i): the homomorphism property, membership in X^+, and agreement with χ^* at integers prime to NM, followed by uniqueness of the primitive character. Correct.
- (ii): the explicit u ≡ 1 (Q_S), u ≡ 1 (d), (u/q) = −1 gives art(u) = (−1,1,w(−1)), on which θ_q takes the value −1 and θ^{(χ)} the value 1. This is as in Lean.
- (iii): Θ factors through ξ = pr_B∘η (`exA`); the two sign characters (`exSign`); the splitting of art(u) (`hsplit`). Correct.
- (iv): injectivity of θ ↦ χ_θ (art surjective), |Λ_Ξ| = |Ξ|, |X^±| = 2o, and the counts o kept and 3o bounded. All recomputed: correct.

**Findings.**
- (m4, W4/W5) Part (iv) is an exposition-only deduction inside an origin-F unit. The proof ends with a sentence about what "the formalization states", which is meta-commentary inside a proof.
  Fix: move (iv) to a Remark (or a corollary) immediately after the lemma, marked as a deduction for the exposition with no Lean counterpart. Delete the last sentence of the proof, and record the fact in the evidence and Appendix B.
- (m5, W1) `UpperTheory.Top.twistAny`, `TwistForm`, `AnyGrp.keptInXp` and `AnyGrp.exceptional_character_condition` are now carried by both the R11 and the R12 Lean lines. The blueprint lists them as roots of R12.
  Fix: keep them as roots of the unit that proves them (R11 (i) to (iii)). In the R12 Lean line, list them under "inputs" (or the converse), and report the change of `lean_roots` to the editors so that the order check is re-run.

## P2.S1.R11a: Abelian data, host fields, layers, window pairs, B_ψ (definition). Verdict: MINOR

Every item was checked against `src`:
- `AbF`: M ≥ 1. `AbF.ker`: "u lies in H" = the class of u is a unit in H. `deg`, `HasMu`, `cyc` (max(M′,1), ⊥), `ofChar`, and `ker_ofChar` (proof read).
- `IsAbField`, `IsCompField`, `IsChiField`: the existential over N, ι, ζ with 2^{ν+2}, M, q, d | N, and a ≡ ±1 written as "a ≡ 1 ∨ a+1 ≡ 0". Also `isCompField_ofChar`.
- `PrimePair`.
- `WinPair`, all ten fields: d_lo is z·log²Y/2.
- `PageN`; `IsLayer` (IsCyclotomicExtension {ℓ^s} and finrank ℓ^v, correctly rendered as "contains a primitive ℓ^s-th root and is generated by the ℓ^s-th roots"); `HasMuQ` (4 for ℓ = 2).
- `pK` and `pOne` (sInf; for prime p, Coprime is equivalent to non-divisibility); `Kstar` (the splitting field of X²+p, i.e. Q(√−p)); `hStar`; `ordC`; `Bchi`; `Lchi` (max(ℓN_ψ,1) = ℓN_ψ).
- `condF` (sInf, restricted to fields that embed into a cyclotomic field).

The Jacobi-symbol convention is correct for Mathlib: the factor at 2 is legendreSym 2 = quadraticChar(ZMod 2), which is 1 for odd u and 0 for even u. The claims about L_ψ(ℓ) (it contains μ_ℓ; its fields are those isomorphic to Q(ζ_{ℓN_ψ})) were rechecked and are correct.

**Findings.**
- (m6) "Contains μ_ℓ" is defined twice with different meanings: for abelian data in (1) and for fields in (7). In addition, the window-pair definition (5) duplicates the first root of P2.S3.R01, as the blueprint note warns.
  Fix:
  - Rename one of the two notions (e.g. "𝔞 is ℓ-cyclotomic" for data).
  - Report the duplication of the window pair to the editors and keep one definition, with a cross-reference.
  - State explicitly as conventions the restrictions to ε > 0, Y > 1, x > 0 and to prime ℓ in (1), where Lean has arbitrary reals and an arbitrary natural ℓ.

## P2.S1.R12: Host field of ψ (theorem). Verdict: CORRECT

**Statement.** It matches `UpperTheory.Top.fieldChi` conjunct by conjunct:
- φ.ord = c·2^e and φ.o = (Level.cyc ψ).o go to (i).
- `FieldRows`: psQ, sqq and QS_exact go to (iii); QS_le and small_le to (ii); o_pow to (i). The fields q_ne_three and split_small only repeat hypotheses.
- QS | lcm and QS ≤ 4N_ψ·ord go to (ii); KeptInXp and ExceptionalCharacterKept to (v); KerChi to (iv); TwistForm to (vi).
- `HostAx` = `HostRaw` plus `HostDer`, whose 30 fields are the conclusions of R05 to R10 (fields checked). This is rendered as "R05 to R10 apply".
- Hypotheses: HostHyp, q ≠ 3, gcd(N_ψ,qd) = 1, 4N_ψ ≤ b, and (−d/p) = 1 for odd p ≤ b, with b written y_0.
- Constants: c is that of `ordAny`, with 1 ≤ c ≤ |Ξ|, and e_0 = max(e_1, 2, 4N_ψ, 64·|Ξ|), as read in the proof. This matches the text.
- The explicit objects are the Lean witnesses (`AnyGrp.frame`, `HostAx.ofRaw (AnyGrp.host …)`). Stating the theorem for them is a faithful strengthening of the existential.

**Proof.** Each part follows `fieldChi`:
- (i): `ordAny`, `o_eq`, and o^64 ≤ 2^{64o} ≤ 2^ν.
- (ii): `QS_dvd` and `conductor_divisor_bounds` (4ℓ ≤ 4N_ψ ≤ y_0); `two_pow_le_ord`; `QS_le` with 4N_ψ ≤ 2^ν from ν ≥ 4N_ψ.
- (iii) and (iv): R03 (a6), (b) and (c).
- (v) and (vi): R11 (i) to (iii). In (v), "ξ(u) = (u/q) for all u" is equivalent to "ξ induces θ_q∘art" and hence to "θ_q is kept", contradicting R11 (ii). Correct.

No finding of its own. The Lean-line duplication is recorded under R11 (m5).

## P2.S1.R12a: Fields with the host-field property (lemma). Verdict: MINOR

**Statement.**
- (i) is `isCMField_of_isChiField`: q prime with q % 4 = 3; nothing is assumed about d or ν.
- (ii) is `conductor_bounds_of_isChiField`. Its hypotheses 0 < q, 0 < d are implied by the text's convention q, d ≥ 1.
- (iii) is `HV.hostCond` and `HV.hostLevel`, where `Host` = (ψ, ν ≥ 2, PrimePair N_ψ q d), `Host.N` = lcm(2^{ν+2},N_ψ)·(q·d), `Host.H` = the intersection of the preimages of {±1}, of ker ψ and of the squares mod q and mod d, and `Chr.HasLevel` is unfolded. The rendering is faithful.

**Proof.**
- (i): the Gauss sum lies in ι(E) by Galois theory, as in Lean with `exists_gauss`. The CM conclusion is proved directly instead of citing `IsCMField.of_isAbelianGalois`. The proof is correct: normality gives c′, commutativity makes c′ independent of the embedding, and the fixed field is totally real of index 2.
- (ii): descent to Q(ζ_{L_1}), as in Lean `descend`, followed by [E:Q] ≤ φ(c) ≤ c. Correct.
- (iii): the route differs from Lean (`Chr.abLevel`, `Chr.levChange`, `subgroup_eq_of_chr_hasLevel`) but is valid.
  - Steps 1 and 2: rechecked.
  - Independence of H_{M_1}(E) from the embedding, by normality: correct.
  - Preimage property under level change: correct, since σ_u restricts to σ_{u mod M_1}.
  - Step 3, exactness at every p | N_E: the cases p = q and p = d (−1 is a non-square since q, d ≡ 3 mod 4); v_p(N_E) = v_p(N_ψ), using primitivity, gcd(N_ψ, N_E/p) = N_ψ/p and lcm = N_E; and p = 2 with v_2(N_E) = ν+2, where 0 < 2 + 2^{ν+1} < 2^{ν+2}. All recomputed and correct.
  - Step 4, minimality by CRT: correct.

**Findings.**
- (m7, justification) In Step 2, "the automorphism α_F^{-1}τ′α_F of F extends to some σ_{u′} of Q(ζ_N) (F/Q is normal)" gives the wrong reason. The extension exists because Q(ζ_N) is a splitting field over Q (Q(ζ_N)/Q is normal). Normality of F is irrelevant to it.
  Fix: replace the parenthesis by "(Q(ζ_N)/Q is normal: it is the splitting field of X^N − 1)".
- (m8, W6) c′ (an automorphism) and c″ = cond(E) clash with c = (−1,−1,0) ∈ G and with the constants c(ψ), c_Ξ.
  Fix: write c_0 (or ρ) for the conjugation automorphism and N_0 for cond(E).

## Section-wide

- (m9, W6) The letter u is reserved in C.1 (word) but is used throughout as a residue class or integer variable. This is inherited from `P2_S1_a.tex` and from the sketches; the writer also changed the sketch's a (itself reserved) to u in R11a. Statement-level notation is introduced locally without being proposed to the editors: δ_u, Γ_δ, ρ_U, S_U, χ_θ, θ^{(χ)}, Λ_Ξ, N_E, H_E.
  Fix: report to the editors. Either add u (residue class) as an accepted exception in C.2, or rename it in both halves of Section 1. List the new symbols in the notation proposals.

## Evidence file

The evidence is accurate: the route differences are disclosed (R09 (b1), (c), F_d, (c1); R10 Step 1; R12a (iii)), and so are the added roots and the omitted `MuPM`. One correction: (iv) of R11 should be recorded as having no Lean counterpart (see m4).
