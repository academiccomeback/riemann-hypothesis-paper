# Closure report: P6_S6_c (second closing pass, job P6_S6_c, 2026-12-02)

Ledger remarks before: 2 (`res:P6.S6.R19.ledger`, `res:P6.S6.R26.ledger`). After: 0 (both deleted; every item written). Build `P6_S6_c_close`: OK, 52 pages (39 after the first pass), 0 undefined control sequences, 0 multiply defined labels; every undefined reference (32 occurrences, 11 labels) is a label of another file present in label_index.tsv. Per-item Lean evidence (PROOF-READ / STATEMENT-READ) and the new pointers: sections "CLOSURE (second closing pass ...)" and "DELEGATED TO THE FORMALIZATION (second closing pass)" of `sections/P6_S6_c.evidence.md`. The first-pass report is kept in `reviews/closure_pass1/`.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P6.S6.R19.ledger | (1a) equivariance of the FB flattening under R_B = N(A) iota_B(U(H)(A)) and under the Jacobi core | 4 | new lemma res:P6.S6.R19.L2 (pointwise formula (P) from the source/target mixed-model formulas at y = 0; Weil operators through the U-integral by R16.L6; substitution u -> gamma u with e_U(gamma) = e_B(varpi)) |
| res:P6.S6.R19.ledger | (1b) continuity, Gamma-invariance and Bessel-integrand law of k in step (i) | 4 | written in step (i) of the proof of R19 (a): law from R19.L2; invariance from R19.L1 (c) and (b); continuity of the pairing Pi(h_0,h) and parameter integral over the compact quotient |
| res:P6.S6.R19.ledger | (2a) base point x_B with R(x_B) = R_B | 4 | new lemma res:P6.S6.R19.L1 (Gram matrix, base point, q(c,x_B) = q(c,x_zeta), R(x_B) = R_B, e_B(varpi) = e_U(u), rationality) |
| res:P6.S6.R19.ledger | (2b) adaptedness of the Jacobi kernel vartheta_{h_0} | 4 | new lemma res:P6.S6.R19.L3 (operators J(varpi) = e(c_S)H(p_S), laws (J1)-(J4), transvection m(1 + t a eps_{j+1}^T)); first-pass definition of vartheta_{h_0} corrected (factor conj(e_N) restored) |
| res:P6.S6.R19.ledger | (2c) identification fl_vartheta(x_B; .) = pairing with Y(h_0,.) | 4 | new lemma res:P6.S6.R19.L4 (Heisenberg integral by change of variables, Haar uniqueness and periodicity; Fubini with the majorant of R16.L5) |
| res:P6.S6.R19.ledger | (2d) exchange of the integrals over h_0 and B | 4 | written in step (ii) of the proof of R19 (a): integrability on F_{W_0} x B from the polynomial bound of R18 Step 3 (iv) at x_B, the bound of R19.L4 and Fubini over the compact quotient |
| res:P6.S6.R26.ledger | law (i) BiAct: two-variable Weil actions (bi-theta preserved, commutation, joint continuity) | 4 | new lemma res:P6.S6.R26.L2 (join with X''^-, superposition R21.L1 (c), orthogonality + irreducibility, four-block embedding for continuity) |
| res:P6.S6.R26.ledger | law (ii) CenFock: central-eigen lattice vacua are Fock vectors of bounded degree | 4 | new lemmas res:P6.S6.R26.L3 (a)-(d) (central weights, equal scalars, totality, elementary properties) and res:P6.S6.R26.L4 (orthogonal projection + eigencharacter orthogonality + totality); classical inputs (uniqueness of the vacuum, density of Fock vectors) cited with LeanRef and Appendix A requests |
| res:P6.S6.R26.ledger | law (iii) LiftSum | 3 | res:P6.S6.R26.L3 (e), one sentence + pointer `GlobalTheory.SeeSaw.LiftSumProof.liftSum`; second statement of R26.L1 now cites it |
| res:P6.S6.R26.ledger | central average in the source `CenAvg.exists_central_average_uniform` | 4 | new lemma res:P6.S6.R26.L5 |
| res:P6.S6.R26.ledger | centre of the middle group acts by a character `realCentre_acts_by_character_on_isotypic_slices` | 4 | new lemma res:P6.S6.R26.L6 (a) (equal-scalar trick, R26.L3 (b), R26.L4) |
| res:P6.S6.R26.ledger | isotypic average in the middle variable `exists_uniform_isotypic_average_real_centre` | 4 | new lemma res:P6.S6.R26.L6 (b) (finite-rank decomposition, average over Z_{X'}, invariance of the bi-lift) |
| res:P6.S6.R26.ledger | decomposition into Fock products `centralEigen_realDatum_finite_sum_fockProducts` | 4 | new lemma res:P6.S6.R26.L7 (a) |
| res:P6.S6.R26.ledger | bi-lift of a Fock sum `doubleLift_fockSum_eq_sum_iteratedLifts` | 3 | res:P6.S6.R26.L7 (b), two sentences + pointer `GlobalTheory.SeeSaw.biLift_biComb_fockSum`; proof of R26.L1 rewritten as the assembly (1)-(4) of L5, L6, L7 |

## CHANGED OR ADDED RESULTS

- res:P6.S6.R19.L1 added: x_B is a base point with Gram matrix that of x_zeta, q(c,x_B) = q(c,x_zeta), Gr(x_B)a = 0 => a_{sigma+1} = 0; R(x_B) = R_B and e_B(varpi) = e_U(u) when varpi iota_B(h_1) x_B = x_B u; rationality of u and of the components of rational elements of R_B.
- res:P6.S6.R19.L2 added: (a) flat_FB(omega(iota_J(g), iota_B(h_1))Psi) = omega_0(g, o(h_1,1)) flat_FB(Psi); (b) flat_FB(omega(1,varpi)Psi) = conj(e_B(varpi)) flat_FB(Psi) for varpi in N(A).
- res:P6.S6.R19.L3 added: for continuous Y_0 with (Theta1), vartheta_{Y_0} = conj(e(c_S) Y_0(p_S) e_N) is adapted to (h_W, x_B), continuous, bounded by sup|Y_0|, with vartheta_{Y_0}(n_B(b)m(u)) = conj(e_U(u)) conj(Y_0(x_zeta b)).
- res:P6.S6.R19.L4 added: fl_{vartheta_{Y_0}}(x_B; Psi) = pr_{Y_0}(Psi) = integral over F_L of flat_FB(Psi)(i_L v) conj(Y_0(v)), with the bound by M times the double integral of |M^src(Psi)(x_B u)(x_B b)|.
- res:P6.S6.R26.L2 added: for Weil data omega_a, omega_b and a bi-theta function C, the one-variable actions give bi-theta functions, commute, and the iterated action is jointly continuous in (p,q,u,v).
- res:P6.S6.R26.L3 added: for a kernel datum k w.r.t. definite data x, y: (a) central weights wt_alpha of the Fock monomials (unit, finitely many per character); (b) omega_k(c1, c1) acts on all pt^0_k(P) by one scalar; (c) a lattice-vacuum theta function orthogonal to all pt^0_k(P) is 0; (d) pt^0_k(P) is a lattice-vacuum theta function and comb_c commutes with Fock tensors; (e) Lift_k(P) preserves continuous automorphy and is linear on finite sums.
- res:P6.S6.R26.L4 added: lattice-vacuum theta functions on which omega_k(z,1), z in Z_X, acts by chi(z) are pt^0_k(P) with P in a finite-dimensional space W_chi.
- res:P6.S6.R26.L5 added: averaging a real bi-vacuum kernel over the archimedean centre of U(X) gives a real bi-vacuum kernel with a central character in the first variable and leaves the bi-lift of functions with central character chi unchanged, uniformly in the kernel data agreeing with k_0 at archimedean pairs.
- res:P6.S6.R26.L6 added: (a) the archimedean centre of U(X') acts by a character on the first-variable slices of a central-eigen bi-vacuum kernel; (b) averaging in the middle variable gives a bi-vacuum kernel with central characters in both variables and the same bi-lifts, uniformly in the kernel data.
- res:P6.S6.R26.L7 added: (a) a bi-vacuum kernel with central characters in both variables is a finite sum of products of Fock pure tensors on the vacua; (b) the bi-lift of such a sum is the sum of the iterated lifts.

## STILL OPEN

None. (No Ledger remark remains in P6_S6_c.)

## APPENDIX A REQUESTS

The five requests of the first pass (Witt's theorem for hermitian forms; the mixed model; compatibility with orthogonal sums; exchange of source and target for a line; irreducibility of the Heisenberg representation on functions with the theta law) stand; two new ones:

**(6) Uniqueness of the vacuum in the adelic lattice model.** Let E/E^+ be a CM extension, S, T hermitian spaces over E which are definite at every real place, with self-dual O_E-lattices L_S, L_T, Cartan signs s_tau, s'_tau = +-1 (s_tau G_{S,tau} positive definite, likewise for T) and orthonormal frames at the real places; let e be a standard character of A = A_{E^+}, and W(S,T) = M_{t x s}(A_E) with the Heisenberg operators H(w) and the theta law of res:P6.S6.R13 (b). If f, f' are theta functions for (S,T) which (i) are fixed by H(2u) for u in the group generated by the lattice conditions of res:P6.S3.R01 (10) and by H(u) for u in that group in the image of a split idempotent (res:P6.S3.R01 (8)), (ii) are Fock vacua at every real place tau for the Cartan involutions (killed by the annihilation operators an_tau(z) of res:P6.S3.R01 (9)), and (iii) have L^2 norm 1 on every covolume-one fundamental domain, then f' = c f with |c| = 1. Reference: the Stone-von Neumann theorem for the Heisenberg group of W(S,T) over A (Weil, Sur certains groupes d'operateurs unitaires, Acta Math. 111 (1964)), the one-dimensionality of the space of vectors fixed by a self-dual lattice in the Schroedinger model at a finite place, and of the Fock vacuum at a real place (R. Howe, theta-series and invariant theory, Proc. Sympos. Pure Math. 33 (1979), part 1; G. B. Folland, Harmonic Analysis in Phase Space, Annals of Math. Studies 122, Ch. 1). Used in res:P6.S6.R26.L3 (a), (b), (c). Formalized: `GlobalTheory.VacUnique.vacUniqueO`.

**(7) Density of the Fock vectors (Heisenberg translates of the vacuum in the closed span of the creation polynomials).** In the situation of (6), let vac be such a vacuum and pt^0(P) the Fock pure tensor of a polynomial P on vac (res:P6.S3.R01 (9)). If f is a theta function for (S,T) with integral over a covolume-one domain of f times conj(pt^0(P)) equal to 0 for every P, then the same integral against H(w)vac vanishes for every w in W(S,T) with trivial finite component. (Equivalently: the K-finite vectors of the Fock model, i.e. the polynomials in the creation operators applied to the vacuum, are dense in the space generated by the archimedean Heisenberg translates of the vacuum.) Reference: G. B. Folland, Harmonic Analysis in Phase Space, Annals of Math. Studies 122, Ch. 1 (the Fock/Bargmann model, completeness of the Hermite functions); R. Howe, Transcending classical invariant theory, J. Amer. Math. Soc. 2 (1989), section 1. Used in res:P6.S6.R26.L3 (c). Formalized: `GlobalTheory.T.orth_realHeisenbergTranslates_vacuum_of_orth_fock` (prover `GlobalTheory.FockRealOrth.orth_real_translate`).

## REQUESTS TO OTHER FILES

- P6_S6_d.tex, lines about 1237 and 1317 (proof of res:P6.S6.R32.L11 and the remark after it): they cite "the law (i) of \cref{res:P6.S6.R26.ledger}" for the commutation of the Weil bi-action. That Ledger no longer exists; cite \cref{res:P6.S6.R26.L2}~(b) (commutation) and (c) (joint continuity), (a) (bi-theta preserved). The label res:P6.S6.R26.ledger is removed, so these \cref become undefined until changed.
- P16_S15.tex, table rows at about lines 71-72: `res:P6.S6.R19.ledger` and `res:P6.S6.R26.ledger` no longer exist (both resolved in this pass); remove the two rows (and adjust any totals).
- P6_S6_d.tex, proof of res:P6.S6.R30 (input (1)): the first-pass request said that the remaining open item of R26 was R26.L1; R26.L1 is now proved (from res:P6.S6.R26.L2 to res:P6.S6.R26.L7), so any sentence there calling R26 conditional or ledgered should be removed.
- The first-pass requests to P6_S7_c (local-model flattening laws in (E7), (E4)) and to P15_S5 (explicit existence clause in res:A.5.1 (c)) stand.

## EDITORS' ITEMS

- No new line addressed to the editors in the evidence file since the first pass; the first-pass dispositions (notation forced by C.2 applied; double definition of theta function/Weil datum dismissed; census homonyms dismissed; R16 root disagreement filed to P6_S7_c; Witt's theorem filed to Appendix A; Origin R marks kept; W6 renaming dismissed; unused blueprint deps dismissed) are unchanged.
- Applied (fault found while editing): a tab character in the proof of res:P6.S6.R17 ("\mathcal A<TAB>imes\mathcal B", which printed "A imes B") corrected to "\mathcal A\times\mathcal B".
- Applied (correction of first-pass text): the adapted function used in the Fourier-Jacobi unfolding was printed without the factor conj(e_N(varpi)) of the Lean `GlobalTheory.Unf.FB.th`; it is now defined with that factor in res:P6.S6.R19.L3 and used in step (ii) of the proof of R19 (a).
