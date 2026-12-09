# Evidence file: chunk P8_S3_c (unit P8.S3.R14)

Output: `E:/Riemann Hypothesis/paper/tex/sections/P8_S3_c.tex`. It holds an unnumbered setting paragraph, lemmas `res:P8.S3.R14.L1` to `res:P8.S3.R14.L7` (the split is REQUIRED by the note), the theorem `res:P8.S3.R14`, and one scope remark (not a Ledger remark).

## Unit P8.S3.R14: Local model at the places over g0g1 and elsewhere; lattice link

Tag: [Origin F | Mode prove | Evidence SR | Ready C | Split REQUIRED]. Written as origin F.

### Root check
- First root `Formalism.L2.SG.Pf.localModelAt_holds (D : D7) : Formalism.L2.SG.DataInst.LocalModelAt D` (PROOF-READ). It is the statement of the unit: for every Hida setting `S`, local data `δ, M` with `Agree`, and words `u, u'` with `Compat S u u'`, `PB.LocalModel (dOf S δ M u u')` holds. Clauses (i) to (iv) of the theorem are the four conjuncts of `PB.LocalModel`, namely `ClK`, `ClS`, `ClT` and `e_i = 0` (by `rfl`).
- `Formalism.FourierDecayAlt.PB.LocalModel` (def, read in full) and `Formalism.L2.SG.DataInst.LocalModelAt` (def, read in full) are carried by clauses (i) to (iv).
- `Formalism.FourierDecayAlt.PB.LatticeLink` (def, read in full) and `Formalism.FourierDecayAlt.P.GrowthPolynomialOperator.t_LatticeLink` (PROOF-READ) are carried by clause (v).
- **False root:** `Formalism.CohomologicalDescent.ShortWeightBounds.LatticeLink` (STATEMENT-READ) has the same short name but a different subject: Frobenius period change, `WLat`, `NInputs`, labelled crystalline data, with Part X type users (`GlobalTheory.ExpLink.latticeLink_of_blockFor`, and others). It is not stated in this unit. It should be removed from `lean_roots` and attached to its own unit.
- **Index miss:** the index marks `PB.LatticeLink` and `t_LatticeLink` as "outside-cone". But `t_LatticeLink` is passed explicitly in `Formalism.L2.SG.TheoremS.pbApplied` (PROOF-READ, line 47) to `t_PairBoundFromLocal`, which passes it as `hLL` to the MainRow hypothesis `hMR` (PROOF-READ). So it is on the path (rule W8).

### Disagreements between the sketch and Lean (Lean followed)
1. The sketch says that the systems are "scaled products of pull-back systems, top systems, or outside systems". In Lean the disjunction has more structure. A top system (with `un = false`) is allowed only at the step (i,s) = (r+1,1), and a pull system only off that step. The outside systems carry the step `s` and the flag `(i = r+1 ∧ s = 1)`. Clause (ii) states this.
2. The sketch says that the kernel "factors over a finite set of places". In Lean the finite set (and all the data) depends on the finite set `Y`. Inside the outside systems it depends on `(t,t')` as well. Nothing uniform is claimed (see the remark).
3. The sketch says "the lattices of the systems are the global period and lift lattices (LatticeLink)". In Lean the on-path clause `ClS` gives `sysOf.L = ⨅ (S p).L` (equality) and only `⨅ (S p).L' ≤ sysOf.L'` (inclusion). `PB.LatticeLink` is a separate statement, universally quantified over CM fields. It has 8 conjuncts, and 4 of them are implications whose hypothesis is `S6.TypedModel`. It does not mention the systems of `dOf`. Clause (v) states it, and the remark records that (TM) is not proved here.
4. Lists and tower points. `TB.Pt E = List (ℕ × E)`. The finite sets `Y` of `ClK` and `ClS` are sets of arbitrary lists (of a given level, for `ClS`), not only of tower points. `ClT` is likewise stated for lists of level r. The statement follows this ("lists").
5. Totality conventions replaced. `∏ᶠ` (which is 1 for infinite support) gives finite products by Lemma L3. `Ring.inverse` is applied only to units. `nSh` is `Classical.choose` of an existence statement: it is an arbitrary choice function and not the least shift. This is stated explicitly, and it is why goodness involves all three shifts. `Nat.card` is applied only to finite sets.

### Lean declarations read
PROOF-READ (body read; the text follows it):
- Assembly: `Formalism.L2.SG.Pf.localModelAt_holds`, `Formalism.L2.SG.DataCut.localModelAt_of_KS`, `.localModelAt_of`, `.LocalModelK/S/T`, `.LMAt`, `.ClK`, `.ClS`, `.ClT`, `.localModelT_holds`; `Formalism.L2.SG.Pf.localModelK_holds`, `.localModelS_holds`, `.localModelS_of_delta`, `.localModelS_of`.
- Data: `Formalism.L2.SG.DataInst.dOf`, `.KrOf`, `.Compat`, `.ptOfList`, `.signAux`, `.signPt`, `.phi`, `.blockWeightPhi`, `.nrm`, `.gNorm`, `.ThOf`, `.eOf`, `.dOf_Kr/e/r`; `Formalism.FourierDecayAlt.C.HidaSetting` (fields), `.HidaSetting.mkData`, `.HidaSetting.g`.
- Local kernels at a place of the point: `Formalism.MainNotions.S.LocalSplitGroups.{PlF, gpart, uP, qE, twist, nu, tMod, tau0, blkMod, nSh, blkTop, mapBlocks, modBlocks, modPt, locK, Dmin, zetaOf, kind, dfac, KtopP, KtopG, Kglob, Agree}`.
- Local model: `Formalism.MainNotions.S.Loc.{LocE, SplitG, Model, Model.R, Model.psiR, Model.OK, Model.HaarOK, Model.Mat, Model.Cok, Model.eCls, Model.lam, Model.Iso, Model.Cls, Model.nAut, Model.bbIntegrand, Model.BB, Model.Kk, Pt, Pt.mat, ptEntryL, sameBlock, uLow, uUp, simpleLow, simpleUp}`; `Formalism.MainNotions.S.Loc.LocAt`, `.SplitAt`; `Formalism.MainNotions.S.Point`.
- A5 and the systems: `Formalism.FourierDecayAlt.A5.{LocalDatum, Point, addBlock, cSize, InGLR, modK, mulR, Kp, pairTerm, Ns, N0, GramIdentity, KpGram, BaseKernelOne, IntFinite}`; `Formalism.FourierDecayAlt.J.{LocSys, sysOf, scaleSys, prodSys, phaseSys, pullSys, topSys, LaB, LapB, LadB, IntersectionOfLocal, LatticeOfLocal, PullLatticeTyped, PullLatticeTypedUnit, PullLiftTyped, PullLiftTypedUnit}`; `Formalism.FourierDecayAlt.PB.{Place, SameKernels, IsPull, IsTopSys, IsOut, LocalModel, LatticeLink, PullLatticeOrdinary}`; `Formalism.FourierDecayAlt.TB.{Pt, level, join, IsPt, Data, PSDOn}`; `Formalism.FourierDecayAlt.S6.{perLat, liftLat, twLat, idl, nuBlock, dd, zsub, locAt, IsFLattice, TwIsFLattice, TypedModel, PrimeToDifferent}`; `Formalism.FourierDecayAlt.I.orderR`; `Formalism.DoubleCosetMeasures.{lowW, upUniG, intSub, pt, IsInt, coker, eZ, lamLin, KR, sLow, sUp, isoSet}`.
- Lemma L1: `Formalism.MainNotions.LocalOrbitGerms.KKAll_proved`, `.Cls.kk_of_ct`, `.Cls.ct`, `.ctAll`, `.shear`, `.merge`, `.grp`, `.dec`, `.Dec.main` (lines 1021-1080 read: the factorisations `prodEquiv` for PL = PW·PV and PU = PUV·PN, the reversal `revEquiv`, and the additivity `sLow (A*X) = sLow A + sLow X`); `Formalism.MainNotions.LocalModelPeriodLattices.KK`, `.KKAll`, `.tr`; `Formalism.FourierDecayAlt.P.gram_kernel_identity`, `.A5x4.isoCount`, `.A5x4.Kp_eq_sum`, `.A5x4.BB_eq_sum` (first 20 lines), `.zero_kernel_all_ones`; `Formalism.MainNotions.LocalModelPeriodLattices.datum_of_OK` (assembly of the nine fields).
- Lemma L2: `Formalism.MainNotions.BridgeLemma.locGen_diff` (full body), `.isDiffGen_of_agree`, `.IsDiffGen`, `.LocGen`; `Formalism.L2.SG.Pf.LMK.delta_unit` (lines 100-136 read).
- Lemma L3: `Formalism.L2.SG.Pf.LocModel.good_place`, `.good_cofinite`, `.ptUnitAE_body`, `.PtUnitAEBody`; `Formalism.L2.SG.DataCut.badSet`, `.locK_eq_one`, `.dfac_eq_one`; `Formalism.L2.SG.Pf.LMK.{Gd, gd_finite, gd_place, gd_notBad, R_eq_O, hF_good, unitIn_mul, gd_elt, modBlocks_low, modPt_low}`; `PI.UnitaryGroupMassFormula.CntFormula.local_models_split_cofinite`, `.ModeLCofinite`.
- Lemma L4: `Formalism.L2.SG.Pf.LMK.{DeltaProd, deltaProd_holds, modK_delta, prod_maxPow, modK_inv_unit, modK_twist, modK_qE, modK_tMod, pf_E, norm_nat, modNorm_of, ModNorm, pf_blk, pf_uS, blkNr, blkN, blkN_sign, blkN_hpt, modK_pow, det_modPt, pf_det, head_prod}`; `Formalism.MainNotions.BridgeLemma.qE_eq`, `.oth`.
- Lemma L5: `Formalism.L2.SG.Pf.LMK.{lat_L_mem, lat_L'_mem, mem_pullL, mem_pullL', uU_inv, nuB_eq, negOnePow_mem, explicit_formula_bound_holds}`; `Formalism.MainNotions.BridgeLemma.laIsPeriod_of`, `.laIsPeriod_of_adm`, `.localCondition_iff`, `.tModInv`; `Formalism.MainNotions.LocalModelPeriodLattices.LaIsPeriod`, `.mem_perLat_iff`; `Formalism.MainNotions.S.LocalSplitGroups.La`, `.LaP`, `.gdd`.
- Lemmas L6 and L7: `Formalism.L2.SG.Pf.LMK.{signFlip_append, signPt_join, isPtL_append, ptOfList_some, ptOfList_of, ptOfList_none, sgn, ptOfList_join, ptOfList_join_none, blockProduct_append, blockProduct_shift, modBlocks_append, modPt_snoc, tMod_eq, blkTop_nonTop, isUnit_hF, uS, isUnit_uS, blkTop_join, uT, uT_val, locK_join, onesPt, hpt, hpt_of, etaW, etaW_of, scal, uU, uU_val, uT_eq, dph, dph_none, norm_dph, etaH, pullS, pullS_N, dfac_join, kglob_join, scal_join, blkN_pos, wt, krOf_join, krOf_head, X1, Qf, qf_gd, outS, sysP, etaH_sum, etaH_glr, isPull_pullS, uS_good, isOut_outS, all_of_sysP, krOf_none, krOf_zero_none, krOf_head_none, wt_none, wt_some, prod_P_Q, clS_pull, nSh_unit, tauZero_of_not_split, exists_shift, thetaT, topS, topS_L, top_same, isTopSys_topS, outT, sysT, isOut_outT, phi_join, kind_top, dfac_top, locK_top, topS_N, krOf_top, B_eq, clS_top}`; `Formalism.L2.SG.DataCut.kind_ptOfList_join`.
- Theorem (i): `Formalism.L2.SG.Pf.LocModel.{plF_nonempty, placeOf, ePt, kp_ePt, mpt, etaL, dL, dT, clT, aL, locK_eq_kp, topTerm_eq_localTerm, clK_core}`.
- Theorem (v): `Formalism.FourierDecayAlt.P.GrowthPolynomialOperator.t_LatticeLink`, `.t_PullLatticeOrdinary`; `Formalism.FourierDecayAlt.P.intersection_of_local`, `.lattice_of_local`, `.twistedIsRealOrderLattice`, `.pull_lattice_typed`, `.pull_lattice_typed_unit`, `.pull_lift_typed`.
- Users: `Formalism.L2.SG.TheoremS.pbApplied`, `Formalism.FourierDecayAlt.P.GrowthPolynomialOperator.t_PairBoundFromLocal` (to confirm that the clauses are used).

STATEMENT-READ (statement only, or statement and a glance at the size):
`Formalism.MainNotions.LocalOrbitGerms.{Cls.finite_S, Cls.BB_eq, Cls.transferPt, OrbitParametrisationsAgree, UnipotentProductMeasureInvariant, TriangularShearMeasurePreserving, InvariantUnipotentMeasuresExist}`, `Formalism.FourierDecayAlt.P.integral_points_finite`, `Formalism.FourierDecayAlt.A5.IsoCount`, `Formalism.L2.SG.Pf.LocModel.LM.{differentUnit_almost_all, DeltaUnitCof, iotaIntegral_almost_all}`, `Formalism.L2.SG.Pf.dualLoc_holds`, `Formalism.MainNotions.BridgeLemma.{mem_iff_forall_atP, loc_iff, locP_iff}`, `PI.SupportDatumW.{dmin_last_one, dmin_last_big}`, `Formalism.FourierDecayAlt.P.{localTwistedLattice, localAwayFromLevel, pull_lift_typed_unit}`, `UpperTheory.Prune.fundamentalExactSequence_continuity_all_theories`, `Formalism.MainNotions.JointEigenvalueBoundsFromAnyDatum.{adm6, adm7}`, `Formalism.L2.SG.NGCut.LeadingMinorIntegrality.discr_sq`, `Formalism.FourierDecayAlt.P.OrbitalIntegralReduction.modK_unitR`, `Formalism.FourierDecayAlt.P.A5x5.modK_mul'`, `Formalism.CohomologicalDescent.ShortWeightBounds.LatticeLink` (false root).

Census entry `audit_C10#C10-R29` read (STATEMENT-READ, length estimate 10 to 15 pp).

### STATEMENT PASS (Ready C)
Every bundled predicate has been unfolded to notions that are defined in the setting paragraph or earlier in the paper. No Lean identifier is left in the printed statement.

| Lean | meaning in the text |
|---|---|
| `LocalModelAt D` | the theorem's hypotheses (any point, local model data, compatible Hida setting, words) and clauses (i) to (iv) |
| `PlF D` | the set 𝒫 of finite places of F = E⁺ |
| `D.s.atP p` (`Loc.LocAt`) | the local datum at 𝔭: F_𝔭, E_𝔭, ι_𝔭, c_𝔭, 𝒪_𝔭, ψ^E_𝔭 (standard character via the trace to Q_p), split structure (e_𝔭, uniformiser = residue characteristic, `SplitAt.q_eq`) exactly above g₀, g₁ (P3.S4.R01e (X3), `D.s_split`) |
| `Loc.Model`, `LocE`, `SplitG`, `OK`, `Agree δ M p` | "local model data": δ_𝔭 ≠ 0; conjugation and 𝒪 equal to the datum's; ψ⁰ = ψ^E(−·/δ_𝔭) with 𝒪 self-dual, continuous, conjugation invariant; the unramifiedness condition; split iff the datum, with the same e and q; ψ_F trivial on 𝒪_F and not on q⁻¹𝒪_F with ψ⁰ = ψ_F(y₁+y₂); a Haar measure with μ(R) = 1 (F_𝔭 local of characteristic 0, Borel) |
| `Model.R`, `Model.psiR` | R_𝔭 and ψ_𝔭 (the split case: congruent coordinates modulo g_𝔭; ψ_F((y₁−y₂)/g_𝔭)) |
| `A5.modK`, `Model.modK` | the index ratio, i.e. the module, written \|y\|_𝔭 |
| `Model.BB`, `Model.Kk`, `Cls`, `nIso`, `nAut` | BB_𝔭(h,C) and the model kernel 𝒦_𝔭 |
| `A5.Kp`, `A5.Ns`, `A5.cSize`, `A5.Point`, `A5.InGLR` | Kp, Ns, cs, local block points, h ∈ GL(R) |
| `PB.Place`, `A5.LocalDatum` | place datum (K, R, ψ, σ) with the local axioms |
| `TB.Pt`, `TB.level`, `TB.join`, `TB.IsPt` | lists, level, ⊔, tower points |
| `ptOfList`, `signPt` | the signed point ξ^± (sign ς_γ = (−1)^{r_S+1−γ} on the block ending at γ) |
| `tMod`, `blkMod`, `blkTop`, `tau0`, `nSh`, `twist`, `qE`, `uP` | τ_𝔭(κ,s,z), c_𝔭(β,s,z), τ^top_𝔭, sh, θ_{𝔭,s}, g_𝔭, λ_𝔭 = δ_𝔭 g_𝔭/g |
| `modPt`, `locK`, `dfac`, `kind`, `Dmin`, `KtopP`, `KtopG`, `Kglob` | reduction w_𝔭, local factor 𝒦_𝔭(w,w'), phase ϑ_𝔭, kind kd (ratio of leading minors), and the products defining Kr |
| `phi`, `nrm`, `blkN`, `nu` | φ_i, nr_κ, nr, κ(β,γ) = 2(r_S+1) − β − γ |
| `KrOf`, `dOf`, `mkData`, `ThOf`, `eOf` | the kernel Kr_i and the tower datum 𝒟 (Th = 0, e = 0) |
| `C.HidaSetting`, `Compat` | Hida setting 𝓗; only f, rk = G.r, k = G.k, g1, g2, T, T' are used; compatibility |
| `J.LaB`, `J.LapB`, `S6.perLat`, `S6.liftLat`, `S6.twLat`, `S6.idl`, `S6.dd`, `S6.nuBlock` | La(β,s) = Λ^per_{g,κ,s}, Lap(β,s) = Λ^lift_{g,κ,s}; 𝔡 the different of E; κ = 2rk+3−2β−s |
| `J.LocSys`, `J.sysOf`, `J.scaleSys`, `J.prodSys`, `J.phaseSys`, `J.pullSys`, `J.topSys` | local systems, the system of 𝒟 at (i,s), the α-scaled product, pull and top systems (with phase) |
| `PB.SameKernels`, `PB.IsPull`, `PB.IsTopSys`, `PB.IsOut` | "agree on Y", pull system of step s on Y (with integral heads), top system on Y (with integral heads; for every admissible Θ), outside system on Y for (s, top) |
| `PB.LatticeLink` (8 conjuncts) | clause (v)(a) to (h); `S6.IsFLattice` = 𝒪_{F'}-lattice; `S6.locAt` = Λ_{𝔭'}; `I.orderR o g` = Iw_{R₀}(c); `S6.TypedModel` = (TM); `S6.PrimeToDifferent` = c𝒪 + 𝔡' = 𝒪 |

The Hida setting: no unit of the results files defines `Formalism.FourierDecayAlt.C.HidaSetting`. P3.S4.R21a and P14.S4 use other structures with the same short name. The text describes 𝓗 only through the seven numbers that enter. The editors should attach the defining unit.

### Results used that are not in the unit's deps
- P8.S3.R05 (tower data, tower points) and P8.S3.R11 (the coset kernel Kp, Ns, cs, the local axioms of a place datum, local systems). The text recalls these definitions in the setting paragraph because the chunks are compiled independently. The recollection must be reconciled with the final notation of R05 and R11. Both units precede R14 in file order.
- P3.S4.R01e (X3), for the local data at the finite places of E⁺.
- Classical facts, cited by name in the text: the transitivity of the different and the tower formula for discriminants; Dedekind's discriminant theorem (Neukirch, ANT, Ch. III §2); the product formula (Neukirch Ch. III §1); the compatibility of the different with completion (Serre, Local Fields III §4); the module of an automorphism of a locally compact group (Weil, BNT I §2).

### Routes different from the Lean (equivalent)
- **L2 (local differents).** The text uses local duality: the dual of 𝒪_𝔭 for the standard character is the local inverse different, which is the completion of 𝔡⁻¹. The Lean (`locGen_diff`) argues globally: it uses strong approximation (`adm6`) and the triviality on E of the product of the local characters (`adm7`) to build an element z₀ ∈ 𝔡⁻¹ with ι_𝔭(z₀) ∈ δ_𝔭⁻¹𝒪^×. It obtains v(δ) = v(𝔡_F) separately (`delta_unit`). The text mentions the formal route.
- **L3(a).** "δ_𝔭 is a unit for almost all 𝔭" is derived from L2. The Lean proves it separately (`differentUnit_almost_all`, statement read).
- **Theorem (i).** The set Π is {𝔭₀} together with the places that are not X-good. The Lean uses the union of the sets `ptUnitAE_body` (places where the reduction is not in GL(R), or the place is split, or ψ is non-trivial on R). L3(b) shows that X-good places lie outside the Lean sets, so the argument is the same.

### Notation introduced locally (proposed to the editors, W6)
𝒫, F_𝔭, E_𝔭, ι_𝔭, 𝒪_𝔭, ψ^E_𝔭, e_𝔭, g_𝔭, ψ⁰_𝔭, ψ_{F,𝔭}, R_𝔭, ψ_𝔭, |·|_𝔭, local block points, Z(h), C(Z), Iso, Cl, BB_𝔭, 𝓘_{h,C}, 𝒦_𝔭, W_h, U, Kp, Ns, cs, lists, tower points, ξ^±, ς_γ, κ(β,γ), nr_κ, nr, φ_i, kd, λ_𝔭, θ_{𝔭,s}, τ^top_𝔭, τ_𝔭, c_𝔭, sh, ϑ_𝔭, Kr_i, 𝓗 (with f_𝓗, rk_𝓗, k_𝓗, g_{1,𝓗}, g_{2,𝓗}, T_𝓗, T'_𝓗), 𝒟, La, Lap, Λ^per, Λ^lift, local systems 𝖲 = (𝖭, 𝖳𝗁, 𝖡, 𝖫, 𝖫'), 𝔓_𝔭, η_𝔭, η^{(i₀)}_𝔭, ĥ, ω_𝔭, 𝖯^{(i,s)}_𝔭, 𝖳_𝔭, Θ_𝔭, α_{i,s}, (TM), Iw_{R₀}(c), disc_E. The fixed letters of C.1 (x, a, b, m, n, q, d, o, r, j, t) are not reused. The Lean's x, t, a, q, d, o, ν, ω are renamed.

### DELEGATED TO THE FORMALIZATION
The text contains 78 inline pointers (77 distinct declarations). Two classes are listed separately.

(A) Pointers of kind (c): routine verifications delegated. There are 34.
1. `Formalism.MainNotions.LocalModelPeriodLattices.datum_of_OK`: STATEMENT-READ plus assembly read. The standard local axioms of a local field and its order.
2. `Formalism.FourierDecayAlt.P.zero_kernel_all_ones`: PROOF-READ. Only the trivial coset pair contributes.
3. `Formalism.MainNotions.LocalOrbitGerms.Cls.finite_S`: STATEMENT-READ. Finiteness of the classes of fixed determinant.
4. `Formalism.MainNotions.LocalOrbitGerms.shear`: PROOF-READ (top level). Triangular shears preserve the product Haar measure.
5. `Formalism.MainNotions.LocalOrbitGerms.Cls.BB_eq`: STATEMENT-READ. Identifies two notations for the same integral.
6. `Formalism.FourierDecayAlt.P.integral_points_finite`: STATEMENT-READ. A compact support meets finitely many cosets.
7. `Formalism.FourierDecayAlt.P.A5x4.Kp_eq_sum`: PROOF-READ. Rewrites a finite-support sum as a finite sum.
8. `PI.UnitaryGroupMassFormula.CntFormula.local_models_split_cofinite`: PROOF-READ. Finitely many places lie above g₀ and g₁.
9. `Formalism.L2.SG.Pf.LocModel.LM.iotaIntegral_almost_all`: STATEMENT-READ. A non-zero element is a unit at almost all places.
10. `Formalism.L2.SG.Pf.LocModel.good_cofinite`: PROOF-READ. A finite intersection of cofinite sets is cofinite.
11. `Formalism.L2.SG.DataCut.dfac_eq_one`: PROOF-READ. The phase is 1 at non-split places.
12. `Formalism.L2.SG.Pf.LMK.modPt_low`: PROOF-READ. Products of units are units.
13. `Formalism.MainNotions.BridgeLemma.mem_iff_forall_atP`: STATEMENT-READ. Local-global membership in a fractional ideal.
14. `Formalism.L2.SG.Pf.LMK.nuB_eq`: PROOF-READ. An integer identity.
15. `Formalism.L2.SG.Pf.LMK.blkTop_join`: PROOF-READ. The entry of the new block.
16. `Formalism.L2.SG.Pf.LMK.ptOfList_join`: PROOF-READ. The sign of the appended block.
17. `PI.SupportDatumW.dmin_last_big`: STATEMENT-READ. A leading minor of a block anti-diagonal matrix vanishes.
18. `Formalism.L2.SG.Pf.LMK.dfac_join`: PROOF-READ. Identifies the phase of a join.
19. `Formalism.L2.SG.Pf.LMK.phi_join`: PROOF-READ. Bookkeeping of the weight exponents.
20. `Formalism.L2.SG.DataCut.kind_ptOfList_join`: PROOF-READ. A determinant of a block anti-diagonal matrix.
21. `Formalism.L2.SG.Pf.LMK.topS_N`: PROOF-READ. Unfolding of the top system.
22. `Formalism.L2.SG.Pf.LMK.etaH_glr`: PROOF-READ. Integral heads at good places.
23. `Formalism.L2.SG.Pf.LocModel.locK_eq_kp`: PROOF-READ. Unfolding plus L1.
24. `Formalism.L2.SG.Pf.LocModel.topTerm_eq_localTerm`: PROOF-READ. Unfolding plus L1.
25. `Formalism.L2.SG.Pf.LMK.isPull_pullS`: PROOF-READ. Unfolding of `IsPull`.
26. `Formalism.L2.SG.Pf.LMK.norm_dph`: PROOF-READ. |ψ| = 1.
27. `Formalism.L2.SG.Pf.LMK.all_of_sysP`: PROOF-READ. Bookkeeping of the intersections.
28. `Formalism.FourierDecayAlt.P.lattice_of_local`: PROOF-READ. Follows from (v)(a).
29. `Formalism.FourierDecayAlt.P.twistedIsRealOrderLattice`: PROOF-READ. Direct verification.
30. `Formalism.FourierDecayAlt.P.pull_lattice_typed`: PROOF-READ. Unfolding of (TM).
31. `Formalism.FourierDecayAlt.P.pull_lattice_typed_unit`: PROOF-READ. A unit preserves R.
32. `Formalism.FourierDecayAlt.P.pull_lift_typed_unit`: STATEMENT-READ (7 lines). The same unit argument.
33. `Formalism.FourierDecayAlt.P.localTwistedLattice`: STATEMENT-READ. Localisation commutes with the twisted condition.
34. `Formalism.FourierDecayAlt.P.localAwayFromLevel`: STATEMENT-READ. Localisation away from c.

(B) Pointers that cross-reference the formal proof of a step whose argument is written out in the text. They delegate nothing. There are 43: `transferPt`, `grp`, `dec`, `A5x4.BB_eq_sum`, `A5x4.isoCount`, `gram_kernel_identity`, `fundamentalExactSequence_continuity_all_theories`, `explicit_formula_bound_holds`, `locGen_diff`, `delta_unit`, `differentUnit_almost_all`, `good_place`, `locK_eq_one`, `modK_delta`, `deltaProd_holds`, `modK_tMod`, `modNorm_of`, `pf_det`, `head_prod`, `loc_iff`, `locP_iff`, `lat_L_mem`, `lat_L'_mem`, `locK_join`, `pullS_N`, `kglob_join`, `krOf_join`, `krOf_head`, `B_eq`, `localModelT_holds`, `locK_top`, `krOf_top`, `exists_shift`, `top_same`, `isTopSys_topS`, `clK_core`, `isOut_outS`, `clS_pull`, `isOut_outT`, `clS_top`, `intersection_of_local`, `pull_lift_typed`, `t_PullLatticeOrdinary`. All are PROOF-READ, except `fundamentalExactSequence_continuity_all_theories`, `explicit_formula_bound_holds`, `differentUnit_almost_all`, `loc_iff` and `locP_iff`, which are STATEMENT-READ; the text gives its own argument for each of these five.

### Ledger entries
None. No real argument is left unexplained.

The main residual reliance is in L1, Step 2. The text states the change-of-variables identity, and the mechanism of `Dec.main` was read (block factorisation, reversal inside blocks, additivity of the next-to-diagonal sums). The measure-theoretic sublemmas `Grp.*` and `prodEquiv` were read at the level of statements; they are routine (triangular maps of Jacobian 1).

## Build
`python build_section.py .../P8_S3_c.tex --name P8_S3_c`: OK, **pages = 15**, 0 undefined control sequences, 0 multiply defined labels. There are 11 undefined references, all to results of other sections or chunks, as expected. There are 14 overfull boxes, the largest 51pt.

## REVIEW RESPONSES

Referee report: `E:/Riemann Hypothesis/paper/tex/reviews/P8_S3_c.review.md`. The writer's draft is kept in `E:/Riemann Hypothesis/paper/tex/build/scratch_P8_S3_c_referee/`. After the repair, parts of the sections above (notation table, delegated list, build) describe the draft. The lines below supersede them.

- **F1 (notation duplicating R11/R05).** Fixed. The text was rewritten in the notation of R11.D1, D2, D4, D5. The setting paragraph now cites those definitions instead of recalling them: local data (𝒦,𝒪,𝐞), points, w_h, integral-unit, N^-_h, N^+, Cos(h), Z_q, φ(q), Iso, 𝒢, 𝒢_s, 𝔠, local systems (𝒩,ℋ,ℬ,ℒ,ℒ'), places v, Pull, Top, pull-back/top/outside systems, (LM1) to (LM4), tower points, lev, *, 𝗋, 𝖪_i, 𝖳_{i,s}, e_i, 𝖫, 𝖫', sys_D. The lists with s ≥ 1 and z ≠ 0 are now called "non-degenerate tower points". Clauses (i) to (iv) are now (i): "𝒟 satisfies the local model (R11.D5)", written out as (LM1) to (LM4); the lattice link is clause (ii). Each statement and proof I changed was re-checked against `PB.LocalModel`, `IsPull`, `IsTopSys`, `IsOut`, `SameKernels`, `pullSys`, `topSys`, `PB.Place`, `A5.LocalDatum` and the proofs listed in the review.
- **F2 (undefined "Hida setting").** Fixed. The theorem is now stated for every tower datum "built from (δ,M,u,u')", defined in the setting by: 𝗋 = r_S; 𝖪_i = Kr_i; 𝖳 = 0; e = 0; 𝖫_{b,s} = Λ^per_{2r_S+3−2b−s,s} and 𝖫'_{b,s} = Λ^lift_{2r_S+3−2b−s,s}; other components arbitrary. Remark `res:P8.S3.R14.Rk1`(4) explains that the formal tower datum `dOf S δ M u u'` with `Compat` is of this form. This holds because `mkData` has `r := S.G.r`, `La b s := LaB S.g S.G.r b s`, `Lap` likewise, `Kr := KrOf …`, `Th := ThOf = 0` and `e := eOf = 0`, and the proofs use only `hr : S.G.r = rS` and `hg : S.g = gS` (PROOF-READ: `clS_pull`, `clS_top`, `lat_L_mem`, `lat_L'_mem`, `localModelT_holds`).
- **F3 (ψ and other letter clashes).** Fixed. The characters are now 𝐞^E_𝔭, 𝐞^0_𝔭, 𝐞_{F,𝔭}, 𝐞_𝔭; the split isomorphism is sp_𝔭; the set of places is 𝒱; the model kernel is 𝒢^mod_𝔭 and the local factor 𝒬_𝔭; the systems are 𝒮^{pull,(i,s)}_𝔭, 𝒮^top_𝔭, 𝒮^out and 𝒮^{out,top}. The weights are now wg_i (formerly φ_i, which clashed with R11's phase φ(q)) and wt_{i,s} (formerly α_{i,s}). The kernels keep the name Kr_i, as other chunks (P8_S4_f) cite them by that name.
- **F4 (cross-reference pointers in running text).** Fixed. All 43 class-(B) pointers were removed from the running text and added to the `\Lean` lines, marked "steps:" or "formal route:". The running text now has 31 inline pointers, all from the writer's class (A), which I re-checked with `sig`. Two class-(A) pointers were dropped because their step is now cited instead: `zero_kernel_all_ones` (L3(c) now cites R11.L1(d)) and `A5x4.Kp_eq_sum` (finiteness now cites R11.L1(a)).
- **F5 (unramifiedness of E/F without reference).** Fixed. The setting cites `res:P2.S1.R08`(iv), |disc_E| = disc_F², and derives 𝔡_{E/F} = 𝒪_E and 𝔡 = 𝔡_F 𝒪_E from the tower formula for discriminants and the transitivity of the different (Neukirch III §2). The Lean counterpart is `Formalism.L2.SG.NGCut.LeadingMinorIntegrality.discr_sq`, from the host (STATEMENT-READ).
- **F6 (pointer wording in L3(a)).** Fixed: "integral at almost all places, and applying this to z and z⁻¹ shows that it is a unit at almost all places", which matches `IotaIntCof` (STATEMENT-READ).
- **F7 ((v)(d) to (h) for non-place data).** Fixed. Clause (ii) defines ℒ(R,σ,ω) = {z : ωσ(z) ∈ R} and ℒ'(R,σ,ω) = ℒ(R,σ,ω⁻¹) for any commutative ring, subring and ring map, and notes that these are the ℒ, ℒ' of Pull(v,s,ω,η,Θ) and of its phase twists at a place. (d) to (h) are stated for them. In (h) the zero prime ideal is allowed (`PB.PullLatticeOrdinary` has `P.IsPrime`). (TM) notes that K has characteristic 0.
- **F8 (η^{(i₀)} defined only on level i₀).** Fixed: ĥ = ((1,1),…,(1,1)) for every tower point that is not non-degenerate of level i₀. This matches `hpt m h = (ptOfList m h).getD (onesPt m)` (PROOF-READ).
- **F9 (level bound in L3(c)).** Fixed: "of the same level ≤ r_S+1"; the reduction is now defined for non-degenerate tower points of level ≤ r_S+1.
- **F10 (char-0 axiom of a place).** Fixed: L1's proof opens with "Non-zero integers are units of E_𝔭 because F_𝔭 has characteristic 0" (`placeOf`, field `char0`, PROOF-READ). The split-case self-duality computation is written in one sentence.
- **F11 (omitted model axioms).** Fixed: a parenthesis in the definition of local model data notes that the formal local model also requires E_𝔭 reduced and the conjugation fixing exactly F_𝔭. These concern only the datum and hold for it: E_𝔭 ≅ E ⊗_F F_𝔭 is étale, and the conjugation is the base change of complex conjugation. Freeness of rank 2 and the module topology are now listed among the properties of the datum.
- **F12 (density).** Fixed: the recollections of R05/R11 are replaced by one paragraph of citations, and L3(c) cites R11.L1(d) instead of re-deriving it.
- **Build of the repaired file** (`--name P8_S3_c`): OK, 15 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes above 10pt (one of 5pt). The 23 undefined references all point to other chunks or sections: R11.D1, D2, D4, D5, R11.L1, R11, R05.D1, P2.S1.R08, P2.S4.R01b, P3.S4.R01e and P3.S4.R02.
- **For the editors:** the false root `Formalism.CohomologicalDescent.ShortWeightBounds.LatticeLink` should still be removed from the unit's `lean_roots`. Chunks P8_S3_a (R05) and P8_S3_b (R11) differ between themselves in the notation of tower data (𝒦_i, ℒ_{b,s}, ⋆ against 𝖪_i, 𝖫_{i,s}, *). This chunk follows R11.
