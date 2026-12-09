# Independent Blind-Unfolding Referee Report of N3 Repair: `P7_S6_c`

- **File audited:** `E:/Riemann Hypothesis/paper/tex/sections/P7_S6_c.tex`
- **Audit trigger:** `E:/Riemann Hypothesis/paper/tex/reviews/audit_N3_sample.md` (`res:P7.S6.R15`, verdict `NOT CHECKED`)
- **Blind unfolding notes (written strictly before reading `.tex`, `.n3_repair.md`, `.evidence.md`, or `audit_N3_sample.md`):** `E:/Riemann Hypothesis/paper/tex/build/scratch_ref_n3_P7_S6_c/blind_lean_notes.md`
- **Results audited:** `res:P7.S6.R15.L2`, `res:P7.S6.R15`, `rem:P7.S6.R15.cmp` (3 results)
- **Compilation:** `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P7_S6_c.tex" --name P7_S6_c_n3ref` -> `OK  P7_S6_c_n3ref  pages=37`, `0` undefined control sequences, `0` multiply defined labels, `0` `"Missing character"` lines in `main.log`, `0` raw non-ASCII characters in `P7_S6_c.tex`, `68/68` referenced labels resolved, `1` Ledger remark (`res:P7.S6.R15.Ledger`).

---

## STATEMENT AUDIT

Verdicts below describe the repairer's text **before** referee fixes.

| Label | Verdict (pre-fix) | Severity | Summary & Referee Action |
|---|---|---|---|
| `res:P7.S6.R15.L2` | **DEVIATION** | minor (2) | Part `(b)` is EXACT against `GlobalTheory.T.admissiblePeriodTwists_reduction_placeTuples` / `PerDecTw` / `TwistedPeriodAdmissible`. Part `(a)` is mathematically true and cleanly implies `PeriodClassSumWeyl` (`res:P14.S4.D18`), but its hypothesis uses an abstract `(CD1)--(CD2)` family `pc_c : W_row × M_t → ℂ` (matching `PerDecTw`) rather than Lean's first root `GlobalTheory.PerRed.admissiblePeriodZero_of_classPeriodDecomposition`, which takes `∀ u, PerDec0 D u` (a `FormsTiedSym` witness deriving `(CD1)` on `ptC × M_t` via `petersson_eq_sum_restrict`), and this reorganization was not noted in `L2` itself; also, `L2`~(a)'s proof kept the stale closing sentence `"This is the period row at the base tuple."` after the statement was upgraded to the stronger unconditional conclusion. **Repaired in place:** added a parenthetical sentence at the end of `L2` explaining the `PerDec0` vs abstract `(CD1)--(CD2)` relationship (pointing to `rem:P7.S6.R15.cmp`~(3)), and updated the closing sentence of `L2`~(a)'s proof. |
| `res:P7.S6.R15` | **EXACT** | none | Independently verified all eight items `(i)`–`(viii)` against their Lean theorems (`aux_of_ok_of_pins`/`Conclusion6`, `twistedPointIntegral_of_TC_ok`/`TwistedPointIntegral`, `periodAdmissible_of_integralPeriodRows`/`PeriodClassSumWeyl`, `twistedPeriodAdmissible_of_rowInt`/`TwistedPeriodAdmissible`, `colsTiedSym_chiFin0`/`RealPlaceSecondLayerConditions`/`RealTied`/`ChiFin0`, `closing_true_cols`/`Conclusion5Sharp ∧ TwistedColumnBoundAtT`, the six `*_of_overCols` theorems, and `period_entries_tie_and_level_valuations_at_built`/`six_rows_at_member_alt`). All 66 declarations on `\Lean` verified present (`rhq.py sig`). Item `(iii)` decisively resolves the N3 flag on `DGamDef` and `F ∈ V_0(μ_0)`. Item `(vii)` accurately records bundle type `Bd`, linkage `Lk`, `W3`, the `x_0 > x_F` totality equivalence in `(5)`, and both clauses `(D20)` and `(D21)` in `(6)`. Item `(viii)` accurately matches `Lg1 KPx (IsBuiltE 𝒮) (IsGoodE 𝒮)` with trivial witness `R = True` and notes the `BundleCondition` specialization of the first Lean root. |
| `rem:P7.S6.R15.cmp` | **EXACT** | none | No Lean root; every factual claim in `(1)`–`(5)` was independently checked against Lean: `BundleCondition` specialization of `period_entries_tie_and_level_valuations_at_built`; omission of `l_0` in `(i),(iii),(v)` and pins in `(ii),(vi)`; automatic `DGamDef` at `D(w,Z)` (`TC.chIn`, `recChain_DGam_eq`, `TC.Laws.ch`) vs non-automatic `F ∈ V_0(μ_0)` (`RowsRest.Mtilde` vs `RowsRest.eOp`, `Data.V0`); discarding of both hypotheses in `admissiblePeriodZero_of_classPeriodDecomposition`; all-places integrality in `PerTwClose.perDecTwT_of_std`; and `colsTwPTiedS_std` (`dom=281`). |

### Verbatim `rhq.py` Excerpts (Statement Audit)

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
[def] Formalism.MainNotions.RT.PeriodPointConditions.PerDec0  (Formalism/SharpRestriction/Divisibility/StatementFT/PeriodPointConditions.lean:31-33, dom=1)
    31| def PerDec0 (D : D7) (u : D.what₂.Word) : Prop :=
    32|   ∃ (Ch : ℕ → Type) (chOf : ∀ i, (D.mem u).C.cls i → Ch i) (T : Formalism.L2.Forms.FormsTiedSym D u Ch chOf), PerDec0At T

[def] Formalism.MainNotions.RT.PeriodPointConditions.PerDecTw  (Formalism/SharpRestriction/Divisibility/StatementFT/PeriodPointConditions.lean:37-43, dom=1)
    37| def PerDecTw (D : D7) (Dx : DivX D) (T : TwForms D) (u : D.what₂.Word) (μ : D.what₂.Tup) : Prop :=
    38|   ∃ pc : (T.fm u μ).clsP → (D.PTw u μ).Wrow → (D.PTw u μ).Mt → ℂ,
    39|     (∀ z F, (D.PTw u μ).period z F = ∑ c, ((Nat.card ((T.fm u μ).stabilizer₂ c) : ℕ) : ℂ)⁻¹ * pc c z F) ∧
    40|     ∀ x ∈ (T.fm u μ).ptLat.L, ∀ F ∈ (D.what₂.Mtilde μ).carrier, ∀ c,
    41|       ∃ y : D.what₂.LL, D.what₂.embLL y = pc c ((T.fm u μ).ptEmb x) ((D.eMtTw u μ).symm F) ∧
    42|         ∀ w : D.what₂.places.Pl, D.what₂.places.resChar w ∉ Dx.Qp μ → y = 0 ∨ 0 ≤ vAdd (D.plEq w) y
```

```lean
[theorem] GlobalTheory.T.period_entries_tie_and_level_valuations_at_built  (Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/SixRowsAtMemberStatement.lean:12-13, dom=3239)
    12| theorem _root_.GlobalTheory.T.period_entries_tie_and_level_valuations_at_built : ∀ (𝒮 : Slots) (Lk : LkT _root_.GlobalTheory.Fc.BundleCondition), (Lg1 KPx (IsBuiltE 𝒮) (IsGoodE 𝒮) fun S => PeriodEntriesOverColumns.ReferenceChainEvaluationAtBundlePoints S Lk) ∧ (Lg1 KPx (IsBuiltE 𝒮) (IsGoodE 𝒮) fun S => PeriodEntriesOverColumns.TwistedPointAtBundlePoints S Lk) ∧ (Lg1 KPx (IsBuiltE 𝒮) (IsGoodE 𝒮) fun S => PeriodEntriesOverColumns.PeriodAtZeroAtBundlePoints S Lk) ∧ (Lg1 KPx (IsBuiltE 𝒮) (IsGoodE 𝒮) fun S => PeriodEntriesOverColumns.TwistedPeriodAtBundlePoints S Lk) ∧ (Lg1 KPx (IsBuiltE 𝒮) (IsGoodE 𝒮) fun S => PeriodEntriesOverColumns.Row_tie S Lk) ∧ (Lg1 KPx (IsBuiltE 𝒮) (IsGoodE 𝒮) fun S => AllBundlePointProperties.LevelPrimeColumnValuationsAtBundlePoints S Lk)
```

```lean
[def] GlobalTheory.Fc.AllBundlePointProperties.LevelPrimeColumnValuationsClosed  (Development/AbelianVarietyTheory/Definitions/GlobalTwisting/LevelPrimeColumnValuationsAtBundlePoints.lean:15-17)
    15| def LevelPrimeColumnValuationsClosed (𝒜 : FamClass) : Prop :=
    16|   Closed (W3 𝒜) fun Fm _ => ∃ x0 : ℝ, ∀ x, x0 ≤ x → ∀ (hx : Fm.x1 < x) (i : Fm.Ix x),
    17|       ∀ u, Formalism.MainNotions.product_first_zeroth_parts.Conclusion5Sharp (Fm.D x i) u ∧ Formalism.L2.G.Adm2InU.TwistedColumnBoundAtT (Fm.X x i) (Fm.ex x hx i).tw u
```

```lean
[def] GlobalTheory.Mem.Col2.TC.chIn  (Development/AbelianVarietyTheory/Definitions/AutomorphicMembership/LatAtLattice.lean:68-74, outside-cone)
    68| @[reducible] def chIn (u : B.Word) (a : I.ι) : ChainIn B.fields.E B.fields.K B.fields.Tau B.R where
    69|   S := I.stp u a
    70|   rho i c := I.rho u a i c.1 (GStep.rep _ c)
    71|   rho' i c := I.rho' u a i c.1 (GStep.rep _ c)
    72|   jet i c c' := jetMap (jetC I.J.cD (I.th u a i c.1 c'.1 (GStep.rep _ c) (GStep.rep _ c'))) 0
    73|   DG := DGam B.fields.E B.R

[theorem] Formalism.L2.Col.recChain_DGam_eq  (Formalism/LocalToGlobal/Columns/Record.lean:1194-1196, outside-cone)
  1194| theorem recChain_DGam_eq (hX : X.Ok) (σ₀ : X.K →+* ℂ) (G : ChainGlob W σ₀) (u u' : Pr.Word) (A : ChainArg W Λ G u) (A' : ChainArg W Λ G u') :
  1195|     (recChain hX σ₀ G u A).DGam = (recChain hX σ₀ G u' A').DGam := rfl

[def] Formalism.BasicNotions.Rows.Data.V0  (Formalism/LocalRingCardinality/DataRows.lean:190-191, outside-cone)
   190| def V0 (μ : D.Tup) : Submodule ℂ (D.Amb μ) := LinearMap.range (D.eOp μ)
```

---

## PROOF REVIEW

Read Lean proof bodies for `res:P7.S6.R15.L2` and all eight parts of `res:P7.S6.R15` (`six_rows_at_member_alt`, `overCols_goodE`, `overCols_built`, `colView_of_built`, `OverCols.and_left`, `largeBaseProperty_true`, `referenceChainEvaluation_bundlePoints_overColumns`, `constructedPoint_referenceChainWord_formsMap`, `formsMap_at_every_trueColumnMember`, `formsMap_of_symmetricComparison_lowerMap_finiteChar`, `classMap_estimate_of_partial`, `beOnTie_true`, `branchingNorm_identity_trueColumns_members`, `trueWeight_lastStep_trueColumns`, `trueRowWeight_trueColumns`, `cTw_eq_mul`, `shiftW`, `row_aPtTw_of_overCols`, `twistedPointIntegral_of_TC_ok`, `lowerTieTwAt_all`, `ptT_forms_built`, `row_aPer0_of_overCols`, `periodAdmissible_of_integralPeriodRows`, `row_aPerTw_of_overCols`, `twistedPeriodAdmissible_of_rowInt`, `perDecTwT_of_std`, `row_tie_of_overCols`, `colsTiedSym_chiFin0`, `row_level_valuations`, `closing_true_cols`, `view_at_built`, `trueCols_exists_primitiveRoots`, `colRoots_exists_primitiveRoots`, `colRoots_mem_of_mem_divs`, `card_kv`, `lamJ_zero_blocks_mem_range_and_pow_eq_one`, `admissiblePeriodZero_of_classPeriodDecomposition`, `perTwAt_of_perDecTw`, `admissiblePeriodTwists_of_periodDecompositions`, `card_stabilizer_dvd₂`, `DGamDef.one`).

- **All 6 `\LeanRef` pointers inside the proof of `res:P7.S6.R15`** verified present and matching what they are cited for:
  - `Formalism.L2.Col.Chars.Ok` (`chi_om`, `psi_zero_nontrivial_character`)
  - `Formalism.L2.Col.Primes.Ok` (`vG_card`, `piG_norm`, `g_prime`)
  - `GlobalTheory.SplitResidueCard.card_kv`
  - `GlobalTheory.Mem.Col2.TC.beOnTie_true`
  - `Formalism.L2.Ker.lam_last_two`
  - `Formalism.L2.Ker.sameShiftTr`
- **Weight-shift sign fix in `(i)`'s proof:** Verified against `trueWeight_lastStep_trueColumns`, `trueRowWeight_trueColumns`, `cTw_eq_mul`, and `Formalism.L2.Col.shiftW` (`fun i => lam.w i + c`): the true weights of the base equal $\lambda_m(\tau)$ and $\mathrm{sg}(\tau)$ shifted by $-m(t+1)/2$ ($t$ odd).
- **Completeness & Ledger honesty:** The proofs of `res:P7.S6.R15.L2` (with the stale closing sentence in `(a)` repaired) and of `res:P7.S6.R15` clauses `(ii)`, `(iii)`, `(iv)`, `(vi)` are complete on the page; clauses `(i)`, `(v)`, and hence `(vii)`–`(viii)` depend on `res:P7.S6.R15.L15` (`formsTiedSym_std`, dom 174) and `res:P7.S6.R15.L17` (`colsTiedSym_std`, dom 417), whose structural outlines remain honestly recorded in `res:P7.S6.R15.Ledger` (1 Ledger remark, unchanged). Every cross-reference to `res:P14.S4.D16`–`D21`, `res:P7.S6.R12`, `res:P14.S2.R30c`~(e),(g),(h), `res:P14.S2.R30d`~(2),(4),(5),(7),(8), `res:P14.S2.R31b`~(b),(c), and `res:P14.S4.O00a`~(3) was checked directly against the target sections and matches verbatim.

### Verbatim `rhq.py` Excerpts (Proof Review)

```lean
[theorem] GlobalTheory.Fc.six_rows_at_member_alt  (Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/SixRowsAtMember.lean:11-24, dom=3238)
    18|   intro 𝒮 Lk
    19|   have hC : OverCols (sAnd (IsGoodE 𝒮) fun _ _ _ _ _ => True) :=
    20|     (GlobalTheory.T.goodTwistCores_over_trueColumns 𝒮 (fun _ _ _ _ _ => True)).2
    21|   have hT : LargeBaseCondition KPx (IsBuiltE 𝒮) fun _ _ _ _ _ => True := largeBaseProperty_true
    22|   exact ⟨⟨_, hT, GlobalTheory.T.referenceChainEvaluationAtBundlePoints_of_overCols _ hC _ Lk⟩, ⟨_, hT, GlobalTheory.T.twistedChainEvaluation_rational_integral_bundlePoints _ hC _ Lk⟩,
    23|     ⟨_, hT, GlobalTheory.T.referencePeriodIntegral_bundlePoints_of_overColumns _ hC _ Lk⟩, ⟨_, hT, GlobalTheory.T.twistedPeriods_integral_at_bundlePoints _ hC _ Lk⟩,
    24|     ⟨_, hT, GlobalTheory.T.realSideColumnsCompatible_bundlePoints_overColumns _ hC _ Lk⟩, ⟨_, hT, GlobalTheory.T.levelPrimeColumnValuations_bundlePoints_overColumns _ hC _ Lk⟩⟩

[theorem] GlobalTheory.Fc.Cv.colView_of_built  (Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/ColViewOfBuilt.lean:13-19, dom=1)
    13| theorem colView_of_built {𝒮 : GlobalTheory.Mem.Top.Bl.Slots} {K : Ctx} {B : Base} {f : Fr B.toPre} {T : TwDat B} {w : ColW B f T} {Z : w.Lt}
    14|     {c : V4.Core K (w.st Z) f T} (b : GlobalTheory.Mem.Top.Bl.Built 𝒮 K w Z c) : ColView w Z c.O.tw c.O.nch where
    15|   jets := b.pin.jets
    16|   rowInt := b.what₂.rowInt
    17|   tw_eq := congrArg (fun s => s.2.2.1) b.ker_eq
    18|   tup := ⟨b.n.tp, b.n.xi⟩

[def] Formalism.L2.Col.shiftW  (Formalism/LocalToGlobal/Columns/AbelianHostFieldConditions.lean:372-379, dom=1)
   372| def shiftW {N : ℕ} (lam : DomWeight N) (c : ℤ) : DomWeight N where
   373|   w := fun i => lam.w i + c
```

---

## CHANGED OR ADDED RESULTS

- `res:P7.S6.R15.L2` (changed by N3 repairer; minor statement parenthetical and closing proof sentence polished by referee)
- `res:P7.S6.R15` (changed by N3 repairer; verified exact, no further edits needed)
- `rem:P7.S6.R15.cmp` (changed by N3 repairer; verified exact, no further edits needed)

---

## VERIFICATION OF AUDIT N3 ITEMS

From `E:/Riemann Hypothesis/paper/tex/reviews/audit_N3_sample.md`:

1. **`res:P7.S6.R15` items `(i)`–`(vii)` not unfolded / audited separately:** **RESOLVED.** Independently unfolded and checked every single item `(i)`–`(viii)` against its Lean theorem and definition (`Conclusion6`, `TwistedPointIntegral`, `PeriodClassSumWeyl`, `TwistedPeriodAdmissible`, `RealPlaceSecondLayerConditions`, `Conclusion5Sharp ∧ TwistedColumnBoundAtT`, all six `*_of_overCols` theorems, and `six_rows_at_member_alt`). All match Lean accurately.
2. **`res:P7.S6.R15` item `(iii)` — whether `DGamDef D` and `F ∈ V_0(μ_0)` are automatic at `D(w,Z)` or must be stated:** **RESOLVED.** Verified directly in Lean:
   - `DGamDef D` IS automatic at `D(w,Z)` (`TC.chIn` sets constant `DG := DGam B.fields.E B.R`, `recChain_DGam_eq` equates `DGam` across chains by `rfl`, and `TC.Laws.ch` supplies `dvd_DGam`).
   - `F ∈ V_0(μ_0)` is NOT automatic for `F ∈ Mtilde μ_0` (`RowsRest` takes independent `Mtilde` and `eOp`, with `V0 μ = LinearMap.range (eOp μ)`).
   - Crucially, **neither** hypothesis is used by either Lean's `admissiblePeriodZero_of_classPeriodDecomposition` (`intro _hD u x hx F hFM _hFV`) or the printed proof (`L13` -> `L3` -> `L2`~(a)). Both `res:P7.S6.R15.L2`~(a) and `res:P7.S6.R15`~(iii) now state the stronger unconditional bound explicitly and deduce `res:P14.S4.D18` (`PeriodClassSumWeyl`) as an immediate corollary, with `rem:P7.S6.R15.cmp`~(2) recording the exact Lean status of both hypotheses.
