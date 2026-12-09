# Pass 3 Referee Report: `P6_S4_b`

Independent blind-unfolding referee audit of Pass 3 closure of `E:/Riemann Hypothesis/paper/tex/sections/P6_S4_b.tex` (2026-12-06). Blind Lean unfolding notes saved at `E:/Riemann Hypothesis/paper/tex/build/scratch_ref3_P6_S4_b/blind_lean_notes.md` prior to reading `P6_S4_b.tex`, `P6_S4_b.closure.md`, or `P6_S4_b.evidence.md`.

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| `res:P6.S4.R05.D1` | `Formalism.IndefR.Links.RealDat` | `WRONG` | (1) Symbol clash: introduced $\Sigma$ for the real-place set `D.what₂.Tau` in a file already using $\Sigma$ for Satake families (lines 56--75, L1--L4, L7) and for a finite set of finite places of $\Ep$ (lines 509--521, L9, L10). (2) Wrong type of `MMap` in D1(f): described $H_E,\mathcal H^W_{j,\sigma}$ as Hilbert models "of multilinear maps on $\mathrm{Sm}(M)$", omitting the codomain $\U(V)(\A)\to\C$ and confusing $\prod_\tau H^\infty_\tau$ with the tensor product $\mathrm{Sm}(M)$. (3) D1(a) called `CSD.pair` "hermitian" whereas Lean only specifies sesquilinearity (`V →ₗ⋆[K] V →ₗ[K] K`); D1(e)(iii) omitted the inverse $\alpha_{\rm f}^{-1}$ in `isTEnv` and the left-coset decomposition `IsDC J hx A`. | Renamed real-place set to $\Sigma_\infty$ across D1--D3; corrected `MMap` to multilinear maps $\prod_{\tau\in\Sigma_\infty}H^\infty_\tau\to(\U(V)(\A)\to\C)$; changed "hermitian pairing" to "sesquilinear pairing"; made $\alpha_{\rm f}^{-1}$ and $J\,\mathrm{hx}\,J/J$ explicit in D1(e)(iii). |
| `res:P6.S4.R05.D2` | `GlobalTheory.LiftRows.Given` | `WRONG` | (1) Misstated `lowT M τ` (`lowKSub`, the lowest $K$-type submodule) as "lowest-weight vectors" in (G2e)(4) (`IsIoW`) and "lowest-weight tensors" in (G2e)(6) (`thP_thF`). (2) Omitted `IntegrableOn` from the definition of `IsMultIP` / $\langle T,T'\rangle_{\mathrm{Mult}}$ in (G2c)(8). (3) Symbol clash: used $\Sigma$ for the real-place set. (4) Minor: phrased `IsBaseFrame` in (G1)(v) informally as "clears the index" rather than explicit lattice inclusions. | Replaced "lowest-weight vectors/tensors" by "lowest $K$-type vectors/tensors" in (G2e)(4),(6); added integrability of $\overline{T(\mathsf v)}T'(\mathsf v')$ in (G2c)(8); renamed $\Sigma\to\Sigma_\infty$; stated $(g_0g_1)^c L_0\subseteq\Lambda_{Y,\ell}$ and $(g_0g_1)^c\Lambda_{Y,\ell}\subseteq L_0$ explicitly in (G1)(v). |
| `res:P6.S4.R05.D3` | `Formalism.IndefR.WeilFull.IsWeilFull` | `WRONG` | (1) Symbol clash: used $\Sigma$ for the real-place set in (W3). (2) In (W1), restricted `om_unit` to "covolume-one fundamental domain" whereas `IsWeilDatumO.om_unit` quantifies over all additive Haar measures and fundamental domains; also omitted the positive real scalar $r>0$ from the `om_split` summary. (3) In (W3), cited `res:P6.S3.R01`~(9) (which requires $\phi\ne0$) for `IsFockVacAt` (which is $\mathrm{an}_\tau(z)\phi=0$ for all $z$, allowing $\phi=0$). | Renamed $\Sigma\to\Sigma_\infty$; dropped "covolume-one" and stated "for every additive Haar measure and fundamental domain" in (W1); made $r>0$ explicit in (W1); clarified in (W3) that $\mathrm{an}_\tau(z)\phi=0$ for all $z$ without requiring $\phi\ne0$. |
| `res:P6.S4.R05.L3` | `GlobalTheory.T.thetaLift_nonvanishing_onString_of_definiteDown` | `EXACT` | None: matches `thetaLift_nonvanishing_onString_of_definiteDown`, `nonVan_of_downNe`, `NonVan`, and `DownNe` exactly. | None. |
| `res:P6.S4.R05.L4` | `GlobalTheory.DownLift.Params.paramsEx` | `WRONG` | Statement assumed Howe's lemma (`GlobalTheory.Hk3.HoweUnram`, `res:P4.S5.R01`~(a)) only "for (iv)", omitting it for part (iii) (`GlobalTheory.T.downwardThetaLift_eigenform_is_eigenform`), which requires `HoweUnram` in Lean and invokes `res:P4.S5.R01`~(b) at inert places in its printed proof. | Changed "and, for (iv), Howe's lemma" to "and, for (iii) and (iv), Howe's lemma". |
| `res:P6.S4.R05.L9` | `GlobalTheory.T.local_generation_thetaFun_at_type_prime` | `WRONG` | (1) Symbol clash: used $\Sigma$ for a finite set of finite places of $\Ep$ (clashing with Satake families $\Sigma$ and real-place set). (2) Undefined object / forward reference: "clean on $\Sigma$" before L9 used $\chi'(\kappa_g)$ and lifts $\kappa_g$ with a forward pointer to the proof of `res:P6.S4.R05.L5`~(ii) (line 895), where $\chi'$ was first defined. (3) Wrote $u_w=0$ for $w\in\Sigma$ although $\Sigma$ consists of places $v$ of $\Ep$. (Mathematically, L9 combines the 4 exhaustive case roots on its `\Lean` line, strengthening the first root.) | Renamed $\Sigma\to\Sigma_{\rm f}$ in preamble, L9, and L10 proof; explicitly defined $\chi^{\rm lev}=\chi_J$, $\chi'=\chi_{Q_{\rm env}}$, and parahoric lifts $\kappa_g\in Q_{\rm env}$ before L9 (removing the forward reference); fixed $u_v=0$ ($v\in\Sigma_{\rm f}$) and $u_{v'}=0$ ($v'\in\Sigma_{\rm f}\smallsetminus\{v\}$). |
| `res:P6.S4.R05.L10` | `GlobalTheory.T.thetaFunction_levelType_mem_span_translates` | `WRONG` | Used $\chi'(\kappa_g)$ and "all lifts $\kappa_g$" before they were defined (first defined inside the proof of L5(ii) at line 895). | With $\chi'=\chi_{Q_{\rm env}}$ and lifts $\kappa_g\in Q_{\rm env}$ defined before L9, stated them explicitly in L10's statement as well; updated $\Sigma\to\Sigma_{\rm f}$ in L10's proof. |
| `res:P6.S4.R05.L5` | `GlobalTheory.T.thetaLift_generation_at_realPlaces` | `EXACT` | Matches all 6 Lean roots (first root is (i); preamble claims are `integrableOn_downwardThetaLift_integrand` and `downInt_transl`; (ii)--(iv) match `genFin`, `goodMem`, `goodNoChi`). | None to statement (fixed "lowest-weight tensor" $\to$ "lowest $K$-type tensor" in proof of (i)). |
| `res:P6.S4.R05.L6` | `GlobalTheory.DownLift.typeNZ_of_nonVan_gen` | `EXACT` | Matches `typeNZ_of_nonVan_gen` and `TypeNZ` exactly. | None. |
| `res:P6.S4.R05` | `GlobalTheory.T.liftInj_and_nonVan_typeNZ_of_given` | `EXACT` | Matches first root (`liftInj_and_nonVan_typeNZ_of_given`) exactly; second form is a correctly proved stronger form of `liftInj_and_properties_of_rallis_of_nonVan` omitting the unused `RallisConv D` hypothesis (explicitly noted in proof). | None. |
| `res:P6.S4.R05.ledger` | `(NONE)` (remark) | `EXACT` | Converted from `[Ledger]` to `[Note]` retaining `\label{res:P6.S4.R05.ledger}` for cross-file references; omitted from closer's `## CHANGED OR ADDED RESULTS` list. Accurate after our D1--D3, L4, L9, L10 repairs. | None to text; listed in `## CHANGED OR ADDED RESULTS` below. |

### Verbatim `rhq.py` evidence for every `WRONG` statement

#### `res:P6.S4.R05.D1`
```lean
[abbrev] Formalism.IndefR.Mult.MMap  (Formalism/LocalToGlobal/IndefiniteReal/ScalarOnPartsFull.lean:76-77, dom=1)
    76| abbrev MMap (M : DSModel V S) : Type := MultilinearMap ℂ (fun τ : D.what₂.Tau => M.sm τ) (GA D V → ℂ)

[structure] Formalism.L2.DIV.CSD  (Formalism/LocalToGlobal/Divisibility/ClassSum.lean:14-41, dom=1)
    30|   pair : V →ₗ⋆[K] V →ₗ[K] K

[def] Formalism.IndefR.Links.isTEnv  (Formalism/LocalToGlobal/IndefiniteReal/LinksDefs.lean:229-230)
   229| def isTEnv (V : HSp D) {Pl0 : Type} (pl : Pl0 → Pl D.host.E) (ok : Set Pl0) (i : ok × ℕ) (x : Bridge.Gf V) : Prop :=
   230|   i.2 ≤ V.rank → ∃ α, IsHeckeAt V (pl i.1) i.2 α ∧ (x : GL _ _) = finHom V α⁻¹

[def] Formalism.IndefR.Bridge.IsDC  (Formalism/LocalToGlobal/IndefiniteReal/Bridge.lean:54-57, dom=1)
    54| def IsDC (J : Subgroup G) (x : G) (A : Finset G) : Prop :=
    55|   (∀ a ∈ A, ∃ k₁ k₂ : J, a = (k₁ : G) * x * k₂) ∧
    56|     ∀ g : G, (∃ k₁ k₂ : J, g = (k₁ : G) * x * k₂) → ∃! a, a ∈ A ∧ a⁻¹ * g ∈ J
```

#### `res:P6.S4.R05.D2`
```lean
[def] Formalism.IndefR.Links.lowT  (Formalism/LocalToGlobal/IndefiniteReal/LinksDefs.lean:332-333)
   332| def lowT (M : DSModel V S) (τ : D.what₂.Tau) : Submodule ℂ (M.sm τ) :=
   333|   (lowKSub (M.ε τ) (M.lam τ) (M.σ τ)).comap (M.sm τ).subtype

[def] Formalism.MainNotions.S.lowKSub  (Formalism/SharpRestriction/CuspSpanNormBounds/RelevantZeroGramTerms.lean:78-81, dom=1)
    78| def lowKSub (ε : Fin n → Bool) (lam : Fin n → ℝ) (σ : Matrix (Fin n) (Fin n) ℂ → (H →L[ℂ] H)) :
    79|     Submodule ℂ H :=
    80|   sSup {S | IsKTypeOf ε σ (Formalism.QuantumDeterminants.lowK ε lam) S}

[def] Formalism.IndefR.Links.IsIoW  (Formalism/LocalToGlobal/IndefiniteReal/LinksChar.lean:29-38, dom=1)
    37|   ∃ (v : ∀ ρ, lowT M' ρ) (w : c.W), (∀ ρ, ‖((v ρ : M'.sm ρ) : M'.H ρ)‖ = 1) ∧ ‖w‖ = 1 ∧ io (PiTensorProduct.tprod ℂ v) w = Δ

[def] Formalism.IndefR.Mult.IsMultIP  (Formalism/LocalToGlobal/IndefiniteReal/ScalarOnPartsFull.lean:94-97, dom=1)
    94| def IsMultIP (M : DSModel V S) (μ : Measure (GA D V)) (𝓕 : Set (GA D V)) (T T' : MMap M) (c : ℂ) : Prop :=
    95|   ∀ v v' : M.Vec, IntegrableOn (fun g => star (T v g) * T' v' g) 𝓕 μ ∧
    96|     ∫ g in 𝓕, star (T v g) * T' v' g ∂μ = c * ∏ τ, ⟪(v τ : M.H τ), (v' τ : M.H τ)⟫_ℂ

[def] Formalism.IndefR.Lev.IsBaseFrame  (Formalism/LocalToGlobal/IndefiniteReal/SubgroupCharExtensionOneApply.lean:80-84, dom=1)
    80| def IsBaseFrame (V : HSp D) (β : GL (Fin V.rank) (EAf D)) (Λ : Submodule (𝓞 D.host.E) (Fin V.rank → D.host.E)) (N : ℕ) :
    81|     Prop :=
    82|   Formalism.L2.DIV.IsFrame β Λ ∧ Formalism.L2.Herm.dualL D.sp.cm V Λ = Λ ∧ 0 < N ∧
    83|     (∀ x ∈ L0c D V, (N : D.host.E) • x ∈ Λ) ∧ ∀ x ∈ Λ, (N : D.host.E) • x ∈ L0c D V
```

#### `res:P6.S4.R05.D3`
```lean
[structure] Formalism.IndefR.Datum.IsWeilDatumO  (Formalism/LocalToGlobal/IndefiniteReal/LocalNewformFunction.lean:53-76, dom=1)
    69|   om_unit : ∀ (μ : Measure (WO S T)) (𝓕 : Set (WO S T)), μ.IsAddHaarMeasure →
    70|     IsAddFundamentalDomain (ratL T S) 𝓕 μ → ∀ p f, IsThetaFunO ψ S T f →
    71|       ∫⁻ w in 𝓕, ‖om p f w‖ₑ ^ 2 ∂μ = ∫⁻ w in 𝓕, ‖f w‖ₑ ^ 2 ∂μ
    72|   om_split : ∀ e, IsSplitIdem D e → ∀ g h, SuppAt e S g → SuppAt e T h → ∀ x y, IsDetAt e S g x → IsDetAt e T h y →
    73|     ∃ r : ℝ, 0 < r ∧ ∀ ℓ : (WO S T → ℂ) →ₗ[ℂ] ℂ,
    74|       (∀ u : WO S T, (∀ i j, cA D e * u i j = u i j) → ∀ f, IsThetaFunO ψ S T f → ℓ (heisO ψ S T u f) = ℓ f) →
    75|       ∀ f, IsThetaFunO ψ S T f → ℓ (om (g, h) f) = (r : ℂ) * (splitFacO χS χT x y : ℂ) * ℓ f

[def] Formalism.IndefR.Datum.IsFockVacAt  (Formalism/LocalToGlobal/IndefiniteReal/LocalNewformFunction.lean:143-146, dom=1)
   143| def IsFockVacAt (hs : Mx D m n → (Mx D m n → ℂ) → (Mx D m n → ℂ)) (θ : InfFam D) (τ : D.what₂.Tau)
   144|     (J : Matrix (Fin m) (Fin n) ℂ → Matrix (Fin m) (Fin n) ℂ) (f : Mx D m n → ℂ) : Prop :=
   145|   ∀ z, annih hs θ τ J z f = 0
```

#### `res:P6.S4.R05.L4`
```lean
[theorem] GlobalTheory.T.downwardThetaLift_eigenform_is_eigenform  (Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/DownwardThetaLiftEigenformIsEigenformStatement.lean:17-19, dom=1)
    17| theorem _root_.GlobalTheory.T.downwardThetaLift_eigenform_is_eigenform : GlobalTheory.Hk3.HoweUnram → ∀ (D : D7) (G : Type) [Group G] [Fintype G] (Pl0 T : Type) (A : FamIn D.what₂.LL G Pl0 T D.R.m) (Ks : Type) [Field Ks] [NumberField Ks] [Algebra Ks D.what₂.LL] (R : RealDat D A Ks) (F : Face D A), GlobalTheory.LiftRows.Given R F → R.FullP → ∀ i t, DownEig R i t
```

#### `res:P6.S4.R05.L9` and `res:P6.S4.R05.L10`
```lean
[def] GlobalTheory.DownLift.GenFinite.avgW  (Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/HeisOAdd.lean:41-44, dom=1)
    41| def avgW (R : RealDat D A Ks) (i : Fin D.R.m) (t : T) (PP : R.Pg) (a : Fin D.R.r → kP PP.1) (tr : Bool) (ε : ℤ)
    42|     (κ : G → GA D (Vc D i)) (f : WO (Vc D i) (Wc D i) → ℂ) : WO (Vc D i) (Wc D i) → ℂ :=
    43|   ∑ g, (mirC R i PP a tr ε g * (levChi (Vc D i) (R.βV i) (flagL (R.datVt i t)) (κ g))⁻¹) • R.ωP i t ((κ g)⁻¹, 1) f

[def] GlobalTheory.DownLift.GenFinite.IsLifts  (Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/HeisOAdd.lean:38-40, dom=1)
    38| def IsLifts (R : RealDat D A Ks) (i : Fin D.R.m) (t : T) (κ : G → GA D (Vc D i)) : Prop :=
    39|   ∀ g, IsLevelLift (Vc D i) (R.βV i) (R.datVt i t) (R.eG g) (κ g)

[def] GlobalTheory.DownLift.GenFinite.OffPl  (Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/DropPlInsert.lean:19-22, dom=1)
    19| def OffPl {S T' : HSp D} (Sb : Finset (HeightOneSpectrum (𝓞 D.host.F))) (u : WO S T') : Prop :=
    20|   u.map (infPart D) = 0 ∧
    21|     ∀ v ∈ Sb, ∀ ε, IsPlaceIdem D v ε → ∀ i j, algebraMap (AF D.host.F) (AE D) ε * u i j = 0
```

## PROOF REVIEW

All 97 `\Lean` declarations and all 87 unique `\LeanRef` declarations in `P6_S4_b.tex` were verified to exist in the Lean index; all `\cref`/`\ref`/`\eqref` targets resolve in `P6_S4_b.tex`, `label_index.tsv`, or `P4_S5.tex` (`eq:P4S5.stepPar`). Proof bodies of `nonVan_of_downNe` (L3), `downEig` and `unrCorr_all` (L4), `gen_of_type_clean` and `mem_span_gen_of_step` (L10), `genInf`, `genFin`, `goodMem_of_given`, `goodNoChi` (L5), `typeNZ_of_nonVan_gen` (L6), and `liftInj_nonVan_typeNZ_of_hypotheses_alt` / `liftRows_injective_and_typeProperties_of_nonvanishing` / `Sat.saturated` (R05) were read and match the printed proofs with no disguised outlines. All heavy `\LeanRef` pointers (`dom >= 20`) correspond either to classical results explicitly cited in Appendix A (`res:A.5.20`, `res:A.5.21`~(c), `res:A.5.25`, `res:A.6.1`, `res:A.6.2`) or to arguments written out in full in the text (`L8`, `L9`, `L5`).

Findings (describing the closer's text before referee repair):

1. **`res:P6.S4.R05.L4`** — **severity: `blocker`**
   - *Issue*: Statement omitted Howe's lemma (`GlobalTheory.Hk3.HoweUnram`) from the hypotheses of part (iii), whereas `GlobalTheory.DownEigen.downEig` takes `GlobalTheory.Hk3.HoweUnram` and uses it via `sphCorr_of_inert`:
     ```lean
     [theorem] GlobalTheory.DownEigen.downEig  (Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/DownwardThetaLiftEigenformIsEigenform.lean:177-286, dom=15)
        177| theorem downEig : GlobalTheory.Hk3.HoweUnram → ∀ (D : D7) ...
        208|     have hcorr := GlobalTheory.Hk3.CorrInert.sphCorr_of_inert hH R.ψ _ _ _ _ _ P (hC.thP.ωP i t) hc hfx
     ```
   - *Fix applied*: Added `(iii)` to the scope of the Howe's lemma assumption in L4. Verified downstream callers (`res:P6.S4.R05` already assumes Howe's lemma; `res:P6.S4.R05.L7` assumes L4(i)--(iv) abstractly), so no downstream proof breaks.

2. **`res:P6.S4.R05.D2`** — **severity: `blocker`**
   - *Issue*: Misstated `lowT` (`lowKSub`, the lowest $K$-type submodule) as "lowest-weight vectors/tensors" in (G2e)(4),(6), omitted `IntegrableOn` from `IsMultIP` in (G2c)(8), and clashed on $\Sigma$ with Satake families. (Verbatim Lean evidence above.)
   - *Fix applied*: Repaired all four items in `res:P6.S4.R05.D2`.

3. **`res:P6.S4.R05.D1`** — **severity: `blocker`**
   - *Issue*: Misstated `MMap` in D1(f) as "multilinear maps on $\mathrm{Sm}(M)$" omitting the codomain $\U(V)(\A)\to\C$ and confusing $\prod_\tau H^\infty_\tau$ with $\mathrm{Sm}(M)$; clashed on $\Sigma$; minor precision issues in `CSD.pair` and `HeckeTie`. (Verbatim Lean evidence above.)
   - *Fix applied*: Repaired all items in `res:P6.S4.R05.D1`.

4. **`res:P6.S4.R05.D3`** — **severity: `major`**
   - *Issue*: Symbol clash on $\Sigma$ in (W3); (W1) added "covolume-one" restriction absent from `IsWeilDatumO.om_unit` and omitted positive real scalar $r>0$ in `om_split`; (W3) cited `res:P6.S3.R01`~(9) (requiring $\phi\ne0$) for `IsFockVacAt`. (Verbatim Lean evidence above.)
   - *Fix applied*: Repaired all items in `res:P6.S4.R05.D3`.

5. **`res:P6.S4.R05.L9`** — **severity: `major`**
   - *Issue*: Symbol clash on $\Sigma$ for the finite place set of $\Ep$; undefined $\chi'(\kappa_g)$ and lifts $\kappa_g$ in the definition of "clean on $\Sigma$" with a forward reference to the proof of `res:P6.S4.R05.L5`~(ii); notation $u_w=0$ ($w\in\Sigma$) mixing places of $E$ and $\Ep$. (Verbatim Lean evidence above.)
   - *Fix applied*: Renamed $\Sigma\to\Sigma_{\rm f}$ in preamble, L9 statement, and L9 proof; defined $\chi^{\rm lev}=\chi_J$, $\chi'=\chi_{Q_{\rm env}}$, and lifts $\kappa_g\in Q_{\rm env}$ before L9; fixed $u_v=0$ ($v\in\Sigma_{\rm f}$) and $u_{v'}=0$ ($v'\in\Sigma_{\rm f}\smallsetminus\{v\}$).

6. **`res:P6.S4.R05.L10`** — **severity: `major`**
   - *Issue*: Used undefined $\chi'(\kappa_g)$ and "all lifts $\kappa_g$" prior to line 895. (Verbatim Lean evidence above.)
   - *Fix applied*: Defined $\chi'$ and lifts $\kappa_g$ before L9 and explicitly recalled them in L10's statement; updated $\Sigma\to\Sigma_{\rm f}$ in L10's proof.

7. **`res:P6.S4.R05.L5` (proof of (i))** — **severity: `minor`**
   - *Issue*: Line 853 wrote "For a lowest-weight tensor $\mathsf v$" instead of "For a lowest $K$-type tensor $\mathsf v$", matching `LowT (R.MW i (sg0 D A))` in `thP_thF`.
   - *Fix applied*: Corrected to "lowest $K$-type tensor $\mathsf v$".

8. **`res:P6.S4.R05.ledger`** — **severity: `minor`**
   - *Issue*: Closer converted `res:P6.S4.R05.ledger` from `[Ledger]` to `[Note]` without listing it in `## CHANGED OR ADDED RESULTS` of `closure.md`.
   - *Fix applied*: Verified no dangling cross-file references (`P6_S5_a.tex:487`, `P11_S5_d.tex:544`, `P16_S15.tex:56` still resolve) and included it in `## CHANGED OR ADDED RESULTS` below.

## LEDGER REMARKS

none

(The former `Ledger` remark `\label{res:P6.S4.R05.ledger}` is now a 1-sentence `[Note]` remark; all definitional items formerly open in it are now stated completely and faithfully in `res:P6.S4.R05.D1`--`D3`, and all proofs in `P6_S4_b.tex` are genuinely complete.)

## CHANGED OR ADDED RESULTS

- `res:P6.S4.R05.D1`
- `res:P6.S4.R05.D2`
- `res:P6.S4.R05.D3`
- `res:P6.S4.R05.L3`
- `res:P6.S4.R05.L4`
- `res:P6.S4.R05.L5`
- `res:P6.S4.R05.L6`
- `res:P6.S4.R05.L9`
- `res:P6.S4.R05.L10`
- `res:P6.S4.R05`
- `res:P6.S4.R05.ledger`

## CHANGED BY THE REFEREE

- `res:P6.S4.R05.D1`
- `res:P6.S4.R05.D2`
- `res:P6.S4.R05.D3`
- `res:P6.S4.R05.L4`
- `res:P6.S4.R05.L9`
- `res:P6.S4.R05.L10`

## REQUESTS TO OTHER FILES

- `P6_S4_a.tex` (`rem:P6.S4.R03.ledger`~(ii)), `P6_S5_a.tex` (`rem:P6S5a.ledgerR05`, line 487), and `P11_S5_d.tex` (line 544): real data, family data, faces, standing conditions (G1)--(G7), and full Weil representations (W1)--(W3) are now stated completely in `res:P6.S4.R05.D1`--`D3`; those cross-references to `res:P6.S4.R05.ledger` can be redirected to `res:P6.S4.R05.D1,res:P6.S4.R05.D2,res:P6.S4.R05.D3` (the label `res:P6.S4.R05.ledger` remains on the `[Note]` remark so no reference dangles in the meantime).
