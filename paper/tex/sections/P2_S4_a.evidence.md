# Evidence for P2_S4_a (Part II, section 4, chunk 1 of 2: units P2.S4.R01 to P2.S4.R09 in file order)

Output: `E:/Riemann Hypothesis/paper/tex/sections/P2_S4_a.tex`. Units written, in file order:
P2.S4.R01, R01a, R01b, R01c, R01d, R02, R03, R05, R05a, R05b, then four numbered lemmas
`res:P2.S4.R09.L1` to `res:P2.S4.R09.L4` (internal lemmas of R09), then P2.S4.R09.

Sources consulted: blueprint STYLE RULES, CONVENTIONS, STRATEGY (S.1 to S.6); `trace2/P2S3_P2S4.md` (sections 1, 2, 3, 5);
`trace2/parameters.md` (sections 2.1, 8, 9); census `audit_C3.md` entries C3-R39 to C3-R45; the unit lines and the
sketches of all dependencies (P1.S5.R09, P2.S1.R01, P2.S1.R06, P2.S2.R17, P2.S2.R23, A.2.11, A.2.12).

Labels: PR = PROOF-READ (Lean proof body read, the text follows it); SR = STATEMENT-READ; INF = inferred.

No unit of this chunk is tagged Ready C or D, so no STATEMENT PASS was required; R01 and R03 are Ready B and were
checked against the Lean statement directly. No ledger entry: every proof is complete.

## Root check (W7)
The first Lean root of each unit is the statement of the unit: R01 `UpperTheory.T3.exists_pair_disjoint` (= part (c);
(a) is `BBCount`, (b) is `ChoiceCount`); R01a `Formalism.BasicNotions.Scale`; R01b `Formalism.BasicNotions.Ranks`
(+ `GlobalTheory.EX.RankVal`); R01c `GlobalTheory.EX.rank_basic_bounds`; R01d `Formalism.BasicNotions.primeClass`;
R02 `UpperTheory.T3.levelData` (= (a)); R03 `Formalism.FrobeniusOrbits.hostThickExists`; R05
`UpperTheory.BernoulliSumsFrobeniusOrbits.thickFrame2` (= (a)); R05a `Formalism.MainNotions.G.IsGoodOrbit`; R05b
`UpperTheory.BernoulliSumsFrobeniusOrbits.select`; R09 `UpperTheory.BernoulliSumsFrobeniusOrbits.topsGroup`. Confirmed.

## P2.S4.R01 (lemma, F) Exceptional sets and a disjoint pair
- PR: `UpperTheory.T3.exists_pair_disjoint`, `UpperTheory.T3.excluded_lt` (typePrimesN.lean 9-50);
  `GlobalTheory.exceptional_set_count`, `GlobalTheory.exceptional_primes_finite_card_le` (ExceptionalPrimesFiniteCardLe.lean);
  `GlobalTheory.choice_count`, `choiceCount_of`, `card_mem_BB_fixed_le`, `card_exc_fixed_le`, `card_class_in_dyadic_le`,
  `div_le_rpow_three_quarters` (DivLeRpowThreeQuarters.lean, whole file); `GlobalTheory.rootsOfUnityCount`,
  `card_pow_eq_one_le_index_mul`, `card_pow_eq_one_two_pow_le`, `card_pow_eq_one_le_units` (CardPowEqOneLeOfIsCyclicUnits.lean).
- SR (definitions): `Formalism.CyclotomicNorms.Exc`, `BB`, `BBCount`, `ChoiceCount`, `RootsOfUnityCount`.
- The census said "where BBCount/ChoiceCount are proved was not checked": they are proved by the declarations above (located and read).
- Notation change (C.1: r, k are fixed letters): the length is written L and the exponent s (sketch: r and k). In R02 the lemma is applied with L = r.
- (b) is stated for any finite set S of integers in [Y,2Y], as in Lean (`ChoiceCount`). In (b3) the element ℓ of BB(L,g_1) may be the
  composite g_1 itself; the count is stated for every integer ℓ ≥ 1, as the Lean count does.
- Standard fact quoted: (Z/ℓ^w)^× has a cyclic subgroup of index ≤ 2 (Ireland–Rosen Ch. 4); Lean proves it from Mathlib
  (`ZMod.isCyclic_units_of_prime_pow`, `ZMod.orderOf_five`).
- Results used not in deps: none.

## P2.S4.R01a (definition, F) Scale and derived sizes
- PR (definitions): `Formalism/LocalRingCardinality/DataParams₂.lean` lines 9-47 (`Scale`, `ez`, `L`, `b`, `a`, `X'`, `b'`, `w''`, `X''`, `A`, `p0`, `delta1`).
- Notation: X' printed as X_flat (macro `\Xfl`, C.2); w''(n), X''(n) printed as w_flat(n), X_flatflat(n) (proposal of
  trace2/parameters.md section 9; the macros `\wfl`, `\Xff` are not in macros.tex, so plain LaTeX was used); eps_z, b' as in parameters.md.
  The argument n of w'' and X'' is restricted to n ≥ 1 (Lean: natural n; at n = 0 Lean's value is the junk 0); in the archive it is used with n = |A| (587 occurrences of `w'' D.R.n`).
- The constant `Scale.A = 26` is printed as the exponent 26 of p_0(k).

## P2.S4.R01b (definition, F) Ranks and explicit ranks
- PR (definitions): `Formalism/LocalRingCardinality/Params.lean` 1-48 (`Ranks` and `Ranks.n,f,r,nV,N,rS`), `Formalism.HC.Frame`;
  `GlobalTheory.EX.TOv`, `nWv`, `RankVal` (PairRowIffQdRows.lean 17-33).
- Field `rank_add_five_le : k + m - 1 + 5 ≤ t` (natural subtraction, harmless since m ≥ 2) is printed as k+m+4 ≤ t. The derived
  fact printed as k < r ≤ 2k (strict on the left, immediate from m ≥ 2); the sketch had k ≤ r ≤ 2k. No disagreement with Lean.
- Results used: P2.S1.R01 (frames), P2.S4.R01a. Dep P1.S5.R09 is not needed in the text.

## P2.S4.R01c (lemma, F) Basic bounds for explicit ranks
- PR: `GlobalTheory.EX.rank_basic_bounds` (ExplicitRanksBasicBoundsLargeScale.lean 22-162, line by line), `rank_const_absorb`,
  `rank_mul_le`, `GlobalTheory.EX.RankVal.n_le`; `UpperTheory.Top.eventually_rank_le_rpow_of_lt_one_div_fiftytwo` (EventuallyRankLeRpowOfLtOneDivFiftytwo.lean 5-127).
- Route difference (cosmetic): the text uses n ≤ 2x^{2+8ε} directly where Lean goes through `RankVal.n_le` (n ≤ 2x^{2+8ε+ε/100});
  all intermediate exponents (2.156, 4.694, 0.02, 0.501, 0.498, 22.7, 22.9, 378, 400.9, 401.6; in (b) 216, 470, 49, 1797, 2267, 37700, 39967) are those of Lean.
- Thresholds 1000^1000 and 2^100 are absolute (as recorded in the unit note; the Lean statements are "for every eps there is x0").
- Results used not in deps: none.

## P2.S4.R01d (definition, F) Classes of primes and Frobenius components
- PR (definitions): `Formalism.BasicNotions.PrimeClass`, `primeClass` (DataHost.lean 24-38), `Host.cls`, `Formalism.HC.HostRaw.psAt`,
  `HostRaw.small`, `HostRaw.condN`, `Formalism.HC.HostRaw` (structure, fields `tower_dvd`, `sqd`, `gal_sqd`, `art`), `GlobalTheory.EX.hPH`,
  `Formalism.HC.Frame.GG`, `Frame.iotaInv`.
- Notation (revised after review): the coordinates of P2.S1 are used: γ = (g_1(γ), g_2(γ), t(γ)), g_i(σ), t(σ) for the coordinates of gal(σ),
  and y for the square root of −d of the raw host (RH4 = Lean `sqd`, `gal_sqd`). The first sign is `(art u).1.1`; the second sign is the d-sign (`gal_sqd`).
  Paper-wide clash left to the editors: P2.S1's coordinate letters g_1 (vs the level prime g_1 of C.2) and t (vs the rank t of C.1); this chunk now
  follows P2.S1 (W6: symbols defined earlier in the paper); no unit of this chunk uses g_1 in both meanings.
- `hPH` uses `Classical.epsilon` over all pairs (prime P over p, arithmetic Frobenius σ at P); the text fixes one choice. For unramified p all choices give the same element (stated with the reason). Existence of a Frobenius element is cited (Neukirch I.9.4).
- Results used not in deps: P2.S1.R06 (iii), only for the remark identifying φ_p with t(art(p)) when p ∤ N_H (not used in a proof of this chunk).
  P2.S1.R06 holds for every raw host: in the paper P2.S1 fixes an arbitrary raw host; in Lean `Formalism.HC.HostRaw.der : HostDer H` for every `H : HostRaw φ` (statement read), and `Der.frob` is stated for that H.

## P2.S4.R02 (proposition, F) Level primes
- PR: `UpperTheory.T3.levelData` and `mod_small` (levelData.lean, whole file); `UpperTheory.T3.typePrimesN`, `poly_le_exp`
  (typePrimesN.lean 50-132); `UpperTheory.T3.normPrimesN` with its helpers `core_sqrt`, `eventually_exp_decay_le`, `ev_log_sq`
  (normPrimesN.lean, whole file; `core_sqrt` was not read by the statement pass, now read); `UpperTheory.T3.exists_three_primes_one_mod_le_rpow`
  (whole proof); `GlobalTheory.Mem.An.normOne_modEq_one_and_of_dvd`; `GlobalTheory.Mem.An.normOne_iff_of_sqrt`, `half_int_coords`
  (NormOneIffOfSqrt.lean 1-127), `normOne_iff_host`; `GlobalTheory.HostSplit.split_of_one_mod`.
- SR: `UpperTheory.T3.ModAt`, `ShortNorm`, `SmallOne`, `GlobalTheory.Mem.An.NormOne`, `normPrimes` (definitions);
  `GlobalTheory.HostSplit.ncard_placesOver`, `ncard_primesOver_of_stabilizer`, `Formalism.FrobeniusOrbits.Decomp.stab_eq_inertia_mul`
  (statements); `GlobalTheory.RatCoordsAdjoin.exists_rat_add_mul_of_mem_adjoin` (not read; see route difference).
- Lean packaging: `levelData` takes `ShortNorm` (= P2.S2.R23) and `SmallOne` (= P2.S2.R17) as hypotheses; the paper states it
  unconditionally with these two dependencies (as the unit note says). The absolute constant (1+(2A+(2A+2)A))A of
  `exists_three_primes_one_mod_le_rpow` is printed C_Lin, the name of P2.S2.R17 (ii) as printed (renamed from C_8 after review, C.1.1).
  PR (`hostOfFieldOf.lean` 160-201): the host-supply constant C8 is `max C0 C1` with C1 the constant of `levelData`; the text says only
  that the supply constant C_8 (C.4 level 6) is not absolute and is chosen ≥ C_Lin in P2.S5.R07 (a forward pointer in a parenthesis, not used in a proof).
- Threshold x_0(ε) made explicit as (T1)-(T4) with x_0 ≥ 1000^1000: (T1),(T2) are the thresholds of `normPrimesN`
  (u ≥ 10^4, 50A, 13/c^2, 40e^{-u/20} ≤ c', log^2 x ≤ x^{ε/5}), (T3) that of `poly_le_exp`, (T4) that of `mod_small`; 1000^1000 that of `rank_basic_bounds`.
- Statement vs sketch: identical to the sketch (N any multiple of d, as in Lean `ModAt`; g_i prime, as in Lean). Lean does not state
  q_0 ∉ {g_0,g_1}; the proof remarks it but it is not part of the statement.
- Route difference in (b2): the text cites the standard description of the ring of integers of Q(√−d), d ≡ 3 (4) prime (Marcus, Ch. 2),
  where Lean derives the needed half-integrality directly (`half_int_coords`); equivalent. Host instance: Lean's `normOne_iff_host` is stated for
  a `Host R` and gets conj(s) = −s from the CM embedding φ₀; the text states it for a raw host and any automorphism of second sign −1, using the
  raw-host axiom `gal_sqd` (trace2 report item 7 asks for raw-host level statements).
- (b2) now uses y (the raw host's square root of −d, RH4) instead of s; the local integer of the converse is z. The raw-host instance cites (RH4) directly.
- (b3): Lean `split_of_one_mod` is stated for a `Host R`; the proof (re-read, lines 73-111) uses only `H.der.frob` (= P2.S1.R06 (iii) as printed:
  I(P) = 1 and the Frobenius at P is the σ with gal(σ) = art(p)), `tower_dvd`, the class definition; the text states it for every raw host
  (P2.S1.R06 holds for every raw host, see R01d). Standard facts quoted: decomposition group of an unramified prime is generated
  by Frobenius, number of primes = degree / |decomposition group| (Neukirch I §9); quadratic reciprocity.
- Results used not in deps: none (all of P1.S5.R09, P2.S1.R06, P2.S2.R17, P2.S2.R23, P2.S4.R01, R01a, R01b, R01c, R01d are in deps).

## P2.S4.R03 (theorem, R) Behrend-type sets without small relations
- PR: `Formalism.FrobeniusOrbits.hostThickExists` (ThickExists.lean 181-335, the parameter choice S = ⌊σ/λ⌋, α = (μ−λ−3)/S,
  c = ⌊e^α/(4L)⌋ verified), `ThickExists.sphere_rel`, `noRel_image`, `card_image`, `map_lt`, `cast_map`, `coeff_zero` (lines 1-175).
- SR: `Formalism.FrobeniusOrbits.NoRel`, `HostThickExists` (definitions); `Bl.general_b_fact_second_last.goal1` (digit uniqueness; statement read,
  the text gives the standard two-line proof). Mathlib `Behrend.exists_large_sphere`, `Behrend.sphere`, `Behrend.map`: not in the archive;
  their form ((d^S)/(S d^2) ≤ |sphere|) is INFERRED from the Lean usage (final calc, lines 320-334) and from memory of Mathlib; the text does not depend on it,
  since it proves the sphere count by pigeonhole in one line.
- Origin R kept as tagged (A.2.11, mode reduce, RefCheck pending): the printed reduction (Steps 1-3) coincides with the formal route; the cited input
  is Behrend's sphere count only.
- Statement vs Lean: Lean covers all n ≥ 0; the text states n ≥ 1 and notes n = 0 after the proof. The letters h, h' replace the census i, j (j is a fixed letter).
  New term "free of L-relations" for Lean `NoRel T L` (proposal to the editors; also used in R05 and later units).
- Results used: A.2.11 (in deps).

## P2.S4.R05 (corollary, F) The thick set of a host
- PR: `UpperTheory.BernoulliSumsFrobeniusOrbits.thickFrame2` (ThickFrame2Large.lean 29-199, whole proof), `thickFrame2_large`, `thickFrame2_card`;
  `hof_thick`, `hof_Lwv_le` (hostOfFieldOf.lean 58-96).
- SR: `GlobalTheory.EX.Lwv` (definition), `Formalism.HC.Frame.n0_pos`, `o_pos`, `exponent_eq_index_mul_cyclic_order`, `cyclic_order_le_exponent` (used facts |A| = o n_0, n_0 ≤ |A|).
- C_T = 2·32 = 64 confirmed. (a) = `thickFrame2`; (b) = `hof_Lwv_le` + `hof_thick` (with max(C_o,2) and C_L = 4084 + 60/ε, x_0' = max(x_0, e)).
- Lean takes C_o, C_L arbitrary reals; the text assumes C_o ≥ 1, C_L > 0 with the reason that otherwise the statement is vacuous. The threshold is written through (Y1), (Y2), equivalent to Lean's `thickFrame2_large` with A' = (log(4C_o) + (ε/6)log C_o + κ log C_L)/κ, B' = t(log(2C_o) + log 2/C^2)/2.
- Results used not in deps (deps: P1.S5.R09, P2.S4.R03): P2.S1.R01 (frames: A_0 = Z a_0, n_0, o), P2.S4.R01a (scale, in (b)), P2.S4.R01b (explicit ranks, in (b)). All earlier in the order.

## P2.S4.R05a (definition, F) Good patterns on a cyclic orbit; base points
- PR (definitions): `Formalism.MainNotions.G.IsGoodOrbit`, `goodU`, `goodEll`, `orbitSmallMultiplicity`, `goodG'`, `orbitWindowCount`
  (UnramifiedQuadraticSetting.lean 239-253); `Formalism.G0.GoodOrbitIntervalTileCondition`, `CondTiles`, `CondIntervals`, `Marked`, `cell`
  (GoodOrbitIntervalTileCondition.lean 10-26); `CondA`, `window` (StatementB.lean 9-14); `Formalism.L2.GlobalTheoryTheory.Arith.bsH` (IsResidueClassZero.lean 267-269);
  `hE`, `KE`, `rE`, `dE` (MarkedLow.lean 23-30).
- Dictionary (Lean → text): (n, T, L₂, K, r, u, M₀, G', N₁) → (N, T, L, ϰ, ϱ, c_*, M_*, G_*, N_*); goodEll → l_*. The cycle length is N, not n
  (n = |A| is a fixed letter); this agrees with the parallel unit P2.S5.R03a (overlap noted in trace2, item 12: only one of the two is to be printed).
- `orbitSmallMultiplicity` = ⌈(h+3) log x / 10^{−(6r+1)}⌉ printed as ⌈(ϑ+3)10^{6ϱ+1} log x⌉ (same number).
- `bsH` uses "∃ i ∈ N with ofNat v + i h = t"; the text writes α_v ∈ t + Zφ and notes Z = N on a finite group (equivalent). The base-point-independence
  remark on (GA), (GI) is justified in one sentence (rotation), as asked by the unit note.
- Enumeration (revised after review): P2.S1.R01 defines A abstractly; the text now fixes, once and for all, an enumeration of the group of each
  frame (needed for the canonical map of P2.S4.R08). Lean: the carrier of `Formalism.HC.Frame` is `Idx ord` and `bsH` uses `Frame.ofNat`
  (u ↦ index u mod ord), so the formal enumeration is the index order (definitions read). Editors may move the enumeration into P2.S1.R01.
- Results used: none (mentions the scale δ_1 of P2.S4.R01a; not in deps, earlier).

## P2.S4.R05b (lemma, F) Second-moment random selection
- PR: `UpperTheory.BernoulliSumsFrobeniusOrbits.select`, `sel_moment`, `sel_moment'`, `sel_exists`, `sel_ncard` (select.lean, whole file);
  `pw`, `ind` (MarkedLow.lean).
- Totality: Lean's proof treats m_0 = β δ |V| Σω = 0 through the convention B/(4·0) = 0; the text treats m_0 = 0 as a separate case (B = 0 on sets of positive probability).
- The variance identity (Lean `sel_moment`, proved by induction on V) is quoted as the variance formula for sums of independent Bernoulli variables.
- A.2.12 (deps) is an attribution entry in mode prove; nothing is cited.

## P2.S4.R09 and its lemmas L1 to L4 (proposition, F) Random choice of the top set
The unit note listed eight internal lemmas as STATEMENT-READ only. All were read in full for this chunk and regrouped as four numbered lemmas
placed before the unit (new labels, to be numbered by the editors; the order check is unaffected since they are used only by R09):
- `res:P2.S4.R09.L1` Tail bounds = `tail_le` (PR), `bernoulliExpectation_le_of_monotone` (PR), `GlobalTheory.RandomTops.tail_le_choose`,
  `tail_le_binUpper`, `tail_eq` (PR), `Formalism.G0.binUpper` (definition), and the binomial-tail bound `ot_binUpper_le` (PR, orbitTerms.lean 7-81).
  Route difference: binomial domination is proved by the standard coupling (uniform variables) instead of Lean's induction comparing E_π f with E_δ f for monotone f; equivalent.
- `res:P2.S4.R09.L2` Marked tiles = `marked_ge` with `one_sub_pow_le_bernoulliExpectation_empty`, `le_bernoulliExpectation_singleton_even` (PR, MarkedGe.lean whole file)
  and `markedLow_bounds` (PR, MarkedLowBounds.lean whole file); `markedLow` printed as ϖ(δ,ϱ) with u = c_*. SR: `GlobalTheory.RandomTops.prod_alternate`, `cell_card`, `cell_subset`, `ico_disjoint`.
- `res:P2.S4.R09.L3` Bad patterns are rare = `orbit_terms` with `ot_exists_log_le_rpow` (PR, orbitTerms.lean whole file), `not_good_le` with `ngl_windows_le`
  (PR, NotGoodLe.lean whole file), `tiles_le` (PR, TilesLe.lean whole file). Constants as in Lean: P = 10^{6ϱ+1}, A = |C_o|+1, B = max(L_b,1)^ϰ,
  C_1 = (ϑ+3)P+2, C_b = A(B+2), x_1 ≥ max(1, 100^{8/ε}) with 2(6ϱ+1)C_1(log x+1) ≤ x^{ε/8}. SR: `GlobalTheory.RandomTops.marked_congr`, `tile_disjoint`, `tile`.
  Note: as in Lean, (GI) is bounded through the weaker threshold N_* − 1.
- `res:P2.S4.R09.L4` Shares from coset counts = `shares_of_counts` (PR, SharesOfCounts.lean whole file). Route difference: the text sums over the o cosets,
  Lean sums over all γ ∈ A (each coset counted n_0 times); equivalent.
- R09 itself: `topsGroup` (PR, topsGroup.lean whole file, with `tg_num`, `tg_class_sum`), `topsFrame` (PR), `orbit_sum` with `fibre_sum`, `marginal`,
  `fin_sum_eq`, `bernoulliExpectation_mem_and` (PR, orbitSum.lean whole file), `expectation_spec` (SR; the seven rules are standard properties of
  expectation and independence, quoted without proof), `Formalism.HC.Frame.Shares`, `Frame.lam` (definitions, PR).
- Statement = `topsGroup` verbatim (with the frame sentence = `topsFrame`); x_0 = max(x_1, x_2, 1) with x^ε ≥ 64 C_o^4 for x ≥ x_2; C_b that of L3 (= `orbit_terms`).
  Clause (iii) is phrased through Bad_p(𝒯) to keep the display within the margin; same content.
- The closing paragraph on the ratio 4:3 (a comment, not used in a proof). The link is STATEMENT-READ: `topsFrame` concludes
  `φ.Shares TT (x ^ (-1 + eps))` with `Formalism.HC.Frame.Shares`/`Frame.lam` (λ = 4 or 3 over 3o+1); this is verbatim the field `shares` of
  `Formalism.HC.EAtH` (ExplicitFormulaErrorOfHostConditions.lean 144-148), the first root of P1.S5.R13 = the host conditions (H), a hypothesis of
  Theorem B (P1.S5.R15); and `UpperTheory.Comparison₂.tops_sum` (P1.S5.R05) takes `φ.Shares TT δ` as its hypothesis. The remark now cites
  P1.S5.R13, P1.S5.R15 and P1.S5.R05 (all earlier in the order).
- Results used not in deps: none (P2.S1.R01, P2.S4.R05a, P2.S4.R05b and the new L1-L4).

## Other notes for the editors
- Forward references appear only in the opening paragraph (P2.S4.R08, P2.S5.R07, P2.S5.R09) and in no proof.
- New terms/notation proposed: "free of L-relations" (R03), Bt(G,δ,c) (binomial tail, R09 lemmas), ϖ(δ,ϱ) (= Lean `markedLow`), w_flat, X_flatflat (R01a, from parameters.md; macros `\wfl`, `\Xff` to be added by the editors), C_Lin (R02, already printed in P2.S2.R17 (ii)).
- Build (after the review repair): `python build_section.py .../P2_S4_a.tex --name P2_S4_a` → OK, 19 pages, 0 undefined control sequences, 0 multiply defined labels,
  0 overfull boxes > 10pt; 25 undefined references, all to results of other sections (A.2.11, P1.S5.R05, P1.S5.R09, P1.S5.R13, P1.S5.R15, P2.S1.R01, P2.S1.R06,
  P2.S2.R17, P2.S2.R23, P2.S4.R08, P2.S5.R07, P2.S5.R09).

Page count reported by the harness: 19 pages.

## REVIEW RESPONSES (review `reviews/P2_S4_a.review.md`, 12 minors)
1. R01d, P2.S1.R06 (i) → (iii): FIXED. Checked against the printed P2.S1.R06 ((iii) is the Frobenius at p ∤ N) and Lean `Der.frob`.
2. R01d (and R02 (b2)), notation clash: FIXED locally by adopting the P2.S1 coordinates (g_1(γ), g_2(γ), t(γ); g_i(σ), t(σ)) and y for the square root of −d (RH4);
   the (b2) converse uses z. The remaining paper-wide clash (P2.S1's g_1 vs level prime g_1, t vs rank t) is for the editors (sg-notation for the whole paper would resolve it).
3. R01d, vacuous hypothesis "properties of P2.S1.R06": FIXED (deleted; the text says P2.S1.R06 holds for every raw host; Lean `HostRaw.der : HostDer H` for every raw host).
4. R02 (b3), (i) → (iii) and vacuous hypothesis: FIXED ("Let H be a raw host"; proof cites P2.S1.R06 (iii): I(P) = 1 and Frobenius = gal⁻¹(art(p)) = 1). Proof re-checked against `split_of_one_mod`.
5. R02, "the corollary in P2.S2.R17": FIXED → "P2.S2.R17 (ii)" (statement (a) and proof); checked against the printed P2.S2.R17 (ii) (N ≥ 30, three distinct primes, bound N^{C_Lin}).
6. R02, C_8 with two meanings: FIXED by renaming the absolute constant C_Lin (the name printed in P2.S2.R17 (ii)) throughout R02 (statement (iv), (T4), proof) and adding one sentence
   separating it from the host-supply constant C_8 (not absolute; chosen ≥ C_Lin, Lean `max C0 C1` in `hostOfFieldOf`, PR lines 160-201).
7. R01a, w_flat / X_flatflat in plain LaTeX: NOT CHANGED LOCALLY (editorial): macros.tex and C.2 are read-only for writers. The symbols are exactly the forms proposed in
   trace2/parameters.md §9 (`\wfl` = w_\flat, `\Xff` = X_{\flat\flat}) and are already used identically by P3_S4_a and P14_S4_a; once the editors add the macros the replacement is mechanical.
8. R03, origin R vs formal proof: ORIGIN MARK KEPT (the assignment forbids changing origin marks; the choice is the editors'). Re-read `hostThickExists` (181-225 and the parameter part):
   the printed Steps 1-3 are the formal route and the sphere count is proved inline by pigeonhole, so relabelling F (Behrend 1946 for attribution) is the accurate option; the remark after
   the proof already says the formalization proves it by the same construction. "optimized" → "optimised": FIXED.
9. R05a, enumeration "as it is for the group of a frame": FIXED → "For the group A of each frame we fix, once and for all, an enumeration ..." (Lean: carrier `Idx ord`, `bsH` via `Frame.ofNat`).
10. R09, lemmas L1-L4 not in results_part2.jsonl: NOT CHANGED (editorial, W9/W3): the editors number them and re-run the order check; they are used only by R09 and depend only on
    P2.S4.R05a, P2.S4.R05b and P2.S1.R01 (all earlier).
11. R09, L3 order of introduction and "realize": FIXED. L3 now introduces N and L_2 before the derived numbers and notes that these depend only on ϱ, δ, ϑ, x (Lean: `goodU de`,
    `orbitSmallMultiplicity r h x`, `goodG' r de h x`, `orbitWindowCount r de h x` in `IsGoodOrbit`); "realize" → "realise".
12. R09, closing remark: FIXED. It now cites P1.S5.R13 ((H)), P1.S5.R15 (Theorem B) and P1.S5.R05; the link is recorded above as STATEMENT-READ (`topsFrame` → `Frame.Shares` =
    field `shares` of `EAtH`; hypothesis of `tops_sum`).

## AUDIT REPAIR (audit `reviews/audit_P2_b.md`, unit P2.S4.R09.L3)

### P2.S4.R09.L3 (lemma, F) Bad patterns are rare
- Lean declarations read. PROOF-READ: `UpperTheory.BernoulliSumsFrobeniusOrbits.not_good_le` (NotGoodLe.lean 84-139), `ngl_windows_le` (NotGoodLe.lean 20-83),
  `UpperTheory.BernoulliSumsFrobeniusOrbits.tiles_le` (TilesLe.lean 26-106). STATEMENT-READ: `UpperTheory.BernoulliSumsFrobeniusOrbits.tail_le`, `marked_ge`,
  `markedLow` (definition), `expectation_spec`, `orbit_terms`, `GlobalTheory.RandomTops.marked_congr`, `tile_disjoint`, `Formalism.G0.CondTiles`,
  `Formalism.G0.GoodOrbitIntervalTileCondition` (definitions). User of `not_good_le` in the cone: `topsGroup` only (rhx users), where it is composed with `orbit_terms`.
- Statement: NOT CHANGED. The auditor's correction agrees with Lean: (a) = `not_good_le` with u = c_*, M₀ = M_*, G' = G_*, N₁ = N_* (N_* ≥ 1, so N₁ − 1 is not truncated;
  c_* ≥ 1 gives 1 ≤ u). Lean assumes 3/4·δ ≤ p a ≤ δ for all a ∈ ℕ; the paper assumes it on {0,…,N−1} only, which is equivalent for the statement (extend π by δ outside;
  the event and the law of U involve only {0,…,N−1}∖{i₀}). δ > 0 (Lean 0 ≤ δ) is needed for c_* = ⌈1/δ⌉, as the auditor notes.
- What was added (PROOF-READ, following the Lean proof bodies): the proof now opens with "Proof of (a)", carried out under the hypotheses of (a) alone.
  - Split into three failure events by the union bound = `hsplit`/`hsum` of `not_good_le`. The restriction rule (U ∩ W has law P_{π|W}; Lean: the `h_restr` clause
    of `expectation_spec`) is now shown as a one-line factorisation computation.
  - (GA), (GI) = `ngl_windows_le` with K' = K (via `tail_le`.1, the first bound of L1) and K' = N₁ − 1 (via `tail_le`.2, the second bound of L1): |W_N(i,L')∖{i₀}| ≤ L'
    (Lean: `card_image_le`), |T ∩ W| ≤ |U ∩ W| + 1 (Lean `hle`), union over the N windows (`h_sum`). Added: N_* − 1 = ⌈max(…)⌉ is a nonnegative integer since x > 1.
  - (GT) = `tiles_le`: c_* ≥ 1 hence l_* ≥ 1 (Lean `hl`); S_* = ⌊N/l_*⌋ ≥ M_* + 1 (Lean `hMt`); tiles with s < S_* lie in {0,…,N−1}, and those not containing i₀
    lie in {0,…,N−1}∖{i₀} (Lean `hJs`, `hnot`); J = the M_*+1 distinct residues (s₀+l) mod S_* minus the tile of i₀, |J| ≥ M_* (Lean `hJc`, injectivity via `ModEq`);
    "marked by T" = "marked by U ∩ tile" (Lean `marked_congr`); independence over disjoint tiles (Lean `ex_prod` with `tile_disjoint`); each probability ≥ ϖ by L2
    (Lean `hmk` = `marked_ge`). Added explicitly: 0 ≤ ϖ ≤ 1, with ϖ ≥ 0 from the formula and ϖ ≤ 1 because ϖ is at most the probability that the tile 0 is marked
    (Lean `hπ0`, `hπ1 := (hmk 0).trans (hP1 0)`); the old text used (1−ϖ)^{|J|} ≤ (1−ϖ)^{M_*} with ϖ ≤ 1 only available from L2's numerical part, i.e. under δ ≤ 1/100.
    Union over s₀ < S_* ≤ N (Lean `Nat.div_le_self`).
  - "Proof of (b)": the paragraph "Choice of constants" is kept verbatim (heading now "Proof of (b): choice of constants"); a new paragraph "Application of (a)" checks
    the hypotheses of (a) for the data of (b) (κ_ε, ϱ_ε ≥ 0; 0 < δ ≤ 1/100; ϑ_ε ≥ 0; x ≥ x_1 ≥ 100^{8/ε} > 1; N ≥ x^{ε/4} ≥ 1; (M_*+1)l_* ≤ N from the preceding paragraph)
    and quotes the bound of (a); "Numerics" is kept, its last sentence now notes that the three quantities are nonnegative and bounds the bound of (a).
    This is the Lean composition `not_good_le` + `orbit_terms` (in `topsGroup`).
  - Removed: the old paragraph "Three failure events" (superseded by "Proof of (a)") and the Ledger remark.
- What remains: nothing for this unit. The \Lean line is unchanged.
- Build after the repair: `python build_section.py .../P2_S4_a.tex --name P2_S4_a` → OK, 20 pages, 0 undefined control sequences, 0 multiply defined labels,
  0 overfull boxes > 10pt (max 8pt); 25 undefined references, all to results of other sections (unchanged).

## EDITORIAL, 2 DEC 2026: RAW-HOST AXIOM NAMES

Old Part II names (RH1) to (RH9) replaced by Part I's names (R1) to (R5) (R5)(a)-(e), so that Part II follows Parts 0 and I.

Map used (by content, checked against the definition res:P1.S5.R09 in P1_S5.tex): (RH1) -> (R1) [q, d prime, q = 3 mod 8, d = 7 mod 16, (-d/q) = 1; the clause nu >= 2 of (RH1) is in (R2) in Part I]; (RH2) -> (R2) [nu >= 2, 2^(nu+2) | Q_S, gcd(Q_S,qd) = 1, (-d/l) = 1 for odd primes l | Q_S]; (RH3), (RH4) -> (R3) [E Galois, the isomorphism gal, y^2 = -d, sigma(y) = g_2(sigma) y]; (RH5) -> (R5) (a) [compatibility of art with the cyclotomic action through iota]; (RH6) -> (R5) (b) [art(-1) = c]; (RH7) -> (R5) (c) [h of the A-coordinate of art(u) is [u]]; (RH8) -> (R5) (d) [u = 1 mod Q_S q gives art(u) in {1, iota_d}]; (RH9) -> (R5) (e) [u = 1 mod Q_S d gives art(u)^2 = 1]. Part I's (R4) (the root of unity and the embedding) was data, not a numbered axiom, in the old Part II list. No mathematical content, label, \Lean line or origin mark changed; Part II's letters for the data are kept.

- 5 old tokens renamed: line 143, in the statement of res:P2.S4.R01d ((RH1) to (RH9) -> (R1) to (R5); (RH2) -> (R2); (RH4) -> (R3)); line 226, proof of res:P2.S4.R02 ((RH4) -> (R3)). The printed statement of res:P2.S4.R01d changes in these labels only.
- Build: python build_section.py .../P2_S4_a.tex --name P2_S4_a_rh -> OK, 20 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 8pt); 25 undefined references (other sections).


## REVIEW 2 (PASS 3)

Stage B proof-level second read of `E:/Riemann Hypothesis/paper/tex/sections/P2_S4_a.tex` (15 numbered results: `res:P2.S4.R01`, `R01a`, `R01b`, `R01c`, `R01d`, `R02`, `R03`, `R05`, `R05a`, `R05b`, `R09.L1`--`R09.L4`, `R09`). Every numbered result, proof step, cross-reference (`\cref` checked against `label_index.tsv` and the actual statements in `P1_S5.tex`, `P2_S1_a.tex`, `P2_S2_b.tex`, `P2_S2_c.tex`, `P15_S2.tex`), and every declaration in all 15 `\Lean{...}` lines (141 archive declarations + 1 Mathlib input `Behrend.exists_large_sphere`) was independently verified directly against `lean-archive/lean/src` via `rhq.py` / `rhx.py`.

### Lean declarations read in Pass 3
- **P2.S4.R01**:
  - PROOF-READ: `UpperTheory.T3.exists_pair_disjoint`, `UpperTheory.T3.excluded_lt`, `GlobalTheory.exceptional_set_count`, `GlobalTheory.exceptional_primes_finite_card_le`, `GlobalTheory.choice_count`, `GlobalTheory.choiceCount_of`, `GlobalTheory.card_mem_BB_fixed_le`, `GlobalTheory.card_exc_fixed_le`, `GlobalTheory.card_class_in_dyadic_le`, `GlobalTheory.div_le_rpow_three_quarters`, `GlobalTheory.rootsOfUnityCount`.
  - STATEMENT-READ: `Formalism.CyclotomicNorms.Exc`, `Formalism.CyclotomicNorms.BB`, `Formalism.CyclotomicNorms.BBCount`, `Formalism.CyclotomicNorms.ChoiceCount`.
- **P2.S4.R01a**:
  - STATEMENT-READ (definitions read in full): `Formalism.BasicNotions.Scale`, `Scale.ez`, `Scale.L`, `Scale.b`, `Scale.a`, `Scale.X'`, `Scale.b'`, `Scale.w''`, `Scale.X''`, `Scale.A`, `Scale.p0`, `Scale.delta1` (`Formalism/LocalRingCardinality/DataParams₂.lean:9-47`).
- **P2.S4.R01b**:
  - STATEMENT-READ (definitions read in full): `Formalism.BasicNotions.Ranks`, `Ranks.n`, `Ranks.f`, `Ranks.r`, `Ranks.nV`, `Ranks.N`, `Ranks.rS` (`Formalism/LocalRingCardinality/Params.lean:6-48`), `GlobalTheory.EX.TOv`, `GlobalTheory.EX.nWv`, `GlobalTheory.EX.RankVal`.
- **P2.S4.R01c**:
  - PROOF-READ: `GlobalTheory.EX.rank_basic_bounds`, `GlobalTheory.EX.rank_const_absorb`, `GlobalTheory.EX.rank_mul_le`, `GlobalTheory.EX.RankVal.n_le`, `UpperTheory.Top.eventually_rank_le_rpow_of_lt_one_div_fiftytwo`.
- **P2.S4.R01d**:
  - STATEMENT-READ (definitions read in full): `Formalism.BasicNotions.PrimeClass`, `Formalism.BasicNotions.primeClass`, `Formalism.HC.HostRaw.psAt`, `Formalism.HC.HostRaw.small`, `Formalism.BasicNotions.Host.cls`, `GlobalTheory.EX.hPH`, `Formalism.HC.HostRaw.der`.
- **P2.S4.R02**:
  - PROOF-READ: `UpperTheory.T3.levelData`, `UpperTheory.T3.mod_small`, `UpperTheory.T3.typePrimesN`, `UpperTheory.T3.normPrimesN`, `UpperTheory.T3.core_sqrt`, `UpperTheory.T3.exists_three_primes_one_mod_le_rpow`, `GlobalTheory.Mem.An.normOne_modEq_one_and_of_dvd`, `GlobalTheory.Mem.An.normOne_iff_host`, `GlobalTheory.Mem.An.normOne_iff_of_sqrt`, `GlobalTheory.Mem.An.half_int_coords`, `GlobalTheory.HostSplit.split_of_one_mod`, `GlobalTheory.HostSplit.ncard_placesOver`, `GlobalTheory.HostSplit.ncard_primesOver_of_stabilizer`.
  - STATEMENT-READ: `UpperTheory.T3.ModAt`, `GlobalTheory.Mem.An.NormOne`, `GlobalTheory.Mem.An.normPrimes`.
- **P2.S4.R03**:
  - PROOF-READ: `Formalism.FrobeniusOrbits.hostThickExists`, `Formalism.FrobeniusOrbits.ThickExists.sphere_rel`, `noRel_image`, `card_image`, `map_lt`, `cast_map`, `coeff_zero`, `Bl.general_b_fact_second_last.goal1`.
  - STATEMENT-READ: `Formalism.FrobeniusOrbits.NoRel`, `Formalism.FrobeniusOrbits.HostThickExists`.
- **P2.S4.R05**:
  - PROOF-READ: `UpperTheory.BernoulliSumsFrobeniusOrbits.thickFrame2`, `thickFrame2_large`, `thickFrame2_card`, `hof_thick`, `hof_Lwv_le`.
  - STATEMENT-READ: `GlobalTheory.EX.Lwv`.
- **P2.S4.R05a**:
  - STATEMENT-READ (definitions read in full): `Formalism.MainNotions.G.IsGoodOrbit`, `goodU`, `goodEll`, `orbitSmallMultiplicity`, `goodG'`, `orbitWindowCount`, `Formalism.G0.GoodOrbitIntervalTileCondition`, `CondA`, `CondTiles`, `CondIntervals`, `Marked`, `cell`, `window`, `Formalism.L2.GlobalTheoryTheory.Arith.bsH`, `UpperTheory.BernoulliSumsFrobeniusOrbits.hE`, `KE`, `rE`, `dE`.
- **P2.S4.R05b**:
  - PROOF-READ: `UpperTheory.BernoulliSumsFrobeniusOrbits.select`, `sel_moment`, `sel_moment'`, `sel_exists`, `sel_ncard`.
  - STATEMENT-READ: `UpperTheory.BernoulliSumsFrobeniusOrbits.pw`, `UpperTheory.BernoulliSumsFrobeniusOrbits.ind`.
- **P2.S4.R09.L1--L4 and P2.S4.R09**:
  - PROOF-READ: `UpperTheory.BernoulliSumsFrobeniusOrbits.tail_le`, `bernoulliExpectation_le_of_monotone`, `GlobalTheory.RandomTops.tail_le_choose`, `tail_le_binUpper`, `tail_eq`, `ot_binUpper_le`, `UpperTheory.BernoulliSumsFrobeniusOrbits.marked_ge`, `one_sub_pow_le_bernoulliExpectation_empty`, `le_bernoulliExpectation_singleton_even`, `markedLow_bounds`, `GlobalTheory.RandomTops.prod_alternate`, `cell_card`, `UpperTheory.BernoulliSumsFrobeniusOrbits.not_good_le`, `ngl_windows_le`, `tiles_le`, `orbit_terms`, `ot_exists_log_le_rpow`, `expectation_spec`, `GlobalTheory.RandomTops.marked_congr`, `tile_disjoint`, `UpperTheory.BernoulliSumsFrobeniusOrbits.shares_of_counts`, `orbit_sum`, `fibre_sum`, `marginal`, `fin_sum_eq`, `bernoulliExpectation_mem_and`, `topsGroup`, `tg_num`, `tg_class_sum`, `topsFrame`.
  - STATEMENT-READ: `Formalism.G0.binUpper`, `UpperTheory.BernoulliSumsFrobeniusOrbits.markedLow`, `Formalism.HC.Frame.Shares`, `Formalism.HC.Frame.lam`.

### Repairs applied in `P2_S4_a.tex`
1. **Major (`res:P2.S4.R09.L3`~(b), line 455)**: Removed the false claim `$x \ge 100^{8/\eps} > 2$` (false for $\eps \ge 8\log_2 100$, whereas the lemma and `orbit_terms` allow arbitrary $\eps > 0$). Replaced with `$x \ge 100^{8/\eps} > 1$ gives $(\vartheta+3)\log_2 x > 0$`, which yields $N_\ast - 1 \ge 1$ for every $\eps > 0$.
2. **Minor (section overview, line 6)**: Replaced the inaccurate summary "in which the pattern of $\Top$ along every long Frobenius orbit is good" with the accurate statement that the weighted count of elements of $\Top$ whose pattern along a long Frobenius orbit fails to be good is $O(x^{-2}\dOne|A|)$ times the total weight.
3. **Minor (`res:P2.S4.R01` proof `(b2)`, line 33)**: Removed the `non-empty` restriction in `(b2)` and added "The bound is trivial if $T'=\emptyset$; otherwise", so `(b3)` invokes `(b2)` without an implicit empty-set step (matching `GlobalTheory.card_exc_fixed_le` lines 72--74).
4. **Minor (`res:P2.S4.R02` proof `(b3)`, line 230)**: Replaced raw `2^{\nu+2}` with the macro `2^{\pg+2}`.
5. **Minor (`res:P2.S4.R09` proof, lines 501, 509)**: Specified `\cref{res:P2.S4.R09.L3}~(b)` instead of `\cref{res:P2.S4.R09.L3}`.
6. **Unchanged statement note (`res:P2.S4.R01d`)**: Noted in `P2_S4_a.review2.md` that `res:P2.S4.R01d` writes `$(g_1,g_2,t)$ as in \cref{res:P2.S1.R01}` whereas `P2_S1_a.tex` now writes `$(g_1,g_2,g_A)$`; left statement unchanged per Stage B no-unnecessary-statement-edit rule.

### `\LeanRef` audit & Build
- `\LeanRef{...}` count in `P2_S4_a.tex`: `0` (all proofs are written out directly). All 141 archive declarations in the 15 `\Lean{...}` lines resolve cleanly in `rhq.py`.
- Build: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P2_S4_a.tex" --name P2_S4_a_rev2` -> `OK`, `pages=20`, `0` undefined control sequences, `0` multiply defined labels, `0` `Missing character` lines in `main.log`, `0` overfull boxes `> 10pt` (`max 8pt`), `25` expected external undefined references, `0` non-ASCII characters in `P2_S4_a.tex`.
