# Closure report: P6_S6_b (third closing pass, 2026-12-06)

Ledger remarks before: 2 (`res:P6.S6.R10b.Ledger`, items (i)--(iii); `res:P6.S6.R10c.Ledger`, items (a)--(e)).
Ledger remarks after: 0 (`res:P6.S6.R10b.Ledger` converted to a 1-sentence `[Note]` remark retaining its label because `P6_S7_b.tex` and `P6_S9_b.tex` reference it; `res:P6.S6.R10c.Ledger` deleted as no other section file references it).
Twelve numbered results added (`res:P6.S6.R10b.D2`, `res:P6.S6.R10b.L16`--`L19`, `res:P6.S6.R10c.L1`--`L7`), adding 17 pages (39 -> 56 pages).
Build `P6_S6_b_close3`: OK, 56 pages, 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character` lines, 0 non-ASCII characters; all references resolve against `P6_S6_b.tex` or `label_index.tsv` (apart from pre-existing Appendix B table label `tab:B3-recF`).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P6.S6.R10b.Ledger | (i) Full definition of the grid of a real datum (`GlobalTheory.Grid.GridPre`, `GridPre.Is`) | (4) | written `res:P6.S6.R10b.D2` unfolding every field of `GridPre`, `GridSp`, `PlaceDat`, `Node`, `ArrS`, `ArrT`, `HermitianOrthogonalExtensionData`, `IsCosetVec`, `GapCond`, `gap`, `cen`, `parV`, `parP`, `parXp` and all five packages of `GridPre.Is`; updated the following paragraph ("Arrow conventions and property (LC)") |
| res:P6.S6.R10b.Ledger | (ii) Steps 1 and 2 of `res:P6.S6.R10b.L10` (block rule along the four arrow families and archimedean Rallis package including fourth property) | (4) | written `res:P6.S6.R10b.L16` (signed-list partner criterion and block relation for (X), (th), (up)/(dn), (col)) and `res:P6.S6.R10b.L17` (archimedean record with fourth Rallis property from `res:P6.S3.R03.L2`, `res:P6.S3.R03.L3`, `res:A.5.22`(d), and factor exchange for reversed branches of `PairPar`); updated `res:P6.S6.R10b.L10` Steps 1 and 2 |
| res:P6.S6.R10b.Ledger | (iii) Realisation of a choice by a grid (`exists_gridPre`) and rightward/downward transfer statements | (4) | written `res:P6.S6.R10b.L18` (5-step construction of matching grid) and `res:P6.S6.R10b.L19` (rightward and downward convergence/cusp-of-type transfers); updated `res:P6.S6.R10b` proof (b), `res:P6.S6.R10b.Inputs`, and `res:P6.S6.R10b.AssemblyLedger`; converted `res:P6.S6.R10b.Ledger` to a 1-sentence `[Note]` remark |
| res:P6.S6.R10c.Ledger | (a) Eleven `SumOK` conditions (`sumOK_classes`, `sumOK_flat_fin_ex`, `sumOK_ex`, `gridKernelPairing_independent_of_expansion`, `flatIntegrable_aaVac_of_conductor`) | (4) | written `res:P6.S6.R10c.L1` (classes, inverse orders, weights, interlacing/shift, reading, vectors, expansion independence) and `res:P6.S6.R10c.L2` (flat integrability via `res:P6.S7.R15.L5`, finiteness of unfolding support, existence of coset expansions, flat integrability of `aaVac`); updated `res:P6.S6.R10c` proof (a) |
| res:P6.S6.R10c.Ledger | (b) Rationality of $v_K$ (`GlobalTheory.RowTest.SumRat.vK_mem`) | (4) | written `res:P6.S6.R10c.L3` (5-step rationality proof using `res:P6.S7.R19.L1`, canonical coset expansions, unfolded flip tensor values, rational form coordinates, normalised kernel chains, and branching pairings); updated `res:P6.S6.R10c` proof (b) |
| res:P6.S6.R10c.Ledger | (c) Big-kernel integrability, integrable small-kernel translates, and non-vanishing big-route integral | (4) | written `res:P6.S6.R10c.L4` (big-kernel integrability by Weil convergence and small-kernel integrable translates via `res:P6.S7.R13.L8` and Theorem K) and `res:P6.S6.R10c.L5` (4-step non-vanishing of the big-route integral via strong approximation for $\SU$, mixed-model square-flip matching, Gaussian Fock span, and big-kernel identification); updated `res:P6.S6.R10c` proof (c) |
| res:P6.S6.R10c.Ledger | (d) Row-0 matching grid, lift transport, and column Bessel convergence | (4) | written `res:P6.S6.R10c.L6` (column-0 matching from `res:P6.S6.R10b.L18` with measure replacement, lift transport and row induction, and column Bessel convergence from compactness of definite and unipotent quotients); updated `res:P6.S6.R10c` proof (d) |
| res:P6.S6.R10c.Ledger | (e) Equivariance of $\theta_\downarrow$ and idempotence of $e_0$ | (4) | written `res:P6.S6.R10c.L7` (flag-level induction along descending chain with Schur injectivity; idempotence of $e_0$ via core (C11) and (M8)); updated `res:P6.S6.R10c` proof (e); deleted `res:P6.S6.R10c.Ledger` |

## CHANGED OR ADDED RESULTS

- res:P6.S6.R10b.D2 — added: full definition of the grid of a real datum (`GlobalTheory.Grid.GridPre`, `GridPre.Is`, place data, auxiliary characters, nodes, arrows, orthogonal extensions, coset vectors, prescribed parameters).
- res:P6.S6.R10b.L16 — added: block relation (paired step) along all four families of grid arrows under `(Sz)` (`GlobalTheory.T.contragredientThetaParams_addBlockArrow` and sibling arrow theorems).
- res:P6.S6.R10b.L17 — added: archimedean Rallis package for paired steps, including fourth Rallis property on the receiving side (`GlobalTheory.RealPlaceTheta.exists_record_theta_all`, `GlobalTheory.PairLift.rulePar_of_pairPar`).
- res:P6.S6.R10b.L18 — added: existence of a grid realising a grid datum and Weil datum of gap constant 1 (`GlobalTheory.GridJoin.exists_gridPre`).
- res:P6.S6.R10b.L19 — added: rightward and downward transfer of convergence and cusp-of-type along matching grids (`GlobalTheory.RightArrowCusp.lift_right_of_smooth` and downward transfer lemmas).
- res:P6.S6.R10b.L10 — changed (proof only): Steps 1 and 2 now proved by `res:P6.S6.R10b.L16` and `res:P6.S6.R10b.L17` (statement unchanged).
- res:P6.S6.R10b.Ledger — changed (remark): converted from `[Ledger]` to 1-sentence `[Note]` remark retaining its label for cross-file references.
- res:P6.S6.R10b.Inputs — changed (remark, wording only): updated range to `L1`--`L19` and removed Ledger pointer.
- res:P6.S6.R10b — changed (proof (b) only): cites `res:P6.S6.R10b.L18` and `res:P6.S6.R10b.L19` instead of Ledger (iii) (statement unchanged).
- res:P6.S6.R10b.AssemblyLedger — changed (remark, wording only): records that the proof is now complete under the published inputs.
- res:P6.S6.R10c.L1 — added: finiteness of classes, non-zero inverse orders, weight, interlacing/shift, reading, vectors and expansion independence (`GlobalTheory.FunObj.GridChoice.sumOK_classes`, `GlobalTheory.T.gridKernelPairing_independent_of_expansion`).
- res:P6.S6.R10c.L2 — added: flat integrability of flipped local tensors and `aaVac`, finiteness of unfolding support, and existence of expansions (`GlobalTheory.FunObj.GridChoice.sumOK_flat_fin_ex`, `sumOK_ex`, `flatIntegrable_aaVac_of_conductor`).
- res:P6.S6.R10c.L3 — added: rationality $v_K(\mu,z,\mathfrak i)\in\sigma_0(\LL)$ under the field condition (`GlobalTheory.RowTest.SumRat.vK_mem`).
- res:P6.S6.R10c.L4 — added: integrability of big square kernels and existence of integrable small-kernel translates (`GlobalTheory.T.square_convolution_estimate`, `exists_integrable_translates_small_convolution`).
- res:P6.S6.R10c.L5 — added: non-vanishing of the big-route square integral (`GlobalTheory.T.dominant_term_ne_zero`).
- res:P6.S6.R10c.L6 — added: row-0 grid realisation, lift transport, and column Bessel convergence (`GlobalTheory.T.twist_row_lift_exists`, `besselPeriodCorank_converges_column`).
- res:P6.S6.R10c.L7 — added: equivariance of the descending lift $\theta_\downarrow$ and idempotence of $e_0$ (`ThetaProjectionIdempotent.CompanionTheory.Member.ThetaDownProjection.thDn_act`, `heckeProjector_idempotent_compositeLift`).
- res:P6.S6.R10c — changed (proof only): parts (a)--(e) now cite `res:P6.S6.R10c.L1`--`L7` directly (statement unchanged); `res:P6.S6.R10c.Ledger` deleted.

## STILL OPEN

none

## APPENDIX A REQUESTS

none

## REQUESTS TO OTHER FILES

- `P6_S7_b.tex` (around line 97, paragraph `(N13)`): currently writes "whose archimedean input is recorded in `\cref{res:P6.S6.R10b.Ledger}~(ii)`"; may be updated to cite `\cref{res:P6.S6.R10b.L16}` and `\cref{res:P6.S6.R10b.L17}` directly (label `res:P6.S6.R10b.Ledger` has been retained on a `[Note]` remark so no reference is broken).
- `P6_S9_b.tex` (where it references `res:P6.S6.R10b.Ledger`): similarly may be updated to cite `res:P6.S6.R10b.D2` / `res:P6.S6.R10b.L16`--`L19` directly.
- `P16_S13_a.tex` (Appendix B index): add entries for the twelve newly added results `res:P6.S6.R10b.D2`, `res:P6.S6.R10b.L16`--`L19`, and `res:P6.S6.R10c.L1`--`L7`.
- `P16` (Appendix D open-ledger inventory): remove `res:P6.S6.R10b.Ledger` and `res:P6.S6.R10c.Ledger` from the open Ledger list (`P6_S6_b` now has 0 open Ledger remarks).

## EDITORS' ITEMS

- No new items addressed to the editors; all prior "not reproduced" / "used as stated" / Ledger qualifications in `P6_S6_b.tex` have been removed.
