# Closure report: P7_S7_b (closing editor, job P7_S7_b, 2026-11-30)

Ledger remarks before: 1 (`res:P7.S7.R38.Ledger`, 4 entries: L9, L10, L12, L13). After: 1 (same label, rewritten; 4 entries: L9, L10, L19(iii), L13(b)). L12 and L13(a) are now proved in the text. Build `P7_S7_b_close`: OK, 27 pages, 0 undefined control sequences, 0 multiply defined labels, 3 undefined references (all `res:A.3.4`, expected), 10 overfull boxes > 10pt (max 59pt).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P7.S7.R38.Ledger | (1) L9: Gamma_z(y) is a polynomial in y (degree, top coefficient, Mahler integrality) | (5) | kept as entry (1); formal route described; the freezing input formerly listed here (`extendWeightBounded`) is now L18(e) |
| res:P7.S7.R38.Ledger | (2) L10: graded Gram bound (restricted saturation) | (5) | kept as entry (2); sizes measured (508; namespace 587) |
| res:P7.S7.R38.Ledger | (3) L12(b): counting identity (branching along highest weights of the prefix) | (4) | written: new L17 (highest-weight theory, [C]), new L18 (freezing, [F]), proof of L12(b) by the isotypic decomposition of the prefix module and slice-wise projections |
| res:P7.S7.R38.Ledger | (3) L12(a): monotonicity of the branching spaces in the tie degree | (4) | written: proof of L12(a) (multiplication by X_{K+1,r-1}^u followed by a Casimir polynomial; injectivity by L17(f)) |
| res:P7.S7.R38.Ledger | (4) L13(a): near-unimodularity / partner | (4) | written (proof of (a) following `partner_condition_holds`), modulo the integrality L19(iii) |
| res:P7.S7.R38.Ledger | (4) type-projector hypothesis: existence, Fock self-adjointness, commutation | (4) | written: new L19 (i), (ii), commutation, proved directly |
| res:P7.S7.R38.Ledger | (4) type-projector hypothesis: integrality with exponent binom(r,2) floor(log_p(abs(L)+r-1)) | (5) | new entry (3) of the Ledger (L19(iii)) |
| res:P7.S7.R38.Ledger | (4) L13(b): tie operators, denominators, rank bound; Weyl-lattice hypothesis | (5) | kept as entry (4) |

Counts by kind: (1) 0, (2) 0, (3) 0, (4) 4, (5) 4.

## CHANGED OR ADDED RESULTS

- res:P7.S7.R38.L17 added: highest-weight theory for the action of the operators e^{J_0}_{ab} on a prefix (gl_r relations, dominance, isotypic decomposition with equivariant projections, isomorphism of highest-weight modules, Casimir inequality, injectivity criterion); [C]; (e), (f) proved.
- res:P7.S7.R38.L18 added: freezing fr_y (injective on Pol(P); image = common kernel of the e_{c,r-1}; coefficient identity and integrality; weights shift by -y eps_{r-1}; commutation with e_{ab} for a,b != r-1; equivalence of the conditions Y_{J,M} for J <= K+1; bijection from H_w(P;C) onto the highest-weight vectors of weight w - y eps_{r-1} in Y(P^{+y};C)); compare `FreezeBij`, `freeze_surj`, `FreezeY`, `glAct_freeze_gen`, `FB.freeze_inv`, `finrank_MMw`, `tie_into`, `tie_onto`.
- res:P7.S7.R38.L19 added: integral type projectors (all columns): existence and uniqueness of the isotypic projector pr_{j,T} with given image and kernel, Fock self-adjointness, integrality up to p^{binom(r,2) floor(log_p(abs(L)+r-1))} on Pol^Z(L), commutation for j <= j'; compare `HypP` (first clause with Cs = univ; second clause with Cs = Cs' = univ), `IsTypeProj`, `IsoC`, `DischargeP`, `IntP`. In (iii) the exponent is kapC p r abs(L) = binom(r,2) Nat.log p (abs(L)+r-1), i.e. floor(log_p) with floor(log_p 0) := 0 as in the conventions paragraph.
- (Statements unchanged, proofs added: res:P7.S7.R38.L12 (a), (b); res:P7.S7.R38.L13 (a). Listed for completeness, not statement changes.)

## STILL OPEN

- res:P7.S7.R38.Ledger entry (1); L9 (Gamma_z(y) polynomial in y: degree bound, top coefficient, Mahler integrality); `Formalism.GM.gamma_degree_bound` (62; via `Formalism.GM.GammaExpansion.gam_oneSided` 61, `phi_E_pow` 19, `fock_expand` 15), `Formalism.GM.gamma_leading_term` (163), `Formalism.InvariantFactorPaths.MC.gamma_integral_holds` (80).
- res:P7.S7.R38.Ledger entry (2); L10 (graded Gram bound); `Formalism.InvariantFactorPaths.MC.gram_hypothesis_of_log_bound` (dom 508); inner statements `Formalism.InvariantFactorPaths.L4.restricted_saturation_holds` (187), `L4.highest_vector_projection_holds` (11), `L4.graded_bound_saturation_holds` (10), `L4.graded_bound_pos_of_proj` (3), `L4.restricted_saturation_zero`; namespace `Formalism.InvariantFactorPaths.L4` 587 declarations.
- res:P7.S7.R38.Ledger entry (3); L19(iii) (integrality of the isotypic projectors with exponent binom(r,2) floor(log_p(abs(L)+r-1))); `Formalism.InvariantFactorPaths.PW.Top.intP` -> `PW.intP_of` (8), from `PW.Top.typeInt` -> `PW.typeInt_of` (24) with `PW.Top.invNat`, `PW.Top.homInv`, `PW.Top.schurTrace`, `PW.Top.latBasisPol`; namespace `Formalism.InvariantFactorPaths.PW` 294 declarations (shared with the Weyl-lattice discharge of entry (4)).
- res:P7.S7.R38.Ledger entry (4); L13(b) (tie operators S_lambda, Q_lambda; denominators K_lambda <= e_1(N+2); adjunction (ii), commutation (iii), rank bound (iv); integral condition projectors `Formalism.CountingSumsFrames.TO.projC` (11); Weyl-lattice hypothesis `Formalism.GM.M.HypW`, discharged by `Formalism.InvariantFactorPaths.PW.Top.dischargeW` (14; `PW.weylP_of` 9)); `Formalism.InvariantFactorPaths.MC.tieOpsX_main` (202), of which `Formalism.CountingSumsFrames.TO.tie_core` (160); namespace `Formalism.CountingSumsFrames.TO` 204 declarations.

## APPENDIX A REQUESTS

Proposed entry (L17 cites the textbooks at present):

**Complete reducibility and highest weights for gl_r in characteristic 0.** Let k be a field of characteristic 0, r >= 1, and W a finite-dimensional module over gl_r(k) on which the diagonal matrix units E_aa act diagonalizably with eigenvalues in Z (weights mu in Z^r; nu <= mu means that mu - nu is a sum of vectors eps_a - eps_b with a < b; mu is dominant if mu_1 >= ... >= mu_r). Then:
(a) W is a direct sum of irreducible submodules.
(b) Every irreducible submodule U contains a nonzero weight vector h killed by all E_ab with a < b, unique up to scalars; its weight mu is dominant; U is spanned by the vectors E_{b_1 a_1} ... E_{b_k a_k} h with a_j < b_j; every weight nu of U satisfies nu <= mu, and the mu-weight space of U is k h. A nonzero weight vector of W killed by all E_ab (a < b) generates an irreducible submodule.
(c) Two irreducible submodules with the same highest weight are isomorphic, by an isomorphism matching their highest-weight vectors.
(d) The Casimir element sum_{a,b} E_ab E_ba is central and acts on U by sum_a mu_a^2 + sum_{a<b} (mu_a - mu_b).
References: N. Jacobson, Lie Algebras, Chapter III (Weyl's theorem on complete reducibility over fields of characteristic 0) and Chapter VII (representations of split semisimple Lie algebras); J. E. Humphreys, Introduction to Lie Algebras and Representation Theory, Section 6 (Weyl's theorem) and Sections 20-21 (standard cyclic modules; finite-dimensional modules), applied to gl_r = sl_r + scalars (split over Q_p). In the formalization these facts are proved from scratch for the actions used (`Formalism.CountingSumsFrames.GlX.span_hw`, `Formalism.CountingSumsFrames.exists_pi`, `Formalism.CountingSumsFrames.GlX.exists_theta`, `Formalism.GM.DimensionMonotonicity.GlW.dom_of_hwmod`, `Formalism.GM.DimensionMonotonicity.GlW.Cas_gS`).

## REQUESTS TO OTHER FILES

- P15 (Appendix A): add the entry above; res:P7.S7.R38.L17 can then cite it by \cref instead of the textbooks.
- No other requests.

## EDITORS' ITEMS

- Review response 2 ("the unit is not finished in the sense of W5"): partly applied; L12 and L13(a) are now proved; L9, L10, L19(iii) and L13(b) remain in the Ledger.
- Review response 5 (residual bound uses of a, b, j, k, l, f, u, x kept): applied as recorded; the new text adds the local sans-serif parameter u (listed in the conventions paragraph) and avoids c(.), kappa, G, D and S for new objects.
- Review response 11 (number the ad hoc labels in results_part7.jsonl and re-run the order check): dismissed here (blueprint/process item, not printed text). The new labels L17, L18, L19 continue the existing numbering and are placed before L12, L12 and L13 respectively.
- Evidence section "Notation: new local symbols proposed to the editors": dismissed (notation registry, not printed text); the new local symbols of this pass are listed in the CLOSURE section of the evidence file.
