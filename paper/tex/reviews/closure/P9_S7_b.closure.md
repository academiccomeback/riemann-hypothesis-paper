# Closure report: P9_S7_b (units P9.S7.R07, P9.S7.R08)

Closing editor, job P9_S7_a+1, 2026-11-30. Ledger remarks before: 1 (`res:P9.S7.R08.ledger`, three items). After: 0 (label `res:P9.S7.R08.ledger` kept on an ordinary remark "Sources of the geometric inputs" that points to where each input is proved). Build `P9_S7_b_close`: OK, 11 pages (was 9), 0 undefined control sequences, 0 overfull boxes > 10pt.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P9.S7.R08.ledger | (1) non-vanishing multihomogeneous form witnessing algebraicity from local holomorphic immersions (`hodge_cpt_multihomog_form`, inside `o_algover`) | (1) written elsewhere now | Cited res:P9.S7.R06.L7 (with res:P9.S7.R06.D1 (a)), written in P9_S7_a in this pass; its hypothesis (a) is verified in Step 1 of the proof of res:P9.S7.R08. |
| res:P9.S7.R08.ledger | (2) g^{-1}-twisted polarisation isomorphism, level and determinant compatibility on the universal object (`twist_iso_nonempty`, `twist_inverse_iso`, `twist_ok_all`) | (4) real argument | New lemma res:P9.S7.R08.L1 (Galois twists of PEL moduli objects) before res:P9.S7.R08, with proof following `tw_iso`, `tw_ok`, `tw_back`; the local isometry step is the classical classification of unimodular hermitian lattices over unramified quadratic extensions (Jacobowitz), proved from scratch in the archive as `tw_g_padic` (said in the text). Step 2 of res:P9.S7.R08 cites L1 (a), (b), (c). |
| res:P9.S7.R08.ledger | (3) transport of generic flags and comparison of singular Hodge root lines on a common cover (`twisted_hodge_cpt_compare`, `twisted_hodge_cpt_flag`, `hodge_compactification_interior_point`, `hodge_cpt_iso_compare`, `CmpHodgeTied_holds`, `thetaUnifAV_all`, inside `pair_iso`) | (1) written elsewhere now | Cited res:P9.S7.R06.L8, written in P9_S7_a in this pass, applied with the automorphism g^{-1} of E (permutation tau -> tau o g^{-1} = s^{-1} tau); hypotheses (a), (b) of L8 checked in Step 3; the degree relation e1 delta = e2 delta' derived from L8 (ii) and delta = [F:Q] deg Fl. `comparison_of_inputs_avoidance` (also listed in the item) proves the input CmpSt, which the statement of R08 already assumes; no action needed. |

## CHANGED OR ADDED RESULTS

- res:P9.S7.R08.L1 — added — for a CM field E with PEL host H and datum D and an automorphism g of E fixing rt: (a) existence of a twisting isometry (O_E-linear maps a_n: Lambda -> Lambda^g, isomorphisms mod n, isometries mod n, compatible in n); (b) the twist of a moduli object for (D, l) (same group scheme and polarisation, O_E acting through g, level structures eta o a_M, eta_A o a_A) is a moduli object; (c) existence of a twisting isometry a' for g^{-1} with both iterated twists isomorphic to the original over the identity (first Lean root `GlobalTheory.T.twist_iso_nonempty`; (b) is `GlobalTheory.T.twist_ok_all`, (c) is `GlobalTheory.T.twist_inverse_iso`; the moduli object is described through the conditions of `TwOK`).

(No printed statement of an existing numbered result was changed. Proof of res:P9.S7.R08 changed in Steps 1-3: Ledger references replaced by citations; "Hodge tie on M(B,c) over Y" made precise as a Hodge tie for (Y, S_B, [F:Q], M(B,c)); "common normal birational arithmetic variety" changed to "common arithmetic variety", as L8 gives.)

## STILL OPEN

- None in this file. (The results used here, res:P9.S7.R07 through res:P9.S7.R06, still depend on the two open items of res:P9.S7.R06.rem in P9_S7_a, the flag-model construction of res:P9.S7.R06.L4 and the square systems of res:P9.S7.R06.L5.)

## APPENDIX A REQUESTS

- Local classification of unimodular alternating O_E-lattices (form used in res:P9.S7.R08.L1 (a); Lean `PositivityTheory.UnitarySelfGeneration.tw_g_padic`, proved from scratch in the archive). Statement: let E be a CM field such that O_E is unramified over O_{E+} at every finite place, with complex conjugation a -> a-bar; let l be a prime; let L, L' be finitely generated projective O_E-modules of the same rank, carrying alternating Z-bilinear forms B, B' that are unimodular (B: L -> Hom(L, Z) bijective) and satisfy B(ax, y) = B(x, a-bar y), B'(ax, y) = B'(x, a-bar y). Then there is an (O_E tensor Z_l)-linear isomorphism phi: L tensor Z_l -> L' tensor Z_l with B'(phi u, phi v) = B(u, v) for all u, v. References: R. Jacobowitz, Hermitian forms over local fields, Amer. J. Math. 84 (1962) (unimodular hermitian lattices over unramified quadratic extensions of local fields are classified by rank; the split case is elementary); the passage between alternating Z-forms with the adjointness relation and skew-hermitian O_E-forms is by the trace form (see e.g. R. Kottwitz, Points on some Shimura varieties over finite fields, J. Amer. Math. Soc. 5 (1992), section on PEL data). Present res:A.4.3 (c) covers hermitian forms over local fields (vector spaces), not lattices; a new entry or an extension of A.4.3 is requested.

## REQUESTS TO OTHER FILES

- reviews/label_index.tsv: add res:P9.S7.R08.L1 (file P9_S7_b).
- P15_S4.tex (res:A.4.3): the Appendix A request above.

## EDITORS' ITEMS

- None: the evidence file P9_S7_b.evidence.md contains no line addressed to the editors; no audit flags P9.S7.R07 or P9.S7.R08 for proof repair; all findings of P9_S7_b.review.md (statement deviations of R07 and R08, the inverted embedding geometry and the missing s-shift in Step 3 of R08, minor clashes) are recorded as repaired under REVIEW RESPONSES and were checked in the current text. Dismissed as already applied.
