# Evidence for P6_S4_b (unit P6.S4.R05)

Writer: chunk P6_S4_b. Lean read with `rhq.py sig/src/file` and `rhx.py find/deps/users/kids`. Labels: PR = PROOF-READ
(Lean proof body read, text follows it), SR = STATEMENT-READ, INF = INFERRED. Scratch: `paper/tex/build/scratch_P6_S4_b_writer/`
(only text-editing scripts).

## Unit P6.S4.R05 (Theorem: the definite theta lift is non-zero and injective on string eigensystems)

### Root check
- First root `GlobalTheory.T.liftInj_and_nonVan_typeNZ_of_given` (PR): one-line wrapper of
  `GlobalTheory.Core.Rk.LiftOnto.liftInj_nonVan_typeNZ_of_hypotheses_alt` (PR, 26 lines). Statement: CuspRapidDecay ->
  DoublingMethodLocalZetaIntegrals -> UnramifiedDoublingGL -> HeckeLPartialContinuation -> HoweUnram -> for all D, G, Pl0,
  T, A : FamIn, Ks, R : RealDat, F : Face, Given R F -> R.FullP -> LiftInj R and (for all i t, NonVan R i t and TypeNZ R i t).
  This is the unit's statement (parts (i)-(iii) of the printed theorem). OK.
- Second root `GlobalTheory.T.liftInj_and_properties_of_rallis_of_nonVan` (PR): wrapper of
  `GlobalTheory.DownLift.liftRows_injective_and_typeProperties_of_nonvanishing` (PR). Printed as "Second form", part (iv)
  saturation plus the cited lemma items.
- Third root `GlobalTheory.DownLift.AtReal.lift_splits_locally` (PR): CuspRapidDecay -> HoweUnram ->
  GeometricGaloisRepCompatibility -> for every `NJoin.RealAt` X, TypeNZ X.R j t. Proof: RallisConv from
  `RawLift.Assembled.rallisConv_of_siegelWeil` (hX.sw), NonVan from `T.nonGalois_downLift_nonvanishing` (PR; it is itself
  the first root again, via `DownLift.nonvanishing_of_down_lift`), then the second form. Printed as one sentence at the end
  of the proof (special case of (ii): RealAt carries `given : Given R F` and `full : R.FullP`, read SR).
- Fourth root `GlobalTheory.T.liftInj_nonVan_typeNZ_of_hypotheses_alt`: NO SUCH DECLARATION in the index; the existing
  declaration is `GlobalTheory.Core.Rk.LiftOnto.liftInj_nonVan_typeNZ_of_hypotheses_alt` (which is also listed among the
  roots of P6.S4.R04; P4.S3.R14 note: "critic 1: the root ... belongs to P6.S4.R05"). Used here as the main proof.

### Disagreements sketch vs Lean
1. Sketch "full periods" = `R.FullP`, which in Lean is NOT about periods: `FullP := forall i t, IsWeilFull psi (Vc D i) (Wc D i) chi1 chi2 (R.omegaP i t)`,
   i.e. each Weil representation of the downward pairs is a Weil datum, spherical at inert places, and of standard real form
   (`IsWeilFull` fields `datum`, `inert`, `real`; SR). Printed as condition (W).
2. Sketch "Second form: under the convergent Rallis inner product formula and non-vanishing". The Rallis hypothesis
   `RawLift.RallisConv D` is DEAD in the second form: in `liftRows_injective_and_typeProperties_of_nonvanishing` it is used
   only for `hTop5 := RawLift.rawLift_main ...`, whose component `(hTop5.2 i t).1 : UpInj R i t` is passed to
   `DownLift.Sat.saturated`, and `saturated` discards it (`intro hD hH ... hNZ hDE hGM _ _ _ h hh s hs`: UpInj, UnrCorr,
   ParamsEx are bound to `_`; PR). The printed second form therefore omits RallisConv; stated in the proof. (Also avoids a
   forward use: `UpInj` is a root of the later unit P6.S5.R07, and `rawLift_main` (584 decls) is not rooted anywhere.)
3. The second form also produces UnrCorr via `DownInert.unrCorr_inert` (Howe) and `SplitCorr.unrCorr_split` separately; the
   first form uses `UnrAll.unrCorr_all` (PR; case split; its CuspRapidDecay argument is unused `_hDec`).
4. Lean indices: lift index `i : Fin m` corresponds to the pair `(Vc D i, Wc D i) = (D.sp.V (i+1), D.sp.W (i+1))`
   (`Formalism.IndefR.Links.Vc/Wc`, PR); printed with j = i+1 in {1..m}. Ranks: `V_rank : (V j).rank = R.nV = r + t`,
   `W_rank : (W j).rank = r` (`Formalism.BasicNotions.Spaces`, `Ranks.nV`, PR). `r + 5 <= t` is `D.R.rank_add_five_le`.
   Lean's label variable `t : T` (labels, base `A.mu0`) is printed as `mu in Tup` (notation of P14.S4.O00b); the chain step
   rank `D.R.t` is the paper's `t`.

### STATEMENT PASS (unit is Ready B, but the statement uses bundles defined later; recorded here)
Predicates unfolded (all PR as definitions, file `Development/AbelianVarietyTheory/Definitions/NonGaloisDescent/ParamsEx.lean`
and `.../TwistedInnerProducts/RealLowestKTypeCoeffSquareIntegrable.lean`):
- `LiftInj R`: for all i, Hecke family h (`Hk3.IsOpsV`), eigensystem s, x y in HV i mu0 both s-eigen (at `Hk3.Good` places,
  labels `Hk3.IsLab`), thG x != 0, `GoodV R i y`, thG y = 0 => y = 0. -> part (iii).
- `NonVan R i t`: Hecke family h, s with `HasString`, y s-eigen, y != 0 => `SomeLift` (exists theta function f, linear form l,
  g with `downInt R i t y f l g != 0`; `downInt` = integral over `R.fdV i t` w.r.t. `R.nuV i t` of
  `thetaKO (R.omegaP i t) h g f * l (R.extV i t y h)`; `thetaKO om g h f = om (g,h) f 0`). -> part (i), eq. (thint).
- `TypeNZ`: string eigenvector, `GoodVt`, thG y = 0 => y = 0. -> part (ii).
- `HasString`: exists Satake family B (`LFun.IsSysParamD` off `badPl R t`, rank (Vc D i).rank) with, at Good w,
  B w = B' + str(N w, valV w, t), |a| <= N w^((r-1)/2) on B'. `str q z n = {z q^((n-1)/2 - k) : k < n}`. -> eq. (string).
  `IsSysParamOff`/`IsSysParam` (PR): split places: card n and eigenvalues of standard generators = `satEig`; inert: B is
  `bcParam` of unramified unitary Satake parameters. -> "Satake family".
- `Hk3.Good R t P`: P and its conjugate avoid `R.Pg ∪ R.Q t`; `DownLift.Params.good_iff`: Good iff place below not in
  `badPl R t` (PR). -> "Places".
- `GoodVt`/`GoodV`: `gaL ... (RealDat.eC (sg0 D A)) (l ∘ extV y) = l ∘ extV y` for all l, `gaL = sum_g c g • actL (eG g)` (PR). -> "good type".
- `NoChi`, `mirC` (PR) -> "no level character" (tr = true: g x - x in k_P a for all x; tr = false: a·x = 0 => g x = x,
  `⬝ᵥ` dot product; value chi_{i+1,P}(det g_P)^eps if g trivial off P).
- `FinLike` (PR) -> "finite-like"; `GenInf`, `GenFin`, `GoodNoChi`, `GoodMem` (`(HW i sg0).e (thG y) = thF y`),
  `DownEig` (`partW` = `partFull ... badPl c`), `UnrCorr`, `ParamsEx`, `Saturated` (with `R.Wat`, `R.Wall`) (all PR as
  definitions). `R.Wall i sigma = Mult ...` (wall space), `R.Wat = goodPart ... (R.eWf i sigma)` (PR).
- `IsThP.thG`: `(HW i sg0).e (thG i t x) = postOn _ (eWf i sg0) (thF i t x)` -> eq. (thG); `models_HW`: e injective with
  range Wall (used as `.1`, `.2.1`; SR).
- `IsThetaFunO` (quasi-periodicity, level, cont, smooth), `IsWeilDatumO` fields `std, hecS, hecT, resS, resT, om_pres,
  om_heis, ...` (SR; partially read) -> "theta function", Weil representation.
- NOT unfolded field by field (printed as named standing conditions (G), (W) with a forward reference to P14.S4.O00b):
  `Given` = {core : Hk3.Core (lev, grp, fam, models, chain, thP), params : exists SizeData₂ with ParameterChoice',
  irr, types : GoodTypes, guard : FWT.QGuard, gapR : 100 r^4 <= lamAt n - lamAt (n+1)} (read at this level, PR);
  `IsModels` (21 fields), `IsChain` (11), `IsThP` (7), `IsFam` (8) read at field-name level. FORWARD REFERENCE to
  P14.S4.O00b (later unit) for the bundle: editors to decide (blueprint note already flags bundling).

### Declarations read
Main assembly (PR): `Core.Rk.LiftOnto.liftInj_nonVan_typeNZ_of_hypotheses_alt`, `T.liftInj_and_nonVan_typeNZ_of_given`,
`DownLift.liftRows_injective_and_typeProperties_of_nonvanishing`, `T.liftInj_and_properties_of_rallis_of_nonVan`,
`DownLift.AtReal.lift_splits_locally`, `T.nonGalois_downLift_nonvanishing`, `DownLift.nonvanishing_of_down_lift`,
`DownLift.typeNZ_of_nonVan_gen` (L6), `LiftInjProof.hasString_of_lift` (L7), `LiftInjProof.liftInj_of_typeNZ` (thm (iii)),
`DownLift.Sat.saturated`, `DownLift.Sat.exists_adjoint_comp` (thm (iv) linear algebra), `UnrAll.unrCorr_all`.
- L1 (EulerRight): `T.doublingEulerProductFarRight_of_rapidDecay_unramified` PR (wrapper), `Core.Rk.IP.eulerRight_of_unramifiedDoubling`
  PR (assembly: SphFactor from `T.doublingSphericalFactorization_of_weilDualPair` [root of P4.S4.R04], LocalZetaOn split/inert,
  ParamBoundOn split/nonsplit, `Core.Rk.EulerProd.eulerRight` [= `T.doubling_eulerProduct_farRight`, root of P4.S4.R04]).
  `Core.Rk.IP.EulerRight`, `SphFactor`, `LocalZetaOn`, `ParamBoundOn` SR (definitions read). `Core.Rk.EulerProd.eulerRight` PR at
  top level. Local inputs SR only: `InertZeta.unramDoublingInert` (149), `LocZetaInertAd.localZetaOn_inert`,
  `Core.Rk.IP.localZetaOn_split`, `Core.Rk.BdSplit.paramBound_split` (PR, 6 lines, uses `norm_le_of_isSatVecGL`),
  `Core.Rk.ParamInert.paramBoundOn_nonsplit` (SR). -> LEDGER (a). Route: printed as a reduction to P4.S4.R04 + A.5.8 (W4).
- L2 (SimplePole): `LiftPoleObj.simplePole_of_hecke` PR (wrapper), `LiftPole.simplePole_of_hecke` PR (125 lines; text follows
  it: Euler product splitting `eulerProd_add`, `eulerProd_segFam`, bounds `Bounded.twist/mono/add`, continuation from
  `HeckeLPartialContinuation` (PR: entire Z with Z = (s-1) zeta^T, nonvanishing on Re >= 1), `eventuallyEq_of_isZetaCont`,
  `hasSimplePole_of`). `SimplePoleTwistedLift.Hyp/Concl/SimplePole/liftFam/IsZetaCont/HasSimplePole` PR (definitions).
  Convergence lemma `Bounded.converges` SR (printed as the standard estimate via the Dedekind zeta function).
- L3 (NonVan): `T.thetaLift_nonvanishing_onString_of_definiteDown` PR (wrapper), `Core.Rk.NonVanAt.nonVan_of_downNe` PR,
  `Core.Rk.NonVanAt.up_eq_setIntegral` PR, `Core.Rk.Exh.DownNe/Form/Occ/NoLift` PR (definitions), `Core.Rk.IP.up` PR,
  `Core.Rk.RealOcc.real_ne` PR, `Core.Rk.StringPole.string_pole_hyp` PR (printed in Step 4), `DownPair.pair_data` PR
  (top level), `DownLift.DefiniteComp.definiteScalarComponent_isCusp_and_congruence_fixed` PR for the cusp-form part.
  SR only: `Core.Rk.RealOcc.pt_ne` (b2), `T.weilCoefficient_pureTensor_eq_smul_inner` (b3),
  `T.matrixCoeff_rightTranslate_definiteForm_scalar` (b4), K(Z)-invariance part of b5 (`extV_mul_Kg` etc.),
  `LiftParams.param_of_sysParam` (b6), `ThPFock.fock_sph_prin` (b7),
  `T.integral_normSq_matrix_coefficient_ne_zero_definite` (positivity; printed with a direct argument),
  `EtaTildeOddParity.isEtaTilde_of_odd` (part of b1). -> LEDGER (b).
- L4: `DownLift.Params.paramsEx` PR, `paramsV` PR, `paramsW` PR, `exists_param_part` PR; `DownEigen.downEig` PR (top
  level: inert via `VacFixInert.vacFix_of_inert`, `Hk3.CorrInert.sphCorr_of_inert` (Howe), split via
  `Hk3.SplitMatch.match_split`, `tri_solve'`, `scalar_of_split'`, `LevOp.level_operators`), wrapper
  `T.downwardThetaLift_eigenform_is_eigenform` PR; `T.unramifiedThetaCorrespondence_all_goodPrimes` PR (wrapper);
  `SplitCorr.unrCorr_split` PR (wrapper of `unrCorr_at`, SR). SR only: `exists_param_definite` (c1),
  `T.exists_satake_parameters_bounded_eigenfunction`, `CuspDecay.bounded_of_cuspForm` (c2), `DownEigen.thF_match'` (c3),
  `match_split`, `sphCorr_of_inert`, `vacFix_of_inert` (c4), `DownInert.unrCorr_inert` (20 decls, deps listed; uses
  `ChainOnto.isParamVec_of_injective_equivariant`), `SplitCorr.unrCorr_at` (21) (c5). -> LEDGER (c).
- L5: `GenReal.genInf` PR (assembly), `DownLift.GenFinite.genFin` PR (assembly), `downInt_transl/add/smul` PR,
  `GoodLift.goodMem_of_given` PR (assembly), `GoodTypeNoChi.goodNoChi` PR (assembly), definitions `Gen`, `AvgIm`, `TypeVec`,
  `TypeDiff`, `avgW` PR. SR only: `T.integrableOn_downwardThetaLift_integrand` (d1),
  `T.theta_lift_vanishes_single_coefficient_of_kernel_kills` (d2), `T.realFockThetaLift_vanishing_of_generating_vectors`
  (d3), `T.downward_theta_integral_sobolev_continuous` (d4), `T.thetaFunction_fixedFinitePart_sobolevLimit_fockVectors`
  (d5), `T.thetaFunction_mem_span_levelType_differences` (d6), `T.downwardLift_level_acts_by_inverse_character` (d7),
  `T.thetaFunction_levelType_mem_span_averages` (d8), `T.level_averages_theta_pair_zero_without_character` (d9),
  `T.thetaFunction_levelType_mem_span_translates` (d10, dom 407, uses HoweUnram), `GoodLift.translate_of_core`,
  `liftsV_of_core`, `sum_translates` (d11), `GoodLift.thF_translate_low`, `thF_low_eq`, `LiftRows.spanP_of_given` (d12),
  `GoodTypeNoChi.p_comp`, `p_lifts`, `T.definiteSpace_forms_functional_principalType` (d13),
  `T.goodProjector_conv_mirabolicAvg_eq_zero` (d14). -> LEDGER (d).
- Theorem (iv) saturation: `DownLift.Sat.saturated` PR, `exists_adjoint_comp` PR (printed exactly). SR only:
  `DownLift.Sat.eig_keep` (e1), `Hk3.schurAll_of_cuspRapidDecay` (e1), `Hk3.eH_laws` (e2), `DownLift.Sat.good_adjoint` (e3),
  `DownLift.Sat.goodEig`. -> LEDGER (e).
- Classical hypotheses (statements read, SR): `Published.CuspRapidDecay`, `Published.UnramifiedDoublingGL`,
  `Published.DoublingMethodLocalZetaIntegrals` (= `ResidueKilled.DM`, not unfolded), `Published.HeckeLPartialContinuation`
  (PR as statement), `Hk3.HoweUnram` (not unfolded; P4.S5.R01), `NRows.GeometricGaloisRepCompatibility` (12 fields, SR).

### Results used that are not in the unit's deps
- A.4.6 (Hecke continuation; Lean hypothesis `HeckeLPartialContinuation`) in L2.
- A.5.8 (doubling method; hypotheses `DoublingMethodLocalZetaIntegrals`, `UnramifiedDoublingGL`) in L1, L3.
- A.6.3 (rapid decay; hypothesis `CuspRapidDecay`) in L1, L4(ii), thm (iv). NOTE: A.6.3 is marked Ready C / "UNREAD" in the
  blueprint (Lean statement not compared with the cited theorem); `CuspRapidDecay` statement read here (SR): automorphic,
  smooth, uniformly moderate cusp functions on U(V) are of rapid decay.
- P4.S5.R01 (Howe, `Hk3.HoweUnram`) in L4(iii), L5(ii), thm (iv).
- P6.S2.R03 (Fock evaluation) cited for the Fock theta functions; P4.S3.R11d (characters) for the auxiliary eta-tilde.
- P14.S4.O00b: FORWARD reference (definition of the realisation bundle and its standing conditions). Must be resolved by the
  editors (either move the needed notation earlier or accept the bundling reference).
- Deps listed but not used in the text: P3.S1.R19, P5.S2.R08a, P5.S2.R10, A.4.3, A.8.5 (they enter only through the
  standing conditions (G) of the realisation, i.e. inside the bundle; not traced). P4.S4.R04 is used through L1;
  P4.S5.R02 is cited in L4(iv) (agreement with the archive's local proofs not checked, see ledger (c)).

### Route differences
- L1 is printed as a reduction (P4.S4.R04 + A.5.8 + standard Satake bound), not following the archive's own proofs of the
  inert unramified computation (`unramDoublingInert`, 149 decls) and of the parameter bounds (W4).
- L3 Step 3: positivity of the integral of |<w, rho(b) w>|^2 proved directly (continuity, compactness, Haar measure positive
  on open sets) instead of citing `integral_normSq_matrix_coefficient_ne_zero_definite` (statement only read).
- L2 general convergence estimate printed via the Dedekind zeta function (archive: `Bounded.converges`, SR).

### Ledger entries (Remark res:P6.S4.R05.ledger)
- (a) inert (LZ), (PB): `GlobalTheory.InertZeta.unramDoublingInert`, `GlobalTheory.Core.Rk.ParamInert.paramBoundOn_nonsplit`,
  `GlobalTheory.Core.Rk.BdSplit.paramBound_split`.
- (b1)-(b7): entry points `GlobalTheory.Core.Rk.NonVanAt.nonVan_of_downNe`, `GlobalTheory.Core.Rk.RealOcc.real_ne`.
- (c1)-(c5): `GlobalTheory.DownLift.Params.paramsV`, `...paramsW`, `GlobalTheory.DownEigen.downEig`,
  `GlobalTheory.DownInert.unrCorr_inert`, `GlobalTheory.SplitCorr.unrCorr_at`.
- (d1)-(d14): `GlobalTheory.GenReal.genInf`, `GlobalTheory.DownLift.GenFinite.genFin`, `GlobalTheory.GoodLift.goodMem_of_given`,
  `GlobalTheory.GoodTypeNoChi.goodNoChi`.
- (e1)-(e3): `GlobalTheory.DownLift.Sat.saturated`.
Approximate size of the un-reconstructed inner cone (dominated counts): genFin 474, genInf 382, goodMem 140, goodNoChi 83,
nonVan_of_downNe 47, downEig 15, unrCorr_inert 20, unrCorr_at 21, unramDoublingInert 149.

### Not checked / INFERRED
- The convention of `Hk3.Match` (which side carries the contragredient) is not fixed in the text (wording avoids it).
- "Hecke operators at places not above S_mu are combinations of hyperspecial operators on fixed vectors" (L4(iii)):
  from `LevOp.level_operators` and `spherical_label_operators_on_hyperspecial_fixed_vectors` (SR).
- The description of `Map_j`, `M_j` (wall space) and `pi_j` (`eWf`) is at the level of the Lean names/definitions (SR); whether
  `eWf` is self-adjoint was not checked and is not claimed.

### Compilation
`build_section.py ... --name P6_S4_b`: OK, 10 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull
boxes > 10pt; 24 undefined references (other sections, expected).

## REVIEW RESPONSES (referee of chunk P6_S4_b; report: paper/tex/reviews/P6_S4_b.review.md)
Writer's draft kept at `paper/tex/build/scratch_P6_S4_b_referee/P6_S4_b.draft.tex`. All changes re-checked against the Lean (PR/SR as in the report).
- F1 (Satake family): definition now requires every place v not in S to split or be inert in E (Lean `LFun.IsSysParam` is a disjunction split/inert; ramified excluded) and states |Sigma_w| = n in both cases (`card_bcParam`, used in `Core.Rk.StringPole.string_pole_hyp`); L3 Step 4 cites it.
- F2 ((G) undefined, forward reference to P14.S4.O00b): forward reference removed; (G) listed as (G1)-(G7) = fields of `LiftRows.Given` (`core.lev`; `core.grp/fam/models/chain/thP`; `params`; `irr`; `types`; `guard`; `gapR`), with the gap clause exact: lambda_n - lambda_{n+1} >= 100 r^4 for 0 <= n <= r-2 (`gapR`, `NTheta.lamAt`, n+1 < r); laws named, not unfolded (ledger).
- F3 (undefined objects, notation): point/family datum/real datum/face now written P, A, R, F in sans-serif as in P6_S4_a, "realisation" -> "real datum" with a pointer to the paragraph Real data of P6.S4.R03 (labels mu <-> twist indices kappa there); face described (`Formalism.IndefR.Links.Face`: P0, psi0, P1, psi1, Dc, Sp, Zsc); missing defining unit recorded in the ledger.
- F4 ((W) weaker than FullP): (W) restated as (W1) `IsWeilFull.datum`, (W2) `SphInertAtO` (all odd non-split places with unramified characters, self-dual lattices with frames, lattice vacuum fixed; premise rk V != rk W and an even rank holds since r, t odd), (W3) `RealAtO` (Fock derivative formula).
- F5 (L1 special case): L1 restated as the Euler product hypothesis of P6.S4.R04 in the generality of `Core.Rk.IP.EulerRight` (no definiteness; `HidaSetting`, `Pair`, `Unram` data; cusp forms `Cusp.A0` = K-finite automorphic cusp forms; L^S twisted by chi_B^{-1} as in `LFun.LSD`), with the hypotheses A.6.3 and A.5.8 (GL) of the Lean root stated.
- F6 (PB wording, ledger (a)): proof now says the inert case of (LZ) and both cases of (PB) are archive proofs used as stated; ledger (a) corrected and `T.sphericalParameterBound_nonsplit_places` added.
- F7 (L3 vs root): (DN) defined in the preamble as the conclusion of P6.S4.R04 for all admissible data (= `Core.Rk.Exh.DownNe`); L3 now assumes (DN) like `T.thetaLift_nonvanishing_onString_of_definiteDown`; (DN) is derived in the proof of Theorem (i) from L1, L2, A.5.8/A.5.3 and P6.S4.R04 (as `hEul`, `hPole`, `hNe` in `liftInj_nonVan_typeNZ_of_hypotheses_alt`); eta-tilde reference corrected to P6.S4.R04.L2; "definite with frame" and admissible signature of W in Step 2. `Core.Rk.Exh.DownNe` added to the Lean line.
- F8 (L6, L7 vs roots): L6 now assumes (a) non-vanishing and (b) the four implications of L5 (Lean `NonVan`, `GenInf`, `GenFin`, `GoodNoChi`, `GoodMem`; (G),(W) kept as in Lean, unused); L7 assumes the four statements of L4 (Lean `ParamsEx`, `DownEig`, `UnrCorr` on ok and not-ok, merged as "(iv) at every good w"), no (G),(W) as in Lean; the discharges moved to the proofs of Theorem (ii), (iii).
- F9 (L4(i) wording): "If H_{j,mu} contains a non-zero s-eigenvector, then s has a Satake family" (Lean `ParamsEx.1`).
- F10 (letters): Haar measure nu -> d_{j,mu}h; Fock polynomial P -> sans-serif p; points of X_j and k_P-vectors x -> sans-serif x; level-character vector v -> sans-serif v, sign epsilon -> varsigma; b in G_{V,infty} -> g_infty; v0, w0 -> sans-serif; epsilon', delta in L5(i) -> c_0, delta_0; k, k' -> sans-serif i; u in the saturation proof and x in (iv) -> sans-serif u, x; x in Theorem (iii) -> y'.
- F11 ("Lean index j-1" in running text): removed (recorded here: lift index i : Fin m of Lean is j-1).
- F12 (Fock theta functions cited to P6.S2.R03): now "the Fock theta functions of the real datum (the vectors pt_{j,kappa} of the paragraph Real data)" (`RealDat.ptP`); also stated that theta_F lands in M_j and (thG) are theta-pair laws (`IsThP.thF_mem`, `IsThP.thG`).
- F13 (classical inputs): A.5.3 added; the third-root sentence now says that its classical inputs (doubling, Hecke, Siegel-Weil: fields `dbl`, `udbl`, `hl`, `sw` of `NRows.GeometricGaloisRepCompatibility`) are bundled in one hypothesis.
- F14 (L2 wording): "non-negative integers"; the string formed with the lemma's t.
- F15 (continuity, linearity, definiteness): rho_j "continuous unitary"; iota "linear in its second argument"; V_j "positive definite by the model laws in (G)" (`models.vpos`).
- F16 (thin proofs): L4(iv) now says the formula is fact (c5) at both kinds of places, P4.S5.R02 only the classical counterpart with unchecked normalisations; L5 Lean line completed with `T.integrableOn_downwardThetaLift_integrand`, `DownLift.GenFinite.downInt_transl` (the lemma's preamble claims).
- Build: `build_section.py ... --name P6_S4_b`: OK, 12 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes; 33 undefined references, all to other sections or Appendix A (rem:P6.S4.R03.ledger, res:A.4.6, A.5.1, A.5.3, A.5.8, A.6.3, P4.S4.R04, P4.S5.R01, P4.S5.R02, P6.S4.R03.L1, P6.S4.R04, P6.S4.R04.L1, P6.S4.R04.L2).
- Not repairable here: the laws inside (G), (W2)/(W3) details and the Satake dictionary remain named, not unfolded; no defining unit for real data, family data and faces exists in the paper (editors).


## CLOSURE (closing editor, job P6_S4_b+1, 2026-11-30)

Ledger remark res:P6.S4.R05.ledger: 34 items before; 3 remain in the rewritten remark ((i) local generation, (ii) good types,
(iii) definitions). PR = PROOF-READ, SR = STATEMENT-READ. Build `P6_S4_b_close`: 16 pages (12 before), 0 undefined control
sequences, 46 undefined references (all to labels of other files present in label_index.tsv, plus the equation label
eq:P4S5.stepPar of P4_S5.tex). All 95 \LeanRef names of P6_S4_b and P6_S5_a resolve in the index.

| item | kind | Lean read | action |
|---|---|---|---|
| (a) inert (LZ) | (2) | `InertZeta.unramDoublingInert` PR (top level), `LocZetaInertAd.localZetaOn_inert` PR (top), `Core.Rk.IP.eulerRight_of_unramifiedDoubling` PR, `Core.Rk.IP.LocalZetaOn` SR | classical (Piatetski-Shapiro-Rallis; Li); proved in Lean from scratch; pointers; App. A request |
| (a) (PB) both cases | (2) | `Core.Rk.BdSplit.paramBound_split` PR, `norm_le_of_isSatVecGL` PR, `Core.Rk.ParamInert.paramBoundOn_nonsplit` PR (first 50 lines), `ParamBoundOn`, `IsSphCoef` SR | classical bound, cites res:P6.S3.R02.ledger (i); pointers |
| (b1) | (3) | `DownPair.pair_data` PR (first 45 lines), `EtaTildeOddParity.isEtaTilde_of_odd` SR | sentence + pointers |
| (b2) | (3) | `Core.Rk.RealOcc.pt_ne` PR, `RawLift.vecNe` PR | sentence + pointer |
| (b3) | (4) | `WeilCoefScalar.wcoef_pure_eq_smul_inner` PR | Schur's-lemma argument written in Step 3 of L3 |
| (b4) | (4) | `Core.Rk.RealCoef.rcoef_scalar` PR, `Core.Rk.IP.rcoef` SR | Schur's-lemma argument written in Step 3 of L3 |
| (b5) | (3) | `T.linearForm_extV_mem_A0_and_prin_invariant` SR | sentence + pointer |
| (b6) | (3) | `LiftParams.param_of_sysParam` PR (first 20 lines) | sentence + pointer |
| (b7) | (3) | `ThPFock.fock_sph_prin` PR | sentence + pointer |
| (c1) | (2) | `DownLift.Params.exists_param_definite` PR (first 20 lines) | Satake isomorphism (res:P6.S3.R02.ledger (i)) + pointer |
| (c2) | (2) | `T.exists_satake_parameters_bounded_eigenfunction`, `CuspDecay.bounded_of_cuspForm` SR | A.6.3 + trivial bound + pointers |
| (c3) | (3) | `DownEigen.thF_match'` PR, `Hk3.Match` SR | sentence + pointer; lowest-K-type determination (d12) stated there |
| (c4) inert | (1) | `Hk3.CorrInert.sphCorr_of_inert` SR, `VacFixInert.vacFix_of_inert` SR | cited res:P4.S5.R01 (b) + pointers |
| (c4) split | (2) | `Hk3.SplitMatch.match_split` SR | classical split Hecke correspondence (Rallis 1982) + pointer; App. A request |
| (c5) | (2) | `DownInert.unrCorr_inert` PR (skimmed: `param_down`, `val_seg_of_isInertAt`), `SplitCorr.unrCorr_at` SR, `Formalism.IndefR.Datum.IsWeilDatumO` PR (fields resS, resT), `ChainOnto.val_seg_of_isInertAt` SR | normalisation checked against res:P4.S5.R02 eq. (stepPar) with (S,T)=(W_j,V_j), (chi_S,chi_T)=(chi_V,chi_W); the restrictions chi_W -> eta^{r+t}, chi_V -> eta^r made explicit in the notation paragraph |
| (d1) | (3) | `T.integrableOn_downwardThetaLift_integrand` SR; method from `DownLift.Sobolev₂.downInt_sobolev_cont` PR | growth bound sentence + pointer |
| (d2) | (4) | `GenRealSchur.lift_vanish_single` PR | Schur/trace argument written (Step (a) of L5 (i)) |
| (d3) | (2) | `GenRealFock.gen` PR, `T.equivariant_bilinearForms_vanish_of_io_generation_real` SR (318 decls) | Kashiwara-Vergne / Howe joint harmonics; proved in Lean; App. A request |
| (d4) | (3) | `DownLift.Sobolev₂.downInt_sobolev_cont` PR | growth bound + pointer |
| (d5) | (4) | `FinLikeClosure.closure` PR | density + vacuum projector argument written (Step (c)) |
| (d6) | (3) | `DownLift.GenFinite.typeSpan` SR | sentence + pointer |
| (d7) | (3) | `DownLift.TypeLaw.downInt_level` SR | sentence + pointer |
| (d8) | (3) | `DownLift.GenFinite.cleanSpan` PR | finite-group isotypic argument in one sentence + pointer |
| (d9) | (3) | `DownLift.GenFinite.avgLaw` SR | sentence + pointer |
| (d10) | (5) | `DownLift.GenFinite.gen_of_type_clean` PR (top level), dominator children with sizes | STILL OPEN, Ledger (i) |
| (d11) | (3) | `GoodLift.translate_of_core`, `GoodLift.sum_translates` SR, `GoodLift.goodMem_of_given` PR | sentences + pointers |
| (d12) | (2) | `LiftRows.spanP_of_given` PR (one line), `Formalism.IndefR.Eqv.Act.SpanP` PR (definition) | A.6.1, A.6.2 + pointer (in L4 (iii)) |
| (d13) | (3) | `GoodTypeNoChi.p_comp` SR, `T.definiteSpace_forms_functional_principalType` SR, `GoodTypeNoChi.goodNoChi` PR | sentence + pointers |
| (d14) | (5) | `GoodNoChiTr.conv_mirC_eC` PR, `GoodTypeNoChi.seriesKillsAvg` PR, `MirAvg.SeriesKillsAvg` PR (definition) | sketched in the text; STILL OPEN, Ledger (ii) (good-type conditions not unfolded) |
| (e1) | (4) | `DownLift.Sat.eig_keep` PR | argument written (partners, normality, Schur relations) |
| (e2) | (3) | `Hk3.eH_laws` SR | sentence + pointer |
| (e3) | (4) | `DownLift.Sat.good_adjoint` PR | argument written (intertwining of the finite group actions) |
| laws (G1)-(G7), (W2), (W3) not unfolded; no defining unit for real data, family data, faces | (5) | `LiftRows.Given`, `Hk3.Core`, `RealDat.FullP`, `WeilFull.IsWeilFull` (field names) | STILL OPEN, Ledger (iii) (= rem:P6.S4.R03.ledger (ii)) |
| Satake dictionary (Satake eigenvalues, base change) | (1) | `LFun.IsSysParam` PR, `LFun.satEig` PR | cited res:P4.S5.R02 (a)(i),(ii) in the definition of a Satake family |

Other changes: L4 (iii) states, with the reason, that an element of the wall space is determined by its values on the lowest K-type,
and L5 (iii) refers to it; the paragraph Standing conditions points to the paragraph Real data of P6_S4_a and to the reduced Ledger.
No printed statement of a numbered result was changed; two definitions were made explicit (restrictions of chi_W, chi_V to A^x;
Satake eigenvalues and base change in "Satake family"). INFERRED (not proof-read in detail): the one-phrase descriptions of method for
(d1), (d6), (d7), (d9), (e2), (b5) (statements read; small dominated subtrees, 1 to 14 declarations).

Editors' items of this file: forward reference to P14.S4.O00b (lines 74, 138) - dismissed, already removed by the referee (F2);
"Not repairable here" (line 192) - partly applied (Satake dictionary cited to P4.S5.R02; laws kept in Ledger (iii)).

### DELEGATED TO THE FORMALIZATION (new pointers)
- `GlobalTheory.InertZeta.unramDoublingInert` (PR top level) - classical result proved in the Lean (inert unramified doubling).
- `GlobalTheory.LocZetaInertAd.localZetaOn_inert` (PR top level) - adelic normalisation of the inert computation.
- `GlobalTheory.Core.Rk.BdSplit.paramBound_split` (PR) - classical bound at split places.
- `GlobalTheory.Core.Rk.ParamInert.paramBoundOn_nonsplit` (PR, partial) - classical bound at inert places.
- `GlobalTheory.EtaTildeOddParity.isEtaTilde_of_odd` (SR) - parity check.
- `GlobalTheory.T.thetaLiftPair_definite_place_character_data` (PR via `DownPair.pair_data`) - reading off laws.
- `GlobalTheory.Core.Rk.RealOcc.pt_ne` (PR) - non-zero Fock vector from the theta-pair law.
- `GlobalTheory.T.weilCoefficient_pureTensor_eq_smul_inner` (PR) - Schur's lemma; argument printed.
- `GlobalTheory.T.matrixCoeff_rightTranslate_definiteForm_scalar` (PR) - Schur's lemma; argument printed.
- `GlobalTheory.T.linearForm_extV_mem_A0_and_prin_invariant` (SR) - level law.
- `GlobalTheory.T.scalarComponent_parameters_contain_string` (PR, partial) - definition chase.
- `GlobalTheory.T.thetaLiftFockVectors_spherical_principalFixed` (PR) - laws of the test vector.
- `GlobalTheory.DownLift.Params.exists_param_definite` (PR, partial) - Satake isomorphism applied.
- `GlobalTheory.CuspDecay.bounded_of_cuspForm` (SR) - A.6.3.
- `GlobalTheory.T.exists_satake_parameters_bounded_eigenfunction` (SR) - trivial bound (as in P6_S3).
- `GlobalTheory.DownEigen.thF_match'` (PR) - change of variables and lowest K-type.
- `GlobalTheory.LiftRows.spanP_of_given` (PR one line; 118 declarations below) - classical lowest-K-type generation proved in the Lean.
- `GlobalTheory.VacFixInert.vacFix_of_inert` (SR) - (W2) applied.
- `GlobalTheory.Hk3.CorrInert.sphCorr_of_inert` (SR) - Howe's lemma P4.S5.R01 (b) and averaging.
- `GlobalTheory.Hk3.SplitMatch.match_split` (SR) - classical explicit split matching.
- `GlobalTheory.DownInert.unrCorr_inert` (PR skimmed), `GlobalTheory.SplitCorr.unrCorr_at` (SR) - unramified correspondence, downward form.
- `GlobalTheory.T.integrableOn_downwardThetaLift_integrand` (SR) - growth bound.
- `GlobalTheory.T.theta_lift_vanishes_single_coefficient_of_kernel_kills` (PR) - argument printed.
- `GlobalTheory.T.equivariant_bilinearForms_vanish_of_io_generation_real` (SR, 318 declarations) - classical (Kashiwara-Vergne) proved in the Lean.
- `GlobalTheory.T.realFockThetaLift_vanishing_of_generating_vectors` (PR via `GenRealFock.gen`) - assembly.
- `GlobalTheory.T.downward_theta_integral_sobolev_continuous` (PR) - estimate.
- `GlobalTheory.T.thetaFunction_fixedFinitePart_sobolevLimit_fockVectors` (PR) - argument printed.
- `GlobalTheory.T.thetaFunction_mem_span_levelType_differences` (SR) - finite averaging.
- `GlobalTheory.T.downwardLift_level_acts_by_inverse_character` (SR) - change of variables.
- `GlobalTheory.T.thetaFunction_levelType_mem_span_averages` (PR via `cleanSpan`) - finite-group linear algebra.
- `GlobalTheory.T.level_averages_theta_pair_zero_without_character` (SR) - change of variables.
- `GlobalTheory.GoodLift.translate_of_core`, `GlobalTheory.GoodLift.sum_translates`, `GlobalTheory.GoodLift.thF_translate_low` (SR) - level-action bookkeeping.
- `GlobalTheory.GoodTypeNoChi.p_comp`, `GlobalTheory.T.definiteSpace_forms_functional_principalType` (SR) - convolution of level operators.
- `GlobalTheory.T.goodProjector_conv_mirabolicAvg_eq_zero`, `GlobalTheory.GoodTypeNoChi.seriesKillsAvg` (PR) - cited for the open step (ii), not a delegation of a routine step.
- `GlobalTheory.DownLift.Sat.eig_keep` (PR), `GlobalTheory.Hk3.schurAll_of_cuspRapidDecay` (SR), `GlobalTheory.Hk3.eH_laws` (SR), `GlobalTheory.DownLift.Sat.good_adjoint` (PR) - saturation inputs.

## CLOSURE (second closing pass, 2026-12-02)

Ledger remark res:P6.S4.R05.ledger: 3 items before ((i) local generation, (ii) good types, (iii) definitions); after: 1 remark,
reduced to the definitional part of (iii). PR = PROOF-READ, SR = STATEMENT-READ. Build `P6_S4_b_close`: 25 pages (16 before), 0 undefined
control sequences, 73 undefined references, all to labels of other files present in label_index.tsv except the equation label
eq:P4S5.stepPar (defined in P4_S5.tex, unchanged since pass 1); 8 overfull boxes > 10pt (max 49pt, long Lean names in running text).

| item | kind | Lean read | action |
|---|---|---|---|
| (i) local generation (407 declarations) | (4) | `DownLift.GenFinite.gen_of_type_clean` PR, `mem_span_gen_of_step` PR, `transl_mem_span_gen` PR, `finLike_of_likeOff_empty` PR, definitions `TypeVec`, `Clean`, `Gen`, `TypeIn`, `CleanIn`, `LikeOff`, `StepGen`, `OffPl`, `SuppIn`, `FinLike`, `avgW` PR; `DownLift.ShapeOff.exists_likeOff` PR, `exists_rel_off` PR | new res:P6.S4.R05.L10 (induction on the place set) |
| (i) the four local steps | (4) | `GenFinite.Inert.step_inert` PR, `gen_killed` PR, `howe_killed` PR, `exists_killed` SR, `exists_ext` SR, `exists_pair` SR, `rel_transfer_at` SR, `Hk3.HoweUnram` PR (definition), `Hk3.howe_on_span` SR; `SplitGen.gen_split` PR, `mem_span_vacGen` PR, `exists_same_images_matrix` PR, `exists_GL_of_span_range_eq` SR, `off_levels` SR, `likeOff_drop` SR, `invForm_om` SR; `GenSplit.gen_at_type_prime` PR, `piece` PR, `ActAt` PR, `InvForm` PR, `Shape` PR, `relOff_drop` SR, `T.schrodingerFunction_invariant_typePrime` SR, `T.schrodinger_hyperplane_averages_vanish` SR, `T.typePrime_fixedThetaVector_schrodinger_indicator` SR, `T.thetaFunction_level_and_schrodinger_bounded_support` SR, `T.cmPlaceOperator_preserves_type_averages_shape` SR; `GenTwist.step_twist` PR, `step_of_shape` PR, `om_form` SR, `cross_law` SR, `T.productDatumTheta_hasShape_adjoint_place` SR, `T.thetaShapeRelation_drop_splitPlace` SR, `T.localHeisenbergSpan_preserves_type_relations` SR, `T.exists_localTranslatesSpan_prescribedCoefficient` SR, `T.thetaFunction_mem_span_of_coefficientSpan` SR, `T.splitPlace_invariantForms_separate_thetaFunctions` SR, `VacGood.fock_vacua_good` SR | new res:P6.S4.R05.L9 (Steps 1-3 common: inheritance, local models, transfer of vacuum relations; assembly (S3); Step 4 the four cases) |
| (i) local input on matrices | (4) | `parahoric_schwartz_vanish_off_translates` PR, `gen_type_core` PR, `T.exists_residue_annihilator_of_not_standard_column_form_alt` SR, `T.exists_residue_first_block_factor_of_second` SR, `T.dvr_matrix_proj_preimage_alt` SR, `T.gl_factor_fromBlocks_mod_uniformizer_alt` SR, `parahoric_schwartz_mem_span_translates` PR, `T.lattice_coset_translate_mem_of_cover` SR, `T.congruenceInvariant_const_on_frame_translate` SR, `ConjHalfGen.mem_span_translT` PR, `T.parahoric_schwartz_mem_span_datum_translates_alt` SR, `parahoric_schwartz_mem_span_datum_translates` PR, `ParahoricPure.mem_span_sum` PR, `finsum_char_det_fix_hyperplane_eq_zero` SR | new res:P6.S4.R05.L8 (a) unramified (row modules + Moebius inversion), (b) principal level (residue annihilator, absorption, support, decomposition), (c) twisted (averaging operator) |
| (ii) good types: c * e^good = 0 | (4) | `GoodNoChiTr.conv_mirC_eC` PR, `T.goodProjector_conv_mirabolicAvg_eq_zero` SR, `T.mirabolicAverage_eq_coeff_singlePlaceElement` SR, `T.convolution_singleFactor_goodProjector_eq_zero` SR, `T.levelCharacter_teichmullerLabel_of_goodTypes` SR, `IndefiniteRowSideFullHecke.CommutingLevelOperators.GoodTypes` PR, `Formalism.IndefR.Links.RealDat.IsGrp` and `grp_record` PR | proof of L5 (iv) rewritten: transport by (G2)(record), (G5), condition (G4) of res:P8.S7.R03 (c), new L11 |
| (ii) Harish-Chandra argument for GL_r(F_g) | (4) | `GoodTypeNoChi.seriesKillsAvg` PR, `MirAvg.SeriesKillsAvg` PR, `MirAvg.mirEl`, `mirSet` PR, `Formalism.L2.NT.eSerC`, `InSeries` PR, `GLq.LabelDatum`, `GLq.HasLabel`, `GLp.IsCharLab` PR, `T.centralIdempotent_mul_mirabolicDetAverage_eq_zero` SR, `T.trace_mirabolicDetCharacterAverage_vector_indep` SR, `T.trace_mirabolicDetAverage_eq_harishChandraRestriction` SR, `T.exists_irr_harishChandraInduction_thetaInv_det` SR, `T.detCharacterLabel_root_of_harishChandraConstituent` SR, `GLq.DetRoot.root_of_hc_det` PR, `GLq.IpCuspProd.ip_hcL_cusp` SR | new res:P6.S4.R05.L11; classical Harish-Chandra theory cited (App. A request) and noted as proved in the Lean |
| (iii) (G1) | (1) | `Hk3.Core.lev` (field) | cited res:P4.S3.R11c |
| (iii) (G3) | (1) | `LiftRows.Given.params` | cited res:P3.S4.R03, res:P3.S4.R04a, res:P0.S2.R04d (Lean `SizeData₂`, `ParameterChoice'`) |
| (iii) (G5) good types | (4) definition unfolded | `GoodTypes` PR | stated in full in the Standing conditions (label datum, Green labelling of the series idempotents, tame characters vs level characters) |
| (iii) (G6) guard | definition unfolded | `Formalism.IndefR.FWT.QGuard`, `QHalf` PR | stated in full |
| (iii) (G2) group law clause (record) | definition unfolded | `RealDat.grp_record` PR | stated in (G2); e^good identified with e_0 of res:P11.S5.R07.D1 (b) |
| (iii) chain laws, remaining model laws, theta-type test vector, four group-law clauses, (W3) formula | (5) | `RealDat.IsChain` (11 fields), `IsModels` (21 fields), `IsThP`, `IsGrp` (`grp_red_R`, `grp_red_L`, `grp_levels`, `grp_chiW` PR), `WeilFull.RealAtO` PR, `WeilFull.IsWeilFull` PR | Ledger rewritten to exactly this; same gap as rem:P6.S4.R03.ledger (ii) (kept open by the P6_S4_a editor of this pass) |

Other changes: (G7) in the Standing conditions now defines the r-tuple (lambda_0,...,lambda_{r-1}) from res:P3.S4.R01 with index iota (as
the audit did inside L5); the Good types paragraph says what e^good is; the header comment lists L8-L11.

AUDIT REPAIR NOTE. The statement audit of 1 Dec (audit_FA6_01, item 12) added to res:P6.S4.R05.L5 the hypothesis "Howe's lemma
(res:P4.S5.R01 (b))". The Lean hypothesis of `T.thetaLift_generation_finitePlaces` is `GlobalTheory.Hk3.HoweUnram` (PR, definition), which
is part (a) of res:P4.S5.R01 (K_S-fixed vectors of a cyclic lattice-vacuum module lie in the span of the omega(1,h)s); part (b) is derived
from it in the proof of res:P4.S5.R01 (`howe_on_span`, `howeUnramified_all_vacua`). The reference was corrected to (a) in L5; L9 and L10 use
(a) through `howe_on_span`.

INFERRED (not proof-read in detail): the index alignment "tame character chi_{g,v,j} of res:P8.S7.R03 (a) for lift j" = Lean
`D.nd.chiT k v (j-1)` with `R.chi j` (Lean lift index j-1 : Fin m); the Lean quantifies (G5) over all places P above the prime p-bar_h,
the text likewise. In L9 Step 2 the coordinate conventions (which half carries the coefficient functions, sign of the cocycle character)
are described up to these conventions, which do not affect the arguments.

### DELEGATED TO THE FORMALIZATION (new pointers, second pass)
- `GlobalTheory.exists_GL_of_span_range_eq` (SR) - transitivity of GL_n on generating n-tuples over a local ring.
- `GlobalTheory.T.exists_residue_annihilator_of_not_standard_column_form_alt`, `GlobalTheory.T.exists_residue_first_block_factor_of_second`, `GlobalTheory.T.dvr_matrix_proj_preimage_alt`, `GlobalTheory.T.gl_factor_fromBlocks_mod_uniformizer_alt` (SR; called from `gen_type_core`, PR) - linear algebra over a DVR; the argument is printed in L8 (b) Steps 1-2.
- `GlobalTheory.parahoric_schwartz_vanish_off_translates`, `GlobalTheory.parahoric_schwartz_mem_span_translates` (PR) - argument printed (L8 (b) Steps 3-4).
- `GlobalTheory.T.lattice_coset_translate_mem_of_cover` (SR, 4 declarations) - a class modulo varpi^N M(O) covered by frame translates lies in one of them.
- `GlobalTheory.finsum_char_det_fix_hyperplane_eq_zero` (SR) - sum of a non-trivial character over a group.
- `GlobalTheory.ParahoricPure.mem_span_sum` (PR) - argument printed (L8 (c)).
- `GlobalTheory.T.localHeisenbergSpan_preserves_type_relations`, `GlobalTheory.T.cmPlaceOperator_preserves_type_averages_shape` (SR) - commutation of local and away-from-v operators (argument printed in L9 Step 1).
- `GlobalTheory.T.splitPlace_invariantForms_separate_thetaFunctions` (SR) - separation by invariant forms (Schroedinger model).
- `GlobalTheory.T.thetaFunction_level_and_schrodinger_bounded_support`, `GlobalTheory.DownLift.GenTwist.om_form`, `GlobalTheory.DownLift.SplitGen.invForm_om` (SR) - Schwartz bounds and the Weil action on coefficient functions.
- `GlobalTheory.DownLift.SplitGen.off_levels`, `GlobalTheory.T.typePrime_fixedThetaVector_schrodinger_indicator`, `GlobalTheory.T.productDatumTheta_hasShape_adjoint_place`, `GlobalTheory.VacGood.fock_vacua_good` (SR) - shape of the test vector at v (theta-pair laws).
- `GlobalTheory.DownLift.GenFinite.Inert.rel_transfer_at`, `GlobalTheory.T.thetaShapeRelation_drop_splitPlace`, `GlobalTheory.DownLift.GenSplit.relOff_drop`, `GlobalTheory.DownLift.SplitGen.likeOff_drop` (SR) - argument printed (L9 Step 3).
- `GlobalTheory.T.exists_localTranslatesSpan_prescribedCoefficient`, `GlobalTheory.T.thetaFunction_mem_span_of_coefficientSpan` (SR) - argument printed ((S3)).
- `GlobalTheory.T.schrodingerFunction_invariant_typePrime`, `GlobalTheory.T.schrodinger_hyperplane_averages_vanish` (SR) - level type and cleanness read on coefficient functions (character bookkeeping).
- `GlobalTheory.DownLift.GenSplit.piece` (PR), `GlobalTheory.DownLift.GenTwist.cross_law` (SR), `GlobalTheory.DownLift.SplitGen.mem_span_vacGen` (PR) - case assemblies.
- `GlobalTheory.VacFixInert.vacFix_of_inert` (SR), `GlobalTheory.DownLift.GenFinite.Inert.exists_pair` (SR), `GlobalTheory.DownLift.GenFinite.Inert.exists_ext` (SR), `GlobalTheory.Hk3.howe_on_span` (SR), `GlobalTheory.DownLift.GenFinite.Inert.howe_killed` (PR) - inert case; the argument is printed (L9 Step 4 (D)).
- `GlobalTheory.T.exists_places_thetaFunction_fixedVectorShape` (PR via `exists_likeOff`, `exists_rel_off`) - existence of the finite place set.
- `GlobalTheory.T.centralIdempotent_mul_mirabolicDetAverage_eq_zero`, `GlobalTheory.T.trace_mirabolicDetCharacterAverage_vector_indep`, `GlobalTheory.T.trace_mirabolicDetAverage_eq_harishChandraRestriction`, `GlobalTheory.T.exists_irr_harishChandraInduction_thetaInv_det` (SR) - Steps 1-4 of L11, arguments printed.
- `GlobalTheory.GLq.IpCuspProd.ip_hcL_cusp` (SR, 17 declarations) - classical Mackey formula for cuspidal data, proved in the Lean.
- `GlobalTheory.T.detCharacterLabel_root_of_harishChandraConstituent` (PR via `GLq.DetRoot.root_of_hc_det`) - argument printed (L11 Step 5).
- `GlobalTheory.T.mirabolicAverage_eq_coeff_singlePlaceElement`, `GlobalTheory.T.levelCharacter_teichmullerLabel_of_goodTypes`, `GlobalTheory.T.convolution_singleFactor_goodProjector_eq_zero` (SR) - transport through (G2)(record) and (G5).

## EDITORIAL, 2 DEC 2026

Appendix A citations (job ED6_a):
- `res:A.5.20` cited at (LZ), inert case, in the proof of `res:P6.S4.R05.L1` (replacing the Piatetski-Shapiro--Rallis / Li references and "it has no entry in Appendix A"), with chi^{-1} in place of chi. Convergence: for c(1) != 0, (PB) gives |alpha_i|^{+-1} <= (Nw)^{rk A'/2} = q^n, so |y alpha_i^{+-1}| <= q^{n - (2 Re s + 1)} < 1 for Re s > rk A' = n; the L/d form needs chi(varpi) = (-1)^b, which the parity condition gives at an inert place (eta_v(varpi) = -1).
- `res:A.7.7` cited at (PB) for the zonal spherical function at a split place (normalisation of T_s and of the Satake multiset as in A.7.6).
- `res:A.5.25` cited in the proof of `res:P6.S4.R05.L4` (iii), split case (Rallis reference replaced): triangularity with non-zero diagonal coefficients, in the normalisation of the entry; the formalization's own normalisation (`GlobalTheory.Hk3.SplitMatch.match_split`) is not decoded, as the entry says.
- `res:A.5.21` (c) cited in Step (b) of the proof of `res:P6.S4.R05.L5` (i), at each real place (Kashiwara--Vergne/Howe references shortened); same Lean declaration `GlobalTheory.T.equivariant_bilinearForms_vanish_of_io_generation_real`.
- `res:A.7.11` (a) and `res:A.7.13` (e) cited in the proof of `res:P6.S4.R05.L11` (e(f) as a sum of central idempotents); `res:A.7.13` (d) at Step 5 (Mackey formula for cuspidal data) and (a)--(d) in the closing paragraph (Digne--Michel / Zelevinsky references dropped). g prime as in the entry.

No requests addressed to this file. No printed statement changed. Build P6_S4_b_ed2: 0 undefined control sequences, 0 multiply defined labels.


## CLOSURE (PASS 3, 2026-12-06)

Ledger remark `res:P6.S4.R05.ledger`: 1 open Ledger remark before (definitional only: real-datum/family-datum/face records, 4 remaining group-law clauses, all 21 model-law clauses, all 11 chain-law clauses, all 7 theta-pair laws including theta-type test vector, and the explicit Fock-model formula of (W3)); 0 open Ledger remarks after. The former `Ledger` remark is converted to a 1-sentence `[Note]` remark retaining `\label{res:P6.S4.R05.ledger}` so cross-file references in `P6_S5_a.tex` (line 487) and `P11_S5_d.tex` (line 544) do not dangle. PR = PROOF-READ (full definition/structure body read via `rhq.py src`), SR = STATEMENT-READ. Build `P6_S4_b_close3`: 35 pages (25 before; +10 pages), 0 undefined control sequences, 0 multiply defined labels, 0 missing characters, 0 non-ASCII characters, pure CRLF line endings preserved, 0 overfull boxes > 10pt in all added/edited lines (8 pre-existing overfull boxes > 10pt in untouched lines 845--945, max 49pt); 101 undefined references, all in `label_index.tsv` except pre-existing `eq:P4S5.stepPar` (defined in `P4_S5.tex`). All 54 Lean names on the `\Lean{...}` lines of `res:P6.S4.R05.D1`--`D3` verified via `rhq.py sig` (54/54 exist).

| item | kind | Lean read | action |
|---|---|---|---|
| (1) Family data, class-sum data, faces, auxiliary building blocks, level-and-twist data, bridge realisations, real data | (4) definition written | `Formalism.IndefR.Links.RealDat` PR (56 fields), `Formalism.IndefR.Links.LevCh` PR (17 fields; `datYt`, `dat0`, `datXt`, `datVt`, `datWp` PR), `Formalism.L2.DIV.FamIn` PR (15 fields), `Formalism.L2.DIV.CSD` PR, `Formalism.IndefR.Links.Face` PR (7 fields), `Formalism.IndefR.Links.CoefA` PR, `Formalism.IndefR.Links.HMod` PR, `Formalism.IndefR.Arith.FormsL` PR, `Formalism.IndefR.Bridge.FamReal` PR, `SideReal` PR, `ClassPres` PR, `ActTie` PR, `HeckeTie` PR, `Formalism.IndefR.Lev.actG0` PR, `IsLevelLift` PR, `Formalism.IndefR.Links.actL` PR, `Formalism.BasicNotions.Ranks.rS` PR (`m / 2 - 1`), `Formalism.HC.HostRaw.condN` PR (`QS * q * d`) | new `res:P6.S4.R05.D1` (complete field-by-field definitions of all objects) |
| (2) Level-and-twist laws (G1) and family laws (G2b) plus (G3)--(G7) assembled into (G) | (4) definition written | `GlobalTheory.LiftRows.Given` PR (6 fields), `GlobalTheory.Hk3.Core` PR (6 fields), `Formalism.IndefR.Links.LevCh.Is` PR (19 fields; `HChar.TrivOn` PR), `Formalism.IndefR.Links.RealDat.IsFam` PR (8 clauses; `Bridge.FamTie`, `CoefTie`, `CoefMapTie`, `SplitOff`, `lamRdef`, `lamLdef`, `cmMax`, `etaAlg` PR), `GlobalTheory.IndefiniteRowSideFullHecke.CommutingLevelOperators.GoodTypes` PR, `Formalism.IndefR.FWT.QGuard` PR, `QHalf` PR, `Formalism.L2.DIV.IsAbsIrrChar` PR, `Formalism.L2.NTheta.lamAt` PR | new `res:P6.S4.R05.D2` ((G1), (G2b), (G3)--(G7) stated in full with exact quantifiers and totality conventions) |
| (3) Four remaining group-law clauses (`grp_red_R`, `grp_red_L`, `grp_levels`, `grp_chiW`) + `grp_record` | (4) definition written | `Formalism.IndefR.Links.RealDat.IsGrp` PR (5 clauses), `grp_red_R` PR, `grp_red_L` PR, `grp_levels` PR (`IsGenericPsi`, `P0`, `PsharpSym`, `IsSymOrd`, `reord`, `unip`, `supHom`, `unipSym`, `symHom` PR), `grp_record` PR, `grp_chiW` PR | new `res:P6.S4.R05.D2` ((G2a)(1)--(5) complete) |
| (4) All 21 model-law clauses (`RealDat.IsModels`) | (4) definition written | `Formalism.IndefR.Links.RealDat.IsModels` PR (21 fields: `models_inf`, `models_vpos`, `models_cX`, `models_cV`, `models_prX`, `models_HX`, `models_HV`, `models_HE`, `models_HW`, `models_gE`, `models_gW`, `models_jX`, `models_jV`, `models_νY`, `models_νY'`, `models_ν0`, `models_νX`, `models_νV`, `models_νW`, `models_BV`, `models_order` PR), `CoefA.Is` PR, `IsDualPair` PR, `HMod.Is` PR, `AdForms` PR, `adInner` PR, `EEat` PR, `Wall` PR, `ipM` PR, `ipAt` PR, `IsMeasFD` PR, `IsMeasDef` PR, `IsMeasLev` PR, `IsMeasLevDef` PR, `IsMeasLevW` PR, `IsMinf` PR, `OmegaDensity` PR, `minfDensity` PR, `AllSome` PR | new `res:P6.S4.R05.D2` (measure-normalisation preamble + (G2c)(1)--(21) complete) |
| (5) All 11 chain-law clauses (`RealDat.IsChain`) | (4) definition written | `Formalism.IndefR.Links.RealDat.IsChain` PR (11 fields: `ωY`, `ωX`, `vY`, `vX`, `ptY`, `ptX`, `ItY`, `ItX`, `ioY`, `ioX`, `Th` PR), `Datum.IsStepVecOf` PR, `IsItW` PR, `Lift.IsChainIo` PR, `Lift.IsIo` PR, `thDn` PR | new `res:P6.S4.R05.D2` ((G2d)(1)--(11) complete) |
| (6) All 7 theta-pair laws (`RealDat.IsThP`), including "test vector of theta type" (`IsThPVecOf`) and `Delta` | (4) definition written | `Formalism.IndefR.Links.RealDat.IsThP` PR (7 fields: `ωP`, `vP`, `pt_theta`, `ioP`, `thF_mem`, `thF`, `thG` PR), `Lift.chrTh` PR, `Datum.IsThPVecOf` PR (`frMapAdj`, `omegaK`, `omegaQ`, `IsIdemSum`, `IsThetaAt`, `IsVacO` PR), `IsIoW` PR, `RealDat.Delta` PR, `Datum.delta` PR, `deltaAt` PR, `minorPlus` PR, `minorMinus` PR, `Links.aPl` PR, `aMi` PR, `Lift.IsThetaP` PR | new `res:P6.S4.R05.D2` ((G2e)(1)--(7) complete) |
| (7) Full Weil representations (W1)--(W3), explicit archimedean Fock-model derivative formula (`RealAtO`), and `RealDat.FullP` | (4) definition written | `Formalism.IndefR.WeilFull.IsWeilFull` PR, `Formalism.IndefR.Links.RealDat.FullP` PR, `Formalism.IndefR.Datum.IsWeilDatumO` PR (11 fields), `Formalism.IndefR.WeilFull.SphInertAtO` PR (`SuppV`, `UnrAtV` PR), `Formalism.IndefR.WeilFull.RealAtO` PR (`Datum.LineAtExists`, `Fock.Sk.PairSetup`, `Datum.IsONBasis`, `HasInfExp`, `lieAt`, `oneP`, `Datum.cplxO`, `Datum.unitMap`, `pureTensorO`, `Fock.Sk.PosF`, `fCoord`, `adX`, `mCoef`, `nCoef`, `quadOp`, `halfTrJ` PR) | new `res:P6.S4.R05.D3` ((W1)--(W3) and fullness (W) stated in full) |

### DELEGATED TO THE FORMALIZATION (new pointers, Pass 3)
None: all additions in Pass 3 are complete definitional unfoldings of standing hypotheses (`res:P6.S4.R05.D1`--`D3`); no proof steps were delegated.


## REFEREE 3 (blind-unfolding audit, 2026-12-06)

Independent blind-unfolding referee pass on `P6_S4_b.tex` (blind notes at `paper/tex/build/scratch_ref3_P6_S4_b/blind_lean_notes.md`, full report at `paper/tex/reviews/closure/P6_S4_b.referee3.md`). All 97 `\Lean` names and all 87 unique `\LeanRef` names verified in the Lean index; all `\cref`/`\ref`/`\eqref` targets verified against `P6_S4_b.tex`, `label_index.tsv`, and `P4_S5.tex` (`eq:P4S5.stepPar`).

### Lean declarations read and repairs made
- **`res:P6.S4.R05.D1`** (`Formalism.IndefR.Links.RealDat`, `LevCh`, `FamIn`, `CSD`, `Face`, `CoefA`, `HMod`, `Arith.FormsL`, `Bridge.FamReal`, `SideReal`, `SideRealG`, `ClassPres`, `ActTie`, `HeckeTie`, `IsReps`, `stab`, `stabK`, `IsDC`, `dcOp`, `g0Act`, `Links.isTEnv`, `Mult.MMap`, `Links.levEnvOf` — all PROOF-READ as definitions):
  - Fixed triple symbol clash on $\Sigma$ by renaming real-place set to $\Sigma_\infty$ across D1--D3.
  - Corrected `MMap` in D1(f) from "multilinear maps on $\mathrm{Sm}(M)$" to multilinear maps $\prod_{\tau\in\Sigma_\infty} H^\infty_\tau \to (\U(V)(\A)\to\C)$.
  - Changed `CSD.pair` from "hermitian pairing" to "sesquilinear pairing" in D1(a); made $\alpha_{\rm f}^{-1}$ and left-coset representatives $J\,\mathrm{hx}\,J/J$ explicit in D1(e)(iii).
- **`res:P6.S4.R05.D2`** (`GlobalTheory.LiftRows.Given`, `Hk3.Core`, `LevCh.Is`, `RealDat.IsGrp`, `IsFam`, `IsModels`, `IsChain`, `IsThP`, `IsDualPair`, `IsIoW`, `IsItW`, `Lift.IsThetaP`, `IsChainIo`, `IsIo`, `Datum.IsThPVecOf`, `IsStepVecOf`, `RealDat.Delta`, `Datum.delta`, `deltaAt`, `minorPlus`, `minorMinus`, `Links.aPl`, `aMi`, `Lev.IsMeasFD`, `Links.IsMeasDef`, `Lev.IsMeasLevW`, `OmegaDensity`, `minfDensity`, `Bridge.FamTie`, `CoefTie`, `CoefMapTie`, `rhoV`, `rhoVr`, `GoodTypes`, `FWT.QGuard`, `QHalf`, `IsAbsIrrChar`, `lamAt`, `lowT`, `lowKSub`, `Mult.IsMultIP`, `IsBaseFrame`, `P0`, `PsharpSym`, `IsSymOrd`, `reord` — all PROOF-READ as definitions):
  - Corrected `lowT` misstated as "lowest-weight vectors/tensors" in (G2e)(4),(6) to "lowest $K$-type vectors/tensors".
  - Added integrability (`IntegrableOn`) to the definition of $\langle T,T'\rangle_{\mathrm{Mult}}$ (`IsMultIP`) in (G2c)(8).
  - Renamed $\Sigma\to\Sigma_\infty$ throughout D2; made lattice inclusions $(g_0g_1)^c L_0\subseteq\Lambda_{Y,\ell}$ and $(g_0g_1)^c\Lambda_{Y,\ell}\subseteq L_0$ explicit in (G1)(v).
- **`res:P6.S4.R05.D3`** (`Formalism.IndefR.WeilFull.IsWeilFull`, `RealDat.FullP`, `Datum.IsWeilDatumO`, `WeilFull.SphInertAtO`, `RealAtO`, `SuppV`, `UnrAtV`, `Fock.Sk.PairSetup`, `PosF`, `fCoord`, `adX`, `mCoef`, `nCoef`, `quadOp`, `halfTrJ`, `Datum.LineAtExists`, `IsFockVacAt`, `splitFacO`, `HasInfExp`, `ResEta`, `IsStdChar`, `cplxO`, `unitMap`, `IsCartanInv`, `IsONBasis`, `IsLatVac`, `IsThetaFunO`, `IsLineAt`, `actO` — all PROOF-READ as definitions):
  - Renamed $\Sigma\to\Sigma_\infty$ in (W3).
  - Removed extraneous "covolume-one" restriction from `om_unit` and made the positive real scalar $r>0$ explicit in `om_split` in (W1).
  - Clarified in (W3) that `IsFockVacAt` requires $\mathrm{an}_\tau(z)\phi=0$ for all $z$ without requiring $\phi\ne0$.
- **`res:P6.S4.R05.L4`** (`GlobalTheory.DownLift.Params.paramsEx` PROOF-READ, `T.downwardThetaLift_eigenform_is_eigenform` / `DownEigen.downEig` PROOF-READ, `T.unramifiedThetaCorrespondence_all_goodPrimes` / `UnrAll.unrCorr_all` PROOF-READ, `DownInert.unrCorr_inert` PROOF-READ, `SplitCorr.unrCorr_split` PROOF-READ):
  - Fixed missing hypothesis in L4: added `(iii)` to the scope of Howe's lemma (`GlobalTheory.Hk3.HoweUnram`, `res:P4.S5.R01`~(a)). Verified downstream callers (`res:P6.S4.R05`, `res:P6.S4.R05.L7`) require no proof repair.
- **`res:P6.S4.R05.L9` and `res:P6.S4.R05.L10`** (`T.local_generation_thetaFun_at_type_prime`, `localGeneration_thetaFunctions_twistPlace`, `thetaFunction_localGeneration_splitPlaceOffLevels`, `thetaFunction_local_generation_inertPlace_offLevel` STATEMENT-READ; `T.thetaFunction_levelType_mem_span_translates`, `DownLift.GenFinite.gen_of_type_clean`, `mem_span_gen_of_step` PROOF-READ; `Over`, `TypeIn`, `CleanIn`, `LikeOff`, `StepGen`, `dropPl`, `TypeVec`, `Clean`, `Gen`, `SuppIn`, `OffPl`, `IsLifts`, `avgW` PROOF-READ as definitions):
  - Fixed symbol clash by renaming the finite set of finite places of $\Ep$ from $\Sigma$ to $\Sigma_{\rm f}$ in the preamble before L8, L9 statement/proof, and L10 proof.
  - Defined $\chi^{\rm lev}=\chi_J$, $\chi'=\chi_{Q_{\rm env}}$, and parahoric lifts $\kappa_g\in Q_{\rm env}$ before L9 (removing the forward reference to the proof of L5(ii)) and recalled them explicitly in L10's statement; fixed $u_v=0$ ($v\in\Sigma_{\rm f}$) and $u_{v'}=0$ ($v'\in\Sigma_{\rm f}\smallsetminus\{v\}$).
- **`res:P6.S4.R05.L3`, `L5`, `L6`, `R05`, `ledger`** (`Core.Rk.NonVanAt.nonVan_of_downNe`, `GenReal.genInf`, `DownLift.GenFinite.genFin`, `GoodLift.goodMem_of_given`, `GoodTypeNoChi.goodNoChi`, `DownLift.typeNZ_of_nonVan_gen`, `Core.Rk.LiftOnto.liftInj_nonVan_typeNZ_of_hypotheses_alt`, `DownLift.liftRows_injective_and_typeProperties_of_nonvanishing`, `DownLift.Sat.saturated`, `DownLift.AtReal.lift_splits_locally` — all PROOF-READ):
  - Statements verified EXACT; fixed "lowest-weight tensor" $\to$ "lowest $K$-type tensor" in L5(i) proof line 853; confirmed 0 open Ledger remarks remain and no cross-file references to `res:P6.S4.R05.ledger` dangle.

### Final build verification
`build_section.py "E:/Riemann Hypothesis/paper/tex/sections/P6_S4_b.tex" --name P6_S4_b_g`: OK, 35 pages, 0 undefined control sequences, 0 multiply defined labels, 0 `"Missing character"` lines in `main.log`, 0 non-ASCII bytes, pure CRLF (1056 CRLF, 0 LF-only), 8 pre-existing overfull boxes > 10pt (0 new).

## REFEREE 4 (independent referee of the third pass, 2026-12-09)

Report: `paper/tex/reviews/closure/P6_S4_b.referee4.md`. Blind unfolding notes: `paper/tex/build/scratch_ref4_P6_S4_b/` (`d1_src*.txt`, `d2_src*.txt`, `d3_src.txt`); file before this pass: `scratch_ref4_P6_S4_b/P6_S4_b.before_ref4.tex`.

### Lean declarations read and changes made

- **`res:P6.S4.R05.D1`** (DEVIATION, corrected). STATEMENT-READ: `Formalism.IndefR.Links.RealDat`, `Links.LevCh` (+ `LevCh.datYt`, `dat0`, `datXt`, `datVt`, `datWp`, `triv`, `mu`), `IndefR.Lev.datY`, `Lev.Frm`, `Lev.flagL`, `Lev.flag1L`, `Lev.levG`, `Lev.levChi`, `Lev.IsLevelLift`, `Links.levEnv`, `Links.levEnvOf`, `Links.isTEnv`, `Links.isLocEnv`, `Links.IsHeckeAt`, `L2.DIV.FamIn`, `L2.DIV.CSD`, `CSD.Forms`, `Links.Face`, `Links.Face.lvl`, `Links.CoefA`, `CoefA.ext`, `CoefA.coef`, `Links.HMod`, `Arith.FormsL`, `Bridge.FamReal`, `Bridge.SideReal`, `Bridge.SideRealG`, `Bridge.envOf`, `Bridge.ClassPres`, `ClassPres.ext`, `Bridge.IsReps`, `Bridge.stab`, `Bridge.stabK`, `Bridge.ActTie`, `Bridge.g0Act`, `Bridge.HeckeTie`, `Bridge.dcOp`, `L2.DIV.parLev`, `L2.DIV.lev`, `L2.DIV.rTup`, `Links.sgAt`, `Links.parAt`, `Lift.tup`, `Lift.chrStep`, `Lift.chrTh`. Change: in (b), cross-references for the face components (`res:P13.S1.R03`, `res:P14.S4.D07a`) and the remark that they are unused in the section.
- **`res:P6.S4.R05.D2`** (DEVIATION, corrected). STATEMENT-READ: `GlobalTheory.LiftRows.Given`, `Hk3.Core`, `LevCh.Is`, `Links.ChrEq`, `L2.Host.HChar.TrivOn`, `HChar.TameAt`, `HostRaw.condN`, `Lev.IsTwistPlaces`, `Links.IsSDFrame`, `Lev.IsBaseFrame`, `RealDat.IsGrp` (`grp_red_R`, `grp_red_L`, `grp_levels`, `grp_record`, `grp_chiW`), `Links.IsSymOrd`, `Links.reord`, `RealDat.levR`, `Links.levPOf`, `L2.DIV.IsGenericPsi`, `L2.DIV.P0`, `L2.DIV.PsharpSym`, `unip`, `unipSym`, `unipCol`, `supEdge`, `symEdge`, `supHom`, `symHom`, `edgeHom`, `LevelP.ofLocal`, `RealDat.IsFam` (8 clauses), `Bridge.FamTie`, `Bridge.CoefMapTie`, `Bridge.CoefTie`, `L2.Host.etaAlg`, `HChar.valTw`, `RealDat.IsModels` (21 clauses), `Links.IsDualPair`, `CoefA.Is`, `HMod.Is`, `Bridge.AdForms`, `Bridge.adInner`, `RealDat.EEat`, `RealDat.Wall`, `RealDat.e0`, `RealDat.eC`, `RealDat.eWf`, `Mult.ipM`, `Mult.IsMultIP`, `Links.ipAt`, `Lev.IsMeasFD`, `Links.IsMeasDef`, `Lev.IsMeasLevDef`, `Lev.IsMeasLevW`, `Lev.IsMeasLev`, `Lev.IsMinf`, `GenusMassVolumes.AllSome`, `BasicNotions.OmegaDensity`, `L2.Theta.minfDensity`, `Datum.IsONBasis`, `RealDat.IsChain` (11 clauses), `Lift.IsChainIo`, `Lift.IsIo`, `RealDat.thDn`, `RealDat.IsThP` (7 clauses), `Datum.IsThPVecOf`, `Datum.IsIdemSum`, `Datum.frMapAdj`, `Datum.omegaK`, `Datum.omegaQ`, `Datum.IsHalf`, `Datum.IsThetaAt`, `Datum.IsVacO`, `Links.IsIoW`, `RealDat.Delta`, `Datum.delta`, `Datum.deltaAt`, `Datum.minorPlus`, `Datum.minorMinus`, `Links.aPl`, `Links.aMi`, `Lift.IsThetaP`, `FWT.QGuard`, `FWT.QHalf`, `CommutingLevelOperators.GoodTypes`, `L2.DIV.IsAbsIrrChar`, `L2.NTheta.lamAt`, `L2.Theta.IsInfFam`, `BasicNotions.Ranks`. Not unfolded (NOT CHECKED below the printed level): `lamRdef`, `lamLdef`, `labLL`, `rhoV`, `pairV`, `nabAt`, `delAt`, `hLat`, `IsStepVecOf`, `IsVacuum`, `IsPlaceModel`. Change: in (G2e)(4), `e_j(\tau)` defined as the j-th entry of the component **e**(τ) of the Harish-Chandra parameter (it is `(D.hc τ).e i` in `aPl`, `aMi`), distinguished from the embedding `e_j`.
- **`res:P6.S4.R05.D3`** (EXACT). STATEMENT-READ: `WeilFull.IsWeilFull`, `Datum.IsWeilDatumO`, `Datum.actO`, `Datum.splitFacO`, `WeilFull.SphInertAtO`, `WeilFull.SuppV`, `WeilFull.UnrAtV`, `WeilFull.RealAtO`, `Datum.LineAtExists`, `Fock.Sk.PairSetup`, `Datum.IsCartanInv`, `Datum.cplxO`, `Datum.unitMap`, `Fock.Sk.PosF`, `fCoord`, `adX`, `mCoef`, `nCoef`, `quadOp`, `halfTrJ`, `L2.Theta.HasInfExp`, `L2.Theta.oneP`, `Datum.IsFockVacAt`, `RealDat.FullP`. No change.
- **`res:P6.S4.R05.L4`** (statement EXACT; proof SOUND, minor remark only). STATEMENT-READ: `DownLift.Params.paramsEx`, `T.downwardThetaLift_eigenform_is_eigenform`, `T.unramifiedThetaCorrespondence_all_goodPrimes`, `DownInert.unrCorr_inert`, `SplitCorr.unrCorr_split`, `DownLift.ParamsEx`, `DownLift.DownEig`, `DownLift.UnrCorr`, `Hk3.IsOpsV`, `DownLift.IsEigV`, `LFun.IsSysParamD`, `LFun.IsSysParamOff`, `LFun.IsSysParam`, `LabelSettingScalars.badPl`, `DownLift.partW`, `Mult.partFull`, `Mult.Mult`, `Mult.IsMultMap`, `Hk3.Good`, `DownLift.valV`, `valW`, `chiV`, `chiW`, `LFun.val`, `DownLift.str`, `Params.exists_param_definite`, `CuspDecay.bounded_of_cuspForm`, `T.exists_satake_parameters_bounded_eigenfunction`, `LiftRows.spanP_of_given`, `Eqv.Act.SpanP`, `LowTypeDetermined.eq_zero_of_lowT`. PROOF-READ: `Params.paramsW`, `DownEigen.downEig`, `DownEigen.thF_match'`, `DownEigen.scalar_of_split'`. No change.
- **`res:P6.S4.R05.L5`** (proof REPAIRED; blocker in (iii), major in (i) Step (b), minor citations). PROOF-READ: `GenRealFock.gen`, `GenRealFock.exists_bilin`, `GenByIo.forms_vanish_of_io`, `GenReal.downInt_lie`, `Chain.LiftReg.tame_dOmT` (statement), `RapidDecayLift.dOmT`, `Sobolev₂.downInt_sobolev_cont`, `KernelSeminorm.thetaGrowth` (statement), `ThetaKernelGrowth.ThetaGrowth`, `ThetaKernelGrowth.KernelBound`, `GoodLift.thF_translate_low`, `VecInv.omega_lifts_vP`, `VecInv.om_lifts`, `VecInv.om_vec`, `VecInv.levChi_flag_V`. STATEMENT-READ: `T.equivariant_bilinearForms_vanish_of_io_generation_real` (dom 318), `T.realFockThetaLift_vanishing_of_generating_vectors` (dom 339), `T.thetaLift_vanishing_preserved_by_realLieDerivative`, `T.downward_theta_integral_sobolev_continuous`, `T.thetaFunction_fixedFinitePart_sobolevLimit_fockVectors`, `T.integrableOn_downwardThetaLift_integrand`, `T.weilAction_liftPair_stepVector_invLevelChar`, `GoodLift.liftsW_of_core`, `ThetaProjEquiv.thF_shift_core`, `ThetaProjEquiv.finiteGroup_acts_by_lift_translation_principalType`, `Links.actL`, `T.weil_latticeVacuum_stabilizer_splitting_characters`, `T.weilAction_schrodingerModel_finiteIdempotent`, `T.adjointHalfDatum_stabilizerPair_move`. Changes: (iii) now states and sketches the joint level equivariance Weil(κ_g,κ'_g)φ° = χ'(κ_g)^{-1}φ° (pointer `weilAction_liftPair_stepVector_invLevelChar`), the W-side lifts and act^W as right translation (pointers `liftsW_of_core`, `finiteGroup_acts_by_lift_translation_principalType`), and the change-of-variables computation giving θ_F(y_g)(v)(x) = θ_F(y)(v)(xκ'_g) (pointers `thF_shift_core`, `thF_translate_low`); (i) Step (b) now justifies differentiation under the integral (pointers `tame_dOmT`, `thetaLift_vanishing_preserved_by_realLieDerivative`); growth bound cited to `res:A.5.19` with `thetaGrowth`; density cited to `res:A.5.17` (a), (b); `\sloppy` at the start of the proof (removes all overfull boxes of the file).
- **`res:P6.S4.R05.L9`** (statement EXACT; proof SOUND, minor fix). STATEMENT-READ: the four case roots, `GenFinite.Over`, `TypeIn`, `CleanIn`, `LikeOff`, `StepGen`, `dropPl`, `avgW`, `IsLifts`, `OffPl`, `SuppIn`, `DownLift.mirC`, `MirAvg.mirSet`, `Datum.IsIdemSum`. PROOF-READ: `GenSplit.gen_at_type_prime`. Change: Step 2 now says why the places below P_g ∪ Q_μ split (𝔢𝔢̄ = 0 in (G2e)(2)).
- **`res:P6.S4.R05.L10`** (DEVIATION, corrected; proof SOUND). STATEMENT-READ: `T.thetaFunction_levelType_mem_span_translates`, `GenFinite.TypeVec`, `GenFinite.Clean`, `GenFinite.Gen`, `DownLift.FinLike`, `T.exists_places_thetaFunction_fixedVectorShape`. PROOF-READ: `GenFinite.gen_of_type_clean`, `GenFinite.mem_span_gen_of_step`, `GenFinite.finLike_of_likeOff_empty`. Change: "level type" defined in the statement (Weil(κ,1)φ = χ^lev(κ)^{-1}φ for all κ ∈ J).
- **`res:P6.S4.R05.ledger`** (`[Note]`; WRONG before repair: its completeness claim failed at L5 (iii) and (i) Step (b)); accurate after the L5 repair; text unchanged. No remark titled Ledger before or after; nothing restored.

### Build
`build_section.py "E:/Riemann Hypothesis/paper/tex/sections/P6_S4_b.tex" --name P6_S4_b_ref4`: OK, 36 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt; 106 undefined references, all in `label_index.tsv` except the pre-existing `eq:P4S5.stepPar` of `P4_S5.tex`; pure CRLF, ASCII only.
