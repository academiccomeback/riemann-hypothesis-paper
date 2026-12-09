# Statement audit, batch CL6_c (results changed or added by the closing editors, 30 Nov 2026)

Scope: the 46 labels listed in the batch (P6_S4_b, P6_S5_a, P6_S6_b, P6_S6_c, P6_S6_f, P6_S7_b, P6_S7_c), checked as they now
stand against the first Lean root of their `\Lean` line, unfolded through the structures they use. Closure reports read:
`reviews/closure/<key>.closure.md`. Results changed "by definition only" were checked through the changed definitions.

Result: 44 EXACT, 2 DEVIATION, 0 WRONG. Two statements corrected (`res:P6.S6.R10b.D1`, `res:P6.S7.R13.L5`), neither needing proof
repair. Builds: `P6_S6_b_audit` (27 pages, 0 undefined control sequences, 84 undefined references to other files) and
`P6_S7_b_audit` (25 pages, 0 undefined control sequences, 78 undefined references to other files).

## Table

| id | first Lean root | verdict | what differed | change |
|---|---|---|---|---|
| P6.S4.R05 | `GlobalTheory.T.liftInj_and_nonVan_typeNZ_of_given` | EXACT | Changed only through definitions. "Has a string" = `DownLift.HasString`: `IsSysParamD (badPl R t) (Vc i).rank s B` and `B w = B' + str (Nw) (valV w) t`, with ‖a‖ ≤ Nw^((r-1)/2) on B'. "Satake family" = `LFun.IsSysParamOff`/`IsSysParam`: split case c(1^j 0^(n-j)) = `satEig (qV E w) n B j` = Nw^(j(n-j)/2) e_j(B); inert case B = `bcParam n α`, double-coset eigenvalues `SatU ϖ (qV F v) … α`. Restrictions χ_W → η^(r+t), χ_V → η^r = `IsWeilDatumO.resS/resT` with (S,T) = (Vc,Wc), (χS,χT) = (chiW,chiV) in `RealDat.FullP`. All agree. | none |
| P6.S4.R05.L3 | `GlobalTheory.T.thetaLift_nonvanishing_onString_of_definiteDown` | EXACT | as above (`NonVan` uses `HasString`) | none |
| P6.S4.R05.L4 | `GlobalTheory.DownLift.Params.paramsEx` | EXACT | (i),(ii) = `ParamsEx`; (iv) = `UnrCorr`: B w = B'w·valV·valW⁻¹ + str(Nw, valV w, t) | none |
| P6.S4.R05.L6 | `GlobalTheory.DownLift.typeNZ_of_nonVan_gen` | EXACT | definitions as above | none |
| P6.S4.R05.L7 | `GlobalTheory.LiftInjProof.hasString_of_lift` | EXACT | definitions as above | none |
| P6.S5.R05 | `GlobalTheory.T.realDatumNormShrink_of_scalarHypotheses` | EXACT | "realisation datum" = `RealDat`, "(G)" = `LiftRows.Given` (core = (G1)+(G2) with the six groups lev, grp, fam, models, chain, thP; params, irr, types, guard, gapR = (G3)-(G7)) | none |
| P6.S5.R06 | `GlobalTheory.T.thetaChainStep_positive_scalar_standingHypotheses` | EXACT (stronger) | same identification; the root's hypothesis `D.host.ccK = ⊤` is dropped, correctly: `Core.Rk.ScalarsRow.scalars_of_heckeFormNS` gives `Scalars R` from `Given` alone (the statement says so) | none |
| P6.S5.R07.L1 | `GlobalTheory.ChainScalar.inner_adjoint` | EXACT | hypotheses `IsModels`, `chain_Th` implied by (G); `SchurAll` from A.6.3 | none |
| P6.S5.R07 | `GlobalTheory.T.thetaLift_adjoint_scalarFormula_injective` | EXACT (stronger) | same identification; `ccK = ⊤` dropped (used only through R06's root, replaceable as above; `UpInjRow.upInj` uses it nowhere else), `Sb = Pg` unused (`_hSb`) | none |
| P6.S6.R10b.D1 | `GlobalTheory.IndefiniteRowSideFullHecke.CuspAlongSmoothLifts.IsCuspOfType` | DEVIATION | heis, level, action, theta kernel agree with `heisO` (ψ(symplOH) with symplOH = ½ symplO), `actO` (h·x·g⁻¹), `IsThetaFunO`, `thetaKO`; listed axioms = `om_pres`, `om_aut`, `om_cont`, `om_heis`, `om_unit`. The list of unused axioms omitted `IsWeilDatumO.resS/resT` (restrictions of the two characters to A^×), so the printed notion was more general than Lean's | restriction axioms added to the list of unused axioms |
| P6.S6.R10b.L4 | `GlobalTheory.KernelSeminorm.thetaGrowth` | EXACT | `kernelBound`: exponents A = 2·dim RW, d = dim RW = 2[F⁺:Q] n_S n_T; quantifiers ψ, θ, ∀U ∃C, ∀ Weil datum, covolume-one pair, theta fn of level U, g, h; finiteness = `sobO_ne_top` (needs only std ψ, implied by a Weil datum) | none |
| P6.S6.R10b.L5 | `GlobalTheory.FockDensity.fockDense` | EXACT | = `ChainFr.FockDense` (frames `Fr`, `fockSpan`, `thetaLevel`) | none |
| P6.S6.R10b.L6 | `GlobalTheory.Mem.Lift.IsKerSys.lift` | EXACT | (K1)-(K6) = `IsKerSys` fields cont, left, level, growth, derV/derW, cap; (a) needs `CuspRapidDecay`, `IsQuot`, `IsCuspForm`; (b) `isKerSys_thKer` from `isWeak_of_datum`, `OmCont` | none |
| P6.S6.R10b.L7 | `GlobalTheory.T.automorphicForm_uniformLimit_discreteSeries_series` | EXACT | σ_S-part = `finPartOfType`, local uniform limit = `HasTypeAt`; (b) `cusp_value_has_prescribed_type`; (c) `ColTypeLift.isTypeAt_sum` (no inputs, any θ) | none |
| P6.S6.R10b.L8 | `GlobalTheory.CuspPureApprox.exists_sum_approx_pure_cusp_form` | EXACT | `RowBase`, `G.Is`, i,j ≤ m, weight quotHeight^a | none |
| P6.S6.R10b.L9 | `GlobalTheory.T.definite_unitary_cuspidal_decomposition` | EXACT | (b) = `smooth_of_theta_lift_finite_sum` (LiftsCuspidal, Sizes, RowBase, G.Is, integrability hypothesis) | none |
| P6.S6.R10c | `GlobalTheory.RowTest.sumRatK_of_sumOKK` | EXACT | notation only (𝗎 for elements of H_E, as in R10a's ConvK) | none |
| P6.S6.R16.L1 | `GlobalTheory.T.heisenberg_sup_sobolev_seminorm_theta_laws` | EXACT | sob_N = `supSob`; Lean gives ∂ along one-place directions; a general archimedean direction is a sum of those (cross phase vanishes to first order), as the proof says. (b) = `heisenbergTranslate_theta_continuous_differentiable_sobolev` | none |
| P6.S6.R16.L2 | `GlobalTheory.T.sobolevBoundedThetaForm_matrixCoeff_smooth` | EXACT | Sobolev-bounded form = `Unf.IsSobForm`; (b) = `theta_of_heisenberg_intertwiner_bounded_at_zero` | none |
| P6.S6.R16.L3 | `GlobalTheory.WeilSupBound.exists_sup_bound` | EXACT | (b) `deriv_bound` uses the Heisenberg derivative (`dv` = `hD` = `dLine`); norm on directions differs from \|·\|_∞ only by a constant; (c) `sup_words_growth` with `Grow.height`; (d) `exists_level_multiple` (actO g⁻¹ h⁻¹ = h⁻¹·u·g) | none |
| P6.S6.R16.L4 | `GlobalTheory.T.weilDatum_theta_jointlyContinuous` | EXACT | `Unf.JointCont`; (b) `om_rat_mul` | none |
| P6.S6.R16.L5 | `GlobalTheory.T.mixedCoordinate_thetaFun_le_schwartz_majorant_level` | EXACT (stronger in (c)) | maj = `Unf.maj` (`InBox`, `realSize`); (c) Lean quantifies ∀ν_U ∃N, the paper ∃N ∀ν_U: true since unit data are Haar measures (unique up to scalar) and the printed proof gives N from ρ and [E:Q] only; (d) `mixS_tsum_le`, `mixed_abs_growth` | none |
| P6.S6.R16.L6 | `GlobalTheory.CommInt.om_integral_comm` | EXACT | second countable, Borel, s-finite, β ∈ L¹ | none |
| P6.S6.R17.L6 | `GlobalTheory.T.thetaTermSeries_summable_moderateGrowth_uniform` | EXACT | bound (height V g · quotHeight W h)^A = (‖g‖ ht(h))^A; needs ω' (provided by the notation paragraph) | none |
| P6.S6.R18.L1 | `GlobalTheory.T.besselToJacobiFlatSchwartz_equivariant` | EXACT | `opA` = `jacT` (e(c_T)·H(p_T)) ∘ ω₀(1,h'); `psiFlag` = e_N | none |
| P6.S6.R25 | `GlobalTheory.SeeSaw.Comm` | EXACT | (com) = `Comm.Is` with `DefSp.Is` (SigOK, CoCpt, IsCartanInv with s = ±1, IsONBasis, IsSelfDualC), `ItSpans`; (tup) = `Tup.Is` (CC ≤ `MultT θ M J χ`, `KerDat.Is` with `IsVacO` = theta + `IsLatVac` + Fock vacuum + norm 1); real bi-vacuum = `IsBiVac` + `IsBiSmooth` (`Comm.IsReal`); (ValX) via `Iter2` | none |
| P6.S6.R42a.L9 | `GlobalTheory.T.finitePart_mem_level_of_thetaDatum_ne_zero` | EXACT (stronger) | Lean: the function h_fin; paper: any Φ with the support property (h_fin has it: `omegaG` includes `LowZero`); proof uses only `datum_spec`'s consequences; e ē = 0 is part of `IsIdemSum` | none |
| P6.S6.R42a.L10 | `GlobalTheory.T.heisenberg_fix_and_kill_theta_off_support_move` | EXACT | `IsSBHalf`, `IsThetaAt` (= AllSome place models) | none |
| P6.S6.R42a.L1 | `GlobalTheory.ChainOnto.CoefSupp` | EXACT (stronger) | `CoefSupp` sits inside `ForStep`, which assumes the node gap; the paper drops it, correctly (`CoefSuppPf.coefSupp` binds it as `_hgap`, unused) | none |
| P6.S6.R42a.L11 | `GlobalTheory.T.fockCoefficient_realPlace_two_vacua` | EXACT | `ipTh` = ∫ F·conj F' (paper's convention); statement agrees. Proof Step 1 still open (pre-existing Ledger, not a statement matter) | none |
| P6.S6.R42a.L12 | `GlobalTheory.T.thetaInner_fockProduct_eq_prod_realPlaces` | EXACT | `IsVacVec` = theta, ≠ 0, Fock vacuum at every τ | none |
| P6.S6.R42a.L13 | `GlobalTheory.T.realMatrixCoeff_fockVectors_le_doublingHeight_pow` | EXACT | majorant `IsMaj` + adaptedness, exponent W.rank/2 | none |
| P6.S6.R42a.L14 | `GlobalTheory.ChainOnto.RealZeta` | EXACT | `RealZeta` (inside `ForStep`: node gap); ∫z ≠ 0 forces integrability; root theorem `thetaChain_realZeta_nonvanishing : HarishChandraModules → ArchOnRecord D → RealZeta D`, `ArchOnRecord` supplied by P6.S3.R03 (b) as cited | none |
| P6.S6.R42a.L4 | `GlobalTheory.ChainOnto.ZetaNe` | EXACT | `ZetaNe` (node gap via `ForStep`); hypotheses of `zetaNe_of_real` (MetEx, LevFacts, LevelLaw, CoefSupp, RealZeta) supplied by the cited P6.S3.R02, P6.S3.R05, L1, L14 | none |
| P6.S6.R42a.L5 | `GlobalTheory.ChainOnto.UpNe` | EXACT | `UpNe` with `IsPar`, `LNe`; inputs = those of P4.S4.R03 (A.5.1-A.5.5, A.5.8, A.6.3) + A.6.2 | none |
| P6.S6.R42a.L7 | `GlobalTheory.ChainOnto.StepUp` | EXACT | `StepUp` (IsMet on s, s'; parameter stepPar) | none |
| P6.S6.R42a | `GlobalTheory.ChainOnto.OntoAll` | EXACT | (iv) `OntoAll`, (iii) `ChainUp`; inputs of `ontoAll_of_theta_doubling` ⊆ printed list (A.5.2, A.5.3 extra, inherited from P4.S4.R03; harmless) | none |
| P6.S6.R43a | `Formalism.MainNotions.S.AutInst` | EXACT | (C12) = `MeasG.IsTextNorm` (Haar on G(A), G_∞, G_f, G(F_v), stabilisers of 2r_S+2 vectors; split product) and `MeasW.IsTextNorm` (H, N over A, A_∞, A_f; S_f, S(F_v); split products; μ_Sf = image of μ_Nf × μ_Hf), both fields of `HidaSetting` (`measG_norm`, `measW_norm`) | none |
| P6.S7.R13.L3 | `GlobalTheory.T.totalTensorThetaLift_eq_of_schwartz_eq` | EXACT | `L.Is μ₀`, `CuspStep W M ρ t` (= cusp step property of R10b (b)), `VecAll`, `HalfAll` | none |
| P6.S7.R13.L4 | `GlobalTheory.FlipRun.exists_decomp` | EXACT | `HasFlip` = one idempotent sum, σ_s represents Φ, σ_b represents fl Φ; `IsNatDatum` depth e_w | none |
| P6.S7.R13.L5 | `GlobalTheory.T.sandwichedFlip_routeThroughSmall_eq_inv_const_routeBig` | DEVIATION | "as in L3" imported L3's base-twist hypothesis (grid datum over level characters with base twist t₀); the Lean root has no `L.Is μ₀` (weaker printed statement, still true) | data restated without the base twist |
| P6.S7.R13.L6 | `GlobalTheory.SquareComm.square_commutes_with_all` | EXACT | (TLI) `ThetaLocalInputs`, (WC) `WeilConvergence`, (TK⁻) `ThetaIntegralsAgree`; `Big` with thresholds 0, 0; `CommutesWith ch.W ch.S.B ch.rm` | none |
| P6.S7.R18.L12 | `GlobalTheory.RowRep.locAt_row` | EXACT | R^loc = `FunObj.rowR` = comap of `symR` = range `embX` ⊔ N_{⌊(c+1)/2⌋} ⊔ N_{⌊c/2⌋+1} under `toFrame` (first topRank vectors, then c = m-1-j); ℓ_p = `RootEx.lev`, N_p = closure of `InN`; (b) `locAt_tilt`, (c) `conj_rowR`, (d) `mem_fourierJacobiGroup/besselGroup_of_local_lattice_matrices` (all j ∈ I covered), (e) `exists_periodGroup_point_lifting_rowGroup_localElements`, (f) `rowTest_mem_latticeStabilizer_of_localMatrices` (`givenLevel` = GL(O) for j ≥ 1, `latGrp`) | none |
| P6.S7.R19.L1 | `GlobalTheory.FunObj.sAA_facts` | EXACT | conductor hypothesis discharged by `hasConductor_psiAt_AA` (unconditional); per-place form = `aaScalar_eq_pow` (its bound on \|n_w\| not stated: weaker part) | none |
| P6.S7.R18.L3 | `GlobalTheory.T.lastRow_unfolding_basicHypotheses` | EXACT | `RowVal.BasicAt`; bi-theta = `SeeSaw.IsBiTheta` (joint continuity, `IsBiSmooth`, quasiL/R, one open subgroup per side for all values of the other variable); Cb = `IsCombs`/`IsCombOf` (half of e + ē); good = `RowVal.Good`; real family = `IsRealFam` | none |
| P6.S7.R18.L4 | `GlobalTheory.T.representation_at_every_place` | EXACT | `RepAt`/`IsRep` (∃ tilt δ, unique by `IsTilt`), `InCells` (b' ∈ R_j G_∞ b_j K_j), coset families `CosFam` = R^loc \ GL / `givenLevel`, j ∈ I | none |

## Details of the deviations

### res:P6.S6.R10b.D1 (DEVIATION; corrected)

Lean `Formalism.IndefR.Datum.IsWeilDatumO ψ S T χS χT om` has the fields `std`, `hecS`, `hecT`, `resS : ResEta D χS S.rank`,
`resT : ResEta D χT T.rank`, `om_pres`, `om_heis`, `om_aut`, `om_cont`, `om_unit`, `om_split`, with
`Formalism.L2.Theta.ResEta D χ n := AllSome (IsEta D) fun η => ∀ a, χ (idF D a) = η a ^ n`. The printed definition stated
`om_pres`, `om_aut`, `om_cont`, `om_heis`, `om_unit` and listed as unused "the character ψ_R is the standard one of the host, two
Hecke characters attached to the datum, and a splitting axiom" (= `std`, `hecS/hecT`, `om_split`); the restriction axioms
`resS/resT` were missing, so the printed "Weil datum" was a wider notion than the Lean one. Change (minimal): the unused-axiom list
now reads "two Hecke characters χ_S, χ_T of (E⊗A)^× attached to the datum, whose restrictions to A^× are η_{E/F⁺}^{dim S} and
η_{E/F⁺}^{dim T}, η_{E/F⁺} the quadratic character of E/F⁺". No proof is affected: L4 (`kernelBound`) and L6 (b)
(`isKerSys_thKer`, through `isWeak_of_datum`) use only the listed axioms and the standard character.

### res:P6.S7.R13.L5 (DEVIATION; corrected)

Lean: `GlobalTheory.T.sandwichedFlip_routeThroughSmall_eq_inv_const_routeBig : ∀ {D T L sc G W} (M) (B) (ρ) (t) (i j) hi hj (c),
c ≠ 0 → CommutesWith W B ρ t i j c → M.Is t → CuspStep W M ρ t → ∀ A Bp, OnGrid … A → OnGrid … Bp → ∀ e, IsIdemSum e (locPl G t) →
∀ α β φA φB, VecAll ρ e A φA α → VecAll ρ e Bp φB β → ∀ σs σb Φ, (∀ w ∈ locPl G t, IsNatDatum … (Φ w)) → HasFlip … Φ σb σs →
∀ F, IsCuspListed … F → ∀ Q, liftT … (tensE … Q (α⊗σs⊗β)) F = c⁻¹ • liftT … (tensE … (flipPolE ρ i j Q) (α⊗σb⊗β)) F`. There is
no hypothesis `L.Is μ₀` (compare L3's root `totalTensorThetaLift_eq_of_schwartz_eq` and L4's root `exists_decomp`, which have it).
The printed L5 began "Let the grid datum, W, B, r, t and e be as in L3", which imports L3's "grid datum over level characters with
base twist t₀": an extra hypothesis, so the printed statement was weaker than Lean (still true). Change: "Let a grid datum over level
characters (no base twist is required), a Weil datum W of it, frames B and a real matching r of W be given, let t be a twist and e
an idempotent sum of the local places of t". The printed proof uses only (C) of the proof of L3 (cusp step property and induction)
and the arrow bookkeeping of the proof of L4, neither of which uses the base twist; L2 applies L5 under its own hypotheses, which
contain the base twist, so nothing downstream changes.

## Observations (no change made)

- P6_S4_b, notation paragraph: χ_V(w), χ_W(w) are "the values at a uniformiser of E_w"; Lean `LFun.val` uses the fixed uniformiser
  `unif w`. At the good places, where the statements use them, the characters are unramified under (G) (proof of L3, Step 2), so
  the value does not depend on the choice; L7 (no (G)) is true for any fixed choice used consistently in (iv) and in "has a string".
- P6_S5_a, R07: the root's hypothesis `D.host.ccK = ⊤` is dropped silently (R06 says so for its own root; R07 does not). The drop
  is correct (see table), but a sentence like R06's would make it visible.
- P6_S6_f, L4/L14/L5: the printed input lists follow the paper's convention of not repeating inputs of cited results printed without
  them. The Lean derivations also use A.6.1 (`ArchOnRecord` from `DiscreteSeriesCover`, behind P6.S3.R03) and A.6.3 (`MetEx` from
  `CuspRapidDecay`, behind P6.S3.R02 (c)); P6.S3.R02/R03 are printed without input lists. This belongs to P6_S3, not to this batch.
- P6_S6_f, L11: the statement is exact, but Step 1 of its proof remains open (`rem:P6.S6.R42a.ledger`, pre-existing); L12, L14, L4,
  L5, L7 and R42a depend on it.
- P6_S7_b, (N12): the local square flip fl^{(n)}_{ij,w} is still defined only by name (item (3) of `res:P6.S7.R13.Ledger`); L4, L5
  use it through `HasFlip`.
