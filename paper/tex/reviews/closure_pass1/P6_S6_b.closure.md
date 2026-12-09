# Closure report: P6_S6_b (closing editor, job P6_S6_b, 2026-11-30)

Ledger remarks before: 3 (`res:P6.S6.R10b.Ledger`, items (i)-(x); `res:P6.S6.R10b.AssemblyLedger`; `res:P6.S6.R10c.Ledger`,
items (a)-(e)). After: 2 (`res:P6.S6.R10b.Ledger`, 3 items; `res:P6.S6.R10c.Ledger`, 5 items). The label
`res:P6.S6.R10b.AssemblyLedger` is kept on an ordinary remark "What the proof of R10b uses". Six lemmas added
(`res:P6.S6.R10b.L4` to `.L9`, about 11 pages). Build `P6_S6_b_close`: OK, 27 pages (was 16), 0 undefined control sequences;
every undefined reference is a label of another file present in the label index.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P6.S6.R10b.Ledger | (i) density of listed cusp forms in the weighted sup norm (`exists_sum_approx_pure_cusp_form`) | (4) | written: `res:P6.S6.R10b.L8` (K-finite averaging place by place; decomposition of a K-finite cusp form of type into values of (g,K)-multilinear maps; Casselman-Wallach globalisation); cited in the proof of L2 |
| res:P6.S6.R10b.Ledger | (ii) density of Fock vectors for every Sobolev norm (`fockDense`) | (2) | `res:P6.S6.R10b.L5`: Hermite density (Folland, Ch. 1); the formalization proves it from scratch (`dense_coord`); cited in L2 |
| res:P6.S6.R10b.Ledger | (iii) kernel bound for theta kernels (`thetaGrowth`) | (4) | written: `res:P6.S6.R10b.L4` (level multiple, cube bound by dilation, iterated 1-d Sobolev inequality, moving derivatives through the Weil datum, unitarity), exponents explicit; the display (eq. kb) moved there; L1 cites it |
| res:P6.S6.R10b.Ledger | (iv) closedness of type; listed forms have type; finite sums on definite nodes (`closure_model`, 563 dominated; `cusp_value_has_prescribed_type`; `isTypeAt_sum`) | (4) | written: `res:P6.S6.R10b.L7` (a)-(c), (a) as four steps (matrix coefficients via Casselman-Wallach; K-projections; closedness for fixed K-finite vectors; summation over K-types) |
| res:P6.S6.R10b.Ledger | (v) smoothness of lifts (`lift_isAutFunSm` via `IsKerSys.lift`; column case) | (4) | written: `res:P6.S6.R10b.L6` (kernel systems: differentiation under the integral, Gelfand finiteness by integration by parts and the Capelli/Howe equality of the centres, theta kernels form kernel systems) |
| res:P6.S6.R10b.Ledger | (vi) lifts of listed forms by Fock vectors are listed, (LC) (`twisted_thetaLift_cuspidal` -> `liftsCuspidal_of_functoriality`) | (5) | (LC) now defined in the grid paragraph and used by name; its derivation from the published inputs stays open: new Ledger (ii) |
| res:P6.S6.R10b.Ledger | (vii) definite nodes: decomposition into listed forms; column lifts of finite sums | (4) | written: `res:P6.S6.R10b.L9` (a) (dual frame of matrix coefficients, explicit multiplicity maps), (b) (central character, central averaging of the theta function, finite Fock sum, (LC)) |
| res:P6.S6.R10b.Ledger | (viii-a) grids realising a choice (`exists_gridPre`) and transfer statements (`lift_right_of_smooth`, ...) | (5) | kept: new Ledger (iii), with sizes |
| res:P6.S6.R10b.Ledger | (viii-b) size rows imply (Sz) (`sizes_of_sizeRows`) | (3) | pointer in the proof of (b) and of R10c (d) |
| res:P6.S6.R10b.Ledger | (viii-c) descending cusp step (`cuspStep_down_of_large_flipRun`) | (4) | written in the proof of R10b (b): part (a) for the (th) arrows of the realising grid plus transfer; constants 0, 0 |
| res:P6.S6.R10b.Ledger | (ix) smoothness, cuspidality, type of the lifts along (th), (up), (dn) | (4) | proof of R10b rewritten: L6 (with the conjugate Weil datum for (up)), L2-type approximations from L8 and L5, (LC), L3, L7 |
| res:P6.S6.R10b.Ledger | (x) the grid (`GridPre`, `GridPre.Is`); false forward reference to P6.S6.R43a, P9.S6.R01 | (5) | false reference removed (those results do not define grids); kept: new Ledger (i), stating which components and axioms are used and which are not described |
| res:P6.S6.R10b.AssemblyLedger | summary of (i)-(x), "remain to be written" | - | rewritten as an ordinary remark stating exactly what the proof uses; title changed |
| res:P6.S6.R10c.Ledger | (a) `pde_ne_q`, `guard` | (3) | pointers in the proof of (a) (wording corrected: p_de, p'_de prime to Q_S q) |
| res:P6.S6.R10c.Ledger | (a) five SumOK field lemmas (classes, flat-finiteness, expansions, kernel-pairing independence, flatA) | (5) | kept: new (a), with sizes |
| res:P6.S6.R10c.Ledger | (b) rationality of v_K (`vK_mem`) | (5) | kept: new (b), structure of the proof described |
| res:P6.S6.R10c.Ledger | (c) square estimates (three lemmas, six hypotheses) | (5) | kept: new (c) |
| res:P6.S6.R10c.Ledger | (d) matching grid, transport, Bessel convergence | (5) | kept: new (d); the step using old Ledger (vi) now cites (LC) |
| res:P6.S6.R10c.Ledger | (e) `thDn_act`, idempotence of e_0 on the composite lift | (5) | kept: new (e) |
| res:P6.S6.R10c.Ledger | (e) `sum_act` | (3) | pointer in the proof of (e) |

## CHANGED OR ADDED RESULTS

- res:P6.S6.R10b.D1 — changed: Heisenberg translation, level of a theta function, action (g,h).w = h w g^{-1}, and the two Weil-datum axioms used by L4 (intertwining of Heisenberg translations, L^2-unitarity on a fundamental domain) made explicit (`heisO`, `actO`, `IsWeilDatumO.om_heis`, `.om_unit`).
- res:P6.S6.R10b.L4 — added: kernel bound for theta kernels, explicit exponents (`thetaGrowth`, `thetaGrowthUnif`, `kernelBound`, `sobO_ne_top`).
- res:P6.S6.R10b.L5 — added: density of Fock vectors in the theta functions of a level for every Sobolev norm (`fockDense`).
- res:P6.S6.R10b.L6 — added: definition of kernel systems; (a) lifts of cusp forms are smooth automorphic (`IsKerSys.lift`); (b) theta kernels of a Weil datum form a kernel system (`isKerSys_thKer`).
- res:P6.S6.R10b.L7 — added: (a) type is closed under local uniform limits of the sigma_S-part (`automorphicForm_uniformLimit_discreteSeries_series`); (b) listed forms lie in that closure (`cusp_value_has_prescribed_type`); (c) finite sums of listed forms on totally definite nodes have type (`isTypeAt_sum`).
- res:P6.S6.R10b.L8 — added: density of listed cusp forms in the weighted sup norm (`exists_sum_approx_pure_cusp_form`).
- res:P6.S6.R10b.L9 — added: (a) cusp forms of type on totally definite nodes are finite sums of listed forms (`definite_unitary_cuspidal_decomposition`); (b) under (LC), column lifts of finite sums of listed forms are such sums (`smooth_of_theta_lift_finite_sum`).
- res:P6.S6.R10c — changed (notation only): in (d) the element of H_E is written \mathsf u (as in R10a) instead of u (fixed letter).
- (Not a numbered result, for the auditor's information: the paragraph "The grid" now defines the intertwiners It_alpha, finite vectors, the span M_N of the multiplicity maps of a node, and the property (LC) = `LiftsCuspidal`.)

## STILL OPEN

- res:P6.S6.R10b.Ledger (i): the grid of a real datum is not defined in full anywhere in the paper; components and axioms used are listed; Lean `GlobalTheory.Grid.GridPre`, `GlobalTheory.Grid.GridPre.Is` (defining file 565 lines; sub-structures GridSp, PlaceDat, Node, ArrS, ArrT, MeasDat).
- res:P6.S6.R10b.Ledger (ii): derivation of (LC) from the published inputs; Lean `GlobalTheory.T.twisted_thetaLift_cuspidal` -> `GlobalTheory.PairLift.liftsCuspidal_of_functoriality` (113 dominated; cone about 12,500), chain lowerTowerLifts_vanish_on_fock -> thetaLifts_cuspidal_of_lower_tower_lifts_vanish -> pairThetaLift_factors_through_intertwiner -> cuspAlong_of_pairLifts.
- res:P6.S6.R10b.Ledger (iii): realisation of a choice by a grid and transfer statements; Lean `GlobalTheory.GridJoin.exists_gridPre` (306 dominated), `GlobalTheory.RightArrowCusp.lift_right_of_smooth` (cone about 1,160), `GlobalTheory.FlipRun.ga_eq_of_match`, `GlobalTheory.T.thetaKernel_downward_testGrid_eq_sender_grid`, `GlobalTheory.T.isCuspTyped_testGrid_iff_sender_grid_conj`, `GlobalTheory.T.testGrid_measure_domain_downward_eq_sender`.
- res:P6.S6.R10c.Ledger (a): `GridChoice.sumOK_classes` (cone ~2,100), `sumOK_flat_fin_ex` (~1,500), `sumOK_ex` (~660), `GlobalTheory.T.gridKernelPairing_independent_of_expansion` (~1,300), `flatIntegrable_aaVac_of_conductor` (~650).
- res:P6.S6.R10c.Ledger (b): `GlobalTheory.RowTest.SumRat.vK_mem` (53 dominated; cone ~2,800).
- res:P6.S6.R10c.Ledger (c): `square_convolution_estimate`, `exists_integrable_translates_small_convolution`, `dominant_term_ne_zero` (cones 12,000-15,000, mostly shared).
- res:P6.S6.R10c.Ledger (d): `GlobalTheory.T.twist_row_lift_exists` (18 dominated; cone ~12,500), RowLift transport lemmas, `besselPeriodCorank_converges_column` (cone ~1,300).
- res:P6.S6.R10c.Ledger (e): `ThetaDownProjection.thDn_act` (11 dominated), `heckeProjector_idempotent_compositeLift`.
All objects of the R10c Ledger are defined in P6_S6_a (R08, R10a) only by the names of their formal definitions.

## APPENDIX A REQUESTS

The three classical facts cited by name in this file are proved from scratch in the formalization (pointers given in the text); entries are proposed so that the citations can point to Appendix A.

1. **Density of Hermite (Fock) vectors.** Let I be a finite set, let the real Heisenberg group of R^I x R^I act on S(R^I) by the Schrodinger representation rho, and let the Hermite functions be p(creation operators) applied to the Gaussian, p a polynomial. Then the span of the Hermite functions is dense in S(R^I) for every Schwartz seminorm, in particular for every seminorm f -> sum over words w of length at most d in the derivatives d rho(e_beta) of ||d rho(w) f||_{L^2}. The same holds in every unitary representation of the Heisenberg group with fixed central character for the smooth vectors fixed by a family of operators commuting with the action, with the vacua so fixed. Reference: G. B. Folland, Harmonic Analysis in Phase Space, Annals of Mathematics Studies 122, Princeton 1989, Chapter 1 (Hermite functions and the harmonic oscillator); Stone-von Neumann for the reduction to R^I. Used in `res:P6.S6.R10b.L5`; archive: `GlobalTheory.FockDensity.dense_coord`.

2. **Equality of the images of the centres in the Weyl algebra (dual pair (gl_n, gl_m)).** Let A be an algebra over C with elements x_{c beta}, d_{c beta} (c <= n, beta <= m) satisfying the canonical commutation relations [d_{c beta}, x_{c' beta'}] = delta_{cc'} delta_{beta beta'}, all other pairs commuting. For scalars lambda, lambda' let E = (sum_beta x_{c beta} d_{c' beta} + lambda delta_{cc'})_{c,c'} and E' = (-sum_c x_{c beta'} d_{c beta} + lambda' delta_{beta beta'})_{beta,beta'}. Then the subalgebra generated by the Gelfand invariants tr(E^{k+1}) (k >= 0), i.e. sum over i_0..i_k of E_{i_0 i_1} ... E_{i_k i_0}, equals the subalgebra generated by the Gelfand invariants of E'. Reference: R. Howe, Remarks on classical invariant theory, Trans. Amer. Math. Soc. 313 (1989), Sections 2-3 (images of the centres of U(gl_n) and U(gl_m) under the polarisation map coincide). Used in `res:P6.S6.R10b.L6`(b); archive: `GlobalTheory.T.adjoin_gelfandInvariants_dual_pair_eq`.

3. **K-types of the oscillator representation of a compact dual pair.** For positive definite hermitian spaces S, T over C (ranks n_S, n_T), the Weil representation of U(S) x U(T) on the Fock space of polynomials on M_{n_T x n_S}(C) is the direct sum over degrees, and the centre of U(S) acts on the homogeneous polynomials of degree l through a character depending only on l (times the fixed character det^{n_T/2} of the metaplectic cover); hence every vector of the Schwartz (smooth) model that is an eigenvector of that centre is a finite sum of polynomials times the vacuum. Reference: M. Kashiwara, M. Vergne, On the Segal-Shale-Weil representations and harmonic polynomials, Invent. Math. 44 (1978), Sections 1-2. Used in `res:P6.S6.R10b.L9`(b) (adelic version: theta functions of a totally definite pair); archive: `GlobalTheory.T.centreEigen_thetaFunction_finite_sum_fockPolynomials`.

## REQUESTS TO OTHER FILES

- P6_S6_a.tex (`res:P6.S6.R08`, `res:P6.S6.R10a`, `rem:P6.S6.R08.ledger`): the objects used by the remaining Ledgers of this file (grid choices with their classes, expansions, flat integrability and vectors; v_K; matched pairs, big and small kernels; the maps j_X, theta_down, e_0 of the real datum) are introduced there only by name. Defining them would allow the items of `res:P6.S6.R10c.Ledger` to be written. If P6_S6_a also defines the grids of a real datum (Lean `GlobalTheory.Grid.GridPre` with `GridPre.Is`), the paragraph "The grid" here should cite it and `res:P6.S6.R10b.Ledger` (i) can be dropped.
- P16_S13_a.tex (Appendix B table): add rows for the new results `res:P6.S6.R10b.L4` (`GlobalTheory.KernelSeminorm.thetaGrowth`), `.L5` (`GlobalTheory.FockDensity.fockDense`), `.L6` (`GlobalTheory.Mem.Lift.IsKerSys.lift`), `.L7` (`GlobalTheory.T.automorphicForm_uniformLimit_discreteSeries_series`), `.L8` (`GlobalTheory.CuspPureApprox.exists_sum_approx_pure_cusp_form`), `.L9` (`GlobalTheory.T.definite_unitary_cuspidal_decomposition`); `res:P6.S6.R10b.AssemblyLedger` is no longer a Ledger remark.
- P16 (Appendix D, if it lists the items of the former R10b Ledger as open): items (i)-(v), (vii), (ix) and part of (viii) are now proved in this file; the open items are those of the new `res:P6.S6.R10b.Ledger` (i)-(iii) and `res:P6.S6.R10c.Ledger` (a)-(e).
- P6_S7_b.tex: it uses (LC) under the same name; it may cite the definition of (LC) in the paragraph "The grid" of this file (before `res:P6.S6.R10b.L4`).

## EDITORS' ITEMS

- Evidence line 7 (number the extra items): dismissed (numbering is done by LaTeX).
- Evidence line 13 (fixed letters t, a, d, u against C.1): applied: the remaining u in `res:P6.S6.R10c` (d) replaced by \mathsf u (notation of R10a); new text uses rho, sigma, \mathsf n_S, \mathsf n_T.
- Evidence lines 67 and 212 (move D1 / the grid before this section, or keep the forward reference to P6.S6.R43a, P9.S6.R01): applied: the forward reference was false and is removed; the grid's status is stated in `res:P6.S6.R10b.Ledger` (i).
- Review summary ("not fully repaired: the grid ... defined only later"; "matched pairs and kernels ... at name level"): the first is now an exact open item (no false reference); the second remains in `res:P6.S6.R10c.Ledger` (c).
- Status sentences removed: "constructed only later (P6.S6.R43a, P9.S6.R01)", "the editors must move these definitions", "not reconstructed here", "which remain to be written", "statement-read input", "statement read" (R12 proof: replaced by a routine pointer).
