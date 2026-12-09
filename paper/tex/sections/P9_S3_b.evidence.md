# P9_S3_b evidence (chunk P9_S3_b, units P9.S3.R08 and P9.S3.R10)

Output: `E:/Riemann Hypothesis/paper/tex/sections/P9_S3_b.tex` (body only; chunk 2 of 2 of Part IX, section 3, no `\section` header).
Build (pre-repair `P9_S3_b_ref` -> see `reviews/P9_S3_b.review.md`; final post-repair `P9_S3_b` build recorded below).

Evidence key: **PROOF-READ** = Lean proof body read directly (in full or over the indicated line ranges); **STATEMENT-READ** = Lean signature and definitions read, proof body not read; **INFERRED** = inferred without reading.

## Added results (not in `results_part9.jsonl`; editors to number)
- `res:P9.S3.R10.L1` Bertini theorem for simple étale linear sections (`GlobalTheory.BertiniTop.bertini`, `GlobalTheory.HSShort.bertiniNumberField_of_hilbertSamuel`, `GlobalTheory.T.bertiniNumberField_of_hilbertSamuel₂`; split from `P9.S3.R10`). Placed before `R10`.
- `res:P9.S3.R10.L2` Splitting and coordinate factorisation on simple étale sections (`GlobalTheory.HSCore.exists_split`, `GlobalTheory.T.exists_coordinates_specialisedForm_prod_linearForms`, `GlobalTheory.HSShort.SplitCoord.exists_coord_spec_eq`; split from `P9.S3.R10`).
- `res:P9.S3.R10.L3` Filtration and symbol maps at simple étale sections (`GlobalTheory.HSShort.flatAt_of_simpleAt` — the tracing queue item of `P9.S3.R10` — together with `kerRes`, `filMono_of_kerRes`, `res_onto`, `totFil_totSym_ker`, `totSym_mono`, `totFil_deepest`, `totExt_props`, `shift_comm_single_mono`).
- `res:P9.S3.R10.L4` System axioms and arithmetic reduction for geometric data (`GlobalTheory.T.hilbertSamuelLatticeSystem_hyp`, `GlobalTheory.HSShort.GeoHyp.sysOf_hyp`, `GlobalTheory.T.hermitianSystemSlopeBound_of_determinantSlopeInequality`, `GlobalTheory.HSShortNum.claimS_to_hsClaimS`).

## P9.S3.R08 (Abstract slope inequality; Origin F, Ready C)
- **PROOF-READ**:
  - `GlobalTheory.T.slopeLowerBound_topLattice_offHypersurface` (`SlopeLowerBoundTopLatticeOffHypersurfaceStatement.lean`, 8--10)
  - `GlobalTheory.HSShort.SlopeTop.slopeBound` and helpers `mh_mul`, `mh_pow`, `ht_pow`, `sum_three` (`SlopeLowerBoundTopLatticeOffHypersurface.lean`, 27--257)
  - `GlobalTheory.HSShortEnd.claimS_of_numbers` (`ClaimSOfNumbers.lean`, 9--104)
  - `GlobalTheory.HSShort.det_isMultiHomogeneous` (`DetIsMultiHomogeneous.lean`, 111--125)
  - `GlobalTheory.HSShort.isMultiHomogeneous_cofactor` (`IsMultiHomogeneousCofactor.lean`, 44--66)
  - `GlobalTheory.HSShort.colCoeff_mem` (`CoeffLinearSubstColumnMemIntegralLattice.lean`, 55--86)
  - `GlobalTheory.T.coeff_linearSubst_column_mem_integralLattice` (`CoeffLinearSubstColumnMemIntegralLatticeStatement.lean`, 8--10)
  - `GlobalTheory.HSShort.ColNorm.cnrm_words_le`, `GlobalTheory.HSShort.cnrm_col_le` (`HermFamComplexTensorNormColumnUnitSpheresLe.lean`, 35--117)
  - `GlobalTheory.T.hermFamComplexTensorNorm_column_unitSpheres_le` (`HermFamComplexTensorNormColumnUnitSpheresLeStatement.lean`, 8--10)
  - `GlobalTheory.HSShort.monomial_counts` (`MonomialCountsDegreeAndWeightedSum.lean`, 37--69)
  - `GlobalTheory.HSShort.wordMem` (`ProductOfVectorMultiplicationsMemFiltrationLatti.lean`, 68--70)
- **STATEMENT-READ**:
  - `GlobalTheory.HSShort.SlopeBound`, `Sys`, `Sys.Hyp`, `Sys.Flat`, `Sys.FlatAt`, `Sys.Shape`, `Sys.Short`, `Sys.ShortCols`, `Sys.IsCo`, `Sys.det`, `Sys.deepRank`, `Sys.expo`, `ClaimS`, `cst`, `coordP`, `word`, `pw` (`HermSysHypOneLeLambdaZero.lean`, 1--276)
  - `GlobalTheory.T.productOfVectorMultiplications_mem_filtration_lattice`, `GlobalTheory.T.exists_short_columns_det_ne_zero_hilbertSamuel`, `GlobalTheory.T.det_rational_sections_eq_pow_product_linearForms`, `GlobalTheory.T.finrank_deepestFiltrationStep_eq_rational`
  - `ReciprocityTheory.GeometryOfNumbersTheory.HermFam`, `degreeOfFamily`, `deg` (`ConjSymm.lean`, 10--56), `GlobalTheory.HermTools.cnrm`, `csq` (`LinearIndependentBasisCoords.lean`, 26--73), `GlobalTheory.ChowHt.linSubst`, `formHeight`, `frameNorm` (`PointHeight.lean`, 23--36)
- **Route**: Follows `SlopeTop.slopeBound` directly: chooses a maximal-deep-rank point $s_0$ off $Q=0$; extracts $d$ short columns of `Sys.Shape` with $\det\ne 0$ (\cref{res:P9.S3.R07}); transfers $\Delta(s,l)=\gamma f(s,l)^{\operatorname{expo}}$ for all $s$ off $Q=0$ to obtain $f^{\operatorname{expo}}\mid\Delta$ (\cref{res:P9.S3.R06}~(b)); splits $\mathrm{ht}(\Delta)=\operatorname{expo}\cdot\mathrm{ht}(f)+\mathrm{ht}(G')$ and lower-bounds both (\cref{res:P9.S3.R05}~(a),(b)); applies the Hadamard-type inequality (\cref{res:P9.S3.R06}~(a)) via `colCoeff_mem` and `cnrm_col_le`; and evaluates the three-part column partition via `monomial_counts` and `claimS_of_numbers`.
- **Disagreements**: None in substance. Note that the Lean statement assumes `Irreducible f` over $F$ (not geometrically irreducible), writes $1-\rho = 1-\binom{T-1}{D}\delta/d$ explicitly in `ClaimS`, and normalises `deg` by $1/[F:\Q]$.
- **STATEMENT PASS (Ready C)**: Unfolded `SlopeBound`, `Sys.Hyp`, `Sys.FlatAt`, `ClaimS`, `cst`, and `deg` into explicit hypotheses and standard mathematical notation; zero Lean identifiers remain in statements or prose. PASS.
- **Extra dependencies not in blueprint `deps`**: None (`P9.S3.R05`, `P9.S3.R06`, `P9.S3.R07` cover all cited results).

## P9.S3.R10 (Geometric slope inequality for images of smooth projective varieties; Origin F, Ready C, Split REQUIRED)
- **PROOF-READ**:
  - `GlobalTheory.HSShort.geoBound_of_quoted'` (`ArithmeticHilbertSamuelBound.lean`, 19--21), `GlobalTheory.T.arithmeticHilbertSamuelBound` (`ArithHilbertSamuelBoundOfQuotedTheoremsStatement.lean`, 13--15)
  - `GlobalTheory.HSShortTop.geoBound_of_abstract` (`ExplicitArithmeticHilbertSamuelBound.lean`, 23--48)
  - `GlobalTheory.HSShort.bertiniNumberField_of_hilbertSamuel`, `bertiniNF_of_bertini` (`BertiniNumberFieldOfHilbertSamuel.lean`, 9--16), `GlobalTheory.T.bertiniNumberField_of_hilbertSamuel₂` (`BertiniNumberFieldOfHilbertSamuelQuotedStatement.lean`, 11--13)
  - `GlobalTheory.BertiniTop.bertini` (`BertiniSimpleZerosGenericSections.lean`, 26--63)
  - `GlobalTheory.ImageDegree.degree_image_eq_topSelf`, `finrank_quotientPiece_le_lineBundleSections`, `rankGrowth_lineBundleSections_le_image_forms` (`DegreeImageBirationalLinearSystemEqSelfInt.lean`, 44--111)
  - `GlobalTheory.Adelic.LinSys.finrank_quotient_piece_le_sections` (`QuotientPieceFinrankLeH0.lean`, 14--48)
  - `GlobalTheory.SecGrowth.rankGrowth_lineBundleSections_le_image_forms` (`RankGrowthLineBundleSectionsLeImageForms.lean`, 26--203), `GlobalTheory.Adelic.LinSys.exists_ratio_mem_of_point` (`ExistsRatioMemValuationSubringAtGenericPoint.lean`, 20--60), `GlobalTheory.isIntegral_coneRing_of_forall_valuationSubring` (`IsIntegralConeRingOfForallValuationSubring.lean`, 6--55), `GlobalTheory.ConeDeg.growth_rank_le` (`ConeDegreeGrowthChowFormIntegrality.lean`, 167--256)
  - `GlobalTheory.ChowDegree.degree_eq_hilbertDegree_of_isChowForm` (`DegreeEqHilbertDegreeOfIsChowForm.lean`, 18--23), `GlobalTheory.ChowExists.degree_eq_hilbertDegree` (`ChowFormIntExistsAndChowFormExists.lean`, 148--156)
  - `GlobalTheory.BoundaryForm.exists_form_vanishing` (`ExistsFormOutsideImageIdealVanishingOnBoundary.lean`, 16--50), `GlobalTheory.BirFiniteFibre.exists_form_finite_fibres` (`ExistsFormFiniteFibresBirationalLinearSystem.lean`, 18--101), `GlobalTheory.HSShort.FormRatio.exists_forms` (`ExistsHomogeneousFormsQuotientBirationalSystem.lean`, 15--98)
  - `GlobalTheory.HSShort.exists_elim_form_of_field` (`ExistsEliminationFormGeneralLinearFormsCone.lean`, 14--68), `GlobalTheory.HSElim.exists_elim_form` (`AevalEqZeroOfPoint.lean`, 19--87), `GlobalTheory.vanish_transfer_of_algClosure` (`VanishTransferOfVanishOverAlgebraicClosure.lean`, 12--26)
  - `GlobalTheory.PencilDisc.resultant_derivative_ne_zero`, `exists_specialise_ne_zero`, `irreducible_of_map`, `exists_poly_noSquare` (`ResultantDerivativeNeZero.lean`, 21--100), `GlobalTheory.PencilDisc.noSquare_spec_of_disc_ne_zero` (`NotSquareLinearFactorOfPencilLineDiscriminantNeZ.lean`, 15--120), `GlobalTheory.PencilDisc.irreducible_line_generic` (`IrreduciblePencilLinePolynomialGenericLine.lean`, 19--110)
  - `GlobalTheory.HSShort.Supp.finite_and_inOpen` (`LinearSectionFiniteInOpenOffBadForm.lean`, 20--83), `GlobalTheory.Adelic.subset_of_forall_pt_mem` (`SubsetOfForallPtMem.lean`, 11--44), `GlobalTheory.ConeOnto.exists_pt_of_mem_cone_of_isAlgClosed` (`ExistsPtOfMemConeOfIsAlgClosed.lean`, 21--123), `GlobalTheory.ChowZeroExt.zero_set_ext` (`ChowFormZeroSetExtensionFieldIffCommonConeZero.lean`, 17--110)
  - `GlobalTheory.HSShort.EtaleSection.spec_zero_iff`, `simpleAt_of_noSquare` (`LinearSectionEtaleOfSquarefreeChowForm.lean`, 21--134), `GlobalTheory.HSChoice.EtaleSection.natCard_subPts`, `finite_finrank` (`ExistsEqIsoSpecComp.lean`, 22--152), `GlobalTheory.etale_of_finrank_le_card_algHom_algebraicClosure` (`EtaleOfFinrankLeCardAlgHomAlgebraicClosure.lean`, 12--60)
  - `GlobalTheory.HSCore.exists_split` (`MemSubPtsIffOfToBaseEq.lean`, 18--118)
  - `GlobalTheory.HSShort.SplitCoord.exists_coord_spec_eq`, `exists_eq_C_mul_prod` (`ExistsCoordinatesSpecialisedFormProdLinearForms.lean`, 20--76), `GlobalTheory.HSCore.RatPt`, `exists_coord_atPoints` (`ExistsCoordAtPoints.lean`, 20--160)
  - `GlobalTheory.HSShort.flatAt_of_simpleAt` (`HilbertSamuelFiltrationAtGoodSections.lean`, 27--77)
  - `GlobalTheory.HSCore.nef_big_baseChange` (`NefBigBaseChange.lean`, 14--17), `GlobalTheory.HSShort.nef_big_second_baseChange` (`NefBigSecondBaseChange.lean`, 15--19), `GlobalTheory.HilbertSamuel.Data.complexify_statement` (`ComplexifyStatement.lean`, 21--25), `GlobalTheory.HilbertSamuel.Data.MulStable.baseChange` (`MulBoundAtBaseChange.lean`, 138--157)
  - `GlobalTheory.HSShort.totExt_props` (`HilbertSamuelSectionBaseChangeProperties.lean`, 51--90), `GlobalTheory.HSShort.shift_comm_single_mono` (`HilbertSamuelSectionShiftCommSingleMonomial.lean`, 122--128)
  - `GlobalTheory.HSResOnto.vanishFrom_adj_of_nef_big`, `res_onto` (`VanishesToOneOfStalkMap.lean`, 21--178), `GlobalTheory.HSShort.map_totRes_range_incl_zero` (`HilbertSamuelDegreeZeroResiduesRangeEqTop.lean`, 18--31)
  - `GlobalTheory.RegBasis.exists_regSeq`, `exists_regular_basis` (`ExistsBasisRegularSequenceOfCommonZeros.lean`, 37--127)
  - `GlobalTheory.HSCore.exists_glue_mod_regSeq` (`ExistsLiftSectionsZeroSchemeRegularSequenceLineB.lean`, 23--202), `GlobalTheory.HSCore.exists_global_of_regSeq` (`ExistsGlobalCombinationOfLocalRegularIdeal.lean`, 22--105)
  - `GlobalTheory.HSCore.filV_symV_ker` (`FilVSymVKer.lean`, 12--32), `GlobalTheory.HSShort.totFil_totSym_ker` (`TotFilTotSymKer.lean`, 15--30)
  - `GlobalTheory.HSShort.GlobWord.word_global` (`ProductOfVectorMultiplicationsGlobalResidues.lean`, 17--45), `exists_filV_mulPow`, `totSym_mono` (`HilbertSamuelFiltrationSymbolMonomialProduct.lean`, 19--74)
  - `GlobalTheory.HSCore.VanishNumberField.vanishFrom_adj` (`KawamataViehwegVanishingNumberFieldTwist.lean`, 25--124)
  - `GlobalTheory.HSKerRes.exists_global`, `kerRes` (`RestrictedSectionChartCoords.lean`, 166--198), `GlobalTheory.HSCore.filMono_of_kerRes` (`FilMonoOfKerRes.lean`, 15--59), `filP` (`FilSpaceVEqSpaceP.lean`, 16--46), `mulPow_mem_and_spaceV_le` (`MulPowMemAndSpaceVLe.lean`, 35--69), `totFil_deepest` (`HilbertSamuelVanishingFiltrationDeepestStepSpan.lean`, 20--41)
  - `GlobalTheory.HSShort.GeoHyp.sysOf_hyp`, `isFull`, `short`, `shift_comm`, `shift_single` (`HilbertSamuelLatticeSystemHyp.lean`, 22--101), `GlobalTheory.HilbertSamuel.Data.MulBound.mulBoundAt` (`MulBoundAtOfNotIsReal.lean`, 13--86)
  - `GlobalTheory.HSShortNum.claimS_to_hsClaimS` (`HermitianSystemSlopeBoundOfDeterminantSlopeInequ.lean`, 14--89)
  - `GlobalTheory.HeightTieProof.heightTie` (`FormHeightEqHt.lean`, 16--78)
  - `GlobalTheory.IsoDeg.deg_map_eq` (`FormEqOfCsq.lean`, 23--71)
- **STATEMENT-READ**:
  - `GlobalTheory.HSShort.GeoBound`, `GeoHyp`, `SimpleAt`, `Bertini`, `BertiniNF`, `HeightTie` (`HermSysHypOneLeLambdaZero.lean`)
  - `Formalism.NormVectorIdentities.Items.HSClaimS`, `hsZ`, `hsLogRho`, `hsG`, `hsR` (`HSClaim.lean`, 7--23)
  - `GlobalTheory.Adelic.LinSys`, `LinSys.IsVariety`, `LinSys.Birational`, `HermSys`, `HermSys.IsHeight`, `Tuple`, `Tuple.IsGeometric`, `Tuple.IsGoodSection` (`MemSubPtsCutBaseChangeIff.lean`, `IsHeightIffOfDegreeEq.lean`), `GlobalTheory.ChowHt.ConjCompat` (`PointHeight.lean`, 44--47), `GlobalTheory.Adelic.archSize` (`IsHeightIffOfDegreeEq.lean`, 26--27)
  - `GlobalTheory.HilbertSamuel.Geo`, `Data`, `IsNef`, `IsBig`, `sysOf`, `Tot`, `totExt`, `shift`, `totRes`, `totFil`, `totSym` (`HasBoundedPolesGlobalData.lean`, `LineBundleGlobalSectionsDimCongrPicardClass.lean`, `InclEquiv.lean`)
  - `GlobalTheory.HSCore.Quoted`, `Split`, `Coord`, `KerRes`, `FilMono` (`WellChosen.lean`, `IntegralBound.lean`), `GlobalTheory.IndefiniteRowSideFullHecke.RadicalPowers.spaceV`, `spaceP`, `mulPow` (`TopRankPowers.lean`, 40--79)
  - `GlobalTheory.Published.KawamataViehweg`, `L2ExtensionLogCanonical`, `SerreHolomorphicSections`, `NefNumerics`, `ChowFormExists`, `ChowFormIntExists`, `ChowFormHyperplaneSection`, `ProperIntersectionLength`, `ProperCut.topSelf_eq_length_of_smooth` (`TopSelfEqLengthOfSmooth.lean`, 177--204), `GlobalTheory.Vanishing.Res` (`QuasiRegularAlongOfEtale.lean`, 648--650), `GlobalTheory.Vanishing.finite_top` (`LinearIndependentPullChart.lean`, 119--132)
  - All `GlobalTheory.T.*` statement wrappers named on the `\Lean` and `\LeanRef` lines (`*Statement.lean`).
- **Route**: Split into `R10.L1` (`bertini` / `bertiniNumberField_of_hilbertSamuel`), `R10.L2` (`exists_split` / `exists_coord_spec_eq`), `R10.L3` (`flatAt_of_simpleAt`, clearing the TRACING QUEUE), and `R10.L4` (`GeoHyp.sysOf_hyp` and `claimS_to_hsClaimS`), then assembled in `R10` (`geoBound_of_abstract` / `geoBound_of_quoted'`) via `P9.S3.R08` and `heightTie` (`P9.S3.R05`~(c)). Inside `R10`, auxiliary generating data $(b_2, w_2, A_2)$ for $L_2$ required by `Geo` is constructed from Serre finiteness and base-point-freeness via $w_2=I_{N_2}$, $A_{2,\sigma}=I_{N_2}$.
- **Disagreements**:
  1. `GeoHyp` does not require `HasBoundedPoles`, `ResidueDegree`, `IntegralBound`, or `ShortGenerators.int` (those belong to `Data.Hyp` for `HSBound`/`HermObject`, which is a separate path); `geoBound_of_quoted'` only uses `GeoHyp`, with $J=\log\Lambda_0$ and $j_0=1$ in `HSClaimS 26 ...`.
  2. Although `Quoted` bundles 8 classical hypotheses, index and source inspection of the cone of `geoBound_of_quoted'` shows `Quoted.l2` (`L2ExtensionLogCanonical`) and `Quoted.gaga` (`SerreHolomorphicSections`) are not projected along this path, and `ProperIntersectionLength` is proved in-archive (`TopSelfEqLengthOfSmooth.lean`); the projected `Quoted` fields are `Quoted.kv` (Kawamata--Viehweg, \cref{res:A.9.3}), `Quoted.nef` (`NefNumerics`, \cref{res:A.9.6}), and Chow-form properties (\cref{res:A.9.5}), with Serre finiteness (\cref{res:A.9.2}) and proper intersection length (\cref{res:A.9.5}) cited as standard inputs in the theorem statement.
- **STATEMENT PASS (Ready C)**: Unfolded `GeoBound`, `GeoHyp`, `Data`, `Geo`, `Tuple`, `HermSys`, `LinSys`, `IsHeight`, `HSClaimS`, `hsZ`, `hsLogRho`, `hsG`, `hsR`, `Quoted` completely into standard algebro-geometric and Arakelov-theoretic notation; zero Lean identifiers remain in statements or prose. PASS.
- **Extra dependencies not in blueprint `deps`**:
  - `P9.S3.R07` (used by `R10.L3` and `R10.L4` for `Sys.Flat`, `Sys.FlatAt`, `Sys.Hyp`);
  - `A.9.5` (Chow forms and proper intersection length, used in `R10.L1` and `R10`).

## DELEGATED TO THE FORMALIZATION (33 `\LeanRef` pointers; 33 distinct declarations)
1. `GlobalTheory.HSShort.det_isMultiHomogeneous` (`R08`; **PROOF-READ**): multihomogeneity of $\det(P_{i,k})$ and sum of block degrees equal to $\sum_k t_k$.
2. `GlobalTheory.HSShort.SlopeTop.mh_pow` (`R08`; **PROOF-READ**): routine induction for multihomogeneity of $f^{\operatorname{expo}}$.
3. `GlobalTheory.HSShort.isMultiHomogeneous_cofactor` (`R08`; **PROOF-READ**): degree subtraction for the non-zero cofactor $G'$ in $\Delta = f^{\operatorname{expo}} G'$.
4. `GlobalTheory.HSShort.SlopeTop.ht_pow` (`R08`; **PROOF-READ**): routine induction from `HtMul` for $\mathrm{ht}(f^{\operatorname{expo}})=\operatorname{expo}\cdot\mathrm{ht}(f)$.
5. `GlobalTheory.HSShort.wordMem` (`R08`; **PROOF-READ**): inductive closure of `MulStable` under iterated column multiplication.
6. `GlobalTheory.T.coeff_linearSubst_column_mem_integralLattice` (`R08`; **STATEMENT-READ**, underlying `colCoeff_mem` **PROOF-READ**): monomial coefficient bookkeeping showing $\sum_i \mathrm{coeff}_m(P_{i,k}(w\cdot))b_i \in M_T$.
7. `GlobalTheory.T.hermFamComplexTensorNorm_column_unitSpheres_le` (`R08`; **STATEMENT-READ**, underlying `cnrm_col_le` and `cnrm_words_le` **PROOF-READ**): inductive application of `Sys.Hyp.bound` to bound unit-sphere column tensor norms by $\sqrt{\beta}^{\,t_k}\Lambda_{j_k}$.
8. `GlobalTheory.HSShort.monomial_counts` (`R08`; **PROOF-READ**): elementary binomial identities $\sum_{a<T-D}\binom{a+D-1}{D-1}=\binom{T-1}{D}$ and $(D+1)\operatorname{expo}=\binom{T-1}{D}(T+D(D+1))$.
9. `GlobalTheory.HSShort.SlopeTop.sum_three` (`R08`; **PROOF-READ**): routine disjoint three-part finite-sum partition identity.
10. `GlobalTheory.T.quotient_piece_finrank_le_h0` (`R10.L1`; **STATEMENT-READ**, underlying `finrank_quotient_piece_le_sections` **PROOF-READ**): kernel identification $I_{\mathrm{im}}\cap F[X]_m = \ker\bigl(g\mapsto g(b_0,\dots,b_{N-1})\bigr)$ giving $\dim_F R_m \le \dim_F H^0(Y,L^{\otimes m})$.
11. `GlobalTheory.T.vanish_transfer_of_vanish_over_algebraicClosure` (`R10.L1`; **STATEMENT-READ**, underlying `vanish_transfer_of_algClosure` **PROOF-READ**): Hilbert Nullstellensatz transfer of polynomial vanishing from $\overline{F}$ to any extension $K/F$.
12. `GlobalTheory.T.not_square_linear_factor_of_pencilLineDiscriminant_ne_zero` (`R10.L1`; **STATEMENT-READ**, underlying `noSquare_spec_of_disc_ne_zero` **PROOF-READ**): elementary resultant/coprimality algebra deducing squarefreeness of $f(s,\cdot)$ from non-vanishing of the pencil resultant.
13. `GlobalTheory.T.etale_of_finrank_le_card_algHom` (`R10.L1`; **STATEMENT-READ**, underlying `etale_of_finrank_le_card_algHom_algebraicClosure` **PROOF-READ**): finite $E$-algebra criterion $\dim_E R \le \#\Hom_E(R,\overline{E}) \implies R$ is étale over $E$ (Artin's lemma and faithfully flat descent).
14. `GlobalTheory.HSShort.bertiniNF_of_bertini` (`R10.L1`; **PROOF-READ**): trivial restriction of field extensions from arbitrary fields $E/F$ to finite extensions.
15. `GlobalTheory.HSShort.SplitCoord.exists_eq_C_mul_prod` (`R10.L2`; **PROOF-READ**): descending the proportionality constant $c$ from $\overline{E}^\times$ to $E^\times$ by comparing a non-zero coefficient.
16. `GlobalTheory.HSCore.nef_big_baseChange` (`R10.L3`; **PROOF-READ**): base-change preservation of nefness and bigness for $L_A$.
17. `GlobalTheory.HSShort.nef_big_second_baseChange` (`R10.L3`; **PROOF-READ**): base-change preservation of nefness and bigness for $L_2$.
18. `GlobalTheory.HilbertSamuel.Data.MulStable.baseChange` (`R10.L3`; **PROOF-READ**): extending `MulStable` from generators of $X.\mathrm{lattice}$ and $M_j$ to their base-changed $\cO_E$-spans by $\cO_E$-bilinearity.
19. `GlobalTheory.T.hilbertSamuelSectionShift_comm_single_monomial` (`R10.L3`; **STATEMENT-READ**, underlying `shift_comm_single_mono` **PROOF-READ**): algebraic verification that degree-shifting multiplication on $\prod_{j\ge 0} H^0(U_E, K_{Y_E}\otimes L_{A,E}\otimes L_E^{\otimes j})$ commutes and acts by monomials in single degrees.
20. `GlobalTheory.T.hilbertSamuelSectionBaseChange_properties` (`R10.L3`; **STATEMENT-READ**, underlying `totExt_props` **PROOF-READ**): base-change preservation of linear independence and compatibility with shift.
21. `GlobalTheory.HSResOnto.vanishFrom_adj_of_nef_big` (`R10.L3`; **PROOF-READ**): pulling back $K_Y\otimes L_2\otimes L^{\otimes j}$ to $\overline{E}$, applying Kawamata--Viehweg vanishing, and descending cohomology vanishing to $E$.
22. `GlobalTheory.T.hilbertSamuelDegreeZeroResidues_range_eq_top` (`R10.L3`; **STATEMENT-READ**, underlying `map_totRes_range_incl_zero`, `totRes_incl_zero`, and `res_onto` **PROOF-READ**): identifying the image of $H^0(Y_E, K_{Y_E}\otimes L_{2,E}\otimes L_E^{\otimes D})$ under multiplication by $e$ inside $V_{0,E}$.
23. `GlobalTheory.HSCore.mulPow_mem_and_spaceV_le` (`R10.L3`; **PROOF-READ**): inductive closure showing $H^0(Y_E, K_{Y_E}\otimes L_{A,E}\otimes L_E^{\otimes T}) + \sum_{\abs{\alpha}=T-D}\mathrm{mul}_{A'}(s)^\alpha(V_{D,E}) \subseteq V_{T,E}$.
24. `GlobalTheory.HSCore.filV_symV_ker` (`R10.L3`; **PROOF-READ**): unfolding `symV` to identify $\ker(\mathrm{sym}_a) = U_{a+1}$.
25. `GlobalTheory.HSShort.totFil_totSym_ker` (`R10.L3`; **PROOF-READ**): transporting $\ker(\mathrm{sym}_a) = U_{a+1}$ across the degree-$T$ single-component embedding.
26. `GlobalTheory.T.productOfVectorMultiplications_global_residues` (`R10.L3`; **STATEMENT-READ**, underlying `word_global` **PROOF-READ**): inductive residue compatibility for iterated multiplication by linear forms on global sections.
27. `GlobalTheory.T.hilbertSamuelFiltrationSymbol_monomial_product` (`R10.L3`; **STATEMENT-READ**, underlying `totSym_mono` **PROOF-READ**): computing the leading symbol $\mathrm{sym}_a$ on products $\mathrm{mul}(s)^\alpha\mathrm{mul}(l)(m)$.
28. `GlobalTheory.HSCore.VanishNumberField.vanishFrom_adj` (`R10.L3`; **PROOF-READ**): Kawamata--Viehweg vanishing over $\overline{E}$ descended to $E$ for $K_{Y_E}\otimes L_{A,E}\otimes L_E^{\otimes j}$ ($j\ge 0$).
29. `GlobalTheory.HSCore.filMono_of_kerRes` (`R10.L3`; **PROOF-READ**): induction on vanishing order $a$ expressing sections vanishing to order $\ge a$ as sums of degree-$a$ monomials in $s$.
30. `GlobalTheory.T.hilbertSamuelVanishingFiltration_deepest_step_span` (`R10.L3`; **STATEMENT-READ**, underlying `totFil_deepest` and `filP` **PROOF-READ**): equating $U_{T-D}$ with the span of degree-$(T-D)$ monomial images of $V_{D,E}$.
31. `GlobalTheory.HSShort.SysHyp.isFull` (`R10.L4`; **PROOF-READ**): pushing forward full $\cO_F$-lattices along the degree-$j$ embedding.
32. `GlobalTheory.HSShort.SysHyp.short` (`R10.L4`; **PROOF-READ**): pushing forward short bases along the degree-$j$ embedding.
33. `GlobalTheory.IsoDeg.deg_map_eq` (`R10`; **PROOF-READ**): invariance of $\widehat{\deg}(M_T)$ under the isometric linear equivalence identifying $V_T$ with the degree-$T$ component of $\mathcal{S}(X,\Lambda_0)$.

*(Count: 33 `\LeanRef` pointers; 33 distinct declarations.)*

## Ledger (real arguments not reconstructed)
None. All real arguments of `P9.S3.R08` and `P9.S3.R10` (and its four helper lemmas `P9.S3.R10.L1`--`L4`) are reconstructed in `P9_S3_b.tex`.

## REVIEW RESPONSES
The following issues identified in `reviews/P9_S3_b.review.md` were fixed in place in `P9_S3_b.tex` and `P9_S3_b.evidence.md`:

1. **`P9.S3.R08` statement & proof**:
   - Added "positive definite" for $(\norm{\cdot}_{j,\sigma})_\sigma$, defined $\norm{u}_{\mathrm{fr}_\sigma}:=\norm{\mathrm{fr}_\sigma^{-1}u}_2$ for all $u\in\C^N$, defined standard basis vectors $\mathbf{1}_0,\dots,\mathbf{1}_{N-1}$ and the complex tensor norm $\norm{c;\, g}_{j,\sigma}$ on $V_j\otimes_{F,\sigma}\C$ ($\mathsf{m}\ge 0$) in `(iv)`, and aligned `FlatAt` with `res:P9.S3.R07` ($F$-semilinear $\iota$, $\mathrm{mul}_{A'}$-compatibility, $\mathrm{res}\colon A'\to E^\delta$, $E$-subspaces $U_a$ and $E$-linear $\mathrm{sym}_a$, polynomial equality in $E[l_0,\dots,l_{N-1}]$).
   - Fixed the Step 5 arithmetic error ($y_{\max}(D\log\beta+\log\Lambda_T)$ corrected to $y_{\max}(\frac{D}{2}\log\beta+\log\Lambda_T)$).
   - Eliminated the variable clashes on `E` (exponent renamed to $\operatorname{expo}$) and `e` (standard basis vectors written $\mathbf{1}_r$).
2. **`P9.S3.R10.L1` statement & proof**:
   - Aligned statement with first Lean root `GlobalTheory.BertiniTop.bertini` (arbitrary field extensions $E/F$, with finite extensions noted as an immediate corollary matching `bertiniNumberField_of_hilbertSamuel`; $\delta\in\N$ in hypotheses with $\delta>0$ proved in `(i)`; fixed local trivialisations for $b(z)$ and polynomial equality in $\overline{E}[l_0,\dots,l_{N-1}]$).
   - Removed `rankGrowth_lineBundleSections_le_image_forms` from `DELEGATED TO THE FORMALIZATION` and reconstructed the real proof in Step 1 (generic-point embedding, birationality, valuative criterion of properness + base-point-freeness for integrality over the cone algebra, and conductor shift; retaining only the routine kernel bound `quotient_piece_finrank_le_h0` as a `\LeanRef`).
   - Fixed the Step 2 typo ($Q_1$ vanishes at $s$, not $(s,y)$), sharpened Step 3's irreducibility/degree proof for $P_{\mathrm{pen}}(T)$, and explained the Jacobson finiteness step in Step 4.
3. **`P9.S3.R10.L2` statement & proof**:
   - Made explicit the frame $(w,(A_\sigma)_\sigma)$ on $L$ and auxiliary data $(b_2, w_2, (A_{2,\sigma})_\sigma)$ on $L_2$ together with the exact Fubini--Study $L^2$-norm formula (`c_2(\sigma,q)`, $\norm{A_{\sigma|_F}^\top\sigma(y_q)}_2$) and trivialisation choices; renamed point index from `p` to `q` to avoid clashing with $p\colon Y\to\operatorname{Spec} F$.
4. **`P9.S3.R10.L3` statement & proof**:
   - Aligned $\delta\in\N$ in the statement and clarified `sysOf`'s degree-$j$ embedding.
   - Fixed Step `(2)`'s type error in the codomain of $\mathrm{sym}_a$ ($E^{\mathcal{M}_a(D)\times\{1,\dots,\delta\}}$ instead of $\mathcal{M}_a(D)\times E^\delta$) and fixed the definition of $W_E = H^0(Y_E, K_{Y_E}\otimes L_{A,E}\otimes L_E^{\otimes T}) + \sum_{\abs{\alpha}=T-D}\mathrm{mul}_{A'}(s)^\alpha(V_{D,E}) \subseteq V_{T,E}$ (`mulPow_mem_and_spaceV_le`), adding explicit product indices in $\mathrm{sym}_a$.
   - Added the Koszul/adjunction residue isomorphism $(K_{Y_E}\otimes L_E^{\otimes D})|_{Z_s}\xrightarrow{\sim}\cO_{Z_s}$ in `res`, named $\Phi$, replaced `\LeanRef{complexify_statement}` with `\LeanRef{MulStable.baseChange}`, and wrote out the inductive prime-avoidance + Cohen--Macaulay argument and Koszul Čech-gluing induction in Step `(1)`/`(3)` (removing the three non-routine declarations `exists_basis_regular_sequence_of_common_zeros`, `exists_lift_sections_zeroScheme_regularSequence_lineBundle`, and `HSKerRes.kerRes` from `DELEGATED TO THE FORMALIZATION`).
5. **`P9.S3.R10.L4` statement & proof**:
   - Fixed the totality leak in `(b)` by adding explicit positivity $d>0$ and $\Lambda_0,\Lambda_D,\Lambda_T>0$, and displayed the target inequality explicitly without a forward reference.
   - Reconstructed the 3-step `MulBoundAtOfNotIsReal` argument in `(a)` (denominator scaling, $F$-linear combinations, and continuity using density of $\sigma(F)\subseteq\C$ for totally complex $F$), plus noted $N\ge 1$ from base-point-freeness.
   - Added justification for $\log 2 > \tfrac{1}{2}$ in `(b)` and wrapped the long `multline*` display, eliminating the pre-repair `12.58pt` overfull box.
6. **`P9.S3.R10` statement & proof**:
   - Fixed the unbound variable `k` on line 228 ($v\in\langle w_{\cdot,k}\rangle_{\cO_F}$ corrected to $v\in\langle w_{\cdot,0},\dots,w_{\cdot,n-1}\rangle_{\cO_F}$), added conjugation compatibility $\norm{A_{\overline{\sigma}}^{-1}\overline{z}}_2 = \norm{A_\sigma^{-1}z}_2$ (`ConjCompat A`) on $(A_\sigma)_\sigma$, and added "positive definite" for $(\norm{\cdot}_{j,\sigma})_\sigma$.
   - Explicitly constructed $(b_2, w_2, (A_{2,\sigma})_\sigma)$ on $L_2$ in the proof via Serre finiteness and base-point-freeness, and noted $d>0$ and $\Lambda_0,\Lambda_D,\Lambda_T\ge 1>0$ for `R10.L4`(b).
   - Upgraded newly read Lean proofs in `DELEGATED TO THE FORMALIZATION` from `STATEMENT-READ` to underlying `PROOF-READ` (`STATEMENT-READ` retained only for the one-line `GlobalTheory.T.*` wrappers whose underlying proofs are `PROOF-READ`).

## Page count
Post-repair build (`P9_S3_b`): 14 pages (`undefined references (expected for other sections): 33 | undefined control sequences: 0 | multiply defined labels: 0 | overfull boxes > 10pt: 0 (max 4pt)`).
