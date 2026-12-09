# Statement audit, batch P13_f

Files:
- `E:/Riemann Hypothesis/paper/tex/sections/P13_S5_c.tex` (Part XIII, Section 5, chunk c: unit `P13.S5.R11` and lemmas `L1`--`L11`; conventions `(V1)`--`(V5)`)
- `E:/Riemann Hypothesis/paper/tex/sections/P13_S5_d.tex` (Part XIII, Section 5, chunk d: unit `P13.S5.R12`)
- `E:/Riemann Hypothesis/paper/tex/sections/P13_S6.tex` (Part XIII, Section 6: units `P13.S6.R01`--`P13.S6.R07`, with sub-lemmas `R03.L1`, `R04.L1`, `R04.L2` and definition `R07.D1`)

Method: for every numbered result (`\label{res:<id>}`, excluding the sub-remarks `res:P13.S6.R05.rem`, `res:P13.S6.R04.L2.ledger`, `res:P13.S6.R04.rem`, `res:P13.S6.R07.rem` and `rem:*` remarks, and including the `\Origin{F}` interface list `res:P13.S6.R06`), the printed statement was compared against the Lean 4 declaration of the first root of its `\Lean` line (`rhq.py sig/src` and direct reads of the Lean source under `lean-archive/lean/src`), unfolding the definitions and structures used. Proofs and chunk conventions were read where needed to check symbol definitions, quantifiers, totality conventions, and coverage of printed strengthenings.

Totals: **24** numbered results audited (`12` in `P13_S5_c.tex`, `1` in `P13_S5_d.tex`, `11` in `P13_S6.tex`); **19 EXACT** (several printed in a stronger or more explicit form covered by the printed proof); **5 DEVIATION** (`P13.S5.R11.L4`, `P13.S5.R11.L7`, `P13.S5.R11.L9`, `P13.S6.R05`, `P13.S6.R04.L2`); **0 WRONG**; **4** result statements corrected (`P13.S5.R11.L4`, `P13.S5.R11.L7`, `P13.S5.R11.L9`, `P13.S6.R04.L2`) plus chunk Conventions `(V2)`/`(V3)` (and `L7` Step 3 / `L9`--`R11` prose / `R05.rem`), and **1** result annotated after its `\Lean` line without altering its statement (`P13.S6.R05`); **0** results need proof repair (`needs_proof_repair: []`). Both edited files recompile cleanly (`P13_S5_c_audit` and `P13_S6_audit`: `OK`, `0` undefined control sequences, `0` multiply defined labels; `P13_S5_d.tex` was unedited).

## Summary table

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P13.S5.R11.L1 | `GlobalTheory.BigTop.Fun.evPt_and'` | EXACT | (a) = `evPt_and'`, `evPt_mono`, `EventuallyAtPoints.of_forall`; (b),(c) = `LeafConditions.and/.mono/.of_noTie` | none |
| P13.S5.R11.L2 | `GlobalTheory.BigTop.Fun.SettingAtPoint.atPt` | EXACT | `(a)` = `SettingAtPoint.atPt` (`SettingAtPoint`, `Big`, `CharacterAtPoint`); `(b)` = `gBig_atTied_alt` / `T.forallLeaves_fitted_of_gBig` (`Rec`, `GBig`). Note: Convention `(V2)` `(SqIn)` (used inside "good" choices here and in `L7`, `L8`, `L9`, `L11`, `R11`) omitted the conditional existential structure of `SqIn.norms` and the range/totality clause of `SqIn.toric` | Convention `(V2)` `(SqIn)` fixed in `P13_S5_c.tex` |
| P13.S5.R11.L3 | `GlobalTheory.T.scaling_function_bound'` | EXACT | (a)--(e) match `ScaleCondition`, `SizeAtAlt`, `SettingAtPoint`, `(dl)`, `BundleCondition`; in (d) `logDeriv_LFunction_at_one_le_along_family_alt` takes an unused `ThetaLocalInputs` hypothesis that the printed proof drops (exact strengthening, noted in text) | none |
| P13.S5.R11.L4 | `GlobalTheory.T.square_leading_term_bound` | DEVIATION | First root (= `square_top_term_joined_estimates`) has 12 conjuncts `(Q1)`--`(Q12)`. Fault (d)/(e): `(Q3)` referenced an undefined "toric ratio statement" (`ThA G μ₀ μ`), colliding with the same phrase used for `P14.S2.R05c` (`ToricRatioConjugates`); `(Q3)` omitted explicit `w, ij` quantification in `OneSqSt` and cited `(Sq)` of `P13.S5.R13` (which is named `(OS)` there, also clarified in Convention `(V3)`); `(Q5)` (`BotNe`) omitted "of the conductor level" (`condE G.pl`) | `(Q3)` edited to define condition `(ThA)`, quantify over all finite places `w` and squares `ij`, and cite `(OS) ((Sq))`; `(Q5)` specifies "of the conductor level"; `(V3)` clarifies `(OS) (written (Sq) below)` |
| P13.S5.R11.L5 | `GlobalTheory.T.sum_size_bound_all_places` | EXACT | First root (= `sum_size_finite_away_archimedean_combined`) gives `FinK ∧ AwayK ∧ InfK`, matching `(Fin)`, `(Away)`, `(Inf)` and `Loss`, `aOne`, `bOne`, `sig` | none |
| P13.S5.R11.L6 | `GlobalTheory.RowTest.injK_of_separates` | EXACT | `injK_of_separates` takes `FunctionalsSeparate` and `∀ ρ ξ a u, ConvK (ch.withReal ρ ξ) a u`; Step 1 discharges convergence under `(TLI)` via `twisted_convergence_with_real_places` | none |
| P13.S5.R11.L7 | `GlobalTheory.T.existsFunctionIn_of_sqRatio_range` | DEVIATION | Fault (b): first root (= `ex_of_claims_alt`) assumes `(Set)`, `(dl)`, `SumOKK`, `SumRatK`, `ConstK`, `(SqR)` (`∀ i j t, sqRatio ch i j t ∈ Set.range embLL`), `IntSt`, `FieldDat`, `TorEx`, `DenEx`, `BotEx`, `BotSmall`; the printed lemma omitted `(SqR)` and substituted Step 1's inputs `(TLI)`, Theorem K, `(Q10)`--`(Q12)`. Also Step 3 echoed `(V2)`'s inaccurate `(SqIn)` reading of `BotEx` | Appended `"More precisely..."` sentence stating `(TLI)`, Theorem K, `(Q10)`--`(Q12)` enter only via `(SqR)` of Step 1 and the conclusion holds under `(SqR)` alone (proof already establishes `(SqR)` in Step 1); Step 3 wording matched to `ha.sq.norms` from `(Q9)` |
| P13.S5.R11.L8 | `GlobalTheory.BigTop.Fun.ker_mulVecLin_eq_U_of_formulaAt` | EXACT (stronger in (b)) | `(a)` sits under shared `(Lin)` (unused in `ker_mulVecLin_eq_U_of_formulaAt`, used in printed proof of `(a)` via `(R4)`); `(b)` (`exists_unit_root_ze_leafC_of_square_nonzero`) drops the unused `SquareNonzero` conjunct and concludes `(C)` for all tuples `τ` (covered by printed proof + `(T3)` + `(V4)`); `(c)` matches `leafKernel_of_linK_injK_constK_formula2K` and `oneMap_of_bundle_setAt_kernel_conditions` | none |
| P13.S5.R11.L9 | `GlobalTheory.T.leafMinimalMass_of_setAt` | DEVIATION (in (iv)) | Ten fitted leaves: (i)--(iii), (v)--(x) match their Lean theorems (`mm_tie_alt`, `fp_tie_alt`, `leafHeightMapBound_tie_of_infK`, `oneSq_of_log_derivative_bound_thA`, `den_tie_alt`, `int_tie_alt`, `arch_tie_of_logDeriv_bound` [noting `_hA`, `_hB` unused], `thb_tie_alt`, `wt_tie_alt`). Fault (d)/(e) in (iv) (`toric_ratio_family_estimate'` / `thmA_upper_alt`): called both `P14.S2.R05c` (`ToricRatioConjugates`) and the output `ThA(G_d, μ₀, μ)` by `"the toric ratio statement"` | Rewrote (iv) to name `P14.S2.R05c` `"Galois equivariance of ratios of toric sums"` and refer to `"condition (ThA) of P13.S5.R11.L4 (Q3)"`; disambiguated the corresponding prose in proof (iv) and `R11` proof/ledger |
| P13.S5.R11.L10 | `GlobalTheory.T.leafInfinitePlaceBound_of_lamLow` | EXACT | (i)--(v) match `ipb_of_lamLow_alt` (`LeafInfinitePlaceBound`), `desHLeaf_alt` (`DescentHeightCondition`), `rankGapBound_alt` (`RankGapBound'`), `ramified_sums_seventh_bound_alt` (`RamifiedSumBound'`), `desPol_alt` (`DescentPolynomialCondition`) | none |
| P13.S5.R11.L11 | `GlobalTheory.BigTop.Fun.fun0Fit_of_leaves_alt` | EXACT | Matches `fun0Fit_of_leaves_alt` (all 18 leaf/bundle/scale/existence hypotheses -> `ConstantFunctionFits Fld`) | none |
| P13.S5.R11 | `GlobalTheory.BigTop.Fun.Close.fourier_coefficient_fit_of_join_alt` | EXACT | Matches `fourier_coefficient_fit_of_join_alt` (`ThetaLocalInputs` + `JoinOut` + `HeckeTateFunctionalEquation` + `ThetaIntegralsAgree` + `LocalMatching` + `FunctionalsSeparate` + `LambdaLowerBound₂` -> `ConstantFunctionFits @Fld`) | none |
| P13.S5.R12 | `Formalism.L2.Indef.IndefCoreR.fun1` | EXACT | `fun1` gives `(b)` (`0 ≤ de ≤ 1/3`); third clause of `divClausesR_of` (`ConstantGeTwentyEight.lean:184–248`) gives `(a)`; `passage_sizes` gives `(c)` unconditionally (`μ_0` and `C_0` notation collisions already disambiguated in statement) | none |
| P13.S6.R01 | `Formalism.L2.DIV.RecNums.divIneq` | EXACT (stronger) | `(N1)`--`(N6)`, `(D1)`--`(D4)`, `h_A`, `h_{B,j}`, `h_{X,j}` and conclusion `(50C₀+10)|T₀|a La + 60 c_e m x^ε (B₀+N_c)` match `RecNums` / `DivIneqRecord` / `divIneq`; abstracting `LatticeIndexTer.ph` to arbitrary `φ^♯ : ℝ → ℝ` is a valid strengthening covered by the proof | none |
| P13.S6.R02 | `Formalism.L2.DIV.l3main_of_scale` | EXACT | `(a)` = `l3main_of_scale`; `(b)` = `errB_of_units` (`E1u = x^ε(B₀+N_c)`); `(c)` = `errB_ofNum` / `error_bound_closed_numbers` (`logLog_le`, restriction `s, d_G ≥ 1` harmless); `(d)` = `two_FoOfR_eq_Fo` / `two_sumTw_eq_Fo` | none |
| P13.S6.R03.L1 | `Formalism.BasicNotions.nuRow_nat` | EXACT | Matches `nuRow_nat`, `RowWeightLemmas.nuRow_int/anti/last_pos/pos` | none |
| P13.S6.R03 | `Formalism.MainNotions.DIV.HookProducts.RBCompl3.rbCompl3` | EXACT | `(a)` = `compl3_record` (constant `20 + 6/ε`); `(b)` = `rbCompl3` (threshold `x_F + 1`) | none |
| P13.S6.R05 | `Formalism.L2.DIV.RatFullPt.buRational_of` | DEVIATION | Fault (c): first root `buRational_of` (and fourth root `rrFull_of`) proves `(B_ℚ)` and `RRFull` from the concrete column-side package `RowSideFamily` (`Ok3`, `ColFacts`, `DivRows3`, `RowsHoldDcPt3`, `BuDefQ`) discussed in `R05.rem`; the printed lemma instead states abstract helper versions (`rrFull_of`'s lattice isomorphism in `(a)`, and `PerDescent.per_sec` + `BuDefQ` in `(b)`) used by `P13.S6.R04(c)(C5)` | Statement kept (for `R04(c)` and proof completeness); added `"Relation to the formal roots"` paragraph right after `\Lean` explaining `(a)`, `(b)` vs `buRational_of`, `rrFull_of`, `per_sec`, `R05.rem`; clarified `ι_{μ₀}` in `R05.rem` |
| P13.S6.R04.L1 | `Formalism.MainNotions.DIV.Proofs.hExpl6_lower_at` | EXACT | Matches `hExpl6_lower_at` with exact constant `(500 + 2|C_Tu| + 30|C|)` and power `Ψ^9 b` | none |
| P13.S6.R04.L2 | `Formalism.MainNotions.DIV.HookProducts.Row4C.gauge_form_bound_of_uniform_size` | DEVIATION (in (c)) | Fault (e) / forward reference to Ledger: clause `(c)` assumed `"and the gain bound recorded in the Ledger below holds"`, leaving an undefined hypothesis pointing into `res:P13.S6.R04.L2.ledger` after the proof (`gain_bounds` proved internally by Lean). Otherwise `(a)`--`(d)` and closing inequality (`9M_t+2`, `max(320, 2+|C'|)`) match (`320, 80` vs Lean `256, 64` covered by proof using `P1.S4.R08`) | Replaced `"and the gain bound recorded in the Ledger below holds"` in `(c)` with explicit `"and 0 ≤ gain_X(p,j) ≤ 4|T|a/p for every prime p and lift 1 ≤ j ≤ m (the gain bound recorded in P13.S6.R04.L2.ledger)"` |
| P13.S6.R04 | `Formalism.L2.DIV.RestAll.bRest_all_alt` | EXACT | `(a)` = `height_bound_of_component_bounds` / `hhRest_of_parts` / `EdHH` (`9M_t+1`); `(b)` = `gauge_form_bound_of_uniform_size` (`EcHH = 9M_t+2`, weakened to first inequality of `adm11`); `(c)` is an abstract closed-class schema matching `bRest_all_alt` and `RemainingDivisionBounds` | none |
| P13.S6.R06 | `GlobalTheory.Top.closed_family_admissible_twist_link_alt` | EXACT | Interface remark covering `(adm2)`, `(adm13)`, `(adm11)` (with `prod_gTypes`), `ZeroAbove`, `RowsAt4` (all 9 fields in order of `(R27)` `(a)`--`(i)`), and `PairingFactorsThroughPeriods` | none |
| P13.S6.R07.D1 | `Formalism.L2.DIV.DivisionPackageFace` | EXACT | Matches `DivisionRowsFace`, `DivisionPackageFace` (`(DP1)`--`(DP6)`), `IndefPkgR`, `IndefRows`, `DivInputs0R` | none |
| P13.S6.R07 | `Formalism.L2.DIV.linkDIVt_of_rowsF` | EXACT | `(T1)`--`(T11)` match `Rw` and the 10 fields of `BridgeRowsF`; conclusion and `C = max(C_1, C_3, C_2, 0)` match `linkDIVt_of_rowsF` (unused `L_η` in `LinkDIVt` documented in `R07.rem`) | none |

---

## Details for every DEVIATION (and edited Conventions)

### Convention `(V2)` `(SqIn)` in `P13_S5_c.tex` (shared preamble for `L2`, `L7`, `L8`, `L9`, `L11`, `R11`)

Lean (`Development/AbelianVarietyTheory/Definitions/Divisors/SlopeTestRemainingChoicesAlt.lean:20–30`):

```lean
def BottomsWith (Q : ℂ → Prop) : Prop :=
  ∃ δ t0 : ℂ, ∀ ij : Fin D.R.m × Fin D.R.m, ∃ P P' : GlobalTheory.NormSum.Pair D ⊤ δ t0 (levQ G.pl),
    IsBottom G μ₀ ij.1 ij.2 (SqNum.condE G.pl) P P' ∧ Q (P.norm : ℂ) ∧ Q (P'.norm : ℂ)

structure SqIn (σ : K →+* ℂ) : Prop where
  norms : BottomsWith G μ₀ (fun _ => True) → BottomsWith G μ₀ fun z => z ∈ Set.range σ
  toric : ∀ (i j : Fin D.R.m) (s : ℕ) (c : Bool) (x y : ℂ), 1 ≤ s → s ≤ halfRank D i j → IsTor G i j s (nuH G μ₀ i j) x →
    IsTor G i j s (nuH G μ₀ i j * delOf Lc c) y → y / x ∈ Set.range σ
```

The printed text in `(V2)` wrote unconditionally `"the norms of the bottom pairs of every square at the base twist and the ratios of the toric values at the twists by δ, δ' to those at the base twist lie in σ(L)"`, missing:
1. the existential conditional structure of `norms` (whenever there exist `δ₀, t₀ ∈ ℂ` giving bottom pairs at `μ₀` of modulus `condE = ∏_{v∈S_b} w(v)^{c_v}` across all squares, there exist such `δ₀, t₀` and bottom pairs whose norms lie in `σ(L)`);
2. the level range `1 ≤ s ≤ hr_{ij}` and Lean's total-division convention `y / 0 = 0 ∈ σ(L)` in `toric` (compare `P13.S5.R06` in `P13_S5_b.tex:8`).

Changed: `(V2)` `(SqIn)` rewritten to match `SqIn` directly (and cross-reference `P13.S5.R06`), with `(with the formalization's convention y/0=0)`.

### Convention `(V3)` & `P13.S5.R11.L4` (DEVIATION, faults (d) and (e); corrected)

Lean first root: `GlobalTheory.T.square_leading_term_bound` = `GlobalTheory.SqTop.square_top_term_joined_estimates` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/SquareTopTermJoinedEstimates.lean:13–41`), whose 12 conjuncts are `DenSum ∧ ThbSt ∧ OneSqSt ∧ BotSmall ∧ BotNe ∧ FieldDat ∧ TorEx ∧ DenEx ∧ BotEx ∧ LNe ∧ TriEx ∧ Tower`.

Supporting definitions (`Development/AbelianVarietyTheory/Statements/PlaceShiftStatements/NormSmall.lean:50–52, 66–70, 122–123, 159–167`, and `Formalism/LocalToGlobal/UnitaryNorms/CharTied.lean:59`):

```lean
def CharFrame.delAt {D : D7} (C : CharFrame D) (l : ℕ) : HChar D.host.E := if l = D.host.pde then C.del' else C.del

def ThA (μ₀ : T) (μ : Formalism.PairingDivisionLocalBalance.Pl D.what₂.LL → T) : Prop :=
  ∀ w, μ w ≠ μ₀ → (Qn G (μ w) : 𝓞 D.what₂.LL) ∉ w.asIdeal ∧ ∀ l : ℕ, l.Prime → (l : 𝓞 D.what₂.LL) ∈ w.asIdeal →
    ∀ (i j : Fin D.R.m) (s : ℕ) (Λ Λd : ℂ → ℂ) (z : D.what₂.LL), 1 ≤ s → s ≤ halfRank D i j → IsHeckeL (nuH G (μ w) i j) Λ →
      IsHeckeL (nuH G μ₀ i j * Lc.C.delAt l) Λd → D.what₂.embLL z * Λd s = Λ s →
        (vw w z : ℝ) ≤ (vw w (l : D.what₂.LL) : ℝ) / (l : ℝ) ^ 2

def BotNe : Prop := GBig fun {D} _ _ _ G μ₀ _ _ _ => ∀ (δ t0 : ℂ) (Q : ℕ) (P P' : Pair D ⊤ δ t0 Q) (i j : Fin D.R.m),
  IsBottom G μ₀ i j (SqNum.condE G.pl) P P' → (∃ h T, P.coord h T ≠ 0) ∧ ∃ h T, P'.coord h T ≠ 0
```

Differences found:
1. Fault (e): `(Q3)` wrote `"every twisting map μ for which the toric ratio statement holds"` without defining `ThA`.
2. Fault (d): `P13.S5.R11.L9(iv)` and `P13.S5.R11` used `"the toric ratio statement"` to refer to `P14.S2.R05c` (`ToricRatioConjugates`, Galois equivariance of ratios of toric sums) as well as to `ThA`.
3. `(Q3)` omitted explicit universal quantification over finite places `w` and squares `ij` (`OneSqSt`: `∀ w ij`), and referred to `(Sq)` of `P13.S5.R13`, whereas `P13.S5.R13` (`P13_S5_b.tex:166`) names that condition `(OS)` (Convention `(V3)` also wrote `(Sq)` without noting that `P13.S5.R13` calls it `(OS)`).
4. `(Q5)` (`BotNe`) dropped the modulus condition `"of the conductor level"` (`SqNum.condE G.pl`).

Changes:
- Convention `(V3)` updated to write `(OS) (written (Sq) below)` of `P13.S5.R13`.
- `(Q3)` updated to require `"every twisting map μ satisfying condition (ThA) below"`, explicitly quantify `"for every finite place w of L and every square ij"`, cite `"(OS) ((Sq)) of P13.S5.R13"`, and state the full definition of `(ThA)` matching `ThA` and `CharFrame.delAt`.
- `(Q5)` updated to specify `"every bottom pair at μ₀ of the conductor level"`.
- Proof/Ledger: `L4` already leaves both `(Q3)` (`oneSqSt_of_claims'`) and `(Q5)` (`bottomTheta_ne_zero_of_innerProduct_formula`) in `rem:P13.S5.R11.L4.ledger`; no proof repair needed.

### `P13.S5.R11.L7` (DEVIATION, fault (b); corrected)

Lean first root (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/ExOfClaimsStatement.lean:13–14`):

```lean
theorem _root_.GlobalTheory.T.existsFunctionIn_of_sqRatio_range :
  SettingAtPoint → (Closed FamHyp fun Fm _ => EventuallyAtPoints Fm fun x _ i _ => |(Fm.L x i).logDerivativeAtOne| ≤ (Fm.L x i).sc.x ^ (Fm.L x i).sc.eps) →
  SumOKK → SumRatK → ConstK →
  (CharacterAtPoint fun {D} _ _ _ _ _ _ _ _ _ _ _ ch => ∀ i j t, sqRatio ch i j t ∈ Set.range D.what₂.embLL) →
  IntSt → FieldDat → TorEx → DenEx → BotEx → BotSmall → ExistsFunctionIn @Fld @Comparison₂
```

The printed lemma omitted the sixth hypothesis `(SqR)` (`∀ i j t, sqRatio ch i j t ∈ Set.range embLL`) and instead assumed `(TLI)`, Theorem K, and `(Q10)`--`(Q12)`, from which Step 1 of its proof derives `(SqR)`. Additionally, Step 3 wrote that `z_A(ij), z'_A(ij)` come from `"the norms of the bottom pairs of (Q9) (they exist by (SqIn))"`, whereas `Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/ExOfClaims.lean:59, 63` passes the existential `(Q9)` (`BotEx`) into `TieModel.exists_tie`, which invokes `ha.sq.norms` (`SqIn.norms`) to obtain bottom pairs at `μ₀` of the conductor level whose norms lie in `σ(L)`.

Changes:
- Appended a closing `"More precisely..."` sentence to `P13.S5.R11.L7` explaining that `(TLI)`, Theorem K, and `(Q10)`--`(Q12)` enter only through `(SqR)` of Step 1 (explicitly defined in the sentence), and that the conclusion holds without them whenever `(SqR)` holds.
- Adjusted Step 3 wording from `"the norms of the bottom pairs of (Q9) (they exist by (SqIn)). From these data, the bottom pairs of (Q9)"` to `"the norms of bottom pairs at μ₀ of the conductor level furnished by (SqIn) from (Q9). From these data, those bottom pairs"`.
- No proof repair needed (`L7` Step 1 already proves `(SqR)`).

### `P13.S5.R11.L9` (DEVIATION in (iv), faults (d) and (e); corrected)

Lean (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/ThmAUpper.lean:17–19`):

```lean
theorem thmA_upper_alt : GlobalTheory.IndefiniteRowSideFullHecke.ToricSymbols.ToricRatioConjugates → _root_.GlobalTheory.BigTop.Fun.SettingAtPoint →
    (Closed FamHyp fun Fm _ => _root_.GlobalTheory.BigTop.EventuallyAtPoints Fm fun x _ i _ => |(Fm.L x i).logDerivativeAtOne| ≤ (Fm.L x i).sc.x ^ (Fm.L x i).sc.eps) → FieldDat → TorEx →
    (_root_.GlobalTheory.BigTop.Fun.LeafConditions (Fitted @Comparison₂) fun p _ d _ _ => ThA d.G p.P.A3.A.μ0 p.R.mu)
```

Printed `(iv)` read: `"(ThA) under the toric ratio statement of P14.S2.R05c (from (iii) of P13.S5.R05), (Q6) and (Q7): Leaf_{fitted} of the toric ratio statement for (G_d, μ₀, μ);"`. It named two completely different statements (`ToricRatioConjugates` vs `ThA`) by `"the toric ratio statement"`, and `ThA` had not been defined in `L4(Q3)`.

Changes: rewrote `(iv)` as `"(ThA) under Galois equivariance of ratios of toric sums (P14.S2.R05c, from (iii) of P13.S5.R05), (Q6) and (Q7): Leaf_{fitted} of condition (ThA) of P13.S5.R11.L4 (Q3) for (G_d, μ₀, μ);"`, and updated the corresponding prose in the proof of `(iv)` and in Step 1 and the Ledger of `P13.S5.R11`. Proof remains complete.

*(Note on `(viii)`: as already recorded in `P13.S5.R11.L9` and its Ledger, `arch_tie_of_logDeriv_bound` in `Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/ArchTie.lean:14–17` ignores `_hA : ArchSt` and `_hB : BotSmall`, proving `ArchimedeanCondition` from `archimedeanBound_bottomPairs_norms_grid`.)*

### `P13.S6.R05` (DEVIATION, fault (c): helper lemma printed instead of concrete first root; annotated)

Lean first and fourth roots (`Formalism/LocalToGlobal/Divisibility/DivisibilityRemainder/RationalColumns/BuRationalOf.lean:14–28`):

```lean
theorem rrFull_of (P : RowSideFamily ex) (hF : ColFacts P.S1 P.C)
    (hR : DivRows3 D P.A3 P.P0 P.ψ0 P.Ps P.ψs P.Zs P.S0 P.S1 ex.p0 P.C P.NuC P.I) : D.RRFull

theorem buRational_of (P : RowSideFamily ex) {s : ℕ} (hOk : P.A3.fam3.Ok3 s) (hF : ColFacts P.S1 P.C)
    (hR : DivRows3 D P.A3 P.P0 P.ψ0 P.Ps P.ψs P.Zs P.S0 P.S1 ex.p0 P.C P.NuC P.I) (hPt : RowsHoldDcPt3 P)
    (hBu : Rows.BuDefQ D.what₂) : D.BuRational
```

Whereas `buRational_of` and `rrFull_of` prove `(B_ℚ)` and `RRFull` directly from the concrete `RowSideFamily` column-side data (described in `res:P13.S6.R05.rem`), the printed lemma states abstract helper versions (`(a)` abstracts `rrFull_of`'s lattice-isomorphism step, and `(b)` abstracts `PerDescent.per_sec` in `Formalism/LocalToGlobal/Divisibility/DivisibilityRemainder/RationalColumns/Descent.lean:29–64` together with `BuDefQ`). Because `P13.S6.R04(c)(C5)` explicitly cites `(a)` and `(b)`, the statement was preserved and a `"Relation to the formal roots."` paragraph was inserted right after the `\Lean` line (matching the `audit_P7_i` treatment of `P7.S7.R41a.L8`). In addition, in `res:P13.S6.R05.rem`, the formula `p = ι_{μ₀} P_{μ₀}` was given a brief parenthetical distinguishing the column-side matrices `ι_{μ₀}, P_{μ₀}` of `P13.S1.R03` from the map `ι_{μ₀}` of `(b)(ii)`.

### `P13.S6.R04.L2` (DEVIATION in (c), fault (e) / forward reference to Ledger; corrected)

Lean (`Formalism/SharpRestriction/Divisibility/HookProducts/GaugeFormBoundOfUniformSize.lean:41–43` and `Formalism/SharpRestriction/GrowthBounds/LogarithmicSums/NotSingularOfCentral.lean:484–486`):

```lean
theorem gauge_form_bound_of_uniform_size {eps : ℝ} (Fm : FamP eps) (c2 : Formalism.MainNotions.LocalQuadraticParts.ComplementTwoFamily Fm) :
    ∃ x0 : ℝ, ∀ x ≥ x0, Fm.x1 < x → ∀ (i : Fm.Ix x) u,
      (Fm.L x i).Ga + (Fm.L x i).Fo - (Fm.L x i).Ee u ≤ (Fm.L x i).sc.x ^ EcHH Fm.cOut * (Fm.L x i).sc.b

theorem gain_bounds (P : ParameterChoice' D L) (X : Inst D L) (K : Consts) (hK : K.Nonneg) (a b : HH D → ℤ) (hW : InWin L a b)
    (p : ℕ) (hp : p.Prime) (j : ℕ) (hj : j ∈ SizeData₂.lifts D) :
    0 ≤ gainP X K a b p j ∧ gainP X K a b p j ≤ 4 * (D.host.TT.card : ℝ) * L.sc.a / (p : ℝ)
```

Printed `(c)` read: `"If the gain ledgers are explicit (P3.S4.R06 (G)) and the gain bound recorded in the Ledger below holds, then Ga ≤ 80 Ψ⁴ b."` That left the assumption `"the gain bound"` undefined inside the statement and pointing forward to a remark (`res:P13.S6.R04.L2.ledger`) placed after the proof. (In Lean, `gauge_form_bound_of_uniform_size` proves `gain_bounds` internally along `ParameterChoice'` and `FamP` without assuming it.)

Changed: replaced `"and the gain bound recorded in the Ledger below holds"` with the explicit inequality `"and 0 ≤ gain_X(p,j) ≤ 4|T|a/p for every prime p and lift 1 ≤ j ≤ m (the gain bound recorded in P13.S6.R04.L2.ledger)"`. Proof and `P13.S6.R04(b)` remain complete (`R04(b)`'s proof already cites `R04.L2.ledger` for points carrying a parameter record).

---

## Recompilation check

Commands run after all edits:
- `python -X utf8 "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P13_S5_c.tex" --name P13_S5_c_audit`
  - Result: `OK  P13_S5_c_audit  pages=26`, `undefined control sequences: 0`, `multiply defined labels: 0`, `overfull boxes > 10pt: 0 (max 9pt)`, `undefined references (expected for other sections): 128`, exit code `0`.
- `python -X utf8 "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P13_S6.tex" --name P13_S6_audit`
  - Result: `OK  P13_S6_audit  pages=20`, `undefined control sequences: 0`, `multiply defined labels: 0`, `overfull boxes > 10pt: 6 (max 47pt)`, `undefined references (expected for other sections): 112`, exit code `0`.
