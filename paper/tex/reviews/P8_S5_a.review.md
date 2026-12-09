# Referee report: chunk P8_S5_a (unit P8.S5.R03, "Rows input and density input")

Files reviewed: `paper/tex/sections/P8_S5_a.tex`, `paper/tex/sections/P8_S5_a.evidence.md`.
Build of the draft (harness name `P8_S5_a_ref`): OK, 16 pages, 0 undefined control sequences, 27 undefined references
(other sections), 8 overfull boxes (max 57pt).

## Verdict per numbered result

| label | verdict | evidence (Lean) |
|---|---|---|
| res:P8.S5.R03.L1 | correct | `Formalism.L2.SG.Pf.LocModel.prod_bounds`, `Formalism.L2.SG.Pf.DensLoc.prod_lower_third` (statements read; the text's i_2 >= i_1-1 is a harmless restriction of Lean's arbitrary b). Computation redone. |
| res:P8.S5.R03.L2 | minor | statement = `densLocBound_at` `key` + `DensAllAt` (alphaStd(r)/alphaStd(k-1-cJ), cJ <= m) under `LocTied`; checked `densProd` = prod_{i=n+1-(m+c)}^{n}(1-eta^i q^{-i}) and `PI.LocDensCorank.LocDensCorank`. Finding 3. |
| res:P8.S5.R03.L3 | correct | `PlacesOver`, `densSum` (TC.DensSum), `AlpBound`/`alpBound_body` (the text's (iii) is proved without the hypothesis 2r_S+2+f+5 <= k; only m >= 2 is used, as in `alpBound_body`, where `omega` needs k >= k-2r_S). |
| res:P8.S5.R03.L4 | minor | `TopUnram` (theta^0 = `thTriv`), `topUnram_body`, `bb_glr` (double-coset evaluation), `ktopG_hasSum`, `ktop_sub_posSemidef`. Finding 10. |
| res:P8.S5.R03.L5 | minor | `SupportG.SupportVec` (carries finite-mulSupport hypotheses), `supportVec_of_normProd`, `normG_eq_of_loc`, `det_assoc_cls`, `NormProd_holds`. Finding 11. |
| res:P8.S5.R03.L6 | major | `RowsDatumP` (note: carries `(VS D).SigOK`, true for every point by `sigOK_holds`), `rowsDatum_at`, `CutAt` = LocOrbSum, ScalKind, CoefProd, PartnerCount, FiberCount, NormRepElig, ThSome, (thTriv, LocUnram, ThRestricted); `partnerTupleSum_of`, `fiberTupleSum_of`, `base_factors`, `partnerSumC_of`, `restricted_of`. Findings 1, 2. |
| res:P8.S5.R03.L7 | correct (minor notation) | `dom_points`, `rows_pair`, `density_gram_matrix_sub_posSemidef`; Steps 1 to 4 redone, including the cross-term argument. Finding 12. |
| res:P8.S5.R03 | major (through L6) | statement matches `DataInst.DensInputAt` (hypothesis 2r_S+2+f+5 <= k = m+f+5 <= k, conclusions (i)-(iv), `PB.DensInput` with natural subtraction harmless) under `LocTied`, and `SpectralTiesReal.RowsInputP`/`DataCut.RowsInputP` (Compat, PrimeHyp, `Formula` includes 0 < c, alpha > 0, BddAbove, RowLabel existence, `RowsPSD` with nc*alpha and sd/alpha). Proof of (a) = `densInputAt_of` (redone); proof of (b) = `rowsInputP_of`, `rowsDomAtP_of`, `psdOn_of_full`. |
| res:P8.S5.R03.Ledger | major | item 1 partly reconstructible (finding 1); item 1 otherwise justified (dom 2531) but the main line is not on the page (finding 2); items 2, 3 justified real arguments (`terms_at_point_finite` dom 122; `gflag_pos` 97 lines, signature argument; `mmChar_of`), but their hypotheses are not named (finding 13). |

Statements: no Lean identifier in a printed statement; quantifiers, constants and hypotheses of the proposition agree
with `DensInputAt`, `RowsInputP`, `PB.DensInput`, `RowsPSD`, `Formula`, `PrimeHyp`, `Compat` (all read with `src`).
Order: every result used in a proof (P8.S2.R01, P8.S2.R05, P8.S3.R05, P8.S3.R14, P8.S4.R07, P2.S4.R01b, P3.S4.R02,
P4.S4.R00a) precedes P8.S5.R03 in file order; P8.S5.R06, R07, R26 and P8.S3.R01 appear only in the introduction and in
the unnumbered usage paragraph.

## Findings (as found in the draft)

1. **major (L6, Ledger item 1).** (C4) and (C5) are filed as unreconstructed, but the formalization derives them in a
   few lines (`Formalism.L2.SG.LsDatumB.partnerTupleSum_of`, `fiberTupleSum_of`, with `base_factors`, inside
   `rowsDatum_at`) from three components of `CutAt`: the coefficient product formula `CoefProd`
   (c(gamma,y) = prod_v h_v(y;O_v(gamma)) * #orb(gamma)), the partner count `PartnerCount` (sum of #orb = prod_v k_v)
   and the fibre count `FiberCount` (sum of mass*#orb = N_C(y) dn(gamma) prod_v e_v), with f_v = h_v k_v, g_v = h_v e_v
   (`fL_eq`, `gL_eq`) and h_v = k_v = e_v = 1 at the base coset outside the set of (C2).
   *Fix:* state those three components as (C4a), (C4b), (C5b) of the cut datum, prove (C4), (C5) from them and (C2),
   and remove (C4), (C5) from the ledger.
2. **major (proposition (b), Ledger item 1).** The essential deep step of the rows input, the cut datum
   (`cutAt_of_deep`, dominated size 2531, containing the tracing-queue declarations `cutAt_of_leaves` (295) and
   `LsDatumA.localCount_of_module` (202, under `PCount.partnerCount_holds_all`) which the blueprint budgets at 10.9 of
   the 15 pages of the unit), has only its statements on the page; the ledger does not say which leaf of
   `cutAt_of_leaves` yields which statement. This is an honest ledger entry, not a hidden pointer, but the main line
   required by the level-of-detail rule is missing.
   *Fix:* add to the ledger the map leaf -> statement read off `cutAt_of_leaves` (done); a reconstruction of the
   leaves (`NormRepExists`, `NormRepMove`, `PhaseLocG`, `VolIdxProd`, `ExistP`, `SumFrP`, `FrGlobP`, `IntGenP`,
   `TauOneReduction`, `PartnerIsomorphismCount`, `FibSum`, `DensTh`) and of `CutLeavesDeep_outright` (strong
   approximation, frame patching) needs a tracing pass and is NOT repaired here.
3. **minor (L2, Step 3).** The finite-field count is cited as A.8.6, an entry for Siegel's mass formula and local
   densities "in inductive form" (mode reduce); the form used (free m-tuples with a possibly degenerate diagonal Gram
   matrix, inert and split residue algebras) is neither stated nor covered by a precise citation in the split case.
   The formula itself is right: it is `PI.LocDensCorank.LocDensCorank` with `DensExact.densProd`.
   *Fix:* state the count and derive it by induction on orthogonal complements from the two base counts (vectors of
   given unit norm; free isotropic vectors), citing Bose and Chakravarti for the inert isotropic count and doing the
   split case directly.
4. **minor ((N1)).** The local datum is described as E_v = E (x)_F F_v with a splitting datum "at finitely many
   places". In Lean (`D.s.atP`, and the description in P8.S3.R14) it is an abstract rank-2 F_v-algebra with an
   embedding of E (isomorphic to the canonical one only under `LocTied`), and it carries a splitting datum exactly at
   the places over g_0, g_1 (`D.s_split`, used in `local_models_split_cofinite`). *Fix:* rewrite (N1).
5. **minor ((N2)).** "M_v has ... the splitting datum of the local datum": `Agree` asks only for the same isomorphism
   `e` and the same uniformiser `q`; the additive character of F_v of the model is determined by psi^0 and e.
   *Fix:* say so.
6. **minor (notation across sections).** The objects of P8.S3.R14 are renamed without a dictionary ("admissible local
   family" for local model data, "list point" for tower point, y(**y**) for the signed point, zeta for kd, B_v, K_v,
   K_{r_S+1} for BB, K_p, Kr_{r_S+1}). *Fix:* use the terms of P8.S3.R14 and add a dictionary sentence.
7. **minor ((N4)).** "its number of real places is f": `HidaSetting.f` indexes the archimedean places of E
   (`pl : Fin f = InfinitePlace E`), which are complex. *Fix:* reword.
8. **minor ((N5)).** Scalar pairs and the corank s_0 are cited from P8.S2.R05; they are defined in the setting of
   P8.S2.R01 (R05 (d) only states s_0 >= 1). *Fix:* cite P8.S2.R01.
9. **minor (totality conventions).** Not stated: the relative indices in vi are 0 when infinite (Mathlib `relIndex`);
   the Bessel integral is a Lebesgue (Bochner) integral, 0 for a non-integrable integrand; "multipliable" (Mathlib
   `Multipliable`: convergence of the net of finite partial products, the limit 0 allowed) is used without definition.
   *Fix:* state them in (N2), (N6), (N7).
10. **minor (L4 (i)).** The pointer `bbsq_all` states square-summability, not the finiteness claimed in the sentence
    (finiteness is `Formalism.MainNotions.LocalOrbitGerms.Cls.finite_S` with `cls_of_bb_ne`); the pointer
    `differentUnit_almost_all` is given without its method (O_v is self-dual for psi_{E,v} at almost all v,
    `DiffTrivCof`, and also for psi^0_v = psi_{E,v}(-./delta_v), so delta_v is a unit). *Fix:* correct the pointers
    and add the method.
11. **minor (L5, proof).** From B(y;zeta,theta) != 0 to "every local factor is non-zero" one needs that the product
    has only finitely many factors != 1 (theta restricted and L4 (i)); Lean carries this as explicit hypotheses
    (`bbtop_mulSupport_finite`). *Fix:* add the sentence.
12. **minor (W6).** In-section reuse of letters: s for the exponent k-m, the bound of L7, block sizes and L3 (ii); Phi
    (fixed: the places of C.2) for a diagonal matrix in the proof of (b); a, b (fixed letters) as matrix indices in
    (N5), (N7). *Fix:* rename the L7 bound to \mathsf s, the diagonal matrix to Diag_phi, the indices to \mathsf i,
    \mathsf j.
13. **minor (Ledger items 2, 3).** The hypotheses of the point on which these unreconstructed steps rest are not named
    (the signature condition of V, `PI.TermsAtPtFiniteW.sigOK_holds`; the signature of V with r_S+1 negative directions
    at every complex embedding, used by `PI.CntNotPosW.gflag_pos`). *Fix:* name them.
14. **minor (build).** 8 overfull boxes (55pt in (N3), 45pt in the proof of L6 (5), 57pt in the proof of (b), 56pt in
    the ledger). *Fix:* display the long formulas, break the long names.

No blocker: every printed statement was checked against its Lean statement and is correct; every proof step that is
written is correct and justified; the unreconstructed steps are declared in the ledger, none is hidden behind a pointer.
Density: the proofs of L1 and L3 (ii) are elementary but two or three lines each, acceptable; nothing to cut.
