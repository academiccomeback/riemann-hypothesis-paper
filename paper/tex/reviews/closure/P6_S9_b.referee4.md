# Referee 4 report: P6_S9_b (independent check of the third closing pass, 9 Dec 2026)

File: `paper/tex/sections/P6_S9_b.tex` (backup before this referee's edits: `paper/tex/build/scratch_ref4_P6_S9_b/P6_S9_b.before_ref4.tex`). Evidence with verbatim Lean: section `## REFEREE 4` of `paper/tex/sections/P6_S9_b.evidence.md`.

Build after repairs: `build_section.py ... --name P6_S9_b_ref4`: OK, 71 pages, 0 undefined control sequences, 0 multiply defined labels, 1 pre-existing overfull box (12pt). All 103 `\cref`/`\ref` targets local or in `label_index.tsv`; all `\LeanRef`/`\texttt` Lean names exist; ASCII only; CRLF kept (920 lines).

Summary. The third pass closed four Ledger remarks. Two of its closures hold up on the page: the archimedean Rallis package of L3 (now cited from P6.S3.R03.L3 plus a correct mirror-case computation) and the reduction step of L17. The goodness of the standard frames (L22 via L29 to L32) also holds up, as compressed lattice computations. The closure of the archimedean branching input (L23 to L28, Lean `UpperTheory.Lit.realInputE_holds`, 960 declarations) is only partly a proof:
- Several steps are outlines: the step mu -> mu - delta_j in L25, the corner (Capelli) identity, the Hilbert-space form of the Zuckerman decomposition, the key estimate of L26 (a), and the two integral estimates of L28.
- I repaired L24 and rewrote L26 (a).
- I added Ledger remarks after L25, L26 and L28, and restored the theorem-level Ledger.
- No printed statement was changed.

## STATEMENT AUDIT

Verdicts are for the text before this referee's edits. I unfolded the Lean blind, before comparing it with the printed statements. Counts: 10 audited; 9 EXACT, 1 DEVIATION, 0 WRONG, 0 NOT CHECKED.

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| res:P6.S9.R06.L23 | `PositivityTheory.RgHe.FrameF.frame` (`RgHe.Frame`) | EXACT | `Fits`, `HeWord` (Xor' of same side / same sign = printed "interlaced"), injectivity of `Sum.elim d d'`, (a) = trace identity with `blk0`, (b) with `hs` = squared HS norm on all three factors: all match. | none |
| res:P6.S9.R06.L24 | `PositivityTheory.RgHe3.far_closed` (`RgHe3.Far`) | EXACT | Printed `t_0 >= 0` vs Lean `t_0 : R`: equivalent (replace t_0 by max(t_0,0)), so `Real.sqrt t` is never applied to a negative number. `Over` = L23 (a); `IsDS` matches the notation paragraph. | none |
| res:P6.S9.R06.L25 | `PositivityTheory.RgHe.occ` (`RgHe.Occ`) | EXACT | All 8 fields of `Gp` (n >= 2, fits, a sign -1 in epsilon, #(-1) <= #(+1), both HC, both gaps 200(n+1)^3), `HeWord`, `OccAt`, `IsHMap`: match. | none |
| res:P6.S9.R06.L26 | `PositivityTheory.RgHe.A.Pf.momentP` (`A.MomentP`; (b) `UpperTheory.Lit.Branch.ProjLarge`) | EXACT | (a): `PairingAnalysis.Par` (no interlacing), `Intertw` (norm <= 1), `colSq (um g^-1) (zi e)` = col_e(g^-1)^2, lintegrals for `muG` (any Haar measure, both sides scale alike). (b): `SepReal.Par` field by field = "branching parameter tuple"; `IsEmb`; `hsn` unsquared; `big 100`. | none |
| res:P6.S9.R06.L27 | `GlobalTheory.CompanionTheory.RgHeA.eigA` (`A.EigA`, `A.TMap`, `Branch.MapSmooth`) | DEVIATION | (a), (b) assume Gamma Hausdorff; Lean (`LocallyCompactSpace`, `IsHaarMeasure`, `IsMulRightInvariant`) does not. This is a weaker statement; it is true. (c) is a correctly proved stronger form of `MapSmooth` (no `Par`/`IsDS` hypotheses). | Not changed. Hausdorff is the standing convention of A.6.23, which the proof cites, and the only application is Gamma = U(epsilon'). |
| res:P6.S9.R06.L28 | `UpperTheory.Lit.realInputE_holds` (`Branch.RealInputE`) | EXACT | Absolute C > 0; (i) to (v) match. `<w',w'><b,w'>` = `<b,w'>` since the norm of w' is 1. The statement is invariant under rescaling the Haar measure (c rescales). `colLen` is >= 1 on U(epsilon), so the negative power is defined. | none |
| res:P6.S9.R06.L29 | `GlobalTheory.AscFin.GoodStd.loc_cls` | EXACT | `IsStdChar psi (-1)`, `LinearIndependent E x0.transpose` (= independent columns), `Pieces.Is` field by field (= "admissible"), `Splits`, `cls`, `Cond` (`MxOff` = vanishing at P, `MxAt` = supported on P; `Pl D` = finite places of F), compact open K <= `GfC`, hypotheses (i), (ii), conclusion `Loc` and vacua: match. | none |
| res:P6.S9.R06.L30 | `GlobalTheory.T.besselToFourierJacobi_mixedPieces_admissible` (+ `fourierJacobi_step_pieces_admissible_splits`) | EXACT | `pcBF`/`pcFB` = `piecesOf (latRow) (latBig)`. `latBig` = Hom(Lambda_{i+1}, `shiftId` Lambda_i) with `shiftId` = m * conj(m)^{-1} (`modulBar` = conj of `modul`). Base points `xZero` = e_J, `xFB` = `xLast`, `yBF`: match. | none |
| res:P6.S9.R06.L31 | `GlobalTheory.T.besselLevel_oneCoset_at_exceptionalPlaces` (+ `one_coset_decomposition_statement`, `goodPlace_oneCoset_of_besselLevel`, `fourierJacobiLevel_oneCoset_at_goodPlace`, `depthCongruenceSubgroup_compactOpen_places_to_adeles`) | EXACT | (b) = the two exceptional-place theorems (`grpAt S0`, `lev G (.grid i 0)` = K^row_i). (a) and (c) are the intermediate statements used in `std_good` (lines 136-157, 168-183), read there: `CosetAt` at v outside S0 (BF with the K-translates, FB with Cond(h) alone), and the global assembly. | none |
| res:P6.S9.R06.L32 | `GlobalTheory.T.boxDepthData_mul_lineVacua_besselLevel` (+ `fourierJacobi_depthDatum_mul_lineVacuum_isVacuum`, `last_seesaw_lattices_nonzero_line_vacua`) | EXACT | `lineLat F s`: s = 0 by comap of `latCore 0`; s >= 1 by `stA^s stAbar^{-s} shiftId` = a^s abar^{-s} m^{s+1} mbar^{-s-1}, as printed. (a), (b) vacuum products and (c) `LastLat` match. | none |

## PROOF REVIEW

Counts are for the text before this referee's edits. 14 reviewed; 10 SOUND; findings: 3 blockers (all outlines), 2 majors, about 6 minors.

| id | verdict | severity | the issue, with the Lean evidence | the fix |
|---|---|---|---|---|
| res:P6.S9.R06.L3 | SOUND | (none) | Mirror-gapped datum (A+ = C+ = empty, A- = beta, C- = delta, t = s) and pair (|delta|, |beta|+s) checked against the "Theta data" paragraph of P6_S3. Smaller-member computation re-derived: Lambda(lambda)_j + z <= -s, the k terms cancel. The contradiction with A.5.22 (d) (at most a''-i' negative shifted entries) and the use of P6.S3.R03.L2 (minimal deg_z) are correct. | none |
| res:P6.S9.R06.L16 | SOUND | (none) | Only change: cites L28 instead of the deleted Ledger; L28's statement is exact. | none |
| res:P6.S9.R06.L17 | SOUND | (none) | The step (1) written by the pass was checked: HN flag, pigeonhole hi/lo <= (2l)^{1/q} and hi^2 <= (2l)^{1/q}/4, strong approximation, decomposition u x = gamma x u_inf kappa, constant (1/(4 sqrt 2) + 1/16) <= 1/4. Covering-radius bounds point to `nilradical_first_layer_covering_radius_le` (32) and `nilradicalCenter_integral_covering_radius` (20); `small_fundamental_set` (217) is shared with P8.S6.R11.L22, where it is also a pointer. Acceptable at research level. | none |
| res:P6.S9.R06.L22 | SOUND | (none) | (G1) to (G4) assembled from L21, L29 to L32 exactly as in `GlobalTheory.AscFin.GoodStd.std_good` (read line by line). | none |
| res:P6.S9.R06.L23 | SOUND | minor | Re-derived: arrowhead X, Cauchy-type g, residues pfD/pfR, both partial-fraction identities, g*Jg = J (with c_i^2 pfD_i = eps_i), Xg = g diag(d), (a) and the commutator bound (b). Minor: the sign parity (eps_i = +1 iff ab(d_i) even) needs the count sum of q = 1 coming from Fits, and this is only behind a pointer (`interlacing_signature_parity`, 15). | none |
| res:P6.S9.R06.L24 | REPAIRED | major | The identification (Lean `Ident`, `identity_holds`, which uses `data_unitary_equiv`, `data_closGen_eq_top`, `arb_datum`) was justified by "as in P6.S3.R03.L1 and P6.S8.R02.L16" only; the passage from a g-map to a group intertwiner was missing. Minor: `>` where only `>=` follows (`HCOf` needs `>=`). Steps 1 to 3 otherwise re-checked (second-moment cancellation via L23 (a), Markov cut on the Cas_K = kappa eigenspace, termination in <= J lowering steps, scaling). | Wrote the identification: Cas = cas(mu); P6.S8.R02.L16 (b) in M1 + M2 with the argument of P6.S3.R03.L1 gives an injective g-map iota; A.6.25 (d) invariant closure; A.6.2 (a) irreducible; A.6.25 (e) unitary intertwiner. Changed `>` to `\ge`. |
| res:P6.S9.R06.L25 | OPEN | blocker | (i) "Stepping mu down" is one descriptive sentence; Lean `RgHe.SM.stepM` (75: `stepM_of` 24, `zero_proof` 22, `keyId` 11) uses a word-span/irreducibility mechanism not on the page. (ii) The displayed identity of "Stepping lambda down" (`RgHe.Sl.corner_val`: quantum minors `th_proj`, `cap_of`, `qdet_int`) is asserted. (iii) Major: the text called e_star (x) eta "U(epsilon')-invariant" (false). (iv) The Hilbert-space decomposition actually used (structure `Dec`: p_s, pr_s, c_s, form identity, eigenvalues kappa_s) is cited only as A.6.26, which is about (g,K)-modules. The base point (Step 1), descent (Step 3), OfInt/Seed reductions and the lambda-step deduction were re-checked and are sound. | Corrected (iii); stated the corner identity explicitly as an input with pointer; flagged (i) and (iv) in the text; added `res:P6.S9.R06.L25.Ledger`. |
| res:P6.S9.R06.L26 | OPEN (a: argument repaired; inputs open; b: sound) | blocker | (a) was an outline at its key estimate ("the norm of the functional ... is estimated using the reproducing property of eta and Lie-algebra word bounds"). The Lean (`momentHeA_of`) builds b'_s by averaging (`idem_avg`), proves kappa<eta,xi><xi,(p_s x)_z> = c_s<b'_s, pr_s x>, and uses `Comat` (comatrix bound T^{4(n+1)}, corner constant |gamma| <= T^{n+1}) and `DecEx`. (b) was re-checked: Markov, boost factorisation, B(1)-thickening with Weil's formula, Schur for sigma, constants 4 D K_0 <= big(100)^2. | Rewrote (a) with the full argument: identity (*); c_s |b'_s|^2 = kappa^2 gamma_s |<eta,xi>|^2; Schur for pi_s; the comatrix bound through the form identity; d_pi/d_s <= T^{n+1} by A.6.1 (e); Cauchy-Schwarz; sum T^{6(n+1)+3}. The inputs `DecEx` and `Comat` are recorded in `res:P6.S9.R06.L26.Ledger`. |
| res:P6.S9.R06.L27 | SOUND | minor | (a): self-adjointness by unimodularity; Hilbert-Schmidt by Bessel and Schur; <a,K_v a> is the conjugate of <z,Q z> (the page writes "=", harmless after taking real parts); projector A.6.23 (c) needs sigma irreducible, which follows from IsFd but is not said. (b): L^2 bound via Young and Riesz construction are correct. (c): correct. | none |
| res:P6.S9.R06.L28 | OPEN | blocker | The integral estimates (iii) and (iv) (Lean `IntBounds` and `DerBounds`: `translateCoefficientIntegralBounds_of_unitary_laws` 15 with `boostDecompositionNormBound_of_embeddingLaws` 18, `negativeNormPowerIntegrable_of_ballVolume` 6, `volume_of_ball_bound` 10, `lowest_Ktype_coefficient_explicit_power_decay` 7; `translateCoefficientDerivativeIntegralBounds_of_laws` 19 with `lowestKType_lieWord_normBound` 33) are one sentence each naming ingredients: real estimates behind pointers at essential steps. The assembly (v_0, w_0, L26 (b), L27, volDeg, C = C1+C3+C2+201) was re-checked: sound. | Flagged in the text; added `res:P6.S9.R06.L28.Ledger`. |
| res:P6.S9.R06.L29 | SOUND | (none) | Steps 1 to 4 checked against `loc_cls`. The bump construction of Step 3 (Re of the conjugate of e_U(u) > 0 on the support, L x0 = 1) and the additive shift of Step 4 are correct. | none |
| res:P6.S9.R06.L30 | SOUND | minor | Compressed lattice computation; the key mechanisms are on the page: Gamma inside Gamma', Gamma' self-dual because conj(s) = s^{-1}, A2 = A1-perp, splitting by integral Witt projections off S0 and m-divisibility at W0. Minor: the description of the lattices at S0 ("scale the coordinates by powers of a, abar, m, mbar") is vague. Sizes: `pieces_bf` 263, `piecesFB_is_and_splits` 211, `pcBF_splits` 124, `fourierJacobiToBessel_lattice_splits` 95. | none |
| res:P6.S9.R06.L31 | SOUND | minor | (a) torus reduction via Iwasawa and the three clauses (pt), (shift), (iso) is correct; "(shift) forces t_l - 1 in O" is an odd phrasing of t_l in O. (b) basis extension mod varpi^dp and r = gk in R(x) are correct. (c) assembly is as in `std_good`. | none |
| res:P6.S9.R06.L32 | SOUND | (none) | (a), (b) by splitting u into core and line components; (c) self-duality of I = a^s abar^{-s} m^{s+1} mbar^{-s-1} (conj(I) = I^{-1}) and the `latCore_zero_split` argument for (ann), (ex): correct. | none |

Outlines found: 3 (L25 mu-step; L26 (a) key estimate; L28 estimates (iii), (iv)).

## LEDGER REMARKS

Before this referee: 0 (the third pass had deleted all four). After: 4.
- `res:P6.S9.R06.L25.Ledger` (new). Open inputs:
  - (1) The Hilbert-space form of the Zuckerman decomposition (S, pi_{0,s}, p_s, pr_s, c_s, form identity, eigenvalues). Lean: `PositivityTheory.RgHe.Dec.decomposition_existence_holds`, dominated subtree 37, cone about 7550.
  - (2) The corner identity. Lean: `PositivityTheory.RgHe.Sl.corner_val`, with `Com.th_proj`, `Com.cap_of`, `Com.qdet_int`; cone about 1150.
  - (3) The step mu -> mu - delta_j. Lean: `PositivityTheory.RgHe.SM.stepM`, 75.
- `res:P6.S9.R06.L26.Ledger` (new). Open inputs:
  - The decomposition in the form `DecB.unitary_decomposition_exists` (`DecEx`; dominated subtree 3, cone about 7500).
  - `Comat`: `Com.comatrix_word_bound`, 10, with `kFiniteWordBound_indefUnitary`, 17.
- `res:P6.S9.R06.L28.Ledger` (new). Open: the two translated-coefficient integral estimates, about 110 declarations; entry points are listed in the remark.
- `res:P6.S9.R06.Ledger` (restored). The third pass deleted it as "all items closed", which is not the case. Restored as a theorem-level summary that now lists only the archimedean branching items.
- Inherited items resolved (verified on the page): the archimedean Rallis package of old `L3.Ledger` (L3), the reduction step of old `L6.Ledger` (2) (L17), and the goodness of the standard frames of old `L7.Ledger` (L22, L29 to L32).
- Old `L6.Ledger` (1) (the branching input) was not restored under its old label. Its content now sits in the L25, L26 and L28 Ledgers, and the restored theorem-level Ledger points to them.

## CHANGED BY THE REFEREE

(none: no printed statement was changed and no result was added)

## REQUESTS TO OTHER FILES

- `P16_S15.tex` (generated Ledger table):
  - Drop `res:P6.S9.R06.L3.Ledger`, `res:P6.S9.R06.L6.Ledger` and `res:P6.S9.R06.L7.Ledger`.
  - Add `res:P6.S9.R06.L25.Ledger`, `res:P6.S9.R06.L26.Ledger` and `res:P6.S9.R06.L28.Ledger`.
  - Keep `res:P6.S9.R06.Ledger`, which now exists again.
- `label_index.tsv` maintainers: if remark labels are indexed, add the four Ledger labels above.
- `P15_S6.tex` (A.6.26), optional: if an Appendix A entry ever gives the Hilbert-space (smooth-vector) form of Zuckerman's decomposition, with the projections, the equivariant maps to the summands and the form identity, then input (1) of the L25 and L26 Ledgers can be closed by citation.
