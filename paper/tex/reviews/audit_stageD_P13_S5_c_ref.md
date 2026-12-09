# Independent Rule 6 Blind Referee Audit of Stage D Statement Repairs — `P13_S5_c`

- **Section file**: `E:/Riemann Hypothesis/paper/tex/sections/P13_S5_c.tex`
- **Source of truth**: read-only Lean 4 archive at `E:/Riemann Hypothesis/lean-archive/lean/src`
- **Blind Lean unfolding notes**: `E:/Riemann Hypothesis/paper/tex/build/scratch_ref_stageD_P13_S5_c/blind_lean_notes.md` (written strictly before reading `audit_stageD_P13_S5_c.md` or `P13_S5_c.tex`)
- **Targets audited**: all 3 changed statements from Stage D (`res:P13.S5.R11.L4`, `res:P13.S5.R11.L20`, `res:P13.S5.R11.L9`) plus supporting Convention `(V2)` definitions and proofs.
- **Totals**: `3` audited, `3` `EXACT`, `0` `DEVIATION`, `0` `WRONG`, `0` `NOT CHECKED`; `0` statement corrections required (`1` minor proof-level constant-naming repair in `res:P13.S5.R11.L9`~(viii)).

---

## STATEMENT AUDIT TABLE

| # | Label | First Lean root | Verdict | Summary of independent verification |
|---|---|---|---|---|
| 1 | `res:P13.S5.R11.L4` | `GlobalTheory.T.square_leading_term_bound` | **EXACT** | All 9 hypotheses (`HoweDualityReal`, `ThetaLocalInputs`, `HeckeFunctionalEquationAbs`, `ToricDenominator`, `Transport`, `ZetaDenominators`, `SqTop.Refl`, `ThetaIntegralsAgree`, `LocalMatching`), the `GBig` / `Rec` grid-form envelope, and all 12 conclusions (`DenSum`, `ThbSt`, `OneSqSt`, `BotSmall`, `BotNe`, `FieldDat`, `TorEx`, `DenEx`, `BotEx`, `LNe`, `TriEx`, `Tower`) match Lean field-by-field. Stage D's alignment of dummy index $\mathfrak P$ in $Q_G^{\rm tw}(\mu(w))=\prod_{\mathfrak P\in\mathrm{tw}_G(\mu(w))}N\mathfrak P$ in `(Q3)` and the supporting Convention `(V2)` definitions ($S_{\rm b}, W_0, \mathrm{locPl}, \mathrm{tw}_G, Q_G^{\rm tw}$) match `SqTop.twPl`, `SqTop.Qn`, and `SqTop.ThA` (`CharFrame.delAt`). |
| 2 | `res:P13.S5.R11.L20` | `GlobalTheory.T.sumOKK_of_theta_local_inputs` | **EXACT** | All 4 bundled results (`sumOKK_of_theta_local_inputs` / `rowSum_of_hypotheses_alt`, `twisted_local_factor_away_from_level` / `twist_trivial_away_from_level`, `depthK_of_sumOKK` / `depthK_of_hypotheses_alt`, `sum_size_dictionary` / `sum_size_dictionary_of_local_bounds` / `twisted_dictionary_eventually_large`) match Lean field-by-field: hypotheses (`ThetaLocalInputs`, plus `∀ D, GlobalTheory.NormSum.Inp D` for `(d)`), quantifier envelopes (`Big` for `(a)` with $c_0=x_0=0$; `BigC` for `(b)`–`(d)` with $c_0=C_0=x_0=0$ in `(b)` and $C_0=0$, no field condition required, in `(d)`), all 11 fields of `GridChoice.SumOK`, `AwayAt`/`Away`, `DepthAt`/`expDepth`/`depL`, and all 8 clauses of `DictAt` (including shifted evaluation $(x\,u_{p_{\mathrm{small}}},y\,u_{p_{\mathrm{big}}})$, $\kappa\in\Qbar$, $r_i\in\Qbar$, $k s_i\in\mathrm{La}(L_s,L_t)$, $k^{f\,\rk(p_S)\rk(p_T)}r_i$ integral, $\ell^1\le1$, `EqAt` + $\abs{\lambda_C(\kappa)}_q=1$, and the `jetTab`/`applyAt0` formula). |
| 3 | `res:P13.S5.R11.L9` | `GlobalTheory.T.leafMinimalMass_of_setAt` | **EXACT** | All 10 leaf theorems `(i)`–`(x)` and all unfolded `Leaf*` predicates (`LeafMM` with $c_0=0, C_0=1$, `LeafFP`, `LeafHeightMapBound`, `ThA`, `LeafOneSquare` all 8 clauses, `PrimeCountingSumBound` all 3 clauses, `LeafINT` all 5 clauses, `LeafARCH` both `meanInf` bounds via `archimedeanBound_bottomPairs_norms_grid` with unused Lean formal hypotheses `ArchSt`/`BotSmall` noted in the proof, `LeafTHB` with non-vanishing for $1\le s\le\mathrm{hd}(ij)$ and both height bounds for all $s\in\Z$, `LeafWt` all 3 clauses with $c_0=0, C_0=10$) match Lean field-by-field. |

---

## FIELD-BY-FIELD VERIFICATION NOTES & VERBATIM LEAN EXCERPTS

### 1. `res:P13.S5.R11.L4` (`GlobalTheory.T.square_leading_term_bound`)
```lean
[theorem] GlobalTheory.T.square_leading_term_bound  (Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/SquareTopTermJoinedEstimates.lean:40-41, dom=2319)
    40| theorem _root_.GlobalTheory.T.square_leading_term_bound : GlobalTheory.Published.HoweDualityReal → _root_.GlobalTheory.FunPr.ThetaLocalInputs → GlobalTheory.Published.HeckeFunctionalEquationAbs → GlobalTheory.IndefiniteRowSideFullHecke.ClassZetaValuationBounds.ToricDenominator → GlobalTheory.IndefiniteRowSideFullHecke.LatticeNormTransport.Transport → GlobalTheory.IndefiniteRowSideFullHecke.ZetaValueIdeals.ZetaDenominators → GlobalTheory.SqTop.Refl → GlobalTheory.IndefiniteRowSideFullHecke.WeilTensorModels.ThetaIntegralsAgree → GlobalTheory.IndefiniteRowSideFullHecke.WeilTensorModels.LocalMatching → GlobalTheory.SqTop.DenSum ∧ GlobalTheory.SqTop.ThbSt ∧ GlobalTheory.SqTop.OneSqSt ∧ GlobalTheory.SqTop.BotSmall ∧ GlobalTheory.SqTop.BotNe ∧ GlobalTheory.SqTop.FieldDat ∧ GlobalTheory.SqTop.TorEx ∧ GlobalTheory.SqTop.DenEx ∧ GlobalTheory.SqTop.BotEx ∧ GlobalTheory.SqTop.LNe ∧ GlobalTheory.SqTop.TriEx ∧ GlobalTheory.SqTop.Tower

[def] GlobalTheory.SqTop.ThA  (NormSmall.lean:66-70)
    66| def ThA (μ₀ : T) (μ : Formalism.PairingDivisionLocalBalance.Pl D.what₂.LL → T) : Prop :=
    67|   ∀ w, μ w ≠ μ₀ → (Qn G (μ w) : 𝓞 D.what₂.LL) ∉ w.asIdeal ∧ ∀ l : ℕ, l.Prime → (l : 𝓞 D.what₂.LL) ∈ w.asIdeal →
    68|     ∀ (i j : Fin D.R.m) (s : ℕ) (Λ Λd : ℂ → ℂ) (z : D.what₂.LL), 1 ≤ s → s ≤ halfRank D i j → IsHeckeL (nuH G (μ w) i j) Λ →
    69|       IsHeckeL (nuH G μ₀ i j * Lc.C.delAt l) Λd → D.what₂.embLL z * Λd s = Λ s →
    70|         (vw w z : ℝ) ≤ (vw w (l : D.what₂.LL) : ℝ) / (l : ℝ) ^ 2

[def] Formalism.L2.Host.CharFrame.delAt  (CharTied.lean:59-60)
    59| def CharFrame.delAt {D : D7} (C : CharFrame D) (l : ℕ) : HChar D.host.E := if l = D.host.pde then C.del' else C.del
```
- Verified all 10 fields of `GlobalTheory.FunObj.IsSqOf` against Convention `(V4)` (including `delOf false = δ`, `delOf true = δ'`, `ch w = true ↔ pde ∈ w.asIdeal`, `Nat.ceil` returning `0` on non-positive arguments in `IsDenom`, and `HtLe` finite support + `finsum` bound matching `P13_S5_b.tex:437`).
- Verified all 7 terms of `OneSqSt` (`NormSmall.lean:162-167`) against `(OS)` / `res:P13.S5.R13.L1`~(i) term-by-term.
- Verified `L4` proof steps 1–8 against `GlobalTheory.SqTop.square_top_term_joined_estimates` lines 14–35: exact match.

### 2. `res:P13.S5.R11.L20` (`GlobalTheory.T.sumOKK_of_theta_local_inputs` and companion roots)
```lean
[def] GlobalTheory.RowTest.Choice.Phi  (ExistsMatchOver.lean:163-164)
   163| def Phi (a : Fin ch.n) : ch.G.Datum := datumOf ch.e a

[abbrev] Formalism.MainNotions.TaylorLogMetric.VC  (IsDiscriminantTwelfthRootOfIdealLattice.lean:66-67)
    66| abbrev VC (D : D7) (N N' : ℕ) : Type := D.what₂.Tau → Fin N' → Fin N → ℂ

[def] Formalism.MainNotions.TaylorLogMetric.EqAt  (IsDiscriminantTwelfthRootOfIdealLattice.lean:283-285)
   283| def EqAt {N : ℕ} (D : D7) (p : ℕ) (L L₁ : Submodule (𝓞 D.host.E) (Fin N → D.host.E)) : Prop :=
   284|   ∃ s : ℕ, Nat.Coprime s p ∧ (∀ x ∈ L, (s : D.host.E) • x ∈ L₁) ∧ ∀ x ∈ L₁, (s : D.host.E) • x ∈ L

[def] Formalism.MainNotions.TaylorLogMetric.lamC  (IsDiscriminantTwelfthRootOfIdealLattice.lean:178-180)
   178| def lamC {p : ℕ} [Fact p.Prime] (lam : Qbar →+* ℂ_[p]) (x : ℂ) : ℂ_[p] :=
   179|   if h : x ∈ Qbar then lam ⟨x, h⟩ else 0

[def] Formalism.MainNotions.GL3Theta.applyAt0  (GL3Theta.lean:533-535)
   533| def applyAt0 (D : D7) {N N' : ℕ} (P : MvPolynomial (Idx D N N') ℂ) (G : VC D N N' → ℂ) : ℂ :=
   534|   ∑ α ∈ P.support, MvPolynomial.coeff α P * (α.prod fun _ n => (n.factorial : ℂ)) * taylor D G α
```
- Verified `a : Fin ch.n` ($a\in\{0,\dots,n_{\rm T}-1\}$), `DefPair`, `Pair.small`/`Pair.big` vs `GridData.pS`/`GridData.pT`, `fvar` index transposition on `.chi`, `opp` (conjugation on `.chi`, identity on `.top`), `SignedHC.IsHC`, `Br.Interlace` & `Br.SameShift`, `ReadOK` & `IsFunForm`, and `Normal.kernelNorm_constant_spec`.
- Verified all 4 sub-proofs `(a)`–`(d)` against `rowSum_of_hypotheses_alt`, `twist_trivial_away_from_level`, `depthK_of_hypotheses_alt`, `twisted_dictionary_eventually_large`, and `sum_size_dictionary_of_local_bounds`: exact match (including Stage D's fixes in proofs `(c)` and `(d)`).

### 3. `res:P13.S5.R11.L9` (`GlobalTheory.T.leafMinimalMass_of_setAt` and leaves `(i)`–`(x)`)
```lean
[theorem] GlobalTheory.ArchGrid.arch_grid  (ArchimedeanBoundBottomPairsNormsGrid.lean:18-20)
    18| theorem arch_grid : GlobalTheory.SqTop.GBig fun {D} _ _ {sc} G μ₀ C _ b => ...
    19|   obtain ⟨C0, -, hA⟩ := GlobalTheory.ArchFree.st.archSt
    20|   refine ⟨0, fun ε CF _ => ⟨C0, 0, fun C hC D large₂ _ _ hR T Lc μ₀ hμ G => ?_⟩⟩

[def] Formalism.PairingDivisionLocalBalance.meanInf  (StatementH.lean:13-15)
    13| def meanInf (K : Type) [Field K] [NumberField K] (φ : InfinitePlace K → ℝ) : ℝ :=
    14|   (2 / (finrank ℚ K : ℝ)) * ∑ v, φ v
```
- Verified all 10 leaf theorems `(i)`–`(x)` and all helper lemmas (`leafMM_of_test`, `leaf_at`, `htMap_quot`, `bound_le`, `OneSqTie.lf_std_alt`, `ArchGrid.arch_grid`, `BotSmall.bottom_small`, `thb_tie_alt`, `wt_tie_alt`, `maxWt_le`, `La_sub_le`, `ga_eq`, `ga_mono`, `gridTestLattice_largestSlope_bound`).
- Verified `meanInf` equals $\abs{S_\infty}^{-1}\sum_{v\in S_\infty}$ since $\LL$ is totally complex (`finrank ℚ LL = 2 * |S_∞|`).
- **Minor proof repair applied (`P13_S5_c.tex` line 785)**: in the proof of `(viii)`, the text previously stated that the grid-form archimedean hypothesis (`GlobalTheory.ArchGrid.arch_grid`) holds "with all thresholds $0$ and first constant the absolute constant $C'$". In `ArchimedeanBoundBottomPairsNormsGrid.lean:20`, the `GBig` witness is `⟨0, fun ε CF _ => ⟨C0, 0, ...⟩⟩`, meaning the first constant $c^0_F$ (`CF0`) is $0$, the scale threshold $x_0$ is $0$, and the constant threshold $C_0$ is $C'$. Repaired in place to "with $c^0_F=x_0=0$ and $C_0=C'$, the absolute constant".

---

## BUILD & INTEGRITY VERIFICATION

- Command: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P13_S5_c.tex" --name P13_S5_c_stDref`
- Result: `OK`, `pages=67`, `0` undefined control sequences, `0` multiply defined labels, `0` overfull boxes > 10pt (max 9pt), `0` `Missing character:` lines in `main.log`, `0` non-ASCII bytes in `P13_S5_c.tex`, `46/46` labels / `39/39` `\Origin` / `39/39` `\Lean` preserved.
