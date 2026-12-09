# Closure report: P8_S5_e.tex (unit P8.S5.R11, non-generic row, with lemmas L1-L9); job P8_S5_d+1

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P8.S5.R11.Ledger | (1) local non-generic bound (L4, steps (1), (2), (3), (6)) | (5) still open | Kept. The Ledger now states what is not explained (coordinate reduction, termwise bound, first/second type decomposition and family masses, character-sum cancellation, good places) and the entry points with sizes (`GlobalTheory.HL.AbstractBound.ngAt` about 450 declarations; `GlobalTheory.T.amplitude_le_mass_secondType_family` about 410). |
| res:P8.S5.R11.Ledger | (2) local families at a point (L7: (M), (H), (E), (O), (W), (P), q_p <= H_p) | (5) still open | Kept, with sizes (product structure about 950, weights about 260, height identity about 50, existence about 25, unfolding about 10, local mass about 15). The comparison q_p <= H_p is now described (integrality of the three factors of H_P^{-2}, and |x|_E <= q_F^{-2} for non-units). |
| res:P8.S5.R11.Ledger | (3) points and normal classes (L6 (ii)-(iv)) | (5) still open | Kept, with sizes (`atSomeAll_holds` about 70, `NmlSep_holds` about 60, `NmlInt_holds` about 20). |
| res:P8.S5.R11.Ledger | (4) factorisation through the point; pinned measures (L8 (i), (ii)) | (5) still open | Kept, with the two-level formal structure (`formNGC_of_rel formRelC_holds`, `stepPinExists_of_place placeHaar_holds`). |
| res:P8.S5.R11.Ledger | (5) pinned Theorem B (L8 (iv)) | (5) still open; one component (1) | Kept, with sizes (`stepThmBPinnedC_ofN` about 40, `ampUnif_holds` about 310, `uniform_restriction_bound` about 55). The component "uniqueness of Bessel maps" (`besselOfW_holds`) is written elsewhere: it is cited as `res:P6.S6.R43d`. |
| res:P8.S5.R11.Ledger | (6) frame volumes of the mass datum; admissibility for u = u' (L9) | (5) still open | Kept, with sizes (`prodConv_holds_gen` about 60, `choice_massData` 8). |

## CHANGED OR ADDED RESULTS

None. No printed statement of a numbered result was changed or added. The edits concern the plan paragraph, one sentence of the proof of L3, the citations of the Ledger, and the Ledger remark itself.

## STILL OPEN

- res:P8.S5.R11.Ledger, item (1): local non-generic bound (L4). Not explained: identification of the local sums with coordinate-lattice sums; termwise bound (height times mass); decomposition of the locally non-generic lattices into first-type terms and second-type families, with the family mass bounds; cancellation of the character sum over a second-type family (amplitude <= 7 q_F^{1-(k-2r-3)} times the mass); good-place equalities. Lean: `GlobalTheory.HL.AbstractBound.ngAt` (452 dominated declarations), `GlobalTheory.T.amplitude_le_mass_secondType_family` (408), `GlobalTheory.HL.NonzeroDefect.ampSq_nonzero_defect` (430), `GlobalTheory.HL.FamilyBound.family_bound` (413), `GlobalTheory.T.hermitianLocalSums_eq_const_mul_coordinateSums`, `GlobalTheory.T.hermitianFrames_firstType_ampSq_bound`, `GlobalTheory.HL.NoCancellation.ampSq_le_height_mul_mass`, `GlobalTheory.HL.GoodPlace.equality`. Size: about 450-460 declarations.
- res:P8.S5.R11.Ledger, item (2): local families (L7). Not explained: the local mass comparison (constant 9), the height identity, the existence of tied local families, the orbit family identity, the weights (uses Siegel-Weil), the product structure of the group sums, and q_p <= H_p. Lean: `GlobalTheory.T.localMass_le_genericMass_const_nine` (via `GlobalTheory.mass_pairingClass_bounds`, 15), `GlobalTheory.T.differentLocalIdentity_familiesLemmaH` (via `GlobalTheory.HTieLeaf.main`, 52), `GlobalTheory.SnFam.existFam` (24), `GlobalTheory.SnFam.familyRowWeightSumUnfoldingIdentity_proof` (10), `GlobalTheory.WeightsFamPf.weightsFam_of` (261), `GlobalTheory.FamilyNormRational.familyGroupSumFactorsRowWeightAmplitude` (945), `GlobalTheory.SnFam.famNG_holds` (12), `Formalism.L2.SG.Pf.residue_le_height_nonprime` (100 lines, with `Formalism.MainNotions.KappaEndpoints.ng_factors`, `ng_modK_nonunit`). Size: about 1300 declarations.
- res:P8.S5.R11.Ledger, item (3): points and normal classes (L6 (ii)-(iv)). Not explained: existence of the point of a relevant term with G != 0; integrality of the block-end minors; NG, ND >= 1; the injective normal invariant with its norm bounds. Lean: `Formalism.L2.SG.LeadingMinorsNonvanishing.atSomeAll_holds` (72), `Formalism.L2.SG.NGCut.LeadingMinorIntegrality.stepNormOne_of` (74 lines), `Formalism.L2.SG.NGCut.PtPf.stepPoints_of`, `Formalism.L2.SG.NGCut.NormalVectorPairings.NmlInv_holds` (with `NmlSep_holds` 63, `NmlInt_holds` 22). Size: about 170 declarations.
- res:P8.S5.R11.Ledger, item (4): factorisation of non-generic orbital integrals through the point, and pinned measures for all u, u' (L8 (i), (ii)). Lean: `Formalism.L2.SG.Pf.formNGC_holds`, `Formalism.L2.SG.NGPin.stepPinExists` (small dominated subtrees; they rest on lemmas shared with the generic row of P8_S6_b).
- res:P8.S5.R11.Ledger, item (5): pinned Theorem B (L8 (iv)). Not explained: joint amplitude factorisation at rotated points, uniform amplitude bounds, uniform restriction bound, ties of the points. Lean: `Formalism.MainStatements.RowRest.stepThmBPinnedC_ofN` (37), `CompanionTheory.Lime.BM.ampUnif_holds` (314), `Formalism.MainStatements.RowRest.uniform_restriction_bound` (54), `ties_coreN`, `rowDataUnifN_of_6`. Size: about 400 declarations.
- res:P8.S5.R11.Ledger, item (6): frame volumes and admissibility for u = u' (L9). Not explained: the first frame relation lambda/v_Z = rd_E^{f(rho+1)(8rho^2+10rho+3)/3} g^{f(rho+1)(2rho+3)}, convergence of the local products on tied settings, admissibility for u = u'. Lean: `Formalism.L2.SG.Pf.choice_massData` (8), `Formalism.L2.SG.Pf.MassDataX.frameVolAt_of_prodConv`, `Formalism.L2.SG.Pf.ProdConvCut2.prodConv_onTied` (via `prodConv_holds_gen`, 57), `Formalism.L2.SG.NGAnalytic.MassDataLemmas.massDataValid_bk_of`. Size: about 70 declarations plus shared lemmas.

## APPENDIX A REQUESTS

None.

## REQUESTS TO OTHER FILES

- P8_S5_c.tex, `res:P8.S5.R06.L4` and `res:P8.S5.R06.L5`: they are stated for distinct words u != u', while `res:P8.S5.R11.L9` uses them with u = u' allowed. The formal statements carry no hypothesis u != u'. Either drop u != u' there (after checking the proofs) or add the case (review of P8_S5_e, F4).
- P8_S6_b.tex (generic row): its Ledger shares components with items (2), (4), (5) here (local families, vanishing where J = 0, pinned Theorem B / uniform amplitude bounds). Any future write-up should be done once and cited from both files.
- Blueprint (results_part8.jsonl), for the blueprint editors: move P8.S5.R14 before P8.S5.R11 (review F5); make `Formalism.L2.SG.RowsPos.RowNGP` the first lean root of P8.S5.R11 (F14).

## EDITORS' ITEMS

- Leftover Lean name "Sig" in Step 5 of the proof of L3 (review of P8_S5_d): APPLIED. It now reads "applied to A I_N/(c_0c_0') in place of Sigma(B)/((1+delta)e_1)".
- Citations of the Ledger ("Ledger remark, item (n)", "the Ledger remark at the end of this chunk", nine places): APPLIED. They now read "\cref{res:P8.S5.R11.Ledger}, item (n)".
- Status sentence of the plan paragraph ("several real arguments are not reconstructed here"): APPLIED. It is replaced by an exact list of the six open arguments, with a citation of the Ledger.
- F4 (R06.L4, L5 for u = u'): DISMISSED here (the repair belongs to P8_S5_c). The present text states its reliance on the formal statements, and the point is Ledger item (6).
- F5 (move R14 before R11): DISMISSED here (blueprint order). The printed sentence noting that R14 does not depend on R11 is correct and kept.
- F14 (order of lean_roots): DISMISSED (blueprint only; the printed Lean line already lists RowNGP first).
