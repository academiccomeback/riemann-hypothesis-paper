# Editorial pass ED8_a (2 Dec 2026)

Files: P8_S2_a, P8_S2_b, P8_S3_a, P8_S4_a, P8_S4_b, P8_S4_c, P8_S4_d, P8_S4_f, P8_S4_g, P8_S5_a.
Changed: P8_S2_a, P8_S3_a, P8_S4_a, P8_S4_g, P8_S5_a (each with an "EDITORIAL, 2 DEC 2026" section in its evidence file). Unchanged: P8_S2_b, P8_S4_b, P8_S4_c, P8_S4_d, P8_S4_f (every request to them was already satisfied or obsolete).
Builds (`--name <key>_ed2`): all OK, 0 undefined control sequences, 0 multiply defined labels (P8_S2_a 30 pp, P8_S3_a 19 pp, P8_S4_a 20 pp, P8_S4_g 31 pp, P8_S5_a 28 pp). Every new \cref target exists in a section file.

## APPENDIX A CITATIONS

| file | entry | status | place |
|---|---|---|---|
| P8_S2_a | res:A.6.16 | cited | proof of res:P8.S2.R05: (a) cocompactness of RO(t) in R; (b) "Diagonal", cocompactness of NO(u) and 0 < mu_{N,u}(FN_u) < infty; (c)(i) unimodularity of R. Raghunathan Ch. II references replaced. |
| P8_S2_a | res:A.6.16 | not cited at res:P8.S2.R05.L1 | The lemma is stated for an abstract closed subgroup R containing a discrete cocompact subgroup; its proof uses that such an R is unimodular. The entry states unimodularity only for U(F (x) R), U unipotent over a number field (the general fact is only in the entry's proof). The Raghunathan reference (Remark 1.9) is kept there. |
| P8_S4_g | res:A.6.15 | cited | (c) with (b): paragraph before res:P8.S4.R31.L1 (integrability of norm(g)^{-b}, b >= A_B = 2pq+1, p = r_S+k, q = r_S+1, after unitary conjugation of U(H) onto U(J_epsilon)); base case of the proof of res:P8.S4.R31.L5 (p = k, q = 1); Step 3 of the proof of (A) of res:P8.S4.R31. Helgason references replaced. |
| P8_S4_g | res:A.6.23 | cited | (a), (b) in Step 3 of the proof of res:P8.S4.R31.L2 (the dichotomy (Z)/(C), in the entry's form for inner products linear in the first variable; Dixmier reference replaced); (a) in Step 3 of the proof of res:P8.S4.R31.L3 (orthogonality for parameters lambda+nu != lambda+nu'). |
| P8_S4_g | res:A.6.26 | cited | (b), j = 1, in the proof of (F2) of res:P8.S4.R31, as the classical form of "the Zuckerman tensor theorems hold above theta_0" (gap >= 2 holds since theta_0 >= 2n); checked against PI.ZuckTensor.TensorDS / GapAtLeast. Not inserted in the statements of (F) and res:P8.S4.R31.L3, where the tensor theorems are a hypothesis. |
| P8_S5_a | res:A.3.11 | cited | Step 4 of the proof of res:P8.S5.R03.L9 (finitely many vectors of given norm in Lambda cap P). |
| P8_S5_a | res:A.3.13 | cited | (b) in the proof of res:P8.S5.R03.L8 (negative orthogonal families on V (x)_{E,tau} C); (c) in Step 4 of the proof of res:P8.S5.R03.L9 (P totally positive definite). |
| P8_S5_a | res:A.4.39 | cited | proof of res:P8.S5.R03.L8, beside res:A.3.13(b) ("equivalently"). Not cited at res:P8.S5.R03.L9: it bounds only the dimension of negative definite subspaces and does not by itself give definiteness of the orthogonal complement (used there; that is res:A.3.13(c)). |
| P8_S5_a | res:A.4.40 | cited | (a) in Step 2 of the proof of res:P8.S5.R03.L2 (Jordan splitting over unramified or split E_v/F_v; Jacobowitz reference replaced). |

Pairs of list A: 8, all cited (with the partial non-citations at res:P8.S2.R05.L1 and res:P8.S5.R03.L9 explained above).

## REQUESTS

| file | from | request in a few words | disposition | note |
|---|---|---|---|---|
| P8_S2_a | P8_S5_c (p1) | add pair-of-flags (P1)-(P3) to (O4) | not for this file | Definition is printed in the statement of res:P8.S5.R06.L12 (P8_S5_c) and not used in P8_S2_a; a move needs a coordinated edit of P8_S5_c (and of the citations in P8_S5_g). Left for the chief editor. |
| P8_S2_a | P8_S5_h (p1) | cite res:P14.S2.R23.L5 for neatness in rem:P8.S2.R04.ledger | already satisfied | The ledger remark no longer exists; the proof of res:P8.S2.R04.L3 cites res:P14.S2.R23.L5 for neatness. |
| P8_S2_a | P8_S6_d (p1) | numbered neatness result to cite directly | not for this file | P8_S2_a states no separate neatness result; P8_S6_d (Step 1 of res:P8.S6.R12) can cite res:P14.S2.R23.L5 directly. |
| P8_S2_a | P8_S5_c (p2) | move pair-of-flags definition into (O4) | not for this file | As the pass-1 item. |
| P8_S2_b | P8_S5_c (p1) | resolve verification of (N1)-(N3) for the main line | already satisfied | Written as res:P8.S2.R06.L4 (alias label res:P8.S2.R06.Ledger), with proof. |
| P8_S2_b | P8_S6_a (p1) | state the action part for T_deg too | already satisfied | res:P8.S2.R06.L4 covers T_gen, T_ng and T_deg (rem:P8.S2.R06.L4.form). |
| P8_S2_b | P8_S6_b (p1) | (S2) rests on the (N1)-(N3) verification | already satisfied | Same proposition. |
| P8_S2_b | P8_S5_c (p2) | (N1)-(N3) for normExpSatTied_holds | already satisfied | Same proposition, whose Lean line starts with Formalism.L2.SG.RowsConc.normExpSatTied_holds. |
| P8_S3_a | P8_S4_f (p1) | write smoothedSumBound (item 13) as a numbered lemma | already satisfied | It is res:P8.S5.R07.L3 (P8_S5_d) and is proved in res:P8.S4.R07.L15; conjunct 13 now cites R07.L3. |
| P8_S3_a | P8_S5_d (p1) | cite R07.L1-L5 in rem:P8.S3.R05.ledger | applied | Conjuncts 10 / 11-12 / 13 / 14-22 / 23 now cite R07.L1 / L2 / L3 / L4 / L5; numbering checked against PB.GlobalCores and the Lean lines of L1-L5. |
| P8_S3_a | P8_S4_f (p2) | P8_S5_d may cite res:P8.S4.R07.L15 | not for this file | Concerns rem:P8.S5.R07.ledger (L2) in P8_S5_d. |
| P8_S4_a | P8_S4_b (p1) | point to the frame theorem res:P8.S4.R21.L19 | applied | Added to the last sentence of the introduction, with \cref{res:P8.S4.R16.L4}. |
| P8_S4_b | P8_S4_c (p1) | cite L19 in res:P8.S4.R16.L4 | already satisfied | The proof of R16.L4 applies res:P8.S4.R21.L19. |
| P8_S4_c | P8_S4_d (p1) | normal_form_actual as a numbered result for R27.L2 Step 1 | obsolete | P8_S4_c has no ledger item for normal_form_actual and does not state it; it proves only the spectral part needed there (res:P8.S4.R21.L21). Step 1 of res:P8.S4.R27.L2 stays "not reconstructed" (rem:P8.S4.R27.L2.ledger (1)). |
| P8_S4_c | P8_S4_d (p2) | same, carried forward | obsolete | As above. |
| P8_S4_d | P8_S4_f (p1) | point R27(B) to res:P8.S4.R07.L6 | already satisfied | Part (B) of the proof of res:P8.S4.R27 says it is the statement of R07.L6 and recalls its structure; rem:P8.S4.R27.ledger says (B) is proved there. |
| P8_S4_d | P8_S4_g (p1) | unfolding identity as a numbered part of R27.L12 | already satisfied | res:P8.S4.R27.L12(d), proved in Step 2 there. |
| P8_S4_d | P8_S4_f (p2) | carried forward (R27(B) cites R07.L6) | already satisfied | As above; the P8_S5_c part is not for this file. |
| P8_S4_d | P8_S4_g (p2) | carried forward (R27.L12 unfolding identity) | already satisfied | As above; the P8_S5_f and P15_S6 parts are not for this file. |
| P8_S4_f | P8_S4_d (p1) | keep labels and notation szD, szL, La, Lad, beta_g, Gamma_lev | already satisfied | Labels res:P8.S4.R07.L1, L3, L6 and that notation are present and unchanged. |
| P8_S4_f | P8_S4_d (p2) | carried forward | already satisfied | As above; the P8_S4_c part is obsolete (see P8_S4_c). |
| P8_S4_g | P8_S4_d (p1) | place the proof of R27.L12 after R31 | not for this file | Concerns P8_S4_d; rem:P8.S4.R27.L12.ledger records the Xi-majorant of res:P8.S4.R31(A) as input. |
| P8_S4_g | P8_S5_f (p1) | make the citation of Capelli continuity / decay precise | already satisfied | Ledger items (L5), (L9) no longer exist; the proofs cite res:P8.S5.R14.L7(a), (b) and res:P8.S5.R14.L4(c). |
| P8_S4_g | P8_S4_d (p2) | cite res:P8.S4.R27.L12(d) for the unfolding identity | applied | Step 4(i) of the proof of res:P8.S4.R31.L2 now says the identity is R27.L12(d) combined with stBetaInf (beta_infty equals the integral of chi_psi Ph when Ph is integrable; Lean read: lemB_of, StBetaInf, B.xiTau, xi_eq_xiTau_one_one); ledger (L3) updated accordingly (unreconstructed part: res:P8.S4.R27.L14, rem:P8.S4.R27.L12.ledger). |
| P8_S4_g | P8_S5_f (p2) | may cite R14.L7 and R14.L4(b) | already satisfied | As the pass-1 item. |

Totals: 25 requests; applied 3; already satisfied or obsolete 17; needs a writer 0; not for this file 5.

## CHANGED RESULTS

none

## LEFT FOR THE CHIEF EDITOR

1. Duplicate Appendix A entries: res:A.3.13 and res:A.4.39 are both "Sylvester's law of inertia for hermitian forms"; res:A.4.39 is the special case (b) of res:A.3.13. P8_S5_a now cites both at res:P8.S5.R03.L8 ("res:A.3.13(b); equivalently res:A.4.39"). If one entry is withdrawn, drop the corresponding citation.
2. Definition of a pair of flags (P1)-(P3): requested twice by P8_S5_c to be moved from the statement of res:P8.S5.R06.L12 into (O4) of res:P8.S2.R01. Not done: it would duplicate a definition printed in P8_S5_c (outside this job) and is not used in P8_S2_a. Decide whether to move it (edit P8_S5_c, P8_S2_a and the citations in P8_S5_g together).
3. res:P8.S2.R05.L1 keeps its Raghunathan reference for the unimodularity of an abstract group with a cocompact discrete subgroup; res:A.6.16 states this only for unipotent groups. If the general fact is wanted in Appendix A, it could be added to res:A.6.16(a) or (b) and cited there.
4. P8_S6_d (Step 1 of res:P8.S6.R12) can replace its cross-reference "used in the proof of res:P8.S2.R04.L3(ii) and justified there" by a direct \cref{res:P14.S2.R23.L5}.
5. Step 1 of res:P8.S4.R27.L2 (normal form of the actual transfer matrix, Formalism.FourierDecayAlt.P.normal_form_actual) remains not reconstructed; P8_S4_c proves only the spectral part (res:P8.S4.R21.L21). The same entry point is used by ledger (L2) of rem:P8.S4.R31.ledger.
