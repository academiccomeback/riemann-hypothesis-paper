# Pass 3 Independent Blind-Unfolding Referee Report: `P6_S6_g`

Blind Lean unfolding notes: `E:/Riemann Hypothesis/paper/tex/build/scratch_ref3_P6_S6_g/blind_lean_notes.md`.
Build `P6_S6_g_g` after referee repairs: OK, 54 pages, 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character` warnings, CRLF preserved (`CRLF=989, LF-only=0`), 0 raw non-ASCII characters in the Pass 3 region.

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| `res:P6.S6.R43g` | `GlobalTheory.Core.Mi.perLaw_holds` | EXACT | none (statement unchanged from `before_pass3`, matches `perLaw_holds` and unfolded `SBes`, `SBes.PerLaw`, `RowFun`, `InHH`, `IsStdChar`) | none |
| `rem:P6.S6.R43g.ledger` | `(NONE)` (remark, unlisted by closer) | (remark) | updated `\cref{rem:P6.S6.R44.ledger}(b)` to `\cref{res:P6.S6.R44.L9}`; accurate | none |
| `res:P6.S6.R44.L1` | `GlobalTheory.MiTop.BottomHypotheses` | WRONG | (1) Symbol clash: `$R$` denoted three distinct objects inside the same definition: the three-level real links $R$ in (a)(B1)(iv)--(v), right translation $R(z)$ in (c) *Shift operator*, and the isometric isomorphism $R\colon\mathbf M_u\xrightarrow{\sim}\mathbf M_u$ in (c) *Bottom relation*. (2) In (c) *Pairing* (`IsPairing'`), stated "equal almost everywhere to $x\mapsto f(\iota_{\mathsf X}^{-1}(x)\,w)$ on $G_{\mathsf X}(\A)$" instead of "almost everywhere on $\mathcal F_{\mathsf X}$" (`=ᵐ[muX W.S.X]` where `muX = muA.restrict fund`, essential since `f` is arbitrary in `IsPairing'`), and omitted the `PuFun` totality convention (`0` if not in $L^2(\mathcal F_{\mathsf X})$). | In (c) *Pairing*, restricted a.e. equality to $\mathcal F_{\mathsf X}$ and stated the $\Pu{u}T:=0$ totality convention; in *Shift operator*, replaced `$R(z)$` with explicit pointwise formula $\mathrm{rw}(V_0e)(v)(g)=\mathrm{rw}(e)(v)(gz)$; in *Bottom relation*, renamed the isometry to $R_u$. |
| `res:P6.S6.R44.L2` | `GlobalTheory.MiTop.descent_eV_mem_level_alt` | EXACT | none | none |
| `res:P6.S6.R44.L3` | `GlobalTheory.MiTop.exists_isShift_of_center_alt` | EXACT | none | none (proof notation adjusted) |
| `res:P6.S6.R44.L4` | `GlobalTheory.MiTop.botHyp_match_alt` | EXACT | none (note double inverse in `Matches`/`ConjLevel`: `(w⁻¹)⁻¹ * g * w⁻¹ = w * g * w⁻¹`) | none (proof repaired; see Proof Review) |
| `res:P6.S6.R44.L5` | `GlobalTheory.Core.Mi.evalAll_rows` | DEVIATION | In (b), wrote "$j_w(T)=\overline{f_{T,\otimes_\tau v_\tau,w}}$ almost everywhere on $G_{\mathsf X}(\A)$" instead of "almost everywhere on $\mathcal F_{\mathsf X}$" (`=ᵐ[muX X]`, matching $j_w(T)\in HH_{\mathsf X}\subseteq L^2(\mathcal F_{\mathsf X})$). (Combines `exists_conjVec`, `rowFun_evS`, and `evalAll_rows`, all listed on `\Lean`.) | Changed "almost everywhere on $G_{\mathsf X}(\A)$" to "almost everywhere on $\mathcal F_{\mathsf X}$". |
| `res:P6.S6.R44.L6` | `GlobalTheory.MiTop.PairingL2.pairForm_alt` | EXACT | none | none |
| `res:P6.S6.R44.L7` | `GlobalTheory.MiTop.exists_linear_isometry_colForm_rTrans_of_pin` | WRONG | Symbol clash in the same sentence: `$R$` denoted both the $\C$-linear isometric isomorphism $R\colon\mathbf M_u\xrightarrow{\sim}\mathbf M_u$ (`$R\varphi$`) and the right-translation operator `$R(\eta^{-1})\Phi_{C,\xi}$` (and also the real datum $R$ in ambient notation). | Renamed the isometry to $R_u\colon\mathbf M_u\xrightarrow{\sim}\mathbf M_u$ and wrote $\Phi_{C_0,\xi}(g)=\Phi_{C,\xi}(g\eta^{-1})$ for all $g\in\U(X_0)(\A)$. |
| `res:P6.S6.R44.L8` | `GlobalTheory.Core.Mi.colDict_rd_eq_colForm` | EXACT | none | none |
| `res:P6.S6.R44.L9` | `GlobalTheory.MiTop.botRel_of_pin_of_mem_center` | EXACT | none | none (proof repaired; see Proof Review) |
| `res:P6.S6.R44.L10` | `GlobalTheory.MiTop.anchor_pairs_alt` | EXACT | none | none |
| `res:P6.S6.R44.L11` | `GlobalTheory.MiTop.AtReal.anchor_word_alt` | EXACT | none | none |
| `res:P6.S6.R44.L12` | `GlobalTheory.MiTop.colCrd_of_real_pack` | EXACT | correctly proved stronger form with explicit scaling factor $r'_u=1$ (verified in `ColCrdHolds.lean` line 33) | none |
| `res:P6.S6.R44` | `GlobalTheory.MiTop.miStar2_of_bot_lev_fam_served_puNZ` | EXACT | none | none |
| `rem:P6.S6.R44.ledger` | `(NONE)` (remark) | (remark) | retitled from `[Ledger]` to `[Sources of \cref{res:P6.S6.R44}]`; all former open items genuinely closed in `res:P6.S6.R44.L1`--`L12` and `res:P6.S6.R44` | none |

### Verbatim `rhq.py` evidence for DEVIATION and WRONG statements

#### `res:P6.S6.R44.L1` (WRONG before repair)

```lean
[def] GlobalTheory.MiTop.IsPairing'  (Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/FormsAtZero.lean:70-72, dom=1)
    70| def IsPairing' (u : D.what₂.Word) (t : GA D (D.sp.Y 0)) (f : GA D (D.sp.Y 0) → ℂ) (T : Cu W.S.X u W.S.Y.hK) (b : ℂ) : Prop :=
    71|   ∃ φ : L2X W.S.X, (φ : W.S.X.B.I.GA → ℂ) =ᵐ[muX W.S.X] evS W.S.X W.Q.instEq t f ∧
    72|     b = ⟪star φ, PuFun W.S.X u W.S.Y.hK (W.S.Y.Dt u) T⟫_ℂ
```

```lean
[abbrev] Formalism.L2.SG.RowDict.muX  (Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/RowDict.lean:98-99, dom=1)
    98| abbrev muX : Measure X.B.I.GA := (X.B.I.muA X.B.μf).restrict X.B.fund
```

```lean
[def] Formalism.L2.SG.PoincareInHH.PoincareSetting.PuFun  (Formalism/LocalToGlobal/SiegelLatticeTheory/HaarTransversals/PoincareInHH.lean:185-187, dom=1)
   185| def PuFun (hK : X.LevelSubgroupCharacter) (Dt : Set X.B.I.GA) (T : Cu X u hK) : X.B.I.L2 X.B.μf X.B.fund :=
   186|   if hm : MemLp (Pser X u hK Dt T) 2 ((X.B.I.muA X.B.μf).restrict X.B.fund) then hm.toLp _ else 0
```

```lean
[def] GlobalTheory.MiTop.IsShiftOperator  (Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/FormsAtZero.lean:96-99, dom=1)
    96| def IsShiftOperator (z : GA D (D.sp.Y 0)) (V : W.Q.Rl.HE.H →ₗ[ℂ] W.Q.Rl.HE.H) : Prop :=
    97|   (∀ e v, _root_.GlobalTheory.MiTop.rowFormOfVector W (V e) v = rTrans (show GA D (Yc D 0) from z) (_root_.GlobalTheory.MiTop.rowFormOfVector W e v)) ∧ (∀ e, ‖V e‖ = ‖e‖) ∧
    98|     ∀ e, W.Q.Rl.HE.e e ∈ W.Q.Rl.toRealDat.EEat (W.Q.Rl.toRealDat.levR W.Q.F.lv2 true) →
    99|       W.Q.Rl.HE.e (V e) ∈ W.Q.Rl.toRealDat.EEat (W.Q.Rl.toRealDat.levR W.Q.F.lv2 true)
```

```lean
[def] GlobalTheory.MiTop.BottomRelation  (Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/FormsAtZero.lean:100-105, dom=1)
   100| def BottomRelation (z : GA D (D.sp.Y 0)) {u : D.what₂.Word} (d : _root_.GlobalTheory.MiTop.BottomData W u) : Prop :=
   101|   ∃ R : D.what₂.Mu u ≃ₗᵢ[ℂ] D.what₂.Mu u, ∀ (φ φ' : D.what₂.Mu u), ∀ T ∈ _root_.GlobalTheory.MiTop.BaseRowSpace W, ∀ T' ∈ _root_.GlobalTheory.MiTop.BaseRowSpace W, ∀ α α' : ℂ,
   102|     (∀ y v, α * d.per φ T y v + α' * d.per φ' T' y v = 0) →
   103|     ∀ (v : SmT (W.Q.Rl.MY 0)) C C' b b', _root_.GlobalTheory.MiTop.IsColumnForm W u C (R φ) → _root_.GlobalTheory.MiTop.IsColumnForm W u C' (R φ') →
   104|       _root_.GlobalTheory.MiTop.IsPairing' W u (z * (show GA D (D.sp.Y 0) from W.Q.tS)) (T v) C b →
   105|       _root_.GlobalTheory.MiTop.IsPairing' W u (z * (show GA D (D.sp.Y 0) from W.Q.tS)) (T' v) C' b' → α * b + α' * b' = 0
```

#### `res:P6.S6.R44.L5` (DEVIATION before repair)

```lean
[def] GlobalTheory.Core.Mi.EvalAll  (Development/AbelianVarietyTheory/Definitions/LatticeFrames/ThetaIdentityOfMapsAll.lean:94-98, dom=1)
    94| def EvalAll (θ : InfFam D) {S : D.what₂.Tau → SPar} (M : DSModel (D.sp.Y 0) S) (J : Set (GA D (D.sp.Y 0)))
    95|     (χ : GA D (D.sp.Y 0) → ℂ) (t : GA D (D.sp.Y 0)) (v₀ : M.Vec) : Prop :=
    96|   ∃ j : MultT θ M J χ →ₗ⋆[ℂ] HHX X, Function.Bijective j ∧ ∀ T : MultT θ M J χ,
    97|     (((j T : HHX X) : L2X X) : X.B.I.GA → ℂ) =ᵐ[muX X] fun x => star (evS X h t (T.1 (PiTensorProduct.tprod ℂ v₀)) x)
```

#### `res:P6.S6.R44.L7` (WRONG before repair)

```lean
[theorem] GlobalTheory.MiTop.exists_linear_isometry_colForm_rTrans_of_pin  (Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/CentralIsomRamified.lean:24-71, dom=23)
    24| theorem GlobalTheory.MiTop.exists_linear_isometry_colForm_rTrans_of_pin : ∀ {D : D7} {L : SizeData₂ D} {hT : GatTies D} {Gi : Formalism.MainNotions.G.Inst D L} {Gl : Formalism.MainNotions.G.LatInst D} {Kc : Formalism.MainNotions.G.Consts} {Yd : DivX D} {cX : ExtraC} {ex : Extra D L hT Gi Gl Kc Yd cX} (W : _root_.GlobalTheory.MiS.RealPackAlt ex), _root_.GlobalTheory.MiTop.BottomHypotheses W → ∀ u (d : _root_.GlobalTheory.MiTop.BottomData W u) z, d.Pin z → ∃ R : D.what₂.Mu u ≃ₗᵢ[ℂ] D.what₂.Mu u, ∀ φ C C₀, _root_.GlobalTheory.MiTop.IsColumnForm W u C (R φ) → _root_.GlobalTheory.MiTop.IsColumnForm W u C₀ φ → ∀ ξ, d.B.colForm C₀.1 ξ = rTrans d.a⁻¹ (d.B.colForm C.1 ξ)
```

```lean
[def] GlobalTheory.MixPer.rTrans  (Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/WittSmallGroupEmbeddingMemPointwiseStabilizerIso.lean:169-170, dom=1)
   169| def rTrans {G : Type} [Mul G] (h : G) (F : G → ℂ) : G → ℂ := fun g => F (g * h)
```

---

## PROOF REVIEW

All 12 added/rewritten proofs (`res:P6.S6.R44.L2`--`L12`, `res:P6.S6.R44`) and all 38 `\LeanRef` calls in lines 635--989 were checked against the Lean proof bodies. No disguised outlines or hidden real arguments were found; every proof is mathematically complete. Seven findings (2 `blocker`, 2 `major`, 3 `minor`) were identified in the closer's text and all seven have been repaired in place:

1. **Unit:** `res:P6.S6.R44.L1` | **Severity:** `blocker`
   - **Issue:** Three-way symbol clash for `$R$` inside the definition (`R` = real datum, `R(z)` = right translation, `R : M_u -> M_u` = isometric isomorphism), plus `IsPairing'` printed as a.e. equality on $G_{\mathsf X}(\A)$ rather than on $\mathcal F_{\mathsf X}$ (`=ᵐ[muX W.S.X]`) and missing the `PuFun` totality fallback (`0` when not in $L^2(\mathcal F_{\mathsf X})$). (Verbatim Lean evidence in Statement Audit above.)
   - **Fix applied:** Replaced `R(z)` by explicit pointwise right translation, renamed the isometry to $R_u$, restricted a.e. equality in *Pairing* to $\mathcal F_{\mathsf X}$, and added the $\Pu{u}T:=0$ totality convention.

2. **Unit:** `res:P6.S6.R44.L7` | **Severity:** `blocker`
   - **Issue:** Symbol clash inside the lemma statement: `$R$` denoted both the isometric isomorphism $R\colon\mathbf M_u\xrightarrow{\sim}\mathbf M_u$ and right translation $R(\eta^{-1})$ in the same sentence. (Verbatim Lean evidence in Statement Audit above.)
   - **Fix applied:** Renamed the isometry to $R_u$ throughout the statement and proof, and wrote the equation explicitly as $\Phi_{C_0,\xi}(g)=\Phi_{C,\xi}(g\eta^{-1})$ for all $g\in\U(X_0)(\A)$.

3. **Unit:** `res:P6.S6.R44.L4` (proof, part (1)) | **Severity:** `major`
   - **Issue:** Line 739 asserted that "$\mathbf e_{\mathsf W}$ being standard of sign $-1$ is part of the group/level data of $R$ in (B1)(iv)". Neither `Formalism.IndefR.Links.RealDat.IsGrp` nor `Formalism.IndefR.Links.LevCh.Is` contains `IsStdChar`; in Lean, `botHyp_match_alt` extracts it directly from `W.Q.stdChar`, a field of `Formalism.IndefR.IndefiniteRealisation`:
     ```lean
     [theorem] GlobalTheory.MiTop.botHyp_match_alt  (Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/BotHypMatch.lean:23-62, dom=1)
         37|   refine ⟨W.Q.charW.base.models, W.Q.charW.base.models.inf, W.Q.stdChar, ?_, ?_, ?_⟩
     ```
     ```lean
     [structure] Formalism.IndefR.IndefiniteRealisation  (Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/IndefRRealT.lean:30-88, dom=1)
         47|   stdChar : Formalism.L2.Theta.IsStdChar D Rl.ψ (-1)
     ```
   - **Fix applied:** Updated proof (1) to state that $\mathbf e_{\mathsf W}$ being standard of sign $-1$ is part of the indefinite realisation $Q$ of the real package $\mathsf W$.

4. **Unit:** `res:P6.S6.R44.L9` (proof, Step 1) | **Severity:** `major`
   - **Issue:** Line 865 justified `GlobalTheory.Core.Mi.per_rTrans` by "(substituting $h\mapsto ha$ and conjugating the unipotent variable by $\operatorname{emb}_B(a)$, using unimodularity of $\U(X_0)(\A)$ and invariance of the unipotent measure and Bessel character)". Because $\operatorname{emb}_B(a)$ enters on the *right* of $\operatorname{emb}_B(h)$ in `besFun`, the unipotent variable $n$ is not conjugated by $\operatorname{emb}_B(a)$ at all; the inner unipotent integral at $h$ is identically equal to the unshifted inner integral at $ha$, and right-translation invariance of the outer integral over $\mathcal F_H$ follows from unimodularity of $\U(X_0)(\A)$ and left $\U(X_0)(F)$-invariance of the inner integral (`inner_left`):
     ```lean
     [theorem] GlobalTheory.Core.Mi.per_rTrans  (Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/BesselPeriodRightTranslationInvariant.lean:86-97, dom=3)
         86| theorem GlobalTheory.Core.Mi.per_rTrans : ∀ (D : D7) (ψ : AddChar (AF D.host.F) ℂ) (ρ : ℕ) (B : BesLev D ρ) (φ : GA D B.A → ℂ)
         87|     (f : GA D B.V → ℂ) (a : GA D B.A), IsStdChar D ψ (-1) → IsContAut B.A φ → IsContAut B.V f →
         88|     B.per ψ (rTrans a φ) (rTrans (embA B.d B.o a) f) = B.per ψ φ f := by
         89|   intro D ψ ρ B φ f a hψ hφ hf
         90|   have hshift : ∀ h, ∫ n in B.vN.𝓝, besFun ψ 1 B.d B.o B.ζ (rTrans a φ) (rTrans (embA B.d B.o a) f) h n ∂B.vN.ν =
         91|       ∫ n in B.vN.𝓝, besFun ψ 1 B.d B.o B.ζ φ f (h * a) n ∂B.vN.ν := fun h => by
         92|     simp only [besFun, rTrans, map_mul, mul_assoc]
         93|   unfold BesLev.per besPer
         94|   simp_rw [hshift]
         95|   exact setIntegral_mul_right B (fun h => ∫ n in B.vN.𝓝, besFun ψ 1 B.d B.o B.ζ φ f h n ∂B.vN.ν)
         96|     (fun γ hγ h => inner_left B ψ hψ.1 φ f hφ.1 hf.1 hγ h) a
     ```
     Also Step 1 assumed a column form $C_0$ of $\varphi$ without noting its existence from bijectivity of $\mathcal D_{\operatorname{tr}_u}$.
   - **Fix applied:** Replaced the inaccurate parenthetical explanation with the exact mechanism above, and noted explicitly that $C_0$ is chosen using bijectivity of $\mathcal D_{\operatorname{tr}_u}\colon C_u\xrightarrow{\sim}\mathsf M^0_u$.

5. **Unit:** `res:P6.S6.R44.L5` (statement & proof) | **Severity:** `minor`
   - **Issue:** Statement (b) wrote "almost everywhere on $G_{\mathsf X}(\A)$" instead of "almost everywhere on $\mathcal F_{\mathsf X}$" (`=ᵐ[muX X]`). In the proof, "so integrating against $\mathrm{ph}$ gives $T_\infty\bar f=\bar f$" compressed the self-adjoint-projection argument of `Formalism.L2.SG.EvalTRph.rph_fix_of_coef` (`⟪f, X.Rph f⟫ = ‖f‖^2` and `⟪f - X.Rph f, f - X.Rph f⟫ = 0`), and attributed the Schur computation directly to `res:P14.S4.R14d.L8`~(i) (which actually went via `res:P6.S6.R43c` Step 4):
     ```lean
     [theorem] Formalism.L2.SG.EvalTRph.rph_fix_of_coef  (Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/RootLatticeThresholds/EvalTRph.lean:83-109, dom=5)
        105|   have h0 : ⟪f - X.Rph f, f - X.Rph f⟫_ℂ = 0 := by
        106|     rw [inner_sub_left, inner_sub_right, inner_sub_right, h2, h3, h1, inner_self_eq_norm_sq_to_K]
        107|     simp
        108|   exact (sub_eq_zero.1 (inner_self_eq_zero.1 h0)).symm
     ```
   - **Fix applied:** Updated the statement to "almost everywhere on $\mathcal F_{\mathsf X}$" and spelled out $\langle\bar f,T_\infty\bar f\rangle_{L^2}=\norm{\bar f}^2\implies\norm{\bar f-T_\infty\bar f}^2=0$ and "analogous to \cref{res:P14.S4.R14d.L8}~(i)".

6. **Unit:** `res:P6.S6.R44.L3` and `res:P6.S6.R44.L9` (proofs) | **Severity:** `minor`
   - **Issue:** Proofs used `$R(\cdot)$` for right translation right beside `$R$` for the real datum (`L3`) or the linear isometry (`L9`).
   - **Fix applied:** Defined right translation $\rho_{\mathrm r}(h)$ in the Notation paragraph before `res:P6.S6.R44.L1` and replaced `$R(\cdot)$` by `$\rho_{\mathrm r}(\cdot)$` in the proofs of `L3` and `L9` (and renamed the isometry to $R_u$ in `L9`).

7. **Unit:** `rem:P6.S6.R43g.ledger` (closure report omission) | **Severity:** `minor`
   - **Issue:** Modified by the closer (replacing `\cref{rem:P6.S6.R44.ledger}(b)` by `\cref{res:P6.S6.R44.L9}`) without being listed under `## CHANGED OR ADDED RESULTS` in `P6_S6_g.closure.md`. The textual update itself is accurate and prevents a stale sub-item reference.
   - **Fix applied:** Audited and included in `## CHANGED OR ADDED RESULTS` below.

---

## LEDGER REMARKS

none

(The single pre-Pass-3 Ledger remark `rem:P6.S6.R44.ledger` was retitled `[Sources of \cref{res:P6.S6.R44}]` after all its open items were genuinely unfolded in `res:P6.S6.R44.L1` and proved in `res:P6.S6.R44.L2`--`L12` and `res:P6.S6.R44`. The only external reference to `rem:P6.S6.R44.ledger` is in the generated table `P16_S15.tex`, line 69.)

---

## CHANGED OR ADDED RESULTS

- `rem:P6.S6.R43g.ledger` (remark, modified by closer)
- `res:P6.S6.R44.L1` (definition, added by closer, repaired by referee)
- `res:P6.S6.R44.L2` (lemma, added by closer)
- `res:P6.S6.R44.L3` (lemma, added by closer; proof notation repaired by referee)
- `res:P6.S6.R44.L4` (lemma, added by closer; proof repaired by referee)
- `res:P6.S6.R44.L5` (lemma, added by closer, repaired by referee)
- `res:P6.S6.R44.L6` (lemma, added by closer)
- `res:P6.S6.R44.L7` (lemma, added by closer, repaired by referee)
- `res:P6.S6.R44.L8` (lemma, added by closer)
- `res:P6.S6.R44.L9` (lemma, added by closer; proof repaired by referee)
- `res:P6.S6.R44.L10` (lemma, added by closer)
- `res:P6.S6.R44.L11` (lemma, added by closer)
- `res:P6.S6.R44.L12` (lemma, added by closer)
- `res:P6.S6.R44` (theorem, hypothesis citation updated and proof completed by closer)
- `rem:P6.S6.R44.ledger` (remark, retitled from Ledger to Sources by closer)

---

## CHANGED BY THE REFEREE

res:P6.S6.R44.L1
res:P6.S6.R44.L5
res:P6.S6.R44.L7

---

## REQUESTS TO OTHER FILES

- `P16_S15.tex` (generated table of open items): remove the row for `rem:P6.S6.R44.ledger` (line 69); `P6_S6_g.tex` now has 0 open Ledger remarks.
- `P6_S6_e.tex` (`res:P6.S6.R42.L1`~(h) / `res:P6.S6.R42.Ledger`): the bottom hypotheses `(B1)`--`(B7)` and the level hypothesis `(L1)`--`(L3)` are now defined in ordinary mathematics in `res:P6.S6.R44.L1`~(a),~(b) of `P6_S6_g.tex`.
