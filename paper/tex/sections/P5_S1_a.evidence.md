# Evidence for `P5_S1_a.tex` (units `P5.S1.R01` to `P5.S1.R16`, file order)

Section 1 of Part V (*"CM periods: the Chowla--Selberg formula in the form used"*), chunk 1 of 2 (`P5.S1.R01`–`P5.S1.R16`).

**Evidence conventions.** `READ (body)` = Lean definition/structure body read field by field (`PROOF-READ` standard for definitions); `PROOF-READ` = full Lean statement and proof body read (in this writing task, cross-checked against `rhq.py sql` / `sig` / `src` outputs); `STATEMENT-READ` = declaration signature and dependent structures inspected. Source files live under `E:/Riemann Hypothesis/lean-archive/lean/src/`.

**Notation & formatting notes.**
- Following `P3_S4_a.tex`, `P5_S1_b.tex`, `P6_S2.tex`, and `P7_S5_e.tex`, the distinguished embedding of the host field $E\to\C$ is written $\phi_0$ (written $\varphi_0$ in some early blueprint sketches).
- All variable choices avoid the reserved letters of Blueprint C.1.1 / `macros.tex` ($x,\varepsilon,b,a,m,k,t,n,f,r,o,q,u,u_0$, keeping $d$ for the imaginary quadratic discriminant $-d$, $j$ for the $j$-invariant, and standard Weierstrass invariants $a_1,a_2,a_3,a_4,a_6,b_2,b_4,b_6,b_8$).

---

## Build Verification

- Standalone check (`python -X utf8 "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P5_S1_a.tex" --name P5_S1_a`, run after the final edit):
  - Status: **OK** (`E:/Riemann Hypothesis/paper/tex/build/P5_S1_a/main.pdf`)
  - **Compiled page count: 24 pages** (planned in `results_part5.jsonl`: ~18.1 pp sum of `est_pages`, well below the ~29-page limit).
  - Undefined control sequences: **0**
  - Multiply defined labels: **0**
  - Overfull `\hbox` > 10pt: **0** (max 10pt)
  - Undefined references: **20** (all external: `res:A.4.5`, `res:A.8.1`, `res:A.8.8`, `res:A.9.2`, `res:A.9.7`, `res:P2.S1.R05`, `res:P2.S1.R07`, `res:P3.S4.R02`; **0** internal `P5.S1.*` or `eq:P5S1*` undefined references).
- Combined section check (`P5_S1_a.tex` + `P5_S1_b.tex` via `build_section.py --name scratch_P5_S1_a_check`):
  - Status: **OK**, 30 pages total, **0** undefined control sequences, **0** multiply defined labels, and **0** undefined `P5.S1.*` references across chunks 1 and 2.

---

## Unit-by-Unit Evidence

### `P5.S1.R01` (Definition, Origin `F`) — Kronecker character, class points, and lattice log-period
- **Declarations checked**:
  - `GlobalTheory.IsKroneckerChar` (`ExistsIsKroneckerCharOfDiscr.lean:388-390`) — `READ (body)`.
  - `GlobalTheory.IsIdealClassPoint` (`DedekindZetaEqSumRealEisenstein.lean:66-69`) — `READ (body)`.
  - `GlobalTheory.latticeLogPeriod` (`DedekindZetaEqSumRealEisenstein.lean:183-185`) — `READ (body)`.
  - `GlobalTheory.exists_isIdealClassPoint` (`DedekindZetaEqSumRealEisenstein.lean:77-82`) — `PROOF-READ`.
  - `GlobalTheory.exists_lattice_eq_mul_tau` (`ExistsVariableChangeEqLatticeCurve.lean:37-63`) — `PROOF-READ`.
- **Sketch vs. Lean**: Exact match. `IsKroneckerChar` in Lean only constrains $\chi(N_0)=\bigl(\tfrac{-d}{N_0}\bigr)$ for odd $N_0\in\N$ (the value at $2$ is deduced in `R02` from periodicity and $d\not\equiv 1\pmod 4$). Existence of class points (`exists_isIdealClassPoint`, `exists_lattice_eq_mul_tau`) and non-vanishing of $g_2(L)^3-27g_3(L)^2$ are proved in the closing remark `res:P5.S1.R01.rem`.
- **Extra deps outside `deps`**: None (`deps: []`).

### `P5.S1.R02` (Proposition, Origin `F`) — $\zeta_\Kd = \zeta \cdot L(\cdot,\chi)$
- **Declarations checked**:
  - `GlobalTheory.dedekindZeta_eq_mul_LFunction` (`ExistsIsKroneckerCharOfDiscr.lean:507-525`) — `PROOF-READ`.
  - `GlobalTheory.QuadraticZeta.idealCount_eq_sum` (`ExistsIsKroneckerCharOfDiscr.lean:353-372`), `idealCount_prime_mul` (`239-315`), `roots_cases` (`101-134`), `eq_ker_or` (`217-236`), `discr_eq` (`23-41`), `exists_ringHom` (`42-61`) — `PROOF-READ`.
- **Sketch vs. Lean**: Exact match (and notice the blueprint sketch used `[NeZero d]` + `finrank ℚ K = 2` + `discr K = -d`; stated cleanly with $\operatorname{disc}\Kd=-d$, $d\ge 1$). As already noted in `audit_C9.md`, `IsKroneckerChar.apply_two` is used by dot notation inside `dedekindZeta_eq_mul_LFunction`; we included its complete proof for $p=2$ directly in the text.
- **Extra deps outside `deps`**: None (`deps: [P5.S1.R01]`).

### `P5.S1.R03` (Lemma, Origin `F`) — Dedekind zeta as a sum of real Eisenstein series
- **Declarations checked**:
  - `GlobalTheory.dedekindZeta_eq_sum_realEisenstein` (`DedekindZetaEqSumRealEisenstein.lean:83-116`) — `PROOF-READ`.
  - `GlobalTheory.QuadraticZeta.absNorm_eq_of_image` (`ExistsBasisEmbedding.lean:203-215`), `hasSum_ideal_of_image` (`216-247`) — `PROOF-READ`.
- **Sketch vs. Lean**: Match (`d > 4` yields $\cO_\Kd^\times = \{\pm 1\}$; $s>1$ real).
- **Extra deps outside `deps`**: Uses `P5.S1.R02` only informally in the proof to fix the $(1,e_1)$ basis setup (self-contained in Lean, so no mathematical cycle; `P5.S1.R01` is already in `deps`).

### `P5.S1.R04` (Proposition, Origin `C`) — Kronecker's first limit formula
- **Declarations checked**:
  - `GlobalTheory.tendsto_realEisenstein_sub_pole` (`TendstoRealEisensteinSubPole.lean:352-375`) — `STATEMENT-READ` / `PROOF-READ` (with `rowSum_bound` at `11-24` and helpers in `KroneckerLimit` / `WpFam`).
- **Sketch vs. Lean / Classical comparison**: Exact match with `\cref{res:A.8.1}`~(a) (and Lang, *Elliptic Functions*, Ch.~20, \S4, Thm~1, checking $-2\pi\log(\sqrt{y}\abs{\eta(\tau)}^2) = -\pi\log y - 2\pi\log\abs{\eta(\tau)}^2$; Siegel, *Advanced Analytic Number Theory*, Ch.~1, \S4). Remark `res:P5.S1.R04.rem` summarises the formalization's elementary real-variable proof without functional equations (Euler beta comparison + dominated convergence + Lambert expansion).
- **Extra deps / Unused deps**: Blueprint `deps` listed `A.4.5` alongside `A.8.1`; `\cref{res:A.4.5}` is not needed for Kronecker's first limit formula.

### `P5.S1.R05` (Lemma, Origin `R`) — Class number formula and Chowla--Selberg
- **Declarations checked**:
  - `GlobalTheory.LFunction_one_and_mean_log_eta` (`DedekindZetaEqSumRealEisenstein.lean:117-155`), `chowla_selberg_eta` (`222-244`), `chowla_selberg_lattice` (`250-258`), `chowla_selberg_discriminant` (`259-288`), `compare_expansions` (`14-61`), `latticeLogPeriod_eq` (`198-209`) — `PROOF-READ`.
- **Sketch vs. Lean / Reduction**: Exact match. Lean states these equalities in $\C$ (`LFunction 1 = ...`, `- deriv χ.LFunction 1 / χ.LFunction 1`, noting reality is immediate at `R16`). Following `Origin R`, the proof derives all parts cleanly by comparing Laurent expansions at $s=1$ using `P5.S1.R02`, `P5.S1.R03`, and `P5.S1.R04`, and records the classical `\cref{res:A.8.1}` (Lerch 1897, Chowla--Selberg 1967) references.
- **Extra deps outside `deps`**: None (`deps: [P5.S1.R02, P5.S1.R03, P5.S1.R04, A.8.1]`).

### `P5.S1.R06` (Definition, Origin `F`) — Lattice invariants and the lattice $\Lambda_{\mathfrak{c},\delta}$
- **Declarations checked**:
  - `Formalism.MainNotions.TaylorLogMetric.eisG` (`IsDiscriminantTwelfthRootOfIdealLattice.lean:41-43`), `g2` (`44-45`), `g3` (`46-47`), `discr` (`48-49`), `area` (`50-52`), `lamOf` (`53-55`), `IsCurveIdeal` (`56-58`), `IsDiscriminantTwelfthRootOfIdealLattice` (`59-61`) — `READ (body)`.
- **Sketch vs. Lean**: Exact match. Explicitly records Lean's zero-for-non-summable and $\inf\emptyset = 0$ conventions, and unfolds the host data $(E, \Kd, d, \phi_0)$ from `P3.S4.R02`.
- **Extra deps outside `deps`**: Uses `\cref{res:P3.S4.R02}` (the notion of point and host field) which was omitted from `R06`'s `deps: []`. (Wait: note `P6.S2.R03` owns `IsDiscriminantTwelfthRootOfIdealLattice`, noted parenthetically here as `twelfth root` for $\mathfrak{c}$.)

### `P5.S1.R07` (Lemma, Origin `F`) — Properties of $\Lambda_{\mathfrak{c},\delta}$
- **Declarations checked**:
  - `GlobalTheory.CurveLattice.lattice_of_curve` (`IdealPeriodLatticeOfCurveDatum.lean:136-158`) — `PROOF-READ`.
- **Sketch vs. Lean (Disagreements / Unfolding)**:
  1. `Crv D cc δ` unfolds to `IsCurveIdeal D cc ∧ IsDiscriminantTwelfthRootOfIdealLattice D cc δ`.
  2. Lean's theorem carries an unused hypothesis `admG1 D` (`_`) from `StandardLatticesGL3.lean`; dropped from the mathematical statement since only the host axioms of a point (`P2.S1.R05`, `P2.S1.R07`, `P3.S4.R02`: $d\equiv 7\pmod{16}$ prime, $[\Kd:\Q]=2$, $\operatorname{disc}\Kd=-d$, $\phi_0|_\Kd$ non-real) are used.
- **Extra deps outside `deps`**: `P2.S1.R05`, `P2.S1.R07`, `P5.S1.R01` (`res:P5.S1.R01.rem`), `P5.S1.R03` (in addition to `P3.S4.R02`, `P5.S1.R06`).

### `P5.S1.R08` (Lemma, Origin `F`) — Lattices and their invariants
- **Declarations checked**:
  - `GlobalTheory.T.latticeInvariants_periodPair_dictionary` (`LatticeInvariantsPeriodPairDictionaryStatement.lean:8-10`) — `STATEMENT-READ`.
  - `GlobalTheory.LatticeInvariants.area_eq` (`LatticeInvariantsPeriodPairDictionary.lean:61-91`), `discrete_of_eisG_ne_zero` (`94-116`), `discr_of_cyclic` (`131-143`) — `PROOF-READ`.
  - `GlobalTheory.exists_scale_of_j_eq` (`LatticeDeterminedByInvariants.lean:55-91`), `exists_isHomothetic_of_j_eq` (`92-107`) — `PROOF-READ`.
  - `GlobalTheory.IsHomothetic.latticeNormDisc_eq` (`MeanLogCovolumeEqMeanClassGroup.lean:30-38`) — `PROOF-READ`.
  - `Formalism.MainNotions.TaylorLogMetric.lamConj` (`IsDiscriminantTwelfthRootOfIdealLattice.lean:125-128`) — `READ (body)`.
  - `GlobalTheory.Glob.area_lamConj_pos` (`ExistsPowPrincipalFractionalIdeal.lean:89-95`) — `PROOF-READ`.
- **Sketch vs. Lean**: In Lean, `lamConj` is defined for an arbitrary subgroup $\Lambda\subseteq\C$, while `area_lamConj_pos` specialises to $(\mathfrak{c},\delta)$ satisfying `Crv` (`P6.S2.R03`); our statement proves existence, uniqueness, lattice property, and $\operatorname{area}(\Lambda^\rho)>0$ in full generality whenever $\Delta(\Lambda)\ne 0$ and $g_2(\Lambda),g_3(\Lambda)\in M$, directly from parts `(i)` and `(ii)`.
- **Extra deps outside `deps`**: `P5.S1.R01` (`res:P5.S1.R01.rem`).

### `P5.S1.R09` (Lemma, Origin `F`) — Lattices with complex multiplication by $\cO_\Kd$
- **Declarations checked**:
  - `GlobalTheory.lattice_cm_eq_ideal_and_covolume` (`LatticeCmEqIdealAndCovolume.lean:208-276`) — `PROOF-READ`.
  - `GlobalTheory.exists_isHomothetic_of_mk0_eq` (`MeanLogCovolumeEqMeanClassGroup.lean:172-208`) — `PROOF-READ`.
  - `GlobalTheory.embedding_eq_or_eq_conjugate` (`MeanLogCovolumeEqMeanClassGroup.lean:115-126`) — `PROOF-READ`.
- **Sketch vs. Lean**: Matches Lean (`NO-DEPS` confirmed: proved from first principles).

### `P5.S1.R10` (Proposition, Origin `C`) — Singular moduli are algebraic integers
- **Declarations checked**:
  - `GlobalTheory.CMCurves.finite_latticeJ` (`ExistsFieldCmCurvesUnitDiscriminant.lean:151-168`), `isIntegral_latticeJ` (`100-116`) — `PROOF-READ`.
  - `GlobalTheory.isIntegral_modularJ_of_ringOfIntegers` (`ModularJExpansionAndPolynomialAndIsIntegral.lean:297-313`) — `STATEMENT-READ` / `PROOF-READ`.
- **Sketch vs. Lean / Classical comparison**: Matches `\cref{res:A.4.5}` (Silverman, *Advanced Topics in the Arithmetic of Elliptic Curves*, Ch.~II, Prop.~II.1.2 & Thm.~II.6.1); remark `res:P5.S1.R10.rem` records the formalization's self-contained finiteness and $q$-expansion integrality route.
- **Extra deps outside `deps`**: Remark references `P5.S1.R08`~(iii) and `P5.S1.R09`~(i) descriptively.

### `P5.S1.R11` (Proposition, Origin `F`) — Unit-discriminant models for all ideal classes
- **Declarations checked**:
  - `GlobalTheory.CMData.exists_field` (`ExistsCmCurvesOfWeierstrassCurves.lean:77-105`), `CMData.exists_mul_of_invariants` (`70-76`) — `PROOF-READ`.
  - `GlobalTheory.exists_field_cm_curves_unit_discriminant` (`ExistsFieldCmCurvesUnitDiscriminant.lean:173-240`), `CMCurves.exists_integral_curve` (`21-56`) — `PROOF-READ`.
  - `GlobalTheory.exists_finite_model_ringOfIntegers` (`IsDiscreteValuationRingValuationSubringAtPrime.lean:117-130`) — `PROOF-READ`.
  - `GlobalTheory.exists_integral_model_of_forms` & `exists_integral_model` (`ExistsIntegralModelOfForms.lean:77-170`), `HasRationalTorsion.exists_splitCurve_sq` (`HasRationalTorsionIffMemRange.lean:327-350`), `exists_deuringCurve` (`185-228`), `exists_pow_twelve_eq_Δ` (`351-370`) — `PROOF-READ`.
- **Sketch vs. Lean**: Exact match. `exists_field_cm_curves_unit_discriminant` gives $\Delta(W)\in\cO_\Bbbk^\times$, while the internal construction `exists_integral_model` achieves $\Delta(W)=1$. Note Mathlib's `VariableChange` multiplication satisfies `2s_W = A_0`, `-(P+Q)+3r_W-s_W^2=0`, and `2t_W = B_0`, giving the exact saturation identities $(1,-4r_W,0,-28 U_W)\cdot W_3 = (1,-3r_W,s_W,-27 U_W)\cdot W_2$ with $U_W=t_W-4r_Ws_W$ verified against `ExistsIntegralModelOfForms.lean:120-154`.
- **Extra deps outside `deps`**: None (`deps: [P5.S1.R08, P5.S1.R10]`).

### `P5.S1.R12` (Proposition, Origin `R`) — From a unit-discriminant Weierstrass equation to a polarised abelian scheme
- **Declarations checked**:
  - `GlobalTheory.T.exists_ellipticCurve_polarised_lattice_family` (`ExistsEllipticCurvePolarisedLatticeFamilyStatement.lean:10-12`) & `GlobalTheory.exists_polAV_latticeFamily` (`ExistsEllipticCurvePolarisedLatticeFamily.lean:14-34`) — `STATEMENT-READ`.
  - `GlobalTheory.T.thetaUniformisation_complexAbelianVariety` (`ThetaUniformisationComplexAbelianVarietyStatement.lean:11-13`) & `ThetaUnifAV` (`ThetaUnifAV.lean:29-41`) — `READ (body)`.
  - `GlobalTheory.T.abelianScheme_laws_unconditional` (`AbelianSchemeLawsUnconditionalStatement.lean:8-10`), `Out.Laws` (`GlobalSectionsRankAlgClosed.lean:187-212`), `Out.PolBaseChangeSt` (`160-165`), `Out.RigiditySt` (`99-102`), `Out.Laws2` (`SecBaseChangeAnySt.lean:73-78`) — `READ (body)`.
  - `ReciprocityTheory.ChartRestriction.G.Out.PolAV` (`NonzeroLocus.lean:59-74`), `IsLieBasis` (`IsLieBasis.lean:26-28`), `HolUnif` (`69-84`), `HolUnif.IsDiff` (`96-101`), `HolUnif.IsAH` (`102-107`), `GlobalTheory.IsPolFibre` & `IsVecOver` (`LogHermFormOfUnitDiscriminant.lean:21-27`) — `READ (body)`.
- **Sketch vs. Lean (Misplaced root & unfolding)**:
  1. **Misplaced Lean root removed**: `GlobalTheory.T.exists_fullLevel_model_ample_frames` (`ExistsFullLevelModelAmpleFramesStatement.lean:21-23`, dom 1136) was listed in `results_part5.jsonl` for `R12`. Its sole user in the index is `GlobalTheory.topAmpExists_of_semistableReduction` (`ExistsFullLevelModelAmpleModelOfSemistableReduction.lean:24-30`), which proves existence of full-level ample models (`TopAmpExists`, Part IX), not Weierstrass-to-abelian-scheme uniformisation (and `audit_C9#C9-R12` did not include it). Excluded from `\Lean{...}` of `R12`.
  2. Unfolding `ThetaUnifAV` (`thetaUniformisation_complexAbelianVariety`) and `Laws ∧ Laws2` (`abelianScheme_laws_unconditional`) explicitly includes part `(iii)` (complex Appell--Humbert datum $(H,\chi_{\Lambda'})$, unimodular symplectic $\im H$, tangent identification, endomorphism lifting, base change, and rigidity), matching how `P5_S1_b.tex` (`P5.S1.R17`, `R20`) consumes `R12`.
  3. Reduction uses `\cref{res:A.9.7}`, `\cref{res:A.8.8}`~(a), Katz--Mazur, and Silverman.
- **Extra deps outside `deps`**: Uses `\cref{res:P5.S1.R08}`~(ii) and `\cref{res:A.8.8}`~(a) in addition to `A.9.7`. The forward blueprint references `P9.S4.R01` and `P9.S6.R01` are unnecessary after unfolding `Out.PolAV`, `IsLieBasis`, `HolUnif`, `ThetaUnifAV`, and `Laws`.

### `P5.S1.R13` (Proposition, Origin `R`) — Homomorphisms of CM curves: field of definition and integrality
- **Declarations checked**:
  - `GlobalTheory.CommonField.DefinedOver` (`ExistsNumberFieldDefiningCmCurveHoms.lean:67-70`), `CommonField.exists_field` (`83-123`) — `PROOF-READ`.
  - `GlobalTheory.PeriodMean.integral_and_conj` (`MeanLogPeriodConjugatesEqChowlaSelberg.lean:23-45`) — `PROOF-READ`.
  - `GlobalTheory.T.isIntegral_derivative_curve_hom_good_reduction` (`IsIntegralDerivativeCurveHomGoodReductionStatement.lean:8-10`) & `semiAbelian_hom_extension_dvr` (`SemiAbelianHomExtensionDvrStatement.lean:16-18`) — `STATEMENT-READ`.
- **Sketch vs. Lean / Reduction**: Matches Lean (`R`, `P_1, P_2`, `N \subset \C`, `s|_(\cO_\Bbbk)`). Reduced cleanly to `\cref{res:A.9.2}` (GAGA), `\cref{res:A.9.7}` (rigidity & semi-abelian DVR extension over $(\cO_N)_{(\fp)}$), and Silverman `\cref{res:A.4.5}`.
- **Extra deps outside `deps`**: `\cref{res:A.9.2}` and `\cref{res:A.9.7}` in addition to `P5.S1.R12` and `A.4.5`.

### `P5.S1.R14` (Lemma, Origin `F`) — Product formula for ideal generators
- **Declarations checked**:
  - `GlobalTheory.sum_log_norm_embedding_eq_finrank_mul_log_absNorm` (`SumLogNormEmbeddingEqFinrankMulLogAbsNorm.lean:75-91`) — `PROOF-READ`.
  - `GlobalTheory.PeriodMean.sum_log_norm_unit` (`MeanLogPeriodConjugatesEqChowlaSelberg.lean:126-138`) — `PROOF-READ`.
- **Sketch vs. Lean**: Exact match (`NO-DEPS` confirmed).

### `P5.S1.R15` (Proposition, Origin `F`) — The mean over conjugates equals the mean over the class group
- **Declarations checked**:
  - `GlobalTheory.mean_log_covolume_eq_mean_classGroup` (`MeanLogCovolumeEqMeanClassGroup.lean:211-313`) — `PROOF-READ`.
  - `GlobalTheory.latticeNormDisc_conjPeriods` (`MeanLogCovolumeEqMeanClassGroup.lean:67-76`) — `PROOF-READ`.
- **Sketch vs. Lean**: Exact match (double counting over `C` and `s`, with complex-conjugation branch `s|_K = \overline{\sigma_0}`).

### `P5.S1.R16` (Theorem, Origin `F`) — Mean log area of the conjugates of a unit-discriminant CM lattice
- **Declarations checked**:
  - `GlobalTheory.PeriodMean.exists_family` (`MeanLogPeriodConjugatesEqChowlaSelberg.lean:48-118`), `mean_log_area` (`141-196`), `mean_log_period` (`202-250`) — `PROOF-READ`.
  - `GlobalTheory.log_pi_sub_mean_log_latticeNormDisc` (`LogPiSubMeanLogLatticeNormDisc.lean:55-90`) — `PROOF-READ`.
  - `ReciprocityTheory.ChartRestriction.G.FreeQuotientRank.sum_embeddings_restrict` (`QCoreGlobPf.lean:13-30`) — `PROOF-READ`.
- **Sketch vs. Lean**: Both part `(a)` (`mean_log_area`, for arbitrary imaginary quadratic field with $-d<-4$ and Kronecker character $\chi$) and part `(b)` (`mean_log_period`, for point $\mathsf P$ with $\chid=\bigl(\tfrac{\cdot}{d}\bigr)$ verified via quadratic reciprocity since $d\equiv 7\pmod{16}$ is prime) are stated and proved cleanly. As in `R07`, Lean's unused `admG1 D` hypothesis in `mean_log_period` is dropped from the mathematical statement.
- **Extra deps outside `deps`**: Part `(b)` uses `\cref{res:P3.S4.R02}`, `\cref{res:P5.S1.R01}`, and `\cref{res:P5.S1.R09}` (`res:P5.S1.R09`~(iv) indirectly via `R15` and directly for quadratic reciprocity check against `R01`), in addition to `R05, R07, R08, R11–R15`. The blueprint note regarding `P9.S6.R01` is not needed in the mathematical statement once $\Lambda_{\mathfrak{c},\delta}$ and its invariants are unfolded.

---

## STATEMENT PASS

All bundled or Lean-specific predicates in `P5.S1.R01`–`P5.S1.R16` were read and unfolded into standard mathematical terms:

| Lean predicate / structure | Location | Mathematical meaning printed |
|---|---|---|
| `GlobalTheory.IsKroneckerChar` | `ExistsIsKroneckerCharOfDiscr.lean:388-390` | Dirichlet character mod $d$ agreeing with $\bigl(\tfrac{-d}{N_0}\bigr)$ on odd $N_0\in\N$ (`R01`~(a)) |
| `GlobalTheory.IsIdealClassPoint` | `DedekindZetaEqSumRealEisenstein.lean:66-69` | $\tau\in\mathbb{H}$ with $\sigma(\mathfrak{a})=\omega(\Z\tau+\Z)$ for some $\mathfrak{a}\in C$, $\omega\in\C$ (`R01`~(b)) |
| `Formalism.MainNotions.TaylorLogMetric.IsCurveIdeal` | `IsDiscriminantTwelfthRootOfIdealLattice.lean:56-58` | $\mathfrak{c}\subseteq\cO_\Kd$, $\mathfrak{c}\ne(0)$, $\gcd(\mathrm{N}\mathfrak{c},2d)=1$ (`R06`~(b)) |
| `…IsDiscriminantTwelfthRootOfIdealLattice` & `Crv` | `IsDiscriminantTwelfthRootOfIdealLattice.lean:59-61`, `StandardLatticesGL3.lean` | $\delta^{12}=\Delta(\phi_0(\mathfrak{c}))$ with $\mathfrak{c}$ a curve ideal (`R06`~(b), `R07`) |
| `admG1 D` (unused in `lattice_of_curve` & `mean_log_period`) | `StandardLatticesGL3.lean` | Unused hypothesis `_`; omitted from mathematical statements of `R07` and `R16` |
| `ReciprocityTheory.ChartRestriction.G.Out.PolAV` | `NonzeroLocus.lean:59-74` | Principally polarised abelian scheme $(A/S,\mathcal{L})$ of smooth relative dimension $g$ with rigidified, symmetric, relatively ample $\mathcal{L}$ and trivial kernel $A\to A^\vee$ (`R12`) |
| `…Geo.Tor.IsLieBasis` | `IsLieBasis.lean:26-28` | $R$-tangent vector $v:\operatorname{Spec}(R[T]/(T^2))\to A$ generating all $R$-tangent vectors uniquely over $R$ (`R12`) |
| `GlobalTheory.IsPolFibre`, `GlobalTheory.IsVecOver` | `LogHermFormOfUnitDiscriminant.lean:21-27` | Polarised Cartesian group-scheme pullback $(P',\phi',v')$ along $R\to R'$ with pulled-back tangent vector (`R12`~(i)) |
| `…Geo.Tor.HolUnif`, `.IsDiff`, `.IsAH` | `IsLieBasis.lean:69-107` | Holomorphic uniformisation $\mathrm{ex}:\C^g/\Lambda'\xrightarrow{\sim} A'(\C)$ with analytic trivialisations of $\mathcal{L}'$, derivative matching $d(\mathrm{ex})_0$, and Appell--Humbert datum $(H,\chi_{\Lambda'})$ (`R12`~(ii)--(iii)) |
| `…ThetaUnifAV`, `…Out.Laws`, `…Out.Laws2` | `ThetaUnifAV.lean:29-41`, `GlobalSectionsRankAlgClosed.lean:187-212`, `SecBaseChangeAnySt.lean:73-78` | Unfolded in `R12`~(iii) into complex Appell--Humbert uniformisation, endomorphism lifting, base change, and rigidity |
| `GlobalTheory.CommonField.DefinedOver` | `ExistsNumberFieldDefiningCmCurveHoms.lean:67-70` | $\alpha\in N$ realised by $(d\phi_N)_0(v_{1,N})=\alpha\,v_{2,N}$ for a homomorphism $\phi_N:P_{1,N}\to P_{2,N}$ over $N$ (`R13`~(i)) |

---

## DELEGATED TO THE FORMALIZATION

Every inline `(formalized as \LeanRef{...})` pointer in `P5_S1_a.tex` is listed below (11 uses covering 10 distinct routine verifications):

1. `GlobalTheory.QuadraticZeta.discr_eq` (`ExistsIsKroneckerCharOfDiscr.lean:23-41`) — `PROOF-READ` — Routine $2\times 2$ determinant computation of $\operatorname{disc}(1,e_1)=T_0^2-4N_0$ (`P5.S1.R02`).
2. `GlobalTheory.QuadraticZeta.exists_ringHom` (`ExistsIsKroneckerCharOfDiscr.lean:42-61`) — `PROOF-READ` — Routine verification that $1\mapsto 1, e_1\mapsto\beta$ respects multiplication when $\beta^2=T_0\beta-N_0$ (`P5.S1.R02`).
3. `GlobalTheory.LatticeInvariants.area_eq` (`LatticeInvariantsPeriodPairDictionary.lean:61-91`) — `PROOF-READ` — Direct evaluation of the infimum $\inf\{\abs{\im(\overline{w_1}w_2)}>0\}$ over $\Z$-linear combinations of $(\omega_1,\omega_2)$ (`P5.S1.R08`~(i)).
4. `GlobalTheory.LatticeInvariants.discrete_of_eisG_ne_zero` (`LatticeInvariantsPeriodPairDictionary.lean:94-116`) — `PROOF-READ` — Direct topological consequence of convergence of $\sum_{w\ne 0} w^{-2l}$ ($G_{2l}(\Lambda')\ne 0$) forcing finiteness in the open unit disc (`P5.S1.R08`~(i)).
5. `GlobalTheory.LatticeInvariants.discr_of_cyclic` (`LatticeInvariantsPeriodPairDictionary.lean:131-143`) — `PROOF-READ` — Direct algebraic evaluation from $\zeta(4)=\pi^4/90$ and $\zeta(6)=\pi^6/945$ showing $\Delta(\Z w_0)=0$ (`P5.S1.R08`~(i)).
6. `GlobalTheory.exists_scale_of_j_eq` (`LatticeDeterminedByInvariants.lean:55-91`) — `PROOF-READ` — Routine complex scalar extraction in $\C$ solving $A_0=\lambda^2 g_2$ and $B_0=\lambda^3 g_3$ from $j$-equality; cited in both `(ii)` and `(iii)` of `P5.S1.R08`.
7. `GlobalTheory.HasRationalTorsion.exists_splitCurve_sq` (`HasRationalTorsionIffMemRange.lean:327-350`) — `PROOF-READ` — Routine coordinate change using $4$-torsion over $F_0$ into split $2$-torsion form with $P$ and $PQ(P-Q)$ squares in $F_0$ (`P5.S1.R11`, Step~1).
8. `GlobalTheory.HasRationalTorsion.exists_deuringCurve` (`HasRationalTorsionIffMemRange.lean:185-228`) — `PROOF-READ` — Routine coordinate change using $3$-torsion inflection points over $F_0$ into Deuring flex form $(A_0,0,B_0,0,0)$ with $A_0^3-27B_0$ a cube in $F_0$ (`P5.S1.R11`, Step~1).
9. `GlobalTheory.HasRationalTorsion.exists_pow_twelve_eq_Δ` (`HasRationalTorsionIffMemRange.lean:351-370`) — `PROOF-READ` — Direct combination $\delta_0=B_0\delta_3/(2c_2)$ of the cube and fourth-power discriminants from `exists_deuringCurve` and `exists_splitCurve_sq` (`P5.S1.R11`, Step~1).
10. `GlobalTheory.IsIdealClassPoint.exists_lattice_eq` (`LogPiSubMeanLogLatticeNormDisc.lean:10-54`) — `PROOF-READ` — Routine scaling of an ideal representative $\mathfrak{b}_C=\xi_0\mathfrak{a}_C$ to rewrite $\sigma(\mathfrak{b}_C)$ as $\omega_C'(\Z\tau_C+\Z)$ (`P5.S1.R16`, Step~3).

---

## Ledger Entries

None: all real arguments in `P5.S1.R01`–`P5.S1.R16` are either proved in full following the formalization (`Origin F`), cited from Appendix~A (`Origin C`), or given explicit mathematical reductions to Appendix~A (`Origin R`).


---

## REVIEW 2 (PASS 3)

Second independent proof-level audit of all 16 numbered results (`P5.S1.R01`–`P5.S1.R16`) and all 10 unique `\LeanRef` pointers (11 occurrences) in `P5_S1_a.tex`, reading Lean signatures and proof bodies directly via `rhq.py sig`/`src`/`file` and `rhx.py show`/`find`.

### Declarations Read in Review 2

- **`P5.S1.R01`**: `GlobalTheory.IsKroneckerChar` (`PROOF-READ`, body), `GlobalTheory.IsIdealClassPoint` (`PROOF-READ`, body), `GlobalTheory.latticeLogPeriod` (`PROOF-READ`, body), `GlobalTheory.exists_isIdealClassPoint` (`PROOF-READ`), `GlobalTheory.exists_lattice_eq_mul_tau` (`PROOF-READ`).
- **`P5.S1.R02`**: `GlobalTheory.dedekindZeta_eq_mul_LFunction` (`PROOF-READ`), `GlobalTheory.QuadraticZeta.idealCount_eq_sum` (`PROOF-READ`), `GlobalTheory.QuadraticZeta.idealCount_prime_mul` (`PROOF-READ`), `GlobalTheory.QuadraticZeta.roots_cases` (`PROOF-READ`), `GlobalTheory.QuadraticZeta.eq_ker_or` (`PROOF-READ`), `GlobalTheory.QuadraticZeta.eq_span_of_no_root` (`PROOF-READ`), `GlobalTheory.QuadraticZeta.discr_eq` (`PROOF-READ`, `\LeanRef`), `GlobalTheory.QuadraticZeta.exists_ringHom` (`PROOF-READ`, `\LeanRef`), `GlobalTheory.IsKroneckerChar.apply_two` (`PROOF-READ`).
- **`P5.S1.R03`**: `GlobalTheory.dedekindZeta_eq_sum_realEisenstein` (`PROOF-READ`), `GlobalTheory.QuadraticZeta.hasSum_ideal_of_image` (`PROOF-READ`), `GlobalTheory.QuadraticZeta.absNorm_eq_of_image` (`PROOF-READ`).
- **`P5.S1.R04`**: `GlobalTheory.tendsto_realEisenstein_sub_pole` (`PROOF-READ`), `GlobalTheory.KroneckerLimit.rowSum_bound` (`PROOF-READ`), `GlobalTheory.KroneckerLimit.rowSum_one` (`PROOF-READ`), `GlobalTheory.WpFam.hasSum_lambert` (`PROOF-READ`), `GlobalTheory.KroneckerLimit.tendsto_zeta_two_mul_sub_one` (`PROOF-READ`), `GlobalTheory.KroneckerLimit.tendsto_integral_part` (`PROOF-READ`), `GlobalTheory.KroneckerLimit.tendsto_zero_row` (`PROOF-READ`), `GlobalTheory.KroneckerLimit.tendsto_tsum_rowError` (`PROOF-READ`), `GlobalTheory.KroneckerLimit.tsum_rowError_one` (`PROOF-READ`), `GlobalTheory.KroneckerLimit.hasSum_rows` (`PROOF-READ`).
- **`P5.S1.R05`**: `GlobalTheory.LFunction_one_and_mean_log_eta` (`PROOF-READ`), `GlobalTheory.chowla_selberg_eta` (`PROOF-READ`), `GlobalTheory.chowla_selberg_lattice` (`PROOF-READ`), `GlobalTheory.chowla_selberg_discriminant` (`PROOF-READ`), `GlobalTheory.QuadraticZeta.compare_expansions` (`PROOF-READ`), `GlobalTheory.latticeLogPeriod_eq` (`PROOF-READ`).
- **`P5.S1.R06`**: `Formalism.MainNotions.TaylorLogMetric.{eisG, g2, g3, discr, area, lamOf, IsCurveIdeal, IsDiscriminantTwelfthRootOfIdealLattice}` (`PROOF-READ`, bodies).
- **`P5.S1.R07`**: `GlobalTheory.CurveLattice.lattice_of_curve` (`PROOF-READ`).
- **`P5.S1.R08`**: `GlobalTheory.T.latticeInvariants_periodPair_dictionary` (`STATEMENT-READ` / wrapper), `GlobalTheory.LatticeInvariants.invariants_dictionary` (`PROOF-READ`), `GlobalTheory.LatticeInvariants.area_eq` (`PROOF-READ`, `\LeanRef`), `GlobalTheory.LatticeInvariants.discrete_of_eisG_ne_zero` (`PROOF-READ`, `\LeanRef`), `GlobalTheory.LatticeInvariants.discr_of_cyclic` (`PROOF-READ`, `\LeanRef`), `GlobalTheory.LatticeInvariants.exists_periodPair_of_discr_ne_zero` (`PROOF-READ`), `GlobalTheory.LatticeInvariants.exists_periodPair_of_invariants` (`PROOF-READ`), `GlobalTheory.LatticeInvariants.wpF_eq` (`PROOF-READ`), `GlobalTheory.LatticeInvariants.wpD_eq` (`PROOF-READ`), `Formalism.MainNotions.StandardLatticesGL3.{wpF, wpD}` (`PROOF-READ`, bodies), `GlobalTheory.exists_E₄_cube_div_discriminant_eq` (`PROOF-READ`), `GlobalTheory.lattice_le_of_g₂_eq_of_g₃_eq` (`PROOF-READ`), `GlobalTheory.lattice_eq_of_g₂_eq_of_g₃_eq` (`PROOF-READ`), `GlobalTheory.exists_weierstrassP_eq_and_derivWeierstrassP_eq` (`PROOF-READ`), `GlobalTheory.exists_scale_of_j_eq` (`PROOF-READ`, `\LeanRef`), `GlobalTheory.exists_isHomothetic_of_j_eq` (`PROOF-READ`), `GlobalTheory.lattice_determined_by_invariants` (`PROOF-READ`), `GlobalTheory.IsHomothetic.latticeNormDisc_eq` (`PROOF-READ`), `Formalism.MainNotions.TaylorLogMetric.lamConj` (`PROOF-READ`, body), `GlobalTheory.Glob.area_lamConj_pos` (`PROOF-READ`).
- **`P5.S1.R09`**: `GlobalTheory.lattice_cm_eq_ideal_and_covolume` (`PROOF-READ`), `GlobalTheory.CMLattice.{exists_im_ne_zero, exists_ideal, im_mul_conj_eq_det, covol_eq, mem_iff}` (`PROOF-READ`), `GlobalTheory.exists_isHomothetic_of_mk0_eq` (`PROOF-READ`), `GlobalTheory.embedding_eq_or_eq_conjugate` (`PROOF-READ`).
- **`P5.S1.R10`**: `GlobalTheory.CMCurves.finite_latticeJ` (`PROOF-READ`), `GlobalTheory.CMCurves.isIntegral_latticeJ` (`PROOF-READ`), `GlobalTheory.isIntegral_modularJ_of_ringOfIntegers` (`PROOF-READ`), `GlobalTheory.isIntegral_modularJ_of_mul_mem` (`PROOF-READ`), `GlobalTheory.isIntegral_modularJ_of_quadratic` (`PROOF-READ`).
- **`P5.S1.R11`**: `GlobalTheory.CMData.exists_field` (`PROOF-READ`), `GlobalTheory.exists_field_cm_curves_unit_discriminant` (`PROOF-READ`), `GlobalTheory.CMCurves.exists_integral_curve` (`PROOF-READ`), `GlobalTheory.exists_finite_model_ringOfIntegers` (`PROOF-READ`), `GlobalTheory.exists_model_ringOfIntegers` (`PROOF-READ`), `GlobalTheory.exists_integral_model` (`PROOF-READ`), `GlobalTheory.exists_integral_model_of_forms` (`PROOF-READ`), `GlobalTheory.CMData.exists_mul_of_invariants` (`PROOF-READ`), `GlobalTheory.HasRationalTorsion.exists_splitCurve` (`PROOF-READ`), `GlobalTheory.HasRationalTorsion.isSquare_neg` (`PROOF-READ`), `GlobalTheory.HasRationalTorsion.exists_splitCurve_sq` (`PROOF-READ`, `\LeanRef`), `GlobalTheory.exists_flex_slope` (`PROOF-READ`), `GlobalTheory.HasRationalTorsion.exists_deuringCurve` (`PROOF-READ`, `\LeanRef`), `GlobalTheory.HasRationalTorsion.exists_pow_twelve_eq_Δ` (`PROOF-READ`, `\LeanRef`).
- **`P5.S1.R12`**: `GlobalTheory.T.exists_ellipticCurve_polarised_lattice_family` (`STATEMENT-READ` / wrapper), `GlobalTheory.exists_polAV_latticeFamily` (`PROOF-READ`), `GlobalTheory.T.exists_polarisedAbelianScheme_lieBasis_invariants` (`STATEMENT-READ`), `GlobalTheory.T.thetaUniformisation_complexAbelianVariety` (`STATEMENT-READ`), `GlobalTheory.thetaUnifAV_all` (`PROOF-READ`, wrapper), `GlobalTheory.T.abelianScheme_laws_unconditional` (`STATEMENT-READ`), `GlobalTheory.abelianSchemeLaws_all` (`PROOF-READ`, wrapper), `ReciprocityTheory.ChartRestriction.G.Out.{PolAV, Laws, Laws2}` (`PROOF-READ`, bodies), `ReciprocityTheory.ChartRestriction.G.Geo.Tor.{IsLieBasis, HolUnif, HolUnif.IsDiff, HolUnif.IsAH, ThetaUnifAV}` (`PROOF-READ`, bodies), `GlobalTheory.{IsPolFibre, IsVecOver}` (`PROOF-READ`, bodies).
- **`P5.S1.R13`**: `GlobalTheory.CommonField.exists_field` (`PROOF-READ`), `GlobalTheory.CommonField.DefinedOver` (`PROOF-READ`, body), `GlobalTheory.hom_deriv_descends_to_numberField` (`PROOF-READ`), `GlobalTheory.HomDerivDescent.exists_descent` (`PROOF-READ`), `GlobalTheory.hom_descends_to_numberField` (`PROOF-READ`), `GlobalTheory.specialisation_numberField_and_countable_values` (`PROOF-READ`), `GlobalTheory.exists_specialisation_finite` (`PROOF-READ`), `GlobalTheory.EllipticHom.multiplier_iff_exists_hom` (`PROOF-READ`), `GlobalTheory.PeriodMean.integral_and_conj` (`PROOF-READ`), `GlobalTheory.T.isIntegral_derivative_curve_hom_good_reduction` (`STATEMENT-READ` / wrapper), `GlobalTheory.isIntegral_of_hom_derivative` (`PROOF-READ`), `GlobalTheory.T.semiAbelian_hom_extension_dvr` (`STATEMENT-READ`).
- **`P5.S1.R14`**: `GlobalTheory.sum_log_norm_embedding_eq_finrank_mul_log_absNorm` (`PROOF-READ`), `GlobalTheory.abs_norm_eq_absNorm_pow_of_integral` (`PROOF-READ`), `GlobalTheory.exists_span_singleton_eq_map_of_integral` (`PROOF-READ`), `GlobalTheory.PeriodMean.sum_log_norm_unit` (`PROOF-READ`).
- **`P5.S1.R15`**: `GlobalTheory.mean_log_covolume_eq_mean_classGroup` (`PROOF-READ`), `GlobalTheory.latticeNormDisc_conjPeriods` (`PROOF-READ`).
- **`P5.S1.R16`**: `GlobalTheory.PeriodMean.mean_log_area` (`PROOF-READ`), `GlobalTheory.PeriodMean.mean_log_period` (`PROOF-READ`), `GlobalTheory.PeriodMean.exists_family` (`PROOF-READ`), `GlobalTheory.log_pi_sub_mean_log_latticeNormDisc` (`PROOF-READ`), `GlobalTheory.IsIdealClassPoint.exists_lattice_eq` (`PROOF-READ`, `\LeanRef`), `GlobalTheory.isKroneckerChar_quadraticChar` (`PROOF-READ`), `ReciprocityTheory.ChartRestriction.G.FreeQuotientRank.sum_embeddings_restrict` (`PROOF-READ`).

### Repairs Applied in `P5_S1_a.tex`

1. **`P5.S1.R16` (blocker + minors)**: Fixed the double sign error in Step 3 (`\frac{1}{6}\log(\operatorname{area}(\Lambda_C)^6\abs{\Delta(\Lambda_C)})-\log\pi = \log(4\pi\im(\tau_C)\abs{\eta(\tau_C)}^4)`, replacing the negated display `\log\pi - \frac{1}{6h}\sum_C\log(\dots)`); added the identification $\Kd\cong\sigma(\Kd)\subseteq\Bbbk\subseteq N$ before (1)–(4), non-vanishing checks $\Delta(\Lambda^\rho)=1$ and $\Delta(L_{0,s})=s(\Delta_I)\ne 0$ in Step 2, and invertibility of $\mathfrak{c}$ in Step 4.
2. **`P5.S1.R02` (major)**: Replaced the ill-typed product $(e_1-\varphi(e_1))(e_1-\varphi'(e_1))$ with integer lifts $c_0,c_0'\in\Z$, proved $\ker\varphi\subseteq\mathfrak{P}$ implies equality by maximality, proved $\mathfrak{P}=p\cO_\Kd$ in the inert branch $\kappa_p=-1$ (matching `eq_span_of_no_root`), and justified distinctness of $\ker\varphi_\beta,\ker\varphi_{\beta'}$ for $\kappa_p=1$.
3. **`P5.S1.R03` (major)**: Fixed the sign error $\im(\sigma(v_1)\overline{\sigma(v_0)})=\abs{\omega}^2\im\tau$ (actually $-\abs{\omega}^2\im\tau$) by taking absolute values, justified the fractional-ideal change-of-basis determinant ($\mathfrak{a}=m_0^{-1}I_0$) and the converse ideal bijection, and justified absolute convergence of $E(\tau_C,s)$ for $s>1$.
4. **`P5.S1.R05` (major + minor)**: Removed the spurious $(2\pi)^{12}$ factor in $g_2(L_C)^3-27g_3(L_C)^2=\omega_C^{-12}\Delta_{\mathrm{mod}}(\tau_C)=(2\pi/\omega_C)^{12}\eta(\tau_C)^{24}$, replaced bare reserved `o(s-1)` with the explicit difference-quotient decomposition (matching `compare_expansions`), and specified `\cref{res:A.8.1}~(ii)`.
5. **`P5.S1.R07` (major + minor)**: Removed the spurious $(2\pi)^{12}$ factor in both $\Delta(\phi_0(\mathfrak{c}))=\omega^{-12}\Delta_{\mathrm{mod}}(\tau)$ and $\Delta(\Lambda)=(\delta\omega)^{-12}\Delta_{\mathrm{mod}}(\tau)$, and noted $d\equiv 7\pmod{16}$ prime implies $d\equiv 3\pmod 4$ squarefree so $\operatorname{disc}\Kd=-d$.
6. **`P5.S1.R08` (statement + major)**: Added the Weierstrass series $\wp_L,\wp'_L$ clause to `(i)` matching `latticeInvariants_periodPair_dictionary`; removed the spurious $(2\pi)^{12}$ factor in `(i)` and introduced $\Delta_0(\tau)=\eta(\tau)^{24}=(2\pi)^{-12}\Delta_{\mathrm{mod}}(\tau)$ in `(ii)` so $j_{\mathrm{mod}}(\tau)=E_4(\tau)^3/\Delta_0(\tau)=j(\Z\tau+\Z)$; supplied the surjectivity/sign-matching/connectedness details in `(i)` (citing `\cref{res:A.8.9}`) and the maximum-modulus proof of $j$-surjectivity in `(ii)`.
7. **`P5.S1.R11` (major `\LeanRef` repair + minor)**: Wrote out explicitly in Step 1 both the $4$-torsion point construction $R_0=(\alpha\beta,\alpha\beta(\alpha+\beta))$ yielding $c_1^2=P$, $c_2^2=PQ(P-Q)$ and the $3$-division cubic root trick $\delta_3=A_0+3B_0/z_0$ yielding $\delta_3^3=A_0^3-27B_0$, so `\LeanRef{GlobalTheory.HasRationalTorsion.exists_splitCurve_sq}` and `\LeanRef{GlobalTheory.HasRationalTorsion.exists_deuringCurve}` cover only routine coordinate-change algebra; noted $c_2\ne 0$ and preservation of $12$-torsion rationality under scaling by $(\delta_0,0,0,0)$.
8. **`P5.S1.R12` (statement + major + minor)**: Fixed `\operatorname{Spec}(\rho'[T])` to `\operatorname{Spec}(\rho'[T]/(T^2))` in `(i)` and `\im H:\Lambda'\times\Lambda'\xrightarrow{\sim}\Z` to `\im H:\Lambda'\times\Lambda'\to\Z` inducing $\Lambda'\xrightarrow{\sim}\Hom_\Z(\Lambda',\Z)$ in `(iii)`; corrected wrong Appendix A citation `\cref{res:A.8.8}~(a)` to `\cref{res:A.8.8}~(iii)` and `\cref{res:A.9.7}~(d)` (and cited Mumford \S4, Cor.~1 / Faltings--Chai Ch.~I, \S1 for rigidity); inverted $\Phi_s^{-1}\circ\mathrm{ex}$ to $\mathrm{ex}^{-1}\circ\Phi_s$ in `(ii)`; added local expansions $Z_0=X_0^3+O(X_0^4)$ and $X/Z=z^{-2}+O(1),Y/Z=-z^{-3}+O(z^{-2})$.
9. **`P5.S1.R13` (major + minor)**: Replaced the defective $\Bbbk$-specialisation in `(i)` with the two-step countability-implies-algebraicity + $\Bbbk(\beta)$-specialisation proof matching `SpecialisationNumberFieldAndCountableValues.lean`, and tightened the complex uniformisation lifting in `(ii)` via $F(w'_1)=s(\alpha)w'_2$.
10. **`P5.S1.R01`, `R04`, `R09`, `R10` (minors)**: Added non-reality and `\cref{res:P5.S1.R08}~(i)` citations in `res:P5.S1.R01.rem`; specified `\cref{res:A.8.1}~(i)` in `R04`; explicitly concluded $L'=\beta\sigma(\mathfrak{b}^{-1})L$ and justified the fractional-ideal determinant in `R09(ii)`; specified `\cref{res:A.4.5}~(b),~(d)` and fixed matrix-stabiliser phrasing in `R10` / `res:P5.S1.R10.rem`.

### Build Verification (Rev 2)

- Command: `python -X utf8 "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P5_S1_a.tex" --name P5_S1_a_rev2`
- Result: `OK  P5_S1_a_rev2  pages=26` (`E:/Riemann Hypothesis/paper/tex/build/P5_S1_a_rev2/main.pdf`)
- Undefined control sequences: **0**; Multiply defined labels: **0**; `"Missing character"` lines: **0**; Overfull `\hbox` > 10pt: **0** (max 10pt); Non-ASCII characters in `P5_S1_a.tex`: **0**; Missing `\cref`s against `label_index.tsv` + local labels: **0**.


---

## REVIEW 2 REFEREE

Independent blind-unfolding referee audit of the 4 statements changed in `review2` (`res:P5.S1.R01.rem`, `res:P5.S1.R08`, `res:P5.S1.R10.rem`, `res:P5.S1.R12`). Blind Lean unfolding notes were written strictly prior to reading `P5_S1_a.tex`, `P5_S1_a.review2.md`, or this file at `E:/Riemann Hypothesis/paper/tex/build/scratch_ref_rev2_P5_S1_a/blind_lean_notes.md`.

### Pre-Repair Verdicts & Declarations Audited

- **`res:P5.S1.R01.rem`** — **`EXACT`** (0 defects). Verified against `GlobalTheory.exists_lattice_eq_mul_tau` (`ExistsVariableChangeEqLatticeCurve.lean:37-63`), `GlobalTheory.exists_isIdealClassPoint` (`DedekindZetaEqSumRealEisenstein.lean:77-82`), and `GlobalTheory.exists_classRep_periodPair` (`70-76`).
- **`res:P5.S1.R08`** — **`DEVIATION`** (1 major statement deviation; repaired). Blindly unfolded `GlobalTheory.T.latticeInvariants_periodPair_dictionary` (`LatticeInvariantsPeriodPairDictionaryStatement.lean:8-10`), `GlobalTheory.LatticeInvariants.invariants_dictionary` (`LatticeInvariantsPeriodPairDictionary.lean:191-204`), `Formalism.MainNotions.TaylorLogMetric.{eisG,g2,g3,discr,area,liftM,lamConj,DataIn,lamOf,IsCurveIdeal,IsDiscriminantTwelfthRootOfIdealLattice,tor0}` (`IsDiscriminantTwelfthRootOfIdealLattice.lean:41-138`), `Formalism.MainNotions.StandardLatticesGL3.{Crv,wpF,wpD}` (`StandardLatticesGL3.lean:28-34`), `GlobalTheory.{IsHomothetic,latticeArea}` (`HasSumLocallyUniformlyWeierstrassZetaExcept.lean:293-294,478-479`), `GlobalTheory.exists_isHomothetic_of_j_eq` (`LatticeDeterminedByInvariants.lean:92-107`), `GlobalTheory.{latticeNormDisc,IsHomothetic.latticeNormDisc_eq}` (`MeanLogCovolumeEqMeanClassGroup.lean:14-15,30-38`), and `GlobalTheory.Glob.area_lamConj_pos` (`ExistsPowPrincipalFractionalIdeal.lean:89-95`). Parts `(i)`–`(iv)` matched Lean verbatim, but the concluding sentence restricted `M` to "any number field $M\subset\C$", whereas `lamConj` and `area_lamConj_pos` take an arbitrary subfield `M : IntermediateField ℚ ℂ` and downstream consumers (`P6_S2.tex:249,408`, `P13_S2_a.tex:591`) apply `res:P5.S1.R08` to general subfields $M\subseteq\C$, $\C$, and $\Qbar\cdot M'$. Repaired in `P5_S1_a.tex` to "any subfield $M\subseteq\C$", and clarified uniqueness among all additive subgroups in the closing proof sentence.
- **`res:P5.S1.R10.rem`** — **`EXACT`** (0 defects). Verified against `GlobalTheory.CMCurves.finite_latticeJ` (`ExistsFieldCmCurvesUnitDiscriminant.lean:151-168`), `GlobalTheory.isIntegral_modularJ_of_ringOfIntegers` (`ModularJExpansionAndPolynomialAndIsIntegral.lean:297-313`), `GlobalTheory.isIntegral_modularJ_of_quadratic` (`249-282`), and `GlobalTheory.isIntegral_modularJ_of_fixed` (`195-248`).
- **`res:P5.S1.R12`** — **`DEVIATION`** (statement precision deviation in `(iii)` + 2 major proof defects + minor proof clarifications; repaired). Blindly unfolded `GlobalTheory.T.exists_ellipticCurve_polarised_lattice_family` (`ExistsEllipticCurvePolarisedLatticeFamilyStatement.lean:10-12`), `GlobalTheory.exists_polAV_latticeFamily` (`ExistsEllipticCurvePolarisedLatticeFamily.lean:14-34`), `GlobalTheory.T.thetaUniformisation_complexAbelianVariety` (`ThetaUniformisationComplexAbelianVarietyStatement.lean:11-13`), `GlobalTheory.T.abelianScheme_laws_unconditional` (`AbelianSchemeLawsUnconditionalStatement.lean:8-10`), `ReciprocityTheory.ChartRestriction.G.Out.{PolAV,Rigidified,Sym,RelAmple,KTriv,PolBaseChangeSt,RigiditySt,Laws,Laws2}` (`NonzeroLocus.lean:19-74`, `GlobalSectionsRankAlgClosed.lean:99-102,160-212`, `SecBaseChangeAnySt.lean:73-78`), `ReciprocityTheory.ChartRestriction.G.Semi.{IsAbelianScheme,LB,LB.IsLB,LB.Gen,LB.Sec,LB.Iso,LB.pull,eSec}` (`IsAbelianScheme.lean:13-18`, `CubeSymmetricSwapFirst.lean:17-143`), `ReciprocityTheory.ChartRestriction.G.Geo.Tor.{epsR,IsTangent,IsLieComb,IsLieBasis,HolUnif,HolUnif.IsDiff,HolUnif.IsAH,IsGrpPullback,LBIso,ThetaUnifAV}` (`IsLieBasis.lean:15-108`, `IsGrpPullback.lean:25-42`, `ThetaUnifAV.lean:10-41`), `GlobalTheory.{IsPolFibre,IsVecOver}` (`LogHermFormOfUnitDiscriminant.lean:21-27`), and `ReciprocityTheory.ChartRestriction.G.Chart.dualMapR` (`EigLatBasis.lean:26-32`). Repaired:
  1. Statement `(iii)`: replaced misleading "determines" (since $\mathrm{ex}$ is only determined up to $\GL_g(\C)$) with existence of $\mathrm{ex}$ with analytic trivialisations compatible with the rigidification (`u.IsRig rig`), dropped unnecessary $g\ge 1$, and included the theta-section bijection for $(\mathcal{L}')^{\otimes N}$ matching `ThetaUnifAV`.
  2. Proof Appendix A citations (`major`): replaced inaccurate citations `\cref{res:A.8.8}~(iii), \cref{res:A.9.7}~(d)` (which assume rather than construct $\C^g/\Lambda\xrightarrow{\sim}A(\C)$) and `\cref{res:A.9.7}~(a)` (which omits rigidity) with the exact Appendix A targets `\cref{res:A.9.28}~(c)` (complex Appell--Humbert uniformisation `ThetaUnifAV`) and `\cref{res:A.9.26}~(b)` (rigidity, alongside Mumford--Fogarty--Kirwan *GIT* Ch.~6, \S1 and Faltings--Chai Ch.~I, \S1 for arbitrary bases).
  3. Proof $\omega_W$ calculation (`major`): replaced the invalid division by $2$ in $(Z_0\,dX_0-X_0\,dZ_0)/(Z_0(2+a_1X_0+a_3Z_0))=(-1+O(X_0))\,dX_0$ (which fails in characteristic~$2$ over a general commutative ring~$R$) with the characteristic-free identity $\omega_W=-dX_0/(\partial F_0/\partial Z_0)$ where $(\partial F_0/\partial Z_0)|_{0_E}=1$.
  4. Proof minor clarifications: explicitly justified global rigidification of $\mathcal{L}=\cO_A(0_E)$ via $0_E^*\mathcal{L}\cong\Lie(A/S)$, Cartesian isomorphism $(A',v')\cong(A_{S'},v_{S'})$ in `(i)` and `(ii)`, and why $d(\mathrm{ex})_0(w')=v_s\ne 0$ forces $d(\mathrm{ex})_0$ to be an isomorphism in `(ii)`.

### Build Verification (`P5_S1_a_rev2ref`)

- Command: `python -X utf8 "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P5_S1_a.tex" --name P5_S1_a_rev2ref`
- Result: `OK  P5_S1_a_rev2ref  pages=26` (`E:/Riemann Hypothesis/paper/tex/build/P5_S1_a_rev2ref/main.pdf`)
- Undefined control sequences: **0**; Multiply defined labels: **0**; `"Missing character"` lines: **0**; Overfull `\hbox` > 10pt: **0** (max 10pt); Non-ASCII characters in `P5_S1_a.tex`: **0**; Unresolved external refs against `label_index.tsv`: **0**.
