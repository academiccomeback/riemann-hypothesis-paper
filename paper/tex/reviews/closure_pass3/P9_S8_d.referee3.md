# Pass 3 Referee Report: `P9_S8_d` (`res:P9.S8.R06c`)

Independent blind-unfolding audit of Pass 3 closure edits to `E:/Riemann Hypothesis/paper/tex/sections/P9_S8_d.tex`.
Blind Lean notes were written strictly before reading `P9_S8_d.closure.md`, Pass 3 of `P9_S8_d.evidence.md`, or the printed theorem statements in `P9_S8_d.tex` (saved at `E:/Riemann Hypothesis/paper/tex/build/scratch_ref3_P9_S8_d/blind_lean_notes.md`).

All verdicts and defect counts below describe the **closer's text BEFORE referee repair**; every `DEVIATION`, `WRONG`, and `major` proof defect was repaired in place in `P9_S8_d.tex` and recompiled cleanly (`build_section.py --name P9_S8_d_g`: `pages=60`, `0 undefined control sequences`, `0 multiply defined labels`, `0 Missing character` lines, all `348` unique `\Lean`/`\LeanRef` names verified in `decls.sqlite`, `0` deleted non-Ledger labels, `0` lost `\Origin`/`\Lean` lines).

---

## STATEMENT AUDIT

Summary (12 numbered results with `\Lean` lines in the Pass 3 union; `res:P9.S8.R06c.R1` is a Ledger remark with no `\Lean` line and is audited under `## LEDGER REMARKS`):
- **EXACT (3):** `res:P9.S8.R06c.L11`, `res:P9.S8.R06c.L20`, `res:P9.S8.R06c.L23`
- **DEVIATION (2):** `res:P9.S8.R06c.L21`, `res:P9.S8.R06c.L13`
- **WRONG (7):** `res:P9.S8.R06c.L18`, `res:P9.S8.R06c.L19`, `res:P9.S8.R06c.L12`, `res:P9.S8.R06c.L22`, `res:P9.S8.R06c.L15`, `res:P9.S8.R06c.L16`, `res:P9.S8.R06c.L17`
- **NOT CHECKED (0)**

---

### 1. `res:P9.S8.R06c.L18` (added) — **WRONG** (repaired)
**Closer's text defects:**
1. In part `(ii)` (line 312), the printed statement wrote *"the pullback $\mathsf{z}_1 \circ [\alpha]_G$ is represented by $[\alpha]_B \circ_1 \mathbf{y}_1$"*, reversing morphism composition (ill-typed against the paper's own convention $\mathrm{aug}\circ\psi$ and $[\alpha]_G \circ \mathsf{x}_{\mathrm{jet},\mathsf{m}}$; Lean has `y m ≫ t.act.act a`, i.e., composition $[\alpha]_G \circ \mathsf{z}_1$).
2. Part `(ii)` omitted the symmetric rigidified cubical line bundle $L$ on $G$ (part of `SAB H (Sp V)`) and omitted that the tangent frame $(\mathrm{tg}_\gamma)$ matches the standard first-order coordinate vectors of $\mathsf{x}_{\mathrm{jet}}$ (part of `IsChartG`).

**Repair:** Corrected `(ii)` to include the symmetric rigidified cubical line bundle $L$, state that $(\mathrm{tg}_\gamma)$ agrees with the standard first-order coordinate vectors of $\mathsf{x}_{\mathrm{jet}}$, and write *"the composition $[\alpha]_G \circ \mathsf{z}_1$ is represented by $[\alpha]_B \circ_1 \mathbf{y}_1$"*.

**Verbatim Lean evidence:**
```lean
=== SRC: GlobalTheory.PowGerm.LinkLawSt (rc=0) ===
[def] GlobalTheory.PowGerm.LinkLawSt  (Development/AbelianVarietyTheory/Definitions/Jets/JetsOnCopiesCompatibleFrames.lean:195-202, dom=1)
   195| def LinkLawSt : Prop := ∀ (E : Type) [Field E] [NumberField E] [IsCMField E] (H : Host E) (V : Type) [CommRing V] (t : SAB H (Sp V)),
   196|   letI := H.starRing
   197|   ∀ (d : ℕ) (BT : FB V d (𝓞 E))
   198|     (tg : Fin d → (Sp (DualNumber V) ⟶ t.G.left)) (xT : ∀ m, jOG (𝟙 (Sp V)) d m 1 ⟶ t.G) (eT : ∀ m, FrTyG t (𝟙 (Sp V)) d xT m) (wPT : PrimTyG t),
   199|     IsChartG t (𝟙 (Sp V)) d BT.G.F BT.A.act tg (fun j : Fin d => Pi.single j (1 : V)) xT →
   200|     IsFrameG t (𝟙 (Sp V)) d xT BT.G.F BT.A.act BT.ph1 BT.ph2 BT.sy BT.ad eT → IsPrimG t wPT →
   201|   ∀ x : JetSer.Fam t.G (Fin d), Chart.IsUnivChart t.G d x → Match (oneCol d) xT x → JetSer.IsLawOf x BT.G.F ∧ ∀ a, JetSer.IsMapOf x x (t.act.act a) (BT.A.act a)

=== SRC: GlobalTheory.JetSer.IsMapOf (rc=0) ===
[def] GlobalTheory.JetSer.IsMapOf  (Development/AbelianVarietyTheory/Definitions/TwoChartAtlas/TwoChartSt.lean:34-37, dom=1)
    34| def IsMapOf {G G' : Over (Spec (CommRingCat.of R))} {d : ℕ} (x : Fam G (Fin d)) (x' : Fam G' (Fin d))
    35|     (f : G ⟶ G') (φ : Pt R 1 d) : Prop :=
    36|   (∀ i, constantCoeff (φ i) = 0) ∧ ∀ (n : ℕ) (a : Pt R n d) (y : Fam G (Fin n × Fin d)),
    37|     Rep x a y → Rep x' (comp1 φ a) (fun m => y m ≫ f)

=== SRC: Formalism.L2.Pj.IsChartG (rc=0) ===
[structure] Formalism.L2.Pj.IsChartG  (Formalism/LocalToGlobal/ProjectiveLattices/IsChartIff.lean:36-50, dom=1)
    36| structure IsChartG {κ : Type} [Fintype κ] (F : Fin d → MvPowerSeries (Fin 2 × Fin d) S)
    37|     (act : 𝓞 E → Fin d → MvPowerSeries (Fin 1 × Fin d) S) (tg : κ → (Sp (DualNumber S) ⟶ t.G.left)) (uvec : κ → Fin d → S)
    38|     (x : ∀ m, jOG x0 d m 1 ⟶ t.G) : Prop where
    39|   zero : ∀ m, homAt x0 (jetAug : Jet S (Fin 1 × Fin d) m →ₐ[S] S) ≫ x m = 1
    40|   trunc : ∀ m, homAt x0 (jetTrunc : Jet S (Fin 1 × Fin d) (m + 1) →ₐ[S] Jet S (Fin 1 × Fin d) m) ≫ x (m + 1) = x m
    41|   law : ∀ m, homAt x0 (jetSubstP m fun p : Fin 1 × Fin d => psTrunc m (F p.2)) ≫ x m =
    42|     jptG t x0 d x m (0 : Fin 2) * jptG t x0 d x m (1 : Fin 2)
    43|   act : ∀ m (a : 𝓞 E), x m ≫ t.act.act a =
    44|     homAt x0 (jetSubstP m fun p : Fin 1 × Fin d => psTrunc m (act a p.2)) ≫ x m
    45|   tan : ∀ ℓ : κ, IsCombAtG t x0
    46|     (fun j : Fin d => (homAt x0 (jetTan ((0 : Fin 1), j) : Jet S (Fin 1 × Fin d) (0 + 1) →ₐ[S] DualNumber S) ≫ x 1).left) (uvec ℓ)
    47|     (tg ℓ)
    48| 
    49|   basis : ∀ v : Fin d → S, ∃! a : κ → S, ∀ j, ∑ ℓ, a ℓ * uvec ℓ j = v j
```

---

### 2. `res:P9.S8.R06c.L11` (proof-changed / reported_only) — **EXACT**
All five parts match their five Lean roots (`formal_group_points_of_integral_chart_spec`, `integralChart_formalBiextension_gauge_bound`, `regular_section_integral_germ_unique_scale`, `finiteHeight_formalGroup_uniformisedModel`, `reachedSection_regular_on_integralModel`), including the total-division convention $y/0 := 0$ for $e=0$ in the conventions paragraph, `FrTrunc` in `(iii)`, and `Good3` in `(iv)`--`(v)`. No statement change.

---

### 3. `res:P9.S8.R06c.L19` (added) — **WRONG** (repaired)
**Closer's text defects:**
1. In part `(ii)` (line 368), wrote *"satisfies $\mathsf{w} \circ \mathsf{f}_{\mathrm{end}} = 1$"*, reversing morphism composition (Lean has `pt C (χ.comp σ) ≫ f = 1`, i.e., $\mathsf{f}_{\mathrm{end}} \circ \mathsf{w} = 1$, matching $\mathsf{w} = \mathsf{z} \circ \operatorname{Spec}(\psi)$ in `(iii)`). Also unnecessarily assumed $G$ commutative (`exists_completion` only needs `[GrpObj G]`).
2. In part `(iii)` (line 369), referenced the fixed $K_V$-point `$\mathsf{x}_y$` from `D1` over an arbitrary field $K$ over $V$ without introducing a $K$-point $\mathsf{x} \colon \operatorname{Spec} K \to X_o$.
3. Minor indexing inconsistency in `(i)` (line 367): mixed 0-based $X_{(0,\gamma)}$ with 1-based $X_{(\mathsf{b},\gamma)}$ ($1 \le \mathsf{b} \le \mathsf{n}$).

**Repair:** Changed `(i)` to single-block variables $X_{(1,\gamma)} \mapsto X_{(\mathsf{b},\gamma)}$ (synced in proof and `L12`(iii) proof), dropped unnecessary commutativity and corrected $\mathsf{w} \circ \mathsf{f}_{\mathrm{end}} = 1$ to $\mathsf{f}_{\mathrm{end}} \circ \mathsf{w} = 1$ in `(ii)`, and introduced a $K$-point $\mathsf{x} \colon \operatorname{Spec} K \to X_o$ replacing $\mathsf{x}_y$ in `(iii)`.

**Verbatim Lean evidence:**
```lean
=== SIG: GlobalTheory.SplitKernel.exists_completion (rc=0) ===
[theorem] GlobalTheory.SplitKernel.exists_completion  (Development/AbelianVarietyTheory/Proofs/RingsOfIntegers/SplitKernelFormalGroupOfRationalTorsion.lean:129-201, dom=9)
   129| theorem exists_completion [IsLocalRing V] {x : Fam G (Fin d)} (hu : IsUnivChart G d x) :
   130|     ∃ (C : Chart G) (σ : Γ(G.left, C.U) →ₐ[V] PS V 1 d),
   131|       (∀ (m : ℕ) (g : PS V 1 d), ∃ s, g - σ s ∈ Ideal.span (Set.range (X : Fin 1 × Fin d → PS V 1 d)) ^ (m + 1)) ∧
   132|       ∀ (f : G ⟶ G) (φ : Pt V 1 d), IsMapOf x x f φ → ∀ (Ω : Type) [CommRing Ω] [Algebra V Ω]
   133|         (χ : PS V 1 d →ₐ[V] Ω), (∀ j, χ (φ j) = 0) → pt C (χ.comp σ) ≫ f = 1
        (declaration spans 72 lines)

=== SIG: GlobalTheory.SplitKernel.descends_of_allRat (rc=0) ===
[theorem] GlobalTheory.SplitKernel.descends_of_allRat  (Development/AbelianVarietyTheory/Proofs/RingsOfIntegers/SplitKernelFormalGroupOfRationalTorsion.lean:393-415, dom=2)
   393| theorem descends_of_allRat {E : Type} [Field E] [NumberField E] [IsCMField E] {H : Host E} {Dw : Datum H}
   394|     {l : Level H} {Xo : Moduli Dw l} {V K : Type} [CommRing V] [Field K] [Algebra V K] {x : Sp K ⟶ Xo.X}
   395|     {G : SAB H (Sp V)} {t' : SAB H (Sp K)} (m1 : SABMap t' Xo.univ.t x) (m2 : SABMap t' G (spMap (algebraMap V K)))
   396|     {M : ℕ} (hM : AllRat Xo x M) {Ω : Type} [Field Ω] [Algebra V Ω] (ψ : K →+* Ω)
   397|     (hψ : ψ.comp (algebraMap V K) = algebraMap V Ω) (w : Over.mk (spMap (algebraMap V Ω)) ⟶ G.G) (hw : w ^ M = 1) :
   398|     ∃ a : Sp K ⟶ G.G.left, w.left = spMap ψ ≫ a
        (declaration spans 22 lines)
```

---

### 4. `res:P9.S8.R06c.L20` (added) — **EXACT**
Both parts faithfully match `exists_symmetric_lift_odd_order_localRing`, `SymLiftConst.exists_symLift_local`, `germ_symmetricTranslate_fibre_eq_model`, and `TransportGerm.germIs_translate`. Checked that `C.I.t'.G` ($G_{\mathrm{rat}}/K_V$) is indeed an abelian scheme over $K_V$ (`isAbelianScheme_of_pullback_univ`). No statement change.

---

### 5. `res:P9.S8.R06c.L12` (proof-changed / reported_only) — **WRONG** (repaired)
**Closer's text defect:**
In part `(ii)` (line 406), the printed statement falsely defined $\mathrm{Sm}_B(\mathsf{n}_0)$ as *"the commutative group of **zero-constant-term** $\mathsf{n}_0$-variable formal points under $F_B$"*. In Lean (`GlobalTheory.TransUnit.Sm`, `GlobalTheory.PlaceInt.FormalPts.SmallPt`), `SmallPt x` requires `∀ i, MvPowerSeries.constantCoeff (x i) ∈ maximalIdeal V` (**constant terms in $\mathfrak{m}_V$**, NOT $0$). This error directly contradicted `L12`'s own Pass 3 proof of `(iv)` (line 435), which evaluates `(ii)` at the non-zero constant point $\mathbf{a} := \alpha \in \mathfrak{m}_V^{\mathsf{d}}$.

**Repair:** Corrected `(ii)` to define $\mathrm{Sm}_B(\mathsf{n}_0)$ as the commutative group of $\mathsf{n}_0$-variable formal points whose constant terms lie in $\mathfrak{m}_V$, under continuous $\mathfrak{m}_V$-adic substitution into $F_B$.

**Verbatim Lean evidence:**
```lean
=== SRC: GlobalTheory.TransUnit.Sm (rc=0) ===
[def] GlobalTheory.TransUnit.Sm  (Development/AbelianVarietyTheory/Proofs/RingsOfIntegers/SmallPointsSubstitutionAlgHomSinglePoint.lean:112-113, dom=1)
   112| def Sm (_B : FB V d O) (n : ℕ) : Type := {x : Pt V n d // SmallPt x}

    11| namespace GlobalTheory.PlaceInt.FormalPts
    12| 
    13| variable {V : Type} [CommRing V] [IsDomain V] [IsDiscreteValuationRing V] {d : ℕ}
    14| 
    15| def SmallPt {n : ℕ} (x : Pt V n d) : Prop := ∀ i, MvPowerSeries.constantCoeff (x i) ∈ maximalIdeal V
    16| 
    17| def subPt {m n : ℕ} (a : Fin m → Pt V n d) (p : Pt V m d) : Pt V n d := fun i => evV a (p i)
    18| 
    19| theorem small_one {n : ℕ} {x : Pt V n d} (hx : SmallPt x) : ∀ j, SmallPt (![x] j) := by
```

---

### 6. `res:P9.S8.R06c.L21` (added) — **DEVIATION** (repaired)
**Closer's text defect:**
In part `(i)` (line 485), the parenthetical definition of *$I$-adic colimit* stated *"(meaning every morphism from $T$ into any scheme over $\operatorname{Spec} R$ is uniquely determined by a compatible system of morphisms from the thickenings $T \times_{\operatorname{Spec} R} \operatorname{Spec}(R/I^{e+1}))$)"*, which expresses only uniqueness (not existence of the extension) and restricts targets to schemes over $\operatorname{Spec} R$, whereas `IsAdicColimit` requires that for *every* scheme $X$, every compatible family of morphisms $T_e \to X$ extends *uniquely* (existence and uniqueness) to a morphism $T \to X$.

**Repair:** Rewrote the parenthetical definition of $I$-adic colimit in `(i)` to state existence and uniqueness of extension into every scheme $X$.

**Verbatim Lean evidence:**
```lean
=== SRC: GlobalTheory.AdicColimit.IsAdicColimit (rc=0) ===
[def] GlobalTheory.AdicColimit.IsAdicColimit  (Development/AbelianVarietyTheory/Proofs/JetHarmonics/IsAdicColimitOfFactor.lean:23-26, dom=1)
    23| def IsAdicColimit (T : Over (Spec (CommRingCat.of R))) : Prop :=
    24|   ∀ (X : Scheme.{0}) (f : ∀ e : ℕ, (thickObj R I e T).left ⟶ X), (∀ e, thickMap R I e T ≫ f (e + 1) = f e) →
    25|     ∃! g : T.left ⟶ X, ∀ e, thickι I e T ≫ g = f e
```

---

### 7. `res:P9.S8.R06c.L13` (proof-changed / reported_only) — **DEVIATION** (repaired)
**Closer's text defect:**
In part `(ii)` (line 504), referring to *"$(F,v,\mathcal{O}_v)$ a characteristic-zero valued field over $(K_V,\varpi)$ as in \cref{res:P9.S8.R06c.D2}~(ii)"* imported `D2`(ii)'s hypothesis that $F$ is algebraically closed, whereas `exists_integral_types_and_directions'` does not require `IsAlgClosed F`. Also stated the dichotomy only via the `v > 0 <-> mem span {g}` half without making the unit branch explicit.

**Repair:** Stated $(F,v,\mathcal{O}_v)$ explicitly in `(ii)` without requiring algebraic closure, and explicitly recorded both branches of the dichotomy ($v > 0 \implies \in g\mathcal{O}_v$ vs unit in $\mathcal{O}_v^\times$).

**Verbatim Lean evidence:**
```lean
=== SRC: GlobalTheory.T.exists_integral_types_and_directions' (rc=0) ===
[theorem] GlobalTheory.T.exists_integral_types_and_directions'  (Development/AbelianVarietyTheory/Proofs/JetHarmonics/ExistsIntegralTypesAndDirectionsStatement.lean:14-16, dom=11)
    14| theorem _root_.GlobalTheory.T.exists_integral_types_and_directions' : ∀ (E : Type) [Field E] [NumberField E] [IsCMField E] (H : Host E) (Dw : Datum H) (l : Level H) (Xo : Moduli Dw l) (c : Coeff l), letI := H.starRing; ∀ (T : CDVR) (io : c.F →+* T.Fr) (y : IntFr Xo c T io) (C : IntegralChartA3 Xo c T io y) (ϖ : T.V), Irreducible ϖ → ∀ (g : ℕ), g.Prime → ¬ IsUnit ((g : ℕ) : T.V) → (UniqueFactorizationMonoid.normalizedFactors (Ideal.span {(g : 𝓞 E)})).card = Module.finrank ℚ E → (UniqueFactorizationMonoid.normalizedFactors (Ideal.span {(g : 𝓞 E)})).Nodup → ∀ (F : Type) [Field F] [CharZero F] [Algebra T.Fr F] [Algebra T.V F] [IsScalarTower T.V T.Fr F] (v : AddValuation F (WithTop ℚ)), ValOver ϖ F v → letI := io.toAlgebra; ∃ (σ : (E →+* ℂ) → 𝓞 E →+* TWO.Ov v) (e : Lt1 Dw → Fin (chD C.ch) → TWO.Ov v), (∀ τ a, (σ τ a : F) = algebraMap T.Fr F (io (embK c τ a))) ∧ (∀ ℓ i, (e ℓ i : F) = algebraMap T.V F (C.uvecT ℓ i)) ∧ (∀ ℓ i, (e ℓ i : F) = algebraMap T.Fr F (C.ch.uvec ℓ i)) ∧ (∀ (a : 𝓞 E) ℓ, (dAct F C.ch.B a).mulVec (fun i => (e ℓ i : F)) = (σ ℓ.1 a : F) • fun i => (e ℓ i : F)) ∧ (∀ τ a, (0 < v (σ τ a : F) → σ τ a ∈ Ideal.span {((g : ℕ) : TWO.Ov v)}) ∧ (¬ 0 < v (σ τ a : F) → IsUnit (σ τ a))) ∧ (∀ τ a, σ (ComplexEmbedding.conjugate τ) a = σ τ (star a)) ∧ (open Classical in ∃ lam : Lt1 Dw → Fin (chD C.ch) → TWO.Ov v, ∀ l l', ∑ s, lam l s * e l' s = if l = l' then 1 else 0) ∧ (open Classical in ∃ ε : (E →+* ℂ) → 𝓞 E, ∀ τ τ', σ τ' (ε τ) - (if τ = τ' then 1 else 0) ∈ Ideal.span {((g : ℕ) : TWO.Ov v)}) ∧ ¬ IsUnit ((g : ℕ) : TWO.Ov v) := by
    15|   first | exact @GlobalTheory.PowGerm.exists_integral_types_and_directions | exact GlobalTheory.PowGerm.exists_integral_types_and_directions | (intros; apply GlobalTheory.PowGerm.exists_integral_types_and_directions <;> assumption)
```

---

### 8. `res:P9.S8.R06c.L22` (added) — **WRONG** (repaired)
**Closer's text defect:**
Printed raw, undefined Lean field-projection identifiers `$D.\mathrm{SecB}(\mathsf{k},\alpha)$` (line 569), `$p.s(\alpha)$` (line 571), and `$D_P.\mathrm{SecB}(\mathsf{q}',\chi)$` (line 576) directly in the mathematical statement (and repeated them in the proof). Mathematically all six parts match their Lean roots (`twistBCSpan_of`, `RatioVal.main`, `UnitBallFree.main`, `germ_exists_unique_linear`, `GermValuation.main`, `GermJets.jets`).

**Repair:** Replaced the raw Lean identifiers throughout `L22` (statement and proof) with explicit mathematical notation $\Gamma_D(\mathsf{k},\alpha) := H^0(B_{\mathrm{av}}, \mathcal{L}_{\mathsf{k},\alpha})$, $\Gamma_{D_P}(\mathsf{q}',\chi)$, and $s_p(\alpha)$.

**Verbatim Lean evidence:**
```lean
=== SRC: ReciprocityTheory.ChartRestriction.G.DVR.TwistBCSpanStatement (rc=0) ===
[def] ReciprocityTheory.ChartRestriction.G.DVR.TwistBCSpanStatement  (ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/DiscreteValuationRings/TwistBC.lean:16-30, dom=1)
    16| def TwistBCSpanStatement : Prop :=
    17|   ∀ (R : Type) [CommRing R] [IsDomain R] [IsLocalRing R] [IsNoetherianRing R] (D : DegPre R) (k : ℕ), 1 ≤ k → ∀ (α : D.X)
    18|     (R' : Type) [CommRing R'] [IsLocalRing R'] (f : R →+* R'), IsLocalHom f →
    19|     ∀ s' : LB.Sec (LB.LinComb D.P.L
    20|         (fun i => (snd (Over.mk (Spec.map (CommRingCat.ofHom f))) D.P.A).left ≫ DegPre.famφB D α i)
    21|         (DegPre.famε k)),
    22|       ∃ (n : ℕ) (r : Fin n → Γ(Spec (CommRingCat.of R'), ⊤)) (s : Fin n → D.SecB k α),
    23|         ∀ j, s'.f j = ∑ i,
    24|           ((Over.mk (Spec.map (CommRingCat.ofHom f)) ⊗ D.P.A).left.presheaf.map (homOfLE le_top).op).hom
    25|             ((fst (Over.mk (Spec.map (CommRingCat.ofHom f))) D.P.A).left.appTop.hom (r i)) *
    26|           ((Over.mk (Spec.map (CommRingCat.ofHom f)) ⊗ D.P.A).left.presheaf.map
    27|             (homOfLE (wchart_comp_le D.P.L (DegPre.famφB D α)
    28|               (snd (Over.mk (Spec.map (CommRingCat.ofHom f))) D.P.A).left j)).op).hom

=== SRC: ReciprocityTheory.ChartRestriction.G.DVR.TWM.VRatioGtStatement (rc=0) ===
[def] ReciprocityTheory.ChartRestriction.G.DVR.TWM.VRatioGtStatement  (ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/DiscreteValuationRings/VRatioGtStatement.lean:20-30, dom=1)
    20| def VRatioGtStatement : Prop :=
    21|   ∀ (V : Type) [CommRing V] [IsDomain V] [IsDiscreteValuationRing V] (ϖ : V) (hϖ : Irreducible ϖ)
    22|     (D : DegData V (maximalIdeal V)) (Q : D.toPre.X → ℤ), IsQ D.toPre ϖ Q →
    23|     ∀ (F : Type) [Field F] [Algebra (FractionRing V) F] (v : AddValuation F (WithTop ℚ)) (hv : ValOver ϖ F v)
    24|       (k : ℕ), 1 ≤ k → ∀ (p : QkPt D.toPre F k) (m : TO hϖ hv ⟶ D.toPre.P.A), ιS hϖ hv ≫ m = p.g.b →
    25|       ∀ (α : D.toPre.X) (G₀ : LB.Gen (LB.LinComb D.toPre.P.L (gtφO hϖ hv m α) DegPre.gtε)), G₀.IsGen → ∀ t : F,
    26|       (∀ (Z : Scheme.{0}) (r : Z ⟶ (TF (R := V) F).left) (z : Z) (J), Good D.toPre.P.L z J →
    27|         (val (p.g.s α) r z J).val = gs r z ⊤ ((Scheme.ΓSpecIso (CommRingCat.of F)).inv.hom t) *
    28|           (val G₀ (r ≫ (ιS hϖ hv).left) z J).val) →
    29|       ∃ q : ℚ, v t = (q : WithTop ℚ) ∧ (k : ℚ) * q = bOf D.toPre Q p.y α

=== SRC: ReciprocityTheory.ChartRestriction.G.DVR.VGe (rc=0) ===
[def] ReciprocityTheory.ChartRestriction.G.DVR.VGe  (ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/DiscreteValuationRings/ValuationMultiplicationInvariance.lean:28-36, dom=1)
    28| def VGe (k : ℕ) (α : D.toPre.X)
    29|     (s : LB.Sec (LB.LinComb D.toPre.P.L (DegPre.famφ D.toPre F α) (DegPre.famε k))) (r : ℚ) : Prop :=
    30|   ∃ (n : ℕ) (a : Fin n → F) (σ : Fin n → D.toPre.SecB k α)
    31|     (σF : Fin n → LB.Sec (LB.LinComb D.toPre.P.L (DegPre.famφ D.toPre F α) (DegPre.famε k))),
    32|     (∀ i, GeneratorPullback.SecScal D.toPre.P.L (DegPre.famφ D.toPre F α) (DegPre.famε k) (σF i)
    33|         (D.toPre.famφB α) (DegPre.famε k) (σ i) (DegPre.prB D.toPre F).left 1) ∧
    34|     (∀ i, ((r : ℚ) : WithTop ℚ) ≤ v (a i)) ∧
    35|     ∀ j, s.f j = ∑ i, DegPre.constBF D.toPre F (a i) _ * (σF i).f j
```

---

### 9. `res:P9.S8.R06c.L15` (changed) — **WRONG** (repaired)
**Closer's text defects:**
1. The preamble (line 616) required *"$B$ be a formal biextension over $V$ **matching $C$**"*, which is strictly stronger than Lean (`y : Pt1 E H V F`, with no integral chart $C$ at all) AND actually invalidated `L7`'s downstream invocation of `L15`, because in `L6`/`L7`/`L8` the formal biextension $B$ from `L16`(v) only satisfies $F_B = F_C$ and $[\cdot]_B = \mathrm{act}_C$ (its cocycles differ from $C$'s by $\varepsilon$, so $B$ does NOT match $C$!).
2. Parts `(ii)` and `(iii)` (lines 619--620) wrote *"$\omega \in \mathrm{PS}_V(1,\mathsf{d})$ as in~(i)"*, leaving the canonical gauge $h_0$ out of scope (it was quantified only inside part `(i)`), and `(iii)` omitted the hypothesis $\operatorname{const}(\omega) = 1$ (`hω1`). Also `(i)` holds over any commutative ring $\mathcal{R}$ and $\Q$-algebra $\mathcal{K}$ without the laws or point datum.

**Repair:** Rewrote `L15`'s preamble to quantify a valued point datum $y_{\mathrm{pt}}$ over $(E,H,V,F)$ as in `L22` (removing the spurious *"matching $C$"* so `L7`'s invocation is valid), noted `(i)`'s full generality without laws, and explicitly quantified $h_0$ in `(ii)` and `(iii)` (plus $\operatorname{const}(\omega)=1$ in `(iii)`).

**Verbatim Lean evidence:**
```lean
=== SRC: GlobalTheory.FamGerm.Pt1 (rc=0) ===
[structure] GlobalTheory.FamGerm.Pt1  (Development/AbelianVarietyTheory/Definitions/Jets/ColValMonomial.lean:17-39, dom=1)
    17| structure Pt1 (E : Type) [Field E] [NumberField E] [IsCMField E] (H : Host E) (V : Type) [CommRing V] [IsDomain V] [IsDiscreteValuationRing V]
    18|     (F : Type) [Field F] [Algebra (FractionRing V) F] where
    19|   ϖ : V
    20|   hϖ : Irreducible ϖ
    21|   complete : IsAdicComplete (maximalIdeal V) V
    22|   t : SAB H (Sp V)
    23|   P : PELUnif (maximalIdeal V) t
    24|   tors : P.TorsionIso
    25|   Q : P.D.toPre.X → ℤ
    26|   hQ : QForm.IsQ P.D.toPre ϖ Q
    27|   v : AddValuation F (WithTop ℚ)
    28|   hv : ValOver ϖ F v
    29|   d : ℕ
    30|   x : JetSer.Fam t.G (Fin d)
    31|   hx : Chart.IsUnivChart t.G d x
    32|   j : P.U.LG.L.ι
    33|   hj : ⊤ ≤ η[t.G].left ⁻¹ᵁ P.U.LG.L.U j
    34|   u : letI := H.starRing; ∀ a : 𝓞 E, LB.Gen (LB.LinComb P.U.LG.L (rosatiφ t.G (t.act.act a) (t.act.act (star a))) rosatiε)
    35|   hu : letI := H.starRing; ∀ a, JetSer.IsNormRos P.U.LG.L _ _ (u a)
    36|   B : letI := H.starRing; FB V d (𝓞 E)
    37|   hB : letI := H.starRing; JetSer.IsFBOf P.U.LG P.U.cubG t.act u x j B
    38|   ρ : LB.Gen (LB.LinComb P.U.LG.L (JetSer.primφ (t.act.act H.w0)) JetSer.primε)
    39|   hρ : ρ.IsGen

===== GlobalTheory.DepthBound.exists_jet_column (rc=0) =====
[theorem] GlobalTheory.DepthBound.exists_jet_column  (Development/AbelianVarietyTheory/Proofs/JetHarmonics/ExistsEigenColumn.lean:88-122, dom=2)
    88| theorem exists_jet_column (hL : Laws) (hG : FamGerm.GermExSt) (hJ : JetsSt) (hP : PullGermSt) (r : ℕ)
    89|     (bs : Module.Basis (Fin r) ℤ y.P.D.toPre.X) (Cc M₀ : ℝ) (hred : y.Red r bs Cc M₀) (a : 𝓞 E) (N k n : ℕ)
    90|     (hN : 1 ≤ N) (haa : letI := H.starRing; a * star a = (N : 𝓞 E)) (hn : 4 * n + 4 ≤ k) (hM : (n : ℝ) * M₀ < k)
    91|     (h : PS F 2 y.d) (hh : letI := H.starRing; y.B.IsCanonGauge F h) (ω : PS V 1 y.d)
    92|     (hω : letI := H.starRing; FB.toK F ω =
    93|       FB.expS F (ev (n := 1) ![y.B.actK F a] (y.B.hL F h H.w0) - (N : F) • y.B.hL F h H.w0))
    94|     (g : PS F 1 y.d) (hg : ∀ mo, 0 ≤ y.v (MvPowerSeries.coeff mo g)) :
    95|     letI := H.starRing
    96|     ∃ (s : Fam y.P.D.toPre F k) (s' t : Fam y.P.D.toPre F (k * N)) (c : F) (f : PS F 1 y.d) (r₀ : ℚ),
    97|       (NuGe y.P.D y.Q F y.v k s 0 ∧ PullAl y.P.D F y.P.oD a k N s s' ∧ y.Transl (k * N) (star a) s' t ∧
    98|         y.Germ (k * N) t (MvPowerSeries.C c * (ev (n := 1) ![y.B.actK F a] f * FB.toK F ω ^ k))) ∧
    99|       y.v c = (r₀ : ℚ) ∧ (r₀ : ℝ) ≤ (n : ℝ) ^ 2 * Cc / k ∧
   100|       ∀ mo : Fin 1 × Fin y.d →₀ ℕ, mo.degree ≤ n → MvPowerSeries.coeff mo f = MvPowerSeries.coeff mo g := by
   101|   let _ := H.starRing
   102|   have hk1 : 1 ≤ k := by omega
   103|   have hkN : 1 ≤ k * N := Nat.mul_pos hk1 hN
   104|   obtain ⟨G, hGm⟩ := hG E H V F y (k * N) hkN
   105|   obtain ⟨π, -, hπ⟩ := PullLin.exists_pull_linearMap hL V y.P.D F (𝓞 E) y.P.oD H.w0 y.P.w0 a N k hN hk1 haa
   106|   obtain ⟨gm, h0, h1, h2⟩ := hJ E H V F y r bs Cc M₀ hred k n hn hM
   107|   obtain ⟨s, f, h3, h4, -, h6⟩ := h2 g hg
   108|   obtain ⟨w, κ, hw, hpull⟩ := hP E H V F y a N k hN (by omega) haa h hh
   109|   obtain ⟨τ, hτ⟩ := ExactTerm.exists_val_eq_of_nonneg y.hv h0
   110|   obtain ⟨u, hu, hT⟩ := exists_transl_smul y hL (k * N) hkN (star a) (π (τ • s))
   111|   have hnu : NuGe y.P.D y.Q F y.v k (τ • s) 0 := by
   112|     have := NuGe.smul y.Q (s' := τ • s) hτ.ge (fun _ _ => rfl) h3
   113|     rwa [neg_add_cancel] at this
   114|   have hκ : y.v (algebraMap V F κ) = 0 := by
   115|     rw [← fO_comp_eq y]
   116|     exact TWO.v_unit y.v (Units.map (TWO.fO y.v y.hϖ y.hv : V →* TWO.Ov y.v) κ)
   117|   refine ⟨τ • s, π (τ • s), _, u * τ * algebraMap V F κ, f, gm, ⟨hnu, (hπ _ _).2 rfl, hT, (hGm _ _).2 ?_⟩, ?_, h1, h6⟩
   118|   · rw [map_smul, map_smul, map_smul, ← (hGm _ _).1 (hpull s _ f ((hπ _ _).2 rfl) h4), hw.trans hω.symm,
   119|       MvPowerSeries.smul_eq_C_mul, MvPowerSeries.smul_eq_C_mul]
   120|     simp only [map_mul, _root_.mul_assoc]
   121|   · rw [y.v.map_mul, y.v.map_mul, hu, hτ, hκ, zero_add, add_zero]

===== GlobalTheory.DepthBound.exists_eigen_column (rc=0) =====
[theorem] GlobalTheory.DepthBound.exists_eigen_column  (Development/AbelianVarietyTheory/Proofs/JetHarmonics/ExistsEigenColumn.lean:123-247, dom=18)
   123| theorem exists_eigen_column (hL : Laws) (hTW : TwistBCSpanStatement) (hVR : TWM.VRatioGtStatement) (hUU : UUStatement)
   124|     (hG : FamGerm.GermExSt) (hV : GermValSt) (hE : EigGermSt) (Dw : Datum H)
   125|     (I : letI := H.starRing; TateIso Dw F (TFK (R := V) F ⟶ y.P.A.A) (fun a g => g ≫ y.P.oA.act a)
   126|       (fun n g g' c => WeilIs y.P.A.A y.P.A.L n g g' (unitOn c))) (r : ℕ)
   127|     (bs : Module.Basis (Fin r) ℤ y.P.D.toPre.X) (Cc M₀ : ℝ) (hred : y.Red r bs Cc M₀) (a : 𝓞 E) (p k : ℕ)
   128|     (hp : p.Prime) (hk : 4 ≤ k) (haa : letI := H.starRing; a * star a = (p : 𝓞 E))
   129|     (hcop : letI := H.starRing; ∃ u u' : 𝓞 E, u * a + u' * star a = 1) (hpk : Nat.Coprime p k)
   130|     (Λ : Type) (e : Λ → Fin y.d → TWO.Ov y.v) (yy α : Λ → TWO.Ov y.v)
   131|     (hα : ∀ l, α l ∈ Ideal.span {(p : TWO.Ov y.v)})
   132|     (he : letI := H.starRing; ∀ l, (dAct F y.B a).mulVec (fun i => (e l i : F)) = (α l : F) • fun i => (e l i : F))
   133|     (hc : y.CharAt a p e yy)
   134|     (h : PS F 2 y.d) (hh : letI := H.starRing; y.B.IsCanonGauge F h) (ω : PS V 1 y.d)
   135|     (hω1 : MvPowerSeries.constantCoeff ω = 1)
   136|     (hω : letI := H.starRing; FB.toK F ω =
   137|       FB.expS F (ev (n := 1) ![y.B.actK F a] (y.B.hL F h H.w0) - (p : F) • y.B.hL F h H.w0)) :
   138|     letI := H.starRing
   139|     ∃ (s : Fam y.P.D.toPre F k) (s' t : Fam y.P.D.toPre F (k * p)) (c : F) (f : PS (TWO.Ov y.v) 1 y.d) (r₀ : ℚ),
   140|       (NuGe y.P.D y.Q F y.v k s 0 ∧ PullAl y.P.D F y.P.oD a k p s s' ∧ y.Transl (k * p) (star a) s' t ∧
   141|         y.Germ (k * p) t (MvPowerSeries.C c * (FB.toK F f * FB.toK F ω ^ k))) ∧
   142|       y.v c = (r₀ : ℚ) ∧ (r₀ : ℝ) ≤ r * Cc / (4 * k) ∧ y.v (MvPowerSeries.constantCoeff (FB.toK F f)) = 0 ∧
   143|       ∀ l mo, y.v (p : F) ≤ y.v (MvPowerSeries.coeff mo (Dof (y.B.FK F) (fun i => (e l i : F)) (FB.toK F f) -
   144|         MvPowerSeries.C (yy l : F) * FB.toK F f)) := by
   145|   let _ := H.starRing
   146|   have hk1 : 1 ≤ k := by omega
   147|   have hN : 1 ≤ p := hp.pos
   148|   have hkN : 1 ≤ k * p := Nat.mul_pos hk1 hN
   149|   have haa' : star a * a = (p : 𝓞 E) := by rw [mul_comm, haa]
   150|   have hQa := QuadraticAlgebraValuation.qAl_of hL V y.ϖ y.hϖ y.P.D y.Q y.hQ (𝓞 E) y.P.oD a p haa haa'
   151|   obtain ⟨G, hGm⟩ := hG E H V F y (k * p) hkN
   152|   obtain ⟨π, -, hπ⟩ := PullLin.exists_pull_linearMap hL V y.P.D F (𝓞 E) y.P.oD H.w0 y.P.w0 a p k hN hk1 haa
   153|   obtain ⟨pt, x, hpt, hx, hE'⟩ := hE E H V F y a p k hp hk haa Λ e yy α hα he hc Dw I hpk hcop
   154|   obtain ⟨w, hw⟩ : ∃ w : LB.Gen (LB.LinComb y.P.D.toPre.P.L (DegPre.lineφ y.P.D.toPre F pt.g.b)
   155|       (DegPre.lineε (k * p))), w.IsGen := ClosedPointWeilPower.gen_local_linComb y.P.D.toPre.P.L y.P.D.toPre.P.isLB _ _
   156|   obtain ⟨ζ, hζ, hfin⟩ := finOrdExists_of_laws hL V y.P.D F _ hkN pt w hw
   157|   obtain ⟨Φ, hΦ⟩ := phiFun_of_globalFns hL.globalFns V _ y.P.D F _ hkN pt w hw
   158|   obtain ⟨χ₀, hχ1, hχ2⟩ := exists_coset_minimiser y.P.D.toPre.X (QForm.bHom y.hϖ y.P.D y.hQ) y.Q
   159|     (fun _ _ => QForm.bOf_comm y.P.D _ _) (QForm.two_Q_eq y.hϖ y.P.D y.hQ)
   160|     (fun _ hx => QForm.Q_pos y.hϖ y.P.D y.hQ hx) r bs Cc hred.2.2.1 (DistribSMul.toAddMonoidHom _ (star a)) p hN
   161|     (fun x x' => by
   162|       simp only [QForm.bHom_apply, QForm.bOf, DistribSMul.toAddMonoidHom_apply, ← smul_add, hQa]
   163|       ring) pt.y
   164|   simp only [DistribSMul.toAddMonoidHom_apply] at hχ1 hχ2
   165|   obtain ⟨s, hs, hex⟩ := ExactTerm.main hL hTW hVR hUU V y.ϖ y.hϖ y.P.D y.Q y.hQ F y.v y.hv (𝓞 E) y.P.oD H.w0 y.P.w0
   166|     a p k hN hk haa pt w hw ζ hζ hfin χ₀
   167|   have hsm : Fam.IsSmul y.P.D.toPre F ζ (Φ (π s)) (ζ • Φ (π s)) := (DVR.isSmul_iff _ _ _).2 rfl
   168|   obtain ⟨hnu, hsupp, c, hc0, hcv⟩ := hex (π s) (Φ (π s)) _ ((hπ _ _).2 rfl) ((hΦ _ _).2 rfl) hsm
```

---

### 10. `res:P9.S8.R06c.L23` (added) — **EXACT**
All four parts faithfully match `PowGerm.frame1St_holds`, `GermBasic.main`, `FramedBaseChange.exists_frMap`, and `harmonic_value_of_tied_sections`. Confirmed from the Lean proof of `GlobalTheory.framedPoint_generator_baseChange` that `(iii)` indeed uses only `hL.secBaseChange` (`res:A.9.26`(c)(iii)) from `Laws`. No statement change.

---

### 11. `res:P9.S8.R06c.L16` (proof-changed / reported_only) — **WRONG** (repaired)
**Closer's text defects:**
1. In part `(iv)` (line 727, `boxTupSt_of_laws_of_twistBaseChange`), the printed statement falsely inserted an existential integral unit series $\mathsf{u}_{\mathrm{un}}$ into the output germ $h = \prod_{\mathsf{b}=1}^{\mathsf{n}} (\mathsf{f}_{\mathsf{b}} \cdot \mathsf{u}_{\mathrm{un}}^F)(\mathbf{p}_{\mathsf{b}})$. In Lean, `BoxTupSt` takes single-column sections $\sigma_{\mathsf{b}}$ expanding $\mathsf{t}_{\mathsf{b}}$ with algebraic germs $\mathsf{f}'_{\mathsf{b}}$ in the generating frame $\tau$, and outputs $h = \mathrm{boxSer}(\mathsf{f}') = \prod_{\mathsf{b}=1}^{\mathsf{n}} \mathsf{f}'_{\mathsf{b}}(\mathbf{p}_{\mathsf{b}})$ directly with **no** extra unit factor; the Pass 3 proof of part `(v)` (line 752) applies `(iv)` to $\mathsf{f}_{\mathsf{b}}\mathsf{u}_{\mathrm{un}}^F$ expecting no extra unknown unit!
2. Part `(iv)` left $Q$, $\tau$, $\mathsf{n}$, and $(D',A',G',U')$ unintroduced, omitted the projection equality $\mathsf{x}'_{\mathsf{b}} = \mathsf{x}_{\mathsf{b}}$ (`∀ i, x' ≫ pA.pr i = x i`), and in the second sentence (`Transfer.value_eq`) miscalled the biextension-relation cocycle $\eta_0$ a *"formal translation cocycle"*.

**Repair:** Restated `(iv)` faithfully to `BoxTupSt` and `Transfer.value_eq`, introducing $Q, \tau, \mathsf{n}, (D',A',G',U')$ and the single-column sections/germs $(\sigma_{\mathsf{b}}, \mathsf{f}'_{\mathsf{b}})$, outputting $h = \prod_{\mathsf{b}=1}^{\mathsf{n}} \mathsf{f}'_{\mathsf{b}}(\mathbf{p}_{\mathsf{b}})$ and $\mathsf{x}'_{\mathsf{b}} = \mathsf{x}_{\mathsf{b}}$ directly with no spurious unit factor, and calling $\eta_0$ a normalised biextension-relation cocycle.

**Verbatim Lean evidence:**
```lean
   281| 
   282| def BoxTupSt : Prop := ∀ (E : Type) [Field E] [NumberField E] [IsCMField E] (H : Host E) (Dw : Datum H) (l : Level H) (Xo : Moduli Dw l) (c : Coeff l),
   283|   letI := H.starRing
   284|   ∀ (T : CDVR) (io : c.F →+* T.Fr) (y : IntFr Xo c T io) (C : IntegralChartA3 Xo c T io y)
   285|     (P : PELUnif (maximalIdeal T.V) C.I.G) (ϖ : T.V), Irreducible ϖ → ∀ (Q : P.D.toPre.X → ℤ), IsQ P.D.toPre ϖ Q →
   286|   ∀ (F : Type) [Field F] [Algebra T.Fr F] [Algebra T.V F] [IsScalarTower T.V T.Fr F] (v : AddValuation F (WithTop ℚ))
   287|     (g g' : ℕ) (π : 𝓞 E), 1 ≤ g → 1 ≤ g' → π * star π = (g : 𝓞 E) →
   288|   ∀ τ : Frames P.U.LG.L (κ := Fin 1 × Fin (chD C.ch)) C.xT, τ.Gen → IsEL P C.xT C.actT C.eT C.wPT τ →
   289|   ∀ (n : ℕ) (D' : DegData T.V (maximalIdeal T.V)) (A' : PolAV (Spec (CommRingCat.of T.Fr))) (G' : Over (Sp T.V)) [GrpObj G'] [IsCommMonObj G']
   290|     (pD : IsPowDeg D'.toPre P.D.toPre n) (pA : IsPowPolAV A' P.A n) (pG : IsPowGrp G' C.I.G.G n)
   291|     (U' : Unif (maximalIdeal T.V) D' A' G') (PU : UnifPowOf3 pD pA pG U' P.U)
   292|     [Module (𝓞 E) D'.toPre.X] (oD' : D'.toPre.OAct (𝓞 E)),
   293|     (∀ (a : 𝓞 E) (x : D'.toPre.X) (i : Fin n), pD.xe (a • x) i = a • pD.xe x i) →
   294|     (∀ (a : 𝓞 E) (i : Fin n), oD'.onB.act a ≫ pD.pw.pr i = pD.pw.pr i ≫ P.oD.onB.act a) →
   295|   ∀ (s : Fin n → Fam P.D.toPre F g') (s₂ t₀ t : Fin n → Fam P.D.toPre F (g' * g)) (p : Fin n → QkPt P.D.toPre F (g' * g))
   296|     (w : ∀ i, LB.Gen (LB.LinComb P.D.toPre.P.L (DegPre.lineφ P.D.toPre F (p i).g.b) (DegPre.lineε (g' * g)))) (ζ : Fin n → F)
   297|     (x : Fin n → (TFK (R := T.V) F ⟶ P.A.A)) (σ : Fin n → P.U.toUnifPre.SecGF F (g' * g)) (f : Fin n → PS F 1 (chD C.ch)),
   298|     (∀ i, NuGe P.D Q F v g' (s i) 0 ∧ PullAl P.D F P.oD (star π) g' g (s i) (s₂ i) ∧
   299|       (w i).IsGen ∧ ζ i ≠ 0 ∧ FinOrd P.D F (g' * g) (p i) (w i) (ζ i) ∧ P.ToA F (g' * g) (p i) (x i) ∧ x i ≫ P.oA.act π = 1 ∧
   300|       PhiRel P.D.toPre F (g' * g) (p i) (w i) (s₂ i) (t₀ i) ∧ Fam.IsSmul P.D.toPre F (ζ i) (t₀ i) (t i) ∧
   301|       P.U.toUnifPre.ExpandsG F (g' * g) (σ i) (t i) ∧
   302|       GermA P.U.toUnifPre (κ := Fin 1 × Fin (chD C.ch)) C.xT τ F (g' * g) (σ i) (f i)) →
   303|   ∃ (S : Fam D'.toPre F g') (S₂ : Fam D'.toPre F (g' * g)) (p' : QkPt D'.toPre F (g' * g))
   304|     (w' : LB.Gen (LB.LinComb D'.toPre.P.L (DegPre.lineφ D'.toPre F p'.g.b) (DegPre.lineε (g' * g)))) (ζ' : F) (x' : TFK (R := T.V) F ⟶ A'.A)
   305|     (T₀ T₁ : Fam D'.toPre F (g' * g)) (σ' : U'.toUnifPre.SecGF F (g' * g)),
   306|     BoxTup C P Q F v g g' π pG PU oD' S S₂ p' w' ζ' x' T₀ T₁ σ' (boxSer f) ∧ ∀ i, x' ≫ pA.pr i = x i
   307| 
   308| def RPointT : Prop := ∀ (E : Type) [Field E] [NumberField E] [IsCMField E] (H : Host E) (Dw : Datum H) (l : Level H) (Xo : Moduli Dw l) (c : Coeff l),

=== SRC: GlobalTheory.Transfer.value_eq (rc=0) ===
[theorem] GlobalTheory.Transfer.value_eq  (Development/AbelianVarietyTheory/Proofs/JetHarmonics/IntegralChartColumnsToTupleHarmonicValues.lean:88-113, dom=4)
    88| theorem value_eq [Module.Free ℤ O] [Module.Finite ℤ O] [IsReduced O] {B B' : FB R d O} {ε : PS R 2 d}
    89|     (hr : Related B B' (pt R (n := 1) d 0) (pt R (n := 1) d 0) ε)
    90|     {k : Type} [CommRing k] [Algebra ℚ k] [Algebra R k] {R' : Type} [CommRing R'] [Algebra R' k] (B₂ : FB R' d O)
    91|     (hF : B'.FK k = B₂.FK k) (hA : ∀ a, B'.actK k a = B₂.actK k a)
    92|     (hG : ∀ h, B'.IsCanonGauge k h ↔ B₂.IsCanonGauge k h) (h₀ h : PS k 2 d) (hh₀ : B.IsCanonGauge k h₀)
    93|     (hh : B₂.IsCanonGauge k h) {T : Type} [Fintype T] (r : T → ℕ) (cc : T → T) (σ : T → O →+* k)
    94|     (hcc : ∀ τ, cc (cc τ) = τ) (hσ : ∀ τ a, σ (cc τ) a = σ τ (star a))
    95|     (hsep : ∀ τ τ', τ ≠ τ' → ∃ a, IsUnit (σ τ a - σ τ' a)) (u : (Σ τ : T, Fin (r τ)) → Fin d → k)
    96|     (hu : ∀ l a, (dAct k B₂ a).mulVec (u l) = σ l.1 a • u l) {n : ℕ}
    97|     (Q : MvPolynomial ((Σ τ : T, Fin (r τ)) × Fin n) k)
    98|     (hQ : ∀ (τ : T) (i : Fin (r τ)) (i' : Fin (r (cc τ))), ∑ b : Fin n,
    99|       MvPolynomial.pderiv (((⟨τ, i⟩ : Σ τ : T, Fin (r τ))), b)
   100|         (MvPolynomial.pderiv (((⟨cc τ, i'⟩ : Σ τ : T, Fin (r τ))), b) Q) = 0)
   101|     (w0 : O) (q : ℕ) (f f' : Fin n → PS k 1 d)
   102|     (hf : ∀ b, f' b * MvPowerSeries.map (algebraMap R k) (diagSer B' w0 ε) ^ q = f b)
   103|     {Ix : Type} [Fintype Ix] (e : (Σ τ : T, Fin (r τ)) × Fin n → Ix) (cp : Ix → Fin n) (u' : Ix → Fin d → k)
   104|     (hcp : ∀ p, cp (e p) = p.2) (hu' : ∀ p, u' (e p) = u p.1) :
   105|     Formalism.L2.Pj.nabValN B₂ k h w0 q (boxSer f') cp u' (MvPolynomial.rename e Q) =
   106|       ∑ mo ∈ Q.support, Q.coeff mo * ∏ b, B.nabVal k h₀ w0 q (f b) u (MvPolynomial.monomial (colM mo b) 1) := by
   107|   obtain ⟨h', hh', hval⟩ := exists_gauge hr B₂ hF hA hG h₀ hh₀
   108|   rw [nabValN_boxSer R' d O B₂ k h w0 (const_gauge hh) q n f' _ Ix e cp u u' hcp hu' Q,
   109|     canonGauge_independence_harmonic R' d O k B₂ h h' hh hh' T r cc (fun _ => True) σ hcc (fun _ => Or.inl trivial)
   110|       hσ hsep u hu n Q (fun τ _ => hQ τ) w0 q f']
```

---

### 12. `res:P9.S8.R06c.L17` (proof-changed / reported_only) — **WRONG** (repaired)
**Closer's text defects:**
1. The preamble (line 792) rendered Lean's `y.IsAlg` as *"with $y$ algebraic over $\cO_c$"*. In Lean (`Formalism.L2.Pj.IntFr.IsAlg := CDVR.FinRes := Finite (IsLocalRing.ResidueField T.V)`), the hypothesis is literally **finite residue field $V/\mathfrak{m}_V$** (being algebraic over $\cO_c$ does not imply a finite residue field!).
2. Compressed the tuple hypotheses $w'$ generating (`hw`), $p'$ mapping to $\mathsf{x}'$ under $U'$ (`hQk`), and $T_0$ obtained from $\theta_\alpha$ by $(p',w')$-translation (`hPhi`) into *"translated power-uniformisation tuple"*. (Part `(ii)` is a valid stronger form of `value_translate_pullback_eq_generator'` derived from `(i)` and `ThValTot`.)

**Repair:** Replaced *"with $y$ algebraic over $\cO_c$"* with *"with finite residue field $V/\mathfrak{m}_V$ (referred to as $y$ being algebraic in \cref{res:P9.S8.R06c}~(c))"*, and explicitly included $w'$ generating, $p'$ mapping to $\mathsf{x}'$ under $U'$, and $T_0$ obtained from $\theta_\alpha$ by $(p',w')$-translation.

**Verbatim Lean evidence:**
```lean
=== SRC: Formalism.L2.Pj.IntFr.IsAlg (rc=0) ===
[def] Formalism.L2.Pj.IntFr.IsAlg  (Formalism/LocalToGlobal/ProjectiveLattices/VAtVNeBot.lean:83-84, dom=1)
    83| def IntFr.IsAlg {T : CDVR} {io : c.F →+* T.Fr} (_y : IntFr Xo c T io) : Prop := T.FinRes

=== SRC: Formalism.L2.Pj.CDVR.FinRes (rc=0) ===
[def] Formalism.L2.Pj.CDVR.FinRes  (Formalism/LocalToGlobal/ProjectiveLattices/OneLtAbsNormReal.lean:115-116, outside-cone)
   115| def CDVR.FinRes (T : CDVR) : Prop := Finite (IsLocalRing.ResidueField T.V)

=== SRC: GlobalTheory.PtTie.harmonicValue_translate (rc=0) ===
[theorem] GlobalTheory.PtTie.harmonicValue_translate  (Development/AbelianVarietyTheory/Proofs/JetHarmonics/HarmonicValueTranslateEqUnitMulNormaliserThetaVa.lean:62-131, dom=13)
    62| theorem harmonicValue_translate : ∀ (E : Type) [Field E] [NumberField E] [IsCMField E] (H : Host E) (Dw : Datum H) (l : Level H) (Xo : Moduli Dw l) (c : Coeff l), letI := H.starRing; ∀ (nab : NabV Xo c), IsNab Xo c nab → ∀ (T : CDVR) (io : c.F →+* T.Fr) (y : IntFr Xo c T io) (C : IntegralChartA3 Xo c T io y), FrTrunc C.I.G (𝟙 (Sp T.V)) (chD C.ch) C.xT C.eT → ∀ (P : PELUnif (maximalIdeal T.V) C.I.G), P.TorsionIso → y.IsAlg → ∀ (ϖ : T.V), Irreducible ϖ → ∀ (Q : P.D.toPre.X → ℤ), IsQ P.D.toPre ϖ Q → ∀ (F : Type) [Field F] [IsAlgClosed F] [CharZero F] [Algebra T.Fr F] [Algebra T.V F] [IsScalarTower T.V T.Fr F] (v : AddValuation F (WithTop ℚ)), ValOver ϖ F v → ∀ (n : ℕ) (D' : DegData T.V (maximalIdeal T.V)) (A' : PolAV (Spec (CommRingCat.of T.Fr))) (G' : Over (Sp T.V)) [GrpObj G'] [IsCommMonObj G'] (pD : IsPowDeg D'.toPre P.D.toPre n) (pA : IsPowPolAV A' P.A n) (pG : IsPowGrp G' C.I.G.G n) (U' : Unif (maximalIdeal T.V) D' A' G') (PU : UnifPowOf3 pD pA pG U' P.U) [Module (𝓞 E) D'.toPre.X] (oD' : D'.toPre.OAct (𝓞 E)), (∀ (a : 𝓞 E) (x : D'.toPre.X) (i : Fin n), pD.xe (a • x) i = a • pD.xe x i) → (∀ (a : 𝓞 E) (i : Fin n), oD'.onB.act a ≫ pD.pw.pr i = pD.pw.pr i ≫ P.oD.onB.act a) → ∀ (α : 𝓞 E) (N : ℕ), N = l.M → α * star α = (N : 𝓞 E) → l.Mb = Ideal.span {star α} → ∀ (θ : Fam D'.toPre F 1) (θα : Fam D'.toPre F (1 * N)), ThFrame D' ϖ F θ → PullAl D' F oD' α 1 N θ θα → ∀ (p : QkPt D'.toPre F (1 * N)) (w : LB.Gen (LB.LinComb D'.toPre.P.L (DegPre.lineφ D'.toPre F p.g.b) (DegPre.lineε (1 * N)))) (ζ : F) (x : TFK (R := T.V) F ⟶ A'.A) (t₀ t : Fam D'.toPre F (1 * N)) (q : ℕ) (e : 1 * N = q) (σ' : U'.toUnifPre.SecGF F q) (h : PS F n (chD C.ch)), w.IsGen → ζ ≠ 0 → FinOrd D' F (1 * N) p w ζ → QkToAkU U'.toUnifPre F (1 * N) p x → PhiRel D'.toPre F (1 * N) p w θα t₀ → Fam.IsSmul D'.toPre F ζ t₀ t → U'.toUnifPre.ExpandsG F q σ' (PowGerm.famCast (Dp := D'.toPre) (F := F) e t) → IsGermN P C.xT C.actT C.eT C.wPT pG PU.toUnifPowOf F q σ' h → (∀ k, x ≫ pA.pr k ≫ P.oA.act (star α) = 1) → letI := io.toAlgebra; ∃ (xx : Fin n → Dw.La) (u : F), v u = 0 ∧ ∀ (a : ((E →+* ℂ) × ℕ → ℕ)) (Pp : MvPolynomial (LtN Dw n) c.F), Pp ∈ harmA c a n → ∀ f, IsThRule Xo c nab xx Pp f → nabValN C.ch.B F (MvPowerSeries.map (algebraMap T.Fr F) C.ch.h) H.w0 q h (fun ℓ : LtN Dw n => ℓ.2.2) (fun (ℓ : LtN Dw n) i => algebraMap T.Fr F (C.ch.uvec ⟨ℓ.1, ℓ.2.1⟩ i)) (MvPolynomial.map ((algebraMap T.Fr F).comp io) Pp) = u * algebraMap T.Fr F (io (nrm Dw c a α) * evI y f) := by
    63|   intro E _ _ _ H Dw l Xo c nab hnab T io y C hFT P hTors hAlg ϖ hϖ Q hQ F _ _ _ _ _ _ v hv n D' A' G' _ _ pD pA pG
    64|     U' PU _ oD' hxe hoD α N hN hα hMb θ θα hθ hθα p w ζ x t₀ t q e σ' h hw hζ hFin hQk hPhi hSm hExp hGerm hx
    65|   letI := H.starRing
    66|   letI := io.toAlgebra
    67|   subst hN
    68|   obtain rfl : q = l.M := by rw [← e, Nat.one_mul]
    69|   have hodd : Odd l.M := l.odd
    70|   have h1 : 1 ≤ l.M := le_trans (by norm_num) l.three_le
    71| 
    72|   obtain ⟨τ, hτG, hτEL, hτT⟩ := frame1St_holds E H T.V C.I.G P (chD C.ch) C.FT C.actT C.ph1T C.ph2T C.syT C.adT C.tgT
    73|     C.xT C.eT C.wPT C.15 C.17 C.18
    74|   have hUJ : IsUnivJ C.I.G.G (Fin 1 × Fin (chD C.ch)) C.xT := GlobalTheory.T.universal_statement E H Dw l Xo c T io y C
    75|   have hAG := GlobalTheory.GermBasic.main T.V _ _ _ P.U _ C.xT hUJ τ hτG F l.M
    76| 
    77|   letI : Algebra c.F F := ((algebraMap T.Fr F).comp io).toAlgebra
    78|   let φ : T.Fr →ₐ[c.F] F := { algebraMap T.Fr F with commutes' := fun _ => rfl }
    79|   obtain ⟨yF, hyF⟩ := GlobalTheory.FramedBaseChange.exists_frMap GlobalTheory.firstFiveLaws.1 E H Dw l Xo c T.Fr F φ y.1
    80| 
    81|   obtain ⟨θ₁, θα₁, hθ₁, hθα₁, hcol⟩ := GlobalTheory.OneColTranslate.oneColumn_translate E H Dw l Xo c T io y.1 C.I P ϖ hϖ F φ rfl
```

---

## PROOF REVIEW

Every added or rewritten proof in Pass 3 was checked line-by-line against its Lean proof body, external `\cref` targets (`P13_S4_j.tex`, `P15_S9.tex`), and all `348` unique `\Lean`/`\LeanRef` entries (all `348` verified present in `decls.sqlite`; `0` missing; `0` dangling `\cref`s).

**Summary of pre-repair proof defects:** `0 blockers`, `6 majors` (all repaired), `4 minors` (all repaired). No closed Pass 3 proof is a disguised outline hiding an unacknowledged deep cone.

### Major findings (6 — all repaired)

1. **`res:P9.S8.R06c.L18`(i) proof (line 319) — WRONG EXTERNAL CITATION (repaired):**
   Cited `\cref{res:P13.S4.R43.L22}` as supplying $(\mathsf{n}_0, \mathsf{x}')$ from smoothness of $G_C/V$, whereas `res:P13.S4.R43.L22` assumes an existing jet chart and proves its universal property; supplying $(\mathsf{n}_0, \mathsf{x}')$ over local $V$ comes from `\cref{res:P13.S4.R43.L21}` (étale coordinates at the unit section) together with `res:P13.S4.R43.L22`. Fixed to cite both `res:P13.S4.R43.L21` and `res:P13.S4.R43.L22`. (Verified `L18`(iii)'s citation of Steps 1 and 2 of `res:P13.S4.R43.L13` matches `P13_S4_j.tex:197-199` exactly.)
   ```lean
   === SRC: GlobalTheory.PowGerm.UnivJets.isUnivJ_of_isChartG ===
[theorem] GlobalTheory.PowGerm.UnivJets.isUnivJ_of_isChartG  (Development/AbelianVarietyTheory/Proofs/JetHarmonics/UniversalStatement.lean:295-368, dom=23)
   295| theorem isUnivJ_of_isChartG (t : SAB H (Sp V)) (d : ℕ) (FT : Fin d → MvPowerSeries (Fin 2 × Fin d) V)
   296|     (act : 𝓞 E → Fin d → MvPowerSeries (Fin 1 × Fin d) V) (tg : Fin d → (Sp (DualNumber V) ⟶ t.G.left))
   297|     (xT : ∀ m, jOG (𝟙 (Sp V)) d m 1 ⟶ t.G)
   298|     (hb1 : ∀ j, IsTanAtG t (𝟙 (Sp V)) (tg j))
   299|     (hb2 : ∀ w, IsTanAtG t (𝟙 (Sp V)) w → ∃! a : Fin d → V, IsCombAtG t (𝟙 (Sp V)) tg a w)
   300|     (hc : IsChartG t (𝟙 (Sp V)) d FT act tg (fun j : Fin d => Pi.single j (1 : V)) xT) :
   301|     IsUnivJ t.G (Fin 1 × Fin d) xT := by
   302|   have hsm : Smooth t.G.hom := t.semi.smooth
   303|   obtain ⟨n, x, hx⟩ := Chart.univChartLoc (R := V) t.G
   304|   let D' : Fin d → (Chart.sp (R₀ := V) (DualNumber V) ⟶ t.G) := fun j => idAt _ ≫ Formalism.L2.Pj.homAt (𝟙 (Sp V))
   305|     (jetTan ((0 : Fin 1), j) : Jet V (Fin 1 × Fin d) (0 + 1) →ₐ[V] DualNumber V) ≫ xT 1
   306|   let D : Fin d → (Sp (DualNumber V) ⟶ t.G.left) := fun j => (Formalism.L2.Pj.homAt (𝟙 (Sp V))
   307|     (jetTan ((0 : Fin 1), j) : Jet V (Fin 1 × Fin d) (0 + 1) →ₐ[V] DualNumber V) ≫ xT 1).left
   308|   have hDo : ∀ j, D j ≫ t.G.hom = spMap (algebraMap V (DualNumber V)) := fun j =>
   309|     (Over.w (Formalism.L2.Pj.homAt (𝟙 (Sp V)) (jetTan ((0 : Fin 1), j) :
   310|       Jet V (Fin 1 × Fin d) (0 + 1) →ₐ[V] DualNumber V) ≫ xT 1)).trans (Category.comp_id _)
   311|   have hDD : ∀ j, toT t (D j) (hDo j) = D' j := fun j => Over.OverMorphism.ext (Category.id_comp _).symm
   312|   have hD't : ∀ j, Chart.IsTan (D' j) := fun j => by
   313|     have e1 := idAt_homAt (jetTan ((0 : Fin 1), j) : Jet V (Fin 1 × Fin d) (0 + 1) →ₐ[V] DualNumber V) (xT 1)
   314|     have e2 := idAt_homAt (jetAug : Jet V (Fin 1 × Fin d) (0 + 1) →ₐ[V] V) (xT 1)
   315|     have e3 : Formalism.L2.Pj.homAt (𝟙 (Sp V)) (jetAug : Jet V (Fin 1 × Fin d) (0 + 1) →ₐ[V] V) ≫ xT 1 = 1 := hc.zero 1
   316|     rw [e3, Chart.comp_one', ← fst_comp_jetTan ((0 : Fin 1), j), ← Chart.spMap_comp, Category.assoc, ← e1] at e2
   317|     exact e2.symm
   ```

2. **`res:P9.S8.R06c.L19`(ii) proof (line 378) — BACKWARDS COMPOSITIONS & INVALID SMOOTHNESS CITATION (repaired):**
   Repeated the backwards compositions `$\mathsf{y}_{\mathrm{lim}} \circ \mathsf{f}_{\mathrm{end}}$`, `$\mathsf{x}_{\mathrm{u},\mathsf{m}} \circ \mathsf{f}_{\mathrm{end}}$`, and `$\mathsf{w} \circ \mathsf{f}_{\mathrm{end}}$`, AND cited `\cref{res:P13.S4.R43.L21}` (which requires smoothness) to pick an affine open neighbourhood $U$ of the unit section when `L19`(ii) does not assume $G$ is smooth. Over a local ring $V$, any affine open containing the image of the closed point $\mathfrak{m}_V$ under the unit section automatically contains the entire unit section by specialisation. Repaired both the composition directions and the affine-open argument.
   ```lean
   === SRC: GlobalTheory.SplitKernel.exists_completion ===
[theorem] GlobalTheory.SplitKernel.exists_completion  (Development/AbelianVarietyTheory/Proofs/RingsOfIntegers/SplitKernelFormalGroupOfRationalTorsion.lean:129-201, dom=9)
   129| theorem exists_completion [IsLocalRing V] {x : Fam G (Fin d)} (hu : IsUnivChart G d x) :
   130|     ∃ (C : Chart G) (σ : Γ(G.left, C.U) →ₐ[V] PS V 1 d),
   131|       (∀ (m : ℕ) (g : PS V 1 d), ∃ s, g - σ s ∈ Ideal.span (Set.range (X : Fin 1 × Fin d → PS V 1 d)) ^ (m + 1)) ∧
   132|       ∀ (f : G ⟶ G) (φ : Pt V 1 d), IsMapOf x x f φ → ∀ (Ω : Type) [CommRing Ω] [Algebra V Ω]
   133|         (χ : PS V 1 d →ₐ[V] Ω), (∀ j, χ (φ j) = 0) → pt C (χ.comp σ) ≫ f = 1 := by
   134|   obtain ⟨C⟩ := exists_chart G
   135|   obtain ⟨τ, hτ⟩ := exists_expansion hu C
   136|   choose h hh hτ using hτ
   137|   have hp : ∀ j, constantCoeff (ReciprocityTheory.ChartRestriction.G.Geo.Tor.Germ.pt V (n := 1) d 0 j) = 0 :=
   138|     ReciprocityTheory.ChartRestriction.G.TB.WickVanishing.gp_pt 0
   139|   obtain ⟨J1, J2, J3, -, J5⟩ := jetAlg V (Fin 1 × Fin d)
   140|   choose T hT hT' using J1
   141|   have key : ∀ (a : Pt V 1 d) (ha : ∀ j, constantCoeff (a j) = 0) (m : ℕ)
   142|       (ψ : JetR V (Fin d) m →ₐ[V] JetR V (Fin 1 × Fin d) m), (∀ j, ψ (zR m j) = toJet m (a j)) →
   143|       spMap ψ ≫ x m = pt C ((T m).comp ((subA a ha).comp τ)) := fun a ha m ψ hψ => by
   144|     rw [hh, spMap_pt]
   145|     congr 1
   146|     ext s
   147|     rw [AlgHom.comp_apply, AlgHom.comp_apply, AlgHom.comp_apply, hT, subA_apply, ← hτ,
   148|       (J5 (Fin d) a ha m).2 ψ hψ]
   149|   refine ⟨C, (subA _ hp).comp τ, fun m g => ?_, fun f φ hφ Ω _ _ χ hχ => ?_⟩
   150|   · have hq : HasSubst (fun p : Fin 1 × Fin d => (X p.2 : MvPowerSeries (Fin d) V)) :=
   151|       hasSubst_of_constantCoeff_zero fun p => by simp
   ```

3. **`res:P9.S8.R06c.L19`(iv) proof (line 382) — INVALID EXTERNAL CITATION (repaired):**
   Cited `\cref{res:A.9.20}(b)` to conclude that $V[[\mathbf{X}_\Sigma]]/(\mathsf{f}_\iota)$ is a finite $V$-module, whereas `res:A.9.20`(b) requires $d \ge 1$ and exactly $d$ series without constant terms (to establish freeness), while `L19`(iv) has an arbitrary family $(\mathsf{f}_\iota)_{\iota\in\mathcal{I}}$ on any finite set $\Sigma$ and only needs finite generation over the complete Noetherian local ring $V$. Replaced with the direct monomial-spanning / complete-Nakayama argument matching `GlobalTheory.FormalIsogeny.finiteReduction_iff`.
   ```lean
   === SRC: GlobalTheory.SplitKernel.mem_range_of_dense ===
[theorem] GlobalTheory.SplitKernel.mem_range_of_dense  (Development/AbelianVarietyTheory/Proofs/RingsOfIntegers/SplitKernelFormalGroupOfRationalTorsion.lean:228-278, dom=1)
   228| theorem mem_range_of_dense [IsLocalRing V] [IsNoetherianRing V] [IsAdicComplete (maximalIdeal V) V]
   229|     {σ ι : Type} [Finite σ] (f : ι → MvPowerSeries σ V)
   230|     (hf : ∃ M : ℕ, Ideal.span (Set.range (X : σ → MvPowerSeries σ (ResidueField V))) ^ M ≤
   231|       Ideal.span (Set.range fun j => MvPowerSeries.map (residue V) (f j)))
   232|     {Ω : Type} [CommRing Ω] [Algebra V Ω] (χ : MvPowerSeries σ V →ₐ[V] Ω) (hχ : ∀ j, χ (f j) = 0) :
   233|     (∀ g, IsIntegral V (χ g)) ∧
   234|       ((∀ (m : ℕ) (g : MvPowerSeries σ V), ∃ g', χ g' ∈ (algebraMap V Ω).range ∧
   235|         g - g' ∈ Ideal.span (Set.range (X : σ → MvPowerSeries σ V)) ^ (m + 1)) →
   236|         ∀ g, χ g ∈ (algebraMap V Ω).range) := by
   237|   have hfin : Module.Finite V (MvPowerSeries σ V ⧸ Ideal.span (Set.range f)) :=
   238|     (GlobalTheory.FormalIsogeny.finiteReduction_iff.2 hf).finite_quotient
   239|   have hker : Ideal.span (Set.range f) ≤ RingHom.ker χ := by
   240|     rw [Ideal.span_le]
   241|     rintro _ ⟨j, rfl⟩
   242|     exact hχ j
   243|   let χ' := Ideal.Quotient.liftₐ (Ideal.span (Set.range f)) χ fun a ha => hker ha
   244|   have hχ' : ∀ g, χ' (Ideal.Quotient.mk _ g) = χ g := fun g => rfl
   245|   refine ⟨fun g => hχ' g ▸ (Algebra.IsIntegral.isIntegral (R := V) (Ideal.Quotient.mk _ g)).map χ', fun H => ?_⟩
   246|   obtain ⟨M, hM⟩ := hf
   247|   have hlift := GlobalTheory.span_X_pow_le_sup_of_residue V σ ι f M hM
   248|   let N : Submodule V Ω := LinearMap.range χ'.toLinearMap
   249|   have hN : ∀ g, χ g ∈ N := fun g => ⟨Ideal.Quotient.mk _ g, rfl⟩
   250|   have hfg : N.FG := by
   ```

4. **`res:P9.S8.R06c.L22`(vi) Step 1 proof (line 605) — WRONG SUB-ITEM CITATION & MISSING BASE-RING AMPLENESS LAW (repaired):**
   Cited `\cref{res:A.9.26}(c)(ii)` ($[N]^*L \cong L^{\otimes N^2}$) for divisibility by $\mathsf{r}' \ge 4$ over $\bar{k}_V$ instead of `\cref{res:A.9.26}(a)` ($[N]$ finite flat surjective; Lean `hL.mulN`), and cited fibrewise `\cref{res:A.9.26}(c)(iv)` alone for very ampleness of $\mathcal{L}^{\otimes 4}$ over the base ring $V$ instead of the base-ring ampleness law (`Laws.ample` in `res:P9.S8.R06c.R1`(1)) extending `res:A.9.26`(c)(iv). Repaired both citations.
   ```lean
   === SRC: GlobalTheory.IntegralJets.exists_unit_sec ===
[theorem] GlobalTheory.IntegralJets.exists_unit_sec  (Development/AbelianVarietyTheory/Proofs/JetHarmonics/MemBasicOpenOfIsUnit.lean:84-160, dom=4)
    84| theorem exists_unit_sec (hL : Laws) (hTW : TwistBCSpanStatement) (V : Type) [CommRing V] [IsDomain V]
    85|     [IsDiscreteValuationRing V] (D : DegPre V) (r : ℕ) (hr : 4 ≤ r) (χ : D.X) :
    86|     ∃ β : D.SecB r χ, (η[D.P.A]).left (closedPoint V) ∈ nonzeroLocus β := by
    87|   let k := AlgebraicClosure (ResidueField V)
    88|   let f : V →+* k := (algebraMap (ResidueField V) k).comp (residue V)
    89|   have hf : IsLocalHom f := inferInstance
    90|   let t : Spec (CommRingCat.of k) ⟶ Spec (CommRingCat.of V) := Spec.map (CommRingCat.ofHom f)
    91|   let T : Over (Spec (CommRingCat.of V)) := Over.mk t
    92|   let P := D.P
    93|   have hLB := P.isLB
    94|   let o : T ⟶ T ⊗ P.A := lift (𝟙 T) 1
    95|   let y : (T ⊗ P.A).left := o.left (closedPoint k)
    96|   have hy : (snd T P.A).left y = (η[D.P.A]).left (closedPoint V) := by
    97|     have e : o ≫ snd T P.A = toUnit T ≫ η[P.A] := lift_snd _ _
    98|     have e2 := congrArg (fun q => q.left (closedPoint k)) e
    99|     simp only [Over.comp_left, Scheme.Hom.comp_apply, Over.toUnit_left] at e2
   100|     refine e2.trans ((Scheme.Hom.comp_apply _ _ _).trans (congrArg _ ?_))
   101|     exact IsLocalRing.comap_closedPoint f
   102|   obtain ⟨b, hb⟩ := exists_root t hL.mulN P (toUnit _ ≫ D.c χ) r (by omega)
   103|   have hE := unitAt_iter t hL.square P b y (r - 2)
   104|   have hr2 : r - 2 + 2 = r := by omega
   105|   have hr2' : ((r - 2 : ℕ) : ℤ) = (r : ℤ) - 2 := by omega
   106|   rw [hr2, hb, hr2'] at hE

   === SRC: GlobalTheory.IntegralJets.integral_jets ===
[theorem] GlobalTheory.IntegralJets.integral_jets  (Development/AbelianVarietyTheory/Proofs/JetHarmonics/MemBasicOpenOfIsUnit.lean:524-528, dom=16)
   524| theorem integral_jets : Laws → TwistBCSpanStatement → ∀ (V : Type) [CommRing V] [IsDomain V] [IsDiscreteValuationRing V] (D : DegPre V) (q n : ℕ), 4 * n + 4 ≤ q → ∀ (χ : D.X) (g : ℕ) (x : ∀ m : ℕ, Chart.sp (R₀ := V) (Chart.JetR V (Fin g) m) ⟶ D.P.A), Chart.IsUnivChart D.P.A g x → ∀ τ : LB.Gen (LB.LinComb D.P.L (fun i => (x n).left ≫ D.famφB χ i) (DegPre.famε q)), τ.IsGen → ∀ a : Chart.JetR V (Fin g) n, ∃ β : D.SecB q χ, (∀ (z : (Chart.sp (R₀ := V) (Chart.JetR V (Fin g) n)).left) (J), Good D.P.L z J → sval (β) (x n).left z J = gs (𝟙 _) z ⊤ ((Scheme.ΓSpecIso (CommRingCat.of (Chart.JetR V (Fin g) n))).inv.hom (a)) * (val τ (𝟙 _) z J).val) := by
   525|   intro hL hTW V _ _ _ D q n hq χ g x hx τ hτ a
   526|   obtain ⟨β, hβ⟩ := jets hL hTW V D q n hq χ g x hx τ hτ a
   527|   exact ⟨β, fun z J hJ => (hβ z J hJ).trans (congrArg (· * _) (germOf_eq z a))⟩
   ```

5. **`res:P9.S8.R06c.L15`(ii)--(iii) proof (lines 628--630) — INACCURATE ARGUMENT / DISCONNECTED FROM `L22` (repaired):**
   Although Pass 3 added `L22` specifically to discharge six of the single-column germ inputs of `L15` and updated `L15`'s hypothesis sentence, the proof of `(ii)` (line 628) was left describing an inaccurate argument (*"picking an initial non-zero degeneration family $\mathsf{s}$ ... quadratic lattice minimisation"*) that never invoked `L22`(vi) (`JetsSt`), rescaling by $\tau$ of valuation $\mathsf{r}_2$, or pullback-germ compatibility (`R1`(2)); and `(iii)` (line 630) misattributed the $\mathsf{r}\Phi/(4\mathsf{k})$ bound to `qAl_of` *"via the reduction constant $M_0$"* (whereas `qAl_of` proves $Q(\bar{\alpha} x) = p Q(x)$ and `exists_coset_minimiser` gives the bound, using `L22`(i)--(v) and `R1`(2)). Rewrote both `(ii)` and `(iii)` proofs to follow `exists_jet_column` and `exists_eigen_column` verbatim (verbatim Lean source shown under `L15` above).

6. **`res:P9.S8.R06c.L16`(iv) proof sketch (line 750) — SPURIOUS UNIT SERIES IN SKETCH (repaired):**
   Repeated the spurious existential unit series $\mathsf{u}_{\mathrm{un}}$ in the sketch of `boxTup_of_columns` (conflicting with `BoxTupSt` and with the Pass 3 proof of `L16`(v) at line 752, which calls `(iv)` on $\mathsf{f}_{\mathsf{b}}\mathsf{u}_{\mathrm{un}}^F$ expecting no extra unit), and repeated *"translation cocycle"* for $\eta_0$. Synced the sketch of `(iv)` with the repaired statement and `transfer_columns`.
   ```lean
      144|   obtain ⟨un, hun1, hun⟩ := Transfer.exists_inv_pow _ (Transfer.const_diagSer hrel H.w0) (g' * g)
   145|   have hf : ∀ b, (f b * MvPowerSeries.map (algebraMap T.V F) un) *
   146|       MvPowerSeries.map (algebraMap T.V F) (diagSer BT H.w0 ε) ^ (g' * g) = f b := fun b => by
   147|     rw [_root_.mul_assoc, ← map_pow, ← map_mul, hun, map_one, _root_.mul_one]
   148|   choose σ hσ1 hσ2 using fun b => hgerm (g' * g) (t b) (f b) _ (hcol b).2.2.2 (hf b)
   149|   choose p xx w ζ t₀ h1 h2 h3 h4 h5 h6 h7 using fun b => (hcol b).2.2.1
   150|   obtain ⟨S, S₂, p', w', ζ', x', T₀, T₁, σ', hbox, -⟩ := GlobalTheory.T.boxTupSt_of_laws_of_twistBaseChange L1 L2 L4 TW E H Dw l Xo c T io y C P ϖ hϖ Q hQ F v
   151|     g g' π hg hg' hπ τ hτ hEL n D' A' G' pD pA pG U' PU oD' hxe hon s s' t₀ t p w ζ xx σ
   152|     (fun b => f b * MvPowerSeries.map (algebraMap T.V F) un)
   153|     (fun b => ⟨(hcol b).1, (hcol b).2.1, h3 b, h4 b, h5 b, h1 b, h2 b, h6 b, h7 b, hσ1 b, hσ2 b⟩)
   154|   refine ⟨S, S₂, p', w', ζ', x', T₀, T₁, σ', _, un, hbox, hun1, rfl, ?_⟩
   155|   intro h₀ hh₀ rk hrk Pp hPp
   156|   have huv : ∀ ℓ i, algebraMap T.Fr F (C.ch.uvec ℓ i) = algebraMap T.V F (C.uvecT ℓ i) := fun ℓ i => by
   157|     rw [C.gen.1.2.2.2.2.2.2 ℓ i, ← IsScalarTower.algebraMap_apply]
   158|   refine Transfer.value_eq hrel C.ch.B hF hA hG h₀ _ hh₀ hcan rk ComplexEmbedding.conjugate
   159|     (fun τ => (algebraMap T.Fr F).comp (io.comp (embK c τ))) (fun τ => ComplexEmbedding.involutive_conjugate E τ) ?_ ?_
   160|     (fun (l : Σ τ : E →+* ℂ, Fin (rk τ)) i => algebraMap T.V F (C.uvecT ⟨l.1, Fin.castLE (hrk l.1) l.2⟩ i)) ?_ Pp hPp
   161|     H.w0 (g' * g) f _ hf
   ```

### Minor findings (4 — all repaired)
1. Raw Lean dot-notation `$\mathrm{Ex}.\mathcal{O}(\mathsf{e}_\kappa)$` in `L21`(i) proof (line 492) and `$y.u_{\tau,\iota}$` in `L23`(iii) proof (line 701) replaced by plain mathematical notation.
2. Undefined Lean field names `$D.\mathrm{SecB}$`, `$p.s(\alpha)$`, `$D_P.\mathrm{SecB}$` in `L22`(i)--(iii),(vi) proof replaced consistently with `$\Gamma_D$`, `$s_p(\alpha)$`, `$\Gamma_{D_P}$`.
3. Added one explanatory phrase in `L23`(iv) Step (3) (line 707) noting that `exists_biadditive_series_jetEq_of_biadditiveJet` linearises $B_{C_F}$ via its formal logarithm $\ell$ to extract a symmetric $\cO_E$-balanced bilinear form $\beta$ and exact biadditive series $g'(\mathbf{p}_0,\mathbf{p}_1) = \beta(\ell(\mathbf{p}_0),\ell(\mathbf{p}_1))$.
4. Synced `$X_{(0,\gamma)}$` to `$X_{(1,\gamma)}$` in `L19`(i) proof (line 376) and `L12`(iii) proof (line 431).

### Remaining Pass 3 proofs verified sound
- `L11`(iv) (`PlaceFinHt.finHt_of_good`), `L12`(iii) (`SplitKernel.splitKer_of_allRat`), `L12`(iv) (`TransUnit.exists_trUnit`, `model_unit`, `trU_laws`, `LinkEps.linkEps`), `L13`(i) (`TorusModel.main`), `L20`(i)--(ii), `L21`(i)--(ii) (`TorusModel.exists_model`, `isAdicColimit_spec_of_isLocalRing`), `L22`(i)--(v) & Step 2--3 of (vi), `L23`(i)--(iv) (`frame1St_holds`, `GermBasic.main`, `FramedBaseChange.exists_frMap`, `ChartField.chartVal_indep`, `nabValN_box_eq`, `nabValN_transport`), `L16`(i) (`IntegralTate.nonempty_tateIso_of_intChart` via `tateTransport_holds` + `res:A.9.26`(d)), `L16`(v) (`transfer_columns`), and `L17`(i) links (1),(4),(5): all verified faithfully reconstructed from Lean with no disguised outlines.

---

## LEDGER REMARKS

Remaining Ledger remark after Pass 3 + Referee 3: **`1`** (`res:P9.S8.R06c.R1`), with **5 groups**:
1. **`R1`(1) — Laws of abelian/semi-abelian schemes & twisting base change:** `GlobalTheory.firstFiveLaws` (`4,506`), `GlobalTheory.twistBaseChange_and_valuation_statements` (`2,689`). Preserved as item `(1)` (cross-cited by `P15_S9.tex:308`).
2. **`R1`(2) — Remaining single-column germ inputs:** `GlobalTheory.JetRoad.jetRoad` (`686`), `GlobalTheory.PullGerm.germ_pullback` (`1,213`), `GlobalTheory.T.derivative_congruence_germ_integral_translate` (`1,731`).
3. **`R1`(3) — Regularity of reached sections (`L11`(v)):** `GlobalTheory.ReachRegular.regular_of_reach` (`6,048`) and its four inductive links (`5,349`; `5,108`; `4,836`; `605`).
4. **`R1`(4) — Remaining chart-to-power transfer packages (`L16`(ii),(iii), first part of (iv)):** `GlobalTheory.PowData.exists_powData` (`5,423`), `GlobalTheory.ChartLink.link` (`1,277`), `GlobalTheory.boxTup_of_columns` (`1,072`).
5. **`R1`(5) — Remaining level-prime translation links (`L17`(i) links (2),(3),(6)) and copy generators (`R06c`(c)):** `GlobalTheory.ColumnSplit.main` (`5,658`), `GlobalTheory.OneColTranslate.oneColumn_translate` (`5,560`), `GlobalTheory.AlphaForm.alphaForm_at_point` (`781`) with `GlobalTheory.PtTie.evI_eq_thExpr_ext` (`6,570`), and `GlobalTheory.GeneratorsAtPoint.main` (`4,765`, using `GlobalTheory.PowGerm.frameNSt_holds`, `312`) inside `GlobalTheory.T.pointStatements_on_copies_hold` (`7,293`).

All 19 transitive dependency cone counts printed in `res:P9.S8.R06c.R1` were re-measured via `rhq.py reachcount` and match to the exact integer. Nothing already proved on the page remains in `R1`, and every remaining open proof step in `P9_S8_d.tex` is honestly recorded in `R1`. No Ledger remark had to be re-opened.

---

## CHANGED OR ADDED RESULTS

All results added or whose statements changed in Pass 3 (after both closer and referee, matching `diff_changed_labels.py P9_S8_d`):
- **Added (6):**
  - `res:P9.S8.R06c.L18`
  - `res:P9.S8.R06c.L19`
  - `res:P9.S8.R06c.L20`
  - `res:P9.S8.R06c.L21`
  - `res:P9.S8.R06c.L22`
  - `res:P9.S8.R06c.L23`
- **Statement-changed (5):**
  - `res:P9.S8.R06c.L12`
  - `res:P9.S8.R06c.L13`
  - `res:P9.S8.R06c.L15`
  - `res:P9.S8.R06c.L16`
  - `res:P9.S8.R06c.L17`

(Note: `res:P9.S8.R06c.L11` had only its proof of part `(iv)` rewritten in Pass 3; its statement is unchanged.)

---

## CHANGED BY THE REFEREE

Subset of results whose printed statements were corrected by Referee 3 (9 results: 2 `DEVIATION` + 7 `WRONG`):
- `res:P9.S8.R06c.L18` (fixed backwards composition `[α]_G ∘ z_1`, added bundle $L$ and tangent-frame coordinate matching in `(ii)`)
- `res:P9.S8.R06c.L19` (fixed single-block indexing in `(i)`, backwards composition `f_end ∘ w = 1` and unnecessary commutativity in `(ii)`, introduced $K$-point $\mathsf{x}$ replacing $\mathsf{x}_y$ in `(iii)`)
- `res:P9.S8.R06c.L12` (corrected $\mathrm{Sm}_B(\mathsf{n}_0)$ in `(ii)` from zero constant terms to constant terms in $\mathfrak{m}_V$)
- `res:P9.S8.R06c.L21` (corrected $I$-adic colimit parenthetical definition in `(i)` to state existence and uniqueness into every scheme $X$)
- `res:P9.S8.R06c.L13` (removed spurious `IsAlgClosed F` assumption imported from `D2`(ii) and stated both branches of the integrality dichotomy in `(ii)`)
- `res:P9.S8.R06c.L22` (eliminated undefined Lean field identifiers `D.SecB`, `p.s`, `D_P.SecB` in `(i)`, `(ii)`, `(iv)`--`(vi)`)
- `res:P9.S8.R06c.L15` (removed spurious *"matching $C$"* from preamble, quantified $y_{\mathrm{pt}}$, noted `(i)`'s generality without laws, and brought $h_0$ and $\operatorname{const}(\omega)=1$ into scope in `(ii)`--`(iii)`)
- `res:P9.S8.R06c.L16` (removed spurious existential unit $\mathsf{u}_{\mathrm{un}}$ from `(iv)` so `BoxTupSt` outputs $h = \prod \mathsf{f}'_{\mathsf{b}}(\mathbf{p}_{\mathsf{b}})$ and $\mathsf{x}'_{\mathsf{b}} = \mathsf{x}_{\mathsf{b}}$ directly, introduced $Q,\tau,\mathsf{n},(D',A',G',U')$, and corrected *"translation cocycle"* to *"biextension-relation cocycle"*)
- `res:P9.S8.R06c.L17` (corrected `y.IsAlg` from *"algebraic over $\cO_c$"* to *"finite residue field $V/\mathfrak{m}_V$"* and spelled out $w'$ generating, $p' \mapsto \mathsf{x}'$, and $T_0$ as $(p',w')$-translate of $\theta_\alpha$)

(Proofs repaired by Referee 3: `L18`(i), `L19`(ii)&(iv), `L22`(vi) Step 1, `L15`(ii)--(iii), `L16`(iv), plus notation/clarity polish in `L12`(iii), `L21`(i), `L22`(i)--(iii), `L23`(iii)--(iv).)

---

## REQUESTS TO OTHER FILES

None. All 17 cross-file `\cref`s in `P9_S8_d.tex` resolve cleanly in `label_index.tsv`, and `P15_S9.tex:308` (`\cref{res:P9.S8.R06c.R1}~(1)`) remains intact and accurate. (Informational note for future editorial passes on `P9_S8_d.tex` itself: the untouched earlier statements `res:P9.S8.R06c.L8` and `res:P9.S8.R06c`(c) also use the shorthand *"$y$ algebraic"* for `y.IsAlg := Finite (V / m_V)`, which is now explicitly defined in `res:P9.S8.R06c.L17`.)
