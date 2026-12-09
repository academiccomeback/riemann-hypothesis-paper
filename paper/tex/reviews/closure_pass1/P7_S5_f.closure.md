# Closure report: P7_S5_f (unit P7.S5.R20)

File: `paper/tex/sections/P7_S5_f.tex`. Build `P7_S5_f_close`: OK, 17 pages (8 before), 0 undefined control sequences, 0 overfull boxes > 10pt, 0 multiply defined labels; all `\cref` targets are in the file or in `reviews/label_index.tsv`. Ledger remarks: 2 before, 1 after.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P7.S5.R20.L2.ledger | (J1) b_theta <= (5/4) b' | 4 | written: new lemma res:P7.S5.R20.L4 (J1), from (Q5), (Q3) of res:P3.S4.R04a; eta <= b'/x added there from (Q12) |
| res:P7.S5.R20.L2.ledger | (J2) bounds for the first k rows | 4 | written: L4 (J0), (J2), from the row formula res:P3.S4.R06 (E1), (S18), (Q5) |
| res:P7.S5.R20.L2.ledger | (J3) block rows between 0 and eta | 4 | written: L4 (J3), from (E1), the Harish-Chandra conditions and (S18) |
| res:P7.S5.R20.L2.ledger | (J4) first and k-th row at a top place | 4 | written: L4 (J4), from (E1), (S3), (S17), (Q12) |
| res:P7.S5.R20.L2.ledger | (J5) rows at most 10xb | 4 | written in another form: L4 (J5) (rows at most the first row, bounds for the first row); the bound 10xb is now derived in the proof of L2, clause (Sh5) |
| res:P7.S5.R20.L2.ledger | (J6) cap bound; fill = w | 4 / 1 | bound written: L4 (J6); fill = w cited: res:P3.S4.R06 (G)(i) with res:P3.S4.R09 (F10) |
| res:P7.S5.R20.L2.ledger | (J7) a_theta - 2 c_G <= nu[0] - nu[1] | 4 | written: L4 (J7) |
| res:P7.S5.R20.L1.ledger | (5) inert integrality (Int) | 4, residue 5 | statement printed (res:P7.S5.R20.D1 (a)-(c)); reduction written and proved (new lemma res:P7.S5.R20.L5: weak approximation, pull-back, unfolding of the intertwining operators, blocks, four copies, four squares); four inputs (I-a) to (I-d) remain in the Ledger |
| res:P7.S5.R20.L1.ledger | (4) curve dictionary (CD) | 5 | statement printed (res:P7.S5.R20.D1 (d)); structure of the formalized proof recorded in the proof of L1; proof remains in the Ledger |

Inside L5: weak approximation for unitary groups is kind 2 (res:A.4.4 (b); the formalization proves it from scratch), four facts (R1) to (R4) are kind 3 (pointers).

## CHANGED OR ADDED RESULTS

- res:P7.S5.R20.D1 added: definition of integral models, sigma factors, log-integral series, conjugations and local orthonormal frames, the statement (Int) and the curve dictionary (CD) with clauses (D1) to (D5).
- res:P7.S5.R20.L5 added: (I-a) to (I-d) imply (Int) (composite of the Lean reductions `intInert_of` and `thFourInt_of` with the proved hypotheses discharged).
- res:P7.S5.R20.L4 added: rows of the diagrams at the points of families, (J0) to (J7).
- res:P7.S5.R20.L1 changed: items (4) and (5) now name the printed statements (CD) and (Int) of res:P7.S5.R20.D1 instead of a Ledger remark of P7_S2 and the description in res:P7.S5.R11.P1; no change of content.

Unchanged statements: res:P7.S5.R20.L2, res:P7.S5.R20.L3, res:P7.S5.R20. Proofs changed: L1 (items (4), (5)), L2 (reference sentence and clause (Sh5)), the theorem (first sentence). Removed: the remark res:P7.S5.R20.L2.ledger (no other file cites it).

## STILL OPEN

- res:P7.S5.R20.L1.ledger, item (5): the four inputs of res:P7.S5.R20.L5.
  - (I-a) one-copy log-integrality along a local orthonormal frame. Entry: `Formalism.L2.KerInert.oneCopyLoc_of_isom` (262 declarations of its own), with `Formalism.L2.KerInert.isomONB_ofLB` (63) and `Formalism.L2.KerInert.local_orthonormal_basis` (45); through `scale_integrality`, `scale_lattice_bound` it rests on the fourfold integrality in formal coordinates (the theory behind res:P7.S5.R05.L14 and the items (i) to (iv) of the Ledger of res:P7.S5.R11).
  - (I-b) invariance under change of the local orthonormal frame, and of the orthonormal basis. Entry: `Formalism.L2.KerInert.locInv_of`, `Formalism.L2.KerInert.basisInv_of_loc`, both from `Formalism.L2.KerInert.unit_substitution_local` (192 declarations).
  - (I-c) algebraicity and entireness of prime-to-p torsion translates. Entry: `Formalism.L2.KerInert.AlgP.algebraic_fact_kernels`, `Formalism.L2.KerInert.AlgP.zero_value_algebraic`, from `Formalism.L2.KerInert.AlgP.kernel_torsion_translates_algebraic` (70 declarations).
  - (I-d) unitary covariance of the basic family. Entry: `Formalism.L2.PairingIndexBounds.Eq.SqG.eulerProduct_eq_of_curve_ideal` (namespace of about 1400 declarations).
- res:P7.S5.R20.L1.ledger, item (4): the proof of the curve dictionary (CD). Entry: `GlobalTheory.CurveDictionary.curveDict_of_cm` (110 declarations of its own) = `curveDict_of_inputs` (255 lines, read) applied to eight theorems `GlobalTheory.T.*` (2 to 28 declarations each), with `Formalism.L2.Th1.D.nrDense`, `denseOK`, `normUnits` for the norm relation, `GlobalTheory.CurveDictionary.s2_in_unramified_closure` (45 lines) and `GlobalTheory.CurveDictionary.dict_core` (104 lines).

## APPENDIX A REQUESTS

1. Lagrange's four-square theorem. Statement in the form used: every integer n >= 0 is a sum a^2 + b^2 + c^2 + d^2 of four squares of integers. Reference: G. H. Hardy and E. M. Wright, An Introduction to the Theory of Numbers, Chapter XX (the four-square theorem). Used in res:P7.S5.R20.L5, Step 7 (Lean: Mathlib `Nat.sum_four_squares`, called in `Formalism.L2.KerInert.MMOnb.globONB_of`). The reference is given in the sentence of use.
2. Local uniqueness of unimodular hermitian lattices at unramified places. Statement in the form used (Lean `PI.UnimodGenus`): let E be a number field with an involution such that E is totally complex, every complex embedding carries the involution to complex conjugation, and for every maximal ideal P of O_E there is theta in O_E with theta minus its conjugate not in P; let n >= 0 and let N in E^n be a finitely generated O_E-submodule spanning E^n which is unimodular for the standard hermitian form sum of conj(x_i) y_i; then for every maximal ideal P there is an isometry g of the standard form with g(O_E^n) and N having the same localisation at P. Reference: R. Jacobowitz, Hermitian forms over local fields, American Journal of Mathematics 84 (1962). The formalization proves it from scratch (`unimodular_genus_unique`, 29 declarations of its own); the paper uses the same fact inside the proof of res:P5.S3.R13. Used in res:P7.S5.R20.L5, Step 2. An entry is optional: the text cites the proof of res:P5.S3.R13 and the Lean declaration.

## REQUESTS TO OTHER FILES

- P7_S2 (res:P7.S2.R10 and its Ledger): the curve dictionary is now stated in ordinary mathematics in res:P7.S5.R20.D1 (d). If P7_S2 states or proves it as part (c) of res:P7.S2.R10, the two statements should be merged (one definition, cited by the other file), and item (4) of res:P7.S5.R20.L1 with its Ledger entry should then cite that result.
- P7_S5_c (res:P7.S5.R11.P1 and its Ledger, last item): hypothesis (c), the statement (Int), is "described, not defined" there; it is now defined in res:P7.S5.R20.D1 (a)-(c), and reduced in res:P7.S5.R20.L5 to four statements. If P7_S5_c proves (Int) or some of (I-a) to (I-d), item (5) of res:P7.S5.R20.L1 should cite it and the Ledger entry should be shortened. res:P7.S5.R11.P1 (b) and res:P7.S5.R13 (CM-c) cite a part (c) of res:P7.S2.R10 that the printed res:P7.S2.R10 does not have (note of the referee, still true at the time of this edit).
- P7_S5_e (res:P7.S5.R19 (b)): the statement would be easier to apply if it named the bundle property that certifies its row (note of the referee; the proof of res:P7.S5.R20 (ii) works with the statement as printed).
- P6_S2 (res:P6.S2.R03.rem): the unitary covariance (I-d) of the basic family, and the two companion relations (Lean `Formalism.MainNotions.TaylorLogMetric.eq22`), are not stated anywhere in the paper; their natural place is next to the definition of the basic family.

## EDITORS' ITEMS

- "FORWARD REFERENCES (for the editors)" (evidence file): dismissed. The Part XIV definitions used in parts (ii), (iii) exist now and are cited by label; whether (ii), (iii) should move to P14.S4 is not a matter of this file.
- "Dependence on statements of other units (to be checked when those are final)" (evidence file): applied as a check; the cited statements were compared with the printed ones (res:P7.S5.R13.D1, res:P7.S5.R19.D3, res:P7.S2.R10, res:P7.S5.R11.P1); no change needed.
- Referee note on res:P7.S5.R19.D3 (delta^12 = Delta(c)): already corrected in P7_S5_e; nothing to do here.
- References to Ledger remarks of other files (res:P7.S2.R10.ledger, res:P7.S5.R11.LG): applied; removed from this file, because those remarks may be deleted by their closing editors.
- Page guide: 9 pages added (guide: about 8), of which about 2 are the three new Lean lines and the Ledger.
