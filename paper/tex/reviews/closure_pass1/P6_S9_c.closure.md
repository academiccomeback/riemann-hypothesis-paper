# Closure report: P6_S9_c (closing editor, job P6_S9_c+2, 2026-11-30)

Ledger remarks before: 1 (`res:P6.S9.R07.ledger`, 5 items). After: 1 (same label, rewritten to the open items only, renumbered 1 to 4). Build `P6_S9_c_close`: OK, 17 pages (was 16), 0 undefined control sequences, 0 multiply defined labels; 80 undefined references, all to labels of other files present in `label_index.tsv`.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P6.S9.R07.ledger | 1. (S1)-(S3) of P6.S7.R22 from the published inputs | (5) | kept as item 1; structure of (S1) (Weil's convergence criterion via Siegel sets) and sizes added |
| res:P6.S9.R07.ledger | 2a. linear bound (LB) | (1) | cited `res:P6.S6.R10c` (d) for base choices (its proof uses only base-choice conditions; Lean derives the admissible case from the base case); Step 3 of R07 rewritten |
| res:P6.S9.R07.ledger | 2b. spanning statement `span_col_eq_cols` in R07.L2 | (3) | sentence + pointer in the proof of R07.L2 |
| res:P6.S9.R07.ledger | 3a. clause on L-ratios of the field condition (`NumbersIn.ratios`) | (1) | cited the printed field condition (P6_S6_b) in the proof of R07.L3 |
| res:P6.S9.R07.ledger | 3b. existence of bottom triangles (TriEx) | (5) | kept as item 2 (also open in rem:P13.S5.R11.L4.ledger) |
| res:P6.S9.R07.ledger | 3c. factorisation of the bottom triple integral | (5) | kept as item 2 |
| res:P6.S9.R07.ledger | 3d. rationality of bottom constants from the bottom clause (`ratIn_of_definite`, `NumbersIn.bottom`) | (5) | kept as item 2 |
| res:P6.S9.R07.ledger | 4. the four moves of Step 5 (Part XIV objects) | (5) | kept as item 3 |
| res:P6.S9.R07.ledger | 5 (M1) row embedding of the real datum | (5) | kept as item 4 (real datum at name level in P6.S6.R08) |
| res:P6.S9.R07.ledger | 5 (M2) sum of sigma_0(c_g) g_E = id | (5) | kept as item 4 |
| res:P6.S9.R07.ledger | 5 (M3) semilinearity and equivariance of Theta_mu o j_X | (5) | kept as item 4 |
| res:P6.S9.R07.ledger | 5 (M4) the place embeddings form a CM type | (3) | argument (E CM; 2|A| distinct embeddings with the same value at sqrt(-d), so Phi_E or its conjugate; condition invariant under conjugation) + pointer in Step 2 of R07 |

## CHANGED OR ADDED RESULTS

No printed statement of a numbered result was changed or added in this file.

## STILL OPEN

- res:P6.S9.R07.ledger, item 1: the square statements (S1)-(S3) of P6.S7.R22 from Siegel sets, real Howe duality, the theta local inputs, Theorem K and the local matching. Lean: `GlobalTheory.WeilConv.twisted_weil_representation_convergence` (= `weilConvergence_of_siegelSet`, 60 lines, with `T.thetaKernel_siegelSet_le_torusPower_height`, `T.lintegral_siegelCone_inv_modulus_lt_top_weil`), `GlobalTheory.SquareLM.twisted_square_local_matching` (about 140 dominated declarations), `GlobalTheory.SquareAgree.twisted_theta_integrals_agree` (about 17, plus the seesaw triple, kernel agreement and coinvariant passage it calls).
- res:P6.S9.R07.ledger, item 2: bottom triangles for R07.L3 (TriEx, the factorisation of the bottom triple integral, the rationality of the bottom constants from the bottom clause of the field condition). Lean: `GlobalTheory.SqTop.triEx_holds_alt`, `GlobalTheory.T.bottom_triple_integral_eq_const_mul_local` (about 10), `GlobalTheory.ConstRatio.ratIn_of_definite`; shared with rem:P13.S5.R11.L4.ledger (about 360 declarations in all there).
- res:P6.S9.R07.ledger, item 3: the four moves of Step 5 from (a) to (b) (extension fields from (I5), test choices, eventual size data at bare completions, Green's parametrisation and copies, complex side). Lean: `GlobalTheory.Mem.R3.Rw.RowAt.atDat_rowTest` (26 dominated), `T.theta_lift_extension_field_exists` (10), `T.testChoices_exist_largeCoeffField_adelicData`, `T.eventually_stages_parameterSizeConditions`, `T.hidaSetting_of_sizeRows`, `LedRec.exists_bare`, `T.equalMultiplicities_rowTest_of_sameGroupTransfer`, `T.rowTest_complexSide_of_hilbert_models`.
- res:P6.S9.R07.ledger, item 4: (M1)-(M3), properties of the real datum (row embedding, idempotent identity, equivariance of the lifts), each short once the real datum of P6.S6.R08 is unfolded. Lean: `GlobalTheory.RowTest.inj_of_separates` (field `models_HE`), `GlobalTheory.RowTestFromClaims.sum_gE` (12 lines), `GlobalTheory.LiftGroupEquiv.th_thG_act` (5 dominated, using `T.chainCompositeLift_intertwines_finiteGroupActions`, `MultFinite.schurMult`).

## APPENDIX A REQUESTS

None.

## REQUESTS TO OTHER FILES

- P6_S6_a.tex, res:P6.S6.R08 / rem:P6.S6.R08.ledger: unfolding the real datum (its model conditions `models_HE`, `models_gE`, `models_jX` and the core condition) would close item 4 of res:P6.S9.R07.ledger.
- P6_S6_b.tex, res:P6.S6.R10c (d): could state the conclusion for every base choice (choices satisfying all conditions of admissibility except the real condition), since its proof uses only those; res:P6.S9.R07 now uses it in that form.
- P6_S7_d.tex, res:P6.S7.R22.use: says (S1)-(S3) "are discharged" where the theorem is applied; they remain an open item (res:P6.S9.R07.ledger, item 1).

## EDITORS' ITEMS

- Review residual "statement (b) of R07 uses objects defined only in Part XIV": DISMISSED (Part XIV exists; the vocabulary is cited).
- Review residual "R07 established modulo Ledger items 1 to 5": partly APPLIED (items 2a, 2b, 3a, (M4) closed); the rest kept as items 1 to 4.
