# Closure report: P6_S6_c (fourth closing pass, 9 Dec 2026)

Ledger remarks before: 1 (`res:P6.S6.R19.L5.ledger`, added by the stage C referee after the second pass; the third pass did not touch this file, its report in `closure_pass3/` is the second-pass report). After: 0 (remark deleted; both entry points and the product-formula input written as numbered lemmas, the Mahler input cited as a classical result). Build `P6_S6_c_close4`: OK, 68 pages (63 before), 0 undefined control sequences, 0 multiply defined labels; 22 distinct undefined references, all labels of other files present in `label_index.tsv`; no overfull box in the added lines; 7-bit ASCII and LF line ends preserved. Per-item Lean evidence (PROOF-READ / STATEMENT-READ) and the new pointers: sections "CLOSURE (fourth pass, 9 Dec 2026)" and "DELEGATED TO THE FORMALIZATION (fourth pass)" of `sections/P6_S6_c.evidence.md`.

## ITEMS

| Ledger label | item or entry point | kind | action |
|---|---|---|---|
| res:P6.S6.R19.L5.ledger | (2) comparability along an orthogonal decomposition, `GlobalTheory.T.unitaryQuotientHeight_orthogonalSum_comparable` (dom 13) | 4 | new lemma res:P6.S6.R19.L8 (both directions; proof follows `GlobalTheory.HtOrth.of_sizes`) |
| res:P6.S6.R19.L5.ledger | (1) comparability along a hyperbolic decomposition, `GlobalTheory.T.unitaryQuotientHeight_comparable_wittDecomposition` (dom 33), including the "(rho+1)x(rho+1) minor estimate invariant under N_h(A)" | 4 | new lemma res:P6.S6.R19.L9 (Step 1 rational minor and its invariance under N_h, Step 2 local size of the minor, Step 3 lower bound, Step 4 upper bound) |
| res:P6.S6.R19.L5.ledger | input "Artin product-formula lower bound", `GlobalTheory.T.le_adelicVectorSizeProduct_mul_unitaryQuotientHeight_pow` (dom 14) | 4 (with kind 2 input res:A.4.19 (a)) | new lemma res:P6.S6.R19.L6 (a)-(c) |
| res:P6.S6.R19.L5.ledger | input "Mahler's no-short-vector bound", `GlobalTheory.T.unitaryQuotientHeight_le_of_no_short_vector` (dom 16; its proof also uses the shared developments `GlobalTheory.htMin_of_reduced`, dom 120, and `GlobalTheory.CuspGeo.nearInst`, dom 25) | 2 | new lemma res:P6.S6.R19.L7 (origin C: statement exact to the Lean, cited as the quantitative Mahler criterion; one sentence describes the formalization's own proof); Appendix A request below |
| res:P6.S6.R19.L5.ledger | sentences of the proof of res:P6.S6.R19.L5 (b), (c) citing the Ledger | B | rewritten to cite res:P6.S6.R19.L9, resp. res:P6.S6.R19.L8 and res:P6.S6.R19.L9 (with iota_B(h_1) = iota_h(o(h_1,1))) |

## CHANGED OR ADDED RESULTS

- res:P6.S6.R19.L6 added: definition of the adelic size sz(y) of y in A_E^l (finite-place product read as 1 if infinitely many factors differ from 1); (a) |xi|_v = 1 for almost all v and sz(xi) >= 1 for rational xi != 0; (b) |g^{-1}xi|_v = 1 for almost all v and sz(xi) <= (s+1)^{[E^+:Q]} ||g|| sz(g^{-1}xi) for g in U(S)(A); (c) exists c_0 > 0, N with c_0 <= sz(g^{-1}xi) ht_S(g)^N (N = 1, c_0 = (2(s+1)^{[E^+:Q]})^{-1}, a correctly proved stronger form).
- res:P6.S6.R19.L7 added (origin C): there are C_M, beta_M such that for g in U(S)(A), 0 < lambda <= 1, if lambda <= sz(g^{-1}xi) for all rational xi != 0 then ht_S(g) lambda^{beta_M} <= C_M.
- res:P6.S6.R19.L8 added: for o: S = S_1 perp S_2 there are C, beta with ht_{S_1}(h) <= C ht_S(o(h,1))^beta and ht_S(o(h,1)) <= C ht_{S_1}(h)^beta for all h in U(S_1)(A).
- res:P6.S6.R19.L9 added: for a hyperbolic decomposition h of S with core S_0 there are C, beta with ht_{S_0}(h) <= C ht_S(varpi iota_h(h))^beta and ht_S(varpi iota_h(h)) <= C ht_{S_0}(h)^beta for all varpi in N_h(A), h in U(S_0)(A).
- res:P6.S6.R19.L5: statement unchanged; two sentences of its proof ((b) and (c)) changed to cite L8, L9 instead of the deleted Ledger.

## STILL OPEN

None. (No Ledger remark remains in P6_S6_c.)

## INHERITED

None.

## APPENDIX A REQUESTS

**Quantitative Mahler criterion for adelic unitary groups.** Let E/E^+ be a CM extension of number fields, A = A_{E^+}, A_E = A (x)_{E^+} E, and S a non-degenerate hermitian space over E of rank s with Gram matrix G_S; U(S)(A) = {g in GL_s(A_E) : g^* G_S g = G_S}, U(S)(E) = U(S)(A) cap GL_s(E). For g in GL_s(A_E) let ||g|| = prod_tau max(1, N_tau(g), N_tau(g^{-1})) prod_v max(1, N_v(g), N_v(g^{-1})), where tau runs over the real places of E^+ and N_tau(g) is the largest operator norm of the complex matrices j(g_tau) for the two embeddings j: E -> C above tau, and v runs over the finite places and N_v(g) is the largest |j(g_{il})|_v over the entries and the E^+-embeddings j: E -> \bar{E^+_v} (spectral extension of the normalised absolute value); let ht_S(g) = inf over gamma in U(S)(E) of ||gamma g||. For y in A_E^s let sz(y) = prod_tau max_{j,i} |j(y_i)| prod_v max_{i,j} |j(y_i)|_v. Then there are C > 0 and beta in N such that for every g in U(S)(A) and every real 0 < lambda <= 1: if sz(g^{-1} xi) >= lambda for every xi in E^s \ {0}, then ht_S(g) <= C lambda^{-beta}. References: K. Mahler, On lattice points in n-dimensional star bodies I. Existence theorems, Proc. Roy. Soc. London Ser. A 187 (1946) (the compactness criterion); A. Borel, Introduction aux groupes arithmetiques, Hermann, 1969 (reduction theory, Siegel sets, Mahler's criterion for arithmetic groups); R. Godement, Domaines fondamentaux des groupes arithmetiques, Seminaire Bourbaki 1962/63. (Note for the Appendix editor, not verified in the primary texts: the polynomial dependence on lambda is the usual consequence of the Siegel-set description of a fundamental set, res:A.6.3 (a), the height on a Siegel set being bounded by a power of the torus parameter, itself bounded by a power of the inverse size of the first vector of a rational maximal isotropic flag; it could be added to res:A.6.3 (a) as a further item.) Used in res:P6.S6.R19.L7 and through it in res:P6.S6.R19.L8, res:P6.S6.R19.L9 and res:P6.S6.R19.L5 (b), (c). Formalized (proved from scratch): `GlobalTheory.T.unitaryQuotientHeight_le_of_no_short_vector` (via `GlobalTheory.HtMahler.quotHeight_le_of_no_short`, `GlobalTheory.htMin_of_reduced`, `GlobalTheory.CuspGeo.nearInst`).

## REQUESTS TO OTHER FILES

- P16_S13_b.tex, table row at about line 74 (row of res:P6.S6.R19): it says "(helper ledger at \cref{res:P6.S6.R19.L5.ledger})". That label no longer exists (the Ledger is resolved); replace by "(quotient-height comparisons at \cref{res:P6.S6.R19.L8,res:P6.S6.R19.L9})" or drop the parenthesis. Until changed, this \cref is undefined.
- label_index.tsv (regenerated by the editors): remove `res:P6.S6.R19.L5.ledger`; add `res:P6.S6.R19.L6` (lemma, Adelic sizes of rational vectors), `res:P6.S6.R19.L7` (lemma, Mahler's bound for unitary quotient heights), `res:P6.S6.R19.L8` (lemma, Quotient heights along an orthogonal decomposition), `res:P6.S6.R19.L9` (lemma, Quotient heights along a hyperbolic decomposition).
- Any Appendix D / ledger census that lists `res:P6.S6.R19.L5.ledger` should drop it (grep of `sections/` found it only in P16_S13_b.tex).

## EDITORS' ITEMS

- None new. No earlier text of this file was found wrong against the Lean. The upper bound ht_{V_0}(o(h_0,1)) <= 2C_o ht_H(h_0) printed by the stage C referee in (b) of the proof of res:P6.S6.R19.L5 agrees with the second inequality of res:P6.S6.R19.L8 (same argument, exponent 1).
- Route note for the referee: in res:P6.S6.R19.L9 the lower bound is applied to (varpi, h) directly; the formalization (`GlobalTheory.HtWitt.main`) first translates to (n', h') with n' of bounded height (`GlobalTheory.HtWitt.reduce`) and then applies `GlobalTheory.HtWittLow.quotHeight_le_of_height_le`, whose proof (`GlobalTheory.HtWittLow.quotHeight_le_pow`) does not use the bound. The text says so.
