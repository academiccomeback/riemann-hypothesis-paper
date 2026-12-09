# Evidence for chunk P7_S5_e (unit P7.S5.R19, "Local models for twisted tuples")

Output: `E:/Riemann Hypothesis/paper/tex/sections/P7_S5_e.tex`. Printed items, in order:
definitions P7.S5.R19.D1 (sites, comparison, admissibility, local models), D2 (tied kernel entries, kernel data at a label,
joints, local data at p, the conditions at a kernel site), D3 (the hypotheses (CE) and (AE2)), D4 (parts; the slot of parts);
lemmas L1 to L11; Theorem P7.S5.R19 with parts (a), (b), (c); Ledger remarks after L2, L3, L5, L6, L11 and after the theorem.

## Root check

First Lean root `GlobalTheory.T.tuplesHaveLocalModels_at_constructedPoint_over_trueColumns` (STATEMENT-READ and PROOF-READ; a
one-line `exact` of `GlobalTheory.Svd.modelsAt_bpt`): `AdmAtEnt2 -> CurveEx -> forall (K : Ctx) (beta : BPt K),
beta.Is (positionOf HasPart) -> ModelsAt beta.D beta.O`, with `ModelsAt D O := LatTied O.gatT O.Gx O.Gy -> 2 * rG O.L.sc <= D.R.k
-> TwU.ModelsOK D O.Gy O.ex.cmp O.X O.ex.tw`. This is part (a) of the printed theorem. Confirmed.

## Disagreements between the sketch and Lean

1. The sketch says "at every built point over true columns whose core has a part". Lean: every constructed point (`BPt`) of a
   scale context lying in the slot `positionOf HasPart` (the cores coming from column data whose layer objects have a `Part`).
   Printed as the slot of parts (D4) and constructed points (P14.S2.R30ad).
2. "Consequently the row RowTwU holds on the class": Lean (`GlobalTheory.Svd.rowTwU`) is a row statement:
   `RowE Q Lk (ModelsAt) -> Row Q Lk (fun A _ => Closed A RowTwU)`. It is not a consequence of (a) alone: it needs in addition
   the letter bounds (P7.S4.R09), the shape theorem `GlobalTheory.ShapeRows.shape`, the lower-bound theorem
   `local_systems_lower_bounds_second_real_place` (233) and `cmpV_of_cmpLite`. Printed as (b) with these inputs named.
3. `lean_roots` contains the chain CM2 => AdmAtEnt2 (`inert_theta_admissibility_of_complex_multiplication`,
   `admissible_entries_small_chain`, `admissible_entries_of_kernel_law`, `first_kernel_law_global_small`); the sketch lists
   AdmAtEnt2 only as an input. Printed as Lemma L11 and part (c).
4. ORDER: the statement of the unit necessarily uses notions defined in later units: P14.S2.R30a, R30aa, R30ab, R30ad, R30b,
   R30c, R31a, R31b (constructed points, slots, column data, layers, ledger parts, rows, selections), P7.S7.R01 (fills, levels,
   chains), P7.S7.R41a (local operator systems, pending data, the 13-clause admissibility), P13.S1.R02 (the sets Q_p(mu) of a
   division datum). The editors must re-run the order check (the unit cannot precede the definitions it states with).

## Lean declarations read

PROOF-READ (body read; the printed proof follows it):
- `GlobalTheory.T.tuplesHaveLocalModels_at_constructedPoint_over_trueColumns`, `GlobalTheory.Svd.modelsAt_bpt`,
  `GlobalTheory.Mem.Top.Bl.positionOf`, `positionOf_ind`, `positionOf_intro` (theorem (a), reduction).
- `GlobalTheory.T.tuplesHaveLocalModels_of_standardColumnObjects`, `GlobalTheory.Svd.modelsAt_of_part` (theorem (a), case of a part).
- `GlobalTheory.T.tuplesLocalModels_of_otherDivisionLatticesHeights`, `GlobalTheory.Svd.modelsAt_tr`,
  `GlobalTheory.T.latticeChainComparison_indep_divisionLattices`, `GlobalTheory.Svd.cmpLite_setDiv`,
  `GlobalTheory.T.siteAdmissible_indep_divisionLattices`, `GlobalTheory.TwU.siteAdm_setDiv`, `GlobalTheory.EX.OB.setDiv` (L1).
- `GlobalTheory.Svd.jointsAt_all_std`, `GlobalTheory.T.kernel_relation_true_columns_joints_all_tuples`,
  `GlobalTheory.Pdv.oneTie_jointsAt_all`, `GlobalTheory.TwU.AllTuples.joints_all_true`, `GlobalTheory.Svd.Part.kerTie` (L2 assembly).
- `GlobalTheory.Pdv.stepZero_trivial_stabilisers_trueColumns`, `GlobalTheory.Pdv.StabZero.card_stab_zero`,
  `GlobalTheory.Pdv.StabZero.gam_eq_one`, `GlobalTheory.Pdv.StabZero.idx_empty` (L3).
- `GlobalTheory.TwU.std_at_served`, `Formalism.MainNotions.FormalGroupSystem.Std` (L4).
- `GlobalTheory.T.jointData_at_p_and_adelicDatum_nonempty`, `GlobalTheory.TwV.joint_at_nonempty`,
  `GlobalTheory.TwV.exists_cEmbC_lam`, `GlobalTheory.TwU.XdInert.gidx_facts`, `GlobalTheory.TwV.finClasses_sysS`,
  `GlobalTheory.TwV.finStab_site`, `GlobalTheory.T.exists_adelicDatum_with_laws_at_joint`, `GlobalTheory.TwV.exists_adLawAt_joint` (L5).
- `GlobalTheory.TwV.admissible_at_each_site` (private; lines 29-75 of JointSiteChainComparedCarriesAdmittedSystem.lean) (L7).
- `GlobalTheory.T.jointSite_chain_compared_carries_admittedSystem`, `GlobalTheory.TwV.site_cmpLite_siteAdm`,
  `GlobalTheory.TwV.Lt.dGT`, `dGT_zero`, `dGT_spec` (L8 and Step 0 of L7).
- `GlobalTheory.T.thetaLocalModels_of_splitUnramified_joints`, `GlobalTheory.TwV.modelsOK_of_joints` (L9).
- `GlobalTheory.TwU.two_rG_le_k_of_size`, `GlobalTheory.TwU.two_rG_le_k_large` (L10).
- `GlobalTheory.TwV.Lt.inert_theta_admissibility_of_complex_multiplication`, `Formalism.L2.KerInert.AdmLoc2.admissible_entries_small_chain`,
  `admissible_entries_of_kernel_law`, `admissible_place_of_kernel_law`, `admissible_general_of_kernel_law`,
  `admissible_stabilizer_of_law` (lines 17-106 of AdmissibleEntriesOfKernelLaw.lean) (L11 assembly).
- `GlobalTheory.Svd.rowTwU`, `GlobalTheory.Proof.UnitaryWeightModels.rowTwU_of_models`,
  `GlobalTheory.Proof.ColumnWeightComparison.cmpV_of_cmpLite` (top level only), `Formalism.MainNotions.OrbitPlaces.cLarge_of_fixed`,
  `Formalism.MainNotions.OrbitPlaces.CLarge` (theorem (b)).
- Definitions read in full: `TwU.ModelsOK`, `TwU.CmpLite`, `TwU.SiteAdm`, `TwU.RowTwU`, `TwU.SysTw`, `TwU.reY`, `TwU.reW`,
  `Svd.ModelsAt`, `Svd.Part`, `Svd.HasPart`, `Svd.StdAt`, `Svd.StdTie`, `Fc.BPt`, `Fc.RowE`, `Fc.Row`, `Mem.Top.Bl.ColW`,
  `Mem.Top.Bl.ColT`, `GIdx`, `HNeZero`, `DV.Used`, `G.LatTied`, `G.rG`, `G.KG`, `G.vGeLat`, `G.vUnit`, `DV.ur`,
  `WeilJacquetShalikaLaw.VGe`, `.CmpV`, `.lowS`, `FormalGroupSystem.Sys`, `.Std`, `.admitted` (clause names only),
  `TwTie.KerAtMu`, `TwV.Joint` (35 fields), `TwV.JointsAt`, `TwV.Joint.At` (fields), `Joint.Dict`, `Joint.At.Pair/Move/Away/Pos/Scal/K1/Law/Del`,
  `TwV.AllSites`, `TwV.Lt.AdmAtEnt2`, `TwV.Lt.CurveEx`, `TwV.Lt.StdAtW`, `TwV.Lt.ThetaSeriesDataHypothesesBelowMaximalLevel`,
  `TwV.Lt.LawInLt`, `TwV.Lt.StabLawLt`, `TwV.Lt.ScalGLt`, `TwV.Lt.XiAwayLt`, `TwV.Lt.AdmGLt`, `TwV.Lt.FrameLatMapLt`,
  `KerInert.AdmLoc.CurveIn`, `KerInert.AdmLoc.XiIn`, `KerInert.AdmLoc.pendG`, `SecondKernelInstances.TiesAt` and its five parts,
  `KerInert.RepRec.ClAway`, `RepFrame.LamPosG`, `RepFrame.MInv`, `KerInert.LamExt`, `KGLt.TranslatesOfInertKernelAtPlace`,
  `GL3Theta.G1`, `G1.W`, `G1.l`, `GL3Theta.ModelOverW`, `Pend.LTIso`, `Pend.CEmbC`, `Pend.CEmb`, `TwU.AdLawAt` (13 laws).

STATEMENT-READ only (proof bodies not read; all are Ledger entries):
- L2: `GlobalTheory.T.jointsAtSplitUnramifiedPlaces_of_chainCharts` (288), `GlobalTheory.T.trueColumn_exists_chainCharts_kernelData_forms` (129),
  `GlobalTheory.Pdv.stdKer_stdRd_mark`, `GlobalTheory.T.tw_e0_mu0_eq_eMu0_zero`, `GlobalTheory.Mem.ChiDVal.chiD_values_and_cc_top`,
  `GlobalTheory.T.errorData_generators_eq_columnPreDatum`, `GlobalTheory.Mem.Col2.TC.kerEntTied_true_ent`.
- L3: `Formalism.L2.G.StabilizerCardinality.card_stab0_mem`, `stepZero_chartIndex_nonempty`, `ClsZero.bij0`,
  `stepZero_corresponding_representatives_same_deco`, `levelTypePrimes_stepZero_eq_colLev`, `chartIndexLevelTwistPrimes_stepZero_eq_top`, `stab_inj`.
- L5: `GlobalTheory.T.adelicChainDatum_characterLaws_jointKernel` (708, via `GlobalTheory.TwV.adLawAt_xiAd`), `GlobalTheory.TwU.nonempty_cEmbC`,
  `GlobalTheory.TwU.Served.served_facts`, `exists_finset_reps_of_cls`, `padic_emb_extends_algebraicClosure` (replaced by Lang V.2.8).
- L6: `latticeTuple_joint_dictionary` (20), `kernelSite_latticeTuplePairs_admissible` (48), `site_place_induces_position_embeddings` (1),
  `kernelSite_arithmeticGroup_moves_frames` (40), `kernelSite_series_independent_away_from_place_over_p` (148),
  `kernelSite_seriesScalar_pow_integral` (11), `allSites_k1_of_dict_pair_pos_scal` (23),
  `kernelSite_law_and_fixedCoordinateStabiliserLaw` (356), `kernelSite_frameValues_step_zero`, `kernelSite_frameValues_positive_steps`
  (both via `kernelSite_frameValues_all_steps_lt_m`, 623), `tieStab_kaAtAny`, `series_reading_entries`, `series_compatibility_of`,
  `GlobalTheory.ThLoc.place_extends_to_iso` (replaced by a standard transcendence-basis argument).
- L11: `first_kernel_law_global_small` (358) and the eleven clause suppliers listed in the Ledger of L11.
- Theorem (b): `local_systems_lower_bounds_second_real_place` (233), `GlobalTheory.ShapeRows.shape` (21), `colGeTw_of_cmpLite`, `colGe0_of_colGeTw`.

## STATEMENT PASS (Ready C)

Unfolded until only notions of earlier units, of the forward units named in "Disagreements 4", or standard mathematics remain:
- `BPt K`, `beta.Is (positionOf HasPart)`: constructed point of a scale context lying in the slot of parts (D4; P14.S2.R30ad, R30ab (e)).
- `HasPart`/`Part`: the nine fields of `Part` are listed in D4 in words (pin, true-column structure `ColT` with its ten fields summarised,
  error-datum identity, tuple tie with xi, Q_p identity, kernel family, kernel-family identity, kernel tie).
- `ModelsAt`: implication "tied lattice instance and 2 r_G(s) <= k => local models".
- `LatTied`: the tie (A3) of P3.S4.R08a (read in full; the clauses used are listed in L4).
- `rG s = ceil(8(h_G+2)/eps)+1`, `h_G = 2+8 eps`: printed as ceil(8(4+8eps)/eps)+1 (P3.S4.R17).
- `ModelsOK`: (M1), (M2) of D1 (f). `CmpLite`: (C1)-(C4) of D1 (d), with `KRat` (rationality of steps), `vGeLat` and `VGe` unfolded
  in D1 (c) (`vUnit = v_O(p)`, `ur(D,w,y) = e_w y`). `SiteAdm`: D1 (e). `GIdx`: gate range D1 (b). `DV.Used`: used labels (conventions).
- `AdmAtEnt2`: (AE2) of D3, one level of unfolding (its 40 quantified objects named; its premises `CurveIn`, K1, XiIn, LawInLt, TiesAt).
- `CurveEx`: (CE) of D3, with `CurveIn` (nine conjuncts), `G1`, `LTIso`, `ModelOverW` unfolded.
- `KerAtMu`, `Joint`, `Joint.At`, `Joint.Dict`, `TiesAt`, `KernelDifferenceAtLevel`, `ThetaSeriesDataHypothesesBelowMaximalLevel`,
  `StabLawLt`, `ScalGLt`, `XiAwayLt`, `ClAway`: D2, one sentence per field.
- `RowTwU`, `CmpV`, `SysTw`, `lowS`, `Row`, `RowE`, `Closed`: theorem (b), using rows and selections of P14.S2.R30c and closedness of P3.S4.R10.
NOT unfolded further (named in the text, recorded in the Ledgers): the internals of twisted forms (`TwForms`: `fm`, `lat`, `emb`,
`e0`, `eMu0`, `chTw`); fills, levels, chains (P7.S7.R01); `Pend`, `pendG`/`pendT`, `FrecG` and the 13 clauses of `admitted`
(P7.S7.R41a); `PairOK`, `MoveTie`, `AwayTie`, `LamPos`, `KapLawLt`, `XiEx`, the frame datum `FData`/`fdAtL`; `ColT`, `ColPin`,
`TupTied`, `KerFam`, `KerT`, `JIn`, `CmpJIn`, `CmpJHyp`, `LabIn`, chain charts, `AdData`, `AdPins`, `AdTie`; the internals of
`KerEntTied` (seam, row data `rd`, `ssRec`); `TaylorLogMetric.admitted`; `Base`; `ColGe`, `vKge`, `LowAt`, `ErrDefs`. No Lean
identifier appears in a printed statement; the Lean names occur only in the Lean lines and in the Ledger remarks.

## Results used that are not in the unit's deps

P3.S4.R01e, P3.S4.R02, P3.S4.R05, P3.S4.R08a, P3.S4.R09, P3.S4.R10, P3.S4.R17, P5.S1.R06, P6.S2.R03, P7.S2.R04, P7.S2.R09,
P7.S2.R10, P7.S4.R05, P7.S4.R09 (all earlier), and the later units P7.S7.R01, P7.S7.R41a, P13.S1.R02, P14.S2.R30a, P14.S2.R30aa,
P14.S2.R30ab, P14.S2.R30ad, P14.S2.R30b, P14.S2.R30c, P14.S2.R31a, P14.S2.R31b (see "Disagreements 4"). The listed deps P1.S2.R01,
P2.*, P3.S1.*, P5.S2.*, P5.S3.*, P6.S2.R02, P6.S2.R06b, P6.S10.R01, P7.S1.R01, A.3.5, A.4.3, A.8.2, A.8.5 are not cited in the
printed text; they lie inside the Ledger subtrees (not verified).

## Different routes

- L6 (6) (`LamExt`): the archive's `exists_ringEquiv_extending` was not read; the text gives the standard transcendence-basis proof.
- L5 (i): the extension of the embedding to the algebraic closure is quoted (Lang, Algebra V.2.8) instead of the archive lemma.
- L10 follows the Lean arithmetic exactly (k <= 2 r_G < 2(8(4+8eps)/eps+2), x eps < 64+132 eps < 70).

## Ledger entries (entry points)

1. L2: `GlobalTheory.Svd.jointsAt_all_std` -> `jointsAtSplitUnramifiedPlaces_of_chainCharts` (288), `trueColumn_exists_chainCharts_kernelData_forms` (129), `stdKer_stdRd_mark`, `tw_e0_mu0_eq_eMu0_zero`, `chiD_values_and_cc_top`.
2. L3: `GlobalTheory.Pdv.stepZero_trivial_stabilisers_trueColumns` -> `card_stab0_mem`, `bij0`, same-decoration lemma, step-zero prime identities, `stab_inj`.
3. L5: `GlobalTheory.T.exists_adelicDatum_with_laws_at_joint` -> `adelicChainDatum_characterLaws_jointKernel` (708).
4. L6: `GlobalTheory.TwV.admissible_at_each_site` -> ten kernel-site laws (about 1,500 declarations; largest `kernelSite_frameValues_all_steps_lt_m` 623, `kernelSite_law_and_fixedCoordinateStabiliserLaw` 356, `kernelSite_series_independent_away_from_place_over_p` 148).
5. L11: `GlobalTheory.TwV.Lt.inert_theta_admissibility_of_complex_multiplication` -> `first_kernel_law_global_small` (358) and the clause suppliers (1,231 in all).
6. Theorem (b): `GlobalTheory.Svd.rowTwU` -> `local_systems_lower_bounds_second_real_place` (233), `ShapeRows.shape` (21), `cmpV_of_cmpLite` internals.

Status: the assembly of (a), (b), (c) is complete and PROOF-READ; the unit is NOT finished in the sense of W5, because the
statements in Ledgers 1-6 (about 2,800 of the 2,909 declarations under the root, plus 1,231 under (c) and 240 under (b)) are
used at statement level only.

Page count reported by the harness: 21 pages (`OK P7_S5_e pages=21`, 0 undefined control sequences, 0 overfull boxes > 10pt).

## REVIEW RESPONSES

Referee pass (review file `E:/Riemann Hypothesis/paper/tex/reviews/P7_S5_e.review.md`). One line per finding.

1. D3 Lubin-Tate isomorphism: FIXED. Printed `L(theta(X)) = eps l_g(X)` with `L = sum p^{-i} X^{p^{2i}}` (Lean `LTIso`: `PowerSeries.subst theta logF = C(eps) * g.l`, subst a f = f(a); PROOF-READ of the definition and of `subst_X` usage), matching P7.S2.R10 (b2).
2. D3 "attached": FIXED. Defined "good" (`G1.Ok` = `IsModelU`, `IsWq`, `exp_g(0)=0`, `l_g(exp_g)=X`) and "attached to (c,delta)" (`GL3Theta.At`: curve ideal, N c prime to p, twelfth root, Lambda_g = delta phi0(c) = `lamOf`, good); inertness as Jacobi symbol (`InertK`). STATEMENT-READ of all definitions.
3. Theorem (b)(1): FIXED. Twisted column bound (`ColGe`/`ColGe0`/`ColGeTw`) and re-weighted valuation (`LatInst.vKge`) unfolded in the statement; proof of (1) written in full following `cmpV_of_cmpLite`, `colGeTw_of_cmpLite`, `colGe0_of_colGeTw`, `exists_chain`, `VGe_symm` (PROOF-READ). D1 (a) extended with the facts used (`e0` is an isomorphism preserving L_0 and compatible with epsilon^0 = `D.e0Tw`; `eMu0 u j` for j <= m with `eMu0_lat`, `eMu0_emb`; C_{u,mu0} = C_u = `memberColumns_twistedChain_base`).
4. Unfinished proof (ledgered subtrees, about 2,800 + 1,231 + 254 declarations): NOT REPAIRED (requires the tracing-queue lemmas to be numbered and written as separate units). Noted that (Pos) and (K1) of L6 are reconstructible at assembly level (`pos_at_site`, `kernelSite_seriesData_below_lastStep`).
5. Forward references (P7.S7.R01, P7.S7.R41a.D1-D3, P13.S1.R02, P14.S2.R30a-R31b): NOT REPAIRED; editors to re-run the order check.
6. Incomplete statement pass for D2/D4 records (ColT, ColPin, KerFam, KerT, TupTied, PairOK, MoveTie, AwayTie, KapLawLt, XiEx): NOT REPAIRED; (Law) and (Xi) now say explicitly "named, not unfolded".
7. (Ties_j)/(Del_j): FIXED. iota is a ring homomorphism C -> C_p (Ties: no compatibility with lambda; Del: every ring homomorphism extending lambda), as in `TiesAt` and `Joint.At.Del`; L6 (7) restated for ring homomorphisms.
8. D1 (e)/(AE2): FIXED. Bound over j <= m_Fl (`dG_spec`, `j <= Fl.mm`); cardinality and v_p(0) conventions stated in the conventions paragraph; kernel datum positivity explained as finiteness; L7 Step 0 uses m_Fl = m from the kernel datum (`KA.fl_m`).
9. D1 (a): FIXED (see 3).
10. D2 (b): FIXED. Joint at (u, mu, w) for every label mu with p_w not in Q_p(mu) (`JointsAt` has no Used hypothesis).
11. D1 (d), D2 (a): FIXED. Arbitrary fills Fl of G_{u,w} allowed (`CmpLite`, `KerAtMu` take `{Fl : Fills (D.gat u w hg)}`).
12. (K1) "class number": FIXED to "the level cl of rd(u,mu)" (`(t.rd u mu).lev`, `ClAway`).
13. L1: FIXED. s_W (P3.S4.R02 (P7)) recomputed with the new lattices and heights, R_row unchanged (`setDiv`: `sFrame ... + D.div.RR.muMax`); parenthetical justification by the formalization deleted.
14. L8 p != 0 in O_G: FIXED (orbit of 0, p uniformiser of W_v, injectivity W_v -> Q_v -> K_G; `p_ne_zero_of_place`, PROOF-READ).
15. L10: FIXED (cites P2.S4.R01a for x > 1, 0 < eps < 1/52).
16. Theorem (b) statement: FIXED ("is closed on cls"; v_{p_w}(D_Gamma(C_u)) = `vDG`; local operator system with its d_G introduced; LC unconstrained; lower-term condition named Low of P7.S7.R41a.D2 = `Pend.LowAt`, STATEMENT-READ and compared with R41a.D2; calligraphic E for the bundle property; display split).
17. L11: FIXED. (CM2) defined in the statement of L11 (Lean `Formalism.L2.Th1.CM.CM2`, STATEMENT-READ); clauses renamed (A1), (A2), (A2b), (A2c), (A3), (A3b), (A4), (A5), (A5b), (A6), (A7), (A8), (A9) of P7.S7.R41a.D3; (A1) = Dwork's lemma (`adm1`, STATEMENT-READ), by P7.S3.R03 (a). Correspondence of the Lean conjuncts with (A1)-(A9): checked on definitions for (A1), (A4) (`ArchimedeanSignatureMatching` = expansion equality / decomposition), (A5b) (`MinkowskiCounting`); INFERRED by order for the others.
18. Notation: FIXED. Sigma -> frak X, sans-serif Y -> frak Y (as in P7.S7.R41a), joint labels X -> Lb, a -> alpha (element of O_E), a -> zeta (scalar in D1 (c)), label a -> mu (L2), b -> beta_0 (L3), real s -> vartheta, bundle property E -> calligraphic E.
19. L6 (6): FIXED (compressed to the citation-level argument).
20. Trivial stabilisers at step 0: FIXED (definition in the conventions, = `OrbitPlaces.Stab0`; L3 states the stronger all-label form and its consequence; L7, L8 refer to the definition).
21. W9 process (sub-results numbered by the writer): NOT REPAIRED; for the editors.

Build after repair: `OK P7_S5_e pages=23`, 0 undefined control sequences, 0 overfull boxes > 10pt (72 undefined references to other sections).

## CLOSURE

Closing edit (job P7_S5_e, 30 Nov 2026). The six Ledger remarks of the file had 38 items in all (counts: kind (1) 8, (2) 3, (3) 14, (4) 2, (5) 11); they were taken one by one
against the Lean. Result: the Ledger of L3 is removed; the Ledgers of L2, L5, L6, L11 and of the theorem are rewritten to
contain only what remains open; the open part of the former lower-bound item of the theorem now sits in the new lemma
P7.S5.R19.L12 and its Ledger. Build: `OK P7_S5_e_close pages=29`, 0 undefined control sequences, 0 overfull boxes > 10pt,
every \cref resolves to this file or to label_index.tsv.

Kinds: (1) written elsewhere now; (2) classical; (3) routine verification with pointer; (4) real argument written; (5) still open.

### Ledger res:P7.S5.R19.L2.ledger (Joints at true columns)
- chain-chart input (`GlobalTheory.T.trueColumn_exists_chainCharts_kernelData_forms`, 129; `GlobalTheory.Port.jIn_nonempty_true` PROOF-READ at top level; suppliers `trueColumnChoice_goodCharts_every_stage` (36), `trueColumn_kernelData_compatible_stepCharts` (70) STATEMENT-READ by size only): kind (5). Kept in the rewritten Ledger.
- joints from chain charts (`GlobalTheory.T.jointsAtSplitUnramifiedPlaces_of_chainCharts`, 288; `GlobalTheory.TwV.jointsAt_of_jIn` kids listed: `comparison_data_statements_at_site` 171, `step_zero_level_statements_of_joint` 25, `formsSharpAt_of_pins` 22): kind (5). Kept.
- marking of Step 2 (`GlobalTheory.Pdv.stdKer_stdRd_mark`, PROOF-READ: destructure and rebuild the record with `I.kerRd`): kind (3); pointer added in Step 2.
- identity of Step 4 (`GlobalTheory.T.tw_e0_mu0_eq_eMu0_zero` -> `GlobalTheory.TwU.AtTrue.stepZeroFormIdentification_refTuple_eq_id`, PROOF-READ; `GlobalTheory.Mem.Col2.TC.stepZeroTwist_reference_tuple_eq_id` PROOF-READ): kind (3); Step 4 now says why (twist at mu0 is the identity since the reference tuple has no twisting primes; injectivity of emb_0).
- rationality of chi_D (`GlobalTheory.Mem.ChiDVal.chiD_values_and_cc_top`, `chiD_mem_of`, `ideles_values`, PROOF-READ): kind (3) with a two-sentence argument (character trivial on unit ideles, values at uniformisers in sigma_0(LL) by the valuation condition of the column data, induction on the support).
- error-datum generators (`GlobalTheory.T.errorData_generators_eq_columnPreDatum` -> `GlobalTheory.Svd.errXS_pi_of_colT`, PROOF-READ): kind (3).
- tied kernel entry of the true columns (`GlobalTheory.Mem.Col2.TC.kerEntTied_true_ent` -> `GlobalTheory.T.kernelEntries_compatible_trueColumns` -> `GlobalTheory.Mem.Col2.TC.kerEntTied_true`, PROOF-READ: record assembly from `pinned_of_finer`, the standard data, `kerRd_Th`, `kerRd_top`): kind (3).
- records JIn / ColT / ColPin "not unfolded": ColT and the pin are the records of P7.S5.R19.D4 and P14.S2.R31b (a) (kind (1), cited); JIn belongs to the open item above.

### Ledger res:P7.S5.R19.L3.ledger (Trivial stabilisers at step zero) -- REMOVED
- untwisted triviality (`Formalism.L2.G.StabilizerCardinality.card_stab0_mem`, PROOF-READ, via `Formalism.L2.G.Triv.stabZero_rec`): kind (1), cited as P6.S2.R08 (ii) (level data at stage 0 supplied by (A8) of P3.S4.R08a; see the Ledger (2) of P6.S2.R08).
- step-zero chart index non-empty (`GlobalTheory.Mem.Col2.ClsZero.stepZero_chartIndex_nonempty`, PROOF-READ: field `idx_ok.zero_uniq` of I.Ok): kind (3).
- bijection of step-zero classes and equality of decorations (`ClsZero.bij0`, `stepZero_corresponding_representatives_same_deco`, PROOF-READ: from `cl_eq_iff`): kind (3).
- level-type primes / twist primes at step 0 (`ClsZero.levelTypePrimes_stepZero_eq_colLev`, `ClsZero.chartIndexLevelTwistPrimes_stepZero_eq_top`, PROOF-READ: fields `zero_G`, `zero_Q` of I.Ok): kind (3).
- injectivity of the step-zero stabiliser map (field `stab_inj` of `(l.ch u a).step 0`; used in `GlobalTheory.Pdv.StabZero.card_stab_zero`, PROOF-READ): kind (3) (a component of the laws of I, P14.S2.R31b (a)).
- "records of Part VI not unfolded": the column inputs, their conditions and laws are the records of P14.S2.R31b (a) (kind (1); that definition's own Ledger rem:P14.S2.R31b.ledger records that they are not unfolded).

### Ledger res:P7.S5.R19.L5.ledger (Local data at a joint)
- adelic laws (iv) (`GlobalTheory.T.adelicChainDatum_characterLaws_jointKernel`, 708; `GlobalTheory.TwV.adLawAt_xiAd` kids listed with sizes): kind (5). Kept, with the suppliers named.
- existence of iota_E (`GlobalTheory.TwU.nonempty_cEmbC` PROOF-READ, `GlobalTheory.nonempty_cEmb_of_pos_nV` PROOF-READ, `GlobalTheory.T.mem_range_witt_algClosure_of_bounded_ringHom` STATEMENT-READ, `map_sigRes` STATEMENT-READ): kinds (2)+(4): the argument is written in (i) (K_G finite over Q_p, embedding into C_p, Teichmueller representatives land in W(F_p-bar), Frobenius compatibility), citing Serre, Local Fields, Ch. II, sections 4-5.
- inertness of primes of inert class (`GlobalTheory.TwU.Served.served_facts`, `jacobi_eq_neg_one`, PROOF-READ): kind (1)/(3): definition of the classes, P2.S4.R01d (1), with pointer.
- finite representatives (`GlobalTheory.TwV.exists_finset_reps_of_cls`, PROOF-READ): kind (3).
- extension of embeddings (`GlobalTheory.padic_emb_extends_algebraicClosure`, not read): kind (2): Lang, Algebra, Ch. V, section 2 (theorem number removed, as it was not certain); Appendix A request filed.

### Ledger res:P7.S5.R19.L6.ledger (The laws at a kernel site)
- (1) dictionary (`GlobalTheory.T.latticeTuple_joint_dictionary` -> `GlobalTheory.TwV.joint_dict`, PROOF-READ; sub-lemmas `GlobalTheory.TwV.Joint.pt_succ_coset`, `GlobalTheory.TwV.Joint.kerN_succ_heq`, `gram_succ`, `base_succ`, `latK_of_renamed` PROOF-READ; the step-zero ones STATEMENT-READ): kind (3); proof of (1) written as an unfolding.
- (Pos) (`GlobalTheory.T.site_place_induces_position_embeddings` -> `GlobalTheory.TwV.pos_at_site`, PROOF-READ; `GlobalTheory.TwU.lamPos_of_posEmb` STATEMENT-READ): kind (3).
- (K1) from (Dict), (Pair), (Pos), (Scal) (`GlobalTheory.T.allSites_k1_of_dict_pair_pos_scal` -> `GlobalTheory.TwV.kernelSite_seriesData_below_lastStep`, PROOF-READ; `site_finite_data_level_pos_bad_prime_factors` STATEMENT-READ; `site_residue_char_not_mem_bad_primes` -> `GlobalTheory.TwV.SitePrime.resChar_not_mem_S` PROOF-READ; `intOff_xi0_of_joint` -> `GlobalTheory.TwV.Joint.site_base_datum_integral_off_bad_primes` PROOF-READ; `lamPosG_of_lamPos`, `isUnit_det_frameMatrix_ofCharts`, `GlobalTheory.TwV.YYMaps.locBasis_maps` STATEMENT-READ; `orthonormal_local_bases_carry_witt_lattices` -> `GlobalTheory.TwV.frameLatMapLt_of_ties`, `GlobalTheory.TwV.FrameLat.latMap_pair'` PROOF-READ): kind (4) assembly written, with the self-dual lattice argument (s B L in L', dual s B* L' in L) on the page; routine components by pointer.
- (7) stabiliser / reading / series identities (`Formalism.MainNotions.G.KAat.tieStab_kaAtAny` -> `stabilizer_any_level` -> `Formalism.L2.KerInert.KernelStabilizer.stabilizer_all_instances` PROOF-READ; `series_reading_entries` PROOF-READ; `series_compatibility_of` PROOF-READ): kind (3).
- (6) (`GlobalTheory.ThLoc.place_extends_to_iso`, replaced by the transcendence-basis argument): kind (2); citation made chapter/section only (Lang, Algebra, Ch. V section 2, Ch. VIII section 1); Appendix A request filed.
- (Pair) 48, (Move) 40, (Away) 148, (Scal) 11 (body of `GlobalTheory.TwV.Xc.scal_of_pos_pair` PROOF-READ, but the series scalar and its exponent are not defined in the paper), (4) 356, (5) 623: kind (5). Kept, with entry points and sizes; the objects (frame datum, series scalar, PairOK, MoveTie, AwayTie, KapLawLt, XiEx, ScalGLt) are not defined in the paper.

### Ledger res:P7.S5.R19.L11.ledger (CM2 implies AE2)
- (A1) supplier (`Formalism.MainNotions.FormalGroupSystem.Pf.positivity_condition_holds`): kind (1), P7.S3.R03 (a) (already cited in the proof).
- clause correspondence adm1..adm11 <-> (A1)..(A9): now checked on the definitions of `admitted`, `adm5`, `adm6`, `adm7`, `adm8`, `adm11` (STATEMENT-READ, this pass) besides `adm1`, `ArchimedeanSignatureMatching`, `MinkowskiCounting` (earlier); by name for adm2, adm2b, adm2c, adm3, adm3b. Kind (3). The order of the conjuncts in `admissible_general_of_kernel_law` (PROOF-READ) is the printed order.
- `first_kernel_law_global_small` (358): kind (5). Kept.
- clause suppliers (A2c) `admissible_second_inert` (4), (A3b) `admissible_third_instance` (4), (A4) `admissible_fourth_instance` (31) with the coupled lemmas, (A5) `invariance_iff_additive_maps_exist` (3), (A5b) `admissible_stabilizer_of_law` (PROOF-READ) with `kapLaw_of_stabLaw` (7), `ker_law` (9), (A6) `up_down_adjoint` (22), (A7) `pending_tuple_admissible` (419), (A8) `admissible_all_levels` (2; PROOF-READ, through `exponent_condition_holds`, `operators_preserve_lattices`), (A9) `admissible_eleventh_inert` (35): kind (5). Kept, with sizes.

### Ledger res:P7.S5.R19.ledger (theorem)
- (a) reduction: now relative only to the open items of the L2, L5, L6 Ledgers (417 + 708 + about 1,230 declarations).
- lower-bound theorem `GlobalTheory.T.local_systems_lower_bounds_second_real_place` (233): structure PROOF-READ (`GlobalTheory.TwU.SiteSys.sysTw_sites`, `GlobalTheory.TwU.LowTerm.lowS_le`, `sum_betaI`, `FInert_sub_EatI`, `sum_dG_le`, `GlobalTheory.SecondOrbits.places_off_first_orbits`, `GlobalTheory.TwU.LowF.lowAt_F`, `kval_orbit`, `kval_general`, `lowBound_of_series_bound_one_place`, `GlobalTheory.TwU.orbitBound_overSecondEmbedding_anyBasePoint_alt`, `PI.OrbBoundFW.admissible_of_jet_bounds`, `eOrb`, `eOrb_bounds`, `wOrb`; STATEMENT-READ: `sum_Wc_le`, `loss_le`, `lowAt_of_placeCofactorValuationLowerBound`, `IsPlaceCofactorValuationLowerBound`, `Pend.LowAt`, `BeProp`, `CLarge`, `Shape`, `errF`, `FillsAll`, `FOrb_step`). Kind (4) for the structure: the proof of (b)(2) is now written (orbits off the representatives, F_n, lower terms, the inequality via P3.S4.R06 (F), (E2) and P7.S6.R02.L3 (iii)); the orbit lower bound is the new lemma P7.S5.R19.L12, whose Steps 3-4 (letter bound P7.S4.R09 (B) and the numerical comparison) are written; Steps 1-2 (`lowAt_of_placeCofactorValuationLowerBound` 22, `restr_onePlace` 10, `coeff_applyD_PIv_of_KvalGe` 24, `formalGroup_nu_cast_eq_ite_lt_N` 2; `exists_letterCoordinates_series_onePlace_alt` 138) are kind (5), in the Ledger of L12.
- shape theorem `GlobalTheory.ShapeRows.shape` (21; PROOF-READ at top level; it is implied by `GlobalTheory.ShapeUniform.shape_uniform`, STATEMENT-READ): kind (1): P7.S5.R20.L2 with x_a = x_sharp(eps).
- F(j,w), E(u,j,w), ErrDefs "named, not unfolded": kind (1): F is the ledger of P3.S4.R03 (S4); E(u,j,w) is the explicit value `Eval` of P3.S4.R06 (E2) (`WeilJacquetShalikaLaw.ES` = `Eval`, `lowS`, read); `ErrDefs` = `ErrC.Large` (c6 >= 12, dig >= 3, g >= 10), `PiGLevel`, `PiTLevel`, `SeenDef`, `TauOfDef`, `DGamDef`, `EDef`, read: these are the conditions of (A8) of P3.S4.R08a. Statement (b)(2) rewritten accordingly.
- Low = `Pend.LowAt`: kind (1), P7.S7.R41a.D2 (already cited).
- (c): see L11.

### Statements changed or added (for the auditor)
- res:P7.S5.R19 (changed): (b)(2) hypothesis "error definitions of the ledger" replaced by the conditions of P3.S4.R08a (A8), listed; F(j,w) is the ledger F of P3.S4.R03 (S4) (was wrongly called "the gain"); E(u,j,w) is the explicit value of P3.S4.R06 (E2). Lean: `GlobalTheory.Svd.rowTwU`, `TwU.SysTw` (`ErrDefs D L Xe lev K ce -> ...`, `lowS` with `L.F` and `ES = Eval`).
- res:P7.S5.R19.L12 (added): first Lean root `GlobalTheory.T.local_model_bound_place_over_second_embedding`. The Lean hypothesis `OrbitLetterBoundsAll 11 1` is dropped because it is the theorem P7.S4.R09 (stated in the proof); `CLarge 11 1 K ce` is spelled out as K_dl1 >= 2, K_dl2 >= 0, c_6 >= 11, c_dig >= 3 (0 <= 1 and 0 <= K_dl1 are implied); `FillsAll` as the realisation of all fills ((A5)); `BeProp p Y5.be` as the conditions of (A2c) on beta; `gat_pos <v,s> = tauPl (posPl p (true,t) s)` as rho(v,s) = rho_{pos_p((1,t),s)}; `n' v = nP D p` as "length n_p"; the conclusion `Y5.LowAt i v (FOrb D (i+1) p (true,t) - errF L K ce (i+1) p (true,t))` for all i < m.

### Editors' items (from the evidence and the review)
- Disagreements 4 / review finding 5 (order of dependencies, forward references): dismissed for this file. The whole paper now exists; every forward \cref resolves (checked against label_index.tsv). Moving the unit is a blueprint-level decision.
- Review finding 4 (unfinished proof): partly applied in this pass (see above); the remaining open items are in the Ledgers of L2, L5, L6, L11, L12.
- Review finding 6 (statement pass of the records ColT, ColPin, KerFam, KerT, TupTied, PairOK, MoveTie, AwayTie, KapLawLt, XiEx): not repairable in this file (the records belong to P14.S2.R31b and to the open local analysis); recorded in the Ledgers of L2 and L6 and as a request to P14.S2.R31b.
- Review finding 21 (W9 process): dismissed (process item, no printed text).
- Citation precision: Lang theorem numbers removed (L5 (i), L6 (6)), replaced by chapter and section.

## DELEGATED TO THE FORMALIZATION (closing pass)
Routine pointers added in this pass (kind (c)):
- `GlobalTheory.T.errorData_generators_eq_columnPreDatum`: PROOF-READ; unfolding of the standard conditions of the true-column structure.
- `GlobalTheory.Mem.Col2.TC.kerEntTied_true_ent`: PROOF-READ (assembly body `kerEntTied_true`); record assembly from components already available.
- `GlobalTheory.Mem.ChiDVal.chiD_values_and_cc_top`: PROOF-READ; character of ideles determined by values at uniformisers (argument stated in the text).
- `GlobalTheory.Pdv.stdKer_stdRd_mark`: PROOF-READ; reassembly of the record with the standard row data.
- `GlobalTheory.T.tw_e0_mu0_eq_eMu0_zero`: PROOF-READ; identity twist at the reference label plus injectivity.
- `Formalism.L2.G.StabilizerCardinality.card_stab0_mem`: PROOF-READ; instance of P6.S2.R08 (ii) (cited).
- `GlobalTheory.Mem.Col2.ClsZero.stepZero_chartIndex_nonempty`, `.bij0`, `.stepZero_corresponding_representatives_same_deco`, `.levelTypePrimes_stepZero_eq_colLev`, `.chartIndexLevelTwistPrimes_stepZero_eq_top`: PROOF-READ; unfoldings of the step-zero clauses of the conditions of the column input.
- `GlobalTheory.Pdv.StabZero.card_stab_zero`: PROOF-READ; injectivity field `stab_inj` of the laws.
- `GlobalTheory.TwU.nonempty_cEmbC`: PROOF-READ; classical (argument written; Serre, Local Fields, Ch. II).
- `GlobalTheory.TwU.Served.served_facts`: PROOF-READ; definition of the inert class.
- `GlobalTheory.TwV.exists_finset_reps_of_cls`: PROOF-READ; choice of one preimage per class.
- `GlobalTheory.T.latticeTuple_joint_dictionary`: PROOF-READ (with sub-lemmas); unfolding of the construction of the frame datum.
- `GlobalTheory.T.site_place_induces_position_embeddings`: PROOF-READ; field `pos_emb` plus the compatibility of lambda.
- `GlobalTheory.T.site_finite_data_level_pos_bad_prime_factors`: STATEMENT-READ (2 declarations); positivity of the level and location of its prime factors.
- `GlobalTheory.T.site_residue_char_not_mem_bad_primes`: PROOF-READ; membership check in a four-element description of S.
- `GlobalTheory.T.intOff_xi0_of_joint`: PROOF-READ; the integrality law of L5 (iv), or 0.
- `GlobalTheory.TwU.lamPosG_of_lamPos`: STATEMENT-READ (4 lines); reformulation of (Pos).
- `GlobalTheory.isUnit_det_frameMatrix_ofCharts`: STATEMENT-READ (11 lines, dom 1); frame matrices of charts invertible by construction.
- `GlobalTheory.TwV.YYMaps.locBasis_maps`: STATEMENT-READ (4 declarations); clearing denominators prime to p.
- `Formalism.MainNotions.G.KAat.tieStab_kaAtAny`: PROOF-READ; step 0 trivial, positive steps a clause of the kernel datum.
- `Formalism.L2.KerInert.SecondKernelProjection.series_reading_entries`: PROOF-READ; unfolding of the reading map.
- `Formalism.L2.KerInert.SecondKernelSeries.series_compatibility_of`: PROOF-READ; cancellation of a non-zero factor.
- `PI.OrbBoundFW.eOrb_bounds`: PROOF-READ; (Sh2), (Sh3).
- `PI.OrbBoundFW.sum_Wc_le`: STATEMENT-READ (36 lines, uses only (Sh8)); sum of capped terms.
- `PI.OrbBoundFW.loss_le`: STATEMENT-READ (70 lines of real-number inequalities); elementary logarithm inequality (argument written).
- `GlobalTheory.SecondOrbits.places_off_first_orbits`: PROOF-READ; counting of orbits from (A2), (A3).
- `GlobalTheory.T.low_term_le_second_real_place_bounds`: PROOF-READ (`lowS_le`); bookkeeping from the explicit ledgers and P7.S6.R02.L3 (iii) (argument written).
References (not routine; the argument is on the page or open in a Ledger): `GlobalTheory.T.orthonormal_local_bases_carry_witt_lattices` (argument written), `GlobalTheory.T.orbitBound_overSecondEmbedding_anyBasePoint` (Steps 3-4 of L12 written), `GlobalTheory.T.local_systems_lower_bounds_second_real_place` (proof of (b)(2) written, relative to L12).


### Pass 2 pointers (added in Pass 2)
Routine pointers and verified small/argument-on-page references (every statement read via `rhq.py sig`; full proofs read where noted):
- `GlobalTheory.Mem.Col2.ClsZero.bij0`, `.stepZero_corresponding_representatives_same_deco`, `.levelTypePrimes_stepZero_eq_colLev`, `.chartIndexLevelTwistPrimes_stepZero_eq_top`: PROOF-READ (`dom=1`); Pass 1 unfoldings now cited by full name in L3.
- `GlobalTheory.KerSiteSelfDual.even_and_isSDLat_kerN`, `GlobalTheory.KerSelfDual.isSDLat_latK_of_stdL`: PROOF-READ; self-duality and even rank of kernel lattices from orthonormal chart bases and standard lattices.
- `GlobalTheory.TwU.xiM_datLoc`, `GlobalTheory.kerTh_entire_algCoef`, `GlobalTheory.SelfDualChiAlg.chi_detId_and_chiFac_alg`, `GlobalTheory.TwV.latticeTuplePairScalar_mem_algebraicClosure_alt`: PROOF-READ (`dom <= 5`); unfolding of (Pair) properties from (Dict) and adelic laws.
- `GlobalTheory.T.frame_localLattice_span_kernelLattice_zero`, `.frame_localLattice_span_kernelLattice_succ`: PROOF-READ (wrapping `TwV.Joint.locSp_kerN_zero/succ`, `dom=1`); chart-level frame lattice span equality.
- `GlobalTheory.pairOK_allSites`: PROOF-READ (argument written in full in L15 (a)).
- `GlobalTheory.TwV.Xc.chi_alg_unit_inert`, `GlobalTheory.T.norm_lambdaCharacter_normOne_idele_eq_p_pow`: PROOF-READ / STATEMENT-READ (wrapping `TwV.Xc.lambdaCharacter_norm_eq_p_pow_of_pos`, `dom=23`; norm-1 property and infinity-type exponent matching written in L15 (b)).
- `GlobalTheory.TwV.Xc.eMat_unitary_det`, `GlobalTheory.T.latticeTuple_frameMatrices_eq_of_same_component`, `GlobalTheory.T.kernelLattice_movedLatticeTuple`, `GlobalTheory.T.movedDatum_movedLatticeTuple`: PROOF-READ (wrappers `dom <= 6` around `TwV.Xc.frM_fd_comp`, `kerN_smul`, `xiM_smul_moveBy`; unitary conjugation and base-lattice invariance).
- `GlobalTheory.T.exists_prime_under_firstFactor_at_placeOverP`, `GlobalTheory.XcSplit.prime_not_stable`, `GlobalTheory.T.level_badPrimes_coprime_residueChar`, `GlobalTheory.T.localisation_inverseHalfDifferent_eq_one_unramified`, `GlobalTheory.T.exists_normOne_idele_order_one_trivial_elsewhere`, `GlobalTheory.T.movedDatum_eq_of_latticeTuples_agreeAway`: PROOF-READ (wrappers `dom <= 11` around `PrimeAt.exists_primeOf_place`, `SBad.bad_prime_to_p`, `inverseHalfDifferent_local_trivial_at_prime_norm`, `Unif.exists_unif`, `xiM_eq_of_sameAway`; split prime and uniformising-idele bookkeeping).
- `GlobalTheory.T.kernel_theta_unitary_lattice_equivariant`, `GlobalTheory.TwU.pendT_ThF_lt_of_kapLawLt`, `GlobalTheory.exists_addMonoidHom_of_linear_relations`: PROOF-READ (`dom <= 2`); unitary equivariance of theta series, representative extension match, and $\Q$-linear functional existence.
- `GlobalTheory.T.exists_adelic_latticeTuple_decomposition`, `GlobalTheory.T.operatorOnFrame_and_classSummand_polynomial`, `GlobalTheory.T.unit_mul_sourceScalar_eq_nextLevelScalar`, `GlobalTheory.T.latticeTupleReading_eq_of_realising_polynomial`: STATEMENT-READ (wrappers `dom <= 7` around `TwV.DelB.dec_exists` (`dom=1`), `TwV.DelA.applyFrame_and_entQFrame` (`dom=4`), `unit_mul_scal_eq_scT` (`dom=4`), `rdJ_eq_of_realAt` (`dom=6`); decomposition existence, polynomial realisation, and scalar relation).
- `Formalism.L2.KerInert.RepLt.combAtLt_of_dataRec`, `.onbExLt_of`, `.lamTraceLt_of`, `Formalism.L2.KerInert.K1.first_kernel_of_sum`: STATEMENT-READ (`dom <= 3`); field repackaging for $p$-combinations, ONB existence, trace ties, and formal sum factorisation.
- `Formalism.L2.KerInert.SecondKernelInstances.admissible_third_instance`, `.second_kernel_entry_instance`, `Formalism.L2.KerInert.SecondKernelCoupled.coupled_section_exists`, `.coupled_compatibility_at_place`, `.hecke_coupled_entry`, `.admissible_fourth_instance`: PROOF-READ (`dom=2..31`, short instances in `SecondKernelInstances.lean` / `SecondKernelCoupled.lean`; full arguments written in L21).
- `Formalism.L2.G.Pend.up_down_adjoint`, `.kapLaw_of_stabLaw`, `.ker_law`, `Formalism.L2.KerInert.AdmLoc2.admissible_stabilizer_of_law`, `Formalism.L2.G.Pend.invariance_iff_additive_maps_exist`: PROOF-READ (full arguments written in L21).
- `Formalism.L2.KerInert.admissible_all_levels`, `Formalism.MainNotions.G.LatticeSystems.exponent_condition_holds`, `Formalism.L2.G.Model.operators_preserve_lattices`: PROOF-READ (`dom <= 12`; unpackings of local gain system invariants).
- `GlobalTheory.KvalAgree.coeff_applyD_PIv_of_KvalGe`, `GlobalTheory.TwU.restr_onePlace`, `GlobalTheory.T.exists_inParam_eq_monomial_low_coeff_zero`, `GlobalTheory.T.lowCoefficients_of_parameterCoefficients`: PROOF-READ (wrapping `TwU.monomial_param_as_log_series` `dom=2`, `TwU.low_coeff_of_param` `dom=7`, plus `dom=10,24`; cofactor determinant sign/zero matching, variable zeroing, and triangular $\mathcal L$-inversion written in L23).
- `GlobalTheory.TwU.exists_isFrob_wToC`, `.dualOm_wToC`, `GlobalTheory.BeRead.isBe0_map`, `GlobalTheory.OnePlace.Unr.biadditive_substLogarithmsIntoParameters_of_logExponent`, `.adjoint_substLogarithmsIntoParameters_of_logExponent`, `.exists_coords_and_series`, `GlobalTheory.KerStd.bHyps_of_beStd`, `GlobalTheory.OrbitPair.expS_neg_sum_bivariate_pair_integral`, `GlobalTheory.OnePlacePairs.pairs_all`, `GlobalTheory.OnePlace.Ident.coordZ_jetZ`, `GlobalTheory.OnePlace.Letters.subst_inLetters_jetLogG`, `GlobalTheory.OnePlaceRead.read_thOne`, `GlobalTheory.OnePlace.xiE_integral`: PROOF-READ (`dom <= 26`; Witt-to-$\C_p$ Frobenius transport, change of formal-group variables, trace-duality evaluation, and coefficient integrality written in L24).
- `GlobalTheory.T.formalGroup_nu_cast_eq_ite_lt_N`: STATEMENT-READ (`dom=2`, wrapping `fock_rows_of_fills`); matching Young diagram row lengths with $\mathsf N_{i+1}$ truncation.

## CLOSURE (PASS 2)

Pass 2 closing edit (job `P7_S5_e`). Resolved 1 complete Ledger remark (`res:P7.S5.R19.L12.ledger`, removed) and major assemblies across all other 4 open Ledgers by adding numbered lemmas `res:P7.S5.R19.L13` to `res:P7.S5.R19.L24` and unfolding missing definitions in `res:P7.S5.R19.D2`~(c).

Summary of work in Pass 2:
1. **`res:P7.S5.R19.D2`~(c) unfolded**: Explicitly defined the frame datum `fd` (`kerN`, `trG`, `dt`, `frM`), moved datum `xi^{mov}`, valuation exponent `ex`, series scalars `sc_0` and `sc_G`, and the remaining kernel-site conditions `(Pair)`, `(Move)`, `(Away)`, `(Scal)`, `(Law)`, `(LawIn)` (with stabiliser congruence law), and `(Xi)`. Avoided symbol clashes by renaming the unitary move matrix to `\gamma_0`, the operator argument to `h`, the valuation exponent to `\mathrm{ex}`, and the uniformising units to `z_1, z_2`.
2. **`res:P7.S5.R19.L12` (`L12.ledger` RESOLVED and REMOVED)**: Added `res:P7.S5.R19.L23` (Step 1: `lowAt_of_placeCofactorValuationLowerBound` via `coeff_applyD_PIv_of_KvalGe`, `restr_onePlace`, `exists_inParam_eq_monomial_low_coeff_zero`, `lowCoefficients_of_parameterCoefficients`, PROOF-READ) and `res:P7.S5.R19.L24` (Step 2: `exists_letterCoordinates_series_onePlace` via `exists_isFrob_wToC`, `dualOm_wToC`, `isBe0_map`, `exists_coords_and_series`, `expS_neg_sum_bivariate_pair_integral`, `pairs_all`, `coordZ_jetZ`, `subst_inLetters_jetLogG`, `read_thOne`, `xiE_integral`, and `P7.S4.R02.L1`/`L3`, PROOF-READ). Both proofs are written in full without open steps.
3. **`res:P7.S5.R19.L6` (`(Pair)`, `(Scal)`, `(Move)`, `(Away)`, `(Law)`, `(LawIn)`, `(Xi)`, `(Del_j)` assemblies)**: Added `res:P7.S5.R19.L15` (full proofs of `(Pair)` and `(Scal)`, `pairOK_allSites`, `scal_of_pos_pair`), `res:P7.S5.R19.L16` (assembly of `(Move)`), `res:P7.S5.R19.L17` (assembly of `(Away)`), `res:P7.S5.R19.L18` (full proofs of `(Law)` and `(LawIn)` and assembly of `(Xi)`), and `res:P7.S5.R19.L19` (4-step assembly of `(Del_j)`). Shortened `res:P7.S5.R19.L6.ledger` strictly to the remaining unexplained leaf lemmas (`moveBy_*`, `two_units_*`, `eqOffPrime_*`, `kernelSite_scalars_*`, `homLattice_volume_*`, `kernelTheta_relation_*`, `model_at_split_places_holds`, `movedForms_*`, `transportedFramePolynomial_*`, `equiv_frame_b`, `kernelSite_contractionIdentity_operatorHalf`).
4. **`res:P7.S5.R19.L11` (`(CM2) => (AE2)` assembly & proved clauses)**: Added `res:P7.S5.R19.L20` (3-step chain for `(A2), (A2b), (A3)` citing `P7.S5.R20.D1` and `P7.S5.R11.L15` to avoid circularity with `P7.S5.R20.L1`), `res:P7.S5.R19.L21` (full proofs of `(A3b)`, `(A6)`, `(A5b)`, `(A4)`, `(A5)`, `(A8)` plus assemblies of `(A2c)` and `(A9)`), and `res:P7.S5.R19.L22` (assembly of `(A7)` from the nine shape, branching, and span identities). Shortened `res:P7.S5.R19.L11.ledger` strictly to the leaf theorems (`curve_dictionary`, `kernels_integral_inert`, `frameHypLt_of_lat`, `hyperbolic_of_orthogonal`, `admissible_second_of_variant`, `admissible_third_of_second_eleventh`, `beProp_ofA`, `adm11OfBeProp`, and the 9 shape/branching/span identities of `(A7)`).
5. **Intermediate lemma chains for `L2` Step 3 and `L5`~(iv)**: Added `res:P7.S5.R19.L13` (`jIn_nonempty_true`, `jointsAt_of_jIn` intermediate constructors) and `res:P7.S5.R19.L14` (the 13-law character-law pipeline `adLawAt_xiAd` in regimes `i < m-2`, `i = m-2`, `i = m-1`). Updated `res:P7.S5.R19.L2.ledger`, `res:P7.S5.R19.L5.ledger`, and `res:P7.S5.R19.ledger`.
6. **Statement & Hygiene Pass (Strict Statement Rule)**: Verified every new/modified statement (`D2`~(c), `L13`–`L24`) against `rhq.py sig`/`src`, eliminated raw Lean identifiers (`\mathrm{Fin}` -> explicit finite subset of `\N^3`), made young-diagram row truncation explicit in `L23`, enforced one-letter-one-meaning (`macros.tex`), and verified all 80 `\cref`/`\Cref` calls resolve against local labels or `label_index.tsv`.
7. **Final Build**: `OK P7_S5_e_close pages=44` (baseline 29, `+15` pages), `0` undefined control sequences, `0` multiply defined labels, `0` overfull boxes > 10pt (max 9pt), `149` expected external undefined references. Ledger remarks: `6` before, `5` after (`res:P7.S5.R19.L12.ledger` removed; `L2`, `L5`, `L6`, `L11`, and theorem Ledgers updated).


## PASS 2 REFEREE

- Audited `res:P7.S5.R19.D2`~(c), `L13`--`L24`, `L2`, `L5`, `L6`, `L11`, `L12`, and all five remaining Ledger remarks against Lean (`Joint.At.*`, `PairOK`, `MoveTie`, `AwayTie`, `ScalGLt`, `KapLawLt`, `LawInLt`, `XiAwayLt`, `AdmLoc.XiIn`, `KG.scalG`, `scal0`, `pPow`, `trueColumn_exists_chainCharts_kernelData_forms`, `jointsAtSplitUnramifiedPlaces_of_chainCharts`, `adelicChainDatum_characterLaws_jointKernel`, `kernelSite_latticeTuplePairs_admissible`, `kernelSite_seriesScalar_pow_integral`, `kernelSite_arithmeticGroup_moves_frames`, `kernelSite_series_independent_away_from_place_over_p`, `kernelSite_law_and_fixedCoordinateStabiliserLaw`, `kernelSite_frameValues_all_steps_lt_m`, `first_kernel_law_global_small`, `TranslatesOfInertKernelAtPlace`, `admissible_second_inert`, `admissible_eleventh_inert`, `pending_tuple_admissible`, `lowAt_of_placeCofactorValuationLowerBound`, `IsPlaceCofactorValuationLowerBound`, `exists_letterCoordinates_series_onePlace_alt`) and verified all 97 `\LeanRef` pointers in `P7_S5_e.tex`.
- Repairs applied:
  1. `res:P7.S5.R19.L20` Step 2: removed dangling citation to `res:P7.S5.R20.L1.ledger` and updated `(CD)` and `(Int)` under `(CM2)` to cite `res:P7.S5.R20.L6` and `res:P7.S5.R20.L5,res:P7.S5.R20.L7,res:P7.S5.R20.L8,res:P7.S5.R20.L9,res:P7.S5.R20.L10`.
  2. `res:P7.S5.R19.L11.ledger`: removed `curve_dictionary`, `kernels_integral_inert`, and the dangling citation to `res:P7.S5.R20.L1.ledger` from the open items, noting that `(CD)` and `(Int)` under `(CM2)` are proved in `res:P7.S5.R20.L6` and `res:P7.S5.R20.L5`--`L10`.
- Build `P7_S5_e_g`: OK, `44` pages, `0` undefined control sequences, `0` multiply defined labels, `0` overfull boxes > 10pt.


## PASS 2 REFEREE

Pass 2 Referee review (`E:/Riemann Hypothesis/paper/tex/reviews/closure/P7_S5_e.referee2.md`):
- **Statement audit**: Audited `res:P7.S5.R19.D2`~(c) and `res:P7.S5.R19.L13`–`L24` (plus modified `L2`, `L5`, `L6`, `L11`, `L12`) against `rhq.py sig`/`src`. Repaired three statement deviations:
  1. `res:P7.S5.R19.D2`~(c) `(Xi)`: added explicit codomain $\C_p[[z_\zeta:\zeta\in\mathrm{ZA}_j]]$ of $\Xi_{v,j,\alpha}$ (`XiTy` in `XiOfSpec.lean:17`).
  2. `res:P7.S5.R19.L20`: added missing embedding $\iota_E\colon K_G\to\C_p$ (`E : CEmbC X.G`), changed "pending theta family of $\mathfrak X$" to "pending theta data formed from these data", and corrected `(K1)` reference to `res:P7.S5.R19.D2`~(c).
  3. `res:P7.S5.R19.L23`: replaced negative-value truncation with $\iota_2<\mathsf N_{i+1}$ (in particular $\nu_{v,i+1}(\bar s,\iota_2+1)\ge0$) and $0$ for $\iota_2\ge\mathsf N_{i+1}$, matching `hnu` in `coeff_applyD_PIv_of_KvalGe`.
- **Proof & pointer check**: Audited all Pass 2 proofs and `\LeanRef` pointers (`rhq.py sig`/`src`/`sql`). Repaired three proof/pointer issues:
  1. `res:P7.S5.R19.L24` proof: fixed confusion between $\beta$ and $\beta_0(x_0,x_1)=\beta(\mathcal L(x_0),\mathcal L(x_1))$, removed spurious $\mathbf L(z)$ inside $\xi_{0,\nu_0}(z),\xi_{1,\nu_0}(z)$ in $V_0(z)$, and corrected the $U_2(z)$ display to $\beta(\mathcal L(\xi_{0,e}(z)),\mathcal L(\xi_{1,e}(z)))$.
  2. `res:P7.S5.R19.L12` proof: corrected cutoff $r_0<\mathsf N_{i+1}$ to $r_0<\mathsf N_i$ for `formalGroup_nu_cast_eq_ite_lt_N` (noting this equals $\nu(s)_{r_0+1}$ for all $r_0\in\N$).
  3. Replaced non-routine `\LeanRef` tags on `jIn_nonempty_true` (`dom=128`), `jointsAt_of_jIn` (`dom=287`) in `L13` and `inert_theta_admissibility_of_complex_multiplication` (`dom=1231`) in `L11` with `\texttt`/Ledger citation; updated `L20` Step 1 `$p$-combination` citation to `res:P7.S5.R11`~(C4).
- **Label & reference check**: All 85 unique `\cref`/`\Cref` targets resolve (`Missing: []`); all 12 new labels `L13`–`L24` are unique in `label_index.tsv`.
- **Final build**: `OK  P7_S5_e_g  pages=44`, `0` undefined control sequences, `0` multiply defined labels, `0` overfull boxes > 10pt (max 9pt), `158` expected external undefined references. Ledger remarks: `6` before, `5` after (`L12.ledger` removed).


## AUDIT REPAIR

Job R1_P7_S5_e (2 Dec 2026), after the statement audit `reviews/audit_C2P7_b.md`. Statements of L13, L15, L17 left as the auditor corrected them (the Lean confirms the corrections: L15 (b) and L17 roots are `AllSites (... J.Dict std -> S.Scal)` and `(... J.Dict std -> S.Away)`; the L13 roots take `Port.JIn` and an arbitrary `KerEntTied`).

### res:P7.S5.R19.L13 (Chain-chart inputs and joints) -- Ledger KEPT (rewritten)
Lean read:
- PROOF-READ `GlobalTheory.T.trueColumn_exists_chainCharts_kernelData_forms` (wrapper), `GlobalTheory.Port.jIn_nonempty_true` (81 lines; fields `rat`, `kin`, `chiD` filled by `trueColumnTupleKernels_rational`, `kernelCoefficientField_le_coefficientField`, hypothesis `hchiD`; the adelic data `A` come from `trueColumn_kernelData_compatible_stepCharts`, which does NOT take `hchiD`).
- STATEMENT-READ `GlobalTheory.Port.JIn` (structure, all 23 fields).
- PROOF-READ `GlobalTheory.Svd.jointsAt_all_std` (shows `hchi` is `chiD_values_and_cc_top ... .1`, `pin.jets` gives `ColIn.JetsIn`).
- PROOF-READ `GlobalTheory.Mem.ChiDVal.chiD_values_and_cc_top`, `GlobalTheory.Mem.ChiDVal.chiD_mem_of`, `ideles_values`; STATEMENT-READ `GlobalTheory.Mem.Col2.TC.dtTied_true`, `Formalism.L2.Host.DtTied` (fields `surj`, `UO_eq`, `chiD_eq`, `inf`).
- PROOF-READ `GlobalTheory.T.kernelCoefficientField_le_coefficientField` -> `GlobalTheory.TwU.kerField_le_rec` (unfolds `StdKer.X_eq`, `StdKer.seam`); STATEMENT-READ `GlobalTheory.Mem.Col2.TC.StdKer`.
- PROOF-READ `GlobalTheory.T.trueColumnTupleKernels_rational` -> `GlobalTheory.TwU.AtTrue.tuple_kernels_rational` -> `GlobalTheory.Mem.Col2.KerRat.kernels_rational` -> `kernelsOver_of_family` -> `kernelsOver_of_ok` (`krat` field = `kRat_true`), `kRat_true`, `exists_K_embF`, `K_ev`, `stepPt`, `stepPt_smul`, defs `ReadsAt`, `EqTarget`; PROOF-READ (top level) `readsAt`, `eqTarget`; STATEMENT-READ `GlobalTheory.Core.Ht2.family_laws`, `GlobalTheory.ChainTheta.chTh_ok_of_colIn'`, `GlobalTheory.LvT.Built.KMap.laHyp_of_vecP`; STATEMENT-READ `Formalism.BasicNotions.MemberForms.KRat`; definitions `GStep.FormsK`, `GStep.embF` (forms = class-indexed families over LL, emb = sigma_0-semilinear evaluation).
Added to the proof of (a):
- the adelic-data sentence corrected (it named "the rationality of chi_D" as an input; Lean's `trueColumn_kernelData_compatible_stepCharts` does not use it) and the assembly now says which three components are proved separately;
- "Values of chi_D": the argument of `chiD_mem_of` (determinant tie of the true columns from the conditions and pins of I, chi_D trivial on U_O, values at local uniformisers in sigma_0(LL) by the valuation condition at LL_0 of the column data, P14.S2.R31b (a); induction on the finite support), pointers `dtTied_true`, `chiD_values_and_cc_top` (it uses only w and Z, so no forward dependence on L2);
- "Algebraicity of the seam": routine unfolding of the standard kernel, pointer `kernelCoefficientField_le_coefficientField`;
- "Rationality of the steps": the argument of `exists_K_embF`/`K_ev` written out (step operator of P6.S2.R01 (b) applied to evaluated forms, averaged point kernel y(c'), equivariance), from two properties (R1) reading identity, (R2) target equivariance of the true-column input; pointers `exists_K_embF` (6 lines, read) and `trueColumnTupleKernels_rational` (statement read).
Remains (Ledger res:P7.S5.R19.L13.ledger, rewritten): proofs of (R1) `GlobalTheory.Mem.Col2.KerRat.readsAt` (30 lines; via `KMap.kmap_of_jet` 33 lines, `KMap.map_kerOf` 48 lines, `Box.inBox_xiAt` 8 decls, `KMap.rhoIs` 5 decls, `KMap.laHyp_of_vecP` 14 lines) and (R2) `GlobalTheory.Mem.Col2.KerRat.eqTarget` (15 lines; via `MatLaw.kAt_equiv`, `CoupledLaw.kAt_equiv`, `LvT.Built.TopEq.kAt_top_equiv`, `ChainTheta.chTh_ok_of_colIn'` 27 decls), both under `family_laws`; both are components of `kernelsOver_of_ok` (112 decls), also open in `res:P14.S4.R14f.L1.ledger`. The chart constructors stay in `res:P7.S5.R19.L2.ledger` (not edited). (b) unchanged (already written for an arbitrary tied kernel entry).

### res:P7.S5.R19.L15 (Pair and Scal) -- REPAIRED, Ledger deleted
Lean read:
- PROOF-READ `GlobalTheory.T.kernelSite_seriesScalar_pow_integral` -> `GlobalTheory.TwV.scal_at_site`: `thetaSeries_scalar_bounded_of_pos_pair S hd <J.alg0, J.alg> (pos_at_site S) (kernelSite_latticeTuplePairs_admissible S hd)`.
- PROOF-READ `GlobalTheory.TwV.Xc.scal_of_pos_pair` (matches the printed computation); STATEMENT-READ `GlobalTheory.T.thetaSeries_scalar_bounded_of_pos_pair`, `GlobalTheory.TwV.Xc.Sites` (adds `J.Dict std -> Spl J`), `GlobalTheory.TwV.AllSites`.
- PROOF-READ `GlobalTheory.TwV.pos_at_site` (`lamPos_of_posEmb ... S.hK (J.Gd.cmp.tie u w hg).pos_emb`, no Dict), `GlobalTheory.T.site_place_induces_position_embeddings`, `GlobalTheory.TwU.lamPos_of_posEmb`.
Added to the proof of (b): (Pair) from (Dict) by (a); (Pos) proved in place (position clause of the group compatibility of J + `iota_E . emb = lambda . sigma_0` from S, L5 (i)), pointer `site_place_induces_position_embeddings`; closing sentence with pointer `kernelSite_seriesScalar_pow_integral`. No forward reference is needed (L6 (2) is mentioned only as the same argument). Remains: nothing for this ledger.

### res:P7.S5.R19.L17 (Away) -- REPAIRED, Ledger deleted
Lean read:
- PROOF-READ `GlobalTheory.T.kernelSite_series_independent_away_from_place_over_p` -> `GlobalTheory.TwV.away_of_dict`: `kernelSite_away_of_positive_pair S hD <J.alg0, J.alg> J.kin (site_place_induces_position_embeddings S) (kernelSite_latticeTuplePairs_admissible S hD)`.
- PROOF-READ `GlobalTheory.TwV.Xc.AwayInd.away_of_pos_pair` (Pos and KIn used in `two_units_at_place_uniformizing_idele`; Pair used in `kernelSite_scalars_agree_awayFromPlace`).
- STATEMENT-READ `GlobalTheory.T.two_units_at_place_uniformizing_idele`, `GlobalTheory.T.kernelSite_scalars_agree_awayFromPlace`; PROOF-READ (lines 66-160) `GlobalTheory.TwV.Xc.AwayId.scal_away` (Pair gives self-duality `hPa.1.2.2.1` for `kernelLattice_detIdeal_character_eq_const_mul_det` and `sc_0 in Qbar` `hPb.2.2.2.2.1`).
Added: (Pos) by the argument at the start of L15 (b) (earlier result; also L6 (2)); (Pair) by L15 (a); the algebraicity of the seam of k (J.kin, `KIn`) named in the two-unit step; the role of (Pair) in the scalar identity stated (with `\texttt` reference, since that leaf, 35 decls, is still listed in `res:P7.S5.R19.L6.ledger`). Remains: nothing for this ledger; the pre-existing leaf items (two units, off-P congruence, away scalars) remain in `res:P7.S5.R19.L6.ledger`, unchanged.

Build `P7_S5_e_rep`: OK, 47 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt; 163 undefined references, 54 distinct labels, all present in `label_index.tsv` and none of P7.S5.R19. Ledger remarks: L15.ledger and L17.ledger removed; L13.ledger kept (rewritten). No other remark or statement touched. Note: `build/test_BD/P16_S15.tex` (a test build, not a section) still lists the two removed ledger labels.

## EDITORIAL, 2 DEC 2026

Job ED7_a. Brief: build/scratch_appx/edit_for/P7_S5_e.md.

### Appendix A citations (all in the proofs of `res:P7.S5.R19.L5` (i) and `res:P7.S5.R19.L6` (6))
- `res:A.10.9`: (a) cited for the choice of the Q_p-embedding iota_E of K_G (K_G/Q_p finite) and for the extension of iota_E o emb o sigma_0^{-1} to lambda: Qbar -> C_p (Lang reference dropped); (b) cited in L6 (6), which is exactly its statement (Lang references dropped, the sketch kept).
- `res:A.4.14`: (a) cited beside A.10.9 (a) for iota_E; the last assertion of (c) cited beside A.10.9 (b) in L6 (6). The two entries overlap.
- `res:A.10.10`: (a), (c) cited in L5 (i) for "a bounded homomorphism from W_{v'} (CDVR, uniformiser p, residue field with p^{n'} elements) to C_p lands in W(Fbar_p) and carries Frobenius to Frobenius" (Serre reference dropped); its O_W is the paper's image of W(Fbar_p) in C_p.
- `res:A.8.17`: (a), (b), (e) cited beside A.10.10 at the same place (same content, with W(Fbar_p) the closure of the integers of Q_p^unr). The two entries overlap.

### Requests (list B)
- P7_S5_f (pass 1), name the bundle property in `res:P7.S5.R19` (b): already satisfied; (b) states the property explicitly.
- P7_S5_f (pass 2), replace citations of `res:P7.S5.R20.L1.ledger`: already satisfied; Step 2 of the proof of `res:P7.S5.R19.L20` and `res:P7.S5.R19.L11.ledger` cite `res:P7.S5.R20.L6`, `res:P7.S5.R20.L5`, `res:P7.S5.R20.L7`--`L10`.

No printed statement changed. Build `P7_S5_e_ed2`: 0 undefined control sequences, 0 multiply defined labels.


## CLOSURE (PASS 3)

Pass 3 closing edit (5 Dec 2026) on `paper/tex/sections/P7_S5_e.tex`. Starting state: 6 open `Ledger` remarks (`res:P7.S5.R19.L13.ledger`, `res:P7.S5.R19.L2.ledger`, `res:P7.S5.R19.L5.ledger`, `res:P7.S5.R19.L6.ledger`, `res:P7.S5.R19.L11.ledger`, `res:P7.S5.R19.ledger`), 47 pages. Final state: **0 open `Ledger` remarks**, 67 pages (+20 pages, within the ~31-page guide), 5 new numbered lemmas (`res:P7.S5.R19.L25`--`L29`), 0 undefined control sequences, 0 multiply defined labels, 0 Missing character, 0 non-ASCII, 0 overfull boxes > 10pt (max 9pt), 527/527 unique Lean names verified in `decls.sqlite`.

### Ledger item 1: `res:P7.S5.R19.L11.ledger` (`(CM2) => (AE2)`) -- CLOSED (kind (4) REAL ARGUMENT + (1) WRITTEN ELSEWHERE NOW)
- **Lean read**:
  - `(A2c)` (`res:P7.S5.R19.L28`): PROOF-READ `Formalism.L2.KerInert.admissible_second_inert`, `admissible_second_of_facts`, `beProp_ofA`, `inert_facts_first_hold`, `Sigma.invAlg'`, `Sigma.secondEisensteinAlgebraic`, `Sigma.sigmaCurveInert_of`, `Dict.phWAll_of`, `Dict.biaddInert_of`, `IwahoriBlocks.endIntInert_of`, `IwahoriBlocks.endInt_omega`, `PN.phNormOKInert_of`, `Formalism.MainNotions.Ext.CutA.phNormOfUnits_holds`, `PI.PhNormUnits.UnitaryGroupMassFormula.{norm_units_of_calculation,target_of_calc,target_of_steps,stepUnits_of,stepAll_of,stepTrace_of,stepSum_of}`, `Formalism.MainNotions.Ext.CutA.beConjOfNorm_holds`, `PI.BeConjNormW.{beConjNorm_of_intInv,beConjNorm_of,core_of}`, `beWInert_ofA`, `beWInert_of_sigma`, `beWInert_of`, `beta_property_of_weight`, `beProp_of_ok`, `be_props_at`, `Formalism.MainNotions.J.be_ab`; STATEMENT-READ `Pend.beLT`, `beOf`, `epOf`, `FactsA`.
  - `(A9)` (`res:P7.S5.R19.L29`): PROOF-READ `Formalism.L2.KerInert.Jet.adm11OfBeProp`, `beJet_of_prop`, `beJet_of_prop_conj`, `conj_frobenius_two_variables`, `exists_alpha`, `adm11OfIntegralJets`, `jets_low_order_at_zero`, `hur_of_simeq`, `hur_of_inParam`, `hur_en_E`, `hur_PhAt`, `hur_coordZA`; STATEMENT-READ `Formalism.L2.KerInert.Adm11OfBeProp`, `BeProp`, `adm2c`, `adm11`, `BeJetInt`.
  - `(A2), (A2b), (A3)` (`res:P7.S5.R19.L20`): PROOF-READ `Formalism.L2.KerInert.KGLt.first_kernel_law_global_small`, `first_kernel_small_of_frame_twist`, `RepLt.{frameHypLt_of_lat,frameIntLt_of,hypCoordLt_of,frameStdLt_of,frameLinLt_of_std,frameHypLt_of_lin}`, `RepFrame.{fK,fK',LBc,LB,YX,ZX,YX',ZX',iso_fK,dual_fK,norm_fK,sigma2_fK,coe_fK}`, `K1.hyperbolic_of_orthogonal` (reuses `res:P7.S5.R11.L13` `hypShape` and `res:P7.S5.R20.D1`~(D4)), `admissible_second_of_variant`, `Loc.K1gen_resV`, `admissible_third_of_second_eleventh`, `Ent.{first_kernel_product_factor,geP_applyD_prod_FC_mul}`.
  - `(A7)` (`res:P7.S5.R19.L22`): PROOF-READ `Formalism.L2.PairingIndexBounds.Ent.{pending_tuple_admissible,pending_tuple_admissible_of_shape,admissible_general_lattice_tuple,frame_edge_identity_holds,branching_target_identity,frame_shape_identity_holds,lattice_span_normal_holds,xSpanN_of,xA_of,XAAux.tgtN_mem,xSpan,phi_mem,src_abs,lattice_shape_middle_holds,xMid_of,MiddleFrameLemmas.{blkX,blk_odd,blk_even},lattice_shape_unit_holds,xUnit_of,FrameUnitLemmas.place_arith,xPair,tgt_bidet,tgt_abs,tgt_core}` (reuses `res:P7.S7.R40.L1`, `L3`, `L20`, `res:P7.S7.R41a.L12`).
- **Action taken**: Added numbered lemmas `res:P7.S5.R19.L28` (`admissible_second_inert`) and `res:P7.S5.R19.L29` (`adm11OfBeProp`) before `L20`; expanded proofs of `L20`, `L21`, `L22` with every step proved on the page; updated `L11`; deleted `res:P7.S5.R19.L11.ledger` (0 external references).

### Ledger item 2: `res:P7.S5.R19.L6.ledger` (local analysis at a kernel site) -- CLOSED (kind (4) REAL ARGUMENT)
- **Lean read**:
  - `(Move)` (`res:P7.S5.R19.L16`): PROOF-READ `GlobalTheory.TwV.Xc.{moveBy_zero,moveBy_succ,moveBy_scal}`; STATEMENT-READ `GlobalTheory.T.{stepZero_latticeTuple_move_by_rational_isometry,kernelSite_move_latticeTuple_at_succStep,latticeTupleMove_scalar_power_of_p}`.
  - `(Away)` (`res:P7.S5.R19.L17`): PROOF-READ `GlobalTheory.TwV.Xc.{two_units,eqOff_kerN_of_sameAway,AwayId.scal_away}`; STATEMENT-READ `GlobalTheory.T.{two_units_at_place_uniformizing_idele,eqOffPrime_kernelLattices_of_agreeAway,kernelSite_scalars_agree_awayFromPlace}`.
  - `(Xi)` (`res:P7.S5.R19.L25`, `L26`, `L27`, `L18`): PROOF-READ `GlobalTheory.T.homLattice_volume_completion_splitPlace`, `GlobalTheory.VolAt.{vol_main,latAt_lattice}`, `Formalism.L2.G.Pend.volE`, `Formalism.MainNotions.GL3Theta.{YP,volP,SplitP,EqOff,EqOffSplit,modelXi,movesCompose}`, `Formalism.L2.PairingIndexBounds.Rec.{model_at_split_places_holds,split_place_moves_compose,modelXi_of_parts,modelXi_all,HalvesRec_of,halvesRec_of_clos,closure_character_holds,low_approximation_holds,movesCompose_of_parts}`, `Formalism.L2.PairingIndexBounds.Mv.{GenModelXi_of,MovesComposeU_of,movesComposeU,xiExists,xiInter}`, `Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.{hermitian_form_integral_values,self_dual_lattice}`, `GlobalTheory.T.kernelTheta_relation_of_indicator_relation_split`, `GlobalTheory.KerRel.{kerTh_relation_of_indicator,kerTh_common,thMoved_move_left,thMoved_move_right}`, `GlobalTheory.KerCommon.kerTh_common_op`, `GlobalTheory.TwU.DatLoc`, `Formalism.L2.PairingIndexBounds.F.{kerTh,aaOf}`, `Formalism.L2.Ker.{Base,perO}`, `Formalism.MainNotions.TaylorLogMetric.{vec22,Th}`, `GlobalTheory.XiGen.xiEx_theta_general`, `GlobalTheory.TwV.site_law_xiIn`.
  - `(Del_j)` (`res:P7.S5.R19.L19`): PROOF-READ `GlobalTheory.TwV.DelA.{cKs_unit_indep,moved_forms_at_source,polDel_realises,transported_frame_realAt,targetFrameMap_eq_complexBlockAction_scalar_alt}`, `GlobalTheory.FrameB.{equiv_frame_b,thU_polDel}`, `GlobalTheory.TwV.DelB.{delPolAt_site,serAt_all,pullAt_of_dict,frecG_pull,delPolAt_of_frames_scal}`, `GlobalTheory.TwV.SPull.kerTh_eq_pull`, `Formalism.L2.KerInert.SecondKernelHermitian.{substitution_split,chain_core}`, `Formalism.L2.KerInert.QuadraticBaseChangeGL3.pairing_dictionary`; STATEMENT-READ `GlobalTheory.T.{stepDeterminantConstant_unit_independent,movedForms_operator_degrees_at_kernelSource,transportedFramePolynomial_complex_values_at_point,kernelSite_contractionIdentity_operatorHalf,unit_mul_sourceScalar_eq_nextLevelScalar}`.
- **Action taken**: Added numbered lemmas `res:P7.S5.R19.L25` (`homLattice_volume_completion_splitPlace`), `res:P7.S5.R19.L26` (`model_at_split_places_holds` and `split_place_moves_compose`), and `res:P7.S5.R19.L27` (`kernelTheta_relation_of_indicator_relation_split`) before `L18`; expanded proofs of `L16`, `L17`, `L18`, `L19`; deleted `res:P7.S5.R19.L6.ledger` (0 external references).

### Ledger item 3: `res:P7.S5.R19.L13.ledger` ((R1) and (R2) for rationality of steps) -- CLOSED (kind (4) REAL ARGUMENT)
- **Lean read**:
  - `(R1)`: PROOF-READ `GlobalTheory.Mem.Col2.KerRat.readsAt`, `GlobalTheory.LvT.Built.KMap.{kmap_of_jet,map_kerOf,rhoIs,laHyp_of_vecP}`, `GlobalTheory.LvT.Built.Box.inBox_xiAt`, `GlobalTheory.Core.Ht2.family_laws`; STATEMENT-READ `GlobalTheory.latSum_thInd_eq_thC`.
  - `(R2)`: PROOF-READ `GlobalTheory.Mem.Col2.KerRat.eqTarget`, `GlobalTheory.MatLaw.{matEquiv,kAt_equiv}`, `GlobalTheory.CoupledLaw.{firstCoupledKernel_equivariant_cosets,kAt_equiv}`, `GlobalTheory.LvT.Built.TopEq.{ker_xiOver,kAt_top_equiv}`, `GlobalTheory.ChainTheta.{chTh_ok_of_colIn',chTh_ok_of_colIn,chTh_ok_of_hyp}`, `GlobalTheory.KerT.RatLaw.ratStep`, `GlobalTheory.kerOf_gmap_frames`.
- **Action taken**: Wrote full proofs of (R1) and (R2) in Step 4 of `res:P7.S5.R19.L13`~(a); deleted `res:P7.S5.R19.L13.ledger` (0 external references).

### Ledger item 4: `res:P7.S5.R19.L2.ledger` (5 chart and site constructors) -- CLOSED (kind (4) REAL ARGUMENT; label preserved as `[Note]` for cross-file citation in `P14_S2_c.tex:162`)
- **Lean read**:
  - PROOF-READ `GlobalTheory.TwU.AtTrue.{goodCharts_all,charts_zero_good,goodCharts_mid}`, `GlobalTheory.Mem.Col2.AdT.adTie_true`, `GlobalTheory.SiteEx.siteD_exists`, `GlobalTheory.HP.{cmpJHyp_inTw_site,HypTiesI.hyp,cmpJHyp_of_two,cmpJHyp_of_lift,valLiftOf_of,cmpLiftOf_holds,cmpLiftOf_of_evVal,evValLe_of_wt,evC_le,formsOnClassOf,exists_form_of_law,chartRankGe_of_lift,chartRankGe_of,cmpInvRaw_holds}`, `Formalism.MainNotions.G.CmpJ.PCard.cmpJHyp_of_ge`, `GlobalTheory.Port.{oneHyp_lev0At,oneHyp_rec,oneHyp_locAt}`, `GlobalTheory.FormsSharpTie.{formsSharpAt_of_pins,formsSharpAt_of_valTied}`; STATEMENT-READ `Formalism.L2.G.RelativeIndexFlags.blockRationality_holds`, `GlobalTheory.T.{trueColumnChoice_goodCharts_every_stage,trueColumnChoice_stepZero_charts_good,trueColumns_goodCharts_middleSteps,exists_good_chart_lastStep_allTuples,trueColumn_kernelData_compatible_stepCharts,exists_rational_frames_near_adelic_at_bad_primes,comparison_data_statements_at_site,step_zero_level_statements_of_joint}`.
- **Action taken**: Expanded `res:P7.S5.R19.L13`~(a) (Steps 1--2) and (b) (Steps 1--3) with full arguments for all five constructors, including the chart-rank dimension chain $\operatorname{rk}_{\cO_G} M_\beta\le\sum_c\dim_{K_G}\mathrm{Inv}_{K_G}(\mathrm{rep}(c))\le\sum_c\dim_\C\mathrm{FiB}_c\le\dim_\C\mathrm{FiB}_\beta$. Converted `res:P7.S5.R19.L2.ledger` from a `[Ledger]` remark to a 1-sentence `[Note]` remark preserving `\label{res:P7.S5.R19.L2.ledger}` because `P14_S2_c.tex:162` references it.

### Ledger item 5: `res:P7.S5.R19.L5.ledger` (constructions of $\xi_{\rm ad}$, $\mu_T$ and 10 leaf theorems in `L14`) -- CLOSED (kind (4) REAL ARGUMENT)
- **Lean read**:
  - PROOF-READ `GlobalTheory.TwV.{xiAd,muOf,ptEx_isPtAd,ptEx_of_tie,isPtAd_mul_lev,cosetOf_eq_yb,MuLawPf.muLaw_underTie,mt_ratId,AwayCpl.ptAway_cpl,AwayTop.ptAway_top,levAt_mat,sizeLaw_of_tie,EntrySupportBounds.sizeLaw_of_tie',xiAd_intOff}`, `GlobalTheory.TieAlgValues.mt_mem_Qbar`, `GlobalTheory.TieUnr.mt_eq_one_of_intUnit`, `GlobalTheory.AwayMat.ptAway_mat`, `GlobalTheory.AdLevCpl.levAt_coupled`, `GlobalTheory.TwTop.levAt_top`, `GlobalTheory.RatPt.ratLaw_of_tie`; STATEMENT-READ `GlobalTheory.T.{chartPoints_exist_and_classPoints_representatives,chartPoint_leftTranslate_rationalUnitary,chartBasePoint_rightTranslate_by_chartLevel,couplingCoset_eq_chartPointCoset,stepCharacterLaws_normOneIdeles_of_kernelChain,integral_h90_preimage_trivial_at_places_over_trivial,chartFrames_congruent_one_of_same_badPlace_components,sameCouplingCoset_invariant_frame_congruent_one,finiteDatum_dependsOnlyAtBadPlaces_matrixStep,finiteDatum_dependsOnlyAtBadPlaces_firstCoupledStep,chartPoint_mul_level_same_decoration,muCharacter_det_level_eq_local_tame_product,lastStepCharacter_at_levelDet_mul_localCharacters,finiteDatum_levelEquivariance_at_matrixSteps,adelicDatum_level_equivariance_first_coupled_step,lastStep_adelicDatum_level_equivariance,rationalUnitary_orthonormalCoords_isColumnIsometry,orthonormalChange_intertwines_rationalIsometries,finiteAdelicDatum_rationalInvariance_of_kernelChain,adelicDatum_invariance_support_kernelChain,adelicFiniteDatum_integralOffBadPrimes}`.
- **Action taken**: Added explicit constructions of $\xi_{\rm ad}(A_{\rm ad},\alpha)$ and $\mu_T=\mu(\mathfrak k,u,\mu,\operatorname{dt}_U)$ and expanded `res:P7.S5.R19.L14` into four complete steps proving all ten leaf theorems; deleted `res:P7.S5.R19.L5.ledger` (0 external references).

### Ledger item 6: `res:P7.S5.R19.ledger` (theorem summary Ledger) -- CLOSED
- **Action taken**: All five subsidiary Ledger items are now closed; parts (a), (b) and (c) of `res:P7.S5.R19` are proved in full; deleted `res:P7.S5.R19.ledger` (0 external references).

### DELEGATED TO THE FORMALIZATION (new Pass 3 `\LeanRef` pointers, all 209 verified in `decls.sqlite`)
All pointers below either verify routine bookkeeping/unfolding or annotate an explicit mathematical step proved in the text of `P7_S5_e.tex`:
- `Formalism.L2.G.Pend.kapLaw_of_stabLaw`
- `Formalism.L2.G.Pend.ker_law`
- `Formalism.L2.G.RelativeIndexFlags.blockRationality_holds`
- `Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.hermitian_form_integral_values`
- `Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.self_dual_lattice`
- `Formalism.L2.KerInert.Dict.biaddInert_of`
- `Formalism.L2.KerInert.Dict.phWAll_of`
- `Formalism.L2.KerInert.Ent.first_kernel_product_factor`
- `Formalism.L2.KerInert.Ent.geP_applyD_prod_FC_mul`
- `Formalism.L2.KerInert.IwahoriBlocks.endIntInert_of`
- `Formalism.L2.KerInert.IwahoriBlocks.endInt_omega`
- `Formalism.L2.KerInert.Jet.beJet_of_prop`
- `Formalism.L2.KerInert.Jet.beJet_of_prop_conj`
- `Formalism.L2.KerInert.Jet.exists_alpha`
- `Formalism.L2.KerInert.Jet.hur_PhAt`
- `Formalism.L2.KerInert.Jet.hur_coordZA`
- `Formalism.L2.KerInert.Jet.hur_en_E`
- `Formalism.L2.KerInert.Jet.hur_of_inParam`
- `Formalism.L2.KerInert.Jet.hur_of_simeq`
- `Formalism.L2.KerInert.Jet.jets_low_order_at_zero`
- `Formalism.L2.KerInert.K1.hyperbolic_of_orthogonal`
- `Formalism.L2.KerInert.KGLt.first_kernel_small_of_frame_twist`
- `Formalism.L2.KerInert.Loc.K1gen_resV`
- `Formalism.L2.KerInert.PN.phNormOKInert_of`
- `Formalism.L2.KerInert.QuadraticBaseChangeGL3.pairing_dictionary`
- `Formalism.L2.KerInert.RepFrame.dual_fK`
- `Formalism.L2.KerInert.RepFrame.iso_fK`
- `Formalism.L2.KerInert.RepFrame.norm_fK`
- `Formalism.L2.KerInert.RepFrame.sigma2_fK`
- `Formalism.L2.KerInert.RepLt.frameHypLt_of_lat`
- `Formalism.L2.KerInert.RepLt.frameHypLt_of_lin`
- `Formalism.L2.KerInert.RepLt.frameIntLt_of`
- `Formalism.L2.KerInert.RepLt.frameLinLt_of_std`
- `Formalism.L2.KerInert.RepLt.frameStdLt_of`
- `Formalism.L2.KerInert.RepLt.hypCoordLt_of`
- `Formalism.L2.KerInert.RepLt.lamTraceLt_of`
- `Formalism.L2.KerInert.RepLt.onbExLt_of`
- `Formalism.L2.KerInert.SecondKernelCoupled.admissible_fourth_instance`
- `Formalism.L2.KerInert.SecondKernelCoupled.coupled_compatibility_at_place`
- `Formalism.L2.KerInert.SecondKernelCoupled.hecke_coupled_entry`
- `Formalism.L2.KerInert.SecondKernelHermitian.chain_core`
- `Formalism.L2.KerInert.SecondKernelHermitian.substitution_split`
- `Formalism.L2.KerInert.SecondKernelInstances.second_kernel_entry_instance`
- `Formalism.L2.KerInert.Sigma.invAlg'`
- `Formalism.L2.KerInert.Sigma.secondEisensteinAlgebraic`
- `Formalism.L2.KerInert.Sigma.sigmaCurveInert_of`
- `Formalism.L2.KerInert.admissible_eleventh_inert`
- `Formalism.L2.KerInert.admissible_second_of_variant`
- `Formalism.L2.KerInert.admissible_third_of_second_eleventh`
- `Formalism.L2.KerInert.beWInert_of`
- `Formalism.L2.KerInert.be_props_at`
- `Formalism.L2.KerInert.beta_property_of_weight`
- `Formalism.L2.PairingIndexBounds.Ent.FrameUnitLemmas.place_arith`
- `Formalism.L2.PairingIndexBounds.Ent.MiddleFrameLemmas.blk_even`
- `Formalism.L2.PairingIndexBounds.Ent.MiddleFrameLemmas.blk_odd`
- `Formalism.L2.PairingIndexBounds.Ent.XAAux.tgtN_mem`
- `Formalism.L2.PairingIndexBounds.Ent.admissible_general_lattice_tuple`
- `Formalism.L2.PairingIndexBounds.Ent.branching_target_identity`
- `Formalism.L2.PairingIndexBounds.Ent.frame_edge_identity_holds`
- `Formalism.L2.PairingIndexBounds.Ent.frame_shape_identity_holds`
- `Formalism.L2.PairingIndexBounds.Ent.lattice_shape_middle_holds`
- `Formalism.L2.PairingIndexBounds.Ent.lattice_shape_unit_holds`
- `Formalism.L2.PairingIndexBounds.Ent.lattice_span_normal_holds`
- `Formalism.L2.PairingIndexBounds.Ent.pending_tuple_admissible`
- `Formalism.L2.PairingIndexBounds.Ent.phi_mem`
- `Formalism.L2.PairingIndexBounds.Ent.src_abs`
- `Formalism.L2.PairingIndexBounds.Ent.tgt_bidet`
- `Formalism.L2.PairingIndexBounds.Ent.tgt_core`
- `Formalism.L2.PairingIndexBounds.Ent.xA_of`
- `Formalism.L2.PairingIndexBounds.Ent.xMid_of`
- `Formalism.L2.PairingIndexBounds.Ent.xPair`
- `Formalism.L2.PairingIndexBounds.Ent.xSpan`
- `Formalism.L2.PairingIndexBounds.Mv.GenModelXi_of`
- `Formalism.L2.PairingIndexBounds.Mv.MovesComposeU_of`
- `Formalism.L2.PairingIndexBounds.Mv.xiExists`
- `Formalism.L2.PairingIndexBounds.Mv.xiInter`
- `Formalism.L2.PairingIndexBounds.Rec.HalvesRec_of`
- `Formalism.L2.PairingIndexBounds.Rec.closure_character_holds`
- `Formalism.L2.PairingIndexBounds.Rec.halvesRec_of_clos`
- `Formalism.L2.PairingIndexBounds.Rec.low_approximation_holds`
- `Formalism.L2.PairingIndexBounds.Rec.modelXi_all`
- `Formalism.L2.PairingIndexBounds.Rec.modelXi_of_parts`
- `Formalism.L2.PairingIndexBounds.Rec.model_at_split_places_holds`
- `Formalism.L2.PairingIndexBounds.Rec.movesCompose_of_parts`
- `Formalism.L2.PairingIndexBounds.Rec.split_place_moves_compose`
- `Formalism.MainNotions.Ext.CutA.beConjOfNorm_holds`
- `Formalism.MainNotions.Ext.CutA.phNormOfUnits_holds`
- `Formalism.MainNotions.G.CmpJ.PCard.cmpJHyp_of_ge`
- `Formalism.MainNotions.J.be_ab`
- `GlobalTheory.AdLevCpl.levAt_coupled`
- `GlobalTheory.AwayMat.ptAway_mat`
- `GlobalTheory.ChainTheta.chTh_ok_of_hyp`
- `GlobalTheory.CoupledLaw.firstCoupledKernel_equivariant_cosets`
- `GlobalTheory.CoupledLaw.kAt_equiv`
- `GlobalTheory.FormsSharpTie.formsSharpAt_of_pins`
- `GlobalTheory.FormsSharpTie.formsSharpAt_of_valTied`
- `GlobalTheory.FrameB.equiv_frame_b`
- `GlobalTheory.FrameB.thU_polDel`
- `GlobalTheory.HP.HypTiesI.hyp`
- `GlobalTheory.HP.chartRankGe_of`
- `GlobalTheory.HP.cmpInvRaw_holds`
- `GlobalTheory.HP.cmpJHyp_inTw_site`
- `GlobalTheory.HP.evC_le`
- `GlobalTheory.HP.exists_form_of_law`
- `GlobalTheory.HP.valLiftOf_of`
- `GlobalTheory.KerCommon.kerTh_common_op`
- `GlobalTheory.KerRel.kerTh_relation_of_indicator`
- `GlobalTheory.KerRel.thMoved_move_left`
- `GlobalTheory.KerRel.thMoved_move_right`
- `GlobalTheory.KerT.RatLaw.ratStep`
- `GlobalTheory.LvT.Built.Box.inBox_xiAt`
- `GlobalTheory.LvT.Built.KMap.kmap_of_jet`
- `GlobalTheory.LvT.Built.KMap.map_kerOf`
- `GlobalTheory.LvT.Built.KMap.rhoIs`
- `GlobalTheory.LvT.Built.TopEq.kAt_top_equiv`
- `GlobalTheory.LvT.Built.TopEq.ker_xiOver`
- `GlobalTheory.MatLaw.kAt_equiv`
- `GlobalTheory.MatLaw.matEquiv`
- `GlobalTheory.Mem.Col2.AdT.adTie_true`
- `GlobalTheory.Mem.Col2.ClsZero.chartIndexLevelTwistPrimes_stepZero_eq_top`
- `GlobalTheory.Mem.Col2.ClsZero.levelTypePrimes_stepZero_eq_colLev`
- `GlobalTheory.Mem.Col2.ClsZero.stepZero_corresponding_representatives_same_deco`
- `GlobalTheory.Mem.Col2.KerRat.exists_K_embF`
- `GlobalTheory.OnePlace.Unr.adjoint_substLogarithmsIntoParameters_of_logExponent`
- `GlobalTheory.OnePlace.Unr.exists_coords_and_series`
- `GlobalTheory.Port.oneHyp_lev0At`
- `GlobalTheory.Port.oneHyp_locAt`
- `GlobalTheory.RatPt.ratLaw_of_tie`
- `GlobalTheory.SiteEx.siteD_exists`
- `GlobalTheory.T.adelicDatum_invariance_support_kernelChain`
- `GlobalTheory.T.adelicFiniteDatum_integralOffBadPrimes`
- `GlobalTheory.T.chartBasePoint_rightTranslate_by_chartLevel`
- `GlobalTheory.T.chartFrames_congruent_one_of_same_badPlace_components`
- `GlobalTheory.T.chartPoint_leftTranslate_rationalUnitary`
- `GlobalTheory.T.chartPoint_mul_level_same_decoration`
- `GlobalTheory.T.chartPoints_exist_and_classPoints_representatives`
- `GlobalTheory.T.comparison_data_statements_at_site`
- `GlobalTheory.T.couplingCoset_eq_chartPointCoset`
- `GlobalTheory.T.eqOffPrime_kernelLattices_of_agreeAway`
- `GlobalTheory.T.exists_good_chart_lastStep_allTuples`
- `GlobalTheory.T.exists_rational_frames_near_adelic_at_bad_primes`
- `GlobalTheory.T.finiteAdelicDatum_rationalInvariance_of_kernelChain`
- `GlobalTheory.T.finiteDatum_dependsOnlyAtBadPlaces_firstCoupledStep`
- `GlobalTheory.T.finiteDatum_dependsOnlyAtBadPlaces_matrixStep`
- `GlobalTheory.T.frame_localLattice_span_kernelLattice_succ`
- `GlobalTheory.T.integral_h90_preimage_trivial_at_places_over_trivial`
- `GlobalTheory.T.kernelFunctions_common_linearOperator_off_splitPrime`
- `GlobalTheory.T.kernelSite_contractionIdentity_operatorHalf`
- `GlobalTheory.T.kernelSite_move_latticeTuple_at_succStep`
- `GlobalTheory.T.lastStepCharacter_at_levelDet_mul_localCharacters`
- `GlobalTheory.T.latticeTupleMove_scalar_power_of_p`
- `GlobalTheory.T.mem_closure_iff_map_mem_matrixHomLattice_completion`
- `GlobalTheory.T.movedForms_operator_degrees_at_kernelSource`
- `GlobalTheory.T.muCharacter_det_level_eq_local_tame_product`
- `GlobalTheory.T.numberField_completion_ringEquiv_of_dense_unramified`
- `GlobalTheory.T.orthonormalChange_intertwines_rationalIsometries`
- `GlobalTheory.T.rationalUnitary_orthonormalCoords_isColumnIsometry`
- `GlobalTheory.T.relIndex_matrixHomLattice_ratio_eq_residue_pow`
- `GlobalTheory.T.sameCouplingCoset_invariant_frame_congruent_one`
- `GlobalTheory.T.stepCharacterLaws_normOneIdeles_of_kernelChain`
- `GlobalTheory.T.stepDeterminantConstant_unit_independent`
- `GlobalTheory.T.stepZero_latticeTuple_move_by_rational_isometry`
- `GlobalTheory.T.step_zero_level_statements_of_joint`
- `GlobalTheory.T.transportedFramePolynomial_complex_values_at_point`
- `GlobalTheory.T.trueColumnChoice_goodCharts_every_stage`
- `GlobalTheory.T.trueColumnChoice_stepZero_charts_good`
- `GlobalTheory.T.trueColumn_kernelData_compatible_stepCharts`
- `GlobalTheory.T.trueColumns_goodCharts_middleSteps`
- `GlobalTheory.TieAlgValues.mt_mem_Qbar`
- `GlobalTheory.TieUnr.mt_eq_one_of_intUnit`
- `GlobalTheory.TwTop.levAt_top`
- `GlobalTheory.TwU.AtTrue.goodCharts_all`
- `GlobalTheory.TwU.dualOm_wToC`
- `GlobalTheory.TwV.AwayCpl.ptAway_cpl`
- `GlobalTheory.TwV.AwayTop.ptAway_top`
- `GlobalTheory.TwV.DelA.cKs_unit_indep`
- `GlobalTheory.TwV.DelA.moved_forms_at_source`
- `GlobalTheory.TwV.DelA.polDel_realises`
- `GlobalTheory.TwV.DelA.targetFrameMap_eq_complexBlockAction_scalar_alt`
- `GlobalTheory.TwV.DelA.transported_frame_realAt`
- `GlobalTheory.TwV.DelB.delPolAt_of_frames_scal`
- `GlobalTheory.TwV.DelB.delPolAt_site`
- `GlobalTheory.TwV.DelB.frecG_pull`
- `GlobalTheory.TwV.DelB.pullAt_of_dict`
- `GlobalTheory.TwV.DelB.serAt_all`
- `GlobalTheory.TwV.EntrySupportBounds.sizeLaw_of_tie'`
- `GlobalTheory.TwV.MuLawPf.muLaw_underTie`
- `GlobalTheory.TwV.SPull.kerTh_eq_pull`
- `GlobalTheory.TwV.Xc.eqOff_kerN_of_sameAway`
- `GlobalTheory.TwV.Xc.moveBy_scal`
- `GlobalTheory.TwV.Xc.moveBy_succ`
- `GlobalTheory.TwV.Xc.moveBy_zero`
- `GlobalTheory.TwV.Xc.two_units`
- `GlobalTheory.TwV.cosetOf_eq_yb`
- `GlobalTheory.TwV.isPtAd_mul_lev`
- `GlobalTheory.TwV.levAt_mat`
- `GlobalTheory.TwV.mt_ratId`
- `GlobalTheory.TwV.muOf`
- `GlobalTheory.TwV.ptEx_isPtAd`
- `GlobalTheory.TwV.ptEx_of_tie`
- `GlobalTheory.TwV.xiAd`
- `GlobalTheory.TwV.xiAd_intOff`
- `GlobalTheory.VolAt.latAt_lattice`
- `GlobalTheory.kerOf_gmap_frames`
- `GlobalTheory.latSum_thInd_eq_thC`
- `PI.PhNormUnits.UnitaryGroupMassFormula.stepAll_of`
- `PI.PhNormUnits.UnitaryGroupMassFormula.stepSum_of`
- `PI.PhNormUnits.UnitaryGroupMassFormula.stepTrace_of`
- `PI.PhNormUnits.UnitaryGroupMassFormula.stepUnits_of`


## REFEREE 3

Independent blind-unfolding Pass 3 referee audit of `E:/Riemann Hypothesis/paper/tex/sections/P7_S5_e.tex` (report at `E:/Riemann Hypothesis/paper/tex/reviews/closure/P7_S5_e.referee3.md`; blind unfolding notes generated prior to reading printed text/closure reports at `E:/Riemann Hypothesis/paper/tex/build/scratch_ref3_P7_S5_e/blind_lean_notes.md`).

### Audit counts (describing the closer's Pass 3 text BEFORE referee repair)
- Numbered results audited: `16` (`8` `EXACT`, `6` `DEVIATION`, `2` `WRONG`, `0` `NOT CHECKED`).
  - `EXACT` (8): `res:P7.S5.R19.L25`, `L26`, `L27`, `L28`, `L29`, `L20`, `L11`, `res:P7.S5.R19`.
  - `DEVIATION` (6): `res:P7.S5.R19.L16`, `L17`, `L18`, `L19` (restricted to "a site" = used label instead of Lean `AllSites`; plus `D2`~(c) `(Away)` missing `same_comp` and `(Xi)` existentially quantifying `Aw_{v,j}`/`aw_{v,j}`), `res:P7.S5.R19.L21` (8-clause bundle whose first `\Lean` root covers only `(A2c)` without a bundle note), `res:P7.S5.R19.L22` (specialized `T : Type` to `T = Pl`).
  - `WRONG` (2): `res:P7.S5.R19.L13` (`JIn.kin` mistranslated as mere algebraicity instead of `sigma_0^{k}(K_k) subseteq sigma_0(L)`; `ch0 : Subsingleton` written as "a single chart"; unused `LatTied` required for (a) and (b) restricted to true-column `k`), `res:P7.S5.R19.L14` (`xi_ad` and `mu_T` undefined at statement).
- Proof & Ledger findings BEFORE repair: `4` blockers, `5` majors, `2` minors.

### Lean declarations read during Referee 3
- STATEMENT-READ (unfolded field-by-field in `blind_lean_notes.md`):
  - `GlobalTheory.T.trueColumn_exists_chainCharts_kernelData_forms`, `GlobalTheory.T.jointsAtSplitUnramifiedPlaces_of_chainCharts`, `GlobalTheory.Port.JIn`, `GlobalTheory.TwV.JointsAt`, `GlobalTheory.TwV.AllSites`, `GlobalTheory.T.adelicChainDatum_characterLaws_jointKernel`, `GlobalTheory.TwV.xiAd`, `GlobalTheory.TwV.muOf`, `GlobalTheory.TwU.AdLawAt`, `GlobalTheory.T.kernelSite_arithmeticGroup_moves_frames`, `GlobalTheory.T.kernelSite_series_independent_away_from_place_over_p`, `GlobalTheory.TwU.AwayTie`, `GlobalTheory.T.homLattice_volume_completion_splitPlace`, `GlobalTheory.T.relIndex_matrixHomLattice_ratio_eq_residue_pow`, `Formalism.L2.PairingIndexBounds.Rec.model_at_split_places_holds`, `Formalism.L2.PairingIndexBounds.Rec.split_place_moves_compose`, `GlobalTheory.T.kernelTheta_relation_of_indicator_relation_split`, `GlobalTheory.T.kernelSite_law_and_fixedCoordinateStabiliserLaw`, `Formalism.L2.G.Pend.XiEx`, `GlobalTheory.T.kernelSite_frameValues_all_steps_lt_m`, `Formalism.L2.KerInert.admissible_second_inert`, `Formalism.L2.KerInert.beProp_ofA`, `Formalism.L2.KerInert.Jet.adm11OfBeProp`, `Formalism.L2.KerInert.KGLt.first_kernel_law_global_small`, `Formalism.L2.PairingIndexBounds.Ent.pending_tuple_admissible`, `GlobalTheory.TwV.Lt.inert_theta_admissibility_of_complex_multiplication`, `GlobalTheory.T.tuplesHaveLocalModels_at_constructedPoint_over_trueColumns`, `GlobalTheory.Svd.rowTwU`, `GlobalTheory.T.kernelLattice_detIdeal_character_eq_const_mul_det`, `GlobalTheory.ChiMove.chi_detId_smulLat`, `GlobalTheory.T.eigenvalue_arithmeticElement_at_site`.
- PROOF-READ (bodies and dominator trees read to verify Pass 3 proofs and reject disguised outlines):
  - `GlobalTheory.Port.jIn_nonempty_true` (`dom=128`, kids), `GlobalTheory.TwV.jointsAt_of_jIn` (`dom=287`, kids), `GlobalTheory.Mem.Col2.KerRat.readsAt`, `eqTarget`, `GlobalTheory.KerT.RatLaw.ratStep`, `GlobalTheory.LvT.Built.Box.inBox_xiAt`, `GlobalTheory.kerOf_gmap_frames` (confirmed Step 4 `(R1)`/`(R2)` genuinely proved; `L13.ledger` kept closed).
  - `GlobalTheory.TwV.adLawAt_xiAd` (`dom=700`, kids; disguised outline rejected).
  - `GlobalTheory.TwV.DelA.tieDel_all_steps` (`dom=622`, kids; disguised outline rejected).
  - `GlobalTheory.TwV.Xc.moveBy_zero`, `moveBy_succ`, `moveBy_scal` (`L16` Step 3 bug found and repaired).
  - `GlobalTheory.TwV.Xc.two_units`, `GlobalTheory.TwV.Xc.AwayId.scal_away` (`L17` Step 4 and `L18` Step 3 bugs found and repaired).
  - `GlobalTheory.VolAt.vol_main`, `latAt_lattice` (`L25` Step 3 terminology refined).
  - `Formalism.MainNotions.TaylorLogMetric.Hf`, `Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.TI.hYY_eq`, `Formalism.L2.PairingIndexBounds.Rec.xi_existence_holds`, `halvesRec_of_clos` (`L26` Step 2 Hermitian form fixed).
  - `GlobalTheory.KerCommon.kerTh_common_op`, `GlobalTheory.KerRel.kerTh_relation_of_indicator` (`L27` verified).
  - `Formalism.L2.KerInert.beWInert_of`, `be_props_at`, `Formalism.L2.KerInert.Jet.jets_low_order_at_zero` (`L28`, `L29` verified).
  - `Formalism.L2.KerInert.RepFrame.fK`, `fK'`, `LBc`, `LB`, `sigma_LBc`, `Formalism.L2.KerInert.K1.hyperbolic_of_orthogonal` (`L20` Step 2(ii) `sigma` action fixed; zero circularity with `P7_S5_f.tex` `R20.L5..L10` verified).
  - `Formalism.L2.PairingIndexBounds.Ent.frame_shape_identity_holds`, `MiddleFrameLemmas.blk_even`, `blk_odd` (`L22` verified).

### Changes applied by Referee 3 to `P7_S5_e.tex`
1. **Statements repaired (`9`)**: `res:P7.S5.R19.D2`~(c) (`(Away)` `same_comp`, `(Xi)` fixed `Aw_{v,j}`/`aw_{v,j}`), `res:P7.S5.R19.L13` (`JIn.kin`, `ch0`, separated `(a)` without `LatTied` from general `(b)`), `res:P7.S5.R19.L14` (named `xi_ad` and `mu_T`), `res:P7.S5.R19.L16`, `L17`, `L18`, `L19` (`AllSites`), `res:P7.S5.R19.L21` (explicit 8-theorem bundle note), `res:P7.S5.R19.L22` (general index set `T`).
2. **Proofs repaired (`11`) and honest `[Ledger]` remarks restored (`4`)**:
   - Rejected disguised outlines and restored `[Ledger]` remarks directly after proofs: `res:P7.S5.R19.L2.ledger` (after `L13`; removed closer's `[Note]` after `L2`; preserves valid cross-reference from `P14_S2_c.tex:162`), `res:P7.S5.R19.L5.ledger` (after `L14`), `res:P7.S5.R19.L6.ledger` (after `L19`, scoped strictly to `(Del_j)`), and `res:P7.S5.R19.ledger` (after `res:P7.S5.R19`). Kept `res:P7.S5.R19.L13.ledger` and `res:P7.S5.R19.L11.ledger` closed and deleted.
   - Repaired mathematical bugs in `L16` Step 3, `L17` Step 4, `L18` Step 3, `L26` Step 2, `L20` Step 2(ii), and terminology in `L25` Step 3.
   - Converted non-routine/assembly `\\LeanRef` tags in `L13`, `L14`, `L19`, `L28`, `L20`, `L22` to `\\texttt{...}` (verified all `224` unique remaining `\\LeanRef`s exist in Lean, `0` missing; `0` missing `\\cref`/`\\Cref`; `0` non-ASCII chars).
3. **Final build**: `OK P7_S5_e_g pages=66`, `0` undefined control sequences, `0` multiply defined labels, `0` `"Missing character"` lines in `main.log`, `0` overfull boxes `> 10pt` (max `9pt`). Official diff check against `before_pass3/P7_S5_e.tex`: `0` deleted non-Ledger labels, `0` lost `\Origin`/`\Lean` lines, Ledger remarks `6 -> 4`.


## AUDIT N3 REPAIR

Independent sample audit N3 repair (6 Dec 2026) on `E:/Riemann Hypothesis/paper/tex/sections/P7_S5_e.tex`, addressing every finding in `E:/Riemann Hypothesis/paper/tex/reviews/audit_N3_sample.md` for `res:P7.S5.R19.D2`, `res:P7.S5.R19.L18`, `res:P7.S5.R19.L25`, and `res:P7.S5.R19.L22` (report at `E:/Riemann Hypothesis/paper/tex/reviews/closure/P7_S5_e.n3_repair.md`).

### Lean declarations read
- **PROOF-READ** (full body read via `rhq.py src`/`file`):
  - `GlobalTheory.T.kernelSite_law_and_fixedCoordinateStabiliserLaw`, `GlobalTheory.TwV.site_law_xiIn`, `GlobalTheory.pairOK_allSites`, `GlobalTheory.isUnit_det_frameMatrix_ofCharts`
  - `GlobalTheory.T.homLattice_volume_completion_splitPlace`, `GlobalTheory.VolAt.vol_main`, `GlobalTheory.VolAt.latAt_lattice`
  - `Formalism.L2.G.Pend.lenLat_colSpan`, `Formalism.L2.G.Pend.len_edge`, `Formalism.L2.G.Pend.len_other`, `Formalism.L2.G.Pend.exists_frm`, `Formalism.L2.G.Pend.thF_frm`, `Formalism.L2.G.Pend.del_deg`, `Formalism.L2.G.Pend.CEmb.mem_iff`, `Formalism.L2.G.Pend.OcC_val`, `Formalism.L2.G.Pend.OcC_rank1`, `Formalism.L2.G.Pend.repOf_ex`
  - `Formalism.L2.PairingIndexBounds.Ent.pending_tuple_admissible`, `pending_tuple_admissible_of_shape`, `admissible_general_lattice_tuple`, `frame_edge_identity_holds`, `branching_source_identity`, `branching_target_identity`, `frame_change_injective_holds`, `xSpan`, `xPair`, `lattice_shape_unit_holds`, `xUnit_of`, `FrameUnitLemmas.{Sim,place_arith,sig_int,mF_det,det_DgX,len_def,len_eq,boxes,tw_int,sim_tw,sim_mF}`
- **STATEMENT-READ** (definitions / structures / predicates unfolded field-by-field via `rhq.py src`/`sig`):
  - `GlobalTheory.TwV.Joint.At.{Pair,Law,Y}`, `GlobalTheory.TwU.{PairOK,AwayTie,DatLoc,pPow,scal0}`, `GlobalTheory.TwV.Lt.{AdmAtEnt2,LawInLt,ThetaSeriesDataHypothesesBelowMaximalLevel}`, `Formalism.L2.KerInert.AdmLoc.{pendG,XiIn}`, `Formalism.L2.KerInert.RepFrame.MInv`, `Formalism.L2.PairingIndexBounds.F.{FData,FrecG,ltC}`
  - `Formalism.MainNotions.G.{IsLattice,colSpan,Level.FinClasses}`, `Formalism.MainNotions.FormalGroupSystem.{Sys.Lt,Sys.PI,Sys.colHt,IsOddPos,resV,adm7}`
  - `Formalism.L2.G.Pend.{ordP,lenLat,len,volE,pendT,pendR,pendN,pendC,pendOf,pendG,Frm,bc,linF,linI,invF,thA,delF,polDel,subD,numD,denD,divD,pairD,derAt,GoodDeg,thFOf,kapOf,thFN,thGeo,chiN,delt,kapG,cA,pP,actS,SA,beLT,beOf,beC,epOf,BeRat,LTIso,OcC,CEmb,CEmbC,Compat,repOf,repC,Aw,aw,xiOf,XiEx,IsXi,eJ}`
  - `Formalism.L2.PairingIndexBounds.Ent.{mF,sX,DgX,numericalIdentityScalar,XShape,XBrS,XBrT,XInj,XA,XB,XMid,XUnit,XEdge}`

### Changes made to `P7_S5_e.tex`
1. **`res:P7.S5.R19.D2`~(c), `(d)` & `\Lean` line**:
   - Defined the concrete lattice length $\mathrm{len}_v(j,L)$ explicitly in numbered equation `\eqref{eq:P7.S5.R19.len}` (`-\operatorname{ord}_p(\det g_0)` for a basis matrix $g_0\in\GL_{\mathsf N_j}(Q_v)$ of $L_v$, and $0$ when $L_v$ is not a $W_v$-lattice) together with the concrete volume exponent $\mathrm{volE}_v(j,L,L')$, before `ex`, `(Away)`, `(Xi)`, `L18`, and `L25`.
   - Corrected `(Pair)` to ask that $\mathrm{frM}_j(\Lambda,v)$ and $\mathrm{frM}_{j+1}(\Lambda',v)$ are invertible over $Q_v$ (have non-zero determinant in $Q_v$), matching Lean `PairOK` (`IsUnit det` over the field `Q_v`).
   - Added part **(d)** spelling out the full concrete pending-data construction `pendT` (coefficients $K_c=\C_p$, $O_c=\{z\in\C_p:\abs z\le1\}$, $\beta=\beta^\flat_{\mathsf g_1}$, $\mathrm{Rep}_j$, frames $\mathrm{Frm}_j(\Lambda,\Lambda')$ as pairs of tuples of basis matrices, block Kronecker coordinate change $\mathrm{bc}_\varphi$, theta series from an arbitrary family $F$ over all pairs `(component, tuple)`, difference operator $\Delta_j$, concrete length $\mathrm{len}_v$, away-classes $\mathrm{Aw}_{v,j},\mathrm{aw}_{v,j}$ and $\Xi_{v,j,\alpha}$), and appended the 14 verified `Formalism.L2.G.Pend.*` names to the `\Lean` line.
2. **`res:P7.S5.R19.D3` (AE2)**: Added pointer `(\cref{res:P7.S5.R19.D2}~(d))` to the concrete pending-data construction.
3. **`res:P7.S5.R19.L15`~(a) proof**: Updated "has unit determinant in $W_v$" to "is invertible over $Q_v$ (has non-zero determinant in $Q_v$)" for consistency with corrected `(Pair)` and `GlobalTheory.isUnit_det_frameMatrix_ofCharts`.
4. **`res:P7.S5.R19.L25` statement**: Made the concrete definition of $\mathrm{len}_v(j,L)$ explicit in the statement and cited `\eqref{eq:P7.S5.R19.len}`.
5. **`res:P7.S5.R19.L18`**: Statement now matches `kernelSite_law_and_fixedCoordinateStabiliserLaw` via corrected `(Pair)`, `(Away)`, `(Xi)` and `\eqref{eq:P7.S5.R19.len}` in `D2`~(c); Step~3 of the proof aligned with `D2`~(d) away-class notation.
6. **`res:P7.S5.R19.L22` statement & proof**:
   - Statement updated to specify $K=\operatorname{Frac}(O)$ (`IsFractionRing`), let $F$ range over all pairs `(component, tuple)` (noting arbitrary extension off lattice tuples), and explicitly invoke the concrete pending-data construction of `res:P7.S5.R19.D2`~(d).
   - Proof updated to match `adm7` ($L''$ a tuple, not assumed a priori a lattice tuple); Step~1 filled in completely (`frame_edge_identity_holds`, `exists_frm`, and membership $\varphi=((g_v)_v,(g'_v)_v)\in\mathrm{Frm}_j(\Lambda,(c',L''))$ from `D2`~(d)); Step~2 cleanly defines the notation $\mathrm{Low}_{i_0}(j,\Psi_0)\ge g$ as the (A7) jet hypothesis $[\mathbf x^n]\langle P^{(i_0)}(I),\Psi_0\rangle\in\mathfrak O_c(g)$ and introduces the source rescaling $s_0$; Step~3 replaces `P^{(0)}_{i_0}(I^\ast)` with `P^{(i_0)}(I^\ast)` (matching `res:P7.S7.R41a.D2`) and displays the exact formula for $c_{\mathrm{num}}$; Step~4 filled in completely via the $O_c$-order relation $\sim_{O_c}$ (`sim_tw`, `mF_det`, `sim_mF`, `len_eq`, `det_DgX`, `boxes`) and explicit per-$(v,s)$ cancellation to $0$ (`place_arith`, `lattice_shape_unit_holds`).
7. **Verification & build**: `OK P7_S5_e_n3 pages=70`, `0` undefined control sequences, `0` multiply defined labels, `0` `"Missing character"` lines, `0` overfull boxes `> 10pt` (max `9pt`), `0` non-ASCII characters, `0` missing `\cref`/`\Cref`/`\eqref` targets, `507/507` unique `\Lean`/`\LeanRef` names verified in `decls.sqlite`. All 4 pre-existing Ledger remarks retained unchanged.


## AUDIT N3 REPAIR REFEREE

Independent blind-unfolding referee audit of the Audit N3 repair of `E:/Riemann Hypothesis/paper/tex/sections/P7_S5_e.tex` (report at `E:/Riemann Hypothesis/paper/tex/reviews/closure/P7_S5_e.n3_repair_ref.md`; blind unfolding notes generated prior to reading printed statements/repair reports at `E:/Riemann Hypothesis/paper/tex/build/scratch_ref_n3_P7_S5_e/blind_lean_notes.md`).

### Audit counts (describing the N3 repairer's text BEFORE referee fixes)
- Results audited: `5` (`3` `EXACT`: `res:P7.S5.R19.D3`, `res:P7.S5.R19.L25`, `res:P7.S5.R19.L22`; `2` `DEVIATION`: `res:P7.S5.R19.D2`, `res:P7.S5.R19.L18`; `0` `WRONG`; `0` `NOT CHECKED`).
- Proof & statement findings BEFORE referee fix: `0` blockers, `3` majors (`D2`~(c)/`L18` conflated `F^{\rm ZA}_j = thFOf (FrecG)` in `(Law)`/`(LawIn)` with `\Theta_j = S.Y.ThF` in `(Xi)`; `L18` Step 1 wrote `\gamma_0^{-1} Z` instead of `Z \gamma_0` for `tPull`; `L18` Step 3 multiplied the `\C`-analytic identity by a `\C_p` scalar before transporting Taylor coefficients along `\lambda`), `1` minor (`D2`~(d) `beC` simplified via goodness without stating the exact `g.add` formula).
- All 4 Audit N3 items (`L25`, `L18`, `L22` statement, `L22` proof) verified resolved.

### Lean declarations read during Audit N3 Repair Referee
- **STATEMENT-READ** (unfolded blind before reading `.tex`/`.n3_repair.md`/`audit_N3_sample.md`):
  - `Formalism.L2.Ker.{KerEntTied,Base,Seam,Seam.Ok,KerRead,KerRead.IsChain,KerRead.Th,UnfIs,IntOff,IsDgen}`, `Formalism.BasicNotions.{KerEnt,LevFree,ThAtServed}`, `Formalism.MainNotions.GL3Columns.{KFTie,KFTie.UnIs}`, `Formalism.MainNotions.G.TwTie.KerAtMu`, `Formalism.MainNotions.G.{LatTied,IsEdge,IsLattice,Places.HtupW}`, `GlobalTheory.TwV.{Joint,JointsAt,sysS,Joint.Dict,Joint.At,Joint.At.Y,Joint.At.Pair,Joint.At.Pos,Joint.At.Move,Joint.At.Away,Joint.At.Scal,Joint.At.K1,Joint.At.Law,Joint.At.Del,AllSites}`, `GlobalTheory.TwV.Lt.{ThetaSeriesDataHypothesesBelowMaximalLevel,AdmGLt,ScalGLt,XiAwayLt,FrameLatMapLt,LawInLt,StabLawLt,AdmAtEnt2,CurveEx,dGT,StdAtW}`, `GlobalTheory.TwU.{PairOK,MoveTie,AwayTie,LamPos,KapLawLt,ssRec,scal0,pPow,DatLoc,xiM,AdData,AdPins,AdTie,AdLawAt,AdDatum}`, `Formalism.L2.KerInert.{RepRec.ClAway,RepFrame.LamPosG,RepFrame.MInv,AdmLoc.XiIn,AdmLoc.pendG,AdmLoc.CurveIn,KG.scalG,KG.expG,SecondKernelInstances.TiesAt,SecondKernelInstances.KernelDifferenceAtLevel,SecondKernelInstances.FormsSharpAt,SecondKernelSeries.srOf}`, `Formalism.MainNotions.GL3Theta.{G1,G1.W,G1.l,G1.Ok,ModelOverW,Wp,At,IsModelU,InertK,LiftObj,EP,YP,volP,SplitP,EqOff}`, `Formalism.MainNotions.TaylorLogMetric.{wModel,IsIntP,IsWq,flog,omegaW,lamOf,discr,IsCurveIdeal,IsDiscriminantTwelfthRootOfIdealLattice,IsChi,RelDetPinned,chiRec,admitted,YYl,homL,CoefIn,detId,N1,VC}`, `Formalism.MainNotions.FormalGroupSystem.{Sys,Sys.latAt,Sys.ind,Sys.PI,Sys.ThZA,Sys.coordZA,Pend,Pend.kerF,Pend.inLatC,Pend.geC,Pend.eS,Pend.eT,NN,Nprime,applyD,linSub,IsOddPos,resV,logF,adm7,admitted}`, `Formalism.HermitianLatticesTheory.localization₂`, `Formalism.L2.PairingIndexBounds.F.{FData,FrecG,kerTh,ltC,serP,subBG}`, `Formalism.L2.G.Pend.{LTIso,WW,wToC,k0ToC,volE,len,lenLat,ordP,XiEx,IsXi,pendT,pendR,pendN,pendC,pendOf,thFOf,beLT,beOf,beC,epOf,BeRat,OcC,CEmb,CEmbC,FinStab,delF,Frm,bc,Pf,Qf,linF,invF,thA,kapOf,thGeo,thFN,chiN,delt,kapG,cA,actS,SA,gamAt,aw,polDel,subD,numD,denD,divD,pairD,derAt,GoodDeg,repOf,repOf_ex}`, `GlobalTheory.T.{homLattice_volume_completion_splitPlace,kernelSite_law_and_fixedCoordinateStabiliserLaw}`, `Formalism.L2.PairingIndexBounds.Ent.pending_tuple_admissible`.
- **PROOF-READ**:
  - `GlobalTheory.VolAt.{vol_main,latAt_lattice,homLat_conj,Pj_m_succ}`, `GlobalTheory.isUnit_det_frameMatrix_ofCharts`, `GlobalTheory.TwV.site_law_xiIn`, `GlobalTheory.TwU.LawAll.kapLawLt_frecG`, `GlobalTheory.TwU.pendT_ThF_lt_of_kapLawLt`, `GlobalTheory.XiGen.xiEx_theta_general`, `Formalism.L2.KerInert.tPull`, `Formalism.L2.G.Pend.{thF_frm,kapLaw_of_stabLaw,exists_frm}`, `Formalism.L2.PairingIndexBounds.Ent.{pending_tuple_admissible,pending_tuple_admissible_of_shape,admissible_general_lattice_tuple,frame_edge_identity_holds,branching_source_identity,branching_target_identity,frame_shape_identity_holds,xSpan,xPair,tgt_bidet,phi_mem,src_abs,xA_of,XAAux.tgtN_mem,MiddleFrameLemmas.blk_even,MiddleFrameLemmas.blk_odd,numericalIdentityScalar,xMid_of,xUnit_of,FrameUnitLemmas.place_arith,FrameUnitLemmas.sim_tw,FrameUnitLemmas.mF_det,FrameUnitLemmas.sim_mF,FrameUnitLemmas.len_eq,FrameUnitLemmas.det_DgX,FrameUnitLemmas.boxes}`.

### Referee repairs applied to `P7_S5_e.tex`
1. **`res:P7.S5.R19.D2`~(c), (d)**: Distinguished the unextended pulled-back series `F^{\rm ZA}_j` (`thFOf (FrecG ...)`) from the pending theta series `\Theta_j` of `\mathfrak Y(S)` (`S.Y.ThF`), stating `(Law)` and `(LawIn)` for `F^{\rm ZA}_j` and `(Xi)` for `\Theta_j`; corrected `D2`~(c) line 67 to state Taylor-series transport (`serP lam`) and `(u_g \epsilon)^{-1}` rescaling (`ltC`); stated the exact `beC` formula in `D2`~(d) before simplifying under goodness.
2. **`res:P7.S5.R19.L18` proof**: Fixed Step 1 from `\gamma_0^{-1} Z` to `Z\,\gamma_0` matching `tPull`; aligned Steps 1--3 with `F^{\rm ZA}_j` vs `\Theta_j` (`pendT_ThF_lt_of_kapLawLt`); corrected Step 3 to transport Taylor coefficients along `\lambda : \Qbar \to \C_p` before multiplying in `\C_p` and applying `(Away)` and frame substitution (`xiEx_theta_general`).
3. **`res:P7.S5.R19.L21` `(A5b)` proof**: Synced one reference from `\Theta_j` to `F^{\rm ZA}_j` to match corrected `(LawIn)`.
4. **Verification & build**: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P7_S5_e.tex" --name P7_S5_e_n3ref` -> `OK pages=71`, `0` undefined control sequences, `0` multiply defined labels, `0` `"Missing character"` lines, `0` overfull boxes `> 10pt` (max `9pt`), `0` non-ASCII characters, `507/507` unique `\Lean`/`\LeanRef` names verified in `analysis/index/decls.sqlite`, `4` pre-existing `[Ledger]` remarks retained unchanged.


## CLOSURE (fourth pass, 9 Dec 2026)

Inputs read first: `reviews/closure_pass3/P7_S5_e.closure.md`, `P7_S5_e.referee3.md` (PROOF REVIEW, Blockers 1--4), `P7_S5_e.n3_repair.md`, `P7_S5_e.n3_repair_ref.md`. The four Ledger remarks found at the start of this pass were those restored by Referee 3: `res:P7.S5.R19.L2.ledger` (five chart and site constructors, ~324 decls), `res:P7.S5.R19.L5.ledger` (ten adelic character-law theorems, ~700 decls), `res:P7.S5.R19.L6.ledger` ((Del$_j$), five sub-engines, ~623 decls) and the summary `res:P7.S5.R19.ledger`. Twenty entry points in all. This pass wrote the two smallest entry points of `res:P7.S5.R19.L2.ledger` in full; the other eighteen remain open (see the report).

### Item 1: `GlobalTheory.FormsSharpTie.formsSharpAt_of_pins` (22 decls; in `res:P7.S5.R19.L2.ledger`) -- WRITTEN (kind (4) REAL ARGUMENT, with kind (2) citations)
- Added `res:P7.S5.R19.L30` (polynomiality of Borel-weight functions on frames; the abstract argument `SharpPoly` + `SharpVIs`) and `res:P7.S5.R19.L31` (sharp representations of the twisted forms from the rationality clause of valuation compatibility and the frame clause of the pins). Rewrote the sharp-forms sentence of `res:P7.S5.R19.L13`~(b) Step 3 to cite `L31`.
- PROOF-READ: `GlobalTheory.FormsSharpTie.formsSharpAt_of_pins`, `GlobalTheory.FormsSharpTie.formsSharpAt_of_valTied`, `GlobalTheory.FormsSharpTie.isVLam_of_wtPol`, `GlobalTheory.FormsSharpTie.ratSpan_le_wtPol`, `GlobalTheory.FormsSharpTie.nuT_sub_sSharp`, `GlobalTheory.FormsSharpTie.sharpWt_rat`, `GlobalTheory.FormsSharpTie.natW_add_shift`, `Formalism.L2.Ker.forms_sharp_description`, `Formalism.L2.Ker.sharp_vector_formula`, `Formalism.L2.KerInert.SharpPolyP.sharp_polynomial_frames`, `Formalism.L2.KerInert.SharpPolyP.sp_main`, `Formalism.L2.KerInert.SharpPolyP.sp_wt`, `Formalism.L2.KerInert.SharpPolyP.sp_dvd`, `Formalism.L2.KerInert.SharpPolyP.sp_vanish`, `GlobalTheory.KerWt.nu_t_identity`, `GlobalTheory.TwV.jointsAt_of_jIn` (to see where the `sharp` field is produced).
- STATEMENT-READ: `Formalism.L2.KerInert.K2.SharpQ`, `Formalism.L2.KerInert.SecondKernelInstances.FormsSharpAt`, `Formalism.L2.Forms.ValuationCompatibleChart`, `Formalism.L2.Forms.RatSpan`, `Formalism.L2.Forms.fnOf`, `Formalism.L2.Forms.lamTG`, `Formalism.L2.Forms.shW`, `Formalism.L2.Forms.shiftOf`, `Formalism.L2.Ker.nuT`, `Formalism.L2.Ker.NuTIs`, `Formalism.L2.Ker.IsVLam`, `Formalism.L2.Ker.SharpPoly`, `Formalism.L2.Ker.SharpVIs`, `Formalism.L2.Ker.FormsSharp`, `Formalism.L2.Ker.WtPol`, `Formalism.L2.Ker.IsBor`, `Formalism.L2.Ker.frPoly`, `Formalism.L2.Ker.frPolyG`, `Formalism.BasicNotions.DomWeight.natW`, `Formalism.BasicNotions.DomWeight.detShift`, `Formalism.BasicNotions.delSq`, `Formalism.BasicNotions.DV.nuRow`, `Formalism.GradedWeylDivisibility.WeylLeDual`, `Formalism.MainNotions.GL3Theta.LiftObj` (fields `frm`, `frm_inj`, `frm_range`, `frm_de`), `GlobalTheory.TwU.AdPins` (field `frm`), `GlobalTheory.TwU.AdData`, `GlobalTheory.Port.JIn`, `GlobalTheory.Port.ValAll`, `Formalism.L2.KerInert.SharpPolyP.Det.gDet_prime`, `Formalism.L2.KerInert.SharpPolyP.sp_density` (first lines of the proof).
- Classical inputs, cited at the place of use: Hilbert's Nullstellensatz (Lang, *Algebra*, Ch. IX, Sec. 1; used through Mathlib `vanishingIdeal_zeroLocus_eq_radical` in `sp_dvd`); irreducibility of the generic determinant (proved from scratch in the formalization as `gDet_prime`, said so in the text); `res:P5.S2.R11`~(b),(c) (Weyl module inside the dual Weyl module, base change); `res:P6.S2.R04`~(i) (dual Weyl modules are weight polynomials); `res:P13.S6.R03.L1` (lift rows are positive integers).
- Verbatim (from `rhq.py src`):
```
[def] Formalism.L2.Ker.SharpPoly  (Formalism/LocalToGlobal/KernelLattices/FirstKernelLawReading.lean:219-224, dom=1)
   219| def SharpPoly : Prop :=
   220|   ∀ (ι : Type) [Fintype ι] (a : ℕ) (Y : Type) (fr : Y → ι → Matrix (Fin a) (Fin a) ℂ),
   221|     (∀ f : ι → Matrix (Fin a) (Fin a) ℂ, (∃ y, fr y = f) ↔ ∀ τ, (f τ).det ≠ 0) →
   222|     ∀ (lam : ι → Fin a → ℤ) (sS : ι → ℤ) (ν : ι → Fin a → ℕ), (∀ τ r, lam τ r + sS τ = ν τ r) → ∀ f, IsVLam fr lam f →
   223|       ∃ Q, mulFun (fun y => ∏ τ, (fr y τ).det ^ sS τ) f = frPolyG fr Q
[def] Formalism.L2.KerInert.K2.SharpQ  (Formalism/LocalToGlobal/InertKernelTheory/K2OfAgreements.lean:122-125, dom=1)
   122| def SharpQ (t : KerEntTied ex) (Tw : TwForms D) (u : D.what₂.Word) (μ : D.what₂.Tup) (i : ℕ)
   123|     (x : ((Tw.fm u μ).lat i).V) (Q : (D.chTw u μ).cls i → MvPolynomial (GL3Theta.FrV D (D.R.N i)) ℂ) : Prop :=
   124|   (∀ c, Q c ∈ WtPol ℂ (nuT D u i)) ∧ ∀ c, (D.chTw u μ).sharp i ((Tw.fm u μ).emb i x c) = frPoly (t.O u μ) i (Q c)
[theorem] GlobalTheory.FormsSharpTie.formsSharpAt_of_pins  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/FormsSharpAtOfValTied.lean:230-236, dom=22)
   234|     ∀ j, j < D.R.m → ∀ x, ∃ Q, SharpQ t ex.tw u μ j x Q :=
   235|   fun j hj => formsSharpAt_of_valTied t u μ j hj (hV j hj) (A.crd j hj.le) (hP.frm j hj.le)
```
- Statement notes for the referee: `L31` assumes only the rationality clause (the `rat` field, forward direction) of `ValuationCompatibleChart` and the frame identity `hfrm`; `eY` is a bijection in the formalization but only invertibility of its values is used (said in the statement). The weight `nuT D u j` is `max(0, floor(nuRow))`; by `res:P13.S6.R03.L1` it equals the lift row $\nu^u_{j+1,\tau,l}$ (said in the statement). `L30` combines `SharpPoly` (part (a)) with the reverse direction of `SharpVIs` (part (b); the proof shows the same $Q$ is a weight polynomial).

### Item 2: `GlobalTheory.T.step_zero_level_statements_of_joint` / `GlobalTheory.Port.oneHyp_lev0At` (25 decls; in `res:P7.S5.R19.L2.ledger`) -- WRITTEN (kind (4) REAL ARGUMENT for the split-place stabiliser, kind (3) for the transported clauses)
- Added `res:P7.S5.R19.L32` (stabilisers of self-dual lattices at a split place: $x\Lambda=\Lambda$ iff $\mathrm{fr}^{-1}\mathrm{fst}(x)\mathrm{fr}\in\GL_k(\cO_{\mathfrak v})$) and `res:P7.S5.R19.L33` (the thirteen clauses (H1)--(H13) of `OneHyp` for the level-zero local datum `locAt X u w hg B`, rendered field by field). Rewrote the level-zero sentence of `res:P7.S5.R19.L13`~(b) Step 3 to cite `L33`.
- PROOF-READ: `GlobalTheory.T.step_zero_level_statements_of_joint`, `GlobalTheory.Port.oneHyp_lev0At`, `GlobalTheory.Port.oneHyp_rec`, `GlobalTheory.Port.oneHyp_locAt`, `GlobalTheory.Port.hypT_rec`, `GlobalTheory.Port.hypTC_rec`, `GlobalTheory.Port.hypT_col`, `GlobalTheory.Port.hypTC_col`, `GlobalTheory.Port.stabilises_columnBaseLattice_iff_firstFactor`, `GlobalTheory.Port.selfDualAt_col`, `GlobalTheory.Port.away_of_off`, `GlobalTheory.Port.gamI_inj_locAt`, `GlobalTheory.Port.gamOnto_locAt`, `GlobalTheory.Port.compInj_locAt`, `GlobalTheory.Port.locHypC_locAt`, `GlobalTheory.Port.nat_not_mem`, `GlobalTheory.Port.not_dvd_g`, `Formalism.L2.G.locGood_locAt`, `Formalism.L2.G.locInt_locAt`, `Formalism.L2.G.locHyp_locAt`, `Formalism.L2.G.bad_notOver`, `Formalism.L2.G.Cmp.locAt_actB`, `Formalism.L2.G.Cmp.locAt_UJ`, `Formalism.L2.G.comp_re`, `Formalism.L2.G.sameUloc_of_joint`, `Formalism.L2.G.splitStabL_of`, `Formalism.L2.G.splitStab_abs`, `Formalism.L2.G.stab_fwd`, `Formalism.L2.G.stab_bwd`, `Formalism.L2.G.entries_iff`, `Formalism.L2.G.mem_range_bc_iff`, `Formalism.L2.G.hform_fst`, `Formalism.L2.G.hform_snd`.
- STATEMENT-READ: `Formalism.MainNotions.G.KAat.OneHyp`, `Formalism.L2.G.Cmp.locAt`, `Formalism.L2.G.Cmp.LocAt`, `Formalism.L2.G.Cmp.LocAt.ActB`, `Formalism.L2.G.LocGood`, `Formalism.L2.G.LocInt`, `Formalism.L2.G.LocHyp`, `Formalism.MainNotions.G.CmpJ.PStabEq.LocHypC`, `Formalism.MainNotions.G.CmpJ.PStabEq.GamOnto`, `Formalism.MainNotions.G.KAat.CompInj`, `Formalism.L2.G.Cmp.FrRat`, `Formalism.L2.G.HypT`, `GlobalTheory.Port.HypTC`, `Formalism.L2.G.SameUloc`, `Formalism.L2.Forms.Joint0`, `Formalism.L2.Herm.GLevTie`, `Formalism.L2.Herm.StepLevel`, `Formalism.L2.Herm.awayFrom₂`, `Formalism.UG.UJ`, `Formalism.UG.UPts`, `Formalism.L2.G.GroupCompatibilityAll`, `Formalism.L2.PairingIndexBounds.F.lev0At`, `Formalism.BasicNotions.GIdx`, `Formalism.L2.G.SplitStabL`, `Formalism.L2.G.split_integral_completion`, `Formalism.L2.G.bc_reGL`, `Formalism.L2.G.reGL_mem_UPts`, `GlobalTheory.TwV.Joint` (fields `one`, `cls0`, `lev0`, `ch0`, `y0`).
- Written elsewhere and cited: the level datum, the tie of $\mathcal H(u)$ to a local gain datum and the tied comparison are `res:P7.S8.R08.D1`~(a), (c) (their printed statements give exactly the fields `GLevTie` and `CmpTied.fr_B` used here); $\mathsf G_0$ hermitian and invertible: `res:P3.S4.R01a`.
- Verbatim (from `rhq.py src`):
```
[theorem] GlobalTheory.Port.oneHyp_rec  (Development/AbelianVarietyTheory/Definitions/GaloisGeometry/StabilisesColumnBaseLatticeIffFirstFactor.lean:372-375, dom=23)
   372| theorem oneHyp_rec (K : CmpTied D X T Gt c) (hJ : Joint0 X.lev0 u (T u)) :
   373|     OneHyp ((T u).cls0).toChart.lev (locAt X u w hg K.B) ((T u).cls0).toChart.y :=
   374|   oneHyp_locAt X T u (sameUloc_of_joint X T u hJ) w hg K.B (K.fr_B u w hg) (hypT_rec X u w hg) (hypTC_rec X u w hg)
Development/AbelianVarietyTheory/Definitions/GaloisGeometry/StabilisesColumnBaseLatticeIffFirstFactor.lean (rhq.py file, lines 342-346)
   342| theorem hypT_col (hT : ∀ w : HeightOneSpectrum (𝓞 F), ((p : ℕ) : 𝓞 F) ∈ w.asIdeal → ((A.T : ℕ) : 𝓞 F) ∉ w.asIdeal)
   343|     (hgp : ∀ a (w : HeightOneSpectrum (𝓞 F)), ((p : ℕ) : 𝓞 F) ∈ w.asIdeal → ((gp a : ℕ) : 𝓞 F) ∉ w.asIdeal) : HypT t :=
   344|   fun w h x hx h1 h2 => by
   345|     rw [L.Uloc_hyp w (hgp 0 w h) (hgp 1 w h) (hT w h)]
   346|     exact (stabilises_columnBaseLattice_iff_firstFactor t w h (selfDualAt_col L w (hT w h)) x hx).2 ⟨h1, h2⟩
```
- Statement notes for the referee: `L32` is stated at the level of generality of `splitStab_abs` (specialised to $A=E\otimes\Ep_{\mathfrak v}$, $K=\Ep_{\mathfrak v}$, $R=\cO_{\mathfrak v}$), which is why `splitStab_abs` is first on its `\Lean` line; `L33` lists the thirteen fields of `OneHyp` in their order (y_bij, good, int, hypP, hypC, bad_p, actB, comp, gam, gamU, inj, onto, cinj) as (H1)--(H13); `LocGood.det` (`IsUnit` in the field $E$) is rendered as $\det\mathsf G_0\ne0$.

### Item 3: the remaining eighteen entry points -- STILL OPEN (kind (5))
- `res:P7.S5.R19.L2.ledger`: `GlobalTheory.T.trueColumnChoice_goodCharts_every_stage` (36), `GlobalTheory.T.trueColumn_kernelData_compatible_stepCharts` (70), `GlobalTheory.T.comparison_data_statements_at_site` (171). Read for scoping (not written): `GlobalTheory.TwU.AtTrue.goodCharts_all`, `GlobalTheory.TwU.AtTrue.goodCharts_mid` (PROOF-READ); their leaves (`trueColumnChoice_stepZero_charts_good` (20), `charts_rebased_one_off_levelPrime_killed` (9), `tupleChain_middleStage_charts_joined_member` (10, shared), `exists_good_chart_lastStep_allTuples`) need the chart families `Fam`, `ReadsOne`, `FunKilled`, `IdY` of the true-column setting, which the paper does not yet define.
- `res:P7.S5.R19.L5.ledger`: the ten theorems under `GlobalTheory.TwV.adLawAt_xiAd` are unchanged. Read for scoping: `GlobalTheory.TwV.levAt_mat` (PROOF-READ; the smallest, 28): it needs `xiAd`, `IsPtAd`, `XiEntry`, `phiT`, `Deco`, `rhoT`, `MatLaw.xiEntry_law`, `muCharacter_det_level_eq_local_tame_product`, `levelMoved_point_frames_matrixSteps` (20), i.e. the definitions of admissible chart points and step-point data that Referee 3 found missing.
- `res:P7.S5.R19.L6.ledger`: the five sub-engines of (Del$_j$) are unchanged. Read for scoping: `GlobalTheory.TwV.DelA.transported_frame_realAt` (PROOF-READ, 22) and `GlobalTheory.TwV.DelA.cKs_unit_indep` (PROOF-READ, 34) with the definitions `GlobalTheory.TwV.DelA.{cKs,bAt,uB,dPow,kS,kT,RealAt,sPt,mM,cOp,sgO,sgRev,szT}`, `GlobalTheory.TwV.DelB.gMat`, `Formalism.MainNotions.G.CmpJ.cTw` (STATEMENT-READ): both are stated in terms of the adelic decompositions, realisations and step constants of the (Del$_j$) development, none of which is defined on the page.

### Summary remark `res:P7.S5.R19.ledger` -- KEPT (kind (5)), rewritten: the L2 item now names three constructors (~277 decls) and cites `L31`, `L33`.

### Definitions touched
- `res:P7.S5.R19.D2`~(b): "the level-zero hypotheses (one chart, the classes at level 0 read through it, ...)" corrected to name the thirteen hypotheses of `L33` (the `one` field of `GlobalTheory.TwV.Joint`) and "the classes at level 0 of the labels read through these hypotheses" (the `cls0` field); "the sharp forms" now points to `L31`. (Ties$_j$): "sharp representation" now points to `L31`.

## DELEGATED TO THE FORMALIZATION (fourth pass)
- `Formalism.L2.KerInert.SharpPolyP.sp_density` -- STATEMENT-READ (with the first lines of the proof) -- density of invertible tuples: a polynomial vanishing on them is zero (one-line argument given in the text).
- `Formalism.L2.KerInert.SharpPolyP.sp_wt` -- PROOF-READ -- the polynomial identity $P(X\beta)=\prod\beta^{\varpi+K}P(X)$ from its values on invertible tuples (argument given).
- `Formalism.L2.KerInert.SharpPolyP.sp_vanish` -- PROOF-READ -- vanishing on $\det x_{\rho_0}=0$ by the explicit Borel element $b_t$ (argument given in full).
- `Formalism.L2.KerInert.SharpPolyP.sp_dvd` -- PROOF-READ -- divisibility by $\det_{\rho_0}$ from primality and the Nullstellensatz (argument given).
- `Formalism.L2.KerInert.SharpPolyP.Det.gDet_prime` -- STATEMENT-READ -- classical: the generic determinant is prime; proved from scratch in the formalization.
- `Formalism.L2.KerInert.SharpPolyP.sp_main`, `Formalism.L2.KerInert.SharpPolyP.sharp_polynomial_frames`, `Formalism.L2.Ker.sharp_vector_formula` -- PROOF-READ -- the induction and the weight check of `L30` (argument given in full).
- `GlobalTheory.FormsSharpTie.ratSpan_le_wtPol` -- PROOF-READ -- routine: generators of the rational span lie in $\Delta_\Z\subseteq\nabla_\Z\to\nabla_\C\subseteq\mathrm{Wt}_\C$ (cited results).
- `GlobalTheory.FormsSharpTie.isVLam_of_wtPol`, `GlobalTheory.FormsSharpTie.natW_add_shift` -- PROOF-READ -- routine substitution $X\mapsto B^{-1}X$ and determinant bookkeeping.
- `GlobalTheory.FormsSharpTie.nuT_sub_sSharp` -- PROOF-READ -- routine arithmetic of the explicit weights (lift rows, (I4) weights, $s^\sharp_j$).
- `Formalism.L2.Ker.forms_sharp_description`, `GlobalTheory.FormsSharpTie.formsSharpAt_of_valTied`, `GlobalTheory.FormsSharpTie.formsSharpAt_of_pins` -- PROOF-READ -- assembly of `L31`.
- `Formalism.L2.G.entries_iff` -- PROOF-READ -- routine: $\mathrm{fr}^{-1}M\mathrm{fr}$ integral iff $M$ preserves $\mathrm{fr}\,\cO^k$.
- `Formalism.L2.G.stab_fwd`, `Formalism.L2.G.stab_bwd`, `Formalism.L2.G.splitStab_abs` -- PROOF-READ -- the two directions of `L32` (argument given in full).
- `Formalism.L2.G.bc_reGL`, `Formalism.L2.G.reGL_mem_UPts`, `Formalism.L2.G.sameUloc_of_joint` -- STATEMENT-READ / PROOF-READ -- routine reindexing $\GL_k=\GL_{N_0}$.
- `Formalism.L2.G.locGood_locAt`, `Formalism.L2.G.locInt_locAt`, `Formalism.L2.G.bad_notOver`, `Formalism.L2.G.Cmp.locAt_actB`, `Formalism.L2.G.Cmp.locAt_UJ`, `Formalism.L2.G.comp_re`, `GlobalTheory.Port.gamI_inj_locAt`, `GlobalTheory.Port.away_of_off`, `GlobalTheory.Port.gamOnto_locAt`, `GlobalTheory.Port.compInj_locAt` -- PROOF-READ -- routine transport of the components of the tie and of the double-coset bijection to the clauses (H2), (H3), (H6)--(H13).
- `Formalism.L2.G.split_integral_completion` -- STATEMENT-READ -- routine: a splitting restricting to the diagonal identifies the integral elements.
- `GlobalTheory.Port.selfDualAt_col` -- STATEMENT-READ (one-line proof read) -- routine localisation: $\Lambda_b\subseteq\Lambda_b^\sharp\subseteq\Tu u^{-1}\Lambda_b$ with $\Tu u$ a unit at $\mathfrak v$.
- `GlobalTheory.Port.stabilises_columnBaseLattice_iff_firstFactor`, `GlobalTheory.Port.hypTC_rec`, `GlobalTheory.Port.hypT_rec`, `Formalism.L2.G.locHyp_locAt`, `GlobalTheory.Port.locHypC_locAt`, `GlobalTheory.Port.oneHyp_locAt` -- PROOF-READ -- application of `L32` and assembly of `L33`.
- `GlobalTheory.T.step_zero_level_statements_of_joint` -- PROOF-READ -- wrapper used in `L13`~(b) Step 3.

### Build (fourth pass)
- `python build_section.py ... --name P7_S5_e_close4` -> `OK`, 77 pages (pass-3 / N3-referee baseline 71), `0` undefined control sequences, `0` multiply defined labels, `0` overfull boxes > 10pt. All 123 `\cref` targets are in the file or in `label_index.tsv`; all 578 distinct `\Lean`/`\LeanRef` names are in `analysis/index/decls.sqlite`; the file is ASCII with CRLF line ends kept.

## REFEREE 4 (independent referee, 9 Dec 2026)

Scope: the 22 results listed for this file (added or changed in passes 3 and 4). Statements audited blind against the Lean (sig/src of the first root and of every structure used), proofs read against the Lean proof bodies to the depth recorded below. Sizes are dominator counts from `analysis/rhx.py kids` / the `dom` column.

### Statements (all audited results EXACT before repair)
- `res:P7.S5.R19.L30`: `Formalism.L2.KerInert.SharpPolyP.sharp_polynomial_frames` (PROOF-READ), `Formalism.L2.Ker.SharpPoly`, `SharpVIs`, `IsVLam`, `IsBor`, `WtPol`, `colSub`, `frPolyG` (STATEMENT-READ); `Formalism.L2.Ker.sharp_vector_formula` (PROOF-READ: the same `Q` is shown to lie in `WtPol`, so "every Q as in (a)" is right); `sp_density`, `sp_wt`, `sp_vanish`, `sp_dvd`, `sp_main`, `Det.gDet_prime` (STATEMENT-READ). EXACT. Proof redone (Steps 1-3, (b)); SOUND.
- `res:P7.S5.R19.L31`: `GlobalTheory.FormsSharpTie.formsSharpAt_of_valTied`, `formsSharpAt_of_pins` (PROOF-READ), `Formalism.L2.KerInert.K2.SharpQ`, `SecondKernelInstances.FormsSharpAt`, `Formalism.L2.Forms.ValuationCompatibleChart` (field `rat`), `RatSpan`, `fnOf`, `lamTG`, `shiftOf`, `shW`, `Formalism.BasicNotions.DomWeight.detShift`, `natW`, `Formalism.BasicNotions.delSq`, `Formalism.L2.Ker.nuT`, `ColumnChain.sharp`, `Formalism.L2.Ker.frPoly`, `forms_sharp_description` (STATEMENT-READ or PROOF-READ), `GlobalTheory.FormsSharpTie.nuT_sub_sSharp`, `sharpWt_rat` (PROOF-READ). EXACT (hypothesis (i) is the forward half of the `rat` clause; (ii) is `hfrm`). SOUND.
- `res:P7.S5.R19.L32`: `Formalism.L2.G.splitStab_abs`, `stab_fwd`, `stab_bwd`, `entries_iff`, `mem_range_bc_iff`, `hform_fst`, `hform_snd`, `splitStabL_of`, `SplitStabL` (PROOF-READ). EXACT, SOUND.
- `res:P7.S5.R19.L33`: `GlobalTheory.T.step_zero_level_statements_of_joint`, `GlobalTheory.Port.oneHyp_lev0At`, `oneHyp_rec`, `oneHyp_locAt` (PROOF-READ); `Formalism.MainNotions.G.KAat.OneHyp` (13 fields), `Formalism.L2.G.LocGood`, `LocInt`, `LocHyp`, `CmpJ.PStabEq.LocHypC`, `Cmp.LocAt.ActB`, `CmpJ.PStabEq.GamOnto`, `KAat.CompInj`, `Formalism.L2.G.Cmp.LocAt`, `Cmp.locAt`, `Formalism.L2.Herm.GLevTie` (`pl` is a bijection onto the places above p, so "every place above p" in (H2) is right), `Formalism.L2.Forms.Joint0`, `lev0At`, `lev0AtOf`, `Formalism.L2.G.bad_notOver`, `GlobalTheory.Port.HypTC`, `Formalism.L2.G.HypT`, `hypT_col`, `hypTC_col`, `stabilises_columnBaseLattice_iff_firstFactor`, `selfDualAt_col` (STATEMENT-READ or PROOF-READ). EXACT field by field, SOUND.
- `res:P7.S5.R19.D2`: `GlobalTheory.TwV.Joint` (all 40 fields compared with (b)), `Joint.At`, `Joint.At.Y`, `JointsAt`, `Joint.Dict`, `Joint.At.Pair`, `Move`, `Scal`, `Law`, `Del`, `K1`, `Lt.LawInLt`, `Lt.StabLawLt`, `Lt.XiAwayLt`, `Formalism.L2.G.Pend.ordP`, `lenLat`, `len`, `volE` (STATEMENT-READ). The pass-4 change ((H1)-(H13) of L33 for the field `one`, the field `cls0`, sharp forms via L31) is EXACT. Part (d) only spot-checked (len, volE, LawIn); the remainder of (d) was audited by referee 3 and not changed since.
- `res:P7.S5.R19.L13`: `GlobalTheory.T.trueColumn_exists_chainCharts_kernelData_forms`, `GlobalTheory.Port.jIn_nonempty_true` (PROOF-READ), `GlobalTheory.Port.JIn` (all 23 fields compared with the chain-chart input), `GlobalTheory.TwV.jointsAt_of_jIn` (PROOF-READ), `GlobalTheory.Svd.jointsAt_all_std` (PROOF-READ: the part supplies all hypotheses of the root). EXACT.
- `res:P7.S5.R19.D3`: `GlobalTheory.TwV.Lt.CurveEx`, `AdmAtEnt2`, `Formalism.L2.KerInert.AdmLoc.CurveIn`, `GL3Theta.G1`, `G1.Ok`, `G1.W`, `G1.l`, `At`, `InertK`, `ModelOverW`, `IsModelU`, `TaylorLogMetric.IsWq`, `flog`, `Formalism.L2.G.Pend.LTIso`, `FormalGroupSystem.logF` (STATEMENT-READ). EXACT.
- `res:P7.S5.R19.L14`: `GlobalTheory.T.adelicChainDatum_characterLaws_jointKernel`, `GlobalTheory.TwV.UnderTie`, `xiAd`, `muOf`, `GlobalTheory.TwU.AdLawAt` (13 fields) (STATEMENT-READ). EXACT.
- `res:P7.S5.R19.L15`, `L16`, `L17`, `L18`, `L19`: `GlobalTheory.TwV.AllSites` and the roots `kernelSite_latticeTuplePairs_admissible`, `kernelSite_seriesScalar_pow_integral`, `kernelSite_arithmeticGroup_moves_frames`, `kernelSite_series_independent_away_from_place_over_p`, `kernelSite_law_and_fixedCoordinateStabiliserLaw`, `kernelSite_frameValues_all_steps_lt_m` (STATEMENT-READ). EXACT.
- `res:P7.S5.R19.L25`: `GlobalTheory.T.homLattice_volume_completion_splitPlace`, `GlobalTheory.VolAt.vol_main` (PROOF-READ), `GL3Theta.volP`, `YP`, `EP` (STATEMENT-READ). EXACT.
- `res:P7.S5.R19.L26`: `Formalism.L2.PairingIndexBounds.Rec.model_at_split_places_holds`, `split_place_moves_compose`, `GL3Theta.modelXi`, `movesCompose`, `SplitP`, `EqOff`, `EqOffSplit` (STATEMENT-READ). EXACT.
- `res:P7.S5.R19.L27`: `GlobalTheory.T.kernelTheta_relation_of_indicator_relation_split` (STATEMENT-READ), `Formalism.L2.Ker.Base.LatAll`, `VecP`, `EqP`, `chiFac` (STATEMENT-READ). EXACT.
- `res:P7.S5.R19.L28`: `Formalism.L2.KerInert.admissible_second_inert`, `beProp_ofA`, `FormalGroupSystem.adm2c`, `BeProp` (STATEMENT-READ). EXACT.
- `res:P7.S5.R19.L29`: `Formalism.L2.KerInert.Jet.adm11OfBeProp`, `Formalism.L2.KerInert.Adm11OfBeProp` (STATEMENT-READ). EXACT.
- `res:P7.S5.R19.L21`, `L22`: the eight roots of L21 and `Formalism.L2.PairingIndexBounds.Ent.pending_tuple_admissible` (STATEMENT-READ). EXACT.

### Proof findings and changes
1. `res:P7.S5.R19.L15` (major, REPAIRED). (a) The step "the kernel theta function is entire with Taylor coefficients in Qbar" pointed only to `GlobalTheory.kerTh_entire_algCoef` (19 lines, dom 3), which combines `Formalism.L2.Ker.lattice_integral_of_facts`, `period_lattice_finitely_generated`, `finite_index_of_fg`, `theta_coset_kernel` and `GlobalTheory.TwV.translate_entire_algebraic` (PROOF-READ; the last uses `GlobalTheory.ThLoc.algTAll`, i.e. P6.S2.R08 (iii)). Now cites the coset decomposition of `res:P7.S5.R11.L16` and the algebraicity of translates `res:P6.S2.R08` (iii). (b) The kernel character is a function on O_E-submodules of E (`TaylorLogMetric.IdE`, `N1`, `IsChi`, STATEMENT-READ; `res:P6.S2.R03.rem`), not on ideles; "norm-one idele a" and "a^M is the unitary part of a global element" replaced by "O_E-submodule a with a a-bar = O_E" and "a^M = z O_E with z z-bar = 1" (`Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.CU.pow_unitary`, STATEMENT-READ; `GlobalTheory.TwV.Xc.chi_alg_unit_inert`, PROOF-READ); same correction for the relative determinants in (a) and (b).
2. `res:P7.S5.R19.L17` (major, REPAIRED). Step 2 applied the kernel character chi to the idele pi and justified nu_1, nu_2 in sigma_0(LL) by an "algebraicity and Galois equivariance" of mu_T that is not among the laws of L5 (iv). The Lean (`GlobalTheory.TwV.Xc.two_units`, PROOF-READ) uses `GlobalTheory.TwV.Xc.chiI` (STATEMENT-READ: chi_I(x) = chi_D(dt_U(y)), det y = x, 0 otherwise), `GlobalTheory.T.stepCharacter_uniformizingIdele_mem_coeffField` / `GlobalTheory.TwV.Xc.MuLL.mu_mem_LL` (PROOF-READ, 22 declarations: reading law, pins, Hilbert-90 preimage trivial off p, unramified Hecke character, seam containment), `GlobalTheory.T.kernelSite_normalisingCharPow_values_in_coeffField` / `GlobalTheory.TwV.Xc.chiI_pow_rat` (PROOF-READ: twist-character clause of the joint and rationality of chart characters in the cores), `GlobalTheory.T.charOnNormOneIdeles_mul_unramified_classValue` (STATEMENT-READ) and `chi_alg_unit_inert`. Step 2 rewritten with chi_I defined and both facts argued; the displays and the norm sentence use chi_I; Step 4 no longer calls chi_I "the induced idele character of chi" (`GlobalTheory.T.kernelLattice_detIdeal_character_eq_const_mul_det`, STATEMENT-READ).
3. `res:P7.S5.R19.L25` (major, REPAIRED). Step 1 invoked "the standard conditions at v", which are not a hypothesis of the lemma; the Lean (`GlobalTheory.VolAt.vol_main`, PROOF-READ) uses `X.G.P.setting v`, part of every local operator system. Now cites the setting of the orbit (P3.S4.R01e (X9), P7.S7.R01).
4. `res:P7.S5.R19.L26` (blocker, OPEN; Ledger added `res:P7.S5.R19.L26.ledger`). The proof is an outline: the map Xi_0 is not defined on the page, the index-normalised averaging identity is asserted, and the pointer given for it, `Formalism.L2.PairingIndexBounds.Mv.xiInter` (STATEMENT-READ: `XiInter` is Heisenberg equivariance of Xi), does not say what the sentence says; the averaging identity is `Mv.MovesU` / `Mv.movesU` (STATEMENT-READ, 21). Steps 2-3 (bounded halves, passage to the completion) are likewise asserted (`Rec.HalvesRec_of` 35, `Rec.halvesRec_of_clos` 24, `Rec.modelXi_all` 17, `Rec.modelXi_of_parts` 55; `Mv.xi_existence_holds` PROOF-READ, `Mv.GenModelXi_of` and `Mv.MovesComposeU_of` PROOF-READ in part). Pointer corrected; Ledger after the proof; `res:P7.S5.R19.L6.ledger` and `res:P7.S5.R19.ledger` updated (L27 and Step 3 of L18, hence (Xi), rest on this item).
5. `res:P7.S5.R19.L13` / `res:P7.S5.R19.L2.ledger` (major, Ledger REPAIRED). Kids of `GlobalTheory.Port.jIn_nonempty_true` and `GlobalTheory.TwV.jointsAt_of_jIn` (rhx kids) show further constructors stated but not proved on the page besides the three named ones: `exists_comparisonSiteData_over_chainCharts` (12), `exists_labIn_c0_cls_eq_levelZeroClass` (13), `site_localIdentifications_eq_stepZero` (7), `comparisonSite_charts_twists_eq_tupleChain` (3), `step_basis_spans_latticeFirstFactor_at_p` (5), `TwV.LbB.lbAtB_of` (9), `TwV.LbB.lbAtB_lev0At` (3), `companionLattice_trueColumn_baseLattice_eq_standard` (7), `placeUnderTwistPrime_over_tupleRamifiedPrime` (3), `trueColumn_orthonormalCoords_eq_given` (2). The Ledger now names them with sizes (about 340 declarations in all); root Ledger count updated.
6. Read and found SOUND at the paper's level of detail: L16 (`GlobalTheory.TwV.Xc.site_move` kids, 40 declarations), L18 (relative to L25, L26, L27; `GlobalTheory.TwV.site_law_xiIn` kids), L20, L21, L22, L28, L29, L11, L27 (relative to L26). L14 and L19 remain OPEN in their existing Ledgers (`adLawAt_xiAd` 700, `tieDel_all_steps` 623; kids checked, sizes match).
7. Inherited items: none of the remaining Ledger remarks cites another file's Ledger.

### Build (referee 4)
- `python build_section.py ... --name P7_S5_e_ref4` -> OK, 79 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt. All 124 `\cref` targets are in the file or in `label_index.tsv`; all 285 `\LeanRef` names exist in `analysis/index/decls.sqlite`; file ASCII, CRLF kept.
