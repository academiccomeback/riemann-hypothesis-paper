# Referee 4 report: P6_S7_a (independent check of the third closing pass, 9 Dec 2026)

File: `E:/Riemann Hypothesis/paper/tex/sections/P6_S7_a.tex` (compared with `build/before_pass3/P6_S7_a.tex`).
Scratch: `E:/Riemann Hypothesis/paper/tex/build/scratch_ref4_P6_S7_a/` (`leanrefs.py` sizes every `\LeanRef`, `blockdiff.py` diffs a result against 2 Dec, `check_refs.py` checks `\cref` targets and Lean names).
Build after editing: `P6_S7_a_ref4`, OK, 67 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt; 0 non-ASCII bytes; 818 CRLF lines, 0 bare LF; every `\cref` target is in the file or in `label_index.tsv`; all 276 Lean names printed in `\LeanRef`/`\texttt` exist in the index.

Summary. The 16 statements are faithful to the Lean (14 EXACT; the two remarks that replaced the Ledgers are WRONG, because they assert that everything is proved). The proofs are another matter. The new lemmas that were meant to close the former Ledger items are, for the parts that carry the transport of local matching and Theorem K to hermitian triples, outlines: the essential steps are asserted with a pointer to declarations of 25 to 340 declarations. This applies to `res:P6.S7.R05.L6`(i), `res:P6.S7.R05.L7`(a), `res:P6.S7.R05.L8`, (S4) for q >= 1 in `res:P6.S7.R06.L2`, `res:P6.S7.R06.L3`(b),(c) and `res:P6.S7.R06.L4`(b) Steps 1 and 3. I restored the two Ledger remarks at their labels (the P16 table of open items still lists both labels) with exactly what is open, I flagged each open step where it occurs in the proofs, I repaired the semisimplicity step of `res:P6.S7.R05.L6` and a minor slip in `res:P6.S7.R05.L10`, and changed no statement.

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| res:P6.S7.R01.L1 | GlobalTheory.FunObj.SqNum.Model.isValChar_nu | EXACT (stronger form in (b), correctly proved) | Lean `gap_le` gives only `gap <= e_(j+1)+cen`; the printed (b) claims `kappa >= g+1 > hr_ij`, which the proof derives from `e_add_v` and the floor estimate; (d) matches `isValChar_twist` (`IsValChar` with `HasInf ... (kap+s)`, i.e. infinity type `2(kappa^(s)+s)` by `HasInfRatio`, `Q = empty`, `ExpAt ... (expIn (condF G.pl) v)`) | none |
| res:P6.S7.R05.L4 | GlobalTheory.T.theta_parameters_match | EXACT | hypotheses TLI, ThetaIntegralsAgree, LocalMatching, `Inp`, `BotSmall`; `IsStdChar W.psi (-1)`; `IsBottomTri`; `X.rW.beta = 1`; `Pair D top delta t0 Q`; modulus `modT G s`; unit away from `Qn G s`; conclusion `xiN ... (conj (X.omega s (y,g) (X.f s))) = (kappa * conj u) . P.W.Om x h P.F` all printed | none |
| res:P6.S7.R05.L5 | GlobalTheory.T.smallStage_bottomKernel_eq_term | EXACT | `X.ker' ... (minorF ea ed T') g g' = Omega2 * u * P'.term x h T'`, `Pair.term = applyAt0 (minorPol T) (P.W.Om x h P.F)` | none |
| res:P6.S7.R05.L6 | GlobalTheory.SquareLM.twisted_square_local_matching | EXACT | `SquareSt.LocalMatching` unfolded; `SquareComm.IsTriple` fields hecA, hecB, resA, resB, rank, even, sig, gap, ram = (T1)-(T5) (ram is per place v of F with the idempotent of v, as printed); `IsMatch` fields weilA, weilB, irred, mapA, mapB = the matching-datum definition | none |
| res:P6.S7.R05.L7 | GlobalTheory.SquareAgree.twisted_theta_integrals_agree | EXACT | (a) = `SquareSt.ThetaIntegralsAgree` (no standard-character hypothesis; `finRel` = span of `omega(u,1)Psi - Psi`, `u` in `GfC` = finite-adelic elements; `ModInt` = integrable on `F1` with bound `C * height^N`); (b) = `T.vanishing_of_definite_small_irreducible` (standard psi, `A'` of signature `(rank,0)`) | none |
| res:P6.S7.R05.L8 | GlobalTheory.T.theta_bottom_finite_place_matching | EXACT | (a) `exists kappa, r (X.f t) = kappa . r' (X.f' t)`; (b) `theta_finiteData_match_each_stage` (kappa non-zero) and `theta_stage_nonzero_at_finite_places` (`r' (X.f' t) != 0`) for `IsStageC` | none |
| res:P6.S7.R05.L9 | GlobalTheory.T.real_quotient_bottom_invariants_equiv | EXACT | `colSub`, `rowSub`, `inv a d n0`, `detChar` unfolded: `P(. g)`, `P(kappa^T .)`, (iii) with `rowSub (map conj kappa)` = `P(kappa^* .)` on `inv A.rank WW.rank n0`, (iv) with `detChar n0 kappa . sigma kappa` on `inv A'.rank WW.rank n0`; (i),(ii) for all P | none |
| res:P6.S7.R05.L10 | GlobalTheory.T.bottom_degree_match_real_quotient | EXACT | `exists rho != 0, forall n T, exists eps : Z^x, q (minorF T) = (rho * eps) . q' (minorF (complTup T))` | none |
| res:P6.S7.R06.L2 | GlobalTheory.T.theta_integral_stage_convergent | EXACT | (S1)-(S4) = `theta_integral_stage_convergent`, `theta_stage_kernel_characterization`, `theta_stage_liftable` (`lam t != 0`, integrability of `ker'` for all h), `theta_small_rank_stage_holds` | none |
| res:P6.S7.R06.L3 | GlobalTheory.T.tower_stage_fit_factor_alt | EXACT | (a) = `exists_realEmbeddings_sharedBase_towerStage` with `SqStepBig.Fit` (BaseFits, IsGood, `EmbCM`, goodness of `chs t`, `chs mu0`, gap); (b) = `tower_stage_fit_factor_alt` (`Over X Gamma`, `Gamma.p = p`, `Gamma.q = q`, same `R` for both twists); (c1) = `tower_stage_successor_coefficients_alt` (`IsStepB` = shared rigging on A and two `PlaneSplit`s); Lean exports only `Gamma1.p = Gamma.p`, `Gamma1.q + 1 = Gamma.q`, the printed indices `(p,q+1)`, `(p,q)` follow from the proof (`reG` and `cast_rank` keep `p`, `q`); (c2) is the intermediate of `SqStepBig.theta_tower_step_norm_identity` (lines 117-143) | none |
| res:P6.S7.R06.L4 | GlobalTheory.T.theta_square_norm_comparison | EXACT | (a) = `exists_grid_of_square_tower` (`TopGrid`: vertex lattices, `W.cart` of the two vertices, `frSum` of grid frames on W); (b) `kappa t != 0`, away-unit ratio to `kappa mu0`, `SquareNonzero -> IsSquareConst c' -> c' = kappa t * lam t` | none |
| res:P6.S7.R06.L5 | GlobalTheory.T.definiteBottom_stage_transport_same_constants | EXACT | (a)-(d) = the four `definiteBottom_*` statements; (b),(c) need `Lc.Is mu0`, grid choice with `NumbersIn`, X and Y over the same spaces; (d) needs neither | none |
| res:P6.S7.R01.rem | GlobalTheory.SqTop.fieldDat | EXACT | `fieldDat` refines `GBig` with thresholds `0, 0, 0` from `hR.size`; `res:P13.S5.R05.L22` states field data in grid form with all thresholds 0 | none |
| res:P6.S7.R05.L2.rem | GlobalTheory.T.weil_datum_finite_part_moves_vacuum_as_theta_model | EXACT | only the clause "used in ... L4, L5" changed; true | none |
| res:P6.S7.R05.ledger | (remark) | WRONG | asserted that R05 and L1-L10 are complete and that the transport of LM/TK to hermitian triples "is now proved in L6, L7, L8"; false (see PROOF REVIEW) | restored as Ledger, item (3) in four parts (3a)-(3d) |
| res:P6.S7.R06.ledger | (remark) | WRONG | asserted that R06 and L1-L5 are complete; false for R06.L2 (S4, q >= 1), R06.L3 (b),(c), R06.L4 (b) Steps 1 and 3 | restored as Ledger, items (1a)-(1c), (2a)-(2b) |

Counts before repair: 16 audited, 14 EXACT, 0 DEVIATION, 2 WRONG, 0 NOT CHECKED.

## PROOF REVIEW

| id | verdict | severity | the issue with the Lean evidence | the fix |
|---|---|---|---|---|
| res:P6.S7.R01.L1 | SOUND | - | each step on the page; pointers `expAt_div`, `isValChar_twist`, `kap_add`, `e_add_v` match | none |
| res:P6.S7.R01 | SOUND | - | changes since 2 Dec only cite L1 (d) with s = 0 and L1 (b) | none |
| res:P6.S7.R01.rem | SOUND | - | remark | none |
| res:P6.S7.R05.L4 | SOUND | - | follows `StdRead.standard_module_bottom_datum`: `exists_const`, `schrodingerModel_complexConjugate_negForm`, `reads_std` (expansion `standardPairFirst_conj_eq_sum_cosetIndicators`, ideal indicator and coset indicators read the intertwined vacuum and its translates, `integral_action_unit_character_eigen`); every intermediate statement is on the page | none |
| res:P6.S7.R05.L5 | SOUND | - | follows `bottomKernel_eq_classSum_term`: `vac_const`, `reads_datum` (indicator, unit-block translate, `stdSnd_eq_sum`), `ker'_eq`, `bottom_real_eq` | none |
| res:P6.S7.R05.L2 | SOUND | - | combination of L3, L4, L5; constants recomputed (Omega0 = Omega * conj kappa) | none |
| res:P6.S7.R05.L2.rem | SOUND | - | remark | none |
| res:P6.S7.R05.L6 | OPEN | blocker for (i); major in Step 2 (repaired) | (i): "transporting their tensor product back along the Darboux dictionary produces a matching datum" with a pointer; behind it `TripleAssembly.triple_exists_matching` uses `triple_assembly_inverse_finite` (dom 120), `theta_triple_lift_irreducible` (40), `theta_triple_maps_equivariant` (25), `theta_triple_lift_lie_equivariant` (22), `theta_triple_lift_lie_invariant` (13). Step 2: semisimplicity of Pi_i asserted with a pointer to `RealQuot.SemisimpleSpan.exists_stab_compl` (96 lines); "rad != Q" and "every beta_f kills rad" asserted | Step 2 written out: Howe condition from A.5.11(b) gives rad proper and maximal; semisimplicity by the minimal-module argument of `exists_stab_compl`; beta_f kills rad by a complement argument; iso of the simple quotients by Schur. Step 1 flagged as Ledger item (3a) |
| res:P6.S7.R05.L7 | OPEN | blocker | (a) Step 1: the placewise seesaw triple is only named (`exists_placewise_seesaw_triple_over_hermitian`, dom 25, proof `SquareAgree.exists_isOver`, 79 lines). Step 2: "(x,0) in S implies x = 0" via "matching on the parabolic and opposite-parabolic quotients (via real Howe duality)"; in Lean this is `theta_kernel_match_on_parabolic`/`_opposite_parabolic`, resting on `theta_subspace_kernel_maximal` (136), `thetaSubspace_eq_ker_projDerivation_of_square` (106), `thetaSubspace_contains_polKernel` (53), `twisted_theta_kernel_condition` (29); the stability of S uses `polarization_match_square_kappa`, `LieEq.polarization_match_lie_derivative`; the countable dimension `rank_polarization_pi_le_aleph0` (13). (b) is sound given (a) | flagged as items (3b), (3c); Ledger restored |
| res:P6.S7.R05.L8 | OPEN | blocker | Step 1 (uniqueness of matching data) is asserted as "transporting both quotients to a common matrix-framework matching quotient produces E+, E-"; in Lean `BotUniqT.bottomLevel_unique_of_triple` gets E+, E- from `bottomLevel_ker_left`/`_right`, i.e. the same kernel characterisation (item 3c). Step 2: the local identity is a pointer to `BotMatch.local_pair` (dom 38: `exists_scaled_standardPairSections_of_maxCompact_translate`, zeta criterion `hM.fin.zeta`), inside `bottom_matching_of_triangle` (62), and `finite_place_theta_matching` (64). Step 3 sound | flagged as items (3c), (3d) |
| res:P6.S7.R05.L9 | SOUND | - | weight, integration of Lie coinvariance on connected compact groups, contragredience; (iii),(iv) derived on the page | none |
| res:P6.S7.R05.L10 | SOUND | minor (repaired) | Step 4 chose z with `z^n != z^n0`, which does not give `z^(a n) != z^(a n0)`; Jacobi complementary minors, Zariski density, Schur step checked | z in C^1 not a root of unity, with the a'-power for Sigma^c |
| res:P6.S7.R05 | SOUND | - | (a),(b) recomputed; (c) is a correct deduction from L6-L10 (open steps are in those lemmas) | none |
| res:P6.S7.R05.ledger | n/a (remark) | blocker (false "complete") | see statement audit | restored |
| res:P6.S7.R06.L2 | OPEN | major | (S1) checked (`rk A - rk A' > 2p`, A.5.2(b)); (S3), (S2) and (S4) q = 0 are correct deductions from L6-L8, the seesaw triple, A.5.17 and A.5.2(b). (S4) q >= 1: "the Capelli operator annihilates every degenerate mixed Fourier term" (`GoodFock.killed_capelli`), "Siegel-set reduction gives integrability" (`thetaKernel_integrableOn_fundamentalDomain`, from `Published.SiegelSetUnitary`), and the Capelli scalar on the coinvariant quotient (`fock_model_admissible_polynomial_exists`, dom 49) are asserted; total `smallStage_thetaIntegral_large_rank_case` dom 67 | flagged as item (1b) of R06 Ledger; dependence on R05 items as (1a) |
| res:P6.S7.R06.L3 | OPEN | blocker | (b) Step 1: construction of good geometry is a pointer (`exists_good_geometry_over_carried_frames`); Step 2: `prod l_v = X.nu(k0)` (`ReBase.rebase_finite_scalar`), uniqueness of real matching maps (`ReBase.real_maps_unique`, 125 lines), `rebase_constants_agree` (53) are asserted; inside `rebase_ratio_real_part` (143) and `pivot_reduction_divisibility` (48); (c): plane lifting (`plane_herm`, `plane_skew`, `isGood_reG`, `cast_rank`, `adaptedHyperbolicPlane_rescale_rebasis`) asserted | flagged as item (1c) |
| res:P6.S7.R06.L4 | OPEN | blocker | (a) sound. (b) Step 1: tiedness of r0 by "scalar uniqueness of matching quotients" = item (3c) (`GridFrameExistence.tied_pair_scalar_match` -> `theta_kernel_match_on_parabolic` -> `theta_subspace_kernel_maximal`); Step 3: the four sub-steps are named but not argued: `TopFlip.exists_move` (95), `thetaFlip_tuple_match` (99), `zeta_std` (40), `MeasLevel.measure_mul_levVol` (17), inside `thetaFlip_involutive_correspondence` (289). Step 2 and the final algebra are on the page | flagged as items (2a), (2b) |
| res:P6.S7.R06.L5 | SOUND | - | (a) transport of structure along isometries (routine; `TriMove.transport_bottom` is component-wise transport); (b) lattice move with splitting-character ratio a root of unity (`BotScal.moved_vacua_scal` gives only the away-unit ratio; the printed element `xi_t(x'^-1 y x^-1)` depends on the determinant-root convention, the conclusion does not); (c) `v2 = nu(x1) nu(y) nu(x2)^-1` recomputed from `alpha/beta = nu`; (d) checked | none |
| res:P6.S7.R06 | SOUND | - | (a),(b),(c),(e),(f) correct deductions from L1-L5 and Part IV; changes since 2 Dec only cite the lemmas | none |
| res:P6.S7.R06.ledger | n/a (remark) | blocker (false "complete") | see statement audit | restored |

Counts (before repair): 20 proofs reviewed; 12 sound (R01.L1, R01, R01.rem, R05.L4, R05.L5, R05.L2, R05.L2.rem, R05.L9, R05.L10 with a minor, R05, R06.L5, R06); 6 outlines with an essential step only asserted (R05.L6 (i), R05.L7, R05.L8, R06.L2 (S4 q >= 1), R06.L3, R06.L4 (b)); 2 remarks with a false completeness claim. Blockers 5 (R05.L6 (i), R05.L7, R05.L8, R06.L3, R06.L4 (b)); majors 2 (R05.L6 Step 2 semisimplicity, repaired; R06.L2 (S4) q >= 1, open); minors 2 (R05.L10 Step 4, repaired; R06.L5 (b) convention of the determinant root, left).

Lean evidence (pasted from `rhq.py src`).

`GlobalTheory.SquareAgree.theta_kernels_agree_up_to_scalar` (the step "(x,0) in S implies x = 0" of L7 (a)):
```
   134|   have k1 : ∀ x : Pi, ((x, 0) : Pi × Pi) ∈ S → x = 0 := by
   135|     rintro x ⟨Φ, hΦ, Φ₀, hΦ₀, ΦD, hΦD, Φ₀D, hΦ₀D, h1, h2, h3, hx⟩
   136|     simp only [Prod.mk.injEq] at hx
   137|     obtain ⟨rfl, h0⟩ := hx
   138|     have m0 := (_root_.GlobalTheory.SquareAgree.theta_kernel_match_on_opposite_parabolic hRe hP D ψ θ W W₁ X A A₁ B α β ν 𝓕 ν₁ 𝓕₁ ωA ωB e Bs Γ Xc om om' cA cB hθ hT hO hTD R Rf hR Pi rf rl p p' hM Φ₀ hΦ₀ Φ₀D hΦ₀D h2).1 h0.symm
```
`GlobalTheory.BotUniqT.bottomLevel_ker_left` (the kernel characterisation behind Step 1 of L8):
```
    33|     ∀ Φ ∈ algF ψ θ true A B, ∀ ΦD ∈ algD Γ.M Bs.ψ Bs.emb, IsDatum Γ.M ψ cA ΦD Φ → (p Φ = 0 ↔ GlobalTheory.IndefiniteRowSideFullHecke.WeilTensorModels.PolMatch Bs Γ Xc R Rf ΦD 0) := by
    34|   intro hR hP D ψ θ W W₁ X A A₁ B α β ν 𝓕 ν₁ 𝓕₁ ωA ωB e Bs Γ Xc om om' cA cB hθ hT hO hT' R Rf hRf Pi rf rl p p' hm
    35|     Φ hΦ ΦD hΦD hD
    36|   obtain ⟨K₁, g₁, ne₁, max₁, h₁⟩ := _root_.GlobalTheory.T.theta_subspace_kernel_maximal hP D ψ θ W W₁ X A A₁ B α β ν 𝓕 ν₁ 𝓕₁ ωA ωB e Bs Γ Xc om om' cA cB hθ hT hO hT'
    37|     Pi rf rl p p' hm
    38|   obtain ⟨K₂, g₂, ne₂, h₂⟩ := _root_.GlobalTheory.T.thetaSubspace_contains_polKernel hP _ _ _ Bs _ _ Γ Xc om om' hT' R Rf hRf
```
`GlobalTheory.TripleRead.triple_exists_matching` (L6 (i)):
```
    24|   obtain ⟨ωA, ωB, hA, hB⟩ := _root_.GlobalTheory.T.weilRepresentation_square_comm hP D ψ hψ W W₁ X α β hT
    25|   obtain ⟨e, Bs, Γ, Xc, om, om', h, hTr, htA, htB⟩ := _root_.GlobalTheory.T.exists_darboux_coordinates_triple hP D ψ hψ W W₁ X A A₁ B α β hT ωA ωB hA hB
    26|   obtain ⟨R, Rf, hM⟩ := hLM D.host.F D.host.E D.sp.cm.sig Bs W.rank W₁.rank Γ Xc om om' hTr
    27|   obtain ⟨Pi, rf, rl, p, p', hm⟩ :=
    28|     _root_.GlobalTheory.T.exists_matching_triple_for_theta_lift hH hP D ψ θ hψ hθ W W₁ X A A₁ B α β hT ωA ωB hA hB e Bs Γ Xc om om' h htA htB R Rf hM
```
`GlobalTheory.RealQuot.SemisimpleSpan.exists_stab_compl` (the argument now written in Step 2 of L6):
```
   145|       obtain ⟨M, hMK0, hMmin⟩ := wf.has_min {x : T | K < x.1}
   146|         ⟨⟨⊤, fun i x _ => Submodule.mem_top, le_top⟩, lt_top_iff_ne_top.2 hK⟩
```
`GlobalTheory.RealQuot.HoweCond`:
```
    26| def HoweCond (ρ : ι → Module.End ℂ Q) (C : Submodule ℂ Q) : Prop :=
    27|   (∃ L : ℕ, ∀ (m : ℕ) (N : Fin m → Submodule ℂ Q), StrictMono N → (∀ k, IsStab ρ (N k) ∧ C ≤ N k) → m ≤ L) ∧
    28|   ∀ N N' : Submodule ℂ Q, IsStab ρ N → C ≤ N → N ≠ ⊤ → IsStab ρ N' → C ≤ N' → N' ≠ ⊤ → N ⊔ N' ≠ ⊤
```
Path showing that tiedness (R06.L4 (b) Step 1) rests on the kernel characterisation (`rhq.py path`):
```
    [theorem] GlobalTheory.GridFrameExistence.tied_pair_scalar_match  (Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/ExistsTiedPairOfStandingHypotheses.lean:26-85, dom=1)
    [theorem] GlobalTheory.SquareAgree.theta_kernel_match_on_parabolic  (Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/ThetaKernelMatchOnOppositeParabolic.lean:26-47, dom=1)
    [theorem] GlobalTheory.T.theta_subspace_kernel_maximal  (Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/ThetaSubspaceKernelMaximal.lean:225-238, dom=136)
```

## LEDGER REMARKS

Before this pass: 0 remarks titled Ledger (the third pass had renamed both to "Formal sources ..." and declared everything proved). After: 2.

- `res:P6.S7.R05.ledger` (restored, same label, after the proof of `res:P6.S7.R05`). Items (1), (2), (4) of the 2 Dec version are resolved (now `res:P6.S7.R05.L4`, `L5`, `L9`, `L10`, proofs at research level) and are mentioned only in the opening sentence. Item (3) remains, split into: (3a) existence of a matching datum (`TripleRead.triple_exists_matching`, about 220 declarations); (3b) the placewise seesaw triple over a hermitian triple (`T.exists_placewise_seesaw_triple_over_hermitian`, about 25); (3c) the kernels of matching maps, the graph comparison and the uniqueness of matching data (`T.twisted_theta_kernels_agree_up_to_scalar`, `T.theta_bottomLevel_uniqueness`, `T.theta_stage_unique`; about 340); (3d) the placewise matching of the standard test vectors (`T.theta_bottom_finite_place_matching` about 81, `T.finite_place_theta_matching` about 64). The label `item (3) of res:P6.S7.R05.ledger` cited in `P13_S5_b.tex` is valid again.
- `res:P6.S7.R06.ledger` (restored, same label, after the proof of `res:P6.S7.R06`). Item (3) of the 2 Dec version (the four bottom transports) is resolved by `res:P6.S7.R06.L5`. Open: (1a) the dependence of (S2)-(S4) on items (3a)-(3d); (1b) the Capelli facts in (S4) for q >= 1 (`T.smallStage_thetaIntegral_large_rank_case`, about 67); (1c) the realisation of stage triangles in the matrix framework, `res:P6.S7.R06.L3` (b),(c) (`T.tower_stage_fit_factor_alt` about 64, `ReBase.rebase_ratio_real_part` about 143, `T.tower_stage_successor_coefficients_alt` about 24, `SqStepBig.theta_tower_step_norm_identity` about 84); (2a) tiedness of r0 (resting on (3c)); (2b) the local flip comparison of Step 3 of `res:P6.S7.R06.L4` (b) (`T.thetaFlip_involutive_correspondence`, about 289; entry `T.theta_square_norm_comparison`, about 349).
- Each open step is also flagged in the proof where it is used, with the Ledger item number.

## CHANGED BY THE REFEREE

(no printed statement of a numbered result changed and no result added)
res:P6.S7.R05.ledger
res:P6.S7.R06.ledger

Proof text changed: `res:P6.S7.R05.L6` (Step 2 written out; Step 1 flagged), `res:P6.S7.R05.L7` (Steps 1, 2 flagged), `res:P6.S7.R05.L8` (Steps 1, 2 flagged), `res:P6.S7.R05.L10` (Step 4 minor), `res:P6.S7.R06.L2` ((S4) flagged), `res:P6.S7.R06.L3` ((b), (c) flagged), `res:P6.S7.R06.L4` ((b) Steps 1, 3 flagged).

## REQUESTS TO OTHER FILES

- `P16_S15.tex` (table `tab:P16.S15.open`): both `res:P6.S7.R05.ledger` and `res:P6.S7.R06.ledger` remain open Ledger remarks; the character counts in the last column change (new text).
- `P13_S5_b.tex` (line 376, "item (3) of res:P6.S7.R05.ledger"): the citation is valid again; do not replace it by L6-L8 as the third-pass reports asked, since item (3) is not proved by those lemmas.
- Files that cite `res:P6.S7.R05.L6`, `L7`, `L8`, `res:P6.S7.R06.L2`, `L3`, `L4` as complete: these lemmas carry open items (3a)-(3d) of `res:P6.S7.R05.ledger` and (1b), (1c), (2a), (2b) of `res:P6.S7.R06.ledger`.
