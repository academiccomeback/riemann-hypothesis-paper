# Evidence for P6_S6_a.tex (Part VI, section 6, chunk 1 of 8: units P6.S6.R01 to P6.S6.R10a)

Writer: P6_S6_a writer. Lean read with `rhq.py src/sig/file/sql` and `rhx.py show/find/users/deps`.
Marks: PROOF-READ (body read, text follows it), STATEMENT-READ, INFERRED.

## General remarks (for the editors)

- File order respected. One auxiliary lemma added: **P6.S6.R05.L1** (twists, conjugates and duals of the
  polynomial models), placed before R05. Reason (order defect of the blueprint): the Lean proof of R05 (a)
  (`contracts_fockOne`) uses `iso_twist_conj`, which uses `GlobalTheory.T.iso_unitaryIrrep_conj_dual` and
  `GlobalTheory.T.iso_twist_detU_pow_irr_of_weight_shift`, i.e. roots of the LATER unit R06 (parts (b),(c)).
  The lemma proves exactly these facts (plus the Hom/dual identity `nonempty_invFun_dual_tprod_equiv`);
  R06 (b),(c) then cite it. Editors: either keep R05.L1 or move R06 before R05 (order check to be re-run).
- Notation (rule W6), proposals to the editors: N^R_j, N^C_i (Lean nR, nC; the census writes n_R, n_C, but n is a
  fixed letter); entries written in bold (a,c,v,u,b,e), as the HC parameters of P3.S4.R01; the gap is \mathsf g_C;
  the finite place set of R01-R07 is \Upsilon; parameter lists par_psi, par_big, par_base, par_sm; blocks blk.
  In R08-R10a the Lean letters t (twist tuple) and a (test index) collide with fixed letters: tuples are written
  \mu \in Tup (as in P13.S1.R03, P14.S4.O00b), test indices \mathfrak i, finitely supported data \varpi.
  NOTE: the sibling chunk P6_S6_b uses "twist t" and "index a" for the same objects; editors to harmonise.
- Blueprint gap: no unit of the paper defines the grid datum (`GlobalTheory.ChiGrid.GridData`), its Weil datum
  (`GridData.Weil`), volume datum (`GlobalTheory.FunObj.Vol`), the real datum (`Formalism.IndefR.Links.RealDat`),
  the face, the family datum (`Formalism.L2.DIV.FamIn`) or a choice (`GlobalTheory.RowTest.Choice`), although
  R08-R10a and all later units of P6.S6/P6.S7 are stated in their terms. R08 (b) now records them at one level
  of unfolding (components named); their axioms are a ledger entry (Remark rem:P6.S6.R08.ledger).
- Conventions made explicit: coordinates from 0; the action of nabla_N(mu) is det(g)^{mu_{N-1}} f(g^T X)
  (verified: `Formalism.BasicNotions.sqAct` = detPow(detShift) * rowAct(g^T), and `leftRep_prod`:
  leftRep g = rowAct(g^T), rowAct(A) f (X) = f(AX)); hw(p) is defined only on indices < |p| (Lean `getD` junk value
  0 beyond the length is never used); `Int.toNat` in `hwVec` written as max(.,0).

## P6.S6.R01 (definition, Ready C) -- sizes, entries, parameter lists, the Fock chain

Declarations:
- `MinorOrderedEntries.{linSub, detU, detChar, twist, Pol, homMat, fock, leftRep, minor, hwVec, weylSub, weylRep,
  hw, block, Sizes, Entries, Entries.orderList, Entries.Good, psiPar, bigPar, basePar, smallPar, Sizes.nR, Sizes.nC,
  nC_succ, embedE, embed1, embed, Gc, rowComp, rowFock, colFock, piTprod, psiWt, baseWt, psiRep, baseRep, OM, omRep,
  invFun, intertw, Interlace, Interlacing, OneLine}`: whole file MinorOrderedEntries.lean (lines 1-365) read:
  PROOF-READ. Computation of the action: linSub(M) f = f(M^T x); homMat(g,h) = h (x)_K conj(g); hence
  fock(g,h) f(X) = det(g)^alpha det(h)^beta f(h^T X conj(g)) (INFERRED from the definitions, checked by hand).
- `GlobalTheory.RowReal.rowSizes`, `rowEntries`, `rowSizes_nR`, `rowSizes_nC` (RowSizesNR.lean 1-88): PROOF-READ.
- `GlobalTheory.ChiGrid.{sLen, nRk, bigN, cloudLen, GapBound, gap, isLeast_gap, cen, num}`
  (LeastSplitAuxiliaryPrimeThetaChainSpec.lean 119-160): PROOF-READ.
- `GlobalTheory.SignedHC.GridData` (structure), `.a, .vHalf, .mid, .NearMid, mid_eq, a_pred, a_sub_a, nearMid_of_floor`,
  `extend`, `ofHCParam`, `ofHCParam_spec` (StrictInterlaceIffDescEnum.lean 730-1011): PROOF-READ.
- `Formalism.BasicNotions.HCParam` (Params.lean 50-70): STATEMENT-READ (matches P3.S4.R01 (a), 0-indexed).
- `Formalism.BasicNotions.D7` fields `R, what2, eTau, hc, hcW...`: STATEMENT-READ (field list only).
- `GlobalTheory.RowReal.rowEntries_good` (PairwiseFlatMapBand.lean 32-239): PROOF-READ (lines 32-210 read; the
  route is the band argument: segments in disjoint ordered intervals, `pairwise_flatMap_band`). The printed proof
  follows it; the facts used: g > s+2 (from `isLeast_gap`: 2 bigN^3 + 2 sLen + 2 < g), NearMid of the centres,
  HC inequalities u_i>v_i>u_{i+1}, u_k > -b_1, e_j-b_j >= (t+3)/2, b_{j+1}-e_j >= (t+3)/2.
STATEMENT PASS: no Lean identifier remains. Index translation: c_i = cen(i+1) = floor((a_i+a_{i+1})/2);
v_i = v_{i+1} (paper 1-indexed), u_i = v_{i+1} - 1/2 (NOT the HC u!), b_j = b_{j+1}, e_j = e_{j+1};
a_l = v_1 + 1/2 + (m+1-l) g. s = r + 6 = k+m+5. The gap g_C = max of three ceilings (`gap`).
Sketch vs Lean: the sketch says "entries ... as in old Definition 12.3"; the Lean definitions are printed in full.
The assertion "P_C(tau) good" is the root `rowEntries_good` (a theorem root of a definition unit); its proof is
printed after the definition.

## P6.S6.R02 (lemma, Ready A) -- combinatorics of good entries

- `GlobalTheory.T.strictInterlace_ganGrossPrasad_big_small` (wrapper): PROOF-READ.
- `GlobalTheory.StrictInterlace.{Alt, Alt.append, Alt.interlace, Above, alt_flatMap, block_succ, mem_block,
  alt_block_upper, alt_block_lower, seg_upper, seg_middle, seg_lower, interlace_big_small}`
  (StrictInterlaceGanGrossPrasadBigSmall.lean 1-128): PROOF-READ. Printed proof follows the segment-by-segment
  alternation (Alt); the integrality step in the lower segments is the one of `seg_lower`.
- `GlobalTheory.OneFunctional.interlace_weights` (FinrankInvFunBranch.lean 199-221): PROOF-READ.
- `MinorOrderedEntries.{length_block, length_psi, length_big, length_base, length_small, hw_exact, block_odd,
  block_even, hw_of_half, hw_of_int, even_nR, odd_nC, psi_half, base_int, hw_psi, hw_big, hw_base, hw_small}`:
  PROOF-READ.
- `Formalism.MainNotions.PrimeDegreeVariant.Interlace`, `Formalism.BasicNotions.DomWeight`: STATEMENT-READ.
Sketch vs Lean: agree. (ii) holds for base/small without goodness (Lean hw_base, hw_small have no Good hypothesis);
stated so.

## P6.S6.R03 (lemma, Ready C) -- weight chains

- `GlobalTheory.T.exists_ganGrossPrasad_row_weights`, `..._column_weights` (wrappers): PROOF-READ.
- `GlobalTheory.OneFunctional.RowWeights.exists_row_weights` and helpers (`Follows`, `follows_*`, `bigPar_pairwise`,
  `hw_big_anti`, `bigPar_block`, `nR_succ`, `cast_half`) (ExistsGanGrossPrasadRowWeights.lean 1-231): PROOF-READ.
- `GlobalTheory.OneFunctional.ColumnWeights.{kap, ent, ent_succ, ent_add, ent_block, ent_base, hw_odd, small_sublist,
  small_int, exists_column_weights}` (ExistsGanGrossPrasadColumnWeights.lean 1-142): PROOF-READ.
- `GlobalTheory.OneFunctional.StepW`, `Formalism.BasicNotions.DomWeight.dual` (w_i = -lam_{N-1-i}): PROOF-READ.
STATEMENT PASS: StepW written as Step_{N'}(lambda; alpha, beta); DomWeight = dominant weight; dual written lambda^vee.
Route difference: the strict decrease of par_big is taken from R02 (iii) instead of Lean's separate
`bigPar_pairwise` (Follows argument); equivalent. Explicit formulas lambda_j and kappa_i are those of Lean.

## P6.S6.R04 (proposition, Origin R, Ready A) -- (GL_a,GL_b)-duality, unitary twisted form

- `GlobalTheory.GLDuality.nonempty_equiv_polyRep` (SqRepTopVecOfUnitriangular.lean 136-189): STATEMENT-READ
  (the archive's own proof, dom 67, not reproduced; W4).
- `GlobalTheory.GLDuality.{matRep, matRep_apply, eval_matRep, matRep_one_left, Part, pad, pad_w_of_lt, pad_w_of_le,
  pad_injective, polyRep, pieceRep}` (IrreducibleDistinctUnitary.lean 1-105): PROOF-READ (definitions).
- `GlobalTheory.OneFunctional.iso_directSum_fockOne` (FockOnePlaceIsoDirectSumPartitions.lean 10-31): PROOF-READ.
- `GlobalTheory.T.fockOnePlace_iso_directSum_partitions` (wrapper): PROOF-READ.
- `GlobalTheory.T.outerTensor_fockOnePlace_iso_unitaryFock` (wrapper), `GlobalTheory.OneFunctional.FockTensor.outer2_fockOne_iso`
  (35-51): PROOF-READ (uses `GlobalTheory.PolyTensor.exists_piTensor_equiv`: STATEMENT-READ).
- `GlobalTheory.OneFunctional.fockOne`, `conjU`, `irr` (NonemptyInvFunEquiv.lean): PROOF-READ.
Reduction: (ii) to Goodman-Wallach Thm 5.6.7 / Howe 1989 (A.5.11), with (i) (nabla_M(mu) irreducible rational of
highest weight mu) proved from P5.S2.R17 and the Borel-eigenvector computation, plus the theorem of the highest
weight (GW Thm 3.2.5). Comparison of conventions: GW action f(y^t x z) with k=N', n=N, (y,z)=(h,g) equals the
archive's matRep action f(h^T X g) (`eval_matRep`). (iii),(iv) follow the formalization. RefCheck pending
(theorem numbers in GW to be verified by the editors). Results used not in deps: P5.S2.R15 (definition of nabla).

## P6.S6.R05.L1 (new lemma) -- twists, conjugates, duals

- `GlobalTheory.T.iso_twist_detU_pow_irr_of_weight_shift` (wrapper), `GlobalTheory.OneFunctional.iso_twist_det_irr_shift`
  (IsoTwistDetIrrShift.lean 39-49): PROOF-READ (uses `nablaSq_eq_of_weight_shift`, `detPow_detShift_of_weight_shift`:
  STATEMENT-READ by name).
- `GlobalTheory.T.iso_unitaryIrrep_conj_dual` (wrapper), `GlobalTheory.ConjDual.{map_rowAct, bil, bil_apply, bil_rowAct,
  bil_conj, toDual, toDual_injective, detPow_conjU, iso_conj_dual}` (IsoUnitaryIrrepConjDual.lean 1-78): PROOF-READ.
  Route difference: `bil_rowAct` rests on `fockRowAdj` (adjointness of row substitution for the Fischer form, all A);
  the text uses only unitary A and proves it by the Bargmann-Fock integral (invariance of the Gaussian measure);
  equivalent for the use made. Positivity `fockPos` and the conjugation stability `dualWeylMap`: cited as
  P5.S2.R01/R11, A.8.5.
- `GlobalTheory.OneFunctional.iso_twist_conj` (FinrankInvFunBranch.lean 127-137): PROOF-READ.
- `GlobalTheory.T.nonempty_invFun_dual_tprod_equiv_intertwiningMap` (wrapper), `GlobalTheory.OneFunctional.nonempty_invFun_dual_tprod_equiv`
  (NonemptyInvFunDualTprodEquiv.lean 9-45): PROOF-READ.
- `GlobalTheory.Branching.intertwining_unitary_eq_zero`, `isIrreducible_smallRep_unitary`: STATEMENT-READ (= P5.S2.R17).
Results used: P5.S2.R01, P5.S2.R11, P5.S2.R15, P5.S2.R17, A.8.5.

## P6.S6.R05 (lemma, Ready C) -- contraction of one Fock factor

- `GlobalTheory.OneFunctional.Contracts`, `Contracts.congr` (NonemptyInvFunEquiv.lean 98-121): PROOF-READ.
- `GlobalTheory.OneFunctional.contracts_fockOne` (FinrankInvFunBranch.lean 139-183): PROOF-READ.
- `GlobalTheory.T.contracts_of_iso_directSum'` (wrapper), `GlobalTheory.OneFunctional.contracts_of_iso_directSum`
  (ContractsOfIsoDirectSum.lean 11-91; lines 11-80 read, last 10 lines of the kernel step INFERRED as the obvious
  conclusion l = c o pi): PROOF-READ.
- `GlobalTheory.OneFunctional.Contracts.outer` (FinrankInvFunBranch.lean 29-72): PROOF-READ; uses
  `GlobalTheory.T.exists_piTensor_tmul_piTensor_linearEquiv_piTensor_tmul` and
  `GlobalTheory.T.piTensorProduct_map_surjective_and_dual_vanishes`: STATEMENT-READ (by use); the printed proof
  replaces the latter by the standard description of ker(tensor of surjections).
- `GlobalTheory.T.contracts_tensorProduct_chain` (wrapper), `GlobalTheory.OneFunctional.contracts_chain`
  (ContractsTensorProductChain.lean 86-190; lines 86-155 read, the remaining 35 lines (the invariance of L' under
  tuples with g_m = 1) INFERRED from the visible structure): PROOF-READ (partial, see INFERRED).
- `GlobalTheory.T.tensor_representation_intertwiner_compat` (wrapper), `GlobalTheory.OneFunctional.finrank_invFun_two_contractions`
  (TensorRepresentationIntertwinerCompat.lean 77-118): PROOF-READ (helpers `iso_tprod_shuffle`,
  `finrank_invFun_eq_of_surjective`, `dual_eq_zero_of_map_eq_zero`: STATEMENT-READ by use).
Sketch vs Lean: the sketch's (c) "two chains glued at the end" is Lean `finrank_invFun_two_contractions`
(general Gamma, kernel conditions relative to the subgroups acting trivially on the other factors); stated in the
Lean form as (d); the chain statement is (c).
Results used not in deps: P6.S6.R05.L1, P6.S6.R03 (Step notation).

## P6.S6.R06 (lemma, Ready C) -- identifications of the models

- `GlobalTheory.T.outer_irr_iso_weylRep_of_pos` (wrapper), `GlobalTheory.OneFunctional.WeylTensor.{span_orbit_eq_top,
  span_orbit_outer, iso_span_orbit, leftRep_prod, hwVec_eq, coe_irr_apply_eq_detU_pow_smul_act, outer_irr_iso_weylRep}`
  (OuterIrrIsoWeylRep.lean 1-270): PROOF-READ (`exists_piTensor_mvPolynomial_prod_equiv`: STATEMENT-READ).
- `GlobalTheory.T.unitaryIrrep_comp_conj_iso_dual` (wrapper), `GlobalTheory.OneFunctional.iso_irr_comp_conjU`
  (UnitaryIrrepCompConjIsoDual.lean 61-101): PROOF-READ at the level of its structure; it uses the explicit map
  `GlobalTheory.ValCmp.exists_posOk_dual` (STATEMENT-READ). ROUTE DIFFERENCE: the text proves
  nabla(mu) o conj = nabla(mu)^* = nabla(mu^vee) by L1 (ii) and the highest weight of the contragredient
  (-w_0 mu) with R04 (i) and the theorem of the highest weight; equivalent.
- `GlobalTheory.OneFunctional.iso_dual_dual` (184-188): PROOF-READ.
- `GlobalTheory.OneFunctional.finrank_invFun_outer` (73-118): PROOF-READ.
- `GlobalTheory.T.iso_dual_outer_outer_dual` (wrapper; target `iso_outer_dual`): STATEMENT-READ ((e) is standard).
Sketch vs Lean: (d) in Lean is the "dimension 1 for all tau implies dimension 1" form, not "invariants of an
outer product = tensor product of invariants"; the Lean form is stated.
Results used not in deps: P6.S6.R04 (i), P6.S6.R05 (b), P6.S6.R05.L1.

## P6.S6.R07 (theorem, Ready A) -- one invariant functional

- `GlobalTheory.OneFunctional.oneLine` (FinrankInvFunBranch.lean 248-311): PROOF-READ in full; printed proof
  follows it step by step (row chain, column chain, end factors j1/j2, two contractions h2 with the explicit
  group elements of the kernel conditions, factorisation h3 through g -> g^C_m, finrank_invFun_outer, branch).
- `GlobalTheory.OneFunctional.finrank_invFun_branch` (189-198): PROOF-READ.
- `GlobalTheory.Branching.comult_unitary` (BranchesAlongOfIrreducible.lean 123-129): STATEMENT-READ (= P5.S2.R20).
- `GlobalTheory.Branching.{sqRep, unitaryIncl, smallRep, resRep, embGL_apply}` (FiniteIntertwining.lean): PROOF-READ
  (definitions); the embedding diag(g,1) of P5.S2.R15 (`embGL`, fromBlocks with finSumFinEquiv) equals Lean `embed1`.
- `nR_pos, nC_pos, nR_lt, nC_lt, iso_dual_comp` (226-247): STATEMENT-READ.
- `MinorOrderedEntries.Interlacing`, `exEntries`, `exEntries_good`, example: PROOF-READ (not in the cone; remark).
Results used not in deps: P6.S6.R05.L1 (iii). (deps P2.S4.R01a and A.8.5 of the blueprint are not used.)

## P6.S6.R08 (definition, Ready C) -- definite periods, generic periods, the eventual quantifier

- `GlobalTheory.RowClaim.{HidaSetting, ChP, Big, LinK, InjK, ConstK, SumOKK, FormulaAt, Formula2K, SumRatK}`
  (FormulaAt.lean 1-92): PROOF-READ (definitions).
- `GlobalTheory.RowClaim.{xiVals, PolRow, PolDown, PolCol, colPath, colFam, oppPure, oppTens, oppArgs, IsFlipFin,
  movedVec, defPer, IsTermVol, defTot, formTop, colFn, ProjAt, FlipAt, UnfoldAt, JetsAt, Step*}`
  (StepUnfold.lean 1-133): PROOF-READ (definitions).
- `GlobalTheory.RowReal.{formGen, genPer, GenConv}` (DefPerEqGenPer.lean 1-55): PROOF-READ.
- `GlobalTheory.RowTest.{Choice (13 fields), Guard, Choice.form, psiK, ConvK, cTot, vK, Choice.RealOK, IsBase, Is,
  AtScale}` (ExistsMatchOver.lean 115-216): PROOF-READ (definitions).
- `GlobalTheory.FunObj.{Vol, rowPath, downPath, oppPath, rowFam, downFam, liftP, PathConv, liftT, TotConv, thetaChi,
  stabilizerEmbedding, embTop, besInt, Bplus, BplusConv, fPsiPhi}` (BplusOfEquivariant.lean 40-330): PROOF-READ.
STATEMENT PASS (partial; Ledger remark rem:P6.S6.R08.ledger):
- Complete: the quantifier structure of Big (exists C_F0, forall eps, C_F >= C_F0, exists x_0, forall points with
  size data of exponent eps and scale >= x_0, forall Gamma Pl0 Tup A Ks R F with HidaSetting, forall admissible choices
  at scale (C_F, b)); defPer, defTot, IsTermVol, formTop, colFn, genPer, GenConv, B^+, psi_K relative to the named
  components; HidaSetting fields hF (H4), fin (H13), stdX (H17), betaX (H18) in full.
- Not unfolded: fields size, eser, host, core, mu_off, mu_used, mu_ne, mu_conj, mu_on, grp, guard, fullY, fullX, std
  of HidaSetting; the structures GridData (GlobalTheory.ChiGrid.GridData), GridData.Weil, RealDat, Face, FamIn,
  RealVec, ChainVec, RealMatch, SumChoice, ClassReps, IsSquareConst, Over, IsRow.
- (H12) is stated as "a guard condition implying the guard of the choice" (Lean `QGuard`; its consequence `Guard`
  via `guard_of_qGuard` PROOF-READ).
Sketch vs Lean: the sketch calls the grid nodes V_{m,m}, U(V^top_0) etc.; agree. The sketch's claim
"defPer = genPer at eta = R.prX.flip ch.cv.v" was not verified (not printed; only the tautological specialisation
at F = F_eta is printed). Note "the Lean statement mentions notions introduced later (P13.S1.R03)": these are the
real datum components; P13.S1.R03 (DefBase/DefSide) is a different structure (`Formalism.L2.Indef`), so the
bundling hint does not resolve the gap.

## P6.S6.R09 (lemma, Origin R, Ready C) -- compact real points act on Fock vectors by the model action

- `GlobalTheory.RowReal.exists_fock_transport` (AdaptedFrameOrthonormal.lean 194-220): PROOF-READ.
- `adaptedFrame_orthonormal` (15-42), `topFrame_orthonormal` (46-75), `exists_unitary_change` (98-117),
  `exists_ptTop_conj` (119-137), `trColEquiv`, `trRowEquiv`, `subEquiv`, `linSub_homMat_mul` (139-157),
  `om_fock_top_of_mat` (159-192): PROOF-READ.
- `kappaTop_mul_topFrame` (77-96): STATEMENT-READ.
- `GlobalTheory.T.weil_compactRealPoint_fockVector_substitution`: STATEMENT-READ (the classical Fock-model fact; cited
  Kashiwara-Vergne 1978, Howe 1989, A.5.11).
- `GlobalTheory.T.compactChain_topPair_movedVector_rowCharacter`, `GlobalTheory.RowReal.om_fock_chi`,
  `GlobalTheory.T.movedVector_definitePair_theta_fockVacuum`, `GlobalTheory.T.compactChainTopRowRealPoint_inOrthonormalBasis`,
  `GlobalTheory.T.fockSubstitution_rowStep_rename_unitary`: STATEMENT-READ (by use) only.
LEDGER (Remark rem:P6.S6.R09.ledger): Step 3 (value of the vacuum scalar = determinant twist alpha_j, beta_j /
alpha'_i, beta'_i of R01 (g)) not reconstructed. Entry points: `compactChain_topPair_movedVector_rowCharacter`,
`om_fock_chi`.
Results used not in deps: A.5.11, P6.S6.R08 (b). Deps P3.S1.R01, P4.S3.R11d, P6.S2.R03, A.4.3 of the blueprint not
used explicitly.

## P6.S6.R10 (lemma, Ready C) -- coefficient systems are the Weyl modules of the end parameters

- `GlobalTheory.CoefPsi.coefPsi` (EqZeroOfFockSSelf.lean 396-462): PROOF-READ.
- `GlobalTheory.CoefPsi.La_eq_hw` (350-370): PROOF-READ (uses `GlobalTheory.RowReal.WeightsX.psiPar_props`,
  `length_psiPar`, `GlobalTheory.SignedHC.descEnum_unique`, `card_weight`: STATEMENT-READ by use).
- `GlobalTheory.CoefPsi.exists_equiv` (283-321), `exists_equiv_cast` (332-340): STATEMENT-READ / PROOF-READ (cast).
  ROUTE DIFFERENCE: the isomorphism A^0 is derived in the text from R06 (a),(b),(e) instead of `exists_equiv`.
- `GlobalTheory.CoefPsi.realGL_vtxPt`, `rowComp_zero`: PROOF-READ.
- `Formalism.L2.DIV.VV` (tensor product of the nablaSq in disjoint variables), `rhoK`: STATEMENT-READ.
- `GlobalTheory.SignedHC.GridData.{weightX, lam, tops, cloudHalf, blockC'}` (816-818): PROOF-READ (definitions):
  weightX 0 = {a_l} u {v_i - 1/2, 2<=i<=k} u blocks blk(c_i, s-1) = set of entries of par_psi.
- `GlobalTheory.CoefBase.coefBase` (CastRealAll.lean 134-151): PROOF-READ at the level of its body; its inputs
  `GlobalTheory.CoefBase.core`, `GlobalTheory.T.highestWeight_basePar_eq_neg_lowestKType`, `xPt_eq`, `xPt_inv`,
  `weyl_cast`, `rank_X`: STATEMENT-READ (by use).
LEDGER (Remark rem:P6.S6.R10.ledger): (1) the description of the coefficient system coefPlus (model VV, action
rhoK(invTrK(realGL h)), weight La from weightX) is read from the definitions used in the proof of coefPsi
(INFERRED for the exact form of coefPlus.rho, from the final `exact main`); (2) part (b): identification of the
coefficient system of X' with weight (hw par_base)^vee through `core` and
`highestWeight_basePar_eq_neg_lowestKType` not reconstructed.
Results used not in deps: P6.S6.R02, P6.S6.R03, P6.S6.R06, P6.S6.R08, P6.S6.R09 (notation).

## P6.S6.R10a (definition, Ready C) -- grid choices, test functionals, the four steps

- `GlobalTheory.RowClaim.{ProjAt, FlipAt, UnfoldAt, JetsAt, StepProj, StepFlip, StepUnfold, StepJets, FormulaAt,
  IsFlipFin, oppPure, oppTens, xiVals}`: PROOF-READ (definitions).
- `GlobalTheory.RowTest.{psiK, ConvK, cTot, vK}`: PROOF-READ (definitions; vK = vSum, `vSum` not read).
- `GlobalTheory.FunObj.GridChoice` (structure, InvVolConjLevelOne.lean 185-208) and `.term, .supp, .colAt, .rowAt,
  .IsExpansion, .levTop, .levRow, .Classes, .ptRow, .ptTop, .invGam, .colMap, .rowMap, .pairAt, .classSum, .vCore,
  .sAA, .SumOK` (231-328): PROOF-READ (definitions).
DISAGREEMENT with the blueprint: lean_roots `GlobalTheory.ArchTens.FlipAt` (PlaceSzNonneg.lean 32-34: a bound
|Tflip| <= C m^2 bigN^2 placeSz at the base tuple) and `GlobalTheory.IndefiniteRowSideFullHecke.InfiniteCoordinateUnfold.UnfoldAt`
(InfiniteCoordinateUnfold.lean 50-78: an unfolding statement for volume integrals over a stabiliser) are NOT the
steps of this unit; they are false resolutions of the census names FlipAt, UnfoldAt. The unit follows the census
(`GlobalTheory.RowClaim.{FlipAt, UnfoldAt}`); bare roots `classSum`, `ProjAt` resolved to
`GlobalTheory.FunObj.GridChoice.classSum`, `GlobalTheory.RowClaim.ProjAt`. Both resolutions STATEMENT-READ.
Editors: correct lean_roots of P6.S6.R10a. (The two foreign predicates have users inside the cone:
`GlobalTheory.ArchTens.Unfold.archimedean_tensor_unfold_datum`, `GlobalTheory.VolumeUnfolding.unfoldAt`; they belong
to other units.)
STATEMENT PASS (one level; Ledger remark rem:P6.S6.R10a.ledger): not unfolded: unfTerm, unfSupport, Tflip,
FlatIntegrable, Reps.through, stair, aaScalar, Std, Normal, kkMap, brPair, WtOK, ReadOK,
Formalism.L2.Col.Br.Interlace, SameShift, vSum (v_K = s_AA * vCore taken from the census, INFERRED), and the maps
j_X, Theta_mu, psi_C, form_C, e_0 of the real datum/choice. B^+ and psi_K are defined in R08 (b) (needed there for
the real condition of admissibility) and recalled in R10a (a).

## Ledger entries (summary, with Lean entry points)

1. R08: axioms of the grid datum / Weil / volume data / real datum / choice and 14 of the 18 Hida conditions
   (entry: `GlobalTheory.RowClaim.HidaSetting`, `GlobalTheory.RowTest.Choice`, `GlobalTheory.ChiGrid.GridData`).
2. R09: vacuum scalar on the moved vector (entry: `GlobalTheory.T.compactChain_topPair_movedVector_rowCharacter`,
   `GlobalTheory.RowReal.om_fock_chi`).
3. R10: (b) weight of the coefficient system of X' (entry: `GlobalTheory.CoefBase.core`,
   `GlobalTheory.T.highestWeight_basePar_eq_neg_lowestKType`); (a) definition of coefPlus read from use.
4. R10a: local unfolding model and v_K (entry: `GlobalTheory.FunObj.GridChoice`, `vSum`).

## Build

`python build_section.py sections/P6_S6_a.tex --name P6_S6_a`: OK, **23 pages**, 0 undefined control sequences,
22 undefined references (other sections), 0 multiply defined labels, 10 overfull boxes > 10pt (max 46pt).

## REVIEW RESPONSES (referee P6_S6_a, repair in place; review file reviews/P6_S6_a.review.md)

- F1 (major, R08/R10a, lifts depend on the volume datum): fixed. R08 (b) now defines the theta kernel $\vartheta_{\mathfrak a}(\varphi)$ as datum of the Weil datum and $\mathrm{lift}^{\mathsf M}_{\mathfrak a}(\varphi;F)(h)=\int_{\mathcal F_{\rm src}}\vartheta_{\mathfrak a}(\varphi)(g,h)F(g)\,d\nu_{\rm src}(g)$, $\mathrm{Conv}^{\mathsf M}$, $\mathrm{Lift}^{\mathsf M}_{\mathfrak p}$, $\mathrm{Conv}^{\mathsf M}_{\mathfrak p}$ and finite combinations (Lean `FunObj.liftA` = `Formalism.IndefR.Lift.liftInt (M.ν src) (M.fd src) kerA`, `LiftConv`, `liftP`, `PathConv`, `liftT`, `TotConv`: PROOF-READ by the referee); $\theta_\chi$, $B^+$, $\psi_K$ use the volume datum of the choice; defPer, genPer, GenConv use $\mathsf M'$; ConvK, FlipAt, UnfoldAt, JetsAt name their volume data.
- F2 (major, R08, colFn without coefficient extension): fixed. $\mathrm{ext}^+\Psi(h)=\rho^+(h^{-1})\Psi(h_f)$ defined (Lean `CoefA.ext`, `pairVec`: PROOF-READ); $\mathrm{colFn}(\mathfrak i)=\langle\xi,\mathrm{ext}^+\mathrm{col}(\mathfrak i)\rangle$, $\mathrm{col}(\mathfrak i)$ a $W^+$-valued function on $G_f(V^{\rm top}_0)$; genPer and GenConv use $\langle\xi',\mathrm{ext}^+\mathrm{col}(\mathfrak i)\rangle$.
- F3 (major, R08/R10a, totality conventions): fixed. Bochner convention stated in R08 (b); in R10a (d) the finite-support sum $\sum'$ (Lean `∑ᶠ`) is defined and used in classSum, vCore, UnfoldAt; $0^{-1}:=0$ stated for invGam and for $(z_\mu c_{\rm tot}(\mu))^{-1}$ in FlipAt; the expansion in vCore is "given by a fixed choice function (arbitrary if none exists)" (Lean `Classical.epsilon`); "finite class sets" corrected to "class sets" (finiteness is `SumOK.cls`); a sentence records that under SumOK the sums are finite and vCore is independent of the choice function (from `SumOK.fin`, `SumOK.cls`, `SumOK.ex`, `SumOK.indep`).
- F4 (major, R08 uses objects of R10a): fixed by moving the definitions of grid choices, coset families, local unfolding terms, supports and levels from R10a (c), (d) into R08 (b) (before choices); R10a (c) now points back; Lean names `FunObj.GridChoice`, `.term`, `.supp`, `.levTop`, `.levRow` moved from the secondary list of R10a's \Lean line to R08's (first roots unchanged). Editors: the dependency R08 -> grid choice is real in Lean (`Choice.S : SumChoice`, `SumChoice extends GridChoice`); blueprint deps/order to be updated.
- M1 (minor, R08, frames): fixed ("frames in which the Gram matrix is diagonal with entries ±1, orthonormal at definite vertices"; Lean `W.onb_is`, `posOnb_of_sig`).
- M2 (minor, R08, H6-H9, H12): fixed; (H6)-(H9) stated in full from `RealDat.tup_mu_off/used/ne/conj` (PROOF-READ, one-line abbrevs), (H12) as `QGuard = QHalf ∧ Q_S q N(c) ∉ P` (PROOF-READ; `QHalf` not unfolded, in the Ledger); (H10) left at name level (Ledger). Ledger remark updated.
- M3 (minor, R08/R10a, descriptive inaccuracies): fixed ("non-zero" removed from the chain vector, "measurable" removed, the flag `keepAt` added to the local unfolding term).
- M4 (minor, R10a, v_K): fixed; $v_K(\mu,z,\mathfrak i)=s_{AA}\,\mathrm{vCore}(\mu,\Phi_{\mathfrak i},\psi_C(\Psi_{\mathfrak i}),\mathrm{form}_C(\mu,j_Xz))$ printed (Lean `vK = vSum = vPair`, `SumChoice.formC`: PROOF-READ).
- M5 (minor, R10 statement): fixed; preamble no longer imports the "based at $\mu_0$" hypothesis of R09 (absent from `coefPsi`, `coefBase`); (b) says the choice has grid datum $\mathsf G$ and Weil datum $\mathsf W$; $\kappa'_0(g)$ defined by its matrix in the frame.
- M6 (minor, R10 proof and Ledger (1)): fixed; $M(h)_\tau$ is the matrix in the coordinates of $V\otimes_{E,\tau}\C$ (Lean `realGL`); Ledger (1) now records the definitions read (`coefPlus = coefOf LaP posDef_dual (invTrK ∘ realGL)`, `Hilb := VV`, `rhoH` = `rhoK` via `toHilb = refl`, `LaP = La`, `realGL_vtxPt`).
- M7 (minor, R09): fixed; the statement says why the frames are orthonormal (definite vertices when based at $\mu_0$: `defNode_isV`, `posOnb_of_defNode`), defines $\mathrm{pt}^{\rm top}_m=\iota\circ\mathrm{pt}_m$ (Lean `kappaTop`), Step 1 justifies orthonormality; the Ledger now names the inputs of Step 3 (`vacuum_character` / `weilDatum_realPlaces_fockVacuum_character`, `hasInfExp_mu`, `det_compAt_ptTop`; `om_ptTop_movedVec` PROOF-READ). Step 3 itself remains a Ledger entry (classical vacuum-character formula, statement-read).
- M8 (minor, W6 letters): fixed in statements and proofs: R02/R03 list $\psi$ -> $\mathrm{ps}$; R03 indices $r,q,n'$ -> $l',l'',c''$; R05 (d) $p,q$ -> $\pi',\pi''$, criterion $\varepsilon$ -> $\varphi_0$, $J$ -> $\Pi$, $r$ -> $c$, (c) $\psi$ -> $\sigma$, $\pi'$ -> $\pi_{\ge1}$; R06 map $j$ -> $\mathrm{mult}$, $\varepsilon_\tau$ -> $\varphi_\tau$; R07 $n$ -> $N$, $p,q$ -> $\pi',\pi''$, representations $a,b,c,d,x,y$ -> $\rho_{\rm R},\rho_{\rm C},\rho_0,\rho'_0,\rho_m,\rho'_m$; R08/R10a $u$ -> $\mathsf u$, chain vector $w$ -> $\mathsf w$, finite data $d$ -> $\mathsf d$, unipotent variable $n$ -> $\mathfrak n$, standard points $u(\cdot)$ -> $\mathrm{st}(\cdot)$, adelic frames $\beta_j$ -> $\mathsf f_j$ (clash with coset families), path data $\mathbf d$ -> $\boldsymbol\varphi$ (clash with pure finite data), $\tau_i$ -> $\varpi^{\rm pol}$ (clash with places), classes $c$ -> $\gamma$ (clash with square constants), $x_j,y_i$ -> $\mathsf x_j,\mathsf y_i$, host ideal $\mathfrak A$ (= \clsA) -> $\mathfrak a_E$; R09 index $n$ -> $j$, $\mathcal L(u,v)$ -> $\mathcal L(A,A')$; R10 $u$ -> $\gamma$; JetsAt term volume $\mathsf M'$ -> $\mathsf M_1$. Not changed: $f$ for polynomials and functions (local, standard usage). Editors: harmonise $\mathfrak a_E$ with the name of the host ideal in P2.
- M9 (minor, W7): fixed; Lean names removed from the non-ledger remarks after R04 and R07.
- M10 (minor, R04 (i), R06 (b): theorem of the highest weight cited from Goodman-Wallach, not an Appendix A entry): NOT REPAIRED in this chunk (Appendix A is outside the chunk). Editors: add the theorem of the highest weight (GW Thm 3.2.5) and the highest weight $-w_0\mu$ of the contragredient (GW §3.2) to Appendix A (with A.5.11) and check the theorem numbers (RefCheck pending).
- M11 (minor, exposition): fixed (R01 (a) "k,m positive and even"; R03 proof cites goodness and block parities for the half-integrality).
- Build after repair (name P6_S6_a): OK, 26 pages, 0 undefined control sequences, 22 undefined references (other sections), 0 multiply defined labels, 7 overfull boxes > 10pt (max 40pt; all present in the draft).


## CLOSURE (closing editor, job P6_S6_a, 2026-11-30)

Ledger remarks before: 4 (`rem:P6.S6.R08.ledger`, `rem:P6.S6.R09.ledger`, `rem:P6.S6.R10.ledger`, `rem:P6.S6.R10a.ledger`).
After: 2 (`rem:P6.S6.R08.ledger`, `rem:P6.S6.R10a.ledger`, rewritten to list only definitional components that remain unfolded). The labels `rem:P6.S6.R09.ledger` and `rem:P6.S6.R10.ledger` are kept on ordinary remarks ("Formal sources of the proof of ...").
Build `P6_S6_a_close`: OK, 32 pages (was 26), 0 undefined control sequences, 0 multiply defined labels, 7 overfull boxes > 10pt (max 40pt, all pre-existing); undefined references only to labels of other files, all present in `label_index.tsv` (checked by script).

### rem:P6.S6.R08.ledger (definition R08)

- Item: (H1) size rows (`GlobalTheory.IndefiniteRowSideFullHecke.LevelPlusSubgroup.SizeRows`). Kind (1). Cited `res:P6.S9.R06.D1` (a) (R1)-(R13), whose Lean line is this predicate. Read: `HidaSetting` (PROOF-READ, fields), P6_S9_b statement (read).
- Item: (H2) Eisenstein-series tie (`GlobalTheory.GLq.ESerTie`). Kind (3) (definition written out). Read: `ESerTie`, `LabelDatum`, `eSerC`, `HasLabel`, `IsCuspOf`, `hcL`, `ip`, `zOf`, `Pc`, `degL` (all definitions, PROOF-READ). Label datum and labels from `res:P8.S7.R01`; type record `te_g`, `e_g(f)` from the paragraph before `res:P8.S7.R02` (identification `te_g` = `D.ntypes.teichC`, `e_g(f)` = `D.ntypes.eSer`: INFERRED from that paragraph's description).
- Item: (H3) host hypothesis (`Formalism.IndefR.Links.HostHyp`). Kind (1). Cited `res:P14.S4.R10ac.L2` (HH1)-(HH4), whose Lean line names this structure. Read: `HostHyp` (PROOF-READ: interlace, gap, gapR, cloudGap, nodeGap, nodeGapR).
- Item: (H5) core condition (`GlobalTheory.Hk3.Core` = lev, grp, fam, models, chain, thP). Kind (5). The six groups are named in (H5); their clauses (`LevCh.Is` 20 clauses, `RealDat.IsGrp/IsFam/IsModels (21)/IsChain/IsThP (7)`) are not unfolded; kept as item (2) of the rewritten Ledger. Read: `Hk3.Core`, `LevCh.Is`, `RealDat.IsModels` (field lists, STATEMENT-READ).
- Item: (H6)-(H9) domain of the tuples. CORRECTION of the printed statement: `RealDat.mu : HeightOneSpectrum (𝓞 LL) → T`, `RealDat.twPl : Finset (HeightOneSpectrum (𝓞 LL))`, `tup_mu_conj` uses `conjPl` for the involution of LL (`Formalism.DivisionValues.conjPl`, `D7.starLL`). The draft said "places of E"; now "finite places of the coefficient field LL" (res:P3.S4.R02 (P3)). PROOF-READ: `RealDat` fields, `tup_mu_off/used/ne/conj`.
- Item: (H10) (`tup_mu_on`, through `IsPsi`, `delAt`). Kind (3) (definition written out). PROOF-READ: `tup_mu_on`, `Formalism.L2.Host.IsPsi` (ord, triv, tame, ram, atl, split), `Formalism.L2.Host.CharFrame.delAt` (δ' if ℓ = p_de, else δ), `plc` (residue characteristic).
- Item: (H11) group record (`grp_record`). Kind (3) (written at one level; the idempotent e_0 of the type record is named and listed in the Ledger, item (2)). PROOF-READ: `grp_record`, `Formalism.BasicNotions.G0g`, `Formalism.L2.DIV.idemOf`, `Formalism.L2.Host.PiBar(.Div)`; STATEMENT-READ: `NTypes.e0`, `NData.PlG` (index sets of type places, cardinality f).
- Item: (H12) first half (`Formalism.IndefR.FWT.QHalf`). Kind (3). PROOF-READ: `QHalf`, `QGuard`.
- Item: (H14), (H15) full Weil representations (`Formalism.IndefR.WeilFull.IsWeilFull` = datum ∧ inert ∧ real). Kind (3) for (i) and (ii) (written: Weil datum; sphericity at non-split odd places, from `SphInertAtO`, PROOF-READ); (iii) (`RealAtO`, the oscillator formula with `quadOp`, `halfTrJ`, `PairSetup`) described in words and listed in the Ledger, item (2). Read: `IsWeilFull`, `SphInertAtO`, `RealAtO` (PROOF-READ as definitions).
- Item: (H16) standard of sign -1 (`Formalism.L2.Theta.IsStdChar`). Kind (3). PROOF-READ: `IsStdChar`, `AllSome`, `IsCharAF`, `psiInf`.
- Item: theta kernels of a Weil datum (`kerA`). Kind (3): definition printed in (b) (θ_a(φ)(g,h) = (ω_p(x,y)φ)(0), order of (x,y) per arrow). PROOF-READ: `GridData.Weil.ker`, `kerA`, `GridData.toPair`, `pS`, `pT`.
- Item: Fock vectors of a Weil datum (`GridData.Weil.fock` = `pureTensorO` with the Cartan involutions and frames of W). Kind (1): cited the Fock pure tensor of `res:P6.S3.R01` (Fock operators). PROOF-READ: `GridData.Weil.fock`.
- Item: grid characters and splitting characters (part of the grid datum axioms). Kind (3): printed in (b) (infinity type 2c_{l-1}, (G1) of (N3) of P6_S7_a; splitting characters att(χ,η,rk) with χ = χ_{m-i} for right, μ_{j+1}ξ_H(μ) for col/down). PROOF-READ: `ChiGrid.Chars`, `GridData.chr`, `chrS`, `chrT`, `Formalism.IndefR.Lift.attChr`, `Lift.tup`, `LevCh.mu`. Check: c_{l-1}(τ) = ⌊v_1+1/2+(m+3/2-l)g⌋ = cen_{c_g,τ}(l) of P6_S7_a (computed).
- Item: Weil datum: additive character, infinite family, Weil data of pairs. Kind (3): printed in (b). PROOF-READ: `GridData.Weil` (14 fields).
- Item: remaining grid/Weil datum axioms (places datum, vertex conditions, Cartan involutions, signature frames, vacuum and coset vectors; `IsWeilDatumO` beyond R10b.D1). Kind (5): Ledger item (3).
- Item: volume datum (`GlobalTheory.FunObj.Vol`). Kind (3), dismissed: `Vol` is pure data (ν, fd at every node; νN, fdN on the Bessel unipotent), already completely described in (b). PROOF-READ.
- Item: grid choice components and local unfolding terms (`Frames`, `IsSumFrame`, `Std`, `Normal`, `unfTerm`, `unfSupport`, `Tflip`, `Reps.through`, `stair`, `prodLev`). Kind (5): Ledger item (4).
- Item: real vector (`GridData.RealVec` = family of polynomials for the pairs of right(i,0)). Kind (1): cited `res:P6.S9.R06.D1` (c). PROOF-READ.
- Item: "lies over" (`Over`). Kind (1): cited `res:P6.S9.R06.D1` (b).
- Item: remaining choice components (`ChainVec`, `RealMatch`, `SumChoice`, `ClassReps`, `IsSquareConst`, `IsRow`). Kind (5): Ledger item (4).
- Item: family datum, real datum, face as data (`FamIn` 17 components, `RealDat` 46 components extending `LevCh` 18, `Face` 7). Kind (5): Ledger item (1). Shared gap with `rem:P6S5a.ledgerR05` and `rem:P6.S4.R03.ledger` (ii).
- Editorial sentence of the old Ledger (grid choices defined in R08, not R10a; blueprint order): removed from the text (blueprint-only); see the closure report, EDITORS' ITEMS.
- Also made precise in (b): the coefficient system (W^+,ρ^+) (definition from `coefPlus = coefOf (LaP G) _ (invTrK ∘ realGL θ)`, `ChiGrid.La`, `CoefModel.coefOf`, `realGL`, `Formalism.L2.DIV.invTrK`: PROOF-READ); the set PA (exponents of the fractional ideal 𝔞_E = 𝔠_K O_E 𝔟^{-1}: `Host.AA`, `AA0`, `ccE`, `GridChoice.PA_dvd`, `PA_one`, PROOF-READ).

### rem:P6.S6.R09.ledger (lemma R09)

- Item: Step 2, classical substitution formula in the Fock model (`GlobalTheory.T.weil_compactRealPoint_fockVector_substitution`). Kind (2): cited Kashiwara-Vergne 1978, Howe 1989, A.5.11 (as before); now with a pointer to the formal proof (STATEMENT-READ; proof `RowReal.om_fock_compact_all` → `om_pureTensorO_compact_all`, read to line 180).
- Item: Step 3, value of the vacuum scalar. Kind (2): the vacuum character (VC) stated in the form used (T positive definite, S definite of sign ε), cited Kudla 1994 (splitting), Paul 1998 (Fock model, K-action); Appendix A request. The formalization proves it: `GlobalTheory.WeilVacChar.vacuum_character` (PROOF-READ: existence of a Weil datum with η̃-powers `exists_weilDatum_powers_unramifiedEtaTilde` (dom 193, STATEMENT-READ), twist `exists_weilDatum_twist_heckeCharacters`, uniqueness `weilDatum_unique_on_thetaFunctions`); applications `GlobalTheory.VacuumCharacter.vacuum_character` (PROOF-READ), `GlobalTheory.FockRealNeg.om_pureTensorO_neg` and `GlobalTheory.RealFockPos.om_pureTensorO_pos` (PROOF-READ, first 30 lines). Exponent computation (routine, written): top pair from `om_ptTop_movedVec` (PROOF-READ) with `hasInfExp_mu` (STATEMENT-READ) and `det_compAt_ptTop` (STATEMENT-READ); column pair from `om_ptGrid_movedVec` (PROOF-READ) with `hasInfExp_attChr_chi` (PROOF-READ), `colScal`, `rowScal` (PROOF-READ), `FockReal.om_fockIn`, `sgnP`, `realChar` (STATEMENT-READ / PROOF-READ). Exponents checked: α_j = e_j - N^R_{j+1}/2 on det g^R_j, β_j = N^R_j/2 - e_j on det g^R_{j+1}; α'_i = c_{m-1-i} - ⌈N^C_{i+1}/2⌉ on det g^C_i, β'_i = ⌈N^C_i/2⌉ - c_{m-1-i} on det g^C_{i+1}; c_{m-1-i} = cen(m-i) (`rowEntries_c_rev`).
- Item: the moved vector is a theta function and a Fock vacuum (`GlobalTheory.T.movedVector_definitePair_theta_fockVacuum`). Kind (3): sentence + pointer. Proof read: `FockRealVec.vec_theta_fock` (PROOF-READ: normal datum `vac_is`, `FinDatum.vec_eq`, `z_cen`, `FockMove.om_annih`), `FockRealMove.om_fin_fockVac` (PROOF-READ). `movedVec` (PROOF-READ: ω at the standard points, finite-adelic).
- Item: frame statement for j<m (`GlobalTheory.T.compactChainTopRowRealPoint_inOrthonormalBasis`). Kind (3): definition of the point; pointer (STATEMENT-READ) with `exists_ptTop_conj` (PROOF-READ by the writer).
- Item: definiteness of the vertices of the top line and of column m (`GlobalTheory.FunObj.defNode_isV`, `GlobalTheory.RowReal.posOnb_of_defNode`). Kind (3): sentence + pointers. PROOF-READ: `defNode_isV` (vertex conditions `G.isV`; `ChiGrid.colY_isV` for X' = Y_m, signature from the point), `posOnb_of_defNode`.
- The last sentence of the old Ledger (reduction vs formal proof) is now the remark "Formal sources of the proof of R09" (label kept).

### rem:P6.S6.R10.ledger (lemma R10)

- Item (1): description of the coefficient system (W^+,ρ^+). Kind (3): the definition is now printed in R08 (b); the proof of R10 (a) cites it with pointers `coefPlus`, `CoefModel.coefOf`, `ChiGrid.La` (PROOF-READ, definitions) and `CoefPsi.La_eq_hw`, `CoefPsi.realGL_vtxPt` (PROOF-READ by the writer).
- Item (2): part (b), identification of the coefficient system of X' with W_base. Kind (4). New lemma `res:P6.S6.R10.L1` (first Lean root `GlobalTheory.CoefBase.core`, PROOF-READ) with proof: (i) all-plus model of a definite space = irreducible U(N)-representation of highest weight λ - ρ_c (definition of a model, P6.S3.R01 (5); `CompactModel.model_allPos` STATEMENT-READ); (1) ⊗H_τ ≅ W_Pl(N,Λ^∨)^* via R06 (b), (e), (a) (ROUTE DIFFERENCE: the formalization constructs this isomorphism directly, `weyl_kTypeTensor_eq_contragredient_translatesSpan`, STATEMENT-READ); (ii) the invariant pairing is perfect by Burnside and Schur (`exists_perfectPairing_coefficientSpace_tensorModel` = `CoefPairTens.pairEquiv_realAll`, STATEMENT-READ); conclusion by double duality. Proof of R10 (b) rewritten: parameter of M_X = P^B_m = HC^Y_m^∨ (all signs +, R11b (b); m even, no shift), entries = entries of par_base, strictly decreasing, so Λ^∨ = hw par_base (`RowReal.hw_basePar_eq_neg_lowK`, PROOF-READ: `base_mem_Dpar`, `descEnum_unique`, `lowK_allPos`); frames via "lies over" (`CoefBase.xPt_eq`, PROOF-READ; `xPt_inv`, PROOF-READ); B(φ) = φ∘A and the equivariance computation (`CoefBase.coefBase`, PROOF-READ). Statement of R10 (b): hypothesis "given by the models of R" made explicit (models_inf, models_cX, models_prX: PROOF-READ, = IsInfFam θ, cX.Is, IsDualPair θ MX cX prX).

### rem:P6.S6.R10a.ledger (definition R10a)

- Item: the bare names `classSum`, `ProjAt` and the false roots `ArchTens.FlipAt`, `InfiniteCoordinateUnfold.UnfoldAt` of the blueprint. Editorial (blueprint-only): removed from the text; the resolution stays in this evidence file (section P6.S6.R10a) and in the closure report (EDITORS' ITEMS).
- Item: v_K = vSum = vPair (definitions read). Kind (3): already printed in (d) (referee M4); nothing remains.
- Item: local unfolding model (recorded in R08's Ledger). Kind (5): R08 Ledger item (4).
- Item: `FlatIntegrable`, `aaScalar`/`aaVac`, `kkMap`, `brPair`, `WtOK`, `ReadOK`, `Formalism.L2.Col.Br.Interlace`, `SameShift`, `Vol.Is`, `IsFlipFin`, `psiC`, `SumChoice.co`, the maps j_X, Θ_μ, e_0, lift_μ. Kind (5): kept in the rewritten Ledger. Read: `GridChoice.SumOK` (11 clauses, PROOF-READ).

### DELEGATED TO THE FORMALIZATION (new pointers of this pass)

- `GlobalTheory.FunObj.defNode_isV` -- PROOF-READ -- case analysis on the vertex conditions of the grid datum.
- `GlobalTheory.RowReal.posOnb_of_defNode` -- PROOF-READ -- signature frame of a definite space is orthonormal.
- `GlobalTheory.T.compactChainTopRowRealPoint_inOrthonormalBasis` -- STATEMENT-READ -- definition of the compact real point by its matrix in the frame.
- `GlobalTheory.RowReal.exists_ptTop_conj` -- PROOF-READ (writer) -- frame change at V^top_m.
- `GlobalTheory.T.movedVector_definitePair_theta_fockVacuum` -- STATEMENT-READ, proof via `vec_theta_fock`, `om_fin_fockVac` PROOF-READ -- vacuum property preserved by Weil operators at points commuting with the complex structures.
- `GlobalTheory.T.weil_compactRealPoint_fockVector_substitution` -- STATEMENT-READ -- formal proof of the classical substitution formula (kind (2), cited).
- `GlobalTheory.WeilVacChar.vacuum_character`, `GlobalTheory.VacuumCharacter.vacuum_character`, `GlobalTheory.FockRealNeg.om_pureTensorO_neg` -- PROOF-READ -- formal proof and applications of the classical vacuum character (kind (2), cited).
- `GlobalTheory.GridJoin.ColIt.hasInfExp_mu` -- STATEMENT-READ -- archimedean exponent of μ_{j+1}ξ_H(μ) (finite-order twist).
- `GlobalTheory.RowReal.det_compAt_ptTop` -- STATEMENT-READ -- determinant invariant under change of frame.
- `GlobalTheory.RowReal.om_ptTop_movedVec`, `GlobalTheory.RowReal.om_ptGrid_movedVec` -- PROOF-READ -- exponent bookkeeping, printed.
- `GlobalTheory.RowReal.hasInfExp_attChr_chi` -- PROOF-READ -- exponent of a product of characters.
- `GlobalTheory.CompactModel.model_allPos` -- STATEMENT-READ -- an all-plus model of a definite space is its own lowest K-type (definition of a model).
- `GlobalTheory.T.weyl_kTypeTensor_eq_contragredient_translatesSpan` -- STATEMENT-READ -- the formal construction of (1); the text derives (1) from R06.
- `GlobalTheory.T.exists_perfectPairing_coefficientSpace_tensorModel` -- STATEMENT-READ -- Schur's lemma for an invariant pairing of irreducibles.
- `GlobalTheory.RowReal.hw_basePar_eq_neg_lowK` -- PROOF-READ -- weight bookkeeping, printed.
- `GlobalTheory.CoefBase.xPt_eq` -- PROOF-READ -- frames of a Weil datum lying over R.
- `GlobalTheory.IndefiniteRowSideFullHecke.LevelPlusSubgroup.coefPlus`, `GlobalTheory.CoefModel.coefOf`, `GlobalTheory.ChiGrid.La` -- PROOF-READ -- definitions.
- `GlobalTheory.CoefPsi.La_eq_hw`, `GlobalTheory.CoefPsi.realGL_vtxPt` -- PROOF-READ (writer) -- weight-set enumeration; matrix of a point in coordinates.

### Editors' items of this file (applied / dismissed)

- APPLIED (M8, host ideal): 𝔞_E identified with 𝔞 = 𝔠_K O_E 𝔟^{-1} of the conventions of P6_S4_a; PA described by non-zero exponents (Lean `PA_dvd`, `PA_one`).
- APPLIED (M10, theorem of the highest weight): text unchanged (Goodman-Wallach cited by name in R04 (i), R06 (b), now also in R10.L1); Appendix A request filed in the closure report.
- DISMISSED (blueprint-only): R05.L1 versus reordering R06 (R05.L1 kept, placed before R05; no order problem in the file); lean_roots of R10a; deps/order R08 → grid choice; notation proposals N^R_j etc. (already in use); harmonisation of "twist t / index a" with P6_S6_b (P6_S6_b's vocabulary now uses twists μ; no change needed here).


## AUDIT REPAIR

### res:P6.S6.R05.L1 (lemma)

- **Lean declarations read**:
  - `GlobalTheory.T.iso_twist_detU_pow_irr_of_weight_shift` (`IsoTwistDetIrrShiftStatement.lean:7-9`), `GlobalTheory.OneFunctional.{iso_twist_det_irr_shift, detShift_eq_add_of_weight_shift, natW_eq_of_weight_shift, nablaSq_eq_of_weight_shift, detPow_detShift_of_weight_shift}` (`IsoTwistDetIrrShift.lean:9-49`): PROOF-READ.
  - `GlobalTheory.T.iso_unitaryIrrep_conj_dual` (`IsoUnitaryIrrepConjDualStatement.lean:7-9`), `GlobalTheory.ConjDual.{map_rowAct, bil, bil_apply, bil_rowAct, bil_conj, toDual, toDual_injective, detPow_conjU, iso_conj_dual}` (`IsoUnitaryIrrepConjDual.lean:13-78`): PROOF-READ.
  - `GlobalTheory.T.nonempty_invFun_dual_tprod_equiv_intertwiningMap` (`NonemptyInvFunDualTprodEquivStatement.lean:7-9`), `GlobalTheory.OneFunctional.nonempty_invFun_dual_tprod_equiv` (`NonemptyInvFunDualTprodEquiv.lean:9-45`): PROOF-READ.
  - `GlobalTheory.OneFunctional.iso_twist_conj` and `GlobalTheory.OneFunctional.contracts_fockOne` (lines 160--175, inline proof of (v)) (`FinrankInvFunBranch.lean:127-176`): PROOF-READ.
  - Underlying definitions `Formalism.BasicNotions.{DomWeight.detShift, DomWeight.natW, nablaSq, sqAct}` (`DataCoeff.lean:21-64`), `Formalism.GradedWeylDivisibility.dualWeyl` (`StatementA.lean:24-30`), `GlobalTheory.IndefiniteRowSideFullHecke.MinorOrderedEntries.{detU, twist}` (`MinorOrderedEntries.lean:34-47`), `GlobalTheory.OneFunctional.{conjU, irr}` (`NonemptyInvFunEquiv.lean:157-169`): PROOF-READ.
- **What was added**:
  - Verified that the auditor's corrected statement (`Let $N\in\N$`) matches all Lean roots (`n : ℕ`) and that the cited earlier results `res:P5.S2.R15` and `res:P5.S2.R17` already cover $N=0$ ($\nabla_0(\mu)=\C$ with determinant shift $0$ and trivial action of $\U(0)=\{1\}$, irreducible).
  - In part (i), added the $N=0$ case ($\Z^0$ is a singleton so $\mu+c=\mu$ and $\nabla_0(\mu+c)=\nabla_0(\mu)=\C$ with determinant shift $0$ by `res:P5.S2.R15`; $\det(1)=1$ on $\U(0)=\{1\}$ gives $\det(g)^c=1$, so the identity intertwines the two trivial actions, matching the `n = 0` branch of `detPow_detShift_of_weight_shift`) and scoped the determinant-shift $\mu_{N-1}$ formula to $N\ge1$.
  - In part (ii), added the $N=0$ case ($\U(0)=\{1\}$ acts trivially on $\nabla_0(\mu)=\C$ and $\mathrm{conj}=\mathrm{id}_{\U(0)}$, so $z\mapsto(z'\mapsto zz')$ is a $\U(0)$-equivariant isomorphism $\nabla_0(\mu)\circ\mathrm{conj}\cong\nabla_0(\mu)^\ast$) and scoped the Bargmann--Fock / $\mu_{N-1}$ argument explicitly to $N\ge1$.
  - Verified that parts (iii), (iv), and (v) hold for all $N\in\N$, noted in (v) that $\lambda=\mu-\alpha$ is $\mu=\lambda+\alpha$ (which always holds when $N=0$ since $\Z^0$ is a singleton), and deleted the auditor's Ledger remark `rem:P6.S6.R05.L1.ledger` (verified unreferenced elsewhere in the paper).
- **What remains**: Nothing (`rem:P6.S6.R05.L1.ledger` deleted; pre-existing definitional ledgers `rem:P6.S6.R08.ledger` and `rem:P6.S6.R10a.ledger` untouched).

### DELEGATED TO THE FORMALIZATION

- None added in this pass (no new `\LeanRef` pointers introduced).

### Build

- `python build_section.py sections/P6_S6_a.tex --name P6_S6_a_g`: OK, 32 pages, 0 undefined control sequences, 0 multiply defined labels, 61 expected cross-section undefined references, 8 overfull boxes > 10pt (max 57pt, identical to `P6_S6_a_audit`).


## CLOSURE (second closing pass, 2026-12-02)

Ledger remarks before: 2 (`rem:P6.S6.R08.ledger`, `rem:P6.S6.R10a.ledger`). After: 1 (`rem:P6.S6.R08.ledger`, rewritten: three groups of definitions remain unfolded). The label `rem:P6.S6.R10a.ledger` is kept on an ordinary remark ("The components of R10a"), which records where every object of R10a is now defined and that what remains unfolded is common with R08 (items (1), (3) of its Ledger). All remaining items are DEFINITIONS (data and laws of the formalization), not arguments.

Added results: `res:P6.S6.R08.D1` (definition, placed after R08; first Lean root `GlobalTheory.ChiGrid.GridData`), `res:P6.S6.R10a.D1` (definition, placed before R10a; first Lean root `GlobalTheory.FunObj.listedWt`). Changed: `res:P6.S6.R08` (pointers to R08.D1 in (b), (c); the levels levTop/levRow "read in the frame" made precise through R08.D1 (f)), `res:P6.S6.R10a` ((d): the eleven clauses of SumOK named and each defined by reference; aa(w) described; (f): flip-finite and ProjAt pointers). The paragraph before R08 now points to R08.D1 and to the Ledger.

### rem:P6.S6.R08.ledger, item (3): axioms of grid data and Weil data -- kind (4) (definition written: R08.D1 (a)-(d))

- `GlobalTheory.ChiGrid.Places` (8 fields), `Places.{S0, W0, depth, modul, modulBar, stA, stAbar}`, `GlobalTheory.ChiGrid.{S1, q0, depth0, sizeP}`: PROOF-READ (definitions). q0 = `Formalism.MainNotions.q0Av` identified with q_0 of P6.S9.R06.D1 (R9) through `leastSplitAuxiliaryPrimeThetaChain_spec` (STATEMENT-READ: prime, q0 ≡ 1 mod rPr·condE, q0 ∤ N(c_K)); `Formalism.HC.HostRaw.condN = QS·q·d` (PROOF-READ) = N_E. `Formalism.L2.NTheta.IsIdemAt` PROOF-READ (written as "admits an idempotent supported at w(v)", citing P4.S3.R11c (2)).
- `GlobalTheory.ChiGrid.Chars` (7 clauses) PROOF-READ; `Formalism.L2.Host.HChar.{LevelLe, UnrAt, TameAt, TrivOn, OrderDvd}` PROOF-READ. The wild clause (trivial on roots of unity of order N(w)-1 at places above p_de, p'_de) was missing from the printed text; added in R08.D1 (b).
- `GlobalTheory.ChiGrid.{Vertices, LSp, LSp.IsV, HermitianOrthogonalExtensionData, HermitianOrthogonalExtensionData.lat, sumLat, stairId, antiDiagonalSignGramMatrix, vtxOf, columnBlock, xOf, rankV, rankP, rankX, Node, Node.neg, Pair, Arrow, GridData, GridData.{node, V, Λ, rowDec, pS, pT, toPair, chr, chrS, chrT, levMax, levCong}, congLev}` PROOF-READ (definitions). `Formalism.IndefR.Datum.IsSelfDualC` PROOF-READ; `Formalism.BasicNotions.HSpace.SigOK` PROOF-READ.
- `GlobalTheory.ChiGrid.GridData.Weil` (14 fields) PROOF-READ; `Weil.{ker, kerA, fock, datum, IsVac}` PROOF-READ; `Formalism.IndefR.Datum.{IsCartanInv, IsVacO, IsVacuum, IsLatVac, IsCovolOne, IsThetaAt, IsPlaceModel, IsSBHalf, halfInd, latO, heisO, symplO, IsThetaFunO}` PROOF-READ; `Formalism.REAL.Jm` PROOF-READ; `GlobalTheory.ChiGrid.{cosInd, cosSet}` PROOF-READ.
- `Formalism.IndefR.Datum.IsWeilDatumO` (std, hecS, hecT, resS, resT, om_pres, om_heis, om_aut, om_cont, om_unit, om_split) PROOF-READ: kind (1), it is the definition "Weil data" of res:P6.S3.R01 (all clauses present there); cited in R08.D1 (d) (W4). Small difference recorded in the text: the formalization requires the intertwining identities of a place model only on Schwartz--Bruhat functions on the e-half (`IsPlaceModel.trans/modul`); stated in (W6).
- Core nodes P_i and core pairs (not in the printed R08) added to R08.D1 (c) (V^top_0 = P_m, `node_top_zero`).

### Item (4): components of grid choices and of choices -- kind (4) for the parts written, kind (5) for the local unfolding model

- `GlobalTheory.FunObj.{Frames, Frames.β, Frames.coord, IsSumFrame, frameSign, GridChoice (βp, βp_is, row, last, N, Z, PA...), locPl, cosExp, prodLev, inBasis}` PROOF-READ: written in R08.D1 (f) (sum frames, levels read in a frame).
- `GlobalTheory.FunObj.Std` (S, prime, off, unr, fr, fr_on, u, u_supp, u_lat, fr_top, fr_last, u_top, u_last), `Std.{latS, latT, frC}`, `UnrIdem`, `Off`, `DefNode`, `DefPair` PROOF-READ: written.
- `GlobalTheory.FunObj.FinDatum` (P, P_over, e, e_is, fn, sb, z, z_cen, z_supp), `FinDatum.{IsTheta, vec}`, `Normal.{vec, HasVec}` PROOF-READ: written (finite data, vectors).
- `GlobalTheory.FunObj.Normal` (δ, crv, t0, pt0, e0, e0_is, vac, vac_is, c0, kernelNorm_constant_spec, free) PROOF-READ; `Formalism.MainNotions.StandardLatticesGL3.Crv`, `TaylorLogMetric.{IsCurveIdeal, IsDiscriminantTwelfthRootOfIdealLattice, lamOf}`, `GL3Theta.{IsTwoTorsionPointUnkilled, applyAt0}`, `FunObj.period`, `FunObj.opp` PROOF-READ: written (curve ideal + δ^12 = Δ(φ0(c_K)) as in P5.S1.R06/R07; unkilled two-torsion point). `StandardLatticesGL3.oddE0` STATEMENT-READ (5 conjuncts: theta vector of the torus, algebraic coefficients, norm identity, theta vector up to units, local form): NOT unfolded, kept in Ledger item (3).
- `GlobalTheory.RowTest.ChainVec` (polY, polX, v), `ChainVec.{dnVec, w, dnFun, formX, lift}`, `Formalism.IndefR.Lift.liftInt`, `Formalism.IndefR.Links.CoefA.toMap` PROOF-READ: written (R08.D1 (g)).
- `GlobalTheory.FunObj.RealMatch` (vX, vT, vX_is, vT_is, vX_row, rel, onto_big, onto_small, proper), `PolRoute` PROOF-READ: written.
- `GlobalTheory.FunObj.ClassReps` PROOF-READ: written.
- `GlobalTheory.FunObj.{Vol, Vol.IsAt, Vol.IsRow, Vol.Is, levJ, levCol}`, `Formalism.IndefR.Lev.{IsMeasFD, IsMeasLev, IsMeasLevW, IsMeasLevDef, IsMinf}`, `Formalism.IndefR.Links.IsMeasDef`, `Formalism.L2.Theta.minfDensity` (= 2^{-N(N-1)/2}), `Formalism.BasicNotions.OmegaDensity`, `GlobalTheory.Per.IsUnitN` PROOF-READ: written (R08.D1 (e)). INFERRED: that `IsOmegaLeb` (read by name only) is the self-dual Lebesgue measure of res:A.6.1 (e) (the text says "as in res:A.6.1 (e)"). INFERRED: that the level datum `datYt t j triv` is the level datum of res:P6.S3.R01 with places P_g, Q_μ, the level and twist characters and trivial level parameter (read from the arguments of `datY`).
- `GlobalTheory.FunObj.{unfTerm, UnfTerm, unfSupport, flatTensor, flatIntegrand, FlatIntegrable, moved, charFactor, Reps, Reps.through, Reps.elt, stair, symR, symN, invVol, conjLevel, Cosets}` PROOF-READ as definitions (FlatTensorVacuum.lean 1-300), `GlobalTheory.FunObj.{Tflip, flipStage, givenStage, givenDatum, givenLevel, stepGroup, stepFn, cosetSet, locGrid, psiAt}` PROOF-READ as definitions (ExistsGivenStageEqOne.lean 100-330). They rest on the local flip theory `GlobalTheory.SplitFlip/SplitWeil/RootEx` (Grid, Args, pathAct, moveArgs, kappa, opE, affPt, Free, basePt, ch, PiLocalization₂, flips; about 210 definitions), NOT read. Kind (5): kept as Ledger item (3).
- `GlobalTheory.FunObj.IsSquareConst` STATEMENT-READ (through IsMatched, SquareConv, kerBig, kerSmall, translates, zdeg: not read). Kind (5): Ledger item (3).

### Items (1), (2) -- kind (5), kept

- `Formalism.IndefR.Links.{RealDat (46 fields), LevCh (18 fields), LevCh.Is (20 clauses), Face (7 fields), IsSDFrame, ChrEq, IsRes}`, `Formalism.IndefR.Lev.{IsBaseFrame, IsTwistPlaces}`, `Formalism.L2.Host.{CharFrame, PiBar.Div}` PROOF-READ (structures, as lists of fields). The 20 clauses of LevCh.Is are summarised in words in the Ledger (not as a definition: some clauses refer to integers of the point, `D.sp.T` and the words `D.mem u`, not traced). `FamIn`, `Face` sub-structures (DefSub, DefCols, SPer, IndefScale), `Bridge.FamReal`, `Hk3.Core` laws, `NTypes.e0`, `WeilFull.RealAtO`: not unfolded (as in pass 1). This is the shared gap with rem:P6S5a.ledgerR05 and rem:P6.S4.R03.ledger (ii); request filed to P6_S4_a.

### rem:P6.S6.R10a.ledger -- items

- FlatIntegrable, aaScalar: kind (5) (local unfolding model), moved to R08 Ledger item (3); value of aa(w) cited from res:P6.S7.R19.L1. `aaVac`, `aaElt`, `genAt`, `bareGrid`, `aaTerm`, `aaScalar` PROOF-READ.
- aaVac: kind (4), written (R10a.D1 (i)).
- colAt, rowAt (`GridChoice.{colAt, rowAt}`, `Frames.coord`) PROOF-READ: written (R10a.D1 (f)).
- kkMap: `Normal.{kkMap, scal}`, `FunObj.{fockComp, jetTab, kerFin, fockIn, fvar, nuEnd, fockDeg}`, `Formalism.L2.Ker.{jetOp, jetMap, jetLin, subD, frDet, retrVV, DVar, JetInVV}` PROOF-READ: written; the jet map is cited from res:P6.S2.R03 (jet maps; same substitution X -> first columns of Z^T X', checked against `subD`, `jetLin`) -- kind (1) for that ingredient.
- brPair: `GlobalTheory.FunObj.brPair`, `Formalism.L2.Col.Br.{brStd, brStdP, brConst, bExp, aBr, bBr, cBr, kapBr, xiBr, coefLast, IsTop, projVV}`, `Formalism.L2.DIV.{pairBK, pairB, extNormB, fockB}` PROOF-READ (definitions): the standard branching map is cited from res:P7.S6.R15.L7 (kind (1)); the tensor product over τ of the per-place maps is INFERRED from the product form of brConst/projVV/coefLast (projVV is the Fock-orthogonal projection on the tensor product of the nablas, coefLast factors over τ); the identification of `cBr`, `kapBr` with c_Br(λ,σ) and ⟨ξ,ξ⟩/⟨hw,hw⟩ is that of P7.S6.R15.L7 / P6_S7_d (STATEMENT-READ there, not re-derived). The normalised Fock pairing (pairBK = Fock form divided by the product of the Fock norms of the extremal vectors) written.
- WtOK, ReadOK, Interlace, SameShift: `FunObj.{WtOK, IsFunForm, dualSubst, ReadOK, funOf, covOf, wtOf, listedWt, wt}`, `SignedHC.{IsHC, IsRegular, InCoset, entries, plus, shift, highestWeight}`, `SignedHC.GridData.{parD, parPi, parX, weightX, lam, cloud, cloudHalf, tops, blockM, blockMPlus, blockC, blockC', a}`, `ChiGrid.{parV, Node.par, num, cen}`, `Formalism.L2.Col.Br.{Interlace, SameShift}`, `Formalism.BasicNotions.DomWeight.{natW, detShift, dual}` PROOF-READ: written (R10a.D1 (a)-(e)). Checked against res:P6.S9.R06.L12 (row nodes j=0, core nodes) and against R08 (b) (weight set of V^top_0, `wt_top_eq`).
- Vol.Is: written (R08.D1 (e)).
- IsFlipFin (`RowClaim.{IsFlipFin, oppArgs}`, `FunObj.IsLocVec`) PROOF-READ: written relative to T_flip (R10a.D1 (i)).
- psiC (`FunObj.psiC`, `CoefModel.mapVV`), `SumChoice.{co, formC}` PROOF-READ: written (R10a.D1 (h)); the condition `co_is` (Bridge.FamTie) is realisation data, Ledger item (1).
- j_X, Θ_μ (`RealDat.{jX, Th, HX}`, `HMod`): written as data (R08.D1 (g)); e_0 (`RealDat.e0` = gaL with eC): kind (1), cited res:P6.S9.R06.D1 (b); lift_μ (`ChainVec.lift`): written.
- SumOK (`GridChoice.SumOK`, 11 clauses): the clauses are now labelled (flat), (flatA), (fin), (ex), (vec), (indep), (cls), (gam), (wts), (br), (read) in R10a (d), each with its definition; this serves the request of the editors of P6_S7_c (Fin := whole SumOK).

### DELEGATED TO THE FORMALIZATION (new pointers of this pass)

- None (no new `\LeanRef` pointers; the new units are definitions).

### Editors' items (this pass)

- None new. M10 (theorem of the highest weight): still not an Appendix A entry (label index has no such entry; res:P5.S2.R21 does not give the classification); the Appendix A request of pass 1 stands (not repeated in this report).

### Build

- `python build_section.py sections/P6_S6_a.tex --name P6_S6_a_close2`: OK, 40 pages (was 32), 0 undefined control sequences, 0 multiply defined labels, undefined references only to labels of other files (all in label_index.tsv, checked by script; the two new labels res:P6.S6.R08.D1, res:P6.S6.R10a.D1 are defined in this file), 8 overfull boxes > 10pt (max 40pt; all pre-existing).


## EDITORIAL, 2 DEC 2026

Job ED6_b (editorial pass; brief `build/scratch_appx/edit_for/P6_S6_a.md`).

### Appendix A citations

- `res:A.5.23` (vacuum character of a definite Weil datum): cited in Step 3 of the proof of `res:P6.S6.R09` at (VC); the sentence "an entry of Appendix A stating it in this form is requested" removed, the bibliographic references shortened to the names (Kudla, Paul), which the entry carries. Checked: hypotheses of the entry (standard character of sign -1, splitting exponents a, b, theta function which is a Fock vacuum for orthonormal frames of eps S and T) are those of (VC); the formula is identical.
- `res:A.6.19` (theorem of the highest weight; Weyl's character formula): cited as (b) in the proof of `res:P6.S6.R04` (i) (Borel eigenline; Goodman--Wallach reference dropped) and (ii) (identification of F^kappa with nabla), in `res:P6.S6.R06` (b) (contragredient of highest weight -w_0 mu = mu^vee, index shift 1..N versus 0..N-1 noted; Goodman--Wallach reference dropped), and as (a), (b) in the proof of `res:P6.S6.R10.L1` ("an Appendix A entry for which is requested" removed). `res:P6.S6.R10` uses the theorem only through R06 and R10.L1: no citation added there.

### Requests applied

- P13_S5_b (passes 1, 2): "W lies over R" unfolded inline in the admissibility clause of `res:P6.S6.R08` (b) (meaning unchanged; P6.S9.R06.D1 (b) still cited). Lean read: `GlobalTheory.ChiGrid.GridData.Weil.Over` (fields psi, theta, cartY, cartX, onbY, onbX, omY, omX; PROOF-READ), `GlobalTheory.ChiGrid.Pair`, `GlobalTheory.ChiGrid.GridData.pS`, `GridData.pT` (PROOF-READ: `.mu t 0 k` is the pair (V_{0,k}, V_{0,k+1}) of down(mu,0,k)).
- P6_S7_c (pass 1): the local factor aa(w) of s_AA in `res:P6.S6.R10a` (d) now printed as c_w d_w p_w (coefficient and origin value of the local unfolding term of the vacuum aa_w for the bare local grid through the diagonal elements, times prod_b |pi_w^{v'-v}|^{r(b)r'(b)/4} over the opposite path). Lean read: `GlobalTheory.FunObj.aaScalar`, `aaTerm`, `genAt`, `bareGrid`, `aaElt`, `aaVac` (InvVolConjLevelOne.lean 124-145, PROOF-READ), `GlobalTheory.SplitFlip.apow` (RankEqCardIffExistsFrameMatrixFirstColumnBlock.lean 13: |x|_w^z). The local unfolding term itself stays in Ledger item (3).
- P6_S7_b (passes 1, 2): Ledger item (3) of `rem:P6.S6.R08.ledger` now points to (N12) preceding `res:P6.S7.R13.L1` for the given local tensor, the local square flip and T_flip, and for matched pairs; Lean checked: `GlobalTheory.FunObj.Tflip` = tensor of `flipStage` = flips of the given stage along `flipOrder` (PROOF-READ), matching (N12).
- P6_S7_c (pass 2), pointer only: Ledger item (3) points to the paragraph "Setting and notation for the cell decomposition" preceding `res:P6.S7.R18.L1` for levTop (as K^top_j(beta)) and the coefficients (inverse volumes). Taking the definitions over into R10a is left to a writer.
- P6_S9_c (passes 1, 2), pointer only: Ledger item (2) now says that the model laws of H_E and of the action, the chain law of Theta_mu and the action on rational vectors are stated in words as (L_E), (L_Gamma), (L_Theta), (L_X) in the proof of `res:P6.S9.R07.L4`. Printing the laws in the definition of a real datum is left to a writer.

### Checked, not applied (see the report ED6_b)

- P6_S7_d (pass 1), chain-vector identity form(Theta_t y) = e_0 lift_t(y): not an axiom of a choice; it is the theorem `GlobalTheory.RowTest.form_Th` (= `ChainVec.rowForm_Th`, from `RealDat.chain_Th` and `ChainVec.thDn_w` under `RealDat.IsChain`; all PROOF-READ). Needs a writer (the chain laws and thDn are not unfolded). The signature axiom requested in the same item is R08.D1 (c) (V1), (V3) and "negative index".
- P6_S7_d (pass 2), two systems of frames: `GlobalTheory.FunObj.Std.frC` is `fun X tau => tau(fr X)` (PROOF-READ), i.e. the complex frames are the images tau(fr_X) already used in R10a.D1 (f).

### Changed results

- `res:P6.S6.R08` (b): admissibility clause "W lies over R" unfolded (meaning unchanged).
- `res:P6.S6.R10a` (d): definition of aa(w) made explicit (c_w d_w p_w).

### Build

- `python build_section.py sections/P6_S6_a.tex --name P6_S6_a_ed2`: OK, 41 pages, 0 undefined control sequences, 0 multiply defined labels; 39 distinct undefined references, all to labels defined in other section files (checked by script against all `\label`s of sections/*.tex); 16 overfull boxes (as in P6_S6_a_close2).


## CLOSURE (PASS 3)

Pass 3 closing editor (2026-12-06). Ledger remarks before: 1 (`rem:P6.S6.R08.ledger`, three groups of definitions). Ledger remarks after: 0. Because `rem:P6.S6.R08.ledger` is referenced by four other section files (`P6_S4_a.tex`, `P6_S6_b.tex`, `P6_S7_c.tex`, `P6_S9_c.tex`), the label `rem:P6.S6.R08.ledger` is retained on a one-sentence non-Ledger `[Note]` remark pointing to the definitions that resolve it, keeping dangling references at 0. All internal references to `rem:P6.S6.R08.ledger` inside `P6_S6_a.tex` (including `rem:P6.S6.R10a.ledger`) were updated to cite the new and existing definitions directly.

### Item-by-item disposition of `rem:P6.S6.R08.ledger`

1. **Group (1)a — Family datum `Formalism.L2.DIV.FamIn`**: **Kind (1) (written elsewhere now)**.
   - Lean read: `Formalism.L2.DIV.FamIn` (`LiftLat.lean:60-92`, 15 fields: `v0, μ0, X, r, t, q, muVal, etaVal, ok, MtildeCSD, leftGroupActionRight, heckeR, MtCSD, leftGroupActionLift, heckeL`), PROOF-READ.
   - Checked against printed `\cref{res:P14.S2.R30ba.D1}~(a)` in `P14_S2_i.tex:362-372` (input family `A_0`, class-sum data of `res:P13.S3.R06.D1`~(i), defining family `fam(A_0)`): exact field-for-field match. Cited in `res:P6.S6.R08`~(a) (H5) and `res:P6.S6.R08.D2`~(a).

2. **Group (1)b — Real datum, level-character datum, face, and sum-choice coefficient tie (`RealDat`, `LevCh`, `Face`, `SumChoice`, `Bridge.FamTie`)**: **Kind (4) (real definition written: `res:P6.S6.R08.D2`~(a)–(d))**.
   - Lean read (all PROOF-READ):
     - `Formalism.IndefR.Links.{LevCh, Face, RealDat, CoefA, CoefA.Is, CoefA.coef, CoefA.ext, CoefA.toMap, HMod, HMod.Is, levEnv, levEnvOf, isTEnv, isLocEnv, parAt, kapAt, lab, labE, labLL, ipAt, aPl, aMi, RealDat.e0, RealDat.eWf, RealDat.EEat, RealDat.Wall, RealDat.levR, RealDat.thDn}` (`LinksDefs.lean:161-715`).
     - `Formalism.IndefR.Bridge.{AdForms, stab, stabK, IsReps, adInner, g0Act, dcOp, IsDC, ClassPres, ActTie, HeckeTie, CoefDatG, LevDatG, SideEnvG, LevEnvG, SideRealG, SideReal, FamReal, FamReal.jR, FamReal.jL}` (`Bridge.lean:18-240`).
     - `Formalism.IndefR.Bridge.{CoefTie, CoefMapTie, SplitOff, IsWtOfPar, lamRdef, IsLamPrime, lamLdef, FamTie, hLat}` (`BridgeTie.lean:19-104`).
     - `Formalism.IndefR.Arith.FormsL` (`GramCEqTranspose.lean:17-36`).
     - `Formalism.L2.DIV.{LevDat, LevelP.conj, parLev, rTup, pairV, nabAt, delAt}`, `Formalism.L2.Indef.IndefScale`, `Formalism.L2.NTheta.{kapW, kapQ, holPar, holEnt, IsHeckeElt}`, `Formalism.DivisionValues.cmMax`, `Formalism.MainNotions.StandardLattice.L0c`, `Formalism.IndefR.Mult.{DSModel, MMap, MultT, Mult, IsMultMap, goodPart, IsMultIP, ipM, dimK, weylDimU, tparRec, dualPar, parB}`, `Formalism.IndefR.Lev.{datY, flag1L, flagL, levG, levCharAfE, actG0, IsLevelLift}`.
     - `GlobalTheory.FunObj.SumChoice` (`InvVolConjLevelOne.lean:388-396`).
   - Action: defined completely in `res:P6.S6.R08.D2`~(a)–(d), with all totality conventions explicit (`lab` defaulting to `rho`, `lamRdef`/`lamLdef` defaulting to zero weight, `adInner` with infinite cardinality `0` and `0^{-1}=0`, `ipM` and `actL` defaulting to `0`).

3. **Group (2)a — Level-character laws and five core law groups (`LevCh.Is`, `GlobalTheory.Hk3.Core`: `IsGrp`, `IsFam`, `IsModels`, `IsChain`, `IsThP`)**: **Kind (4) (real definition written: `res:P6.S6.R08.D2`~(e)–(j))**.
   - Lean read (all PROOF-READ):
     - `GlobalTheory.Hk3.Core` (`NormalFam.lean:89-96`).
     - `Formalism.IndefR.Links.{LevCh.Is, ChrEq, IsRes, IsSDFrame, IsDualPair, IsIoW, IsItW, DerT, IsSymOrd, reord, RealDat.Delta, RealDat.ptP, RealDat.ptY, RealDat.ptX, RealDat.extV, RealDat.IsGrp, RealDat.IsFam, RealDat.IsModels, RealDat.IsChain, RealDat.IsThP}` and all 52 constituent `abbrev` clauses (`LinksDefs.lean:208-294, 444-466`; `LinksChar.lean:22-339`).
     - `Formalism.IndefR.Lev.{IsTwistPlaces, IsBaseFrame, IsMeasLev, IsMeasLevDef, IsMeasFD}`, `Formalism.L2.DIV.{IsGenericPsi, P0, PsharpSym}`, `Formalism.L2.Host.etaAlg`.
     - `Formalism.IndefR.Datum.{frMapO, frMapAdj, IsIntM, redM, topL, LowZero, omegaG, omegaQ, omegaK, IsIdemSum, IsStepVecOf, IsThPVecOf, delta, deltaAt, minorPlus, minorMinus}` (`DatumVec.lean:16-125`; `LocalNewformFunction.lean:293-305`).
     - `Formalism.IndefR.Lift.{chrStep, chrTh, IsIo, IsChainIo, IsThetaP}` (`OrthogonalComplementCharacterisation.lean:17-175`).
   - Action: all 19 clauses of `LevCh.Is` and all 52 clauses of the five core law groups (`IsGrp` 5, `IsFam` 8, `IsModels` 21, `IsChain` 11, `IsThP` 7) unfolded field-by-field in `res:P6.S6.R08.D2`~(e)–(j) (first Lean root `GlobalTheory.Hk3.Core`). Verified `omegaK` in `IsThPVecOf` uses column dimension `rk W_{i+1}` (since `frMapAdj` is `rk V_{i+1} × rk W_{i+1}`).

4. **Group (2)b — Good idempotent `Formalism.BasicNotions.NTypes.e0` in (H11)**: **Kind (1) (written elsewhere now)**.
   - Lean read: `Formalism.BasicNotions.NTypes.e0` and `NTypes.goodTuple` (`DataN.lean:996-1008`), PROOF-READ.
   - Checked against printed `\cref{res:P11.S5.R07.D1}~(b)` in `P11_S5_c.tex:15`: exact match (`e_0 = \sum_{s\ \rm good} e(s)`). Cited directly in `res:P6.S6.R08`~(a) (H11) and `res:P6.S6.R08.D2`~(f) (G4).

5. **Group (2)c — Real-place oscillator condition `Formalism.IndefR.WeilFull.RealAtO` in (H14), (H15)**: **Kind (4) (real definition written: `res:P6.S6.R08.D3`)**.
   - Lean read (all PROOF-READ): `Formalism.IndefR.WeilFull.RealAtO` (`WeilFull.lean:39-53`), `Formalism.IndefR.Fock.Sk.{PairSetup, PosF, fCoord, adX, mCoef, nCoef, quadOp, halfTrJ}` (`UnitBracket.lean:70-230`), `Formalism.IndefR.Datum.{LineAtExists, IsLineAt, IsONBasis, cplxO, unitMap, IsThetaFunO, IsFockVacAt, pureTensorO}` (`LocalNewformFunction.lean:98-346`), `Formalism.L2.Theta.{HasInfExp, lieAt, oneP}` (`DefsReal.lean:78-83`, `TiedSmooth.lean:19-24`).
   - Action: defined completely in `res:P6.S6.R08.D3` (first Lean root `Formalism.IndefR.WeilFull.RealAtO`), including the `LineAtExists` guard, `HasInfExp` exponents (`+ \alpha_S \operatorname{tr}(X_T) - \alpha_T \operatorname{tr}(X_S)`), and `oneP` / `0/0=0` totality conventions.

6. **Group (3)a — Odd vacua `Formalism.MainNotions.StandardLatticesGL3.oddE0`**: **Kind (4) (real definition written: `res:P6.S6.R08.D4`)**.
   - Lean read (all PROOF-READ): `Formalism.MainNotions.StandardLatticesGL3.{oddE0, La0, stdL, ThetaVectorUpToUnits, LocForm, OnB, LaB, pullB, coordB, nrm1Sq, Mod1All}` (`StandardLatticesGL3.lean:26-501`), `Formalism.MainNotions.TaylorLogMetric.{fF, embT, homL, YYl, hYY, area, lamOf, Tor, tor0, embV, La, Hf, al, U, ThSp, Th, normSq, Iop, taylor, CoefIn, lamC, LocBasis, Orthonormal, U1, sgStar}` (`IsDiscriminantTwelfthRootOfIdealLattice.lean:23-241`), `Formalism.MainNotions.GL3Theta.th0` (`GL3Theta.lean:202-204`), `Formalism.BasicNotions.Host.AA0` (`DataHost.lean:153-155`, confirmed `b^{-1}`, not `c_K O_E b^{-1}`).
   - Action: defined completely in `res:P6.S6.R08.D4` (first Lean root `Formalism.MainNotions.StandardLatticesGL3.oddE0`), with all five conjuncts and totality conventions (`Int.round(r)=\floor{r+1/2}`, `y/0=0`, `0^{-1/2}=0`, infinite index `=0`, finite-support sum, average integral `=0` if measure `0` or `\infty` or non-integrable, `Classical.epsilon`, `lamC=0` off `\Qbar`).

7. **Group (3)b — Local unfolding model (`unfTerm`, `unfSupport`, `FlatIntegrable`, `Tflip`, `aaScalar`, etc.)**: **Kind (4) (real definition written: `res:P6.S6.R08.D5`)**.
   - Lean read (all PROOF-READ):
     - `GlobalTheory.FunObj.{symN, symR, symPr, Kept, stepPt, flatStep, invVol, topRank, frame, ColArgs, RowArgs, Vars, topLast, colVar, rowVar, phase, downMap, fill, rowR, conjLevel, Cosets, Reps, Reps.through, Reps.elt, stair, UnfTerm, charFactor, moved, flatIntegrand, varsVol, flatTensor, FlatIntegrable, unfTerm, unfSupport}` (`FlatTensorVacuum.lean:15-298`).
     - `GlobalTheory.FunObj.{flipOrder, locPl, cosExp, depthAt, muBase, locGrid, atPl, psiAt, Frames.coord, ixFin, stepGroup, stepFn, cosetSet, givenDatum, givenLevel, givenStage, flipStage, Tflip}` (`ExistsGivenStageEqOne.lean:20-340`).
     - `GlobalTheory.FunObj.{unitVol, bareGrid, genAt, aaElt, aaVac, aaTerm, aaScalar, keepAt, repsAt, GridChoice.term, GridChoice.supp}` (`InvVolConjLevelOne.lean:120-238`).
     - `GlobalTheory.SplitFlip.{apow, invT, X0, Y0, IsPrimFrame, blockUnits, blockLat, latA, HasDepth, IsNatDatum, fourierSum, invFourierSum, smallF, fFun, phiA, squareFlip, Assignment.block, flipPath, givenPath, oppositePath, Grid, Edge, Grid.blockChar, Grid.kappa, Grid.nu, Grid.moveArgs, Grid.edgeFactor, Grid.pathAct, Grid.lines₂, Grid.Cols, Grid.sliceB, Grid.joinA, Grid.PiLocalization₂, Grid.PiLocalization₂.flip, Grid.flipTensor, haarVol}` (`RankEqCardIffExistsFrameMatrixFirstColumnBlock.lean:13-1081`, `T2SpaceGeneralLinearGroup.lean:186-188`).
     - `GlobalTheory.RootEx.{lev, InN, N, embX, Free, basePt, affPt, ch}` (`SimpleSum.lean:13-69`).
     - `GlobalTheory.StepData.{TypeDatum, TypeDatum.principal, TypeDatum.rho, TypeDatum.stepJ, TypeDatum.step, TypeDatum.Phi, TypeDatum.iter, TypeDatum.iterPhi, parahoric, parPhi}` (`StandardOrderExtendedBasisApplyLowBlock.lean:105-402`).
   - Action: defined completely in `res:P6.S6.R08.D5` (first Lean root `GlobalTheory.FunObj.unfTerm`). Caught and corrected the integer-division exponent in `aaScalar` (`\floor{r(b)r'(b)/4}`, Lean `Nat.div` by `4`), updating `res:P6.S6.R10a`~(d) to match.

8. **Group (3)c — Square constants and matched pairs (`IsSquareConst`, `IsMatched`, `SquareConv`, `RealMatch.Over`)**: **Kind (4) (real definition written: `res:P6.S6.R08.D6`)**.
   - Lean read (all PROOF-READ): `GlobalTheory.FunObj.{routeBig, routeSmall, kerBig, kerSmall, translates, zdeg, PolRoute, toTens, RealMatch, RealMatch.Matched, RealMatch.Over, IsLocVec, HasLocal, flipAt, HasFlip, IsMatched, SquareConv, IsSquareConst}` (`ExistsNotRelZero.lean:20-216`), `GlobalTheory.FunObj.tensT` (`BplusOfEquivariant.lean:226-229`).
   - Action: defined completely in `res:P6.S6.R08.D6` (first Lean root `GlobalTheory.FunObj.IsSquareConst`).

### DELEGATED TO THE FORMALIZATION

- None new in Pass 3 (no new `\LeanRef` pointers; all five added results are definitions).

### Build

- `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P6_S6_a.tex" --name P6_S6_a_close3`: **OK**, **59 pages** (was 41 pages after editorial pass `P6_S6_a_ed2`, +18 pages), **0 undefined control sequences**, **0 multiply defined labels**, **0 Missing character** warnings, **7 overfull boxes > 10pt** (max 40pt, all pre-existing in lines 62--273; 0 overfull boxes > 10pt in added material). Every `\cref` label verified present in `P6_S6_a.tex` or `label_index.tsv` (60/60); all 241 Lean identifiers across the five added `\Lean{...}` lines verified present in the Lean declaration index; pure 7-bit ASCII and LF-only line endings preserved.


## REFEREE 3

Independent blind-unfolding Pass 3 referee (2026-12-06). Report written to `paper/tex/reviews/closure/P6_S6_a.referee3.md`; blind unfolding notes written prior to reading printed statements or closure notes in `paper/tex/build/scratch_ref3_P6_S6_a/blind_lean_notes.md`.

### Pre-check and blind Lean unfolding

- Ran `diff_changed_labels.py P6_S6_a` before and after referee edits: 0 deleted non-Ledger labels, 0 lost `\Origin`/`\Lean` lines, Ledger remarks `1 -> 0` (label `rem:P6.S6.R08.ledger` retained on a non-Ledger `[Note]` remark).
- Audited all 11 changed/added items (9 numbered definitions + 2 remarks); verified all 422 unique Lean declarations listed across the 9 `\Lean{...}` lines exist in the Lean SQL index (0 missing) and read their verbatim `rhq.py src` / `rhq.py file` definitions before inspecting printed statements or `P6_S6_a.closure.md`.
- Verdicts BEFORE referee repair (9 numbered definitions): **5 EXACT** (`res:P6.S6.R08.D3`, `res:P6.S6.R08.D4`, `res:P6.S6.R08.D6`, `res:P6.S6.R10a.D1`, `res:P6.S6.R10a`), **1 DEVIATION** (`res:P6.S6.R08.D2`), **3 WRONG** (`res:P6.S6.R08`, `res:P6.S6.R08.D1`, `res:P6.S6.R08.D5`), **0 NOT CHECKED**. Severity tally: **3 blockers, 1 major, 1 minor**.

### Findings and fixes applied (4 statements corrected in `P6_S6_a.tex`)

1. **`res:P6.S6.R08` (`GlobalTheory.RowClaim.Big`) — WRONG (`blocker` + `minor`)**:
   - Lean read (STATEMENT-READ): `GlobalTheory.RowClaim.HidaSetting` (`FormulaAt.lean:22-62`), `Formalism.IndefR.Links.LevCh` (`LinksDefs.lean:388-420`, `βX : GL (Fin D.sp.X'.rank) (EAf D)`), `GlobalTheory.FunObj.UnfTerm` (`FlatTensorVacuum.lean:230-239`, `coef : ℚ`).
   - Fixes: replaced `(H18)` "the number $\beta_X$ of $\mathcal R$ equals $1$" with "the adelic frame $\beta_X\in\GL_{\rk X'}(\A_{E,f})$ of $\mathcal R$ equals the identity matrix $1$"; tightened $\mathrm{coef}\in\C$ to $\mathrm{coef}\in\Q$ in (b).

2. **`res:P6.S6.R08.D1` (`GlobalTheory.ChiGrid.GridData`) — WRONG (`blocker`)**:
   - Lean read (STATEMENT-READ): `Formalism.IndefR.Lev.IsMeasLevW` (`SubgroupCharExtensionOneApply.lean:122-132`), `Formalism.MainNotions.GlobalTheoryTheory.GenusMassVolumes.AllSome` (`GenusMassVolumes.lean:11-12`), `GlobalTheory.FunObj.FinDatum` (`KernelNormConstantSpec.lean:105-125`).
   - Fixes: restored the `AllSome` existence clauses for $\theta$, $(A_\tau)$, and $(\mathrm m_\tau)$, arbitrary subgroup $K\le\GL_{\rk V_X}(\A_{E,f})$, and the relation $b_\tau A_\tau=A_\tau h_\tau$ in (e); restored "an idempotent sum of a finite set of places of $E$" in the support clause of $z_{\mathsf d}$ in (f).

3. **`res:P6.S6.R08.D2` (`GlobalTheory.Hk3.Core`) — DEVIATION (`major`)**:
   - Lean read (STATEMENT-READ / PROOF-READ): `Formalism.IndefR.Bridge.AdForms` and `Bridge.IsDC` (`Bridge.lean:18-57`), `Formalism.IndefR.Links.parAt` (`LinksDefs.lean:317-320`), `Formalism.IndefR.Mult.dualPar` (`ScalarOnPartsFull.lean:15-16`), `Formalism.IndefR.Links.reord` (`LinksChar.lean:76-78`) and `GlobalTheory.ColumnMultSum.reord_eq_conj` (`ReordEqConj.lean:24-34`, PROOF-READ confirming $((g_{\mathfrak P})_{\pi(a),\pi(b)})_{a,b}$).
   - Fixes: corrected typo "subspace $J\le G_f(V)$" to "subgroup" in (h); clarified `Bridge.IsDC` uses left cosets $aJ$ ($a^{-1}g\in J$) in (c)(iii); changed "sign-negated dual" to "value-negated dual" in (c); wrote out $((g_{\mathfrak P})_{\pi(a),\pi(b)})_{a,b}$ for `Links.reord` in (f)(G3).

4. **`res:P6.S6.R08.D5` (`GlobalTheory.FunObj.unfTerm`) — WRONG (`blocker`)**:
   - Lean read (STATEMENT-READ / PROOF-READ): `GlobalTheory.FunObj.givenLevel` (`ExistsGivenStageEqOne.lean:310-314`), `GlobalTheory.SplitFlip.glLatCong` (`RankEqCardIffExistsFrameMatrixFirstColumnBlock.lean:458-472`, `h ∈ glLat Λ ∧ ∀ x ∈ Λ, x ᵥ* (h.val - 1) ∈ c • Λ`).
   - Fixes: corrected `givenLevel` at $(i,0)$ in (c) from $1+\varpi_w^{e_w}M(\cO_{E_w})$ (not a subgroup when $e_w=0$) to $\GL(\cO_{E_w})\cap\bigl(1+\varpi_w^{e_w}M(\cO_{E_w})\bigr)$ (which equals $\GL(\cO_{E_w})$ when $e_w=0$).

### Proof, citation, and build verification

- Proofs: all 11 proof environments in `P6_S6_a.tex` are byte-identical to `before_pass3/P6_S6_a.tex`; 0 new `\LeanRef` pointers; 0 proofs needed repair.
- External citations: verified `res:P14.S2.R30ba.D1`~(a) against `Formalism.L2.DIV.FamIn` (`LiftLat.lean:60-92`, STATEMENT-READ) and `res:P11.S5.R07.D1`~(b) against `Formalism.BasicNotions.NTypes.e0` (`DataN.lean:996-1008`, STATEMENT-READ); verified all 49 unique external `\cref` targets in lines 287--802 exist in `label_index.tsv`.
- Build: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P6_S6_a.tex" --name P6_S6_a_g` -> **OK**, **59 pages**, **0 undefined control sequences**, **0 multiply defined labels**, **0 Missing character lines**, pure 7-bit ASCII, LF line endings only.


## STAGE C (NEEDS_WRITER)

Stage C editorial backlog pass (2026-12-07) for `P6_S6_a` (11 assigned `NEEDS_WRITER.md` rows, lines 50--60).

### Lean declarations read (`rhq.py sig`/`src`/`file`, `rhx.py find`/`users`)

- **Chain-vector identity (Row 3, line 52; new lemma `res:P6.S6.R08.L1`)** — all PROOF-READ:
  - `Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/ExistsMatchOver.lean:1-265`: `GlobalTheory.RowTest.{ChainVec, ChainVec.dnVec, ChainVec.w, ChainVec.dnFun, ChainVec.formX, ChainVec.lift, ChainVec.dnFrom_dnVec, ChainVec.thDn_w, ChainVec.rowForm_Th, Choice, Choice.form, Choice.form_apply, form_Th}`.
  - `Formalism.IndefR.Links.RealDat.{thDn, e0, CC, ptY, ptX, IsChain, chain_Th, chain_ioY, chain_ioX}` (`LinksDefs.lean:630-655`, `LinksChar.lean:90-95, 283-304`).
  - `Formalism.IndefR.Links.CoefA.toMap` (`LinksDefs.lean:268-276`), `Formalism.IndefR.Datum.thetaKO` (`LocalNewformFunction.lean:77-80`), `Formalism.IndefR.Lift.{IsIo, dnFrom, thetaDn, IsChainIo}` (`OrthogonalComplementCharacterisation.lean:47-56, 113-124`), `Formalism.IndefR.Mult.postOn` (`ScalarOnPartsFull.lean:107-111`), `GlobalTheory.IndefiniteRowSideFullHecke.LevelPlusSubgroup.rowForm` (`LevelPlusSubgroup.lean:63-64`).
- **Exact-division repair in `aaScalar` (Row 2, line 51; `res:P6.S6.R08.D5`~(e) and `res:P6.S6.R10a`~(d))** — all PROOF-READ:
  - `GlobalTheory.FunObj.{aaScalar, aaTerm, aaVac, aaElt, bareGrid, genAt}` (`InvVolConjLevelOne.lean:124-145`), `GlobalTheory.SplitFlip.apow` (`RankEqCardIffExistsFrameMatrixFirstColumnBlock.lean:13-14`, takes `z : ℂ`), `GlobalTheory.FunObj.path_apow_pow` (`FlatIntegrableAaVacOfConductor.lean:88-129`, confirms `((P b : ℕ) : ℂ) / 4` exact complex division, not `Nat.div`).
- **Verification of Pass 3 definitions against assigned rows (Rows 1, 2, 4--11)** — all STATEMENT-READ / PROOF-READ:
  - `GlobalTheory.Grid.{GridPre, GridPre.Is}` (`NodeYPredEqChainVertexAtRowZeroLast.lean:245-288, 384-395`) — verified already unfolded in `P6_S6_b.tex` (`res:P6.S6.R10b.D2`).
  - `GlobalTheory.FunObj.{FlatIntegrable, unfTerm, unfSupport, flatTensor, moved, charFactor, Reps.through, Reps.elt, stair, invVol, conjLevel, idxRatio, idxRatio_eq_of_le, invVol_eq_idxRatio, invVol_KO}` (`FlatTensorVacuum.lean:90-295`, `InverseUnipotentVolumeConjDiagonalUnitsGLMul.lean:13-24, 123-129`).
  - `GlobalTheory.FunObj.{givenLevel, givenDatum}` (`ExistsGivenStageEqOne.lean:302-314`), `GlobalTheory.FunObj.{prodLev, GridChoice.term, GridChoice.levTop, GridChoice.levRow, GridChoice.colMap, GridChoice.rowMap, GridChoice.SumOK}` (`InvVolConjLevelOne.lean:38-42, 233-328`).
  - `GlobalTheory.SplitFlip.{Assignment.read, Grid.blockChar, Grid.kappa, Grid.moveArgs, Grid.edgeFactor}` (`RankEqCardIffExistsFrameMatrixFirstColumnBlock.lean:845-989`), `GlobalTheory.SplitWeil.*` (`MatrixMeasurableSpace.lean:15-53`).
  - `GlobalTheory.FunObj.{Std, Std.frC, Normal, Normal.HasVec, Normal.vec, Normal.scal, Normal.kkMap, FinDatum.IsTheta, fockComp, jetTab, fockDeg}` (`KernelNormConstantSpec.lean:89-298`).
  - `Formalism.IndefR.Links.{RealDat, Face, LevCh.Is, RealDat.IsGrp, RealDat.IsFam, RealDat.IsModels, RealDat.IsThP, RealDat.models_HE, RealDat.models_gE, RealDat.models_jX, RealDat.grp_red_R}` (`LinksDefs.lean:444-623`, `LinksChar.lean:98-339`), `GlobalTheory.Hk3.Core` (`NormalFam.lean:89-96`).

### Dispositions of assigned `NEEDS_WRITER.md` rows

- Line 50 (P6_S6_b p1: objects of R10c.Ledger; `GridPre`): `ALREADY_SATISFIED` (`res:P6.S6.R08.D1`, `res:P6.S6.R08.D2`~(c),(h),(i), `res:P6.S6.R08.D5`~(b), `res:P6.S6.R08.D6`, `res:P6.S6.R10a.D1`, `res:P6.S6.R10a`; `GridPre(.Is)` in `res:P6.S6.R10b.D2` of `P6_S6_b.tex`, pointer added in `rem:P6.S6.R08.ledger`).
- Line 51 (P6_S7_c p1: ordinary-maths local grid model): `ALREADY_SATISFIED` (`res:P6.S6.R08.D5`; exact-division exponent `r(b)r'(b)/4` in `aaScalar` repaired in `res:P6.S6.R08.D5`~(e) and `res:P6.S6.R10a`~(d)).
- Line 52 (P6_S7_d p1: signature axiom; chain-vector identity): `WRITTEN` (new lemma `res:P6.S6.R08.L1` proving `GlobalTheory.RowTest.form_Th`, `ChainVec.rowForm_Th`, `ChainVec.thDn_w`, `ChainVec.dnFrom_dnVec`; signature axiom already in `res:P6.S6.R08.D1`~(c)).
- Line 53 (P6_S7_d p1: `unfTerm`, Normal place models/vacua, normalised Fock compositions): `ALREADY_SATISFIED` (`res:P6.S6.R08.D1`~(f), `res:P6.S6.R08.D4`, `res:P6.S6.R08.D5`~(b),(d), `res:P6.S6.R10a.D1`~(f),(g)).
- Line 54 (P6_S9_b p1: (H2), (H11), real datum): `ALREADY_SATISFIED` (`res:P6.S6.R08`~(a), `res:P6.S6.R08.D2`~(a)--(c), citing `res:P14.S2.R30ba.D1`~(a) and `res:P11.S5.R07.D1`~(b)).
- Line 55 (P6_S9_c p1: model conditions and core condition of a real datum): `ALREADY_SATISFIED` (`res:P6.S6.R08.D2`~(e)--(j)).
- Line 56 (P6_S6_b p2: same as line 50): `ALREADY_SATISFIED` (same as line 50).
- Line 57 (P6_S7_c p2: local grid model; (N1)--(N4) of standard and normal data): `ALREADY_SATISFIED` (`res:P6.S6.R08.D1`~(f), `res:P6.S6.R08.D4`, `res:P6.S6.R08.D5`).
- Line 58 (P6_S7_c p2: take over `levTop`, `iv_{w,j}`): `ALREADY_SATISFIED` (`res:P6.S6.R08`~(b), `res:P6.S6.R08.D1`~(f), `res:P6.S6.R08.D5`~(b)--(d); explicit cross-reference pointers added in `res:P6.S6.R10a`~(c)).
- Line 59 (P6_S7_d p2: `unfTerm`, Normal vac/vec/place models, edge characters): `ALREADY_SATISFIED` (`res:P6.S6.R08.D1`~(f), `res:P6.S6.R08.D4`, `res:P6.S6.R08.D5`~(a),(b),(d)).
- Line 60 (P6_S9_c p2: print model laws `(L_E)`, `(L_Gamma)`, `(L_Theta)`, `(L_X)` in real datum): `ALREADY_SATISFIED` (`res:P6.S6.R08.D2`~(c)(ii), (f)(G1), (h)(M8),(M10),(M12), (i)(C11)).

### Build

- `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P6_S6_a.tex" --name P6_S6_a_stC`: **OK**, **61 pages**, **0 undefined control sequences**, **0 multiply defined labels**, **0 Missing character** lines, **7 overfull boxes > 10pt** (all pre-existing; 0 overfull boxes in added lines), 63/63 `\cref`/`\eqref` targets verified, 16/16 Lean identifiers in `res:P6.S6.R08.L1` verified, 0 non-ASCII bytes, 100% LF line endings preserved.


## STAGE C REFEREE

Independent blind-unfolding Stage C referee (2026-12-07). Report written to `paper/tex/reviews/editorial/P6_S6_a.stageC_ref.md`; blind unfolding notes written prior to reading `P6_S6_a.tex`, `P6_S6_a.stageC.md`, or `STAGE C` in `.evidence.md` at `paper/tex/build/scratch_ref_stageC_P6_S6_a/blind_lean_notes.md`.

### Pre-check and blind Lean unfolding

- Integrity check: 0 deleted non-Ledger labels, 0 lost `\Origin`/`\Lean` lines; all 134 Lean identifiers across the audited `\Lean` lines verified present in the Lean SQL index (0 missing); all `\cref`/`\eqref`/`\ref` targets verified present locally or in `label_index.tsv` (including `res:P6.S6.R10b.D2` = *The grid of a real datum* in `P6_S6_b`).
- Audited all 5 changed/added items (3 numbered results/definitions + 2 remarks). Verdicts BEFORE referee repair (3 numbered results): **2 EXACT** (`res:P6.S6.R08.L1`, `res:P6.S6.R10a`), **1 DEVIATION** (`res:P6.S6.R08.D5`), **0 WRONG**, **0 NOT CHECKED** (0 blockers, 0 majors, 2 minors).

### Findings and repairs applied (1 numbered statement corrected + 1 remark phrasing polish)

1. **`res:P6.S6.R08.D5` (`GlobalTheory.FunObj.unfTerm`) — DEVIATION (minor; repaired in place)**:
   - Lean read (PROOF-READ): `FlatTensorVacuum.lean:1-405`, `SimpleSum.lean:1-107`, `RankEqCardIffExistsFrameMatrixFirstColumnBlock.lean:13-14, 157-166, 256-264, 333-340, 416-419, 475-636, 713-1120`, `T2SpaceGeneralLinearGroup.lean:85-88, 175-205`, `ExistsGivenStageEqOne.lean:20-345`, `StandardOrderExtendedBasisApplyLowBlock.lean:105-415`, `InvVolConjLevelOne.lean:120-180`, `FlatIntegrableAaVacOfConductor.lean:88-128`.
   - Verified Stage C's exact-division fix `r(b)r'(b)/4` in `aa(w)` (part (e)) is exact (`InvVolConjLevelOne.lean:144`, `FlatIntegrableAaVacOfConductor.lean:100`).
   - Repaired two pre-existing minor inaccuracies: (1) `haarVol(J)` totality convention on line 524 corrected from `(with 0^{-1}=\infty^{-1}=0)` to `ENNReal` inversion `(in [0,\infty], where 0^{-1}=\infty and \infty^{-1}=0, so \mathrm{haarVol}(J)(J)=1 whenever 0<\mu_{\rm Haar}(J)<\infty)` (`T2SpaceGeneralLinearGroup.lean:186-196`); (2) in part (c), clarified that `iterPhi_j` / `\varphi^{\rm st}_j` is defined on `M_{\mathrm{Ix}_{j+1}\times\mathrm{Ix}_j}` (not `Ix_j`), with `iter_j` applying `\mu'_1,\dots,\mu'_j` and `iterPhi_j` applying `\mu'_{j+1}` (`StandardOrderExtendedBasisApplyLowBlock.lean:353-368`, `ExistsGivenStageEqOne.lean:281-292`).
2. **`res:P6.S6.R08.L1` (`GlobalTheory.RowTest.form_Th`) — EXACT**:
   - Lean read (PROOF-READ): `ExistsMatchOver.lean:67-110, 155-174, 252-254`, `LevelPlusSubgroup.lean:63-64`, `LinksDefs.lean:161-201, 268-276, 335-336, 516-655`, `LinksChar.lean:90-95, 255-304`, `OrthogonalComplementCharacterisation.lean:44-56, 113-124`, `ScalarOnPartsFull.lean:55-111`, `LocalNewformFunction.lean:77-80`.
   - Statement (parts (a) and (b), hypotheses, all 16 `\Lean` names) and complete inductive proof verified exact with zero gaps.
3. **`res:P6.S6.R10a` (`GlobalTheory.RowTest.ConvK`) — EXACT**:
   - Lean read (PROOF-READ): `ExistsMatchOver.lean:115-289`, `BplusOfEquivariant.lean:45-78, 120-350`, `InvVolConjLevelOne.lean:1-436`, `FormulaAt.lean:1-129`, `StepUnfold.lean:1-133`, `KernelNormConstantSpec.lean:91-125, 290-298`, `ExistsNotRelZero.lean:159-163, 213-220`, `DatumVec.lean:78-81`, `LocalNewformFunction.lean:197-198`, `FiniteSumNonzeroLargeDepth.lean:44-47`.
   - Verified all parts (a)--(f), all 11 fields of `GridChoice.SumOK`, all quantifiers and totality conventions, Stage C's exact-division fix `r(b)r'(b)/4` in `p_w`, and all 33 `\Lean` names.
4. **Remarks `rem:P6.S6.R08.ledger` and `rem:P6.S6.R10a.ledger`**:
   - Verified all pointers; refined phrasing in `rem:P6.S6.R10a.ledger` from "the eleven conditions of $\mathrm{SumOK}$ in \cref{res:P6.S6.R10a.D1}" to "the archimedean ingredients of $\mathrm{SumOK}$ in \cref{res:P6.S6.R10a.D1}".

### Build

- `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P6_S6_a.tex" --name P6_S6_a_stCref`: **OK**, **61 pages**, **0 undefined control sequences**, **0 multiply defined labels**, **0 `Missing character:` lines** in `paper/tex/build/P6_S6_a_stCref/main.log`, 0 overfull boxes in edited/added lines, pure 7-bit ASCII (0 non-ASCII bytes), 100% LF line endings (0 CRLF).


## REFEREE 4

Independent referee (9 Dec 2026) of the twelve results changed or added since the edition of 2 Dec (`res:P6.S6.R08`, `.D1` to `.D6`, `.L1`, `rem:P6.S6.R08.ledger`, `res:P6.S6.R10a.D1`, `res:P6.S6.R10a`, `rem:P6.S6.R10a.ledger`). Lean read with `rhq.py sig/src/file` and `rhx.py find`; every Lean name of the audited `\Lean` lines (495 distinct names in lines 283--864) checked present in the declaration index (0 missing); every `\cref` target in lines 283--864 (237 references) present in this file or in `label_index.tsv`. Report: `reviews/closure/P6_S6_a.referee4.md`. Scratch: `build/scratch_ref4_P6_S6_a/`.

### Findings (statement audit before repair: 10 EXACT, 2 DEVIATION, 0 WRONG, 0 NOT CHECKED; proofs: 1 proof (`res:P6.S6.R08.L1`), SOUND)

1. `res:P6.S6.R08.L1` (chain-vector identity) -- statement EXACT, proof SOUND.
   - PROOF-READ: `GlobalTheory.RowTest.form_Th`, `GlobalTheory.RowTest.ChainVec.rowForm_Th`, `.thDn_w`, `.dnFrom_dnVec`, `.dnVec`, `.w`, `.dnFun`, `.formX`, `.lift`, `GlobalTheory.RowTest.Choice`, `Choice.form`, `Choice.form_apply` (`ExistsMatchOver.lean:1-260`); `Formalism.IndefR.Links.RealDat.IsChain`, `.thDn`, `.e0`, `.CC`, `.chain_Th`, `.chain_ioY`, `.chain_ioX` (`LinksChar.lean:283-304`, `LinksDefs.lean:630-655`); `Formalism.IndefR.Lift.IsIo`, `.IsChainIo`, `.dnFrom`, `.thetaDn`, `.liftInt`; `Formalism.IndefR.Datum.thetaKO`; `Formalism.IndefR.Mult.postOn`; `GlobalTheory.IndefiniteRowSideFullHecke.LevelPlusSubgroup.rowForm`; `Formalism.IndefR.Links.CoefA`, `.CoefA.ext`, `.CoefA.toMap`; `Formalism.IndefR.Links.gaL`, `.actL`, `.RealDat.eC`.
   - Every step of the printed proof is on the page or is a definition: the induction (dnFrom/dnVec) uses only (C9) in the form of `res:P6.S3.R01`~(11) (= `IsIo.eq`); (a) uses (C10) and the definitions of `thDn_mu`, `w`, `lift_mu` (`res:P6.S6.R08.D1`~(g), `res:P6.S6.R08.D2`~(i)); (b) uses (C11) and the identification of `MMap` with linear maps. Composition orders checked: `dnFrom_{m-1} = io_Y(0) o ... o io_Y(m-2)`, `dnVec_{m-1} = It_Y(0)(pol_0) o ... o It_Y(m-2)(pol_{m-2})`. `m >= 2` always (`D.R.two_le_m`, used in `path_apow_pow`). No change.
2. `res:P6.S6.R08.D2` -- DEVIATION (notation), repaired. STATEMENT-READ: `GlobalTheory.Hk3.Core`; `Formalism.IndefR.Links.LevCh.Is` (19 clauses), `RealDat` (56 fields), `Face` (7 fields), `levEnv`, `RealDat.IsGrp` with `grp_red_R/L`, `grp_levels`, `grp_record`, `grp_chiW`; `RealDat.IsFam` with its 8 abbrevs; `RealDat.IsModels` with its 21 abbrevs; `RealDat.IsChain` with its 11 abbrevs; `RealDat.IsThP` with its 7 abbrevs; `IsSymOrd`, `IsSDFrame`, `Lev.IsBaseFrame`, `ChrEq`, `IsRes`, `Lev.IsTwistPlaces`, `IsDualPair`, `CoefA.Is`, `HMod.Is`, `IsIoW`, `Lift.IsThetaP`, `Lift.chrStep`, `Lift.chrTh`, `Mult.ipM`, `ipAt`, `Mult.dimK`, `L2.DIV.IsGenericPsi`, `Bridge.SplitOff`, `L2.Host.etaAlg`, `Bridge.FamTie`, `Bridge.CoefTie`, `Bridge.CoefMapTie`, `Bridge.hLat`, `GlobalTheory.FunObj.SumChoice`. All clauses compared matched, except: the printed text wrote the place compatibility as `v_0 = pl(sigma_0)` in (c)(1) and (d)(2), while `pl` is the place map `Pl_0 -> Pl_f(E)` (Lean `pl : Pl0 → Pl D.host.E`) and the Lean clause is `A.v0 = InfinitePlace.mk D.what₂.embLL` (fields `RealDat.hv0`, `FamTie.v0`): one symbol with two meanings, ill-typed in (d)(2). Fix: both clauses now say "the infinite place v_0 of A is the infinite place of LL induced by sigma_0".
3. `res:P6.S6.R08.D3` -- EXACT. STATEMENT-READ: `Formalism.IndefR.WeilFull.RealAtO`, `.IsWeilFull`; `Formalism.IndefR.Fock.Sk.PairSetup`, `.quadOp`, `.halfTrJ`, `.mCoef`, `.nCoef`, `.fCoord`, `.adX`, `.PosF`; `Formalism.IndefR.Datum.LineAtExists`, `.IsLineAt`, `.IsONBasis`, `.cplxO`, `.unitMap`, `.IsCartanInv`, `.IsFockVacAt`, `.pureTensorO`; `Formalism.L2.Theta.lieAt`, `.oneP`, `.atTau`, `.HasInfExp`. Cross terms `alpha_S tr(X_T) - alpha_T tr(X_S)`, the guard `LineAtExists`, the nested `AllSome` of `HasInfExp` and the default of `atTau` are all printed.
4. `res:P6.S6.R08.D4` -- DEVIATION (totality convention), repaired. STATEMENT-READ: `oddE0`, `tor0`, `Tor`, `stdL`, `Th`, `ThSp`, `CoefIn`, `taylor`, `normSq`, `La0`, `La`, `YYl`, `homL`, `embV`, `VC`, `Hf`, `al`, `U`, `area`, `U1`, `sgStar`, `nrm1Sq`, `lamOf`, `GL3Theta.th0`, `ThetaVectorUpToUnits`, `LocForm`, `OnB`, `Orthonormal`, `hYY`, `LocBasis`, `LaB`, `pullB`, `coordB`, `Iop`, `Mod1All`, `lamC`, `fF`, `embT`, `Host.AA0`. Everything matched (including `round x = floor(x+1/2)` in `al`, `AA0 = b^{-1}`, the index convention of `Iop`), except that `sgStar` is `Classical.epsilon` of the stated property, so it is an arbitrary function when no function with the property exists; the printed "a chosen ... function" left that case implicit. Fix: parenthetical added in the item "on C".
5. `res:P6.S6.R08.D5` -- EXACT. STATEMENT-READ: `unfTerm`, `UnfTerm`, `unfSupport`, `FlatIntegrable`, `flatTensor`, `flatIntegrand`, `varsVol`, `phase`, `colVar`, `rowVar`, `fill`, `downMap`, `moved`, `charFactor`, `stepPt`, `Kept`, `invVol`, `conjLevel`, `symN`, `symR`, `symPr`, `rowR`, `RootEx.lev`, `.InN`, `.N`, `.embX`, `.Free`, `.basePt`, `.affPt`, `.ch`, `topRank`, `stair`, `Reps.through`, `Reps.elt`, `Tflip`, `flipStage`, `flipOrder`, `givenLevel`, `glLatCong`, `givenDatum`, `cosetSet`, `stepGroup`, `stepFn`, `StepData.TypeDatum.step`, `StepData.parPhi`, `locGrid`, `muBase`, `sLen`, `psiAt`, `unitVol`, `cosExp`, `depthAt`, `keepAt`, `repsAt`, `GridChoice.term`, `GridChoice.supp`, `bareGrid`, `genAt`, `aaElt`, `aaVac`, `aaTerm`, `aaScalar`, `SplitFlip.apow`, `squareFlip`, `fourierSum`, `invFourierSum`, `phiA`, `fFun`, `smallF`, `haarVol`, `blockLat`, `blockUnits`, `diagLat`, `dualLat`, `latA`, `matLat`, `IsPrimFrame`, `pairCols`, `setCols`, `Grid.kappa`, `Grid.nu`, `Grid.blockChar`, `Grid.moveArgs`, `Grid.edgeFactor`, `Assignment.read`, `Assignment.block`, `Grid.Cols`, `stdSplit`, `Grid.flipTensor`, `Grid.flipLevel`, `Grid.sliceB`, `Grid.joinA`, `PiLocalization₂.flip`, `PiLocalization₂.flips`, `flipPath`, `givenPath`, `oppositePath`; PROOF-READ `path_apow_pow`. The exponent of `aa(w)` is the exact complex quotient `r(b)r'(b)/4` (the term elaborates as `((P b : ℕ) : ℂ) / 4`, `FlatIntegrableAaVacOfConductor.lean:100`); the pass-3 change to a floor was wrong and had already been reverted by Stage C; the file prints the exact quotient in (e) and in `res:P6.S6.R10a`~(d).
6. `res:P6.S6.R08.D6` -- EXACT. STATEMENT-READ: `IsSquareConst`, `SquareConv`, `kerBig`, `kerSmall`, `routeBig`, `routeSmall`, `translates`, `zdeg`, `IsMatched`, `RealMatch.Matched`, `RealMatch.Over`, `HasFlip`, `HasLocal`, `IsLocVec`, `flipAt`, `tensT`, `SplitFlip.IsNatDatum`, `SplitFlip.HasDepth`, `Vol.Is`.
7. `res:P6.S6.R08` -- EXACT. STATEMENT-READ: `GlobalTheory.RowClaim.Big`, `HidaSetting` (18 fields = (H1)--(H18)), `FWT.QGuard`, `FWT.QHalf`, `RealDat.tup_mu_on`, `RowTest.Choice` (13 fields), `Choice.IsBase`, `Choice.Is`, `Choice.RealOK`, `Choice.AtScale`, `RowTest.Guard`, `psiK`, `fPsiPhi`, `Bplus`, `thetaChi`, `defPer`, `defTot`, `RowReal.genPer`, `RowReal.GenConv`, `IsTermVol`, `formTop`, `movedVec`, `UnfTerm`; the clauses changed in pass 3 ((H5), (H11) with `NTypes.e0`, (H18) `R.βX = 1`, fullness (iii), `coef` in `Q`, pointers) all match.
8. `res:P6.S6.R08.D1` -- EXACT. STATEMENT-READ: `Lev.IsMeasLevW` (nested `AllSome`, equivalent to the printed "exist ... and for every such"), `AllSome`, `Lev.IsMeasLev`, `Lev.IsMeasLevDef`, `Lev.IsMeasFD`, `Links.IsMeasDef`, `Vol.IsAt`, `Vol.Is`, `Vol.IsRow`, `levJ`, `FinDatum` (`z_cen`, `z_supp`), `Normal`.
9. `res:P6.S6.R10a.D1` -- EXACT. STATEMENT-READ: `listedWt`, `wt`, `wtOf`, `WtOK`, `nuEnd`, `L2.Col.Br.Interlace`, `.SameShift`, `ReadOK`, `IsFunForm`, `dualSubst`, `SumChoice.formC`, `psiC`, `SumChoice` (`co_is`), `aaVac`.
10. `res:P6.S6.R10a` -- EXACT. STATEMENT-READ: `RowTest.ConvK`, `psiK`, `cTot`, `vK`, `GridChoice.SumOK` (11 fields), `sAA`, `vCore`, `classSum`, `invGam`, `vSum`, `vPair`, `aaScalar`.
11. `rem:P6.S6.R08.ledger` (titled "Note") -- accurate: the three groups of the 2 Dec Ledger are on the page (`res:P6.S6.R08.D2` to `.D6`, `res:P14.S2.R30ba.D1`~(a), `res:P11.S5.R07.D1`~(b)); nothing to restore.
12. `rem:P6.S6.R10a.ledger` (titled "The components of ...") -- accurate pointers; not a Ledger.

### What changed in `P6_S6_a.tex`

- `res:P6.S6.R08.D2`~(c)(1): "the place compatibility $v_0=\mathrm{pl}(\sigma_0)$ (that the infinite place $v_0$ of $\mathcal A$ is induced by $\sigma_0$)," replaced by "the place compatibility: the infinite place $v_0$ of $\mathcal A$ is the infinite place of $\LL$ induced by $\sigma_0$;".
- `res:P6.S6.R08.D2`~(d)(2): "$v_0=\mathrm{pl}(\sigma_0)$;" replaced by "the infinite place $v_0$ of $\mathcal A$ is the infinite place of $\LL$ induced by $\sigma_0$;".
- `res:P6.S6.R08.D4`, item "on $\C$": added "(if no such function exists, $\sigma^\ast_\Lambda$ is an arbitrary fixed function $\C\to\C$, as in the formalization)".
- No proof changed; no label, `\Origin` or `\Lean` line changed; no Ledger remark added or removed (0 remarks titled "Ledger" before and after).

### Build

- `python build_section.py .../P6_S6_a.tex --name P6_S6_a_ref4`: OK, 61 pages, 0 undefined control sequences, 0 multiply defined labels, 113 undefined references (all to labels of other files, all present in `label_index.tsv`); 8 overfull boxes > 10pt, all in lines unchanged by this referee (largest at lines 213--214, unchanged since 2 Dec). File pure ASCII, LF line ends.
