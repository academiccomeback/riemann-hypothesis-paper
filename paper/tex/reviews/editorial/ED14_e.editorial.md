# ED14_e editorial report (2 Dec 2026)

Files: P14_S4_d, P14_S4_e, P14_S4_f, P14_S4_g (sections/<key>.tex). All four were changed; each evidence file has a section "EDITORIAL, 2 DEC 2026". Builds (`--name <key>_ed2`): d 47 pp., e 45 pp., f 24 pp., g 23 pp.; each with 0 undefined control sequences and 0 multiply defined labels (the undefined references are to other files). Every new `\cref` target exists in a section file. Line ends kept (CRLF in all four .tex files).

## APPENDIX A CITATIONS

| file | entry | result | place | note |
|---|---|---|---|---|
| P14_S4_d | none | - | - | list A empty |
| P14_S4_e | res:A.6.25 | cited | rem:P14.S4.R16.hyps, (H2), the (g,K)-globalisation sentence | Parts (d), (e). Checked against the Lean `GlobalTheory.Published.GKGlobalisation` = `AdmissibleClosure` and `InfinitesimalEquivalence`, with `GKModule.IsGKSub` (smooth, K-finite, K- and Lie-stable), `IsAdmissibleSub`, `IsGKHom`: same hypotheses and conclusions as (d), (e). The sentence "Not covered by an entry of Appendix A ... (proposed as an addition to A.6.2)" became "A.6.25 (d), (e): Harish-Chandra's (g,K)-globalisation statement ..."; the Wallach and Knapp references were dropped. No other place in the file uses A.6.25. |
| P14_S4_f | res:A.7.11 | cited | proof of res:P14.S4.W02.L2, computation (c) | A.7.11 (a) with K = L: by (A4) the characters in X are absolutely irreducible with values in L. The Serre reference and the polynomial-identity argument were dropped. The Lean pointer `chiIdem_mul` was kept. |
| P14_S4_g | res:A.7.11 | cited | proof of res:P14.S4.W22, fact (1) | A.7.11 (a) with K = L: by admissibility every element of the finite set X of functions G -> L is an absolutely irreducible character, so e_X is a central idempotent. The Serre reference was dropped. |

## REQUESTS

| file | from | request in a few words | disposition | note |
|---|---|---|---|---|
| P14_S4_d | P8_S6_a p1 | no change needed (R06) | already satisfied | |
| P14_S4_d | P13_S2_c p1 | (Op12) of R10a should cite O12 | applied | (Op12) now cites res:P14.S4.O12 (proved from P13.S2.R13). The same change was made in the "proof uses" sentence and in R10a.rem. Lean: the 12th component of `open_orbit_of_unramified_exponents_alt` is `weil_unitary_entries'`, which is the root of O12. |
| P14_S4_d | P14_S2_d p1 | close R10ac.L2 ledger (hostHyp_frames_ev) | already satisfied | Complete proof on the page; the remark is "Use of the host frames". |
| P14_S4_d | P14_S2_f p1 | goodStable_of_coeff, isotRank_of_multEq open | already satisfied | Proved in R10ag.L3 and in the proof of R10ag.L2 (i). The ledger has no open item. |
| P14_S4_d | P14_S4_e p1 | R10ag.L2 (ii) uses 4 of 12 classical statements | already satisfied | Recorded in R10ag.L2.ledger. `sig finiteTypes_via_full_heckeAlgebra_eigensystems` confirms the four. |
| P14_S4_d | P14_S4_e p1 | R10ae.ledger "carried by no unit" wrong | already satisfied | The ledger and R10ae.L5 cite P6.S6.R42, R42a and R44. |
| P14_S4_d | P14_S2_b p2 | steps written out in P14.S2.R05i.L1 (4) | already satisfied | This file has its own complete proofs (R10ag.L3, R10ag.L2). |
| P14_S4_d | P14_S2_d p2 | R10ac.L2 ledger | already satisfied | As above. |
| P14_S4_d | P14_S4_c p2 | framesEx wrapper; R14b.L6 now proved | applied | R10ae.ledger now says that R10ae.L6 is the case of R14b.L6 with the character frame of the real datum of Q and its level places. Lean: `framesEx_of_realisation_alt` applies `selfDual_frames_normal_at_level_places_of_charFrame` to `Q.Rl.C`, `Q.Rl.Pg`, `Q.charW.base.lev.Pg`. |
| P14_S4_d | P14_S4_e p2 | carried: R10ag.L2 (ii), R10ae.ledger | already satisfied | The parts for P14_S8 and P16_S13_b are not for this file. |
| P14_S4_e | P6_S5_b p1 | defining unit: real datum + six core conditions (Hk3.Core) | needs a writer | Long clause list (rem:P6.S5.R11.ledger C1-C6). Entry points: `GlobalTheory.Hk3.Core` (lev, grp, fam, models, chain, thP) and `Formalism.IndefR.Links.RealDat`. O00b (b) names the real datum only to its first level. |
| P14_S4_e | P8_S6_a p1 | no change needed | already satisfied | |
| P14_S4_e | P14_S2_a p1 | unfold FramePin, ReadsAt | already satisfied | Both notions are now defined in P14_S2_a, before P14.S2.R05a.L4. |
| P14_S4_e | P14_S4_d p1 | O06.L1, O03.L1, O10.L3, O10.L2 can cite d | applied | O10.L3 now says it is R10ae.L5: same hypotheses (13 = those of R10ae minus the second SW form) and the same root. The other three already cited R10ac.L2, R10af.L1 and R10ae.L4. |
| P14_S4_e | P14_S4_d p1 | O05.L1.ledger: transfer is bookkeeping | already satisfied | No such ledger remains. The proof of O05.L1 (3) points to the transfer in R10ad. |
| P14_S4_e | P14_S8 p1 | R16.hyps: globalisation stated, HT count proved | already satisfied | Both are stated in R16.hyps. The globalisation now cites A.6.25. |
| P14_S4_e | P14_S8 p1 | multiplicity one ... "three sentences" | not for this file | The three sentences are in P0_S1. The same request is filed there and for P16_S13_b. |
| P14_S4_e | P14_S8 p1 | ht_card proved (htCard) | already satisfied | R16.hyps states the count and points to `HtCardProof.htCard`. |
| P14_S4_e | P14_S8 p1 | gk_globalisation: Appendix A request to A.6.2 | applied | Served by A.6.25 (d), (e), now cited. |
| P14_S4_e | P6_S5_b p2 | same defining unit | needs a writer | As in pass 1. |
| P14_S4_e | P14_S4_d p2 | sibling lemmas rest on complete proofs | already satisfied | O02.L2 already records the 4-of-12 point. |
| P14_S4_f | P3_S4_c p1 | O12.ledger: cite P14.S7.R06b and its ledger | applied | The open-item sentence was already gone. The parenthesis now says that this is the route described in rem:P3.S4.R22c.ledger, with (F1) to (F3) matched with P14.S7.R06b, and points to rem:P14.S7.R06b.ledger. |
| P14_S4_f | P7_S6_c p1 | define ColsTiedSym | already satisfied | res:P14.S4.O12.D1. |
| P14_S4_f | P7_S6_c p1 | W05, W07-W11 ledger "R15 not read" | already satisfied | W11.ledger points to P7.S6.R15.Ledger. |
| P14_S4_f | P8_S6_a p1 | no change needed | already satisfied | |
| P14_S4_f | P13_S2_c p1 | O12 (C): (n1) "not proved" false | already satisfied | (C) cites P13.S2.R13 (c). The ledger maps (A) to (C) onto R13 (a) to (c). |
| P14_S4_f | P14_S4_c p1 | W01.ledger: classNumber_all proof | already satisfied | W01.L1 is proved on the page. |
| P14_S4_f | P14_S4_c p1 | W02/W03 ledgers: open steps | already satisfied | The injectivity of Theta-sharp is proved in W02.L2. The D to D' replacement and the double cosets are in the proof of W03. |
| P14_S4_f | P14_S4_c p1 | W12 cites R14b.L1, constituents open | applied | The proof of W12 now points to res:P14.S4.R14b.L1.ledger, which still has 2 open interfaces. |
| P14_S4_f | P14_S4_g p1 | label_index: add W01.L1 | not for this file | label_index.tsv. W20.L1 (a) already cites W01.L1. |
| P14_S4_f | P14_S7_a p1 | define the record of tied symmetric forms | already satisfied | O12.D1. |
| P14_S4_f | P6_S10_a p2 | O12.D1 (TF3) in the precise form (T1)-(T4) | needs a writer | P6.S10.R09.L3 already prints (T1) to (T4) from the Lean and its proof is complete. Restating them in D1 needs its notation (Delta_u, ev, nf_lambda, determinant shift). Entry points: `Forms.ValTied` (Fi, ipV, rat, lat, de), `Forms.NormTie`, `FiC`, `AdFun`, `AdForms`, `fnOf`, `shiftOf`, `nfAll`, `RatSpan`, `IntSpan`, `IsLocBasis`. |
| P14_S4_f | P6_S10_a p2 | O12.D1 (II): list the discriminant tie at T | applied | Lean: `ColsTiedSym.herm : ColsHermS` has `atT : AtT`, whose field `disc` gives Lambda_i^#(c)/Lambda_i(c) = O_E/T O_E for all i <= m and c. CHANGED RESULT. |
| P14_S4_f | P7_S6_c p2 | R15 proved modulo 3 TC items | already satisfied | W11.ledger points to that Ledger. |
| P14_S4_f | P14_S4_c p2 | carried: W01-W03 ledgers, W12 | applied | W12 as above. W01 to W03 were already satisfied. |
| P14_S4_f | P14_S4_g p2 | label_index entries; W20.L1 (a) (4) cite O12.D1 | applied | The citation was made in P14_S4_g (same job). The label_index part is not for this file. |
| P14_S4_g | P8_S5_a p1 | D01b (4): split_row_iso proves splitting | applied | A note was added to clause (4). Lean: `split_row_iso` : `PI.SplitRow.SplitRow` (every row lattice of every flag of norm -T_u is `IsSplitRow`). Content unchanged. |
| P14_S4_g | P8_S5_g p1 | one name: "concretely tied" | applied | W19 (ii) now reads "X and Y are concretely tied in the sense used by P8.S5.R18". The clause list is unchanged. |
| P14_S4_g | P8_S6_a p1 | no change needed | already satisfied | |
| P14_S4_g | P8_S6_d p1 | W20.L1 ledger is the gap | already satisfied | W20.L1 has a complete proof. Its remark is no longer a gap. |
| P14_S4_g | P14_S4_a p1 | move D01a, D01b, D07a, D13a, D16a before D02 | not for this file | Global order. Nothing may be moved. |
| P14_S4_g | P8_S5_a p2 | carried: D01b (4) | applied | As above. |
| P14_S4_g | P8_S5_g p2 | carried: naming; W19/W20.L1 order; A.6.1 (b) | applied | The naming was applied. The order part and P15_S6 are not for this file. |
| P14_S4_g | P8_S5_h p2 | prose on rem:P8.S5.R26.ledger as open | applied | W20.L1.ledger no longer cites the vanished "item (1)". |
| P14_S4_g | P14_S2_g p2 | order: D01a/D01b after their consumers | not for this file | Global order. |
| P14_S4_g | P14_S4_a p2 | carried: order | not for this file | Global order. |

Totals: 46 requests; 14 applied, 24 already satisfied or obsolete, 3 need a writer, 5 not for this file.

## CHANGED RESULTS

- res:P14.S4.O12.D1: in (II), the hermitian data at T now list the discriminant tie, Lambda_l^#(c)/Lambda_l(c) = O_E/T_u O_E for every word, step and class (Lean field `disc` of `Formalism.L2.Herm.AtT`).
- res:P14.S4.W19: hypothesis (ii) is renamed from "concentration tie" to "concretely tied" (the name used in P8.S5.R18). The clause list is unchanged.
- res:P14.S4.D01b: a note in clause (4) says that every row lattice is split (`split_row_iso`), so the clause imposes no further condition. The definition is unchanged.

## LEFT FOR THE CHIEF EDITOR

1. **Global order in P14_S4_g.** D01a, D01b, D07a, D13a and D16a stand after their consumers in P14_S4_a and P14_S2 (requests from P14_S4_a and P14_S2_g). Within P14_S4_g, W20.L2 cites W20.L1 (a), which stands after it. No move was made.
2. **One name for one predicate.** "concentration tie" (P8_S5_e, P8_S6_a, P8_S6_d, P8_S2_b, P14_S4_b) and "concretely tied" (P8_S5_c, P8_S5_g, P8_S5_h, P8_S6_b, P14_S4_d) name the same list of conditions. W19 now uses "concretely tied", as P8.S5.R18 does. The other files are outside this job.
3. **Needs a writer.**
   - The real datum of the indefinite realisation with its six core conditions (`GlobalTheory.Hk3.Core`; requested by P6_S5_b for O00b or D07a).
   - (TF3) of O12.D1 in the precise form (T1) to (T4) of P6.S10.R09.L3 (requested by P6_S10_a). That lemma is complete as it stands.
4. **label_index.tsv.** Add res:P14.S4.W01.L1, res:P14.S4.O12.D1 and res:P14.S4.W20.L2 to L4, and retitle res:P14.S4.W20.L1.ledger "The frame condition in Parts VIII and XIV".
5. **P0_S1.** The P14_S8 request on "three sentences" belongs to the Introduction. It was routed to P14_S4_e because it names rem:P14.S4.R16.hyps.
6. **For information (no fault in the statement).** The proof of res:P14.S4.R10ae.L6 takes the description of P_g from the normalisation of Q. The Lean root `framesEx_of_realisation_alt` instead takes it from the level clause of the weak characterisation of Q and does not use the normalisation hypothesis. The statement is faithful, since the normalisation is a hypothesis of the Lean signature.
7. **Two written-out proofs of the same steps.** The isotypic-rank and lambda'-reading steps (`goodStable_of_coeff`, `isotRank_of_multEq`, ...) are written out both in P14_S4_d (R10ag.L3, R10ag.L2) and, per P14_S2_b, in res:P14.S2.R05i.L1 (4). A cross-reference from one to the other may be wanted.
