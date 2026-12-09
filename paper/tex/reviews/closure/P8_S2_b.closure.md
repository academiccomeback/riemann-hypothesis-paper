# Closure report: P8_S2_b (unit P8.S2.R06)

Ledger remarks before: 1 (res:P8.S2.R06.Ledger, one item). After: 0. The label res:P8.S2.R06.Ledger is kept as a second label of the new proposition res:P8.S2.R06.L4, because P8_S5_c.tex cites it.
Build: `P8_S2_b_close`, OK, 13 pages (8 before), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt; undefined references are labels of other files (res:P8.S2.R04.L9 and res:P8.S2.R05.L2 are new labels of P8_S2_a.tex, not yet in the label index).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P8.S2.R06.Ledger | verification of (N1)-(N3) of R06 (i) for the Levi-label data (l, A, l', A') of the orbital systems, for S = T_gen, T_ng | (4) | written: res:P8.S2.R06.L1 (Levi labels), res:P8.S2.R06.L2 ((N1): column bijections and mass identity), res:P8.S2.R06.L3 (left and right actions), res:P8.S2.R06.L4 ((N1)-(N3) and the norm expansion, also for T_deg); the remark is removed |

## CHANGED OR ADDED RESULTS

- res:P8.S2.R06.L1 (added): Levi labels on the flag-congruent elements K_flat of K: homomorphism, K_2 criterion and chi_L = psi_G(iota), chi_N multiplicative; column differences and N_Lambda-conjugates; base-column elements of carrier representatives lie in K_flat.
- res:P8.S2.R06.L2 (added): condition (N1) (column bijection A(Lambda) x Cl_u(Lambda) x U -> G and w_u(Lambda) = 1/|A(Lambda)|).
- res:P8.S2.R06.L3 (added): independence of labels and amplitudes from representatives; the left and right actions on terms (labels, amplitudes, stability of the four parts).
- res:P8.S2.R06.L4 (added; second label res:P8.S2.R06.Ledger): (N1)-(N3) hold for T_gen, T_ng, T_deg under the hypotheses of res:P8.S2.R04; these sets have the norm expansion. Stronger form of `normExpSatTied_holds` (explained in rem:P8.S2.R06.L4.form).

No existing printed statement was changed.

## STILL OPEN

None in this file. (Inputs proved in other files and cited: res:P14.S2.R23.L5, whose Step 2 is ledgered in P14_S2_g; Steps 1-3 of the proof of res:P8.S6.R05.L8, whose Step 3 (iii) is a sketch with Lean pointers.)

## APPENDIX A REQUESTS

None.

## REQUESTS TO OTHER FILES

- P8_S5_c.tex, proof of res:P8.S5.R06.L6 (ii): replace "the verification of these conditions for the orbital systems of the main line is the subject of \cref{res:P8.S2.R06.Ledger}, where it belongs" by a citation of res:P8.S2.R06.L4 (which proves (N1)-(N3) and the norm expansions for the generic and non-generic sets under the hypotheses of res:P8.S2.R04). The old label still resolves to the same proposition.
- P8_S6_a.tex, res:P8.S6.R05.L2 and rem:P8.S6.R05.ledger item (1): (N1), (N2) and the two actions for T_deg are now res:P8.S2.R06.L2, res:P8.S2.R06.L1 and res:P8.S2.R06.L3; res:P8.S2.R06.L4 states the norm expansion for T_deg as well (under the hypotheses of res:P8.S2.R04, which the concentration tie provides). The proof of P8.S6.R05.L2 can cite it.
- P8_S6_b.tex, (S2) in res:P8.S6.R06 (b): can cite res:P8.S2.R06.L4 directly.

## EDITORS' ITEMS

- Evidence, Disagreement 1 and REVIEW RESPONSES 1 ("the identity needs an owner unit"; "FOR THE EDITORS: P8_S5_c ... L6 (ii) ... needs one, or must stay a Ledger entry"): APPLIED, the verification is res:P8.S2.R06.L4 in this file; request to P8_S5_c above.
- REVIEW RESPONSES 6 ("A.7.3 must carry this statement with a theorem number"): DISMISSED for this file; A.7.3 (d), (e) carry Gelfand-Graev multiplicity one and the cuspidal mirabolic restriction, and theorem numbers belong to Appendix A.
- Disagreement 5 (align notation with P8_S2_a): already applied by the referee (REVIEW RESPONSES 3); nothing left.
