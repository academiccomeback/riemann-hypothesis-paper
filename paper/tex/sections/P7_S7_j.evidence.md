# Evidence for P7_S7_j (unit P7.S7.R41a, "The local operator system")

Output: `E:/Riemann Hypothesis/paper/tex/sections/P7_S7_j.tex` (body only). Printed items, in order:
`res:P7.S7.R41a.D1` (construction: local operator systems), `.D1.rem`, `.D2` (construction: pending data, kernels, jets, low bounds), `.D3` (definition: admissibility, 13 clauses), lemmas `.L1` to `.L11`, ledger remarks `.L2.ledger`, `.L5.ledger`, theorem `res:P7.S7.R41a`, ledger remark `res:P7.S7.R41a.ledger`.

## Root check

First Lean root `Formalism.MainNotions.FormalGroupSystem.Pf.packet_statements_hold` : `(D : D7) (Y : Pend X) (hA : admitted D X Y) : Conclusion₂ D X Y` (proof: `(prv_and_kernel_commutation_up_to_units_of_rests D Y hA (rests D Y hA)).1`). The printed theorem states exactly `Conclusion₂` (11 clauses, numbered (1)-(11) in the order of the Lean conjunction: Conclusion0, Conclusion1, ExpansionsMultiply, Conclusion2, projection_lemma_base_level, VolumeRatio₂, MassRatio₂, PointsLemma, Conclusion4, Conclusion5, LowTermBound) plus `RelativePresentationLiterature` (the "Moreover" sentence), i.e. `Stmt`. `stmt_proved`, `stmtAt_proved` (ErrorExponentStatement, the specialisation X.G = D.gat u w h) are immediate. PROOF-READ.

## STATEMENT PASS (Ready C)

Every bundled predicate was unfolded (FormalGroupSystem.lean lines 1-857 read in full; DataG.lean, DataGChain.lean read in full; HidaSetting, IsEdge, lamAt, HtenW/Hten, extO, Vsp, scale, Dl0, deltaLTw, deltaL, weyl, rowAct, tensorLat, colSpan, twistVec, natAct, Level.yv, Tminus read):

| Lean | paper |
|---|---|
| `Sys` (G : GAtP, Fl : Fills, Lv : Levels, Ch : Chain, std, vp, unif, eO, eO_spec, dG, dG_spec, om) | D1 (a)-(h) |
| `GAtP`, `Places` (+ `HidaSetting` = local Frobenius datum of P7.S7.R01(a)), `Level` (Γ, act, χ) | D1 (a), (b), (e) |
| `Fills` (TT, a, b, c, base, t, mm, w, w_ge, w_mono, domJ), `liftWt`, `Fills.Pj` | D1 (c) (t = 𝗍, mm = 𝗆, m+1 = 𝗄, r = 𝗋) |
| `Places.Tup`, `IsLatTup`, `HtupW` = tenV of `HtenW` = tensorLat of `Dl0` (⋂ over bases of det^{-λ_last}·{F : F(gy) ∈ Δ_O(ν)}) | D1 (d) |
| `Levels.Fm`, `Levels.Int` (funMod HtupW: values in HtupW at lattices, 0 off lattices, χ-equivariance), `Sys.FQ` | D1 (e) |
| `Chain.Kz`, `chainK` | D1 (f) |
| `dG`, `dG_spec` | D1 (g) |
| `Std` (prime, five_le, two_le, even, r_pos, two_r, m_pos, base, dom, w_low, w_mono), `OmBasis` | D1 (h) |
| `Tminus`/`Sys.Tm`, `Level.yv`, `Nprime`, `Sys.Tt`, `ecal`, `qh`, `FF`, `cl`, `Ttu`, `Zop`, `mHat`, `vm` | D1 (i) |
| `vsc`, `vGe`, `vGeK`, `vEqK`, `intK` | D1 (j) |
| `nu`, `al`, `cap`, `lsz`, `lgp`, `de`, `gam`, `gB` (= g_v), `gA` (= g_{0,v}), `dSet`, `Pr`/`PrZ` (= π_v; Lean name of the function `Sys.Conclusion₂`), `alEven`, `Sv` | D1 (k) |
| `Iprod` | D1 (l) |
| `Pend` (Kc, Oc, Oc_val, witt_mem_integers_Cp, Oc_K, Oc_rank1, be, Rep, Rep_lat, Rep_ex, stab_fin, Frm, ThA, bc, ThF, ThF_frm, DelF, Del_deg, len, len_edge, len_other, Aw, aw, weight_update_at_place, aw_tgt, Xi) | D2 (a)-(g) |
| `PhAt`, `eS`, `eT`, `kerF`, `ker`, `volE`, `ind`, `geC`, `inLatC`, `coordZA`/`ThZA`, `colHt`, `colFac`, `colExp`, `PI`, `PIv`, `PIvS`, `applyD`, `LowAt`, `LowAtI`, `EntB` | D2 derived objects |
| `admitted` = adm1 ∧ adm2 ∧ adm2b ∧ adm2c ∧ adm3 ∧ adm3b ∧ ArchimedeanSignatureMatching ∧ adm5 ∧ MinkowskiCounting ∧ adm6 ∧ adm7 ∧ adm8 ∧ adm11 (13 clauses); `DworkLemma`, `ExtensionLocalCondition`, `ExtensionGeneratorCondition`, `BeProp`, `Simeq`, `inParam(K)`, `logF`, `expS`, `ExpansionEquality`, `ExpansionDecomposition`, `SelectionLemmas.adm3` (commutation of the y_v) | D3 (A1)-(A11) |
| `Conclusion1`/`SConcl`/`InClass`/`hhS`/`sSer`/`Rp`/`ThZ`; `ExpansionsMultiply`/`InProdA`/`hhA`/`sSA`/`atPi` | L5 (d), (e) |
| remaining clauses of `Conclusion₂` | theorem (1), (4)-(11) |

Remarks from the pass: (i) the master datum `D : D7` is an unused argument in every definition used (all named `_D`, including `SelectionLemmas.adm3`); the theorem is stated without it. (ii) `expS f` is the exponential when f has no constant term (always the case here: Ψ(0)=0 by BeProp.ab and Simeq). (iii) In `Simeq`, the relation is "in logarithmic coordinates": `Simeq f g` iff const(f−g)=0 and exp((f−g)∘𝓛) has W(F̄_p)-coefficients; the paper's `≃` is defined this way in the conventions paragraph. This is NOT literally the relation ≃ of P7.S3.R03/R16 (there it is in group coordinates); the translation is β(x,y) := be(𝓛x,𝓛y). Recorded because the place bounds (L5, ledgered) would need this translation. (iv) Junk conventions: tsum of non-summable families (not used for 1≤j≤𝗆, L11(a)); 0^n for n<0 (not used, L1(a)).

## Lemma split (Split REQUIRED / TRACING QUEUE)

Dominator children read: `prv_and_kernel_commutation_up_to_units_of_rests` (374), `rests` (432), `restGc` (88), `restBeta` (40), `nm_restNorm_of_place` (39), `ea_brNum` (34), `restEnt_of` (29). Lemmas delivered (all labelled res:P7.S7.R41a.Lk):
- L1 valuation calculus and descent — `pKc_ne`, `eO_pos`, `isFractionRing_of_pos_eO`, `vGe_*`, `vGeK_*`, `vEqK_*`, `geC_add`, `geC_mul_shift`, `geC_mul_Oc`, `vGeK_of_geC`, `exists_ab`, `descent`, `descent_core`, `pivot`, `inLatC_smulC`, `wt_inv`, `natInv_mem`: PROOF-READ (DescentCore.lean, ValuationBoundAdd.lean, InLatCSmulC.lean read in full). L1(c) rational product rule: Lean `valuation_coeff_ge_prod_rat` STATEMENT-READ; the printed proof (z^d ∈ O_c ⇒ z ∈ O_c) is mine.
- L2 Hecke operators — `tm_fin`, `tm_eq`, `tm_zero`, `tm_equiv`, `smul_update`, `restTmEquiv`, `Tminus_mem`, `TmInt`, `restTmFQ_of`, `restricted_hecke_integral_of_edges`, `neg_liftWt_le`, `Ar_lift_le` (statement + the lines 50-60 read), `Tm_zero`: PROOF-READ; (d) `vt_FQ` STATEMENT-READ, proof written from P5.S2.R11 (Δ ⊂ ∇) — INFERRED route.
- L3 form bound — `formB`, `formB_of`, `formB_lim`, `TtL_mem`, `entry_mem`, `kernel_sum_of_class_data`, `ksum_entry`, `vGe_of`, `Eqv_*`, `mem_Int_iff`: PROOF-READ (KernelSumOfClassData.lean, RamifiedLatticeOfChainEstimates.lean read in full).
- L4 places add — `kernel_product_form`, `restPlaces_of`, `en_places_add` (proof body read), `restEnt_of_rest`: PROOF-READ at the level of en_places_add; its helpers `Gen.jp_subst_expand`, `Gen.jp_prod`, `exp_neg_integral`, `en_Ec_*` STATEMENT-READ (used as the standard facts written in the proof).
- L5 place bounds and Gaussian classes — STATEMENT-READ only (`ea_A1U`, `ea_A2U`, `ea_BU`, `ea_lowN` proof bodies read; `nm_restNorm_of_place`, `ea_restSU_of`, `eb_brJet`, `ea_brNum`, `ea_brScale`, `ea_brClass`, `restBeta` (body read), `restGc`/`gcCondition_of_twoSums` (partly read), `theta_kernel_expansion`, `expansions_multiply` statements). LEDGER.
- L6 counting — `CountLoc` STATEMENT-READ; proof printed is my own (q-Vandermonde), not the route of `countLoc` (SmulPsiGUp.lean, not read). Different route, flagged in the text. `countG` STATEMENT-READ.
- L7 Hecke relation — `heckeCondition_of_adm`, `hk_point`, `ker_dn_sum`, `kernel_eq_theta`, `kernel_target_identity`, `kernel_source_identity` (bodies of the first read, of the source identity statement only), `hk_adj`, `kadj_entry`, `ksa_of_adm`, `T0`, `Traw`, `cA`, `cC`, `nC`, `hk_coef` (statement and proof skeleton), `gauss_elementary_symmetric`: PROOF-READ except `kernel_source_identity` (STATEMENT-READ; printed computation mirrors the read target identity) and `hk_scal`, `hk_esymm_smul` (not read; replaced by the explicit exponent computation E = 0 in Step 5, checked by hand).
- L8 inversion — `theorem_c_i`, `inversion_formula`, `iterate_statement`, `hecke_convolution`, `Intertwine`, `CSym.*`: PROOF-READ (GaussElementarySymmetric.lean, StatementC.lean definitions read).
- L9 Z operators — `alternate_expansion_of_relations`, `Ci`, `Cii`, `Ciii`, `CiiiGen`, `vEqK_mHat`, `vGeK_cl`, `vGeK_hsymm`, `vGeK_FF`, `clExp*`, `muZ`, `mu_le`, `D_ge`, `D_ge_al`, `Ar_eq`, `Zop_coe`, `cCoef_eq`, `theorem_of_alternate_form`: PROOF-READ (HeckeValueEstimateOfRecordValue.lean and TheoremOfAlternateForm.lean lines 360-647 read).
- L10 bounds through the chain — `form_of_place`, `ent_strict`, `PlaceB`, `lift_bound_of_integrality`, `low_term_bound_of_eO_eq_zero_of_aux0`, `main_ind`, `basic₂`, `bbJ`, `ZL_*`, `Zop_gen`, `Gen`, `Aof`, `PE`, `fold_eq`, `linD`, `PrZ_cast`: PROOF-READ (LiftBoundOfIntegrality.lean, YEPEComm.lean, AofUpdate.lean read in full).
- L11 numbers — `relative_presentation_of_d7`, `al_nonneg`, `cap_nonneg`, `Pr_nonneg`, `gA_ge`, `gB_le`, `gam_nonneg` PROOF-READ; `restRat`/`gA_rat` STATEMENT-READ (rationality proof printed is mine: periodicity + geometric series).
- Theorem assembly — `prv_and_kernel_commutation_up_to_units_of_rests`, `rests` (structure), all of RamifiedLatticeOfChainEstimates.lean: PROOF-READ.

## Disagreements sketch vs Lean
- Sketch is consistent with Lean. Precisions: the bound in Conclusion5 has Σ_{j<𝗆} d_G(j) (j from 0), the g's at j from 1 to 𝗆; LowTermBound has four hypotheses (G_n ≤ g on 𝒲, Low(G_{0n}) everywhere, π ≤ P_n on 𝒲, Σ max(...) ≤ S on 𝒲) — printed. The "13 clauses" of `admitted` and the "11 clauses" of `Conclusion₂` confirmed. Census C7-R44 said the 13 clauses and `Sys` were not read; they are now unfolded (D1-D3).
- The local sans-serif parameters 𝗄 (=Lean m+1), 𝗋, 𝗍, 𝗆 replace Lean's m, r, t, mm.

## Results used that are not in the unit's deps
P7.S3.R03 (Dwork's lemma; only named in the description of (A1), which is a hypothesis), P7.S3.R04 (the class 𝒞(p,hh), used in the statement of L5(d)), P7.S7.R01.rem (elementary consequences), P7.S7.R13a (named in the final ledger remark only). Deps listed but not used by the printed proof: P7.S3.R14, P7.S3.R15 (only inside P7.S3.R16), P7.S7.R21, P7.S7.R40, P7.S7.R33, P7.S7.R13, P7.S7.R13a, P7.S7.R41, A.8.5 (P5.S2.R11 is used in D1(d) and L2(d)). P7.S3.R08 and P7.S3.R16 are used only through the ledgered L5. Standard facts quoted: going-up for integral extensions; q-Vandermonde and q-binomial theorem (Andrews, Theory of Partitions, Thms 3.3, 3.4); H(T)E(−T)=1 (Macdonald I (2.6)).

## Ledger entries (with Lean entry points)
1. Inclusion (eq. R41a-weyledge): p^{Ar_i(λ_{j,v})} H_j(L[v←L'']) ⊆ H_j(L) for an edge (L'',L_v) of type i. Entry: `Formalism.MainNotions.FormalGroupSystem.Pf.restWeylEdge` (via `Pf.dl_pos`, GShiftRowGenMonomial.lean, and `G.LatticeSystems.lc_main`). Used by L2(b),(c) and hence by L7, L9, L10, theorem (8)-(11).
2. Lemma L5 (a)-(e): the three place bounds (applications of P7.S3.R16 (1)-(3) over a normed extension of K_c) and the two Gaussian-class statements Conclusion1, ExpansionsMultiply. Entry: `Formalism.MainNotions.FormalGroupSystem.Pf.rests` (sub-entries `ea_A1U`, `ea_A2U`, `ea_BU`, `nm_restNorm_of_place`, `ea_restSU`, `eb_brJet`, `ea_brNum`, `ea_brScale`, `ea_brClass`, `theta_kernel_expansion`, `expansions_multiply`, `restBeta`, `restGc`). Theorem clauses (2), (3), (6) are L5 itself; (4), (5), (7)-(11) use L5 (a)-(c).
3. Lean root `Formalism.MainNotions.FormalGroupSystem.Pf.stmt6G` (RamifiedSublatticeVolumeOfAdmissible, family-level data Inst/LatInst/Consts) not stated; statement-read only.
Clause (1) and the inequality S_v ≤ 𝗆γ_pΣal are fully proved without ledger.

## Notation proposals (W6)
Local symbols introduced (to be reviewed by the editors): 𝒱 (places; \Pl is taken), 𝗆, 𝗍 (number of lifts, step of the abstract system), 𝔒(g), 𝔙_j(g), 𝔒_c(g), 𝔥_{j+1}(g,L'), ℱ_j, ℱ^ℚ_j, Int_j, H_j(L), V^{(j)}, X^{(j)}, T_{v,i}, T̃, ẽ, 𝗊_v(x), 𝔲, 𝔪, 𝔪̂, cl, Z, Φ_{v,𝔪,j}, ϱ_v (rationals), θ(Λ,Λ') (L7), T^0, c_A, c_C, n_C, 𝐪 not used (residue size written q in L6, L7). Bound indices still use some letters of C.1 (a, b, c, r, k, x, n, f, u as a second place, a_j, a'_j for the units of (A5), q for the residue field size in L6/L7, u = dim U in L6); renaming them was not done for lack of a proposed replacement list.

## Build
`python build_section.py .../P7_S7_j.tex --name P7_S7_j`: OK, **28 pages**, 0 undefined control sequences, 0 multiply defined labels, 24 undefined references (all to other chunks: P7.S7.R01, P7.S7.R01.rem, P7.S3.R16, P5.S2.R11, P7.S7.R13a, P7.S3.R08, P7.S3.R04, P7.S3.R03), 26 overfull boxes (max 77pt, long displays).

## REVIEW RESPONSES
(Referee pass; review in `paper/tex/reviews/P7_S7_j.review.md`; draft copy in `paper/tex/build/scratch_P7_S7_j_referee/P7_S7_j.orig.tex`.)
1. Theorem quantifiers (MAJOR): fixed. Every clause now carries its own quantifiers as in `Conclusion₂` ((1), (4) over j, G; (3), (5) over j and frames; (2), (6), (7), (8) over v, j; (9) ∀ v ∃ 𝔲, 𝔪 ∀ j; (10), (11) global), with "no clause requires 𝒱 ≠ ∅"; the bound of (11) is displayed. Proof unchanged (it never used 𝒱 ≠ ∅ outside v-clauses).
2. L11 / "Moreover" hypothesis (MAJOR): fixed. L11 now states `Std` explicitly (p prime, p ≥ 5, n' ≥ 2 even, r ≥ 1, 2r ≤ k, m ≥ 1, dominant base weight, max(c,-λ0(s)_{k-1}) ≤ w(1,s), w(l,s) ≤ w(l+1,s) for 1 ≤ l < m) without a local operator system; the theorem's "Moreover" refers to it; D1(h) describes Std correctly. L11's proof uses only these (monotonicity used only on [1,m]); re-checked against `Std` (FormalGroupSystem.lean 89-101) and `RelativePresentationLiterature`.
3. L11(b) false step (MAJOR): fixed. E chosen with 2E+1 ≥ n'; the condition 2e+1 ∉ d(s) holds for e ≥ E; tail periodic in e mod n'/2 through cap only (route of `gA_rat`, whose body was read; its helper `tsum_rat` STATEMENT-READ). D1(k) says the condition is on the integer 2e+1 and d_v(s) ⊆ [0,n').
4. Ledger L5 (MAJOR): not reconstructed. Remark now says the reduction is to P7.S3.R08, P7.S3.R16 and is reconstructible along the named entry points (route in the review, finding 4).
5. Ledger eq:R41a-weyledge (MAJOR): not reconstructed. L2.ledger now gives the four-step route (`lc_main`; `la_extO`, `la_tw_diag`; `dl_P` + `dl_indep`; `lb_tensor`, `tenV_scale`), including the basis-independence step the draft omitted (read: `restWeylEdge`, `dl_pos` bodies).
6. L1(d), e_O = 0: fixed (p is a unit of O, so p^{±1} ∈ O_K ⊆ O_c).
7. L2(d): fixed (existence of g = ισ^s(g0) with gO^N = Λ, via σ(W) ⊆ W and ι = ι0 on W; base change of P5.S2.R11 from Z to O, K said).
8. Forward reference: fixed by moving L2 (Hecke operators, with its ledger remark) before L3 (labels unchanged).
9. Lean names in running text: removed from D1.rem, the paragraph after D3 and the theorem's proof; kept only in Lean lines and as ledger entry points.
10. L6 origin: changed to \Origin{R}; the proof's first sentence says the formal count is not reproduced.
11. L7 Step 5: the cancellation in E is shown (coefficients of N_j and of g, and the remaining terms).
12. Letter reuse (W6/C.1): NOT repaired; left to the editors' notation list (see "Notation proposals").
13. "triples" -> "quadruples"/"indices" (D2, D3): fixed.
14. stmt6G: final ledger remark now says it is stated and proved as res:P7.S7.R13a.L6.
15. Conventions: ≃ defined for f, g with f-g without constant term (as `Simeq`); note on the formalization's truncated exponential and on (A2c) making all exponentials used here exponentials of series without constant term.
16. D1.rem: says the datum's unused natural number (lattice-sandwich exponent) is omitted; also rewrote the π_v sentence without Lean names.
17. L10(b): "O-span" replaced by "finite sum"; "generator" by "summand".
18. Overfull boxes: (A5b), L2(c) displayed, D1(k) gathers and L10(b), theorem (10), (11) split; 17 left (max 44 pt, long Lean names in ledger remarks).
19. Evidence: L11(b) now follows the route of `gA_rat` (body read, helper `tsum_rat` statement only); L1(c) and L2(d) remain the writer's own correct proofs (Lean `valuation_coeff_ge_prod_rat`, `vt_FQ` -> `vt_HtupW_le` STATEMENT-READ).
Rebuild (`--name P7_S7_j`): OK, 30 pages, 0 undefined control sequences, 0 multiply defined labels, 28 undefined references (other chunks only), 17 overfull boxes (max 44 pt).

## CLOSURE

Closing edit (job P7_S7_j+1). Three remarks titled "Ledger" were in the file; all items are resolved and no remark titled "Ledger" remains. The labels of the three remarks are kept on retitled remarks (`res:P7.S7.R41a.L2.ledger` "Where the inclusion is used", `res:P7.S7.R41a.L5.ledger` "The route of the formalization", `res:P7.S7.R41a.ledger` "On the statement").

### Ledger res:P7.S7.R41a.L2.ledger (the inclusion eq:R41a-weyledge)
- Kind (4), REAL ARGUMENT WRITTEN: new lemmas `res:P7.S7.R41a.L12` (Weyl lattices under a diagonal rescaling: (a) GL_N(R)-stability of the Weyl module over any commutative ring, (b) independence of the basis, (c) the rescaling inclusion) and `res:P7.S7.R41a.L13` (the inclusion along an edge, for every level), placed after L2.
- Lean read: `Pf.restWeylEdge` PROOF-READ; `Pf.RestWeylEdge` (def) read; `Pf.dl_pos` PROOF-READ; `Pf.dl_P` PROOF-READ; `Pf.dl_indep` PROOF-READ; `Pf.weyl_diag`, `Pf.dom_dualWeyl`, `Pf.g_applyWord`, `Pf.diag_monomial`, `Pf.diag_const`, `Pf.mem_deltaL` PROOF-READ (GShiftRowGenMonomial.lean lines 1-461 read); `Formalism.UG.P.weyl_module_GL_stable`, `Formalism.UG.WeylGLStable`, `Formalism.UG.P.wlocal_global` PROOF-READ; `wlocal_local`, `wlocal_main` STATEMENT-READ; `wlocal_good_E`, `wlocal_eval_rowGen`, `coeff_rowGen_mem_weyl` PROOF-READ (Wlocal.lean 10-120). The local case of L12(a) is printed with my own argument for the diagonal factor (generators are row weight vectors); the Lean uses a pivot decomposition (`wlocal_main`, not read): INFERRED route, checked by hand. `G.LatticeSystems.lc_main` STATEMENT-READ (replaced by the paper's `res:P7.S7.R40.L3`, edge bases); `G.LatticeSystems.la_extO` PROOF-READ; `Pf.la_tw_diag`, `G.LatticeSystems.lb_tensor`, `G.LatticeSystems.lb_zpow_sum`, `Pf.tenV_scale` STATEMENT-READ (the product over letters and places is written directly).
- Paper results used: P5.S2.R10 (b), P5.S2.R11 (c), P7.S7.R40.L1 (a), (b) (row-weight dominance bound for the bideterminant basis), P7.S7.R40.L3, P7.S7.R01 (b), P7.S7.R01.rem (i), (vi).
- Downstream: the theorem's proof now says that L13 supplies the hypothesis of L2(b), (c), L7, L9, L10 (statements of L7, L9, L10 unchanged; they keep the inclusion as a hypothesis, now always satisfied).

### Ledger res:P7.S7.R41a.L5.ledger (L5 (a)-(e))
Items and kinds:
1. Normed extension of K_c (|x| <= 1 iff x in O_c, |p| = 1/p, a root of X^{p^2-1} = p): kind (2) CLASSICAL plus a short argument. New lemma `res:P7.S7.R41a.L16`; the real valuation attached to the rank-one valuation ring O_c is constructed in the proof (a few lines); the extension to an algebraic closure of the completion is cited (Neukirch, Algebraic Number Theory, Ch. II); Appendix A request 2. Lean: `Pf.nm_restNorm_of_place`, `Pf.nm_restNorm`, `Pf.nm_pinv_of_eO`, `Pf.nm_ext` PROOF-READ (NmPinvOfPlace.lean read); `Pf.nm_abs`, `Pf.nm_extG` STATEMENT-READ; `Pf.ea_geC_of_norm` PROOF-READ; `Pf.ea_NormExt` (structure) read.
2. Translation of (A2c) to the hypotheses of P7.S3.R08/R16 and the cocycle constant: kind (1) WRITTEN ELSEWHERE NOW (P7.S3.R08, rem:P7S3b.lawexists, Step 1 of P7.S3.R16) plus classical Witt vector facts (kind (2), Serre, Local Fields, Ch. II; Appendix A request 1). New lemma `res:P7.S7.R41a.L14`. Lean: `Pf.restBeta` PROOF-READ (it uses `WModel.complete`, `Top.lawExists`, `witt_teichmuller_root`, `Top.betaIsG` = P7.S3.R08, `sx_unrOK`, `sx_betaHyp`, `integralExp_of_equiv`, all STATEMENT-READ); `RestBeta`, `Pf.E0`, `Simeq`, `inParam`, `BeProp` (defs) read. The first root carries DworkLemma as an (unused) hypothesis; the printed lemma drops it (stronger form, said after the Lean line).
3. Clauses (d) and (e) (Gaussian-class statements over an arbitrary extension (K', varpi', R')): kind (4) REAL ARGUMENT WRITTEN. New lemma `res:P7.S7.R41a.L15` (ring form of P7.S3.R10.L2: (a) mu has coefficients in Z[varpi'] and mu = alt mod p; (b) exact identity exp(-Sum G)(sub) = exp(-varpi'^{p+1} hh(u)/p) V with V R_p-integral; (c) class membership with R'-integrality), proved by running the proof of P7.S3.R10.L2 (with P7.S3.R05 (d), (e), P7.S3.R04, P7.S3.R10.L1) in ring form; the integrality facts are: exponents m(i,l) >= p+1 (from P7.S3.R05 (d)), varpi'^{(p+1)n}/n! in Z_(p)[varpi'] (Legendre), and the congruences of P7.S3.R10.L1 (which use only sigma(y) = y^p mod pW, mu = alt mod p, binomial congruences and (Omega3)). Then Steps 1-3 of the proof of L5. Lean: `Pf.restGc` STATEMENT-READ (statement `RestGc` read: exactly the identity of L15(b) with R_p-integral V); `Pf.exists_mu`, `Pf.th_reduce`, `Pf.restGcA` STATEMENT-READ; `Pf.restSExp_of`, `Pf.restSExpA_of`, `Pf.baseChange_preserves_unitary_of`, `Pf.expansion_all_places_of_computation` PROOF-READ (DworkExponentialRestrictions.lean read); `Conclusion1`, `SConcl`, `InClass`, `hhS`, `sSer`, `Rp`, `ThZ`, `ExpansionsMultiply`, `Sys.InProdA`, `Sys.hhA`, `Sys.sSA`, `atPi` (defs) read. The ring-form reading of P7.S3.R10.L1 is mine (checked step by step against the printed proof); the Lean proves the ring form directly (`restGc`, dominator 88, body not read).
4. Clauses (a), (b), (c) (place bounds): kind (1) WRITTEN ELSEWHERE NOW (P7.S3.R16 (1), (2), (3)) plus kind (4) identification written (proof of L5, Steps 4-7: hypotheses (K1)-(K6) for K_0 = Frac W, beta~ = beta o L, K = K', U_0 = U^L, Phi = Phi_{j,v}^L; the frame C_s = [nu(s,1)], h_{s,c} = ht_{v,j+1}(s,c) <= N_j (as nu_{v,j+1}(s,i) = 0 for i > N_j); P^{(i)}_v(I) = p^{N_i(h,I)} P_v(I) or 0; the numbers al, cap, ls, Lambda = de, G^exc = g_{0,v}(j+1), G^cap = g_v(j+1), Sum of al over even tops = alEven). Lean: `Pf.rests` PROOF-READ; `Pf.first_theorem_place_bound`, `Pf.second_lemma_place_bound`, `Pf.hecke_place_bound`, `Pf.ea_restSU` PROOF-READ (FirstTheoremPlaceBound.lean read); `Pf.ea_A1U`, `Pf.ea_lowN`, `Pf.ea_Rp_le_ball` PROOF-READ (EaGeCOfNorm.lean 1-210 read); `ea_BrJet`, `ea_BrScale`, `ea_BrClass`, `ea_BrNum`, `ea_colN`, `ea_hts`, `ea_hp`, `ea_Exp` (defs) read; `Pf.ea_A2U`, `Pf.ea_BU`, `Pf.eb_brJet`, `Pf.ea_brNum`, `Pf.ea_brScale`, `Pf.ea_brClass` STATEMENT-READ. The Lean applies generic forms of R16 (`kernel_a_one_generic` etc.) to the class membership; the printed proof applies P7.S3.R16 as stated (same inputs; said in the retitled remark). The identification of heights, numbers and the scale factor was redone by hand (as in the precedent P7.S4.R03).

### Ledger res:P7.S7.R41a.ledger (final remark)
1. Item (i), the inclusion: resolved by L13 (kind (4), see above).
2. Item (ii), L5: resolved (see above).
3. The root `stmt6G`: kind (1), WRITTEN ELSEWHERE (`res:P7.S7.R13a.L6`, already cited); kept as one sentence in the retitled remark, without Lean identifier in running text.
The theorem's proof now opens with the sentence saying that L13 and L5 supply these inputs.

### Flagged proofs, editors' items, status sentences
- audit_P7_i.md: no proof repair for P7.S7.R41a (only P7.S8.R09.L5, another file). Review findings not repaired before this pass: 4, 5 (the ledgers; now resolved) and 12 (letter reuse).
- Editors' item "Notation proposals / letter reuse (W6/C.1)": dismissed. Every reused letter is bound where it is used and the local symbols are declared in the conventions paragraph; a global renaming would touch every result of the subsection and is a blueprint-level notation decision. In the new text the one clash inside a proof (cocycle constant c against column index c in the proof of L5) is avoided by writing c_beta.
- No status sentence ("not yet written", "later", "deferred", "planned", "not reconstructed") remains.

### DELEGATED TO THE FORMALIZATION
None added (no new LeanRef pointers).

### Build
`build_section.py ... --name P7_S7_j_close`: OK, 37 pages (was 30), 0 undefined control sequences, 0 multiply defined labels, 66 undefined references (17 distinct labels, all in other files and all present in label_index.tsv), 16 overfull boxes (max 42 pt, the largest pre-existing in D2).

## EDITORIAL, 2 DEC 2026

Job ED7_c (editorial pass; brief `build/scratch_appx/edit_for/P7_S7_j.md`).

### Appendix A citations
- `res:A.10.10` (Witt vectors, strict p-rings, Teichmueller representatives), part (a) with kappa = Fbar_p, is now cited in the proof of `res:P7.S7.R41a.L14` (a), in place of "(Serre, Local Fields, Chapter II, Sections 4 to 6)". Checked: (a) states that W(kappa) is a complete DVR with maximal ideal pW and residue field kappa, that K_0 has characteristic 0, is complete for |y| = p^{-v_p(y)} with |K_0^x| = p^Z and unit ball W(kappa), that the Teichmueller representatives of kappa^x are the roots of unity of order prime to p (so a primitive (p^2-1)-th root exists), and that the Frobenius is an automorphism with F(z) - z^p in pW; these are exactly the facts used for (K1) there, sigma being the Frobenius of W(Fbar_p) by the conventions of this subsection.
- `res:A.10.10` (a) is also cited in the proof of `res:P7.S7.R41a.L15` (b), for the congruence sigma(y) = y^p mod pW(Fbar_p).
- `res:A.4.15` (completion of an absolute value; unique extension to algebraic extensions of a complete field) is cited in the proof of `res:P7.S7.R41a.L16`: (a) for the extension of |.| to the completion of K_c (existence only; the uniqueness clause of (a), which needs continuity, is not used), (b) for the unique extension to an algebraic closure K' of the completion. The Neukirch reference and its parenthetical gloss were dropped (the entry carries them). One clause was added: the extension is ultrametric since |n| <= 1 for n in Z (entry (b) does not say "ultrametric", and the statement of L16 asserts it).
- `res:A.4.15` is not used in `res:P7.S7.R41a.L14` (the place named in the brief): there the absolute value on K_0 is defined directly as p^{-v_p}, and its completeness is part of `res:A.10.10` (a).

### Requests applied
- From P7_S5_e (passes 1 and 2): preamble of `res:P7.S7.R41a.D3` "In (A2) to (A11)" -> "In (A2) to (A9)". Lean read: `Formalism.MainNotions.FormalGroupSystem.admitted` (13 conjuncts adm1, adm2, adm2b, adm2c, adm3, adm3b, ArchimedeanSignatureMatching, adm5, MinkowskiCounting, adm6, adm7, adm8, adm11 = printed (A1) to (A9) with (A2b), (A2c), (A3b), (A5b)), `adm11` (= Low(j,v,0), printed (A9)), `adm8`. Aligned with it: the remark after the Lean line "The numbering (A1) to (A11)" -> "(A1) to (A9)", and the introduction "tied by eleven admissibility conditions" -> "thirteen" (the remark already says thirteen clauses). No printed statement of a numbered result changed (the clause list is unchanged; only the range in the preamble).
- From P7_S8 (pass 1), records of (GC): obsolete; the records are now unfolded in `res:P7.S8.R08.D1` and the ledger items are proved in P7_S8 (L7 to L10).

### Build
`build_section.py ... --name P7_S7_j_ed2`: OK, 37 pages, 0 undefined control sequences, 0 multiply defined labels, 70 undefined references (all to other files; `res:A.10.10` and `res:A.4.15` exist in P15_S10.tex and P15_S4.tex).
