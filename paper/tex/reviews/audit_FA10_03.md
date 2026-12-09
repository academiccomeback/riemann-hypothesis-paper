# Statement audit FA10_03 (Part X, sections 6c, 7a-7d, 8a-8b)

Scope: the 48 results listed in the batch. Each statement was compared with the first Lean root on its `\Lean` line, with that root's structures and predicates unfolded (`rhq.py sig/src`).

| Verdict | Count |
|---|---|
| EXACT | 35 |
| DEVIATION | 9 |
| WRONG | 3 |
| NOT CHECKED | 1 |

12 statements were corrected. Ledger remarks were added after three proofs: P10.S7.R11.L6, P10.S8.R08.L5 and P10.S8.R11a.

Policy. Standing assumptions that the paper adds and that cannot matter were not counted as deviations: continuity of a Galois representation already assumed, `1 <= n` or `1 <= a`, `epsilon >= 0`, and restrictions such as `w | l` that are vacuous. Every other difference was counted and fixed: a local weakening that is not vacuous, a missing quantifier, an undefined or ill-typed notion, a neighbouring statement, or a different definition.

## Table

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P10.S6.R09 | UpperTheory.Gal.Int.Div.divAll_holds | EXACT | -- | -- |
| P10.S6.R10 | UpperTheory.Gal.Int.Div.tyConj_of | EXACT | -- | -- |
| P10.S6.R11 | UpperTheory.Gal.Int.Div.seedFinOdd_of_geoOne | EXACT | -- | -- |
| P10.S7.R01 | UpperTheory.Gal.Int.Cong.ellSt_holds | EXACT | -- | -- |
| P10.S7.R04.L1 | UpperTheory.Gal.Gen.groupDet_holds | EXACT | the paper writes `pos(|H|-rho)` for Lean's truncated subtraction, so the two agree | -- |
| P10.S7.R04.L2 | UpperTheory.Gal.Gen.countCore_holds | DEVIATION | (a) Lean allows any subgroup `C <= U(A_{E+})`; the paper had `C <= U(A_f)`. (b) "level away from w0" pointed to the preamble definition (line 68), which contradicts itself: K cannot be open in `U(A_f)` and also trivial at the places not apart from w0. Lean's `IsLevelAway` is different. | (a) `C` is now any subgroup of `U_n(A_{E+})`. (b) Lean's `IsLevelAway` is spelled out inside the statement. |
| P10.S7.R04.L3 | UpperTheory.Gal.Gen.neglAt_holds | DEVIATION | `NeglAt` needs only `HypAt K w`, w split, and w apart from w0. It does not need K to be a level away from w0, and it does not need w0 split. | Added that (a) holds for any subgroup `K <= U_n(A_{E+})` hyperspecial at w and any w0 with w apart from w0. |
| P10.S7.R04.L4 | UpperTheory.Gal.Gen.ell_holds | DEVIATION | (b) `StepCore` asks only that `C' <= C <= U(A_f)` be subgroups, not levels. It also accepts any map `l_H` with the three properties of the conclusion of (a), not only the map built in (a). | (b) now says "subgroups (not necessarily levels)" and "any map with the three properties". |
| P10.S7.R04.L5 | GlobalTheory.T.eigenvector_small_sub_finite_eigen_approx_inequality | WRONG | (b) and (c) use four notions that are defined nowhere before this point: "framed at (W, iota)", "acts on level-K vectors by eigenvalues", "type (lambda, K)" and "polynomial-approximation limit". The last is defined only later, in S7_b R07. So the statement is ill-defined where it stands. | Lean's definitions (`FramedX`, `ActsBy`, `OfType`, `PolyApprox`) were added to the preamble of the lemma, together with the frame axioms (i)-(iii) that the proof cites. |
| P10.S7.R04 | UpperTheory.Gal.Gen.denseGen_holds | EXACT | -- | -- |
| P10.S7.R06.L1 | UpperTheory.Gal.Wt.kapl_holds | EXACT | -- | -- |
| P10.S7.R06.L2 | UpperTheory.Gal.Wt.deltaNear_holds | EXACT | -- | -- |
| P10.S7.R06.L3 | UpperTheory.Gal.Wt.famProj_holds | DEVIATION | `FamProj`, `FamOff` and `FamWt` take `K : Subgroup (UA E a)`, so K may be any subgroup. The paper had `K <= U(A_f)`. | K is now any subgroup of `U_n(A_{E+})`. |
| P10.S7.R06 | UpperTheory.Gal.Wt.wtLacEx_holds | EXACT | -- | -- |
| P10.S7.R07 | UpperTheory.Gal.Int.Cong.congFinOdd_of_ex | EXACT | -- | -- |
| P10.S7.R08 | GlobalTheory.Cong.exists_limit_rep | EXACT | -- | -- |
| P10.S7.R11.L1 | GlobalTheory.TraceConjugationCover.cover_exists | EXACT | -- | -- |
| P10.S7.R11.L2 | GlobalTheory.T.exists_log_teichmuller_pow_semistablePeriods | DEVIATION | (c)(iv)-(v): in Lean (`WSeed.nopole`, `WSeed.log`) the condition holds for every disc map G lifting `sigma_A(g)`. The paper left G unquantified. | Added "and every disc Galois map G on `D_A(r_disc)` lifting g" to (iv) and (v). |
| P10.S7.R11.L3 | GlobalTheory.T.exists_breuilKisinFrame_semistable_boundedJumps | EXACT | -- | -- |
| P10.S7.R11.L4 | GlobalTheory.T.exists_deRhamFrame_limitLattice_breuilKisinTower | EXACT | -- | -- |
| P10.S7.R11.L5 | GlobalTheory.T.isSemistable_latticeInMatrixAlgebraLayer | EXACT | -- | -- |
| P10.S7.R11.L6 | GlobalTheory.CovClose.closed_of_cover | DEVIATION | The paper printed a weaker neighbouring statement: Hodge-Tate equality only, under hypotheses for the frames, linking, de Rham and the bound N. The root `closed_of_cover` needs only the cover and semistable models with jumps J. It concludes de Rham, Hodge-Tate jumps equal to J, and crystalline when all the models are crystalline. | Lean's form added as a final paragraph of the statement. A Ledger was added. |
| P10.S7.R11 | GlobalTheory.LimitTop.closedAtL | EXACT | -- | -- |
| P10.S7.R13.L1 | UpperTheory.Gal.ClosedPhiFromClosedTrace.coverJ_holds | EXACT | -- | -- |
| P10.S7.R13.L2 | UpperTheory.Gal.ClosedPhiFromClosedTrace.coreU_holds | EXACT | -- | -- |
| P10.S7.R13.L3 | UpperTheory.Gal.ClosedPhiFromClosedTrace.opEx_holds | WRONG | The paper wrote "phi_ur^{n_i} restricted to K = id_K". That is ill-typed: `phi_ur` is the Frobenius of `Q_l^ur` and does not act on K. Lean's `FixUr K n` instead says that `frobUr^n` fixes every element of `Q_l^ur` lying in K. | Restated as: `phi_ur^{n_i}` fixes `K ∩ Q_l^ur` pointwise. |
| P10.S7.R13.L4 | UpperTheory.Gal.ClosedPhiFromClosedTrace.tie_holds | EXACT | -- | -- |
| P10.S7.R13.L5 | UpperTheory.Gal.ClosedPhiFromClosedTrace.trLim_holds | EXACT | -- | -- |
| P10.S7.R13 | UpperTheory.Gal.ClosedPhiFromClosedTrace.congPhi_holds | EXACT | -- | -- (the proof, line ~241, repeats the "phi_ur restricted to K_w = id" wording; see the notes) |
| P10.S7.R14 | UpperTheory.Gal.Lim.limFinOdd_of | EXACT | -- | -- |
| P10.S7.R15 | UpperTheory.Gal.Int.Core.isoOne_holds | EXACT | -- | -- |
| P10.S7.R16 | UpperTheory.Gal.Int.Core.joinU_holds | EXACT | -- | -- |
| P10.S8.R08.L1 | UpperTheory.TP.Tools_k | NOT CHECKED | (b), the height integrability, was checked and agrees with `HgtFst_k`. (a) bundles about twelve Part IV statements and was not unfolded. | -- |
| P10.S8.R08.L2 | UpperTheory.TP.BrEx | EXACT | -- | -- |
| P10.S8.R08.L4 | UpperTheory.TP.Rallis_k | WRONG | The paper defined `coef(Phi)` as an integral of the doubled theta kernel over `D_W`. In Lean, `ThK.Dbl.coef om nu Phi g` is the Weil matrix coefficient `∫ (omega(g,1)Phi)(u) conj(Phi(u)) dnu(u)`, for any additive Haar measure `nu`. These are different objects. | `coef` was redefined as the Weil matrix coefficient over `M_{n x d}(A_F)`, holding for every additive Haar measure `nu`. |
| P10.S8.R08.L5 | UpperTheory.TP.NonVan_k | DEVIATION | `NonVan_k` covers any X and W of signatures (n,0) and (d,0) with bridges, any irreducible automorphic U, and any non-zero pair `(f0, phi)` with `SameType`. It has no Gram-matrix condition and no weight hypothesis. The paper stated only the pair from L3. | The general form (a "matched" pair) was added as a final paragraph. The opening was kept, so "the setting of L5" in L6 does not change. A Ledger was added. |
| P10.S8.R08 | UpperTheory.TP.K.tLiftK | EXACT | -- | -- |
| P10.S8.R09 | UpperTheory.Gal.TP.twoUpOK_of_k | EXACT | -- | -- |
| P10.S8.R10 | UpperTheory.Gal.Int.Core.joinAll_holds | EXACT | -- | -- |
| P10.S8.R10a | UpperTheory.BaseChangeIdentities.definiteN_of | EXACT | -- | -- |
| P10.S8.R10b | GlobalTheory.T.jacquetRallisUnitMatch_all_ranks | EXACT | (a) agrees with `JR.UnitMatch`, `Match`/`MatchAt`, `orbG`/`orbU`, `sec`, `Delta`, `HasInv`, `unitG`/`unitU`, `Unram` and the normalisation in `Meas`. (b) agrees with `unitLemma_identity_unconditional`: `UQ`, `InvAlg`, `Identity`, `kapSum`, `stSum`, `N`, `orbSum` (weight `relIndex`), `X`, `herm`, `gramDet` and `val` (`val 0 = 0`). Both parts take their definitions from A.12.3. | -- |
| P10.S8.R11a | UpperTheory.ConvolutionTheory.cbcc | DEVIATION | In (c), `CBCc` assumes only `WeakBC pi.sat P.sat`, which is (a)(i). The paper assumed all of (a)(i)-(iii), for both `pi` and `pi_1`. | (c) now assumes only (a)(i). A Ledger was added. |
| P10.S8.R14.L1 | UpperTheory.Gal.Int.Core.joinGL_holds | EXACT | -- | -- |
| P10.S8.R14.L2 | UpperTheory.Gal.Int.Core.SphDown | EXACT | -- | -- |
| P10.S8.R14.L3 | UpperTheory.Gal.Int.Core.stepDown_holds | EXACT | -- | -- |
| P10.S8.R14.L4 | GlobalTheory.QuadLiftBridge.quadLift | DEVIATION | (a) `GalCut.QuadLift` holds for any degree-2 extension of totally complex fields. (b) `CsdLift` holds for any finite extension M/E of CM fields with `IsLift`. The paper assumed a quadratic extension of CM fields for both. | Each part now states its generality. |
| P10.S8.R14.L5 | UpperTheory.Gal.UnramifiedFromSplittingCriterion.infinitely_many_real_quadratic_steps | EXACT | -- | -- |
| P10.S8.R14 | UpperTheory.Gal.Int.Core.rowCsd_of | EXACT | -- | -- |

## Details for DEVIATION and WRONG

### P10.S7.R04.L2 (DEVIATION)
- `CountCore` (StGlob.lean:114) reads `∀ (C : Subgroup (UA E a)) ... Covers C p → ... Separates C p h.support → ∀ V ≤ fixedBy W C ...`. C is any subgroup of the full adelic group.
- `Count` (StGlob.lean:133) requires `IsLevelAway w₀ K`. That structure (`GlobalTheory.Cong.IsLevelAway`, ClosedAtLConclusionOfMem.lean:66) has four fields: `fin : K ≤ finU`; `one`, K is trivial at every u not apart from w0; `compact`; and `isOpen`, which says there is an open N containing 1 such that every x in N ∩ finU that is trivial at the places not apart from w0 lies in K. So K is open only inside the subgroup of elements trivial at those places. The preamble definition on line 68 asks for K "compact and open in `U_n(A_f)`" and in addition trivial at the places not apart from w0. No subgroup meets both conditions, because w0 itself is not apart from w0. The preamble is outside the scope of this batch, so the definition is now stated explicitly in (b).

### P10.S7.R04.L3 (DEVIATION)
- `NeglAt` (StGlob.lean:41) reads `∀ ... (K : Subgroup (UA E a)) (w₀ w), IsSplitAt w → Apart w w₀ → HypAt K w → ∀ Φ ≠ 0, Negl w₀ K (¬ GenAt w Φ ·)`. It has no `IsLevelAway` hypothesis and no `IsSplitAt w₀`. Part (b) (`CountGen`) does keep `IsSplitAt w₀` and `IsLevelAway`, as the paper does.

### P10.S7.R04.L4 (DEVIATION)
- `StepCore` (StGlob.lean:157) reads `(C C' : Subgroup (UA E a)), C ≤ finU E a → ... lam : C →* H surjective, C' ≤ C, ker = C' → ∀ ℓ : UA E a → H, (right infU-invariant) → (equivariant) → (∀ φ, IsAutFormU (φ ∘ ℓ)) → ...`. It has no `IsLevel` hypothesis on C or C', and `ℓ` is an arbitrary map with these properties.

### P10.S7.R04.L5 (WRONG)
- The lemma uses "framed at (W, iota)", "acts on level-K vectors by eigenvalues", "type (lambda, K)" and "polynomial-approximation limit". None of them is defined in P10_S7_a; the last is first defined in P10_S7_b R07, line 9. The proof also refers to "frame axiom (ii)" and to the "evaluation pair (X, b)".
- Lean:
  - `FramedX` (BlockBoundAlt.lean:16) asks for `∃ X b` with three properties: (i) values bounded for each algebraic form; (ii) a form whose evaluations at `b` all vanish is zero; (iii) the bound `R` is preserved by every `t j`.
  - `ActsBy` (ClosedAtLConclusionOfMem.lean:75) asks that `opOf (t j) φ = η U j • φ` for every K-fixed `φ` in an automorphic U.
  - `OfType` (same file, line 78) asks for `IsAutRepU`, `HasWeightAt U τ (lam τ)` for all τ, and a non-zero K-fixed vector. `HasWeightAt` means a non-zero intertwiner from the algebraic representation of highest weight `lam τ` into U (`IsCompAlong`).
  - `PolyApprox` (PolyApproxZeroPadic.lean:10) is the ε-definition.
  - All four are now given in the lemma's preamble.

### P10.S7.R06.L3 (DEVIATION)
- `FamProj`, `FamOff` and `FamWt` (DeltaNear.lean:94-119) each take `(K : Subgroup (UA E a))`, with no condition `K ≤ finU`.

### P10.S7.R11.L2 (DEVIATION)
- `GlobalTheory.BKLim.WSeed` (TrivIsCr.lean:16):
  - `nopole : ∀ g (G : DA →+* DA), IsDiscMap (σA g) G → ∀ i j, iS E^(2N) ∣ (X' κ g (X.map G)) i j`.
  - `log : ∀ m, ∃ k Λ, ... ∀ g G, IsDiscMap (σA g) G → ...`.
  - In both, G ranges over the disc maps that lift g. In the paper's (iv) and (v), G was a free letter.

### P10.S7.R11.L6 (DEVIATION; proof repair needed)
- `closed_of_cover` (ClosedOfCover.lean:159) takes `Cover L₀ r Cl` and J. It assumes that every model `R` over `L ⊇ L₀` of every `ρ₁ ∈ Cl` satisfies `IsSst P R` with `multV R τ n = count n (J (L.val ∘ τ))`. It concludes that every model R of r over `L ⊇ L₀` satisfies `IsDR R`, has the same multiplicities, and satisfies `IsCrys R` when all models of all `ρ₁` are crystalline.
- The root needs no frames, no linkage, no bound N and no de Rham hypothesis. The printed lemma assumed all of these and concluded only the Hodge-Tate equality.
- The Lean form is now the final paragraph of the statement. The Ledger records that the proof covers only the conditional HT part. The rest comes from L5(i) with L3 and L4 (frames), and from L5(ii)-(iii) (de Rham and crystalline); the assembly in R11 is the model.

### P10.S7.R13.L3 (WRONG)
- `OpEx2` (IsOp2One.lean:45) assumes `FixUr K n₁ → FixUr K n₂`. `FixUr` (JointApproxOfMem.lean:83) is `∀ c : MaximalUnramifiedExtension l, (c : Om l) ∈ K → (frobUr l ^ n) c = c`. The paper's "`phi_ur^{n}` restricted to K = id_K" does not typecheck, since K is not inside `Q_l^ur` in general.

### P10.S8.R08.L4 (WRONG)
- `Rallis_k` (GalTPDefs.lean:61) has the shape `∀ ν, IsAddHaarMeasure ν → ∀ Φ ∈ PolData, ∀ φ, IsFn φ → Integrable (coef om ν Φ · * star (mc M φ ·)) ∧ (lift M om Φ φ = 0 → ∫ ... = 0)`.
- `GlobalTheory.ThK.Dbl.coef` (HodgeTateFromSandwich.lean:28) is `∫ u, om (g, 1) Φ u * star (Φ u) ∂ν`, the matrix coefficient of the Weil representation.
- The paper's `coef` was `∫_{D_W} θ_dbl(e_dbl(g,1), h'; Φ ⊠ Φ̄) dμ_W(h')`, a different function.
- The proof's identity `F_{Φ0}(e_dbl(1,g)) χ_W^{-1}(det g) = c' coef(Φ)(g^{-1})`, and Step 5 of L5, both concern the matrix coefficient. The corrected definition is therefore consistent with the printed proofs, and no Ledger was needed.

### P10.S8.R08.L5 (DEVIATION; proof repair needed)
- `NonVan_k` (GalTPDefs.lean:114) quantifies over `IsPair_k B M χX χW om n 0 d 0` and bridges `e`, `e'` with `IsBr`, and assumes `2n ≤ d` and `t₀ < d/2`. It applies to any `U` with `IsAutRepU` and any `f₀ ∈ Pol` with `f₀ ≠ 0` and `φ ≠ 0` such that `SameType om e U f₀ φ`.
- `SameType` (SchurStep.lean:191) asks for a finite-dimensional irreducible `ρ` on `V`, maps `i`, `j` and a vector `x₀` with `i x₀ = f₀`, `j x₀ = φ`, `j(V) ⊆ U`, and the two equivariances.
- The Lean statement has no Gram-matrix or weight hypothesis. The general form is now the final paragraph. The Ledger records that Step 5 of the proof takes `(V, i, j)` from L3(b)(i) and should take it from the hypothesis, with injectivity by Schur's lemma.

### P10.S8.R11a (DEVIATION; proof repair needed)
- `CBCc` (ComplexBaseChangeOfLiterature.lean:10), third conjunct: `∀ π P, (∀ σ, P.ConjIso σ) → WeakBC π.sat P.sat → (no norm-character self-twist) ∧ ∀ π₁, WeakBC π₁.sat P.sat → ∃ η, (η = 1 ∨ IsNormChar M η) ∧ (π.twist η).Iso π₁`. Only (a)(i) is assumed.
- The proof cites A.12.1(b) (P15_S12), which as printed is about weak lifts satisfying (i)-(iii), hence the Ledger.

### P10.S8.R14.L4 (DEVIATION)
- `GalCut.QuadLift` (IsWeight.lean:90) covers `K M` with `IsTotallyComplex K` and `IsTotallyComplex M`, `finrank K M = 2`, and a place of M ramified over K below which π has a Satake parameter; it concludes `∃ P, IsLift π P`. It does not require CM fields.
- `CsdLift` (PatchOneAlt.lean:90) covers `E M` with `IsCMField E` and `IsCMField M` and any `Algebra E M`, and gives `IsLift π P → InScope .all l π (quadChar E ^ a) → InScope .all l P (quadChar M ^ a)`. It has no degree condition.
- The printed proof of (b) uses only that `M = E·M^+`, which holds for every CM extension of a CM field. No Ledger was needed.

## Notes (no edit, outside the audited statements)
- P10_S7_a, line 68: the preamble definition of "level away from w0" contradicts itself (see R04.L2). Later uses outside this batch should use the explicit definition now given in R04.L2(b).
- P10_S7_d, proof of R13 (around line 241): repeats the ill-typed "phi_ur restricted to K_w = id" wording of R13.L3.
- P10.S8.R11a (a)(ii) and (b): Lean transfers the infinitesimal character in one direction only (`π.inf → P.inf` in (a), `P.inf → π.inf` in (b)). The paper writes an equality. This is harmless if `inf_τ` is single-valued; P10_S8_c line 251 uses the equality.
- P10.S8.R08.L1 (a) is NOT CHECKED because it bundles about twelve Part IV results.
- Build of P10_S8_b: the script printed an "ERROR" line. It is an Underfull-hbox log line that happens to begin with `!` (proof of R14.L4, line 440), not a TeX error.

## Builds
All builds report 0 undefined control sequences and 0 multiply defined labels. Undefined references are to other sections.

| file | undefined references |
|---|---|
| P10_S7_a | 18 |
| P10_S7_c | 11 |
| P10_S7_d | 27 |
| P10_S8_a | 67 |
| P10_S8_b | 77 |
