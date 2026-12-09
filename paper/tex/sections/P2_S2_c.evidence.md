# Evidence for P2_S2_c (Part II, Section 2, chunk 3 of 3)

Units, in file order: P2.S2.R17l, R17m, R17n, R17o, R17p, R20, R22 (split: R22.L1, R22.L2, R22.L3, then R22), R23.
All units are Origin F, mode prove. No unit was Ready C or D, so no statement pass was needed; none of the printed
statements contains a Lean identifier. **No ledger entries.**

Conventions of this file: PROOF-READ = proof body read and the printed proof follows it; STATEMENT-READ = statement
read only; INFERRED = not read in Lean.

---

## P2.S2.R17l  Proposition: the exceptional sets of an L-family

Lean read:
- `GlobalTheory.Hk.ShortInt.zeros` (TrivialClassShortInterval.lean 20-102): PROOF-READ.
- `GlobalTheory.Hk.ShortInt.one_le_ell`: PROOF-READ.
- Tools used, STATEMENT-READ (they are the units R17g, R17h, R17k): `GlobalTheory.T.rayClassLFunction_zero_free_region`,
  `GlobalTheory.T.rayClassLFunction_unique_simple_exceptional_zero`, `GlobalTheory.T.exists_rayClassLFunction_real_zero_far_from_one`.
- Definitions read in full: `GlobalTheory.Hk.LFam`, `LFam.ExcZ`, `LFam.ell`, `LFam.F`, `LFam.mel`, `LFam.res`, `LFam.aChi`,
  `LFam.lamChi`, `LFam.psi`, `LFam.two_lt_ell`, `LFam.half_lt_re_of_region`.

Proof follows Lean (steps `key`, `keyR`, `uniq`, `gap`, `ex`). Constants: c0 = min(1/20, c_zf, c_ex), A9 = 46 (the exponent of
R17k as printed in chunk b; Lean: A9 = A_j + 1 with A_j of R17j, read in `LFam.real_zero_far_from_one`, PROOF-READ, line 49
`refine ⟨A + 1, c / 18000, ...⟩`), c9 = min(c_beta, 1), exactly as in Lean. Names c_zf, c_ex, c_beta are those of chunk b. Z_chi is the set of real zeros beta >= 1 - c0/ell(0) (Lean chooses it by cases).
Sketch vs Lean: agree. The clause "Z_chi empty unless chi real" is not a conjunct of the Lean statement; it follows from
step `key` (Step 1 of the printed proof), as the sketch says.
Results used not in deps: none.

## P2.S2.R17m  Lemma: F'/F minus the exceptional pole

Lean read:
- `GlobalTheory.Hk.LogDerivHalf.logDeriv_sub_exceptional_le` (LogDerivSubExceptionalLe.lean 92-261): PROOF-READ (the blueprint had
  it NOT READ; it is now read in full).
- Local lemmas, PROOF-READ: `ell_le`, `order_eq_one`, `norm_lamChi_le`, `exists_bound_LSeries`, `norm_one_div_le`,
  `sum_le_of_card_le_one`, `one_le_ell` (same file 12-91).
- STATEMENT-READ: `GlobalTheory.T.rayClassLFunction_logDeriv_local_formula` (R17f), `GlobalTheory.T.rayClassFamily_logDeriv_re_gt_one`
  (R17c), `GlobalTheory.T.rayClassLFunctionFamily_continuation_growth` (R17b).

Route: exactly Lean's: case Re s >= 7/4 via R17c(iv) and the bound K0 = 2 sum Lambda(n) n^{-7/4}; case Re s < 7/4 via the local
formula on the disc around 5/4 + it, the bound |1/(s-w)| <= 4 ell/c0 for zeros w not in Z (using ell(Im w) <= (4/3) ell), and the
three sub-cases Z empty / beta in the disc (order 1) / beta outside the disc (|s - beta| >= 1/10). Constant
C = C_loc + 4C_loc/c0 + C_Lambda + 13 (C_loc of R17f, C_Lambda = 2 sum Lambda(n) n^{-7/4}; renamed from C_f, K0 after review),
identical to Lean's `C₁ + 4*C₁/c₀ + 10 + K + 3`.
Sketch vs Lean: agree. The printed statement adds "F_chi(s) != 0" (proved in the first lines; Lean uses the total quotient
`deriv F s / F s`, which is harmless because F(s) != 0 there, as the note anticipated).
Results used not in deps: none.

## P2.S2.R17n  Lemma: truncated Perron formula for coefficients bounded by 2 Lambda

Lean read:
- `GlobalTheory.PerronCoeff.truncated_perron_of_le_two_vonMangoldt` (149 lines): PROOF-READ.
- In TruncatedPerronPsi.lean, PROOF-READ: `kernel_bound`, `interchange`, `zeta_bound`, `w`, `w_nonneg`, `harm`, `sum_w`,
  `half_le_log`, `far_term`, `near_term`.
- `GlobalTheory.PerronKernel.truncated_perron_kernel` (TruncatedPerronKernel.lean 346-403): PROOF-READ (repair pass). Its tools
  `far_neg` (228-258), `far_pos` (259-290), `near` (291-345), `rect_right` (114-140), `rect_left` (141-207), `hbound` (91-113),
  `vbound` (79-90): PROOF-READ. Lean constant 3 (`refine ⟨3, ...⟩`), hypotheses y > 0, y != 1, c > 0, T >= 1.
  The kernel bound is now PROVED in the text following this file (W3; no citation used in the proof): (a) y < 1: Cauchy on
  [sigma, U] x [-T, T] (`rect_right`), horizontal edges by `hbound`, right edge by `vbound`, U -> infinity (`le_of_forall_large`);
  (b) y > 1: rectangle [-U, sigma] x [-T, T] with the pole at 0 (`rect_left`); (c) the near bound
  |J| <= y^sigma (pi + 2T|log y|) via (e^{itL}-1)/(sigma+it) and 2 arctan(T/sigma) (`near`); (d) case split T|log y| <= 1 or > 1
  (lines 387-402). Differences: `rect_left` is proved in Lean by splitting e^{Lz}/z = dslope + 1/z and computing the integrals of
  1/z explicitly (arctan); the paper cites the residue theorem for a rectangle (Ahlfors ch. 4 sec. 5, as already in R17o). The
  paper keeps the sharper constants of each case and takes C_P = 2 (Lean relaxes to 3); the case y = 1 falls under (c)+(d) (Lean's
  `kernel_bound` treats y = 1 separately through arctan; same content). Davenport is mentioned only as a comparison.

Route: Lean's (interchange by uniform/dominated convergence; far range n <= u/2 or n >= 2u via n^{1/(2L)} and the zeta bound
sum n^{-1-1/(2L)} <= 1 + 2L; near range split at N = floor u with |log(u/n)| >= l/(2u); harmonic sums, `harm`). Different but
equivalent bookkeeping in the near range: the paper bounds each near term directly (log n * Theta <= 12 C_P L for
n in {N, N+1}, <= 24 C_P L u/(T l) otherwise) instead of through Lean's weight function `w N (2u/T) n` (`near_term`, `sum_w`,
`w_nonneg`); this gives C = 384 C_P = 768 instead of Lean's 480 C (C = Lean's kernel constant, `refine ⟨480 * C, ...⟩` read).
The difference is stated in a remark after the proof. The weight-function lemmas `w`, `w_nonneg`, `sum_w`, `near_term` were
removed from the Lean line (the printed proof does not follow them); `harm` is kept (the printed proof uses sum_{l<=N} 1/l <=
1 + log N). The hypothesis T <= u is used only for u >= 2 (as in Lean).
Sketch vs Lean: agree.
Results used not in deps: none (residue theorem for a rectangle cited to Ahlfors, as in R17o).

## P2.S2.R17o  Lemma: shifting the Perron contour past the exceptional zero

Lean read:
- `GlobalTheory.Hk.PsiExc.contour` (RayClassFamilyPsiWithExceptionalZero.lean 181-356): PROOF-READ (blueprint: NOT READ; now read).
- `GlobalTheory.Hk.PsiExc.shift` (14-126): PROOF-READ. `exists_line`, `logDeriv_simple`, `norm_term_le`, `norm_sum_le_of_card`,
  `ell_mono`, `one_le_ell`, `norm_lamChi_le`: PROOF-READ.
- `GlobalTheory.ResRect.residue_rectangle`: STATEMENT-READ (residue theorem for a rectangle, allowing double poles; used with
  simple poles via `GlobalTheory.ExplicitRect.expand_simple`, not read). Cited as the residue theorem (Ahlfors, ch. 4, sec. 5).
- `GlobalTheory.ExplicitRect.logDeriv_pole`, `GlobalTheory.ExplicitRect.analyticAt_cpow`: not read (standard: simple zero gives
  simple pole of F'/F with residue 1; holomorphy of u^s).

Route: Lean's: line sigma in [1-4eta, 1-2eta] at distance >= eta from Z (`exists_line`); rectangle [sigma, sigma_u] x [-T, T];
Psi = F'/F - delta/(s-1) with poles {1} and Z' = {beta in Z : beta > sigma}, residues -delta at 1 and 1 at beta; bound
|Psi| <= C ell(T)^2 + 2/eta on the left and horizontal edges; residue theorem with horizontal edges <= 9 M u/T each and left edge
<= 4 T M u^sigma, factor 1/(2 pi) bounded by 1 as in Lean; the zero beta <= sigma (if any) costs 2u^{1-2eta}.
One addition for rigour: F has no zero on the boundary, hence on a neighbourhood of it (needed to apply the residue theorem on an
open set; Lean's `residue_rectangle` uses differentiability on the closed rectangle minus the poles).
Sketch vs Lean: agree (hypothesis `hb` = (17o hyp), C free). The paper does not fuse R17o with R17m (kept as in the blueprint).
Results used not in deps: none (standard: residue theorem).

## P2.S2.R17p  Proposition: psi(u, chi) with the exceptional zero

Lean read:
- `GlobalTheory.Hk.PsiExc.psi_exceptional` (438-503): PROOF-READ.
- `total_le`, `const_le`, `rpow_le`, `pow_four_mul_exp_le`, `norm_psi_le`: PROOF-READ.
- `GlobalTheory.T.rayClassFamily_psi_with_exceptional_zero`: STATEMENT-READ (wrapper).
- `GlobalTheory.Mem.An.sum_vonMangoldt_le_two_mul` (sum_{n<=y} Lambda(n) <= 2y): STATEMENT-READ. Lean uses it (via `norm_psi_le`,
  |psi(u,chi)| <= 4u) in the trivial case. The printed proof (repair pass) uses instead the paper's own P1.S4.R08(i)
  (sum_{1<=n<=Y} Lambda(n) <= 3Y for real Y >= 0; checked in tex/sections/P1_S4.tex, label res:P1.S4.R08), giving |psi| <= 6u.
  Both Lean names stay in the Lean line as the formal counterparts of this step.

Route exactly Lean's: theta = c0/32 (Lean's delta, renamed because delta_chi is taken), c = c0/64,
C_sh = 9 C_m + 48/c0 (Lean's K; renamed, K is the field), case theta W <= 1 trivial; case theta W >= 1 with
T = e^{theta W} in [2, u], ell(T) <= 3W, Perron (R17n) + contour (R17o) + numerical lemmas. Constant: Lean's
C = 14 + (2P + 22K + 2) 24 (64/c0)^4 rests on psi <= 2y; the printed C = 18 + 24 (64/c0)^4 (2P + 22 C_sh + 2) rests on P1.S4.R08(i)
(left side <= 9u <= 18 u e^{-cW}). Only the existence of C is used later (R20). Local renames: W -> \mathcal W, R -> \mathcal H.
Sketch vs Lean: agree.
Results used not in deps: **P1.S4.R08** (part (i)); editors: add it to the deps of P2.S2.R17p (Part I precedes Part II, order valid).

## P2.S2.R20  Theorem: short-interval prime theorem for an abstract L-family

Lean read:
- `GlobalTheory.Hk.ShortInt.trivialClass_shortInterval` and the whole file TrivialClassShortInterval.lean (283 lines): PROOF-READ
  (`sum_psi`, `exc_le`, `sum_est`, `sum_le_of_unique`, `err_le`).
- `GlobalTheory.T.exists_lam_zero_sum_shortInterval_ge`: STATEMENT-READ (an `exact` of the above, per the note).

Route and constants exactly Lean's: A = A9 + 1 = 47, c = min(1, c7/(2(A9+2)), c7 c9/(24 C7)), c' = c9/4; orthogonality; R17p at X and
X(1+h); one exceptional term bounded by hX(1 - Delta/2) via Bernoulli and log X >= 1; err_le. Delta of Lean renamed Delta_B;
local W, E renamed \mathcal W, \mathcal E (repair pass, W6).
Sketch vs Lean: agree. The remark printed after the theorem (axioms used: only |G| <= B, B >= 4, lambda >= 0, besides R17l and
R17p) is PROOF-READ from the Lean proof (`B_ge`, `card_le`, `lam_nonneg` are the only fields used).
Results used not in deps: none (A.2.9 cited in the remark only, for the literature).

## P2.S2.R22  Proposition: the ray-class family of Q(sqrt(-d)) -- SPLIT DELIVERED

The note says "Split REQUIRED" with tracing queue `GlobalTheory.Hk.rayCountTheta` (dom 38) and further sub-cones
`card_ray_le` (27), `RaySq.conv_real_char` (19). After reading the proof, the real lemmas are:

- **P2.S2.R22.L1** (lattice points and theta sums of a shifted binary form Q(v) = rho1 (v1 + theta1 + tau v2)^2 + rho2 (v2 + theta2)^2):
  (i) |#{Q <= y} - pi y/sqrt(rho1 rho2)| <= 10 sqrt y (rho1, rho2 >= 1, y >= 1); (ii) theta-sum bound.
  Lean root `GlobalTheory.Hk.qForm_count` (+ `GlobalTheory.Hk.theta_qForm`). Depends on nothing in the paper.
- **P2.S2.R22.L2** (ideals of a ray class are the values of such a form with rho1 rho2 = d M^4/4, rho1, rho2 >= 1, integer values >= 1).
  Lean root `GlobalTheory.Hk.RayForm.aRay_eq_ncard_qForm`. Depends on nothing in the paper.
- **P2.S2.R22.L3** (arithmetic: |Cl_M| <= 4dM^2; sum of Lambda_K over ideals of norm n <= 2 Lambda(n); the convolution (F6); the
  real-character inequalities (F7); trivial class + norm p prime gives p in N_{d,M}).
  Lean roots `GlobalTheory.Hk.card_ray_le`, `GlobalTheory.Hk.LamRay.lamRay_props`, `GlobalTheory.Hk.aRay_mul_log`,
  `GlobalTheory.Hk.RaySq.conv_real_char`. Depends on nothing in the paper.
- **P2.S2.R22** then assembles (F1)-(F7). Depends on R17a (definition of L-family), R22.L1-L3.

Lean read:
- `GlobalTheory.Hk.exists_lFam_ray` (ExistsLFamRay.lean 73-129): PROOF-READ; whole file read (`aRay_norm_zero`,
  `aRay_one_norm_one`, `aRay_norm_one_of_ne`, `card_ray_le`, `addChar_eq_one_or_neg_one`): PROOF-READ.
- `GlobalTheory.T.exists_lFam_normOne_of_mod_four_eq_three`: STATEMENT-READ (wrapper).
- Definitions read in full: `GlobalTheory.Hk.aRay`, `lamRay`, `idealsIn`, `lamIdeal`, `qForm`, `GlobalTheory.Mem.RayData`,
  `GlobalTheory.Mem.rayData` (construction, fields), `GlobalTheory.Mem.An.NormOne`, `GlobalTheory.Mem.An.normPrimes`.
- `GlobalTheory.Hk.rayCountTheta` (RayCountThetaFibreCount.lean 53-122): PROOF-READ; `rayCountTheta_fibre_count`,
  `rayCountTheta_fibre_tsum`: STATEMENT-READ (grouping lattice points by the value of Q).
- L1: `GlobalTheory.Hk.qForm_count`, `row_count`: PROOF-READ; `integral_ellipse_width`: STATEMENT-READ (area of the ellipse, computed
  in the text); `unimodal_sum_integral`: STATEMENT-READ (114 lines, sum vs integral of a unimodal function with error f(0)).
  `GlobalTheory.Hk.theta_qForm`, `tsum_prod_weight_approx`: PROOF-READ. `GlobalTheory.ShiftedTheta.shifted_theta_bound`,
  `poisson`, `exp_neg_le`, `exp_neg_mul_sq_le`, `hasSum_int_inv_sq`, `summable_shifted`: PROOF-READ (Poisson summation is
  Mathlib's `Complex.tsum_exp_neg_quadratic`; cited as Poisson summation, Stein-Shakarchi ch. 5).
- L2: `GlobalTheory.Hk.RayForm.aRay_eq_ncard_qForm` (183-344), `exists_qForm`, `comb_injective`, `exists_equiv`, `unit_eq_one`,
  `exists_basis_im`: PROOF-READ. `GlobalTheory.Mem.PartialZeta.gen_bij`, `cls_iff`, `lattice_bij`: PROOF-READ.
  `GlobalTheory.Mem.PartialZeta.abs_im_eq` (covolume of an ideal = N(J) covolume of O_K), `normSq_eq` (|x|^2 = N((x))),
  `GlobalTheory.plane_lattice_short_basis`, `GlobalTheory.ringOfIntegers_sqrt_neg_three_mod_four`,
  `GlobalTheory.Mem.ImagQuad.exists_imagQuad_integers`: STATEMENT-READ (standard facts; Lagrange-Gauss reduction is proved in the
  text in three lines).
- L3: `GlobalTheory.Hk.LamRay.lamRay_props`, `sum_lamIdeal_le`, `pow_prime_norm`, `normOne_span`, `exists_gen`: PROOF-READ.
  `GlobalTheory.Hk.aRay_mul_log`: PROOF-READ; `GlobalTheory.Hk.RayConv.sum_lamIdeal` (sum over divisors of Lambda_K = log N):
  STATEMENT-READ (standard). `GlobalTheory.Hk.RaySq.conv_real_char`, `conv_aRay`, `sum_aRay`, `chi_mul`, `chi_one`, `r_step`,
  `r_pow`, `geom_bounds`, `r_one`, `r_bounds`: PROOF-READ; `conv_eq`: STATEMENT-READ (the bijection (I,J) -> (IJ,J)).
  `GlobalTheory.Mem.RayNo.rayNo_bounds`: PROOF-READ (injection Cl_M -> Cl x O_K/q); `GlobalTheory.Mem.RayData.card_eq_rayNo`,
  `GlobalTheory.classNumber_le_four_mul_abs_discr`, `classNumber_le_abs_discr_of_finrank_eq_two`: PROOF-READ at the top level;
  `GlobalTheory.classNumber_le_sqrt_discr_mul_pow_pred` (h_K <= sqrt|D| (1 + log sqrt|D|)): STATEMENT-READ.

Routes different from Lean (equivalent, reported per the procedure):
1. Sum vs integral in L1(i): Lean proves error <= g(0) for a unimodal function (`unimodal_sum_integral`, not read); the paper
   proves the weaker 2 g(0) in a few lines (monotone on each side of 0). Repair pass: the row count is bounded by 2 z0 + 1 (the rows
   with |v2 + theta2| <= z0 lie in an interval of length 2 z0), so the total error is <= 7 sqrt(y) <= 10 sqrt(y).
2. h_K <= d: Lean (`classNumber_le_sqrt_discr_mul_pow_pred`, PROOF-READ at top level; `exists_ideal_in_class_of_norm_le_sqrt_discr`,
   `minkowski_const_le_one`: PROOF-READ) uses Mathlib's Minkowski bound (every class has an integral ideal of norm <= sqrt|D|),
   `ncard_ideal_absNorm_eq_le` (#ideals of norm n <= (zeta^2)(n) = tau(n); STATEMENT-READ) and `sum_zeta_pow_le`
   (sum <= X(1 + log X); STATEMENT-READ). Repair pass: the paper proves the class-norm bound (norm <= sqrt(d/3) <= sqrt d) by the
   two-dimensional reduction already used in L2 (so no citation of A.3.1 is needed in the proof; A.3.1 is mentioned as the
   general statement), proves #ideals of norm n <= tau(n) by factorising over the rational primes (at most two primes above p),
   and shows sum_{n<=w} tau(n) = sum_e floor(w/e) <= w(1 + log w). Same intermediate inequalities as Lean.
   |Cl_M| <= h_K M^2 via the standard exact sequence (Neukirch ch. VI sec. 1) instead of the archive's explicit injection. The
   paper gets |Cl_M| <= d M^2 (Lean: 4 d M^2); the statement needs only <= 4dM^2. The undefined chi_{-d} is gone.
3. The ray class group: the paper uses the standard ray class group mod M (no infinite places, K imaginary quadratic); its
   properties (multiplicativity, every class contains an integral ideal coprime to M, equality criterion
   (z)I = (y)J with y, z = 1 mod M) are exactly the fields `cls_mul`, `cls_surj`, `cls_eq` of `GlobalTheory.Mem.RayData`.
   The archive's construction `GlobalTheory.Mem.rayData` (via `RayCl.rcl`) was not unfolded beyond its fields.
4. Injectivity in L2 (generators): Lean's `gen_bij` is a bijection with pairs (ideal, unit = 1 mod M) and `unit_eq_one` shows
   the unit group factor is trivial (|u| = 1 vs |u - 1| >= M >= 3); the paper argues with O_K^x = {+-1} and -1 != 1 mod M.

Sketch vs Lean: the sketch is existential ("there is an L-family with B = 4dM^2 ..."), as is the Lean statement; the printed
proposition states the explicit family constructed in the Lean proof (stronger, implies the Lean statement). The Lean
predicate `NormOne d M p` is printed as membership in a set N_{d,M} defined in the notation paragraph (no Lean identifier
remains). Lean's NormOne conclusion needs only that idealsIn(1, p) is non-empty (printed as L3(v)).
(F4) constant: (3 pi/16) d^2 M^8 t <= (4dM^2)^10 t, as in Lean (`key`, `hpoly`).

Results used not in deps: **P2.S2.R17a** (the definition of an L-family) is used by R22 but is not in its `deps` (which list
only A.2.9); R17a precedes R22 in file order, so the order check is unaffected. Standard facts cited: Neukirch (ray class group,
exact sequence), Minkowski's bound, divisor-sum bound, Poisson summation (Stein-Shakarchi), Lagrange-Gauss reduction (proved).

New notation proposed to the editors (W6): Cl_M (ray class group mod M), [I] (its classes), Lambda_K (von Mangoldt function of
ideals), I(g,n) (ideals of class g and norm n), N_{d,M} (the set of "norms of pi = 1 mod M"), F_{d,M} (the ray-class family),
rho_1, rho_2, tau, theta_1, theta_2, Q, Theta_Q (shifted form and its theta sum).

## P2.S2.R23  Theorem: norm primes in short intervals

Lean read:
- `GlobalTheory.Hk.normPrimes_short_interval_lower` (NormPrimesImagQuadShortIntervalLowerBound.lean 98-148): PROOF-READ.
- `GlobalTheory.Hk.sum_lam_zero_le_card_normPrimes`, `GlobalTheory.Hk.sqrt_le_short_main`: PROOF-READ.
- `UpperTheory.T3.ShortNorm` (definition), `UpperTheory.T3.shortNorm`, `GlobalTheory.T.normPrimesImagQuad_short_interval_lower_bound`:
  STATEMENT-READ (definition and wrappers).
- `Chebyshev.psi_sub_theta_le_mul_sqrt`: Mathlib, not in the archive index; used as psi(Y) - theta(Y) <= C sqrt(Y). The paper
  (repair pass) derives it with C1 = 30 from P1.S4.R08(i) (theta(w) <= psi(w) <= 3w) and log Y <= 6 Y^{1/6}:
  3 sqrt Y + 3 Y^{1/3} log Y/log 2 <= (3 + 18/log 2) sqrt Y <= 28.97 sqrt Y. Lean's constant is existential, so C1 is free.
  Local K1 renamed C2 (K is the field). Lean line reordered: `UpperTheory.T3.shortNorm` (first lean_root) first.
  The statement now says that c <= 1 may be taken and that the hypotheses then force log X >= (log 4dM^2)^2 >= 1.
- `GlobalTheory.EX.NormPrimes`, `GlobalTheory.EX.LevelPrime`, `GlobalTheory.EX.ModRow` (definitions), `GlobalTheory.EX.normPrimes_and_levelPrime_unconditional`,
  `GlobalTheory.EX.levelPrime_unconditional`, `GlobalTheory.EX.normPrimes_unconditional`: PROOF-READ (top level).

Route and constants exactly Lean's: K1 = 8(C1 + 1)/e_R, c = min(c_R, 1/(2(1+A) + 2 + K1)), c' = e_R/8, A = A of R20.
Sketch vs Lean: the sketch and `UpperTheory.T3.ShortNorm` agree, and that is what is printed.
**Disagreement / placement (for the editors):** the unit's `lean_roots` also list `GlobalTheory.EX.NormPrimes`,
`GlobalTheory.EX.LevelPrime`, `GlobalTheory.EX.normPrimes_and_levelPrime_unconditional`, `GlobalTheory.EX.levelPrime_unconditional`,
`GlobalTheory.EX.ModRow` (census C18-R21, merged here). These are specialisations of the theorem at a point of scale x: they
quantify over `Scale`, `Ranks`, `RankVal`, `ModRow` and their proofs call `UpperTheory.T3.normPrimesN`, `UpperTheory.T3.levelPrimeN`,
`GlobalTheory.EX.rank_basic_bounds`, i.e. objects and results of later sections (scales and ranks are defined in the last section
of Part II; `normPrimesN` is a root of P2.S4.R02; `LevelPrime`, `levelPrime_unconditional` are roots of P6.S10.R07). Stating them
here would be a forward reference, so they are not printed in this chunk and not listed in its Lean line. `GlobalTheory.EX.NormPrimes`
and `GlobalTheory.EX.normPrimes_unconditional` appear in no other unit's lean_roots (grep of all results files): the editors should
attach them to P2.S4.R02 (which carries `UpperTheory.T3.normPrimesN`) or to the unit that defines ranks.
Results used not in deps: **P1.S4.R08** (part (i)); editors: add it to the deps of P2.S2.R23 (order valid).

---

## Build

After the repair pass: `python build_section.py sections/P2_S2_c.tex --name P2_S2_c`: OK, **17 pages**, 0 undefined control
sequences, 0 multiply defined labels; 27 undefined references, all to other chunks or Appendix A (R17a, R17b, R17c, R17f, R17g,
R17h, R17k, P1.S4.R08, A.2.9, A.3.1); 0 overfull boxes > 10pt (max 8pt). Planned length 13.1 pp; delivered 17 pp (limit 21); the
increase is the kernel proof in R17n and the class-number argument in R22.L3(i).

---

## REVIEW RESPONSES (review file tex/reviews/P2_S2_c.review.md)

1. [R17l, notation] FIXED. Constants now c_zf (R17g), c_ex (R17h), c_beta (R17k) as in chunk b; c0 = min(1/20, c_zf, c_ex),
   A9 = 46, c9 = min(c_beta, 1); statement says "One may take A9 = 46, the exponent of R17k"; Step 1 cites R17g(ii). Lean re-read:
   `ShortInt.zeros` (A from R17k) and `LFam.real_zero_far_from_one` (A = A_j + 1). R20 now states A = A9 + 1 = 47.
2. [R17m, notation] FIXED. C_f -> C_loc throughout (statement and proof); also K0 -> C_Lambda (W6, finding 9). Proof unchanged.
3. [R17n, W3 kernel] FIXED by the second option: the kernel bound (P2S2c-K) is now proved in the text following
   TruncatedPerronKernel.lean (`rect_right`, `rect_left`, `far_neg`, `far_pos`, `near`, `hbound`, `vbound`,
   `truncated_perron_kernel`, all re-read), with C_P = 2; Davenport is only a comparison remark; the residue theorem is cited to
   Ahlfors as in R17o. Statement constant C = 768. Lean line: `w`, `w_nonneg`, `sum_w`, `near_term` removed; kernel lemmas added;
   `harm` kept (used). Re-checked the far/near bookkeeping with C_P = 2: total <= 384 C_P (uL^2/T + L) = 768 (...).
4. [R17p, W3 Chebyshev 2y] FIXED by option (a): the trivial case cites P1.S4.R08(i) (sum Lambda <= 3u), |psi(u,chi)| <= 6u, left
   side <= 9u <= 18 u e^{-cW}; C = 18 + 24(64/c0)^4(2P + 22 C_sh + 2). Rosser-Schoenfeld removed. P1.S4.R08 to be added to deps.
5. [R22, W9 process] NOT FIXABLE BY THE WRITER (editors): the provisional labels res:P2.S2.R22.L1-L3 are kept; editors to assign
   blueprint ids (e.g. P2.S2.R21a-c, placed before R22), add P2.S2.R17a and the three lemmas to the deps of R22, re-run the order
   check. The lemmas depend on nothing earlier in the paper (L3(i) now refers to the reduction argument inside the proof of L2,
   which precedes it).
6. [R22, notation and citations] FIXED. (a) Notation paragraph now says Cl_M is written multiplicatively with neutral element
   [O_K]; L3(v) is stated for I([O_K], p); the end of the proof of R22 says 0 = [O_K] additively. (b) chi_{-d} removed: the bound
   #ideals of norm n <= tau(n) is now proved (factorisation over rational primes). (c) Minkowski's bound is no longer used in the
   proof: every class contains an integral ideal of norm <= sqrt(d/3) <= sqrt d by the 2-dimensional reduction of the proof of
   L2; A.3.1 is mentioned only as the general statement used by the formalization (editors may still confirm A.3.1). (d) L1(ii)
   now writes e^{-pi^2 z^2/s} <= 2s^2/(pi^4 z^4) <= 2s^2/(pi^4 z^2) explicitly (displayed).
7. [R23, W3 Chebyshev] FIXED. Cites P1.S4.R08(i) (theta <= psi <= 3w); C1 = 30 (3 + 18/log 2 <= 29); nothing else changes.
   Lean line reordered (`UpperTheory.T3.shortNorm` first, `ShortNorm` second). Statement adds: c <= 1 may be taken, and the
   hypotheses then force log X >= (log 4dM^2)^2 >= 1. P1.S4.R08 to be added to deps.
8. [R23, coverage of C18-R21 roots] NOT FIXABLE BY THE WRITER (editors): agree with the referee; `GlobalTheory.EX.NormPrimes` and
   `GlobalTheory.EX.normPrimes_unconditional` to be re-homed (P2.S4.R02 or a corollary after ranks are defined), the C18-R21
   roots to be dropped from R23's lean_roots (`LevelPrime`, `levelPrime_unconditional` already in P6.S10.R07). Text unchanged.
9. [all, W6 reserved letters] FIXED as far as the writer can: L2 x, x0, x' -> w, w0, w'; epsilon_0 written out (w' = +-w);
   f1, f2 -> beta1, beta2; integer k -> l. L1 epsilon(s,theta), epsilon_k, epsilon' -> varpi(s,theta), varpi_1(v2), varpi_2;
   Poisson indices m, n -> l, z; row index k -> v2 (N(v2)), R -> z0, n0, k0 removed, P -> V_+. R17n near index k -> l; R17n kernel
   abscissae use sigma', sigma_1, sigma_2. Lambda_K: P^k -> P^l (also L3(ii)). L3(iv) r(C) -> Sigma_chi(C). R20 E, W ->
   \mathcal E, \mathcal W. R17p W, R, K -> \mathcal W, \mathcal H, C_sh. R17m K0 -> C_Lambda. R23 K1 -> C2, k -> l. R17o
   rectangle R -> \mathcal R; also x -> y, f -> h, F_1 -> \widetilde F (F_1 could be read as F_chi at chi = 1). Notation paragraph
   N(x) -> N(w). Remaining (dispensation requested from the editors): n, t, u (from the blueprint sketches), d (the prime d,
   same meaning as C.2), C_m (a subscript tag), fraktur a, b, e (ideals).
10. [R22.L1 / R23, build] FIXED: the inequalities are displayed (L1(ii), L3(iv), R17n kernel, R17p trivial case, R23); build has 0
   overfull boxes > 10pt (max 8pt).
11. [R17n, bookkeeping remark] FIXED: a remark after the proof states that the formalization organises the near terms through a
   weight function (constant 480 times its kernel constant) and that the printed bookkeeping gives another absolute constant.


---

## REVIEW 2 (PASS 3)

Second proof-level read (Stage B) of `P2_S2_c.tex` across all 11 numbered results (`P2.S2.R17l`, `R17m`, `R17n`, `R17o`, `R17p`, `R20`, `R22.L1`, `R22.L2`, `R22.L3`, `R22`, `R23`), with batch verification of all 123 `\Lean{...}` declarations and full verification of all 21 `\cref` targets against `label_index.tsv` and `P1_S4.tex`, `P2_S2_b.tex`, `P15_S2.tex`, `P15_S3.tex`. Zero `\LeanRef{...}` pointers appear in `P2_S2_c.tex`.

### Lean declarations read in Review 2

- **Definitions (PROOF-READ / DEFINITION-READ)**:
  - `GlobalTheory.Hk.LFam`, `LFam.aChi`, `LFam.lamChi`, `LFam.res`, `LFam.mel`, `LFam.F`, `LFam.psi`, `LFam.ell`, `LFam.ExcZ`, `LFam.two_lt_ell`, `LFam.half_lt_re_of_region` (`LamIdealOfNotPrimePow.lean:12-88`)
  - `GlobalTheory.Hk.qForm`, `aRay`, `lamRay`, `lamIdeal`, `idealsIn` (`LamIdealOfNotPrimePow.lean:94-138`)
  - `GlobalTheory.Mem.RayData`, `GlobalTheory.Mem.rayData` (`NonemptyRayDataOfNeZero.lean:176-212`)
  - `GlobalTheory.Mem.An.NormOne`, `GlobalTheory.Mem.An.normPrimes` (`RayPrimes.lean:40-47`)
  - `UpperTheory.T3.ShortNorm` (`ShortNorm.lean:8-12`)
- **P2.S2.R17l**: `GlobalTheory.Hk.ShortInt.zeros` (PROOF-READ), `GlobalTheory.Hk.ShortInt.one_le_ell` (PROOF-READ).
- **P2.S2.R17m**: `GlobalTheory.Hk.LogDerivHalf.logDeriv_sub_exceptional_le` (PROOF-READ), `one_le_ell`, `ell_le`, `order_eq_one`, `norm_lamChi_le`, `exists_bound_LSeries`, `norm_one_div_le`, `sum_le_of_card_le_one` (all PROOF-READ).
- **P2.S2.R17n**: `GlobalTheory.PerronCoeff.truncated_perron_of_le_two_vonMangoldt` (PROOF-READ), `GlobalTheory.PerronPsi.kernel_bound`, `interchange`, `harm`, `sum_w`, `half_le_log`, `far_term` (all PROOF-READ), `GlobalTheory.PerronKernel.truncated_perron_kernel`, `vbound`, `hbound`, `rect_right`, `far_pos`, `near` (all PROOF-READ); `rect_left`, `far_neg`, `PerronPsi.zeta_bound` (STATEMENT-READ).
- **P2.S2.R17o**: `GlobalTheory.Hk.PsiExc.contour` (PROOF-READ), `shift`, `norm_lamChi_le`, `one_le_ell`, `ell_mono`, `norm_term_le`, `norm_sum_le_of_card`, `exists_line`, `logDeriv_simple` (all PROOF-READ); `GlobalTheory.ResRect.residue_rectangle` (STATEMENT-READ).
- **P2.S2.R17p**: `GlobalTheory.Hk.PsiExc.psi_exceptional` (PROOF-READ), `norm_psi_le`, `pow_four_mul_exp_le`, `const_le`, `rpow_le`, `total_le` (all PROOF-READ); `GlobalTheory.T.rayClassFamily_psi_with_exceptional_zero`, `GlobalTheory.Mem.An.sum_vonMangoldt_le_two_mul` (STATEMENT-READ).
- **P2.S2.R20**: `GlobalTheory.Hk.ShortInt.trivialClass_shortInterval` (PROOF-READ), `sum_psi`, `exc_le`, `sum_est`, `sum_le_of_unique`, `err_le` (all PROOF-READ); `GlobalTheory.T.exists_lam_zero_sum_shortInterval_ge` (STATEMENT-READ).
- **P2.S2.R22.L1**: `GlobalTheory.Hk.qForm_count`, `theta_qForm`, `GlobalTheory.ShiftedTheta.shifted_theta_bound` (all PROOF-READ); remaining `\Lean` helpers (`row_count`, `unimodal_sum_integral`, `integral_ellipse_width`, `tsum_prod_weight_approx`, `poisson`, `exp_neg_le`, `GlobalTheory.T.abs_ncard_qForm_le_sub_pi_div_sqrt_mul_le_ten_sqrt`, `GlobalTheory.T.summable_and_abs_tsum_exp_neg_qForm_sub_le`) (STATEMENT-READ).
- **P2.S2.R22.L2**: `GlobalTheory.Hk.RayForm.aRay_eq_ncard_qForm`, `exists_qForm`, `unit_eq_one`, `GlobalTheory.Mem.PartialZeta.gen_bij` (all PROOF-READ); remaining `\Lean` helpers (`GlobalTheory.T.rayClassIdealCount_eq_ncard_shiftedBinaryForm`, `comb_injective`, `exists_equiv`, `exists_basis_im`, `cls_iff`, `lattice_bij`, `abs_im_eq`, `normSq_eq`, `plane_lattice_short_basis`, `ringOfIntegers_sqrt_neg_three_mod_four`) (STATEMENT-READ).
- **P2.S2.R22.L3**: `GlobalTheory.Hk.card_ray_le`, `GlobalTheory.Mem.RayNo.rayNo_bounds`, `GlobalTheory.classNumber_le_four_mul_abs_discr`, `GlobalTheory.Hk.LamRay.lamRay_props`, `sum_lamIdeal_le`, `normOne_span`, `GlobalTheory.Hk.aRay_mul_log`, `GlobalTheory.Hk.RaySq.conv_real_char`, `r_bounds` (all PROOF-READ); remaining `\Lean` helpers (STATEMENT-READ).
- **P2.S2.R22**: `GlobalTheory.Hk.exists_lFam_ray`, `GlobalTheory.Hk.rayCountTheta` (PROOF-READ); `GlobalTheory.T.exists_lFam_normOne_of_mod_four_eq_three`, `rayCountTheta_fibre_count`, `rayCountTheta_fibre_tsum`, `aRay_norm_zero`, `aRay_one_norm_one`, `aRay_norm_one_of_ne`, `addChar_eq_one_or_neg_one`, `exists_imagQuad_integers` (STATEMENT-READ).
- **P2.S2.R23**: `GlobalTheory.Hk.normPrimes_short_interval_lower`, `sum_lam_zero_le_card_normPrimes`, `sqrt_le_short_main`, `UpperTheory.T3.shortNorm` (all PROOF-READ); `GlobalTheory.T.normPrimesImagQuad_short_interval_lower_bound` (STATEMENT-READ); Mathlib `Chebyshev.psi_sub_theta_le_mul_sqrt` confirmed called at line 100 of `NormPrimesImagQuadShortIntervalLowerBound.lean` (not in archive index).

### Repairs made in Review 2 (all minor; 0 blockers, 0 majors, 0 statement changes)

1. `res:P2.S2.R17n` (line 107): clarified `(b) gives` to `(a) and (b) give` for the case $T\abs{\log y} > 1$ (covering both $0<y<1$ and $y>1$).
2. `res:P2.S2.R17n` (line 117): changed `the left-hand side $\Delta$ of the lemma` to `the difference $\Delta$ on the left-hand side of the lemma` since the left-hand side of the lemma is $\abs\Delta$.
3. Notation paragraph before `res:P2.S2.R22.L2` (line 287): restricted `$N(w\cO_K)=\abs w^2$ for $w\in\cO_K$` to `$w\in\cO_K\setminus\{0\}$` (since $0\cO_K$ is not a non-zero ideal).
4. `res:P2.S2.R22.L3` (line 339): sharpened `\cref{res:A.3.1}` to `\cref{res:A.3.1}\,(c)` for Minkowski's ideal-norm bound.
5. `res:P2.S2.R22.L3` (line 353): made the convention `(with $0^0=1$)` explicit in $\sum_{i=0}^e w_0^i \ge 0$ and $\sum_{i=0}^{2e} w_0^i \ge 1$ for $w_0 \in \{0, 1, -1\}$.

### Build verification (Review 2)

`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P2_S2_c.tex" --name P2_S2_c_rev2`:
`OK P2_S2_c_rev2 pages=17`, `0` undefined control sequences, `0` multiply defined labels, `0` `"Missing character"` lines in `main.log`, `0` overfull boxes `> 10pt` (max `9pt`), `0` non-ASCII characters in `P2_S2_c.tex`.
