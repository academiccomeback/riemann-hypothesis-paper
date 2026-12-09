# Stage D Blind Audit Report — `P13_S4_i` (`W2D12_a` #25)

- **Section file:** `E:/Riemann Hypothesis/paper/tex/sections/P13_S4_i.tex`
- **Target:** `res:P13.S4.R10a.L12` (`GlobalTheory.T.coreConstants_eq_vacuumIdentity_up_to_phase`, plus all 8 companion roots on its `\Lean` line)
- **Blind unfolding notes (written prior to reading `.tex` or `audit_W2D12_a.md`):** `E:/Riemann Hypothesis/paper/tex/build/scratch_stageD_P13_S4_i/blind_lean_notes.md`
- **Compile check:** `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P13_S4_i.tex" --name P13_S4_i_stD` — `OK`, 53 pages, `0` undefined control sequences, `0` multiply defined labels, `0` `"Missing character:"` lines, `0` raw non-ASCII bytes.

---

## STATEMENT AUDIT

### Summary Table

| # | Result | First Lean root | Verdict (before repair) | Key discrepancies found & repaired |
|---|---|---|---|---|
| 1 | `res:P13.S4.R10a.L12` | `GlobalTheory.T.coreConstants_eq_vacuumIdentity_up_to_phase` | **DEVIATION** | Setting `(B8)/(B9)` refined to match `VStd`/`FramePin`; disambiguated second splitting character $\chi^{(2)}_{W,j}=\mu_{0,j}\eta^{-1}$ (`Lift.chrTh.2`) from core $\chi_{W,j}=\mu_{0,j}$ (`T.chiW`); defined vacuum identity (`CcIs`), $\deg\kappa_j$ (`degA`), dictionary compatibility (`IsDict`), frame compatibility (`FrameTie`); in (a) removed spurious pinning hypothesis on `uniformisedCover_isDictionary_frameCompatible` and restored omitted conjuncts $\mathrm{relab}=\mathrm{id}$ and `GoodEmb`; in (b) restated in exact generality of `splitSupportedClassScalar_mem_valuationRing` (general $(k,\sigma,\mathrm{bad})$ with $M,\ell\mid\mathrm{bad}$, dropping extraneous cover and "$M_C$ prime to $Q_SqN\mathfrak c_K$"); in (c) restored missing quantifier over half idempotent $e_2$, removed extraneous hypotheses from (b), stated for general $(\mathrm{bad},N)$ with $M_C\mid\mathrm{bad}$, odd $N$ divisible by $M_C$, and wrote `BddAll` explicitly. |

Totals: `1` checked, `0` `EXACT`, `1` `DEVIATION`, `0` `WRONG`, `0` `NOT CHECKED`; `1` revised, `0` added.

---

### Verbatim `rhq.py` Output (All 9 `\Lean` Roots and Unfolded Definitions)

#### 1. Part (a), Clause 1 — `coreConstants_eq_vacuumIdentity_up_to_phase`, `BaseCc`, `CcIs`, `AtComp`, `GenReads`, `IdxIs`, `FramePin`, `VStd`
```lean
[theorem] GlobalTheory.T.coreConstants_eq_vacuumIdentity_up_to_phase  (Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/CoreConstantsEqVacuumIdentityUpToPhaseStatement.lean:17-19, dom=12)
    17| theorem _root_.GlobalTheory.T.coreConstants_eq_vacuumIdentity_up_to_phase : ∀ (D : D7) (G : Type) [Group G] [Fintype G] (Pl0 T0 : Type) (A : Formalism.L2.DIV.FamIn D.what₂.LL G Pl0 T0 D.R.m) (T : CoreJ D) [Algebra T.Q.c.F D.what₂.LL] (R : RealDat D A T.Q.c.F) (F : Face D A) (κ : ∀ i : Fin D.R.m, WeightFamilies.Wt D ((i : ℕ) + 1)) (v₀ : ∀ (i : Fin D.R.m) (σ : D.what₂.LL →+* ℂ), (R.MW i σ).Vec), LawsJ T → R.toLevCh.Is A.μ0 → R.IsGrp F → R.IsFam → R.IsModels → R.IsThP → TieIn T R κ v₀ → ∀ (i : Fin D.R.m), VStd D i → ∀ hV : T.V ((i : ℕ) + 1) T.σ₀ = Wc D i, GlobalTheory.IndefiniteRowSideFullHecke.OrthonormalLatticeThetaValues.FramePin T R i T.σ₀ hV → ∃ ph : ℂ, ‖ph‖ = 1 ∧ BaseCc T R i hV ph

[def] GlobalTheory.LevelSeries.BaseCc  (Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ValRingLocRing.lean:67-71, dom=1)
    67| def BaseCc (ph : ℂ) : Prop :=
    68|   CcIs R.θ (Vc D i) (Wc D i) (rank_Wc i) (T.U ((i : ℕ) + 1) T.σ₀) (castDict hV (T.dict ((i : ℕ) + 1) T.σ₀))
    69|     (castDict hV (T.mu ((i : ℕ) + 1) T.σ₀)) (T.x₀ ((i : ℕ) + 1) T.σ₀) (R.ωP i A.μ0) (R.vacP i)
    70|     fun k => ph * T.cE ((i : ℕ) + 1) T.σ₀ k

[def] GlobalTheory.AdTh.AtComp (Development/AbelianVarietyTheory/Definitions/Divisors/GenReads.lean:32-35)
    32| def AtComp (θ : InfFam D) (W : HSp D) {r : ℕ} (hr : W.rank = r) {Comp : Type} (X : Comp → Data D.host.E r)
    33|     (dict : GA D W → Σ k, Frame (X k).Ψ r) (x₀ : (D.host.E →+* ℂ) → Matrix (Fin r) (Fin r) ℂ) (h γ : GA D W) : Prop :=
    34|   γ ∈ GQ W ∧ latR hr (latG W (γ * h)) = (X (dict h).1).Λ ∧
    35|     (dict h).2 = frMove θ W hr (X (dict h).1) (γ * h) (fun τ => x₀ τ.1)

[def] GlobalTheory.AdTh.CcIs (Development/AbelianVarietyTheory/Definitions/Divisors/GenReads.lean:37-49)
    37| def CcIs (θ : InfFam D) (V W : HSp D) {r : ℕ} (hr : W.rank = r) {H : ReciprocityTheory.ChartRestriction.G.Geo.Tor.Host D.host.E} {Dw : Datum H}
    38|     {l : Geo.Tor.Level H} {Xo : Moduli Dw l} {c : Coeff l} {σ : c.F →+* ℂ} (U : Unf Xo c σ r)
    39|     (dict : GA D W → Σ k, Frame (U.X k).Ψ r) (mu : GA D W → ℂ) (x₀ : (D.host.E →+* ℂ) → Matrix (Fin r) (Fin r) ℂ)
    40|     (om : GA D V × GA D W →* Module.End ℂ (WO V W → ℂ)) (f₀ : WO V W → ℂ) (cc : U.Comp → ℂ) : Prop :=
    41|   (∀ k, ‖cc k‖ = 1) ∧ ∀ h γ : GA D W, AtComp θ W hr U.X dict x₀ h γ →
    42|     ∀ (hx' : (dict h).2 ∈ (U.X (dict h).1).dom) (g : ℕ) (bas : (Fin g ⊕ Fin g → ℤ) ≃ₗ[ℤ] (U.X (dict h).1).Λ)
    43|       (idx : Fin g ≃ (U.X (dict h).1).Ψ × Fin r) (e : Fin g ≃ Lt1 Dw), IsSympl (U.X (dict h).1) bas →
    44|       IdxIs c σ (U.X (dict h).1) idx e → ∀ ϑ : (Fin g → ℂ) → ℂ, GenReads U (dict h).1 bas idx e ⟨(dict h).2, hx'⟩ ϑ →
    45|       ∀ w : WO V W, w.map (finPart D) = 0 →
    46|         om (1, γ * h) f₀ w = cc (dict h).1 * mu h *
    47|           cexp (-(Real.pi / 2 : ℂ) * ∑ b, hx (U.X (dict h).1) bas idx (dict h).2
    48|             (zOf θ V W hr (U.X (dict h).1) idx (dict h).2 w b) (zOf θ V W hr (U.X (dict h).1) idx (dict h).2 w b)) *
    49|           ∏ b, ϑ (zOf θ V W hr (U.X (dict h).1) idx (dict h).2 w b)

[def] GlobalTheory.IndefiniteRowSideFullHecke.OrthonormalLatticeThetaValues.FramePin  (Development/AbelianVarietyTheory/BlockTheory/TwistedDiscreteSeries/RealPoints.lean:60-70, dom=1)
    60| def FramePin : Prop :=
    61|   ∃ (ph : ℂ) (b : Matrix (Fin (Vc D i).rank) (Fin (Vc D i).rank) D.host.E), ‖ph‖ = 1 ∧ IsONLatBasis (Vc D i) b ∧
    62|     ∀ (h : GA D (Wc D i)), ∀ γ ∈ GQ (Wc D i), FrAt (R.MW i (sg0 D A)) R.θ (rank_Wc i) (dictW T i σ hV) γ h →
    63|       ∀ (hx : (dictW T i σ hV h).2 ∈ ((T.U ((i : ℕ) + 1) σ).X (dictW T i σ hV h).1).dom)
    64|         (Wt : UnfAt (T.U ((i : ℕ) + 1) σ) (dictW T i σ hV h).1 ⟨(dictW T i σ hV h).2, hx⟩) (Y : UnitAt Wt)
    65|         (X : Matrix (Fin (Wc D i).rank) (Fin (Vc D i).rank) D.host.E) (z : Fin (Vc D i).rank → Fin Wt.g → ℂ),
    66|         (∀ a, z a = perVec Wt fun m => ∑ n, X (Fin.cast (rank_Wc i).symm m) n * b n a) →
    67|         Complex.exp (Real.pi / 2 * ∑ a, hermForm Y.Hm (z a) (z a)) *
    68|             thetaAt R.ψ (R.ωP i A.μ0) (R.vacP i) (γ * h) (realPt (Vc D i) (Wc D i) X) =
    69|           ph * (T.cE ((i : ℕ) + 1) σ (dictW T i σ hV h).1 * castDict hV (T.mu ((i : ℕ) + 1) σ) h) * ∏ a, Y.θ (z a)

[def] Formalism.IndefR.FWT.VStd  (Formalism/LocalToGlobal/IndefiniteReal/ThPinsR.lean:64-66, dom=1)
    64| def VStd : Prop :=
    65|   (Vc D i).gram = 1 ∧ Bridge.hLat (Vc D i) 1 = Submodule.pi Set.univ fun _ => (1 : Submodule (𝓞 D.host.E) D.host.E)
```

#### 2. Part (a), Clauses 2 & 3 — `vacuumIdentityConstants_cover_of_dominantPins`, `CovCc`, `uniformisedCover_isDictionary_frameCompatible`, `IsDict`, `FrameTie`
```lean
[theorem] GlobalTheory.T.vacuumIdentityConstants_cover_of_dominantPins  (Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/VacuumIdentityConstantsCoverOfDominantPinsStatement.lean:17-19, dom=18)
    17| theorem _root_.GlobalTheory.T.vacuumIdentityConstants_cover_of_dominantPins : ∀ (D : D7) (G : Type) [Group G] [Fintype G] (Pl0 T0 : Type) (A : Formalism.L2.DIV.FamIn D.what₂.LL G Pl0 T0 D.R.m) (T : CoreJ D) [Algebra T.Q.c.F D.what₂.LL] (R : RealDat D A T.Q.c.F) (F : Face D A) (κ : ∀ i : Fin D.R.m, WeightFamilies.Wt D ((i : ℕ) + 1)) (v₀ : ∀ (i : Fin D.R.m) (σ : D.what₂.LL →+* ℂ), (R.MW i σ).Vec), LawsJ T → R.toLevCh.Is A.μ0 → R.IsGrp F → R.IsFam → R.IsModels → R.IsThP → TieIn T R κ v₀ → ∀ (i : Fin D.R.m), VStd D i → ∀ hV : T.V ((i : ℕ) + 1) T.σ₀ = Wc D i, ∀ ph : ℂ, ‖ph‖ = 1 → BaseCc T R i hV ph → ∀ C : Cover T ((i : ℕ) + 1) T.σ₀, C.IsUnif → (∀ a, Dom a (κ i).n → C.IsPinned a (κ i).n) → CovCc T R i hV ph C

[def] GlobalTheory.LevelSeries.CovCc  (Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ValRingLocRing.lean:72-76, dom=1)
    72| def CovCc (ph : ℂ) (C : Cover T ((i : ℕ) + 1) T.σ₀) : Prop :=
    73|   CcIs R.θ (Vc D i) (Wc D i) (rank_Wc i) C.U₂ (castDict hV C.dict₂)
    74|     (castDict hV (T.mu ((i : ℕ) + 1) T.σ₀)) (T.x₀ ((i : ℕ) + 1) T.σ₀) (R.ωP i A.μ0) (R.vacP i)
    75|     fun k => ph * C.cc₂ k

[theorem] GlobalTheory.T.uniformisedCover_isDictionary_frameCompatible  (Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/UniformisedCoverIsDictionaryFrameCompatibleStatement.lean:17-19, dom=4)
    17| theorem _root_.GlobalTheory.T.uniformisedCover_isDictionary_frameCompatible : ∀ (D : D7) (G : Type) [Group G] [Fintype G] (Pl0 T0 : Type) (A : Formalism.L2.DIV.FamIn D.what₂.LL G Pl0 T0 D.R.m) (T : CoreJ D) [Algebra T.Q.c.F D.what₂.LL] (R : RealDat D A T.Q.c.F) (F : Face D A) (κ : ∀ i : Fin D.R.m, WeightFamilies.Wt D ((i : ℕ) + 1)) (v₀ : ∀ (i : Fin D.R.m) (σ : D.what₂.LL →+* ℂ), (R.MW i σ).Vec), LawsJ T → R.toLevCh.Is A.μ0 → R.IsGrp F → R.IsFam → R.IsModels → R.IsThP → TieIn T R κ v₀ → ∀ (i : Fin D.R.m), VStd D i → ∀ hV : T.V ((i : ℕ) + 1) T.σ₀ = Wc D i, ∀ C : Cover T ((i : ℕ) + 1) T.σ₀, C.IsUnif → IsDict C.U₂ (Wc D i) (rank_Wc i) (castDict hV C.dict₂) (iotaW T i) (T.x₀ ((i : ℕ) + 1) T.σ₀) ∧ FrameTie C.U₂ (Wc D i) (rank_Wc i) (T.x₀ ((i : ℕ) + 1) T.σ₀) (cart (R.MW i (sg0 D A))) (onb (R.MW i (sg0 D A))) ∧ (∀ τ, relab C.d.c₂ C.σ₂ τ = τ) ∧ GoodEmb C.d.c₂ C.σ₂

[def] GlobalTheory.SingleDatum.IsDict  (Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/IsInertTop.lean:79-88, dom=1)
    79| def IsDict {c : Coeff l} {σ : c.F →+* ℂ} {r : ℕ} (U : Unf Xo c σ r) (W : HSp D) (hr : W.rank = r)
    80|     (dict : GA D W → Σ k, Frame (U.X k).Ψ r) (ι : Dw.La →ₗ[𝓞 D.host.E] (Fin W.rank → D.host.E))
    81|     (x₀ : (D.host.E →+* ℂ) → Matrix (Fin r) (Fin r) ℂ) : Prop :=
    82|   IsUnf U ∧ GlobalTheory.Member.IotaOK Dw W ι ∧ (∀ k, IsMod W hr (U.X k)) ∧ (∀ k, IsOrthogonalFrame (U.X k) x₀) ∧
    83|     ∃ (g : ℕ) (e : Fin g ≃ Σ τ : D.host.E →+* ℂ, Fin (Dw.mult τ))
    84|       (F : FamilyUnif Xo (σ.comp (IntermediateField.inclusion c.le).toRingHom) (fun j => relab c σ (e j).1))
    85|       (ik : U.Comp → Fin F.n) (φ : ∀ k, (F.Di (ik k)).La ≃ₗ[𝓞 D.host.E] (U.X k).Λ)
    86|       (th : ∀ k, (U.X k).Ψ → (Ainf D.host.F ⊗[D.host.F] D.host.E →+* ℂ)),
    87|       (∀ k τ, IsInfEmb τ.1 (th k τ)) ∧ DictLat U W hr dict ι e F ik φ th x₀

[def] GlobalTheory.SingleDatum.FrameTie  (Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/IsInertTop.lean:89-93, outside-cone)
    89| def FrameTie {c : Coeff l} {σ : c.F →+* ℂ} {r : ℕ} (U : Unf Xo c σ r) (W : HSp D) (hr : W.rank = r)
    90|     (x₀ : (D.host.E →+* ℂ) → Matrix (Fin r) (Fin r) ℂ) (s BW : D.what₂.Tau → Matrix (Fin W.rank) (Fin W.rank) ℂ) : Prop :=
    91|   ∀ k, IsInvOf W hr (U.X k) (fun τ => x₀ τ.1) s ∧
    92|     ∀ hq : (U.X k).p0 + Dw.p = r, IsBasOf W hr (U.X k) hq (fun τ => x₀ τ.1) BW
```

#### 3. Part (b) — `splitSupportedClassScalar_mem_valuationRing`, `ChiData`, `Lift.chrTh`, `referenceTuple_secondSplittingCharacter`, `clsScal`
```lean
[theorem] GlobalTheory.T.splitSupportedClassScalar_mem_valuationRing  (Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/SplitSupportedClassScalarMemValuationRingStatement.lean:17-19, dom=10)
    17| theorem _root_.GlobalTheory.T.splitSupportedClassScalar_mem_valuationRing : ∀ (D : D7) (ψ : AddChar (AF D.host.F) ℂ) (θ : InfFam D) (V W : HSp D) (χV χW : (AE D)ˣ →* Circle) (om : GA D V × GA D W →* Module.End ℂ (WO V W → ℂ)) (ΛV : Submodule (𝓞 D.host.E) (Fin V.rank → D.host.E)) (ΛW : Submodule (𝓞 D.host.E) (Fin W.rank → D.host.E)) (sW : D.what₂.Tau → Matrix (Fin W.rank) (Fin W.rank) ℂ) (f₀ : WO V W → ℂ), VacPair ψ θ V W χV χW om ΛV ΛW sW f₀ → Odd W.rank → ∀ (χ : Formalism.L2.Host.HChar D.host.E) (b l bad : ℕ), ChiData χW χ b → l.Prime → b ∣ bad → l ∣ bad → ∀ (k : Type) [Field k] [NumberField k] (σ : k →+* ℂ) (la : HeightOneSpectrum (𝓞 k)) (O : Subring ℂ), ((l : ℕ) : 𝓞 k) ∈ la.asIdeal → ValRing σ la O → χ.ValuesIn (-1 / 2) σ → ∀ (h : GA D V) (Λ : GenLat D.host.E V.rank) (e' : AE D) (Ps : Finset (Formalism.L2.DIV.Pl D.host.E)) (y : (AE D)ˣ), bad ≠ 0 → IsIdemSum e' Ps → (∀ PP ∈ Ps, ((bad : ℕ) : 𝓞 D.host.E) ∉ PP.asIdeal) → h ∈ GfC V → SuppAt e' V h → IsDetAt e' V h y → (∀ v, v ∈ Λ.La ↔ (fun j => star (v j)) ∈ Bridge.hLat V (GlobalTheory.ExportSeries.finPt V h)) → clsScal χW y Λ W.rank ∈ O

[def] Formalism.IndefR.Lift.chrTh  (Formalism/LocalToGlobal/IndefiniteReal/OrthogonalComplementCharacterisation.lean:20-21, dom=1)
    20| def chrTh (μ : ℕ → C) (η : C) (j : ℕ) : C × C := (μ j, μ j * η⁻¹)

[theorem] GlobalTheory.T.referenceTuple_secondSplittingCharacter  (Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ReferenceTupleSecondSplittingCharacterStatement.lean:17-19, dom=2)
    17| theorem _root_.GlobalTheory.T.referenceTuple_secondSplittingCharacter : ∀ (D : D7) (G : Type) [Group G] [Fintype G] (Pl0 T0 : Type) (A : Formalism.L2.DIV.FamIn D.what₂.LL G Pl0 T0 D.R.m) (T : CoreJ D) [Algebra T.Q.c.F D.what₂.LL] (R : RealDat D A T.Q.c.F) (F : Face D A) (κ : ∀ i : Fin D.R.m, WeightFamilies.Wt D ((i : ℕ) + 1)) (v₀ : ∀ (i : Fin D.R.m) (σ : D.what₂.LL →+* ℂ), (R.MW i σ).Vec), LawsJ T → R.toLevCh.Is A.μ0 → R.IsGrp F → R.IsFam → R.IsModels → R.IsThP → TieIn T R κ v₀ → ∀ (i : Fin D.R.m), VStd D i → ChiData (Lift.chrTh (R.toLevCh.mu A.μ0) R.eta ((i : ℕ) + 1)).2 (R.C.mu0 i * R.C.eta⁻¹) (D.host.g 0 * D.host.g 1)

[def] GlobalTheory.SingleDatum.clsScal  (Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/IsInertTop.lean:57-60, dom=1)
    57| def clsScal (χ : (AE D)ˣ →* Circle) (y : (AE D)ˣ) {n : ℕ} (Λ : GenLat D.host.E n) (r : ℕ) : ℂ :=
    58|   ((χ y : Circle) : ℂ)⁻¹ * ((Real.sqrt ((((Λ.La ⊓ Formalism.L2.Pj.stdLat D.host.E n).toAddSubgroup.addSubgroupOf
    59|     Λ.La.toAddSubgroup).index : ℝ) ^ r) : ℝ) : ℂ)⁻¹
```

#### 4. Part (c) — `exists_forms_theta_short_series_identity`, `IsHalfIdem`, `transSum`, `degA`, `GenLat.{Unimod,TrivAt,LevOK,mIdx}`, `GoodPts.BddAll`
```lean
[theorem] GlobalTheory.LevelSeries.SerId.exists_forms_of_transSum  (Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsFormsThetaShortSeriesIdentity.lean:231-284, dom=128)
   231| theorem exists_forms_of_transSum : ∀ (D : D7) (ψ : AddChar (AF D.host.F) ℂ) (θ : InfFam D) (V W : HSp D) (χV χW : (AE D)ˣ →* Circle) (om : GA D V × GA D W →* Module.End ℂ (WO V W → ℂ)) (ΛV : Submodule (𝓞 D.host.E) (Fin V.rank → D.host.E)) (ΛW : Submodule (𝓞 D.host.E) (Fin W.rank → D.host.E)) (sW : D.what₂.Tau → Matrix (Fin W.rank) (Fin W.rank) ℂ) (f₀ : WO V W → ℂ), VacPair ψ θ V W χV χW om ΛV ΛW sW f₀ → ∀ (H : Geo.Tor.Host D.host.E) (Dw : Datum H) (l : Geo.Tor.Level H) (Xo : Moduli Dw l) (c : Coeff l) (r : ℕ) (σ : c.F →+* ℂ), (∀ τ, relab c σ τ = τ) → GoodEmb c σ → ∀ (U : Unf Xo c σ r), l.A = 1 → Odd r → ∀ (hr : W.rank = r) (dict : GA D W → Σ k, Frame (U.X k).Ψ r) (ι : Dw.La →ₗ[𝓞 D.host.E] (Fin W.rank → D.host.E)) (x₀ : (D.host.E →+* ℂ) → Matrix (Fin r) (Fin r) ℂ) (BW : D.what₂.Tau → Matrix (Fin W.rank) (Fin W.rank) ℂ) (mu : GA D W → ℂ) (cc : U.Comp → ℂ), IsDict U W hr dict ι x₀ → FrameTie U W hr x₀ sW BW → CcIs θ V W hr U dict mu x₀ om f₀ cc → ∀ e : AE D, IsHalfIdem l e → ∀ (bad N : ℕ) (h : GA D V) (Λ : GenLat D.host.E V.rank) (e' : AE D) (Ps : Finset (Formalism.L2.DIV.Pl D.host.E)) (y : (AE D)ˣ), l.M ∣ bad → IsIdemSum e' Ps → (∀ PP ∈ Ps, ((bad : ℕ) : 𝓞 D.host.E) ∉ PP.asIdeal) → h ∈ GfC V → SuppAt e' V h → IsDetAt e' V h y → (∀ v, v ∈ Λ.La ↔ (fun j => star (v j)) ∈ Bridge.hLat V (GlobalTheory.ExportSeries.finPt V h)) → Λ.Unimod → Λ.TrivAt l.M → Λ.LevOK N l.M → ∀ (lt : LtN Dw V.rank ≃ FVar D W.rank V.rank) (wa : (D.host.E →+* ℂ) × ℕ → ℕ), IsLetters Dw lt → Dom wa V.rank → LastPos Dw wa → ∀ (la : HeightOneSpectrum (𝓞 c.F)) (p : ℕ), p.Prime → (p : 𝓞 c.F) ∈ la.asIdeal → l.GoodAt p → ∀ O : Subring ℂ, ValRing σ la O → ∀ u : (Fin V.rank → LevQ Dw l) → ℂ, (∀ q, u q ∈ O) → ∀ Q ∈ HHa Dw.mult V.rank ℂ ComplexEmbedding.conjugate (InPsi H) (fun τ i => wa (τ, i)), (∀ mo, Q.coeff mo ∈ O) → ∃ (m : ℕ) (β : Fin m → ℂ) (f : Fin m → Rul Xo c), (∀ k, β k ∈ O ∧ f k ∈ sec Xo c wa V.rank ∧ rdU U (f k) ∈ Formalism.L2.Pj.holSub0 U.X (laU U wa V.rank) ∧ GlobalTheory.GoodPts.BddAll Xo c la (((Λ.mIdx N (Dw.p + Dw.q) * Nat.card (Fin V.rank → LevQ Dw l) : ℕ) : c.F) * ((2 * NumberField.discr D.host.E * N : ℤ) : c.F) ^ degA Dw wa) (f k)) ∧ ∀ g : GA D W, thetaKO om h g (stdF ψ θ V W sW BW (transSum ψ V W l ι e f₀ u) (MvPolynomial.rename lt Q)) = (-1) ^ degA Dw wa * clsScal χW y Λ r * ∑ k, β k * ((lieFac Dw (xiR D) wa : ℂ) * (cc (dict g).1 * mu g * rdU U (f k) (dict g).1 (dict g).2))

[def] GlobalTheory.SingleDatum.IsHalfIdem  (Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/IsInertTop.lean:26-28, dom=1)
    26| def IsHalfIdem (l : Geo.Tor.Level H) (e : AE D) : Prop :=
    27|   ∃ P : Finset (Formalism.L2.DIV.Pl D.host.E), IsIdemSum e P ∧ ∀ PP, PP ∈ P ↔ l.Mb ≤ PP.asIdeal

[def] GlobalTheory.SingleDatum.degA  (Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/IsInertTop.lean:75-76, dom=1)
    75| def degA (a : (D.host.E →+* ℂ) × ℕ → ℕ) : ℕ := ∑ τ : D.host.E →+* ℂ, ∑ j : Fin (Dw.mult τ), a (τ, j)

[def] Formalism.L2.Pj.GenLat.LevOK  (Formalism/LocalToGlobal/ProjectiveLattices/ThShort.lean:50-52, dom=1)
    50| def GenLat.LevOK (Λ : GenLat E n) (N M : ℕ) : Prop :=
    51|   Odd N ∧ M ∣ N ∧ Ideal.span {(N : 𝓞 E)} • stdLat E n ≤ Λ.Ln

[def] GlobalTheory.GoodPts.BddAll  (Development/AbelianVarietyTheory/Definitions/NonGaloisDescent/BddGood.lean:30-33, dom=1)
    30| def BddAll (la : HeightOneSpectrum (𝓞 c.F)) (κ : c.F) (f : Rul Xo c) : Prop :=
    31|   ∀ (T : CDVR) (io : c.F →+* T.Fr) (e : ℕ), OverLa la T.V io e →
    32|     ∀ y : IntFr Xo c T io, y.IsAlg → InV T (io κ * evI y f)
```

---

## PROOF CHECK

All three parts of `res:P13.S4.R10a.L12` were audited line-by-line against their Lean proofs:
- **Part (a):** Checked `GlobalTheory.LevelSeries.PinBase.baseCc_of_framePin` (`CoreConstantsEqVacuumIdentityUpToPhase.lean:168-256`), `GlobalTheory.LevelSeries.covCc_of_pinned` (`VacuumIdentityConstantsCoverOfDominantPins.lean:19-34`), and `GlobalTheory.LevelSeries.cover_dict_frameTie` (`UniformisedCoverIsDictionaryFrameCompatible.lean:19-82`). The repaired proof makes explicit: (i) `exists_ccIs_of_pair` producing initial base vacuum constants `cc`, `exists_phase` producing the unitary vacuum eigenvalue `c` of the orthonormal lattice basis `b` from `(B8)`+`(B9)` (giving output phase `ph' = c * ph_0`), and the cancellation at `X'` / `X' b^*` using `exists_witness`, `exists_genReads_of_unitAt`, `exists_theta_ne_zero`, and `frAt_of_atComp`; (ii) the three-step transport `exists_vacuumIdentityConstants_uniformisedCover` + `uniformisedCover_invPhase_constants_normalised_dominant` + `coverConstants_unique_on_dictionaryComponents` for `covCc_of_pinned`; (iii) the derivation of `relab = id`, `GoodEmb`, `IsDict`, and `FrameTie` from `C.σ₂ ∘ C.inc = T.σ₀`, `(B1)`, `(B5)`, and `(B7)` without requiring pinning.
- **Part (b):** Checked `GlobalTheory.LevelSeries.clsScal_mem_valRing` (`SplitSupportedClassScalarMemValuationRing.lean:268-394`) and `GlobalTheory.LevelSeries.chiData_chrTh_base` (`ReferenceTupleSecondSplittingCharacter.lean:19-51`). Every step matches: `referenceTuple_secondSplittingCharacter` gives `ChiData` for $\chi^{(2)}_{W,j}$ and $\chi=\mu_{0,j}\eta^{-1}$ at conductor $M=g_0g_1\mid\mathrm{bad}$; `L15(b)` and `L15(a)` yield $\mathfrak c_0$ coprime to $\bar{\mathfrak c}_0$ and $\mathrm{bad}$ and $k_0\ge1$ with $\chi^{(2)}_{W,j}(y)=\chi(\mathfrak c_0)$ and $[\Lambda:\Lambda\cap\cO_E^{n_V(j)}]=N(\mathfrak c_0)k_0^2$ coprime to $\ell$; oddness of $r=2s+1$ separates the prime-to-$\ell$ denominator from $(\chi(\mathfrak c_0)\sqrt{N(\mathfrak c_0)})^{-1}\in O$ via `L15(c)`.
- **Part (c):** Checked `GlobalTheory.LevelSeries.SerId.exists_forms_of_transSum` (`ExistsFormsThetaShortSeriesIdentity.lean:231-284`) and `GlobalTheory.ConjLatSplit.exists_conjLat_unimod_bd` (`ExistsConjLatUnimodBd.lean:28-51`). Verified that unimodularity and triviality of $\Lambda$ at $M_C$ follow from `h` supported away from $\mathrm{bad}$ with $M_C\mid\mathrm{bad}$, that `l_C.GoodAt ℓ` holds automatically for every prime $\ell$ because $M=g_0g_1\mid M_C$ with $g_0\ne g_1$ distinct odd primes and $\gcd(p_C,M)=1$, and that all consumer call sites in `res:P13.S4.R10a.L3` (lines 279 and 292 of `P13_S4_i.tex`) match the repaired statement without friction.

---

## CHANGED OR ADDED RESULTS

- **Changed:** `res:P13.S4.R10a.L12` (together with setting items `(B8)` and `(B9)` in `E:/Riemann Hypothesis/paper/tex/sections/P13_S4_i.tex`).
- **Added:** None.
