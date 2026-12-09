# Closure report: P8_S6_b (job P8_S6_b+3)

## ITEMS
| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P8.S6.R06.ledger | (1a) scalar corank-one relation is an equivalence on generic terms of a row | (5) | kept, entry point made precise (liftIotaEqC_holds) |
| rem:P8.S6.R06.ledger | (1b) invariant of the normal classes of generic terms | (5) | kept |
| rem:P8.S6.R06.ledger | (1c) integrality of block-end minors at occupied points | (5) | kept |
| rem:P8.S6.R06.ledger | (1d) N_G, N_D >= 1 | (5) | kept |
| rem:P8.S6.R06.ledger | (1e) vanishing of generic group sums where J = 0 | (5) | kept |
| rem:P8.S6.R06.ledger | (1f) local families of the generic row | (5) | kept |
| rem:P8.S6.R06.ledger | (2a) rotated form of P8.S5.R14 | (1) | it is res:P8.S5.R14 (already applied); dropped |
| rem:P8.S6.R06.ledger | (2b) hypotheses of P8.S5.R14 from the standing hypothesis | (3) | sentence + pointer Formalism.MainNotions.BridgeLemma.stdOfHyp_rec |
| rem:P8.S6.R06.ledger | (2c) uniform amplitude bound | (5) | kept |
| rem:P8.S6.R06.ledger | (2d) uniform tie of the points | (5) | kept |
| rem:P8.S6.R06.ledger | (2e) uniform row-data bound | (5) | kept |
| rem:P8.S6.R06.ledger | (2f) joint amplitude factorisation and matching of weights | (5) | kept; entry points corrected to the in-cone route (stepThmBG_ofN, ties_coreN); the former jointAmplitudeRotated_generic, pointSum_of_B3R lie outside the main dependency cone |
| rem:P8.S6.R06.ledger | (N) norm expansion (S2) in (b), cited with another file's Ledger | (1) | cited res:P8.S2.R06 as asserted in res:P8.S5.R06.L6(ii) |

## CHANGED OR ADDED RESULTS
None.

## STILL OPEN
rem:P8.S6.R06.ledger; (1) generic-row inputs of Step 1 of (a) (equivalence of the scalar corank-one relation; normal-class invariant; integrality; N_G,N_D >= 1; vanishing where J = 0; local families); GlobalTheory.SnPos.genCutP_of_steps, GlobalTheory.SnPos.stepAnalyticCGP_of_steps, Formalism.L2.SG.Pf.stepClassG_holds (15), Formalism.L2.SG.Pf.nmlInvG_of, GlobalTheory.stepNormalsG_holds (5), Formalism.L2.SG.Pf.MainEqPoints.stepPointsG_of_leaves, Formalism.L2.SG.NGCut.LeadingMinorIntegrality.Gen.stepNormOneG_of_leaves, Formalism.L2.SG.Pf.MainEqVanish.stepTermVanishG_of_form, Formalism.L2.SG.Pf.stepLocPinnedG_of_fam, GlobalTheory.SnFamTop.stepFamG_of_SWXS (16), GlobalTheory.local_nongeneric_bound_record_family (461). These are the generic counterparts of the open items of res:P8.S5.R11.Ledger and share their machinery.
rem:P8.S6.R06.ledger; (2) inputs of "Theorem B" in global form; Formalism.MainStatements.RowRest.bDat_theoremB_global, Formalism.MainStatements.RowRest.stepThmBG_ofN, CompanionTheory.Lime.BM.ampUnif_holds (314), Formalism.L2.SG.PointUniformity.ptUnifG, Formalism.MainStatements.RowRest.rowDataUnifN_of_6, Formalism.MainNotions.BridgeCS3dBOW.besselOfW_holds (33), Formalism.MainStatements.RowRest.uniform_restriction_bound (54), Formalism.MainStatements.RowRest.ties_coreN.

## APPENDIX A REQUESTS
None.

## REQUESTS TO OTHER FILES
- P8_S5_e (res:P8.S5.R11.Ledger): the open generic-row inputs here are the generic counterparts of its items (2) to (5); if that file writes the non-generic versions as numbered lemmas, the generic versions here should be reduced to them by \cref.
- P8_S2_b (res:P8.S2.R06.Ledger): (S2) in res:P8.S6.R06(b) now cites res:P8.S2.R06 and res:P8.S5.R06.L6(ii) only; it rests on the verification of (N1)-(N3) recorded there.

## EDITORS' ITEMS
None in the evidence file.
