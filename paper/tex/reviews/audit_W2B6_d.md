# Statement audit W2B6_d (2 Dec 2026)

Scope: the 47 results named in the batch (closing-pass changes of 2 Dec and FA6 corrections of 1 Dec) in
`sections/P6_S7_b.tex`, `P6_S7_c.tex`, `P6_S7_d.tex`, `P6_S8_b.tex`, `P6_S8_c.tex`, `P6_S8_d.tex`.
Method: printed statement read; first Lean root read with `rhq.py sig/src`; the structures and predicates it uses unfolded
(listed per row); further roots of the `\Lean` line read where the printed statement has several parts.

Totals: 47 audited; 46 EXACT (several as correctly proved stronger forms, said in the row); 1 DEVIATION; 0 WRONG;
0 NOT CHECKED. 1 statement corrected (`res:P6.S7.R13.L1`, letters only). No proof needs repair.
Recompiled: `P6_S7_b.tex` (`--name P6_S7_b_audit`): OK, 0 undefined control sequences, 98 undefined references
(other files). Other files unchanged.

## Table

| id | first Lean root | verdict | what differed | change |
|---|---|---|---|---|
| res:P6.S7.R13.L1 | GlobalTheory.T.given_opposite_gridPaths_and_determined_by_edges | DEVIATION | (a) used $i,j$ for the endpoint indices of the uniqueness clause and again, in the next clause, for the square $(i,j)$ (fault (d)); otherwise exact (OnGrid, edges, PassesThrough, flipPath, routeSmall/Big, givenPath/oppPath unfolded; (b) is the path form of `flipOrder`/`canFlip_flipOrder`, checked by hand) | endpoints renamed $(V_{i_0j_0},V_{i_1j_1})$, $0\le i_0,j_0,i_1,j_1\le m$ |
| res:P6.S7.R13.L2 | GlobalTheory.T.gridSquareFlip_smallRoute_eq_inv_smul_bigRoute | EXACT | -- (CommutesWith, IsMatched, RepFin, CuspStep, flipPolE/flipPol = $\mathcal Q^{(ij)}$ of (N12), TotConv, liftT) | -- |
| res:P6.S7.R13.L8 | GlobalTheory.ZConvIdent.translates_kerSmall_le_theta | EXACT | -- (IsTripleOf, IsTriple, Num, skewGram, conjU, blkU, kerSmall, translates, zdeg against the paragraph "Triples of a square") | -- |
| res:P6.S7.R13.L6 | GlobalTheory.SquareComm.square_commutes_with_all | EXACT | -- (TLI, WeilConvergence = (WC), ThetaIntegralsAgree = (TK$^-$), RowClaim.Big with thresholds 0) | -- |
| res:P6.S7.R13.L7 | GlobalTheory.T.flipSequence_initial_term | EXACT | -- (TLI, LiftsCuspidal = (LC), xiVals = $\Xi(\mathfrak t)$, RepFin of givenStage) | -- |
| res:P6.S7.R13 | GlobalTheory.FlipRun.twist_sign_flip_succ | EXACT | stronger form: adds $c_{\rm tot}(\mathfrak t)\ne0$, which follows from ConstK (StepFlip, FlipAt, IsFlipFin, ConstK unfolded) | -- |
| res:P6.S7.R14.L4 | GlobalTheory.T.isIteratedInvariantIntegral_vanish_of_inner_vanish | EXACT | -- (Split = (S1)-(S5), BiInv, InCells, NIter; Haar only for $i\in l$) | -- |
| res:P6.S7.R15.L1 | GlobalTheory.RowLeftInv.rinv_all | EXACT | -- (RInv, idx = $\{1,\dots,m-2\}$, rowGrp, conAt; proved for every choice) | -- |
| res:P6.S7.R15.L2 | GlobalTheory.T.unfoldedProduct_depends_on_dataProduct | EXACT | -- ((a) ConLin, (b) TensAt; IsHaarDef, DefNode, Good, evT) | -- |
| res:P6.S7.R15 | GlobalTheory.RowChain.twisted_iterate_eq_linear | EXACT | (c) proved for every choice (`grpAt_all`), stronger than the eventual root; (a) IterAt, (b) LinAt, (d) InvAt unfolded | -- |
| res:P6.S7.R18.L2 | GlobalTheory.T.rowTest_definitePeriod_change_of_measures | EXACT | stronger form: for the fixed grid choice without "eventually" (`volAt_big` has thresholds 0 and uses no property of the choice); VolAt, Scales, sProd unfolded; $\varsigma_X>0$ automatic for Haar $M,M'$ | -- |
| res:P6.S7.R18.L18 | GlobalTheory.T.unfoldedVacua_differ_by_twist_values_largeDepth | EXACT | -- (VacTw, IsBase = base point of the setting, IsRealPt) | -- |
| res:P6.S7.R18.L13 | GlobalTheory.T.finitePoints_rowPeriod_conjLevel_fubini | EXACT | stronger form: for every grid choice (`cell_fubini` thresholds 0); $\pi_j$ with $\pi_j\iota_j=\mathrm{id}$ is the canonical projection, for which $\pi_j(R^f_j\cap\mathsf bK_j\mathsf b^{-1})$ is `prSet` by definition; (b) is `prSet_eq` | -- |
| res:P6.S7.R18.L14 | GlobalTheory.T.exists_haar_volume_of_conjugate_lattice | EXACT | -- (colCoef = $\prod_w\mathrm{iv}_{w,j}$) | -- |
| res:P6.S7.R18.L15 | GlobalTheory.T.unfolding_cell_mass_eq_const_mul_local_coefficients | EXACT | -- (cellWt = $\mu'(K)/\rho'(R^f\cap\mathsf bK\mathsf b^{-1})$, denominator positive) | -- |
| res:P6.S7.R18.L16 | GlobalTheory.T.movedVectorsAreCombinationsOfVacua_of_large_depth | EXACT | -- (MovedAt, IsColVac, IsCombs/IsCombOf = Cb, combR) | -- |
| res:P6.S7.R18.L17 | GlobalTheory.T.columnRealDatum_fockCombination_largeDepth | EXACT | -- (ColFock, jPer = the iterated $\mathrm{bi}_j$ integral, topEmb = stabilizerEmbedding, combC, IsRealFam) | -- |
| res:P6.S7.R18.L11 | GlobalTheory.T.periodReductionToFockVectors_large_depth | EXACT | -- (FockAt; quantifier order $z$ before $C,P^{\rm row}$) | -- |
| res:P6.S7.R18 | GlobalTheory.RowFlatAsm.flatAt_big | EXACT | -- ((i) RepAt, (ii) SuppOn via integrand_supported_on_cells, (iii) OneAt, (iv) ValAt via valAt_big with SumOK hypothesis; wt) | -- |
| res:P6.S7.R19 | GlobalTheory.RowUnfLast.twisted_theta_integral_unfolding | EXACT | -- (StepUnfold, UnfoldAt, SumOKK; finsum finite because SumOK gives finite supp) | -- |
| res:P6.S7.R21.L3 | last_functional_compatible (private) | EXACT | -- (LastOK: its fields cont, rat, sfin, sinf, coef, avg are hypothesis (d) of L2; defn, pos, fin, fin' are the standing hypotheses of L2 on $V'_N$ and (a)) | -- |
| res:P6.S7.R21.L6 | GlobalTheory.KJInf.howeSpan_all | EXACT | -- (HoweSpan, lft, mvZ, subY, Vn, IsUni, IsInv; $1\le a\le b$ fixed before the lemma) | -- |
| res:P6.S7.R21.L7 | GlobalTheory.T.compactUnitaryAverage_fockPolynomial_jetFunctional | EXACT | -- (JetInVV, OntoUni incl. continuity, substF $=Q(h^{\mathsf T}Z\bar r)$, invTrK $=(g^{-1})^{\mathsf T}$) | -- |
| res:P6.S7.R21.L8 | GlobalTheory.T.exists_dual_integral_arrowKernel_fock_eq_fockComp_top | EXACT | -- (row part: lastColumnArrow_realAverage_functional; $C_{\mathsf d}$ includes the standard points) | -- |
| res:P6.S7.R21.L9 | GlobalTheory.funProd_multilinear_sum_eq | EXACT | equivalent one-group form of the two-group Lean statement | -- |
| res:P6.S7.R21.L10 | GlobalTheory.FockTranslate.fockComp_translate | EXACT | specialised to the frames of $\mathsf S$ (Lean: any vertex frames); the added "$\omega(k_1,k_2)f$ is a theta function" is the Weil-datum axiom cited in the proof | -- |
| res:P6.S7.R21.L4 | GlobalTheory.JetsOne.col_real | EXACT | -- (col_real, form_real, col_left, col_fix, psiC_right, form_aut, col_chain/ArrowOK, col_near/NearOK, isMeasDef_of_isTermVol, exists_isTermVol) | -- |
| res:P6.S7.R21.L5 | GlobalTheory.T.normalisedKernelExpansionSum_levelInvariant | EXACT | (e) stronger form: SumOKK dropped, it follows from TLI (`sumOKK_of_theta_local_inputs`) | -- |
| res:P6.S7.R21 | GlobalTheory.T.twisted_pairing_identity | EXACT | stronger form: SumOKK dropped (`sumOKK_of_theta_local_inputs`) | -- |
| res:P6.S7.R22.use | GlobalTheory.RowTestAssembly.test_vector_at_datum_of_join | EXACT | remark; SiegelSetUnitary, HoweDualityReal are fields of TLI, HeckeTateFunctionalEquation is part of res:A.4.6 (in R10b.Inputs) | -- |
| res:P6.S8.R02.L1 | Formalism.REAL.UJ | EXACT | -- (UJ, KG, Jm, IsKTypeOf, CDom, rhoC, rhoN, rhoHol, Mode, nMode, sModes, rM, pB, dZ, barM, dM, OmP, rP, dMode, ShapeM, IsCutFn, IsProfile, IsKoszul, famF, IsDS, lowK, vNormSq, dsChar, halfDim, weylDenom, wtVal, compactWeyl, IsRegSS, HasTrace, HasOrbInt) | -- |
| res:P6.S8.R02.L7 | GlobalTheory.PsCo.Pc1.stProfile_holds | EXACT | (c) states $\phi_s\in\mathscr S_{\max\deg P_l}$, slightly stronger than StFam's "some $d$", immediate from the definition | -- |
| res:P6.S8.R03.L1 | GlobalTheory.T.unitaryTorus_equiv_centralizer_with_measure | EXACT | -- (plus torusElement_charpoly_regular_centralizer, normClasses_iff_conj..., centMeas) | -- |
| res:P6.S8.R03.L2 | GlobalTheory.T.finite_unitaryTorusNormClasses_at_all_places | EXACT | -- (local_stable_orbital_integrals_well_defined, PhiOK) | -- |
| res:P6.S8.R03 | GlobalTheory.PsCo.Pc.realStableX | EXACT | stronger form: only (i) = `IsPCG.orb_noncompact` of IsTestArchGX assumed (the only field the Lean proof uses); ArchO, PhiReal, glChar, hiWt ($\lambda-\delta$), dsChar checked | -- |
| res:P6.S8.R05.L1 | GlobalTheory.Proof.parabolic_and_constant_term.testFnConstTermVanishX | EXACT | -- (HypH, IsTestFnGX, UnipIntegralsVanish) | -- |
| res:P6.S8.R05.L2 | GlobalTheory.T.cuspidalOperators_vanishingRadicalIntegrals_unitaryGroup | EXACT | -- (CuspTraceClass, CuspidalOperators, all eleven fields of IsCuspidalOp, RadicalIntegralsVanish) | -- |
| res:P6.S8.R05.L3 | GlobalTheory.T.isRegularSemisimple_of_testFunction_ne_zero | EXACT | Lean hypothesis IwahoriEigenvalues is a theorem (`iwahoriEigenvalues`) | -- |
| res:P6.S8.R06 | GlobalTheory.PsCo.SpecX.main | EXACT | stronger form: finiteness of the multiplicities (Lean uses `toNat`); SpecTraceX, IsIrrFam unfolded | -- |
| res:P6.S8.R08 | GlobalTheory.T.stableOrbitalIntegral_preserved_latticeIsometry | EXACT | (b) = phi_map with PhiOK; (a), (c) stronger forms (see observation 2) | -- |
| res:P6.S8.R09.L5 | GlobalTheory.GoodNoFixed.fixedVectorBlocks | EXACT | stronger form: only (Cu) of IsCuspDatum assumed (mono, irr, infl not needed; argument checked) | -- |
| res:P6.S8.R09.L6 | GlobalTheory.GLq.Label.squarefree_series | EXACT | -- | -- |
| res:P6.S8.R09.L7 | GlobalTheory.GoodProjHypH.hypH_of_goodProj | EXACT | stronger form: (C3), (C4) instead of Given; $g_h\ge5$ from the datum | -- |
| res:P6.S8.R09.L8 | GlobalTheory.ProjectedLift.liftsExist_rows | EXACT | -- (exists_splitFrame_principalLevel_finiteGroup, IsBaseFrame = (C2), IsLevelLift, LiftsExist, not_isConjPl) | -- |
| rem:P6.S8.R09.standing | (remark) GlobalTheory.LiftRows.Given | EXACT | Given = core, params, irr, types, guard, gapR; GoodTypes (three clauses), QGuard, grp_record = (C3) checked; first root of R09 hypotheses as listed | -- |
| res:P6.S8.R09.L2 | GlobalTheory.T.exists_typeVector_of_good_level_representation | EXACT | stronger form: (C1)-(C4) instead of Given | -- |
| res:P6.S8.R09 | GlobalTheory.T.twisted_multiplicity_one | EXACT | stronger forms: HarishChandraAnalyticity and FlathFactorisation omitted (unused in the Lean proof); (b) under (C1)-(C4), (H1)-(H3) | -- |

## Details

### res:P6.S7.R13.L1 (DEVIATION, corrected)

Lean (`GlobalTheory.T.given_opposite_gridPaths_and_determined_by_edges`):
`∀ {X Y : Node} (p q : Path T X Y), OnGrid m t p → OnGrid m t q → edges p = edges q → p = q`, and
(`gridPath_cut_at_square_swap_route`) `i < m → j < m → ∀ {X Y} (p : Path T X Y), OnGrid m t p → PassesThrough i j (edges p) → ∃ A Bp, p = (A.comp (routeSmall t i j)).comp Bp ∧ ... ∧ edges ((A.comp (routeBig t i j)).comp Bp) = flipPath i j (edges p)`.
The two clauses bind their own indices. The printed (a) bound $i,j,i',j'$ as endpoint indices of the uniqueness clause
and then, in the same item, "if $i,j<m$" for the square, which can be read as a condition on the endpoint indices just
introduced. Either reading is true; the statement is now unambiguous: the endpoint vertices are
$(V_{i_0j_0},V_{i_1j_1})$ with $0\le i_0,j_0,i_1,j_1\le m$. The proof binds its own letters and is unaffected.

## Observations for the editors (no statement change)

1. `res:P6.S8.R06`: the statement assumes res:A.6.1 and res:A.6.3 (as the Lean root does); the printed proof also uses
   res:A.6.2 and res:A.6.6, as Remark rem:P6.S8.R06.lean says. `res:P6.S8.R09`, which applies R06, assumes A.6.2 but not
   A.6.6 (the Lean root assumes FlathFactorisation but does not use it).
2. `res:P6.S8.R08`(c): the Lean root is stated for $\iota$ with all of (I1)-(I3) of res:P6.S8.R01(h) (`IsFinIso.frame`);
   the printed statement drops (I3) except for invertibility, and its proof uses Jacobowitz's classification
   (res:A.4.3), which neither R08 nor R09 assumes. The statement is true; the dependency is not listed.
