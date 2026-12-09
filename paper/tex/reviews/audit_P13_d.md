# Statement Audit — Batch `P13_d`

- **Files audited**:
  - `E:/Riemann Hypothesis/paper/tex/sections/P13_S4_g.tex` (14 numbered results: `res:P13.S4.R47.L1`–`.L12`, `res:P13.S4.R47`, `res:P13.S4.R07`)
  - `E:/Riemann Hypothesis/paper/tex/sections/P13_S4_h.tex` (13 numbered results: `res:P13.S4.R08.D1`, `res:P13.S4.R08.L1`–`.L3`, `res:P13.S4.R08`, `res:P13.S4.R10.L1`–`.L7`, `res:P13.S4.R10`)
  - `E:/Riemann Hypothesis/paper/tex/sections/P13_S4_i.tex` (15 numbered results: `res:P13.S4.R10a.L1`–`.L7`, `res:P13.S4.R10a`, `res:P13.S4.R01.L1`–`.L6`, `res:P13.S4.R01`)
- **Summary counts**: **42** results audited (excluding Ledger remarks) — **35 `EXACT`**, **5 `DEVIATION`**, **2 `WRONG`**, **7** statements corrected (+ 1 convention-prose fix in `P13_S4_g.tex` line 208), **2** proofs needing repair (`res:P13.S4.R10.L7`, `res:P13.S4.R10`).
- **Build checks** (`build_section.py`, after final edit to each file):
  - `P13_S4_g_audit`: `OK`, `pages=20`, `undefined control sequences: 0`, `multiply defined labels: 0`, `overfull boxes > 10pt: 0 (max 9pt)`.
  - `P13_S4_h_audit`: `OK`, `pages=19`, `undefined control sequences: 0`, `multiply defined labels: 0`, `overfull boxes > 10pt: 2 (max 11pt)` (both pre-existing prose in `res:P13.S4.R10` Step 9).
  - `P13_S4_i_audit`: `OK`, `pages=24`, `undefined control sequences: 0`, `multiply defined labels: 0`, `overfull boxes > 10pt: 0 (max 7pt)`.

---

## Summary Table

| id | first Lean root | verdict | what differed | what changed |
| :--- | :--- | :--- | :--- | :--- |
| `res:P13.S4.R47.L1` | `GlobalTheory.T.exponent_datum_le_of_primePowerLatticeInclusion` | EXACT | — | — |
| `res:P13.S4.R47.L2` | `GlobalTheory.T.weylLattice_exact_exponent_block_cut` | EXACT | — | — |
| `res:P13.S4.R47.L3` | `Formalism.CohomologicalDescent.E.exIntervalLt_of_exCut` | EXACT | — | — |
| `res:P13.S4.R47.L4` | `GlobalTheory.T.sum_expansion'` | DEVIATION | Printed statement strengthened `AtPtsAlt` to pointwise `"every point p of every family"` and omitted `NumOk P W` (`"admissible at (p,j)"`). | Updated L115 to state the exact `ExponentSumStatement`: closed property on `\mathcal H`, eventually at points `p`, for pairs `(\mathsf P,\mathsf W)` admissible at `(p,j)`. (Proof proves the stronger pointwise claim so stays complete.) |
| `res:P13.S4.R47.L5` | `GlobalTheory.ExpTie.numSt_alt` | EXACT | — | — |
| `res:P13.S4.R47.L6` | `GlobalTheory.exponent_of_record_vs_formulas` | EXACT | — | — |
| `res:P13.S4.R47.L7` | `UpperTheory.ExcSet.sum_exponent_log_le` | EXACT | — | — |
| `res:P13.S4.R47.L8` | `GlobalTheory.T.small_estimate` | EXACT | — | — |
| `res:P13.S4.R47.L9` | `GlobalTheory.T.frame_statement_of_small_statement` | EXACT | — (Note: `SmallnessCondition` proved in `.L8` is passed inside proof, matching `.L3`/`.L6`/`.L7`/`.L12` with `ExCut`.) | Also clarified `y \in \mathcal O_{\LL}` in preceding unnumbered `Reads.place` convention prose (L208). |
| `res:P13.S4.R47.L10` | `GlobalTheory.T.galois_frame_compatibility_alt` | WRONG | Polynomial-reading twist power printed `tw(\sigma^{s_0})^k` instead of `a_0=1, a_{k+1}=\theta(\mathrm{pt}(v,k))\,\mathrm{tw}(\sigma^{s_0})^{k+1}` (`0\le k<N_j`); `(i)` omitted `\mu_\tau\in\N^{N_j}`. | Fixed reading formula in L223 (`a_0=1` and `a_{k+1}=\theta(\mathrm{pt}(v,k))\,\mathrm{tw}(\sigma^{s_0})^{k+1}`, `0\le k<N_j`) and added `\mu_\tau\in\N^{N_j}` in `(i)` (L225). |
| `res:P13.S4.R47.L11` | `GlobalTheory.T.model_statement_of_crystalline_chebotarev_frame_gal` | EXACT | — | — |
| `res:P13.S4.R47.L12` | `GlobalTheory.ExpTie.Asm.jexpU_le_jrec7` | EXACT | — | — |
| `res:P13.S4.R47` | `GlobalTheory.T.model_statement_of_crystalline_chebotarev_frame_gal` | DEVIATION | `(H4)(b),(c)` (`UpperTheory.GalS.CuspUAlt`) paraphrased `NcW y` (`TmW y ∧ y.mono0 ∧ SqW y`) inaccurately as `"tame, square-free and has N_y=0"`. (First root is `.L11`, covered by `Moreover`; main `(i)–(iii)` claim bridges to 2nd root `expSt_of_base_change_and_crystalline_lattices`.) | Defined condition `(\mathrm{NcW})` explicitly (`TmW`, `N_y=0`, `SqW` with threshold `\mathrm{thr}(w,a)`) in `(H4)(b)` and referenced `(\mathrm{NcW})` in `(H4)(c)` (L284). |
| `res:P13.S4.R07` | `GlobalTheory.BigOn.exponent_bound_of_unitaryThetaStandardTheorems_alt` | DEVIATION | Main conclusion omitted `∃ c_0`, `c_0 \le C(c) \land ConstBad c`, and `RecAt` from `ExponentStatement` (`ForallRecordObjects`), printing only the 8th root (`hasExpBound_at`) specialization. | Restored `ExponentStatement` (`ForallRecordObjects`) in L333 and preserved the proof's stronger unconditional version in the trailing `"In fact..."` sentence (L345). |
| `res:P13.S4.R08.D1` | `Formalism.L2.Indef.Tree.OnConst` | EXACT | — | — |
| `res:P13.S4.R08.L1` | `GlobalTheory.T.indexBoundParameterRequirements_eventually_family` | DEVIATION | Statement qualified `(Rw3)` with `"granted the input (Wt1) of rem:P13.S4.R08.ledger"`, whereas Lean `sizeRows_along`/`SizeRows` proves all 12 `(Rw1)–(Rw12)` unconditionally (the Ledger note is about the proof of `(Rw3)`). | Removed the conditional Ledger clause from L77 so `(Rw1)–(Rw12)` are stated unconditionally (proof L83 retains the `(Wt1)` step). |
| `res:P13.S4.R08.L2` | `GlobalTheory.IndexAssembly.pageLeaves` | EXACT | — | — |
| `res:P13.S4.R08.L3` | `Formalism.L2.Indef.Tree.OnPage.leafPage_of` | EXACT | — | — |
| `res:P13.S4.R08` | `GlobalTheory.BigOn.pageSt_alt` | EXACT | — | — |
| `res:P13.S4.R10.L1` | `Formalism.EigenvalueLevelCeiling.IdxMono` | EXACT | — | — |
| `res:P13.S4.R10.L2` | `Formalism.EigenvalueLevelCeiling.ThreeForms` | EXACT | — | — |
| `res:P13.S4.R10.L3` | `Formalism.EigenvalueLevelCeiling.LemmaGG` | EXACT | — | — |
| `res:P13.S4.R10.L4` | `Formalism.EigenvalueLevelCeiling.LocalConditionsWeightedAtPlace` | EXACT | — | — |
| `res:P13.S4.R10.L5` | `Formalism.EigenvalueLevelCeiling.primeBoundsExact` | EXACT | — | — |
| `res:P13.S4.R10.L6` | `Formalism.EigenvalueLevelCeiling.PlaceSum` | EXACT | — | — |
| `res:P13.S4.R10.L7` | `Formalism.EigenvalueLevelCeiling.OnExport2` | DEVIATION | Omitted real parameter `E_3`, hypothesis `(9) \sum_{w\in\mathrm{Tw}}\ell_w e_w(2/p_w^2)\le E_3`, and 3rd conclusion `\sum_{w\in\mathrm{Tw}}\ell_w (2e_w/p_w^2)\le E_3`. | Added `E_3`, `(9)`, and 3rd conclusion (L323–337); added Ledger remark `rem:P13.S4.R10.L7.ledger` after proof (plus `rem:P13.S4.R10.ledger` after `R10`'s proof for Step 8). Marked for proof repair. |
| `res:P13.S4.R10` | `Formalism.L2.Indef.Tree.on_core` | EXACT | Statement matches `on_core`. (Statement edit to `.L7` left Step 8 of `R10`'s proof missing `E_3` instantiation.) | Added Ledger remark `rem:P13.S4.R10.ledger` after `R10`'s proof; listed in `needs_proof_repair`. |
| `res:P13.S4.R10a.L1` | `GlobalTheory.Published.GlobalArtinReciprocity.rayClassFieldSt` | EXACT | — | — |
| `res:P13.S4.R10a.L2` | `GlobalTheory.LevelSeries.exists_denom` | EXACT | — | — |
| `res:P13.S4.R10a.L3` | `GlobalTheory.LevelSeries.series_bound` | EXACT | — | — |
| `res:P13.S4.R10a.L4` | `GlobalTheory.SerStd.untwRatS` | EXACT | — | — |
| `res:P13.S4.R10a.L5` | `GlobalTheory.SerStdTwist.seriesRatS_of_untwRatS` | EXACT | — | — |
| `res:P13.S4.R10a.L6` | `GlobalTheory.LevelSeries.serIntAt_record` | EXACT | — | — |
| `res:P13.S4.R10a.L7` | `GlobalTheory.T.unramified_descent_integral_forms_tower_cover` | EXACT | — | — |
| `res:P13.S4.R10a` | `GlobalTheory.seriesRatS_and_serInt_of_globalArtin` | EXACT | — | — |
| `res:P13.S4.R01.L1` | `GlobalTheory.BigOn.canonical_error_real` | EXACT | — | — |
| `res:P13.S4.R01.L2` | `GlobalTheory.T.onClauses_with_error_of_splitPart` | EXACT | — | — |
| `res:P13.S4.R01.L3` | `Formalism.L2.Indef.Tree.leafIndexU_of` | EXACT | — | — |
| `res:P13.S4.R01.L4` | `GlobalTheory.TraceClassRank.fillJ` | EXACT | — | — |
| `res:P13.S4.R01.L5` | `GlobalTheory.T.links2_of_single_index_twisted` | EXACT | — | — |
| `res:P13.S4.R01.L6` | `GlobalTheory.T.twistedPlacesBoundChain_twoRunChain` | EXACT | — | — |
| `res:P13.S4.R01` | `GlobalTheory.Fc.S0.ontoX_and_lamLow_of_unitaryGroupHypotheses'` | WRONG | `(H5)` printed neighbouring predicate `UpperTheory.GalN.Aw` (`pol` on all `Weil h`, `y.mono0 -> x=y`, `SplW`) instead of `UpperTheory.GalS.Aw` (`CuspUAlt`), and paraphrased `NcW` at `w\mid\ell` as `"tame, square-free and of monodromy zero"`. | Replaced `(H5)` away-from-`\ell` and above-`\ell` clauses with exact `UpperTheory.GalS.Aw` + `NcW` condition (using `\mathsf x,\mathsf y`, L300), aligning `(H5)` with `(H4)` of `R47`. |

---

## Lean Evidence for Every `DEVIATION` and `WRONG`

### 1. `res:P13.S4.R47.L4` — `DEVIATION` (`P13_S4_g.tex`)
- **First Lean root**: `GlobalTheory.T.sum_expansion'` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/SumExpStStatement.lean:11-12`):
  ```lean
  theorem _root_.GlobalTheory.T.sum_expansion' : _root_.GlobalTheory.ExpTie.ExponentSumStatement
  ```
- **Definition**: `GlobalTheory.ExpTie.ExponentSumStatement` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/ModelStatement.lean:24-25`) and `AtPtsAlt` (`ExportSt.lean:22-23`):
  ```lean
  def ExponentSumStatement : Prop := _root_.GlobalTheory.BigOn.AtPtsAlt fun Fm x _ i p =>
    ∀ j (P : Par) (W : Wts (Fm.D x i).what₂.Tau), Dict (Fm.L x i) j P W → NumOk P W →
      ∀ t w, LIncl (blk p j t) (lvlL p) (subZ p j t) w (W.JA P (Formalism.EigenvalueLevelCeiling.plc w))
  ```
- **What differed**: The earlier TeX had followed the 3rd Lean root `GlobalTheory.ExpTie.lIncl_sumExp` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/SumExpansionStatement.lean:107-109`), stating the result at *every* point `p` of every family and assuming only `Dict` (omitting `NumOk P W`). In TeX Conventions (c) & (e), `"admissible at (p,j)"` corresponds precisely to `Dict ∧ NumOk` and `"closed on \mathcal H: eventually at the points p"` corresponds to `AtPtsAlt`.
- **Edit & proof status**: Corrected L115 to state `ExponentSumStatement`. The existing proof proves the stronger pointwise claim (using only `Dict`), so the proof remains complete without repair.

---

### 2. `P13_S4_g.tex` L208 prose (`Reads.place`) — supporting fix
- **Lean definition**: `GlobalTheory.ExpFrame.Reads.place` (`Development/AbelianVarietyTheory/Definitions/Divisors/HasBlockOfOccurs.lean:150`):
  ```lean
  place : ∀ x : 𝓞 K, x ∈ w.asIdeal ↔ ‖e0 x‖ < 1
  ```
- **Edit**: Added `"for y\in\mathcal O_{\LL}"` to `"|e_0(y)|<1\iff y\in w"` at L208.

---

### 3. `res:P13.S4.R47.L10` — `WRONG` (`P13_S4_g.tex`)
- **First Lean root**: `GlobalTheory.T.galois_frame_compatibility_alt` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/GaloisAtPlaceOfAutomorphicAtPlace.lean:168-169`):
  ```lean
  theorem _root_.GlobalTheory.T.galois_frame_compatibility_alt : ... → _root_.GlobalTheory.ExpTie.SmallnessCondition → _root_.GlobalTheory.ExpTie.GaloisStatement
  ```
- **Underlying definitions**:
  - `GaloisStatement` (`SmallnessCondition.lean:34`) is `InRangeAlt fun _ _ _ _ p j P W w => GalAt p j P W w`.
  - `GalSide` (`Development/AbelianVarietyTheory/Definitions/Divisors/HasBlockOfOccurs.lean:244-256`) asserts `Fn.Reads P.Nr (sysOf P.Nr pt θ) ...`.
  - `FrobNorm.Reads` (`HasBlockOfOccurs.lean:231-233`):
    ```lean
    (cp (σ ^ (Fn.sgn : ℤ))).reverse = Formalism.L2.Col.heckePolyOf n (Ideal.absNorm (Fn.lab P).asIdeal)
      fun k => θ P k * ((Fn.tw (σ ^ (Fn.sgn : ℤ)) : (Qbar l)ˣ) : Qbar l) ^ k
    ```
  - `heckePolyOf` (`Formalism/LocalToGlobal/Columns/HeckeSp.lean:504-505`) sums over `i ∈ Finset.range (n + 1)` using `a i`.
  - `sysOf` (`HasBlockOfOccurs.lean:239-240`, with `sysOf_zero`/`sysOf_succ` at L263-270):
    ```lean
    def sysOf {Pl I : Type} (n : ℕ) (pt : Pl → Fin n → I) (θ : I → Qbar l) (P : Pl) (k : ℕ) : Qbar l :=
      if h : 1 ≤ k ∧ k ≤ n then θ (pt P ⟨k - 1, by omega⟩) else 1
    ```
    Hence at `i = 0`, the input to `heckePolyOf` is `1 * tw(...)^0 = 1`; at `i = k + 1` (`0 ≤ k < N_j`), it is `θ(pt(v,k)) * tw(σ^{s_0})^{k+1}`, NOT `θ(pt(v,k)) * tw(σ^{s_0})^k` as previously printed! Also `GalSide` L247 binds `(mu : ι → ℕ → ℕ)` with `(∀ τ, Antitone (res P.Nr (mu τ)))`.
- **Edit & proof status**: Updated L223 (`a_0=1` and `a_{k+1}=\theta(\mathrm{pt}(v,k))\,\mathrm{tw}(\sigma^{s_0})^{k+1}` for `0\le k<N_j`) and L225 (`\mu_\tau\in\N^{N_j}`). Proof points to Ledger entry (7), so remains valid. (Note: `SmallnessCondition` from `.L8` is discharged inside the proof at L233, matching `.L9`.)

---

### 4. `res:P13.S4.R47` — `DEVIATION` (`P13_S4_g.tex`)
- **Lean roots & structure**:
  - 1st root on `\Lean`: `GlobalTheory.T.model_statement_of_crystalline_chebotarev_frame_gal` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/ModelStOfFramesStatement.lean:12-13`, matching the `Moreover` assertion at L296, which is `res:P13.S4.R47.L11`).
  - 2nd root: `GlobalTheory.T.expSt_of_base_change_and_crystalline_lattices` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/ExponentBoundOfUnitaryThetaStandardTheorems.lean:38-39`, type `GlobalTheory.BigOn.ExponentStatement` = `R07`), derived in TeX via the intermediate `(i)–(iii)` closed property from `L4, L5, L7, L11, L12`.
- **Lean evidence for `(H4)`**:
  - `(H4)` is `UpperTheory.GalS.CuspUAlt` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/WeightsConj.lean:50-54`), using `IsGalUAlt` (L31-44), `NiceAlt` (L21-22), `LocalConditionsAbovePrime` (L23-30), and `UpperTheory.GalS.Aw` / `NcW` / `TmW` / `SqW` (`Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/TypeConditions/WeightsConj.lean:18-34`):
    ```lean
    def TmW (y : WD h) : Prop :=
      ∀ σ : G E Ω, (∀ z : Ω, z ≠ 0 → A.valuation (σ z / z - 1) < 1) → y.inePol σ = (X - 1) ^ y.lpDim
    def SqW (y : WD h) : Prop :=
      ∀ γ ∈ Ine (F := E) A, ((Ine (F := E) A : Subgroup (G E Ω)) : Set (G E Ω)) ⊆
          closure ((Subgroup.closure (insert γ {σ : G E Ω | ∀ z : Ω, z ≠ 0 → A.valuation (σ z / z - 1) < 1}) : Subgroup (G E Ω)) :
            Set (G E Ω)) →
        ∀ z : ℂ, thr w y.lpDim ≤ (y.inePol γ).rootMultiplicity z → z ^ (normV w - 1) = 1
    def NcW (y : WD h) : Prop := TmW y ∧ y.mono0 ∧ SqW y
    structure Aw (x y : WD h) : Prop where
      dim : x.lpDim = y.lpDim
      unr : y.unr → x = y
      ine : NcW y → ∀ g : ↥(Weil h), deg g = 0 → x.charPol g = y.charPol g
      mono : NcW y → x.mono0
    ```
  - `thr` (`Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/TypeConditions/Transported.lean:11-12`):
    ```lean
    def thr {E : Type} [Field E] [NumberField E] (w : HeightOneSpectrum (𝓞 E)) (n : ℕ) : ℕ :=
      if ∃ p : ℕ, p.Prime ∧ w ∈ placesOver E p ∧ (placesOver E p).ncard = Module.finrank ℚ E ∧ (n = 1 ∨ 16 * n ^ 2 < p) then 2 else 1
    ```
- **What differed & edit**: `(H4)(b),(c)` previously summarized `NcW y` inaccurately as `"tame, square-free and has N_y=0"`. Defined `(\mathrm{NcW})` explicitly in `(H4)(b)` and referenced `(\mathrm{NcW})` in `(H4)(c)` (L284). Proof stays valid.

---

### 5. `res:P13.S4.R07` — `DEVIATION` (`P13_S4_g.tex`)
- **First Lean root**: `GlobalTheory.BigOn.exponent_bound_of_unitaryThetaStandardTheorems_alt` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/ExponentBoundOfUnitaryThetaStandardTheorems.lean:20-34`), whose conclusion is `GlobalTheory.BigOn.ExponentStatement`.
- **Lean definition**: `ExponentStatement` & `ForallRecordObjects` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/ExportSt.lean:27-30, 43`), `ConstBad` (`ONPage.lean:31`), `RecAt` (`SingleIndexPlacesAreTwisted.lean:90-91`):
  ```lean
  def ForallRecordObjects (Q : ...) : Prop :=
    Closed FamHyp fun Fm _ => ∃ c0 : ℝ, ∀ c : OnConst, c0 ≤ c.C → OnPage.ConstBad c →
      _root_.GlobalTheory.BigTop.EventuallyAtPoints Fm fun x hx i p => More p → ∀ (r : TwoRuns p.T p.P.Gp) (O : Obj p c), RecAt p (Fm.parT x hx i) r O → Q Fm x hx i p c O
  def ExponentStatement : Prop := _root_.GlobalTheory.BigOn.ForallRecordObjects fun _ _ _ _ p _ O => ∀ C CH, HasExpBound ((R2 p).num (F2 p) C CH) O
  ```
- **What differed & edit**: The previous TeX omitted `∃ c_0`, the conditions `c_0 ≤ C(c)` and `ConstBad c` (`14 ≤ C_{b,1}(c)`, `66 C(c) + 4 ≤ C_{b,2}(c)`), and `RecAt` (putting the unconditional `hasExpBound_at` strengthening first). Restored the exact `ExponentStatement` quantifier structure at L333 and kept the proof's stronger unconditional claim as the `"In fact..."` sentence at L345. Proof L353–356 already covers both `c_0 = 0` and arbitrary `c` / four identities.

---

### 6. `res:P13.S4.R08.L1` — `DEVIATION` (`P13_S4_h.tex`)
- **First Lean root**: `GlobalTheory.T.indexBoundParameterRequirements_eventually_family`, equal to `GlobalTheory.OntoSizeRows.sizeRows_along` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/IndexBoundParameterRequirementsEventuallyFamily.lean:109-134`):
  ```lean
  theorem sizeRows_along : Closed FamHyp fun Fm _ => ∃ x0 : ℝ, ∀ (x : ℝ) (hx : Fm.x1 < x), x0 ≤ x → ∀ ι : Fm.Ix x,
      GlobalTheory.IndexAssembly.SizeRows (Fm.parT x hx ι) (Fm.ex x hx ι).kap_def
  ```
- **Definition**: `SizeRows` (`Development/AbelianVarietyTheory/Proofs/FoundationProofs/ThreeLeScaleOfPowBound.lean:21-27`) conjoins all twelve size rows `(Rw1)–(Rw12)` unconditionally; `sizeRows_at` (line 34) proves `(Rw3)` internally using `two_pi_mul_weightLength_le_maxWeightDegree_sq`.
- **What differed & edit**: TeX previously stated `"it satisfies (Rw3) granted the input (Wt1) of \cref{rem:P13.S4.R08.ledger}"` inside the lemma statement (making the lemma itself conditional on a Ledger remark, even though `res:P13.S4.R08` invokes it for unconditional `(Rw1)–(Rw12)`). Removed that conditional clause from L77; the proof (L83) still invokes `(Wt1)` via `rem:P13.S4.R08.ledger`.

---

### 7. `res:P13.S4.R10.L7` (and `res:P13.S4.R10` Step 8) — `DEVIATION` (`P13_S4_h.tex`, `needs_proof_repair`)
- **First Lean root**: `Formalism.EigenvalueLevelCeiling.OnExport2` (`Formalism/MirabolicMackeyTheory/MirabolicMackeyProofs/LocalConditionsGlobalForm.lean:14-45`), proved by `onExport2_of` / `local_conditions_global_form`:
  ```lean
  def OnExport2 : Prop :=
    ...
    (δq E3 : ℝ), 0 < δq →
    ...
    (∀ w ∈ S, ∑ j, (ε0 w j + ε0 (conjPl w) j) ≤ 2 / (plc w : ℝ) ^ 2) →
    ...
    ∑ w ∈ S, lw w * ((ramw w : ℝ) * (2 / (plc w : ℝ) ^ 2)) ≤ E3 →
      ... ∧ ... ∧
      ∑ w ∈ S, lw w * (2 / ellw w ^ 2) ≤ E3
  ```
- **What differed & edit**: The TeX statement omitted the real variable `E_3`, hypothesis `(9) \sum_{w\in\mathrm{Tw}}\ell_w e_w(2/p_w^2)\le E_3`, and third conclusion `\sum_{w\in\mathrm{Tw}}\ell_w\frac{2e_w}{p_w^2}\le E_3` (where `2/\ell_w'^2 = 2e_w/p_w^2` by `RamBasic`, `Formalism/MirabolicMackeyTheory/StatementT.lean:27`). Added `E_3`, `(9)`, and the third conclusion (L323–337).
- **Proof repair needed**:
  1. `res:P13.S4.R10.L7`: Printed proof ends after conclusion 2 (`L347`), omitting the 1-line deduction of conclusion 3 from `(9)`. Added Ledger remark `rem:P13.S4.R10.L7.ledger` after `\end{proof}`.
  2. `res:P13.S4.R10` (statement `EXACT` vs `on_core`): In Lean (`Formalism/LocalToGlobal/IndefiniteForms/IndefiniteTree/ExampleSatisfiesConditionsAtFive.lean:787-795`), `on_core` instantiates `local_conditions_global_form` with `E3 = ∑ w ∈ S.Tw, lw w * ((ramw w : ℝ) * (2 / (plc w : ℝ) ^ 2))` and `le_rfl` for `(9)`. Step 8 of `res:P13.S4.R10`'s printed proof (`L394–397`) applies `res:P13.S4.R10.L7` without specifying `E_3` or `(9)`. Added Ledger remark `rem:P13.S4.R10.ledger` after `R10`'s `\end{proof}`.

---

### 8. `res:P13.S4.R01` — `WRONG` (`P13_S4_i.tex`)
- **First Lean root**: `GlobalTheory.Fc.S0.ontoX_and_lamLow_of_unitaryGroupHypotheses'` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/SurjectiveAndLowWeightOfUnramifiedExponents.lean:16-29`), taking the bundled structure `_root_.GlobalTheory.Fc.S0.UnitaryGroupThirdPlaceHypotheses` and concluding `_root_.GlobalTheory.BigOn.SurjectiveOntoX ∧ _root_.GlobalTheory.BigTop.LambdaLowerBound₂`. The 9th root on `\Lean` is `GlobalTheory.BigOn.ontoX_of_hypotheses_alt_alt` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/OntoXOfPrints.lean:28-46`), which takes `(H1)–(H12)` separately and concludes `SurjectiveOntoX` (as already explained in `rem:P13S4i-R01-lean`, along with `DIVinN Fm`, `C_0`, and `2e_w/p_w^2`).
- **What differed**: Hypothesis `(H5)` in Lean is `_root_.UpperTheory.GalS.CuspUAlt` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/WeightsConj.lean:50-54`), which uses `UpperTheory.GalS.Aw` (`TypeConditions/WeightsConj.lean:29-34`) and `NcW` (`TmW ∧ mono0 ∧ SqW`) — identical to `(H4)` of `R47`. Instead, L300 of `P13_S4_i.tex` printed the neighbouring predicate **`UpperTheory.GalN.Aw`** (`Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/StringRepresentations/WeightsConj.lean:20-25`):
  ```lean
  structure Aw (x y : WD h) : Prop where
    pol : ∀ g : ↥(Weil h), x.charPol g = y.charPol g
    n0 : y.mono0 → x = y
    spl : ∀ (u : WD h) (c : G E Ω → ℂ) (t : ℕ), ∀ γ ∈ Ine (F := E) A,
      ((y.lpSum u).inePol γ).rootMultiplicity (c γ) ≤ t → SplW c t (y.lpSum u) → SplW c t (x.lpSum u)
  ```
  and also paraphrased `NcW` above `\ell` as `"tame, square-free and of monodromy zero"`.
- **Edit & proof status**: Replaced `(H5)` away-from-`\ell` and above-`\ell` clauses with exact `UpperTheory.GalS.Aw` and `(\mathrm{NcW})` (using `\mathsf x,\mathsf y` for Weil–Deligne classes to avoid colliding with fixed-letter `$x$`). The printed proof (L322) invokes `res:P13.S4.R07` (`R47`), which already requires `GalS.CuspUAlt`, so this edit aligns the proof as well.
