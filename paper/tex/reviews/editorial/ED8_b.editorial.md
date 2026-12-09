# Editorial pass ED8_b (2 Dec 2026)

Files: P8_S5_b, P8_S5_c, P8_S5_d, P8_S5_e, P8_S5_f, P8_S5_g, P8_S5_h, P8_S6_a, P8_S6_b, P8_S6_d.
Changed: all except P8_S6_b. Each changed file built with `--name <key>_ed2`: 0 undefined control sequences, 0 multiply defined labels; a script confirmed that every `\cref` target in the ten files exists in some section file. Line endings kept (P8_S5_d, P8_S5_e LF; the others CRLF).

## APPENDIX A CITATIONS

| file | entry | result |
|---|---|---|
| P8_S5_b | res:A.4.38 | cited in two places. (b), for C over R, in the proof of res:P8.S5.R24.L3 ("Testing on tubes": the fibre measure is carried by one orbit). (a) in the proof of res:P8.S5.R24.L8 (ii), "Local Witt", where the Scharlau reference is dropped. The remark "such charts exist by Witt's theorem applied to the frame" in L3 is not cited, because the file never defines "standard position". |
| P8_S5_b | res:A.6.14 | cited in two places in the proof of res:P8.S5.R24.L8 (i): Case 2, where the restricted product rho is built, and "The measure omega_f", for the s-finiteness of rho. The hypotheses are checked at the place of use: m_v is sigma-finite, m_v(L_v) is finite, and the tail products converge (rpTail_gen). Lean PI.VolStabS.RPAbs matches the entry clause by clause. |
| P8_S5_b | res:A.8.21 | cited at the same Case 2 place, as "equivalently res:A.8.21". It duplicates A.6.14: same Lean root, and its rho is sigma-finite, which is stronger than s-finite. |
| P8_S5_c | res:A.4.38 | cited in three places. (b) in the proof of res:P8.S5.R06.L2, at (alpha) (Witt at every place, over E (x)_F F_w). (b) for E over F at Step 2 of the same proof. (b) for C over R in the proof of res:P8.S5.R06.L7 (i), Step 3, where the Scharlau reference is dropped. Not cited at res:P8.S5.R06.L15 (ii), "Witt's theorem and local-to-global solvability", because the use there needs a Hasse principle as well. |
| P8_S5_c | res:A.6.13 | (b) cited at the Weil step of the proof of res:P8.S5.R06.L2 (a); the Bourbaki reference is dropped. (b) has the direction needed there: mu is given and mu' is found. |
| P8_S5_c | res:A.8.22 | (b) cited at the same Weil step, as the orbit form used. Its hypotheses are (alpha)-(delta), B(A) closed, and an orbit map that is continuous and a measurable embedding (orbEmb_of). Lean weil_orbit_u is (b) verbatim. |
| P8_S5_d | res:A.1.9 | cited in the proof of res:P8.S5.R07.L1, step (vi); the Stein-Weiss reference is dropped. Here c_mu = covol^{-1} hat-phi(mu) by step (v). |
| P8_S5_d | res:A.3.12 | cited in two places. (b) in the proof of res:P8.S5.R07.L3 (i). (c), (a) (with c = d^nu) and (b) at Step 1 (b), (c) of the proof of res:P8.S5.R07.L4, where the Neukirch reference is dropped. |
| P8_S5_f | res:A.6.24 | (c), Poulsen, cited in the proof of res:P8.S5.R14.L4 (a)(x); the full Poulsen reference is dropped. |
| P8_S5_f | res:A.6.25 | (b), density of K-finite vectors in the smooth vectors, cited in two places. In the proof of res:P8.S5.R14.L4 (a)(v), where the Wallach reference is dropped. In the proof of res:P8.S5.R14.L10 (iv), where it replaces a citation of res:A.6.2(a); that entry states density in H only. |
| P8_S5_f | res:A.6.26 | cited in two places in the proof of res:P8.S5.R14.L4: (c), with j = 1 (the gap hypothesis holds because vartheta_0(n,eps) >= 2n; the Zuckerman reference is dropped), and (a)(viii), for Lambda^l C^N and its dual. |
| P8_S6_a | res:A.4.40 | (c), and (d) for the genus, cited in the proof of res:P8.S6.R05.L11, Step 2. Jacobowitz's name is kept and the bibliographic reference dropped. The hypotheses hold there: E is CM and unramified at the finite places (K7), and unimodular means self-dual. |

All 12 (file, entry) pairs of list A are cited; none was left uncited.

## REQUESTS

| file | from | request in a few words | disposition | note |
|---|---|---|---|---|
| P8_S5_c | P8_S2_b p1 | proof of R06.L6 (ii): replace the Ledger sentence by a cite of P8.S2.R06.L4 | applied | R06.L4 as it stands proves (N1)-(N3) and the norm expansions under the hypotheses of R04, which (i) already uses |
| P8_S5_c | P8_S4_f p1 | keep the I_N entry of R06.L3 stable | already satisfied | the entry is unchanged |
| P8_S5_c | P8_S5_a p1 | none required (R06.L11) | already satisfied | nothing to do |
| P8_S5_c | P8_S5_e p1 | R06.L4, L5: drop u != u' or add the case u = u' | already satisfied | The Lean roots MassDataHypAll and LinkAll (read with src) do carry u != u', so the premise of the request is wrong and the printed hypothesis stays. The proofs already note that u != u' is not used, and P8_S5_e (R11.L9, R11.L10) cites those notes. |
| P8_S5_c | P8_S5_g p1 | the clause list of the concrete tie in L4 is partial | already satisfied | L4 lists every conjunct of RowsConc.ConcTie, including the local tie and the frame condition |
| P8_S5_c | P8_S4_f p2 | carried forward (I_N) | already satisfied | same as the pass-1 item |
| P8_S5_c | P8_S5_g p2 | "concretely tied" naming; W19/W20 order; P15_S6 | not for this file | this file already says "concretely tied"; the rest concerns P14_S4_g and P15_S6 |
| P8_S5_d | P8_S3_a p1 | the conjuncts must be written here, not suggested as P8_S3_a's | already satisfied | they are L1-L5 here; the remark only says they are listed in rem:P8.S3.R05.ledger, which points back here |
| P8_S5_d | P8_S4_f p2 | smoothedSumBound now proved in P8.S4.R07.L15; may cite it | obsolete | proved here as R07.L3; ledger item (L2) no longer exists |
| P8_S5_e | P8_S6_b p1 | reduce the generic versions to the non-generic lemmas | obsolete | no Ledger left; R11.L12-L14 are proved here and P8_S6_b cites them |
| P8_S5_e | P8_S6_b p2 | shares ampUnif_holds etc. with P8.S6.R06.L5, L6; may cite | applied | R11.L13 now cites P8.S6.R06.L5 (same Lean root). R06.L6 is not cited, because its printed statement covers the diagonal (u,u) generic case only. |
| P8_S5_f | P8_S4_g p1 | (L1) of rem:P8.S5.R14.ledger now also carries (C)(ii), (W3) | obsolete | that remark is gone; (I2)(a) is proved as R14.L9 (ii) |
| P8_S5_f | P8_S4_g p1 | keep L6(a) aligned with OneBesselTor | already satisfied | matches OneBesselTor (read with src) with C_gf = 100 |
| P8_S5_f | P8_S4_g p1 | L5 Step 1: (F1) inherits ledger items (L3), (L4) | obsolete | informational; the R31 ledger now has (L1)-(L3) and lives in P8_S4_g |
| P8_S5_f | P8_S5_g p1 | label_index.tsv: add R18.L10, R14.L7 | not for this file | generated file |
| P8_S5_f | P8_S4_g p2 | carried forward (P8_S4_d, P8_S5_f items, P15_S6) | obsolete | the P8_S5_f items are judged above; the other files are not in this job |
| P8_S5_g | P8_S5_f p2 | cite R14.L9 in place of rem:P8.S5.R14.ledger (L1) | applied | Ledger item (7) now cites R14.L9 (i). The item stays in the Ledger, because the proof of L9(i) only points to the same declarations. |
| P8_S5_h | P8_S5_d p1 | align RowBig, n_{0c}, sd_B, r with the notation of R07 | applied | sd_B becomes s_d(B) in Step 4 of R26.L2; the other symbols no longer occur |
| P8_S5_h | P14_S4_g p1 | ledger item (1) is the same open step as W20.L1.ledger | already satisfied | the remark now records it as closed by P14.S4.W20.L4 |
| P8_S5_h | P14_S4_g p2 | the frame condition is now proved in P14.S4.W20.L2-L4 | already satisfied | the remark and the proof of R26.C1 cite W20.L4 |
| P8_S6_a | P8_S2_a p1 | ledger item (6): whichever file writes the normal form is cited by the other | already satisfied | item (6) is now L12 here, and it cites P8.S2.R05.L5 (see the next row) |
| P8_S6_a | P8_S2_b p1 | R05.L2 / ledger (1): cite P8.S2.R06.L1-L4 | already satisfied | the proof of R05.L2 applies R06.L4 with S = T_deg; ledger item (1) is now about volumes |
| P8_S6_a | P8_S2_a p2 | the normal form is proved in P8.S2.R05.L5; cite it | applied | The proof of L12 (a) now cites R05.L5 for u' = u. Both rest on S6.normalForm, with no analytic hypothesis (src of exists_nfFull_of_relevant_of_G_eq_zero and nfRat). |
| P8_S6_b | P8_S2_b p1 | (S2) can cite P8.S2.R06.L4 | already satisfied | already cited |
| P8_S6_b | P8_S5_e p1 | write the shared components once and cite them from both files | already satisfied | written once in P8_S5_e and cited here (R11.L12, R11.L14); no Ledger here |
| P8_S6_b | P8_S5_e p2 | may cite P8.S5.R11.L12-L14 | already satisfied | L12 (ii) and L14 (i)-(iii) are cited |
| P8_S6_d | P8_S2_a p1 | Step 1 of R12: cite P14.S2.R23.L5 for neatness | applied | as in the proof of P8.S2.R04.L3 (ii) |
| P8_S6_d | P8_S5_h p1 | change "item (2)" to "item (1)" of rem:P8.S5.R26.ledger | obsolete | the file no longer cites that remark |

Totals: 28 requests. 6 applied, 20 already satisfied or obsolete, 0 needs a writer, 2 not for this file.

## CHANGED RESULTS

none

## LEFT FOR THE CHIEF EDITOR

1. **Duplicate Appendix A entries.**
   - res:A.6.14 and res:A.8.21 have the same content and the same Lean root (rpAbs_holds). A.6.14 states that rho is s-finite, as in the Lean; A.8.21 states that it is sigma-finite. P8_S5_b cites both ("equivalently"); if they are merged, drop one \cref.
   - res:A.6.13 (b)/(c) and res:A.8.22 overlap. A.8.22 (b) is the exact orbit form (Lean weil_orbit_u). A.6.13 (c) fixes mu_H and produces mu, the reverse of the normalization P8_S5_c uses, so P8_S5_c cites A.6.13 (b) and A.8.22 (b).
2. **Two proofs of smoothedSumBound.** Formalism.SA.P.smoothedSumBound is proved twice: as res:P8.S5.R07.L3 (P8_S5_d) and in Step 2 of res:P8.S4.R07.L15 (P8_S4_f). One could cite the other.
3. **Witt in P8_S5_c res:P8.S5.R06.L15 (ii).** The phrase "by Witt's theorem and local-to-global solvability" is not cited to A.4.38, because it also needs a Hasse principle for representing a pairing matrix. No entry covers that combination.
4. **Group U(H) in P8_S5_f.** G is U(H) with H of signature (r_S+k, r_S+1). The entries A.6.24 (c), A.6.25 (b) and A.6.26 are stated for U(J_eps). The file already uses res:A.6.1 and res:A.6.2 for G under the same identification by congruence, so nothing was added.
5. **Forward citation in P8_S5_e.** R11.L13 now cites res:P8.S6.R06.L5, a forward reference from Section 5 to Section 6. There is no circularity: R06.L5 rests only on P6.S6.R43d and the formalization.
6. **Ledger item (7) in P8_S5_g.** Item (7) of res:P8.S5.R18.ledger, the decay in the infinite range, is kept although it is now stated as res:P8.S5.R14.L9 (i), whose proof only points to Lean. Decide whether it stays in the Ledger.
7. **Stale reference in P16_S15.tex.** P16_S15.tex (Appendix D; not in this job) still mentions rem:P8.S5.R14.ledger, which no longer exists.
8. **Label index.** The label_index.tsv request (add res:P8.S5.R18.L10 and res:P8.S5.R14.L7) is for whoever regenerates the index.
