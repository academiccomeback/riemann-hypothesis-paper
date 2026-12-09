# Closure report: P3_S4_a (Pass 2 closing editor, job P3_S4_a+2)

Ledger remarks before Pass 2: 1 (`res:P3.S4.R01e.ledger`, four remaining records of (X6)). After Pass 2: 0 (label `res:P3.S4.R01e.ledger` retained on ordinary remark `[Completeness of the records]` because other sections cite it). Build `P3_S4_a_close`: OK, 32 pages (+3 pages over Pass 1), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 3pt); all 129 `\cref` targets resolve locally or in `label_index.tsv`.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P3.S4.R01e.ledger | (X6)(ii) automorphic record `Formalism.BasicNotions.NAut` | (3) | unfolded completely (`DataN.lean:510-714`: field embeddings, `\mathrm{LP}_v`, `\mathrm{CG}_a`, `\mathcal A_i`, `\mathrm{wd}_i`/`jumps_i`/`\mathrm{HT}_i`) |
| res:P3.S4.R01e.ledger | (X6)(iii) base-change record `Formalism.BasicNotions.NBC` | (3) | unfolded completely (`DataN.lean:721-750`: `\mathrm{AU}_j`, `\mathrm{Wt}_j`, spherical/infinitesimal data, embeddings `\mathcal A_i\to\mathrm{AU}_{j_i}`) |
| res:P3.S4.R01e.ledger | (X6)(iv) type-record maps `NTypes.bc`, `NTypes.rbar` | (3) | unfolded (`DataN.lean:904-981`: `\mathrm{bc}(\pi)` and residual Galois representations `\bar r(\pi,w)`) |
| res:P3.S4.R01e.ledger | (X6)(v) theta record `Formalism.BasicNotions.NTh` | (3) | unfolded completely (`DataN.lean:1033-1111`: evaluation maps, lattices, harmonic polynomials, `\mathrm{thV}`, `\mathrm{recDet}`/`K_q`, Hecke moves, ur-forms `B^{\sup}`) |
| res:P3.S4.R01e.ledger | (X6)(vi)-(vii) local bridges and ties `LocBridge`, `N.LocTie`, `N.BcTie`, `N.RbarTie` | (3) | unfolded completely (`DataNLoc.lean:574-592`, `DataN.lean:1356-1416`); remark `res:P3.S4.R01e.ledger` converted to ordinary `[Completeness of the records]` remark |

## CHANGED OR ADDED RESULTS

- `res:P3.S4.R01e` (definition, changed): item `(X6)` now unfolds `(ii)` the automorphic record (`NAut`), `(iii)` the base-change record (`NBC`), `(iv)` the type-record components `bc` and `rbar` (`NTypes.bc`, `NTypes.rbar`), `(v)` the theta record (`NTh`), `(vi)` local bridges (`LocBridge`), and `(vii)` the local, base-change, residual, and parameter ties (`N.LocTie`, `N.BcTie`, `N.RbarTie`, `N.IsSSRep`, `N.HasParamW`, `N.IsRepOfSig`), added to the `\Lean` line.
- `res:P3.S4.R01e.ledger` (remark, converted): no longer a Ledger remark; retitled `[Completeness of the records]` while keeping its label for cross-references.

## STILL OPEN

None (0 Ledger remarks remaining).

## APPENDIX A REQUESTS

None.

## REQUESTS TO OTHER FILES

- `P7_S1.tex`, `res:P7.S1.R03` (8) (carried forward from Pass 1): points to `res:P7.S7.R13a.L1` for `M_G`, whereas `M_G` is defined in `P7_S7_i.tex` before `res:P7.S7.R13d.L1`.
- `P11_S1.tex` (`L. 389`), `P14_S2_e.tex` (`L. 10, 329`), `P14_S2_i.tex` (`L. 381`), and `P16_S15.tex` (`L. 53`) / Appendix D tables: `res:P3.S4.R01e` (`(X6)`) is now completely unfolded in `P3_S4_a.tex`, and `res:P3.S4.R01e.ledger` is an ordinary completeness remark. Remove `res:P3.S4.R01e.ledger` (and all other resolved Part III rows) from the Ledger tables and update prose stating that `(X6)` is not unfolded here (Part III now has 0 Ledger remarks).

## EDITORS' ITEMS

- Carried forward from Pass 1: notation proposals (W6) dismissed (blueprint-level; printed text consistent).
