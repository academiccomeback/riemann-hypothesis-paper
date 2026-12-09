# Evidence for chunk P6_S9_a (units P6.S9.R01, P6.S9.R02)

Output: `paper/tex/sections/P6_S9_a.tex`. Compiled with `build_section.py ... --name P6_S9_a`: OK, **10 pages**,
0 undefined control sequences, 15 undefined references (other chunks; expected), 3 overfull boxes > 10pt (all in
`\Lean` lines; cosmetic).

Extra numbered items written by this chunk (for the editors): lemmas `res:P6.S9.R01.L1` (stabilisers),
`res:P6.S9.R01.L2` (representatives trivial at p), `res:P6.S9.R01.L3` (invariance and positivity),
`res:P6.S9.R01.L4` (p-adic size of the terms), remark `res:P6.S9.R01.ledger` (Ledger), lemma `res:P6.S9.R02.L1`
(discriminant letters), remark `res:P6.S9.R02.rem` (archimedean companion ArchSt, with its own Ledger sentence).

Notation choices (C.1 fixed letters avoided): ranks `\mathsf a, \mathsf d` (as in Section 7 (N5)), generic rank
`\mathsf R`, terms `\vartheta(g,h;\Sigma)` (Lean `Pair.term`), class-sum coordinates `\theta(h;\Sigma)` (`Pair.coord`),
squares `s(h)` (`Pair.sq`), integral elements `\kappa`, elements of J `\kappa_1`, unit scalars `\varkappa`,
exponents `\mathrm e_p` (the sketch's `e_p` of R01 and `\delta_p` of R02 are the same numbers; `\delta` is taken by the
twelfth root), `\Pi_N = 8^{4fN}(8fN)!`, basis `\beta`, places `\mathfrak w`, the bound of R02 `\mathcal I`,
`\operatorname{disc}E` for the discriminant (d is fixed), p-adic size classes `\mathfrak B_p(\varrho)` (Lean `NormVal.Bd`).
The definition of definite theta pairs is taken from Section 7, (N5) (P6_S7_a.tex, not a numbered result), with the
axioms actually used listed as (W1), (W2) and the four inputs (I1)-(I4).

---------------------------------------------------------------------------------------------------------------------

## P6.S9.R01 (theorem; Origin F; Ready C)

### Lean declarations read
- `GlobalTheory.T.definiteThetaPairNorm_padicValuation_bound` — STATEMENT-READ (2-line wrapper of the next).
- `GlobalTheory.NormVal.norm_mem_and_le` — PROOF-READ (82 lines; the proof of the theorem follows it: exponents v, c, e;
  `hgam` = L1; `hcoord` = Step 1; `hsqb` = Step 2; `hfin` = Step 3; final rpow comparison).
- `GlobalTheory.NormVal.{Bd, Bd.zero, Bd.add, Bd.mul, Bd.mono, Bd.conj, conj_mem, conjQ, Bd.inv_nat, order_dvd, lamC_of_mem}`
  — PROOF-READ (ultrametric calculus = the paragraph "p-adic sizes").
- `GlobalTheory.NormSum.{ratG, intG, Cls, gam, mem_ratG, mem_intG, Pair, Pair.term, Pair.coord, Pair.sq, Pair.norm,
  Pair.Small, GoodLevel, SplitIn, Letters, Inp, Pres, Tup, minorPol, Pair.level_pos, Pair.eqv}` — read in full (statement pass).
- `GlobalTheory.T.unitaryRationalConjIntersectionCard_dvd_invariant` (wrapper) and
  `GlobalTheory.StabOrder.gam_ne_zero_dvd_invariant` — PROOF-READ; with `finite_stab`, `exists_faithful`,
  `norm_entry_le`, `exists_int_denominator`, `exists_int_smul_mem`, `finrank_host` — PROOF-READ. (L1)
- `GlobalTheory.card_finite_subgroup_GL_int_dvd` — PROOF-READ at top level (Minkowski reduction mod a prime q >= 3 with
  a p-adic valuation comparison); the paper cites A.3.5 instead and derives `M(n) | 8^n (2n)!` (computation in L1).
- `GlobalTheory.T.Lt_eq_iff_inv_mul_mem_intG_and_transport`, `GlobalTheory.NormSum.mem_ratG_intG` — STATEMENT-READ by use
  (the lattice `Lt g` of an adelic point; the paper defines `L_g` directly and proves the needed facts).
- `GlobalTheory.T.exists_unitaryClass_rep_trivial_at_cm` (wrapper), `GlobalTheory.NormSum.exists_rep_trivial_at` —
  PROOF-READ (24 lines: `exists_rat` (weak approximation-type construction at p), `exists_int`, `zero_at`);
  `RepAt.exists_rat` (86 lines) and `RepAt.exists_int` — STATEMENT-READ (+ first lines). (L2; the paper cites weak
  approximation for unitary groups, A.4.4, a different but equivalent route.)
- `Formalism.MainNotions.StandardLatticesGL3.{TrivAt, ZeroAt, IntG, OhE, GA, AE, IsRat, oddRep, oddEq, WeilO, TT, oddE0,
  LocForm, admG1, Crv, HeckeU}` — read in full (statement pass). `TrivAt p g` = "component of g at p is 1" (INFERRED
  from the definition of `ZeroAt`: for all k there is m prime to p with m(g_ij - delta_ij) in p^k O-hat; checked by hand).
- `GlobalTheory.T.definiteThetaPair_terms_norms_independent_representatives` (wrapper), `GlobalTheory.NormSum.RepInv.rep_indep`
  — PROOF-READ; `term_inv`, `sq_inv`, `jet_rat_left`, `om_rat_right`, `applyAt0_sum`, `exists_exp`, `map_emb_unitary`,
  `det_map_emb`, `norm_emb_det`, `test_mem` — PROOF-READ. (L3)
- `GlobalTheory.T.applyAtOrigin_minorProduct_linear` — STATEMENT-READ; the two minor identities are proved in the paper
  directly (right multiplication: chain rule + minors times det; left unitary multiplication: P6.S2.R07.L1 +
  Cauchy-Binet + unitarity of compound matrices). Own proof; Lean proof body not read.
- `GlobalTheory.T.padicValuation_thetaKernelJet_bound` (wrapper), `GlobalTheory.NormSum.Term.term_bound` — PROOF-READ;
  `Term.{Bd, Bd.*, bd_applyAt0, bd_coord, minorZ, map_minorZ, minorZ_homogeneous, iteratedFDeriv_comb, rpow_collect,
  norm_natCast_inv}` — PROOF-READ. Also `GlobalTheory.NormSum.CoordBound.term_bound_of_jets` (same proof with the
  local hypothesis "p | Q => split") — PROOF-READ. (L4; L4 is stated with that local hypothesis.)
- `GlobalTheory.T.kernelAtPrime_eq_sum_torsionTranslates` (wrapper), `GlobalTheory.NormSum.kernel_eq_sum_translates` —
  statement read in full, proof body read (65 lines) but its inputs NOT read: input (I3). STATEMENT-READ.
- `GlobalTheory.T.jets_torsion_translates_cm_theta_product` (wrapper), `GlobalTheory.ProductJets.jets_translate_product`
  — PROOF-READ at top level (34 lines: coordinates of s in the basis, `U_pullB`, `algLe_iteratedFDeriv_prod`,
  `algLe_coord`); `GlobalTheory.T.torsionTranslate_theta_jets_denominator_bound` = `GlobalTheory.TorsionJets.jet_translate_le`
  — STATEMENT-READ (dom 109; dominator children listed). Input (I4).
- `GlobalTheory.T.derivationDenominators_and_hostField_sizes` (wrapper), `GlobalTheory.NormSum.letters_and_sizes` —
  PROOF-READ (used for |T| = f).
- `GlobalTheory.NormSum.inp_all`, `GlobalTheory.T.cmThetaNormBoundHypotheses_satisfied` — PROOF-READ (assembly of 22
  field theorems); the field theorems are STATEMENT-READ by name only, except `exists_rep_trivial_at` (L2) and
  `OddRank.exact_equivariance` (3 lines, = `oddEq_of_mem`; body of `oddEq_of_mem` not read).
- `Formalism.MainNotions.TaylorLogMetric.{VC, embV, coordV, Idx, taylor, embT, U, Hf, La, YYl, homL, hYY, tor0, Tor, lamOf,
  fF, lamC, Qbar, IsCurveIdeal, IsDiscriminantTwelfthRootOfIdealLattice, area, Iop, ThSp, Th, normSq, pull, LocBasis,
  Orthonormal}`, `Formalism.MainNotions.GL3Theta.{applyAt0, IsTwoTorsionPointUnkilled, th0}`,
  `Formalism.MainNotions.StandardLatticesGL3.{coordB, pullB, LaB, OnB, Wd, wdPh}` — read in full (statement pass).

### STATEMENT PASS (Ready C)
`D : D7` = the point (host E, K, d, f = `fF D` = `D.R.f`, real places `D.what₂.Tau` with |Tau| = f, embeddings `embT`).
`Inp D` = the CM-theta inputs (22 fields), discharged for all D by `inp_all`; the printed theorem therefore has no such
hypothesis, and the proof uses exactly (I1)-(I4) and L2 (Ledger remark). `Letters D S dl` = (L1) dl vanishes off S,
dl >= 0, (L2) sum dl(l) log l <= log rd_E, (L3) coordinate vectors are combinations of sigma(y), y in YYl(std,std),
with coefficients of p-adic size <= p^{dl(p)} (all p, lambda, a, d, coordinate). `Crv D ⊤ δ` = O_K is a curve ideal
and delta^12 = Delta(phi_0(O_K)) (twelfth root, P6.S2.R03 (a)); `IsTwoTorsionPointUnkilled` = admissible two-torsion
point (P6.S2.R03.rem). `GoodLevel D Q` = Q > 0 and every prime divisor p of Q has `SplitIn D p` = (p = 2 or
jacobiSym(-d, p) = 1), i.e. p = 2 or p splits in K (for odd p != d; for p = d the symbol is 0). `Pair D ⊤ δ t0 Q` =
definite theta pair of level Q (Section 7 (N5)); fields used: a <= d, d even, `W : WeilO` (axioms maps, add, smul,
one, mul = (W1)), `n` = weights w, `wt` (ties w to the character), `F`, `pres`, `fix`, `J`, `J_le`, `idx_ne`, `eig`
(= (W2)). `Pair.term/coord/sq/norm` = vartheta, theta, s, norm (with `x.out` representatives and finsum; the paper
uses arbitrary representatives, justified by L3, and finite class sets, A.4.4). `P.Small N B` = d <= 2N and w_tau <= 2B.
`lamC lam x` = lambda(x) for x in Qbar (junk 0 otherwise; the statement also asserts x in Qbar, so the junk value
never enters). `‖·‖` on `ℂ_[p]` = |·|_p with |p|_p = 1/p. `padicValNat` = v_p. No Lean identifier remains in the
printed statement.

### Disagreements sketch / Lean / blueprint
- The first Lean root listed by the blueprint is `GlobalTheory.NormSum.inp_all` (the discharge of the hypothesis
  `Inp D`), not the statement of the unit. The statement of the unit is `GlobalTheory.T.definiteThetaPairNorm_padicValuation_bound`
  (= `GlobalTheory.NormVal.norm_mem_and_le`), which I put first in the `\Lean` line; `inp_all` is listed after it.
- The sketch lists hypotheses "`Inp D`, a curve datum `Crv` and an unkilled 2-torsion point" separately; in Lean `Crv`
  and the torsion point are also fields of the pair (`P.crv`, `P.pt0`), and `Inp` is discharged by `inp_all`; the
  printed statement absorbs all three.
- The sketch does not record that the bound holds for any system of letters (S, dl); Lean quantifies over all of them
  (the bound in R02 uses the discriminant letters). The printed statement follows Lean.
- Census C11-R61 says "the proof body was not opened"; it has now been read (above).

### Results used that are not in the unit's deps
- A.3.5 (Minkowski's bound) — in L1. A.4.4 (weak approximation for unitary groups; Borel finiteness of class
  numbers) — in L2 and the Notation. P6.S2.R03, P6.S2.R03.rem (matrix model, torsor datum, Y(L,L'), Heisenberg
  translations, admissible two-torsion points), P6.S2.R07.L1 (change of variables in a constant-coefficient
  operator) — in L3. P6.S2.R06b (even theta function) — in the definition of Theta_beta.
- The deps P5.S1.R07, P5.S1.R08 (lattices, invariants) and P6.S2.R06a (singular moduli) enter only inside the
  ledgered inputs (I3), (I4); P6.S2.R06b only through the definition of theta_{Lambda,t0}. A.8.4 is mentioned in the
  Ledger as the classical counterpart of (I4) (INFERRED from the blueprint's A.8.4 row; the archive proof of
  `jet_translate_le` was not read and no comparison with Mazur-Tate/Bernardi was made).

### Ledger entries (remark `res:P6.S9.R01.ledger`)
- (I1) F in T_P: `GlobalTheory.NormSum.RepInv.test_mem` (PROOF-READ itself, but it rests on
  `GlobalTheory.T.theta_space_selfDual_pair_at_most_line`, STATEMENT-READ only, and on `P.vac` = `oddE0`); not
  reconstructed.
- (I2) rational equivariance: field `eqv` of `Inp` = `GlobalTheory.OddRank.exact_equivariance` -> `oddEq_of_mem`
  (body not read), with `Pair.wt`.
- (I3) expansion at p: `GlobalTheory.NormSum.kernel_eq_sum_translates` (inputs `exists_lattice_of_adelic_point`,
  `LocForm`, `GlobalTheory.T.definiteThetaPair_testVector_expansion`, `Cmb` calculus; not read).
- (I4) jet bound: `GlobalTheory.ProductJets.jets_translate_product` (top level read) ->
  `GlobalTheory.TorsionJets.jet_translate_le` (dom 109: `PullBackSplit.pull_back_split` dom 43,
  `IntDLog.int_dlog` dom 16, `ThetaParam.theta_param_integral` dom 13, ...; not read).
- The 22 fields of `Inp` other than `rep` (proved in L2 by A.4.4) and `eqv` (I2): not reconstructed (entry
  `GlobalTheory.NormSum.inp_all`). Only `g1` (through (I1), (I3), (I4)), `rep`, `eqv` and the inputs of (I3), (I4)
  are used on this path.

---------------------------------------------------------------------------------------------------------------------

## P6.S9.R02 (theorem; Origin F; Ready C)

### Lean declarations read
- `GlobalTheory.T.classSumDenominatorBound_of_cmThetaHypotheses` (wrapper), `GlobalTheory.NormSum.DenomBound.intSt_of_forall_inp`
  — PROOF-READ (32 lines; C = 18; letters from `letters_and_sizes`; exponents `exists_exponents`; CoordInt via
  `CoordBound.coordInt`; NormInt via `rep_indep` (positivity), `definiteThetaPairNorm_padicValuation_bound`,
  `PadicPlaceBound.neg_mul_vw_le_vw`, `Exponents.wt_eq`, `Exponents.wt_size`).
- `GlobalTheory.NormSum.{IntSt, NormInt, CoordInt, intBound, Exponents, IntegralOver, ArchSt}` — read in full.
- `GlobalTheory.NormSum.DenomBound.{sum_val_log_le, log_order_le, expo_vp, exists_exponents, exists_prime_mem}` — PROOF-READ. (a)
- `GlobalTheory.NormSum.CoordBound.{coordInt, coordInt_of_jets, split_of_dvd, term_bound_of_jets, bd_finsum,
  nonempty_place}` — PROOF-READ; `GlobalTheory.NormSum.reps_and_stabilisers` — PROOF-READ. (b)
- `GlobalTheory.PadicPlaceBound.neg_mul_vw_le_vw` — PROOF-READ (36 lines); its inputs
  `exists_embedding_smallIdeal_eq`, `exists_lamC_eq`, `norm_le_one_of_valuation_le_one`,
  `GlobalTheory.Idele.valuation_eq_exp_neg_count` — STATEMENT-READ by use (standard facts, stated in the proof of (c)).
- `GlobalTheory.NormSum.Exponents.{wt_eq, wt_size}` — PROOF-READ; `Formalism.PairingDivisionLocalBalance.weight_sum'`
  — STATEMENT-READ by use (sum_{w|p} e_w f_w = [K':Q]; standard).
- `Formalism.L2.Indef.Tree.ArchimedeanLeafBounds.Cuts.NonArchimedeanDefectBound`, `Formalism.PairingDivisionLocalBalance.{wt, Pl}`,
  `Formalism.DivisionValues.{vw, lw}` — read in full (statement pass).
- `GlobalTheory.NormSum.letters_and_sizes`, `GlobalTheory.NormSum.Denom.{exists_letters, exists_dual_pair,
  InCodiff, InCodiff.gal, InCodiff.mul_different, InCodiff.mul_different_pow, exists_discr_pow_mul_isIntegral,
  InCodiff.norm_le, single_mem_YYl, d_le_rd_sq, norm_le_one, norm_natCast}` — PROOF-READ. (L1 of R02)
  `d_le_rd_sq` uses a recorded host inequality `factRd` (sqrt d * 2^{...} <= rd_E); the paper uses transitivity of
  discriminants instead (different, equivalent route for the inequality used).
- `GlobalTheory.NormSum.intSt_and_archSt` — PROOF-READ (2 lines). `GlobalTheory.ArchTop.archSt_of_inp` — PROOF-READ
  (7 lines); `GlobalTheory.ArchNorm.norm_meanInf_posLog_le` — STATEMENT-READ by use only (remark).
- `Formalism.L2.Indef.Tree.ArchimedeanLeafBounds.Cuts.ArchimedeanHeightBound`, `Formalism.PairingDivisionLocalBalance.meanInf`,
  `Formalism.MainNotions.TaylorLogMetric.logDerivativeAtOne` (= Re L'/L(1, chi_K)) — read in full (remark).

### STATEMENT PASS (Ready C)
`IntSt` = exists C > 0 (C = 18) such that for all D, Q, N, B, L with `GoodLevel D Q`, 1 <= N, 1 <= B, 1 <= L,
log rd_E <= L there are S', del with `Exponents S' del (intBound C f N B L Q)` [S' primes, del >= 0, del = 0 off S',
sum_{S'} del(l) log l <= intBound], `CoordInt D N B Q del` [for all delta, t0, p, Q' with v_p(Q') <= v_p(Q) and pairs of
level Q' small of size (N,B): (b1) classes of Cl_d(J) have representatives `IntegralOver D p` (= h kappa trivial at p
for some integral kappa), (b2) gam != 0 and v_p(gam) <= del(p), (b3) coordinates at integral-over-p h are algebraic
with |lambda(.)|_p <= p^{del(p)}], and `NormInt` [for every number field K' (totally complex; a `StarRing` instance
is carried but unused), sigma : K' -> C, families of pairs P, P' of level Q, small, with a non-zero coordinate, and
zA, zA' with sigma(zA) = norm: `NonArchimedeanDefectBound (wt S' del) zA zA' intBound` = wt >= 0, every finite partial
sum of lw(w) wt(w) is <= intBound, zA, zA' != 0 and -3 wt(w) <= v_w(zA), v_w(zA')], with `wt S' del w` =
sum_{l in S'} del(l) v_w(l) = del(p) v_w(p) for w | p, and `lw w` = log N(w)/[K':Q]. The families indexed by iota are
pointwise, so the paper states (c) for one pair; `vw` = normalised valuation (count of w in the principal fractional
ideal). `intBound C f N B L Q` = C f (2N) log(f 2N) + C f (2N) B L + C f (2N)^2 B log Q. No Lean identifier remains.

### Disagreements sketch / Lean / blueprint
- The blueprint's root `GlobalTheory.IndefiniteRowSideFullHecke.FourierJacobiAverage.Exponents` is an unrelated
  declaration (a statement on Fourier-Jacobi functionals) resolved by name collision; the predicate used by `IntSt` is
  `GlobalTheory.NormSum.Exponents` (ExistsSmallSpherical.lean:25), which is the one in the `\Lean` line.
- The sketch's coordinate clause is stated for the level Q; Lean's `CoordInt` is stronger: it holds for every level
  Q' with v_p(Q') <= v_p(Q) (and needs only the local split condition at p). The printed statement follows Lean.
- The sketch's last clause "the norm bound `NormInt` holds" is unfolded as (c); in Lean the sum over places is bounded
  for every finite set of places; the paper states the (stronger, equivalent) exact identity
  sum_w lw(w) wt(w) = sum_p e_p log p, which is what `weight_sum'` gives.
- `GlobalTheory.NormSum.ArchSt` and `GlobalTheory.T.thetaJetClassSum_archimedeanBound_of_cmTheta` are among the
  blueprint's roots but not in the sketch; no other unit carries ArchSt. It is recorded in remark
  `res:P6.S9.R02.rem` with its statement unfolded, and its proof is ledgered there.

### Results used that are not in the unit's deps
- P6.S9.R01.L1-L4 (this chunk's lemmas), P6.S9.R02.L1 (this chunk). Standard facts quoted by name: transitivity of
  discriminants, inverse different and dual bases, sum_{w|p} e_w f_w = [K':Q], extension of embeddings into C_p.
- The deps P5.S1.R07, P5.S1.R08 are not used directly (they are inputs of R01's ledgered inputs).

### Ledger entries
- Through R01: (I1)-(I4) as above (b3 and c depend on them).
- Remark `res:P6.S9.R02.rem`: proof of ArchSt (`GlobalTheory.ArchNorm.norm_meanInf_posLog_le`, 118 lines, dom 7)
  not reconstructed; not used in this chunk.

---------------------------------------------------------------------------------------------------------------------

Page count reported by the harness: **10 pages** (planned about 8; limit about 13).

---------------------------------------------------------------------------------------------------------------------

## REVIEW RESPONSES (referee, review file `paper/tex/reviews/P6_S9_a.review.md`)

Statements and proofs re-checked against the Lean after each change (all statement changes are wording or explicit
Lean content: `gam ≠ 0` in (b2); weight clause of `NonArchimedeanDefectBound`; `meanInf` with `‖v.embedding z‖`).
Rebuilt with `build_section.py ... --name P6_S9_a`: OK, 11 pages, 0 undefined control sequences, 18 undefined
references (all to labels of other sections / Appendix A, all of which exist), 3 overfull boxes > 10 pt (the long
`\Lean` lines, as before).

- M1 (major; (I1)-(I4) and `inp_all` not reconstructed): NOT REPAIRED (out of scope: `oddEq_of_mem` dom 116,
  `jets_translate_product` dom 126, `kernel_eq_sum_translates` + inputs, `test_mem` + self-duality; `inp_all` dom 746;
  no unit of the blueprint carries any of them). The Ledger remark now states these sizes, that no result of the paper
  carries them, and that later uses of "the CM-theta inputs hold at every point" go through this Ledger entry. For the
  editors: P13_S5_c.tex cites `res:P6.S9.R01` for the inputs; the blueprint must assign these subtrees to units.
- M2 (major; ArchSt recorded without proof but used later): NOT REPAIRED (proof). The remark now says it is a Ledger
  entry, lists the entry points (`norm_meanInf_posLog_le`, `PositiveMeans.means_le` with the Chowla-Selberg input,
  `CoordConj.coord_conj_le`, `MinorBound.minor_bound`, `ArchNorm.sizes`, `ArchMean.meanInf_posLog_le`) and its later
  use (Lean root of P13.S5.R06; cited by the proof of P13.S5.R11). For the editors: P13_S5_c.tex line 341 cites "the
  second half of res:P6.S9.R02", which does not exist; the citation should be `res:P6.S9.R02.rem`.
- m1 (L4 root): fixed; `\Lean` line of L4 now leads with `GlobalTheory.NormSum.CoordBound.term_bound_of_jets`, whose
  hypothesis `p ∣ Q → SplitIn D p` is the printed one.
- m2 (L1, N unquantified): fixed ("If N ≥ 0 is an integer with R ≤ 2N").
- m3 (ϰ with two meanings): fixed; the scalar of (W2) is now `\varkappa_J(\kappa_1)` (Notation and L3 (ii)).
- m4 (`\mathsf T` for transposes): fixed; transposes are `^{\top}` (Notation, L1, L2, L3); `\N^{\mathsf T}` kept.
- m5 (σ in the proof of R02.L1): fixed; running embeddings are τ, τ'.
- m6 ((b2) finiteness): fixed in statement and proof ("Γ_J(h) is finite and ...", from L1; Lean `gam ≠ 0`).
- m7 (remark: |z|_v, letter L): fixed; `log^+ |τ_v(z)|` with the ordinary absolute value and τ_v inducing v (Lean
  `meanInf K (posLog ‖v.embedding z‖)`), bound renamed `\mathsf L`, `z ∈ K'` explicit.
- m8 (definition of T_P): fixed; the definition now names the phase-twisted translations `ph(x) U_x`, `x ∈ m La_0`
  (Lean `TT`, `Wd = wdPh · U`), and says which properties of T_P are used.
- m9 (inference presented as fact in the Ledger): fixed; the description of the subtree of `jet_translate_le` is
  marked as read off the names and statements of its dominator children; "classical counterpart" for A.8.4.
- m10 (letter v): fixed; `\mathsf v = v_p(\Pi_N)` in the proofs of R01 and R02 (b3).
- m11 (L3 special case of a general Lean statement): fixed by a sentence at the start of the proof.
- m12 (|disc K| = d unjustified; "abelian"): fixed; `|disc K| ∈ {d, 4d}` (d prime) gives `rd_K ≥ √d`; "Galois".
- m13 (compound matrices wording): fixed (multiplicativity is Cauchy-Binet; `C_a(X^*) = C_a(X)^*` from the definition).
- m14 (Γ(g) undefined): fixed; `Γ(g) = Γ_{U_R(Ô)}(g)` defined in the Notation.
- m15 ((c) weight clause): fixed ("Moreover, for every totally complex number field K', the weights ... of its finite
  places ...").

---------------------------------------------------------------------------------------------------------------------

## CLOSURE (closing editor, job P6_S9_a, 2026-11-30)

Build after closure: `build_section.py ... --name P6_S9_a_close`: OK, 16 pages (was 11), 0 undefined control
sequences, 27 undefined references (all to labels of other files that exist in label_index.tsv: A.3.5, A.4.4,
A.8.4, P13.S5.R06, P13.S5.R11, P2.S1.R01, P2.S1.R08, P3.S4.R02, P6.S2.R03, P6.S2.R03.rem, P6.S2.R06b, P6.S2.R07.L1,
P6.S9.R07, P7.S5.R05.L13), 4 overfull boxes > 10pt (all in pre-existing `\Lean` lines / long names).

The Ledger remark `res:P6.S9.R01.ledger` had four items (I1)-(I4) plus a statement about `inp_all`.

### (I1) F in T_P -- kind (4), REAL ARGUMENT WRITTEN: new lemma `res:P6.S9.R01.L5`.
- `GlobalTheory.NormSum.RepInv.test_mem` -- PROOF-READ (27 lines): F = sum r_i Wd(pt z_i) e0 (field `pres`), e0 in
  Th(La0) (first conjunct of field `vac`), conjuncts 2 (Wd = al U on La0) and 3 (Im H integral) of
  `theta_space_selfDual_pair_at_most_line`, `wd_wd_of_int` (commutation), m = Q. The printed lemma records m = Q,
  which the Lean proof uses (`refine <_, Q, hQ, _>`); the Lean conclusion is `P.F in TT`.
- `GlobalTheory.T.theta_space_selfDual_pair_at_most_line` (= `GlobalTheory.ThetaLine.theta_line`, dom 24) --
  STATEMENT-READ; top level of `theta_line` read (two cases LaB / La(L,L'), via `hermitian_pairing_integral_values`
  and `of_dual_families`). Used only for its integrality conjuncts, whose computation is written in the text as (Lat).
- Definitions read in full: `Formalism.MainNotions.StandardLatticesGL3.{Wd, wdPh, TT, oddE0, La0, pt, LocForm,
  WeilO, CloseTo, IhE, Moves, Mod1All, admG1, TraceMapNormalisation}`, `Formalism.MainNotions.TaylorLogMetric.{Th,
  ThSp, al, qH, Hf, U, U1, Iop, YYl, EqAt, LocBasis}`, `Formalism.MainNotions.GL3Theta.{InducedCMType, th0}`,
  `Formalism.BasicNotions.Host.AA0` (= b^{-1}), `GlobalTheory.NormSum.{Pair, Pres, Inp}`.
- New Notation (unlabelled): phases q, ph, al (`qH`, `wdPh`, `al`); W_z (`Wd (pt z)`); commutation rule (CR)
  (`U_U`); La(L,L'); L_g (`Lt g`, `Moves`); intertwiners I_{A1,A2} (`Iop A1 A2`); (Lat) integrality of Im H and q on
  La(L,L') for self-dual L, L' (computation written in the text: CM type induced from phi_0, P2.S1.R08 (iii),
  d = 7 mod 16 so O_K = Z[(1+sqrt(-d))/2], area = |delta|^2 sqrt(d)/2); axioms (V1) (= first conjunct
  `e0 in Th` of field `vac`), (V2) (= `LocForm`, last conjunct of `vac`), (W3) (= field `lift` of `WeilO`, with
  `CloseTo` and `IhE O_K` = b^{-1} (x) Z-hat).

### (I2) rational equivariance -- kind (5), STILL OPEN.
- `GlobalTheory.OddRank.exact_equivariance` -- PROOF-READ (3 lines, = `oddEq_of_mem`).
- `GlobalTheory.OddRank.oddEq_of_mem` -- PROOF-READ (17 lines; dom 116): `theta_span`, `om_eq_pull_of_vacuum`,
  `factor`, `row`, `col`, `Ex.mul`.
- `GlobalTheory.OddRank.factor` -- PROOF-READ; `GlobalTheory.OddRank.{row, col}` -- top level read (Cayley-type
  constant `const` / `EquivConst.const_of_equivariant`, `vac`, `chi_split`, `scalar_id`, `exists_sol`, `present`,
  `theta_lattice_index`, `mulV_theta_lattices`), subproofs not read; `GlobalTheory.ThetaSpan.theta_span`,
  `GlobalTheory.NormSum.RatExtend.om_eq_pull_of_vacuum` -- STATEMENT-READ.
- Reason kept open: the proof uses the inert/split axioms of `WeilO` (Hecke characters `HeckeU`, idempotent cut into
  inert/split components, `sgU`, `Moves`), none of which is defined in the paper; a faithful reconstruction is
  several pages beyond this job's budget. The Ledger now gives the structure of the Lean proof (read from its top
  level, marked as such) and the entry points with sizes.

### (I3) expansion at p -- kind (4), REAL ARGUMENT WRITTEN (new lemma `res:P6.S9.R01.L7`), with one residual input
(V) kept open (kind 5).
- `GlobalTheory.NormSum.kernel_eq_sum_translates` -- PROOF-READ (65 lines): lattices of adelic points,
  `coprime_index`, `LocForm`, `testVector_expansion`, `Cmb` calculus. The text follows it (Steps 2-4 of L7).
- `GlobalTheory.NormSum.Expand.om_expand` (= `GlobalTheory.T.definiteThetaPair_testVector_expansion`) -- PROOF-READ
  (65 lines): `pres`, `lift` (W3), `approx_La`, `vacuum_under_adelic_pair_modulus_one` (V), `root_unity`, `wdPh_pow`,
  `Om_sum`. Step 1 of L7 follows it.
- `GlobalTheory.NormSum.Expand.approx_La` -- PROOF-READ (28 lines; induction over generators; core `approx_YY`
  STATEMENT-READ by use): routine approximation.
- `GlobalTheory.NormSum.KernelAt.{Cmb, Cmb.base, Cmb.smul, Cmb.sum, Cmb.transl, Cmb.iop, coprime_index, U_U,
  smul_mem_homL, smul_mem_La}` -- STATEMENT-READ (statements read in full; proof of `coprime_index` read).
- `GlobalTheory.NormSum.exists_lattice_of_adelic_point` -- STATEMENT-READ (Moves, SD, Lt 1 = std, Lt g = Lt g' iff
  g^{-1} g' integral, transport by rational points, `EqAt` at primes where g is trivial).
- `GlobalTheory.NormSum.vacuum_under_adelic_pair` (= `GlobalTheory.T.vacuum_under_adelic_pair_modulus_one`) --
  PROOF-READ at top level (51 lines; `GlobalTheory.NormSum.VacMove.exists_scalar` (90 lines) and the field `odd4`
  = `GlobalTheory.VacuumScalar.vacuum_scalar` not read): this is statement (V) of the text; kept open.

### (I4) jets of translates of Theta_beta -- kind (4), REAL ARGUMENT WRITTEN (new lemma `res:P6.S9.R01.L6`), with one
residual input (I4deg) kept open (kind 5).
- `GlobalTheory.ProductJets.jets_translate_product` -- PROOF-READ (34 lines). `U_pullB`, `coordL_embV`,
  `exists_coord_of_mem_LaB`, `algLe_coord`, `algLe_iteratedFDeriv_prod`, `Hf_sum` -- STATEMENT-READ (statements read
  in full, first lines of the proofs). The text's proof (coordinates, product formula, Leibniz rule) follows it.
- `GlobalTheory.TorsionJets.jet_translate_le` (= `GlobalTheory.T.torsionTranslate_theta_jets_denominator_bound`,
  dom 109) -- PROOF-READ at top level (77 lines): genus-one datum (`exists_genusOne_datum`, field `model`),
  `int_dlog`, `theta_param_integral`, `pull_back_split`, field `jets` (`jetsPh`), `norm_jet_exp_neg_mul_le`.
  Subproofs not read. Its statement is (I4deg) of the text; kept open. Sizes: `modelEx_holds` 81, `jetsPh_all` 139,
  `transl_holds` 100, `atTwo` 21, `splitZero` 13, `pull_back_split` 43, `int_dlog` 16, `theta_param_integral` 13.
- P7.S5.R05.L13 (one-variable inputs of Part VII) read: statements of the same kind for another Lean development
  (`Formalism.L2.Th1...`) and other p-adic models (E^iota_L integral; d = 2 mod 3 at p = 3; M odd at 2; no case
  p | N_0 with p split); not compared in detail, so not cited as a proof of (I4deg).

### Statement about `inp_all` (746 dominated declarations)
Rewritten: the Ledger now says which fields this section uses (induced CM type, `rep`, and the fields behind (I2),
(V), (I4deg)). `GlobalTheory.InducedType.induced_type` (dom 4) -- STATEMENT-READ.

### B / E (sentences leaning on the Ledger; status sentences)
- "Four inputs" paragraph rewritten (no longer "The formalization proves ... The following consequences are used");
  the definition of T_P no longer calls ph "the phase of the Weyl operators of the formalization" but points to the
  definition of ph; the proofs of L3 and L4 now cite L5, L7, L6 for (I1), (I3), (I4).
- No "not yet written / later installment / planned" sentence in the file. Remark `res:P6.S9.R02.rem` (archimedean
  companion ArchSt, "a Ledger entry", not titled Ledger) left unchanged: still accurate (no section file carries the
  proof of `norm_meanInf_posLog_le`; checked by search over all sections).

### C (flagged proofs)
No audit file flags P6.S9.R01/R02 for proof repair. Review finding M1 (ledgered inputs) partly repaired: (I1) proved;
(I3), (I4) proved from (V), (I4deg). M2 (proof of ArchSt) not repaired (recorded in the closure report).

### D (editors' items)
- "P13_S5_c.tex line 341 cites 'the second half of res:P6.S9.R02'": dismissed here, already applied in P13_S5_c (it
  now cites `res:P6.S9.R02.rem`).
- "P13_S5_c.tex cites res:P6.S9.R01 for the CM-theta inputs; the blueprint must assign these subtrees": the blueprint
  part dismissed (blueprint-only); the citation problem is a request to P13_S5_c (closure report).

### DELEGATED TO THE FORMALIZATION (new pointers)
- `GlobalTheory.NormSum.KernelAt.U_U` -- STATEMENT-READ; direct computation of U_x U_y (commutation rule (CR)).
- `GlobalTheory.NormSum.exists_lattice_of_adelic_point` -- STATEMENT-READ; elementary facts on the lattices L_g
  (self-dual, L_1 = O^R, invariance under integral elements, agreement at p with the standard lattice).
- `GlobalTheory.InducedType.induced_type` -- STATEMENT-READ (dom 4); the sigma_rho restrict to phi_0 on K and sum to
  phi_0 o Tr_{E/K}.
- `GlobalTheory.T.hermitian_pairing_integral_values` (= `GlobalTheory.NormSum.TraceInt.hYY_integral`, dom 10) --
  STATEMENT-READ; trace integrality of the hermitian pairing on Y(L,L') for self-dual L, L'.
- `GlobalTheory.T.theta_space_selfDual_pair_at_most_line` -- STATEMENT-READ; used only for its integrality conjuncts
  (Im H and q integral on the lattices), whose computation is written in the text.
- `GlobalTheory.ProductJets.U_pullB` -- STATEMENT-READ (dom 2); product formula for U_s Theta_beta (direct
  computation, also written in the text).
- `GlobalTheory.ProductJets.algLe_iteratedFDeriv_prod` -- STATEMENT-READ (dom 6); Leibniz rule for jets of a product
  of one-variable functions of linear forms, with ultrametric bounds.
- `GlobalTheory.NormSum.Expand.approx_La` -- PROOF-READ (dom 14); approximation of an adelic matrix by elements of a
  lattice (density), by induction over generators.
- `GlobalTheory.NormSum.KernelAt.Cmb.transl`, `GlobalTheory.NormSum.KernelAt.Cmb.iop` -- STATEMENT-READ; closure of
  combinations of translates under translation and intertwiners (bookkeeping with (CR)).

---------------------------------------------------------------------------------------------------------------------

## CLOSURE (second closing pass, job P6_S9_a, 2026-12-02)

Read first: `reviews/closure_pass1/P6_S9_a.closure.md` and the CLOSURE section above. At the start of this pass the
Ledger remark `res:P6.S9.R01.ledger` had three items: (I2), (V), (I4deg). The statement audit of 1 Dec
(`reviews/audit_FA6_07.md`) changed only `res:P6.S9.R02.rem` in this file (definition of log^+); kept. No audit file
flags a proof of P6_S9_a for repair. Section 7, (N5) of Part VI (P6_S7_a.tex) now lists the characters (P4) and the
inert/split axioms (P5)(ii),(iii) of definite theta pairs; this pass uses them.

Build after this pass: `build_section.py ... --name P6_S9_a_close`: OK, 23 pages (16 before this pass), 0 undefined
control sequences, 0 multiply defined labels, 47 undefined references (all to labels of other files present in
label_index.tsv: checked by script), 5 overfull boxes > 10pt (all pre-existing: long `\Lean` lines of L3 and R02,
Step 2 of R01, R02 (a)).

### (V) the vacuum at adelic points -- kind (4), REAL ARGUMENT WRITTEN, residual (V_in) kept (kind 5)
New lemmas `res:P6.S9.R01.L9` (the intertwined vacuum and its scalar: existence, uniqueness, multiplicativity
c(g,h) = c(g_i,h_i) c(g_s,h_s)), `res:P6.S9.R01.L10` (values of the characters), `res:P6.S9.R01.L11` ((V) itself).
Lean read:
- `GlobalTheory.NormSum.vacuum_under_adelic_pair` -- PROOF-READ (51 lines): exists_scalar, odd4 part 1 with
  exists_splitComp for Mod1All, odd4 part 2 for (g, h k') and a root of unity a = c(1,k'). L11 follows its shape
  but computes the scalar directly by (*) (inert sign times split value) instead of via c^2.
- `GlobalTheory.NormSum.VacMove.exists_scalar` -- PROOF-READ (90 lines): theta line + intertwiner (uni) + Weil
  operator fixes by lift and two approximations (MI_bound, MI_approx). Written as Steps 1-3 of the proof of L9.
- `GlobalTheory.VacuumScalar.vacuum_scalar` (= field odd4) -- PROOF-READ (28 lines): exists_half_idem,
  exists_trivial_inert, exists_solution, scalar_formula, hecke_values.
- `GlobalTheory.VacuumScalar.scalar_formula` -- PROOF-READ (26 lines): cutG decomposition, scalar_mul, W.split,
  odd3 (inert sign).
- `GlobalTheory.VacuumScalar.scalar_mul` -- PROOF-READ (75 lines): lattice_facts, local agreement
  (thetaLattice_agree_of_trivialAt_prime), index_mul, weilOperator_conj_heisenberg_moved_lattice, le_sup_of_local,
  scalar_eq. Written as part (b) of the proof of L9.
- `GlobalTheory.VacuumScalar.lattice_facts`, `index_mul`, `le_sup_of_local`, `inf_le_of_local`, `mem_of_local`,
  `relIndex_eq_of_le_sup`, `scalar_eq`, `Iop_eq` -- PROOF-READ.
- `GlobalTheory.VacuumScalar.exists_solution`, `exists_trivial_inert` -- PROOF-READ. The element nu_u of L11 is
  the x of exists_solution.
- `GlobalTheory.HeckeVal.hecke_values` (= `GlobalTheory.T.unitaryHeckeCharacter_values`) -- PROOF-READ (47 lines):
  exists_pow_eq_mul, finite_order, root_value, exists_coprime_denom. L10 follows it (the root_value step is written
  out with w = chi(x)^(2 h k) = prod sigma_rho(b/bbar)^(-k n_rho)).
- Definitions read in full: `Formalism.MainNotions.StandardLatticesGL3.{WeilO, HeckeU, odd3, odd4, InertQ,
  SuppSplit, SuppInert, Moves, SplitComp, Mod1All, lenQ, IntertwinerUnitary, CloseTo}`,
  `GlobalTheory.NormSum.VacMove.MI`.
- STATEMENT-READ: `GlobalTheory.T.theta_space_selfDual_pair_at_most_line` (line, al = ph on A, Im H integral,
  self-duality, q integral), `GlobalTheory.T.intertwinerUnitary_all`,
  `GlobalTheory.T.exists_rationalPoint_of_mem_movedThetaLattice`,
  `GlobalTheory.T.cmThetaLatticePoint_mem_thetaLattice_of_adelic`, `GlobalTheory.NormSum.VacMove.MI_bound`,
  `GlobalTheory.NormSum.VacMove.MI_approx`, `GlobalTheory.T.weilOperator_conj_heisenberg_moved_lattice` (its proof
  `GlobalTheory.WeilEquiv.om_wd_moved`, 19 lines, read at top level: lift + approximation, as Step 3),
  `GlobalTheory.T.thetaLattice_agree_of_trivialAt_prime`, `GlobalTheory.NormSum.VacMove.exists_half_idem`,
  `GlobalTheory.HeckeVal.exists_pow_eq_mul`, `GlobalTheory.HeckeVal.finite_order`,
  `GlobalTheory.HeckeVal.exists_coprime_denom`.
- Step 1 of L9 (intertwiners map Th(B1) to Th(B2), I_{B2,B1} I_{B1,B2} = id) is written in full (character
  orthogonality for the perfect pairing exp(2 pi i Im H) of B1/B and B2/B); the Lean proof
  (`GlobalTheory.theta_translation_intertwiner_unitary`, via `inter_mem_fixedBy`, `inter_inter`) was read at top level.
- Step 2 of L9 (dim Th(A) <= 1) is the classical theorem of Frobenius on theta functions (dimension = Pfaffian;
  1 for a self-dual lattice); cited by name and textbook, Appendix A request filed; the formalization proves it
  (theta_line, 24 dominated declarations).
- Notation changes needed by L9-L11 (unlabelled, for the auditor): (V1) now includes e_0 != 0 (Lean field `nz`
  of WeilO); (Lat) gains the clause sqrt(d) Re H + Im H in 2Z (computed in the text from H = (2/sqrt d) phi_0(c),
  c = c1 + c2 (1+sqrt(-d))/2: sqrt(d) Re H = 2c1 + c2, Im H = c2); new: conjugation-inert primes (Lean `InertQ`),
  "trivial at", (Ch) (Lean `HeckeU`: unitary, norm, cont, unr, aut, par), (W4) (Lean field `inert`), (W5) (Lean
  field `split`: Om g g' e0 = chV(x')^ep chV'(x)^ep' Iop e0 with x = det g * conj x, x' = det g' * conj x',
  x, x' trivial at inert primes, g, g' SuppSplit, L_g, L_h by Moves), W'_x = ph(x) U_x (Lean `Wd`), Th(B) (Lean
  `ThSp`), multiplicativity of W' on La(L,L') (Lean `Wl_add`/`wd_wd`), len(L) (Lean `lenQ std L`). The signs of
  (N5) (written varsigma, varsigma' there) are written eta, eta' here, because varsigma denotes embeddings of Qbar
  in this file (and in (N5) (P7)).
- Residual (V_in) = Lean field odd3 = `GlobalTheory.T.weilRepresentation_vacuum_sign_inert_places` =
  `GlobalTheory.InertSign.vacuum_inert` (75 lines, 174 dominated declarations): PROOF-READ at top level, together
  with `GlobalTheory.InertSign.core` (112 lines, PROOF-READ), `GlobalTheory.TripleConstant.mu_form` (PROOF-READ),
  `GlobalTheory.TriangleSign.mu_eq_sign` (PROOF-READ: mu r0 = prod_i sum_{t in O_E/P} chi_i(t tbar), a Gauss sum of
  the norm form, negative real by `GlobalTheory.NormGauss.finsum_norm_neg`, and mu^8 = 1 from the triple data), the
  definitions `TriDat`, `Tri`. Not written: the remaining pieces (neighbour chains, `exists_move` 39 declarations,
  `klat_triples` for mu^8 = 1 and the existence of triple constants, the coordinates of neighbour triples
  `thetaTripleData_of_neighbourTriple` 22, `thetaTripleDiagonalData_of_selfDualNeighbourTriple` 27, commutation of
  Weil operators with intertwiners) are several pages; kept in the Ledger with this structure.

### (I4deg) one-variable jets -- kind (1) for p not dividing N0 (except p = 3, d = 1 mod 3), residual kind (5)
New lemma `res:P6.S9.R01.L8`: (I4deg) when p does not divide N0, except p = 3 with d = 1 (mod 3), deduced from
Part VII: `res:P7.S5.R13.L19` (good models at p >= 5, 2, 3 for L(1,1,delta) = delta O_K), `res:P7.S5.R05.L13`
(c), (d), (e) (translates in the formal parameter), (a') (integral jets of phi), (b) (shape at d), `res:P7.S5.R05.L9`
(b), `res:P7.S5.R05.L10` (a), (b), `res:P7.S5.R05` (vii), `res:P6.S2.R06b` (i). Each printed statement was read and
its hypotheses matched: Lambda = L(1,1,delta) with the CM quadruple (1,1,(1+d)/4,d) (d = 7 mod 8 prime); omega_0 =
2 t_0; admissibility of t_0 gives omega_d omega_0/2, (1-omega_d) omega_0/2 not in Lambda (needed in L13 (e)); for
p = d >= 7, E^iota is integral by L19 (a). The Gaussian factor at p = d is bounded by hand ((2j-1)!! integral).
- `GlobalTheory.TorsionJets.jet_translate_le` -- PROOF-READ at top level (77 lines): the formalization proves all
  cases through the fields model/use1/jets/transl/two/split; our route for p not dividing N0 is different (Part VII),
  which is said in the proof of L8.
- `GlobalTheory.TorsionJets.deriv_translate_mem` -- STATEMENT-READ (algebraicity; our text argues via (CR) and
  P6.S2.R06b (i)).
- `GlobalTheory.PullBackSplit.pull_back_split` -- read in part (first 60 of 152 lines): for p | N0 the translate at
  N0 z is an integral series times theta(N0 z) in the formal parameter; `GlobalTheory.ThetaSplit.splitZero`,
  `Formalism.MainNotions.GL3Theta.splitZero` -- PROOF-READ / read: norm relations with an idempotent of O_K (x) Z_p.
- Why p = 3, d = 1 (mod 3) is not covered: P7.S5.R05.L13 (a') is stated at p = 3 only for d = 2 (mod 3) (INFERRED
  reason: its CM endomorphism datum needs |(alpha^2 - 1) b_2 / 12| <= 1 at 3). The host axioms of P2.S1 (R1) fix
  d = 7 (mod 16); no axiom read fixes d mod 3 at every point (Part VII assumes d = 2 mod 3 at p = 3 through the split
  bound of the host, P7.S5.R13.L7 Step 1).
- Residual: (I4deg) for p | N0 (p = 2 or p split) and for p = 3, d = 1 (mod 3); kept in the Ledger.

### (I2) rational equivariance -- kind (5), STILL OPEN (unchanged in substance)
- `GlobalTheory.OddRank.oddEq_of_mem` -- PROOF-READ (17 lines); `GlobalTheory.OddRank.row` -- PROOF-READ at top
  level (57 lines: Cayley transform u = mulV(1, adj gamma), exists_sol, present, theta_lattice_index, const
  (39 dominated declarations), vac (19), chi_split, scalar_id); `GlobalTheory.OddRank.factor` -- read;
  `Formalism.MainNotions.StandardLatticesGL3.oddEq` -- read (exponents 2a'(tau) = ep n_tau + N,
  2a(tau) = ep' n'_tau - N'). The Ledger text now states the hypotheses in the paper's terms ((W1), (W3), (W4),
  (W5), (Ch)) and names `const`, `vac` with sizes. Not written in this run (the Cayley-type theta identity `const`
  is the core; several pages).

### Archimedean companion (res:P6.S9.R02.rem; not a Ledger remark) -- unchanged
- `GlobalTheory.ArchNorm.norm_meanInf_posLog_le` -- PROOF-READ at top level (118 lines): norm as sum of squares of
  coordinates; for every embedding rho of a Galois field M containing the coordinates, the conjugate coordinates are
  bounded by `GlobalTheory.T.thetaPair_coordinates_conjugate_bound` (STATEMENT-READ: bound by class numbers, Q^{ad},
  factorials, nrm1Sq of the conjugate theta function and area of the conjugate lattice); `ArchNorm.sizes`;
  `ArchMean.meanInf_posLog_le`; the means over rho of log^+ nrm1Sq and log^+ area^{-1} are <= C L
  (`GlobalTheory.T.exists_bound_means_posLog_area_normalisedTheta`, STATEMENT-READ; Chowla-Selberg). No section file
  carries these; the remark still says so (accurate). Recorded under STILL OPEN in the closure report.

### B / E
- The paragraph of the Notation that introduced (V) and (I4deg) is rewritten: (V) is now proved (L9 (a), L11) from
  (V_in); (I4deg) is L8 in the cases covered. The proofs of L6 and L7 cite L8, L9, L11. The Ledger is rewritten to
  list only (I2), (V_in) and (I4deg) in the remaining cases, with entry points and sizes, and no resolved item.
- No "not yet written / later / planned" sentence in the file.

### C (flagged proofs)
No audit file flags a proof of P6_S9_a for repair (grep of `reviews/audit_*.md` for P6.S9.R01/R02 with "proof
repair": none). Review findings M1/M2: M1 further reduced (see above); M2 (ArchSt proof) not repaired.

### D (editors' items)
No new lines addressed to the editors in this file since the first pass; the two earlier items stay as dismissed
(see first CLOSURE section). Requests to other files: see the closure report.

### DELEGATED TO THE FORMALIZATION (new pointers, second pass)
- `GlobalTheory.TorsionJets.deriv_translate_mem` -- STATEMENT-READ; algebraicity of jets of torsion translates (the
  text also gives the argument through (CR) and P6.S2.R06b (i)).
- `GlobalTheory.T.exists_rationalPoint_of_mem_movedThetaLattice`,
  `GlobalTheory.T.cmThetaLatticePoint_mem_thetaLattice_of_adelic` -- STATEMENT-READ; unfolding of the definitions of
  La, Y and L_g, L_h (La(L_g,L_h) = pt of the rational z with h^{-1} z g integral).
- `GlobalTheory.NormSum.VacMove.MI_bound` -- STATEMENT-READ; adelic matrices have bounded denominators.
- `GlobalTheory.NormSum.VacMove.MI_approx` -- STATEMENT-READ; density of E in E (x) A_f modulo open subgroups
  (strong approximation for the additive group).
- `GlobalTheory.T.intertwinerUnitary_all` -- STATEMENT-READ; the two facts used are proved in the text (Step 1 of L9).
- `GlobalTheory.T.theta_space_selfDual_pair_at_most_line` -- STATEMENT-READ (already listed); now also cited for the
  self-duality of La(L,L') for Im H (lattice duality) and as the formal version of Frobenius's dimension theorem.
- `GlobalTheory.T.weilOperator_conj_heisenberg_moved_lattice` -- STATEMENT-READ (proof om_wd_moved read at top level,
  19 lines); the same lift-and-approximation argument as Step 3 of L9.
- `GlobalTheory.T.thetaLattice_agree_of_trivialAt_prime` -- STATEMENT-READ; L_u depends at a prime only on the
  component of u there.
- `GlobalTheory.VacuumScalar.le_sup_of_local`, `GlobalTheory.VacuumScalar.index_mul` -- PROOF-READ; elementary group
  theory (membership tested prime by prime; index multiplicativity).
- `GlobalTheory.VacuumScalar.scalar_eq` -- PROOF-READ; the algebra written in the text.
- `GlobalTheory.HeckeVal.exists_pow_eq_mul` -- STATEMENT-READ; finiteness of the class group (x^h in E^x O^x).
- `GlobalTheory.HeckeVal.exists_coprime_denom` -- STATEMENT-READ; an idele trivial at p times a unit is a p-unit.
- `GlobalTheory.NormSum.VacMove.exists_half_idem` -- STATEMENT-READ; existence of the idempotent e (E/Q abelian).
- `GlobalTheory.VacuumScalar.exists_solution` -- PROOF-READ; the identities for nu_u (computed in the text).

## EDITORIAL, 2 DEC 2026 (job ED6_d)

Appendix A citation: res:A.9.28 (b) (Frobenius' dimension formula, also for the inverse semicharacter) cited in Step 2 of the proof of res:P6.S9.R01.L9, replacing the Birkenhake--Lange reference.

Requests:
- P6_S7_a pass 1 (uniqueness of the vacuum line of a moved lattice, GlobalTheory.VacLine.eq_smul_of_lift): it is not one of the (Inp) properties (it is a theorem with no CM-theta input among its hypotheses; its proof is Steps 2 and 3 of res:P6.S9.R01.L9: mem_thSp_of_lift, theta_space_selfDual_pair_at_most_line, and W.mul/W.one/W.nz for omega(g,h)e_0 != 0), so the Ledger res:P6.S9.R01.ledger is unchanged; a sentence after "Steps 1--3 give (a)" now states the uniqueness as a consequence of Steps 2 and 3 with the \LeanRef. Lean read: GlobalTheory.VacLine.eq_smul_of_lift (sig, src), GlobalTheory.VacLine.mem_thSp_of_lift (sig), GlobalTheory.T.inducedType_thetaGenusOne_permutes (sig: a theorem).
- P6_S7_a pass 2 ((N5) now contains all clauses of Pair; "exact" vs "exact dictionary"): the file never uses exactness or dictionaries; the sentence introducing (V1), (V2), (W3) said "A definite theta pair of the formalization also carries"; it now says these are (P3) and (P5)(i) of (N5) (checked against P6_S7_a.tex (N5)).

Build: `build_section.py sections/P6_S9_a.tex --name P6_S9_a_ed2`: OK, 23 pages, 0 undefined control sequences, 0 multiply defined labels.


## CLOSURE (PASS 3)

Date: 2026-12-06. Ledger remarks before: 1 (`res:P6.S9.R01.ledger`, containing three open items: `(I4deg)` for $p \mid \mathsf N_0$ and $p=3, d \equiv 1 \pmod 3$; `(V_in)`; and `(I2)`). Ledger remarks after: 0 (`res:P6.S9.R01.ledger` converted to a non-Ledger `[Note]` remark retaining `\label{res:P6.S9.R01.ledger}` because `P13_S5_c.tex` and `P6_S7_a.tex` cite it). All three items are closed on the page by 10 new numbered lemmas (`res:P6.S9.R01.L12` to `res:P6.S9.R01.L21`). Build `P6_S9_a_close3`: OK, 44 pages (23 before; +21 pages), 0 undefined control sequences, 0 multiply defined labels, 0 missing characters, 0 non-ASCII characters, 64/64 distinct `\cref` targets verified in local labels or `label_index.tsv`, 220/220 distinct Lean names verified in `decls`.

### Item 1: `(I4deg)` in remaining cases ($p \mid \mathsf N_0$ with $p=2$ or $p$ split in $\Kd$; and $p=3, d \equiv 1 \pmod 3$) -- kind (4) real argument

Closed completely by four new lemmas (`res:P6.S9.R01.L12`--`res:P6.S9.R01.L15`); `res:P6.S9.R01.L6` now cites `res:P6.S9.R01.L15`.

- `res:P6.S9.R01.L12` (Local height of torsion points; first Lean root `GlobalTheory.T.torsionPoint_localHeight_eq_one`):
  - Declarations PROOF-READ: `GlobalTheory.T.torsionPoint_localHeight_eq_one`, `GlobalTheory.TorsionHeight.height_one`, `GlobalTheory.TorsionHeight.mu_pow_two`, `GlobalTheory.TorsionHeight.mu_two`, `GlobalTheory.TorsionHeight.mu_two_tors`, `GlobalTheory.TorsionHeight.mu_double`, `GlobalTheory.TorsionHeight.mu_add`, `GlobalTheory.TorsionHeight.dbl_complex`, `GlobalTheory.TorsionHeight.model_polys`, `GlobalTheory.DupNorm.max_norm_eq_padicComplex`, `GlobalTheory.DupNorm.delta_eq`, `GlobalTheory.HalfPeriodValue.U1_sgStar_pow_eight`, `GlobalTheory.SigmaDuplication.U1_two_mul_at_zero_eq_neg_wpD_mul_pow_four`, `GlobalTheory.ThetaTransl.cval`, `GlobalTheory.EvenTheta.xAt`, `Formalism.MainNotions.TaylorLogMetric.wModel`, `Formalism.MainNotions.GL3Theta.IsModelU`, `Formalism.MainNotions.GL3Theta.At`.
  - Statement fidelity: matches `GlobalTheory.T.torsionPoint_localHeight_eq_one` (and also records $\abs u_p = 1$, immediate from $\Delta(E^\iota_\Lambda) = 1$ and $\abs{\Delta(W)}_p = 1$).
- `res:P6.S9.R01.L13` (Jets of the phase series and split-prime vanishing; first Lean root `GlobalTheory.ThetaJets.jetsPh_all`, part (b) `GlobalTheory.ThetaSplit.splitZero`):
  - Declarations PROOF-READ: `GlobalTheory.ThetaJets.jetsPh_all`, `GlobalTheory.ThetaSplit.splitZero`, `GlobalTheory.CMEndo.endo_all`, `GlobalTheory.CMEndo.endInt_all`, `GlobalTheory.CMNormPhi.phAt_mulBy_norm`, `GlobalTheory.CMUnit.unit_endo`, `GlobalTheory.CMUnit.hb_odd`, `GlobalTheory.CMUnit.endoDatum_model`, `GlobalTheory.CMUnit.exists_norm_prime`, `GlobalTheory.ThetaParam.theta_param_integral`, `Formalism.MainNotions.GL3Theta.jetsPh`, `Formalism.MainNotions.GL3Theta.splitZero`, `Formalism.MainNotions.GL3Theta.G1.ph`, `Formalism.MainNotions.GL3Theta.G1.jetPh`, `Formalism.MainNotions.TaylorLogMetric.ePhi1`.
  - Statement fidelity: exact match to `GL3Theta.jetsPh` (including $i = 0$, all $(\alpha_1,\alpha_2) \in \cO_{\Kd,p}$, $p \ne d$, and $p = d$) and `GL3Theta.splitZero` (both $\varphi_W \simeq 0$ and $\partial\varphi_W \simeq 0$), plus the consequence $(\theta_{\Lambda,t_0})_W \in \cO_{\C_p}[[T]]$. The `hb_odd` evaluation of `res:P7.S5.R05.L12`(a) at $Q = t/\alpha$ establishes $((\iota\phi_0(\alpha))^2 - 1)b_2(W)/12 \in \cO_{\C_p}$ for every odd prime $p$ and every $\alpha \in \cO_\Kd$ with $p \nmid \alpha\bar\alpha$, closing $p=3, d \equiv 1 \pmod 3$.
- `res:P6.S9.R01.L14` (Pullback splitting of torsion translates at $p=2$ and split primes; first Lean root `GlobalTheory.PullBackSplit.pull_back_split`):
  - Declarations PROOF-READ: `GlobalTheory.PullBackSplit.pull_back_split`, `GlobalTheory.PullBackSplit.int_of_mul_reflect`, `GlobalTheory.PullBackSplit.norm_padicWeierstrassModelAbscissa_twoTorsion_le_one`, `GlobalTheory.PullBackSplit.translate_sigma_star_neg`, `GlobalTheory.ThetaOrderBdd.order_bdd`, `GlobalTheory.ThetaOrderBdd.exists_decomp_gen`, `GlobalTheory.EvenTheta.sqTh`, `GlobalTheory.EvenTheta.sup_norm_mul_padicComplex`, `Formalism.MainNotions.GL3Theta.G1.atU`, `GlobalTheory.NormSum.SplitIn`.
  - Statement fidelity: unconditional form of `pull_back_split` (no `Inp` hypothesis, since all fields used are proved in `L12`, `L13` and Part VII). At $p=2$, $\abs{a_1(W)}_2 = 1$ holds automatically for every good integral model $W$ of $\Lambda$ via $c_4 \equiv a_1^4 \pmod 4$ and `res:P7.S5.R13.L19`(b).
- `res:P6.S9.R01.L15` (Jets of torsion translates in one variable, general case; first Lean root `GlobalTheory.T.torsionTranslate_theta_jets_denominator_bound`):
  - Declarations PROOF-READ: `GlobalTheory.T.torsionTranslate_theta_jets_denominator_bound`, `GlobalTheory.TorsionJets.jet_translate_le`, `GlobalTheory.IntDLog.int_dlog`, `GlobalTheory.UnitModel.modelEx_holds`. STATEMENT-READ: `GlobalTheory.TorsionJets.deriv_translate_mem`.
  - Statement fidelity: exact unconditional match to `torsionTranslate_theta_jets_denominator_bound` for arbitrary curve ideal $\mathfrak c$ with $\gcd(N\mathfrak c, p) = 1$, specialising to `(I4deg)` at $\mathfrak c = \cO_\Kd$.

### Item 2: `(V_in)` vacuum sign at conjugation-inert primes -- kind (4) real argument

Closed completely by three new lemmas (`res:P6.S9.R01.L16`--`res:P6.S9.R01.L18`); `res:P6.S9.R01.L11` now cites `res:P6.S9.R01.L18`.

- `res:P6.S9.R01.L16` (Commutation of Weil operators with intertwiners and distributive triples; first Lean root `GlobalTheory.T.weilRepresentation_comm_heisenbergIntertwiner`):
  - Declarations PROOF-READ: `GlobalTheory.T.weilRepresentation_comm_heisenbergIntertwiner`, `GlobalTheory.T.exists_thetaLattice_correspondence_weilOperator`, `GlobalTheory.T.thetaTripleConstant_eq_one_distributive`, `GlobalTheory.DistTriple.bc_eq_one`, `GlobalTheory.T.thetaLattice_triples_distributive`, `GlobalTheory.DistLa.dist_La`, `GlobalTheory.T.exists_matrix_projection_selfDual_lattices`, `GlobalTheory.LatticeProjection.exists_linear_projection`, `GlobalTheory.T.kernelLattices_form_selfDual_triples`, `GlobalTheory.TripleConstant.mu_form`, `GlobalTheory.InertSign.{Nice, Trip, Dist, Bet, bc}`.
  - Statement fidelity: part (a) matches `weilRepresentation_comm_heisenbergIntertwiner`; part (b) matches `thetaTripleConstant_eq_one_distributive` (using `res:P7.S5.R13.L26`); part (c) matches `exists_matrix_projection_selfDual_lattices` and `thetaLattice_triples_distributive`.
- `res:P6.S9.R01.L17` (Sign of a neighbour triple constant; first Lean root `GlobalTheory.T.thetaTripleConstant_eq_neg_one_pow`):
  - Declarations PROOF-READ: `GlobalTheory.T.thetaTripleConstant_eq_neg_one_pow`, `GlobalTheory.TriangleSign.mu_eq_sign`, `GlobalTheory.NormGauss.finsum_norm_neg`, `GlobalTheory.T.thetaTripleData_of_neighbourTriple`, `GlobalTheory.T.thetaTripleDiagonalData_of_selfDualNeighbourTriple`, `GlobalTheory.TriangleColumns.triDat_of_tri`, `GlobalTheory.TriangleRows.triDat_rows`, `GlobalTheory.IdealGenerator.exists_generator_Iid`, `GlobalTheory.InertSign.{Tri, TriDat, NbD, nbr, nbM}`.
  - Statement fidelity: part (a) matches `NormGauss.finsum_norm_neg`; part (b) matches `thetaTripleConstant_eq_neg_one_pow`; part (c) matches `thetaTripleData_of_neighbourTriple` and `thetaTripleDiagonalData_of_selfDualNeighbourTriple`.
- `res:P6.S9.R01.L18` (The vacuum sign at conjugation-inert primes; first Lean root `GlobalTheory.T.weilRepresentation_vacuum_sign_inert_places`):
  - Declarations PROOF-READ: `GlobalTheory.T.weilRepresentation_vacuum_sign_inert_places`, `GlobalTheory.InertSign.vacuum_inert`, `GlobalTheory.InertSign.core`, `GlobalTheory.InertSign.exists_move`, `GlobalTheory.T.self_dual_lattices_neighbour_chain`, `GlobalTheory.NearerNeighbour.exists_nearer`, `GlobalTheory.T.exists_transvection_vectors_neighbour`, `GlobalTheory.NbVec.{exists_vectors, exists_lam}`, `GlobalTheory.T.unitaryTransvection_moves_lattice_at_prime`, `GlobalTheory.UnitaryTransvection.transvection`, `GlobalTheory.T.exists_local_component_unitary_matrix`, `GlobalTheory.T.exists_traceOne_integer_conj_diff_prime_to`, `GlobalTheory.TraceOne.exists_trace_one`, `Formalism.MainNotions.StandardLatticesGL3.{odd3, lenQ}`.
  - Statement fidelity: exact match to `StandardLatticesGL3.odd3` for arbitrary curve ideal $\mathfrak c$ and $\mathsf a\mathsf d$ even, specialising to `(V_in)`.

### Item 3: `(I2)` rational equivariance -- kind (4) real argument

Closed completely by three new lemmas (`res:P6.S9.R01.L19`--`res:P6.S9.R01.L21`); `res:P6.S9.R01.L3` now cites `res:P6.S9.R01.L21`.

- `res:P6.S9.R01.L19` (Inert-prime parity sign, finite module lengths, and character values; first Lean root `GlobalTheory.T.absNorm_cmPrime_inertPrime_sign`):
  - Declarations PROOF-READ: `GlobalTheory.T.absNorm_cmPrime_inertPrime_sign`, `GlobalTheory.InertResidue.{norm_prime, card_of_involution, two_not_mem}`, `GlobalTheory.T.finite_module_sign_eq_neg_one_pow_length`, `GlobalTheory.InertParity.{sgn, hlf, Ev}`, `GlobalTheory.InertParity.LengthSign.neg_one_pow_lenQ`, `GlobalTheory.InertValue.character_at_inert_component`.
  - Statement fidelity: part (a) matches `absNorm_cmPrime_inertPrime_sign` verbatim (including totality convention $v_\ell(0)=0$, $\mathrm{sgn}(0)=1$); part (b) matches `finite_module_sign_eq_neg_one_pow_length` and `LengthSign.neg_one_pow_lenQ`; part (c) matches `character_at_inert_component` (proved in the paper via quadratic CFT `res:A.4.12`(a) and local CFT `res:A.4.10`(a) for the unramified extension $E/\Ep$ of `res:P2.S1.R06`(viii)).
- `res:P6.S9.R01.L20` (Hermitian Gauss sum sign and unitary pullback constant; first Lean root `GlobalTheory.EquivConst.const_of_equivariant`):
  - Declarations PROOF-READ: `GlobalTheory.EquivConst.{const_of_equivariant, const_of_gaussSign, gauss_sign}`, `GlobalTheory.HermGauss.gauss_sum_sign`, `Formalism.MainNotions.StandardLatticesGL3.KLat`.
  - Statement fidelity: part (a) matches `HermGauss.gauss_sum_sign`; part (b) matches `EquivConst.const_of_equivariant` clause for clause (combining part (a) with `res:P7.S5.R13.L27`).
- `res:P6.S9.R01.L21` (Rational equivariance of the Weil representation; first Lean root `GlobalTheory.OddRank.exact_equivariance`, stronger form `GlobalTheory.OddRank.oddEq_of_mem`):
  - Declarations PROOF-READ: `GlobalTheory.OddRank.{exact_equivariance, oddEq_of_mem, factor, row, col, scalar_id}`, `GlobalTheory.ThetaSpan.theta_span`, `GlobalTheory.NormSum.RatExtend.{om_eq_pull_of_vacuum, pull_Wd}`, `GlobalTheory.NormOneScalar.exists_norm_one_det_ne_zero`, `GlobalTheory.ThetaLatIndex.theta_lattice_index`, `GlobalTheory.ThetaStab.mulV_theta_lattices`, `GlobalTheory.TypeNormProduct.prod_sq_norm_embT`, `Formalism.MainNotions.StandardLatticesGL3.{oddEq, oddE0}`.
  - Statement fidelity: exact match to `OddRank.oddEq_of_mem` (with explicit note that this implies `OddRank.exact_equivariance` and that $e_0 \ne 0$ is a field of `WeilO`).

### DELEGATED TO THE FORMALIZATION (new pointers, Pass 3)
- `GlobalTheory.SigmaDuplication.U1_two_mul_at_zero_eq_neg_wpD_mul_pow_four` -- PROOF-READ; complex duplication formula for $U^\Lambda_v\sigma^\ast_\Lambda(0)$ (also proved in the text of L12 Step 2).
- `GlobalTheory.HalfPeriodValue.U1_sgStar_pow_eight` -- PROOF-READ; half-period eighth-power identity (also proved in the text of L12 Step 2).
- `GlobalTheory.DupNorm.delta_eq` -- PROOF-READ; polynomial resultant identity for $\Delta(W)$ (expanded in L12 Step 3).
- `GlobalTheory.TorsionHeight.model_polys` -- PROOF-READ; transport of duplication polynomials $\phi_2, \psi_2$ under a Weierstrass variable change $C = (u, r, s, t)$ (routine algebra).
- `GlobalTheory.CMUnit.hb_odd` -- PROOF-READ; evaluation of the CM $\wp$-identity at a shifted half-period (proved in full in L13 Step 2).
- `GlobalTheory.CMNormPhi.phAt_mulBy_norm` -- PROOF-READ; norm relation on $\cO_{\Kd,p}$ (proved in full in L13 Step 3).
- `Formalism.L2.Ker.KS.exists_cmOK` -- STATEMENT-READ (also cited in `P7_S5_d.tex`); CM quadruple $(a_0, b_0, c_0, d)$ representing $\Lambda_{\mathfrak c,\delta}$ for any curve ideal $\mathfrak c$.
- `GlobalTheory.PullBackSplit.norm_padicWeierstrassModelAbscissa_twoTorsion_le_one` -- PROOF-READ; $\abs{x_W(t_0)}_p \le 1$ (proved in L14 Step 1 from `res:P7.S5.R07.L4`(e), `L5`, `L9`(i)).
- `GlobalTheory.ThetaOrderBdd.exists_decomp_gen`, `GlobalTheory.ThetaOrderBdd.order_bdd` -- PROOF-READ; decomposition of an elliptic function with poles only at $\Lambda$ in $\C[\wp_\Lambda, \wp'_\Lambda]$ and boundedness of $F$ (proved in L14 Step 2).
- `GlobalTheory.EvenTheta.sup_norm_mul_padicComplex`, `GlobalTheory.PullBackSplit.int_of_mul_reflect` -- PROOF-READ; weighted Gauss-norm multiplicativity and reflection integrality (proved in full in L14 Step 4).
- `GlobalTheory.IntDLog.int_dlog` -- PROOF-READ; Hurwitz integrality of $F(\exp_W Z)$ from `res:P7.S5.R05.L9`(b) (proved in L15).
- `GlobalTheory.T.kernelLattices_form_selfDual_triples` -- PROOF-READ; niceness and triple existence for kernel lattices (from `(Lat)`, `L9`, `res:P7.S5.R13.L26`).
- `GlobalTheory.TripleConstant.mu_form` -- PROOF-READ; identification of $\psi_T$ with $\mathrm{bc}$ in $(\dagger)$ (proved in text before L16).
- `GlobalTheory.T.exists_thetaLattice_correspondence_weilOperator` -- STATEMENT-READ (and proof structure read via `L9` Step 3); existence of the coset correspondence $f\colon B_1 \to B_2$ from (W3) and strong approximation.
- `GlobalTheory.DistTriple.bc_eq_one` -- PROOF-READ; $\mathrm{bc}(y, x) = 1$ for distributive triples (proved in full in L16(b)).
- `GlobalTheory.LatticeProjection.exists_linear_projection`, `GlobalTheory.DistLa.dist_La` -- PROOF-READ; Dedekind projective splitting and distributivity of the three lattice-triple configurations (proved in full in L16(c)).
- `GlobalTheory.IdealGenerator.exists_generator_Iid` -- PROOF-READ; CRT choice of local generator $t_0 \in \mathfrak I \setminus \mathfrak P\mathfrak I$.
- `GlobalTheory.T.thetaTripleData_of_neighbourTriple`, `GlobalTheory.T.thetaTripleDiagonalData_of_selfDualNeighbourTriple` -- PROOF-READ; verification of neighbour-triple coordinates (T1)--(T5) in the column and row cases (proved in L17(c)).
- `GlobalTheory.T.self_dual_lattices_neighbour_chain` -- PROOF-READ; nearer self-dual neighbour reducing length by $1$ (proved in L18 Step 1).
- `GlobalTheory.T.exists_traceOne_integer_conj_diff_prime_to`, `GlobalTheory.T.exists_transvection_vectors_neighbour`, `GlobalTheory.T.unitaryTransvection_moves_lattice_at_prime`, `GlobalTheory.T.exists_local_component_unitary_matrix` -- PROOF-READ; explicit transvection data, local unitary transvection, and adelic placement at $q$ (proved in full in L18 Step 2).
- `GlobalTheory.InertSign.core` -- PROOF-READ; one-sided induction on length (proved in full in L18 Step 3).
- `GlobalTheory.InertParity.LengthSign.neg_one_pow_lenQ` -- PROOF-READ; $(-1)^{\operatorname{len}(L_{g_{\rm i}})} = \mathrm{sgn}([\cO_E^{\mathsf R}:\cO_E^{\mathsf R}\cap L_g])$ via primary decomposition (proved in L19(b)).
- `GlobalTheory.InertValue.character_at_inert_component` -- PROOF-READ; evaluation of $\chi$ on the conjugation-inert component (proved in L19(c) via `res:A.4.12`(a) and `res:A.4.10`(a)).
- `GlobalTheory.ThetaSpan.theta_span` -- PROOF-READ; Fourier-inversion span of $\mathcal T_{\mathcal P}$ by rational translates of $e_0$ (proved in L21 Step 1).
- `GlobalTheory.NormSum.RatExtend.pull_Wd`, `GlobalTheory.NormSum.RatExtend.om_eq_pull_of_vacuum` -- PROOF-READ; commutation of $\mathrm{pull}_{\gamma,\gamma'}$ with $\mathrm W_z$ and extension from $e_0$ to $\mathcal T_{\mathcal P}$ (proved in L21 Step 2).
- `GlobalTheory.NormOneScalar.exists_norm_one_det_ne_zero` -- PROOF-READ; norm-$1$ scalar avoiding eigenvalues of $\gamma$ (proved in L21 Step 3).
- `GlobalTheory.ThetaLatIndex.theta_lattice_index` -- PROOF-READ; relative index of $\mathrm{La}_0$ against $\mathrm{La}(L, \cO_E^{\mathsf d})$ and $\mathrm{La}(\cO_E^{\mathsf a}, L')$ (routine row/column decomposition from self-duality).
- `GlobalTheory.ThetaStab.mulV_theta_lattices` -- PROOF-READ; unfolding showing $u(\mathrm{La}_0) = \mathrm{La}(L_\gamma, \cO_E^{\mathsf d})$.
- `GlobalTheory.TypeNormProduct.prod_sq_norm_embT` -- PROOF-READ; $\prod_{\rho\in\mathsf T}\abs{\sigma_\rho(v)}^2 = N_{E/\Q}(v)$ for $v \in E^\times$.
- `GlobalTheory.OddRank.scalar_id` -- PROOF-READ; algebraic exponent identity (proved in L21 Step 4).


## REFEREE 3

Date: 2026-12-06. Independent blind-unfolding referee pass on `P6_S9_a.tex`. Blind Lean unfolding notes written first to `paper/tex/build/scratch_ref3_P6_S9_a/blind_lean_notes.md` before reading `P6_S9_a.tex`, `P6_S9_a.closure.md`, or `CLOSURE (PASS 3)` above.

### Lean declarations read
- **STATEMENT-READ (all 13 first roots, all secondary roots, and all unfolded structures/predicates):**
  `GlobalTheory.T.torsionPoint_localHeight_eq_one`, `GlobalTheory.ThetaJets.jetsPh_all`, `GlobalTheory.PullBackSplit.pull_back_split`, `GlobalTheory.T.torsionTranslate_theta_jets_denominator_bound`, `GlobalTheory.ProductJets.jets_translate_product`, `GlobalTheory.T.weilRepresentation_comm_heisenbergIntertwiner`, `GlobalTheory.T.thetaTripleConstant_eq_neg_one_pow`, `GlobalTheory.T.weilRepresentation_vacuum_sign_inert_places`, `GlobalTheory.T.vacuum_under_adelic_pair_modulus_one`, `GlobalTheory.T.absNorm_cmPrime_inertPrime_sign`, `GlobalTheory.EquivConst.const_of_equivariant`, `GlobalTheory.OddRank.exact_equivariance`, `GlobalTheory.T.definiteThetaPair_terms_norms_independent_representatives`;
  structures/definitions unfolded field by field: `Formalism.BasicNotions.D7`, `Formalism.BasicNotions.Host`, `Formalism.BasicNotions.Host.AA0`, `Formalism.HC.HostAx`, `Formalism.HC.HostRaw`, `Formalism.FrobeniusOrbits.HostHyp`, `Formalism.BasicNotions.IsSDLat`, `Formalism.BasicNotions.stdH`, `Formalism.UG.{UPts, UJ, tensInt, ClassSet, stabAt}`, `Formalism.MainNotions.GL3Theta.{G1, G1.W, G1.l, G1.Ok, G1.ph, G1.atU, G1.jetPh, At, IsModelU, IsTwoTorsionPointUnkilled, th0, jetsPh, splitZero, modelEx, transl, atTwo, applyAt0, OKp}`, `Formalism.MainNotions.TaylorLogMetric.{YYl, lamOf, IsCurveIdeal, IsDiscriminantTwelfthRootOfIdealLattice, Tor, VC, tor0, embV, La, Hf, al, U, U1, ThSp, Th, Iop, pull, Qbar, lamC, LocBasis, Orthonormal, sgStar, ePhi1, IsIntP, wModel, IsWq, flog, qH}`, `Formalism.MainNotions.StandardLatticesGL3.{Crv, InRationalLattice, wpF, wpD, pullB, LaB, OnB, stdL, Mod1All, AE, GA, TrivAt, ZeroAt, InertQ, SuppSplit, SuppInert, IntG, Moves, IsRat, HeckeU, pt, IhE, CloseTo, La0, TT, WeilO, lenQ, LocForm, oddE0, odd3, odd4, oddRep, oddEq, KLat}`, `GlobalTheory.ThetaTransl.cval`, `GlobalTheory.EvenTheta.xAt`, `GlobalTheory.InertSign.{Lat, hE, sgO, Tri, Bet, Nice, Trip, Dist, TriDat}`, `GlobalTheory.InertParity.{Ev, hlf, sgn, idx, scal}`, `GlobalTheory.RatEqui.mulV`, `GlobalTheory.NormSum.{ratG, intG, Cls, gam, SplitIn, Pres, Pair, Pair.term, Pair.coord, Pair.sq, Pair.norm, Inp}`;
  all 63 distinct `\LeanRef` targets in `L12`--`L21` checked via `rhq.py sig`.
- **PROOF-READ (key proof bodies audited against the paper proofs):**
  `GlobalTheory.TorsionHeight.height_one`, `GlobalTheory.ThetaJets.jetsPh_all`, `GlobalTheory.ThetaSplit.splitZero`, `GlobalTheory.PullBackSplit.pull_back_split`, `GlobalTheory.TorsionJets.jet_translate_le`, `GlobalTheory.WeilInter.om_iop`, `GlobalTheory.WeilCorr.exists_corr`, `GlobalTheory.DistLa.dist_La`, `GlobalTheory.TriangleSign.mu_eq_sign`, `GlobalTheory.TriangleColumns.triDat_of_tri`, `GlobalTheory.TriangleRows.triDat_rows` (plus `cv`, `pair_cv`, `P_smul_cv`), `GlobalTheory.InertSign.vacuum_inert`, `GlobalTheory.InertSign.core`, `GlobalTheory.InertResidue.norm_prime`, `GlobalTheory.InertValue.character_at_inert_component`, `GlobalTheory.HermGauss.gauss_sum_sign`, `GlobalTheory.EquivConst.const_of_gaussSign`, `GlobalTheory.OddRank.{oddEq_of_mem, row, col}`, `GlobalTheory.ThetaLatIndex.theta_lattice_index`, `GlobalTheory.ThetaStab.mulV_theta_lattices`.

### Findings and repairs applied to `P6_S9_a.tex`
1. **Blocker (statement + notation, `res:P6.S9.R01.L16`):** In (a), $e_0$ was unquantified, and `(W1),(W3)` and $\mathrm{La}(L,L')$ were previously defined only for a fixed definite theta pair $\mathcal P$ with $\mathfrak c = \cO_\Kd$, while `L16` takes an arbitrary curve ideal $\mathfrak c$. Fixed by explicitly defining $\mathrm{La}(L,L')$, $\mathrm{La}_0$, $\mathrm{La}_\beta$, $\mathcal T_{\mathfrak c,\delta,\mathsf a,\mathsf d}$, and general-$\mathfrak c$ Weil representations before `L16`, and quantifying $e_0 \colon V_{\mathsf a,\mathsf d} \to \C$ and specifying $\mathcal T_{\mathfrak c,\delta,\mathsf a,\mathsf d}$ in `L16`~(a).
2. **Blocker (statement, `res:P6.S9.R01.L21`):** Undefined $\mathcal P$ appeared in $F \in \mathcal T_{\mathcal P}$ and $\chi_{\mathcal P},\chi'_{\mathcal P}$ in the statement (and proof) of `L21` for general $\mathfrak c$. Fixed to $\mathcal T_{\mathfrak c,\delta,\mathsf a,\mathsf d}$ and $\chi,\chi'$.
3. **Blocker (proof, `res:P6.S9.R01.L17` / `res:P6.S9.R01.L18`):** The definition paragraph before `L17` wrote $h_E(v,w) = \sum_{l=1}^n \bar v_l w_l$ (conjugate-linear in the first variable), contradicting Lean's `GlobalTheory.InertSign.hE` (`∑ i, x i * D.host.conj (y i)`), which made the transvection $s_0(v) = v + \lambda_0 h_E(v,w) w$ in `L18` Step~2 non-$E$-linear, made $y \mapsto h_E(y,x)$ in `L18` Step~1 conjugate-linear, and caused a conjugate mismatch in `L17`~(c) (both column and row cases wrote $h_E(x,b)$). Fixed the definition to $h_E(v,w) = \sum_{l=1}^n v_l \bar w_l$ and fixed the row case of `L17`~(c) to $h_E(v,b)$ and $h_E(b,x)$ (matching `GlobalTheory.TriangleRows.pair_cv` and `triDat_rows`).
4. **Major (proof, `res:P6.S9.R01.L16`~(c)):** The second configuration falsely claimed that for self-dual $L_1,L_3$, the hermitian adjoint $\pi^\ast$ satisfies the same inclusions on $L_1,L_3$ as $\pi$ (it swaps $L_1$ and $L_3$). Rewritten to use right multiplication by $1-\pi$ and $\pi$ directly, matching `GlobalTheory.DistLa.dist_La`.
5. **Major (proof, `res:P6.S9.R01.L16`~(a)):** Properties (ii) and (iii) of the coset correspondence $f \colon B_1 \to B_2$ and membership $\omega(g,g')F \in \mathrm{Th}(A_2)$ were asserted without argument (citing only `L9` Step~3). Wrote out the simultaneous strong-approximation argument for (i)--(iii) following `GlobalTheory.WeilCorr.exists_corr` and noted $\omega(g,g')F \in \mathrm{Th}(A_2)$.
6. **Major (proof, `res:P6.S9.R01.L12`):** Miscited `res:A.8.9`~(c) for the duplication formula $\wp_\Lambda(2v) = \phi_2^{E_\Lambda}(\wp_\Lambda(v))/\psi_2^{E_\Lambda}(\wp_\Lambda(v))$. Replaced with the one-line derivation from Step~2's $\sigma^\ast_\Lambda(2z) = -\wp'_\Lambda(z)\sigma^\ast_\Lambda(z)^4$ via $-\frac{d^2}{dz^2}\log$ and `res:A.8.9`~(a),~(c).
7. **Major (proof, `res:P6.S9.R01.L13` Step~2):** Cited only `res:P7.S5.R05.L12`~(a) for $S \subset \alpha^{-1}\Lambda \smallsetminus \Lambda$, though `res:P7.S5.R05.L12`~(a) only states $\mathrm N P \in \Lambda$. Added citation to `res:P7.S5.R07.L4`~(g).
8. **Minor (statement/proof, `res:P6.S9.R01.L12`):** Added explicit algebraicity of $(U^\Lambda_v\sigma^\ast_\Lambda)(0)$ and $\wp_\Lambda(v)$ (via `res:P6.S2.R06b`~(i) and `res:P6.S2.R06b.L3`~(i)) so $c(v)$ and $x_W(v)$ depend only on $\lambda$ and match Lean's `cval` and `xAt`.
9. **Minor (proof, `res:P6.S9.R01.L20`~(a) and `res:P6.S9.R01.L21` Step~4):** Cited `res:P2.S1.R06`~(vii) explicitly where $q \ne d$ / $d$ not conjugation-inert was invoked (rather than only `res:P6.S9.R01.L19`~(a)).
10. **Minor (remark, `res:P6.S9.R01.ledger`):** Clarified that the *remaining* fields of the 22-field `Inp` bundle not used in `P6_S9_a` are formalized in `GlobalTheory.NormSum.inp_all`.

### Build check
`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P6_S9_a.tex" --name P6_S9_a_g`: OK, 45 pages, 0 undefined control sequences, 0 multiply defined labels, 0 missing characters in `main.log`, 0 non-ASCII characters, 41/41 undefined external references verified present in `label_index.tsv`.


## REFEREE 4 (independent referee, 9 Dec 2026)

Scope: `res:P6.S9.R01.L12` to `L21` (added), `res:P6.S9.R01.ledger` (statement changed), `L6`, `L11`, `L3` (proof changed). Blind notes with pasted Lean: `paper/tex/build/scratch_ref4_P6_S9_a/blind_lean_notes.md`; identity checks: `check_L12.py`; name and reference checks: `check_names.py`, `check_refs.py` (same directory). Report: `paper/tex/reviews/closure/P6_S9_a.referee4.md`.

### Lean declarations read
- L12: `GlobalTheory.T.torsionPoint_localHeight_eq_one` (STATEMENT-READ), `Formalism.MainNotions.GL3Theta.G1`, `GL3Theta.At`, `GL3Theta.G1.Ok`, `GL3Theta.IsModelU`, `TaylorLogMetric.wModel`, `TaylorLogMetric.lamC`, `TaylorLogMetric.U1`, `TaylorLogMetric.sgStar`, `TaylorLogMetric.lamOf`, `TaylorLogMetric.IsCurveIdeal`, `TaylorLogMetric.IsDiscriminantTwelfthRootOfIdealLattice`, `GlobalTheory.ThetaTransl.cval`, `GlobalTheory.EvenTheta.xAt`, `StandardLatticesGL3.InRationalLattice` (all STATEMENT-READ); `GlobalTheory.TorsionHeight.setup`, `model_polys`, `mu_double`, `mu_two_tors`, `mu_add`, `mu_two`, `mu_pow_two`, `mu_pos`, `height_one` (PROOF-READ); `GlobalTheory.DupNorm.delta_eq`, `GlobalTheory.T.duplicationFormula_maxNorm_eq_cp_unitDiscriminant`, `GlobalTheory.T.translate_modifiedSigma_two_mul_at_zero`, `GlobalTheory.T.latticeTranslate_halfPeriod_sigmaStar_pow_eight_mul_eq_one`, `GlobalTheory.SigmaDuplication.U1_two_mul_at_zero_eq_neg_wpD_mul_pow_four`, `GlobalTheory.HalfPeriodValue.U1_sgStar_pow_eight` (STATEMENT-READ).
- L13: `GlobalTheory.ThetaJets.jetsPh_all` (PROOF-READ, top level), `GL3Theta.jetsPh`, `GL3Theta.G1.jetPh`, `GL3Theta.G1.ph`, `GL3Theta.G1.be`, `GL3Theta.G1.add`, `GL3Theta.OKp`, `GL3Theta.tauK`, `GL3Theta.tauKc`, `TaylorLogMetric.ePhi1`, `TaylorLogMetric.flog`, `TaylorLogMetric.IsWq` (STATEMENT-READ); `GlobalTheory.ThetaSplit.splitZero` (PROOF-READ), `GL3Theta.splitZero` (STATEMENT-READ); `GlobalTheory.ThetaParam.theta_param_integral`, `GlobalTheory.CMUnit.hb_odd`, `GlobalTheory.CMNormPhi.phAt_mulBy_norm`, `GlobalTheory.T.cmThetaPoints_integral_norm_conjugate_laws` (STATEMENT-READ); `GlobalTheory.CMEndo.endInt_all`, `GlobalTheory.CMEndo.endo_all` (PROOF-READ).
- L14: `GlobalTheory.PullBackSplit.pull_back_split`, `norm_padicWeierstrassModelAbscissa_twoTorsion_le_one`, `int_of_mul_reflect` (PROOF-READ); `GlobalTheory.NormSum.SplitIn`, `GlobalTheory.NormSum.Inp` (all 22 fields), `GlobalTheory.NormSum.inp_all`, `GL3Theta.IsTwoTorsionPointUnkilled`, `GL3Theta.th0`, `GL3Theta.G1.atU`, `GL3Theta.ser1`, `GlobalTheory.ThetaOrderBdd.exists_decomp_gen`, `GlobalTheory.ThetaOrderBdd.order_bdd`, `GlobalTheory.EvenTheta.sup_norm_mul_padicComplex` (STATEMENT-READ).
- L15: `GlobalTheory.T.torsionTranslate_theta_jets_denominator_bound`, `GlobalTheory.TorsionJets.deriv_translate_mem`, `GlobalTheory.IntDLog.int_dlog`, `GlobalTheory.UnitModel.modelEx_holds`, `Formalism.L2.Ker.KS.exists_cmOK` (STATEMENT-READ); `GlobalTheory.TorsionJets.jet_translate_le` (PROOF-READ).
- L16: `GlobalTheory.T.weilRepresentation_comm_heisenbergIntertwiner`, `StandardLatticesGL3.WeilO` (15 fields), `Moves`, `GA`, `TT`, `Wd`, `wdPh`, `CloseTo`, `IhE`, `pt`, `La0`, `TaylorLogMetric.La`, `Th`, `ThSp`, `Iop`, `Hf`, `al`, `U`, `GlobalTheory.T.exists_thetaLattice_correspondence_weilOperator`, `GlobalTheory.T.thetaTripleConstant_eq_one_distributive`, `GlobalTheory.InertSign.Trip`, `Dist`, `Nice`, `bc`, `Bet`, `Lat`, `GlobalTheory.DistTriple.bc_eq_one`, `GlobalTheory.T.thetaLattice_triples_distributive`, `GlobalTheory.DistLa.dist_La`, `GlobalTheory.T.exists_matrix_projection_selfDual_lattices`, `GlobalTheory.LatticeProjection.exists_linear_projection`, `GlobalTheory.T.kernelLattices_form_selfDual_triples`, `StandardLatticesGL3.KLat` (STATEMENT-READ).
- L17: `GlobalTheory.T.thetaTripleConstant_eq_neg_one_pow`, `GlobalTheory.TriangleSign.mu_eq_sign`, `GlobalTheory.InertSign.TriDat`, `GlobalTheory.NormGauss.finsum_norm_neg`, `GlobalTheory.T.thetaTripleData_of_neighbourTriple`, `GlobalTheory.T.thetaTripleDiagonalData_of_selfDualNeighbourTriple`, `GlobalTheory.InertSign.Tri`, `hE`, `NbD`, `nbM`, `nbr`, `GlobalTheory.IdealGenerator.exists_generator_Iid` (STATEMENT-READ).
- L18: `GlobalTheory.T.weilRepresentation_vacuum_sign_inert_places`, `StandardLatticesGL3.odd3`, `lenQ`, `SuppInert`, `SuppSplit`, `InertQ`, `TrivAt`, `ZeroAt`, `IntG` (STATEMENT-READ); `GlobalTheory.InertSign.vacuum_inert` (PROOF-READ); `GlobalTheory.InertSign.core`, `exists_move`, `sd_of_moves`, `GlobalTheory.T.self_dual_lattices_neighbour_chain`, `GlobalTheory.T.exists_traceOne_integer_conj_diff_prime_to`, `GlobalTheory.T.exists_transvection_vectors_neighbour`, `GlobalTheory.T.unitaryTransvection_moves_lattice_at_prime`, `GlobalTheory.T.exists_local_component_unitary_matrix` (STATEMENT-READ).
- L19: `GlobalTheory.T.absNorm_cmPrime_inertPrime_sign`, `GlobalTheory.InertResidue.norm_prime`, `GlobalTheory.InertResidue.card_of_involution`, `GlobalTheory.T.finite_module_sign_eq_neg_one_pow_length`, `GlobalTheory.InertParity.LengthSign.neg_one_pow_lenQ`, `GlobalTheory.InertValue.character_at_inert_component`, `GlobalTheory.InertParity.sgn`, `hlf`, `Ev`, `idx`, `StandardLatticesGL3.HeckeU` (STATEMENT-READ).
- L20: `GlobalTheory.EquivConst.const_of_equivariant`, `GlobalTheory.HermGauss.gauss_sum_sign`, `GlobalTheory.EquivConst.const_of_gaussSign`, `GlobalTheory.EquivConst.gauss_sign`, `GlobalTheory.InertParity.scal`, `StandardLatticesGL3.LaB`, `OnB` (STATEMENT-READ).
- L21: `GlobalTheory.OddRank.exact_equivariance`, `GlobalTheory.OddRank.oddEq_of_mem`, `StandardLatticesGL3.oddEq`, `oddE0`, `IsRat`, `TaylorLogMetric.pull` (STATEMENT-READ).
- L3, L6, L11: block diff against `build/before_pass3/P6_S9_a.tex`: only the citations of `L21`, `L15`, `L18` changed; proofs re-read against the cited results.
- Ledger note and archimedean remark: `GlobalTheory.NormSum.inp_all` (PROOF-READ, field list), `GlobalTheory.ArchNorm.norm_meanInf_posLog_le` and the lemmas it cites (sizes only).
- Paper results read for citations: `res:P7.S5.R05.L9`, `L10`, `L12`, `L13`; `res:P7.S5.R07.L4`; `res:P7.S5.R08.L1` to `L8`; `res:P7.S5.R13.L19`, `L26`, `L27`; `res:P2.S1.R05`, `R06`, `R07`; `res:A.4.4`, `A.4.10`, `A.4.12`; `res:P6.S2.R03` (a) to (c); the definition of admissible two-torsion points in `P6_S2.tex`.
- All 215 Lean names on `\Lean` lines and in `\LeanRef` in the file exist in the index.

### Findings and changes
1. **L16, statement DEVIATION (special case).** `thetaLattice_triples_distributive` holds for every ideal `cc` and every `δ`, and for arbitrary `O_E`-submodules (`Lat D n` is `Submodule`), while the printed (c) required a curve ideal, a twelfth root and lattices `L`, `L_0`. Changed (c) to any ideal of `O_K`, any `δ`, and `O_E`-submodules `L`, `L_0`, `L'`; added to the proof the case `c=0` or `δ=0` and the characterisation `La(L,L') = {δσ(X): XL ⊆ IL'}`, `I = c b^{-1}` invertible, which the three distributivity checks use. Changed "between" to be defined for `O_E`-submodules (Lean `Bet`).
2. **L16(b), L17(b),(c), definitions before L16 (DEVIATION through definitions).** The paragraph restricted torsor data to area `A>0` (Lean `Tor D` is arbitrary; `Hf` divides by `area`, which may be `0`), and defined `La` only for curve ideals although L17(c) quantifies over every non-zero ideal and non-zero `δ`; `S_2`, `S_3` in `(†)` were not defined. Fixed in the paragraph: torsor datum as in `res:P6.S2.R03`~(b),(c) with `A^{-1}:=0` if `A=0`; `T_{c,δ}` for any ideal and any `δ`; `S_2`, `S_3` defined as in `res:P7.S5.R13.L26`.
3. **L18 and L21, major (citation outside its hypotheses).** Both cite `res:P6.S9.R01.L9` (stated for a definite theta pair, `c = O_K`) and `(Lat)` (proved for `T_{O_K,δ}`) for a general curve ideal and an abstract Weil representation. Added to the paragraph before L16 the check that `(Lat)` holds for `T_{c,δ}` (`c cbar = N c O_K`, area `|δ|^2 N c sqrt(d)/2`) and that the proof of L9 uses only (W1), (W3), `(Lat)` and `e_0 ∈ Th(La_0)∖{0}`, so L9 holds verbatim in the general setting; L18 Step 3 and L21 Step 1 now refer to it. L18 base case: "(V1)" replaced by `e_0 ∈ Th(La_0)`.
4. **L13 Step 3, major (wrong pointer).** The pointer `GlobalTheory.CMNormPhi.phAt_mulBy_norm` (norm relation only for `a ∈ O_K` with `p ∤ N(a)`) was attached to the norm relation on all of `O_{K,p}`. Replaced by `GlobalTheory.CMEndo.endo_all` (`endInt ∧ phNorm ∧ beConj`), keeping `phAt_mulBy_norm` for the case `p ∤ α ᾱ`. The argument on the page (density of units, sum of two units, polarisation with `c = v_2 v_1' + v_2' v_1 ∈ Z_p`) was checked and is correct.
5. **L18 Step 1, minor.** "`L/M ≅ O_E/P ≅ C/M`" is inexact (`L/M ≅ O_E/Pbar`), and the deduction of `C^∨ = C` was implicit. Rewritten: `[C:M] = N P = [L:M]` and `[M^∨:M] = [L:M]^2 = [C:M]^2 [C^∨:C]`.
6. **Checked and sound, no change:** L12 (identities re-verified by sympy), L14, L15, L17 proofs, L19, L20, L21 Steps 1 to 5, L3, L6, L11, the ledger note. Minor points left: L20(a) Case 1 uses multiplicativity of `sgn` for `|M'|` (L19(b), cited later in the proof); L17(b) parenthetical on the coset identifications is terse but the bijections follow from (T2) to (T5) as stated.
7. **Ledger remarks.** None titled "Ledger". `res:P6.S9.R01.ledger` (titled "Note"): its three former items (I4deg, V_in, I2) are proved on the page by L12 to L21; confirmed. `res:P6.S9.R02.rem` ("The archimedean companion") calls itself a Ledger entry for `ArchSt` (unused in this section, used in Part XIII); unchanged, honest; its entry point `GlobalTheory.ArchNorm.norm_meanInf_posLog_le` dominates 7 declarations (its cited lemmas are shared and dominate 1 to 9 each).

### Build check
`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P6_S9_a.tex" --name P6_S9_a_ref4`: OK, 45 pages, 0 undefined control sequences, 0 multiply defined labels, 0 missing characters, 0 non-ASCII characters; 65/65 distinct `\cref` targets are local labels or in `label_index.tsv`.
