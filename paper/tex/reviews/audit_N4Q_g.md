# Audit N4Q_g: proof-level check of the 5-7 Dec repairs (P10_S6_b, P10_S7_b, P10_S8_a, P10_S8_b)

Scope: no statement was in scope (results_audited = 0). This batch is the proof-level check only: every proof listed was diffed against `build/before_stageB/<key>.tex` (2 Dec), and each changed passage was checked against the Lean proof body of the result's root and of the lemma the passage concerns. Every new or moved `\LeanRef` was looked up (all exist). Citation-only changes got no Lean check.

Verdict key for this table: OK = the changed passages are correct, the proof still proves the printed statement, and the new pointers say what the sentence says. REPAIRED = an error in a changed passage, fixed in place.

## Table

| id | first Lean root | proof verdict | what changed 5-7 Dec / what was found | what I changed |
|---|---|---|---|---|
| res:P10.S6.R06.L2 | LateralTheory.DivDb.Chain_of | OK | (b) `d_{I_N}f(Ys)` became `d_s f(Ys)`, which is correct by the chain rule with phi(x)=xs at x=I_N; (c) "non-vanishing q" was spelled out (correct); (d) `d_{I_N}x_{1,1}` became `d_{\lambda(I_N)}x_{1,1}`, which is well typed and correct. | none |
| res:P10.S6.R06.L5 | LateralTheory.Fin.Struct.intersectionNumber_baseChange | OK | The n=0 case is now argued: `Deg 0` gives a non-zero constant c with cI_N=0, so N=0. The old "vacuous" claim was false. Step 2's case split now matches `GradePf.lac_key` line for line (k!=i, l!=j, k!=l; the case i=l, k=j uses char 0; three lacunary cases). | none |
| res:P10.S6.R06.L7 | LateralTheory.Fin.Key.intersectionNumber_baseChange | OK | In (a) the roles of beta, beta' in B were swapped, and the new form is the one the argument needs; it agrees with `GenSpec_of`. In (c) the undefined X_0 was replaced by `\sum e_{0,i}p_i`, which is the hypothesis. | none |
| res:P10.S6.R06.L8 | LateralTheory.Fin.BigCorner.intersectionNumber_baseChange | OK | `FinEmbed_of` moved to the sentence "sum Q'_j Q_j = I_N", which is exactly its statement; the `goal_of` pointer was dropped. The B_st step is elementary and written out. | none |
| res:P10.S6.R06.L9 | LateralTheory.Fin.DenseAlg.intersectionNumber_baseChange | OK | `Qn18.main` (Chain -> OpenCoset) moved from the continuity clause to the open-coset conclusion, which matches its statement. | none |
| res:P10.S6.R07 | UpperTheory.Gal.Int.Div.detEx_holds | OK | "compactness" became "finiteness" of the class set; the Lean `finiteDimensional_automorphicForms_unitary_of_type_level` uses `definiteUnitary_classSet_finite`. `\overline{\iota_\infty(s)}` became `\overline{\exp(s)}`, which is correct. | none |
| res:P10.S6.R08 | UpperTheory.Gal.Int.Div.gapLac_of | OK | The bound variable was renamed alpha -> gamma to avoid a clash with the tuple alpha. | none |
| res:P10.S7.R07 | UpperTheory.Gal.Int.Cong.congFinOdd_of_ex | REPAIRED | Steps 1, 3, 4, 5, 6, 7 were rewritten. Checked against `stepSt_of_ex`, `tyStep_pf`, `exists_level`, `exists_op/powOp/testOp/scale`. All 8 new pointers exist and match (`levFacts_holds`, `powNhds_holds`, `kerOpen_holds`, `isLevelAway_inf`, `exists_algebraicWeight_definiteUnitaryAutRep`, `exists_overPl`, `hasWeightAt_unique`). The "both bounds with one d" hypothesis in Step 3 is stronger than `StepSt` (IntW and IntL with separate d), and Step 5 delivers it, so this is fine. Faults found: (1) Step 4's averaging argument claimed psi "still fixed by H(u) for every u apart from w", but only the earlier places are justified; (2) the symbol P_iota(u) was used before the text says where it is defined; (3) Step 3 used W for an algebraic weight while W is the statement's set of places. | (1) changed to "at every earlier place u (since such u is apart from w, H(u) commutes with loc_a(w), and H(u) fixes phi_cur)"; (2) added "the set P_iota(u) of embeddings being defined in res:P10.S7.R04.L5 (b)"; (3) renamed Step 3's algebraic weight to W_mu (5 occurrences). |
| res:P10.S7.R08 | GlobalTheory.Cong.exists_limit_rep | OK | The nondegeneracy argument was redone with tr((BA)^k)=tr(A(BA)^{k-1}B)=0, then SA nil, then A=1*A=0. This is correct; the new pointer `trace_nilpotent_ascent` (TraceNilStep: char 0, all tr(M^m)=0 implies M nilpotent) matches. | none |
| res:P10.S8.R08.L1 | UpperTheory.TP.Tools_k | OK | Added: the vacuum-fixation proof of P4.S7.R17.L4(b), P4.S1.R05, and the pointers `tools_holds_k`/`hgtEx_of_k` (`Stab2Cpt_k -> HgtEx_k`); also that sigma_0 does not depend on the Haar measure. | none |
| res:P10.S8.R08.L2 | UpperTheory.TP.BrEx | OK | Added that g^T conj(g)=I is equivalent to conj(g)^T g=I by transposition, which is correct. | none |
| res:P10.S8.R08.L3 | UpperTheory.TP.RealPair_k | OK | The scalar Cartan frames (A_w=I, C_w=rho_w^{-1/2}I), the parity computation on the constant 1 (d/2+m_W/2), the derivative of act_1/act_2, and the explicit nabla-embeddings (both n<d and n=d) were all verified by hand. The `leftSub` pointer exists (a def). | none |
| res:P10.S8.R08.L4 | UpperTheory.TP.Rallis_k | OK | Z_pair is now written out; it agrees with `GlobalTheory.ThK.Dbl.kpair`. The unfolded integrand agrees with the `eqP`/`ez` steps of `rallis_k`. tau_0=sigma_0+Re(s_0)-d/2 agrees with `zero_of_half_pk (tau := t0 + s0.re - d/2)`. c=1 holds by unimodularity. | none |
| res:P10.S8.R08.L5 | UpperTheory.TP.NonVan_k | OK | The tail bound via mu_wt(A_S)->0 agrees with `tail_k`, including `emb_mem_k` for right K-invariance. The isotropic splitting was checked by hand (split case: C_0 P_0=I, C_0 Gamma conj(C_0)^T=0; inert case: antidiagonal block); it agrees with `IsIsoW`. The congruence identity agrees with `cong_key_pk`; the Iwasawa cut agrees with `cut_iwa_pk`. | none |
| res:P10.S8.R08.L6 | UpperTheory.TP.LiftAut_k | OK | Joint equivariance agrees with `thetaLift_weil_translate_equivariant`. `level_sch_k` gives an open finite-adelic stabiliser. The Zorn decomposition argument is correct. The linear-model computation (P^{-1}g_1^T P=g_0^{-1}, Q h_1 Q^{-1}=(h_0^T)^{-1}, the character inversions at split v) is correct. `locU_equiv_GL` matches. | none |
| res:P10.S8.R08 | UpperTheory.TP.K.tLiftK | OK | The pointer now goes to `tLift_of_k` (assembly from the seven ingredients); a Haar-measure independence remark was added. | none |
| res:P10.S8.R09 | UpperTheory.Gal.TP.twoUpOK_of_k | OK | Step 1: the construction of delta with delta a abar = D^{-1} by quadratic CFT is correct and agrees with `IsLine` (self-dual lattice). The unramifiedness of chi_{W,e} in Step 3 is correct. (b) now runs through Minguez (res:A.5.35): I re-derived the transposition and contragredient, the twist chi_W chi_X^{-1}, mu=chi_X^{-1}, the Satake multiset of tau_1 and that of mu o det_t, and the final B'. All correct. | none |
| res:P10.S8.R10 | UpperTheory.Gal.Int.Core.joinAll_holds | OK | "E_w = Q_p" became "O_E/p_w = F_p" (correct for residue degree 1); added the reason p does not divide 2z; "downward induction s=t,...,0" was made explicit. | none |
| res:P10.S8.R10b | GlobalTheory.T.jacquetRallisUnitMatch_all_ranks | OK (citation only) | The "citations from memory" flags were removed; Yun (Duke 156, 2011, 167-227), Beuzart-Plessis (Duke 170, 2021, 2805-2814) and Ngo (Publ. IHES 111, 2010, 1-169) are correct. | none |
| res:P10.S8.R11 | UpperTheory.Gal.Desc.descOffT | OK | Unitarity of omega_pi from pi^c = pi^vee on R_{>0} is correct (omega(t)=omega(t)^{-1} on a connected group); the pointer sentence was clarified. | none |
| res:P10.S8.R11a | UpperTheory.ConvolutionTheory.cbcc | OK (citation only) | The flag was removed from Arthur-Clozel, Ann. Math. Stud. 120, Ch. 3, Thms 4.2, 5.1. | none |
| res:P10.S8.R14.L3 | UpperTheory.Gal.Int.Core.stepDown_holds | REPAIRED | The index-2 patching was expanded into four steps. Each was checked (extension with A^2=tau(t^2), finiteness of the twist set, gluing via Y_u, pinning via X_+/X_-); the structure agrees with `IndexTwoPatch.main` (`exists_extension_rep_index_two_of_trace_invariant`, `finite_quadratic_characters_in_adjoint'`, `intertwiner_zero_of_quadratic_twists`). Fault: one letter with two meanings inside the proof. B was the Satake multiset (first paragraph) and also the self-twist character set; P was the strong cuspidal lift (hypothesis (iii)) and also the conjugating matrix. | Renamed the self-twist set B -> Xi (6 occurrences) and the conjugating matrices P, P' -> Z, Z' (5 occurrences). |
| res:P10.S8.R14.L4 | GlobalTheory.QuadLiftBridge.quadLift | OK | (a) eta = eta_{M/E} by CFT and Chebotarev from eta^2=1 and triviality at split places: correct. (b) Polarisation is checked directly for eta_{M/M^+}^a (archimedean sign, eta o N = 1, Satake comparison at c(w)): correct. | none |
| res:P10.S8.R14.L5 | UpperTheory.Gal.UnramifiedFromSplittingCriterion.infinitely_many_real_quadratic_steps | OK | F=Ep became F=Y^+; this is necessary (e^2 in F) and agrees with `exists_quadratic_CM_ext_split_at` (`let F := maximalRealSubfield Y`). The Chebotarev choice of p_1, p_2 via L = normal closure of Y(zeta) and g_1=c o s, g_2=s^{-1} was verified (g_e^2=id on the conjugates of Y; the parity argument for k). | none |
| res:P10.S8.R14 | UpperTheory.Gal.Int.Core.rowCsd_of | OK | The reason for finiteness of bad places was rephrased; an unramified-everywhere remark for Q/Q^+ was added. Both correct. | none |

Totals: 25 proofs checked, 2 repaired, 0 needing a further proof repair (no Ledger remark added).

## Details of the repairs

### res:P10.S7.R07 (P10_S7_b.tex)

1. Step 4, averaging argument. The text said the new vector psi = A(g_w . phi_cur) is "still fixed by H(u) for every u apart from w". But phi_cur is known to be fixed only at the places already processed (and at the cofinite set where phi_0 is I_r-fixed), so the claim for every u is not justified. Changed to "at every earlier place u (since such u is apart from w, H(u) commutes with loc_a(w), and H(u) fixes phi_cur)". This matches the hypotheses of `GlobalTheory.T.exists_vector_fixed_by_product_localLevels`, which is the pointer of that sentence:

```
theorem _root_.GlobalTheory.T.exists_vector_fixed_by_product_localLevels : ∀ (E : Type) [Field E] [NumberField E] [IsCMField E] (a : ℕ) (U : Submodule ℂ (UA E a → ℂ)), IsAutRepU U → ∀ (w₀ : HeightOneSpectrum (𝓞 E)) (K : HeightOneSpectrum (𝓞 E) → Subgroup (UA E a)), (∀ w, K w ≤ locU a w) → (∀ w u, ¬ Apart w u → K w = K u) → (∀ w, IsCompact (K w : Set (UA E a))) → (∀ᶠ w in Filter.cofinite, ∀ x ∈ K w, cLoc w x ∈ GlobalTheory.LFun.KGL w a) → (∀ w, IsOpen ((K w).subgroupOf (locU a w) : Set (locU a w))) → (∀ w, Apart w w₀ → ∃ φ ∈ U, φ ≠ 0 ∧ ∀ x ∈ K w, RU E a x φ = φ) → ∃ φ ∈ U, φ ≠ 0 ∧ ∀ w, Apart w w₀ → ∀ x ∈ K w, RU E a x φ = φ
```

2. Step 3 used P_iota(u) inside the integrality hypothesis before the text points to where it is defined. Added "the set P_iota(u) of embeddings being defined in res:P10.S7.R04.L5 (b)".
3. Step 3: the algebraic weight attached to mu was called W, but W is the statement's finite set of places dividing ell (used in Steps 5-6). Renamed to W_mu throughout the Step 3 paragraph.

For reference, the Step 3 hypothesis matches `StepSt` (both IntW and IntL, each with its own d):

```
      (∀ j, IntW ι lam (t j) ∧ Loc.IntL ι lam (t j)) →
      (∀ j, ∀ g ∈ (t j).support, (∀ u, ¬ Apart u w₀ → cLoc u g = 1) ∧ ∀ u, ¬ Apart u v' → cLoc u g = 1) →
```

### res:P10.S8.R14.L3 (P10_S8_b.tex)

In the expanded patching, B (the Satake multiset in the first paragraph of the proof) was reused for the finite set of self-twisting quadratic characters. P (the strong cuspidal lift in hypothesis (iii)) was reused for the conjugating matrix. Renamed the character set to Xi and the matrices P, P' to Z, Z'. The mathematics is unchanged and agrees with `GlobalTheory.IndexTwoPatch.main`, whose conclusion is the trace identity for cofinitely many indices:

```
∃ ρ : Γ →* GL (Fin n) k, Continuous ρ ∧ IsSSRep ρ ∧ ∀ᶠ j in Filter.cofinite, ∀ h : (η j).ker, ((ρ (h : Γ) : GL (Fin n) k) : Matrix (Fin n) (Fin n) k).trace = ((r j h : GL (Fin n) k) : Matrix (Fin n) (Fin n) k).trace
```

## Supporting Lean for two changes that were confirmed (not repaired)

res:P10.S6.R06.L7 (a): the corrected B (beta root of charpoly(x^a), beta' root of charpoly(x^b), element beta'^a/beta^b) agrees with `GenSpec_of`:

```
  refine ⟨⋃ a : Fin (n + 1), ⋃ b : Fin (n + 1), Set.image2 (fun β β' => β' ^ (a : ℕ) / β ^ (b : ℕ))
    (↑(x ^ (a : ℕ)).charpoly.roots.toFinset) (↑(x ^ (b : ℕ)).charpoly.roots.toFinset), ?_, ?_⟩
```

res:P10.S8.R14.L5 (b): F = Y^+ agrees with `exists_quadratic_CM_ext_split_at`:

```
  let F := maximalRealSubfield Y
```

## Builds

- P10_S7_b: `build_section.py ... --name P10_S7_b_audit4`: OK, 0 undefined control sequences, 0 multiply defined labels (17 undefined references to other files).
- P10_S8_b: `build_section.py ... --name P10_S8_b_audit4`: OK, 0 undefined control sequences, 0 multiply defined labels (96 undefined references to other files).
- P10_S6_b and P10_S8_a were not changed.
