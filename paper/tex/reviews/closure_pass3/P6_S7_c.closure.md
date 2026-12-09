# Closure report: P6_S7_c (third closing pass, 2026-12-06)

This report lists what Pass 3 did (prior reports are preserved untouched in `reviews/closure_pass1/` and `reviews/closure_pass2/`).
Ledger remarks before: 1 (`res:P6.S7.R18.Ledger`, items `(E1)`--`(E4)`). After: 0 (`res:P6.S7.R18.Ledger` completely closed and removed; grep of all non-generated `paper/tex/sections/P*.tex` confirmed zero external references).
Build `P6_S7_c_close3`: OK, 56 pages (31 pages before this pass; +25 pages), 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character` lines, 0 TeX errors, 0 non-ASCII characters, 100% CRLF line endings preserved; all 34 distinct standalone undefined references lie in `label_index.tsv`; all 419 unique Lean declaration names verified in the Lean index.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P6.S7.R18.Ledger | (E1) tilted support (L6) | (4), sub-steps (1)/(2) | closed: added `res:P6.S7.R18.L19` (finite-place BF/FB flattening laws), `res:P6.S7.R18.L20` (explicit moved lattices `N_j, N_{0,j}, L_{-,j}, L_+` and 14 local clauses of `ShapeAt`), `res:P6.S7.R18.L21` (BF local support `SuppFirst` via local Iwasawa decomposition and torus integrality), `res:P6.S7.R18.L22` (FB local support `SupportShift`); rewrote proof of `res:P6.S7.R18.L6` using L20, L21, L22, `res:A.4.40`(c), `res:A.5.18`(a), and `res:P6.S7.R15.L6` Step 1 |
| res:P6.S7.R18.Ledger | (E2) local one-coset theorem (L7) | (4), part 1 (1) | closed: added `res:P6.S7.R18.L23` (local double-coset criterion for `symR` via block-triangular Iwasawa decomposition and unimodular column elimination) and `res:P6.S7.R18.L24` (local one-coset theorem `oneCoset_of_isTensor` by induction along the staircase); rewrote proof of `res:P6.S7.R18.L7` citing `res:P6.S7.R15.L5` (`isTensor_Tflip`) and L24 |
| res:P6.S7.R18.Ledger | (E3) base vacua are real families (L8(i)) | (4) | closed: added `res:P6.S7.R18.L25` (BF/FB flattening and index-0 extension preserve $P$-vacua), `res:P6.S7.R18.L26` (Bessel contraction: bi-theta, double combinations, $P$-bi-vacua), `res:P6.S7.R18.L27` (last seesaw datum of $P$-vacua is a $P$-bi-vacuum), `res:P6.S7.R18.L28` (`VacReal`: base-point contraction kernels form a real family); updated `res:P6.S7.R18.L8` proof part (i) to cite L28 |
| res:P6.S7.R18.Ledger | (E4) flat dictionary relative to base vacua (L9) | (4), `ConLin` (1) | closed: added `res:P6.S7.R18.L29` (BF local model + `OmLoc` + `flCol_factor` via partial reduction), `res:P6.S7.R18.L30` (FB local model + `flRow_factor`), `res:P6.S7.R18.L31` (local flat tensor factorisation on pure tensors), `res:P6.S7.R18.L32` (single-place flat dictionary `PlaceAt`), `res:P6.S7.R18.L33` (multi-place assembly `PlaceAt -> ConLin -> LocAt` via subset-chain interpolation and `comb_det`); updated `res:P6.S7.R18.L9` proof to cite L32, `res:P6.S7.R15.L2`(a) (`ConLin`) and L33 (`RowVal.exists_locAt_big`) |

## CHANGED OR ADDED RESULTS

res:P6.S7.R18.L19 -- added: finite-place BF and FB flattening laws (theta preservation, dual-column and isotropic-column Heisenberg rules, core Heisenberg intertwining, target flag-group equivariance). Root `GlobalTheory.FlatLawsDuality.flatLaws_all`.
res:P6.S7.R18.L20 -- added: eventually, existence of lattices `N_j, N_{0,j}, L_{-,j}, L_+` moved from the grid lattices by base points, self-dual, orthogonally splitting `Lambda^top_m` and `N_{0,j}`, BF/FB-adapted at every finite place, carrying the last seesaw lattice map, and with down-arrow splitting characters unramified off `loc(t)`. Root `GlobalTheory.T.lastRowLatticesGoodPosition_large_depth`.
res:P6.S7.R18.L21 -- added: local support of the BF flattening on $P$-vacua (`SuppFirst`): stabiliser invariance, `h in Big_P(R_J, L_W)` whenever `flat_BF(omega(g,h) Phi) != 0` with `g` off `P`, and preservation of $P$-vacua. Root `GlobalTheory.T.besselToJacobiFirstStepFlatMapSupport_all`.
res:P6.S7.R18.L22 -- added: local support of the FB flattening at a single FB-adapted unramified place `v` (`SupportShift`): `{v}`-vacuum preservation and `h = n iota_0(gamma) kappa` with `gamma^{-1}` preserving the Bessel line in `\widehat{(L_{W_0})}_{a,{v}}`. Root `GlobalTheory.T.jacobiToBesselFlatMapSupport_proof`.
res:P6.S7.R18.L23 -- added: local double-coset criterion for `symR` (`H = r diag(1_n, d) w` with `r in symR`, `w in GL(O_k)` from support-vector and dual-bound conditions (A), (B)). Root `GlobalTheory.FunObj.DiagLattice.exists_symR_diag`.
res:P6.S7.R18.L24 -- added: local one-coset theorem (`oneCoset_of_isTensor`): non-vanishing of `flatTensor(moved(false, rho_elt(beta), T))` for a local tensor `T` of depth `e` on the opposite path forces `beta_i = [stair(varpi, e, i+1)]` for all `i < m-2`. Root `GlobalTheory.FunObj.OneCosetProof.oneCoset_of_isTensor`.
res:P6.S7.R18.L25 -- added: BF flattening (under BF-adaptedness on `P`), FB flattening (under FB-adaptedness on `P`), and Witt index-0 extension (under monotonic splitting on `P`) preserve $P$-vacua. Root `GlobalTheory.T.flatMapPreservesVacuum_proof`.
res:P6.S7.R18.L26 -- added: Bessel contraction of theta functions is bi-theta, intertwines extend-by-zero Heisenberg combinations with two-variable combinations, and preserves $P$-bi-vacua under orthogonal splittings on `P`. Root `GlobalTheory.T.besselThetaContraction_extendByZero_vacuum_smooth`.
res:P6.S7.R18.L27 -- added: last seesaw kernel `lastBi` of $P$-vacua is a $P$-bi-vacuum under tameness, orthogonal splittings, and the `kappa_tau` lattice map on `P`. Root `GlobalTheory.T.lastSeeSawDatum_of_vacua_is_vacuum_both`.
res:P6.S7.R18.L28 -- added: eventually, `con_M(Fock(v^down, P^down), p b^0)` is a real family for all twists, `M in Vol_t`, base points `b^0`, `P^down`, and real points `p`. Root `GlobalTheory.T.unfoldedVacuaAreRealDatum_largeDepth`.
res:P6.S7.R18.L29 -- added: local model for the BF flattening (`FlatBF`: `flat_BF(T_m(Phi)) = T_0(flCol(Phi))` on adapted core/Bessel/Jacobi frames; unconditional stronger form discharging `FlatLaw`, `FlatLaws`, `OmLoc` via `Unf.Flat.flatLaw`, L19, and `LocOm.omLoc`). Root `GlobalTheory.T.flatMap_besselToFourierJacobi_localModel`.
res:P6.S7.R18.L30 -- added: local model for the FB flattening (`FlatFB`: `flat_FB(T_m(Phi)) = T_0(flRow(Phi))` on adapted Jacobi/core/Bessel frames; unconditional stronger form discharging `FlatLaw`, `FlatLaws`, `OmLoc`). Root `GlobalTheory.T.flatMap_fourierJacobiToBessel_localModel`.
res:P6.S7.R18.L31 -- added: factorisation of `flatTensor` on pure opposite-path tensors into row factors, last-edge factor, `hat(flCol_1)`, and product of even-step `contr(flCol, flRow)`. Root `GlobalTheory.FunObj.flatTensor_pureTensor_eq_prod_contr`.
res:P6.S7.R18.L32 -- added: single-place flat dictionary (`PlaceAt`: eventually there is a sign `s` and constants `kappa_w`, `z_{t,w} in Xi(t)` with `kappa_w = 1` off `Pl_0` translating single-place moved pure-tensor flat tensors into combined contraction-kernel evaluations). Root `GlobalTheory.T.exists_sign_flatDictionaryAtOnePlace_largeDepth`.
res:P6.S7.R18.L33 -- added: flat dictionary relative to base vacua (`PlaceAt -> ConLin -> LocAt`: eventually, any sign `s` satisfying L32 at a grid choice satisfying `res:P6.S7.R15.L2`(a) satisfies the full multi-place flat dictionary relative to base-point vacua). Root `GlobalTheory.T.flat_dictionary_relative_base_vacua_large_depth`.
(Not numbered / proof-only updates, for the auditor: the Setting now cites `res:P6.S6.R08.D5` and defines the local lattice, place-model, adapted-frame, and local flattening-operator vocabulary; `res:P6.S7.R18.Ledger` is removed; the printed statements of `res:P6.S7.R18.L6`, `L7`, `L8`, `L9`, and `res:P6.S7.R18` are unchanged, with proofs of `L6`, `L7`, `L8`, `L9` updated to use `L19`--`L33` and a subscript typo `z^{(9)}_t` -> `z^{(9)}_{\mathfrak t}` repaired in `res:P6.S7.R18`(iv) proof.)

## STILL OPEN

none

## APPENDIX A REQUESTS

none

## REQUESTS TO OTHER FILES

- `P6_S6_a.tex`, `res:P6.S6.R08.D5`(e) and `res:P6.S6.R10a`(d): the printed exponent of the local scalar factor `aa(w)` writes `\floor{r(b)r'(b)/4}`, whereas Lean `GlobalTheory.FunObj.aaScalar` and `GlobalTheory.FunObj.path_apow_pow` use exact complex division `(((bareGrid w).rank b.src * (bareGrid w).rank b.tgt : Nat) / 4 : C)` (a half-integer since `r(b)r'(b)` is even, not its floor). `P6_S7_c.tex` (`res:P6.S7.R19.L1`) already uses the exact exponent `r(b)r'(b)/4`.

## EDITORS' ITEMS

- VERIFIED: consistency of `SumOK` (`GlobalTheory.FunObj.GridChoice.SumOK`) across the Setting and all proofs (`L16`, `L11`, `R18`(iv), `R19`); all 11 fields of `SumOK` match Lean verbatim and `Fin` is absent.
- VERIFIED: local unfolding model (`GlobalTheory.FunObj.unfTerm`, `unfSupport`, `FlatIntegrable`, `flatTensor`, `Tflip`, etc.) formerly open in `rem:P6.S6.R08.ledger` item (3) is now fully defined in `P6_S6_a.tex` `res:P6.S6.R08.D5` and cited directly in `P6_S7_c.tex` to close `(E2)` and `(E4)`.
