# Statement audit, batch FA6_06

Scope: the 49 labels listed in the batch scope across `sections/P6_S8_b.tex` (21), `sections/P6_S8_c.tex` (20), and `sections/P6_S8_d.tex` (8). Every printed statement was compared against the Lean statement of the first root named on its `\Lean` line (`rhq.py sig/src/file`) and unfolded through all underlying definitions, structures, and predicates in `lean-archive/lean/src`. Nothing outside the 49 listed results was modified.

Files changed:
- `sections/P6_S8_b.tex` (LF preserved): `res:P6.S8.R02.L1`, `res:P6.S8.R02.L7`.
- `sections/P6_S8_c.tex` (CRLF preserved): `res:P6.S8.R03.L1`, `res:P6.S8.R03.L2`, `res:P6.S8.R03`, `res:P6.S8.R05.L1`, `res:P6.S8.R05.L2` (plus `Ledger` remark after proof), `res:P6.S8.R05.L3`.
- `sections/P6_S8_d.tex` (CRLF preserved): `res:P6.S8.R06`, `res:P6.S8.R08`, `res:P6.S8.R09.L2`.

Recompilation (`build_section.py`):
- `P6_S8_b_audit`: OK, 30 pages, 0 undefined control sequences, 0 multiply defined labels (8 undefined cross-section references).
- `P6_S8_c_audit`: OK, 30 pages, 0 undefined control sequences, 0 multiply defined labels (30 undefined cross-section references).
- `P6_S8_d_audit`: OK, 20 pages, 0 undefined control sequences, 0 multiply defined labels (89 undefined cross-section references).

Counts: **49** audited; **38** `EXACT`; **8** `DEVIATION`; **3** `WRONG`; **0** `NOT CHECKED`; **11** statements corrected; **1** needing proof repair (`res:P6.S8.R05.L2`).

---

## Table

| id | first Lean root | verdict | what differed | what you changed |
|---|---|---|---|---|
| `res:P6.S8.R02.L1` | `Formalism.REAL.UJ` | DEVIATION | Clause (d) defined $\deg$ as total degree without Mathlib's total convention $\deg 0=0$ (`MvPolynomial.totalDegree 0 = 0`, fault (a)), and clause (e) left the index domain $\mathsf d\in\N$ of $\mathscr S_{\mathsf d}$ (`ShapeM ε d`) implicit. | Added `(with $\deg 0=0$)` in (d) and `for $\mathsf d\in\N$,` in (e). |
| `res:P6.S8.R02.L2` | `GlobalTheory.PsCo.Pc3.stR` | EXACT | Correctly proved stronger form: adds $\varrho(\kappa g\kappa')=\varrho(g)$ on $M_{\mathsf n}(\C)$, $\sum\abs{g_{\alpha\beta}}^2=\mathsf n+4\varrho(g)$, $\varrho(g^{-1})=\varrho(g)$, $\mathcal J(B)>0$ with $\mathcal J(-B)=\mathcal J(B)$, and $G_{\gamma_\theta}=\{\gamma_{\theta'}\}$ when the $e^{i\theta_\alpha}$ are distinct (restricting $\mathsf n$ via `R02.L1` to $\mathsf n\ge1$). | -- |
| `res:P6.S8.R02.L3` | `GlobalTheory.PsCo.NonEll.stNonEll` | EXACT | Correctly proved stronger form: adds $g\mapsto\Phi(g^{-1}\gamma g)\in C_c(G_\varsigma)$ in (c), matching `stNonEll`, `stConjLow`, and `StOrbDiag`. | -- |
| `res:P6.S8.R02.L4` | `GlobalTheory.PsCo.Pcd.stFamBlow` | EXACT | Correctly proved stronger form: adds $c_\vartheta>0$ and compact support of the rescaled integrand for large $s$, matching `stFamBlow` and `StBlow`. | -- |
| `res:P6.S8.R02.L5` | `GlobalTheory.PsCo.Pcd.stLim` | EXACT | Correctly proved stronger form: gives the explicit constant $c=\mathcal J(0)\int\vartheta^{(\mathsf N)}(\abs B^2)\,\mathrm dB>0$ of `stLim_of` and compact support in (2). | -- |
| `res:P6.S8.R02.L6` | `GlobalTheory.PsCo.Pc1.A.stAlg` | EXACT | Same as `StAlg`. | -- |
| `res:P6.S8.R02.L7` | `GlobalTheory.PsCo.Pc1.stProfile_holds` | DEVIATION | Relied on Mathlib's total $\deg 0=0$ (`MvPolynomial.totalDegree 0 = 0`, fault (a)) at $P=0$ in (b) and when all $P_l=0$ in (c) ($\mathsf d=\max_l\deg P_l\in\N$), and left $\mathsf d\in\N$ unquantified in (b) (`StShape`: `∀ (d : ℕ) ...`). | Quantified `For $\mathsf d\in\N$,` at the start of (b) (together with `(with $\deg 0=0$)` added in `res:P6.S8.R02.L1`(d)). |
| `res:P6.S8.R02.L8` | `GlobalTheory.PsCo.Pc3.stTr` | EXACT | Correctly proved stronger form: combines `StTr`, `UFin`, `RangeShape`, `RangeK`, and `TraceSum` for any orthonormal basis of $L$. | -- |
| `res:P6.S8.R02.L9` | `GlobalTheory.PsCo.Pc1.orbInt_adSpan_eq_zero` | EXACT | Same as `StOrbAd` (a) and `StTrAd` (b). | -- |
| `res:P6.S8.R02.L10` | `GlobalTheory.PsCo.PcEF.stKData_of` | EXACT | Same as the polynomial/character clauses `GaInt`, `BlockForm`, `OmDet`, `ClassFn`, `PhysTor`, `TorusId` inside `stKData_of`. | -- |
| `res:P6.S8.R02.L12` | `ReciprocityTheory.ChartRestriction.DS.IsGlRep` | EXACT | Same as all 31 unfolded representation, Casimir, and Dirac-operator definitions on its `\Lean` line. | -- |
| `res:P6.S8.R02.L13` | `ReciprocityTheory.ChartRestriction.DS.two_D_sq` | EXACT | Same as `casimir_comm`, `casimirK_khwVec`, `exists_khw`, `kLowSpan_kIrrHW`, `isInfUnitary_of_isDerivedOn`, `casimirActsByScalar_indefUnitary`, `dOp_comm_diagE`, `dOp'_comm_diagE`, `two_D_sq`, `two_D_sq_khw`. | -- |
| `res:P6.S8.R02.L14` | `ReciprocityTheory.ChartRestriction.DS.khw_extract` | EXACT | Correctly proved stronger form: proves (b) for every minimizing subset $S$ (not only existential) and assumes $\nu_\alpha\ge\nu_\beta$ directly in (c) instead of `BlockAnti`. | -- |
| `res:P6.S8.R02.L15` | `ReciprocityTheory.ChartRestriction.DS.TRGap.dirac_sharp` | EXACT | Same as `dirac_block` (a) and `dirac_sharp` (b) under `Gap3`. | -- |
| `res:P6.S8.R02.L16` | `ReciprocityTheory.ChartRestriction.DS.khw_lowK_mem` | EXACT | Same as `khw_layer_succ_bound` (a) and `khw_lowK_mem` (b) under `StdGap`. | -- |
| `res:P6.S8.R02.L17` | `ReciprocityTheory.ChartRestriction.DS.casOnSmooth_of_isDS` | EXACT | Same as `casOnSmooth_of_isDS` (`CasOnSmooth` under `StdGap`). | -- |
| `res:P6.S8.R02.L18` | `GlobalTheory.PsCo.PcEF.eq_discreteSeries_of_lowestKType_casimir` | EXACT | Same as `eq_discreteSeries_of_lowestKType_casimir` (`DatumEquiv`). | -- |
| `res:P6.S8.R02.L11` | `GlobalTheory.T.maximalCompact_pseudoCoefficientData` | EXACT | Same as the trace clauses of `StKData` (`supTrace`, `exists_type`, `equiv_of_index`) combined with `R02.L10`. | -- |
| `res:P6.S8.R02.L11a` | `ReciprocityTheory.ChartRestriction.DS.TRGap.supTrace` | EXACT | Remark accurately recording the dependency count (751), entry points (1)--(11), and gap thresholds of `supTrace` and `maximalCompact_pseudoCoefficientData`. | -- |
| `res:P6.S8.R02` | `GlobalTheory.PsCo.Pc.localPC_holds` | EXACT | Same as `LocalPC` (`IsPC'` under `GapG`). | -- |
| `res:P6.S8.R02.R1` | *(remark)* | EXACT | Remark accurately comparing `res:P6.S8.R02` with `res:A.6.5`(a) and summarizing the explicit formula. | -- |
| `res:P6.S8.R03.D` | `GlobalTheory.IndefiniteRowSideFullHecke.PlusPolynomialRoots.sharp` | EXACT | Same as `sharp`, `PPol`, `Fld`, `alpha`, `star'`, `Tor`, `trBase`, `hx`, `plusUnits`, `norms`, `Cls`, `IsIsom`, `XSet`, `mulMat`, `torUnit`, `torEmb`, `gam`, `centMeas`, `orbInt`, `HasOrbInt`, `IsQuotMeasure`, `quotMeas` (for $\mathsf n\ge1$; $\mathcal P_0=\emptyset$ in Lean, and Lean's zero conventions are stated explicitly). | -- |
| `res:P6.S8.R03.L1` | `GlobalTheory.T.unitaryTorus_equiv_centralizer_with_measure` | WRONG | Part (a) wrote `Every $z\in\mathsf k\otimes_{\Ep}L_P$ is $\sum_ic_i(1\otimes\alpha)^i$ with $c_i\in\mathsf k_E$, and then $\iota_\varphi(z)=\sum_ic_i\gamma_\varphi^i$`, applying $\iota_\varphi$ (`torEmb`) outside its domain $\mathbf T_P(\mathsf k)$ (`res:P6.S8.R03.D`(e)). | Restricted the equality for $\iota_\varphi(z)$ to `for $z\in\mathbf T_P(\mathsf k)$ one has $\iota_\varphi(z)=\sum_ic_i\gamma_\varphi^i$`. |
| `res:P6.S8.R03.L2` | `GlobalTheory.T.finite_unitaryTorusNormClasses_at_all_places` | WRONG | Final sentence wrote `In particular $\mathrm{SO}(P;\phi)$ is a finite sum of convergent integrals` before $\mathrm{SO}(P;\phi)$ is defined (`res:P6.S8.R03.D2` follows `res:P6.S8.R03.L2` and cites it), and left $J$ unbound. | Added `For $J$ as in \cref{res:P6.S8.R03.D},` and replaced the premature `SO` sentence by `In particular $X_P(\mathsf k)$ is finite.` (matching `PhiOK.1`). |
| `res:P6.S8.R03.D2` | `GlobalTheory.IndefiniteRowSideFullHecke.PlusPolynomialRoots.orbCls` | EXACT | Same as `orbCls`, `Phi`, `PhiOK`. | -- |
| `res:P6.S8.R03` | `GlobalTheory.PsCo.Pc.realStableX` | WRONG | Fault (a): defined $\Theta_\rho(\theta)$ `For $\theta\in\R^{\mathsf n}$` without $\theta_l-\theta_{l'}\notin2\pi\Z$ ($l\ne l'$), dividing by zero whenever $\theta_l-\theta_{l'}\in2\pi\Z$ for odd $\mathsf n\ge3$ (`dsChar` uses Lean's `x / 0 = 0`). (Weakening `IsTestArchGX` to `(i)` is a correctly proved stronger form, noted in `R03.rem`.) | Restricted the definition of $\Theta_\rho(\theta)$ to `For $\theta\in\R^{\mathsf n}$ with $\theta_l-\theta_{l'}\notin2\pi\Z$ ($l\ne l'$)`. |
| `res:P6.S8.R03.rem` | *(remark)* | EXACT | Accurately records the relationship between `RealStableX`, `IsTestArchGX`, `res:P6.S8.R02`, and `StrictAnti (lam ρ)`. | -- |
| `res:P6.S8.R04.D` | `GlobalTheory.Orb.TypeData` | EXACT | Same as `SplitAt`, `TypeData`, `typeIdem`, `NoFixed`, `unipBlock`, `UnitaryAuxiliaryPlaceData`, `IsTestFin`, `strictTorus`. | -- |
| `res:P6.S8.R04.L1` | `GlobalTheory.TrFinite.finite_charpoly_and_ratPts` | EXACT | Same as `finite_charpoly_and_ratPts`. | -- |
| `res:P6.S8.R04.L2` | `GlobalTheory.T.exists_torusClass_of_irreducible_charpoly_unitary` | EXACT | Correctly proved stronger form: adds uniqueness of the class $\mathfrak c(\gamma)\in X_{\chi_\gamma}(\Ep)$ (`hasCls_unique`). | -- |
| `res:P6.S8.R04.L3` | `GlobalTheory.T.eventually_unitaryTorus_orbitalClass_trivial_local` | EXACT | Same as `eventually_unitaryTorus_orbitalClass_trivial_local` combined with `eventually_unitClass_realized_by_lattice_isometry` and `Orb.eventually_conj_of_charpoly_eq`. | -- |
| `res:P6.S8.R04.L4` | `GlobalTheory.T.rational_unitary_classes_iff_local_class_families` | EXACT | Same as `rational_unitary_classes_iff_local_class_families` (since $\Ep$ has finitely many infinite places, cofinite over all places agrees with cofinite over finite places). | -- |
| `res:P6.S8.R04.L5` | `GlobalTheory.T.unitaryTorus_compact_quotient_finite_volume` | EXACT | Same as `unitaryTorus_compact_quotient_finite_volume`. | -- |
| `res:P6.S8.R04.L6` | `GlobalTheory.T.rationalClassTerm_eq_volume_mul_prod_orbitalIntegrals` | EXACT | Correctly proved stronger form: also states left $\mathbf G(\Ep)$-invariance of $k_\gamma$ and that almost all local factors equal $1$. | -- |
| `res:P6.S8.R04.L7` | `GlobalTheory.T.integral_charpolyKernel_eq_stableOrbitalIntegrals` | EXACT | Correctly proved stronger form: adds $\mathrm{SO}(P;\phi_v)=1$ for almost all $v$ (`FinOK.2.2`). | -- |
| `res:P6.S8.R04` | `GlobalTheory.TrEllSum.ellipticPartX` | EXACT | Same as `EllipticPartX` under `IsTestDataX`. | -- |
| `res:P6.S8.R05.L1` | `GlobalTheory.Proof.parabolic_and_constant_term.testFnConstTermVanishX` | DEVIATION | Stated `In the situation of \cref{res:P6.S8.R04}` (`IsTestDataX`), adding extra hypotheses not in `TestFnConstTermVanishX` (integer parameters $\lambda_\rho$ with gap $\ge\mathsf n$, $\mathsf S\ne\emptyset$ at $\mathsf n=1$, and global restricted-product measure $dg$). | Replaced `In the situation of \cref{res:P6.S8.R04}` with the exact hypotheses of `TestFnConstTermVanishX`. |
| `res:P6.S8.R05.L2` | `GlobalTheory.T.cuspidalOperators_vanishingRadicalIntegrals_unitaryGroup` | DEVIATION | Omitted the four spectral clauses (`mult_finite`, `traceClass_rep`, `summable_norm`, `hasSum_trace`) of `IsCuspidalOp` in `CuspidalOperators`. | Appended the four spectral clauses of `IsCuspidalOp` to the conclusion; added a `Ledger` remark after `\end{proof}` noting that the discrete decomposition of $L^2_{\mathrm{cusp}}$ from the trace-class hypothesis (`cuspDiscreteDecomposition_of_traceClass`) remains to be covered in the proof; reported in `needs_proof_repair`. |
| `res:P6.S8.R05.L3` | `GlobalTheory.T.isRegularSemisimple_of_testFunction_ne_zero` | DEVIATION | Stated `In the situation of \cref{res:P6.S8.R04}` (`IsTestDataX`), adding unused hypotheses (odd $\mathsf n$, $\lambda_\rho$ with gap, model $\mathsf M$, `(NF)`, restricted-product measures, pseudo-coefficients $\phi_w$), whereas the Lean root assumes only `IsTestFin` and arbitrary $\phi_w$. | Replaced `In the situation of \cref{res:P6.S8.R04}` with $(\phi_v)$ adapted to $(\mathsf T,v_0)$ for measures $(dg_v)$ and arbitrary $(\phi_w)$ on $\mathbf G_w$. |
| `res:P6.S8.R05.L4` | `MainStatements.RegularCuspidalTrace.RegClassFin` | EXACT | Correctly proved stronger form combining `RegClassFin` (a), `RegClassInt` (b), and `nonFieldTypeVanishingX` + `HyperZeroX` (c) (with right-invariance of $dg$ automatic by unimodularity of $\mathbf G(\A)$, `res:P4.S1.R05`(a)). | -- |
| `res:P6.S8.R05` | `GlobalTheory.PsCo.Plug.ellipticSideDirect` | EXACT | Same as `CuspTraceClass → EllTraceX`. | -- |
| `res:P6.S8.R06` | `GlobalTheory.PsCo.SpecX.main` | DEVIATION | (1) Fault (d): wrote $\U(p,q)$ using C.1's fixed host-prime letter $q$ (violating C.1/W6); (2) described $\phi_\tau$ in test data as a pseudo-coefficient `in the sense of \cref{res:P6.S8.R02}` (`IsPC'`) instead of `\cref{res:P6.S8.R04}` (`IsTestArchGX` / `IsPCG` in `IsTestDataX`). (Finiteness of $\operatorname{mult}^{\rm DS}_{\rm cusp}(\varrho_i,\mathsf M)$ is a correctly proved stronger form.) | Replaced $\U(p,q)$ by $\U(s^+,s^-)$ and `\cref{res:P6.S8.R02}` by `\cref{res:P6.S8.R04}`. |
| `res:P6.S8.R07.L1` | `GlobalTheory.T.exists_testFamilies_projectedTranslationOperators` | EXACT | Correctly proved stronger form: exhibits the explicit idempotent family $e=(e_v)_v$ of `exists_typeIwahoriMaximalCompact_idempotentFamily`. | -- |
| `res:P6.S8.R07.L2` | `GlobalTheory.T.coeff_eq_zero_of_sum_trace_projections_inequivalent_irreps` | EXACT | Same as `coeff_eq_zero_of_sum_trace_projections_inequivalent_irreps`. | -- |
| `res:P6.S8.R07.L3` | `GlobalTheory.T.admissible_irreducible_torus_characters` | EXACT | Correctly proved stronger form: proves `IwahoriTrace` (a), `ExponentsSeparate` (b), and `relation_gl` (c) for any non-archimedean local field $\mathsf k$, specialising via `U.frame.equiv` to `admissible_irreducible_torus_characters`. | -- |
| `res:P6.S8.R07` | `GlobalTheory.T.trace_separation_of_iwahori_trace` | EXACT | Same as `Separation` combined with `iwahoriTrace` and `exponentsSeparate` under `res:A.7.1`. | -- |
| `res:P6.S8.R08` | `GlobalTheory.T.stableOrbitalIntegral_preserved_latticeIsometry` | DEVIATION | Part (b) invoked $\mathcal P_N$ (`res:P6.S8.R03.D`) and $\mathrm{SO}(P;\dots)$ (`res:P6.S8.R03.D2`) without requiring $N\ge1$, whereas $V,V'$ have rank $N\in\N$ (`res:P4.S4.R00a`(b)) and `res:P6.S8.R03.D` defines $\mathcal P_{\mathsf n}$ only for $\mathsf n\ge1$ (in Lean `PPol σ 0` is empty). (Parts (a) and (c) are correctly proved stronger forms.) | Added `Assume $N\ge1$,` at the start of part (b). |
| `res:P6.S8.R09.L1` | `GlobalTheory.T.cuspidalMultiplicity_eq_discreteSeriesModel_maps` | EXACT | Correctly proved stronger form: drops the two unused hypotheses `HarishChandraFinite` and `DixmierMalliavinFactorisation` of the wrapper statement, matching `cuspMult_eq_mCuspDS` (`intro hP _ _`). | -- |
| `res:P6.S8.R09.L2` | `GlobalTheory.T.exists_typeVector_of_good_level_representation` | DEVIATION | Assumed Green's parametrisation only for `the cuspidal representations of $\GL_r(\kappa)$` (fixing the rank $r=k+m-1$), whereas `Published.GreenCuspidal` (`GlobalTheory.GLq.Green`, `res:A.7.3`) quantifies over $\GL_{\mathsf d}(\F_g)$ for all $\mathsf d\ge1$ and primes $g$, and `hypH_of_goodProj` uses it on cycle lengths $1\le\mathsf d\le r$. | Changed to `Assume Green's parametrisation of the cuspidal characters of $\GL_{\mathsf d}$ over finite fields ($\mathsf d\ge1$; \cref{res:A.7.3}).` |

---

## Details and Lean Evidence for Every DEVIATION and WRONG

### 1. `res:P6.S8.R02.L1` (`DEVIATION`, corrected in `sections/P6_S8_b.tex`)
- **Lean declarations**: `GlobalTheory.PsCo.Pc1.ShapeM` (`Development/AbelianVarietyTheory/Definitions/Divisors/RangeShape.lean:77-78`):
  ```lean
  def ShapeM (ε : Fin n → Bool) (d : ℕ) : Submodule ℂ (Mat n → ℂ) :=
    Submodule.span ℂ {f | ∃ H P, IsCutFn H ∧ P.totalDegree ≤ d ∧ f = bas ε H P}
  ```
- **Fault**: In Mathlib, `MvPolynomial.totalDegree 0 = 0` by total convention, whereas standard algebra sets $\deg 0 = -\infty$ (and `macros.tex` / earlier sections do not fix $\deg 0$); clause (d) wrote `; $\deg$ is the total degree.` without stating $\deg 0 = 0$ (fault (a)), and clause (e) wrote `$\mathscr S_{\mathsf d}$ is the $\C$-span of the $H{\cdot}P$ with $\deg P\le\mathsf d$` without specifying $\mathsf d\in\N$.
- **Change**: Added `(with $\deg 0=0$)` in (d) and `for $\mathsf d\in\N$,` in (e). Proofs are unaffected.

### 2. `res:P6.S8.R02.L7` (`DEVIATION`, corrected in `sections/P6_S8_b.tex`)
- **Lean root**: `GlobalTheory.PsCo.Pc1.stProfile_holds` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/TCoefMInMMul.lean:180`) proving `StProfile`, whose conjuncts `StShape` and `StFam` (`RangeShape.lean:105-115`) read:
  ```lean
  def StShape : Prop :=
    ∀ (n : ℕ) (ε : Fin n → Bool),
      (∀ (d : ℕ) (φ : Mat n → ℂ), φ ∈ ShapeM ε d → ...) ∧
      ∀ (H : ℝ → ℝ) (P : Poly n), IsCutFn H →
        (∀ (Z : Mat n) ..., HasDerivAt ... ∧ ...) ∧
        ∀ Z ∈ LieU ε, dM ε Z H P ∈ ShapeM ε (P.totalDegree + 2)

  def StFam : Prop :=
    ∀ (n : ℕ) (ε : Fin n → Bool) (H : ℝ → ℝ) (P : ℕ → Poly n), IsProfile ε H →
      ∃ d : ℕ, (∀ s : ℝ, 0 < s → famF ε H P s ∈ ShapeM ε d) ∧ ...
  ```
- **Fault**: Part (b) left $\mathsf d\in\N$ unquantified (`Every $\varphi\in\mathscr S_{\mathsf d}$...`), and both $\mathfrak d_Z(H{\cdot}P)\in\mathscr S_{\deg P+2}$ at $P=0$ in (b) and $\mathsf d=\max_l\deg P_l$ with $\phi_s\in\mathscr S_{\mathsf d}$ when all $P_l=0$ in (c) rely on $\deg 0=0\in\N$ (under $\deg 0=-\infty$, $\mathscr S_{-\infty}$ would not even be indexed by $\N$).
- **Change**: Quantified `For $\mathsf d\in\N$,` at the start of (b) (paired with $\deg 0=0$ in `res:P6.S8.R02.L1`(d)). Proof needs no repair.

### 3. `res:P6.S8.R03.L1` (`WRONG`, corrected in `sections/P6_S8_c.tex`)
- **Lean roots**: `GlobalTheory.T.unitaryTorus_equiv_centralizer_with_measure` (`UnitaryTorusEquivCentralizerWithMeasureStatement.lean:10-12`) and `GlobalTheory.T.torusElement_charpoly_regular_centralizer` (`TorusElementCharpolyRegularCentralizerStatement.lean:10-12`), using `mulMat` and `torEmb` (`EllipticPartTestData.lean:99-139`):
  ```lean
  def mulMat (φ : (k ⊗[F] Fld P) ≃ₗ[k ⊗[F] E] (Fin n → k ⊗[F] E)) :
      k ⊗[F] Fld P →* Matrix (Fin n) (Fin n) (k ⊗[F] E) := ...

  def torEmb {x : k ⊗[F] Fld P} {φ : (k ⊗[F] Fld P) ≃ₗ[k ⊗[F] E] (Fin n → k ⊗[F] E)}
      (h : IsIsom P k J x φ) : Tor P k →* HA k σ J :=
    ((Units.map (mulMat φ)).comp torUnit).codRestrict (HR k σ J) ...
  ```
- **Fault**: `res:P6.S8.R03.D`(e) (`P6_S8_c.tex:32`) defines $\iota_\varphi$ (`torEmb`) with domain $\mathbf T_P(\mathsf k)\subseteq(\mathsf k\otimes_{\Ep}L_P)^\times$. Part (a) of `res:P6.S8.R03.L1` (`P6_S8_c.tex:46`) wrote `Every $z\in\mathsf k\otimes_{\Ep}L_P$ is $\sum_ic_i(1\otimes\alpha)^i$ with $c_i\in\mathsf k_E$, and then $\iota_\varphi(z)=\sum_ic_i\gamma_\varphi^i$`, which is ill-defined for $z\in(\mathsf k\otimes_{\Ep}L_P)\setminus\mathbf T_P(\mathsf k)$ (e.g.\ $z=0$).
- **Change**: Changed `and then $\iota_\varphi(z)=\sum_ic_i\gamma_\varphi^i$` to `and for $z\in\mathbf T_P(\mathsf k)$ one has $\iota_\varphi(z)=\sum_ic_i\gamma_\varphi^i$`. Proof needs no repair.

### 4. `res:P6.S8.R03.L2` (`WRONG`, corrected in `sections/P6_S8_c.tex`)
- **Lean roots**: `GlobalTheory.T.finite_unitaryTorusNormClasses_at_all_places` (`FiniteUnitaryTorusNormClassesAtAllPlacesStatement.lean:10-12`) and `GlobalTheory.T.local_stable_orbital_integrals_well_defined` (`LocalStableOrbitalIntegralsWellDefinedStatement.lean:10-12`), with `PhiOK` (`EllipticPartTestData.lean:156-160`):
  ```lean
  def PhiOK : Prop :=
    (XSet P k J).Finite ∧ ∀ (x : plusUnits P k) (φ : (k ⊗[F] Fld P) ≃ₗ[k ⊗[F] E] (Fin n → k ⊗[F] E))
      (h : IsIsom P k J x.1.1 φ),
        HasOrbInt dg (gam h) (centMeas h dt) f (orbCls dg dt f ⟨QuotientGroup.mk x, x, φ, rfl, h⟩)
  ```
- **Fault**: At `res:P6.S8.R03.L2` (`P6_S8_c.tex:70`), the bespoke notation $\mathrm{SO}(P;\phi)$ has not yet been defined (it is introduced afterward in `res:P6.S8.R03.D2` at lines 77--85, which itself cites `res:P6.S8.R03.L2` for finiteness of the index set $X_P(\mathsf k)$), so the final sentence `In particular $\mathrm{SO}(P;\phi)$ is a finite sum of convergent integrals.` is undefined at that point of the paper; in addition, $J$ was not bound in the statement.
- **Change**: Added `For $J$ as in \cref{res:P6.S8.R03.D},` and replaced the final sentence by `In particular $X_P(\mathsf k)$ is finite.` Proofs of `res:P6.S8.R03.L2` and downstream results (`res:P6.S8.R03.D2`, `res:P6.S8.R03`, `res:P6.S8.R04`) remain valid without change.

### 5. `res:P6.S8.R03` (`WRONG`, corrected in `sections/P6_S8_c.tex`)
- **Lean root**: `GlobalTheory.PsCo.Pc.realStableX : RealStableX` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/TraceEqXOfGeomExpansionX.lean:207-214, 248-281`), using `ArchO` (lines 142--150) and `GlobalTheory.HCChar.dsChar` (`DiscreteSeriesCharacter.lean:167-178`):
  ```lean
  def weylDenom (θ : Fin n → ℝ) : ℂ :=
    ∏ a, ∏ b ∈ Finset.Ioi a, (Complex.exp (((θ a - θ b) / 2 : ℝ) * Complex.I) -
      Complex.exp ((-((θ a - θ b) / 2) : ℝ) * Complex.I))

  def dsChar (ε : Fin n → Bool) (lam θ : Fin n → ℝ) : ℂ :=
    (-1) ^ halfDim ε * (∑ w ∈ compactWeyl ε, ((Equiv.Perm.sign w : ℤ) : ℂ) * wtVal (lam ∘ w.symm) θ) / weylDenom θ
  ```
- **Fault**: Fault (a). Line 92 wrote `For $\theta\in\R^{\mathsf n}$ put` $\Theta_\rho(\theta)=\dots/\prod_{l<l'}(e^{i(\theta_l-\theta_{l'})/2}-e^{-i(\theta_l-\theta_{l'})/2})$ without restricting to $\theta_l-\theta_{l'}\notin2\pi\Z$ ($l\ne l'$). For every odd $\mathsf n\ge3$, the denominator vanishes at points $\theta\in\R^{\mathsf n}$ with $\theta_l-\theta_{l'}\in2\pi\Z$ ($l<l'$), where Lean's `dsChar` silently returns $0$ via `x / 0 = 0` (contrast `res:P6.S8.R02.L1`(h), `P6_S8_b.tex:40`, which excluded $\theta_\alpha-\theta_\beta\in2\pi\Z$).
- **Change**: Changed `For $\theta\in\R^{\mathsf n}$ put` to `For $\theta\in\R^{\mathsf n}$ with $\theta_l-\theta_{l'}\notin2\pi\Z$ ($l\ne l'$) put`. In hypothesis `(ii)` and in Steps C--E of the proof, $\tau_\rho(s)$ is regular semisimple (`charpoly.Separable`), so the diagonal entries $e^{i\theta_l}$ are distinct and $\Theta_\rho(\theta)$ is defined; no proof repair is needed.

### 6. `res:P6.S8.R05.L1` (`DEVIATION`, corrected in `sections/P6_S8_c.tex`)
- **Lean root**: `GlobalTheory.Proof.parabolic_and_constant_term.testFnConstTermVanishX : TestFnConstTermVanishX` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/NonFieldTypeVanishingX.lean:21-42` and `TestFnConstTermVanishX.lean:112-119`):
  ```lean
  def TestFnConstTermVanishX : Prop :=
    ∀ (D : D7) (V : HSp D), Odd V.rank → ∀ (S : D.what₂.Tau → SPar) (M : DSModel V S)
      (T : TypeDataG V), HypH (k := fun v : T.S => ResF v.1) T.τ → ∀ (U : AuxiliaryPlaceHermitianSpace V)
      (μa : ∀ w, Measure (GArch D.sp.cm.sig V.gram w)) [∀ w, (μa w).IsHaarMeasure]
      (μf : ∀ v, Measure (GLoc D.sp.cm.sig V.gram v)) [∀ v, (μf v).IsHaarMeasure]
      (f : GA D V → ℂ), IsTestFnGX M T U μa μf f →
      ∀ 𝔉 : IsoFlag V, 𝔉.Proper → UnipIntegralsVanish 𝔉 f ∧ UnipIntegralsVanish 𝔉 (starFn f)
  ```
- **Fault**: By opening with `In the situation of \cref{res:P6.S8.R04}` (`IsTestDataX`), the printed statement imposed additional hypotheses absent from `TestFnConstTermVanishX`: integer parameters $\lambda_\rho$ satisfying the gap $\lambda_\rho(c)-\lambda_\rho(c+1)\ge\mathsf n$, non-emptiness $\mathsf S\ne\emptyset$ when $\mathsf n=1$ (`HypH` requires a place in $\mathsf S$ only for $0<\mathsf a<\mathsf n$, which is empty at $\mathsf n=1$, where no proper isotropic flag exists), and a global restricted-product measure $dg$.
- **Change**: Replaced `In the situation of \cref{res:P6.S8.R04}` with the exact hypotheses of `TestFnConstTermVanishX` (noting that `(NF)` holds when $\mathsf n\ge3$, which matches `2\mathsf a\le\mathsf n` and `0<\mathsf a<\mathsf n` in the first sentence of the proof). Proof needs no repair.

### 7. `res:P6.S8.R05.L2` (`DEVIATION`, corrected in `sections/P6_S8_c.tex`; reported in `needs_proof_repair`)
- **Lean root**: `GlobalTheory.T.cuspidalOperators_vanishingRadicalIntegrals_unitaryGroup` (`CuspidalOperatorsVanishingRadicalIntegralsUnitarStatement.lean:11-13`), proving `CuspidalOperators V μ` under `GlobalTheory.Published.CuspTraceClass`, where `CuspidalOperators` and `IsCuspidalOp` (`Development/AbelianVarietyTheory/BlockTheory/TwistedDiscreteSeries/CuspidalNoRadicalFixed.lean:30-59`) read:
  ```lean
  structure IsCuspidalOp (f : GA D V → ℂ) : Prop where
    map_mem : ∀ F : DividedPowerChartLift V μ, RopG V μ f F ∈ L2cusp V μ
    map_orthogonal : ∀ F ∈ (L2cusp V μ)ᗮ, RopG V μ f F = 0
    traceClass : IsTraceClass (RopG V μ f)
    integrable_kernel : ∀ (F : DividedPowerChartLift V μ) (p : Quot (GQ V)),
      Integrable (fun q => kernelQ (GQ V) f p q * F q) (autMeasure V μ)
    apply_eq_kernel : ∀ F : DividedPowerChartLift V μ,
      RopG V μ f F =ᵐ[autMeasure V μ] fun p => ∫ q, kernelQ (GQ V) f p q * F q ∂autMeasure V μ
    integrable_diag : Integrable (fun p => kernelQ (GQ V) f p p) (autMeasure V μ)
    trace_eq_integral : trace (RopG V μ f) = ∫ p, kernelQ (GQ V) f p p ∂autMeasure V μ
    mult_finite : ∀ c : UDual (GA D V), mCusp V μ c.rep.π < Cardinal.aleph0
    traceClass_rep : ∀ c : UDual (GA D V), mCusp V μ c.rep.π ≠ 0 → IsTraceClass (repOp c.rep.π μ f)
    summable_norm : Summable fun c : UDual (GA D V) => ‖((mCusp V μ c.rep.π).toNat : ℂ) * repTrace c.rep.π μ f‖
    hasSum_trace : HasSum (fun c : UDual (GA D V) => ((mCusp V μ c.rep.π).toNat : ℂ) * repTrace c.rep.π μ f)
      (trace (RopG V μ f))

  def CuspidalOperators : Prop :=
    ∀ f ∈ CcGA V, RadicalIntegralsVanish V f → RadicalIntegralsVanish V (starFn f) → IsCuspidalOp V μ f
  ```
- **Fault**: The printed statement stated only the first seven fields of `IsCuspidalOp` and omitted the last four spectral fields (`mult_finite`, `traceClass_rep`, `summable_norm`, `hasSum_trace`), which Lean deduces from `CuspTraceClass` alone via `cuspDiscreteDecomposition_of_traceClass` and `hasSum_cuspidalMultiplicity_trace`.
- **Change**: Appended the four spectral clauses of `IsCuspidalOp` to the conclusion of `res:P6.S8.R05.L2`. Because the printed proof covers only the first seven clauses (whereas Step 1 of `res:P6.S8.R06` later invokes the separate discrete-spectrum clause of `res:A.6.3`(c)), added `\begin{remark}[Ledger]\label{rem:P6.S8.R05.L2.ledger}...\end{remark}` immediately after `\end{proof}` and listed `res:P6.S8.R05.L2` under `needs_proof_repair`.

### 8. `res:P6.S8.R05.L3` (`DEVIATION`, corrected in `sections/P6_S8_c.tex`)
- **Lean root**: `GlobalTheory.T.isRegularSemisimple_of_testFunction_ne_zero` (`IsRegularSemisimpleOfTestFunctionNeZeroStatement.lean:18-20`):
  ```lean
  theorem _root_.GlobalTheory.T.isRegularSemisimple_of_testFunction_ne_zero :
    GlobalTheory.IndefiniteRowSideFullHecke.IwahoriSubgroup.IwahoriEigenvalues →
    ∀ (D : D7) (V : HSp D) (T : TypeDataG V) (U : AuxiliaryPlaceHermitianSpace V)
      (μf : ∀ v, Measure (GLoc D.sp.cm.sig V.gram v))
      (ff : ∀ v, GLoc D.sp.cm.sig V.gram v → ℂ), IsTestFin T U μf ff →
      ∀ (fa : ∀ w, GArch D.sp.cm.sig V.gram w → ℂ) (δ : GF V) (x : GA D V),
        tensor D.sp.cm.sig V.gram fa ff (x⁻¹ * rat V δ * x) ≠ 0 → IsRegSS δ.1.1
  ```
  (with `IwahoriEigenvalues` unconditional via `GlobalTheory.IwahoriEigenObj.iwahoriEigenvalues`).
- **Fault**: Opening with `In the situation of \cref{res:P6.S8.R04}` imposed `IsTestDataX` (odd $\mathsf n$, integer parameters $\lambda_\rho$ with gap $\ge\mathsf n$, model $\mathsf M$, `(NF)`, restricted-product measures, and archimedean pseudo-coefficients $\phi_w$), whereas the Lean root assumes only `IsTestFin T U μf ff` and arbitrary functions `fa` at the infinite places.
- **Change**: Replaced `In the situation of \cref{res:P6.S8.R04}` with `Let $\mathsf P$, $V$, $\mathbf G$ be as in \cref{res:P6.S8.R04}, $(\phi_v)$ a family adapted to $(\mathsf T,v_0)$ (\cref{res:P6.S8.R04.D}) for measures $(dg_v)$, $(\phi_w)$ any functions on $\mathbf G_w$, and $\phi=\otimes_w\phi_w\otimes_v\phi_v$.` The printed proof already proves this stronger Lean statement verbatim.

### 9. `res:P6.S8.R06` (`DEVIATION`, corrected in `sections/P6_S8_d.tex`)
- **Lean root**: `GlobalTheory.PsCo.SpecX.main : DiscreteSeriesClassification → CuspTraceClass → SpecTraceX` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/HasDSComp.lean:114-116` and `TestFnConstTermVanishX.lean:244-255`):
  ```lean
  def SpecTraceX : Prop :=
    ∀ (D : D7) (V : HSp D) (lam : D.what₂.Tau → Fin V.rank → ℤ) (S : D.what₂.Tau → SPar) (M : DSModel V S)
      (T : TypeDataG V) (U : AuxiliaryPlaceHermitianSpace V) (μa : ∀ w, Measure (GArch D.sp.cm.sig V.gram w))
      (μf : ∀ v, Measure (GLoc D.sp.cm.sig V.gram v)) (μ : Measure (GA D V)) [μ.IsHaarMeasure] [μ.IsMulRightInvariant]
      (fa : ∀ w, GArch D.sp.cm.sig V.gram w → ℂ) (ff : ∀ v, GLoc D.sp.cm.sig V.gram v → ℂ),
      IsTestDataX V lam M T U μa μf μ fa ff → ...
  ```
- **Fault**: (1) Fault (d): wrote `Assume the classification of discrete series of $\U(p,q)$ (\cref{res:A.6.1})`, reusing C.1's fixed host-prime letter $q$ (active at the ambient point $\mathsf P$ of `P6_S8_d.tex` and appearing explicitly in `rem:P6.S8.R09.standing`), violating C.1 and W6 (`\U(s^+,s^-)`). (2) Elaborated `test data (\cref{res:P6.S8.R04})` as `in particular $\phi_\tau$ is a pseudo-coefficient of $\pi^{\mathsf M}_\tau$ for $\mu_\tau$ in the sense of \cref{res:P6.S8.R02}`, whereas `IsTestDataX` (`res:P6.S8.R04`) requires only `IsTestArchGX` (`IsPCG`, clauses (1)--(4) of `res:P6.S8.R04`, without bi-$K$-finiteness or clause (v) of `res:P6.S8.R02`).
- **Change**: Replaced `\U(p,q)` by `\U(s^+,s^-)` and `in the sense of \cref{res:P6.S8.R02}` by `in the sense of \cref{res:P6.S8.R04}`. Proof needs no repair.

### 10. `res:P6.S8.R08` (`DEVIATION`, corrected in `sections/P6_S8_d.tex`)
- **Lean root**: `GlobalTheory.T.stableOrbitalIntegral_preserved_latticeIsometry` (`StableOrbitalIntegralPreservedLatticeIsometryStatement.lean:12-14`):
  ```lean
  theorem _root_.GlobalTheory.T.stableOrbitalIntegral_preserved_latticeIsometry :
    ∀ (D : D7) (V V' : HSp D) (r : ℕ) (P : PPol D.sp.cm.sig r) (v : HeightOneSpectrum (𝓞 D.host.F))
      (j : GLoc D.sp.cm.sig V.gram v ≃ₜ* GLoc D.sp.cm.sig V'.gram v),
      IsLatticeConj (frameLat V) (frameLat V') j →
      ∀ (μ : Measure (GLoc D.sp.cm.sig V.gram v)) (dt : Measure (Tor P (Fv D.host.F v)))
        (f : GLoc D.sp.cm.sig V.gram v → ℂ),
        μ.IsHaarMeasure → dt.IsHaarMeasure →
        PhiOK (J := V.gram) μ dt f → PhiOK (J := V'.gram) (μ.map j) dt (f ∘ j.symm) →
        Phi (J := V'.gram) (μ.map j) dt (f ∘ j.symm) = Phi (J := V.gram) μ dt f
  ```
- **Fault**: In `P6_S8_d.tex:5,132`, $V,V'$ are hermitian space data of rank $N\in\N$ (`res:P4.S4.R00a`(b) allows $N=0$), whereas `res:P6.S8.R03.D` (`P6_S8_c.tex:19`) defines $\mathcal P_{\mathsf n}$ and $U_J(F_v)$ only for $\mathsf n\ge1$. Part (b) wrote `let $P\in\mathcal P_N$ be a polynomial datum of degree $N$ (\cref{res:P6.S8.R03.D})` without restricting to $N\ge1$ (in Lean `PPol σ 0` is empty, as no degree-$0$ polynomial over a field is irreducible).
- **Change**: Added `Assume $N\ge1$,` at the start of part (b). Proof needs no repair.

### 11. `res:P6.S8.R09.L2` (`DEVIATION`, corrected in `sections/P6_S8_d.tex`)
- **Lean root**: `GlobalTheory.T.exists_typeVector_of_good_level_representation` (`ExistsTypeVectorOfGoodLevelRepresentationStatement.lean:17-19`), taking `GlobalTheory.Published.GreenCuspidal` (`Development/AbelianVarietyTheory/Definitions/NonGaloisDescent/LabelDatum.lean:108-113`):
  ```lean
  def Green : Prop :=
    ∀ (g : ℕ) [Fact g.Prime] (L : LabelDatum g) (d : ℕ), 0 < d → ∃ τ : (ZMod g)[X] → Gn g d → ℂ,
      (∀ P, IsPrimeLab d P → IsCuspOf L P (τ P) ∧ τ P 1 = ∏ i ∈ Finset.Ico 1 d, ((g : ℂ) ^ i - 1)) ∧
      (∀ P P', IsPrimeLab d P → IsPrimeLab d P' → τ P = τ P' → P = P') ∧
      ∀ χ : Gn g d → ℂ, IsCusp χ → ∃ P, IsPrimeLab d P ∧ χ = τ P
  ```
- **Fault**: Line 204 wrote `Assume Green's parametrisation of the cuspidal representations of $\GL_r(\kappa)$ over finite fields (\cref{res:A.7.3})`, fixing the rank $r=k+m-1$ of $\Yind 0$, whereas `GreenCuspidal` (`res:A.7.3`) quantifies over all degrees $\mathsf d\ge1$ and `hypH_of_goodProj` (`IrreducibleNotKilledByGoodProjectorSatisfiesH.lean:178-200`) invokes it across cycle lengths $1\le\mathsf d\le r$ summing to $r$.
- **Change**: Changed to `Assume Green's parametrisation of the cuspidal characters of $\GL_{\mathsf d}$ over finite fields ($\mathsf d\ge1$; \cref{res:A.7.3}).` Proof and `Ledger` remark need no change.
