# Evidence Report — Chunk `P9_S7_a` (Part IX, Section 7, Chunk 1 of 5)

**Output LaTeX file**: `E:/Riemann Hypothesis/paper/tex/sections/P9_S7_a.tex`
**Build command**: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P9_S7_a.tex" --name P9_S7_a`
**Compile status**: `OK` — **21 pages** (planned ~24.0 pages; limit ~38 pages), `0` undefined control sequences, `0` multiply defined labels, `0` overfull boxes > 10pt (max 8pt), `108` expected undefined cross-references to other sections.
**Units written**: 3 top-level blueprint units (`P9.S7.R01`, `P9.S7.R02`, `P9.S7.R06`) together with 7 helper lemmas (`P9.S7.R02.L1`, `P9.S7.R02.L2`, `P9.S7.R06.L1`–`P9.S7.R06.L5`) and a Ledger remark (`P9.S7.R06.rem`).

---

## 1. Lean Declarations Inspected

All declaration locations verified against `E:/Riemann Hypothesis/analysis/index/decls.sqlite` and `E:/Riemann Hypothesis/lean-archive/lean/src/`. Statuses distinguish **PROOF-READ** (full declaration and proof body inspected) from **STATEMENT-READ** (signature/statement inspected without reading the underlying proof body; for `GlobalTheory.T.*Statement.lean` wrappers, the wrapper itself is marked STATEMENT-READ while the underlying theorem read in full is marked PROOF-READ).

### Core Unit Targets & Definitions

| Unit / Lemma | Lean Declaration | File & Lines | Status |
|---|---|---|---|
| `P9.S7.R01` | `GlobalTheory.T.tower_T1_limit` | `Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/TowerT1LimitStatement.lean:10-12` | STATEMENT-READ (wrapper) |
| `P9.S7.R01` | `GlobalTheory.CompanionTheory.Ar.Top.LimitVolumeRatio.tower_T1_limit_of_inputs` | `Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/TowerT1Limit.lean` (1–188) | PROOF-READ |
| `P9.S7.R01` | `GlobalTheory.CompanionTheory.Ar.Top.RootTower.T1` | `Development/AutomorphicSpectrum/Definitions/DivisibilityTowers/HeckeSectionsIsotropicCommutatorPairingPower.lean:76-83` | PROOF-READ |
| `P9.S7.R02.L1` | `GlobalTheory.T.tower_component_height_bound` | `Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/TowerComponentHeightBoundStatement.lean:10-12` | STATEMENT-READ (wrapper) |
| `P9.S7.R02.L1` | `GlobalTheory.CompanionTheory.Ar.Top.deg_bounds`, `RootFieldNumerics.tower_rational_weight_bound`, `RootFieldNumerics.intersection_section_log_integral`, `GlobalTheory.CompanionTheory.Ar.Top.effective_mul_nef_nonneg` | `.../TowerComponentHeightBound.lean:19-21`, `.../TowerRationalWeightBound.lean:166-208`, `.../IntersectionSectionLogIntegral.lean:14-47`, `.../ArithIntersectionSectionBound.lean:17-19` | PROOF-READ |
| `P9.S7.R02.L2` | `GlobalTheory.T.tower_gap_height_uniform_bound` | `Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/TowerGapHeightUniformBoundStatement.lean:10-12` | STATEMENT-READ (wrapper) |
| `P9.S7.R02.L2` | `GlobalTheory.CompanionTheory.Ar.Top.mbarTop_squeeze` | `Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/TowerGapHeightUniformBound.lean:36-94` | PROOF-READ |
| `P9.S7.R02` | `GlobalTheory.CompanionTheory.Ar.Top.thmW_tower`, `RootTower.ThmW`, `InWall` | `.../TowerWeilTheorem.lean:120-204`, `.../HeckeSectionsIsotropicCommutatorPairingPower.lean:48-51, 12-14` | PROOF-READ |
| `P9.S7.R06.L1` | `GlobalTheory.T.square_polar_integral_identity`, `AnSq.sum_polar_gH_eq`, `FibN.fibre_integral_normal`, `xi_potential_hessian_decomposition`, `mixed_discriminant_linear_functional`, `DiagFibreMoment.sum_diagWordMomentPoly`, `FibreLocal.proof`, `FibreConstantClosedForm.proof`, `FibreIntegralInvariant.proof` | `.../SquarePolarIntegralIdentityStatement.lean:9-11`, `.../SquarePolarIntegralIdentity.lean:130-216`, `.../LogSineMongeAmpereNormalized.lean:115-187`, `.../PFibreLocal.lean:1-195`, `.../PDiagFibreMoment.lean:1-70`, `.../PFibreConstantClosedForm.lean:278-296`, `.../PFibreIntegralInvariant.lean:240-244` | PROOF-READ (except `ZonalBilinearFormula` / `GHatIdentity` statements read in `Statements.lean:204-224`, `LogSineMongeAmpereIntegral` statement read) |
| `P9.S7.R06.L2` | `GlobalTheory.T.adjacent_swap_height_polynomial_relation`, `PB.thmA_swap`, `PB.thmA_limit`, `PB.first_half_at_scale`, `PB.SqFirst.firstHalf`, `XThmaAlg.t_thma_alg`, `APrime.lean`, `TsgPolyVolPolyCoeffEven.lean` | `.../AdjacentSwapHeightPolynomialRelationStatement.lean:9-11`, `.../AdjacentSwapHeightPolynomialRelation.lean:14-22`, `.../HeightPolynomialReflectionSum.lean:41-70`, `.../SquareSystemPolarVanishing.lean:345-476`, `.../AlgebraicSquareBaseIntersection.lean:1-188`, `.../XThmaAlg.lean:131-217`, `.../APrime.lean:1-60`, `.../TsgPolyVolPolyCoeffEven.lean:1-60` | PROOF-READ |
| `P9.S7.R06.L3` | `GlobalTheory.CompanionTheory.Ar.PB.Top.antisymmetry`, `GlobalTheory.T.antisymmetry'`, `PB.Antisymmetry`, `PB.FlagSys`, `PB.volOf` | `.../Antisymmetry.lean:19-81`, `.../AntisymmetryStatement.lean:9-11`, `.../AgreementIffGuarded.lean:31-42, 82-88` | PROOF-READ |
| `P9.S7.R06.L4` | `SquareStatements.tie_of`, `StTie`, `stBase`, `FMX.flagModelExists`, `BMx.baseMetricExists_of_given`, `FMX.GenFl.exists_colFlags`, `FMX.Roots.rootLines`, `alg_of`, `stXB`, `HeightCancellation.stHt`, `Sing.stSing_of` | `.../ChooseTwoAdd.lean:55-141`, `.../AntisymmetryFibreSquares.lean:113-124`, `.../ExistsBase.lean:103-146`, `.../FlagModelExistsOfGiven.lean:34-92`, `.../BaseMetricExistsOfGiven.lean:115-187`, `.../HodgeCptFrameDivisorFormula.lean:137-299`, `.../HodgeCptFrameHeightFormula.lean:208-216`, `.../IsMultiHomogRenameBaseInc.lean:57-85`, `.../SmoothComb.lean:19-46`, `.../HtCancel.lean:19-105`, `.../SameOrbitTrans.lean:101-283` | PROOF-READ (internal sublemma leaves listed in Ledger STATEMENT-READ) |
| `P9.S7.R06.L5` | `GlobalTheory.T.flag_cover_realisation_pullback`, `Xgp.t_c_sqsys`, `PB.WSq.ansq_exists`, `Xgp.t_c_swap`, `Xgp.t_c_w_sec`, `WSq.Sec.main`, `WSq.FC.fibre_charts`, `WSq.fibre_potentials` | `.../FlagCoverRealisationPullbackStatement.lean:8-10`, `.../XCSqsys.lean:82-222`, `.../FlagAdjacentSwapSquareSystem.lean:24-167`, `.../XCSwap.lean:8-39`, `.../XCWSec.lean:11-44`, `.../FlagAdjacentRowsBaseMetric.lean:18-31`, `.../FlagAdjacentRowsDimension.lean:28-303`, `.../FlagAdjacentRowsLogResolution.lean:16-27` | PROOF-READ (deep resolution/norm/orthogonal leaves listed in Ledger STATEMENT-READ) |
| `P9.S7.R06` | `GlobalTheory.T.full_intersection_tower_I8_identity`, `full_intersection_tower_I8_relation`, `good_tower_antisymmetry`, `good_tower_antisymmetry_of`, `antisymmetry_of_singular_statement`, `sq_of`, `RootFieldNumerics.Sq.tieOf`, `stCmp`, `poly_smul_of_sameSing`, `antisymmetry_transposition_factor`, `RootModelOriginCompatibility` | `.../FullIntersectionTowerI8IdentityStatement.lean:20-22`, `.../FullIntersectionTowerI8Identity.lean:28-30`, `.../GoodTowerAntisymmetry.lean:20-22`, `.../GoodTowerAntisymmetryOf.lean:20-26`, `.../AntisymmetryOfSingularStatement.lean:13-15`, `.../SqOf.lean:13-34`, `.../SumFundOnRoot.lean:97-127`, `.../PolySmulOfSameSing.lean:24-96`, `.../AntisymmetryTranspositionFactor.lean:11-69`, `.../RootModelOriginCompatibilityStatement.lean:12-14` | PROOF-READ (`twisted_hodge_tie_compare` STATEMENT-READ, `o_algover` STATEMENT-READ) |
| Context defs | `CompactGapsGE`, `bigB0`, `NefThreshold`, `InSmall`, `WeightHyp`, `RootModel`, `RootTower`, `Proportional`, `GoodOrigin`, `GoodOrigin.Extra`, `Given`, `CmpSt`, `Out.WeilSt`, `AnSys`, `Realis`, `AnSq`, `AlgSq`, `FlagModel`, `IsCptGen`, `HTFree`, `xiPot`, `logSin`, `lastCol`, `gapX`, `toWt`, `volOf`, `rhoWt`, `hhFl`, `hFlPoly`, `linePoly`, `tsgPoly`, `polar`, `word`, `AnSq.pull0`, `AnSq.pull1`, `AnSq.wcoef` | Verified via `rhq.py src` against `lean/src/` | PROOF-READ / STATEMENT-READ |

---

## 2. Sketch vs Lean Comparison & Disagreements

1. **`P9.S7.R01` (`tower_T1_limit`)**:
   - *Blueprint sketch* assumed `I1, I2, I3` and omitted `[Nonempty Ψ]`.
   - *Lean*: `GlobalTheory.T.tower_T1_limit` assumes `[Nonempty Ψ]`, `T.Proportional` (all 3 conjuncts: positivity of `vol(c)`, geometric degree identity on `RP`, and `B`-independence of `geoFun` on all of `RPA`), `T.I2 II`, and `T.I3`, **without `I1`**. It requires `B + 1 > bigB0 u g` and obtains `(B - 2) gap_j ≥ 4 |Ψ| ||·||_∞` via `eventually_dominant` and `eventually_threshold`. Followed Lean strictly.
2. **`P9.S7.R02` (`thmW_tower`)**:
   - *Blueprint sketch* did not spell out the `c₀/2` intermediate rational-wall parameter or Zhang's inequality assumptions.
   - *Lean*: `GlobalTheory.CompanionTheory.Ar.Top.thmW_tower` assumes `KleimanNefFStatement`, `ExistsUniqueStatement`, `DivSuppArithStatement`, `SuccessiveMinimaLowerBound`, `SuccessiveMinimaUpperBound`, `IsFullIntersectionSystem II`, `T.Proportional`, `T.I1`, `T.I2`, `T.I3`, `T.I5`, `T.I6`, `T.I7`, proving the `(c₀/2)`-wall rational bound first and extending to real `c₀`-wall weights by density/continuity. `R02.L1` holds for all `B : ℕ`. Followed Lean strictly.
3. **`P9.S7.R06` (`full_intersection_tower_I8_identity`)**:
   - *Blueprint sketch* flagged `Ready C` and `Split REQUIRED` with a 3-item `TRACING QUEUE`.
   - *Lean*: Reconstructed across five helper lemmas (`res:P9.S7.R06.L1`–`.L5`) and `res:P9.S7.R06`. Notice `PB.Top.antisymmetry` (`R06.L3`) allows any `0 ≤ j ≤ N`, `StTie` (`R06.L4`) requires `IsCptGen ξ₀` and constructs both `(M_root, t')` and the degree-1 flag-cover system `(M, BM, FA, Cv, Re_cov)`, `L5` requires `IsArithVar (mCoordIdeal y) (d + 2)`, and `GoodOrigin.Extra` (`R06`) holds for all `B : ℕ`. Followed Lean strictly.

---

## 3. Extra Dependencies (Beyond `deps` in `results_part9.jsonl`)

In addition to the blueprint `deps` (`P9.S1.R06`, `R08`, `R12`, `P9.S4.R01`, `P9.S5.R01`, `R04`, `P9.S6.R01`, `R06`, `R08`, `R11`, `R12`), the proofs cite:
- Part IX Section 1: `\cref{res:P9.S1.R07}`, `\cref{res:P9.S1.R14}`, `\cref{res:P9.S1.R15}`, `\cref{res:P9.S1.R16}`, `\cref{res:P9.S1.R21}`, `\cref{res:P9.S1.R22}`, `\cref{res:P9.S1.R23}`, `\cref{res:P9.S1.R24}`.
- Part IX Section 2: `\cref{res:P9.S2.R10}`, `\cref{res:P9.S2.R25}`.
- Part IX Section 4: `\cref{res:P9.S4.R11}`, `\cref{res:P9.S4.R12}`, `\cref{res:P9.S4.R13}`.
- Part IX Section 6: `\cref{res:P9.S6.R04.L1}`, `\cref{res:P9.S6.R06.L2}`, `\cref{res:P9.S6.R06.L3}`, `\cref{res:P9.S6.R09}`.
- Appendix A: `\cref{res:A.4.3}`, `\cref{res:A.9.2}`, `\cref{res:A.9.7}`, `\cref{res:A.9.8}`, `\cref{res:A.9.11}`.
- Forward-reference prose note only (overview line 6, with `\cref{sec:P9.S8}` replaced by plain text "the next section" because `P9_S8_a.tex` carries no section label): `\cref{res:P9.S7.R21}`, `\cref{res:P9.S8.R05}`, `\cref{res:P9.S8.R06}`, `\cref{res:P9.S9.R11}`, `\cref{res:P14.S8.R03}`.

---

## 4. STATEMENT PASS (Ready C Unfolding)

### `P9.S7.R01` (`GlobalTheory.T.tower_T1_limit` / `RootTower.T1`)
| Lean Symbol / Predicate | Mathematical Meaning | Paper Rendering |
|---|---|---|
| `[Nonempty Ψ]` | $\Psi$ finite non-empty set | "Let $\Psi$ be a finite non-empty set" |
| `T.Proportional` | $\vol(c)>0$, $\deg_{M(B,c)}(F)=\vol(c)\deg_{\mathrm{Fl}}(F)$ for $F\in RP$, and $M(B,c).\mathrm{geoFun} = M(B',c).\mathrm{geoFun}$ on $RPA$ | Item (a) (`\cref{res:P9.S6.R12}`) |
| `T.I2 II`, `T.I3` | Regularised agreement & fibrewise nefness/semipositivity at $t_s=\exp(-1/s^2)$ | Items (b)–(c) (`\cref{res:P9.S6.R06,res:P9.S6.R08}`) |
| `WeightHyp T.j u g` | $u$ regular dominant, $\gap_j(u,\tau)\ge g$, $\abs{u_{\tau,a}-u_{\tau,b}}\ge g$ for $a$ in small block | Unfolded explicitly in statement |
| `bigB0 u g < B + 1` | $B+1 > 4\abs{\Psi}N^2(1+\norm{u}_\infty/g)$ | Unfolded explicitly |

### `P9.S7.R06.L4` (`SquareStatements.tie_of` / `StTie`)
| Lean Symbol / Predicate | Mathematical Meaning | Paper Rendering |
|---|---|---|
| `IsCptGen ξ₀` | Bijective stalk map $\cO_{Y,\eta_{\xi_0}}\xrightarrow{\sim}\Omega_0$ and injective specialisation maps | Unfolded explicitly in statement |
| `M', t : HodgeTie Y S [c.F:Q] M'` | Root model $M_{\mathrm{root}}$ and Hodge tie $t'$ with $\eta_{t'.\mathfrak{M}.\xi_0}=\eta_{\xi_0}$, $R(\mathsf p)=4$, HT co-lattice bundles, $t'.\mathrm{Fl}.\deg>0$, $t'.\mathrm{Re}.\deg=1$ | Part (i) |
| `M, BM, FA, Cv : FlagCover M M, CR.Re` | Flag model $M$ (arithmetic dim $d+2=d_{\mathrm{Fl}}+1$), base metric $BM$, uniformised flag system $FA$, identity self-cover $\mathrm{Cv}\colon M\to M$, degree-1 realisation $\mathrm{Re}_{\mathrm{cov}}$ | Part (ii) |
| `Sy.degPoly = t.Sy.degPoly`, `Re.PB II = t.Re.PB II` | Matching degree and arithmetic height polynomials between $S_{\mathrm{an}},\mathrm{Re}_{\mathrm{cov}}$ and $t'$ | Part (iii) |

### `P9.S7.R06` (`GlobalTheory.T.full_intersection_tower_I8_identity` / `RootTower.I8`)
| Lean Symbol / Predicate | Mathematical Meaning | Paper Rendering |
|---|---|---|
| `CmpSt`, `Out.WeilSt`, `Given` | Comparison of realisations on common birational refinement (`P9.S1.R22–23`), Weil pairing (`A.9.7`), and inputs of `R06.L4` | Ambient hypotheses |
| `o.Extra` | (a) $\mathrm{pt}_{c'}$ admits a local holomorphic immersion lift at every $x\in X_{\mathrm{Sys}_{c'}}$; (b) $R(\mathsf p)=4$ for all $B\in\N$, $c'$, $\mathsf p\in S_B=\{\mathsf p'\text{ prime}:\mathsf p'\le B\}\cup\mathrm{bad}$ | Items (a)–(b) (with $c',\mathsf p$ disjoint from signature $p$ and swapped index $a$) |
| `RootTower.I8 II (hhFl ...)` | Antisymmetry of $PP_{B,c'}(L(\lambda)^{d_{\mathrm{Fl}}+1}) - \vol(c')h_{\mathrm{Fl}}(L(\lambda)^{d_{\mathrm{Fl}}+1})$ under $s_{ab}$ for adjacent $b=a+1\ne p$ | Displayed identity |

Zero Lean identifiers remain inside any numbered theorem, proposition, or lemma statement.

---

## 5. DELEGATED TO THE FORMALIZATION

Only genuinely routine verifications, algebraic bookkeeping, and direct API unpackings (`dom ≤ 15`, all verified via `sig`/`src`) remain delegated via `\LeanRef{...}` (39 unique declarations outside the Ledger remark):

### `P9.S7.R01`
1. `GlobalTheory.CompanionTheory.Ar.Top.LimitVolumeRatio.eventually_dominant` (`dom=1`, PROOF-READ, `TowerT1Limit.lean:69-85`): continuity of finitely many linear functions $s\mapsto (u-s\nu)_{\tau,a}-(u-s\nu)_{\tau,b}$ at $s=0$.
2. `GlobalTheory.CompanionTheory.Ar.Top.LimitVolumeRatio.eventually_threshold` (`dom=2`, PROOF-READ, `TowerT1Limit.lean:86-138`): continuity of $\norm{u-s\nu}_\infty$ and $(B-2)\gap_j(u-s\nu,\tau)$ at $s=0$.
3. `GlobalTheory.CompanionTheory.Ar.Top.LimitVolumeRatio.tendsto_lin` (`dom=4`, PROOF-READ, `TowerT1Limit.lean:45-51`): continuity/limit of polynomial $s\mapsto PP_{B,c}((L(u-s\nu)+\frac{s}{k_A}A)^{d_{\mathrm{Fl}}+1})$ at $s=0$.

### `P9.S7.R02.L1`
4. `GlobalTheory.T.rational_weight_integral_coeffs` (`dom=4`, STATEMENT-READ, `RationalWeightIntegralCoeffsStatement.lean:10-12`): integer denominator clearing for rational weights.
5. `GlobalTheory.T.root_model_log_integral_formula` (`dom=1`, STATEMENT-READ, `RootModelLogIntegralFormulaStatement.lean:10-12`): multilinearity/scaling matching `ptsIntegral` of cleared combinations with `geoFun`.
6. `GlobalTheory.T.curve_degree_linear_nef_cone` (`dom=7`, STATEMENT-READ, `CurveDegreeLinearNefConeStatement.lean:10-12`): linearity and non-negative cone closure of curve degrees.
7. `GlobalTheory.T.ptsIntegral_log_nonneg` (`dom=3`, STATEMENT-READ, `ArithIntersectionDivisorSupportStatement.lean:10-12`): Kleiman-type Monge–Ampère non-negativity for generically nef bundles.

### `P9.S7.R02.L2`
8. `GlobalTheory.T.zhang_lower_bound_rational` (`dom=2`, STATEMENT-READ, `ZhangLowerBoundRationalStatement.lean:10-12`): denominator clearing and Zhang's lower bound (`P9.S2.R25` (a)).
9. `GlobalTheory.T.zhang_upper_bound_dense_points` (`dom=2`, STATEMENT-READ, `ZhangUpperBoundDensePointsStatement.lean:10-12`): denominator clearing and Zhang's upper bound (`P9.S2.R25` (b)).

### `P9.S7.R02`
10. `GlobalTheory.T.arith_functional_lipschitz_weights` (`dom=8`, STATEMENT-READ, `ArithFunctionalLipschitzWeightsStatement.lean:6-8`): Lipschitz/continuity bound on powers of linear forms via monomial expansion.
11. `GlobalTheory.T.perturbed_weight_gap_bounds` (`dom=5`, STATEMENT-READ, `PerturbedWeightGapBoundsStatement.lean:11-13`): elementary sup-norm and gap triangle inequalities for perturbed $\lambda$.
12. `GlobalTheory.CompanionTheory.Ar.Top.WallBound.three_terms` (`dom=1`, PROOF-READ, `TowerWeilTheorem.lean:76-115`): algebraic triangle inequality combining the three error terms.
13. `GlobalTheory.T.continuous_wall_bound_extend` (`dom=4`, STATEMENT-READ, `ContinuousWallBoundExtendStatement.lean:11-13`): coordinatewise rational approximation of $(c_0)$-wall weights inside the $(c_0/2)$-wall.
14. `GlobalTheory.CompanionTheory.Ar.Top.WallBound.continuous_PB` (`dom=2`, PROOF-READ, `TowerWeilTheorem.lean:48-57`): continuity of finite sum $l\mapsto\sum_c PP_{B,c}(L(l)^{d_{\mathrm{Fl}}+1})$.

### `P9.S7.R06.L1`
15. `ReciprocityTheory.ChartRestriction.G.AI.kappa` (`dom=1`, PROOF-READ, `KappaSt.lean:21-24`): definition of $\kappa_k$.
16. `GlobalTheory.T.local_unitary_normal_frame_2x2` (`dom=6`, STATEMENT-READ, `LocalUnitaryNormalFrame2x2Statement.lean:9-11`): $2\times2$ Cholesky normal frame with vanishing first derivative at $y$.
17. `GlobalTheory.T.log_sine_mobius_transform` (`dom=2`, STATEMENT-READ, `ExistsHolomorphicNormalFrameStatement.lean:7-9`): elementary $2\times2$ determinant/Hermitian identity for Möbius transforms.
18. `GlobalTheory.T.sphere_moment_power` (`dom=8`, STATEMENT-READ, `SphereMomentPowerStatement.lean:18-22`): stereographic pushforward $w_S(a)\,da = \pi\,d\sigma$ for spherical polynomial moments.
19. `GroundTheory.Heights₂.Heights.Inter.DiagFibreMoment.sum_diagWordMomentPoly` (`dom=3`, PROOF-READ, `PDiagFibreMoment.lean:60-67`): polynomial summation $\sum_{i<k} P_{k,i} = \sum_{r=0}^{2k-1}(-1)^r Y_0^{2k-1-r}Y_1^{r+1}$.

### `P9.S7.R06.L2`
20. `GlobalTheory.T.polar_identity_from_symmetric_forms` (`dom=15`, STATEMENT-READ, `PolarIdentityFromSymmetricFormsStatement.lean:9-11`): binomial expansion matching $\binom{d+2}{2m+2}$ coefficients against $\mathrm{tsgPoly}$.
21. `GlobalTheory.CompanionTheory.Ar.PB.gap_swap_decomp` (`dom=3`, PROOF-READ, `EtaleAwayOfIsEtaleAtOffSubmonoid.lean:44-52`): finite-index linear identity for $\gap(s_{ab}\lambda)$ and $c_p$.

### `P9.S7.R06.L3`
22. `GlobalTheory.T.weight_transform_injective_linear` (`dom=4`, STATEMENT-READ, `WeightTransformInjectiveLinearStatement.lean:9-11`): $\R$-linearity and injectivity of the triangular gap substitution on $RP$.

### `P9.S7.R06.L4`
23. `SquareStatements.stBase` (`dom=3`, PROOF-READ, `ExistsBase.lean:103-146`): packaging the resolved base compactification over a finite field extension.
24. `GlobalTheory.T.snc_model_boundary_coords` (`dom=15`, STATEMENT-READ, `SncModelBoundaryCoordsStatement.lean:18-20`): translating SNC boundary locus into coordinate ideal zeroes.
25. `GlobalTheory.T.hodgeCpt_bases_linearIndependent_span` (`dom=3`, STATEMENT-READ, `HodgeCptBasesLinearIndependentSpanStatement.lean:9-11`): packaging chosen eigenbundle bases.
26. `GlobalTheory.T.frame_via_twisted_generators` (`dom=3`, STATEMENT-READ, `FrameViaTwistedGeneratorsStatement.lean:7-9`): full-rank linear-form matrix left inverse over field $\Omega$.
27. `GlobalTheory.T.flagModel_frame_height_comparison` (`dom=2`, STATEMENT-READ, `FlagModelFrameHeightComparisonStatement.lean:14-16`): positivity of Gram blocks on interior charts and dual-frame pairing.
28. `GlobalTheory.T.cutoff_function_on_compatible_atlas` (`dom=14`, STATEMENT-READ, `CutoffFunctionOnCompatibleAtlasStatement.lean:14-16`): smooth partition-of-unity gluing of local chart bounds.
29. `SquareStatements.alg_of` (`dom=6`, PROOF-READ, `IsMultiHomogRenameBaseInc.lean:57-85`): pulling back a boundary-vanishing form along `baseInc`.
30. `HeightCancellation.stHt` (`dom=2`, PROOF-READ, `HtCancel.lean:19-105`): persistence of locally free Hodge–Tate co-lattice subbundles under finite birational cover.
31. `SquareStatements.Sing.stSing_of` (`dom=7`, PROOF-READ, `SameOrbitTrans.lean:101-283`): coordinate-orbit log-norm cancellation given block-determinant identities.
32. `SquareStatements.stXB` (`dom=2`, PROOF-READ, `SmoothComb.lean:19-46`): smooth conjugation-invariant tensor combinations of regularised lines $x_t(r)$.

### `P9.S7.R06.L5`
33. `PositivityTheory.Xgp.t_c_swap` (`dom=1`, PROOF-READ, `XCSwap.lean:8-39`): finite-index column lookup verifying $c_a,c_b$ lie in the same signature block and $\sum \xi_{\tau,a}\,\mathrm{dy}(\cdot,k_0)=-2$.
34. `GlobalTheory.T.flag_adjacent_rows_analytic` (`dom=10`, STATEMENT-READ, `FlagAdjacentRowsAnalyticStatement.lean:8-10`): compatibility of forgetful projections $q_0,q_1$ away from $(\tau,a)$.
35. `GlobalTheory.T.two_map_pullback_energy` (`dom=4`, STATEMENT-READ, `TwoMapPullbackEnergyStatement.lean:8-10`): bounded-singularity/regularity transfer along two holomorphic maps over common $(L',s')$.

### `P9.S7.R06`
36. `SquareStatements.poly_smul_of_sameSing` (`dom=12`, PROOF-READ, `PolySmulOfSameSing.lean:24-70`): degree-ratio scaling of $\mathrm{PB}$ and $\mathrm{degPoly}$ on common birational cover.
37. `SquareStatements.sq_of` (`dom=3`, PROOF-READ, `SqOf.lean:13-34`): wiring `tie_of` and `stCmp` outputs to `SquaresS`.
38. `GlobalTheory.CompanionTheory.Ar.Top.eval_rho_antisymDelta_ne` (`dom=1`, PROOF-READ, `EvalRhoAntisymDeltaNe.lean:52-63`): non-vanishing of Vandermonde product at staircase $\rho_{\mathrm{wt}}$.
39. `SquareStatements.antisymmetry_transposition_factor` (`dom=7`, PROOF-READ, `AntisymmetryTranspositionFactor.lean:11-69`): scalar division by $m\cdot n_F>0$ in the antisymmetry identity.

---

## 6. Ledger Entries

Recorded in `\begin{remark}[Ledger]\label{res:P9.S7.R06.rem}\Origin{F}` (29 deep imported sub-theorems invoked via their statements and sketches without full internal leaf reconstruction):
1. **Fibrewise charts and spherical-zonal evaluation (`P9.S7.R06.L1`)**: `GlobalTheory.T.square_parametrized_density_formula` (`dom=36`), `GroundTheory.Heights₂.Heights.FlagBundles.FibreConstantClosedForm.full` (`dom=78`), `GroundTheory.Heights₂.Heights.Inter.FibreLocal.proof` (`dom=65`), `GlobalTheory.T.log_sine_monge_ampere_normalized` (`dom=165`), `GlobalTheory.T.log_sine_monge_ampere_integral` (`dom=238`).
2. **Hodge compactification, Plücker flag model, and Hodge-metric base charts (`P9.S7.R06.L4`)**: `GlobalTheory.T.hodge_cpt_projective_model` (`dom=37`), `GlobalTheory.T.exists_twisted_generators` (`dom=16`), `GlobalTheory.T.hodgeCpt_frame_divisor_formula` (`dom=68`), `GlobalTheory.T.hodgeCpt_frame_height_formula` (`dom=66`), `GlobalTheory.T.flag_model_exists_of_given` (`dom=413`), `GlobalTheory.T.lowerBound_height_on_boundary` (`dom=47`), `GlobalTheory.T.flagModel_global_height_identity` (`dom=26`), `GlobalTheory.T.base_metric_exists_of_given` (`dom=175`), `GlobalTheory.T.flagModel_arith_dimension_boundary` (`dom=22`), `GlobalTheory.T.flag_analytic_data_uniformised` (`dom=29`), `GlobalTheory.T.flag_cover_degree_one_realisation` (`dom=31`), `HeightCancellation.stSing` (`dom=91`).
3. **Incidence log resolutions and adjacent-swap pullback (`P9.S7.R06.L5`)**: `GlobalTheory.T.flag_adjacent_rows_resolution` (`dom=53`), `GlobalTheory.T.flag_adjacent_rows_dimension` (`dom=129`), `GlobalTheory.T.flag_adjacent_rows_log_resolution` (`dom=87`), `GlobalTheory.T.flag_adjacent_rows_base_metric` (`dom=197`), `GlobalTheory.T.flag_adjacent_swap_square_system` (`dom=495`), `PositivityTheory.Xgp.t_c_w_sec` (`dom=25`), `PositivityTheory.Xgp.t_c_sqsys` (`dom=919`), `GlobalTheory.T.flag_cover_realisation_pullback` (`dom=921`).
4. **Immersion-to-algebraicity and twisted Hodge-tie comparison (`P9.S7.R06`)**: `GlobalTheory.T.root_model_origin_compatibility` (`dom=21`), `SquareStatements.stCmp` (`dom=35`), `GlobalTheory.T.twisted_hodge_tie_compare` (`dom=134`), `GlobalTheory.T.theta_uniformisation_complex_abelian_varieties` (`dom=1`, ambient assumption inside `Given`).

---

## REVIEW RESPONSES

All issues identified in `E:/Riemann Hypothesis/paper/tex/reviews/P9_S7_a.review.md` were repaired in place:
1. **Overview & Conventions**: Fixed dangling `\cref{sec:P9.S8}` to plain prose `"in the next section"`; separated $m\mathrm{Deg}(B,c,u,s)$ ($s\in\R$) from $t_s=\exp(-1/s^2)$ ($s>0$); added explicit definitions of $\gap(u,p)$, $h_{\mathrm{Fl}}^{\mathrm{wt}}$, $\rho_{\mathrm{wt}}$, $S.\mathrm{degPoly}^{\mathrm{wt}}$, and $\vol(S)$.
2. **`P9.S7.R01`**: Added the missing third conjunct of `RootTower.Proportional` ($B$-independence of $\mathrm{geoFun}$ on $RPA$) to hypothesis~(a).
3. **`P9.S7.R02.L1`**: Restored quantifier $B\in\N$ (from $B\ge2$) matching Lean; replaced the blind delegation `\LeanRef{GlobalTheory.T.arith_intersection_section_bound}` with the explicit $n\to\infty$ rational-section limit proof from `IntersectionSectionLogIntegral.lean`.
4. **`P9.S7.R02`**: Cited `\cref{res:P9.S5.R01}(b)` directly instead of `\LeanRef{flag_degree_le_gap}`.
5. **`P9.S7.R06.L1`**: Defined $\xi_{\mathrm{pot}}(G,z_0)$ and $\log\sin_G(z_0,z_1)$ unambiguously (removing ambiguous $\wedge_G$ notation); fixed the missing factor of $\pi$ in the $\C$-integral (`-(2/\pi)^{d+1}\pi\,\ell(\dots)`); defined $E_Y(G_n,\alpha,k)$ and $E_W(G_n,\alpha,k,i)$ explicitly; reconstructed the Hessian block expansion, Archimedes sphere moment, and telescoping sum $\sum_{i<k} P_{k,i}=Y_1(Y_0^{2k}-Y_1^{2k})/(Y_0+Y_1)$; moved non-routine leaves to the Ledger remark.
6. **`P9.S7.R06.L2`**: Defined $\gap(\lambda,p)$ and $P_{\mathrm{Re}}:=\mathrm{Re}.\mathrm{PB}(I)$; fixed variable clash $(\sigma,i)\to(\tau',i)$; corrected $\mathrm{interp}_k(i)$ to $1$ copy of $X_1$, $2i$ copies of $X_0$, $2(k-i)$ copies of $X_1$, and $d+2-2k$ copies of $A_0$; fixed degree attribution ($X_1$ has degree $-2$ on $\mathbb{P}^1_{\kappa_1(k_0)}$ whereas $g/h$ has $\mathrm{div}(g/h)=[\Delta]$ of degree $+1$ on $\kappa_1(k_0)$); defined $W_{k,i}$ explicitly and explained $t\downarrow0$ convergence via `\cref{res:P9.S6.R06.L2,res:P9.S6.R06.L3}`; removed non-routine `\LeanRef` pointers where Steps 1–2 already carry the proof.
7. **`P9.S7.R06.L3`**: Widened cut index to $j\in\{0,\dots,N\}$; used defined $\vol(S)$ and $h_{\mathrm{Fl}}^{\mathrm{wt}}$; fixed multiplication typo $\cdot(\lambda_{\tau,a}-\lambda_{\tau,b})$ to polynomial evaluation at $\lambda_{\tau,a}-\lambda_{\tau,b}$; added homogeneity check of degree $d_{\mathrm{Fl}}+1$; replaced mis-cited `\LeanRef`s with `\cref{res:P9.S5.R01,res:P9.S5.R04,res:P9.S6.R12}`.
8. **`P9.S7.R06.L4`**: Rewrote statement to eliminate the undefined $M$ and $\mathrm{Re}_{\mathrm{cov}}$ clash, restore the root model $M_{\mathrm{root}}$ and Hodge tie $t'$, include the `IsCptGen` property on $\xi_0$ and moduli model hypothesis on $Y$, and state the Hodge--Tate co-lattice vector-bundle property accurately; expanded Steps 1–4 with genuine mathematical sketches and moved non-routine leaves (`dom=16..413`) to the Ledger remark.
9. **`P9.S7.R06.L5`**: Added explicit $d+2$ arithmetic-dimension hypothesis (`IsArithVar`), removed over-restriction to `L4`'s PEL setting, unified notation with `L4`, sketched the `lastCol` shear coordinates, $W_{\mathrm{co}}(\tau,a)$, $2\times2$ Gram blocks, and flag-cover pullback, and moved deep log-resolution/chart leaves to the Ledger remark.
10. **`P9.S7.R06` & Ledger**: Resolved critical intra-statement letter clashes ($p$ vs $\mathsf p$, $a$ vs $c'$); restored $B\in\N$ and `"prime"` in hypothesis~(b); named $\mathrm{pt}_{c'}$ in hypothesis~(a); corrected Step 1 (`\xi_0` on $Y$, restriction `comap some`, scalar relation $e_1 m = e_2 m_{B,c'}$) and Step 2 (recalled $\rho_{\mathrm{wt}}$, replaced mis-tagged `\LeanRef`s with `\cref{res:P9.S5.R01,res:P9.S5.R04,res:P9.S6.R06,res:P9.S6.R12}`); added `\begin{remark}[Ledger]\label{res:P9.S7.R06.rem}`.
11. **Final compile verification**: `build_section.py --name P9_S7_a` passed at **21 pages** with `0` undefined control sequences, `0` multiply defined labels, `0` overfull boxes > 10pt (max 8pt), `0` missing Lean names, and `0` missing `\cref` targets.


---

## CLOSURE (closing editor, job P9_S7_a+1, 2026-11-30)

Ledger remark `res:P9.S7.R06.rem` had four items; item (1) and item (4) are resolved, items (2) and (3) remain (the remark is kept, rewritten to name only what is still open, with sizes).

| Item | Kind | Action |
|---|---|---|
| (1) fibrewise charts, density expansion, spherical-zonal evaluation, assembly of the fibre integral (`res:P9.S7.R06.L1`) | (4) real argument | New lemma `res:P9.S7.R06.L6` (zonal evaluation of the log-sine kernel: azimuthal average by Jensen's formula, bilinear formula by Archimedes and integration by parts, corner evaluation of G_k = d0 d1 g_k, rotation and homogeneity, polynomial form). Proof of L1: the derivation of the two Monge-Ampere density formulas from the block Hessian is written (each one-dimensional diagonal entry is supplied by a different slot; d0 d1 of the product of the slot linear forms is P_{k,i}); the zonal step now cites L6 (b); the norm identity for g_H is cited from the definition of the square system. |
| (2) Hodge compactification, Pluecker flag model, base metric, degree-one cover (`res:P9.S7.R06.L4`) | (5) still open | Kept as item (1) of the rewritten Ledger: entry `SquareStatements.tie_of` (dom 625), containing `flag_model_exists_of_given` (413), `base_metric_exists_of_given` (175), `HeightCancellation.stSing` (91), the frame divisor and height formulas, and the degree-one realisation. |
| (3) incidence log resolutions, adjacent-swap square systems, descent to the flag cover (`res:P9.S7.R06.L5`) | (5) still open | Kept as item (2) of the rewritten Ledger: entry `GlobalTheory.T.flag_cover_realisation_pullback` (dom 921), essentially all inside `PositivityTheory.Xgp.t_c_sqsys` (919), containing `flag_adjacent_swap_square_system` (495), `flag_adjacent_rows_base_metric` (197), `flag_adjacent_rows_dimension` (129), `flag_adjacent_rows_log_resolution` (87), `t_c_w_sec` (25). |
| (4a) immersion to algebraicity (`root_model_origin_compatibility`, `o_algover`, `hodge_cpt_multihomog_form`) | (4) real argument | New definition `res:P9.S7.R06.D1` (algebraic realisations; Hodge ties) and new lemma `res:P9.S7.R06.L7` with a five-step proof following `o_algover`: surjectivity of pi; interior-detecting form (`exists_form_interior`); descent of the form to the factor k0 by a polynomial relation over the ring of block-k0 ratios (`AlgOv.norm_form`, `norm_chart`); boundary vanishing through the interior compatibility of the root origin; embedding properties. Cited in the proof of `res:P9.S7.R06`. |
| (4b) twisted Hodge-tie comparison (`SquareStatements.stCmp`, `twisted_hodge_tie_compare`) | (4) real argument | New lemma `res:P9.S7.R06.L8` (statement of `twisted_hodge_tie_compare`, for a general host automorphism g) with an eight-step structured proof following `pair_iso`: generic Lie comparison theta; common field for two generic flags (`l_genflag`); common normal model (`j_normal`); pull-back of both compactifications (`pull_both`); Lie-model comparison phi on Z (extension of the twisting isomorphism over the normal Z by A.9.7 (e); de Rham, Hodge-Tate, interior and Gram compatibilities; `CmpHodgeTied_holds`); the flags correspond (`twisted_hodge_cpt_flag`); interior adapted frames (`hodge_compactification_interior_point`) and the form b (L7, Step 2); the root lines are isometric (`hodge_cpt_iso_compare`). Cited in the proof of `res:P9.S7.R06` with g = id, Phi = id. |
| (4c) complex theta uniformisation (`theta_uniformisation_complex_abelian_varieties`) | (2) classical | Cited in Step 7 of L8: `res:A.9.7` (d) and Mumford, Abelian varieties, Ch. I, sections 1-3; the formalization proves it from the laws of abelian schemes (`thetaUnifAV_closed`, `thetaUnifAV_of_laws`, `allSixLaws`). Appendix A request filed (theta functions and Weil pairing in the form used). |

### Lean declarations read in this pass
- PROOF-READ: `PositivityTheory.UnitarySelfGeneration.o_algover` (OAlgover.lean:25-124); `GlobalTheory.CompanionTheory.Ar.Cmp.HInterior.exists_form_interior`, `exists_homog_form_point`, `isLocallyNoetherian_of_coordTie` (HodgeCptMultihomogForm.lean:1-179); `PositivityTheory.UnitarySelfGeneration.AlgOv.norm_form` (OAlgoverAlg.lean:339-359) and the first 60 lines of `AlgOv.norm_chart`; `GlobalTheory.CompanionTheory.Ar.PairIsoK.pair_iso` (PairIso.lean:232-401, top level); `GlobalTheory.CompanionTheory.Ar.CmpTied.cmpHodgeTied` (CmpHodgeTiedHolds.lean:16-49, top level); `SquareStatements.stCmp` (PolySmulOfSameSing.lean:71-96); `GroundTheory.Heights2.Heights.FlagBundles.FibreConstantClosedForm.proof` (PFibreConstantClosedForm.lean:278-296); the definitions `Cmp.AlgOver`, `Cmp.IsEmbedded`, `Cmp.HodgeTie`, `Cmp.IsImageCpt`, `Cmp.IsoLineOn`, `Cmp.IsLineIso`, `Cmp.UnitRatio`, `Cmp.IsDefectOn`, `Cmp.fundOnRoot`, `Cmp.rootOnFund`, `I4.imageZ`, `I4.blockFnField`, `I4.IsPullHerm`, `HodgeComparisonCompatibility`, `ThetaUnifAV`, `IsGenericFlag`, `HostAut`, `twistSAB`; the statement file FlagBundles/Statements.lean:120-260 (gKernel, kernelL, zonalKernel, ZonalBilinearFormula, GHatIdentity, FibreConstantClosedForm, FibreIntegralInvariant).
- STATEMENT-READ: `GlobalTheory.T.root_model_origin_compatibility`, `GlobalTheory.T.twisted_hodge_tie_compare`, `GlobalTheory.T.twisted_hodge_cpt_compare`, `PositivityTheory.UnitarySelfGeneration.l_genflag`, `PositivityTheory.UnitarySelfGeneration.j_normal`, `PairIsoK.pull_both`, `GlobalTheory.T.twisted_hodge_cpt_flag`, `GlobalTheory.T.hodge_compactification_interior_point`, `GlobalTheory.T.hodge_cpt_iso_compare`, `GlobalTheory.T.hodge_component_twist_automorphism`, `GlobalTheory.T.hodge_cpt_multihomog_form`, `GlobalTheory.T.theta_uniformisation_complex_abelian_varieties`, `GlobalTheory.thetaUnifAV_closed`, `GlobalTheory.thetaUnifAV_of_laws`, `GlobalTheory.allSixLaws`, `GlobalTheory.T.square_parametrized_density_formula`, `GlobalTheory.T.xi_potential_hessian_decomposition`, `GlobalTheory.T.mixed_discriminant_linear_functional`, `GlobalTheory.T.cm_type_host_aut_permutation`, `GlobalTheory.T.comparison_of_inputs_avoidance` (checked: it proves CmpSt and is not part of L8), `GlobalTheory.T.log_sine_monge_ampere_normalized` (dependencies only).
- Honesty note on L8. The statement is that of `twisted_hodge_tie_compare` except that its two Prop hypotheses (HodgeComparisonCompatibility, ThetaUnifAV) are dropped, because both are proved theorems in the archive (`CmpHodgeTied_holds`, `theta_uniformisation_complex_abelian_varieties`); this is said in a sentence after the statement. The proof is a structured proof: Steps 1-8 follow `pair_iso` (PROOF-READ at top level); Steps 1, 2, 3 and 5 are constructions whose idea is on the page and whose formal proofs were read at statement level only. In Step 5 the extension of the twisting isomorphism from the open part over the normal Z (A.9.7 (e)) is the mathematical route given in the text; the formal route goes through `hodge_component_twist_automorphism` (`FrameRebase.tied_generic_fibre`), read at statement level. That the two routes agree in substance is INFERRED.
- Honesty note on L6. All five steps are written; the Lean proofs of ZonalKernel, ZonalBilinearFormula and GHatIdentity were not read line by line (statements read); the computation in the text was checked by hand (corner values, the u-terms and k-terms of D_{G_k}, the final sum).

### Changed or added statements
- `res:P9.S7.R06.L6` added; `res:P9.S7.R06.D1` added (definition); `res:P9.S7.R06.L7` added; `res:P9.S7.R06.L8` added; `res:P9.S7.R06.L4` changed only by a cross-reference to D1 (b) for the term "Hodge tie" (object now defined).

### DELEGATED TO THE FORMALIZATION (new pointers, this pass)
- `GlobalTheory.T.xi_potential_hessian_decomposition`: STATEMENT-READ; direct differentiation of the P1-potential at a normal frame (G = I, dG = 0) giving the block Hessian; a computation.
- `GlobalTheory.T.mixed_discriminant_linear_functional`: STATEMENT-READ; multilinearity of the mixed discriminant written as a linear functional of a product of linear forms; bookkeeping.
- `GlobalTheory.CompanionTheory.Ar.Cmp.HInterior.exists_form_interior`: PROOF-READ; the argument (open abelian locus, basic open in a chart, homogenisation, evaluation homomorphism) is written in L7 Step 2; the pointer covers the scheme-theoretic bookkeeping.
- `PositivityTheory.UnitarySelfGeneration.AlgOv.norm_form`: PROOF-READ (with the first 60 lines of `norm_chart`); the elimination idea is in L7 Step 3; the pointer covers homogenisation and the product over charts.
- `GlobalTheory.T.cm_type_host_aut_permutation`: STATEMENT-READ; the induced permutation of the CM type and of the labels; finite bookkeeping.
- Structured-proof pointers in L8 (ideas on the page, formal proofs STATEMENT-READ; not claimed routine): `twisted_hodge_cpt_compare`, `l_genflag`, `j_normal`, `pull_both`, `CmpHodgeTied_holds`, `hodge_component_twist_automorphism`, `twisted_hodge_cpt_flag`, `hodge_compactification_interior_point`, `hodge_cpt_iso_compare`, `pair_iso`.
- `GlobalTheory.T.theta_uniformisation_complex_abelian_varieties`: STATEMENT-READ; classical result proved from scratch in the archive (kind (2), not (c)).

### Review responses and editors' items
- No line of this evidence file is addressed to "the editors"; no audit file flags `P9.S7.R0x` for proof repair; the referee's findings are all marked repaired under REVIEW RESPONSES. Nothing further applied.

### Build
`build_section.py ... P9_S7_a.tex --name P9_S7_a_close`: OK, 30 pages (was 21), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 8pt), 124 expected undefined references to other files (all in the label index, or the equation label eq:P9.S6.R12.PBprop of P9_S6_d).

---

## CLOSURE (PASS 2)

Ledger remarks before Pass 2: 1 (`res:P9.S7.R06.rem`, 2 items). Ledger remarks after Pass 2: 0 (`res:P9.S7.R06.rem` rewritten as an ordinary remark "Inputs of \cref{res:P9.S7.R06}" pointing to `res:P9.S7.R06.L6`--`res:P9.S7.R06.L10`). Build `P9_S7_a_close`: 32 pages (was 30), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 8pt).

### Per Ledger item resolved in Pass 2
- `res:P9.S7.R06.rem` (1) (`SquareStatements.tie_of`, `dom=625`, including `flag_model_exists_of_given` 410, `base_metric_exists_of_given` 175, `HeightCancellation.stSing` 91): kind (4) real argument. PROOF-READ `ChooseTwoAdd.lean` (`tie_of`), `FlagModelExistsOfGiven.lean` (`flagModelExists`), `BaseMetricExistsOfGiven.lean` (`baseMetricExists_of_given`), `ExistsBase.lean` (`stBase`), `StSing.lean`, `SameOrbitTrans.lean` (`stSing_of`), `BlockDiagMinorNeZero.lean`, `JacobiBlocks.lean` (`jacobi_blocks`, `jacobi`, `log_mu`, `pot_eq`, `c4`). Added `res:P9.S7.R06.L9` (Jacobi block-determinant cancellation) before `L4` and expanded Steps 1--4 of `res:P9.S7.R06.L4`.
- `res:P9.S7.R06.rem` (2) (`GlobalTheory.T.flag_cover_realisation_pullback`, `dom=921`, `PositivityTheory.Xgp.t_c_sqsys` 919, `flag_adjacent_swap_square_system` 495, `XCWSec.lean` `t_c_w_sec` 25): kind (4) real argument. PROOF-READ `FlagCoverRealisationPullback.lean`, `FlagAdjacentSwapSquareSystem.lean` (`ansq_exists`), `FlagAdjacentRowsBaseMetric.lean` (`WSq.Sec.main`), `FlagAdjacentRowsLogResolution.lean` (`WSq.fibre_potentials`), `TwoPointFibreTwistedResolutionStatement.lean`, `XCWSec.lean` (`t_c_w_sec`), `PositivityTheory.Xgp.t_c_sqsys`, `MapAevalInt.lean` (`c_algsq.lc`). Added `res:P9.S7.R06.L10` before `L5` and completed the flag-cover descent in the proof of `res:P9.S7.R06.L5`.

### DELEGATED TO THE FORMALIZATION (Pass 2)

| Lean Declaration | Evidence | Scope / Why Routine |
|---|---|---|
| `HeightCancellation.C4.jacobi`, `grN_rev`, `log_mu`, `c4` | PROOF-READ | Explicit Jacobi block-determinant cancellation written in `res:P9.S7.R06.L9` |
| `SquareStatements.stBase` | PROOF-READ | Torsion-adjoined base SNC model and projective Hodge compactification lift (`res:P9.S6.R04.L4` route) |
| `GlobalTheory.T.exists_twisted_generators`, `frame_via_twisted_generators`, `hodgeCpt_frame_change_determinant`, `hodgeCpt_frame_divisor_formula`, `hodgeCpt_frame_height_formula` | STATEMENT-READ / PROOF-READ (`flagModelExists`) | Twisted generators, left inverses, Pl\"ucker minor coordinates, and frame-divisor/height formulas |
| `GlobalTheory.T.flagModel_frame_height_comparison`, `flagModel_height_lower_estimate`, `cutoff_function_on_compatible_atlas`, `exists_local_holo_isPeriodGram_blockG_baseGram`, `flagModel_arith_dimension_boundary`, `flag_analytic_data_uniformised`, `flag_cover_degree_one_realisation` | STATEMENT-READ / PROOF-READ (`baseMetricExists_of_given`) | Interior Gram comparison, partition-of-unity smoothing, holomorphic period charts, and Cauchy--Binet/big-cell uniformisation |
| `GlobalTheory.T.flag_adjacent_rows_resolution`, `flag_adjacent_rows_analytic`, `two_map_pullback_energy`, `flag_adjacent_rows_base_metric`, `flag_adjacent_rows_dimension`, `flag_adjacent_rows_log_resolution`, `two_point_fibre_twisted_resolution` | STATEMENT-READ / PROOF-READ (`ansq_exists`, `Sec.main`, `fibre_potentials`) | Incidence log resolution, pullback energy bound, $2\times 2$ shear minor-norm identity, and $\log\sin$ chart verification written in `L10`~(i) |
| `PositivityTheory.Xgp.t_c_w_sec` | PROOF-READ | Rational diagonal section $g/h$ from left-inverse frames and shear parameter written in `L10`~(ii) |
| `PositivityTheory.Xgp.c_algsq.lc`, `c_sqsys.mapsTo_twoFlagFramesOrthogonal_of_isometry`, `t_c_sqsys` | PROOF-READ / STATEMENT-READ | Evaluation of $g/h$ at complex cone points, log-resolution pullback along $\mathrm{Cv}$, and flag-cover descent written in `L5` |

---

## PASS 2 REFEREE

- **Referee report:** `E:/Riemann Hypothesis/paper/tex/reviews/closure/P9_S7_a.referee2.md`.
- **Lean & label verification:** All 131 unique Lean names in `P9_S7_a.tex` verified in `decls.sqlite` (including `HeightCancellation.C4.pot_eq`); all Pass 2 added results (`res:P9.S7.R06.L9`, `res:P9.S7.R06.L10`, `res:P9.S7.R06.rem`) audited against `sig`/`src`.
- **Repairs applied in `P9_S7_a.tex`:**
  - `res:P9.S7.R06.L9`: placed `HeightCancellation.c4` first on `\Lean{...}` ahead of the `StSing` wrapper `HeightCancellation.stSing`, and clarified that `\mathrm{stepCols}(i)` is an index set.
  - `res:P9.S7.R06.L4` (Step 3 proof): replaced undefined $d+1=d_{\mathrm{Fl}}$ with $d_{\mathrm{Fl}}$.
  - `res:P9.S7.R06.L10`: decoupled part~(ii) from $BM, FA$ and the analytic hypotheses of `L5` so `L5` can validly apply~(ii) to $M'$; defined $\xi_2$ and $\kappa_0,\kappa_1$ in the statement; clarified arithmetic dimension $d+3$ and complex dimension $d+2$ of $W_{\mathrm{co}}(\tau,a)$.
- **Post-repair build (`P9_S7_a_g`):** OK, 32 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 8pt).

---

## AUDIT REPAIR

Job R1_P9_S6_c+1 (2 Dec 2026), following `reviews/audit_FA9_04b.md` (units `P9.S7.R06.L4`, `P9.S7.R06.L10`).

### res:P9.S7.R06.L4 (proof completed; Ledger remark `rem:P9.S7.R06.L4.ledger` deleted)

**What was added.** The last sentence of the proof now ends with "which is (iii)". A final paragraph, *Square systems of $\mathrm{Re}_{\mathrm{cov}}$*, was added. It sets $d:=d_{\mathrm{Fl}}-1\ge0$ and checks the hypotheses of `L5` for $(M,BM,FA,\mathrm{Cv},\mathrm{Re}_{\mathrm{cov}})$ at cut $j=p$: rank $N\ge2$, $p\le N$, arithmetic dimension $d+2$, $FA$ of dimension $d+1$, and $\mathrm{Cv}$ a flag cover with the cover realisation of Step 3. The inputs of L5 are R07 (proved unconditionally), R08 and S6.R06 (hypotheses of L4). The proof of L5 does not use L4. L5 then gives the square-system clause of (ii), exactly as `tie_of` does (line 87, `FS : Nonempty (PB.FlagSys CR.Re D.p)` with `sq` from `flag_cover_realisation_pullback`). Statement unchanged.

**Lean declarations read.**
- PROOF-READ: `SquareStatements.tie_of` (lines 55-141, including the construction of `FS`).
- STATEMENT-READ: `GlobalTheory.T.flag_cover_realisation_pullback`.

**What remains.** Nothing for this result.

### res:P9.S7.R06.L10 (proof of (i) completed; Ledger remark `rem:P9.S7.R06.L10.ledger` deleted)

**What was added.**
- In the first paragraph of the proof of (i), the pointer for $q_0,q_1$ now refers forward to the new paragraph.
- New paragraph *The two projections*. It covers the block maps $\varpi_0,\varpi_1$; the pull-back of ideals; functoriality of log resolutions, which gives $\eta_0,\eta_1$; $q_i:=\pi_{FA.\mathrm{Re}}\circ\eta_i$; and bijectivity of $\pi_{FA.\mathrm{Re}}$ from degree 1 and the empty branch set. It proves three things: lift compatibility; injectivity of $(q_0,q_1)$, by combining the two orbit relations and using injectivity of the lift of $RW$ modulo orbits; and the base and phase agreement.
- The end of the $Q$ paragraph now refers to $L'$, $v$, cst instead of citing the root.
- New paragraph *The map $e$*: $e=\mathrm{id}_{RW.X}$, holomorphic and of degree 1 off $\emptyset$.
- New paragraph *The shear minor-norm identity*. It reduces the identity to data in the orbits of $\mathrm{lift}(x,x)\circ\varpi_i$, using surjectivity of $\pi$ and lift compatibility. It then has four steps: (a) twisted charts and holomorphic representatives; (b) the section $v=f\prod c_o^{\mathsf a'_o}\psi_{i_0}$ and the potential $\log h_{A'}\circ\mathrm{lift}+\mathrm{cst}$, with $\mathsf a'=-\frac12(\kappa_{0,*}\xi_2+\kappa_{1,*}\xi_2)$; (c) the computation, by homogeneity and the Fubini-Study formula; (d) independence of the representing data. It closes with the remark that admissible data force $\psi_{i_0}(x)\ne0$.
- Symbols were chosen so as not to collide with the statement: $\varpi_i$ (block maps), $\eta_i$ (maps of resolutions), $\zeta_i$ (points).

Statement unchanged.

**Lean declarations read.**
- PROOF-READ: `GlobalTheory.CompanionTheory.Ar.PB.WSq.ansq_exists` (body of `GlobalTheory.T.flag_adjacent_swap_square_system`, lines 24-167), `GlobalTheory.CompanionTheory.Ar.PB.WSq.Pr.two_projections`, `Pr.injective_of_degree_one`, `Pr.exists_holo_of_centre`, `Pr.basePart_snd`, `Pr.orbit_of_two`, `GlobalTheory.CompanionTheory.Ar.PB.Proj.holoMap_of_blockProj` (top level), `GlobalTheory.CompanionTheory.Ar.PB.WSq.Sec.main` (body of `flag_adjacent_rows_base_metric`), `Sec.isNormFn_logNormSec_diagSec`, `GlobalTheory.CompanionTheory.Ar.PB.WSq.Sec.LocGen.main` (body of `flag_adjacent_twisted_measure`), `GlobalTheory.CompanionTheory.Ar.PB.WSq.Sec.Indep.normRhs_indep` (body of `flag_adjacent_two_frames_orbit`, top level).
- STATEMENT-READ: `GlobalTheory.T.flag_adjacent_swap_square_system`, `GlobalTheory.T.flag_adjacent_rows_analytic`, `GlobalTheory.T.flag_adjacent_swap_varieties_arithmetic`, `GlobalTheory.T.flag_adjacent_rows_base_metric`, `GlobalTheory.T.flag_adjacent_twisted_measure`, `GlobalTheory.T.flag_adjacent_twisted_resolution_alt`, `GlobalTheory.T.holomorphic_frame_metric_near_point`, `GlobalTheory.T.twisted_metric_log_formula`, `GlobalTheory.T.flag_adjacent_two_frames_orbit`, `GlobalTheory.T.flag_adjacent_frame_comparison`, `GlobalTheory.T.flag_adjacent_orbit_comparison`, `GlobalTheory.T.flag_adjacent_twisted_resolution`, `ReciprocityTheory.AnForm.M.isDegreeOff_id`.
- Definitions read: `FlagAn` (fields `J_top`, `deg_one`, `br_empty`, `pr_eq`, `step_ph`), `AnLogRes` (field `inj`), `IsNormFn`, `normRhs`, `IsLocSec`, `IsPtData`, `potA`, `aDeg`, `xiDeg`, `secPot`, `diagSec`, `diagSet`, `fstPt`, `sndPt`, `v₀`, `v₁`.

**What remains.** Nothing for this result. Points delegated to pointers, each with its statement read: `flag_adjacent_twisted_resolution_alt` (local holomorphic representatives in the twisted charts, dom 17); `flag_adjacent_two_frames_orbit` (independence of the right side of the identity from frame and representatives, a determinant computation, dom 100; its two halves `flag_adjacent_frame_comparison`, dom 66, and `flag_adjacent_orbit_comparison`, dom 28, were read at statement level only); `holomorphic_frame_metric_near_point`. The printed text states what each gives. The frames of a flag model, "good at" and "exactly represented" are still used informally, as in the corrected statement, because the paper has no definitions for them (noted by the audit).

**Build.** `build_section.py ... P9_S7_a.tex --name P9_S7_a_rep`: OK, 35 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 8pt). The undefined references are to labels of other files (`eq:P9.S6.R12.PBprop` is in `P9_S6_d.tex`, as before).

## EDITORIAL, 2 DEC 2026

Editorial pass ED9_a (Appendix A citations; no requests were addressed to this file).

- `res:A.9.28`(c) (complex principally polarised abelian varieties: lattice, $L\cong L(H,\chi)$ with $H$ positive definite, Riemann form) cited in Step 7 of the proof of `res:P9.S7.R06.L8` next to `res:A.9.7`(d) (Mumford reference dropped), and in the paragraph before that proof at "complex theta uniformisation of polarised abelian varieties". Lean read: `ReciprocityTheory.ChartRestriction.G.Geo.Tor.ThetaUnifAV` (show), the statement of `GlobalTheory.T.theta_uniformisation_complex_abelian_varieties`: its form $E_f$ is bijective, i.e. principal polarisation, as in (c).
- No printed statement changed.
- Build: `P9_S7_a_ed2`, 0 undefined control sequences, 0 multiply defined labels.
