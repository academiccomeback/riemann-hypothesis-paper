# Referee Review: `P4_S3_b` (Part IV, Section 3, Chunk 2 of 2)

- **File reviewed:** `E:/Riemann Hypothesis/paper/tex/sections/P4_S3_b.tex`
- **Evidence file:** `E:/Riemann Hypothesis/paper/tex/sections/P4_S3_b.evidence.md`
- **Blueprint source:** `E:/Riemann Hypothesis/paper/blueprint/results_part4.jsonl` (units `P4.S3.R13`, `P4.S3.R13a`, `P4.S3.R13b`, `P4.S3.R13c`, `P4.S3.R14`, in file order)
- **Pre-repair build (`P4_S3_b_ref`):** Compiles cleanly (`pages=23`, `undefined control sequences: 0`, `multiply defined labels: 0`, `overfull boxes > 10pt: 0`), with 36 expected cross-section `\cref` undefined references.

---

## STATEMENT AUDIT

Every numbered result in `P4_S3_b.tex` (split helper lemmas `P4.S3.R13.L1`--`L3` and main theorems/propositions/lemmas) was checked directly against the Lean source of truth (`sig`/`src`) of its first Lean root and underlying definitions.

| id | first Lean root | verdict | what differed |
|---|---|---|---|
| `res:P4.S3.R13.L1` | `GlobalTheory.Published.SiegelWeilUnitarySchrodinger` | **WRONG** | Line 19 reverses the subspace/quotient geometry: writes that $P_{\mathrm{std}}$ stabilises "the standard lower-block isotropic subspace $E^{\mathsf n}\oplus 0\subset E^{2\mathsf n}$ (acting on the upper quotient block by $a_P(p)$)", whereas Lean `upperHalf` (`SiegelWeilUnitarySchrodinger.lean:36-39`) is the **upper-block** isotropic subspace $E^{\mathsf n}\oplus 0$ acted on directly by $a_P(p)=\mathrm{blkA}(\mathrm{mat}\,p)$. Also inherits `Conventions` (line 7) which gives $\mathbf e$ arbitrary non-zero $(\ell_\tau)\in(\R^\times)^\Sigma$, whereas `L1` takes any `IsCharAF` character with `HasRealPar` ($\ell_\tau\in\R^\Sigma$, no non-zero restriction stated in `HasRealPar`, though $\ell_\tau\ne 0$ for $\mathbf e'\ne 1$). |
| `res:P4.S3.R13.L2` | `GlobalTheory.Published.SiegelWeilUnitaryConvergent` | **DEVIATION** | Inherits `Conventions` (line 7), where $\mathbf e$ was allowed arbitrary $(\ell_\tau)\in(\R^\times)^\Sigma$, whereas `IsWeilDatumO` (`LocalNewformFunction.lean:55`) strictly requires `IsStdChar D ψ (-1)` ($\ell_\tau=-1$ for all $\tau$). Line 59 states "annihilated by an iterate of the Fock annihilation operators" instead of all $N$-fold products for some $N\in\N$ (`IsFockVec`, `SphericalVolumeLift.lean:31-34`), and line 62 prints `$dh$` instead of `$d\bar{\mathrm m}_B(h)$`. |
| `res:P4.S3.R13.L3` | `UpperTheory.Lit.Rallis.T.siegelWeil_convergent_range_kFinite_thetaFun` | **DEVIATION** | Inherits `Conventions` sign-$-1$ discrepancy above; `siegelWeil_convergent_range_kFinite_thetaFun` itself concludes `EisValueAt` while `(a)` (theta integrability) comes from `WeilThetaConvergence` (proved in the text), and refers to `dh` from `L2` instead of `d\bar{\mathrm m}_B(h)`. Should also recall $\theta$ from `Conventions` and theta-function regularity explicitly. |
| `res:P4.S3.R13` | `GlobalTheory.Published.SiegelWeilUnitaryConvergent` | **DEVIATION** | Inherits `Conventions` sign-$-1$ discrepancy; in `(a)` and `(c)`, Cartan involutions $(s_{\mathrm d},s_B)$ are referenced inside "for $(\Weil_{\mathrm d},s_{\mathrm d},s_B)$" without being quantified cleanly beforehand; `(c)` writes `$dh$` instead of `$d\bar{\mathrm m}_B(h)$`. |
| `res:P4.S3.R13a` | `GlobalTheory.Published.DoublingMethodLocalZetaIntegrals` | **WRONG** | Part `(b)` (`GlobalTheory.ThK.Dbl.dblW`, lines 188-192) is wrong on four counts: (1) placed under totally definite hermitian $Y$, whereas `dblW` (`PairsStable.lean:33-42`) holds for any dual pair $(X,W)$ without definiteness; (2) doubles $W$ rather than $Y$, with character $\chi_X$ rather than $\chi_W$; (3) writes $\chi_W(\det g_2)^{-1}$ on the RHS whereas Lean has `detInv χ_X h' * thetaSum ... = theta * conj theta` (so $\chi_X(\det h')$ on the RHS, opposite sign!); (4) uses $\delta(\Phi_1,\Phi_2)(w_1,w_2)=\Phi_1(w_1)\overline{\Phi_2(-w_2)}$ instead of Schwartz--Bruhat `boxFun` $(u_1,u_2)\mapsto\Phi_1(u_1)\overline{\Phi_2(u_2)}$. Additionally, `Unfold0` (line 183) allows $Y$ hermitian *or skew-hermitian* (`Y.IsHerm ∨ Y.IsSkew`), not just hermitian; `(a)` line 164 has $c_{V,\tau}^* J_{p^+_\tau,p^-_\tau} c_{V,\tau}=G_{V,\tau}$; `(a)(iii)` says "(in the right-domain sense)" whereas `ZetaContinues` uses `Continues` (meromorphic on $\C$). |
| `res:P4.S3.R13b` | `GlobalTheory.Published.UnramifiedDoublingGL` | **WRONG** | (1) **Blocker:** Line 221 prints a raw Lean identifier (`UnramDoublingInert`) inside `\begin{proposition}` and omits its mathematical statement (which has no oddness hypothesis and includes the $\mathsf a\le 1$ unconditional branch). (2) Line 211 leaks an internal proof witness $\delta$ (`-\log_{N(v)}\delta-\mathsf a/2` from `IsCommensuratedKO.lean:138`) inside `LocalZetaOn`; `UnramifiedDoublingGL` (`PairwiseDisjointCell.lean:314-325`) states only `∃ s₀ ∈ ℝ` (`s₀ < \re s`), for $\chi=1$ and $\omega(1)=1$. (3) Line 216 imposes a spurious $2\notin\fp_v$ condition on inert places not present in `localZetaOn_inert` or `UnramDoublingInert`. (4) Line 222 (`EulerProd`) strengthens the hypothesis `OffAt v g` ($g_v=1$) to "whenever $g$ is integral at $v$". (5) Assumes $\mathsf a\ge 1$ (Lean allows $\mathsf a\in\N$) and "admissible smooth representation" (`IsSphCoef` is any $\C$-representation with bounded $\operatorname{Stab}(L_{A,v})$-invariant matrix coefficient of a $\operatorname{Stab}(L_{A,v})$-fixed Satake vector), and omits the `LocUnr` ($c_v\equiv 1$, $\chi|_{\A_F^\times}=1$, $\re z>\mathsf a/2$) statement listed on `\Lean`. |
| `res:P4.S3.R13c` | `GlobalTheory.MixPer.flag_jacobi_structure` | **WRONG** | Line 249 omits the quadratic term $-\tfrac12 e\beta G_{S_0}^{-1}\beta^*$ in the action of $n_B(\beta)$ on $e'$ (`WittDecompProjAnisotropicAnisotropicEmbedding.lean:394, 427`); without this term $n_B(\beta)$ does not preserve $G_S$. Line 244 writes `Let (F,E) be a CM datum` inconsistently with line 7 (`(E/F,\sigma)`). |
| `res:P4.S3.R14` | `PositivityTheory.Rg.Rsw.ResCore` / `resCore` | **DEVIATION** | Inherits `Conventions` sign-$-1$ character restriction, whereas `ResCore` (`HasLevel.lean:21`) holds for any non-trivial continuous unitary additive character `IsCharAF`. Line 305 omits explicit handling of Lean `tsum` totality for $E_{\mathrm{std}}(g,z;\phi_z)$ on $\re z>\sigma_1$ (defined as $0$ where not unconditionally summable, `MapsExist.lean:39`). Also `\Lean` listed `ResCore` before `resCore` (`results_part4.jsonl` puts `resCore` first). |

---

## Summary of Pre-Repair Findings

- **Tallies before repair:** **1 blocker** (`P4.S3.R13b`), **3 majors** (`P4.S3.R13.L1`, `P4.S3.R13a`, `P4.S3.R13c`), **4 minors** (`P4.S3.R13.L2`, `P4.S3.R13.L3`, `P4.S3.R13`, `P4.S3.R14`, plus ambient `Conventions` and C.1 reserved variable violations in proofs); **4 WRONG statements** (`R13.L1`, `R13a`, `R13b`, `R13c`) and **4 DEVIATION statements** (`R13.L2`, `R13.L3`, `R13`, `R14`).
- **Completeness, file order, `\Origin`, `\Lean`, and cross-references:** All 5 blueprint units (`P4.S3.R13`, `P4.S3.R13a`, `P4.S3.R13b`, `P4.S3.R13c`, `P4.S3.R14`) are present in exact `results_part4.jsonl` file order, labelled `res:<id>`, with `\Origin` and `\Lean` lines. All 149 distinct Lean identifiers appearing in `P4_S3_b.tex` were verified to exist in `decls.sqlite`, and all 25 distinct `\cref{res:...}` targets resolve strictly to earlier sections, Appendix A, or labels inside `P4_S3_b.tex`. No `W3` forbidden phrases, footnotes, em-dashes, or non-convention `-ize` spellings occur.

---

## Per-Unit Detailed Audit & Exact Fixes

### Conventions and local notation (`P4_S3_b.tex:7`)
- **Verdict:** **major** (shared cause of deviations across `L1`--`R14`).
- **Lean evidence:** `IsStdChar D ψ (-1)` in `IsWeilDatumO` (`Formalism/LocalToGlobal/IndefiniteReal/LocalNewformFunction.lean:55`) and `TiedWeil.lean:59-63` require archimedean restriction $\exp(-2\pi i\sum_{\tau\in\Sigma}\theta_\tau(y))$ (sign $-1$, matching `P4_S1.tex:22` and `P4_S4.tex:36`), whereas `SiegelWeilUnitarySchrodinger` (`L1`) and `ResCore` (`R14`) take arbitrary `IsCharAF` characters. Also `T2SpaceTensorProductFiniteExtension.lean:171-199` confirms $\abs{z}_{\A_E}$ agrees at real infinite places ($\mathrm{mult}=1$) with $\abs{\theta_\tau(z)}_\C^2$.
- **Exact fix:** Fix the ambient standard additive character $\mathbf e\colon\A_F/F\to S^1$ in line 7 to have sign $-1$ ($\mathbf e_\infty(y)=\exp(-2\pi i\sum_\tau\theta_\tau(y))$), and introduce arbitrary continuous non-trivial unitary characters (`IsCharAF`) locally inside `P4.S3.R13.L1` and `P4.S3.R14`.

---

### Unit 1a: `P4.S3.R13.L1` (`P4_S3_b.tex:12-53`)
- **Verdict:** **major** (statement **WRONG**).
- **Lean evidence:**
  - `GlobalTheory.StdUnn.upperHalf` (`SiegelWeilUnitarySchrodinger.lean:36-39`) is $\ker(\mathrm{inr})=E^{\mathsf n}\oplus 0$, the **upper-block** isotropic subspace, and `blkA (mat p)` (`:21-22`) is its upper-left block acting on $E^{\mathsf n}\oplus 0$.
  - `SiegelWeilUnitarySchrodinger` (`:107-123`) requires `n < V.rank ≤ 2*n` (forcing $\mathsf n\ge 1$), `n + wittIdx V < V.rank`, `IsCharAF D.host.F ψ`, and `HasRealPar ψ θ l` ($\ell_\tau\in\R$).
  - `Bridge.lean:21-33`, `IntegrableStandardPairThetaWeilRange.lean:20-52`, `SiegelParabolicUnnMatrixBlockUpperTriangular.lean:86-105`, `LeftInvOfIsSection.lean:96-111`, and `WeilSchrodingerRealParameter.lean:20-38` were proof-read and match the proof text cleanly (all `\LeanRef` pointers verified routine).
- **Exact fix:**
  1. In line 19, replace `standard lower-block isotropic subspace E^{\mathsf n}\oplus 0\subset E^{2\mathsf n} (acting on the upper quotient block by a_P(p)\in\GL_{\mathsf n}(\A_E))` with `standard upper-block isotropic subspace E^{\mathsf n}\oplus 0\subset E^{2\mathsf n} (acting on E^{\mathsf n}\oplus 0 by the upper-left block a_P(p)\in\GL_{\mathsf n}(\A_E))`.
  2. Explicitly quantify an arbitrary non-trivial continuous unitary additive character $\mathbf e'\colon\A_F/F\to S^1$ with archimedean parameters $(\ell_\tau)_{\tau\in\Sigma}\in\R^\Sigma$, and write $\mathbf e'$, $P_{\mathrm{std}}(F):=P_{\mathrm{std}}\cap G_{\mathrm{std},\mathsf n}(F)$ cleanly.

---

### Unit 1b: `P4.S3.R13.L2` (`P4_S3_b.tex:58-92`)
- **Verdict:** **minor** (statement **DEVIATION**, plus C.1 clash in proof).
- **Lean evidence:**
  - `GlobalTheory.Published.SiegelWeilUnitaryConvergent` (`SiegelWeilUnitaryConvergent.lean:18-33`), `GlobalTheory.StdUnn.sw_doubled_of_std` (`SiegelWeilDoubledSpaceOfStandardUnitary.lean:33-79`), and all 13 internal statement wrappers in `P4.S3.R13.L2.ledger` + 6 `\LeanRef` pointers were checked against `sig`/`src`.
  - Step 1 (`line 73`) uses C.1-reserved variable `q_0`.
  - Step 2 (`line 75`) calls $\mathbf e'(y)=\mathbf e(\lambda y)$ "standard with real-place parameters $(\ell_\tau)$", conflicting with `IsStdChar (-1)`.
- **Exact fix:**
  1. Fix Fock annihilation phrasing in line 59 ("annihilated for some $N\in\N$ by every $N$-fold composition of the Fock annihilation operators...") and change `$dh$` -> `$d\bar{\mathrm m}_B(h)$` on line 62.
  2. Replace `q_0` with `p_1` on line 73, and rephrase line 75 to "so that $\mathbf e'(y):=\mathbf e(\lambda y)$ is a non-trivial continuous additive character on $\A_F/F$ with archimedean parameters $(\ell_\tau)_{\tau\in\Sigma}\in(\R^\times)^\Sigma$ satisfying $\abs{\ell_\tau}=\abs{\theta_\tau(\xi_0)}/\abs{\theta_\tau(\mu)}>0$".

---

### Unit 1c: `P4.S3.R13.L3` (`P4_S3_b.tex:97-125`)
- **Verdict:** **minor** (statement **DEVIATION**).
- **Lean evidence:**
  - `UpperTheory.Lit.Rallis.T.siegelWeil_convergent_range_kFinite_thetaFun` & `siegelWeil_kFin` (`GraphRelationExtendsFromFockVectorsToKFinite.lean:377-432`), `mem_rel_of_isKFinVec` (`:55-254`), and `om_keeps_fockDeg` (`WeilRepPreservesFockDegreeOfCommuteCartan.lean:52-77`) were proof-read; all 6 analytic inputs in `R13.L3.ledger` were statement-read (`ThetaFunApproxByFockVectorsOfCartanInvolutions.lean`, `ExistsCommonLevelSobolevBoundWeilCompact.lean`).
  - Note: in Lean `siegelWeil_kFin` takes explicit `θ : InfFam D` (`IsInfFam θ`) and proves `EisValueAt` (`(b)`), while `(a)` follows from `WeilThetaConvergence` (`integrable_thetaKO` in line 389).
- **Exact fix:** State explicitly in `R13.L3` (consistent with `L2`) that the ambient embedding family $\theta$ and theta-function regularity (\cref{res:P4.S1.R04}) are in force and `(a)` follows from Weil's convergence criterion while `(b)` matches `siegelWeil_convergent_range_kFinite_thetaFun`.

---

### Unit 1 (main): `P4.S3.R13` (`P4_S3_b.tex:130-156`)
- **Verdict:** **minor** (statement **DEVIATION**).
- **Lean evidence:**
  - `GlobalTheory.BottomRallis.SiegelWeilFockAniso` (`GlobalFormAniso.lean:19-32`), `GlobalTheory.NormAdelic.SiegelWeilFockAniso` (`SiegelWeilFockAniso.lean:29-42`), and `UpperTheory.Lit.Sw47.fa_of` (`FockAnisoOfRanges.lean:53-101`) were checked.
  - All 3 Ledger inputs for `(c)` (`adelicIwasawa_doubledGroup_selfDualLattice`, `fock_vector_finite_under_compact_commuting_cartan`, `doublingSiegelWeilSection_mem_degeneratePrincipalSeries`) have genuinely non-trivial sub-theorems; `eisValueAt_flat` (`EisValueAtIffEisPoleLE.lean:289-293`) is 4 lines (`\LeanRef` verified). Note `ValueZeroParabolic` in `L1`/`R13.ledger` is 12 lines (`value_zero_parabolic`), which can be cited as a routine `\LeanRef` in `L1` while keeping `fockVector_schrodingerModel_isKFinite` and `continuous_weilSchrodinger_standardUnn_eval_zero` in `R13.ledger`.
- **Exact fix:** Quantify Cartan involutions $(s_{\mathrm d},s_B)$ explicitly in `(a)` and `(c)`, change `$dh$` to `$d\bar{\mathrm m}_B(h)$` in `(a)` and `(c)`, and optionally make `value_zero_parabolic` a `\LeanRef` in `L1` leaving the real inputs in `R13.ledger`.

---

### Unit 2: `P4.S3.R13a` (`P4_S3_b.tex:161-200`)
- **Verdict:** **major** (statement **WRONG**).
- **Lean evidence:**
  - `ResidueKilled.DM` & `dm_of_two` (`DmOfHyp.lean:13-35`), `zetaHolValueAt_of_eisValueAt` (`DoublingZetaValueAtEisensteinHolomorphicPoint.lean:1-104`), `height_io_bound`, `exists_integrable_bound_dblIntegrandQ`, `MemL2OfBoundedContinuousInvariant.lean:247-306`, `T2SpaceAdeleRing.lean:29-56`, `EisValueAtIffEisPoleLE.lean:44-89`, and `EisRegularAtOfEisPoleLE.lean:17-29`: Part `(a)` matches Lean modulo Cartan frame orientation $c_{V,\tau}^* J_{p^+_\tau,p^-_\tau} c_{V,\tau}=G_{V,\tau}$ and removing "(in the right-domain sense)" from `(iii)` (`ZetaContinues` uses global `Continues`).
  - `GlobalTheory.ThK.Dbl.Unfold0` (`PairsStable.lean:65-74`) allows `Y.IsHerm σ B r s ∨ Y.IsSkew σ B r s` with `min r s = 0` and arbitrary unitary Hecke character `χ`.
  - `GlobalTheory.ThK.Dbl.dblW` (`PairsStable.lean:33-42`, `RatEquiv.lean:218-231`): holds for **any** dual pair $(X,W)$ (`IsPair`), doubles **$W$**, uses Siegel character **$\chi_X$** on the doubled group $\U(W\oplus -W)(\A_F)$, uses Schwartz--Bruhat `boxFun Φ₁ (star Φ₂)` (`(u_1,u_2)\mapsto\Phi_1(u_1)\overline{\Phi_2(u_2)}`), and has **`detInv χ_X h' * thetaSum ... = theta_ω(g,h;Φ₁) * conj(theta_ω(g,h';Φ₂))`** (so $\chi_X(\det h')$, positive exponent, on the RHS — NOT $\chi_W(\det g_2)^{-1}$!). (`P4_S3_b.tex:190` had erroneously copied `ThetaClause` from `SphericalZero.lean:58-65`.)
- **Exact fix:**
  1. In `(a)`: clarify $c_{V,\tau}^* J_{p^+_\tau,p^-_\tau} c_{V,\tau}=G_{V,\tau}$, note $E(\iota(g_1,g_2),s;\varphi)$ denotes the meromorphic continuation off $\re s>\mathsf n/2$, and remove "(in the right-domain sense)" from `(iii)`.
  2. In `(b)`: separate into `(i)` definite unfolding (`Unfold0`, allowing totally definite *hermitian or skew-hermitian* $Y$ of uniform signature) and `(ii)` Schwartz--Bruhat seesaw compatibility (`dblW`, for any dual pair $(X,W)$ over $E/F$ as in \cref{res:P4.S1.R03}, doubling $W$ with character $\chi_X$, $\Phi_1\boxtimes\overline{\Phi_2}(u_1,u_2)=\Phi_1(u_1)\overline{\Phi_2(u_2)}$, and $\chi_X(\det h_2)^{-1}\theta_{\mathrm{sum}}(\Weil_{\mathrm d}(\iota(h_1,h_2))S(g)(\Phi_1\boxtimes\overline{\Phi_2}))=\vartheta_{\Weil}(g,h_1;\Phi_1)\overline{\vartheta_{\Weil}(g,h_2;\Phi_2)}$ plus $\Weil_{\mathrm d}$ action formula).

---

### Unit 3: `P4.S3.R13b` (`P4_S3_b.tex:205-238`)
- **Verdict:** **blocker** (statement **WRONG** — raw Lean identifier in statement + leaked `\delta` + spurious `2\notin\fp_v$ + false `integral at v`).
- **Lean evidence:**
  - `GlobalTheory.Published.UnramifiedDoublingGL` (`PairwiseDisjointCell.lean:314-325`) vs `unramifiedDoublingGL` (`IsCommensuratedKO.lean:125-162`): existential `s₀ ∈ ℝ`, $\GL_{\mathsf a}(k)$ over characteristic-$0$ local field $k$, $\chi=1$, $\omega(1)=1$, `HasSatake`, for all $\mathsf a\in\N$.
  - `GlobalTheory.Core.Rk.IP.LocalZetaOn`, `ParamBoundOn`, `IsSphSecAt`, `IsSphCoef` (`IntegrandSZero.lean:114-151`), `localZetaOn_split` (`UnramifiedDoublingIntegralSplitPlaceAdelic.lean:35-102`), `paramBound_split` (`SphericalParameterBoundSplitPlace.lean:118-127`), `localZetaOn_inert` (`UnramifiedDoublingIntegralInertAdelic.lean:54-118`): allow $\mathsf a\in\N$, require no `admissible smooth` assumption in `IsSphCoef`, and require **no** $2\notin\fp_v$ in `localZetaOn_inert` (`IsCMUnram` suffices).
  - `GlobalTheory.IndefiniteRowSideFullHecke.SphericalSectionVariables.UnramDoublingInert` (`GaussianBinomialClosedForm.lean:24-66`, `StatementF.lean:14-20`): holds for arbitrary complete non-archimedean discretely valued $L$ with unramified involution $(\varpi,\sigma,q)$ ($q\ge 2$, NO oddness hypothesis), all $\mathsf a\in\N$ (explicitly giving $\int = 1$ when $\mathsf a\le 1$, and `closedForm` / `stdL / dFac` on `Domain`).
  - `GlobalTheory.ThK.Dbl.EulerProd` & `LocUnr` (`HodgeTateFromSandwich.lean:37-85`, `EulerProd.lean:175-226`, `LocUnrSplit.lean:123-306`, `LocUnrInert.lean:206-241`): `EulerProd` requires $\phi(h_v g)=\phi_v(h_v)\phi(g)$ only for `OffAt v g` ($g_v=1$), NOT for all $v$-integral $g$; `LocUnr` gives the $c_v\equiv 1$, $\chi|_{\A_F^\times}=1$, $\re z>\mathsf a/2$ local integral formula.
- **Exact fix:**
  1. Allow $\mathsf a\in\N$ throughout and replace "admissible smooth representation" with "$\C$-linear representation $(\rho,V)$ of $\U(A)(F_v)$ with a $\operatorname{Stab}(L_{A,v})$-fixed eigenvector of Satake parameter $\mathbf p(w)$ ($w\mid v$) and $\operatorname{Stab}(L_{A,v})$-invariant functional $\ell(\rho(\cdot)v_0)$".
  2. In `(a)`: remove the parenthetical leaked $-\log_{N(v)}\delta-\mathsf a/2$ remark from `LocalZetaOn` and state `UnramifiedDoublingGL` as its own clean sub-assertion with existential $s_0\in\R$.
  3. In `(b)`: remove `and 2\notin\fp_v`, replace the raw Lean identifier (`UnramDoublingInert`) with the complete mathematical statement of `UnramDoublingInert` (including arbitrary $q\ge 2$ and both the `Domain` closed form / `stdL / dFac` identity and the unconditional $\mathsf a\le 1$ value $1$). Also remove "odd" from line 235 in the proof.
  4. In `(c)`: replace `whenever g is integral at v` with `whenever g\in\U(A)(\A_F) has v-component g_v=1` (identifying $\U(A)(F_v)$ with $v$-supported elements of $\U(A)(\A_F)$), and add the explicit `LocUnr` local unramified identity for $\chi|_{\A_F^\times}=1$, $c_v\equiv 1$, and $\re z>\mathsf a/2$ (and `B.IsGood`).

---

### Unit 4: `P4.S3.R13c` (`P4_S3_b.tex:243-293`)
- **Verdict:** **major** (statement **WRONG**, plus C.1 clashes in proof).
- **Lean evidence:**
  - `WittDecompProjAnisotropicAnisotropicEmbedding.lean:393-428`: `nB_jY` sends $e'\mapsto e' - i_0 G_{S_0}^{-1}\beta^* - \tfrac12 e\beta G_{S_0}^{-1}\beta^*$.
  - `FlagUnipotentFourierJacobiGroupStructure.lean:245-256`, `FlagSubgroupsClosedNormalCocompact.lean:295-396`, `FourierJacobiBesselGroupsClosedHaarProduct.lean:20-42`, `SemidirectHaarMeasureFundamentalDomain.lean:120-266`, `DiscreteSubgroupCountableAndExistsStrictFundamen.lean:1-102`, `IntegralQuotientEqMeanIntermediateSubgroup.lean:1-67`, `FubiniCompactQuotient.lean:1-50`, `UnfoldingBasePointFourierJacobiGroup.lean:1-86`, `FourierJacobiInvariantFunctionIntegrable.lean:1-87`, `FlagUnipotentAnisotropicProjectionEqOne.lean:150-167`, `MapConjSmallerUnitaryFlagUnipotentHaar.lean:1-59`, `ExistsHeightLeTwoMulQuotHeight.lean:160-190`: all parts `(a)`--`(e)` match after fixing $n_B(\beta)$.
  - C.1 clashes: `g_u` (`u`), `k_N` (`k`), `j_0` (`j`).
- **Exact fix:**
  1. Line 249: fix $n_B(\beta)$ to "adds $e\beta$ on $i_0$ and $-i_0 G_{S_0}^{-1}\beta^* - \tfrac12 e\beta G_{S_0}^{-1}\beta^*$ on $e'$", and replace `Let (F,E) be a CM datum` on line 244 with `Assume the setting above.`.
  2. Rename `g_u -> g_U` (lines 249, 259, 272), `k_N -> \varkappa_N` (line 272), `j_0 -> \iota_0` and `p_0 -> \pi_0` (line 274).

---

### Unit 5: `P4.S3.R14` (`P4_S3_b.tex:298-379`)
- **Verdict:** **minor** (statement **DEVIATION**, plus minor proof clarity).
- **Lean evidence:**
  - `PositivityTheory.Rg.Rsw.ResCore` (`HasLevel.lean:16-33`), `MapsExist.lean:18-68`, `LResCore.lean:1-137`, `ResCore.lean:1-64`, `LCutLow.lean:1-100`, `LIdemEx.lean:50-105`, `LGoodEv.lean:18-69`.
  - Notice `ResCore` quantifies over any `ψ` with `IsCharAF D.host.F ψ`, and `IsCont` equates `E z g = d.eval z * eisS (fam H φ s₀ z) g` for `σ < z.re` using Lean `cosetSum` (`tsum`, equal to $0$ when not unconditionally summable).
  - Step 1 line 331 writes "an idempotent supported on $S\cup\Sigma$" for `eS S = ((1, indS S) : AF F) ⊗ₜ 1` (`LIdemEx.lean:56`), which is the adele-ring characteristic idempotent $(1_\infty,\mathbf 1_S)\in\A_E$ expressing triviality of $\Phi$ off $S$.
- **Exact fix:**
  1. In the statement of `R14`: explicitly let $\mathbf e'\colon\A_F/F\to S^1$ be any non-trivial continuous unitary additive character (instead of fixing sign $-1$), and explicitly state that $E_{\mathrm{std}}(g,z;\phi_z)$ on $\re z>\sigma_1$ denotes the coset sum over $P_{\mathrm{std}}(F)\backslash G_{\mathrm{std},\mathsf n}(F)$, evaluated as $0$ where it is not unconditionally summable. Also put `PositivityTheory.Rg.Rsw.resCore` first on `\Lean` (matching `results_part4.jsonl`).
  2. In proof Step 1 (`line 331`): clarify `the adele-ring idempotent e_S=(1_\infty,\mathbf 1_S)\in\A_E supported on \Sigma\cup S`.
