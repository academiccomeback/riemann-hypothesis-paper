# Closure report: P6_S7_c (closing editor, job P6_S7_c, 2026-11-30)

Ledger remarks before: 1 (`res:P6.S7.R18.Ledger`, ten inputs (E1)-(E10), split here into 19 items). After: 1 (the same label, rewritten
to list only the six open items, renumbered (E1)-(E6)). Build `P6_S7_c_close`: OK, 22 pages (was 16), 0 undefined control sequences,
0 multiply defined labels, 13 overfull boxes above 10pt (max 55pt); the 56 undefined references are all labels of the label index.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P6.S7.R18.Ledger | old (E1)(a): column functions and top forms are automorphic continuous | (3) | proof of `res:P6.S7.R18.L3`(a): reasons + pointers (`RowBplus.pairVec_cont`, `pairVec_left`, `FormTopAut.formTop_cont_left`) |
| res:P6.S7.R18.Ledger | old (E1)(c): contraction kernels are bi-theta functions at even indices | (4) | proof of L3(c) written: case distinction of (N14) of R15; (W1) of R13 and R16(b) for the contracted functions; bi-theta property of the contraction (periodic integrand, quasi-periodicity and levels from the factors) and of the last hand-over datum; parameter continuity and smoothness delegated |
| res:P6.S7.R18.Ledger | old (E1)(c): row functions of flip data are theta functions | (3) | L3(c), first sentence + pointer (`T.rowTest_flippedFiniteTensor_row_isThetaFunction`) |
| res:P6.S7.R18.Ledger | old (E1)(d): combinations of real families are good | (3) | L3(d): reasons + pointers (`RowCombGood.comb_good` and its three lemmas) |
| res:P6.S7.R18.Ledger | old (E1)(e): expansions admit systems of combinations | (4) | L3(e) written: place model of the lattice vacuum + Fourier analysis on a finite quotient of mutually dual lattices (`CombsExist.exists_comb_model`) |
| res:P6.S7.R18.Ledger | old (E2): loc(t) split, injective restriction, idempotent sum | (3) | setting paragraph: reasons + pointer (`FunObj.exists_idemSum_locPl'`) |
| res:P6.S7.R18.Ledger | old (E2): lambda(R_j) in R^loc | (3) | new `res:P6.S7.R18.L12`(a); R^loc now defined in the setting |
| res:P6.S7.R18.Ledger | old (E2): lambda(delta_j) diagonal | (3) | L12(b) |
| res:P6.S7.R18.Ledger | old (E2): diagonal conjugation preserves R^loc | (3) | L12(c), generator check written |
| res:P6.S7.R18.Ledger | old (E3): lifting local row elements | (4) | L12(d),(e): converse comparison at single places, factorisation into single-place pieces, conjugation argument; L5 cites L12(e) |
| res:P6.S7.R18.Ledger | old (E3): local matrices in the level give K_j (self-duality) | (3) | L12(f), argument written + pointer; L5 cites L12(f) |
| res:P6.S7.R18.Ledger | old (E4): tilted support | (5) | kept as new (E1) |
| res:P6.S7.R18.Ledger | old (E5): local one-coset theorem | (5) | kept as new (E2), with the definition of a tensor and the structure of the Lean proof recorded |
| res:P6.S7.R18.Ledger | old (E6): base vacua | (5) | kept as new (E3) |
| res:P6.S7.R18.Ledger | old (E7): flat dictionary relative to base vacua | (5) | kept as new (E4) |
| res:P6.S7.R18.Ledger | old (E8)(i): measures of M and M' differ by scalars, equal to 1 off the top_j, j in I | (3) | proof of `res:P6.S7.R18.L10`, part (i): level coincidences, same normalisation, uniqueness of Haar measure; pointers |
| res:P6.S7.R18.Ledger | old (E8)(ii): cell masses | (5) | kept as new (E5) |
| res:P6.S7.R18.Ledger | old (E9): moved vectors, column Fock combinations | (5) | kept as new (E6) |
| res:P6.S7.R18.Ledger | old (E10): s_AA is a positive real number | (4) | new `res:P6.S7.R19.L1` (three factors of aa(w); value at the origin of the local datum computed as P vol(box), the character being trivial on the box); Step 4 of R19 cites it |

## CHANGED OR ADDED RESULTS

res:P6.S7.R18.L12 -- added: local matrices and row groups: (a) lambda_{w,j}(R_j) in R^loc, (b) lambda_{w,j}(delta_j) diagonal, (c) diagonal conjugation preserves R^loc (for every grid choice); eventually (d) local matrices in R^loc imply membership in R_j, (e) lifting with delta_j y delta_j^{-1} in R_j, (f) local matrices in J_{w,j} imply membership in K_j (1 <= j <= m). Roots in order: `GlobalTheory.RowRep.locAt_row`, `RowRep.locAt_tilt`, `RowRep.conj_rowR`, `T.mem_fourierJacobiGroup_of_local_lattice_matrices` / `T.mem_besselGroup_of_local_lattice_matrices`, `T.exists_periodGroup_point_lifting_rowGroup_localElements`, `T.rowTest_mem_latticeStabilizer_of_localMatrices`.
res:P6.S7.R19.L1 -- added: for every grid choice s_AA is a positive real number with s_AA^2 rational, and aa(w) = (Nw)^{n_w/2}, n_w in Z, for w in PA. Roots: `GlobalTheory.FunObj.sAA_facts` (after discharging its conductor hypothesis by `FunObj.hasConductor_psiAt_AA`), `FunObj.aaScalar_eq_pow` (whose bound on |n_w| is not stated).
res:P6.S7.R18.L3 -- printed text unchanged, meaning changed through the setting: "bi-theta function" is now defined (Lean `SeeSaw.IsBiTheta`), and the support condition in the definition of Cb(tau') is corrected to "the half of e + e-bar" (Lean `RowVal.IsCombOf`); the auditor should recheck (c), (d), (e) against `T.unfoldingJointData_jointlySmoothTheta_evenIndex`, `T.rowTest_heisenberg_combinations_joint_row_good`, `T.rowTest_exists_combinations_of_expansion`.
(Not changed: res:P6.S7.R18.L4, L5 now use the local row group R^loc, which is defined in the setting (Lean `FunObj.rowR`); their printed statements do not mention it.)

## STILL OPEN

- res:P6.S7.R18.Ledger; (E1) tilted support (used in L6); `GlobalTheory.RowOneCos.offAt_of_shape` (about 19 declarations) on top of `GlobalTheory.T.lastRowLatticesGoodPosition_large_depth` (about 136) and `GlobalTheory.T.unfoldedVacua_differ_by_twist_values_largeDepth` (about 33).
- res:P6.S7.R18.Ledger; (E2) local one-coset theorem (used in L7); `GlobalTheory.FunObj.isTensor_Tflip`, `GlobalTheory.FunObj.OneCosetProof.oneCoset_of_isTensor` (about 24, with `FunObj.DiagLattice.exists_symR_diag`, 130 lines). Needs the local grid model (arguments, path action, flattening, phase), which the paper defines only by name (R10a).
- res:P6.S7.R18.Ledger; (E3) base vacua (used in L8); `GlobalTheory.T.unfoldedVacuaAreRealDatum_largeDepth` (about 13 above the lattice statement of (E1)), `GlobalTheory.T.unfoldedVacua_differ_by_twist_values_largeDepth` (about 33).
- res:P6.S7.R18.Ledger; (E4) flat dictionary relative to base vacua (used in L9); `GlobalTheory.RowVal.exists_locAt_big` = `FlatPlace.big_placeAt` (about 220) + `T.unfoldedProduct_depends_on_dataProduct` (about 33) + `LocAsm.locAt_of_placeAt` (about 188).
- res:P6.S7.R18.Ledger; (E5) cell masses (part (ii) of the proof of L10); `GlobalTheory.CellMass.cell_mass` (about 114: `T.finitePoints_rowPeriod_conjLevel_fubini` 22, `T.doubleCosetProjection_volume_const_mul` 43, `T.exists_haar_volume_of_conjugate_lattice` 45).
- res:P6.S7.R18.Ledger; (E6) moved vectors and column Fock combinations (used in L11); `GlobalTheory.T.movedVectorsAreCombinationsOfVacua_of_large_depth` (about 34), `GlobalTheory.T.columnRealDatum_fockCombination_largeDepth` (about 35).

## APPENDIX A REQUESTS

None. (The classical facts used, uniqueness of Haar measure up to a positive scalar and Fourier analysis on a finite abelian group, are used in their textbook form.)

## REQUESTS TO OTHER FILES

- `P6_S6_c.tex`, `res:P6.S6.R21.ledger`: item (a) of R21 (u -> contr(u,v) is a theta function) is listed there as not proved. The proof of `res:P6.S7.R18.L3`(c) now writes the argument (following `GlobalTheory.ContrComb.contr_comb_main`) for the stronger bi-theta property; the closer of P6_S6_c may move or adapt it there, so that the argument stands before its first use.
- `P6_S6_a.tex`, `res:P6.S6.R10a`: the local factor aa(w) of s_AA is used there by name only; its definition (Lean `GlobalTheory.FunObj.aaScalar`: coefficient times origin value of the local unfolding term of the bare local grid through the diagonal elements `aaElt`, times a product of |pi^{v'-v}|^{r r'/4} over the opposite path) is now described in the proof of `res:P6.S7.R19.L1`; R10a should define it.
- `P6_S6_a.tex` / `P6_S6_c.tex`: the paper has no ordinary-mathematics definition of the local grid model (local unfolding terms, flattening at a place, tensors along the opposite path); the open items (E2), (E4), (E5) of `res:P6.S7.R18.Ledger` cannot be written before such a definition exists.

## EDITORS' ITEMS

- DISMISSED: m11 (the first name on the \Lean line of R18, `GlobalTheory.RowFlatAsm.flatAt_big`, is the root of L9; R18 has no declaration of its own): the closing instructions require keeping existing \Lean lines; the fact is recorded in the evidence file (root check 1). Blueprint-level.
- DISMISSED: m2 remainder (Schwartz datum written \mathscr X here and \Phi in P6_S7_b, \varphi_a, F_{t,y}, the embedding): cross-file renaming; within this file the notation is consistent and no macro clash arises.
- DISMISSED: notation decisions listed "for the editors" at the head of the evidence file: informational, no fault in the printed text.
- DISMISSED: evidence root-check note 6 (R14 sketch with R cap b^{-1}Kb): `res:P6.S7.R14` now prints R cap B cap bKb^{-1}, consistent with the cell weight here; nothing to change.
- DISMISSED (blueprint-only): deps listed but not used in the written proofs (P3.S1.R19, P4.S3.R13c, P6.S6.R15, P6.S6.R21, A.8.5, ...).
- APPLIED (found in this pass): the definition of Cb(tau') said "supported on the half of the idempotent of d*"; Lean `RowVal.IsCombOf` requires the half of e + e-bar; corrected in the setting. The reference for theta functions (R16) is corrected to R13, where they are defined.
