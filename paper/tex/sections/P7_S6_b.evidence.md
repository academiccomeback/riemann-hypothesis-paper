# Evidence for P7_S6_b (unit P7.S6.R12, with lemmas P7.S6.R12.L1, L2, L3 and Ledger remark)

Unit: P7.S6.R12 "Column valuations at the level primes through integral p-adic moments of kernel jets".
Tag: [Origin F | Mode prove | Evidence SR | Ready D | Split REQUIRED], tracing queue `GlobalTheory.MomN.exists_per` (401),
`GlobalTheory.LvT.Built.Assemble.sharpBound_stability_latticeColumnChain` (324).

## Split (lemmas decided after reading the proof)

The proof tree of the root (dom 2,368) is a chain of one-line wrappers ending in `row_true` (dom 2,364), whose real
content splits as follows. Lemmas written before the unit:

- `res:P7.S6.R12.L1` Sharp column bound of a chain from the stability package. Root
  `GlobalTheory.LvT.levelChainSharpColumnValuation_of_stability` (dom 19). COMPLETE PROOF.
- `res:P7.S6.R12.L2` Transfer of the sharp bound to the twisted columns (step-zero tie + sharp bound of the twisted
  chain => twisted column bound with exact valuation). Roots `GlobalTheory.LvT.TwSharp.tupleChainSharpColumnValuation_of_twisted`
  (dom 4) and `GlobalTheory.Proof.ColumnWeightTwisted.colGeTw_of_tupleChainSharpColumnValuation` (dom 2). COMPLETE PROOF.
- `res:P7.S6.R12.L3` The stability package at true columns: (i) own chain = mu0-chain, (ii) stabiliser orders prime to
  T_u, (iii) stability package, (iv) step-zero tie. Root `GlobalTheory.LvT.Built.TrueCols.trueColumns_chain_last_step_sharp_bound`
  (dom 2,305). (i), (ii) PROVED; (iii), (iv) LEDGER.
- `res:P7.S6.R12` theorem: (a) sharp column bound, (b) twisted column bound (both pointwise at true-column data), and
  (c) the bundle-point row form of the first Lean root. Proof complete modulo the Ledger.

## Lean declarations read

PROOF-READ (body read, text follows it):
- `GlobalTheory.T.levelPrimeColumnValuations_bundlePoints_overColumns` (wrapper: `first | exact @row_level_valuations ...`).
- `GlobalTheory.Fc.Cv.row_level_valuations` (Row0.row of validForConstructedPointClasses_eventuallyWorkingClass of
  property_at_constructedPoints_of_trueColumnsView, then `rw [hv.tw_eq]` and `closing_true_cols w.I w.ok hv.jets hs w.l Z w.l0 O.X u`).
- `GlobalTheory.LvT.Built.TrueCols.closing_true_cols`, `GlobalTheory.T.trueColumns_row_sharp_bounds` (wrappers).
- `GlobalTheory.LvT.Built.TrueCols.row_true` (own part via `own_eq` and `levelChainSharpColumnValuation_ownChain_iff`
  (Iff.rfl); twisted part via `tupleChainSharpColumnValuation_of_twisted` + `colGeTw_of_tupleChainSharpColumnValuation`;
  the hypotheses UsedT, mu != mu0, resChar w notin Dx.Qp mu are introduced and not used).
- `GlobalTheory.LvT.Built.TrueCols.trueColumns_chain_last_step_sharp_bound` (obtain from fivePointLaws_trueChains;
  hT: finrank E * N(m) + 1 < T u from `X.a_gt`, `X.T_gt u`, `finrank E = 2f`; hW from `wtSigns_assemble_iff`;
  then `(sharpBound_stability_latticeColumnChain ...).1`).
- `GlobalTheory.LvT.Built.Assemble.sharpBound_stability_latticeColumnChain` (top level: the order of the sub-steps
  and which conclusion feeds which; sub-lemmas STATEMENT-READ only).
- `GlobalTheory.LvT.levelChainSharpColumnValuation_of_stability` and all of `GlobalTheory.LvT.ColSharp.*` in
  LevelChainSharpColumnValuationOfStability.lean (colUp, colUp_eq, colT_eq, emb_mem, fold_mem, Uprod_mem, Upow_mem,
  colUp_mem, scalar_eq, fold_comm, Uprod_comm, Uprod_colUp, chain_into, card_VVT, expT_nonneg, val_pow, quot_mem, loss_eq).
- `GlobalTheory.LvT.TwSharp.weight_eq`, `weightSup_eq`, `exponent_eq`, `tupleChainSharpColumnValuation_of_twisted`.
- `GlobalTheory.Proof.ColumnWeightTwisted.exists_int_m_mul_EatT`, `colGeTw_of_tupleChainSharpColumnValuation`.
- `GlobalTheory.LvT.Built.TrueLaws.own_eq`, `dat_ch` (rfl), `split`, `sees`, `kerEq`, `kerDil`, `moveStep_fam`,
  `kernelCondition_at_row_family`, `laws_true_fam` (top level only; used for the Ledger description).
- `GlobalTheory.LvT.StabOrder.stabUnit_of_embed`, `stabUnit_of_chainIn`, `prime_le_of_embed_GL`, `prime_le_of_embed`.
- `GlobalTheory.Fc.Cv.view_at_built` (top level), `GlobalTheory.Fc.validForConstructedPointClasses_eventuallyWorkingClass`,
  `GlobalTheory.Fc.Row0.row`, `GlobalTheory.Fc.Row.map` (top level), `GlobalTheory.Fc.EvP.of_all`, `EvP.mono`.
- `GlobalTheory.LvT.TrueStep0.step0Tie_trueCols` (top level only: seen marks rfl; inclusion by `nlam_map` with six
  hypotheses; not reconstructed, Ledger (4)).

STATEMENT-READ (definitions or statements only):
- Definitions: `GlobalTheory.Fc.AllBundlePointProperties.LevelPrimeColumnValuationsAtBundlePoints`,
  `LevelPrimeColumnValuationsClosed`, `GlobalTheory.Fc.EvC`, `W1`, `W3`, `BdT`, `LkT`, `RawSel`, `Row0`, `objAt`,
  `GlobalTheory.Fc.Cv.OverCols`, `HasCols`, `ColView`, `GlobalTheory.PerQ.RowInt`, `GlobalTheory.Mem.Top.V4.Slot`,
  `GlobalTheory.Mem.Col2.TC` (= ColIn), `ColIn` (fields), `ColIn.Ok` (fields), `ColIn.JetsIn`, `TC.Later`,
  `GlobalTheory.Mem.PreX` (fields a, T_gt, a_gt), `GlobalTheory.LvT.WtSign.BaseSigns`, `SignLaw`, `uLast`, `eFirst`,
  `GlobalTheory.LvT.Ch`, `own`, `tw`, `TauWeight`, `Fn`, `Vl`, `Uop`, `VVT`, `Uprod`, `imgL`, `Sram`, `expT`, `Nlam`,
  `OverT`, `tpow`, `KT`, `colT`, `Into`, `ETpi`, `ET`, `Conclusion5Sharp` (chain form), `LevelChainUOperatorCommutation`,
  `TupleChainSharpColumnValuation`, `FormsStable`, `UKSharp`, `WtBounds`, `StabUnit`, `Step0Tie`,
  `GlobalTheory.LvT.TwColumn.WtSigns`, `GlobalTheory.LvT.Built.Split`, `Above`, `Dat` (fields), `Dat.Sees`, `Dat.Ker`,
  `KerEq`, `KerDil`, `KerUK`, `KerBar`, `KerP`, `Formalism.BasicNotions.TwForms` (fields), `MemberForms` (fields lv,
  lv_rank, fv, up, upT, tauOf, seenP, lam, lam_eq, Fi, Fi_zero, lat, emb, emb_basis), `MemberForms.S`,
  `Formalism.BasicNotions.EatT`, `DV.ur`, `Formalism.MainNotions.product_first_zeroth_parts.Conclusion5Sharp`, `ETpi`,
  `ET_eq`, `Formalism.L2.G.Adm2InU.TwistedColumnBoundAtT`, `Formalism.MainNotions.WeilJacquetShalikaLaw.ColGeTw`, `VGe`,
  `GlobalTheory.IndefiniteRowSideFullHecke.JetSumTable.JetMoments`.
- Statements: `GlobalTheory.T.fivePointLaws_trueChains`, `GlobalTheory.T.trueChainKernels_bound_levelPrimePlaces`,
  `GlobalTheory.T.twistedChain_initialLattice_compatible_trueColumns`, `GlobalTheory.T.property_at_constructedPoints_of_trueColumnsView`,
  `GlobalTheory.LvT.UKS.ukSharp`, `GlobalTheory.LvT.levelChainUOperatorCommutation_of_pointPairLaw`,
  `GlobalTheory.LvT.formsStable_of_tgtEq`, `GlobalTheory.LvT.WtSign.wtSigns_assemble_iff`, `wtSigns_iff`,
  `GlobalTheory.LvT.wtBounds_of_nonneg`, `GlobalTheory.Fc.Sg.baseSigns_of_bPt`.

## STATEMENT PASS (unit was Ready D; the statement is now established)

| Lean | meaning in the printed statement |
|---|---|
| `LevelPrimeColumnValuationsAtBundlePoints Q Lk` | `Row Q Lk (fun A _ => EvC R A)`: (c) of the theorem |
| `EvC R A` | closed on `W3 A`: exists x0, for x >= x0, x > x_F, i in I(x): R(D(x,i), O(x,i)) |
| `W3 A` | W1 A (A, DGamDvd, TameDistinct, Boxes, QDRows, C_YL <= 9, DGamSmooth, TwGood) and design choices with C_0 = 3 and TuSize and DGamSize; printed as "families of the class in the working class with design choices for C_0=3 and the size conditions on T_u and D_Gamma" |
| `OverCols Q` | Q contained in `HasCols` = cores at a position with `ColView` (jets, RowInt, tw_eq, tied tuple) |
| `Conclusion5Sharp D u` | (a): for w over T_u, c with val_w(c) = n in Z (so c != 0), e_w m E_T(u,w) <= n: c col maps N_lambda(u,w) into S_{m,w} |
| `TwistedColumnBoundAtT Dx tw u` | (b) restricted to used mu != mu0 with resChar w notin Dx.Qp mu, with "a = 0 or v_w(a) >= -e_w m E_T" |
| `ColGeTw`, `VGe`, `ur` | y = a z, z in O_w L_m(u,mu), a = 0 or e_w * s <= vAdd(a) with s = -m E_T |
| `Nlam`, `Sram`, `expT`, `Uprod`, `VVT`, `Uop` | N_lambda, S_{0,w} cap V_0^ram, e_T(w), U_w^{(i)}, V_T(w), U_v as printed in L1 |
| `EatT`, `ETpi`, `TauWeight` | E_T(u,w), W_tau as printed in L1 |
| `ColIn.Ok`, `JetsIn`, `BaseSigns` | conditions of a column input (named), jet condition (named), sign law u_k(tau) <= -(k-1)/2 at tops, e_1(tau) >= k/2 |

Totality conventions made explicit: `val w c = (n : WithTop Z)` excludes c = 0 (stated as c in LL^x); `(T:R)^((t+1)/2)`
is T^s with s = (t+1)/2 integer (t odd); `(i*(t+1)/2 : N)` is the floor; E_T = 0 at places not seen; `Uprod` is a
composite in the fixed order of `Finset.toList`.

## Disagreements between sketch and Lean, and with the blueprint

1. The statement_sketch was empty ("not yet established"). The statement printed follows Lean.
2. The first Lean root states only the bundle-point row form (c), whose notions (slots, constructed points, rows,
   column data, the working class `W3`) are defined in Part XIV, Section 2 (P14.S2.R30ab, R30ad, R30c, R30d, R31b),
   i.e. LATER than Part VII. The theorem therefore uses forward references in (c) and in the proof of (c). The
   pointwise content (a), (b) uses the objects of a column input (P14.S2.R31b (a)), also defined later. RECOMMENDATION
   to the editors: either move the definitions of column inputs/completions/twisted forms before Part VII, or move (c)
   to Part XIV and keep (a), (b) here relative to a point with twisted forms (P14.S4.D16a), which L1, L2 already do.
3. The trace (P14S4_predicates.md D21) and the record (field aP10) quantify over used mu != mu0 with T_u notin Q_p(mu);
   the proof proves the bound for every tuple, with a != 0 and equality v_w(a) = -e_w m E_T. Recorded in the remark.
4. The census (sweep_S06 D2.a) places `MomN.exists_per` and the p-adic moments under this unit; confirmed: they enter
   only through `fivePointLaws_trueChains` (laws KerBar and KerP), i.e. through Ledger item (1). The column valuation
   argument proper (L1) uses only the stability package.
5. `GlobalTheory.Published.InducedSimpleLowestAlcove` (used by the level-prime kernel bounds) is UNASSIGNED to an
   Appendix A entry in the blueprint (line 2726); it is an input of Ledger item (1).

## Results used that are not in the unit's deps

- P3.S4.R02 (a point), P3.S4.R12 (working classes): earlier, should be added.
- P14.S2.R30ab, P14.S2.R30ad, P14.S2.R30c, P14.S2.R30d, P14.S2.R31b, P14.S4.D16a, P14.S4.D20, P14.S4.D21: LATER
  (forward references; see disagreement 2). P14.S4.D* are units of the trace2 statement pass, not yet in the results files.
- Deps of the unit not used in the printed text (they belong to the ledgered parts: moments, Weyl modules, Minkowski):
  P2.S4.R01a, P3.S4.R03, R04, R05, R06, R07, R09, R14, P4.S4.R00a, P5.S1.R07, P5.S1.R08, P5.S2.R10, P5.S2.R11,
  P5.S3.R01, P6.S2.R06b, P6.S10.R01, P7.S1.R01, A.3.5, A.4.3, A.8.2, A.8.4, A.8.5. Used: P2.S5.R05, P3.S1.R01,
  P3.S4.R01, P3.S4.R10, P3.S4.R21, P4.S3.R11a, P6.S2.R01.

## Own routes

- L3 (ii): the bound "a prime l dividing the order of a finite subgroup of GL_n(E) satisfies l <= n[E:Q] + 1" is proved
  in the text by Cauchy's theorem and the degree of Q(zeta_l). Lean: `prime_le_of_embed_GL` -> `prime_le_of_embed` ->
  `prime_le_of_dvd_card` (the last STATEMENT-READ only; its proof was not read). The embedding of the stabilisers into
  GL_{N_i}(E) and its injectivity (`(I.S i).gam`, `(hI.step i).stab_inj`) are STATEMENT-READ; Bd.E = host field and
  Bd.J.T = T_u are definitional (`subst hBd; show ...` in the Lean proof).
- L1: follows the Lean proof step by step (chain_into, Uprod_colUp, loss_eq, quot_mem); only (F1), (F3), (C), (U),
  (W.1) are used, as in Lean (WtBounds.2 and FormsStable.2.1 unused).

## Ledger entries (Remark res:P7.S6.R12.Ledger), with Lean entry points

1. Five kernel laws at true chains: `GlobalTheory.T.fivePointLaws_trueChains` (1,961) := `GlobalTheory.LvT.Built.TrueLaws.laws_true_fam`;
   inputs `GlobalTheory.T.kernelJets_levelPlace_integralMoments` = `GlobalTheory.MomTop.jetMoments` (1,599; with
   `GlobalTheory.MomFin.moments_fin`, `GlobalTheory.MomN.exists_per`, `GlobalTheory.MomN.transPrime_int`,
   `GlobalTheory.MomT.jetMoments_of_unitPeriod`), `GlobalTheory.T.weylModule_simple_closedLowestAlcove`
   (`GlobalTheory.Published.InducedSimpleLowestAlcove`), `GlobalTheory.T.trueChainKernels_bound_levelPrimePlaces`,
   `GlobalTheory.T.trueChainKernels_bound_conjugatePrimePlaces`, `kernelCondition_at_row_family`, `kerEq`,
   `GlobalTheory.T.trueChainKernel_eq_pointKernel_at_representatives`, `kerDil`, `split`, `sees`.
2. Five laws => stability package: `GlobalTheory.LvT.Built.Assemble.sharpBound_stability_latticeColumnChain` (324)
   minus L1 and L3 (ii): `exists_levelPrimePointModel_realisation`, `exists_coordinates_valueLattices_eq_weylLattices`,
   `exists_pointKernel_realised_models`, `dilateLaw_/heckeLaw_/conjugatePrimeBound_pointKernel_of_coefficientKernel`,
   `IntPPass.intP_of_kerP`, `formsStable_of_tgtEq`, `levelChainUOperatorCommutation_of_pointPairLaw`, `UKS.ukSharp`,
   `wtBounds_of_nonneg`.
3. Weight signs: `GlobalTheory.LvT.WtSign.wtSigns_assemble_iff`, `wtSigns_iff`.
4. Step-zero tie at true columns: `GlobalTheory.LvT.TrueStep0.step0Tie_trueCols` (26); transport for (c):
   `GlobalTheory.Fc.Sg.baseSigns_of_bPt`, `positionOf_ind` inside `GlobalTheory.Fc.Cv.view_at_built`.

Status: (a), (b), (c) are proved modulo Ledger items (1) to (4). L1 and L2 are PROOF-READ and complete.

## Build

`build_section.py` result: OK, pages = 10, undefined control sequences 0, multiply defined labels 0, overfull boxes
> 10pt 0; 24 undefined references (other chunks and later Parts, expected).

## REVIEW RESPONSES (referee pass; report in reviews/P7_S6_b.review.md; draft kept in build/scratch_P7_S6_b_referee/)

- F1 (major, order W3: statements/proofs use Part XIV units P14.S2.R30ab/R30ad/R30c/R30d/R31b, P14.S4.D16a/D20/D21): PARTLY FIXED. L1 now defines chains through P3.S4.R01c/R01d (no Part XIV notion); L2 restated for the own chain X(u) and an arbitrary second chain X' with maps e_0, tw (tw an instance of the twisting isomorphism epsilon^0 of P3.S4.R02 (P8)), so it no longer uses P14.S4.D16a. NOT FIXED: L3 (column inputs, P14.S2.R31b) and (c) of the theorem (slots, rows, P14.S2.R30d used in the proof) still depend on Part XIV; editors must move (c) and L3 to Part XIV or move the definitions earlier (remark cmp (1) says so).
- F2 (major, essential step ledgered: L3 (iv) = (F1),(F2),(F3),(C),(U) at true columns, Ledger (1),(2), with the p-adic moments of the title; W9 split of the tracing queue not delivered): NOT FIXED (needs a dedicated split of fivePointLaws_trueChains / laws_true_fam / MomTop.jetMoments and of sharpBound_stability_latticeColumnChain). Ledger (1),(2) descriptions re-checked against KerUK, KerBar, KerP, Sees, Split (STATEMENT-READ): accurate.
- F3 (major, Ledger (3) weight signs reconstructible): FIXED. New L3 (iii) proves (W) and s^div_i >= 0 from the sign law via P3.S4.R01d (I4) (b^top = -u_k - (k-1)/2), P3.S4.R01 (c) (u_k, e word independent), P3.S4.R01c (a) (s^div_i = e_{i+1} - N_i/2) and the gaps of P3.S4.R01 (a) (e_{j+1} - e_j >= t+3). Follows Lean wtSigns_iff, bTop_cast, sDiv_cast, e_ge, sExp_nonneg (PROOF-READ by the referee). Only the identification of the parameters and top places of D with those of B (wtSigns_assemble_iff: mem_tops, Base.mem_wts_tops; definitional) is in the new Ledger (3).
- F4 (minor, Ledger (4) step-zero tie ledgered whole): FIXED. The reduction is printed as L2 (a), following GlobalTheory.LvT.StartTie.nlam_map (PROOF-READ); L3 (v) applies it. Ledger narrowed to (3) definitional coincidence of positions, tau_w, seen marks (rfl in step0Tie_trueCols) and (4) the step-0 identities uop_mem, uop_eCls0/ulist_eCls0, nm_eCls0 (top level read; they use the decorations of the true columns).
- F5 (minor, first Lean root of L3 states the sharp column bound, which L3 did not state): FIXED, new item L3 (vi) (from (iii), (iv) and L1); theorem (a), (b) now cite L3 (vi).
- F6 (minor, L3 (ii): built datum is the explicit construction TrueLaws.dat, not a consequence of the ledgered laws; range i <= m missing; letter A clashes with the group A): FIXED (reworded with dat/dat_ch, "for 0 <= i <= m", alpha_Pi).
- F7 (minor, L1 statement: chain re-described instead of P3.S4.R01c/R01d; b_top introduced as free integers instead of -lambda_0(tau)_{last} (MemberForms.bTop); K_i linearity unstated; no dictionary to P3.S4.R14 (c), R21a (1), R06 (E2)): FIXED (chain := member over P^u with integral structure; bracketed dictionary of names; b_top = -lambda_0(tau)_{k-1} with 0-based indexing explained; K_i C-linear; identification sentence for X(u) with N^lambda_w(u), Wt(u,tau), E_T(u,w)).
- F8 (minor, L1 Step 2 "linearity of K_i" should be linearity of U_v): FIXED (inductive step written out, as in Lean fold_comm).
- F9 (minor, notation in (c): column datum w and bundle property E clash with places w and the host field E): FIXED (\mathsf w, \mathcal E).

Ledger now: (1) five kernel laws, (2) laws => (F1)-(U), (3) definitional identifications of the constructions, (4) step-0 Hecke/norm identities at true columns, (5) transport for (c). Remark cmp updated ((4) s^div unused in L1; (5) generality of L2).

Build after repair: build_section.py --name P7_S6_b: OK, 12 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt; 39 undefined references, all to other chunks (P2, P3, P4, P6, P14 labels).

## CLOSURE (closing editor, Ledger pass, 2026-11-30)

The Ledger remark res:P7.S6.R12.Ledger had five items. Items (3), (4), (5) are resolved; items (1) and (2) (together:
the proof of L3 (iv), the stability package (F1), (F2), (F3), (C), (U) at the true-column chains X(u,mu)) remain open
and are now the only content of the rewritten Ledger remark.

| item | kind | action |
|---|---|---|
| (1) five kernel laws at true chains (`fivePointLaws_trueChains`, 1,961 decls; `MomTop.jetMoments`, 1,599) | (5) still open | kept, rewritten as part of the single open item L3 (iv); the classical input `Published.InducedSimpleLowestAlcove` is now cited (Jantzen, Part II, Ch. 5-6) and noted as PROVED in the formalization (`GlobalTheory.Alc.inducedSimpleLowestAlcove`); Appendix A request filed |
| (2) five laws => stability package (`sharpBound_stability_latticeColumnChain`, 324 decls) | (5) still open | kept, with the formal route (point models, coordinates, point kernels, transfer of laws) and a description of the mechanism of (U) read from `UKS.ukSharp` and `ExtInOfValIn.lean` |
| (3a) HC parameters and top places of D(I,l,Z) are those of B (used in L3 (iii)) | (3) routine/definitional | L3 (iii): one sentence + pointers `mem_tops`, `Base.mem_wts_tops`, `wtSigns_assemble_iff` |
| (3b) chain of X(u,mu) = chain of the chain input of I at (u,mu); host field E; prime T_u; stabilisers embed injectively (used in L3 (ii)) | (3) routine/definitional | L3 (ii) rewritten without the built datum of the Ledger: pointers `TrueLaws.dat_ch` (rfl), `StabOrder.stabUnit_of_chainIn` |
| (3c) positions, tau_w, seen marks of X(u,mu) equal those of X(u) (used in L3 (v)) | (3) routine/definitional | L3 (v): one sentence + pointer `TrueStep0.step0Tie_trueCols` (equalities by rfl there) |
| (4) step-zero Hecke and norm identities at true columns (`uop_mem`, `uop_eCls0`, `ulist_eCls0`, `nm_eCls0`) | (4) real argument | new lemma res:P7.S6.R12.L4 with proof (values at decorated points; relabelling along the class bijection; lifting of group elements; Hecke/norm operators read off decorations); L3 (v) cites it |
| (5) transport for (c) (`baseSigns_of_bPt`, `view_at_built`) | (1) written elsewhere | now res:P7.S6.R15.L8 (P7_S6_c.tex, closing pass); proof of (c) rewritten to apply it; hypotheses checked (column view gives jet condition and tw-equality; w_I satisfies the conditions; sign law is a hypothesis of L8's premise) |

Lean declarations read in this pass:
- PROOF-READ: `GlobalTheory.LvT.TrueStep0.step0Tie_trueCols`, `valAt_eCls0`, `rep_eCls0_symm`, `nm_eCls0`, `up_deco0`,
  `onesAt`, `uop_apply`, `uop_eCls0`, `uop_mem`, `ulist_mem`, `ulist_eCls0` (whole file
  TwistedChainInitialLatticeCompatibleTrueColumns.lean); `GlobalTheory.LvT.StartTie.nlam_map`, `valAt_eq`, `valAt_rep`,
  `exists_lift`, `dia_deco`, `up_match` (first 45 of 49 lines); `GlobalTheory.Mem.Col2.DiaStab.mem_Fi`, `tr_mem`;
  `GlobalTheory.Mem.Col2.TC.eCls0`; `GlobalTheory.LvT.Nm`, `Uop`, `tw`, `own`, `Ch`, `Step0Tie`, `StabUnit`, `UKSharp`,
  `FormsStable`, `WtBounds`; `GlobalTheory.LvT.StabOrder.stabUnit_of_chainIn`, `stabUnit_of_embed`;
  `GlobalTheory.LvT.Built.TrueLaws.dat`, `dat_ch`, `laws_true_fam` (top level); `GlobalTheory.T.fivePointLaws_trueChains`;
  `GlobalTheory.LvT.Built.TrueCols.trueColumns_chain_last_step_sharp_bound`;
  `GlobalTheory.LvT.Built.Assemble.sharpBound_stability_latticeColumnChain` (top level);
  `GlobalTheory.LvT.WtSign.wtSigns_assemble_iff`, `mem_tops`, `GlobalTheory.Mem.Base.mem_wts_tops`, `TwColumn.WtSigns`;
  `GlobalTheory.Fc.Sg.baseSigns_of_bPt`, `GlobalTheory.Fc.Cv.view_at_built`,
  `GlobalTheory.T.property_at_constructedPoints_of_trueColumnsView`;
  `GlobalTheory.LvT.UKS.ukSharp`, `ExtIn`, `extIn_of_valIn`, `ExtIn.uop`, `ExtIn.uops`, `ExtIn.drop`, `extIn_K`,
  `pow_smul_mem`, `isExt_smul`, `emb_mem_Fi` (file ExtInOfValIn.lean, used only for the Ledger description of (U));
  `GlobalTheory.LvT.valB_of_inc`; `GlobalTheory.LvT.formsStable_of_tgtEq`;
  `GlobalTheory.LvT.PtModel` (all fields), `PtModel.Coord`, `Coord.valB`, `Coord.Ok`, `KerPt`, `KerPt.TgtEq`,
  `DilLaw`, `UKLaw`, `IntBar`, `IntP`, `KerLaws`, `LocF`, `LocF.PP.IsUp`, `PtModel.Inc`, `PtModel.lamT`,
  `Formalism.MainNotions.product_first_zeroth_parts.wSh`; `GlobalTheory.LvT.Built.Dat`, `Split`, `Above`, `Dat.Sees`,
  `Dat.Ker`, `KerEq`, `KerDil`, `KerUK`, `KerBar`, `KerP`, `Real`, `Real.ValIs`, `KerIs` (file KerIsTerm.lean);
  `GlobalTheory.Alc.inducedSimpleLowestAlcove` (top level), `GlobalTheory.Published.InducedSimpleLowestAlcove`,
  `GlobalTheory.Published.IsGLSubmodule`, `Formalism.BasicNotions.nablaSq`,
  `GlobalTheory.T.weylModule_simple_closedLowestAlcove`.
- STATEMENT-READ: `GlobalTheory.Mem.Col2.ClsZero.stepZero_corresponding_representatives_same_deco`,
  `GlobalTheory.T.valueLattice_addSubgroup_smul_move_laws`, `GlobalTheory.T.levelPrime_pow_smul_mem_valueLattice_erase`;
  sizes (dominator counts) of `exists_levelPrimePointModel_realisation` (63), `exists_coordinates_valueLattices_eq_weylLattices`
  (59), `MomTop.jetMoments` (1,599), `fivePointLaws_trueChains` (1,961), `sharpBound_stability_latticeColumnChain` (324).

New lemma res:P7.S6.R12.L4 (Step-zero Hecke and norm operators at true columns): statement = `TrueStep0.uop_mem` (a)
(no condition on I; any laws, mu_0-law, completion, word, tuple, position, form) and `TrueStep0.uop_eCls0`,
`TrueStep0.nm_eCls0` (b) (hypothesis `I.Ok` = "I satisfies the conditions of a column input"; all functions phi on the
step-0 classes of C_u, not only forms). The twisting map at step 0 is `(I.cols l).e0Tw u a`, which is definitionally
phi |-> phi o (eCls0 l u a)^{-1} (the `show ... from rfl` step of `uop_eCls0`). Proof follows `uop_mem` (mem_Fi with the
free step-0 action, tr_mem), `valAt_eCls0` (exists_lift with the step-zero coincidences of level-type and chart-index
twist primes, single chart index), `uop_eCls0` (uop_apply, up_deco0, up_match) and `nm_eCls0` (dia_deco).

## DELEGATED TO THE FORMALIZATION (closing pass)

| declaration | read | why routine |
|---|---|---|
| `GlobalTheory.LvT.StartTie.valAt_eq` | PROOF-READ | uniqueness of the moving element under a free action; unfolding |
| `GlobalTheory.LvT.StartTie.valAt_rep` | PROOF-READ | special case g = 1 of valAt_eq |
| `GlobalTheory.Mem.Col2.DiaStab.mem_Fi` | PROOF-READ | invariance condition empty under a free action |
| `GlobalTheory.Mem.Col2.DiaStab.tr_mem` | PROOF-READ | span induction; transports carry evaluation vectors to evaluation vectors |
| `GlobalTheory.LvT.TrueStep0.uop_apply` | PROOF-READ | unfolding of the Hecke operator as a sum over the xi with f(xi) = 1 |
| `GlobalTheory.LvT.TrueStep0.up_deco0` | PROOF-READ | decoration of the up-point = up-modified decoration (level law; case split on validity) |
| `GlobalTheory.LvT.StartTie.dia_deco` | PROOF-READ | decoration of the dilated point (definition of the move) |
| `GlobalTheory.Mem.Col2.TC.eCls0` | PROOF-READ | definition of the step-zero class bijection |
| `GlobalTheory.Mem.Col2.ClsZero.stepZero_corresponding_representatives_same_deco` | STATEMENT-READ | already cited for the same fact in P7.S5.R19.L3 (argument described there) |
| `GlobalTheory.LvT.TrueStep0.uop_mem` | PROOF-READ | assembly of the two lines above |
| `GlobalTheory.LvT.StartTie.exists_lift` | PROOF-READ | explicit lift (same unitary component, conjugated local frames integral), as in P7.S5.R19.L3 |
| `GlobalTheory.LvT.TrueStep0.valAt_eCls0` | PROOF-READ | assembly: exists_lift + valAt_eq + equality of transports |
| `GlobalTheory.LvT.StartTie.up_match` | PROOF-READ | re-indexing of the sum over the local line by the identification of equal lattices and forms |
| `GlobalTheory.LvT.TrueStep0.uop_eCls0` | PROOF-READ | assembly of up_match and valAt_eCls0 |
| `GlobalTheory.LvT.TrueStep0.nm_eCls0` | PROOF-READ | sum over a of valAt_eCls0 at dilated points |
| `GlobalTheory.LvT.Built.TrueLaws.dat_ch` | PROOF-READ | rfl: chain of the built datum = X(u,mu) |
| `GlobalTheory.LvT.StabOrder.stabUnit_of_chainIn` | PROOF-READ | restriction of the matrix map to the stabiliser; injectivity is a condition of the chain input |
| `GlobalTheory.LvT.WtSign.mem_tops`, `GlobalTheory.Mem.Base.mem_wts_tops` | PROOF-READ | simp unfolding of the top places of the host |
| `GlobalTheory.LvT.WtSign.wtSigns_assemble_iff` | PROOF-READ | wtSigns_iff (reproduced in L3 (iii)) + identification of top places |
| `GlobalTheory.LvT.TrueStep0.step0Tie_trueCols` | PROOF-READ | the seen-mark and exponent equalities are rfl; the rest is L2 (a) + L4 |
| `GlobalTheory.Alc.inducedSimpleLowestAlcove` | PROOF-READ (top level) | cited only inside the open Ledger, as the formal proof of a classical theorem |

## EDITORS' ITEMS (closing pass)

- Disagreement 2 / review F1 (move (c) and L3 to Part XIV, or the definitions of column inputs before Part VII):
  DISMISSED here: an order change across Parts cannot be made inside this file; all cross-references resolve (label
  index), and rem:P7.S6.R12.cmp (1) records that (c), L3 (and now L4) belong logically to Part XIV.
- Disagreement 5 (Published.InducedSimpleLowestAlcove unassigned to Appendix A): APPLIED: the Ledger cites the
  classical theorem (Jantzen, Part II, Ch. 5-6) and the formal proof; Appendix A request filed in the closure report.
- "Results used that are not in the unit's deps" (P3.S4.R02, P3.S4.R12, P14.*): DISMISSED (blueprint-only).
- Disagreement 3 (twisted bound for every tuple, a != 0, equality): no action needed, already in the statement and
  rem:P7.S6.R12.cmp (2).
- Review F2 (L3 (iv) ledgered): NOT REPAIRED; remains the single open item (Ledger (1), (2)); see STILL OPEN.

## Build (closing pass)

`build_section.py ... --name P7_S6_b_close`: OK, 15 pages, 0 undefined control sequences, 0 multiply defined labels,
0 overfull boxes > 10pt; 57 undefined references, all to labels of other files present in label_index.tsv.

## CLOSURE (PASS 2)
(Second closing edit of `P7_S6_b.tex`. Build `P7_S6_b_close`: OK, `pages=19` (15 before), `0` undefined control sequences, `0` multiply defined labels, `0` overfull boxes > 10pt (max 5pt); all `\cref` targets are in the file or in `reviews/label_index.tsv` or in `P7_S5_f.tex` edited in this pass.)

### Ledger `res:P7.S6.R12.Ledger` (REMOVED: all items resolved by new lemmas `res:P7.S6.R12.L5`, `res:P7.S6.R12.L6`, `res:P7.S6.R12.L7`)
- Item (1), `GlobalTheory.T.fivePointLaws_trueChains` = `GlobalTheory.LvT.Built.TrueLaws.laws_true_fam` (1,961 declarations) and `GlobalTheory.MomTop.jetMoments` (1,599 declarations): kind (4) chain of intermediate statements written as `res:P7.S6.R12.L5` (4-link chain for `JetMoments`) and `res:P7.S6.R12.L6` (the built datum `dat`, `split`, `sees`, and the five kernel laws `KerEq`, `KerDil`, `KerUK`, `KerBar`, `KerP`).
  - PROOF-READ: `GlobalTheory.MomTop.jetMoments`, `GlobalTheory.MomN.exists_per`, `PeriodData.laws_and_chart`, `MomOne.GenusOne.thetaLaws_unit_period`, `MomN.transPrime_int`, `MomFin.moments_fin`, `MomOne.Translates.moments_of_translates`, `MomN.norm_le_one_iff_latInt`, `MomT.jetMoments_of_unitPeriod`, `GlobalTheory.LvT.Built.TrueLaws.{laws_true_fam, split, sees, kerEq, kerDil, kernelCondition_at_row_family, kerBar, kerP}`, `GlobalTheory.KerT.PStd.pTerm_std`, `GlobalTheory.BarStd.barStd`; definitions `MomT.MomentsAt`, `JetSumTable.{JetMoments, MomAt, AnaOk, OffDatum, RatIdx}`.
  - STATEMENT-READ (delegated intermediate sub-theorems of the `jetMoments` / `fivePointLaws` cones): `exists_goodReduction_algebraic_weierstrass_model`, `exists_multiplicativeChart_at_splitPrime` (265), `exists_normalised_multiplicativeChart`, `weakApproximation_unitaryLattices_splitPrime`, `cm_base_theta_tensor_power_translates_integral` (146), `discOneScale_ratio_ideal_ring_algebraic_unit`, `goodLift_eq_idempotent_lift`, `EigenGenerator.norm_generator_eq_one`, `ChainTheta.chTh_ok_of_colIn'`, `trueChainKernel_eq_pointKernel_at_representatives`, `moveStep_fam`, `KerT.UK.ukTerm_of_moveStep`, `localization_delAtr_eq_localization_nabAtr`, `Alc.inducedSimpleLowestAlcove` (top level read + Jantzen Part II Ch. 5--6). Uses `res:A.8.2`, `res:A.8.3`, `res:A.8.5`, `res:P6.S2.R08`~(iii), `res:P7.S5.R20.L7`, `res:P7.S5.R20.L10`.
- Item (2), `GlobalTheory.LvT.Built.Assemble.sharpBound_stability_latticeColumnChain` (324 declarations): kind (4) completely proved on the page as `res:P7.S6.R12.L7` (and `res:P7.S6.R12.L3`~(iv) now cites `L6` and `L7`).
  - PROOF-READ: `sharpBound_stability_latticeColumnChain`, `RealM.exists_real`, `ValLat.exists_coord`, `KerExt.exists_kerPt`, `DilPass.dilLaw_of_kerDil`, `UK.ukLaw_of_kerUK`, `BarPass.intBar_of_kerBar`, `IntPPass.intP_of_kerP`, `formsStable_of_tgtEq`, `levelChainUOperatorCommutation_of_pointPairLaw`, `UKS.ukSharp`, `UKS.extIn_K`, `UKS.ExtIn.drop`, `wtBounds_of_nonneg`; definitions `Built.Dat` (incl. `Sees, KerEq, KerDil, KerUK, KerBar, KerP, Real`), `PtModel`, `KerPt` (incl. `DilLaw, UKLaw, IntBar, IntP`).

### Statement verification (Strict Statement Rule)
Unfolded `GlobalTheory.IndefiniteRowSideFullHecke.JetSumTable.{JetMoments, MomAt, AnaOk}`, `GlobalTheory.LvT.Built.Dat` (`Sees, KerEq, KerDil, KerUK, KerBar, KerP`), `PtModel`, `KerPt`, `FormsStable`, `LevelChainUOperatorCommutation`, `UKSharp`; no Lean identifiers appear in printed theorem/lemma statements (`L5`, `L6`, `L7`); existing statements `L1`, `L2`, `L4`, `L3`, `R12` untouched; `L3`~(iv) and `rem:P7.S6.R12.cmp`~(4) updated, and `res:P7.S6.R12.Ledger` removed.

### DELEGATED TO THE FORMALIZATION (Pass 2 additions)
- `GlobalTheory.T.exists_goodReduction_algebraic_weierstrass_model`, `GlobalTheory.T.exists_multiplicativeChart_at_splitPrime`, `GlobalTheory.T.exists_normalised_multiplicativeChart` (STATEMENT-READ; good-reduction algebraic CM curve model and normalised multiplicative formal-group chart at split prime $q$, classical Serre--Tate / `res:A.8.2`--`res:A.8.3`).
- `GlobalTheory.T.weakApproximation_unitaryLattices_splitPrime` (STATEMENT-READ; weak approximation for unimodular Hermitian lattices at split prime $q$).
- `GlobalTheory.T.cm_base_theta_tensor_power_translates_integral`, `GlobalTheory.T.discOneScale_ratio_ideal_ring_algebraic_unit`, `GlobalTheory.T.goodLift_eq_idempotent_lift`, `GlobalTheory.EigenGenerator.norm_generator_eq_one` (STATEMENT-READ; transfer of $1$-variable chart integrality to $(L^0_N,L^0_{N'})$, $q$-adic unit scaling ratios, good-lift idempotence, and eigen-generator norm $1$ away from small primes).
- `GlobalTheory.MomN.norm_le_one_iff_latInt` (PROOF-READ, `NormLeOneIffLatInt` lines 168-221; Mahler measure norm $\le 1$ equivalent to $q$-integrality of lattice derivatives).
- `GlobalTheory.ChainTheta.chTh_ok_of_colIn'`, `GlobalTheory.T.trueChainKernel_eq_pointKernel_at_representatives`, `GlobalTheory.LvT.Built.TrueLaws.moveStep_fam`, `GlobalTheory.KerT.UK.ukTerm_of_moveStep`, `GlobalTheory.KerT.localization_delAtr_eq_localization_nabAtr` (STATEMENT-READ; local bookkeeping connecting column-input chain data to the coefficient kernel evaluation identities and lowest-alcove Weyl equality).
- `GlobalTheory.T.exists_levelPrimePointModel_realisation`, `GlobalTheory.T.exists_coordinates_valueLattices_eq_weylLattices` (PROOF-READ, `RealM.exists_real` and `ValLat.exists_coord`; explicit constructions of the local pointed-lattice group model `PtModel` and its Weyl value lattices `valB`).
- `GlobalTheory.T.dilateLaw_pointKernel_of_coefficientKernel`, `heckeLaw_pointKernel_of_coefficientKernel`, `conjugatePrimeBound_pointKernel_of_coefficientKernel`, `GlobalTheory.LvT.Built.IntPPass.intP_of_kerP` (PROOF-READ, `dilLaw_of_kerDil`, `ukLaw_of_kerUK`, `intBar_of_kerBar`, `intP_of_kerP`; transport of the coefficient-kernel laws along group actions and central torsion scalars to `KerPt`).
- `GlobalTheory.LvT.formsStable_of_tgtEq`, `GlobalTheory.LvT.wtBounds_of_nonneg` (PROOF-READ; equivariance and index bounds on Weyl weights).


## PASS 2 REFEREE

- Audited `res:P7.S6.R12.L5`, `L6`, `L7`, `L3`~(iv), and `rem:P7.S6.R12.cmp`~(4) against `GlobalTheory.MomTop.jetMoments`, `JetSumTable.{JetMoments, AnaOk, MomAt}`, `GlobalTheory.T.fivePointLaws_trueChains`, `Built.Dat.{Sees, KerEq, KerDil, KerUK, KerBar, KerP}`, `TrueLaws.{laws_true_fam, kerP}`, `GlobalTheory.LvT.Built.Assemble.sharpBound_stability_latticeColumnChain`, `FormsStable`, and `WtSign.wtSigns_iff`, and verified all 53 `\LeanRef` pointers in `L5`--`L7`.
- Repair applied:
  1. `res:P7.S6.R12.L6`~(b) `(KerP)`: clarified "the $w$-local lattice of the decoration of $d'$" to "the $w$-local Weyl lattice of the decoration of $d'$".
- Build `P7_S6_b_g`: OK, `19` pages, `0` undefined control sequences, `0` multiply defined labels.

## PASS 2 REFEREE
(Independent Pass 2 referee check and repair. Report: `reviews/closure/P7_S6_b.referee2.md`.)
- **Statement audit**: All three Pass 2 added results (`res:P7.S6.R12.L5`--`L7`) verified `EXACT` against `GlobalTheory.MomTop.jetMoments`, `GlobalTheory.T.fivePointLaws_trueChains`, and `GlobalTheory.LvT.Built.Assemble.sharpBound_stability_latticeColumnChain`; no other numbered result was modified or added.
- **Lean declarations additionally checked**: `GlobalTheory.IndefiniteRowSideFullHecke.JetSumTable.{JetMoments, MomAt, AnaOk, OffDatum, suppBar, suppP, ptTab, InIntClosure, Induces}`, `GlobalTheory.MomT.MomentsAt`, `GlobalTheory.MomN.PeriodData.laws_and_chart`, `GlobalTheory.MomOne.GenusOne.thetaLaws_unit_period`, `GlobalTheory.MomOne.Mdl.{Ok, Chart, MChart}`, `GlobalTheory.MomOne.SplitChart.exists_mChart`, `GlobalTheory.T.{exists_goodReduction_algebraic_weierstrass_model, exists_multiplicativeChart_at_splitPrime, exists_normalised_multiplicativeChart, weakApproximation_unitaryLattices_splitPrime, cm_base_theta_tensor_power_translates_integral, trueChainKernel_eq_pointKernel_at_representatives, trueChainKernels_bound_levelPrimePlaces, trueChainKernels_bound_conjugatePrimePlaces, levelChainTransition_isExt_kernel_sum}`, `GlobalTheory.LvT.Built.Dat.{Sees, KerEq, KerDil, KerUK, KerBar, KerP}`, `GlobalTheory.LvT.Built.TrueLaws.{laws_true_fam, split, kerEq, kerDil, kernelCondition_at_row_family, moveStep_fam, kerBar, kerP}`, `GlobalTheory.KerT.{alcoveAt_of_ok, sub_add_le_spread}`, `GlobalTheory.LvT.PtModel.lamT`, `GlobalTheory.LvT.{wtBounds_of_nonneg, formsStable_of_tgtEq}`, `GlobalTheory.LvT.UKS.{ukSharp, ExtIn.drop}`, `Formalism.L2.Ker.IsDgen`, `Formalism.L2.Col.seenC`, and all 68 unique `\LeanRef` names in `P7_S6_b.tex` (all confirmed present).
- **Repairs made in `P7_S6_b.tex`**:
  - `res:P7.S6.R12.L5`: clarified `hostS ... ⊆ S` in "valid row selection $(\mathrm{sel},S,\mu,\mathrm{cst})$" and changed "over $W(\overline{\F}_q)$" to "over $\C_q$" in Link 1 (`exists_multiplicativeChart_at_splitPrime`).
  - `res:P7.S6.R12.L6` and `res:P7.S6.R12.L7`: removed forward references to `res:P7.S6.R12.L3` in the hypothesis preambles (using `res:P7.S6.R12.L4`, `res:P7.S6.R12.L1`, and `res:P3.S4.R01c`~(a) instead).
  - `res:P7.S6.R12.L7` Steps 3--4: fixed typo "matching $K_i$" -> "matching $k_i$", renamed the point kernel to $K^{\mathrm{pt}}_i(p,p')$ to avoid clashing with the step operator $K_i$, and replaced the truncated `\dots` formula in Step 4 with $p'\mapsto\sum_{c\in\mathrm{Cl}_i}\abs{\Gamma_{i,c}}^{-1}K^{\mathrm{pt}}_i(r_i(c),p')\bigl(\Phi(r_i(c))\bigr)$ (`levelChainTransition_isExt_kernel_sum`).
- **Post-repair build**: `build_section.py ... --name P7_S6_b_g` -> `OK`, `pages=19`, `0` undefined control sequences, `0` multiply defined labels, `0` overfull boxes > 10pt (max 5pt).

## EDITORIAL, 2 DEC 2026

Job ED7_a. Brief: build/scratch_appx/edit_for/P7_S6_b.md.

### Appendix A citations
- `res:A.8.18` (simplicity of the induced module in the closed lowest alcove): cited in the (KerBar)/(KerP) item of the proof of `res:P7.S6.R12.L6` in place of the Jantzen reference; T = T_u is the level prime, the weights satisfy lambda_a - lambda_b + (b - a) <= T, and the simplicity is used over a field of characteristic T.

### Requests (list B)
- P7_S6_c (pass 1 and pass 2), cite `res:P7.S6.R15.L8` instead of ledger item (5): already satisfied; the proof of `res:P7.S6.R12` (c) applies R15.L8 and the Ledger remark is gone.

No printed statement changed. Build `P7_S6_b_ed2`: 0 undefined control sequences, 0 multiply defined labels.
