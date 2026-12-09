# Statement audit, batch P8_g

Files: `sections/P8_S6_b.tex` (unit `P8.S6.R06`), `sections/P8_S6_c.tex` (unit `P8.S6.R11`), `sections/P8_S6_d.tex` (unit `P8.S6.R12`), `sections/P8_S7.tex` (units `P8.S7.R01` to `P8.S7.R07`).
Method: for every numbered result (`\label{res:<id>}`; excluding remark labels `rem:P8.S6.R06.ledger`, `res:P8.S6.R11.forms`, `res:P8.S6.R11.ledger`, `rem:P8.S6.R12.form`, `rem:P8.S6.R12.ledger`, `res:P8.S7.R02.ledger`, `res:P8.S7.R07.ledger`, which were read only where they document differences or conventions), the printed statement was compared against the Lean statement of the first root of its `\Lean` line (`rhq.py sig/src` and direct reads of the Lean source files), unfolding the underlying definitions and structures. Proofs were read to check whether strengthened statements or proof-repair needs arise.

Convention for the verdicts: `EXACT` also covers (i) a printed form that is stronger than the Lean root (or replaces an intermediate formalization API by a cleaner direct form) and is proved in the text (noted in the table), and (ii) sub-clauses stated cleanly using already-established theorems of the paper when noted. `DEVIATION` and `WRONG` follow the audit criteria.

Totals: **37** results audited; **27 EXACT** (6 of them in a stronger or intermediate form proved in the text); **9 DEVIATION**; **1 WRONG** (ill-defined on part of its range); **9** statements corrected, **1** result annotated without changing its statement (`P8.S7.R02.L1`); **0** results need proof repair (`needs_proof_repair = []`). All four edited section files recompile cleanly via `build_section.py` (`P8_S6_b_audit`, `P8_S6_c_audit`, `P8_S6_d_audit`, `P8_S7_audit`: `OK`, `0` undefined control sequences, `0` multiply defined labels).

## Summary table

| id | first Lean root | verdict | what differed | what was changed |
|---|---|---|---|---|
| P8.S6.R06.L1 | `Formalism.L2.SG.Pf.MainEqCut.RowGenAbstract` | EXACT (stronger in (G5)) | (G5) assumes the aggregated sum bound $\sum_S \mathrm{am} \le H(\gamma)^{e_\ast} M(\gamma)$ directly instead of `LocalInputG`'s `LocalNG` witness; the proof deduces (G5) from `LocalInputG` | none |
| P8.S6.R06.L2 | `Formalism.FourierDecayAlt.PN.NormRe` | WRONG | `abelian₂` uses natural-number truncated subtraction `k - 1` (`k ∸ 1`), so the exponent is `0` when `k = 0`; the printed text let `k ∈ ℕ` and wrote `k - 1` without noting truncation, giving $\varrho^{-2\mathsf r(\mathsf r+1)f}$ instead of `1` at `k = 0` (fault (a)) | stated truncated subtraction $k-1 := k\mathbin{\dot-}1 = \max\{k-1,0\}$ on $\N$ in both exponents (proof remains complete) |
| P8.S6.R06 | `GlobalTheory.rowMainEqP_of_siegelWeil` | EXACT | (a) = `RowMainEqP` under `SiegelWeilUnitaryConvergent`; (b) = `DiagLP`/`diagonal_positive_final` under the same assumption and loop row bounds | none |
| P8.S6.R11.L1 | `Formalism.MainNotions.S.AutInst` | DEVIATION | `(D5)`: Lean `AutInst.vol := ((I.muA μf) fund).toReal` evaluates $\mu(\mathcal F)=\infty$ as $0$, making $\Dstar(e)=0$ even when $\re e(1)\ne0$, whereas the text's `0·∞ := 0` left $\Dstar(e)$ undefined/$\infty$ at $\vol(\mathcal F)=\infty$; `(D10)`: Lean `CountHyp` takes `n₀ : ℕ`, text had `integers \mathsf n_0` (faults (a), (b)) | added the $\mathrm{toReal}$ convention ($\vol(\mathcal F)=\infty$ read as $0$ in $\Dstar(e)$) in `(D5)`, and changed `integers \mathsf n_0` to `integers \mathsf n_0\ge0` in `(D10)` |
| P8.S6.R11.L2 | `GlobalTheory.Dec.KernelA` | DEVIATION | bare `\begin{enumerate}` rendered `1., 2., 3.`, while the proof and downstream references cite `(a), (b), (c)`; math content matches `KernelA`, `KernelB`, `GlobalProj` | added `[label=\textup{(\alph*)},leftmargin=*]` |
| P8.S6.R11.L3 | `GlobalTheory.DSId.DecGap` | DEVIATION | printed text restricted to $\mathsf q_0 = \min(\mathsf p,\mathsf q)\ge 1$, whereas `DecGap` holds for all $\mathsf q_0 \ge 0$ (`t/\sqrt0 = 0`, both exponentials `= 1`) and is invoked at $\mathsf q_0 = 0$ by `ptBound_of_decGap` (fault (b)) | dropped `\ge 1`, added `(with $t/\sqrt0:=0$, so both exponentials equal $1$ when $\mathsf q_0=0$)` and 1-sentence $\mathsf q_0=0$ handling at the start of the proof |
| P8.S6.R11.L4 | `GlobalTheory.Deep.PtBound` | DEVIATION | (i) text restricted to $\mathsf q \le \mathsf p$ instead of all $(\mathsf p,\mathsf q)$ with $\mathsf q_0=\min(\mathsf p,\mathsf q)$; (ii) text claimed `"the decay hypothesis of L2 holds"`, which in `L2` includes $\mathsf h \ge 32\mathsf n^2\sqrt{\mathsf q_v}$ (not implied by $\mathsf h \ge 120\mathsf n\mathsf q_0^{3/2}$), whereas `PtBound` proves only `LocDec` (faults (b)) | stated for arbitrary $(\mathsf p,\mathsf q)$ with $\mathsf q_0=\min(\mathsf p,\mathsf q)$, replaced `"the decay hypothesis of L2"` by the explicit `LocDec` matrix-coefficient decay bound, and updated the proof for $\mathsf q_0\ge0$ |
| P8.S6.R11.L5 | `GlobalTheory.Dec.NearUnip` | EXACT (stronger in (b)) | `(b)` uses `definite_count_of_finite` (`definiteUnitaryGroup_count_eq_mainTerm` drops `1 ≤ B.g` and uses radicalness of `g₀ O_E` from `(a)`), proved in text | none |
| P8.S6.R11.L6 | `GlobalTheory.GaussMean.volumeStep_of_siegelWeil` | EXACT | `(SW)` $\implies$ `VolumeStep` | none |
| P8.S6.R11.L7 | `GlobalTheory.FlagMeas.VolumeRatio` | EXACT | `(a)` = `VolumeRatio`; `(b)` = `AbsoluteVolume` (plus `0 < vol(F) < ∞` from `unitary_adelic_quotient_volume_pos_lt_top`) | none |
| P8.S6.R11.L8 | `GlobalTheory.FlagMeas.FlagMeasureBound` | EXACT | `FlagMeasureBound` and `lintegral_type_le` (last sentence) | none |
| P8.S6.R11.L9 | `GlobalTheory.FlagMeas.ConstantBound` | DEVIATION | `ConstantBound` does not assume `(VS)` (`VolumeStep`), does not require a datum `(D1)`, and quantifies over `a : ℕ` (allowing `a = 0`); only `NonzeroFlagBound` assumes `(VS)` and a datum (fault (b)) | separated `ConstantBound` (without `(VS)` or datum `(D1)`, for $\mathsf a\in\N$) before assuming `(VS)` and a datum for the measure bound |
| P8.S6.R11.L10 | `GlobalTheory.IndefiniteRowSideFullHecke.NearNonzeroTerms.NearModerate` | EXACT | `NearModerate` + $\mathrm{Nr}(z)=0$ for $\varsigma(z)\ge\frac12$ (`NearLower.nearSet_eq`, proved in text) | none |
| P8.S6.R11.L11 | `GlobalTheory.Deep.FarBound` | EXACT | `(a)` = `FarBound`; `(b)` = `FarModerate` (under `(VS)`, `Cg ≥ 0`, `CountHyp B Cg 8`) | none |
| P8.S6.R11.L12 | `GlobalTheory.T.deepPoint_bound_cuspidalIsometricIntertwinerFamily` | DEVIATION | part `(a)` (`deep_bound_family`) does not assume `(VS)` or $C_g\ge 0$, and part `(b)` (`rows_finiteDimensional`) does not assume $C_g\ge 0$; only `(b)` uses `(VS)` (`AbsoluteVolume`) and `(c)` uses both `(VS)` and $C_g\ge 0$ (fault (b)) | removed `(VS)` and `C_g \ge 0` from the preamble (letting `C_g \in \R`) and placed `(VS)` on `(b)` and `(VS), C_g \ge 0` on `(c)` |
| P8.S6.R11.L13 | `GlobalTheory.IndefiniteRowSideFullHecke.LatticeCountingTheorem.CountingTheorem` | EXACT | `CountingTheorem` (including finite-dimensionality of `eHom` and error $e^{-\Theta/16}\Dstar(e)$) | none |
| P8.S6.R11 | `GlobalTheory.CountConstants.count_constants_of_siegelWeil` | DEVIATION | bare `\begin{enumerate}` rendered `1., 2.`, while text/proof/remark cite `(a), (b)`. Also `(SW)` restricts `M ≥ 1` and `(b)` drops unused predicate `P` (making `R11` stronger, documented in `R11.forms(1)`) | added `[label=\textup{(\alph*)},leftmargin=*]` |
| P8.S6.R12.L1 | `Formalism.MainNotions.S.linkS_of_standing_hypotheses` | EXACT | matches `linkS_of_standing_hypotheses` together with the explicit bounds of `linkS_concl` and `eF_nonneg_and_le_exp_neg` | none |
| P8.S6.R12.L2 | `Formalism.MainNotions.S.standing_hypotheses_hold_family` | EXACT (stronger) | unconditionally proves `ResidualStandingConditions` (`ResidEv`) inside `residEv_closed_free` and hence `StandingHypothesesWithConstants` from `8 * C_\Gamma <= C'_F` and `TuSize`; documented in proof and `\Lean` | none |
| P8.S6.R12 | `GlobalTheory.Top.link_alt_alt_bis` | DEVIATION | `(H4)` assumed the full counting statement of `P8.S6.R11` for all admissible idempotents, whereas `link_alt_alt_bis` requires only `CountAllPointsClass PLevT'` (level-character idempotents with instance tie and positive real rank), making the printed `(a)` weaker (fault (b)); `(H1)-(H3)`, `(H5)-(H8)`, `D3 3 A`, `C_0 = 3`, and `(b)` match (see also `rem:P8.S6.R12.form`) | added a parenthetical in `(H4)` noting it suffices for level-character idempotents over instances with the instance tie and positive real rank |
| P8.S7.R01 | `GlobalTheory.GLq.Green` | EXACT | `Green`, `LabelDatum`, `thetaOf`, `IsPrimeLab`, `IsCuspOf`, `IsCusp` match field by field | none |
| P8.S7.R02 | `GlobalTheory.Top.Lq.admissibleLabelWeights_of_greenCuspidalParametrisation` | EXACT | `admLq` (`ArithmeticCylinders.lean:340-351`) for `g ∈ {g₀, g₁}`, `ψ ≠ 1`, `eU`, `eJ`, and normalized type compatibility (`NormalizedTypesCompatibility`); `wtOf = 0` off labels gives `(i)` everywhere | none |
| P8.S7.R02.L1 | `GlobalTheory.T.groupAlgebraTrace_patternIdempotent_exchange` | DEVIATION | first root is only Step `(a)` (`tr (eJ ...) χ = tr (eJ' ...) χ`, valid for any class function `IsClass χ` and without `k ≥ 1` or `k < r`); printed lemma is the composition of Step `(a)` and the second root Step `(b)` restricted to characters (fault (c)/(b)) | statement kept (used directly by `P8.S7.R02`); added an explanatory paragraph after `\Lean` relating it to the first and second Lean roots |
| P8.S7.R02.L2 | `GlobalTheory.T.bernsteinZelevinskyDerivative_harishChandraProduct` | EXACT (stronger) | printed statement allows arbitrary cuspidal $\tau_1,\dots,\tau_\varsigma$ (`bernsteinZelevinskyDerivative_harishChandraProduct` on `Pc g` already allows repeated factors too; text proof proves it cleanly) | none |
| P8.S7.R03 | `Formalism.MainNotions.ArithmeticCylinders.AllRows` | EXACT | all structures and predicates (`AllRows`, `LabelCountGoodInjective`, `IsGood`, `goodAt`, `goodTuple`, `AllJoinA`, `CountAllRows`, `WeightAllRows`, `Wg`, `epsC`, `SizesRec`, `AllRowsRec`, `CountRec`, `WeightRec`) match Lean | none |
| P8.S7.R04.L1 | `Formalism.IrreducibleCountingLemmas.GaloisIrreducibility.comparison_transfer_holds` | EXACT | matches `ComparisonTransfer` / `comparison_transfer_holds` | none |
| P8.S7.R04.L2 | `Formalism.IrreducibleCountingLemmas.GaloisIrreducibility.type_set_weight_bound` | EXACT | `(a)` = `type_set_weight_bound` + `type_weight_le`; `(b)` = `square_mass_lower_bound`; `(c)` = `divisor_weight_bound` | none |
| P8.S7.R04.L3 | `Formalism.IrreducibleCountingLemmas.GaloisIrreducibility.prodMaxInvLeSq` | EXACT | `(a)` = `prodMaxInvLeSq` / `subsum_bound`; `(b)` = `prime_cycle_probability_sum` + `prime_reciprocal_sum_bound` | none |
| P8.S7.R04.L4 | `Formalism.IrreducibleCountingLemmas.GaloisIrreducibility.local_estimate_second` | EXACT | `(a)`-`(d)` match `local_estimate_second` through `local_estimate_fifth` (`BB` / prime conditions agree on all $\ell \mid g^{d'}-1$, `d' ≤ n`) | none |
| P8.S7.R04.L5 | `Formalism.IrreducibleCountingLemmas.GaloisIrreducibility.property_W_of_estimates` | EXACT | matches `PropW` / `property_W_of_estimates` | none |
| P8.S7.R04 | `Formalism.L2.GlobalTheoryTheory.AllJoin.weight_of_join` | EXACT | `(a)` = `tieAdmG_holds`; `(b)` = `rangeW_of_sizes`; `(c)` = `weight_of_join` (only `admLq`'s first 3 clauses are used in `locShare_le_Wg`, `TieAdmG` supplied by `(a)`) | none |
| P8.S7.R05.L1 | `Formalism.IrreducibleCountingLemmas.GaloisIrreducibility.share_from_count` | EXACT (stronger) | matches `ShareFromCount` plus `D'_{all} > 0` (explicitly proved in first step of `share_from_count`) | none |
| P8.S7.R05.L2 | `Formalism.L2.GlobalTheoryTheory.ConcN.delp_of_allRows` | EXACT (intermediate/stronger) | `delp_of_allRows` takes an extra hypothesis `(1+εC)/(1-εC)*(Wg g0 + Wg g1) ≤ E7 x ε` to conclude `δ ≤ e^{-x^{ε/7}}`; text extracts the intermediate bound $0 \le \delta \le \frac{1+\eps_C}{1-\eps_C}(\mathscr W(g_0)+\mathscr W(g_1))$ and `D_{all} > 0`, proved in text | none |
| P8.S7.R05.L3 | `Formalism.L2.GlobalTheoryTheory.ConcN.WeightNumbersBound` | EXACT | `(a)` = `WeightNumbersBound`; `(b)` = `EpsilonBoundLargeX`; `(c)` = `dominant_numbers_sharp_holds` / `numbers_dominant_large` | none |
| P8.S7.R05 | `GlobalTheory.Top.Irr.closed_linkIRR_of_join_count` | EXACT | `(a)` = `linkIRR_of_allRows`; `(b)` = `linkIRR_of_join_ex` + `admLq`; `(c)` = `closed_linkIRR_of_join_count` (`D3 3 A` = `Des(A)` with $C_0=3$ matches `P3.S4.R12(e)`) | none |
| P8.S7.R07.L1 | `GlobalTheory.AllRowsAtRecord.allRows_at_record` | EXACT | matches `allRows_at_record` (first root takes `RowsFinDim` = `P6.S6.R43c` as hypothesis, which is cited as proved in the text) | none |
| P8.S7.R07 | `GlobalTheory.CountRowByName.row_counts_of_labels_alt` | EXACT | matches `row_counts_of_labels_alt` (and `row_counts_of_ties_alt`, `count_constants_of_siegelWeil`, `irreducibilityRow_of_concreteAutomorphicData`), as explained at the end of the proof | none |

---

## Details for WRONG and DEVIATION

### P8.S6.R06.L2 (WRONG: truncated natural subtraction at `k = 0`; corrected)

Lean (`Formalism/HermitianCurvature/StatementPN.lean:28-48`):

```lean
def abelian₂ (rd : ℝ) (r k f : ℕ) : ℝ := rd ^ (2 * r * (r + 1) * (k - 1) * f)

def FrameInputs {P : Type} [Fintype P] (B : S3.MassData P) (rd g : ℝ) (r k f : ℕ) (Irat Ire : ℝ) : Prop :=
  ...
  Irat = abelian₂ rd r k f * rd ^ (((f * r * (r + 1) * (8 * r + 10) : ℕ) : ℝ) / 3) * Ire

def NormRe : Prop :=
  NormBound → FramePassage →
  ∀ (P : Type) [Fintype P] (B : S3.MassData P) (rd g : ℝ) (r k f : ℕ) (Irat Ire : ℝ), NormInputs B →
    FrameInputs B rd g r k f Irat Ire →
    B.Gam1 * (abelian₂ rd r k f * B.AA) * Ire ≤
      (rd / 2) ^ (f * (r + 1)) * g ^ (f * (r + 1) * (2 * r + 3)) * (B.d * B.d' / B.Dstar)
```

Because `k : ℕ`, `k - 1` in Lean is truncated subtraction `k ∸ 1 = max(k - 1, 0)`, so `abelian₂ rd r 0 f = 1`. The printed statement (`P8_S6_b.tex:62-69`) lets `k ∈ ℕ` and wrote `k - 1` without a truncation convention in this section (unlike `P8_S5_e.tex:8`, which applies to `P8.S5.R11`), giving $\varrho^{-2\mathsf r(\mathsf r+1)f} \ne 1$ when $k=0$ and $\varrho\ne1$. Changed (`P8_S6_b.tex:68`): explicitly stated that $k-1$ denotes the truncated subtraction $k\mathbin{\dot-}1=\max\{k-1,0\}$ on $\N$ in both exponents. The proof (`P8_S6_b.tex:72-77`) cancels the factor algebraically from both sides and remains valid without a Ledger.

### P8.S6.R11.L1 (DEVIATION: `toReal` at infinite volume in `(D5)`, `n₀ : ℕ` in `(D10)`; corrected)

Lean (`Formalism/SharpRestriction/CuspSpanNormBounds/GlobAut.lean:203-206`, `Development/AbelianVarietyTheory/Definitions/SemilocalFrames/LayerProd.lean:108`):

```lean
def vol (μf : Measure I.Gf) [SigmaFinite μf] (fund : Set I.GA) : ℝ := ((I.muA μf) fund).toReal

def Dstar (d : ℝ) (μf : Measure I.Gf) [SigmaFinite μf] (fund : Set I.GA) (e : I.Gf → ℂ) : ℝ :=
  d * I.vol μf fund * (e 1).re

def CountHyp (Cg : ℝ) (n₀ : ℕ) (d : InfinitePlace B.I.F → ℝ) (p q : ℕ) (b : ℝ) : Prop := ...
```

In Lean, `ENNReal.toReal ⊤ = 0`, so `vol = 0` and `Dstar = 0` whenever $\mu(\mathcal F) = \infty$, even if $\re e(1) \ne 0$; the section preamble (`P8_S6_c.tex:7`) only stated `0·∞ := 0`. Also `(D10)` (`P8_S6_c.tex:32-33`) said `"integers \mathsf n_0"`, whereas `CountHyp` takes `n₀ : ℕ`. Changed: in `(D5)` (`P8_S6_c.tex:22`) added that $\vol(\mathcal F)=\infty$ is read as $0$ in $\Dstar(e)$ matching the formalization's $\mathrm{toReal}$ convention (citing `L7(b)` for finiteness), and in `(D10)` required $\mathsf n_0 \ge 0$.

### P8.S6.R11.L2 (DEVIATION: list labels; corrected)

Bare `\begin{enumerate}` (`P8_S6_c.tex:40`) produced `1., 2., 3.`, while the proof (`lines 48, 50, 52`) and downstream references (`lines 278, 293`) cite `(a), (b), (c)`. Added `[label=\textup{(\alph*)},leftmargin=*]`. Mathematical content matches `GlobalTheory.Dec.{KernelA, KernelB, GlobalProj}` (`ConvolutionSmoothL2.lean:60-71, 94-116`).

### P8.S6.R11.L3 (DEVIATION: range $\mathsf q_0 \ge 1$ vs $\mathsf q_0 \ge 0$; corrected)

Lean (`EigenfunctionFiniteCoefficients.lean:58-63`, `LayerProd.lean:24`, `PointwiseKernelBound.lean:12`, `PtBoundOfDecGap.lean:13-22`):

```lean
def decE (q : ℕ) (h d : ℝ) : ℝ := Real.exp (-(h / 8) * min (2 * d ^ 2) (d / Real.sqrt q))

def decHS (q : ℕ) (h t : ℝ) : ℝ := Real.exp (-(h / 8) * min (t ^ 2) (t / Real.sqrt (2 * (q : ℝ))))

def DecGap : Prop :=
  ∀ (n : ℕ) (ε : Fin n → Bool) (lam : Fin n → ℝ) (H : Type) ..., IsHCParam lam → IsDS ε lam σ →
    ∀ h : ℝ, GapAtLeast ε lam h → 120 * (n : ℝ) * ((rkR ε : ℕ) : ℝ) ^ ((3 : ℝ) / 2) ≤ h → ∀ g ∈ UJset ε,
    ∀ u ∈ lowKSub ε lam σ, ∀ v ∈ lowKSub ε lam σ,
      ‖⟪v, σ g u⟫_ℂ‖ ≤ decHS h (rkR ε) (dHS g) * ‖u‖ * ‖v‖ ∧ ‖⟪v, σ g u⟫_ℂ‖ ≤ decE (rkR ε) h (dOp g) * ‖u‖ * ‖v‖
```

`DecGap` does not assume `1 ≤ rkR ε`; when `q₀ = rkR ε = 0`, Lean's division by `√0 = 0` yields `0`, `min(t², 0) = 0`, and `exp(0) = 1`, which is used directly by `ptBound_of_decGap` (`PtBoundOfDecGap.lean:13-22`). Changed: dropped `\ge 1` in `L3`, noted the $t/\sqrt0:=0$ convention, and prepended a one-sentence $\mathsf q_0=0$ check (Cauchy--Schwarz for unitary $\pi$) to the proof (`P8_S6_c.tex:56-67`).

### P8.S6.R11.L4 (DEVIATION: $\mathsf q \le \mathsf p$ restriction and overstrong `L2` decay reference; corrected)

Lean (`CuspFrame.lean:15-26`):

```lean
def PtBound : Prop :=
  ∀ (B : RowsAut) (d : InfinitePlace B.I.F → ℝ) (p q : ℕ) (h : ℝ),
    IsDSData B d → SigIs B p q → GapGe B h →
    120 * (B.I.n : ℝ) * ((min p q : ℕ) : ℝ) ^ ((3 : ℝ) / 2) ≤ h →
      (1 ≤ min p q → ∀ y : B.I.GA, ‖phe B d y‖ ≤ ...) ∧
      ... ∧ GlobalTheory.Dec.LocDec B h
```

Two issues: (i) `PtBound` quantifies over all `p, q : ℕ` using `min p q`, whereas the printed text restricted to $\mathsf q \le \mathsf p$; (ii) `PtBound` concludes `GlobalTheory.Dec.LocDec B h` (`PtBoundOfDecGap.lean:285-286`), which is *only* the matrix-coefficient decay bound with `decE (rkR ε) h (dOp g)`, whereas `"the decay hypothesis of \cref{res:P8.S6.R11.L2}"` in `L2` (`P8_S6_c.tex:39`) is the conjunction of that bound *and* $\mathsf h \ge 32\mathsf n^2\sqrt{\mathsf q_v}$ (which does not follow from $\mathsf h \ge 120\mathsf n\mathsf q_0^{3/2}$ when $15\mathsf q_0 < 4\mathsf n$). Changed (`P8_S6_c.tex:93-100`): put $\mathsf q_0 = \min(\mathsf p,\mathsf q)$ without $\mathsf q \le \mathsf p$, replaced `"the decay hypothesis of L2"` by the explicit `LocDec` matrix-coefficient inequality (`read as 1 when \mathsf q_0 = 0`), and adjusted the proof sentence to match $\mathsf q_0 \ge 0$. (Downstream callers in `L12` and `L13` explicitly verify $\mathsf h_0 \ge 32\mathsf n^2\sqrt{\mathsf q}$ separately and remain valid.)

### P8.S6.R11.L9 (DEVIATION: spurious `(VS)` and datum hypotheses on `ConstantBound`; corrected)

Lean (`Development/AbelianVarietyTheory/Statements/CuspFrameWeights/SameKindIsometric.lean:104-117`):

```lean
def ConstantBound : Prop :=
  ∀ (E : Type) [Field E] [NumberField E] [StarRing E], Formalism.HermitianLatticesTheory.IsCMUnram E →
    ∀ (p q a : ℕ) (j : Fin a → ℕ), (∀ i, 1 ≤ j i) → ∑ i, j i ≤ q → 15 ≤ Real.log (p + q : ℕ) → q ^ 2 ≤ p + q →
      Real.log (2 * Formalism.HermitianLatticesTheory.vInv E) ≤ Real.exp (p + q : ℕ) →
      Real.log (Formalism.HermitianLatticesTheory.fDeg E) ≤ Real.sqrt (p + q : ℕ) →
      kapBd E p q j ≤ Real.exp (...)

def NonzeroFlagBound : Prop :=
  ∀ (I : AutInst) ..., I.IsFundDom ... → ∀ (p q : ℕ), HasSig I p q → ... →
    I.muA μf ({x | stepLt I x (1 / 2) ≠ ⊥} ∩ fund) / I.muA μf fund ≤ ENNReal.ofReal (...)
```

Only `NonzeroFlagBound` assumes `(VS)` (`VolumeStep`, via `nonzeroFlagProbabilityBound_of_volumeRatioInduction`) and a counting datum `I`; `ConstantBound` does not assume `(VS)` or a datum `(D1)` and holds for all `a ∈ ℕ`. Split the statement (`P8_S6_c.tex:193-202`) so the $\kappa$-bound precedes `(VS)` and the datum hypothesis (which remain assumed for the $\mu$-bound, matching the two halves of the proof).

### P8.S6.R11.L12 (DEVIATION: spurious `(VS)` on `(a)` and `C_g ≥ 0` on `(a), (b)`; corrected)

Lean (`DeepPointBoundCuspidalIsometricIntertwinerFamilyStatement.lean:10`, `FiniteDimensionalRowsSpaceDiscreteSeriesCount.lean:238`, `DeepKernelBound.lean:20-25`, `DeepSetBound.lean:15-17`, `DeepRegionKernelDiagonalBound.lean:28-31`):

```lean
theorem _root_.GlobalTheory.T.deepPoint_bound_cuspidalIsometricIntertwinerFamily : ∀ (B : RowsAut) (Cg : ℝ) (n₀ : ℕ) ...,
  8 ≤ n₀ → 1 ≤ q → CountHyp B Cg n₀ d p q b → ...

theorem rows_finiteDimensional : GlobalTheory.DSId.DecGap → GlobalTheory.FlagMeas.AbsoluteVolume →
  ∀ (B : RowsAut) (Cg : ℝ) ..., 8 ≤ n₀ → CountHyp B Cg n₀ d p q b → FiniteDimensional ℂ (...)

def DeepKernelBound : Prop := ∀ (Cg : ℝ) ..., 0 ≤ Cg → 8 ≤ n₀ → 1 ≤ q → CountHyp B Cg n₀ d p q b → ...
def DeepBound : Prop := ∀ Cg : ℝ, 0 ≤ Cg → ∃ n₀ : ℕ, ...
```

The first root (`(a)`) uses neither `(VS)` (`AbsoluteVolume`) nor `0 ≤ Cg`; `(b)` uses `AbsoluteVolume` (`(VS)`) but not `0 ≤ Cg`; `(c)` uses both `(VS)` and `0 ≤ Cg`. Changed (`P8_S6_c.tex:245-254`): let $C_g\in\R$ in the preamble without `(VS)`, moved `(VS)` onto `(b)`, and `(VS)` and $C_g\ge 0$ onto `(c)`. The printed proof uses `(VS)` only from `_The volume of \mathcal F_` (`line 268`), for `(b)` and `(c)`, so it remains complete.

### P8.S6.R11 (DEVIATION: list labels; corrected)

Bare `\begin{enumerate}` (`P8_S6_c.tex:310`) rendered `1., 2.`, while the text (`line 328`), proof (`lines 335, 337`), and remark (`line 341`) cite `(a), (b)`. Added `[label=\textup{(\alph*)},leftmargin=*]`. (On the math content: `(SW)` in `SiegelWeilUnitaryConvergent.lean:48` quantifies over all `M : ℕ` while the text prints `M ≥ 1`, and `(b)` drops the unused arbitrary predicate `P` in `count_constants_of_siegelWeil` line 15 as already noted in `res:P8.S6.R11.forms(1)`, making `(b)` stronger.)

### P8.S6.R12 (DEVIATION: strengthened hypothesis `(H4)` weakens theorem `(a)`; corrected)

Lean (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/LinkAltAltBis.lean:30-31`, `Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/CountT.lean:29-40`):

```lean
(h30 : Closed (D3 3 𝒜) fun Fm _ => Formalism.MainNotions.S.CountE.CountAllPointsClass
  Formalism.L2.SG.ThmSOwn.PLevT' Fm (c30 Fm.cOut).n0 (c30 Fm.cOut).A (c30 Fm.cOut).C (c30 Fm.cOut).c (c30 Fm.cOut).cb)

def PLevT' : ∀ I : AutInst, Measure I.Gf → ℕ → (I.Gf → ℂ) → Prop :=
  fun I μf g₀ e => I.IsLevelCharIdem μf g₀ e ∧ InstTie I ∧ 1 ≤ qqI I
```

The first root `link_alt_alt_bis` requires the point-counting property `CountAllPointsClass` only under the predicate `PLevT'` (level-character idempotents over instances with `InstTie` and `1 ≤ qqI`), whereas `(H4)` assumed `"the counting statement of P8.S6.R11 at every point"` without restriction (a stronger hypothesis, weakening `(a)`). Added `(it suffices that the counting statement holds for level-character idempotents over instances with the instance tie and positive real rank)` in `(H4)` (`P8_S6_d.tex:58`), preserving full compatibility with `(b)` and Step 3 of the proof (`lines 76, 90`).

### P8.S7.R02.L1 (DEVIATION: neighbouring combined statement; annotated)

Lean (`Development/.../InertiaEigenvalues/GroupAlgebraTracePatternIdempotentExchangeStatement.lean:8`, `TraceUnitriangularColumnVanishingIdempotentEqSumStatement.lean:8`):

```lean
theorem _root_.GlobalTheory.T.groupAlgebraTrace_patternIdempotent_exchange :
  ∀ (g : ℕ) [Fact g.Prime] (ψ : AddChar (ZMod g) ℂ), ψ ≠ 1 → ∀ (N k s : ℕ), N = k + 2 * s + 1 →
    ∀ χ : Gn g N → ℂ, IsClass χ → tr (eJ g N k s ψ) χ = tr (eJ' g N k ψ) χ

theorem _root_.GlobalTheory.T.trace_unitriangularColumnVanishingIdempotent_eq_sum_derivatives :
  ∀ (g : ℕ) [Fact g.Prime] (ψ : AddChar (ZMod g) ℂ), ψ ≠ 1 → ∀ (N k : ℕ), 1 ≤ k → k < N →
    ∀ χ : Gn g N → ℂ, IsClass χ → tr (eJ' g N k ψ) χ =
      (∑ i ∈ Finset.range k, wh ψ (der ψ i χ) * ((g : ℂ) ^ (k - i) - (g : ℂ) ^ (k - i - 1))) + wh ψ (der ψ k χ)
```

The first Lean root is only Step `(a)` of the printed proof (valid for all class functions `IsClass χ`, without `1 ≤ k` or `k < N`), while the printed lemma states the composition of Step `(a)` and the second Lean root (Step `(b)`, also valid for all class functions) specialized to characters `χ`. Kept the statement unchanged (used directly in `P8.S7.R02`) and inserted a short clarifying paragraph after `\Lean{...}` (`P8_S7.tex:71`).

---

## Build verification

All four edited files were recompiled with `build_section.py` after the final edits:

- `P8_S6_b_audit` (`sections/P8_S6_b.tex`): `OK`, `pages=9`, `undefined references (expected for other sections): 72`, `undefined control sequences: 0`, `multiply defined labels: 0`, `overfull boxes > 10pt: 0 (max 4pt)`.
- `P8_S6_c_audit` (`sections/P8_S6_c.tex`): `OK`, `pages=23`, `undefined references (expected for other sections): 13`, `undefined control sequences: 0`, `multiply defined labels: 0`, `overfull boxes > 10pt: 0 (max 0pt)`.
- `P8_S6_d_audit` (`sections/P8_S6_d.tex`): `OK`, `pages=6`, `undefined references (expected for other sections): 69`, `undefined control sequences: 0`, `multiply defined labels: 0`, `overfull boxes > 10pt: 0 (max 0pt)`.
- `P8_S7_audit` (`sections/P8_S7.tex`): `OK`, `pages=23`, `undefined references (expected for other sections): 44`, `undefined control sequences: 0`, `multiply defined labels: 0`, `overfull boxes > 10pt: 0 (max 2pt)`.

## NOT CHECKED

- Upstream definitions cited from outside these four files (`P3.S1.R16`, `P3.S4.*`, `P4.S4.R00a`, `P5.S3.*`, `P6.S6.R43*`, `P8.S2.*`, `P8.S3.R01`, `P8.S4.R07`, `P8.S5.*`, `P14.*`, `A.4.3`, `A.5.4`, `A.7.*`) were taken as stated there except where the underlying Lean structures were opened directly (`DataRows.lean`, `DataSpaces.lean`, `RhoDetPrimeEqMuTildeMulChiPow.lean`, `SiegelWeilUnitaryConvergent.lean`).
- Internal proof steps omitted into the `Ledger` remarks (`rem:P8.S6.R06.ledger`, `res:P8.S6.R11.ledger`, `rem:P8.S6.R12.ledger`, `res:P8.S7.R02.ledger`, `res:P8.S7.R07.ledger`) and elementary numerical constants inside proofs were not independently re-derived, beyond verifying that every edited statement's printed proof remains complete.
