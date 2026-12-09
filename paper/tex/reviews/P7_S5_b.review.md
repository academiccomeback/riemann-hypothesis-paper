# Referee report: P7_S5_b (unit P7.S5.R05, with its split D1, D2, L1 to L14)

Files: `paper/tex/sections/P7_S5_b.tex`, `paper/tex/sections/P7_S5_b.evidence.md`.
Build of the writer's draft (`build_section.py ... --name P7_S5_b_ref`): OK, 24 pages, 0 undefined control sequences, 0 multiply defined labels, no overfull box above 10pt. The 6 distinct undefined references all point to other chunks or sections (`res:A.8.4`, `res:P6.S2.R06a`, `res:P6.S2.R08`, `res:P7.S2.R05`, `res:P7.S5.R07`, `res:P7.S5.R08`). All 304 Lean names in the `\Lean` lines exist in the index.

The findings below describe the draft as the writer delivered it, before my repair. How each one was handled is recorded under REVIEW RESPONSES in the evidence file.

## Unit P7.S5.R05: verdict MAJOR (statements correct; one unjustified ledger entry)

### (1) Statement

First root: `GlobalTheory.T.normalisedThetaCMCurveTheorems_of_algebraicTranslates : AlgTAll → Inputs`. Its proof is `inputs_of_algT`, which fills the eight fields of `GlobalTheory.ThLoc.Inputs` with `cm1`, `goodOrdinaryModelAtTwo_cmLattice_seven_mod_eight`, `locJets_all.1`, `locJets_all.2.1`, `thetaZJetsThree`, `locJets_all.2.2`, the hypothesis, and `place_extends_to_iso`. I checked every field against the printed items, unfolding each definition down to Mathlib:

- (i) is `JInvariantIntegrality`: d squarefree, d % 4 = 3, `HasCMBy d L` (that is, ω_d L ⊆ L), hence j(L) is integral over Z. **Exact.** Note that `jInv` is 1728 g2³/(g2³ − 27 g3²).
- (ii) is `GoodModelTwo`. `Unif` is c4/12 = ι g2 and c6/216 = ι g3. `IntCurve` is |a_i| ≤ 1 together with |Δ| = 1. `scalePair` is the basis (cω1, cω2). **Exact.**
- (iii) is `IntOpLoc`. `CmOK` is 4ac = b² + d, a odd, d % 8 = 7, d prime. `cmTheta` is ϑ, `matH`, `IsSelfDual` and `dualLat` use Im H, and `Th` means entire and fixed by α(x)U_x. `alphaQ` is exp(πi c Re H(x,x)) and `opU` is the stated U^H. `LocNorm` matches D1(f), where `relIdx Λ1 Λ2` is Mathlib's `relIndex`, [Λ2 : Λ1 ∩ Λ2]. The kernel `kernel4`/`inter` is N_g^{-1/2} times the sum over Quotient.out representatives. `thetaLin`/`frameM`/`linSub` give the series Θ, `JetsIntegral` is Hurwitz integrality, and `jetPair` is the pairing. p ≠ 2 together with p ∤ d is the same as "p odd, p ≠ d", because d is prime. **Exact.**
- (iv) is `IntOpTwoLoc`. **Exact.**
- (v) is `ThetaZJetsThree`, with `thetaZ`/`thetaProd` giving the one-variable product series. The hypothesis conj(ω_d)ω0/2 ∉ L is indeed unused: it is the `_` in the proof of `thetaZJetsThree`. **Exact**, and remark (3) is correct.
- (vi) is `EmbSep → ShapeEigenLoc`. `IsEigenFrame` matches (E1) to (E7). `MaximalUnramifiedExtension` matches D2(g). `betaPair` is β_ς, and `mvExp` is exp. The jet is `jet (logSer curveL) (phC ..) 2`, and `phC = phL` by `KJ.phC_eq`/`wpBridge`, where `phL` = phO(ι s2, (℘_L − z^{-2})^ι, log) = φ_{E^ι_L,L}. **Exact.** I also verified the sign conventions of `sigS` and `fLog` behind remark D2(i).
- (vii) is `LamExt`, with `Qbar` the algebraic closure of Q in C as an intermediate field. **Exact.**
- `EmbSep` (D2(h)) matches the Lean definition.

No totality convention is dropped. The cases N_g = 0 (relIdx = 0 and finsum = 0) and t ∈ L (th0 = 0) are excluded explicitly or by hypothesis.

### (2) Proof

I redid the key computations, and they are correct:
- L2(c): the identities Δ(L) = −AB², Δ(L') = 64A²B, Δ(L') + 16Δ(L) = −48 g2 AB and 48³ = 1728·64.
- L3: the Deuring invariants c4 = a(a³ − 24) and Δ = a³ − 27, and the rescaling u.
- L4(e).
- L5(a), (e), (f): Legendre's relation, the value c = π/vol, and the four parity classes.
- L6(a), (c).
- L7, L8(a) to (d): the separation argument, including emb_τ∘s∘c_E = emb_{τ*} in both cases.
- L9 to L11, including the integrality of (mκ)!/(m!(κ!)^m).
- L12(a): the −d²/dz² log computation and the constant terms.
- L13(a′): both choices of α, checked against `JetsCM_of` and `jets_phW_three`.
- L13(b): checked against `ShapeCM_of`.

The route of the proof follows the Lean proofs of `jets_odd_of`, `jets_two_of`, `shape`, `thetaZJetsThree` and `curveJetsUnram`.

### Findings

**M1 (major). The ledger entry (L-a) is unjustified: L13(a) can be reconstructed, and from an earlier unit.**
- *Ledger claim.* L13(a) ("jets from a CM endomorphism", Lean `CurveJetsUnram`) is ledgered, with the claim that its cone of about 12,500 lines lies "outside every other unit".
- *The Lean proof.* `Formalism.L2.Th1.G.curveJetsUnram` is 40 lines, and its steps are exactly those of the proof of P7.S5.R08 (chunk a):
  - `curveEndoR` and `endIntFromDatum` correspond to R08.L2.
  - `ptClosure` corresponds to R07.L3(a).
  - `phNormFromDatum` corresponds to R08.L3.
  - `curveNegNorm` corresponds to R08.L3 applied to α = α' = −1.
  - `weierstrass_biadditive_mod_equiv` corresponds to A.8.4 in the form `f1O`. It is the same theorem that R08 uses, and it sits in FinalA.lean next to `curveRamified`.
  - `adjUnitNorm` corresponds to R08.L4.
  - `jets_unramified` combines `jetOne'`, `jetAdjoint'` and `third_jet_integral`, which are R08.L1(b), (c) and (a).
- *The only difference.* The ramified unit ends with R08.L5 ((α − α')² = −d), while the unramified case ends with "|α − α'| = 1, hence jet_2 is integral".
- *Consequence.* Items (iii) and (v) were left conditional for no reason, and the ledger statement "outside every other unit" is false.
- *Fix.* Replace "See the ledger remark" by the proof: verify the hypotheses of R08.L2 to L4 for the CM endomorphism datum (with φ_{W,s} = the series of (a), and (E) = the first identity of the datum), then apply R08.L1(a), (b), (c) and |α_p − ᾱ_p| = 1. Remove (L-a) from the ledger.

**m1 (minor). The ledger entries (L-c) and (L-d) are one statement, and the introduction miscounts the inputs.**
- L13(c) (W = E^ι_L) and L13(d) (p = 3) are two instances of one Lean theorem, `GlobalTheory.ThLoc.intS_exp_mul_translate`: any odd p and any integral W modelling L via ι. That theorem needs no CM hypothesis, so the hypotheses d ≡ 7 (8), d ≡ 2 (3) and "CM" in L13(d) are superfluous.
- The introduction says "Two one-variable p-adic inputs", but the ledger lists three.
- *Fix.* State L13(c) for every odd p and every integral W, make (d) the case p = 3, merge the two ledger entries into one, and correct the introduction.

**m2 (minor, W2/W7/C.1(9)). Lean identifiers appear in printed text.**
- "EmbSep" is used as the name of a hypothesis in the statement of (vi), and also in D2(h) and L8(d).
- "in the form CurveRamified" and "in the form ThetaZeroTwoCM" appear in the proof of L13.
- `Quotient.out`, ph/phL/phW/phC/`wpBridge` and AlgTAll/Inputs/IntCurve(curveL)/LocNorm appear in remarks.
- *Fix.* Call the property "embedding separation (ES)", describe the cited forms in words, and rephrase the remarks. The ledger keeps its Lean entry points, as W3 requires.

**m3 (minor, C.1(1)/W6). Fixed-meaning letters are reused as local variables.**
- t: θ^{L,t} in D1(b), t and t_i in L2, t = ω0/2 in L5(e).
- k: L2(b), the powers in L9, d+1 = 3k in L13(a′).
- u: L2(b), L3 Step 4, u(B) in L8, u = 1/l′ in L9(b).
- a and b: U_aU_b in L5(a), the Deuring parameter a in L3, a′ and b′ in L8(c).
- r: r_i in L3, r in L9.
- m and n: L9.
- f: D2(b), L5(d), L14, and the frame vectors f_x.
- x: the lattice vectors in D1(d)(e), L5, L6, L14 and the proof of (iv).
- j: j_2.
- *Fix.* Rename to ϖ, τ, sans-serif k/m/n/r, w, υ, α, y, y′, y_0, y_1, ϱ_i, F, sans-serif f_x, ξ and jet_2.
- Not changed: the standard Weierstrass notation (coordinates x and y, coefficients a_i and b_2, and the j-invariant j(L)), which chunk a uses identically. This is an editors' decision for the whole paper.

**m4 (minor).** Remark after D1, item (ii), has the typo H_L(g(e_1⊗z), g(e_1⊗w)). It should read H_{L,4×I}.

**m5 (minor, W3/density). L12(b) asserts a step without proof and re-derives earlier facts.**
- It asserts without proof that ℘_W has constant term 0.
- It re-derives facts that chunk a already states and proves: R07.L4(b) (℘_W is the formal Weierstrass function of (g2(W), g3(W))), R07.L4(d) (pt is a homomorphism with kernel L) and R07.L4(e) (the formal group has no prime-to-p torsion).
- *Fix.* Cite R07.L4(b), (d) and (e).

**m6 (minor, W3/density).** L4(b) cites Cox, Lemma 7.5, which is not an Appendix A entry, for a fact that has a two-line proof: the argument already used in L2(b), namely integrality of z, together with O_K = Z[ω_d]. *Fix:* replace the citation by that argument.

**m7 (minor).** D1(c) defines "CM by O_K" as ω_d L ⊆ L for every d ≡ 3 (mod 4). Items (v), L12 and L13 use the term with d not squarefree, where it means CM by Z[ω_d]. *Fix:* add a clause to the definition saying so.

### (3) Completeness
- The single unit is present, labelled `res:P7.S5.R05`, with `\Origin{F}` and a `\Lean` line whose first name is the first root. The split D1, D2 and L1 to L14 precedes it, and each piece has an origin mark and a `\Lean` line.
- Ledger: (L-a) is not justified (M1). (L-c) and (L-d) are justified: their cones (`th0Analytic_of_add`, `analyticSys`, `analytic_translate_system_model`) are not covered by any other unit, and the related chunk-a input R07.L11 is itself ledgered there. They should be merged (m1).

### (4) Rules
- W10 holds: British spelling, and no em dashes as punctuation.
- None of the forbidden phrases occurs.
- On density, the only re-derivations of earlier facts are those in m5 and m6. The short proof of L1 (Steinitz) is acceptable.

### (5) Build
OK, as stated at the top. The build after repair is recorded in the evidence file.

## Tally (writer's draft)
blockers 0, majors 1 (M1), minors 7 (m1 to m7); statements wrong: 0; units fully correct: 0 of 1.
