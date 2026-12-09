# N3 Sample-Audit Repair Report: `P7_S6_c`

Target flagged in `paper/tex/reviews/audit_N3_sample.md`: `res:P7.S6.R15` (verdict `NOT CHECKED`; first Lean root `GlobalTheory.T.period_entries_tie_and_level_valuations_at_built`). All 72 Lean declarations on `res:P7.S6.R15`'s `\Lean` line and proof pointers were checked via `rhq.py sig` (`72/72` present), and every item `(i)` through `(viii)` (statements, referenced predicates/structures, and proofs) was audited line by line against Lean via `rhq.py src`.

## FIXES APPLIED

### 1. Decisive resolution of item `(iii)` (`PeriodClassSumWeyl`, `DGamDef`, `V0`) and `res:P7.S6.R15.L2`~(a)
- **Lean findings:**
  - `Formalism.MainNotions.WeightDegreeSizes.PeriodClassSumWeyl D` (`res:P14.S4.D18`) carries both `DGamDef D` and `F ∈ D.what₂.V0 D.what₂.mu0` as hypotheses.
  - At `D = D(w, Z) = TC.rec7 I l Z`:
    - `DGamDef D` **is automatic**: in `GlobalTheory.Mem.Col2.TC.chIn`, every `(u, a)` has the same `DG := DGam B.fields.E B.R` (so `(D.chTw u μ).DGam = (D.mem D.u₀).C.DGam` holds definitionally), and `l.ch u' μ'` supplies `dvd_DGam` for all stabilisers.
    - `F ∈ V_0(μ_0)` **is NOT automatic** for `F ∈ Mtilde μ_0`: `GlobalTheory.Mem.RowsRest` provides an arbitrary lattice `Mtilde μ` and self-adjoint idempotent `eOp μ` with `V0 μ = LinearMap.range (D.eOp μ)` and no inclusion `Mtilde μ_0 ⊆ V0 μ_0`.
  - **Crucially, neither `DGamDef D` nor `F ∈ V_0(μ_0)` is used** in either Lean's proof or the paper's proof: `GlobalTheory.PerQ.RowInt.ref` and `Formalism.MainNotions.RT.PeriodPointConditions.PerDec0At` hold for all `F ∈ (D.what₂.Mtilde D.what₂.mu0).carrier`, and `GlobalTheory.PerRed.admissiblePeriodZero_of_classPeriodDecomposition` begins with `intro _hD u x hx F hFM _hFV`, discarding both hypotheses completely (at the base tuple `μ_0`, `stabMap_inj` embeds `Γ^P_c` directly into `Stab_m(til c)`, whose order divides `(D.mem u).C.DGam` without `DGamDef`).
- **Fixes in `P7_S6_c.tex`:**
  - `res:P7.S6.R15.L2`~(a): upgraded the statement from an informal remark to explicitly state the unconditional conclusion (without assuming `(D_Γ)` or `F ∈ V_0(μ_0)`), followed by "; in particular, the period row at the base tuple (`res:P14.S4.D18`) holds at `P`" (already proved by `L2`~(a)'s existing proof), closing the formal implication `L2`~(a) `⇒` `R15`~(iii).
  - `res:P7.S6.R15`~(iii): explicitly noted "(only~(R0) is used here)", "(without assuming `(D_Γ)` or `F ∈ V_0(μ_0)`)", and "; in particular, the predicate of `res:P14.S4.D18` (which imposes the unused hypotheses `(D_Γ)` and `F ∈ V_0(μ_0)`) holds at `D`". Updated the proof of `(iii)` and `rem:P7.S6.R15.cmp`~(2) accordingly.

### 2. Full item-by-item audit of `(i)`–`(viii)` and proofs of `res:P7.S6.R15`
- **Item `(i)` (`Conclusion6`, `formsMap_at_every_trueColumnMember`):** Statement matches `Conclusion6` clause-by-clause. **Proof bug fixed:** the proof of `(i)` stated that the true weights of the base are `λ_m(τ)` and `sg(τ)` "shifted by the common constant `m (t+1)/2`", with the wrong sign; Lean (`trueWeight_lastStep_trueColumns`, `trueRowWeight_trueColumns`) shifts by `-m (t+1)/2` (`t` is odd). Repaired to `-m (t+1)/2`.
- **Item `(ii)` (`TwistedPointIntegral`, `twistedPointIntegral_of_TC_ok`, `lowerTieTwAt_all`):** Verified exact (proves the stronger all-tuples statement and explicitly implies `res:P14.S4.D17`; proof via `L14`, `L7`, `L4`~(b) complete).
- **Item `(iv)` (`TwistedPeriodAdmissible`, `twistedPeriodAdmissible_of_rowInt`):** Statement matches Lean verbatim. In the proof of `(iv)`, removed the redundant premise "and assume `(D_Γ)` (the hypothesis of the predicate)" before applying `res:P7.S6.R15.L2`~(b), which itself proves the implication under `(D_Γ)`.
- **Item `(v)` (`colsTiedSym_chiFin0`, `TiePt`, `RealTied`, `ChiFin0`):** Statement and proof verified exact against `colsTiedSym_chiFin0`, `formsTiedSym_chi_zero_finite`, `unipotent_type_character_finite_order`, `RealTied` (`cdScale`, `dsig`, `dsig_all`, `vol`), and `ChiFin0` (modulo the honestly retained Ledger items `(1)`–`(2)` for `L15`/`L17`).
- **Item `(vi)` (`closing_true_cols`, `trueColumns_row_sharp_bounds`, `Conclusion5Sharp`, `TwistedColumnBoundAtT`):** Clarified the statement to refer explicitly to `res:P7.S6.R12`~(a),~(b) and add "(in particular, for every division datum of `D`, the predicates of `res:P14.S4.D20,res:P14.S4.D21` hold at `(D,u)` for `tw`)", matching `closing_true_cols` and the proof of `(vi)`.
- **Item `(vii)` (`referenceChainEvaluation_bundlePoints_overColumns`, `row_aPtTw_of_overCols`, `row_aPer0_of_overCols`, `row_aPerTw_of_overCols`, `row_tie_of_overCols`, `row_level_valuations`):** Specified bundle type `Bd` and linkage `Lk` ("row for `(Q, Lk)`", viewed as independent of the raw selection), and rewrote sub-clause `(6)` to state the pointwise condition at `(D', O)` directly (`res:P14.S4.D20` and `res:P14.S4.D21` for the division datum and twisted forms of `O`, matching `LevelPrimeColumnValuationsClosed` and `objAt`). Verified `W3`, `EvC`, `Row0`, and the totality equivalence for `x_0 > x_F` in `(5)` (`RealPlaceSecondLayerConditions`).
- **Item `(viii)` (`period_entries_tie_and_level_valuations_at_built`, `six_rows_at_member_alt`, `overCols_goodE`, `colView_of_built`, `largeBaseProperty_true`):** Clarified that each of the six properties of `(vii)` is a row on large bases for `(K^x_P, Built(S), Good(S), Lk)` (the slot property "is a row for `(·, Lk)`" holds in the sense of `res:P14.S4.O00a`~(3)) with the trivial slot as witness `R`, and clarified in the proof of `(viii)` and `rem:P7.S6.R15.cmp`~(1) that specialising to the bundle type of automorphic realisations (`BundleCondition`) gives the first Lean root.

### Verbatim `rhq.py` excerpts

```lean
[theorem] GlobalTheory.T.period_entries_tie_and_level_valuations_at_built  (Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/SixRowsAtMemberStatement.lean:12-13, dom=3239)
    12| theorem _root_.GlobalTheory.T.period_entries_tie_and_level_valuations_at_built : ∀ (𝒮 : Slots) (Lk : LkT _root_.GlobalTheory.Fc.BundleCondition), (Lg1 KPx (IsBuiltE 𝒮) (IsGoodE 𝒮) fun S => PeriodEntriesOverColumns.ReferenceChainEvaluationAtBundlePoints S Lk) ∧ (Lg1 KPx (IsBuiltE 𝒮) (IsGoodE 𝒮) fun S => PeriodEntriesOverColumns.TwistedPointAtBundlePoints S Lk) ∧ (Lg1 KPx (IsBuiltE 𝒮) (IsGoodE 𝒮) fun S => PeriodEntriesOverColumns.PeriodAtZeroAtBundlePoints S Lk) ∧ (Lg1 KPx (IsBuiltE 𝒮) (IsGoodE 𝒮) fun S => PeriodEntriesOverColumns.TwistedPeriodAtBundlePoints S Lk) ∧ (Lg1 KPx (IsBuiltE 𝒮) (IsGoodE 𝒮) fun S => PeriodEntriesOverColumns.Row_tie S Lk) ∧ (Lg1 KPx (IsBuiltE 𝒮) (IsGoodE 𝒮) fun S => AllBundlePointProperties.LevelPrimeColumnValuationsAtBundlePoints S Lk) := by
    13|   first | exact @_root_.GlobalTheory.Fc.six_rows_at_member_alt | exact _root_.GlobalTheory.Fc.six_rows_at_member_alt | (intros; apply _root_.GlobalTheory.Fc.six_rows_at_member_alt <;> assumption)
```

```lean
[def] Formalism.MainNotions.WeightDegreeSizes.PeriodClassSumWeyl  (Formalism/SharpRestriction/Divisibility/WeightDegreeSizes.lean:723-727, dom=1)
   723| def PeriodClassSumWeyl (D : D7) : Prop :=
   724|   DGamDef D → ∀ u, ∀ x ∈ (D.fm u).ptLat.L, ∀ F ∈ (D.what₂.Mtilde D.what₂.mu0).carrier, F ∈ D.what₂.V0 D.what₂.mu0 →
   725|     ∃ y : D.what₂.LL, D.what₂.embLL y = (D.mem u).P.period ((D.fm u).ptEmb x) ((D.eMt u).symm F) ∧
   726|       ∀ w : D.what₂.places.Pl, y = 0 ∨ -ur D w (vDG D u w) ≤ (vAdd (D.plEq w) y : ℝ)
```

```lean
[def] Formalism.BasicNotions.DGamDef  (Formalism/LocalRingCardinality/DataErr.lean:74-76, dom=2)
    74| def DGamDef (D : D7) : Prop :=
    75|   ∀ u μ, GamMult D (D.chTw u μ).DGam ∧ (D.chTw u μ).DGam = (D.mem D.u₀).C.DGam
```

```lean
[structure] GlobalTheory.PerQ.RowInt  (Development/AbelianVarietyTheory/Definitions/GlobalTwisting/LowerTieTwAt.lean:80-83, dom=1)
    80| structure RowInt (Z : TC.Later B (I.cols l)) : Prop where
    81|   ref : ∀ u, ∀ F ∈ ((I.rec7 l Z).what₂.Mtilde (I.rec7 l Z).what₂.mu0).carrier, RowVal I l u I.mu0 (((I.rec7 l Z).eMt u).symm F)
    82|   tw : ∀ u (a : (I.rec7 l Z).what₂.Tup), ∀ F ∈ ((I.rec7 l Z).what₂.Mtilde a).carrier, RowVal I l u a (((I.rec7 l Z).eMtTw u a).symm F)
```

```lean
[theorem] GlobalTheory.PerRed.admissiblePeriodZero_of_classPeriodDecomposition  (Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/AdmissiblePeriodZeroOfClassPeriodDecompositionAl.lean:196-240, dom=10)
   196| theorem admissiblePeriodZero_of_classPeriodDecomposition {D : D7} (h : ∀ u, Formalism.MainNotions.RT.PeriodPointConditions.PerDec0 D u) : Formalism.MainNotions.WeightDegreeSizes.PeriodClassSumWeyl D := by
   197|   classical
   198|   intro _hD u x hx F hFM _hFV
   199|   obtain ⟨Ch, chOf, T, hT⟩ := h u
   200|   choose y hy hyv using hT x hx F hFM
   201|   have hcard : ∀ c, Nat.card ((D.fm u).stabilizer₂ c) ≠ 0 := fun c => Nat.card_pos.ne'
   202|   have hdvd : ∀ c, Nat.card ((D.fm u).stabilizer₂ c) ∣ (D.mem u).C.DGam := fun c =>
   203|     dvd_trans (Subgroup.card_dvd_of_injective _ ((D.fm u).stabMap_inj c))
   204|       ((D.mem u).C.dvd_DGam D.R.m le_rfl _)
```

```lean
[theorem] GlobalTheory.Mem.Col2.TC.trueWeight_lastStep_trueColumns  (Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/BranchingNormIdentityTrueColumnsMembers.lean:20-30, dom=1)
    20| theorem trueWeight_lastStep_trueColumns {B : Base} {X : PreX B.toPre} (I : TC B X) (l : I.Laws) (Z : TC.Later B (I.cols l)) (u : B.Word)
    21|     (τ : (I.rec7 l Z).what₂.Tau) : Formalism.MainNotions.product_first_zeroth_parts.lamTr (I.rec7 l Z) u τ = B.wts.lamTrue u B.R.m τ := by
    22|   have h := cTw_eq_mul B
    23|   show Formalism.MainNotions.product_first_zeroth_parts.wSh (Examples₂.lamOf (B.hcW u τ) B.R.m) (Formalism.MainNotions.product_first_zeroth_parts.cTw B.R) =
    24|     Formalism.L2.Col.shiftW (Examples₂.lamOf (B.hcW u τ) B.R.m) (-((B.R.m : ℤ) * (((B.R.t + 1) / 2 : ℕ) : ℤ)))
```

```lean
[theorem] GlobalTheory.LvT.Built.TrueCols.closing_true_cols  (Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/ClosingTrueCols.lean:12-14, dom=2366)
    12| theorem closing_true_cols : ∀ {B : Base} {X : PreX B.toPre} (I : TC B X), I.Ok → ColIn.JetsIn I → GlobalTheory.LvT.WtSign.BaseSigns B → ∀ (l : I.Laws) (Z : TC.Later B (I.cols l)) (l0 : I.Law0 l) (Y : DivX (I.rec7 l Z)) (u : (I.rec7 l Z).what₂.Word), Formalism.MainNotions.product_first_zeroth_parts.Conclusion5Sharp (I.rec7 l Z) u ∧ Formalism.L2.G.Adm2InU.TwistedColumnBoundAtT Y (I.tw l l0 Z) u := by
    13|   intro B X I hOk hJ hS l Z l0 Y u
    14|   exact GlobalTheory.T.trueColumns_row_sharp_bounds B X I hOk hJ hS l l0 Z Y u
```

### Compilation check
`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P7_S6_c.tex" --name P7_S6_c_n3`:
- `OK  P7_S6_c_n3  pages=37`
- `undefined control sequences: 0`
- `multiply defined labels: 0`
- `Missing character` lines in `main.log`: `0`
- Non-ASCII characters in `P7_S6_c.tex`: `0`
- All 68 unique referenced labels resolve in `P7_S6_c.tex` or `label_index.tsv`.

## CHANGED OR ADDED RESULTS
res:P7.S6.R15.L2
res:P7.S6.R15
rem:P7.S6.R15.cmp

## LEDGER REMARKS
- Retained unchanged: `res:P7.S6.R15.Ledger` (honestly records the two remaining open sub-engines behind the structural outlines of `res:P7.S6.R15.L15` (`formsTiedSym_std`, dom 174) and `res:P7.S6.R15.L17` (`colsTiedSym_std`, dom 417), entering clauses `(i)`, `(v)`, `(vii)`–`(viii)` of `res:P7.S6.R15`).
