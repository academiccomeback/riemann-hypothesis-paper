# Referee 3 Report for `P8_S6_a`

Independent blind-unfolding Pass 3 referee audit (`2026-12-05`). Blind Lean unfoldings were written to `E:/Riemann Hypothesis/paper/tex/build/scratch_ref3_P8_S6_a/blind_lean_notes.md` strictly before reading `P8_S6_a.closure.md`, `CLOSURE (PASS 3)` of `P8_S6_a.evidence.md`, or the printed statements in `P8_S6_a.tex`. All 10 results in the Pass 3 diff/report union were audited (`res:P8.S6.R05.L18`--`L25`, `res:P8.S6.R05.L6`, `res:P8.S6.R05.L7`), together with `rem:P8.S6.R05.ledger`.

Mechanical diff check (`before_pass3/P8_S6_a.tex` vs repaired `sections/P8_S6_a.tex`): 0 deleted non-Ledger labels, 0 lost `\Origin`/`\Lean` lines, 133/133 new `\LeanRef`s and 118/118 new `\Lean` block tokens verified in Lean, 0 missing `\cref` targets, 0 non-ASCII bytes, CRLF preserved. Build `P8_S6_a_g`: OK, 58 pages, 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character` lines, 0 new overfull boxes > 10pt (1 pre-existing 53pt display in `L15`).

## STATEMENT AUDIT

Verdicts describe the Pass 3 closer's text **before** referee repair.

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| `res:P8.S6.R05.L18` | `GlobalTheory.T.covolume_referenceLattice_stabiliser_bounds` | `WRONG` (`blocker`) | Used $\mathrm{leb}_{R_0}(k,r_S,j_N,\beta)$, "real points", and "strict fundamental set" without defining them prior to `L18`. | Added preparatory paragraph *Normal-form unipotent coordinates and stabiliser measures* before `L18` defining $G_{\mathrm{std}}$, $R_{k,r_S}(\gamma)$, $u_{\mathrm{emb}}(u)$, $p(B,s,t)$, $\mathrm{leb}_N$, $\mathrm{leb}_{R_0}(k,r_S,j,\beta)$, scale-$s$ normal-form stabiliser measures, real points, and strict fundamental sets; updated `L18` statement accordingly. |
| `res:P8.S6.R05.L19` | `GlobalTheory.T.integralUnipotent_covolume_finite_bounded` | `WRONG` (`blocker`) | Used undefined $\mathrm{leb}_N$ in (a) and forward-referenced "scale-$1$ normal-form stabiliser measure" in (b) before its definition (which also omitted the mandatory `IsNormal0` clause $\beta_a=\beta_b\iff a\ge j$ for $b\ge j$ and left $\tau$-dependence of $\beta'_\tau$ unclear). | Referenced the complete definitions placed before `L18` and explicitly noted in (b) that the normal-form exponents $\beta'_\tau$ may depend on $\tau$. |
| `res:P8.S6.R05.L20` | `GlobalTheory.T.termAmplitude_le_covolume_localAmplitudes` | `WRONG` (`blocker`) | Symbol clash on $\Phi_\tau$ (coordinate map $V\to\C^{2r_S+k+1}$ in `L14`/`L18`/`L19` vs local Bessel function $M_{2r_S+k+1}(\C)\to W_\tau$ in `L20`); left $W_\tau$, $\nu_{S,\tau}$, and $R_\tau(\gamma_\tau^{-1})$ unintroduced in `L20`; omitted the non-integrable Bochner integral $=0$ totality convention. | Renamed the local Bessel function to $\Phi^{\mathrm{loc}}_\tau$ (also in `L6` Step 1), explicitly introduced $W_\tau$, $\nu_{S,\tau}$, and $R_\tau(\gamma_\tau^{-1})$, and added the Bochner totality convention in `L20`. |
| `res:P8.S6.R05.L21` | `GlobalTheory.T.fibreVolume_normalFormStabiliser` | `WRONG` (`blocker`) | Preceding definition of scale-$s$ normal-form stabiliser measure omitted the required `IsNormal0` clause $\beta_a=\beta_b\iff a\ge j$ whenever $b\ge j$; used undefined $\mathrm{leb}_N$/$\mathrm{leb}_{R_0}$; defined $\mathcal P^+$ using $x^{-1}(\dots)$ instead of the linear preimage $\{v:xv\in\dots\}$ for arbitrary $x\in M_{2r_S+k+1}(\C)$. | Moved complete stabiliser-measure definition (with $\beta_a=\beta_b\iff a\ge j$ for $b\ge j$) before `L18`, replaced $x^{-1}(\dots)$ by $\{v\in\C^{2r_S+k+1}:xv\in H_{\rm com}+X_{\rm std}\}$ in $\mathcal P^+$, and cross-referenced the complete definitions in `L21`. |
| `res:P8.S6.R05.L22` | `GlobalTheory.T.amplitude_hsNorm_le_degreeBound_realPlace` | `WRONG` (`blocker`) | Inherited the incomplete scale-$s$ normal-form stabiliser measure definition (missing $\beta_a=\beta_b\iff a\ge j$ for $b\ge j$) and undefined $\mathrm{leb}_N$; omitted the integrability / Bochner-$0$ totality convention on $J(\nu_R,\gamma)$. | Referenced the complete definitions placed before `L18` and added the explicit integrability / Bochner-$0$ convention note in `L22`. |
| `res:P8.S6.R05.L6` | `GlobalTheory.TypeAsm.AmpP` | `EXACT` | Statement unchanged in Pass 3; matches `AmpP` / `AmpAt` / `k2a` with exact quantifier order. | None on statement (proof Step 1 updated). |
| `res:P8.S6.R05.L23` | `GlobalTheory.T.hermFrame_weightSum_sameDatum_le` | `DEVIATION` (`major`) | Omitted the explicit hypothesis `finite-dimensional` on the freshly quantified hermitian space $(V,h)$ (required by `[FiniteDimensional K V]` and by $\dim_E W_N^{\mathrm t}$ in the exponent). Adding $g_I(N,g,\Lambda)\ge 1$ is a correctly proved stronger form. | Added "finite-dimensional" to $(V,h)$ in the preparatory paragraph and in `L23`. |
| `res:P8.S6.R05.L24` | `GlobalTheory.T.sum_frameClassWeights_le_datumBound` | `DEVIATION` (`major`) | Quantified $x\in\N$ while the preceding paragraph defined $\mathrm{dat}(\dots;x)$ only for $x\ge 1$ (harmless since $A\ne\emptyset$ and $\mathrm{Term}$ force $x\ge 1$), and restricted $\Lambda$ to an $\cO_E$-lattice whereas Lean accepts any $\cO_E$-submodule $\Lambda\subseteq V$ (also forced when $A\ne\emptyset$). | Extended $\mathrm{dat}(\dots;x)$ to $x\in\N$ (with $y/0:=0$), allowed an $\cO_E$-submodule $\Lambda\subseteq V$ in `L24`, and noted in `L24` that the hypotheses force $\Lambda$ to be a unimodular lattice and $x\ge 1$. |
| `res:P8.S6.R05.L25` | `GlobalTheory.TypeAsm.perRowC` | `DEVIATION` (`major`) | Restricted $\Lambda$ to an $\cO_E$-lattice and defined $\mathrm{Trip}(L_0;x,x')$ only for an integral lattice $L_0\subset W$ (leaving $S=\emptyset$ with non-lattice $\Lambda$ outside the stated domain), whereas Lean's `PerRowC`/`IsDat`/`Trip` allow any $\cO_E$-submodule $\Lambda\subseteq V$ and $L_0\subseteq W$. | Extended $L_\Lambda$, `IsDat`, and $\mathrm{Trip}(L_0;x,x')$ to arbitrary $\cO_E$-submodules $\Lambda\subseteq V$, $L_0\subseteq W$ (with discriminant $[L_0^\vee:L_0^\vee\cap L_0]$ and infinite index read as $0$), and changed $\Lambda$ in `L25` to an $\cO_E$-submodule. |
| `res:P8.S6.R05.L7` | `GlobalTheory.TypeAsm.PairsP` | `EXACT` | Statement unchanged in Pass 3; matches `PairsP` / `PairsAt` (with $C_p=16$ a correctly proved stronger form). | None. |

### Verbatim `rhq.py` evidence for every `DEVIATION` and `WRONG`

#### `res:P8.S6.R05.L18`
```lean
[theorem] GlobalTheory.T.covolume_referenceLattice_stabiliser_bounds  (Development/AbelianVarietyTheory/Proofs/FlagMeasures/CovolumeReferenceLatticeStabiliserBoundsStatement.lean:10-12, dom=194)
    10| theorem _root_.GlobalTheory.T.covolume_referenceLattice_stabiliser_bounds : ∀ (K V : Type) [Field K] [NumberField K] [StarRing K] [AddCommGroup V] [Module K V] [FiniteDimensional K V] [Module (𝓞 K) V] [IsScalarTower (𝓞 K) K V] (H : HermSpace K V), Formalism.HermitianLatticesTheory.IsCMUnram K → ∀ (r : ℕ), ∀ (N : NF H r) (k : ℕ) (ι : Type) [Fintype ι] (σ : ι → (K →+* ℂ)) (β : Fin r → ℕ) (Φ : ι → V → Fin (2 * r + k + 1) → ℂ) (z z' : ι → Fin (2 * r + k + 1) → ℂ) (g : ι → Mat k r), IsPlaces σ → Module.finrank K V = 2 * r + k + 1 → (∀ v, IsFrameOf N k (σ v) (2 * Formalism.HermitianLatticesTheory.vInv K) β (Φ v) (z v) (z' v) (g v)) → (Ideal.absNorm N.𝔡 : ℝ) = (2 * Formalism.HermitianLatticesTheory.vInv K) ^ (2 * Fintype.card ι) → 1 ≤ Formalism.HermitianLatticesTheory.vInv K → ∀ L : Submodule (𝓞 K) V, IsUnimodMod H L (uPerp N.F N.F') (II N.F N.F') → N.F.z ∈ L → ∃ Ω : Set (ι → Mt k r), IsFund (realPts Φ (N.Gam (N.Ref L) : Set (V ≃ₗ[K] V))) (RP k r g) Ω ∧ ENNReal.ofReal (Formalism.HermitianLatticesTheory.vInv K ^ (k * (r - N.j) * Fintype.card ι) / (8 * Formalism.HermitianLatticesTheory.vInv K) ^ (2 * (r + 1) ^ 2 * Fintype.card ι)) ≤ Measure.pi (fun _ : ι => lebR0 k r N.j β) Ω ∧ Measure.pi (fun _ : ι => lebR0 k r N.j β) Ω ≤ ENNReal.ofReal (Formalism.HermitianLatticesTheory.vInv K ^ (k * (r - N.j) * Fintype.card ι) * (8 * Formalism.HermitianLatticesTheory.vInv K) ^ (2 * (r + 1) ^ 2 * Fintype.card ι))

[def] GlobalTheory.Amp.rEl  (Development/AbelianVarietyTheory/Definitions/SemilocalFrames/IsNormalFormStabilizerMeasure.lean:47-48, dom=1)
    47| def rEl (k r j : ℕ) (β : Fin r → ℕ) (q : (UTin β → ℂ) × PTop k r j) : Mat k r := uEmb k r (upperIn β q.1) * pTop k r j q.2

[def] GlobalTheory.Amp.lebR0  (Development/AbelianVarietyTheory/Definitions/SemilocalFrames/IsNormalFormStabilizerMeasure.lean:51-52, dom=1)
    51| def lebR0 (k r j : ℕ) (β : Fin r → ℕ) : Measure (Mt k r) :=
    52|   (volume : Measure ((UTin β → ℂ) × PTop k r j)).map fun q => Matrix.of.symm (rEl k r j β q)

[def] GlobalTheory.DegVol.IsFund  (Development/AbelianVarietyTheory/Definitions/SemilocalFrames/IsFundOne.lean:32-34, dom=1)
    32| def IsFund {ι : Type} {k r : ℕ} (Γ R Ω : Set (ι → Mt k r)) : Prop :=
    33|   MeasurableSet Ω ∧ ∀ x ∈ R, ∃! m, m ∈ Γ ∧ mulP m x ∈ Ω
```

#### `res:P8.S6.R05.L19`
```lean
[theorem] GlobalTheory.T.integralUnipotent_covolume_finite_bounded  (Development/AbelianVarietyTheory/Proofs/FlagMeasures/IntegralUnipotentCovolumeFiniteBoundedStatement.lean:6-8, dom=55)
     6| theorem _root_.GlobalTheory.T.integralUnipotent_covolume_finite_bounded : GlobalTheory.TypeAsm.CovNC

[def] GlobalTheory.TypeAsm.CovNC  (Development/AbelianVarietyTheory/Definitions/SemilocalFrames/RowsMeanC.lean:166-168, dom=1)
   166| def CovNC : Prop :=
   167|   ∀ (D : D7) (large₂ : SizeData₂ D) (X : HidaSetting D) (Y : Full X) (u : D.what₂.Word) (C : Choice X 1), Std D large₂ →
   168|     covN C Y u ≠ ⊤ ∧ 1 ≤ (covN C Y u).toReal * lossV D

[def] GlobalTheory.TypeAsm.CovTC  (Development/AbelianVarietyTheory/Definitions/SemilocalFrames/RowsMeanC.lean:159-165, dom=1)
   159| def CovTC : Prop :=
   160|   ∀ (D : D7) (large₂ : SizeData₂ D) (X : HidaSetting D) (Y : Full X) (u : D.what₂.Word) (C : Choice X 1), Std D large₂ →
   161|     ∀ (t : GT Y u) N, AdT t N → ∀ (μ : D.what₂.Tau → Measure (Formalism.QuantumDeterminants.Mt D.R.k D.R.rS)) (K : Set X.B.I.Ginf),
   162|       (∀ τ, GlobalTheory.Amp.IsNormalFormStabilizerMeasure D.R.k D.R.rS N.j_le (zB X (C.Qi τ) u τ) (zB X (C.Qi τ) u τ) (gamT C t τ)⁻¹ 1 (μ τ)) → FundR t K →
   163|       Measure.pi μ (trI C '' K) ≤
   164|         ENNReal.ofReal (N.om t.lam * (D.host.v ^ (D.R.k * (D.R.rS - N.j) * D.R.f) * lossV D))

[def] GlobalTheory.Amp.lebN  (Development/AbelianVarietyTheory/Definitions/SemilocalFrames/UpperOff.lean:50-52, dom=1)
    50| def lebN (k r : ℕ) : Measure (Mt k r) :=
    51|   (volume : Measure ((UT r → ℂ) × PPar k r)).map fun q => Matrix.of.symm (uEmb k r (upper q.1) * pOf k r q.2)
```

#### `res:P8.S6.R05.L20`
```lean
[theorem] GlobalTheory.T.termAmplitude_le_covolume_localAmplitudes  (Development/AbelianVarietyTheory/Proofs/FlagMeasures/TermAmplitudeLeCovolumeLocalAmplitudesStatement.lean:6-8, dom=57)
     6| theorem _root_.GlobalTheory.T.termAmplitude_le_covolume_localAmplitudes : GlobalTheory.TypeAsm.FactC

[def] GlobalTheory.TypeAsm.FactC  (Development/AbelianVarietyTheory/Definitions/SemilocalFrames/ConstC.lean:47-55, dom=1)
    47| def FactC : Prop :=
    48|   ∀ (D : D7) (X : HidaSetting D) (Y : Full X) (u : D.what₂.Word) (C : Choice X 1) (hB : WuBessel C), GoodLoc C hB →
    49|     covN C Y u ≠ ⊤ → ∀ (t : GT Y u), t.relevant →
    50|     ∀ (μ ν : D.what₂.Tau → Measure (Formalism.QuantumDeterminants.Mt D.R.k D.R.rS)) (K : Set X.B.I.Ginf),
    51|     (∀ τ, SigmaFinite (μ τ) ∧ IsHaarOn (Rset D.R.k D.R.rS (gamT C t τ)⁻¹) (μ τ) ∧ SigmaFinite (ν τ) ∧
    52|       ν τ {x | Matrix.of x ∉ Formalism.QuantumDeterminants.UH (Formalism.QuantumDeterminants.Hpk D.R.k D.R.rS)} = 0 ∧
    53|       IsQuotMeas (muGB X (C.Q τ) (C.Qi τ) τ) ((μ τ).map (Formalism.QuantumDeterminants.conjM (gamT C t τ)⁻¹)) (ν τ)) → FundR t K →
    54|     ‖(Y.tO u u).vec t‖ * (covN C Y u).toReal ≤ Formalism.L2.SG.TermOp.wt t * ((Measure.pi μ (trI C '' K)).toReal *
    55|       ∏ τ, Real.sqrt (hsNormSq ((locS hB u u τ).J (ν τ) (gamT C t τ))))
```

#### `res:P8.S6.R05.L21` and `res:P8.S6.R05.L22`
```lean
[def] GlobalTheory.Amp.IsNormal0  (Development/AbelianVarietyTheory/Definitions/SemilocalFrames/IsNormalFormStabilizerMeasure.lean:26-32, dom=1)
    26| def IsNormal0 (k r : ℕ) {j : ℕ} (hj : j ≤ r) (β : Fin r → ℕ) (c : ℂ) (z z' : Fin (2 * r + k + 1) → ℂ) (g : Mat k r) : Prop :=
    27|   g ∈ GG k r ∧ ‖c‖ = 1 ∧ g *ᵥ z' = c • z ∧ Monotone β ∧
    28|     (∀ a b : Fin r, j ≤ b.val → (β a = β b ↔ j ≤ a.val)) ∧
    29|     (∀ a : Fin r, a.val < j → g⁻¹ *ᵥ bvec (eI k r a) ∈ XstJ k r j ∧ g *ᵥ bvec (eI k r a) ∈ XstJ k r j) ∧
    30|     (∀ a : Fin r, j ≤ a.val → g *ᵥ bvec (eI k r a) = c • bvec (eI k r a) ∧ g *ᵥ bvec (esI k r a) = c • bvec (esI k r a)) ∧
    31|     BlockAnti (fun a : Fin j => β (Fin.castLE hj a)) ((Zr k r g).submatrix (Fin.castLE hj) (Fin.castLE hj))

[def] GlobalTheory.Amp.IsNormalFormStabilizerMeasure  (Development/AbelianVarietyTheory/Definitions/SemilocalFrames/IsNormalFormStabilizerMeasure.lean:54-57)
    54| def IsNormalFormStabilizerMeasure (k r : ℕ) {j : ℕ} (hj : j ≤ r) (z z' : Fin (2 * r + k + 1) → ℂ) (γ : Mat k r) (s : ℝ) (μR : Measure (Mt k r)) : Prop :=
    55|   inWb k r z ∧ inWb k r z' ∧ 0 < Tz k r z ∧
    56|     ∃ n₁ ∈ Nset k r, ∃ n₂ ∈ Nset k r, ∃ (g₀ : Mat k r) (β : Fin r → ℕ) (c : ℂ), IsNormal0 k r hj β c z z' g₀ ∧
    57|       γ = n₁ * g₀ * n₂ ∧ μR = (ENNReal.ofReal s • lebR0 k r j β).map (conjM n₂⁻¹)

[def] GlobalTheory.Amp.Ppos  (Development/AbelianVarietyTheory/Definitions/SemilocalFrames/UpperOff.lean:77-81, dom=1)
    77| def Ppos (k r : ℕ) (z z' : Fin (2 * r + k + 1) → ℂ) (γ x : Mat k r) :
    78|     Submodule ℂ (EuclideanSpace ℂ (Fin (2 * r + k + 1))) :=
    79|   (LinearMap.ker (Matrix.toLin' (Hpk k r - 1)) ⊓ (Hcom k r z z' γ ⊔ Xsp k r).comap (Matrix.toLin' x)).comap
    80|     (WithLp.linearEquiv 2 ℂ (Fin (2 * r + k + 1) → ℂ)).toLinearMap

[theorem] GlobalTheory.T.fibreVolume_normalFormStabiliser  (Development/AbelianVarietyTheory/Proofs/FlagMeasures/FibreVolumeNormalFormStabiliserStatement.lean:7-9, dom=183)
     7| theorem _root_.GlobalTheory.T.fibreVolume_normalFormStabiliser : ∀ (k r j : ℕ) (hj : j ≤ r) (z z' : (Fin (2 * r + k + 1) → ℂ)), ∀ (γ : Mat k r) (De s : ℝ) (μR : Measure (Mt k r)), 1 ≤ j → j + 2 ≤ k → DeOK k r z z' γ De → 0 < s → IsNormalFormStabilizerMeasure k r hj z z' γ s μR → ∀ g₁ ∈ GG k r, lebN k r {n | Yj k r hj z z' γ (Matrix.of n * g₁) = 0} = 0 ∧ ∀ φ, SubCut (GG k r) μR φ → ∀ R₀ y : ℝ, 1 ≤ R₀ → 0 < y → ∫⁻ n, φ (rmulM g₁ n) * (Eset0 k r hj z z' γ R₀ y).indicator 1 (rmulM g₁ n) ∂(lebN k r) ≤ ENNReal.ofReal (fibVol0 k r j R₀ De y / s)

[theorem] GlobalTheory.T.amplitude_hsNorm_le_degreeBound_realPlace  (Development/AbelianVarietyTheory/Proofs/FlagMeasures/AmplitudeHsNormLeDegreeBoundRealPlaceStatement.lean:8-10, dom=294)
     8| theorem _root_.GlobalTheory.T.amplitude_hsNorm_le_degreeBound_realPlace : ∀ (D : D7) (τ : D.what₂.Tau) (w w' : D.what₂.Word) (θ : ℝ) (W : LocW D.R.k D.R.rS) (lam : Fin (2 * D.R.rS + D.R.k + 1) → ℝ) (A : LocS W), 0 < D.host.v → 0 < θ → 0 < Tr D w → 0 < Tr D w' → GoodW D τ w w' θ W → GoodS D lam A → ∀ (j : ℕ) (hj : j ≤ D.R.rS) (q : ℕ) (γ : Mat D.R.k D.R.rS) (s H₁ De : ℝ) (μR νR : Measure (Mt D.R.k D.R.rS)), 1 ≤ j → j + 2 ≤ D.R.k → 16 * D.R.rS ^ 3 + 4 * D.R.rS + 2 ≤ q → 0 < s → 1 ≤ H₁ → TailBd W.z W.νS A.Φ q H₁ → TailBd W.z' W.νS' A.Φ' q H₁ → DeOK D.R.k D.R.rS W.z W.z' γ De → IsNormalFormStabilizerMeasure D.R.k D.R.rS hj W.z W.z' γ s μR → IsQuotMeas W.μG μR νR → Real.sqrt (hsNormSq (A.J νR γ)) ≤ Real.sqrt (Module.finrank ℂ W.Wp) * (((2 * D.host.v) ^ (-((D.R.rS : ℝ) * D.R.k)) * θ * 2 ^ (D.R.rS * (D.R.k + 1) + D.R.rS * (D.R.rS - 1))) / s * degBd D.R.k D.R.rS j q H₁ De (Dj D.R.k D.R.rS hj W.z W.z' γ) (sgV D.R.k D.R.rS W.z W.z' γ H₁))
```

#### `res:P8.S6.R05.L23`, `res:P8.S6.R05.L24`, and `res:P8.S6.R05.L25`
```lean
[theorem] GlobalTheory.T.hermFrame_weightSum_sameDatum_le  (Development/AbelianVarietyTheory/Proofs/FlagMeasures/HermFrameWeightSumSameDatumLeStatement.lean:11-13, dom=374)
    11| theorem _root_.GlobalTheory.T.hermFrame_weightSum_sameDatum_le : ∀ (K V : Type) [Field K] [NumberField K] [StarRing K] [AddCommGroup V] [Module K V] [FiniteDimensional K V] [Module (𝓞 K) V] [IsScalarTower (𝓞 K) K V] (H : HermSpace K V), Formalism.HermitianLatticesTheory.IsCMUnram K → ∀ (r : ℕ) (N : NF H r), ∀ (g : ℕ) (Λ : Submodule (𝓞 K) V), 1 ≤ g → N.IsTerm g Λ → N.omSum (fun Λ' => N.IsTerm g Λ' ∧ N.SameDat g Λ Λ') ≤ ENNReal.ofReal ((N.Del / N.gI g Λ) ^ ((Module.finrank K N.Wt : ℝ) / 2) * N.Del ^ (cf K + 2) * (N.Db * N.Del * N.NT) ^ (10000 * (r + 1) ^ 3))

[theorem] GlobalTheory.T.sum_frameClassWeights_le_datumBound  (Development/AbelianVarietyTheory/Proofs/FlagMeasures/SumFrameClassWeightsLeDatumBoundStatement.lean:23-25, dom=454)
    23| theorem _root_.GlobalTheory.T.sum_frameClassWeights_le_datumBound : ∀ (D : D7) (large₂ : SizeData₂ D) (X : HidaSetting D) (Y : Full X) (u : D.what₂.Word), Std D large₂ → ∀ (W : Submodule D.host.E (VS D).V) (HW : Formalism.HermitianLatticeCounting.S6.HermSpace D.host.E W), GlobalTheory.DegAsm.IsEmb (F0 X u) HW W.subtype → ∀ (Λ : Submodule (𝓞 D.host.E) (VS D).V) (j x : ℕ) (δ : ℕ → D.host.E) (d : Submodule (𝓞 D.host.E) W × Submodule (𝓞 D.host.E) (W × W)) (N : GTu Y u → GlobalTheory.DegCnt.NF (HV D) D.R.rS) (A : Finset (GTu Y u)), A.Nonempty → (∀ t ∈ A, t ∈ relSet Y u ∧ t.lam = Λ ∧ jT t = j ∧ labT t = δ ∧ AdT t (N t) ∧ (N t).IsTerm (gS D) Λ ∧ (N t).gI (gS D) Λ = x ∧ GlobalTheory.DegAsm.datOf (F0 X u) (Ft t) W.subtype (gS D) Λ = d) → ∑ b ∈ A.image (frCls Λ), clsOm Y u Λ b ≤ GlobalTheory.DegAsm.datBd D.host.E D.R.k D.R.rS (k2Del D j δ) (DbL D j δ) (NT D u) x

[def] GlobalTheory.TypeAsm.PerRowC  (Development/AbelianVarietyTheory/Definitions/SemilocalFrames/PerRowC.lean:56-67, dom=1)
    56| def PerRowC : Prop :=
    57|   ∀ (D : D7) (large₂ : SizeData₂ D) (X : HidaSetting D) (Y : Full X) (u : D.what₂.Word), Std D large₂ →
    58|     ∀ (W : Submodule D.host.E (VS D).V) (HW : Formalism.HermitianLatticeCounting.S6.HermSpace D.host.E W), GlobalTheory.DegAsm.IsEmb (F0 X u) HW W.subtype →
    59|     ∀ (Λ : Submodule (𝓞 D.host.E) (VS D).V) (j' j'' : ℕ) (δ' δ'' : ℕ → D.host.E) (S : Finset (GTu Y u × GTu Y u)),
    60|       (∀ p ∈ S, p ∈ (Y.tO u u).allPairs (relSet Y u) ∧ p.1.lam = Λ ∧ jT p.1 = j' ∧ jT p.2 = j'' ∧ labT p.1 = δ' ∧
    61|         labT p.2 = δ'') →
    62|       ENNReal.ofReal (∑ p ∈ S, wRow D (X.Fu u) p.1.lam' * (omT p.1 * omT p.2)) ≤
    63|         ∑ x ∈ Finset.Icc 1 ⌊k2Del D j' δ'⌋₊, ∑ x' ∈ Finset.Icc 1 ⌊k2Del D j'' δ''⌋₊,
    64|           (((GlobalTheory.DegCnt.Trip HW (gS D) (GlobalTheory.DegAsm.lat0 (F0 X u) W.subtype Λ) D.R.rS x x').encard : ℕ∞) : ℝ≥0∞) *
    65|             ENNReal.ofReal (GlobalTheory.DegAsm.datBd D.host.E D.R.k D.R.rS (k2Del D j' δ') (DbL D j' δ') (NT D u) x *
    66|               GlobalTheory.DegAsm.datBd D.host.E D.R.k D.R.rS (k2Del D j'' δ'') (DbL D j'' δ'') (NT D u) x')

[def] GlobalTheory.DegCnt.IsDat  (Development/AbelianVarietyTheory/Definitions/SemilocalFrames/NormalFormDualOrthogonalLast.lean:127-131, dom=1)
   127| def IsDat (H : HermSpace K V) (g : ℕ) (L₀ : Submodule (𝓞 K) V) (j x : ℕ)
   128|     (d : Submodule (𝓞 K) V × Submodule (𝓞 K) (V × V)) : Prop :=
   129|   GlobalTheory.Mass.IsIntLat H.B.flip d.1 ∧ GlobalTheory.Mass.discN H.B.flip d.1 = GlobalTheory.Mass.discN H.B.flip L₀ ∧
   130|     IsModIso H (g : 𝓞 K) d.1 L₀ d.2 ∧ idx L₀ (fixLat d.2) = x ∧ GenBy L₀ (fixLat d.2) j

[def] GlobalTheory.Mass.discN  (Development/AbelianVarietyTheory/Definitions/SemilocalFrames/ChartGen.lean:104-105, dom=1)
   104| def discN (h : V →ₗ⋆[K] V →ₗ[K] K) (M : Submodule R V) : ℕ := idxN (Formalism.HermitianLatticesTheory.dual h M) M
```

## PROOF REVIEW

None of `res:P8.S6.R05.L18`--`L25` is a disguised outline: each states and proves the real intermediate chain matching the paper's level of detail (comparable to `L8`--`L17`), and all 133 new `\LeanRef`s exist in Lean. The following 7 proof/Ledger findings were identified and repaired in place (5 `major`, 2 `minor`):

1. **Unit:** `res:P8.S6.R05.L18` | **Severity:** `major`
   - **Issue:** Stated surjectivity of the four layers of $\Gamma_N(\mathrm{Ref}_N(L))$ onto the coordinate lattices and the diagonal skew-layer volume bound $[(8\mathsf v)^{-f},(8\mathsf v)^f]$ without explaining the realising transvections or the CM unramified comparison.
   - **Fix applied:** Explained the elementary root transvections (top layer), Eichler transvections $\iota_b\mapsto\iota_b+v_b-\tfrac12 h(v_b,v_b)\hat N_{F,b}$ (middle layer), skew-hermitian transvections (bottom layer), and the comparison of the purely imaginary sublattice with the real-plus-imaginary decomposition of $\mathfrak d_N^{-2(r_S-a)}$ under the unramified CM condition $E/E^+$.

2. **Unit:** `res:P8.S6.R05.L19` | **Severity:** `minor`
   - **Issue:** Step 1 wrote "Conjugating $u_\tau$ by diagonal dilations $D(\varepsilon_m)\to 0$"; the matrices $D(\varepsilon_m)$ contain entries $\varepsilon_m^{\pm\dots}$ that blow up rather than tending to $0$ as $\varepsilon_m\to 0^+$ (only the conjugate $D(\varepsilon_m)u_\tau D(\varepsilon_m)^{-1}\to 1$).
   - **Lean evidence (verbatim):**
```lean
[theorem] GlobalTheory.Amp.StabHaar.normalFormStabilizerMeasure_scalar_le  (Development/AbelianVarietyTheory/Proofs/FlagMeasures/StabilizerDilationWeightsDualIsotropicVector.lean:724-759, dom=43)
   735|   have hsub : Set.range (rEl k r j β) ⊆ Set.range (rEl k r j β') := by
   736|     refine range_subset j hn ?_ ?_
```
   - **Fix applied:** Changed to "diagonal dilations $D(\varepsilon_m)$ ($\varepsilon_m\to 0^+$) that preserve membership in every $R_0$ sends $D(\varepsilon_m)u_\tau D(\varepsilon_m)^{-1}\to 1$".

3. **Unit:** `res:P8.S6.R05.L21` | **Severity:** `major`
   - **Issue:** Step 2 asserted the measure-preserving factorisation $N_{k,r_S}=R_0\cdot\Sigma_{\rm sec}$ without explaining why the Jacobian is $1$; Step 4 decomposed $\C^{k+1}=\mathcal P_0\oplus\mathcal P_0^\perp$ as dimensions $d=k-1$ and $2$, whereas Step 3(i) only provides $\dim\mathcal P_0\ge k-1$.
   - **Fix applied:** Explained the unit-Jacobian upper-unitriangular split $u_{\mathrm{in}}\cdot u_{\mathrm{off}}$, Heisenberg-radical split $p_{\mathrm{top}}\cdot p_{\mathrm{sec}}$, and unit-Jacobian conjugation by $u_{\mathrm{emb}}(u_{\mathrm{in}})$ in Step 2; passed to a $d$-dimensional subspace $\mathcal P'_0\subseteq\mathcal P_0$ (which only decreases $\mathrm{gramProj}$ and enlarges the sublevel set) in Step 4.

4. **Unit:** `res:P8.S6.R05.L22` | **Severity:** `major`
   - **Issue:** Step 2(a) described the proof of $Y_j(\gamma,x)Y_j(\gamma^{-1},\gamma x)D_j\le 2^j$ via "exterior powers / Hadamard/Cauchy--Binet", which does not match Lean's actual proof in `GlobalTheory.Amp.ExtPow.bound_of_split`.
   - **Lean evidence (verbatim):**
```lean
[theorem] GlobalTheory.Amp.ExtPow.bound_of_split  (Development/AbelianVarietyTheory/Proofs/FlagMeasures/FlagGramNumberMulLeadingMinorLeTwoPow.lean:270-374, dom=37)
   285|   refine le_of_eq_of_le ?_ (gram_core (Ppos k r z z' γ x) (Ppos k r z' z γ⁻¹ (γ * x))
   286|     (fun a : Fin j => x⁻¹ *ᵥ (γ⁻¹ *ᵥ bvec (eI k r (Fin.castLE hj a))))
   287|     (fun a : Fin j => (γ * x)⁻¹ *ᵥ (γ⁻¹⁻¹ *ᵥ bvec (eI k r (Fin.castLE hj a)))) (Z⁻¹)ᵀ ?_)
   309|   have n₃ : herm (Hpk k r) (γ *ᵥ y₁) y₂ = ⟪p', p⟫_ℂ - herm (Hpk k r) h h' := by
```
   - **Fix applied:** Rewrote Step 2(a) using the exact bilinear $H_{p,k}$-pairing identity $H_{p,k}(\gamma y_1,y_2)=\langle p',p\rangle-H_{p,k}(h,h')$, Cauchy--Schwarz on $(X_{\rm std}+\C z)^\perp$ giving $\abs{H_{p,k}(\gamma y_1,y_2)}\le 2\norm{p}\norm{p'}$, and the Gram-matrix determinant inequality for $(Z^{-1})^{\mathsf T}$. (Also updated $\Phi_\tau\to\Phi^{\mathrm{loc}}_\tau$ in `L20`'s proof for notation consistency.)

5. **Unit:** `res:P8.S6.R05.L6` Step 1 and `rem:P8.S6.R05.ledger` | **Severity:** `minor`
   - **Issue:** Listed `LowKMultOneG` (multiplicity one of the lowest $K$-type) and `DsigHC` (Harish-Chandra's formal-degree formula) in `GlobalTheory.GapIn.Hyp` without citing `\cref{res:A.6.1}~(b), (e)`, and Step 1 still used $\Phi_\tau$ for the local Bessel function.
   - **Lean evidence (verbatim):**
```lean
[def] GlobalTheory.GapIn.Hyp  (Development/AbelianVarietyTheory/Definitions/SemilocalFrames/UniqGapOfUniq.lean:34-36, dom=1)
    34| def Hyp : Prop :=
    35|   BranchingSupport.HypsG ∧ UniqGap ∧ Formalism.MainNotions.DiscreteSeriesWeylDimension.LowKMultOneG ∧ Formalism.L2.SG.Pf.SzHypFD.DsigHC
```
   - **Fix applied:** Cited `\cref{res:A.6.1}~(b), (e)` in `L6` Step 1 and `rem:P8.S6.R05.ledger`; renamed $\Phi_\tau\to\Phi^{\mathrm{loc}}_\tau$ in `L6` Step 1 (splitting \eqref{eq:P8S6-tail} across two aligned lines to eliminate a 15.6pt overfull box).

6. **Unit:** `res:P8.S6.R05.L23` | **Severity:** `major`
   - **Issue:** (i) Stated $g_I i_I^2 b_I^2\le\Delta_N$ without showing the index chain through $\Lambda_1$ and $c_B$; (ii) wrongly attributed $\omega_N$-invariance under $R_N$ to `GlobalTheory.T.commonUnipotent_stabiliser_preserves_terms_and_datum` (which only proves invariance of `IsTerm`, `SameDat`, `latTh`, and `bI`; $\omega_N$-invariance is `GlobalTheory.DegCnt.OmCount.om_smul`); (iii) stated the top/bottom layer bounds $N(\mathfrak c)^{(3e+11)(2r_S+1)^2}$ and middle Eichler layer bound $b_I^{\dim W_N^{\mathrm t}}(g_I i_I)^{r_S-j_N}$ without explaining their congruence-subgroup and Eichler row-coordinate mechanisms.
   - **Lean evidence (verbatim):**
```lean
[theorem] GlobalTheory.T.commonUnipotent_stabiliser_preserves_terms_and_datum  (Development/AbelianVarietyTheory/Proofs/FlagMeasures/CommonUnipotentStabiliserPreservesTermsAndDatumStatement.lean:11-13, dom=1)
    11| theorem _root_.GlobalTheory.T.commonUnipotent_stabiliser_preserves_terms_and_datum : ∀ (K V : Type) [Field K] [NumberField K] [StarRing K] [AddCommGroup V] [Module K V] [FiniteDimensional K V] [Module (𝓞 K) V] [IsScalarTower (𝓞 K) K V] (H : HermSpace K V), Formalism.HermitianLatticesTheory.IsCMUnram K → ∀ (r : ℕ) (N : NF H r), ∀ (g : ℕ) (Λ : Submodule (𝓞 K) V), 1 ≤ g → N.IsTerm g Λ → ∀ s ∈ N.R, N.IsTerm g (s • Λ) ∧ N.SameDat g Λ (s • Λ) ∧ latTh N.F N.F' (s • Λ) = latTh N.F N.F' Λ ∧ N.bI (s • Λ) = N.bI Λ

[theorem] GlobalTheory.DegCnt.OmCount.om_smul  (Development/AbelianVarietyTheory/Proofs/FlagMeasures/HermFramePairOmSumSameDatumLe.lean:154-163, dom=1)
   154| theorem om_smul (hK : Formalism.HermitianLatticesTheory.IsCMUnram K) (N : NF H r) {g : ℕ} {Λ : Submodule (𝓞 K) V} (hg : 1 ≤ g)
   155|     (hΛ : N.IsTerm g Λ) {s : V ≃ₗ[K] V} (hs : s ∈ N.R) : N.om (s • Λ) = N.om Λ := by
   162|   exact (Unimod.invVol_smul K V N.R (2 * r + 1) hnil Λ _ hL hRef).2 s hs

[theorem] GlobalTheory.DegCnt.FixIdx.main  (Development/AbelianVarietyTheory/Proofs/FlagMeasures/FlagPairDefiniteThetaLatticeLeFixedIndexBound.lean:117-189, dom=5)
   160|   have hmain : (N.gI g Λ : ℝ) * (N.iI g Λ : ℝ) ^ 2 * (N.bI Λ : ℝ) ^ 2 ≤ N.Del := by
   161|     rw [← hDel, ← hnB, sq (N.iI g Λ : ℝ), ← mul_assoc, hmulR]
   162|     have e1 : (idx (flagPairDefinitePartLattice N.F N.F' Λ) (latTh N.F N.F' Λ) : ℝ) ≤ idx (latL N.F N.F' Λ) (lamOne N.F N.F' Λ) := by

[def] GlobalTheory.DegCnt.MidLayer.row  (Development/AbelianVarietyTheory/Proofs/FlagMeasures/HaarInvVolumeMiddleLayerEichlerLe.lean:561-563, dom=1)
   561| noncomputable def row (a : Fin r) (s : V ≃ₗ[K] V) : V ⧸ II N.F N.F' :=
   562|   (II N.F N.F').mkQ (s (N.ist a) - N.ist a)
```
   - **Fix applied:** Wrote out the index chain via $\Lambda_1$ and $c_B$ (`flagPairInnerLattice_indices_and_generators` + `normal_form_terminal_determinant`), attributed $\omega_N$-invariance to conjugation invariance of relative subgroup index (`GlobalTheory.DegCnt.OmCount.om_smul`), and explained the congruence-subgroup bounds ($\bmod\mathfrak c^{3e+11}$ on $P_N\cap V_0$ and $\bmod\mathfrak c^{3e+10}$ on $P_N$ via `relIndex_congruence_subgroup_le_absNorm_pow`) and Eichler row coordinates $s\mapsto(s\iota_a-\iota_a\bmod\mathcal I)_{j_N\le a<r_S}$ in Step 1(b).

7. **Unit:** `res:P8.S6.R05.L24` | **Severity:** `major`
   - **Issue:** Asserted via `\cref{res:P8.S6.R05.L13}~(b)` that each $N_b$ and its pairing matrix $\mathbf P_b=(h(\hat N_{b,F,a},\hat N_{b,F',a'}))$ have leading principal minors equal to $\overline{\delta_l}$ ($l\le j$). This directly contradicted `L13(b)`, which states $D_l(N_F,N_{F'})=\delta(\mathfrak t)_l$ in the paper's $h$-convention (only Lean's transposed form `H.B.flip` conjugates them).
   - **Lean evidence (verbatim):**
```lean
[theorem] GlobalTheory.DegAsm.sum_weights_per_datum  (Development/AbelianVarietyTheory/Proofs/FlagMeasures/FlagFrameVectorMemCommonSubspace.lean:204-271, dom=452)
   215|     have h1 := GlobalTheory.T.signedBlockAntidiag_with_leadingMinors_encard_le K j δ
   225|       rw [← (hd i hi).1, lab, dif_pos ⟨hl, hl'⟩, ← AdaptInv.dl_eq (hA i hi).2.1 (hA i hi).2.2]
```
   - **Fix applied:** Replaced $\overline{\delta_l}$ by $\delta_l$ in the opening paragraph and Step 1 of `L24`'s proof, with a parenthetical noting that Lean's transposed form conjugates them to $\overline{\delta_l}$.

## LEDGER REMARKS

- `rem:P8.S6.R05.ledger`: Remains as a single honest Ledger item covering Step 1 of `res:P8.S6.R05.L6` — the local Bessel data assembly (`GlobalTheory.TypeAsm.locDatC_of_besselOfW`, via `Formalism.L2.SG.Pf.LocF.locFactor_holds`) and the closed-form two-sided majorant-length tail bound \eqref{eq:P8S6-tail} under large Harish-Chandra gaps (`GlobalTheory.T.localDataTailBound_closedForm_largeGaps`, dominated subtree 41, total dependency cone ~4,070; Cayley-transform Pieri moment induction through `GlobalTheory.TwoSidedMomentsGap.two_sided_moments_gap`, `GlobalTheory.T.oneMajorantLength_moment_lowestKType`, `Gp91.GlobalTheory.T.family_setup_cayley_recursion`, `family_setup_cayley_bound`, `bessel_functional_l2_bound_and_isometry`). All four input components of `GlobalTheory.GapIn.Hyp` are now accurately cited as resolved elsewhere (`BranchingSupport.HypsG` in `res:P8.S5.R14.L4`, `UniqGap` in `res:P6.S6.R43d`, `LowKMultOneG` and `DsigHC` in `res:A.6.1`~(b), (e)); only the moment induction and local Bessel data assembly remain open, and nothing resolved in Pass 3 remains listed.

## CHANGED OR ADDED RESULTS

(All numbered results whose statement was changed or which were added in Pass 3 after both closer and referee; `res:P8.S6.R05.L6` and `res:P8.S6.R05.L7` had proof-only updates with unchanged statements.)

- `res:P8.S6.R05.L18`
- `res:P8.S6.R05.L19`
- `res:P8.S6.R05.L20`
- `res:P8.S6.R05.L21`
- `res:P8.S6.R05.L22`
- `res:P8.S6.R05.L23`
- `res:P8.S6.R05.L24`
- `res:P8.S6.R05.L25`

## CHANGED BY THE REFEREE

- `res:P8.S6.R05.L18`
- `res:P8.S6.R05.L19`
- `res:P8.S6.R05.L20`
- `res:P8.S6.R05.L21`
- `res:P8.S6.R05.L22`
- `res:P8.S6.R05.L23`
- `res:P8.S6.R05.L24`
- `res:P8.S6.R05.L25`

## REQUESTS TO OTHER FILES

- `label_index.tsv`: register new labels `res:P8.S6.R05.L18`, `res:P8.S6.R05.L19`, `res:P8.S6.R05.L20`, `res:P8.S6.R05.L21`, `res:P8.S6.R05.L22`, `res:P8.S6.R05.L23`, `res:P8.S6.R05.L24`, `res:P8.S6.R05.L25` (all `lemma`).
- `P16_S15.tex`: regenerate Ledger summary entry for `rem:P8.S6.R05.ledger` (narrowed to 1 remaining open item: Step 1 of `res:P8.S6.R05.L6`).
