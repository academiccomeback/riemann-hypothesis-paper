# Closure report: P6_S5_b (units P6.S5.R08, P6.S5.R11 with lemmas L1 to L15, P6.S5.R12)

Ledger remarks before: 2 (rem:P6.S5.R11.ledger, rem:P6.S5.R12.ledger). res:P6.S5.R08 ("Per-lift ledger") is a numbered result whose title contains the word; it is not a Ledger remark and is unchanged. After: 2, one per result, each reduced to what remains. Build: OK, 29 pages (22 before), 0 undefined control sequences.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P6.S5.R11.ledger | (L4) cuspidality of the theta lift | (4) | Proof of res:P6.S5.R11.L4 written in five steps: analytic properties of the definite lift; level and K-type; holomorphy (mixed Laplacians kill delta, p^- acts by them); vanishing of constant terms (Heisenberg average of the level vector at a level place, Heisenberg invariance of the transvection integral, Z_xi central in N_{Y0}); multiplicity map from the holomorphic-type correspondence (classical, proved in the formalization). |
| rem:P6.S5.R11.ledger | (L5) source level law | (4) | Proof of res:P6.S5.R11.L5 written (vacuum law, law of the level weight, transport through e-place models, character bookkeeping). (R5) now defines K_V(xi,l,vartheta) and chi_V explicitly as Lev(beta_V,L_V), chi_{L_V} of P6.S3.R01 (3). |
| rem:P6.S5.R11.ledger | (L6) inner product formula | (4) | Proof of res:P6.S5.R11.L6 written: Rallis' formula in Weil's convergent range (classical; proved in the formalization; chain seesaw A.5.12(b)(ii), Fubini with A.6.3, Weil's formula A.5.4/P4.S3.R11, doubling P4.S3.R13a/A.5.8, Siegel-Weil section = matrix coefficient), then the coset decomposition. Normalisation of m_W made explicit before L4. |
| rem:P6.S5.R11.ledger | (L7) Fock matrix coefficient, incl. the untraced tracing queue | (4) | Proof of res:P6.S5.R11.L7 written in six steps, including the uniqueness argument for coefficients of holomorphic type (big cell, torus conjugation, Taylor series, identity theorem). The harmonic module theorem and its tracing queue are not used by the formal proof (unused binder in fock_coef_real); said in the text. |
| rem:P6.S5.R11.ledger | (L9) finite zeta integral | (4) | Proof of res:P6.S5.R11.L9 written in four steps (Satake parameters via A.7.1; level, support and unramified factorisation of the coefficient; local unramified doubling sums P4.S3.R13b/A.5.8; Euler product over cosets, index |H_l|). |
| rem:P6.S5.R11.ledger | (L10) level index times Schwartz norm | (4) | Proof of res:P6.S5.R11.L10 written (parabolic index of the level group; finite Plancherel formula for the e-place model; product formula). |
| rem:P6.S5.R11.ledger | (L12) width bound (i), normalisation (ii) | (4) | (i) written from the floor definitions and P3.S4.R01 (a); (ii) written, with the volume of U(r) cited as classical (Macdonald 1980) and proved in the formalization; the standard measure m_rho is now defined. |
| rem:P6.S5.R11.ledger | (S1) integrability in Step 1; invariance checks in Step 2 | (3) | One sentence and pointers (integrableOn_isLift_lowC, integrableOn_theta; kernel_law, theta_classSum, inner_law). |
| rem:P6.S5.R11.ledger | core conditions (D1) of the realisation datum, not defined in the paper | (5) | Still open: the remark is rewritten to this item alone; the setting cites P14.S4.O00b (b), P14.S4.D07a for the realisation datum and face, and the consequences used are stated. |
| rem:P6.S5.R12.ledger | (R12) bound off the base place via the Galois output | (5) | Still open; remark rewritten with the reduction read at top level (R11 at sigma over K, GalOut, conjugate forms, uniformity) and the size of the Galois output (about 620 declarations). |
| rem:P6.S5.R12.ledger | (P) inputs from point conditions, spanning by type parts, theta_j = varpi o theta^sharp, size relations, b_t <= 5/4 b' | (3) | Pointers in the proof (splitPart_baseLinks_of_primitiveRows, primeToHost_base, lowTop_ofCore, size_rel, bT_le_five_quarters) and a two-sentence argument for the spanning (commuting Hecke family stable under adjoints; mult_le_of_parts). |
| rem:P6.S5.R12.ledger | (F) realised points, point conditions, lift eigenvalues (Part XIV) | (1) | Cited in the statement of R12: res:P14.S4.R14b (points, point conditions P1-P17 = PtAt.PointConditions'), res:P14.S4.O00b (a), (b) (lift eigenvalues of the indefinite data). |

## CHANGED OR ADDED RESULTS

- res:P6.S5.R11 — changed: setting only; the realisation datum and face now cited (P14.S4.O00b (b), P14.S4.D07a); (R5) defines K_V(xi,l,vartheta) = Lev(beta_V,L_V) and chi_V = chi_{L_V} explicitly; the normalisation of m_W (a consequence of the core conditions) is stated before L4. No change to the displayed conclusion.
- res:P6.S5.R11.L4 — changed: only through the setting (K_xi now explicit via (R5)); statement text unchanged.
- res:P6.S5.R11.L5 — changed: K_xi and chi_V now defined explicitly in (R5) (level datum L_V = (1, P_g, Q(xi), l, (vartheta_P), (vartheta_P))); statement text unchanged.
- res:P6.S5.R11.L6 — changed: the standard measure m_rho is now defined (density 2^{-r(r-1)/2} at the identity) and the normalisation of m_W is stated; statement text unchanged.
- res:P6.S5.R11.L10 — changed: K_xi and K_0 now defined explicitly in (R5); statement text unchanged.
- res:P6.S5.R11.L12 — changed: the standard measure m_rho is now defined; statement text unchanged.
- res:P6.S5.R12 — changed: "realised point", "point conditions" and "lift eigenvalues" now cited (res:P14.S4.R14b, res:P14.S4.O00b (a), (b)); no mathematical change.
- No result added.

## STILL OPEN

- rem:P6.S5.R11.ledger; the core conditions (D1) of the realisation datum are not defined in the paper, so the statements of R11 and L1-L15 are precise only relative to them (consequences used are stated in the text); Lean entry points GlobalTheory.Hk3.Core (fields lev, grp, fam, models, chain, thP), Formalism.IndefR.Links.RealDat.IsModels; size: namespace Formalism.IndefR.Links.RealDat about 240 declarations, GlobalTheory.Hk3 about 625.
- rem:P6.S5.R12.ledger; the bound e^{lowB_j} Re maj_v(z,z) <= |w_{C,v}(z)|^2 at the infinite places v != v_0 (transport of R11 to rational vectors through the Galois output of the rational theta lift); Lean entry points GlobalTheory.T.rationalLift_lowerBound_off_basePlace = GlobalTheory.LowForm.lowForm_six (32 declarations), GlobalTheory.LowForm.lower_overK_six, GlobalTheory.LowRow.GalOut, GlobalTheory.T.conjugatesOfRationalThetaLift_from_characterisation (dominated subtree 618 declarations).

## APPENDIX A REQUESTS

None. (The classical results used are either in Appendix A — A.5.3, A.5.4, A.5.8, A.5.12, A.6.1, A.6.3, A.7.1 — or proved in the formalization and named as classical in the text: Rallis' inner product formula in Weil's convergent range, GlobalTheory.Core.Rk.IP.innerProduct_convergent; the volume of the unitary group, ReciprocityTheory.ChartRestriction.DS.PolarCoordinateComparison.omegaDensity_main; the correspondence between automorphic functions of holomorphic type and holomorphic discrete series vectors, GlobalTheory.T.boundedHolomorphicForm_eq_multiplicitySpace_value. If the editors prefer Appendix A entries for these, the statements are those printed in the proofs of L6, L12 and L4.)

## REQUESTS TO OTHER FILES

- Part XIV (P14_S4_e res:P14.S4.O00b or P14_S4_g res:P14.S4.D07a), or P6_S5_a: a defining unit for the real datum of the indefinite realisation and its six core conditions (GlobalTheory.Hk3.Core: lev, grp, fam, models, chain, thP) is missing; P6_S5_b (rem:P6.S5.R11.ledger) and P6_S5_a (its ledger on P6.S5.R05) both depend on it.
- A unit for the Galois output of the rational theta lift (GlobalTheory.T.conjugatesOfRationalThetaLift_from_characterisation, GlobalTheory.LowRow.GalOut), wherever the rational theta lift is treated (Part XIV or Part VI), would close rem:P6.S5.R12.ledger.
- res:A.5.9 (P15_S5): its part (a) is stated for rk B <= 2 rk A only; P6_S5_b uses the convergent range rk B > 2 rk A (proved in the formalization). If A.5.9 is meant to cover both ranges, its statement should say so.

## EDITORS' ITEMS

- Evidence line 27 ("Editors: reorder lean_roots" for P6.S5.R11): dismissed, blueprint-only; the \Lean line of the file already starts with GlobalTheory.LowRow.AdelC.
- Evidence line 78 ("these need numbering and an order check"): applied as a check; L1-L15 are numbered res:P6.S5.R11.L1-L15 and all precede res:P6.S5.R11; no change needed.
- Evidence line 102 ("Editors: reorder" for P6.S5.R12): dismissed, blueprint-only; the \Lean line already starts with GlobalTheory.BigTop.LambdaLowerBound₂.
- R08 blueprint note "to be moved to the size chapter": dismissed (results are not moved in a closing edit).
- Wrong references found in this pass: three citations "P6.S3.R01 (9)" for the lattice vacuum, the e-place models and the weights omega_G, omega_Q corrected to item (10) (step vectors); applied.
