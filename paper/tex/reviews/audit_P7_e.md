# Statement audit, batch P7_e

Files: `sections/P7_S7_b.tex` (Part VII, Section 7, chunk 2: MV7, `P7.S7.R38`), `sections/P7_S7_c.tex` (chunk 3: Smith normal form over a PID, `P7.S7.R39`), `sections/P7_S7_d.tex` (chunk 4: Local Theorem A, `P7.S7.R21`).
Source of truth: `lean-archive/lean/src` (read only). Every printed numbered result (`\label{res:...}`, excluding `.Ledger` remarks) was compared against the first Lean root of its `\Lean` line (`rhq.py sig`/`src`), the underlying definitions and structures it unfolds to, and companion Lean roots carrying additional parts.

Totals: **40** numbered results (20 in `P7_S7_b.tex`, including `P7.S7.R38.R1` and excluding `P7.S7.R38.Ledger`; 1 in `P7_S7_c.tex`; 19 in `P7_S7_d.tex`, excluding unnumbered remarks `rem:P7S7R21-*`).
- **EXACT**: 36 (19 + 1 + 16)
- **DEVIATION**: 4 (`P7.S7.R38.L16` in `P7_S7_b.tex`; `P7.S7.R21.L1`, `P7.S7.R21.L3`, `P7.S7.R21.L5` in `P7_S7_d.tex`)
- **WRONG**: 0
- **NOT CHECKED**: 0
- **Statements edited**: 4 (plus the matching Conventions sentence in `P7_S7_d.tex`). `P7_S7_c.tex` is unchanged.
- **Proof repair needed**: none (0 `Ledger` remarks added; existing status/ledger remarks on `P7.S7.R38.L9, L10, L12, L13, Ledger` and `P7.S7.R21.L17, rem:P7S7R21-ledger` already cover unprinted proofs).

Recompiled (`build_section.py ... --name <key>_audit`):
- `P7_S7_b_audit`: `OK`, 19 pages, 0 undefined control sequences, 0 multiply defined labels, 3 undefined cross-file references (`res:A.3.4`), 6 overfull boxes > 10pt (max 32pt).
- `P7_S7_d_audit`: `OK`, 23 pages, 0 undefined control sequences, 0 multiply defined labels, 6 undefined cross-file references (`res:P7.S7.R01`, `res:P3.S4.R02`, `res:P7.S7.R38`, `res:P7.S7.R39`), 26 overfull boxes > 10pt (max 162pt, in `\Lean` lines).
- `P7_S7_c.tex` was not modified.

Originals of the three files before the audit: `build/scratch_audit_P7_e/orig/`.

Verdict rubric:
- **EXACT** = matches the Lean root (including mathematically equivalent reformulations, or a correctly proved stronger/composite form explicitly declared in the text and `\Lean` line).
- **DEVIATION** = differs from the Lean root in hypotheses, totality edge cases, or domain conventions while true (restricted/composite form, silent Lean convention, or ambiguous domain quantifier).
- **WRONG** = false, ill-defined at a point of its range, or not what Lean proves.

## Summary table

### `P7_S7_b.tex` (20 numbered results)

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| `P7.S7.R38.D1` | `Formalism.GM.M.Letters` | EXACT | Matches `Letters`, `MultiDeg`, `Pol`, `IntPol`, `PolZ`, `glAct`, `wt`, `GlStable`, `YCond`, `Y`, `YZ`, `fock`, `fockN`, `tieE`, `tieF`, `tiePhi`, `tiePhiAt`, `TieData`, `Admissible`, `setTies`, `S`, `phi`, `phis`, `thrUpTo`, `goodCount`, `bad`. Binomial denominator in (e) proved $\ge 1$; `sSup` in (g) bounded by $\rk L$. | none |
| `P7.S7.R38.D2` | `Formalism.GM.M.WtSpC` | EXACT | Matches `WtSpC`, `HWC`, `MMw`, `MMwZ`, `HasOrder`, `initPart`, `FilE`, `grLat`, `AdaptedBasisExists`, `GramDeterminantGradedHypothesis`, `Letters.snoc`, `freezeSub`, `freeze`, `tieGam`, `gSpan`, `Ffull`, `YYsp`, `smith_qp`. Fixed Smith decomposition choice deferred until after L3(c). | none |
| `P7.S7.R38.L1` | `Formalism.InvariantFactorPaths.MC.one_le_lgSeg` | EXACT | Matches `one_le_lgSeg`, `natLog_le_lgSeg`, `natLog_floor_lgSeg`, `choose_two_le`, `lgSeg`. Section conventions define $\floor{\log_p 0} := 0$ for (b) at $y=0$. | none |
| `P7.S7.R38.L2` | `Formalism.GM.TM.setTies_deg_mono` | EXACT | Matches `setTies_deg_mono`, `setTies_total_le`, `S_mono`, `takeD_setTies_update`, `takeD_total_eq`, `takeD_vec_last`. | none |
| `P7.S7.R38.L3` | `Formalism.CountingSumsFrames.finrank_lattice` | EXACT | Matches `finrank_lattice`, `finrank_of_lattice_basis`, `codim_inf_le`, `smith_qp`, `smith_form_p_adic_integers`, `existsAdaptedBasis`, `init_basis`, `mmw_ne_bot_box`; (d) adds $e_b \le \mathsf o_{\mathcal L}$ (proved in print). | none |
| `P7.S7.R38.L4` | `Formalism.GM.bad_criterion_holds` | EXACT | Stronger form: Lean's `BadCrit` includes saturation `SatIn L L₁`; printed drops saturation and proves it in full via Smith normal form of the Gram matrix (noted in `Ledger`). | none |
| `P7.S7.R38.L5` | `Formalism.CountingSumsFrames.y_le_thrUpTo` | EXACT | Matches `y_le_thrUpTo`, `phi_keeps`, `phi_pol`, `ycond_keep`, `ycond_top`, `peel`, `lcomp`. | none |
| `P7.S7.R38.L6` | `Formalism.GM.Top.valuation_window_lower_bound` | EXACT | Matches `ValuationWindowLowerBound` and `mahler_binomial_unit_ball`. | none |
| `P7.S7.R38.L7` | `Formalism.GM.Top.windowFullAP` | EXACT | Matches `WindowFullAP` (`IsCoprime d p` printed as $p \nmid \mathsf d$). | none |
| `P7.S7.R38.L8` | `Formalism.GM.Top.detBlockLead` | EXACT | Matches `DetBlockLead` and `det_block_norm`; makes Lean's `natDegree 0 = 0` explicit (`no condition when A_{ab} = 0`). | none |
| `P7.S7.R38.L9` | `Formalism.GM.gamma_degree_bound` | EXACT | Matches `GamDeg`, `GamLead`, `GamIntC`. | none |
| `P7.S7.R38.L10` | `Formalism.InvariantFactorPaths.MC.gram_hypothesis_of_log_bound` | EXACT | Matches `gram_hypothesis_of_log_bound`; $\rho = \mathsf r - 1$ already fixed in D2 (`v := X_{\mathsf K,\mathsf r-1}`). | none |
| `P7.S7.R38.L11` | `Formalism.InvariantFactorPaths.MC.meanGamX` | EXACT | Matches `MeanGamX` specialised to the fixed Smith decomposition $\mathrm N_{\mathsf E}(A_l)$ (mathematically equivalent since invariant factors over $\Z_p$ are unique up to units and permutation; printed proof applies verbatim to any Smith decomposition). | none |
| `P7.S7.R38.L12` | `Formalism.GM.DimensionMonotonicity.highest_weight_dim_monotone` | EXACT | Matches `WeightSpaceDimMonotone` and `MonoCount`. | none |
| `P7.S7.R38.L13` | `Formalism.InvariantFactorPaths.MC.partner_condition_holds` | EXACT | Composite of `YPartnerC`/`TieOpsX` (which assume `HypP`, `HypW` and arbitrary Smith decompositions) with `DischargeP`/`DischargeW` ($e_1 \ge \binom{\mathsf r}{2}\floor{\log_p(\dots)}$): explicitly declared in the `Status` paragraph and `\Lean` line. | none |
| `P7.S7.R38.L14` | `Formalism.InvariantFactorPaths.MC.pointMX_of_partner` | EXACT | Matches `PointMX` under L13(b)'s composite hypotheses (inherits L13(b)'s `DischargeP`/`DischargeW` form and fixed Smith decomposition). | none |
| `P7.S7.R38.L15` | `Formalism.GM.TM.grid_average` | EXACT | Matches `grid_average`. | none |
| `P7.S7.R38.L16` | `Formalism.InvariantFactorPaths.MC.theoremMXB` | DEVIATION | `TheoremMXB` assumes `HypP` and `HypW` in (vi) (and arbitrary Smith decompositions), whereas printed (vi) replaces `HypP` and `HypW` by the sufficient condition $e_1 \ge \binom{\mathsf r}{2}\floor{\log_p(\abs{\mathcal L[\mathsf n]}+\mathsf r-1)}$ without noting this composite (unlike L13). | added a parenthetical note at the end of the lemma explaining that Lean's (vi) assumes the integral type-projector and Weyl-lattice hypotheses of L13 |
| `P7.S7.R38` | `Formalism.InvariantFactorPaths.MC.Top.theoremMV7` | EXACT | Matches `TheoremMV7`, `ChainOrderLetters`, `ConditionShape`, `SizeHypothesis`, `lgSeg`, `kapSeg`, `epsSeg` (`\rho = \mathsf r - 1` binder does not enter the conclusion). | none |
| `P7.S7.R38.R1` | (no `\Lean` line) | EXACT | Accurately records unused `(b),(c)`, $\mathsf a \ge 0$, and proves both inequalities equating `bad_D` with the number of invariant factors vanishing or having valuation $> D$. | none |

### `P7_S7_c.tex` (1 numbered result)

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| `P7.S7.R39` | `Formalism.A.SmithData` | EXACT | Matches `SmithData`, `nonempty_smith_normal_form` (any PID, rank $\rho \ge 0$), `SmithExists` (DVR), and `SmithZp` ($\Z_p$ matrix form). Closing remark matches lack of divisibility/uniqueness in `SmithData`. | none |

### `P7_S7_d.tex` (19 numbered results)

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| `P7.S7.R21.L1` | `Formalism.MainNotions.flipOneThree.Inst` | DEVIATION | Two totality mismatches outside (W)/(HI): (1) $\mathrm{de}$ (`Loc.de`) and $s^\flat$ (`segData.sigma`) divide by $b'$, which can be $0$ in `Inst`, reading $u/0 := 0$ in Lean whereas Conventions claimed $u/0 := 0$ is only in L9–L10; (2) `Inst.winA` uses `Nat.floor`, so at $a=0$ with $a/(kY)+y_a < 0$, Lean gives $\mathcal W = \{0\}$ whereas printed `L1(vi)` gave $\emptyset$. | updated Conventions and added a parenthetical in L1 after derived quantities for $b'=0$; changed upper bound in L1(vi) to $\max(0,\floor{a+a/(kY)+y_a})$ and stated the $a=0$ convention |
| `P7.S7.R21.L2` | `Formalism.MainNotions.flipOneThree.HI` | EXACT | Matches `WindowHypotheses` (all 25 conjuncts), `CBound`, `HI` (`(H1)`–`(H4)`), and `InWin` (`lies in the window`). | none |
| `P7.S7.R21.L3` | `Formalism.MainNotions.G.SegBlock` | DEVIATION | `specConst`, `segChain`, and `segTies` are defined on arbitrary blocks $b$ (not assumed kept) using truncated $\N$-subtraction (`coarseA - b.w`, `coarseC - b.sg`, `coarseA - b.o`), whereas Conventions stated all unmarked $\N$-subtractions are exact (even though L3 marked $A_i(b), C_i(\alpha,b), z_+$ with $\dot-$). | replaced `-` by `\dot-` in $\mathrm{sp}_b$ (iv), $\deg(2i+1)$ (v), and $z_l$ (vi), and added a sentence noting they are exact on kept blocks |
| `P7.S7.R21.L4` | `Formalism.MainNotions.G.fock` | EXACT | Matches `fock`, `ChainLetters`..`YjtZ`, `BVar`..`blockLat`, `segLat`, `segForm`, `GoodSub`, `badShare`, `kapT`; (vii) records Lean's $0$ convention for infinite rank. | none |
| `P7.S7.R21.L5` | `Formalism.MainNotions.flipOneThree.admitted` | DEVIATION | (A4)--(A7) preamble said "over an arbitrary discrete valuation ring or field of characteristic $0$" leaving ambiguous whether `(A4)`, `(A5)`, `(A7)` hold over fields, whereas Lean quantifies `ArchimedeanSignatureMatching`, `adm5`, `adm7` strictly over DVRs and `adm6` over fields of characteristic $0$; `(A7)` also implicitly used $\kappa \in \Z^{r'+1}$ and left $e \in \N$ unquantified. | specified `(A4), (A5), (A7)` over an arbitrary discrete valuation ring $R$ and `(A6)` over a field $R$ of characteristic $0$, and made $\kappa \in \Z^{r'+1}$ and `for every e \in \N` explicit in `(A7)` |
| `P7.S7.R21.L6` | `Formalism.MainNotions.G.CountingStatementReduction.badShare_le_one` | EXACT | Matches `badShare_le_one`, `badShare_le_of_goodShare`, `GoodSub_mono`, `segSub_good`; finite rank matches the domain where L4(vii) defines $\kappa$. | none |
| `P7.S7.R21.L7` | `Formalism.MainNotions.G.CountingStatementReduction.kept_finite` | EXACT | Matches `kept_finite`, `finrank_blockLat`, `restRk_proved`, `finrank_segSub`. | none |
| `P7.S7.R21.L8` | `Formalism.MainNotions.G.CountingStatementReduction.keptSum_eq_classes` | EXACT | Matches `keptSum_eq_classes`, `MCl_eq`, `mCl_factor`, `restFlat_proved`, `restFlat_exp` (note: at $s=0, a\ge 1, h<0$ in (c) both sides equal $1 \cdot \mathrm{MCl}(\alpha')$, and for $s\ge 1$, $\alpha \in \mathcal W^s$ implies $h \ge a \ge 1$). | none |
| `P7.S7.R21.L9` | `Formalism.MainNotions.G.CountingStatementReduction.double_count` | EXACT | Matches `double_count` (restricts $\mathsf r$ to non-negative functions, implied by $\mathsf m \ge 0$ on $\delta \sim x$; explicit $u/0 := 0$ convention). | none |
| `P7.S7.R21.L10` | `Formalism.MainNotions.G.CountingStatementReduction.counting_statement_of_digit_class_rank` | EXACT | Matches `SegmentWeightedCountingBound` + `counting_statement_of_digit_class_rank_form`. | none |
| `P7.S7.R21.L11` | `Formalism.MainNotions.G.CountingStatementReduction.HIFacts` | EXACT | Matches `HIFacts`, `hiFacts`, `SegFacts`, `segFacts`. | none |
| `P7.S7.R21.L12` | `Formalism.MainNotions.G.SymmetricFormBlocks.levels` | EXACT | Matches `levels`, `lv`, `gB`, `Ljj`, `degFact`, `bejj`, `badLvl`, `badY`, `dimY`, `dXi`, `rL`, `blockBadness`, `kapS`, `D1r`, `levelPassageLoss`, `cbox`, `topA` (empty max = $0$ stated), `upd`, `idx`, `tiePhi`, `BlockData.phiAll` (order $\phi_0 \circ \dots \circ \phi_{t_{\rm seg}-1}$ and outermost tie verified). | none |
| `P7.S7.R21.L13` | `Formalism.MainNotions.G.SymmetricFormBlocks.restFree_proved` | EXACT | Matches `restFree_proved` (`segFacts` hypotheses match L11(b)). | none |
| `P7.S7.R21.L14` | `Formalism.MainNotions.G.SymmetricFormBlocks.ratioCondition_of_segFacts` | EXACT | Matches `ratioCondition_of_segFacts`. | none |
| `P7.S7.R21.L15` | `Formalism.MainNotions.G.SymmetricFormBlocks.restDepth_proved` | EXACT | Matches `restDepth_proved` (`18*(1+CM)+20 <= C`, `1 <= CYb`). | none |
| `P7.S7.R21.L16` | `Formalism.MainNotions.G.SymmetricFormBlocks.assemble` | EXACT | Matches `assemble` (generalises `Wn : Finset ℕ` to an arbitrary finite set $\mathsf V$, proved directly). | none |
| `P7.S7.R21.L17` | `Formalism.MainNotions.G.SymmetricFormBlocks.RestOpenE` | EXACT | Matches `RestOpenE` with existential $C_M \ge 0$ instantiated to $C_M = 1$ from `openE_of_open4`/`restTM_closed`/`restTM_exists` (which Lean proves unconditionally from `RestOpen4E`; explicitly documented in `rem:P7S7R21-ledger` and `\Lean`). | none |
| `P7.S7.R21.L18` | `Formalism.MainNotions.G.SymmetricFormBlocks.segment_weighted_counting_bound_of_all_remaining_bounds` | EXACT | Matches `segment_weighted_counting_bound_of_all_remaining_bounds` combined with L13–L15 (`restAllE_of_open`'s body) to take `(LB1)`–`(LB4)` directly. | none |
| `P7.S7.R21` | `Formalism.MainNotions.G.GramWindowAlt.theorem_A_closed_form_holds` | EXACT | Matches `IntegralityFromMetricForLargeConstants` / `TransportedAlt` / `Conclusion1` in every quantifier, threshold order, and bound; dropped unused `D : D7` parameter noted after L1. | none |

---

## Details: DEVIATION

### 1. `P7.S7.R38.L16` (`P7_S7_b.tex`, general mean-value bound)

First Lean root (`Formalism/ThetaLogCoordinates/PartnerMeanCoordinates/TheoremMXB.lean:118-130`):
```lean
def TheoremMXB : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (N r : ℕ) [NeZero N] [NeZero r] (LL : Letters N) (T : TieData)
    (Xb : ℕ) (E κ κ4 lgv : ℝ) (e1 : ℕ) (Yl n₀ dd : Fin T.t → ℕ) (ρ : Fin r),
    ...
    (∀ n ∈ Fintype.piFinset (fun i => (range (Yl i)).image (fun j => n₀ i + dd i * j)),
      HypP p (LL.setTies T n) ρ e1 ∧ HypW p (r := r) (LL.setTies T n) e1 ∧
      ∀ i, GramDeterminantGradedHypothesis p ((LL.setTies T n).takeD (T.pos i + 1)) T.J (T.thrUpTo i) ρ κ4) →
    ...
```
In `StatementF.lean:8-13`, `DischargeP` and `DischargeW` prove `HypP` and `HypW` from `kapC p r LL.total ≤ e1` (`kapC` = $\binom{r}{2} \floor{\log_p(\abs{\mathcal L} + r - 1)}$). Printed `L16(vi)` states $e_1 \ge \binom{\mathsf r}{2}\floor{\log_p(\abs{\mathcal L[\mathsf n]}+\mathsf r-1)}$ in place of `HypP` and `HypW`, making the lemma strictly weaker (composite) relative to `TheoremMXB`, and (unlike `L13`) carried no note explaining this and did not cite `DischargeP`/`DischargeW` in `\Lean`.

**Change:** Added a one-sentence parenthetical at the end of `L16` explaining that condition `(vi)` in Lean assumes the integral type-projector and Weyl-lattice hypotheses of `L13`, and that the printed statement is the composite proved from `L13`. Proof unchanged; no proof repair needed.

### 2. `P7.S7.R21.L1` (`P7_S7_d.tex`, local segment instances)

Lean sources (`ColumnSystems.lean:47`, `ObjSeg.lean:321-322`, `FlipOneThree.lean:23-73`):
```lean
def Loc.de (X : Loc) (C0 Cde : ℝ) : ℝ := Cde * X.N1 * X.La C0 / X.k + 2 * (X.bh - X.bl) / X.b'
-- ObjSeg.lean:321-322
sigma := ((List.finRange (segS TT j)).filter
  (fun i => (p : ℝ) ^ ((segDists TT j).get i) < (a : ℝ) / b')).length
-- FlipOneThree.lean:73
def winA : Finset ℕ := Finset.Icc X.L.a ⌊(X.L.a : ℝ) + X.L.a / (X.L.k * X.L.Y) + X.xa⌋₊
```
1. Outside `(W5)`, `X.L.b' : ℝ` is unconstrained and may vanish; Lean returns `0` for `u / 0` in `de` and `s^\flat` (consumed by `L3`, `L4`, `L7`, `L8` without `(W)`), whereas the Conventions paragraph asserted that real division by $0$ is read as $0$ *only* in `L9` and `L10`.
2. `winA` uses `Nat.floor`. When `a = 0` and $a/(kY) + y_a < 0$ (allowed outside `(HI)`), `Nat.floor` evaluates to `0` so `winA = {0}`, whereas printed `L1(vi)` ($\{\alpha \in \Z : a \le \alpha \le a + a/(kY) + y_a\}$) gave $\emptyset$.

**Change:** Updated the Conventions paragraph to declare $u/0 := 0$ for divisions by $b'$ in `de` and $s^\flat$ outside `(W)` alongside $a/(kY)$; added the corresponding note after derived quantities in `L1`; updated the upper bound in `L1(vi)` to $\max(0,\floor{a+a/(kY)+y_a})$ and explicitly recorded the $a=0$ case. No proof repair needed.

### 3. `P7.S7.R21.L3` (`P7_S7_d.tex`, blocks of the segment)

Lean source (`ObjSeg.lean:183, 194, 212`):
```lean
-- segChain (line 183):
else (if ((topOf a h : Fin s) : ℕ) < S.sigma then coarseC p S aTop b (topOf a h) - b.sg (topOf a h)
      else coarseC p S aTop b (topOf a h))
-- segTies (line 194):
z := fun l => coarseA p S b (uTop S l) - b.o (uTop S l)
-- specConst (line 212):
def specConst ... : ℕ :=
  ∏ i : Fin s, if (i : ℕ) < S.sigma then (coarseA p S b i - b.w i).factorial * (b.sg i).factorial else 1
```
All three definitions apply to arbitrary blocks `b` (not assumed kept; e.g. `L4` and `L7(b)` apply `sp_b`, letter data, and ties to general `b`), where Lean uses truncated $\N$-subtraction `\dot-` (`w_i <= A_i(b)`, `g_i <= C_i`, `o_{u_l} <= A_{u_l}(b)` only hold on kept blocks). Printed `L3` already wrote `\dot-` for `A_i(b)`, `C_i(\alpha, b)`, `z_+` while leaving `-` unmarked in (iv), (v), (vi), contradicting the Conventions claim that unmarked $\N$-subtractions are exact.

**Change:** Replaced `-` by `\dot-` in $\mathrm{sp}_b$, $\deg(2i+1)$, and $z_l$, and added a sentence stating that these three subtractions are exact on kept blocks. No proof repair needed.

### 4. `P7.S7.R21.L5` (`P7_S7_d.tex`, admissible instances: `(A4)`--`(A7)`)

Lean sources (`FlipOneThree.lean:208-255`):
- `ArchimedeanSignatureMatching` (`(A4)`): `∀ (O : Type) [CommRing O] [IsDomain O] [IsDiscreteValuationRing O] (r : ℕ) ... 1 ≤ r → ...`
- `adm5` (`(A5)`): `∀ (O : Type) [CommRing O] [IsDomain O] [IsDiscreteValuationRing O] (r : ℕ) ... 1 ≤ r → ...`
- `adm6` (`(A6)`): `∀ (K : Type) [Field K] [CharZero K] (r : ℕ) ... (h1 : 1 ≤ r), ...`
- `adm7` (`(A7)`): `∀ (O : Type) [CommRing O] [IsDomain O] [IsDiscreteValuationRing O] (r : ℕ) (c : ℤ) (ka : Fin (r + 1) → ℤ), ... ∧ (∀ f ∈ ..., ∀ e : ℕ, ...)`

Printed `(A4)`--`(A7)` opened with *"over an arbitrary discrete valuation ring or field of characteristic $0$"* without specifying that `(A4)`, `(A5)`, `(A7)` are quantified only over discrete valuation rings `O` (not fields) while `(A6)` is over fields `K` of characteristic `0`; also `(A7)` used $\kappa$ of length $r'+1$ after line 311 only introduced $\kappa \in \Z^{r'}$, and left $e \in \N$ unquantified.

**Change:** Specified `(A4), (A5), (A7)` over an arbitrary discrete valuation ring $R$ and `(A6)` over a field $R$ of characteristic $0$, noted $\kappa \in \Z^{r'+1}$ in `(A7)`, and quantified `for every e \in \N`. (Clauses `(A4)`--`(A7)` are unused in the proof.) No proof repair needed.

---

## Notes on composite/specialised `EXACT` forms and totality conventions

- **Totality conventions checked across all 3 files:**
  - `Real.log` / `Real.logb`: covered in `P7_S7_b.tex` Conventions ($\floor{\log_p 0} := 0$) and `P7_S7_d.tex` Conventions ($\log 0 = \log_p 0 := 0$, $\log y := \log\abs y$ for $y < 0$); inside `(W)`/`r >= 2` all arguments are $\ge 1$.
  - Real `u/0 = 0`: explicit in `P7_S7_d.tex` Conventions (`a/(kY)` at `Y=0`; now also `u/b'` at `b'=0` in `L1`) and in `L9`, `L10`.
  - Truncated $\N$-subtraction: audited across every subtraction in all 40 statements; honest everywhere in `P7_S7_b.tex` (`Yl i - 1` under `1 <= Yl i`, `r + z - 1` under `r >= 1`, `bad = finrank - goodCount`), `P7_S7_c.tex`, and `P7_S7_d.tex` (`LevelOK` bounds `j_l, j_+`, `gB` levels, `bad`) after fixing `L3(iv)-(vi)`.
  - Junk/infinity conventions: `Polynomial.natDegree 0 = 0` explicit in `P7.S7.R38.L8`; `finrank = 0` on infinite-rank modules explicit in `P7.S7.R21.L4(vii)`; empty `Finset.sup` = `0` in `topA` explicit in `P7.S7.R21.L12(vi)`.
- **Fault (d) (letter reuse within a single statement):** All 40 statements were checked for single-letter collisions; none remain in the current texts (`P7.S7.R21.L9` uses `\mathsf n, \mathsf r, \mathsf m`; `L10`/`L18` use `\mathfrak g`; `L16` uses `w''`; `P7_S7_b.tex` uses sans-serif local parameters cleanly). Note: section-level reuse in `P7_S7_d.tex` of global C.1 letters (`b, c, k, j, u, ...`) across different statements follows the notation choices of the formalization already flagged to the editors in the chunk review and does not create intra-statement ambiguity.
