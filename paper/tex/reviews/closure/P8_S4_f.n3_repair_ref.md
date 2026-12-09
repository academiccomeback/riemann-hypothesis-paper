# Separate Blind-Unfolding Referee Report of N3 Repair: `P8_S4_f`

Date: 2026-12-06  
Audited file: `E:/Riemann Hypothesis/paper/tex/sections/P8_S4_f.tex`  
Blind unfolding notes (written prior to reading `P8_S4_f.tex`, `.evidence.md`, `.n3_repair.md`, and `audit_N3_sample.md`): `E:/Riemann Hypothesis/paper/tex/build/scratch_ref_n3_P8_S4_f/blind_lean_notes.md`  
Build verification after referee fixes: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P8_S4_f.tex" --name P8_S4_f_n3ref` -> **OK, 72 pages**, 0 undefined control sequences, 0 multiply defined labels, 0 `"Missing character"` lines in `main.log`, 0 undefined local `P8.S4.R07.*` references, 291/291 `\LeanRef` and 304/304 `\Lean` declarations verified in `decls.sqlite`, 33/33 unique labels preserved.

## STATEMENT AUDIT

Verdicts below describe the repairer's text **BEFORE** this referee's in-place fixes (summary: 4 results audited — **2 EXACT**, **2 DEVIATION**, **0 WRONG**, **0 NOT CHECKED**; 0 blockers, 3 majors [2 statement, 1 proof], 3 minors).

### 1. `res:P8.S4.R07.L20` — Pre-fix verdict: **DEVIATION** (1 major statement omission/ambiguity; N3 WRONG item genuinely resolved)

- **First Lean root**: `Formalism.FourierDecayAlt.P.word_recursion : Formalism.FourierDecayAlt.TL.WordStep`.
- **Verbatim Lean evidence (`rhq.py src`)**:
```lean
[def] Formalism.FourierDecayAlt.TL.WordStep  (Formalism/HermitianCurvature/StatementTL.lean:140-146, dom=1)
   140| def WordStep : Prop :=
   141|   ∀ (A S : Type) [Ring A] [StarRing A] [Algebra ℂ A] [StarModule ℂ A] [Fintype S] [DecidableEq S]
   142|     (r : ℕ) (L : LevelData A r) (st : Start A) (l : Letter ℂ S) (w : List (Letter ℂ S)),
   143|     AHyp L st → admitted st (l :: w) → ∀ e : Ix S,
   144|       ((ofWord L st (l :: w)).F * bTA L (l :: w)) e e1 =
   145|         ((∑ i : Fin 2, eU l.intersection_update_fsHerm_neg_one i 0 * letterCol L st l w i) * ((ofWord L st w).F * bTA L w)) e e1

[structure] Formalism.FourierDecayAlt.TL.AHyp (Formalism/HermitianCurvature/StatementTL.lean:29-35)
    29| structure AHyp (L : LevelData A r) (st : Start A) : Prop where
    30|   starLev : IsStarLevel L
    31|   start : IsLevelStart L st
    32|   star_p : ∀ l, star (L.p l) = -L.pb l
    33|   star_c : ∀ l, star (L.c l) = L.cb l
    34|   star_ci : ∀ l, star (L.ci l) = L.cbi l
    35|   qq_site : ∀ Y i j, ∀ x ∈ siteOps L, Commute (st.QQ Y i j) x

[def] Formalism.FourierDecayAlt.TL.letterCol (Formalism/HermitianCurvature/StatementTL.lean:133-138)
   133| def letterCol {A S : Type} [Ring A] [StarRing A] [Algebra ℂ A] [Fintype S] [DecidableEq S] {r : ℕ}
   134|     (L : LevelData A r) (st : Start A) (l : Letter ℂ S) (w : List (Letter ℂ S)) : Fin 2 → SlopeTestRemainingChoices S A :=
   135|   if l.plus then
   136|     ![io (aP L l.pt), io (L.ζbi * L.GG) * ((ofWord L st w).l L l.pt * io (L.Ar l.pt) + io (L.Br l.pt))]
   137|   else
   138|     ![io (aM L l.pt), io (L.ζi * L.GG) * ((ofWord L st w).m L l.pt * io (L.Avr l.pt) + io (L.Bvr l.pt))]

[def] Formalism.FourierDecayAlt.TL.dSpan / LShape / MShape (StatementTL.lean:59-61, 116-131)
    59| def dSpan {S : Type} [Fintype S] [DecidableEq S] (st : Start A) (X φ τ : SlopeTestRemainingChoices S A) : Submodule ℂ (SlopeTestRemainingChoices S A) :=
    60|   Submodule.span ℂ ({M | ∃ α β γ, kMat st α ∧ kMat st β ∧ kMat st γ ∧ M = α * (X * β - β * X) * γ} ∪
    61|     {M | ∃ γ, kMat st γ ∧ (M = φ * γ ∨ M = φ * τ * γ)})
   121|     ∀ Y ∈ (ofWord L st w).inv, Y + 1 ∈ (ofWord L st w).inv →
   122|       (ofWord L st w).l L Y - (st.frame : FrameData S A).l L Y ∈
   123|         dSpan st ((st.frame : FrameData S A).l L Y) (kapL L) (tz L)
```
- **Findings**:
  - The N3 audit `WRONG` defect (`p_l^* = -p_l`, `c_l^* = c_l`, `(c_l^{-1})^* = c_l^{-1}`) was genuinely fixed to `p_l^* = -\bar p_l`, `c_l^* = \bar c_l`, `(c_l^{-1})^* = \bar c_l^{-1}` with commutation against all six site operators (`TL.AHyp`).
  - **Remaining major statement deviation**: The statement did not define `M^{\rm col}(L,\mathrm{st},\ell,w,i)` (only described it loosely as "formed from $a^\pm(\ell)$, ..."), did not define `a^\pm(Y), b^\pm(Y), c_{\mathrm{st}}(Y)` or `dSpan`, used `l_0(Y), m_0(Y)` for the start-frame operators `(st.frame).l L Y, (st.frame).m L Y` (clashing with `LevelData.l0, LevelData.m0`), and omitted $q_{\mathrm{st}}(Y), q_{\mathrm{st}}(Y-1) \ne 0$ in the parenthetical gloss on `admitted`.
- **Referee repair applied**: Explicitly defined $T_{\rm prod}, T_{\rm vprod}, A_r, B_r, A^\vee_r, B^\vee_r, a^\pm, n_P, c_{\mathrm{st}}, b^\pm$ in the header, stated the exact two-entry formula for $M^{\rm col}(L,\mathrm{st},\ell,w,i)$ in (i), completed the parenthetical gloss on `admitted`, explicitly defined $k\mathrm{Mat}(\mathrm{st})$ and $\mathrm{dSpan}_{\mathrm{st}}(X,\varphi,\tau)$ and renamed $l_0,m_0\to l_\emptyset,m_\emptyset$ in (ii) and its proof.

### 2. `res:P8.S4.R07.L22` — Pre-fix verdict: **EXACT** (N3 DEVIATION genuinely resolved; 1 minor proof `\LeanRef` mismatch fixed)

- **First Lean root**: `Formalism.FourierDecayAlt.P.top_ratio : Formalism.FourierDecayAlt.P.PBL.TopRatio`.
- **Verbatim Lean evidence (`rhq.py src`)**:
```lean
[def] Formalism.FourierDecayAlt.P.PBL.topR / TopRatio (TopRatio.lean:15-32)
    15| def topR {P : M.Par} (l0 : ℕ) (w : List C.Letter) (e : Wd.Ix (Fin w.length)) (ρ : M.Ty P) (y : ℝ) : ℂ :=
    16|   Wd.qw (M.qC P) (D.positionted w) (y : ℂ) / Fr.xs (fun Y => M.sgn P l0 * M.xC P ρ Y) (D.positionted w) e ((y : ℂ) + 1)
    18| def TopRatio : Prop :=
    19|   ∀ (Cb Cc : ℝ) (E : Type) [Field E] [NumberField E] [IsCMField E] (Wp Wq : InfinitePlace E → Type)
    20|     [∀ x, NormedAddCommGroup (Wp x)] [∀ x, InnerProductSpace ℂ (Wp x)]
    21|     [∀ x, NormedAddCommGroup (Wq x)] [∀ x, InnerProductSpace ℂ (Wq x)]
    22|     [∀ x, FiniteDimensional ℂ (Wp x)] [∀ x, FiniteDimensional ℂ (Wq x)]
    23|     (S : C.HidaSetting E Wp Wq) (p : ∀ v, KB.Pl (D.parOf S v) (Wp (S.pl v)) (Wq (S.pl v)))
    24|     (f : ∀ v : Fin S.f, B.Mat S.G.k S.G.r → (Wq (S.pl v) →L[ℂ] Wp (S.pl v))) (χ : ℝ → ℝ) (A₀ : ℝ),
    25|     KB.IsLeadingFormSetting Cb Cc S p f χ A₀ → 28 * Real.exp 1 ≤ Cc → ∀ (v : Fin S.f) (w : List C.Letter) (y : ℝ),
    26|     KB.CutWord (D.parOf S v) (S.l + 1) ((true, y) :: w) → (∃ m, y ∈ S.grid v m) → w.length < S.Ntop →
    27|     (∀ x ∈ w, (S.Ntop : ℝ) ^ 2 + 1 ≤ |y - x.2| ∧ (x.1 = false → (S.Ntop : ℝ) ^ 2 + 1 ≤ |y - (x.2 - 1)|)) →
    28|     ∀ (e : Wd.Ix (Fin w.length)) (ρ : M.Ty (D.parOf S v)),
    29|       0 < (topR (S.l + 1) w e ρ y).re ∧ (topR (S.l + 1) w e ρ y).im = 0 ∧
    30|       |S.P v y| ≤ Real.exp 1 * J.supA S.G S.de S.de' S.T S.T' S.l false (S.pl v) *
    31|         (Real.sqrt (S.T * S.T'))⁻¹ * (topR (S.l + 1) w e ρ y).re
```
- **Findings**: All four parts (i)--(iv) match `PBL.TopRatio`, `PBN.RadAATop`, `PBN.PolyTop`, `pb_densC_of` (`KB.PhiZero → KB.DensC`), and `degree_top_of_parts` (`KB.DegTop`). The N3 symbol clash on `e` is completely resolved by writing `\exp(1)` throughout (i) and its proof (and in `L17` proof (iii)), and $A_{x_v}$ is explicitly cited to `res:P8.S4.R07.L1`(b).

### 3. `res:P8.S4.R07.L23` — Pre-fix verdict: **EXACT** (N3 DEVIATION genuinely resolved; 1 major proof error and 1 minor statement/proof polish fixed)

- **First Lean root**: `Formalism.FourierDecayAlt.P.limit_of_module_forms : Formalism.FourierDecayAlt.KB.FormLimit`.
- **Verbatim Lean evidence (`rhq.py src`)**:
```lean
[def] Formalism.FourierDecayAlt.KB.FormLimit (RealInputsClosedAdmissibleSettings.lean:290-301)
   290| def FormLimit : Prop :=
   291|   ∀ Cb : ℝ, ∃ Cc : ℝ, ∀ (Wp Wq : Type) [NormedAddCommGroup Wp] [InnerProductSpace ℂ Wp] [NormedAddCommGroup Wq]
   292|     [InnerProductSpace ℂ Wq] [FiniteDimensional ℂ Wp] [FiniteDimensional ℂ Wq] (P : M.Par) (p : Pl P Wp Wq)
   293|     (f : B.Mat P.k P.r → (Wq →L[ℂ] Wp)) (χ : ℝ → ℝ) (ε A : ℝ) (N : ℕ) (cut : ℕ → B.Mat P.k P.r → ℂ),
   294|     InDDplus2 P p.l0 p.T.base Cb p.Θ → C6.IsCut0 χ → 0 < ε → B.CkOn ⊤ (B.GV P.k P.r) f → (∀ m : ℕ, B.InCC A m f) →
   295|     Cc * ((P.r : ℝ) + 1) ^ 4 * ((N : ℝ) * (2 * (P.r : ℝ) + P.k + 1) ^ 2 + (2 * (P.r : ℝ) + P.k + 1) ^ 3) ≤ A →
   296|     (∀ n g, cut n g = ((Real.smoothTransition
   297|       ((4 - ∑ i, ∑ j, Complex.normSq ((((n : ℝ) + 1)⁻¹ • g) i j)) / 3) : ℝ) : ℂ)) →
   298|     (∀ n, CptCoef p.T.base fun g => cut n g • D.cutF p.T.base χ f ε g) ∧
   299|     ∀ i w, CutWord P p.l0 w → w.length ≤ N → ∀ a b,
   300|       Tendsto (fun n => p.RR (fun g => cut n g • D.cutF p.T.base χ f ε g) i w a b) atTop
   301|         (𝓝 (p.RR (D.cutF p.T.base χ f ε) i w a b))
```
- **Findings**: Part (iii) now matches `KB.FormLimit` unconditionally with `f` smooth on $G_{k,r}$ belonging to $C^A_m$ for all $m\in\N$, quantifier order $C_c$ depending only on $C_b$, and both conclusions (`CptCoef` and convergence). Minor statement polish applied in part (ii): clarified `via $h\mapsto h_\vartheta$` in the parenthetical gloss of `PBE.sliceQ` (`xs T χ ε ... h`).

### 4. `res:P8.S4.R07.L18` — Pre-fix verdict: **DEVIATION** (1 major statement symbol clash in part (i); N3 consistency update applied)

- **First Lean root**: `Formalism.FourierDecayAlt.P.limit_of_module_forms` (plus `P.top_lift_exists : TL.TopLiftExists3` and `CarrierXAll.energy_compact_test_bound`).
- **Findings**: Part (i) was properly made unconditional to match `KB.FormLimit`, and parts (ii)--(iii) match `TL.TopLiftExists3` (explicit $C_b = 11$, $1\le l_0\le k$) and `CarrierXAll.energy_compact_test_bound` (exact equality). However, in part (i) the letter $P$ had **two meanings in the same sentence**: "parameter $P$ with integers $(k,r)$" and "local kernels $R^{\rm loc}_{p_v}(\eta_n f_\vartheta,i,\mathbf a;P,Q)$ ... for all local points $P,Q$" (the exact same class of symbol clash flagged by Audit N3 on `L22`).
- **Referee repair applied**: Renamed the local points in part (i) from $P,Q$ to $a,b$, matching `res:P8.S4.R07.L23`(iii).

## PROOF REVIEW

Full Lean proof bodies were read for all repaired/affected proofs (`res:P8.S4.R07.L20`, `res:P8.S4.R07.L22`, `res:P8.S4.R07.L23`, and `res:P8.S4.R07.L18`), and every `\LeanRef` was verified in `decls.sqlite`.

1. **`res:P8.S4.R07.L20` proof** (`P.word_recursion`, `TLA.W4.sites_comm`, `bTA_cons`, `TLA.L1.main`, `TLA.M2.mShape_of`, `TL.bFromCap`, `TL.aFromB`, `TL.basicLift`, `TLA.ColumnLift.letter`, `TL.wordLiftOfParts`):
   - Proof (i) matches `MatrixUnitZeroZeroEqInsert.lean:202-270` step by step.
   - Proof (ii) and (iii)(a) match `MinusId.lean`, `StarStartConjugationIdentity.lean`, and `BasicLift.lean:181-262` (exact degree bound $5(r+1)n + 3r + 2 \le 8(r+1)n$ verified).
   - **Minor defect caught and fixed in proof (iii)(b)**: `LetterLiftOfParts.lean:113-415` uses $\bar\zeta^{-1}=\bar D^{-1}\bar D_r$ for plus letters and $\zeta^{-1}=D^{-1}D_r$ for minus letters (the repairer's text only mentioned $\bar\zeta^{-1}$), and derives the $(n,9(r+1)n)$ bound via `ent3` ($(n,7(r+1)n)$ for commutator terms) and $r+8(r+1)n\le 9(r+1)n$. Updated proof (iii)(a)--(b) to state both cases and the exact degree arithmetic cleanly.

2. **`res:P8.S4.R07.L22` proof** (`PBL.topRatio`, `radial_raising_top_of_parts`, `VandermondePolynomialIntegral.polyTop_of`, `raising_lowering_relations`, `PBJ.Asm.main`, `pb_densC_of`, `degree_top_of_parts`):
   - Proof (i) matches `TopRatioAlt.lean:12-249` completely (every constant, exponent, and inequality checked by hand).
   - **Minor `\LeanRef` mismatch caught and fixed in proof (ii)**: Line 632 cited `Formalism.FourierDecayAlt.P.raising_cell` for evaluating $D_{r+1}$ on the big-cell element as $\zeta\prod_a c_a$. Verbatim Lean signatures (`RadAATopOfParts.lean:19-25`, `RadialRaisingTopOfParts.lean:72,91`) show:
```lean
[def] Formalism.FourierDecayAlt.P.PBN.AACell  (Formalism/HermitianCurvature/HermitianCurvatureProofs/RadAATopOfParts.lean:19-25, dom=1)
    19| def AACell : Prop :=
    20|   ∀ (k r : ℕ) (E : Type) [NormedAddCommGroup E] [NormedSpace ℂ E] (f : B.Mat k r → E) (u : ℂ) (c : Fin r → ℂ)
    21|     (g : B.Mat k r), g ∈ Q.Glev k r (Fin.last r) →
    22|     C3.AAop k r r le_rfl u f (Q.wCell k r (Fin.last r) c * g) =
    23|       (∏ a, c a) • qminorOp (EabH (Hpk k r)) (C3.xR k r r le_rfl) (C3.xR k r r le_rfl) u f
    24|         (Q.wCell k r (Fin.last r) c * g)
```
     Thus `P.raising_cell` (`PBN.AACell`) supplies the factor $\prod_a c_a$ on $\mathcal A_{r,u}$, while `P.big_cell_values` (`TL.CellVals`) evaluates $D_{r+1}(w_{\rm cell}(c)g)=(\prod_a c_a)\zeta(g)$. Fixed in proof (ii).
   - Proofs (iii) and (iv)(a)--(b) match `PolyTopOf.lean:24-75`, `KloostermanDensityOfParts.lean:294-394`, `DensityConstantOfParts.lean:50-74`, and `GaugeNormPower.lean:101-149`.

3. **`res:P8.S4.R07.L23` proof** (`PBE.orbJ_dom`, `Dx3.geom`, `Dx3.intR`, `orbital_integral_indep_choice`, `PBE.orbJ_tendsto`, `vecV_tendsto`, `vecV_cut_empty`, `vecV_cut_op`, `formLimit_top`, `formLev_limit`, `belowTop`, `cutCpt`, `limit_of_module_forms`):
   - **Major mathematical error caught and fixed in proof (i) Step 1**: The printed proof claimed that every pair $(n_1,n_2)\in N_r^2$ decomposes as $n_1=\rho\sigma_1$ ($\rho\in R_\gamma$) with $\norm{\sigma_1}_2$ and $\norm{n_2}_2$ bounded by $C_P\norm{n_1^{-1}\gamma n_2}_2^{c_1(r+1)^2}$. This is false whenever $R_\gamma\ne\{1\}$ (shifting $(n_1,n_2)\mapsto(\rho n_1,\gamma^{-1}\rho\gamma n_2)$ fixes $n_1^{-1}\gamma n_2$ while sending $\norm{n_2}_2\to\infty$). Verbatim Lean source (`IntegrableUnipotentNormRpowNeg.lean:502-508`):
```lean
[theorem] Formalism.FourierDecayAlt.P.Dx3.geom  (Formalism/HermitianCurvature/HermitianCurvatureProofs/IntegrableUnipotentNormRpowNeg.lean:502-563, dom=1)
   502| theorem geom (D : B.RealPlaceData k r Wp Wq) {γ : B.Mat k r} (hγ : γ ∈ B.GV k r) (hpos : 0 < Gf k r D.z D.z' γ)
   503|     {e : ℕ} {CP : ℝ}
   504|     (hCP : ∀ σ ∈ C2.Sg k r D.z D.z' γ, ∀ s' ∈ Sset k r D.z', B.gN σ + B.gN s' ≤ CP * B.gN (σ⁻¹ * γ * s') ^ e)
   505|     (hmono : C2.IsMonomial (Zhat k r D.z D.z' γ))
   506|     {n n' : B.Mat k r} (hn : n ∈ Nset k r) (hn' : n' ∈ Nset k r) :
   507|     ∃ ρ σ : B.Mat k r, ∃ X : ℝ, ρ ∈ C6.Rset γ ∧ σ ∈ B.GV k r ∧ n = ρ * σ ∧ B.gN σ ≤ X ∧
   508|       X ≤ CP * B.gN (n⁻¹ * γ * n') ^ e ∧ B.gN n' ≤ (B.gN γ⁻¹ * B.gN γ) * B.gN n * X ^ 2
```
     Fixed proof (i) Step 1 to state the true bound via $s''=\gamma^{-1}\rho^{-1}\gamma n_2$, $X=\norm{\sigma_1}_2+\norm{s''}_2\le C_P\norm{n_1^{-1}\gamma n_2}_2^{c_1(r+1)^2}$, $\norm{n_2}_2\le\norm{\gamma^{-1}}_2\norm{\gamma}_2\norm{n_1}_2 X^2$ (`Dx3.geom`), and the exact majorant exponent balance $M=A/c-2b_N$ giving $K_0\norm{n_1}_2^{-(A/c-3b_N)}\norm{n_2}_2^{-b_N}$ (`PBE.orbJ_dom`).
   - **Minor detail fixed in proof (i) Step 2**: Replaced $C_b$ by $\max(C_b,0)$ in the bounds on $o,\kappa$ to match `OpApplyContinuousOn.lean:835-845` for arbitrary $C_b\in\R$.
   - Proofs (ii) and (iii) match `FormLevLimit.lean:138-203`, `CccoefMono.lean:26-236`, and `LimitOfModuleForms.lean:10-33`, with honest reference to Ledger item (L1) (`PBE.sliceQ`).

4. **`res:P8.S4.R07.L18` proof**: Matches `L21`(iii), `L25`(iii), `L23`(iii), and `PBE.cutCpt` cleanly and completely.

## CHANGED OR ADDED RESULTS

- `res:P8.S4.R07.L20` (statement & proof refined by referee: explicit definitions of $M^{\rm col}, a^\pm, b^\pm, c_{\mathrm{st}}, k\mathrm{Mat}, \mathrm{dSpan}_{\mathrm{st}}, l_\emptyset, m_\emptyset$; both plus/minus factors in proof (iii)(a)--(b))
- `res:P8.S4.R07.L22` (proof (ii) `\LeanRef` mismatch fixed: `raising_cell` vs `big_cell_values`)
- `res:P8.S4.R07.L23` (statement (ii) minor clarification `via $h\mapsto h_\vartheta$`; proof (i) Step 1 false $\norm{n_2}_2$ bound replaced with exact `Dx3.geom`/`orbJ_dom` derivation; Step 2 $\max(C_b,0)$)
- `res:P8.S4.R07.L18` (statement (i) symbol clash $P,Q\to a,b$ resolved)

## VERIFICATION OF AUDIT N3 ITEMS

All three items raised in `E:/Riemann Hypothesis/paper/tex/reviews/audit_N3_sample.md` for `P8_S4_f.tex` are **GENUINELY RESOLVED**:
1. **`res:P8.S4.R07.L20` (WRONG in N3)**: Site-operator involutions now print $p_l^\ast=-\bar p_l$, $c_l^\ast=\bar c_l$, $(c_l^{-1})^\ast=\bar c_l^{-1}$ for $0\le l<r$ with commutation against all six site operators (`TL.AHyp`), and proof (i) accurately tracks their use. Additional under-specified symbols in the statement (`M^{\rm col}, a^\pm, b^\pm, c_{\mathrm{st}}, \mathrm{dSpan}, l_\emptyset, m_\emptyset`) are now also defined explicitly.
2. **`res:P8.S4.R07.L22` (DEVIATION in N3)**: The clash between Euler's number $e$ and multi-index $e\in I(\mathbf a)$ is eliminated by writing $\exp(1)$ throughout part (i) and its proof (and in `L17` proof (iii)), with `\cref{res:P8.S4.R07.L1}(b)` cited for $A_{x_v}$.
3. **`res:P8.S4.R07.L23` (DEVIATION in N3)**: Part (iii) (and consistently `res:P8.S4.R07.L18`(i)) is stated unconditionally matching `KB.FormLimit` with $f$ smooth on $G_{k,r}$ belonging to $C^A_m$ for all $m\in\N$, while proofs honestly state that the printed below-top step relies on Ledger item (L1) (`PBE.sliceQ`). Remaining `rem:P8.S4.R07.ledger` (1 Ledger remark, 6 narrowed items `(L1),(L2),(L3),(L4),(L6),(L9)`) is accurate and honest.
