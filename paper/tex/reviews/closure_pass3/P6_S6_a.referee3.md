# Pass 3 Independent Blind-Unfolding Referee Report: `P6_S6_a`

Audit date: 2026-12-06. Blind Lean unfolding notes written before reading printed statements or closure notes: `paper/tex/build/scratch_ref3_P6_S6_a/blind_lean_notes.md`. All 422 unique Lean declarations listed across the 9 changed/added numbered definitions exist in the Lean index (0 missing).

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| `res:P6.S6.R08` | `GlobalTheory.RowClaim.Big` | WRONG | (1) In (a)(H18), the text stated "the number $\beta_X$ of $\mathcal R$ equals $1$", whereas `R.βX : GL (Fin D.sp.X'.rank) (EAf D)` is the adelic frame of $X'$, not a scalar number. (2) Minor in (b): wrote local unfolding coefficient $\mathrm{coef}\in\C$ instead of $\mathrm{coef}\in\Q$ (`UnfTerm.coef : ℚ`). | Replaced (H18) with "the adelic frame $\beta_X\in\GL_{\rk X'}(\A_{E,f})$ of $\mathcal R$ equals the identity matrix $1$"; tightened $\mathrm{coef}\in\C$ to $\mathrm{coef}\in\Q$ in (b). |
| `res:P6.S6.R08.D1` | `GlobalTheory.ChiGrid.GridData` | WRONG | (1) In (e), `IsMeasLevW` uses `AllSome` (asserting both existence and universal quantification for $\theta$, $(A_\tau)$, $(\mathrm m_\tau)$) and allows any subgroup $K\le\GL_{\rk V_X}(\A_{E,f})$ with the relation $b_\tau A_\tau=A_\tau h_\tau$; the text omitted the existence clauses of `AllSome` (making the condition vacuously true when no such data exist) and restricted $K$ to open compact subgroups. (2) In (f), `FinDatum.z_supp` requires $z_{\mathsf d}$ to be supported at an idempotent sum $e'$ (`IsIdemSum e' P'`, hence $e'\bar e'=0$) of a finite set $P'$ of places where $\mathfrak a_E$ or $\bar{\mathfrak a}_E$ has non-zero exponent; the text omitted "an idempotent sum of a finite set of". | Added the `AllSome` existence clauses, arbitrary subgroup $K\le\GL_{\rk V_X}(\A_{E,f})$, and $b_\tau A_\tau=A_\tau h_\tau$ formulation in (e); added "an idempotent sum of a finite set of places of $E$" to $z_{\mathsf d}$ in (f). |
| `res:P6.S6.R08.D2` | `GlobalTheory.Hk3.Core` | DEVIATION | (1) In (h), typo "For a subspace $J\le G_f(V)$" instead of "subgroup". (2) In (c)(iii), called $h_A(i)$ "right-$J$ coset representatives" for `IsDC`, which tests $a^{-1}g\in J$ (left cosets $aJ$). (3) In (c), wrote "sign-negated dual $\{(-\lambda,s)\}$" for `dualPar`, which negates the rational value $\lambda$ while keeping the sign $s$. (4) In (f)(G3), wrote "conjugating matrix entries by $\pi^{-1}$" without specifying the action $((g_{\mathfrak P})_{\pi(a),\pi(b)})_{a,b}$ of `reord`. | Fixed "subspace" to "subgroup" in (h); clarified "left cosets $aJ$ ($a\in J\,h_x(i)\,J$)" in (c)(iii); changed "sign-negated dual" to "value-negated dual" in (c); wrote out the reindexing formula $((g_{\mathfrak P})_{\pi(a),\pi(b)})_{a,b}$ in (f)(G3). |
| `res:P6.S6.R08.D3` | `Formalism.IndefR.WeilFull.RealAtO` | EXACT | Matches `RealAtO`, `PairSetup`, `quadOp`, `halfTrJ`, `mCoef`, `nCoef`, `fCoord`, `adX`, `PosF`, `LineAtExists`, `IsLineAt`, `IsONBasis`, `cplxO`, `unitMap`, `HasInfExp`, `lieAt`, `oneP` (including `+ αS * tr(XT) - αT * tr(XS)` and totality conventions). | none |
| `res:P6.S6.R08.D4` | `Formalism.MainNotions.StandardLatticesGL3.oddE0` | EXACT | Matches all 5 conjuncts of `oddE0` and all supporting definitions (`tor0`, `stdL`, `La0`, `YYl`, `AA0`, `Hf`, `al`, `U`, `ThSp`, `normSq`, `nrm1Sq`, `U1`, `sgStar`, `th0`, `hYY`, `OnB`, `LocBasis`, `LaB`, `coordB`, `pullB`, `Iop`, `Mod1All`, `LocForm`, `CoefIn`, `taylor`, totality conventions). | none |
| `res:P6.S6.R08.D5` | `GlobalTheory.FunObj.unfTerm` | WRONG | In (c), `givenLevel` at $(i,0)$ was stated as "the congruence subgroup $1+\varpi_w^{e_w}M(\cO_{E_w})$", whereas Lean defines it via `glLatCong (unifAt w ^ cosExp G w) (stdLat)` $= \GL(\cO_{E_w})\cap(1+\varpi_w^{e_w}M(\cO_{E_w}))$. Whenever $e_w=0$ (every $w\in\mathcal Q_\mu\smallsetminus W_0$), $1+\varpi_w^0 M(\cO_{E_w})=M(\cO_{E_w})$ is not even a subgroup of $\GL(E_w)$ and disagrees with $\GL(\cO_{E_w})$. | Replaced with "$\GL(\cO_{E_w})\cap\bigl(1+\varpi_w^{e_w}M(\cO_{E_w})\bigr)$ (which equals $\GL(\cO_{E_w})$ when $e_w=0$)". |
| `res:P6.S6.R08.D6` | `GlobalTheory.FunObj.IsSquareConst` | EXACT | Matches `IsSquareConst`, `SquareConv`, `kerBig`, `kerSmall`, `routeBig`, `routeSmall`, `translates`, `zdeg`, `IsMatched`, `RealMatch.Matched`, `RealMatch.Over`, `HasFlip`, `HasLocal`, `IsLocVec`, `flipAt`, `tensT`, `IsNatDatum`, `HasDepth` verbatim. | none |
| `res:P6.S6.R10a.D1` | `GlobalTheory.FunObj.listedWt` | EXACT | Matches `listedWt`, `wt`, `wtOf`, `Node.par`, `parV`, `parD`, `parPi`, `parX`, `weightX`, `IsHC`, `WtOK`, `nuEnd`, `JetInVV`, `jetMap`, `jetOp`, `Interlace`, `SameShift`, `IsFunForm`, `dualSubst`, `ReadOK`, `funOf`, `covOf`, `jetTab`, `fockComp`, `kkMap` (at $c=1$), `scal`, `colAt`, `rowAt`, `colMap`, `rowMap`, `brStd`, `brPair`, `pairBK`, `rhoVr`, `pairAt`, `ptTop`, `ptRow`, `psiC`, `formC`, `aaVac`, `IsFlipFin`, `IsLocVec`. | none |
| `res:P6.S6.R10a` | `GlobalTheory.RowTest.ConvK` | EXACT | Matches `ConvK`, `SumOK` (all 11 clauses), `classSum`, `ProjAt`, `FlipAt`, `UnfoldAt`, `JetsAt`, `FormulaAt`, `StepProj`, `StepFlip`, `StepUnfold`, `StepJets`, `IsFlipFin`, `oppPure`, `oppTens`, `xiVals`, `psiK`, `cTot`, `vK`, `FConv`, `ThetaConv`, `BplusConv`, `IsExpansion`, `Classes`, `invGam`, `pairAt`, `vCore`, `sAA`, `SumChoice`, `formC`, `vPair`, `vSum`, `oppPath` (including quantifier order and totality conventions). | none |

### Verbatim `rhq.py` evidence for every DEVIATION and WRONG

#### `res:P6.S6.R08` (WRONG)

```lean
[structure] GlobalTheory.RowClaim.HidaSetting  (Development/AbelianVarietyTheory/Statements/HeckeThetaIntegrals/FormulaAt.lean:22-62, dom=1)
    22| structure HidaSetting (large₂ : SizeData₂ D) (R : RealDat D A Ks) (F : Face D A) : Prop where
    23| 
    24|   size : GlobalTheory.IndefiniteRowSideFullHecke.LevelPlusSubgroup.SizeRows large₂
    25| 
    26|   eser : GlobalTheory.GLq.ESerTie D
    27| 
    28|   host : HostHyp D
    29| 
    30|   hF : D.host.F = maximalRealSubfield D.host.E
    31| 
    32|   core : GlobalTheory.Hk3.Core R F
    33| 
    34|   mu_off : R.tup_mu_off
    35| 
    36|   mu_used : R.tup_mu_used
    37| 
    38|   mu_ne : R.tup_mu_ne
    39| 
    40|   mu_conj : R.tup_mu_conj
    41| 
    42|   mu_on : R.tup_mu_on
    43| 
    44|   grp : R.grp_record
    45| 
    46|   guard : Formalism.IndefR.FWT.QGuard R
    47| 
    48|   fin : Finite T
    49| 
    50|   fullY : ∀ t k, k + 1 < D.R.m → IsWeilFull R.ψ (Yc D k) (Yc D (k + 1)) (Lift.chrStep (R.toLevCh.mu t) R.eta (k + 1)).1
    51|     (Lift.chrStep (R.toLevCh.mu t) R.eta (k + 1)).2 (R.ωY t k)
    52| 
    53|   fullX : ∀ t, IsWeilFull R.ψ (Yc D (D.R.m - 1)) D.sp.X' (Lift.chrStep (R.toLevCh.mu t) R.eta D.R.m).1
    54|     (Lift.chrStep (R.toLevCh.mu t) R.eta D.R.m).2 (R.ωX t)
    55| 
    56|   std : IsStdChar D R.ψ (-1)
    57| 
    58|   stdX : (∀ a b, D.sp.X'.hT (D.sp.X'.frame a) (D.sp.X'.frame b) = if a = b then 1 else 0) ∧
    59|     D.sp.X'.L0 = Submodule.span (𝓞 D.host.E) (Set.range D.sp.X'.frame)
    60| 
    61|   betaX : R.βX = 1
```

```lean
[structure] Formalism.IndefR.Links.LevCh  (Formalism/LocalToGlobal/IndefiniteReal/LinksDefs.lean:388-420, dom=1)
   388| structure LevCh (T : Type) where
   389| 
   390|   C : Formalism.L2.Host.CharFrame D
   391| 
   392|   xiH : T → Formalism.L2.Host.HChar D.host.E
   393| 
   394|   mu0 : ℕ → ((AE D)ˣ →* Circle)
   395| 
   396|   eta : (AE D)ˣ →* Circle
   397| 
   398|   xi : T → ((AE D)ˣ →* Circle)
   399| 
   400|   Pg : Finset (Pl D.host.E)
   401| 
   402|   Q : T → Finset (Pl D.host.E)
   403| 
   404|   chi : ℕ → ∀ PP : Pl D.host.E, (kP PP)ˣ →* ℂˣ
   405| 
   406|   xiR : T → ∀ PP : Pl D.host.E, (kP PP)ˣ →* ℂˣ
   407| 
   408|   ΛY : ∀ j, Submodule (𝓞 D.host.E) (Fin (Yc D j).rank → D.host.E)
   409|   ΛX : Submodule (𝓞 D.host.E) (Fin D.sp.X'.rank → D.host.E)
   410|   ΛV : ∀ i, Submodule (𝓞 D.host.E) (Fin (Vc D i).rank → D.host.E)
   411|   ΛW : ∀ i, Submodule (𝓞 D.host.E) (Fin (Wc D i).rank → D.host.E)
   412| 
   413|   βY : ∀ j, GL (Fin (Yc D j).rank) (EAf D)
   414| 
   415|   βX : GL (Fin D.sp.X'.rank) (EAf D)
   416| 
   417|   βV : ∀ i, GL (Fin (Vc D i).rank) (EAf D)
   418| 
   419|   βW : ∀ i, GL (Fin (Wc D i).rank) (EAf D)
```

```lean
[structure] GlobalTheory.FunObj.UnfTerm  (Development/AbelianVarietyTheory/Definitions/Divisors/FlatTensorVacuum.lean:230-239, dom=1)
   230| structure UnfTerm where
   231| 
   232|   coef : ℚ
   233| 
   234|   datum : ColArgs G → RowArgs G → ℂ
   235| 
   236|   pr : ∀ j : ℕ, 0 < j → j < G.m → Subgroup (GL (Fin (topRank G j)) k)
   237| 
   238|   row : ∀ i : ℕ, Subgroup (GL (Fin (G.rank (i, G.m))) k)
```

#### `res:P6.S6.R08.D1` (WRONG)

```lean
[def] Formalism.IndefR.Lev.IsMeasLevW  (Formalism/LocalToGlobal/IndefiniteReal/SubgroupCharExtensionOneApply.lean:122-132, dom=1)
   122| def IsMeasLevW (V : HSp D) (K : Subgroup (GL (Fin V.rank) (EAf D)))
   123|     (good : ∀ ρ : D.what₂.Tau, Measure (UpqT (V.sig (tauE D ρ)).1 (V.sig (tauE D ρ)).2) → Prop) (μ : Measure (GA D V)) : Prop :=
   124|   μ.IsHaarMeasure ∧
   125|   AllSome (IsInfFam (D := D)) fun θ =>
   126|   AllSome (fun A : ∀ ρ : D.what₂.Tau, Matrix (Fin (V.sig (tauE D ρ)).1 ⊕ Fin (V.sig (tauE D ρ)).2) (Fin V.rank) ℂ =>
   127|     ∀ ρ, (A ρ)ᴴ * Formalism.UG.Jpq (V.sig (tauE D ρ)).1 (V.sig (tauE D ρ)).2 * A ρ = gramAt D V ρ) fun A =>
   128|   AllSome (fun m : ∀ ρ : D.what₂.Tau, Measure (UpqT (V.sig (tauE D ρ)).1 (V.sig (tauE D ρ)).2) => ∀ ρ, good ρ (m ρ)) fun m =>
   129|   ∀ B : ∀ ρ : D.what₂.Tau, Set (UpqT (V.sig (tauE D ρ)).1 (V.sig (tauE D ρ)).2), (∀ ρ, MeasurableSet (B ρ)) →
   130|     μ {h | finE V h ∈ K ∧
   131|         ∀ ρ, ∃ b ∈ B ρ, UpqT.mat b * A ρ = A ρ * infMat D.sp.cm.sig V.gram (θ ρ) h} = ∏ ρ, m ρ (B ρ)
```

```lean
[def] Formalism.MainNotions.GlobalTheoryTheory.GenusMassVolumes.AllSome  (Formalism/SharpRestriction/GlobalSchurBounds/GeneralLinearActions/GenusMassVolumes.lean:11-12, dom=1)
    11| def AllSome {α : Sort*} (P : α → Prop) (Q : α → Prop) : Prop := (∃ a, P a) ∧ ∀ a, P a → Q a
```

```lean
[structure] GlobalTheory.FunObj.FinDatum  (Development/AbelianVarietyTheory/Definitions/Divisors/KernelNormConstantSpec.lean:105-125, dom=1)
   105| structure FinDatum (t : T) (p : Pair T) where
   106| 
   107|   P : Finset (Pl D.host.E)
   108| 
   109|   P_over : ∀ w ∈ P, w.under (𝓞 D.host.F) ∈ G.pl.S0 ∨ ∃ w' ∈ L.Q t, w.under (𝓞 D.host.F) = w'.under (𝓞 D.host.F)
   110| 
   111|   e : AE D
   112| 
   113|   e_is : IsIdemSum e P
   114| 
   115|   fn : WO (G.pS p) (G.pT p) → ℂ
   116| 
   117|   sb : IsSBHalf e (latO (G.pS p) (G.pT p) (G.latS p : Set _) (G.latT p : Set _) fun _ => True) fn
   118| 
   119|   z : GA D (G.pS p)
   120| 
   121|   z_cen : ∃ c : AE D, mt _ z = c • (1 : Matrix _ _ (AE D))
   122| 
   123|   z_supp : ∃ (P' : Finset (Pl D.host.E)) (e' : AE D), IsIdemSum e' P' ∧ SuppAt e' _ z ∧ ∀ w ∈ P',
   124|     FractionalIdeal.count D.host.E w D.host.AA ≠ 0 ∨ FractionalIdeal.count D.host.E w D.host.AAbar ≠ 0
```

#### `res:P6.S6.R08.D2` (DEVIATION)

```lean
[def] Formalism.IndefR.Bridge.IsDC  (Formalism/LocalToGlobal/IndefiniteReal/Bridge.lean:54-57, dom=1)
    54| def IsDC (J : Subgroup G) (x : G) (A : Finset G) : Prop :=
    55|   (∀ a ∈ A, ∃ k₁ k₂ : J, a = (k₁ : G) * x * k₂) ∧
    56|     ∀ g : G, (∃ k₁ k₂ : J, g = (k₁ : G) * x * k₂) → ∃! a, a ∈ A ∧ a⁻¹ * g ∈ J
```

```lean
[def] Formalism.IndefR.Links.parAt  (Formalism/LocalToGlobal/IndefiniteReal/LinksDefs.lean:317-320, dom=1)
   317| def parAt (W : HSp D) (σ : D.what₂.LL →+* ℂ) (ρ : D.what₂.Tau) : SPar :=
   318|   if labE σ (lab σ ρ) = tauE D ρ then Formalism.L2.NTheta.holPar _ _ (kapAt W σ ρ)
   319|   else dualPar (Formalism.L2.NTheta.holPar _ _ (kapAt W σ ρ))
```

```lean
[def] Formalism.IndefR.Mult.dualPar  (Formalism/LocalToGlobal/IndefiniteReal/ScalarOnPartsFull.lean:15-16, dom=1)
    15| def dualPar (S : SPar) : SPar := S.image fun x => (-x.1, x.2)
```

```lean
[def] Formalism.IndefR.Links.reord  (Formalism/LocalToGlobal/IndefiniteReal/LinksChar.lean:76-78, dom=1)
    76| def reord {Pg : Finset (Pl D.host.E)} {r : ℕ} (π : Equiv.Perm (Fin r)) (g : G0 Pg r) : G0 Pg r :=
    77|   fun PP => Units.map (Matrix.reindexAlgEquiv (kP PP.1) (kP PP.1) π.symm).toMonoidHom (g PP)
```

```lean
[def] Formalism.IndefR.Bridge.AdForms  (Formalism/LocalToGlobal/IndefiniteReal/Bridge.lean:18-30, dom=1)
    18| def AdForms (ρ : Γ →* Module.End ℂ W) (J : Subgroup G) (χ : J →* ℂˣ) : Submodule ℂ (G → W) where
    19|   carrier := {F | ∀ (γ : Γ) (h : G) (k : J), F (ι γ * h * k) = (χ k : ℂ) • ρ γ (F h)}
    20|   add_mem' := by
    21|     intro F F' hF hF' γ h k
    22|     simp only [Pi.add_apply, hF γ h k, hF' γ h k, map_add, smul_add]
    23|   zero_mem' := by
    24|     intro γ h k
    25|     simp
    26|   smul_mem' := by
    27|     intro a F hF γ h k
    28|     simp only [Pi.smul_apply, hF γ h k, map_smul]
    29|     rw [smul_comm]
```

#### `res:P6.S6.R08.D5` (WRONG)

```lean
[def] GlobalTheory.FunObj.givenLevel  (Development/AbelianVarietyTheory/Definitions/Divisors/ExistsGivenStageEqOne.lean:310-314, dom=1)
   310| def givenLevel : (locGrid G t w).Level
   311|   | (_, 0) => glLatCong (unifAt w ^ cosExp G w) (stdLat (Kw w) _)
   312|   | (0, j + 1) => (stepGroup L t w (j + 1)).map (reGL (ixFin G t w (j + 1))).toMonoidHom
   313|   | (_ + 1, _ + 1) => KO (Kw w) _
```

```lean
[def] GlobalTheory.SplitFlip.glLatCong  (Development/AbelianVarietyTheory/Definitions/Divisors/RankEqCardIffExistsFrameMatrixFirstColumnBlock.lean:458-472, dom=1)
   458| def glLatCong (c : kˣ) (Λ : Submodule 𝒪[k] (D → k)) : Subgroup (GL D k) where
   459|   carrier := {h | h ∈ glLat Λ ∧ ∀ x ∈ Λ, x ᵥ* (h.val - 1) ∈ c • Λ}
   460|   one_mem' := ⟨one_mem _, fun x _ => by simp⟩
   461|   mul_mem' := by
   462|     rintro g h ⟨hg, hg'⟩ ⟨hh, hh'⟩
   463|     refine ⟨mul_mem hg hh, fun x hx => ?_⟩
   464|     rw [show (g * h).val - 1 = g.val * (h.val - 1) + (g.val - 1) by simp [mul_sub], vecMul_add, ← vecMul_vecMul]
   465|     exact add_mem (hh' _ ((hg x).2 hx)) (hg' x hx)
   466|   inv_mem' := by
   467|     rintro h ⟨hh, hh'⟩
   468|     refine ⟨inv_mem hh, fun x hx => ?_⟩
   469|     rw [show (h⁻¹).val - 1 = -((h⁻¹).val * (h.val - 1)) by rw [mul_sub, Units.inv_mul, mul_one, neg_sub],
   470|       vecMul_neg, ← vecMul_vecMul]
   471|     exact neg_mem (hh' _ (((glLat Λ).inv_mem hh x).2 hx))
```

## PROOF REVIEW

No proof environments were rewritten or added in Pass 3 (all 11 proofs in `P6_S6_a.tex` are byte-identical to `before_pass3/P6_S6_a.tex`), and no new `\LeanRef` pointers were introduced. All external definitions cited to resolve `rem:P6.S6.R08.ledger` (`res:P14.S2.R30ba.D1`~(a) for `Formalism.L2.DIV.FamIn` and `res:P11.S5.R07.D1`~(b) for `Formalism.BasicNotions.NTypes.e0`) were verified against verbatim `rhq.py src` output and match field-for-field. All 49 distinct cross-section `\cref` targets in lines 287--802 exist in `label_index.tsv`. Retaining `\label{rem:P6.S6.R08.ledger}` on the non-Ledger `[Note]` remark prevents dangling references in the five external section files (`P6_S4_a.tex`, `P6_S6_b.tex`, `P6_S7_c.tex`, `P6_S9_c.tex`, `P16_S15.tex`). Findings on the definitions (before referee repair):

- **Unit `res:P6.S6.R08` — Severity: `blocker` (plus 1 `minor`).**
  - Issue: `(H18)` misstated `R.βX = 1` (`R.βX : GL (Fin D.sp.X'.rank) (EAf D)` in `Formalism.IndefR.Links.LevCh`) as "the number $\beta_X$ of $\mathcal R$ equals $1$"; also minor in (b): `UnfTerm.coef : ℚ` written as $\mathrm{coef}\in\C$. Verbatim Lean evidence pasted in `## STATEMENT AUDIT` above (`HidaSetting`, `LevCh`, `UnfTerm`).
  - Fix applied: Corrected `(H18)` to state that the adelic frame $\beta_X\in\GL_{\rk X'}(\A_{E,f})$ equals the identity matrix $1$, and tightened $\mathrm{coef}\in\Q$ in (b).

- **Unit `res:P6.S6.R08.D1` — Severity: `blocker`.**
  - Issue: (1) In (e), `Formalism.IndefR.Lev.IsMeasLevW` uses `AllSome` for $\theta$, $A$, and $m$ and takes an arbitrary `K : Subgroup (GL (Fin V.rank) (EAf D))`; omitting the existence clauses of `AllSome` made the printed predicate vacuously true when no such $\theta, A, m$ exist. (2) In (f), `GlobalTheory.FunObj.FinDatum.z_supp` requires support at an idempotent sum (`IsIdemSum e' P'`) of places where $\mathfrak a_E$ or $\bar{\mathfrak a}_E$ has non-zero exponent, which was omitted. Verbatim Lean evidence pasted in `## STATEMENT AUDIT` above (`IsMeasLevW`, `AllSome`, `FinDatum`).
  - Fix applied: Restored the `AllSome` existence clauses, arbitrary subgroup $K\le\GL_{\rk V_X}(\A_{E,f})$, and $b_\tau A_\tau=A_\tau h_\tau$ condition in (e), and restored "an idempotent sum of a finite set of places of $E$" in (f).

- **Unit `res:P6.S6.R08.D2` — Severity: `major`.**
  - Issue: Four inaccuracies relative to `Bridge.AdForms`, `Bridge.IsDC`, `Links.parAt`/`Mult.dualPar`, and `Links.reord`: "subspace $J\le G_f(V)$" (typo for subgroup), "right-$J$ coset representatives" for left cosets $aJ$ ($a^{-1}g\in J$), "sign-negated dual $\{(-\lambda,s)\}$" (negates value $\lambda$, keeps sign $s$), and "conjugating matrix entries by $\pi^{-1}$" without specifying $((g_{\mathfrak P})_{\pi(a),\pi(b)})_{a,b}$. Verbatim Lean evidence pasted in `## STATEMENT AUDIT` above.
  - Fix applied: Corrected all four in place in `res:P6.S6.R08.D2`~(c), (f), (h).

- **Unit `res:P6.S6.R08.D5` — Severity: `blocker`.**
  - Issue: In (c), `GlobalTheory.FunObj.givenLevel` at $(i,0)$ uses `GlobalTheory.SplitFlip.glLatCong (unifAt w ^ cosExp G w) (stdLat)` $= \GL(\cO_{E_w})\cap(1+\varpi_w^{e_w}M(\cO_{E_w}))$, whereas the printed text wrote $1+\varpi_w^{e_w}M(\cO_{E_w})$, which fails to be a subgroup whenever $e_w=0$ ($w\in\mathcal Q_\mu\smallsetminus W_0$). Verbatim Lean evidence pasted in `## STATEMENT AUDIT` above (`givenLevel`, `glLatCong`).
  - Fix applied: Corrected to $\GL(\cO_{E_w})\cap\bigl(1+\varpi_w^{e_w}M(\cO_{E_w})\bigr)$ (noting equality with $\GL(\cO_{E_w})$ when $e_w=0$).

## LEDGER REMARKS

none

## CHANGED OR ADDED RESULTS

res:P6.S6.R08
res:P6.S6.R08.D1
res:P6.S6.R08.D2
res:P6.S6.R08.D3
res:P6.S6.R08.D4
res:P6.S6.R08.D5
res:P6.S6.R08.D6
res:P6.S6.R10a.D1
res:P6.S6.R10a

## CHANGED BY THE REFEREE

res:P6.S6.R08
res:P6.S6.R08.D1
res:P6.S6.R08.D2
res:P6.S6.R08.D5

## REQUESTS TO OTHER FILES

- `P6_S4_a.tex`, `P6_S6_b.tex`, `P6_S7_c.tex`, `P6_S9_c.tex`, `P16_S15.tex`: these five files still reference `rem:P6.S6.R08.ledger` (valid via the retained `[Note]` remark) and may optionally be updated in a later editorial pass to cite `res:P14.S2.R30ba.D1`~(a), `res:P11.S5.R07.D1`~(b), and `res:P6.S6.R08.D2` to `res:P6.S6.R08.D6` directly.
