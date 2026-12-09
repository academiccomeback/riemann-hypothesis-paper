# Referee report: chunk P8_S5_f (unit P8.S5.R14, "Theorem B rotated")

Files reviewed: `paper/tex/sections/P8_S5_f.tex` (with its auxiliary results D1, D2, L1 to L6 and the Ledger remark), `paper/tex/sections/P8_S5_f.evidence.md`.
Build (`build_section.py ... --name P8_S5_f_ref`, before repair): OK, 17 pages, 0 undefined control sequences, 29 undefined references (other chunks), 2 overfull boxes.

Completeness: the single unit P8.S5.R14 is present, labelled `res:P8.S5.R14`, origin mark [F], with its Lean line; first root `CompanionTheory.WaveGrid.weighted_bound_rotated_uniform` (statement `WeightedBoundRotatedUniform`, unfolded through `theoremBRotated`, `BSumR`, `JSqR`, `jSqG`, `AllGaps`). The auxiliary definitions and lemmas all have labels, origin marks and Lean lines.

## Verdicts per result

| result | verdict |
|---|---|
| D1 (local Bessel data, J, j-norm, local points, admissible triples, orbital norm) | correct (minor notation, F7) |
| D2 (global points, B(T,T'), weights, SH, Bessel datum) | correct |
| L1 (sum of w^{-1} over B(T,T') <= 64^{f(r_S+1)}) | correct |
| L2 (weight inequalities) | correct |
| L3 (one place to the sum) | minor (F5) |
| L4 (archimedean inputs) | major (F4, F2) |
| L5 (local bound in the standard frame) | major (F1, F2, F3), minor (F6, F8, F9) |
| L6 (rank one, frame change) | minor (F10, F11) |
| P8.S5.R14 (the theorem) | correct statement; proof minor (F12) given the repaired L4, L5 |

## Statement check of the unit (against Lean)

`WeightedBoundRotatedUniform := ∀ Aw Ch, 0 ≤ Aw → ∃ Cb Cg₀, ∀ Cg ≥ Cg₀, ∀ D : D7, theoremBRotated D Aw Ch Cg Cb`; `theoremBRotated` quantifies `∀ T T' b (X : BData D Ch Cg T T' b 0)`, assumes `∀ v, AllGaps (X.L v).lam (Cg (2rS+2)^4)` and concludes `BSumR D X (normWt^(Aw (rS+1)^2)) ≤ ofReal(exp(Cb (2rS+2)^5 |Tau| log b)) * jSqG D X`. The printed statement has the same quantifier order, the same hypotheses (BData unfolded in D2(d) with `LocOk`: `L.ε = epsSH`, `L.c = cOfDpsi(kaRe)`, `0 < κN ≠ ⊤`, `StdHyp` at `(lamSH, u, u', Tz z (κ/κ)^{2rS}, ..., kaRe, b)`, `1 ≤ Tz z kaRe^{2rS}`; `hnear` with dist 0; `hcoef`, `hsec`, `hT`), the positive-part convention `ofReal`, the product of turned orbital norms and `|Tau| = f` (`card_places`). The constants `C_b = C_K+6`, `C_K`, `C_{g,0} = max(C'_{g,0},100,2)` are those of `weighted_uniform_rotated_of_expansion_alt_alt` (lines 298 to 300). The condition `1 ≤ k` of `LocOk` is automatic for a point (`D.R.m_add_three_le_k`). All block conventions were recomputed: `rhoReal (a+1) s = rd^{2β+s-2rS-3}`, `tB` gives `(-1)^{rS}(-i)^{2β+s-3}`, `scaleBlocks` gives `τ^2κ^{2(rS+1-e)+s-1}`, `ptWeightFrom` gives the exponent `2s(2(rS+1-e)+k+s-2)`, `bcWeight` gives `2(2(rS-a)+k-1)`. No discrepancy.

Proof of the theorem compared line by line with `weighted_uniform_rotated_of_expansion_alt_alt`, `w_in_frame`, `wLoc1N_of`, `wLoc1_of_N`, `BSum_le_of_onePlace`, `term_le`: the main line (one-place reduction, signs and sizes, weights, frame change with `(κ0,κ,τ) = (κ_P, κ_P^{-1}, κ_P^{rS})`, the five constant factors) is correct; the constants (i) to (v) were recomputed.

## Findings (as found in the writer's draft)

**F1 (major, L5 Step 1 and Step 5: wrong index in the wave Bessel bound).** The display (WB) is stated for `j ≤ r_S` with `|D_j(γ̃)|^{2a}`, and Step 5 applies it "with j = l+1"; for `l = r_S` this is outside the stated range, so the case `l = r_S` (which the theorem needs: Step 2 of the theorem picks an arbitrary `l ≤ r_S`) is not covered. Lean: `WEnd.WBp` has `(j : ℕ) (hj : j ≤ P.r)` and the factor `‖mnr hj γ‖^(2a)`, where `MomL.mnr hj` is the leading minor of size `j+1`; `wLoc1N_of` applies it with `j = l` (`H ... l (Nat.le_of_lt_succ l.isLt) ...`) and `hm : mnr ... = Dpt γ l`. P8.S4.R31 states WB with `|m_l(γ)|^{2a}`, `0 ≤ l ≤ r_S`. Fix: state (WB) with `|D_{j+1}(γ̃)|^{2a}`, `0 ≤ j ≤ r_S`, and apply it with `j = l`.

**F2 (major, L5 Step 1: a hypothesis of P8.S4.R31(F1) is not verified).** (F1) of P8.S4.R31 assumes, besides (I), a threshold function ϑ with `ϑ(n,ε) ≤ C_t n^3` above which the Zuckerman tensor theorems hold. The text applies (F1) after checking (I) only. Lean: `wave_bessel_period_threshold hCt ht hZ hZd H` with `t = thrS` (= ϑ_0 of R31(F2)), `ht = thrS_le` (ϑ_0 ≤ 43n^3), `hZ = Zuck.zuckT_thrS`, `hZd = Zuck.zuckDualT_thrS` (via `zuckerman_tensor_exists`, `zuckerman_dual_tensor_exists`). Fix: add to L4 a part (c) "ϑ_0 is such a threshold, with ϑ_0 ≤ 43n^3", prove the bound from R31(F2), record the tensor theorems in the Ledger, and cite L4(c) in Step 1.

**F3 (major, L5 Step 3: unjustified existence of a top place datum).** "In both cases the formalization provides a model place datum ϖ ... (TypeHC.exists_place, statement read; it rests on the existence of level towers and top lifts of P8.S4.R27)". This is a real existence statement (normalised level tower with prescribed base `(z,z',π,π',μ_W,μ_N^std,μ_W')`, base frame, top lift in the class D^+ of order `C_b`, type projection; Lean `CompanionTheory.WaveGrid.TypeHC.exists_place`, built from `top_lift_exists`, `setting_with_prescribed_data_exists`, `exists_normalized_tower`, `exists_level_tower`, `frame_of`, `type_projectors_exist`, `isData_of_place`). It is not stated in P8.S4.R27 (whose (A) is the model-place theorem for Hida settings), it is justified by appeal to the formalization (rule W3), and it is not in the Ledger. Also, in the case u = u′ the formalization uses level `l_0 = 1`, not `l+1`. Fix: state the existence claim precisely in the proof, give the level correctly (`l+1` if u ≠ u′, any level if u = u′), and add a Ledger entry (L6) with the Lean entry point.

**F4 (major, L4(a): statement imprecise and not equal to (I)).** L4(a) begins "the two archimedean inputs (I) of P8.S4.R31(F) hold" (precise by reference) but then paraphrases (I1), (I2) inaccurately: (I2)(a) loses the shift ν_0 (`BranchingSupport.n1 ν₀ + (r+1)a + (r+1)(r+2) ≤ q0` and `R0.IsDS ... (λ+ν₀)` in `WEnd.In91`); the class of F is "every K-finite coefficient of such a discrete series" instead of the functions `BallW.CoefOf R0 f` (R31: `F(g)=∑⟨σ_0(g)y_i,x_i⟩X_i`, `x_i, y_i` in the span of translates of K-finite vectors); (I1) adds "Harish-Chandra parameters and admissible gaps" for the family, which were not unfolded (`IsFam`); the objects are called "model place datum" (see F6). A lemma whose printed statement is weaker or different from the one used cannot feed R31(F1). Fix: state L4(a) as "the archimedean inputs (I) of P8.S4.R31 hold", with no paraphrase.

**F5 (minor, L3 Step 1: the inertia argument is sketched with a gap).** "the difference is, up to a sign, the determinant of the Gram matrix ... and counting the signs of its eigenvalues against the signature ... gives the sign" leaves out the exact sign `(-1)^{r_S+1}` and half of the count: the signature of the form bounds the negative eigenvalues by `r_S+1`, but the bound on the positive eigenvalues comes from the semidefiniteness of the upper-left block `diag(0,...,0,-T_z)`. Lean `gNonneg = gNonneg_of group_gram_holds`: `Gf = (-1)^{r+1} det gramM`, `#neg ≤ r+1` (kernel argument against the `r+1` negative directions), `#pos ≤ r+1` (`gn_quad_inl`, the first block is `≤ 0`), hence exactly `r+1` negative eigenvalues. Fix: write these three sentences (done in the repair; the pointer stays).

**F6 (minor, notation, L4, L5).** "model place datum ϖ (\cref{res:P8.S4.R27})": in P8.S4.R27 a "model place" is a different notion (R27(A), D6(e)); the object of WB in P8.S4.R31 is a *top place datum* (R27.D7(a), paragraph "Place data" before R31). Fix: "top place datum" throughout, and in Step 2 describe μ_N^std as the measure of normalised level towers.

**F7 (minor, notation, D1(d), D2, L1).** The block positions β_ι, e_ι collide with the big-cell element β(c,μ) and the basis vectors e_a of the same definition. Fix: rename them beg_ι, end_ι. (The reuse of the fixed letters n, t, d, q, j, x, ε of C.1 for the local weight, point entries, torus element, the space W_q, the norm j_L, coordinates and signs is inherited from the setting of P6.S6.R43d and P8.S4.R31 and is left to the editors.)

**F8 (minor, L5 Step 1).** WB is restated "for all C, C_a ≥ 0", while `WBp` (and R31) require only `C ≥ 0` and L5 is stated for all real C_a. Fix: "for all C ≥ 0 and all C_a". Also "an explicit numerical condition on the size of the gap across signs" should be the condition of P6.S6.R43d(ii) for C_g gp(k,r_S)/4 (`ThreeDimData.GapOK`, as in R31's WB).

**F9 (minor, L5 Step 2).** "it is a positive multiple of μ_N°" is asserted without a reason: it needs that the image of Lebesgue measure under exp is a Haar measure of the unipotent group N_r and the uniqueness of Haar measure (Lean `BridgeLemma₃.hu_eq_smul`, `nilpotent_measure_is_haar`). Fix: one sentence citing these classical facts.

**F10 (minor, L6(a) Step 1).** The Bessel operator is written `η ↦ ⟨η,ℓ(v)⟩ℓ(w)`, which is antilinear in η under the paper's convention (forms conjugate-linear in the first argument, ⟨x,y⟩ = x*Hy). Lean (`cell_factor`, hypothesis `hl`): `(innerSL ℂ (l v)).smulRight (l w)`, i.e. `η ↦ ⟨ℓ(v),η⟩ℓ(w)`. Fix accordingly.

**F11 (minor, L6(b) proof).** "K_1 = jac·|C|^2": Lean (`frame_bound_of_bessel_torus`, `jNorm2_tr`) has `K_1 = jacBig·wBig·|C|^2`, the Jacobian of the big-cell substitution times the ratio of the weights ω. Fix the sentence.

**F12 (minor, W7/W5, throughout).** Lean identifiers and evidence annotations in the running text outside `\LeanRef` pointers: "(hypsG_of_zuck, read)", "(wave_inputs_of_hypotheses_global, read: ...)", "(kDecay_of_gap)", "(capelli_coefficient_continuity, statement read)", "(the Lean statement WBp, read)", "(TypeHC.exists_place, statement read ...)", "(tieTopXk, statement read; ew_top, read)", "it is the proof of wLoc1N_of, read", "This is the proof of term_le, read", "(weighted_bound_rotated_of_one_place)", "(be_rank_scale, read)", "(cell_factor, read)", "(side_nz, statement read ...)", "This is rankOne_core and oneBesselTor_of_rankOne, read", "This is frame_bound_of_bessel_torus, read", "This is w_in_frame, read", "read line by line"; and Step 5 of the theorem's proof, which describes the call graph of the formalization. Fix: remove them (they belong in the evidence file); keep the `\LeanRef` pointers and the Lean entry points of the Ledger; reduce Step 5 to the list of results used.

**F13 (nit, L3 Step 0).** "λ_{N-1} < λ_{k-1}" should be "≤" (equality if N = k); the formalization uses the index k-1 itself (`b_ge_of_StdHyp0`). Fix: use the index k-1.

## Pointers (kind (c)) checked

All 38 `\LeanRef` pointers exist and their statements (sig) say what the sentences say: `point_embedding_of_boundary_point`, `block_end_minor_fibre_finite'`, `composition_block_prod_bound`, `separated_set_sum_bound_of_disjoint_integral` (`IsNormSeparated` with ro = 1), `ideal_inverse_power_sum_of_norm_separated`, `blockMinorSumPowSixtyFour_of_blockMinorSumExplicit`, `weights_le`, `WGlue.weight_le`, `Fl_eq` (with `sQ`, `alf i = rd^{i-rS}`), `alfProd_inv_le_b`, `sum_weighted_point_counts_le_cube` (Cb2 = 10), `b_ge_of_StdHyp0`, `gNonneg` (see F5), `GPoint_turnPt`, `ptWeight_turnPt`, `GPoint_loc`, `nLoc_nonneg`, `prod_absV_ge_one`, `integral_norm_application` (`NormGeOneMaxBound`), `arith_B`, `thrS_le`, `wLoc1_of_N`, `hypType_of`, `shape_of`, `gapOK_of`, `scaled_le`, `normSq_sec`, `gap_arith`, `jNorm2_tr`, `orbSq_trDat`, `ptWeight_ptTr`, `GPoint_ptTr`, `ratio_le_frameFactor`, `ratio_inv_le_frameFactor`, `Dpt_norm_turnPt`, `dpt_le`, `num_Fr`, `num_G`. None hides the essential step; the inertia count behind `gNonneg` is now written out (F5).

## Ledger

(L1) is a citation of P8.S4.R31(F1) (justified: cited earlier result). (L2) to (L5) are real arguments not reconstructed (derivation of (I), Capelli continuity, the top-level identity, integrability and non-vanishing in the rank-one factorisation); none is a routine verification. Missing before repair: the existence of the tied top place datum (F3) and the Zuckerman tensor theorems above ϑ_0 (F2).

## Other observations (not findings of this chunk)

The evidence file records that `P8.S5.R11` has a Lean root using the first root of this unit (order check). P8.S4.R31(F2) refers forward to P8.S5.R14.

## Repair

All findings F1 to F13 repaired in place (see "REVIEW RESPONSES" in the evidence file); rebuilt as `P8_S5_f`.
