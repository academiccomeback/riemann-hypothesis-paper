# Statement audit N4S_d (batch of 7 Dec 2026 edits), 9 Dec 2026

Scope: 9 results (statement audit, blind against the first Lean root) and 20 changed proofs (proof-level check against the 2 Dec files).
Blind notes written before the printed statements were read closely: `build/scratch_audit_N4S_d/blind_notes.md` (R13.L2). For the other results the Lean was unfolded first in the session; the scratch scripts are `blockdiff.py`, `leanrefs.py`, `domcount.py` and `cone.py` in that directory.

## Statement verdicts

| id | file | first Lean root | verdict | what differed | what was changed |
|---|---|---|---|---|---|
| res:P10.S7.R11.ledger | P10_S7_c | (remark; entry points listed) | EXACT | All 21 `\LeanRef` names exist. The counts were recomputed from the dominator tree (subtree sizes and line spans of the entry points): items 84, 74, 28, 111 and 31 declarations; 328 in total, 6,663 lines. The remark prints about 85, 75, 28, 110, 30; about 330; about 6,700. The step references match the current proofs of L2 to L6. | none |
| res:P10.S7.R13.L2 | P10_S7_d | `coreU_holds : CoreU`, `secU_holds : CoreU -> SecU` | EXACT | (i) is CoreU clause by clause: l a non-zero-divisor, l-adically complete (separated), phi(u)=u^q, 0<q, the hypothesis for n >= n0, and the exponent n0+2N n0. (ii) is SecU with IsSecQ unfolded: k is chosen before d, A, A'; mod u_c on Q and Q'; the frob identity with fA, f0 and phiA. The W(F_{l^a}) of the datum is W(k_K) because O_K is isomorphic to W[[X]]/(E_p). | none |
| rem:P10.S9.R01.notes | P10_S9 | (remark on `galoisLocalGlobalStrong_recParameter`) | EXACT | The new text of (b) matches `PlaceBridge.exists_locBridge`: K_w = Q_l(j(E)), L0 is the normal closure, O = O_{L0}, and the statement allows any LL >= L0. The defaults in (c) were checked: `CG.infChar` (replicate a 0), `WeilDeligne.wdOf` (diagonal trivial class), `Pst.wdAt` (`trivWD` if not pst). | none |
| res:P11.S2.R14.rem | P11_S2_c | (remark on `crystallinePeriodBound_all_constant_ge_forty`) | EXACT | The 5 classical hypotheses and the quantification over HW, F, Cm and C >= 40 are as stated. The new sentence was checked on the dependency cone of `theoremT_all_records` (6,507 declarations): the only Wach-related names in it are the types `HWOf` and `LocWach`, and it contains none of the Local Theorem B/C entry points or their inner theorems. (b) is the `hS` field of `CorollaryALocal`. (c) is `Nat.Coprime (orderOf a) p` with orderOf = 0 for infinite order. | none |
| res:P12.S2.R01.rem | P12_S2_f | (remark on `lemmaK_litN_alt`) | EXACT | The claims about the formalization hold: the root takes `LiteratureRankNHypothesis`, and the cone contains no algebraic K-theory and no Quillen--Lichtenbaum (the only "quillen" hits are homological-stability lemmas). Observation only: the 7 Dec edit deleted the caveats "citations to verify". The years given (Soule 1979, 2003 Doc. Math.; Dwyer--Friedlander 1985) are right as far as I know, but I could not check the primary texts. | none |
| res:P13.S4.R15.L18 | P13_S4_a | `EtaleWeightGaps.deepC` | EXACT (a correctly proved form with fewer hypotheses) | deepC holds for an arbitrary j (`dimY`, `Wt.size` use truncated m-j, which is the printed max(m-j,0)), arbitrary real p and Pd, and has the bound rz*((2Gc+Prw+p+3/2(Pd+PO))*size) with PO = 19 f r^2 L + 198 f^2 L. The printed hypotheses are consequences of SetC, TiedW, TiedZ, DeepHerm, DeepSubMul, DeepLogD, PageGd, hlat, hLAM and hS2, which are written there with log 0 = 0 (the paper's mx and N forms are weaker). | none |
| res:P13.S4.R15.L19 | P13_S4_a | `EtaleWeightGaps.rLa_tsum_le_comb` | EXACT ((a) is the root with fewer hypotheses; (b) is `sumGC4`) | rLa equals R(Ila.toNat + [j<m] T max(0,c)/(2 iet) Net) + gaussC + lenQ.toNat. `Heights` forces Ila to be finite. The y/0 = 0 convention is stated. For j = m, `TiedQ` forces rq = rhoP = 0 (`rhoP_eq_zero_of_rho`) and `lenQ_of_ge` gives lenQ = 0, which matches the printed convention rho_q = q_lambda = 0. D_1 and P_q match PP0v and PPv; cc matches c_*. | none |
| res:P13.S4.R15.Rem | P13_S4_a | (remark on `theorem_zero_of_refined_inputs`) | EXACT | `Conclusion1OfComb4` covers 1 <= j <= m, and its j = m branch is `hM (..) (hDm ..)`. `theorem_zero_of_named_inputs : Conclusion1OfComb` has its et conditions (`TiedEt`, `CombBound`, `Heights`, `QAt`) only under j < m. The new list (L18 added) and the clause "L19 for all 1 <= j <= m" agree with the current L18 and L19. | none |
| res:P14.S4.O12.D1 | P14_S4_f | `Formalism.L2.Forms.ColsTiedSym` | EXACT | The new (T0) to (T7) were checked field by field against `ValTied` (eY, de, Fi, rat, lat, ipV, dil, dilT), `NormTie` and `BwTie`. IsTr direction: F(gamma g kappa, sigma(gamma) theta) = chi(kappa) F(g, theta). `Frames` = prod GL_k(C); `IsON` is +-1; `subP` is P(Upsilon z); `detShift` is the last entry (0-based N-1). `Ld` is the dual lattice and `Lk` = Lambda + P_v Lambda^#, with P_v = ker res_v. `levelVL` = U(J) cap stab(L_b), and `embS` = s o j_E o gal^-1. sigma_0 o j_E = phi_0 holds by P3.S4.R02 (P3). (TF1) matches `AtTTied.tauOf` and `seenP`. Not re-derived: the identification of `C.wt` with abs(Gamma_{0,c})^-1 (that text predates the edit). | none |

Totals: 9 audited, 9 EXACT, 0 DEVIATION, 0 WRONG, 0 NOT CHECKED.

## Proof-level check (changed proofs, statements unchanged)

| id | changed passage | verdict | action |
|---|---|---|---|
| res:P10.S7.R11.L1 | small-trace divisibility, now in the order open mapping, then trace non-degeneracy; carrying step (b) | correct; matches `SmallTrace.finiteRing_sq_sub_mul_sq_eq_of_card` (exists_ball_sub_image, trace_zero_of_finset, eq_zero_of_trace_mul_eq_zero_semisimple_rep) and `galoisRepTuple_span_saturation_bound` | none |
| res:P10.S7.R11.L7 | Bezout made explicit; v_l(m!) <= m (now true also at m=0) | correct | none |
| res:P10.S7.R11.L2 | (b) B_st^{G_K}=K_0 argument; M_nil = -l^k y sign; (c) threshold N_0 for the twist; the disc map gamma | the steps are correct (`kummer_not_coboundary`, `exists_twisted_modification_at_E` has `forall N0, exists N >= N0`, `wseed_of_periods` uses `isUnit_l_disc`). The wording was wrong: `exists_acris_ring_hom_bounded` gives norm(gamma x) <= 1, not a "norm-nonincreasing" map | REPAIRED: "norm-nonincreasing ring homomorphism" replaced by "ring homomorphism ... with norm(gamma(x)) <= 1 for all x in A_cris"; added "(l is a unit of D_A(r_disc))" for the rescaling by l^{-c_2} |
| res:P10.S7.R11.L3 | Step 3 rewritten (H_1, A_H, Lambda, H_S, beta); Step 4 decomposition x = c + X x_1; [eps] in IsPer | correct; matches `BKLim.exists_beta_of_disc_cocycle` (mat_lift, mat_approx, m = m0+1), `exists_invariant_lift_mod_E`; `BK.IsPer` uses an arbitrary eps with IsEps | none |
| res:P10.S7.R11.L4 | Step 1 congruence on inc_W(Y)inc_W(ev(R)Q); Step 3 upward induction with S(i) | correct; matches `twisted_matrix_congruence_lift_sequence`, `exists_right_inverse_mod_pow_of_ev`, `breuilKisin_beta_next_coeff_theta_mem` | none |
| res:P10.S7.R11.L8 | multiplication by l^N v^N w_0^N | correct (checked algebraically) | none |
| res:P10.S7.R11.L5 | (ii) slope-2N divisibility and U := f_I(tau)^{-N} f_I(Y) Q; (iii) retraction p and the maps F_v | correct; `primePow_dvd_tiltUniformizer_pow_acris_eventually` (c*n+M), `exists_invariant_unit_matrix_bcris_frame`; F_v equivariance and F_v(e)=v checked | none |
| res:P10.S7.R11.L6 | Step 2 explicit U = theta(V_0) diag theta(V_0)^{-1}; IsHT gloss; S(0) at m=1, k=1 | correct (u is determined by the second identity of `adaptedBasis_theta_and_poles`; the gloss is `BKLim.IsHT`; `CovClose.lay_pos` is about layer 1) | none |
| res:P10.S7.R11 | coefficient-field invariance remark | correct | none |
| res:P10.S7.R13.L1 | finite T_0 spanning argument; step pointers to L1 | correct | none |
| res:P10.S7.R13.L3 | Step 1: f_I(eps) = I mod u_c, u_c divides g(u_c); defect equation now with f_0(A) ... f_0(A') (was f_A, wrong); slope argument | correct; matches `frobenius_equation_of_twisted_cocycle_defect` (A0 = f0(A), e0 = f0(E)); `FixUr` = fixes K cap Q_l^ur | none |
| res:P10.S7.R13.L4 | XX' = I then X'X = I, trace identity | correct | none |
| res:P10.S7.R13.L5 | exchange step of the bounded-basis construction; finite unramified subextension | correct (ultrametric exchange checked) | none |
| res:P10.S7.R13 | fixing K_w cap K_ur | correct (`FixOf`, `FixUr`) | none |
| res:P10.S7.R14 | sphOps in Z[q_w^{-1}], l-integrality; places apart from S_0; R08(b)(i); (iii) evaluation at coordinates | correct; `Cong.SphOps`; R07 (iii), S6.R10 (d)(ii), R08 (b)(i) say what is used; the power-sum calculation checked | none |
| res:P10.S7.R15 | Hensel (A.4.16) with g'(n) a unit | correct | none |
| res:P10.S7.R16 | field hypotheses of R14; satPol identity | correct | none |
| res:P10.S9.R01 | dim y = n; (3) forces w divides l; spherical clauses for every weakly attached rho; R21 (a)-(f) pointers | correct; S8.R16 (1)-(2) and S8.R21 (a)-(f) say what is used | none |
| res:P13.S4.R15 | "L19 (a)-(b)" | correct; the hypotheses of the theorem imply those of L19 (a) and (b) | none |
| res:P14.S4.W02.L2 | Unicode subscript replaced by \textsubscript{2} | correct; `ComplexDataConditionsBaseLevel.what₂` exists and gives the H2/H4 clauses | none |

proofs_checked = 20, proofs_repaired = 1.

## Details

No DEVIATION or WRONG statement, so no Lean is pasted for a correction. The Lean statements used for the verdicts were taken from `rhq.py sig/src` in the session. The ones that decided the two delicate points are these.

CoreU (R13.L2 (i)), pasted from `rhq.py src UpperTheory.Gal.ClosedPhiFromClosedTrace.CoreU`:

    ∀ (R : Type) [CommRing R] (d l q N : ℕ), (∀ x : R, (l : R) * x = 0 → x = 0) → IsAdicComplete (Ideal.span {(l : R)}) R →
      ∀ (φ : R →+* R) (u : R), φ u = u ^ q → 0 < q → ∀ (α α' β β' Γ : Matrix (Fin d) (Fin d) R),
      α * α' = ((l : R) ^ (2 * N)) • (1 : Matrix (Fin d) (Fin d) R) → β * β' = ((l : R) ^ (2 * N)) • (1 : Matrix (Fin d) (Fin d) R) →
      (l : R) • (α - β) = u ^ q • Γ → ∀ n₀ : ℕ, (∀ n, n₀ ≤ n → (l : R) ^ ((2 * N + 1) * (n + 1) + 1) ∣ u ^ (q ^ (n + 1) - 1)) →
      ∃ Q Q' : Matrix (Fin d) (Fin d) R, Q * Q' = (l : R) ^ (2 * (n₀ + 2 * N * n₀)) • (1 : Matrix (Fin d) (Fin d) R) ∧
        (∃ Y, Q - (l : R) ^ (n₀ + 2 * N * n₀) • (1 : Matrix (Fin d) (Fin d) R) = u • Y) ∧
        (∃ Y, Q' - (l : R) ^ (n₀ + 2 * N * n₀) • (1 : Matrix (Fin d) (Fin d) R) = u • Y) ∧ Q * β = α * Q.map φ

The j = m branch of `quotC` (L19), pasted from `rhq.py src ...quotC`:

    · obtain ⟨hs, h0'⟩ := lenQ_tsum_of_ge (X := X) G (not_lt.1 hj) K.CRm T (cc D large₂ C2 A2 CR wL)
      refine ⟨hs, ?_⟩
      have hrq : G.rq = 0 := by
        rw [tQ.1]
        exact rhoP_eq_zero_of_rho (rho_eq_zero_of_ge (not_lt.1 hj)) _ _ _ ka

The repaired passage (P10.S7.R11.L2), pasted from `rhq.py sig GlobalTheory.T.exists_acris_ring_hom_bounded`:

    ∃ γ : Per.Acris l →+* bk.DA bk.ρ₀, (∀ a : Ainf l, γ (algebraMap (Ainf l) (Per.Acris l) a) = bk.iA a) ∧ ∀ x, ‖γ x‖ ≤ 1

## Compilation

`build_section.py sections/P10_S7_c.tex --name P10_S7_c_audit4`: OK, 27 pages, 0 undefined control sequences, 0 multiply defined labels, 18 undefined references (to other files, expected). No other section file was changed.
