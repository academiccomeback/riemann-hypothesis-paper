# Evidence for chunk P8_S6_c (unit P8.S6.R11, Counting theorem)

File: `E:/Riemann Hypothesis/paper/tex/sections/P8_S6_c.tex`. One unit, written as a definition, eleven lemmas/propositions and the theorem:

| label | kind | content | first Lean root |
|---|---|---|---|
| res:P8.S6.R11.L1 | definition | counting data (D1)-(D10), hypotheses H(C_g,n_0) | `Formalism.MainNotions.S.AutInst`, `RowsAut`, `GlobalTheory.Count.CountHyp` |
| res:P8.S6.R11.L2 | lemma | spectral expansion of the kernel | `GlobalTheory.Dec.KernelB` / `GlobalTheory.KernelExpansion.kernelB` |
| res:P8.S6.R11.L3 | lemma | decay of lowest-K-type coefficients | `GlobalTheory.DSId.DecGap` |
| res:P8.S6.R11.L4 | lemma | pointwise bound for the test function | `GlobalTheory.Deep.PtBound` |
| res:P8.S6.R11.L5 | lemma | near elements unipotent; definite case D = D* | `GlobalTheory.Dec.NearUnip`, `GlobalTheory.Dec.definite_count_of_finite` |
| res:P8.S6.R11.L6 | proposition | volume step (VS) from Siegel-Weil | `GlobalTheory.GaussMean.volumeStep_of_siegelWeil` |
| res:P8.S6.R11.L7 | lemma | volume ratio; absolute volume bound | `GlobalTheory.FlagMeas.AbsoluteVolume` |
| res:P8.S6.R11.L8 | proposition | measure of a flag stratum | `GlobalTheory.FlagMeas.FlagMeasureBound` |
| res:P8.S6.R11.L9 | lemma | rare short vectors (constant bound, nonzero-flag bound) | `GlobalTheory.FlagMeas.ConstantBound`, `NonzeroFlagBound`, `RareFlags.FlagRare` |
| res:P8.S6.R11.L10 | lemma | near terms at moderate points | `...NearNonzeroTerms.NearModerate` |
| res:P8.S6.R11.L11 | lemma | far terms at moderate points | `GlobalTheory.Deep.FarBound`, `...FarTermsModerate.FarModerate` |
| res:P8.S6.R11.L12 | lemma | deep region; finiteness of D(e) | `GlobalTheory.T.deepPoint_bound_cuspidalIsometricIntertwinerFamily`, `...DeepSet.DeepBound`, `GlobalTheory.RowsFinMult.rows_finiteDimensional` |
| res:P8.S6.R11.L13 | proposition | counting theorem with counting hypotheses | `GlobalTheory.IndefiniteRowSideFullHecke.LatticeCountingTheorem.CountingTheorem` |
| res:P8.S6.R11 | theorem | counting theorem; record constants c30, cIc | `GlobalTheory.CountConstants.count_constants_of_siegelWeil` |
| res:P8.S6.R11.forms | remark | other forms, consumers | |
| res:P8.S6.R11.ledger | remark (Ledger) | seven unreconstructed real arguments | |

## Root check
The first Lean root `GlobalTheory.CountConstants.count_constants_of_siegelWeil` (PROOF-READ) is the statement of the unit: assuming `SiegelWeilUnitaryConvergent`, there are `c30 : List R -> CountingConstants` and `cIc` with `0 <= C`, `2(CYL+1) <= A`, `0 < cIc <= c`, and `CountAllPointsClass P Fm n0 A C c cb` for every predicate `P` and family `Fm`. Its proof: `count_typed_of_volumeStep (volumeStep_of_siegelWeil hSW)`, choice `c30 l = <0, n0(Af l), Af l, 0, C0(Af l), 1/16, 1/16>`, `Af l = 2(l.getD 6 0 + 1)`, `cIc = 1/16`, then `count_class_of_count`. `FamP.cOut` index 6 is `Fm.CYL` (read in `Formalism/SharpRestriction/ParamsHeightRankConstant.lean:108`).

## Disagreements between sketch and Lean
1. The sketch states `|D_all - D*| <= e^{-c rf log r} D*` and a cylinder-set form. The first root is a family-free statement about every admissible idempotent `e` of every unitary group datum (`CountIdempotentsClass` does not depend on the point `D`). The D_all form (`Formalism.MainNotions.FrobeniusProjectedBounds.adm7`, `Formalism.MainNotions.S.CountE.CountRowsClass`) and the cylinder form (`Formalism.L2.GlobalTheoryTheory.ConcN.CountAllRows`) are lean roots 3 and 4 of the unit but are not proved by the first root; they are obtained by applying the theorem to the row idempotents in P8.S7.R07 (`GlobalTheory.CountRowByName.row_counts_of_labels_alt`). Recorded in Remark res:P8.S6.R11.forms; not proved here. `adm7`, `CountAllRows`: STATEMENT-READ.
2. The theorem has the explicit hypothesis `HeckeCharacterZeroLocus.SiegelWeilU.SiegelWeilUnitaryConvergent` (Weil's Siegel formula in the convergent range, FinVol and SiegelDensities). It is stated as (SW) and attributed to A.5.4 (A.5.4 is not in the unit's deps; added).
3. `CountIdempotentsClass` carries an arbitrary predicate `P I mu_f g0 e` as a hypothesis, never used; dropped from the printed statement (the printed statement is the case P = True, equivalent).
4. `CountingConstants` has 7 components (Cres, n0, A, Cb, C, c, cb); the theorem uses Cres = Cb = 0.
5. Lean root 9 `Formalism.MainNotions.AdmissibleBoundsFromSource.CountTheoremHypotheses` (STATEMENT-READ) is the point-level form of hypotheses (C1)-(C4) (with n = r, q = r_S + 1); it is not used by the proof of this unit (mentioned in the Remark).
6. The sketch's exponent `c = 1/16` is confirmed; also `cb = 1/16` (the constant in `log log b <= cb n f log n`).
7. Lean uses `min p q` for the real rank; under (H1) it equals q (`countHyp_numerics`: `min p q = q`). The paper writes q.

## STATEMENT PASS (Ready C)
`CountAllPointsClass P Fm n0 A C c cb` = `0 < c` and `0 < cb` and for all x, i: `CountIdempotentsClass P (Fm.D x i) n0 A C c cb`; the latter = for all unitary group data `I : AutInst` (unfolded: CM extension `cm`, hermitian `J` with `det J != 0`, self-dual lattice `L` (`L_dual`), signs `eps v`, embeddings `phi v` over v, frames `P v` with `P* J^phi P = Jm eps`, topology from congruence subgroups `Kg`), b, lam, g, g0, e, H, sigma, w, Hs, sigmas, tens, mu_f, fund, R, Re, h:
`HidaSetting I n0 A b lam mu_f g g0 e` (= n0 <= n; one signature (p,q) at all v with q^2 <= n; 2 <= b; log log rd <= n; lam v HC parameters; |lam v a| <= b^2; `IsAdmIdem mu_f g g0 e` (locally constant, e*e = e, e(x^-1) = conj e(x), positive type, supp in Kset = Stab(L^), Kg g-bi-invariant, supp unipotent mod g0); 1 <= g <= b^A; g0 prime; 4n < g0; `SplitsCompl E g0` (every prime over g0 has norm g0 and is unramified)) -> P -> `CountData` (IsDS, IsLowUnit, IsHilbTensor, mu_f Haar, IsFundDom, IsRightReg, IsRConvF e Re) -> gap h at all v -> `C n^19 f^5 log(b rd) <= h` -> `log f <= sqrt n` -> `log log b <= cb n f log n` -> `|Dcount - Dstar(fdegAll) | <= exp(-c n f log n) Dstar`. With `Dcount = finrank (eHom)`, `eHom = Re o HomS`, `HomS = G_inf-intertwiners Hs -> L2(fund)`, `Dstar d = d * vol(fund) * Re e(1)`, `fdegAll = prod fdegOf`, `fdegOf = |w|^4 / int |<w, sigma(g) w>|^2`. `IsDS` = complete, nontrivial, unitary strongly continuous on U(J_eps), irreducible, square-integrable, contains the K-type lowK = lam + rhoN - rhoC, which minimises |mu + 2 rhoC|^2. `IsLowUnit` = unit vector in the lowK-isotypic subspace. All Lean identifiers replaced by (D1)-(D10) of L1 and (C1)-(C4) of the theorem. `SiegelWeilUnitaryConvergent` = for all CM E/F, M, J: `FinVol` and `SiegelDensities` (theta mean = product of continuous local densities, 2n' < M, pure tensor Schwartz-Bruhat functions), printed as (SW).

## Lean declarations read
PROOF-READ (body read, text follows it):
`GlobalTheory.CountConstants.count_constants_of_siegelWeil`; `Formalism.MainNotions.S.CountE.count_class_of_count`; `GlobalTheory.CountBridge.count_typed_of_volumeStep`; `GlobalTheory.CountBridge.count_unbundled`; `GlobalTheory.T.unitaryAutomorphicCounting_unbundled` (wrapper); `GlobalTheory.T.unitaryAutomorphicCounting_of_compactDualVolumeRatio` (wrapper); `GlobalTheory.CountFinal.countingTheorem_of_volumeStep`; `GlobalTheory.T.discreteSeries_counting_of_finite_and_bounds` (wrapper); `GlobalTheory.CountSum.countingTheorem_of_finite_of_bounds`; `GlobalTheory.abs_integral_sub_const_mul_le_of_split` (first 20 lines + statement); `GlobalTheory.abs_sub_le_exp_neg_sixteenth_mul` (first 15 lines + statement); `GlobalTheory.DecGapBound.decGap_of_formulaGap`; `GlobalTheory.DecGapBound.dec_exp`; `GlobalTheory.DecGapBound.norm_Phi_le`; `GlobalTheory.DecGapBound.weighted_bound`; `GlobalTheory.MinorDecay.prod_leadMinor_decay`; `GlobalTheory.MinorDecay.minor_bound`; `GlobalTheory.MinorDecay.conj_facts`; `GlobalTheory.Jet.FormGapFree.formulaGap` (first 40 lines only; structure, see Ledger (i)); `GlobalTheory.Deep.ptBound_of_decGap`; `GlobalTheory.NearElement.near_unipotent`; `GlobalTheory.Dec.definite_count_of_finite`; `GlobalTheory.GaussMean.volumeStep_of_siegelWeil`; `GlobalTheory.GaussMean.Step.volumeStep_of_siegelMean`; `GlobalTheory.OneVectorMean.siegelMeanCc_of_oneVectorCc`; `GlobalTheory.StabUnfold.gaugeUnfold`; `GlobalTheory.StabUnfold.unfold_sib` (first 80 lines); `GlobalTheory.FlagMeas.AbsVol.absoluteVolume_of_volumeStep`; `GlobalTheory.FlagMeas.Bound.flagMeasureBound`; `GlobalTheory.FlagMeas.constantBound`; `GlobalTheory.NonzeroFlag.nonzeroFlagBound`; `GlobalTheory.FlagRareProof.flagRare_of_nonzeroFlagBound`; `GlobalTheory.NearMod.nearModerate`; `GlobalTheory.NearType.near_terms_one_type`; `GlobalTheory.NearType.integral_count_dens`; `GlobalTheory.NearType.tsum_le_card`; `GlobalTheory.FarTerms.farBound_of_ptBound`; `GlobalTheory.Deep.farModerate_of_farBound`; `GlobalTheory.DeepRegion.deepBound`; `GlobalTheory.DeepKernel.deep_kernel_bound_of_ptBound`; `GlobalTheory.DeepFamilyGap.deep_bound_family`; `GlobalTheory.DeepFamilyGap.iterate`; `GlobalTheory.RowsFinMult.rows_finiteDimensional`; `GlobalTheory.KernelExpansion.kernelB` (first 30 lines); `GlobalTheory.KernelExpansion.integrable_ph`; `GlobalTheory.KernelExpansion.exists_orthonormal`; `GlobalTheory.KernelExpansion.ae_eq_of_pairing`.

STATEMENT-READ (definitions and statements): all definitions of `Formalism/SharpRestriction/CuspSpanNormBounds/GlobAut.lean` (AutInst, Gf, Ginf, GA, Kset, Kg, UnipMod, GFset, muA, IsFundDom, L2, IsRightReg, IsRConvF, IsHilbTensor, HomS, eHom, Dcount, vol, Dstar, convF, IsPosType, IsAdmIdem, f, rd, pAt, qAt, RowsAut, RowsAut.D); `Development/AbelianVarietyTheory/Definitions/SemilocalFrames/LayerProd.lean` (dOp, dHS, rkR, decE, IsGauge, layerProd, lamX, frm, least, tau1, stepLe, stepLt, HasFlag, HasType, nearSet, kern, IsDSData, SigIs, GapGe, ph, phe, mainTerm, prob, IsNear, bigX, epN, tauStar, CountHyp); `DefClassNum.lean` (sphV, volU, dimN, zetaE, kapBd, simplexH, dens, typeSet, covol, gaugeVol, SameField, HasSig, IsGaugeSub, IsIsoFlag, flagN, flagM, maxK, detOn, locSize, glVol, defClassNum); `IsGaugeAll.lean` (flagAt, IsSatFlag, IsGaugeAll, cIw, rankFac); `SameKindIsometric.lean` (ResidueBound, SameKindIsometric, GenLinVolume, VolumeStep, VolumeInvariant, VolumeRatio, IwasawaFormula, RadicalCovolume, UnfoldBound, FlagMeasureBound, ConstantBound, NonzeroFlagBound, RankTwoClasses, AbsoluteVolume); `CuspFrame.lean` (PtBound, FarBound, CuspFrame); `EigenfunctionFiniteCoefficients.lean` (IsHCDS, DSClass, StrictLow, EigenfunctionFiniteCoefficients, SphUnique, FormulaGap, DecGap); `ConvolutionSmoothL2.lean` (KernelA, KernelB, GlobalProj, ProjAbs, TensorRep, PhMaj, CountRat, TauLip, RowsFinite, NearUnip, Cuspidal); `HermitianFormUnitaryOneOne.lean` lines 1-140 (muInf, dSum, majPh, LocDec, HBig, kerC, IsContRep, phG); `PosPartUnitaryMul.lean` lines 1-60 (Phi, ps, Psi); `GaugeUnfold.lean` (gauss, gaussDens, gaussSum, meanConst, SiegelMean, IsPerpInst, GaugeUnfold); `SiegelMeanCc.lean` (OneVectorCc, SiegelMeanCc); `SiegelWeilUnitaryConvergent.lean` (FinVol, SiegelDensities, SiegelWeilAt, SiegelWeilUnitaryConvergent); `NearNonzeroTerms.lean`, `FarTermSum.lean`, `FarTermsLatticeBound.lean`, `AutomorphicBallCount.lean`, `PointwiseKernelBound.lean`, `DeepKernelBound.lean`, `DeepSetBound.lean`, `RareFlags.lean`, `LatticeCountingTheorem.lean`; `PlaceDegreeData.lean` (HidaSetting, CountData, fdegAll, phOf, adm7, PointsLemma); `BridgeCountE.lean` (CountIdempotentsClass, CountRowsClass, CountAllPointsClass); `SArith.lean` (SplitsCompl); `Formalism.HN` sizes (`StatementPl.lean`: ht, size, htQ, sizeQ, leastSize, largestSize, rkK); `Formalism.HermitianLatticesTheory` (massRatioRightSide, lValEta, vInv, fDeg, IsCMUnram); `PI.UpqRep` / `Formalism.MainNotions.S` discrete-series predicates (IsDS, IsLowUnit, IsFdeg, fdegOf, lowK, lowKSub, rhoC, rhoN, IsKTypeOf); `Formalism.MainNotions.S.CountingConstants`; `Formalism.MainNotions.FamP.cOut`, `FamP.CYL`; `Formalism.MainNotions.AdmissibleBoundsFromSource.CountTheoremHypotheses`; `Formalism.L2.GlobalTheoryTheory.ConcN.CountAllRows`; `Formalism.MainNotions.FrobeniusProjectedBounds.adm7`; and the statements of every declaration delegated below.

## Results used that are not in the unit's deps
- A.5.4 (Weil's Siegel formula, convergent range): the hypothesis (SW).
- Classical facts quoted by name: Schur orthogonality / Godement's theorem for square-integrable irreducible representations (L2(a), theorem (a)); Witt's theorem (L6 step 4); the Cauchy-Binet formula and a cumulant inequality for bounded centred variables (L3); Newton's identities (L5); Siegel's volume of GL_j over a number field (L8); an upper bound for the residue of the Dedekind zeta function (L9). Each has a Lean pointer.
- Mentioned but not used in proofs (forward, in the opening paragraph and the Remark): P8.S7.R07, P8.S6.R12.
- Used from deps: P6.S6.R43a, P4.S4.R00a (unitary group datum), P3.S1.R16 (ht, size), P5.S3.R01 (R(M), L_F(M, eta^M)), P3.S4.R09 (families, C_YL), A.4.3 (Hasse principle, Landherr).
- Route: the text follows the Lean route throughout (no different route taken).

## DELEGATED TO THE FORMALIZATION (pointers "(formalized as \LeanRef{...})", kind (c))
Each: declaration; evidence; why routine.
1. GlobalTheory.PointFlag.flag_spec; SR; Harder-Narasimhan existence/uniqueness of the canonical flag for the size function.
2. GlobalTheory.NonzeroFlag.mem_typeSet; SR; isotropy bound |j| <= q from self-duality.
3. GlobalTheory.KernelExpansion.integrable_ph; PR; integrability of the majorant (decay beats volume growth).
4. GlobalTheory.Dec.projAbs_holds; SR; Godement's projector theorem for square-integrable representations (classical).
5. GlobalTheory.GlobProj.conv_prod; SR; R(phi_e) = R(phi)R(e), Fubini.
6. GlobalTheory.GlobProj.globalProj_holds; SR; assembly of the projector statement.
7. GlobalTheory.KernelExpansion.kernelB; PR (top); kernel = sum of F_i conj F_i; integration on the diagonal.
8. GlobalTheory.DecGapBound.decGap_of_formulaGap; PR; Cartan reduction to exp X.
9. GlobalTheory.MinorDecay.minor_bound; PR; cumulant bound for a convex sum of exponentials.
10. GlobalTheory.T.hs_le_weighted_sum_blockVariances_of_gap; SR; counting the weights of each off-diagonal entry.
11. GlobalTheory.MinorDecay.prod_leadMinor_decay; PR; combination of 9 and 10.
12. GlobalTheory.DecGapBound.norm_Phi_le; PR; |Phi| as product of minors, last minor = det = 1.
13. GlobalTheory.DecGapBound.dec_exp; PR; Cauchy-Schwarz on K with the X = 0 case of (CF).
14. GlobalTheory.DecGapBound.decHS_le_decE; SR; d(g) >= sqrt2 d_op(g), monotonicity.
15. GlobalTheory.rowsAut_idem_elementary; SR; e(1) = int |e|^2, positive type.
16. GlobalTheory.Deep.ptBound_of_decGap; PR; product over places.
17. GlobalTheory.PointLattice.lamX_unipMod; SR; translation of the support conditions of e to Lambda_z.
18. GlobalTheory.NearElement.trace_pow_cong; SR; trace congruence mod a radical ideal.
19. GlobalTheory.NearUnitaryExp.near_arch; SR; direct estimate of exp X near 1.
20. GlobalTheory.unipotent_of_trace_pow_eq_size; SR; Newton's identities.
21. GlobalTheory.NearElement.near_unipotent; PR; numerics of delta.
22. GlobalTheory.Dec.definite_count_of_finite; PR; assembly of the definite case.
23. GlobalTheory.GaugeConst.exists_unique_isGauge; SR; existence/uniqueness of the Riemannian normalisation.
24. GlobalTheory.GaussMean.oneVectorCc_of_siegelWeil; SR; specialisation of (SW) to one vector.
25. GlobalTheory.SiegelWeilMean.const_eq; SR; product of local constants (algebra).
26. GlobalTheory.OneVectorMean.siegelMeanCc_of_oneVectorCc; PR (top); transport of the one-vector formula to G(A).
27. GlobalTheory.GaussMean.Limit.siegelMean_of_cc; SR; monotone convergence to the Gaussian.
28. GlobalTheory.T.stabilizer_transitive_adelic_unit_length_vectors; SR; one K_f-orbit of unit vectors (local transitivity).
29. GlobalTheory.T.gaussianQuadricDensity_exists_pos_continuous; SR; positivity of the Gaussian density.
30. GlobalTheory.GaussMean.Step.volumeStep_of_siegelMean; PR; cancellation of the identities.
31. GlobalTheory.T.mass_ratio_rank_factor; SR; R(M) U_M^f = rho(M) U_{M-1}^f (algebra).
32. GlobalTheory.FlagMeas.SameKindIsometric; SR; Hasse principle/Landherr (A.4.3).
33. GlobalTheory.FlagMeas.VolumeInvariant; SR; volume depends only on field and signature.
34. GlobalTheory.T.hermVolumeRatioSameKind_of_volumeRatioInduction; SR; iteration of (VS).
35. GlobalTheory.T.unitaryGaugeVolume_le_classNumber_definite; SR; definite volume <= U_2^f times class number.
36. GlobalTheory.T.absolute_hermitian_volume_bound_arith; SR; elementary numerical estimate.
37. GlobalTheory.T.pointsOfFlagTypeSet_measurable_and_invariant; SR; measurability/invariance.
38. GlobalTheory.T.unitary_adelic_quotient_volume_pos_lt_top; SR; 0 < vol < infinity.
39. GlobalTheory.T.leftQuotientCovolume_eq_fundamentalDomain_inter; SR; covolume = measure on a fundamental domain.
40. GlobalTheory.T.genLin_tamagawa_volume; SR; Siegel's volume of GL_j (classical).
41. GlobalTheory.T.prod_five_factors_hermitian_volume; SR; algebraic collection into kappa.
42. GlobalTheory.FlagMeas.Bound.flagMeasureBound; PR; ENNReal division and assembly.
43. GlobalTheory.FlagPush.lintegral_type_le; SR; simple-function approximation.
44. GlobalTheory.T.log_unitarySphereVolumeProduct_ratio_le_large_rank; SR; factorial estimate.
45. GlobalTheory.T.unitarySphereVolumeProduct_ratio_and_inv_bounds; SR; factorial estimate.
46. GlobalTheory.T.rootDiscr_ge_three_halves_of_isTotallyComplex; SR; Minkowski-type lower bound rd >= 3/2.
47. GlobalTheory.T.dedekindZeta_residue_le_sixteen_log_rootDiscr_pow; SR; classical residue upper bound.
48. GlobalTheory.T.neg_log_prod_lValEta_le_and_pos; SR; Euler-product estimate.
49. GlobalTheory.FlagMeas.constantBound; PR; summation of the exponents.
50. GlobalTheory.CountSteps.steps; SR; least < 1/2 iff Lambda(<1/2) != 0.
51. GlobalTheory.T.lintegral_flagSizeDensity_le_one; SR; explicit iterated integral.
52. GlobalTheory.T.sum_two_pow_pred_mul_exp_neg_le_exp_neg_third; SR; geometric series.
53. GlobalTheory.NonzeroFlag.nonzeroFlagBound; PR; union bound over compositions.
54. GlobalTheory.FlagRareProof.flagRare_of_nonzeroFlagBound; PR; e^{-T/3} <= e^{-T/4}.
55. GlobalTheory.Dec.countHyp_numerics; SR; numerical consequences of H.
56. GlobalTheory.SplitRadical.isRadical_span_of_ncard_primesOver; SR; split prime gives radical ideal.
57. GlobalTheory.Count.layerProd_count_mul_density_le_two; SR; elementary product inequality.
58. GlobalTheory.NearType.integral_count_dens; PR; explicit integral of prod c_i/tau_i.
59. GlobalTheory.NearType.near_terms_one_type; PR; one-type assembly.
60. GlobalTheory.moderate_log_factor_absorbed; SR; numerics.
61. GlobalTheory.TypeDecomp.lintegral_le_sum_types; SR; decomposition of F by types.
62. GlobalTheory.NearMod.nearModerate; PR; sum over types.
63. GlobalTheory.sum_over_dyadic_shells; SR; dyadic decomposition + geometric series.
64. GlobalTheory.FarTerms.farBound_of_ptBound; PR; assembly.
65. GlobalTheory.Deep.epN_pos_and_le_inv_sqrt_and_mul_le_log_two; SR; numerics.
66. GlobalTheory.gap_threshold_pays_far_terms; SR; numerics.
67. GlobalTheory.Deep.farModerate_of_farBound; PR; integration over F_mod.
68. GlobalTheory.DeepFamilyGap.deep_bound_family; PR; induction combining the four steps (whose proofs are Ledger (iv)).
69. GlobalTheory.deep_region_exponents; SR; numerics (rho <= log 2, Psi g^{2N} X^N <= e^{-N}).
70. GlobalTheory.CongIndex.measure_Kset_le; SR; index of the principal congruence subgroup.
71. GlobalTheory.T.idempotent_intertwiner_images_cuspidal_of_level; SR; images cuspidal and of level K_f(g).
72. GlobalTheory.T.measure_fundamentalDomain_lt_of_deepPoint_bound; SR; combination of (a) and (V).
73. GlobalTheory.EvalBound.exists_contRep_bound_of_isKTypeOf; SR; sup bound of one lowest-K-type form.
74. GlobalTheory.RowsFinMult.rows_finiteDimensional; PR; Bessel/integration argument.
75. GlobalTheory.T.exists_orthonormal_cuspidal_isometric_intertwiners; SR; family attached to an orthonormal basis.
76. GlobalTheory.Dec.kerDiag_basis_indep; SR; basis independence of sum |F_i|^2.
77. GlobalTheory.DeepKernel.deep_kernel_bound_of_ptBound; PR; kernel = sum |F_i|^2, apply (a).
78. GlobalTheory.DeepRegion.deepBound; PR; integration over F_deep.
79. GlobalTheory.NearMeas.nearAbs_measurable_and_split; SR; measurability and term-wise splitting.
80. GlobalTheory.abs_integral_sub_const_mul_le_of_split; PR; elementary integral inequality.
81. GlobalTheory.abs_sub_le_exp_neg_sixteenth_mul; PR; final numerics.
82. GlobalTheory.CountSum.countingTheorem_of_finite_of_bounds; PR; assembly (also written out in the text).
83. GlobalTheory.CountFinal.countingTheorem_of_volumeStep; PR; assembly of the ingredients.
84. GlobalTheory.schur_orthogonality_unitary; SR; Schur orthogonality (classical).
85. GlobalTheory.T.ncard_primesOver_eq_finrank_of_unramified_split; SR; split prime count.
86. GlobalTheory.CountBridge.count_unbundled; PR; translation of hypotheses.
87. GlobalTheory.CountBridge.count_typed_of_volumeStep; PR; translation.
88. GlobalTheory.CountConstants.count_constants_of_siegelWeil; PR; choice of the constants.
89. Formalism.MainNotions.S.CountE.count_class_of_count; PR; renaming of hypotheses.

(Several of these are assembly steps whose content is also written out in the text; they are listed because they carry a pointer.)

## Ledger entries (real arguments not reconstructed; Remark res:P8.S6.R11.ledger)
(i) Compression formula (CF) for the lowest K-type: `GlobalTheory.Jet.FormGapFree.formulaGap` (with `GlobalTheory.Jet.Germ.germ_jet_zero`, `GlobalTheory.Jet.Anal.lowK_analytic`, `GlobalTheory.DerEx.exists_isDer_lowKSub`). Only the first 40 lines and the outline were read.
(ii) Flag-stratum one-class bound: Iwasawa integration formula `GlobalTheory.T.unitary_iwasawa_integration_formula_real_place` (dom 329), unipotent radical covolume `GlobalTheory.T.unipotentRadical_integral_points_covolume` (dom 219), Levi bound `GlobalTheory.T.levi_factor_integral_mod_integral_points_le` (dom 162), class decomposition `GlobalTheory.FlagUnfold.unfoldBound`, adapted bases `GlobalTheory.T.exists_adaptedBasis_saturatedIsotropicFlag`. Statements read (IwasawaFormula, RadicalCovolume, levi statement); proofs not read.
(iii) Near-set counting: `GlobalTheory.NearLower.nearSet_eq` (N(z) = {1} if least >= 1/2), `GlobalTheory.NearCount.near_count` (#N(z) <= Pi_j(tau; 1 + 12 delta/t)). Statements read; the explanatory sentence in the text is INFERRED and marked as such.
(iv) Deep-point cusp-form bound internals: `GlobalTheory.DeepCover.unipotent_orbit_cover`, `GlobalTheory.OmegaLeast.half_truncatedLeastLatticeSize_le_unipotentNeighbourhood`, `GlobalTheory.SobolevBound.sobolev_bound`, `GlobalTheory.T.discreteSeries_stepBound_of_countingHypotheses`, `GlobalTheory.DeepStep.step_bound`. Statements used as read from `deep_bound_family`; descriptions in the text are in outline (INFERRED where not literally the statements).
(v) Volume step internals: `GlobalTheory.StabUnfold.unfold_sib` (real-place Gaussian integral over G_v/G'_v, measure comparison), `GlobalTheory.T.exists_unit_vector_orthogonal_instance_rank_three`, `GlobalTheory.T.continuousDensity_selfDualLatticeIndicator_at_unit`, `GlobalTheory.T.archimedean_density_product_testFunction_at_sign`.
(vi) Class number of definite rank-2 unimodular hermitian lattices: `GlobalTheory.T.rank_two_definite_unimodular_hermitian_class_bound` (dom 149).
(vii) Lattice-point counts: `GlobalTheory.KernelConv.kernelA` (CountRat), `GlobalTheory.AutBall.autBallCount`.

## Notes
- Tracing queue of the blueprint: `isotropicFlagProbabilityBound_of_volumeRatio` (L8), `volumeStep_of_siegelWeil` (L6), `rank_two_definite_unimodular_hermitian_class_bound` (L7, Ledger (vi)), `nearModerate` (L10), `deepPoint_bound_cuspidalIsometricIntertwinerFamily` (L12), `gauge_measure_quotient_unitaryJ_vector_stabiliser` (inside L6 via the stabiliser unfolding; not opened).
- Lemma list proposed for the editors: L1-L13 as in the table above.
- Harness: build OK, 0 undefined control sequences, 12 undefined references (all to other units), 0 overfull boxes > 10pt.

Page count reported by the harness: 21.

## REVIEW RESPONSES (referee of chunk P8_S6_c, 2026-11-23; review file `E:/Riemann Hypothesis/paper/tex/reviews/P8_S6_c.review.md`)
- M1 (unramified CM condition missing from (D1)): FIXED. (D1) now states the CM datum in full (Lean `Formalism.BasicNotions.CMData`: `totReal`, `deg2`, `fixed`, `cmUnram = IsCMUnram E`), including unramifiedness at every finite prime; STATEMENT-READ.
- M2 (L12(a) hypothesis differs from `deepPoint_bound_cuspidalIsometricIntertwinerFamily`, which assumes `IsReps`): FIXED. "Representative system" defined in the statement of L12 from `GlobalTheory.Deep.IsReps` (continuous representatives for all u in V_P, right K_f(g)-invariant, Lie derivative = representative of dAct E u); (a) restated with it and without the superfluous intertwining hypothesis; (b),(c) now quote the existence theorem (F1) `GlobalTheory.T.exists_continuousRowRepresentatives_lowestKType` (STATEMENT-READ; proof `GlobalTheory.SmoothRepsType.repsExist` in Ledger (viii)).
- M3 (real arguments behind kind-(c) pointers in L12(b),(c)): FIXED. Facts (F2) evaluation bound and (F3) cuspidality and level are now stated with their method in the proof of L12 and filed as Ledger (viii) with entry points `StepAverage.exists_smooth_average_of_isKTypeOf`, `SmoothGrowth.convolutionSmoothL2`, `Dec.CuspAllKType.cusp_all`, `RowCuspKType.row_isCuspFn`, `T.realUnipotent_integral_discreteSeries_vanish`, `T.cuspidal_of_convolution_fixed_moderate_growth` (all STATEMENT-READ; `cusp_all` and `row_isCuspFn` PROOF-READ by the referee). Items 71 and 73 of the DELEGATED list are no longer routine pointers: they now point to the statements (F3), (F2) whose proofs are Ledger (viii).
- M4 (wrong pointers in L7(a): `FlagMeas.SameKindIsometric`, `FlagMeas.VolumeInvariant` are Prop definitions): FIXED. Replaced by `GlobalTheory.FlagMeas.sameKindIsometric` (theorem; Hasse principle and Landherr, A.4.3, for unramified E/F) and `GlobalTheory.VolInvariant.volumeInvariant` (theorem; PROOF-READ by the referee: isometry `exists_isometry`, genus step `T.exists_finiteAdelicPoint_lattice_eq_selfDual`, comparison `T.gaugeVolume_eq_of_semilinear_isometry_genus`); the genus step is now written in the text.
- m1 ((SW) not in the Lean form): FIXED. (SW) now says: Phi_inf continuous, rapidly decreasing, smooth and compactly supported (`IsSmoothCc` includes `HasCompactSupport`); Phi_u Schwartz-Bruhat forming a pure tensor, almost all indicators of integral points (`IsPureFin`); for every Haar measure, fundamental domain, non-trivial character of A_F/F (`IsCharAF`) and self-dual measures; existence of a Haar measure and a fundamental domain (`AllSome` = exists and for all); STATEMENT-READ.
- m2 (finite-dimensionality not in the first root's statement): FIXED. Recorded in the proof of (a): finiteness comes from `CountingTheorem` (its first conjunct `FiniteDimensional`), the first root states only the inequality (Dcount = `Module.finrank`, 0 if infinite-dimensional). The printed theorem is therefore a (proved) strengthening of the first root.
- m3 (L2: undefined p,q; q_v = 0): FIXED. q_v defined from eps_v (Lean `rkR`), convention t/sqrt0 := 0 (bound read as 1) stated.
- m4 (L4, q = 0): FIXED. One sentence: the decay hypothesis then reads |<w,pi(g)w>| <= 1.
- m5 (L5): FIXED. (a) "an integer g_0" (Lean `NearUnip` has no primality); (b) L2 applied with h = 0 as in `definite_count_of_finite` (`LocDec B 0`, `HBig B 32 0`); case mu(F) = infinity handled (forces e(1) = 0); convention 0*infinity = 0 and vol(F) in [0,infinity] stated in the opening paragraph and (D2).
- m6 (L3 off-by-one): FIXED. V_l = sum_{i <= l < i'} |Y_{i'i}|^2 (matches `minor_bound`), weight sum sum_{l=i}^{i'-1}(lambda_l - lambda_{l+1} + 1); Cauchy-Binet index set renamed (it clashed with the matrix J); rank <= 2q_0 justification added.
- m7 (L7(b) "0 < vol(F) < infinity"): FIXED. One sentence with pointer `T.unitary_adelic_quotient_volume_pos_lt_top` (STATEMENT-READ: VolumeStep, signature with p >= 2 => 0 < mu(F) < infinity).
- m8 (L10 hedge, threshold, t <= 1/2): FIXED. Hedge replaced by "Heuristically (... not a proof; the proofs are the Ledger entry)"; n_1(C_g) >= e^15 stated (Lean `max n1 (3^15)`); estimate rewritten as (1+12delta/t)t = t+12delta <= e^{12delta}, t < 1, product <= e^{0.24} <= 2 (as in `layerProd_count_mul_density_le_two`).
- m9 (L12, n^19 <= b^2): FIXED. Justified from the gap and |lambda| <= b^2, pointer `Dec.countHyp_numerics` (its conjunct `1 <= q -> ... n^19 <= b^2`).
- m10 (L13, case q = 0 radicality): FIXED. Sentence with pointer `SplitRadical.isRadical_span_of_ncard_primesOver`.
- m11 (L6 statement wording): FIXED. Signature attached to the datum J'; field isomorphism iota with A*JA = iota(J') (Lean `J'.map e`); identity in [0,infinity], for all Haar measures and gauges.
- m12 (letters, Lean names): FIXED in part. d -> sans-serif d everywhere (distance, d_v, d_op); L3 indices a,b -> i,i'; L4 x -> (y_1,y_2); L12 m -> varsigma_0; L6 lambda_v (frequencies) -> varpi_v, q_u -> N_u, m_u -> sans-serif c_u, m(E,n) -> fraktur m(E,n), local test functions varphi_v (clashing with the embeddings) -> Phi_v; opening paragraph corrected ("every logarithm is taken of a positive number"; the bound letters k, t, u, r, j, s that remain are declared as bound variables). Remark res:P8.S6.R11.forms: Lean identifiers moved to a Lean line, "The Lean statement" -> "The statement ... in the formalization". NOT DONE: renaming the bound letters k, t, u, r, j, s (declared instead).

### Amendments to the DELEGATED list (pointers added or changed by the referee)
- GlobalTheory.FlagMeas.sameKindIsometric; SR (body skimmed: unramified bridge, then Hasse/Landherr); classical A.4.3. Replaces item 32.
- GlobalTheory.VolInvariant.volumeInvariant; PR; isometry + one-genus correction + gauge comparison, written in the text. Replaces item 33.
- GlobalTheory.T.exists_continuousRowRepresentatives_lowestKType; SR; statement (F1), proof in Ledger (viii) (not a routine pointer).
- GlobalTheory.IntertwinerFrame.exists_orthonormal_frame_of_le; SR (11 lines); Schur + Gram-Schmidt.
- GlobalTheory.T.unitary_adelic_quotient_volume_pos_lt_top (now also used in L7(b)); SR; finiteness from the bound, positivity from the countable cover.
- Items 71 (idempotent_intertwiner_images_cuspidal_of_level) and 73 (exists_contRep_bound_of_isKTypeOf): reclassified; they point to (F3), (F2), whose proofs are Ledger (viii).

Harness after repair (`--name P8_S6_c`): OK, 23 pages, 0 undefined control sequences, 13 undefined references (all to other sections), 0 overfull boxes.


## CLOSURE (closing editor, job P8_S6_b+3, 2026-11-30)

Ledger remark `res:P8.S6.R11.ledger`: kept (one remark), rewritten to contain only what remains: items (i), (ii), (iv) steps (1)-(3), (v), (vi), (viii) facts (F1), (F2). Items (iii), (vii) removed; (iv) step (4) and (viii) (F3) proved in the text.

1. (vii) Lattice-point counts, kind (4). New Lemma `res:P8.S6.R11.L14` (rational points in a box) with full proof: separation of distinct elements by the size form of the slope inequality \cref{res:P3.S1.R10j}(b) and self-duality \cref{res:P3.S1.R10l}; packing of disjoint products of balls; the distance d. L2(b) now proves the kernel bound by the shell sum (written out), continuity by locally uniform convergence, invariance and symmetry; L11(a) cites L14. Lean: `GlobalTheory.RationalCount.count_le` PROOF-READ; `GlobalTheory.RationalCount.separated` PROOF-READ; `GlobalTheory.packing_geometric_mean_separated` STATEMENT-READ (the packing argument in the text is the standard one; body not read line by line); `Formalism.HN.sizeIneq`, `Formalism.HN.SizeIneq` STATEMENT-READ (= P3.S1.R10j(b)); `GlobalTheory.T.orthogonal_canonicalFiltration_steps_autPoint` STATEMENT-READ; `GlobalTheory.AutBall.autBallCount` PROOF-READ; `GlobalTheory.KernelConv.kernelA` PROOF-READ; `GlobalTheory.Dec.KernelA` read; `GlobalTheory.Dec.kernel_abs_bound` PROOF-READ; `GlobalTheory.T.continuous_automorphicKernel_discreteSeriesTest` STATEMENT-READ (the locally-uniform-convergence sentence is the standard argument; INFERRED as to the route of its proof); `GlobalTheory.T.count_rational_elements_bounded_distance` STATEMENT-READ.
2. (iii) The two counting facts for near elements, kind (4). New Lemma `res:P8.S6.R11.L15` (near elements at a point) with a structured proof in six steps (lowering by the slope inequality; (a); the self-dual flag; shape of near elements; counting by levels with the isometry condition; one block by packing in subspaces; bookkeeping of the blocks against Pi_j). L10 cites L15. Lean: `GlobalTheory.NearLower.nearSet_eq` PROOF-READ; `GlobalTheory.NearLower.lowers` PROOF-READ; `GlobalTheory.NearLower.map_le_of_sizes` STATEMENT-READ; `GlobalTheory.T.canonicalLatticeFiltration_size_properties` STATEMENT-READ; `GlobalTheory.NearCount.near_count` PROOF-READ; `GlobalTheory.NearCount.core_count` PROOF-READ; `GlobalTheory.NearCount.block_count` PROOF-READ; `GlobalTheory.NearCount.mem_lowSet` STATEMENT-READ; `GlobalTheory.NearCount.exists_chain` STATEMENT-READ (through its use in near_count); `GlobalTheory.NearCount.lowSet`, `dimB` read; `GlobalTheory.lowering_difference_of_isometries` STATEMENT-READ; `GlobalTheory.finite_and_ncard_le_prod_of_levels` STATEMENT-READ; `GlobalTheory.packing_geometric_mean_subspaces` STATEMENT-READ. INFERRED: the description of the block beta_w as "composed with the form" (from `blk` = projection o sg o op o projection in block_count).
3. (iv) step (4) (mean value from cuspidality), kind (4): written in L12(a) (i) path variation, (ii) mean zero, (iii) triangle inequality; the iteration is now pointed to `GlobalTheory.DeepFamilyGap.iterate`. Lean: `GlobalTheory.DeepStep.step_bound` PROOF-READ; `GlobalTheory.T.representativeValuesVector_variation_unipotentOrbit` STATEMENT-READ; `GlobalTheory.PathVar.path_variation` PROOF-READ; `GlobalTheory.Deep.omega` read; `GlobalTheory.MeanZero.norm_le_of_cusp` STATEMENT-READ; `GlobalTheory.DeepFamilyGap.iterate` STATEMENT-READ. Correction made while reading: step (1) chose "the first step W of the canonical flag"; the Lean (`GlobalTheory.DeepCover.unipotent_orbit_cover`, PROOF-READ) chooses the step S_{b+1} at which two consecutive sizes have ratio <= (2 varsigma)^{1/q} (`GlobalTheory.exists_consecutive_ratio_le_rpow`); text corrected, and Omega now described as in `GlobalTheory.Deep.omega`.
4. (iv) steps (1)-(3), kind (5) STILL OPEN: `GlobalTheory.DeepCover.unipotent_orbit_cover` (11; rests on `GlobalTheory.T.small_fundamental_set_real_unipotent`), `GlobalTheory.SobolevBound.sobolev_bound`, `GlobalTheory.T.discreteSeries_stepBound_of_countingHypotheses` (43).
5. (viii) (F3), kind (4) with a classical input (2): written in L12: vanishing of unipotent integrals of the lowest-K-type coefficients (\cref{res:A.6.1}(f)(ii)); constant terms of R(phi_e)-fixed vectors of moderate growth vanish by unfolding; closure under the irreducible pi_inf. Lean: `GlobalTheory.T.realUnipotent_integral_discreteSeries_vanish` STATEMENT-READ; `GlobalTheory.T.cuspidal_of_convolution_fixed_moderate_growth` STATEMENT-READ (the unfolding sentence is INFERRED from the statement and the definition of the kernel); `GlobalTheory.T.countedVectors_are_cuspForms_singleLowestKType` STATEMENT-READ; `GlobalTheory.Dec.CuspAllKType.cusp_all` PROOF-READ.
6. (viii) (F1), (F2), kind (5) STILL OPEN: `GlobalTheory.SmoothRepsType.repsExist` (21), `GlobalTheory.EvalBound.exists_contRep_bound_of_isKTypeOf`, `GlobalTheory.SmoothGrowth.convolutionSmoothL2` (44).
7. (i) compression formula, kind (5) STILL OPEN: `GlobalTheory.Jet.FormGapFree.formulaGap` (141).
8. (ii) one-class bound of L8, kind (5) STILL OPEN: Iwasawa formula (329), unipotent-radical covolume (219), Levi bound (162), `GlobalTheory.FlagUnfold.unfoldBound` (854; cone about 3100).
9. (v) internals of L6, kind (5) STILL OPEN: `GlobalTheory.StabUnfold.unfold_sib` (75), unit vector with self-dual complement (30), local densities, archimedean densities (25).
10. (vi) class number bound, kind (5) STILL OPEN: `GlobalTheory.T.rank_two_definite_unimodular_hermitian_class_bound` (149).

### DELEGATED TO THE FORMALIZATION (new pointers of this closure)
- `GlobalTheory.RationalCount.count_le`, `GlobalTheory.packing_geometric_mean_separated`; PROOF-READ / STATEMENT-READ; volume comparison of disjoint products of balls, written in the text.
- `GlobalTheory.RationalCount.separated`; PROOF-READ; application of P3.S1.R10j(b), written in the text.
- `GlobalTheory.T.count_rational_elements_bounded_distance` (Lean line only); STATEMENT-READ.
- `GlobalTheory.AutBall.autBallCount`; PROOF-READ; d_op <= d and inclusion of sets.
- `GlobalTheory.Dec.kernel_abs_bound`; PROOF-READ; shell summation, written in the text.
- `GlobalTheory.T.continuous_automorphicKernel_discreteSeriesTest`; STATEMENT-READ; locally uniform convergence (Weierstrass test).
- `GlobalTheory.KernelConv.kernelA`; PROOF-READ; invariance and symmetry by reindexing.
- `GlobalTheory.T.canonicalLatticeFiltration_size_properties`, `GlobalTheory.T.orthogonal_canonicalFiltration_steps_autPoint`; STATEMENT-READ; Harder--Narasimhan properties of the canonical filtration and duality.
- `GlobalTheory.NearLower.map_le_of_sizes`, `GlobalTheory.NearLower.lowers`, `GlobalTheory.NearLower.nearSet_eq`, `GlobalTheory.NearCount.exists_chain`, `GlobalTheory.NearCount.mem_lowSet`, `GlobalTheory.lowering_difference_of_isometries`, `GlobalTheory.finite_and_ncard_le_prod_of_levels`, `GlobalTheory.NearCount.core_count`, `GlobalTheory.NearCount.block_count`, `GlobalTheory.packing_geometric_mean_subspaces`, `GlobalTheory.NearCount.near_count`; the steps of L15, each written in the text; pointers locate them.
- `GlobalTheory.T.representativeValuesVector_variation_unipotentOrbit`, `GlobalTheory.MeanZero.norm_le_of_cusp`, `GlobalTheory.DeepStep.step_bound`, `GlobalTheory.DeepFamilyGap.iterate`; the steps of L12(a)(4), written in the text.
- `GlobalTheory.T.realUnipotent_integral_discreteSeries_vanish` (classical, A.6.1(f)(ii)); `GlobalTheory.T.cuspidal_of_convolution_fixed_moderate_growth`, `GlobalTheory.T.countedVectors_are_cuspForms_singleLowestKType`, `GlobalTheory.Dec.CuspAllKType.cusp_all`; the steps of (F3), written in the text.

### Editors' items
- "Lemma list proposed for the editors: L1-L13": blueprint-only; dismissed (new lemmas L14, L15 continue the numbering).

Harness after closure (`--name P8_S6_c_close`): OK, 27 pages, 0 undefined control sequences, 0 overfull boxes > 10pt.


## CLOSURE (PASS 2, job P8_S6_b+1)

Ledger remark `res:P8.S6.R11.ledger`: RESOLVED AND REMOVED (`ledger_remarks_after = 0`). All six remaining items `(i)`, `(ii)`, `(iv)` (1)-(3), `(v)`, `(vi)`, `(viii)` (F1)-(F2) have been verified from Lean (`sig`/`src`), proved as 8 numbered lemmas (`res:P8.S6.R11.L16` through `res:P8.S6.R11.L23`) placed before the results that use them, and the consuming proofs (`L3`, `L6`, `L7`, `L8`, `L12`) updated.

1. Item `(i)` (compression formula of `L3`), kind (4): New Lemma `res:P8.S6.R11.L16` (Compression formula for the lowest $K$-type). Proved following `GlobalTheory.Jet.FormGapFree.formulaGap` (cone 141 declarations): gap separation $g_0 > 2\mathsf n$ (`exists_gap`), multiplicity-one and strict minimality (`isKTypeOf_lowKSub`), derived Lie-algebra action domain (`exists_isDer_lowKSub`) and real-analyticity (`lowK_analytic`), $K$-average operator $\Psi(g)$ and difference operator $D(g)$ with $D(1)=0$ and bi-equivariance (`diffOp_equiv`), Cartan $E_{ab}$-vanishing on the Schmid subspace $V^-$ (`psi_near_one`, `eab_integral_eq_zero`, `mul_vminus_eq_zero`), Taylor jet vanishing (`germ_jet_zero`), and identity on one-parameter subgroups (`vanish_of_zero_jet`). `L3` proof updated to cite `\cref{res:P8.S6.R11.L16}`.

2. Item `(v)` (internals of `L6`), kind (4): New Lemma `res:P8.S6.R11.L17` (Orthogonal complement, stabiliser unfolding, and local Gaussian densities). Part (i): Hasse/Landherr (`res:A.4.3`) + rank $\ge 3$ unit vector with self-dual orthogonal complement (`exists_isPerpInst`, `exists_unit_vector_orthogonal_instance_rank_three`) + adelic/real/rational stabiliser embeddings (`exists_finiteAdelic_orthogonal_stabilizer_embedding`, `mem_congruence_level_iff_orthEmbedding`, `isOrthComplementOfUnitVector_at_real_place`, `image_rationalOrthComplementUnitary_eq_rationalStabilizer`). Part (ii): Witt unfolding (`latticeGaussianSumOfLength_eq_tsum_stabilizer_cosets`, `lintegral_tsum_cosets_fundamentalDomain_eq_covol`), cutoff disintegration (`stabilizer_transitive_adelic_unit_length_vectors`, `exists_massOne_cutoff_doubleCoset_integral`, `leftQuotientCovolume_withDensity_unfold_subgroup`), and real-place Gaussian quotient Jacobian against Riemannian gauges (`StabUnfold.unfold_sib`, `StabUnfold.gaugeUnfold`). Part (iii): finite-place Hensel/residue-field density (`continuousDensity_selfDualLatticeIndicator_at_unit`) and archimedean frequency/metric scaling (`archimedean_density_product_testFunction_at_sign`). `L6` Steps 2 and 4 updated to cite `\cref{res:P8.S6.R11.L17}`.

3. Item `(vi)` (class number bound $h_2(E)$ of `L7` (b)), kind (4): New Lemma `res:P8.S6.R11.L18` (Class number of definite binary unimodular hermitian lattices). Proved following `GlobalTheory.T.rank_two_definite_unimodular_hermitian_class_bound` and `GlobalTheory.RankTwoCount.rankTwoClasses` (dom 149): $\rd_E \ge 3/2$ (`rootDiscr_ge_three_halves_of_isTotallyComplex`), Minkowski short vector (`exists_short_vector_unimodular_hermitian_lattice_rank_two`), splitting as unimodular gluing of two rank-1 lines (`definiteUnimodularPlane_split_along_vector`, `defClassNum_le_card`), ideal bound (`ncard_realGenerated_ideals_le`), rank-1 class count (`card_rankOne_hermitian_lattice_classes_le`, `classNumber_le_minkowski_count`), gluing count (`card_unimodular_gluings_two_lines_le`), and product bound (`card_glueData_le`). `L7` (b) updated to cite `\cref{res:P8.S6.R11.L18}`.

4. Item `(ii)` (flag-stratum unfolding bound of `L8`, cone ~3100 declarations), kind (4) decomposed as a 3-lemma intermediate chain:
   - New Lemma `res:P8.S6.R11.L19` (Iwasawa integration, unipotent covolume, and Levi bound): (i) Iwasawa formula and constant at a real place (`iwasawa_decomposition_unitary_isotropicFlag`, `iwasawa_integration_formula_up_to_constant`, `IwasawaShape.iwasawa_shape`, `iwasawa_lieAlgebras_relative_position`, `iwasawaGauge_definite_and_unitBody_volume`, `iwasawa_integration_formula_constant`, `IwConst.iwasawa_constant`, `FlagMeas.iwasawaFormula`); (ii) unipotent radical covolume via lowering filtration, adapted skew-orthonormal basis, biorthogonal rational frame, and trace-one lift (`exists_selfDual_flag_of_saturated_isotropic_flag`, `exists_skew_orthonormal_basis_adapted_filtration`, `exists_biorthogonal_frame_of_saturated_flag`, `TraceOnto.exists_trace_one`, `exists_unitary_leading_term_of_skew_layer`, `RadCov.radicalCovolume`, `unipotentRadical_integral_points_covolume`); (iii) Levi factor covolume bound via slab decomposition and determinant Jacobian (`FlagBase.LeviInt.covol_leviGroup_le`, `levi_factor_integral_mod_integral_points_le`).
   - New Lemma `res:P8.S6.R11.L20` (Adapted bases and the one-class flag measure bound): (i) existence, base-change, and $G(F)$-conjugation of adapted bases (`exists_adaptedBasis_saturatedIsotropicFlag`, `exists_adapted_basis_change_models`, `FlagConj.exists_unitary_adapted`, `flags_conjugate_of_same_adapted_models`); (ii) product Iwasawa integration, size invariance, and Fubini assembly (`iwasawaNMKIntegration_pi_product`, `gradedPieceSizes_unipotent_levi_compact_move`, `flagLayerProductMeasure_mul_prod_local`, `FlagBase.OneClass.bound`, `flagClass_measure_bound_lattice_stabiliser`).
   - New Lemma `res:P8.S6.R11.L21` (Unfolding over flag classes): saturated flag (`FlagSat.exists_isSatFlag`), countability (`countable_lattices`, `countable_dc`), slice unfolding (`covol_prod_le_tsum_slices`), slab sum (`tsum_pi_prod_le`), and double-coset sum (`sum_latGroup_le`, `FlagUnfold.unfoldBound`, `isotropicFlag_unfolding_bound`).
   - `L8` proof updated to cite `\cref{res:P8.S6.R11.L21}` (and `L19`, `L20`).

5. Item `(iv)` steps (1)-(3) of `L12` (a), kind (4): New Lemma `res:P8.S6.R11.L22` (Unipotent cover, Sobolev bound, and step bound): (i) pigeonhole step ratio (`exists_consecutive_ratio_le_rpow`, `DeepCover.isIsot_span`, `smallSizeCanonicalFlag_pieces_properties`), small unipotent fundamental set (`small_fundamental_set_real_unipotent`), and cover (`unipotent_orbit_cover`); (ii) iterated one-parameter Sobolev inequality (`sobolev_iterated_one_parameter_subgroups`, `SobolevBound.le_beP`, `SobolevBound.sobolev_bound`); (iii) Casimir multiplicity-one and eigenvalue bound (`Dec.stepBoundAt_of_countHyp`, `algebraic_step_bound`, `StepBoundOneRep.stepBound_of_eigen`, `discreteSeries_stepBound_of_countingHypotheses`). `L12` (a) updated to cite `\cref{res:P8.S6.R11.L22}` (i)-(iii).

6. Item `(viii)` (F1)-(F2) of `L12`, kind (4): New Lemma `res:P8.S6.R11.L23` (Representative systems and evaluation bound): (i) reproducing smooth test functions (`StepAverage.exists_smooth_average_of_isKTypeOf`, `SmoothRepsType.exists_level_bump`, `SmoothRepsType.conv_avg`), continuous representative (`ConvContRep.conv_isContRep`), Lie-derivative formula (`hasDerivAt_convolution_archimedeanUnitaryLieAlgebra`, `SmoothRepsType.repsExist`); (ii) convolution operator identity (`T.smooth_continuous_convolution_realPointsUnitary`, `rightConvolution_operator_ae_eq_integral_adelic`), Cauchy-Schwarz and lattice-point multiplicity bound (`local_L2_bound_height`, `SmoothGrowth.inv_tau_le`, `SmoothGrowth.convolutionSmoothL2`, `EvalBound.exists_contRep_bound_of_isKTypeOf`). `L12` proof updated to cite `\cref{res:P8.S6.R11.L23}` (i)-(ii).

### DELEGATED TO THE FORMALIZATION (new pointers of Pass 2)
- `GlobalTheory.Jet.FormGap.{exists_gap, diffOp_equiv, psi_near_one}`, `GlobalTheory.Jet.MultGap.isKTypeOf_lowKSub`, `GlobalTheory.DerEx.exists_isDer_lowKSub`, `GlobalTheory.Jet.Anal.lowK_analytic`, `GlobalTheory.Jet.Line.{smooth_comb, vanish_of_zero_jet}`, `GlobalTheory.Jet.SchmidIntegral.eab_integral_eq_zero`, `GlobalTheory.Jet.Schmid.mul_vminus_eq_zero`, `GlobalTheory.Jet.Germ.germ_jet_zero`, `GlobalTheory.Jet.FormGapFree.formulaGap`: STATEMENT-READ / PROOF-READ; intermediate steps of L16 (compression formula), each stated and proved/summarized in L16.
- `GlobalTheory.PerpInst.exists_isPerpInst`, `GlobalTheory.T.{exists_unit_vector_orthogonal_instance_rank_three, exists_finiteAdelic_orthogonal_stabilizer_embedding, mem_congruence_level_iff_orthEmbedding, isOrthComplementOfUnitVector_at_real_place, image_rationalOrthComplementUnitary_eq_rationalStabilizer, latticeGaussianSumOfLength_eq_tsum_stabilizer_cosets, lintegral_tsum_cosets_fundamentalDomain_eq_covol, stabilizer_transitive_adelic_unit_length_vectors, exists_massOne_cutoff_doubleCoset_integral, leftQuotientCovolume_withDensity_unfold_subgroup, continuousDensity_selfDualLatticeIndicator_at_unit, archimedean_density_product_testFunction_at_sign}`, `GlobalTheory.StabUnfold.{unfold_sib, gaugeUnfold}`: STATEMENT-READ / PROOF-READ; intermediate steps of L17 (orthogonal complement, Witt/measure unfolding, local Gaussian/finite densities).
- `GlobalTheory.T.{rootDiscr_ge_three_halves_of_isTotallyComplex, exists_short_vector_unimodular_hermitian_lattice_rank_two, definiteUnimodularPlane_split_along_vector, ncard_realGenerated_ideals_le, card_rankOne_hermitian_lattice_classes_le, card_unimodular_gluings_two_lines_le}`, `GlobalTheory.classNumber_le_minkowski_count`, `GlobalTheory.RankTwoCount.{defClassNum_le_card, card_glueData_le, rankTwoClasses}`: STATEMENT-READ / PROOF-READ; intermediate steps of L18 (Minkowski short vector, gluing reduction, elementary ideal/line/gluing counts).
- `GlobalTheory.T.{iwasawa_decomposition_unitary_isotropicFlag, iwasawa_integration_formula_up_to_constant, iwasawa_lieAlgebras_relative_position, iwasawaGauge_definite_and_unitBody_volume, iwasawa_integration_formula_constant, exists_selfDual_flag_of_saturated_isotropic_flag, exists_skew_orthonormal_basis_adapted_filtration, exists_biorthogonal_frame_of_saturated_flag, exists_unitary_leading_term_of_skew_layer, unipotentRadical_integral_points_covolume, levi_factor_integral_mod_integral_points_le}`, `GlobalTheory.IwasawaShape.iwasawa_shape`, `GlobalTheory.IwConst.iwasawa_constant`, `GlobalTheory.FlagMeas.iwasawaFormula`, `GlobalTheory.TraceOnto.exists_trace_one`, `GlobalTheory.RadCov.radicalCovolume`, `GlobalTheory.FlagBase.LeviInt.covol_leviGroup_le`: STATEMENT-READ / PROOF-READ; intermediate steps of L19 (Iwasawa Jacobian/constant, lowering filtration covolume, Levi slab integral).
- `GlobalTheory.T.{exists_adaptedBasis_saturatedIsotropicFlag, exists_adapted_basis_change_models, flags_conjugate_of_same_adapted_models, iwasawaNMKIntegration_pi_product, gradedPieceSizes_unipotent_levi_compact_move, flagLayerProductMeasure_mul_prod_local, flagClass_measure_bound_lattice_stabiliser}`, `GlobalTheory.FlagConj.exists_unitary_adapted`, `GlobalTheory.FlagBase.OneClass.bound`: STATEMENT-READ / PROOF-READ; intermediate steps of L20 (adapted bases, conjugation, product Iwasawa/Fubini assembly).
- `GlobalTheory.FlagSat.exists_isSatFlag`, `GlobalTheory.FlagUnfold.{countable_lattices, countable_dc, tsum_pi_prod_le, sum_latGroup_le, unfoldBound}`, `GlobalTheory.FlagMeas.covol_prod_le_tsum_slices`, `GlobalTheory.T.isotropicFlag_unfolding_bound`: STATEMENT-READ / PROOF-READ; intermediate steps of L21 (countability, slice covolume unfolding, lattice and double-coset sums).
- `GlobalTheory.exists_consecutive_ratio_le_rpow`, `GlobalTheory.DeepCover.{isIsot_span, unipotent_orbit_cover}`, `GlobalTheory.T.{smallSizeCanonicalFlag_pieces_properties, small_fundamental_set_real_unipotent, discreteSeries_stepBound_of_countingHypotheses}`, `GlobalTheory.sobolev_iterated_one_parameter_subgroups`, `GlobalTheory.SobolevBound.{le_beP, sobolev_bound}`, `GlobalTheory.Dec.stepBoundAt_of_countHyp`, `GlobalTheory.algebraic_step_bound`, `GlobalTheory.StepBoundOneRep.stepBound_of_eigen`: STATEMENT-READ / PROOF-READ; intermediate steps of L22 (pigeonhole step choice, small unipotent cover, Sobolev cube estimate, Casimir step bound).
- `GlobalTheory.StepAverage.exists_smooth_average_of_isKTypeOf`, `GlobalTheory.SmoothRepsType.{exists_level_bump, conv_avg, repsExist}`, `GlobalTheory.ConvContRep.conv_isContRep`, `GlobalTheory.T.{hasDerivAt_convolution_archimedeanUnitaryLieAlgebra, smooth_continuous_convolution_realPointsUnitary, rightConvolution_operator_ae_eq_integral_adelic, local_L2_bound_height}`, `GlobalTheory.SmoothGrowth.{inv_tau_le, convolutionSmoothL2}`, `GlobalTheory.EvalBound.exists_contRep_bound_of_isKTypeOf`: STATEMENT-READ / PROOF-READ; intermediate steps of L23 (smooth averaging on lowest $K$-type, convolution continuity/differentiability, $L^2$-to-pointwise height bound via L14).

Harness after Pass 2 closure (`--name P8_S6_c_close`): OK, 34 pages (was 27 in Pass 1; +7 pages), 0 undefined control sequences, 0 multiply defined labels, 21 undefined references (all to other sections), 0 overfull boxes > 10pt.


## PASS 2 REFEREE (2026-12-01; report `E:/Riemann Hypothesis/paper/tex/reviews/closure/P8_S6_c.referee2.md`)

Audited all Pass 2 changed/added results (`res:P8.S6.R11.L16`–`L23`, `L3`, `L6`, `L7`, `L8`, `L12`) against Lean (`sig`/`src`). Repairs applied in `E:/Riemann Hypothesis/paper/tex/sections/P8_S6_c.tex`:
- `res:P8.S6.R11.L17` and `L6` Step 4: in (i), replaced `y_0\in L` and `A(\hat L')=\hat L\cap y_0^\perp` with the existential finite adelic shift $x_f\in G_f$ (`y_0\in\Lambda_{x_f}`, `y\in L'\iff A\iota(y)\in\Lambda_{x_f}`, `g\in K'_f\iff x_f^{-1}j_f(g)x_f\in K_f`) matching `GlobalTheory.PerpInst.exists_isPerpInst` and `GlobalTheory.T.mem_congruence_level_iff_orthEmbedding`; in (iii), added the missing self-duality hypothesis on $\mu_\infty,\nu_\infty$ for $\chi$ at $\infty$ (`archimedean_density_product_testFunction_at_sign`).
- `res:P8.S6.R11.L19`: clarified `locSize` in (i) and defined `\tau(g,x_f)` (flag-quotient size vector, distinct from canonical-flag `\tau(z)`) in (ii).
- `res:P8.S6.R11.L22`, `L23`, and `L12` (a): added `\paragraph{Deep-point spaces, neighbourhoods, and representative systems.}` before `L22` to eliminate forward references to `L12`; fixed `6\beta^N` $\to$ `(6\beta)^N` in `L22` (ii) and `L12` (a)(2); added `\rho(z)\le\log 2` to `\bar\varsigma(y)\ge\varsigma(z)/2` in `L22` (i) with `\LeanRef{GlobalTheory.\allowbreak OmegaLeast.\allowbreak half\_truncatedLeastLatticeSize\_le\_unipotentNeighbourhood}`; added `\mathsf q\ge1` in `L22` (ii) (for `\mathsf n^{19}\le\mathsf b^2` in `sobolev_bound`); and fixed `L22` (iii) and `L12` (a)(3) to use `\beta_P = \sqrt{\mathsf n}\,\mathsf b^2+\frac32\mathsf n^{3/2}+3P` per real place $v$ (and `\sqrt{\mathsf f}` for general `E\in\Lie(G_\infty)`), matching `StepBoundAt`.

Harness after Pass 2 referee (`--name P8_S6_c_g`): OK, 35 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 0pt).
