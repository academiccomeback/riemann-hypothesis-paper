# Evidence for P8_S2_b (Part VIII, section 2, chunk 2 of 2)

Unit written: **P8.S2.R06** (lemma, "Levi labels, Gelfand–Graev positivity, norm expansion"), label `res:P8.S2.R06`, origin F.
Auxiliary label: `res:P8.S2.R06.Ledger` (remark, Ledger). Equations: `eq:P8.S2.R06.normexp`, `eq:P8.S2.R06.conv`.

## Root check

- First Lean root `Formalism.L2.SG.Closed.TermsGGBound_holds : Formalism.L2.SG.GGMirabolic.TermsGGBound` (PROOF-READ): for finite fields `Fq v` with `ψ v ≠ 1`, `3 ≤ |Fq v|`, a finite set `X` with a free right action of `∏ GL_k(Fq v)`, a connecting function `d` with `op (d i j) • j = i` on orbits, and any system of terms whose kernel `GG i j` is `[same orbit] conj(gamProd ψ (d i j))` and `Gam1 = Re gamProd ψ 1`, one has `GGBound (∏(1+3/|Fq v|))`, i.e. `P_g Γ_1 · 1 − Γ_X ⪰ 0`. This is claim (iv) of the unit (second half). The paper states (iv) directly for the matrix (the "system of terms" wrapper only transports `GG`, `Gam1`), and adds the first half `Γ_X ⪰ 0`, which is the first component of `Formalism.L2.SG.GGMirabolic.GGMatrixBound` (there stated for the transpose `gamProd ψ (d i j)`, equivalent).
- The other roots are the other claims: `level_char_eq_mul` = (i); `GG_diag` = (ii); `GGNumeric`/`gamma_numeric_bound` = (iii); `ggBound` = (v); `NormSqBoundOfEqualIota`/`price_of_index` = (vi); `rowOrth` = (vii).

## Lean declarations read

PROOF-READ (proof body read, the text follows it):
- `Formalism.L2.SG.Closed.TermsGGBound_holds`, `Formalism.L2.SG.Closed.GGMatrixBound_holds`, `Formalism.L2.SG.Closed.GelfandGraevMultOne_holds` (assembly lines), `Formalism.L2.SG.GGMirabolic.termsGGBound_of_matrix`, `gg_matrix_bound`, `PI.GGMatBoundW.ggMatrixBoundOfLit_of`, `PI.GGMatBoundW.ggMatrixBound_of` (Steps 3 to 5 assembly).
- `PI.GGMatBoundW.eigBound_of` (Step 5: product of place eigenvalues and the bound), `PI.GGMatBoundW.local_place_bound`, `PI.GGMatBoundW.eig_place` (Step 2), `PI.GGMatBoundW.irreducible_of_minimal`, `PI.GGMatBoundW.exists_irreducible_le`, `PI.GGMatBoundW.gam_one_real`, `PI.GGMatBoundW.gam_one_re_pos`.
- `PI.GGMatBoundW.joint_eigenvector_exists` (Step 5: minimal invariant subspace of an eigenspace, each place operator scalar on it).
- `PI.GGMatBoundW.prod_formula'` (top level; uses `sum_beta_insert`, `beta_univ`; Step 4).
- `PI.GGMatBoundW.spectrum_positive_semidefinite` (spectral theorem step, Step 5 end).
- `PI.GGMatBoundW.matrix_coefficient_equation`, `PI.GGMatBoundW.totally_hermitian_form`, `PI.GGMatBoundW.sum_orbit`, `PI.GGMatBoundW.eq_of_smul_eq_of_free`, `PI.GGMatBoundW.exists_smul_comm`, `PI.GGMatBoundW.gamProd_inv`, `gam_inv_eq_conj` (private), `PI.GGMatBoundW.toMatrix'_totOp_apply` (Step 3).
- `PI.GGConvScalarW.convScalar_of` (Step 1 assembly), `PI.GGConvScalarW.generic_iff_criterion`, `PI.GGConvScalarW.intertwiner_rank_le_one`, `PI.GGConvScalarW.whit_sgn_projQ`, `PI.GGConvScalarW.isWhit_of_dual`, `PI.GGConvScalarW.representation_conjugate_gamma`, `PI.GGConvScalarW.representation_commutes_gamma`, `PI.GGConvScalarW.gam_conj` (Step 1).
- `generic_ratio_bound` (Step 2, ratio computation), `Formalism.L2.SG.GGMirabolic.ratio_numeric`.
- `Formalism.FourierDecayAlt.P.GrowthPolynomialOperator.t_GGNumeric`, `...euler_product_bounds` ((iii): same induction, same final inequality).
- `Formalism.FourierDecayAlt.P.GrowthPolynomialOperator.t_PriceOfIota`, `...t_EqualIota` ((vi): same route, PSD decomposition `cI − Γ = Σ v_l v_l^*`).
- `Formalism.L2.SG.TermOp.level_char_eq_mul`, `Formalism.L2.SG.TermOp.GG_diag`, `Formalism.L2.SG.TermOp.ggBound`, `Formalism.L2.SG.TermOp.rowOrth`.
- Definitions unfolded: `Formalism.L2.SG.GGMirabolic.{IsUni, superdiag, psiU, IsWhit, GelfandGraevMultOne, psiNat, cardU, gam, repGam, Generic, MirabolicBound, CardUni, ConvScalar, GenericRatio, gamProd, GGMatrixBound, TermsGGBound}`, `PI.GGMatBoundW.{placeOp, totOp, permRep, MatrixEq, TotHerm, SpecPSD, PlaceBound, JointEig, ProdFormula, EigBound}`, `PI.GGConvScalarW.{projQ, RepGamConj, RepGamComm, QIdem, GenericIff, RankLeOne, SchurC, TraceRepGam, IdemTrace}`, `Formalism.FourierDecayAlt.PB.{Terms, idSet, degSet, ngSet, genSet, part, vecPart, PhiEq, AbsConv, NormExpansionOn, GGBound, RowOrth, GramSumLeOfPosSemidef, GGNumeric, NormSqBoundOfEqualIota}`, `Formalism.L2.SG.TermOp.{chiN, chiL, kOf, TypedRed, resT, leviM, levi, Iof, iotaOf, Rw, rowOf, H1, ampN, wt, vec, GG, Gam1, Gt, s0T, scalT, tOf, blk, aTerm, op, scl, OO, OOt, GTerm, GCar, NormExpSat}`, `Formalism.L2.SG.HidaSetting.{HidaSetting (fields), chi2, chi2f, divN, hA, nxt, K2set, K2cong, ZMod'}`, `Formalism.L2.SG.PackageTie.{HS, hsEmb}`, `Formalism.MainNotions.S.{wRow, autLz, stabF, WbQ, IntAf}`, `Formalism.L2.SG.PoincareInHH.PoincareSetting.c0X`.

STATEMENT-READ:
- `Formalism.IrreducibleCountingLemmas.GaloisIrreducibility.gelfand_graev_multiplicity_one`, `whittaker_functional_dual` (classical: Gelfand–Graev multiplicity one; cited, archive proof not reproduced, rule W4).
- `mirabolic_bound`, `PI.GGMirBoundW.mirabolicBound` (= `mirabolicBound_of_steps baseProp stepOf blkFacts colFacts conjCol rowExists charOrth sepLemma`; classical lower bound `dim ≥ ∏_{l<k}(q^l−1)` for generic irreducibles; cited, see "Route" below).
- `mirabolic_card_unipotent`, `PI.GGCardUniWork.cardUni` (`|U_k(F)| = q^{k(k−1)/2}`, standard count).
- `PI.GGConvScalarW.{averaging_operator_idempotent, trace_representation_gamma, idempotent_trace_formula, schur_lemma_complex, representation_dimension_pos, psiU_sgn_conj, isUni_sgn_conj}` (standard facts used in Step 1).
- For the Ledger: `Formalism.L2.SG.RowsConc.normExpSatTied_holds` (proof body read: it only assembles), `Formalism.L2.SG.NormCut.normExpSatC'_of_PD`, `Formalism.L2.SG.NormCut.normExpSatC'_of_acts`, `Formalism.L2.SG.NormCut.normExpSatC'_of`, `Formalism.L2.SG.NormCut.satGramC'_of`, `Formalism.L2.SG.NormCut.chiL_eq_psiG`, `Formalism.L2.SG.NormCut.hsEmb_blk` (statements and top-level bodies only; the cone was not traced).

## Census entry
`audit_C10#C10-R25` read. It lists `NormExpSat` (`normExpSatTied_holds`, `normExpDegC_holds`) and `GramSumLeOfPosSemidef` among the Lean names of this result; the blueprint's `lean_roots` do not contain `NormExpSat`/`normExpSatTied_holds` (see Disagreements).

## Disagreements between the sketch and Lean, and choices
1. Sketch (i) asserts the norm expansion `‖K_S‖² = Re Σ Γ(i,j)⟨V_S(i),V_S(j)⟩` for S = generic, non-generic. The unit's Lean roots only carry its consequence `NormSqBoundOfEqualIota`/`price_of_index` (norm expansion + GG bound ⇒ `‖K_S‖² ≤ P_g Φ(S)`). The identity itself is `Formalism.L2.SG.TermOp.NormExpSat`, proved by `Formalism.L2.SG.RowsConc.normExpSatTied_holds`, which is **not a Lean root of any unit** of the blueprint (searched all `results_part*.jsonl` for `NormExpSat`, `normExpSat`, `NormCut`, `normExpDegC`, `sDiagAt_of_points`, `splitAll_holds`: no hit; its consumers `GlobalTheory.CarrierGap.theoremS_leaves_of_carrierG` and `GlobalTheory.Core.Diag.sDiagAt_of_points` sit inside the proofs of P8.S5 units, e.g. P8.S5.R24/R06). The paper therefore defines "S has the norm expansion", proves (vi), and files the identity as a Ledger remark. Editors: the identity needs an owner unit (it is a real computation: Levi actions on column representatives, mass identity, neatness, `chiL_eq_psiG`).
2. Inner-product convention: Lean's `inner` is conjugate-linear in the first variable; the paper (as in P6.S6.R43a) uses inner products linear in the first variable, so Lean's `Σ GG i j * inner (V i) (V j)` is printed as `Σ Γ(i,j)⟨V(j),V(i)⟩`. Same sum.
3. The label convention of Lean is printed explicitly: entries outside `Ô_E` reduce to 0 (`resT`), and the label at v is `1` when the reduced Levi block is singular (`levi`).
4. Sums `K_S`, `V_S(i)` are Lean `tsum`s (value 0 for non-summable families). The paper defines them only for absolutely summable families and cites P8.S2.R04 (`AbsConvT`) for summability; claim (vi) needs no summability in Lean.
5. Notation (W6, C.1): to avoid letters with fixed meaning, terms are `𝔱` (fraktur t), operators `𝖺(𝔱)` (sans-serif a), labels and elements of `𝐆` are sans-serif `𝗂, 𝗃`, the connecting function `𝖼`, field sizes `𝗊_v`, the Gelfand–Graev function `gg_ψ`, row weights `𝗐_𝓕(Λ)`, generic flag `𝓕`, Hilbert spaces `𝐂, 𝐂', 𝓗_1`, vectors `𝐯(𝔱)`. The sibling chunk P8_S2_a (R01, R04, R05) was not yet written when this chunk was written; the editors should align the names of terms, `a(t)`, `O_t`, `c_0`, `S_gen`, `S_ng` with it.
6. The weight `wRow` is defined in-line (one sentence), consistent with P14.S4.D01a (which comes later in file order).

## Route (where the text differs from the archive)
- Mirabolic bound: the archive proves `MirabolicBound` by its own induction (`PI.GGMirBoundW.mirabolicBound_of_steps`). The paper cites the classical route: a Whittaker form gives, by Frobenius reciprocity, a non-zero `P_k`-map to `Ind_{U_k}^{P_k} ψ_U`, which is irreducible of dimension `[P_k:U_k] = ∏_{l<k}(q^l−1)` (Gelfand–Kazhdan; recorded under A.7.3 "cuspidal representations on the mirabolic"). Reference to verify with theorem number (S. I. Gelfand 1970 / Zelevinsky LNM 869).
- Gelfand–Graev multiplicity one: cited (A.7.3), archive proof not reproduced.
- Everything else follows the Lean route step by step (convolution identity via `Q` and the sign matrix `s`; place-by-place eigenvalue bound; joint eigenvectors; product formula; spectral theorem).

## Results used that are not in the unit's deps (deps = [])
- `P6.S6.R43a` (Hida setting: `h`, `e^0_a, f^0_a, z^0, β_i, β^∨_i, ε_w, ψ_{E,f}, K_2, χ_2, x_u`, (C3), (C4), (C5), (C7)).
- `P6.S6.R43b` (iii) (column systems `h_ϱ`, chosen representatives, `⊕_ϱ V_{π_u}`).
- `P8.S2.R01` (terms, `a(t)`, `O_t`, `c_0`, invariant `G`, generic / non-generic, the sets `S_gen`, `S_ng`).
- `P8.S2.R04` (absolute summability of `a(t)` and of the vectors: `AbsConvT`).
- `A.7.3` (Gelfand–Graev multiplicity one; irreducibility of `Ind_U^P ψ_U` on the mirabolic).

## STATEMENT PASS (unit is Ready B; done anyway for the printed definitions)
- `TypedRed` → finite set of places, residue fields of order `g_0` or `g_1`, surjective reductions of `Ô_E` jointly onto `∏F_v`, compatible with `ε_w`, kernel `{α : ε_w α ∈ g Ô_E}`, characters `ψ_v` with `∏ψ_v(res_v α) = ψ_{E,f}(g^{-1}α)` for `α = ε_w α`.
- `levi`, `leviM`, `resT`, `iotaOf`, `kOf` → `ι(κ)_v = (res_v h(β^∨_i, κβ_j))` if invertible else 1; `κ_t = (h_{ϱ0(Λ)} x_u)^{-1} γ_f h_{ϱ'0(Λ')} x_{u'}`.
- `chiN`, `chiL`, `chi2f` → printed formulas with `nx^0_a`.
- `gam`, `psiNat`, `psiU`, `superdiag`, `IsUni`, `cardU`, `gamProd` → `gg_ψ`, `ψ_U`, `U_k(F)`, product over places.
- `GG`, `Gam1` → `Γ(i,j) = conj gg(j^{-1}i)`, `Γ_1 = Re gg(1) = ∏|GL_k|/|U_k|`.
- `vec`, `wt`, `ampN`, `scl`, `wRow`/`autLz`/`stabF`/`WbQ`, `H1`, `HS`/`hsEmb` → `𝐯(𝔱)` in `⊕_{(Λ,Λ')} Hom(V_{π_{u'}},V_{π_u})` with HS inner product.
- `part`, `vecPart`, `NormExpansionOn`, `GGBound`, `PhiEq`, `RowOrth` → `K_S`, `𝐯_S(𝗂)`, (eq. normexp), `P_gΓ_1·1 − Γ ⪰ 0`, `Γ_1 Σ‖𝐯_S(𝗂)‖²`, claim (vii).
No Lean identifier remains in the printed statement.

## DELEGATED TO THE FORMALIZATION (pointers of kind (c) in the text: 9)
1. `Formalism.L2.SG.TermOp.level_char_eq_mul` — PROOF-READ — additivity of `ψ_{E,f}` splits the argument of `χ_2`.
2. `Formalism.L2.SG.TermOp.GG_diag` — PROOF-READ — `ψ̇_U(1)=1`, direct evaluation of `gg(1)`.
3. `PI.GGConvScalarW.representation_conjugate_gamma` — PROOF-READ — reindexing of a finite double sum by conjugation.
4. `generic_ratio_bound` — PROOF-READ — algebra `q^{k(k−1)/2}/∏(q^l−1) = ∏(1−q^{−l})^{−1}` and monotonicity.
5. `PI.GGMatBoundW.matrix_coefficient_equation` — PROOF-READ — matrix entries of the permutation operator under a free action (unique connecting element).
6. `PI.GGMatBoundW.totally_hermitian_form` — PROOF-READ — `gg(y^{-1}) = conj gg(y)` and reindexing by inversion.
7. `PI.GGMatBoundW.prod_formula'` — PROOF-READ (top level; helper lemmas `sum_beta_insert`, `beta_univ` statement-read) — expansion of a product of commuting finite sums, induction on the set of places.
8. `Formalism.L2.SG.TermOp.ggBound` — PROOF-READ — instantiation of (iv) with the right regular action, freeness by cancellation.
9. `Formalism.L2.SG.TermOp.rowOrth` — PROOF-READ — vectors supported in distinct orthogonal summands.

## Ledger entries
- `res:P8.S2.R06.Ledger`: the norm expansion identity (eq. normexp) for `S = S_gen` and `S = S_ng` is not proved in this section. Lean entry point: `Formalism.L2.SG.RowsConc.normExpSatTied_holds` (statement `Formalism.L2.SG.TermOp.NormExpSat`), via `Formalism.L2.SG.NormCut.normExpSatC'_of_PD` / `normExpSatC'_of_acts`; key evaluation `Formalism.L2.SG.NormCut.chiL_eq_psiG`. Not a root of any blueprint unit (blueprint gap, see Disagreement 1).

## Build
`python build_section.py P8_S2_b.tex --name P8_S2_b`: OK, **6 pages**, 0 undefined control sequences, 10 undefined references (other sections, expected), 0 overfull boxes > 10pt.
Side effect: one harness run on a two-line test file (to measure `\textwidth`) created the build directory `paper/tex/build/scratch_P8_S2_b_tw/`; the test file is in `paper/tex/build/scratch_P8_S2_b_writer/`. Nothing else was written outside the two output files.

## REVIEW RESPONSES (referee, 2026-11-23; report: paper/tex/reviews/P8_S2_b.review.md)

Renumbering map (draft -> repaired): (i) chi_2 = chi_N chi_L -> (iv); (ii) Gamma(i,i) = Gamma_1 -> first part of (ii); (iii) numerical inequality -> (v); (iv) positivity for free actions -> (vi); (v) bound for the regular action -> second part of (ii); (vi) price of the label -> (vii); (vii) row orthogonality -> (iii); new (i) criterion for the norm expansion. The repaired order (i) norm expansion, (ii) Gelfand-Graev bound with the diagonal, (iii) row orthogonality is that of the blueprint sketch and of the citation in P8_S5_c.tex (P8.S5.R06.L6). The sections "DELEGATED TO THE FORMALIZATION", "Ledger entries" and "Build" above describe the writer's draft; the current state is the one below.

1. MAJOR, norm expansion absent / Ledger too wide: FIXED. New claim (i) (hypotheses (N1) column bijections A(Lambda) x Cl_Lambda x U -> G with w_u(Lambda) = 1/|A(Lambda)|; (N2) block phases 1[kappa in K_2] chi_L(kappa) = psi_G(l(rho)^{-1} iota(t) l'(rho')) and chi_N-independence; (N3) Gram invariance of Xi_S under A(Lambda) on the left and A'(Lambda') on the right), proved in six steps following `Formalism.L2.SG.NormCut.normExpansionOn_tOf` and `Formalism.L2.SG.NormCut.normExp_abs` (both PROOF-READ, with `Zs`, `gamOf`, `gamOf_comm`, `pairSum_gam`, `orbit_lemma_2`, `orbitSum2`, `inner_sum_smul`, `fForm`, `fForm_left`, `fForm_right`, `fForm_sum`, `card_ne_zero_of_bij`, `hsEmb_blk`, `blockOf_aTerm`, `inner_Bl`; definitions `ColFree`, `ColPhase`, `SatGram`, `UG`, `psiG`, `TermOp.ChiNIndep`, `TermOp.ampN`, `NormCut.aT`, `NormCut.positionT`). Correspondence: (N1) = `ColFree F0 TR cs A sc` and its primed copy; (N2) = `ColPhase` and `ChiNIndep`; (N3) = `SatGram` (Lean `inner (Z (b*i)) (Z (b*j)) = inner (Z i) (Z j)` for all i, j: the printed condition, the quantifier being over all i, j); absolute convergence = `AbsConv`. The Ledger remark now covers only the verification of (N1)-(N3) on the main line, with the data of the formalization: l = `NormCut.scOf` (= iota(a_{b(Lambda_rho)}^{-1} a_rho)), A = `NormCut.Aset` (Levi labels of a_b^{-1} gamma_f a_b in K for gamma in Gamma(u) = `PoincareSetting.Gam`, gamma_f = `iotaF`). Entry points `RowsConc.normExpSatTied_holds` -> `normExpSatC'_of_PD` -> `normExpSatC'_of_acts` -> `normExpSatC'_of` (PROOF-READ at top level: it supplies `hilbert_schmidt_blocks`, `gamma_product_sum_holds`, `psi_natural_equiv_holds`, `chiNIndep_of_frameTie`, `scOf`, `colPhase_holds`, `Aset`, `colFree_steps`, `satGramC'_of`); the sub-proofs `colFree_steps`, `colPhase_holds` / `chiL_eq_psiG`, `satGramC'_of` / `leftActC'_of_PD` / `rightActC'_holds`, `NeatC_holds`, `leviOntoC_holds`, `massAC_holds` are STATEMENT-READ (not traced). The inaccurate sentence about the later pair bound is replaced by the exact uses (hypothesis (S2) of P8.S3.R01; asserted in P8.S5.R06.L6 (ii)).
   FOR THE EDITORS: P8_S5_c.tex, proof of P8.S5.R06.L6, cites "(ii), (iii) and (iv) are P8.S2.R06 (i), (ii), (iii)". After the renumbering, (iii) and (iv) of L6 are correct ((ii), (iii) here). L6 (ii) (the norm expansions) is P8.S2.R06 (i) only together with the verification of (N1)-(N3), which is the Ledger remark res:P8.S2.R06.Ledger and has no owner unit in the blueprint; it needs one, or must stay a Ledger entry of L6.
2. MINOR, numbering differs from the sketch and from the downstream citation: FIXED by the renumbering above.
3. MINOR, duplicate and divergent notation with P8_S2_a: FIXED. (B), (C) use the standing data of P8_S2_a: Pl, psi_{0,v}, Cl_u, b(Lambda), a_rho, CM(u), R(u), a(t) with blocks a_t(rho,rho'), k_t(rho,rho'), varsigma, mu_f(K_2), w_u of (O2), vec(t) and H_1 of (O8), part(S), T_gen, T_ng of (O9). Gamma_1 := Re gg(1) as in (O8) and Lean `Gam1`; its value prod |GL_k|/|U_k| is stated in (ii). The re-definitions of chi_N, w_F(Lambda), H_1 and v(t) are deleted. New objects only: the Levi label of an arbitrary kappa, chi_L, amp(t) (Lean `ampN`), w(Lambda,Lambda') (Lean `wt`), Xi_S (Lean `Zs` with `aT`), U and psi_G (Lean `UG`, `psiG`), and the norm expansion.
4. MINOR, totality convention of (c_0 c_0')^{-1/2} dropped: FIXED by using varsigma of (O7) (0 when c_0(u)c_0(u') <= 0, as Lean `scl`).
5. MINOR, pointer `PI.GGMatBoundW.prod_formula'` states less than its sentence: FIXED. Step 4 of (vi) derives T = prod_v T_v in words and attaches the pointer to the consequence on joint eigenvectors, the statement of `ProdFormula`.
6. MINOR, departure from the formalization in Step 2 not said, loose attribution: FIXED. (vi) says that the dimension bound is taken from the literature; the irreducibility of Ind_{U_k}^{P_k} psi_U is attributed to S. I. Gelfand's theorem on the mirabolic subgroup (restriction of every cuspidal representation), with A.7.3; one sentence says that the formalization proves the bound by an induction of its own (`mirabolic_bound` = `PI.GGMirBoundW.mirabolicBound`, STATEMENT-READ). FOR THE EDITORS: A.7.3 must carry this statement with a theorem number (S. I. Gelfand, Mat. Sb. 1970, or Zelevinsky, LNM 869); not verified here (no network).
7. MINOR, textbook re-derivation in Step 1 of (vi): FIXED. Step 1 now uses Frobenius' formula, Schur's orthogonality relations, Frobenius reciprocity and Gelfand-Graev multiplicity one (A.7.3), after showing that gg_psi is real-valued (conjugation by s = diag((-1)^i)). One sentence records the formalization's route (averaging projector and s; `PI.GGConvScalarW.convScalar_of`). The pointer `PI.GGConvScalarW.representation_conjugate_gamma` is no longer used.

### DELEGATED TO THE FORMALIZATION after repair (17 pointers)
Kept from the draft: `Formalism.L2.SG.TermOp.level_char_eq_mul`, `generic_ratio_bound`, `PI.GGMatBoundW.matrix_coefficient_equation`, `PI.GGMatBoundW.totally_hermitian_form`, `PI.GGMatBoundW.prod_formula'` (sentence corrected), `Formalism.L2.SG.TermOp.GG_diag`, `Formalism.L2.SG.TermOp.ggBound`, `Formalism.L2.SG.TermOp.rowOrth`. New:
- `Formalism.L2.SG.GGMirabolic.gam_one`: PROOF-READ; direct evaluation of gg_psi(1).
- `Formalism.L2.SG.NormCut.psi_natural_equiv_holds`: PROOF-READ; psi_G multiplicative on U from both sides, of modulus 1 on U, 0 off U (case distinction).
- `Formalism.L2.SG.NormCut.hsEmb_blk`: PROOF-READ; unfolding of a block of a(t) with chi_2 = chi_N chi_L and (N2).
- `hilbert_schmidt_blocks` (= `NormHilbertSchmidtBlocks.hSBlocks_main`, 23 lines, with `sum_inner_change`, `parseval_single`): STATEMENT-READ; Parseval over the block decomposition.
- `Formalism.L2.SG.NormCut.fForm_left`, `Formalism.L2.SG.NormCut.fForm_right`: PROOF-READ; reindexing of a double sum and |psi_G| = 1 on U.
- `Formalism.L2.SG.NormCut.orbitSum2`: PROOF-READ; reindexing a sum over G by the bijection of (N1), in both variables.
- `Formalism.L2.SG.NormCut.gamma_product_sum_holds`: PROOF-READ; expansion of a product of finite sums over the places.
- `Formalism.L2.SG.NormCut.pairSum_gam`: PROOF-READ; the substitution y = j^{-1} x t and the U-sum (also shown in the text).

### Build after repair
`python build_section.py P8_S2_b.tex --name P8_S2_b`: OK, 8 pages, 0 undefined control sequences, 8 undefined references (other sections, expected), 0 overfull boxes > 10pt (max 5pt). Break points (`\allowbreak{}`) were inserted inside the `\LeanRef` arguments and the Ledger names are set with `\nolinkurl`, as in P8_S2_a. Referee scratch: `paper/tex/build/scratch_P8_S2_b_referee/breaks.py`. Draft build: `paper/tex/build/P8_S2_b_ref/`.

## CLOSURE (closing editor, job P8_S2_a+1, 2026-11-30)

Ledger remarks before: 1 (res:P8.S2.R06.Ledger: the verification of (N1)-(N3) for the Levi-label data of the main line). After: 0. The label res:P8.S2.R06.Ledger is kept, as a second label of the new proposition res:P8.S2.R06.L4, because P8_S5_c.tex cites it.

Item: verification of (N1)-(N3) for S = generic, non-generic sets. Kind (4), written as four new results after the proof of R06:
- res:P8.S2.R06.L1 (Levi labels): K_flat (flag-congruent elements of K) is a group containing K_2; iota is a homomorphism on it; kappa in K_2 iff iota(kappa) unitriangular, and then chi_L = psi_G(iota); chi_N multiplicative on K_flat; column differences d_w(h,h') are in K_flat with chi_N = 1; labels of a_b^{-1} n_f a_b (n in N_Lambda) are 1; base-column elements of carrier representatives are in K_flat (by P8.S2.R04.L9(b)).
- res:P8.S2.R06.L2 (column bijections and the mass identity) = (N1), using Steps 1-3 of the proof of res:P8.S6.R05.L8 (Levi labels homomorphism on S, unitriangular on K_u, onto G), neatness (res:P14.S2.R23.L5), and the Levi component sigma_0 for the mass identity.
- res:P8.S2.R06.L3 (the two actions on terms): independence of representative and fundamental set; left action by eta in Gamma(u) stabilising Lambda (label times b, amplitude times pi_u(eta_inf)); right action by eta' in Gamma(u') stabilising Lambda' (label times b'^{-1}, amplitude times pi_{u'}(eta'_inf)^{-1}); both preserve T_id, T_deg, T_ng, T_gen.
- res:P8.S2.R06.L4 (proposition): (N1)-(N3) hold for T_gen, T_ng and T_deg; hence the norm expansion. Stronger than the Lean root (which states gen and ng under the concentration tie); explained in rem:P8.S2.R06.L4.form.

Lean read:
- `Formalism.L2.SG.RowsConc.normExpSatTied_holds`, `NormExpSatTied`, `TermOp.NormExpSat`, `NormCut.normExpSatC'_of`, `NormCut.colFree_steps`, `NormCut.ColFree`, `NormCut.colFreeBij_of` (lines 58-149), `NormCut.scOf`, `NormCut.Aset`, `NormCut.ColPhase`, `TermOp.ChiNIndep`, `NormCut.SatGram`, `Pf.NormSteps.LeviOntoS`, `NormCut.MassA`, `Pf.NormSteps.ColLatRepS`: PROOF-READ.
- `NormCut.levi_mul`, `NormCut.Good`, `NormCut.Par`, `NormCut.good_colD`, `NormCut.good_of_ncong`, `NormCut.ncong_colDiff`: PROOF-READ. `NormCut.mem_level_of_unitriangular`: PROOF-READ (first 12 of 88 lines); `NormCut.unitriangular_reduction_of_mem_level`, `NormCut.chiL_eq_psiG`, `Pf.Level.cong_b`: STATEMENT-READ; `Pf.Level.GoodC`, `Pf.Level.exists_goodC`: PROOF-READ.
- `Pf.massAC_holds`, `Pf.massAC_of`, `Pf.Act.massA_of`: PROOF-READ; `Pf.Act.gamL_autLz_bij`: PROOF-READ (lines 262-370); `Pf.Act.gamL_levi_bij`: STATEMENT-READ; `Pf.LatDict.gW`, `gW_mem`, `mem_latOf_split`: PROOF-READ.
- `Pf.iotaRepC_holds`, `Pf.ampRepNC_holds`, `Pf.SatGramRep.iotaOf_of_mk`, `TermOp.AmpWellDef`: PROOF-READ.
- `NormCut.leviOntoC_holds`: PROOF-READ (one line; `Pf.NormSteps.levi_onto_reduction`, dominated subtree 128, STATEMENT-READ; the surjectivity is cited from Step 3 (iii) of the proof of res:P8.S6.R05.L8).
- `Pf.SatGramActL.left_action_three_families`, `Pf.SatGramActR.right_action_three_families`, `NormCut.leftActC'_of_PD`, `NormCut.rightActC'_holds`, `Pf.SatGramActL.sMemLeft_holds`: STATEMENT-READ (signatures: the hypotheses BetaLift, SMemLeft, IotaLeft, ChiNLeft, OOLeft, FundConj, IotaRepC, AmpRepNC match the steps written in R06.L3).
- `RowsConc.absConvTied_of_full`, `Closed.FoldOKC_outright`: PROOF-READ (the concentration tie is used only through FoldOK).

Editors' items of this evidence file:
- (Disagreement 1, REVIEW RESPONSES 1) "the identity needs an owner unit" / "FOR THE EDITORS: P8_S5_c ... L6 (ii) ... needs one, or must stay a Ledger entry": APPLIED, the verification is res:P8.S2.R06.L4; a request to P8_S5_c to cite it directly is filed.
- (REVIEW RESPONSES 6) "A.7.3 must carry this statement with a theorem number": DISMISSED for this file (A.7.3 (d), (e) carry Gelfand-Graev multiplicity one and the cuspidal mirabolic restriction; theorem numbers are an Appendix A matter).
- (Disagreement 5) alignment of names with P8_S2_a: already applied by the referee (REVIEW RESPONSES 3); nothing left.

## DELEGATED TO THE FORMALIZATION (closure additions)

| Declaration | Mark | Why routine |
|---|---|---|
| Formalism.L2.SG.NormCut.good_of_ncong, Formalism.L2.SG.NormCut.levi_mul | PROOF-READ | expansion of kappa beta_j modulo g and multiplicativity (argument written) |
| Formalism.L2.SG.NormCut.mem_level_of_unitriangular, Formalism.L2.SG.NormCut.unitriangular_reduction_of_mem_level | PROOF-READ (part) / STATEMENT-READ | translation between unitriangular labels and the beta-condition of K_2 through (Y1) (argument written) |
| Formalism.L2.SG.NormCut.chiL_eq_psiG | STATEMENT-READ | evaluation of chi_L through (Y1) (computation written) |
| Formalism.L2.SG.Pf.ChiNHomPf.chiN_mul | PROOF-READ (draft) | computation of P6.S6.R43f.L1(1) for chi_N |
| Formalism.L2.SG.NormCut.ncong_colDiff | PROOF-READ | congruences of column differences (written) |
| Formalism.L2.SG.Pf.Level.cong_b | STATEMENT-READ | congruence of (x^{-1} m x - 1) beta_i modulo g (method written) |
| Formalism.L2.SG.NormCut.leviOntoC_holds | PROOF-READ (wrapper) | surjectivity of labels; cited from Step 3 (iii) of P8.S6.R05.L8 |
| Formalism.L2.SG.NormCut.colFreeBij_of | PROOF-READ | bijectivity (argument written) |
| Formalism.L2.SG.Pf.Act.gamL_levi_bij | STATEMENT-READ | labels injective on Gamma_Lambda by neatness (argument written) |
| Formalism.L2.SG.Pf.LatDict.mem_latOf_split | PROOF-READ | splitting of a column lattice along span(e,f) (reason written) |
| Formalism.L2.SG.Pf.Act.gamL_autLz_bij | PROOF-READ (lines 262-370) | Levi component sigma_0 (argument written) |
| Formalism.L2.SG.Pf.iotaRepC_holds, Formalism.L2.SG.Pf.ampRepNC_holds | PROOF-READ | independence of representative (argument written) |
| Formalism.L2.SG.Pf.SatGramActL.sMemLeft_holds | STATEMENT-READ | transport of the term invariants by eta (argument written) |
| Formalism.L2.SG.NormCut.colPhase_holds, Formalism.L2.SG.NormCut.chiNIndep_of_frameTie, Formalism.L2.SG.NormCut.satGramC'_of | STATEMENT-READ | assembly of (N2), (N3) (argument written) |
| Formalism.L2.SG.Closed.FoldOKC_outright | PROOF-READ | the tie is used only through FoldOK |

### Build (closure)
`build_section.py .../P8_S2_b.tex --name P8_S2_b_close`: OK, 13 pages (8 before), 0 undefined control sequences, 0 multiply defined labels, 27 undefined references (other files; two of them, res:P8.S2.R04.L9 and res:P8.S2.R05.L2, are new labels of P8_S2_a.tex), overfull boxes > 10pt: 0.
