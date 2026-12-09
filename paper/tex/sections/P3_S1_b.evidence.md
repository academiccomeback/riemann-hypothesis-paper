# Evidence for P3_S1_b (units P3.S1.R10d to P3.S1.R19, file order)

Writer chunk P3_S1_b. Tools: `rhq.py sig/src/file`, `rhx.py deps/users`. Scratch: `paper/tex/build/scratch_P3_S1_b_writer/`.
Markers: PROOF-READ (Lean body read, text follows it), STATEMENT-READ, INFERRED.

## General remarks (apply to all units)

- No unit of this chunk is Ready C or D: no STATEMENT PASS was required. No ledger entry is filed.
- Origin marks are printed as tagged. For the units tagged Origin C (R10d, R10e, R10f, R10g, R10h, R10i, R11) the
  printed statements are the archive's generalisation (arbitrary ring R acting on V, additive realisation rho), which is not
  literally the published statement (Stuhler, Grayson, Bost: Euclidean or O_K-lattices). Following W4 ("on any mismatch the
  unit becomes origin R or F") each of these units carries a complete proof that follows the Lean proof. RECOMMENDATION to the
  editors: change R10d, R10e, R10f, R10g, R10h to origin F (their proofs are PROOF-READ transcriptions); R10i and R11(a) may stay C.
- New auxiliary lemmas (numbered before their unit, labels `res:<unit>.L<k>`), each a Lean declaration called by the unit's proof:
  `P3.S1.R10f.L1` (`Formalism.HN.rank_range_eq_and_degree_le`, with `Formalism.F.GramDetLe`), `P3.S1.R10f.L2`
  (`Formalism.HN.norm_starProjection_le`), `P3.S1.R10j.L1` (`Formalism.HN.gram_block_determinant`, statement `GramBlock`),
  `P3.S1.R10j.L2` (`Formalism.HN.place_decomposition`, statement `PlaceSplit`), `P3.S1.R10l.L1` (reduction lemma written for the
  exposition, origin R; closest Lean: `Formalism.HN.DualPolygon.key_lemma`, `mu_dual`), `P3.S1.R15.L1`
  (`Formalism.ExtensionFiltration.good_bad_split`, statement `GoodBadCut`; a dominated child of the R15 root, not in lean_roots).
  The editors should number them and re-run the order check (all of them only use earlier results).
- A notation paragraph "Framed spaces" (unnumbered) precedes R10j.L2; it recalls R01/R16/R10(iv) notation (z_v, ||.||_v, <.,.>_v,
  rho, E_V, E_v, T_v(phi), ||phi||_v, h(phi), ht, size) and fixes the constant c_K = (1/2)log 2 - log|d_K|/(2[K:Q]) with
  mu = 2 slope_rho - 2 c_K (equation `eq:cK`). The editors should check that this matches the wording of R01/R16 in chunk P3_S1_a.
- NOTATION PROPOSALS (W6): least/largest size are written size_min(B), size_max(A) (the sketch's l(B), Lambda(A) clash with the
  Galois prime l and with Lambda for discrete subgroups / von Mangoldt). Local letters were chosen to avoid the fixed letters of
  C.1 where the sketch left freedom: R10m t -> tau, d -> c, n -> D'; R13 n -> s, P -> alpha, Lambda -> beta, eps -> eta, t -> theta;
  R12(c) a_w -> c_w; R10k psi -> Psi; R18 sigma_w -> varsigma_w, a_w -> alpha_w, n_w -> D_w; R10e/R13/R15 ranks kappa_*.
  [Superseded by REVIEW RESPONSES M1/M2: the writer's draft used x for vectors and b for bases, which R01 does not
  (R01 uses y and beta); the referee switched the chunk to R01's notation.]
- W10 budget lines: not applicable (no inequality of this chunk is an estimate charged to the bracket; all statements are exact
  and family-free).
- Census entries (audit_C5#C5-R08, audit_C10#C10-R02/R03/R05, audit_C14#C14-R03/R04/R05, audit_C8#C8-R10, audit_C20#C20-R24) were
  only located by grep; the Lean was read directly instead.

## P3.S1.R10d (The canonical steps) [C]
- `Formalism.HN.HNStep` STATEMENT-READ (Statement.lean 64-72); `Formalism.HN.hnStep` (def) read.
- `Formalism.HN.hnStep_spec` (term `hnStep_of ...`) and `Formalism.HN.hnStep_of` (HNStep.lean 18-156) PROOF-READ. The printed proof
  is that proof: g = deg - theta rk supermodular; property (P); closure under sums; saturation via SatR; strictness via RatioMax.
- Used: R10a (a),(b),(c),(e),(f), R10b, R10c (a),(b); `Formalism.F.saturProps` (STATEMENT-READ: saturation has the same rank),
  replaced by the standard fact rk(Lambda) = dim R Lambda for discrete Lambda (Bourbaki TG VII §1).
- Sketch and Lean agree.

## P3.S1.R10e (Slope list and polygon) [C]
- `Formalism.HN.HNSlopes` STATEMENT-READ; `slopeList`, `hnPoly` defs read (note slopeList is 0-indexed in Lean:
  lambda_{j+1} = sup{theta : j < rk L_{>=theta}}; the paper indexes from 1).
- `Formalism.HN.polygon_slopes_characterization` (term) and `Formalism.HN.hnSlopes_of` (HNSlopes.lean 87-315) PROOF-READ; the
  printed proof follows it (key claim hiff, attainment via Nat.find, polygon identity by strong induction with an eps argument,
  polygon bound via supermodularity). The helper lemmas `sum_ite_val_lt_sub_mul_mono/anti`, `card_filter_val_lt_alt` are
  elementary finite-sum facts, used in the text as one-line computations (INFERRED from their names and use; not read).
- Sketch and Lean agree.

## P3.S1.R10f (Slope inequality for a bounded module map) [C] + L1, L2
- `Formalism.HN.SlopeIneq` STATEMENT-READ; `slope_inequality_general`, `slopeIneq` (terms) and `slopeIneq_of` (SlopeIneq.lean
  306-506) PROOF-READ.
- L1: `Formalism.HN.rank_range_eq_and_degree_le` (85-140) PROOF-READ; `Formalism.F.GramDetLe` STATEMENT-READ (the determinant
  comparison is quoted from Horn-Johnson; the extension from integer to real coefficients `norm_sum_smul_map_le_mul_of_bounded`
  INFERRED from its use: homogeneity + continuity, written out).
- L2: `Formalism.HN.norm_starProjection_le` (141-205) PROOF-READ (rounding argument reproduced).
- `slopeIneq_of_lemma` (injective case, 252-305) STATEMENT-READ; replaced by L1 applied to N (same content).
- Used beyond deps: R10d (proof of (a), saturation has the same rank). Order OK.
- Sketch and Lean agree.

## P3.S1.R10g (Sums of semistable pieces; orthogonal sums) [C]
- `Formalism.HN.HNSum` STATEMENT-READ; `polygon_slope_sum`, `hnSum` (terms), `hnSum_of` (195-257), `hnSum_orth` (56-90),
  `hnSum_split` (116-134), `muMin_sup_le_muMin_of_orthogonal` (172-194), `le_muMin_sup_of_le_muMin` (137-171) PROOF-READ.
  `Formalism.F.orthSum` STATEMENT-level (orthogonal sum of discrete groups: discrete, covol multiplies), proved inline.
- Used beyond deps: R10d (claims (2), (4) of its proof). Order OK.
- Sketch and Lean agree (Lean also gives A ∩ B = 0; added to the statement).

## P3.S1.R10h (Shift invariance) [C]
- `Formalism.HN.ShiftInvariance` STATEMENT-READ; `shiftInvariance` (term), `shiftInvariance_of` (138-185) PROOF-READ;
  helpers `shiftInv_mu`, `shiftInv_isSat_iff`, `shiftInv_sum` STATEMENT-level from their use (contents written out: the
  characterisation of mu via R10c(b), the rank criterion for saturation, the polygon sum).
- Used beyond deps: R10a (c),(e), R10d (proof of (a)). Order OK. Sketch's polygon variable k renamed l.

## P3.S1.R10i (Duality of discrete subgroups) [C]
- `Formalism.HN.duality_basic` (Duality.lean 155-192) PROOF-READ (dual basis route). `Formalism.HN.dualZ` def read.
- Added to the statement: R Lambda^* = R Lambda and the dual-basis description (both are in the Lean proof; used by R10l.L1).
- The slope part of `Formalism.HN.Duality` is not stated (outside the cone, as the unit's note says).

## P3.S1.R10j (Height of an image; size inequality) [R] + L1, L2
- `Formalism.HN.HtImage`, `SizeIneq` STATEMENT-READ (StatementPl.lean 108-131); `ht`, `size`, `htQ`, `sizeQ`, `leastSize`,
  `largestSize`, `gramPl`, `opNormAt`, `htMap`, `muDef`, `muMaxDef`, `muMinDef` defs read; `realize`, `realizeRaw`, `fcoord`,
  `normAt`, `majAt` (StatementMaj.lean) read.
- (a): `height_image_formula` (term), `htImage_of` (HtImage.lean 289-472) PROOF-READ; the printed proof follows it (map T,
  saturation of A ∩ ker phi, quotient Q, bijection Q -> rho'(phi A), place splitting, GramBlock). Helper
  `orthogonal_complement_place_split`, `span_quotient_lattice_eq` STATEMENT-level (written out).
- (b): `sizeIneq` (term), `sizeIneq_of` (SizeIneq.lean 62-168) PROOF-READ; it uses SizeMu (R16: size = exp(c - slope),
  leastSize = exp(c - muMax), largestSize = exp(c - muMin)); these formulas are re-derived inline in the text (eq. R10j-sizes)
  from the definitions and the Z-rank of R16.
- L1: `Formalism.HN.GramBlock` STATEMENT-READ (DefsPl.lean 25-40); `gram_block_determinant` (49-212) structure read: adapted
  orthonormal basis, then a Hadamard-type bound prod ||T f_a||^2; the printed proof follows this route with Hadamard's inequality
  (A.3.6, not in the unit's deps; A.3.6 is in the deps of R11/R12).
- L2: `Formalism.HN.PlaceSplit` STATEMENT-READ (DefsPl.lean 14-24); `place_decomposition` (term) read; its helpers
  `PlaceDecomposition.split_eq`, `finrank_piece` NOT read; the printed proof (stability under the Minkowski image of O_K) is
  written for the exposition (route INFERRED; standard), the dimension statement is cited from R16 (`finrank_span_complex`).
- Origin R as tagged; in fact the proof follows the formalization (could be F).
- Lean (a) has no hypothesis phi(A) ≠ 0; neither has the printed (a).

## P3.S1.R10k (Change of realisation; realisation of a quotient) [F]
- `Formalism.HN.Rerealize`, `QuotRealize` STATEMENT-READ (QuotRealize.lean 33-70); `dualLat`, `dualFrame` defs read.
- (a): `lattice_rerealization` (Rerealize.lean 197-342): first 80 lines PROOF-READ (norm identity, map zl, bijection of
  submodules, rank, `transfer` lemma for equal-norm realisations); the rest are the analogous identities for the listed
  quantities (not read line by line). Printed proof: same route via the isometry observation (*).
- (b): `quotient_lattice_realization` (394-483) PROOF-READ; helpers `QuotientRealization.exists_mat`, `tv_injective`,
  `proj_eq_tv`, `proj_norm_sq`, `covol_eq_of_norm_eq` STATEMENT-level from their use (contents written out in the proof).
- DISAGREEMENTS: Lean (a) has no "totally complex" hypothesis (the printed proof notes it uses no property of K);
  in (ii) the size identity is stated for N ≠ S only (Lean's value at rank 0 is a convention).

## P3.S1.R10l (Duality of framed lattices) [R] + L1
- `Formalism.HN.DualPl` STATEMENT-READ (QuotRealize.lean 72-82); `dual_polygon_identity` (DualPl.lean 1520-1597) and the 1600-line
  file NOT read; `DualPolygon.key_lemma` (covol(A^vee ∩ ann N) covol(A) 2^{[K:Q] rk} = |d|^{rk} covol(N)) and
  `DualPolygon.mu_dual` (muMax(A^vee) = log 2 - log|d|/[K:Q] - muMin(A), and symmetrically) STATEMENT-READ: the printed result
  matches mu_dual exactly (2c_K = log 2 - log|d|/[K:Q]).
- The printed proof is a reduction written for the exposition (origin R): trace pairing Tr f(x) = <2J rho^vee f, rho x>,
  A^dagger (trace dual) realised as rho(A)^*, A^vee = D A^dagger with D the different (N D = |d_K|), Lemma L1 (abstract duality of
  realised modules), R10h (shift by -log 2), R04 (multiplication by D). Classical inputs quoted with references: different and
  N(D) = |d_K| (Neukirch III.2.9), non-degeneracy of the trace form (Neukirch I.2.8), Minkowski lattice (via R16).
- Results used beyond deps: R04, R10h, R10j (eq. R10j-sizes). All earlier in file order.
- DISAGREEMENT/precision: the size identities are stated for D ≥ 1 (for D = 0 Lean's values are conventions).
- RELATION WITH P3.S1.R07: this unit proves muMax(A^vee) = -muMin(A) and muMin(A^vee) = -muMax(A); R07 can cite it.

## P3.S1.R10m (Rescaling a frame) [F]
- `Formalism.DivisionValues.KappaInvariance` STATEMENT-READ (PassageScaleFree.lean 141-173); defs `scaleFrame`, `detRatio`,
  `meanLog`, `lcv`, `gram` read; `kappa_invariance` (KappaNormalise.lean 309-380) PROOF-READ; `dual_lattice_measure`
  (DualMu.lean 14-49) PROOF-READ; `DualMu` statement read. Helpers `dualFrame_scaleFrame`, `opNormAt_scale_alt`, `mean_log_sqrt`,
  `gram_scaleFrame` STATEMENT-level from use (one-line identities written out).
- DISAGREEMENT: in (b) Lean has no condition on X_S (its matrix inverse and division are total); the paper states the identity
  of numerators for all X_S-free data and the ratio identity for invertible X_S (denominator then positive).

## P3.S1.R11 (Euclidean one-step slope inequality; two consequences) [C]
- Roots: `Formalism.HN.slopeIneq`, `slope_inequality_general` (= R10f, see there); `Formalism.F.SlopeInequality` STATEMENT-READ;
  `Formalism.ExtensionFiltration.DescentSlope`, `SpanMuMin` STATEMENT-READ; `spanMuMin`, `descentSlope` (terms),
  `span_min_slope` (SpanMuMin.lean 146-187) and `descent_slope` (DescentSlope.lean 128-179) PROOF-READ; `muDef_line`,
  `muMin_line`, `slope_image_injective` STATEMENT-READ (slope_image_injective depends on `height_image_formula`, index-confirmed;
  the printed (c) derives it from R10j(a) and R02).
- DISAGREEMENT WITH THE SKETCH: the sketch states only the Euclidean inequality (which is R10f for R = Z: duplication); the
  further Lean roots DescentSlope and SpanMuMin are different number-field statements. The unit now states (a) the Euclidean
  case, (b) SpanMuMin, (c) DescentSlope. Recommendation: rename the unit and keep (b),(c) here (they are used by R13).
- Results used beyond deps: R10f, R10c, R10d, R10a, R10j, R16, R02. All earlier. A.3.6 not used.

## P3.S1.R12 (Slope inequality with mean height) [R]
- `Formalism.HN.SlopeIneqMean` STATEMENT-READ; `slope_inequality_mean` (term) and `slopeIneqMean_of` (SlopeIneqMean.lean 117-248)
  PROOF-READ (rescaling the target frame by c_v = ||phi||_v e^{-s}, then SlopeIneq with C = e^s); helpers `opNormAt_pos`,
  `opNormAt_smul`, `normAt_map_le` STATEMENT-level.
- `Formalism.AtG.SlopeInequalityDenominators` STATEMENT-READ; `grid_lemma_A` (FrameHeightOfDualSlope.lean 405-435) PROOF-READ;
  `denIdeal`, `log_absNorm_denIdeal` read; it uses `Formalism.HN.IdealScale` (equalities for mu, muMax, muMin of I M; STATEMENT-READ);
  the paper uses only the inequality of R04 for muMax(IB).
- DISAGREEMENT WITH THE SKETCH: the sketch omits part (c) (denominators), which is a Lean root; added.
- Results used beyond deps: R10f (not R11), R04, R08a (l_w). A.3.6 not used.

## P3.S1.R13 (Slope descent for a jointly injective family) [F]
- `GlobalTheory.DescentFamily.descent` (HtMapLeOfPoints.lean 69-144), `numeric` (15-27), `htMap_le_of_points` (34-57) PROOF-READ;
  `GlobalTheory.AllWt.IsGram`, `HasGram`, `slope_sq`, `slope_sq_eq`, `norm_realize_sq` read; `opNormAt_le_of_points`,
  `Formalism.BranchingDeterminantCap.power_slope_mu` (PowMu) STATEMENT-READ.
- DISAGREEMENT (formulation): Lean states the lemma for norm families N : (K ->+* C) -> V -> R admitting a frame (HasGram),
  with the norm hypotheses for all embeddings; the paper states it for framed spaces with hypotheses at the places only (a formally
  stronger statement; the Lean proof uses only sigma = sigma_v, and slope_sq = mu in any realising frame by slope_sq_eq).
- Route: as Lean, except that mu(B^s) = mu(B) is derived from R10g(b) instead of power_slope_mu (a Lean root of R02 whose
  printed form in chunk P3_S1_a is unknown); the operator-norm bound from K-points uses the density of sigma_v(K) in C
  (the content of opNormAt_le_of_points, INFERRED from its statement).
- Results used beyond deps: R10g, R11 (b),(c), R16.

## P3.S1.R15 (Cutting off a small bad part) [F] + L1
- `GlobalTheory.CutNum.slope_good_ge` (MajAtAddRight.lean 111-143), `GlobalTheory.CutNum.numeric` (93-110) PROOF-READ.
- L1: `Formalism.ExtensionFiltration.GoodBadCut` STATEMENT-READ (MuMaxMinkowski.lean 41-61); `goodBadCut` (term),
  `good_bad_split` (GoodBadCut.lean 383-458) PROOF-READ; helpers `rk_add`, `ker_cut`, `rk_map_cut`, `map_cut_le`,
  `smul_mem_map_cut`, `opNormAt_le`, `log_htQ`, `rk_mul_mu`, `selfAdj_of_pyth` STATEMENT-level from use (each written out).
- Same HasGram remark as R13; the sketch's "orthogonal at every place" is the Lean Pythagoras hypothesis, from which
  self-adjointness is derived (as `selfAdj_of_pyth`, using that sigma_v(K) is not real).
- The conclusion includes L ∩ im e ≠ 0 (shown in the proof; in Lean it is implicit in the numeric lemma).
- Results used beyond deps: R10j(a), R10a (b),(d), R10c(b), R02, R13 (density argument). All earlier.

## P3.S1.R18 (Integrality into the dual) [F]
- `Formalism.DivisionValues.DivIntoDualShift` (DivIntoDualShift.lean 133-148), `ShiftPairing` (127-132), `DivIntoDual`
  (DivIntoDual.lean 11-22) STATEMENT-READ; `divisor_into_dual_shift` (720-731), `shift_pairing_formula` (684-719),
  `divisor_into_dual_lattice` (49-62), `reduction_first_step` (VwEqZeroOfNotMem.lean 34-61),
  `DualLatticeDivisor.mem_range_of_vw_nonneg` (17-46) PROOF-READ; defs `IsShift`, `IsShiftAt`, `vw`, `smulLat`, `matLat`,
  `localization₂`, `locS` read. The index marks these "outside-cone" (a lower bound, W8).
- The census name `StepA` is the statement proved by `reduction_first_step`.
- No disagreement. The hypothesis "shift" is the Lean IsShift (existence of alpha_w per place), as in R08.

## P3.S1.R19 (Index and covolume formulas) [F]
- `Formalism.E.SubIndexNorm`, `HermDual`, `CovolGram`, `hdual` STATEMENT-READ; `indexEqNormDet` (22 lines),
  `covolumeEqSqrtDetGram` (23 lines), `hermDual` (term), `subIndexNorm` (term) and `hermDual_of` (HermDualOf.lean 62-192)
  PROOF-READ (dual basis d_k = sum (G^{-1})_{jk} b_j, then (a); unit criterion via `isUnit_algebraNorm_int_iff_isUnit`,
  written out with Cayley-Hamilton).
- Classical inputs quoted: det_Z = N_{S/Z} det_S (Bourbaki Alg. III §9), #(M/f(M)) = |det f| (Smith normal form, A.3.4; not in
  the unit's deps, which are empty).
- In (b)(ii) Lean's relIndex is [Lambda^# : Lambda ∩ Lambda^#] = [Lambda^# : Lambda] since Lambda ⊆ Lambda^# by (i).

## Build
- `python build_section.py .../P3_S1_b.tex --name P3_S1_b`: OK, 0 undefined control sequences, 0 multiply defined labels,
  0 overfull boxes > 10pt; 72 undefined references, all to other chunks (R01, R02, R04, R08, R08a, R10, R10a-c, R16) or to
  Appendix A (A.3.2, A.3.3, A.3.4, A.3.6).
- Page count reported by the harness: 14.

## REVIEW RESPONSES (referee of P3_S1_b; review in paper/tex/reviews/P3_S1_b.review.md)
Writer's versions kept in paper/tex/build/scratch_P3_S1_b_referee/. All 16 statements re-checked against the Lean
statements and all proofs redone; no blocker, no major. Labels, origin marks and Lean lines unchanged (checked by diff).
- M1 (notation of R01 re-introduced with other symbols; "with an involution"; re-definitions of ht(L/S), size(L/S),
  least/largest size, A^vee, dual frame, lcv): FIXED. Paragraph "Framed spaces" rewritten as a recall of R01/R16 in
  their symbols ((V,beta,X), [y]_v, |y|_v, h_v, rho: V -> E_iota, E_v, |S_infty|, ht(N,S), size(N,S)); names
  size_min/size_max for the least/largest size of R01(iii), T_v(phi) for the matrix of R16(c), and the convention
  ht(N,N) = 1 stated there; "with an involution" deleted; R10j, R10l, R10m now refer to R01(iii),(iv) instead of
  re-defining. NOTATION PROPOSAL to the editors: size_min, size_max, T_v(phi), ht(N,N) = 1.
- M2 (fixed letters x, b, t, u, d, a, j, f, epsilon, p_0, psi, J reused; R, E, F clash with the row lattice and the
  host field): FIXED. x -> z; b -> beta; t -> gamma (R18); u -> e_i (bases), y_1, y_2 (R15); d_l -> beta^#_l and
  j -> i' (R19); a, a' -> l, l' (R10m), a, b elements -> y_1, y_2 (R10g); f in V -> z (R13), f map -> g (R19);
  epsilon -> jmath (R10f.L1); p_0 and nearest integers -> an integer vartheta and integers c_i(vartheta) (R10f.L2);
  psi' -> phi' (R18); J -> mathcal J (R10k), conjugation bar (R10l); m_gamma -> Delta_gamma (R10j.L2); ring R ->
  mathcal R, spaces E, F, E_2, E' -> mathcal E, mathcal F, mathcal E_2, mathcal E'; N_g, N_b -> N_+, N_- (R15);
  real parameter beta of R11(b), R13 -> lambda (beta is now the basis). f in V^* kept in R10l (R01(iv) uses f);
  d_K kept (discriminant, as in R01).
- M3 (duplications): FIXED. eq:R10j-sizes removed (it was R16(e) and unused in R10j(b)); R10l Step 5 cites R16(e);
  R13(ii) cites R02(d) for rk B^s = s rk B and mu(B^s) = mu(B); (G1), (G3) cited instead of Bourbaki in R10d(a),
  R10f(a), R10f.L1, R10h(a), R10i, R10l Step 2. R10j.L2 kept with its short proof (R16's statement does not contain
  the place decomposition; it now says that the argument is that of the proof of R16(f)); EDITORS may move
  Formalism.HN.place_decomposition into the statement of R16.
- M4 (R02 cited outside its hypotheses in R11(b),(c), R15.L1; R02 in R10l Step 4): FIXED. New display eq:R11-ht
  (mu(N) = -2 log size(N) = -log ht(N)/(|S_infty| rk N), R16(e), any non-zero f.g. N) used in R11(b),(c), R15.L1;
  R10l Step 4 cites R04(b) and the definition of mu in R01(iii).
- M5 (thin steps): FIXED. R13: kappa_B >= rk Phi(A) = kappa_A; R11(c): B != 0 and the final combination written;
  R10e(d): case N = 0; R10f(a): L != 0; R10l.L1: deg L' = -deg L written; R10k(b): S saturated in N, and the map
  p rho(y) -> rho''(pi y) well defined (rho'' injective); R10h(d): length of the slope list.
- M6 (R12(c) cited R08a for l_w): FIXED, cites R01(vi).
- M7 ("is clear" in R10g(b), R10m(c)): FIXED, reasons written.
- M8 (origin marks C on R10d to R10i, R11 although the archive's generalisation and proof are printed; R10j marked R
  although its proof follows the formalization): NOT REPAIRED (marks kept by instruction); for the editors (W4).
- Build after repair: build_section.py ... --name P3_S1_b: OK, 15 pages, 0 undefined control sequences, 0 multiply
  defined labels, 0 overfull boxes > 10pt (max 8pt); 92 undefined references, all to chunk P3_S1_a (R01, R02, R04,
  R08, R10, R10a, R10b, R10c, R16) or Appendix A (A.3.2, A.3.3, A.3.4, A.3.6).

## AUDIT REPAIR (audit in paper/tex/reviews/audit_P3_c.md; versions before the repair kept in paper/tex/build/scratch_P3_S1_b_auditrepair/)
### P3.S1.R10f.L2 (Projections and bounded additive maps)
- Lean read: `Formalism.HN.norm_starProjection_le` (SlopeIneq.lean 141-205) PROOF-READ, both branches: `by_cases hC : C < 0`
  (lines 145-155: `hb : ∀ g, β g = 0` from `‖β g‖ ≤ C‖α g‖`, `C < 0`, `‖α g‖ ≥ 0`; then `α g = 0` from `0 ≤ C‖α g‖`; both
  sides rewritten to 0 by `map_zero`, `norm_zero`, `mul_zero`) and the branch `0 ≤ C` (lines 156-204, the rounding argument;
  `C ≥ 0` is used in the last step `mul_le_mul_of_nonneg_left e4 hC`). Helpers PROOF-READ: `Formalism.HN.le_of_forall_nat_mul_le_mul_add`
  (17-28: `n a ≤ n b + K` for all `n ≥ 1` gives `a ≤ b`; printed as "divide by vartheta and let vartheta -> infinity"),
  `Formalism.HN.norm_sum_sub_round_smul_le_sum_norm` (29-38: `|t - round t| ≤ 1/2 ≤ 1`, triangle inequality). Mathlib facts
  used (`norm_starProjection_apply_le`: `‖p'v‖ ≤ ‖v‖`; `Submodule.orthogonal_orthogonal` in the proof of `hw`:
  `alpha(g) - p alpha(g)` lies in `span(alpha(S))`) STATEMENT-READ from their use; they are standard facts on orthogonal
  projections in finite dimension and are written as such in the text.
- Statement: unchanged (the auditor's correction `C in R` agrees with the Lean, `(C : ℝ)` with no sign hypothesis).
- Added: the proof now opens with the case `C < 0` (the hypothesis gives `0 ≤ ‖beta(g)‖ ≤ C‖alpha(g)‖ ≤ 0`, so `beta(g) = 0`,
  `C‖alpha(g)‖ = 0`, hence `alpha(g) = 0` as `C ≠ 0`; both sides are 0 by linearity of p, p'), as in Lean lines 145-155.
  The case `C ≥ 0` is the former argument, now introduced by "Let now C ≥ 0", with the bound
  `‖alpha(g_vartheta)‖ ≤ vartheta‖p alpha(g)‖ + sum_i ‖alpha(s_i)‖` written separately, the middle term
  `C‖alpha(g_vartheta)‖` (the hypothesis at `g_vartheta`) inserted in the final chain, and the use of `C ≥ 0` (multiplying
  that bound by C) and of `‖p'v‖ ≤ ‖v‖` named; a parenthesis says why `alpha(g) - p alpha(g)` lies in `R alpha(S)`
  (`(R alpha(S))^perp^perp = R alpha(S)`, finite dimension), matching `hw` in Lean.
- Ledger remark `rem:P3.S1.R10f.L2.ledger` deleted (no reference to it in any .tex outside the build directories).
- Remains: nothing. The statement and every step of the proof are PROOF-READ.
- Nothing else in `P3_S1_b.tex` changed (checked by diff against the backup).
- Build: `python build_section.py .../P3_S1_b.tex --name P3_S1_b`: OK, 15 pages, 0 undefined control sequences, 0 multiply
  defined labels, 0 overfull boxes > 10pt (max 8pt); 92 undefined references (to chunk P3_S1_a and Appendix A, as before).


## REVIEW 2 (PASS 3)
Stage B proof-level second read of `P3_S1_b.tex` (all 22 numbered results: 16 main units `R10d`--`R10m`, `R11`, `R12`, `R13`, `R15`, `R18`, `R19` and 6 helper lemmas `R10f.L1`, `R10f.L2`, `R10j.L1`, `R10j.L2`, `R10l.L1`, `R15.L1`). Full review in `paper/tex/reviews/P3_S1_b.review2.md`; backup and batch dumps in `paper/tex/build/scratch_rev2_P3_S1_b/`.

### Lean declarations read
- **Batch signature audit (`rhq.py sig`)**: all 76 unique Lean names in the 22 `\Lean{...}` blocks resolved (`rc=0`, 0 missing); all `dom` counts are in 1..36 (no disguised outline over a large cone).
- **Inline `\LeanRef{...}` audit**: 0 `\LeanRef` pointers occur in `P3_S1_b.tex`.
- **STATEMENT-READ** (`rhq.py src`):
  - `Formalism.HN.HNStep`, `Formalism.HN.hnStep`, `Formalism.HN.HNSlopes`, `Formalism.HN.slopeList`, `Formalism.HN.hnPoly`, `Formalism.F.GramDetLe`, `Formalism.HN.SlopeIneq`, `Formalism.HN.HNSum`, `Formalism.HN.ShiftInvariance`, `Formalism.HN.dualZ`, `Formalism.HN.GramBlock`, `Formalism.HN.PlaceSplit`, `Formalism.HN.HtImage`, `Formalism.HN.SizeIneq`, `Formalism.HN.Rerealize`, `Formalism.HN.QuotRealize`, `Formalism.HN.DualPl`, `Formalism.HN.SlopeIneqMean`, `Formalism.HN.gramPl`
  - `Formalism.HermitianLatticesTheory.majAt`, `Formalism.HermitianLatticesTheory.normAt`
  - `Formalism.DivisionValues.KappaInvariance`, `Formalism.DivisionValues.scaleFrame`, `Formalism.DivisionValues.detRatio`, `Formalism.DivisionValues.meanLog`, `Formalism.DivisionValues.lcv`, `Formalism.DivisionValues.gram`, `Formalism.DivisionValues.DivIntoDualShift`, `Formalism.DivisionValues.ShiftPairing`, `Formalism.DivisionValues.DivIntoDual`, `Formalism.DivisionValues.IsShift`, `Formalism.DivisionValues.IsShiftAt`
  - `Formalism.F.SlopeInequality`, `Formalism.ExtensionFiltration.DescentSlope`, `Formalism.ExtensionFiltration.SpanMuMin`, `Formalism.ExtensionFiltration.GoodBadCut`
  - `Formalism.AtG.SlopeInequalityDenominators`, `Formalism.AtG.denIdeal`
  - `GlobalTheory.AllWt.IsGram`, `GlobalTheory.AllWt.HasGram`, `GlobalTheory.AllWt.slope_sq`
  - `Formalism.E.SubIndexNorm`, `Formalism.E.HermDual`, `Formalism.E.hdual`, `Formalism.E.CovolGram`
- **PROOF-READ** (`rhq.py src`):
  - `Formalism.HN.hnStep_spec`, `Formalism.HN.hnStep_of`
  - `Formalism.HN.polygon_slopes_characterization`, `Formalism.HN.hnSlopes`, `Formalism.HN.hnSlopes_of`
  - `Formalism.HN.rank_range_eq_and_degree_le`, `Formalism.HN.norm_sum_smul_map_le_mul_of_bounded`, `Formalism.F.gramDetLe`, `Formalism.HN.norm_starProjection_le`, `Formalism.HN.slope_inequality_general`, `Formalism.HN.slopeIneq`, `Formalism.HN.slopeIneq_of`
  - `Formalism.HN.polygon_slope_sum`, `Formalism.HN.hnSum`, `Formalism.HN.hnSum_of`, `Formalism.HN.hnSum_orth`
  - `Formalism.HN.shiftInvariance`, `Formalism.HN.shiftInvariance_of`
  - `Formalism.HN.duality_basic`
  - `Formalism.HN.gram_block_determinant`, `Formalism.HN.place_decomposition`, `Formalism.HN.PlaceDecomposition.split_eq`, `Formalism.HN.PlaceDecomposition.finrank_piece`
  - `Formalism.HN.height_image_formula`, `Formalism.HN.htImage`, `Formalism.HN.htImage_of`, `Formalism.HN.sizeIneq`, `Formalism.HN.sizeIneq_of`
  - `Formalism.HN.lattice_rerealization`, `Formalism.HN.quotient_lattice_realization`, `Formalism.HN.rerealize`, `Formalism.HN.quotRealize`, `Formalism.HN.QuotientRealization.transport`, `Formalism.HN.QuotientRealization.covol_eq_of_norm_eq`
  - `Formalism.HN.dualPl`, `Formalism.HN.DualPolygon.key_lemma`, `Formalism.HN.DualPolygon.mu_dual`, `Formalism.HN.dual_polygon_identity`, `Formalism.HN.DualPolygon.dual_dual`
  - `Formalism.DivisionValues.kappa_invariance`, `Formalism.DivisionValues.dual_lattice_measure`
  - `Formalism.ExtensionFiltration.spanMuMin`, `Formalism.ExtensionFiltration.span_min_slope`, `Formalism.ExtensionFiltration.muMin_line`, `Formalism.ExtensionFiltration.descent_slope`
  - `Formalism.HN.slope_inequality_mean`, `Formalism.HN.slopeIneqMean_of`, `Formalism.AtG.grid_lemma_A`, `Formalism.AtG.log_absNorm_denIdeal`
  - `GlobalTheory.DescentFamily.descent`, `GlobalTheory.DescentFamily.numeric`, `GlobalTheory.DescentFamily.htMap_le_of_points`, `Formalism.L2.Geo.ExtensionFiltration.opNormAt_le_of_points`
  - `Formalism.ExtensionFiltration.goodBadCut`, `Formalism.ExtensionFiltration.good_bad_split`, `GlobalTheory.CutNum.slope_good_ge`, `GlobalTheory.CutNum.numeric`, `GlobalTheory.CutNum.selfAdj_of_pyth`
  - `Formalism.DivisionValues.divisor_into_dual_shift`, `Formalism.DivisionValues.shift_pairing_formula`, `Formalism.DivisionValues.divisor_into_dual_lattice`, `Formalism.DivisionValues.reduction_first_step`, `Formalism.DivisionValues.DualLatticeDivisor.mem_range_of_vw_nonneg`
  - `Formalism.E.subIndexNorm`, `Formalism.E.indexEqNormDet`, `Formalism.E.hermDual`, `Formalism.E.hermDual_of`, `Formalism.E.covolumeEqSqrtDetGram`

### Repairs made in `P3_S1_b.tex` (statements, labels, `\Origin`, `\Lean` unchanged)
- `res:P3.S1.R10k`~(b) [major]: replaced the incorrect parenthetical `($\rho''$ is injective)` for well-definedness of $p\rho(y)\mapsto\rho''(\pi y)$ with the actual reason, the norm equality $\norm{p\rho(y_1-y_2)}=\norm{\rho''(\pi(y_1-y_2))}$ (matching `QuotientRealization.transport` / `covol_eq_of_norm_eq`).
- `res:P3.S1.R11`~(b) [major]: supplied the missing rank-one / `\cref{res:P3.S1.R16}~(a)` step showing that any non-zero $\cO$-submodule $S\subseteq\cO y$ has $\rk S=1$ hence $\rk_\rho S=\rk_\rho(\cO y)$, so $0$ is the only saturated proper $\cO$-submodule of $\cO y$ (matching `muMin_line`), and cited `\cref{res:P3.S1.R16}~(a)` for $\rk_\rho B_{\ge\theta}=\rk_\rho B$ from $\mathbb KB_{\ge\theta}=\mathbb KB$.
- `res:P3.S1.R10i` [minor]: made $\R$-linear independence of $(e_i^*)$, discreteness of $\Lambda^*$, $\R\Lambda^*=\R\Lambda$, and $\rk\Lambda^*=\rk\Lambda$ explicit in the proof.
- `res:P3.S1.R15.L1` [minor]: separated the $N_-=0$ edge case (where $\varphi N=0=N_-$) before invoking `\cref{res:P3.S1.R16}~(e)` (which assumes non-zero module), matching `good_bad_split`.
- `res:P3.S1.R18` [minor]: noted $\gamma\ne0$ (as $\gamma\notin\fp_w$) implying $l(\phi')\ne0$ when $l(\phi)\ne0$ in Step 1, and explicitly noted the trivial case $B(\phi,z)=0\in\cO$ in Step 2.
- `res:P3.S1.R19`~(a),(c) [minor]: replaced the two raw non-ASCII characters in `Algèbre` and `§9` with pure ASCII `Alg\`ebre` and `\S9`, and cited `\cref{res:A.3.8}~(b)` (with the trivial $\dim\mathcal E=0$ remark) for equality of volume of arbitrary fundamental domains in (c).

### Build
- `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P3_S1_b.tex" --name P3_S1_b_rev2`: OK, 15 pages, 0 undefined control sequences, 0 multiply defined labels, 0 `"Missing character"` lines, 0 overfull boxes > 10pt (max 8pt), 0 non-ASCII characters in `P3_S1_b.tex`, 0 missing labels against `label_index.tsv`.
