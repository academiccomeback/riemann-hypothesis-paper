# N3 Sample-Audit Repair Report: `P8_S4_f.tex`

Date: 2026-12-06  
Target file: `E:/Riemann Hypothesis/paper/tex/sections/P8_S4_f.tex`  
Audit source: `E:/Riemann Hypothesis/paper/tex/reviews/audit_N3_sample.md`  
Build verification: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P8_S4_f.tex" --name P8_S4_f_n3` -> **OK**, 71 pages, 0 undefined control sequences, 0 multiply defined labels, 0 `"Missing character"` lines, 0 undefined local `P8.S4.R07.*` references, 289/289 `\LeanRef` and 304/304 `\Lean` declarations verified in `decls.sqlite`.

## FIXES APPLIED

### 1. `res:P8.S4.R07.L20` (WRONG -> FIXED)

- **Audit issue**: Part (i) printed `p_l^* = -p_l`, `c_l^* = c_l`, `(c_l^{-1})^* = c_l^{-1}`, whereas Lean `Formalism.FourierDecayAlt.TL.AHyp` (lines 32--34) uses the separate barred site operators `L.pb l`, `L.cb l`, `L.cbi l` on the right-hand side.
- **Verbatim Lean evidence (`rhq.py src`)**:
```lean
[structure] Formalism.FourierDecayAlt.TL.AHyp  (Formalism/HermitianCurvature/StatementTL.lean:29-36, dom=1)
    29| structure AHyp (L : LevelData A r) (st : Start A) : Prop where
    30|   starLev : IsStarLevel L
    31|   start : IsLevelStart L st
    32|   star_p : ∀ l, star (L.p l) = -L.pb l
    33|   star_c : ∀ l, star (L.c l) = L.cb l
    34|   star_ci : ∀ l, star (L.ci l) = L.cbi l
    35|   qq_site : ∀ Y i j, ∀ x ∈ siteOps L, Commute (st.QQ Y i j) x

[def] Formalism.FourierDecayAlt.TL.siteOps  (Formalism/HermitianCurvature/StatementTL.lean:26-28, dom=1)
    26| def siteOps (L : LevelData A r) : Set A :=
    27|   Set.range L.p ∪ Set.range L.pb ∪ Set.range L.c ∪ Set.range L.ci ∪ Set.range L.cb ∪ Set.range L.cbi
```
- **Repair**:
  - In the header of `res:P8.S4.R07.L20`, explicitly introduced the site operators $p_l,\bar p_l,c_l,c_l^{-1},\bar c_l,\bar c_l^{-1}$ ($0\le l<r$) and $D_r=\prod_{l=0}^{r-1}c_l$, $\bar D_r=\prod_{l=0}^{r-1}\bar c_l$, matching the notation of `P8_S4_c` and `P8_S4_d`.
  - In part (i), replaced the site-operator involutions with $p_l^\ast=-\bar p_l$, $c_l^\ast=\bar c_l$, $(c_l^{-1})^\ast=\bar c_l^{-1}$ for $0\le l<r$, and explicitly listed all six site operators in the commutation clause (`TL.siteOps`).
  - In proof (i), explained precisely where these barred involutions enter: distinct sites generate commuting $\ast$-subalgebras (`P.TLA.W4.sites_comm`), letting $B_{\rm tot}(L,\ell\cdot w)$ split off the slot-$s$ product (`P.TLA.W4.bTA_cons`); the centraliser of all site operators is $\ast$-closed; and for a minus letter with real spectral point $y$, the entrywise $\ast$-image of each site matrix equals the barred site matrix whose reverse product is $T_{\rm vprod}(\ell)$.
  - Verified downstream consistency in `res:P8.S4.R07.L20`(iii), `res:P8.S4.R07.L21`(ii) (matching `P.actual_algebra_facts` and `P5.HerA.star_site_ops`), and `res:P8.S4.R07.L22`(iv)(b).

### 2. `res:P8.S4.R07.L22` (DEVIATION -> FIXED)

- **Audit issue**: In part (i), the letter `e` had two meanings in the same statement: Euler's number (`C_c \ge 28e` and factor `e` in the displayed bound) and the multi-index `e \in I(\mathbf a)` inside `R_{\rm top}`.
- **Verbatim Lean evidence (`rhq.py src`)**:
```lean
[def] Formalism.FourierDecayAlt.P.PBL.TopRatio  (Formalism/HermitianCurvature/HermitianCurvatureProofs/TopRatio.lean:18-32, dom=1)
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

[def] Formalism.FourierDecayAlt.J.supA  (Formalism/HermitianCurvature/StatementJ.lean:354-357, dom=1)
   354| def supA (one : Bool) (w : ι) : ℝ :=
   355|   (if one then G.cutSupLong de de' T T' l w else G.supI de de' T T' l w) /
   356|     (G.g ^ G.m * (G.ka ^ (G.m - 1))⁻¹)
```
- **Repair**:
  - Replaced Euler's number `e` by `\exp(1)` in `res:P8.S4.R07.L22`(i) (`C_c\ge28\exp(1)` and `\exp(1)\,A_{x_v}\,(TT')^{-1/2}\,R_{\rm top}(l+1,\mathbf a,e,\rho,y)`) and replaced all powers of Euler's number in proof (i) by `\exp(-1/2)`, `\exp(1/2)`, `\exp(1)`, `\exp(2)`, so that `e` denotes exclusively the multi-index $e\in I(\mathbf a)$.
  - Added an explicit citation to `\cref{res:P8.S4.R07.L1}(b)` identifying $A_{x_v}$ with the cut-interval supremum factor (`J.supA ... false`).
  - For internal consistency, also replaced `C_0=e\,A_{x_v}(TT')^{-1/2}` by `C_0=\exp(1)\,A_{x_v}(TT')^{-1/2}` in proof (iii) of `res:P8.S4.R07.L17` (where $e$ also denoted the multi-index in the same sentence).

### 3. `res:P8.S4.R07.L23` (DEVIATION -> FIXED) & consistency update in `res:P8.S4.R07.L18`(i)

- **Audit issue**: Part (iii) (`FormLimit`) was stated conditionally under the quantitative slice bound (ledger item L1), whereas the Lean root `Formalism.FourierDecayAlt.P.limit_of_module_forms` proves `KB.FormLimit` unconditionally; also `f` smooth did not explicitly specify smooth on `G_{k,r}`.
- **Verbatim Lean evidence (`rhq.py src`)**:
```lean
[def] Formalism.FourierDecayAlt.KB.FormLimit  (Formalism/HermitianCurvature/RealInputsClosedAdmissibleSettings.lean:290-302, dom=1)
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

[theorem] Formalism.FourierDecayAlt.P.limit_of_module_forms  (Formalism/HermitianCurvature/HermitianCurvatureProofs/LimitOfModuleForms.lean:10-33, dom=3)
    10| theorem limit_of_module_forms : Formalism.FourierDecayAlt.KB.FormLimit := by
    11|   intro Cb
    12|   obtain ⟨Cl, _, hL⟩ := PBE.belowTop
    13|   obtain ⟨Ct, hT⟩ := PBE.formLimit_top Cb
    14|   refine ⟨max Cl Ct, ?_⟩
    15|   intro Wp Wq _ _ _ _ _ _ P0 p f χ ε A N cut hDD hχ hε hf hfA hA hcut
    16|   refine ⟨fun n => PBE.cutCpt P0 p.T.base f χ ε cut hχ hε hf hcut n, ?_⟩
    17|   intro i w hwc hw a b
    18|   have hX : 0 ≤ ((P0.r : ℝ) + 1) ^ 4 * ((N : ℝ) * (2 * (P0.r : ℝ) + P0.k + 1) ^ 2 + (2 * (P0.r : ℝ) + P0.k + 1) ^ 3) := by
    19|     positivity
    20|   rcases lt_trichotomy i (P0.r + 1) with hlt | heq | hgt
    21|   · exact hL (max Cl Ct) (le_max_left _ _) Wp Wq P0 p f χ ε A N cut hχ hε hf hfA hA hcut i (by omega) w hw a b
    22|   · subst heq
    23|     refine hT Wp Wq P0 p f χ ε A N cut hDD hχ hε hf hfA ?_ hcut w hwc hw a b
    24|     refine le_trans ?_ hA
    25|     have := mul_le_mul_of_nonneg_right (le_max_right Cl Ct) hX
    26|     nlinarith
    27|   · have h0 : ∀ F, p.RR F i w a b = 0 := by
    28|       intro F
    29|       unfold KB.Pl.RR D.RRplace
    30|       split_ifs <;> first | rfl | (exfalso; omega)
    31|     simp only [h0]
    32|     exact tendsto_const_nhds
```
- **Repair**:
  - Stated `res:P8.S4.R07.L23`(iii) unconditionally to match `KB.FormLimit`, with $f\colon M_{2r+k+1}(\C)\to\Hom(W_q,W_p)$ explicitly specified as smooth on $G_{k,r}$ belonging to $C^A_m$ for every $m\in\N$ (and likewise in part (ii) and its quantitative slice-bound summary).
  - Updated proof (iii) to state explicitly that the printed page proof uses the quantitative slice bound of item~(L1) of `rem:P8.S4.R07.ledger` (proved unconditionally in Lean as `Formalism.FourierDecayAlt.P.PBE.sliceQ`) to supply $C_c''\ge0$ from (ii), and refined proof (ii) to note the trivial non-proper case and the common $(\varepsilon_0,K)$ choice over $q\in\{a,b\}$ and $e\in I(\mathbf a)$.
  - For complete internal consistency in `P8_S4_f.tex` (since `res:P8.S4.R07.L18`(i) restates `FormLimit` with the same first Lean root `limit_of_module_forms`), removed the conditional clause from `res:P8.S4.R07.L18`(i) and explained in its proof that the printed proof relies below the top on item~(L1) of `rem:P8.S4.R07.ledger` (`PBE.sliceQ`).

## CHANGED OR ADDED RESULTS

res:P8.S4.R07.L20
res:P8.S4.R07.L22
res:P8.S4.R07.L23
res:P8.S4.R07.L18

## LEDGER REMARKS

- Retained `rem:P8.S4.R07.ledger` (same 6 narrowed items `(L1)`, `(L2)`, `(L3)`, `(L4)`, `(L6)`, `(L9)`). Updated item `(L1)` wording to note explicitly that `Formalism.FourierDecayAlt.P.PBE.sliceQ` is the sole remaining leaf in the printed proofs of `res:P8.S4.R07.L23`(ii)--(iii), `res:P8.S4.R07.L18`(i), and `res:P8.S4.R07.L24`(iii)(a).
