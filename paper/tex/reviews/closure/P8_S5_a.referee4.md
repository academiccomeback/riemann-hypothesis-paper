# Referee 4 report (independent, 9 Dec 2026): P8_S5_a (unit P8.S5.R03)

File: `E:/Riemann Hypothesis/paper/tex/sections/P8_S5_a.tex`. Results checked: 20 (statement audit for 17, proof review for 20). Build `P8_S5_a_ref4`: OK, 58 pages, 0 undefined control sequences, 0 multiply defined labels, 23 distinct undefined references (all in `label_index.tsv`), 7 overfull boxes > 10pt (max 40pt). Lean evidence with pasted code: section "REFEREE 4" of `P8_S5_a.evidence.md`.

## STATEMENT AUDIT

Verdicts are for the text before repair. Each first Lean root was unfolded with `rhq.py sig/src/file` before the printed statement was compared.

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| res:P8.S5.R03.L14 | `PCount.normRepExists_ctx` (`PairVal.NormRepExists`, `NormRep`, `eligRel_holds`) | EXACT | (the congruence mod g_S^2 is assumed but not used; harmless) | none |
| res:P8.S5.R03.L15 | `Coef.PhaseProd` (`PairVal.PhaseWellDef`, `phaseAt`, `phasePair`) | EXACT | - | none |
| res:P8.S5.R03.L16 | `LsDatumB.CoefProd` (`Coef.VolProd`, `VolIdxProd`) | EXACT | "=1 for almost all v" and finiteness of #orb are proved extras | none |
| res:P8.S5.R03.L17 | `PCountEx.exist_holds` (`PCount.Exist`, `IsLCls`, `Rst`) | EXACT | - | none |
| res:P8.S5.R03.L18 | `FCount.FibSum`, `PCount.SumFr`, `FibPart.TupFun/RepAtTup/OrbZT` | EXACT | - | none |
| res:P8.S5.R03.L19 | `FCount.DensTh` (`Coef.GaPlusTh`) | EXACT | - | none |
| res:P8.S5.R03.L20 | `LsDatumB.FiberCount` | EXACT | - | none |
| res:P8.S5.R03.L21 | `Pf.partnerCount_holds` (`FrGlob`, `FamilyLocalModel`, `PartnerCount`) | DEVIATION | (P1) uses "the localisation t_{1,v}" and "f'_{2,v}", defined only in (N12) after the lemma, and (N12) omitted the sign twists `sgnP`, `sgnP'` of `TermLoc.locTerm`/`PCount.locF'` | pointer to (N12) added in (P1); (N12) corrected (see L27) |
| res:P8.S5.R03.L22 | `FStar.Uniq.detGa'` (`gz_atMat`, `rigid`, `CntLocal.ga_gram`) | EXACT | flag form of `detGa'` via `ga_gram`; cell statement for T=T_u, T'=T_{u'} (Lean: any T, T') | none |
| res:P8.S5.R03.L23 | `FStar.NMoveP.exists_move` | EXACT | U(F) for a general flag F is the obvious extension of (N12) | none |
| res:P8.S5.R03.L24 | `FStar.Uniq.uniqC_holds` (`UniqC`) | DEVIATION | Lean: Λ₂, Λ₃ arbitrary O_E-submodules; paper: "lattices" (narrower, true). Dropping `StarHyp` except Ẑ(F'_2)=Z is a correctly proved stronger form (only `hS.1` is used) | "O_E-submodules of V (for instance lattices)" |
| res:P8.S5.R03.L25 | `FrameGlobalPatching.patchC_holds` (`PatchC`, `LatPatch`, `exists_isLattice_eq_localLattice`) | EXACT | - | none |
| res:P8.S5.R03.L26 | `FStar.BwdNA.main` | EXACT | the trace-one hypothesis `htr` is discharged by the host field | none |
| res:P8.S5.R03.L27 | `FStar.bwdN_holds` (`BwdN`) | DEVIATION | the global set uses the local sets of (N12), whose frames lacked the signs `sgnP`/`sgnP'` of `locTerm`/`locF'`; statement true either way | (N12) corrected |
| res:P8.S5.R03.L28 | `FStar.omega_part_holds` (`OmPart`, `OmDet`, `OmLoc`, `OmRep`, `NMove`) | DEVIATION | same (N12) issue through "reference datum"; otherwise a correctly proved stronger form combining `OmDet`, `OmLoc`, `OmRep`, `OmPart` and `NMove` | (N12) corrected |
| res:P8.S5.R03.L29 | `FrameGlobalPatching.frGlob_of_fstar` (`fStarC_of_route2`, `StarExists2`, `LocIn`, `bwdC_of'''`) | DEVIATION | same (N12) issue: (Q1)-(Q3) and (P1) referred to unsigned local frames, unlike `StarExists2`, `LocIn`, `FrGlob` | (N12) corrected |
| res:P8.S5.R03.L6 | `Coef.rowsDatumP_of_deep` (`DataCut.RowsDatumP`) | EXACT | `(VS D).SigOK` holds for every point (`PI.TermsAtPtFiniteW.sigOK_holds`, said in the proof of L9); C>0 is part of `CntLocal.Formula` | none |

Totals before repair: 12 EXACT, 5 DEVIATION, 0 WRONG, 0 NOT CHECKED.

## PROOF REVIEW

| id | verdict | severity | the issue with the Lean evidence | the fix |
|---|---|---|---|---|
| res:P8.S5.R03.L10 | SOUND | - | proof rewritten by pass 3 with the new (N9); (a) cosets, (b) grouping by double cosets via `local_phase_orbit_eq`, (c) torsor count; checked | none |
| res:P8.S5.R03.L11 | SOUND | - | (i) via `orb_int`, `local_unram`; (ii) via `tupZ_restr`; checked | none |
| res:P8.S5.R03.L13 | SOUND | - | Steps 1-2 sketched with pointers `intLR_of`, `congruence_global_holds`, `detL`, `detG` | none |
| res:P8.S5.R03.L14 | SOUND | - | Steps 1-3 (dual vectors, trace fix, Eichler row elimination) written out; row elimination with t_c = -ξ_{ac} rechecked | none |
| res:P8.S5.R03.L15 | SOUND | - | (i) frame move and trace integrality; (ii) local phases at split and non-split places and the product formula (`res:A.4.36`) | none |
| res:P8.S5.R03.L16 | SOUND | minor | the generators of C_Z were described as moves whose local normalisations "preserve the local lattice integrality conditions"; Lean `ZsVolCut.stZSet` requires (A'Z'S_±B'S_±)_v = ℓ_v Z'_v ρ_v with ℓ_v, ρ_v integral unitriangular for all Z'; the lift of such moves to N_Λγ(F_0)×N_Λγ(F') (`TupAct.lift_move` → `TupOnto.nLamOnto_holds`) was asserted without saying how | REPAIRED: C_Z's generating condition written exactly; lift tied to the Levi/Eichler construction of L18(ii) with pointers |
| res:P8.S5.R03.L17 | SOUND | - | local factors and strong approximation (`res:A.4.42`) | none |
| res:P8.S5.R03.L18 | SOUND | minor | (ii): why F_2 = ν^{-1}μF_1 lies in E_Z(Λγ) (admissibility with witness 1 from the congruence N≡M', class invariance of the other conditions; `TupLift.repAtTup_of` uses `modG_lift`, `TermStable_holds`, `TermFun_holds`) was not said | REPAIRED: one sentence with these pointers |
| res:P8.S5.R03.L19 | SOUND | - | (i) marked-isomorphism lift with Bass stable range (`srLift_of_finite`), (ii) as L2 Step 3 | none |
| res:P8.S5.R03.L20 | SOUND | - | case analysis; y_v is always defined for Z in the cell of y (`InOrbZ`, used by `nuNotCls_of`) | none |
| res:P8.S5.R03.L21 | SOUND | - | reduction of (C5) to (P1), (P2); six leaves discharged, `PartnerIsomorphismCount` reduced to (P2) in Step 3 (Schur complement, s, s+1, s+2 argument rechecked) | none (statement pointer only) |
| res:P8.S5.R03.L22 | SOUND | - | determinant of [[Z,aE],[bE,W]] = det Z det W - ab D_r(Z)D_r(W) recomputed; rigidity argument complete | none |
| res:P8.S5.R03.L23 | SOUND | - | construction of n on U ⊕ W checked line by line against `NMoveP.exists_move` | none |
| res:P8.S5.R03.L24 | SOUND | - | both directions checked against `uniqC_holds` (k = m n^{-1}; rigidity with v = (f_0, f'_2)) | none |
| res:P8.S5.R03.L25 | SOUND | - | local-global principle (`res:P3.S1.R17`) plus construction in (i); bijection and count (`card_pi_of_unique`) | none |
| res:P8.S5.R03.L26 | SOUND | - | (D) = `dual_sum`, (L) = `glift`; Steps 1-4 = `stepB`, `stepW` (Witt `res:A.4.38`), `stepD`, `main`; isometry identity rechecked | none |
| res:P8.S5.R03.L27 | SOUND | - | hypotheses of L26 verified as in `bwdN_holds` (`sd_of_loc`, `memX`, `z_mem`, `pair_int`, `exists_y`) | none |
| res:P8.S5.R03.L28 | SOUND | - | Step 0 = `modeMatrixDet_eq_adjointDet`, Step 1 = `omega_local_holds`/`omLoc_at`, Steps 2-4 = `inv_dc`, `qu_dc`, `pair_core`, `omega_representative_holds`; (ii) = `comb_eq`/`omCls_of_om`; (iii) = L23 | none |
| res:P8.S5.R03.L29 | SOUND | - | forward (L28(iii), (Q2)), backward (L27, (Q3)), uniqueness (L24), bijection (`equiv_of_corr`), count (L25(iii)); matches `fStarC_of_route2`, `frGlob_of` | none |
| res:P8.S5.R03.L6 | OPEN | - (pre-existing, recorded) | the proof is complete except (C5), which rests on (Q1), (Q2), (Q3) of L29 and (P2) of L21; this is stated in the proof and in `res:P8.S5.R03.Ledger` | none (Ledger kept) |

Before repair: 0 blockers, 0 majors, 2 minors (L16, L18), 0 outlines. The two minors were repaired.

## LEDGER REMARKS

- `res:P8.S5.R03.Ledger` (one remark, after the proposition) remains. It lists exactly the four open statements: (Q1) existence of a coherent reference datum (`FStar.starExists2_holds`, 92), (Q2) forward localisation (`FStar.locIn_of_xi`, 46, with `lprPart_holds`, 147), (Q3) backward partners (`bwdTerm'_holds`, 29; `bwdBeta'_of_leaves`, 38, with `betaRat_holds`, 9, `betaInt_holds`, 74), (P2) local partner lattice count (`LsDatumA.integralClosureRank_and_residueTrdegLe`, 1296; `partnerCount_holds_all`, 1419). All entry points exist and all sizes quoted there were rechecked and are exact (`LprU.psi_unique` is `Formalism.MainNotions.S.Loc.HermSp.LprU.psi_unique`, 13). Nothing listed there is proved on the page: the parts of the old (P1) now proved (L22-L29) are named only as proved. These are the Lean routes actually used (`FStarCut.cutLeavesDeep_of_betaInt` → `fStarC_of_int` → `fStarC_of_beta` → `fStarC_of_leaves'`).
- Restored: none. Inherited items: none (the file cites no other file's Ledger).
- Note: after the correction of (N12), the open items (Q1)-(Q3) are stated for the local frames of the Lean (`tLoc`, `locF'` with `sgnP`, `sgnP'`).

## CHANGED BY THE REFEREE

res:P8.S5.R03.L21
res:P8.S5.R03.L24

(Also changed, not a numbered result: notation paragraph (N12), which now states the sign twists of the local frames; this changes the printed meaning of res:P8.S5.R03.L27, res:P8.S5.R03.L28 and res:P8.S5.R03.L29 to that of the Lean, without changing their text. Proof text changed in res:P8.S5.R03.L16 and res:P8.S5.R03.L18.)

## REQUESTS TO OTHER FILES

none
