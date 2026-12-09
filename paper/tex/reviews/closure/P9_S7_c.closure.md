# Closure Report (Pass 2): `P9_S7_c` (`P9.S7.R13` and helper lemmas)

Ledger remarks: 4 before, 0 after (all `[Ledger]` remarks resolved and converted to `Inputs of ...` keeping existing labels for `P16_S15.tex` compatibility). Build `P9_S7_c_close`: 40 pages (was 31 after Pass 1; +9 pages added), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 7pt); 28 undefined references, all to external files' labels (`res:P9.S1.R01`, `res:P9.S1.R03`, `res:P9.S1.R16`, `res:P9.S6.R01.D1`, `res:P9.S6.R01.D3`, `res:A.9.7`, `res:A.9.8`, `res:A.9.11`).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P9.S7.R13.L2.ledger | pull-back formula for pair numbers (`T.pair_number_pullback`, ~82 decls) | (4) | New lemma `res:P9.S7.R13.L13` with proof before `L2`. |
| rem:P9.S7.R13.L2.ledger | Segre flag closure, hyperplane cutting, and complete-homogeneous / full flag independence (`CommAlg.FlagIndependence.main`, ~233 decls; `T.exists_heckeCorrespondence_on_integral_shimuraModel`, ~126 decls) | (4) | New lemma `res:P9.S7.R13.L14` before `L2` plus symmetric-span telescoping in the proof of `L2(ii)`. Remark converted to `Inputs of \cref{res:P9.S7.R13.L2}`. |
| rem:P9.S7.R13.L7.ledger | (1) step orders (`T.stable_hopf_order_subgroup_translation`) and (2) higher-rank flag filtration statements (~95 decls) | (4) | New lemma `res:P9.S7.R13.L15` with proof before `L7`; applied in `L7(i)`. |
| rem:P9.S7.R13.L7.ledger | (3) torsion evaluation Hopf order, tightness, and $p$-additive generation for ppav's (`T.torsion_points_hopf_order`, `GR.gp_polAV`, `T.polarised_augmentation_theorem`) | (4) | New lemma `res:P9.S7.R13.L16` with proof before `L7`; applied in `L7(ii)`. Remark converted to `Inputs of \cref{res:P9.S7.R13.L7}`. |
| rem:P9.S7.R13.L8.ledger | (1)–(2) test-point Hopf order, tightness via semiabelian uniformisation (`res:A.9.8`(a)) and ordinary-curve input, fundamental character, and relays (~460 decls) | (4) | New lemma `res:P9.S7.R13.L17` with proof before `L8`; applied in `L8`. |
| rem:P9.S7.R13.L8.ledger | (3) leaf inclusion $wR_C^{\mathsf N}\subseteq\mathcal A_{R_C}(p,\chi_\tau)$, Teichm\"uller $\Theta$-compatibility, and differential chart lifting | (4) | New lemma `res:P9.S7.R13.L18` with proof before `L8`; applied in `L8`. |
| rem:P9.S7.R13.L8.ledger | (4) three inductive step theorems (`PtDx.main`, `stepGraph_snd_eq_kk`, `PtInj.kernel_stepGraph`) | (4) | New lemma `res:P9.S7.R13.L19` with proof before `L8`; applied in `L8`. Remark converted to `Inputs of \cref{res:P9.S7.R13.L8}`. |
| rem:P9.S7.R13.L9.ledger | (1) Fargues comparison sandwich and local freeness on chart coordinate lattices (`T.arith_variety_model_prime_bound`, ~67 decls) | (4) | New lemma `res:P9.S7.R13.L20` with proof before `L9`; applied in Step 2 of `L9`. |
| rem:P9.S7.R13.L9.ledger | (2) generating torsion datum, chart packages, dual sequence maps, base condition, and chart gluing (~355 decls) | (4) | New lemma `res:P9.S7.R13.L21` with proof before `L9`; applied in Step 2 of `L9`. Remark converted to `Inputs of \cref{res:P9.S7.R13.L9}`. |

## CHANGED OR ADDED RESULTS

- `res:P9.S7.R13.L13` — added before `res:P9.S7.R13.L2`: pullback of pair numbers along multiprojective extensions (`GlobalTheory.T.pair_number_pullback`, `PositivityTheory.Xgn.t_s_pullback`).
- `res:P9.S7.R13.L14` — added before `res:P9.S7.R13.L2`: Segre flag closure, hyperplane cutting, and complete-homogeneous invariance (`GlobalTheory.T.exists_heckeCorrespondence_on_integral_shimuraModel`, `GlobalTheory.CompanionTheory.CommAlg.FlagIndependence.main`).
- `res:P9.S7.R13.L15` — added before `res:P9.S7.R13.L7`: step orders, flag filtration estimates, and Frobenius ideal containment for $\F$-stable Hopf orders (`GlobalTheory.T.stable_hopf_order_subgroup_translation`, `_fundamental_lengths`, `_fundamental_ideal`, `_basis_lengths`, `_basis_ideals`, `_basis_colength`, `_subgroup_generation`).
- `res:P9.S7.R13.L16` — added before `res:P9.S7.R13.L7`: torsion Hopf order, tightness, and $p$-additive generation for principally polarised abelian schemes (`GlobalTheory.T.torsion_points_hopf_order`, `GlobalTheory.CompanionTheory.Ar.GR.gp_polAV`, `GlobalTheory.T.polarised_augmentation_theorem`).
- `res:P9.S7.R13.L17` — added before `res:P9.S7.R13.L8`: test-point Hopf order, tightness, and fundamental character (`PositivityTheory.Xgn.test_order_sections`, `GlobalTheory.T.arith_variety_model_hodge_relay`, `GlobalTheory.T.arith_variety_prime_global_relay`, `GlobalTheory.T.arith_variety_prime_hodge_total`).
- `res:P9.S7.R13.L18` — added before `res:P9.S7.R13.L8`: leaf inclusion, $\Theta$-compatibility, and differential chart lifting (`GlobalTheory.T.arith_variety_model_prime_total`, `GlobalTheory.T.chartD_th_sqIdeal_mem_and_smul_mem_and_eig_mem_sqIdeal`, `GlobalTheory.T.arith_variety_prime_hodge_estimate`, `PositivityTheory.Xgn.test_group_point_exists`, `PositivityTheory.Xgn.TestGroupPoint.point_data`, `GlobalTheory.CompanionTheory.Ar.Num.pt_af_type_main`).
- `res:P9.S7.R13.L19` — added before `res:P9.S7.R13.L8`: inductive step graphs, ideals, and Frobenius kernels (`GlobalTheory.CompanionTheory.Ar.Num.PtDx.main`, `GlobalTheory.CompanionTheory.Ar.Num.stepGraph_snd_eq_kk`, `GlobalTheory.CompanionTheory.Ar.Num.PtInj.kernel_stepGraph`).
- `res:P9.S7.R13.L20` — added before `res:P9.S7.R13.L9`: Fargues sandwich and local freeness on chart coordinate lattices (`GlobalTheory.T.arith_variety_model_prime_bound`, `GlobalTheory.T.exists_sandwich_of_hodge_tate_free`, `GlobalTheory.T.cp_ratio_unramified_odd_prime`).
- `res:P9.S7.R13.L21` — added before `res:P9.S7.R13.L9`: generating datum, chart packages, dual sequence maps, and gluing (`GlobalTheory.T.arith_variety_hodge_prime_degree`, `_height`, `GlobalTheory.T.arith_variety_model_prime_degree`, `GlobalTheory.T.arith_variety_hodge_prime_count`, `_total`, `GlobalTheory.T.arith_variety_model_prime_height`).
- No existing lemma/theorem statement was changed. Proofs of `L2`, `L7`, `L8`, `L9` and introductory summary prose updated to remove all `[Ledger]` citations; all 4 former `[Ledger]` remarks converted to `Inputs of ...` keeping labels.

## STILL OPEN

- None. All 4 Pass 1 Ledger remarks are resolved on the page.

## APPENDIX A REQUESTS

(Carried forward from Pass 1; no new Pass 2 Appendix A entries needed since semiabelian Mumford/Raynaud uniformisation is already in `res:A.9.8(a)`.)

1. **Commutativity of intersections with pseudo-divisors over a discrete valuation ring.** Let $O$ be a discrete valuation ring with residue field $\kappa$, and $X$ an integral scheme, flat and projective over $\operatorname{Spec} O$, of dimension $n$. Let $D = (\mathcal L, Z, s)$ be a pseudo-divisor on $X$ ($\mathcal L$ a line bundle, $Z$ a closed subset, $s$ a nowhere vanishing section of $\mathcal L$ on $X \setminus Z$) and $D'$ an effective Cartier divisor on $X$. Then $D \cdot [D'] = D' \cdot [D]$ in the Chow group $A_{n-2}(Z \cap |D'|)$. Consequently, if $Z$ lies in the special fibre $X_\kappa$ and $\mathcal M_1, \dots, \mathcal M_{n-2}$ are line bundles on $X$, the degrees over $\kappa$ of $c_1(\mathcal M_1) \cdots c_1(\mathcal M_{n-2})$ capped with the two sides agree. Supplement in the form used: for a multiprojective variety $V$ over a field and classes $a_1, \dots, a_e$, the number of `res:P9.S1.R16`(a) equals the degree of $c_1(\mathcal O(a_1)) \cdots c_1(\mathcal O(a_e))$ capped with $[V]$, because these degrees satisfy the normalisation and the rational-section recursion characterising those numbers. Reference: W. Fulton, *Intersection Theory*, Section 2.4, Section 2.5, and Section 20.1. Used in `res:P9.S7.R13.L1` and in the proof of `res:P9.S7.R13.L2`(i).
2. **Whitney sum formula and independence of the flag.** Let $V$ be a projective variety over a field, $E$ a vector bundle of rank $N$ on $V$, and $0 = E_0 \subset E_1 \subset \dots \subset E_N = E$ a full flag of subbundles with line-bundle quotients $L_i = E_i / E_{i-1}$. Then $c(E) = \prod_i (1 + c_1(L_i))$. Hence, for a symmetric polynomial $G$ in $N$ variables, $G(c_1(L_1), \dots, c_1(L_N))$ depends only on $E$ and not on the flag; in particular its degree against any product of first Chern classes of line bundles on $V$ is the same for two full flags of $E$. Reference: W. Fulton, *Intersection Theory*, Section 3.2. Used in the proof of `res:P9.S7.R13.L2`(i).
3. **Raynaud's classification of $\F$-vector space schemes of rank one.** Let $\F$ be a finite field with $q = p^f$ elements and $R$ a ring containing the $(q-1)$-th roots of unity in which $q - 1$ is a unit (for instance the valuation ring $R_C$ of an algebraically closed field $C$ of characteristic $0$ with a valuation $v$ satisfying $v(p) < 1$). Let $G$ be a finite flat commutative group scheme over $R$ of order $q$ with an action of $\F$, and let $\chi_0, \dots, \chi_{f-1}$ be the fundamental characters of $\F^\times$ ($\chi_s = \chi_0^{p^s}$). Then the Hopf algebra of $G$ is $R[X_0, \dots, X_{f-1}]/(X_s^p - \delta_s X_{s+1})$ (indices modulo $f$), with $\delta_s \in R$ and $X_s$ an eigenvector of $\F^\times$ with character $\chi_s$. Used in the form (R1)–(R4) in `res:P9.S7.R13.L7`(i) (proved internally from scratch by the formalisation). Reference: M. Raynaud, *Sch\'emas en groupes de type $(p, \dots, p)$*, Bull. Soc. Math. France 102 (1974), 241–280, Section 1.

## REQUESTS TO OTHER FILES

- `P16_S13_a.tex`: add rows for `res:P9.S7.R13.L13` through `res:P9.S7.R13.L21`, and update `res:P9.S7.R13.L2`, `L7`, `L8`, `L9` to reflect no remaining Ledger remarks.
- `P16_S15.tex`: the Ledger census for Part 9 now has `0` `[Ledger]` remarks in `P9_S7_c.tex` (down from 4 after Pass 1; the former labels `rem:P9.S7.R13.L2/L7/L8/L9.ledger` are now `Inputs of ...` remarks).
- `P15_S9.tex`: the three Pass 1 Appendix A entries listed above.

## EDITORS' ITEMS

- None.
