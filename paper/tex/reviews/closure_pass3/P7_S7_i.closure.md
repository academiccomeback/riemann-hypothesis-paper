# Closure report: P7_S7_i (units P7.S7.R13d, P7.S7.R13e, P7.S7.R41)

File: `paper/tex/sections/P7_S7_i.tex`. Build `--name P7_S7_i_close`: OK, 23 pages, 0 undefined control sequences, 0 multiply defined labels, 105 undefined references (to labels of other files), 4 overfull boxes > 10pt (max 19pt). Ledger remarks: 2 before (1 + 3 items), 0 after.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P7.S7.R41.L1.ledger | proof of Lemma R41.L1 (LP' under finite base change) | (4) real argument | proof printed (coefficient map on the P7.S7.R40.L4 bases, dual map, transfer of (LP1)-(LP4)); remark kept under the same label, retitled "The formalization's route" |
| res:P7.S7.R41.ledger | (i) LP' under base change | (4) real argument | proved as above |
| res:P7.S7.R41.ledger | (ii) model sandwich p^{e_p(m_G,lambda)} nabla in Delta in nabla | (1) written elsewhere | cited res:P7.S7.R40.L23 in the proof of R41 (b) (h = n = m_G+1, l = ell(lambda); O_G local, p not a unit); note: this label exists in P7_S7_e.tex but was added after label_index.tsv was built |
| res:P7.S7.R41.ledger | (iii) derivation of (HII) from N_1 <= K_CN log x and (Adm1) | (3) routine verification | new Lemma res:P7.S7.R41.L5 with a one-paragraph proof and pointers (`hypIIAt_ev`, `numII_ev`, `windows_at`); remark retitled "On the inputs of the orbit lattice bounds and the sandwich", label kept (cited by P7_S8.tex) |

## CHANGED OR ADDED RESULTS

res:P7.S7.R41.L5 -- added: (HII) of res:P7.S7.R41.L2 holds eventually for a family in which eventually N_1 <= K_CN log x and (Adm1) holds with some constant C_31 > 0 (Lean `Formalism.MainNotions.G.Joints.hypIIAt_fam_of`).

## STILL OPEN

None.

## APPENDIX A REQUESTS

None.

## REQUESTS TO OTHER FILES

- P7_S8.tex, proof of res:P7.S8.R08 (orbit lattice bounds bullet): "(HII) from (P4), \cref{res:P7.S7.R41.ledger}" should cite res:P7.S7.R41.L5 (with (Adm1) eventually, its own ledger item (L6)).
- reviews/label_index.tsv (editors): add res:P7.S7.R40.L20 to L30 (present in P7_S7_e.tex) and res:P7.S7.R41.L5.

## EDITORS' ITEMS

- Evidence, duplication of R13d.L3/L4 (this file) with R13b.L2/L6 (P7_S7_h): dismissed; all labels must be kept in the closing pass, both copies are correct and they are not identical (R13d.L3 uses lo°).
