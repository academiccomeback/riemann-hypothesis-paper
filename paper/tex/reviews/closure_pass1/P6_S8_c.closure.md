# Closure report: P6_S8_c (closing editor, job P6_S8_c+1, 2026-11-30)

Ledger remarks before: 1 (res:P6.S8.R05.ledger, five items). After: 0 (the remark is removed; every item was written out). Six lemmas added (res:P6.S8.R05.L5 to L10, placed before the results that use them), the last assertion of res:P6.S8.R05.L2 and the three parts of res:P6.S8.R05.L4 now have complete proofs. Build P6_S8_c_close: OK, 29 pages (21 before), 0 undefined control sequences, 0 multiply defined labels; every undefined reference is a label of another file present in the label index.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P6.S8.R05.ledger | (L1) R05.L2, last assertion: integrability of g -> K_phi(g,g) on [G] and tr R(phi) = integral of K_phi(g,g) (Lean: field trace_eq_integral of IsCuspidalOp; GlobalTheory.CuspSpectrum.traceIsDiagonal, GlobalTheory.TraceDiagonal.trace_eq_integral_diagonal, about 20 dominated declarations) | (4) | New Lemma res:P6.S8.R05.L5 (a trace class operator on L^2 of a finite measure space given by a continuous kernel through a measurable embedding into a sigma-compact metrizable space: its diagonal is integrable and is the trace), proved along the Lean route (rank-one expansion; averages over fine partitions = conditional expectations P_m; uniform continuity; density of continuous functions; dominated convergence). The proof of R05.L2 now ends with the application (Borel section, continuity of K_phi). |
| res:P6.S8.R05.ledger | (L2) R05.L4(a): finitely many regular semisimple classes meet the non-vanishing set of phi (Lean: siegel_implies_regular_class_finite, CFin.classes_finite, 110 declarations) | (4) | New Lemma res:P6.S8.R05.L6 (Siegel sets: (a) rational elements conjugated into a compact set by a Siegel-set element stabilise the frame subspaces X_{<=j} at the deep indices, by the product formula; (b) polynomial lattice count) and res:P6.S8.R05.L7 (regular semisimple elements of a frame parabolic are N(F)-conjugate to their Levi part and to all their N(F)-translates; filtration of the unipotent radical). Proof of R05.L4(a) written (Levi part has bounded archimedean entries and bounded denominators). |
| res:P6.S8.R05.ledger | (L3) R05.L4(b): integrability on [G] of the class kernel of a regular semisimple class for phi with vanishing unipotent integrals (Lean: regClassInt_holds, 91 declarations, with Dec.decay_holds, cone about 1000) | (4) | New Lemma res:P6.S8.R05.L8 (decay of unipotent sums on Siegel sets: mean zero on the compact quotient N(F)\N(A), lattice count, approximation of N(A) by N(F) times small archimedean elements, mean value inequality, induction on the exponent). Proof of R05.L4(b) written (coset decomposition of the class through L6(a) and L7, bound B prod y_i^{-m} on the Siegel set, A.6.3(a)(iii)). |
| res:P6.S8.R05.ledger | (L4) R05.L4(c), anisotropic non-field case (Lean: nonFieldTypeVanishingX with localClause, productClauseX, zeroClause) | (4) | New Lemma res:P6.S8.R05.L9 (orbital integrals at elements commuting with an idempotent vanish when the unipotent integrals along N_eps vanish; descent through the bijection u -> s^{-1}u^{-1}su and the Iwasawa decomposition). Proof of R05.L4(c), case (alpha): factor idempotent, (NF) place, local vanishing of R05.L1, anisotropic centraliser, factorisation as in R04.L6 (adaptation delegated to productClauseX). |
| res:P6.S8.R05.ledger | (L5) R05.L4(c), remaining case (Lean: hyperZero_of_intX, hyperX, archZero with BumpOn, Weight, Vanish; 168 declarations) | (4) | New Lemma res:P6.S8.R05.L10 (vanishing principle: a conjugation-invariant class functional of kernel type vanishes on functions whose orbital integral at s vanishes; explicit weight B built from spectral projections, identities I1, I2, interchange justified by the closed graph theorem). Proof of R05.L4(c), case (beta): an explicit unitary element t_lambda of the centraliser shows non-compactness at every real place, (i) of R03 gives the vanishing of the archimedean orbital integral, L10 concludes. |

## CHANGED OR ADDED RESULTS

- res:P6.S8.R05.L5 added: trace and diagonal of a trace class integral operator with continuous kernel.
- res:P6.S8.R05.L6 added: Siegel sets, (a) stable frame flags at deep indices, (b) lattice counts.
- res:P6.S8.R05.L7 added: regular semisimple elements of a frame parabolic subgroup are N-conjugate to their Levi part and to their N-translates.
- res:P6.S8.R05.L8 added: decay of unipotent sums on Siegel sets.
- res:P6.S8.R05.L9 added: vanishing of (weighted) orbital integrals at elements commuting with an idempotent, from vanishing unipotent integrals.
- res:P6.S8.R05.L10 added: vanishing principle for conjugation-invariant class functionals on a real unitary group.
(No existing printed statement was changed; only proofs of R05.L2 and R05.L4, the closing remark after R05, and two outside citations were edited.)

## STILL OPEN

None.

## APPENDIX A REQUESTS

1. **Finiteness of square classes of local fields.** Let K be a local field of characteristic 0 (a finite extension of Q_p or of R). Then K^x/K^{x2} is finite (of order 4|2|_K^{-1} for K non-archimedean, |.|_K normalised). Used in the proof of res:P6.S8.R03.L2 (finiteness of Cl_P). Reference: Neukirch, Algebraic Number Theory, Ch. II, Section 5 (structure of the unit group of a local field); Serre, A Course in Arithmetic, Ch. II, Section 3 for Q_p.
2. **Compactness for anisotropic tori.** Let T be a torus over a number field F' without non-trivial F'-rational characters (F'-anisotropic). Then T(F')\T(A_{F'}) is compact; in particular it has finite volume for every Haar measure. Used in res:P6.S8.R04.L5 and in the proof of res:P6.S8.R05.L4(c). Reference: T. Ono, "Arithmetic of algebraic tori", Ann. of Math. 74 (1961); Platonov-Rapinchuk, Algebraic Groups and Number Theory, Ch. 5 (compactness criterion of Borel, Harish-Chandra, Mostow-Tamagawa).
3. **Strong approximation for unipotent groups.** Let N be a unipotent algebraic group over a number field F' (here the unipotent radical of a rational parabolic subgroup of a unitary group, an iterated extension of vector groups). For every open subgroup V_f of N(A_{F',f}), N(A_{F'}) = N(F') (N(F'_infinity) x V_f); and N(F')\N(A_{F'}) is compact. Used in (D1), (D3) of the proof of res:P6.S8.R05.L8. Reference: Platonov-Rapinchuk, Algebraic Groups and Number Theory, Ch. 7 (strong approximation; the unipotent case reduces to the density of F' in A_{F',f}); Borel, Introduction aux groupes arithmetiques, Section 1 (compactness for unipotent groups).

## REQUESTS TO OTHER FILES

- P16_S13_a.tex (Appendix D table): add rows for the new lemmas res:P6.S8.R05.L5 to res:P6.S8.R05.L10 (first Lean roots: GlobalTheory.TraceDiagonal.trace_eq_integral_diagonal; GlobalTheory.T.siegel_compact_translate_bound; GlobalTheory.T.regular_semisimple_conjugate_unipotent_translate; MainStatements.WeightKernel.Dec.decay_holds; GlobalTheory.T.weightedOrbitalIntegral_GL_zero_of_radical_integrals; MainStatements.WeightKernel.vanish).
- P15_S6.tex, Remark rem:A65-ledger: could add that the trace identity used with A.6.3(c) (trace = integral of the diagonal kernel) is proved in res:P6.S8.R05.L5. Optional.

## EDITORS' ITEMS

- "Labels added for the editors (to be numbered)": dismissed (numbering is editorial and global; labels unchanged).
- "Notation proposed to the editors (local to this chunk)": dismissed (the local notation is declared in the file header and used consistently; the new lemmas use sans-serif letters for reserved ones: h(y), r_j(y), the block size a as in R05.L1, constants d_1, d_2, the index set I_gamma of the factors of A^+).
- REVIEW RESPONSES, last line, part 1 (proofs of R04.L1, L2, L3(a),(b), L5, L6, R05.L1, L3 follow the writer's own routes, INFERRED against Lean): dismissed for the text (the proofs are complete; this is an evidence matter).
- REVIEW RESPONSES, last line, part 2 (outside citations Neukirch II.5.8 and Platonov-Rapinchuk Thm 5.5 not in Appendix A): applied; the printed citations were made chapter-level (the theorem numbers could not be verified) and Appendix A requests 1 and 2 were filed above.
- Note (R04.D placed before R04; R07's writer should refer to res:P6.S8.R04.D): already applied in P6_S8_d ((N3) recalls R04.D); nothing to do.
