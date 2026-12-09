# Statement audit, batch P7_h

Files checked against Lean (`E:/Riemann Hypothesis/lean-archive/lean/src`, read-only):
- [`P7_S7_h.tex`](file:///E:/Riemann%20Hypothesis/paper/tex/sections/P7_S7_h.tex) (18 numbered results: `P7.S7.R13a.L1`–`L6`, `R13a`; `R13b.L1`–`L6`, `R13b`; `R13c.L1`–`L3`, `R13c`; excluding 6 `.rem`/`.ledger` remarks)
- [`P7_S7_i.tex`](file:///E:/Riemann%20Hypothesis/paper/tex/sections/P7_S7_i.tex) (12 numbered results: `P7.S7.R13d.L1`, `L3`, `L4`, `R13d`; `R13e.L1`, `L2`, `R13e`; `R41.L1`–`L4`, `R41`; excluding 4 `.rem`/`.ledger` remarks)

Method: for every numbered result (`\label{res:<id>}` excluding `.rem` and `.ledger` remarks), the printed statement was compared against the Lean statement of the first root of its `\Lean` line (`rhq.py sig`/`src`/`file`), unfolding the underlying definitions, structures, and secondary roots where a unit states several lemmas or clauses. Printed proofs were checked wherever hypotheses differed or edits touched statement scope, to verify validity without missing proof repairs.

Convention for verdicts (matching `audit_P7_a.md`, `audit_P7_b.md`, and `audit_P7_i.md`):
- **EXACT**: matches the Lean first root (and further roots where bundled), or states a stronger form whose printed proof covers the strengthening, or restricts a dummy/parameter range only to the standing domain defined earlier in the paper (noted explicitly in the table).
- **DEVIATION**: differs from the Lean first root while remaining true (restricted range/specialization, missing shared hypothesis, wrong/downstream first root in `\Lean`, or notation discrepancy in an underlying definition).
- **WRONG**: false or ill-defined at a valid point of its stated range.

**Totals:** 30 numbered results audited (`18 + 12`): **22 EXACT** (many in stronger proved forms), **6 DEVIATION**, **2 WRONG**.
- **Statements corrected in `.tex`**: **6** (`P7.S7.R13a.L5`, `P7.S7.R13b.L1`, `P7.S7.R13b.L2`, `P7.S7.R13b.L5`, `P7.S7.R41.L3`, `P7.S7.R41.L4`), plus one shared notation paragraph fix in [`P7_S7_i.tex`](file:///E:/Riemann%20Hypothesis/paper/tex/sections/P7_S7_i.tex#L10) (restoring the odd-position twist $\lambda_v^{(s)}$) and two explanatory annotations after `\Lean` without altering the theorem statements (`P7.S7.R13e`, `P7.S7.R41`, following the `P7.S7.R41a.L8` precedent in `audit_P7_i.md`).
- **Needs proof repair**: **none** (`[]`); in every corrected item the existing printed proof (plus the odd-$s$ twist update inside the proof of `R41.L4`) covers the corrected statement cleanly.
- **Recompilation (`build_section.py ... --name <key>_audit`)**:
  - `P7_S7_h_audit`: OK, 28 pages, 0 undefined control sequences, 0 multiply defined labels (64 undefined cross-file references; 7 overfull boxes > 10pt, max 18pt).
  - `P7_S7_i_audit`: OK, 22 pages, 0 undefined control sequences, 0 multiply defined labels (92 undefined cross-file references; 2 overfull boxes > 10pt, max 16pt).
- Backups of unedited files: `E:/Riemann Hypothesis/paper/tex/build/scratch_audit_P7_h/orig/`.

---

## Summary Table

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| `P7.S7.R13a.L1` | `Formalism.G0.WalkSharpP.main` (`WalkSharp`) | EXACT | `I = {1,...,N}` matches `Fin V`; (W1)–(W8), `(W7)` restricted to `|B|=β+1`, `P`, `C`, `E` match Lean `prodIdealMap`/`AllButLE` | none |
| `P7.S7.R13a.L2` | `Formalism.InvariantFactorPaths.G0.invariant_factors_submodule` (+ `InvShift`, `lengthFromAllBut`) | EXACT | (a) `InvariantFactorsSubmodule`, (b) `InvShift`, (c) `lengthFromAllBut` (finite rank DVR module, `val(α) = length(O/span{α}).toNat`, `len < ∞` implied) match verbatim | none |
| `P7.S7.R13a.L3` | `Formalism.MainNotions.G.LatticeSystems.kappa_nonneg'` | EXACT | slightly more general: stated for any local Frobenius datum + dominant weight (Lean: an orbit `v` of `G : GAtP p`); printed proof uses only those hypotheses | none |
| `P7.S7.R13a.L4` | `Formalism.MainNotions.G.LatticeSystems.mna_finite` (+ `RemainingCountingStatement`, `RestWalk`) | EXACT | (a) shares `TrivStab` in the preamble (`mna_finite` uses only `FinClasses`, noted in `R13a.L4.ledger`); (b) has non-empty `W ⊆ V_G`, matching `RemainingCountingStatement` and `RestWalk` | none |
| `P7.S7.R13a.L5` | `Formalism.MainNotions.SelectionLemmas.Conclusion1` (+ `counting_statement_of_block_form`, `mna_free`) | WRONG | dropped edge case `V_G = ∅`: without an orbit, `O_G → K_G` need not be injective (`DataG.Places` only assumes `HidaSetting` per orbit `v`), so `M^{na}_G` can have torsion and fail to be free (Lean `mna_free` takes `v : Fin G.P.nV`), and L5's proof invoked `K_G` being fraction field (fault (a)); also L5 states `mna_free` + Part 1 (`AllButLE`) of `Conclusion1` (Part 2 under `m ∑ κ ≤ 1/2` is proved in `L6`) | added `V_G ≠ ∅` (so `O_G` embeds in fraction field `K_G`) plus explicit parenthetical noting the `V_G = W = ∅` inclusions still hold with `C = ∅`, `d^{na} ↦ 0` |
| `P7.S7.R13a.L6` | `Formalism.MainNotions.FormalGroupSystem.Pf.stmt6G` (`RamifiedSublatticeVolumeOfAdmissible`, `LemmaVVolumeGeneral`) | EXACT | stronger (proved): drops `adm9` (`Conclusion1`, proved inside L6 via `L5`); `adm3` (commuting `y_v`) is established in the notation paragraph; `A ≠ ∅` gives `V_G ≠ ∅` | none |
| `P7.S7.R13a` | `Formalism.L2.G.admissible_family_no_kernel` | EXACT | stronger (proved): states `(i)–(iii)` (`admG1` + stronger `vKge_zero` for all `F ∈ F_G`, `g ∈ ℝ`), dropping unused `Adm1F..Adm9F`, `NPDescF`, and omitting the `AdmF` passthrough (both `AdmF` and `unitBoundAtTwistedPlaces` documented in `R13a.rem(a)`) | none |
| `P7.S7.R13b.L1` | `Formalism.MainNotions.AuxBlock8.Pf.St.numStar_ev` (+ `NumStar`, `StarNumB.facts_ev`) | DEVIATION | first root `numStar_ev` holds for any `bo : ℝ` satisfying `SmallB` without `(adm5)`; printed L1 combined `numStar_ev` with third root `B.facts_ev`, replacing `SmallB` by `(adm5)` at `δ = ε/48` and `bo = b^{x^{-ε/2}}` (fault (b)) | added closing sentence giving the general `numStar_ev` form without `(adm5)` and for arbitrary `bo ∈ ℝ` (covered by existing proof lines 251–261) |
| `P7.S7.R13b.L2` | `Formalism.MainNotions.AuxBlock8.Pf.basics` (+ `lo_ge_cp`, `fl_nonneg`, `sum_dl_add_ep_le`, `St.orbit_facts`, ...) | DEVIATION | clauses `(d)` and `(e)` omitted `p` prime (only `(c)` wrote `for a prime p`), whereas Lean `lo_ge_cp`, `fl_nonneg`, `sum_dl_add_ep_le` all assume `p.Prime` and printed proof `(d)` relies on `(c)` (if `p ≤ 1`, `Pr_j` is undefined / `ϖ_1` divides by `0`); `(d)–(f)` also drop unused `GainBoundConstants`/`NumStar` fields (stronger) | added `and let p be a prime` to the shared preamble of `R13b.L2` |
| `P7.S7.R13b.L3` | `Formalism.MainNotions.AuxBlock8.Pf.tsum_odd` (+ `tsum_truncated_shift_le`, `St.kink`) | EXACT | `(b)` writes `e ∈ Q` with preamble scoping sums over odd `e` (matching `∀ e, Q e → Odd e`); `(c)` `n' ≥ 1` even (`Fin 0` vacuous) matches `St.kink` | none |
| `P7.S7.R13b.L4` | `Formalism.MainNotions.AuxBlock8.Pf.orbit_max_le` (+ `St.gU_lower`, `g_zero_ge_ask_sum`) | EXACT | `(a)` states `g_U - Pr ≤ Σ` (implied by `orbit_max_le`'s `max(g_U - Pr, max(g_0, 0)) ≤ Σ`); `(b)`, `(c)` match verbatim | none |
| `P7.S7.R13b.L5` | `Formalism.MainNotions.AuxBlock8.Pf.St.starAll_of` (`StarAt`, `StarAll`) | DEVIATION | restricted `bo ≥ 0`, whereas Lean `St.starAll_of` quantifies over all `bo : ℝ` (for `p < p_0`, `bo` does not enter; for `p ≥ p_0` at a candidate, `(N4)` supplies the bound) | changed `some bo ≥ 0` to `some C, bo ∈ ℝ` (proof untouched and valid) |
| `P7.S7.R13b.L6` | `Formalism.MainNotions.AuxBlock8.Pf.gain_bound_at_of_star` (+ `gain_bound_all_of_star`, `noop`) | EXACT | stronger (proved): uses `P7_S7_h`'s `lo` (smaller than Lean `G.lo` by `C r_G b' log x` at inert `X' ≤ p < p_0`); `N_m + 1 ≤ w_flat` in preamble used only for `(iii)`; includes `noop` | none |
| `P7.S7.R13b` | `Formalism.MainNotions.AuxBlock8.Pf.St.star_fam` (+ `remainingCountingStatement_of_restStar`) | EXACT | stronger (proved): `(a)` = `star_fam`, `(b)` = `remainingCountingStatement_of_restStar`, dropping unused `AdmFam` clauses (documented in `R13b.rem`) and using `P7_S7_h`'s `lo` | none |
| `P7.S7.R13c.L1` | `Formalism.MainNotions.AuxBlock8.Pf.numMean_ev` (`NumMean`) | EXACT | stronger (proved): replaces `adm5(ε/48)` by `La ≥ x^{ε - ε/48}`; all 7 fields of `NumMean` match `(M1)–(M6)` | none |
| `P7.S7.R13c.L2` | `Formalism.MainNotions.AuxBlock8.Pf.restHypI_ev` (`RestHypI`, `HypI`) | EXACT | printed assumes `C_{31} > 0` (the paper's domain for `C_{31}`) to obtain `N ≥ 1`; Lean allows any `C31 : ℝ` using only the upper bound of `adm1` and `log 0 = 0`; unused hypotheses noted in `L2.ledger` | none |
| `P7.S7.R13c.L3` | `Formalism.MainNotions.AuxBlock8.Pf.box_marg` (+ `sum_box_product_eq_mean`) | EXACT | stronger/explicit: replaces `NumMean` in `sum_box_product_eq_mean` by `W_A, W_B ≠ ∅` and proves `c ≥ 1` integer under `h_p ≠ 0`, `t_0 ∈ reps(p)`, `W ≠ ∅` (`W'` in preamble is unused in first sentence) | none |
| `P7.S7.R13c` | `Formalism.MainNotions.AuxBlock8.Pf.rest2` (+ `restW`, `size_alt_alt`) | EXACT | stronger (proved): drops unused `AdmFam` clauses (`R13c.rem`), combines `(a)` `MeanKappaBound`, `(b)` `WeightVectorExists`/`WReq`, `(c)` `size_alt_alt` | none |
| `P7.S7.R13d.L1` | `Formalism.MainNotions.AuxBlock8.admitted` (12 clauses) | EXACT | `(Adm1)–(Adm12)` and `AdmF` match clause-by-clause; `(Adm4)` 4 vs 5 inequalities noted in `R13d.L1.rem(i)`; `(Adm6)` uses `⌊c_G⌋₊ = ⌊c_G⌋` (`c_G = 4 S_c > 0`); `(Adm7)` states `log 0 := 0`; `(Adm10)` unions `V'` and `reps \ V'`; `lowU` uses `DGam > 0`. (`M_G, M^{na}_G` in `P7_S7_i` notation paragraph lacked odd-`s` twist `λ_v^{(s)}` before preamble edit) | notation paragraph L10 updated to twisted `λ_v^{(s)}` |
| `P7.S7.R13d.L3` | `Formalism.MainNotions.AuxBlock8.Pf.basics` (+ `lo_ge_cp`, `fl_nonneg`, `sum_dl_add_ep_le`, ...) | EXACT | stronger (proved): preamble assumes `p` prime; `(f)`, `(g)` drop unused `GainBoundConstants` hypotheses; uses `lo°` (= Lean `lo`) | none |
| `P7.S7.R13d.L4` | `Formalism.MainNotions.AuxBlock8.Pf.gain_bound_at_of_star` | EXACT | matches `GainBoundAtPairUniform` with `lo°` (= Lean `lo`) and `R13d.L3(e)` (`GainBoundAtPairUniform.1`) | none |
| `P7.S7.R13d` | `Formalism.MainNotions.AuxBlock8.Pf.stmtF` (`KudlaFamilyStatement`, `Conclusion1`, `ConclusionOnFamily`) | EXACT | stronger (proved): proves `GainBoundAll` (all pairs `(a,b)` in windows) with explicit `C(ε, K, C_{31}, C_e)` and `δ(x) = x^{-ε/2}` (first root `stmtF` packages `Conclusion₂` at standard weights; components 2–6 are in `R13c`, `R13e`, `R02` per `R13e.rem`) | none |
| `P7.S7.R13e.L1` | `Formalism.MainNotions.AuxBlock8.Pf.G5.prime_sum_facts_along_family` (+ `Nu.NumG5'`, `NumT`) | EXACT | stronger (proved): unconditional on admissions (`AdmFam` dropped), combines `NumG5'`/`PrimeSumNumericFacts` + `NumT` and sums `c_1 + c_{fl}` | none |
| `P7.S7.R13e.L2` | `Formalism.MainNotions.AuxBlock8.Pf.G5.ask_bounds` (+ `ask_high`, `sv_le`, `lo_bounds`, `fl_bounds`, `io_le`) | EXACT | `(a)–(e)` match verbatim (`p` prime fixed by `R13d.L3`) | none |
| `P7.S7.R13e` | `Formalism.L2.G.linkG_without_kernels` (+ `PointsLemma`, `WeightedPrimeSumBound`, `rest3`, `restT`) | DEVIATION | first root `linkG_without_kernels` proves the full gain link `LinkG Fm` (`P3.S4.R17`/`P7.S8.R08`); printed states `(a)` (`PointsLemma`, pointwise at any `C ≥ 0` via `latticeChain_succ_of_partial`) and `(b)` (`WeightedPrimeSumBound` via `restT`/`third_estimate_along_family`), components 3 and 6 of `Conclusion₂` (fault (c)) | statement kept; explanatory paragraph added right after `\Lean` line relating printed `(a),(b)` to the first root and further roots |
| `P7.S7.R41.L1` | `Formalism.L2.G.Model.lpBaseChange` (`LPBaseChange`) | EXACT | matches `LPBaseChange` verbatim (all `λ_0`, dominant and non-dominant) | none |
| `P7.S7.R41.L2` | `Formalism.MainNotions.G.Joints.linear_programming_input_of_hypotheses` (`OrbitLatticeBounds`) | EXACT | `adm6`, `adm7`, `StdSubAt`, `LPBaseChange`, `HypIAt`, `HypIIAt`, `rho ≤ rhoB` → `OrbitLatticeBounds` match verbatim | none |
| `P7.S7.R41.L3` | `Formalism.MainNotions.G.Joints.expBound_of` (`wExp`, `N0`, `deF`, `ellWt`, `EpDef`) | WRONG | ill-defined at `m' = 0`: `e_p(m', λ)` was defined for `m' ∈ ℕ` using `⌊log_p(ℓ(λ) + m')⌋`, hitting `log_p(0)` when `m' = 0` (`P7_S1.tex` defines `log_p y` only for `y > 0`, while Lean `Nat.log p 0 = 0` and `N0 1 = 0` give `0`) (fault (a)) | added `(with log_p 0 := 0, so that e_p(0, λ) = 0)` |
| `P7.S7.R41.L4` | `Formalism.MainNotions.G.Joints.weyl_sandwich_of_factors` (+ `weylSandwich_of_model`, `ModelSandwichG`) | DEVIATION | `P7_S7_i.tex:10` and `R41.L4` (statement and proof) used untwisted `λ_v(s)` instead of twisted `λ_v^{(s)}` (`lamAt` in `Hten`/`HtenW`); while `e_p(m_G, λ_v^{(s)}) = e_p(m_G, λ_v(s))`, the definition of `M_G` and `M^{na}_G` differed at odd `s`; also generalizes `weyl_sandwich_of_factors` to any datum at `p` and any `e ≥ ∑ e_p` (proved in print) | updated notation paragraph L10 and `R41.L4` statement & proof to twisted `λ_v^{(s)}` (noting `e_p(m_G, λ_v^{(s)}) = e_p(m_G, λ_v(s))`) |
| `P7.S7.R41` | `Formalism.L2.G.linkG_fam_noKer` (+ `linear_programming_input_of_hypotheses`, `weyl_sandwich_of_factors`) | DEVIATION | first root `linkG_fam_noKer` proves `LinkG Fm` from `FirstTheoremAtFamily`, `SecondTheoremAtFamily`, `La > 0`, `Ce ≥ 1`, `CbLarge`, `TrivStabFinClasses`, `StdSubAt`, `Adm2F`, `NPDescF`, `FamilyWindowLogBound`; printed states only its intermediate steps `(a)` (`OrbitLatticeBounds`, keeping `(HII)` explicit as noted in `R41.ledger`) and `(b)` (`(Adm9)` and `LatticeSandwich`) (fault (c)); also inherited untwisted `λ_v(s)` in `M_G`/`M^{na}_G` before L10 edit | statement kept (with L10 fix); explanatory paragraph added right after `\Lean` line relating `(a),(b)` to the first root and further roots |

---

## Details and Lean Evidence for `WRONG` and `DEVIATION`

### `P7.S7.R13a.L5` — WRONG (dropped edge case $\mathcal V_G=\emptyset$; corrected)

Lean (`Formalism/SharpRestriction/GrowthBounds/DataG.lean:33-54, 163-176`; `Formalism/SharpRestriction/GrowthBounds/LatticeSystems.lean:2354-2362, 2382-2438`):
```lean
structure Places (p : ℕ) (O Kf : Type) ... where
  ...
  nV : ℕ
  ...
  setting : ∀ v, HidaSetting p (n' v) (W v) (Qq v) O Kf (ι v) (σ v) (j v) w

theorem mna_free (G : GAtP p) (v : Fin G.P.nV) [Module.Finite G.O G.Mna] : Module.Free G.O G.Mna

def Conclusion1 (_D : D7) (G : GAtP p) : Prop := ... -- AllButLE clauses, then (m * ∑ κ ≤ 1/2 → ...)
theorem counting_statement_of_block_form (D : D7) (G : GAtP p) (hA : admitted D G) (hR : RemainingCountingStatement G)
    (hfin : Module.Finite G.O G.Mna) (hfree : Fin G.P.nV → Module.Free G.O G.Mna) : Conclusion1 D G
```
In Lean, the fraction-ring axiom `HidaSetting.frac_O : IsFractionRing O Kf` is attached to each orbit `v : Fin G.P.nV`, and `mna_free` explicitly requires an orbit `v : Fin G.P.nV`. When $\mathcal V_G=\emptyset$, the map $\cO_G\to K_G$ in the notation paragraph of `P7_S7_h.tex` line 9 is only a ring homomorphism from a DVR $\cO_G$ to a field $K_G$ and need not be injective (e.g. $\Z_p\to\F_p$), in which case $M^{\rm na}_G$ can have $\cO_G$-torsion and fail to be free, falsifying both the lemma's freeness assertion and line 133 of its proof ("and $\alpha\ne0$ in the field of fractions $K_G$").
**Change**: added $\mathcal V_G\ne\emptyset$ (so $\cO_G$ embeds in its fraction field $K_G$) to the hypothesis of `L5`, and added a closing parenthetical noting that when $\mathcal V_G=\mathcal W=\emptyset$ the two `AllButLE` inclusions still hold with $C=\emptyset$ and $d^{\rm na}$ replaced by $0$ (whereas freeness requires injectivity of $\cO_G\to K_G$). `L6` line 163 already proves $\mathcal V_G\ne\emptyset$ from $A\ne\emptyset$ before invoking `L5`, so no proof repair is needed. Also noted: `Conclusion1` omits freeness and appends the $m\sum\kappa\le\frac12$ length/saturation clauses, which are proved in `L6`.

### `P7.S7.R13b.L1` — DEVIATION (first root generalized vs combined; corrected)

Lean (`Formalism/SharpRestriction/GrowthBounds/LogarithmicSums/StarNum.lean:212-227`):
```lean
def SmallB (D : D7) (L : SizeData₂ D) (K : Consts) (C31 bo : ℝ) : Prop :=
  (∀ p : ℕ, p.Prime → (p : ℝ) < L.sc.p0 D.R.k → (D.R.k : ℝ) * Qp L.sc p ≤ L.sc.b') ∧
  (∀ p : ℕ, p.Prime → K.DII * (...) * Real.logb p L.sc.a ≤ L.sc.b') ∧
  (∀ p : ℕ, p.Prime → ... + 3 ≤ bo)

theorem numStar_ev (eps : ℝ) (K : Consts) (hK : K.Nonneg) (C31 : ℝ) (hC31 : 0 < C31) :
    ∀ᶠ x : ℝ in atTop, ∀ (D : D7) (L : SizeData₂ D), L.sc.x = x → L.sc.eps = eps → SizesAt L →
      ParameterChoice' D L → ∀ bo : ℝ, SmallB D L K C31 bo → ∀ C : ℝ, CStar eps K C31 ≤ C → NumStar D L K C31 C bo
```
The first root `numStar_ev` does not assume `(adm5)` and holds for every `bo : ℝ` satisfying `SmallB`; the third root `B.facts_ev` (`StarNumB.lean:159-162`) derives `SmallB` at `bo = b^{x^{-eps/2}}` from `(adm5)` at `δ = eps/48`.
**Change**: added a closing sentence stating that (without assuming `(adm5)` and for any $\mathrm{bo}\in\R$) clauses (N1), (N3) and the first two inequalities of (N2) hold once $x\ge x_2$ and $C\ge C_\star$, so (N1)–(N4) hold whenever the remaining two inequalities of (N2) and (N4) hold for that $\mathrm{bo}$. Existing proof lines 251–261 establish this without `(adm5)`, so no proof repair is needed.

### `P7.S7.R13b.L2` — DEVIATION (missing prime hypothesis in `(d)` and `(e)`; corrected)

Lean (`Formalism/SharpRestriction/GrowthBounds/LogarithmicSums/NotSingularOfCentral.lean:317-393`):
- `lo_ge_cp ... (p : ℕ) (hp : p.Prime) : 3 * cG L * Real.logb p (2 * L.sc.a) ≤ lo K L C bo p`
- `fl_nonneg (s : Scale) (C : ℝ) (hC : 0 ≤ C) (p : ℕ) (hp : p.Prime) : 0 ≤ fl D s C p`
- `sum_dl_add_ep_le ... (p : ℕ) (hp : p.Prime) ...`

Before editing, the preamble of `R13b.L2` did not assume $p$ was a prime (`for a prime $p$` appeared only inside `(c)`), leaving $p$ unquantified/unrestricted in `(d)` and `(e)` even though proof line 295 cites `(c)` (for `p` prime) and `Pr_j` in `P7.S1.R03(2)` is stated for primes (with $\varpi_p=p/(p^2-1)$ dividing by zero at $p=1$).
**Change**: added `and let $p$ be a prime` to the opening sentence of `R13b.L2` (matching `R13d.L3`).

### `P7.S7.R13b.L5` — DEVIATION (restricted range $\mathrm{bo}\ge0$; corrected)

Lean (`Formalism/SharpRestriction/GrowthBounds/LogarithmicSums/PartnerCountOfCentral.lean:842-847`):
```lean
theorem starAll_of (X : Inst D L) {K : Consts} (hK : K.Nonneg) (P : ParameterChoice' D L) {C31 C bo : ℝ}
    (A1 : adm1 D L X C31) (hC31 : 0 < C31) (Nn : NumStar D L K C31 C bo) : StarAll X K C bo
```
Lean quantifies over arbitrary `bo : ℝ` (without `0 ≤ bo`: `caseD` at `p < p_0` never involves `bo`, and `caseE` at `p_0 ≤ p < X'` uses `(N4)` directly). The printed lemma restricted to `bo ≥ 0`.
**Change**: replaced `for some $C$ and some $\mathrm{bo}\ge0$` with `for some $C,\mathrm{bo}\in\R$`. The printed proof never uses `bo ≥ 0` and needs no repair.

### `P7.S7.R13e` — DEVIATION (downstream first Lean root; annotated)

Lean (`Formalism/LocalToGlobal/GroupLattices/AdmissibleFamilyNoKernel.lean:224-240`, `SmallOrderPrimes.lean:37-64`, `LatticeChainSuccOfPartial.lean:189-192`):
```lean
theorem linkG_without_kernels {eps : ℝ} (Fm : FamP eps) (h1 : Adm1F Fm) ... (h9 : Adm9F Fm)
    (hE : ...) (hY : ...) (hLP : ...) (hEp : ...) (hd : NPDescF Fm) : LinkG Fm
```
The first root of the `\Lean` line proves the full gain link (`LinkG Fm`, i.e. `P3.S4.R17` / `P7.S8.R08`). The printed proposition states instead `(a)` (`PointsLemma`, generalized pointwise to any $C\ge0$ satisfying `R13d(ii)` via `latticeChain_succ_of_partial`) and `(b)` (`WeightedPrimeSumBound` via `restT` / `third_estimate_along_family`), which are components 3 and 6 of `Conclusion₂` (as noted in `R13e.rem`).
**Change**: statement preserved; added an explanatory paragraph after `\Lean` identifying the first root (`LinkG`) vs the printed components (following the `R41a.L8` precedent in `audit_P7_i.md`).

### `P7.S7.R41.L3` — WRONG (ill-defined at $m'=0$; corrected)

Lean (`Formalism/SharpRestriction/GrowthBounds/ObjPol.lean:225-230`; `Joints.lean:1462-1463`):
```lean
def ellWt [NeZero n] (lam : Fin n → ℤ) : ℕ := (lam 0 - lam (lastIdx n)).toNat
def deF (p n k : ℕ) : ℕ := Nat.log p (k + n - 1)
def N0 (n : ℕ) : ℕ := n * (n - 1) / 2
def wExp (p m : ℕ) (lam : Fin (m + 1) → ℤ) : ℕ := N0 (m + 1) * deF p (m + 1) (ellWt lam)
```
When $m'=0$ and $\lambda\in\Z^1$, $\ell(\lambda)+m'=0$, where `log_p(0)` is undefined by the paper's convention (`P7_S1.tex` line 8 defines `log_p y` only for `y > 0`), whereas Lean's `Nat.log p 0 = 0` and `N0 1 = 0` make `wExp p 0 lam = 0`.
**Change**: added `(with $\log_p0:=0$, so that $e_p(0,\lambda)=0$)` to the definition of $e_p(m',\lambda)$. Proof uses $m'=k-1\ge4$ and requires no repair.

### `P7.S7.R41.L4` (and `P7_S7_i.tex` notation paragraph) — DEVIATION (missing odd-position twist $\lambda_v^{(s)}$; corrected)

Lean (`Formalism/SharpRestriction/GrowthBounds/UnramifiedQuadraticSetting.lean:67-80`; `DataG.lean:28-31, 76-81`):
```lean
def lamAt {n' m : ℕ} (lam0 : Fin n' → Fin (m + 1) → ℤ) (s : Fin n') : Fin (m + 1) → ℤ :=
  if Even s.val then lam0 s else fun i => -lam0 s i.rev
def Hten ... := tensorLat O Kf fun s => H0 O m (lamAt lam0 s) (Λ s)
def HtenW ... := tensorLat O Kf fun s => Dl0 O m (lamAt lam0 s) (Λ s)
```
In [`P7_S7_i.tex`](file:///E:/Riemann%20Hypothesis/paper/tex/sections/P7_S7_i.tex#L10), `H(L)` and `H^W(L)` (hence `M^{na}_G` and `M_G`, used in `(Adm9)(b)`, `(Adm10)`, `(Adm11)`, `R41.L4`, `R41(b)`) were written with untwisted $\lambda_v(s)$ instead of $\lambda_v^{(s)}$ (`lamAt`). In `R41.L4` (`e_p(m_G, \lambda_v(s))` vs `e_p(m_G, \lambda_v^{(s)})`), numerically $e_p(m_G,\lambda_v^{(s)})=e_p(m_G,\lambda_v(s))$ because $\ell(\lambda^{(s)})=(-\lambda_{m'+1})-(-\lambda_1)=\ell(\lambda)$, so only the proof line 346 (`\nabla(\lambda_v(s); \Lambda_{v,s})`) and the underlying definition in line 10 actually differed at odd $s$.
**Change**: introduced the twisted components $\lambda_v^{(s)}$ in line 10 of `P7_S7_i.tex` (matching `P7.S7.R01(b)` and `P7_S7_h.tex` line 9), and updated `R41.L4` statement (`\lambda_v^{(s)}` with parenthetical equality) and proof line 346.

### `P7.S7.R41` — DEVIATION (downstream first Lean root; annotated)

Lean (`Formalism/LocalToGlobal/GroupLattices/AdmissibleFamilyNoKernel.lean:241-271`):
```lean
theorem linkG_fam_noKer {eps : ℝ} (Fm : FamP eps) (h14 : SecondTheoremAtFamily Fm) (h13 : FirstTheoremAtFamily Fm)
    (hLa : 0 < Fm.GK.La) (hCe : 1 ≤ Fm.cX.Ce) (hCb : Ev Fm fun x i => CbLarge Fm.GK (Fm.L x i).sc)
    (hE : Ev Fm fun x i => TrivialStabiliserFiniteClasses (Fm.D x i)) (hS : Ev Fm fun x i => Joints.StdSubAt (Fm.D x i))
    (h2 : Adm2F Fm) (hd : NPDescF Fm) (hCN : CornerGLContinuity.FamilyWindowLogBound Fm) : LinkG Fm
```
The first root in `\Lean` proves `LinkG Fm` by constructing `AdmF` and `hLP`/`hEp` inside its proof and applying `linkG_without_kernels`. The printed proposition states instead two internal intermediate steps of that proof: `(a)` `OrbitLatticeBounds` (from `linear_programming_input_of_hypotheses`, keeping `(HII)` explicit as noted in `R41.ledger`) and `(b)` `(Adm9)` and `LatticeSandwich` (`expBound_of` + `weyl_sandwich_of_factors` + `sandwich_of_exponent_clause`).
**Change**: statement preserved (inheriting the line-10 `λ_v^{(s)}` fix for `M_G`/`M^{na}_G`); added an explanatory paragraph after `\Lean` relating printed `(a),(b)` to the first root and the further roots.

---

## Notes on Stronger Forms and Subtle Points Checked

- **`lo` vs `lo°` between `P7_S7_h.tex` and `P7_S7_i.tex`**: `P7_S7_h.tex` lines 219–223 define `pr(p) = 0` unless `p` is inert and `p < X'`, whereas Lean's `G.lo` (`IsResidueClassZero.lean:381-389`) has `pr(p) = C r_G b' log x` at inert `p < p_0` even if `p ≥ X'`. `P7_S7_i.tex` line 55–61 explicitly defines `lo°` (= Lean's `G.lo`) and records the exact difference `C r_G b' log x` at inert `X' ≤ p < p_0`. Consequently, `R13b.L6(ii),(iii)`, `(eq:P7S7h-noop)`, and `R13b(b)` in `P7_S7_h.tex` (where `-lo` appears on the LHS) are slightly stronger than Lean at scales where `X' ≤ p < p_0` and agree identically once `p_0 ≤ X'`; their printed proofs in `R13b.L6` use only `lo ≥ 3 c_G log_p(2a)` and `pr, or ≥ 0`, so they are valid as printed.
- **Locally bound dummy letters**: `(Adm1)` in `R13d.L1` binds `d` and `e` in `{d : ...}`/`{e : ...}`, `R13b.L3(b)` and `R13c.L3` bind `c` (an integer or non-negative real distinct from level components), `R13c.L3` mentions an unused finite non-empty `W' ⊆ Z` in its first sentence before taking `W_A, W_B` in its second sentence, and `P7_S7_i.tex` line 10 writes `j_v : W_v → O_G` alongside lift indices `1 ≤ j ≤ m` later in `P7_S7_i`. None creates ambiguity inside any statement.

## NOT CHECKED

- **Lean proof bodies outside statement/definition unfolding**: in accordance with a statement audit, Lean proof bodies were inspected only where needed to confirm the mapping between printed hypotheses/conclusions and Lean definitions (e.g. `coreT`, `stmt6G`, `admissible_family_no_kernel`, `linkG_without_kernels`, `linkG_fam_noKer`, `remainingCountingStatement_of_restStar`, `expBound_of`, `numStar_ev`, `numMean_ev`, `restHypI_ev`, `lo_ge_cp`, `sum_box_product_eq_mean`, `latticeChain_succ_of_partial`).
- **Cited objects defined in earlier chunks/sections**: the internal formulas of `P3.S4.R01`–`R09`, `P3.S4.R15`–`R17`, `P3.S4.R25a.L2`, `P7.S1.R01`–`R03`, and `P7.S7.R01` (`HidaSetting`, `UnramifiedQuadraticSetting`, `IsGoodOrbit`, `D_I`, `D_II`, `t_I`, `t_II`, `kappa_II`, `kappa_I`, `dMinus`, `ParameterChoice'`, `SizesAt`, `GatTies`, `LatTied`, `ColumnChain.DGam_pos`, `vUnit`, `vGeLat`) were verified at their interfaces and argument lists in Lean where invoked here (`DataG.lean`, `IsResidueClassZero.lean`, `SmallOrderPrimes.lean`, `Joints.lean`, `DataKernels.lean`, `DataGatTies.lean`), rather than re-auditing Parts II–V or `P7_S7_a`–`g`.
- **Declaration counts in Ledger remarks** (e.g., line counts and dominated-declaration counts quoted in `R41.L1.ledger` and `R41.ledger`, and the detailed ledger summary of `R13a.L4.ledger`): not re-counted (`Ledger` remarks are excluded from the numbered results count).
