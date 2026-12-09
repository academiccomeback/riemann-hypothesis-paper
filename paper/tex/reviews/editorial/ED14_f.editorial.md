# Editorial pass ED14_f (2 Dec 2026)

Files: P14_S4_h, P14_S7_a, P14_S7_b, P14_S8. All four were changed. Each builds with 0 undefined control sequences and 0 multiply defined labels (`--name <key>_ed2`). Every \cref target in the four files exists in some section file. Line ends kept: CRLF for P14_S4_h and P14_S7_b, LF for P14_S7_a and P14_S8.

## APPENDIX A CITATIONS

| file | entry | result |
|---|---|---|
| P14_S4_h | none in list A | nothing to cite |
| P14_S7_a | `res:A.4.16` Hensel's lemma for simple roots | cited at `res:P14.S7.R06`, proof step (eta1). The entry is applied to the complete discrete valuation ring O_p (the valuation ring of the completion of E^+ at p, as defined in the setting before `res:P14.S7.R06.L1`), to g(X) = X^2 - (y0 + conj y0) X + y0 conj y0 in O_p[X], and to a_0 = 0. g(0) lies in the maximal ideal and g'(0) is a unit, so the hypotheses hold. The parenthetical statement of the lemma and the Neukirch reference were dropped because the entry carries them. |
| P14_S7_b | none in list A | nothing to cite |
| P14_S8 | `res:A.12.12` Multiplicity one for cuspidal representations of GL_a | cited at `rem:P14.S8.R03.ledger`, item (2). The Shalika and Piatetski-Shapiro references and the sentence "no entry of Appendix A states it" were replaced by the citation; the theorem is still named. Also cited where multiplicity one is mentioned in (Gal), Step 4 of the proof of `res:P14.S8.R03`. The entry states item (2) exactly: E totally complex, a >= 0, cuspidal representations in the sense of A.7.2, a bijection commuting with GL_a(A_{E,f}), K_infty and the Lie algebra, and the conclusion that the two are equal as spaces. |

## REQUESTS

| file | from | request in a few words | disposition | note |
|---|---|---|---|---|
| P14_S4_h | P8_S6_a (pass 1) | no change needed for the definite rows; labels unchanged | already satisfied | informational |
| P14_S4_h | P14_S2_c (pass 2) | `window_lower` is now proved earlier, in `res:P14.S2.R03.L5` Step 1 | applied | The proof of `res:P14.S4.R03b.L4` (iii) now opens with one sentence pointing to Step 1 of `res:P14.S2.R03.L5`: the same bound, in the notation of scale contexts, from the same formal statement. The detailed argument is kept. |
| P14_S7_a | P3_S4_c (pass 1) | remove the sentence on the Ledger remark of R22c from `rem:P14.S7.R06b.ledger` | already satisfied | the sentence is no longer in the remark |
| P14_S7_a | P6_S10_a (pass 1) | "(B) implies the size rows" is now `res:P6.S10.R08.L1` (b) | already satisfied | the proof of `res:P14.S7.R02a` (a) and `rem:P14.S7.R02a.ledger` already cite (BA) of R08.L1 (b) |
| P14_S7_a | P6_S10_b (pass 1) | Step 8 of R02: cite R16 (d) with (b); the counting clause gives log T_u <= C m L_x; l_d not needed | applied | Step 8 now cites R16 (d) with (b), from (CV) and (F1), and points to `rem:P6S10b-ledger`. A sentence records that the formalization (`slopesMF_of_count_fam`) also passes (Z5), (Z6) and the Step 7 bound. Step 6 had a related error: it cited "R08 (ii) (the counting clause)", but (ii) is the window clause. It now cites R08 (iv) (a), with the pointer `countF_fam`. |
| P14_S7_a | P14_S7_b (pass 1) | condition (b) / (S) holds at every point with x > x_F; say so where (S) is used | already satisfied | stated in `rem:P14.S7.R06b.ledger` with `res:P14.S7.R06c.Ledger` |
| P14_S7_a | P14_S7_b (pass 1) | R01 uses R00a, defined later; order check | not for this file | Moving R00a between files is outside this pass, which keeps the order of results. Convention (2) of P14_S7_a already announces the forward reference. Left for the chief editor. |
| P14_S7_a | P7_S8 (pass 2) | citations of R08 and R08.gc remain valid | already satisfied | informational, no change |
| P14_S7_a | P14_S4_f (pass 2) | R06b can cite O12.D1, O12.L1; drop the ledger remark | already satisfied | The proof of R06b already cites both. The remark is now an ordinary remark (hypotheses at the points of a family), and its label is kept. |
| P14_S7_a | P14_S7_b (pass 2) | condition (b) / (S), carried forward | already satisfied | as the pass 1 item |
| P14_S7_a | P14_S7_b (pass 2) | order of R00a, carried forward | not for this file | as the pass 1 item |
| P14_S7_b | P13_S3_a (pass 1) | in R07d.Ledger, (B2), (B4), (B5) from `res:P13.S3.R06` (a)-(d) | already satisfied | The proof of `res:P14.S7.R07d.L3` (b) applies P13.S3.R06 (a) to (d). R07d.Ledger now only describes the five steps of the wiring proof. |
| P14_S7_b | P14_S7_a (pass 1) | move R00a before R01 | not for this file | units are not moved in this pass; left for the chief editor |
| P14_S7_b | P6_S10_a (pass 2) | R06c (E6): cite `res:P6.S10.R09.L1` instead of "the interface statement of R09" | applied | Checked: R09.L1 gives coordinates for every word, from tied symmetric column forms and trivial level-0 stabilisers, in the family form. |
| P14_S7_b | P13_S3_a (pass 2) | P13.S3.R06 with D1, L1-L3, C1 proves the lifted-form inputs; R06.ledger resolved | already satisfied | This file no longer refers to `res:P13.S3.R06.ledger`. The P16_S15 Ledger-table part of the request belongs to that file. |
| P14_S7_b | P14_S7_a (pass 2) | move R00a before R01, carried forward | not for this file | as above |
| P14_S8 | P14_S4_e (pass 1) | assignments of the unassigned statements of `rem:P14.S8.R03.ledger` | applied | Items (1), (4), (5) and (7) already carried the requested assignments. Item (3), (g,K)-globalisation, said it was "proposed as an addition to A.6.2". It now reads "This is `res:A.6.25` (d), (e)", which is how the list (H2) of `rem:P14.S4.R16.hyps` (P14_S4_e) assigns it. The Lean `GlobalTheory.Published.GKGlobalisation` is AdmissibleClosure and InfinitesimalEquivalence, and both are on the Lean line of A.6.25. |
| P14_S8 | P14_S4_e (pass 2) | same assignments, carried forward | applied | satisfied by the same edit |

## CHANGED RESULTS

none

## LEFT FOR THE CHIEF EDITOR

1. Order of `res:P14.S7.R00a`. It is defined in P14_S7_b but used from `res:P14.S7.R01` on, in P14_S7_a. Three requests ask to move it before R01. Moving a unit across files is outside this pass. The forward reference is announced in Convention (2) of P14_S7_a.
2. Proof of `res:P14.S7.R02`. Step 8 now follows the paper's route: `res:P6.S10.R16` (d) with (b), which obtains the slope bounds through `res:P6.S10.R16.L1` from `res:P6.S10.R12` and `res:P6.S10.R15`. As a result, hypotheses (Z5) and (Z6) of R02 (1) and the bound of Step 7 are used only by the formal route, and Step 8 says so in one sentence. The printed statement of R02 is unchanged and stays faithful to `linkGLOBAL7_items`. A writer may want to add a short remark saying that these hypotheses are carried for the formal statement.
3. Proof of `res:P14.S7.R02a` (a), observation only, not edited. The proof says "(Z5) and (Z6): by `res:P6.S10.R16`, the open lower bound (E4) implies (Z5) and the open upper bound (E5) implies (Z6) (with constants depending on C_n and C_5^flat)". The passage from the open bounds to bounds of the (Z5)/(Z6) shape is the argument of `res:P6.S10.R16.L1`, whose Lean line holds `familySlopeLower_of_open` and `familySlopeMax_of_open`; R16 itself does not state it. That lemma is also written for the constant 4 of R15, not for a general C_5^flat. A writer of P14_S7_a or P6_S10_b should check this pointer.
4. From the brief of `res:A.12.12`: the proof of `res:P10.S8.R11`, Step 2, still cites Shalika directly, and Appendix B can now point to A.12.12. Neither file is in this job.
5. From the P13_S3_a pass 2 request: the P16_S15 Ledger table should mark `res:P13.S3.R06.ledger` as resolved. That file is not in this job.
