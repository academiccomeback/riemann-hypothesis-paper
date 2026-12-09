# Statement audit, batch FA6_07 (30 Nov 2026)

Scope: the 52 labels listed in the batch scope across `sections/P6_S9_a.tex` (8), `sections/P6_S9_b.tex` (13), `sections/P6_S9_c.tex` (11), `sections/P6_S10_a.tex` (16), and `sections/P6_S10_b.tex` (4). Every printed statement was compared against the Lean statement of the first root on its `\Lean` line (`rhq.py sig/src`) and unfolded through all underlying definitions, structures, and predicates.

Files changed: `sections/P6_S9_a.tex` (`res:P6.S9.R02.rem`), `sections/P6_S9_b.tex` (`res:P6.S9.R06.L2`, `res:P6.S9.R06.L9`), `sections/P6_S9_c.tex` (`res:P6.S9.R06a.L1`, `res:P6.S9.R07`), `sections/P6_S10_a.tex` (`res:P6.S10.R09`, `res:P6.S10.R14`, `res:P6.S10.R14.L1`); `sections/P6_S10_b.tex` needed no changes. All four modified files recompile cleanly with 0 undefined control sequences (`build/P6_S9_a_audit`, `build/P6_S9_b_audit`, `build/P6_S9_c_audit`, `build/P6_S10_a_audit`). No correction invalidated or left incomplete any printed proof; no new Ledger remarks were required.

## Table

| id | first Lean root | verdict | what differed | what you changed |
|---|---|---|---|---|
| res:P6.S9.R01.L1 | GlobalTheory.T.unitaryRationalConjIntersectionCard_dvd_invariant | EXACT (same, combined with companion `NormVal.order_dvd` and `NormVal.Bd.inv_nat`; edge cases $\mathsf R=0$, $N=0$ give $\Pi_0=1\ge1$) | -- | -- |
| res:P6.S9.R01.L2 | GlobalTheory.T.exists_unitaryClass_rep_trivial_at_cm | EXACT (same, combined with `NormSum.reps_and_stabilisers`; `oddRep D` is unconditional) | -- | -- |
| res:P6.S9.R01.L3 | GlobalTheory.T.definiteThetaPair_terms_norms_independent_representatives | EXACT (same, specialised to $\mathfrak c=\cO_K$, the only case defined in the section and in (N5), as noted in the proof; `Inp D` is unconditional via `NormSum.inp_all`) | -- | -- |
| res:P6.S9.R01.L4 | GlobalTheory.NormSum.CoordBound.term_bound_of_jets | EXACT (same; `jets_torsion_translates_cm_theta_product` and `inp_all` are unconditional, and `SplitIn D p` agrees with "$p=2$ or $p$ splits in $\Kd$" as $d\equiv7\pmod{16}$) | -- | -- |
| res:P6.S9.R01 | GlobalTheory.T.definiteThetaPairNorm_padicValuation_bound | EXACT (same; `Pair.Small N B` implies $B\ge0$ since $f\ge1$ and $w_\rho\in\N$) | -- | -- |
| res:P6.S9.R02.L1 | GlobalTheory.NormSum.letters_and_sizes | EXACT (correctly proved stronger form: drops unused hypothesis `admG1 D` and exhibits explicit witness $(S,\mathrm{dl})$ with equality in (L2), matching `Denom.exists_letters`) | -- | -- |
| res:P6.S9.R02 | GlobalTheory.NormSum.DenomBound.intSt_of_forall_inp | EXACT (correctly proved stronger form: states `IntSt` with explicit $C=18$, explicit $\mathrm e_p$ from `exists_exponents`, and equality for the place-sum identity; `Pair.level_pos` gives $Q'\ge1$) | -- | -- |
| res:P6.S9.R02.rem | GlobalTheory.NormSum.ArchSt | DEVIATION | `\log^+` used before its first definition in the paper (`P13_S5_b.tex`, where it is only defined for $y>0$), while Lean `ArchSt` applies `Real.posLog` without $\norm{\mathcal P}\ne0$ (`Real.posLog 0 = max 0 (Real.log 0) = 0`, fault (a)) | defined $\log^+y=\log\max(y,1)$ for $y\ge0$ in `res:P6.S9.R02.rem` |
| res:P6.S9.R06.D1 | GlobalTheory.IndefiniteRowSideFullHecke.LevelPlusSubgroup.SizeRows | EXACT (same; clauses (a)--(f) match `SizeRows`, `ChiGrid.gap`/`cloudLen`/`ofHCParam.extend`, `q0Av`/`rPrAv`, `RealDat.EEat`/`e0`, `Rows`, `Weil.Over`, `RealVec`, `Datum`, `Cos`, `part`, `PathConv`, `RapidRow`, `fPsiPhi`, `FConv`, `per0`, `HasGap`, `GapAtLeast`, `IsHCParam`) | -- | -- |
| res:P6.S9.R06.L1 | GlobalTheory.T.largeScaleSizes_imply_gapConditions | EXACT (correctly proved stronger form: drops unused hypothesis $x\ge x_0(\eps)$ via `RowSizes.sizes_of_sizeRows` and includes `SepRows.offQ_of_sizeRows`) | -- | -- |
| res:P6.S9.R06.L2 | GlobalTheory.T.exists_models_of_separating_data | DEVIATION | wrote $\U(p,q)$ in a statement whose hypothesis `(OffQ)` involves the host prime $q$ (fixed letter in C.1, active in the section), violating C.1/W6 (fault (d)) | replaced $\U(p,q)$ by $\U(s^+,s^-)$ |
| res:P6.S9.R06.L3 | GlobalTheory.T.separating_family_extend_by_twist | EXACT (same, combined with `exists_seesaw_pair_of_theta_data` and `res:P6.S9.R06.L2`) | -- | -- |
| res:P6.S9.R06.L4 | GlobalTheory.T.firstRowTower_multiplicitySpaces_of_arrow | EXACT (same; matches `SepRows.RowTower`) | -- | -- |
| res:P6.S9.R06.L5 | GlobalTheory.T.convergence_of_separating_family | EXACT (correctly proved stronger form in (b): combines `RowConv`, `RowRapid`, and `RowBplus.bplusConv_col` without requiring right invariance of $G$) | -- | -- |
| res:P6.S9.R06.L6 | UpperTheory.Lit.Branch.periodNe_of_eigen | EXACT (same; `UpperTheory.Lit.realInputE_holds` is unconditional) | -- | -- |
| res:P6.S9.R06.L7 | GlobalTheory.T.bessel_period_nonvanishing_ascent_of_depth_data | EXACT (same; matches `SepRows.Ascent`, with unconditional `dependence_fixed`) | -- | -- |
| res:P6.S9.R06.L8 | GlobalTheory.T.rowSeparation_by_realFunctionals_of_chain_steps | EXACT (same; matches `SepRows.WeakSep`, with `twist_core_surjective`) | -- | -- |
| res:P6.S9.R06.L9 | UpperTheory.Lit.burGapPos | DEVIATION | reused italic $i$ both as the integer flag index ($i\le\varrho$) and as $\sqrt{-1}$ in $\exp(i\re\sum_lc_l\kappa_{ll})$ inside one sentence (fault (d)), and left the domain $\C^\times$ of $c_1,\dots,c_\varrho\ne0$ implicit (`∃ c : Fin r → ℂ, ∀ j, c j ≠ 0`) | renamed the flag index $i$ to $\iota$ and wrote $c_1,\dots,c_\varrho\in\C^\times$ |
| res:P6.S9.R06.L10 | UpperTheory.Lit.Bur.factor_gap | EXACT (same; `burGapPos` and `coefTensor` are unconditional, combined with `theta_lifts_separate_of_separating_data` and `res:P6.S9.R06.L4`) | -- | -- |
| res:P6.S9.R06.L11 | GlobalTheory.T.goodRows_principalLevel_are_rows | EXACT (same; matches `SepRows.GoodRows`) | -- | -- |
| res:P6.S9.R06 | UpperTheory.Lit.functionalsSeparate_of_howeUnram_of_siegelWeil | EXACT (same; matches `FunctionalsSeparate`) | -- | -- |
| res:P6.S9.R06a.L1 | GlobalTheory.log_add_rpow_mul_log_pow_le_rpow | DEVIATION | part (a) stated "There is $x_1$ such that $\lambda_0+\lambda_1\log x+\lambda_2x^{\vartheta_1}\log^p x\le\kappa x^{\vartheta_2}$ for all $x\ge x_1$" without $x_1>1$, carrying Lean's total `Real.log` and `Real.rpow` into ordinary mathematics where $\log x$ and $x^{\vartheta_1}$ are ill-defined on $(-\infty,0]$ and $0^0$ arises at $x=1,p=0$ (fault (a)); otherwise correctly proved stronger form allowing independent $\lambda_0,\lambda_1,\lambda_2$ | strengthened quantifier in (a) to "There is $x_1>1$ such that" (already proved with $x_1\ge e$) |
| res:P6.S9.R06a.L2 | GlobalTheory.T.explicitRanks_basic_bounds_large_scale | EXACT (same, combined with `EX.hostBounds`, `topCount_and_lambda_bounds`, `EX.szRow_size_ratio`) | -- | -- |
| res:P6.S9.R06a.L3 | GlobalTheory.EX.explicitConstants_parameterConditions_large | EXACT (correctly proved stronger form: gives explicit thresholds $c_1$, $c_2(c_D)$, $x_2$) | -- | -- |
| res:P6.S9.R06a.L4 | GlobalTheory.EX.szRow_blockLengthParams | EXACT (correctly proved stronger form: gives explicit values and threshold $x_2$) | -- | -- |
| res:P6.S9.R06a.L5 | GlobalTheory.EX.szRow_sizesAt | EXACT (correctly proved stronger form: combines `szRow_sizesAt` and `szRow_band_lambda_primes` at explicit threshold $x_2$) | -- | -- |
| res:P6.S9.R06a | GlobalTheory.EX.szRow_numAt | EXACT (correctly proved stronger form: proves `NumAt` with explicit $c_1,c_2,x_0$) | -- | -- |
| res:P6.S9.R06a.rem | GlobalTheory.EX.szRow_numAt (component `SzRow` lemmas) | EXACT (same; all 42 `SzRow` component lemmas and listed $c_1,c_2$ thresholds verified) | -- | -- |
| res:P6.S9.R07.L1 | GlobalTheory.RowTestFromClaims.rowTest_of_choice | EXACT (correctly proved stronger form: specifies $I$ as the test-index set of $\mathsf{ch}$) | -- | -- |
| res:P6.S9.R07.L2 | GlobalTheory.RowEx.injK_of_separates_linB | EXACT (correctly proved stronger form: gives explicit $C_{F0}=\max(6510,C'_{F0})$) | -- | -- |
| res:P6.S9.R07.L3 | GlobalTheory.RowClaim.twisted_local_factor_ratio_holds | EXACT (same) | -- | -- |
| res:P6.S9.R07 | GlobalTheory.T.test_vector_assembly_holds | DEVIATION | part (b) wrote bare $f$ for the character frame in $\mathsf K_P^x(B,f)$ and $(B,f,T)$, colliding with the fixed degree $f=2n=[E^+:\Q]$ of C.1 (fault (d)) and leaving $(\mathcal K,B,\mathsf f,T)$ implicitly quantified in "large data" | wrote `for large data $(\mathcal K,B,\mathsf f,T)$ at good contexts ($\mathsf f$ a character frame)` and replaced $(B,f)$, $(B,f,T)$ by $(B,\mathsf f)$, $(B,\mathsf f,T)$ |
| res:P6.S10.R01 | Formalism.MainNotions.StandardLattice.vand | EXACT (same; clauses (a)--(e) match `vand`, `vandL`, `SigmaDegreeTwoSidedBoundOfGap`, `VandermondeCountExplicit`, `FamilyVandermondeCountExplicit`) | -- | -- |
| res:P6.S10.R02 | Formalism.MainNotions.StandardLattice.local_index_formulas_and_bounds | EXACT (correctly proved stronger form: proved for arbitrary primes $g,g_0,g_1$ and integers $k\ge1$, even $m\ge2$, $f\ge1$) | -- | -- |
| res:P6.S10.R03 | Formalism.MainNotions.StandardLattice.log_word_scale_closed_form | EXACT (correctly proved stronger form: assumes only `(VM)` $\vol(\Yind 0)=\mathrm{mass}(I_r)$ rather than `VolumeEqMass₂`, matching `family_of_global_statements`) | -- | -- |
| res:P6.S10.R04 | Formalism.MainNotions.StandardLattice.gapB_ev | EXACT (same, combined with `theorem_three_rows_of_real_place` for `SigmaDegreeTwoSidedBoundOfGap`) | -- | -- |
| res:P6.S10.R06 | Formalism.MainNotions.StandardLattice.vandermonde_variation_holds | EXACT (correctly proved stronger form: includes intermediate bounds $\frac14+\frac23 k(1+\log k)$ and $\frac1{4k}+\frac23(1+\log k)$) | -- | -- |
| res:P6.S10.R05 | Formalism.MainNotions.StandardLattice.division_level_prime_family | EXACT (correctly proved stronger form on hypotheses in (iii), discharging `(MR)` via `res:P5.S3.R08`; states the three $X_u$-clauses of `FamilyVandermondeCountExplicit`, while the fourth clause on $\Tu u$ is placed in `res:P6.S10.R08` as noted) | -- | -- |
| res:P6.S10.R07 | GlobalTheory.EX.OB.exists_levCh_of_levelPrime | EXACT (correctly proved stronger form: weakens hypotheses to minimal clauses and strengthens conclusions via `levelPrime_unconditional` to $T_\ast(u)<\Tu u$, $\Tu u\equiv1\pmod{N(g_0g_1)^2}$, $\Tu u>\Xfl$) | -- | -- |
| res:P6.S10.R09 | Formalism.MainNotions.flipTwoThree.ColVal | DEVIATION | reused C.1's fixed scale letter $x$ (active in standing notation and in `res:P6.S10.R09.L1`) for vectors in $\Xdef 0$ and $V_0(u)$ (fault (d)) | renamed vector $x\in\Xdef 0$ to $z$ in $L^\#$ and vector $x\in V_0(u)$ to $\mathsf y$ throughout `res:P6.S10.R09` |
| res:P6.S10.R09.L1 | Formalism.L2.GlobalTheoryTheory.ColValS.colValOfTiedS_holds | EXACT (same; matches `ColumnValuationFromTwistCompatibility` and `tCV_of_tied`) | -- | -- |
| res:P6.S10.R10 | Formalism.L2.GlobalTheoryTheory.TraceIntegrality.q_lattice_slope | EXACT (same; matches `QSlope`) | -- | -- |
| res:P6.S10.R11 | Formalism.L2.GlobalTheoryTheory.TraceIntegrality.column_lattice_exact_slope | EXACT (same; matches `ColSlopeEq`) | -- | -- |
| res:P6.S10.R12 | Formalism.L2.GlobalTheoryTheory.TraceIntegrality.lower_slope_inequality_family | EXACT (correctly proved stronger form: states pointwise `SlopeLowerOpenPart` from `slopeLowerOpen_of_std_hook`, implying the family statement) | -- | -- |
| res:P6.S10.R13 | Formalism.MainNotions.flipTwoThree.shortDual_holds | EXACT (correctly proved stronger form: combines `ShortDual`, `two_le_half_rootDiscr`, and `shortAt_pos` while requiring only $L_c\subseteq L_c^\#$ rather than full `LatT`) | -- | -- |
| res:P6.S10.R14 | Formalism.L2.GlobalTheoryTheory.TraceIntegrality.ClassMap | DEVIATION | reused C.1's fixed scale letter $x$ for vectors in $V_0(u)$ (fault (d)) | renamed bound vector $x\in V_0(u)$ to $\mathsf y$ |
| res:P6.S10.R14.L1 | Formalism.L2.GlobalTheoryTheory.TraceIntegrality.class_map_archimedean | DEVIATION | reused C.1's fixed scale letter $x$ for vectors in $V_0(u)$ (fault (d)) | renamed bound vector $x$ to $\mathsf y\in V_0(u)$ |
| res:P6.S10.R14.L2 | Formalism.L2.GlobalTheoryTheory.TraceIntegrality.shortAt_mean_log | EXACT (same) | -- | -- |
| res:P6.S10.R15.L1 | Formalism.L2.GlobalTheoryTheory.TraceIntegrality.muMax_le_class | EXACT (correctly proved stronger form: establishes equality $\mumax(\Mu u)=\max_c\mumax(\Mu{u,c})$ along with (a)--(c)) | -- | -- |
| res:P6.S10.R15.L2 | Formalism.L2.GlobalTheoryTheory.TraceIntegrality.muMax_le_mon | EXACT (correctly proved stronger form: proved for an arbitrary finite set $\mathfrak M$ and positive weights $\omega_{\mathfrak m}$) | -- | -- |
| res:P6.S10.R15 | Formalism.L2.GlobalTheoryTheory.TraceIntegrality.slope_inequality_constant_four | EXACT (correctly proved stronger form: gives the three-stage bound combining `slopeMaxGiven_free` and `SlopeMaxOpenPart D 4`) | -- | -- |
| res:P6.S10.R16.L1 | Formalism.MainNotions.flipTwoThree.Conclusion5 | EXACT (correctly proved stronger form: weakens `Nums`/`Wts` to (N1)--(N5), (W1), (W2) and proves both `Conclusion5` and `Conclusion6` with explicit $C=8\max(C_n,1)$) | -- | -- |

Counts: 52 audited; 44 EXACT; 8 DEVIATION; 0 WRONG; 0 NOT CHECKED; 8 statements corrected; 0 needing proof repair.

## Details for DEVIATION results

### 1. `res:P6.S9.R02.rem` (`sections/P6_S9_a.tex`)

Lean (`GlobalTheory.NormSum.ArchSt`, `Development/AbelianVarietyTheory/PublishedTheorems/ExistsSmallSpherical.lean:49-60`, and `ArchimedeanHeightBound`, `Formalism/L2/Indef/Tree/ArchimedeanLeafBounds.lean:19-22`):
```lean
def ArchSt : Prop :=
  ∃ C' : ℝ, 0 < C' ∧
    ∀ (D : Point) ... (P : Fin m → Pair D Q) ... (K : Type) [Field K] [NumberField K]
      (hTC : IsTotallyComplex K) (σ : K →+* ℂ) (zA : Fin m → K),
      (∀ i, (P i).Small N B) → (∀ i, σ (zA i) = ((P i).norm : ℂ)) →
      Real.log (rootDiscr D.host.E) ≤ L → |logDerivativeAtOne D| ≤ L →
      ∀ ij, ArchimedeanHeightBound K (zA ij)
        (C' * D.ranks.f * (2 * N) * B * (L + Real.log (2 * N * B)) +
         C' * D.ranks.f * N ^ 2 * (L + Real.log (2 * D.ranks.f * N * B)) +
         C' * N ^ 2 * Real.log Q)

def ArchimedeanHeightBound (K : Type*) [Field K] [NumberField K] (z : K) (B : ℝ) : Prop :=
  meanInf K (fun v => Real.posLog ‖v.embedding z‖) ≤ B
```
Here `Real.posLog y = max 0 (Real.log y)` evaluates to `0` at `y = 0` via Lean's `Real.log 0 = 0`, and `ArchSt` imposes no non-vanishing hypothesis on `(P i).norm` or `zA ij` (for an arbitrary curve ideal $\mathfrak c$, `res:P6.S9.R01.L3`~(iii) is proved in this section only for $\mathfrak c=\cO_K$). In addition, `\log^+` appeared in `P6_S9_a.tex:274` before its first definition in the paper (`P13_S5_b.tex:104`, where it is defined only for $y>0$).

**Change**: Added `and $\log^+y=\log\max(y,1)$ for $y\ge0$` to the defining clause of `res:P6.S9.R02.rem`, making $\log^+\abs{\tau_v(\mathsf z)}$ defined and equal to `Real.posLog ‖v.embedding z‖` for all $\mathsf z\in K'$.

### 2. `res:P6.S9.R06.L2` (`sections/P6_S9_b.tex`)

Lean (`GlobalTheory.T.exists_models_of_separating_data` / `GlobalTheory.SepRows.separating_models_of_separating_data`, `Development/AbelianVarietyTheory/PublishedTheorems/TwistedTraceFormula/SeparatingModelsOfSeparatingData.lean:15-17`):
```lean
theorem separating_models_of_separating_data (hP : Published.ThetaLocalInputs) :
    ∀ D, OffQ D → Gap D → ∀ μ₀ L G, G.Cgap = 1 → ∀ W V, V.RowOK → RowModels L G W :=
  fun _ _ hG _ _ _ hC _ _ _ => exists_rowModels hP.discreteSeriesUpqExists hG hC
```
where `DiscreteSeriesUpqExists` asserts existence of discrete series across signatures, while `OffQ D` (`OffQOfSizeRows.lean:27`) concerns the host prime `D.host.q`. By Convention C.1 (`blueprint.md:241`, `macros.tex:5`) and Style Rule W6 (`blueprint.md:2859`), $q$ is the fixed host prime (already active in `res:P6.S9.R06.D1` line 5 and in `(OffQ)` of the same sentence) and unitary signatures must be written $\U(s^+,s^-)$ rather than $\U(p,q)$.

**Change**: Replaced `\U(p,q)` by `\U(s^+,s^-)`. The proof already uses `(s^+_\tau,s^-_\tau)`.

### 3. `res:P6.S9.R06.L9` (`sections/P6_S9_b.tex`)

Lean (`UpperTheory.Lit.Bur.BurGapPos`, `Development/AbelianVarietyTheory/PublishedTheorems/TwistedTraceFormula/BurGapOfHyp.lean:33-44`, and `unipRad`, `IsCharWith`, `IsGeneric`, `Development/AbelianVarietyTheory/PublishedTheorems/TwistedTraceFormula/BesselFormsTrivialNeBot.lean:27-43`):
```lean
def unipRad (J : Matrix (Fin n) (Fin n) ℂ) (e : Matrix (Fin n) (Fin r) ℂ) :
    Set (Matrix (Fin n) (Fin n) ℂ) :=
  {u | u ∈ unitarySet J ∧
    (∀ j : Fin r, (u - 1) *ᵥ (fun k => e k j) ∈
      Submodule.span ℂ {w | ∃ k : Fin r, k < j ∧ w = fun i => e i k}) ∧
    ∀ v : Fin n → ℂ, eᴴ *ᵥ (J *ᵥ v) = 0 →
      (u - 1) *ᵥ v ∈ Submodule.span ℂ (Set.range fun j : Fin r => fun i => e i j)}

def IsCharWith (J : Matrix (Fin n) (Fin n) ℂ) (e : Matrix (Fin n) (Fin r) ℂ) (z : Fin n → ℂ)
    (c : Fin r → ℂ) (χ : Matrix (Fin n) (Fin n) ℂ → ℂ) : Prop :=
  ∀ u ∈ unipRad J e, ∀ a : Fin r → Fin r → ℂ,
    (∀ j : Fin r, (u - 1) *ᵥ flagVec e z j.succ = e *ᵥ a j) →
    χ u = Complex.exp (Complex.I * ((∑ j, c j * a j j).re : ℂ))

def IsGeneric (J : Matrix (Fin n) (Fin n) ℂ) (e : Matrix (Fin n) (Fin r) ℂ) (z : Fin n → ℂ)
    (χ : Matrix (Fin n) (Fin n) ℂ → ℂ) : Prop :=
  ∃ c : Fin r → ℂ, (∀ j, c j ≠ 0) ∧ IsCharWith J e z c χ
```
In `P6_S9_b.tex:260`, one sentence used italic $i$ both as the integer flag index (`(\varpi-1)e_i\in\sum_{l<i}\C e_l$ for $i\le\varrho`) and as the imaginary unit (`\exp\bigl(i\re\sum_lc_l\kappa_{ll}\bigr)`) (fault (d)), and wrote `there are $c_1,\dots,c_\varrho\ne0$` without specifying $c_l\in\C^\times$ (in `res:P6.S9.R06.L10` line 288, $c_l = -4\pi\tau(c_{{\rm B},l})$ with $c_{{\rm B},l}\in E^\times$ for the CM field $E$, so $c_l$ is genuinely complex).

**Change**: Renamed the flag index $i$ to $\iota$ (`(\varpi-1)e_\iota\in\sum_{l<\iota}\C e_l$ for $\iota\le\varrho`) and wrote `there are $c_1,\dots,c_\varrho\in\C^\times$`.

### 4. `res:P6.S9.R06a.L1` (`sections/P6_S9_c.tex`)

Lean (`GlobalTheory.log_add_rpow_mul_log_pow_le_rpow`, `Development/AbelianVarietyTheory/GlobalInterpolation/LogAddRpowMulLogPowLeRpow.lean:9-11`):
```lean
theorem log_add_rpow_mul_log_pow_le_rpow (c C : ℝ) (p : ℕ) {a b κ : ℝ}
    (ha : 0 ≤ a) (hab : a < b) (hκ : 0 < κ) :
    ∃ x0 : ℝ, ∀ x ≥ x0, c * Real.log x + C * x ^ a * Real.log x ^ p + C ≤ κ * x ^ b
```
In Lean, `Real.log` and `Real.rpow` are total on $\R$, so `∃ x0 : ℝ` requires no lower bound on `x0` in the conclusion (its proof sets `x0 ≥ max 2 ...`). In ordinary mathematics, stating `There is $x_1$ such that $\lambda_0+\lambda_1\log x+\lambda_2x^{\vartheta_1}\log^{p}x\le\kappa x^{\vartheta_2}$ for all $x\ge x_1$` without $x_1>1$ leaves the statement vulnerable to negative or zero $\lambda_i$ allowing $x_1\le 1$, where $\log x$ and $x^{\vartheta_1}$ are undefined for $x\le0$ and $\log^0 1 = 0^0$ at $x=1,p=0$ (fault (a)).

**Change**: Replaced `There is $x_1$ such that` by `There is $x_1>1$ such that`. The printed proof already chooses $x_1\ge e>1$.

### 5. `res:P6.S9.R07` (`sections/P6_S9_c.tex`)

Lean (`GlobalTheory.T.test_vector_assembly_holds` / `GlobalTheory.RowTestAssembly.test_vector_at_datum_of_join`, `Development/AbelianVarietyTheory/PublishedTheorems/TestVectorAtDatumOfJoin.lean:39-40`, `GlobalTheory.Mem.Top.Bl.AtDat`, `Development/AbelianVarietyTheory/Automorphy/HoldsUIff.lean:13-16`, and `StepW`, `Development/AbelianVarietyTheory/Automorphy/PositionOfIntro.lean:70-72`):
```lean
def StepW (P Q : ∀ (K : Ctx) (B : Base) (f : ChrFrame) (T : TwData), ColData B f T → Prop) : Prop :=
  EvGoodCtx fun K B f T => KPx K.x B f → T.Forced K.x → ∀ w : ColData B f T, P K B f T w → Q K B f T w

def AtDat (P : ∀ {B f T} (w : ColData B f T) (Z : Comp w) (Wt : Set (Pl B.L)), R3.Dat w Z Wt → Prop) : Prop :=
  StepW (fun _ _ _ _ w => Nonempty (ColPin w)) fun _ _ _ _ w =>
    ∀ (Z : Comp w) (Wt : Set _) (z : R3.Dat w Z Wt),
      GrpTrue Z → GrpAt w Z → z.rl.Ex → InGeo z.gh → P w Z Wt z
```
In `P6_S9_c.tex:278`, the Lean variable `f : ChrFrame` was transcribed as bare italic $f$ in `\mathsf K_P^x(B,f)` and `(B,f,T)`, colliding with C.1's fixed degree $f = 2n = [E^+:\Q]$ used throughout Section 9 (fault (d); compare `P14_S2_d.tex:5`, which writes $\mathsf f$ for a character frame for this reason), and $(\mathcal K,B,\mathsf f,T)$ was used free after "eventually for large data at good contexts".

**Change**: Replaced `eventually for large data at good contexts, if $\mathsf K_P^x(B,f)$ holds and $T$ is forced at $\mathcal K$, then for all pinned column data $w$ over $(B,f,T)` with `eventually for large data $(\mathcal K,B,\mathsf f,T)$ at good contexts ($\mathsf f$ a character frame), if $\mathsf K_P^x(B,\mathsf f)$ holds and $T$ is forced at $\mathcal K$, then for all pinned column data $w$ over $(B,\mathsf f,T)`.

### 6. `res:P6.S10.R09`, `res:P6.S10.R14`, `res:P6.S10.R14.L1` (`sections/P6_S10_a.tex`)

Lean (`Formalism.MainNotions.flipTwoThree.ColVal`, `Formalism/MainNotions/FlipTwoThree.lean:409-431`; `TraceIntegrality.ClassMap`, `Formalism/L2/GlobalTheoryTheory/ThirdLinkOfArchimedean.lean:17-27`; `TraceIntegrality.ClassMapT`, `ThirdLinkOfArchimedean.lean:85-96`):
```lean
def ClassMap {D : Data} (u : D.col.Word) (C : ColVal u) (c : C.cls0) : Prop :=
  ∃ (φ : (D.bot u).V →ₗ[D.L] (MonI u → D.L)) (I : FractionalIdeal (𝓞 D.L)⁰ D.L)
    (B : InfinitePlace D.L → ℝ),
    I ≠ 0 ∧ (∀ v, 0 < B v) ∧ Set.InjOn φ (NC C c) ∧
    (∀ x ∈ NC C c, ∀ m, φ x m ∈ I) ∧
    (∀ v x, (monD u.1.hc.1).norm v (φ x) ^ 2 ≤ B v * (D.bot u).dat.norm v x ^ 2) ∧
    -(2 * Real.log (FractionalIdeal.absNorm I) / (Module.finrank ℚ D.L : ℝ)) +
      ((Fintype.card (InfinitePlace D.L) : ℝ)⁻¹ * ∑ v, Real.log (B v)) ≤
      ∑ τ, ((nuVec u τ).sum * Real.log ((D.ranks.k : ℝ) ^ 3 * (2 * halfRootDiscr D.host.E) ^ 2) -
        (lamVec u τ (Fin.last _)) * Real.log (D.col.Tu u))
```
All mathematical clauses in `res:P6.S10.R09`, `res:P6.S10.R14`, and `res:P6.S10.R14.L1` agree with Lean, but the Lean bound variable `x` for elements of `Xdef 0` and `(D.bot u).V` ($=V_0(u)$) was carried verbatim into the printed statements (`P6_S10_a.tex:340, 355-358, 362, 465, 484`), colliding with C.1's fixed scale letter $x$ (active in the section's standing notation and in `res:P6.S10.R09.L1`; fault (d)). Note that `P6_S10_b.tex` had already replaced $x$ by $y$ for vectors of $V_0(u)$; in `R09`, `R14`, and `R14.L1`, $y$ and $y_1,\dots,y_k$ already denote elements of $\Xdef 0$, so $\mathsf y\in V_0(u)$ (and $z\in\Xdef 0$ in $L^\#$) avoids both collisions.

**Change**: Renamed $x\in\Xdef 0$ to $z$ in the definition of $L^\#$ (`P6_S10_a.tex:340`) and renamed $x\in V_0(u)$ to $\mathsf y$ in `res:P6.S10.R09`, `res:P6.S10.R14`, and `res:P6.S10.R14.L1` (making $\mathsf y\in V_0(u)$ explicit in `res:P6.S10.R14.L1`). No proofs are affected.
