# Statement Audit Report — Batch FA6_03

- **Files audited**:
  - `E:/Riemann Hypothesis/paper/tex/sections/P6_S6_c.tex` (22 scoped results)
  - `E:/Riemann Hypothesis/paper/tex/sections/P6_S6_d.tex` (27 scoped results)
- **Totals**: 49 results audited — **41 EXACT**, **4 DEVIATION**, **4 WRONG**, **0 NOT CHECKED**; **8 statements corrected**; **0 needing proof repair**.
- **Builds verified**:
  - `P6_S6_c_audit`: exit 0, 0 undefined control sequences, 0 multiply defined labels.
  - `P6_S6_d_audit`: exit 0, 0 undefined control sequences, 0 multiply defined labels.

---

## Summary Table

| ID | First Lean Root | Verdict | What Differed (or Stronger Form Note) | What Changed |
|---|---|---|---|---|
| `res:P6.S6.R13` | `GlobalTheory.Unf.JacLev.per` | WRONG | (1) In (c)(W6), "split idempotent $\epsilon$" was undefined, $(g,h)$ were stated to be supported at $\epsilon$ instead of at $\epsilon+\bar\epsilon$ (`SuppAt` uses `e + cA D e`; unitary elements supported at $\epsilon$ alone are $1$, making (W6) vacuous), and $x,y$ were unspecified (`IsDetAt`: $x=\epsilon\det g+1-\epsilon$, $y=\epsilon\det h+1-\epsilon$). (2) In (a), hermitian spaces were defined as $(s,G_S)$ only, omitting signatures and unimodular lattices of `HSp D` (`HSpace`) used in `R15` and `R25`. (3) In (d)–(e), column indices $1,\dots,\rho$ were omitted and sums $\sum_{i<\rho}$, $\sum_i u_{i,i+1}$ collided with Section 6's 0-based convention alongside 1-based $e'_\rho$. | Referenced `\cref{res:P4.S4.R00a}` in (a); defined split idempotents, support at $v$ ($\epsilon+\bar\epsilon$), and $x,y\in\A_E^\times$ in (c)(W6); specified 1-based column/matrix indices $1,\dots,\rho$ and $\sum_{1\le i<\rho}$ in (d)–(e). |
| `res:P6.S6.R13.rem` | *(none; remarks on `Formalism.L2.Theta.NFlag`, `GlobalTheory.MixPer.psiBes`)* | EXACT | Same: `NFlag` subgroup closure equals the set in (e), and Section 6 Bessel periods specialize $\theta=1$. | None. |
| `res:P6.S6.R15` | `GlobalTheory.Desc.weil_data_descend` | EXACT | Same as `∀ D : D7, Descent D` (with `HSp D` restored in `R13`(a)). | None. |
| `res:P6.S6.R16` | `GlobalTheory.Unf.Flat.flatLaw` | DEVIATION | Preamble bound $V,V_0,W,W_0,\rho,\sigma,\mathfrak h_V,\mathfrak h_W,\mu_S,\mu_T,\nu_U$ and $x\in M_{w\times\rho}(E)$ with independent columns across (a)–(d), reusing $V,W,\rho,\sigma,\mu_S,\mu_T,\nu_U$ with reversed roles in FB steps of (b) and carrying extraneous $x$ into (b) and (d). | Scoped preamble data after $\mathbf e$ to `(a) and (c)`, and stated spaces/level/datum of the BF step explicitly in `(d)`. |
| `res:P6.S6.R17.L1` | `GlobalTheory.T.mixedThetaSeries_terms_laws_unipotent_rational` | EXACT | Same. | None. |
| `res:P6.S6.R17.L2` | `GlobalTheory.T.flagUnitaryOrbitAction_transitive_with_stabilizer` | EXACT | Same. | None. |
| `res:P6.S6.R17.L3` | `GlobalTheory.T.flagUnipotent_fundamentalDomain_layers_integral` | EXACT | Same. | None. |
| `res:P6.S6.R17.L4` | `GlobalTheory.T.lintegral_unfold_sum_transitive_orbit` | EXACT | Same. | None. |
| `res:P6.S6.R17.L5` | `GlobalTheory.T.unipotentMean_thetaLift_eq_orbitIntegral` | EXACT | Correctly proved stronger form omitting Lean's `Descent D` hypothesis (proved unconditionally in `R15`). | None. |
| `res:P6.S6.R17` | `GlobalTheory.Unf.unfold_over_N_lift` | EXACT | Correctly proved stronger form omitting `Descent D` (proved in `R15`). | None. |
| `res:P6.S6.R18` | `GlobalTheory.UnfBessel.unfBF` | EXACT | Correctly proved stronger form omitting `Descent D` (proved in `R15`). | None. |
| `res:P6.S6.R19` | `GlobalTheory.Unf.unfFB_of_descent` | EXACT | Correctly proved stronger form omitting `Descent D` (proved in `R15`) and proving companion laws `handFBLaw` and `UnfLink.link` in (b),(c). | None. |
| `res:P6.S6.R20` | `GlobalTheory.Unf.doubleStep_of_descent` | EXACT | Correctly proved stronger form omitting `Descent D` (proved in `R15`). | None. |
| `res:P6.S6.R21.L1` | `GlobalTheory.T.thetaTensorRule_orthogonalSum_source` | EXACT | Same (states first root in (a) together with target and superposition companions on `\Lean` line in (b),(c)). | None. |
| `res:P6.S6.R21.L2` | `GlobalTheory.T.weilRep_sourceLine_eq_opposite_targetLine` | DEVIATION | Preamble bound $L,L',\ell,\lambda$ (with $\lambda^*G_L\lambda=\epsilon\xi_0\bar\xi_0G_{L'}$), $S,\kappa,\omega,\omega',f$ across (a)–(d), reusing $S,\omega,f$ in (c) and $L,L',\lambda,S$ in (d) (where $\bar\lambda G_L\lambda=\xi_0\bar\xi_0G_{L'}$ is the conclusion) and leaving $h\in\U(S)(\A)$ untyped in (a),(b). | Scoped preamble to `In (a) and (b)`, quantified `for all $h\in\U(S)(\A)$` in (a),(b), and wrote `hermitian space $S$` in (d). |
| `res:P6.S6.R21` | `GlobalTheory.Unf.Contr.contrLaw` | EXACT | Same as `∀ D : D7, ContrLaw D`. | None. |
| `res:P6.S6.R22` | `GlobalTheory.SeeLastPf.seeLast` | EXACT | Same as `∀ D : D7, SeeLast D`. | None. |
| `res:P6.S6.R23` | `GlobalTheory.Unf.LastSteps.lastLaw` | EXACT | Correctly proved stronger form adding absolute convergence of the integrals to `LastLaw D`. | None. |
| `res:P6.S6.R24` | `GlobalTheory.RowChain.iter_chain` | EXACT | Correctly proved stronger general form (`IT D` / `iteratedUnfolding_of_descent`, 2nd and 6th roots on `\Lean` line), of which first root `RowChain.iter_chain` is the $g=1$ specialization to the grid chain (noted in `R24.rem`). | None. |
| `res:P6.S6.R24.rem` | *(none; remark on `RowChain.iter_chain`, `Unf.unfoldings_of_chain`)* | EXACT | Same: all 8 conjuncts of `unfoldings_of_chain` and specialization description match Lean. | None. |
| `res:P6.S6.R26.L1` | `GlobalTheory.T.doubleLift_reduction_to_fockVectors_uniform` | WRONG | (1) Used single-place reversed polynomial spaces `\mathrm{Pol}(\rk X',\rk X)` and `\mathrm{Pol}(\rk X'',\rk X')` (`\|\Upsilon\|=1` in `R01`(e)) instead of `PolF D X'.rank X.rank` = `\mathrm{Pol}_\Pl(\rk X,\rk X')` and `\mathrm{Pol}_\Pl(\rk X',\rk X'')`. (2) Reused $z$ inside one sentence for both the definite datum on $X''$ and the central archimedean element of $\U(X)(\A)$. (3) Left $c_k,c_{k'}$ unnamed and $k,P$ unquantified in the final sentence. | Replaced `\mathrm{Pol}` with `\mathrm{Pol}_\Pl(\rk X,\rk X')` and `\mathrm{Pol}_\Pl(\rk X',\rk X'')`, renamed central archimedean $z$ to $z'$, named $k=(\omega_k,\mathrm{vac}_k,c_k)$, $k'=(\omega_{k'},\mathrm{vac}_{k'},c_{k'})$, wrote `\sum_{i=1}^n`, and quantified $k,P$ in the final sentence. |
| `res:P6.S6.R26` | `GlobalTheory.T.seeSawDoubleLiftCombination_of_laws` | EXACT | Same (omits unconditional laws `BiAct`, `CenFock`, `LiftSum`, whose status via `R26.L1` is recorded in `R26.ledger`). | None. |
| `res:P6.S6.R27.L1` | `GlobalTheory.T.besselPeriod_rightTranslate_sobolevSepContinuous` | EXACT | Same. | None. |
| `res:P6.S6.R27.L2` | `GlobalTheory.Core.Mi.eq_zero_of_sepCont` | EXACT | Same. | None. |
| `res:P6.S6.R27` | `GlobalTheory.T.period_linear_relation_density_of_unfolding_steps` | WRONG | Used single-place reversed polynomial spaces `\mathrm{Pol}(w',v_{j+1})` and `\mathrm{Pol}(v_{j+1},v_j)` instead of `PolF D W'.rank (V (j+1)).rank` = `\mathrm{Pol}_\Pl(v_{j+1},w')` and `PolF D (V (j+1)).rank (V j).rank` = `\mathrm{Pol}_\Pl(v_j,v_{j+1})`, left $v_k=\rk V_k$ undefined, and left $P$ unquantified in the spanning set. (Dropping unused `W : HSp D` is equivalent since `c.V 0 : HSp D`.) | Defined $v_k=\rk V_k$, replaced `\mathrm{Pol}(w',v_{j+1})` and `\mathrm{Pol}(v_{j+1},v_j)` with `\mathrm{Pol}_\Pl(v_{j+1},w')` and `\mathrm{Pol}_\Pl(v_j,v_{j+1})` (noting the same for $\mathrm{It}_k$ in `R25`(A)), and quantified $P$ in the spanning set. |
| `res:P6.S6.R28.L1` | `GlobalTheory.Grow.IsQuotIntL1.unique` | EXACT | States first root and companions on `\Lean` line; correctly proved stronger form omitting `μ.IsMulRightInvariant` in (c) and `ρ.IsInvInvariant` in (d) (with Folland's Hausdorff convention for locally compact groups). | None. |
| `res:P6.S6.R28.L2` | `GlobalTheory.T.quotient_integral_vanish_of_iterated_finite_integrals` | EXACT | Correctly proved stronger form omitting `μ₁.IsMulRightInvariant`. | None. |
| `res:P6.S6.R28.L3` | `GlobalTheory.T.unitaryAdelic_inf_fin_split_periods_unimodular` | EXACT | Same. | None. |
| `res:P6.S6.R28.L4` | `GlobalTheory.SeeSaw.VanMany.invsupp` | EXACT | Same. | None. |
| `res:P6.S6.R28.L5` | `GlobalTheory.ValMoveProof.valMove` | DEVIATION | Preamble bound `(C1)` and a discrete-series model $M$ of $G_{V,\infty}$ (plus $J,\chi,\mathcal M$) across (a)–(d), carrying `(C1)` and $M$ into (c) (`perSum_all` / `PerSum D`), which holds unconditionally without `(C1)` or existence of $M$. (Note: (b) proves `rTrans_eq_map`, stronger than `ValMove.2`.) | Scoped `(C1)` and $M,J,\chi,\mathcal M$ to `in (a), (b) and (d)`, leaving only `Let $V$ be a hermitian space` global. |
| `res:P6.S6.R28.L6` | `GlobalTheory.T.seeSaw_periods_linearRelations_doubleStep` | EXACT | Same. | None. |
| `res:P6.S6.R28` | `GlobalTheory.T.seeSaw_doubleStep_linearRelations_periods` | EXACT | Correctly proved stronger form omitting `ValMove D` and `PerSum D` (proved unconditionally in `R28.L5`). | None. |
| `res:P6.S6.R29` | `GlobalTheory.T.seeSaw_lastTwoSteps_transport_linear_relations` | EXACT | Same. | None. |
| `res:P6.S6.R30` | `GlobalTheory.SeeSaw.mainX_of_lawsX` | EXACT | Same. | None. |
| `res:P6.S6.R32.L1` | `GlobalTheory.SeeSaw.VCom` | WRONG | (1) Reused $P$ inside one statement for both a set of finite places (preamble) and an untyped polynomial in (a) and (d)(PL1) (`PolF` = `\mathrm{Pol}_\Pl(\rk V_j,\rk V_{j+1})` and `\mathrm{Pol}_\Pl(\rk V_{j+1},\rk\Upsilon)`). (2) Indexed `BiOp` in (a) by `i\le n_j` ($n_j+1$ terms under 0-based indexing, excluding empty sum) instead of `Fin n` (`i<n_j`). (3) Restricted `Lat` to finitely generated submodules before self-duality and omitted `Measure.real` ($\infty\mapsto 0$) in `(PL11)` when admissibility is not assumed. | Renamed the polynomial parameter in (a) and (PL1) to `\mathbf p` with explicit `\mathrm{Pol}_\Pl` domains, changed `i\le n_j` to `i<n_j`, clarified `Lat` vs self-dual in preamble, and noted $\infty\mapsto 0$ alongside $x/0:=0$ in (PL11). |
| `res:P6.S6.R32.L2` | `GlobalTheory.T.locally_finite_of_tuple_conditions` | EXACT | Same. | None. |
| `res:P6.S6.R32.L2a` | *(none; remark on formal sources of `R32.L2`)* | EXACT | Same: all 8 Lean names verified against `FirstCells.locFin`. | None. |
| `res:P6.S6.R32.L6` | `GlobalTheory.T.seeSaw_commonRealDatum_biTheta_vacuum_contraction` | EXACT | Correctly proved stronger form omitting `FlatLaw D` (proved unconditionally in `R16`). | None. |
| `res:P6.S6.R32.L7` | `GlobalTheory.T.integral_quotient_eq_integral_factor_quotient` | EXACT | Correctly proved stronger form adding positivity and finiteness of $\mu(K_1K_2)$ and $\rho(R\cap K_1K_2)$. | None. |
| `res:P6.S6.R32.L8` | `GlobalTheory.T.doubleStepIntegrandBesselPeriodInvariant_proof` | EXACT | Same (`IsStdChar` is included in `StepBF.weil`). | None. |
| `res:P6.S6.R32.L9` | `GlobalTheory.T.doubleStep_integrand_leftInvariant_fourierJacobi_first` | EXACT | States all 8 roots on `\Lean` line; correctly proved stronger form omitting `ContrLaw D` and `FlatLaw D` (proved in `R21`, `R16`). | None. |
| `res:P6.S6.R32.L10` | `GlobalTheory.T.seeSawDoubleStep_finiteIntegral_collapse_twistPlaces` | EXACT | Correctly proved stronger form omitting `ContrLaw D` and `FlatLaw D` (proved in `R21`, `R16`). | None. |
| `res:P6.S6.R32.L3` | `GlobalTheory.T.seeSaw_finiteIntegrals_doubleStep_value` | EXACT | Correctly proved stronger form specifying the kernel $C$ explicitly and omitting `ContrLaw`, `FlatLaw`, `BiAct`. | None. |
| `res:P6.S6.R32.L3a` | *(none; remark on formal sources of `R32.L3`)* | EXACT | Same: verified all Lean declarations and that `BiAct D` is unused in `ValFin.valX` and `unfolded_eq_kernel_data`. | None. |
| `res:P6.S6.R32.L11` | `GlobalTheory.T.lastTwoSteps_doubleLiftPeriod_eq_integral` | EXACT | Stronger form omitting `LastLaw D` and `SeeLast D` (proved in `R23`, `R22`; step (5) cites `BiAct`, recorded in `R26.ledger` and `R32.L5`). | None. |
| `res:P6.S6.R32.L4` | `GlobalTheory.T.seeSawLastTwoSteps_doubleLiftPeriod_value` | EXACT | Stronger form specifying the kernel $C$ explicitly and omitting `LastLaw`, `SeeLast`, `FlatLaw`, `BiAct` (`BiAct` recorded in `R26.ledger` and `R32.L5`). | None. |
| `res:P6.S6.R32` | `GlobalTheory.SeeSaw.placeLaws_finiteIntegrals` | EXACT | Same. | None. |
| `res:P6.S6.R32.L5` | *(none; remark on dependencies of `R32`)* | EXACT | Same. | None. |
| `res:P6.S6.R32.rem` | *(none; remark on proofs written for this exposition)* | DEVIATION | Matched 5 proof parts (`R28.L1`(a),(c),(d), `R28.L3`, `R27.L2`) against 4 descriptions with `respectively`, claiming `R28.L1`(a),(c) differ from Lean whereas `IsQuotIntL1.unique` and `quotInt_finiteCells` use the same coset cut-off and indicator witnesses on $qK$ while `CommProd.quot_vanish_of_prod` ((d)) uses a product of coset cut-offs; also omitted that `R28.L1`(d) drops Lean's `ρ.IsInvInvariant` hypothesis. | Aligned the description of `R28.L1`(a),(c),(d) with `IsQuotIntL1.unique`, `quotInt_finiteCells`, and `CommProd.quot_vanish_of_prod`, and noted that `R28.L1`(d) omits Lean's `μ_{R\cap B}` inversion-invariance hypothesis. |

---

## Detailed Evidence for Every DEVIATION and WRONG Result

### 1. `res:P6.S6.R13` (`P6_S6_c.tex`) — **WRONG**

- **Lean evidence**:
  1. **Splitting law (W6)** (`Formalism/LocalToGlobal/IndefiniteReal/LocalNewformFunction.lean:72-75` and `Formalism/LocalToGlobal/BesselHermitianTheta/TiedWeil.lean:68-79`):
     ```lean
     def IsPlaceIdem (D : D7) (v : HeightOneSpectrum (𝓞 D.host.F)) (ε : AF D.host.F) : Prop :=
       ∃ α : Af D.host.F, ε = pairA D.host.F 0 α ∧ evalV D.host.F v α = 1 ∧ ∀ v', v' ≠ v → evalV D.host.F v' α = 0

     def IsSplitIdem (D : D7) (e : AE D) : Prop :=
       e * e = e ∧ e * cA D e = 0 ∧ ∃ v ε, IsPlaceIdem D v ε ∧ e + cA D e = algebraMap (AF D.host.F) (AE D) ε

     def SuppAt (e : AE D) (V : HSp D) (g : GA D V) : Prop :=
       ∀ i j, (e + cA D e) * (mt V g - 1) i j = (mt V g - 1) i j

     def IsDetAt (e : AE D) (V : HSp D) (g : GA D V) (x : (AE D)ˣ) : Prop :=
       (x : AE D) = e * (mt V g).det + (1 - e)
     ```
     In `IsWeilDatumO.om_split`, `(g, h)` satisfy `SuppAt e S g` and `SuppAt e T h`, meaning `(e + cA D e) * (g - 1) = g - 1` (supported at the finite place $v$ of $E^+$ below $e$, i.e. at $\epsilon + \bar\epsilon$). The printed text instead wrote `supported at \epsilon` ($\epsilon(g-1)=g-1$); for $g \in \U(S)(\A)$, having $\bar\epsilon$-component $1$ forces its $\epsilon$-component to be $(1^*)^{-1} = 1$ via $g^* G_S g = G_S$, so $g=1$ and $h=1$, making printed (W6) vacuous. In addition, `IsSplitIdem` had not been defined earlier in the paper, and `IsDetAt` specifies $x = \epsilon\det g + 1 - \epsilon \in \A_E^\times$ and $y = \epsilon\det h + 1 - \epsilon \in \A_E^\times$.
  2. **Hermitian spaces** (`Formalism/LocalRingCardinality/DataSpaces.lean:26-56`):
     Every result in Section 6c–6d quantifies over `S : HSp D` (`Formalism.BasicNotions.HSpace D.host.E`), which carries a rank, basis/Gram matrix, signature map `sig`, and unimodular $\cO_E$-lattice `L0` (`\cref{res:P4.S4.R00a}`). The proof of `R15` (`GlobalTheory.WeilExist.exists_isWeilDatumO`) uses `S.L0`, and `R25`(A) refers to the signature attached to $X_j$ (`X.SigOK`).
  3. **Indexing in (d) and (e)** (`WittSmallGroupEmbeddingMemPointwiseStabilizerIso.lean:38-42, 96-105`):
     Section 6's general convention (`P6_S6_a.tex:10`) indexes coordinates from $0$, whereas `R13`(e) writes $e'_\rho$ (1-based) alongside $\sum_{i<\rho} e'^*_i G_S \varpi e_{i+1}$ and $\sum_i u_{i,i+1}$, which under $0 \in \N$ reference an undefined $e'_0$.
- **Fix applied**: Referenced `\cref{res:P4.S4.R00a}` in (a); defined split idempotents, support at $v$ ($\epsilon+\bar\epsilon$), and $x,y\in\A_E^\times$ in (c)(W6); specified 1-based indices $1,\dots,\rho$ and $\sum_{1\le i<\rho}$ in (d)–(e).

---

### 2. `res:P6.S6.R16` (`P6_S6_c.tex`) — **DEVIATION**

- **Lean evidence** (`Development/AbelianVarietyTheory/Definitions/LatticeFrames/IsThetaFam.lean:160-175`, `GlobalTheory.Unf.FlatLaw`):
  - Clauses (a) and (c) (`flatMap_integrable_and_bounded_linearForm` / `continuous_flatMap_weilRepresentation_joint`) quantify over arbitrary $(V, V_0, \rho, \mathfrak h_V)$, $(W, W_0, \sigma, \mathfrak h_W)$, $\mu_S, \mu_T, \nu_U$, and $x \in M_{w\times\rho}(E)$ with linearly independent columns.
  - Clause (b) (`flatThetaMaps_preserve_thetaFunctions`) quantifies independently over arbitrary BF steps and FB steps (in an FB step, the source is $W$ of index $\sigma+1$ and the target is $V$ of index $\sigma$, reversing the preamble's $V, W, \rho, \sigma$), without any external $x$.
  - Clause (d) (`flagUnipotentUnfolding_besselFourierJacobi_eq`) quantifies over an arbitrary BF step for $(B, J)$ without an external $x$.
- **Fix applied**: Scoped the preamble bindings after `Let $\mathbf e$ be standard.` to `In (a) and (c), let ...`, and wrote `For a BF step for $(B,J)$ of level $\rho$ (with spaces $V,W$ and datum $(\mu_T,\mathcal F_T)$)` in (d).

---

### 3. `res:P6.S6.R21.L2` (`P6_S6_c.tex`) — **DEVIATION**

- **Lean evidence**:
  - `GlobalTheory.T.weilRep_sourceLine_eq_opposite_targetLine` and `weilRep_conj_sourceLine_eq_targetLine` correspond to (a) and (b), quantifying `∀ h : GA D S`.
  - `GlobalTheory.T.weilDatum_preserves_thetaFundamentalDomainPairing` ((c)) quantifies over arbitrary hermitian spaces $(S, T)$ and Weil datum $\omega$ without $L, L', \lambda$.
  - `GlobalTheory.T.besselLineLink_gram_similitude_bijective` ((d)) takes a Bessel link $\lambda$ of $B$ to $(L', \zeta')$ and *proves* $\bar\lambda G_L \lambda = \xi_0\bar\xi_0 G_{L'}$ (which the preamble had already assumed with sign $\epsilon$).
- **Fix applied**: Prefixed the preamble with `In (a) and (b),`, added `for all $h\in\U(S)(\A)$` in (a) and (b), and wrote `for every hermitian space $S$` in (d).

---

### 4. `res:P6.S6.R26.L1` (`P6_S6_c.tex`) — **WRONG**

- **Lean evidence** (`Formalism/LocalToGlobal/IndefiniteReal/LocalNewformFunction.lean:164-175`, `Formalism/LocalToGlobal/IndefiniteReal/LinksDefs.lean:510`, and `Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/DoubleLiftReductionToFockVectorsUniformStatement.lean:12`):
  ```lean
  abbrev FVar (D : D7) (m n : ℕ) : Type := D.what₂.Tau × Fin m × Fin n
  abbrev PolF (a b : ℕ) : Type := MvPolynomial (FVar D a b) ℂ
  ```
  In `doubleLift_reduction_to_fockVectors_uniform`, the polynomials have types `P : Fin n → PolF D S.rank A.rank` and `P' : Fin n → PolF D A'.rank S.rank` (here $(A, S, A') = (X, X', X'')$), which in the notation of `\cref{res:P6.S6.R01}`(e) (`P6_S6_a.tex:41-45`) are $\mathrm{Pol}_\Pl(\rk X, \rk X') = \C[x_{\tau,p,q} : \tau\in\Pl,\, p<\rk X',\, q<\rk X]$ and $\mathrm{Pol}_\Pl(\rk X', \rk X'')$. The printed statement wrote `\mathrm{Pol}(\rk X',\rk X)` and `\mathrm{Pol}(\rk X'',\rk X')`, which by `\cref{res:P6.S6.R01}`(e) denote single-place (`|\Upsilon|=1`) polynomial rings with transposed dimensions. Moreover, line 559 bound $z$ both as the definite datum on $X''$ (`Let x,y,z be definite data on X,X',X''`) and as the central archimedean element of $\U(X)(\A)$ (`\phi(hz)=\chi(z)\phi(h) for central archimedean z`), left $c_k, c_{k'}$ unnamed on $k, k'$, and left $k, P$ unquantified in the final sentence (`LiftSum D`).
- **Fix applied**: Replaced `\mathrm{Pol}(\rk X',\rk X)` and `\mathrm{Pol}(\rk X'',\rk X')` by `\mathrm{Pol}_\Pl(\rk X,\rk X')` and `\mathrm{Pol}_\Pl(\rk X',\rk X'')`, renamed the central archimedean element to $z'$, named $k=(\omega_k,\mathrm{vac}_k,c_k)$ and $k'=(\omega_{k'},\mathrm{vac}_{k'},c_{k'})$, wrote `\sum_{i=1}^n`, and quantified `for every kernel datum $k$ for $(X,X')$ and $P\in\mathrm{Pol}_\Pl(\rk X,\rk X')$` in the final sentence.

---

### 5. `res:P6.S6.R27` (`P6_S6_d.tex`) — **WRONG**

- **Lean evidence** (`Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/PeriodLinearRelationDensityOfUnfoldingStepsStatement.lean:12` and `ValLastX.lean:38`):
  ```lean
  It : ∀ j, PolF D (V (j + 1)).rank (V j).rank →ₗ[ℂ] SmT (M (j + 1)) →ₗ[ℂ] SmT (M j)
  ...
  ∀ (W W' : HSp D) (S' : D.what₂.Tau → SPar) (M' : DSModel W' S')
    (It' : PolF D W'.rank (c.V (j + 1)).rank →ₗ[ℂ] SmT M' →ₗ[ℂ] SmT (c.M (j + 1))),
    GlobalTheory.Core.Mi.ItSpans (c.M (j + 1)) M' It' → ...
  ```
  As in `R26.L1`, `PolF D W'.rank (c.V (j+1)).rank` and `PolF D (c.V (j+1)).rank (c.V j).rank` are the multi-place polynomial rings $\mathrm{Pol}_\Pl(v_{j+1}, w')$ and $\mathrm{Pol}_\Pl(v_j, v_{j+1})$ of `\cref{res:P6.S6.R01}`(e), whereas the printed statement wrote the single-place transposed spaces `\mathrm{Pol}(w',v_{j+1})` and `\mathrm{Pol}(v_{j+1},v_j)`, left $v_k = \rk V_k$ undefined, and omitted quantifying $P$ in the spanning condition (`ItSpans`).
- **Fix applied**: Defined $v_k = \rk V_k$, replaced `\mathrm{Pol}(w',v_{j+1})` and `\mathrm{Pol}(v_{j+1},v_j)` by `\mathrm{Pol}_\Pl(v_{j+1},w')` and `\mathrm{Pol}_\Pl(v_j,v_{j+1})` (noting the same for $\mathrm{It}_k$ in `R25`(A)), and quantified $P \in \mathrm{Pol}_\Pl(v_{j+1},w')$ in the spanning set.

---

### 6. `res:P6.S6.R28.L5` (`P6_S6_d.tex`) — **DEVIATION**

- **Lean evidence** (`Development/AbelianVarietyTheory/Definitions/LatticeFrames/RapidVal.lean:31-35` and `PeriodSumHolds.lean:68`):
  ```lean
  def PerSum (D : D7) : Prop :=
    ∀ (ψ : AddChar (AF D.host.F) ℂ), IsStdChar D ψ (-1) → ∀ (ρ : ℕ) (B : BesLev D ρ) (f : GA D B.V → ℂ), IsContAut B.V f →
      ∀ (I : Type) (s : Finset I) (a : I → ℂ) (φ : I → GA D B.A → ℂ), (∀ i ∈ s, IsContAut B.A (φ i)) →
        B.per ψ (∑ i ∈ s, a i • φ i) f = ∑ i ∈ s, a i * B.per ψ (φ i) f
  ```
  `GlobalTheory.SeeSaw.perSum_all` proves `∀ D : D7, PerSum D` unconditionally, without assuming `(C1)` (`IsInfFam θ`) or the existence of a discrete-series model $M$ on $G_{V,\infty}$ (which in Lean requires `Published.DiscreteSeriesUpqExists`, not assumed in `R28.L5`). Binding `(C1)` and $M, J, \chi, \mathcal M$ in the preamble for all of (a)–(d) attached extraneous hypotheses to (c).
- **Fix applied**: Scoped `(C1)` and $M, J, \chi, \mathcal M$ to `in (a), (b) and (d)`, keeping only `Let $V$ be a hermitian space` in the outer preamble.

---

### 7. `res:P6.S6.R32.L1` (`P6_S6_d.tex`) — **WRONG**

- **Lean evidence** (`Development/AbelianVarietyTheory/Definitions/LatticeFrames/PlaceLaws.lean:20-26, 53-65, 99-105, 113-114, 132-135` and `IsSumFrame.lean:21`):
  ```lean
  abbrev Lat (S : HSp D) : Type := Submodule (𝓞 D.host.E) (Fin S.rank → D.host.E)

  structure BiOp (A S A' : HSp D) where
    n : ℕ
    u : Fin n → WO A S →₀ ℂ
    u' : Fin n → WO S A' →₀ ℂ

  Ψ : ∀ j, PolF D (c.V (j + 1)).rank (c.V j).rank → GA D (c.V j) → GA D (c.V (j + 1)) → WO (c.V j) (c.V (j + 1)) → ℂ
  ΨT : ∀ j, j + 2 * 0 + 2 = D.R.m → PolF D c.T.rank (c.V (j + 1)).rank → WO (c.V (j + 1)) c.T → ℂ

  def vr (j : ℕ) (R : Subgroup (GA D (c.V j))) (ρ : Measure (R.subgroupOf (GfC (c.V j)))) : ℂ :=
    (((c.μf j).real {g | g.1 ∈ v.K j} / ρ.real {g | g.1.1 ∈ v.K j} : ℝ) : ℂ)
  ```
  1. **Letter reused with two meanings + untyped domain**: The preamble of `R32.L1` defines $P$ as a set of finite places (`K_P(N)`, `supported at P`, `vacuum at P`, `bi-vacuum at P`), and items (a) and (d)(PL1) then reuse the same letter $P$ for a polynomial in $\Psi_j(P;a,a')$, $\Psi^\Upsilon_j(P)$, $\mathrm{pt}_j(P)$, $\mathrm{pt}^\Upsilon_j(P)$ without ever stating that $P$ is a polynomial or specifying its polynomial space ($\mathrm{Pol}_\Pl(\rk V_j,\rk V_{j+1})$ and $\mathrm{Pol}_\Pl(\rk V_{j+1},\rk\Upsilon)$).
  2. **Off-by-one index range in `BiOp`**: Under Section 6's 0-based indexing ($0 \in \N$), `(u_i, u'_i)_{i\le n_j}` has $n_j+1$ terms (cannot represent $0$ terms), whereas `BiOp` indexes over `Fin n` ($i < n_j$, $n_j$ terms).
  3. **Submodule & `Measure.real` conventions**: `Lat V` is any $\cO_E$-submodule of $E^{\rk V}$ (finite generation and spanning $E^{\rk V}$ enter through `IsSelfDualC` in admissibility), and `VCom.vr` in `(PL11)` applies `Measure.real` (mapping $\infty \mapsto 0$) before dividing real numbers with $x/0 := 0$ when admissibility is not assumed.
- **Fix applied**: Renamed the polynomial argument in (a) and (PL1) to `\mathbf p` with explicit domains `\mathrm{Pol}_\Pl(\rk V_j,\rk V_{j+1})` and `\mathrm{Pol}_\Pl(\rk V_{j+1},\rk\Upsilon)`, changed `i\le n_j` to `i<n_j`, clarified `Lat` vs self-dual in the preamble, and noted $\infty \mapsto 0$ alongside $x/0 := 0$ in `(PL11)`.

---

### 8. `res:P6.S6.R32.rem` (`P6_S6_d.tex`) — **DEVIATION**

- **Lean evidence**:
  - `IsQuotIntL1.unique` (`ExistsHeightLeTwoMulQuotHeight.lean:263-269`) and `exists_isCosetCutoff` (`QuotIntegrableIffCutoff.lean:57-71`) prove `R28.L1`(a) via a Bruhat coset cut-off function, and `quotInt_finiteCells` / `isQuotientIntegral_indicator_doubleCoset` (`QuotientIntegralFinitelyManyCellsWeightedSum.lean:57-142`) prove `R28.L1`(c) via the indicator witnesses $c_q^{-1}\mathbf 1_{qK}$ on a double-coset transversal—the same methods as the printed proofs. By contrast, `GlobalTheory.CommProd.quot_vanish_of_prod` (`QuotientIntegralVanishOfCommutingProduct.lean:148-182`) proves `R28.L1`(d) using a product of coset cut-off functions (`cutProd`), whereas the printed proof integrates a witness over $B$ and applies a cut-off on $A$. The printed remark listed 5 proof parts (`R28.L1`(a),(c),(d), `R28.L3`, `R27.L2`) against 4 `respectively` clauses.
  - `GlobalTheory.T.quotientIntegral_vanish_of_commutingProduct` (`QuotientIntegralVanishOfCommutingProductStatement.lean:12`) carries the hypothesis `ρ.IsInvInvariant` on `R.subgroupOf B`, which `R28.L1`(d) omits (deriving unimodularity of $R\cap B$ from that of $R$); the remark's list of omitted Lean measure hypotheses mentioned only `R28.L1`(c) and `R28.L2`.
- **Fix applied**: Updated `R32.rem` so the `respectively` list accurately describes `R28.L1`(d), `R28.L3`, and `R27.L2` (noting that `R28.L1`(a) and (c) likewise use a coset cut-off and indicator witnesses on $qK$ in Lean) and added that `R28.L1`(d) omits Lean's hypothesis that $\mu_{R\cap B}$ is inversion invariant.
