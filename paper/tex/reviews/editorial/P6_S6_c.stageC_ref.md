# Stage C Blind-Unfolding Referee Report: `P6_S6_c`

Blind Lean unfolding notes written prior to reading `P6_S6_c.tex`, `P6_S6_c.stageC.md`, or `P6_S6_c.evidence.md`: `paper/tex/build/scratch_ref_stageC_P6_S6_c/blind_lean_notes.md`.

## STATEMENT AUDIT

All verdicts below describe the Stage C writer's printed text **before** referee repairs.

| Label | Kind | First Lean root | Pre-repair verdict | Findings and repairs applied |
|---|---|---|---|---|
| `res:P6.S6.R19.D1` | definition | `GlobalTheory.Asc.BesL` | `DEVIATION` (minor) | All 10 fields of `BesL`, 5 fields of `JacL`, 13 fields of `Gen`, 7 clauses of `Gen.Is`, and the formulas for `BesL.per`, `JacL.per`, `JacL.perAll`, `StBF`, `StFB`, `flBF`, `flFB`, `handP`, `Lnk`, `Lnk.κ`, `Gen.{lhs, ker, tot, totMeas}` match Lean, except for three minor deviations: (1) `VolU` was printed as `$(\nu_U,\mathcal U)$` with a spurious fundamental-domain field $\mathcal U$, whereas `GlobalTheory.Unf.VolU` carries only `ν : Measure (UX D ρ)` and the existential proposition `IsUnitU`; (2) `om : Om V W` in `Gen` was called a "map" to endomorphisms rather than a group homomorphism into $\mathbb{C}$-linear endomorphisms, `JacL.per`/`JacL.perAll`/`handP` called `om₀`/`omz` a "Weil datum" rather than an `Om` homomorphism, and `flatS` (on the `\Lean` line) was not explicitly mentioned alongside $\mathrm{flat}_{BF},\mathrm{flat}_{FB}$; (3) `Gen` and `Gen.Is` restricted $\Omega$ to a second-countable Borel space, whereas Lean's `Gen` requires only `[MeasurableSpace Y]` and `Gen.Is` requires only `[TopologicalSpace Y] [MeasurableSpace Y]` (`SecondCountableTopology` and `BorelSpace` are hypotheses of `thetaLift_unfolding_integrated_over_family`, `res:P6.S6.R19.L5`~(a)). All three deviations repaired in place. |
| `res:P6.S6.R19.L5` | lemma | `GlobalTheory.T.thetaLift_unfolding_integrated_over_family` | `EXACT` | Part~(a) matches `GlobalTheory.T.thetaLift_unfolding_integrated_over_family` (= `GlobalTheory.Asc.unfold_family`) clause-for-clause (all 4 conclusions: integrability of `tot`, integrability of `ker` on $\mathcal B$, $L_{\mathfrak a}=\int T_{\mathfrak a}$, and measurable slice identity over $\mathcal B\cap S$). Parts~(b) and~(c) faithfully assemble `VanBessel.{gen, gen_is, gen_lhs, gen_ker}`, `VanJac.{gen, gen_is, gen_lhs}`, `besselMean_period_converges_continuous`, `besselPeriod_handedFunction_converges_continuous`, and `res:P4.S3.R13c`~(a)--(d). Minor statement clarifications applied in place: moved explicit second-countable Borel hypothesis on $\Omega$ into~(a), named the step character $\mathbf e$ in~(b)/(c), clarified the data of $\mathfrak a_{FB}$ in~(c), and made explicit that $P_J$ and $P_{FJ}$ in~(c) are formed with $(L',\zeta')=(L,\zeta)$. |
| `res:P6.S6.R19.rem` | remark | `(NONE)` | `DEVIATION` (minor) | Attributed a continuous automorphic function $\varphi$ to both `res:P6.S6.R18` and `res:P6.S6.R19`~(a), whereas `res:P6.S6.R19`~(a) takes a general quasi-periodic family $Y$ on $\mathrm{U}(W_0)(\mathbb{A})\times\mathrm{W}(W_0,L)$ rather than $\varphi$, and omitted that `res:P6.S6.R19.L5`~(c) specialises $Y$ to $Y_0(h_0,w)=\overline{\varphi(h_0)}\,(\omega_z(h_0,1)\Phi_0)(w)$. Repaired in place. |

### Verbatim `rhq.py` evidence

```lean
[structure] GlobalTheory.Asc.BesL  (Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/TowerEx.lean:33-44, dom=1)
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

[structure] GlobalTheory.Asc.JacL  (Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/TowerEx.lean:45-51, dom=1)
    45| structure JacL (D : D7) (ρ : ℕ) where
    46|   W : HSp D
    47|   W₀ : HSp D
    48|   d : HypDec W W₀ ρ
    49|   v0 : GlobalTheory.Unf.Vol W₀
    50|   vN : VolN d

[structure] GlobalTheory.Unf.VolU  (Development/AbelianVarietyTheory/Definitions/LatticeFrames/IsThetaFam.lean:34-37, dom=1)
    34| structure VolU (D : D7) (ρ : ℕ) where
    35|   ν : Measure (UX D ρ)
    36|   unit : IsUnitU D ρ ν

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

[structure] GlobalTheory.Asc.Gen.Is  (Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/PartFixed.lean:38-47, outside-cone)
    35| variable {ψ : AddChar (AF D.host.F) ℂ} {V V₀ W : HSp D} {ρ : ℕ} {Y : Type} [TopologicalSpace Y] [MeasurableSpace Y]
    36|   (a : Gen ψ V V₀ W ρ Y)
    38| structure Is : Prop where
    39|   weil : IsWeilDatumO ψ V W a.χV a.χW a.om
    40|   base : IsBase W a.x₀
    41|   sfin : SFinite a.m
    42|   g : Continuous a.g
    43|   th : ∀ y, IsTh ψ a.d W a.x₀ (a.Th y)
    44|   cont : Continuous fun p : Y × flagN a.d => a.Th p.1 p.2.1
    45|   small : ∃ M : Y → ℝ, Measurable M ∧ (∀ y, ∀ n ∈ flagN a.d, ‖a.Th y n‖ ≤ M y) ∧
    46|     ∀ k : ℕ, Integrable (fun y => M y * quotHeight V₀ (a.g y) ^ k) a.m

[theorem] GlobalTheory.T.thetaLift_unfolding_integrated_over_family  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/ThetaLiftUnfoldingIntegratedOverFamilyStatement.lean:11-13, dom=17)
    11| theorem _root_.GlobalTheory.T.thetaLift_unfolding_integrated_over_family : ∀ (D : D7) (ψ : AddChar (AF D.host.F) ℂ) (V V₀ W : HSp D) (ρ : ℕ) (Y : Type) [TopologicalSpace Y] [SecondCountableTopology Y] [MeasurableSpace Y] [BorelSpace Y] (a : Gen ψ V V₀ W ρ Y), a.Is → ∀ (G : GA D W → ℂ) (Φ : WO V W → ℂ), RapidDec W G → IsThetaFunO ψ V W Φ → ∀ 𝓑 : Set (GA D W), IsFundamentalDomain (GQ W ⊓ Rgrp W (rat a.x₀) : Subgroup (GA D W)) 𝓑 a.vW.μ → Integrable (a.tot G Φ) (a.totMeas 𝓑) ∧ IntegrableOn (a.ker G Φ) 𝓑 a.vW.μ ∧ a.lhs G Φ = ∫ p, a.tot G Φ p ∂(a.totMeas 𝓑) ∧ ∀ S : Set (GA D W), MeasurableSet S → ∫ h in 𝓑 ∩ S, a.ker G Φ h ∂a.vW.μ = ∫ p in {p | p.1.1 ∈ S}, a.tot G Φ p ∂(a.totMeas 𝓑)

[theorem] GlobalTheory.FlatSup.flat_sup_growth  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/LintegralLeOfTsum.lean:105-155, dom=6)
   105| theorem flat_sup_growth : ∀ (D : D7) (ψ : AddChar (AF D.host.F) ℂ) (V V₀ W W₀ : HSp D) (ρ σ : ℕ) (dV : HypDec V V₀ ρ) (dW : HypDec W W₀ σ) (s : Step ψ V V₀ W W₀ ρ σ) (x : Matrix (Fin W.rank) (Fin ρ) D.host.E), LinearIndependent D.host.E x.transpose → ∀ Φ, IsThetaFunO ψ V W Φ → ∃ (C : ℝ) (A : ℕ), ∀ g h y w, ‖flatS dV dW s (rat x) y (s.om (g, h) Φ) w‖ ≤ C * (height V g * height W h) ^ A

[theorem] GlobalTheory.T.unitaryQuotientHeight_comparable_wittDecomposition  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/UnitaryQuotientHeightComparableWittDecompositionStatement.lean:11-13, dom=33)
    11| theorem _root_.GlobalTheory.T.unitaryQuotientHeight_comparable_wittDecomposition : ∀ (D : D7) (S S₀ : HSp D) (ρ : ℕ) (d : HypDec S S₀ ρ), ∃ (C : ℝ) (a : ℕ), ∀ n ∈ flagN d, ∀ h, quotHeight S₀ h ≤ C * quotHeight S (n * d.emb0 h) ^ a ∧ quotHeight S (n * d.emb0 h) ≤ C * quotHeight S₀ h ^ a

[theorem] GlobalTheory.T.unitaryQuotientHeight_orthogonalSum_comparable  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/UnitaryQuotientHeightOrthogonalSumComparableStatement.lean:11-13, dom=13)
    11| theorem _root_.GlobalTheory.T.unitaryQuotientHeight_orthogonalSum_comparable : ∀ (D : D7) (S A B : HSp D) (o : OrthDec S A B), ∃ (C : ℝ) (a : ℕ), ∀ h, quotHeight A h ≤ C * quotHeight S (o.emb (h, 1)) ^ a ∧ quotHeight S (o.emb (h, 1)) ≤ C * quotHeight A h ^ a
```

## PROOF REVIEW

- **`res:P6.S6.R19.L5`~(a)**: Genuine, complete proof matching `ThetaLiftUnfoldingIntegratedOverFamily.lean` and `WittUnfoldedIntegralLeCoreQuotientHeight.lean` (Steps 1--4). Minor polish applied: replaced forward reference to identity~(I) of `res:P6.S6.R20` with the earlier Step~3~(iii) of `res:P6.S6.R18`, and removed the unnecessary hypothesis that $\mathcal B_0$ be Borel measurable in Step~4 (only $S$ is measurable, and $\mu_{\mathfrak a}(\mathcal B\cap S)$ is the restriction of $\mu_{\mathfrak a}(\mathcal B)$ to the measurable set $\{p:h\in S\}$).
- **`res:P6.S6.R19.L5`~(b), (c) — MAJOR DEFECT (disguised outline, repaired)**:
  - The verification of `(U1)`--`(U7)`, identification of $L_{\mathfrak a}$ and $k_{\mathfrak a,G,\Phi}$, measurability and $\Gamma_J$/$\Gamma_B$-invariance of $k$, and integrand identifications were genuine (though `(U7)` in~(b) unnecessarily invoked `unitaryQuotientHeight_orthogonalSum_comparable` for the elementary upper bound $\mathrm{ht}_{V_0}(o(h_0,1))\le 2C_o\,\mathrm{ht}_H(h_0)$).
  - However, the proofs of absolute convergence and continuity of $h\mapsto P^{\rm all}_{J,B}(\varphi,R(h)G,\mathrm{flat}_{BF}(\omega(1,h)\Phi))$ in~(b) (`GlobalTheory.T.besselMean_period_converges_continuous`, 273 lines) and of $h\mapsto P_B(\mathrm{hand}^{\rm P}_{FB}(\varphi,\Phi_0,\mathrm{flat}_{FB}(\omega(1,h)\Phi)),R(h)G)$ in~(c) (`GlobalTheory.T.besselPeriod_handedFunction_converges_continuous`, 166 + 100 lines) were compressed into one-sentence outlines that omitted:
    1. the proof of the polynomial sup-norm bound for flattenings $\abs{\mathrm{fl}(\omega(g,h)\Phi';x,y)(w)}\le C_0(\norm g\norm h)^{A_0}$ (`GlobalTheory.FlatSup.flat_sup_growth`, 155 lines), never proved anywhere in `P6_S6_c.tex`;
    2. the right-translated rapid-decay inequality (`GlobalTheory.RTransDecay.rapidDec_rTrans`) and the full chain of rational-invariance reductions, cocompactness of $N_W(E)\backslash N_W(\mathbb{A})$, continuity/bounds for the inner integrals $\mathcal I$ and $P(h,h_1)$, and dominated-convergence arguments;
    3. an honest `Ledger` accounting of the two non-trivial reduction-theory quotient-height lower bounds (`GlobalTheory.T.unitaryQuotientHeight_comparable_wittDecomposition`, dom=33, and `GlobalTheory.T.unitaryQuotientHeight_orthogonalSum_comparable`, dom=13), neither of which is proved in `P6_S6_c.tex` or stated in Appendix~A (`res:A.6.3`).
  - **Repairs applied**:
    1. Added complete, self-contained proofs of `flat_sup_growth` (from `res:P6.S6.R16.L5`~(d), cocompactness of $U_{\rho'}(E)\backslash U_{\rho'}(\mathbb{A}_E)$, (M3), and Tonelli) and `rapidDec_rTrans`, plus the 2-line direct proof of $\mathrm{ht}_{V_0}(o(h_0,1))\le 2C_o\,\mathrm{ht}_H(h_0)$ in~(b).
    2. Replaced both one-sentence outlines in~(b) and~(c) with full step-by-step proofs matching `BesMean.perAll_flBF_cont`, `PairKerBound`, `JacMean.handP_law`, and `JacMean.conclusion₂`, and noted `res:P4.S3.R13c`~(a)--(d) (including~(c)).
    3. Added an honest Ledger remark `res:P6.S6.R19.L5.ledger` documenting the two reduction-theory quotient-height lower bounds and their Lean derivation from `GlobalTheory.T.unitaryQuotientHeight_le_of_no_short_vector` (dom=16) and `GlobalTheory.T.le_adelicVectorSizeProduct_mul_unitaryQuotientHeight_pow` (dom=14).

### Compilation and hygiene

- `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P6_S6_c.tex" --name P6_S6_c_stCref`: `OK`, 63 pages, `0 undefined control sequences`, `0 multiply defined labels`, `0` `"Missing character:"` lines, `0` overfull boxes in edited lines 463--645 (123 pre-existing overfull boxes > 10pt unchanged), pure 7-bit ASCII, LF line endings preserved, all `\cref` targets resolve locally or in `label_index.tsv`.

## CHANGED OR ADDED RESULTS

- `res:P6.S6.R19.D1` (edited)
- `res:P6.S6.R19.L5` (edited)
- `res:P6.S6.R19.L5.ledger` (added)
- `res:P6.S6.R19.rem` (edited)
