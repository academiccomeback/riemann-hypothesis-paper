# Referee 4 report: P6_S7_c (2026-12-09)

Independent check of the third closing pass (results added or changed since the 2 Dec edition `build/before_pass3/P6_S7_c.tex`). The statement audit was done blind: for each root, `sig` and then `src` of every structure and predicate it uses were read and noted before the printed statement was read closely. For the proof review, the printed proof was read against the Lean proof bodies and the outline test was applied to each step. Final build: `build_section.py ... --name P6_S7_c_ref4`: OK, 61 pages, 0 undefined control sequences, 0 multiply defined labels. Every `\cref` target is in the file or in `label_index.tsv`, every `\Lean`/`\LeanRef` name exists in the Lean index, and the file is ASCII with CRLF line ends.

## STATEMENT AUDIT

Verdicts are before repair. 15 results: 11 EXACT, 4 DEVIATION, 0 WRONG, 0 NOT CHECKED.

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| res:P6.S7.R18.L19 | GlobalTheory.FlatLawsDuality.flatLaws_all | EXACT | Matches `FinPl.FlatLaws` / `IsFlatBF` / `IsFlatFB` / `HeisLaws` clause by clause: theta, dual (with `UInv` as the A_E-trace condition), iso, core, and equivariance via `opA = jacT o om0` and `psiBes(1, vecB)` | none |
| res:P6.S7.R18.L20 | GlobalTheory.T.lastRowLatticesGoodPosition_large_depth | EXACT | Matches `RowVal.ShapeAt`: (a) `Moves` on all places, (b) `topL` and `OrthAt`, (c)(i)-(v) under the same quantifiers, with `kap lastTau` = kappa_{(-xi_0)} | none |
| res:P6.S7.R18.L21 | GlobalTheory.T.besselToJacobiFirstStepFlatMapSupport_all | EXACT | Matches `FinPl.SuppFirst`; `InBig` = Big_P | none |
| res:P6.S7.R18.L22 | GlobalTheory.T.jacobiToBesselFlatMapSupport_proof | EXACT | Matches `FinPl.SupportShift` and `ShiftLaw` (`psiE(upSum N)`) | none |
| res:P6.S7.R18.L23 | GlobalTheory.FunObj.DiagLattice.exists_symR_diag | EXACT | (A), (B) and the conclusion match | none |
| res:P6.S7.R18.L24 | GlobalTheory.FunObj.OneCosetProof.oneCoset_of_isTensor | DEVIATION | The hypothesis "local tensor of depth e on the opposite path" (`Grid.IsTensor`) is not defined at the places cited ((N12) of R13, R15.L4) or in D5 | The three clauses of `IsTensor` are written into the statement: dependence on the opposite-path arguments only, vanishing off integral matrices, invariance under varpi^e-integral translations |
| res:P6.S7.R18.L25 | GlobalTheory.T.flatMapPreservesVacuum_proof | EXACT | Matches `FinPl.FlatVac`, (a)-(c) | none |
| res:P6.S7.R18.L26 | GlobalTheory.T.besselThetaContraction_extendByZero_vacuum_smooth | DEVIATION | `contr_{l,S,v_L}` was used without definition or citation. `v_L` was called a "volume datum" (in the Setting that term means a grid volume datum), but Lean `Unf.VolM` is a covolume-one datum | "covolume-one datum (mu_L, F_L)"; the integral formula of `Unf.contr` (the contraction of R21) is written into the statement |
| res:P6.S7.R18.L27 | GlobalTheory.T.lastSeeSawDatum_of_vacua_is_vacuum_both | EXACT | Matches `FinPl.LastVac`; the lastBi formula matches `lastBi` / `boxT` / `resS` / `resT` | none |
| res:P6.S7.R18.L28 | GlobalTheory.T.unfoldedVacuaAreRealDatum_largeDepth | EXACT | Matches `RowVal.VacReal` | none |
| res:P6.S7.R18.L29 | GlobalTheory.T.flatMap_besselToFourierJacobi_localModel | EXACT (stronger form) | The Lean root is `FlatLaw -> FlatLaws -> OmLoc -> FlatBF`. The page proves `FlatBF` unconditionally, discharging the hypotheses by R16 (`Unf.Flat.flatLaw`), L19 and Step 1 (`LocOm.omLoc`). Frames, model and character conventions match `LocMod.Place.*` | none |
| res:P6.S7.R18.L30 | GlobalTheory.T.flatMap_fourierJacobiToBessel_localModel | EXACT (stronger form) | Same as L29 for `LocMod.FlatFB` (frames (J, s, -xi^2 h_B), (B, s xi)) | none |
| res:P6.S7.R18.L31 | GlobalTheory.FunObj.flatTensor_pureTensor_eq_prod_contr | DEVIATION | `lines_2(gamma^op_m, phi)` (Lean `Grid.lines₂`) was not defined; every factor and index otherwise matches | The pure tensor x -> prod_{b in opposite path} phi_b(x_b) is defined in the statement |
| res:P6.S7.R18.L32 | GlobalTheory.T.exists_sign_flatDictionaryAtOnePlace_largeDepth | DEVIATION | Matches `RowVal.PlaceAt` (quantifiers, `OneLoc`, `IsTilt` with delta_m = 1, `IsLocVec`, `IsCombOf`, flat-tensor hypothesis, conclusion), but `lines_2` and `coord_{t,w}` were not defined | `coord_{t,w}(y) = ((beta_{m,j+1})_w^{-1} y_w (beta_{m,j})_w)^T` (Lean `Frames.coord`) and a reference to the pure tensor of L31 |
| res:P6.S7.R18.L33 | GlobalTheory.T.flat_dictionary_relative_base_vacua_large_depth | EXACT | Matches `Big (forall s, PlaceAt s -> ConLin -> LocAt s)` | none |

## PROOF REVIEW

22 proofs reviewed. Before repair: 20 sound, 1 blocker (L32, an outline at its essential step), 1 major (L6), 4 minor.

| id | verdict | severity | the issue with the Lean evidence | the fix |
|---|---|---|---|---|
| res:P6.S7.R18.L32 | REPAIRED | blocker | Outline at the essential step. `FlatPlace.big_placeAt` (about 220 declarations) combines ten large-depth statements. The page covered the local expansions (Step 1), asserted the scalar, and said the expansions are "instantiated at large depth by `dblP_big`". It never stated the bridge from the global data to local models. That bridge is: `LatP` (frames vs. integral matrices), `ChrP` (characters), `ArrP` = `arrowLocalModel_movedFrames` (Weil translates of the down vectors as local models on moved frames with T(1) = base vacuum), `LocP` (local matrices of r, r_0, h), `BesP`/`JacP` (moved grid frames are Bessel and Jacobi frames for s = xi^{-sigma}), `CombP` (column combinations represent their functions over 1), and the expansion property `Expands` that Step 3 uses. Step 3 called on "factorwise hypotheses" that were not stated | Added Step 0 with (S1)-(S6), each stated as in the Lean with its reason and pointer (`frameLattice_points_eq_integralMatrices_largeDepth`, `localCharacterComponents_largeDepth`, `exists_localModel_of_splitPlaceThetaFun` + `ArrowModel.weil_move` + `exists_localModel_movedFrames` = `arrowLocalModel_movedFrames`, `dictionaryPoints_localMatrices_largeDepth`, `besselFrameOfGridLattice_largeDepth` / `jacobiFrameOfGridLattice_largeDepth` with h_B = -(-xi)^sigma xi^sigma, `latticeVacuumCombination_localModel`). Added the expansion property (X_j), derived from (S3)-(S5) and the double-step and last-step expansions, with the frame compatibility h_B = -xi^2 h_{B'} that L30 needs. zeta is now defined (`zetaLoc`) together with the identity `pureTensor_phiM` / `flatTensor_phiM`. Step 3 states the product-to-sum lemma exactly and instantiates it with (X_{2l}) |
| res:P6.S7.R18.L6 | REPAIRED | major | FB propagation: "the self-dual lattice gamma^{-1} N_{0,j+2} contains L_{-,j+2}" is the wrong direction. Lean `FinPl.SplitOrbit.orbitSplit` uses `pre (mt gamma^{-1}) (latV L0)` = gamma N_0, which contains the line lattice by `line_le` from the property of gamma^{-1} in L22(b); only this direction gives gamma = o(a_0,1) kappa_0. Minor: the source Jacobi equivariance had no reference | Direction corrected; the derivation from L22(b) (`SplitOrbit.line_le`) and the choice of a_0, kappa_0 are written out. Reference added: R19.L2(a) for the Levi factor, `HandInvPf.flatFB_source` for the unipotent radical, `RowOneCos.flatFB_src_ne` |
| res:P6.S7.R18.L19 | SOUND | minor | The pairing was printed as `1/2 Tr_{A_E/A}(Tr(a^*G_W x u))`; Lean `InvStep.symplO_extX_extY` gives `Tr_{A_E/A}(xi_0 Tr(a^*G_W x u))`. The conclusion is unaffected | Formula corrected, with a pointer |
| res:P6.S7.R18.L21 | SOUND | minor | Step (1) said "a in I_v fixing the i-th isotropic line", which does not describe `InvStep.inv_int` | Rewritten as in the Lean: the dual-column vector u_b in Lambda_v fixes f; conjugating by levi(t) gives the phase e_E(xi_0 bbar (t^{-1})_ii) = 1; `integral_of_addChar_trivial_on_homLattice_line` then applies |
| res:P6.S7.R18.L26 | SOUND | minor | (a) spoke of a "compact fundamental domain", and the integrand notation did not match the formula now in the statement | Wording and notation corrected |
| res:P6.S7.R18.L29 | SOUND | minor | omega^loc, the local components of characters, "supported on p with local matrix", emb_A and simpleSum were used without definition | Defined as in `SplitWeil.om`, `Place.IsComp`, `Place.IsLoc`, `RootEx.embA` and `RootEx.simpleSum` |
| res:P6.S7.R18.L20 | SOUND | - | Sketch with 14 pointers of 2-18 declarations each; the lattices match `rowN`/`coreL`/`lineL`/`topL`/`tiltSc`/`rowId`; the self-duality and kappa_last computations were redone | none |
| res:P6.S7.R18.L22 | SOUND | - | Matches `FinPl.SuppShift.support_parts` | none |
| res:P6.S7.R18.L23 | SOUND | - | Iwasawa step, |A_ii| = 1 and the block factorisation were redone | none |
| res:P6.S7.R18.L24 | SOUND | - | (A) and (B) checked against `support_step`, `psi_shift` and `step_form`; the column computation in (B) was redone | none |
| res:P6.S7.R18.L7 | SOUND | - | Matches `RowVal.oneAt` (conductor, depth = coset exponent, levels, keep = false) | none |
| res:P6.S7.R18.L25 | SOUND | - | Matches `FlatVacuum.flatVac` / `vac_of_heisLaws` | none |
| res:P6.S7.R18.L27 | SOUND | - | Matches `LastVacPf.lastVac` | none |
| res:P6.S7.R18.L28 | SOUND | - | Matches `VacRealPf.vacReal_of_shape` case by case | none |
| res:P6.S7.R18.L8 | SOUND | - | Matches `OneVac.vacAt_of` | none |
| res:P6.S7.R18.L30 | SOUND | - | Odd-c counterpart of L29; laws and reduction match `flatFB_holds` | none |
| res:P6.S7.R18.L31 | SOUND | - | Fubini and pairing match `flatTensor_pureTensor` and the pair lemmas | none |
| res:P6.S7.R18.L33 | SOUND | - | Steps 1-4 match `locAt_of_placeAt`; Step 4 matches `CombDet.comb_det` | none |
| res:P6.S7.R18.L9 | SOUND | - | Assembly from L32, R15.L2(a) and L33; constants recomputed | none |
| res:P6.S7.R18.L16 | SOUND | - | Only a citation added (D1(f)) | none |
| res:P6.S7.R18 | SOUND | - | Only the subscript typo z^{(9)}_t fixed | none |
| res:P6.S7.R19.L1 | SOUND | - | Only a citation added (D5(e)); the exponent r(b)r'(b)/4 agrees with `FunObj.aaScalar` | none |

## LEDGER REMARKS

There were none before and there are none after. The items (E1)-(E4) of the Ledger that Pass 3 removed (`res:P6.S7.R18.Ledger`) are now on the page:
- (E1) L6, through L20, L21 and L22, with the FB step corrected here.
- (E2) L7, through L23 and L24.
- (E3) L8, through L25-L28.
- (E4) L9, through L29-L33. Here the removal was premature: the global-to-local bridge of L32 was not on the page. It is restored here as Step 0 and the expansion property, so no Ledger remark is needed.

No Ledger remark was restored.

## CHANGED BY THE REFEREE

res:P6.S7.R18.L24
res:P6.S7.R18.L26
res:P6.S7.R18.L31
res:P6.S7.R18.L32

(The following proofs were repaired or amended and their statements are unchanged: L6 (major), L32 (blocker), L19, L21, L26 and L29 (minor).)

## REQUESTS TO OTHER FILES

- `P6_S6_a.tex`, `res:P6.S6.R08.D5`: the notion "local tensor of depth e on the opposite path" (Lean `GlobalTheory.SplitFlip.Grid.IsTensor`) and the pure tensor `lines_2` (Lean `Grid.lines₂`) are used in this file (L24, L31, L32, L33) and in L7, but D5 does not define them. This file now defines them inline; defining them once in D5 would be cleaner.
- The request carried forward by Pass 3 about the floor in the exponent of aa(w) in `P6_S6_a.tex` is obsolete: `P6_S6_a.tex` no longer contains a floor there, and the exponent r(b)r'(b)/4 is printed exactly, as in `GlobalTheory.FunObj.aaScalar`.
