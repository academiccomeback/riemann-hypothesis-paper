# Referee report: P8_S3_a (Part VIII, section 3, chunk 1 of 3)

Piece reviewed: `E:/Riemann Hypothesis/paper/tex/sections/P8_S3_a.tex` with its evidence file.
Units, in file order: `P8.S3.R01` (abstract pair bound) and `P8.S3.R05` ("Theorem A", split into D1, L1 to L9, the
theorem, C1, L10 and a Ledger remark). Both present, in file order, labelled `res:<id>`, with origin marks and Lean lines.

Build of the draft (`--name P8_S3_a_ref`): OK, 19 pages, 0 undefined control sequences, 9 undefined references (all to
other sections), 0 overfull boxes above 10pt. All 161 Lean names of the Lean lines, the `\LeanRef` pointers and the
Ledger were checked with `rhq.py sig`: all exist.

Findings are stated as found in the writer's draft; the repairs are listed at the end of the evidence file
("REVIEW RESPONSES").

---------------------------------------------------------------------------------------------------------------------

## Unit P8.S3.R01 (abstract pair bound): verdict MINOR

### Statement
Checked against `Formalism.FourierDecayAlt.PB.Terms` (fields `op, vec, rowOf, io, isId, G, gener, GG, Gam1, s0, scal`)
and its attached definitions (`idSet ... pairAbs`, `StatementPB.lean:45-109`), `PB.PairBoundAbstract` (part (a)) and
`PB.PairBound` with `PB.SizeNumbers` (part (b)). Every hypothesis matches: (S1) = `AbsConv`, (S2) = `NormExpansionOn`
on `genSet` and `ngSet`, (S3) = `GGBound Pg` (Mathlib `PosSemidef`, which includes Hermitian), (S4) = `RowOrth`,
(S5) = `CorankPos`, (S6) = `IdZero`, (R1) to (R4) = `RowBig`, `RowNotScalar`, `RowMain`, `RowNG`; `0 <= Pg`,
`0 <= dd`, the nine size inequalities, `0 <= delta <= b^-7`, `0 <= e1 <= exp(12 f 2^-(k-2r-2))` and the four
substituted parameters of (b). The natural-number subtractions `k-2r-2`, `k-2r-5` never truncate (as `4r+12 <= k`).
The incompleteness of `H` and the value 0 of a non-convergent `tsum` are stated and shown harmless. Conjugate-linearity
in the first variable is stated (Mathlib convention).

* R01-1 (minor, C.1 principle 6). The conclusion of (a) takes square roots of `Pg(A+2eps)` and `Pg(eps+eps')`, where
  `A`, `eps`, `eps'` are arbitrary reals; Lean uses `Real.sqrt` (value 0 on negative numbers). The convention was not
  stated, and Step 5 used it silently. Fix: state `sqrt y := 0` for `y < 0` in (a), and in Step 5 derive
  `||K_S||^2 <= Pg(...)d` first and note that a negative radicand forces the norm to vanish.

### Proof
PROOF-READ against `t_PairBoundAbstract`, `t_PairSplit`, `norm_sq_tsum`, `t_SubFamily`, `t_PriceOfIota`,
`t_EqualIota`, `t_TextClosing`, `t_PairBound`, `t_NumPrice` (with `price_exponential_bound`), `t_NumExp`, `t_NumLoops`,
`t_NumDens`, `t_NGExponent`, `t_NumNG`, `t_EtaZero` (`GrowthOfBasic.lean`). Steps 1 to 5 follow the Lean exactly
(label energy as pair sum, split by corank using (S5), monotonicity of absolute pair sums, rank-one decomposition of
`c Id - Gamma`, triangle inequality). Step 6 recomputed: `e^{6u} <= 1+7u` (needs `72u <= 1`), `(1+u)^2+2u^2 <= 1+3u`,
`(1+7u)(1+3u) <= 1+11u`, `(1+7u)2u^2 <= 3u^2`, `(1+11u/2)^2 >= 1+11u`, `(7u/4)^2 >= 3u^2`, `(1+29u/4)^2 <= 1+16u`
(needs `u <= 0.028`), all valid for `u = b^-7 <= 16^-7`; in (iv), `5 log 2 - 1 - 32(log2/2 - 1/5 - 1/32) < 0`; in (v),
`log2/2 > 1/8 + 1/5`. All ten pointers checked with `sig`; each states what its sentence says and is routine
(numerics or a two-line Hilbert-space identity).

* R01-2 (minor, W6 and C.1 principle 1). Fixed letters reused: `u` (word) for `b^-7` in Step 6; `x` and `a` for vectors
  in Steps 1 and 4; `j` as a label index in (S2) and Step 4. Fix: rename (`vartheta`, bold `y`, `i'`).
* R01-3 (minor, notation). Bold `1` denotes the all-ones vector in Convention (3) and in the proof of L2, and the
  identity matrix in (S3) and Step 4. Fix: write `Id` for the identity matrix.
* R01-4 (minor, density). Step 6 (iv) re-derives the elementary estimate `log k <= log 32 + k/32 - 1` and the resulting
  linear inequality in full, although the step is delegated to `t_NumDens`. Fix: one clause with the method and the
  pointer.

---------------------------------------------------------------------------------------------------------------------

## Unit P8.S3.R05 ("Theorem A"): verdict MAJOR (completeness of the first Lean root); the printed mathematics is correct

### Statement (theorem and split results)
Checked against `StatementTB.lean` (all of `Pt, level, blockStart, join, IsPt, IsTower, Tower, PSDOn, IsProb, Data`
and its derived quantities, `GramPSD, WordsPos, KernelSupport, EstWave, PoissonStep, EstLift, EstBlock, LatticeSums,
EstE, Cutoff, LeadingDomination, SizesBelow`, `SplitBySize, SchurStep, DiagStep, OneStep, MultiStep, OneLevel,
LimitStep`), `StatementTC.lean` (`KrPSD, EBounds, DomMin, DomAfter, OneLevelAfter, TheoremAAfter, RecHypAfter,
ProductOfEMax, SumBoundMax, RecursionWithDens, scaleTop, DomScaleTop, RecHypScaleTop, DensSum, DensLeTwo, DensSize,
DensChain`), `StatementK.lean` (`JointTheoremA`) and `Statement.lean` (`RecursionText`). Hypotheses (A1) to (A15)
match field by field, including the order of quantifiers (the probability vectors of (A8), (A10), (A11) chosen before
`Y`, `kappa`; (A9) for every word; (A10) excluding `(i,s) = (r+1,1)`; the cut-off as "eventually for eta -> 0+"). The
datum field `Th` does not enter `TheoremAAfter` and is rightly omitted. Lean division in `maj` is stated
(`rho_v/0 = 0`).

Explicit constants: `theoremAAfterOfSteps` takes `C0 = max(3C1, 2C4)`, `C = max(C0, CJ)`,
`C' = max(max(C'J, 3C1), 1)`, and `theorem_a_after` uses `joint_theorem_A' = P.K.jointTheoremA`, which gives
`C'J = 2C0` and `CJ = e^9` (from `RecText.recT`). Hence `C_rec = max(3C_lat, 2C_blk, e^9)` and
`Theta_0 = max(6C_lat, 4C_blk)` as printed (PROOF-READ). Printing explicit values is a valid strengthening of the
existential.

C1 (a), (b) are `RecursionWithDens` and `RecHypScaleTop` with their premises (`TheoremAAfter`, `DomScaleTop`,
`SumBoundMax`) discharged; `t_MainRow` (`GrowthOfBasic.lean:1070-1130`) uses `DomScaleTop` and `SumBoundMax` only as
premises of `RecHypScaleTop`, so not stating them separately loses nothing. L10 (a) to (d) are `DensSum`,
`DensLeTwo`, `DensSize`, `DensChain`; `t_MainRow` uses `DensChain` with its three premises.

* R05-1 (minor). L1 (a), (b) leave `i, s, w, z, k` unquantified, and (b) reuses `z` both as a fixed label and as the
  index of the family. Fix: "Let `i,s`, `w`, `z` be given" and index the family by `z'`.

### Proof
PROOF-READ: `B2.theoremAAfterOfSteps` (Theorem), `P.K.jointTheoremA`, `RecText.recT` (L8), `P.limitStep` (L9),
`P.schurRecursion_true` (L3), `P.splitByLastSize` (L2), `J1.t_RecursionWithDens` (C1 (a)), and the statements of
`B1.oneLevelAfter = oneLevelAfterOfOld one_level_inequality_split_by_size`, `B1.KrR`, `B1.ThR`, `B1.sel` (route
remark). The text proves L4 to L7 directly from (A7) instead of following the Lean route through the old domination
hypothesis and the modified datum `B1.Dp`; I re-derived every step: L4 (monotonicity plus periodicity on
`X_{i-s} x X_{i-s}`, representatives inside `Sigma`), L5 ((A8) with `max{m,0}`, (A12), (A9), (A7)(iii), L1 (b)), L6
((A11), (A7)(iii), L1 (b)), L7 (word-length bookkeeping `|w''| <= |w|+(s+2)K <= bd(i-s)` since `s+2 <= 4s`), L3 (Schur
test with row and column sums of `max{maj,0}` bounded by (A12) through injectivity of `z' -> z^-1 - z'^-1`). The
direct route is valid and is the same argument; the remark on the route is accurate (`KrR` restricts `Kr i` to
`X i x X i`, `ThR` takes the majorant of `sel`, a chosen element of `Sigma` in the class, and 0 for classes missing
`Sigma`). Theorem, Step 1: `(1+a)(1+e) <= 4`, `4C_blk^{fs} <= (2C_blk)^{2f(s-1)}` (as `f(s-1) >= 1`, `s <= 2s-2`),
`prod_{s'<s} upsilon <= Theta^{-2f(s-1)}`: checked. Step 2: `sigma_i` as in Lean (`sup` of `toNNReal`), `sigma_0^2 <=
tilde sigma`, L8 hypotheses (`lambda_0 <= rho`, `rho <= 1/2`, `r rho <= 1`): checked. L8: `sum_{s=2}^i rho^{s-1} <=
2rho - 2rho^i` (induction step needs `rho <= 1/2`), convexity bound `e^{6x} <= 1 + e^9 x` for `0 <= x <= 3/2`:
checked. L9: matches `limitStep` (tower with `Sigma = S`, `rows_le_form`, eventual cut-off): checked. C1 (b): each
hypothesis of the scaled datum re-derived (only `Kr_{r+1}` and `e_{r+1}` change; (A7) at level `r+1` scales because
`r+1-s <= r` and `e_{r+1} = 0`). L10 recomputed (`c^-h <= 4 2^-h c^-2`, `sum c^-2 <= 3/4`, `12f2^-h <= 2/3 < log 2`,
`18f <= 2^{f+5}`).

All nine pointers of the unit checked with `sig` (`finite_pts`, `X0`, `Xs_eq`, `sum_ind_Xs`, `Sf_pts`, `budget_step`,
`size_le_one`, `coef`, `sq_sum`): each states what its sentence says; all are bookkeeping of lists and finite sums or
numerics (the computation behind `coef` is also written out).

* R05-2 (MAJOR, completeness). The first Lean root, `Formalism.FourierDecayAlt.P.HilbertSchmidtNorm.globalCores`, is
  the 27-conjunct bundle `PB.GlobalCores`; the text states and proves conjuncts 1 to 9 (Theorem, C1, L10) and parks
  conjuncts 10 to 27 in one Ledger remark, neither stated as results nor proved. They are real arguments, not routine:
  `Final.poisson_summation_text` (= `F7.PoissonStepText`: the Poisson formula over a lattice and the resulting
  inequality; 24 dominated declarations), `Formalism.SA.P.smoothedSumBound` (= `SA.C.BoxSum`, the lattice-point sum
  in a fractional ideal), the CM-ideal facts `S6.LatticesGeneral`, `S6.IdealsMatch`, `S6.NormIdl`, `S6.DegreeFacts`,
  the instantiation statements `J.*` (PoissonJoint, PoissonStepJoint, FrameProducts, XIsLamOne, LatticeSumsJoint,
  InstSizes, InstLatticeSums, SizesToRecursion, GlobPositive, FormGivesMain), `Final.sz_sizesMain` (= `Sz.SizesMain`,
  72 dominated declarations) and `Final.counting_theorem` (= `S3.MainTheorem`, 12). The blueprint puts `sz_sizesMain`
  and `poisson_summation_text` in this unit's TRACING QUEUE and keeps `counting_theorem` in its assembly; with the
  queue item `one_level_inequality_split_by_size` they make up the 14.2 pp of the estimate. No other unit of the
  blueprint carries them (searched all results files), and `t_MainRow` destructures the bundle and uses them
  (`hPT, hPJ, hPSJ` give (A9); `hILS ... hX` give (A1) and (A12); `hSR, hSz, hGP` give the size conditions; `hMT, hFM`
  give the mass-data conclusion). So the main row rests on 18 statements that the paper does not prove. This is the
  pattern the level-of-detail rule forbids (first part in full, the rest left out), but the omitted statements are
  not steps of the printed theorem, whose proof is complete. Exact fix: the editors must assign the 18 conjuncts to
  numbered results (natural homes: the lattice and ideal facts with `P8.S3.R14`; sizes, thresholds and mass data with
  `P8.S5.R07` or a new section after Part VIII S3; the Poisson summation inequality as a lemma with a reduction to a
  classical Poisson summation theorem once an Appendix A entry exists), each written out from the named Lean proof.
  It cannot be repaired inside this chunk: the statements need the notions of the instantiation (CM fields, period and
  lift ideals, frames, `Sz.Glob`, `S3.MassData`), which are defined outside this section, and about 150 dominated
  declarations would have to be read. The repair here only makes the Ledger accurate and explicit about this.
* R05-3 (minor). Ledger entry (10) described only the inequality, not the Poisson identity also asserted by
  `PoissonStepText` (`PoissonAt`), and wrote `hat phi(0)` for `Re hat phi(0)` (`poissonBound`); entry (13) used the fixed
  letter `x` for box sizes. Fix: complete (10), rename to `y_w`.
* R05-4 (minor, W6 and C.1 principle 1). Fixed letters reused in the unit: `b` as the start of a block (while the same
  section uses `b = exp(x^eps)` in R01 (b)); `k` and `n` as block index and block count in (P1) and `k` as a level
  index in `N^0_{eta,k,w}`, L1, L7, Theorem Step 2; `n` in `W_{<=n}` and in L10; `m` and `a` in L3; `q`, `j`, `x` in L8;
  `q`, `m`, `x` in L10; `delta` in L9 (the defect of C.2, which the writer avoided in R01 by renaming it `beta`). Fix:
  describe the blocks of a point without indices, write the block start `sans-serif b`, the level index `i'` or `i`,
  and use local letters (`beta_{w'}`, `omega`, `sans-serif q`, `sans-serif x`, `h`, `c`, `gamma`).
* R05-5 (minor). L5, last step: the bound `sum_{z0} g_A(z0) <= (1+e_i)M` is multiplied by `lambda_L` without noting
  `lambda_L >= 0` (true by (A12) with `L` empty, as in L3). Fix: say so.
* R05-6 (minor). L10 (a): "N the largest prime occurring" is undefined for `S` empty. Fix: treat `S` empty first.
* R05-7 (minor). L9: "the right side above equals `S(Y)`" uses that pairs with `K_{r+1}(P,P') = 0` contribute 0 to both
  sides; not said. Fix: one parenthesis.

### Rules W1 to W12 and density
No Lean identifier in a printed statement; Lean names only in Lean lines, pointers and the Ledger; no forbidden
phrase; no em dashes; attributions to "the formalization"; the classical inputs (Schur product theorem, spectral
theorem, convexity) are cited by name. Density is that of a research paper except R01-4. Ledger use: the Ledger remark
covers real arguments (correct use of a Ledger), but see R05-2 for its size.

### Build after repair
`python build_section.py ... --name P8_S3_a`: OK, 19 pages, 0 undefined control sequences, 9 undefined references
(other sections), 0 overfull boxes above 10pt.
