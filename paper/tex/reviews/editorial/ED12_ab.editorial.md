# Editorial pass ED12_ab (2 Dec 2026)

Files: P12_S8_f, P12_S8_h, P14_S2_k. All three were changed, built (0 undefined control sequences, 0 multiply defined labels each) and have a section "EDITORIAL, 2 DEC 2026" appended to their evidence files. Line ends kept (P12 files LF, P14_S2_k CRLF).

## APPENDIX A CITATIONS

P12_S8_f: list A empty.

P12_S8_h:
- res:A.4.33 (Hecke characters of an imaginary quadratic field with prescribed infinity type): cited at res:P12.S8.R40.L12, Step 1 of the proof, at the existence of the Hecke character Y of K' of weights (-1, 0), with N := |d_{K'}| >= 3 and chi := chi_{K'} (quadratic, odd). The entry gives exactly what Step 1 uses (infinity type, unramified prime to N, finite order prime to l on local units, value p chi(p)^{-1} at inert p not dividing N). Item C (the extra hypothesis l odd, l not dividing d_K): it holds here, since l odd and l not dividing d_{K'} are hypotheses of R40.L12 (Lean roots UpperTheory.V.Cu.TauExAlt, UpperTheory.V.Cu2.KapExAlt assume `l != 2` and `not (l | discr K')`); the text says so in one clause. Checked against the Lean UpperTheory.V.Sd.Tw.hecke.

P14_S2_k:
- res:A.7.11 (central idempotents of absolutely irreducible characters): cited at res:P14.S2.R31d.L4, part (2) of the proof, for the idempotents e_chi (over C) whose sums over a label are the series idempotents. Lean: GlobalTheory.GLq.eSerC is the sum of GlobalTheory.GLq.zOf chi over irreducible chi of label phi, and zOf is the e_chi of the entry.
- res:A.7.13 (Harish-Chandra induction for GL_n(F_g)), part (e): cited at res:P14.S2.R31d.L4, part (2) of the proof, for the system of series idempotents (central, idempotent, orthogonal, non-zero exactly at monic phi of degree r with phi(0) != 0, summing to 1, coefficients in Q(e^{2 pi i/N_rows}) as |GL_r(F_{g_k})| divides N_rows), with the bijection of res:A.7.3 (b) for the canonical label datum; g_k prime >= 5. The Green/Macdonald references and the sentence on character values, now carried by the entry, were dropped; the name "Green's partition" kept. The other places named in the brief (res:P14.S4.W02.L2, res:P14.S4.W22, res:P6.S4.R05.L11, res:P6.S8.R09.L6, P8_S7) are not in this job. Checked and not cited: res:P14.S2.R31e.L8 (centrality of the good-series type idempotent comes from the axioms eSer_idem, eSer_central, eSer_orth of the stage record, GlobalTheory.GoodLatCompare.goodSeriesIdempotent_central_idempotent, not from the classical theorem).

## REQUESTS

| file | from | request in a few words | disposition | note |
|---|---|---|---|---|
| P12_S8_f | P12_S8_d (pass 1) | R32: "above every place of L^+ dividing 2" instead of "every prime dividing 2" | applied | Lean HasTwo confirms; same wording ("every place of F dividing 2") in R32.L7, whose construction (FitEx, InS) assumes HasTwo. Content unchanged. |
| P14_S2_k | P6_S8_d (pass 1) | R31d.L2 ledger should cite rem:P6.S8.R09.ledger (2) (bridge open) | obsolete | rem:P14.S2.R31d.L2.ledger no longer exists; rem:P6.S8.R09.ledger (2) no longer records an open bridge; superseded by the pass 2 request below. |
| P14_S2_k | P11_S1 (pass 1) | "eta-statement of res:P11.S1.R07" should cite res:P14.S2.R09.L5 | applied | Proof of res:P14.S2.R31h, paragraph "The eta-statement": now "(Eta) of res:P14.S2.R09.L5", as item (3) of res:P11.S1.R07.ledger says. |
| P14_S2_k | P13_S2_b (pass 1) | definition unit for the column datum / block data of the row-side family (R30ba) | not for this file | res:P14.S2.R30ba is in P14_S2_i; a new definition unit (about 45 declarations per the requester) needs a writer. |
| P14_S2_k | P14_S2_d (pass 1) | vocab (c) must stay a self-contained definition | already satisfied | (c) still defines realisation data, the ten conditions and "good"; only cross-references were sharpened. |
| P14_S2_k | P14_S2_f (pass 1) | order: R30ab, R30c, R31a, R31b, vocab, D15 come later in file order | not for this file | File order across P14_S2_f/i/j/k and P14_S4_a is for the chief editor (referee m10). |
| P14_S2_k | P14_S2_l (pass 1) | one resolution for shared open items (incl. H6, H7 of rem:P14.S2.R31e.ledger) | obsolete | rem:P14.S2.R31e.ledger has no H6/H7 any more (it now lists four component constructors of R31e.L10); cross-file coordination of the remaining open items is for the chief editor. |
| P14_S2_k | P14_S4_a (pass 1) | vocab (c) should cite D15 (B1), (B2) precisely | applied | (c): "record of D15 (B2)", CM conditions = "admissibility (B1)"; opening paragraph: rationality statement = D15 (B3) (checked: (B3) lists the nine conditions in the same order). |
| P14_S2_k | P6_S5_b (pass 2) | unit near res:P14.S4.D06 proving the Galois output (G1)-(G3) of conjRatLift5 | not for this file | New unit in P14_S4_a (needs a writer; entry point GlobalTheory.ConjRatLiftFive.conjRatLift5). Our rem:P14.S2.R31e.L1.ledger (4) stays open meanwhile. |
| P14_S2_k | P6_S8_d (pass 2) | Step 5 of R31d.L2: cite res:P6.S8.R09 (b) with rem:P6.S8.R09.standing (3); remove "bridge open" sentences | applied | Step 5 rewritten as an application of R09 (b) in the form of its first Lean root (standing (3)); the eight items are called hypotheses. Same request: item (2) of rem:P14.S2.R31e.L1.ledger (core_of_weak) no longer called an open sub-engine (Lean: projections), keeping that the core conditions are an unopened record (rem:P6.S5.R11.ledger). |
| P14_S2_k | P14_S2_d (pass 2) | vocab (c) must remain self-contained | already satisfied | As above. |
| P14_S2_k | P14_S2_f (pass 2) | order (carried forward) | not for this file | As above. |
| P14_S2_k | P14_S2_f (pass 2) | type_of_exportTie proved in R09.L6 (a); inputs_of_hypotheses, readPk_pin_exists proved in R19.L3 (2), (4) | already satisfied | rem:P14.S2.R31h.L3.ledger cites R09.L6 (a); Step 4 of the proof of R31e cites steps (2), (4) of R19.L3 with these LeanRefs; items H7, K1, K3 no longer exist. |
| P14_S2_k | P14_S2_h (pass 2) | exists_sStage_true now written in (S1) of R30.L2 (item H6 of R31d.L3 ledger) | already satisfied | rem:P14.S2.R31d.L3.ledger no longer has an H6 item; exists_sStage_true is written out in the proof of res:P14.S2.R31e.L9. |

## CHANGED RESULTS

res:P12.S8.R32 -- hypothesis on S_0 worded "a place above every place of L^+ dividing 2" (clarification; content as in the Lean HasTwo)
res:P12.S8.R32.L7 -- same clarification, "a place above every place of F dividing 2"

## LEFT FOR THE CHIEF EDITOR

1. P14_S2_k, res:P14.S2.R31d.L2 (statement), res:P14.S2.R31d (H1) and res:P14.S2.R31d.L3 assume "the ten statements of res:P6.S8.R09", listing analyticity and Flath's factorisation (res:A.6.6). As printed now, res:P6.S8.R09 assumes only res:A.6.1, A.6.2, A.6.3, A.7.1, A.7.3; ten is the number of published hypotheses of the formal statement (rem:P6.S8.R09.ledger (2)). No request; printed statements left unchanged. A phrase such as "the ten published hypotheses of the formal statement of res:P6.S8.R09" would remove the mismatch.
2. rem:P14.S2.R31e.L3.ledger still says the remaining unopened-record sub-engines are "items (1), (2) and (3)" of rem:P14.S2.R31e.L1.ledger. Item (2) is now only the unopened record of the core conditions, so the sentence remains true but could be harmonised.
3. Not for this job: the definition unit for the column datum (res:P14.S2.R30ba, P14_S2_i); the Galois-output unit near res:P14.S4.D06 (P14_S4_a); the file order of the definitions used by P14_S2_f (referee m10); one cross-file resolution of the shared open items (P14_S2_l request).
4. res:A.4.33 and res:A.7.13 still carry "numbers to verify in the primary text" in their proofs (Appendix A files, not edited).
5. Film check (memory rule "paper changes: check the film"): the R32/L7 change is wording only; the other changes are citations and cross-references.
