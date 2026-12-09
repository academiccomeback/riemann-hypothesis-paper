# Audit N4Q_e (proof-level check, 9 Dec 2026)

Scope: no statement was in scope (results_audited = 0). This batch is the proof-level check of the
20 proofs listed in the assignment, whose proofs were changed between 5 and 7 Dec by a second reader of
another system while their statements stayed. Each changed passage was diffed against
`build/before_stageB/<key>.tex` and checked against the Lean proof bodies (`rhq.py src`, `rhx.py deps`).
Diffs are kept in `build/scratch_audit_N4Q_e/diff_<key>.txt`; the files as they stood before this audit are
kept as `build/scratch_audit_N4Q_e/<key>.pre_audit.tex`.

Verdict key: OK = changed passage correct, pointers exist and say what the sentence says;
REPAIRED = something in the changed passage was wrong or left a gap, and was repaired in place.
No proof needed a Ledger remark.

| id | first Lean root | verdict | what differed / what was found | what I changed |
|---|---|---|---|---|
| res:P10.S1.R03 | UpperTheory.Zero.LLC.Pr.dual | REPAIRED | New text says that uniqueness of supercuspidal support follows from A.7.1 (a)-(b), (d), (g). The Lean (`hasSupport_unique` -> `eq_of_hasSupport`) uses the geometric lemma and the Zelevinsky ring, that is A.7.1 (d) and (f). (g), the disjoint-supports irreducibility, is not used, and the finiteness hypothesis is discarded. The contragredient argument (Gelfand-Kazhdan A.7.9, block reversal, cosocles), the part (d) containment argument and the new pointers `Pr.bz`, `hasSupport_msupp_of_isL`, `hasSupport_unique` and `Pr.dual` were checked and are correct. | Citation changed to "A.7.1 (d) and (f)". |
| res:P10.S1.R05 | UpperTheory.Zero.LLC.junkEx | OK | Checked the new parts: the construction of L by adjoining zeta with zeta^(q^n-1)=1 matches `exists_numberField_extension_place_frobenius_degree`. Equivariance via transport plus uniqueness matches `junkData`, which uses `isLocalArtin_transport`. The new proof that phi sigma phi^-1 sigma^-q lies in P_w matches `isWild_frob`, and the final step is (eta0/eta1)^(q^n)=(eta0/eta1)=1. | Added the pointer `GlobalTheory.LocLanglands.isLocalArtin_transport` to the transport step. This is not a repair. |
| res:P10.S1.R04.L1 | UpperTheory.Zero.LLC.Pin | OK | The new bound chain for (a) was checked by hand: \|D_sub\| <= 2p^floor(n/2); 4n+1 <= 2^floor(n/2) for n >= 12; the cases n <= 11 hold by direct check, and there are exactly 4 exceptional pairs. The pointers `one_bd` and `two_bd` state n*bd+1 < g^n and 2n*bd+1 < g^n off the four pairs. The orbit arguments for (2,2,1), (3,2,2), (2,4,3) and (2,6,21) are correct. In (b) the Frobenius relation now comes from `isWild_frob`, as in `resEx`; `tameRecAll` is tame reciprocity, and the e: K to K' argument matches `resIndep`. In (c)(ii) the rewritten eigenbasis argument is correct. | none |
| res:P10.S1.R04.L2 | UpperTheory.Zero.LLC.Par | OK | (a): the pro-p argument (A.4.25 (a)) and its converse are correct; `tameArt` uses `wild_to_unitsOne`, an equivalent route. (b): the Cartan-decomposition property matches `apply_mem_sup` (FinCusp, central character, type map). Exhaustion, the graph argument and the pointers `typeEx` and `detByType` (TypeEx, DetByType) were checked. | none |
| res:P10.S1.R04 | UpperTheory.Zero.LLC.cuspEx | OK | The rewritten well-definedness argument is exactly `tame_of_dz` (via `twTame`: DZ y -> (DZ (y.tw chi) <-> TameChar chi)). The n=1 case, the A.7.9 duality remark, the (vi) root comparison and K_{1,n} in (vii) were checked. | none |
| res:P10.S1.R06 | UpperTheory.Zero.LLC.recTExists | OK | The signed basis reversal e_c^* -> (-1)^(m-1-c) e_(m-1-c) intertwines N and the weights of the centred Sp(m) (checked). The (inj) step now argues that pi' is a subquotient of pi x 1_0, which is exactly `LExtInj.eq_of_isL` via `Pr.multi`. | none |
| res:P10.S3.R04.L1 | GlobalTheory.T.adjointActions_order_finite_unramified_scheme | OK | The new affine construction matches `exists_locClosed_homFix` (k>=1, M^k very ample, base-change-stable bases); the gluing pointer `homFixedPullbackRepresentable_glue_openCover` exists and says what is claimed. The rigidity argument uses A.9.26 (b) and Mumford-Fogarty-Kirwan Prop. 6.1, and the proper + formally unramified => finite step cites EGA IV 8.11.1 (`isFinite_of_isProper_of_formallyUnramified`). | none |
| res:P10.S3.R04.L2 | GlobalTheory.T.siegelKernelBoundedRepresentable_of_coprime | REPAIRED | New Step 4 (ii): its Nakayama argument for openness of "ker killed by d" is correct, but it introduced the letters Z (already the Zarhin scheme Z, Z_H) and A (already the abelian scheme) for the kernel scheme and the base ring. It also cited A.9.7 (a)(iii) for finite flatness of ker(lambda_Q), whereas that entry concerns K(Delta^*Q)=ker(2 lambda_Q). The new Step 1 uniqueness sketch had no pointer. | Renamed Z -> \mathcal K, Spec A -> Spec R_0, Spec B -> Spec C_0, K -> I_0. Finite flatness is now justified by "lambda_Q is an isogeny since 2 lambda_Q = lambda_{Delta^*Q} has finite flat kernel (A.9.7 (a)(iii))". Added the pointer `zarhinTrick_principal_objects_iso_unique`, which gives the isomorphism; uniqueness holds because M >= 3. |
| res:P10.S3.R04.L3 | GlobalTheory.T.harrisTaylor_auxiliary_symplectic_level_representable | REPAIRED (notation) | All new mathematics was checked and is correct: the finite base change over Z[1/(Me)]; the Weil-pairing kernel argument, where the factors 2(r+1) = 1 mod e' and zeta_{2e'}^2 = zeta_{e'} match e_d of Delta^*P; faithfulness of O on Lambda; the Cramer/Casimir computation; the Kottwitz ideal; the clopen Tate-Weil locus. However, the new Step 2 calls the adjugate matrix A (the abelian scheme of Step 1) and the Gram matrix H (the scheme H of the same paragraph). Step 4 uses M (the level integer of the statement) for the matrix action and J (the complex structure used in Step 2) for the ideal. | Renamed A, A' -> \Gamma, \Gamma'; H_ij -> \Xi_ij; matrix map M -> \Theta; ideal J -> J_{Lie}. |
| res:P10.S3.R04.L4 | GlobalTheory.T.exists_representingFamily_of_auxiliaryRepresentation | OK | Checked: the descent of the ample norm bundle; uniqueness of rho(g)^*u -> u by rigidity; SGA 1 VIII 7.7; nondegeneracy of <,> mod M from gcd(M,e)=1; simple transitivity, with zeta' = zeta^mu since M is odd; the new uniqueness argument through T = S' x_{X_N} X_{N,M}. | none |
| res:P10.S3.R07 | GlobalTheory.UPel.HT.Model.isProjOver_of_compactB | REPAIRED (minor) | Checked: the descent pointer (V valuation ring, W local domain dominating it); the SGA 7 IX 3.6 citation; the injectivity of beta o t_i in characteristic 0 extending to tilde t_i in T_rho; the integrality argument with psi = rho_T(alpha)/q; the regular-Pic isomorphism; the ampleness extension (the index is constant in flat families); the Kottwitz matrices vanishing over the domain W; the V'-reduction of prime-to-p torsion. Only imprecision: the same A.9.7 (a)(iii) citation for finite flatness of ker(lambda_{P_W}). | Finite flatness is now justified as in R04.L2. |
| res:P10.S3.R11.L1 | GlobalTheory.Dieu.AbsDet.norm_det_eq_norm_deg | OK | "No left inverse => right multiplication by f not injective => g o f = 0" matches `exists_comp_eq_zero_of_not_isIsogeny` (f >> g = 0). The citation changes are to the literature only. | none |
| res:P10.S3.R11.L2 | GlobalTheory.T.charpoly_deRhamHomology_endomorphism_eq_map_ladic | OK | det T(t_* H(f)) lies in psi(Z_p) by the F-commutation. The new resultant argument is correct: \|Res(P,M+p^m)\| = p^(-mr) prod \|M(alpha)\|, and comparing m with m+1 gives r = s; monic irreducible M with v_M gives the factorisation. | none |
| res:P10.S3.R11.L3 | GlobalTheory.T.harrisTaylor_typeTj_isogenies_representable | OK | W_2 is exactly `PolKerAt` (x^(c^3)=1 -> (trivial pullback <-> x^c=1)); W_3 is exactly `TjAt` (characteristic-0 geometric points). The new (b) was checked step by step: u ubar is in pO_F because w contains (p, omega-r), which forces r^2-tr+nu in pZ; the idempotents eps, eps' and the Lagrangian splitting; existence via H_0 + (H_0^perp in A_-); uniqueness by maximal isotropy. Pointers `exists_noetherian_base_link`, `exists_clopen_subgroup_locus` and `exists_section_of_etale_clopen_geomPoint_unique` exist and match. | none |
| res:P10.S3.R11.L4 | UpperTheory.Gal.crystallineComparison.Mod.esGen_link | REPAIRED (notation) | Checked: the duality making psi_0' of type T_j at wbar; the rescaling of level structures by p^e and p^(f_0) (z o y = id, y o z = id); normalisation and reducedness; the characteristic-p finiteness argument (H_q has Lie dimension <= 1 since m = 1 and the t_i have distinct residue kernels; uniserial connected part; Lagrangian determination of the u_1'-part); A.9.18 (a) and EGA IV 8.11.1. The new text used kappa both for the residue field kappa(u) and as the index of the local factors. | The local-factor index is now the prime \mathfrak q above p (e_q, H_q). |
| res:P10.S3.R11.L5 | UpperTheory.Gal.Ord.ordGen | REPAIRED | (1) Gap: the new Step 4 applies the annihilator relations of the parameter tuple (ring-level statements in O_F) to the operators rho^*(a_0) and rho^*(g_0) on H^1_dR without justification. In the Lean this needs projectivity of H^dR_1 over k (x) O_F (`hdR_projective`), the transfer `Ord.proj` and dualisation in `Ord.lin`. (2) A garbled sentence "p \| g_0(u-s) => u-s in ..." with s undefined. (3) h_0 undefined in "w_0 := rho(e_w)h_0". (4) Letter clashes: G_psi (psi is the endomorphism psi_f), u (the deep vector of Step 1) reused for eigenspace elements and as the variable of g_KS, and tau (the quotient T -> k[eps] of Step 1) reused in Step 3. Everything else in the changed Steps 2 to 6 was checked and is correct: the factorisations psi_j o Frob^j = iota(a_0) and [p] = V o Frob; the (1-e_w)-part via p^f s_0; the e_w-part via semilinearity; the j = f vanishing; the relation in Step 3; the surjectivity of the intermediate twists; the W_d argument; g_0 w in pO_F; the properties of g_KS; m_z = m_R O_z; the descent. The Par structure matches the stated tuple (away: a(1-eps) = p^f s, annG, annA). | Added: H^dR_1 is projective over k (x) O_F (`GlobalTheory.CrysProj.hdR_projective`), so both relations pass to H^dR_1 (`UpperTheory.Gal.Ord.proj`) and dually to H^1_dR; they are stated explicitly and collected in `UpperTheory.Gal.Ord.lin`. Rewrote the garbled sentence (with s in span Phi^f(H^1), projection to G_chi, and W_d being rho^*-stable). w_0 := rho(e_w)h_1 with h_1 from Step 2. Renamed G_psi -> G_theta; u_1, u', u -> gamma_1, gamma', gamma_2; g_KS(u) -> g_KS(h); tau -> vartheta in Step 3. |
| res:P10.S3.R11 | UpperTheory.Gal.crystallineComparison.Mod.tjExF_holds | REPAIRED (minor) | The new (i) argument is correct: the idempotent cuts out the u-power-torsion summand; flatness; equality of morphisms into an etale separated target; schematic density. But it set k := fj while k is the geometric point in (ii)-(iii), used beta (the base map of this section) for the idempotent, and left the inclusion (p,omega-r)(p,omegabar-r) in pO_F unjustified. | (p,omega-r)^{fj}, killed by c, gamma_0 instead of beta; added reasons: p does not divide t^2-4nu, and r^2-tr+nu is in pZ because (p,omega-r) is contained in w. |
| res:P10.S3.R06.L1 | GlobalTheory.HTLagr.fil_lagrangian | REPAIRED (notation) | The new converse in (a) is correct; it uses the first-order class in H^1(O) = Fil^vee, the kernel condition and A.9.27 (a). In (b): e = u^-1(rho(omega)-(t-beta)) is idempotent and phi_0(ex,y) = phi_0(x,(1-e)y) (checked); the Morita corner; the Lie-compatibility check of E; the Oort/Norman-Oort citations. The new Artin-Rees proof of (c) was checked line by line and is correct. However, (b) used e both for the idempotent and for the prime-to-p kernel exponent. | "the prime-to-p kernel exponent of (a), a unit in C_1, lifts ..." |
| res:P10.S3.R06.L2 | GlobalTheory.T.harrisTaylor_firstOrder_deformations_basis_count | REPAIRED (minor) | The new dimension count was checked: Z is in Fil; Z is in m_{chi_i}H; E_{r'} is in m_{chi_i}G; the exact sequence over k^a. The text used projectivity of H^dR_1 over O_F (x) k without a pointer, and in characteristic 0 it called O (x) Q central simple without saying why it is semisimple. | Added the pointer `GlobalTheory.CrysProj.hdR_projective`, and "centre F by R01 (a)(iii); semisimple since O (x) Q_p = M_m(F (x) Q_p) is". |
| res:P10.S3.R06.L3 | GlobalTheory.T.harrisTaylor_exists_glued_firstOrder_deformation | OK | The glued submodule description (generated module = {x + sum eps_j(f_j x + y_j)}, complementary summand) is correct; so are the uniqueness of c via R06.L2 (ii) and the localness of relative dimension. | none |

Counts: 20 proofs checked; 9 repaired (R03 citation; R04.L2 and R04.L3 of P10_S3_a; R07; R11.L4; R11.L5;
R11; R06.L1; R06.L2), plus one pointer added to R05 that is not a repair. No Ledger remark was needed;
needs_proof_repair is empty.

Compilation (build_section.py, name <key>_audit4): P10_S1, P10_S3_a and P10_S3_b all OK, with 0 undefined
control sequences and 0 multiply defined labels. P10_S3_a keeps its 9 overfull boxes (max 34pt); these are
pre-existing, as a build of the pre-audit copy (`--name P10_S3_a_preaudit4`, which created
`build/P10_S3_a_preaudit4/`) shows.

## Lean pasted for the repairs

R03: uniqueness of supercuspidal support (the finiteness hypothesis is the discarded `_`):

```
   438| theorem hasSupport_unique : GeometricLemma → BernsteinZelevinskyFiniteness → ZelevinskyPolynomialRing → ∀ (k : Type) [Field k] [ValuativeRel k] [TopologicalSpace k] [IsNonarchimedeanLocalField k] [CharZero k] (x : IrrGL k) (s t : Multiset (IrrGL k)), HasSupport x.rep s → HasSupport x.rep t → s = t :=
   439|   fun hG _ hZ _ _ _ _ _ _ x s t hs ht => eq_of_hasSupport hG hZ _ x rfl s t hs ht
```

R11.L5: module-level relations and projectivity:

```
    84|   annG : ∀ x, ρ π.g x = 0 → ∃ u v, x = ρ π.a u + ρ (1 - π.ε) v
    85|   annA : ∀ x, ρ π.a x = 0 → ∃ u, ρ π.ε x = ρ π.g u
```
(fields of `structure UpperTheory.Gal.Ord.Lin`, established for de Rham cohomology by `UpperTheory.Gal.Ord.lin`)

```
    17| theorem hdR_projective : ∀ (F : Type) [Field F] [NumberField F] (k : Type) [Field k] (A₀ : Over (Sp k)) [GrpObj A₀] [IsCommMonObj A₀], IsAbelianScheme A₀ → ∀ a : OAct (𝓞 F) A₀, letI := tensorModule (dp0 k) (𝟙 _) a; Module.Projective (k ⊗[ℤ] 𝓞 F) (HdR A₀) := by
```

```
   108| theorem UpperTheory.Gal.Ord.proj :
   109|     ∀ (p : ℕ) [Fact p.Prime] (k : Type) [Field k] [CharP k p] (C : Type) [CommRing C] (w : Ideal C) (f : ℕ) (π : Par p w f)
   110|       (M : Type 1) [AddCommGroup M] [Module (k ⊗[ℤ] C) M] [Module.Projective (k ⊗[ℤ] C) M],
   111|       (∀ x : M, ((1 : k) ⊗ₜ[ℤ] π.g) • x = 0 → ∃ u v : M, x = ((1 : k) ⊗ₜ[ℤ] π.a) • u + ((1 : k) ⊗ₜ[ℤ] (1 - π.ε)) • v) ∧
   112|       ∀ x : M, ((1 : k) ⊗ₜ[ℤ] π.a) • x = 0 → ∃ u : M, ((1 : k) ⊗ₜ[ℤ] π.ε) • x = ((1 : k) ⊗ₜ[ℤ] π.g) • u
```

R11.L5: the parameter tuple as stated now in the proof:

```
    24|   away : a * (1 - ε) = (p : C) ^ f * s
    25|   prod : a * g = (p : C) * c
    ...
    29|   gen : ∀ x ∈ w, ∃ u, (p : C) ∣ ε * x - a * u
    30|   annG : ∀ x, (p : C) ∣ g * x → ∃ u v, (p : C) ∣ x - a * u - (1 - ε) * v
    31|   annA : ∀ x, (p : C) ∣ a * x → ∃ u, (p : C) ∣ ε * x - g * u
```

R04.L2 (P10_S3_a): pointer added to Step 1 (the conclusion `ActPB ... (𝟙 S)` is an isomorphism of acted
Siegel objects over S):

```
     8| theorem _root_.GlobalTheory.T.zarhinTrick_principal_objects_iso_unique : ∀ (h M d : ℕ), 1 ≤ h → 3 ≤ M → Odd M → 0 < d → M.Coprime d → ... → ZRel (GlobalTheory.ZarhinFam.idem d) jl o κ c z₁ act₁ → ZRel (GlobalTheory.ZarhinFam.idem d) jl o κ c z₂ act₂ → ActPB z₁ act₁ z₂ act₂ (𝟙 S)
```
(middle hypotheses elided with "..."; full text from `rhq.py sig`)

R05 (pointer only):

```
    23| theorem isLocalArtin_transport : GlobalArtinReciprocity → ChevalleyUnits → ∀ (E Ω : Type) ... PlaceIso A w A' w' φ j i → ∀ (a : Weil h →* (w.adicCompletion E)ˣ) (a' : Weil h' →* (w'.adicCompletion E')ˣ), IsLocalArtin h a → IsLocalArtin h' a' → ∀ σ σ', WeilRel φ σ σ' → a' σ' = Units.map i.toRingHom.toMonoidHom (a σ) := by
```
(binder list elided with "..."; full text from `rhq.py src`)
