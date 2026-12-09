# Closure report: P8_S5_e (unit P8.S5.R11) — Pass 2

Closing editor, Pass 2, job `P8_S5_c+2`, 2026-12-01. Ledger remarks before: 1 (`res:P8.S5.R11.Ledger`, items (1) to (6)). Ledger remarks after: 0 (`res:P8.S5.R11.Ledger` removed).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| `res:P8.S5.R11.Ledger` | (1) local non-generic bound (`L4`) | (4) real argument | Written as new Lemma `res:P8.S5.R11.L15` before `L4` (coordinate reduction, trivial bounds, defect decomposition, second-type symmetric-kernel cancellation, good places); `L4` cites `L15`. Dropped. |
| `res:P8.S5.R11.Ledger` | (2) local families at a point (`L7`: (M), (H), (E), (O), (W), (P), $\mathsf q_p\le H_p$) | (4) real argument | Written as new Lemma `res:P8.S5.R11.L14` before `L7` (full proof of $\mathsf q_F\le H_P$ via `residue_le_height_nonprime`, and proofs/derivations of (M)--(P)); `L7` cites `L14`. Dropped. |
| `res:P8.S5.R11.Ledger` | (3) points and normal classes (`L6 (ii)-(iv)`) | (4) real argument | Written as new Lemma `res:P8.S5.R11.L11` before `L6` (`atSomeAll_holds`, `stepNormOne_of`, `stepPoints_of`, `NmlInv_holds`); `L6` cites `L11`. Dropped. |
| `res:P8.S5.R11.Ledger` | (4) factorisation through the point; pinned measures (`L8 (i), (ii)`) | (4) real argument | Written as new Lemma `res:P8.S5.R11.L12` before `L8` (`stepPinExists_of_place`, `pinHaarEx_of_place`, `formRelC_of`, `formNGC_of_rel`, valid for all $u,u'$ including $u=u'$); `L8` cites `L12`. Dropped. |
| `res:P8.S5.R11.Ledger` | (5) pinned Theorem B (`L8 (iv)`) | (4) real argument | Written as new Lemma `res:P8.S5.R11.L13` before `L8` (`analytic_pinnedTheoremB_uniform`, `stepThmBPinnedC_ofN`, `ties_coreN`, `rowDataUnifN_of_6`, `ampUnif_holds`, `uniform_restriction_bound`, `res:P8.S5.R14`); `L8 (iv)` cites `L13`. Dropped. |
| `res:P8.S5.R11.Ledger` | (6) frame volumes of the mass datum; admissibility for $u=u'$ (`L9`) | (4) real argument | Written as new Lemma `res:P8.S5.R11.L10` before `L9` (`prodConv_holds_gen`, `frameVolAt_of_prodConv`, `lemmaMSStd_holds`, `massDataValid_bk_of`, `choice_massData`); `L9` cites `L10`. Dropped. |

## CHANGED OR ADDED RESULTS

- `res:P8.S5.R11.L10` — added — admissibility and frame volumes of the mass datum for arbitrary word pairs including $u=u'$.
- `res:P8.S5.R11.L11` — added — existence of points, integrality of block-end minors, $\mathrm{NG},\mathrm{ND}\ge1$, and injective normal invariants with norm bounds.
- `res:P8.S5.R11.L12` — added — existence of pinned measures and factorisation of non-generic orbital integrals through the point for all $u,u'$.
- `res:P8.S5.R11.L13` — added — pinned Theorem B assembly from `res:P8.S5.R14` and uniform amplitude/restriction bounds.
- `res:P8.S5.R11.L14` — added — residue comparison $\mathsf q_F\le H_P$ at places not prime to the level and properties (M), (H), (E), (O), (W), (P) of tied local families.
- `res:P8.S5.R11.L15` — added — coordinate reduction, trivial height-mass bounds, defect decomposition, second-type character-sum cancellation, and good-place equality for the local non-generic bound.
- `res:P8.S5.R11.L4`, `res:P8.S5.R11.L6`, `res:P8.S5.R11.L7`, `res:P8.S5.R11.L8`, `res:P8.S5.R11.L9` — proofs updated to use `L10`--`L15` and remove Ledger citations; statements unchanged.

## STILL OPEN

None.

## APPENDIX A REQUESTS

None.

## REQUESTS TO OTHER FILES

Carried forward / updated from Pass 1:
- `P8_S6_b.tex` (generic row): its Ledger shares components with items (2), (4), (5) now proved in `res:P8.S5.R11.L12, res:P8.S5.R11.L13, res:P8.S5.R11.L14` and may cite them.
- `P16_S15.tex` (Appendix D): remove the obsolete row citing `res:P8.S5.R11.Ledger`.
- `reviews/label_index.tsv` (editors): add the new labels `res:P8.S5.R11.L10` to `res:P8.S5.R11.L15` (all `lemma`, `P8_S5_e`).
- Blueprint (`results_part8.jsonl`), for the blueprint editors: move `P8.S5.R14` before `P8.S5.R11`; make `Formalism.L2.SG.RowsPos.RowNGP` the first Lean root of `P8.S5.R11`.

## EDITORS' ITEMS

- Status sentence in the plan paragraph (`P8_S5_e.tex`): updated to reflect that the concrete part is now proved via `L10`--`L15` and `res:P8.S5.R11.Ledger` is removed.
- Request to `P8_S5_c` (`u != u'` in `R06.L4, L5`): resolved jointly in `P8_S5_c` (proofs note $u\ne u'$ is unused) and here via `res:P8.S5.R11.L10`.
