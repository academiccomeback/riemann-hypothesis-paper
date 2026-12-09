# Closure report: P8_S4_b (closing editor, job P8_S4_b+1, 2026-11-30)

Ledger remarks before: 1 (8 items). After: 1 (`res:P8.S4.R16.ledger`, 5 items, all analytic). Build `P8_S4_b_close`: OK, 0 undefined control sequences, 0 overfull boxes > 10pt; undefined references only to other files (res:P8.S4.R12, res:P8.S4.R12.L3, and the labels res:P8.S4.R21.L2, L3, L5, L6, L19 of P8_S4_c, same job; L19 is new and not yet in label_index.tsv).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P8.S4.R16.ledger | (1) frame theorem for cut words, L4(a),(d) (`P.model_frame_analytic`, `P.model_frame_algebra`) | (1) | The general frame theorem is now `res:P8.S4.R21.L19` (P8_S4_c, written in this job). L4(a),(d) proved from it: the model level datum and the start datum of R12 are an instance (R12 (a)-(f)); the frames of D6 are those of `res:P8.S4.R21.L3`(f) for plus letters; (d) = L19(d); (a) = `res:P8.S4.R21.L6` with `res:P8.S4.R21.L5`. |
| res:P8.S4.R16.ledger | (2) words identity and the inductive step of L4(b) (`P.model_words`, `P.MAx3.F.Xw_eq`, `P.MAx3.F.key_alg`) | (4) | New lemma `res:P8.S4.R16.L7` (words identity (i), (ii)) with structured proof (exchange relations of the site Lax matrices, site step by induction, entry at 0, conclusion). L4(b) inductive step written out. L4(c) cites L7(i). |
| res:P8.S4.R16.ledger | (3) frame computation behind (H4) (`P.MAx3.F.third_identity_frame`) | (4) | (H4) in the proof of L5 written out from L4(b),(d) for y and (Y,y), L7(ii) and the eigen-relations. |
| res:P8.S4.R16.ledger | (4) adjointness (H5) and the adjointness step of L6(c) (`P.adjoint_bounded`, `P.theorem_P_adjoint`) | (5) | Kept (new item (1)), restated with the mechanism (normal form of the word vectors) and size. |
| res:P8.S4.R16.ledger | (5) integrability (H8) and in L6(c) (`P.fourth_identity_dual`, `P.MAx3.PG.term_integrable`) | (5) | Kept (new item (2)). |
| res:P8.S4.R16.ledger | (6) residue estimate (H10) (`P.MAx3.R.residues`) | (4) partly, rest (5) | (H10) written: form of E_y(Z), split into start and letter parts, Cauchy-Schwarz for sparse matrices, constants 88e^7 and e^14 and C_R^2 = 176e^7 + 2e^14 assembled. Kept (new item (3)): the two entry bounds and the partial-fraction estimate. |
| res:P8.S4.R16.ledger | (7) B_Y and mon_y in L6(a) (`P.factor_exists`) | (5) | Kept (new item (4)). |
| res:P8.S4.R16.ledger | (8) integrability of the coefficient pairings in L6(b) (`P.MAx3.I1.first_identity_of_form`) | (5) | Kept (new item (5)). |

## CHANGED OR ADDED RESULTS

res:P8.S4.R16.L7 -- added: the words identity for raising words (product of signed Capelli operators = u* R_y u; intertwining C_y(Z) u_y = u_y C_l(Z)).

(No printed statement of an existing numbered result was changed. Proofs changed: res:P8.S4.R16.L4 (a),(b),(c),(d); res:P8.S4.R16.L5 (H4), (H10). The sentence before res:P8.S4.R16.D6 now cites res:P8.S4.R21.L19.)

## STILL OPEN

- res:P8.S4.R16.ledger (1): adjointness of the model steps (H5) and of the step of L6(c), from the adjointness hypothesis on Psi via the normal form of the word vectors. Lean: `Formalism.FourierDecayAlt.P.adjoint_bounded`, `Formalism.FourierDecayAlt.P.theorem_P_adjoint` (with `P.MAx3.AB.QA_left`, `QA_right`, `quadratic_form_lowering`, `quadratic_form_raising`, `P.MAx3.I4.Xw_rep`); about 100 declarations.
- res:P8.S4.R16.ledger (2): integrability and continuity (H8) with sigma = 4N and integrability of the terms in L6(c), from the decay hypothesis. Lean: `Formalism.FourierDecayAlt.P.fourth_identity_dual`, `Formalism.FourierDecayAlt.P.MAx3.PG.term_integrable` (`chi_bound`, `chi_expand`, `P.MAx3.I4.normal_form_two_bounded`); about 100 declarations.
- res:P8.S4.R16.ledger (3): entry bounds of the residue estimate. Lean: `Formalism.FourierDecayAlt.P.MAx3.R.Ctx.let_entry`, `Formalism.FourierDecayAlt.P.MAx3.R.Ctx.ss_entry`, `Formalism.FourierDecayAlt.P.MAx3.R.core_SS`; about 60 declarations (1,500 lines).
- res:P8.S4.R16.ledger (4): construction of B_Y and mon_y. Lean: `Formalism.FourierDecayAlt.P.factor_exists` (`monPoly`, `Bm`); about 120 declarations.
- res:P8.S4.R16.ledger (5): integrability of the coefficient pairings in the polynomial expansion of the cut-off energy. Lean: `Formalism.FourierDecayAlt.P.MAx3.I1.first_identity_of_form` (`first_identity_of_integral`, `IntHyp_of_form`); about 60 declarations.

## APPENDIX A REQUESTS

None. (Classical facts used: RTT relation of the Lax matrix of a Weyl pair with Yang's R-matrix, stated as a direct verification; Cauchy-Schwarz.)

## REQUESTS TO OTHER FILES

- label_index.tsv (editors): add `res:P8.S4.R16.L7` (P8_S4_b, lemma, The words identity) and `res:P8.S4.R21.L19` (P8_S4_c, lemma, The frame theorem).
- P8_S4_a.tex, introduction of the start datum (line 7, "This starting datum is used for the frames of words of the algebraic model in \cref{res:P8.S4.R16}"): may add "the frame theorem for these frames is \cref{res:P8.S4.R21.L19}". Optional.

## EDITORS' ITEMS

- Evidence line 64 and referee F1 ("editors must make sure that R12's statement contains MA.ModelFrameAn (or add it there)"): applied differently -- the frame theorem is proved as `res:P8.S4.R21.L19` and cited in L4; R12 is unchanged.
- Referee F9 (local reuse of fixed letters a, b, f, m, n, q, u): dismissed -- handled by the statement audit (audit_P8_c, C.1 fixed-letter repairs).
- Evidence line 92 (new local notation proposed to the editors, W6): dismissed -- blueprint-only.
