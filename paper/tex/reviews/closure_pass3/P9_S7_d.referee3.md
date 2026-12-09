# Pass 3 Referee Report: `P9_S7_d`

Independent blind-unfolding referee audit of Pass 3 on `E:/Riemann Hypothesis/paper/tex/sections/P9_S7_d.tex` (blind unfolding notes written first in `E:/Riemann Hypothesis/paper/tex/build/scratch_ref3_P9_S7_d/blind_lean_notes.md`). Post-repair build `P9_S7_d_g`: **OK, 51 pages**, `0` undefined control sequences, `0` multiply defined labels, `0` overfull boxes > 10pt (max `0pt`), `0` `Missing character` lines in `main.log`, `0` non-ASCII bytes, pure CRLF line endings; all `368` `\Lean`/`\LeanRef` entries verified in `decls.sqlite`; all `127` `\cref` targets resolve locally or in `label_index.tsv`; `0` deleted non-Ledger labels, `0` lost `\Origin`/`\Lean` lines.

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| `res:P9.S7.R15.L10` | `GlobalTheory.CompanionTheory.Ar.Flat.exists_logPeriods_isRiem` | EXACT | Matches `exists_logPeriods_isRiem` and unfolded `BdryChart`, `BdryChart.IsVal`, `BdryChart.IsRiem`, `LogPeriods`, `punct`, `logCover`, `expCover`, `hermForm`, `IsHodgeGram` field-by-field. | none |
| `res:P9.S7.R15.L11` | `GlobalTheory.CompanionTheory.Ar.Flat.logPeriods_subframe_det_bounds` | EXACT | Matches `logPeriods_subframe_det_bounds` plus the correctly proved stronger form `(in fact N = m)` (verified at `LogPeriodsSubframeDetBounds.lean:136`). | none |
| `res:P9.S7.R15.L12` | `GlobalTheory.T.hodge_gram_bound_near_boundary` | EXACT | Matches `hodge_gram_bound_near_boundary` field-by-field (both existence and upper/lower determinant bounds). | none |
| `res:P9.S7.R15.L7` | `GlobalTheory.T.flat_zero_from_resolution_and_gaga` | WRONG | Parenthetical definition of "flat on $Z$" in (i) claimed $(a_0, b_0)$ are "wedge generators of the $\tau$- and $\bar\tau$-eigen-determinant lattices", omitting the common point-dependent scalar $\alpha_x \in \Omega^\times$ of `IsLineGenOn`/`IsCoeffAt` (individual eigen-determinant lattices are not globally trivial; only $a_0 \otimes b_0^{-1}$ generates $\bigwedge^p \mathcal{L}_\tau \otimes (\bigwedge^q \mathcal{L}_{\bar\tau})^\vee$). | Rewrote parenthetical in (i) to match `IsLineGenOn`/`IsCoeffAt` verbatim (naming $\mathcal{L}_\tau, \mathcal{L}_{\bar\tau}$ in place). |
| `res:P9.S7.R15.L7.Rem` | `(NONE)` | DEVIATION | Referenced "item (ii) of \cref{res:P9.S6.R11.Rem}", which is stale (`P9_S6_c.tex` already converted `res:P9.S6.R11.Rem` to a 1-sentence `[Note]` remark without numbered items). | Changed to "(the same estimate is also referenced in \cref{res:P9.S6.R11.Rem})". |
| `res:P9.S7.R15.L13` | `GlobalTheory.T.primitive_derivation_pairing` | EXACT | Matches `primitive_derivation_pairing` clause-by-clause. | none |
| `res:P9.S7.R15.L14` | `GlobalTheory.T.exists_free_basis_of_kernel_rank_le_norm_valuation` | EXACT | Matches `exists_free_basis_of_kernel_rank_le_norm_valuation` clause-by-clause. | none |
| `res:P9.S7.R15.L15` | `GlobalTheory.T.germ_system_height_free` | WRONG | Hypothesis (i) invoked "the power-function property" defined in preamble (a) as "the $n$-th power map of $G$ induces a bijection on global sections of $\cO_G$", whereas Lean's `PowFns t` is bijectivity of $\Gamma(X, \cO_X) \to \Gamma(G^{\times_X n}, \cO_{G^{\times_X n}})$ for the $n$-fold fibre power `Out.powObj t.G n`. Preamble (a) also added extraneous "rigidified" to `GeomPF`. | Renamed to "fibre-power function property" with the exact fibre-power definition in preamble (a), `L15`(i), `L15` Step 1, and `L17` Step 2; dropped "rigidified" in `GeomPF`. |
| `res:P9.S7.R15.L16` | `GlobalTheory.T.split_hermitian_generators_exist` | EXACT | Matches `split_hermitian_generators_exist` and unfolded `ACurve`, `ConjData`, `deg`, `quot` field-by-field. | none |
| `res:P9.S7.R15.L17` | `GlobalTheory.T.eigen_line_p_adic_bound` | DEVIATION | Conclusion invoked "numerically trivial at $(\sigma, \iota(\beta(\varpi)))$", defined in preamble (b) conditionally ("if $e$ generates ... and $f_i$ generates ..., then ...") rather than existentially (`∃ e f r`) as in `FibreCurve.HasDeg`, making the printed conclusion strictly weaker than `HodgeLat.DegZero`. | Rewrote the degree-$0$ definition in preamble (b) existentially to match `FibreCurve.HasDeg`, and clarified in `L17` that geometric connectedness of $Z$ is not required. |
| `res:P9.S7.R15.L18` | `GlobalTheory.T.valuation_lattice_matrix_reduction` | EXACT | Matches `valuation_lattice_matrix_reduction` and unfolded `freeLattice`, `kerFil`, `IsLatticeBasis`, `eigenQuot` field-by-field. | none |
| `res:P9.S7.R15.L19` | `GlobalTheory.T.cm_type_valuation_embedding` | EXACT | Matches `cm_type_valuation_embedding`, including exact quantifier order ($\exists \gamma \in C^\times$ outside $\forall (W, \dots, A)$) and unfolded `HT.IsFreeOn`, `HT.eigSp`, `HT.eigSub`, `HT.eigQuot`, `IsAdapted`. | none |
| `res:P9.S7.R15.L8` | `GlobalTheory.T.finite_constant_all_holds` | EXACT | Matches `FinConstAll` / `FinConstFor` and unfolded `HasFinNorm`, `IsIntFrame`, `Model.SplitFibres`, `Model.N3`. | none (statement unchanged; proof repaired in Step 2) |
| `res:P9.S7.R15.L8.Rem` | `(NONE)` | EXACT | Accurate 1-sentence `[Note]` remark pointing to `L13`--`L19` and Step 3 (0 open Ledger items remain). | none |
| `res:P9.S7.R15.L6` | `(NONE)` | EXACT | Accurate cross-reference remark recording that all three subsystems `L7`--`L9` (supported by `L10`--`L19`) are proved on the page. | none |

### Verbatim `rhq.py` Evidence for DEVIATION and WRONG Verdicts

#### 1. `res:P9.S7.R15.L7` (WRONG)
```lean
[def] GlobalTheory.CompanionTheory.Ar.Flat.FlatLineGenerator  (Development/AutomorphicSpectrum/Statements/GeometryStatements/FlatLineGenerator.lean:18-20, dom=1)
    18| def FlatLineGenerator : Prop :=
    19|   ∀ (E : Type) [Field E] [NumberField E] [IsCMField E] (H : Host E) (D : Datum H) (l : Level H) (Xo : Moduli D l) (c : Coeff l) (O : Type) [CommRing O] (β : O →+* c.F) (Y : Model Xo c β) (U : Set (Xo.XF c)) (Z : CptOver Y U) (τ : E →+* ℂ), (Function.Injective β ∧ IsNoetherianRing O ∧ ∀ x : c.F, ∃ a b : O, β b ≠ 0 ∧ x * β b = β a) → 1 ≤ D.p + D.q → τ (H.rt : E) = H.rt0 → Z.IsGeom → ∃ φ : FrameFn Xo c, IsLineFn U τ φ ∧ FlatOnModel Z τ φ ∧ ∀ φ' : FrameFn Xo c, IsLineFn U τ φ' → FlatOnModel Z τ φ' → ∃ x : c.F, x ≠ 0 ∧ ∀ (F : Type) [Field F] (βF : c.F →+* F) y v w, IsFramed U τ βF y v w → φ' F y v w = βF x * φ F y v w
```
```lean
Development/AutomorphicSpectrum/Definitions/GlobalGeometry/IsFlatAnIffIsConstMul.lean
   164| def FlatOnModel {Y : Model Xo c β} {U : Set (Xo.XF c)} (Z : CptOver Y U) (τ : E →+* ℂ) (φ : FrameFn Xo c) : Prop :=
   165|   IsLineFn U τ φ ∧ ∃ (a : ⋀[Z.Ω]^D.p Z.V) (b : ⋀[Z.Ω]^D.q Z.V),
   166|     IsLineGenOn (Z.eig τ) (Z.eig (ComplexEmbedding.conjugate τ)) D.p D.q a b Z.genFib ∧ Represents Y U τ Z.M a b φ
```
```lean
Development/AutomorphicSpectrum/Definitions/GlobalGeometry/IsLineGenOn.lean
    13| def IsCoeffAt (A B : Lat ξ E) (p q : ℕ) (a : ⋀[Ω]^p E) (b : ⋀[Ω]^q E) (x : Cpt ξ) (f : Ω) : Prop :=
    14|   ∃ α β : Ω, α ≠ 0 ∧ β ≠ 0 ∧ A.wedge p x = Submodule.span (regAt ξ x) {α • a} ∧
    15|     B.wedge q x = Submodule.span (regAt ξ x) {β • b} ∧ f * α = β
    16|
    17| def IsLineGenOn (A B : Lat ξ E) (p q : ℕ) (a : ⋀[Ω]^p E) (b : ⋀[Ω]^q E) (T : Set (Cpt ξ)) : Prop :=
    18|   a ≠ 0 ∧ b ≠ 0 ∧ ∀ x ∈ T, IsCoeffAt A B p q a b x 1
```

#### 2. `res:P9.S7.R15.L15` (WRONG)
```lean
[theorem] GlobalTheory.T.germ_system_height_free  (Development/AutomorphicSpectrum/Proofs/GeometryProofs/GermSystemHeightFreeStatement.lean:11-13, dom=533)
    11| theorem _root_.GlobalTheory.T.germ_system_height_free : ∀ (E : Type) [Field E] [NumberField E] [IsCMField E] (H : Host E) [StarRing (𝓞 E)], (∀ a : 𝓞 E, star a = H.bar a) → ∀ (X : Scheme.{0}) (t : SAB H X) (Ω : Type) [Field Ω] [CharZero Ω] (ξ : Sp Ω ⟶ X) (d r : ℕ) (M : LieModel t.G ξ (Fin d → Ω)) (S : GermSys t ξ M), PowFns t → IsCptGen ξ → HChar S.g₀.B r → (∀ (q : Cpt ξ) (p : ℕ), p.Prime → (p : X.residueField q.1) = 0 → FibPF t q.1) → ∀ q : Cpt ξ, HFree (S.g q).B r
```
```lean
Development/AutomorphicSpectrum/Definitions/GlobalGeometry/ToFirst.lean
    34| def PowFns (t : SAB H X0) : Prop := ∀ n, Function.Bijective (Out.powObj t.G n).hom.appTop.hom
    36| def GeomPF (t : SAB H X0) {k : Type} [Field k] (x : Sp k ⟶ X0) : Prop :=
    37|   ∃ (T : TorusExtension ((Over.pullback x).obj t.G)) (M : LB T.B.left),
    38|     letI := T.grpB
    39|     M.IsLB ∧ Out.KTriv T.B M ∧ LBIso (t.PP.L.pull (pullback.fst t.G.hom x)) (M.pull T.q.left)
```
```lean
[def] ReciprocityTheory.ChartRestriction.G.Out.powObj  (ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ExtensionDescent/DegProd.lean:60-63, dom=1)
    60| def powObj (G : Over S) : ℕ → Over S
    61|   | 0 => 𝟙_ (Over S)
    62|   | n + 1 => G ⊗ powObj G n
```

#### 3. `res:P9.S7.R15.L17` (DEVIATION)
```lean
[theorem] GlobalTheory.T.eigen_line_p_adic_bound  (Development/AutomorphicSpectrum/Proofs/GeometryProofs/EigenLinePAdicBoundStatement.lean:11-13, dom=9)
    11| theorem _root_.GlobalTheory.T.eigen_line_p_adic_bound : ∀ (E : Type) [Field E] [NumberField E] [IsCMField E] (H : Host E) (D : Datum H) (l : Level H) (Xo : Moduli D l) (c : Coeff l) (O : Type) [CommRing O] [IsDomain O] [IsDiscreteValuationRing O] (β : O →+* c.F) (Y : Model Xo c β) (U : Set (Xo.XF c)) (Z : CptOver Y U) (τ : E →+* ℂ) (ϖ : O) (p : ℕ), Irreducible ϖ → p.Prime → ϖ ∣ (p : O) → Function.Injective β → (∀ x : c.F, x ∈ β.range ∨ x⁻¹ ∈ β.range) → Y.SplitFibres → Y.N3 → ∃ 𝓗 : HodgeLat Z.M.lat Z.ρ H.bar (D.p + D.q), ∀ σ : E →+* Z.Ω, 𝓗.DegZero σ (Z.inc (β ϖ))
```
```lean
Development/AutomorphicSpectrum/Definitions/GlobalGeometry/LinearIndependentEigProj.lean
    39| def HodgeLat.DegZero (𝓗 : HodgeLat L ρ bar r) (σ : E →+* Ω) (ϖ : Ω) : Prop :=
    40|   ∀ u : Fin r → V × Module.Dual Ω V, LinearIndependent Ω u →
    41|     Submodule.span Ω (Set.range u) = HT.eigSp 𝓗.ρH σ → NumTrivMod (detLat (𝓗.quot σ) u) ϖ
```
```lean
Development/AutomorphicSpectrum/Definitions/GlobalGeometry/GenericCentreSpecializes.lean
    41| def FibreCurve.HasDeg {ξ : Spec (CommRingCat.of Ω) ⟶ X} {ϖ : Ω} (Γ : FibreCurve ξ ϖ) (L : Lat ξ Ω) (d : ℤ) : Prop :=
    42|   ∃ (e : Ω) (f : Γ.C.I → Ω) (r : Γ.C.I → Γ.κ), L.IsGenAt ⟨centre Γ.η, Γ.η_spec⟩ e ∧
    43|     (∀ i, ∃ h : genPt ξ ⤳ centre (Γ.z i), L.IsGenAt ⟨centre (Γ.z i), h⟩ (f i)) ∧
    44|     (∀ i, r i ≠ 0 ∧ ValAt ξ Γ.η (e / f i) (r i)) ∧ {i | Γ.C.v i (r i) ≠ 1}.Finite ∧
    45|     ∑ᶠ i, (Γ.C.w i : ℤ) * (-WithZero.log (Γ.C.v i (r i))) = d
    47| def NumTrivMod {ξ : Spec (CommRingCat.of Ω) ⟶ X} (L : Lat ξ Ω) (ϖ : Ω) : Prop :=
    48|   ∀ Γ : FibreCurve ξ ϖ, Γ.HasDeg L 0
```

#### 4. `res:P9.S7.R15.L7.Rem` (DEVIATION)
In `P9_S6_c.tex`, `res:P9.S6.R11.Rem` is already a 1-sentence `[Note]` remark without an "item (ii)"; updated `res:P9.S7.R15.L7.Rem` accordingly.

---

## PROOF REVIEW

1. **`res:P9.S7.R15.L15` (and preamble (a)) — severity: `blocker` (repaired)**
   - **Issue**: Preamble (a) misdefined `PowFns t` as bijectivity of the $n$-th power map $[n] \colon G \to G$ on $\Gamma(G, \cO_G)$ instead of bijectivity of the structure morphism of the $n$-fold fibre power $G^{\times_X n} \to X$ on global regular functions (`Out.powObj t.G n`, verbatim above). This falsified hypothesis (i) of `L15` and its invocation in `L15` Step 1 and `L17` Step 2.
   - **Fix applied**: Corrected the definition in preamble (a) to the *fibre-power function property* ($\Gamma(X, \cO_X) \xrightarrow{\sim} \Gamma(G^{\times_X n}, \cO_{G^{\times_X n}})$), updated `L15`(i), `L15` Step 1, and `L17` Step 2, and removed the extraneous word "rigidified" from `GeomPF` in preamble (a).

2. **`res:P9.S7.R15.L7` — severity: `blocker` (repaired)**
   - **Issue**: Part (i) defined "flat on $Z$" via individual wedge generators $(a_0, b_0)$ of the $\tau$- and $\bar\tau$-eigen-determinant lattices, omitting the common scalar $\alpha_x \in \Omega^\times$ of `IsLineGenOn`/`IsCoeffAt` (verbatim above).
   - **Fix applied**: Replaced the parenthetical in `L7`(i) with the exact common-scalar formulation matching `IsLineGenOn` and Steps 3--4 of the proof.

3. **`res:P9.S7.R15.L17` (and preamble (b)) — severity: `major` (repaired)**
   - **Issue**: Preamble (b) expressed `FibreCurve.HasDeg` conditionally ("if $e$ generates ... and $f_i$ generates ..., then ...") rather than existentially (`∃ e f r`, verbatim above), weakening `HodgeLat.DegZero`.
   - **Fix applied**: Rewrote the degree-$0$ definition in preamble (b) existentially and noted in `L17` that geometric connectedness of $Z$ is not required.

4. **`res:P9.S7.R15.L8` (Step 2) — severity: `major` (repaired)**
   - **Issue**: Step 2 cited the 72-declaration `GlobalTheory.T.isConnected_zeroSet_uniformizer` purely as a `\LeanRef` without naming the classical theorem it formalizes (Zariski's connectedness theorem / Stein factorisation, EGA~III, Thm.~4.3.1), and omitted naming Zariski's lemma / `GlobalTheory.T.line_degree_special_fibre` for the constancy of order on the connected special fibre.
   - **Verbatim Lean evidence**:
     ```lean
     [theorem] GlobalTheory.T.isConnected_zeroSet_uniformizer  (Development/AutomorphicSpectrum/Proofs/GeometryProofs/IsConnectedZeroSetOfIsProperStatement.lean:6-8, dom=72)
          6| theorem _root_.GlobalTheory.T.isConnected_zeroSet_uniformizer : ∀ (X : Scheme.{0}) (Ω : Type) [Field Ω] (ξ : Spec (CommRingCat.of Ω) ⟶ X) (O : Type) [CommRing O] [IsDomain O] [IsDiscreteValuationRing O] [Algebra O Ω] (s : X ⟶ Spec (CommRingCat.of O)) [IsProper s] (ϖ : O), Irreducible ϖ → Function.Injective (algebraMap O Ω) → ξ ≫ s = Spec.map (CommRingCat.ofHom (algebraMap O Ω)) → IsCptGen ξ → ConstClosed O Ω → _root_.IsConnected (zeroSet ξ (algebraMap O Ω ϖ))
     [theorem] GlobalTheory.T.line_degree_special_fibre  (Development/AutomorphicSpectrum/Proofs/GeometryProofs/LineDegreeSpecialFibreStatement.lean:8-10, dom=28)
          8| theorem _root_.GlobalTheory.T.line_degree_special_fibre : ∀ (X : Scheme.{0}) (Ω : Type) [Field Ω] (ξ : Spec (CommRingCat.of Ω) ⟶ X) (O : Type) [CommRing O] [IsDomain O] [IsDiscreteValuationRing O] [Algebra O Ω] (s : X ⟶ Spec (CommRingCat.of O)) [IsProper s] (ϖ : O), Irreducible ϖ → Function.Injective (algebraMap O Ω) → ξ ≫ s = Spec.map (CommRingCat.ofHom (algebraMap O Ω)) → IsCptGen ξ → NormalCpt ξ → _root_.IsConnected (zeroSet ξ (algebraMap O Ω ϖ)) → ∀ (L : Lat ξ Ω) (σ : Ω), L.IsVB 1 ⊤ → NumTrivMod L (algebraMap O Ω ϖ) → (∀ p ∈ genFibre O ξ, L.IsGenAt p σ) → ∃ (M : ℕ) (a : ℤ), 0 < M ∧ ∀ p : Cpt ξ, OrderAt L σ (algebraMap O Ω ϖ) M a p
     ```
   - **Fix applied**: Cited Zariski's connectedness theorem / Stein factorisation (EGA~III, Thm.~4.3.1) alongside `isConnected_zeroSet_uniformizer` and Zariski's lemma alongside `line_degree_special_fibre` and `hodge_lattice_valuation_agree`.

5. **`res:P9.S7.R15.L7.Rem` — severity: `minor` (repaired)**
   - **Issue**: Stale sub-item reference to "item (ii) of \cref{res:P9.S6.R11.Rem}".
   - **Fix applied**: Updated to "(the same estimate is also referenced in \cref{res:P9.S6.R11.Rem})".

6. **`res:P9.S7.R15.L15` (Steps 1, 3, 4) — severity: `minor` (repaired)**
   - **Issue**: Step 1 briefly noted the $(1,1)$-bilinear matrix $Z$ without mentioning extraction of $(1,1)$-bilinear terms from the gauge relation for $\mathcal{P}_x \cong Q^* M_B$ (`FrGauge.frame_gauge`); Step 3 wrote "minimal" $T$ instead of "unique" $T$; Step 4 attributed the exact pairing identity $D(u)(T(z)) = z^T \mathrm{bil}(\mathrm{ad}_B(a))^T u$ to `proper_group_germ_finite_subscheme`, which states the zero-implication (the exact identity lives in its proof `KerGeom.kerHopf_geom`).
   - **Verbatim Lean evidence**:
     ```lean
     [theorem] GlobalTheory.T.proper_group_germ_finite_subscheme  (Development/AutomorphicSpectrum/Proofs/GeometryProofs/ProperGroupGermFiniteSubschemeStatement.lean:13-24, dom=60)
         21|         ∀ (u : LinearMap.ker (Matrix.toLin' (rho g.B a))) (z : LinearMap.ker (Matrix.toLin' (rho g.B (star a)))),
         22|           (z : Fin d → k) ⬝ᵥ (bil (g.B.ad a) 1 1).transpose.mulVec (u : Fin d → k) = 0 → D u (T z) = 0 := by
     ```
   - **Fix applied**: Clarified all three points in Steps 1, 3, and 4 (adding `\LeanRef{GlobalTheory.CompanionTheory.Ar.Flat.KerGeom.kerHopf_geom}`).

7. **`res:P9.S7.R15.L17` (Step 1) — severity: `minor` (repaired)**
   - **Issue**: Step 1 wrote "a complete discrete valuation ring $R$ of characteristic $0$ with residue field $k_1$", whereas `ModelFibresPowerFree.lean:212-233` (`exists_complete_dvr`) yields a complete DVR $R$ whose residue field receives an embedding $s \colon k_1 \hookrightarrow \kappa(R)$.
   - **Verbatim Lean evidence**:
     ```lean
     Development/AutomorphicSpectrum/Proofs/GeometryProofs/ModelFibresPowerFree.lean
        212|   obtain ⟨R, iR, iD, iV, g, iL, s, hc, hg, hs⟩ := exists_complete_dvr (Y.X.presheaf.stalk z) hnf k
        233|   have key : spMap s ≫ Spec.map (CommRingCat.ofHom (algebraMap (Y.X.residueField z) k)) ≫
        234|       Y.X.fromSpecResidueField z = spMap (residue R) ≫ ξ := key_sq Y.X z k R g s hs
     ```
   - **Fix applied**: Changed to "whose residue field receives an embedding of $k_1$".

8. **`res:P9.S7.R15.L19` (Step 1) — severity: `minor` (repaired)**
   - **Issue**: Step 1 asserted existence of the separating idempotent and monogenic separator $\pi$ solely via `\LeanRef{GlobalTheory.T.statement_unavailable_one}` and `\LeanRef{PositivityTheory.Xgn.exists_monogenic_separating}` without stating the explicit construction.
   - **Verbatim Lean evidence**:
     ```lean
     Development/WeilBound/CoreStatements/TorusUniformisation/ChowMahlerFamilies/ExistsMonogenicSeparating.lean
        364|       ∀ s r, y s r = ∏ t ∈ K, (e r (A s) - e t (A s)) :=
        388|   refine ⟨∏ s ∈ Finset.univ.filter (fun s => s ∉ K), (1 - Ring.inverse (y s s) • y s),
     ```
   - **Fix applied**: Added two sentences constructing the separating idempotent $u = \prod_{s' \notin S}(1 - y_{s'}(s')^{-1} y_{s'})$ and choosing a uniformiser $\pi$ of $\mathfrak{p} = \sigma^{-1}(\mathfrak{m}_V)$ via Nakayama's lemma.

All remaining Pass-3 proofs (`L10`, `L11`, `L12`, `L7` Step 3, `L13`, `L14`, `L16`, `L18`, and `L8` Steps 1 and 3) were audited directly against their Lean proof bodies (`LogPeriodsRiemannForm.lean`, `LogPeriodsSubframeDetBounds.lean`, `HodgeGramBoundNearBoundary.lean`, `PrimitiveDerivationPairing.lean`, `KernelRankAlgebraicBound.lean`, `SplitHermitianGeneratorsExist.lean`, `ValuationLatticeMatrixReduction.lean`, `DvrAlphaDeterminantOrder.lean`, `CmTypeValuationEmbedding.lean`, `EigenLinePAdicBound.lean`, `HodgeLatticeValuationAgree.lean`, `EigenLinePAdicFrame.lean`) and verified mathematically sound with no disguised outlines.

---

## LEDGER REMARKS

none

---

## CHANGED OR ADDED RESULTS

- `res:P9.S7.R15.L10`
- `res:P9.S7.R15.L11`
- `res:P9.S7.R15.L12`
- `res:P9.S7.R15.L7`
- `res:P9.S7.R15.L7.Rem`
- `res:P9.S7.R15.L13`
- `res:P9.S7.R15.L14`
- `res:P9.S7.R15.L15`
- `res:P9.S7.R15.L16`
- `res:P9.S7.R15.L17`
- `res:P9.S7.R15.L18`
- `res:P9.S7.R15.L19`
- `res:P9.S7.R15.L8.Rem`
- `res:P9.S7.R15.L6`

---

## CHANGED BY THE REFEREE

- `res:P9.S7.R15.L7`
- `res:P9.S7.R15.L7.Rem`
- `res:P9.S7.R15.L15`
- `res:P9.S7.R15.L17`

---

## REQUESTS TO OTHER FILES

- Generated index files (`P16_S13_c.tex`, `P16_S15.tex`, `reviews/ledger_index.md`, `reviews/label_index.tsv`): on regeneration, add `res:P9.S7.R15.L10`--`L19` and remove `res:P9.S7.R15.L7.Rem` and `res:P9.S7.R15.L8.Rem` from open Ledger lists (both labels remain defined on 1-sentence `[Note]` remarks in `P9_S7_d.tex` with zero dangling references).
