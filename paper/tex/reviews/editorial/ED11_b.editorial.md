# Editorial pass ED11_b (2 Dec 2026)

Files: P11_S4_b, P11_S4_c, P11_S5_a, P11_S5_b, P11_S5_c, P11_S5_d, P11_S5_e.
Changed: P11_S4_b, P11_S5_c, P11_S5_d, P11_S5_e (each with an "EDITORIAL, 2 DEC 2026" section appended to its evidence file). Unchanged: P11_S4_c, P11_S5_a, P11_S5_b.
Builds (`<key>_ed2`): all four changed files OK, 0 undefined control sequences, 0 multiply defined labels; every `\cref` target in the seven files exists in some section file.

## APPENDIX A CITATIONS

| file | entry | result |
|---|---|---|
| P11_S4_b | `res:A.4.46` (Carayol) | cited at the proof of `res:P11.S4.R05`, Step 1 (conjugation of lattices); the bibliographic reference is dropped. Hypotheses checked: the ring is `O_i`, a complete DVR (conventions of the file); equal traces on `G_E` (first half of Step 1); `rho_{i,pi}` residually absolutely irreducible by (RI). The text now says "applied to the complete discrete valuation ring O_i"; the Lean declaration is for every DVR, as the entry records. |
| P11_S5_d | `res:A.5.35` (Minguez, stable range) | cited at the proof of `res:P11.S5.R10b.L3`, step (c) (PLi); the bibliographic reference is dropped. Hypotheses checked: `E_w` non-archimedean; `r < t` from `r+5 <= t`; `mu_w` smooth unitary, which is a clause of the reading (`ReadAt.mu_ok`) and is now stated in the text (it was not said before); `S_{i,w}(sigma)` irreducible unitarisable; theta pair from (b). The Lean application (`pairLift_of_howeDuality_bernstein_alt`) passes exactly these arguments. No hypothesis is added to `res:P11.S5.R10b`. |

## REQUESTS

| file | from | request in a few words | disposition | note |
|---|---|---|---|---|
| P11_S4_b | P3_S4_b p1 | cite `res:P3.S4.R09a` (b) for `V_D`; may cite it for `c_{w,j}` | applied | `res:P11.S4.R05.D1` (b) cites it for the avoided places; the "Norm choices" paragraph mentions the maps `c_{w,j}` (not used here). |
| P11_S4_b | P11_S2_a p1 | roots `holds_all_alt`, `fam_jointBCD_closed_alt` belong to unit R04 | not for this file | Lean line of `res:P11.S2.R01` / blueprint. `holds_all_alt` is already on the Lean line of `res:P11.S4.R04a.L7` (P11_S4_c). |
| P11_S4_b | P11_S4_c p1 | point `rem:P11.S4.R04.D1.ledger` to (AJ1)--(AJ3) | applied | The remark also now points to (GP1)--(GP18) of `res:P11.S5.R11.D1`, to `res:P11.S5.R07b.D2` (b), (c); its sentence "not unfolded in this paper" is narrowed to the inner notions of provision 41 and conclusion 42. |
| P11_S4_b | P11_S5_a p1 | column data `JointCond_H0Wall` now reconstructed in `res:P11.S5.R02.L2` (c) | applied | Sentence added to `rem:P11.S4.R04.ledger` (3); the rest of the hub theorem stays open in the ledger. |
| P11_S4_b | P11_S5_b p1 | unfold the split list of L6; split-shape bound as a lemma | needs a writer | Entry points: `GlobalTheory.NLink.splitPrime_hyps_alt`, `Formalism.MainNotions.EmbeddingTypes.admitted`, `GlobalTheory.T.admG2_of_setup_jumps`, `GlobalTheory.T.admG5_of_setup`. |
| P11_S4_b | P14_S2_b p1 | unfold provision 41, conclusion 42, Z, residual irreducibility, linked inputs in (U1) | needs a writer | Done in part: (U1) of `res:P11.S4.R04.D1` now names the clauses of both conclusions in the terms of `res:P14.S2.R05i` (read from `CoreNormFacts`, `provisionFirst`, `Conclusion2`); residual irreducibility is (GP5) of `res:P11.S5.R11.D1`. The inner notions remain: `SumRepresentations.At.provisionFortyOne`, `At.Conclusion42`, `At.ConclusionZ`. Linked inputs do not occur in this file. |
| P11_S4_b | P3_S4_b p2 | same as p1 (`V_D`, `c_{w,j}`) | applied | Same edit. |
| P11_S4_b | P11_S2_a p2 | same as p1 (roots) | not for this file | As above. |
| P11_S4_b | P11_S5_b p2 | `res:P11.S5.R04.L3` could cite lemmas once ledger (3), (4) are resolved | needs a writer | Ledger items (3), (4) are still open; resolving them is the writer's task named in the next row. |
| P11_S4_b | P11_S5_b ref2 | state split (G2), (G5) as lemmas for every `l` outside `{g_0,g_1}` | needs a writer | Same entry points as the P11_S5_b p1 row. |
| P11_S4_b | P11_S5_c ref2 | "(G2a)" used in `res:P11.S5.R07.L5` but not defined in R04.D1 (h) | applied | Carried out in P11_S5_c: L5 now takes (G2a) from `res:P11.S5.R07b.D2` (c) (checked against `UpperTheory.GalS.G2a`). |
| P11_S4_c | P11_S2_a p1 | roots belong to unit R04 | not for this file | `holds_all_alt` already on the Lean line of `res:P11.S4.R04a.L7`; `fam_jointBCD_closed_alt` is on no Lean line of this job; moving roots is a Lean-line/blueprint matter. |
| P11_S4_c | P11_S2_a p2 | same | not for this file | As above. |
| P11_S5_a | P11_S4_b p1 | its citation of ledger (3) stays valid | already satisfied | P11_S5_a no longer cites `rem:P11.S4.R04.ledger` at all (obsolete). |
| P11_S5_b | P11_S5_c p1 | keep the remark that the proofs of R03a.L2--L4 avoid (U3) and the unit property | already satisfied | File not edited. |
| P11_S5_b | P11_S4_b p2 | citations of ledger (3), (4) stay valid | already satisfied | Checked: `rem:P11S5R04-ledger` cites items (3), (4) correctly. |
| P11_S5_c | P14_S4_b p1 | R07 ledger cites `rem:P14.S4.R12a.ledger` | already satisfied | The ledger is now `res:P11.S5.R07.rem` (c) and cites `res:P14.S4.R12a.L3` (obsolete). |
| P11_S5_c | P14_S4_b p2 | four ties at members proved in `res:P14.S4.R12a.L3` | already satisfied | Already cited in `res:P11.S5.R07.rem` (c). |
| P11_S5_c | P3_S4_a ref2 | cite `res:P3.S4.R01e` (X6)(vii) for "base change"; (b) omits NTypes fields | applied | `res:P11.S5.R07.D1` (c) cites (X6)(vii); (b) points to (X6)(iv) for the further components. The claim of `res:P11.S5.R07.L2` remains true. |
| P11_S5_d | P14_S2_b p1 | unfold provision 41, conclusion 42, Z, residual irreducibility, linked inputs in R10b.Scope | needs a writer | Linked inputs are already at one level in Scope (ii); the rest as in the P11_S4_b row (same entry points). |
| P11_S5_d | P14_S2_b p2 | linked inputs now proved in `res:P14.S2.R05i.L1` (1); Step 5 of the ledger | applied | Scope (ii) corrected (existence under (O) is forced, `res:P14.S2.R05i.L1` (1)); the Step 5 part was already satisfied (cites `res:P14.S2.R05i.L2`). |
| P11_S5_e | P11_S1 p1 | (D) of R12 at built points: cite `res:P11.S1.R12.L1` with its ledger | applied | Added in `res:P11.S5.R11.rem` (ii), for (GP13). |
| P11_S5_e | P11_S4_b p1 | ledger (3) unchanged | already satisfied | Citation in the proof of R11, item (11), is valid. |
| P11_S5_e | P11_S5_c p1 | open step of `res:P11.S5.R07b.ledger` needs unfoldings | already satisfied | Obsolete: the unfoldings are now in `res:P11.S5.R07b.D2` (c). |
| P11_S5_e | P11_S4_b p2 | ledger (3), (4) remain valid | already satisfied | As above. |
| P11_S5_e | P14_S2_b p2 | (resolved since pass 1) | already satisfied | Nothing to do. |
| P11_S5_e | P11_S5_c ref2 | (GP2), (GP14) unfolded in R07b.D2; R11 depends on the open step of `res:P11.S5.R07b.ledger` | applied | `res:P11.S5.R11.D1.rem` updated for (GP2) and for the components in R07b.D2 (c); (GP14) is NOT unfolded in R07b.D2 (request inaccurate), so it stays in the list, with a pointer to the proof of `res:P11.S5.R07b.L4` for its two used contents. Step 2 of the proof of R11 now records the open step (`res:P11.S5.R07b.ledger`). |

Totals: 27 requests; applied 9, already satisfied or obsolete 9, needs a writer 5, not for this file 4.

## CHANGED RESULTS

res:P11.S4.R04.D1 -- (U1) names the clauses of the first conclusion (provision 41, unramified cuspidal slot condition, conclusion 42) and of the second ((G5), (G6) of R07b.D2 (c), conclusion Z); wording only, read from `CoreNormFacts`, `provisionFirst`, `Conclusion2`.
res:P11.S5.R07.L5 -- the reference for (G2a) is corrected from R04.D1 (h) to R07b.D2 (c); content unchanged.

(Citations only, statements unchanged: `res:P11.S4.R05.D1` (b), `res:P11.S5.R07.D1` (b), (c).)

## LEFT FOR THE CHIEF EDITOR

1. Writer tasks (Lean entry points in the table): (a) the split list of `res:P11.S4.R04.L6` and lemmas for split (G2), (G5) at every local index with `l` outside `{g_0, g_1}` (would let `res:P11.S5.R04.L3` drop `rem:P11S5R04-ledger`); (b) the inner unfolding of provision 41, conclusion 42 and conclusion Z, requested for `res:P11.S4.R04.D1` (U1) and `res:P11.S5.R10b.Scope`.
2. Burnside's theorem is still cited by name and a bibliographic reference in the proof of `res:P11.S4.R04.L1`, item (G3) (Lang, Algebra, XVII, Cor. 3.4), and by name in the statement of `res:P11.S5.R07.L5`. Appendix A now has `res:A.4.45` (Burnside over a field, `span_mat_eq_top_of_absIrrSub`), which was not in the lists of this job; a later pass may cite it (both uses are over a field, the residue field `k_i`).
3. Naming: `res:P11.S5.R10b.L4` calls the conjunction "provision 41, the unramified cuspidal slot condition and conclusion 42" "the first provision of the sum of representations", while (U1) of `res:P11.S4.R04.D1` and (GP3) of `res:P11.S5.R11.D1` call it "the first conclusion", and (GP3) uses "first provision" for provision 41 alone. A uniform name would help the reader of `res:P14.S2.R05i`.
4. The brief for P11_S5_c refers to `res:P11.S5.R07.ledger`, which no longer exists (now `res:P11.S5.R07.rem` (c)).
5. The roots `GlobalTheory.JumpStatement.holds_all_alt` and `GlobalTheory.HTW.RecS.fam_jointBCD_closed_alt` on the Lean line of `res:P11.S2.R01` (P11_S2_a request): a Lean-line/blueprint decision.
