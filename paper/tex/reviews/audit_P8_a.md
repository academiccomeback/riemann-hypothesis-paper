# Statement audit, batch P8_a

Files:
- `E:/Riemann Hypothesis/paper/tex/sections/P8_S2_a.tex` (Part VIII, Section 2, chunk 1 of 2: units `P8.S2.R01`, `P8.S2.R04`, `P8.S2.R05`; edited, CRLF)
- `E:/Riemann Hypothesis/paper/tex/sections/P8_S2_b.tex` (Part VIII, Section 2, chunk 2 of 2: unit `P8.S2.R06`, excluding `res:P8.S2.R06.Ledger`; edited, CRLF)
- `E:/Riemann Hypothesis/paper/tex/sections/P8_S3_a.tex` (Part VIII, Section 3, chunk 1 of 3: units `P8.S3.R01` and `P8.S3.R05`; edited, LF)

Method: Every numbered result (`\label{res:<id>}`, excluding `res:P8.S2.R06.Ledger`) was compared against the first root on its `\Lean` line (`analysis/rhq.py sig/src` and direct inspection under `lean-archive/lean/src`) and the underlying Lean structures and definitions, checking quantifier ranges, totality conventions (`x/0 = 0`, `0^0 = 1`, `Real.sqrt` on negative reals, `ENNReal.toReal` on `⊤`, `finrank = 0`), edge cases (`k = 0`, `\mathsf K = 0`, empty sets), fixed-letter reuse (`blueprint.md` C.1), and proof consistency.

Totals: **26** numbered results audited (`10` in `P8_S2_a.tex`, `1` in `P8_S2_b.tex`, `15` in `P8_S3_a.tex`); **14 EXACT** (including **3** printed in a stronger or more explicit form covered by their proofs); **12 DEVIATION** (`P8.S2.R04.L1`, `P8.S2.R04.L3`, `P8.S2.R04.L4`, `P8.S2.R04.L6`, `P8.S2.R04`, `P8.S2.R05`, `P8.S2.R06`, `P8.S3.R05.D1`, `P8.S3.R05.L4`, `P8.S3.R05.L5`, `P8.S3.R05.L6`, `P8.S3.R05`); **0 WRONG**; **7** numbered result statements corrected (`P8.S2.R04.L1`, `P8.S2.R04.L3`, `P8.S2.R04.L4`, `P8.S2.R04.L6`, `P8.S2.R04`, `P8.S2.R06`, `P8.S3.R05.D1`), plus standing-data clause `(Y5)` in `P8_S2_a.tex` and `rem:P8S3-thmA-route` in `P8_S3_a.tex` (as well as proofs matching the renamed local letters). **0** results need proof repair (`needs_proof_repair: []`). All three edited `.tex` files recompile cleanly with `0` undefined control sequences and `0` multiply defined labels, and preserve their original line endings (`CRLF` in `P8_S2_a.tex` and `P8_S2_b.tex`, `LF` in `P8_S3_a.tex`), labels, `\Origin` marks, and `\Lean` lines.

## Summary table

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P8.S2.R01 | `Formalism.FourierDecayAlt.PB.FourParts` | EXACT | Combines `FourParts` and `SplitSum` (`StatementPB.lean:113-124`) for abstract `Terms` (applied to `\mathcal X_{u,u'}`). (Standing `(Y5)` had no reading for `\mu_{N,u}(\mathrm{FN}_u)=\infty` or `\dim V_{\pi_u}=0`.) | Statement unchanged; `(Y5)` (`P8_S2_a.tex:25`) clarified with `$c_0(u)=0$` convention matching `c0X` |
| P8.S2.R04.L1 | `Formalism.L2.SG.TermOp.Vanish.NilradicalConjLevel` | DEVIATION | Fault (d): reused C.1 fixed rank letter $k$ (`P` has ranks $(k,m,t)$) in `k \in K_2`; content matches `NilradicalConjLevel` + `nlam_srat` + `psiProd_holds` | Renamed $k \to \kappa'$ in `P8_S2_a.tex:93` |
| P8.S2.R04.L2 | `fold_l2_bound_c` | EXACT | Combines `PoincareSeriesInner` (`PoincareSeriesSquareIntegrable.lean:63-82`, giving (i) and (ii)) and `DCSingle` (`KExpCut.lean:594-607`, giving (iii)) | none |
| P8.S2.R04.L3 | `Formalism.L2.SG.Pf.Slab.SlabCover` | DEVIATION | Fault (d): `(iii)` and its proof (plus `P8.S2.R04` Step 2) reused C.1 fixed letter $f$ (`[E^+:\Q]`, active in `G_f,\mu_f`) for the test function on `G(\A)`; content combines `SlabCover`, `SlabFD`, and `setIntegral_slab` (`NeatKu` of `SlabCoverC` is discharged by `NeatKu_holds`) | Renamed $f \to \mathsf f$ in `(iii)` (`L131, L133`), `L3(iii)` proof (`L146`), and `R04` Step 2 (`L254, L256`) |
| P8.S2.R04.L4 | `Formalism.L2.SG.Pf.RegroupPf.SupportReindex` | DEVIATION | Missing hypothesis in `(i)`: standing data assume only level conditions and `(Y1)`--`(Y5)`, not `\mathrm{ph}\in L^1(\mu_\infty)` or `P6.S6.R43e`(b), whereas `\Pu{u'}` requires `P6.S6.R43f`, `L4`(i)'s proof cites `P6.S6.R43f`(i), and `SupportReindexC` assumes `Hyps X Y u u'` (`FoldOK` and `InHH`); `(ii)`--`(iv)` match unconditionally | Added `\mathrm{ph}\in L^1(\mu_\infty)` and `P6.S6.R43e`(b) to `(i)` (`L154`) |
| P8.S2.R04.L5 | `Formalism.L2.SG.Pf.RegroupPf.orbit_unfold` | EXACT | Combines `OrbitUnfold` + `TermVal` (`RegroupPf.lean:69-93`) via `orbit_unfold` (`RegroupPfUnfold.lean:39-51`), with explicit `\varsigma\mu_f(K_2)\ne 0` guard; `PhProps` `(a),(b)` hold from level conditions by `phProps_closed` | none |
| P8.S2.R04.L6 | `Formalism.L2.SG.Pf.fundExistsC_holds` | DEVIATION | Fault (d) consistency: `(iv)` and its proof wrote `k_i, k_1, k_2` (`k_i = a_\varrho^{-1}\gamma_{i,f}a_{\varrho'}`), colliding with C.1 rank $k$ (`R04`(iii) even printed `\chi_2(k)O`); `(i)`--`(iv)` match `FundExistsC`, `OOLintSum`, `ChiTrivialC`+`OOFundIndep`, and `AmpWellDef` | Renamed `k_i, k_1, k_2 \to \kappa_i, \kappa_1, \kappa_2` in `(iv)` (`L210`) and its proof (`L219`) |
| P8.S2.R04 | `Formalism.L2.SG.Closed.KExpansionC_holds` | DEVIATION | Fault (d): `(iii)` printed bare C.1 rank letter $k$ in `\chi_2(k)O` and `\chi_N(k)O` instead of `\kappa`; `(i)`--`(v)` match `KExpansionC` and its component predicates, with `LevelSubgroupNormalized` derived from `AutKCompact_holds` | Renamed $k \to \kappa$ in `(iii)` (`L229`) |
| P8.S2.R05.L1 | `Formalism.L2.SG.TermOp.Vanish.AvgCore` | EXACT | Matches `AvgCore` (`Vanish.lean:441-451`); restricts `\mathsf V` to a Banach space as used in the Weil-formula proof (`CompleteSpace` is stronger than `[NormedAddCommGroup]`) | none |
| P8.S2.R05 | `Formalism.L2.SG.Closed.KppOffC_holds` | DEVIATION | Fault (c): 1st Lean root `KppOffC_holds : KppOffC` proves only `(c)` under `KTwoHypotheses`/`ConcTie`, whereas the theorem collects `(a)` (`LemmaV`), `(b)` (`idDegenerate_tO`, `IdCellDiag`, `IdCellOff`), unbundled stronger `(c)` (already explained in `rem:P8.S2.R05.form`), and stronger `(d)` (`corankPos_tO` without `G(\mathfrak t')\ne 0`) | none (kept; already documented in `rem:P8.S2.R05.form`) |
| P8.S2.R06 | `Formalism.L2.SG.Closed.TermsGGBound_holds` | DEVIATION | Fault (d): `(N1)`, `(N3)`, and proof Steps 3--4 reused C.1 fixed letter $b$ (`b = e^{L_x}`) for elements `b \in \mathsf A(\Lambda), b' \in \mathsf A'(\Lambda')`. (Also `TermsGGBound` packages `(vi)` `GGMatrixBound` onto `Terms`, while `(i)`--`(vii)` combine the roots on `\Lean`.) | Renamed `b \to \mathfrak b`, `b' \to \mathfrak b'` in `(N1)` (`L45`), `(N3)` (`L47, L49`), and Steps 3--4 (`L134, L136`) |
| P8.S3.R01.D1 | `Formalism.FourierDecayAlt.PB.Terms` | EXACT | Matches `Terms` (`StatementPB.lean:15-38`) and attached definitions (`:45-80`), with completeness of `\mathcal H_1` (`PairBoundAbstract`) and non-convergent `K_S = 0` convention stated | none |
| P8.S3.R01 | `Formalism.FourierDecayAlt.PB.PairBoundAbstract` | EXACT | `(a)` matches `PairBoundAbstract` (`StatementPB.lean:171-179`, including `\sqrt y := 0` for `y<0`); `(b)` matches `PairBound` and `SizeNumbers` (`:215-234`) | none |
| P8.S3.R05.D1 | `Formalism.FourierDecayAlt.TB.Pt` | DEVIATION | Fault (a) in `(P5)`: stated `\rho_v/0 = 0` for `\mathfrak m_\rho(l)`, omitting `0^0 = 1` (needed when `\mathsf K = 0` in `(P4)`/`L3`/`L5`/`L7`/`(A12)`) and `x/0 = 0` for `\varpi(w) = 0` in `N^0, N, Q` (needed in `(P5)` and `L9`). Unused `D.Th` field is omitted from `(P4)`. | Added both totality conventions (quotients with denominator `0` equal `0`, and `0^0=1`) in `(P5)` (`L156`) |
| P8.S3.R05.L1 | `...PositiveSemidefinitePullback.Nst_nonneg` | EXACT | Combines `Nst_nonneg`, `Nst_mono`, `baseGram_nonneg`, `sum_baseGram_le`, `mean_dom`, and `B1.majorantPSD` | none |
| P8.S3.R05.L2 | `Formalism.FourierDecayAlt.TB.SplitBySize` | EXACT | Matches `SplitBySize` (`StatementTB.lean:220-223`), explicitly noting `\mathfrak S_{\eta,i,w}(\mathcal X_{i,s}) \ge 0` proved inside `splitByLastSize` | none |
| P8.S3.R05.L3 | `Formalism.FourierDecayAlt.TB.SchurStep` | EXACT (stronger) | Drops unused `D.Th` PSD in `D.KernelPSD` (`StatementTB.lean:133, 225-231`); covered by printed proof and `schurRecursion_true` | none |
| P8.S3.R05.L4 | `Formalism.FourierDecayAlt.TB.DiagStep` | DEVIATION | Fault (c): `TB.DiagStep` (`StatementTB.lean:233-238`) assumes `D.KernelPSD` (`D.Th`), `D.ThetaDomination`, and arbitrary covering `R : Finset E`, whereas printed `L4` states the direct-route `(A7)` form with fixed `T,\mathbb T` and `Z_0 \subseteq \Sigma_{i-s+1,s}` consumed by `L7` | Statement kept for `L7`; expanded `rem:P8S3-thmA-route` (`L437`) to document `L4`--`L6` explicitly |
| P8.S3.R05.L5 | `Formalism.FourierDecayAlt.TB.OneStep` | DEVIATION | Fault (c): `TB.OneStep` (`StatementTB.lean:240-249`) assumes `D.KernelPSD`, `D.ThetaDomination` (`D.Th`), and arbitrary separated `R : Finset E`, whereas printed `L5` states the direct-route `(A7)` form with `Z_0 \subseteq \Sigma_{i,1}` consumed by `L7` | Statement kept for `L7`; documented in `rem:P8S3-thmA-route` (`L437`) |
| P8.S3.R05.L6 | `Formalism.FourierDecayAlt.TB.MultiStep` | DEVIATION | Fault (c): `TB.MultiStep` (`StatementTB.lean:251-260`) assumes `D.KernelPSD`, `D.ThetaDomination` (`D.Th`), and arbitrary separated `R : Finset E`, whereas printed `L6` states the direct-route `(A7)` form with `Z_0 \subseteq \Sigma_{i-s+1,s}` consumed by `L7` | Statement kept for `L7`; documented in `rem:P8S3-thmA-route` (`L437`) |
| P8.S3.R05.L7 | `Formalism.FourierDecayAlt.TC.OneLevelAfter` | EXACT | Matches `TC.OneLevelAfter` (`StatementTC.lean:72-84`) for fixed tower `T` and `(∃ Th, DomMin D T Th)` | none |
| P8.S3.R05.L8 | `Formalism.FourierDecayAlt.RecursionText` | EXACT (stronger) | Explicitly prints `C = e^9` proved in `RecText.recT` (`RecText.lean:18-19`) and drops unused `e_0\ge 0` and `i > \mathsf r+1` constraints | none |
| P8.S3.R05.L9 | `Formalism.FourierDecayAlt.TB.LimitStep` | EXACT (stronger) | Drops unused `D.GramPSD` and `D.KernelPSD` in `LimitStep` (`StatementTB.lean:275-282`; unused in `FinitePointSets.limitStep` and printed proof) | none |
| P8.S3.R05 | `...HilbertSchmidtNorm.globalCores` | DEVIATION | Fault (c): 1st Lean root `globalCores` (`SecondDerivativeHolds.lean:47-74`) is a 27-conjunct bundle `PB.GlobalCores`, whereas printed theorem is conjunct 1 (`TC.TheoremAAfter`) with explicit constants `C_{\mathrm{rec}},\Theta_0` from `theoremAAfterOfSteps` / `recT`, already documented in `\Lean`, `rem:P8S3-thmA-route`, and `rem:P8.S3.R05.ledger` | none (kept; already documented) |
| P8.S3.R05.C1 | `Formalism.FourierDecayAlt.TC.RecursionWithDens` | EXACT | Combines `RecursionWithDens`, `ProductOfEMax`, `RecHypScaleTop` (`StatementTC.lean:235-257, 280-292`) with premises discharged by `TheoremAAfter`, `domScaleTop`, `t_SumBoundMax` | none |
| P8.S3.R05.L10 | `Formalism.FourierDecayAlt.TC.DensSum` | EXACT | Combines `DensSum`, `DensLeTwo`, `DensSize`, `DensChain` (`StatementTC.lean:239-243, 307-319`) | none |

---

## Details and Lean evidence for every DEVIATION (plus standing-data and strengthening notes)

### Standing data `(Y5)` in `P8_S2_a.tex` (totality convention clarification)
- **Lean evidence**: `Formalism.L2.SG.PoincareInHH.PoincareSetting.c0X` (`Formalism/LocalToGlobal/SiegelLatticeTheory/HaarTransversals/PoincareInHH.lean:257-258`):
  ```lean
  def c0X (FdN : Set X.B.I.Ginf) : ℝ :=
    X.volK2 * (X.muN u FdN).toReal * (X.muH u Set.univ).toReal / (Module.finrank ℂ (X.Vpi u) : ℝ)
  ```
  Here `(X.muN u FdN).toReal = 0` when `X.muN u FdN = ⊤`, and dividing by `finrank = 0` yields `0`. While `(O7)` already stated `\varsigma = 0` when `c_0(u)c_0(u') \le 0`, `(Y5)` had no reading for `\mu_{N,u}(\mathrm{FN}_u) = \infty` or `\dim V_{\pi_u} = 0`.
- **Change**: Added `\textup{(}with the Lean convention $c_0(u)=0$ when $\mu_{N,u}(\mathrm{FN}_u)=\infty$ or $\dim V_{\pi_u}=0$\textup{)}` at `P8_S2_a.tex:25`.

### `P8.S2.R04.L1` (DEVIATION, fault (d); corrected)
- **Lean evidence**: `Formalism.L2.SG.TermOp.Vanish.NilradicalConjLevel` (`Formalism/LocalToGlobal/SiegelLatticeTheory/ClosedLocalOrbits/GaugeLatticeShifts/Vanish.lean:332-343`):
  ```lean
  def NilradicalConjLevel : Prop :=
    ∀ (D : D7) (X : HidaSetting D) (Y : Full X) (u : D.what₂.Word) (ρ : (Y.cs u).Cl) (x : X.B.I.GA)
      (n : (VS D).V ≃ₗ[D.host.E] (VS D).V), n ∈ NLam ((Y.cs u).lamOf ρ) (lf D (X.Fu u)) → RatLink X x n →
      (((Y.cs u).h ρ : X.B.I.Gf) * X.xu u)⁻¹ * x.2 * (((Y.cs u).h ρ : X.B.I.Gf) * X.xu u) ∈ X.K2 ∧
      X.chi2 ((((Y.cs u).h ρ : X.B.I.Gf) * X.xu u)⁻¹ * x.2 * (((Y.cs u).h ρ : X.B.I.Gf) * X.xu u)) =
        X.psiFinU u x.2 ∧
      ∀ k ∈ X.K2,
        chiN X ((((Y.cs u).h ρ : X.B.I.Gf) * X.xu u)⁻¹ * x.2 * (((Y.cs u).h ρ : X.B.I.Gf) * X.xu u) * k) =
            X.psiFinU u x.2 * chiN X k ∧
        chiN X (k * ((((Y.cs u).h ρ : X.B.I.Gf) * X.xu u)⁻¹ * x.2 * (((Y.cs u).h ρ : X.B.I.Gf) * X.xu u))) =
            chiN X k * X.psiFinU u x.2
  ```
  Plus `RegroupPf.nlam_srat` (`RegroupPfOrbitAlg.lean:54-62`) for `n ∈ Srat X u` and `Pf.psiProd_holds : PsiProd X u` (`HermitianETransportInvariant.lean:1881-1882`; `PsiProd` in `InHHAlg.lean:580-583`, cited in the proof).
- **What differed**: In `P8_S2_a.tex:93`, the universally quantified element of `K_2` was named `k`, reusing C.1 fixed rank letter `k` (`P` has ranks `(k,m,t)` in `P8_S2_a.tex:11`, and `k` appears in `(O4)` and `(O8)`).
- **Change**: Renamed `k \in K_2` to `\kappa' \in K_2` (`\chi_N(\kappa\kappa') = \psi_{u,f}(n_f)\chi_N(\kappa') = \chi_N(\kappa'\kappa) for \kappa'\in K_2`). Proof does not refer to `\kappa'` by symbol.

### `P8.S2.R04.L3` (DEVIATION, fault (d); corrected)
- **Lean evidence**: `Formalism.L2.SG.Pf.Slab.SlabCover` (`DoubleCosetSingleUnfolding.lean:280-283`), `SlabCoverC` (`:293-298`), `SlabFD` (`KExpCut.lean:631-637`), and `setIntegral_slab` (`KExpCut.lean:568-592`). Notice `(iii)` omits `NeatKu X u Y.hK`, which `SlabCoverC_holds` supplies via `NeatKu_holds` (already recorded in the proof and `rem:P8.S2.R04.ledger`(1)); under the level conditions `0 < \mu_f(K_2) < \infty`, so `(μf K2).toReal = \mu_f(K_2)`.
- **What differed**: Clause `(iii)` (`P8_S2_a.tex:131-133`), its proof (`L146`), and `P8.S2.R04` Step 2 (`L254-256`) used bare italic `f` for the test function `G(\A) \to \C`, colliding with C.1 fixed letter `f` (`[E^+:\Q]`, active alongside finite-adelic subscript `f` on the same lines).
- **Change**: Renamed the test function `f` to `\mathsf f` in `(iii)` (`L131, L133`), `L3`(iii) proof (`L146`), and `R04` Step 2 (`L254, L256`).

### `P8.S2.R04.L4` (DEVIATION, missing hypothesis in `(i)`; corrected)
- **Lean evidence**: `Formalism.L2.SG.Pf.RegroupPf.SupportReindex` (`RegroupPf.lean:52-57`) and `SupportReindexC` (`RegroupPf.lean:612-614`, proved by `supportReindexC_of` at `RegroupPf.lean:656-664`):
  ```lean
  def SupportReindex (hK : X.LevelSubgroupCharacter) (Dt' : Set X.B.I.GA) : Prop :=
    ∀ (T' : Cu X u' hK) (ρ : cs.Cl) (y : X.B.I.Ginf),
      (∑' δ : Dt', Ph X u' hK T' ((δ : X.B.I.GA) * (y, aC cs ρ))) =
          ∑ ρ', ∑' c : ColCl cs cs' ρ ρ', Ph X u' hK T' ((ColCl.pt cs cs' c)⁻¹ * (y, aC cs ρ)) ∧
        (∑' δ : Dt', ‖Ph X u' hK T' ((δ : X.B.I.GA) * (y, aC cs ρ))‖ₑ) =
          ∑ ρ', ∑' c : ColCl cs cs' ρ ρ', ‖Ph X u' hK T' ((ColCl.pt cs cs' c)⁻¹ * (y, aC cs ρ))‖ₑ

  def SupportReindexC : Prop :=
    ∀ (D : D7) (X : Formalism.L2.SG.HidaSetting.HidaSetting D) (Y : Full X) (u u' : D.what₂.Word),
      Hyps X Y u u' → SupportReindex (Y.cs u) (Y.cs u') Y.hK (Y.Dt u')
  ```
  Here `Hyps X Y u u'` (`RegroupPf.lean:602-610`) includes `FoldOK X u Y.hK`, `FoldOK X u' Y.hK`, `InHH X u Y.hK`, `InHH X u' Y.hK`, which require `\mathrm{ph}\in L^1(\mu_\infty)` and `WuDecay` (`P6.S6.R43e`(b)); `supportReindex_of` (`RegroupPf.lean:273`) explicitly consumes `hsum : ∀ T' x, Summable (‖Ph ...‖)` from `InHH`.
- **What differed**: Standing hypotheses of `P8_S2_a.tex` assume only the level conditions and `(Y1)`--`(Y5)`, without `\mathrm{ph}\in L^1(\mu_\infty)` or `P6.S6.R43e`(b)`. Without them, `P6.S6.R43f` does not define `\Pu{u'}` and `L4`(i)'s proof (`L166`) cannot invoke `P6.S6.R43f`(i) for absolute convergence.
- **Change**: Added `Assume also that $\mathrm{ph}\in L^1(\mu_\infty)$ and that the conclusion \textup{(b)} of \cref{res:P6.S6.R43e} holds for $X$.` at the start of `(i)` (`L154`). Parts `(ii)`--`(iv)` remain unconditional under the standing data. (In `P8.S2.R04` Step 3, both added hypotheses are already in force.)

### `P8.S2.R04.L6` and `P8.S2.R04` (DEVIATION, fault (d); corrected)
- **Lean evidence**: `AmpWellDef` (`TermOpStmt.lean:56-75`) and `KExpansionC_holds : KExpansionC` (`UnipotentInLevelSubgroup.lean:63-66`, `PoincareConstantEq.lean:118-128`), `KExpansion` (`TermOpStmt.lean:23-27`).
- **What differed**: `P8.S2.R04`(iii) (`P8_S2_a.tex:229`) wrote bare C.1 rank letter `k` in `the twisted operators \chi_2(k)O and \chi_N(k)O of (O7), (O8)` (whereas `(O7)` and `(O8)` write `\kappa` or `k_{\mathfrak t}(\varrho,\varrho')`), and `P8.S2.R04.L6`(iv) (`L210`, proof `L219`) wrote `k_i = a_\varrho^{-1}\gamma_{i,f}a_{\varrho'}`.
- **Change**: Renamed `k \to \kappa` in `P8.S2.R04`(iii) (`L229`) and `k_i, k_1, k_2 \to \kappa_i, \kappa_1, \kappa_2` in `L6`(iv) (`L210`) and its proof (`L219`).

### `P8.S2.R05` (DEVIATION, fault (c); kept, already documented)
- **Lean evidence**: First root `Formalism.L2.SG.Closed.KppOffC_holds : KppOffC` (`ClosedVolumeStatements/FullExistsTiedHolds.lean:36-41`), where `KppOffC` (`RowsConc.lean:67-71`) proves `KppTermZero (Y.tO u u')` under `KTwoHypotheses D large_2 ...`, `ConcTie X Y`, and `u ≠ u'`. The remaining parts come from `LemmaVC_holds` (`LemmaV` in `TermOpStmt.lean:35-36`), `idDegenerate_tO` (`SatGram.lean:445-455`), `IdCellDiagC_holds` (`IdCellDiag` in `TermOpStmt.lean:163-166`), `idCellOffC_holds_of_vol` (`IdCellOff` in `TermOpStmt.lean:79-81`), and `corankPos_tO` (`SatGram.lean:431-444`, stronger form omitting `G(\mathfrak t')\ne 0`).
- **Disposition**: Kept unchanged; `rem:P8.S2.R05.form` (`P8_S2_a.tex:322-324`) already explains that the formal statement of `(c)` quantifies over the size constants and `ConcTie` and that the printed unbundled `(c)` matches what `kppOffC_of_steps0` proves.

### `P8.S2.R06` (DEVIATION, fault (d) — plus multi-root structure; corrected)
- **Lean evidence**: First root `Formalism.L2.SG.Closed.TermsGGBound_holds : Formalism.L2.SG.GGMirabolic.TermsGGBound` (`ClosedVolumeStatements/GenericRatioOfBoundHolds.lean:77-78`, `GGMirabolic.lean:122-134`), proved from `GGMatrixBound_holds : GGMatrixBound` (`GGMirabolic.lean:106-118`) via `termsGGBound_of_matrix` (`GGMirabolic.lean:136-144`):
  - Claim `(vi)` corresponds to `GGMatrixBound` (`(Γ_X)` PSD and `(P_g Γ_1 • 1 - Γ_X)` PSD), while `TermsGGBound` packages the second matrix bound onto an arbitrary `PB.Terms` whose `GG` matches `\Gamma_{\mathcal X}`.
  - Claim `(i)` corresponds to `normExpansionOn_tOf` / `NormExpSat` (`NormCut.lean:202-282`) with hypotheses `ColFree` (`:132-137`), `ColPhase` (`:124-128`), `ChiNIndep` (`TermOpStmt.lean:48-52`), and `SatGram` (`NormCut.lean:141-153`).
  - Claims `(ii)`, `(iii)`, `(iv)`, `(v)`, `(vii)` match `GG_diag` + `ggBound` (`TermOpStmt.lean:101-147`), `rowOrth` (`TermOpStmt.lean:83-99`), `level_char_eq_mul` (`TermOp.lean:187-190`), `gamma_numeric_bound` / `GGNumeric` (`StatementPB.lean:130-131`), and `NormSqBoundOfEqualIota` (`StatementPB.lean:133-137`).
- **What differed**: In `(N1)` (`P8_S2_b.tex:45`), `(N3)` (`L47, L49`), and Steps 3--4 of the proof (`L134, L136`), C.1 fixed letter `b` (`b = e^{L_x}`) was reused for elements `b \in \mathsf A(\Lambda)` and `b' \in \mathsf A'(\Lambda')`.
- **Change**: Renamed `b \to \mathfrak b` and `b' \to \mathfrak b'` in `(N1)` (`L45`), `(N3)` (`L47, L49`), and proof Steps 3--4 (`L134, L136`). Verified no clash with `\mathrm{b}(\Lambda)` of `(B)`. (Checked `k = 0` and `\mathcal V = \emptyset` edge cases: empty sums/products evaluate to `0` and `1` and `1 \in GL_0(\F_v)` matches Lean.)

### `P8.S3.R05.D1` (DEVIATION, fault (a); corrected)
- **Lean evidence**: `Formalism.FourierDecayAlt.TB.Pt` (`StatementTB.lean:14`), `Data` (`:45-87`), `Data.Q` (`:102`), `Data.Nst` (`:104-105`), `Data.N0` (`:107-108`), and `Data.maj` (`:110`):
  ```lean
  def Q (T : Tower E) (ε : ℝ) (i : ℕ) (w : W) : ℝ := D.Sf ε i w (T.X i) / D.wt w
  def Nst (ε : ℝ) (i s : ℕ) (w : W) (Y : Finset (Pt E)) (κ : Pt E → Pt E → ℂ) (t t' : E) : ℂ :=
    (∑ h ∈ Y, ∑ h' ∈ Y, κ h h' * D.gram ε i w (join h s t) (join h' s t')) / D.wt w
  def N0 (ε : ℝ) (k : ℕ) (w : W) (Y : Finset (Pt E)) (κ : Pt E → Pt E → ℂ) : ℝ :=
    (∑ h ∈ Y, ∑ h' ∈ Y, κ h h' * D.gram ε k w h h').re / D.wt w
  def maj (ρ : Fin D.f → ℝ) (l : E) : ℝ := ∏ v, min 1 ((ρ v / D.av v l) ^ D.K)
  ```
- **What differed**: `(P5)` (`P8_S3_a.tex:156`) stated only `with the convention \rho_v/0=0` for `\mathfrak m_\rho(l)`. In Lean (`(D.K : ℕ)`), `0^0 = 1`, so when `\mathsf K = 0` (allowed in `(P4)`, `(A12)`, `L3`, `L5`, `L7`), `\mathfrak m_\rho(l) = 1` even if `\alpha_v(l) = 0`; moreover `N^0`, `N`, `Q`, and `L9` (`(A4)` is absent in `D1` and `L9`) divide by `\varpi(w)` using Lean's total `x/0 = 0` convention.
- **Change**: Replaced `with the convention \rho_v/0=0` in `P8_S3_a.tex:156` by `with the totality conventions that any quotient with denominator $0$ equals $0$ \textup{(}in particular when $\varpi(w)=0$ or $\alpha_v(l)=0$\textup{)} and $0^0=1$ \textup{(}so $\mathfrak m_\rho(l)=1$ when $\mathsf K=0$\textup{)}`.

### `P8.S3.R05.L4`, `P8.S3.R05.L5`, `P8.S3.R05.L6` (DEVIATION, fault (c); kept & remark expanded)
- **Lean evidence**: First roots in `Formalism/HermitianCurvature/StatementTB.lean`:
  - `TB.DiagStep` (`:233-238`): assumes `D.GramPSD → D.KernelPSD → D.WordsPos → D.ThetaDomination`, quantifies over arbitrary `R : Finset E` covering `T.Sg (i - s + 1) s` modulo `D.La (i - s + 1) s`, and bounds `D.Dg` by `D.Th i s t₀`.
  - `TB.OneStep` (`:240-249`): assumes `D.GramPSD → D.KernelPSD → D.WordsPos → D.ThetaDomination → D.EstWave → D.PoissonStep → D.LatticeSums ep`, quantifies over any `D.La i 1`-separated `R : Finset E`, and uses `D.Th i 1 t₀`.
  - `TB.MultiStep` (`:251-260`): assumes `D.GramPSD → D.KernelPSD → D.WordsPos → D.ThetaDomination → D.EstBlock C₄ → 1 ≤ C₄ → (∀ b s, 0 ≤ D.vol b s)`, quantifies over any `D.La (i - s + 1) s`-separated `R : Finset E`, and uses `D.Th i s t₀`.
- **What differed**: Printed `L4`, `L5`, `L6` state the direct-route versions under `(A7)` (fixed tower `T` and majorants `\mathbb T_{i,s,z}`) with `Z_0 \subseteq \Sigma_{i-s+1,s}` consumed directly by the printed proof of `L7` (`TC.OneLevelAfter`), rather than the stronger `TB.ThetaDomination` + `D.Th` + arbitrary `R \subseteq E` statements of `TB.DiagStep/OneStep/MultiStep`. Meanwhile `rem:P8S3-thmA-route` previously mentioned only `L7`.
- **Change**: Kept `L4`--`L6` statements intact so `L7`'s proof remains complete, and expanded `rem:P8S3-thmA-route` (`P8_S3_a.tex:437`) to state explicitly how `L4`--`L6` (as well as `L7`) are stated in the formalization under the stronger domination hypothesis on all finite level-`(i-s)` sets and non-zero `z \in E` with arbitrary covering/separated `Z_0 \subseteq E`.

### `P8.S3.R05` (DEVIATION, fault (c); kept, already documented)
- **Lean evidence**: First Lean root `Formalism.FourierDecayAlt.P.HilbertSchmidtNorm.globalCores : Formalism.FourierDecayAlt.PB.GlobalCores` (`SecondDerivativeHolds.lean:47-74`) is a 27-conjunct tuple whose first conjunct is `Final.tc_theoremAAfter : TC.TheoremAAfter` (`StatementTC.lean:88-98`). `RecursionWithDensities.B2.theoremAAfterOfSteps` (`RecursionWithDensities.lean:822-961`) takes `C₀ = max (3 * C₁) (2 * C₄)` and produces `C = max C₀ CJ`, `C' = max (max C'J (3 * C₁)) 1`; together with `P.K.jointTheoremA` and `RecText.recT` (`RecText.lean:18-19`: `CJ = Real.exp 9`, `C'J = 2 * C₀`), this yields `C_{\mathrm{rec}} = \max\{3C_{\mathrm{lat}}, 2C_{\mathrm{blk}}, e^9\}` and `\Theta_0 = \max\{6C_{\mathrm{lat}}, 4C_{\mathrm{blk}}\}` since `C_{\mathrm{lat}}, C_{\mathrm{blk}} \ge 1`.
- **Disposition**: Kept unchanged; `\Lean` (`(first conjunct)`), `rem:P8S3-thmA-route`, and `rem:P8.S3.R05.ledger` (`P8_S3_a.tex:475-486`) already document both the 27-conjunct split (`R05`, `C1`, `L10`, and conjuncts 10--27) and the explicit constants.

---

## Recompilation and line-ending verification

Backups of originals before edits: `E:/Riemann Hypothesis/paper/tex/build/scratch_audit_P8_a/orig/`.

Line endings and structural preservation (`verify_edits.py`):
- `P8_S2_a.tex`: `LF/CRLF = 329/329` (matches orig `329/329`), labels `13`, `\Origin` `10`, `\Lean` `10` preserved, `em_dash = 0`.
- `P8_S2_b.tex`: `LF/CRLF = 157/157` (matches orig `157/157`), labels `6`, `\Origin` `1`, `\Lean` `1` preserved, `em_dash = 0`.
- `P8_S3_a.tex`: `LF/CRLF = 487/0` (matches orig `487/0`), labels `22`, `\Origin` `15`, `\Lean` `15` preserved, `em_dash = 0`.

Post-final-edit builds (`build_section.py`, all exit code `0`):
- `python -X utf8 "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P8_S2_a.tex" --name P8_S2_a_audit`
  - `OK  P8_S2_a_audit  pages=21`, `undefined references (expected for other sections): 52`, `undefined control sequences: 0`, `multiply defined labels: 0`, `overfull boxes > 10pt: 2 (max 41pt)`.
- `python -X utf8 "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P8_S2_b.tex" --name P8_S2_b_audit`
  - `OK  P8_S2_b_audit  pages=8`, `undefined references (expected for other sections): 8`, `undefined control sequences: 0`, `multiply defined labels: 0`, `overfull boxes > 10pt: 0 (max 5pt)`.
- `python -X utf8 "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P8_S3_a.tex" --name P8_S3_a_audit`
  - `OK  P8_S3_a_audit  pages=20`, `undefined references (expected for other sections): 9`, `undefined control sequences: 0`, `multiply defined labels: 0`, `overfull boxes > 10pt: 0 (max 6pt)`.
