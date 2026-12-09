# Closure report: P8_S4_c (closing editor, job P8_S4_b+1, 2026-11-30)

Ledger remarks before: 1 (9 items). After: 1 (`res:P8.S4.R21.ledger`, 6 items). Build `P8_S4_c_close`: OK, 29 pages, 0 undefined control sequences, 0 overfull boxes > 10pt; undefined references only to other files (res:P8.S4.R12, res:P2.S4.R01b, res:P8.S4.R16.L4).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P8.S4.R21.ledger | (1) normal form of the actual transfer matrix (`P.normal_form_actual`) | (5) | Kept as item (1); size added (~800 declarations). |
| res:P8.S4.R21.ledger | (2) pointwise action of G^{-1}T_22 and self-adjointness of the Capelli determinant (`P5.Kfp.diagonal_transfer_action`, `P5.Kfp.qdet_symm`) | (5) | Kept as item (2); size added. |
| res:P8.S4.R21.ledger | (3) formal adjointness of the Capelli-type operators (`P5.HerA.pairAt_t_adj_cpt'`) | (5) | Kept as item (3); entry through `P.hermitian_haar_invariance`; size added. |
| res:P8.S4.R21.ledger | (4) frame theorem for admitted words (`P.frame_of_admissible_word`) | (4) | New lemma `res:P8.S4.R21.L19` with structured proof (freeness; start; plus letter: module by fusion, Gauss form, form, T_22 and T_21 relations from the RTT exchange relations and the conjugation identity, units; minus letter by the transposed computation). L10 cites it. |
| res:P8.S4.R21.ledger | (5) existence of the level transport (`P.level_transport_hermitian`) | (5) | Kept as item (4). |
| res:P8.S4.R21.ledger | (6) square-integrable derivative expansion (`P.CutSE.expansion_l2_of_open_estimates`) | (5) | Kept as item (5), now also containing the level-0 square integrability used in L16(b) (`P5.HerD.hermitian_level_zero_positive_rank`). |
| res:P8.S4.R21.ledger | (7) integrability of the forms, L16(b) (`P5.HerD.formIntOuterCpt_of_levT`) | (4) | L16(b) proof written: level transport to the bottom level, level-0 square integrability (item (5)), Cauchy-Schwarz. Removed from the Ledger. |
| res:P8.S4.R21.ledger | (8) Z-twist of the frame (`P5.zeta_entries`, `P5.TwistedTransfer.frame_twist_F`) | (4) | L11(iii) proof written: commutation rules of Capelli minors with Z, Zbar; the six relations; polynomials and jet argument; start relations; induction along the frame. Removed. |
| res:P8.S4.R21.ledger | (9) domination of the Bessel integrand (`P.bessel_integral_domain`) | (5) | Kept as item (6). |

## CHANGED OR ADDED RESULTS

res:P8.S4.R21.L19 -- added: the frame theorem (module, units, commutation and frame relations R_w = F_w^* D_w F_w, F_w T_w(Y)_22 = io(G) Xi_w(Y) F_w, F_w T_w(Y)_21 = io(G) Xi_w(Y) L_w(Y) F_w) for admitted words over any *-algebra with a level datum and a start.

(No printed statement of an existing numbered result was changed. Proofs changed: res:P8.S4.R21.L10 (citations), res:P8.S4.R21.L11 (iii), res:P8.S4.R21.L16 (b); Ledger item references renumbered in L9, L14, L15, L16.)

## STILL OPEN

- res:P8.S4.R21.ledger (1): normal form of the actual transfer matrix; only Q^X_22(Y) = G kappa(Xi(Y)) is used (L8 Step 1, L10). Lean: `Formalism.FourierDecayAlt.P.normal_form_actual` through `P.normalFormFromModule_statement`, `P.theorem_S_ring`, `P.actual_start`; about 800 declarations.
- res:P8.S4.R21.ledger (2): pointwise action of G^{-1}T_22 by a Capelli determinant of dpi' and its self-adjointness (L7). Lean: `Formalism.FourierDecayAlt.P5.Kfp.diagonal_transfer_action`, `P5.Kfp.qdet_symm`, `Q.LieAlgebraWeightVectors.top_level_pointwise_identity`, `geom_package`; about 200 declarations (2,700 lines).
- res:P8.S4.R21.ledger (3): formal adjointness of the Capelli-type operators on functions compactly supported in g (L10). Lean: `Formalism.FourierDecayAlt.P5.HerA.pairAt_t_adj_cpt'`, `P.actual_adjointness`, `P.hermitian_haar_invariance`; about 280 declarations.
- res:P8.S4.R21.ledger (4): existence of the level transport (L14). Lean: `Formalism.FourierDecayAlt.P.level_transport_hermitian`, `P.slice_family_good`, `P.cutSH_levTransportHer_of_sfg`; about 150 declarations (2,300 lines).
- res:P8.S4.R21.ledger (5): the analytic core: square-integrable derivative expansion at the first coordinate (L15) and level-0 square integrability of u and R_0(w)u for u in the bottom class (L16(b)). Lean: `Formalism.FourierDecayAlt.P.CutSE.expansion_l2_of_open_estimates` and inputs; `P5.HerD.hermitian_level_zero_positive_rank`, `P5.HerC.compact_kernel_le_L2`, `P5.HerD.compact_kernel_le_good_domain`; about 700 declarations (8,300 lines).
- res:P8.S4.R21.ledger (6): domination of the Bessel integrand on the good set (L9(ii)). Lean: `Formalism.FourierDecayAlt.P.bessel_integral_domain` (`JF.JDom`), `P.jf_jDom_of_nnMaj`, `P.WeakDominationMajorants.Asm.nnMaj`; about 180 declarations (1,300 lines).

## APPENDIX A REQUESTS

None. (Classical input cited in L19: the Yang-Baxter equation for Yang's R-matrix and the multiplicativity of the RTT relation and of the quantum determinant for products of commuting solutions, Molev, Yangians and classical Lie algebras, AMS 2007, Chapter 1.)

## REQUESTS TO OTHER FILES

- label_index.tsv (editors): add `res:P8.S4.R21.L19` (P8_S4_c, lemma, The frame theorem).
- P8_S4_b.tex is edited in the same job (cites L19 in res:P8.S4.R16.L4).

## EDITORS' ITEMS

- None addressed to the editors in the evidence file. The status phrase "Frame theorem for admitted words (from P8.S4.R12, not yet established there)" (evidence, Ledger entries, line 85) is superseded by res:P8.S4.R21.L19.
