# Statement audit C2P13_d

Files: `sections/P13_S4_j.tex`, `sections/P13_S5_a.tex`, `sections/P13_S5_b.tex`, `sections/P13_S5_c.tex`.
Scope: the 42 results listed in the batch, as they stood on 2 Dec 2026. Every first Lean root named on a `\Lean` line was looked up with `rhq.py sig/src`; all of them exist.
Rebuilds after the edits: `P13_S4_j_audit`, `P13_S5_a_audit`, `P13_S5_c_audit`. All three are OK with 0 undefined control sequences and 0 multiply defined labels. `P13_S5_b.tex` was not edited.

Verdicts: 29 EXACT, 5 DEVIATION, 2 WRONG, 6 NOT CHECKED. 7 statements were corrected. No proof needed a Ledger.

Notes on method: the Lean "Published.*" hypotheses (for example `EllipticMainTheoremCM`, `PartialZetaFunctionalEquation`, `HeckeFunctionalEquationAbs`) and conditional roots such as `HilbertEis.eisExp` were treated as the cited classical inputs. Names defined at D level in the paper (deformed sum, lattice sum, toric sum, valuation character, etc.) were matched by their Lean predicate (`IsDefSum`, `IsLatSum`, `IsToricSum`, `IsValChar`, ...). Their D-level definitions are outside this batch and were not re-audited.

## Table

| id | first Lean root | verdict | what differed | what was changed |
|---|---|---|---|---|
| P13.S4.R43.L14 | `GlobalTheory.T.exists_hodgeTateDatum_polarisedAbelian_characters` | EXACT | — | — |
| P13.S4.R43.L25 | `ReciprocityTheory.PGsh.Up.u4` (= `ColengthCotangentBoundStatement`) | EXACT | — | — |
| P13.S4.R43.L26 | `GlobalTheory.T.abelianPart_cokernel_length_le` | DEVIATION | The Lean hypothesis `t : Fin w.n ≃ Emb w.e` (a bijection {1..n} → Emb(w)) was dropped. Lean has `rm : ℕ`, the paper only said "e^- ≥ 0". | Added "suppose that there is a bijection {1,…,n} → Emb(w)" and "let e^- ≥ 0 be an integer". |
| P13.S4.R43.L27 | `GlobalTheory.T.lattice_inequality_valuation_integers` | EXACT | — | — |
| P13.S4.R43.L28 | `GlobalTheory.PlaceMono.place_monogenic` (with `discr_power_basis` and `T.exists_abelian_torus_generators_at_place`) | DEVIATION | In (b), e^- came from L18 together with L18's hypothesis (a ϱ_G-eigenbasis with e^- elements at each t' ∈ Emb(w̄)). Lean (b) instead assumes eigDim of ϱ_L at t' ≤ e^-, and the printed proof uses exactly that bound. | e^- is now introduced explicitly with the ϱ_L eigenspace bound. L18's Emb(w̄) hypothesis is no longer assumed, and a pointer to L18's proof was added, which derives the bound. |
| P13.S4.R43.L18 | `GlobalTheory.T.colength_bound_split_place_linear_data` | EXACT | — | — |
| P13.S4.R43.L29 | `GlobalTheory.ChF.exists_unramData` | EXACT | Merged statement. Every clause checked against `exists_unramData`, `UnramData`, `ChF.eigDim_tate`, `EigenRankStatement` and `EmbeddingSeparatingGroupStatement`. "m ≥ 1", "cj involutive" and "H ε^T_i = (ε^L_cj(i))^T H" are correct consequences. p ≠ 2 is needed only for (b). | — |
| P13.S4.R43.L30 | `ReciprocityTheory.PGsh.Up.u7` (= `UnramifiedCokernelLengthStatement`) | EXACT | — | — |
| P13.S4.R43.L19 | `GlobalTheory.T.linearData_unramified_length_bound` | EXACT | (The `IsLocalRing O` hypothesis is noted in the statement and is automatic.) | — |
| P13.S5.R05.D6 | `GlobalTheory.HilbFam.Lat` | WRONG | (d) Δ_𝔥 carried a spurious factor (2π√−1)^12. Lean `DD` = Mathlib `ModularForm.discriminant` = η^24 = q∏(1−q^n)^24, so the printed j_𝔥 was j/(2π)^12 instead of `jT` = E4^3/η^24. (a) Claiming that α^*L does not depend on the lift is false for L ⊄ O_F^2; Lean uses the lift `ZMod.cast` with entries in {0,…,N−1}. (b) g_{k,σ} was undefined at C = 0, where Lean `gTerm` gives 0. L^• was not defined for L ⊆ F^2. G_2 was not defined. | Δ_𝔥 := q∏(1−q^n)^24, with the remark that Δ(Zτ+Z) = (2π√−1)^12 Δ_𝔥(τ). Lift fixed to entries in {0,…,N−1}, with independence stated only for L ⊆ O_F^2. "read as 0 when C = 0" added. L^• defined. G_2 defined (Eisenstein summation, = (π²/3)(1−24Σσ₁(n)q^n)), and E_4, E_6 have constant term 1. |
| P13.S5.R05.L17 | `GlobalTheory.HilbertEis.eisExp` | EXACT | (a) uses G_{2s,L(𝔞,𝔟,0)}(w,1) = (2πi)^{2sn}·`eisSum`. (b) is `iterD_defSum_eq_jet`, (c) is `eisenstein_jet_conj_direction_diagonal_expansion`, and (d) is `isFam_hfun_GL`, `qAll_isAlgebraic_hfun_twist` and `SizeGL.main`. D_ℓ(z) ≤ e matches `-padicValRat ≤ e`, `0 ≤ e`. | — |
| P13.S5.R05.L18 | `GlobalTheory.QFam.exists_eq_DD_pow_mul_eval_jT` | EXACT | Only with D6's Δ_𝔥 corrected; with the old D6 the statement was false. The family form also checked against `isIntegral_value_div`, `sz_value_of_family`, `fam_value_isAlgebraic` and `WpFamGL.transport_GL`. | — (via D6) |
| P13.S5.R05.L19 | `GlobalTheory.QuadGenerator.exists_generator` | EXACT | Merged statement: `SzTau.main` and `AlgTau.main`. The ℘' clause of (b) comes from `AlgebraicitySecondEisenstein.main` (P = cτ_x). Depends on the D6 fix (ω^12 = `DD`). | — (via D6) |
| P13.S5.R05.L20 | `GlobalTheory.RoadE.passl` | EXACT | (θ−θ̄)^2 = −D checked for both cases of θ, and a0 = e_ℓ(𝔣). Remark: "integrality datum" is defined in the paragraph after L20, a forward reference. | — |
| P13.S5.R05.L8 | `GlobalTheory.T.cmLatticeDividedPowerJetIntegrality_of_ellipticCM` (= `LatJet.JetInt`) | EXACT | `AllLat` matches the integrality datum; cE_vp = D_ℓ and c_vp = c_ℓ. | — |
| P13.S5.R05.L11 | `GlobalTheory.T.latticeValueIsAlgebraic_of_ellipticCM_theorems` (= `LatVal.LatAlg`) | EXACT | — | — |
| P13.S5.R05.L21 | `GlobalTheory.IdealTheta.main` | EXACT | (a) also uses `LatConjEll.covol`, and c₀ = 1 is forced. (b) is `WpFam.Transp.main`, (c) is `RoadE.ConjLat.twist_lattice`, and (d) is `GalFamily.qConj_family`. | — |
| P13.S5.R05.L12 | `GlobalTheory.T.latticeValueConjugation_of_ellipticCM_theorems` (= `LatVal.LatConj`) | EXACT | Lean writes `coordIn … κ Ω₁` on both sides. Since σ fixes ι(K), κ' is a permutation of κ, so co_{ϖ₁} takes the same value with κ or κ'. | — |
| P13.S5.R05 | `GlobalTheory.JoinFun.joinOut_of_five` (= `JoinOut`) | EXACT | All five components were unfolded and match: `ToricDenominator`/`DenomBound`, `Transport`/`TransportFor`/`Equidistributed`, `TwistedTransport`/`IsDatum`, `ZetaDenominators`/`DenomAt`, and `Refl`/`GBig`. "type 2(κ'+s)" = `HasInf` (×2). | — |
| P13.S5.R06.L4 | `GlobalTheory.ToricSumValue.toricSum_eq` | EXACT | `eq` and `HChar.val` (value at a uniformiser) match the displayed factor; `condQ` = 𝔣∏q. | — |
| P13.S5.R06 | `GlobalTheory.Mem.LiteralAutomorphy.evaluation_grid_of_join` | NOT CHECKED | Only the top level was checked: the ten hypotheses match the Lean ones, and (b) has the form ∃CF₀ ∀CF ≥ CF₀ EvLgG(GridA CF). `GridAt`, `Full`, `NFSq`, `TrSq`, `WeilEx`, `ExGrid` and the (a) form (`exGrid_of`) were not unfolded. | — |
| P13.S5.R11.L12 | `Formalism.IndefR.Links.complex_data_conditions_base_level_of_primitive_links` | EXACT | `bundle_of_rows_alt` shows that the point conditions supply `ok`, `sep`, `charW` and `prim`. | — |
| P13.S5.R11.L13 | `Formalism.IndefR.Cx.ComplexDataConditionsBaseLevel.stable` | NOT CHECKED | The clause list matches the field theorems (`stable`, `wf ∀b`, `ratZ`, `levs b`, `ratMu b`, `partsOrth b`, `rowHyp b`, `lifts0`/`ratTh`/`liftHyp0`/`types0`/`proviso0` at b = false = base side). The predicates `RatLev`, `RowHyp`, `H5`, `ThmA`, `RATth`, `LiftHyp`, ... were not unfolded. | — |
| P13.S5.R11.L14 | `Formalism.IndefR.Links.primRows3` (def), `primRows3_data` | EXACT | Equals `BundleCondition`. `IndefRows` fields: pos, proviso, types, h0, frames, l1a, l1c, l1d. | — |
| P13.S5.R11.L3 | `GlobalTheory.T.scaling_function_bound'` | EXACT | (a) `ScaleCondition`, (b) `SizeAtAlt`, (c) `SettingAtPoint`, (e) `BundleCondition`. (d) is a correctly proved stronger form: the Lean root assumes `ThetaLocalInputs` but its proof (`intro _`) does not use it, as the printed proof says. | — |
| P13.S5.R11.L15 | `GlobalTheory.SqTop.fieldDat` (with `LBound`) | DEVIATION | (b) The printed "(Φ∘π, s, κ∘π, …)" makes the permutation cancel in the infinity type, so only unpermuted characters were covered. Lean `LBound` has `IsValChar (cmPhi D) s (kap … ∘ π)`, i.e. CM type Φ with permuted weights, and the proof uses n(τ) = 2(κ(πτ)+1). | Now "(Φ, s, κ(i,j,s)∘π, 𝔣_G, ∅)", with a note that Φ itself is not permuted. |
| P13.S5.R11.L16 | `GlobalTheory.ToricExist.torEx` | EXACT | (a) `TorEx`; (b) `BetaArch`. The premise "β algebraic ≠ 0" holds: by `IsLatSum` (entire and determined on a half-plane), the toric value is unique, equals the x of (a), and x ≠ 0. | — |
| P13.S5.R11.L17 | `GlobalTheory.DenExist.denEx` | EXACT | `DenEx`, `DenSum`, `ThbSt`; b_TH = C f b(log b + log x) (`SqTop.bTH`). | — |
| P13.S5.R11.L18 | `GlobalTheory.T.bottomPairs_exist_baseTuple` | WRONG | (b) Lean `BotConst` requires all four forms P₀, P₀', P, P' to lie in `Pair D ⊤ δ t0 _` with the **same** (δ, t₀). The printed statement dropped this, so it claimed more than Lean proves. (a) The printed "analogous existence … at every twist" was vaguer than `BotExT`, which asserts pairs with the given parameters (δ, t₀). | (b) Added "all four forms with the same parameters (δ,t₀)". (a) Rewritten as `BotExT`: for all (δ,t₀) admitting a pair, every twist and every square has a bottom pair of the twist modulus with the same (δ,t₀). |
| P13.S5.R11.L19 | `GlobalTheory.T.triEx_of_howe_duality_real` | EXACT | (Q11) `TriEx`, (Q5) `BotNe`, (Q3) `OneSqSt`. The OneSqSt bound matches (OS), i.e. R13.L1(i) term by term, and `ThA` matches the printed (ThA). | — |
| P13.S5.R11.L4 | `GlobalTheory.T.square_leading_term_bound` | EXACT | The nine hypotheses and the twelve conclusions (DenSum, ThbSt, OneSqSt, BotSmall, BotNe, FieldDat, TorEx, DenEx, BotEx, LNe, TriEx, Tower) match; (Q6), (Q10), (Q12) refer to Part VI by label. | — |
| P13.S5.R11.L20 | `GlobalTheory.T.sumOKK_of_theta_local_inputs` | NOT CHECKED | The quantifier template (`Big`/`BigC`) and the (SumOK) shape `∀ t a, SumOK t (Phi a)` were checked. The glosses of `SumOK`, `AwayAt`, `DepthAt` and the dictionary predicate were not unfolded. | — |
| P13.S5.R11.L21 | `GlobalTheory.T.finite_and_infinite_scalar_bounds` | NOT CHECKED | The nine factor predicates (`FinScalAt` … `FinFormAt`) were seen, but the printed glosses were not compared clause by clause. | — |
| P13.S5.R11.L22 | `GlobalTheory.Adopt.finiteSumDenominatorBound_of_factor_claims` | DEVIATION | Lean is SumOKK → DepthK → 9 factors → FinK. The printed statement also assumed (Away), an unused extra input; the printed proof counts "eleven inputs", which agrees with Lean. | Removed "(Away)". |
| P13.S5.R11.L23 | `GlobalTheory.T.finite_and_infinite_scalar_bounds` | NOT CHECKED | As for L21 (archimedean factors `InfScalAt` … `InfFormAt`). | — |
| P13.S5.R11.L24 | `GlobalTheory.T.archimedeanSumSizeBound_largeData_from_factors` | EXACT | SumOKK → DepthK → 9 Inf factors → InfK (logical structure; the factors are as in L23). | — |
| P13.S5.R11.L5 | `GlobalTheory.T.sum_size_bound_all_places` | EXACT | `BigC` quantifier order, `FinAt` (Loss, total m·b₁/2), `InfAt` (height ≤ m·a₁); `aOne`/`bOne`/`sig` match a₁, b₁, dp(G); `bigN` = k+m(t+r+7) = k+m(t+k+m+6) with r = k+m−1. | — |
| P13.S5.R11.L8 | `GlobalTheory.BigTop.Fun.ker_mulVecLin_eq_U_of_formulaAt` | EXACT | The extra Lean hypotheses `0 < dQ μ₀` and "P_{μ₀} surjective" come from (B) (`R0.D_pos`, `wf.Pq_surj`, as in `leafKernel_of_linK_injK_constK_formula2K`). (b) is `exists_unit_root_ze_leafC_of_square_nonzero`; (c) is `leafKernel_tie_of_claim_inputs` and `oneMap_of_bundle_setAt_lin_inj_const_formula`. | — |
| P13.S5.R11.L25 | `GlobalTheory.TestLat.slope_holds` (= `SlopeK ∧ SlopeE`) | DEVIATION | The case list ("…(or of the sum Gram matrix itself, or with (J⁻¹)ᵀ …) … (respectively ⊕∇ or ⊕Δ)") paired the cases ambiguously; read with "respectively" it paired the dual substitution with ⊕Δ, which is not a Lean case. Also, at n = 0 the bound n R log(nR) uses Lean's log 0 = 0. | Restated as SlopeE/SlopeK: for (𝒥,Λ_c) ∈ {(ι(J),ι(L_c)), (ι((J⁻¹)ᵀ),ι(L_c)^∨)}, an inverse-transpose metric gives (⊕Δ)^∨, and a metric of the sum Gram matrix gives ⊕∇ or ⊕Δ. Then μ_max(Λ) ≤ 4\|I\|nR log(nR), read as 0 when n = 0. |
| P13.S5.R11.L26 | `GlobalTheory.ThmAUpper.qn_not_mem_alt` | EXACT | — | — |
| P13.S5.R11.L27 | `GlobalTheory.ThmAUpper.val_bound_twisted_alt` | EXACT | The Lean root is stated for `TwistedAt w` and ν_{μ₀}δ_lψ_w; the printed form, with μ(w) ≠ μ₀ and ν_{μ(w)}, follows by `ThmAUpper.xiH_twisted` and `resChar_eq`, as used in the proof. | — |
| P13.S5.R11.L9 | `GlobalTheory.T.leafMinimalMass_of_setAt` | NOT CHECKED | The leaf template (`LeafConditions`) and (iv) = L26/L27 were checked. The ten leaf predicates (`LeafMM`, `LeafFP`, `LeafOneSquare`, `PrimeCountingSumBound`, `LeafINT`, `LeafARCH`, `LeafTHB`, `LeafWt`, …) and the pointwise claim in (i) were not unfolded. | — |

## Details for DEVIATION and WRONG

### P13.S4.R43.L26 (DEVIATION)
Lean (`AbelianPartCokernelLengthLeStatement.lean:20`): `… ∀ (w : Place p OE) (t : Fin w.n ≃ Emb (O := O) w.e) (rm : ℕ), (∀ τ ∈ Emb w.bar, eigDim C (fun a => H.ρL (1 ⊗ₜ a)) ((algebraMap O C).comp τ) ≤ rm) → ∃ cw, HasLen v O (htCoker H w.e w.bar) cw ∧ v(p)^((w.n * rm)/(p-1)) ≤ cw`.
The proof (`abelian_coker_bound`) uses `t.trans s` to identify Emb(w̄) with {1..n}. The printed proof's step "Σ_{t'∈Emb(w̄)} dim ≤ n e^-" uses the same fact implicitly.
The bijection always exists (|Emb(w)| = [E_w:Q_p] = n_w), so the old statement was true but not proved as printed. The added hypothesis makes it agree with Lean, and conjugation t ↦ t∘(¯) then identifies Emb(w̄) with Emb(w) (Lean's `s`).

### P13.S4.R43.L28 (DEVIATION)
Lean `T.exists_abelian_torus_generators_at_place`: `… (∀ j, EigB ρG (t j) (W j)) → (∀ τ ∈ Emb w.bar, eigDim C (fun a => H.ρL (1 ⊗ₜ a)) ((algebraMap O C).comp τ) ≤ rm) → ∃ h ψ, h ≤ rp + rm ∧ … ∧ ∃ f : htCoker … →ₗ …, Surjective f`.
The printed (b) inherited L18's hypothesis instead, namely that every t' ∈ Emb(w̄) admits a ϱ_G-eigenbasis with e^- elements. The printed proof's "h ≤ e^+ + e^-" needs dim eig_{t̄}(ϱ_L) ≤ e^-, which is Lean's hypothesis. L18's proof derives this bound in its first step, so L18's use of L28 is unchanged.

### P13.S5.R05.D6 (WRONG)
- `ReciprocityTheory.ChartRestriction.L1.DD τ := ModularForm.discriminant τ`, and `jT τ := E₄ τ ^ 3 / DD τ`.
  - `EtaSixProductDifferentiable.lean:164` gives `ModularForm.discriminant z = eta6 z ^ 4 = η(z)^24`.
  - `LatticeDeterminedByInvariants.lean:126` gives `L.g₂^3 − 27 L.g₃^2 = (2π/a)^12 · ModularForm.discriminant τ`.
  - Hence DD = q∏(1−q^n)^24, with no (2π)^12 factor.
  - The printed Δ_𝔥 = (2π√−1)^12 q∏(1−q^n)^24 made j_𝔥 = jT/(2π)^12. With that definition, L18(a) ("f = Δ_𝔥^w P(j_𝔥) with P ∈ R[X]") and L19 ("Sz(0, j_𝔥(τ))", "j_𝔥 algebraic") would be false.
  - The proofs of L18 ("Δ_𝔥/q ∈ Z[[q]]^×") and L19 ("Δ(c(Zτ+Z)) = c^{-12}(2π√−1)^{12}Δ_𝔥(τ)") already used the correct normalisation.
- `HilbFam.twist N L α := mulMat L (α.map ZMod.cast) ⊔ mulMat (stdLat F) (N • 1)`. For L ⊄ O_F² the sum depends on the lift. Example: L = O_F·(1/N, 0) with α = 0 gives N O_F² for the lift 0 and O_F×0 + N O_F² for the lift N·I.
- `gTerm k σ b a x := (∏ coord)⁻¹ ^ k * ‖∏ coord‖ ^ (−2σ)`, which is 0 when ∏ coord = 0 (Lean x⁻¹ at 0 is 0, and k ≥ 1). `IsGVal` sums over `cls L` = (L∖0)/O_F^× with representatives `q.out`.

### P13.S5.R11.L15 (DEVIATION)
`SqTop.LBound := GBig fun … => ∀ i j s, 1 ≤ s → s ≤ halfRank → ∀ (π : Perm Tau) χ Λ, IsValChar (cmPhi D) s (kap D sc.cGap i j s ∘ π) (condF G.pl) ∅ χ → IsHeckeL χ Λ → log ‖Λ s‖ ≤ bTH D C x b`. With `HasInf χ φ m := χ.HasInf φ (2m)`, the printed (Φ∘π, κ∘π) has infinity type ∏_i(φ_{π i}/|·|)^{2(κ_{π i}+s)} = ∏_j(φ_j/|·|)^{2(κ_j+s)}, which is unpermuted. So the printed (b) was the case π = id of Lean, true but weaker. It did not support L16, whose proof needs the conjugate characters of permuted weight.

### P13.S5.R11.L18 (WRONG)
`SqTop.BotConst`: `… (δ t0 : ℂ) (P₀ P₀' : Pair D ⊤ δ t0 (levQ G.pl)) (P P' : Pair D ⊤ δ t0 (levQ G.pl * Qn G t)) … → ∃ γ, γ ≠ 0 ∧ c0 μ₀ ≠ 0 ∧ embLL γ * c0 μ₀ = c0 t ∧ ∀ w, Qn G t ∉ w → vw w γ ≤ vw w z + vw w z' + 6 dl w`.
The printed (b) quantified over bottom pairs at μ₀ and at τ without a common (δ, t₀). That is a strictly larger claim, which the Lean does not prove.
`SqTop.BotExT := GBig … ∀ (δ t0) (Q) (_ : Pair D ⊤ δ t0 Q) t i j, ∃ P P' : Pair D ⊤ δ t0 (levQ G.pl * Qn G t), IsBottom G t i j (modT G t) P P'`. This is now stated literally in (a). Smallness is (Q4) `BotSmall`, which is assumed.

### P13.S5.R11.L22 (DEVIATION)
`Adopt.finiteSumDenominatorBound_of_factor_claims : SumOKK → DepthK → FinScalK → FinCoefK → FinDatK → FinGamK → FinTopK → FinRowK → FinPairK → FinPsiK → FinFormK → FinK`. There is no `AwayK`; the away condition is internal to `FinAt` (`∀ t w, Away ch.G t w → …`).

### P13.S5.R11.L25 (DEVIATION)
`TestLat.SlopeE`, with `gramK emb J τ = J.map (emb τ)` and `gramKd emb J τ = ((J.map (emb τ))⁻¹)ᵀ`:
- inverse-transpose metric of sumGram(gramK) → `dualFr(sumLat delAt)`;
- metric of sumGram(gramK) → `sumLat nabAt`;
- the same two cases for gramKd with `delAtr`/`nabAtr` (dual lattices).

`SlopeK` also gives `delK` for the sum-Gram metric. The printed proof transfers to K and uses `slopeK_holds`. Each case concludes `TestLatticeCondition N X M (bound |ι| n R)` = M.FG ∧ M ≠ ⊥ ∧ every det X_v a unit ∧ μ_max ≤ 4|ι| n R log(nR).
