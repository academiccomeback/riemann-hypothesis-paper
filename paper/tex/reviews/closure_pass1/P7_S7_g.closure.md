# Closure report: P7_S7_g (unit P7.S7.R13, Local Theorem I)

File: `paper/tex/sections/P7_S7_g.tex`. Build `--name P7_S7_g_close`: OK, 31 pages (was 28), 0 undefined control sequences, 0 multiply defined labels, 54 undefined references (all to labels of other files listed in `label_index.tsv`), 10 overfull boxes > 10pt (max 93pt, a pre-existing Lean line). Ledger remarks: 1 before (5 items), 1 after (3 items).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P7.S7.R13.Ledger | (L1) proof of L9 (harmonic decomposition of the two-letter model with denominators p^{E_h}; lattice functor comparison) | (5) still open | kept as new item (L1), rewritten to state exactly what is missing (construction of in_l, pr_l and the lattice functor comparison); entry points with sizes |
| res:P7.S7.R13.Ledger | (L2) inputs (T) and (O) of L11 (tensor decomposition along Top; order bound R_e(lambda°) in w^{-2n'c} HL(src e)) | (4) real argument | proofs written at the end of the proof of L11 from P7.S7.R40.L1(a),(e), L2(a),(b), L3, L4: multiplication map and weight-0 letters for (T); per-letter inclusion w^{-l} nabla(lambda; h Pi) in nabla(lambda; h) (first-row degree of bideterminants), hence w^{-E}HL_e in HL(src e) and w^{-E}HL(tgt e) in HL_e, and A(lambda)-E <= 2n'c, for (O) |
| res:P7.S7.R13.Ledger | (L3) proof of L12 (cloud maps) | (5) still open | kept as new item (L2) |
| res:P7.S7.R13.Ledger | (L4) (F3), (F4), (F5) of L17 | (4) real argument (explicit estimates) | proofs written in the proof of L17 (further consequences (i)-(vi) of (I); (F3) with Xi^flat satisfying (I)(C_0,C_H^o); (F5) by Bernoulli; (F4) by q(l) >= (1-theta)theta^l and the window ratio bound) |
| res:P7.S7.R13.Ledger | (L5) proof of L24 (discharge of the admissibility hypothesis (A)) | (5) still open | kept as new item (L3), noting that its inputs include fields of the formal packages of P7.S7.R40 not established in the paper |

## CHANGED OR ADDED RESULTS

(none: no printed statement was changed and no numbered result was added; proofs of L11 and L17 were completed)

## STILL OPEN

res:P7.S7.R13.Ledger -- three items:
- (L1) Lemma res:P7.S7.R13.L9: construction of the maps in_l, pr_l (sum in_l pr_l = id) on the two-letter model and the lattice functor comparison (p^{E_h} pr_l and p^{E_h} in_l respect the lattices of sections attached to every family of O-lattices). Lean: `Formalism.MainNotions.flipOneThree.Pf.lattice_maps_of_functor_comparison` (121 lines), `...Pf.functor_comparison_of_single_weight_facts` (dom 20), `...Pf.single_weight_of_model_identification` (dom 197), `...Pf.model_identification_of_explicit_map`, `...Pf.tiePsi_of`, `...Pf.explicit_map_onto_two_letter_space`, `...Pf.two_letter_lattice_gauss_inverse`; about 2,500 lines.
- (L2) Lemma res:P7.S7.R13.L12: construction of the cloud maps in, U_b, L_a and exponents omega_b. Lean: `...Pf.cloud_maps_of_contraction` (dom 106), `...Pf.contraction_of_pairing_GL` (dom 216), `...Pf.qPh_proved`, `...Pf.restCloudMaps_of` (dom 26), `...Pf.cloudIso`; about 4,200 lines.
- (L3) Lemma res:P7.S7.R13.L24: discharge of (A) ((A1) from the closed form of Local Theorem A and the threshold/instance clauses, (A2) from the extended window theorem, (A3) from the kappa-share bound of the extension); also rests on the extended closed form of the column-system theorem and the extremal projector statement (fields of the packages of P7.S7.R40, not established in P7_S7_e). Lean: `Formalism.MainNotions.G.first_theorem_admitted_closed` (dom 319), `...G.extended_windows_theorem`, `...G.Joints.bad_share_of_extension_proposition`, `...G.Joints.kappa_share_bound_of_extension`, `...G.Joints.bad_share_bound_of_extension`, `...G.tool_statements_hold`; about 4,000 lines.

## APPENDIX A REQUESTS

None.

## REQUESTS TO OTHER FILES

- P7_S7_e.tex (res:P7.S7.R40.R2): item (L3) of res:P7.S7.R13.Ledger depends on the extended closed form of the column-system theorem and on the extremal projector statement listed in the ledger of P7.S7.R40; if those are closed there, item (L3) here should be revisited.

## EDITORS' ITEMS

- Evidence, disagreement 3 (blueprint circularity between the R40 packages and R13): dismissed, blueprint-only; the paper's P7.S7.R40.R1 already records which package fields belong to other units.
- Evidence, disagreement 4 (`tool_statements_hold` listed as a root of the definition unit R01): dismissed, blueprint-only.
