# Pass 3 Referee Report: `P9_S4_b` (`P9.S4.R11`, `P9.S4.R12`, `P9.S4.R13`, `P9.S4.R09`)

Independent blind-unfolding Pass 3 Referee, 2026-12-05. Blind unfolding notes written strictly before inspecting `P9_S4_b.tex`, `P9_S4_b.closure.md`, or `P9_S4_b.evidence.md` at `E:/Riemann Hypothesis/paper/tex/build/scratch_ref3_P9_S4_b/blind_lean_notes.md` (1,489 lines, all 21 roots + 4 layers of structure/predicate definitions unfolded field by field).

- **Pre-repair statement audit (21 added lemmas):** `7 EXACT`, `3 DEVIATION`, `11 WRONG`, `0 NOT CHECKED`.
- **Pre-repair proof & citation audit (21 added proofs + 10 rewritten outer proofs + Ledger remarks):** `0 blockers`, `10 majors`, `3 minors`.
- **Post-repair verification:** `13` numbered statements directly edited (resolving all `14` `DEVIATION`/`WRONG` statements, as `res:P9.S4.R11.L18` inherits `res:P9.S4.R11.L17`'s repaired setup) and `13` proofs repaired. `build_section.py ... P9_S4_b.tex --name P9_S4_b_g`: **OK, 67 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt, 0 `Missing character` lines in `main.log`**, 53 expected external references (0 dangling against `label_index.tsv`), 0 non-ASCII characters, 0 Lean identifiers in printed statements, uniform CRLF (839 lines), 448/448 unique Lean names valid (`range_$\pi$_eq` = `range_π_eq`). `diff_changed_labels.py P9_S4_b`: 0 deleted non-Ledger labels, 0 lost `\Origin`/`\Lean` lines, Ledger remarks `3 -> 2` (`rem:P9.S4.R12.ledger` deleted; `rem:P9.S4.R11.ledger` and `rem:P9.S4.R09.ledger` preserved).

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| `res:P9.S4.R11.L10` | `GlobalTheory.T.thetaKeyFormula_normalCover_rational_thetaConstants` | WRONG | Undefined notions 'level-$m$ theta morphism' (`ThMap` with $(n+1)!$-homogenised elementary symmetric powers), 'level-$m$ theta constants' (`HasTh`), and 'rational model over $(F,\Omega)$' (`RatModel`). | Added unfolding paragraph before `L10` defining `HasTh`, `ThMap`, and `RatModel` field-by-field; clarified $\mathsf g=\lfloor\frac12[E:\Q]\rfloor(p_1+p_2)$ and `RatModel` hypotheses in `L10`. |
| `res:P9.S4.R11.L11` | `GlobalTheory.T.thetaTerm_coefficient_sq_eq_monomial_subfield` | WRONG | Falsely glossed `D.PsiEven` as `$\psi(\chi)^2=\tau(\chi,\chi)$` (actual Lean: `[-1]`-evenness $\psi(-\chi)\cdot\mathrm{sym}(c(\chi))=\psi(\chi)$; $\psi^2$ and $\tau$ live in different line bundles); $W_0$ not introduced as a commutative ring. | Replaced false gloss with exact `[-1]`-evenness formula $\psi(-\chi)\cdot\mathrm{sym}(c(\chi))=\psi(\chi)$ and declared $W_0$ as a commutative ring. |
| `res:P9.S4.R11.L12` | `GlobalTheory.T.abelianPart_descends_of_thetaTerms_ratios` | DEVIATION | Over-strengthened `DescAt` to assert a 'principally polarised abelian variety' and omitted the witnessing group scheme $B'/K$ with pullbacks $\pi_1,\pi_0$, bundle isomorphism $\pi_1^*D.L\cong\pi_0^*M_0$, and sections $c'(\chi)$ matching $D.c$ and $c_0$. | Rewrote conclusion of `L12` to unfold `GlobalTheory.USep.DescAt` field-by-field. |
| `res:P9.S4.R11.L13` | `GlobalTheory.T.mumford_family_from_regular_base_coordinates` | WRONG | Undefined 'lower unitary moduli base' (`UCanon.LowBase`) and '$M'$-divided pullback' (`UCanon.DivFrom`, omitting `mulDeg L.D M'`, $\varpi_0$-twist exponent $\prod_k s_k^{M'\varepsilon_k(e(y),\varpi_0 e(y))}$, and $\cO_E$-equivariance). | Added unfolding paragraph before `L13` unfolding `UCanon.LowBase`, `UCanon.DivFrom`, `UChart.Fam`, and `UCanon.Canon` field-by-field; aligned `L13` statement. |
| `res:P9.S4.R11.L14` | `GlobalTheory.T.classified_on_open_of_specialises_to_classified` | WRONG | Inherited undefined `LowBase`, `DivFrom`, and `UChart.Fam`, and referenced unbound symbols $e_1,e$. | Explicitly bound $e_1\colon P_1.D.X\xrightarrow{\sim}X_{\mathrm{low}}$, $e\colon C.P.D.X\xrightarrow{\sim}X_{\mathrm{low}}$, $b_L,b_C$ and referenced the unfolded notions before `L13`. |
| `res:P9.S4.R11.L15` | `GlobalTheory.T.canonical_data_rigid_along_stratum` | WRONG | Parenthetical gloss of `UCanon.Canon` omitted `DivFrom` (making statement false without it), `IsComplAt`, $\psi_{\mathrm{loc}}$, `base`, and `cone`; over-restricted $\varphi$ to an admissible polarisation fan instead of any $\cO_E$-invariant functional (`InvFun (𝓞 E)`). | Changed $\varphi$ to an $\cO_E$-invariant functional and referenced the complete unfolded definition of canonical monomial unitary family before `L13`. |
| `res:P9.S4.R11.L16` | `GlobalTheory.Desc.ampleDiv_closure_on_chart` | EXACT | Matches `GlobalTheory.Desc.ampleDiv_closure_on_chart` and all unfolded predicates (`AmpleDiv`, `PPull`, `PFF`, `IsGrpPullback`). | None (statement unchanged; proof repaired). |
| `res:P9.S4.R11.L17` | `GlobalTheory.T.nonempty_descentSeparatedEmbedding` | WRONG | Omitted mandatory `Desc.Chart` fields of `Desc.Setup`: `centre` ($\rho_x^{-1}(\mathfrak m_x)=x$), `etc` (\'etale completion), `unr` (formally unramified residue extension), `charZero` ($\operatorname{char} R_x=0$); omitted `IsGrpPullback` in `Common` and local-equation-$1$ `noVert` condition. | Added all missing fields (`centre`, `etc`, `unr`, `charZero`, `noVert`, `IsGrpPullback`) to `L17`. |
| `res:P9.S4.R11.L18` | `GlobalTheory.T.exists_localGroup_range_union_closedFibres` | WRONG | Inherited `L17`'s missing `centre` ($\rho_x^{-1}(\mathfrak m_x)=x$), without which the statement was literally false (e.g. $R=k[t]_{(t)}$, $f=t$, $R_x=\operatorname{Frac}(R)$), plus `L17`'s missing `etc`, `unr`, `charZero`, `IsGrpPullback`. | Resolved via the repair of `res:P9.S4.R11.L17` (which `L18` imports verbatim via 'In the setting of \cref{res:P9.S4.R11.L17}'); `L18`'s own clauses (`LocGrp`, $U_E$) match Lean verbatim. |
| `res:P9.S4.R12.L10` | `GlobalTheory.T.exists_weightZeroCocycle_eq_logDerivative_comb_add_coboundary` | WRONG | Undefined $P_0.B$ and $P_0.\mathcal L$ ($P_0$ not introduced until `L7` later in the file); stated $O$ acts 'on $X:=D_P.X$' instead of on the full degeneration datum $D_P$ (`oa : D_P.OAct O`). | Introduced $D_P=(P_0,X,c,\psi,\mathrm{cub},\mathrm{sym})$ with $P_0=(P_0.B,P_0.\mathcal L)$ and stated $O$-action on $D_P$. |
| `res:P9.S4.R12.L11` | `GlobalTheory.T.exists_connection_matrix_invariant_basis` | DEVIATION | Said 'In the setting of \cref{res:P9.S4.R12.L10}' (which fixes $(V_i),(U_{j_i}),z$) and inherited unbound $P_0$. | Restricted cross-reference to 'the first sentence of \cref{res:P9.S4.R12.L10}' (after repairing `L10`). |
| `res:P9.S4.R12.L12` | `GlobalTheory.T.exists_polynomial_defect_heatOperator_monomial` | WRONG | Undefined 'period defect' (`HasDefect`); forward-referenced `L7`(i) before `L7`; quantified $k\in\N$ instead of $k\ge 1$; inherited `L10` setting ambiguity. | Added unfolding paragraph before `L12` defining basic torus-invariant heat operators (`Heat`, `IsBasic`) and `HasDefect` explicitly; restricted to first sentence of `L10` and $k\ge 1$. |
| `res:P9.S4.R12.L13` | `GlobalTheory.T.exists_formalPoint_origin_smoothCommGroupScheme` | EXACT | Matches `GlobalTheory.T.exists_formalPoint_origin_smoothCommGroupScheme` and `valR` verbatim. | None. |
| `res:P9.S4.R12.L14` | `GlobalTheory.T.heatOperators_kodairaSpencer_formal_point_values` | EXACT | Matches `GlobalTheory.T.heatOperators_kodairaSpencer_formal_point_values`, `IsValue`, `ringOp`, `SecM`, `abLocus` verbatim. | None (statement unchanged; proof repaired). |
| `res:P9.S4.R12.L15` | `GlobalTheory.T.heatOperator_symbol_unique_principalPolarisation` | EXACT | Matches `GlobalTheory.T.heatOperator_symbol_unique_principalPolarisation` verbatim. | None (statement unchanged; proof repaired). |
| `res:P9.S4.R12.L16` | `GlobalTheory.T.heatOperators_symbol_zero_torsion_points_horizontal` | EXACT | Matches `GlobalTheory.T.heatOperators_symbol_zero_torsion_points_horizontal` verbatim. | None. |
| `res:P9.S4.R12.L17` | `GlobalTheory.T.unitPart_psi_tau_tangent_vector_variation` | EXACT | Matches `GlobalTheory.T.unitPart_psi_tau_tangent_vector_variation`, `IsUnitPart`, `IsUnitTau`, `Good`, `val`, `gm` verbatim. | None (statement unchanged; proof repaired). |
| `res:P9.S4.R09.L6` | `GlobalTheory.T.eighthPower_thetaCoefficient_eq_const_mul_monomial` | EXACT | Matches `GlobalTheory.T.eighthPower_thetaCoefficient_eq_const_mul_monomial` (including absence of an eighth power in the conclusion; `SharpRef`, `FromBase`, `TauIn`, `qW`, `IsE8`). | None. |
| `res:P9.S4.R09.L7` | `GlobalTheory.T.exists_degeneration_data_tautologicalChart_of_trait` | WRONG | Omitted crucial link that $U'$ uniformises $D'$ (`U' : Unif m_{V'} D' A' G'`); undefined `TChart.LowBase` and `TChart.DegFrom`; omitted $1$-parameter monomial periods in `Poinc.Trait F`. | Added unfolding paragraph before `L7` unfolding `Poinc.Trait`, `TChart.LowBase`, `TChart.DegFrom`, and `TChart.Taut` field-by-field; added 'by $D'$' in `L7`. |
| `res:P9.S4.R09.L8` | `GlobalTheory.T.exists_mumford_family` | DEVIATION | Gloss of `Taut` omitted `IsLocalHom (\psi|_{L.W})` and wrote ambiguous 'positive on $\Z^r\setminus\{0\}$'; gloss of `CanonOn` omitted `PFactor` polarisation-matching isomorphism $P\cong(\iota,\eta_{G'}(f_{\mathrm{tr}})\circ\iota)^*\Lambda(\mathcal L_{G'})$; `IsMumPol` omitted `IsCN R` and `Q.IsPos m_R`. | Referenced unfolded `TChart.Taut` before `L7` and added all missing clauses to `L8`(i)--(ii). |
| `res:P9.S4.R09.L9` | `GlobalTheory.T.trait_chart_generic_fibres_same` | WRONG | Omitted crucial link that $U'$ uniformises $D'$ (making the statement literally false because $C$ and $T$ were disconnected); inherited $n_0\ge 3$ odd from `L8` (not required in Lean `L9`); glossed `SameFib` as 'polarised abelian varieties' instead of group-scheme pullbacks intertwining $P_{\mathrm{univ}}$ and $P$. | Added 'by $D'$' linking $U'$ to $D'$, dropped unnecessary $n_0\ge 3$ odd, and unfolded `TChart.SameFib` verbatim. |

### Verbatim `rhq.py` Evidence for Every `DEVIATION` and `WRONG` Statement

#### `res:P9.S4.R11.L10` (WRONG before repair)

```lean
[theorem] GlobalTheory.T.thetaKeyFormula_normalCover_rational_thetaConstants  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/ThetaKeyFormulaNormalCoverRationalThetaConstantsStatement.lean:12-14, dom=147)
    12| theorem _root_.GlobalTheory.T.thetaKeyFormula_normalCover_rational_thetaConstants : ∀ (E : Type) [Field E] [NumberField E] [IsCMField E] (H : Host E) (Dw : Datum H) (l : Geo.Tor.Level H) (Xo : Moduli Dw l) (c : Coeff l) (o : Type) [CommRing o] (m n : ℕ) (f : Xo.XF c ⟶ PSpace o n), Odd m → 3 ≤ m → IsUnit (m : o) → n + 1 = m ^ (4 * (Module.finrank ℚ E / 2 * (Dw.p + Dw.q))) → ThMap Xo.univ.t.G Xo.univ.t.PP.L Xo.univ.t.PP.rig m (pullback.fst _ _ : Xo.XF c ⟶ Xo.X) f → ∀ (Y : Model Xo c (RingHom.id c.F)) (g : Y.X ⟶ PSpace o n), Y.j ≫ g = f → ∀ (Ω : Type) [Field Ω] [CharZero Ω] [Algebra c.F Ω] (M : RatModel c.F Ω) (π : M.Z ⟶ Y.X) (y : Sp Ω ⟶ Xo.XF c) (d : Fin (n + 1) → Ω), Geo.Tor.IsNormalScheme M.Z → M.pt ≫ π = y ≫ Y.j → HasTh Xo.univ.t.G Xo.univ.t.PP.L Xo.univ.t.PP.rig m (y ≫ pullback.fst _ _) d → LBIso ((lbPow ((ProjSpace.O1 o n).pull g) 8).pull π) ((lbPow (GlobalTheory.SiegelTor.hodge Y.t.G (Module.finrank ℚ E / 2 * (Dw.p + Dw.q))) (4 * (n + 1).factorial)).pull π) := by
    13|   first | exact @GlobalTheory.UMin.key_on_cover | exact GlobalTheory.UMin.key_on_cover | (intros; apply GlobalTheory.UMin.key_on_cover <;> assumption)
```


[def] GlobalTheory.UMin.ThMap  (Development/AbelianVarietyTheory/Definitions/Divisors/SymTupOne.lean:54-56, dom=1)
    54| def ThMap (m : ℕ) {o : Type} [CommRing o] {n : ℕ} {X : Scheme.{0}} (q : X ⟶ S) (f : X ⟶ PSpace o n) : Prop :=
    55|   ∀ (K : Type) [Field K] (x : Sp K ⟶ X) (c : Fin (n + 1) → K), HasTh G L ρ m (x ≫ q) c → PCrd (x ≫ f) (symTup c)
-- GlobalTheory.UMin.HasTh
[def] GlobalTheory.UMin.HasTh  (Development/AbelianVarietyTheory/Definitions/Divisors/SymTupOne.lean:43-45, dom=1)
    43| def HasTh (m : ℕ) {K : Type} [Field K] (x : Sp K ⟶ S) {N : ℕ} (c : Fin N → K) : Prop :=

[structure] GlobalTheory.ZH.RatModel  (Development/AbelianVarietyTheory/Definitions/Degenerations/InducedModelMorphismCompStructureMap.lean:58-72, dom=1)
    58| structure RatModel (o Ω : Type) [CommRing o] [Field Ω] [Algebra o Ω] where
    59| 
    60|   Z : Scheme.{0}
    61|   [integral : IsIntegral Z]
    62| 
    63|   s : Z ⟶ Sp o
    64|   sep : IsSeparated s
    65|   lft : LocallyOfFiniteType s
    66|   qc : QuasiCompact s
    67| 
    68|   pt : Sp Ω ⟶ Z
    69|   pt_s : pt ≫ s = spMap (algebraMap o Ω)
    70|   gen : Set.range pt = {genericPoint Z}
```

#### `res:P9.S4.R11.L11` (WRONG before repair)

```lean
[theorem] GlobalTheory.T.thetaTerm_coefficient_sq_eq_monomial_subfield  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/ThetaTermCoefficientSqEqMonomialSubfieldStatement.lean:12-14, dom=97)
    12| theorem _root_.GlobalTheory.T.thetaTerm_coefficient_sq_eq_monomial_subfield : ∀ (N₁ : ℕ), 2 ≤ N₁ → ∀ (V₁ : Type) [CommRing V₁] [IsDomain V₁] [IsLocalRing V₁], IsCN V₁ → (∀ m : ℕ, m ≠ 0 → IsUnit (m : V₁)) → ∀ (D : DegPre V₁), D.PsiEven → D.TauBimult → ∀ (X C : Type) [AddCommGroup X] (e : X ≃+ D.X) (u : X → C → V₁) (mo : X → V₁), (∀ mu, mo mu ≠ 0 ∧ ∃ c, IsUnit (u mu c)) → GlobalTheory.Poinc.Sep.IsThetaTerms D N₁ e (fun mu c => u mu c * mo mu) → ∀ (K : Type) [Field K] [IsAlgClosed K] (ev : V₁ →+* K) (k₀ : Subfield K), IsAlgClosed k₀ → ∀ (τ₀ : GlobalTheory.UChart.Gens D) (m N : ℕ) (s : Fin m ⊕ Fin N → V₁) (ε : Fin m ⊕ Fin N → LinearMap.BilinForm ℤ D.X), (∀ k, IsUnit (s (.inr k))) → GlobalTheory.UChart.TauIn D τ₀ (fun k => s (finSumFinEquiv.symm k)) (fun k => ε (finSumFinEquiv.symm k)) → (∀ mu, algebraMap V₁ (FractionRing V₁) (mo mu) ^ 2 = ∏ k, algebraMap V₁ (FractionRing V₁) (s (.inl k)) ^ ε (.inl k) (e mu) (e mu)) → ∀ (W₀ : Type) [CommRing W₀] (ib : W₀ →+* V₁), GlobalTheory.UChart.FromBase D τ₀ ib → (∀ a, ev (ib a) ∈ k₀) → ∀ mu c, ∃ r ∈ k₀, ev (u mu c) ^ 2 = r * ∏ k, ev (s (.inr k)) ^ ε (.inr k) (e mu) (e mu) := by
    13|   first | exact @GlobalTheory.USep.Coef.coef_sq_mem_monomial | exact GlobalTheory.USep.Coef.coef_sq_mem_monomial | (intros; apply GlobalTheory.USep.Coef.coef_sq_mem_monomial <;> assumption)
```


[def] ReciprocityTheory.ChartRestriction.G.Out.DegPre.PsiEven  (ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ExtensionDescent/ThickTransComp.lean:85-89, outside-cone)
    85| def PsiEven : Prop :=
    86|   ∀ χ : D.X, LB.Gen.Corr D.P.L _ _ _ _
    87|     (LB.mulGen D.P.L _ _ _ _ (D.psi (-χ)) (LB.pullGen D.P.L _ _ D.sym (D.xK χ)))
```

#### `res:P9.S4.R11.L12` (DEVIATION before repair)

```lean
[theorem] GlobalTheory.T.abelianPart_descends_of_thetaTerms_ratios  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/AbelianPartDescendsOfThetaTermsRatiosStatement.lean:12-14, dom=44)
    12| theorem _root_.GlobalTheory.T.abelianPart_descends_of_thetaTerms_ratios : ∀ (g n : ℕ), n.Prime → Odd n → ∃ j₀ : ℕ, ∀ j, j₀ ≤ j → ∀ (V₁ : Type) [CommRing V₁] [IsDomain V₁] [IsLocalRing V₁], IsCN V₁ → (∀ m : ℕ, m ≠ 0 → IsUnit (m : V₁)) → ∀ (D : DegPre V₁), D.P.g = g → ∀ (X C : Type) [AddCommGroup X] (e : X ≃+ D.X) (u : X → C → V₁) (mo : X → V₁), (∀ mu, mo mu ≠ 0 ∧ ∃ c, IsUnit (u mu c)) → GlobalTheory.Poinc.Sep.IsThetaTerms D ((n ^ j) ^ 2) e (fun mu c => u mu c * mo mu) → ∀ (K : Type) [Field K] [IsAlgClosed K] (ev : V₁ →+* K) (k₀ : Subfield K), IsAlgClosed k₀ → (∀ mu c c', IsUnit (u mu c') → ∃ r ∈ k₀, ev (u mu c) = r * ev (u mu c')) → DescAt D ev k₀ := by
    13|   first | exact @GlobalTheory.USep.descAt_of_thetaTerms | exact GlobalTheory.USep.descAt_of_thetaTerms | (intros; apply GlobalTheory.USep.descAt_of_thetaTerms <;> assumption)
```


[def] GlobalTheory.USep.DescAt  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/SepAtBIff.lean:48-54, dom=1)
    48| def DescAt {V : Type} [CommRing V] [IsDomain V] (Q : DegPre V) {K : Type} [Field K] (ev : V →+* K) (k₀ : Subfield K) : Prop :=
    49|   ∃ (B₀ : Over (Sp k₀)) (_ : GrpObj B₀) (_ : IsCommMonObj B₀) (M₀ : LB B₀.left) (c₀ : Q.X → (Sp k₀ ⟶ B₀.left))
    50|     (B' : Over (Sp K)) (_ : GrpObj B') (π₁ : B'.left ⟶ Q.P.A.left) (π₀ : B'.left ⟶ B₀.left)
    51|     (w : LB.Iso (Q.P.L.pull π₁) (M₀.pull π₀)) (c' : Q.X → (Sp K ⟶ B'.left)),
    52|     IsAbelianScheme B₀ ∧ M₀.IsLB ∧ IsGrpPullback B' Q.P.A (spMap ev) π₁ ∧ IsGrpPullback B' B₀ (spMap k₀.subtype) π₀ ∧
    53|     w.IsGen ∧ ∀ a, c' a ≫ B'.hom = 𝟙 _ ∧ c' a ≫ π₁ = spMap ev ≫ (Q.c a).left ∧ c' a ≫ π₀ = spMap k₀.subtype ≫ c₀ a
```
```

#### `res:P9.S4.R11.L13` (WRONG before repair)

```lean
[theorem] GlobalTheory.T.mumford_family_from_regular_base_coordinates  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/MumfordFamilyFromRegularBaseCoordinatesStatement.lean:10-12, dom=59)
    10| theorem _root_.GlobalTheory.T.mumford_family_from_regular_base_coordinates : ∀ {E : Type} [Field E] [NumberField E] [IsCMField E] {H : Host E} {D' : Datum H} {l : Geo.Tor.Level H} {c : Coeff l} (L : LowBase D' c) (R : Type) [CommRing R] [IsDomain R] [IsLocalRing R], GlobalTheory.Mum.Base R → ∀ (iw : L.W →+* R), Function.Injective iw → ∀ (m N : ℕ) (s : Fin m ⊕ Fin N → R) (ε : Fin m ⊕ Fin N → LinearMap.BilinForm ℤ L.D.X), (∀ k, ε k ∈ balForms H.bar L.D.X) → (∀ i, s (.inl i) ∈ maximalIdeal R ∧ s (.inl i) ≠ 0) → (∀ j, IsUnit (s (.inr j))) → (∀ i y, 0 ≤ ε (.inl i) y y) → (∀ y, y ≠ 0 → 0 < ∑ i, ε (.inl i) y y) → Nontrivial L.D.X → ∃ (t : SAB H (Sp R)) (P : PELUnif (maximalIdeal R) t) (e : P.D.toPre.X ≃ₗ[𝓞 E] L.D.X), DivFrom L P.D.toPre P.oD iw s ε e ∧ IsMonomial P.D.toPre (fun i => s (.inl i)) (fun i => (l.M' : ℤ) • pull e.toLinearMap (ε (.inl i))) := by
    11|   first | exact @GlobalTheory.UCanon.FamFrom.main | exact GlobalTheory.UCanon.FamFrom.main | (intros; apply GlobalTheory.UCanon.FamFrom.main <;> assumption)
```


[structure] GlobalTheory.UCanon.LowBase  (Development/AbelianVarietyTheory/Definitions/Divisors/HasRigidCoords.lean:38-73, dom=1)
    38| structure LowBase (D' : Datum H) {l : Geo.Tor.Level H} (c : Coeff l) where
    39| 
    40|   W : Type
    41|   [ring : CommRing W]
    42|   [dom : IsDomain W]
    43|   [reg : IsRegularLocalRing W]
    44| 
    45|   b : c.F →+* W
    46|   ft : b.EssFiniteType
    47| 
    48|   o : LowObj D' c b
    49| 
    50|   D : DegPre W
    51|   [mod : Module (𝓞 E) D.X]
    52| 
    53|   oa : letI := H.starRing; D.OAct (𝓞 E)
    54|   even : D.PsiEven
    55|   bimult : D.TauBimult
    56|   gen : ∀ y, PsiUnitOn D y Set.univ
    57|   w0 : letI := H.starRing; TraceFormTwistIso D oa H.w0
    58| 
    59|   φB : o.t.G.left ⟶ D.P.A.left
    60|   ab : IsAbPart o.t D oa φB
    61|   fineRed : ∀ (A : Type) [CommRing A] [IsReduced A] (f₁ f₂ : W →+* A), f₁.comp b = f₂.comp b →
    62|     ∀ (o' : LowObj D' c (f₁.comp b)) (m₁ : ObjMap o' o (spMap f₁)) (m₂ : ObjMap o' o (spMap f₂))
    63|       (x : D.X → (Sp A ⟶ o'.t.G.left)), (∀ y, x y ≫ m₁.toSABMap.φ ≫ φB = spMap f₁ ≫ (D.c y).left) →
    64|       (∀ y, x y ≫ m₂.toSABMap.φ ≫ φB = spMap f₂ ≫ (D.c y).left) → (∀ y, x y ≫ o'.t.G.hom = 𝟙 _) → f₁ = f₂
    65|   fineEps : ∀ (k : Type) [Field k] (f : W →+* DualNumber k) (o' : LowObj D' c (f.comp b)) (m₁ : ObjMap o' o (spMap f))
    66|       (m₂ : ObjMap o' o (spMap (GlobalTheory.RigChart.constHom f))) (x : D.X → (Sp (DualNumber k) ⟶ o'.t.G.left)),
    67|       (∀ y, x y ≫ m₁.toSABMap.φ ≫ φB = spMap f ≫ (D.c y).left) →
    68|       (∀ y, x y ≫ m₂.toSABMap.φ ≫ φB = spMap (GlobalTheory.RigChart.constHom f) ≫ (D.c y).left) →
    69|       (∀ y, x y ≫ o'.t.G.hom = 𝟙 _) → f = GlobalTheory.RigChart.constHom f
    70|   dim : letI := ((residue W).comp b).toAlgebra
    71|     ∃ a t : ℕ, ringKrullDim W = a ∧ Algebra.trdeg c.F (ResidueField W) = t ∧

[def] GlobalTheory.UCanon.DivFrom  (Development/AbelianVarietyTheory/Definitions/Divisors/HasRigidCoords.lean:76-85, dom=1)
    76| def DivFrom {D' : Datum H} {l : Geo.Tor.Level H} {c : Coeff l} (L : LowBase D' c) {V : Type} [CommRing V] [IsDomain V]
    77|     (Q : DegPre V) [Module (𝓞 E) Q.X] (oQ : letI := H.starRing; Q.OAct (𝓞 E)) (iw : L.W →+* V) {I : Type} [Fintype I]
    78|     (s : I → V) (ε : I → LinearMap.BilinForm ℤ L.D.X) (e : Q.X ≃ₗ[𝓞 E] L.D.X) : Prop :=
    79|   ∃ (g : Q.X → (FractionRing V)ˣ) (hD : IsPullDeg iw (mulDeg L.D l.M') (GlobalTheory.PolDeg.rescale Q g)),
    80|     (∀ y, (((g y)⁻¹ : (FractionRing V)ˣ) : FractionRing V) =
    81|       ∏ k, algebraMap V (FractionRing V) (s k) ^ ((l.M' : ℤ) * ε k (e y) (H.w0 • e y))) ∧
    82|     (∀ y : Q.X, hD.xe y = e y) ∧
    83|     (letI := H.starRing; ∀ x : 𝓞 E, (oQ.onB.act x).left ≫ hD.e.hom.left ≫ pullback.fst L.D.P.A.hom (specOf iw) =
```

#### `res:P9.S4.R11.L14` (WRONG before repair)

```lean
[theorem] GlobalTheory.T.classified_on_open_of_specialises_to_classified  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/ClassifiedOnOpenOfSpecialisesToClassifiedStatement.lean:10-12, dom=90)
    10| theorem _root_.GlobalTheory.T.classified_on_open_of_specialises_to_classified : ∀ {E : Type} [Field E] [NumberField E] [IsCMField E] {H : Host E} {Dw : Datum H} {l : Geo.Tor.Level H} (Xo : Moduli Dw l) (c : Coeff l) (φ : InvFun (𝓞 E)), ∀ (D' : Datum H) (L : LowBase D' c) (R V : Type) [CommRing R] [IsDomain R] [IsLocalRing R] [CommRing V] [IsDomain V] [IsLocalRing V], GlobalTheory.Mum.Base R → GlobalTheory.Mum.Base V → ∀ (C : Fam Xo c V) (t₁ : SAB H (Sp R)) (P₁ : PELUnif (maximalIdeal R) t₁) (iw : L.W →+* R) (θ : R →+* V), IsLocalHom θ → θ.comp (iw.comp L.b) = C.b → ∀ (m N : ℕ) (s : Fin m ⊕ Fin N → R) (ε : Fin m ⊕ Fin N → LinearMap.BilinForm ℤ L.D.X) (e₁ : P₁.D.toPre.X ≃ₗ[𝓞 E] L.D.X) (e : C.P.D.toPre.X ≃ₗ[𝓞 E] L.D.X), (∀ k, ε k ∈ balForms H.bar L.D.X) → (∀ i, θ (s (.inl i)) ≠ 0) → (∀ j, IsUnit (s (.inr j))) → DivFrom L P₁.D.toPre P₁.oD iw s ε e₁ → DivFrom L C.P.D.toPre C.P.oD (θ.comp iw) (fun k => θ (s k)) ε e → ∃ (y₁ : Sp (FractionRing R) ⟶ Xo.XF c) (yo : Sp (Localization.Away (∏ i, s (.inl i))) ⟶ Xo.XF c) (κ : Sp (FractionRing V) ⟶ Sp (Localization.Away (∏ i, s (.inl i)))), y₁ ≫ pullback.snd _ _ = jK R ≫ spMap (iw.comp L.b) ∧ GlobalTheory.UPoinc.GenOf Xo c y₁ t₁ ∧ (∀ g : Sp (FractionRing R) ⟶ Sp (Localization.Away (∏ i, s (.inl i))), g ≫ spMap (algebraMap R (Localization.Away (∏ i, s (.inl i)))) = jK R → g ≫ yo = y₁) ∧ κ ≫ spMap (algebraMap R (Localization.Away (∏ i, s (.inl i)))) = jK V ≫ spMap θ ∧ κ ≫ yo = C.y := by
    11|   first | exact @GlobalTheory.clsOpen | exact GlobalTheory.clsOpen | (intros; apply GlobalTheory.clsOpen <;> assumption)
```


[structure] GlobalTheory.UChart.Fam  (Development/AbelianVarietyTheory/Definitions/Divisors/ExistsMonoFamNontrivial.lean:43-54, dom=1)
    43| structure Fam (Xo : Moduli Dw l) (c : Coeff l) (R : Type) [CommRing R] [IsDomain R] [IsLocalRing R] where
    44| 
    45|   b : c.F →+* R
    46| 
    47|   t : SAB H (Sp R)
    48| 
    49|   P : PELUnif (maximalIdeal R) t
    50| 
    51|   y : Sp (FractionRing R) ⟶ Xo.XF c
    52|   y_over : y ≫ pullback.snd _ _ = jK R ≫ spMap b
```

#### `res:P9.S4.R11.L15` (WRONG before repair)

```lean
[theorem] GlobalTheory.T.canonical_data_rigid_along_stratum  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/CanonicalDataRigidAlongStratumStatement.lean:10-12, dom=59)
    10| theorem _root_.GlobalTheory.T.canonical_data_rigid_along_stratum : ∀ {E : Type} [Field E] [NumberField E] [IsCMField E] {H : Host E} {Dw : Datum H} {l : Geo.Tor.Level H} (Xo : Moduli Dw l) (c : Coeff l) (φ : InvFun (𝓞 E)), ∀ (R : Type) [CommRing R] [IsDomain R] [IsLocalRing R], GlobalTheory.Mum.Base R → ∀ (C : MonoFam Xo c φ R) (Cn : Canon C), GlobalTheory.RigChart.IsRigid C.P.D.toPre C.s (fun i => (l.M' : ℤ) • C.δ i) := by
    11|   first | exact @GlobalTheory.UCanon.isRigid_canon | exact GlobalTheory.UCanon.isRigid_canon | (intros; apply GlobalTheory.UCanon.isRigid_canon <;> assumption)
```


[structure] GlobalTheory.UCanon.Canon  (Development/AbelianVarietyTheory/Definitions/Divisors/HasRigidCoords.lean:89-112, dom=1)
    89| structure Canon (C : MonoFam Xo c φ R) where
    90| 
    91|   D' : Datum H
    92|   hp : D'.p + Module.finrank (𝓞 E) C.P.D.toPre.X = Dw.p
    93|   hq : D'.q + Module.finrank (𝓞 E) C.P.D.toPre.X = Dw.q
    94| 
    95|   L : LowBase D' c
    96| 
    97|   N : ℕ
    98| 
    99|   ε : Module.Basis (Fin C.m ⊕ Fin N) ℤ (balForms H.bar L.D.X)
   100| 
   101|   e : C.P.D.toPre.X ≃ₗ[𝓞 E] L.D.X
   102|   cone : ∀ i, C.δ i = pull e.toLinearMap (ε (.inl i) : LinearMap.BilinForm ℤ L.D.X)
   103| 
   104|   ψ : MvPolynomial (Fin C.m ⊕ Fin N) L.W →+* R
   105|   compl : GlobalTheory.TChart.IsComplAt ψ
   106|   ψ_loc : IsLocalHom (ψ.comp MvPolynomial.C)
   107|   base : (ψ.comp MvPolynomial.C).comp L.b = C.b
   108|   bd : ∀ i, ψ (MvPolynomial.X (.inl i)) = C.s i
   109|   tor : ∀ k, IsUnit (ψ (MvPolynomial.X (.inr k)))
   110|   data : DivFrom L C.P.D.toPre C.P.oD (ψ.comp MvPolynomial.C) (fun k => ψ (MvPolynomial.X k))
```

#### `res:P9.S4.R11.L17` and `res:P9.S4.R11.L18` (WRONG before repair)

```lean
[theorem] GlobalTheory.T.nonempty_descentSeparatedEmbedding  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/NonemptyDescentSeparatedEmbeddingStatement.lean:10-12, dom=285)
    10| theorem _root_.GlobalTheory.T.nonempty_descentSeparatedEmbedding : ∀ σ : Setup, σ.Common → Nonempty (Emb σ) := by
    11|   first | exact @GlobalTheory.Desc.nonempty_emb | exact GlobalTheory.Desc.nonempty_emb | (intros; apply GlobalTheory.Desc.nonempty_emb <;> assumption)
```


[structure] GlobalTheory.Desc.Setup  (Development/AbelianVarietyTheory/Definitions/Divisors/SubsetSpanBy.lean:123-164, dom=1)
   123| structure Setup where
   124| 
   125|   R : Type
   126|   [cr : CommRing R]
   127|   [dom : IsDomain R]
   128|   [noeth : IsNoetherianRing R]
   129|   [normal : IsIntegrallyClosed R]
   130| 
   131|   f : R
   132|   hf : f ≠ 0
   133| 
   134|   A : Over (Sp (Localization.Away f))
   135|   [grp : GrpObj A]
   136|   ab : IsAbelianScheme A
   137|   [int : IsIntegral A.left]
   138| 
   139|   D : CartierDiv A.left
   140|   amp : AmpleDiv D
   141| 
   142|   C : ∀ x : Sp R, Chart (awayMap f) A x
   143|   [intC : ∀ x, IsIntegral (C x).G.left]
   144| 
   145|   ρ : ∀ x, R →+* (C x).R
   146|   hρ : ∀ x, (C x).ξ = spMap (ρ x)
   147|   flat : ∀ x, (ρ x).Flat
   148| 
   149|   V : ∀ x, (C x).G.left.Opens
   150|   hV : ∀ x (z : (C x).G.left), z ∈ V x ↔ ρ x f ∉ ((C x).G.hom z).asIdeal
   151| 
   152|   φ : ∀ x, (V x).toScheme ⟶ A.left
   153|   cart : ∀ x, IsPullback (φ x) ((V x).ι ≫ (C x).G.hom) (A.hom ≫ awayMap f) (spMap (ρ x))
   154|   compat : ∀ x (T : Scheme.{0}) (t : T ⟶ pullback (C x).G.hom (jK (C x).R)) (t' : T ⟶ (V x).toScheme),
   155|     t ≫ pullback.fst _ _ = t' ≫ (V x).ι → t ≫ (C x).α = t' ≫ φ x
   156| 
   157|   θ : ∀ x, A.left.functionField →+* (C x).G.left.functionField
   158|   hθ : ∀ x, PFF (V x).ι (φ x) (θ x)
   159| 
   160|   D₁ : ∀ x, CartierDiv (C x).G.left
   161|   pull : ∀ x, PPull (V x).ι (φ x) (θ x) D (D₁ x)
   162|   noVert : ∀ x z, Vert (C x).G.hom (ρ x f) z → (D₁ x).IsEqn z 1
   163|   amp₁ : ∀ x, AmpleDiv (D₁ x)
-- GlobalTheory.Desc.Setup.Common
[def] GlobalTheory.Desc.Setup.Common  (Development/AbelianVarietyTheory/Definitions/Divisors/SubsetSpanBy.lean:178-188, outside-cone)
   178| def Common : Prop :=
   179|   ∀ (x x' : Sp σ.R) (Ω : Type) [Field Ω] (u : (σ.C x).R →+* Ω) (u' : (σ.C x').R →+* Ω),
   180|     RingHom.ker u' = maximalIdeal _ → u.comp (σ.ρ x) = u'.comp (σ.ρ x') →
   181|     ∃ (E : Type) (_ : CommRing E) (_ : IsRegularLocalRing E) (_ : IsDomain E) (a : (σ.C x).R →+* E) (b : (σ.C x').R →+* E)
   182|       (v : E →+* Ω) (H : Over (Sp E)) (_ : GrpObj H) (_ : IsIntegral H.left) (πa : H.left ⟶ (σ.C x).G.left)
   183|       (πb : H.left ⟶ (σ.C x').G.left) (θa : (σ.C x).G.left.functionField →+* H.left.functionField)
   184|       (θb : (σ.C x').G.left.functionField →+* H.left.functionField),
   185|       a.Flat ∧ b.Flat ∧ a.comp (σ.ρ x) = b.comp (σ.ρ x') ∧ RingHom.ker v = maximalIdeal E ∧ v.comp a = u ∧ v.comp b = u' ∧
   186|       (RingHom.ker u).map a = maximalIdeal E ∧ IsSemiAbelian H ∧ IsGrpPullback H (σ.C x).G (spMap a) πa ∧
   187|       IsGrpPullback H (σ.C x').G (spMap b) πb ∧ PFF (𝟙 _) πa θa ∧ PFF (𝟙 _) πb θb ∧ θa.comp (σ.θ x) = θb.comp (σ.θ x')

[theorem] GlobalTheory.T.exists_localGroup_range_union_closedFibres  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsLocalGroupRangeUnionClosedFibresStatement.lean:10-12, dom=72)
    10| theorem _root_.GlobalTheory.T.exists_localGroup_range_union_closedFibres : ∀ (σ : Setup) (E : Emb σ), σ.Common → ∀ x : Sp σ.R, ∃ g : σ.R, g ∉ x.asIdeal ∧ ∃ (H : Over (Sp (Localization.Away g))) (_ : GrpObj H) (h : H.left ⟶ E.P), E.LocGrp g H h ∧ Set.range h = E.U ∩ E.p ⁻¹' {z : Sp σ.R | g ∉ z.asIdeal} := by
    11|   first | exact @GlobalTheory.Desc.UnionLocal.exists_locGrp_range_eq | exact GlobalTheory.Desc.UnionLocal.exists_locGrp_range_eq | (intros; apply GlobalTheory.Desc.UnionLocal.exists_locGrp_range_eq <;> assumption)
```

[def] GlobalTheory.Desc.Emb.LocGrp  (Development/AbelianVarietyTheory/Definitions/Divisors/SubsetSpanBy.lean:215-217, outside-cone)
   215| def Emb.LocGrp {σ : Setup} (E : Emb σ) (g : σ.R) (H : Over (Sp (Localization.Away g))) [GrpObj H] (h : H.left ⟶ E.P) : Prop :=
   216|   Smooth H.hom ∧ QuasiCompact H.hom ∧ IsOpenImmersion h ∧ h ≫ E.p = H.hom ≫ awayMap g ∧ MulAgree H σ.A h E.ιA
```

#### `res:P9.S4.R12.L10` (WRONG before repair) and `res:P9.S4.R12.L11` (DEVIATION before repair)

```lean
[theorem] GlobalTheory.T.exists_weightZeroCocycle_eq_logDerivative_comb_add_coboundary  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsWeightZeroCocycleEqLogDerivativeCombAddCobStatement.lean:16-22, dom=109)
    16| theorem _root_.GlobalTheory.T.exists_weightZeroCocycle_eq_logDerivative_comb_add_coboundary : ∀ (R : Type) [CommRing R] [IsDomain R] [IsLocalRing R] [IsNoetherianRing R] [IsAdicComplete (maximalIdeal R) R] [Algebra ℚ R] (Dd : DegData R (maximalIdeal R)) (O : Type) [CommRing O] [StarRing O] [Module O Dd.toPre.X] (oa : Dd.toPre.OAct O) (Y : Ray oa) (n : ℕ) (v : Module.Basis (Fin n) R (TanM (𝟙 (Sp R)) Y.H)) (dd : Fin n → Fld Y.H.left), (∀ a, IsInv Y.H (v a) (dd a)) → ∀ (J : Type) (V : J → Dd.toPre.P.A.left.Opens) (j : J → Dd.toPre.P.L.ι),
    17|     ⨆ i, V i = ⊤ → (∀ i, V i ≤ Dd.toPre.P.L.U (j i)) → (∀ z : C1 (fun i => Y.q.left ⁻¹ᵁ V i), IsCoc _ z → (∀ i i', IsWt Y 0 _ (z i i')) →
    18|       ∃ (c : Fin n → R) (y : ∀ i, Γ(Y.H.left, Y.q.left ⁻¹ᵁ V i)), (∀ i, IsWt Y 0 _ (y i)) ∧ ∀ i i',
    19|         z i i' = ∑ b, constFn Y.H.hom _ (c b) * dlg Y.H Y.q.left Dd.toPre.P.L (dd b) (j i) (j i') _ +
    20|           (rsT (y i') (Y.q.left ⁻¹ᵁ V i ⊓ Y.q.left ⁻¹ᵁ V i') - rsT (y i) (Y.q.left ⁻¹ᵁ V i ⊓ Y.q.left ⁻¹ᵁ V i'))) := by
    21|   first | exact @GlobalTheory.PullbackWeightZero.exists_comb_dlg_add_cob | exact GlobalTheory.PullbackWeightZero.exists_comb_dlg_add_cob | (intros; apply GlobalTheory.PullbackWeightZero.exists_comb_dlg_add_cob <;> assumption)
```


[structure] ReciprocityTheory.ChartRestriction.G.Out.DegPre.OAct  (ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ExtensionDescent/RosatiAdj.lean:62-66, dom=1)
    62| structure OAct (O : Type) [Ring O] [StarRing O] (D : DegPre R) [Module O D.X] where
    63|   onB : D.P.OAct O
    64|   c_lin : ∀ (a : O) (y : D.X), D.c (a • y) = D.c y ≫ onB.act a

[theorem] GlobalTheory.T.exists_connection_matrix_invariant_basis  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsConnectionMatrixInvariantBasisStatement.lean:16-24, dom=107)
    16| theorem _root_.GlobalTheory.T.exists_connection_matrix_invariant_basis : ∀ (R : Type) [CommRing R] [IsDomain R] [IsLocalRing R] [IsNoetherianRing R] [IsAdicComplete (maximalIdeal R) R] [Algebra ℚ R] (Dd : DegData R (maximalIdeal R)) (O : Type) [CommRing O] [StarRing O] [Module O Dd.toPre.X] (oa : Dd.toPre.OAct O) (Y : Ray oa) (n : ℕ) (v : Module.Basis (Fin n) R (TanM (𝟙 (Sp R)) Y.H)) (dd : Fin n → Fld Y.H.left), (∀ a, IsInv Y.H (v a) (dd a)) → ∀ D : Derivation ℤ R R,
    17|   ∃ (Θ : Matrix (Fin n) (Fin n) R) (J : Type) (V : J → Dd.toPre.P.A.left.Opens) (j : J → Dd.toPre.P.L.ι) (d : J → Fld Y.H.left),
    18|     Θᵀ = Θ ∧ ⨆ i, V i = ⊤ ∧ (∀ i, V i ≤ Dd.toPre.P.L.U (j i)) ∧ (∀ i, IsLift Y.H ⇑D (Y.q.left ⁻¹ᵁ V i) (d i)) ∧
    19|     (∀ i (α : Dd.toPre.X) (V' : Dd.toPre.P.A.left.Opens), Y.q.left ⁻¹ᵁ V' ≤ Y.q.left ⁻¹ᵁ V i → ∀ f,
    20|       IsWt Y α (Y.q.left ⁻¹ᵁ V') f → IsWt Y α (Y.q.left ⁻¹ᵁ V') (d i _ f)) ∧
    21|     ∀ i i' (W : Y.H.left.Opens), W ≤ Y.q.left ⁻¹ᵁ V i ⊓ Y.q.left ⁻¹ᵁ V i' → ∀ f, d i W f - d i' W f =
    22|       ∑ a, ∑ b, constFn Y.H.hom W (Θ a b) * dlg Y.H Y.q.left Dd.toPre.P.L (dd b) (j i) (j i') W * dd a W f := by
    23|   first | exact @GlobalTheory.HeatInvLift.exists_invLift_symmKS | exact GlobalTheory.HeatInvLift.exists_invLift_symmKS | (intros; apply GlobalTheory.HeatInvLift.exists_invLift_symmKS <;> assumption)
```

```

#### `res:P9.S4.R12.L12` (WRONG before repair)

```lean
[theorem] GlobalTheory.T.exists_polynomial_defect_heatOperator_monomial  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsPolynomialDefectHeatOperatorMonomialStatement.lean:16-18, dom=179)
    16| theorem _root_.GlobalTheory.T.exists_polynomial_defect_heatOperator_monomial : ∀ (R : Type) [CommRing R] [IsDomain R] [IsLocalRing R] [IsNoetherianRing R] [IsAdicComplete (maximalIdeal R) R] [Algebra ℚ R] (Dd : DegData R (maximalIdeal R)) (O : Type) [CommRing O] [StarRing O] [Module O Dd.toPre.X] (oa : Dd.toPre.OAct O) (Y : Ray oa) (n : ℕ) (v : Module.Basis (Fin n) R (TanM (𝟙 (Sp R)) Y.H)) (dd : Fin n → Fld Y.H.left), (∀ a, IsInv Y.H (v a) (dd a)) → ∀ (m : ℕ) (t : Fin m → R) (gam : Fin m → LinearMap.BilinForm ℤ Dd.toPre.X), IsMonomial Dd.toPre t gam → (∀ i, t i ≠ 0) → ∀ D : Derivation ℤ R R, (∀ i, D (t i) ∈ Ideal.span {t i}) → ∀ h : Heat Y.H Y.q.left Dd.toPre.P.L dd ⇑D, IsBasic Y h → ∃ (w : Dd.toPre.X → Dd.toPre.X →+ R) (π π' : Dd.toPre.X → R), HasDefect Y h (fun (k : ℕ) mu α => 2 * (k : R) * w mu α + 2 * (k : R) ^ 2 * π mu + 2 * (k : R) * π' mu) := by
    17|   first | exact @GlobalTheory.Heat.exists_polynomial_defect_of_isMonomial | exact GlobalTheory.Heat.exists_polynomial_defect_of_isMonomial | (intros; apply GlobalTheory.Heat.exists_polynomial_defect_of_isMonomial <;> assumption)
```


[structure] GlobalTheory.Heat.Heat  (Development/AbelianVarietyTheory/Definitions/Divisors/HasDefect.lean:58-82, dom=1)
    58| structure Heat where
    59| 
    60|   Θ : Matrix (Fin n) (Fin n) R
    61|   symm : Θᵀ = Θ
    62| 
    63|   u : Fin n → R
    64| 
    65|   J : Type
    66| 
    67|   W : J → G.left.Opens
    68| 
    69|   j : J → L.ι
    70| 
    71|   d : J → Fld G.left
    72| 
    73|   p : ∀ i, Γ(G.left, W i)
    74| 
    75|   p' : ∀ i, Γ(G.left, W i)
    76|   cover : ⨆ i, W i = ⊤
    77|   le : ∀ i, W i ≤ m ⁻¹ᵁ L.U (j i)
    78|   lift : ∀ i, IsLift G D (W i) (d i)
    79|   glue : ∀ (k : ℕ) i i' O, O ≤ W i ⊓ W i' → ∀ f,
    80|     op G dd Θ u (d i) (p i) (p' i) k O (pbT m (L.g (j i) (j i')).val O ^ k * f) =
    81|       pbT m (L.g (j i) (j i')).val O ^ k * op G dd Θ u (d i') (p i') (p' i') k O f
-- GlobalTheory.Heat.IsBasic
[def] GlobalTheory.Heat.IsBasic  (Development/AbelianVarietyTheory/Definitions/Divisors/HasDefect.lean:128-132, dom=1)
   128| def IsBasic : Prop :=
   129|   ∀ i, (∃ V : Q.P.A.left.Opens, h.W i = Y.q.left ⁻¹ᵁ V) ∧ IsWt Y 0 _ (h.p i) ∧ IsWt Y 0 _ (h.p' i) ∧
   130|     ∀ (α : Q.X) (V : Q.P.A.left.Opens), Y.q.left ⁻¹ᵁ V ≤ h.W i → ∀ f, IsWt Y α (Y.q.left ⁻¹ᵁ V) f →
   131|       IsWt Y α (Y.q.left ⁻¹ᵁ V) (h.d i _ f)
-- GlobalTheory.Heat.HasDefect
[def] GlobalTheory.Heat.HasDefect  (Development/AbelianVarietyTheory/Definitions/Divisors/HasDefect.lean:147-151, dom=1)
   147| def HasDefect (c : ℕ → Q.X → Q.X → R) : Prop :=
   148|   ∀ (k : ℕ) (mu α : Q.X) (σ σ' : Q.SecB k α) (σ₁ σ₁' : Q.SecB k (α + k • mu)), 1 ≤ k →
   149|     ShiftEq Q k mu α σ σ₁ 0 σ₁ → TActs Y h k α σ σ' → TActs Y h k (α + k • mu) σ₁ σ₁' →
   150|       ShiftEq Q k mu α σ' σ₁' (c k mu α) σ₁
```

```

#### `res:P9.S4.R09.L7` (WRONG before repair)

```lean
[theorem] GlobalTheory.T.exists_degeneration_data_tautologicalChart_of_trait  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsDegenerationDataTautologicalChartOfTraitStatement.lean:12-14, dom=416)
    12| theorem _root_.GlobalTheory.T.exists_degeneration_data_tautologicalChart_of_trait : ∀ (g : ℕ), 1 ≤ g → ∀ φ : InvFun ℤ, IsPolFan id g φ → ∀ n : ℕ, 3 ≤ n → Odd n → ∀ (F : SFam g n (zetaAway n)) (T : GlobalTheory.Poinc.Trait F) (b : cycAway n →+* T.V), T.y ≫ F.s = jK T.V ≫ spMap b → ∃ (L : LowBase (zetaAway n) n) (m N : ℕ) (ε : Module.Basis (Fin m ⊕ Fin N) ℤ (balForms (id : ℤ → ℤ) (Fin L.T.r → ℤ))) (V' : Type) (_ : CommRing V') (_ : IsDomain V') (_ : IsLocalRing V') (f : T.V →+* V') (κ : L.W →+* V') (s : Fin m ⊕ Fin N → V') (D' : DegData V' (maximalIdeal V')) (e : D'.toPre.X ≃+ (Fin L.T.r → ℤ)) (G' : Over (Sp V')) (_ : GrpObj G') (_ : IsCommMonObj G') (π : G'.left ⟶ T.G.left) (A' : PolAV (Sp (FractionRing V'))) (U' : Unif (maximalIdeal V') D' A' G'), L.h + L.T.r = g ∧ IsCone id φ (fun k => (ε (.inl k) : LinearMap.BilinForm ℤ (Fin L.T.r → ℤ))) ∧ (∀ x, x ≠ 0 → ∃ k, 0 < (ε (.inl k) : LinearMap.BilinForm ℤ (Fin L.T.r → ℤ)) x x) ∧ IsCN V' ∧ IsDiscreteValuationRing V' ∧ Function.Injective f ∧ f.Finite ∧ IsLocalHom f ∧ IsLocalHom κ ∧ κ.comp L.T.b = f.comp b ∧ (∀ k, s (.inl k) ∈ maximalIdeal V' ∧ s (.inl k) ≠ 0) ∧ (∀ k, IsUnit (s (.inr k))) ∧ IsUnifAlong F T.y (T.U.gen.hom.left ≫ T.α) f π U' ∧ DegFrom L.T κ s (fun k => (ε k : LinearMap.BilinForm ℤ (Fin L.T.r → ℤ))) n D'.toPre e := by
    13|   first | exact @GlobalTheory.TChart.exists_degFrom_of_trait | exact GlobalTheory.TChart.exists_degFrom_of_trait | (intros; apply GlobalTheory.TChart.exists_degFrom_of_trait <;> assumption)
```


[structure] GlobalTheory.TChart.LowBase  (Development/AbelianVarietyTheory/Definitions/Divisors/GalRigidOfSurjective.lean:63-90, dom=1)
    63| structure LowBase {o : Type} [CommRing o] (ζ : o) (n : ℕ) where
    64| 
    65|   h : ℕ
    66| 
    67|   F : SFam h n ζ
    68| 
    69|   W : Type
    70|   [ring : CommRing W]
    71|   [loc : IsLocalRing W]
    72|   noeth : IsNoetherianRing W
    73|   complete : IsAdicComplete (maximalIdeal W) W
    74| 
    75|   T : TautBase o W
    76| 
    77|   u : Sp W ⟶ (LowChart.powA F T.r).left
    78|   u_et : IsEtaleCompletion (Scheme.stalkClosedPointTo u).hom
    79|   u_sep : ((residue W).comp (Scheme.stalkClosedPointTo u).hom).FormallyUnramified
    80|   u_base : u ≫ LowChart.toO F T.r = spMap T.b
    81|   dim : T.g = h
    82| 
    83|   β : T.B.left ⟶ F.univ.A.left
    84| 
    85|   β₂ : (G2 T.B).left ⟶ (G2 F.univ.A).left
    86|   cart : IsGrpPullback T.B F.univ.A (u ≫ (LowChart.powA F T.r).hom) β
    87|   sq : IsSquare β β₂
    88|   lb : LBIso (abelian₂ T.B T.M.L) (F.univ.P.pull β₂)
    89|   coord : ∀ i, (T.c₀ (Pi.single i 1)).left ≫ β = u ≫ (LowChart.coord F i).left
-- GlobalTheory.TChart.DegFrom
[def] GlobalTheory.TChart.DegFrom  (Development/AbelianVarietyTheory/Definitions/Divisors/GalRigidOfSurjective.lean:58-60, dom=1)
    58| def DegFrom (D : DegPre V) (e : D.X ≃+ (Fin T.r → ℤ)) : Prop :=
    59|   ∃ (Q : Data V) (e' : D.X ≃+ Q.X), Refines Q (RingHom.id V) D e' ∧ DataFrom T iw s ε n Q (e'.symm.trans e)
```

#### `res:P9.S4.R09.L8` (DEVIATION before repair)

```lean
[theorem] GlobalTheory.T.exists_mumford_family  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsMumfordFamilyStatement.lean:15-17, dom=278)
    15| theorem _root_.GlobalTheory.T.exists_mumford_family : ∀ (g n : ℕ) (φ : InvFun ℤ), 3 ≤ n → Odd n → ∀ C : Taut (zetaAway n) g n φ, ∃ (G₁ : Over (Sp C.R)) (_ : GrpObj G₁) (_ : IsCommMonObj G₁) (P : LB (G2 G₁).left), IsMumPol C.Q G₁ P ∧ GlobalTheory.Mum.CanonOn C.Q (PrimeSpectrum.basicOpen (∏ k, C.t k)) G₁ P ∧ (∀ p : Sp C.R, p ∈ abLocus G₁ ↔ ∏ k, C.t k ∉ p.asIdeal) ∧ TorsRat G₁ n := by
    16|   first | exact @GlobalTheory.TChart.Taut.exists_family | exact GlobalTheory.TChart.Taut.exists_family | (intros; apply GlobalTheory.TChart.Taut.exists_family <;> assumption)
```


[structure] GlobalTheory.TChart.Taut  (Development/AbelianVarietyTheory/Definitions/Divisors/GalRigidOfSurjective.lean:93-120, dom=1)
    93| structure Taut {o : Type} [CommRing o] (ζ : o) (g n : ℕ) (φ : InvFun ℤ) extends LowBase ζ n where
    94|   genus : h + T.r = g
    95| 
    96|   m : ℕ
    97| 
    98|   N : ℕ
    99| 
   100|   ε : Module.Basis (Fin m ⊕ Fin N) ℤ (balForms (id : ℤ → ℤ) (Fin T.r → ℤ))
   101|   cone : IsCone id φ fun k => (ε (.inl k) : LinearMap.BilinForm ℤ (Fin T.r → ℤ))
   102|   defin : ∀ x, x ≠ 0 → ∃ k, 0 < (ε (.inl k) : LinearMap.BilinForm ℤ (Fin T.r → ℤ)) x x
   103| 
   104|   R : Type
   105|   [ringR : CommRing R]
   106|   [domR : IsDomain R]
   107|   [locR : IsLocalRing R]
   108| 
   109|   ψ : MvPolynomial (Fin m ⊕ Fin N) W →+* R
   110|   compl : IsComplAt ψ
   111|   ψ_loc : IsLocalHom (ψ.comp MvPolynomial.C)
   112|   bd : ∀ k, ψ (MvPolynomial.X (.inl k)) ∈ maximalIdeal R
   113|   tor : ∀ k, IsUnit (ψ (MvPolynomial.X (.inr k)))
   114| 
   115|   Q : Data R
   116| 
   117|   e : Q.X ≃+ (Fin T.r → ℤ)
   118|   data : DataFrom T (ψ.comp MvPolynomial.C) (fun k => ψ (MvPolynomial.X k))
   119|     (fun k => (ε k : LinearMap.BilinForm ℤ (Fin T.r → ℤ))) n Q e
-- ReciprocityTheory.ChartRestriction.G.Semi.G2
[abbrev] ReciprocityTheory.ChartRestriction.G.Semi.G2  (ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/SemiabelianSchemes/CubicalStructures/CubeSymmetricSwapFirst.lean:133-133, dom=1)
   133| abbrev G2 : Over S := G ⊗ G
-- GlobalTheory.TChart.IsMumPol
[def] GlobalTheory.TChart.IsMumPol  (Development/AbelianVarietyTheory/Definitions/Divisors/GalRigidOfSurjective.lean:146-154, dom=1)
   146| def IsMumPol {R : Type} [CommRing R] [IsDomain R] [IsLocalRing R] (Q : Data R) (G₁ : Over (Sp R)) [GrpObj G₁] [IsCommMonObj G₁]
   147|     (P : LB (G2 G₁).left) : Prop :=
   148|   IsCN R ∧ Q.IsPos (maximalIdeal R) ∧ IsSemiAbelian G₁ ∧ IsBiRig G₁ P ∧
   149|   ∀ (R' : Type) [CommRing R'] [IsDomain R'] [IsLocalRing R'] (ρ : R →+* R'), IsCN R' → Function.Injective ρ → ρ.Finite →
   150|     ∀ (D : DegData R' (maximalIdeal R')) (ε : D.toPre.X ≃+ Q.X), Refines Q ρ D.toPre ε →
   151|       ∃ (G' : Over (Sp R')) (_ : GrpObj G') (_ : IsCommMonObj G') (π : G'.left ⟶ G₁.left) (π₂ : (G2 G').left ⟶ (G2 G₁).left)
   152|         (A : PolAV (Sp (FractionRing R'))) (U : Unif (maximalIdeal R') D A G'),
   153|         IsGrpPullback G' G₁ (spMap ρ) π ∧ IsSquare π π₂ ∧ LBIso (abelian₂ G' U.LG.L) (P.pull π₂)
-- GlobalTheory.Mum.CanonOn
[def] GlobalTheory.Mum.CanonOn  (Development/AbelianVarietyTheory/Definitions/Divisors/PullData.lean:16-22, dom=1)
    16| def CanonOn (Q : Data R) (W : (Sp R).Opens) (G : Over (Sp R)) [GrpObj G] [IsCommMonObj G] (P : LB (G2 G).left) : Prop :=
    17|   P.IsLB ∧ ∃ (D' : DegData R (maximalIdeal R)) (F : PFactor Q D'.toPre) (A' : PolAV (Sp (FractionRing R))) (G' : Over (Sp R))
    18|     (_ : GrpObj G') (_ : IsCommMonObj G') (U' : Unif (maximalIdeal R) D' A' G') (oA : A'.OAct F.O) (oG : RingAct G' F.O)
    19|     (inc : G ⟶ G') (pr : G' ⟶ G), (∀ y, PsiUnitOn D'.toPre y W) ∧ IsSemiAbelian G' ∧ U'.toUnifPre.OLinear F.O F.o oA oG ∧
    20|       IsMonHom inc ∧ IsMonHom pr ∧ inc ≫ pr = 𝟙 G ∧ pr ≫ inc = oG.act F.e ∧
    21|       LBIso P ((abelian₂ G' U'.LG.L).pull (lift (fst G G ≫ inc) (snd G G ≫ inc ≫ oG.act F.f) : G2 G ⟶ G2 G').left)
```

#### `res:P9.S4.R09.L9` (WRONG before repair)

```lean
[theorem] GlobalTheory.T.trait_chart_generic_fibres_same  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/TraitChartGenericFibresSameStatement.lean:14-16, dom=62)
    14| theorem _root_.GlobalTheory.T.trait_chart_generic_fibres_same : ∀ {g n : ℕ} {φ : InvFun ℤ} (F : SFam g n (zetaAway n)) (C : Taut (zetaAway n) g n φ) (G₁ : Over (Sp C.R)) [GrpObj G₁] [IsCommMonObj G₁] (P : LB (G2 G₁).left), IsMumPol C.Q G₁ P → GlobalTheory.Mum.CanonOn C.Q (PrimeSpectrum.basicOpen (∏ k, C.t k)) G₁ P → ∀ (T : GlobalTheory.Poinc.Trait F) (V' : Type) [CommRing V'] [IsDomain V'] [IsLocalRing V'] (θ : C.R →+* V') (f : T.V →+* V') (fK : FractionRing T.V →+* FractionRing V'), IsCN V' → IsLocalHom θ → (∀ k, θ (C.s k) ≠ 0) → (∀ a, fK (algebraMap T.V _ a) = algebraMap V' _ (f a)) → ∀ (D' : DegData V' (maximalIdeal V')) (e : D'.toPre.X ≃+ (Fin C.T.r → ℤ)), DegFrom C.T (θ.comp C.iw) (fun k => θ (C.s k)) C.form n D'.toPre e → ∀ (G' : Over (Sp V')) [GrpObj G'] [IsCommMonObj G'] (πG : G'.left ⟶ T.G.left) (A' : PolAV (Sp (FractionRing V'))) (U' : Unif (maximalIdeal V') D' A' G'), IsUnifAlong F T.y (T.U.gen.hom.left ≫ T.α) f πG U' → SameFib F.univ.A F.univ.P (spMap fK ≫ T.y) G₁ P (spMap ((algebraMap V' (FractionRing V')).comp θ)) := by
    15|   first | exact @GlobalTheory.TChart.sameFib_trait_chart | exact GlobalTheory.TChart.sameFib_trait_chart | (intros; apply GlobalTheory.TChart.sameFib_trait_chart <;> assumption)
```


[def] GlobalTheory.TChart.SameFib  (Development/AbelianVarietyTheory/Definitions/Divisors/GalRigidOfSurjective.lean:155-160, dom=1)
   155| def SameFib {S S' T : Scheme.{0}} (A : Over S) [GrpObj A] [IsCommMonObj A] (P : LB (G2 A).left) (f : T ⟶ S)
   156|     (A' : Over S') [GrpObj A'] [IsCommMonObj A'] (P' : LB (G2 A').left) (f' : T ⟶ S') : Prop :=
   157|   ∃ (H : Over T) (_ : GrpObj H) (_ : IsCommMonObj H) (a : H.left ⟶ A.left) (a₂ : (G2 H).left ⟶ (G2 A).left)
   158|     (a' : H.left ⟶ A'.left) (a₂' : (G2 H).left ⟶ (G2 A').left),
   159|     IsGrpPullback H A f a ∧ IsSquare a a₂ ∧ IsGrpPullback H A' f' a' ∧ IsSquare a' a₂' ∧ LBIso (P.pull a₂) (P'.pull a₂')
```

## PROOF REVIEW

All 21 Pass 3 lemma proofs and all 10 rewritten outer proofs (`res:P9.S4.R11.L4`, `L6`, `L7`, `L8`, `res:P9.S4.R12.L7`, `L8`, `L9`, `R12`, `res:P9.S4.R09.L4`, `L5`) were checked line-by-line against Lean proof bodies, `dom` sizes, and cited Appendix A / Part IX targets. No disguised outlines or hidden deep arguments (`0 blockers`) were found: every non-classical leaf in the 21 new lemmas and closed outer proofs has modest size (`dom <= 70`, with the sole larger leaf `GlobalTheory.PolRootComplete.root_of_closedFibre`, `dom=174`, dominated by classical Grothendieck existence `GlobalTheory.formalAlgebraisation`, `dom=161`, cited as `\cref{res:A.9.2}(c)`; and `GlobalTheory.T.invariant_fields_cech_h1_relation`, `dom=97`, corresponding to classical `\cref{res:A.9.27}(b)`). We found **10 majors** and **3 minors**, all 13 repaired in place in `P9_S4_b.tex`:

### 1. `res:P9.S4.R11.L10` — Severity: `major`

- **Issue:** Proof omitted the $\mathsf g=0$ case ($p_1+p_2=0$), misdescribed `symTup` in Step 1, and in Step 3 cited `\cref{res:A.8.8}` (which only gives some $N(g)\ge 1$) for the exact $N(g)=1$ key formula instead of `GlobalTheory.KeyFamClosing.keyFam_one`.
- **Fix applied:** Added explicit $\mathsf g=0$ branch, aligned Step 1 with the $(n+1)!$-homogenised elementary symmetric powers $\bigl(e_{j+1}(d)^{(n+1)!/(j+1)}\bigr)_{j=0}^n$, and cited `\cref{res:A.8.8}(i)` strengthened to $N(\mathsf g)=1$ via `\LeanRef{GlobalTheory.KeyFamClosing.keyFam_one}`.
- **Verbatim `rhq.py` evidence:**

```lean
[theorem] GlobalTheory.UMin.key_on_cover  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/ThetaKeyFormulaNormalCoverRationalThetaConstants.lean:53-121, dom=146)
    53| theorem key_on_cover : ∀ (E : Type) [Field E] [NumberField E] [IsCMField E] (H : Host E) (Dw : Datum H) (l : Geo.Tor.Level H) (Xo : Moduli Dw l) (c : Coeff l) (o : Type) [CommRing o] (m n : ℕ) (f : Xo.XF c ⟶ PSpace o n), Odd m → 3 ≤ m → IsUnit (m : o) → n + 1 = m ^ (4 * (Module.finrank ℚ E / 2 * (Dw.p + Dw.q))) → ThMap Xo.univ.t.G Xo.univ.t.PP.L Xo.univ.t.PP.rig m (pullback.fst _ _ : Xo.XF c ⟶ Xo.X) f → ∀ (Y : Model Xo c (RingHom.id c.F)) (g : Y.X ⟶ PSpace o n), Y.j ≫ g = f → ∀ (Ω : Type) [Field Ω] [CharZero Ω] [Algebra c.F Ω] (M : RatModel c.F Ω) (π : M.Z ⟶ Y.X) (y : Sp Ω ⟶ Xo.XF c) (d : Fin (n + 1) → Ω), Geo.Tor.IsNormalScheme M.Z → M.pt ≫ π = y ≫ Y.j → HasTh Xo.univ.t.G Xo.univ.t.PP.L Xo.univ.t.PP.rig m (y ≫ pullback.fst _ _) d → LBIso ((lbPow ((ProjSpace.O1 o n).pull g) 8).pull π) ((lbPow (GlobalTheory.SiegelTor.hodge Y.t.G (Module.finrank ℚ E / 2 * (Dw.p + Dw.q))) (4 * (n + 1).factorial)).pull π) := by
    54|   intro E _ _ _ H Dw l Xo c o _ m n f hm hm3 hmu hn hf Y g hYg Ω _ _ _ M π y d hZ hpt hth
    55|   obtain ⟨t, ⟨mt⟩⟩ := GlobalTheory.ModelSum.exists_pull π Y.t
    56|   have hP : PCrd (M.pt ≫ (π ≫ g)) (symTup d) := by
    57|     have h1 : M.pt ≫ (π ≫ g) = y ≫ f := by rw [← Category.assoc, hpt, Category.assoc, hYg]
    58|     rw [h1]; exact hf Ω y d hth
    59|   have hD : M.HasDiv d :=
    60|     GlobalTheory.T.hasDiv_of_hasDiv_thetaSymmetricFunctionsDegreeFactorial c.F Ω M (n + 1) d hZ (GlobalTheory.T.model_hasDiv_of_genericPoint_projectiveCoords c.F Ω o M n (π ≫ g) (symTup d) hP)
    61|   obtain ⟨h, -, hhP⟩ := GlobalTheory.T.exists_projectiveSpace_map_of_model_hasDiv c.F Ω M n d hD
    62|   have hsym := GlobalTheory.T.symmetric_coordinates_O1_factorial_power c.F Ω o M n h (π ≫ g) d hhP hP
    63|   have hThO : HasTh Y.oF.t.G Y.oF.t.PP.L Y.oF.t.PP.rig m y d := (hasTh_of_sabMap Y.m0.toSABMap m y d).2 hth
    64|   have hThY : HasTh Y.t.G Y.t.PP.L Y.t.PP.rig m (M.pt ≫ π) d := by
    65|     rw [hpt]; exact (hasTh_of_sabMap Y.m m y d).1 hThO
    66|   have hTh : HasTh t.G t.PP.L t.PP.rig m M.pt d := (hasTh_of_sabMap mt m M.pt d).2 hThY
    67|   have hPolO : PolFib Y.oF.t.G Y.oF.t.PP.L (Module.finrank ℚ E / 2 * (Dw.p + Dw.q)) y :=
    68|     (polFib_of_sabMap Y.m0.toSABMap _ y).2 (GlobalTheory.T.universalTriple_fibre_principallyPolarised_dimension E H Dw l Xo c Ω _)
    69|   have hPolY : PolFib Y.t.G Y.t.PP.L (Module.finrank ℚ E / 2 * (Dw.p + Dw.q)) (M.pt ≫ π) := by
    70|     rw [hpt]; exact (polFib_of_sabMap Y.m _ y).1 hPolO
    71|   have hPol : PolFib t.G t.PP.L (Module.finrank ℚ E / 2 * (Dw.p + Dw.q)) M.pt := (polFib_of_sabMap mt _ M.pt).2 hPolY
    72|   have hmk : IsUnit (m : c.F) := isUnit_iff_ne_zero.2 (Nat.cast_ne_zero.2 (by omega))
    73|   obtain ⟨σ, hσ⟩ := GlobalTheory.T.theta_coordinates_section_exists E H c.F Ω M t _ m n d h hZ hm hm3 hmk hPol hTh hhP
    74|   obtain ⟨hab, hop, hamp⟩ := GlobalTheory.T.abelianLocus_eq_preimage_moduli_and_principal E H Dw l Xo c Y M.Z π t ⟨mt⟩
    75|   obtain ⟨hsmY, hvY⟩ := GlobalTheory.T.modelSemiAbelian_relDim_cotangent_vectorBundle E H Dw l Xo c Y
    76|   have hsm : SmoothOfRelativeDimension (Module.finrank ℚ E / 2 * (Dw.p + Dw.q)) t.G.hom :=

[theorem] GlobalTheory.KeyFamClosing.keyFam_one  (Development/AbelianVarietyTheory/Proofs/ThetaLawProofs/KeyFamOne.lean:12-14, dom=11)
    12| theorem keyFam_one : KeyFam fun _ => 1
        (declaration spans 2 lines)

```

### 2. `res:P9.S4.R11.L11` — Severity: `major`

- **Issue:** Step 1 repeated the false identity $\psi(e\mu)^2=\tau(e\mu,e\mu)$ instead of the actual identity $\psi(e\mu)^2=\mathrm{sym}(c(e\mu))\tau(e\mu,-e\mu)^{-1}\mathrm{rig}^{-2}$ derived from `D.PsiEven` ($\psi(-\chi)\cdot\mathrm{sym}(c(\chi))=\psi(\chi)$) and `D.TauBimult`.
- **Fix applied:** Rewrote Step 1 with the exact derivation from $[-1]$-evenness and $\tau(e\mu,-e\mu)=\psi(0)\psi(e\mu)^{-1}\psi(-e\mu)^{-1}\mathrm{rig}^{-1}$, matching `Poinc.Sep.CoefInt.integral_sq_terms`.
- **Verbatim `rhq.py` evidence:**

```lean
[theorem] GlobalTheory.Poinc.Sep.CoefInt.integral_sq_terms  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/IntegralSquaredThetaTermsTorusCoordinates.lean:54-208, dom=21)
    54| theorem integral_sq_terms : ∀ (N₁ : ℕ), 2 ≤ N₁ → ∀ (V₁ : Type) [CommRing V₁] [IsDomain V₁] [IsLocalRing V₁], IsCN V₁ →
    55|     (∀ m : ℕ, m ≠ 0 → IsUnit (m : V₁)) → ∀ (D : DegPre V₁), D.PsiEven → D.TauBimult →
    56|     ∀ (X C : Type) [AddCommGroup X] (e : X ≃+ D.X) (u : X → C → V₁) (mo : X → V₁),
    57|     (∀ mu, mo mu ≠ 0 ∧ ∃ c, IsUnit (u mu c)) → GlobalTheory.Poinc.Sep.IsThetaTerms D N₁ e (fun mu c => u mu c * mo mu) →
    58|     ∀ (τ₀ : GlobalTheory.UChart.Gens D) (m N : ℕ) (s : Fin m ⊕ Fin N → V₁) (ε : Fin m ⊕ Fin N → LinearMap.BilinForm ℤ D.X)
    59|       (hs : ∀ k, IsUnit (s (.inr k))),
    60|     GlobalTheory.UChart.TauIn D τ₀ (fun k => s (finSumFinEquiv.symm k)) (fun k => ε (finSumFinEquiv.symm k)) →
    61|     (∀ mu, algebraMap V₁ (FractionRing V₁) (mo mu) ^ 2 =
    62|       ∏ k, algebraMap V₁ (FractionRing V₁) (s (.inl k)) ^ ε (.inl k) (e mu) (e mu)) →
    63|     ∃ (θ : SecOver D.P.A.hom (LB.LinComb D.P.L (D.famφB 0) (DegPre.famε 1)))
    64|       (b : C → (𝟙_ (Over (Sp V₁)) ⟶ D.P.A))
    65|       (t : ∀ c, LB.Gen (LB.LinComb D.P.L ![(η[D.P.A]).left, (b c).left] (DegPre.lineε 1)))
    66|       (χt : ∀ (mu : X) (c : C), LB.Gen (LB.LinComb D.P.L
    67|         ![(D.c (e mu) * b c).left, (D.c (e mu)).left, (b c).left, (η[D.P.A]).left] DegPre.gtε))
    68|       (s₀ : V₁) (G : X → C → V₁),
    69|       (∀ (R' : Type) [CommRing R'] (f : V₁ →+* R') θ',
    70|         IsPullSecLC D.P.L (D.famφB 0) (DegPre.famε 1) (snd (Over.mk (Spec.map (CommRingCat.ofHom f))) D.P.A).left θ θ' →
    71|         GlobalTheory.Poinc.ThetaOne.OneBasisAt D f θ') ∧
    72|       (∀ c, b c ^ N₁ = 1) ∧
    73|       (∀ c, (t c).IsGen ∧ ∀ κ : LB.Gen (kapLB D (𝟙 D.P.A ^ N₁) (N₁ ^ 2) 1), Normd κ →
    74|         ∀ (Z : Scheme.{0}) (r : Z ⟶ Sp V₁) (z : Z) J, Good D.P.L z J →
    75|           val (t c) r z J ^ (N₁ ^ 2) * val κ (r ≫ (b c).left) z J = 1) ∧
```

### 3. `res:P9.S4.R11.L12` — Severity: `major`

- **Issue:** Cited `(Lefschetz embedding theorem, \cref{res:A.8.8})` for very ampleness of $M_0^{\otimes p_0^{2j}}$ ($p_0^{2j}\ge 3$), whereas `res:A.8.8` is Moret-Bailly's key formula and the Lefschetz embedding theorem is `res:A.9.26(c)(iv)`.
- **Fix applied:** Replaced `\cref{res:A.8.8}` with `\cref{res:A.9.26}~(c)(iv)`.
- **Verbatim `rhq.py` evidence:**

```lean
[theorem] GlobalTheory.USep.points_defOver  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/TorsionPointsDefinedOverSubfieldAbelianModel.lean:24-106, dom=10)
    24| theorem points_defOver : ∀ (g n : ℕ), n.Prime → Odd n → ∃ j₀ : ℕ, ∀ j, j₀ ≤ j → ∀ (V₁ : Type) [CommRing V₁] [IsDomain V₁] [IsLocalRing V₁], IsCN V₁ → (∀ m : ℕ, m ≠ 0 → IsUnit (m : V₁)) → ∀ (D : DegPre V₁), D.P.g = g → ∀ (X C : Type) [AddCommGroup X] (e : X ≃+ D.X) (u : X → C → V₁) (mo : X → V₁), (∀ mu, mo mu ≠ 0 ∧ ∃ c, IsUnit (u mu c)) → GlobalTheory.Poinc.Sep.IsThetaTerms D ((n ^ j) ^ 2) e (fun mu c => u mu c * mo mu) → ∀ (K : Type) [Field K] [IsAlgClosed K] (ev : V₁ →+* K) (k₀ : Subfield K), IsAlgClosed k₀ → (∀ mu c c', IsUnit (u mu c') → ∃ r ∈ k₀, ev (u mu c) = r * ev (u mu c')) → ∀ (B₀ : Over (Sp k₀)) [GrpObj B₀] [IsCommMonObj B₀] (M₀ : LB B₀.left) (B' : Over (Sp K)) [GrpObj B'] (π₁ : B'.left ⟶ D.P.A.left) (π₀ : B'.left ⟶ B₀.left) (w : LB.Iso (D.P.L.pull π₁) (M₀.pull π₀)), IsAbelianScheme B₀ → M₀.IsLB → IsGrpPullback B' D.P.A (spMap ev) π₁ → IsGrpPullback B' B₀ (spMap k₀.subtype) π₀ → w.IsGen → ∀ (a : D.X) (x : Sp K ⟶ B'.left), x ≫ B'.hom = 𝟙 _ → x ≫ π₁ = spMap ev ≫ (D.c a).left → GlobalTheory.Poinc.Sep.DefOver k₀ (x ≫ π₀)
        (declaration spans 82 lines)

```

### 4. `res:P9.S4.R11.L13` — Severity: `major`

- **Issue:** Proof omitted the $M'$-rescaling (`mulDeg L.D M'`) and wrote period scaling as $\prod s_k^{M'\varepsilon_k}$ without specifying the $\varpi_0$-twist exponent $M'\varepsilon_k(y,\varpi_0 y)$ used in `UTautData.main`.
- **Fix applied:** Explicitly wrote the $M'$-rescaled lower datum $(L.D.B,L.D.L,y\mapsto L.D.c(M'y),y\mapsto L.D.\psi(M'y))$ and the $\varpi_0$-twist factor $\prod_k s_k^{M'\varepsilon_k(y,\varpi_0 y)}$ with $2\varepsilon_k(y,\varpi_0 y)=\varepsilon_k(y,y)$.
- **Verbatim `rhq.py` evidence:**

```lean
[theorem] GlobalTheory.UTautData.main  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/GensOfPsiUnitOn.lean:222-381, dom=9)
   222| theorem main (W R : Type) [CommRing W] [IsDomain W] [CommRing R] [IsDomain R] [IsLocalRing R] (I : Ideal R)
   223|     (ρ : W →+* R) (hρ : Function.Injective ρ) (D₀ : DegPre W) (O : Type) [CommRing O] [StarRing O]
   224|     [Module O D₀.X] (oa : D₀.OAct O) (w0 : O) (hw : w0 + star w0 = 1) (he : D₀.PsiEven) (hb : D₀.TauBimult)
   225|     (hW0 : TraceFormTwistIso D₀ oa w0) (hU : ∀ y, PsiUnitOn D₀ y Set.univ) {m N : ℕ} (t : Fin m → R) (ht : ∀ i, t i ≠ 0)
   226|     (htI : ∀ i, t i ∈ I) (u : Fin N → Rˣ) (M : ℕ) (hM : 0 < M) (δ : Fin m → LinearMap.BilinForm ℤ D₀.X)
   227|     (ε : Fin N → LinearMap.BilinForm ℤ D₀.X) (hδ : ∀ i, δ i ∈ GlobalTheory.PolFan.balForms (star : O → O) D₀.X)
   228|     (hδ0 : ∀ i y, 0 ≤ δ i y y) (hε : ∀ j, ε j ∈ GlobalTheory.PolFan.balForms (star : O → O) D₀.X)
   229|     (hdef : ∀ y, y ≠ 0 → 0 < ∑ i, δ i y y) (hne : ∃ i, δ i ≠ 0) :
   230|     ∃ (D' : DegPre R) (hD : IsPullDeg ρ D₀ D') (_ : Module O D'.X) (e : D'.X ≃ₗ[O] D₀.X),
   231|       (∀ y, e y = hD.xe y) ∧
   232|       (taut D' e w0 t ht u M δ ε).PsiEven ∧ (taut D' e w0 t ht u M δ ε).TauBimult ∧
   233|       (∀ χ, χ ≠ 0 → (taut D' e w0 t ht u M δ ε).PsiIn χ I) ∧
   234|       (∀ n : ℕ, {χ | ¬ (taut D' e w0 t ht u M δ ε).PsiIn χ (I ^ n)}.Finite) ∧
   235|       (∃ oa1 : (taut D' e w0 t ht u M δ ε).OAct O,
   236|         (let p : D'.P.A.left ⟶ D₀.P.A.left
        (declaration spans 159 lines)

```

### 5. `res:P9.S4.R11.L16` — Severity: `major`

- **Issue:** Step 1 cited `\cref{res:A.9.26}(c)` (theorem of the square for abelian schemes) directly for the semi-abelian scheme $G/R$, whereas Lean extends the theorem of the square from the abelian generic fibre across the normal semi-abelian scheme via `GlobalTheory.T.exists_theorem_of_square_semiAbelian_genericAbelian`.
- **Fix applied:** Replaced `\cref{res:A.9.26}(c)` in Step 1 with the exact extension from the abelian generic fibre via `\LeanRef{GlobalTheory.T.exists_theorem_of_square_semiAbelian_genericAbelian}`.
- **Verbatim `rhq.py` evidence:**

```lean
[theorem] GlobalTheory.SymAmple.exists_ample_symmetric  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsAmpleSymmetricLineBundleSemiAbelian.lean:16-28, dom=38)
    16| theorem exists_ample_symmetric : ∀ (R : Type) [CommRing R] [IsRegularLocalRing R] [IsDomain R] (G : Over (Sp R)) [GrpObj G], IsSemiAbelian G → IsAbelianScheme ((Over.pullback (jK R)).obj G) → ∃ M : LB G.left, IsAmpleLB M ∧ LBIso (M.pull (GrpObj.inv : G ⟶ G).left) M := by
    17|   intro R _ _ _ G _ hG hab
    18|   obtain ⟨M₀, s₀, hM, ha, hy₀⟩ := GlobalTheory.T.exists_affine_nonzeroLocus_unit_closedFibre_semiAb R G hG hab
    19|   have hpt := GlobalTheory.T.exists_affine_nonzeroLocus_flat_local_baseChange GlobalTheory.T.exists_theorem_of_square_semiAbelian_genericAbelian R G hG hab M₀ hM s₀ ha hy₀
    20|   have := hG.quasiCompact
    21|   have := hG.separated
    22|   have hcs : CompactSpace G.left := QuasiCompact.compactSpace_of_compactSpace G.hom
    23|   have hamp : IsAmpleLB M₀ := ⟨hM, hcs, fun y => by
    24|     obtain ⟨R', _, ρ, hρ, x', hx', hs⟩ := hpt y
    25|     have h := GlobalTheory.T.exists_affine_nonzeroLocus_descend_flat_baseChange R R' ρ hρ G.left G.hom inferInstance inferInstance M₀ hM x' hs
    26|     rwa [hx'] at h⟩
    27|   exact GlobalTheory.T.exists_ample_symmetric_lineBundle_grpScheme (Sp R) G M₀ hamp

[theorem] GlobalTheory.T.exists_theorem_of_square_semiAbelian_genericAbelian  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsTheoremOfSquareSemiAbelianGenericAbelianStatement.lean:10-12, dom=2)
    10| theorem _root_.GlobalTheory.T.exists_theorem_of_square_semiAbelian_genericAbelian : ∀ (R' : Type) [CommRing R'] [IsDomain R'] [IsNoetherianRing R'] [IsIntegrallyClosed R'] [IsLocalRing R'] (G' : Over (Sp R')) [GrpObj G'], IsSemiAbelian G' → IsAbelianScheme ((Over.pullback (jK R')).obj G') → ∀ N : LB G'.left, N.IsLB → ∀ a : 𝟙_ (Over (Sp R')) ⟶ G', ∃ t : LB.Gen (LB.LinComb N (K
        (declaration spans 2 lines)

```

### 6. `res:P9.S4.R11.L17` — Severity: `minor`

- **Issue:** Step 2 credited `GlobalTheory.Desc.openIn_model` with showing $A\to P\times_R R[f^{-1}]$ is an isomorphism; `openIn_model` only proves it is an open immersion, which is upgraded to a Cartesian isomorphism using properness of $A/R[f^{-1}]$ and separatedness/integrality of $P/R$ in `GlobalTheory.Desc.EmbeddingLemmas.cartA_of_openIn`.
- **Fix applied:** Clarified that `openIn_model` gives open immersions and cited `\LeanRef{GlobalTheory.Desc.EmbeddingLemmas.cartA_of_openIn}` for upgrading $A\to P\times_R R[f^{-1}]$ to an isomorphism.
- **Verbatim `rhq.py` evidence:**

```lean
[theorem] GlobalTheory.Desc.openIn_model  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/IsOpenImmersionToGradedModelFlatBaseChange.lean:27-52, dom=32)
    27| theorem GlobalTheory.Desc.openIn_model : ∀ (R F : Type) [CommRing R] [IsDomain R] [Field F] (c₀ : R →+* F) (N : ℕ → Set F), GradedFam c₀ N → ∀ (P : Scheme.{0}) [IsIntegral P] (p : P ⟶ Sp R) (ψ : P.functionField →+* F) (Dp : ℕ → F → P.Opens), IsModel c₀ N p ψ Dp → ∀ (R₁ : Type) [CommRing R₁] [IsDomain R₁] (ρ : R →+* R₁), ρ.Flat → Function.Injective c₀ → ∀ (Y : Scheme.{0}) [IsIntegral Y] [CompactSpace Y] [QuasiSeparatedSpace Y] (q : Y ⟶ Sp R₁) (θ : F →+* Y.functionField) (D₁ : CartierDiv Y), θ.comp c₀ = (GlobalTheory.Desc.cst q).comp ρ → LinDisj c₀ (GlobalTheory.Desc.cst q) θ → AmpleDiv D₁ → (∀ k, Sec D₁ k = spanBy (GlobalTheory.Desc.cst q) (θ '' N k)) → ∀ m : Y ⟶ P, m ≫ p = q ≫ spMap ρ → PFF (𝟙 _) m (θ.comp ψ) → (∀ k, 1 ≤ k → ∀ b ∈ N k, ∀ y, m y ∈ Dp k b ↔ y ∈ locus D₁ k (θ b)) → OpenIn m q p (spMap ρ) := by
    28|   intro R F _ _ _ c₀ N hN P _ p ψ Dp hP R₁ _ _ ρ hρ hc₀ Y _ _ _ q θ D₁ hθ hLD hamp hSec m hm hPFF hloc
    29|   refine ⟨hm, ?_⟩
    30|   refine IsZariskiLocalAtTarget.of_forall_exists_morphismRestrict (P := @IsOpenImmersion) fun z => ?_
    31|   obtain ⟨k, hk, b, hb, hz⟩ := hP.cover (pullback.fst p (spMap ρ) z)
    32|   refine ⟨(pullback.fst p (spMap ρ)) ⁻¹ᵁ Dp k b, hz, ?_⟩
    33|   haveI : IsAffineHom (pullback.fst p (spMap ρ)) := by first | infer_instance | exact MorphismProperty.pullback_fst (P := @IsAffineHom) p (spMap ρ) inferInstance | exact (isAffineHom_isStableUnderBaseChange.of_isPullback (IsPullback.of_hasPullback p (spMap ρ)).flip inferInstance)
    34|   have hA : IsAffineOpen ((pullback.fst p (spMap ρ)) ⁻¹ᵁ Dp k b) := (hP.affine k hk b hb).preimage _
    35|   haveI : IsAffine ((pullback.fst p (spMap ρ)) ⁻¹ᵁ Dp k b).toScheme := hA
    36|   have hpre : ((pullback.lift m q hm) ⁻¹ᵁ ((pullback.fst p (spMap ρ)) ⁻¹ᵁ Dp k b) : Set Y) = locus D₁ k (θ b) := by
    37|     ext y
    38|     change pullback.fst p (spMap ρ) (pullback.lift m q hm y) ∈ Dp k b ↔ _
    39|     rw [← Scheme.Hom.comp_apply, pullback.lift_fst]
    40|     exact hloc k hk b hb y
    41|   haveI : ((pullback.lift m q hm) ⁻¹ᵁ ((pullback.fst p (spMap ρ)) ⁻¹ᵁ Dp k b)).toScheme.IsQuasiAffine :=
    42|     GlobalTheory.T.isQuasiAffine_cartierSectionGeneratingLocus_ample Y D₁ hamp k hk (θ b) (by rw [hSec]; exact subset_spanBy _ _ ⟨b, hb, rfl⟩) _ hpre
    43|   haveI : IsIso (pullback.lift m q hm ∣_ ((pullback.fst p (spMap ρ)) ⁻¹ᵁ Dp k b)).appTop := by
    44|     rw [morphismRestrict_appTop]
    45|     have h1 := bij_congr (pullback.lift m q hm) _ _ (Scheme.Opens.ι_image_top _)
    46|       ⟨GlobalTheory.T.proj_model_baseChange_standard_open_app_injective R F c₀ N hN P p ψ Dp hP R₁ ρ hρ hc₀ Y q θ D₁ hθ hLD hamp hSec m hPFF hloc hm k hk b hb,
    47|        GlobalTheory.T.proj_model_baseChange_standard_open_app_surjective R F c₀ N hN P p ψ Dp hP R₁ ρ hρ hc₀ Y q θ D₁ hθ hLD hamp hSec m hPFF hloc hm k hk b hb⟩
    48|     have h2 : IsIso (Scheme.Hom.app (pullback.lift m q hm) ((pullback.fst p (spMap ρ) ⁻¹ᵁ Dp k b).ι ''ᵁ ⊤)) :=
    49|       (ConcreteCategory.isIso_iff_bijective _).2 h1
    50|     exact @IsIso.comp_isIso _ _ _ _ _ _ _ h2 (Functor.map_isIso _ _)

[theorem] GlobalTheory.Desc.EmbeddingLemmas.cartA_of_openIn  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/NonemptyDescentSeparatedEmbedding.lean:92-106, dom=1)
    92| theorem cartA_of_openIn (σ : Setup) (P : Scheme.{0}) [IsIntegral P] (p : P ⟶ Sp σ.R) (hp : IsSeparated p)
    93|     (i : σ.A.left ⟶ P) (h : OpenIn i σ.A.hom p (awayMap σ.f)) : IsPullback i σ.A.hom p (awayMap σ.f)
        (declaration spans 14 lines)

```

### 7. `res:P9.S4.R12.L12` — Severity: `major`

- **Issue:** Step 2 claimed $h.d_i-h'.d_i$ and $(h.p_i-h'.p_i,h.p'_i-h'.p'_i)$ directly glue, ignoring that $h$ and $h'$ have distinct open covers $(h.W_i),(h'.W_{i'})$ and distinct transition-function gauge terms removed by `GlobalTheory.T.heatOperator_conj_unitPow_corrections`.
- **Fix applied:** Rewrote Step 2 to compare on overlaps $h.W_i\cap h'.W_{i'}$ after conjugating by $g_{h.j(i),h'.j(i')}^k$ (`\LeanRef{GlobalTheory.T.heatOperator_conj_unitPow_corrections}`), removing the $\operatorname{dlog}(g_{h.j(i),h'.j(i')})$ gauge terms before gluing.
- **Verbatim `rhq.py` evidence:**

```lean
[theorem] GlobalTheory.HeatUniq.exists_affine_scalar  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsAffineScalarTorusInvariantHeatOperators.lean:25-61, dom=52)
    25| theorem exists_affine_scalar : ∀ (R : Type) [CommRing R] [IsDomain R] [IsLocalRing R] [IsNoetherianRing R] [Algebra ℚ R] (Q : DegPre R) (O : Type) [CommRing O] [StarRing O] [Module O Q.X] (oa : Q.OAct O) (Y : Ray oa) (n : ℕ) (v : Module.Basis (Fin n) R (TanM (𝟙 (Sp R)) Y.H)) (dd : Fin n → Fld Y.H.left), (∀ a, IsInv Y.H (v a) (dd a)) → ∀ (D : Derivation ℤ R R) (h h' : Heat Y.H Y.q.left Q.P.L dd ⇑D), IsBasic Y h → IsBasic Y h' → h.Θ = h'.Θ → h.u = h'.u → ∃ (ℓ : Q.X →+ R) (π π' : R), ∀ (k : ℕ) (α : Q.X) (σ σ' σ'' : Q.SecB k α), TActs Y h k α σ σ' → TActs Y h' k α σ σ'' → ∀ (T : Over (Sp R)) (x : T ⟶ Q.P.A) z J, Good Q.P.L z J → sval σ'' x.left z J = sval σ' x.left z J + gs (𝟙 _) z ⊤ (scal T.hom (2 * (k : R) * ℓ α + 2 * (k : R) ^ 2 * π + 2 * (k : R) * π')) * sval σ x.left z J := by
    26|   intro R _ _ _ _ _ Q O _ _ _ oa Y n v dd hdd D h' h hb' hb hΘ' hu'
    27|   have hΘ : h.Θ = h'.Θ := hΘ'.symm
    28|   have hu : h.u = h'.u := hu'.symm
    29|   obtain ⟨e, π, π', hT, hG⟩ := GlobalTheory.T.torusInvariant_heatOperators_difference_global R Q O oa Y n v dd hdd D h h' hb hb' hΘ hu
    30|   obtain ⟨ℓ, hℓ⟩ := GlobalTheory.T.exists_addHom_invariantField_kills_weightZero R Q O oa Y n v dd hdd e hT
    31|   refine ⟨ℓ, π, π', ?_⟩
    32|   intro k α σ σ'' σ' h1' h1 T x z J hJ
    33|   refine GlobalTheory.T.heat_operator_fourier_term_values_eq_of_local_identity R Q O oa Y n v dd hdd D h h' hb hb'
    34|     (fun k α => 2 * (k : R) * ℓ α + 2 * (k : R) ^ 2 * π + 2 * (k : R) * π') ?_ k α σ σ' σ'' h1 h1' T x z J hJ
    35|   intro i i' k α V hV f hf
    36|   obtain ⟨h2d, h3, h4⟩ := hG i i' _ hV
    37|   simp only [dlg] at h2d h3 h4
    38|   have hle : Y.q.left ⁻¹ᵁ V ≤ Y.q.left ⁻¹ᵁ (Q.P.L.U (h.j i) ⊓ Q.P.L.U (h'.j i')) := fun pt hpt =>
    39|     ⟨h.le i (hV hpt).1, h'.le i' (hV hpt).2⟩
    40|   have hg : pbT Y.q.left (Q.P.L.g (h.j i) (h'.j i')).val (Y.q.left ⁻¹ᵁ V) *
    41|       pbT Y.q.left (Q.P.L.g (h.j i) (h'.j i'))⁻¹.val (Y.q.left ⁻¹ᵁ V) = 1 := by
    42|     unfold pbT
    43|     rw [dif_pos hle, dif_pos hle, ← map_mul, ← Units.val_mul, mul_inv_cancel, Units.val_one, map_one]
    44|   have mono : ∀ (δ : Fld Y.H.left) {W₁ W₂ : Y.H.left.Opens}, W₁ ≤ W₂ → IsField W₂ δ → IsField W₁ δ :=
    45|     fun δ W₁ W₂ hle H => ⟨fun W hW => H.1 W (hW.trans hle), fun W hW => H.2.1 W (hW.trans hle),
    46|       fun W W' hh hW => H.2.2 W W' hh (hW.trans hle)⟩
    47|   rw [GlobalTheory.T.heatOperator_conj_unitPow_corrections R Y.H n dd h.Θ h.symm h.u (h.d i) (h.W i) (h.W i) _ (h.p i) (h.p' i) k _ _ hg (hV.trans inf_le_left)
    48|     (h.lift i).1 (fun a => mono _ le_top (hdd a).1) f]
    49|   congr 1
    50|   have hc : constFn Y.H.hom (Y.q.left ⁻¹ᵁ V) (2 * (k : R) * ℓ α + 2 * (k : R) ^ 2 * π + 2 * (k : R) * π') =
    51|       2 * (k : Γ(Y.H.left, Y.q.left ⁻¹ᵁ V)) * constFn Y.H.hom _ (ℓ α) +
    52|         2 * (k : Γ(Y.H.left, Y.q.left ⁻¹ᵁ V)) ^ 2 * constFn Y.H.hom _ π +
    53|         2 * (k : Γ(Y.H.left, Y.q.left ⁻¹ᵁ V)) * constFn Y.H.hom _ π' := by
    54|     simp only [constFn, map_add, map_mul, map_pow, map_natCast, map_ofNat]
    55|   simp only [hc]
    56|   have hl := hℓ α V f hf
    57|   unfold op
    58|   rw [← hΘ, ← hu]
    59|   linear_combination (2 * (k : Γ(Y.H.left, Y.q.left ⁻¹ᵁ V))) * h2d f + (k : Γ(Y.H.left, Y.q.left ⁻¹ᵁ V)) ^ 2 * f * h3 +
    60|     (k : Γ(Y.H.left, Y.q.left ⁻¹ᵁ V)) * f * h4 + 2 * (k : Γ(Y.H.left, Y.q.left ⁻¹ᵁ V)) * hl

[theorem] GlobalTheory.T.heatOperator_conj_unitPow_corrections  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/HeatOperatorConjUnitPowCorrectionsStatement.lean:16-18, dom=6)
    16| theorem _root_.GlobalTheory.T.heatOperator_conj_unitPow_corrections : ∀ (R : Type) [CommRing R] (G : Over (Sp R)) [GrpObj G] [IsCommMonObj G] (n : ℕ) (dd : Fin n → Fld G.left) (Θ : Matrix (Fin n) (Fin n) R), Θᵀ = Θ → ∀ (u : Fin n → R) (d : Fld G.left) (W₀ Wp Wo : G.left.Opens) (p p' : Γ(G.left, Wp)) (k : ℕ) (g g' : Γ(G.left, Wo)), g * g' = 1 → Wo ≤ W₀ → IsField W₀ d → (∀ a, IsField W₀ (dd a)) → ∀ f, op G dd Θ u d p p' k Wo (g ^ k * f) = g ^ k * (op G dd Θ u d p p' k Wo f - 2 * (k : Γ(G.left, Wo)) * ∑ a, ∑ b, constFn G.hom Wo (Θ a b) * (dd b Wo g * g') * dd a Wo f + ((k : Γ(G.left, Wo)) ^ 2 * (2 * (d Wo g * g') - ∑ a, ∑ b, constFn G.hom Wo (Θ a b) * (dd a Wo g * g') * (dd b Wo g * g')) + (k : Γ(G.left, Wo)) * (2 * ∑ a, constFn G.hom Wo (u a) * (dd a Wo g * g') - ∑ a, ∑ b, constFn G.hom Wo (Θ a b) * dd a Wo (dd b Wo g * g'))) * f)
        (declaration spans 2 lines)

```

### 8. `res:P9.S4.R12.L7` — Severity: `major`

- **Issue:** Rewritten proof stated $c_1$ represents $2\pi'$ instead of $\pi'$ (`HeatMod.exists_heat_defect_zero` explicitly sets `ℓ₁ := π'`, `ℓ₂ := π - (1/2)w(·,·)`).
- **Fix applied:** Corrected `$2\pi'$` to `$\pi'$` in the proof of `res:P9.S4.R12.L7`.
- **Verbatim `rhq.py` evidence:**

```lean
[theorem] GlobalTheory.HeatMod.exists_heat_defect_zero  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsHeatOperatorPeriodDefectZero.lean:91-172, dom=29)
    91| theorem exists_heat_defect_zero : ∀ (R : Type) [CommRing R] [IsDomain R] [IsLocalRing R] [IsNoetherianRing R] [IsAdicComplete (maximalIdeal R) R] [Algebra ℚ R] (Dd : DegData R (maximalIdeal R)) (O : Type) [CommRing O] [StarRing O] [Module O Dd.toPre.X] (oa : Dd.toPre.OAct O) (Y : Ray oa) (n : ℕ) (v : Module.Basis (Fin n) R (TanM (𝟙 (Sp R)) Y.H)) (dd : Fin n → Fld Y.H.left), (∀ a, IsInv Y.H (v a) (dd a)) → ∀ (D : Derivation ℤ R R) (h : Heat Y.H Y.q.left Dd.toPre.P.L dd ⇑D) (w : Dd.toPre.X → Dd.toPre.X →+ R) (π π' : Dd.toPre.X → R), IsBasic Y h → HasDefect Y h (fun (k : ℕ) mu α => 2 * (k : R) * w mu α + 2 * (k : R) ^ 2 * π mu + 2 * (k : R) * π' mu) → (∀ mu mu' α, w (mu + mu') α = w mu α + w mu' α) → (∀ mu mu', w mu mu' = w mu' mu) → (∀ mu mu', π' (mu + mu') = π' mu + π' mu') → (∀ mu mu', π (mu + mu') = π mu + π mu' + w mu' mu) → ∃ h' : Heat Y.H Y.q.left Dd.toPre.P.L dd ⇑D, IsBasic Y h' ∧ HasDefect Y h' (fun _ _ _ => 0) := by
    92|   intro R _ _ _ _ _ _ Dd O _ _ _ oa Y n v dd hv D h w π π' hB hD hw1 hw2 hπ' hπ
    93|   let ℓ₁ : Dd.toPre.X →+ R := AddMonoidHom.mk' π' hπ'
    94|   let half : R := algebraMap ℚ R (1 / 2)
    95|   have h2 : (2 : R) * half = 1 := by
    96|     simp only [half]
    97|     rw [← map_ofNat (algebraMap ℚ R) 2, ← map_mul]
    98|     norm_num
    99|   let ℓ₂ : Dd.toPre.X →+ R := AddMonoidHom.mk' (fun x => π x - half * w x x) (fun a b => by
   100|     simp only [hπ, hw1, map_add]
   101|     rw [hw2 b a]
   102|     linear_combination (-(w a b)) * h2)
   103|   obtain ⟨c₁, hc₁⟩ := GlobalTheory.T.exists_torus_invariantField_const_coeffs R Dd O oa Y n v dd hv ℓ₁
   104|   obtain ⟨c₂, hc₂⟩ := GlobalTheory.T.exists_torus_invariantField_const_coeffs R Dd O oa Y n v dd hv ℓ₂
   105|   obtain ⟨M, hMs, hMa, hMg⟩ := GlobalTheory.T.exists_symmetric_second_order_operator_of_character_form R Dd O oa Y n v dd hv w hw1 hw2
   106|   obtain ⟨⟨a1, a2, a3⟩, kc, wt₂, pb₂⟩ := hc₂
   107|   let h' : Heat Y.H Y.q.left Dd.toPre.P.L dd ⇑D :=
   108|     { Θ := h.Θ + M
   109|       symm := by rw [Matrix.transpose_add, h.symm, hMs]
   110|       u := h.u - c₁
   111|       J := h.J
   112|       W := h.W
   113|       j := h.j
   114|       d := fun i O f => h.d i O f - combF Y.H.hom dd c₂ O f
   115|       p := h.p
   116|       p' := h.p'
   117|       cover := h.cover
   118|       le := h.le
   119|       lift := fun i => by
   120|         obtain ⟨⟨f1, f2, f3⟩, fc⟩ := h.lift i
   121|         refine ⟨⟨fun W hW f f' => ?_, fun W hW f f' => ?_, fun W W' hh hW f => ?_⟩, fun W hW r => ?_⟩
   122|         · dsimp only; rw [f1 W hW, a1 W le_top]; ring
   123|         · dsimp only; rw [f2 W hW, a2 W le_top]; ring
   124|         · dsimp only; rw [f3 W W' hh hW, a3 W W' hh le_top, map_sub]
   125|         · dsimp only; rw [fc W hW, kc, sub_zero]
```

### 9. `res:P9.S4.R12.L14` — Severity: `minor`

- **Issue:** Paragraph 2 credited properness of $t|_{W_{\mathrm{ab}}}$ (instead of quasi-compactness and separatedness of $t/\operatorname{Spec} R$) for extending sections from $W_{\mathrm{ab}}$ by multiplying by $(\prod t_i)^N$, and omitted the frame-unit conjugation `GlobalTheory.T.heatRingOperator_conj_by_pow_nonzero`.
- **Fix applied:** Corrected to quasi-compactness and separatedness of $t/\operatorname{Spec} R$, added frame-unit conjugation via `\LeanRef{GlobalTheory.T.heatRingOperator_conj_by_pow_nonzero}`, and tightened the final Leibniz display.
- **Verbatim `rhq.py` evidence:**

```lean
[theorem] GlobalTheory.HeatV.heat_values_of_isKS  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/HeatOperatorsKodairaSpencerFormalPointValues.lean:28-58, dom=84)
    28| theorem heat_values_of_isKS : ∀ (E : Type) [Field E] [NumberField E] [IsCMField E] (H : Host E) (R : Type) [CommRing R] [IsDomain R] [IsLocalRing R] [IsNoetherianRing R] [IsAdicComplete (maximalIdeal R) R] [Algebra ℚ R] (t : SAB H (Sp R)) (P : PELUnif (maximalIdeal R) t) (m : ℕ) (tt : Fin m → R) (gam : Fin m → LinearMap.BilinForm ℤ P.D.toPre.X), IsMonomial P.D.toPre tt gam → (∀ i, tt i ≠ 0) → (∀ p : Sp R, p ∈ abLocus t.G ↔ ∏ i, tt i ∉ p.asIdeal) → ∀ (n : ℕ) (v' : Module.Basis (Fin n) R (TanM (𝟙 (Sp R)) t.G)) (D : Derivation ℤ R R), ∀ (Ω : Type) [CommRing Ω] [IsDomain Ω] [IsLocalRing Ω] (φ : R →+* Ω) (x' : Sp Ω ⟶ t.G.left) (δ : Fin n → Derivation ℤ Ω Ω) (dd' : Fin n → Fld t.G.left), IsAdicComplete ((maximalIdeal R).map φ) Ω → x' ≫ t.G.hom = spMap φ → (∀ a, IsInv t.G (v' a) (dd' a)) → (∀ a r, δ a (φ r) = 0) → (∀ a O f, ⊤ ≤ x' ⁻¹ᵁ O → valR x' O (dd' a O f) = δ a (valR x' O f)) → (∀ O (f : Γ(t.G.left, O)), ⊤ ≤ x' ⁻¹ᵁ O → valR x' O f = 0 → f = 0) → ∀ (g : GlobalTheory.RayEv.Transport.Frame t.PP.L (x' ≫ 𝟙 t.G.left)), g.IsGen → ∀ (δL : Fin n → Derivation ℤ (FractionRing Ω) (FractionRing Ω)), (∀ a ω, δL a ((algebraMap Ω (FractionRing Ω)) ω) = (algebraMap Ω (FractionRing Ω)) (δ a ω)) → ∀ (Θ₁ : Matrix (Fin n) (Fin n) Γ(Sp R, ((Sp R).affineBasicOpen (U := (⟨⊤, isAffineOpen_top _⟩ : (Sp R).affineOpens)) ((Scheme.ΓSpecIso (CommRingCat.of R)).inv.hom (∏ i, tt i))).1)) (DV : Derivation ℤ Γ(Sp R, ((Sp R).affineBasicOpen (U := (⟨⊤, isAffineOpen_top _⟩ : (Sp R).affineOpens)) ((Scheme.ΓSpecIso (CommRingCat.of R)).inv.hom (∏ i, tt i))).1) Γ(Sp R, ((Sp R).affineBasicOpen (U := (⟨⊤, isAffineOpen_top _⟩ : (Sp R).affineOpens)) ((Scheme.ΓSpecIso (CommRingCat.of R)).inv.hom (∏ i, tt i))).1)), (∀ r, DV (((Sp R).presheaf.map (homOfLE ((Sp R).basicOpen_le (U := ⊤) ((Scheme.ΓSpecIso (CommRingCat.of R)).inv.hom (∏ i, tt i)))).op).hom ((Scheme.ΓSpecIso (CommRingCat.of R)).inv.hom r)) = ((Sp R).presheaf.map (homOfLE ((Sp R).basicOpen_le (U := ⊤) ((Scheme.ΓSpecIso (CommRingCat.of R)).inv.hom (∏ i, tt i)))).op).hom ((Scheme.ΓSpecIso (CommRingCat.of R)).inv.hom (D r))) → IsKS t ((Sp R).basicOpen ((Scheme.ΓSpecIso (CommRingCat.of R)).inv.hom (∏ i, tt i))) ((Sp R).affineBasicOpen (U := (⟨⊤, isAffineOpen_top _⟩ : (Sp R).affineOpens)) ((Scheme.ΓSpecIso (CommRingCat.of R)).inv.hom (∏ i, tt i))) (fun a => spMap (dualMap (((Sp R).presheaf.map (homOfLE ((Sp R).basicOpen_le (U := ⊤) ((Scheme.ΓSpecIso (CommRingCat.of R)).inv.hom (∏ i, tt i)))).op).hom.comp (Scheme.ΓSpecIso (CommRingCat.of R)).inv.hom)) ≫ (tv (v' a)).left) ⇑DV Θ₁ → ∃ (iota : Γ(Sp R, ((Sp R).affineBasicOpen (U := (⟨⊤, isAffineOpen_top _⟩ : (Sp R).affineOpens)) ((Scheme.ΓSpecIso (CommRingCat.of R)).inv.hom (∏ i, tt i))).1) →+* (FractionRing Ω)) (dt : Derivation ℤ (FractionRing Ω) (FractionRing Ω)) (u' : Fin n → (FractionRing Ω)) (p p' : (FractionRing Ω)), (∀ r, iota (((Sp R).presheaf.map (homOfLE ((Sp R).basicOpen_le (U := ⊤) ((Scheme.ΓSpecIso (CommRingCat.of R)).inv.hom (∏ i, tt i)))).op).hom ((Scheme.ΓSpecIso (CommRingCat.of R)).inv.hom r)) = (algebraMap Ω (FractionRing Ω)) (φ r)) ∧ (∀ r, dt ((algebraMap Ω (FractionRing Ω)) (φ r)) = (algebraMap Ω (FractionRing Ω)) (φ (D r))) ∧ ∀ (k : ℕ), 1 ≤ k → ∀ s : (FractionRing Ω), (∃ (r : R) (σ : SecM (𝟙 t.G.left) t.PP.L k) (ω : Ω), r ≠ 0 ∧ IsValue (𝟙 _) t.PP.L x' g k σ ω ∧ (algebraMap Ω (FractionRing Ω)) ω = (algebraMap Ω (FractionRing Ω)) (φ r) * (s)) → (∃ (r : R) (σ : SecM (𝟙 t.G.left) t.PP.L k) (ω : Ω), r ≠ 0 ∧ IsValue (𝟙 _) t.PP.L x' g k σ ω ∧ (algebraMap Ω (FractionRing Ω)) ω = (algebraMap Ω (FractionRing Ω)) (φ r) * (ringOp ⇑dt (fun a => ⇑(δL a)) (iota.mapMatrix Θ₁) u' p p' k s)) := by
    29|   intro E _ _ _ H R _ _ _ _ _ _ t P m tt gam hmon htt hab n v' D Ω _ _ _ φ x' δ dd' hcomp hx' hinv hδ hdd hinj g hg δL hδL
    30|     Θ₁ DV hDV hKS
    31|   have hc : (∏ i, tt i) ≠ 0 := Finset.prod_ne_zero_iff.2 fun i _ => htt i
    32|   obtain ⟨iota, hiota⟩ := GlobalTheory.T.exists_fractionField_map_basicOpen_formalPoint E H R t (∏ i, tt i) hc Ω φ x' hx' hinj
    33|   obtain ⟨J, W, j, d, u, pf, pf', hW, hcov, hle, hfld, hlift, hglue⟩ :=
    34|     GlobalTheory.T.exists_local_heatOperators_abelianLocus E H R t P m tt gam hmon htt hab _ rfl n v' D dd' hinv Θ₁ DV hDV hKS
    35|   obtain ⟨dt, u', p, p', hdt, hval⟩ := GlobalTheory.T.local_heat_operator_values_ring_operator_fraction_field E H R t _ hc n v' D Ω φ x' δ dd' hcomp hx' hinv hδ hdd hinj g hg δL hδL Θ₁ DV hDV
    36|     iota hiota J W j d u pf pf' hW hcov hle hfld hlift hglue
    37|   refine ⟨iota, dt, u', p, p', hiota, hdt, ?_⟩
    38|   rintro k hk s ⟨r0, σ, ω, hr0, hv, hω⟩
    39|   obtain ⟨r, σ', hr, hσ'⟩ := GlobalTheory.T.glued_heat_operators_preserve_sections_up_to_constant E H R t _ hc n dd' (fun a => (hinv a).1) D Θ₁ DV hDV J W j d u pf pf' hW hcov hle hfld
    40|     hlift hglue k σ r0
    41|   obtain ⟨ω', hv', hω'⟩ := hval k hk σ σ' r r0 ω hσ' hv
    42|   refine ⟨r * r0 ^ 2, σ', ω', mul_ne_zero hr (pow_ne_zero _ hr0), hv', ?_⟩
    43|   have hz : ∀ a, δL a ((algebraMap Ω (FractionRing Ω)) (φ r0)) = 0 := fun a => by rw [hδL, hδ, map_zero]
    44|   have hdc := hdt r0
    45|   rw [hω', hω]
    46|   simp only [map_mul, map_pow]
    47|   generalize (algebraMap Ω (FractionRing Ω)) (φ r0) = c at hz hdc ⊢
    48|   have h1 : ∀ a x, δL a (c * x) = c * δL a x := fun a x => by
    49|     rw [Derivation.leibniz, hz, smul_zero, add_zero, smul_eq_mul]
    50|   have h2 : dt (c * s) = c * dt s + s * dt c := by
    51|     rw [Derivation.leibniz, smul_eq_mul, smul_eq_mul]
    52|   simp only [ringOp, h1, h2, hdc, Finset.mul_sum]
    53|   have e1 : ∀ a b, iota.mapMatrix Θ₁ a b * (c * δL a (δL b s)) = c * (iota.mapMatrix Θ₁ a b * δL a (δL b s)) :=
    54|     fun a b => by ring
    55|   have e2 : ∀ a, u' a * (c * δL a s) = c * (u' a * δL a s) := fun a => by ring
    56|   simp only [e1, e2, ← Finset.mul_sum]
    57|   ring

[theorem] GlobalTheory.T.heatRingOperator_conj_by_pow_nonzero  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/HeatRingOperatorConjByPowNonzeroStatement.lean:15-17, dom=2)
    15| theorem _root_.GlobalTheory.T.heatRingOperator_conj_by_pow_nonzero : ∀ (Ω : Type) [CommRing Ω] [IsDomain Ω] (n : ℕ) (d : Derivation ℤ (FractionRing Ω) (FractionRing Ω)) (δ : Fin n → Derivation ℤ (FractionRing Ω) (FractionRing Ω)) (Θ : Matrix (Fin n) (Fin n) (FractionRing Ω)), (2 : FractionRing Ω) ≠ 0 → ∀ (u : Fin n → FractionRing Ω) (p p' c : FractionRing Ω), c ≠ 0 → ∃ (d' : Derivation ℤ (FractionRing Ω) (FractionRing Ω)) (u'' : Fin n → FractionRing Ω) (q q' : FractionRing Ω), (∀ y, (∀ a, δ a y = 0) → d' y = d y) ∧ ∀ (k : ℕ) (f : FractionRing Ω), ringOp ⇑d (fun a => ⇑(δ a)) Θ u p p' k (c ^ k * f) = c ^ k * ringOp ⇑d' (fun a => ⇑(δ a)) Θ u'' q q' k f
        (declaration spans 2 lines)

```

### 10. `res:P9.S4.R12.L15` — Severity: `major`

- **Issue:** Step 3 fabricated 'taking commutators with $\delta_e$' to extract $\Lambda_{a,e}\in\cO(D(s_i))$ (actual Lean `HeatLoc.symb_regular` forms $T(f+1,f')-T(f,f')=\sum\Lambda_{a,e}(\delta_{L,a}f)(\delta_{L,e}f')$ and contracts with regular dual $1$-forms on $D(s_i)$ via `exists_dual_oneForms_invariantFields_affineOpen`), dropped the $\frac{1}{k}$ factor on $d'_{i,j}$, failed to refine $(D(s_i))$ against $(U_j)$ to $W_{i,j}=D(s_i|_{U_j})$, and got the wrong sign $-\Lambda$ instead of $+\Lambda$ (`Heat.ZeroKS.ksRel_zero`).
- **Fix applied:** Rewrote Step 3 faithfully following `HeatLoc.symb_regular`, `exists_dual_oneForms_invariantFields_affineOpen`, and `Heat.ZeroKS.ksRel_zero` with the $\frac{1}{k}$ factor, cover $W_{i,j}=D(s_i|_{U_j})$, and sign $+\Lambda$.
- **Verbatim `rhq.py` evidence:**

```lean
[theorem] GlobalTheory.HeatLoc.symb_regular  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/HeatSymbolRegularOnSectionNonvanishingLocus.lean:103-165, dom=27)
   103| theorem symb_regular : ∀ (K : Type) [Field K] [CharZero K] (P₀ : Out.PolAV (Sp K)) (n : ℕ) (v : Module.Basis (Fin n) K (TanM (𝟙 (Sp K)) P₀.A)) (dd : Fin n → Fld P₀.A.left), (∀ a, IsInv P₀.A (v a) (dd a)) → ∀ (F : Type) [Field F] (ψ : K →+* F) (ξ : Sp F ⟶ P₀.A.left), ξ ≫ P₀.A.hom = spMap ψ → (∀ O (f : Γ(P₀.A.left, O)), ⊤ ≤ ξ ⁻¹ᵁ O → valR ξ O f = 0 → f = 0) → ∀ (δ : Fin n → Derivation ℤ F F), (∀ a O f, ⊤ ≤ ξ ⁻¹ᵁ O → valR ξ O (dd a O f) = δ a (valR ξ O f)) → ∀ (j₀ : P₀.L.ι), ⊤ ≤ ξ ⁻¹ᵁ P₀.L.U j₀ → ∀ (δ₀ : Derivation ℤ F F) (Λ : Matrix (Fin n) (Fin n) F), (∀ (k : ℕ), 1 ≤ k → ∀ σ τ : SecM (𝟙 P₀.A.left) P₀.L k, ∃ ρ : SecM (𝟙 P₀.A.left) P₀.L (3 * k), ∀ b c : F, b = valR ξ _ (σ.f fun _ => j₀) → c = valR ξ _ (τ.f fun _ => j₀) → (k : F) * b * (b * δ₀ c - c * δ₀ b) - ∑ a, ∑ e, Λ a e * δ a b * (b * δ e c - c * δ e b) = valR ξ _ (ρ.f fun _ => j₀)) → ∀ (k : ℕ), 1 ≤ k → ∀ s : SecM (𝟙 P₀.A.left) P₀.L k, ⊤ ≤ ξ ⁻¹ᵁ (Out.nonzeroLocus s) → (∀ f f' : Γ(P₀.A.left, (Out.nonzeroLocus s)), ∃ h : Γ(P₀.A.left, (Out.nonzeroLocus s)), valR ξ _ h = ∑ a, ∑ e, Λ a e * δ a (valR ξ _ f) * δ e (valR ξ _ f')) ∧ (∀ f : Γ(P₀.A.left, (Out.nonzeroLocus s)), ∃ f' : Γ(P₀.A.left, (Out.nonzeroLocus s)), valR ξ _ f' = (k : F) * δ₀ (valR ξ _ f) - ∑ a, ∑ e, Λ a e * (δ a (valR ξ _ (s.f fun _ => j₀)) / valR ξ _ (s.f fun _ => j₀)) * δ e (valR ξ _ f)) := by
   104|   intro K _ _ P₀ n v dd hdd F _ ψ ξ hξ hinj δ hδ j₀ hj₀ δ₀ Λ hyp k hk s hs
   105|   haveI := P₀.isAb.proper
   106|   haveI : CompactSpace P₀.A.left := QuasiCompact.compactSpace_of_compactSpace P₀.A.hom
   107|   haveI : QuasiSeparatedSpace P₀.A.left := quasiSeparatedSpace_of_quasiSeparated P₀.A.hom
   108|   obtain ⟨G₁, G₂⟩ := GlobalTheory.T.pointValue_eq_quotient_section_by_power_at_field P₀.A.left P₀.L P₀.isLB F ξ j₀ hj₀ k s hs
   109|   have hβ := valR_ne_zero_sec P₀.L ξ j₀ hj₀ k s hs
   110|   set β := valR ξ _ (s.f fun _ => j₀) with hβdef
   111|   have v1 : valR ξ (nonzeroLocus s) 1 = 1 := by rw [WtAlg.valR_eq' ξ _ hs, map_one, map_one]
   112|   have hM : ∀ m : ℕ, ((m + 1 : ℕ) : F) ≠ 0 := fun m h => by
   113|     have : ψ ((m + 1 : ℕ) : K) = 0 := by rw [map_natCast]; exact h
   114|     exact (Nat.cast_ne_zero.2 (Nat.succ_ne_zero m)) ((map_eq_zero ψ).1 this)
   115| 
   116|   have partD : ∀ f : Γ(P₀.A.left, nonzeroLocus s), ∃ f' : Γ(P₀.A.left, nonzeroLocus s),
   117|       valR ξ _ f' = (k : F) * δ₀ (valR ξ _ f) - ∑ a, ∑ e, Λ a e * (δ a β / β) * δ e (valR ξ _ f) := by
   118|     intro f
   119|     obtain ⟨m₁, h₁⟩ := G₁ 1
   120|     obtain ⟨m₂, h₂⟩ := G₁ f
   121|     set m := max m₁ m₂
   122|     obtain ⟨σ, hσ⟩ := h₁ (m + 1) (k * (m + 1)) (by omega) rfl
   123|     obtain ⟨τ, hτ⟩ := h₂ (m + 1) (k * (m + 1)) (by omega) rfl
   124|     obtain ⟨ρ, hρ⟩ := hyp (k * (m + 1)) (Nat.one_le_iff_ne_zero.2 (Nat.mul_ne_zero (by omega) (by omega))) σ τ
   125|     obtain ⟨g, hg⟩ := G₂ (3 * (m + 1)) (3 * (k * (m + 1))) (by ring) ρ
   126|     have e := hρ _ _ rfl rfl
   127|     rw [hσ, hτ, hg, v1, symb_eq δ δ₀ Λ _ _ β hβ k m, symb_one] at e
   128|     have e' : valR ξ _ g = ((m + 1 : ℕ) : F) * ((k : F) * δ₀ (valR ξ _ f) -
   129|         ∑ a, ∑ e, Λ a e * (δ a β / β) * δ e (valR ξ _ f)) := by
   130|       have h3 : β ^ (3 * (m + 1)) ≠ 0 := pow_ne_zero _ hβ
   131|       rw [mul_comm (valR ξ _ g)] at e
   132|       exact (mul_left_cancel₀ h3 e).symm
   133|     refine ⟨constFn P₀.A.hom _ (((m + 1 : ℕ) : K)⁻¹) * g, ?_⟩
   134|     rw [WtAlg.valR_mul'' ξ _ hs, GlobalTheory.LogKSBal.valR_constFn P₀.A.hom ξ hs hξ, e', map_inv₀, map_natCast,
   135|       ← _root_.mul_assoc, inv_mul_cancel₀ (hM m), _root_.one_mul]
   136| 

[theorem] GlobalTheory.Heat.ZeroKS.ksRel_zero  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/KodairaSpencerRelationZeroDerivationOfShifted.lean:107-248, dom=30)
   107| theorem ksRel_zero : ∀ (K : Type) [Field K] [CharZero K] (P₀ : Out.PolAV (Sp K)) (n : ℕ) (v : Module.Basis (Fin n) K (TanM (𝟙 (Sp K)) P₀.A)) (dd : Fin n → Fld P₀.A.left), (∀ a, IsInv P₀.A (v a) (dd a)) → ∀ (F : Type) [Field F] (ψ : K →+* F) (ξ : Sp F ⟶ P₀.A.left), ξ ≫ P₀.A.hom = spMap ψ → (∀ O (f : Γ(P₀.A.left, O)), ⊤ ≤ ξ ⁻¹ᵁ O → valR ξ O f = 0 → f = 0) → ∀ (δ : Fin n → Derivation ℤ F F), (∀ a O f, ⊤ ≤ ξ ⁻¹ᵁ O → valR ξ O (dd a O f) = δ a (valR ξ O f)) → ∀ (j₀ : P₀.L.ι), ⊤ ≤ ξ ⁻¹ᵁ P₀.L.U j₀ → ∀ (δ₀ : Derivation ℤ F F) (lam : Matrix (Fin n) (Fin n) K), lamᵀ = lam → (∀ r, δ₀ (ψ r) = 0) → ∀ (k : ℕ), 1 ≤ k → ∀ (I : Type) (s : I → SecM (𝟙 P₀.A.left) P₀.L k), ⨆ i, Out.nonzeroLocus (s i) = ⊤ → (∀ i, IsAffineOpen (Out.nonzeroLocus (s i))) → (∀ i, ⊤ ≤ ξ ⁻¹ᵁ Out.nonzeroLocus (s i)) → (∀ i, (∀ f : Γ(P₀.A.left, (Out.nonzeroLocus (s i))), ∃ f' : Γ(P₀.A.left, (Out.nonzeroLocus (s i))), valR ξ _ f' = (k : F) * δ₀ (valR ξ _ f) - ∑ a, ∑ e, ψ (lam a e) * (δ a (valR ξ _ ((s i).f fun _ => j₀)) / valR ξ _ ((s i).f fun _ => j₀)) * δ e (valR ξ _ f))) → KSRel P₀.A (𝟙 P₀.A.left) P₀.L dd (fun _ => 0) lam := by
   108|   intro K _ _ P₀ n v dd hinv F _ ψ ξ hξ hinj δ hδ j₀ hj₀ δ₀ lam hlam hδ₀ k hk I s hcov haff hξs hf'
   109|   have hk0 : (k : F) ≠ 0 := by
   110|     rw [← map_natCast ψ]
   111|     exact (map_ne_zero ψ).2 (Nat.cast_ne_zero.2 (by omega))
   112|   have heq : ∀ O (h : ⊤ ≤ ξ ⁻¹ᵁ O) (f g : Γ(P₀.A.left, O)), valR ξ O f = valR ξ O g → f = g := by
   113|     intro O h f g e
   114|     exact sub_eq_zero.1 (hinj O _ h (by rw [WtAlg.valR_sub' _ _ h, e, sub_self]))
   115|   have hsub : ∀ O : P₀.A.left.Opens, ¬ ⊤ ≤ ξ ⁻¹ᵁ O → Subsingleton Γ(P₀.A.left, O) := by
   116|     intro O hO
   117|     have hb : O = ⊥ := by
   118|       by_contra hne
   119|       refine hO (GlobalTheory.T.top_le_preimage_nonempty_open_of_pointValue_injective K P₀ F ψ ξ hξ hinj O ?_)
   120|       rw [Set.nonempty_iff_ne_empty]
   121|       intro he
   122|       exact hne (TopologicalSpace.Opens.ext (by simpa using he))
   123|     exact CommRingCat.subsingleton_of_isTerminal (P₀.A.left.sheaf.isTerminalOfEqEmpty hb)
   124|   have hδψ : ∀ a r, δ a (ψ r) = 0 := by
   125|     intro a r
   126|     have h1 := hδ a ⊤ (constFn P₀.A.hom ⊤ r) (fun _ _ => trivial)
   127|     rw [Adjust.inv_constFn P₀.A (v a) (dd a) (hinv a), WtAlg.valR_zero',
   128|       Adjust.valR_const P₀.A.hom ψ ξ hξ ⊤ (fun _ _ => trivial) r] at h1
   129|     exact h1.symm
   130|   let S0 : I → F := fun i => valR ξ _ ((s i).f fun _ => j₀)
   131|   let Tm : I → F → F := fun i x => ∑ a, ∑ e, ψ (lam a e) * (δ a (S0 i) / S0 i) * δ e x
   132|   let Dv : I → F → F := fun i x => δ₀ x - (k : F)⁻¹ * Tm i x
   133|   have Tm_add : ∀ i x y, Tm i (x + y) = Tm i x + Tm i y := by
   134|     intro i x y
   135|     simp only [Tm, map_add, mul_add, Finset.sum_add_distrib]
   136|   have Tm_mul : ∀ i x y, Tm i (x * y) = x * Tm i y + y * Tm i x := by
   137|     intro i x y
   138|     simp only [Tm, Derivation.leibniz, smul_eq_mul, Finset.mul_sum, ← Finset.sum_add_distrib]
   139|     exact Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun e _ => by ring
   140|   have Dv_add : ∀ i x y, Dv i (x + y) = Dv i x + Dv i y := by
   141|     intro i x y
   142|     simp only [Dv, map_add, Tm_add]; ring
   143|   have Dv_mul : ∀ i x y, Dv i (x * y) = x * Dv i y + y * Dv i x := by
   144|     intro i x y
   145|     simp only [Dv, Derivation.leibniz, smul_eq_mul, Tm_mul]; ring
   146|   have hd : ∀ i, ∃ d : Fld P₀.A.left, IsField (Out.nonzeroLocus (s i)) d ∧ ∀ O, O ≤ Out.nonzeroLocus (s i) →

[theorem] GlobalTheory.T.exists_dual_oneForms_invariantFields_affineOpen  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsDualOneFormsInvariantFieldsAffineOpenStatement.lean:14-16, dom=7)
    14| theorem _root_.GlobalTheory.T.exists_dual_oneForms_invariantFields_affineOpen : ∀ (K : Type) [Field K] [CharZero K] (P₀ : Out.PolAV (Sp K)) (n : ℕ) (v : Module.Basis (Fin n) K (TanM (𝟙 (Sp K)) P₀.A)) (dd : Fin n → Fld P₀.A.left), (∀ a, IsInv P₀.A (v a) (dd a)) → ∀ W : P₀.A.left.Opens, IsAffineOpen W → ∀ a : Fin n, ∃ (N : ℕ) (g f : Fin N → Γ(P₀.A.left, W)), ∀ b, ∑ i, g i * dd b W (f i) = if a = b then 1 else 0
        (declaration spans 2 lines)

```

### 11. `res:P9.S4.R12.L17` — Severity: `minor`

- **Issue:** Proof omitted the $e$-dependence of the additive homomorphism $\ell_e\colon P.D.X\to\kappa$ and wrote discrepancy $\kappa_0$ instead of $\kappa_0^e$ in `HeatUConn.uconn`.
- **Fix applied:** Restored $\ell_e$, $\kappa_0^e(1+\eps\,\ell_e(\alpha))$, and $\lambda(e,\mu)=e\,\ell_e(\mu)$ matching `HeatUConn.uconn` and `UnitsEval.units_eval`.
- **Verbatim `rhq.py` evidence:**

```lean
[theorem] GlobalTheory.HeatUConn.uconn  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/HeatOperatorSymbolZeroEqConnection.lean:303-365, dom=148)
   303| theorem uconn : ∀ (E : Type) [Field E] [NumberField E] [IsCMField E] (H : Host E) (k : Type) [Field k] [CharZero k] (m d : ℕ) (t : SAB H (Sp (ChartRing k m d))) (P : PELUnif (maximalIdeal (ChartRing k m d)) t) (gam : Fin m → LinearMap.BilinForm ℤ P.D.toPre.X), IsMonomial P.D.toPre (bdParam k m d) gam → LinearIndependent ℤ gam → (∀ p : Sp (ChartRing k m d), p ∈ abLocus t.G ↔ ∏ i, bdParam k m d i ∉ p.asIdeal) → letI := H.starRing; ∀ (Y : Ray P.oD) (n' : ℕ) (v' : Module.Basis (Fin n') (ChartRing k m d) (TanM (𝟙 (Sp (ChartRing k m d))) Y.H)) (dd : Fin n' → Fld Y.H.left), (∀ a, IsInv Y.H (v' a) (dd a)) → ∀ (D : Derivation ℤ (ChartRing k m d) (ChartRing k m d)) (q : Fin m → ChartRing k m d), (∀ i, D (bdParam k m d i) = q i * bdParam k m d i) → ∀ h : Heat Y.H Y.q.left P.D.toPre.P.L dd ⇑D, IsBasic Y h → HasDefect Y h (fun _ _ _ => 0) → (∀ a b, h.Θ a b ∈ maximalIdeal (ChartRing k m d)) → ∀ ρ : ChartRing k m d →+* DualNumber k, (∀ r, ρ r = TrivSqZeroExt.inl (MvPowerSeries.constantCoeff r) + TrivSqZeroExt.inr (MvPowerSeries.constantCoeff (D r))) → ∀ (B' : Over (Sp (DualNumber k))) [GrpObj B'] (π₁ π₂ : B'.left ⟶ P.D.toPre.P.A.left) (c' : P.D.toPre.X → (Sp (DualNumber k) ⟶ B'.left)), IsGrpPullback B' P.D.toPre.P.A (spMap ρ) π₁ → IsGrpPullback B' P.D.toPre.P.A (spMap (constHom ρ)) π₂ → (∀ (Z : Scheme.{0}) (x : Z ⟶ B'.left) (y : Z ⟶ Sp k), x ≫ B'.hom = y ≫ spMap (TrivSqZeroExt.fstHom k k k).toRingHom → x ≫ π₁ = x ≫ π₂) → (∀ y, c' y ≫ B'.hom = 𝟙 _ ∧ c' y ≫ π₁ = spMap ρ ≫ (P.D.toPre.c y).left ∧ c' y ≫ π₂ = spMap (constHom ρ) ≫ (P.D.toPre.c y).left) → ∀ w : LB.Iso (P.D.toPre.P.L.pull π₁) (P.D.toPre.P.L.pull π₂), w.IsGen → ∃ (κ : ℕ → (DualNumber k)ˣ) (ℓ : ℕ → P.D.toPre.X →+ k), ∀ (e : ℕ), 1 ≤ e → ∀ (α : P.D.toPre.X) (σ σ' : P.D.toPre.SecB e α), TActs Y h e α σ σ' → ∀ (Z : Scheme.{0}) (x : Z ⟶ B'.left) (xs : Fin 4 → (Z ⟶ B'.left)), (∀ j, xs j ≫ π₁ = (x ≫ π₁) ≫ P.D.toPre.famφB α j ∧ xs j ≫ π₂ = (x ≫ π₂) ≫ P.D.toPre.famφB α j ∧ xs j ≫ B'.hom = x ≫ B'.hom) → ∀ z J, Good P.D.toPre.P.L z J → sval σ (x ≫ π₁) z J * (∏ j, gm (xs j) z _ (w.s (fun _ => J (xs j ≫ π₂), fun _ => J (xs j ≫ π₁))) ^ DegPre.famε e j).val = gs (x ≫ B'.hom) z ⊤ ((Scheme.ΓSpecIso (CommRingCat.of (DualNumber k))).inv.hom ((κ e).val * (1 + TrivSqZeroExt.inr (ℓ e α)))) * (sval σ (x ≫ π₂) z J + gs (x ≫ B'.hom) z ⊤ ((Scheme.ΓSpecIso (CommRingCat.of (DualNumber k))).inv.hom (TrivSqZeroExt.inr ((2 * (e : k))⁻¹))) * sval σ' (x ≫ π₂) z J) := by
   304|   intro E _ _ _ H k _ _ m d t P gam hmon hlin hab
   305|   letI := H.starRing
   306|   intro Y n' v' dd hdd D q hq h hB hdef hΘ ρ hρ B' _ π₁ π₂ c' hπ₁ hπ₂ hcl hc' w hw
   307|   obtain ⟨A₀, _, m₀, hA₀⟩ : ∃ (A₀ : Over (Sp k)) (_ : GrpObj A₀) (m₀ : A₀.left ⟶ P.D.toPre.P.A.left),
   308|       IsGrpPullback A₀ P.D.toPre.P.A (spMap ((TrivSqZeroExt.fstHom k k k).toRingHom.comp ρ)) m₀ :=
   309|     ⟨_, _, _, isGrpPullback_pullback _ _⟩
   310|   have hcs : spMap (constHom ρ) = spMap (algebraMap k (DualNumber k)) ≫
   311|       spMap ((TrivSqZeroExt.fstHom k k k).toRingHom.comp ρ) := by
   312|     unfold constHom; rw [← Spec.map_comp]; rfl
   313|   let pr : B'.left ⟶ A₀.left := hA₀.1.lift π₂ (B'.hom ≫ spMap (algebraMap k (DualNumber k))) (by
   314|     rw [hπ₂.1.w, hcs, Category.assoc])
   315|   have hpr : pr ≫ m₀ = π₂ := hA₀.1.lift_fst _ _ _
   316|   have hpr' : pr ≫ A₀.hom = B'.hom ≫ spMap (algebraMap k (DualNumber k)) := hA₀.1.lift_snd _ _ _
   317|   have hpt : ∀ b : B'.left, π₁ b = π₂ b := by
   318|     have P0 := IsPullback.of_hasPullback B'.hom (spMap (TrivSqZeroExt.fstHom k k k).toRingHom)
   319|     have hs : Surjective (pullback.fst B'.hom (spMap (TrivSqZeroExt.fstHom k k k).toRingHom)) :=
   320|       MorphismProperty.of_isPullback (P := @Surjective) P0.flip GlobalTheory.ConstThickening.surjective_spMap_fst
   321|     intro b
   322|     obtain ⟨b0, rfl⟩ := hs.surj b
   323|     exact congrArg (fun f => f b0) (hcl _ _ _ pullback.condition)
   324|   have key : ∀ e : ℕ, ∃ (κ : (DualNumber k)ˣ) (ℓ : P.D.toPre.X →+ k), 1 ≤ e → ∀ (α : P.D.toPre.X)
   325|       (σ σ' : P.D.toPre.SecB e α), TActs Y h e α σ σ' → ∀ (Z : Scheme.{0}) (x : Z ⟶ B'.left)
   326|       (xs : Fin 4 → (Z ⟶ B'.left)), (∀ j, xs j ≫ π₁ = (x ≫ π₁) ≫ P.D.toPre.famφB α j ∧
   327|         xs j ≫ π₂ = (x ≫ π₂) ≫ P.D.toPre.famφB α j ∧ xs j ≫ B'.hom = x ≫ B'.hom) →
   328|       ∀ z J, Good P.D.toPre.P.L z J → sval σ (x ≫ π₁) z J * (∏ j, gm (xs j) z _
   329|           (w.s (fun _ => J (xs j ≫ π₂), fun _ => J (xs j ≫ π₁))) ^ DegPre.famε e j).val =
   330|         gs (x ≫ B'.hom) z ⊤ ((Scheme.ΓSpecIso (CommRingCat.of (DualNumber k))).inv.hom
   331|           (κ.val * (1 + TrivSqZeroExt.inr (ℓ α)))) *
   332|         (sval σ (x ≫ π₂) z J + gs (x ≫ B'.hom) z ⊤ ((Scheme.ΓSpecIso (CommRingCat.of (DualNumber k))).inv.hom
   333|           (TrivSqZeroExt.inr ((2 * (e : k))⁻¹))) * sval σ' (x ≫ π₂) z J) := by
   334|     intro e
   335|     by_cases he : 1 ≤ e
```

### 12. `res:P9.S4.R09.L8` — Severity: `major`

- **Issue:** Over-cited `\cref{res:P9.S4.R06.L3}` for both splitting $G_1$ and `IsMumPol` on polarised $Q$ (only `R06.L3(i)` splits the idempotent directly; bi-rigidification and refinement uniformisation use `canonicalFamily_bundle_birigid_symmetric` and `canonical_mumford_family_uniformises_refinements`), and misdescribed `CanonTors.galois_fixed` as fixing all of $G'[n_0]$ before projecting back (actual proof tracks the $e_0$-fixed image $y=\iota(x)$ through $Q_{n_0}(D',\overline K)$ via `UT.Cl.galois_holds`).
- **Fix applied:** Cited `\cref{res:P9.S4.R06.L3}(i)` for splitting $\eta_{G'}(e_0)$, cited `canonicalFamily_bundle_birigid_symmetric` and `canonical_mumford_family_uniformises_refinements` for `(i)`, and rewrote the Galois-invariance argument in `(iii)` faithfully via $y=\iota(x)$, $Q_{n_0}(D',\overline{\operatorname{Frac}(R)})$, and `\LeanRef{GlobalTheory.UT.Cl.galois_holds}`.
- **Verbatim `rhq.py` evidence:**

```lean
[theorem] GlobalTheory.Mum.exists_canonOn_of_isMonomialTau  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsCanonicalMumfordFamilyMonomialPeriods.lean:28-47, dom=213)
    28| theorem exists_canonOn_of_isMonomialTau : ∀ (R : Type) [CommRing R] [IsDomain R] [IsLocalRing R], IsCN R → ∀ Q : Data R, Q.IsPos (maximalIdeal R) → ∀ (m : ℕ) (t : Fin m → R) (β : Fin m → LinearMap.BilinForm ℤ Q.X), Q.IsMonomialTau t β → (∀ i, t i ≠ 0) → (∀ i y z, β i y z = β i z y) → (∀ i y, 0 ≤ β i y y) → (∀ y, y ≠ 0 → ∃ i, 0 < β i y y) → ∃ (G : Over (Sp R)) (_ : GrpObj G) (_ : IsCommMonObj G) (P : LB (G2 G).left), IsMumPol Q G P ∧ CanonOn Q (PrimeSpectrum.basicOpen (∏ i, t i)) G P := by
    29|   intro R _ _ _ hR Q hQ m t β hm ht hs h0 h1
    30|   have hpd : ((GlobalTheory.W8 + GlobalTheory.W8.transpose).map (Int.cast : ℤ → ℝ)).PosDef := by
    31|     rw [GlobalTheory.w8_add_transpose_eq_e8]; exact GlobalTheory.e8_posDef
    32|   have hdet : IsUnit (GlobalTheory.W8 + GlobalTheory.W8.transpose).det := by
    33|     rw [GlobalTheory.w8_add_transpose_eq_e8, GlobalTheory.e8_det_eq_one]; exact isUnit_one
    34|   obtain ⟨D', pr, xe, w, h₁, h₂, h₃, h₄, h₅⟩ := GlobalTheory.T.exists_degData_tensor_posDef_unimodular_form R hR Q hQ GlobalTheory.W8 hpd hdet
    35|   obtain ⟨F⟩ := GlobalTheory.T.nonempty_of_tensorData_posDef_unimodular R hR Q D' GlobalTheory.W8 hpd hdet (by norm_num) pr xe w h₁ h₂ h₃ h₄ h₅
    36|   obtain ⟨β', hβ', -⟩ := GlobalTheory.T.polarisedDegeneration_tensorPower_monomial R Q D'.toPre GlobalTheory.W8 pr xe hpd ⟨h₁, h₂, h₃, w, h₄, h₅⟩ m t β hm ht hs h0 h1
    37|   have hB : Base R := ⟨⟨hR.1, inferInstance, hR.2.1, hR.2.2.1⟩, hR.2.2.2⟩
    38|   obtain ⟨G', iG, cG, A', hsa, ⟨U'⟩⟩ := GlobalTheory.T.hasSemiAbelianUniformisation_complete_normal_base R hB D'
    39|   obtain ⟨oA, oG, hlin⟩ := GlobalTheory.T.exists_ringAction_extension_to_uniformised_semiAbelian R hB D' A' G' hsa U' F.O F.o
    40|   have hidem : oG.act F.e ≫ oG.act F.e = oG.act F.e := by rw [← oG.map_mul, F.idem]
    41|   obtain ⟨G, iG2, cutoffSecondDeriv, inc, pr', hsaG, hinc, hpr, e₁, e₂⟩ :=
    42|     GlobalTheory.Mum.IdemImage.isSemiAbelian_image (Sp R) G' hsa (oG.act F.e) (oG.hom F.e) hidem
    43|   have hL : (abelian₂ G' U'.LG.L).IsLB := ReciprocityTheory.ChartRestriction.G.DVR.linComb_isLB _ U'.LG.isLB _ _
    44|   have hC : CanonOn Q (PrimeSpectrum.basicOpen (∏ i, t i)) G _ := ⟨pull_isLB hL _, D', F, A', G', iG, cG, U', oA, oG, inc, pr',
    45|     fun y => hβ'.psiUnitOn y fun p hp => hp, hsa, hlin, hinc, hpr, e₁, e₂, ⟨idIso _, idIso_isGen (pull_isLB hL _)⟩⟩
    46|   exact ⟨G, iG2, cutoffSecondDeriv, _, ⟨hR, hQ, hsaG, GlobalTheory.T.canonicalFamily_bundle_birigid_symmetric R hR Q G _ hC.canon, GlobalTheory.T.canonical_mumford_family_uniformises_refinements R hR Q G _ hsaG hC.canon⟩, hC⟩


[theorem] GlobalTheory.Mum.CanonTors.galois_fixed  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/TorsionGaloisFixedCanonicalNDividedFamily.lean:20-76, dom=53)
    20| theorem galois_fixed : ∀ {o W : Type} [CommRing o] [CommRing W] [IsLocalRing W] (T : TautBase o W) (R : Type) [CommRing R] [IsDomain R] [IsLocalRing R] (iw : W →+* R) {I : Type} [Fintype I] (s : I → R) (ε : I → LinearMap.BilinForm ℤ (Fin T.r → ℤ)) (n : ℕ), IsCN R → 1 ≤ n → IsUnit (n : R) → ∀ ζ : R, IsPrimitiveRoot ζ n → ∀ (Q : Data R) (e : Q.X ≃+ (Fin T.r → ℤ)), DataFrom T iw s ε n Q e → TorsRat Q.B n → ∀ (G : Over (Sp R)) [GrpObj G] [IsCommMonObj G] (P : LB (G2 G).left), Canon Q G P → ∀ (σ : AlgebraicClosure (FractionRing R) ≃ₐ[FractionRing R] AlgebraicClosure (FractionRing R)) (x : Over.mk (spMap (algebraMap (FractionRing R) (AlgebraicClosure (FractionRing R))) ≫ jK R) ⟶ G), x ^ n = 1 → spMap σ.toAlgHom.toRingHom ≫ x.left = x.left := by
    21|   intro o W _ _ _ T R _ _ _ iw I _ s ε n hCN hn hnu ζ hζ Q e hD hQ G _ _ P hC σ x hx
    22|   obtain ⟨-, D', F, A', G', _, _, U', oA, oG, inc, pr, hG', hlin, hinc, hpr, hip, hpi, -⟩ := hC
    23|   haveI : CharZero R := hCN.2.2.2
    24|   have hadm : AdmBase R (maximalIdeal R) := ⟨hCN.1, inferInstance, hCN.2.1, hCN.2.2.1⟩
    25|   obtain ⟨y, hy0⟩ : ∃ y : (Over.map (jK R)).obj (TFK (R := R) (AlgebraicClosure (FractionRing R))) ⟶ G', y = x ≫ inc := ⟨_, rfl⟩
    26|   obtain ⟨h, hh0⟩ : ∃ h : TFK (R := R) (AlgebraicClosure (FractionRing R)) ⟶ (Over.pullback (jK R)).obj G',
    27|     h = (Over.mapPullbackAdj (jK R)).unit.app _ ≫ (Over.pullback (jK R)).map y := ⟨_, rfl⟩
    28|   have hy : y ^ n = 1 := by
    29|     rw [hy0, ← MonObj.pow_comp, hx, MonObj.one_comp]
    30|   have hmp : ∀ m : ℕ, (Over.pullback (jK R)).map (y ^ m) = ((Over.pullback (jK R)).map y) ^ m := by
    31|     intro m
    32|     induction m with
    33|     | zero => simp [Functor.map_one]
    34|     | succ m ih => rw [pow_succ, Functor.map_mul, ih, pow_succ]
    35|   have hh : h ^ n = 1 := by
    36|     rw [hh0, ← MonObj.comp_pow, ← hmp, hy, Functor.map_one, MonObj.comp_one]
    37|   haveI := U'.gen_hom
    38|   obtain ⟨a, ha0⟩ : ∃ a : TFK (R := R) (AlgebraicClosure (FractionRing R)) ⟶ A'.A, a = h ≫ U'.gen.hom := ⟨_, rfl⟩
    39|   have ha : a ^ n = 1 := by
    40|     rw [ha0, ← MonObj.pow_comp, hh, MonObj.one_comp]
    41|   have hye : y ≫ oG.act F.e = y := by
    42|     rw [hy0, ← hpi, Category.assoc, ← Category.assoc inc, hip, Category.id_comp]
    43|   have hae : a ≫ oA.act F.e = a := by
    44|     rw [ha0, Category.assoc, ← hlin.ext, hh0]
    45|     simp only [Category.assoc]
    46|     rw [← Functor.map_comp_assoc, hye]
    47|   obtain ⟨f, hT, -⟩ := GlobalTheory.TorsionIso.torsion_clause R (maximalIdeal R) hadm D' A' G' hG' U'
    48|     (AlgebraicClosure (FractionRing R)) n hn
    49|   obtain ⟨p, hp⟩ := hT.2.1 a ha
    50|   obtain ⟨p₁, hy₁, hg₁, he₁⟩ := GlobalTheory.T.exists_equivalent_idempotent_image_fixed_torsion R hCN n hn hnu Q D' F A' G' U' oA oG hG' hlin a ha hae p ((hT.1 p a).2 hp.symm)
    51|   have hf₁ : f p₁ = a := ((hT.2.2.1 p₁ p).2 he₁).trans hp
    52|   obtain ⟨⟨p₁', hext⟩, hpt, hiff⟩ := GlobalTheory.UT.Cl.galois_holds R (maximalIdeal R) hadm D' A' G' hG' U'
    53|     (AlgebraicClosure (FractionRing R)) (AlgebraicClosure (FractionRing R)) σ.toAlgHom n hn p₁
    54|   obtain ⟨a', ha'⟩ := hpt a
    55|   have h2 := (hiff p₁' a a' hext ha').1 ((hT.1 p₁ a).2 hf₁.symm)
    56|   have heq := GlobalTheory.T.idempotent_image_nDividedPoint_galoisConj_equiv T R iw s ε n hCN hn hnu ζ hζ Q e hD hQ D' F A' G' U' oA oG hG' hlin σ p p₁ p₁' hy₁ hg₁ hext
    57|   have haa : a' = a := ((hT.1 p₁' a').1 h2).trans (((hT.2.2.1 p₁ p₁').2 heq).symm.trans hf₁)
    58|   rw [haa] at ha'

[theorem] GlobalTheory.T.canonicalFamily_bundle_birigid_symmetric  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/CanonicalFamilyBundleBirigidSymmetricStatement.lean:12-14, dom=18)
    12| theorem _root_.GlobalTheory.T.canonicalFamily_bundle_birigid_symmetric : ∀ (R : Type) [CommRing R] [IsDomain R] [IsLocalRing R], IsCN R → ∀ (Q : Data R) (G : Over (Sp R)) [GrpObj G] [IsCommMonObj G] (P : LB (G2 G).left), Canon Q G P → IsBiRig G P
        (declaration spans 2 lines)

=== SIG GlobalTheory.T.canonical_mumford_family_uniformises_refinements ===
[theorem] GlobalTheory.T.canonical_mumford_family_uniformises_refinements  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/CanonicalMumfordFamilyUniformisesRefinementsStatement.lean:12-14, dom=12)
    12| theorem _root_.GlobalTheory.T.canonical_mumford_family_uniformises_refinements : ∀ (R : Type) [CommRing R] [IsDomain R] [IsLocalRing R], IsCN R → ∀ (Q : Data R) (G : Over (Sp R)) [GrpObj G] [IsCommMonObj G] (P : LB (G2 G).left), IsSemiAbelian G → Canon Q G P → ∀ (R' : Type) [CommRing R'] [IsDomain R'] [IsLocalRing R'] (ρ : R →+* R'), IsCN R' → Function.Injective ρ → ρ.Finite → ∀ (D : DegData R' (maximalIdeal R')) (ε : D.toPre.X ≃+ Q.X), Refines Q ρ D.toPre ε → ∃ (G' : Over (Sp R')) (_ : GrpObj G') (_ : IsCommMonObj G') (π : G'.left ⟶ G.left) (π₂ : (G2 G').left ⟶ (G2 G).left) (A : PolAV (Sp (FractionRing R'))) (U : Unif (maximalIdeal R') D A G'), IsGrpPullback G' G (spMap ρ) π ∧ IsSquare π π₂ ∧ LBIso (abelian₂ G' U.LG.L) (P.pull π₂)
        (declaration spans 2 lines)


[theorem] GlobalTheory.UT.Cl.galois_holds  (Development/AbelianVarietyTheory/Proofs/UniformizationProofs/GaloisHolds.lean:25-32, dom=1)
    25| theorem galois_holds : AllU fun {_} _ _ {_} {_} {_} {_} _ _ U => Cl.Galois U
        (declaration spans 7 lines)

```

### 13. `res:P9.S4.R09.L9` — Severity: `major`

- **Issue:** Cited `\cref{res:P9.S4.R06}` for uniqueness of the generic fibre of a Mumford uniformisation, whereas `R06` states only existence.
- **Fix applied:** Replaced broken citation with `\LeanRef{GlobalTheory.exists_generic_iso_of_unif}` (and classical reference Faltings--Chai, Ch.~III, \S4).
- **Verbatim `rhq.py` evidence:**

```lean
[theorem] GlobalTheory.TChart.sameFib_trait_chart  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/TraitChartGenericFibresSame.lean:22-67, dom=61)
    22| theorem sameFib_trait_chart : ∀ {g n : ℕ} {φ : InvFun ℤ} (F : SFam g n (zetaAway n)) (C : Taut (zetaAway n) g n φ) (G₁ : Over (Sp C.R)) [GrpObj G₁] [IsCommMonObj G₁] (P : LB (G2 G₁).left), IsMumPol C.Q G₁ P → GlobalTheory.Mum.CanonOn C.Q (PrimeSpectrum.basicOpen (∏ k, C.t k)) G₁ P → ∀ (T : GlobalTheory.Poinc.Trait F) (V' : Type) [CommRing V'] [IsDomain V'] [IsLocalRing V'] (θ : C.R →+* V') (f : T.V →+* V') (fK : FractionRing T.V →+* FractionRing V'), IsCN V' → IsLocalHom θ → (∀ k, θ (C.s k) ≠ 0) → (∀ a, fK (algebraMap T.V _ a) = algebraMap V' _ (f a)) → ∀ (D' : DegData V' (maximalIdeal V')) (e : D'.toPre.X ≃+ (Fin C.T.r → ℤ)), DegFrom C.T (θ.comp C.iw) (fun k => θ (C.s k)) C.form n D'.toPre e → ∀ (G' : Over (Sp V')) [GrpObj G'] [IsCommMonObj G'] (πG : G'.left ⟶ T.G.left) (A' : PolAV (Sp (FractionRing V'))) (U' : Unif (maximalIdeal V') D' A' G'), IsUnifAlong F T.y (T.U.gen.hom.left ≫ T.α) f πG U' → SameFib F.univ.A F.univ.P (spMap fK ≫ T.y) G₁ P (spMap ((algebraMap V' (FractionRing V')).comp θ)) := by
    23|   intro g n φ F C G₁ _ _ P hP hC T V' _ _ _ θ f fK hV' hθ hs hfK D' e hDF G' _ _ πG A' U' hU
    24|   obtain ⟨G'', _, _, π, π₂, A'', U'', hπ, hπ₂, hΛ''⟩ := GlobalTheory.T.unif_pullback_of_canonical_on C G₁ P hP hC V' θ hV' hθ hs D' e hDF
    25|   obtain ⟨hG', κ, πK, α, α₂, hκ, -, hα, hα₂, hΛ', -⟩ := hU
    26| 
    27|   have hκ' : κ = spMap fK := by
    28|     haveI := GlobalTheory.Mum.EvenDesc.mono_jK T.V
    29|     rw [← cancel_mono (jK T.V), hκ]
    30|     have e₁ : (algebraMap V' (FractionRing V')).comp f = fK.comp (algebraMap T.V (FractionRing T.V)) :=
    31|       RingHom.ext fun a => (hfK a).symm
    32|     show Spec.map _ ≫ Spec.map _ = Spec.map _ ≫ Spec.map _
    33|     rw [← Spec.map_comp, ← Spec.map_comp]
    34|     exact congrArg (fun r => Spec.map (CommRingCat.ofHom r)) e₁
    35|   subst hκ'
    36|   have hsG'' : IsSemiAbelian G'' := GlobalTheory.Mum.EvenDesc.isSemiAbelian_of_isGrpPullback hπ hP.2.2.1
    37|   have hsG' : IsSemiAbelian G' := GlobalTheory.Mum.EvenDesc.isSemiAbelian_of_isGrpPullback hG' T.semi
    38|   have hAdm : AdmBase V' (maximalIdeal V') := ⟨hV'.1, inferInstance, hV'.2.1, hV'.2.2.1⟩
    39|   obtain ⟨hD, -⟩ := GlobalTheory.DegPullId.exists_isPullDeg_id_self V' _ hAdm D'
    40|   obtain ⟨ψ, hψm, hψL, -⟩ := GlobalTheory.exists_generic_iso_of_unif GlobalTheory.firstFiveLaws.1 GlobalTheory.firstFiveLaws.2.1 V'
    41|     (maximalIdeal V') hAdm (maximalIdeal.isMaximal V').ne_top D' D' A'' A' G'' G' hsG'' hsG' U'' U' hD
    42|   haveI := hψm
    43|   haveI := U''.gen_hom
    44|   haveI : IsMonHom U''.gen.symm.hom := inferInstanceAs (IsMonHom U''.gen.inv)
    45| 
    46|   let b : A'.A.left ⟶ G''.left := ψ.hom.left ≫ U''.gen.inv.left ≫ pullback.fst G''.hom (jK V')
    47|   have hb : IsGrpPullback A'.A G'' (jK V') b :=
    48|     ((isGrpPullback_of_iso ψ).comp ((isGrpPullback_of_iso U''.gen.symm).comp
    49|       (isGrpPullback_pullback G'' (jK V')))).congr (by simp only [Category.id_comp]) rfl
    50|   obtain ⟨b₂, hb₂, hΛb⟩ := GlobalTheory.Mum.lbIso_lam_pull_of_isGrpPullback _ _ (jK V') G'' A'.A b hb
    51|   have hPLB : P.IsLB := hP.2.2.2.1.1
    52|   have hL : LBIso A'.L (U''.LG.L.pull b) :=
    53|     LBIso.trans A'.isLB (pull_isLB A''.isLB _) (pull_isLB U''.LG.isLB _) hψL
    54|       (GlobalTheory.GenSpread.lbIso_pull_comp (ψ.hom.left ≫ U''.gen.inv.left)
    55|         (by rw [Category.assoc, ← Over.comp_left, Iso.inv_hom_id, Over.id_left, Category.comp_id])
    56|         (by simp only [b, Category.assoc]) U''.ext)
    57|   have hΛA : LBIso (abelian₂ A'.A A'.L) (P.pull (b₂ ≫ π₂)) :=
    58|     hΛb U''.LG.L A'.L _ P π₂ U''.LG.isLB A'.isLB hPLB hL hΛ''
    59|   have hθK : spMap ((algebraMap V' (FractionRing V')).comp θ) = jK V' ≫ spMap θ := by
    60|     show Spec.map _ = Spec.map _ ≫ Spec.map _
    61|     rw [← Spec.map_comp]; rfl
    62|   refine ⟨A'.A, inferInstance, inferInstance, α, α₂, b ≫ π, b₂ ≫ π₂, hα, hα₂,
    63|     (hb.comp hπ).congr hθK.symm rfl, ⟨?_, ?_⟩, ?_⟩
    64|   · rw [Category.assoc, hπ₂.1, ← Category.assoc, hb₂.1, Category.assoc]
    65|   · rw [Category.assoc, hπ₂.2, ← Category.assoc, hb₂.2, Category.assoc]
    66|   · exact LBIso.trans (pull_isLB F.univ.isLB _) (DVR.linComb_isLB _ A'.isLB _ _) (pull_isLB hPLB _) hΛ'.symm hΛA


[theorem] GlobalTheory.exists_generic_iso_of_unif  (Development/AbelianVarietyTheory/Proofs/DegenerationProofs/ExistsGenericIsoOfUniformisationsIsoData.lean:251-271, dom=1)
   251| theorem exists_generic_iso_of_unif : Laws → Laws2 → ∀ (R : Type) [CommRing R] [IsDomain R] (I : Ideal R), AdmBase R I → I ≠ ⊤ → ∀ (D D' : DegData R I) (A A' : PolAV (Sp (FractionRing R))) (G G' : Over (Spec (CommRingCat.of R))) [GrpObj G] [IsCommMonObj G] [GrpObj G'] [IsCommMonObj G'], IsSemiAbelian G → IsSemiAbelian G' → ∀ (U : Unif I D A G) (U' : Unif I D' A' G') (hD : IsPullDeg (RingHom.id R) D.toPre D'.toPre), ∃ ψ : A'.A ≅ A.A, IsMonHom ψ.hom ∧ LBIso A'.L (A.L.pull ψ.hom.left) ∧ (∀ (F : Type) [Field F] [Algebra (FractionRing R) F] (k : ℕ), 1 ≤ k → ∀ (p : QkPt D.toPre F k) (p' : QkPt D'.toPre F k) (x' : TFK (R := R) F ⟶ A'.A), p'.y = hD.xe.symm p.y → IsPullGtF (RingHom.id R) hD F p.g p'.g → (QkToAkU U'.toUnifPre F k p' x' ↔ QkToAkU U.toUnifPre F k p (x' ≫ ψ.hom))) ∧ ∀ (O : Type) [CommRing O] [StarRing O] [Module O D.toPre.X] [Module O D'.toPre.X] (o : D.OAct O) (o' : D'.OAct O) (oA : A.OAct O) (oA' : A'.OAct O) (oG : RingAct G O) (oG' : RingAct G' O), U.OLinear O o oA oG → U'.OLinear O o' oA' oG' → (∀ (x : O) y, hD.xe (x • y) = x • hD.xe y) → (∀ x, o'.onB.act x ≫ hD.e.hom = hD.e.hom ≫ (Over.pullback (specOf (RingHom.id R))).map (o.onB.act x)) → ∀ x, oA'.act x ≫ ψ.hom = ψ.hom ≫ oA.act x := by
   252|   intro hL _ R _ _ I hR hI D D' A A' G G' _ _ _ _ hG hG' U U' hD
   253|   obtain ⟨j, hj⟩ := exists_levelIso U.toUnifPre U'.toUnifPre hD hL.globalFns
   254|   have hE := hj.enough hL.globalFns U.expand U'.expand
   255|   obtain ⟨Φ, wG, hw⟩ := exists_genericRel hL R I hR D D' A A' G G' hG hG' U U' hD j hj hE
   256|   obtain ⟨ψ, hψ⟩ : ∃ ψ : A'.A ≅ A.A, Φ.hom ≫ U.gen.hom = U'.gen.hom ≫ ψ.hom :=
   257|     ⟨U'.gen.symm ≪≫ Φ ≪≫ U.gen, by simp⟩
   258|   have := U.gen_hom
   259|   have := U'.gen_hom
   260|   have hm : IsMonHom ψ.hom := hL.rigidity _ _ _ A'.isAb A.isAb _ (by
   261|     rw [← IsMonHom.one_hom U'.gen.hom, Category.assoc, ← hψ, ← Category.assoc, hw.one hL hR hI hG hG' hj hE,
   262|       IsMonHom.one_hom])
   263|   obtain ⟨w, hw₀⟩ := U.ext
   264|   obtain ⟨w', hw'⟩ := U'.ext
   265|   obtain ⟨v, hv, -⟩ := hw.exists_iso hL.globalFns hR hG hG' hj ψ hψ hw₀ hw'
   266|   refine ⟨ψ, hm, ⟨v, (isGen_iff v).2 hv⟩, fun F _ _ k hk p p' x' hy hg =>
   267|     hw.qkToAk_iff hL.globalFns hR hG hG' hj ψ hψ F k hk p p' x' hy hg, ?_⟩
   268|   intro O _ _ _ _ o o' oA oA' oG oG' lin lin' hx hB x
   269|   have h := hw.comm hL hR hI hG hG' hj hE (oG'.act x) (oG.act x) (hj.act_comm hL.globalFns lin lin' hx hB x)
   270|   rw [← cancel_epi U'.gen.hom, ← reassoc_of% (lin'.ext x), ← hψ, ← reassoc_of% hψ, reassoc_of% h, lin.ext x]
```

### Other Proofs Verified Clean

- Added lemmas `res:P9.S4.R11.L14`, `L15`, `L18`, `res:P9.S4.R12.L10`, `L11`, `L13`, `L16`, `res:P9.S4.R09.L6`, `L7`: proof bodies verified against `clsOpen`, `UCanon.isRigid_canon`, `Desc.UnionLocal.exists_locGrp_range_eq`, `PullbackWeightZero.exists_comb_dlg_add_cob`, `HeatInvLift.exists_invLift_symmKS`, `InvLiftSymm.exists_symm_invLift`, `FormalOrigin.exists_formalPoint`, `HeatPts.exists_horizontal_section`, `PtsHoriz.transl_horizontal`, `Poinc.Sep.Coef.coef_monomial`, `TChart.exists_degFrom_of_trait`, `TChart.exists_lowBase_of_trait`, `PolBundleLocEt.exists_rigLB_sFam_etale`, `PolRootComplete.root_of_closedFibre`, `TChart.exists_periods_of_pull`, `PerRoot.exists_roots_of_periods` — all steps valid and all `\cref`/`\LeanRef` citations accurate.
- Rewritten outer proofs `res:P9.S4.R11.L4`, `L6`, `L7`, `L8`, `res:P9.S4.R12.L8`, `L9`, `R12`, `res:P9.S4.R09.L4`, `L5`: all verified against Lean bodies and `outer_and_ledger_dom.txt` (with `res:P9.S4.R12.L7` repaired above).

## LEDGER REMARKS

- **`rem:P9.S4.R12.ledger` (DELETED in Pass 3 — CONFIRMED HONEST):** Every sub-construction previously listed in `rem:P9.S4.R12.ledger` is now genuinely proved on the page via `res:P9.S4.R12.L10`--`L17`, `res:A.9.26`(b), and `res:A.9.27`(a)--(b). All remaining `\LeanRef` leaves inside `R12.L7`--`L17` were verified in `decls.sqlite`: every non-classical leaf has `dom <= 47` (the only larger leaf is classical `GlobalTheory.T.invariant_fields_cech_h1_relation`, `dom=97`, corresponding to `\cref{res:A.9.27}(b)`). Literature comparison with Lan / Faltings--Chai Ch.~III \S9 is retained in the proof of `res:P9.S4.R12`. Zero non-generated section files (`P0`..`P15`, `P16_S13_a`, `P16_S13_b`, `P16_S14`) reference `rem:P9.S4.R12.ledger` (only the generated table `P16_S15.tex` line 104).
- **`rem:P9.S4.R11.ledger` (REMAINS — CONFIRMED HONEST AND EXACT):** Label and literature comparison paragraph preserved verbatim. `R11.L4` and `R11.L8` are genuinely completely closed (all remaining leaves have `dom <= 34`). Lists ONLY the 3 genuinely deep remaining open items with verified exact `dom` counts from `decls.sqlite`:
  1. `res:P9.S4.R11.L5`: `GlobalTheory.T.exists_finite_theta_tuples_least_orders_unitary` (`dom=62`), `GlobalTheory.T.exists_unitaryApproxPoincareSeries` (`dom=279`), `GlobalTheory.UPoinc.DescentPow.exists_idealSheaf_comap_uValThru` (`dom=295` total, `+16` beyond `exists_unitaryApproxPoincareSeries`).
  2. `res:P9.S4.R11.L6`: `GlobalTheory.GSep.exists_vPre_traitsOn_chart` (`dom=320`).
  3. `res:P9.S4.R11.L7`: `GlobalTheory.VData.exists_divFrom` (`dom=441`, via `GlobalTheory.LowDat.exists_lower` `dom=305` and `GlobalTheory.T.lowerDatumObject_comes_from_base_of_linearPoints` `dom=107`).
- **`rem:P9.S4.R09.ledger` (REMAINS — CONFIRMED HONEST AND EXACT):** `R09.L5` is genuinely completely closed (every non-classical leaf in `R09.L7`--`L9` and `R09.L5` has `dom <= 70`; `PolRootComplete.root_of_closedFibre`, `dom=174`, is dominated by classical Grothendieck existence `GlobalTheory.formalAlgebraisation`, `dom=161`, cited as `\cref{res:A.9.2}(c)`). Lists ONLY the 2 genuinely deep remaining open items in `res:P9.S4.R09.L4` with verified exact `dom` counts:
  1. `GlobalTheory.T.exists_fourierTermSystem_regular_traits_given_chart` (`dom=354`).
  2. `GlobalTheory.T.torsion_theta_values_abelianPart_defined_over` (`dom=172`).
- *(Note: `rem:P9.S4.R13.ledger` is titled "Classical inputs of \cref{res:P9.S4.R13}" since Pass 1 and contains 0 open items; active Ledger remarks after Pass 3 = **2**.)*

## CHANGED OR ADDED RESULTS

res:P9.S4.R11.L10
res:P9.S4.R11.L11
res:P9.S4.R11.L12
res:P9.S4.R11.L13
res:P9.S4.R11.L14
res:P9.S4.R11.L15
res:P9.S4.R11.L16
res:P9.S4.R11.L17
res:P9.S4.R11.L18
res:P9.S4.R12.L10
res:P9.S4.R12.L11
res:P9.S4.R12.L12
res:P9.S4.R12.L13
res:P9.S4.R12.L14
res:P9.S4.R12.L15
res:P9.S4.R12.L16
res:P9.S4.R12.L17
res:P9.S4.R09.L6
res:P9.S4.R09.L7
res:P9.S4.R09.L8
res:P9.S4.R09.L9

## CHANGED BY THE REFEREE

res:P9.S4.R11.L10
res:P9.S4.R11.L11
res:P9.S4.R11.L12
res:P9.S4.R11.L13
res:P9.S4.R11.L14
res:P9.S4.R11.L15
res:P9.S4.R11.L17
res:P9.S4.R12.L10
res:P9.S4.R12.L11
res:P9.S4.R12.L12
res:P9.S4.R09.L7
res:P9.S4.R09.L8
res:P9.S4.R09.L9

## REQUESTS TO OTHER FILES

None for non-generated section files (`P0`..`P15`, `P16_S13_a`, `P16_S13_b`, `P16_S14`). Note only that the generated Ledger index table `E:/Riemann Hypothesis/paper/tex/sections/P16_S15.tex` (line 104) still lists the deleted `rem:P9.S4.R12.ledger` and will drop it automatically when `P16_S15.tex` is regenerated.
