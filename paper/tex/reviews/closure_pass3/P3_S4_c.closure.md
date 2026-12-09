# Closure report: P3_S4_c (closing editor, job P3_S4_a+2, 2026-11-30)

Ledger remarks before: 2. After: 0. The label `rem:P3.S4.R22c.ledger` is kept on an ordinary remark (cited from P14_S4_f.tex); the label `rem:P3.S4.R19.ledger` is kept inside Definition R19 at the new definition of a unitary realisation. Build `P3_S4_c_close`: OK, 27 pages, 0 undefined control sequences, 0 multiply defined labels (19 overfull boxes, all `\Lean` lines, unchanged); every `\cref` target is in this file or in `label_index.tsv`.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P3.S4.R22c.ledger | (F1)-(F3) at a word in the Hida setting from "concrete forms at level zero" by the five theorems (about 780 declarations) | (1) | the five statements are res:P14.S7.R06b (i)-(v); the note before the proof and the remark after it cite them, with the correspondence (F1)=(i), (F2)=(ii), (F3)=(v),(iii),(iv); R22c unchanged and fully proved under its hypotheses |
| rem:P3.S4.R22c.ledger | family-level condition (`RealPlaceSecondLayerConditions`, `lvlF_of_ties`) | (1) | belongs to step (D) of res:P14.S4.O12; dropped from this file |
| rem:P3.S4.R22c.ledger | predicates `FormsTwistCompatibilityFamily`, `admS` not unfolded | (1) | they are hypotheses (a), (b) "tied at level zero" of res:P14.S7.R06b; recalled in the remark |
| rem:P3.S4.R19.ledger | predicate `IsHCTypeU` (unitary realisation of U(k) of Harish-Chandra type u) | (1) | defined in R19 from the Lean, with K-types of res:P6.S8.R02.L1 (b) for the constant signature; remark removed |

## CHANGED OR ADDED RESULTS

res:P3.S4.R19 -- changed: dim π_{u,τ} now defined through an explicit definition of a unitary realisation of U(k) of Harish-Chandra type u (finite-dimensional H ≠ 0, continuous unitary representation of U(k), H a K-type of highest weight u − ρ_c).

(res:P3.S4.R22c: statement unchanged; only the explanatory note after its Lean line and the following remark were rewritten.)

## STILL OPEN

None in this file. Note for the editors: the proofs of the five statements of res:P14.S7.R06b, from which (F1)-(F3) follow in the families of Part XIV, are the open item of rem:P14.S7.R06b.ledger (P14_S7_a.tex); Lean entry points `Formalism.MainNotions.freeTT_holds`, `Formalism.MainNotions.slopeLineT_holds`, `Formalism.L2.GlobalTheoryTheory.LemB.second_branch_all_members`, `PI.IntegralAtBasePointLattice.integral_at_t0_lattice`, `Formalism.L2.GlobalTheoryTheory.UnramifiedTrace.hecke_ramified_zero_all` (about 780 dominated declarations).

## APPENDIX A REQUESTS

None.

## REQUESTS TO OTHER FILES

- P14_S4_f.tex, `res:P14.S4.O12.ledger`: "This is the open item of rem:P3.S4.R22c.ledger" should cite `res:P14.S7.R06b` and `rem:P14.S7.R06b.ledger` instead; rem:P3.S4.R22c.ledger is no longer a Ledger remark (it now records the correspondence (F1)-(F3) = res:P14.S7.R06b (i), (ii), (v), (iii), (iv)).
- P14_S7_a.tex, `rem:P14.S7.R06b.ledger`: the sentence "The same five theorems are the subject of the Ledger remark of res:P3.S4.R22c" should be removed (that remark is now an ordinary remark pointing to res:P14.S7.R06b).
- P16 (Appendix D): rows of `rem:P3.S4.R22c.ledger` and `rem:P3.S4.R19.ledger` to be removed.

## EDITORS' ITEMS

- Review F7, "Editors: unify chunk b" (X'' versus X_flatflat): applied; chunk b already writes X_flatflat, so the parenthesis of the conventions paragraph saying that R16, R17 write X''=a/w'' was wrong and now reads "as in R16 and R17".
- "Notation added locally (to be confirmed by the editors)" (V_0(u), V(N_u), Ξ_u(w,v), Υ, C_orb, c_seg): dismissed; the printed notation agrees with R01d, R14, R21a and with chunk b, and no clash remains.
