# P8_S3_a — evidence file (Part VIII, section 3, chunk 1 of 3)

Units, in file order: `P8.S3.R01` (Abstract pair bound), `P8.S3.R05` ("Theorem A"; Split REQUIRED).
Output: `E:/Riemann Hypothesis/paper/tex/sections/P8_S3_a.tex`. Build: OK, 19 pages, 0 undefined control sequences,
9 undefined references (all to other sections), 0 overfull boxes > 10pt.

Printed results (labels): `res:P8.S3.R01.D1` (definition), `res:P8.S3.R01` (proposition), `res:P8.S3.R05.D1`
(definition), `res:P8.S3.R05.L1` ... `res:P8.S3.R05.L9` (lemmas before the theorem), `res:P8.S3.R05` (theorem),
`res:P8.S3.R05.C1` (corollary), `res:P8.S3.R05.L10` (lemma), remark `rem:P8S3-thmA-route`, Ledger remark
`rem:P8.S3.R05.ledger`.

---------------------------------------------------------------------------------------------------------------------

## Unit P8.S3.R01 — Abstract pair bound

### Lean declarations read
STATEMENT-READ (all of `Formalism/HermitianCurvature/StatementPB.lean`, lines 1–235 and 236–468):
`PB.Terms` and its attached definitions (`idSet`, `degSet`, `ngSet`, `genSet`, `nzSet`, `part`, `vecPart`, `K`, `K0`,
`PhiEq`, `allPairs`, `big`, `one`, `nsc`, `sc`, `pairSum`, `pairAbs`, `AbsConv`, `IdDegenerate`, `NormExpansionOn`,
`GGBound`, `RowOrth`, `CorankPos`, `IdZero`, `RowBig`, `RowNotScalar`, `RowLoops`, `RowMain`, `RowNG`),
`PB.PairSplit`, `PB.SubFamily`, `PB.NGTotal`, `PB.NormSqBoundOfEqualIota`, `PB.GramSumLeOfPosSemidef`,
`PB.NormSqAddBoundBySqrtSum`, `PB.PairBoundAbstract`, `PB.NumPrice`, `PB.NumExp`, `PB.NumDens`, `PB.NumLoops`,
`PB.NumNG`, `PB.NGExponent`, `PB.SqrtSumSqLeOneAddInvPowSix`, `PB.SizeNumbers`, `PB.PairBound`.

PROOF-READ (`Formalism/HermitianCurvature/HermitianCurvatureProofs/GrowthOfBasic.lean`, namespace
`Formalism.FourierDecayAlt.P.GrowthPolynomialOperator`): `t_PairBoundAbstract` (the written proof follows it step by
step), `t_PairSplit`, `norm_sq_tsum`, `re_inner_tsum`, `summable_re`, `t_SubFamily`, `summable_abs`, `t_PriceOfIota`,
`t_EqualIota`, `t_TextClosing`, `t_NGTotal`, `t_PairBound`, `t_NumPrice`, `price_exponential_bound`, `t_NumExp`,
`t_NumDens`, `inv_two_pow`, `t_NumLoops`, `t_NumNG`, `t_NGExponent`, `t_EtaZero`, `exp_le_quad_lemma`,
`exp_mul_one_sub_le`; the wrappers `Formalism.FourierDecayAlt.P.pair_bound_abstract`, `...P.pair_bound_alt`.
Also read (to locate the use): `Formalism.L2.SG.TheoremS.pbApplied` (body: applies `t_PairBoundFromLocal t_MainRow
t_PairBound ... t_NumPrice t_NumExp t_NumDens t_NumLoops t_NumNG t_NGExponent t_EtaZero`),
`Formalism.L2.SG.RowsOther.diag_of_abstract` (applies `PairBoundAbstract` to the system without identity terms).
Census entry `audit_C10#C10-R26` read.

### Root check / disagreements between sketch and Lean
- First root `PB.PairBoundAbstract` is the statement of part (a); `PB.PairBound` is part (b). Sketch and Lean agree;
  the sketch omits the hypotheses `0 ≤ Pg`, `0 ≤ dd` (part (a)) and `0 ≤ dd`, `0 ≤ e1` (part (b)), which are printed.
- The index marks `PB.PairBound`, `t_PairBound` and the `Num*` lemmas "outside-cone"; this is a false negative of the
  textual index (W8): `pbApplied`, the first root of `P8.S5.R07`, applies them under `open ... in`. Both parts are on
  the main path ((a) also through `diag_of_abstract` → `Formalism.L2.SG.RowsPos.diagLP_of_rows`, unit `P8.S6.R06`).
- In the Lean statement the four lemmas `NormSqBoundOfEqualIota`, `GramSumLeOfPosSemidef`, `PairSplit`, `SubFamily`
  (and in (b) also `PairBoundAbstract` and the numerical lemmas) are premises; they are proved in the archive, so the
  printed proposition is unconditional and the premises are proved inside its proof.
- Completeness of `H` is not assumed in Lean (only `H₁` complete); with Lean's convention a non-convergent `tsum` is 0.
  The printed definition says so; the proof uses `K_S` only through (S2), (S6) and the definition of `K_0`.
- Renamed letters (C.1, W6): Lean `r` → `𝗋` (sans-serif; not the paper's r = k+m−1), `g1, g2` → `g_0, g_1` (the
  level primes of C.2), `c` → `c_lp`, `Cn` → `C_ng`, `δ` → `β` (δ is the defect in C.2), `e1` → `𝖾`, `dd` → `𝖽`,
  `A` → `α`, `ε, ε'` → `η_1, η_2`, `Pg` → `P_g`, `Gam1` → `Γ_1`, `GG` → `Γ`, `io` → `ι`, terms `τ` → `𝔱 ∈ 𝔗`,
  `vec` → `v_𝔱`, `PhiEq` → `𝓔(S)` (label energy), `pairSum/pairAbs` → `𝖲(Q)/|𝖲|(Q)`, `allPairs/big/one/nsc/sc`
  → `Π, Π_{≥2}, Π_1, Π_1^{ns}, Π_1^{sc}`.

### STATEMENT PASS (Ready C)
Every bundled predicate was unfolded into the numbered hypotheses (S1)–(S6), (R1)–(R4) of the proposition and the
definition `res:P8.S3.R01.D1`: `AbsConv` = (S1); `NormExpansionOn genSet ∧ NormExpansionOn ngSet` = (S2); `GGBound Pg`
= (S3) (`Pg·Γ1·1 − Matrix.of GG` positive semidefinite); `RowOrth` = (S4); `CorankPos` = (S5); `IdZero` = (S6);
`RowBig ε dd` = (R1) (`pairAbs (big nzSet) ≤ ε dd`); `RowNotScalar ε dd` = (R2) (`pairAbs (nsc genSet)`);
`RowMain A dd` = (R3) (`pairSum (sc genSet)`); `RowNG ε' dd` = (R4) (`pairSum (one ngSet)`); `SizeNumbers k r f b g1 g2 c
Cn` = the nine size inequalities of (b). No Lean identifier remains in the printed statement.

### Results used that are not in deps
None. (Deps `P8.S2.R01`, `P8.S2.R06` supply the hypotheses in the application and are cited only in the section
introduction.) Standard facts quoted by name: spectral theorem for Hermitian matrices; Fubini for absolutely summable
double families; `log y ≤ y − 1`; `e^x(1−x) ≤ 1`.

### DELEGATED TO THE FORMALIZATION (kind (c) pointers in the proof of `P8.S3.R01`)
1. `Formalism.FourierDecayAlt.P.GrowthPolynomialOperator.norm_sq_tsum` — PROOF-READ — squared norm of an absolutely
   summable sum as a double sum of inner products (continuity of the inner product plus Fubini).
2. `...GrowthPolynomialOperator.t_SubFamily` — PROOF-READ — monotonicity of absolute pair sums and |Re| ≤ |·|.
3. `...GrowthPolynomialOperator.t_EqualIota` — PROOF-READ — Gram-sum bound from c·1 − Γ ⪰ 0; the argument (rank-one
   decomposition) is also written out in the text.
4. `...GrowthPolynomialOperator.t_NumPrice` — PROOF-READ — `(1+3/g)^f ≤ e^{3f/g}`, `f/g ≤ b^{-7}`.
5. `...GrowthPolynomialOperator.t_NumExp` — PROOF-READ — `e^{-k/5} ≤ b^{-14}` from `70 log b ≤ k`.
6. `...GrowthPolynomialOperator.t_NumLoops` — PROOF-READ — one-line exponent comparison.
7. `...GrowthPolynomialOperator.t_NumDens` — PROOF-READ — `12f2^{-(k-2r-2)} ≤ f2^{-k/2} ≤ e^{-k/5}` (the computation is
   also shown in the text).
8. `...GrowthPolynomialOperator.t_NGExponent` — PROOF-READ — exponent comparison of powers of 2.
9. `...GrowthPolynomialOperator.t_NumNG` — PROOF-READ — `log 2 > 0.69` exponent comparison.
10. `...GrowthPolynomialOperator.t_EtaZero` — PROOF-READ — the final numerical inequality with `u = b^{-7}` (all
    intermediate inequalities are shown in the text).

### Ledger entries
None for this unit.

---------------------------------------------------------------------------------------------------------------------

## Unit P8.S3.R05 — "Theorem A": tower recursion for positive-definite kernels

### Root check and disagreements between sketch and Lean (all recorded; Lean followed)
- **First root is a bundle.** `Formalism.FourierDecayAlt.P.HilbertSchmidtNorm.globalCores : PB.GlobalCores` is a
  conjunction of 27 statements (`StatementPB.lean:346–352`; proof term `SecondDerivativeHolds.lean:47–75`). Conjunct 1
  is `TC.TheoremAAfter` (proved by `Final.tc_theoremAAfter` = `P.theorem_a_after`), which is the statement of the unit
  (the sketch). Written: conjunct 1 = Theorem `res:P8.S3.R05`; conjuncts 2–5 (`TC.RecursionWithDens`,
  `TC.DomScaleTop`, `TC.SumBoundMax`, `TC.RecHypScaleTop`) = Corollary `res:P8.S3.R05.C1`; conjuncts 6–9
  (`TC.DensSum`, `TC.DensLeTwo`, `TC.DensSize`, `TC.DensChain`) = Lemma `res:P8.S3.R05.L10`. Conjuncts 10–27 are NOT
  written: Ledger remark (below). The bundle is used only by `Formalism.L2.SG.TheoremS.pbApplied` (first root of
  `P8.S5.R07`), which passes it to `PB.MainRow`.
- **False roots in `lean_roots`.** `Formalism.FourierDecayAlt.F7.PoissonStep` (LevelRecursionCondNeeded.lean:346) is the
  general Poisson-summation inequality on a lattice, not the hypothesis of `TheoremAAfter`; the hypothesis is
  `Formalism.FourierDecayAlt.TB.Data.PoissonStep` (printed as (A9)). `UpperTheory.V.Lit.Dr.Cutoff`
  (IntegralityGoodReduction.lean:129, a cutoff in a geometric setting `Geo Γ V S d`) is a name collision; the hypothesis
  is `Formalism.FourierDecayAlt.TB.Data.Cutoff` (printed as (A14)). The Lean line uses the correct names.
- **Scalar recursion lemma.** The sketch and `lean_roots` name `Formalism.FourierDecayAlt.RecursionSharp`; it is outside
  the cone and not used. The proof uses `RecursionText` (`P.coarseBound` = `P.RecText.recT`, constant `e^9`, hypotheses
  `ε ≤ a`, `r a ≤ 1`) through `K.JointTheoremA` (`P.K.jointTheoremA`). Printed as Lemma `res:P8.S3.R05.L8`.
- Hypotheses missing from the sketch and printed: `4 ≤ K`, `1 ≤ f`, `SizesBelow Θ` (A1), `GramPSD` (A2), `KrPSD` (A3),
  `WordsPos` (A4), `KernelSupport` (A5), `EBounds` (A6), `EstBlock C₄` (A11), `EstE jn` (A13). The field `Th` of
  `TB.Data` does not enter `TheoremAAfter` (majorants are existential in `DomAfter`) and is omitted from the printed
  tower datum.
- **Explicit constants.** Lean: `∀ C₁ C₄ ≥ 1, ∃ C C'`. The proof (`theoremAAfterOfSteps`, `jointTheoremA`, `recT`)
  produces `C₀ = max(3C₁, 2C₄)`, `C = max(C₀, e^9)`, `C' = max(2C₀, 3C₁, 1) = max(6C₁, 4C₄)`; these are printed as
  `C_rec`, `Θ_0` (PROOF-READ). Stating explicit values is a strengthening of the existential, valid by the proof.
- **Route (different but equivalent).** Lean proves the one-level inequality `TB.OneLevel` under the old hypothesis
  `ThetaDomination` (domination for all non-zero t and all point sets) and transfers it to `TC.OneLevelAfter` (hypothesis
  `DomMin` on the tower only) through the modified datum `B1.Dp` (kernels `KrR` restricted to the tower, majorants `ThR`
  of a selected representative `sel` inside `Sg`), with `Dp_Q` (Q unchanged). The text applies (A7) = `DomMin` directly,
  choosing the representatives inside Σ; Lemmas L3–L6 are the steps `SchurStep`, `DiagStep`, `OneStep`, `MultiStep` with
  `Y = 𝒳_{i−s}` throughout. Recorded in Remark `rem:P8S3-thmA-route`.
- Renamed letters (C.1, W6): `D.r` → `𝗋`, `D.K` → `𝖪`, `ε` (regularisation parameter of the Gram kernels) → `η`,
  `t` (block labels) → `z`, `a` (recursion ratio) → `ϱ`, `ε` in `RecursionText` → `λ_0`, `ep` → `λ_L`, `jn` → `𝒥`,
  `Vt` → `𝐕`, `C₁, C₄` → `C_lat, C_blk`, `C₀` → `C_⋆`, `X i` → `𝒳_i` (X_j is the definite chain), `Sg` → `Σ_{b,s}`,
  `La, Lap, Lad` → `𝓛, 𝓛', 𝓛^∨`, `wt` → `ϖ`, `cnt` → `|w|`, `Wall` → `𝒲`, `emp` → `w_∅`, `gram` → `𝒢`, `Kr` → `𝒦`,
  `Th` → `𝕋`, `Nst, N0, Nhat` → `𝖭, 𝖭^0, \hat𝖭`, `Sf` → `𝔖`, `maj` → `𝔪`, `szD, szL` → `ς^∨, ς`, `vol` → `υ`,
  `budget` → `bd`, `Dg` → `𝖣`, `R` (finite set of row indices ρ) → `\mathfrak R` (R is the glued row lattice), `av` → `α_v`.
  These are local notations of the section, proposed to the editors (W6).

### Split REQUIRED / TRACING QUEUE — the lemmas delivered
- `res:P8.S3.R05.D1` (points, towers, tower data): `TB.Pt`, `level`, `blockStart`, `join`, `IsPt`, `IsTower`, `Tower`,
  `PSDOn`, `IsProb`, `TB.Data` and its derived quantities, `blk`, `Xs`, `pts`.
- L1 positivity (`Nst_nonneg`, `Nst_mono`, `baseGram_nonneg`, `sum_baseGram_le`, `mean_dom`, `B1.majorantPSD`);
  L2 split by last block (`TB.SplitBySize`, `P.splitByLastSize`); L3 Schur test (`TB.SchurStep`,
  `P.schurRecursion_true`); L4 diagonal (`TB.DiagStep`, `P.diagStep`); L5 Poisson step (`TB.OneStep`,
  `P.singleBlockStep`); L6 long blocks (`TB.MultiStep`, `P.longBlockStep`); L7 one-level inequality
  (`TC.OneLevelAfter`, `TB.OneLevel`, `B1.oneLevelAfter`, `B1.oneLevelAfterOfOld`,
  `P.one_level_inequality_split_by_size`, `OneLevelCoefficients.oneLevel_of_steps`); L8 scalar recursion
  (`RecursionText`, `P.coarseBound`, `RecText.recT`, `K.JointTheoremA`, `P.K.jointTheoremA`); L9 limit step
  (`TB.LimitStep`, `P.limitStep`); C1 (conjuncts 2–5); L10 (conjuncts 6–9).
- Tracing queue items: `P.one_level_inequality_split_by_size` (52) → L2–L7, PROOF-READ; `B1.oneLevelAfterOfOld`
  (dom 21) → Remark on the route, PROOF-READ; `Final.sz_sizesMain` (72), `Final.poisson_summation_text` (24),
  `Final.counting_theorem` (12) are conjuncts 23, 10, 26 of the bundle → Ledger (statements read, proofs not read).

### Lean declarations read
STATEMENT-READ: `StatementTB.lean` (all 303 lines), `StatementTC.lean` (all 323 lines), `StatementK.lean`,
`Statement.lean`, `PB.GlobalCores`, `PB.LocalModel`, `PB.RealInputs`, `PB.RowsInput`, `PB.DensInput`, `PB.MainRow`,
`PB.PairBoundFromLocal`; and, for the Ledger only, the statements of conjuncts 10–27: `F7.PoissonStepText`,
`F7.PoissonStep`, `J.PoissonJoint`, `J.PoissonStepJoint`, `J.Frames`, `J.WaveFn`, `Formalism.SA.C.BoxSum`,
`S6.LatticesGeneral`, `S6.IdealsMatch`, `S6.NormIdl`, `S6.DegreeFacts`, `J.FrameProducts`, `J.XIsLamOne`,
`J.LatticeSumsJoint`, `J.InstSizes`, `J.InstLatticeSums`, `Sz.SizesMain`, `Sz.Glob`, `J.SizesToRecursion`,
`J.GlobPositive`, `J.SzHyp`, `S3.MainTheorem`, `J.FormGivesMain`.
PROOF-READ (the written proofs follow them):
`HilbertSchmidtNorm.globalCores` (proof term: 27 named components), `Final.tc_theoremAAfter`, `P.theorem_a_after`,
`RecursionWithDensities.B2.theoremAAfterOfSteps`, `B2.theoremAOfAfter`, `B1.oneLevelAfter`, `B1.oneLevelAfterOfOld`,
`B1.Dp`, `B1.KrR`, `B1.ThR`, `B1.ThR_psd`, `B1.thetaDomination_dp_of_krPSD_of_domMin`, `B1.Dp_Q`, `B1.join_mem`,
`B1.join_not_mem`, `B1.sel`, `B1.sel_mem`, `B1.sel_mk`, `B1.majorantPSD`, `B1.domMinOfText`, `B1.afterOfOld`,
`B1.domMonoE`, `B1.psd_congr/psd_zero/psd_add/psd_restrict/psd_smul/psd_restrict'`,
`P.one_level_inequality_split_by_size`, `OneLevelCoefficients.oneLevel_of_steps`, `exists_reps`, `budget_step`,
`budget_top`, `coef`, `size_le_one`, `small`, `X0`, `Q0`, `gram_diag`, `P.splitByLastSize`,
`PositiveSemidefinitePullback.{sqrt_form_sum_le, ind, sum_mul_ind, star_ind, form_ind, psd_mul, psd_pull,
psd_sum_nonneg, last_size, sum_ind_Xs, Nst_re, Nst_nonneg, Nst_mono}`, `P.diagStep`, `P.schurRecursion_true`,
`BlockStartPoints.{psd_sum_nonneg, psd_comp, level_join, blockStart_join, blockStart_length, mem_X_join, Xs_eq, sum_pts,
schur_real, phi_sum, diag_nonneg, Sf_pts}`, `P.singleBlockStep`, `P.longBlockStep`, `FormDomination.{form_nonneg,
form_dom, prob_le, prob_nonneg, baseGram_nonneg, sum_baseGram_le, mean_dom}`, `P.limitStep`,
`FinitePointSets.{finite_pts, tw, form_nonneg, norm_sq_comb, rows_le_form}`, `P.joint_theorem_A'`,
`P.K.jointTheoremA`, `P.coarseBound`, `RecText.recT`, `RecText.geo`.
Corollary and density lemma: `J1.t_RecursionWithDens`, `J1.t_ProductOfEMax`, `J1.t_SumBoundMax`,
`DensitySumsAndDomination.{domScaleTop, recHypScaleTop, psd_congr, psd_smul, sq_sum, pow_bd, densSum, densChain}`,
`J1.t_DensLeTwo`, `J1.t_DensSize`, and the `Final.tc_*` wrappers of conjuncts 2–9.
Census entry `audit_C10#C10-R27` read (it reports StatementTB not unfolded; done here).

### STATEMENT PASS (Ready C)
Unfolded until only the notions of `res:P8.S3.R05.D1` remain: `TC.TheoremAAfter` = the theorem with hypotheses
(A1)–(A15): `SizesBelow Θ` = (A1); `GramPSD` = (A2); `KrPSD` = (A3); `WordsPos` = (A4); `KernelSupport` = (A5);
`EBounds` = (A6); `DomAfter` = ∀ tower ∃ majorants with `DomMin` = (A7) (i)–(iii); `EstWave` = (A8); `TB.Data.PoissonStep`
= (A9); `EstLift` = (A10); `EstBlock C₄` = (A11); `LatticeSums ((C₁Θ^{-(K−5/2)})^f)` = (A12); `EstE jn` = (A13);
`TB.Data.Cutoff Vt` = (A14) (`∀ᶠ ε in 𝓝[>] 0` = "there is η_Y > 0 such that for 0 < η < η_Y"); `LeadingDomination Vt c`
= (A15); the conclusion `∑_{ρ∈R} ‖∑' p, c ρ p • Vt p‖² ≤ (1 + C(r+1)(C/Θ)^f) ∏(1+e_i) jn`. `TB.Data.maj` uses Lean
division; the convention `ρ_v/0 = 0` is stated. `IsProb` = probability vector; `PSDOn` = Hermitian positive
semidefinite (Mathlib `Matrix.PosSemidef`). `RecHypAfter` (in C1 (b)) = `4 ≤ K ∧ 1 ≤ f ∧ 0 < Θ ∧` (A1)–(A15). No Lean
identifier remains in any printed statement.

### Results used that are not in deps
None from the paper (the unit is NO-DEPS, confirmed: the proof is self-contained). Classical facts quoted by name:
Schur product theorem (Horn–Johnson, Matrix Analysis, 2nd ed., Thm 7.5.3); spectral theorem; convexity of exp.

### DELEGATED TO THE FORMALIZATION (kind (c) pointers in the text of `P8.S3.R05` and its split results)
11. `Formalism.FourierDecayAlt.P.FinitePointSets.finite_pts` — PROOF-READ — finiteness of the set of points of a given
    level with labels in a finite set (lists of bounded length over a finite alphabet).
12. `Formalism.FourierDecayAlt.P.OneLevelCoefficients.X0` — PROOF-READ — `𝒳_0 = {∅}` (a non-empty point has positive
    level).
13. `Formalism.FourierDecayAlt.P.BlockStartPoints.Xs_eq` — PROOF-READ — points with last block of size s are
    `h ⋆ (s,z)`, `h ∈ 𝒳_{i−s}`, `z ∈ Σ_{i−s+1,s}` (list bookkeeping of block starts).
14. `Formalism.FourierDecayAlt.P.PositiveSemidefinitePullback.sum_ind_Xs` — PROOF-READ — the indicator of `𝒳_i` is the
    sum of the indicators of the `𝒳_{i,s}`.
15. `Formalism.FourierDecayAlt.P.BlockStartPoints.Sf_pts` — PROOF-READ — regrouping of a finite double sum by last
    blocks (injectivity of `(h,z) ↦ h⋆(s,z)`).
16. `Formalism.FourierDecayAlt.P.OneLevelCoefficients.budget_step` — PROOF-READ — natural-number bookkeeping of word
    lengths.
17. `Formalism.FourierDecayAlt.P.OneLevelCoefficients.size_le_one` — PROOF-READ — `Θ^{-2f} ≤ 1` for `Θ ≥ 1`.
18. `Formalism.FourierDecayAlt.P.OneLevelCoefficients.coef` — PROOF-READ — the coefficient comparison for blocks of size
    ≥ 2 (the computation is written out in the text).
19. `Formalism.FourierDecayAlt.P.DensitySumsAndDomination.sq_sum` — PROOF-READ — `∑_{m=2}^{M+2} m^{-2} ≤ 3/4 − 1/(M+2)`
    by induction.

Total kind (c) pointers in the text: 19.

### Ledger entries (real arguments not explained in the text)
- **Remark `rem:P8.S3.R05.ledger`**: conjuncts 10–27 of the first Lean root `PB.GlobalCores` (entry point
  `Formalism.FourierDecayAlt.P.HilbertSchmidtNorm.globalCores`), i.e. `Final.poisson_summation_text` (dom 24),
  `Final.jx_poissonJoint`, `Final.jx_poissonStepJoint`, `Formalism.SA.P.smoothedSumBound` (dom 14),
  `Final.lattices_general_position_bound`, `Final.ideals_match`, `Final.ideal_norm_formula`,
  `Final.field_extension_degree_facts`, `Final.jx_frameProducts`, `Final.jx_xIsLamOne`, `Final.jx_latticeSumsJoint`
  (dom 8), `Final.jx_instSizes` (dom 6), `Final.jx_instLatticeSums`, `Final.sz_sizesMain` (dom 72),
  `Final.jx_sizesToRecursion`, `Final.jx_globPositive`, `Final.counting_theorem` (dom 12), `Final.jx_formGivesMain`
  (all in namespace `Formalism.FourierDecayAlt`). Their statements were read and are summarised in the remark; their
  proofs were not read. They instantiate hypotheses (A1), (A9), (A12) and the size conditions of Theorem A for the tower
  data of the points of the proof and convert its bound into the main-row inequality; they are hypotheses of `PB.MainRow`
  (unit `P8.S5.R07`). They are not part of the unit's statement sketch; the editors must assign them (natural homes:
  `P8.S3.R14` for the lattice/ideal facts, `P8.S5.R07` for sizes and mass data).

### Page count
Harness: `OK P8_S3_a pages=19` (planned about 24, limit about 38).

---------------------------------------------------------------------------------------------------------------------

## REVIEW RESPONSES (referee, 2026-11-23; report `tex/reviews/P8_S3_a.review.md`)

One line per finding, in the numbering of the report. Every changed statement and proof was re-checked against the
Lean (`PB.PairBoundAbstract`, `PB.PairBound`, `TB.*`, `TC.*` as in the report).

- R01-1 (minor) fixed: (a) now states `sqrt y := 0` for `y < 0` (Lean `Real.sqrt`); Step 5 first derives
  `||K_S||^2 <= P_g(...)d` and notes that a negative radicand forces the norm to be 0.
- R01-2 (minor) fixed: `u` -> `vartheta` (Step 6), `x_t` -> bold `y_t` (Step 1), `a_i` -> bold `y_i` (Step 4), label
  index `j` -> `i'` in (S2) and Step 4; Convention (3) vector `x` -> bold `c`.
- R01-3 (minor) fixed: identity matrix written `Id` in (S3) and Step 4 (bold `1` kept only for all-ones and indicator
  vectors).
- R01-4 (minor) fixed: Step 6 (iv) compressed to one clause with its method and the pointer `t_NumDens`.
- R05-1 (minor) fixed: L1 quantifies `i,s,w,z`, uses the level index `i` in `N^0`, indexes the family of (b) by `z'`,
  and (c) is phrased as an implication.
- R05-2 (MAJOR) NOT repaired (out of reach of this chunk): conjuncts 10 to 27 of `PB.GlobalCores` remain unwritten.
  The Ledger remark now says that their statements were read and their proofs were not, that they are proved in the
  formalization and can be written out from the named entry points, that `sz_sizesMain`, `poisson_summation_text`
  (tracing queue) and `counting_theorem` (kept sub-cone) belong to this unit's first root, and why they cannot be
  written here (notions of the instantiation: CM fields, period and lift ideals, frames, `Sz.Glob`, `S3.MassData`).
  Editors' action required: assign the 18 conjuncts to numbered results (see report).
- R05-3 (minor) fixed: Ledger entry (10) now includes the Poisson identity and `Re hat phi(0)`; entry (13) box sizes
  renamed `y_w`.
- R05-4 (minor) fixed: (P1) describes blocks without indices (no `k`, `n`); block start `b` -> sans-serif `b`
  everywhere (D1 (P3), (P4), (A1), L6, L7, L9, Theorem); `W_{<=n}` -> `W_{<=l}`; `N^0_{eta,k,w}` -> `N^0_{eta,i,w}`;
  level index `k` -> `i'` in L7 and Theorem Step 2; L3 `a_{w'}` -> `beta_{w'}`, `m(z,z')` -> `omega(z,z')`; L8 `q_k`,
  `j`, `x` -> sans-serif `q_{i'}`, `s'`, sans-serif `x`; L9 `delta` -> `gamma`; L10 `q_p`, `n`, `m`, `x` ->
  sans-serif `q_p`, `h`, `c`, sans-serif `x`. Local notations of the section, proposed to the editors (W6).
- R05-5 (minor) fixed: L5 notes `lambda_L >= 0` ((A12) with `L` empty) before the final summation.
- R05-6 (minor) fixed: L10 (a) treats `S` empty first and then defines `N`.
- R05-7 (minor) fixed: L9 says that pairs with `K_{r+1}(P,P') = 0` contribute 0 to both sides.

DELEGATED TO THE FORMALIZATION: unchanged (the 19 pointers listed above; all re-checked with `sig` by the referee).

Build after repair: `OK P8_S3_a pages=19`, 0 undefined control sequences, 9 undefined references (other sections),
0 overfull boxes above 10pt.


## CLOSURE (closing editor, job P8_S3_a+1, 2026-11-30)

One Ledger remark in this file, `rem:P8.S3.R05.ledger`, listing conjuncts 10 to 27 of the first Lean root `P.HilbertSchmidtNorm.globalCores` (= `PB.GlobalCores`, 27 conjuncts; STATEMENT-READ `PB.GlobalCores`, StatementPB.lean:346-353). No result of this file uses any of these conjuncts: the printed statement of `res:P8.S3.R05` is conjunct 1 and is fully proved here, conjuncts 2-5 and 6-9 are `res:P8.S3.R05.C1` and `res:P8.S3.R05.L10`. The conjuncts 10-27 are inputs of the main row only (`PB.MainRow` takes `GlobalCores` as a hypothesis), and the main-row file `P8_S5_d.tex` states them at their place of use: (L1) = conjunct 23, (L2) = conjuncts 13-22, (L3) = conjuncts 10-12 in `rem:P8.S5.R07.ledger`, conjuncts 24, 25 in Step 1 and 26, 27 in Step 6 of the proof of `res:P8.S5.R07`. The remark was therefore rewritten as a non-Ledger remark (label kept, since `P8_S5_d.tex` cites it), titled "The other conjuncts of the first Lean root", which says what each group of conjuncts states and where the paper treats it. The real arguments behind conjuncts 10-23 were NOT written in this closure (to avoid a second copy of the inputs (L1)-(L3), which belong to the proof of `res:P8.S5.R07` and are the object of that file's own Ledger remark); they remain open at their place of use.

| Ledger | item | kind | action |
|---|---|---|---|
| rem:P8.S3.R05.ledger | (10) Poisson summation on a lattice, upper-bound form (`Final.poisson_summation_text`, 24 dominated declarations) | (5) at the place of use | pointer to the main row; carried by `rem:P8.S5.R07.ledger` (L3); not written |
| rem:P8.S3.R05.ledger | (11), (12) hypothesis (A9) for tower data with a Poisson input (`Final.jx_poissonJoint`, `Final.jx_poissonStepJoint`) | (5) at the place of use | as above, (L3) |
| rem:P8.S3.R05.ledger | (13) smoothed lattice sums over a fractional ideal of a totally complex field (`SA.P.smoothedSumBound`, statement `SA.C.BoxSum`, 14 dominated declarations) | (5) at the place of use | as above, (L2) |
| rem:P8.S3.R05.ledger | (14)-(17) period and lift ideals of a CM field, degree count (`Final.lattices_general_position_bound`, `ideals_match`, `ideal_norm_formula`, `field_extension_degree_facts`) | (5) at the place of use | as above, (L2) |
| rem:P8.S3.R05.ledger | (18), (19) identities between size thresholds (`Final.jx_frameProducts`, `Final.jx_xIsLamOne`) | (5) at the place of use | as above, (L2) |
| rem:P8.S3.R05.ledger | (20)-(22) (A1) and (A12) for the instantiated tower data (`Final.jx_latticeSumsJoint`, `jx_instSizes`, `jx_instLatticeSums`) | (5) at the place of use | as above, (L2) |
| rem:P8.S3.R05.ledger | (23) size analysis (`Final.sz_sizesMain`, 72 dominated declarations) | (5) at the place of use | as above, (L1) |
| rem:P8.S3.R05.ledger | (24), (25) consequences of the size statement; positivity of the level primes (`Final.jx_sizesToRecursion` = `P.sizes_to_recursion`, `Final.jx_globPositive` = `P.global_positive`) | (1) | written in Step 1 of the proof of `res:P8.S5.R07` (pointers there); cited in the remark |
| rem:P8.S3.R05.ledger | (26), (27) mass computation (`Final.counting_theorem` = `P.mass_formula_constant_one`, `Final.jx_formGivesMain` = `P.form_gives_theorem_A`) | (1) | written in Step 6 of the proof of `res:P8.S5.R07`; cited in the remark |

Lean declarations read for the closure: STATEMENT-READ `PB.GlobalCores`, `J.SizesToRecursion`, `J.GlobPositive`, `S3.MainTheorem`, `J.FormGivesMain`; PROOF-READ (one-line aliases) `Final.jx_sizesToRecursion`, `Final.jx_globPositive`, `Final.counting_theorem`, `Final.jx_formGivesMain`. The statements of conjuncts 10-23 were read by the first writer (see "Ledger entries" above); their proofs were not read in this closure.

DELEGATED TO THE FORMALIZATION: no new pointer.

Editors' items: (line 125, line 251) local notations of the section proposed to the editors (W6): DISMISSED (blueprint-only). (line 217, line 244) "the editors must assign the 18 conjuncts": APPLIED as far as this file goes: the remark now assigns each conjunct to its place of use in the proof of `res:P8.S5.R07` (no result of this file needs them); the writing of conjuncts 10-23 is requested from the main-row file (closure report, REQUESTS TO OTHER FILES).

Status sentences (E): the sentence "Their place in the paper is to be fixed by the editors; until then the main row depends on them through this ledger entry" was removed with the remark's old text; no other status sentence in the file.

Build after closure: `python build_section.py .../P8_S3_a.tex --name P8_S3_a_close`: OK, 19 pages, 0 undefined control sequences, 0 multiply defined labels, 9 undefined references (all to other files: P8.S2.R01, P8.S2.R06, P8.S3.R11, P8.S3.R14, P8.S5.R07, P8.S6.R06), 0 overfull boxes above 10pt.

## EDITORIAL, 2 DEC 2026

Job ED8_a (editorial pass).

**Appendix A citations.** None requested for this file.

**Requests.**
- P8_S5_d (pass 1), `rem:P8.S3.R05.ledger`: applied. The remark now cites `res:P8.S5.R07.L1` (conjunct 10), `res:P8.S5.R07.L2` (conjuncts 11, 12), `res:P8.S5.R07.L3` (conjunct 13), `res:P8.S5.R07.L4` (conjuncts 14 to 22) and `res:P8.S5.R07.L5` (conjunct 23); conjuncts 24 to 27 were already pointed to Steps 1 and 6 of the proof of res:P8.S5.R07. The numbering was checked against the source of `Formalism.FourierDecayAlt.PB.GlobalCores` (rhq src: 10 F7.PoissonStepText, 11 J.PoissonJoint, 12 J.PoissonStepJoint, 13 SA.C.BoxSum, 14-22 S6.LatticesGeneral ... J.InstLatticeSums, 23 Sz.SizesMain, 24 J.SizesToRecursion, 25 J.GlobPositive, 26 S3.MainTheorem, 27 J.FormGivesMain) and against the Lean lines of R07.L1 to R07.L5 in P8_S5_d. The short descriptions of the conjuncts are kept.
- P8_S4_f (pass 1), smoothed sum bound as a numbered lemma: already satisfied (conjunct 13 is now cited to res:P8.S5.R07.L3; P8_S4_f proves `Formalism.SA.P.smoothedSumBound` in res:P8.S4.R07.L15).
- P8_S4_f (pass 2): not for this file (concerns the ledger item (L2) of rem:P8.S5.R07.ledger in P8_S5_d).

**Changed statements.** None.

**Build.** `build_section.py ... --name P8_S3_a_ed2`: OK, 19 pages, 0 undefined control sequences, 0 multiply defined labels, 14 undefined references (other files).
