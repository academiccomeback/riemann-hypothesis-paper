# Closure report: P6_S7_d (units P6.S7.R21 with L1-L5, P6.S7.R22)

Ledger remarks before: 1 (`res:P6.S7.R21.Ledger`, 22 items). After: 1 (same label, rewritten; 3 items remain).
Build: `build_section.py ... --name P6_S7_d_close`: OK, 18 pages, 0 undefined control sequences, 0 multiply defined
labels, 0 overfull boxes > 10pt; 71 undefined references, all to labels of other files (every `\cref` target is in this
file or in `label_index.tsv`).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P6.S7.R21.Ledger | (i) real type of the column functions (`RealTypeOf.colFn_realType`) | 3 | L4(i): unfolding of colFn = <xi, ext+ col> and of rho+ through the real frame; pointer |
| res:P6.S7.R21.Ledger | (i) real type of the forms (`RealTypeOf.formTop_realType`) | 3 | L4(i): coefficient map injective and intertwining (models of (H5)), left inverse; pointer |
| res:P6.S7.R21.Ledger | (ii) left invariance of the columns (`RowBplus.pairVec_left`) | 1 | L4(ii): cited `res:P6.S6.R11` (iv) |
| res:P6.S7.R21.Ledger | (ii) automorphy of the form of y (`EndCusp.formX_props`) | 3 | L4(ii): sentence + pointers `JetsOne.form_aut`, `EndCusp.formX_props` |
| res:P6.S7.R21.Ledger | (ii) right K+-invariance of the columns (`FunObj.psi_right`) | 3 | L4(ii): delta-form formula written, visibly right K+-invariant; pointers |
| res:P6.S7.R21.Ledger | (iii) real averaging identities of the arrows (top 27, row 20) | 5 | kept as item (A): statement printed, three-step route, open step (2) (compact average / Howe span, ~60 decls) |
| res:P6.S7.R21.Ledger | (iii) rational invariance and continuity of the kernels (`ker_rat_left`, `kerA_col_aut_cont`) | 3 | L4(iii): axioms of the Weil datum; pointers |
| res:P6.S7.R21.Ledger | (iii) continuity of the coefficient actions (`realActionOnVertexWeight_continuous`) | 3 | recall paragraph: polynomial in matrix entries; pointer; used in L3 and L4(iii) |
| res:P6.S7.R21.Ledger | (iii) local constancy of kernels (`Mem.ThetaLevel.exists_level`) | 3 | L4(iii): the argument (scalar action near 1, powers stay in the subgroup, c=1) written in two sentences; pointer |
| res:P6.S7.R21.Ledger | (iii) theta property of the Fock vectors (`isThetaFunO_of_thetaAt`, `theta_pureTensorO`) | 3 | L4(iii): sentence + pointers via `JetsOne.theta_fock` |
| res:P6.S7.R21.Ledger | (iii) normalising scalars non-zero and twist-free (`delta_ne_holds`) | 3 | L4(iii): sentence + pointers `scal_free`, `scal_ne`, `delta_ne_holds` |
| res:P6.S7.R21.Ledger | (iv) signatures of the nodes (`node_isV`, `posDef_top`, `posDef_grid`, `isDefiniteSpace_of_isV`) | 3 | recall paragraph: axiom of the grid datum (res:P6.S6.R08 (b)) + P4.S4.R00a; pointers; request to P6_S6_a |
| res:P6.S7.R21.Ledger | (iv) open compactness of the levels (`isCO_levTop` 11, `isCO_levRow` 4) | 3 | L4(iv): congruence level / products of open bounded local groups; pointers |
| res:P6.S7.R21.Ledger | (iv) existence of volume data at a twist (`FunObj.exists_vol`) | 3 | L4(iv) (term volume: `exists_isTermVol`) and R22 proof (volume datum at t: `exists_vol`); construction stated; pointers |
| res:P6.S7.R21.Ledger | (L3) the embedding iota and its properties (`exists_orthogonal_summand_embedding_hom`, `exists_embHom`, `Emb_fin`, `Emb_mem_inf`) | 3 | L3 proof: definition of iota recalled (res:P6.S6.R08 (b)); pointers |
| res:P6.S7.R21.Ledger | (L3) interlacing and equal shift (`WtInterlaceC.weights_top_grid`, 34) | 3 | L3 proof: check on the parameter lists, of the kind of res:P6.S6.R02 (iii),(iv); pointer |
| res:P6.S7.R21.Ledger | (L3) real points onto unitary families, averaged form (`exists_real_point`, `exists_avg_form`) | 3 | L3 proof: sentence + pointer `exists_real_point`; the averaged form is constructed in the text |
| res:P6.S7.R21.Ledger | (L3) every equivariant map is a multiple of the branching map (`unitaryEquiv_eq_smul`, 36) | 1 | L3 proof: dim <= 1 from res:P5.S2.R20 (b), res:P5.S2.R17 (already in text); B^br from the standard branching maps res:P7.S6.R15.L7, non-zero via res:P5.S2.R25; pointers for equivariance/non-vanishing |
| res:P6.S7.R21.Ledger | (L5) parts (a)-(d) of L5 (617 decls) | 5 | kept as item (B): Lean entry points, sizes, the four-step route of the formal proof, what is missing |
| res:P6.S7.R21.Ledger | (L5) (e1) levRow 0 inside the form level (`gridBottomLevel_le_formLevel_largeDepth`, 4) | 3 | L5(e) proof: from the core condition (H5); pointer `FirstRowLevel.levRow_zero_le` |
| res:P6.S7.R21.Ledger | (L5) (e2) first-row transformation law (`vertex_pair_points_transformation_law`, 78) | 5 | kept as item (C): statement printed, entry points, route |
| res:P6.S7.R21.Ledger | (L5) p_de, p'_de prime to Q_S q (`pde_ne_q_of_setting`) | 3 | R21 proof: level primes split in K by (H1); pointer |

## CHANGED OR ADDED RESULTS

- res:P6.S7.R22 changed: in the paragraph defining the square statements (S1)-(S3), which the hypotheses of the theorem cite, the admissible archimedean families theta are now defined (theta_tau: A_{F,infty} (x)_F E -> C a ring homomorphism equal to tau on E and continuous on A_{F,infty}; Lean `Formalism.L2.Theta.IsInfFam` with `Formalism.MainNotions.StandardLattice.IsInfEmb`), replacing "not unfolded here". No other change of content.

No other numbered statement was changed and no numbered result was added.

## STILL OPEN

- res:P6.S7.R21.Ledger (A): real averaging identities of the arrows (used in L4(iii)). Lean `GlobalTheory.T.exists_dual_integral_arrowKernel_fock_eq_fockComp_top` (dom 27), `GlobalTheory.T.lastColumnArrow_realAverage_functional` (20); open step: `GlobalTheory.T.compactUnitaryAverage_fockPolynomial_jetFunctional` (7) resting on `GlobalTheory.KJAvg.avg_span` (51) and `GlobalTheory.T.howeSpan_families_of_places` (50). About 100 declarations.
- res:P6.S7.R21.Ledger (B): L5 parts (a)-(d), level invariance of the pairing of points. Lean `GlobalTheory.ExpansionInvariance.levels_invariant` = four lemmas (328 + 54 + 82 + 95 = 617 declarations), largest subtree `GlobalTheory.TopLevelInv.local_invariant` (276; `datum_colMove` 68, `flatTensor_moveArguments_lastRow_vertex` 67, vacuum characters 32 + 40). Needs the local unfolding terms, place models and vacua, named but not unfolded in res:P6.S6.R08 (b).
- res:P6.S7.R21.Ledger (C): first-row transformation law (e2) of L5(e). Lean `GlobalTheory.T.vertex_pair_points_transformation_law` (78), through `GlobalTheory.T.twist_first_coefficient_law` (68).

## APPENDIX A REQUESTS

None. (The only classical input touched, Weyl's branching rule, is res:P5.S2.R20, already in the paper.)

## REQUESTS TO OTHER FILES

- P6_S6_a, res:P6.S6.R08 (b): list among the axioms of a grid datum the signature axiom used here (negative index 0 at the top nodes and at the nodes of the row at height m), and among the axioms of a choice the chain-vector identity form(Theta_t y) = e_0 lift_t(y) under the chain condition (Lean `GlobalTheory.RowTest.form_Th`); this file now cites res:P6.S6.R08 (b) for both instead of rem:P6.S6.R08.ledger.
- P6_S6_a, res:P6.S6.R08 (b) / res:P6.S6.R10a: define the local unfolding terms (`GlobalTheory.FunObj.unfTerm`: coefficient, datum = flat tensor of the moved flipped local datum, local levels), the place models and vacua of the normal datum, and the normalised finite Fock compositions; these are the objects needed to write Ledger items (B) and (C) of res:P6.S7.R21.Ledger.
- P6_S6_a, res:P6.S6.R10a (pairAt): state that the branching pairing B^br is the pairing attached to the tensor product of the standard branching maps of res:P7.S6.R15.L7 (Lean `GlobalTheory.FunObj.brPair` = `pairBK` composed with `Formalism.L2.Col.Br.brStd`); the proof of res:P6.S7.R21.L3 now uses this description.

## EDITORS' ITEMS

- Evidence, STATEMENT PASS of R22: "SumRatK ... DISAGREEMENT with the printed text of P6.S6.R10c(b) ... reported": dismissed as already resolved; res:P6.S6.R10c (b) now reads "every rational point z ... (good or not)", which agrees with the Lean and with (e) of res:P6.S7.R22.
- Evidence, F15: "the twist letter t ... to be unified by the section editor": dismissed for this file. The letter is introduced explicitly in the recall paragraph ("we write t for a twist (the mu in Tup of res:P6.S6.R08)"), the neighbouring file P6_S7_c uses the same letter, and a unification across P6.S6/P6.S7 is a cross-file decision; changing it here alone would create a new inconsistency.
