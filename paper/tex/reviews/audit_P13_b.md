# Statement audit, batch P13_b

Files audited: `E:/Riemann Hypothesis/paper/tex/sections/P13_S3_b.tex` (12 results), `P13_S4_a.tex` (15), `P13_S4_b.tex` (12), `P13_S4_c.tex` (6). Total 45 numbered results (`\label{res:...}` on a theorem, proposition, or lemma; remarks carrying a `res:` label — `rem:P13.S4.R15.Rem` / `\label{res:P13.S4.R15.Rem}`, `res:P13.S4.R15.Ledger`, `res:P13.S4.R02.L.ledger`, `res:P13.S4.R02.ledger` — are excluded from the numbered count).

Source of truth: `E:/Riemann Hypothesis/lean-archive/lean/src` (read-only), through `rhq.py sig/src/file`.

Totals: EXACT 31, DEVIATION 14, WRONG 0. Statements corrected: 14 `DEVIATION` statements (plus notation-only repairs affecting 2 `EXACT` statements in `P13_S4_c.tex` — `P13.S4.R02.L4` and `P13.S4.R02` — as well as shared conventions/notation paragraphs in `P13_S4_b.tex` and `P13_S4_c.tex`). Two proofs need repair (`P13.S3.R09.L3` and `P13.S4.R15.L3`; a `Ledger` remark was added directly after each proof).

Edited files: `P13_S3_b.tex`, `P13_S4_a.tex`, `P13_S4_b.tex`, `P13_S4_c.tex`. All four recompile cleanly (`P13_S3_b_audit`: 15 pages, `P13_S4_a_audit`: 19 pages, `P13_S4_b_audit`: 24 pages, `P13_S4_c_audit`: 11 pages; all with 0 undefined control sequences and 0 multiply defined labels). Backups of the four files as found: `E:/Riemann Hypothesis/paper/tex/build/scratch_audit_P13_b/*.orig`.

## 1. Table

### P13_S3_b

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P13.S3.R09.L1 | `Formalism.BranchingDeterminantCap.levelCompare_statement` | EXACT | combines `Formalism.HN.twist` (part (a)) with `LevelCompare` (part (b)); matches `0 < h`, `R.FG`, `R' ≠ ⊥`, `R' ≤ R`, `h • R ⊆ R'` | none |
| P13.S3.R09.L2 | `Formalism.L2.GlobalTheoryTheory.DivPassage.LevelAmb.levelFacts` | DEVIATION | special case: preamble and statement fixed the scale factor to `|P_l|`, whereas `levelFacts` takes an arbitrary integer `h : ℕ`, `0 < h` in `EmbAt` and `SandAt` (extra conclusions `R_l` FG, `\mathbb K R_l = \mathbb K^{D_l}`, `D_l ≥ 1`, `|\slope - \slope| ≤ \log|P_l|`, `|\mumax - \mumax| ≤ \log|P_l|` are proved) | generality sentence added at the end of the lemma for arbitrary integers `h_l \ge 1` (printed proof works verbatim) |
| P13.S3.R09.L3 | `Formalism.BranchingDeterminantCap.meanTransferBound` | DEVIATION | special case: printed statement fixes `ka = 0` (`\mu'_0 = \mu_0`, `\mu'_1 = \mu_1`) while `TransferMean` takes `\varkappa \ge 0` and `\mu'_0, \mu'_1` with `|\mu'_l - \mu_l| \le \varkappa\lambda` and `\vartheta_s \le \mathsf r_s(H+\varkappa\lambda)` | generality sentence with `\varkappa \ge 0` and `\mu'_0, \mu'_1` added; `Ledger` remark `rem:P13.S3.R09.L3.ledger` added after proof (proof repair needed) |
| P13.S3.R09 | `Formalism.L2.GlobalTheoryTheory.DivPassage.passage_from_levels` | DEVIATION | special case: printed proposition derives `(R1)-(R4)` from `R07` + multiplicity one `(i)` and uses `|P_l|, |G|`, whereas `PassageFromLevels` assumes `(R1)-(R4)` and arbitrary `h_0, h_1, \mathsf G \ge 1` directly without `G` or `(i)` | generality sentence added to the proposition for arbitrary `h_0, h_1, \mathsf G` and `(R1)-(R4)` (already noted in `rem:P13.S3.R09.form`; proof already establishes the general step) |
| P13.S3.R10.L1 | `GlobalTheory.T.multiplicity_linearCharacter_eq_characterSum` | EXACT | stronger: also states and proves the idempotent `\epsilon` with image `W^{(H,\theta)}` | none |
| P13.S3.R10.L2 | `GlobalTheory.FinGL.RootExchange.finrank_eig_le` | DEVIATION | special case: assumes `\Gamma` is a finite group, whereas `finrank_eig_le` (and `finrank_eig_conj`) take an arbitrary group (`[Group G]`) with `[Finite A]`, `[Finite B]` in (a) | parenthetical generality sentence added for possibly infinite `\Gamma` (proof works verbatim) |
| P13.S3.R10.L3 | `GlobalTheory.T.symmetricPositionCharMultiplicity_succ_eq` | EXACT | adds the immediate induction corollary `n(\pi; c, k) = n(\pi; 0, k)` for `c + k + 1 ≤ r` | none |
| P13.S3.R10.L4 | `GlobalTheory.FinGL.nPos_parInd` | EXACT | (a) `levi_whittaker_eq_one_of_cuspidal`, (b) `whDim_parInd_eq_one`, (c) `nPos_parInd`; `IsCuspDatum` uses `Monotone b` (interval partition) | none |
| P13.S3.R10.L5 | `GlobalTheory.FinGL.sum_numBlockSets_mul_gamma_two_sided_bounds` | DEVIATION | special case: restricted `\mathscr B` to partitions into intervals, whereas Lean quantifies over any `b : Fin r → ℕ` (partition into arbitrary non-empty subsets) | restated for any partition of `{1,\dots,r}` into non-empty subsets (in particular, intervals); proof works verbatim |
| P13.S3.R10.L6 | `GlobalTheory.FinGL.MultSharpPf.levelMult_ofLocal` | DEVIATION | special case in (b): `MultProd` takes real `f, r : ℝ` with `r ≥ 1`, `card Pv = 2f`, and `q v ≥ g` (no `q v ≥ 2` when `Pv = ∅`); print restricted `f, r` to integers and assumed `N_v ≥ \max(g_{\min}, 2)` | (b) generalised to real `f, r` and `N_v \ge g_{\min}`; proof updated with the `\mathcal P\ne\emptyset \Rightarrow g_{\min}\ge 2` (and `\mathcal P=\emptyset`) check |
| P13.S3.R10.L7 | `GlobalTheory.T.exists_rep_realising_char_of_multiplicity_one` | EXACT | matches `IsAbsIrrChar` and `τ.asAlgebraHom` surjectivity (unfolded via `irr_of_surj`, `scalar_of_surj`) plus `L1` | none |
| P13.S3.R10 | `GlobalTheory.passIn3_of_rows` | DEVIATION | fault (c) (upstream abstraction): `passIn3_of_rows` is the downstream bundle theorem producing `PassIn3` (Part XIV), whereas the printed proposition prints the abstract `\prod \GL_r(\F_v)` statement without `ratMuP` / `laTie` | added concluding sentence referencing `rem:P13.S3.R10.family` and `rem:P13.S3.R10.ledgerB` for the full `PassIn3` passage input |

### P13_S4_a

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P13.S4.R15.L1 | `Formalism.LatticeBaseChangeAlt.BQuot.ql` | EXACT | matches `ql_mono_left`, `ql_anti_right`, `ql_le_of_le_sup`, `ql_triangle`, `ql_le_of_map`, `ql_map_le` | none |
| P13.S4.R15.L2 | `Formalism.LatticeIndexTer.IsLat` | EXACT | (a)-(d) match `lattice_quotient_finite`, `lattice_index_add`, `lattice_index_scale` (`IdxScale` uses `-s` in both sides), `IndexLastStep` | none |
| P13.S4.R15.L3 | `Formalism.LatticeBaseChangeAlt.lengthBaseChangeLocal` | DEVIATION | fault (c) / special case: `LengthBaseChangeLocal` holds for any DVR homomorphism sending `\varpi ↦ u \varpi_1^\varepsilon` (`\varepsilon \in \N`, not necessarily local if `\varepsilon=0`), concluding `\len_{O_1}(O_1\otimes_O Q) = \varepsilon\,\len_O Q`; print fixed `e_0 = 1` and only stated (a)-(e) | general ramified equality added at the end of L3 (with `e_0 \in \N`, `\upsilon \in O'^\times`, avoiding fixed letters `\varepsilon, u`); `Ledger` remark `rem:P13.S4.R15.L3.ledger` added after proof (proof repair needed) |
| P13.S4.R15.L4 | `Formalism.MainNotions.Gaps.T0.LocalStepQ` | EXACT | stronger: omits the unused Lean hypothesis `∀ j, th j ∈ M` | none |
| P13.S4.R15.L5 | `Formalism.LatticeBaseChangeAlt.LevelsChain` | EXACT | stronger: part (β) uses `T ω_s + 1 ≤ e` (`levelsChain_of_add_one_le`) rather than `e = ⌈T(ν_s + 1)⌉` | none |
| P13.S4.R15.L6 | `Formalism.MainNotions.Gaps.EtaleWeightGaps.levelsQDesc` | EXACT | stronger: omits unused `h2 : ∀ i, th i ∈ M` | none |
| P13.S4.R15.L7 | `Formalism.MainNotions.Gaps.EtaleWeightGaps.In64` | EXACT | matches `ind_claim` and `in64` | none |
| P13.S4.R15.L8 | `Formalism.MainNotions.Gaps.SizeBoundsAlt.detPoly` | EXACT | matches `br_nonempty`, `len_le_gaussC`, `len_Zm_le` | none |
| P13.S4.R15.L9 | `Formalism.MainNotions.Gaps.EtaleWeightGaps.quot_len_le` | EXACT | matches `quot_len_ne_top` and `quot_len_le` | none |
| P13.S4.R15.L10 | `hasse_order_bound` | EXACT | stronger: proves `D^β x ∈ H(κ_F)` and removes `|β| ≤ a_0 - 1` | none |
| P13.S4.R15.L11 | `Formalism.MainNotions.Gaps.EtaleWeightGaps.LenBase` | EXACT | matches `LenBase` | none |
| P13.S4.R15.L12 | `Formalism.MainNotions.Gaps.EtaleWeightGaps.LenPoleL` | EXACT | matches `LenPoleL` (`InLift T` = `(LL)`) | none |
| P13.S4.R15.L13 | `Formalism.MainNotions.Gaps.EtaleWeightGaps.localBound` | EXACT | stronger: combines `localBound` and `localIdx` for general `c' ≥ 0` and `v_{\mathfrak z} ≥ 0` | none |
| P13.S4.R15.L14 | `Formalism.MainNotions.Gaps.EtaleWeightGaps.rLa` | EXACT | matches `rLa_nonneg_comb4`, `rLa_tsum_split`, `quotCoreE` | none |
| P13.S4.R15 | `Formalism.MainNotions.Gaps.EtaleWeightGaps.theorem_zero_of_refined_inputs` | DEVIATION | special case: `Conclusion1OfComb4` holds for `1 ≤ j ≤ m` and derives `(C)` from the four-part global inputs, whereas printed Theorem 0 fixes `1 ≤ j < m` and assumes `(C)` | added sentence pointing to `res:P13.S4.R15.Rem` (which covers `j = m`) and `res:P13.S4.R15.Ledger` (four-part form) |

### P13_S4_b

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P13.S4.R23.L1 | `Formalism.L2.Pj.PtExt` | EXACT | matches `PtExt`, `xplus`, `baseIn_xplus`, `famIn_xplus`, `combBound_xplus`, `regularity_R2_extended_points` | none (preamble totality + `(O2),(O3)` notation repairs outside theorems) |
| P13.S4.R23.L2 | `GlobalTheory.InputsAtRecord.tiedW_mono_count` | EXACT | matches `tiedW_mono_count`, `genOK_refill`, `tiedEt_of_etaOK` | none |
| P13.S4.R23.L3 | `GlobalTheory.T.integralForms_logSupNorm_lower_bound_absolute` | EXACT | matches `integralForms_logSupNorm_lower_bound_absolute` (for all `j`, since `M_j = 0` outside `1 ≤ j ≤ m`) | none |
| P13.S4.R23.L4 | `GlobalTheory.RunNum.polyDom_of_pageOK` | DEVIATION | explicit `Z_0(y_1, y_2) = C_L + |y_2| + |C_q(y_1, y_2)|` is stronger and proved in Lean; however `(O9)` misprinted `\lambda_R` (closing `\bigr)` before `+ 2 n_b(\kappa_L) + 1041Z^3 + \log\abs{\kappa_L}`), altering `P_H` in `(F10)` | fixed `(O9)` `\lambda_R` parenthesis so `P_0(C_L, 2)` multiplies the full bracket (proof's `(a7)` already used the true `lamR`) |
| P13.S4.R23.L10 | `GlobalTheory.T.thetaNet_dimension_and_pointCount_bound` | EXACT | matches `thetaNet_dimension_and_pointCount_bound`; `\log 0 := 0` clarified in preamble for `\log\dim\mathcal C_j(\kappa)` as well | preamble totality sentence updated (`\log\dim\mathcal C_j(\kappa)`) |
| P13.S4.R23.L5 | `GlobalTheory.T.recursive_page_lattice_bound` | EXACT | matches `recursive_page_lattice_bound` | none |
| P13.S4.R23.L6 | `GlobalTheory.T.runHypotheses_formsScalars_of_parameterConditions` | EXACT | matches `runHypotheses_formsScalars_of_parameterConditions` | none |
| P13.S4.R23.L7 | `GlobalTheory.InputsAtRecord.exists_gen_eta` | EXACT | matches `exists_gen_eta` | none |
| P13.S4.R23.L8 | `GlobalTheory.InputsAtRecord.sharesAt_all` | EXACT | matches `sharesAt_all` | none |
| P13.S4.R23.L9 | `GlobalTheory.T.combinedBound_for_runScalars` | EXACT | matches `combinedBound_for_runScalars` and `growthConstantBound_gcR` | none |
| P13.S4.R23.L11 | `GlobalTheory.T.exists_primeData_curve_lifting_heightBounds` | DEVIATION | depends on `P_H` of `(O9)` (formed with `C_L`), where `\lambda_R` had the misplaced `\bigr)` | fixed `(O9)` `\lambda_R` parenthesis |
| P13.S4.R23 | `GlobalTheory.T.exists_indexBoundHypothesesWithNet_allValuedPoints` | DEVIATION | explicit `(CL, C_q, Z_0)` matches `L3-L5`; `(a)` depends on `P_H` of `(O9)`, where `\lambda_R` had the misplaced `\bigr)` | fixed `(O9)` `\lambda_R` parenthesis |

### P13_S4_c

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P13.S4.R02.L1 | `GlobalTheory.T.links2_of_single_index_twisted` | DEVIATION | (i) described `RealDat.Char` as having "six components: levels, groups, family, models, chain, theta pin", omitting `scal` (`R.IsScal F`) and `tup` (`R.IsTup F`) | (i) updated to `eight components: levels, groups, family, models, chain, theta pin, scalars, tuples`; run letter `r` renamed `\mathsf r` in (ii) |
| P13.S4.R02.L2 | `GlobalTheory.T.twistedClassSums_rational_of_rayClassFields` | EXACT | matches `twistedClassSums_rational_of_rayClassFields`, `splitPartRealisation_satisfies_qGuard`, `ioExt_R2`, `one_map_R2` | none |
| P13.S4.R02.L3 | `GlobalTheory.BigOn.Exp.InductionConditions` | EXACT | all thirteen clauses `(X1)-(X13)` and `levelOf_of_sameBut` match Lean | none |
| P13.S4.R02.L4 | `GlobalTheory.OnTies.ActionPin.exists_rep` | EXACT | all parts match Lean; single runs written `r` (clash with `C.1` fixed `r = k+m-1`) | notation only: `r`, `r_v` -> `\mathsf r`, `\mathsf r_v` in (ii), (iv) and proof |
| P13.S4.R02.L5 | `GlobalTheory.FinalJoin.pageOK_of_pageRun_beyond` | DEVIATION | (i) omitted the conclusion of the first Lean root `pageOK_of_pageRun_beyond` (existence of `x_0` yielding all of `(PG1)-(PG7)` and `Z_0(C_A, C_K) ≤ Z`); (ii) called the run valuation function `\nu` | added the `pageOK_of_pageRun_beyond` conclusion to (i), updated `res:P13.S4.R02.L.ledger` accordingly, and renamed `\nu -> \omega` in (ii) |
| P13.S4.R02 | `GlobalTheory.FinalJoin.runHolds_of_parOK` | EXACT | stronger in (e) (`x_0(a,b) = \max(Z_0(a,b), 4b)` explicit); `(a)-(d)` match Lean; Notation/proofs reused `r` and `\nu` | notation only: `r -> \mathsf r` in proofs of (a), (d) and `\nu -> \omega` in Notation and proof of (e); "three depth clauses" -> "three deep clauses" in Notation |

## 2. Details: DEVIATION

### P13.S3.R09.L2 (special case `h_l = |P_l|`)

Root `Formalism.L2.GlobalTheoryTheory.DivPassage.LevelAmb.levelFacts` (`Formalism/LocalToGlobal/GlobalTheory/DivPassageP.lean:75-158`):

```lean
theorem levelFacts [IsTotallyComplex K] {D : ℕ} (ι : Matrix (Fin A.Dg) (Fin D) K) (ep : Matrix (Fin A.Dg) (Fin A.Dg) K)
    (h : ℕ) (XE : InfinitePlace K → Matrix (Fin D) (Fin D) ℂ) (RR : Submodule (𝓞 K) (Fin D → K))
    (hF : A.FramesG) (hL : A.LatG) (hE : A.EmbAt ι ep h XE) (hS : A.SandAt ι ep h RR) (hh : 0 < h)
    (hne : A.partLat ep ≠ ⊥) : ...
```

The lemma holds for an arbitrary integer `h > 0` (`EmbAt` and `SandAt`), not only `|P_l|`. Added the general `h_l \ge 1` sentence at the end of `L2`; the printed proof depends only on `|P_l| \ge 1` from `(E2),(E3)` and holds verbatim.

### P13.S3.R09.L3 (special case `\varkappa = 0`; proof repair needed)

Root `Formalism.BranchingDeterminantCap.meanTransferBound` (`Formalism/BranchSandwichDivisors/StatementR.lean:31-41` and `BranchIsometryProofs/TransferMean.lean:19-65`):

```lean
def TransferMean : Prop :=
  ∀ (S : Type) [Fintype S] (rk nS dg : S → ℝ) (nbar de la ka HH0 muP0 muPs muR0 muRs : ℝ),
    0 < nbar → 0 ≤ de → de ≤ 1 / 3 → 0 ≤ la → 0 ≤ ka → (∀ s, 0 ≤ rk s) → 0 < ∑ s, rk s →
    (∀ s, (1 - de) * nbar ≤ nS s ∧ nS s ≤ (1 + de) * nbar) →
    |muR0 - muP0| ≤ ka * la → |muRs - muPs| ≤ ka * la →
    (∀ s, dg s ≤ rk s * (HH0 + ka * la)) →
    (∑ s, nS s * dg s) - 17 / 2 * la * (∑ s, nS s * rk s) ≤ muPs * (∑ s, nS s * rk s) →
    muP0 * (∑ s, rk s) ≤ (∑ s, dg s) + 2 * la * (∑ s, rk s) →
      0 ≤ -muR0 + HH0 + (2 * ka + 2) * la ∧
      -muRs ≤ -muR0 + 3 * de * (-muR0 + HH0 + (2 * ka + 2) * la) + (2 * ka + 21 / 2) * la
```

The print stated only `ka = 0`, `muR0 = muP0 = \mu_0`, `muRs = muPs = \mu_1`. Added the general `\varkappa \ge 0`, `\mu'_0, \mu'_1` sentence (using `\varkappa` to avoid `C.1` fixed `k, a`). Since the printed proof only establishes `\varkappa = 0`, added `rem:P13.S3.R09.L3.ledger` right after `\end{proof}` recording what remains for `\varkappa \ge 0`, and listed `P13.S3.R09.L3` in `needs_proof_repair`.

### P13.S3.R09 (special case: `R07 + (i)` vs `(R1)-(R4)` + arbitrary `h_0, h_1, \mathsf G`)

Root `Formalism.L2.GlobalTheoryTheory.DivPassage.passage_from_levels : PassageFromLevels` (`Formalism/LocalToGlobal/GlobalTheory/DivPassage.lean:107-114`):

```lean
def PassageFromLevels : Prop :=
  ∀ ... (A : LevelAmb K S0.D S1.D),
    A.FramesG → A.LatG → A.EmbAt A.ι0 A.ep0 A.h0 S0.XE → A.EmbAt A.ι1 A.ep1 A.h1 S1.XE →
    A.SandAt A.ι0 A.ep0 A.h0 S0.RR → A.SandAt A.ι1 A.ep1 A.h1 S1.RR → A.Sizes N.la →
    A.Ranks → A.Deg0 → A.Deg1 → A.MaxT → A.Mult N.de → A.RowsG →
      Passage N S0 S1
```

where `LevelAmb.Rs s = A.partLat (A.ep0 * A.es s)` (`DivPassage.lean:62`), so `Rs s ≤ latticeAtBaseLevel` holds for arbitrary matrices `ep0, es s` without idempotence or commutation (`DivPassageP.lean:315-321`). Added a concluding sentence stating this general form (without Lean identifiers), matching `rem:P13.S3.R09.form`; the printed proof already runs from `(R1)-(R4)`.

### P13.S3.R10.L2 (special case: finite group `\Gamma`)

Root `GlobalTheory.FinGL.RootExchange.finrank_eig_le` (`SymmetricPositionCharMultiplicitySuccEq.lean:57-60`): takes `[Group G]` with `[Finite A] [Finite B]`, without `[Fintype G]`; likewise `finrank_eig_conj` (lines 95-97) has no finiteness hypothesis on `G`. Added the parenthetical generality note; proof unchanged.

### P13.S3.R10.L5 (special case: interval partition vs arbitrary partition)

Root `GlobalTheory.FinGL.sum_numBlockSets_mul_gamma_two_sided_bounds` (`SumNumBlockSetsMulGammaTwoSidedBounds.lean:91`): quantifies over `b : Fin r → ℕ` with no `Monotone b` condition (`splitDoublingNBlock` counts subsets of blocks with total size `l`). Generalised the statement from interval partitions to arbitrary partitions of `{1,\dots,r}` into non-empty subsets; proof uses only subset sizes and works verbatim.

### P13.S3.R10.L6 (special case in (b): `f, r : ℝ` and `N_v ≥ g_{\min}`)

Root `Formalism.BranchingDeterminantCap.MultProd` (`StatementR.lean:17-23`, proved by `multiplicity_product`, `Numeric.lean:103-180`):

```lean
def MultProd : Prop :=
  ∀ (Pv : Type) [Fintype Pv] (q nn : Pv → ℝ) (k : ℕ) (f r g : ℝ),
    (Fintype.card Pv : ℝ) = 2 * f → 1 ≤ r → 0 < g → (∀ v, g ≤ q v) → 4 * f * r ≤ g → ...
```

The print restricted `f, r` to integers and assumed `N_v ≥ \max(g_{\min}, 2)`. Updated `(b)` to real `f, r` with `\abs{\mathcal P} = 2f`, `r \ge 1`, and `N_v \ge g_{\min}`, and added the one-line check `(\mathcal P \ne \emptyset \Rightarrow 2f \ge 1 \Rightarrow g_{\min} \ge 4fr \ge 2 \Rightarrow N_v \ge 2)` in the proof.

### P13.S3.R10 (fault (c): bundle wrapper vs abstract `GL_r` statement)

Root `GlobalTheory.passIn3_of_rows` (`PassIn3OfRows.lean:18-49`) takes bundle hypotheses (`R.WeakCharacterisation F`, `A3.fam3.Ok3 1`, `PrimRows3 R F`, `D.ntypes.eSer`, `LevelRatioBound D`, `(R.num F C CH).de = ...`, `(R.num F C CH).la = ...`) and outputs `PassIn3` (`CxPassIn3`, `NearConstantMultiplicities.lean:17-36`), which also includes `ratMuP` and `laTie`. Added a concluding sentence inside `R10` pointing to `rem:P13.S3.R10.family` and `rem:P13.S3.R10.ledgerB`.

### P13.S4.R15.L3 (fault (c) / special case `e_0 = 1`; proof repair needed)

Root `Formalism.LatticeBaseChangeAlt.lengthBaseChangeLocal : LengthBaseChangeLocal` (`LengthBaseChangeLocal.lean:52-58`):

```lean
def LengthBaseChangeLocal : Prop :=
  ∀ (O O₁ Q : Type) [CommRing O] [IsDomain O] [IsDiscreteValuationRing O] [CommRing O₁]
    [IsDomain O₁] [IsDiscreteValuationRing O₁] [Algebra O O₁] [AddCommGroup Q] [Module O Q]
    (ϖ : O) (ϖ₁ : O₁) (u : O₁ˣ) (ε : ℕ), Irreducible ϖ → Irreducible ϖ₁ →
    algebraMap O O₁ ϖ = u * ϖ₁ ^ ε → Module.length O Q ≠ ⊤ →
      Module.length O₁ (TensorProduct O O₁ Q) = ε * Module.length O Q
```

Print fixed `\varepsilon = 1` (`\varpi` a uniformiser of `O'`). Added the general `\len_{O'}(O'\otimes_O Q) = e_0\,\len_O Q` conclusion (avoiding `C.1` fixed `\varepsilon, u`) and placed `rem:P13.S4.R15.L3.ledger` right after `\end{proof}` recording what remains for general `e_0 \in \N` (including `e_0 = 0`, where `\varpi` maps to a unit and `O' \otimes_O Q = 0`). Listed in `needs_proof_repair`.

### P13.S4.R15 (special case `1 ≤ j < m` and assumed `(C)`)

Root `Formalism.MainNotions.Gaps.EtaleWeightGaps.theorem_zero_of_refined_inputs : Conclusion1OfComb4` (`CombBound4Of.lean:74-99`) is quantified over `1 ≤ j ≤ m` and derives `(C)` from the four-part global inputs. Added a concluding sentence in the theorem statement referring to `res:P13.S4.R15.Rem` (`j = m`) and `res:P13.S4.R15.Ledger` (four-part form).

### P13.S4.R23.L4, P13.S4.R23.L11, P13.S4.R23 (misplaced `\bigr)` in `(O9)` `\lambda_R`)

In `GlobalTheory.RunJoin.lamR` (`Development/AbelianVarietyTheory/Definitions/HeightFunctions/GrowthConstantBoundGcR.lean:69-71`):

```lean
def lamR (large₂ : SizeData₂ D) (CL : ℝ) (w : WeightFamilies.Wt D j) : ℝ :=
  max 1 (WeightFamilies.PP0v D large₂ CL 2 * (1 + Real.log (8 * ((WeightFamilies.dimY D j : ℝ) + 2) ^ 3 * (2 + PO D large₂)) + 2 * nbR large₂ w +
    1041 * Zb D large₂ ^ 3 + Real.log w.size))
```

Printed `(O9)` closed `\bigl(1 + \log(8(d_Y+2)^3(2+P_O))\bigr)` before `+ 2n_b(\kappa_L) + 1041Z^3 + \log\abs{\kappa_L}`, making `P_H` in `(O9)` (and hence in `L4`, `L11`, and `R23`) smaller than Lean's `phR`. Fixed the parenthesis placement in `(O9)`. The proofs of `L4` and `L11` use only `\lambda_R \le 2\cdot 10^6 Z^{10}` (`(a7)`), which holds for the true `lamR`.

### P13.S4.R02.L1 (`RealDat.Char` has 8 components, not 6)

In `P13.S4.R02.L1(i)` (`links2_of_single_index_twisted`, `Links2` at `SingleIndexPlacesAreTwisted.lean:84-87`), the first component is `Formalism.IndefR.Links.RealDat.Char` (`Formalism/LocalToGlobal/IndefiniteReal/LinksChar.lean:412-421`):

```lean
structure Char : Prop where
  lev : R.toLevCh.Is A.μ0
  grp : R.IsGrp F
  fam : R.IsFam
  models : R.IsModels
  chain : R.IsChain
  thP : R.IsThP
  scal : R.IsScal F
  tup : R.IsTup F
```

`Char` has eight fields, not six (`GlobalTheory.Hk3.Core` at `NormalFam.lean:89-96` is the six-field subset used in `(iii)`). Corrected `(i)` to `eight components: levels, groups, family, models, chain, theta pin, scalars, tuples` (and clarified `the first six components` in the proof of `R02(a)`).

### P13.S4.R02.L5 (omitted first Lean root `pageOK_of_pageRun_beyond`)

First root `GlobalTheory.FinalJoin.pageOK_of_pageRun_beyond` (`Development/AbelianVarietyTheory/Proofs/HeightProofs/RunNumericalConditionsOfIndexBoundBeyondThreshol.lean:15-47`):

```lean
theorem pageOK_of_pageRun_beyond : ∀ Z₀ : ℝ → ℝ → ℝ, ∃ x₀ : ℝ → ℝ → ℝ,
  ∀ ... InR D j → PageRun large₂ X H C2 A2 CT ka wL wF Tn nP nW h0 →
  x₀ H.CA H.CK ≤ large₂.sc.x →
  PageOK large₂ X H C2 A2 CT ka wL wF Tn nP nW h0 ∧ Z₀ H.CA H.CK ≤ zBase large₂
```

Printed `(i)` listed only the three intermediate numerical inequalities and omitted the concluding threshold assertion of `pageOK_of_pageRun_beyond`. Added that conclusion to `(i)` and updated `res:P13.S4.R02.L.ledger` accordingly (L5 has no proof body in the paper).

## 3. Notation-only & convention repairs

- **`P13_S4_b.tex` totality sentence**: Added `\log\dim\mathcal C_j(\kappa)` (via `L10(c)`) and `(\text{via }\log(16\abs{N_\sigma}))` alongside `\log\delta` for `\log 0 := 0`.
- **`P13_S4_b.tex` `(O2)` (`C.1` fixed-letter collision)**: Replaced `pq + \binom p2 + \binom q2` (colliding with `q` in `(O1)` / `C.1`) by `s_1 s_2 + \binom{s_1}2 + \binom{s_2}2`.
- **`P13_S4_b.tex` `(O3)` (`fault (d)`)**: Renamed cusp label `c \in \mathrm{Cu}_j` (`X_c, \mathrm{sg}_{c,\chi}, c'`) to `\mathfrak c \in \mathrm{Cu}_j` (`X_{\mathfrak c}, \mathrm{sg}_{\mathfrak c,\chi}, \mathfrak c'`), avoiding collision with the threshold parameter `c` in `M^{gg}(C_R, \mathsf T, c; \mathbf w)` in the same paragraph.
- **`P13_S4_c.tex` (`C.1` + `fault (d)`)**:
  - Renamed single-run variables `r, r_1, r_2, r_v` to `\mathsf r, \mathsf r_1, \mathsf r_2, \mathsf r_v` across Notation, `L1(ii)`, `L4(ii),(iv)`, and proofs of `L4`, `R02(a),(d)`, removing the collision with `C.1` fixed `r = k+m-1` (`r(O) = r` in Notation).
  - Renamed the run valuation function `\nu` to `\omega` across Notation (`Run statement`, `four-part inputs`, `index bound`, `Run(...)`), `L5(ii)`, and proof of `R02(e)`, aligning with `P13_S4_b.tex` and removing the intra-unit collision with the complex normalisation `\nu \in \C` in `L3` and `R02(c)`.
  - Fixed `"three depth clauses"` in Notation (`four-part inputs`, matching `DeepHerm`, `DeepSubMul`, `DeepLogD` in `GlobalTheory.FinalJoin.Inputs4`) to `"three deep clauses (hermitian second norms, sup-norm submultiplicativity, dimension bound)"`.

## 4. Other verified items

- `P13.S4.R23` `(O9)` `p_{14}` (`GlobalTheory.RunJoin.p14R`), `nbR`, `gcR`, `prwR`, `phR`, `pdR`, `kR`, `(PG1)-(PG7)`, `(B1)-(B5)`, `(N1)-(N5)`, `(F1)-(F12)`, `(P1)-(P2)`, `(I5)`, and `P13_S4_c` `k4` (`GlobalTheory.FinalJoin.k4`), `RunHolds`, `Inputs4` were checked directly against Lean (`GrowthConstantBoundGcR.lean`, `WeightAlgebra.lean`, `WeightedPrimeSumBound.lean`, `CombBound4Of.lean`, `ConclOfInputs4.lean`) and match after the `\lambda_R` parenthesis fix.
- Recompilation logs (`build_section.py`):
  - `P13_S3_b_audit`: 15 pages, 0 undefined control sequences, 0 multiply defined labels.
  - `P13_S4_a_audit`: 19 pages, 0 undefined control sequences, 0 multiply defined labels.
  - `P13_S4_b_audit`: 24 pages, 0 undefined control sequences, 0 multiply defined labels.
  - `P13_S4_c_audit`: 11 pages, 0 undefined control sequences, 0 multiply defined labels.
