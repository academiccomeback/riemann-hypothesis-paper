# Referee 3 report: P6_S9_b

Independent blind-unfolding Pass 3 referee audit of `paper/tex/sections/P6_S9_b.tex` (2026-12-06). Blind Lean unfolding notes were written to `paper/tex/build/scratch_ref3_P6_S9_b/blind_lean_notes.md` before reading `P6_S9_b.tex`, `P6_S9_b.closure.md`, or the `CLOSURE (PASS 3)` section of `P6_S9_b.evidence.md`.

Mechanical integrity checks: `diff_changed_labels.py P6_S9_b` confirms `0` deleted non-Ledger labels and `0` lost `\Origin`/`\Lean` lines; `4 -> 0` Ledger remarks (`res:P6.S9.R06.L3.Ledger`, `res:P6.S9.R06.L6.Ledger`, `res:P6.S9.R06.L7.Ledger`, `res:P6.S9.R06.Ledger` deleted, with `0` dangling references across all non-generated section files `P0`..`P15`, `P16_S13_a`, `P16_S13_b`, `P16_S14`); all 114 Pass 3 `\LeanRef` names plus 1 newly added `\LeanRef` (`GlobalTheory.T.matrix_coefficient_integrable_square`) exist in Lean via `rhq.py sig`; final build `P6_S9_b_g` succeeds (`OK`, `68` pages, `0` undefined control sequences, `0` multiply defined labels, `0` `Missing character` lines, `0` non-ASCII bytes, CRLF preserved on all 890 lines).

## STATEMENT AUDIT

Verdicts describe the closer's printed text **before** referee repairs (14 audited results: `11 EXACT`, `2 DEVIATION`, `1 WRONG`, `0 NOT CHECKED`).

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| `res:P6.S9.R06.L3` | `GlobalTheory.T.separating_family_extend_by_twist` | `EXACT` | Unconditional `RowStep` given `ThetaLocalInputs` (`PairEx` proved inside via `exists_seesaw_pair_of_theta_data`, `RowModels` proved in `L2` (a)). Statement untouched in Pass 3. | none |
| `res:P6.S9.R06.L23` | `PositivityTheory.RgHe.FrameF.frame` | `EXACT` | Exact match to `PositivityTheory.RgHe.Frame` (`Formalism.REAL.hs` is squared HS norm $\|\cdot\|_{\rm HS}^2$ on all three factors in (b)). | none (proof repaired) |
| `res:P6.S9.R06.L24` | `PositivityTheory.RgHe3.far_closed` | `EXACT` | Correctly proved stronger form of `PositivityTheory.RgHe3.Far` with $t_0 \ge 0$ (keeping $\sqrt{t}$ real; Lean proof takes $t_0=(A+B+1)^2 \ge 1$). | none (proof repaired) |
| `res:P6.S9.R06.L25` | `PositivityTheory.RgHe.occ` | `EXACT` | Exact match to `PositivityTheory.RgHe.Occ` (all 8 fields of `Gp`, `HeWord`, and `OccAt` unfolded). | none (proof clarified) |
| `res:P6.S9.R06.L26` | `PositivityTheory.RgHe.A.Pf.momentP` | `EXACT` | Part (a) exact match to `MomentP` ($\mathrm{col}_e(g^{-1})^2$, constant $(8(\mathsf n+1)\mathsf B)^{8(\mathsf n+1)}$); part (b) exact match to `UpperTheory.Lit.Branch.ProjLarge` (`hsn` unsquared, `big(100,n,B)`). | none (proof clarified) |
| `res:P6.S9.R06.L27` | `GlobalTheory.CompanionTheory.RgHeA.eigA` | `DEVIATION` | Shared preamble placed formal-degree hypotheses on $(\sigma,A)$ above (a)–(c), while part (c) reused the letter $\sigma$ for a different unitary representation $(\sigma,H')$ of $\U(\epsilon')$ without formal degree (a stronger form of `MapSmooth`); also included standard Hausdorff hypothesis for Haar measure. | Moved the $(\Gamma,\nu,\sigma,\rho,d)$ preamble into (a)–(b) and renamed $(\sigma,H')$ to $(\sigma',H')$ in (c) so (c) has clean standalone hypotheses and no symbol clash. |
| `res:P6.S9.R06.L28` | `UpperTheory.Lit.realInputE_holds` | `EXACT` | Exact match to `UpperTheory.Lit.Branch.RealInputE` (all 13 fields of `GlobalTheory.SepReal.Par`, universal $C>0$, (i)–(v), unsquared `hsn`/`colLen`). | none (proof clarified) |
| `res:P6.S9.R06.L16` | `UpperTheory.Lit.Branch.packEx_of_eigen` | `EXACT` | Statement untouched in Pass 3; matches `PackEx` (with `RealInputE` discharged by `L28`) and `DepthPays` (stronger $x \ge C+1$ in (b)). | none |
| `res:P6.S9.R06.L17` | `GlobalTheory.T.norm_cuspForm_le_of_shortLine` | `EXACT` | Statement untouched in Pass 3; exact match to `GlobalTheory.T.norm_cuspForm_le_of_shortLine`. | none |
| `res:P6.S9.R06.L29` | `GlobalTheory.AscFin.GoodStd.loc_cls` | `EXACT` | Exact match to `GlobalTheory.AscFin.GoodStd.loc_cls` (`Pieces.Is`, `Splits`, `Cond`, `Loc`, `cls`). | Clarified $1 \le l < \rho$ in `(shift)` in preceding notation paragraph; proof repaired. |
| `res:P6.S9.R06.L30` | `GlobalTheory.T.besselToFourierJacobi_mixedPieces_admissible` | `EXACT` | Part (a) exact match to `besselToFourierJacobi_mixedPieces_admissible`; part (b) exact match to `fourierJacobi_step_pieces_admissible_splits`. | none |
| `res:P6.S9.R06.L31` | `GlobalTheory.T.besselLevel_oneCoset_at_exceptionalPlaces` | `WRONG` | Preceding notation paragraph defined `places datum $S_0 = W_0 \cup \overline{W_0}$`, a type clash mixing places of $E$ (`W0 : Finset (Pl D.host.E)`) with places of $F$ (`S0 : Finset (Pl D.host.F)`), directly breaking L31 (a)–(b) ("finite place $v \notin S_0$ of $F$", "supported on $S_0$"). Parts (a)–(c) otherwise match Lean. | Fixed notation paragraph to define `places datum $(S_0,W_0)$ (where $S_0$ is the finite set of split places of $F$ and $W_0\cup\overline{W_0}$ are the places of $E$ lying over $S_0$, with one chosen place $w(v)\in W_0$ above each $v\in S_0$)`. |
| `res:P6.S9.R06.L32` | `GlobalTheory.T.boxDepthData_mul_lineVacua_besselLevel` | `DEVIATION` | Preceding notation paragraph defining $\Gamma^L_s$ described $\mathfrak a$ as "the fractional ideal of the places datum" instead of "the fractional ideal carried by the host" (`D.host.AA`, matching `L22`; the places datum carries `stA = D.host.AA * modulBar⁻¹`). Parts (a)–(c) otherwise match Lean. | Fixed notation paragraph to `$\mathfrak a$ the fractional ideal carried by the host`. |
| `res:P6.S9.R06.L22` | `GlobalTheory.T.existsGoodGridFrames_of_depthFixed` | `EXACT` | Statement untouched in Pass 3; matches unconditional `TowerEx` (`DepFixed` discharged by `L21` (b)(2)). | none |

**Verbatim `rhq.py` evidence for DEVIATION and WRONG verdicts:**

1. `res:P6.S9.R06.L27` (`DEVIATION`): `EigA` and `TMap` quantify over $(\Gamma,\nu,\sigma,\rho,d)$ with `IsFd ν σ d`, whereas `MapSmooth` is an independent statement for unitary representations $\pi,\sigma$ of $\U(\epsilon),\U(\epsilon')$ without any formal-degree hypothesis:
```lean
[def] PositivityTheory.RgHe.A.EigA  (Development/WeilBound/RepresentationTheoryGL/HolomorphicDiscreteSeries/SchurEigenProjections/EigA.lean:10-19, dom=1)
    10| def EigA : Prop := ∀ {Γ : Type} [Group Γ] [TopologicalSpace Γ] [IsTopologicalGroup Γ] [LocallyCompactSpace Γ]
    11|     [SecondCountableTopology Γ] [MeasurableSpace Γ] [BorelSpace Γ] (ν : Measure Γ) [ν.IsHaarMeasure] [ν.IsMulRightInvariant]
    12|     {A B : Type} [NormedAddCommGroup A] [InnerProductSpace ℂ A] [CompleteSpace A] [NormedAddCommGroup B]
    13|     [InnerProductSpace ℂ B] [CompleteSpace B] (σ : Γ → (A →L[ℂ] A)) (ρ : Γ → (B →L[ℂ] B)) (d : ℝ), IsU σ → IsU ρ →
    14|     IsFd ν σ d → ∀ w₀ : A, ‖w₀‖ = 1 → Integrable (fun g => ⟪w₀, σ g w₀⟫_ℂ) ν → ∀ i : A →L[ℂ] B, IsIsoMap σ ρ i →
    15|     ∀ v : B, Integrable (fun g => ⟪v, ρ g v⟫_ℂ) ν →
    16|     ∃ (w : A) (c : ℝ), w ≠ 0 ∧ ‖ContinuousLinearMap.adjoint i v‖ ^ 2 / (2 * d) ≤ c ∧
    17|       ∀ b : A, Integrable (fun g => star ⟪v, ρ g v⟫_ℂ * ⟪b, σ g w⟫_ℂ) ν ∧
    18|         ∫ g, star ⟪v, ρ g v⟫_ℂ * ⟪b, σ g w⟫_ℂ ∂ν = c * ⟪b, w⟫_ℂ

[def] PositivityTheory.RgHe.A.TMap  (Development/WeilBound/RepresentationTheoryGL/HolomorphicDiscreteSeries/SchurEigenProjections/EigA.lean:20-27, dom=1)
    20| def TMap : Prop := ∀ {Γ : Type} [Group Γ] [TopologicalSpace Γ] [IsTopologicalGroup Γ] [LocallyCompactSpace Γ]
    21|     [SecondCountableTopology Γ] [MeasurableSpace Γ] [BorelSpace Γ] (ν : Measure Γ) [ν.IsHaarMeasure] [ν.IsMulRightInvariant]
    22|     {A B : Type} [NormedAddCommGroup A] [InnerProductSpace ℂ A] [CompleteSpace A] [NormedAddCommGroup B]
    23|     [InnerProductSpace ℂ B] [CompleteSpace B] (σ : Γ → (A →L[ℂ] A)) (ρ : Γ → (B →L[ℂ] B)) (d : ℝ), IsU σ → IsU ρ →
    24|     IsFd ν σ d → ∀ v : B, Integrable (fun g => ⟪v, ρ g v⟫_ℂ) ν → ∀ (w : A) (c : ℝ), c ≠ 0 →
    25|     (∀ b : A, ∫ g, star ⟪v, ρ g v⟫_ℂ * ⟪b, σ g w⟫_ℂ ∂ν = c * ⟪b, w⟫_ℂ) →
    26|     ∃ T : B →L[ℂ] A, IsMap ρ σ T ∧ T v = w

[def] UpperTheory.Lit.Branch.MapSmooth  (Development/AutomorphicArithmetic/ThetaCorrespondence/RealBands/BranchDefs.lean:37-39, dom=1)
    37| def MapSmooth : Prop := ForPair fun _ e ε _ ε' _ _ H H' _ _ _ _ π σ => ∀ T : H →L[ℂ] H',
    38|   (∀ h ∈ UJset ε', ∀ x, T (π (embH e h) x) = σ h (T x)) → ∀ v, SmV (lieOf (Jm ε)) π v → SmV (lieOf (Jm ε')) σ (T v)
```

2. `res:P6.S9.R06.L31` (`WRONG`) and `res:P6.S9.R06.L32` (`DEVIATION`): `S0` is a finite set of places of `D.host.F`, `W0` is its image under `P.w` in places of `D.host.E`, and `D.host.AA` (the host fractional ideal $\mathfrak a$) enters `lineLat` via `stA = D.host.AA * modulBar⁻¹`, `stAbar = D.host.AAbar * modul⁻¹`, and `shiftId = modul * modulBar⁻¹`:
```lean
[def] GlobalTheory.ChiGrid.Places.S0  (Development/AbelianVarietyTheory/Definitions/Divisors/BasePlaceNotMemChiGridBadPlaces.lean:70-71, dom=1)
    70| def S0 : Finset (Pl D.host.F) := insert P.v0 (S1 D)

[def] GlobalTheory.ChiGrid.Places.W0  (Development/AbelianVarietyTheory/Definitions/Divisors/BasePlaceNotMemChiGridBadPlaces.lean:74-75, dom=1)
    74| def W0 : Finset (Pl D.host.E) := P.S0.image P.w

[def] GlobalTheory.ChiGrid.Places.stA  (Development/AbelianVarietyTheory/Definitions/Divisors/BasePlaceNotMemChiGridBadPlaces.lean:84-86, dom=1)
    84| def stA (sc : Consts) : FractionalIdeal (𝓞 D.host.E)⁰ D.host.E :=
    85|   D.host.AA * ((P.modulBar sc : Ideal (𝓞 D.host.E)) : FractionalIdeal (𝓞 D.host.E)⁰ D.host.E)⁻¹

[def] GlobalTheory.ChiGrid.Places.stAbar  (Development/AbelianVarietyTheory/Definitions/Divisors/BasePlaceNotMemChiGridBadPlaces.lean:87-89, dom=1)
    87| def stAbar (sc : Consts) : FractionalIdeal (𝓞 D.host.E)⁰ D.host.E :=
    88|   D.host.AAbar * ((P.modul sc : Ideal (𝓞 D.host.E)) : FractionalIdeal (𝓞 D.host.E)⁰ D.host.E)⁻¹

[def] GlobalTheory.AscFin.shiftId  (Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/IsAuxiliaryVectorWittDec.lean:151-154, dom=1)
   151| def shiftId : FractionalIdeal (𝓞 D.host.E)⁰ D.host.E :=
   152|   ((G.modul : Ideal (𝓞 D.host.E)) : FractionalIdeal (𝓞 D.host.E)⁰ D.host.E) *
   153|     ((G.pl.modulBar sc : Ideal (𝓞 D.host.E)) : FractionalIdeal (𝓞 D.host.E)⁰ D.host.E)⁻¹

[def] GlobalTheory.AscFin.lineLat  (Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/IsAuxiliaryVectorWittDec.lean:180-185, dom=1)
   180| def lineLat (F : Frames G) : ∀ ρ, AddSubgroup (WO (G.V (.core (2 * ρ + 1))) (negSp F.Lz))
   181|   | 0 => (latCore G 0).comap ((F.oz.resT _).symm.toAddMonoidHom.comp (AddMonoidHom.inr _ _))
   182|   | σ + 1 => latO _ _ (G.Λ (.core (2 * (σ + 1) + 1)) : Set _)
   183|       (idLat (G.pl.stA sc ^ (σ + 1) * (G.pl.stAbar sc ^ (σ + 1))⁻¹ * shiftId G) (Submodule.span (𝓞 D.host.E) {F.ζ 0}) : Set _)
   184|       fun _ => True
```

## PROOF REVIEW

Counts describe the closer's Pass 3 text **before** referee repairs: `1 blocker`, `4 majors`, `7 minors`. All 12 findings were repaired in place (`proofs_repaired = 9`: `L23`, `L24`, `L25`, `L26`, `L27`, `L28`, `L29`, `L31`, `L32`); `needs_proof_repair = []`. No disguised outlines were found.

- **Finding B1** — Unit: `res:P6.S9.R06.L31` (and preceding notation paragraph). Severity: `blocker`.
  - Issue: The notation paragraph defined `places datum $S_0 = W_0 \cup \overline{W_0}$`, equating the set $S_0$ of places of $F$ with a set of places of $E$, directly contradicting L31 (a)–(b) (`finite place $v \notin S_0$ of $F$`, `supported on $S_0$`). Verbatim Lean evidence: `GlobalTheory.ChiGrid.Places.S0` and `Places.W0` pasted in `STATEMENT AUDIT` above.
  - Fix applied: Corrected the notation paragraph to `places datum $(S_0,W_0)$ (where $S_0$ is the finite set of split places of $F$ and $W_0\cup\overline{W_0}$ are the places of $E$ lying over $S_0$, with one chosen place $w(v)\in W_0$ above each $v\in S_0$)`.

- **Finding M1** — Unit: `res:P6.S9.R06.L23` (proof). Severity: `major`.
  - Issue: Printed the partial-fraction identity with the wrong sign: $\sum_j \frac{\mathrm{pfR}_j}{d_i - d'_j} = d_i - \mathrm{pfX}$ instead of $\mathrm{pfX} - d_i$. Verbatim Lean evidence:
```lean
[theorem] GlobalTheory.T.partial_fraction_diagonal_identity  (Development/AutomorphicSpectrum/Proofs/BlockDecomposition/PartialFractionDiagonalIdentityStatement.lean:7-9, dom=4)
     7| theorem _root_.GlobalTheory.T.partial_fraction_diagonal_identity : ∀ {m : ℕ} (d : Fin (m + 1) → ℝ) (d' : Fin m → ℝ), Function.Injective (Sum.elim d d') → ∀ i, d i - pfX d d' + ∑ j, pfR d d' j / (d i - d' j) = 0 := by
```
  - Fix applied: Corrected `$d_i - \mathrm{pfX}$` to `$\mathrm{pfX} - d_i$` in the proof of `res:P6.S9.R06.L23`.

- **Finding M2** — Unit: `res:P6.S9.R06.L24` (proof, Step 2). Severity: `major`.
  - Issue: Cited `\cref{res:P8.S6.R11.L16}` ("Compression formula for the lowest $K$-type") for layer rigidity and Casimir/discrete-series identification, whereas the actual layer-rigidity result (`StdGap` / `khw_lowK_mem`, used in `PositivityTheory.RgHe3.identity_holds`) is `\cref{res:P6.S8.R02.L16}` ("Layers above the lowest $K$-type"). Verbatim Lean evidence:
```lean
[theorem] PositivityTheory.RgHe3.identity_holds  (Development/WeilBound/RepresentationTheoryGL/HolomorphicDiscreteSeries/HarishChandraDescent/IdentityLemma/IdentityHolds.lean:31-90, dom=2)
    31| theorem identity_holds : Ident := by
    32|   intro n ε H _ _ _ ρ hρ mu h hmu hgap hh V hV hNo H' _ _ _ σ hσ
    33|   have hD := isDerivedOn_smE hρ
    34|   have hE : IsGlRep (smE ε ρ) := hD.glRep
    35|   have hU : IsInfUnitary ε (smE ε ρ) := isInfUnitary_of_isDerivedOn hρ hD
    36|   have h0 : (0 : ℝ) ≤ n := Nat.cast_nonneg n
    37|   have hstd : StdGap ε mu := ⟨hmu.1, h, hgap, by
    38|     have := IdentityBound.npq_le n ε
    39|     nlinarith⟩
    40|   have hc₁ : ∀ v ∈ V, casimir (smE ε ρ) v = (casVal mu : ℂ) • v :=
    41|     casimir_eq_casVal_of_no hmu.1 hE hU hV hNo
    42|   have hVK₁ : ∀ k ∈ Kset ε, ∀ v ∈ V, ∃ w ∈ V, (w : H) = ρ k v :=
    43|     kStable_of_isKStableSub hρ hD V hV.1 hV.2.1
    44|   have hV₁0 : V ≠ ⊥ := by
    45|     obtain ⟨w, hw, hw0, -⟩ := hV.2.2.2
    46|     intro hb
    47|     rw [hb, Submodule.mem_bot] at hw
    48|     exact hw0 hw
    49|   have hσU : IsURepOn (UJset ε) σ := hσ.2.2.1
    50|   have hcas : CasOnSmooth ε mu σ := by
    51|     have h2n : 2 * (n : ℝ) < h := by nlinarith [pow_nonneg h0 3]
    52|     exact (ReciprocityTheory.ChartRestriction.DS.G2.discrete_series_props_large_gap n ε mu hmu h ((mir_gapAtLeast_iff ε mu h).2 hgap) h2n H' σ hσ).1
    53|   obtain ⟨V₂, hV₂, hV₂0, hVK₂, hc₂⟩ := arb_datum hσ hcas
    54|   have hD₂ := isDerivedOn_smE hσU
    55|   obtain ⟨Uq, hUq⟩ := data_unitary_equiv hstd hρ hD hV hc₁ hVK₁ hV₁0 hσU hD₂ hV₂ hc₂ hVK₂ hV₂0
    56|   have htop : closGen (smE ε σ) V₂ = ⊤ :=
    57|     data_closGen_eq_top hstd hσU hD₂ hV₂ hc₂ hVK₂ hσ.2.2.2.1 hV₂0
```
  - Fix applied: Replaced `\cref{res:P8.S6.R11.L16}` with `\cref{res:P6.S8.R02.L16}` in Step 2 of `res:P6.S9.R06.L24`.

- **Finding M3** — Unit: `res:P6.S9.R06.L27` (proof of (b)). Severity: `major`.
  - Issue: Asserted without proof that $g \mapsto \langle x, \rho(g) v \rangle$ lies in $L^2(\Gamma,\nu)$ for every $x \in B$; boundedness of a matrix coefficient does not imply $L^2$-integrability on a noncompact group $\Gamma$, and $\rho$ is not assumed square-integrable (only $g \mapsto \langle v, \rho(g) v \rangle \in L^1(\Gamma,\nu)$ is assumed). Verbatim Lean evidence:
```lean
[theorem] GlobalTheory.T.matrix_coefficient_integrable_square  (Development/AutomorphicSpectrum/Proofs/BlockDecomposition/MatrixCoefficientIntegrableSquareStatement.lean:8-14, dom=7)
     8| theorem _root_.GlobalTheory.T.matrix_coefficient_integrable_square : ∀ {Γ : Type} [Group Γ] [TopologicalSpace Γ] [IsTopologicalGroup Γ] [LocallyCompactSpace Γ]
     9|     [SecondCountableTopology Γ] [MeasurableSpace Γ] [BorelSpace Γ] (ν : Measure Γ) [ν.IsHaarMeasure] [ν.IsMulRightInvariant]
    10|     {B : Type} [NormedAddCommGroup B] [InnerProductSpace ℂ B] [CompleteSpace B] (ρ : Γ → (B →L[ℂ] B)), IsU ρ → ∀ v : B, Integrable (fun g => ⟪v, ρ g v⟫_ℂ) ν → ∀ b : B,
    11|     Integrable (fun g => ‖⟪b, ρ g v⟫_ℂ‖ ^ 2) ν ∧
    12|     ∫ g, ‖⟪b, ρ g v⟫_ℂ‖ ^ 2 ∂ν ≤ (∫ g, ‖⟪v, ρ g v⟫_ℂ‖ ∂ν) * ‖b‖ ^ 2 := by
```
  - Fix applied: Inserted the 3-line Bochner-integral / Young's-inequality proof of $\int_\Gamma |\langle x, \rho(g) v \rangle|^2 \, d\nu(g) \le (\int_\Gamma |\langle v, \rho(g) v \rangle| \, d\nu(g)) \|x\|^2$ for compactly supported measurable cutoffs $K \subset \Gamma$, passing to $\Gamma$ by monotone convergence, citing `\LeanRef{GlobalTheory.T.matrix_coefficient_integrable_square}`.

- **Finding M4** — Unit: `res:P6.S9.R06.L29` (proof, Step 4). Severity: `major`.
  - Issue: Explained the verification of `(shift)` via the false multiplicative substitution `$u \mapsto u(1+N)$` ($u(1+N) = u + uN \neq u+N$); in the Lean proof the Heisenberg action on $X_{\rho,V}$ shifts the mixed-model variable additively ($u \mapsto u+N$) and pulls out $\psi_E(\sum_{l=1}^{\rho-1} N_{l,l+1})$ directly by `laws.1 N hN`. Verbatim Lean evidence:
```lean
   127|     intro N _ hN hA
   128|     have key : heisO ψ V W (dV.extX W ((rat x₀ : Mx D W.rank ρ) ⬝ N)) (s.om (1, h) Φ) = s.om (1, h) Φ := by
   129|       have e : dV.extX W ((rat x₀ : Mx D W.rank ρ) ⬝ N) =
   130|           actO V W 1 h (dV.extX W (mt W h⁻¹ ⬝ ((rat x₀ : Mx D W.rank ρ) ⬝ N))) := by
   131|         rw [actO_one_extX, ← Matrix.mul_assoc, mt_mul_inv, Matrix.one_mul]
   132|       rw [e, ← s.weil.om_heis 1 h _ Φ hΦt, hA1 _ hA]
   133|     have e := laws.1 N hN
   134|     rw [key] at e
   135|     exact eq_one_of_smul hne (e.symm.trans (one_smul ℂ _).symm)
```
  - Fix applied: Replaced the false `$u \mapsto u(1+N)$` sentence in Step 4 of `res:P6.S9.R06.L29` with the true additive shift `$u \mapsto u+N$` on $U_\rho(\A_E)$ giving $\psi_E(\sum_{l=1}^{\rho-1} N_{l,l+1}) \mathrm{flat}(\omega(1,h)\Phi) = \mathrm{flat}(\omega(1,h)\Phi)$.

- **Finding m1** — Unit: `res:P6.S9.R06.L27` (statement + proof of (a)). Severity: `minor`.
  - Issue: Statement preamble scope / symbol reuse of $\sigma$ in (c) (see `STATEMENT AUDIT`), and proof of (a) skipped writing out the explicit cyclic-vector adjoint vector $z = \sum_k \overline{c_k} \rho(g_k^{-1}) v$ relating $\langle a, T a \rangle$ and $\langle z, E z \rangle$. Verbatim Lean evidence:
```lean
[theorem] GlobalTheory.T.cyclic_vector_intertwiner_determined  (Development/AutomorphicSpectrum/Proofs/BlockDecomposition/CyclicVectorIntertwinerDeterminedStatement.lean:8-14, dom=2)
     8| theorem _root_.GlobalTheory.T.cyclic_vector_intertwiner_determined : ∀ {Γ : Type} [Group Γ] [TopologicalSpace Γ] {A B : Type} [NormedAddCommGroup A] [InnerProductSpace ℂ A] [CompleteSpace A] [NormedAddCommGroup B]
     9|     [InnerProductSpace ℂ B] [CompleteSpace B] (σ : Γ → (A →L[ℂ] A)) (ρ : Γ → (B →L[ℂ] B)) (d : ℝ), 0 < d → IsU σ → IsU ρ →
    10|     ∀ (w₀ : A) (v : B) (i : A →L[ℂ] B), IsMap σ ρ i → (Submodule.span ℂ (Set.range fun x => σ x w₀)).topologicalClosure = ⊤ →
    11|     ∀ (T : A →L[ℂ] A) (E : B →L[ℂ] B), (∀ x y, ⟪σ x w₀, T (σ y w₀)⟫_ℂ = star ⟪ρ x⁻¹ v, E (ρ y⁻¹ v)⟫_ℂ) →
    12|     (∀ z, ‖⟪z, i w₀⟫_ℂ‖ ^ 2 / d ≤ (⟪z, E z⟫_ℂ).re) → ∀ a, ‖⟪v, i a⟫_ℂ‖ ^ 2 / d ≤ (⟪a, T a⟫_ℂ).re := by
```
  - Fix applied: Separated the preamble of (a)–(b) from (c), renamed $\sigma$ to $\sigma'$ in (c), and added the explicit 1-line cyclic-vector pairing step in the proof of (a).

- **Finding m2** — Unit: `res:P6.S9.R06.L32` (notation paragraph + proof of (c)). Severity: `minor`.
  - Issue: Attribution of $\mathfrak a$ to the places datum instead of the host (see `STATEMENT AUDIT`), and in the proof of (c) it was helpful to state explicitly why $\mathfrak I = \mathfrak a^s \bar{\mathfrak a}^{-s} \mathfrak m^{s+1} \bar{\mathfrak m}^{-s-1}$ satisfies $\overline{\mathfrak I} = \mathfrak I^{-1}$ (conjugate-inverse self-duality). Verbatim Lean evidence: `GlobalTheory.AscFin.lineLat` and `GlobalTheory.LastSeeSaw.lastLat_std` (lines 132–133 invoking `grid_lattices_compact_selfDual_splitting` and `exists_ne_zero_latticeVacuum_selfDual`) pasted above.
  - Fix applied: Corrected the host attribution of $\mathfrak a$ in the notation paragraph and noted $\overline{\mathfrak I} = \mathfrak I^{-1}$ explicitly in the proof of (c).

- **Finding m3** — Unit: `res:P6.S9.R06.L24` (proof, Step 2). Severity: `minor`.
  - Issue: The Markov spectral cut step from $\langle (\kappa - \mathrm{Cas}) y, y \rangle \le S \|y\|^2$ to the non-zero projection onto the spectral subspace $\mathrm{Cas} \ge \kappa - 2S$ was compressed without the 1-line inequality. Verbatim Lean evidence:
```lean
[def] PositivityTheory.RgHe3.Cut  (Development/WeilBound/RepresentationTheoryGL/HolomorphicDiscreteSeries/HarishChandraDescent/Commutant.lean:35-39, dom=1)
    35| def Cut : Prop := ForRep fun {n} ε H _ _ _ ρ => Dense (smD ε ρ : Set H) → ∀ (ν : Fin n → ℝ) (κ S : ℝ) (y : smD ε ρ), 0 < S →
    36|   Good ε (smE ε ρ) ν κ y → κ * ‖y‖ ^ 2 - (⟪casimir (smE ε ρ) y, y⟫_ℂ).re ≤ S * ‖y‖ ^ 2 →
    37|     ∃ N : Submodule ℂ (smD ε ρ), Stab (smE ε ρ) N ∧
    38|       (∀ x ∈ N, (κ - 2 * S) * ‖x‖ ^ 2 ≤ (⟪casimir (smE ε ρ) x, x⟫_ℂ).re) ∧ ∃ y' ∈ N, Good ε (smE ε ρ) ν κ y'
```
  - Fix applied: Added the explicit 1-line Markov bound $\langle (1 - T) y, y \rangle \le \frac{1}{4S} \langle (\kappa - \mathrm{Cas}) y, y \rangle \le \frac{1}{4} \|y\|^2$.

- **Finding m4** — Unit: `res:P6.S9.R06.L25` (proof, Step 2). Severity: `minor`.
  - Issue: The Casimir-difference operator on $H \otimes \mathbb{C}^{\mathsf n+1}$ was mentioned without writing its explicit matrix action. Verbatim Lean evidence:
```lean
[def] PositivityTheory.UnitaryDecomposition.casT  (Development/WeilBound/CoreStatements/BranchingTraces/HeBranching.lean:123-125, dom=1)
   123| def casT (ε : Fin m → Bool) (π : Matrix (Fin m) (Fin m) ℂ → (H →L[ℂ] H)) (x : Fin m → H) : Fin m → H :=
   124|   fun c => ∑ l, dsigC ε π (Matrix.single c l 1) (x l)
```
  - Fix applied: Stated explicitly that the Casimir-difference operator acts by $(x_q)_q \mapsto (\sum_q E_{pq} x_q)_p$.

- **Finding m5** — Unit: `res:P6.S9.R06.L26` (proof of (b)). Severity: `minor`.
  - Issue: The origin of the factor $4(\mathsf n+1)$ in the ball bound $\|g_0\|_{\rm HS}^2 \le 64(\mathsf n+1)(\mathsf n+1+Y_1)^2$ (from thickening by the unit ball $B_{\epsilon'}(1)$ in $\U(\epsilon')$ via Fubini) was left implicit. Verbatim Lean evidence:
```lean
[theorem] PositivityTheory.UnitaryDecomposition.X4.standard_stabiliser_bound  (Development/WeilBound/CoreStatements/BranchingTraces/HilbertSchmidtTraces/IsFdAbs.lean:75-174, dom=8)
    75| theorem standard_stabiliser_bound (hst : ∀ {n r : ℕ} {ε : Fin n → Bool} {ε' : Fin r → Bool} (ι : UJ ε' →* UJ ε) (z : Fin n → ℂ), IsStdStab ε ε' ι z → IsNormEmb ι ∧ (∀ h, hs (umat (ι h)) = hs (umat h) + 1) ∧ ∀ g : UJ ε, umat g *ᵥ z = z → ∃ h, ι h = g) (hbo : ∀ {n : ℕ} (ε : Fin n → Bool) (z y : Fin n → ℂ), star z ⬝ᵥ (Jm ε *ᵥ z) = 1 → nsq z = 1 → star y ⬝ᵥ (Jm ε *ᵥ y) = 1 → ∃ g : UJ ε, umat g *ᵥ z = y ∧ hs (umat g) ≤ 16 * ((n : ℝ) + nsq y) ^ 2) : ∀ {n r : ℕ} {ε : Fin n → Bool} {ε' : Fin r → Bool} (ι : UJ ε' →* UJ ε) (z : Fin n → ℂ), IsStdStab ε ε' ι z → ∀ {A B : Type} [NormedAddCommGroup A] [InnerProductSpace ℂ A] [CompleteSpace A] [NormedAddCommGroup B] [InnerProductSpace ℂ B] [CompleteSpace B] (π : Matrix (Fin n) (Fin n) ℂ → (A →L[ℂ] A)) (σ : Matrix (Fin r) (Fin r) ℂ → (B →L[ℂ] B)) (μ : Measure (UJ ε)) [μ.IsHaarMeasure] (ν : Measure (UJ ε')) [ν.IsHaarMeasure] (dπ dσ : ℝ), IsU (onU ε π) → IsU (onU ε' σ) → IsFd μ (onU ε π) dπ → IsFd ν (onU ε' σ) dσ → ∀ i : B →L[ℂ] A, IsIsoMap (onU ε' σ) (res ι π) i → ∀ (v₀ : A) (w : B), ‖v₀‖ = 1 → ‖w‖ = 1 → ∀ Y₁ K D : ℝ, 1 ≤ Y₁ → 0 < K → ∫⁻ g, ENNReal.ofReal (nsq (umat g⁻¹ *ᵥ z) * ‖⟪i w, π (umat g) v₀⟫_ℂ‖ ^ 2) ∂μ ≤ ENNReal.ofReal (Y₁ / 2) * ∫⁻ g, ENNReal.ofReal (‖⟪i w, π (umat g) v₀⟫_ℂ‖ ^ 2) ∂μ → ENNReal.ofReal dπ * μ {g | hs (umat g) ≤ 64 * n * ((n : ℝ) + Y₁) ^ 2} ≤ ENNReal.ofReal K → 1 / dσ ≤ D * ν.real (ball ε' 1) → ∃ g₀ : UJ ε, hs (umat g₀) ≤ 64 * n * ((n : ℝ) + Y₁) ^ 2 ∧ 1 ≤ 4 * D * K * ‖ContinuousLinearMap.adjoint i (π (umat g₀) v₀)‖ ^ 2 := by
```
  - Fix applied: Wrote out the $B_{\epsilon'}(1)$-thickening Fubini step explicitly in the proof of `res:P6.S9.R06.L26` (b).

- **Finding m6** — Unit: `res:P6.S9.R06.L28` (proof) and `res:P6.S9.R06.L29` (Step 3 + notation). Severity: `minor`.
  - Issue: (i) In `L28`, the translation of Lie derivatives from $v = \pi(g_0)v_0$ back to $v_0$ left the $\mathrm{Ad}(g_0^{-1})$ conjugation implicit; (ii) in `L29` Step 3, wrote `$y + B_2$` where $y \in M_{\mathrm{rk}\,V_0,\sigma}(\A_E)$ and $B_2 \subset M_{\sigma,\mathrm{rk}\,V_0}(\A_E)$ have transposed dimensions (Lean uses `dW.incAdj V₀ b = dW.incY V₀ η`); (iii) in `(shift)` before `L29`, omitted the explicit index range $1 \le l < \rho$. Verbatim Lean evidence:
```lean
[def] GlobalTheory.SepReal.LieBound  (Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/OneMemNbh.lean:49-52, dom=1)
    49| def LieBound : Prop := ForDS fun m ε lam B _ _ _ π => ∀ v₀, IsLowUnit ε lam π v₀ → SmV (lieOf (Jm ε)) π v₀ ∧
    50|   ∀ l : List (Mat m), (∀ X ∈ l, X ∈ lieOf (Jm ε)) → l.length ≤ m + 2 →
    51|     ‖l.foldr (dR π) v₀‖ ≤ (l.map fun X => (8 * (m : ℝ) * B) ^ 2 * hsn X).prod

[theorem] GlobalTheory.T.exists_adelicBump_periodic_under_adjointLattice  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsAdelicBumpPeriodicUnderAdjointLatticeStatement.lean:21-23, dom=16)
    21| theorem _root_.GlobalTheory.T.exists_adelicBump_periodic_under_adjointLattice : ∀ (D : D7) (V₀ W W₀ : HSp D) (σ : ℕ) (dW : HypDec W W₀ σ) (B₂ : AddSubgroup (Mx D σ V₀.rank)), FinLat B₂ → ∀ y : Mx D V₀.rank σ, ∃ β : Mx D V₀.rank σ → ℂ, IsBump β ∧ β y ≠ 0 ∧ (∀ η ∈ B₂, ∀ b, dW.incAdj V₀ b = dW.incY V₀ η → ∀ z, β (z + b) = β z) ∧ ∀ z, β z ≠ 0 → ∃ r : Mx D V₀.rank σ, r.map (finPart D) = 0 ∧ ∃ η ∈ B₂, dW.incAdj V₀ (z - (y + r)) = dW.incY V₀ η := by

[def] GlobalTheory.MixPer.upSum  (Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/WittSmallGroupEmbeddingMemPointwiseStabilizerIso.lean:38-39, dom=1)
    38| def upSum {ρ : ℕ} (T : Mx D ρ ρ) : AE D := ∑ i : Fin ρ, ∑ j : Fin ρ, if j.1 = i.1 + 1 then T i j else 0
```
  - Fix applied: Made the $\mathrm{Ad}(g_0^{-1})$ conjugation explicit in `L28`, replaced `$y + B_2$` by `$y + B_2^{\rm adj}$` in `L29` Step 3, and wrote `$1 \le l < \rho$` in `(shift)`.

- **Finding m7** — Unit: `res:P6.S9.R06.L31` (proof of (a)). Severity: `minor`.
  - Issue: Said $\iota_{\mathfrak h_W}(\gamma)$ commutes with the Levi factor $m(t)$ "up to unipotent conjugation", whereas they commute directly on the nose. Verbatim Lean evidence:
```lean
[theorem] GlobalTheory.MixModel.HypDec.wittHyperbolic_anisotropic_commute_levi  (Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/WittHyperbolicAnisotropicCommuteLevi.lean:126-130, outside-cone)
   126| theorem wittHyperbolic_anisotropic_commute_levi (g : GA D S₀) (a : GL (Fin ρ) (AE D)) : d.emb0 g * d.levi a = d.levi a * d.emb0 g :=
```
  - Fix applied: Removed "up to unipotent conjugation" in the proof of `res:P6.S9.R06.L31` (a).

## LEDGER REMARKS

none

(All four Pass 2 Ledger remarks — `res:P6.S9.R06.L3.Ledger`, `res:P6.S9.R06.L6.Ledger`, `res:P6.S9.R06.L7.Ledger`, and `res:P6.S9.R06.Ledger` — are genuinely closed on the page after Pass 3 + Referee 3 repairs, with 0 dangling references anywhere in the paper.)

## CHANGED OR ADDED RESULTS

- `res:P6.S9.R06.L23`
- `res:P6.S9.R06.L24`
- `res:P6.S9.R06.L25`
- `res:P6.S9.R06.L26`
- `res:P6.S9.R06.L27`
- `res:P6.S9.R06.L28`
- `res:P6.S9.R06.L29`
- `res:P6.S9.R06.L30`
- `res:P6.S9.R06.L31`
- `res:P6.S9.R06.L32`

## CHANGED BY THE REFEREE

- `res:P6.S9.R06.L27`
- `res:P6.S9.R06.L31`
- `res:P6.S9.R06.L32`

## REQUESTS TO OTHER FILES

- `P16_S15.tex` (generated Ledger summary table): drop the four now-closed Ledger entries `res:P6.S9.R06.L3.Ledger`, `res:P6.S9.R06.L6.Ledger`, `res:P6.S9.R06.L7.Ledger`, and `res:P6.S9.R06.Ledger` on next regeneration.
- `P6_S6_b.tex` (non-blocking Pass 3 note from closer): `res:P6.S6.R10b.Ledger` (ii)(b) can be closed identically to `res:P6.S9.R06.L3` here via `res:P6.S3.R03.L3`, `res:P6.S3.R03.L2`, and `res:A.5.22` (d).
