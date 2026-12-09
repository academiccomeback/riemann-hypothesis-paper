# ED11_a editorial pass, 2 Dec 2026

Files: P11_S1, P11_S2_a, P11_S2_b, P11_S2_c, P11_S2_d, P11_S2_f, P11_S3_a, P11_S3_b, P11_S3_c, P11_S3_d.
Changed section files: P11_S1, P11_S2_a, P11_S2_d, P11_S3_a, P11_S3_d (each with a section "EDITORIAL, 2 DEC 2026" appended to its evidence file). Not changed: P11_S2_b, P11_S2_c, P11_S2_f, P11_S3_b, P11_S3_c.
Builds (`build_section.py ... --name <key>_ed2`): all five OK, 0 undefined control sequences, 0 multiply defined labels; every new `\cref` target exists in a section file (`res:A.11.8`, `res:P14.S2.R09.L10`, `res:P14.S2.R09.ledger`, `res:P3.S4.R01e.ledger`, `res:P11.S4.R04a.L7`, `res:P11.S2.R17.L5`).
No list C in any brief of this job.

## APPENDIX A CITATIONS

| file | entry | result |
|---|---|---|
| P11_S1, P11_S2_a, P11_S2_b, P11_S2_c, P11_S2_f, P11_S3_a, P11_S3_b, P11_S3_c | none assigned | none |
| P11_S2_d | `res:A.11.8` (graded commutativity of the cup product of 1-cocycles) | cited in the proof of `res:P11.S2.R17.L1`, (BK5), step (b) "Comparison of cup products" (line 45), with the pairing named: Λ/ϖ^kΛ × Λ'/ϖ^kΛ' → L(1)/O(1) induced by ϖ^{-k}P. The hypotheses hold there: G_K profinite, discrete modules, discrete values (O open in L), the pairing is well defined because P(Λ,Λ') ⊆ O; "coboundary modulo O(1)" is the entry's coboundary of a continuous (= locally constant) cochain. The swapped cochain of the entry is the one formalized in `GlobalTheory.T.finite_level_cup_swap_coboundary_iff`. No reference to drop. |
| P11_S3_d | `res:A.11.8` | cited in the proof of `res:P11.S3.R14.L5`, clause (W4) (line 171), with the pairing named: M_0 × T' → (K/O)(1) induced by V × V' → K(1); the NSW reference (Ch. I, §4) dropped, as the entry carries it. Hypotheses: D_w profinite, M_0 discrete, T' an O-lattice, values discrete, pairing equivariant and continuous; the cochain (g,h) ↦ ⟨g z(h), π_1σ(g)⟩ of (W4) is the entry's β∪'α with α = z, β = π_1∘σ, and the conclusion used (the classes are negatives) is the entry's. |

Cited: 2 pairs. Not cited: 0.

## REQUESTS

| file | from | request in a few words | disposition | note |
|---|---|---|---|---|
| P11_S1 | P3_S4_a (pass 2) | (X6) "not unfolded there"; drop Ledger rows of `res:P3.S4.R01e.ledger` | applied | line 389: "which are not unfolded there (...)" replaced by "where it is stated in full, partly through the notions of the present proof (\cref{res:P3.S4.R01e.ledger})". Checked P3_S4_a: (X6) lists the automorphic record and cites (AR1)--(AR5) of this proof; the remark R01e.ledger is a completeness remark. The Ledger tables of P14_S2_e, P14_S2_i, P16_S15 are other files. |
| P11_S1 | P14_S2_f (pass 2) | R07.ledger item (3): etaJ_join, etaJ_join_closed, T.etaJ_local_compatibility_alt now proved in `res:P14.S2.R09.L10` | applied | last sentences of `res:P11.S1.R07.ledger` now say (1)--(3) are proved in `res:P14.S2.R09.L10` (ledger item (c)); (3) in that form is item (2) of the proof of `res:P14.S2.R09.L5`. The three declarations are on the \Lean line of L10; sigs read, they match (1), (2), (3). |
| P11_S1 | P3_S4_a (referee 2) | same as pass 2 (line 389, Ledger rows) | applied | same edit as the first row. |
| P11_S2_a | P11_S4_b (pass 1) | no unit for local Theorems B (320) and C (25); tracing pass needed | obsolete | superseded by the pass-2 request of the same editor: `res:P11.S4.R04.L4`, `L7`--`L10` (P11_S4_b) now decompose B and C; `rem:P11.S4.R04.ledger` records the remainder honestly. |
| P11_S2_a | P11_S4_c (pass 1) | remark after `res:P11.S2.R01` should cite `res:P11.S4.R04a.L7` for the jump conditions | applied | line 239: the jump conditions are stated and proved in `res:P11.S4.R04a.L7` (its \Lean line holds `GlobalTheory.JumpStatement.holds_all_alt`, the second-to-last declaration of R01's \Lean line); the joint parameter conditions (`GlobalTheory.HTW.RecS.fam_jointBCD_closed_alt`, concluding `JointParametersHubConditions`, on the \Lean line of `res:P11.S4.R04.D1`) remain "stated and used in R04". |
| P11_S2_a | P11_S4_b (pass 2) | inner Wach-arc admissibility, alternating arc lifting, Wach-lattice Steps I--III remain for a Part XI section 2 reconstruction | needs a writer | one task for all of Part XI section 2 (see LEFT FOR THE CHIEF EDITOR); several hundred declarations, not short. |
| P11_S2_b | P11_S4_b (pass 1) | local Theorems B and C | obsolete | as above. |
| P11_S2_b | P11_S4_b (pass 2) | inner pieces of B and C | needs a writer | same single task. |
| P11_S2_c | P11_S4_b (pass 1) | local Theorems B and C | obsolete | as above. |
| P11_S2_c | P11_S4_b (pass 2) | inner pieces of B and C | needs a writer | same single task. |
| P11_S2_d | P11_S4_b (pass 1) | local Theorems B and C | obsolete | as above. |
| P11_S2_d | P11_S4_b (pass 2) | inner pieces of B and C | needs a writer | same single task. |
| P11_S2_d | P11_S5_b (referee 2, optional) | state `res:P11.S2.R17.L6` for all finite extensions, not a good triple | applied | Lean confirms: `UpperTheory.N.TwistK.tbe_all` gives `TBe` (same three clauses as `TBeAt`) for every K, LL : FinExt l with O = OL LL, under the same hypotheses (admitted, Conclusion5) as the first root `GlobalTheory.T.weight_good_reduction_at_prime`, which needs `Good K s LL`. The printed proof uses no goodness and stays complete. tbe_all appended to the \Lean line; one sentence in the proof. Listed under CHANGED RESULTS. |
| P11_S2_f | P11_S4_b (pass 1) | local Theorems B and C | obsolete | as above. |
| P11_S2_f | P11_S4_b (pass 2) | inner pieces of B and C | needs a writer | same single task. |
| P11_S3_a | P11_S3_d (pass 1) | align hypotheses of `res:P11.S3.R05` with `adm51` | not for this file | R05 is in P11_S3_c (already satisfied there, see below). |
| P11_S3_a | P11_S5_d (pass 1) | ν(ℓ) of R01/R03 vs page exponent ν of the host | applied | a sentence added to item (3) of `rem:P11.S3.R01.conv`: ν(ℓ) is not the page exponent \pg (macros: \pg = \nu), which is printed without an argument and occurs in Part XI only in sections 4 and 5. No rename (see LEFT FOR THE CHIEF EDITOR). |
| P11_S3_a | P11_S5_d (pass 2) | the clash stands | applied | same edit. |
| P11_S3_b | P11_S3_d (pass 1) | R05 vs `adm51` | not for this file | R05 is in P11_S3_c. |
| P11_S3_b | P11_S5_d (pass 1) | ν clash | not for this file | ν does not occur in P11_S3_b. |
| P11_S3_b | P11_S5_d (pass 2) | ν clash | not for this file | as above. |
| P11_S3_c | P11_S3_d (pass 1) | align hypotheses of `res:P11.S3.R05` with `adm51` | already satisfied | R05 (b) is now conditional on an idempotent choice datum (`res:P11.S3.R05.L7`, supplied by the good congruence objects (N15) = `adm51`), its \Lean line holds `Norm.design_normalized_of_admitted` (sig: adm51 → π ∈ Z → InertiaElementIdempotentChoice (rN …) π) and `normalized_ring_data` (sig: NormAt, charpoly coefficients in T (G1), residual span (G3), IdemHyp (Id), DistinctEigenvalueCornerPerturbation (Co)), matching (a)--(c); `res:P11.S3.R14.L4` cites R05 (b) with (N15). |
| P11_S3_c | P11_S5_d (pass 1) | ν clash | not for this file | ν does not occur in P11_S3_c. |
| P11_S3_c | P11_S5_d (pass 2) | ν clash | not for this file | as above. |
| P11_S3_c | P11_S5_c (referee 2) | (J4) of `res:P11.S3.R05.L7` has the cyclotomic clause; `IdempotentChoiceProperties` of (G5) has only the inertia clause | already satisfied | (J4) is faithful to `GoodCongruenceObjects` (src read: inertia clause and χ_cyc(g0) = 1 + ℓ^{s0}u, u a unit) and to `InertiaElementIdempotentChoice`; `res:P11.S5.R07b.D2` (G5)(3a) now states that of (J4) only the inertia clause is required. Nothing to change here. |
| P11_S3_d | P11_S5_d (pass 1) | ν clash | not for this file | ν does not occur in P11_S3_d; note added in P11_S3_a. |
| P11_S3_d | P11_S5_d (pass 2) | ν clash | not for this file | as above. |

Totals: 27 requests; applied 7; already satisfied 2 + obsolete 5 = 7; needs a writer 5 (one task, listed in five files); not for this file 8.

## CHANGED RESULTS

res:P11.S2.R17.L6 — hypothesis "the good triple (K, s, L) as in R17.L5" replaced by "a finite extension K of Q_ℓ and a coefficient pair (L, O)" (good triples kept as an example); conclusions (a)--(c) unchanged; `UpperTheory.N.TwistK.tbe_all` appended to its \Lean line.

## LEFT FOR THE CHIEF EDITOR

1. Local Theorems B and C (P11_S4_b requests, five files): one writer task, if a deeper reconstruction is wanted. Lean entry points, from `rem:P11.S4.R04.ledger`: Theorem B: `GlobalTheory.TheoremBAdm.admissible_ranks_of_CMDatum` (with `classSplitting_along_arcs_of_admissible`, `crystallineUniversalPart_caseA`, `wachRelayLemma_arcCoordinateHypotheses`), `Formalism.MainNotions.N.FrobeniusPowerSeries.arc_setup_theorem`, `kappa_le_of_alternating`, `kappa_le_of_single_thick`, `Formalism.MainNotions.N.FrobeniusPowerSeries.arc_proposition_alternative`; Theorem C: `LocalLemmasFromLiterature.local_lemmas_of_literature`, `Asm.frobenius_lift_lemmas_of_admitted`, `Asm.lemmaGs_rec`, `dual_lemma_of_admitted`, `DLev.lemmaDN0_L`, `LocalLengthBound.steps6_of`, `Asm.rhoLift_of_Adm` (prefix `Formalism.MainNotions.RamifiedCoefficientChains.` / `Formalism.MainNotions.N.Pv.` as printed in P11_S4_b). The open items are already recorded honestly in P11_S4_b; nothing in the P11_S2 files claims otherwise.
2. ν(ℓ) versus the page exponent \pg: only a disambiguating sentence was added (P11_S3_a). A real separation needs either a rename of ν(ℓ) (it also occurs as ν(ℓ), ν(q), ν(d) in P11_S4_a, P11_S4_b, P11_S4_c, P11_S5_a, P11_S5_b, P11_S5_d) or a change of the \pg macro (macros.tex, outside editorial reach); P11_S5_d already separates them in its conventions.
3. `res:P11.S2.R17.L6` now holds for any finite K and coefficient pair: P11_S5_b (proof of `res:P11.S4.R04.L2`-type step at line 255, "the proof of that lemma does not use that the triple is good …") could cite it directly now; its present wording stays correct. Generated tables that list Lean roots (P16_S13_a, line 2330) keep the same first root; regenerate if they list all roots. Per the project rule, a statement change is to be checked against any finished video of Part XI.
4. The P3_S4_a request also covers Ledger rows in P14_S2_e, P14_S2_i and P16_S15 / Appendix D (other files).
5. The overfull boxes reported by the builds (P11_S1 max 33pt, P11_S2_a 15pt, P11_S3_a 21pt) are outside the edited sentences.
