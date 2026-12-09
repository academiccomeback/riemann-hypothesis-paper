# Pass 3 Independent Blind-Unfolding Referee Report: `P6_S4_a`

Independent blind-unfolding referee audit of Pass 3 closure of `E:/Riemann Hypothesis/paper/tex/sections/P6_S4_a.tex` (2026-12-06). Blind Lean notes were written first in `E:/Riemann Hypothesis/paper/tex/build/scratch_ref3_P6_S4_a/blind_lean_notes.md` strictly before reading `P6_S4_a.tex`, `P6_S4_a.closure.md`, or `CLOSURE (PASS 3)` of `P6_S4_a.evidence.md`.

Final build after referee repairs (`build_section.py ... --name P6_S4_a_g`): **OK**, 61 pages, `0` undefined control sequences, `0` multiply defined labels, `0` `"Missing character"` lines in `main.log`, `0` non-ASCII characters in `P6_S4_a.tex`, consistent CRLF line endings (857 CRLF, 0 LF-only), `0` remaining Ledger remarks, `0` deleted non-Ledger labels, `0` lost `\Origin`/`\Lean` lines.

## STATEMENT AUDIT

All 23 numbered results in the Pass 3 audit union were blindly unfolded field-by-field before reading the printed text (plus the 2 changed remarks `rem:P6.S4.R02a.ledger` and `rem:P6.S4.R03.ledger`, which have no Lean roots and are reviewed under `## LEDGER REMARKS`). Verdicts below describe the closer's text **before** referee repair: **14 `EXACT`, 2 `DEVIATION`, 7 `WRONG`, 0 `NOT CHECKED`**.

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| `res:P6.S4.R02.L12` | `GlobalTheory.T.realThetaCorrespondence_upwardPair_both_directions` | `WRONG` | Part (b) claimed "non-empty parameter lists $(\mathbf l_1,\mathbf l_2)$ and $(\mathbf l'_1,\mathbf l'_2)$" (false when one block is empty, e.g. definite signature) and omitted the explicit `IsParam` requirement; Lean `PairLift.Rule` requires `1 ≤ p + q`, `1 ≤ r + s`, `IsParam lam`, `IsParam lam'`. | Repaired part (b) to state pairs of lists with $\mathsf p+\mathsf q\ge1$, $\mathsf p'+\mathsf q'\ge1$, and regular parameters $\lambda,\lambda'$ in both directions. |
| `res:P6.S4.R02.L13` | `GlobalTheory.T.exists_realIntertwiners_upwardThetaPair` | `EXACT` | Exact match; minor notation slip wrote "bilinear map $\mathrm{Pol}\otimes\mathrm{Sm}\to\mathrm{Sm}$". | Changed $\otimes$ to $\times$ in statement (and proofs of `L15`, `L16`). |
| `res:P6.S4.R02.L14` | `GlobalTheory.T.evenThetaStep_realZeta_nonvanishing` | `EXACT` | Exact match to `EvenOnto.RealZeta` (`realZeta`). | None needed. |
| `res:P6.S4.R02.L15` | `GlobalTheory.EvenOnto.UpLift.upSpan` | `EXACT` | Exact match to `EvenOnto.UpSpan` (`UpLift.upSpan`). | None needed on statement (proof repaired; see Proof Review). |
| `res:P6.S4.R02.L10` | `GlobalTheory.T.even_theta_step_adjoint_nonzero_transferred_params` | `DEVIATION` | First Lean root is the abstract implication `FinDim → ParOfVal → UpSpan → UpAdj → UpPar → UpNe → StepUp`; printed statement states `StepUp` under the concrete Appendix A hypotheses (discharging the six properties inside the proof). | Added an explicit parenthetical in the statement recording the abstract six-property form, and a matching sentence at the end of the proof citing `GlobalTheory.EvenOnto.stepUp`. |
| `res:P6.S4.R02.L2` | `GlobalTheory.T.twist_even_surjective_of_representatives` | `EXACT` | Correctly proved weaker form adding explicit Appendix A classical hypotheses (`A.5.2`, `A.5.3`, `A.5.5`) entering through `res:P4.S4.R03`. | None needed. |
| `res:P6.S4.R02.L3` | `GlobalTheory.T.testGridCommonData_properties_hold` | `EXACT` | Exact match to `CoreOnto.ComOK` (with `gridCom`). | None needed. |
| `res:P6.S4.R02.L4` | `GlobalTheory.T.testGridStageLatticesProperties_proof` | `EXACT` | Exact match to `CoreOnto.StageOK` and `CoreOnto.ReLatLaw` (`selfDualLattice_changeOfLattice_laws`). | None needed. |
| `res:P6.S4.R02.L7` | `GlobalTheory.T.core_chain_pre_steps_exist_of_depth_congruence` | `WRONG` | Clause (i) falsely called the step "a stable-range step of length $\mathsf t=r+5$" (for $\iota\ge1$, $\rk P_{\iota+1}<2\rk P_\iota$ is not in the stable range); Lean `PreStep.par` is `UpPair c.t ...`. Closing sentence also forward-referenced `(C2)` in the proof of `L5` instead of the preamble's definition of pre-step. | Replaced with "in the up-pair relation of step $\mathsf t=r+5$ at $(\mathsf a_\iota(\tau),\mathsf a_\iota(\tau))$" and updated closing sentence to refer directly to the pre-step definition for $\mathsf c(\mathcal W)$. |
| `res:P6.S4.R02.L16` | `GlobalTheory.T.evenRankThetaChain_weilDatum_extends_to_step` | `EXACT` | Exact match to `EvenOnto.StepEx` (`StepExists.stepEx`). | None needed on statement. |
| `res:P6.S4.R02.L5` | `GlobalTheory.T.core_chain_composites_exist_lift_combinations` | `DEVIATION` | First Lean root takes `DiscreteSeriesCover`, `HarishChandraModules`, `CuspRapidDecay`, `CasselmanWallach`, `DepFixed`, `CoreModels`; printed statement discharges `DepFixed` and `CoreModels` via `dependence_fixed` and `A.6.1`, but omitted naming `(with the Casselman--Wallach theorem)` alongside `\cref{res:A.6.2}`. | Added `(with the Casselman--Wallach theorem)` after `\cref{res:A.6.2}` in the statement. |
| `res:P6.S4.R02.L6` | `GlobalTheory.T.definiteTopSpace_columnValues` | `EXACT` | Exact match to `CoreOnto.TopCols`. | None needed. |
| `res:P6.S4.R02` | `GlobalTheory.T.twist_core_surjective` | `EXACT` | Correctly proved stronger/aligned form listing the used subset of `ThetaLocalInputs` plus explicit Appendix A classical hypotheses from `L2`. | None needed. |
| `res:P6.S4.R03.L3` | `GlobalTheory.IoExtremal.ioExt` | `EXACT` | Exact match to `IoExtremal.ioExt` (with `RealDat` unfolded via `res:P6.S6.R08.D2`). | None needed. |
| `res:P6.S4.R03.L4` | `GlobalTheory.T.thetaSeries_eq_thetaLift_definiteGroup_form` | `EXACT` | Exact match. | None needed. |
| `res:P6.S4.R03.L6` | `GlobalTheory.SW.kernel_identity` | `WRONG` | Depends on $\mathrm{RowHigh}(\mathbf c,\mathbf c')$, which the closer misdefined in the shared preamble (line 454) with the **reversed** row-substitution direction ($X_{\tau,a,k}\mapsto X_{\tau,a,k}+sX_{\tau,a',k}$ for $a<a'$, and similarly for $Y$, instead of `rowAddX`/`rowAddY` substituting into the later index $a'$); also left the $\U(\mathsf N)^\Psi$ column action (`colActHom`) implicit on line 458. | Fixed preamble line 454 to $X_{\tau,a',k}\mapsto X_{\tau,a',k}+sX_{\tau,a,k}$ and $Y_{\tau,b',k}\mapsto Y_{\tau,b',k}+sY_{\tau,b,k}$ ($a<a'$, $b<b'$), matching `GlobalTheory.Harm.rowHighest`, and wrote out `colActHom` explicitly on line 458. |
| `res:P6.S4.R03.L7` | `GlobalTheory.SW.kern_reproducing` | `WRONG` | Same reversed `RowHigh` definition in preamble line 454 makes $\mathrm{RowHigh}(\mathbf c,\mathbf c')=\{0\}$ whenever any non-last coordinate of $\mathbf c_\tau$ or $\mathbf c'_\tau$ is $>0$, rendering the hypothesis $P_\iota\ne0$ vacuous/contradictory outside trivial weights. (Otherwise stronger form cleanly incorporating `thin_slab` and `kern_integrableOn_slab` as part (a).) | Fixed via preamble line 454 repair. |
| `res:P6.S4.R03.L8` | `GlobalTheory.SW.SpanMain.theta_span` | `WRONG` | Same reversed `RowHigh` definition makes $\mathrm{RowHigh}(\mathbf c,\mathbf c')=\{0\}$ for non-trivial $(\mathbf c,\mathbf c')$, rendering the spanning conclusion **literally false** for any non-zero bounded form $F$. | Fixed via preamble line 454 repair. |
| `res:P6.S4.R03.L9` | `GlobalTheory.SW.level_theta_span` | `WRONG` | Same reversed `RowHigh` definition renders the spanning conclusion **literally false**; also minor misplaced parenthetical `(so r <= N)` after level datum instead of after $4[E:\Q]\mathsf r+4\le\mathsf N$. | Fixed via preamble line 454 repair and moved `(so r <= N)` immediately after $4[E:\Q]\mathsf r+4\le\mathsf N$. |
| `res:P6.S4.R03.L10` | `GlobalTheory.T.mem_span_thetaSeries_of_boundedHolomorphic` | `WRONG` | Same reversed `RowHigh` definition renders the spanning conclusion **literally false**; also minor misplaced parenthetical `(so rk T <= rk S)` after level datum instead of after $4[E:\Q]\rk T+4\le\rk S$. | Fixed via preamble line 454 repair and moved `(so rk T <= rk S)` immediately after $4[E:\Q]\rk T+4\le\rk S$. |
| `res:P6.S4.R03.L11` | `GlobalTheory.AdSpan.span_std` | `EXACT` | Exact match to `AdSpan.span_std` (does not use `RowHigh` in its statement). | None needed on statement (proof Step 1 repaired; see Proof Review). |
| `res:P6.S4.R03.L5` | `GlobalTheory.AdSpan.value_mem_span` | `EXACT` | Exact match to `AdSpan.value_mem_span`. | None needed. |
| `res:P6.S4.R03` | `GlobalTheory.AdSpan.range_thF` | `EXACT` | Exact match to `AdSpan.range_thF`. | None needed. |

### Verbatim `rhq.py` evidence for every `DEVIATION` and `WRONG`

**1. `res:P6.S4.R02.L12` (`WRONG` — `PairLift.Rule` requires `1 ≤ p + q`, `1 ≤ r + s`, `IsParam`, not non-empty individual blocks):**
```lean
[theorem] GlobalTheory.T.realThetaCorrespondence_upwardPair_both_directions  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/RealThetaCorrespondenceUpwardPairBothDirectionsStatement.lean:25-27, dom=4)
    25| theorem _root_.GlobalTheory.T.realThetaCorrespondence_upwardPair_both_directions : GlobalTheory.Published.DiscreteSeriesCover → GlobalTheory.Published.HarishChandraModules → ∀ (D : D7) (t : ℕ) (S S' : SPar) (aS aT : ℚ), UpPair t S S' aS aT → (∀ (τ : D.what₂.Tau) (V W : HSp D), GlobalTheory.IndefiniteRowSideFullHecke.ThetaSourceAction.ToSource τ V W aS aT S S' ∧ GlobalTheory.IndefiniteRowSideFullHecke.ThetaSourceAction.ZetaSource τ V W aS aT S S') ∧ ∀ X : ProvA, Formalism.MainNotions.SchurIrreducible.ArchimedeanRallisUpDownLine X → Formalism.MainNotions.SchurIrreducible.ArchimedeanRallisFourth X → Formalism.MainNotions.SchurIrreducible.ArchimedeanRallisFifth X → GlobalTheory.PairLift.RulePar X S S' aS aT ∧ GlobalTheory.PairLift.RulePar X S' S aT aS := by
    26|   first | exact @GlobalTheory.EvenOnto.upPair_arch | exact GlobalTheory.EvenOnto.upPair_arch | (intros; apply GlobalTheory.EvenOnto.upPair_arch <;> assumption)
```
```lean
[structure] GlobalTheory.PairLift.Rule  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/CartFrSgn.lean:23-31, dom=1)
    23| structure Rule (X : ProvA) {p q r s : ℕ} (lam : Ix p q → ℚ) (lam' : Ix r s → ℚ) : Prop where
    24|   pos : 1 ≤ p + q
    25|   pos' : 1 ≤ r + s
    26|   par : IsParam lam
    27|   par' : IsParam lam'
    28|   down : Formalism.MainNotions.SchurIrreducible.ARiiiDown X lam lam'
    29|   line : Formalism.MainNotions.SchurIrreducible.ARiiiLine X lam lam'
    30|   low : NoLow X p q lam'
```
```lean
[def] GlobalTheory.PairLift.RulePar  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/CartFrSgn.lean:32-36, dom=2)
    32| def RulePar (X : ProvA) (S S' : SPar) (aS aT : ℚ) : Prop :=
    33|   ∃ (p q r s : ℕ) (l₁ l₂ l₁' l₂' : List ℚ), l₁.length = p ∧ l₂.length = q ∧ l₁'.length = r ∧ l₂'.length = s ∧
    34|     Rule X (ofBlocks l₁ l₂ : Ix p q → ℚ) (ofBlocks l₁' l₂' : Ix r s → ℚ) ∧
    35|     S = dualPar (signed l₁ l₂ aT) ∧ S' = dualPar (signed l₁' l₂' aS)
```

**2. `res:P6.S4.R02.L10` (`DEVIATION` — first root is the abstract six-hypothesis implication):**
```lean
[theorem] GlobalTheory.T.even_theta_step_adjoint_nonzero_transferred_params  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/EvenThetaStepAdjointNonzeroTransferredParamsStatement.lean:25-27, dom=3)
    25| theorem _root_.GlobalTheory.T.even_theta_step_adjoint_nonzero_transferred_params : ∀ D : D7, FinDim D → ParOfVal D → UpSpan D → UpAdj D → UpPar D → UpNe D → StepUp D := by
    26|   first | exact @GlobalTheory.EvenOnto.stepUp | exact GlobalTheory.EvenOnto.stepUp | (intros; apply GlobalTheory.EvenOnto.stepUp <;> assumption)
```

**3. `res:P6.S4.R02.L7` (`WRONG` — `PreStep.par` is `UpPair c.t`, not a "stable-range step"):**
```lean
[theorem] GlobalTheory.T.core_chain_pre_steps_exist_of_depth_congruence  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/CoreChainPreStepsExistOfDepthCongruenceStatement.lean:24-26, dom=131)
    24| theorem _root_.GlobalTheory.T.core_chain_pre_steps_exist_of_depth_congruence : DepFixed → PreOK := by
    25|   first | exact @GlobalTheory.CoreOnto.PreSteps.preOK | exact GlobalTheory.CoreOnto.PreSteps.preOK | (intros; apply GlobalTheory.CoreOnto.PreSteps.preOK <;> assumption)
```
```lean
[def] GlobalTheory.CoreOnto.PreOK  (Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/IsCoreLat.lean:143-146, dom=1)
   143| def PreOK : Prop := Gap fun {D} _ _ _ {G} W _ => ∀ i, i < D.R.m → ∀ r r', IsCoreLat G i r → IsCoreLat G (i + 1) r' → ∀ v M M',
   144|   ∃ ω f, PreStep (gridCom W) i (gridStage G v i r M) (gridStage G v (i + 1) r' M') ω f ∧ Exch W.ψ (W.om (.core i)) ω ∧
   145|     ∀ φ, Dep W (.core i) (exch (G.V (.core i)) (G.V (.core (i + 1))) (ptOf (V := r.sp) (W := r'.sp) W.ψ W.θ (r.mod M) (r'.mod M') f φ))
```
```lean
[structure] GlobalTheory.EvenOnto.PreStep  (Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/ChainParSucc.lean:88-97, dom=1)
    88| structure PreStep (c : Com D) (k : ℕ) (s s' : PiLocalization₂ D) (ω : GA D s.V × GA D s'.V →* Module.End ℂ (WO s.V s'.V → ℂ))
    89|     (f : WO s.V s'.V → ℂ) : Prop where
    90|   weil : IsWeilDatumO c.ψ s.V s'.V (c.χ k) (c.χ k) ω
    91|   par : ∀ τ, UpPair c.t (s.par τ) (s'.par τ) (c.a k τ) (c.a k τ)
    92|   vac : IsVacVec c.ψ c.θ s.M s'.M f
    93|   sph : GlobalTheory.IndefiniteRowSideFullHecke.SphericalVolumeLift.IsSphOff c.ψ s.V s'.V s.Λ s'.Λ c.S f
    94|   law : ∀ φ, ∀ κ ∈ s.J, ∀ κ' ∈ s'.J, ω (κ, κ') (ptOf c.ψ c.θ s.M s'.M f φ) = ptOf c.ψ c.θ s.M s'.M f φ
    95|   supp : ∀ m X, IsCovolOne (ratL s'.V s.V) m X → ∀ φ, ∀ g ∈ intOff c s, g ∉ s.big →
    96|     coefW ω m X (ptOf c.ψ c.θ s.M s'.M f φ) g = 0
```

**4. `res:P6.S4.R02.L5` (`DEVIATION` — explicit `CasselmanWallach` hypothesis):**
```lean
[theorem] GlobalTheory.T.core_chain_composites_exist_lift_combinations  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/CoreChainCompositesExistLiftCombinationsStatement.lean:24-26, dom=155)
    24| theorem _root_.GlobalTheory.T.core_chain_composites_exist_lift_combinations : GlobalTheory.Published.DiscreteSeriesCover → GlobalTheory.Published.HarishChandraModules → GlobalTheory.Published.CuspRapidDecay → GlobalTheory.Published.CasselmanWallach → DepFixed → CoreModels → ChainEx := by
    25|   first | exact @GlobalTheory.ChainLifts.chainEx | exact GlobalTheory.ChainLifts.chainEx | (intros; apply GlobalTheory.ChainLifts.chainEx <;> assumption)
```

**5. `res:P6.S4.R03.L6`–`L10` (`WRONG` — reversed `rowAddX`/`rowAddY` direction in preamble definition of `RowHigh`, plus explicit `colActHom`):**
```lean
[def] GlobalTheory.Harm.rowAddX  (Development/AbelianVarietyTheory/Definitions/ThetaValues/ExistsMemRowHighestTotalDegreeEqTwo.lean:23-25, dom=1)
    23| noncomputable def rowAddX (t : T) (a b : Fin p) (s : R) : Poly R T p q κ →ₐ[R] Poly R T p q κ :=
    24|   bind₁ fun v => X v + ∑ k : κ, if v = xVar t b k then C s * X (xVar t a k) else 0
```
```lean
[def] GlobalTheory.Harm.rowAddY  (Development/AbelianVarietyTheory/Definitions/ThetaValues/ExistsMemRowHighestTotalDegreeEqTwo.lean:28-30, dom=1)
    28| noncomputable def rowAddY (t : T) (a b : Fin q) (s : R) : Poly R T p q κ →ₐ[R] Poly R T p q κ :=
    29|   bind₁ fun v => X v + ∑ k : κ, if v = yVar t b k then C s * X (yVar t a k) else 0
```
```lean
[def] GlobalTheory.Harm.rowHighest  (Development/AbelianVarietyTheory/Definitions/ThetaValues/ExistsMemRowHighestTotalDegreeEqTwo.lean:319-330, dom=1)
   319| noncomputable def rowHighest (c : T → Fin p → ℕ) (c' : T → Fin q → ℕ) :
   320|     Submodule R (Poly R T p q κ) :=
   321|   harmonicSubmodule R T p q κ ⊓
   322|     ((⨅ (t : T) (a : Fin p),
   323|         weightedHomogeneousSubmodule R (rowInd t (Sum.inl a)) (partOf (c t) a)) ⊓
   324|       ⨅ (t : T) (b : Fin q),
   325|         weightedHomogeneousSubmodule R (rowInd t (Sum.inr b)) (partOf (c' t) b)) ⊓
   326|     ((⨅ (t : T) (a : Fin p) (b : Fin p) (_ : a < b) (s : ℤ),
   327|         LinearMap.ker ((rowAddX t a b (s : R)).toLinearMap - LinearMap.id)) ⊓
   328|       ⨅ (t : T) (a : Fin q) (b : Fin q) (_ : a < b) (s : ℤ),
   329|         LinearMap.ker ((rowAddY t a b (s : R)).toLinearMap - LinearMap.id))
```
```lean
[def] GlobalTheory.Harm.colActHom  (Development/AbelianVarietyTheory/Definitions/ThetaMetrics/IsWeightedHomogeneousOfMemOrbitSpan.lean:381-383, dom=1)
   381| noncomputable def colActHom (g : T → GL κ R) : Poly R T p q κ →ₐ[R] Poly R T p q κ :=
   382|   colSubst (fun t => ((g t)⁻¹ : GL κ R)) (fun t => g t)
```

## PROOF REVIEW

All 11 newly added proofs (`res:P6.S4.R02.L12`–`L16`, `res:P6.S4.R03.L6`–`L11`), all rewritten proofs (`res:P6.S4.R02.L10`, `L5`, `res:P6.S4.R03.L5`), all 78 newly added `\LeanRef` pointers (plus the referee's added `\LeanRef{GlobalTheory.card_selfDual_le}`), and all 313 `\cref` occurrences across `P6_S4_a.tex` were checked against Lean proof bodies and `label_index.tsv`. No disguised outlines were found (every real intermediate chain is now explicitly stated and proved on the page, and the definite Siegel--Weil step cites classical `res:A.5.4` while summarizing the formalization's contraction proof). Every finding below was **repaired in place**.

### Finding 1 — `res:P6.S4.R03.L9` (diagonal dominance (S5)) — Severity: `blocker`
- **Issue:** Closer's proof claimed that the number of self-dual lattices $L'$ with $[L':L\cap L']=d_0$ is at most $d_0^{2\varrho_0}$ by writing "$d_0 L'\subseteq L\subseteq d_0^{-1}L'$ and is determined by its image in $d_0^{-1}L/d_0 L\cong(\Z/d_0^2\Z)^{\varrho_0}$, giving at most $(d_0^2)^{\varrho_0}=d_0^{2\varrho_0}$ choices". That counting argument is **invalid**: a subgroup of $(\Z/d_0^2\Z)^{\varrho_0}$ requires $\varrho_0$ generators, giving $(d_0^{2\varrho_0})^{\varrho_0}=d_0^{2\varrho_0^2}$ choices, not $d_0^{2\varrho_0}$.
- **Verbatim Lean evidence (`GlobalTheory.card_selfDual_le`):**
```lean
[theorem] GlobalTheory.card_selfDual_le  (Development/AbelianVarietyTheory/Proofs/SiegelThetaTransformation/RelIndexDualSubmoduleInfOfSelfDual.lean:137-182, dom=15)
   137| theorem card_selfDual_le {V : Type*} [AddCommGroup V] [Module ℚ V] [FiniteDimensional ℚ V] (B : LinearMap.BilinForm ℚ V) (hB : B.Nondegenerate) (hr : B.IsRefl)
   138|     (hlr : ∀ x y, B x y = B y x ∨ B x y = - B y x) (L : Submodule ℤ V) (hL : L.FG) (hLd : B.dualSubmodule L = L) (m : ℕ) (hm : 1 ≤ m) :
   139|     {L' : Submodule ℤ V | L'.FG ∧ B.dualSubmodule L' = L' ∧ L'.toAddSubgroup.relIndex L.toAddSubgroup = m}.Finite ∧
   140|     {L' : Submodule ℤ V | L'.FG ∧ B.dualSubmodule L' = L' ∧ L'.toAddSubgroup.relIndex L.toAddSubgroup = m}.ncard ≤ m ^ (2 * Module.finrank ℚ V) ∧
   141|     ∀ L' : Submodule ℤ V, L'.FG → B.dualSubmodule L' = L' → L'.toAddSubgroup.relIndex L.toAddSubgroup ≠ 0 ∧ (L'.toAddSubgroup.relIndex L.toAddSubgroup = 1 → L' = L) := by
   142|   have hm0 : m ≠ 0 := by omega
   143|   haveI : L.IsLattice ℚ := isLattice_of_fg_dualSubmodule B hB L hL (hLd.symm ▸ hL)
   144|   have hinf : ∀ L' : Submodule ℤ V, (L ⊓ L').toAddSubgroup.relIndex L.toAddSubgroup =
   145|       L'.toAddSubgroup.relIndex L.toAddSubgroup := fun L' =>
   146|     AddSubgroup.inf_relIndex_left L.toAddSubgroup L'.toAddSubgroup
   147|   have hsub : {L' : Submodule ℤ V | L'.FG ∧ B.dualSubmodule L' = L' ∧
   148|       L'.toAddSubgroup.relIndex L.toAddSubgroup = m} ⊆
   149|       ⋃ M ∈ {M : Submodule ℤ V | M.IsLattice ℚ ∧ M ≤ L ∧
   150|         M.toAddSubgroup.relIndex L.toAddSubgroup = m},
   151|         {H | H ≤ B.dualSubmodule M ∧
   152|           H.toAddSubgroup.relIndex (B.dualSubmodule M).toAddSubgroup = m} := by
   153|     rintro L' ⟨h1, h2, h3⟩
   154|     haveI : L'.IsLattice ℚ := isLattice_of_fg_dualSubmodule B hB L' h1 (h2.symm ▸ h1)
   155|     refine Set.mem_biUnion (x := L ⊓ L') ⟨inferInstance, inf_le_left, (hinf L').trans h3⟩ ⟨?_, ?_⟩
   156|     · exact h2.ge.trans (dualSubmodule_le_dualSubmodule_of_le B inf_le_right)
   157|     · rw [relIndex_dualSubmodule_inf_of_selfDual B hB hLd h2, hinf, h3]
```
- **Fix applied:** Rewrote the counting proof in `res:P6.S4.R03.L9` following `GlobalTheory.card_selfDual_le`: setting $M=L\cap L'$, self-duality gives $[L:M]=[L':M]=d_0$ and $L'=(L')^{\vee}\subseteq M^{\vee}$ with $[M^{\vee}:L']=[L':M]=d_0$; a rank-$\varrho_0$ lattice has at most $d_0^{\varrho_0}$ sublattices of index $d_0$, giving $\le d_0^{\varrho_0}$ choices for $M\subseteq L$ and $\le d_0^{\varrho_0}$ choices for $L'\subseteq M^{\vee}$ given $M$, hence $\le d_0^{2\varrho_0}$ in total (with `\LeanRef{GlobalTheory.card_selfDual_le}`).

### Finding 2 — `res:P6.S4.R03.L11` (Step 1) — Severity: `major`
- **Issue:** Step 1 contained four factual inaccuracies relative to Lean (`IsThPVecOf`, `lift_level_datum`, `thP_vec_eq_translate`): (1) wrote "$e$-place model" instead of $\bar e$-place model (`cA D e`); (2) wrote "indicator" instead of the character-weighted function (`omegaK Pg * omegaQ Q ...`); (3) wrote "ideal $\mathfrak m$ supported on $P_g\cup Q$" instead of $\mathfrak m=\prod_{\mathfrak P\in P_g\cup Q}\bar{\mathfrak P}$ supported on the conjugate places; (4) wrote coset quotient of $(\Lambda'\otimes 2\bar{\mathfrak m}\Lambda_{\mathsf X})$ modulo $\mathfrak m$ instead of $(\Lambda_{\rm std}\otimes 2\bar{\mathfrak m}\Lambda_{\mathsf X})/(\Lambda_{\rm std}\otimes 2\bar{\mathfrak m}\mathfrak m\Lambda_{\mathsf X})$.
- **Verbatim Lean evidence (`IsThPVecOf` and `lift_level_datum`):**
```lean
[def] Formalism.IndefR.Datum.IsThPVecOf  (Formalism/LocalToGlobal/IndefiniteReal/DatumVec.lean:109-121, dom=1)
   115|   IsVacO ψ θ S T sS sT ΛS ΛT f₀ ∧ ∃ e : AE D, IsIdemSum e (Pg ∪ Q) ∧
   116|     IsThetaAt ψ (symplO S T) (heisO ψ S T) (cA D e) (latO S T ΛS ΛT fun _ => True) 1 f₀
   117|       (fun x => if IsHalf (cA D e) x ∧ IsIntM (frMapAdj S T βS βT x) then
   118|         omegaK Pg (fun PP => redM PP (frMapAdj S T βS βT x)) *
   119|           omegaQ Q T.rank ξ (-1) (fun PP => redM PP (frMapAdj S T βS βT x))
   120|         else 0) f
```
```lean
[theorem] GlobalTheory.LiftLevel.lift_level_datum  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/ThetaLiftLevelDatumSumOfTranslates.lean:26-42, dom=250)
    26| theorem lift_level_datum : ∀ (D : D7) (S T : HSp D) (C : Ctx S T) (hn : T.rank ≤ S.rank) (ΛT : Lt D.host.E T.rank), IsSelfDualC T ΛT → IsAA C.X.Λ ΛT → ∀ (βS : GL (Fin S.rank) (Lev.EAf D)) (βT : GL (Fin T.rank) (Lev.EAf D)), Formalism.L2.DIV.IsFrame βS (stdL D.host.E S.rank) → Formalism.L2.DIV.IsFrame βT ΛT → ∀ (Pg Q : Finset (Formalism.L2.DIV.Pl D.host.E)) (ξ : ∀ PP : Formalism.L2.DIV.Pl D.host.E, (Formalism.L2.DIV.kP PP)ˣ →* ℂˣ), Pg.Nonempty → (∀ PP, PP ∈ Pg ∨ PP ∈ Q → (2 : 𝓞 D.host.E) ∉ PP.asIdeal) → ∀ e : AE D, IsIdemSum e (Pg ∪ Q) → ∃ (Lv : GlobalTheory.SW.Level C.X) (k₀ : GA D S) (Λ' : Lt D.host.E S.rank) (L : AddSubgroup (WO S T)), IdemTwo Lv.w ∧ (∀ PP ∈ Pg, Lv.𝔪 ≤ conjI PP.asIdeal) ∧ (∀ κ ∈ Lv.J, ∀ κ' : Matrix (Fin T.rank) (Fin T.rank) (𝓞 D.host.E), κ'.map (Ideal.Quotient.mk Lv.𝔪) = (κ : Matrix (Fin T.rank) (Fin T.rank) (𝓞 D.host.E ⧸ Lv.𝔪)) → ∀ PP ∈ Pg, ∀ i j, κ' i j - (1 : Matrix (Fin T.rank) (Fin T.rank) (𝓞 D.host.E)) i j ∈ conjI PP.asIdeal) ∧ k₀ ∈ GfC S ∧ IsMov (fmtC S k₀⁻¹) Λ' (stdL D.host.E S.rank) ∧ Finite (GlobalTheory.LiftLevel.LvCls C Lv) ∧ (∀ x ∈ L, IsHalf (cA D e) x) ∧ (∃ m : ℕ, 0 < m ∧ ∀ x ∈ L, m • x ∈ latO S T (stdL D.host.E S.rank : Set (Fin S.rank → D.host.E)) (ΛT : Set (Fin T.rank → D.host.E)) fun _ => True) ∧ (∃ m : ℕ, 0 < m ∧ ∀ x ∈ latO S T (stdL D.host.E S.rank : Set (Fin S.rank → D.host.E)) (ΛT : Set (Fin T.rank → D.host.E)) fun _ => True, IsHalf (cA D e) x → m • x ∈ L) ∧ (∀ u ∈ hatA S T (tens Λ' (Lv.sh C.X.Λ)), GlobalTheory.LiftLevel.partAt (cA D e) u ∈ L ∧ (∀ t ∈ L, C.ψ (symplO S T t (GlobalTheory.LiftLevel.partAt e u)) = 1) ∧ GlobalTheory.LiftLevel.partAt (1 - e - cA D e) u ∈ latO S T (stdL D.host.E S.rank : Set (Fin S.rank → D.host.E)) (ΛT : Set (Fin T.rank → D.host.E)) fun _ => True) ∧ (∀ y ∈ tens (stdL D.host.E S.rank) ((Ideal.span {2} * conjI Lv.𝔪) • C.X.Λ), ∃ v ∈ hatA S T (tens Λ' (Lv.sh C.X.Λ)), actO S T k₀ 1 (finW S T y) = GlobalTheory.LiftLevel.partAt (cA D e) (actO S T k₀ 1 (finW S T y)) + 2 • v ∧ C.ψ (symplOH S T (GlobalTheory.LiftLevel.partAt (cA D e) (actO S T k₀ 1 (finW S T y))) (2 • v)) = 1) ∧ ∀ x, GlobalTheory.LiftLevel.thPDatum S T βS βT Pg Q ξ e x = ∑ᶠ c : GlobalTheory.LiftLevel.LvCls C Lv, Lv.dat hn (-(c.out : Matrix (Fin S.rank) (Fin T.rank) D.host.E)) * GlobalTheory.LiftLevel.indL L (x + GlobalTheory.LiftLevel.partAt (cA D e) (actO S T k₀ 1 (finW S T (c.out : Matrix (Fin S.rank) (Fin T.rank) D.host.E)))) := by
```
- **Fix applied:** Rewrote Step 1 of `res:P6.S4.R03.L11` accurately matching `IsThPVecOf`, `lift_level_datum`, and `thP_vec_eq_translate`.

### Finding 3 — `res:P6.S4.R03.L8` (Step 4) — Severity: `major`
- **Issue:** Step 4 pulled $\theta_{P_\iota}(\Phi(L,\Lambda))(\mathsf y)$ outside $\sum_{L'\in\mathcal L}\int_{D(L')}$ without proving termwise integrability of $\overline{\theta_{P_\iota}(\Phi(L',\Lambda))(\mathsf y')}\,F'(L',\mathsf y')$ on $D(L')$ (nor summability over $L'$). Lean avoids termwise integrability entirely via finite-dimensionality (`finiteRank_integral_mem_span` inside `unfold_span`).
- **Verbatim Lean evidence (`GlobalTheory.SW.SpanMain.unfold_span`):**
```lean
[theorem] GlobalTheory.SW.SpanMain.unfold_span  (Development/AbelianVarietyTheory/Proofs/SiegelThetaTransformation/HermitianThetaSeriesSpanBoundedForms.lean:22-45, dom=10)
    36|   obtain ⟨b, hb⟩ := finiteRank_integral_mem_span A I Y ν D S _ (fun j => e (k j))
    37|     (fun j => t (k j)) fun a ha => by
    38|       obtain ⟨h1, h2, -⟩ := unfolding_abstract Γ I Y ν hν D hD hD' (f a) (hf a ha) (hs a ha)
    39|       refine ⟨fun i => (h1 i).congr (hk' a ha i), h2.congr fun i => ?_⟩
    40|       exact integral_congr_ae ((hk' a ha i).mono fun y hy => congrArg norm hy)
```
- **Fix applied:** Replaced the invalid termwise pull-out in Step 4 of `res:P6.S4.R03.L8` with the finite-dimensional span / evaluation dualisation argument (`unfold_frames` / `unfold_span`).

### Finding 4 — `res:P6.S4.R03.L6` (Step 4) — Severity: `major`
- **Issue:** In the elementary proof of the FFT for $\U(\mathsf N)^\Psi$-invariant polynomials, the closer wrote "choosing $g$ to carry $z'$ to $\binom{I_{\mathsf r}}{0}$ and clearing the lower rows of $(g^{-1})^{\mathsf T}z$ shows $R(z,z')=R(\binom{(z')^{\mathsf T}z}{0},\binom{I_{\mathsf r}}{0})$". Unipotent row-clearing fails whenever $(z')^{\mathsf T}z$ is singular (an open Zariski condition on $(z,z')$ was not invoked, and Lean does not even need $(z')^{\mathsf T}z$ invertible).
- **Verbatim Lean evidence (`GlobalTheory.PairingInvariants.eval_eq_base_of_isUnit`):**
```lean
[theorem] GlobalTheory.PairingInvariants.eval_eq_base_of_isUnit  (Development/AbelianVarietyTheory/Proofs/SiegelThetaTransformation/InvariantPolynomialEqAevalPairings.lean:149-202, dom=1)
   165|   let Y : ℂ → T × Bool × Fin n × Fin N → ℂ := fun c v =>
   166|     if v.2.1 then y v else (if v.2.2.1.val < N then 1 else c) * y v
   167|   have hY : Differentiable ℂ (fun c => MvPolynomial.eval (Y c) p) := by
   168|     apply differentiable_eval
   169|     intro v
   170|     simp only [Y]
   171|     split_ifs <;> fun_prop
   172|   have h2 : MvPolynomial.eval (Y 0) p = MvPolynomial.eval y p := by
   173|     refine eq_at_zero_of_countable hY (differentiable_const _) (Set.countable_singleton 0) ?_
   174|     intro c hc
   175|     have hc : c ≠ 0 := hc
   176|     rw [← hp (fun _ => diagonal fun k => if k.val < N then 1 else c⁻¹)
   177|       (fun _ => diagonal fun k => if k.val < N then 1 else c) ?_ y, act_diagonal]
```
- **Fix applied:** Replaced "clearing the lower rows of $(g^{-1})^{\mathsf T}z$" in Step 4 of `res:P6.S4.R03.L6` with applying $\mathrm{diag}(I_{\mathsf r},c^{-1}I_{\mathsf N-\mathsf r})$ (which fixes $\binom{I_{\mathsf r}}{0}$ and scales the lower $\mathsf N-\mathsf r$ rows of $(g^{-1})^{\mathsf T}z$ by $c$) and letting $c\to0$ by continuity.

### Finding 5 — `res:P6.S4.R02.L15` (Step 1) and `res:P6.S4.R02.L11` (Step 2) — Severity: `major`
- **Issue:** `res:P6.S4.R02.L15` Step 1 invoked Step 2 of `res:P6.S4.R02.L11` to assert $T(\phi,v')\in\mathrm{KF}(\mathcal M')$ for all $v'\in\mathrm{Sm}(\mathcal M)$, but Step 2 of `res:P6.S4.R02.L11` was stated only for $w'\in\mathrm{KF}(\mathcal M')$. Lean proves `real_intertwiner_values_kFinite` for ALL smooth vectors `v : SmT M'`.
- **Verbatim Lean evidence (`GlobalTheory.T.real_intertwiner_values_kFinite`):**
```lean
[theorem] GlobalTheory.T.real_intertwiner_values_kFinite  (Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/RealIntertwinerValuesKFiniteStatement.lean:13-15, dom=3)
    13| theorem _root_.GlobalTheory.T.real_intertwiner_values_kFinite : ∀ (D : D7) (V W : HSp D) (S S' : D.what₂.Tau → SPar) (M : DSModel V S) (M' : DSModel W S') (θ : InfFam D) (ψ : AddChar (AF D.host.F) ℂ) (aS aT : D.what₂.Tau → ℚ) (ω : (GA D V × GA D W →* Module.End ℂ (WO V W → ℂ))) (f : WO V W → ℂ) (It : PolF D W.rank V.rank →ₗ[ℂ] SmT M' →ₗ[ℂ] SmT M), IsInfFam θ → IsWeilExp ψ V W aS aT ω → IsVacVec ψ θ M M' f → IsItW θ M M' ω (ptOf ψ θ M M' f) It → ∀ P v, It P v ∈ (Submodule.span ℂ {w : SmT M | ∃ v : (M).Vec, (∀ τ, (v τ : (M).H τ) ∈ GlobalTheory.IndefiniteRowSideFullHecke.ThetaSourceAction.kfin M τ) ∧ w = PiTensorProduct.tprod ℂ v}) := by
    14|   first | exact @GlobalTheory.ItKFin.itKFin | exact GlobalTheory.ItKFin.itKFin | (intros; apply GlobalTheory.ItKFin.itKFin <;> assumption)
```
- **Fix applied:** Generalized Step 2 of `res:P6.S4.R02.L11` to state and prove $\mathrm{It}(\phi)w'\in\mathrm{KF}(\mathcal M)$ for every polynomial $\phi$ and every $w'\in\mathrm{Sm}(\mathcal M')$ (since $K_\tau$ acts only on $\phi$), and aligned `res:P6.S4.R02.L15` Step 1.

### Finding 6 — `res:P6.S4.R03.L10` (proof) — Severity: `minor`
- **Issue:** Used $\abs{z(a)}=1$ without explaining why the real scalar $z(a)$ of $(\omega,B)$ has modulus $1$.
- **Verbatim Lean evidence (`GlobalTheory.AdSpan.BddForms.pnorm_le_of_bdd`):**
```lean
[theorem] GlobalTheory.AdSpan.BddForms.pnorm_le_of_bdd  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/FormsOfBoundedAdelicFunctionNormBounded.lean:86-142, dom=5)
    96|   have hz1 : ∀ a ∈ GinfC T, ‖z a‖ = 1 := by
    97|     intro a ha
    98|     obtain ⟨c0, hc0, hc0'⟩ := GlobalTheory.Ker.RealScalar.om_real_Th D S T C om hW 1 (one_mem _) a ha B hB
    99|     have e1 : om (1, a) (C.Th (C.xB B) φ₀) = z a • C.Th (C.xB (C.mvB a B)) φ₀ := hz a ha φ₀ hφ₀
   100|     have e2 := hc0' φ₀ hφ₀
   101|     have : z a = c0 := RealChar.smul_cancel (RealChar.th_ne C (hdom a) hφ₀ hφ₀ne) (e1.symm.trans e2)
   102|     rw [this, hc0]
```
- **Fix applied:** Added the one-clause justification that $\omega(1,a)$ is unitary on theta functions while $\mathrm{Th}(\mathsf y_B,\phi)$ and $\mathrm{Th}(\mathsf y_{a\cdot B},\phi)$ have equal non-zero $L^2$-norm for non-zero $\phi\in\mathrm{SB}(\rk S,\mathsf g)$.

### Additional minor findings (all repaired)
- `res:P6.S4.R02.L10` (`minor`): statement deviation (abstract vs concrete) + proof note added.
- `res:P6.S4.R02.L5` (`minor`): `(with the Casselman--Wallach theorem)` added to statement.
- `res:P6.S4.R02.L13` / `L15` / `L16` (`minor`): bilinear-map domain notation $\otimes\to\times$.
- `res:P6.S4.R03.L9` / `L10` (`minor`): misplaced `(so r <= N)` / `(so rk T <= rk S)` parentheticals relocated immediately after the rank inequality; `colActHom` made explicit in preamble line 458.

## LEDGER REMARKS

none

- `rem:P6.S4.R02.ledger` (deleted in Pass 3): verified that `res:P6.S4.R02.L12`–`L16` genuinely prove items (A1)–(A3), that `P6_S6_a.tex` (`res:P6.S6.R08`~(b), `res:P6.S6.R08.D1`~(a)–(e)) genuinely unfolds all axioms of grid/Weil/volume data and `coefPlus`, and that 0 non-generated section files cite `rem:P6.S4.R02.ledger` (only auto-generated `P16_S15.tex`).
- `rem:P6.S4.R02a.ledger` (changed in Pass 3, kept as a non-Ledger `[The Lean line of \cref{res:P6.S4.R02a}]` remark): accurately updated to point to `res:P6.S4.R03.L9` and `res:P6.S4.R03.L5` for `GlobalTheory.SW.level_theta_span`.
- `rem:P6.S4.R03.ledger` (changed in Pass 3, converted from `[Ledger]` to a 1-sentence `[Note]` remark retaining `\label{rem:P6.S4.R03.ledger}`): verified that `res:P6.S4.R03.L6`–`L11` + `L5` close item (i) (using `res:A.5.4` for definite Siegel--Weil), that `P6_S6_a.tex` (`res:P6.S6.R08.D2`~(b), (d), (g), (h), (j)) completely unfolds real data for item (ii), and that keeping `\label{rem:P6.S4.R03.ledger}` avoids dangling citations from `P14_S2_k.tex` and `P6_S5_a.tex`.

## CHANGED OR ADDED RESULTS

- `res:P6.S4.R02.L12`
- `res:P6.S4.R02.L13`
- `res:P6.S4.R02.L14`
- `res:P6.S4.R02.L15`
- `res:P6.S4.R02.L10`
- `res:P6.S4.R02.L2`
- `res:P6.S4.R02.L3`
- `res:P6.S4.R02.L4`
- `res:P6.S4.R02.L7`
- `res:P6.S4.R02.L16`
- `res:P6.S4.R02.L5`
- `res:P6.S4.R02.L6`
- `res:P6.S4.R02`
- `rem:P6.S4.R02a.ledger`
- `res:P6.S4.R03.L3`
- `res:P6.S4.R03.L4`
- `res:P6.S4.R03.L6`
- `res:P6.S4.R03.L7`
- `res:P6.S4.R03.L8`
- `res:P6.S4.R03.L9`
- `res:P6.S4.R03.L10`
- `res:P6.S4.R03.L11`
- `res:P6.S4.R03.L5`
- `res:P6.S4.R03`
- `rem:P6.S4.R03.ledger`

## CHANGED BY THE REFEREE

res:P6.S4.R02.L12
res:P6.S4.R02.L13
res:P6.S4.R02.L10
res:P6.S4.R02.L7
res:P6.S4.R02.L5
res:P6.S4.R03.L6
res:P6.S4.R03.L7
res:P6.S4.R03.L8
res:P6.S4.R03.L9
res:P6.S4.R03.L10

## REQUESTS TO OTHER FILES

- `P6_S3.tex` (proof of `res:P6.S3.R05.L1`, Step 1, line 386): states "a linear bijection $\mathsf r:\mathrm{Pol}(V,V')\to\mathrm{Pol}(V',V)$", whereas the Lean theorem `GlobalTheory.T.fockVectors_conjAdjointPullback_bijection` constructs a **conjugate-linear** bijection (`j (c • P) = starRingEnd ℂ c • j P`); `P6_S4_a.tex` (`res:P6.S4.R02.L15` Step 1) already states conjugate-linearity accurately. Verbatim Lean evidence:
```lean
[theorem] GlobalTheory.T.fockVectors_conjAdjointPullback_bijection  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/FockVectorsConjAdjointPullbackBijectionStatement.lean:10-12, dom=1)
    10| theorem _root_.GlobalTheory.T.fockVectors_conjAdjointPullback_bijection : ∀ (D : D7) (ψ : AddChar (AF D.host.F) ℂ) (θ : InfFam D), IsStdChar D ψ (-1) → IsInfFam θ → ∀ (S T : HSp D) (A : Fr S) (B : Fr T), ∃ j : PolF D T.rank S.rank ≃+ PolF D S.rank T.rank, (∀ (c : ℂ) P, j (c • P) = starRingEnd ℂ c • j P) ∧ ∀ f, IsVacF ψ θ A B f → IsVacF ψ θ B A (dag S T f) ∧ ∀ P, ptF ψ θ B A (dag S T f) (j P) = dag S T (ptF ψ θ A B f P) := by
    11|   first | exact @GlobalTheory.FockAdjoint.fock_dag | exact GlobalTheory.FockAdjoint.fock_dag | (intros; apply GlobalTheory.FockAdjoint.fock_dag <;> assumption)
```
- `P14_S2_k.tex` (lines 263, 286, 443) and `P6_S5_a.tex` (line 487): optional cleanup to update citations of `rem:P6.S4.R03.ledger` to `res:P6.S4.R03.L5` (or `res:P6.S4.R03.L6`–`L11`) and `res:P6.S6.R08.D2`.
- `P6_S6_f.tex` (`res:P6.S6.R42a.L2`, `L3`): optional cleanup carried from Pass 2/3 to note applicability to any stage whose level group is open in the product of lattice stabilisers.
