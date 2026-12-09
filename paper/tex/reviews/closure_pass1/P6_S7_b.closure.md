# Closure report: P6_S7_b (closing editor, job P6_S7_b, 2026-11-30)

Ledger remarks before: 2 (`res:P6.S7.R13.Ledger`, `res:P6.S7.R15.Ledger`), plus two inline "(Ledger)" markers. After: 2, both rewritten to list only what remains open; the inline markers are gone. Four lemmas added (`res:P6.S7.R13.L3` to `res:P6.S7.R13.L6`); (N12) now defines matched pairs, natural local data, "commutes with c" and the flip map on polynomial families. Build `P6_S7_b_close`: OK, 25 pages (was 18), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes above 10pt; 78 undefined references (25 distinct labels, all in `label_index.tsv`).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P6.S7.R13.Ledger | (I1) square commutes with its constant (`SquareComm.square_commutes_with_all`, `FunObj.commutesWith_of_isSquareConst`, about 51) | (4) | new `res:P6.S7.R13.L6`: Fubini on the big route from (WC) and rapid decay, regularised small route, square-constant identity |
| res:P6.S7.R13.Ledger | (I1) sub-input: bound for the translated small-route kernel (`T.small_route_kernel_eq_unit_norm_mul_theta`, `T.exists_routeDatum_translationCombination_goodPlace`) | (5) | kept, item (2) of the rewritten Ledger |
| res:P6.S7.R13.Ledger | (I2) cusp step (`T.flipRun_cusp_transition`) | (1) | cited `res:P6.S6.R10b`(b) |
| res:P6.S7.R13.Ledger | (I3) formTop is a listed cusp form (`EndCusp.leadingForm_mem_cuspList`) | (3) | sentence + pointer in the proof of R13 |
| res:P6.S7.R13.Ledger | (I4) initial term (`FlipStart.flipSequence_start_condition`, about 175) | (5) | kept, item (1), with the reduction to (col), (row), (rep) |
| res:P6.S7.R13.Ledger | (I5) the flipped stages are tensors (`FlipRun.isTensor_flips_take`) | (3) | sentence + pointer |
| res:P6.S7.R13.Ledger | (I6) non-zero square constants (`RowClaim.ConstK`) | (1) | cited `res:P6.S6.R10c`(c) at the place of use |
| res:P6.S7.R13.Ledger | (I7) conversion on the opposite path (`T.flippedFiniteTensor_of_representing_oppositePath`, about 18) | (3) | re-indexing sentence + pointer |
| res:P6.S7.R13.Ledger | L2 (i) decomposition (`FlipRun.exists_decomp`, about 35) | (4) | new `res:P6.S7.R13.L4` |
| res:P6.S7.R13.Ledger | L2 (ii) independence (`T.totalTensorThetaLift_eq_of_schwartz_eq`, about 8) | (4) | new `res:P6.S7.R13.L3` |
| res:P6.S7.R13.Ledger | L2 (iii) sandwiched flip (`T.sandwichedFlip_routeThroughSmall_eq_inv_const_routeBig`, about 20) | (4) | new `res:P6.S7.R13.L5` |
| res:P6.S7.R13.Ledger | matching relation (`FunObj.IsMatched`, `RealMatch.Matched`, `IsNatDatum`, `HasFlip`) | (4) | definition written in (N12) "Matched pairs" |
| res:P6.S7.R13.Ledger | map Q -> Q^(ij) (`FlipRun.flipPolE`, `flipPol`, `matchLin`) | (4) | definition written in (N12) "The flip of polynomial families" |
| res:P6.S7.R13.Ledger | local square flip (`SplitFlip.squareFlip`, `FunObj.flipAt`, `Grid.flipTensor`) | (5) | kept, item (3) (definition not written; shared with P6.S6.R10a) |
| res:P6.S7.R13.Ledger | (TK^-) = `ThetaIntegralsAgree` | (1) | already defined in (N13) via `res:P4.S7.R18`, `res:P4.S7.R19`; dropped |
| res:P6.S7.R13.Ledger | edge-list form of L1 (`canFlip_flipOrder`, ...) | (3) | pointer sentence at the end of the proof of L1 |
| res:P6.S7.R15.Ledger | measures of the chain (`exists_rowMeas`, `exists_vol_row`, `nIter_meas_congr`) | (3) | sentence + pointers in (a) |
| res:P6.S7.R15.Ledger | chain properties along column m (`row_cusp`, `chain_props`, `chain_down_eq_liftP`) | (3) | sentence + pointers |
| res:P6.S7.R15.Ledger | B^+ = top-level Bessel period, independence of the volume datum (`bplus_eq_topLev_per`, `bplus_indep`) | (3) | sentence + pointers |
| res:P6.S7.R15.Ledger | chain integrand = per (`RowChain.chain_Q_eq`) | (1) | cited `res:P6.S6.R21`(c), `res:P6.S6.R22`, `res:P6.S6.R15`, `res:P6.S6.R23`, with pointers to the grid specialisations |
| res:P6.S7.R15.Ledger | chain iteration = iteration over (1,...,m-2) (`nIter_conAt_of_colPer`, `colcon_gen`) | (3) | re-indexing sentence + pointers |
| res:P6.S7.R15.Ledger | continuity and invariance of colFn (`RowClaim.colFn_cont_left`) | (3) | sentence + pointer (invariance also `res:P6.S6.R11`(iv)) |
| res:P6.S7.R15.Ledger | convergence of B^+ for a row volume (`RowBplus.bplusConv_col`) | (3) | reason written (compact quotient, continuous invariant integrand) + pointer |
| res:P6.S7.R15.Ledger | linearity of B^+ (`bplus_sum_right`, `bplus_smul_right`) | (3) | pointer |
| res:P6.S7.R15.Ledger | (b) `bplus_fsum`, `opp_contAut` | (3) | pointer |
| res:P6.S7.R15.Ledger | (c1) `AdelicSplit.adelic_split` | (1) | cited `res:P6.S6.R28.L3` |
| res:P6.S7.R15.Ledger | (c2), (c3) closedness of Jacobi and Bessel groups | (1) | cited `res:P4.S3.R13c`(a) |
| res:P6.S7.R15.Ledger | (c4) `FunObj.congLev_open_compact` | (3) | sentence + pointer |
| res:P6.S7.R15.Ledger | (d) (Mv) `RowInv.conAt_move`, `mvD_theta` | (3) | sentence + pointer |
| res:P6.S7.R15.Ledger | (d) (B) `T.lastRow_unfolding_basicHypotheses` | (5) | kept |
| res:P6.S7.R15.Ledger | (d) (R) `T.innermostIntegrand_leftPeriodInvariant_largeDepth` | (5) | kept |
| res:P6.S7.R15.Ledger | (d) (KF) `T.flippedFiniteTensorLatticeFixed_largeDepth` | (5) | kept |
| res:P6.S7.R15.Ledger | (d) (Lin) `T.unfoldedProduct_depends_on_dataProduct`, `T.definitePeriod_depends_on_productFunction` | (5) | kept |

## CHANGED OR ADDED RESULTS

res:P6.S7.R13.L3 -- added: independence of the representing tensor (two tensors along a path with equal sums of products of attached local functions on half-supported arguments have equal lifts Q.tau of every listed cusp form, under the cusp step property and base twist); first Lean root `GlobalTheory.T.totalTensorThetaLift_eq_of_schwartz_eq`.
res:P6.S7.R13.L4 -- added: class decomposition around a square (tau_2 and tau' built from residue classes of the outer arguments and natural local data of depth e_w represent (T_w) and (fl_ij T_w) with the given e); first Lean root `GlobalTheory.FlipRun.exists_decomp`.
res:P6.S7.R13.L5 -- added: sandwiched flip, L_{p_s}(Q.(alpha x sigma_s x beta))F = c^{-1} L_{p_b}(Q^(ij).(alpha x sigma_b x beta))F when the square commutes with c != 0; first Lean root `GlobalTheory.T.sandwichedFlip_routeThroughSmall_eq_inv_const_routeBig`.
res:P6.S7.R13.L6 -- added: under (TLI), (WC), (TK^-), eventually with C_F0 = x_0 = 0, every square of the choice commutes with its square constant; first Lean root `GlobalTheory.SquareComm.square_commutes_with_all`.

No printed statement of an existing numbered result was changed. The notation paragraph (N12) gained full definitions (matched pairs, natural local data, "commutes with c", the flip map Q -> Q^(ij)); the statement of L2 uses "commutes with c" with the same wording as before, and R13 uses matched pairs only through L2.

## STILL OPEN

- res:P6.S7.R13.Ledger; (1) the initial term (I4) of the flip: column identity, row identity and the local representation of the given stage with z_t in Xi(t); `GlobalTheory.FlipStart.flipSequence_start_condition` (about 175 declarations), with `GlobalTheory.T.flipSequence_column_succ` (about 14), `GlobalTheory.T.twisted_theta_tower_first_occurrence_exists` (about 23), `GlobalTheory.T.twisted_theta_first_occurrence_finite_swapped_pair` (about 113). (2) the bound for a translated small-route kernel in Step 2(a) of L6 (small-route kernel = unimodular multiple of a theta function of the triple pair; a translation combination landing in the space where (TK^-) bounds theta functions); `GlobalTheory.T.small_route_kernel_eq_unit_norm_mul_theta` (about 12), `GlobalTheory.T.exists_routeDatum_translationCombination_goodPlace`, `GlobalTheory.ZConvIdent.translates_kerSmall_le_theta`, on the unitary-conjugation triple `GlobalTheory.FunObj.SquareTriple`. (3) the local square flip is not defined in ordinary mathematics; `GlobalTheory.SplitFlip.squareFlip`, `GlobalTheory.FunObj.flipAt`, `GlobalTheory.SplitFlip.Grid.flipTensor` (about 15 definitions in one file).
- res:P6.S7.R15.Ledger; the four inputs (B), (R), (KF), (Lin) of part (d) (invariance of the integrand): `GlobalTheory.T.lastRow_unfolding_basicHypotheses` (about 22), `GlobalTheory.T.innermostIntegrand_leftPeriodInvariant_largeDepth` (about 24), `GlobalTheory.T.flippedFiniteTensorLatticeFixed_largeDepth` (about 32), `GlobalTheory.T.unfoldedProduct_depends_on_dataProduct` (about 33), `GlobalTheory.T.definitePeriod_depends_on_productFunction` (about 23).

## APPENDIX A REQUESTS

None. (The classical facts used are cited to existing entries: Weil's convergence criterion `res:A.5.2` through (WC); rapid decay and finite volume `res:A.6.3`.)

## REQUESTS TO OTHER FILES

- `P6_S6_b.tex`, `res:P6.S6.R10c`(c) and item (c) of `res:P6.S6.R10c.Ledger`: "matched pair" is now defined in ordinary mathematics in (N12) of `P6_S7_b.tex` (paragraph "Matched pairs"); the proof can cite it and the Lean names `IsMatched`, `kerBig`, `kerSmall` can leave that Ledger as undefined objects.
- `P6_S7_a.tex`, (N8) (definition of square constants: "every pair matched for r and the frames of S"): the same definition can be cited from (N12) of `P6_S7_b.tex`.
- `P6_S6_a.tex`, `res:P6.S6.R10a` (the flipped local datum T_flip(mu,Phi,w) is named but not defined): it is built from the local square flip, which is item (3) of `res:P6.S7.R13.Ledger`; whoever defines T_flip there should define the local square flip, and this file can then cite it.
- `label_index.tsv` (not a section file): labels of `P6_S6_b.tex` such as `res:P6.S6.R10b.L4` to `L9` are missing from the index; this file therefore cites the statement of (LC) by the paragraph "The grid" (after `res:P6.S6.R10b.D1`).

## EDITORS' ITEMS

- DISMISSED (already applied): notation check against chunk a and P6.S6.R10a (evidence header); (N10) identifies twists with the tuples mu and the conclusion of R13 with StepFlip; e^top_ij and chunk a's e_ij are distinct symbols; no clash.
- DISMISSED: step ratios u_l in R07 (fixed letter u): inherited from the printed statement of `res:P6.S7.R06`(d) and from the Lean; no Lean reason to change a printed statement.
- DISMISSED: fixed letters n, q, b, a, r, f, k in R14: renaming would desynchronise its application in `P6_S7_c.tex` (R19); they are local variables of an abstract lemma.
- DISMISSED (blueprint-only): mis-resolved blueprint root `GlobalTheory.Mem.R3.GrpAt`.
- APPLIED: wrong reference in (N13): (LC) was cited as item "(vi)" of `res:P6.S6.R10b.Ledger` (which has items (i) to (iii)); it now points to the paragraph "The grid" of `P6_S6_b.tex` where (LC) is stated.
