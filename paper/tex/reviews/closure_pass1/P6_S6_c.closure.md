# Closure report: P6_S6_c (closing editor, job P6_S6_c, 2026-11-30)

Ledger remarks before: 8. After: 2 (`res:P6.S6.R19.ledger`, `res:P6.S6.R26.ledger`, both rewritten to state only what remains). Build `P6_S6_c_close`: OK, 39 pages, 0 undefined control sequences, 0 multiply defined labels; every undefined reference is a label of another file present in label_index.tsv. Details per item, Lean declarations read and the new pointers: section "CLOSURE" and "DELEGATED TO THE FORMALIZATION (closure pointers)" of `sections/P6_S6_c.evidence.md`.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P6.S6.R15.ledger | existence of Weil data (steps of `exists_isWeilDatumO` not read) | 2 | cited A.5.1 (c); proof sentence describes the from-scratch Lean construction (product of local Weil representations and Fock model, then twist), pointer; remark deleted |
| res:P6.S6.R15.ledger | RefCheck A.5.1 vs (W1)-(W6) | 2 | citation made precise to A.5.1 (c); explicit existence clause requested from P15_S5 |
| res:P6.S6.R16.ledger | (i) integrability and Sobolev bound of the flattening | 4 | new R16.L1 (Sobolev seminorms, Heisenberg Taylor), R16.L5 (support, decay, pull-back integrability, rational sums of mixed coordinates); step (i) of the proof of R16 written |
| res:P6.S6.R16.ledger | (ii) intertwining with core Heisenberg operators | 3 | one sentence (equivariance of the two mixed models in the core variable; (Theta1)) + pointer |
| res:P6.S6.R16.ledger | (iii) criterion: Sobolev-bounded Heisenberg intertwiner gives theta functions | 4 | new R16.L2 (matrix coefficients of Sobolev-bounded forms are continuous and smooth; the criterion) with proof |
| res:P6.S6.R16.ledger | (c) joint continuity of flattened Weil translates | 4 | written: R16.L4 (a) + locally uniform majorant R16.L5 (b), (c) + dominated convergence |
| res:P6.S6.R16.ledger | (d) flattening at 0 = layer integral | 3 | one sentence (character factorisation, (Theta1)) + pointer |
| res:P6.S6.R16.ledger | blueprint root: local-model laws flatFB_holds / flatBF_of_laws / flatLaws_all | 1 | not used in this file; they belong to the flat dictionary of P6.S7.R18 (inputs (E7), (E4) of res:P6.S7.R18.Ledger); dropped here, request to P6_S7_c |
| res:P6.S6.R17.ledger | proofs of L2, L4 written from statements | 4 | printed proofs are complete; L2 checked against the Lean structure (Witt lemma `rational_frames_same_gram_one_unitary_orbit`) |
| res:P6.S6.R17.ledger | Witt's extension theorem without Appendix A entry | 2 | citation made precise (uncertain theorem number removed), Lean pointer; Appendix A request |
| res:P6.S6.R17.ledger | L1 (term laws) statement-read | 2 | mixed-model formulas (M1)-(M5) stated in the proof of L1, cited as classical (Kudla, Gan-Ichino), Lean pointers; (a)-(e) derived from them, (W3), (Theta1), R16.L4 (a); Appendix A request |
| res:P6.S6.R17.ledger | L3 (layers) statement-read | 4 | proof written: coordinates n_C n_B m, Haar uniqueness, fundamental domain, Tonelli |
| res:P6.S6.R17.ledger | base-term computation | 3 | one sentence (Tonelli/Fubini in the coordinates of L3) + pointer |
| res:P6.S6.R17.ledger | L5 absolute convergence | 4 | new R17.L6 (moderate growth of the term series) with proof; estimate written in L5 |
| res:P6.S6.R17.ledger | L5 class C_2 (dependent frames) | 4 | proof written: classes by the first relation a, invariance of the terms under the transvections u_a (decomposition m n_B n_C and (M1)-(M3)), averaging over the compact quotient of N_j |
| res:P6.S6.R17.ledger | RefCheck A.5.12 | 2 | dropped: A.5.12 (a) is the classical form of R18/R19, which are proved here |
| res:P6.S6.R18.ledger | R(e_W) = R_J (archive lemma statement-read) | 4 | already proved in the text; unchanged |
| res:P6.S6.R18.ledger | Step 1 kernel laws | 4 | new R18.L1 (equivariance of the BF flattening under R_J) with structured proof; Step 1 rewritten (invariances, continuity, integrand identity) |
| res:P6.S6.R18.ledger | Step 3 (ii) adaptedness of conj(e_B) | 4 | written ((vartheta1)-(vartheta4), transvection with e_B(u_a) = e(Tr s) != 1) |
| res:P6.S6.R18.ledger | Step 3 (iv) polynomial bound | 4 | written from R17.L3, R17.L4, R17.L6 |
| res:P6.S6.R18.ledger | Step 4 absolute integrability | 3 | one sentence (continuous, invariant, bounded on a set of finite measure) + pointer |
| res:P6.S6.R19.ledger | (a)(i) continuity/invariance of k and FB-flattening equivariance | 5 | kept in the rewritten Ledger |
| res:P6.S6.R19.ledger | (a)(ii) application of R17 to (W,V): base point, adaptedness, identification with t, exchange | 5 | kept in the rewritten Ledger |
| res:P6.S6.R19.ledger | (b) paired kernel continuous and rationally invariant | 3 | written in the proof with pointer (R16.L4, substitution v -> v gamma) |
| res:P6.S6.R19.ledger | (c) quasi-periodicity of hand_BF | 3 | written in the proof with pointer (properties of the link map, R16.L4) |
| res:P6.S6.R19.ledger | (c) formula for K_Xi through omega_0 | 3 | one sentence ((W2), evaluation at 0) + pointer |
| res:P6.S6.R19.ledger | (c) link identities kappa(p_S) = p_T^L, c_T^L = -c_S | 3 | one sentence (matrix algebra from the link conditions) + pointer |
| res:P6.S6.R21.ledger | (J) joint continuity of Weil translates | 4 | new R16.L4 (a) with proof (uniform level, derivative bound, (W4)) |
| res:P6.S6.R21.ledger | (S) sup bound on compact sets | 4 | new R16.L3 (a) with proof (derivatives through omega by (W2), unitarity (W5), Sobolev inequality on a cube) |
| res:P6.S6.R21.ledger | (R) rational substitution | 3 | R16.L4 (b), two-line proof from (W2), (W3) |
| res:P6.S6.R21.ledger | L1 (a), (b) tensor rules for orthogonal sums | 2 | cited as classical (Kudla 1994; Harris-Kudla-Sweet 1996), Lean pointers; Appendix A request |
| res:P6.S6.R21.ledger | L1 (c) superposition of slices | 4 | proof written (theta criterion R16.L2 (b); unitarity argument) |
| res:P6.S6.R21.ledger | L2 (a), (b) source line versus target line | 2 | cited as classical (Kudla 1984 seesaw), Lean pointers; Appendix A request |
| res:P6.S6.R21.ledger | L2 (c), (d) written from statements | 4 | printed proofs complete; unchanged |
| res:P6.S6.R21.ledger | (a), (b) of R21 (contracted kernel is a theta function in each variable) | 4 | proof written (superposition of slices, L1 (c)) |
| res:P6.S6.R21.ledger | comparison with A.5.1 pending | 2 | dropped; classical citations made precise, requests filed |
| res:P6.S6.R25.ledger | index homonyms tail, com, last; archive names rd, psi | 1 | no mathematical content; recorded in the evidence file |
| res:P6.S6.R25.ledger | discrete-series models and K-finite vectors (DSModel) | 1 | cited P6.S3.R01 (4) |
| res:P6.S6.R25.ledger | multiplicity spaces (MultT) | 1 | cited P6.S3.R01 (6) with the level set and character made explicit |
| res:P6.S6.R25.ledger | Fock vacuum condition (IsVacO) | 1 | cited P6.S3.R01 (9), (10); condition written out in (tup) |
| res:P6.S6.R25.ledger | lattice vacuum (IsLatVac) | 1 | cited P6.S3.R01 (10), (8); written out for real bi-vacuum kernels |
| res:P6.S6.R25.ledger | Fock pure tensors (pureTensorO) | 1 | cited P6.S3.R01 (9) |
| res:P6.S6.R25.ledger | axioms of definite data (DefSp.Is) | 1 | unfolded in (com); signature cited to P4.S1.R02 (a) |
| res:P6.S6.R26.ledger | R26.L1 (reduction to Fock vectors) with BiAct, CenFock, LiftSum | 5 | assembly outline printed in the proof of R26.L1; Ledger rewritten with entry points and sizes |
| res:P6.S6.R26.ledger | "subject of later units" | 1 | replaced by the user P6.S6.R30 |

## CHANGED OR ADDED RESULTS

- res:P6.S6.R16.L1 added: Sobolev seminorms of theta functions; continuity and differentiability of Heisenberg translation in these seminorms.
- res:P6.S6.R16.L2 added: matrix coefficients of Sobolev-bounded forms are continuous and smooth; criterion for a Heisenberg intertwiner to produce theta functions.
- res:P6.S6.R16.L3 added: uniform sup bound on compacts, local derivative bound, polynomial growth of Sobolev seminorms, and uniform level for Weil translates.
- res:P6.S6.R16.L4 added: joint continuity of (p,w) -> (omega(p)f)(w); rational substitution.
- res:P6.S6.R16.L5 added: support, Schwartz decay, pull-back integrability and rational summability of mixed coordinates.
- res:P6.S6.R16.L6 added: Weil operators commute with dominated integrals of continuous families of theta functions.
- res:P6.S6.R17.L6 added: moderate growth of the sum of the absolute values of the mixed-model terms of omega(varpi g,h)Phi.
- res:P6.S6.R18.L1 added: equivariance of the BF flattening under iota_B(U(H)) x N_W iota_J(U(W_0)).
- res:P6.S6.R25 changed: definition made precise (axioms of definite data unfolded; multiplicity spaces, lattice and Fock vacua, Fock pure tensors cited to P6.S3.R01; real bi-vacuum condition written out).

## STILL OPEN

- res:P6.S6.R19.ledger. What: in the proof of R19 (a), step (i) (the FB-flattening equivariance under R_B giving the third law, continuity and Gamma-invariance of k) and step (ii) (the application of R17 to (W,V): base point x_0 with R(x_0) = R_B, adaptedness of vartheta_{h_0}, identification of the flattened term with the pairing t, exchange of integrals). Lean entry points: `GlobalTheory.T.unfoldedFunction_eq_besselPeriodIntegrand` (resting on `GlobalTheory.T.jacobiToBesselFlat_intertwines_weilAction`, `GlobalTheory.T.flatSchwartz_targetUnipotent_conj_besselCharacter`), `GlobalTheory.T.unfoldedBessel_continuous_leftInvariant`, `GlobalTheory.T.fourierJacobiPeriod_lift_eq_integral_unfolded`, `GlobalTheory.T.fourierBesselBasePoint_isUnfoldingBasePoint_spec`, `GlobalTheory.T.fourierBesselThetaIntegrand_isUnfoldingTheta`, `GlobalTheory.T.unfoldedTerm_basePoint_eq_flatMap_pairing`. Size: about 300 lines of proof in the provers (13 + 27 + 27 + 25 + 92 + 103), plus the two FB equivariance lemmas.
- res:P6.S6.R26.ledger. What: the proof of the first statement of R26.L1 (uniform reduction of a double definite lift to Fock vectors). Lean entry points: `GlobalTheory.SeeSaw.fockRed_uniform` (assembly, read), `GlobalTheory.CenAvg.exists_central_average_uniform`, `GlobalTheory.T.realCentre_acts_by_character_on_isotypic_slices`, `GlobalTheory.T.exists_uniform_isotypic_average_real_centre`, `GlobalTheory.T.centralEigen_realDatum_finite_sum_fockProducts`, `GlobalTheory.T.doubleLift_fockSum_eq_sum_iteratedLifts`, and the laws `GlobalTheory.SeeSaw.BiAct` (prover `biAct_all`), `GlobalTheory.SeeSaw.CenFock` (prover `CenFockPf.cenFock`), `GlobalTheory.SeeSaw.LiftSum` (prover `LiftSumProof.liftSum`). Size: about 140 dominated declarations.

## APPENDIX A REQUESTS

**(1) Witt's extension theorem for hermitian spaces.** Let E/E^+ be a separable quadratic extension of fields of characteristic 0 with conjugation a -> a-bar, W a finite-dimensional E-vector space with a non-degenerate hermitian form h, and U_1, U_2 subspaces of W. Every E-linear bijection phi: U_1 -> U_2 with h(phi u, phi u') = h(u, u') for all u, u' in U_1 extends to an isometry of (W, h). Form used (proof of res:P6.S6.R17.L2): if y, y_0 in M_{w x rho}(E) have E-linearly independent columns and y^* G_W y = y_0^* G_W y_0, there is delta in U(W)(E) with delta y_0 = y. Reference: W. Scharlau, Quadratic and Hermitian Forms, Grundlehren der mathematischen Wissenschaften 270, Springer 1985, Chapter 7 (Witt's theorem for hermitian forms). The formalization proves the form used (`GlobalTheory.T.rational_frames_same_gram_one_unitary_orbit`).

**(2) The mixed model of the Weil representation along a Witt decomposition (lattice-model form).** Let S, T be hermitian spaces over E/E^+, h = (e, e', i_0) a hyperbolic decomposition of S with core S_0 and index rho (notation of res:P6.S6.R13 (d)), omega a Weil datum for (S,T) and omega_0 a Weil datum for (S_0,T) with the same standard character e and the same splitting characters, and M^src the mixed coordinate of res:P6.S6.R13 (l) formed with a covolume-one datum on M_{t x rho}(A_E). For every theta function f for (S,T), x in M_{t x rho}(A_E), skew-hermitian c, b in M_{rho x s_0}(A_E), a in GL_rho(A_E), g_0 in U(S_0)(A), delta in U(T)(A): (i) M^src(omega(n_C(c),1)f)(x) = e(q(c,x)) M^src(f)(x), q(c,x) = (1/2)<x e'^* G_S, x c e^* G_S>; (ii) M^src(omega(n_B(b),1)f)(x) = H(xb) M^src(f)(x); (iii) M^src(omega(m(a),1)f)(x) = chi_T(det a)^{-1} |det a|^{t/2}-type scalar times M^src(f)(xa) (the scalar depends only on det a and equals 1 when det a = 1); (iv) M^src(omega(iota_h(g_0),1)f)(x) = omega_0(g_0,1) M^src(f)(x) and M^src(omega(1,delta)f)(x) = omega_0(1,delta) M^src(f)(delta^{-1}x); (v) every M^src(f)(x) is a theta function for (S_0,T), and sum over x in M_{t x rho}(E) of M^src(f)(x)(w_0) = f(i_0 w_0 p_0), the series being summable; (vi) the analogous formulas for the target mixed model M^tgt along a hyperbolic decomposition of T. Reference: S. Kudla, Notes on the local theta correspondence (lecture notes, 1996), the mixed model of the Weil representation (no section number given: to be supplied by the Appendix editor). Used in res:P6.S6.R17.L1, res:P6.S6.R17.L5, res:P6.S6.R18.L1. The formalization proves them for arbitrary Weil data (`GlobalTheory.T.mixedModelFormulasWittSource_proof`, `GlobalTheory.T.mixedModelFormulas_wittTarget`, `GlobalTheory.T.mixedCoordinates_of_thetaFunction_are_thetaFunctions`, `GlobalTheory.T.heisenbergOperator_thetaFunctional_mixedSourceModel`).

**(3) Compatibility of Weil data with orthogonal sums.** Let o: S = S_1 (+) S_2 be an orthogonal decomposition of hermitian spaces, T a hermitian space, e standard, and omega, omega_1, omega_2 Weil data for (S,T), (S_1,T), (S_2,T) with splitting characters (chi_1 chi_2, chi_T), (chi_1, chi_T), (chi_2, chi_T). Then for all theta functions f_1, f_2 for (S_1,T), (S_2,T) and all a in U(S_1)(A), b in U(S_2)(A), h in U(T)(A): omega(o(a,b),h)(f_1 box f_2) = omega_1(a,h) f_1 box omega_2(b,h) f_2, and for every theta function f for (S,T) the slice formula of res:P6.S6.R21.L1 (a) holds; likewise for an orthogonal decomposition of the target. References: S. Kudla, Splitting metaplectic covers of dual reductive pairs, Israel J. Math. 87 (1994) (product formula for the splitting cocycles); M. Harris, S. Kudla, W. J. Sweet, Theta dichotomy for unitary groups, J. Amer. Math. Soc. 9 (1996), section 1. Used in res:P6.S6.R21.L1, res:P6.S6.R21, res:P6.S6.R22. Formalized: `GlobalTheory.T.thetaTensorRule_orthogonalSum_source`, `GlobalTheory.T.thetaTensorRule_targetOrthogonalSum`.

**(4) Exchange of source and target for a line.** Let L, L' be hermitian spaces of the same rank l, lambda in M_{l x l}(E) with lambda^* G_L lambda = epsilon xi_0 xi_0-bar G_{L'} (epsilon = +1 or -1), S a hermitian space, kappa(w) = -xi_0^{-1} G_S^{-1}(lambda w)^* G_L for w in W(S,L'), omega a Weil datum for (L,S) with characters (chi_z, chi), omega' one for (S,L'). If epsilon = -1 and omega' has characters (chi', chi_z^{-1}), then f o kappa is a theta function for (S,L') and omega'(h,1)(f o kappa) = (omega(1,h)f) o kappa; if epsilon = +1 and omega' has characters (chi', chi_z), the same holds with complex conjugates. Reference: S. Kudla, Seesaw dual reductive pairs, in Automorphic Forms of Several Variables, Progr. Math. 46 (1984); the case epsilon = -1 is the ingredient named in the proof of res:A.5.12 (b). Used in res:P6.S6.R21.L2, res:P6.S6.R21, res:P6.S6.R22. Formalized: `GlobalTheory.T.weilRep_sourceLine_eq_opposite_targetLine`, `GlobalTheory.T.weilRep_conj_sourceLine_eq_targetLine`.

**(5) Irreducibility of the Heisenberg representation on functions with the theta transformation law.** Let S, T be hermitian spaces, e standard, (mu, F) a covolume-one datum on W(S,T) = M_{t x s}(A_E). If q: W(S,T) -> C is continuous, satisfies q(gamma + w) = e(-(1/2)<gamma,w>) q(w) for all rational gamma, and the integral over F of q times the conjugate of f vanishes for every theta function f for (S,T), then q = 0. Reference: A. Weil, Sur certains groupes d'operateurs unitaires, Acta Math. 111 (1964) (uniqueness of the Heisenberg representation; the rational points form a self-dual lattice for (w,w') -> e(<w,w'>)). Used in res:P6.S6.R16.L6. Formalized: `GlobalTheory.T.eq_zero_of_orthogonal_all_thetaFunctions`.

## REQUESTS TO OTHER FILES

- P6_S7_c.tex, `res:P6.S7.R18.Ledger`, inputs (E7) and (E4): the place-by-place flat dictionary (`GlobalTheory.FlatPlace.big_placeAt`, via `GlobalTheory.DblStepLoc.contr_flat_expand` and `GlobalTheory.LastStepOne.first_step_flat`) and `GlobalTheory.RowOneCos.offAt_of_shape` (via `GlobalTheory.RowOneCos.inBig_fb`) rest on the local-model flattening laws `GlobalTheory.LocMod.flatFB_holds` (dominated subtree 212), `GlobalTheory.FlatBFLoc.flatBF_of_laws` (210) and `GlobalTheory.FlatLawsDuality.flatLaws_all` (7). The blueprint listed the first as a root of P6.S6.R16, but no result of P6_S6_c uses them; (E7), (E4) should name them among their inputs so that they are accounted for where they are used.
- P15_S5.tex, `res:A.5.1` (c): the printed clause describes the properties of "a Weil datum" but does not state its existence; P6.S6.R15 uses the existence (for every standard character and every pair of characters with chi|A^x = eta^s, chi'|A^x = eta^{s'} there is a Weil datum with (W1)-(W6)), which is on the Lean line of A.5.1 (`GlobalTheory.Published.WeilRepresentationExists`). An explicit existence clause would make the citation exact.
- P16_S13_a.tex (Appendix D): the Ledger remarks `res:P6.S6.R15.ledger`, `res:P6.S6.R16.ledger`, `res:P6.S6.R17.ledger`, `res:P6.S6.R18.ledger`, `res:P6.S6.R21.ledger`, `res:P6.S6.R25.ledger` no longer exist; `res:P6.S6.R19.ledger` and `res:P6.S6.R26.ledger` remain with reduced content.
- P6_S6_d.tex, proof of `res:P6.S6.R30` (input (1)): it refers to "the ledger" of R26; the remaining open item is exactly R26.L1 as described in `res:P6.S6.R26.ledger`.

## EDITORS' ITEMS

- Notation changes forced by C.1/C.2 (psi -> e, A -> H, T -> Upsilon, rd -> r, etc.): applied (already in the text); nothing further.
- "theta function" and "Weil datum" defined in R13 although P6.S3.R01 (8) also defines them: dismissed here (a merge of definitions across files is a blueprint/editorial decision outside this file; both definitions agree).
- Census homonyms and unresolved names (FlagMeas.flagN, Per.besPer, Step, Link, jacS, DStep, omT, tup, loc, LocFin, real, val): dismissed (blueprint-only; recorded in the evidence file).
- R16 root disagreement (local-model laws): applied as a request to P6_S7_c (see above); removed from this file's Ledger.
- R17 Witt's theorem without Appendix A entry: applied (Appendix A request (1); unverified theorem number removed from the citation).
- Origin R marks on R17, R18, R19, R22 while the proofs follow the formalization: dismissed (marks must be kept).
- W6 reuse of reserved letters across the chunk: dismissed as a renaming (editorial decision); no new clash introduced by this closure (letters chosen to avoid R, B, m, M).
- Deps listed in the blueprint but not used (P4.S3.R11d, P4.S4.R00a, A.4.3, P3.S1.R19, P1.S5.R09, ...): dismissed (blueprint-only).
