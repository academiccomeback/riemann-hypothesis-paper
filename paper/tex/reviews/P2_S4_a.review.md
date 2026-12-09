# Referee report: P2_S4_a (Part II, section 4, chunk 1 of 2)

File reviewed: `E:/Riemann Hypothesis/paper/tex/sections/P2_S4_a.tex` (evidence `P2_S4_a.evidence.md`).
Units: P2.S4.R01, R01a, R01b, R01c, R01d, R02, R03, R05, R05a, R05b, R09 (file order), plus the
writer's four new lemmas `res:P2.S4.R09.L1` to `L4` placed before R09.

## Summary

- Blockers: 0. Majors: 0. Minors: 12.
- Every statement was compared with its first Lean root (`sig`/`src`), and every proof with the Lean
  proof body. The key computations were redone by hand: R01 (a) to (c); all the exponents in R01c (a) and (b);
  R02 (T1) to (T4), the bound B^A log Y <= c' Y^{1/10}, and (b1) and (b2); R03, Steps 1 to 3; R05 (a), the AM-GM
  step and Q >= 4; L1 to L4; and the bound 4oD <= x^{-1} delta n_0 in R09. No mathematical error was found.
- Units fully correct: R01, R01b, R01c, R05, R05b. Units with minor issues only: R01a, R01d, R02, R03, R05a, R09
  (this includes L1 to L4).
- Completeness: all 11 units are present, in file order, labelled `res:<id>`, each with an origin mark and a `\Lean` line.
  Every Lean name in the Lean lines resolves in the index; I checked all of the helper names. There are no Ledger remarks,
  and none is needed.
- Build: `build_section.py ... --name P2_S4_a_ref` gives OK, 19 pages, 0 undefined control sequences,
  0 multiply defined labels, 0 overfull boxes > 10pt, and 23 undefined references. All 23 point to other sections, as expected.

## Per unit

### P2.S4.R01 (Exceptional sets and a disjoint pair): CORRECT
- Statement. `Formalism.CyclotomicNorms.Exc`/`BB` are as printed. In `BB N g`, the element g itself belongs to the set.
  Part (a) is `BBCount` and part (b) is `ChoiceCount` (any finite S in [Y,2Y], with the same bound). Part (c) is
  `UpperTheory.T3.exists_pair_disjoint`, with the same hypotheses (Y >= 2, r >= 1, 20r^3 < Y^{3/20}, |G| >= Y^{9/10}).
- Proof. It follows `exceptional_primes_finite_card_le` (four primes give P^4 > M^4 with P | M-1),
  `card_exc_fixed_le` (minimal valuation w, at most 2s residues mod l^w, at most Y/l^w + 1 <= Y^{3/4} + 1 per class),
  `card_mem_BB_fixed_le` (one element of BB, summed over s), `choiceCount_of`, and `excluded_lt`
  ((3L+1)(1+2L^2(Y^{3/4}+1)) <= 20L^3Y^{3/4}). The proof of the root-of-unity count by a cyclic subgroup of index <= 2
  is correct. Verified.

### P2.S4.R01a (Scale and derived sizes): MINOR
- Statement. Matches `Formalism.BasicNotions.Scale` (DataParams2.lean 9-45). X'' n = a/w'' n = x n X'. The restriction
  n >= 1 removes Lean's junk value at n = 0, and the text says so.
- Minor (W6). The symbols w_flat(n) and X_flatflat(n) are typed in plain LaTeX. They are in neither C.2 nor macros.tex.
  Fix: the editors adopt them (macros `\wfl`, `\Xff`, as parameters.md section 9 proposes) or name them otherwise. They
  must not stay local.

### P2.S4.R01b (Ranks and explicit ranks): CORRECT
- The text matches `Formalism.BasicNotions.Ranks` (fields k_even ... m_sq_le_N; `rank_add_five_le` k+m-1+5 <= t is the
  same as k+m+4 <= t because m >= 2), `Ranks.n/f/r/nV/N/rS`, `GlobalTheory.EX.TOv`, `nWv` and `RankVal` (four conditions).
  The derived parity facts, k < r <= 2k, and n_V - r = t are correct.

### P2.S4.R01c (Basic bounds for explicit ranks): CORRECT
- The statement is `GlobalTheory.EX.rank_basic_bounds`, all 17 conjuncts. The proof takes x0 = 1000^1000 whatever eps is,
  so the absolute threshold is justified (PROOF-READ). Part (b) is
  `eventually_rank_le_rpow_of_lt_one_div_fiftytwo`, with x0 = 2^100. Part (c) is `rank_const_absorb`.
- Every exponent was recomputed: 2.156, 4.694, 0.02, 0.498/0.501, 6.85, 6.87, 11.544 <= 12, 6.352 <= 7, 22.63 -> 22.7 -> 22.9,
  378, 400.9 (13 x^{400.9} <= x^{401}), 401.6, and, in (b), 216, 470, 49, 4, 1797, 2267 (5280 + 8), 37700, 39967, and
  10708 < 2^33. Taking n <= 2x^{2+8eps} directly, where Lean uses `RankVal.n_le`, is valid.

### P2.S4.R01d (Classes of primes and Frobenius components): MINOR
- Statement. Matches `primeClass` (the order small/q/d/jacobi/psAt), `HostRaw.small` (= primeFactors QS), and `psAt`
  (the first sign of art(p) when gcd(p, QS q d) = 1). The claim "in the last three cases p is odd and prime to N_H" is correct:
  2 | QS, and q, d are prime (`HostHyp`). The definition of phi_p matches `GlobalTheory.EX.hPH` (an epsilon-choice of an arithmetic
  Frobenius, then the A-component).
- Minor 1 (wrong cross-reference). "phi_p = art(p)_A by P2.S1.R06 (i)". In P2.S1.R06 as printed, item (i) is
  g_2(art(u)) = (u/d). The Frobenius statement is item (iii). Fix: (i) -> (iii).
- Minor 2 (W6, notation clash). P2.S1.R01 writes the elements of G as (g_1,g_2,t) and names the square root of -d of a raw host y
  (RH4). In P2.S1.R05 (f), s is the element with sigma(s) = g_1(sigma)s. This unit introduces (sg_1, sg_2, gamma_A) and uses
  s for the square root of -d. R02 (b2) does the same. Fix: write y for the square root of -d, and either use the P2.S1
  coordinates or have the editors adopt the sg-notation for the whole paper. The clash of g_1 with the level prime is real, so
  this is an editorial decision, not a local one.
- Minor 3. "If H has the properties of P2.S1.R06". In the paper, P2.S1.R06 is proved for every raw host (P2.S1 fixes an
  arbitrary raw host satisfying RH1 to RH9), so this hypothesis is vacuous and suggests the opposite. Fix: delete it.

### P2.S4.R02 (Level primes): MINOR
- Statement (a). It is `UpperTheory.T3.levelData` with `ModAt` unfolded (d prime, d = 3 mod 4, d >= 100, N > 0, d | N,
  log N <= 3x^{eps/5}log^2 x), and the order of quantifiers is right (exists C8 >= 1, for all eps, exists x0). Items (i) to (v),
  with p, p', q0 pairwise distinct, match. Lean has `ShortNorm` and `SmallOne` as hypotheses; the paper takes them from
  P2.S2.R23 and P2.S2.R17, which is legitimate. `UpperTheory.T3.ShortNorm` is the printed P2.S2.R23, and N_{d,M} is `NormOne`.
  (b1) is `normOne_modEq_one_and_of_dvd`, (b2) is `normOne_iff_of_sqrt`, and (b3) is `split_of_one_mod`.
- Proof. I checked (T1) to (T4) against `normPrimesN` (10000, 50A, 13/c^2, 40e^{-u/20} <= c', log^2 x <= x^{eps/5}),
  `typePrimesN` and `levelData`. The bound log B <= 10u^2, the bound 100u^4 < 104u^4 <= c^2 log Y, the chain
  A log B + log log Y <= log c' + (log Y)/10, the bound 20r^3 <= 20x^15 < b <= Y^{3/20}, the separation N^{C8} < b <= g_i, the
  expansion in (b1), and both directions of (b2) were recomputed. All are correct.
- Minor 1 (wrong cross-reference). The proof of (b3) says "By P2.S1.R06 (i), p is unramified in E and the Frobenius ...".
  This is P2.S1.R06 (iii) (I(P) = 1, and the Frobenius element is the sigma with gal(sigma) = art(p)). Fix: (i) -> (iii).
- Minor 2. "the corollary in P2.S2.R17" (statement (a) and proof). The printed P2.S2.R17 has no corollary; the
  three-primes statement and C_8 = A(1+2A+(2A+2)A) are part (ii). Fix: write "P2.S2.R17 (ii)".
- Minor 3 (C.1.1, one letter one meaning). C_8 here is the absolute constant of P2.S2.R17 (ii). C.4 level 6 uses
  C_8 >= C_0' = J + o + 8N_psi for the host-supply constant, which is not absolute (the unit note records the passage
  through max(C_0, C_1) in `hostOfFieldOf`). Fix: the editors rename one of them (for example C_{Lin} for the absolute one)
  or add one sentence that separates them.
- Minor 4. In (b3), "a raw host with the properties of P2.S1.R06" is vacuous, as in R01d. Fix: "Let H be a raw host".

### P2.S4.R03 (Behrend-type sets without small relations): MINOR
- Statement. Matches `Formalism.FrobeniusOrbits.HostThickExists` with C = 32 (the proof takes 32) and `NoRel`, with
  (h, h') = (i, j). The text restricts to n >= 1 and states the case n = 0 after the proof.
- Proof. It follows `hostThickExists` exactly: S = floor(sigma/lambda), alpha = (mu-lambda-3)/S, c = floor(e^alpha/(4L)), and the
  same inequalities sigma > 32 lambda, S >= 32, 7+lambda <= alpha <= 2 sigma, and 3+8S+S lambda+2 alpha <= 32 sigma.
  Steps 1 and 2 are `sphere_rel`, `noRel_image` and the digit lemma. I redid every inequality, and they are correct. The
  pigeonhole proof of the sphere count is correct.
- Minor 1 (W4, editors). The unit is tagged origin R, yet the printed proof is the formal route in full, and the only
  "cited" input, the sphere count, is proved in one line inside the proof. Under W4 an R unit's printed proof is not the formal
  proof and belongs in B.2. Fix: the editors either relabel the unit F (Behrend 1946 cited for attribution only) or keep R
  and treat the sphere count purely as A.2.11.
- Minor 2 (W10). "optimized" -> "optimised".

### P2.S4.R05 (The thick set of a host): CORRECT
- Part (a) is `UpperTheory.BernoulliSumsFrobeniusOrbits.thickFrame2`, with CT = 2C = 64. Part (b) is `hof_Lwv_le` +
  `hof_thick`, with max(C_o, 2), C_L = 4084 + 60/eps, and x_0' = max(x_0, e). The reduction to C_o >= 1, C_L > 0 is
  justified; Lean derives both. I recomputed (Y1)/(Y2) against `thickFrame2_large`, the AM-GM step with eta = eps/(3C)
  giving C sigma <= (eps/6) log n_0 + (kappa-1) log L, the bound 4C_oLe^{C sigma} <= x^eps, Q >= 4, the removal of 0, and
  4L|T_2| <= n_0. All are correct.

### P2.S4.R05a (Good patterns on a cyclic orbit; base points): MINOR
- The definitions match `IsGoodOrbit`, `GoodOrbitIntervalTileCondition`, `CondA`, `CondTiles`, `CondIntervals`, `Marked`,
  `cell`, `window`, `goodU`, `goodEll`, `orbitSmallMultiplicity` (= ceil((h+3)10^{6r+1} log x)), `goodG'`, `orbitWindowCount`,
  `bsH`, `hE`, `KE`, `rE` and `dE`. The observation about rotation is correct.
- Minor (unsupported claim). The sentence "If an enumeration ... is fixed (as it is for the group of a frame, whose elements
  are indexed by {0,...,|A|-1})" is a Lean artefact: the carrier of a frame is `Idx ord`. In the paper, P2.S1.R01 defines A as an
  abstract finite abelian group and fixes no enumeration. Fix: "For the group of each frame we fix once and for all an
  enumeration" (P2.S4.R08 needs the canonical map), or have the editors add the enumeration to P2.S1.R01.

### P2.S4.R05b (Second-moment random selection): CORRECT
- The statement is `UpperTheory.BernoulliSumsFrobeniusOrbits.select` verbatim (pw, ind; omega >= 0; the hypothesis for i in I and
  all t). The proof follows `sel_moment'` and `sel_exists`. The case m_0 = 0 is handled separately, where Lean relies on the
  convention B/(4*0) = 0; this is correct and stated.

### P2.S4.R09 with its new lemmas L1 to L4 (Random choice of the top set): MINOR
- Statement. It is `topsGroup` verbatim: eps > 0 with no upper bound, C_o and L_b real, C_b > 0, x_0 = max(x_1, x_2, 1),
  bp with t in bp(phi,t) + N phi, P a finite set, ord(phi_p) >= x^{eps/4}, omega >= 0, (i) to (iii) with lambda = (4 or 3)/(3[A:A_0]+1).
  The frame sentence is `topsFrame`.
- L1 = `tail_le` + `ot_binUpper_le`. The coupling route replaces Lean's monotone comparison and is valid. I checked
  (eGdelta/j)^j <= 6^{-j} and (6/5)6^{-c} < e^{-c}.
- L2 = `marked_ge` + `markedLow_bounds`. Checked: 101/99 < 1.03, e^{1.03} < 10/3, and 3/4 * 99/200 * 3/10 > 1/10.
- L3 = `not_good_le`/`ngl_windows_le`/`tiles_le`/`orbit_terms`, with the same constants (P, A_o, B_o, C_1, C_b = A_o(B_o+2),
  x_1 >= 100^{8/eps}). The three failure events, (M_*+1)l_* <= x^{eps/4}, and the final bound A_o x^theta(B_o x^{-(theta+2)} + 2x^{-(theta+3)})
  <= C_b x^{-2} are all correct.
- L4 = `shares_of_counts`. The coset sum (3o+1)/4 delta n_0, the bounds |T| in [delta|A|/2, 2 delta|A|], 3D <= eta|T|, and |...| <= 3D
  are correct.
- Assembly. It follows `topsGroup` (`orbit_sum` for the conditioning identity, and `tg_num` for 4oD <= x^{-1} delta n_0 from
  64C_o^4 <= x^eps). Correct.
- Minor 1 (W9/W3, process). `res:P2.S4.R09.L1` to `L4` are new numbered results that are not in results_part2.jsonl. Fix: the
  editors number them and re-run the order check. They are used only by R09.
- Minor 2. The statement of L3 refers to "the derived numbers ... for (L_2, ...)" before L_2 is introduced in the next sentence.
  The derived numbers do not depend on L. Fix: introduce N and L_2 first.
- Minor 3 (W10). In the proof of L1, "realize" -> "realise".
- Minor 4 (evidence). The closing remark links the 4:3 shares to (H) of Theorem B, and the unit note calls this link INFERRED.
  It is in fact supported by Lean: `UpperTheory.Comparison2.tops_sum`, which is P1.S5.R05 "Character sums over a set with
  prescribed coset shares", takes `Formalism.HC.Frame.Shares`, with the same `Frame.lam`, as its hypothesis. Fix: cite
  P1.S5.R05 in the remark and record the link as STATEMENT-READ in the evidence.

## Density
No textbook re-derivation needs cutting. The binomial tail bound (L1), the variance identity (R05b) and the root-of-unity count
(R01 (b1)) each take a few lines and are appropriate. No proof is too thin.
