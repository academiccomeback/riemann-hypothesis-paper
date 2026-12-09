# Editorial pass ED7_b (2 Dec 2026)

Files: P7_S6_c, P7_S7_a, P7_S7_b, P7_S7_c, P7_S7_d, P7_S7_e, P7_S7_f, P7_S7_g, P7_S7_h, P7_S7_i.
Changed: P7_S7_b, P7_S7_e, P7_S7_g, P7_S7_h (evidence sections "EDITORIAL, 2 DEC 2026" appended to their `.evidence.md`).
Unchanged: P7_S6_c, P7_S7_a, P7_S7_c, P7_S7_d, P7_S7_f, P7_S7_i (every request already satisfied or obsolete).
Builds (`--name <key>_ed2`): P7_S7_b 38 pp., P7_S7_e 50 pp., P7_S7_g 45 pp., P7_S7_h 30 pp.; each 0 undefined control sequences, 0 multiply defined labels; every `\cref` target of the four files exists in some section file (checked by script).

## APPENDIX A CITATIONS

| file | entry | result |
|---|---|---|
| P7_S7_b | res:A.6.20 | cited (a), k=Q_p, s=1: proof of res:P7.S7.R38.L17 (b)-(d) (N=r), Step 0 of the proof of res:P7.S7.R38.L19 (N=n), and the remark res:P7.S7.R38.Ledger. Jacobson/Humphreys references dropped. Hypotheses match: finite-dimensional module, the relations of L17 (a), diagonal acting diagonalisably with integral weights. |
| P7_S7_e | res:A.6.20 | cited: (a) in Step 1 of the proof of res:P7.S7.R40.L22 (k=Q_p, s=1, N=n; n=0 trivial); (b) (locally finite modules) in "Decomposition" of the proof of res:P7.S7.R40.L32 (k=K, s=1, N=n). Humphreys references dropped. |
| P7_S7_e | res:A.6.21 | cited in the proof of res:P7.S7.R40.L25 for the second claim (k=K, N=n, V=V'; n=0 trivial); the entry has exactly the hypotheses and normalisation of L25; the Asherova-Smirnov-Tolstoy/Zhelobenko/Molev bibliography dropped, the derivation kept as an outline. |
| P7_S7_e | res:A.6.22 | cited in the proof of res:P7.S7.R40.L15: (a) for st = s(1^n) and s_theta(1^n) = Wy(theta) (with "cf. res:A.6.7"), (b) Pieri's rule, (c) h_b(1^{m+1}) = binom(b+m, m). Macdonald references dropped. |
| P7_S7_e | res:A.8.16 | cited in the proof of res:P7.S7.R40.L30 (a) (convergence and multiplicativity of log_p on 1+pZ_p), "equivalently res:A.10.11"; Koblitz dropped. |
| P7_S7_e | res:A.8.17 | cited (c),(d) in the proof of res:P7.S7.R40.L16 (lift of the residue isomorphism to strict p-rings, uniqueness used for sigma.phi = phi.F), "equivalently res:A.10.10 (a),(b)"; Serre II.5 reference dropped. |
| P7_S7_e | res:A.10.10 | cited (a),(b) at the same place (R40.L16), as the equivalent of A.8.17. |
| P7_S7_e | res:A.10.11 | cited at the same place as A.8.16 (R40.L30 (a)). |

No entry was found not to fit.

## REQUESTS

| file | from | request in a few words | disposition | note |
|---|---|---|---|---|
| P7_S6_c | P14_S4_f p1 | define the system of tied symmetric column forms once | already satisfied | defined in res:P14.S4.O12.D1; L9-L12 and the Ledger cite it. |
| P7_S7_a | P7_S8 p1 | unfold (GC) records | obsolete | (GC) unfolded in res:P7.S8.R08.D1; res:P7.S8.R08.ledger says (L1)-(L3) proved; no P7_S7 file refers to (GC). |
| P7_S7_b | P7_S7_d p1 | note: R38.Ledger had open entries | obsolete | Ledger now states every part proved. |
| P7_S7_b | P7_S7_d p1 | keep labels, item "(2)" of R38.R1, lettering (a)-(e), quantity names | already satisfied | nothing renamed. |
| P7_S7_b | P7_S8 p1 | unfold (GC) | obsolete | as above. |
| P7_S7_c | P7_S7_d p1 | keep item "(ii)" of R39 | already satisfied | unchanged. |
| P7_S7_c | P7_S8 p1 | unfold (GC) | obsolete | as above. |
| P7_S7_d | P7_S7_e p1 | (A1),(A2) of R21.L5: tools now in R40.L21(c), L22, L23, L27-L29, L32 | already satisfied | no sentence of the file calls (A1),(A2) open; they are unused hypotheses (rem:P7S7R21-used-clauses), discharged at the user (proof of res:P7.S7.R13.L31). Matching of the exponent ceil(kappa_1) to those bounds not verified, so no citation added (see below). |
| P7_S7_d | P7_S8 p1 | unfold (GC) | obsolete | as above. |
| P7_S7_e | P7_S7_f p1 | R40.R2 item (L2) flat models at the top | obsolete | R40.R2 has no such item; flatness at the top is R40.L31 (Top), proved. |
| P7_S7_e | P7_S7_f p1 | add lower bound pi_I >= rho sum lambda_{s,m} to L4 (and to L5) | obsolete | not applied: Lean `Formalism.L2.G.Model.ten_basis` (sig) asserts only pi i <= Ar; P7_S7_f now cites the proof of L4. |
| P7_S7_e | P7_S7_f p1 | R40.R1 plane-counting sentence | applied | sentence kept; "the plane-counting theorem is res:P7.S7.R33.L14" added (L14 carries plane_count_theorem_with_constants and secondPartClosed). |
| P7_S7_e | P7_S7_g p1 | revisit (L3) of R13.Ledger if ext. closed form / extremal projector closed | already satisfied | extremal projector proved (L25); extended closed form still open in R40.R2; (L3) is current. |
| P7_S7_e | P7_S8 p1 | unfold (GC) | obsolete | as above. |
| P7_S7_e | P7_S7_f p2 | carried forward: (L2) and R40.R1 | already satisfied | covered by the two rows above. |
| P7_S7_e | P7_S7_g p2 | register labels in label_index.tsv | not for this file | the labels R13.L25-L31, R40.D1, D2, L33 are already in label_index.tsv. |
| P7_S7_e | P7_S7_g p2 | (L3) depends on the three open sub-cones in R40.R2 | already satisfied | R40.R2 records them. |
| P7_S7_f | P7_S7_e p1 | package fields (flat top, test side, 11B, 22) now proved | already satisfied | rem:P7.S7.R33.formal (1) and ledger (E)(1) already cite L31, L18+L24, L32, L19+L30. |
| P7_S7_f | P7_S8 p1 | unfold (GC) | obsolete | as above. |
| P7_S7_f | P7_S7_e p2 | cross-check: L4/L5 carry no lower bound | already satisfied | informational; nothing to change. |
| P7_S7_g | P7_S7_e p1 | cite the local model inputs precisely; keep L24's dependence explicit | applied | generic `res:P7.S7.R40` replaced by R40.L16 (proof of R13.L6), R40.L14 (c) (R13.L7 (b)), R40.L7 and R40.L5 (R13.L11), R40.L5 and R40.L8 (R13.L14); L24's dependence stays explicit via L30 (c), L31 and Ledger (L3). |
| P7_S7_g | P7_S7_e p1 | cross-reference: two-letter model = case (Pairs) of flat models | applied | sentence after the definition R13.L1 (outside its statement), parameters T=Top, a'=alpha, b'=beta checked. |
| P7_S7_g | P7_S8 p1 | unfold (GC) | obsolete | as above. |
| P7_S7_g | P7_S7_e p2 | D1, D2, L33 give the unfolded ExtendedClosedForm | already satisfied | cited in L30, L31 and Ledger (L3). |
| P7_S7_h | P7_S8 p1 | R13a.rem (c): (H2) = open item (L4) of R08 ledger | obsolete | superseded by the pass-2 request. |
| P7_S7_h | P7_S8 p1 | unfold (GC) | obsolete | as above. |
| P7_S7_h | P13_S6 p1 | optional: state R13b.L6 (i) under weights in windows alone | obsolete | nothing depends on it (P13.S6.R04.L3 carries the form); statement has no fault. Lean `AuxBlock8.Pf.gain_bounds` confirms the stronger form. |
| P7_S7_h | P7_S8 p2 | R13a.rem (c): cite R08.L7 as discharging (H2) | applied | "it is proved for every local gain datum in res:P7.S8.R08.L7, which discharges it ... in the proof of res:P7.S8.R08". |
| P7_S7_i | P7_S8 p1 | unfold (GC) | obsolete | as above. |

Totals: 29 requests; applied 4; already satisfied or obsolete 24; needs a writer 0; not for this file 1.

## CHANGED RESULTS

none

## LEFT FOR THE CHIEF EDITOR

1. Duplicate Appendix A entries: res:A.8.16 and res:A.10.11 (p-adic logarithm on 1+pZ_p) state the same result; res:A.8.17 and res:A.10.10 overlap (strict p-rings, Teichmueller representatives, Witt vectors, maps into C_p). P7_S7_e cites both of each pair ("equivalently") at R40.L16 and R40.L30 (a), so that whichever is kept stays cited; after merging, drop the other `\cref`.
2. P7_S7_d, rem:P7S7R21-used-clauses: a pointer from (A1), (A2) of res:P7.S7.R21.L5 to the tools that provide them (res:P7.S7.R40.L21 (c), L22, L23, L32, L27-L29; also res:P7.S7.R38.L19 in P7_S7_b, the integral type projectors) could be added once someone checks that the exponent ceil(kappa_1) of (A1), (A2) dominates the exponents of those lemmas; I did not verify it and added nothing.
3. Places outside the briefs that could also cite the new entries: proof of res:P7.S7.R13.L30 (b) in P7_S7_g, "(Adm19) is complete reducibility over fields of characteristic 0" (res:A.6.20); the nested-set clause in the proof of res:P7.S7.R13.L31 ("using complete reducibility").
4. res:A.6.21 also asserts E_ab p_mu x = 0 (raising_operators_kill_image); the printed statement of res:P7.S7.R40.L25 does not contain it (the Lean field `extremalProjectorAlt` is the form printed). Not changed.
5. res:P7.S7.R13b.L6 (i): if a writer wants it, the form "for every prime p, under weights in the windows only" is confirmed by `Formalism.MainNotions.AuxBlock8.Pf.gain_bounds`; nothing depends on it.
6. No printed statement changed in this job (citation and cross-reference edits only), so no film check is triggered by it.
