# Closure report: P6_S7_c (second closing pass, job P6_S7_c, 2026-12-02)

This report lists only what this pass did (the first-pass report is kept in `reviews/closure_pass1/`).
Ledger remarks before: 1 (`res:P6.S7.R18.Ledger`, items (E1)-(E6)). After: 1 (the same label, items (E1)-(E4); (E1) and (E3) rewritten
and narrowed). Build `P6_S7_c_close`: OK, 31 pages (22 before this pass), 0 undefined control sequences, 0 multiply defined labels,
24 overfull boxes above 10pt (max 55pt, cosmetic); the undefined references (17 distinct labels) are all in the label index.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P6.S7.R18.Ledger | (E5) cell masses | (4) | written: new `res:P6.S7.R18.L13` (Fubini on the split extension R^f_j = N^f_j x H_j; the projection of the cell group R^f_j cap b K_j b^-1 is the level K^top_j(beta) of beta at top_j), `res:P6.S7.R18.L14` (volume of the unipotent cell group times prod_w iv_{w,j}(beta) is a constant V_0 > 0; local index-ratio computation), `res:P6.S7.R18.L15` (the former (E5) statement, assembled from L13, L14 and the normalisations of M, M'); proof of L10 (ii) now cites L15 |
| res:P6.S7.R18.Ledger | (E6)(i) moved vectors | (4) | written: new `res:P6.S7.R18.L16` (Step 1: Weil operators at the standard points transport place models, so the moved vector of a datum is the combination applied to the moved vacuum; Step 2: column vacua at a twist are the base-twist ones times a twist value, by twisting the Weil datum and Hilbert 90; Step 3: row vacua are multiples of the real-matched vectors, uniqueness of vacua) |
| res:P6.S7.R18.Ledger | (E6)(ii) column Fock combinations | (4), main step (1) | written: new `res:P6.S7.R18.L17` (induction along the top line in steps of two; each step is `res:P6.S6.R26.L1`, cited, with twist-independence of archimedean Weil operators, central characters and rescaling of volume data); proof of L11 now cites L16, L17 |
| res:P6.S7.R18.Ledger | (E3)(ii) base points, twist ratios of base vacua | (4) | written: new `res:P6.S7.R18.L18` (base points exist and coincide for all twists; contraction kernels at two twists differ by the ratio of twist characters at determinant roots; archimedean determinant roots contribute 1); proof of L8 part (ii) cites L18 |
| res:P6.S7.R18.Ledger | (E3)(i) base vacua are real families | (5) | kept as (E3), rewritten: the reduction of the formalization to the good position of the lattices and three local vacuum laws is stated; those remain |
| res:P6.S7.R18.Ledger | (E1) tilted support | (5) | kept, rewritten: the column induction of the formalization (read in full) is described; what remains are two local support theorems for flattened lattice vacua and the good position of the lattices |
| res:P6.S7.R18.Ledger | (E2) local one-coset theorem | (5) | unchanged (requires the local grid model, which the paper names but does not define) |
| res:P6.S7.R18.Ledger | (E4) flat dictionary relative to base vacua | (5) | unchanged (requires the local grid model); sizes re-measured |

## CHANGED OR ADDED RESULTS

res:P6.S7.R18.L13 -- added: for every grid choice and j in I, (a) R^f_j, N^f_j closed, projection pi_j: R^f_j -> H_j with kernel N^f_j split by iota_j, and rho'(R^f_j cap bKb^-1) = kappa lambda(N^f_j cap bKb^-1) nu(pi_j(R^f_j cap bKb^-1)); (b) pi_j(R^f_j cap b_j K_j b_j^-1) = K^top_j(beta) for b representing beta. Roots `GlobalTheory.T.finitePoints_rowPeriod_conjLevel_fubini` (stated eventually in Lean, proved with thresholds 0: stronger form), `GlobalTheory.PrLevel.prSet_eq`.
res:P6.S7.R18.L14 -- added: eventually, lambda(N^f_j cap b_j K_j b_j^-1) prod_{w in loc(t)} iv_{w,j}(beta) = V_0 > 0 for all t, beta, b representing beta for s. Root `GlobalTheory.T.exists_haar_volume_of_conjugate_lattice`.
res:P6.S7.R18.L15 -- added: the former Ledger input (E5) (cell masses), statement unchanged from the proof of L10. Root `GlobalTheory.T.unfolding_cell_mass_eq_const_mul_local_coefficients`.
res:P6.S7.R18.L16 -- added: the former Ledger input (E6)(i) (moved vectors are kappa_j z_{t,j} comb(c^col_j(d), varpi_j), resp. kappa'_i cR(c(d))_i, under SumOK). Root `GlobalTheory.T.movedVectorsAreCombinationsOfVacua_of_large_depth`.
res:P6.S7.R18.L17 -- added: the former Ledger input (E6)(ii) (column Fock combinations, for every family of column vacua and every real family). Root `GlobalTheory.T.columnRealDatum_fockCombination_largeDepth`.
res:P6.S7.R18.L18 -- added: the former Ledger input (E3)(ii) (existence of base points; twist relation of base vacua). Root `GlobalTheory.T.unfoldedVacua_differ_by_twist_values_largeDepth`.
res:P6.S7.R18 -- changed (notation only): in (iv) the parenthetical "written Fin in the proof" removed; SumOK is now defined once in the setting as the whole condition of res:P6.S6.R10a(d).
res:P6.S7.R19 -- changed (notation only): the same parenthetical removed from the hypothesis.
(Not numbered, for the auditor: the setting now defines N_j, N^f_j, H_j, K^top_j, N^loc_{w,j} (R^loc unchanged), iv_{w,j}(beta) precisely as [N cap O : N cap O cap C]/[N cap C : N cap C cap O] (Lean `invVol (conjLevel ...)`), lambda^top_{w,j}, P_{w,j}(beta) and K^top_j(beta) = `GridChoice.levTop`, and SumOK(t, X) as the whole structure `GlobalTheory.FunObj.GridChoice.SumOK`. The printed statements of L8, L10, L11 are unchanged; their proofs now cite L18, L15, L16/L17.)

## STILL OPEN

- res:P6.S7.R18.Ledger (E1); tilted support (used in L6): the two local support theorems for the BF and FB flattenings of lattice vacua and the good position of the lattices of the last row; entry points `GlobalTheory.RowOneCos.offAt_of_shape` (read; about 19), `GlobalTheory.RowOneCos.inBig_bf`/`inBig_fb` through `GlobalTheory.T.besselToJacobiFirstStepFlatMapSupport_all` (about 70) and its FB analogue, `GlobalTheory.T.lastRowLatticesGoodPosition_large_depth` (about 136, fourteen local lattice statements).
- res:P6.S7.R18.Ledger (E2); local one-coset theorem (used in L7); `GlobalTheory.FunObj.isTensor_Tflip`, `GlobalTheory.FunObj.OneCosetProof.oneCoset_of_isTensor` (about 24, with `FunObj.DiagLattice.exists_symR_diag`); needs the local grid model.
- res:P6.S7.R18.Ledger (E3); base vacua are real families (part (i) of the proof of L8); `GlobalTheory.T.unfoldedVacuaAreRealDatum_largeDepth` (about 13 above the lattice statement of (E1)), with the local vacuum laws `GlobalTheory.StepMove.gen`, `GlobalTheory.T.flatMapPreservesVacuum_proof`, `GlobalTheory.T.besselThetaContraction_extendByZero_vacuum_smooth`, `GlobalTheory.T.lastSeeSawDatum_of_vacua_is_vacuum_both`.
- res:P6.S7.R18.Ledger (E4); flat dictionary relative to base vacua (used in L9); `GlobalTheory.RowVal.exists_locAt_big` (about 413) = `GlobalTheory.T.exists_sign_flatDictionaryAtOnePlace_largeDepth` (about 221) + `GlobalTheory.T.unfoldedProduct_depends_on_dataProduct` (about 33) + `GlobalTheory.T.flat_dictionary_relative_base_vacua_large_depth` (about 189); needs the local grid model.

## APPENDIX A REQUESTS

- Hilbert's Theorem 90 for a quadratic extension, adelic form (used in L16 Step 2 and L18). Statement in the form used: let E/F be a
  quadratic extension of number fields with non-trivial automorphism x -> x-bar, and A_E the adeles of E. For every u in A_E^x with
  u u-bar = 1 there is x in A_E^x with u = x x-bar^{-1}; in particular, for g in U(V)(A), V a hermitian space over E, there is such an x
  with det g = x x-bar^{-1}. (Proof: local Hilbert 90 at each place of F, E_v = E tensor F_v being a quadratic field extension or
  F_v x F_v; at the almost all places where E/F is unramified and u_v is a unit, x_v can be taken a unit, the first cohomology of the
  unit group of an unramified extension of local fields being trivial.) References: J.-P. Serre, Local Fields, Chapter X (Hilbert's
  Theorem 90), and, for the triviality of the cohomology of the units of an unramified extension, the part of the same book on local
  class field theory (no section number is asserted here); the formalization proves the existence as `GlobalTheory.RecDict.exists_isDetRoot`.

## REQUESTS TO OTHER FILES

- `P6_S6_a.tex`, `res:P6.S6.R08` and `rem:P6.S6.R08.ledger` item (4): the local grid model (local unfolding terms, flattening at a place,
  tensors along the opposite path, `FunObj.unfTerm`, `flatTensor`, `moved`, `Tflip`, `stair`) is still named only; the open items (E2) and
  (E4) of `res:P6.S7.R18.Ledger` cannot be written before it is defined. The standard and normal data (standard points, the vacua of the
  normal datum and the vector attached to a finite datum) are used in `res:P6.S7.R18.L16` through the properties (N1)-(N4) listed in its
  proof; R08(b) should state them among the axioms of a grid choice.
- `P6_S6_a.tex`, `res:P6.S6.R10a`(d): the levels levTop(mu, Phi, beta, j) and the inverse volumes of conjugated levels are now defined
  explicitly in the setting of `P6_S7_c` (K^top_j(beta) and iv_{w,j}(beta)); R10a could take over these definitions.
- `P6_S6_c.tex`, `res:P6.S6.R26.ledger`: `res:P6.S7.R18.L17` now rests on the first statement of `res:P6.S6.R26.L1`, which is open there;
  closing it closes the last dependency of L17.

## EDITORS' ITEMS

- APPLIED (note of this run, for the editor of P6_S7_c): Fin vs SumOK. One name, SumOK(t, X), defined once in the setting as the whole
  structure `GlobalTheory.FunObj.GridChoice.SumOK` (all clauses listed) with a reference to `res:P6.S6.R10a`(d); the name Fin removed
  everywhere (setting, R18(iv) statement and proof, R19 statement and proof); each proof checked to use only what it states (R18(iv): L11
  under SumOK; L11: L16 needs the clause `vec`; R19: finiteness of the support and R12, whose hypothesis is SumOK).
- No other editors' item is new since the first pass (its dismissals of m11, m2 remainder and the notation notes stand).
