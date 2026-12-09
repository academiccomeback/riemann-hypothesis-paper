# Statement audit W2D8_a

Scope: the 22 results listed for batch W2D8_a in P8_S6_c, P9_S4_a, P9_S4_b, P9_S6_a, P9_S6_c, P9_S7_c, P9_S8_b and P9_S8_e. Each verdict compares the printed statement with the first Lean root on its `\Lean` line (for the remark P9.S6.R11.Rem, the first `\LeanRef`), with structures and predicates unfolded. Where a printed result has parts that come from later roots, those roots were read too. Results that the 2 Dec audits left NOT CHECKED (P9.S8.R06a.D1, R06a.L2, R08.L3, R09 in audit_FA9_05) were judged here on fresh evidence.

Totals: 5 EXACT, 11 DEVIATION, 6 WRONG, 0 NOT CHECKED. 17 statements were corrected. No corrected statement needed a Ledger remark of its own; two neighbouring proofs (outside the listed results, not edited) now need repair because of corrections here (see the end).

Files changed: P8_S6_c, P9_S4_a, P9_S4_b, P9_S6_a, P9_S6_c, P9_S7_c, P9_S8_b, P9_S8_e. Every changed file compiles with 0 undefined control sequences (`build_section.py --name <key>_audit`): undefined references, all to other files, are 21 (P8_S6_c), 5 (P9_S4_a), 36 (P9_S4_b), 49 (P9_S6_a), 105 (P9_S6_c), 38 (P9_S7_c), 12 (P9_S8_b), 100 (P9_S8_e).

## Table

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P8.S6.R11.L17 | `T.exists_unit_vector_orthogonal_instance_rank_three` | DEVIATION | (iii) used "local character of conductor exponent c_u" without the Lean convention: ψ_u non-trivial, continuous, unitary, with ψ_u(tO)=1 exactly when ord_u(t) ≥ −c_u. | Convention written into (iii). |
| P8.S6.R11.L19 | `T.unitary_iwasawa_integration_formula_real_place` | WRONG | (i) integrand used Π_j (f real places) of the signed ratio det(m\|W_i)/det(m\|W_{i−1}); Lean (`IwasawaFormula`, `layerProd` with f=1) uses one real place and absolute values. (ii) did not say which N_v, M_v, measures are meant. (iii) "adapted decomposition" and slab volume were left vague; Lean `IsAdapted` fixes T_i, T'_i, T_0 with the J-orthogonality relations, Λ_{x_f}=ΣT_iΛ_i+ΣT'_iΛ_i^∨+T_0Λ_{0,x_0}, and `slabVol` is the covolume of Aut(Λ_i) by left multiplication on {1 ≤ ∏_w\|det g_w\|² < e} for ∏_w\|det g_w\|^{−2j_i}dg_w. | (i) Π^{(1)}_j with absolute values; (ii) flag W_{v,i} named; (iii) J_0 datum, adapted decomposition, Aut(Λ_i), slab measure and covol(Γ_{0,x_0}) in G_{0,∞} stated as in Lean. |
| P8.S6.R11.L20 | `T.exists_adaptedBasis_saturatedIsotropicFlag` | WRONG | (i) claimed one can move an adapted basis to chosen class representatives and that flags with equal representatives are G(F)-conjugate. Lean: for every x_f and saturated isotropic S there is an adapted decomposition w.r.t. J_0; for Λ'_i=γ_iΛ_i and x'_0 ∈ G_0(F)x_0K_{0,f} one also exists; and equal (Λ_i, x_0) give γ ∈ G(F), k ∈ K_f with γx_f = x'_f k and τ'(γg,x'_f)=τ(g,x_f). | (i) rewritten to the Lean statement. |
| P8.S6.R11.L21 | `FlagMeas.UnfoldBound` | DEVIATION | Lean needs 1 ≤ a; T_j(B) and vol(GL_{j_i}) were not defined in the statement (Lean `glVol` = sum of slab volumes over GL_{j_i}(E)-classes of O_E-lattices). | Added a ≥ 1, the definition of T_j(B), and vol(GL_{j_i}) = Σ slab(Λ). |
| P8.S6.R11.L22 | `DeepCover.unipotent_orbit_cover` | EXACT | — | none |
| P8.S6.R11.L23 | `T.exists_continuousRowRepresentatives_lowestKType` | WRONG | "lowest-K-type assumption of (D4)" is weaker than Lean `IsKTypeOf`, which requires the K_v-type of highest weight Λ_v to occur with multiplicity one (H_v^low a single irreducible K_v-type). | Multiplicity-one hypothesis stated. |
| P9.S4.R01 | `Out.AdmBase` | WRONG | Expansion w^k·σ\|_{G_e} = Σ π_e^*(φ_α\|B_e)·ϑ_e(α)^{−1}; Lean has ϑ_e(α) (no inverse). B^♮: s(χ) trivialises (c(χ)_F,b)^*Λ(L_F)^{−1}, not Λ(L_F). | Both corrected. |
| P9.S4.R11.L6 | `T.exists_unitary_fourier_system_traits_family` | WRONG | Paper: a "W_8-theta Fourier system" with W_8-linearisations. Lean: `VSys (H.bar) (min p q) !![(1:ℤ)] ((n^j)^2) …`, i.e. weight matrix W=(1), 1×1. | Title and statement now name the unitary theta Fourier system with W=(1) (q_W(β)(μ)=β(μ,μ)) and W-linearisations. |
| P9.S4.R11.L3 | `UChartSmooth.smooth_and_snc` | EXACT | — | none |
| P9.S4.R09.L5 | `T.exists_tautological_chart_at_siegel_blowup_point` | EXACT (stronger form, proved) | The printed form is stronger than the first root; it is exactly `T.exists_preChart_siegel_normalizedBlowup`, which is proved. Suggest adding that name to the `\Lean` line (not done: outside the statement). | none |
| P9.S6.R01.D2 | `AnForm.M.FinHolAtlas` | DEVIATION | limNum(w) is a `limUnder`; the paper did not say it is only meaningful when the limit exists. | "(defined when this limit exists)". |
| P9.S6.R01.D3 | `Ar.IsCptGen` | DEVIATION | HT co-lattice: x was free; Lean binds an n-torsion point x ∈ G(Ω) via ξ and asks for a regular function on an open containing the zero section at p whose values on n-torsion points over algebraically closed fields match Weil_P(n,x,·). | Quantifier and domain stated. |
| P9.S6.R01 | `Ar.Top.RootModel` | WRONG | L(λ,s) was defined as Σ_a coef_M(λ,s)(a)x_a; Lean `linA` is −Σ_rλ_rx_r + s·x_none, with coef carrying s/k_A through k_A^{−deg_none}. Quantifier order in (I1), (I2), (A1), (I3) was lost (Lean: ∃C; ∀α ∃s0,C ∀B,c,λ,s). (I7) generic nefness is of L(λ) for every dominant λ and of A. FixedData b_f(s) are families {0..r_D(s)−1} → Li_f, not bases. RootOrigin sing_r and GoodOrigin effectiveness condition were imprecise. | All of these written as in Lean. |
| P9.S6.R04.L2 | `T.exists_holomorphic_section_of_analytic` | EXACT (stronger form, proved) | Printed form follows from the `An.of_local` construction. The Lean "Given" bundle has more published inputs than the paper lists (true classical inputs; noted only). | none |
| P9.S6.R11.Rem | `T.flat_zero_from_resolution_and_gaga` | DEVIATION | Counts: "about 450 declarations in its local subtree" (index `dom` = 4) and "5 direct declarations" for `T.hodge_gram_bound_near_boundary` (dom = 5). | "4 declarations in its local subtree, the rest of the chain being shared with other users"; "5 declarations in its local subtree". |
| P9.S7.R13.L17 | `PositivityTheory.Xgn.test_order_sections` | DEVIATION | (iii) quantified over a ∈ F without the MulChar convention; Lean quantifies over a ∈ F^×-relevant values with χ_τ(0)=0. | "for all τ∈Υ and a∈F^× (at a=0 one has χ_τ(0)=0)". |
| P9.S7.R13.L18 | `T.arith_variety_model_prime_total` | DEVIATION | (iii) the matrices H_m, E_g were described loosely; Lean: H_m ∈ M_{g×2g}(R_C), E_g ∈ M_{2g}(R_C), E_g^T = −E_g invertible, H_mE_g^{−1}H_m^T = 0, E_g ≡ Weil pairing matrix mod p, H_m ≡ Hodge–Tate image coordinates mod p. | Written as in Lean. |
| P9.S7.R13.L9 | `T.family_pos_of_hodge_tate_inputs` | DEVIATION | Input list did not match Lean `FamilyExistsPos`, which takes exactly five inputs. | The five inputs named (Fargues A.9.11, quotients by finite flat subgroups, Zarhin A.9.7(f), Hodge–Tate datum, ordinary-curve input). |
| P9.S8.R06a.D1 | `…Geo.Tor.Model` | DEVIATION | (a) `Model`, (b) `ArcIn`/`ArcWit`, (d) `IsTypeFn`/`FamilyUnif`/`HolArc`, `SumsAt`, `FSum`, `GenPts` match. Two faults: (b)(iv) the Lean `geom` clause takes r_0,z_0 with β(r_0)=√−d_0, β(z_0)=ζ_A in F_c ⊂ ℂ (not after b_F), compares τ(rt) with the image of r_0, and fixes the Tate root of unity to the image of z_0. (c)(iv) gave the analytic datum the laws of a holomorphic arc (torus shift, Riemann-bilinear orthogonality, representatives λ_A, λ_M — fields of `HolArc`, theorems `GtDict.shift`, `gtAn_orth_ker_iff`, `GtRep.exists_rep_and_shift` for `GtAn`) and omitted the actual `GtDict`/`GtAn` fields. | (b)(iv) rewritten to `geom`; (c)(iv) now lists `GtDict` (u, `isAH`, `isRig`, `ex_act`, `ex_ct`, `psi_val`, `ex₀_b`, `chi_val`, `add`, `onto`, `lin`, `ker`, `iota`, `eX`/`be_eq`) and new (v) = `SecFn`; torus shift marked as consequence, λ_A, λ_M as not part of the datum. |
| P9.S8.R06a.L2 | `ArcPts.Special.specPts_nonempty` | DEVIATION | `SpecPts`, `specPts_isFibAt`, `level_on_fibre`, `exists_cmp` (`Cmp`), `finrank_V_eq`, `nonempty_holArc` and `HolomorphicArc.main` give (a)–(c) with T ≤ T'_1 ≤ T' ≤ T_K ≤ T_arc. But `level_on_fibre` gives torsion compatibility only at w where π_w is surjective (and periodic); `IsFibAt.sec` realises each level-1 theta function, it does not "span". The r_0,z_0 hypothesis is equivalent to Lean's `hrz` given σ(ρ)=√−d_0 (β(O) is a ring), aligned with D1 anyway. | (a): "level-1 theta-realisation", torsion compatibility "at every w with Im w > T' for which π_w is surjective"; r_0,z_0 condition as in Lean. |
| P9.S8.R08.L3 | `FlagTan.kodaira_spencer_iso_flag_tangent_psi_set` | EXACT | (a) `KSIso (psiSet H)`; (b)(i) étale `eval₂Hom … cellCoord`; (b)(ii) `IsCechKS` with ev_P(Θ); (b)(iii) ∃ s ∈ ℚ^×, proof uses s=1 (`Rat.cast_one`); (c) `log_canonical_criterion_boundary` with `Modif` (smooth projective rel. dim d_Fl, iso over U_0, dense) and `CanId`; (d) `GapGe`, `CuspIso`, `FreeOnOpen`; κ_tan = `FlagTan.kap`. The bundle `Hypotheses''` contains more published inputs than listed (noted only). | none |
| P9.S8.R09 | `T.hodgeMetric_lieGram_isGood_mumford` | DEVIATION | (a) `IsGood Eb (openPart j) (lieGram …)` with `IsLieBase` (open immersion, f≫j = C.π, `Tied`) and `GoodEmb`; (b) `hodgeMetric_chernIntegral_eq_covolume_mul_flagDegree`; (c) `Published.MumfordProportionality` match. (d): `Proport` (limsup = vZero·vdm(λ), strictly antitone λ), `0 < vZero`, `EqVolume` match, but the formula v_0(Z) = covol(X_{σ,ι})·d_Fl!/vdm(u_std) reused σ, ι (data of X_0) for a component Z of the deep cover Y; `CompProport.invariant_volume_eq_covolume` gives covol of the component of Y.U σ_Y matching Z, for any good σ_Y, with d_Fl, u_std of Dw_j. | (d) states v_0(Z) with Y_{σ_Y,k} and the Dw_j constants. |

## Details for DEVIATION and WRONG results

### P8.S6.R11.L17 (DEVIATION)
Lean evidence: the local-density clause is stated for a non-trivial continuous unitary additive character whose conductor exponent is defined by triviality on t·O_{F_u} exactly when ord_u(t) ≥ −c_u. The paper used "conductor exponent c_u" with no definition, which admits other normalisations (e.g. the largest ideal on which ψ_u is trivial counted with the opposite sign). Change: the convention is now in (iii).

### P8.S6.R11.L19 (WRONG)
Lean evidence: `unitary_iwasawa_integration_formula_real_place` concludes `IwasawaFormula`, whose integrand is `layerProd` with f = 1 evaluated at (\|det(m\|W_i)\|/\|det(m\|W_{i−1})\|)^{−1/j_i}; the paper's Π_j has the factor f and used the signed (complex) ratio, which is not even real in general. For (iii) the Lean predicate `IsAdapted` names T_i, T'_i, T_0 with T_i^*JT_k = 0, T'_i^*JT'_k = 0, T_i^*JT'_k = δ_ik, T_i^*JT_0 = T'_i^*JT_0 = 0, T_0^*JT_0 = J_0, Λ_{x_f} = ΣT_iΛ_i + ΣT'_iΛ_i^∨ + T_0Λ_{0,x_0} and S_k = Σ_{i≤k}T_iΛ_i; `slabVol` is the covolume of Aut(Λ_i) = {γ ∈ GL_{j_i}(E) : γΛ_i = Λ_i} acting on the left on {1 ≤ ∏_w\|det g_w\|² < e} for ∏_w\|det g_w\|^{−2j_i}dg_w, and covol(Γ_{0,x_0}) is in G_{0,∞} for the D2 Haar measures. Changes as in the table. Proof: unchanged; it already argues with one real place and the adapted decomposition.

### P8.S6.R11.L20 (WRONG)
Lean evidence: `exists_adaptedBasis_saturatedIsotropicFlag` has three conclusions: existence of an adapted decomposition w.r.t. J_0 for every x_f and flag; existence again after replacing Λ_i by γ_iΛ_i and x_0 by an element of G_0(F)x_0K_{0,f}; and, for two pairs (x_f,S), (x'_f,S') with the same Λ_i and x_0, some γ ∈ G(F), k ∈ K_f with γx_f = x'_fk and τ'(γg,x'_f) = τ(g,x_f) for all g ∈ G_∞. The printed claim about "moving the basis so that its invariants are the chosen representatives" and conjugacy "fixing the x_f-coset" is not what is proved.

### P8.S6.R11.L21 (DEVIATION)
Lean evidence: `UnfoldBound` has the hypothesis 1 ≤ a; the set T_j(B) is the set of z of type (j,τ) (D8) with τ ∈ B; `glVol` is the sum of `slabVol` over GL_{j_i}(E)-classes of O_E-lattices. Note: the proof of the neighbouring L8 (line 324) uses vol(GL) as the Siegel value; this agrees with the slab sum through `GenLinVolume`.

### P8.S6.R11.L23 (WRONG)
Lean evidence: the hypothesis is `IsKTypeOf`, which asks that the K_v-type of highest weight Λ_v occur in π_v with multiplicity one, i.e. H_v^low is one irreducible K_v-type. "The lowest-K-type assumption of (D4)" in the paper only asks that Λ_v be a lowest K-type.

### P9.S4.R01 (WRONG)
Lean evidence: `Out.AdmBase` expands w_e^{⊗k}·σ\|_{G_e} as Σ_α π_e^*(φ_α\|B_e)·ϑ_e(α) and its B^♮ field has s(χ) trivialising (c(χ)_F,b)^*Λ(L_F)^{−1}. Both signs in the paper were inverted.

### P9.S4.R11.L6 (WRONG)
Lean evidence: the conclusion type is `VSys (H.bar : 𝓞 E → 𝓞 E) (min Dw.p Dw.q) !![(1 : ℤ)] ((n ^ j) ^ 2) (M.presheaf.stalk z₁)`; the weight matrix argument is the 1×1 matrix (1), not the 8×8 Siegel matrix W_8 (which belongs to the Siegel lemma P9.S4.R09.L4). Clause (ii)'s linearisations are then q_W-linearisations with q_W(β)(μ) = β(μ,μ). Changes: title, the system's description, "W-linearisations".

### P9.S6.R01.D2 (DEVIATION)
Lean evidence: `FinHolAtlas` defines limNum with `limUnder`, which returns a junk value when the limit does not exist. Added "(defined when this limit exists)".

### P9.S6.R01.D3 (DEVIATION)
Lean evidence: `IsCptGen`'s co-lattice clause is ∃ x (n-torsion point via ξ) ∃ open U ⊇ zero section at p, ∃ f regular on U with Weil-pairing values on n-torsion points over algebraically closed fields and df ≡ w mod n. The paper left x unbound and "local regular functions" unspecified.

### P9.S6.R01 (WRONG)
Lean evidence: in `RootModel`, `linA λ s = −Σ_r λ_r x_r + s·x_none` and the coefficient function carries s/k_A, read through k_A^{−deg_none m}; the paper's L(λ,s) = Σ_a coef(λ,s)(a)x_a mixed the two. The integrality fields are ∃C ∀B,c,m (I1), ∀α ∃s0,C ∀B,c,λ,s (I2), ∀α ∃s0 ∀… (A1, I3); the paper put the constants after the variables. `I7` asks generic nefness of L(λ) for every dominant λ and of A. `FixedData.b` is a family indexed by {0,…,r_D(s)−1}; `RootOrigin.sing` are Hermitian bundles of multidegree xdeg_RM(r) representing the Hodge metric on Λ^root_r with generator e(r); `GoodOrigin`'s effectiveness clause is the one now printed. Note: L(λ,s) is used only in P9_S6_a among the P9.S6 files (checked by search).

### P9.S6.R11.Rem (DEVIATION)
Lean evidence (index `decls.dom`): `T.flat_zero_from_resolution_and_gaga` has local subtree 4 (the rest of its 9,440-declaration cone is shared); `T.hodge_gram_bound_near_boundary` has local subtree 5. The paper's "about 450" and "5 direct declarations" were wrong or mislabelled.

### P9.S7.R13.L17 (DEVIATION)
Lean evidence: χ_τ is a `MulChar`, extended by 0 at 0; the identity in (iii) is for a ∈ F^×, and at a = 0 the Lean value is 0.

### P9.S7.R13.L18 (DEVIATION)
Lean evidence: the conclusion of `arith_variety_model_prime_total` gives g ∈ ℕ, H_m ∈ M_{g×2g}(R_C), E_g ∈ M_{2g}(R_C), E_g^T = −E_g, E_g invertible, H_mE_g^{−1}H_m^T = 0, E_g congruent mod p to the Weil-pairing matrix of G, H_m congruent mod p to the coordinates (in a generating family of the integral 1-form lattice of P_c) of the Hodge–Tate images of the torsion generators.

### P9.S7.R13.L9 (DEVIATION)
Lean evidence: `family_pos_of_hodge_tate_inputs` takes `FamilyExistsPos`, whose hypotheses are five classical inputs (Fargues's Hodge–Tate comparison A.9.11, quotients of abelian schemes by finite flat subgroup schemes, Zarhin's trick A.9.7(f), the Hodge–Tate datum, the ordinary-curve input). The paper's list differed.

### P9.S8.R06a.D1 (DEVIATION)
Lean evidence. (b)(iv): `ArcIn.geom` quantifies over r z : O with ((β r : c.F) : ℂ) = H.rt0 and ((β z : c.F) : ℂ) = zeta l.A (the inclusion F_c ⊂ ℂ, not b_F), compares τ H.rt with f (b r), and requires `(I.ζ l.A : F) = f (b z)` for the Tate isomorphism. The paper's "b_F(β(r_0)) = √−d_0" and "τ(rt) = τ(r_0)" differ when b_F does not fix √−d_0. (c)(iv): `GtAn a` extends `GtAn₀ a` (`be_eq`) which extends `GtDict` with fields `A`, `eX`, `u : HolUnif …`, `lam_eq`, `isAH`, `isRig`, `ex_act`, `ex_ct`, `psi_val`, `ex₀`, `ex₀_b`, `chi_val`, `add`, `onto`, `lin`, `ker`, `iota`, and `GtAn.sec : SecFn` (bijections SecB j (eX α) ≃ Theta j α with `IsFamFn`). There is no torus-shift, Riemann-bilinear or λ_A/λ_M field; those are fields of `HolArc` (`shift`, `riemann`, `levelA`, `levelM`) and, for `GtAn`, theorems (`GtDict.shift`, `gtAn_orth_ker_iff`, `GtRep.exists_rep_and_shift`). The `AnArc` fields (lattice, H_m, E_f bijective, χ semicharacter, F, c_t, B_an=T, ψ, b_e even) and `P0`, `N`, `Pw`, `EF`, `Theta`, `FSum`, `GenPts` match the printed (c)(i)–(iii) and theta-family paragraph.

### P9.S8.R06a.L2 (DEVIATION)
Lean evidence: `SpecLevel.level_on_fibre` concludes ∃ T' ≥ Ψ.T, ∀ w, T' < im w → Surjective (Ψ.pi w) → (∀ la, Ψ.pi w (Pw w la) = 1) → … ξ = Ψ.pi w (k⁻¹ • Pw w la); `exists_cmp` takes this conditional form as hypothesis. `IsFibAt.sec` realises each th ∈ Theta 1 0 by an algebraic section. The rest of (a)–(c) matches `SpecPts`, `IsFibAt`, `Cmp` (gam, h, EF_eq, h_act, Pw_eq, period, u_eq, ex_eq, levA, levM), `finrank_V_eq` (dim V_an = g from `IsTypeFn` and `hrz`) and the `HolArc` built in `nonempty_holArc` (y = ε∘γ, ex₀ = Λ.ex0 ∘ h⁻¹, T = max K.T T₂).

### P9.S8.R09 (DEVIATION)
Lean evidence: `proportionality_principle_compactification` gives `Proport Y.U ∧ ∀ Z, 0 < vZero Y.U Z`, where `vZero` is growth at u_std divided by vdm(u_std) and `topDeg = vZero · vdm`; `compactification_top_chern_eq_volume` gives `EqVolume`; `CompProport.invariant_volume_eq_covolume` gives, for each σ with `GoodEmb Y.d.c₂ σ`, a bijection q from components of Y.U σ to Comp(Y) with vZero(q k) = covol((Y.U σ).X k)·(dimFlag (Dw_j))!/vdm(u_std). The printed X_{σ,ι} was the X_0 data of the theorem's setup.

## Proofs that now need repair (outside the listed results; not edited)

- P9_S8_b, P9.S8.R06a.L1: proof of (a) should construct the data now listed in D1 (c)(iv)–(v) (Appell–Humbert, rigidification and ψ compatibilities of u, the torus-value formula of ex_0, and the section–theta bijection), as `ArcModel.nonempty_gtAn` does; it currently argues the torus shift and Riemann-bilinear law, which are now consequences.
- P9_S4_b, P9.S4.R11.L1 (proof, line 78) and `rem:P9.S4.R11.ledger` item (2): still describe the L6 system as a "W_8-theta Fourier system"; Lean uses W = (1).

## Other notes

- P9.S4.R09.L5: add `GlobalTheory.T.exists_preChart_siegel_normalizedBlowup` to its `\Lean` line.
- P9.S6.R04.L2 and P9.S8.R08.L3: the Lean published-input bundles (`Given`, `Hypotheses''`) contain more classical inputs than the statements list; these are true published theorems, so the statements are unaffected.
- P9_S7_c has an overfull box of 13.9pt at source lines 538–539, outside the audited results.
