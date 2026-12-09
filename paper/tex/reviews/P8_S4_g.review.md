# Referee report: P8_S4_g.tex (Part VIII, Section 4 "The archimedean carrier", chunk 7 of 7; unit P8.S4.R31)

Referee: P8_S4_g referee. Every printed statement was compared with the Lean statement of its root and of the
definitions it uses (rhq.py sig/src, unfolded down to `KB.Pl`, `TBB.*`, `C.nAux`, `D.ptG/ptGG/ptMatN/ptEntry`,
`Q.IsPlace`, `M.Par.OK`, `S.ThB.*`, `BpJoin.*`, `B.XiExists/CoefBound/XiInt/RealPlaceData/IsHaarOn`, `Xi.*`,
`Mult1.*`, `CutBP.NFTopDomAll/NFHyp/NFTopDom/topD`, `KB.CutWord/InDDplus2`, `TBB.AdmW`, `WEnd.WBp/In91/gapY`,
`HypType`, `C7.LamInterlaces`, `MomL.mnr/momL`, `BranchingSupport.Num/IsFam`, `ZuckT/TensorDS`, `G2.thrS`, `S7.q0`).
Proof bodies read: `pointwise_bound_discreteSeries` (whole), `pointwise_bound_eigenfunction` (whole),
`thmBp_eigen_different_types` (whole), `thmBp_eig_eq` (whole), `topDensity_cut_dominated_all` (whole),
`top_density_dominated` (whole) with `dom_real_bound`, `wBp_of` (whole), `weighted_bound_rotated_uniform_of_cubic_threshold`,
`xiExists_of_in`, `xiExists_of`, `aStepBase_of`, `xiIntH`, `theoremM_of`, `minorsOn_of_DD`, `regularity_at_place_of_expansion`,
`thrS_lt`, `thrS_le`, `wave_inputs_of_hypotheses_global`. Computations redone by hand: Step 1(a),(b), Step 2 and
Step 4 of (A) (Hadamard bound, Iwasawa factorisation of the minors, conjugation by H, compactness of H_z); the Cartan
estimate 2rho(H) <= 2pq|H|_inf for U(p,q) and ||a|| >= e^{|H|_inf}; Step 1 and Step 4 of (B) (Schur orthogonality with the
linear-in-first convention, the exponent alpha - N^2 - 1 >= N^3 + 1 matching `StPairs`/`StBeConv`, both substitutions in
the minors); the numerical layer of (C) against `std_grid`, `num_of_stdHyp`, `num_fam`, `margin_arith_closing`
(C' = |C_h|+6, c = max(C_g(2r+2)^3, 200 delta)/2, a(h) = h/(8 sqrt(2(r+1)))); the bound 16n^2+16n+1 < 43n^2 (n >= 1).

Build of the draft: `build_section.py ... --name P8_S4_g_ref`: OK, 10 pages, 0 undefined control sequences, 0 multiply
defined labels, 20 undefined references (other chunks), 1 overfull box (51pt, a `\LeanRef`).

Completeness: the single unit P8.S4.R31 is present, labelled `res:P8.S4.R31`, with `\Origin{R}` and its `\Lean` line
(all 8 roots). The origin mark R is kept as instructed; by W4 (last clause: no reduction exists, prove following the
archive) this is allowed, and the remark `rem:P8.S4.R31.lit` explains why no published theorem covers the explicit forms.

Tally of the draft: 0 blockers, 6 majors, 12 minors. Unit verdict: MAJOR.

## P8.S4.R31: MAJOR

### Statement

(A) Correct. `B.XiExists`: for every real place datum and A >= AB = 2(k+r)(r+1)+1 there is Xi : Mat -> NNReal with
`CoefBound` (exists C real; F, F' a.e. strongly measurable; gN^A ||F|| <= c on G; lintegral of ||F(x^{-1} g y)|| ||F'(g)||
<= C c c' Xi x Xi y) and `XiInt D Xi 2` (measurability; finiteness over muW x muN and muW' x muN of
Xi(n h)(1+|lam_z n|)^{-2}, lam = Re(cStd * ell), cStd = -2i). C >= 0 and c, c' >= 0 in the text are harmless (c >= 0 is
forced by g = 1; C may be replaced by max(C,0)). The added sentence "one may take Xi = Xi_s ..." is a strengthening proved
by the printed proof (`xiExists_of` works for every s admissible for `AAt` and `BAt k r (1/2)`); phi_a = f_a = e_{N-1-a},
phi_r = (e_r + e_{r+k})/sqrt 2 (`phiV`, `epsV`, `esI`), s^0 = (2,...,2,k) (`s0`) checked.

(B) Correct. `Mult1.ThmM` with `IsDiag`, `SqIntG`, `SigData` (unitary, strongly continuous, topologically irreducible,
unit w, decay ||<w, sigma x w>|| <= Cw gN^{-a}), aM = 4 N^3, `Vfl`, `beOp` (Bochner integral of
<sigma(nh)u,u'> conj psi(n) pi(h^{-1})), `rk1 a b = (eta -> <b,eta>_Mathlib a)`, `IsSMapOn`. With Mathlib's
conjugate-linear-in-first inner product converted to the paper's linear-in-first convention, the printed formulas are
exact. The printed "converges absolutely" is an addition proved in Step 1 (`StPairs`, `StBeConv`).

(C) Correct. `BpJoin.ThmBpDS` with `StdHyp` (with T kappa^{-2r} in place of T), `AllGaps`, `GapAtLeast`, `ShapeS`,
`HasSeparatingGap` (index shift u = P.u(i+1) gives 1 <= l < k), `HasCut`/`IsCutS`, `InterlaceS`, `IsHCParam`, `eps48`,
`IsKFinCoefT`/`IsKFinCoefH`, `Rep.IsDS`; conclusion `TBB.ThmBpAt` (ENNReal inequality; G > 0 so no clipping matters).
All hypotheses (S1)-(S6), quantifier order (forall C_h, C_0 >= 0, exists C_4 >= 0, C_g0, forall C_g >= C_g0) checked.

(D) Correct. `pointwise_bound_eigenfunction`: `StdNum` (= SN; the per-l `GridNum` conditions collapse because k >= 2),
`Cases` (= Cs), `EigDec` (smooth on G, all `InCC A0 m`, Capelli eigen-relation), the two margins with
e = (2r+2)p0 + n0(r+1), `RegularityBoundBigCell`. Conditional on `BesselXiIntegrable` (= `XiExists`) and `ThmPActualCpt`,
both discharged (`besselXiIntegrable_holds`, `actualClasses_compactSupport`); Remark (a) says so.

(E) Correct up to finding F6 (weight) and F7 (terminology). `NFTopDomAll`/`NFHyp`/`NFTopDom`/`topD`, F_eps =
`cutF base chi (fpm p f id p0) eps` = chi(Gf/eps) Gf^{p0} f; `IsCut0`; `TBB.AdmW` = `KB.CutWord` + letters (+,y) or
(-,y+1), y in Y (not defined in the text: F7).

(F) Not exact: F3, F4, F5, F8. `WEnd.WBp` (gapY, `HypType` = half-integrality, `C7.LamInterlaces`, |u_i| <= b;
`KFinDSCoef`; `ThreeDimData.GapOK`; `MomL.mnr`); roots `wave_bessel_period_threshold` (t, Ct, `ZuckT`, `ZuckDualT`,
`In91`, Cb) and `uniform_bessel_rank_three_of_inputs` (`In91`, `OneBesselTor D Cgf` for all `D7`).

Setting paragraph: n_P, gauge, local points, energies, j, the gauge function checked against `C.nAux`, `C.Mlev`,
`D.ptG`, `D.ptGG`, `TBB.NP/Ew/jN2/bigPt/nPt/TTp/normC`, `Gf`, `Dmin`, `Zhat`, `fvec`; see F6, F7, F9, F16.

### Proof

(A) Steps 1, 2, 4 correct (redone). Step 3: the two induction theorems `AAt`, `BAt` are correctly stated; the base case
of (i) follows `aStepBase_of` (double K-averaging via `TBoth`, constant bound `ptw`, finiteness of int ||g||^{-A} from
`GNIntSharp`), with the classical Cartan integral formula cited (Helgason, ref to verify) and the exponent computation
correct; the induction steps are ledgered (L1), (L2) with their mechanism named. Acceptable as ledger (real arguments of
259 + 148 + 84 lines).

(B) Steps 1, 2, 4 correct (redone). Step 3 (the minors) is ledgered (L4) with a sketch that matches `minors_DD`
(theta-symmetry on D^infty) and `minorsOn_of_DD` (extension one variable at a time through `stRepro` and the growth bound
of `beOp(sigma(y)w, v)`, exponent a - N^2 - 1). Positivity (L3) is a real argument (`stBePos`, 97). Acceptable.

(C) Correct; follows `pointwise_bound_discreteSeries` line by line; the two analytic inputs are ledgered (L5), (L6).

(D), (E), (F): see F1, F2.

### Findings

- F1 (major). (D) proof: the description of the two cases is wrong. In `thmBp_eigen_different_types` (N_0 = 0) there is
  ONE auxiliary datum: `exists_place_other_right_type` gives a place datum q at the same parameter with l_0 := l, the same
  z, z', pi, pi', base frame, and a top lift in the class D^+ with a constant C_b; it is used for both slots of the
  three-places bound, with Wigner maps of degree 0 (`amapsShExists`, d = 0 (r+1)) and the grids of
  `grids_at_place_longCut_normaliserPositive`. In `thmBp_eig_eq` (N_0 = 30(r+1)^2+6) TWO place data are built
  (`wignerShiftedPlacesExist_proof`) at the parameters where u'_{l+1} is replaced by u'_{l+1}+N_0, resp. u'_l by u'_l - N_0,
  with shift operators of degree d = N_0(r+1). The text says the opposite ("two place data whose types are shifted at l"
  for N_0 = 0, "a single shift" for equal types). Fix: rewrite the paragraph following the two Lean bodies.
- F2 (major). (D), (E), (F): the main lines are absent. Each proof is one or two sentences plus a Ledger entry; no
  intermediate statement is on the page, contrary to the LEVEL OF DETAIL ("cover the whole main line ... rather than
  writing the first part in full and leaving the rest out"). The top-level assemblies are short and readable:
  (D) = the three-places bound (`capelli_eigenfunction_bound_three_places`, its hypotheses: three data sharing z, z',
  operator-degree condition, polynomial shift operators of degree d, decay margin with d, `AmapsSh`, big-cell regularity,
  wave and lift grids, eigen-relation, gaps 2c, normalisers prod(|y+lambda_s|+c)) + the case data of F1;
  (E) = `top_density_dominated`: top-density bound `top_density_le` + word bound `wordBound_smooth_decaying_coefficients`
  + cut-off derivative bound `ld_cut_pow` + the algebra `dom_real_bound` (L(1+2a) <= 2P_0) + integrability of empty-word
  densities `integrable_emptyWordDensity_decayingCoefficients` (where (A) enters) + loss of decay `class_lower_decay_holds`;
  (F1) = `wBp_of`: numerics (`num_of`, q_0 = (r+1)a + 40(r+1)^3 + (r+1)(r+2)), family from (I1), pointwise bound at the
  shifted parameters (end bounds `EndDiffW`/`EndEqW` + (I2a) + `uniqueness_global`), Zuckerman weighting `WAt.weighted`
  (factor (2N+1)^{2(r+1)a}), moment bound (I2b), final exponent count. Fix: write these main lines with their intermediate
  statements; keep the sub-results in the Ledger.
- F3 (major). (F) statement: the equal-type alternative of WB is "u = u'" for P.u, P.u' : N -> R (`M.Par`), i.e. equality
  of the whole sequences, while the text's parameter has u = (u_1,...,u_k); the printed WB(C_b) is stronger than
  `WEnd.WBp` and (F1) is then not what the formalization proves. Fix: types are sequences (u_i)_{i in N} (as in
  `res:P8.S4.R27.D2`(b)); only u_1..u_k enter except where stated, and in (F) equality means u_i = u'_i for all i.
- F4 (major). (F) statement imprecise (W2): the inputs (I) are described by content only and the conclusion of (F2)
  ("Theorem B rotated") and the one-Bessel-torus identity are not defined here (the former is defined in the later unit
  P8.S5.R14). Fix: state (I) precisely (`WEnd.In91` unfolded: the numerical condition `BranchingSupport.Num`, the family
  `IsFam`, the big-cell derivative expansion `CutBP.BigCellDerivativeExpansion`, the moment bound on `momL` with constant
  (C+12)); the one-Bessel-torus identity (`OneBesselTor`, about a point datum D7 and its local Bessel data) and
  `WeightedBoundRotatedUniform` stay by reference (cannot be unfolded within this unit; the editors should move (F2) after
  P8.S5.R14 or move the definition forward).
- F5 (major). (F2): q_0(epsilon) is never defined (only "0 <= q_0(epsilon) <= n"), so theta_0 is undefined; and the
  claim theta_0(n,epsilon) + 1 < 43 n^2 is false for n = 0 (theta_0 = 0); `thrS_lt` assumes 1 <= n. Fix:
  q_0(epsilon) = min(#{a : epsilon_a = +}, #{a : epsilon_a = -}) (`S7.q0`, `pOf`, `qOf`), add n >= 1.
- F6 (major). Weight n_P: Lean's energy uses sqrt(nPt) * sqrt(nPt) = max(nPt, 0) (`TBB.NP`, `Real.sqrt`), and nPt is
  negative when the last block has size 1, |t|^2 < T T' and k is even. The text calls the product "positive" and uses it
  in E^w; for non-empty words (E) its E^w can differ from Lean's on {G <= 0} (where Lean's E^w vanishes by
  `top_density_le`). Fix: define n_P as the positive part of the product and note that it is the product (> 0) where
  G_varpi > 0 (if the last block has size one, G = |det M^{(r)}|^2 (|t|^2 - T T')).
- F7 (minor). Definitions and terminology not aligned with `res:P8.S4.R27`: "model place datum" is R27's "top place
  datum" (D7(a); R27's "model place" (D6(e)) is a different notion); "operator-degree condition of order C_b" is R27's
  "top lift in the class D^+ with constant C_b" (D7(b), `KB.InDDplus2`); "admissible word of (varpi, Y)" is undefined
  (`TBB.AdmW`); "M_j the dimension attached to level j in R27" is not defined there (`C.Mlev`: M_j = k+1+2(r+1-j));
  "Harish-Chandra types" should be "types" of R27.D2(c) (`Q.IsType`); the real place datum and C(A,m) are re-defined
  although R27.D1(c),(g) define them (C.1.7), and C(A,m) is stated with a constant depending on the X's instead of
  uniform (`B.CCle`; equivalent by multilinearity). Fix: align names, define admissible words, give M_j, refer to R27.
- F8 (minor). (F): "lambda interlacing u and u'" undefined; `C7.LamInterlaces` = strictly decreasing and
  u_{i+2} < lambda_i < u_{i+1} (i+2 <= k), lambda_{k-1} < u_k. Fix: state it.
- F9 (minor). Conventions: Hilbert-space inner products must be linear in the first variable for the printed Schur
  relation and rank-one formula (Mathlib's are conjugate-linear in the first), while <,>_H is conjugate-linear in the first;
  neither is stated, nor the convention of ( , ). Fix: state both.
- F10 (minor). (B) Step 1 cites A.6.7 for Schur orthogonality of square-integrable representations; the classical
  statement belongs to A.6.1 (formal degree; the published-statement table attaches `SchurOrthogonalitySquareIntegrable`
  to A.6.1). Fix: cite A.6.1.
- F11 (minor). Notation: in (B) the vectors u, u', u_i of H clash with the types u_i of the same proposition, and Step 1
  uses a, b (letters with fixed meaning, C.1). Fix: rename the vectors of H to v, v', v_i, and the Schur vectors to w_i.
- F12 (minor). (A) Step 1(b): with <x,y>_H conjugate-linear in x, D'_l(x^{-1}g) = det(tau_{<=l}) D'_l(kappa^{-1}g),
  without the bar (immaterial: only absolute values are used). Fix.
- F13 (minor). (A): "admissible s" used in Step 1(a) is not defined; Step 4 asserts that conjugation by H_z preserves mu_N
  without reason (the modulus is a continuous character of the compact group H_z, hence 1); Step 3(ii) omits "for every
  Haar measure mu_N on N_r" (`BAt`). Fix.
- F14 (minor). (B) Step 4: in the first substitution of the minors the vectors (e_1,e_2,e_3,e_4) = (xi, eta, eta, xi) are
  not given. Fix.
- F15 (minor). (C), input (ii): the big-cell expansion also provides the a.e. measurability of c -> E(F_i)(beta(c)), used
  in the integration (`BigCellDerivativeExpansion`, `regularity_at_place_of_expansion`). Fix: state it.
- F16 (minor). The section mu(zeta) is described vaguely ("prescribed pairing zeta between the W_b-parts of z' and z");
  `IsSection`: smooth on |zeta|^2 > T_z T_z', mu(zeta)^* H_b mu(zeta) = H_b, <z_b, mu(zeta) z'_b>_H = zeta in the text's
  convention. Fix.
- F17 (minor). (D) proof: "their energies at level 0 converge ... by dominated convergence" is not supported by what was
  read (the domination (E) is an input of the three-places bound; where it is used was not traced). Fix: say only what is
  verified.
- F18 (minor). Build: overfull box 51pt from a long `\LeanRef`. Fix: allow breaks.

### Rules W1-W12, density

W7: no Lean identifier in the statement; the `\LeanRef` pointers are of kind (c) and were checked with sig: `det_of`
(DET, a constant version of Step 1(a)), `iwB` (IW: Gram-Schmidt in the totally isotropic span, then a unitary of
V_+ x V_- carrying the two frames, the halves being orthogonal of norm 2^{-1/2}: routine), `tBothH`, `coefStepC`,
`XI.side`, `xiExists_of`, `stBeConv`, `stBeEquiv`, `stBeHerm`, `hcParam_sub_integral`, `capelliParam_mem_int_add_half`,
`std_grid` (84 lines, numerics only), `num_of_stdHyp`, `num_fam`, `margin_arith_closing`, `regularity_at_place`, `thrS_lt`:
all state what the sentence says and are routine. W10/W11: no first-person voice of the authors; "we know no reference"
style respected. Density: (A)-(C) are at research-paper density; no textbook re-derivation to cut; (D)-(F) too thin (F2).

### Repair (done by the referee)

All findings fixed in `sections/P8_S4_g.tex` (see "REVIEW RESPONSES" in `P8_S4_g.evidence.md`), except the part of F4 that
cannot be done inside this unit: the one-Bessel-torus identity (`OneBesselTor`, a statement about a point datum D7) and the
uniform weighted bound (`WeightedBoundRotatedUniform`, the statement of the later unit P8.S5.R14) remain by reference in (F2).
The sub-results of (D), (E), (F) below the top-level assemblies remain Ledger entries (L7)-(L9). Rebuilt as `P8_S4_g`: OK,
14 pages, 0 undefined control sequences, 0 multiply defined labels, 28 undefined references (other chunks, Appendix A),
0 overfull boxes.
