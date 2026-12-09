# Closure report: P9_S8_d (unit P9.S8.R06c)

Ledger remarks: 1 before, 1 after (narrowed from 45 entry points to 34, each with its place of use and size). Build `P9_S8_d_close`: 26 pages (was 25), 0 undefined control sequences, 0 multiply defined labels, 6 overfull boxes > 10pt (max 34pt, unchanged); 14 undefined references, all to labels of other files present in the label index. All 149 Lean names exist in the declaration index.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P9.S8.R06c.R1 | (1) `firstFiveLaws` | (5) | Kept in group 1 as used through its statement (proved in the formalization); the Ledger text names its classical members (cube, square, rigidity, Weil pairing, extension; res:A.9.7, Mumford). The other fields were not read in this pass. Appendix A request 1 (to be completed). |
| res:P9.S8.R06c.R1 | (1) `twistBaseChange_and_valuation_statements` | (5) | Kept (group 1). |
| res:P9.S8.R06c.R1 | (1) `T.chartFromPointDatum_of_laws` | (5) | Kept (group 1). |
| res:P9.S8.R06c.R1 | (1) `T.boxTupSt_of_laws_of_twistBaseChange` | (5) | Kept (group 1). |
| res:P9.S8.R06c.R1 | (1) `T.pointStatements_on_copies_hold` | (5) | Kept (group 1). |
| res:P9.S8.R06c.R1 | (1) `GeneratorsAtPoint.main` | (5) | Kept (group 1). |
| res:P9.S8.R06c.R1 | (1) `T.exists_algClosed_valuedField_over_completeDVR` | (2) | Proof of Theorem (c): completion of an algebraic closure of $K_V$ (Bosch--Güntzer--Remmert, §3.4); pointer. Appendix A request 2. |
| res:P9.S8.R06c.R1 | (1) `T.nonempty_tateIsometry_integralFramedPoint_chart` | (5) | Kept (group 1). |
| res:P9.S8.R06c.R1 | (1) `T.exists_productData_copies_trivialisation_valuation` | (5) | Kept (group 1). |
| res:P9.S8.R06c.R1 | (1) `T.integralChart_columns_to_tuple_harmonicValues` | (5) | Kept (group 1). |
| res:P9.S8.R06c.R1 | (2) `T.torusExtension_over_completeLocal_dvr` | (5) | Kept (group 2). |
| res:P9.S8.R06c.R1 | (2) `T.exists_integral_types_and_directions'` | (5) | Kept (group 2). |
| res:P9.S8.R06c.R1 | (2) `SeriesCharacter.charAt_of_multiplicative_series` | (5) | Kept (group 2). |
| res:P9.S8.R06c.R1 | (2) `SeriesCharacter.charAt_of_series` | (5) | Kept (group 2). |
| res:P9.S8.R06c.R1 | (2) `SeriesCharacter.exists_connected_part` | (5) | Kept (group 2). |
| res:P9.S8.R06c.R1 | (3) `canonGauge_exists` | (5) | Kept (group 3). |
| res:P9.S8.R06c.R1 | (3) `canonGauge_independence_harmonic` | (5) | Kept (group 3); top-level argument read (adjointness of the bilinear part of $h'-h$, vanishing on non-conjugate eigenpairs) but it rests on `canonGauge_independence_all` (85 decls). |
| res:P9.S8.R06c.R1 | (3) `Transfer.value_eq` | (5) | Kept (moved to group 1, where it is used). |
| res:P9.S8.R06c.R1 | (3) `Pf.EigA.eigLift_core` | (5) | Kept (group 3); the proof of L2(b) now cites it explicitly. |
| res:P9.S8.R06c.R1 | (3) `Pf.EigA.idem_data` | (3) | Proof of L2(b): trace-dual elements $\beta_i^\ast$ with $\operatorname{Tr}(\beta_i^\ast\beta_j)=\operatorname{disc}(E)\delta_{ij}$ give the $\sigma_\tau$-idempotent $\sum_i\beta_i\otimes\sigma_\tau(\beta_i^\ast)/\operatorname{disc}(E)$; pointer. |
| res:P9.S8.R06c.R1 | (3) `PlaceInt.placeIdem` | (2) | Proof of L3: idempotent of $\cO_E\otimes\Z_p\cong\prod\cO_{E,\mathfrak P}$ (Serre, Local Fields, Ch. II §3); pointer. Appendix A request 3. |
| res:P9.S8.R06c.R1 | (3) `Pf.diffExp` | (2) | Proof of L3: Galois equidistribution and Dedekind's norm(different) = discriminant (Neukirch, Ch. III §2); computation $\mathrm{dif}_p[E:\Q]=\mathsf a\,\mathrm{ram}_p$ written. Appendix A request 4. |
| res:P9.S8.R06c.R1 | (3) `Pf.ERam.beta_vanish` | (5) | Kept (group 3). |
| res:P9.S8.R06c.R1 | (4) `T.invariants_and_trace_finite_free_domain_endomorphisms` | (2) | Proof of L4(iii): Artin's theorem on the fraction fields (Lang, Algebra, Ch. VI §1); pointer. Appendix A request 5. |
| res:P9.S8.R06c.R1 | (4) `T.formalSeries_descends_of_splitKernel_invariant` | (4) | Written in the proof of L4(iii): shifts by $\ker_B(\mathcal Q)$ are $\#\ker_B(\mathcal Q)$ distinct automorphisms over $\varphi_{\mathcal Q}(\mathcal R)$, over which $\mathcal R$ is free of that rank; Artin's theorem. |
| res:P9.S8.R06c.R1 | (4) `T.formalMatrixKernel_finite_ncard_eq_rank` | (4) | Written in the proof of L4(iii): Jacobian kills $\Omega_{A_\mu/V}$, so $A_\mu\otimes K_V$ is étale and reduced, its geometric points number its rank, and integral splitting identifies them with $\ker_B(\mu)$. |
| res:P9.S8.R06c.R1 | (4) `T.exists_pow_span_X_le_span_formalModuleMatrix` | (3) | Proof of L4(iii): $[N]_B$ modulo $\mathfrak m_V$ factors through the substitution; pointer. |
| res:P9.S8.R06c.R1 | (4) `T.exists_finite_basis_powerSeries_subst_finite_colength` | (2) | Proof of L4(iii): Nakayama over complete local rings and the regular-to-Cohen--Macaulay flatness criterion (Matsumura, CRT, Thms 8.4, 23.1); pointer. Appendix A request 6. |
| res:P9.S8.R06c.R1 | (4) `TraceJacobian.dvd_trace_of_ringHom` | (2) | Proof of L4(iii): trace theorem for finite free complete intersections (Tate; Scheja--Storch 1975); pointer. Appendix A request 7. |
| res:P9.S8.R06c.R1 | (4) `SplitKernel.splitKer_of_allRat` | (5) | Kept (group 4). |
| res:P9.S8.R06c.R1 | (4) `TransUnit.exists_trUnit` | (5) | Kept (group 4). |
| res:P9.S8.R06c.R1 | (4) `T.integralChart_formalBiextension_gauge_bound` | (5) | Kept (group 4). |
| res:P9.S8.R06c.R1 | (4) `T.finiteHeight_formalGroup_uniformisedModel` | (5) | Kept (group 4); res:P13.S4.R43.L13 treats finite height over $\cO_C$ by another route (`FormalTorsion.fhSt`), not usable here. |
| res:P9.S8.R06c.R1 | (4) `T.formal_group_points_of_integral_chart_spec` | (5) | Kept (group 4). |
| res:P9.S8.R06c.R1 | (4) `T.eval_thetaSeries_mul_quadratic_partials` | (5) | Kept (group 4). |
| res:P9.S8.R06c.R1 | (4) `T.eval_iotaSeries_eq_quadratic_inversion_partials` | (5) | Kept (group 4). |
| res:P9.S8.R06c.R1 | (4) `T.gauge_thirdDifference_symmetry_integral_exponentials` | (5) | Kept (group 4). |
| res:P9.S8.R06c.R1 | (4) `T.regular_section_integral_germ_unique_scale` | (5) | Kept (group 4). |
| res:P9.S8.R06c.R1 | (4) `T.reachedSection_regular_on_integralModel` | (5) | Kept (group 4). |
| res:P9.S8.R06c.R1 | (4) `CoreTrace.rel_of_moves` | (3) | Proof of Theorem (b): theta-group relation $\mathsf r_{\mathsf b}^2$ = Weil pairing, $\mathsf r_{\mathsf b}^{N^2}=1$, product of pairings $1$, $N^2$ odd, so $\prod\mathsf r_{\mathsf b}=1$; pointer. |
| res:P9.S8.R06c.R1 | (5) `FramePull.exists_integral_frame_pullback` | (5) | Kept (group 5). |
| res:P9.S8.R06c.R1 | (5) `DepthBound.exists_eigen_column` | (5) | Kept (group 5). |
| res:P9.S8.R06c.R1 | (5) `DepthBound.exists_jet_column` | (5) | Kept (group 5); read: an assembly of the package statements of group 1. |
| res:P9.S8.R06c.R1 | (5) `PtTie.harmonicValue_translate` | (5) | Kept (group 5). |
| res:P9.S8.R06c.R1 | (5) `T.value_translate_pullback_eq_generator'` | (5) | Kept (group 5). |

## CHANGED OR ADDED RESULTS

None. No printed statement of a numbered result was changed and no numbered result was added.

## STILL OPEN

- res:P9.S8.R06c.R1 (1) transfer between integral charts, copies and power uniformisations (L8, Theorem (c)), with the abelian-scheme laws `GlobalTheory.firstFiveLaws` they are built on: `GlobalTheory.twistBaseChange_and_valuation_statements` (shared development about 2700 decls), `T.chartFromPointDatum_of_laws` (40), `T.boxTupSt_of_laws_of_twistBaseChange` (12), `T.pointStatements_on_copies_hold` (70), `GeneratorsAtPoint.main` (35), `T.nonempty_tateIsometry_integralFramedPoint_chart` (6), `T.exists_productData_copies_trivialisation_valuation`, `T.integralChart_columns_to_tuple_harmonicValues` (65), `Transfer.value_eq` (4).
- res:P9.S8.R06c.R1 (2) torus extension, valued point data and characters (L6 Steps 1, 2, 4): `T.torusExtension_over_completeLocal_dvr` (3), `T.exists_integral_types_and_directions'` (11), `SeriesCharacter.charAt_of_multiplicative_series` (25), `SeriesCharacter.charAt_of_series` (13), `SeriesCharacter.exists_connected_part` (1).
- res:P9.S8.R06c.R1 (3) canonical gauges and eigen-lifts (L2, L3, L8): `canonGauge_exists` (131; cone 379), `canonGauge_independence_harmonic` (3, above `canonGauge_independence_all`, 85), `Pf.EigA.eigLift_core` (4), `Pf.ERam.beta_vanish` (6).
- res:P9.S8.R06c.R1 (4) formal-group charts, kernels and translation units (L5, Theorem (b)): `T.formal_group_points_of_integral_chart_spec`, `T.finiteHeight_formalGroup_uniformisedModel`, `T.integralChart_formalBiextension_gauge_bound`, `SplitKernel.splitKer_of_allRat` (19), `T.regular_section_integral_germ_unique_scale`, `T.reachedSection_regular_on_integralModel`, `T.eval_thetaSeries_mul_quadratic_partials` (19), `T.eval_iotaSeries_eq_quadratic_inversion_partials` (16), `T.gauge_thirdDifference_symmetry_integral_exponentials` (12), `TransUnit.exists_trUnit` (173; cone 5586).
- res:P9.S8.R06c.R1 (5) single-column depth engines and level-prime translates (L7, Theorem (c)): `FramePull.exists_integral_frame_pullback` (3), `DepthBound.exists_eigen_column` (18), `DepthBound.exists_jet_column` (2), `PtTie.harmonicValue_translate` (13), `T.value_translate_pullback_eq_generator'` (2).

## APPENDIX A REQUESTS

1. **Laws of abelian and semi-abelian schemes (supplement to A.9.7).** For an abelian scheme $A/S$ with a relatively ample symmetric line bundle $L$: theorem of the cube and of the square; rigidity; the Weil pairing $e_N$ on $A[N]$ is alternating and non-degenerate (for $N$ invertible) and equals the commutator in Mumford's theta group of $L^{N}$; symmetric theta-group lifts exist for $N$ odd; $[N]^\ast L\cong L^{N^2}$ for symmetric $L$; formation of $H^0(A,L)$ commutes with base change and has rank $\deg L$ (Riemann--Roch); semi-abelian homomorphisms over a normal base extend from a dense open. Caveat: this list follows the field names of the Lean structures `ReciprocityTheory.ChartRestriction.G.Out.Laws`, `Laws2`--`Laws5` (globalSectionsRank, secBaseChange, ample, kerPow, mulPull, mulN, cube, square, rigidity, weil, weilNondeg, symLift, irred, goodPt, serre, extend, cubicalExtends, lemmaB, evVal, vvRank, globalFns, polBaseChange, quotient, unramExt; secBaseChangeAny, secTwist, charPair, smoothDense; gtBaseChange, cubePull; unifBaseChange, weightIndep, tLin; oLinBaseChange, qkBaseChange, psiOnExists); the individual field statements were not read in this pass, and the entry must be completed from them. Reference: D. Mumford, *Abelian Varieties*, §§6, 8, 13, 16, 20--23; Faltings--Chai, Ch. I. (Formalized as `GlobalTheory.firstFiveLaws`, `GlobalTheory.abelianSchemeLaws_all`.)
2. **Completed algebraic closure.** Let $K$ be complete for a discrete valuation $v$ of characteristic-$0$ fraction field, normalised by $v(\varpi)=1$. The completion $F$ of an algebraic closure of $K$ is algebraically closed, $v$ extends to $F$ with value group $\Q$, and the valuation ring of $F$ is complete for the $g$-adic topology for every $g$ with $0<v(g)<\infty$. Reference: S. Bosch, U. Güntzer, R. Remmert, *Non-Archimedean Analysis*, §3.4. (Formalized as `GlobalTheory.T.exists_algClosed_valuedField_over_completeDVR`.)
3. **Decomposition of $\cO_E\otimes\Z_p$.** For a number field $E$ and a prime $p$, $\cO_E\otimes_\Z\Z_p\cong\prod_{\mathfrak P\mid p}\cO_{E,\mathfrak P}$; hence for a nonzero prime $\mathfrak P$ and a complete discrete valuation ring $V$ of characteristic $0$ with fraction field $k$, there are $b_i\in\cO_E$, $a_i\in V$ with $\sum_i a_i\psi(b_i)$ equal to $1$ if the embedding $\psi\colon E\to k$ induces $\mathfrak P$ and $0$ otherwise. Reference: J.-P. Serre, *Local Fields*, Ch. II, §3. (Formalized as `GlobalTheory.PlaceInt.placeIdem`.)
4. **Different and discriminant.** For a number field $E$, $N(\mathfrak D_{E/\Q})=|\operatorname{disc}(E)|$; if $E/\Q$ is Galois and $|\operatorname{disc}(E)|=\ell^{a}m$ with $\ell\nmid m$, then for every prime $\mathfrak P\mid\ell$, $v_{\mathfrak P}(\mathfrak D_{E/\Q})\,[E:\Q]=a\,v_{\mathfrak P}(\ell)$. Reference: J. Neukirch, *Algebraic Number Theory*, Ch. III, §2. (Formalized as `ReciprocityTheory.ChartRestriction.G.PullbackSections.Pf.diffExp`.)
5. **Artin's theorem for finite free extensions of domains.** Let $A\subseteq R$ be domains with $R$ finite free of rank $r$ over $A$, and $G$ a set of $r$ distinct $A$-algebra endomorphisms of $R$. Then $\{x\in R: gx=x\ \forall g\in G\}=A$ and $\operatorname{Tr}_{R/A}(x)=\sum_{g\in G}g(x)$. Reference: S. Lang, *Algebra*, Ch. VI, §1 (Artin's theorem), applied to the fraction fields. (Formalized as `GlobalTheory.T.invariants_and_trace_finite_free_domain_endomorphisms`.)
6. **Power series of finite colength.** Let $V$ be a complete discrete valuation ring of characteristic $0$ and $\varphi_1,\dots,\varphi_m\in V[[X_1,\dots,X_m]]$ without constant terms such that $(X)^M\subseteq(\bar\varphi)$ in $k_V[[X]]$ for some $M$. Then $V[[X]]/(\varphi)$ is finite free over $V$ of some rank $r$, and there are $b_1,\dots,b_r\in V[[X]]$ such that every $f$ is uniquely $\sum_i c_i(\varphi)\,b_i$ with $c_i\in V[[X]]$. Reference: H. Matsumura, *Commutative Ring Theory*, Thm 8.4 and Thm 23.1. (Formalized as `GlobalTheory.T.exists_finite_basis_powerSeries_subst_finite_colength`.)
7. **Trace theorem for complete intersections.** Let $A$ be a Noetherian local ring, $\theta\colon A[[X_1,\dots,X_m]]\to B$ a surjection killing $f_1,\dots,f_m$, with $B$ free over $A$ with basis $b_1,\dots,b_r$, such that $\theta(\det(\partial f_i/\partial X_j))=\delta\,U$ with $\delta\in A$, $U\in B$, and such that every matrix $a$ over $B$ with $f_i(0)=\sum_j a_{ij}(-\theta X_j)$ has determinant outside $\mathfrak m_AB$. Then $\delta$ divides the trace over $A$ of multiplication by every $g\in B$. Reference: J. Tate (trace formula for complete intersections); G. Scheja and U. Storch, *Über Spurfunktionen bei vollständigen Durchschnitten*, J. reine angew. Math. 278/279 (1975). (Formalized as `GlobalTheory.TraceJacobian.dvd_trace_of_ringHom`.)

## REQUESTS TO OTHER FILES

- P16_S13_a (Appendix D), row for `res:P9.S8.R06c.R1` (line about 2017): the Ledger is narrowed to five groups of open subsystems (33 entry points); the classical inputs and the kernel count/descent are now on the page.
- reviews/ledger_index.md: update the entry accordingly.

## EDITORS' ITEMS

None: the evidence file contains no line addressed to the editors. No flagged proofs for P9.S8.R06c in the statement audits; no status sentences in the file.
