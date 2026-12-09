# Closure report: P8_S5_h (unit P8.S5.R26, Theorem S off the diagonal)

Closing editor, job P8_S5_h+1, 2026-11-30. Build: `P8_S5_h_close` OK, 12 pages, 0 undefined control sequences.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P8.S5.R26.ledger | (1) neatness of the levels K''_w (concrete tie; Step 1 of the proof of res:P8.S5.R26, (a) of the proof of res:P8.S5.R26.C1) | (1) written elsewhere | cited res:P14.S2.R23.L5 at both places of use, with the source of its hypothesis (K) (clause (1) of res:P14.S4.D01b, part of the completion Y); item dropped |
| rem:P8.S5.R26.ledger | (2) frame condition (TF) from the exact rank formulas (family form) | (5) still open | kept as item (1); rewritten with the route of the formalization (critical level, two-sided level formula (A), lower bound (D), contradiction step) and the exact unreconstructed parts (A), (D), with sizes |
| rem:P8.S5.R26.ledger | (3) size conditions (Z1)-(Z8) at the selected points | (5) still open | kept as item (2); sizes added |
| rem:P8.S5.R26.ledger | (4) ratio bounds (d) with A = 3 exp(7/4) | (5) still open | kept as item (3); route stated (critical-level ratio at most e^{3/4}, then (A) of item (1)); sizes added |

## CHANGED OR ADDED RESULTS

None. No printed statement of a numbered result was changed and no result was added (only proofs and the Ledger remark were edited).

## STILL OPEN

- rem:P8.S5.R26.ledger, item (1): the frame condition (TF) at the points of a family from the exact rank formulas and the standing hypotheses (s_l >= 40). Unreconstructed: (A) the two-sided level formula D*/d_w = E_w prod_tau (T_crit(w,tau)/T_w)^k with |log E_w| <= f 2^{3-k} (Lean `Formalism.MainNotions.BridgeLemma.degree_ratio_product_formula` through `Formalism.FourierDecayAlt.P.massRatioFormula`, dom 22, and `P.exponent_sizes`), and (D) the lower bound for the critical level (`Formalism.MainNotions.BridgeLemma.critical_level_lower_bound` through `Formalism.FourierDecayAlt.P.critical_threshold_lower_bound`, dom 24, a Vandermonde analysis in a file of about 1000 lines). Entry point `Formalism.L2.SG.Pf.SzHypFam.tFrame_of_ranks`, cone about 3000 declarations (shared infrastructure included). The contradiction step (`TFrame_of_sizes`) was read and is described in the remark. Used only in res:P8.S5.R26.C1.
- rem:P8.S5.R26.ledger, item (2): the size conditions SZ(C_A,3,C_Gamma,5,1/2,3,C_n,k_0) at the selected points. Entry points `Formalism.L2.SG.Pf.SzHypOf.sizesRowS_of` (cone 1465), `Formalism.L2.SG.Pf.SzHypOf.sizesAt_of` (cone 1078), `Formalism.L2.SG.Pf.SzHypFam.hRw_of_ranks` (cone 2760), `Formalism.L2.SG.Pf.ThresholdLevels.thrRow_holds` (cone 911). Used only in res:P8.S5.R26.C1.
- rem:P8.S5.R26.ledger, item (3): the ratio bounds T_u/T_u' <= A and Vand(u(u',tau)) <= A^k Vand(u(u,tau)). Entry point `Formalism.L2.SG.Pf.SzHypFam.sizes3b_of_ranks` (cone 2969, shared with item (1)), through `BridgeLemma.family_critical_level_ratio` (`P.critical_threshold_words`) and `BridgeLemma.family_level_ratio_bound`. Used only in res:P8.S5.R26.C1.

The pointwise theorem res:P8.S5.R26 (and its lemmas L1, L2) no longer depends on any Ledger item of this file.

## APPENDIX A REQUESTS

None.

## REQUESTS TO OTHER FILES

- P8_S6_d.tex (line 94, proof of the unit there): it cites "item (2) of \cref{rem:P8.S5.R26.ledger}" for the frame condition from the rank formulas. After this closure the frame condition is item (1) of that remark (the old item (1), neatness, is resolved by res:P14.S2.R23.L5). Please change "item (2)" to "item (1)" (the entry point `tFrame_of_ranks` named there is unchanged).
- P14_S2_g.tex, res:P14.S2.R23.L5: this file now relies on that lemma for the neatness of the levels; its Step 2 (neatness of K_2 at the level primes, Lean `Formalism.L2.SG.PoincareInHH.Cut.gamUnipKu_holds`, dom 74) is still recorded in rem:P14.S2.R23.ledger, item (2). Closing that step closes the neatness used in Parts VIII and XIV.
- P8_S2_a.tex, rem:P8.S2.R04.ledger, item (1) (neatness): the same fact is res:P14.S2.R23.L5; it can be cited there in the same way (hypothesis (K) = the level conditions of the reduction data).

## EDITORS' ITEMS

None found: the evidence file has no line addressed to the editors; the referee report (P8_S5_h.review.md) lists no unrepaired finding; audit_P8_f lists no proof repair for P8.S5.R26.
