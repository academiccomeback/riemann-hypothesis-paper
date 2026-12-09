# Referee report: P8_S6_c (unit P8.S6.R11, Counting theorem, with lemmas L1 to L13)

Files reviewed: `E:/Riemann Hypothesis/paper/tex/sections/P8_S6_c.tex`, `E:/Riemann Hypothesis/paper/tex/sections/P8_S6_c.evidence.md`.
Build of the draft (`--name P8_S6_c_ref`): OK, 21 pages, 0 undefined control sequences, 12 undefined references (other sections), 0 overfull boxes.

## Overall verdict for the unit P8.S6.R11: major

The main theorem and the counting proposition L13 state what the formalization proves (checked against
`GlobalTheory.CountConstants.count_constants_of_siegelWeil`, `Formalism.MainNotions.S.CountE.CountIdempotentsClass`,
`Formalism.MainNotions.PlaceDegreeData.HidaSetting`, `...CountData`, `GlobalTheory.CountBridge.count_unbundled`,
`GlobalTheory.IndefiniteRowSideFullHecke.LatticeCountingTheorem.CountingTheorem`, `GlobalTheory.Count.CountHyp`,
`GlobalTheory.CountSum.countingTheorem_of_finite_of_bounds`), and the main line of the proof (kernel expansion, identity term,
near/far/deep split, reduction-theory measure bounds, numerics) is on the page and follows the Lean. The constants
(1/16, 8*10^14(C_g+4), C_K, kappa, dens, tau_*, eps_N, the exponents of L9 to L12, the record c30) were checked one by one
against the definitions (`kerC`, `kapBd`, `dens`, `dimN`, `layerProd`, `tauStar`, `epN`, `bigX`, `radRh`, `stepBe`,
`latFactor`, `decE`, `decHS`, `volU`, `sphV`, `rankFac`, `massRatioRightSide`, `CountingConstants`). Key computations redone:
R(n) = 2^{nf}U_{n-1}^f/(m(E,n)U_n^f); rho(M) = U_M^f R(M)/U_{M-1}^f; the rd-exponent bookkeeping of kappa in L8
(it matches -f dim N_j/2); h_0 eps_N^2/16 = 50(C_g+4)n^3 f log(b rd_E); the final numerics of L13; the shell sum of L2(b).
Four major and twelve minor findings, no blocker.

## Findings

### M1 (major) Missing hypothesis: the unramified CM condition (L1 (D1), hence the theorem)
Lean: `AutInst.cm : Formalism.BasicNotions.CMData F E`, whose field `cmUnram : IsCMUnram E` says E totally complex, star =
complex conjugation under every embedding, and for every maximal P of O_E some theta in O_E has theta - star(theta) not in P,
i.e. E/F is unramified at every finite prime. It is used essentially: `absoluteVolume_of_volumeStep` calls
`rank_two_definite_unimodular_hermitian_class_bound I0.E I0.cm.cmUnram`; `GlobalTheory.FlagMeas.sameKindIsometric` and
`GlobalTheory.VolInvariant.volumeInvariant` use it; `nearModerate` feeds `B.I.cm.cmUnram` to `ConstantBound`; the local densities
of L6 Step 2 are those of the unramified case. The draft writes only "A CM extension E/F with complex conjugation c" (other
sections of the paper treat "the unramified CM condition" as a separate requirement).
Fix: state the CM datum in full in (D1), including unramifiedness at all finite primes.

### M2 (major) L12(a): hypothesis differs from the Lean and the proof uses objects it does not construct
Lean `GlobalTheory.T.deepPoint_bound_cuspidalIsometricIntertwinerFamily` / `DeepFamilyGap.deep_bound_family` assume
`IsReps B (T i) (Fr i)`: for every P and every u in V_P a continuous representative Fr_i(u) of T_i u, right invariant under
K_f(g), and differentiable along Lie(G_inf) with derivative Fr_i(dAct E u) (`GlobalTheory.Deep.IsReps`). The draft assumes
only "continuous representatives F_i of T_i w", while its proof works with F_i^u for all u in V_P and differentiates them.
The existence of such systems for intertwiners whose images are fixed by R(1,K_f(g)) is
`GlobalTheory.T.exists_continuousRowRepresentatives_lowestKType` (proof `GlobalTheory.SmoothRepsType.repsExist`, 51 lines,
dom 21), used in (b) and (c) (`rows_finiteDimensional` line 294, `deep_kernel_bound_of_ptBound` line 36) and never mentioned.
Fix: state (a) with the representative system of the Lean; in (b) and (c) quote the existence theorem; record its proof in
the Ledger.

### M3 (major) L12(b),(c): real arguments behind kind-(c) pointers
(1) "the images of the T_i are cuspidal and fixed by R(1,K_f(g)) (... formalized as
`T.idempotent_intertwiner_images_cuspidal_of_level`)": the proof (`Dec.CuspAllKType.cusp_all` -> `RowCuspKType.row_isCuspFn`)
uses the vanishing of the integrals of the discrete-series coefficient phi along real unipotent radicals
(`T.realUnipotent_integral_discreteSeries_vanish`), the cuspidality of R(phi_e)-fixed vectors of moderate growth
(`T.cuspidal_of_convolution_fixed_moderate_growth`), and irreducibility of pi_inf to pass from w to all u. Not routine.
(2) "the uniform bound C varsigma-bar^{-2N} for a single normalised lowest-K-type form (formalized as
`EvalBound.exists_contRep_bound_of_isKTypeOf`)": proof by a smooth compactly supported average a with pi(a)w = w
(`StepAverage.exists_smooth_average_of_isKTypeOf`, 70 lines) and the evaluation bound for R(a)-fixed vectors
(`SmoothGrowth.convolutionSmoothL2`, 109 lines, dom 44). Not routine.
The evidence lists both as routine (items 71, 73). Fix: say what is proved and by which method, and file them as Ledger
entries with these entry points.

### M4 (major) L7(a): wrong pointers
`\LeanRef{GlobalTheory.FlagMeas.SameKindIsometric}` and `\LeanRef{GlobalTheory.FlagMeas.VolumeInvariant}` are `def ... : Prop`
(statements, `SameKindIsometric.lean:17-26, 45-50`), not proofs. The proving declarations are
`GlobalTheory.FlagMeas.sameKindIsometric` (Hasse principle and Landherr for unramified E/F) and
`GlobalTheory.VolInvariant.volumeInvariant`, whose proof also needs that two self-dual lattices of isometric spaces are carried
to each other by a finite adelic point (`T.exists_finiteAdelicPoint_lattice_eq_selfDual`, the one-genus statement for
unramified E/F) before comparing gauge volumes (`T.gaugeVolume_eq_of_semilinear_isometry_genus`); the draft's sentence omits
the genus step. Fix: replace the pointers and add the genus step.

### m1 (minor) Theorem, hypothesis (SW) not in the exact form of the Lean
`SiegelDensities` requires Phi_inf continuous, rapidly decreasing AND smooth with compact support (`IsSmoothCc` includes
`HasCompactSupport`), and quantifies over every additive character psi (`AllSome (IsCharAF F)`), every self-dual measure, and
asserts (via `AllSome`, = "exists and for all") that a Haar measure and a fundamental domain exist. The draft says "smooth and
rapidly decreasing" and "self-dual measures of a fixed additive character". Fix: state the Lean form.

### m2 (minor) Theorem (a): finiteness and the totality of finrank
The first root concludes only |Dcount - Dstar| <= ...; Dcount is `Module.finrank`, which is 0 on an infinite-dimensional space.
The draft's "the space is finite-dimensional" is proved by L13 (from `CountingTheorem`, whose `.1` is `FiniteDimensional`),
so the statement is correct, but the evidence does not record this strengthening. Fix: record it in the evidence and say
it in the proof of (a).

### m3 (minor) L2: undefined p,q and division by zero
"with q_v = min(p,q)": no signature is assumed in L2; Lean `rkR (eps v)`. For q_v = 0 the bound
exp(-(h/8)min(2d_op^2, d_op/sqrt(q_v))) is undefined in ordinary mathematics; Lean reads it as 1 (sqrt 0 = 0, x/0 = 0), and
L5(b) uses that case. Fix: define q_v from eps_v and state the convention.

### m4 (minor) L4: q = 0 case of "the decay hypothesis of L2 holds"
L3 is stated only for q_0 >= 1, so the proof "the rest is L3" does not cover q = 0 (trivial by m3's convention). Fix: one sentence.

### m5 (minor) L5
(a) adds "g_0 prime"; `Dec.NearUnip` needs only an integer g_0 > 4n with g_0 O_E radical. (b) The formalization applies L2 with
h = 0 (`hloc : LocDec B 0`, `hbig : HBig B 32 0`), not "trivially since q_v = 0"; and the case mu(F) = infinity is not
addressed (then integrability forces e(1) = 0). Fix accordingly, with the convention 0*infinity = 0 in (D5).

### m6 (minor) L3: off-by-one in the minor bound
The draft sets V_l = sum_{a >= l > b}|Y_ab|^2 and sums sum_{l=b+1}^{a}(lambda_{l-1}-lambda_l+1); the second derivative of the
l x l leading minor is sum_{b <= l < a}|Y_ab|^2 (Lean `minor_bound`: 0-based `l <= a, b < l`), and the weight sum is
sum_{l=b}^{a-1}(lambda_l - lambda_{l+1} + 1) >= lambda_b - lambda_a. The final inequality is right. Fix the indices.

### m7 (minor) L7(b): "in particular 0 < vol(F) < infinity" is asserted without argument
Fix: one sentence (gauges positive, mu_f(K_f) finite, translates of F cover G(A)).

### m8 (minor) L10
"The idea, which we have not checked against every step of the formal proof, ..." is a hedge of the kind W3 forbids
(the honest content is that the sentence is a heuristic and the proofs are Ledger (iii)); the threshold n_1 must also give
log n >= 15 (Lean `max n1 (3^15)`); in the bound Pi(tau;1+12delta/t)Pi(tau;id) <= 2 the arguments t satisfy t < 1, not t <= 1/2
(tau_i/tau_k can be close to 1); the Lean bound is via (1+12delta/t)t = t+12delta <= e^{12delta}. Fix.

### m9 (minor) L12, numerics of the deep region
"using n^19 <= b^2" is not justified; it follows from the gap: h_0 <= |lambda_v(i)-lambda_v(i')| <= 2b^2 for i,i' of different
signs (q >= 1), as recorded in `Dec.countHyp_numerics`. Fix.

### m10 (minor) L13, case q = 0
L5(b) needs g_0 O_E radical; this follows from complete splitting (`SplitRadical.isRadical_span_of_ncard_primesOver`), not said
there. Fix.

### m11 (minor) L6 statement
"... and A with A*JA = J' and y_0*JA = 0, of signature (p-1,q) ..." attaches the signature to A; the signature is that of the
datum J'; J' is transported to E by the field isomorphism (Lean `A^H J A = J'.map e`); the identity is in [0,infinity]
(`ENNReal`). Fix the wording.

### m12 (minor) Notation and Lean names (W6, W7, W11)
The opening paragraph claims that no letter of C.1 is reused, but d (the distance d(g), d_v, d_op), a,b (indices of L3), m
(m := min(1/2,tau_*) in L12(b)), x (x=(1,g) in L4) are reused, and lambda_v is used in L6 Step 2 for the archimedean
frequencies of the character while it denotes the Harish-Chandra parameter in (D4); "every logarithm is taken of a number >= 1"
is false for log log rd_E and log log b. Remark res:P8.S6.R11.forms has Lean identifiers in running text and says "The Lean
statement". Fix: rename (d -> sans-serif d, indices i<i', m -> varsigma_0, x -> (y_1,y_2), lambda_v -> vartheta_v, q_u -> N_u),
correct the two claims, move the Lean names of the remark to a Lean line.

## Per-unit verdicts
- res:P8.S6.R11 (with L1 to L13, remarks): major (M1 to M4, m1 to m12). Statement of the theorem: correct modulo M1 and m1.
- L1: major (M1). L2: minor (m3). L3: minor (m6). L4: minor (m4). L5: minor (m5). L6: minor (m11, m12). L7: major (M4), minor (m7).
- L8: correct (outline plus Ledger (ii), checked against `FlagMeasureBound`, `kapBd`, `dens`). L9: correct (`ConstantBound`,
  `NonzeroFlagBound`). L10: minor (m8). L11: correct (`FarBound`, `FarModerate`, threshold 8). L12: major (M2, M3), minor (m9).
- L13: minor (m10). Theorem: minor (m1, m2) besides M1. Ledger: entries (i) to (vii) justified (real arguments, entry points
  exist); two entries missing (M2, M3).

## Rules
W1-W5: origin marks, labels and Lean lines present; file order respected (one unit). W3: the hedge of m8. W6/W7/W11: m12.
W10: no em dashes; British spelling. Density: no textbook re-derivation to cut; L8 and L12(a) are outlines resting on Ledger
entries, acceptable for a 25-page unit since every key step and intermediate statement is printed.

## Repair (done by the referee)
All findings repaired in `P8_S6_c.tex` (details in the section REVIEW RESPONSES of the evidence file). m12 only in part:
the bound letters k, t, u, r, j, s (element of K_v, real variable, vectors or finite places, radii, indices, sign) were kept and
declared as bound variables in the opening paragraph instead of being renamed. The (F2) method sentence of L12 is INFERRED from
the structure of `exists_contRep_bound_of_isKTypeOf` (body read) and the statement of `SmoothGrowth.convolutionSmoothL2` (body
not read); it sits under Ledger (viii). Harness after repair (`--name P8_S6_c`): OK, 23 pages, 0 undefined control sequences,
13 undefined references (all to other sections), 0 overfull boxes.
