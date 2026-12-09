# Closure report (third closing pass, 6 Dec 2026): P6_S6_g (units P6.S6.R43e, P6.S6.R43f, P6.S6.R43g, P6.S6.R44)

Build `P6_S6_g_close3`: OK, 54 pages (40 before this pass, +14 pages), 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character` warnings in `main.log`, 0 new overfull boxes > 10pt (17 pre-existing, max 65pt unchanged). Every `\cref` target is in `P6_S6_g.tex` or in `label_index.tsv` (and both equation labels `eq:P14.S2.R23.Jeqv`, `eq:P6S6R42-pin` verified in `P14_S2_g.tex`, `P6_S6_e.tex`). Ledger remarks: 1 before, 0 after. Previous pass reports are in `reviews/closure_pass1/P6_S6_g.closure.md` and `reviews/closure_pass2/P6_S6_g.closure.md`.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P6.S6.R44.ledger | (a) bottom hypotheses (`GlobalTheory.MiTop.BottomHypotheses`), level hypothesis (`GlobalTheory.MiS.LevelHypothesis`), and auxiliary period predicates named, not defined | (4) | unfolded field-by-field into Definition `res:P6.S6.R44.L1` (citing existing Parts XIII--XIV definitions where already written); `res:P6.S6.R44` updated to cite `res:P6.S6.R44.L1~(a), (b)` |
| rem:P6.S6.R44.ledger | (b) Steps 2--4 of the proof of `res:P6.S6.R44` (descent into `EE^{(1)}`, central shift and twist, model/level matching, conjugate intertwiners and translated row evaluations, pairing-form condition, central isometry of column forms, dictionary column scalar forms, bottom relation, anchor pairs, anchor relation, column coordinates and norms) | (4) | reconstructed in full as eleven numbered lemmas `res:P6.S6.R44.L2` through `res:P6.S6.R44.L12` (each matching its first Lean root) and assembled in the completed proof of `res:P6.S6.R44`; `rem:P6.S6.R43g.ledger` updated to cite `res:P6.S6.R44.L9`; `rem:P6.S6.R44.ledger` retitled "Sources of \cref{res:P6.S6.R44}" (no longer a Ledger) |

## CHANGED OR ADDED RESULTS

- res:P6.S6.R44.L1 -- added: full definition of the bottom hypotheses `(B1)--(B7)`, the level hypothesis `(L1)--(L3)`, and the auxiliary period predicates (column-coordinate condition, column forms, pairings, shift operators, pairing-form condition, bottom relation) (`GlobalTheory.MiTop.BottomHypotheses`, `GlobalTheory.MiS.LevelHypothesis`, `GlobalTheory.MiS.HypothesisAtPackage`, `FormsAtZero.lean`).
- res:P6.S6.R44.L2 -- added: descent of face evaluations into `\mathrm{EE}^{(1)}` under the bottom and level hypotheses (`GlobalTheory.MiTop.descent_eV_mem_level_alt`).
- res:P6.S6.R44.L3 -- added: existence of a central shift operator on `H_E` for finite-adelic central `z` (`GlobalTheory.MiTop.exists_isShift_of_center_alt`).
- res:P6.S6.R44.L4 -- added: models clause, standard additive character of sign `-1`, level matching at `z\varpi_S`, non-vanishing of `\chi_0` on `J_0`, and `\mathcal E_{\mathrm{sh}}\subseteq\mathcal R_0` from the bottom hypotheses (`GlobalTheory.MiTop.botHyp_match_alt`).
- res:P6.S6.R44.L5 -- added: existence of conjugate discrete-series intertwiners and conjugate-linear bijectivity of translated row evaluations onto `HH_{\mathsf X}` at a level-matching finite element (`GlobalTheory.Core.Mi.evalAll_rows`, `GlobalTheory.Core.Mi.exists_conjVec`).
- res:P6.S6.R44.L6 -- added: the pairing-form condition at a conjugate-intertwined family (`GlobalTheory.MiTop.PairingL2.pairForm_alt`).
- res:P6.S6.R44.L7 -- added: central isometry of column forms for a pinned bottom datum (`GlobalTheory.MiTop.exists_linear_isometry_colForm_rTrans_of_pin`).
- res:P6.S6.R44.L8 -- added: dictionary column scalar forms equal Bessel column forms with spanning Riesz vectors (`GlobalTheory.Core.Mi.colDict_rd_eq_colForm`).
- res:P6.S6.R44.L9 -- added: the bottom relation at `(z, \mathsf d)` derived from `res:P6.S6.R43g`, `L7` and `L8` (`GlobalTheory.MiTop.botRel_of_pin_of_mem_center`).
- res:P6.S6.R44.L10 -- added: existence of column forms, pairings, and non-zero anchor pairs under the bottom hypotheses and `PuNZ` (`GlobalTheory.MiTop.anchor_pairs_alt`).
- res:P6.S6.R44.L11 -- added: the anchor relation at a word from the bottom relation, anchor pairs, and the joint relation of `res:P6.S6.R43` (`GlobalTheory.MiTop.AtReal.anchor_word_alt`).
- res:P6.S6.R44.L12 -- added: column-coordinate condition with scaling factor `r'_u = 1` for every real package (`GlobalTheory.MiTop.colCrd_of_real_pack`).
- res:P6.S6.R44 -- changed: hypothesis parenthetical updated from `(recorded in \cref{res:P6.S6.R42.L1}~(h), (W1); see \cref{rem:P6.S6.R44.ledger})` to `(defined in \cref{res:P6.S6.R44.L1}~(a),~(b))`; proof Steps 1--4 completed without open items via `res:P6.S6.R44.L2`--`L12`.

## STILL OPEN

none

## APPENDIX A REQUESTS

none

## REQUESTS TO OTHER FILES

- `P16_S15.tex` (generated table of open items): remove the row for `rem:P6.S6.R44.ledger`; the remark is retitled "Sources of \cref{res:P6.S6.R44}" and is no longer a Ledger (`P6_S6_g.tex` now has 0 open Ledger remarks).
- `P6_S6_e.tex`, `res:P6.S6.R42.L1`~(h) / `res:P6.S6.R42.Ledger`: the bottom hypotheses `(B1)--(B7)` and the level hypothesis `(L1)--(L3)` are now defined in ordinary mathematics in `res:P6.S6.R44.L1`~(a),~(b) of `P6_S6_g.tex` and can be cited from there when updating `P6_S6_e.tex`.

## EDITORS' ITEMS

none
