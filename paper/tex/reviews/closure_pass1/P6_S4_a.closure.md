# Closure report: P6_S4_a (units P6.S4.R02, P6.S4.R02a, P6.S4.R03, P6.S4.R04)

Closing editor, job P6_S4_a, 2026-11-30. Build: `P6_S4_a_close`, 33 pages (26 before), 0 undefined control sequences, 75 undefined references (all to labels of other files present in `label_index.tsv`), 13 overfull boxes (max 69pt). Ledger remarks: 4 before, 2 after.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P6.S4.R02.ledger | (1) F1-F3: finite dimension, metrics, parameter spanning, independence (`GlobalTheory.EvenMetric.finDim_and_metEx`, `GlobalTheory.EvenOnto.eig_parOfVal_indep`) | (5) STILL OPEN | Ledger item (i) rewritten with entry points and size |
| rem:P6.S4.R02.ledger | (2) F4-F5: parameter bound, adjoint vector with transferred parameter (`parBound_of_rapidDecay`, `UpLift.upSpan_upAdj`, `upPar_of_transfer`, `ZetaNeProof.zetaNe_of_real`, `upNe_of_heckeForm`, `stepUp`) | (5) STILL OPEN | Ledger item (i); parallel to the untwisted chain but the stage objects differ (not citable) |
| rem:P6.S4.R02.ledger | (3) F6: L-values and injectivity of chain parameter (`GlobalTheory.EvenOnto.chainL_and_inj`) | (5) STILL OPEN | Ledger item (i) |
| rem:P6.S4.R02.ledger | (4a) self-duality, stabilisers, congruence subgroups of the scaled lattice (L4 (a)) | (3) routine | argument written in two sentences + pointer `GlobalTheory.T.polarisationTwist_lattice_selfDual_same_stabilisers` |
| rem:P6.S4.R02.ledger | (4b) clauses of principal congruence subgroups (L4 (a)) | (3) routine | one sentence + pointer `GlobalTheory.T.congruenceSubgroup_level_member_clauses` |
| rem:P6.S4.R02.ledger | (4c) change-of-lattice law (L4 (b)) | (3) routine | one sentence + pointer `GlobalTheory.T.selfDualLattice_changeOfLattice_laws` |
| rem:P6.S4.R02.ledger | (4d) identification of the top coefficient system (L6) | (4) real argument | proof of res:P6.S4.R02.L6 written following `GlobalTheory.CoreOnto.topCols` |
| rem:P6.S4.R02.ledger | (5a) C2 pre-steps along the core chain (`GlobalTheory.T.core_chain_pre_steps_exist_of_depth_congruence`, `dependence_fixed`) | (4) real argument | new lemma res:P6.S4.R02.L7 with a structured proof (exchange, parameters, coset vector, dependence fixing, coefficient support) |
| rem:P6.S4.R02.ledger | (5b) C3 every pre-step extends to a step | (5) STILL OPEN | Ledger item (ii) (archimedean theta correspondence) |
| rem:P6.S4.R02.ledger | (5c) C4 rapid decay of values | (2) classical | cited res:A.6.3 + pointer |
| rem:P6.S4.R02.ledger | (5d) C5 exchange laws | (3) routine | sentence + pointer `GlobalTheory.T.adjointExchange_laws_thetaHeisenberg` |
| rem:P6.S4.R02.ledger | (5e) C6 models at the core nodes | (1) written elsewhere | cited res:P6.S9.R06.L2 (b) |
| rem:P6.S4.R02.ledger | (5f) C7 K-finite vectors in the span of intertwiner values | (5) STILL OPEN | Ledger item (ii) |
| rem:P6.S4.R02.ledger | (6) no defining unit for grid, Weil and volume data | (5) STILL OPEN | res:P6.S6.R08 (b) cited for the fuller description; Ledger item (iii) |
| rem:P6.S4.R02a.ledger | (1) theta-integrality clause of theta compactifications (L2, L3) | (2) classical, proved from scratch in the Lean | proofs of L2, L3 state the formalization's construction (theta constants; normalised blow-up) with pointers `GlobalTheory.SiegMinTop.minSt5`, `GlobalTheory.PoincTop.poinSt`; "theorem numbers to be verified" removed |
| rem:P6.S4.R02a.ledger | (2) placement of the root `GlobalTheory.SW.level_theta_span` | (3) no mathematical content | remark retitled "The Lean line of res:P6.S4.R02a" (label kept); blueprint request below |
| rem:P6.S4.R03.ledger | L3 extremal vectors (`GlobalTheory.IoExtremal.ioExt`, 67 declarations) | (4) real argument | proof of res:P6.S4.R03.L3 written (equivariance, weight of Delta_j, highest-weight argument) |
| rem:P6.S4.R03.ledger | L4 unfolding identity (`GlobalTheory.LiftUnfold.integral_theta`) | (3) routine | class-sum unfolding written + pointers |
| rem:P6.S4.R03.ledger | L5 values at extremal vectors in the span of theta series (`GlobalTheory.AdSpan.value_mem_span`, about 990; theta-span theorem 982; kernel identity 782) | (5) STILL OPEN | Ledger item (i) rewritten with the chain of the formal proof |
| rem:P6.S4.R03.ledger | tie condition of the family laws not unfolded | (3) routine | tie unfolded in words; sentence that the family laws are not used |
| rem:P6.S4.R03.ledger | no defining unit for real data | (5) STILL OPEN | Ledger item (ii) (model laws 21 clauses, theta-pair laws 7 clauses) |
| rem:P6.S4.R04.ledger | L2 finite-place construction of the vacuum vector | (4) real argument | proof of res:P6.S4.R04.L2 written (construction, K(Z)-invariance, support) |
| rem:P6.S4.R04.ledger | L2 real-place invariance (`GlobalTheory.VacuumSplitReal.vacuum_fixed`) | (4) real argument | eigencharacter computation written |
| rem:P6.S4.R04.ledger | L3 frame verifications (`GlobalTheory.Core.Rk.SumBox.box_sum_target`) | (3) routine | formalization's choice of s_B, L_B stated + pointers |
| rem:P6.S4.R04.ledger | L4 product identity (doubling see-saw) | (2) classical, proved in the Lean | sentence + pointer `GlobalTheory.T.doublingMap_thetaIdentity_any_weilData` |
| rem:P6.S4.R04.ledger | L4 density of doubled theta functions | (4) real argument | new lemma res:P6.S4.R04.L8 (a) |
| rem:P6.S4.R04.ledger | L4 averaging lemma for Weil representations | (4) real argument | new lemma res:P6.S4.R04.L8 (b) |
| rem:P6.S4.R04.ledger | L7 integration formula over U(A)_inf K(Z), height one | (3) routine | argument sentence (as in res:P6.S6.R42a.L2) + pointer |
| rem:P6.S4.R04.ledger | L5 passage from res:P4.S3.R14 to Siegel-Weil sections (`res_killed'`, eight leaves) | (4) real argument | structured proof in five steps with pointers |
| rem:P6.S4.R04.ledger | L6 uniform moderate-growth bound | (3) routine | clause made explicit in the doubling hypothesis; Cauchy-formula iteration + pointer |
| rem:P6.S4.R04.ledger | discharge of the simple-pole and Euler product hypotheses | (1) written elsewhere | cited res:P6.S4.R05.L2 (iii), res:P6.S4.R05.L1 |
| rem:P6.S4.R04.ledger | conventions for the Euler factors of L^S and d^S | (3) routine | kept as a note in the retitled remark "The hypotheses of res:P6.S4.R04" (label kept) |

## CHANGED OR ADDED RESULTS

- res:P6.S4.R02.L7 - added: pre-steps along the core chain (Weil datum with characters chi'_iota, up-pair parameters, vacuum vector spherical off S_0, Fock vectors fixed by K_iota x K_{iota+1}, coefficient support in U_inf K_iota, exchange with omega_iota and dependence); Lean PreOK under Gap with DepFixed discharged.
- res:P6.S4.R04.L8 - added: (a) the doubled theta functions span a Heisenberg-stable space of theta functions, uniformly dense among theta functions for (A + (-A), W); (b) averaging: vanishing of averaged Weil values at 0 passes from a Heisenberg-stable space to its uniform limits.
- res:P6.S4.R04 - changed (definition only): the doubling hypothesis, defined in the Hypotheses paragraph, now spells out the clause of locally uniform moderate growth (Lean EisRegularAt inside ResidueKilled.DM); printed statement text unchanged.
- res:P6.S4.R04.L5 - changed (definition only): same change of the doubling hypothesis it assumes.
- res:P6.S4.R04.L6 - changed (definition only): same change of the doubling hypothesis it assumes.
- res:P6.S4.R03 - changed (definition only): the family laws in its hypothesis "R is a family" now unfold the tie condition (Lean FamTie); printed statement text unchanged.
- res:P6.S4.R03.L3 - changed (definition only): same unfolding of the family laws in its hypotheses.

## STILL OPEN

- rem:P6.S4.R02.ledger (i): properties (F1)-(F6) of even chains used in res:P6.S4.R02.L2; entry point `GlobalTheory.EvenOnto.even_surjective_of_representatives` (98 dominated declarations) with inputs `GlobalTheory.EvenMetric.finDim_and_metEx`, `GlobalTheory.EvenOnto.eig_parOfVal_indep`, `GlobalTheory.EvenOnto.parBound_of_rapidDecay`, `GlobalTheory.EvenOnto.UpLift.upSpan_upAdj`, `GlobalTheory.EvenOnto.upPar_of_transfer`, `GlobalTheory.EvenOnto.ZetaNeProof.zetaNe_of_real`, `GlobalTheory.EvenOnto.upNe_of_heckeForm`, `GlobalTheory.EvenOnto.stepUp`, `GlobalTheory.EvenOnto.chainL_and_inj`; arguments parallel to P6.S3.R02/R03a/R04/R05 and P6.S6.R42a.L1-L7 for different stage objects.
- rem:P6.S4.R02.ledger (ii): inputs (C3) and (C7) of res:P6.S4.R02.L5; `GlobalTheory.EvenOnto.StepExists.stepEx`, `GlobalTheory.ItOnto.kfinSpan_le_span_it` (8 dominated); both on the archimedean theta correspondence shared with res:P6.S3.R03 (order of 10^4 declarations).
- rem:P6.S4.R02.ledger (iii): no unit lists all axioms of grid data, their Weil data and volume data (`GlobalTheory.ChiGrid.GridData`, `GridData.Weil`, `GlobalTheory.FunObj.Vol`); the undescribed axioms are unused hypotheses.
- rem:P6.S4.R03.ledger (i): res:P6.S4.R03.L5; `GlobalTheory.AdSpan.value_mem_span` (about 990 declarations), `GlobalTheory.SW.SpanMain.theta_span` (982), `GlobalTheory.SW.kernel_identity` (782), `GlobalTheory.T.extremalVector_values_lowering_and_torus`, `GlobalTheory.T.levelCharacter_places_odd_and_principal_level`.
- rem:P6.S4.R03.ledger (ii): full definition of real data (`Formalism.IndefR.Links.RealDat`, `RealDat.IsModels` 21 clauses, `RealDat.IsThP` 7 clauses); only the components and laws used are described.

## APPENDIX A REQUESTS

- Proposed entry (compact Lie groups, theorem of the highest weight; used in the proof of res:P6.S4.R03.L3). Statement in the form used: Let K be a connected compact Lie group (here U(p) x U(q)) with maximal torus T, and let V be an irreducible finite-dimensional continuous unitary representation of K. For every choice of positive roots there is a unique highest weight lambda of V; its weight space is one-dimensional, and every weight nu of V satisfies nu = lambda minus a sum of positive roots. Consequently, if l is a linear functional on the weight lattice which is regular for the roots of K (l(alpha) is non-zero for every root alpha), then the maximum of l over the weights of V is attained at exactly one weight, the extremal weight (the highest weight for the positive system {alpha : l(alpha) > 0}), whose weight space is a line. References: A. W. Knapp, Lie Groups Beyond an Introduction, Chapter V (theorem of the highest weight); T. Broecker and T. tom Dieck, Representations of Compact Lie Groups, Chapter VI.

## REQUESTS TO OTHER FILES

- P6_S6_a (res:P6.S6.R08 (b), rem:P6.S6.R08.ledger), or a new definition unit: list all axioms of grid data, of their Weil data and of volume data (Lean `GlobalTheory.ChiGrid.GridData`, `GridData.Weil`, `GlobalTheory.FunObj.Vol`, `Vol.IsRow`); res:P6.S4.R02 and res:P6.S9.R06 quantify over these records.
- Editors / a definition unit for real data: the full model laws (`Formalism.IndefR.Links.RealDat.IsModels`, 21 clauses) and theta-pair laws (`RealDat.IsThP`, 7 clauses); used by res:P6.S4.R03, res:P6.S6.R08, res:P6.S9.R06.D1.
- Blueprint (editors): the Lean root `GlobalTheory.SW.level_theta_span` belongs to P6.S4.R03 (it is the analytic core of res:P6.S4.R03.L5), not to P6.S4.R02a; and `GlobalTheory.T.exists_separating_models` (root of P6.S9.R06) is used in res:P6.S4.R02.L5 (C6), which now cites res:P6.S9.R06.L2 (b) by forward reference.
- P6_S6_f (rem:P6.S6.R42a.L1.ledger, items (a)-(c)): the support argument of the small vector of res:P6.S4.R04.L2 and of the coset vector of res:P6.S4.R02.L7 is written here following `GlobalTheory.SuppLevO.finE_mem_lev` and `GlobalTheory.CosSupport.cosSupp`; the editor of P6_S6_f may cite these for fact (a) of that Ledger if the level data agree.

## EDITORS' ITEMS

- W6 conventions proposed to the editors (theta functions, theta kernel, letters): dismissed (no printed change needed).
- "editors please number" the lemmas of P6.S4.R02: dismissed (labels res:P6.S4.R02.L1 to L7 in place).
- Route of res:P6.S4.R02.L1 flagged for the editors: dismissed (the referee read the Lean proof: same route).
- Order problem `exists_separating_models`: applied in the text (C6 cites res:P6.S9.R06.L2 (b)); blueprint move not applied (blueprint-only).
- Move `level_theta_span` / move R02a to Part IX: dismissed for the text (blueprint-only); recorded in the retitled remark and in the requests.
- Missing defining units (grid, Weil, volume data; real data): not repairable in this file; kept as Ledger items and requested.
- W4 theorem numbers in Mumford and Faltings-Chai: applied (the phrases "theorem numbers to be verified" removed; citations by chapter and section only, no theorem numbers).
- Origin tag R of res:P6.S4.R04 versus an assembly of origin F: dismissed (origin marks are kept).
