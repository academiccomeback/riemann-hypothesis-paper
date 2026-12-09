# Pass 3 Referee Report (Blind Unfolding): `P7_S7_g`

Private blind-unfolding notes (completed prior to reading `P7_S7_g.tex`, `P7_S7_g.closure.md`, or the Pass 3 section of `P7_S7_g.evidence.md`): `E:/Riemann Hypothesis/paper/tex/build/scratch_ref3_P7_S7_g/blind_lean_notes.md`.

Build after referee repairs (`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P7_S7_g.tex" --name P7_S7_g_g`): OK, 64 pages, 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character` lines in `main.log`, 0 unknown `\cref`/`\eqref`/`\ref` targets against `label_index.tsv` + local labels, 0 non-ASCII characters, pure CRLF line endings (1,133 lines), 0 `\texttt` inside formal theorem/lemma statements, 0 bare variable `m` in Pass 3 math. Diff against `before_pass3/P7_S7_g.tex`: 0 deleted labels, 0 lost `\Origin`/`\Lean` lines, 1 remaining Ledger remark (`res:P7.S7.R13.Ledger`, narrowed to 1 item `(L1)`).

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| `res:P7.S7.R13.L25` | `Formalism.MainNotions.flipOneThree.Pf.model_identification_of_explicit_map` | `EXACT` | None. Every hypothesis and all clauses of `ModelIdentification` matched field-by-field; statement unchanged in Pass 3. | None. |
| `res:P7.S7.R13.L32` | `Formalism.CountingSumsFrames.Top.gaussProj` | `EXACT` | None. Clauses (a)--(d) match `slTwo`, `harProj`, `levelProj`, `gaussProj`, `gaussLemmaH`, `levelLattice`, `fockLatticeProjection_holds`, and `Har4.multinomial_factorization_le`; part (c) proves a strictly stronger valid form for arbitrary subrings $R'\subseteq K$. | None. |
| `res:P7.S7.R13.L26` | `Formalism.MainNotions.flipOneThree.Pf.single_weight_of_model_identification` | `EXACT` | None. Matches `SingleWeightFacts` and `oneTop_abs` field-by-field; statement unchanged in Pass 3. | None. |
| `res:P7.S7.R13.L33` | `Formalism.MainNotions.flipOneThree.Pf.tauP` | `EXACT` | None. Clauses (a)--(b) match `DetDivP` (`detDivP`) and `TauP` (`tauP`) field-by-field. | None. |
| `res:P7.S7.R13.L34` | `Formalism.MainNotions.flipOneThree.Pf.liftP` | `EXACT` | None. Clauses (a)--(d) match `SubCoeffP`, `LiftP`, `SubMuP`, `TopLineP`, `LamEquivP`, `LamEvalP`, `LamMulP`, and `LamMemP` field-by-field. | None. |
| `res:P7.S7.R13.L28` | `Formalism.MainNotions.flipOneThree.Pf.contraction_of_pairing_GL` | `EXACT` | None. Matches `QPh` (`qPh_proved`) and `ContractionStandardLattice` (`contraction_of_pairing_GL`) field-by-field; statement unchanged in Pass 3. | None. |
| `res:P7.S7.R13.L35` | `Formalism.MainNotions.G.GLWeightTheory.isotypic_projector_theorem_field` | `EXACT` | None. All five clauses (a)--(e) match `InvariantProjectionField`, `NablaDeltaComparisonField`, `IsotypicProjectorTheoremField`, `TranslateCorollaryField`, and `FilteredProjectorCorollaryField` field-by-field. | None. |
| `res:P7.S7.R13.L36` | `Formalism.MainNotions.G.GLWeightTheory.valuation_field` | `WRONG` | Part (d) stated `Condition (Adm14) of \cref{res:P7.S7.R40.D1} holds`. In `P7_S7_e.tex` (line 1323), `(Adm14)(ii)` omits `$p$ prime` (stating only `for $p\ge5$`). Without `$p$ prime`, `(Adm14)(ii)` is **false**: at $p=6,t=1,\sigma=\{0\},\rho=0,M=4,c=1$, the degree bound gives $l\le\floor{4/6+1}=1$, so any $\gamma_0+\gamma_1 e'\pmod 6$ is affine in $e'$, whereas $\binom{6e'}{4}\bmod 6$ takes values $0,3,3$ at $e'=0,1,2$ ($2\cdot 3\equiv0\not\equiv3\pmod 6$). Lean's `DerivativeDigitExpansion` explicitly requires `p.Prime`. Also `(Adm13)(ii)` and `(Adm14)(i)` leave $n\ge1$ implicit, and `(Adm14)(iii)` leaves $\rho'_{k'}=\rho_{k'}$ ($k'\ne k$) implicit. | Added explicit qualifiers `(with $n\ge1$ in \textup{(Adm13)}\,(ii))` in (c) and `(with $n\ge1$ in \textup{(i)}, $p$ prime in \textup{(ii)}, and $\rho'_{k'}=\rho_{k'}$ for $k'\ne k$ in \textup{(iii)})` in (d); requested upstream fix in `P7_S7_e.tex`. |
| `res:P7.S7.R13.L37` | `Formalism.MainNotions.LemmaBAlt.prvB1_of_D7` | `EXACT` | None. Clauses (a)--(d) match `(Adm7)` (`prvB1_of_D7`), `(Adm10)` (`coefficientDependence`), `ColumnFamilies.Top.b11`, and `PolBridge.combined_weight_of_nested_sets` (part (d) proves a slightly stronger valid form using only the first conjunct of `SaturatedLowerSetSpan`). | None. |
| `res:P7.S7.R13.L30` | `Formalism.MainNotions.G.extended_windows_theorem` | `WRONG` | Parts (a) and (b) asserted `(Adm14)` and `(Adm1)`--`(Adm20)` of `res:P7.S7.R40.D1` without qualifying `$p$ prime` in `(Adm14)(ii)`, inheriting the same false statement as `L36`~(d). | Qualified `(Adm14)` in (a) and `(Adm1)`--`(Adm20)` in (b) with `(with $p$ prime in \textup{(Adm14)}\,(ii), as in \cref{res:P7.S7.R13.L36})`. |
| `res:P7.S7.R13.L31` | `Formalism.MainNotions.G.first_theorem_admitted_closed` | `DEVIATION` | True summary of `AdmBE D = ClosedA (AdmB D)`, but omitted universal quantification over conductors $c$ (satisfying `CBoundI`) in `admB2`/`admB3` and over margins $0\le\varrho'\le b'/(kp^{G'}Y)$ in `admB3` (since `L16a` specialised to $c=c_4,m_0$), and inaccurately stated `"These remaining clauses are not unfolded in this paper"` even though all twelve tool clauses of `AdmT` are unfolded across `L35`, `L37`~(c), and `R40` save for the three unused sub-clauses `b9, b10, b19` inside the sixth conjunct. | Made universal quantification over conductors $c$ and margins $0\le\varrho'\le b'/(kp^{G'}Y)$ explicit, paired the extended model-rank bound with `($\mathcal A$3)`, and clarified which tool clauses are unfolded across `L35`, `L37`~(c), and `R40`. |

### Verbatim `rhq.py` evidence for every `WRONG` and `DEVIATION`

For `res:P7.S7.R13.L36` and `res:P7.S7.R13.L30` (`WRONG`: `DerivativeDigitExpansion` requires `p.Prime`):

```lean
[def] Formalism.MainNotions.CovariantDegrees.DerivativeDigitExpansion  (Formalism/SharpRestriction/GrowthBounds/CovariantDegrees.lean:244-251, dom=1)
   244| def DerivativeDigitExpansion (_D : Formalism.BasicNotions.D7) : Prop :=
   245|   ∀ p : ℕ, p.Prime → 5 ≤ p → ∀ (t : ℕ) (σ : Type) [Fintype σ] (rho M : σ → ℕ), (∀ k, rho k < p ^ t) →
   246|     ∀ c : ℕ, ∃ (T : Finset (σ → ℕ)) (γ : (σ → ℕ) → ℤ),
   247|       (∀ l ∈ T, ((∑ k, l k : ℕ) : ℝ) ≤ ((∑ k, M k : ℕ) : ℝ) / ((p ^ t : ℕ) : ℝ) + c) ∧
   248|       (∀ l ∈ T, ∀ k, M k ≤ rho k + p ^ t * l k) ∧
   249|       ∀ e' : σ → ℕ, (p : ℤ) ^ c ∣
   250|         ((∏ k, (((rho k + p ^ t * e' k).choose (M k) : ℕ) : ℤ)) - ∑ l ∈ T, γ l * ∏ k, (((e' k).choose (l k) : ℕ) : ℤ))
```

For `res:P7.S7.R13.L31` (`DEVIATION`: universal quantification over `c` and `mm` in `admB2`/`admB3`, and exact structure of `AdmT` in `first_theorem_tools_admitted`):

```lean
[def] Formalism.MainNotions.flipOneThree.admB3  (Formalism/SharpRestriction/GrowthBounds/ProjectionLemmaBaseLevel.lean:158-176, dom=1)
   158| def admB3 (_D : Formalism.BasicNotions.D7) (C₀ CH CE1 CE2 Ckap Cc Cs : ℝ) : Prop :=
   159|   ∀ (p : ℕ) (W Qq O Kf : Type) [CommRing W] [IsDomain W] [IsDiscreteValuationRing W] [Field Qq] [Algebra W Qq]
   160|     [CommRing O] [IsDomain O] [IsDiscreteValuationRing O] [Field Kf] [Algebra O Kf]
   161|     (ι : Qq →+* Kf) (σ : Qq ≃+* Qq) (j : W →+* O) (w : O)
   162|     (n' m : ℕ) [NeZero m] (TT : Finset (Fin n')) (G' N₁ : ℕ) (Y Yb : ℝ) (a : ℕ) (b' bl bu : ℝ)
   163|     (ccl Dp cStar : ℕ) (aT bT : Fin n' → ℕ) (c : ℕ),
   164|     UnramifiedQuadraticSetting p n' W Qq O Kf ι σ j w →
   165|     HypI C₀ CH p n' m TT G' N₁ Y Yb a b' bl bu ccl Dp cStar →
   166|     WinX TT m Y a bl bu (2 * cleaningBudget C₀ m N₁ a b') (2 * cleaningBudget C₀ m N₁ a b') aT bT →
   167|     CBoundI Cc p m TT a ccl cStar c →
   168|     ∀ mm : ℝ, 0 ≤ mm → mm ≤ b' / (((m : ℝ) + 1) * (p : ℝ) ^ G' * Y) →
   169|       let kp := kappaMarginBound Ckap TT.card ((m : ℝ) + 1) ((p : ℝ) ^ G') mm N₁ b' Y
   170|         (lowerErrorTerm' C₀ CE1 CE2 p m G' N₁ a b' c) a (LaI C₀ N₁ a)
   171|       (1 - kp) * (dimHH (m := m) Kf TT aT bT : ℝ) ≤
   172|           gaussianNumber (p ^ n') (m + 1) *
   173|             ∏ jj, (segRank O p m (segI C₀ CE1 CE2 p n' m TT G' N₁ Y a b' c bT jj) (segATop TT aT jj)
   174|               (segAPlus TT aT jj) mm : ℝ) ∧
   175|         kp ≤ Cs * TT.card * N₁ / Y

[theorem] Formalism.MainNotions.G.first_theorem_tools_admitted  (Formalism/SharpRestriction/GrowthBounds/PlaneCountTheoremWithConstants.lean:1230-1237, dom=276)
  1230| theorem first_theorem_tools_admitted (h70 : ExtremalProjectorTools) (h : Loc8All) (D : D7) : flipOneThree.AdmT D := by
  1231|   obtain ⟨⟨⟨_, hT12, hT13, _, hC15⟩, _, _, _, _⟩, ⟨hA1, hA3, _, _, _, _, _⟩, hA2⟩ := tool_statements_hold h70 D
  1232|   exact ⟨Joints.invariant_denominator_gives_exponent_data D hT12, Joints.integral_invariants_give_exponent_data D ⟨hT13, hC15⟩, h70.extremalProjectorAlt D,
  1233|     ⟨h.tKP1 D, h.tKP2 D, h.tKP3 D, h.tRES D⟩, Joints.degree_bounds_give_exponent_data D ⟨hA1, hA2, hA3⟩,
  1234|     ⟨ColumnFamilies.Top.b9 D, ColumnFamilies.Top.b10 D, ColumnFamilies.Top.b11 D, ColumnFamilies.Top.b19 D⟩, ⟨h.tCartanDomain, h.tCartanOnto⟩,
  1235|     ⟨h.lWitt, h.tFlatTop, h.tFlatHH⟩, ⟨h.hyperLatticeBasis, h.hyperDualInclusion, h.tBePerfect, h.tHLSpans⟩, h.tTestSide,
  1236|     h.tLPOneEvery, ⟨h.windowClauseThree D, h.lWeylV⟩⟩
```

## PROOF REVIEW

All 58 Pass 3 `\LeanRef` pointers (plus the 5 added by the referee) exist in Lean (`rhq.py sig`), and all `\cref`/`\eqref` targets resolve cleanly. Proofs of `L25`, `L32`, `L26`, `L33`, `L34`, `L28`, and `L30` were found sound and complete modulo the remaining Ledger sub-cone `(L1)`. Two blockers (the two `WRONG` statements above), five major proof errors/gaps, and four minor issues were found and repaired in place:

1. **Unit:** `res:P7.S7.R13.L36`~(d) & `res:P7.S7.R13.L30`~(a),(b) | **Severity:** `blocker` (2 blockers)
   - **Issue:** Unqualified citation of `(Adm14)(ii)` of `res:P7.S7.R40.D1` (which omits `$p$ prime` in `P7_S7_e.tex`) makes both statements false (counterexample $p=6,t=1,\sigma=\{0\},\rho=0,M=4,c=1$). Verbatim evidence pasted above (`DerivativeDigitExpansion`).
   - **Fix applied:** Added explicit `$p$ prime` (and $n\ge1$, $\rho'_{k'}=\rho_{k'}$) qualifiers in `L36`~(c),(d) and `L30`~(a),(b), noted `$p$ prime` in `L36`~(d)(ii) proof, and logged an upstream request for `P7_S7_e.tex`.

2. **Unit:** `res:P7.S7.R13.L37`~(b) (line 1049) | **Severity:** `major`
   - **Issue:** Both transition-matrix conjugations were **inverted**: the proof wrote $D_i^{-1}\sigma^{\mathrm{pos}_i}(g'^{-1}g)D_i$ (for $\epsilon_i=+$) and $D_i'^{-1}\sigma^{\mathrm{pos}_i}(g^{-1}g')^T D'_i$ (for $\epsilon_i=-$). With $D_i=\operatorname{diag}(1^r,\varpi_O^K)$, $(D_i^{-1}AD_i)_{bc}=\varpi_O^{-1}A_{bc}$ for $b\ge r>c$, which is NOT known divisible by $\varpi_O$ (we only have $p\mid(g'^{-1}g)_{bc}$ and $p\mid(g^{-1}g')_{bc}$ for $b<r\le c$). The true integral transition matrices are $D_i\sigma^{\mathrm{pos}_i}(g'^{-1}g)D_i^{-1}$ and $D'_i\sigma^{\mathrm{pos}_i}(g^{-1}g')^T(D'_i)^{-1}$.
   - **Verbatim Lean evidence** (`Formalism/SharpRestriction/GrowthBounds/FrobeniusPaths/LiftSubstitutionCoeffDivisible.lean:345-380`):
     ```lean
        345|     have hNO : ∀ b, NO p f O LL g g' l c b = psiO p f O (LL.pos l) ((g'⁻¹ * g) c b) := by
        346|       intro b
        347|       unfold NO
        348|       rw [if_pos hv]
        349|     have hterm : ∀ b, C (algebraMap O (KK O) (dW O w LL r l b)) * (X (l, c) * C (algebraMap O (KK O) (A l c b))) *
        350|           C (sigMat p f O g⁻¹ (LL.pos l) b a) =
        351|         X (l, c) * C (algebraMap O (KK O) (dW O w LL r l c) * sigMat p f O (g'⁻¹ * g) (LL.pos l) c b *
        352|           sigMat p f O g⁻¹ (LL.pos l) b a) := by
     ...
        372|     have hNO : ∀ b, NO p f O LL g g' l c b = psiO p f O (LL.pos l) ((g⁻¹ * g') b c) := by
        373|       intro b
        374|       unfold NO
        375|       rw [if_neg hv]
        376|     have hterm : ∀ b, C (algebraMap O (KK O) (dW O w LL r l b)) * (X (l, c) * C (algebraMap O (KK O) (A l c b))) *
        377|           C (sigMat p f O g (LL.pos l) a b) =
        378|         X (l, c) * C (algebraMap O (KK O) (dW O w LL r l c) * sigMat p f O g (LL.pos l) a b *
        379|           sigMat p f O (g⁻¹ * g') (LL.pos l) b c) := by
     ```
   - **Fix applied:** Corrected both conjugated matrices in `L37`~(b) proof to $D_i\,\sigma^{\mathrm{pos}_i}(g'^{-1}g)\,D_i^{-1}$ and $D'_i\,\sigma^{\mathrm{pos}_i}(g^{-1}g')^T\,(D'_i)^{-1}$ and stated explicitly which off-diagonal entries pick up $\varpi_O^{-1}$.

3. **Unit:** `res:P7.S7.R13.L35`~(b) (line 979) | **Severity:** `major`
   - **Issue:** Asserted without proof that $\nabla_O(E,\lambda,v)$ and $\Delta_O(E,v)$ are finitely generated spanning $V$ over $K$ and that $v\in\nabla_O(E,\lambda,v)$, skipping two genuine arguments (`highest_vector_integrality`, `dom=23`, and `nabla_finitely_generated` / `nabla_to_delta_maps_fg`).
   - **Verbatim Lean evidence**:
     ```lean
     [theorem] Formalism.MainNotions.G.GLWeightTheory.highest_vector_integrality  (Formalism/SharpRestriction/GrowthBounds/RootWeights/LoweringSpanHighestComponentIntegral.lean:97-101, dom=23)
         97| theorem highest_vector_integrality : HighestWeightVectorIntegrality := by
         98|   intro p n' O _ _ _ S hG n _ lam V _ _ _ _ E v hI
         99|   haveI := dvr_fraction_field_char_zero_prime S hG.prime
        100|   exact highest_vector_mem_nabla hI.1 hI.2.2.1
     [theorem] Formalism.MainNotions.G.GLWeightTheory.nabla_finitely_generated  (Formalism/SharpRestriction/GrowthBounds/RootWeights/ExistsScalarMultipleMemDelta.lean:58-73, dom=1)
         58| theorem nabla_finitely_generated [NeZero n] [CharZero (KK O)] [FiniteDimensional (KK O) V] {E : GLOps n (KK O) V}
         59|     {lam : Fin n → ℤ} {v : V} (hI : IsIrrHW E lam v)
     [theorem] Formalism.MainNotions.G.GLWeightTheory.nabla_to_delta_maps_fg  (Formalism/SharpRestriction/GrowthBounds/RootWeights/ExistsScalarMultipleMemDelta.lean:31-57, dom=4)
         31| theorem nabla_to_delta_maps_fg [NeZero n] [CharZero (KK O)] [FiniteDimensional (KK O) V] {E : GLOps n (KK O) V}
     ```
   - **Fix applied:** Wrote out both arguments in `L35`~(b): $\mathcal U_\Z$-stability of the lowering divided-power span $L_-$ and strict increase of $\sum_a a\mu_a$ showing $L_-\cap V_\lambda=Ov$ (hence $v\in\nabla_O$ and $\Delta_O\subseteq\nabla_O$), followed by point-separation of $\{\xi\circ u\}$ embedding $\nabla_O,\Delta_O$ into $O^d$ and $\mathcal H$ into $O^{d^2}$.

4. **Unit:** `res:P7.S7.R13.L36`~(a) (line 1012) | **Severity:** `major`
   - **Issue:** Converse claimed "specialising $\mathbf g^{-1}$ to products of transvections and diagonal matrices shows..." without passing to $k_1[T,T^{-1}]$; over a finite field $R$, scalar specialisation of $t\in R$ does not separate the divided powers $E^{\mathcal L,S,(q)}_{ab}$ in $\sum_{q\ge0}t^q E^{\mathcal L,S,(q)}_{ab}$.
   - **Verbatim Lean evidence** (`PropertySubmoduleWeightEntryComponent.lean:123-153`):
     ```lean
     [theorem] Formalism.MainNotions.G.GLWeightTheory.weights_property_of_generic_translate  (Formalism/SharpRestriction/GrowthBounds/RootWeights/PropertySubmoduleWeightEntryComponent.lean:123-153, dom=7)
        123| theorem weights_property_of_generic_translate (hT : TransvectionExpansion) (hTo : TorusActsThroughWeight) (hSp : GenericMonomialsSpecialise) (G : MvPolynomial (ι × Fin n) R)
        124|     (hG : ∀ m ∈ (genericTranslate LL S G).support, Pr (wtS LL S m j)) :
        125|     ∀ mu ∈ polWts LL S (polGenSub R LL S G), Pr (mu j) := by
        126|   classical
        128|   have hG0 : G ∈ weightEntryPropertySubmodule LL S j Pr := by
        129|     intro k1 _ φ g0 g0inv h m hm
        130|     exact hG m (hSp R ι LL n S k1 φ g0 g0inv h G hm)
        132|   have hclos : ∀ u ∈ Submonoid.closure (polUZgens R LL S),
        133|       ∀ x ∈ weightEntryPropertySubmodule LL S j Pr, u x ∈ weightEntryPropertySubmodule LL S j Pr := by
     ```
   - **Fix applied:** Replaced the broken converse sentence in `L36`~(a) with the full $\mathcal W_{\mathrm{Pr}}$ submodule argument over arbitrary commutative $R$-algebras $k_1$ and Laurent-polynomial matrices $g_0 T_{ab}(T), g_0\operatorname{diag}(1,\dots,T,\dots,1)\in\GL_n(k_1[T,T^{-1}])$, evaluating at $k_1=R, g_0=I_n$.

5. **Unit:** `res:P7.S7.R13.L35`~(e)(ii) (line 990) | **Severity:** `major`
   - **Issue:** Cited `res:P7.S7.R40.L32`~(4) (which only covers $i<j$, omitting $i=j$) and asserted without proof that Fock-adjointness of $E^{\mathcal L,S_i}_{ab}$ implies Fock-orthogonality of distinct isotypic components $\mathrm{Iso}_{S_i}(\mu)$ (which can share weights).
   - **Verbatim Lean evidence** (`ContravariantOrthogonalityHolds.lean:110-131`):
     ```lean
     [theorem] Formalism.MainNotions.G.GLWeightTheory.contravariant_orthogonality_holds  (Formalism/SharpRestriction/GrowthBounds/RootWeights/ContravariantOrthogonalityHolds.lean:110-131, dom=2)
        110| theorem contravariant_orthogonality_holds : ContravariantIsotypicOrthogonal := by
        111|   intro K V _ _ _ _ n E hE B hB lam mu hne x hx
        112|   unfold isoSub at hx
        113|   induction hx using Submodule.span_induction with
        114|   | mem x hx =>
        115|     obtain ⟨u, hu, v, hv, rfl⟩ := hx
        116|     unfold Umon at hu
        117|     induction hu using Submonoid.closure_induction_left with
        118|     | one =>
        119|       intro y hy
        120|       exact hwv_orthogonal_lowering_span B hB hne hv (isotypic_le_lowering_span hE mu hy)
     ```
   - **Fix applied:** Added explicit $i=j$ commutation and the dominance-order proof of Fock-orthogonality of distinct $\mathrm{Iso}_{S_i}(\mu)$ in `L35`~(e)(ii).

6. **Unit:** `res:P7.S7.R13.L31` (lines 1082--1084) | **Severity:** `major`
   - **Issue:** Hid the real arguments for `(A1)` and `(A3)` of `res:P7.S7.R21.L5` behind `\LeanRef{...positivity_condition_eventually}` and `\LeanRef{...exponent_bound_eventually}` (`dom=25`), leaked obfuscated Lean terminology ("Archimedean signature and restricted-index clauses") for the coordinate-ring clauses `(A4)`--`(A7)` of $\GL_{r'+1}$, and failed to cite `res:P7.S7.R40.L26`~(e) for `(A4)`.
   - **Verbatim Lean evidence** (`CountingStatementReduction.lean:2178-2190, 2217-2233`):
     ```lean
     [theorem] Formalism.MainNotions.G.CountingStatementReduction.positivity_condition_holds  (Formalism/SharpRestriction/GrowthBounds/CountingStatementReduction.lean:2217-2233, dom=36)
       2217| theorem positivity_condition_holds (D : Formalism.BasicNotions.D7) (C0 CYb Cde Ck CD Cb CE1 CE2 Cc : ℝ) (hCYb : 1 ≤ CYb) (hCE1 : 0 ≤ CE1)
       2218|     (hCE2 : 0 ≤ CE2) (X : flipOneThree.Inst) : adm1 D C0 CYb Cde Ck CD Cb CE1 CE2 Cc X := by
     [theorem] Formalism.MainNotions.G.CountingStatementReduction.exponent_bound_of_positivity  (Formalism/SharpRestriction/GrowthBounds/CountingStatementReduction.lean:2178-2190, dom=23)
       2178| theorem exponent_bound_of_positivity (D : Formalism.BasicNotions.D7) (C0 CYb Cde Ck CD Cb CE1 CE2 Cc : ℝ) (X : flipOneThree.Inst)
       2179|     (h1 : adm1 D C0 CYb Cde Ck CD Cb CE1 CE2 Cc X) : adm3 D C0 CYb Cde Ck CD Cb CE1 CE2 Cc X := by
     ```
   - **Fix applied:** Replaced the opaque summary in `L31` proof with explicit derivations of `(A1)` (from `L35`~(e) at $N=1$), `(A2)` (from `L35`~(b)), `(A3)` (via $P=e'\circ\pi_\lambda$), and cited `res:P7.S7.R40.L26`~(e) alongside `key_positivity_condition` and `res:P7.S7.R40.L27`--`L29` for the four coordinate-ring clauses `(A4)`--`(A7)`.

7. **Minors (4, all repaired in place):**
   - `res:P7.S7.R13.L35`~(a),(e)(iii) and `res:P7.S7.R13.L36`~(e): added explicit $n=0$ edge-case handling before invoking `res:A.6.20` and `res:A.6.22` (which assume $n\ge1$).
   - `res:P7.S7.R13.L35`~(c),(e)(i): added 1-line $\mathfrak{sl}_2$-reflection justification for $\mu_a-\mu_{c_1}\le\ell(E,V)$ in (c) and ultrametric inequality for sums in (e)(i).
   - `res:P7.S7.R13.L36`~(d)(i) & `res:P7.S7.R13.L37`~(d): displayed the explicit twisted Taylor identity $\sum_\beta Y^\beta(\mathbf t_{n-1}\cdot\partial^{(\beta)}F)(X)=(\mathbf t_{n-1}\cdot F)(X+\mathbf t_{n-1}^{-1}\cdot Y)$ in `L36`~(d)(i), and added the 1-sentence `mem_ycond_iff` characterization linking $\operatorname{YC}_i(\vartheta_q)$ to $\lambda_{1,\{l<i\}}(G)\le\vartheta_q$ in `L37`~(d).
   - `res:P7.S7.R13.L31` statement deviation noted and repaired in the table above.

## LEDGER REMARKS

One Ledger remark remains: `res:P7.S7.R13.Ledger`, narrowed in Pass 3 to a single honest open item `(L1)` covering the remaining column-family path-basis and splitting sub-cones ($\approx 1{,}690$ declarations, $\approx 19{,}200$ lines):
- `ColumnFamilies.Top.a2` / `GelfandTsetlinBases.Top.psiPath_basis` (`dom=20`) for `(Adm15)`,
- the remaining five splitting clauses of `ColumnFamilies.splitting_package_holds` (`dom=428`): `(Adm5)` (`automorphicSideConclusion_of_pathBasis`, `dom=55`), `(Adm6)` (`splitting_third_part_holds`, `dom=110`), `(Adm8)` (`lemma_B2`, `dom=9`), `(Adm9)` (`nested_sets_lemma_of_admitted`, `dom=49`), and `(Adm11)`/`(Adm20)` (`canonical_translate_jet_identity`, `dom=4`),
- `ColumnFamilies.Top.b15` / `admissible_lowerSet_span` (`dom=5`, via `lower_set_types_span`, `dom=12`) needed for `(A8)` in `L37`~(d), plus the three unused formal-package sub-clauses `ColumnFamilies.Top.{b9,b10,b19}` (`dom=70,132,59`).

All 17 Lean names and `dom` counts in `res:P7.S7.R13.Ledger` were verified verbatim via `rhq.py sig`. The label `res:P7.S7.R13.Ledger` is also cited externally by `P14_S3_a.tex` and `P14_S3_b.tex` and is properly preserved.

## CHANGED OR ADDED RESULTS

- `res:P7.S7.R13.L25` (proof completed in Pass 3)
- `res:P7.S7.R13.L32` (added in Pass 3)
- `res:P7.S7.R13.L26` (proof updated in Pass 3)
- `res:P7.S7.R13.L33` (added in Pass 3)
- `res:P7.S7.R13.L34` (added in Pass 3)
- `res:P7.S7.R13.L28` (proof completed in Pass 3)
- `res:P7.S7.R13.L35` (added in Pass 3; proof repaired by Referee 3)
- `res:P7.S7.R13.L36` (added in Pass 3; statement and proof repaired by Referee 3)
- `res:P7.S7.R13.L37` (added in Pass 3; proof repaired by Referee 3)
- `res:P7.S7.R13.L30` (statement and proof updated in Pass 3; statement repaired by Referee 3)
- `res:P7.S7.R13.L31` (proof updated in Pass 3; statement and proof repaired by Referee 3)
- `res:P7.S7.R13.Ledger` (narrowed from 3 items to 1 item `(L1)` in Pass 3)

## CHANGED BY THE REFEREE

res:P7.S7.R13.L36
res:P7.S7.R13.L30
res:P7.S7.R13.L31

## REQUESTS TO OTHER FILES

- `paper/tex/sections/P7_S7_e.tex` (line 1323, `res:P7.S7.R40.D1`): add `prime` to `(Adm14)`~(ii) (`for $p\ge5$ prime`, matching `CovariantDegrees.DerivativeDigitExpansion`); optionally make `$n\ge1$` explicit in `(Adm13)`~(ii) and `(Adm14)`~(i) and `$\rho'_{k'}=\rho_{k'}$ for $k'\ne k$` explicit in `(Adm14)`~(iii).
- `paper/tex/reviews/label_index.tsv`: register `res:P7.S7.R13.L32`--`res:P7.S7.R13.L37` and equations `eq:R13-L32-sl2`, `eq:R13-L35-invbound`.
- Global generated inventories (`P16_S13_c.tex`, `P16_S15.tex`): refresh the Ledger summary for `res:P7.S7.R13.Ledger` (now narrowed to 1 item `(L1)`).
