# Closure report: P9_S7_c (unit P9.S7.R13 and helper lemmas)

Ledger remarks: 7 before, 4 after. Build `P9_S7_c_close`: 31 pages (was 24), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt. The only undefined references are to other files' labels, all in the label index: `res:P9.S1.R01`, `res:P9.S1.R03`, `res:P9.S1.R16`, `res:P9.S6.R01.D1`, `res:P9.S6.R01.D3`, `res:A.9.7`, `res:A.9.11`.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P9.S7.R13.L1.ledger | disjoint-support base case (`AutoClose.NumbersDVR_C3NoCommon`) | (2) | The lemma is Fulton's commutativity D.[D'] = D'.[D] (Intersection Theory, Section 2.4, over a DVR by Section 20.1). The proof of L1 was rewritten: translation on the page, formal route described in one paragraph. Appendix A request 1. Remark removed. |
| rem:P9.S7.R13.L1.ledger | blow-up strict transform and excess-drop induction | (2) | Internal step of the from-scratch formal proof of the classical result; described in the proof. |
| rem:P9.S7.R13.L1.ledger | semilocal fibre length formula | (2) | Same as the previous item. |
| rem:P9.S7.R13.L1.ledger | horizontal blow-up correspondence | (2) | Same as the previous item. |
| rem:P9.S7.R13.L2.ledger | single-model value invariance, plain part (`T.flag_plain_value_independent`) | (3) | Reduction to L2(ii) with trivial auxiliary slots, in the proof of L2(i), with a pointer. |
| rem:P9.S7.R13.L2.ledger | single-model value invariance, further terms (`T.flag_further_term_independent_statement`) | (2) | Whitney sum formula (Fulton, Section 3.2) on vertical components, written in the proof of L2(i); the formal proof is from scratch. Appendix A request 2. |
| rem:P9.S7.R13.L2.ledger | flag-pair invariance on one model via the Segre flag closure (`CommAlg.FlagIndependence.main`, about 233 decls) | (5) | Kept; the remark is rewritten to this single item. |
| rem:P9.S7.R13.L5.ledger | Stage 1 refinement (`T.lattice_family_model_facts`) | (4) | New lemma res:P9.S7.R13.L12 (flattening by Pluecker coordinates), applied in Step 1 of L5. Remark removed. |
| rem:P9.S7.R13.L5.ledger | Stage 2 refinement (`T.lattice_family_model_comparison`) | (4) | L12 (i),(ii), applied in Step 1 of L5. |
| rem:P9.S7.R13.L5.ledger | Stage 3 refinement (`T.lattice_family_model_chern`) | (4) | L12 (iii), applied in Step 1 of L5. |
| rem:P9.S7.R13.L5.ledger | pull-back descent (`T.model_over_prime_perm_module_lattice`) | (3) | Invariance of ck and rt under a birational join, by L2(i); one sentence with pointer `T.same_generic_base_extension`. |
| rem:P9.S7.R13.L7.ledger | rank-one F-stable Hopf-order lemmas (four declarations) | (2) | Raynaud's classification, stated as (R1)-(R4) in the proof of L7(i), with formal pointers. Appendix A request 3. |
| rem:P9.S7.R13.L7.ledger | abelian-scheme torsion augmentation (`T.abelian_scheme_torsion_augmentation`) | (4) | Reduction written in the proof of L7(ii): finite flat quotient, Zarhin's trick, kernel, pull-back, generation. Residual input moved to item (3) of the remark. |
| rem:P9.S7.R13.L7.ledger | step orders (`T.stable_hopf_order_subgroup_translation`) | (5) | Kept as item (1), stated precisely. |
| rem:P9.S7.R13.L7.ledger | higher-rank flag statements (six declarations and their sub-lemmas, about 95 decls) | (5) | Kept as item (2), each statement written out. |
| rem:P9.S7.R13.L8.ledger | test-point Hopf order, tightness, fundamental character (about 250 decls) | (5) | Kept; remark rewritten. |
| rem:P9.S7.R13.L8.ledger | relay theorems (about 290 decls) | (5) | Kept. |
| rem:P9.S7.R13.L8.ledger | inclusion w R^n in A and Theta-compatibility (about 57 decls) | (5) | Kept. |
| rem:P9.S7.R13.L8.ledger | three inductive step theorems (about 50 decls) | (5) | Kept. |
| rem:P9.S7.R13.L9.ledger | transfer of Fargues's comparison to chart lattices (`T.arith_variety_model_prime_bound`, about 67 decls) | (5) | Kept; remark rewritten. |
| rem:P9.S7.R13.L9.ledger | chart packages, generating datum, maps iota, conditions (a)-(c), base count, gluing (about 355 decls) | (5) | Kept. |
| rem:P9.S7.R13.ledger | chart-bundle realisation of lattice flag pairs (`T.arith_variety_dedekind_constants`) | (4) | New lemma res:P9.S7.R13.L10 with proof; Step 2 of R13 cites it. Remark removed. |
| rem:P9.S7.R13.ledger | dualised flag pair (`T.flag_pair_chart_bundle_compat`) | (4) | New lemma res:P9.S7.R13.L11 with proof; Step 2 of R13 cites it. |

Counts: 23 items. Kind (1): 0. Kind (2): 6. Kind (3): 2. Kind (4): 6. Kind (5): 9.

## CHANGED OR ADDED RESULTS

- res:P9.S7.R13.L10 - added: chart bundles over O realising a lattice flag pair on a coordinate-tied scheme (first Lean root `GlobalTheory.T.arith_variety_dedekind_constants`).
- res:P9.S7.R13.L11 - added: the dual (reversed) of a flag pair of chart bundles is a flag pair (first Lean root `GlobalTheory.T.flag_pair_chart_bundle_compat`).
- res:P9.S7.R13.L12 - added: flattening of glued lattice families by Pluecker coordinates; (ii) direct-summand version, (iii) line version (first Lean root `PositivityTheory.Xgn.t_flatten_many`; (ii) `GlobalTheory.CompanionTheory.Ar.FamGood1.flatten_summand`; (iii) `PositivityTheory.Xgn.t_flatten_lines` and `GlobalTheory.T.line_lattice_family_model`).

Auditor notes. L12 assumes Frac(O) contained in Omega; the Lean has only an O-algebra structure on Omega, but injectivity follows from the model hypothesis (`CkTop.inj_of_model`). L10 is stated with V a general Omega-vector space and b linearly independent, as in its first root; the second root (`dedekind_constants_degree_two`) is the case V = Omega^r with a basis. No existing statement was changed.

## STILL OPEN

- rem:P9.S7.R13.L2.ledger - invariance of the pair number under a change of flag pair between the same generically equal chart bundles on one model (L2(ii), first assertion), on which L2(i), (iii) and the rest of (ii) are reduced. Lean entry points: `GlobalTheory.CompanionTheory.CommAlg.FlagIndependence.main` (about 233 declarations), `GlobalTheory.T.pair_number_pullback` (about 82), `GlobalTheory.T.exists_heckeCorrespondence_on_integral_shimuraModel` (= `SegreFlagClosureCut.Statement`, about 126).
- rem:P9.S7.R13.L7.ledger - (1) step orders are F-stable Hopf orders (`T.stable_hopf_order_subgroup_translation`); (2) higher-rank flag statements: principal I^d ideals and Q_af length, product formula for cotangent lengths, subadditivity, colength comparison, propagation of equality to the flag restrictions, I^x contained in I^d under subquotient generation (`T.stable_hopf_order_fundamental_lengths`, `_fundamental_ideal`, `_basis_lengths`, `_basis_ideals`, `_basis_colength`, `_subgroup_generation` with `_subgroup_quotient`, `_subgroup_length`, `T.hopf_order_ideals_eq_top`; about 95 declarations); (3) Hopf order of torsion evaluation functions, and generation and tightness for principally polarised abelian schemes from the Hodge-Tate datum (`T.torsion_points_hopf_order` about 30; `GR.gp_polAV` about 22 with `T.polarised_augmentation_theorem` about 13).
- rem:P9.S7.R13.L8.ledger - test-point constructions for L8: Hopf order, tightness and fundamental character at a test point (`PositivityTheory.Xgn.test_group_point_exists` about 176, `test_order_sections`, `TestGroupPoint.point_data` about 48, `pt_af_type_main`); relays (`T.arith_variety_model_hodge_relay` about 276, `T.arith_variety_prime_global_relay`, `T.arith_variety_prime_hodge_total`); w R^n in A and Theta-compatibility (`T.arith_variety_model_prime_total`, `T.arith_variety_prime_hodge_estimate`, `T.chartD_th_sqIdeal_mem_and_smul_mem_and_eig_mem_sqIdeal`); three step theorems (`PtDx.main`, `stepGraph_snd_eq_kk`, `PtInj.kernel_stepGraph`). About 650 declarations.
- rem:P9.S7.R13.L9.ledger - transfer of Fargues's comparison to chart coordinate lattices (`T.arith_variety_model_prime_bound`, about 67) and construction of the generating datum, chart packages, maps iota with conditions (a)-(c) of L8, base count and gluing (`T.arith_variety_hodge_prime_bound`, `_degree`, `_height`, `T.arith_variety_model_prime_degree` about 144, `T.arith_variety_hodge_prime_count`, `_total`, `T.arith_variety_model_prime_height`). About 420 declarations.

## APPENDIX A REQUESTS

1. **Commutativity of intersections with pseudo-divisors over a discrete valuation ring.** Let O be a discrete valuation ring with residue field kappa, and X an integral scheme, flat and projective over Spec O, of dimension n. Let D = (L, Z, s) be a pseudo-divisor on X (L a line bundle, Z a closed subset, s a nowhere vanishing section of L on X minus Z) and D' an effective Cartier divisor on X. Then D.[D'] = D'.[D] in the Chow group A_{n-2}(Z intersected with |D'|). Consequently, if Z lies in the special fibre X_kappa and M_1, ..., M_{n-2} are line bundles on X, the degrees over kappa of c_1(M_1) ... c_1(M_{n-2}) capped with the two sides agree. Supplement in the form used: for a multiprojective variety V over a field and classes a_1, ..., a_e, the number of res:P9.S1.R16(a) equals the degree of c_1(O(a_1)) ... c_1(O(a_e)) capped with [V], because these degrees satisfy the normalisation and the rational-section recursion characterising those numbers. Reference: W. Fulton, *Intersection Theory*, Section 2.4 (commutativity of intersection classes, for effective Cartier divisors and for pseudo-divisors), Section 2.5 (first Chern class of a line bundle with a rational section), and Section 20.1 (the theory of Chapters 1 to 6 for schemes of finite type over a regular base scheme of dimension one). Used in res:P9.S7.R13.L1 and in the proof of res:P9.S7.R13.L2(i).
2. **Whitney sum formula and independence of the flag.** Let V be a projective variety over a field, E a vector bundle of rank N on V, and 0 = E_0 in E_1 in ... in E_N = E a full flag of subbundles with line-bundle quotients L_i = E_i/E_{i-1}. Then c(E) = product of (1 + c_1(L_i)). Hence, for a symmetric polynomial G in N variables, G(c_1(L_1), ..., c_1(L_N)) depends only on E and not on the flag; in particular its degree against any product of first Chern classes of line bundles on V is the same for two full flags of E. Reference: W. Fulton, *Intersection Theory*, Section 3.2 (Chern classes: Whitney sum formula and splitting construction). Used in the proof of res:P9.S7.R13.L2(i).
3. **Raynaud's classification of F-vector space schemes of rank one.** Let F be a finite field with q = p^f elements and R a ring containing the (q-1)-th roots of unity in which q - 1 is a unit (for instance the valuation ring R_C of an algebraically closed field C of characteristic 0 with a valuation v satisfying v(p) < 1). Let G be a finite flat commutative group scheme over R of order q with an action of F (an F-vector space scheme of rank one), and let chi_0, ..., chi_{f-1} be the fundamental characters of F^x (chi_s = chi_0^{p^s}). Then the Hopf algebra of G is R[X_0, ..., X_{f-1}]/(X_s^p - delta_s X_{s+1}) (indices modulo f), with delta_s in R and X_s an eigenvector of F^x with character chi_s. Form used: if A is an F-stable Hopf order in C^F (over R_C), then (R1) every eigenspace of A is free of rank one, of the form {a -> c chi(a) : c in I(chi)} with I(chi) a principal ideal; (R2) with c_s generating I(chi_s): a -> r chi_{s+1}(a) lies in the square of the augmentation ideal iff r is in c_s^p R, c_s^p = delta_s c_{s+1} for some delta_s in R, and the chi_{s+1}-part of the cotangent module has length v(delta_s); (R3) A is spanned by the monomials prod_s (c_s chi_s)^{e_s} (0 <= e_s < p) and its colength c_A satisfies c_A^2 = (prod_s v(c_s))^{q(p-1)}; (R4) eigenvectors for non-fundamental characters lie in the square of the augmentation ideal. Reference: M. Raynaud, *Schemas en groupes de type (p, ..., p)*, Bull. Soc. Math. France 102 (1974), 241-280, Section 1 (classification of F-vector space schemes of rank one). Used in the proof of res:P9.S7.R13.L7(i). (The formalization proves (R1)-(R4) from scratch.)

## REQUESTS TO OTHER FILES

- P16_S13_a.tex (Appendix D index table, near lines 1955-1964): add rows for the new results res:P9.S7.R13.L10 (`GlobalTheory.T.arith_variety_dedekind_constants`), res:P9.S7.R13.L11 (`GlobalTheory.T.flag_pair_chart_bundle_compat`) and res:P9.S7.R13.L12 (`PositivityTheory.Xgn.t_flatten_many`); update the status of res:P9.S7.R13.L1 and res:P9.S7.R13.L5 (no Ledger) and of res:P9.S7.R13 (no Ledger).
- P16_S15.tex: the Ledger census for Part 9 should count 4 remarks in P9_S7_c instead of 7.
- Appendix A (P15_S9.tex): the three entries requested above.

## EDITORS' ITEMS

- None. The evidence file contains no lines addressed to the editors. The referee's one blocker (the sign in L3) was already repaired in the text, and no audit file covers P9.S7.R13.
