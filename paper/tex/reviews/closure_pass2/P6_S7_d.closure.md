# Closure report (second closing pass, 2 Dec 2026): P6_S7_d (units P6.S7.R21 with L1-L10, P6.S7.R22)

This report replaces the first-pass report (kept in `reviews/closure_pass1/P6_S7_d.closure.md`) and lists only what this pass did.

Ledger remarks before: 1 (`res:P6.S7.R21.Ledger`, items (A), (B), (C)). After: 1 (same label, rewritten; items (B), (C), each
narrowed to a precisely stated product identity).
Build: `build_section.py ... --name P6_S7_d_close`: OK, 26 pages (18 before), 0 undefined control sequences, 0 multiply defined
labels, 0 overfull boxes > 10pt; 92 undefined references, all to labels of other files (every `\cref` target is in this file or in
`label_index.tsv`).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P6.S7.R21.Ledger | (A) real averaging identities of the arrows (top line and row at height m), used in L4(iii) | 4 | WRITTEN: new L6 (U(a)-equivariant maps into polynomials on b x a matrices are combinations of substitutions: one block by (GL_a,GL_b)-duality res:A.5.11(a), Schur, res:P5.S2.R17(a); several blocks by tensor-product linear algebra), L7 (compact averages of Fock polynomials: dual spanned by evaluations, the average is equivariant, L6, jet evaluation identity), L8 (the arrow identities: kernel at compact real points by Steps 2-3 of the proof of res:P6.S6.R09, then L7). Recall paragraph now defines the coefficient models, the jet exponents, the Fock compositions C_f, C_d and T^d_j. L4(iii) cites L8. Item removed from the Ledger. |
| res:P6.S7.R21.Ledger | (B) L5 (a)-(d), level invariance of the pairing of points | 5 (narrowed; reduction kind 4) | WRITTEN: new L9 (multilinear maps on function spaces depend only on product functions) and L10 (translating a point of a Fock composition = Weil operator on its vector); the proof of L5 reduces (a)-(d) to four product identities (PI_X). STILL OPEN: the (PI_X) themselves (local invariance of the expansion). |
| res:P6.S7.R21.Ledger | (C) first-row transformation law (e2) of L5(e) | 5 (narrowed; reduction kind 4) | WRITTEN: the same reduction (L9, L10, linearity in w') turns (e2) into the product identity (PI_0). STILL OPEN: (PI_0). |

## CHANGED OR ADDED RESULTS

- res:P6.S7.R21.L6 added: equivariant linear maps from V(Lambda,n) = nabla(Lambda) det^n to polynomials on I-tuples of b x a matrices are finite combinations of the substitutions S_w, w invertible (Lean `GlobalTheory.KJInf.howeSpan_all` / `HoweSpan`).
- res:P6.S7.R21.L7 added: compact averages of Fock polynomials against coefficient functionals are a fixed functional of the jet (Lean `GlobalTheory.T.compactUnitaryAverage_fockPolynomial_jetFunctional`).
- res:P6.S7.R21.L8 added: real averaging identities of the top arrows and of the arrows right(i,m) (Lean `GlobalTheory.T.exists_dual_integral_arrowKernel_fock_eq_fockComp_top`, `GlobalTheory.T.lastColumnArrow_realAverage_functional`).
- res:P6.S7.R21.L9 added: multilinear maps on spaces of functions depend only on product functions (Lean `GlobalTheory.funProd_multilinear_sum_eq`, two argument groups merged).
- res:P6.S7.R21.L10 added: translating the points of a Fock composition (Lean `GlobalTheory.FockTranslate.fockComp_translate`, for the complex frames of the standard datum).
- (unnumbered) recall paragraph before res:P6.S7.R21.L3 changed: it now defines W^top_j = nabla_C(Lambda^top_j) with the action of res:P5.S2.R15(c) blockwise and rho(k)^{-1} = kappa^T . v, the jet exponent n_j, the Fock composition C_f (eq:P6S7d-fockComp), C_d and the identity eq:P6S7d-Cjet, and T^d_j = sigma_j C_{d_{1,j}}; the printed statements of res:P6.S7.R21.L4, res:P6.S7.R21.L5 and res:P6.S7.R21 are unchanged but their objects (T^d_j, Pi_tau) now have these explicit definitions (Lean `GlobalTheory.FunObj.fockComp`, `GlobalTheory.FunObj.Normal.kkMap`, `GlobalTheory.FunObj.GridChoice.colMap`).

No printed statement of an existing numbered result was changed.

## STILL OPEN

- res:P6.S7.R21.Ledger (B): the product identities (PI_X) of the proof of res:P6.S7.R21.L5 (a)-(d) (local invariance of the expansion tau of beta under the level groups at the inner top vertices, at V^top_0 under K^+, at the inner row vertices, and at the last pair of vertices). Lean entry points: `GlobalTheory.T.expansion_product_invariant_inner_vertex_level` (315), `GlobalTheory.T.unfoldingExpansion_productFunction_fixed_by_Kplus` (22), `GlobalTheory.T.expansionTensorSum_invariant_gridRowLevel` (55), `GlobalTheory.T.productFunction_totalTensor_invariant_lastArrows` (72); about 460 declarations, largest subtree `GlobalTheory.TopLevelInv.local_invariant` (276; `datum_colMove` 68, `flatTensor_moveArguments_lastRow_vertex` 67). Missing: place models and vacuum characters (steps 1-2) and the local invariance of the unfolding terms (step 3), which needs the local unfolding terms that res:P6.S6.R08(b) names without unfolding.
- res:P6.S7.R21.Ledger (C): the product identity (PI_0) of the proof of res:P6.S7.R21.L5(e) (first vertex of the row, with the level character chi_t). Lean: `GlobalTheory.T.twist_first_coefficient_law` (68), through `GlobalTheory.T.leading_coefficient_term_law_theta` (53) and `GlobalTheory.T.endomorphism_law_from_first_row_twist` (34). Same missing step.

## APPENDIX A REQUESTS

None. The classical input of the new lemmas is the (GL_a, GL_b)-duality on polynomials in a matrix, res:A.5.11(a), already in Appendix A (used restricted to U(a) x GL_b(C)); irreducibility of nabla_C(mu) on U(n) is res:P5.S2.R17(a).

## REQUESTS TO OTHER FILES

- P6_S6_a, res:P6.S6.R08 (b), (c) / res:P6.S6.R10a: define the local unfolding terms (coefficient, flat tensor of the moved flipped local datum, local levels; `GlobalTheory.FunObj.unfTerm`), the place models and vacua of the normal datum (`GlobalTheory.FunObj.Normal`: `vac`, `vec`, the local functions of finite data and the place-model clause of `FinDatum.IsTheta`), and the edge characters of the unfolding data. These are the objects needed to write the product identities of Ledger items (B), (C) of res:P6.S7.R21.Ledger (repeated from the first pass; still needed).
- P6_S6_a, res:P6.S6.R08 (b): the standard datum of a grid choice carries two systems of frames (real frames `fr`, used for the coefficient actions, and complex frames `frC`, used for the Fock compositions); stating this would let this file cite it instead of describing it in its recall paragraph.
- P6_S6_a, res:P6.S6.R10a (pairAt): as in the first pass, state that pairAt is the pairing attached to the tensor product of the standard branching maps (Lean `GlobalTheory.FunObj.brPair`) and that the column map is built from the normalised Fock compositions T^d_j = sigma_j C_d now written in this file (`GlobalTheory.FunObj.GridChoice.colMap`, `GlobalTheory.FunObj.Normal.kkMap`).

## EDITORS' ITEMS

- Review finding F1 (L5(a)-(d) unproved), recorded as unrepaired in REVIEW RESPONSES: partly applied. The global part of the argument (multilinear reduction and translation of points, L9, L10, proof of L5) is now written; the remaining local part is Ledger item (B).
- No other line of the evidence file addressed to the editors is open (the two items of the first pass were dismissed there with reasons, which still hold). No audit file flags a proof of this file for repair (audit_FA6_05 corrected the statements of res:P6.S7.R21.L5 and res:P6.S7.R22.use; both corrections are kept).
