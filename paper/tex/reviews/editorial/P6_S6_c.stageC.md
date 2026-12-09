# Stage C Editorial Backlog Report: `P6_S6_c`

## SUMMARY

Processed the single assigned `NEEDS_WRITER.md` row (line 62, `[ED6_b]`, from `P6_S9_b` p2) for `P6_S6_c.tex` against verbatim `rhq.py` Lean source output and upstream sections (`P15_S5.tex`, `P6_S9_b.tex`, `P4_S3_b.tex`):

- **Part (2) (numbered existence of Weil data):** Already applied in `[ED6_b]` via `res:A.5.26`~(a) (`P15_S5.tex`), which is already cited in the proof of `res:P6.S6.R15` and in `res:P6.S6.R26.L2`~(c). Verified exact match against `P15_S5.tex`.
- **Part (1) (variant of `R18`, `R19` without cocompactness; `thetaLift_unfolding_integrated_over_family`, `Gen`, `BesL`, `JacL`):** Written and completely proved in full right after `res:P6.S6.R19`:
  - `res:P6.S6.R19.D1`: unfolds all 10 fields of `GlobalTheory.Asc.BesL`, all 5 fields of `GlobalTheory.Asc.JacL`, `BesL.per`, `JacL.per`, `JacL.perAll`, `StBF`, `StFB`, `flatS`, `flBF`, `flFB`, `handP`, `Lnk`, all 13 fields of `GlobalTheory.Asc.Gen`, all 7 admissibility clauses of `GlobalTheory.Asc.Gen.Is`, and `Gen.{lhs, ker, tot, totMeas}`.
  - `res:P6.S6.R19.L5`: proves (a) `GlobalTheory.T.thetaLift_unfolding_integrated_over_family` (= `GlobalTheory.Asc.unfold_family`) via the core quotient-height bound (`GlobalTheory.T.wittUnfoldedIntegral_le_coreQuotientHeight`), Tonelli, `res:P6.S6.R17`, and Fubini; and derives (b) the wide-sense BF unfolding variant of `res:P6.S6.R18` and (c) the wide-sense FB unfolding variant of `res:P6.S6.R19`~(a) without cocompactness (when `\varphi` is rapidly decreasing), including both the slice formula over measurable subsets `S` and the quotient-integral identities over `R_J \backslash U(W)(A)` and `R_B \backslash U(V)(A)`.
  - `res:P6.S6.R19.rem`: remark summarizing how cocompactness is replaced by rapid decrease of `\varphi` and pointing to `res:P6.S9.R06.L20`~(a), (b).
- **Compilation:** `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P6_S6_c.tex" --name P6_S6_c_stC` succeeded (`OK`, 60 pages, 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character:` lines, 0 LaTeX errors, 0 overfull boxes > 10pt in added lines, 59/59 distinct `\cref` targets resolved locally or in `label_index.tsv`, pure 7-bit ASCII, LF line endings preserved).

## ROW DISPOSITIONS

| Row line | Request | Disposition | Labels / Notes |
|---|---|---|---|
| 62 | (1) remark on the variant of R18, R19 without cocompactness; (2) numbered existence of Weil data | `WRITTEN` | (2) already applied via `res:A.5.26`~(a) (cited in `res:P6.S6.R15` and `res:P6.S6.R26.L2`~(c)); (1) written and proved in full as `res:P6.S6.R19.D1` (`BesL`, `JacL`, `Gen`, `Gen.Is`, `lhs`, `ker`, `tot`, `totMeas`, `BesL.per`, `JacL.per`, `JacL.perAll`, `StBF`, `StFB`, `flBF`, `flFB`, `handP`, `Lnk`), `res:P6.S6.R19.L5` (`thetaLift_unfolding_integrated_over_family` and wide-sense variants of `R18`, `R19`~(a)), and `res:P6.S6.R19.rem`. |

### Verbatim `rhq.py` evidence

#### `GlobalTheory.Asc.BesL`, `GlobalTheory.Asc.JacL`, and derived objects (`TowerEx.lean`)

```lean
    33| structure BesL (D : D7) (ρ : ℕ) where
    34|   V : HSp D
    35|   V₀ : HSp D
    36|   A : HSp D
    37|   L : HSp D
    38|   d : HypDec V V₀ ρ
    39|   o : OrthDec V₀ A L
    40|   ζ : Fin L.rank → D.host.E
    41|   line : IsLineVec L ζ
    42|   vA : GlobalTheory.Unf.Vol A
    43|   vN : VolN d
    44|
    45| structure JacL (D : D7) (ρ : ℕ) where
    46|   W : HSp D
    47|   W₀ : HSp D
    48|   d : HypDec W W₀ ρ
    49|   v0 : GlobalTheory.Unf.Vol W₀
    50|   vN : VolN d
    54| def BesL.per {ρ : ℕ} (B : BesL D ρ) (ψ : AddChar (AF D.host.F) ℂ) (φ : GA D B.A → ℂ) (f : GA D B.V → ℂ) : ℂ :=
    55|   besPer ψ 1 B.d B.o B.ζ B.vA.μ B.vA.𝓕 B.vN.ν B.vN.𝓝 φ f
    57| def JacL.per {ρ : ℕ} (J : JacL D ρ) (ψ : AddChar (AF D.host.F) ℂ) {L' : HSp D} (ζ' : Fin L'.rank → D.host.E) (omz : Om J.W₀ L')
    58|     (φ : GA D J.W₀ → ℂ) (f : GA D J.W → ℂ) (Φ₀ : WO J.W₀ L' → ℂ) : ℂ :=
    59|   fjSrc ψ J.d ζ' omz J.v0.μ J.v0.𝓕 J.vN.ν J.vN.𝓝 φ f Φ₀
    61| def JacL.perAll {ρ : ℕ} (J : JacL D ρ) (ψ : AddChar (AF D.host.F) ℂ) {σ : ℕ} (B : BesL D σ) (om₀ : Om B.V₀ J.W₀)
    62|     (φ : GA D B.A → ℂ) (G' : GA D J.W → ℂ) (Ξ : WO B.V₀ J.W₀ → ℂ) : ℂ :=
    63|   fjAll ψ J.d B.o B.ζ om₀ B.vA.μ B.vA.𝓕 J.v0.μ J.v0.𝓕 J.vN.ν J.vN.𝓝 φ G' Ξ
    65| abbrev StBF (ψ : AddChar (AF D.host.F) ℂ) {ρ : ℕ} (B : BesL D ρ) (J : JacL D ρ) := Step ψ B.V B.V₀ J.W J.W₀ ρ ρ
    67| abbrev StFB (ψ : AddChar (AF D.host.F) ℂ) {σ : ℕ} (J : JacL D (σ + 1)) (B : BesL D σ) := Step ψ J.W J.W₀ B.V B.V₀ (σ + 1) σ
    73| abbrev flBF {ρ : ℕ} {B : BesL D ρ} {J : JacL D ρ} (s : StBF ψ B J) : (WO B.V J.W → ℂ) → WO B.V₀ J.W₀ → ℂ :=
    74|   flatS B.d J.d s (xZero J.d) (yZero B.V₀ ρ (vecB B.o B.ζ))
    76| abbrev flFB {σ : ℕ} {J : JacL D (σ + 1)} {B : BesL D σ} (s : StFB ψ J B) : (WO J.W B.V → ℂ) → WO J.W₀ B.V₀ → ℂ :=
    77|   flatS J.d B.d s (xLast B.d (vecB B.o B.ζ)) 0
    79| def handP {σ : ℕ} {J : JacL D (σ + 1)} {B : BesL D σ} (s : StFB ψ J B) (vL : VolM D B.L.rank J.W₀.rank) (omz : Om J.W₀ B.L)
    80|     (φ : GA D J.W₀ → ℂ) (Φ₀ : WO J.W₀ B.L → ℂ) (Ξ : WO J.W₀ B.V₀ → ℂ) : GA D B.A → ℂ :=
    81|   fun h₁ => ∫ h₀ in J.v0.𝓕, φ h₀ *
    82|     contractT B.o J.W₀ vL.μ vL.𝓕 (s.om₀ (h₀, B.o.emb (h₁, 1)) Ξ) (omz (h₀, 1) Φ₀) 0 ∂J.v0.μ
    84| structure Lnk (L : HSp D) (ζ : Fin L.rank → D.host.E) (L' : HSp D) (ζ' : Fin L'.rank → D.host.E) where
    85|   τ : Matrix (Fin L.rank) (Fin L'.rank) D.host.E
    86|   map : τ *ᵥ ζ' = -ζ
    87|   norm : star ζ ⬝ᵥ L.gram *ᵥ ζ = D.host.xi0 * star D.host.xi0 * (star ζ' ⬝ᵥ L'.gram *ᵥ ζ')
```

#### `GlobalTheory.Asc.Gen`, `Gen.Is`, and `GlobalTheory.T.thetaLift_unfolding_integrated_over_family`

```lean
[structure] GlobalTheory.Asc.Gen  (Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/PartFixed.lean:18-32, dom=1)
    18| structure Gen (ψ : AddChar (AF D.host.F) ℂ) (V V₀ W : HSp D) (ρ : ℕ) (Y : Type) [MeasurableSpace Y] where
    19|   d : HypDec V V₀ ρ
    20|   χV : (AE D)ˣ →* Circle
    21|   χW : (AE D)ˣ →* Circle
    22|   om : Om V W
    23|   vS : VolM D W.rank ρ
    24|   vN : VolN d
    25|   vb : VolM D ρ V₀.rank
    26|   vU : VolU D ρ
    27|   vW : GlobalTheory.Unf.Vol W
    28|   x₀ : Matrix (Fin W.rank) (Fin ρ) D.host.E
    29|   m : Measure Y
    30|   g : Y → GA D V₀
    31|   Th : Y → GA D V → ℂ

    38| structure Is : Prop where
    39|   weil : IsWeilDatumO ψ V W a.χV a.χW a.om
    40|   base : IsBase W a.x₀
    41|   sfin : SFinite a.m
    42|   g : Continuous a.g
    43|   th : ∀ y, IsTh ψ a.d W a.x₀ (a.Th y)
    44|   cont : Continuous fun p : Y × flagN a.d => a.Th p.1 p.2.1
    45|   small : ∃ M : Y → ℝ, Measurable M ∧ (∀ y, ∀ n ∈ flagN a.d, ‖a.Th y n‖ ≤ M y) ∧
    46|     ∀ k : ℕ, Integrable (fun y => M y * quotHeight V₀ (a.g y) ^ k) a.m

    48| def lhs (G : GA D W → ℂ) (Φ : WO V W → ℂ) : ℂ :=
    49|   ∫ y, (∫ n in a.vN.𝓝, a.Th y n.1 * liftS a.om a.vW.μ a.vW.𝓕 G Φ (n.1 * a.d.emb0 (a.g y)) ∂a.vN.ν) ∂a.m
    51| def ker (G : GA D W → ℂ) (Φ : WO V W → ℂ) (h : GA D W) : ℂ :=
    52|   G h * ∫ y, fl ψ a.d W a.vS a.vb a.vU (a.Th y) (rat a.x₀) (a.om (a.d.emb0 (a.g y), h) Φ) ∂a.m
    54| def tot (G : GA D W → ℂ) (Φ : WO V W → ℂ) (p : (GA D W × Y) × UX D ρ × Mx D ρ V₀.rank) : ℂ :=
    55|   G p.1.1 * flFun ψ a.d W a.vS (a.Th p.1.2) (rat a.x₀) (a.om (a.d.emb0 (a.g p.1.2), p.1.1) Φ) p.2.1 p.2.2
    57| def totMeas (𝓑 : Set (GA D W)) : Measure ((GA D W × Y) × UX D ρ × Mx D ρ V₀.rank) :=
    58|   ((a.vW.μ.restrict 𝓑).prod a.m).prod (a.vU.ν.prod (a.vb.μ.restrict a.vb.𝓕))

[theorem] GlobalTheory.T.thetaLift_unfolding_integrated_over_family  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/ThetaLiftUnfoldingIntegratedOverFamilyStatement.lean:11-13, dom=17)
    11| theorem _root_.GlobalTheory.T.thetaLift_unfolding_integrated_over_family : ∀ (D : D7) (ψ : AddChar (AF D.host.F) ℂ) (V V₀ W : HSp D) (ρ : ℕ) (Y : Type) [TopologicalSpace Y] [SecondCountableTopology Y] [MeasurableSpace Y] [BorelSpace Y] (a : Gen ψ V V₀ W ρ Y), a.Is → ∀ (G : GA D W → ℂ) (Φ : WO V W → ℂ), RapidDec W G → IsThetaFunO ψ V W Φ → ∀ 𝓑 : Set (GA D W), IsFundamentalDomain (GQ W ⊓ Rgrp W (rat a.x₀) : Subgroup (GA D W)) 𝓑 a.vW.μ → Integrable (a.tot G Φ) (a.totMeas 𝓑) ∧ IntegrableOn (a.ker G Φ) 𝓑 a.vW.μ ∧ a.lhs G Φ = ∫ p, a.tot G Φ p ∂(a.totMeas 𝓑) ∧ ∀ S : Set (GA D W), MeasurableSet S → ∫ h in 𝓑 ∩ S, a.ker G Φ h ∂a.vW.μ = ∫ p in {p | p.1.1 ∈ S}, a.tot G Φ p ∂(a.totMeas 𝓑) := by
    12|   first | exact @GlobalTheory.Asc.unfold_family | exact GlobalTheory.Asc.unfold_family | (intros; apply GlobalTheory.Asc.unfold_family <;> assumption)
```

#### Core quotient-height bound and wide-sense BF/FB applications

```lean
[theorem] GlobalTheory.T.wittUnfoldedIntegral_le_coreQuotientHeight  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/WittUnfoldedIntegralLeCoreQuotientHeightStatement.lean:11-13, dom=8)
    11| theorem _root_.GlobalTheory.T.wittUnfoldedIntegral_le_coreQuotientHeight : ∀ (D : D7) (ψ : AddChar (AF D.host.F) ℂ) (V V₀ W : HSp D) (ρ : ℕ) (d : HypDec V V₀ ρ) (χV χW : (AE D)ˣ →* Circle) (om : Om V W), IsWeilDatumO ψ V W χV χW om → ∀ (vS : VolM D W.rank ρ) (vb : VolM D ρ V₀.rank) (vU : VolU D ρ) (vW : GlobalTheory.Unf.Vol W) (x₀ : Matrix (Fin W.rank) (Fin ρ) D.host.E), IsBase W x₀ → ∀ (G : GA D W → ℂ) (Φ : WO V W → ℂ), RapidDec W G → IsThetaFunO ψ V W Φ → ∀ 𝓑 : Set (GA D W), IsFundamentalDomain (GQ W ⊓ Rgrp W (rat x₀) : Subgroup (GA D W)) 𝓑 vW.μ → ∃ (C : ℝ) (A : ℕ), ∀ g : GA D V₀, ∫⁻ h in 𝓑, ‖G h‖ₑ * ∫⁻ u, ∫⁻ b in vb.𝓕, ‖d.mixS W ψ vS.μ vS.𝓕 (om (d.emb0 g, h) Φ) (rat x₀ ⬝ u.1.1) (rat x₀ ⬝ b)‖ₑ ∂vb.μ ∂vU.ν ∂vW.μ ≤ ENNReal.ofReal (C * quotHeight V₀ g ^ A)

[theorem] GlobalTheory.T.besselMean_period_converges_continuous  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/BesselMeanPeriodConvergesContinuousStatement.lean:11-13, dom=17)
    11| theorem _root_.GlobalTheory.T.besselMean_period_converges_continuous : ∀ (D : D7) (ψ : AddChar (AF D.host.F) ℂ) (ρ : ℕ) (B : BesL D ρ) (J : JacL D ρ) (s : StBF ψ B J), ∀ (φ : GA D B.A → ℂ) (G : GA D J.W → ℂ) (Φ : WO B.V J.W → ℂ), RapidDec B.A φ → RapidDec J.W G → IsThetaFunO ψ B.V J.W Φ → (∀ h, AbsConv J.v0.μ J.v0.𝓕 J.vN.ν J.vN.𝓝 (fjAllFun ψ J.d B.o B.ζ s.om₀ B.vA.μ B.vA.𝓕 φ (rTrans h G) (flBF s (s.om (1, h) Φ)))) ∧ Continuous fun h => J.perAll ψ B s.om₀ φ (rTrans h G) (flBF s (s.om (1, h) Φ))

[theorem] GlobalTheory.T.besselPeriod_handedFunction_converges_continuous  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/BesselPeriodHandedFunctionConvergesContinuousStatement.lean:11-13, dom=10)
    11| theorem _root_.GlobalTheory.T.besselPeriod_handedFunction_converges_continuous : ∀ (D : D7) (ψ : AddChar (AF D.host.F) ℂ) (σ : ℕ) (J : JacL D (σ + 1)) (B : BesL D σ) (s : StFB ψ J B), ∀ (vL : VolM D B.L.rank J.W₀.rank) (χ χz : (AE D)ˣ →* Circle) (omz : Om J.W₀ B.L), IsWeilDatumO ψ J.W₀ B.L χ χz omz → ∀ (φ : GA D J.W₀ → ℂ) (G : GA D B.V → ℂ) (Φ₀ : WO J.W₀ B.L → ℂ) (Φ : WO J.W B.V → ℂ), RapidDec J.W₀ φ → RapidDec B.V G → IsThetaFunO ψ J.W₀ B.L Φ₀ → IsThetaFunO ψ J.W B.V Φ → (∀ h, AbsConv B.vA.μ B.vA.𝓕 B.vN.ν B.vN.𝓝 (besFun ψ 1 B.d B.o B.ζ (handP s vL omz φ Φ₀ (flFB s (s.om (1, h) Φ))) (rTrans h G))) ∧ Continuous fun h => B.per ψ (handP s vL omz φ Φ₀ (flFB s (s.om (1, h) Φ))) (rTrans h G)
```

## CHANGED OR ADDED RESULTS

res:P6.S6.R19.D1
res:P6.S6.R19.L5
res:P6.S6.R19.rem

## LEDGER IMPACT

none
