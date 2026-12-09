# Closure report: P6_S9_c (third closing pass, 2026-12-06)

Ledger remarks before: 1 (`res:P6.S9.R07.ledger`, 1 open item: existence of a grid datum $G_0$). After: 0 (the Ledger remark is closed and deleted; no other section file referenced it). Build `P6_S9_c_close3`: OK, 32 pages (was 22; +10 pages), 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character` matches, 9 overfull boxes > 10pt (max 31pt; none in added text); all 76 distinct references resolve in `P6_S9_c.tex` or `label_index.tsv`; all 95 distinct Lean names in lines 330--508 verified in the Lean index.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P6.S9.R07.ledger | Existence of a grid datum $G_0$ with constants $(1,C_F,b)$ over the real datum $\mathcal R_y$ (places datum, grid characters, vertex datum, and assembly under the Hida conditions) | (4) | WRITTEN in full as `res:P6.S9.R07.L6` (places datum), `res:P6.S9.R07.L7` (grid characters), `res:P6.S9.R07.L8` (vertex datum), and `res:P6.S9.R07.L9` (grid datum iff & existence under Hida conditions); Step 5 (5.3) and Assembly of `res:P6.S9.R07` updated to invoke `res:P6.S9.R07.L9` (b); remark `res:P6.S9.R07.ledger` removed |

## CHANGED OR ADDED RESULTS

- res:P6.S9.R07.L6 -- added: existence of a places datum $\mathcal P=(v_0,w)$ with $v_0\notin S_1$ over a level-character datum satisfying the level conditions at $\mu_0$ (`GlobalTheory.RowEx.GridExPf.exists_places_of_cls`).
- res:P6.S9.R07.L7 -- added: existence of the grid characters $\chi_1,\dots,\chi_m$ with prescribed infinity types $2c_{l-1}$ and ramification conditions (G1) for any places datum with $v_0\notin S_1$ and any real gap constant $c_{\rm g}$ (`GlobalTheory.GridChars.nonempty_chars`).
- res:P6.S9.R07.L8 -- added: existence of the vertex datum of hermitian spaces with self-dual lattices and orthogonal extension data for any self-dual $\Lambda_{Y,0}$ and non-zero conjugate pair of fractional ideals $(\mathfrak a,\mathfrak a')$ (`GlobalTheory.ChiGridModel.nonempty_vertices`).
- res:P6.S9.R07.L9 -- added: (a) a grid datum exists iff a places datum with $v_0\notin S_1$ exists (`GlobalTheory.ChiGridModel.nonempty_gridData_iff`, `GlobalTheory.ChiGridModel.exists_gridData`); (b) under the Hida conditions and $q_0\notin\mathfrak P$ for all twist places $\mathfrak P\in\mathcal Q_\mu$, a grid datum with any constants $\mathrm{sc}$ (in particular $(1,C_F,b)$) exists (`GlobalTheory.RowEx.twisted_grid_existence_of_identity`).

## STILL OPEN

none

## APPENDIX A REQUESTS

none

## REQUESTS TO OTHER FILES

none

## EDITORS' ITEMS

- Pass-2 residual (`res:P6.S9.R07.ledger`, existence of a grid datum $G_0$ over $\mathcal R_y$ with constants $(1,C_F,b)$): APPLIED and closed via `res:P6.S9.R07.L6` to `res:P6.S9.R07.L9`; Step 5 of `res:P6.S9.R07` is now unconditional (granted the stated hypotheses (I1)--(I5) and the cited results of Parts VI, XIII, XIV).
