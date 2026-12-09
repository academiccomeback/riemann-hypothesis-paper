# Evidence for P3_S1_a.tex (units P3.S1.R01 to P3.S1.R10c, file order)

Chunk 1 of 3 of P3.S1 "Hermitian lattices over number fields". 16 units. No unit is Ready C or D, none carries
"Split REQUIRED" or a TRACING QUEUE, so no STATEMENT PASS and no split lemmas. One ledger entry (P3.S1.R07,
named hypothesis). Marks: PROOF-READ = Lean body read and the text follows it; STATEMENT-READ = statement only;
INFERRED = not read.

## General remarks (all units)

- Notation proposed to the editors (W6), introduced in P3.S1.R01: `S_infty` (infinite places), `sigma_v`,
  frame coordinates `[y]_v`, `|y|_v`, `h_v`, `E_iota` (realisation space), `ht`, `size`, `ht(N,S)`, `size(N,S)`,
  least/largest size, `c_K`, `ell_w`, `sz(w,y)`, `idx_w`, `j_w`, `gr(e)`, `J_varsigma` (shift ideal).
  Fixed letters of C.1 were avoided: basis `beta` (Lean `b`), Euclidean space `\mathcal E` (Lean/sketch `E`),
  ring `\mathcal R` (sketch `R`), shift function `varsigma` (sketch `sigma`), integers `vartheta`, `\mathsf e`,
  slope-list index `\mathsf j`, polygon argument `\mathsf i`, `varpi = det Q`. The glued row lattice uses `\Rrow`.
- Facts (G1)-(G5) ("Facts from the geometry of numbers", unnumbered paragraph after R01) are classical and are
  quoted with one-line proofs; Lean counterparts (STATEMENT-READ): `Formalism.F.covolPos`, `CovolEqGram`,
  `covolAntiSameRank`, `Formalism.RankSupermodularCovolume.covol_eq_relIndex_mul_covol`, `Formalism.F.degQuot`
  (`DegQuot`), `saturProps` (`SaturProps`), `finiteSaturated` (`FiniteSaturated`, proved via `ShortVector`),
  `slopesBdd` (`SlopesBdd`), `GramDetLe`. Editors: decide whether to move them to Appendix A (A.3.6 is the
  nearest entry) or to number them.
- The named-hypothesis cycle recorded in the notes of R16 and R07 ("P3.S1.R10"): for R16 and R02 it is removed by
  proving the needed Harder-Narasimhan facts directly from (G1)-(G5) (different route from Lean, see below); for
  R07 the real dependency is the duality theorem P3.S1.R10l (later chunk), kept as an explicit hypothesis (ledger).

## P3.S1.R01 (definition) Framed hermitian lattices, slopes, dual, height of a map, place weights
- PROOF-READ (definitions read in full): `Formalism.BasicNotions.HLat`, `.Good`, `.rank`, `.mu`, `.muMax`, `.muMin`,
  `.lcv`, `.dualL`, `.dualB`, `.dualX`, `.muDual`, `.muMaxDual`, `.muMinDual` (LocalRingCardinality/DataArith.lean
  61-103); `Formalism.HN.nPl`, `logDisc`, `rkK`, `ht`, `size`, `htQ`, `sizeQ`, `leastSize`, `largestSize`, `gramPl`,
  `opNormAt`, `htMap`, `muDef`, `muMaxDef`, `muMinDef` (HarderNarasimhan/StatementPl.lean 19-71); `Formalism.HN.zl`,
  `IsLat`, `deg`, `rk`, `slope`, `IsSat`, `muMax`, `muMin`, `hnStep` (Statement.lean 12-37); `Formalism.F.covol`,
  `rk`, `deg`, `slope`, `slopes`, `muMax`, `IsSaturated`, `quot` (LatticeSlopes/Statement.lean 11-36);
  `Formalism.HermitianLatticesTheory.vecAt`, `fcoord`, `cnorm`, `normAt`, `majAt`, `realizeRaw`, `realize`
  (HermitianLattices/StatementMaj.lean 17-82); `Formalism.HN.dualLat`, `dualFrame` (QuotRealize.lean 15-30);
  `Formalism.BasicNotions.lw`, `eWL`, `sizeOfVal` (DataArith 39-46); `SizeData₂.lwP`, `SizeData₂.sz`
  (DataParams₂ 203-207); `sFrame`, `uFrame` (DataArith 125-136); `Formalism.L2.DIV.lw_eq_lwP`, `ramw_eq_ramIdx`.
- Census tracing note resolved: the metric attached to a frame is `|y|_v = |X_v^{-1} sigma_v(y)|` (fcoord), the
  realisation is (Re, Im) of the frame coordinates with the standard inner product (one copy per infinite place),
  the dual frame is `(X_v^T)^{-1}`. The census INFERENCE "columns of X_v form an orthonormal frame" is equivalent.
- Deviations: invertibility of frames is part of "framed space"; `s_W`, `u_F` are defined only when all
  `rk N_u >= 1` (Lean total, junk values for rank 0); `sz(w,y)` is defined on finite places of K (at a point Lean
  uses the place set `D.what₂.places.Pl` with `plEq`, `ramIdx = e_w`, `lwP = ell_w`). The canonical step is
  already defined here (R16(f) needs it); R10(iii) repeats it.

## P3.S1.R16 (proposition) Place structure of hermitian lattices
- PROOF-READ: `Formalism.HN.place_lattice_structure` (DiscreteSpanOfLinIndep.lean 269-325) with
  `PlaceLattice.realize_injective`, `sum_embedding_eq_zero`, `linIndep_real`, `discrete_span_of_linIndep`,
  `zl_span_eq`, `place_lattice_structure_lemma(_2)`; `Formalism.HN.htGram_of` (HtGram.lean 341-410) with
  `det_realif`, `gmat`, `amat`, `bmat`, `det_bmat`, `gmat_eq`, `det_gmat`, `abs_det_amat`, `factor_one`,
  `norm_det_gramPl`; `Formalism.HN.sizeMu_of` (SizeMu.lean 39-173); `Formalism.HN.twist_of` (TwistFinrankEq.lean
  29-100); `PlaceDecomposition.finrank_span_complex` (PlaceSplit.lean 335-395 read); `PlaceOperatorNorms.fcoord_map`
  (SlopeIneqMean.lean 48-64); aliases `htGram`, `sizeMu`, `twist`, `rescaleCovol`, `place_decomposition`.
- STATEMENT-READ: `PlLat`, `HtGram`, `SizeMu`, `Twist`, `RescaleCovol` (StatementPl.lean 75-168);
  `rescaleCovol_of` (RescaleCovol.lean 75-165, body not read: route via `place_decomposition`,
  `gram_block_determinant`, which the paper's proof of (f) reproduces mathematically); `split_eq`,
  `span_real_eq_complex`, `dense_comb`, `exists_denom`, `rk_span_eq`, `ShiftInvariance`.
- Route differences (equivalent): (e) Lean obtains least size via attainment of `muMax`
  (`slope_characterization` = R10c, later) and largest size via `SatBasic` (= R10a(d), later); the paper uses
  boundedness (G4), the quotient formula (G3) and continuity of exp. (f) Lean deduces the shifts of
  `muMax`, `muMin`, `hnStep` from the general `ShiftInvariance` (R10h, later chunk); the paper proves them directly
  (saturation is preserved by the linear automorphism Delta; quotient degrees by (G3)). Hence no later result is used.
- Sketch vs Lean: the canonical-step shift of `Twist` is in the realised normalisation (shift `t = c_bar`), not 2t;
  stated accordingly. (b), (c) hold for every number field (as in Lean, `PlLat`, `finrank_span_complex`,
  `fcoord_map` have no total-complexity hypothesis); (d)-(f) need K totally complex (as in Lean).
- Deps used: none numbered (Neukirch I.(5.1),(5.2) for the covolume of O).

## P3.S1.R02 (proposition) Normalisation of mu
- PROOF-READ: `Formalism.BasicNotions.bridge_hn_mu_holds` (RankBoundMonotoneInDimension.lean 975-992),
  `HLat.L_ne_bot` (965-974), `nPl_two_mul` (statement); `Formalism.ExtensionFiltration.log_covolume_slope_mu`
  (CovolumeAssemblyHolds.lean 12-38) = `lcvMu`; `MatrixLatticeEstimates.slope_le_max_slope`
  (JointDModelAppliesUnitLattice.lean 260-278); `Formalism.BranchingDeterminantCap.power_slope_mu`
  (OrthSum.lean 229-294).
- STATEMENT-READ: `bridge_hn_mu`, `LcvMu`, `PowMu` (StatementL.lean 65-76); inside `power_slope_mu`:
  `Formalism.HN.rerealize`, `orthogonal_sum_slope`, `muMax_mono`, `majAt_pi` (bodies not read).
- Route differences: (a) `mu <= muMax`: Lean via `muChar` (R10c, later); paper via R16(e). (d) Lean proves
  `muMax(A^s) <= muMax(A)` with `orthogonal_sum_slope` and `rerealize` (R10k, later); the paper gives a direct
  induction with the projection onto the last factor ((G3), (G5)).
- (b) `mu(O^D)=0`: no Lean statement (census: INFERRED); now proved from R16(d) (Gram matrices = identity).
- Sketch vs Lean: the sketch omits `LcvMu` (stated in (a)) and `PowMu` (stated in (d)); both are Lean roots.

## P3.S1.R03 (lemma) Sum of place weights over a prime
- PROOF-READ: `Formalism.MainNotions.J.sum_lw_e` (SumLogPrimeFactorsLe.lean 218-236), `sum_e_f` (202-217),
  `sum_lwP_le_primes` (303-315), `Formalism.BasicNotions.factEtaMean` (RankBoundMonotoneInDimension 1157-1187).
- STATEMENT-READ: `sum_lwP_le` (276-302), `FactEtaMean` (DataParams₂ 265-268); Mathlib
  `Ideal.sum_ramification_inertia_eq_finrank` (the census name `Ideal.sum_ramification_inertia` resolved).
- Form: `sum_lwP_le_primes` and `factEtaMean` are stated for the place set of a point (bijection `plEq` with the
  finite places of LL, `ramIdx = e_w` by `D.ram_eq`); the paper states the content on finite places of K. Lean's P
  is any finite set of naturals (log 0 = 0); the paper takes positive integers. NO-DEPS confirmed.

## P3.S1.R04 (lemma) Slope under multiplication by a fractional ideal
- PROOF-READ: `J.mu_smul_ideal` (30-72), `J.mu_frac` (73-171), `slopeLatticeData.muMaxDef_fractional_le`
  (ExistsNsmulMem.lean 372-394), `muDef_le_muMaxDef` (335-352), `muMaxDef_le` (353-366),
  `HN.DualPolygon.twist_index` (DualPl.lean 689-729), `L2.GlobalTheoryTheory.Places.muMax_le` (PlacesP 171-238).
- STATEMENT-READ: `twist_span_smul`, `twist_le`, `twist_int`, `twist_finrank_int`, `covol_eq_relIndex_mul_covol`,
  `idealSmul_inv_cancel`, `idealSmul_cancel_inv`, `muDef_fractional`, `rkK_idealSmul`.
- Route difference: `[M : bM] = N(b)^rk`: Lean uses m = N(b) in b, b c = (m), `[M:mM] = m^{[K:Q] rk}` and the upper
  bounds `twist_le`; the paper uses Steinitz's structure theorem (Milnor, Algebraic K-theory, section 1).
- `Places.muMax_le` (a root of R04 and R06) is a point-level statement (division lattice N_u, ramified lattice,
  sg, ur, I_u): not printed, as these objects are defined in the last section of Part III; it is R04(c) combined
  with R06(a),(b). Editors: state it where N_u is defined.

## P3.S1.R05 (lemma) Index formula for slopes
- PROOF-READ: `Places.mu_index_sum` (PlacesP 61-103), `slopeLatticeData.muDef_index` (238-253), `index_finsupp`
  (616-628), `relIndex_ne_zero` (647-656), `BasicNotions.DV.lenLoc` (definition).
- STATEMENT-READ: `card_eq_prod_locLen`, `ht_index`, `muDef_eq_log`, `ht_pos`. `lenLoc w N M` is the length over the
  localisation of the localised module `M/(N cap M)`, equal to the paper's `len_w(M/N)`.

## P3.S1.R06 (lemma) Monotonicity of the maximal slope
- PROOF-READ: `slopeLatticeData.muMaxDef_mono` (367-371), `Places.le_prod_smul` (PlacesP 31-48),
  `Places.exists_prod_notMem` (20-29), `DV.LocLe` (definition), `MainNotions.Lnk.mem_of_locally` (LinkPk 23-36),
  `Places.muMax_le` (consumer, see R04).
- Route: (a) Lean via `muDef_le_muMaxDef`, which calls `slope_characterization` (R10c, later); the paper uses R16(e).
- Sketch vs Lean: "N subset p_w^k M locally" is Lean's `LocLe` (exists s not in p_w with s y in p_w^k M); (b) holds
  for any O-module, no finite generation (as in Lean). The census marks R06 SR; now PROOF-READ.

## P3.S1.R07 (lemma) Duality of extreme slopes
- PROOF-READ: `Formalism.BasicNotions.bridge_dual_mu_holds` (RankBoundMonotoneInDimension 993-1022).
- STATEMENT-READ: `Formalism.HN.DualPl` (QuotRealize.lean 72-83), `Formalism.HN.dualPl` (= `dual_polygon_identity`),
  `Formalism.HN.sizeMu`.
- NOT READ: bodies of `Formalism.HN.dual_polygon_identity`, `Formalism.HN.DualPolygon.key_lemma`,
  `Formalism.HN.duality_basic` (roots of the unit; they prove `DualPl`, i.e. the hypothesis below, and are the
  roots of P3.S1.R10l).
- LEDGER (remark "Ledger" after the lemma): the size duality (D_L) "largest size of L^vee = (least size of L)^{-1}"
  (fifth clause of `DualPl`) is an explicit hypothesis. Lean entry point: `Formalism.HN.dual_polygon_identity`
  (key step `Formalism.HN.DualPolygon.key_lemma`, DualPl.lean 863-997). It is discharged by P3.S1.R10l (later
  chunk). Order issue for the editors: in Lean R07 depends on R10l; the note's named hypothesis "P3.S1.R10" is the
  pre-split R10. The clauses "L^vee f.g., spans, non-zero" (clauses 1-2 of `DualPl`) are proved directly in the
  paper (sandwich between O-spans of dual bases), so only clause 5 remains.

## P3.S1.R17 (lemma) Local-global principle and gluing
- PROOF-READ: `DivisionValues.shift_eq_of_locP` (TwistedLatticeNaturality 622-646), `lattice_gluing`
  (SecondStepGluing 256-259), `GluingInclusion.glueLat_spec` (190-197), `GluingInclusion.glue_spec` (74-183),
  definitions `glueLat`, `LatticeGlue`, `HermitianLatticesTheory.localization₂`, `locS`; `L2.Indef.IndefData.RR`,
  `L2.Indef.IndefColsR.RR_spec` (332-343), `L2.DIV.RR_spec` (720-734).
- STATEMENT-READ: `denom`, `lg`, `sep`, `locBasic_locS_mono`, `locBasic_locS_idem`, `locBasic_le_locS`,
  `indexBasic_locS_top` (used as facts (L1)-(L3), each proved in the text).
- (c) is stated for an abstract family of lattices indexed by tuples; the row data `matLat (iota_t) (Lambda_t)` of
  `RR` are defined in later Parts. NO-DEPS confirmed (no numbered result used).

## P3.S1.R08 (lemma) Shift of a lattice by a divisor
- PROOF-READ: `DivisionValues.shift_existence` (TwistedLatticeNaturality 649-663); definitions `ShiftEx`, `IsShift`,
  `IsShiftAt`, `smulLat`, `shiftIdeal` (DivIntoDualShift.lean 15-71), `HermitianLatticesTheory.idealSmul`,
  `L2.DIV.shiftLat`, `L2.DIV.shiftZ`; `L2.DIV.Cons.shiftIdeal_shiftZ_sgRec_eq_Iu` (point-level identification of
  the shift ideal with I_u; not printed, objects later).
- STATEMENT-READ: `shift_shiftIdeal_ne_zero`, `shift_exists_val`, `localizationAt_fractionalIdeal_smul_eq_smul`,
  `shift_count_shiftIdeal`, `shift_idealSmul_lattice`, `ShiftAtIndep`.
- (i) is stated for every alpha with the right valuation (what `localizationAt_fractionalIdeal_smul_eq_smul` gives;
  also `ShiftAtIndep`). Census name `IsShift` resolved to `Formalism.DivisionValues.IsShift`.

## P3.S1.R08a (lemma) Local invariants of a glued lattice
- PROOF-READ: `DivisionValues.valuation_basic_properties` (ValBasic.lean 148-152), `DivisionValues.ValBasic`
  (ProdFormula.lean 41-48), `lattice_weight_sum_prime` (TwistedLatticeNaturality 283-314), `LwSumPrime`,
  `covolume_via_basis` (LcvBasis.lean 324-363 read; remainder STATEMENT-level), `idxLcv_of` (ImageLcv 194-222),
  `IdxLcv`, `LcvBasis`, `lemmaRb_of` (ReductionLemmaSecond 163-287), `Rb.place_ineq` (133-158), `Rb.Qd_place`,
  `Rb.Qd_place_re`, `Rb.metMat_posDef`, `Rb.Hmap_tw`, `Rb.tw`, `Rb.plc`, `reduction_lemma_second` (288-291).
- STATEMENT-READ: `ProdFormula`, `DetCS`, `IdxChange` (body of `index_change_formula` not read), `GramChange`,
  `FinsumConj`, `LemmaRb`; definitions `vw`, `lw`, `conjPl`, `idx`, `lidx`, `locLen`, `jw`, `jIdx`, `E.hdual`,
  `IsLocBasis`, `loc`, `hcompl`, `gramR`, `quotGram`, `IsQuotMetric`, `IsCMSub`, `IsConjAt`, `gram`
  (QuotientMetricDivisors/Statement.lean 16-91, StatementLat.lean 40-100).
- DISAGREEMENTS: (1) lean_roots lists `UpperTheory.Gal.productCup_of_system.ValBasic`, an unrelated Galois-side
  statement (false resolution); the intended root is `Formalism.DivisionValues.ValBasic`. (2) Root `idx` resolves
  in the index to an unrelated private theorem; intended `Formalism.DivisionValues.idx`. (3) Sketch:
  `j_w(H,A) = idx_w(A^#, A)`; Lean `jw H w A = lidx w A (dual A) = idx_w(A, A^#)`: followed Lean. (4) Sketch (c):
  `lcv(B) = lcv(A) + sum ell_w idx_w(A,B)`; Lean `IdxLcv` has the factor 2: followed Lean. (5) Sketch (d) is a loose
  description; the Lean root `LemmaRb` is specifically for the quotient metric of a K_0-rational positive hermitian
  H, with local bases at the semilocalisation at {w, w_bar} (`hcompl`); stated as in Lean. (6) `LwSumPrime` assumes
  K totally complex; (b) is stated for every number field (the proof does not use it).
- Results used not in deps (deps = []): P3.S1.R03 (in (b)), P3.S1.R05 (lengths, in (c)), P3.S1.R16(d) (in (c)),
  P3.S1.R17 (localisation notation and facts), P3.S1.R08 (notation v_w). All earlier in file order. The NO-DEPS
  claim of the note is therefore not confirmed: in Lean `covolume_via_basis` calls
  `Formalism.HN.height_gram_determinant` and `place_lattice_structure` (= R16).
- Route: `IdxChange` is proved in the paper by the elementary divisor theorem over the DVR O_(w); Lean body not read.

## P3.S1.R09 (lemma) Slope of a shifted lattice
- PROOF-READ: `DivisionValues.shift_slope_mu` (TwistedLatticeNaturality 145-183), `shift_index_formula` (90-98),
  `ShiftMu`, `ShiftIndex`.
- STATEMENT-READ: `mu_log_conductor` (`MuLcv`), `shift_idx_smulLat`, `StepBAux.lidx_congr`, `L2.DIV.DivClausesR`
  (clause 4 = the final "in particular" with floors).
- Lean's first clause of `ShiftMu` also covers D = 0 (finsum conventions); the paper states D >= 1. The old 8.3(ii)
  claim that muMax shifts likewise is not part of `ShiftMu` and is not stated.
- Results used not in deps: P3.S1.R02(a) (mu = -lcv/D). Earlier in file order.

## P3.S1.R10 (definition) Lattices with a module structure in a Euclidean space
- PROOF-READ (definitions): HarderNarasimhan/Statement.lean 12-45 and 113-117 (`zl`, `IsLat`, `deg`, `rk`, `slope`,
  `IsSat`, `muMax`, `muMin`, `hnStep`, `slopeList`, `hnPoly`, `dualZ`), LatticeSlopes/Statement.lean 11-38,
  CovolAntiSameRank.lean 9-11 (`satur`). Follows the statement pass P3S1_P3S4a.
- `slopeList` is 0-indexed in Lean (`j < rk(hnStep)`); the paper's 1-indexed `lambda_j = sup{theta : rk >= j}` is
  the same. Results used not in deps: P3.S1.R16(a) (in (iv)).

## P3.S1.R10a (theorem, Origin C) Sublattices, saturation and finiteness of sums
- PROOF-READ: `HN.saturation_basic_properties` (SatBasic.lean 36-110), `HN.real_saturation_property`
  (ExistsSmulMemOfFinrankEq.lean 29-89), `HN.finite_supremum_slopes` (FinSup.lean 14-65); statements `SatBasic`,
  `SatR`, `FinSup` (DegSupermodZ.lean 16-40); aliases `satBasic`, `satR`, `finSup`.
- STATEMENT-READ: `F.degQuot`, `F.saturProps`, `F.covolAntiSameRank`, `exists_smul_mem_of_finrank_eq`.
- Comparison with the cited theorem (W4): for R = Z these are the elementary facts on sublattices (A.3.2;
  Grayson 1984, section 1); for R-submodules the reduction is the injectivity of rho on L, written in the proof
  (route of `real_saturation_property` for (e)). RefCheck pending: theorem numbers in Grayson/Stuhler not verified.

## P3.S1.R10b (theorem, Origin C) Supermodularity of the degree
- PROOF-READ: `HN.degree_supermodular` (= `degSupermod_of degree_supermodular_integral`),
  `HN.degree_supermodular_integral` (DegSupermodZ.lean 153-200 of 153-283: route via the saturations
  `satur(A+B, A)`, `satur(B, A cap B)` and the index comparison); statements `DegSupermod`, `DegSupermodZ`.
- STATEMENT-READ: `degSupermod_of` (reduction from R-modules to Z), `rk_sup_add_rk_inf`,
  `deg_eq_deg_add_deg_quot`. The paper follows the same route (plus G5 for the contraction step).
- RefCheck pending (Stuhler 1976, Grayson 1984: theorem numbers not verified).

## P3.S1.R10c (theorem, Origin C) Characterisation of the extreme slopes
- PROOF-READ: `HN.ratioMax_of` (RatioMax.lean 25-113), `HN.maximal_slope_ratio`, `HN.muChar_of` (MuChar.lean 21-142
  read of 21-172), `HN.slope_characterization`; statements `RatioMax` (DegSupermodZ 42-49), `MuChar`
  (Statement.lean 54-62).
- STATEMENT-READ: `F.finiteSaturated` (via `ShortVector`), `F.slopesBdd`. The paper follows the Lean route
  (threshold f(L), finiteness of saturated sublattices of bounded covolume, saturation step).
- RefCheck pending.

## Ledger entries
1. P3.S1.R07: hypothesis (D_L) (size duality, fifth clause of `Formalism.HN.DualPl`) assumed; Lean entry point
   `Formalism.HN.dual_polygon_identity` / `Formalism.HN.DualPolygon.key_lemma`; to be discharged by P3.S1.R10l.

## Build
`python build_section.py .../P3_S1_a.tex --name P3_S1_a`: OK, 21 pages, 0 undefined control sequences,
6 undefined references (other sections: P3.S1.R10l, P3.S3.R01, A.3.2), 3 overfull boxes > 10pt (max 32pt).

Page count reported by the harness: 21.

## REVIEW RESPONSES (referee P3_S1_a, review file `paper/tex/reviews/P3_S1_a.review.md`)
Numbering as in section 2 of the review. All statements and proofs touched were re-checked against the Lean (`bridge_dual_mu_holds`, `DualPl`, `LcvBasis`, `IdxLcv`, `mu_index_sum`, `muDef_index`, `DegSupermod`/`degSupermod_of`, `RatioMax`, `MuChar`).
1. R07 ledger remark: FIXED. Clause number corrected (the sixth conjunct of the duality statement, `hd.2.2.2.2.2.1` in `bridge_dual_mu_holds`); Lean identifiers and the word "blueprint" removed from the running text; entry points moved to a `\Lean{}` line after the remark (`Formalism.HN.DualPl`, `dualPl`, `dual_polygon_identity`, `DualPolygon.key_lemma`); the remark now says that R10l proves (D_L) (and the conclusion itself) and that every use must cite R10l.
2. R07 order / consumer: NOT REPAIRABLE HERE (editors). Move R07 after R10l in results_part3.jsonl (real Lean dependency `bridge_dual_mu_holds -> dualPl`) and drop (D_L); `P3_S4_c.tex` l. 574 applies R07 without citing R10l for (D_L).
3. Reserved letters (W6): FIXED. Indices a, c -> \mathsf a, \mathsf c (R16(d) statement and proof, R07 proof, R08a(d) statement and proof, (G4)); omega_k -> omega_{\mathsf k}; real coefficients t_{ki}, t_{ka}, t, r_k -> lambda; imaginary unit i -> \sqrt{-1} (R16(f)); projection q -> \operatorname{pr} (R02(d)); f in V^* -> phi (R01(iv)); residue degree f_w -> \mathsf f_w (R03); auxiliary function f -> \varkappa_S (R10c); standard basis epsilon -> e^\circ (R02(b), R08a(d)); also \mathcal T (top set, C.2) -> \mathscr T in R10c and \mathcal S (scales, C.2) -> \mathscr S in R10a(f), R10b; E (host field, C.2) -> L_e in R08a(c); CRT idempotent written \mathbf 1_w.
4. R01(iii) mu^rho_max/min: FIXED ("for L != 0 with rho(L) discrete", with the remark that sub-realisations are then discrete by (G1)).
5. R02(b): FIXED (D >= 1 added).
6. Symbols before definition: FIXED. O_(w) and v_w now defined in the conventions of the section; R17 (L3) no longer defines O_(w) and uses gamma O = c p_w^{v_w(gamma)}; R08 and R08a refer to the conventions.
7. R05 proof: FIXED (CRT component Q_w identified with the localisation of Q at w in two sentences; Q_w = 0 when theta is not in p_w).
8. R08a(c): FIXED (cites the statement of R05: log[M:N] = [K:Q] sum ell_w len_w(M/N); the case D = 0 treated first).
9. R10a, R10c origin (W4): NOT CHANGED (editors). Origin marks kept as C as instructed; the R-submodule form is not the published Z-lattice form and the printed proofs are full proofs following Lean, so the accurate mark is F (or R). RefCheck (theorem numbers in Stuhler 1976, Grayson 1984) still pending.
10. R10b density: FIXED. The re-derivation of supermodularity was cut; the proof is now the classical Z-lattice statement (A.3.2; Stuhler 1976; Grayson 1984 section 1) plus the two-line reduction (rho additive, injective on L), which is also the Lean route (`degSupermod_of`). The evidence line "the paper follows the same route (plus G5)" of R10b is superseded: the printed proof is now a citation with reduction (compared with `DegSupermodZ`).
11. (G1)-(G5) unnumbered: NOT CHANGED (editors: number the paragraph or move it to Appendix A).
12. Totality conventions: no change needed.
13. Overfull boxes: FIXED (R16(e) slope formula, R08a(d) product formula and elementary-divisor identity, R10b inequality displayed).
- Build after repair: `python build_section.py .../P3_S1_a.tex --name P3_S1_a`: OK, 22 pages, 0 undefined control sequences, 0 multiply defined labels, 7 undefined references (other sections: P3.S1.R10l x3, A.3.2 x3, P3.S3.R01), 0 overfull boxes > 10pt (max 9pt). All 224 names of the Lean lines resolve in the index except the Mathlib name `Ideal.sum_ramification_inertia_eq_finrank`.

## AUDIT REPAIR (audit `paper/tex/reviews/audit_P3_a.md`, unit P3.S1.R07)

### P3.S1.R07 (lemma) Duality of extreme slopes
- Corrected statement (auditor) kept unchanged: it is unconditional, and (D_L) "largest size of L^vee (for
  (beta^*, X^vee)) = (least size of L)^{-1}" is part of the conclusion, as in Lean. The Lean confirms the auditor:
  `bridge_dual_mu` (DataArith.lean 110-113) has the hypotheses `A.Good`, `0 < A.rank` only, and
  `bridge_dual_mu_holds` obtains the size identity from `dualPl` (`hd.2.2.2.2.2.1`), not from a hypothesis.
- Lean declarations read:
  - PROOF-READ `Formalism.BasicNotions.bridge_dual_mu_holds` (RankBoundMonotoneInDimension.lean 993-1022): applies
    `dualPl` to `(b, X, L)` (clauses 1-2: dual f.g., spans; clause 6: `largestSize dual = (leastSize L)^{-1}`),
    proves the dual frame invertible (`det` of transpose) and `dualLat L != bot` (from clause 2 and
    `rank > 0`), applies `sizeMu` to `L` and to the dual, rewrites clause 6 with
    `largestSize = exp(c - muMin)` and `leastSize = exp(c - muMax)`, uses injectivity of `exp`, unfolds
    `muMinDual`, `muMax`, `muMinDef`, `muMaxDef` and concludes by `linarith`. The printed proof follows this
    route step by step.
  - STATEMENT-READ `Formalism.BasicNotions.bridge_dual_mu` (def, above), `Formalism.BasicNotions.HLat.Good`
    (frame invertible, `L.FG`, span = top), `Formalism.BasicNotions.HLat.muMinDual` (= `muMinDef` of the dual
    data), `Formalism.HN.muMinDef` (`2 muMin - log 2 + logDisc/[K:Q]`).
  - STATEMENT-READ `Formalism.HN.DualPl` (QuotRealize.lean 72-83; seven conjuncts, the sixth is (D_L)).
  - PROOF-READ `Formalism.HN.dualPl` (ShiftInvariance.lean 62: `:= dual_polygon_identity`) and
    `Formalism.HN.dual_polygon_identity` (DualPl.lean 1520-1597): the sixth conjunct is proved (case A != bot)
    from `size_maximal_slope` for A and for the dual and the second conjunct of `DualPolygon.mu_dual`
    (`muMin(dual) = (log 2 - log|d_K|/[K:Q]) - muMax(A)`); this is the route of the printed proof of P3.S1.R10l
    (Steps 5 and the final sentence), so P3.S1.R10l covers exactly the clause needed.
  - PROOF-READ `Formalism.HN.sizeMu` (ShiftInvariance.lean 50: `:= size_maximal_slope`); STATEMENT-READ
    `Formalism.HN.SizeMu` (StatementPl.lean 93-107): the clauses `leastSize = exp(c - muMax)`,
    `largestSize = exp(c - muMin)`, which are P3.S1.R16 (e) as cited.
  - PROOF-READ `Formalism.HN.DualPolygon.key_lemma` (DualPl.lean 863-997: rank and covolume of
    `dualLat A meet ann N` via the different, `duality_basic` for the quotient, index `N(D)^rk`) and
    `Formalism.HN.duality_basic` (Duality.lean 155-192: Z-lattice duality, rank, `deg(dual) = -deg`,
    bidual). STATEMENT-READ `Formalism.HN.DualPolygon.mu_dual` (DualPl.lean 1481-1511). These are roots of
    P3.S1.R10l, whose printed proof (P3_S1_b.tex) reduces them to P3.S1.R10l.L1, R10i, R10a, R10h, R16, R04;
    they are not reproduced in R07.
- What was added (P3_S1_a.tex, proof of R07 only): a paragraph "Assertion (D_L)" between the proof of the first
  sentence and the derivation of the identity. It checks the hypotheses of P3.S1.R10l for A = L (K totally
  complex; (V, beta, X) a framed space; L finitely generated with KL = V; dim V = D = rk L >= 1), identifies the
  dual and the realisation of V^* used there with L^vee of R01 (iv) and rho^vee of (V^*, beta^*, X^vee), and cites
  the clause size_max(A^vee) = size_min(A)^{-1} of \cref{res:P3.S1.R10l}, which is (D_L). The following
  paragraph ("The identity", unchanged computation) now uses (D_L) as proved. The Ledger remark
  `rem:P3S1a-ledgerR07` and the `\Lean` line that followed it (DualPl, dualPl, dual_polygon_identity,
  DualPolygon.key_lemma; all four are also in the lemma's own `\Lean` line) were deleted. The label
  `rem:P3S1a-ledgerR07` was referenced nowhere (grep over `paper/tex`). Nothing else in the file was changed.
- Non-circularity (checked): `res:P3.S1.R07` is cited only in the introduction of P3_S1_a.tex and in
  P3_S4_c.tex (l. 577); it is cited neither in the proof of P3.S1.R10l nor in any result that proof uses
  (P3.S1.R10l.L1, R10i, R10h in P3_S1_b.tex; R10a, R16, R04, R01 in P3_S1_a.tex; A.3.2). In Lean the
  dependency is one-way: `bridge_dual_mu_holds` calls `dualPl`, and `rhx.py users` finds no user of
  `bridge_dual_mu_holds` or `bridge_dual_mu` in the cone.
- ORDER (for the editors, required): R07 now uses the later result P3.S1.R10l, so in the final order **P3.S1.R07
  must be printed after P3.S1.R10l** (move the line of P3.S1.R07 in `blueprint/results_part3.jsonl` after
  P3.S1.R10l, currently line 25 against line 8, and add the dependency edge P3.S1.R07 -> P3.S1.R10l, a missing
  edge in the sense of W8; it is the real Lean edge `bridge_dual_mu_holds -> dualPl`). Until then the order
  check of W3 will flag the citation. Not done here: the blueprint and P3_S1_b.tex may not be edited by this
  repair.
- What remains: nothing in the proof. Ledger entry 1 of section "Ledger entries" above is superseded (discharged
  by the citation of P3.S1.R10l); only the order move above is open.
- Build after repair: `python build_section.py .../P3_S1_a.tex --name P3_S1_a`: OK, 22 pages, 0 undefined
  control sequences, 0 multiply defined labels, 7 undefined references (other sections: res:P3.S1.R10l x3,
  res:A.3.2 x3, res:P3.S3.R01), 0 overfull boxes > 10pt (max 9pt). Copies of both files before the repair:
  `paper/tex/build/scratch_P3_S1_a_auditrepair/`.


## REVIEW 2 (PASS 3)

Second proof-level referee pass on all 16 numbered results (`P3.S1.R01`, `P3.S1.R16`, `P3.S1.R02`, `P3.S1.R03`, `P3.S1.R04`, `P3.S1.R05`, `P3.S1.R06`, `P3.S1.R07`, `P3.S1.R17`, `P3.S1.R08`, `P3.S1.R08a`, `P3.S1.R09`, `P3.S1.R10`, `P3.S1.R10a`, `P3.S1.R10b`, `P3.S1.R10c`) and the unnumbered conventions and geometry-of-numbers facts (G1)--(G5). Verdict: 0 blockers, 0 majors, 9 minors (all 9 repaired in place; 0 statements changed or added; 0 Ledger remarks added). All 206 unique project declarations across the 16 `\Lean{...}` lines resolve in the archive (`Ideal.sum_ramification_inertia_eq_finrank` is a Mathlib theorem verified in `Formalism.MainNotions.J.sum_e_f`); `P3_S1_a.tex` contains 0 `\LeanRef{...}` pointers. Full report: `paper/tex/reviews/P3_S1_a.review2.md`.

### Lean declarations read in Pass 3

- **P3.S1.R01** — STATEMENT-READ (definitions read in full): `Formalism.BasicNotions.HLat`, `.Good`, `.rank`, `.mu`, `.muMax`, `.muMin`, `.lcv`, `.dualL`, `.dualB`, `.dualX`, `.muDual`, `.muMinDual`, `.lw`, `.eWL`, `.dU`, `.Rsum`, `.sFrame`, `.uFrame`, `.SizeData₂.sz`; `Formalism.HN.nPl`, `logDisc`, `rkK`, `ht`, `size`, `htQ`, `sizeQ`, `leastSize`, `largestSize`, `gramPl`, `opNormAt`, `htMap`, `muDef`, `muMaxDef`, `muMinDef`, `dualLat`, `dualFrame`; `Formalism.HermitianLatticesTheory.fcoord`, `cnorm`, `normAt`, `majAt`, `realizeRaw`, `realize`; `Formalism.F.covol`, `rk`, `deg`, `slope`, `slopes`, `muMax`, `IsSaturated`, `quot`.
- **P3.S1.R16** — PROOF-READ: `Formalism.HN.place_lattice_structure`, `Formalism.HN.PlaceDecomposition.finrank_span_complex`, `Formalism.HN.PlaceOperatorNorms.fcoord_map`, `Formalism.HN.htGram_of`, `Formalism.HN.sizeMu_of`, `Formalism.HN.twist_of`, `Formalism.HN.rescaleCovol_of`, `Formalism.HN.rescale_covolume_formula`, `Formalism.HN.place_decomposition`. STATEMENT-READ: `Formalism.HN.PlLat`, `HtGram`, `SizeMu`, `Twist`, `RescaleCovol`.
- **P3.S1.R02** — PROOF-READ: `Formalism.BasicNotions.bridge_hn_mu_holds`, `Formalism.ExtensionFiltration.log_covolume_slope_mu`, `Formalism.LFunctionChainParameters.MatrixLatticeEstimates.slope_le_max_slope`, `Formalism.BranchingDeterminantCap.power_slope_mu`. STATEMENT-READ: `Formalism.BranchingDeterminantCap.PowMu`.
- **P3.S1.R03** — PROOF-READ: `Formalism.MainNotions.J.sum_e_f`, `sum_lw_e`, `sum_lwP_le`, `sum_lwP_le_primes`, `Formalism.BasicNotions.factEtaMean`.
- **P3.S1.R04** — PROOF-READ: `Formalism.MainNotions.J.mu_smul_ideal`, `mu_frac`, `Formalism.HN.DualPolygon.twist_index`, `Formalism.LFunctionChainParameters.slopeLatticeData.muMaxDef_fractional_le`, `Formalism.L2.GlobalTheoryTheory.Places.muMax_le`.
- **P3.S1.R05** — PROOF-READ: `Formalism.L2.GlobalTheoryTheory.Places.mu_index_sum`, `Formalism.LFunctionChainParameters.slopeLatticeData.muDef_index`, `index_finsupp`, `relIndex_ne_zero`. STATEMENT-READ: `Formalism.BasicNotions.DV.lenLoc`.
- **P3.S1.R06** — PROOF-READ: `Formalism.LFunctionChainParameters.slopeLatticeData.muMaxDef_mono`, `Formalism.L2.GlobalTheoryTheory.Places.le_prod_smul`, `exists_prod_notMem`, `Formalism.MainNotions.Lnk.mem_of_locally`. STATEMENT-READ: `Formalism.BasicNotions.DV.LocLe`.
- **P3.S1.R07** — PROOF-READ: `Formalism.BasicNotions.bridge_dual_mu_holds`. STATEMENT-READ: `Formalism.BasicNotions.bridge_dual_mu`, `Formalism.HN.DualPl`. Non-circularity verified directly against `P3_S1_b.tex` (`res:P3.S1.R10l`, `res:P3.S1.R10l.L1`).
- **P3.S1.R17** — PROOF-READ: `Formalism.DivisionValues.shift_eq_of_locP`, `lattice_gluing`, `GluingInclusion.glueLat_spec`, `GluingInclusion.glue_spec`, `Formalism.L2.Indef.IndefColsR.RR_spec`, `Formalism.L2.DIV.RR_spec`. STATEMENT-READ: `Formalism.DivisionValues.LatticeGlue`, `glueLat`, `Formalism.HermitianLatticesTheory.localization₂`.
- **P3.S1.R08** — PROOF-READ: `Formalism.DivisionValues.shift_existence`. STATEMENT-READ: `Formalism.DivisionValues.IsShiftAt`, `IsShift`, `smulLat`, `shiftIdeal`, `ShiftEx`, `Formalism.L2.DIV.shiftLat`, `shiftZ`.
- **P3.S1.R08a** — PROOF-READ: `Formalism.DivisionValues.valuation_basic_properties`, `lattice_weight_sum_prime`, `covolume_via_basis`, `idxLcv_of`, `lemmaRb_of`, `reduction_lemma_second`, `Rb.place_ineq`, `index_change_formula`, `prod_formula'`, `determinant_cauchy_schwarz`. STATEMENT-READ: `Formalism.DivisionValues.ValBasic`, `LwSumPrime`, `LcvBasis`, `IdxLcv`, `LemmaRb`, `ProdFormula`, `DetCS`, `GramChange`, `FinsumConj`, `conjPl`, `vw`, `lw`, `lcv`, `gram`, `hform`, `IsCMSub`, `IsConjAt`, `IsQuotMetric`, `quotGram`, `gramR`, `IsLocBasis`, `matLat`, `idx`, `jw`, `Formalism.HermitianLatticesTheory.locS`, `hcompl`, `loc`, `locLen`, `lidx`, `jIdx`, `dual`, `Formalism.E.hdual`.
- **P3.S1.R09** — PROOF-READ: `Formalism.DivisionValues.shift_index_formula`, `shift_slope_mu`, `mu_log_conductor`. STATEMENT-READ: `Formalism.DivisionValues.ShiftIndex`, `ShiftMu`, `MuLcv`, `Formalism.L2.DIV.DivClausesR`.
- **P3.S1.R10** — STATEMENT-READ (definitions read in full): `Formalism.HN.zl`, `IsLat`, `deg`, `rk`, `slope`, `IsSat`, `muMax`, `muMin`, `hnStep`, `slopeList`, `hnPoly`, `dualZ`; `Formalism.F.satur`.
- **P3.S1.R10a** — PROOF-READ: `Formalism.HN.saturation_basic_properties`, `real_saturation_property`, `finite_supremum_slopes`. STATEMENT-READ: `Formalism.HN.SatBasic`, `SatR`, `FinSup`.
- **P3.S1.R10b** — PROOF-READ: `Formalism.HN.degree_supermodular`, `degSupermod_of`, `degree_supermodular_integral`. STATEMENT-READ: `Formalism.HN.DegSupermod`, `DegSupermodZ`.
- **P3.S1.R10c** — PROOF-READ: `Formalism.HN.ratioMax_of`, `muChar_of`. STATEMENT-READ: `Formalism.HN.RatioMax`, `MuChar`.

### Repairs made in Pass 3 (`P3_S1_a.tex`)

1. Intro (line 6): fixed mis-pointed cross-reference `\cref{res:P3.S3.R01}` (the definition "Skeleton record and constants") to `\cref{res:P3.S3.R11}` ("Skeleton inequality at each class").
2. `res:P3.S1.R16`~(f) proof: replaced ambiguous "Applying the last statement" (which followed the $2\bar c$ sentence) by "Applying the identity for $\mumin^{\rho'}$".
3. `res:P3.S1.R03` proof: clarified $F_p$ as the set of $w\in F$ of residue characteristic $p$ (empty unless $p$ is prime, in which case these are the $w\in F$ above $p$).
4. `res:P3.S1.R05` proof: explicitly noted that localisation identifies the localisations of the torsion-free modules $M,N\subseteq V$ with $M_{(w)},N_{(w)}$, giving $M_{(w)}/N_{(w)}\cong Q_w$ for $w\mid\vartheta$ and $0$ otherwise.
5. `res:P3.S1.R08`~(i) proof: removed citation to a proof (`fact (L1) in the proof of \cref{res:P3.S1.R17}`), replacing it directly with `since $\cO\setminus\fp_w$ is multiplicative`.
6. `res:P3.S1.R08a`~(a) proof: replaced reserved dummy index $u$ by $w_1$ in the prime ideal factorisation.
7. `res:P3.S1.R08a`~(d) proof: explicitly stated clearing denominators by a power of a uniformiser $\pi$ of $\cO_{(w)}$ before applying Smith normal form over $\cO_{(w)}$ (`\cref{res:A.3.4}~(a)`), giving $c_1,\dots,c_D\in\Z$.
8. `res:P3.S1.R10a`~(e) proof: replaced reserved letter $r\in\mathcal R$ by $\alpha\in\mathcal R$.
9. `res:P3.S1.R10c`~(a) proof: removed citation to a proof (`proof of \cref{res:P3.S1.R10a}`), replacing it directly with `as $\rho$ is injective on $L$`.

### Build after Pass 3

`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P3_S1_a.tex" --name P3_S1_a_rev2`:
OK, 22 pages, 0 undefined control sequences, 0 multiply defined labels, 0 `"Missing character"` lines, 0 overfull boxes > 10pt (max 9pt), 8 undefined references (all verified external targets: `res:P3.S3.R11`, `res:P3.S1.R10l` x3, `res:A.3.4`, `res:A.3.2` x3).
