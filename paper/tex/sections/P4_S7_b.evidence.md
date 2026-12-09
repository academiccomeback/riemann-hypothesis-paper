# Evidence for P4_S7_b (units P4.S7.R17, P4.S7.R04, P4.S7.R05, P4.S7.R06, P4.S7.R03, with helper lemmas P4.S7.R17.L1--L6)

Chunk 2 of 5 of Part IV, Section 7 ("Theorem K: the base case and the induction on Witt indices").
Body file: `E:/Riemann Hypothesis/paper/tex/sections/P4_S7_b.tex`.
Units (in file order of `E:/Riemann Hypothesis/paper/blueprint/results_part4.jsonl`, indices 43--47):
- `P4.S7.R17.L1`--`P4.S7.R17.L6` (split helper lemmas for `P4.S7.R17`),
- `P4.S7.R17` (`audit_C11#C11-R50`),
- `P4.S7.R04` (`audit_C11#C11-R39`),
- `P4.S7.R05` (`audit_C11#C11-R40`),
- `P4.S7.R06` (`audit_C11#C11-R41`),
- `P4.S7.R03` (`audit_C11#C11-R38`) + Remark `P4.S7.R03.discharge`.

Notation check: all marks are `PROOF-READ` (full Lean statement and proof body read line by line) or `STATEMENT-READ` (statement/signature and opening lines read via `db_sigs.txt` / `rhq.py sig` to verify exact types and confirm routine verification). No `INFERRED` claims are presented as fact.

---

## Lean declarations read

### Helper Lemma P4.S7.R17.L1 (`res:P4.S7.R17.L1`)
- `GlobalTheory.ThK.Dbl.Stab2Cpt` (`Development/WeilBound/ThetaLifts/LatticeBasics/ContinuousFlat.lean:14-17`) — STATEMENT-READ (definition).
- `GlobalTheory.ThK.Dbl.HgtEx`, `GlobalTheory.ThK.Dbl.HgtInt` (`Development/WeilBound/ThetaLifts/LatticeBasics/PairsStable.lean:60-64, 75-79`) — STATEMENT-READ (definitions).
- `GlobalTheory.ThK.Dbl.cartan_bound2`, `GlobalTheory.ThK.Dbl.stab2Cpt` (`Development/WeilBound/ThetaLifts/LatticeBasics/CartanBound2.lean:17-101`) — PROOF-READ (full file read).
- `GlobalTheory.ThK.Dbl.hgtEx_of`, `GlobalTheory.ThK.Dbl.Hgt.graph_alg`, `GlobalTheory.ThK.Dbl.hgtInt_of` (`Development/WeilBound/ThetaLifts/LatticeBasics/HgtIntOf.lean:13-85`) — PROOF-READ (full file read).
- `GlobalTheory.ThK.Dbl.St.cartan_bound`, `GlobalTheory.ThK.Dbl.St.fin_bound`, `GlobalTheory.ThK.Dbl.St.isCompact_of_units` (`Development/WeilBound/ThetaLifts/LatticeBasics/IsCompactOfUnits.lean:12-58, 180-191`) — STATEMENT-READ (`sig` and leading proof lines).
- `GlobalTheory.ThK.Dbl.Hgt.hasIwasawa_fin'` (`Development/WeilBound/ThetaLifts/LatticeBasics/HgtFin.lean:157-194`) — STATEMENT-READ.
- `GlobalTheory.ThK.Dbl.Hgt.exists_arch` (`Development/WeilBound/ThetaLifts/LatticeBasics/HgtArch.lean:105-145`) — STATEMENT-READ.
- `GlobalTheory.ThK.Dbl.Hgt.count_ad` (`Development/WeilBound/ThetaLifts/LatticeBasics/CompactBound.lean:135-195`) — STATEMENT-READ.
- `GlobalTheory.ThK.Dbl.Hgt.integrable_of_count` (`Development/WeilBound/ThetaLifts/LatticeBasics/HgtCount.lean:36-76`) — STATEMENT-READ.

### Helper Lemma P4.S7.R17.L2 (`res:P4.S7.R17.L2`)
- `GlobalTheory.ThK.Dbl.DblW`, `GlobalTheory.ThK.Dbl.BoxSec`, `GlobalTheory.ThK.Dbl.SWFull` (`Development/WeilBound/ThetaLifts/LatticeBasics/PairsStable.lean:33-59`) — STATEMENT-READ.
- `GlobalTheory.ThK.Dbl.DblX`, `GlobalTheory.ThK.Dbl.BoxSecX`, `GlobalTheory.ThK.Dbl.SWFullX` (`Development/WeilBound/ThetaLifts/LatticeBasics/BoxSecX.lean:18-46`) — STATEMENT-READ.
- `GlobalTheory.ThK.Dbl.dgM`, `GlobalTheory.ThK.Dbl.dgU`, `GlobalTheory.ThK.Dbl.modu_det`, `GlobalTheory.ThK.Dbl.dbl_kill`, `GlobalTheory.ThK.Dbl.dbl_fix`, `GlobalTheory.ThK.Dbl.dbl_box`, `GlobalTheory.ThK.Dbl.dbl_emb`, `GlobalTheory.ThK.Dbl.dblW`, `GlobalTheory.ThK.Dbl.dblX` (`Development/WeilBound/ThetaLifts/LatticeBasics/RatEquiv.lean:1-145, 218-246`) — PROOF-READ (main bodies read); `GlobalTheory.ThK.Dbl.rat_equiv`, `GlobalTheory.ThK.Dbl.dbl_main` (`RatEquiv.lean:145-215`) — STATEMENT-READ.
- `GlobalTheory.ThK.Dbl.lD`, `GlobalTheory.ThK.Dbl.lD_apply`, `GlobalTheory.ThK.Dbl.lD_int`, `GlobalTheory.ThK.Dbl.lD_adm`, `GlobalTheory.ThK.Dbl.lD_kill`, `GlobalTheory.ThK.Dbl.lD_inj` (`Development/WeilBound/ThetaLifts/LatticeBasics/ThetaBox.lean:25-84`) — PROOF-READ.
- `GlobalTheory.ThK.Dbl.boxSec_of`, `GlobalTheory.ThK.Dbl.boxSecX_of` (`Development/WeilBound/ThetaLifts/LatticeBasics/BoxSec.lean:47-69`) — STATEMENT-READ.
- `GlobalTheory.ThK.Dbl.sec_cont_law` (`Development/WeilBound/ThetaLifts/LatticeBasics/SecLaw.lean:35-44`) — PROOF-READ (full 10-line theorem read).
- `GlobalTheory.ThK.Dbl.Box.Gau`, `GlobalTheory.ThK.Dbl.Box.gau_of`, `GlobalTheory.ThK.Dbl.Box.opp` (`Development/WeilBound/ThetaLifts/LatticeBasics/BoxFinA.lean:13-77`) — PROOF-READ.
- `GlobalTheory.ThK.Dbl.Box.DP`, `GlobalTheory.ThK.Dbl.Box.D`, `GlobalTheory.ThK.Dbl.Box.hasD`, `GlobalTheory.ThK.Dbl.Box.Imp.inter`, `GlobalTheory.ThK.Dbl.Box.exists_D_fin` (`Development/WeilBound/ThetaLifts/LatticeBasics/BoxFinB.lean:1-193`) — PROOF-READ.
- `GlobalTheory.ThK.Dbl.Box.kfin`, `GlobalTheory.ThK.Dbl.Box.vac_kfin` (`Development/WeilBound/ThetaLifts/LatticeBasics/BoxFinC.lean:1-126`) — PROOF-READ; `GlobalTheory.ThK.Dbl.Box.D_box`, `GlobalTheory.ThK.Dbl.Box.box_kfin` (`BoxFinC.lean:127-224`) — STATEMENT-READ.
- `GlobalTheory.ThK.Dbl.FinLevel`, `GlobalTheory.ThK.Dbl.finLevel` (`SecondFromFirstStatement.lean:17-25`, `FinLevel.lean:112-136`) — STATEMENT-READ.
- `GlobalTheory.ThK.Dbl.Box.Gs.gau` (`BoxFinV.lean:125-147`) — STATEMENT-READ.
- `GlobalTheory.ThK.Dbl.eisContinues_of` (`EisCont.lean:67-106`), `GlobalTheory.ThK.Dbl.Box.sw_transl` (`SiegelWeilAnisoOf.lean:73-111`), `GlobalTheory.ThK.Dbl.mero_eq`, `GlobalTheory.ThK.Dbl.contAt_of_sphere`, `GlobalTheory.ThK.Dbl.IsEisCont.update`, `GlobalTheory.ThK.Dbl.swFull_of` (`SWFull.lean:13-112`), `GlobalTheory.ThK.Dbl.swFullX_of` (`NormZeta.lean:16-23`) — `swFullX_of`, `swFull_of`, `mero_eq` PROOF-READ (`mero_eq` 15 lines in `db_sigs.txt`), others STATEMENT-READ.

### Helper Lemma P4.S7.R17.L3 (`res:P4.S7.R17.L3`)
- `GlobalTheory.ThK.Dbl.kpair_cont` (`Development/WeilBound/ThetaLifts/LatticeBasics/ContinuousFlat.lean:46-96`) — PROOF-READ.
- `GlobalTheory.ThK.Dbl.NormZeta` (`Development/WeilBound/ThetaLifts/LatticeBasics/HodgeTateFromSandwich.lean:55-63`) — STATEMENT-READ.
- `GlobalTheory.ThK.Dbl.inv_scale`, `GlobalTheory.ThK.Dbl.normZeta_of` (`Development/WeilBound/ThetaLifts/LatticeBasics/NormZeta.lean:24-94`) — PROOF-READ.
- `GlobalTheory.ThK.Dbl.unfold0` (`Development/WeilBound/ThetaLifts/LatticeBasics/Unfold0.lean:72-93`) — STATEMENT-READ.
- `GlobalTheory.ThK.Dbl.An.ident`, `GlobalTheory.ThK.Dbl.An.far_right`, `GlobalTheory.ThK.Dbl.An.at_value` (`Development/WeilBound/ThetaLifts/LatticeBasics/FarRight.lean:34-64`) — PROOF-READ (`6`, `10`, and `15` lines all read in full).

### Helper Lemma P4.S7.R17.L4 (`res:P4.S7.R17.L4`)
- `GlobalTheory.ThK.Dbl.RealInv`, `BadFactor` (`Development/WeilBound/ThetaLifts/LatticeBasics/HodgeTateFromSandwich.lean:86-101`) — STATEMENT-READ.
- `GlobalTheory.ThK.Dbl.Dense.exists_fixed`, `GlobalTheory.ThK.Dbl.Dense.vacSp_fin`, `GlobalTheory.ThK.Dbl.Dense.vacSp_map`, `GlobalTheory.ThK.Dbl.Dense.pol_finite`, `GlobalTheory.ThK.Dbl.realInv_of` (`Development/WeilBound/ThetaLifts/LatticeBasics/RealInv.lean:18-34, 78-191`) — `exists_fixed`, `realInv_of` PROOF-READ; `vacSp_fin`, `vacSp_map`, `pol_finite` STATEMENT-READ.
- `GlobalTheory.ThK.Dbl.Vf2.presD_of`, `GlobalTheory.ThK.Dbl.vacFix2` (`Development/WeilBound/ThetaLifts/LatticeBasics/PresDOf.lean:16-127`) — PROOF-READ (full file read).
- `GlobalTheory.ThK.Dbl.Bmp.near_UA`, `GlobalTheory.ThK.Dbl.Bmp.exists_level`, `GlobalTheory.ThK.Dbl.Bmp.ind_mem`, `GlobalTheory.ThK.Dbl.bump` (`Development/WeilBound/ThetaLifts/LatticeBasics/NearUnits.lean:30-189`) — PROOF-READ (`exists_level`, `ind_mem`, `bump` full bodies read; `near_UA` lines 65-71 read).
- `GlobalTheory.ThK.Dbl.Bmp.dich` (`Development/WeilBound/ThetaLifts/LatticeBasics/MemLam.lean:125-211`) — STATEMENT-READ.
- `GlobalTheory.ThK.Dbl.Bad.orth`, `GlobalTheory.ThK.Dbl.Bad.fix_of_parts`, `GlobalTheory.ThK.Dbl.Bad.prj_eq`, `GlobalTheory.ThK.Dbl.Bad.cont_emb`, `GlobalTheory.ThK.Dbl.Bad.law`, `GlobalTheory.ThK.Dbl.Bad.at_emb`, `GlobalTheory.ThK.Dbl.Bad.int_all`, `GlobalTheory.ThK.Dbl.badFactor_of` (`Development/WeilBound/ThetaLifts/LatticeBasics/BadFactor.lean:22-192`) — PROOF-READ (lines 55-192 full read; `orth`, `fix_of_parts` STATEMENT-READ).
- `GlobalTheory.ThK.Dbl.Bad.sq_ne` (`SchrUnit.lean:19-31`) — PROOF-READ (13 lines read in full).
- `GlobalTheory.ThK.Dbl.Bad.emb_mem`, `GlobalTheory.ThK.Dbl.Bad.loc_iwa` (`CommuteTheta.lean:104-117, 184-215`) — `emb_mem` PROOF-READ (14 lines read in full); `loc_iwa` STATEMENT-READ.

### Helper Lemma P4.S7.R17.L5 (`res:P4.S7.R17.L5`)
- `GlobalTheory.ThK.Dbl.LocMeas`, `EulerProd`, `LocUnr`, `locD`, `DProd` (`Development/WeilBound/ThetaLifts/LatticeBasics/HodgeTateFromSandwich.lean:51-85, 102-106`) — STATEMENT-READ.
- `GlobalTheory.ThK.Dbl.Euler.isOpen_int`, `GlobalTheory.ThK.Dbl.Euler.isCompact_int`, `GlobalTheory.ThK.Dbl.locMeas` (`LocMeas.lean:14-88`) — `isCompact_int`, `locMeas` PROOF-READ (lines 68-88); `isOpen_int` STATEMENT-READ.
- `GlobalTheory.ThK.Dbl.Euler.factor`, `GlobalTheory.ThK.Dbl.Euler.step`, `GlobalTheory.ThK.Dbl.eulerProd` (`EulerA.lean:25-88`, `EulerProd.lean:174-226`) — STATEMENT-READ.
- `GlobalTheory.ThK.Dbl.locUnr_of` (`LocUnr.lean:31-34`) — PROOF-READ (4-line theorem read in full).
- `GlobalTheory.ThK.Dbl.euler_half`, `GlobalTheory.ThK.Dbl.dProd` (`EulerHalf.lean:11-60`) — `dProd` PROOF-READ (11 lines read in full); `euler_half` STATEMENT-READ.

### Helper Lemma P4.S7.R17.L6 (`res:P4.S7.R17.L6`)
- `GlobalTheory.ThK.Dbl.conv_of_cpt`, `I_lin`, `pol_sch`, `int_right`, `I_act`, `I_aug`, `toSo_of` (`Development/WeilBound/ThetaLifts/LatticeBasics/ConvOfCpt.lean:16-129`) — PROOF-READ (full file read).
- `GlobalTheory.ThK.Dbl.SchToPol`, `LeviEx` (`Development/WeilBound/ThetaLifts/LatticeBasics/SchToPol.lean:12-15, 25-28`) — STATEMENT-READ.
- `PositivityTheory.ThKG.PolDense`, `PositivityTheory.ThKG.LeviEx` (`Development/WeilBound/ThetaLifts/ConeHypotheses/PolDense.lean:12-21`) — STATEMENT-READ.
- `GlobalTheory.ThK.Dbl.Dense.trace_symp`, `GlobalTheory.ThK.Dbl.Dense.eq_of_piInf`, `GlobalTheory.ThK.Dbl.Dense.exists_isGauss`, `GlobalTheory.ThK.Dbl.Dense.pol_dense`, `GlobalTheory.ThK.Dbl.schToPol_of` (`ExistsIsGauss.lean:1-196`) — PROOF-READ (`lines 1-105` and `155-160`, others STATEMENT-READ).
- `GlobalTheory.ThK.Dbl.polDense` (`Development/WeilBound/ThetaLifts/LatticeBasics/PolDense.lean:11-36`) — STATEMENT-READ.
- `GlobalTheory.ThK.Dbl.exists_conj`, `leviEx` (`Development/WeilBound/ThetaLifts/LatticeBasics/LeviEx.lean:11-96`) — PROOF-READ (full file read).
- `PositivityTheory.ThKG.Leaves.nz_move` (`Development/WeilBound/ThetaLifts/ConeHypotheses/CtSmallCone.lean:59-85`) — PROOF-READ.

### Proposition P4.S7.R17 (`res:P4.S7.R17`)
- `GlobalTheory.ThK.Dbl.NonZeroBot` (`Development/WeilBound/ThetaLifts/LatticeBasics/PairsStable.lean:136-139`) — STATEMENT-READ.
- `GlobalTheory.ThK.NonZeroAn` (`Development/AbelianVarietyTheory/Definitions/Divisors/CTSmallCone.lean:229-233`) — STATEMENT-READ.
- `GlobalTheory.ThK.Dbl.eq_zero_of_right`, `hasProd_off`, `pair_ne_zero`, `nonZeroBottom_of_doubling_integral` (`Development/WeilBound/ThetaLifts/LatticeBasics/BotAsm.lean:18-147`) — PROOF-READ (`lines 48-147` read in full; `eq_zero_of_right` lines 18-36 read).
- `GlobalTheory.ThK.Dbl.pairV`, `pairV'`, `split_zero`, `big_of`, `small_of`, `nonZeroAn_of` (`Development/WeilBound/ThetaLifts/LatticeBasics/NonZero.lean:1-110`) — PROOF-READ (full file read).
- `PositivityTheory.ThKG.Leaves.nzV` (`Development/WeilBound/ThetaLifts/ConeHypotheses/CtSmallCone.lean:138-153`) — PROOF-READ.
- `PositivityTheory.ThKG.KeyB`, `PositivityTheory.ThKG.keyB_of` (`Development/WeilBound/ThetaLifts/ConeHypotheses/KeyAOf.lean:23-71`) — PROOF-READ (audited to verify independence from `P4.S7.R10` / `P4.S7.R11`).

### Proposition P4.S7.R04 (`res:P4.S7.R04`)
- `GlobalTheory.ThK.Dbl.PairsStable`, `PairsIrr`, `HermLine` (`Development/WeilBound/ThetaLifts/LatticeBasics/PairsStable.lean:103-120`) — STATEMENT-READ.
- `GlobalTheory.ThK.Dbl.cptAll_of`, `Cpt.rapid`, `Cpt.eq_zero` (`Development/WeilBound/ThetaLifts/LatticeBasics/FdEqZero.lean:28-52, 98-123`) — `Cpt.rapid`, `Cpt.eq_zero` PROOF-READ (`7` and `14` lines read); `cptAll_of` STATEMENT-READ.
- `GlobalTheory.ThK.Dbl.Herm.cpt_sig`, `GlobalTheory.ThK.Dbl.Herm.kInt`, `GlobalTheory.ThK.Dbl.Herm.kInt_open`, `GlobalTheory.ThK.Dbl.cptOpen`, `GlobalTheory.ThK.Dbl.hermLine_of'` (`Development/WeilBound/ThetaLifts/LatticeBasics/HermCpt.lean:23-208`) — PROOF-READ (`lines 58-208` read in full; `cpt_sig` STATEMENT-READ).
- `GlobalTheory.ThK.Dbl.pairsStable`, `pairsIrr` (`Development/WeilBound/ThetaLifts/LatticeBasics/PairsFin.lean:9-13`) — PROOF-READ (short wrappers).
- `GlobalTheory.ThK.Dbl.Prs.cartan_one`, `GlobalTheory.ThK.Dbl.Prs.rank_SB_le`, `GlobalTheory.ThK.Dbl.Prs.comm_theta`, `GlobalTheory.ThK.Dbl.Prs.irr_inf`, `GlobalTheory.ThK.Dbl.Prs.fill`, `GlobalTheory.ThK.Dbl.Prs.pairs_lin`, `GlobalTheory.ThK.Dbl.pairsStable_of`, `GlobalTheory.ThK.Dbl.pairsIrr_of` (`Development/WeilBound/ThetaLifts/LatticeBasics/PairsB.lean:67-213`) — PROOF-READ (`lines 103-213` read in full; `rank_SB_le`, `cartan_one` STATEMENT-READ).
- `GlobalTheory.ThK.Dbl.Prs.polMatch_big` (`PairsL.lean:203-209`) — PROOF-READ (7 lines read in full).
- `GlobalTheory.ThK.Dbl.Dens.exists_tmul_mem` (`PairsD.lean:141-252`), `GlobalTheory.ThK.Dbl.polFin` (`PolFin.lean:15-45`) — STATEMENT-READ.
- `GlobalTheory.ThK.Dbl.Herm.ode_zero`, `GlobalTheory.ThK.Dbl.Herm.exists_stable`, `GlobalTheory.ThK.Dbl.Herm.exists_vac` (`HermRank.lean:14-123`), `GlobalTheory.ThK.Dbl.Herm.rank_polData` (`RankPolData.lean:29-44`) — `ode_zero`, `exists_stable` PROOF-READ (`11` and `13` lines read in full); `exists_vac`, `rank_polData` STATEMENT-READ.
- `GlobalTheory.ThK.Dbl.Herm.exists_rep`, `GlobalTheory.ThK.Dbl.Herm.exists_eigen` (`HermAbs.lean:12-77`) — PROOF-READ (`exists_rep` 10 lines + `exists_eigen` lines 28-77 read in full).
- `GlobalTheory.ThK.Dbl.Herm.fin_orbit`, `GlobalTheory.ThK.Dbl.Herm.line` (`FinOrbit.lean:12-102`) — PROOF-READ (`line` lines 38-102 read in full; `fin_orbit` STATEMENT-READ).

### Proposition P4.S7.R05 (`res:P4.S7.R05`)
- `GlobalTheory.ThK.Dbl.CoefLine` (`Development/WeilBound/ThetaLifts/LatticeBasics/PairsStable.lean:121-130`) — STATEMENT-READ.
- `GlobalTheory.ThK.Dbl.coefLine_of` (`Development/WeilBound/ThetaLifts/LatticeBasics/CoefLine.lean:13-62`) — PROOF-READ (full file read).
- `GlobalTheory.ThK.Dbl.I_right`, `I_inv` (`Development/WeilBound/ThetaLifts/LatticeBasics/ContinuousFlat.lean:97-105`) — PROOF-READ.

### Theorem P4.S7.R06 (`res:P4.S7.R06`)
- `GlobalTheory.ThK.PolZero` (`Development/AbelianVarietyTheory/Definitions/Divisors/CTSmallCone.lean:313-316`) — STATEMENT-READ.
- `GlobalTheory.ThK.Dbl.I_left`, `swap_bdd`, `int_th`, `polZero_of` (`Development/WeilBound/ThetaLifts/LatticeBasics/PolZero.lean:14-110`) — PROOF-READ (full file read).
- `GlobalTheory.ThK.Dbl.fd_eq_zero` (`Development/WeilBound/ThetaLifts/LatticeBasics/FdEqZero.lean:60-69`) — PROOF-READ (10 lines read in full).

### Proposition P4.S7.R03 (`res:P4.S7.R03`) & Remark `res:P4.S7.R03.discharge`
- `GlobalTheory.ThK.Dbl.GoodNe`, `ThConst` (`Development/WeilBound/ThetaLifts/LatticeBasics/PairsStable.lean:87-90, 96-102`) — STATEMENT-READ.
- `GlobalTheory.ThK.Dbl.nonempty_emb_of_splitsFully`, `nu_pow_ne_one`, `goodNe` (`Development/WeilBound/ThetaLifts/LatticeBasics/GoodNe.lean:20-63`) — PROOF-READ (full file read).
- `GlobalTheory.CMSplitValue.not_isOfFinOrder_val_of_tame`, `GlobalTheory.CMSplitValue.not_isOfFinOrder_val` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/HeckeValueNotFiniteOrder.lean:20-115`) — PROOF-READ (full file read).
- `GlobalTheory.ThK.Dbl.thConst_of'` (`Development/WeilBound/ThetaLifts/LatticeBasics/ThConstFin.lean:13-16`) — PROOF-READ.
- `GlobalTheory.ThK.Dbl.TC.const_of`, `TC.exists_maps`, `thConst_of` (`Development/WeilBound/ThetaLifts/LatticeBasics/ThConst.lean:22-169`) — PROOF-READ (full file read).
- `GlobalTheory.ThK.Dbl.TC.exists_fac`, `TC.th_right`, `TC.exists_form`, `TC.Ker.cont` (`Development/WeilBound/ThetaLifts/LatticeBasics/ThConstAn.lean:56-117`) — `exists_fac`, `th_right`, `Ker.cont` PROOF-READ (`6`, `7`, and `15` lines read); `exists_form` STATEMENT-READ.
- `GlobalTheory.ThK.Dbl.TC.loc_op`, `TC.pm_fin` (`Development/WeilBound/ThetaLifts/LatticeBasics/ThConstMatch.lean:94-150`) — STATEMENT-READ.
- `GlobalTheory.ThK.Dbl.TC.inv_loc` (`Development/WeilBound/ThetaLifts/LatticeBasics/ThConstInv.lean:21-153`) — PROOF-READ (full file read).
- `GlobalTheory.ThK.Dbl.TC.boxL_ker`, `TC.mem_range_boxL`, `TC.locBil` (`Development/WeilBound/ThetaLifts/LatticeBasics/ThConstLoc.lean:22-152`) — PROOF-READ (`locBil` lines 73-152 and `boxL_ker` read in full; `mem_range_boxL` STATEMENT-READ).
- `PositivityTheory.ThKR.polynomial_vanishing_of_compactness` (`Development/WeilBound/ThetaLifts/Reductions/TopPolarZero/PolZero.lean:35-46`) — PROOF-READ (12 lines read in full).

---

## Sketch vs Lean Disagreements (and Resolutions)

1. **`P4.S7.R17` wrong `LocUnr` root**: `P4.S7.R17.lean_roots` in `results_part4.jsonl` listed `UpperTheory.V.Z.Inf.LocUnr` (the $\GL_{\mathsf n}$ predicate), whereas `BotAsm.lean:88` actually invokes `GlobalTheory.ThK.Dbl.LocUnr` (`locUnr_of` in `LocUnr.lean:31-34`, unitary groups at unramified places, proved in \cref{res:P4.S3.R13b}). `P4_S7_b.tex` follows Lean (`\cref{res:P4.S7.R17.L5}`~(c)).
2. **`P4.S7.R17` Split REQUIRED + `SplitEx` resolution + `P4.S7.R17`(c) avoids forward dependency**: As required by `Split REQUIRED`, the six major prerequisite results (`Stab2Cpt`/`HgtEx`/`HgtInt`, `DblW`/`DblX`/`BoxSec`/`BoxSecX`/`SWFull`/`SWFullX`, `kpair_cont`/`NormZeta`, `RealInv`/`BadFactor`, `LocMeas`/`EulerProd`/`LocUnr`/`DProd`, `toSo_of`/`SchToPol`/`PolDense`/`LeviEx`) are formulated and proved as numbered Lemmas `\ref{res:P4.S7.R17.L1}`--`\ref{res:P4.S7.R17.L6}` before `\ref{res:P4.S7.R17}`. In part~(c), `PositivityTheory.ThKG.Leaves.nzV` (`CtSmallCone.lean:138-153`) calls the second clause of `KeyB` (`P4.S7.R11`, later in file order); reading `KeyAOf.lean:61-70` shows that clause uses only the inductive hypothesis below level $p+q$, `TowerB` (`P4.S7.R07`), `EvZero` (`P4.S7.R08`), `CTBigZero` (`P4.S7.R08`), `LeviEx` (`R17.L6`(c)), and `nz_move` (`R17.L6`(b)(iii)), so `P4.S7.R17`(c) reconstructs the argument directly from those earlier results with no forward reference. Also `SplitEx` in the JSONL note corresponds to constant-term splitting existence and uniqueness in \cref{res:P4.S7.R08}.
3. **`P4.S7.R04` bundles `PairsStable` and `PairsIrr`**: `P4.S7.R04.lean_roots` includes `PairsStable` (`pairsStable`) and `PairsIrr` (`pairsIrr`), neither of which appeared in an earlier unit; they are stated and proved as parts~(a) and~(b) of `\ref{res:P4.S7.R04}`, feeding directly into part~(c) (`HermLine`). Note also that in `HermAbs.lean:58-64`, the Riesz map $T_w:U\to\mathrm{orb}_{K_{\mathrm{int}}}(w)$ is composed with $L\in\Hom_{K_{\mathrm{int}}}(\mathrm{orb}_{K_{\mathrm{int}}}([f]),U)$ to map back into $U$, placing $T_w(L(z))\in Z\cap Z^\perp=\{0\}$.
4. **`P4.S7.R05` general $\Psi\in\mathcal P(B,M')$**: The sketch wrote "polynomial $\Psi$" and wrote `\|\mathrm{th}'(... )(\Psi)\|`; Lean's `CoefLine` (`PairsStable.lean:121-130`, `CoefLine.lean:13-62`) quantifies over all $\Psi\in\mathcal P(B,M')$ (`PolData B G.M'`) and evaluates $\mathrm{th}_{\Weil',\mu,D}(f;\Psi)(g)$ in $L^2(D_{M'},\mu_{M'})$. `P4_S7_b.tex` states the exact Lean form.
5. **`P4.S7.R06` wrong `int_th` root + `NAMED HYPOTHESES: P4.S7.R03`**: Index `lean_roots` listed `GlobalTheory.EvenTheta.int_th`, whereas `PolZero.lean:91` uses `GlobalTheory.ThK.Dbl.int_th` (`PolZero.lean:27-43`). Per the `NAMED HYPOTHESES` convention and file order (`P4.S7.R06` at index 46, `P4.S7.R03` at index 47), `P4.S7.R06` states the constancy property of `P4.S7.R03` explicitly as a hypothesis, and Remark `\ref{res:P4.S7.R03.discharge}` after `P4.S7.R03` records its unconditional discharge.
6. **`P4.S7.R03` does NOT assume $p=q=0$ and swaps root order**: The JSONL sketch described `P4.S7.R03` as "(definite case) ... For $p=q=0$" and placed `PositivityTheory.ThKR.polynomial_vanishing_of_compactness` as the first root. In Lean, `polynomial_vanishing_of_compactness` (`Development/WeilBound/ThetaLifts/Reductions/TopPolarZero/PolZero.lean:35-46`) is actually the assembly combining `R04`, `R05`, and `R03` (`thConst_of'`) to prove `PolZero` (`R06`); the true root of `P4.S7.R03` is `GlobalTheory.ThK.Dbl.ThConst` (`thConst_of'`, `thConst_of`), together with `GoodNe` (`goodNe`) as part~(a). Crucially, `ThConst` holds for **all** admissible matched triples (whenever $I_{s,t}(y)$ is rapidly decreasing for all $y\in\mathcal M_o$), using only $2\le a$ and $2\le a'$ from admissibility and never assuming $p=q=0$. Consequently `P4.S7.R03` does not depend on `R04`, `R05`, or `R06` in the paper. Moreover, inside `ThConst.lean:154-168`, `(V,V',C')` uses $(\chi_1,\chi_2)=(\beta,\alpha)$ ($\chi_1/\chi_2=\nu^{-1}$) and `(V',V,C)` uses $(\chi_1,\chi_2)=(\alpha,\beta)$ ($\chi_1/\chi_2=\nu$), matching `pairV` and `pairV'`.

---

## Extra Dependencies Used (beyond listed JSONL `deps`, all strictly earlier in file order)

All referenced external results lie at indices `0..42` of `blueprint/results_part4.jsonl`, strictly preceding `P4.S7.R17` (index `43`), or among the local helper lemmas `P4.S7.R17.L1`--`L6`. The external units referenced in `P4_S7_b.tex` beyond the union of listed JSONL `deps` of `{P4.S7.R17, P4.S7.R04, P4.S7.R05, P4.S7.R06, P4.S7.R03}` are:
- `P4.S1.R01` (`Base`, `Base.IsGood`, $\psi$, $(\mathrm{emb}_w)_w$, $P$, $(\tau_v)_{v\in P}$, $v_1$, $\tau_1$),
- `P4.S1.R02` (`Plane`, `Plane.IsAdapted`, Gram matrices, lattices, Cartan involutions, adapted hyperbolic planes),
- `P4.S1.R03` (local Schwartz--Bruhat spaces, vacuum vectors, split-place linear models, local/global Weil representations),
- `P4.S1.R04` (theta kernels $\theta_\Weil$, left rational invariance, right-left equivariance),
- `P4.S1.R05` (`WeilConv`, `ICont`, `FinVolU`, Siegel reduction / compact quotient at rank $0$, unimodularity, continuity/boundedness),
- `P4.S1.R06` (`S_{o,v_1}`, $S_o(B,M')$, sequential continuity of $I'$),
- `P4.S2.R01` (`G_2(Y)`, $P_Y$, $\iota_Y$, maximal compact stabilisers, height functions, sections),
- `P4.S3.R01` (doubled Siegel--Weil splitting data axioms in `R17.L2`),
- `P4.S6.R01` (`Geo`, `Chars`, `IsTriple`, `IsMatched`, `PolMatch`),
- `P4.S6.R04` (`RealMaps`, archimedean matching & irreducibility in `R17` and `R04`),
- `P4.S7.R07` (`TowerA`, `TowerB`, re-framing $\tilde G$, used in `R17.L6` and `R17`).

In addition, within the chunk, several references appear on units whose individual `deps` entry omits them though another unit in the chunk lists them: `P4.S2.R06` (listed on `R05`; also cited in `R17.L2`, `R17.L3`), `P4.S6.R07` (listed on `R04`, `R03`; also cited in `R17.L6`, `R17`, `R05`, `R06`), `P4.S6.R08` (listed on `R03`; also cited in `R17.L6`, `R04`, `R06`), and `P4.S6.R09` (listed on `R04`, `R03`).

---

## STATEMENT PASS (`P4.S7.R17` and `P4.S7.R06`, tagged `Ready C`; plus global notation check for `R17.L1`--`L6`, `R04`, `R05`, `R03`)

| Lean identifier | Unfolded mathematical meaning in `P4_S7_b.tex` |
|---|---|
| `IsTriple B G X om om'` | Admissible complementary triple $(B,G,X,\Weil,\Weil')$ (`P4.S6.R01`) |
| `IsMatched B G X om om' R Rf` | Locally matched complementary triple $(B,G,X,\Weil,\Weil',R,R_f)$ (`P4.S6.R01`, `P4.S6.R07`) |
| `PolData B M`, `G.M'.So B.ψ B.τ₁` | Polynomial Fock tensor space $\mathcal P(B,M)$ and full-rank-support subspace $S_o(B,M')$ (`P4.S1.R06`) |
| `G.M.I om Φ`, `G.M'.I om' Φ'` | Theta integrals $I(\Phi)$ and $I'(\Phi')$ on $\U(W)(\A_F)$ |
| `pairs B G X R Rf`, `comb G om om' s t y` | Matched pair space $\mathcal M_o(B,G,X,R,R_f)$ and linear combination $I_{s,t}(y)=s I(y_1)+t I'(y_2)$ |
| `pet μ D`, `th om' μ D`, `G.M'.μ`, `G.M'.dom` | Quotient Petersson pairing $\langle\cdot,\cdot\rangle_{\mu,D}$, theta lift $\mathrm{th}_{\Weil',\mu,D}$, and model measure/domain $(\mu_{M'},D_{M'})$ |
| `Below (G.p + G.q)` | Explicit inductive non-vanishing hypothesis below Witt sum $p+q$ stated in `P4.S7.R17`~(c) |
| `NonZeroBot`, `NonZeroAn`, `Leaves.nzV` | Parts~(a), (b), and~(c) of `P4.S7.R17` |
| `Stab2Cpt`, `HgtEx`, `HgtInt` | Lemma `res:P4.S7.R17.L1`~(a), (b), (c) |
| `DblW`/`DblX`, `BoxSec`/`BoxSecX`, `SWFull`/`SWFullX` | Lemma `res:P4.S7.R17.L2`~(a), (b), (c) |
| `kpair_cont`, `NormZeta` | Lemma `res:P4.S7.R17.L3`~(a), (b) |
| `RealInv`, `BadFactor` | Lemma `res:P4.S7.R17.L4`~(a), (b) |
| `LocMeas`, `EulerProd`, `LocUnr`, `DProd` | Lemma `res:P4.S7.R17.L5`~(a), (b), (c), (d) |
| `ToSo`, `PolDense`/`SchToPol`/`nz_move`, `LeviEx` | Lemma `res:P4.S7.R17.L6`~(a), (b), (c) |
| `PairsStable`, `PairsIrr`, `HermLine` | Proposition `res:P4.S7.R04`~(a), (b), (c) |
| `CoefLine` | Proposition `res:P4.S7.R05` |
| `PolZero` | Theorem `res:P4.S7.R06`, with `ThConst` hypothesis unfolded explicitly inside the statement |
| `GoodNe`, `ThConst` | Proposition `res:P4.S7.R03`~(a), (b) |

No Lean identifier, backtick, or census label appears in any printed statement or running prose (Lean names appear solely in `\Lean{...}` lines and `\LeanRef{...}` pointers).

---

## DELEGATED TO THE FORMALIZATION (65 unique routine verifications of kind (c))

1. `GlobalTheory.ThK.Dbl.St.cartan_bound` — STATEMENT-READ; unit-sphere minimum of a positive-definite quadratic form bounds matrix entries of complex unitary elements commuting with the Cartan involution.
2. `GlobalTheory.ThK.Dbl.cartan_bound2` — PROOF-READ; doubling a positive-definite Cartan pair $(M_w,\theta_w)$ via $\mathrm{diag}(M_w,M_w)$ and $\mathrm{diag}(\theta_w,-\theta_w)$ yields entry bounds on the doubled unitary group.
3. `GlobalTheory.ThK.Dbl.St.fin_bound` — STATEMENT-READ; evaluating finite-adele matrices preserving $\widehat{L_Y}$ on standard basis vectors traps their entries in compact subsets.
4. `GlobalTheory.ThK.Dbl.St.isCompact_of_units` — STATEMENT-READ; a closed subgroup of units mapped with its inverse into a compact set of a $T_2$ topological monoid is compact.
5. `GlobalTheory.ThK.Dbl.Hgt.graph_alg` — PROOF-READ; direct matrix-adjugate algebra expressing $(\det T\cdot\overline{\det T})g^{\pm 1}$ on unitary matrices.
6. `GlobalTheory.ThK.Dbl.Hgt.integrable_of_count` — STATEMENT-READ; geometric dyadic-shell measure decay $\mu\{\mathsf a\ge 2^{-j}\}\le C b_0^j$ with bounded $\mathsf a\le R_0$ implies $\mu$-integrability of $\mathsf a^t$ for $2^{-t}b_0<1$.
7. `GlobalTheory.ThK.Dbl.rat_equiv` — STATEMENT-READ; finite-rank $F$-linear dimension check transporting rational Darboux coordinates on $M_{\mathsf n\times\mathsf d}(E)$ to $F^{\mathsf n\mathsf d}\times F^{\mathsf n\mathsf d}$.
8. `GlobalTheory.ThK.Dbl.sec_cont_law` — PROOF-READ; continuity and parabolic scaling exponent $(\mathsf n-\mathsf d)/2+\mathsf d/2$ from doubled Weil axioms and Tate modulus normalisation.
9. `GlobalTheory.ThK.Dbl.Box.D_box` — STATEMENT-READ; Leibniz product rule for the infinitesimal Heisenberg derivative acting on box tensor products.
10. `GlobalTheory.ThK.Dbl.IsEisCont.update` — STATEMENT-READ; updating a continued Eisenstein family at a removable-singularity point $s_0$ preserves domain openness, regularity, and holomorphy away from $s_0$.
11. `GlobalTheory.ThK.Dbl.mero_eq` — PROOF-READ; identity principle extending equality between a meromorphic function continuous at $s_0$ and a holomorphic function from a right half-plane to a connected open set.
12. `GlobalTheory.ThK.Dbl.contAt_of_sphere` — STATEMENT-READ; joint continuity on $\C\times X$ at $(s_0,x_0)$ from Cauchy estimates / maximum modulus on a small circle around $s_0$.
13. `GlobalTheory.ThK.Dbl.cptAll_of` — STATEMENT-READ; extracting compact fundamental set, finite quotient volume, and boundedness of continuous invariant functions when Siegel rank is $0$ (\cref{res:P4.S1.R05}).
14. `GlobalTheory.ThK.Dbl.An.ident` — PROOF-READ; identity principle for holomorphic functions agreeing on a right half-plane of an open connected domain.
15. `GlobalTheory.ThK.Dbl.An.far_right` — PROOF-READ; Fubini interchange on $D\times G$ for bounded continuous functions against an integrable kernel.
16. `GlobalTheory.ThK.Dbl.inv_scale` — PROOF-READ; change of variables $g\mapsto g^{-1}$ under a right Haar measure via the non-zero Haar scalar factor.
17. `GlobalTheory.ThK.Dbl.An.at_value` — PROOF-READ; Fubini interchange on the product of two finite-volume compact quotients against conjugate theta series.
18. `GlobalTheory.ThK.Dbl.Dense.exists_fixed` — PROOF-READ; elementary orthogonal projection of $f\in N$ away from $N\cap\ker p_\infty$ inside $L^2$, uniquely characterised by $p_\infty$ and $L^2$-norm.
19. `GlobalTheory.ThK.Dbl.Bmp.near_UA` — STATEMENT-READ; continuity of the split-place section pulls open integral stabilisers back into congruence neighbourhoods of $1$ in $\GL_{\mathsf n}(F_v)$.
20. `GlobalTheory.ThK.Dbl.Bmp.exists_level` — PROOF-READ; extracting a non-zero non-unit element $a_v\in\fp_v$ whose principal congruence ball satisfies any open neighbourhood property at $(1,1)$.
21. `GlobalTheory.ThK.Dbl.Bmp.ind_mem` — PROOF-READ; congruence-coset indicator functions belong to the Schwartz--Bruhat space $\mathcal S(M_{\mathsf n\times\mathsf d}(F_v))$.
22. `GlobalTheory.ThK.Dbl.Bad.orth` — STATEMENT-READ; unitary orthogonality kills $\langle\Weil(g,1)\Phi,\Phi\rangle$ when $\Phi$ and $\Weil(g,1)\Phi$ have distinct eigenvalues for a common Heisenberg operator.
23. `GlobalTheory.ThK.Dbl.Bad.sq_ne` — PROOF-READ; the $L^2$-norm squared of a non-zero continuous Schwartz--Bruhat function against an additive Haar measure is non-zero.
24. `GlobalTheory.ThK.Dbl.Bad.fix_of_parts` — STATEMENT-READ; a function fixed separately by the archimedean component and each finite-place factor of $g\in\U(X)(\A_F)$ is fixed by $\Weil(g,1)$ via density of finite subsets.
25. `GlobalTheory.ThK.Dbl.Bad.emb_mem` — PROOF-READ; embedding an everywhere-integral definite unitary element $g$ as $\iota_X(g,1)$ lands inside the maximal compact stabiliser $K$.
26. `GlobalTheory.ThK.Dbl.Euler.isOpen_int` — STATEMENT-READ; continuity of adelic lattice generation proves openness of the $v$-integral stabiliser $K_v$ in $G_v$.
27. `GlobalTheory.ThK.Dbl.Euler.isCompact_int` — PROOF-READ; boundedness of matrix entries on $\widehat{L_Y}$ shows $K_v$ is a closed subset of a compact set, hence compact.
28. `GlobalTheory.ThK.Dbl.locMeas` — PROOF-READ; normalising Haar measure on $G_v$ by the positive finite volume of the compact open subgroup $K_v$ gives $\mu_v(K_v)=1$.
29. `GlobalTheory.ThK.Dbl.Euler.factor` — STATEMENT-READ; single-place Fubini disintegration separating the $G_v$-integral of $f_v$ from $\U(Y)(\A_F)^v$ when $f_v|_{K_v}\equiv 1$.
30. `GlobalTheory.ThK.Dbl.locUnr_of` — PROOF-READ; two-case split/inert reduction dispatching \cref{res:P4.S3.R13b} into the unitary unramified spherical identity predicate.
31. `GlobalTheory.ThK.Dbl.euler_half` — STATEMENT-READ; elementary bound $\abs{\log(1+x_v(z))}\le\tfrac32 N(v)^{-(2\sigma+1)}$ and Weierstrass $M$-test for local Euler factors on $\{\re z>0\}$.
32. `GlobalTheory.ThK.Dbl.I_lin` — PROOF-READ; $\C$-linearity of the convergent theta integral $I'$ via termwise linearity of $\theta_{\Weil'}$ and Haar integration.
33. `GlobalTheory.ThK.Dbl.I_act` — PROOF-READ; right invariance of Haar measure on $\U(V')(F)\backslash\U(V')(\A_F)$ gives $I'(\Weil'(g,1)\Phi)=I'(\Phi)$.
34. `GlobalTheory.ThK.Dbl.I_aug` — PROOF-READ; invariance of $I'$ under augmentation elements at a single finite place $v$ by pure-tensor linearity and left-factor equivariance.
35. `GlobalTheory.ThK.Dbl.exists_conj` — PROOF-READ; direct $P D P^{-1}$ block matrix conjugation identity verifying membership in $\U(W)(\A_F)$.
36. `GlobalTheory.ThK.Dbl.hasProd_off` — PROOF-READ; omitting the places above $T$ where $\chi_W$ is ramified does not change the partial Euler product of $\chi_W$ since ramified local factors equal $1$.
37. `GlobalTheory.ThK.Dbl.eq_zero_of_right` — STATEMENT-READ; logarithmic-coordinate map $w\mapsto e^{\re w}+i\im w$ identifies the complement of a discrete countable set in $\{\re z>0\}$ as connected open.
38. `GlobalTheory.ThK.Dbl.Cpt.rapid` — PROOF-READ; bounded continuous left-invariant functions on a quotient with bounded $\mathrm{qht}$ are rapidly decreasing.
39. `GlobalTheory.ThK.Dbl.cptOpen` — PROOF-READ; archimedean boundedness plus open integral congruence condition yields a compact open subgroup $K_{\mathrm{int}}\le\U(W)(\A_F)$.
40. `GlobalTheory.ThK.Dbl.Herm.cpt_sig` — STATEMENT-READ; positive/negative definite signature Gram matrix bounds all entries of complex unitary matrices.
41. `GlobalTheory.ThK.Dbl.Herm.kInt_open` — PROOF-READ; continuity of finite-adele matrix projections proves openness of the congruence subgroup $K_{\mathrm{int}}$.
42. `GlobalTheory.ThK.Dbl.Prs.cartan_one` — STATEMENT-READ; for signature $\sig{\mathsf d}{0}$, positivity of the Hermitian form forces the commuting Cartan involution to equal $I_{\mathsf d}$.
43. `GlobalTheory.ThK.Dbl.Prs.pairs_lin` — PROOF-READ; closure of $\mathcal M_o$ under vector-space linear combinations.
44. `GlobalTheory.ThK.Dbl.TC.pm_fin` — STATEMENT-READ; split-place linear model transport preserves $\mathcal P$ and polynomial matching under $\U(W)(F_v)$.
45. `GlobalTheory.ThK.Dbl.Prs.polMatch_big` — PROOF-READ; enlarging the witnessing finite place set from $T_0$ to any finite $T\supseteq T_0$ inside $\mathrm{Cl}_T$.
46. `GlobalTheory.ThK.Dbl.Prs.rank_SB_le` — STATEMENT-READ; Schwartz--Bruhat spaces on second-countable locally compact spaces are spanned by countably many compact-open indicators ($\dim_\C\le\aleph_0$).
47. `GlobalTheory.ThK.Dbl.Herm.ode_zero` — PROOF-READ; integrating-factor derivative computation showing solutions of $f'(ty)y=tc f(ty)$ with $f(0)=0$ vanish identically.
48. `GlobalTheory.ThK.Dbl.Herm.exists_stable` — PROOF-READ; the span of finite word iterates of a countable family of endomorphisms on a finite-dimensional space has dimension $\le\aleph_0$.
49. `GlobalTheory.ThK.Dbl.Herm.rank_polData` — STATEMENT-READ; tensoring a countable-dimensional polynomial space $\mathrm{Pol}(M')$ with $\mathcal S(\A_{F,f}^{a'(a+a')})$ has $\C$-dimension $\le\aleph_0$.
50. `GlobalTheory.ThK.Dbl.Cpt.eq_zero` — PROOF-READ; $L^2$-norm zero on a fundamental domain forces vanishing everywhere for a continuous left-invariant function.
51. `GlobalTheory.ThK.Dbl.Herm.exists_rep` — PROOF-READ; Riesz representation map $U\to Y$ for a sesquilinear form restricted to a finite-dimensional Hilbert subspace $Y\subset U$.
52. `GlobalTheory.ThK.Dbl.I_inv` — PROOF-READ; left $\U(W)(F)$-invariance of the theta integral $I(\Phi)$ inherited from theta kernels.
53. `GlobalTheory.ThK.Dbl.I_right` — PROOF-READ; right translation identity $I(\Phi)(hg)=I(\Weil(1,g)\Phi)(h)$ by associativity of the Weil action.
54. `GlobalTheory.ThK.Dbl.I_left` — PROOF-READ; left $\U(W)(F)$-invariance of theta integrals (used in `PolZero.lean`).
55. `GlobalTheory.ThK.Dbl.fd_eq_zero` — PROOF-READ; continuous left $\U(W)(F)$-invariant function vanishing a.e.\ on a measurable fundamental domain $D$ vanishes identically.
56. `GlobalTheory.ThK.Dbl.int_th` — PROOF-READ; Fubini interchange evaluating $\int_{D_{M'}}\mathrm{th}_{\Weil',\mu,D}(\varphi;\Psi)(g)\,d\mu_{M'}(g)=\langle\varphi,I'(\Psi)\rangle_{\mu,D}$ on compact quotients.
57. `GlobalTheory.ThK.Dbl.swap_bdd` — PROOF-READ; Fubini's theorem for a bounded continuous function on the product of two finite-measure spaces.
58. `GlobalTheory.ThK.Dbl.TC.exists_fac` — PROOF-READ; linear algebra quotient extension factoring $g$ through $f$ whenever $\ker f\subseteq\ker g$.
59. `GlobalTheory.ThK.Dbl.TC.loc_op` — STATEMENT-READ; split-place linear model intertwiner for the local action of $\U(W)(F_v)$ on Schwartz--Bruhat spaces and pure tensors.
60. `GlobalTheory.ThK.Dbl.TC.Ker.cont` — PROOF-READ; dominated convergence proves continuity of $g\mapsto\mathrm{th}_{\Weil_1,\mu,D}(\varphi;\Psi)(g)$ when $\varphi$ is rapidly decreasing and $\mu(D)<\infty$.
61. `GlobalTheory.ThK.Dbl.TC.exists_form` — STATEMENT-READ; sesquilinear pairing bookkeeping defining $L(\Phi_0,\Psi_0):=\mathrm{th}_{\Weil_1,\mu,D}(C_2(\Phi_0);\Psi_0)(g)$ via linear choice sections.
62. `GlobalTheory.ThK.Dbl.TC.th_right` — PROOF-READ; right-translation invariance of $\mu$ on $\U(W)(F)\backslash\U(W)(\A_F)$ gives $\mathrm{th}(\varphi(\cdot h);\Weil_1(1,h)\Psi)=\mathrm{th}(\varphi;\Psi)$.
63. `GlobalTheory.ThK.Dbl.TC.boxL_ker` — PROOF-READ; injectivity of the tensor product map $\mathcal S(A)\otimes_\C\mathcal S(B)\to\mathcal S(A\times B)$ via evaluation basis.
64. `GlobalTheory.ThK.Dbl.TC.mem_range_boxL` — STATEMENT-READ; locally constant compactly supported functions on $A\times B$ are finite sums of box products $f_i(a)g_i(b)$.
65. `PositivityTheory.ThKR.polynomial_vanishing_of_compactness` — PROOF-READ; direct 8-line assembly plugging \cref{res:P4.S7.R04}, \cref{res:P4.S7.R05}, and \cref{res:P4.S7.R03} (with `Cpt.rapid`) into \cref{res:P4.S7.R06} (`polZero_of`).

---

## Ledger entries

None. Every real mathematical argument in `P4.S7.R17.L1`--`L6`, `P4.S7.R17`, `P4.S7.R04`, `P4.S7.R05`, `P4.S7.R06`, and `P4.S7.R03` is reconstructed on the page from `PROOF-READ` Lean sources; no real argument has been left unverified or omitted.

---

## Build check

Compiled with `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P4_S7_b.tex" --name P4_S7_b`:
- Status: `OK` (`pages=21`, planned `~24.0` pages, strictly below the `~38`-page limit; `pdf=E:\Riemann Hypothesis\paper\tex\build\P4_S7_b\main.pdf`).
- Undefined control sequences: `0`.
- Multiply defined labels: `0`.
- Overfull `\hbox` > 10pt: `0` (`max 0pt`).
- Undefined references: `87` (all to earlier Part~IV units `res:P4.S1.*`, `res:P4.S2.*`, `res:P4.S3.*`, `res:P4.S6.*`, `res:P4.S7.*` outside this standalone chunk; every internal reference `res:P4.S7.R17.L1`--`L6`, `res:P4.S7.R17`, `res:P4.S7.R04`, `res:P4.S7.R05`, `res:P4.S7.R06`, `res:P4.S7.R03`, `res:P4.S7.R03.discharge`, `eq:P4.S7.R17.euler`, and `eq:P4.S7.R06.lam` resolves).
- All `104` `\Lean{...}` declarations (all unique) and all `74` `\LeanRef{...}` calls (`65` unique) were verified against `E:/Riemann Hypothesis/analysis/index/decls.sqlite` (`MISSING FROM SQLITE: 0`, `Total lint flags: 0`).

---

## REVIEW RESPONSES

Referee report: `E:/Riemann Hypothesis/paper/tex/reviews/P4_S7_b.review.md` (pre-repair build `P4_S7_b_ref`: `OK`, `pages=21`, `0` undefined control sequences).
All `0` blockers, `5` majors (`2` wrong statements + `3` deviating statements), and `6` minor issues identified in the referee pass were repaired in place in `E:/Riemann Hypothesis/paper/tex/sections/P4_S7_b.tex`:

1. **`P4.S7.R17.L1`**: Clarified in~(c) that integrability holds for any height $\mathsf a$ relative to $K$, any diagonal homomorphism $\iota_Y$, and any Haar measure $\mu$ (`HgtInt`); replaced C.1 reserved letters ($k\to\varkappa$, $t,t_0\to\tau,\tau_0$, $x\to\varsigma_0$, $b_w\to\beta_w$, $b_0\to\beta_0$, $j\to\ell$).
2. **`P4.S7.R17.L2` (WRONG statement fixed)**: Fixed~(c) (`SWFull`/`SWFullX`) where $\hat E$ was erroneously described as matching the flat section $\mathsf a^{s-s_0}\varphi_W$ instead of the Eisenstein series $\sum_{\gamma\in P_W(F)\backslash G_2(W)(F)}\mathsf a(\gamma\,\cdot)^{s-s_0}\varphi_W(\gamma\,\cdot)$ on $\{\re s>\tau_0\}$ with $\exists\tau_0\in\R$ quantified explicitly; wrote out the symmetric `DblX` factorisation formulas explicitly and clarified the additive-Haar scaling constants $c'_{\nu,W},c'_{\nu,X}>0$ and finiteness/positivity $0<\mu_M(D_M),\mu_W(D_W)<\infty$ (no $0/0$ set-average junk); refined the `FinLevel` finite-place slice argument in the proof of~(b).
3. **`P4.S7.R17.L3` (DEVIATION statement fixed)**: Explicitly quantified $s_1\in\C$ in~(a), spelled out the exact `IsEisCont` hypotheses of `kpair_cont` (removing the implicit `\cref{res:P4.S2.R06}~(ii)` citation and unneeded $\chi|_{\A_F^\times}=\eta^c$ assumption) for any definite hermitian or skew-hermitian $Y$ of rank $\mathsf m\ge 1$, clarified arbitrary $(K,\mathsf a,\iota_X)$ in~(b), and cleaned reserved symbols ($t\to\tau_2$, $t_0\to\tau_0$, $c'\to c_{\ell_X}$).
4. **`P4.S7.R17.L4` (WRONG statement fixed)**:
   - Corrected the spherical exponent in~(b)(i) (`BadFactor`, `IsSphAt K χW v (z+n/2)`) from $z+\mathsf n$ to $z+\mathsf n/2$, removing the confusing `s=z+\mathsf n/2` at `\cref{res:P4.S2.R01}~(e)` wording.
   - Clarified pure-$v$ support (`At (evFin F v)`: trivial at all archimedean places as well as all finite $w'\ne v$) for $p_0,\varkappa,u$.
   - Corrected `IntAt` lattice preservation in~(b)(i), (b)(ii), and the proof of~(b) so both $g_v$ and $g_v^{-1}$ preserve $L_{X,v}$ (essential at split places).
   - Restricted $K_{X,\infty}$-invariance and $\Lie\U(X)_\infty$-derivative vanishing in~(a) (`RealInv`) to $\mathrm{Pol}(M)$, matching `RealQuot` as supplied by `P4.S7.R17`~(a).
   - Fixed the intra-proof $c'$ clash in~(b) proof ($c_{\ell_X}>0$ from `L2`~(a) vs second Heisenberg eigenvalue $c'\ne c$) and recalled $c_\Weil,\zeta_{\mathrm{int}}$ from `L3`~(b).
5. **`P4.S7.R17.L5` (DEVIATION statement fixed)**: Removed `"(Reproduced from \cref{res:P4.S3.R13b}.)"` from~(c) (`LocUnr`), quantified $K$ and $\iota_Y$, changed domain of $f_v$ to $G_2(Y)(\A_F)$ with the exact `IsSphAt` law $f_v(p_0\varkappa)=\chi(\det\mathsf t)\abs{\det\mathsf t}_{\A_E}^{z+\mathsf n/2}$ (with $+\chi$, trivial matrix coefficient, $\re z>\mathsf n/2$, and $2\notin\fp_v$ automatic from goodness of $B$), defined $\chi_w$ and $\varpi_w$, explained the specialisation from \cref{res:P4.S3.R13b} in the proof of~(c), and renamed $\sigma\to\sigma_0$ in~(d) proof.
6. **`P4.S7.R17.L6` (DEVIATION statement fixed)**: Removed definiteness of $X$ from the preamble of~(b) and moved $\min(\mathsf r,\mathsf s)=0$ strictly to~(b)(ii) (`SchToPol`) so~(b)(i) (`PolDense`) and~(b)(iii) (`nz_move`, non-definite $V$) have consistent hypotheses; aligned re-framing notation $\tilde G=\mathrm{re}(G;\tilde V,\tilde V',\tilde W)$ with \cref{res:P4.S7.R07}; fixed `"admissible local triple"` $\to$ `"admissible complementary triple"` in~(a); added missing $W_1$ and $\sig{\mathsf r}{\mathsf s}$ in~(c) (`LeviEx`); added `GlobalTheory.ThK.Dbl.ToSo` to `\Lean{...}` ($m\to\mathsf m$).
7. **`P4.S7.R17`, `P4.S7.R04`, `P4.S7.R05`, `P4.S7.R06`, `P4.S7.R03`, `P4.S7.R03.discharge`**: Fixed reserved-letter and scope clashes (`2k\to 2\mathsf k$, $b\to\mathsf b$, $m\to\mathsf m$ in `R17`; $u,v,v',b,f,z\to\Upsilon_0,\Upsilon_1,\Upsilon_2,\mathfrak c,\mathfrak b,\mathbf y_0,y_1$ in `R04`; `\phi_W\to\varphi_W` in `R05`; $u,z\to t,y'$ in `R06`; `\mathsf p\notin w_\tau^2` replacing `(\mathsf p)\notin w_\tau^2`, `F(u)\to\Theta(u)`, and `\beta(g_1\,\cdot,B)` with $g_1=g_0^{\mathsf T}$ replacing `\beta(g_1^{\mathsf T}\,\cdot,B)` in `R03`); added `\Lean{PositivityTheory.ThKR.polynomial_vanishing_of_compactness}` after `res:P4.S7.R03.discharge`.

### Verification Upgrades (`STATEMENT-READ` $\to$ `PROOF-READ` in full)
During the referee pass, the complete proof bodies (in addition to full statements/definitions) of all previously `STATEMENT-READ`-only entries in `L1`--`L6`, `R17`, `R04`, `R05`, `R06`, and `R03` were read directly in the Lean source, including:
`St.*` (`IsCompactOfUnits.lean`), `Hgt.*` (`HgtFin.lean`, `HgtArch.lean`, `CompactBound.lean`, `HgtCount.lean`), `RatEquiv.lean`, `BoxFinC.lean`, `BoxFinV.lean`, `EisCont.lean`, `SiegelWeilAnisoOf.lean`, `SWFull.lean`, `Unfold0.lean`, `RealInv.lean`, `MemLam.lean`, `BadFactor.lean`, `LocMeas.lean`, `EulerA.lean`, `EulerProd.lean`, `LocUnrSplit.lean` (lines 1--309), `LocUnrInert.lean` (lines 1--246), `EulerHalf.lean`, `ExistsIsGauss.lean`, `PolDense.lean`, `CtSmallCone.lean`, `HermCpt.lean`, `PolFin.lean`, `RankPolData.lean`, `ThConstAn.lean`, `ThConstMatch.lean`, `ThConstLoc.lean`, `NormEulerPolySubOneLe.lean` (`locL`), and `NotIsSplitOfIsInertAt.lean` (`charFam`). All `74` (`65` unique) `\LeanRef` calls were confirmed routine (kind `(c)`).

### Post-Repair Build & Declaration Verification
- Command: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P4_S7_b.tex" --name P4_S7_b`
- Result: `OK  P4_S7_b  pages=22` (`pdf=E:\Riemann Hypothesis\paper\tex\build\P4_S7_b\main.pdf`), undefined control sequences: `0`, multiply defined labels: `0`, overfull boxes `> 10pt`: `0` (max `1pt`), expected external undefined references: `86`.
- SQLite declaration check (`check_decls.py`): `106/106` unique `\Lean{...}` names (including added `ToSo` and `R03.discharge`) and `74` (`65` unique) `\LeanRef{...}` names all verified in `E:/Riemann Hypothesis/analysis/index/decls.sqlite` (`Missing: []`).
