# Editorial pass ED6_d (2 Dec 2026): P6_S8_c, P6_S8_d, P6_S9_a, P6_S9_c, P6_S10_a

Briefs: `tex/build/scratch_appx/edit_for/<key>.md`. List A: 3 + 4 + 1 + 0 + 1 = 9 entries. List B: 1 + 0 + 2 + 5 + 4 = 12 requests. No list C in any brief.
Files changed: `P6_S8_c.tex`, `P6_S8_d.tex` (line ends kept: CRLF), `P6_S9_a.tex`, `P6_S10_a.tex` (LF). Each has an "EDITORIAL, 2 DEC 2026 (job ED6_d)" section appended to its evidence file. `P6_S9_c.tex` is unchanged.
Builds (`build_section.py ... --name <key>_ed2`): P6_S8_c 32 pp., P6_S8_d 26 pp., P6_S9_a 23 pp., P6_S10_a 32 pp.; each has 0 undefined control sequences and 0 multiply defined labels. Every new `\cref` target exists in a section file (P15_S3, P15_S4, P15_S6, P15_S7, P15_S9).

## APPENDIX A CITATIONS

- P6_S8_c, `res:A.4.23` (square classes of local fields): **cited** in the proof of `res:P6.S8.R03.L2`, which needs finiteness of K^x/K^x2 for the local factors of k (x) L_P^+ (characteristic 0). The Neukirch reference was dropped.
- P6_S8_c, `res:A.6.16` (c) (anisotropic tori): **cited** in the proof of `res:P6.S8.R04.L5` (Ono's theorem; the Platonov--Rapinchuk reference was dropped) and in Case (alpha) of the proof of `res:P6.S8.R05.L4`, for the compactness of Z(F)\Z(A). Both places show that the torus has no non-trivial F-rational character, which is the entry's hypothesis. Parts (a) and (b) are not used in this file.
- P6_S8_c, `res:A.4.42` (strong approximation and compact quotients for unipotent groups): **cited** in the proof of `res:P6.S8.R05.L8`, at (D3) for (a) and (b) together, and at (D1) for the compact quotient N_j(F)\N_j(A). (D3) needs u = nu u' with u' in a fixed compact set whose finite part lies in an open subgroup. Part (a) gives the finite part and the compactness of (b) bounds the archimedean part.
- P6_S8_d, `res:A.6.18` (Sobolev lemma): **cited** at step (2) of the proof of `res:P6.S8.R09.L4`. As the Appendix writer noted, the step claimed more than the entry and the Lean provide ("for all g, C depending only on K"). I corrected it to the form of the entry and of `GlobalTheory.T.sobolev_bound_for_smooth_vectors` (sig read: exists N S, forall x, exists C): for every g' there is a C_{g'}, independent of Phi, bounding |psi_Phi(g'g)| for g in U(V)_infty. (A4) of P6_S8_a and (F3) are stated for each g', so the proof still goes through. The (F3) sentence of step (3) now reads C_{g'} ||1||^N, taking g = 1. The entry assumes an open compact level; it is applied to an open compact subgroup of the open subgroup K. This changes a proof only, not a statement.
- P6_S8_d, `res:A.6.24`: **cited**. Part (c) is cited in step (2) of the proof of `res:P6.S8.R09.L3`: the invariant continuous form beta on smooth vectors is c times the inner product. Part (a) is also cited at Step 3 of the proof of `res:P6.S8.R06` (A*A scalar for an intertwiner from the irreducible pi^M_tau). That place was not named in the brief, but it is the same result under the entry's hypotheses.
- P6_S8_d, `res:A.6.25` (b): **cited** twice. In step (2) of the proof of `res:P6.S8.R09.L3`, for the density of K-finite vectors in Sm for the Frechet topology, replacing "(Harish-Chandra)". In (A3) of step (3) of the proof of `res:P6.S8.R09.L4`, where the centre acts by scalars on the smooth vectors. The seminorms are those of the entry.
- P6_S8_d, `res:A.7.13` (d): **cited** twice in the proof of `res:P6.S8.R09.L6`: the order independence of Harish-Chandra induction of cuspidal characters, and the Mackey count of bijections. The Zelevinsky reference in the sentence was dropped. The setting matches: g >= 5 prime, compositions with block diagonal Levi subgroups, R_L as induction of the inflation.
- P6_S9_a, `res:A.9.28` (b) (Frobenius): **cited** in Step 2 of the proof of `res:P6.S9.R01.L9`, replacing the Birkenhake--Lange reference. The entry covers the semicharacter and its inverse, as the Appendix writer noted. The lemma label `res:P6.S9.R01.L9` exists in the file (line 156) but is not yet in label_index.tsv.
- P6_S10_a, `res:A.3.10` (Banaszczyk): **cited** in the proof of `res:P6.S10.R13` (b). The proof uses i = N_Q for the full lattice L^# of the Euclidean space (X_R, B), and the entry's last sentence (attainment) for the N_Q independent short vectors. The bibliographic reference in the sentence was dropped; the `\LeanRef` was kept.

## REQUESTS

| file | from | request in a few words | disposition | note |
|---|---|---|---|---|
| P6_S8_c | P15_S6 (pass 1) | remark at res:P6.S8.R04.L5 that the formalization proves compactness of [T_P] by a packing argument (`normOnePacking`), not by Ono | applied | One sentence added to the proof. Lean read: `GlobalTheory.TorCompact.torus_compact_finiteVol` (src), `exists_compact`, `normBounded` (via `RegSS.fieldUnitBounded_of_packing`), `RegSS.NormOnePacking` (def), `RegSS.normOnePacking` (src: Haar measure preserved by a norm-one multiplier; Blichfeldt-type count). |
| P6_S9_a | P6_S7_a (pass 1) | make the uniqueness of the vacuum line of a moved lattice (`VacLine.eq_smul_of_lift`) visible among the (Inp) properties of res:P6.S9.R01.ledger, if it is one | applied | It is not an (Inp) property. It is a theorem with no CM-theta input among its hypotheses, proved by Steps 2 and 3 of res:P6.S9.R01.L9 (`mem_thSp_of_lift`, `theta_space_selfDual_pair_at_most_line`, and `W.mul`/`W.one`/`W.nz` for omega(g,h)e_0 != 0), so the Ledger is unchanged. One sentence after "Steps 1--3 give (a)" states the uniqueness as a consequence of Steps 2 and 3, with the `\LeanRef`. |
| P6_S9_a | P6_S7_a (pass 2) | (N6) "exact" now without dictionary; (N5) now has all clauses of `NormSum.Pair` | applied | The file does not use exactness, dictionaries or (N6). The sentence introducing (V1), (V2), (W3) said "A definite theta pair of the formalization also carries"; it now names them as (P3) and (P5)(i) of (N5) (checked against P6_S7_a.tex, (N5)). |
| P6_S9_c | P13_S5_b (pass 1) | Ledger item 4: components shared with `RowEx.exists_extension_field_of_join` now in res:P13.S5.R06, L1, L2; may cite | obsolete | The Ledger res:P6.S9.R07.ledger has been rewritten and has no item 4. It already cites res:P13.S5.R06 (a), (b), res:P13.S5.R06.L1 and (C1); Step 5 (5.3) cites res:P13.S5.R06 (b). |
| P6_S9_c | P13_S5_c (pass 1) | (LB) of res:P6.S9.R07.L2 is argued in Step 1 of res:P13.S5.R11.L6; better to move the argument to P6 | already satisfied | Step 3 of the proof of res:P6.S9.R07 now argues (LB) from res:P6.S6.R10c (d) for base choices, with the Lean names. The Ledger no longer lists (LB). |
| P6_S9_c | P13_S5_b (pass 2) | same as pass 1 ((C3)(v) closed; open parts are P13 items (1)-(3)) | obsolete | As above. |
| P6_S9_c | P13_S5_c (pass 2) | same as pass 1 | already satisfied | As above. |
| P6_S9_c | P14_S4_e (pass 2) | (S1)-(S3) now proved in res:P14.S4.R16.L3, L4, L5; cite at Step 1 / Ledger item 1 | already satisfied | Step 1 of the proof of res:P6.S9.R07 cites the three lemmas. The Ledger has no such item. |
| P6_S10_a | P3_S4_b (pass 1) | reference to res:P3.S4.R08a (A1)(e) in res:P6.S10.R04 (c) still correct | already satisfied | Checked: (A1)(e) of P3_S4_b is the basic tie with the measures sc(n,eps)mu_G(eps). |
| P6_S10_a | P7_S6_c (pass 1) | `ColsTiedSym` named but not defined; a definition with the properties used | already satisfied | The datum is defined in res:P14.S4.O12.D1 (II) (P14_S4_f), and res:P6.S10.R09.L1 and L3 cite it. Whether res:P7.S6.R15.Ledger can now be closed is for P7_S6_c. |
| P6_S10_a | P14_S7_a (pass 1) | add res:P6.S10.R08.L1 to label_index.tsv | not for this file | The label exists in P6_S10_a.tex. The index is not mine to edit. |
| P6_S10_a | P3_S4_b (pass 2) | same as pass 1 | already satisfied | As above. |

## CHANGED RESULTS

none

## LEFT FOR THE CHIEF EDITOR

- P6_S7_a.tex, res:P6.S7.R02.L1, Step 1: it calls the uniqueness of the vacuum of the moved lattice (`GlobalTheory.VacLine.eq_smul_of_lift`) "one of the properties (Inp)". That is not accurate: it is a theorem whose hypotheses include no CM-theta input, and its printed proof is Steps 2 and 3 of the proof of res:P6.S9.R01.L9. That step could cite `\cref{res:P6.S9.R01.L9}` and its proof, which now states the uniqueness explicitly. Note that P6_S9 follows P6_S7.
- label_index.tsv: add `res:P6.S10.R08.L1` (P6_S10_a), requested by P14_S7_a. `res:P6.S9.R01.L9` (P6_S9_a) is also missing from the index.
- P6_S8_d, res:P6.S8.R09 (statement): its list of assumed classical inputs does not name res:A.7.13. That is correct, because the formalization proves the instances used (res:A.7.13 is not a hypothesis); recorded so the omission is not taken for an oversight.
- P6_S6_g (not in this job): the Appendix writer notes that res:A.4.42 (b) also covers the compactness clause proposed by P6_S6_g (pass 1) #4, and res:A.6.16 the places res:P6.S6.R43f.L4 of that file. Those citations belong to that file's editor.
