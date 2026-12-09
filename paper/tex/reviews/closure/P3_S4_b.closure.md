# Closure report: P3_S4_b (Pass 2 closing editor, job P3_S4_a+2)

Ledger remarks before Pass 2: 1 (`res:P3.S4.R08a.ledger`, two remaining records of (A8) and (A9)(a)). After Pass 2: 0 (label `res:P3.S4.R08a.ledger` retained on ordinary remark `[Completeness of the compatibility bundle]` because other sections cite it). Build `P3_S4_b_close`: OK, 27 pages (+1 page over Pass 1), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 6pt); all 202 `\cref` targets resolve locally or in `label_index.tsv`.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P3.S4.R08a.ledger | (A8) level data `LevelData` (`ColLevel`) beyond stage 0 and level conditions `PiGLevel`, `PiTLevel` | (3) | unfolded completely (`DataLevelD.lean:6-9`, `DataLevel.lean:94-183`, `DataErr.lean:41-54`: lattice `L_\flat`, local subgroups `\mathcal U_v` at split `g_i` and level primes `T`, `\Gamma_{0,c}(u)`, `\pi_{g_i}`/`\pi_u` conditions) |
| res:P3.S4.R08a.ledger | (A9)(a) theta record `ThetaX` and tower tie `ThetaX.TieIo` | (3) | unfolded completely (`DataTheta.lean:569-746`, `DataTheta.lean:743`: `\mathcal A(V)`, `\mathcal A_{\rm cusp}(V)`, `\mathrm{Bper}` with `V_1,V_2`, `\mathrm{dn}^Y_{\mu,j}` tie `TieIo`); remark `res:P3.S4.R08a.ledger` converted to ordinary `[Completeness of the compatibility bundle]` remark |

## CHANGED OR ADDED RESULTS

- `res:P3.S4.R08a` (definition, changed): `(A8)` now states the complete level data `ColLevel` and both level conditions `PiGLevel`, `PiTLevel`; `(A9)(a)` states the complete theta record `ThetaX` and its tie `ThetaX.TieIo` with the tower maps. Added `ColLevel`, `PiGLevel`, `PiTLevel`, `iwU`, `levelVL`, `stabFun`, `ThetaX.TieIo`, `ThetaX.petY`, `ThetaX.dnY`, `ThetaX.carY`, `TH.SPar` to the `\Lean` line, and added `\sloppy` to fix line-wrapping.
- `res:P3.S4.R08a.ledger` (remark, converted): no longer a Ledger remark; retitled `[Completeness of the compatibility bundle]` while keeping its label for cross-references.

## STILL OPEN

None (0 Ledger remarks remaining).

## APPENDIX A REQUESTS

None (carried forward from Pass 1: Dirichlet's theorem on primes in arithmetic progressions is mentioned only parenthetically in `R09a` (b) and not needed by the definition).

## REQUESTS TO OTHER FILES

- `P11_S4_b.tex`, `res:P11.S4.R05.D1` (b) (carried forward from Pass 1): cite `res:P3.S4.R09a` (b) for the avoided places `V_D` and the norm-choice comparison maps `c_{w,j}`.
- `P6_S10_a.tex`, `res:P6.S10.R04` (c) (carried forward from Pass 1): its reference to `res:P3.S4.R08a` (A1)(e) remains exact.
- `P14_S2_i.tex` (`L. 386`), `P16_S15.tex` (`L. 54`), and Appendix D tables: `res:P3.S4.R08a` is now completely unfolded in `P3_S4_b.tex`, and `res:P3.S4.R08a.ledger` is an ordinary completeness remark; Part III now has 0 Ledger remarks, so remove `res:P3.S4.R08a.ledger` from Appendix D's Ledger tables and update status prose accordingly.

## EDITORS' ITEMS

- Carried forward from Pass 1: "move R14, R15 before R08a" dismissed (order of results preserved; explicit forward references in place); "good twist not a numbered unit in P11.S4.R05" already applied via `res:P11.S4.R10.L1` (g).
