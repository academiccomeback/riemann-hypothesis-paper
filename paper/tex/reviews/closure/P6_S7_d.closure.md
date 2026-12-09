# Closure report (third closing pass, 5 Dec 2026): P6_S7_d (units P6.S7.R21 with L1-L17, P6.S7.R22)

This report replaces the second-pass report (untouched backup kept in `reviews/closure_pass2/P6_S7_d.closure.md`) and records what Pass 3 did.

Ledger remarks before: 1 (`res:P6.S7.R21.Ledger`, items (B) and (C)). After: **0** (`res:P6.S7.R21.Ledger` completely closed and removed; zero cross-file references verified across all non-generated `P*.tex` files).
Build: `build_section.py ... --name P6_S7_d_close3`: OK, 42 pages (26 before, +16 pages), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 9pt), 0 `Missing character` lines in `main.log`, 134 undefined references (all to labels of other files; every `\cref` target is in this file or in `label_index.tsv`), 306 `\Lean`/`\LeanRef` entries (243 unique, 0 missing in `decls.sqlite`), 0 non-ASCII bytes, 100% CRLF preserved.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P6.S7.R21.Ledger | (B) product identities `(PI_X)` of `res:P6.S7.R21.L5` (a)--(d) (inner top vertices, base top vertex under $K^+$, inner row vertices, last pair) | 4 | WRITTEN: added local unfolding recall paragraph (*The local unfolding model*), new L11 (place-model transport for Weil operators via wave expansion and Heisenberg intertwining), L12 (action of lattice stabilisers on a lattice vacuum via `res:A.5.18`~(a), density, splitting law and unitarity), L13 (equivariance and admissibility of the local square flip and sequential flips), L14 (moving arguments of the flat tensor at column vertices via measure-preserving affine step changes and $VW=1$ phase cancellation in the $\mathrm{ordL}$-filtration), L15 (local invariance and transformation laws of unfolding terms at all five vertex types), product-function notation paragraph, and L16 (the four product identities `(PI_X)` for (a)--(d)). Proof of L5 updated to cite L16; item removed. |
| res:P6.S7.R21.Ledger | (C) product identity `(PI_0)` of `res:P6.S7.R21.L5`~(e) (first row vertex $V_{0,m}$ with level character $\chi_t$) | 4 | WRITTEN: new L17 (the product identity `(PI_0)`, combining `res:P6.S6.R10c`~(a) for `SumOKK`, L12 and L11 for the vacuum/place-model scalar, L13~(b) to transfer the initial-stage eigenvalue $\lambda_{t,w}(\kappa_w)$ through the $m^2$ flips to $T_{\mathrm{flip}}$, L15~(e) for the local unfolding-term transformation law, and $\chi_t(\mathsf u)\prod_w\lambda_{t,w}(\kappa_w)=1$). Proof of L5~(e) updated to cite L17; `res:P6.S7.R21.Ledger` removed. |

## CHANGED OR ADDED RESULTS

- res:P6.S7.R21.L11 added: place-model transport for Weil operators from a vacuum identity to all Schwartz--Bruhat functions on the $e$-half (Lean `GlobalTheory.SplitLinear.om_model_of_base`).
- res:P6.S7.R21.L12 added: action of finite lattice stabilisers on a lattice vacuum as a product of split-place determinant factors (Lean `GlobalTheory.T.weilLatticeVacuum_eq_prod_splitPlace_factors`).
- res:P6.S7.R21.L13 added: equivariance and admissibility of the local square flip (a) and sequential transfer of integral-vertex eigenvalue laws along a flip list (b) (Lean `GlobalTheory.T.splitThetaGrid_isAdmissible_flipTensor`, `GlobalTheory.FirstRowEndLaw.flips_law`).
- res:P6.S7.R21.L14 added: moving arguments of the flat tensor at inner column vertices (a) and at the base column vertex $(m,0)$ (b) by measure-preserving affine changes and phase invariance (Lean `GlobalTheory.T.flatTensor_moveArguments_lastRow_vertex`, `GlobalTheory.TopZeroFirst.flatTensor_moveEnd`).
- res:P6.S7.R21.L15 added: local invariance and transformation laws of unfolding terms at inner column vertices (a), base column vertex (b), inner row vertices (c), corner $(m,m)$ (d) and first row vertex $(0,m)$ (e) (Lean `GlobalTheory.TopLevelInv.datum_colMove`, `GlobalTheory.TopZeroFirst.datum_end`, `GlobalTheory.FlatRowMove.flat_move`, `GlobalTheory.LastVertexLoc.datum_moved`, `GlobalTheory.FirstRowTermLaw.datum_law`).
- res:P6.S7.R21.L16 added: product identities `(PI_X)` at the vertices of L5~(a)--(d) (Lean `GlobalTheory.T.expansion_product_invariant_inner_vertex_level`, `GlobalTheory.T.unfoldingExpansion_productFunction_fixed_by_Kplus`, `GlobalTheory.T.expansionTensorSum_invariant_gridRowLevel`, `GlobalTheory.T.productFunction_totalTensor_invariant_lastArrows`).
- res:P6.S7.R21.L17 added: product identity `(PI_0)` at the first row vertex $V_{0,m}$ with level character $\chi_t$ (Lean `GlobalTheory.T.twist_first_coefficient_law`, with `SumOKK` discharged by `res:P6.S6.R10c`~(a)).
- (unnumbered) local unfolding recall paragraph before res:P6.S7.R21.L11 added: defines local grids, vertex/top ranks, paths, edge factors, path actions, admissibility, flat tensors, phase, moved tensors and local unfolding terms (Lean `GlobalTheory.SplitFlip.Grid.pathAct`, `GlobalTheory.FunObj.flatTensor`, `GlobalTheory.FunObj.moved`, `GlobalTheory.FunObj.unfTerm`, `GlobalTheory.FunObj.locGrid`, `GlobalTheory.FunObj.GridChoice.term`).
- (unnumbered) product-function notation paragraph before res:P6.S7.R21.L16 added: defines $\mathbf f^{\mathsf d}$, $\mathbf f^{X,k}$ and $\mathrm{Pr}_\tau$ shared by L16, L17 and L5.
- res:P6.S7.R21.L5 changed: proof updated to cite `res:P6.S7.R21.L16` and `res:P6.S7.R21.L17` (printed statement unchanged).
- res:P6.S7.R21.Ledger changed (removed): completely closed and deleted; verified zero references in `P6_S7_d.tex` and in all other non-generated `P*.tex` files.

No printed statement of an existing numbered result was changed.

## STILL OPEN

none

## APPENDIX A REQUESTS

none

## REQUESTS TO OTHER FILES

none (all local unfolding definitions needed for L11--L17 are now explicitly recalled in `P6_S7_d.tex`; the earlier Pass 2 requests to `P6_S6_a` are no longer blocking this file).

## EDITORS' ITEMS

- Review finding F1 (`res:P6.S7.R21.L5`~(a)--(d) unproved): now completely resolved; L5~(a)--(e) are proved in full via L9--L17 with zero remaining Ledger items.
- No other editorial or audit items remain open for `P6_S7_d`.
