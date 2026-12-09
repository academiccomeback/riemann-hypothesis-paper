# Evidence file for chunk P8_S3_b (unit P8.S3.R11)

Unit: `P8.S3.R11` theorem [NOVEL; F; Ready C; Split REQUIRED] "Existence of theta majorants (lattice-average lemma) and local cores". Written as Theorem `res:P8.S3.R11` with parts (i) induction step (`ThetaExistsStep`), (ii) Lemma A (`LemmaA`), (iii) consequences of the local model (`AxiomsOfLocalModel`), preceded by five definitions, twelve lemmas and four Ledger remarks.

## Split (W9): lemma list delivered (labels in the tex)

| label | content | Lean root(s) |
|---|---|---|
| D1 | local datum, module, lattices, Haar sums | `A5.LocalDatum`, `A5.modK`, `A6.IsLat`, `A6.volL`, `A6.perp`, `A6.intLat`, `A6.intK` |
| D2 | points, standard matrices, orbit matrices, cokernel triples, kernels G, G_s | `A5.Point`, `A5.addBlock`, `DoubleCosetMeasures.pt`, `A5.Cos`, `A5.orbZ`, `A5.phase`, `A5.isoZZ`, `A5.Kp`, `A5.Ns`, `A5.N0`, `A6.NsK` |
| D3 | majorant systems (M1)-(M7), relative version | `A5.ThetaProps`, `A5.ThetaExists`, `A5.A13`, `A6.ThetaPropsOn` |
| L1 | elementary properties (finiteness, module, Gram positivity, block diagonality, base kernel one, NsSupport, NsBlockDiag) | `A5.IntFinite`, `A5.ModMul`, `A5.CokerCard`, `A6.KpHerm`, `A5.KpGram`, `A5.KpBlockDiag`, `A6.CSizeAddBlock`, `A6.CSizeOne`, `A5.BaseKernelOne`, `A5.NsSupport`, `A5.NsBlockDiag` |
| L2 | lattice-average identity; A2 (positivity + support of G_s) | `A5.A2`, `A5.TripleForm`, `A5.AvgClaim`, `A5.TTEnd` |
| L3 | blocks of size one: formula, periodicity, PSD, Parseval, level-one majorant | `A5.SingleBlockFormula`, `...Periodic`, `...PosSemidef`, `...Parseval`, `A5.Th1Eq`, `A5.SingleBlockThetaProps` |
| L4 | germ expansion: Weil index, stationary phase, oscillatory reduction, head reduction, germ expansion of the kernel | `A6.GaussHess`, `A6.StationaryPhase`, `A6.OscReduction`, `A6.HeadReduction`, `A6.KpFromBB`, `A6.GermPhi`, `A6.Germ`, `A6.GermKernel` |
| L5 | auxiliary p-adic facts (a)-(i) | `A6.PerpLat`, `VolScale`, `LatFinite`, `LatChoice`, `CharMean`, `PerpDual`, `ModLocConst`, `LocConst`, `RootsFinite`, `SquareNear`, `SmallUnits`, `SmallModules`, `ShiftUnit`, `ShiftSmall`, `RootCorr`, `CutSame`, `PhaseDiff`, `ChangeVar`, `CrossVanish`, `Exhaust` |
| L6 | germ identity | `A6.GermIdentity` |
| L7 | averaged kernel (a)-(h) | `A6.UGramEq`, `CutPSD`, `UBlock`, `UNormBound`, `ThxBasic`, `ThxSum`, `CutNormEval`, `AvgData`, `AvgDataExists` |
| L8 | lower bound for the averaged kernel | `A6.ThxLower` (+ `GramRealiseCut`, `AvgBound`) |
| L9 | majorants on a compact set of units | `A6.ThOm` |
| D4 | local systems, product/scale/phase, outside, places, Pull and Top systems | `J.LocSys`, `J.LocSys.Ok`, `J.prodSys`, `J.scaleSys`, `J.phaseSys`, `PB.Place`, `J.pullSys`, `J.topSys`, `PB.SameKernels` |
| L10 | algebra of local systems | `J.SchurProduct`, `ProductDomination`, `DiagScale`, `DiagPhase`, `BlockDiagPSD`, `KernelOfLocal`, `ProductLemma`, `ScaleOk`, `PhaseOk`, `OutsideSysOk`, `OutsideDomination`, `UniformMajorant`, `UniformMajorantOn` |
| L11 | pull-back and top systems | `J.LocalKernelPSD`, `LocalPullback`, `LocalUnitHeads`, `TopPullback`, `TopUnitHeads` |
| D5 | local model | `PB.IsPull`, `PB.IsTopSys`, `PB.IsOut`, `PB.LocalModel`, `J.sysOf` |
| L12 | from local systems to the tower axioms | `J.GlobalOfLocal`, `J.AxiomsFromSystems`, `J.AxiomsFromFamilies`, `TC.DomText`, `TC.DomMinOfText`, `TC.DomAfterOfLocal` |

The editors should number these and re-run the order check (W9). Dependencies inside the chunk are in file order (each lemma uses only earlier ones).

## Root check

First Lean root `Formalism.FourierDecayAlt.P.lattice_average_induction : A5.ThetaExistsStep` is the statement of part (i) (STATEMENT-READ and PROOF-READ at assembly level). `ThetaExistsStep` carries `A2` and `SingleBlockParseval` as hypotheses; they are theorems (L2, L3(d)), so part (i) is printed unconditionally, and the proof says so. Other roots: `A5.LemmaA` / `P.lattice_average_lemma_full` = part (ii); `TC.KrPSD`, `TC.DomAfter` = conclusions of part (iii); `PB.LocalCores` / `P.HilbertSchmidtNorm.localCores` = conjunction of L1-L3, L10-L12 (plus the trivial assembly `A5.LemmaAAssemble`); `PB.AxiomsOfLocalModel` / `P.GrowthPolynomialOperator.t_AxiomsOfLocalModel` = part (iii).

## STATEMENT PASS (Ready C)

All Lean predicates in the statement were unfolded to the notions of D1-D5 (no Lean identifier in the printed statements):
- `ThetaProps R ψ s F Θ` -> (M1)-(M7) of D3 (seven conjuncts, read field by field); `ThetaExists`, `A13` -> "majorants of level s exist" for a local datum of characteristic zero (`∀ n ≠ 0, IsUnit n`).
- `LocalDatum` -> D1 (a)-(e) (fields `t2`, `isOpen`, `isCompact`, `unif`, `artin`, `red`, `unitRep`, `unitary`, `selfDual`).
- `Kp`, `pairTerm`, `Cos`, `rep`, `orbZ`, `phase`, `isoZZ`, `coker`, `eZ`, `lamLin`, `pt`, `lowW`, `upUniG`, `intSub`, `sLow`, `sUp`, `cSize`, `modK`, `Ns`, `N0`, `NsK`, `InGLR` -> D2.
- `A2 = BlockKernelPosSemidef ∧ BlockKernelSupport` -> L2 (a),(b); `Th1Eq`, `SingleBlockThetaProps`, `BaseKernelOne`, `NsSupport`, `NsBlockDiag` -> L3(e), L1(d),(e).
- `AxiomsOfLocalModel` conclusions: `TC.KrPSD D` (all i, all finite Y), `TB.Data.KernelSupport`, `TC.EBounds`, `TC.DomAfter D = ∀ T, ∃ Th, DomMin D T Th` -> "kernel positivity, kernel support condition, energy bounds, domination" (DomMin unfolded into (a),(b),(c)); `PB.LocalModel` -> D5 (LM1)-(LM4) with `IsPull`, `IsTopSys`, `IsOut`, `SameKernels`, `J.sysOf` unfolded.
- Tower data `TB.Data` (fields r, Kr, Th, e, La, Lap), `TB.Pt`, `TB.level`, `TB.join`, `TB.Tower`, `TB.IsTower`: only the components named in the text enter; the full structure is the object of P8.S3.R05.

## Disagreements between the sketch and Lean

- The sketch speaks of "the local kernels Kp, Ns at a split place"; the Lean statements are for an arbitrary local datum (commutative Artinian reduced topological ring with open compact self-dual subring), not for a split place; the text follows Lean.
- The sketch lists "products, scalings, phases and pullbacks preserve the domination axioms; a local model yields KrPSD, kernel support, energy bounds and DomAfter": confirmed (L10-L12, part (iii)).
- Lean `HeadReduction` is stated for every square matrix Z'; L4(d) states it for integral Z' with unit determinant (the only case used, via `KpFromBB`). Weakening recorded here.
- Lean `TopPullback` has no common-size hypothesis on the points η(h); L11 states all parts under the common-size hypothesis of its preamble (harmless strengthening of hypotheses for part (c)).
- In Lean a point carries a function ℕ -> Kˣ of which only the first ℓ values matter (Remark Rk1).

## Results used that are not in the unit's deps

- `P8.S3.R05`: cited for the notion of tower datum, tower and domination condition (used as definitions, not as a proof step; R05 precedes R11 in file order).
- `P8.S3.R14`: mentioned only in Remark Rk2 (forward reference, no proof uses it).
- Classical results quoted by name with references: Schur product theorem (Horn-Johnson, Thm 7.5.3); Weil index of a quadratic form (Weil 1964); p-adic stationary phase method (Igusa 2000); orthogonality of characters of finite abelian groups; Hensel's lemma; Tychonoff's theorem; Bolzano-Weierstrass. None is an Appendix A entry.

## Lean declarations read

PROOF-READ (proof body read, text follows it):
`P.lattice_average_induction` (assembly), `P.thetaExistsStepOfSteps`, `P.FiniteClassesPositiveSums.limit_core` (statement and the first 30 lines), `P.thetaOnDomainOfSteps`, `P.thetaAverageLower`, `P.germIdentityOfSteps`, `P.stationaryPhaseOfSteps`, `P.germExpansionKernelOfSteps`, `P.kernel_gram_property`, `P.second_gram_and_vanishing`, `P.A5x6.second_gram_of_kernel_gram`, `P.A5x6.second_vanishing_of_triple_form`, `P.lattice_average_identity`, `P.A5x9.bad_zero`, `P.A5x9.fib_core`, `P.A5x9.matrixHeart`, `P.A5x9.shiftData`, `P.A5x6.first_kernel_parseval_of_formula`, `P.A5x8.first_kernel_formula_proof` (top level), `P.A5x6.first_theta_equality_of_kernel_facts` (first 70 lines), `P.PositiveSemidefiniteClosure.avgDataExists_main`, `P.averaged_kernel_parseval` (top level), `P.head_reduction_lemma` (top level), `P.OrbitalIntegralReduction.fa_oscReduction` (top level), `P.phase_locally_constant`, `P.KernelScalingBack.Kp_block` (statement and first 30 lines), `P.added_block_kernel_support`, `P.GrowthPolynomialOperator.t_AxiomsOfLocalModel`, `...famOk`, `...topOk`, `...pullOk`, `...outOk`, `P.Jx7.t_ProductLemma`, `P.Jx8.t_UniformMajorant`, `P.Jx8.t_UniformMajorantOn`, `P.axioms_from_families`, `P.axioms_from_systems`, `P.HilbertSchmidtNorm.localCores` (assembly), `P.lattice_average_lemma_full` (head), `P.HenselRootsBounded.crossVanish` (structure only).

STATEMENT-READ: every definition in `Formalism/HermitianCurvature/BlockKernelPropertiesOfSteps.lean` (A5), `ThetaExistenceInductiveFromPieces.lean` (A6, all 110 definitions), `DoubleCosetMeasures/Statement.lean`, `StatementJ.lean` lines 569-895 (local systems), `StatementPB.lean` lines 236-380, `StatementTC.lean` lines 1-140 and 294-306, `StatementTB.lean` lines 1-150; and the theorems `P.tripleForm`, `P.triple_form_end_identity`, `P.A5x9.countId`, `P.A5x9.sum_eq_zero_of_shift`, `P.A5x9.exists_injective_shift_of_orbZ`, `P.A5x8.inner_sum`, `P.A5x8.section_exists`, `P.gauss_hessian_index_of_parts`, `P.nonStationary`, `P.morseLemma`, `P.admissible_gauss_sum_small`, `P.rootsSeparated`, `P.padic_change_of_variables`, `P.global_of_local`, `P.domination_after_of_local`, and all declarations named in the DELEGATED list below.

INFERRED (proof not read; the text gives a standard argument): the telescoping proof of product domination (L10(a); Lean `P.product_domination` not read), the proof of the second assertion of L10(c) (Lean `P.outside_domination` not read), the Gram-realisation method in L8 (Lean `P.A6x2.gramRealiseCut` not read), the explicit exhaustion sets in L5(i) (offered as an example; Lean's sets in `P.rootStableExhaustion` not compared), the description of the Hensel expansion of κ in L5(f).

## Different but equivalent routes

- Theorem (i), Step 1: the cut module L_cut = ϖ^{-j}O (or O for integral-unit F) is constructed directly from L1(e); Lean obtains a module with the same two properties from `A6.SupportModule` (`P.finite_family_truncation_module`, statement read). Only these two properties are used.
- L10(c) second assertion and L10(a) product domination: standard arguments (see INFERRED).
- Everything else follows the Lean route.

## DELEGATED TO THE FORMALIZATION (pointers of kind (c), 31 in the text)

1. `Final.jx_pSDAgree` / `J.PSDAgree` - STATEMENT-READ; equivalence of three PSD notions, linear algebra.
2. `A6.IntLatRefine`, `A6.IntKRefine` (`P.integral_lattice_refinement_identity`, `P.integral_field_refinement`) - STATEMENT-READ; independence of Haar sums from the lattice, refinement of a Riemann sum.
3. `P.integral_points_finite` - STATEMENT-READ; finiteness of integral classes, compactness.
4. `P.modulus_positive_multiplicative`, `P.cokernel_card_inverse_modulus` - STATEMENT-READ; module of units and index of Z O^g, standard.
5. `P.kernel_block_diagonal_by_modulus` - STATEMENT-READ (dom 1); cardinalities of isomorphic cokernels.
6. `P.head_size_add_block`, `P.head_size_one_in_GL` - STATEMENT-READ (dom 1); multiplicativity of the module.
7. `P.zero_kernel_all_ones` - STATEMENT-READ (dom 2); entry check for integral-unit points.
8. `P.added_block_kernel_support`, `P.added_block_kernel_block_diagonal` - PROOF-READ (first), STATEMENT-READ (second); entrywise integrality check, cardinality comparison.
9. `P.added_block_kernel_block_diagonal` (second occurrence, L1(e)) - as 8.
10. `P.tripleForm` - STATEMENT-READ (dom 2); for κ = g-1 the triangularity condition is the λ-condition.
11. `P.triple_form_end_identity` - STATEMENT-READ (dom 1); computation of a column of Z^{-1}.
12. `P.characterOrthogonalityDual`, `P.characterOrthogonality` - STATEMENT-READ; orthogonality of characters of a finite module.
13. `P.phase_critical_points`, `P.phase_critical_value`, `P.hessian_jet_formula`, `P.phase_hessian_determinant` - STATEMENT-READ; direct computations with g_D.
14. `P.kernel_as_coset_sum` - STATEMENT-READ (dom 3); reordering a finite double sum.
15. `P.orthogonal_lattice_properties`, `P.volume_scaling_identity`, `P.lattice_family_finite`, `P.compactOpenChoice`, `P.characterMean`, `P.annihilatorCharacters` - STATEMENT-READ; Pontryagin duality of lattices.
16. `P.modulusLocallyConstant` - STATEMENT-READ; continuity of inversion and module.
17. `P.KernelScalingBack.Kp_block`, `P.phase_locally_constant` - PROOF-READ (top level); perturbation of the last unit by an integral diagonal matrix close to 1, entry bookkeeping.
18. `P.rootsFinite`, `P.square_near_unit`, `P.smallUnits`, `P.smallModules` - STATEMENT-READ; finite product of fields, Hensel.
19. `P.shiftUnit_statement`, `P.shiftSmall_statement`, `P.rootCorrection` - STATEMENT-READ; Hensel's lemma and continuity.
20. `P.rootCutStable` - STATEMENT-READ; stability of the cut set, Hensel.
21. `P.phase_difference_estimate` - STATEMENT-READ; first-order expansion of κ.
22. `P.padic_change_of_variables` - STATEMENT-READ (dom 11); change of variables for z ↦ (-θ)^{-s}z^{s+1}.
23. `P.rootStableExhaustion` - STATEMENT-READ; compact exhaustion of the units.
24. `P.A6x2.gramRealiseCut` - STATEMENT-READ (dom 3); Gram realisation of 0 ⪯ k_c ⪯ k.
25. `P.averageBound` - STATEMENT-READ (dom 3); Pythagoras for orthogonal families.
26. `P.schur_product`, `P.product_domination`, `P.diagonal_scaling`, `Final.jx_diagPhase`, `Final.jx_blockDiagPSD`, `P.kernel_of_local` - STATEMENT-READ; Schur product theorem and congruences.
27. `Final.jx_scaleOk`, `Final.jx_phaseOk` - STATEMENT-READ; invariance under congruence.
28. `P.local_pullback`, `P.local_unit_heads` - STATEMENT-READ; condition-by-condition verification from (M1)-(M7), each step written in the text.
29. `P.top_pullback`, `Final.jx_topUnitHeads` - STATEMENT-READ; as 28.
30. `P.posSemidefEntryBound` - STATEMENT-READ; Cauchy-Schwarz for PSD kernels.
31. `P.FiniteClassesPositiveSums.limit_core` - PROOF-READ (partly); Bolzano-Weierstrass on finitely many bounded sequences.

(In-text references of the form "(\LeanRef{...})" without "formalized as" name the Lean proof that the written argument follows; they are not delegations.)

## Ledger entries (real arguments not reconstructed; Remarks Ledger1-Ledger4)

1. Ledger1: bijection between bad structured isomorphisms and the data X of the lattice-average identity (step (i) of L2(d)); entry point `Formalism.FourierDecayAlt.P.A5x9.countId` (161 lines, dom 50).
2. Ledger2: evaluation of the bordered structured-isomorphism counts as the character sum I(Z,Z';c) (L3(a), single-block explicit formula); entry point `Formalism.FourierDecayAlt.P.A5x8.inner_sum` (dom 60 within `first_kernel_formula_proof`, dom 92).
3. Ledger3(1): reduction of the orbital sum at diag(θJ_s, c) to the hyper-Kloosterman oscillatory integral and identification of the amplitude (L4(c)); entry point `Formalism.FourierDecayAlt.P.OrbitalIntegralReduction.fa_oscReduction` (dom 205).
4. Ledger3(2): construction of the head test function and its admissibility (L4(d)); entry point `Formalism.FourierDecayAlt.P.head_reduction_lemma` (dom 113).
5. Ledger4: lattice bookkeeping of the cross-term vanishing (L5(h)); entry point `Formalism.FourierDecayAlt.P.HenselRootsBounded.crossVanish` (dom 40).

The main line of part (i) (Steps 1-4 of the theorem's proof, L6-L9, L7) and of part (iii) (L10-L12) is fully written; the ledger items are the innermost computational layers of L2(d), L3(a), L4(c),(d) and L5(h).

## Build

`python build_section.py .../P8_S3_b.tex --name P8_S3_b`: OK, pages = 32, undefined control sequences 0, multiply defined labels 0, undefined references 6 (all to `res:P8.S3.R05` and `res:P8.S3.R14`, other chunks), one overfull box of 14pt. The file contains `\allowbreak{}` inserted after the dots and underscores of Lean names (break points only) and is wrapped in `\begingroup\sloppy ... \endgroup`.

Page count reported by the harness: 32.

## REVIEW RESPONSES

Referee report: `paper/tex/reviews/P8_S3_b.review.md`. One line per finding (numbering of the report).

1. Theorem (ii) missing hypotheses: FIXED. Each property now carries its hypotheses (common size for positivity of G_s; deg h = deg h' for the support; Theta_1 for points of a given size g; G = 1 for integral-unit points of the same size), with the lemma it comes from; "for every local datum (of any characteristic)" made explicit (A2, Th1Eq, SingleBlockThetaProps, BaseKernelOne, NsSupport, NsBlockDiag need no characteristic hypothesis; STATEMENT-READ).
2. L5(e) wrong exponent: FIXED. cut(theta) means (-theta)^s c in U^{s+1} (`A6.cutSet`); theta_sigma = theta(1+sigma theta)^{-1}; perturbation (-theta)^s o'.
3. Tower data / sys_D: FIXED. Dictionary to R05.D1 ((P1), (P3), (P4)), the non-existent component T_{i,s} removed (sys_D has H = 0, declared immaterial), tower written Sigma = (Sigma_{b,s}) with level sets X_i, Dom(D, Sigma, T') with S = Sigma_{i-s+1,s}; the four conditions identified with (A3), (A5), (A6), (A7) of R05; L12(a),(b) reworded with H'.
4. W7: FIXED. All follow-pointers removed, justifying pointers converted to "(formalized as ...)", D1's example and Haar-sum independence moved out of the definition, Rk2 and the conventions paragraph rewritten without Lean statement names. Remaining inline Lean names: only "(formalized as ...)" pointers and the Ledger entry points.
5. L2(d) steps (i)-(iii): FIXED. X, C_kappa(Z), Lambda^{>kappa}, lifting matrix D_x and the relation defined after `A5x9.GB`, `Rel`, `MM`, `colSpan`, `abelian2`, `IsD` (STATEMENT-READ); exact vanishing in the badness condition; sigma' described correctly (beta' = row kappa+1 of D_x^{-1}, beta'_b = 0 for b <= kappa, beta'_{kappa+1} = 1; PROOF-READ `shiftData` lines 1270-1326); the factor u in N^+(O) of `exists_injective_shift_of_orbZ`; Ledger1 updated to the precise X.
6. L1(a): FIXED. LU-factorisation idea written (PROOF-READ `integral_points_finite`, `A5x4.isCompact_intPairs`).
7. L3(a): FIXED. Bordered matrix [[Z, Z eta],[xi^T Z, xi^T Z eta + c]] (`A5x8.bigZ`, `section_exists`), integrality criterion alpha(beta) = -c (`bigZ_int_iff`, STATEMENT-READ), and the isomorphism count of `tTerm_iota` (STATEMENT-READ) stated; Ledger2 narrowed to the proof of that count and the regrouping (`inner_sum`, PROOF-READ at top level).
8. L5(i): FIXED. Lean's construction U_j = {z : zeta z in B_j for all s'-th roots zeta} (PROOF-READ `rootStableExhaustion`); the INFERRED example removed.
9. L5 statement: FIXED. "and s >= 1 an integer" in the preamble; S quantified in (e).
10. L4(a),(e): FIXED. Definition of gamma_s as in `A6x7.Hess.main` (PROOF-READ lines 342-420); in (e) the compact set (-1)^s Q and the periodicity lattice of `OscInvariant`; the root finiteness is cited by pointer (not by the later L5(c), which would violate the order).
11. Rk2, conventions, Rk1: FIXED (reworded).

DELEGATED TO THE FORMALIZATION, additions and changes made in the repair (all STATEMENT-READ unless stated):
- `P.padic_local_datum_facts` (PROOF-READ, 6 lines; `A5.DatumPadic`, standard character `A5x7.stdChar`): example only.
- `P.A5x8.section_exists`: block computation of the orbit matrices and phases of h*(1,c).
- `P.A5x9.shiftData` (PROOF-READ): integrality and relation preserved by the rank-one shifts; direct check from the lifting condition.
- `P.A5x9.exists_injective_shift_of_orbZ` (80 lines; statement read): change of coset representatives under left multiplication by sigma.
- `P.gauss_index_independent_of_choice`, `P.gauss_sum_modulus_of_lattice` (`A6.GaussIndep`, `A6.GaussModulus`), `P.volume_scaling_identity`, `P.phase_hessian_determinant`: facts used in the definition of gamma_s; the modulus is the classical Gauss-sum evaluation.
- `P.rootsSeparated`, `P.nonStationary`, `P.morseLemma`, `P.admissible_gauss_sum_small` (`A6.RootsSeparated`, `A6.NonStationary`, `A6.MorseLemma`, `A6.GaussAdmSmall`): the four standard steps of the p-adic stationary-phase method, each stated in the text with its method.
- `P.oscillatory_integral_invariant` (`A6.OscInvariant`): existence of a periodicity lattice for an amplitude times a locally constant phase.
- `P.rootsFinite` (now cited in L4(e) by pointer): finitely many roots in a finite product of fields.
- `P.posSemidefClosed` (`A6.PSDClosed`): closedness of the PSD cone under entrywise limits.
- Removed as pointers: `J.PSDAgree`, `J.DiagPhase`, `A6.IntLatRefine`, `A6.IntKRefine`, `A6.NonStationary`, `A6.MorseLemma` (statement names; the proof names remain), and all follow-pointers.

Build after repair: `python build_section.py .../P8_S3_b.tex --name P8_S3_b`: OK, pages = 32, undefined control sequences 0, multiply defined labels 0, undefined references 7 (R05, R05.D1, R14: other chunks), one overfull box of 14pt.


## CLOSURE (closing editor, job P8_S3_a+1, 2026-11-30)

All four Ledger remarks of this file (Ledger1 to Ledger4, five items) are resolved by written arguments (kind (4)); the remarks and their labels `res:P8.S3.R11.Ledger1`..`Ledger4` are removed (Appendix B, `P16_S13_a.tex`, cites these labels: request filed in the closure report). No statement of an existing numbered result was changed. Three lemmas were added: `res:P8.S3.R11.L13`, `res:P8.S3.R11.L14` (placed before L2), `res:P8.S3.R11.L15` (placed before L3). The orientation paragraph lists them.

| Ledger | item | kind | action |
|---|---|---|---|
| Ledger1 | bijection between bad structured isomorphisms and the lifted data X (L2(d), step (i)); role of the normalisation | (4) | new L13 (triangularity criterion, from `P.triple_form_recursion` + `P.A5x2.dualSpan`) and L14 (bijection, following `P.A5x9.countId`); step (i) of L2(d) now cites L14 |
| Ledger2 | isomorphism count of bordered matrices, border phases, regrouping into I(Z,Z';c) (L3(a)) | (4) | new L15 (following `P.A5x8.card_iso_big`, `iso_card`, `iso_datB`, `iso_datS`); regrouping written in the proof of L3(a) (following `tTerm_iota`, `comb_identity`, `inner_sum`) |
| Ledger3(1) | orbital sum at diag(theta J_s, c) as hyper-Kloosterman oscillatory integral; amplitude on the diagonal (L4(c)) | (4) | structured proof, Steps 1-8 of L4(c), following `OrbitalIntegralReduction.fa_oscReduction` (205 dominated declarations): coset parametrisation, Hessenberg form, determinant expansion, one-term identity, amplitude, sum over xi, sum over u, diagonal |
| Ledger3(2) | head test function and its admissibility (L4(d)) | (4) | structured proof, Steps 1-2 of L4(d), following `P.head_reduction_lemma` (113 dominated declarations): block parametrisation of cosets of a concatenated point, bi-invariance, support, local constancy (perturbation lemma) |
| Ledger4 | lattice bookkeeping of the cross-term vanishing (L5(h)); role of the support hypothesis | (4) | full proof of L5(h) written, steps (h1)-(h5) and the averaging, following `P.HenselRootsBounded.crossVanish`; the support hypothesis is used only for s = 1 |

Lean declarations read for the closure:
- PROOF-READ: `P.A5x9.countId` (all 162 lines), `P.A5x9.cnt_bad_iff`, `P.A5x9.inTT_iff_base`, `P.triple_form_recursion`, `P.A5x2.dualSpan`, `P.A5x8.inner_sum`, `P.A5x8.tTerm_iota`, `P.A5x8.card_iso_big`, `P.A5x8.iso_card` and the IsoAbs section (`iso_uniq`, `iso_ex`, `iso_lift`, `iso_liftE`, `iso_down`), `P.OrbitalIntegralReduction.fa_oscReduction`, `levelA`, `pw_point`, `pw_main` (first 60 lines), `fa_main` (first 75 lines), `fa_crit` (first 60 lines), `P.head_reduction_lemma`, `P.TwoBlockPoint.sum_identity` (first 20 lines), `P.HenselRootsBounded.crossVanish` (all 298 lines).
- STATEMENT-READ: `A5.TTStep`, `A5.DualSpan`, `A5.InTT`, `P.A5x9.{IsP, IsPP, IsD, msk, b22, abelian2, colSpan, MM, dRel, Nrm, GB, Rel, cnt_nrm_exists, cnt_nrm_unique, lift_abs, desc_abs, exists_latZ_Lam, Lam_latZ_int, mem_colSpan_of, Lam_colSpan, colSpan_le_latZ, equiv_of_birel, inTT_iff, lamTil_k_mul, Lam_mul}`, `A5.singleBlockInner`, `P.A5x8.{tTerm, iota, iota_injective, tTerm_supp, comb_identity, bigZ, bigZ_int_iff, section_exists, iA, iC, iA_eZ, iC_mu, iA_spec, iC_spec, iso_Dat, iso_M, iso_Phi, iso_piS, iso_piB, iso_datB, iso_datS}`, `A6.{OscReduction, HeadReduction, PhiHyp, bbZ, omPhi, g0, AmpHyp, CrossVanish}`, `P.OrbitalIntegralReduction.{Pr, EE, bx, BInv, BSupp, HH, ZZ, Hm, sg, x0, xt, g1, GG, xs, ys, ee, Cst, InvP, pw_Mx, pw_bv, pw_Good, pw_shape, pw_det, pw_units, pw_term_inv, det_Hm, hess_two, hess_two_bd, bx_lin, GG_supp, GG_inv, orbital_integral_change_estimate, orbital_integral_two_blocks, fa_amp}`, `P.TwoBlockPoint.{bigZ, Fz, PhiH, cornL, cornU, Par, sigma, sigma_bij, lowJ, upJ, orbZ_J, phase_J, PhiH_inv, PhiH_supp, PhiH_const, Fz_perturb, top_main}`, `P.HenselRootsBounded.{Ctx, Pk, basis, bounded, inv_bounded, inter_zero, hensel, unit_of, shift_facts, mulU, powU, classes_finite, char_family, core, TT, TT_scale, TT_congr}`.

Statements of the added lemmas (for the auditor):
- L13 = `A5.TTStep` (Lean: any commutative ring K, subring R, character psi with R self-dual, Z, Z' with unit determinant and finite cokernel O^g/(O^g cap Z O^g)); printed for a local datum and integral Z, Z' (the only case used); the restriction is said in the proof. The duality claim inside its proof is `A5.DualSpan`.
- L14 = `P.A5x9.countId` (Nonempty of an equivalence between the two subtypes); printed hypotheses: kappa + 2 <= g, Z0, Z0' with unit determinant and the vanishing of the entries (a, g-1), a > kappa, of their inverses; p, p' in P_kappa (= `IsPP`) with Z0 p, Z0' p' integral (finiteness of the cokernel, a Lean hypothesis, follows from L1(b)); normalisation = `Nrm` w.r.t. `dRel`; X = `GB`; related = `Rel` with `latZ` = Z0 p O^g. Printed for a local datum (Lean needs only the self-dual character).
- L15 = `P.A5x8.card_iso_big`; Lean takes alpha_i and b_i as data with the defining identities; printed with alpha_i, beta_i defined from xi_i, eta_i. Lean needs only a commutative ring and a subring.

DELEGATED TO THE FORMALIZATION (new pointers of kind (c) added in the closure):
1. `P.A5x9.inTT_iff_base` - PROOF-READ - transfer of (kappa+1)-triangularity between Z0 p and Z0 by the block b22(p^{-1}); matrix bookkeeping.
2. `P.A5x9.cnt_bad_iff` - PROOF-READ - the argument is written in Step 3 of L14; the pointer covers the bookkeeping.
3. `P.A5x9.lift_abs` - STATEMENT-READ (63 lines, elementary module algebra) - a relation that is functional, injective, total and surjective is the graph of an isomorphism; the conditions are verified in the text.
4. `P.A5x9.desc_abs` - STATEMENT-READ - descent of an isomorphism of quotients to coarser quotients.
5. `P.A5x9.equiv_of_birel` - STATEMENT-READ - a relation with the four properties written in Step 6 gives a bijection.
6. `P.A5x8.iso_card` - PROOF-READ - the abstract step written in L15; pointer for the bookkeeping.
7. `P.A5x8.card_iso_big` - PROOF-READ - the two applications written in L15.
8. `P.A5x8.tTerm_iota`, `P.A5x8.comb_identity`, `P.A5x8.inner_sum` - PROOF-READ / STATEMENT-READ / PROOF-READ - reindexing of finite sums written in L3(a).
9. `P.OrbitalIntegralReduction.orbital_integral_two_blocks`, `pw_term_inv` - STATEMENT-READ - coset parametrisation of the two-block point; invariance of the terms under change of representatives (admissibility).
10. `P.OrbitalIntegralReduction.pw_shape`, `det_Hm` - STATEMENT-READ - direct matrix computations.
11. `P.OrbitalIntegralReduction.hess_two_bd`, `pw_units`, `pw_main`, `pw_det` - STATEMENT-READ (`pw_main` partly PROOF-READ) - second-order expansion of a Hessenberg determinant and its consequences; method stated in Step 3.
12. `P.OrbitalIntegralReduction.pw_point` - PROOF-READ - the one-term identity, argument written in Step 4.
13. `P.OrbitalIntegralReduction.GG_supp`, `GG_inv`, `orbital_integral_change_estimate`, `fa_amp` - STATEMENT-READ - support and invariance of the amplitude under small translations (explicit rational formulas with denominators of bounded inverse, plus admissibility); method stated in Step 5.
14. `P.OrbitalIntegralReduction.bx_lin` - STATEMENT-READ - affine change of variables for Haar sums.
15. `P.OrbitalIntegralReduction.levelA`, `fa_main`, `fa_crit`, `fa_oscReduction` - PROOF-READ (top level) - assembly of Steps 6, 7, 8 written in the text.
16. `P.TwoBlockPoint.sigma_bij`, `phase_J`, `sum_identity` - STATEMENT-READ (`sum_identity` partly PROOF-READ) - block parametrisation, computed in Step 1 of L4(d) (orbit matrix `orbZ_J`, phase `phase_J`).
17. `P.TwoBlockPoint.PhiH_inv`, `PhiH_supp`, `Fz_perturb`, `PhiH_const` - STATEMENT-READ - the three admissibility properties; each argument written in Step 2 of L4(d).
18. `P.head_reduction_lemma` - PROOF-READ - assembly.
19. `P.HenselRootsBounded.basis`, `bounded`, `inv_bounded`, `inter_zero`, `unit_of`, `hensel`, `classes_finite` - STATEMENT-READ - standard facts on the filtration varpi^n O and Hensel's lemma for X^{s+1} with s+1 a unit.
20. `P.HenselRootsBounded.TT_congr`, `char_family`, `TT_scale`, `core` - STATEMENT-READ - the steps (h4), (h5) and the averaging, each argued in the text; pointers for the bookkeeping.
21. `P.HenselRootsBounded.crossVanish` - PROOF-READ - assembly with explicit exponents.
22. `P.OrbitalIntegralReduction.sumU` - STATEMENT-READ - a sum over N^+/N^+(O) of a right N^+(O)-invariant, finitely supported, coordinate-periodic function is its Haar sum in the coordinates N (Step 7 of L4(c)).

Editors' items: line 27 above ("number these and re-run the order check (W9)") APPLIED: the lemmas are numbered L1-L15; order re-checked after the closure (L13 uses L1(b); L14 uses L1(b), L13; L2 uses L14; L15 uses nothing; L3 uses L15, L1); the orientation paragraph lists them in file order. Referee note "notational overlap with R05.D1; global harmonisation for the editors" DISMISSED: the dictionary sentence of the tower-data paragraph handles it; a renaming would touch P8_S3_a and P8_S3_c and is not a closing edit.

Build after closure: `python build_section.py .../P8_S3_b.tex --name P8_S3_b_close`: OK, 42 pages (was 32), 0 undefined control sequences, 0 multiply defined labels, 7 undefined references (R05, R05.D1, R14: other files), one overfull box of 14pt (pre-existing, display of U_T in L6).
