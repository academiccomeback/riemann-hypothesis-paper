# Pass 3 Referee Report: `P6_S7_c` (2026-12-06)

Independent blind-unfolding referee audit of Pass 3 on `paper/tex/sections/P6_S7_c.tex`.
Blind notes recorded BEFORE reading `P6_S7_c.closure.md`, Pass 3 `P6_S7_c.evidence.md`, or printed statements of `P6_S7_c.tex`: `paper/tex/build/scratch_ref3_P6_S7_c/blind_lean_notes.md`.
Diff integrity check (`diff_changed_labels.py P6_S7_c`): 0 deleted non-Ledger labels, 0 lost `\Origin`/`\Lean` lines, 1 deleted Ledger remark (`res:P6.S7.R18.Ledger`), 15 added labels (`res:P6.S7.R18.L19`--`L33`), 3 diff-changed labels (`res:P6.S7.R18.L6`, `L7`, `L9`, where `L7` and `L9` were omitted from `closure.md`), plus 1 reported-only label (`res:P6.S7.R18`).
Final build (`build_section.py ... --name P6_S7_c_g`): **OK, 57 pages**, 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character` lines, 0 TeX `!` errors, 0 non-ASCII characters, 100% CRLF preserved, 0 missing `\Lean`/`\LeanRef` names in the Lean DB, 0 local undefined `\cref` labels.

---

## STATEMENT AUDIT

Verdicts describe the closer's printed text **BEFORE** referee repair (19 results audited: **11 EXACT, 1 DEVIATION, 7 WRONG, 0 NOT CHECKED**). All 8 non-EXACT statements were repaired in `P6_S7_c.tex`.

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| `res:P6.S7.R18.L19` | `GlobalTheory.FlatLawsDuality.flatLaws_all` | **WRONG** (blocker) | (1) Used six undefined Lean-dot maps `d_B.\mathrm{ext}_X, d_B.\mathrm{ext}_Y, d_B.\mathrm{ext}_0, d_J.\mathrm{inc}_X, d_J.\mathrm{inc}_{\mathrm{adj}}, d_J.\mathrm{inc}_0$; (2) defined $U_\rho$-invariance in `(a)(ii)` (and by reference `(b)`) using the $\A_F$-valued symplectic form $\langle\mathrm{ext}_X(e_W u),\mathrm{ext}_Y(a)\rangle$ instead of Lean's $\A_E$-valued trace `UInv` (`pairS W (x * u) a = pairS W x a`), strengthening `L19` while weakening `L22` which takes `L19(b)` as a hypothesis. | Defined $\mathrm{ext}_X^d,\mathrm{ext}_Y^d,\mathrm{ext}_0^d,\mathrm{inc}_X^d,\mathrm{inc}_0^d,\mathrm{inc}_{\mathrm{adj}}^d$ explicitly in the Setting; replaced all Lean-dot maps; fixed `(a)(ii)` and `(b)` to $\mathrm{Tr}(a^* G_{W_J} e_W u)=\mathrm{Tr}(a^* G_{W_J} e_W)$ in $\A_E$. |
| `res:P6.S7.R18.L20` | `GlobalTheory.T.lastRowLatticesGoodPosition_large_depth` | **WRONG** (blocker) | `(c)(iv)` invoked undefined map $\kappa_{\mathrm{last}}$ with no definition anywhere prior to `L20`. | Defined $\kappa_\tau(w)=-\xi_0^{-1}G_S^{-1}(\tau w)^*G_L$ in the Setting and wrote $\kappa_{\mathrm{last}}=\kappa_{(-\xi_0)}\colon\mathrm W(V^{\mathrm{top}}_{j+1},L_{\mathrm{top}})\to\mathrm W(L_-,V^{\mathrm{top}}_{j+1})$ explicitly in `(c)(iv)`. |
| `res:P6.S7.R18.L21` | `GlobalTheory.T.besselToJacobiFirstStepFlatMapSupport_all` | **EXACT** | Statement matched `FinPl.SuppFirst` (all clauses, hypotheses, and self-duality of $L_W$). | Statement unchanged (proof notation synced). |
| `res:P6.S7.R18.L22` | `GlobalTheory.T.jacobiToBesselFlatMapSupport_proof` | **WRONG** (blocker) | (1) Used undefined Lean-dot `d_J.\mathrm{ext}_X`; (2) inherited `L19(b)`'s over-strong `symplO`-based hypothesis on $\mathfrak F$, making `L22` strictly weaker than `FinPl.SupportShift`; (3) wrote $a\zeta_B$ instead of $a\,i_{L_B}\zeta_B$ (`vecB B.o B.ζ`) in $V_{B,0}$. | Replaced with $\mathrm{ext}_X^{d_J}$ and $a\,i_{L_B}\zeta_B$ (introducing $o_B$ and $i_{L_B}$); repairing `L19` restored `L22` to full strength matching `SupportShift`. |
| `res:P6.S7.R18.L6` | `GlobalTheory.T.singleCosetOffTwistPlaces_largeDepth` | **EXACT** | Statement unchanged from Pass 2 (`\Lean` line extended); matches `RowVal.OffAt`. | None. |
| `res:P6.S7.R18.L23` | `GlobalTheory.FunObj.DiagLattice.exists_symR_diag` | **EXACT** | Exact match of `(A)` (`(c+1)/2`), `(B)` (`c/2`, multiplicative valuation bound), and conclusion $H=r\,\mathrm{diag}(1_n,d)\,w$. | None. |
| `res:P6.S7.R18.L24` | `GlobalTheory.FunObj.OneCosetProof.oneCoset_of_isTensor` | **DEVIATION** (major) | Added unused hypothesis "with uniformiser $\varpi\in k^\times$", whereas `oneCoset_of_isTensor` holds for arbitrary $\varpi\in k^\times$. | Removed "uniformiser" so $\varpi\in k^\times$ is arbitrary. |
| `res:P6.S7.R18.L7` | `GlobalTheory.T.rowTest_support_families_staircase_cosets` | **EXACT** | Statement unchanged from Pass 2 (`\Lean` line extended; omitted from `closure.md`); matches `RowVal.OneAt`. | None. |
| `res:P6.S7.R18.L25` | `GlobalTheory.T.flatMapPreservesVacuum_proof` | **WRONG** (blocker) | `(c)` used undefined Lean-dot map `d.\mathrm{ext}_0(w)`. | Replaced with defined $\mathrm{ext}_0^d(w)$ (proof notation synced). |
| `res:P6.S7.R18.L26` | `GlobalTheory.T.besselThetaContraction_extendByZero_vacuum_smooth` | **WRONG** (blocker) | Stated "$v_L$ a volume datum on $\mathrm W(B'.L,S)$" — transposed matrix space! Lean has `vL : VolM D B'.L.rank S.rank`, which is on `Mx D B'.L.rank S.rank = WO S B'.L` ($\mathrm W(S,L_{B'})$), NOT $\mathrm W(L_{B'},S)$. Also used Lean-dot `B'.L, B'.\zeta, B.o, B'.o`. | Fixed to $\mathrm W(S,L_{B'})$ and replaced Lean-dot tokens with $L_{B'},\zeta_{B'},o_B,o_{B'}$. |
| `res:P6.S7.R18.L27` | `GlobalTheory.T.lastSeeSawDatum_of_vacua_is_vacuum_both` | **WRONG** (blocker) | Used undefined objects $\mathrm{lastBi}_{o,o'',\tau}(\Xi,\Phi_2)$ and $\kappa_\tau$ in the statement (the formula for $\mathrm{lastBi}$ appeared only inside the proof; $\kappa_\tau$ had no formula anywhere). | Defined $\kappa_\tau$ in the Setting and wrote the explicit formula $\mathrm{lastBi}_{o,o'',\tau}(\Xi,\Phi_2)(u,w)=\Phi_2(w_1)\,\Xi(u\,p_A+\kappa_\tau(w_2)\,p_L)$ directly in the statement. |
| `res:P6.S7.R18.L28` | `GlobalTheory.T.unfoldedVacuaAreRealDatum_largeDepth` | **EXACT** | Exact match of `Big VacReal`. | None. |
| `res:P6.S7.R18.L29` | `GlobalTheory.T.flatMap_besselToFourierJacobi_localModel` | **EXACT** | Correctly proved unconditional stronger form `FlatBF D` discharging `FlatLaw`, `FlatLaws`, `OmLoc` via `Unf.Flat.flatLaw`, `L19`, `LocOm.omLoc` (explicitly justified in proof). | None (proof exposition enhanced). |
| `res:P6.S7.R18.L30` | `GlobalTheory.T.flatMap_fourierJacobiToBessel_localModel` | **EXACT** | Correctly proved unconditional stronger form `FlatFB D` discharging `FlatLaw`, `FlatLaws`, `OmLoc` (explicitly justified in proof). | None (proof exposition enhanced). |
| `res:P6.S7.R18.L31` | `GlobalTheory.FunObj.flatTensor_pureTensor_eq_prod_contr` | **EXACT** | Exact match of every factor, index, transpose, `lastMap`, `topLast`, and floor index. | None. |
| `res:P6.S7.R18.L32` | `GlobalTheory.T.exists_sign_flatDictionaryAtOnePlace_largeDepth` | **WRONG** (blocker) | (1) Bullet 3 used $\delta_j^{-1}h_j$ for every $j\le m$, invoking $\delta_m$, while the Setting defined the tilt $\delta_j$ ONLY for $j<m$; (2) used Lean-dot `\mathsf d_{\iota,j}.\mathrm{fn}(y_j)`. | Extended tilt definition in Setting to $0\le j\le m$ (so $\delta_m=1$, matching `RowVal.IsTilt`), clarified `(with \delta_m=1)` in bullet 3, and replaced `\mathsf d_{\iota,j}.\mathrm{fn}` with `\Phi_{\mathsf d_{\iota,j}}`. |
| `res:P6.S7.R18.L33` | `GlobalTheory.T.flat_dictionary_relative_base_vacua_large_depth` | **EXACT** | Exact match of `Big (∀ s, PlaceAt ch s → ConLin ch → LocAt ch s)`. | None. |
| `res:P6.S7.R18.L9` | `GlobalTheory.RowFlatAsm.flatAt_big` | **EXACT** | Statement unchanged from Pass 2 (`\Lean` line extended; omitted from `closure.md`); matches `Big (∃ s, FlatAt ch s)`. | None. |
| `res:P6.S7.R18` | `GlobalTheory.RowFlatAsm.flatAt_big` | **EXACT** | Statement and `\Lean` line unchanged (reported-only in `closure.md`); matches combined `FlatAt`, `RepAt`, `SuppOn`, `ValAt`. | None. |

### Verbatim Lean Evidence for Every `WRONG` and `DEVIATION` Statement

#### `res:P6.S7.R18.L19`, `L22`, `L25` — `UInv`, `pairS`, `extX/Y/0`, `incX/0/Adj`, `SupportShift`
```lean
[def] GlobalTheory.FinPl.UInv  (Development/AbelianVarietyTheory/Definitions/LatticeFrames/IsSumFrame.lean:110-111, dom=1)
   110| def UInv (W : HSp D) {ρ : ℕ} (x y : Mx D W.rank ρ) : Prop := ∀ u : UX D ρ, pairS W (x ⬝ u.1.1) y = pairS W x y

[def] GlobalTheory.MixModel.pairS  (Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/WittDecompSymplInclIsotropicInclAnisotropic.lean:25-26, dom=1)
    25| def pairS (T : HSp D) {ρ : ℕ} (x x' : Mx D T.rank ρ) : AE D := (adj x' ⬝ (gA T ⬝ x)).trace

[def] GlobalTheory.MixModel.HypDec.extX  (Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/WittDecompSymplInclIsotropicInclAnisotropic.lean:39-43, dom=1)
    39| def extX : Mx D T.rank ρ →+ WO S T where
    40|   toFun x := x ⬝ d.pX
    41|   map_zero' := Matrix.zero_mul _
    42|   map_add' _ _ := Matrix.add_mul _ _ _

[def] GlobalTheory.MixModel.HypDec.extY  (Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/WittDecompSymplInclIsotropicInclAnisotropic.lean:44-48, dom=1)
    44| def extY : Mx D T.rank ρ →+ WO S T where
    45|   toFun x := x ⬝ d.pY
    46|   map_zero' := Matrix.zero_mul _
    47|   map_add' _ _ := Matrix.add_mul _ _ _

[def] GlobalTheory.MixModel.HypDec.ext0  (Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/WittDecompSymplInclIsotropicInclAnisotropic.lean:49-53, dom=1)
    49| def ext0 : WO S₀ T →+ WO S T where
    50|   toFun w := w ⬝ d.p0
    51|   map_zero' := Matrix.zero_mul _
    52|   map_add' _ _ := Matrix.add_mul _ _ _

[def] GlobalTheory.MixModel.HypDec.incX  (Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/WittDecompSymplInclIsotropicInclAnisotropic.lean:183-187, outside-cone)
   183| def incX : Mx D ρ S.rank →+ WO S T where
   184|   toFun ξ := d.jX ⬝ ξ
   185|   map_zero' := Matrix.mul_zero _
   186|   map_add' _ _ := Matrix.mul_add _ _ _

[def] GlobalTheory.MixModel.HypDec.inc0  (Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/WittDecompSymplInclIsotropicInclAnisotropic.lean:193-197, outside-cone)
   193| def inc0 : WO S T₀ →+ WO S T where
   194|   toFun w := d.j0 ⬝ w
   195|   map_zero' := Matrix.mul_zero _
   196|   map_add' _ _ := Matrix.mul_add _ _ _

[def] GlobalTheory.MixModel.HypDec.incAdj  (Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/WittDecompSymplInclIsotropicInclAnisotropic.lean:198-202, outside-cone)
   198| def incAdj : Mx D S.rank ρ →+ WO S T where
   199|   toFun y := d.incY S (incA D (-D.host.xi0⁻¹) • (adj y ⬝ gA S))
   200|   map_zero' := by rw [adj_zero, Matrix.zero_mul, smul_zero, map_zero]
   201|   map_add' _ _ := by rw [adj_add, Matrix.add_mul, smul_add, map_add]

[def] GlobalTheory.FinPl.SupportShift  (Development/AbelianVarietyTheory/Definitions/LatticeFrames/ValueDoubleExact.lean:71-80, dom=1)
    71| def SupportShift (D : D7) : Prop :=
    72|   ∀ (ψ : AddChar (AF D.host.F) ℂ) (σ : ℕ) (J : JacLev D (σ + 1)) (B : BesLev D σ) (s : StepFB ψ J B) (LV : Lat J.W)
    73|     (LV₀ : Lat J.W₀) (LW : Lat B.V) (LW₀ : Lat B.V₀) (v : Pl D), AdaptFB ψ J B LV LV₀ LW LW₀ v → UnrAt s v →
    74|     ∀ 𝔉, IsFlatFB s (· = v) 𝔉 → ShiftLaw ψ J.d (xLast B.d (vecB B.o B.ζ)) (· = v) 𝔉 → ∀ f, Vac ψ J.W B.V LV LW (· = v) f →
    75|       Vac ψ J.W₀ B.V₀ LV₀ LW₀ (· = v) (𝔉 f) ∧
    76|       ∀ h ∈ grpAt B.V (· = v), 𝔉 (s.om (1, h) f) ≠ 0 →
    77|         ∃ n ∈ flagN B.d, n ∈ grpAt B.V (· = v) ∧ ∃ γ ∈ grpAt B.V₀ (· = v), ∃ κ, InK B.V LW (· = v) κ ∧
    78|           h = n * B.d.emb0 γ * κ ∧ ∀ a : AE D, a • ratV (vecB B.o B.ζ) ∈ latA B.V₀ LW₀ (· = v) →
    79|             mt B.V₀ γ⁻¹ *ᵥ (a • ratV (vecB B.o B.ζ)) ∈ latA B.V₀ LW₀ (· = v)
```

#### `res:P6.S7.R18.L20` & `L27` — `kap`, `ofAdj`, `lastTau`, `lastBi`, `resS`, `boxT`
```lean
[def] GlobalTheory.FinPl.kap  (Development/AbelianVarietyTheory/Definitions/LatticeFrames/CombAtSingleZero.lean:29-31, dom=1)
    29| def kap {L L'' : HSp D} (τ : Matrix (Fin L.rank) (Fin L''.rank) D.host.E) (S : HSp D) (w : WO S L'') : WO L S :=
    30|   GlobalTheory.IndefiniteRowSideFullHecke.SkewGramHalfModule.ofAdj L S ((rat τ : Mx D L.rank L''.rank) ⬝ w)

[def] GlobalTheory.IndefiniteRowSideFullHecke.SkewGramHalfModule.ofAdj  (Development/AbelianVarietyTheory/BlockTheory/TwistedDiscreteSeries/SkewGramHalfModule.lean:24-26, dom=1)
    24| def ofAdj (S T : HSp D) (z : Mx D S.rank T.rank) : WO S T :=
    25|   incA D (-D.host.xi0⁻¹) • (giA T ⬝ (adj z ⬝ gA S))

[def] GlobalTheory.RowChain.lastTau  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/TopOrthEmb.lean:40-41, dom=1)
    40| def lastTau : Matrix (Fin (GlobalTheory.SeeSaw.Model.nLine D).rank) (Fin (pLine D).rank) D.host.E := Matrix.of fun _ _ => -D.host.xi0

[def] GlobalTheory.FinPl.lastBi  (Development/AbelianVarietyTheory/Definitions/LatticeFrames/CombAtSingleZero.lean:32-35, dom=1)
    32| def lastBi {V₀ A L S X T L'' : HSp D} (o : OrthDec V₀ A L) (o'' : OrthDec X T L'')
    33|     (τ : Matrix (Fin L.rank) (Fin L''.rank) D.host.E) (Ξ : WO V₀ S → ℂ) (Φ₂ : WO S T → ℂ) : WO A S → WO S X → ℂ :=
    34|   fun u => o''.boxT S Φ₂ fun w => Ξ ((o.resS S).symm (u, kap τ S w))
```

#### `res:P6.S7.R18.L24` — no `IsUnif ϖ` hypothesis
```lean
[theorem] GlobalTheory.FunObj.OneCosetProof.oneCoset_of_isTensor  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/OneCosetOfIsTensor.lean:385-436, dom=24)
   385| theorem oneCoset_of_isTensor [ν.IsAddHaarMeasure] (hs : 1 ≤ G.s) {J : G.Level} (hψ : HasConductor ψ 1)
   386|     (hT : G.IsTensor ϖ e (oppositePath G.m) T) (hJ : ∀ j, 0 < j → j < G.m → J (G.m, j) = KO k _) :
   387|     OneCoset hs ψ ν J T ϖ e
```

#### `res:P6.S7.R18.L26` — `vL : VolM D B'.L.rank S.rank` = $\mathrm W(S, L_{B'})$
```lean
[theorem] GlobalTheory.T.besselThetaContraction_extendByZero_vacuum_smooth  (Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/BesselThetaContractionExtendByZeroVacuumSmoothStatement.lean:6-8, dom=1)
     6| theorem _root_.GlobalTheory.T.besselThetaContraction_extendByZero_vacuum_smooth : ∀ (D : D7) (ψ : AddChar (AF D.host.F) ℂ), IsStdChar D ψ (-1) → ∀ (ρ σ : ℕ) (B : BesLev D ρ) (B' : BesLev D σ) (l : Link B B'.L B'.ζ) (S : HSp D) (vL : VolM D B'.L.rank S.rank) (f₁ : WO B.V₀ S → ℂ) (f₂ : WO S B'.V₀ → ℂ), ...
```

#### `res:P6.S7.R18.L32` — `IsTilt` defined for all $j\le m$ (giving $\delta_m=1$)
```lean
[def] GlobalTheory.RowVal.IsTilt  (Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/IsRealFam.lean:137-144, dom=1)
   137| def IsTilt (j : ℕ) (g : GA D (G.V (.grid D.R.m j))) : Prop :=
   138|   g ∈ GQ _ ∧ (Even j → g = 1) ∧ ∀ σ (h₁ : j < D.R.m) (h₂ : D.R.m - 1 - j = 2 * σ),
   139|     HMul.hMul (mt _ g) ((rowJac G j h₁ σ h₂).i₀.map (incA D)) = (rowJac G j h₁ σ h₂).i₀.map (incA D) ∧ ...
```

---

## PROOF REVIEW

All 15 new proofs (`L19`--`L33`) and rewritten proofs (`L6`, `L7`, `L8`, `L9`, `R18`) were checked against the Lean proof bodies. None are disguised outlines: every key step is on the page, and all 141 new `\LeanRef` and 103 new `\Lean` declarations exist in the Lean DB. Three **major** mathematical errors and three **minor** exposition gaps were found and repaired:

1. **`res:P6.S7.R18.L20` (major — REPAIRED):**
   - *Issue:* (a) Line 528 wrote $I_j(p)\overline{I_j(c_j-1-p)}=\mathfrak a_E^{c_j-1-p-(c_j-1-p)}\bar{\mathfrak a}_E^{\,0}\cdot s_j(p)\overline{s_j(c_j-1-p)}$ instead of $\mathfrak a_E^{(c_j-p)-(c_j-p)}\bar{\mathfrak a}_E^{(p+1)-(p+1)}\cdot s_j(p)\overline{s_j(c_j-1-p)}$; (b) line 532 made the **false ideal claim** "$\kappa_{\mathrm{last}}$ multiplies the coordinate on $L_+$ by $-\xi_0^{-1}\cdot(-\xi_0)=1$ up to sign, and $\mathfrak a_E\subseteq\mathfrak a_E\bar{\mathfrak a}_E^{-1}=L_{-,m-2}$" (false for general fractional ideals $\mathfrak a_E$). In Lean (`LastSeesawLineMapKeepsLatticesLargeDepth.lean`), $\kappa_{(-\xi_0)}$ is conjugate-linear with factor $\overline{\xi_0^{-1}(-\xi_0)}=-1$ and uses the equality $\mathfrak a_E=\bar{\mathfrak a}_E\cdot(\mathfrak a_E\bar{\mathfrak a}_E^{-1})=\bar{\mathfrak a}_E\cdot L_{-,m-2}$ so that $-at=\sum b_\nu e_\nu$ ($b_\nu\in\bar{\mathfrak a}_E$, $e_\nu\in L_{-,m-2}$) conjugates to $\sum\bar b_\nu\bar e_\nu$ with $\bar b_\nu\in\mathfrak a_E$:
   ```lean
   Development/AbelianVarietyTheory/Proofs/TwistedOperators/LastSeesawLineMapKeepsLatticesLargeDepth.lean: 157 lines; showing 111-121
      111| theorem AA_le_lineId (D : D7) (j : ℕ) (hj : j + 2 = D.R.m) :
      112|     D.host.AA ≤ D.host.AAbar * GlobalTheory.RowShape.lineId D j := by
      ...
      118|   unfold GlobalTheory.RowShape.lineId
      119|   rw [show (D.R.m - 2 - j) / 2 + 1 = 1 by omega, pow_one, pow_one, mul_comm D.host.AA, ← mul_assoc,
      120|     mul_inv_cancel₀ hb, one_mul]
   ```
   ```lean
      142|     rw [kap_gen lastTau (c0 := -D.host.xi0) (fun _ _ => rfl)]
      143|     refine line_mem _ (AA_le_lineId D j hj) Λ _ α hα hP s hs _ ?_
      144|     have hx := GlobalTheory.DualPairCompare.embedding_xi_zero_ne_zero D
      145|     rw [show D.host.xi0⁻¹ * -D.host.xi0 = -1 by rw [mul_neg, inv_mul_cancel₀ hx], neg_one_mul]
   ```
   - *Fix applied:* Repaired both the exponent typo and the $\sigma=0$ proof argument in `L20`.

2. **`res:P6.S7.R18.L22` (major — REPAIRED):**
   - *Issue:* Lines 586--587 **swapped $t_i-1$ and $t_i^{-1}-1$**, claiming the shift law proves $t_i^{-1}-1\in\mathfrak O_{\{v\}}$ and the dual-column law proves $t_i-1\in\mathfrak O_{\{v\}}$. In Lean (`FinPl.SuppShift.support_parts`), the shift law proves $t_i-1\in\mathfrak O_{\{v\}}$ (scaling by `t.1 i i * s'` to cancel `t⁻¹` from `hgX`) and the dual-column projection onto the $i$-th isotropic line proves $t_i^{-1}-1\in\mathfrak O_{\{v\}}$:
   ```lean
   Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/JacobiToBesselFlatMapSupportProof.lean: 613 lines; showing 495-525
      495|   · refine int_of_stable J.d hA.sdV hA.monoV i.castSucc (levi_entry B.d htG i) ?_
      496|     refine stable_of_prim J.d hA.sdV hA.monoV hA.prim i.castSucc i.succ (by simp) fun s' hs' hr => ?_
      497|     refine shift_one J.d (xLast B.d z) 𝔉 _ hne (hsh _ hθ) g hab hfix i.castSucc i.succ (by simp) _
      ...
      514|   · refine int_of_stable J.d hA.sdV hA.monoV i.castSucc (levi_entry B.d (by rw [map_inv]; exact inv_mem htG) i)
      515|       fun c hc => ?_
      ...
      523|     have hcol : ∀ k (j : Fin σ), (B.d.jX ⬝ (Matrix.single i i 1 : Mx D σ σ) ⬝ B.d.pX ⬝ (mt B.V g⁻¹ ⬝ xLast B.d z)) k
      524|         j.castSucc = B.d.jX k i * (t⁻¹).1 i j := fun k j => by
   ```
   - *Fix applied:* Swapped the two bullets in `L22`'s proof and explained the $t_i$ / $t_i^{-1}$ extraction accurately.

3. **`res:P6.S7.R18.L32` Step 1 (major — REPAIRED):**
   - *Issue:* Line 907 reversed the twist sign, saying "Twisting the bilinear map $(\Psi_1,\Psi_2)\mapsto\mathrm{contr}_{l,S,v_L}(T_1(\Psi_1),T_2(\Psi_2))$ by $\psi_k(-u\cdot y)$ renders it invariant under translations in $(u,y)$." In Lean (`LocFlat.contrFactor`), the linear extension `l` on $\mathrm{SB}(X_1\times X_2)$ is twisted to `L = l ∘ mulLC hχi` with `hχi = ψ(+u·y)`, which is translation-invariant in $(u,y)$, so `B(f,g) = L(ψ(-u·y)(f ⊗ g))` factors through the $(u,y)$-integral $\mathrm{contr}_{\psi_k,\nu}$:
   ```lean
   [theorem] GlobalTheory.LocFlat.contrFactor (HeisenbergInvariantFactorsContraction.lean:49-58)
       49|   have hχ : IsLocallyConstant fun z => (ψ (-uy z) : ℂ) := hψlc.comp_continuous huy.neg
       50|   have hχi : IsLocallyConstant fun z => (ψ (uy z) : ℂ) := hψlc.comp_continuous huy
       51|   let L : SB (X₁ × X₂) →ₗ[ℂ] M := l ∘ₗ mulLC _ hχi
       52|   have key : ∀ f g, L (mulLC _ hχ (prodSB f g)) = B f g := by
   ```
   - *Fix applied:* Corrected the sign and structure of the twist argument in Step 1 of `L32`.

4. **`res:P6.S7.R18.L29` Step 2 (minor — REPAIRED):** Added the explicit elementary-transvection row-shift elimination mechanism ($1+b E_{i-1,l}$ ascending in column $i$ for lower unread entries, $1+a E_{l,i}$ descending in column $i$ for upper free entries).
5. **`res:P6.S7.R18.L30` (minor — REPAIRED):** Noted the matching column-inductive transvection mechanism for `PartRed.kills_low` (`i > σ` ascending) and `PartRed.kills_up` (`i ≤ σ` descending), verified against `PartRed.LowLaw.evalLaw_low` and `PartRed.UpperLaw.intLaw_up`.
6. **`res:P6.S7.R18.L32` Step 1 (minor — REPAIRED):** Documented the exact unit-indicator normalizations for conductor-$1$ $\psi_k$ and unit-volume $\nu$ ($\mathrm{flCol}(O_1)$, $\mathrm{flRow}(O_2)$, $\mathrm{contr}$, and $\mathrm{hat}_{\psi_k,\nu,-1}(\mathbf 1_{\cO_k^n})=\mathbf 1_{\cO_k^n}$), citing `\LeanRef{GlobalTheory.LocFlat.flat_contr_intIndicator}` and `\LeanRef{GlobalTheory.LastTwoSteps.hat_int}` (both verified in Lean DB).

*(Additionally, `L19` proof was updated to explain how $\A_E$-trace invariance implies $\A_F$-symplectic-form invariance, and notation in proofs of `L21`, `L25`, `L26`, `L27` was synced to remove all Lean-dot tokens.)*

---

## LEDGER REMARKS

none

`res:P6.S7.R18.Ledger` (items `(E1)`--`(E4)`) is genuinely closed on the page by `res:P6.S7.R18.L19`--`L33` and the updated proofs of `L6`, `L7`, `L8`, `L9`. Grep across all non-generated section files (`P0`--`P15`, `P16_S13_a`, `P16_S13_b`, `P16_S14`) confirms **0** dangling references to `res:P6.S7.R18.Ledger` (the only occurrence in `paper/tex/sections/` is the auto-generated ledger summary table `P16_S15.tex:73`).

---

## CHANGED OR ADDED RESULTS

All 18 numbered results added or changed in Pass 3 (comparing `before_pass3/P6_S7_c.tex` against current `sections/P6_S7_c.tex`, including `L7` and `L9` which had `\Lean` line extensions omitted from `closure.md`):

- `res:P6.S7.R18.L19` (added; repaired by referee)
- `res:P6.S7.R18.L20` (added; repaired by referee)
- `res:P6.S7.R18.L21` (added)
- `res:P6.S7.R18.L22` (added; repaired by referee)
- `res:P6.S7.R18.L6` (changed: `\Lean` extended, proof rewritten; statement unchanged)
- `res:P6.S7.R18.L23` (added)
- `res:P6.S7.R18.L24` (added; repaired by referee)
- `res:P6.S7.R18.L7` (changed: `\Lean` extended, proof rewritten; statement unchanged; omitted from `closure.md`)
- `res:P6.S7.R18.L25` (added; repaired by referee)
- `res:P6.S7.R18.L26` (added; repaired by referee)
- `res:P6.S7.R18.L27` (added; repaired by referee)
- `res:P6.S7.R18.L28` (added)
- `res:P6.S7.R18.L29` (added)
- `res:P6.S7.R18.L30` (added)
- `res:P6.S7.R18.L31` (added)
- `res:P6.S7.R18.L32` (added; repaired by referee)
- `res:P6.S7.R18.L33` (added)
- `res:P6.S7.R18.L9` (changed: `\Lean` extended, proof rewritten; statement unchanged; omitted from `closure.md`)

*(Note: `res:P6.S7.R18` was reported-only in `closure.md` for a proof subscript typo fix `z^{(9)}_t -> z^{(9)}_{\mathfrak t}`; its statement and `\Lean` line were unchanged, and it was audited blindly as item 19.)*

---

## CHANGED BY THE REFEREE

8 numbered statements repaired in `P6_S7_c.tex`:

- `res:P6.S7.R18.L19`
- `res:P6.S7.R18.L20`
- `res:P6.S7.R18.L22`
- `res:P6.S7.R18.L24`
- `res:P6.S7.R18.L25`
- `res:P6.S7.R18.L26`
- `res:P6.S7.R18.L27`
- `res:P6.S7.R18.L32`

*(In addition, the Setting was updated to define $\delta_m=1$, $\mathrm{ext}_X^d,\mathrm{ext}_Y^d,\mathrm{ext}_0^d,\mathrm{inc}_X^d,\mathrm{inc}_0^d,\mathrm{inc}_{\mathrm{adj}}^d$, $\kappa_\tau$, and remove Lean-dot `B.o, B.d, J.d`; proofs of `L19`, `L20`, `L22`, `L29`, `L30`, `L32` received mathematical/exposition repairs, and proofs of `L21`, `L25`, `L26`, `L27` received notation sync.)*

---

## REQUESTS TO OTHER FILES

- `P6_S6_a.tex`, `res:P6.S6.R08.D5`(e) and `res:P6.S6.R10a`(d) (carried forward from `closure.md`, independently confirmed): the printed exponent of the local scalar factor `aa(w)` writes `\floor{r(b)r'(b)/4}`, whereas Lean `GlobalTheory.FunObj.aaScalar` and `GlobalTheory.FunObj.path_apow_pow` use exact complex division `r(b)r'(b)/4` (a half-integer since $r(b)r'(b)$ is even, not its floor). `P6_S7_c.tex` (`res:P6.S7.R19.L1`) already uses the exact exponent `r(b)r'(b)/4`.
