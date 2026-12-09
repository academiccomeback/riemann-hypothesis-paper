# Pass 3 Independent Referee Report: `P8_S5_a` (`P8.S5.R03`)

- **File audited**: `E:/Riemann Hypothesis/paper/tex/sections/P8_S5_a.tex`
- **Blind unfolding notes (written strictly before reading `.tex`, `.closure.md`, or `.evidence.md`)**: `E:/Riemann Hypothesis/paper/tex/build/scratch_ref3_P8_S5_a/blind_lean_notes.md`
- **Pre-computed integrity diff (`before_pass3/P8_S5_a.tex` vs current `P8_S5_a.tex`)**: 0 deleted non-Ledger labels, 0 lost `\Origin`/`\Lean` lines, Ledger remarks `1 -> 1` (`res:P8.S5.R03.Ledger`).
- **Final build after referee repairs**: `build_section.py "E:/Riemann Hypothesis/paper/tex/sections/P8_S5_a.tex" --name P8_S5_a_g` -> **OK, 47 pages**, 0 undefined control sequences, 0 multiply defined labels, 0 `"Missing character"` lines, 0 non-ASCII bytes, 0 missing `\cref` targets, 175/175 unique `\LeanRef`s verified in `decls.sqlite`.

---

## STATEMENT AUDIT

All 10 changed/added/reported numbered results in Pass 3 were blindly unfolded from Lean before reading `P8_S5_a.tex`. Verdicts below describe the closer's text **BEFORE** referee repair (summary: **3 `EXACT`, 0 `DEVIATION`, 7 `WRONG`, 0 `NOT CHECKED`**). All 7 `WRONG` verdicts stemmed from three systemic definitional defects in the closer's notation paragraphs `(N9)`, `(N10)`, and `(N11)` plus explicit misuses in the statements of `L17` and `L21`. Every defect was repaired in place so that all 10 results are now `EXACT`.

| Result | First Lean root | Verdict (before repair) | Root cause & repair applied |
|---|---|---|---|
| `res:P8.S5.R03.L10` | `Formalism.L2.SG.Pf.LocOrbSumPf.localOrbitSum_holds` | **WRONG** | Governed by `(N9)` which had (N9-1) wrong double-coset group (`N^+(R_v)` block-vanishing instead of full `TieN.IntUp` = $U^+(R_v)$) and (N9-2) double corner shift (`mat(y_v)` already shifted instead of unshifted `modMat` = $W^0_v(y)$). Repaired `(N9)` (and `L10` proof). |
| `res:P8.S5.R03.L14` | `Formalism.L2.SG.Pf.PCount.normRepExists_ctx` | **EXACT** | Matches `CtxP -> NormRepExists`, `eligRel_holds`, `normRepElig_of`. |
| `res:P8.S5.R03.L15` | `Formalism.L2.SG.Pf.Coef.PhaseProd` | **WRONG** | Part (i) exact; part (ii) governed by `(N10)` which had (N10-1) wrong order of $S_\pm$ ("local normalisation of $ZS_\pm$" instead of `ZZP(p, Z) * sgnP p` = $Z_v S_\pm$, false at split places where `ZZplusOf` transposes the second factor) plus `(N9)` errors. Repaired `(N9)` and `(N10)`. |
| `res:P8.S5.R03.L16` | `Formalism.L2.SG.LsDatumB.CoefProd` | **WRONG** | Governed by `(N9)` and `(N10)` via $O_v(\gamma)$, $\mathrm{vol}_v$, and $\mathsf h_v$ (otherwise matches `VolProd`, `CoefProd`, and finiteness of `orbT`). Repaired `(N9)` and `(N10)`. |
| `res:P8.S5.R03.L17` | `Formalism.L2.SG.Pf.PCountEx.exist_holds` | **WRONG** | Statement explicitly wrote $Y_v=\ell_v\,\mathrm{mat}(y_v)\,\upsilon_v$ (shifted instead of unshifted $W^0_v(y)$ = `modMat`, making $O_v(Z)=O_v$ literally false whenever `cornerSh ≠ 0`), explicitly wrote $N^-(R_v)\times N^+(R_v)$ from `(N9)`, inherited `(N10)`'s $S_\pm$ bug, omitted explicit "$y_v$ is defined", and used "restricted tuple at $y$" before its line-588 definition. Repaired `(N9)`, `(N10)`, and `L17` statement/proof. |
| `res:P8.S5.R03.L18` | `Formalism.L2.SG.Pf.FCount.FibSum` | **WRONG** | Governed by `(N9)` and `(N10)`: wrong block-vanishing $N^+(R_v)$ made clause (i) literally false whenever $y_v$ has a block of size $\ge 2$ (the move $ZS_\pm=A(Z_\gamma S_\pm)B$ has $B\in U^+(R_v)$ not necessarily vanishing inside diagonal blocks); wrong $S_\pm$ order at split places. Repaired `(N9)` and `(N10)`. |
| `res:P8.S5.R03.L19` | `Formalism.L2.SG.Pf.FCount.DensTh` | **EXACT** | Uses `(N7)` and $\mathrm{cl}_v(y,Z)$ (`thZ`, no $S_\pm$); matches `GaPlusTh` + `DensTh`. |
| `res:P8.S5.R03.L20` | `Formalism.L2.SG.LsDatumB.FiberCount` | **WRONG** | Governed by `(N9)` and `(N10)` via $O_v(\gamma'')$ and $\mathsf e_v$, and used "restricted tuple at $y$" before its line-588 definition. Repaired `(N9)` and `(N10)`. |
| `res:P8.S5.R03.L21` | `Formalism.L2.SG.Pf.partnerCount_holds` | **WRONG** | Governed by `(N11)` (omitted mandatory clauses of `Loc.HermSp.IsTerm`/`IsGeneric`: $T,T'\in\cO_{F_v}\setminus\{0\}$, $\det\widehat Z\in E_v^\times$, all split-place conditions $T,T'\in\cO_{F_v}^\times$, $T\equiv T'\bmod(\varpi^\circ_v)^2$, admissibility $\mathbf f'_{\mathsf b}-\mathbf f_{\mathsf b}\in\varpi^\circ_v\Lambda$, split span-family `MMfam`, and left `ZZplusOf` = $P_1,P_2$ undefined), plus inherited `(N9)`/`(N10)` errors and forward-undefined "restricted tuple at $y$". Repaired `(N9)`, `(N10)`, `(N11)`, and `L21` statement/proof. |
| `res:P8.S5.R03.L6` | `Formalism.L2.SG.Pf.Coef.rowsDatumP_of_deep` | **EXACT** | Printed statement uses only `(N2)`–`(N8)`, matching `RowsDatumP` + `EligFinite` unconditionally (proof references `(N9)`–`(N10)` and stays modulo `(P1)` and `(P2)` in `res:P8.S5.R03.Ledger`). |

### Verbatim Lean Evidence for `WRONG` Verdicts

#### Defect (N9-1) & (N9-2): Double-coset group (`TieN.IntUp` = full upper unitriangular) and unshifted `modMat` vs shifted `mat(y_v)`

```lean
[def] Formalism.L2.SG.LsDatumB.kkOrb  (Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/RankPointCounts/LsDatumBDefs.lean:20-22, dom=1)
    20| def kkOrb (p : PlF D) (Y : MatP D p) : Set (MatP D p) :=
    21|   {Y' | ∃ l ρ : MatP D p, Formalism.MainNotions.S.TieN.IntLow (M p) l ∧ Formalism.MainNotions.S.TieN.IntUp (M p) ρ ∧ Y' = l * Y * ρ}

[def] Formalism.MainNotions.S.TieN.IntUp  (Formalism/SharpRestriction/CuspSpanNormBounds/FrameFixingOrbitRelation.lean:91-94, dom=1)
    91| def IntUp {F E : Type} [Field F] [ValuativeRel F] [TopologicalSpace F] [CommRing E] [Algebra F E] [TopologicalSpace E]
    92|     [MeasurableSpace E] (Mp : Loc.Model F E) {n : ℕ} (ρ : Matrix (Fin n) (Fin n) E) : Prop :=
    93|   (∀ a, ρ a a = 1) ∧ (∀ a b, b < a → ρ a b = 0) ∧ ∀ a b, ρ a b ∈ Mp.R

[def] Formalism.L2.SG.LsDatumB.InOrbP  (Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/RankPointCounts/LsDatumBDefs.lean:25-29, dom=1)
    25| def InOrbP (p : PlF D) (w : Point D.host.E (D.R.rS + 1)) (Y : MatP D p) : Prop :=
    26|   ∃ w₀, modPt δ T T' p w = some w₀ ∧
    27|     ∃ xy : (Loc.IL (D.R.rS + 1) → (D.s.atP p).Ep) × (Loc.IN w₀ → (D.s.atP p).Ep),
    28|       Y = Loc.uLow xy.1 * modMat δ T T' p w * Loc.uUp w₀ xy.2

[def] Formalism.L2.SG.LsDatumB.thL  (Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/RankPointCounts/LsDatumBDefs.lean:47-50, dom=1)
    47| def thL (p : PlF D) (w : Point D.host.E (D.R.rS + 1)) (Y : MatP D p) : Option ((M p).Cls D.R.rS) :=
    48|   clsOf (M p) (Y + Matrix.of fun a b =>
    49|     if a = Fin.last D.R.rS ∧ b = Fin.last D.R.rS then cornerSh δ T T' p w else 0)

[def] Formalism.L2.SG.LsDatumB.x0L  (Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/RankPointCounts/LsDatumBDefs.lean:86-87, dom=1)
    86| def x0L (p : PlF D) (w : Point D.host.E (D.R.rS + 1)) : Set (MatP D p) := kkOrb M p (modMat δ T T' p w)
```

#### Defect (N10-1): Order of `ZZP` and right-multiplication by `sgnP` (wrong at split places)

```lean
[def] Formalism.L2.SG.Pf.PCount.tupZ  (Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/RankPointCounts/PartnerCount.lean:28-30, dom=1)
    28| def tupZ (u u' : D.what₂.Word) (Z : PairVal.MatR D) (p : PlF D) : Set (MatP D p) :=
    29|   kkOrb M p (CntLocal.ZZP (M := M) δ u u' p Z * LsDatumB.sgnP p)

[def] Formalism.L2.SG.CntLocal.ZZP  (Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/CntLocal.lean:94-98, dom=1)
    94| def ZZP (δ : ∀ p : PlF D, (D.s.atP p).Fp) (u u' : D.what₂.Word) (p : PlF D) (Z : MatZ D) :
    95|     Matrix (Fin (D.R.rS + 1)) (Fin (D.R.rS + 1)) (D.s.atP p).Ep :=
    96|   Loc.HermSp.ZZplusOf (M p) (ZhatLoc M δ p Z) (((D.mem u).A.T : ℕ) : (D.s.atP p).Fp)
    97|     (((D.mem u').A.T : ℕ) : (D.s.atP p).Fp)

[def] Formalism.MainNotions.S.Loc.HermSp.ZZplusOf  (Formalism/SharpRestriction/CuspSpanNormBounds/LinQRawRange.lean:122-129, dom=1)
   122| def ZZplusOf (M : Model F E) {r : ℕ} (Zh : Matrix (Fin (r + 1)) (Fin (r + 1)) E) (T T' : F) :
   123|     Matrix (Fin (r + 1)) (Fin (r + 1)) E :=
   124|   match M.split with
   125|   | none => Zh
   126|   | some g => Matrix.of fun a b =>
   127|       g.e.symm ((g.e (Zh a b)).1 / (g.q : F), -((g.e (Zh b a)).2 / (g.q : F))) -
   128|       (if a = Fin.last r ∧ b = Fin.last r then g.e.symm (-T / (g.q : F), T' / (g.q : F)) else 0)
```

Because `ZZplusOf` transposes `(a, b) ↦ (b, a)` in the second component at split places, `ZZP(p, Z * sgnP) ≠ ZZP(p, Z) * sgnP` (the second component picks up $(-1)^{r_S-a}$ instead of $(-1)^{r_S-b}$).

#### Defect (N11): Missing clauses of `Loc.HermSp.IsTerm` / `IsGeneric` / `MMfam` / `ZZplusOf`

```lean
Formalism/SharpRestriction/CuspSpanNormBounds/LinQRawRange.lean:
    50| def IsFrame (abelian₂ : Submodule M.L.O V) (r : ℕ) (f : Fin (r + 1) → V) (T : F) : Prop :=
    51|   H.Prim abelian₂ f ∧ (∀ a b : Fin (r + 1), (a ≠ Fin.last r ∨ b ≠ Fin.last r) → H.h (f a) (f b) = 0) ∧
    52|     H.h (f (Fin.last r)) (f (Fin.last r)) = - algebraMap F E T ∧ T ∈ 𝒪[F] ∧ T ≠ 0
   105| def Admissible (g : SplitG M.L) {r : ℕ} (t : Term V M r) : Prop :=
   106|   ∀ b, t.f' b - t.f b ∈ H.smulLat (algebraMap F E (g.q : F)) t.abelian₂
   108| def MMfam (_H : HermSp M V) {r : ℕ} (t : Term V M r) : Fin (r + 1) ⊕ Fin (r + 1) → V :=
   109|   match M.split with
   110|   | none => Sum.elim t.f t.f'
   111|   | some g => Sum.elim t.f (fun a => algebraMap F E ((g.q : F)⁻¹) • (t.f' a - t.f a))
   113| def IsTerm {r : ℕ} (t : Term V M r) : Prop :=
   114|   H.IsSelfDual t.abelian₂ ∧ H.IsFrame t.abelian₂ r t.f t.T ∧ H.IsFrame t.abelian₂ r t.f' t.T' ∧
   115|     IsUnit (H.Dl t.f t.f' (r + 1)) ∧ H.Gdet t.f t.f' t.T t.T' ≠ 0 ∧
   116|     ∀ g, M.split = some g →
   117|       (∃ u v : 𝒪[F], (u : F) * t.T = 1 ∧ (v : F) * t.T' = 1) ∧
   118|       (∃ c : 𝒪[F], t.T - t.T' = (g.q : F) ^ 2 * c) ∧ H.Admissible g t
   120| def IsGeneric {r : ℕ} (t : Term V M r) : Prop := H.IsTerm t ∧ H.Prim t.abelian₂ (H.MMfam t)
```

---

## PROOF REVIEW

Counts below are **BEFORE** referee repair: **5 blockers, 6 majors, 2 minors**. All 13 findings were repaired directly in `P8_S5_a.tex`; **`needs_proof_repair = []`**.

### Blockers (5 — all repaired)

1. **`(N9)` / `L10`, `L15`–`L18`, `L20`–`L21`**: Wrong double-coset group (`N^+(R_v)` block-vanishing instead of full `TieN.IntUp` = $U^+(R_v)$) and shifted/unshifted matrix conflation (`mat(y_v)` vs `modMat` = $W^0_v(y)$). **Fix**: Rewrote `(N9)` introducing $U^\mp(R_v)$, $N^-(E_v), N^+_{y_v}(E_v)$, unshifted $W^0_v(y)$, shifted $\mathrm{mat}(y_v)=W^0_v(y)+\mathrm{shift}_v(y)$, base double coset $O^0_v(y)$, restricted tuples at $y$, and integral orbit double cosets; updated `L10` proof (including `LocOrbCut.local_phase_orbit_eq`) and all downstream proofs.
2. **`(N10)` / `L15`–`L18`, `L20`–`L21`**: Wrong order of $S_\pm$ ("local normalisation of $ZS_\pm$" instead of `ZZP(p, Z) * sgnP p` = $Z_v S_\pm$), also repeated in proofs of `L16`(ii), `L17`, and `L21` Step 4. **Fix**: Explicitly defined $Z_v$ (`CntLocal.ZZP`) and $O_v(Z)=U^-(R_v)(Z_vS_\pm)U^+(R_v)$ in `(N10)`, updated `L16`(ii), `L17`, `L18`, and `L21` Step 4 (citing `PCount.zzplus_locF'`).
3. **`(N11)` / `L21`**: Incomplete definition of local terms / generic local terms and missing definition of $P_1, P_2 = \mathrm{ZZplusOf}$. **Fix**: Completed `(N11)` with all clauses of `Loc.HermSp.IsFrame`, `Admissible`, `MMfam`, `IsTerm`, `IsGeneric`, and `ZZplusOf`, and updated `L21` statement and Step 1.
4. **`L16` Step 3 (line 406 of closer's file)**: 180-degree inversion of $\ker(\pi)$ in `CountAt.blockRetr_holds` — closer claimed $\ker(\pi)$ "consists of the pairs whose lower factor is block-diagonal in the blocks of $y_v$", whereas Lean defines `Va` as lower unitriangular matrices vanishing strictly below the diagonal *inside* each diagonal block (identity diagonal blocks), and ambient groups `UP`/`KU` are $U^-(E_v)\times U^+(E_v)^{\rm op}$ and $U^-(R_v)\times U^+(R_v)^{\rm op}$:
   ```lean
   [def] Formalism.L2.SG.Pf.CountAt.BlockRetr  (Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/RankPointCounts/BlockRetr.lean:50-54, dom=1)
       50| def BlockRetr (a : Loc.Pt (D.s.atP p).Ep (D.R.rS + 1)) : Prop :=
       51|   ∃ π : UP p →* UP p,
       52|     CountAb.Data (a.mat) (MulAction.stabilizer (UP p) a.mat) π.ker (KU M p) π ∧
       53|     ∀ x : UP p, π x = 1 ↔ ((x : GG p).1 : GLp p).val ∈ Va p a

   [def] Formalism.L2.SG.Pf.CountAt.Va  (Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/RankPointCounts/BlockRetr.lean:47-49, dom=1)
       47| def Va (a : Loc.Pt (D.s.atP p).Ep (D.R.rS + 1)) : Set (MP p) :=
       48|   {v | IsLoUni v ∧ ∀ i j : Fin (D.R.rS + 1), i ≠ j → Loc.sameBlock a.blocks i j = true → v i j = 0}
   ```
   **Fix**: Corrected $\ker(\pi)$ to pairs whose lower factor has identity diagonal blocks in the block decomposition of $y_v$, and corrected $U_v, K_v$ to $U^-(E_v)\times U^+(E_v)^{\rm op}$ and $U^-(R_v)\times U^+(R_v)^{\rm op}$ in `L16` Steps 2–3.
5. **`L14`(ii) (line 319 of closer's file)**: Disguised one-sentence `\LeanRef` over a real 19-declaration argument (`FinXP.atPtRelevant_holds` -> `relevant_of_cell` -> `matRel_of_cell`, `AtPtRel.lean:60-385`):
   ```lean
   [theorem] Formalism.L2.SG.Pf.FinXP.atPtRelevant_holds  (Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/RootLatticeThresholds/AtPtRel.lean:381-385, dom=19)
      381| theorem atPtRelevant_holds : AtPtRelevantAll := by
      382|   intro D u u' F0 what₂ t w h
      383|   obtain ⟨F', hrep, -, hcell⟩ := h
      384|   exact ⟨F', hrep, relevant_of_cell D.host.F (tie_trace D.sp.cm) _ _ w hcell⟩
   ```
   **Fix**: Wrote out the full 4-sentence proof (skew-hermitian Lie identity $A^*\widehat Z+\widehat ZB=0$, conjugation by $L^{-1}$ and $S_\pm U S_\pm$ to $\mathrm{mat}(y)S_\pm$, entrywise block-antidiagonal matching giving $\operatorname{tr}_1(A)=\overline{\operatorname{tr}_1(B)}$, citing `FinXP.matRel_of_cell`, `FinXP.relevant_of_cell`, `FinXP.atPtRelevant_holds`).

### Majors (6 — all repaired)

1. **`L10` proof ($\mathsf c=\varnothing$, line 238 of closer's file)**: Cited "(a) below" for finite support of $\mathsf g_v(y,\varnothing;\cdot)$, although (a) assumed fixed $\mathsf c\in\mathrm{Cl}_v(r_S)$. **Fix**: Observed directly that when $y_v$ is defined, every integral $Y=\ell W^0_v(y)\upsilon$ satisfies $\det(Y+\mathrm{shift}_v(y))=\det\mathrm{mat}(y_v)\in E_v^\times$, so $\mathrm{cl}_v(O)\ne\varnothing$ and $\mathsf f_v(y,\varnothing;\cdot)=\mathsf g_v(y,\varnothing;\cdot)=0$ identically.
2. **`L15` proof (lines 341, 351, 357 of closer's file)**: (a) Split-place corner signs were inverted in line 357 ("adds $-\Tu u/\varpi^\circ_v$" instead of $+\Tu u/\varpi^\circ_v$; "adds $\Tu{u'}/\varpi^\circ_v$" instead of subtracting $\Tu{u'}/\varpi^\circ_v$), omitted the middle scalar $-(\varpi^\circ_v)^{-1}$, and omitted the sign flips $\operatorname{tr}_{-1}(S_\pm U^{\rm T}S_\pm)=-\operatorname{tr}_1(U)$, $\operatorname{tr}_1(S_\pm L^{\rm T}S_\pm)=-\operatorname{tr}_{-1}(L)$ combined by $\psi_{R,v}(x_1,x_2)=\psi_{F_v}((x_1-x_2)/\varpi^\circ_v)$:
   ```lean
   Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/RankPointCounts/CoefPhaseG.lean:
      189|   have hY1 : (CntLocal.ZZP (M := M) δ u u' p (ZhatL (lf D F0) F') * sgnP p).map (p1 sg.e) =
      190|       (Matrix.diagonal (cf Zd p) * L.map φ1 * Matrix.diagonal (cfi Zd p)) *
      191|         ((sg.q : (D.s.atP p).Fp)⁻¹ • (Matrix.diagonal (cf Zd p) * (ptMat w).map φ1 * Matrix.diagonal (cf Zd p))) *
      192|         (Matrix.diagonal (cfi Zd p) * U.map φ1 * Matrix.diagonal (cf Zd p)) -
      193|       (-(((D.mem u).A.T : ℕ) : (D.s.atP p).Fp) / (sg.q : (D.s.atP p).Fp)) • Ecorner D.R.rS := by
      205|   have hY2 : (CntLocal.ZZP (M := M) δ u u' p (ZhatL (lf D F0) F') * sgnP p).map (p2 sg.e) =
      206|       (Matrix.diagonal (cf Zd p) * (Sg (D.s.atP p).Fp D.R.rS * (U.map φ2).transpose * Sg (D.s.atP p).Fp D.R.rS) *
      207|           Matrix.diagonal (cfi Zd p)) *
      208|         ((-(sg.q : (D.s.atP p).Fp)⁻¹) • (Matrix.diagonal (cf Zd p) *
      209|           (Sg (D.s.atP p).Fp D.R.rS * (ptMat w).map φ2 * Sg (D.s.atP p).Fp D.R.rS) * Matrix.diagonal (cf Zd p))) *
      210|         (Matrix.diagonal (cfi Zd p) * (Sg (D.s.atP p).Fp D.R.rS * (L.map φ2).transpose * Sg (D.s.atP p).Fp D.R.rS) *
      211|           Matrix.diagonal (cf Zd p)) -
      212|       ((((D.mem u').A.T : ℕ) : (D.s.atP p).Fp) / (sg.q : (D.s.atP p).Fp)) • Ecorner D.R.rS := by
   ```
   (b) Line 341 misidentified $\mathfrak d$ as the different of $E/\Q$ rather than $\mathfrak d_F\cO_E$ (`PI.NRCW.trace_int_of_mul_dd`, `TraceIntOfMulDd.lean:24-35`). (c) Line 351 needed `Coef.local_class_holds` + `phase_class_holds` with $W^0_v(y)$. **Fix**: Corrected all three in `L15`.
3. **`L16` Step 1 (line 389 of closer's file)**: Wrongly cited `res:P8.S5.R03.L9` for finiteness of $N_0(F_0,\Lambda_\gamma)$-orbits on $\mathcal E_{Z_\gamma}(\Lambda_\gamma)$ (`ZsVolFin.finR`); `L9` quotients by the larger double-coset group $N_\Lambda(F_0)\times N_\Lambda(F')$.
   ```lean
   [theorem] Formalism.L2.SG.Pf.ZsVolFin.finR  (Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/RankPointCounts/ZsVolFin.lean:72-89, dom=4)
       72| theorem finR (D : Formalism.BasicNotions.D7) (u u' : D.what₂.Word) (F0 : FlagG (VS D) D.R.rS (Tn u))
       73|     (what₂ : Finset (Submodule (𝓞 D.host.E) (VS D).V)) (hR : IsRowReps D F0 what₂) (Z : MatZ D)
       74|     (Λ : Submodule (𝓞 D.host.E) (VS D).V) (hΛ : Λ ∈ what₂) : cntE (Tn u') F0 Λ Z ≠ ⊤ := by
       75|   obtain ⟨F1, he1, hz1⟩ := Formalism.MainNotions.S.Inh.tie_flagG_nonempty D u
       76|   have hT : Tn u ≠ 0 := by exact_mod_cast (Formalism.MainNotions.BridgeLemma.tie_Tu_pos D u).ne'
       77|   obtain ⟨β, hβ, hβe, hβz⟩ := Formalism.L2.SG.Pf.WittFlags.flag_witt hT rfl F0 F1
   ```
   **Fix**: Wrote the actual Witt-transport + two-stage Eichler reduction proof (`res:A.4.38`, `res:A.3.13`(c), `res:A.3.11`, `WittFlags.flag_witt`, `Cnt.counting_iso_inverse`, `orbit_count_first_stage`, `orbit_count_second_stage`, `finite_level_index`, `ZsVolFin.finR`), and cross-referenced it in `L18`(iv).
4. **`L20` Case 2 (line 504 of closer's file)**: Wrongly cited `res:P8.S5.R03.L18`(i) for "$O(\gamma'')=O(Z)\implies \theta_{v_0}(\gamma'')=\mathrm{cl}_{v_0}(y,Z)$"; `L18`(i) goes in the opposite direction and does not mention $\theta_v$.
   ```lean
   [theorem] Formalism.L2.SG.Pf.FCount.thL_inv  (Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/RankPointCounts/FiberCountTh.lean:208-209, dom=12)
      208| theorem thL_inv (T T' : ℕ) (p : PlF D) (w : Point D.host.E (D.R.rS + 1)) (Y Y' : MatP D p)
      209|     (h : Y ∈ kkOrb M p (Y' * sgnP p)) : thL M δ T T' p w Y = thL M δ T T' p w Y'
   ```
   **Fix**: Replaced with the invariance argument for `thL` under $U^-(R_{v_0})\times U^+(R_{v_0})$ and $S_\pm$ (`FCount.thL_inv`, `FCount.theta_of_tuple`, `FCount.theta_of_class`).
5. **`L21` Step 3 (line 544 of closer's file)**: Missing $+\mathsf n_{\rm sh}$ in both Schur-complement equations ($\mathsf u=\mathsf d_i-\alpha_i^{\rm T}Y_i^{-1}\beta_i=\mathsf s+\mathsf n_{\rm sh}$ and $\alpha_i^\#(\bar\beta_i)+\mathsf u\equiv\mathsf d_i\equiv0\bmod R_v$, where $\mathsf d_i$ is the corner entry of unshifted $P_i$, not shifted $Z_i=P_i+\mathsf n_{\rm sh}\mathbf e_{r_S}\mathbf e_{r_S}^{\rm T}$):
   ```lean
   Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/RankPointCounts/PcBridgeB.lean:
      386|     (hZm : Zm = P + n • (Formalism.L2.SG.Pf.AtPt.Ecorner m : Matrix (Fin (m + 1)) (Fin (m + 1)) E)) (hZu : IsUnit Zm.det) (hYu : IsUnit (hd Zm).det) :
      387|     Zm (Fin.last m) (Fin.last m) - lr Zm ⬝ᵥ ((hd Zm)⁻¹ *ᵥ lc Zm) = s + n := by
   ```
   **Fix**: Added $+\mathsf n_{\rm sh}$ to both equations in `L21` Step 3.
6. **Forward-undefined term "restricted tuple at $y$"**: Used in `L17`, `L20`, `L21` statements before its definition on line 588 (`L6` proof). **Fix**: Moved definition into `(N9)` and cross-referenced `(N9)` in `L6`.

### Minors (2 — all repaired)

1. **`L11` and `L13` proofs**: Synced unshifted $W^0_v(y)$ vs shifted $\mathrm{mat}(y_v)$ and $U^\mp(R_v)$ vs $N^-(R_v), N^+_{y_v}(R_v)$ in the proofs of `L11` and `L13` (statements untouched) for section-wide consistency with repaired `(N9)`.
2. **`L17` statement**: Made explicit that the local reduction $y_v$ is defined at every place $v$ (matching `InOrbP`'s `∃ w₀, modPt = some w₀ ∧ ...`).

---

## LEDGER REMARKS

- **`res:P8.S5.R03.Ledger`** remains (`ledger_remarks_after = 1`), recording the only two genuinely deep sub-theorems still open in `P8_S5_a.tex`:
  1. **(P1) Global patching of partner frames** (`PCount.FrGlob`): `Formalism.L2.SG.Pf.FrameGlobalPatching.frGlob_of_fstar` (`FStar.fStarC_of_int`, 596; `FStar.betaInt_holds`, 74; ~690 declarations in namespace `FrameGlobalPatching`).
  2. **(P2) Local partner lattice count** (`Formalism.MainNotions.ThinScalesBound.T2` / `FamilyLocalModel`): `Formalism.L2.SG.LsDatumA.integralClosureRank_and_residueTrdegLe` (1,296 dominated declarations, feeding `PCount.partnerCount_holds_all`, 1,419).
- Every `\texttt` declaration name and all 20 dominated declaration counts (`596, 74, 92, 55, 40, 147, 9, 29, 9, 30, 18, 1296, 1419, 503, 202, 21, 139, 168, 54, 51`) in `res:P8.S5.R03.Ledger` were mechanically verified exact against `decls.sqlite`. No hidden or disguisable proofs remain in `P8_S5_a.tex`.

---

## CHANGED OR ADDED RESULTS

All numbered results added or modified in Pass 3 (by closer and/or referee):
- Added in Pass 3: `res:P8.S5.R03.L14`, `res:P8.S5.R03.L15`, `res:P8.S5.R03.L16`, `res:P8.S5.R03.L17`, `res:P8.S5.R03.L18`, `res:P8.S5.R03.L19`, `res:P8.S5.R03.L20`, `res:P8.S5.R03.L21`.
- Proof/notation updated in Pass 3: `res:P8.S5.R03.L10`, `res:P8.S5.R03.L6` (plus minor proof notation sync in `res:P8.S5.R03.L11`, `res:P8.S5.R03.L13`), and notation paragraphs `(N9)`, `(N10)`, `(N11)`.

---

## CHANGED BY THE REFEREE

- **Statements directly edited by the referee**: `res:P8.S5.R03.L17`, `res:P8.S5.R03.L21`.
- **Governing notation definitions repaired by the referee**: `(N9)`, `(N10)`, `(N11)` — repairing the mathematical meaning of all 7 previously `WRONG` statements (`res:P8.S5.R03.L10`, `res:P8.S5.R03.L15`, `res:P8.S5.R03.L16`, `res:P8.S5.R03.L17`, `res:P8.S5.R03.L18`, `res:P8.S5.R03.L20`, `res:P8.S5.R03.L21`).
- **Proofs repaired/synced by the referee**: `res:P8.S5.R03.L10`, `res:P8.S5.R03.L11` (minor notation sync), `res:P8.S5.R03.L13` (minor notation sync), `res:P8.S5.R03.L14`(ii), `res:P8.S5.R03.L15`, `res:P8.S5.R03.L16`, `res:P8.S5.R03.L17`, `res:P8.S5.R03.L18`, `res:P8.S5.R03.L20`, `res:P8.S5.R03.L21`, `res:P8.S5.R03.L6` (cross-reference cleanup).

---

## REQUESTS TO OTHER FILES

none
