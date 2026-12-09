# Closure report: P8_S5_d.tex (unit P8.S5.R07, Main row); job P8_S5_d+1

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P8.S5.R07.ledger | (L1) size statement (`Final.sz_sizesMain`, statement `Sz.SizesMain`) | (4) real argument | Written as `res:P8.S5.R07.L5`. Structured proof in 10 steps: orderings; numerology; mass formula; product of critical sizes; lower bound for critical sizes; factorisation of the envelope; factor bounds on the cut; envelope bound (A_0 <= 160); threshold products and Theta from below; final smallness. Routine layers delegated by pointers. |
| rem:P8.S5.R07.ledger | (L2) lattice sums for instantiated data (`Final.jx_instLatticeSums`, statement `J.InstLatticeSums`, with `SA.C.BoxSum`, `S6.*`, `J.FrameProducts`, `J.XIsLamOne`) | (4) real argument | Written as `res:P8.S5.R07.L3` (smoothed lattice-point count, constant 800) and `res:P8.S5.R07.L4` (A1) and (A12) with C_1 = 800*2^{5/2}). Classical inputs (trace dual = d^{-1}c^{-1}, N(d) = |disc|) cited with a reference. |
| rem:P8.S5.R07.ledger | (L3) Poisson summation statement (`Final.jx_poissonStepJoint`, from `Final.jx_poissonJoint`, `Final.poisson_summation_text`) | (4) real argument with a classical core | Written as `res:P8.S5.R07.L1` (Poisson summation with product decay; its proof follows the formalization and cites the uniqueness of Fourier series on tori, which the formalization proves as `Formalism.H.lattice_fourier_series`) and `res:P8.S5.R07.L2` (a Poisson input implies (A9)). |

The remark `rem:P8.S5.R07.ledger` keeps its label. It is retitled "The global inputs in the formalization", is no longer a Ledger remark, and records only where the formal conjuncts sit. The proof of P8.S5.R07 cites L2, L4, L5 at the places where it used (L1)-(L3).

## CHANGED OR ADDED RESULTS

- res:P8.S5.R07.L1 added: Poisson summation with product decay; (a) is stated without the sign hypothesis, a correctly proved stronger form of `F7.PoissonStepText`.
- res:P8.S5.R07.L2 added: a tower datum with a Poisson input satisfies (A9) (statement `J.PoissonStepJoint` with `PB.PoissonInput` unfolded).
- res:P8.S5.R07.L3 added: smoothed lattice-point count in a fractional ideal (statement `SA.C.BoxSum`, explicit constant 800).
- res:P8.S5.R07.L4 added: (A1) and (A12) for instantiated tower data (statement `J.InstLatticeSums`, explicit C_1 = 800*2^{5/2}; arbitrary maps u, u' and reals T, T', with (TT')^{-1/2} := 0 for TT' <= 0 made explicit).
- res:P8.S5.R07.L5 added: the size statement (statement `Sz.SizesMain`).
- res:P8.S5.R07: statement unchanged; only its proof now cites L2, L4, L5.

## STILL OPEN

None.

## APPENDIX A REQUESTS

1. Fourier series on tori with absolutely summable coefficients. Let V be a finite-dimensional real inner product space with the Lebesgue measure of an orthonormal basis. Let Lambda be a full lattice in V with covolume covol(Lambda) and dual lattice Lambda^* = {mu : <mu, lambda> in Z for all lambda in Lambda}. Let F: V -> C be continuous and Lambda-periodic, with Fourier coefficients c_mu = covol(Lambda)^{-1} int_{V/Lambda} F(y) exp(-2 pi i <mu, y>) dy (mu in Lambda^*). If sum_mu |c_mu| < infinity, then F(x) = sum_mu c_mu exp(2 pi i <mu, x>) for every x in V, the series converging absolutely and uniformly. Reference: E. M. Stein and G. Weiss, Introduction to Fourier Analysis on Euclidean Spaces, Chapter VII, Section 1 (uniqueness of Fourier coefficients of continuous functions on the torus; the general lattice follows by a linear change of variables). Used in the proof of res:P8.S5.R07.L1 (vi); proved in the formalization as `Formalism.H.lattice_fourier_series`.
2. Different, trace dual and discriminant. Let E be a number field with ring of integers O_E and different d = d_{E/Q}. (a) For every non-zero fractional ideal c of O_E, {x in E : Tr_{E/Q}(x c) is contained in Z} = d^{-1} c^{-1}. (b) The absolute norm of d equals |disc E|, and the absolute norm of x O_E is |N_{E/Q}(x)| for x in E^*. (c) d is stable under every automorphism of E. Reference: J. Neukirch, Algebraic Number Theory, Chapter III, Section 2 (the different and the discriminant). Used in Step 1 of the proof of res:P8.S5.R07.L4 and in (i) of the proof of res:P8.S5.R07.L3; proved in the formalization (`Formalism.FourierDecayAlt.P.dual_lattice_subset`, `Formalism.FourierDecayAlt.P.scaledIdealNorm`, `Formalism.SA.P.sqrt_absNorm_le_prod`).

## REQUESTS TO OTHER FILES

- P8_S3_a.tex, `rem:P8.S3.R05.ledger`: the conjuncts it lists as not proved in the paper are now proved in P8_S5_d.tex. Poisson summation (its (10)) is `res:P8.S5.R07.L1`; the Poisson step ((11), (12)) is `res:P8.S5.R07.L2`; the smoothed box sum ((13)) is `res:P8.S5.R07.L3`; the ideal facts, threshold identities and lattice sums ((14) to (22)) are `res:P8.S5.R07.L4`; the size statement ((23)) is `res:P8.S5.R07.L5`. (24) and (25) are the routine steps of Step 1 of the proof of `res:P8.S5.R07`, with pointers, and (26), (27) are replaced by its Step 6. That remark can cite these labels and drop the items.
- P8_S5_h.tex (P8.S5.R26): it still writes RowBig, n_{0c}, sd_B and r for the size-configuration rank. These should be aligned with the notation of P8.S5.R07: the row bounds (R1), (R2), (R4) of P8.S3.R01, n_0, s_d, and sans-serif r (review of P8_S5_d, closing note).

## EDITORS' ITEMS

- Evidence item 7 (global choice of the Part VIII letters r, m, delta, D*): DISMISSED. It is a blueprint-level decision; the file already uses sans-serif r, K and the mass-datum quantities delta, D*(B), as its preamble explains.
- Evidence ("check that P8.S3.R05 states the cited items under recognisable names; avoid duplicates"): APPLIED. The items are proved here as L1-L5, and P8_S3_a is asked to cite them (above).
- Review closing note (P8_S5_e.tex writes "Sig"): APPLIED in P8_S5_e.tex in the same job. The part concerning P8_S5_h.tex is a request to another file (above).
