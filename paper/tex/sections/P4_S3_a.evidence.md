# Evidence for P4_S3_a (units P4.S3.R01 to P4.S3.R11d, with helper lemmas P4.S3.R10.L1--L3)

Chunk 1 of 2 of Part IV, Section 3 ("Siegel--Weil formulas in the forms used").
Body file: `E:/Riemann Hypothesis/paper/tex/sections/P4_S3_a.tex`.
Units (in exact file order of `E:/Riemann Hypothesis/paper/blueprint/results_part4.jsonl`):
- `P4.S3.R01` (`res:P4.S3.R01`, `audit_C11#C11-R13`, `[Origin F | Mode prove | Ready C]`)
- `P4.S3.R01a` (`res:P4.S3.R01a`, `audit_C20#C20-R15`, `[Origin C | Mode cite | Ready A]`)
- `P4.S3.R01b` (`res:P4.S3.R01b`, `audit_C20#C20-R16`, `[Origin F | Mode prove | Ready A]`)
- `P4.S3.R01c` (`res:P4.S3.R01c`, `audit_C20#C20-R17`, `[Origin C | Mode cite | Ready A]`)
- `P4.S3.R10` (`res:P4.S3.R10`, `audit_C11#C11-R21`, `audit_C19#C19-R31`, `[Origin R | Mode reduce | Ready C | Split REQUIRED]`, preceded by helper lemmas `res:P4.S3.R10.L1`--`L3` and Remark `rem:P4.S3.R10.internal`)
- `P4.S3.R11` (`res:P4.S3.R11`, `audit_C11#C11-R22`, `audit_C19#C19-R29`, `[Origin C | Mode cite | Ready B]`)
- `P4.S3.R11a` (`res:P4.S3.R11a`, `audit_C6#C6-R01`, `[Origin F | Mode prove | Ready B]`)
- `P4.S3.R11b` (`res:P4.S3.R11b`, `audit_C6#C6-R05`, `[Origin F | Mode prove | Ready C]`)
- `P4.S3.R11c` (`res:P4.S3.R11c`, `audit_C6#C6-R06`, `[Origin F | Mode prove | Ready B]`)
- `P4.S3.R11d` (`res:P4.S3.R11d`, `audit_C6#C6-R30`, `[Origin F | Mode prove | Ready B]`)

All evidence classifications follow strict observed-source discipline: `PROOF-READ` = full Lean statement and proof body (or structure/definition body) read directly in this session; `STATEMENT-READ` = declaration signature/statement read via `rhq.py sig` or `*Statement.lean` wrapper only (deeper dominated proof body not read in full).

---

## Root Checks

1. **`P4.S3.R01` (`res:P4.S3.R01`)**: Primary doubling structure is `GlobalTheory.ThK.Dbl.IsDbl` (`Hypotheses2.lean:62-75`), together with `PositivityTheory.SiegelWeilFormula.sec` (`DefsPlus.lean:69-72`), `PositivityTheory.SiegelWeilFormula.thetaMean` (`DefsPlus.lean:73-77`, alongside `GlobalTheory.ThetaMean.thetaMean`), `PositivityTheory.SiegelWeilFormula.SD`, `SD.orb` (`AuxiliaryPrimeFunction.lean:34-56, 121-124`), `CoefData`, and `IsND`. Matches the unit (with two blueprint homonyms resolved; see Disagreements #2).
2. **`P4.S3.R01a` (`res:P4.S3.R01a`)**: Blueprint listed `lean_roots: []` (classical result). Lean formalizes the exact finite-field quadratic Gauss sum modulus identity in `GlobalTheory.QuadricCount.gauss_normSq` (`CardQuadricSubSqLe.lean:32-65`), `GlobalTheory.CompanionTheory.SW.QuadricCount.gauss_mul_conj` and `norm_gauss` (`FiniteFieldQuadraticFormPointCount.lean:45-83`), consumed by `GlobalTheory.T.finite_field_quadratic_form_point_count`.
3. **`P4.S3.R01b` (`res:P4.S3.R01b`)**: Theorem `GlobalTheory.CompanionTheory.SW.QuadricCount.quadric_count_even` (with `card_quadric_even` and character-sum identity `count_mul_card`, `FiniteFieldQuadraticFormPointCount.lean:84-165`) and wrapper `GlobalTheory.T.finite_field_quadratic_form_point_count`. Exact match, including the sharper intermediate factor $\frac{q-1}{q}q^M \le q^M$.
4. **`P4.S3.R01c` (`res:P4.S3.R01c`)**: Root `GlobalTheory.CompanionTheory.SW.LGPrim.density_primitive` (`LGPrim.core`) proves the primitive odd-place local density bound `|(D - 1)| <= q_v^{-(M-1)} + q_v^{-(2M-1)}`; sibling roots `local_quadratic_density_bound_nonzero` (`GBall.density_near_value`), `SC.sharp`, `coreSharp`, `dens_unit`, `LocGood.density_standard_lattice`, `lattice_unit`, `oneVecBinaryMass_of`, and `one_vec_bound` give the ball-measure, unit-value sharp Gauss-sum bound, Hermitian standard-lattice cofinite-places ($M \ge 3$), and binary ($M = 2$) unit-value bounds. All are stated and proved faithfully after repair.
5. **`P4.S3.R10` (`res:P4.S3.R10`, preceded by `res:P4.S3.R10.L1`--`L3` and `rem:P4.S3.R10.internal`)**: `PositivityTheory.SiegelWeilFormula.Fin.siegelWeilStd` proves `GlobalTheory.ThK.Dbl.SiegelWeilStd` (and `siegelWeilStd_k` proves `SiegelWeilStd_k` under weakened `GoodK`). In `res:P4.S3.R10.L1` (`[Origin R | Mode reduce]`), this is reduced cleanly to `\cref{res:A.5.6}` via `\cref{res:A.5.1}`, with `rem:P4.S3.R10.internal` recording the formalization's internal proof chain (`siegelWeilStd_mid`, `AbsThm`, `CTSplit`). Helper lemmas `L2` (`FrameConj`, `frameConj`) and `L3` (`theta_inj`, `dbl_inj`, `dbl_comm`, `polData_kfin`, `boxSec_of`, `boxSecX_of`, `isSec_of`) bridge to `SWAniso`/`SWAnisoX` (`siegelWeilAniso_of`, `sw_transl`) and `SWFull`/`SWFullX` (`swFull_of`, `mero_eq`, `contAt_of_sphere`, `IsEisCont.update`).
6. **`P4.S3.R11` (`res:P4.S3.R11`)**: First Lean root `UpperTheory.Lit.Sw47.weilUnitary` (`FockAnisoFree.lean:12-14`, dom `1779`) has statement matching `GlobalTheory.Published.WeilSiegelFormulaUnitary` (`WeilSiegelFormulaUnitary.lean:56-70`) and combines two clauses (`weilSiegelFormulaUnitary_of_two`): (a) `absoluteThetaIntegral_le_continuousSeminorm` (valid for $r=0$ or $n+r<m$), and (b)(i)--(ii) `integrable_thetaKernel_weilRange` (for $r=0$ or $n+r<m$) and `siegelFormula_theta_of_schwartz'` (for $2n<m$). Both clauses are stated and proved by reduction to `\cref{res:A.5.2}` and `\cref{res:A.5.4}` (`\cref{res:P4.S2.R02}` for Godement convergence).
7. **`P4.S3.R11a` (`res:P4.S3.R11a`)**: Matches `Params.lean` (`FactNEven`, `FactROdd`, `FactXm`, `FactYm`, `FactSigW`, `SignatureBaseMiddleEq`, `FactSShift`, `FactWG`, `FactSInt`, `sExp`, `sExp'`, `wG`) and `DataSpaces.lean` (`sigYD`) verbatim.
8. **`P4.S3.R11b` (`res:P4.S3.R11b`)**: Matches `factHCMono`, `TPar.block`, `TPar.Xpar`, `TPar.Dpar`, `TPar.Interlace`, `TPar.Centred`, `parA`, `parB`, `tparHC`, `goodPar_entAt`, `goodPar_parB`, `goodPar_parB_last`, `Dpar_eq`, `ParPair.centred_pair`, `DV.srcPar`, `DV.nuRow`, and `HcParameterEAddHalfShiftLeBSucc.lamRForced` verbatim (homonym `GlobalTheory.HSApp.Centred` excluded).
9. **`P4.S3.R11c` (`res:P4.S3.R11c`)**: Matches `attChr`, `chrStep`, `chrStep_eq_att`, `CharsOK`, `HasInfExp`, `ResEta`, `UnramEverywhere`, `ChainOnto.Com`/`Com.Is`, `ChainTw.Twist`/`Twist.Is`, `conjPrime_ne_of_mem`, `twist_places`, and `Formalism.BasicNotions.D7` (`rhoDet_eq_inv_muTilde_chiD_pow`).
10. **`P4.S3.R11d` (`res:P4.S3.R11d`)**: Unconditional existence is formalized in `GlobalTheory.nonempty_hFrame` (under split $g_0,g_1,p_{de},p'_{de}$, $p_{de}\equiv p'_{de}\equiv 1\pmod{15}$, integrality $e_j(\rho)\in\Z$, and root-of-unity parity `MUQ`), plus `trueDtPack`, `dtTied_true`, `chiD_mem_of`, `isTwist_one`, `isTwist_of_isDelta`, and `IsTwist.mul_twist`. Part~(b) states cleanly the unconditional twists $1,\delta,\delta'$ and the conditional form $\xi_{\mathfrak t}=\delta^{(w)}\psi_w$ given Part~XI's ray-class characters $\psi_w$.

---

## Lean Declarations Read

### Unit `P4.S3.R01` (`res:P4.S3.R01`)
- `GlobalTheory.ThK.Dbl.IsDbl` (`Development/WeilBound/ThetaLifts/LatticeBasics/Hypotheses2.lean:62-75`) — PROOF-READ (structure body).
- `GlobalTheory.SW.IsDbl` (`Development/AbelianVarietyTheory/Definitions/SpanningFamilies/IsSystem.lean:70-75`) — PROOF-READ (definition checked and rejected as homonym).
- `PositivityTheory.SiegelWeilFormula.SD`, `SD.orb` (`Development/WeilBound/CoreStatements/AutomorphicKernels/SiegelWeilFormula/AuxiliaryPrimeFunction.lean:34-56, 121-124`) — PROOF-READ (structure & definition body).
- `PositivityTheory.SiegelWeilFormula.CoefData`, `IsND`, `s0`, `sec` (`Development/WeilBound/CoreStatements/AutomorphicKernels/SiegelWeilFormula/DefsPlus.lean:27-83`) — PROOF-READ (definitions).
- `GlobalTheory.ThetaMean.thetaMean` (`Development/AbelianVarietyTheory/PublishedTheorems/TwistedTraceFormula/SiegelWeilAnisotropicUnitary.lean:19-22`) — PROOF-READ (definition).
- `GlobalTheory.ThK.Dbl.sec` (`ConstOfGood.lean:39-45`) — PROOF-READ (definition checked and rejected as homonym).
- `GlobalTheory.IndefiniteRowSideFullHecke.WeilTensorModels.Base.IsGood`, `Spc.IsHerm`, `Spc.IsSkew` (`Development/AbelianVarietyTheory/BlockTheory/DivisorBase/WeilTensorModels.lean:1-607`) — PROOF-READ (structures read).

### Unit `P4.S3.R01a` (`res:P4.S3.R01a`)
- `GlobalTheory.CompanionTheory.SW.QuadricCount.quadForm`, `quadForm_add`, `sum_char_dot`, `gauss_mul_conj`, `norm_gauss` (`CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/FiniteFieldQuadraticFormPointCount.lean:13-83`) — PROOF-READ.
- `GlobalTheory.QuadricCount.gauss_normSq` (`Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/CardQuadricSubSqLe.lean:32-65`) — PROOF-READ.

### Unit `P4.S3.R01b` (`res:P4.S3.R01b`)
- `GlobalTheory.CompanionTheory.SW.QuadricCount.count_mul_card`, `card_quadric_even`, `quadric_count_even` (`CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/FiniteFieldQuadraticFormPointCount.lean:84-165`) — PROOF-READ.
- `GlobalTheory.T.finite_field_quadratic_form_point_count` (`CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/FiniteFieldQuadraticFormPointCountStatement.lean:8-10`) — PROOF-READ.

### Unit `P4.S3.R01c` (`res:P4.S3.R01c`)
- `GlobalTheory.CompanionTheory.SW.LGPrim.core`, `density_primitive` (`CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/LocalQuadraticDensityNearOne.lean:143-304`) — PROOF-READ (`core` and `density_primitive` read in full; helper lemmas earlier in the file were not read).
- `GlobalTheory.CompanionTheory.SW.Hensel.measure_residue_class` (`CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/PrimitiveVectorQuadraticLevelMeasure.lean:252-326`) — PROOF-READ.
- `GlobalTheory.CompanionTheory.SW.GBall.density_near_value` (`CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/LocalQuadraticDensityBoundNonzero.lean:200-456`) — PROOF-READ (`bound_step` and `density_near_value`).
- `GlobalTheory.CompanionTheory.SW.LocGood.density_standard_lattice` (`CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/RankOneLocalDensityAlmostAll.lean:29-218`) — PROOF-READ (`local_mass` and `density_standard_lattice`).
- `GlobalTheory.CompanionTheory.SW.trace_form_coords` (`CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/EtaleAwayQuotientEqLocalization.lean:119-131`) — STATEMENT-READ.
- `PositivityTheory.PfSWUS.HMass.SC.sharp` (`Development/WeilBound/CoreStatements/AutomorphicKernels/UnitarySchrodingerModel/UnitarySchrodingerLemmas/LowRankSiegelDensities/SharpCount.lean:13-203`), `coreSharp`, `dens_unit`, `lattice_unit`, `oneVecBinaryMass_of`, `oneVecBinaryMass` (`OneVecBinaryMassOf.lean:12-309`; `MassTop.lean:5`), and `one_vec_bound` (`SiegelDensitiesLowAOf.lean:111-131, 201-535`) — PROOF-READ.
- Statement wrappers `GlobalTheory.T.local_quadratic_density_near_one`, `primitive_vector_quadratic_level_measure`, `standard_local_haar_properties`, `completion_is_local_ring`, `local_quadratic_density_bound_nonzero`, `rank_one_local_density_almost_all` — STATEMENT-READ.

### Unit `P4.S3.R10` (`res:P4.S3.R10`, `L1`--`L3`, `rem:P4.S3.R10.internal`)
- `GlobalTheory.ThK.Dbl.SiegelWeilStd` (`HypothesesS.lean:11-22`), `GlobalTheory.ThK.Dbl.SiegelWeilStd_k` (`BaseKnownTheoremsS.lean:13-23`), `UpperTheory.TP.W.GoodK` (`SplitStab.lean:18-25`), `GlobalTheory.Eis.EisValueAt` (`EisValueAtIffEisPoleLE.lean:46-47`) — PROOF-READ (definitions).
- `GlobalTheory.Published.SiegelWeilAnisotropicUnitary` (`SiegelWeilAnisotropicUnitary.lean:109-120`) — PROOF-READ (definition).
- `PositivityTheory.SiegelWeilFormula.Fin.siegelWeilStd` (`SiegelWeilStd.lean:8-9`), `siegelWeilStd_of_ct` (`SiegelWeilStdOfCt.lean`), `siegelWeilStd_of` (`SiegelWeilStdOf.lean`), `siegelWeilStd_mid` (`SiegelWeilStdMid.lean:16-21`), `siegelWeilStd_k` (`SiegelWeilFinFinal.lean:15`), `siegelWeilStd_mid` (`SiegelWeilFinMid.lean`), `Atop.siegelWeilStd_of` — PROOF-READ top assembly modules; deep dominated proof bodies `PositivityTheory.Rg.Sw.AbsThm`, `PositivityTheory.SiegelWeilFormula.CTSplit`, `lc_of`, `densEq`, `baseOne`, `coreLC_of` — STATEMENT-READ (only cited in non-Ledger explanatory remark `rem:P4.S3.R10.internal`, since `R10.L1` reduces to `\cref{res:A.5.6}`).
- `PositivityTheory.SiegelWeilFormula.thetaMean` (`DefsPlus.lean:73-77`) and `PositivityTheory.SiegelWeilFormula.Wk` (`AuxiliaryPrimeFunction.lean:15-33`) — PROOF-READ (definitions).
- `GlobalTheory.ThK.Dbl.FrameConj`, `frameConj` (`HypothesesE.lean:55-58`; `FrameConj.lean:166-291`, `237-362`), `Frame.exists_arch` (`FrameA.lean:97-151`), `FrameB.exists_loc`, `FrameB.exists_ad` (`FrameB.lean:77-164`) — PROOF-READ.
- `GlobalTheory.ThK.Dbl.Box.theta_inj`, `dbl_inj`, `dbl_comm`, `sw_transl`, `siegelWeilAniso_of` (`Development/WeilBound/ThetaLifts/LatticeBasics/SiegelWeilAnisoOf.lean:18-136`) — PROOF-READ.
- `GlobalTheory.ThK.Dbl.Box.isSec_of`, `polData_kfin`, `boxSec_of`, `boxSecX_of` (`Development/WeilBound/ThetaLifts/LatticeBasics/BoxSec.lean:19-69`) — PROOF-READ.
- `GlobalTheory.ThK.Dbl.SWAniso`, `SWAnisoX`, `SWFull`, `SWFullX`, `IsSec` (`Hypotheses2.lean:80-94`, `HypothesesX.lean:22-32`, `PairsStable.lean:51-59`, `BoxSecX.lean:36-46`) — PROOF-READ (definitions).
- `GlobalTheory.ThK.Dbl.mero_eq`, `contAt_of_sphere`, `IsEisCont.update`, `swFull_of` (`Development/WeilBound/ThetaLifts/LatticeBasics/SWFull.lean:13-112`) — PROOF-READ.
- `GlobalTheory.ThK.Dbl.swFullX_of` (`NormZeta.lean:16-23`), `PositivityTheory.ThKClose.swAnisoX_of` (`SwAnisoXOf.lean:7-9`) — PROOF-READ.

### Unit `P4.S3.R11` (`res:P4.S3.R11`)
- `UpperTheory.Lit.Sw47.weilUnitary` (`Development/AutomorphicArithmetic/ThetaCorrespondence/FockModels/FockAnisoFree.lean:12-14`) — PROOF-READ (wrapper body; dom `1779`).
- `GlobalTheory.Published.WeilSiegelFormulaUnitary`, `WeilThetaConvergence`, `WeilSiegelFormula` (`WeilSiegelFormulaUnitary.lean:56-70`, `WeilThetaConvergence.lean:18-22`, `WeilSiegelFormula.lean:18-29`) — PROOF-READ (definitions).
- `PositivityTheory.SiegelWeilFormulaUnitary.siegelFormula_theta_of_schwartz'`, `weilSiegelFormulaUnitary_of_two` (`Development/WeilBound/CoreStatements/TemperedRepresentationTheory/SiegelFormulaSchwartz/SiegelFormulaThetaOfSchwartz.lean:41-118`) — PROOF-READ.
- `GlobalTheory.MixModel.HypDec.mixS` (`WittDecompSymplInclIsotropicInclAnisotropic.lean:71-145`), `GlobalTheory.Core.Rk.SWLaw.dblDec`, `mixS_dblDec_zero` (`MixSDblDecZero.lean:33-85`), `GlobalTheory.Core.Rk.SW.sch` (`HeckeFormNSOfHeckeForm.lean:21-23`) — PROOF-READ.
- `GlobalTheory.AbsThetaSemi.absThetaInt_le_contSeminorm` (`AbsoluteThetaIntegralLeContinuousSeminorm.lean:94-131`) & `GlobalTheory.T.absoluteThetaIntegral_le_continuousSeminorm` (`Statement.lean:11-13`) — PROOF-READ.
- `GlobalTheory.WeilThetaInt.integrable_thetaKO` (`IntegrableThetaKernelWeilRange.lean:16-34`) & `GlobalTheory.T.integrable_thetaKernel_weilRange` (`Statement.lean:11-13`) — PROOF-READ.
- `PositivityTheory.PfWsf.Top.head_of_deg` (`HeadOfSiegel.lean:58-59`) and `GlobalTheory.CompanionTheory.WeilSiegel.Deg.siegelDeg` (`SiegelDeg.lean:17-25`, dom `1504`) — PROOF-READ top wrappers only; `GlobalTheory.T.siegel_weil_rank_coefficient`, `swFree_block`, `zero_block_coefficient_rank_increase` — STATEMENT-READ (only mentioned in the non-delegating internal-proof note of `R11`).

### Unit `P4.S3.R11a` (`res:P4.S3.R11a`)
- `Formalism.BasicNotions.sExp`, `sExp'`, `wG`, `FactNEven`, `FactROdd`, `FactXm`, `FactYm`, `FactSigW`, `SignatureBaseMiddleEq`, `FactSShift`, `FactWG`, `FactSInt`, `FactWmDef` (`Formalism/LocalRingCardinality/Params.lean:60-115`) — PROOF-READ (definitions).
- `Formalism.BasicNotions.sigYD`, `FactSigYD` (`Formalism/LocalRingCardinality/DataSpaces.lean:75-76, 164-165`) — PROOF-READ (definitions).

### Unit `P4.S3.R11b` (`res:P4.S3.R11b`)
- `Formalism.BasicNotions.factHCMono` (`Formalism/LocalRingCardinality/Params.lean:116-124`) — PROOF-READ.
- `Formalism.BasicNotions.TH.TPar.Interlace`, `block`, `Dpar`, `Xpar`, `Centred` (`Formalism/LocalRingCardinality/DataTheta.lean:529-555`) — PROOF-READ (definitions).
- `GlobalTheory.HSApp.Centred` (`NotSteepOnOfGermZero.lean:16-18`) — STATEMENT-READ (rejected as homonym).
- `Formalism.IndefR.Mult.parA`, `parB`, `tparHC` (`Formalism/LocalToGlobal/IndefiniteReal/ScalarOnPartsFull.lean:15-35`) — PROOF-READ (definitions).
- `Formalism.BasicNotions.DV.srcPar`, `nuRow`, `wSz` (`Formalism/LocalRingCardinality/DataDIVDefs.lean:59-73`) — PROOF-READ (definitions).
- `GlobalTheory.ChainModels.entAt_inj`, `goodPar_entAt`, `Dpar_eq`, `goodPar_parB`, `goodPar_parB_last` (`Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/GoodParParBLast.lean:55-174`) — PROOF-READ.
- `GlobalTheory.ForcedWeights.entry`, `dpar_eq`, `lamRForced` (`HcParameterEAddHalfShiftLeBSucc.lean:17-204`) — PROOF-READ.
- `GlobalTheory.LastStepParam.partition`, `mem_parB`, `lastStep_param` (`LastStepParametersPartitionExtendedByZeros.lean:12-295`), `GlobalTheory.ArchRec.ParChain.parChain` (`ThetaChainStepCentredBlockParameters.lean:81-90`) — PROOF-READ.
- `GlobalTheory.ArchRec.ParPair.centred_pair`, `parDef_eq` (`Development/AbelianVarietyTheory/Proofs/TwistedOperators/DefiniteSourcePairCentredBlockParameters.lean:220-281`) — PROOF-READ.

### Unit `P4.S3.R11c` (`res:P4.S3.R11c`)
- `Formalism.IndefR.Lift.attChr`, `chrStep`, `chrStep_eq_att`, `CharsOK` (`Formalism/LocalToGlobal/IndefiniteReal/OrthogonalComplementCharacterisation.lean:15-36, 364-367`) — PROOF-READ.
- `GlobalTheory.ChainTw.TwPlaces.conjPrime_ne_of_mem`, `GlobalTheory.ChainTw.twist_places` (`Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/ChainTwistPlacesSplitUnramifiedQuotients.lean:38-142`) — PROOF-READ.
- `GlobalTheory.ChainOnto.Com`, `Com.Is`, `GlobalTheory.ChainTw.Twist`, `Twist.Is`, `HasInfExp`, `ResEta`, `UnramEverywhere`, `Formalism.BasicNotions.D7` (`ChainParSucc.lean:19-45`, `IsLevMeas.lean:24-41`, `DefsReal.lean:78-100`, `RhoDetPrimeEqMuTildeMulChiPow.lean:76-335`) — PROOF-READ (definitions/structures).

### Unit `P4.S3.R11d` (`res:P4.S3.R11d`)
- `GlobalTheory.nonempty_hFrame` (`NonemptyHostHeckeCharacterFrame.lean:17-28`), `GlobalTheory.nonempty_piBar_and_omg` (`ExistsInjectiveCharacterOfIsCyclic.lean:44-53`), `GlobalTheory.Mem.Pre.nonempty_hframe` & `dtPack` (`ExistsHFrameDtPackPre.lean:18-35`) — PROOF-READ.
- `GlobalTheory.Mem.EtaT.etaT_exists` (`HostEtaTildeCharacterExists.lean:64-81`), `GlobalTheory.Mem.EtaTilde.exists_etaTilde` (`ExistsUnramifiedHeckeCharHalfExponentRestrictQua.lean:333-358`), `GlobalTheory.Mem.EtaExt.exists_unramified_resEta` (`ExistsUnramifiedResEta.lean:200-326`) — PROOF-READ.
- `GlobalTheory.ModelChar.exists_modelChar` (`ContinuousOfTameLoc.lean:120-170`), `UpperTheory.exists_unit_eq_rootOfUnity_mul_conj_phase_one` (`ExistsUnitEqRootOfUnityMulConjPhaseOne.lean:69-109`), `GlobalTheory.exists_unitary_char_of_open_subgroup_and_hom` (`ExistsUnitaryCharOfOpenSubgroupAndHom.lean:32-91`) — PROOF-READ.
- `GlobalTheory.Mem.Chr.IsEtaT.sq_chiPsi` (`IsUnitaryOfOrder.lean:411-429`), `GlobalTheory.Mem.ChiPsiExist.exists_chiPsi` (`ExistsUnramifiedCmTypeHeckeCharOnHost.lean:16-27`) — PROOF-READ.
- `GlobalTheory.Mem.MuZero.exists_unitary_mu_zero_characters_of_split_type_primes` (`ExistsUnitaryMuZeroCharactersOfSplitTypePrimesAl.lean:58-131`), `GlobalTheory.Mem.Chr.AntiExist.exists_hecke_trivOn` (`ExistsHeckeCharTrivOnRealSubfieldInfinityType.lean:180-267`), `UpperTheory.prod_residue_char_norm_one_unit_eq_one` (`ProdResidueCharNormOneUnitEqOne.lean:66-183`) — PROOF-READ.
- `GlobalTheory.Mem.DeltaZero.delta_exists` (`HostDeltaCharacterInertialOrderFifteenExists.lean:76-151`), `GlobalTheory.Mem.Chr.trueDtPack` (`TrueDtPackRelDet.lean:15-29`), `GlobalTheory.Mem.Col2.TC.dtTied_true` (`DtTiedTrue.lean:6-16`), `GlobalTheory.Mem.ChiDVal.chiD_mem_of` & `chiD_values_and_cc_top` (`ChiDValuesAndCcTop.lean:100-123`) — PROOF-READ.
- `GlobalTheory.Mem.Chr.isTwist_one` (`IsRationalUnitaryDeterminantMapRationalUnitaryTo.lean:340-342`), `GlobalTheory.Mem.Chr.IsTwist.mul_twist` & `isTwist_of_isDelta` (`IsTwistOfIsDelta.lean:14-34`), `CharHost.lean:1-90`, `CharTied.lean:1-140` — PROOF-READ.
- `GlobalTheory.T.quadraticChar_product_formula_CM_host` (`QuadraticCharProductFormulaCMHostStatement.lean:9-11`), `GlobalTheory.T.heckeChar_finiteOrder_of_trivial_at_infinity` (`HeckeCharFiniteOrderOfTrivialAtInfinityStatement.lean:9-11`, wrapping `FinOrder.finite_order_of_inf_eq_one`), `GlobalTheory.T.mu0Exists_of_splits_of_integral_of_MUQ`, `GlobalTheory.T.types_true_of_ray_class_alt` — STATEMENT-READ.

---

## Sketch vs Lean Disagreements (and Resolutions)

1. **Theorem environments for `classical` units (`P4.S3.R01a`, `P4.S3.R11`)**: `preamble.tex` has no `classical` environment; `P4.S3.R01a` uses `\begin{proposition}\Origin{C}` and `P4.S3.R11` uses `\begin{theorem}\Origin{C}` as required.
2. **Homonyms in `P4.S3.R01`**:
   - The blueprint listed `GlobalTheory.SW.IsDbl` (`IsSystem.lean:70-75`), which is an unrelated theta-factorisation predicate for spanning abelian varieties; the actual doubling datum used throughout Part~IV is `GlobalTheory.ThK.Dbl.IsDbl` (`Hypotheses2.lean:62-75`).
   - The blueprint listed unqualified `sec`; `GlobalTheory.ThK.Dbl.sec` (`ConstOfGood.lean:39-45`) is a 2-line idempotent matrix map, whereas the Siegel--Weil section is `PositivityTheory.SiegelWeilFormula.sec` (`DefsPlus.lean:69-72`), and `Orb` is `PositivityTheory.SiegelWeilFormula.SD.orb`.
   - Furthermore, `IsDbl.l` is not a literal pointwise "evaluation at $0$" on $\mathcal S(\A_F^\kappa)$ prior to taking the mixed model; it is an admissible linear functional invariant under $\rho_\psi(\{z\Delta_n^{\mathsf T}\})$ and $S$ obeying the diagonal-sum axiom $\sum_{y\in M_{m\times n}(E)} \ell(\rho_\psi(y,-y)\Phi)=\theta_{\mathrm{sum}}(\Phi)$ (identifying $\ell$ with mixed-model evaluation at $0$ via Stone--von Neumann).
3. **`P4.S3.R01c` scope**: The blueprint sketch covered only part~(a) (primitive vectors); Lean's sibling roots bundle (b) integral vectors on balls $B(s,\abs{s}_v)$ for $M\ge 3$ (`GBall.density_near_value`), and (c) sharp local unit-value bounds $\abs{D-1}\le q_v^{-M}+q_v^{-(2M-1)}\le 2q_v^{-M}$ (`SC.sharp`, `coreSharp`, `dens_unit`) transferring to global cofinite-places coordinate-lattice bounds for Hermitian forms (`LocGood.density_standard_lattice` for $M\ge 3$, and `lattice_unit` / `oneVecBinaryMass_of` / `one_vec_bound` for $M\ge 2$). All three are stated and proved faithfully after repair.
4. **`P4.S3.R10` splitting and weakened `GoodK`**: As required by `Split REQUIRED`, `P4.S3.R10` is preceded by `P4.S3.R10.L1` (`SiegelWeilStd` and `SiegelWeilStd_k`, noting `GoodK` relaxes $E/\Q$ Galois to $E$ containing $\sqrt{-d}$ while requiring $2\notin\fp_v$, $q_v>3$, and $\psi$ unramified at inert places and $P$), `P4.S3.R10.L2` (`FrameConj`, note $K_0=p^{-1}Kp$), and `P4.S3.R10.L3` (`Box` injectivity/commutation and `PolData` $K$-finiteness/sections). Note also `R10`~(b) explicitly covers both orientations `(A,Y)` (`SWAniso`/`SWFull`) and `(X,W)` (`SWAnisoX`/`SWFullX`).
5. **`P4.S3.R11` two-part Lean signature**: `WeilSiegelFormulaUnitary` combines the continuous seminorm bound for `absThetaInt` when $\mathsf r=0$ or $n+\mathsf r<m$ (part~(a)) with both integrability of `thetaKO` when $\mathsf r=0$ or $n+\mathsf r<m$ and Weil's Siegel formula when $2n<m$ (part~(b)(i)--(ii)), which are written out cleanly rather than elided.
6. **`P4.S3.R11a` and `P4.S3.R11b`**:
   - Blueprint wrote $\rho_S$, whereas Lean (`Params.lean:69`) and earlier Part~III conventions use $r_S = \frac{m}{2}-1$. Blueprint also omitted $w^G_j = s^{\mathrm{div}}_j - \frac{j(t+1)}{2}$, included here (`Params.lean:75,103`).
   - Homonym in `P4.S3.R11b`: blueprint listed `GlobalTheory.HSApp.Centred` (`NotSteepOnOfGermZero.lean:16-18`, a germ-zero scheme predicate); the actual centredness definition is `Formalism.BasicNotions.TH.TPar.Centred` (`DataTheta.lean:550-555`).
   - `TPar.Dpar` (`DataTheta.lean:538-544`) alternates signs via `i.1 <= j ∨ Even (i.1 - j)` (converted to 1-based $i\le j+1$ or $2\mid (i-1-j)$) and shifts by $\eta(\rho)=-\frac12$ specifically at odd step index $j$. Also note Lean 0-based step/entry indexing ($i=j-1$) vs 1-based paper indexing ($j$), and `lastStep_param` compares $\mathbf P^B_{m-1}(\rho)$ and $\mathbf P^B_m(\rho)$ via an antitone partition $\nu$ extended by $t$ zeros.
7. **`P4.S3.R11d` explicit hypotheses and Part XI boundary**: `GlobalTheory.nonempty_hFrame` proves unconditional existence of $(\eta,\chi_\Psi,\mu_1,\dots,\mu_m,\delta,\delta')$ only under the explicit split-prime ($g_0,g_1,p_{de},p'_{de}$), $\equiv 1\pmod{15}$, integrality $e_j(\rho)\in\Z$, and root-of-unity parity `MUQ` assumptions; similarly `CharFrame.delAt` uses $\delta'$ at $\ell_w=p_{\mathrm{de}}$ and $\delta$ otherwise (`CharTied.lean:59,76`). The finite ray-class characters $\psi_w$ for non-trivial auxiliary twists belong to Part~XI (`types_true_of_ray_class_alt`), so `P4.S3.R11d`~(b) proves $1,\delta,\delta'$ unconditionally (with $p_{de}\notin S$ and $p'_{de}\notin S$) and states $\xi_{\mathfrak t}=\delta^{(w)}\psi_w$ cleanly conditional on $\psi_w$.

---

## Extra Dependencies Used (beyond each unit's `deps` in `results_part4.jsonl`)

All extra `\cref` pointers stay strictly earlier in order or in Appendix~A (with one explicit forward expository note in `R11b`~(b) matching the terminology of `res:P6.S3.R03`~(b)):
- `P4.S3.R01` (`deps: ["P4.S2.R01"]`): also cites `P4.S1.R01`, `P4.S1.R02`, `P4.S1.R03`, `P4.S1.R05`.
- `P4.S3.R01a` (`deps: ["A.4.3"]`): proof notes Lidl--Niederreiter, *Finite Fields*, Theorem~5.15 underlying `A.8.6`~(ii).
- `P4.S3.R10` (`deps` includes `P4.S1.R05`, `P4.S2.R06`, `P4.S3.R01`, `P4.S3.R01b`, `P4.S3.R01c`, `A.5.3`, `A.5.6`): `L1`--`L3` and `R10` also cite `P4.S1.R01`, `P4.S1.R02`, `P4.S1.R03`, `P4.S2.R01`, `A.5.1`.
- `P4.S3.R11` (`deps: ["P3.S1.R19", "P4.S1.R03", "P4.S1.R05", "A.5.2", "A.5.4"]`): also cites `P4.S1.R01`, `P3.S4.R01a`, `P3.S4.R02`, `P4.S2.R02`.
- `P4.S3.R11b` (`deps: ["P3.S4.R01", "P4.S3.R11a"]`): also cites `P3.S4.R01d` (for `(I4)` dominant weights) and includes a non-deductive terminology pointer to `P6.S3.R03`~(b) for the centred block-pair condition.
- `P4.S3.R11c` (`deps: ["P4.S3.R11a", "P4.S3.R11b"]`): also cites `P3.S4.R01e` (`(X1)`) and `P3.S4.R02` (point datum $D$).
- `P4.S3.R11d` (`deps: ["P1.S5.R09", "P4.S3.R11c"]`): also cites `P2.S5.R05` (host), `P4.S3.R11b`, `A.4.1`, `A.4.3`.

---

## STATEMENT PASS (`Ready C` units: `P4.S3.R01`, `P4.S3.R10`, `P4.S3.R11b`, plus `Ready B` unfoldings)

| Lean identifier | Unfolded mathematical meaning in `P4_S3_a.tex` |
|---|---|
| `GlobalTheory.ThK.Dbl.IsDbl` | Quadruple `(dd, omega, S, l)` with Darboux isomorphism `W_A -> A_F^kappa x A_F^kappa`, unitary Weil action `omega` of `U(Y + -Y)` with Siegel parabolic factor `\chi(\det t)|\det t|^{m/2}`, unitary left action `S` of `U(A)`, and `S`-/`rho_psi(z \Delta_n^T)`-invariant functional `l` with `\sum_y l(\rho_\psi(y,-y)\Phi) = \theta_sum(\Phi)` (`res:P4.S3.R01`~(a)). |
| `PositivityTheory.SiegelWeilFormula.sec`, `thetaMean` | Section `f_\Phi(x) = l(\omega(x)\Phi)` at `s_0=(m-n)/2` and normalised definite quotient average `I(\Phi)(x) = \mu(D)^{-1}\int_D \theta_sum(\omega(x)S(g)\Phi)\,d\mu(g)` (`res:P4.S3.R01`~(b)). |
| `SD`, `CoefData`, `IsND`, `SD.orb`, `fc` | Explicit mixed-model transform `T_\Phi(X)=l(\rho_\psi(X\beta_2^T)\Phi)`, Siegel unipotent domain `\mathcal G_N`, non-degenerate rational matrix `\det T \ne 0`, orbital quotient average over discrete rational matrices `{(X,X)_A=-2T}`, and unipotent Fourier coefficients (`res:P4.S3.R01`~(c)). |
| `SiegelWeilStd`, `SiegelWeilStd_k`, `GoodK`, `EisValueAt` | Meromorphic continuation of `E(x,s;f_\Phi)` from `Re s > t_0` to `C`, analytic at `s_0=(m-n)/2` with value `\kappa_{m,n} I(\Phi)(x)`, under either a good base datum or the relaxed `GoodK` datum (`res:P4.S3.R10.L1`). |
| `FrameConj`, `SWAniso`, `SWAnisoX`, `SWFull`, `SWFullX` | Conjugation `K_0 = p^{-1}Kp` to a standard frame (`res:P4.S3.R10.L2`), meromorphic continuation at `s_0` for `PolData` box tensors in both `(A,Y)` and `(X,W)` orientations, and jointly continuous locally-uniformly moderate-growth continuation `\hat E` on `U \times G_2(A_F)` (`res:P4.S3.R10`). |
| `WeilSiegelFormulaUnitary` | Continuous seminorm bound on `\int_{[U(B)]}\sum_\xi |\Phi\circ c_\varepsilon(h^{-1}\xi)|\,dh` for `r=0` or `n+r<m`, integrability of `thetaKO`, and absolute convergence + Siegel--Weil identity for `2n<m` (`res:P4.S3.R11`). |
| `TPar.block`, `Xpar`, `Dpar`, `Interlace`, `Centred`, `DV.nuRow`, `lastStep_param` | Blocks `B(c,\ell)`, stage parameter sets `HC^X_j` and `HC^Y_j` (with parity shift `\tau_{j,\eta}` and alternating tail signs `\epsilon_{j,i}`), strict interlacing, `\ge (t+3)/2` centred-block separation, centred block-pair transfer (including last-step partition `\nu`), and step jet-order / weight formulas (`res:P4.S3.R11b`). |
| `attChr`, `chrStep`, `CharsOK`, `ChainOnto.Com`, `ChainTw.Twist`, `D7` | Parity attachment rule `(\chi_{S,j},\chi_{T,j})`, unitary archimedean-exponent/restriction axioms for `(\eta,\mu_1,\dots,\mu_m)` (with inverse restriction `\chi_{j,P}^{-1}` on `P_g` and unramifiedness off `S_g`), twist subgroup/local characters `Twist`/`Twist.Is`, and quotient determinant characters on `\mathsf D_t` (`res:P4.S3.R11c`). |
| `HFrame`, `DtPack`, `DtTied`, `CharFrame.delAt`, `IsTwist` | Host Hecke character tuple `(\eta,\chi_\Psi,\mu_1,\dots,\mu_m,\delta,\delta')`, determinant quotient pack on `\mathsf D_t` with `\chi_D(\mathsf D_t)\subset \sigma_L(L)^\times`, and multiplicative twist admissibility (`p_{de},p'_{de}\notin S`) (`res:P4.S3.R11d`). |

No Lean identifier or census label remains in any printed theorem/lemma/definition statement or running mathematical prose.

---

## DELEGATED TO THE FORMALIZATION (69 unique routine declarations across 71 inline proof `\LeanRef` calls)

*(Excludes the 6 non-Ledger explanatory pointers in `rem:P4.S3.R10.internal` and the 3 informational parenthetical pointers in `res:P4.S3.R11`'s note on Lean's internal alternative proof: `WeilSiegelFormula`, `head_of_deg`, `siegelDeg`.)*

| Unit | Declaration | Status | Why routine |
|---|---|---|---|
| `P4.S3.R01c` | `GlobalTheory.T.primitive_vector_quadratic_level_measure` | `STATEMENT-READ` (wraps `Hensel.measure_residue_class`, `PROOF-READ`) | Hensel-lifting change of variables along an odd-valuation gradient coordinate gives Haar fibre measure $q_v^{-(2M-1)}\lambda(A)$ on a residue ball around a primitive vector |
| `P4.S3.R01c` | `GlobalTheory.T.standard_local_haar_properties` | `STATEMENT-READ` | Normalised local Haar measure properties ($\lambda(\fp_v)=q_v^{-1}$, uniformiser scaling, unit-scaling invariance, residue cardinality) |
| `P4.S3.R01c` | `GlobalTheory.CompanionTheory.SW.GBall.density_near_value` | `PROOF-READ` (`LocalQuadraticDensityBoundNonzero.lean:200-456`) | Strong induction on $v_v(s)$ (`bound_step`) reducing $s\in\cO_v\setminus\{0\}$ ($M\ge 3$) to primitive density + rescaled ball bound |
| `P4.S3.R01c` | `PositivityTheory.PfSWUS.HMass.SC.sharp` | `PROOF-READ` (`SharpCount.lean:134-193`) | Diagonalising $\bar B$ kills Legendre characters $\chi_{\F_{q_v}}(t)^{2M}=1$, equating all $t\in\F_{q_v}^\times$ quadratic Gauss sums to $S_1$ for $\bar s\ne 0$ |
| `P4.S3.R01c` | `PositivityTheory.PfSWUS.HMass.coreSharp` | `PROOF-READ` (`OneVecBinaryMassOf.lean:50-213`) | Sharp Hensel density $\abs{D-1}\le q_v^{-M}+q_v^{-(2M-1)}\le 2q_v^{-M}$ for $s\in\cO_v^\times$ via `SC.sharp` |
| `P4.S3.R01c` | `PositivityTheory.PfSWUS.HMass.dens_unit` | `PROOF-READ` (`OneVecBinaryMassOf.lean:214-258`) | Extending `coreSharp` from primitive vectors to all of $\cO_v^{2M}$ when $Q_B(x)\in s+\fp_v$ forces $\abs{Q_B(x)}_v=1$ |
| `P4.S3.R01c` | `GlobalTheory.CompanionTheory.SW.trace_form_coords` | `STATEMENT-READ` (`EtaleAwayQuotientEqLocalization.lean:119-131`) | Coordinate basis matrix representation of $\mathrm{tr}_{E/F}\circ h_J$ as a non-degenerate symmetric form of rank $2M$ |
| `P4.S3.R01c` | `GlobalTheory.CompanionTheory.SW.LocGood.density_standard_lattice` | `PROOF-READ` (`RankOneLocalDensityAlmostAll.lean:29-218`) | Cofinite-places integrality/unimodularity transfer from $L_{b,v}$ ($M\ge 3$) to `GBall.density_near_value` |
| `P4.S3.R01c` | `PositivityTheory.PfSWUS.HMass.lattice_unit` | `PROOF-READ` (`OneVecBinaryMassOf.lean:263-299`) | Transferring `dens_unit` to coordinate Gram-fibre densities on the standard lattice $L_{b,v}$ at good odd places |
| `P4.S3.R01c` | `PositivityTheory.PfSWUS.HMass.oneVecBinaryMass_of` | `PROOF-READ` (`OneVecBinaryMassOf.lean:302-308`) | Combining cofinite good places with `lattice_unit` for $M=2$ and units $s\in\cO_v^\times$ |
| `P4.S3.R01c` | `PositivityTheory.PfSWUS.HMass.one_vec_bound` | `PROOF-READ` (`SiegelDensitiesLowAOf.lean:111-131`) | Extracting $\abs{m_v(s)(L_{b,v})-1}\le C q_v^{-2}$ in the rank-$1$/binary mass bound package |
| `P4.S3.R10.L2` | `GlobalTheory.ThK.Dbl.Frame.exists_arch` | `PROOF-READ` (`FrameA.lean:97-151`) | Real-place Cartan centraliser conjugation to $\U(I_{2n})$ via $\beta_w$ |
| `P4.S3.R10.L2` | `GlobalTheory.ThK.Dbl.frameConj` | `PROOF-READ` (`FrameConj.lean:237-362`) | Direct adelic block-matrix verification of $\beta^{\mathsf T}J_Y^{\mathrm{dbl}}\bar\beta$, parabolic membership $p\Delta_n=\Delta_n g_\A$, and stabiliser conjugation $K_0=p^{-1}Kp$ |
| `P4.S3.R10.L3` | `GlobalTheory.ThK.Dbl.Box.theta_inj` | `PROOF-READ` (`SiegelWeilAnisoOf.lean:18-40`) | Fourier uniqueness on $F^\kappa$ for the diagonal sum $\theta_{\mathrm{sum}}(\rho_\psi(w_0)\Phi)=0$ |
| `P4.S3.R10.L3` | `GlobalTheory.ThK.Dbl.Box.dbl_inj` | `PROOF-READ` (`SiegelWeilAnisoOf.lean:50-57`) | Immediate corollary deducing $\Phi=0$ from vanishing of $\ell(\rho_\psi(w)\Phi)$ for all $w\in W_\A$ |
| `P4.S3.R10.L3` | `GlobalTheory.ThK.Dbl.Box.dbl_comm` | `PROOF-READ` (`SiegelWeilAnisoOf.lean:58-72`) | Checking $\ell(\rho_\psi(w)(\omega(p)S(g)\Phi-S(g)\omega(p)\Phi))=0$ via intertwining + `dbl_inj` |
| `P4.S3.R10.L3` | `GlobalTheory.ThK.Dbl.Box.polData_kfin` | `PROOF-READ` (`BoxSec.lean:27-46`) | Bilinear submodule induction reducing box-tensor finiteness from `PolData` spans to pure tensors |
| `P4.S3.R10.L3` | `GlobalTheory.ThK.Dbl.boxSec_of` | `PROOF-READ` (`BoxSec.lean:47-54`) | Assembling right $K$-finiteness of $\Phi_1\boxtimes\overline{\Phi_2}$ from archimedean Fock polynomial vectors and finite Schwartz--Bruhat open stabilisers |
| `P4.S3.R10.L3` | `GlobalTheory.ThK.Dbl.boxSecX_of` | `PROOF-READ` (`BoxSec.lean:55-69`) | Matrix transpose symmetry adapting `boxSec_of` to the swapped $(X,W)$ orientation |
| `P4.S3.R10.L3` | `GlobalTheory.ThK.Dbl.Box.isSec_of` | `PROOF-READ` (`BoxSec.lean:19-26`) | Checking $K$-finite section axioms at $(m-n)/2$ from `IsDbl` scaling |
| `P4.S3.R10` | `GlobalTheory.ThK.Dbl.Box.sw_transl` | `PROOF-READ` (`SiegelWeilAnisoOf.lean:73-111`) | Transporting `SiegelWeilStd` along $p\in P(\A_F)$ from a standard compact $K_0=p^{-1}Kp$ to $K$, using `dbl_comm` |
| `P4.S3.R10` | `GlobalTheory.ThK.Dbl.siegelWeilAniso_of` | `PROOF-READ` (`SiegelWeilAnisoOf.lean:112-136`) | Instantiating `sw_transl` at box tensors in orientation $(A,Y)$ |
| `P4.S3.R10` | `GlobalTheory.ThK.Dbl.mero_eq` | `PROOF-READ` (`SWFull.lean:13-27`) | Identity principle matching meromorphic Eisenstein continuation $\hat E_1$ with the analytic germ $e_x$ near $s_0$ |
| `P4.S3.R10` | `GlobalTheory.ThK.Dbl.contAt_of_sphere` | `PROOF-READ` (`SWFull.lean:28-49`) | Maximum modulus on a circle $\partial B(s_0,\rho)$ giving joint continuity of $\hat E$ at $(s_0,x_0)$ |
| `P4.S3.R10` | `GlobalTheory.ThK.Dbl.IsEisCont.update` | `PROOF-READ` (`SWFull.lean:50-104`) | Updating a continued Eisenstein family at $s_0$ using `mero_eq`, `contAt_of_sphere`, and maximum-modulus moderate growth |
| `P4.S3.R10` | `GlobalTheory.ThK.Dbl.swFull_of` | `PROOF-READ` (`SWFull.lean:105-112`) | Direct assembly of `SWFull` from `siegelWeilAniso_of`, `P4.S2.R06`~(ii), and `IsEisCont.update` |
| `P4.S3.R11` | `PositivityTheory.SiegelWeilFormulaUnitary.weilSiegelFormulaUnitary_of_two` | `PROOF-READ` (`SiegelFormulaThetaOfSchwartz.lean:112-118`) | Combining absolute-theta convergence/integrability with Weil's formula into `WeilSiegelFormulaUnitary` |
| `P4.S3.R11` | `GlobalTheory.T.absoluteThetaIntegral_le_continuousSeminorm` | `PROOF-READ` (`AbsoluteThetaIntegralLeContinuousSeminorm.lean:94-131` + Statement) | Bounded-from-lower-semicontinuity / barrelled Schwartz space step turning finiteness of `absThetaInt` into a continuous seminorm $\nu$ |
| `P4.S3.R11` | `GlobalTheory.T.integrable_thetaKernel_weilRange` | `PROOF-READ` (`IntegrableThetaKernelWeilRange.lean:16-34` + Statement) | Deducing $L^1([U(B)])$-integrability of `thetaKO` from `absThetaInt < \infty` via partial Fourier transform |
| `P4.S3.R11` | `GlobalTheory.Core.Rk.SWLaw.dblDec` | `PROOF-READ` (`MixSDblDecZero.lean:33-49`) | Unpacking the diagonal Witt decomposition on $M_{m\times 2n}(\A_E)$ into mixed-model coordinates |
| `P4.S3.R11` | `GlobalTheory.MixModel.HypDec.mixS` | `PROOF-READ` (`WittDecompSymplInclIsotropicInclAnisotropic.lean:136-139`) | Explicit Fourier-averaging mixed-model integral defining $\Phi_f(z)$ |
| `P4.S3.R11` | `GlobalTheory.Core.Rk.SW.sch` | `PROOF-READ` (`HeckeFormNSOfHeckeForm.lean:21-23`) | Specialising `(dblDec A).mixS` at $0$ to obtain the standard Schwartz--Bruhat section $\Phi_f$ |
| `P4.S3.R11` | `GlobalTheory.Core.Rk.SWLaw.mixS_dblDec_zero` | `PROOF-READ` (`MixSDblDecZero.lean:71-85`) | Direct substitution $z=0$ reducing $\Phi_f(0)$ to $\int_{\mathcal G} f(y,-y)\,dy$ |
| `P4.S3.R11` | `PositivityTheory.SiegelWeilFormulaUnitary.siegelFormula_theta_of_schwartz'` | `PROOF-READ` (`SiegelFormulaThetaOfSchwartz.lean:41-111`) | Transporting theta-function data $\omega$ on $M_{m\times 2n}(\A_E)$ to the standard Schr\"odinger datum via $\Phi_f(z)$ |
| `P4.S3.R11a` | `Formalism.BasicNotions.FactNEven` | `PROOF-READ` (`Params.lean:93-94`) | Parity arithmetic: $2\mid (k+j(t+1))$ from even $k$ and odd $t$ |
| `P4.S3.R11a` | `Formalism.BasicNotions.FactSInt` | `PROOF-READ` (`Params.lean:105-107`) | Parity arithmetic: integrality of $s^{\mathrm{div}}_j,s^{\sharp}_j$ when $e_j\in\Z$ |
| `P4.S3.R11b` | `Formalism.BasicNotions.factHCMono` | `PROOF-READ` (`Params.lean:116-124`) | Monotonicity inequalities $-b_{q+1} < -e_q < -b_q$ from $\frac{t+3}{2} > 0$ |
| `P4.S3.R11b` | `GlobalTheory.ChainModels.entAt_inj` | `PROOF-READ` (`GoodParParBLast.lean:55-85`) | Case check of pairwise distinctness across the disjoint interval pieces of `Xpar`/`Dpar` |
| `P4.S3.R11b` | `GlobalTheory.ChainModels.goodPar_entAt` | `PROOF-READ` (`GoodParParBLast.lean:114-147`) | Congruence checking $\tau_{j,-1/2}(\text{entry})\in\frac{n_Y(j)-1}{2}+\Z$ and counting minus signs $\lfloor(m-j)/2\rfloor$ |
| `P4.S3.R11b` | `GlobalTheory.ChainModels.goodPar_parB` | `PROOF-READ` (`GoodParParBLast.lean:163-167`) | Direct transfer of integrality, distinctness, and signature counts to dual $\mathbf P^B_j$ |
| `P4.S3.R11b` | `GlobalTheory.ArchRec.ParPair.centred_pair` | `PROOF-READ` (`DefiniteSourcePairCentredBlockParameters.lean:271-281`) | Matching shifted lists $(\mathbf S_0',\mathbf S_1')$ and verifying spacing $\ge\frac{t+3}{2}$ in the centred-pair criterion |
| `P4.S3.R11b` | `GlobalTheory.ArchRec.ParChain.parChain` | `PROOF-READ` (`ThetaChainStepCentredBlockParameters.lean:81-90`) | Transferring the centred block-pair property from $\mathrm{HC}^Y_j$ to the dual chain parameters $\mathbf P^B_j$ |
| `P4.S3.R11b` | `GlobalTheory.ForcedWeights.lamRForced` | `PROOF-READ` (`HcParameterEAddHalfShiftLeBSucc.lean:187-204`) | Checking discrete-series positivity and weight validity for $\mathbf P^B_m(\rho)$ on $\Xlast$ |
| `P4.S3.R11b` | `GlobalTheory.LastStepParam.lastStep_param` | `PROOF-READ` (`LastStepParametersPartitionExtendedByZeros.lean:210-295`) | Relating the lowest-$K$-type dominant weights of $\mathbf P^B_{m-1}(\rho)$ and $\mathbf P^B_m(\rho)$ via the $t$-zero-extended antitone partition $\nu$ |
| `P4.S3.R11b` | `Formalism.BasicNotions.DV.nuRow` | `PROOF-READ` (`DataDIVDefs.lean:70-73`) | Direct bookkeeping of jet-order and dominant step-weight formulas |
| `P4.S3.R11c` | `Formalism.IndefR.Lift.chrStep_eq_att` | `PROOF-READ` (`OrthogonalComplementCharacterisation.lean:26-36`) | Parity check matching $n_Y(j-1),n_Y(j) \pmod 2$ with $(\chi_{S,j},\chi_{T,j})$ |
| `P4.S3.R11c` | `GlobalTheory.ChainTw.TwPlaces.conjPrime_ne_of_mem` | `PROOF-READ` (`ChainTwistPlacesSplitUnramifiedQuotients.lean:38-61`) | Evaluating the $P_g$-idempotent $e_g\bar e_g=0$ on residue components to show $\bar P\ne P$ |
| `P4.S3.R11c` | `GlobalTheory.ChainTw.twist_places` | `PROOF-READ` (`ChainTwistPlacesSplitUnramifiedQuotients.lean:70-142`) | Unpacking disjointness of $P_g=P_g'\sqcup Q$, splitting over $F$, and unramifiedness of $\mu_i\mu_j^{-1}$ outside $S_0$ |
| `P4.S3.R11d` | `GlobalTheory.ModelChar.exists_modelChar` | `PROOF-READ` (`ContinuousOfTameLoc.lean:120-170`) | Multiplying continuous archimedean phase powers and finitely many local tame characters on $\A_E^\times$ |
| `P4.S3.R11d` | `GlobalTheory.T.quadraticChar_product_formula_CM_host` | `STATEMENT-READ` (`QuadraticCharProductFormulaCMHostStatement.lean:9-11`) | Global Hilbert quadratic reciprocity product formula reduced to `\cref{res:A.4.3}` |
| `P4.S3.R11d` | `UpperTheory.exists_unit_eq_rootOfUnity_mul_conj_phase_one` | `PROOF-READ` (`ExistsUnitEqRootOfUnityMulConjPhaseOne.lean:69-109`) | Explicit $\alpha_0=\sqrt{-d}$ (when $\zeta=-1$) or $\alpha_0=1+\zeta$ (when $\zeta\ne -1$) with phase-product and inert-valuation checks |
| `P4.S3.R11d` | `GlobalTheory.exists_unitary_char_of_open_subgroup_and_hom` | `PROOF-READ` (`ExistsUnitaryCharOfOpenSubgroupAndHom.lean:32-91`) | Descending a continuous circle-valued character from an open subgroup $\times$ discrete image modulo diagonal consistency |
| `P4.S3.R11d` | `GlobalTheory.Mem.EtaT.etaT_exists` | `PROOF-READ` (`HostEtaTildeCharacterExists.lean:64-81`) | Instantiating `exists_unramified_resEta` on the CM host with quadratic product formula and odd archimedean exponents $1$ |
| `P4.S3.R11d` | `GlobalTheory.Mem.EtaTilde.exists_etaTilde` | `PROOF-READ` (`ExistsUnramifiedHeckeCharHalfExponentRestrictQua.lean:333-358`) | Transferring the circle-valued character $\eta$ across $\A_E\cong\A_F\otimes_F E$ |
| `P4.S3.R11d` | `GlobalTheory.Mem.Chr.IsEtaT.sq_chiPsi` | `PROOF-READ` (`IsUnitaryOfOrder.lean:411-429`) | Direct squaring check $\chi_\Psi=\eta^2$ (trivial on $\A_F^\times$, exponent $1$ at $\infty$) |
| `P4.S3.R11d` | `GlobalTheory.Mem.ChiPsiExist.exists_chiPsi` | `PROOF-READ` (`ExistsUnramifiedCmTypeHeckeCharOnHost.lean:16-27`) | Unramified specialisation of `exists_hecke_trivOn` with $S=\emptyset$ and exponent $-1$ |
| `P4.S3.R11d` | `GlobalTheory.Mem.MuZero.exists_unitary_mu_zero_characters_of_split_type_primes` | `PROOF-READ` (`ExistsUnitaryMuZeroCharactersOfSplitTypePrimesAl.lean:58-131`) | Assembling $\mu_j$ from split-fibre embeddings, `exists_hecke_trivOn`, and root-of-unity parity `MUQ` |
| `P4.S3.R11d` | `GlobalTheory.nonempty_piBar_and_omg` | `PROOF-READ` (`ExistsInjectiveCharacterOfIsCyclic.lean:44-53`) | Picking a prime of $\cO_K$ above $g_\kappa$ and an injective character of cyclic $(\Z/g_\kappa\Z)^\times$ |
| `P4.S3.R11d` | `GlobalTheory.Mem.Chr.AntiExist.exists_hecke_trivOn` | `PROOF-READ` (`ExistsHeckeCharTrivOnRealSubfieldInfinityType.lean:180-267`; cited in Steps 2 & 3) | Antisymmetrisation $\chi(a)=\psi(a/\bar a)$ constructing a character trivial on $\A_F^\times$ with prescribed split-fibre local components and infinity type |
| `P4.S3.R11d` | `UpperTheory.prod_residue_char_norm_one_unit_eq_one` | `PROOF-READ` (`ProdResidueCharNormOneUnitEqOne.lean:66-183`; cited in Steps 2 & 3) | Galois orbit product computation showing $\prod_{w\mid \mathfrak p}\theta_w(\zeta)=\omega(\mathrm{Nm}_{E/K}(\zeta))=1$ |
| `P4.S3.R11d` | `GlobalTheory.Mem.DeltaZero.delta_exists` | `PROOF-READ` (`HostDeltaCharacterInertialOrderFifteenExists.lean:76-151`) | Selecting a character of order $15$ on $(\Z/p\Z)^\times$ and calling `exists_hecke_trivOn` at infinity type $0$ |
| `P4.S3.R11d` | `GlobalTheory.T.heckeChar_finiteOrder_of_trivial_at_infinity` | `STATEMENT-READ` (`HeckeCharFiniteOrderOfTrivialAtInfinityStatement.lean:9-11`) | A unitary Hecke character trivial at $\infty$ factors through a finite ray-class group and thus has finite order |
| `P4.S3.R11d` | `GlobalTheory.nonempty_hFrame` | `PROOF-READ` (`NonemptyHostHeckeCharacterFrame.lean:17-28`) | 12-line record assembly bundling $(\Pi,\Omega,\mu,\eta,\chi_\Psi,\delta,\delta')$ |
| `P4.S3.R11d` | `GlobalTheory.Mem.Chr.trueDtPack` | `PROOF-READ` (`TrueDtPackRelDet.lean:15-29`) | Constructing the canonical determinant quotient pack $\mathsf D_t=\A_E^\times/K_D$ from `HFrame` |
| `P4.S3.R11d` | `GlobalTheory.Mem.Col2.TC.dtTied_true` | `PROOF-READ` (`DtTiedTrue.lean:6-16`) | Verification of tied quotient properties `DtTied` on `trueDtPack` |
| `P4.S3.R11d` | `GlobalTheory.Mem.ChiDVal.chiD_mem_of` | `PROOF-READ` (`ChiDValuesAndCcTop.lean:100-113`) | Factoring $\A_E^\times$ through unit ideles and uniformisers to place $\chi_D(\mathsf D_t)\subset \sigma_{\LL}(\LL)^\times$ |
| `P4.S3.R11d` | `GlobalTheory.Mem.Chr.isTwist_one` | `PROOF-READ` (`IsRationalUnitaryDeterminantMapRationalUnitaryTo.lean:340-342`) | Verification that the trivial character $1$ satisfies the `IsTwist` axioms |
| `P4.S3.R11d` | `GlobalTheory.Mem.Chr.isTwist_of_isDelta` | `PROOF-READ` (`IsTwistOfIsDelta.lean:25-34`) | Verification that `IsDelta p \delta` implies `IsTwist S \delta` for split $p\notin S$ |
| `P4.S3.R11d` | `GlobalTheory.Mem.Chr.IsTwist.mul_twist` | `PROOF-READ` (`IsTwistOfIsDelta.lean:14-24`) | Closure of admissible twists `IsTwist` under multiplication of characters |

---

## Ledger Entries

None (0 Ledger remarks).
- Every unit's real argument is reconstructed directly from `PROOF-READ` Lean sources or explicitly reduced via `[Origin R | Mode reduce]` (`P4.S3.R10.L1` to `\cref{res:A.5.6}`) / `[Origin C | Mode cite]` (`P4.S3.R01a`, `P4.S3.R01c`, `P4.S3.R11`).
- Remark `rem:P4.S3.R10.internal` (`P4_S3_a.tex:153-155`) is a non-Ledger explanatory remark documenting the formalization's internal proof of `SiegelWeilStd` and `SiegelWeilStd_k`, included for transparency without altering `P4.S3.R10.L1`'s reduction to `\cref{res:A.5.6}`.
- In `P4.S3.R11d`~(b), the auxiliary non-trivial twists $\xi_{\mathfrak t}=\delta^{(w)}\psi_w$ are stated transparently as conditional on Part~XI's ray-class characters $\psi_w$, matching Lean's `TupTied` factorization (`CharTied.lean:76`).

---

## Build Check

Compiled after final edit with `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P4_S3_a.tex" --name P4_S3_a`:
- Output: `OK  P4_S3_a  pages=24  pdf=E:\Riemann Hypothesis\paper\tex\build\P4_S3_a\main.pdf` (planned ~17.0 pp, ceiling ~27 pp).
- Undefined control sequences: `0`.
- Multiply defined labels: `0`.
- Overfull boxes `> 10pt`: `0` (max `2pt`).
- Undefined references (all belonging to earlier/later sections and Appendix~A): `84` (`45` distinct `\cref` labels verified present across `paper/tex/sections/*.tex`, `0` missing labels).
- All `148` distinct Lean identifiers across `\Lean{...}` blocks (`13` blocks, `119` unique declarations) and `\LeanRef{...}` pointers (`80` calls, `78` unique declarations: `69` routine + `9` informational) verified present and unambiguous against `analysis/index/decls.sqlite` (`0` missing, `0` ambiguous, `0` `\LeanRef` inside statement environments, `0` raw Lean camelCase identifiers in statements).

---

## REVIEW RESPONSES

All referee findings reported in `E:/Riemann Hypothesis/paper/tex/reviews/P4_S3_a.review.md` were repaired in place in `P4_S3_a.tex` and verified against the Lean archive and LaTeX build:

1. **Conventions & cross-unit notation**: Updated the Conventions paragraph to allow $m\ge 0$ with Witt index $\mathsf r$ in \cref{res:P4.S3.R11}, finite-field cardinalities $q,q_v$, and theta-mean notation $I(\Phi)(x)$.
2. **`P4.S3.R01`**: Rewrote part~(c) to match `SD`, `CoefData`, `IsND`, `SD.orb` (normalised quotient average over $D\subset\U(A)(\A_F)$ of the discrete sum over rational matrices $X\in M_{m\times n}(E)$ with $(X,X)_A=-2T$), and unipotent Fourier coefficients $\mathrm{fc}_T$; eliminated unformalized $H_{\mathrm{SW}}$, `\mathrm{thetaMean}`, and `\mathrm{dd}.\rho_\psi`; added `PositivityTheory.SiegelWeilFormula.thetaMean` to `\Lean`.
3. **`P4.S3.R01a`**: Put `GlobalTheory.QuadricCount.gauss_normSq` first on `\Lean` (with `gauss_mul_conj` and `norm_gauss`), replaced C.1-reserved $k$ with $\F_q$, corrected the citation note (`Lidl--Niederreiter`, Theorem~5.15 underlying `\cref{res:A.8.6}`~(ii)), and fixed `gauss_mul_card` -> `gauss_mul_conj` in `evidence.md`.
4. **`P4.S3.R01b`**: Placed `GlobalTheory.CompanionTheory.SW.QuadricCount.quadric_count_even` first on `\Lean` and replaced C.1-reserved $k$ with $\F_q$.
5. **`P4.S3.R01c`**: Replaced reserved $k$ in proof~(b) and rewrote the induction step to match Lean's `bound_step`; completely rewrote part~(c) and its proof to match `SC.sharp`, `coreSharp`, `dens_unit`, `trace_form_coords`, `LocGood.density_standard_lattice`, `lattice_unit`, `oneVecBinaryMass_of`, and `one_vec_bound` (sharp unit-value bound $s\in\cO_v^\times$ and cofinite-places standard coordinate lattice bounds for $M\ge 3$ and $M\ge 2$), removing the fabricated "binary splitting condition" and removing the misattributed `PositivityTheory.Rg.Mass.oneVecBinary` pointer.
6. **`P4.S3.R10.L1` & `rem:P4.S3.R10.internal`**: Renamed signatures to `(r_0,s_0)` (eliminating clash with complex $s$), replaced `\mathrm{thetaMean}` with $I(\Phi)(x)$, stated the exact `GoodK` inert/ramification hypotheses ($2\notin\fp_v$, $q_v>3$, $\psi$ unramified at inert places and $v\in P$), and corrected proof scaling to $(\delta J_A,\delta^{-1} J_Y)$.
7. **`P4.S3.R10.L2`**: Corrected the archimedean Cartan conjugation map in the proof to $\beta_w\in\GL_{2n}(\C)$ and clarified the finite-adelic idempotent $(0,1)\in\A_{F,\infty}\times\A_{F,f}$.
8. **`P4.S3.R10.L3`**: Corrected `PolData` in part~(b) to require the finite factor $\varphi_v$ to equal the lattice vacuum vector $\varphi_v^0$ cofinally, fixed the transposed orientation `(X,W)` and attachment of $K$ to $Y$ (resp.\ $X$), removed $g$/`\mathrm{dd}.e` clashes, and corrected the intertwining element in proof~(a) to $w'=g^{-1}(wp)$.
9. **`P4.S3.R10`**: Corrected part~(b) so $K\le G_2(\A_F)$ is attached to $Y$ (respectively to $X$), replaced `\mathrm{thetaMean}` with $I(\Phi)(x)$, and separated $U_0$ from $U=U_0\cup\{s_0\}$ in proof~(b)(ii).
10. **`P4.S3.R11`**: Replaced `\mathrm{wittIdx}` and `\mathrm{coord}_\varepsilon` with $\mathsf r$ and $c_\varepsilon$, defined $\theta_\rho$ and $\xi_0$ via `\cref{res:P3.S4.R02}` / `\cref{res:P3.S4.R01a}`, corrected $M_{m\times 2n}(\A_E)$ and stated $\vol([U(B)])\in(0,\infty)$, fixed both errors in proof~(2) ($2\mathsf r\le m\implies n+\mathsf r<m$, and the exact Fourier-averaging formula for $\Phi_f(z)$ matching `dblDec`, `mixS`, `sch`, `mixS_dblDec_zero`), and wrapped the displayed integral cleanly to eliminate the overfull box.
11. **`P4.S3.R11a`**: Confirmed verbatim match with Lean (added `FactNEven`..`FactSInt` consistency checks).
12. **`P4.S3.R11b`**: Restricted part~(a)'s centred-block separation set accurately to `TPar.Centred`, fixed shift signs ($-\alpha_T,-\alpha_S$), inserted block $B(0,t)$, well-typed both $(\mathrm{HC}^Y_j,\mathrm{HC}^Y_{j+1})$ and $(\mathbf P^B_j,\mathbf P^B_{j+1})$, replaced `j=m` misstatement with exact `lamRForced` + `lastStep_param` statements and proofs (adding `parChain`, `lamRForced`, `lastStep_param`), eliminated C.1-reserved `a`, replaced `\mathrm{srcPar}` with `\alpha^{\mathrm{src}}`, and unified plain entry font `u_l,v_l`.
13. **`P4.S3.R11c`**: Defined $\theta_\rho$ explicitly, restored the inverse in $\mu_j(y^{(P)})=\chi_{j,P}(y\bmod P)^{-1}$ in~(2), stated unramifiedness outside places above $S_g=\{P\cap\cO_F:P\in P_g\}$ matching `Com.Is.unr`, and removed the unformalized global twist $\xi$ from~(3) and proof~(iii) to match `ChainTw.Twist`/`Twist.Is`.
14. **`P4.S3.R11d`**: Removed unused $\mathfrak c_K$, replaced reserved `a` in~(a)(ii) with positive integers $z$ coprime to $g_\kappa$ (`IsMu0.atg`), clarified uniformiser values of $\chi_\Psi$ in $\sigma_{\LL}(\LL)^\times$, added the disjointness hypothesis $p_{de}\notin S$ / $p'_{de}\notin S$ to part~(b), eliminated `k`/`\delta` clashes in proof Step~1 (`\gamma`, `\alpha_0`), and added `GlobalTheory.Mem.Chr.trueDtPack` to `\Lean`.

---

## AUDIT REPAIR (job R2_P4_S3_a, after `reviews/audit_FA4_01.md`)

### `P4.S3.R10.L3` (`res:P4.S3.R10.L3`): Ledger `res:P4.S3.R10.L3.ledger` resolved and deleted

Lean declarations read:

| Declaration | Status | What it gave |
|---|---|---|
| `GlobalTheory.ThK.Dbl.Box.dbl_comm` | PROOF-READ (`SiegelWeilAnisoOf.lean:58-72`) | The commutation proof: `obtain ⟨w, rfl⟩ : ∃ w', w = mat g * actB (cA σ) p w'` with witness `mat g⁻¹ * actB (cA σ) p⁻¹ w`, i.e. $w=g\,w'\,p^{\mathsf T}$, $w'=g^{-1}w(p^{\mathsf T})^{-1}$; then the rewrite chain `h.lin.impl`, `hw.impl`, `h.fix`, `law` (Siegel rule) on each term, both ending at $c_p\,\ell(\rho_\psi(w')\Phi)$ |
| `GlobalTheory.ThK.Dbl.Box.dbl_inj` | PROOF-READ (`:50-57`) | injectivity from `h.theta` plus `schr_schr` |
| `GlobalTheory.ThK.Dbl.Box.theta_inj` | PROOF-READ (`:18-40`) | Fourier uniqueness through `SchrodingerUniq.coeff_zero_eq_zero` |
| `GlobalTheory.ThK.Dbl.Box.schr_schr` | PROOF-READ (`:41-46`) | Heisenberg composition with phase $\psi(\frac12(w_1\cdot w'_2-w'_1\cdot w_2))$ |
| `GlobalTheory.SchrodingerUniq.coeff_zero_eq_zero` | PROOF-READ | uniqueness of coefficient $c(0)$ of an absolutely summable character series |
| `GlobalTheory.ThK.Dbl.IsDbl` | STATEMENT-READ (`Hypotheses2.lean:62-75`) | fields `weil`, `lin` (action `mat g * x`), `adm`, `kill`, `fix`, `theta` |
| `GlobalTheory.ThK.Dbl.IsPar` | STATEMENT-READ (`Hypotheses2.lean:30-32`) | $p\,\Delta_n=\Delta_n\,\mathsf t$ |
| `GlobalTheory.WeilM.IsSplitting`, `GlobalTheory.WeilM.IsUSplitting` | STATEMENT-READ (`HilbertNinetyQuotientHomEqIff.lean:128-139`) | `impl : om g (d.rho ψ w φ) = d.rho ψ (act g w) (om g φ)` for `φ ∈ C.sp κ`; `pres` |
| `GlobalTheory.WeilM.actB` | STATEMENT-READ (`:332`) | `actB h x = x * hᵀ` |
| `GlobalTheory.WeilM.IsUWeilSplit` | STATEMENT-READ (`:420-423`) | `IsLagr ∧ IsUSplitting … (actB c) om ∧ SiegelRule …` |
| `GlobalTheory.WeilM.SiegelRule` | STATEMENT-READ (`:362-370`) | $\ell(\omega(p)\varphi)=\chi(\det t)\,\lvert\det t\rvert^{m/2}\ell(\varphi)$ for admissible $\rho_\psi(z\,\Delta^{\mathsf T})$-invariant $\ell$ |
| `GlobalTheory.WeilM.schr`, `GlobalTheory.WeilM.Darboux.rho` | STATEMENT-READ (`:116-126`) | $\rho_\psi(w)\varphi(x)=\psi(x\cdot w_2+\frac12 w_1\cdot w_2)\varphi(x+w_1)$ |
| `GlobalTheory.HeisSchA.schr_mem_schA` | STATEMENT-READ | Heisenberg operators preserve `schA` (used as a routine pointer) |
| `GlobalTheory.ThK.Dbl.BoxSec` | STATEMENT-READ (`PairsStable.lean:43-50`) | (b) needs `IsDblCoord … M.co dd` |
| `GlobalTheory.ThK.Dbl.IsDblCoordX` | STATEMENT-READ (`HypothesesX.lean:17-21`) | auxiliary chart `d'` with `d'.e xᵀ = M.co.e x`, doubled by `dd` |
| `GlobalTheory.ThK.Dbl.boxSec_of`, `GlobalTheory.ThK.Dbl.boxSecX_of` | PROOF-READ (`BoxSec.lean:47-69`) | where `hd` enters: passed to `box_kfin` |
| `GlobalTheory.ThK.Dbl.Box.box_kfin` | PROOF-READ (`BoxFinC.lean:160-224`) | $K$-finiteness of box products: base case Gaussians (`vac_kfin`), closure under infinitesimal operators (`D_kfin`, `D_box`) |
| `GlobalTheory.ThK.Dbl.Box.D_box` | PROOF-READ (`BoxFinC.lean:127-159`) | uses `hd u₁ u₂`: $D(e(u_1,u_2))$ on a box product $=$ $\mathcal M$-operator at $u_1$ on factor 1 $+$ conjugate $\mathcal M$-operator at $u_2$ on factor 2 |
| `GlobalTheory.ThK.Dbl.Box.om_D`, `GlobalTheory.ThK.Dbl.Box.D_kfin` | PROOF-READ (`BoxFinC.lean:32-35, 57-74`) | $\omega(k)D(u)=D(uk^{\mathsf T})\omega(k)$, from `Imp.inter` (differentiated covariance) |
| `GlobalTheory.ThK.Dbl.Box.vac_kfin` | STATEMENT-READ (`BoxFinC.lean:78-126`) | base case, uses `FinLevel` |
| `GlobalTheory.ThK.Dbl.Box.D`, `…Box.DP`, `…Box.dd0`, `…Box.hasD` | STATEMENT-READ (`BoxFinB.lean:27-32`, `:107-113`; `BoxFinV.lean:114-115`) | $D(w)=\frac{d}{dt}\big|_{t=0}\rho_\psi(t w)$ for archimedean $w$ |
| `GlobalTheory.ThK.Dbl.Box.polData_kfin`, `GlobalTheory.ThK.Dbl.Box.isSec_of` | PROOF-READ (`BoxSec.lean:19-45`) | reduction to pure tensors; section property from $K$-finiteness |
| `GlobalTheory.ThK.Dbl.FinLevel` | STATEMENT-READ (location only) | hypothesis of `boxSec_of`, discharged by `GlobalTheory.ThK.Dbl.finLevel` (`FinLevel.lean:112-136`) |

What was added (only in the proof of `res:P4.S3.R10.L3`; the corrected statement is unchanged; the auditor was right):
- (a), start: one sentence recording that $\rho_\psi(u)$ preserves $\mathcal S(\A_F^\kappa)$, with the explicit formula, pointer `HeisSchA.schr_mem_schA` (needed so that R01(a)(ii)-(iv), stated on $\mathcal S$, may be applied to translates).
- (a), commutation: rewritten to the corrected covariance rule $\omega(x)\rho_\psi(u)\Phi=\rho_\psi(ux^{\mathsf T})\omega(x)\Phi$ of R01(a)(ii). It now sets $w'=g^{-1}w(p^{\mathsf T})^{-1}$, so $w=(gw')p^{\mathsf T}=g(w'p^{\mathsf T})$, lists the four rules used (covariance of $\omega$, covariance of $S$, Siegel parabolic rule for $\ell'=\ell$ justified by R01(a)(iv), $S$-invariance of $\ell$), and shows both terms of $\ell(\rho_\psi(w)\Psi)$ as explicit five-step chains ending at $c_p\,\ell(\rho_\psi(w')\Phi)$, exactly the rewrite order of `dbl_comm`. Conclusion by the injectivity of the first half.
- (b): two sentences on where the added doubled-chart hypothesis is used: it gives $e(u_1,u_2)=(\mathrm{co}_1u_1,\mathrm{co}_1u_2,\mathrm{co}_2u_1,-\mathrm{co}_2u_2)$, hence the splitting of the infinitesimal Heisenberg operator on box products (`Box.D_box`); with $\omega(k)D(u)=D(uk^{\mathsf T})\omega(k)$ this carries $K$-finiteness from box products of Gaussians to box products of polynomial Fock vectors (`Box.box_kfin`); in the swapped case `IsDblCoordX` supplies the transposed chart `co'` with `co'(xᵀ)=co(x)`.
- The Ledger remark `res:P4.S3.R10.L3.ledger` was deleted (label referenced nowhere else in `paper/tex/sections`).

What remains: nothing for this Ledger. Observation (not a Ledger item, not in the auditor's list): the printed sketch of (b) describes $K$-finiteness through $K=K_\infty\times K_f$ in classical terms, while Lean's `box_kfin` route starts from Gaussian box products via `vac_kfin` and the `FinLevel` statement (proved as `GlobalTheory.ThK.Dbl.finLevel`); the added sentences make the link between the two explicit.

Build: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P4_S3_a.tex" --name P4_S3_a_rep` gives `OK P4_S3_a_rep pages=25`; undefined control sequences 0; multiply defined labels 0; overfull boxes > 10pt 0 (max 2pt); undefined references 84 (all to other files, same count as before the repair).

## EDITORIAL, 2 DEC 2026

Editorial pass ED4_ab (job brief `build/scratch_appx/edit_for/P4_S3_a.md`).

**Appendix A citations.** List A of the brief is empty; nothing cited.

**Request applied (from P14_S2_c, pass 2; `res:P4.S3.R11d` (a)).** The premise of (a) "Assume global class field theory (`res:A.4.1`) and quadratic reciprocity/Hasse norm properties for $E/F$ (`res:A.4.3`)" was removed: it is not a hypothesis of the Lean statement.
- Lean read: `GlobalTheory.nonempty_hFrame` (sig and src, `NonemptyHostHeckeCharacterFrame.lean:17-28`): its only hypotheses are complete splitting of $g_0,g_1,p_{de},p'_{de}$ in $E$, integrality of $e_j(\tau)$ and the root-of-unity parity `UpperTheory.MUQ`; its body assembles `nonempty_piBar_and_omg`, `T.mu0Exists_of_splits_of_integral_of_MUQ`, `T.host_etaTilde_character_exists`, `T.exists_unramified_cmType_heckeChar_on_host`, `T.host_delta_character_inertial_order_fifteen_exists`. `GlobalTheory.Mem.Pre.nonempty_hframe` (sig: hypothesis `B.EvenExp` only).
- `GlobalTheory.T.quadraticChar_product_formula_CM_host` is proved (not assumed): it is `GlobalTheory.EtaProduct.eta_product_formula` (src, `QuadraticCharProductFormulaCMHost.lean:411-443`), via `etaAll_eq_one`, `etaAll_coprime` (finite part equals the Jacobi symbol of the norm modulo $d$, archimedean part the sign of the norm, first supplement through `jacobiSym.neg`), `GlobalTheory.EtaJacobi.eta_eq_jacobiSym` (uses `jacobiSym.quadratic_reciprocity_one_mod_four` and `..._three_mod_four`) and `GlobalTheory.NormSquareRamified.host_jacobiSym_norm`.
- `GlobalTheory.exists_unitary_char_of_open_subgroup_and_hom` (src, `ExistsUnitaryCharOfOpenSubgroupAndHom.lean:32-91`): extension of a continuous unitary character from an open subgroup, through `exists_continuous_circle_char_extension` (divisibility of the circle), with no class field theory; `GlobalTheory.Mem.Chr.AntiExist.exists_hecke_trivOn` reaches it through `exists_anti`.
- Proof kept complete by correcting its two attributions: Step 1 now derives the product formula for the quadratic character of $E/F$ from quadratic reciprocity for the Jacobi symbol modulo $d$ through $\mathrm N_{F/\Q}$ (`res:A.1.7`), instead of citing `res:A.4.3` (Hasse norm theorem, Hasse--Minkowski, hermitian classification, which does not state the product formula); the extension from the open subgroup is attributed to the divisibility of $S^1$ instead of `res:A.4.1`; in Step 2 "via `res:A.4.1`" became "as in Step 1". The parenthetical "(built via `res:A.4.1`)" of (b), about the ray class characters of Part XI, is unchanged.

**Build.** `P4_S3_a_ed2`: 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt; the 80 undefined references are to labels of other section files (each label checked to exist in some section file).

---

## AUDIT REPAIR (job R3_P4_S3_a+1, after `reviews/audit_W2D3_a.md`)

### `P4.S3.R11d` (`res:P4.S3.R11d`): Ledger `res:P4.S3.R11d.ledger` resolved and deleted

Lean declarations read:

| Declaration | Status | What it gave |
|---|---|---|
| `GlobalTheory.Mem.Top.TwDat` | STATEMENT-READ (`CmQuadraticFormEqAlternatingForm.lean:79-90`) | fields `psi_is : IsPsi (resChar w) (Q w) (psi w)`, `psi_ord`, `psi_tw : Chr.IsTwist host (offSet B) (psi w)`, `Q_l` (no place of $Q(w)$ above $\ell_w$), `off`, `conj` |
| `GlobalTheory.Mem.Top.TwDat.xiTw` | STATEMENT-READ (definition, `:91-93`) | $\xi_w=(\text{if }\ell_w=p_{de}\text{ then }\delta'\text{ else }\delta)\cdot\psi_w$ |
| `GlobalTheory.Mem.Top.offSet` | STATEMENT-READ (`:75-78`) | excluded primes: divisors of $30\,\mathrm{cond}N$, $g_i$, $p_{de}$, $p'_{de}$, level primes of words, $q_0$, level primes |
| `GlobalTheory.Mem.Chr.IsTwist` | STATEMENT-READ (`IsRationalUnitaryDeterminantMapRationalUnitaryTo.lean:111-115`) | finite order, trivial on $F$, tame everywhere, every ramified $v$ split, $\mathrm Nv$ prime, $\mathrm Nv\notin v^2$, $\mathrm Nv\notin S$; this definition is now recalled in Step 4 |
| `GlobalTheory.Mem.Chr.IsPsi` | STATEMENT-READ (`IsUnitaryOfOrder.lean:276-283`) | $\ell$-power order, trivial on $F$, tame, `ram : UnrAt v ↔ v ∉ Q`, `atl` (trivial on $E_v^\times$ for $v$ over $\ell$), `split` |
| `GlobalTheory.Mem.Chr.IsDelta`, `GlobalTheory.Mem.Chr.OverP` | STATEMENT-READ (`IsUnitaryOfOrder.lean:213-214, 267-273`) | `unr : ¬ OverP p v → UnrAt v`; `OverP p v` means $p\in v$ |
| `GlobalTheory.Mem.Chr.isTwist_of_isDelta` | PROOF-READ (`IsTwistOfIsDelta.lean:25-34`) | ramified places of $\delta$ lie over $p$; `splitsC_main` gives split, $\mathrm Nv=p$, $p\notin v^2$ |
| `GlobalTheory.Mem.Chr.splitsC_main` | STATEMENT-READ (`CompletelySplitPrimeHostPlaceProperties.lean:161-198`) | for $p$ completely split and $v$ over $p$: $\mathrm Nv=p$, $p\notin v^2$, $v$ split |
| `GlobalTheory.Mem.Chr.IsTwist.mul_twist` | PROOF-READ (`IsTwistOfIsDelta.lean:14-24`) | order $nn'$, trivial on $F$, tame, a ramified place of $\xi\xi'$ is ramified for $\xi$ or $\xi'$ |
| `GlobalTheory.Mem.Chr.isTwist_one` | PROOF-READ | $1$ is unramified everywhere |
| `Formalism.L2.Host.HChar.UnrAt`, `...UnrAt.mul` | PROOF-READ (`IsUnitaryNormOf.lean:71-72`, `CharUniq.lean:60-62`) | unramified = trivial on local units; product of unramified is unramified |
| `GlobalTheory.Mem.HD.TupPin.xiTw_unr` | PROOF-READ (`TupPinsOfMuIs.lean:38-48`) | (i) of Step 5: `atl` for $\psi_w$; case $\ell_w=p_{de}$: $\delta'$ unramified at $v$ because $v$ over $p_{de}$ and $p'_{de}$ would give $p_{de}=p'_{de}$ (`prime_mem_unique`, `host.pde_ne`); case $\ell_w\ne p_{de}$: $\delta$ unramified since $v$ over $\ell_w$ and $p_{de}$ would force equality |
| `Formalism.BasicNotions.Examples₂.PlacesToy.prime_mem_unique` | PROOF-READ (`Places.lean:148-161`) | a prime ideal contains at most one rational prime (Bezout), used verbatim in Step 5 |
| host field `pde_ne : pde ≠ pde'` | STATEMENT-READ (`CcKPrimitive.lean:70`; paper: (C3) of `res:P2.S5.R05`) | $p_{de}\ne p'_{de}$ |
| `GlobalTheory.Mem.HD.TupPin.isTwist_types` | PROOF-READ (`TupPinsOfMuIs.lean:18-37`) | (ii) of Step 5 for $S=\{g_0,g_1\}$: $\psi_w$ admissible away from $S$ from `psi_tw` since $g_i\in$ `offSet`; then `mul_twist` with $\delta$ or $\delta'$ |
| `GlobalTheory.Mem.Col2.InEx.isTwist_of_mem_set`, `GlobalTheory.Mem.Col2.InEx.avoid` | PROOF-READ (`ExistsColumnInputAssembled.lean:291-316`) | same for $S=$ `avoid` $=$ `offSet` minus $\{p_{de},p'_{de}\}$ |
| `GlobalTheory.TwistUnr.unrAt_xiTw` | PROOF-READ (`TwistedTupleFiniteOrderPartUnramifiedAtTypePrime.lean:25-37`) | $\xi_w$ unramified at places over $g_i$ outside $Q(w)$ (not needed for the printed claim; read for context) |

What was added (only in the proof of `res:P4.S3.R11d`; the corrected statement is unchanged; the auditor was right: `TwDat.Q_l` says no place of $Q(w)$ lies above $\ell_w$, and the general-$S$ claim needs exactly $p_{de},p'_{de}\notin S$ and the norms of $Q(w)$ outside $S$):
- Step 4, end: the vague "satisfy the twist axioms" replaced by the definition of an admissible twist away from $S$ (pointer `Chr.IsTwist`), the verification for $\xi_0=1$, for $\delta$ (ramified only over $p_{de}$, complete splitting gives split, $\mathrm Nv=p_{de}$ prime, $p_{de}\notin v^2$; pointer `splitsC_main`) and $\delta'$, and the closure under multiplication with its one-line reason. The old final clause ("multiplying $\delta^{(w)}$ by ... gives $\xi_{\mathfrak t}=\delta^{(w)}\psi_w$"), which proved nothing about $\xi_w$, was removed.
- New Step 5: (i) $\xi_w$ unramified at every $v$ over $\ell_w$: $\psi_w$ trivial on $E_v^\times$; a prime ideal contains at most one rational prime (Bezout, shown); case $\ell_w=p_{de}$ uses $p_{de}\ne p'_{de}$ (C3 of `res:P2.S5.R05`) and (a)(iii) for $\delta'$; case $\ell_w\ne p_{de}$ uses (a)(iii) for $\delta$; product of unramified characters (pointer `xiTw_unr`). (ii) for every $S$ with $p_{de},p'_{de}\notin S$ and $\mathrm Nv\notin S$ ($v\in Q(w)$): $\delta^{(w)}$ admissible by Step 4; $\psi_w$ admissible because its ramified places are exactly $Q(w)$, each split with prime norm and $\mathrm Nv\notin v^2$ (from admissibility away from the excluded primes), and $\mathrm Nv\notin S$ by the choice of $S$; closure under multiplication. A parenthesis names the two instances proved in Lean (`isTwist_types`, `isTwist_of_mem_set`).
- The Ledger remark `res:P4.S3.R11d.ledger` was deleted (label referenced nowhere else in `paper/tex/sections`).
- The `\Lean` line of the proposition was not changed.

What remains: nothing for this Ledger. Observation (not a Ledger item): the statement's parenthesis "$\xi_0=1$ (satisfying `res:P4.S3.R11c` (1)--(3) with $Q=\emptyset$)" is, as before this repair, covered in the proof only through the character frame of Steps 1--3 and the admissibility of $1$; the auditor did not flag it.

Build: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P4_S3_a.tex" --name P4_S3_a_rep` gives `OK P4_S3_a_rep pages=26`; undefined control sequences 0; multiply defined labels 0; overfull boxes > 10pt 0 (max 2pt); undefined references 81 (labels of other section files; one more than the 80 of the editorial build because of the new citation of `res:P2.S5.R05`).
