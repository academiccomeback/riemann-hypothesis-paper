# Statement Audit Report — Batch FA6_02

- **Scope**: 42 results across four section files:
  - `E:/Riemann Hypothesis/paper/tex/sections/P6_S5_a.tex` (14 results)
  - `E:/Riemann Hypothesis/paper/tex/sections/P6_S5_b.tex` (11 results)
  - `E:/Riemann Hypothesis/paper/tex/sections/P6_S6_a.tex` (10 results)
  - `E:/Riemann Hypothesis/paper/tex/sections/P6_S6_b.tex` (7 results)
- **Method**: Every scoped statement was compared against the Lean 4 declaration of the first root named on its `\Lean` line (together with companion roots where a single result states multiple clauses) and unfolded through all underlying structures, definitions, and predicates in `E:/Riemann Hypothesis/lean-archive/lean/src`. Unmodified originals are archived in `E:/Riemann Hypothesis/paper/tex/build/scratch_audit_FA6_02/orig/`.
- **Totals**: **42** audited — **29** `EXACT`, **7** `DEVIATION`, **6** `WRONG`, **0** `NOT CHECKED`; **13** statements corrected; **2** needing proof repair (`res:P6.S6.R05.L1`, `res:P6.S6.R11`).
- **Recompilation (`build_section.py`)**:
  - `P6_S5_a_audit`: OK, 33 pages, 0 undefined control sequences, 0 multiply defined labels (106 expected cross-section undefined references).
  - `P6_S5_b_audit`: OK, 29 pages, 0 undefined control sequences, 0 multiply defined labels (82 expected cross-section undefined references).
  - `P6_S6_a_audit`: OK, 32 pages, 0 undefined control sequences, 0 multiply defined labels (61 expected cross-section undefined references).
  - `P6_S6_b_audit`: OK, 27 pages, 0 undefined control sequences, 0 multiply defined labels (90 expected cross-section undefined references).

---

## Summary Table

| id | first Lean root | verdict | what differed | what you changed |
|---|---|---|---|---|
| `res:P6.S5.R03.L1` | `GlobalTheory.T.integral_split_finite_place_fubini` | EXACT (same) | -- | -- |
| `res:P6.S5.R03.L2` | `GlobalTheory.T.thetaChainStage_finiteLevel_eq_product_localLevels` | EXACT (correctly proved stronger form in (i): proves $\mathcal L_{\mathfrak s}$ and $\mathcal U^S_{\mathfrak s}$ are open subgroups of $G(\A)$, not merely `MeasurableSet`) | -- | -- |
| `res:P6.S5.R03.L3` | `GlobalTheory.T.twistedChain_coefficient_supported_principal_level` | EXACT (correctly proved stronger form: omits `NodeGap D` from `ForStepQ`, unused in `supp_at_principal` and in the printed proof) | -- | -- |
| `res:P6.S5.R03.L4` | `GlobalTheory.T.exists_charts_at_twist_places_chain` | WRONG | Quantified `for every Hecke character $\chi$ of $E$` without unitarity, whereas Lean (`(AE D)ˣ →* Circle`) requires unitary characters of $\A_E^\times$ (false for non-unitary $\chi=\abs{\cdot}_{\A_E}$); also stated (a), (b), (e) only for one existential chart $\iota$ rather than every chart $\iota=e_v\circ\epsilon$ at $v$ below $P$, and left $h<m$ implicit in (e) | Changed to `for every unitary character $\chi$ of $\A_E^\times$`, stated `Moreover, for every chart $\iota=e_v\circ\epsilon$ at $v$ below $P$:`, and specified `$h<m$` and `to level $h+1$` in (e) |
| `res:P6.S5.R03.L5` | `GlobalTheory.T.unramifiedDoublingIntegral_twisted_place_eigenvector` | DEVIATION | Reused `$s$` with two meanings inside one statement (subset $s\subseteq\{1,\dots,N\}$ and complex variable $\re s>\rho-\tfrac12$ in (iii)), reused `$y$` (`\mathrm{d}y` on $F_v$ vs $y\in\mathcal P_{r,N}$ and $y\in\GL_{r+N}(F_v)$), bound reserved global `$n$` in `$e_n$`, omitted $R\subseteq\mathcal P_{r,N}$ (`IsReps` requires representatives in $\mathcal P_{r,N}$ so $y_{22}$ is defined), and left $dX$ implicit | Replaced complex variable $s$ in (iii) by $z\in\C$ ($\re z>\rho-\tfrac12$), rephrased additive Haar measure without $\mathrm{d}y$ and specified product Haar measure $dX$, renamed $e_n$ to $e_\nu$, and wrote $R\subseteq\mathcal P_{r,N}$ |
| `res:P6.S5.R03.L6` | `GlobalTheory.T.flatIntegrand_localFactor_splits_twistPlace` | EXACT (correctly proved stronger form omitting `NodeGap D` from `ForStepQ`) | -- | -- |
| `res:P6.S5.R03.L7` | `GlobalTheory.ChainTw.LevInt` | EXACT (correctly proved stronger form omitting `NodeGap D` and assuming the level transformation law directly) | -- | -- |
| `res:P6.S5.R03` | `GlobalTheory.T.chainTwistPlacesIntegralPeel_of_doubling` | EXACT (correctly proved stronger form combining `QPeel` and `LevInt` without `NodeGap D`) | -- | -- |
| `res:P6.S5.R04.L0` | `GlobalTheory.T.chainTwistEulerFactorsRestore_proof` | EXACT (correctly proved stronger form: holds for $(\mathfrak c,\mathfrak w)$ without requiring stages/steps or `NodeGap D`, and for every integer $\mathsf a\ge0$ in (iii)) | -- | -- |
| `res:P6.S5.R04.L1` | `GlobalTheory.ChainTw.invFam_bounded` | EXACT (correctly proved stronger form adding $B(\bar w)=B(w)^{-1}$ from companion root `firstMemberParameter_inv_of_chainParameter_inv`) | -- | -- |
| `res:P6.S5.R04.L2` | `GlobalTheory.T.chain_each_step_splitPlace_without_excludedParams` | EXACT (same) | -- | -- |
| `res:P6.S5.R04.L3` | `GlobalTheory.ChainTw.Check.const_eq` | DEVIATION | Omitted chain datum $\mathfrak c$ and twist datum $\mathfrak w$ (with twist primes $Q$), leaving $\mathrm{bl}_j(P)$ and $\mathrm{loc}_Q(j)$ undefined as standalone symbols, and reused $d^S,d^{S_0}$ (defined as functions of $s$) as complex scalars without note | Added `Let $\mathfrak c$ be a chain datum, $\mathfrak w$ a twist datum for $\mathfrak c$ (with twist primes $Q$),` and wrote `scalars $d^S,d^{S_0}\in\C$` |
| `res:P6.S5.R04` | `GlobalTheory.T.twistedThetaChain_step_adjoint_scalar` | WRONG | Dropped the `NodeGap D` hypothesis of `ForStepQ` (required by both `StepExactNS` and `StepLam` and by `res:P6.S3.R04` and `res:P6.S3.R05` in the proof; `a step of the twisted chain` at `P6_S5_a.tex:29` omits the node gap); also placed the metric on $\mathfrak s'$ in the shared preamble rather than in (ii) (`StepExactNS` needs no metric on $\mathfrak s'$) | Added `and the node gap` to the hypotheses and moved `let $(\langle\ \rangle'_D,\langle\ \rangle')$ be a metric on $\mathfrak s'$` into (ii) |
| `res:P6.S5.R05.L1` | `GlobalTheory.T.twistedChain_realZeta_nonvanishing` | WRONG | Dropped the `NodeGap D` hypothesis of `ForStepQ` in `RealZetaQ` (`realZetaTw` uses `hgap : NodeGap D` to invoke archimedean upward multiplicity `res:P6.S3.R03`~(b), and caller `R05`~(iii) explicitly assumes the node gap) | Changed `Assume \cref{res:A.6.2}.` to `Assume \cref{res:A.6.2} and the node gap.` |
| `res:P6.S5.R08` | `Formalism.BasicNotions.DV.nuRow` | DEVIATION | Reused `$t$` with two meanings inside one statement (both the rank $t$ in $(k,m,t)$, $N_j$, $\tfrac12(t-2s)$, $n_V=r+t$ and the dummy index $t\in\Top$ in $a_t$), bound the reserved global prime letter `$q$` as an integer quotient in $i=k+1+q(t+1)+s$, and omitted $b',\eta,S_c$ and $\kappa_R(e)$ from the recalled quantities of `res:P3.S4.R03` and `res:P3.S4.R15`~(H) | Renamed $t\in\Top$ to $\mathfrak t\in\Top$, renamed integer quotient $q$ to $l$ ($0\le l\le j-2$), and added $b',\eta,S_c$ and $\kappa_R(e)$ to the recalled quantities |
| `res:P6.S5.R11.L1` | `GlobalTheory.AdelicScalar.scalar_of_form` | EXACT (correctly proved stronger form: adds $\Lambda=\abs\Lambda$ and generalises $\abs{H_{\mathfrak l}}$ in `scalar_adjLev` to any integer $N\ge1$) | -- | -- |
| `res:P6.S5.R11.L2` | `GlobalTheory.AdelicScalar.integral_eq_classSum` | EXACT (correctly proved stronger form: holds for any open compact $K\subseteq G_{V,f}$ and measured level, and proves finiteness of $I$ and $\Gamma_l$) | -- | -- |
| `res:P6.S5.R11.L3` | `GlobalTheory.AdelicScalar.form_of_classSums` | DEVIATION | Omitted $U_1,U_2\in H_W$ from the `Let ...` preamble and first mentioned them unquantified inside assumption (vii) (whereas Lean `form_of_classSums` fixes `U₁ U₂ : HW` upfront so (vii) is pointwise), and left universal quantifiers in (i)--(v) implicit | Added `and $U_1,U_2\in H_W$` to the preamble and made the universal quantifiers in (i)--(vi) explicit |
| `res:P6.S5.R11.L7` | `GlobalTheory.LiftRows.FockCoefficientC` | EXACT (same; `HarmonicModule` and `PlaceModels D` are proved unconditionally in Lean) | -- | -- |
| `res:P6.S5.R11.L8` | `GlobalTheory.AdelicScalar.DeltaNorm` | EXACT (same) | -- | -- |
| `res:P6.S5.R11.L9` | `GlobalTheory.LowRow.FiniteZetaC` | EXACT (same under the three published inputs of `finiteZetaL`) | -- | -- |
| `res:P6.S5.R11.L11` | `GlobalTheory.AdelicScalar.MassLower` | EXACT (correctly proved stronger form: requires orthonormal frame and span lattice only for $\Vj j$ rather than all lifts in `StdV D`, and adds $1\le\mathrm w_E\le8f^2$ from `host_torsionOrder_le`) | -- | -- |
| `res:P6.S5.R11.L13` | `GlobalTheory.AdelicScalar.dOff_bound` | EXACT (same, combined with `dLoc_bound` and `eulerOff_lower` and explicit absolute convergence) | -- | -- |
| `res:P6.S5.R11.L14` | `GlobalTheory.AdelicScalar.SizeBounds.sizes` | EXACT (correctly proved stronger form: strengthens $0\le b$ to $b\ge1$ via `one_le_b` and adds $0\le\deg_{j,\sigma,\rho}$) | -- | -- |
| `res:P6.S5.R11.L15` | `UpperTheory.Mu.numeric_bound` | EXACT (same) | -- | -- |
| `res:P6.S6.R01` | `GlobalTheory.RowReal.rowSizes` | EXACT (same; all clauses (a)--(h) match `MinorOrderedEntries`, `ChiGrid`, `SignedHC.GridData`, `rowSizes`, `rowEntries`, `rowEntries_good`) | -- | -- |
| `res:P6.S6.R02` | `GlobalTheory.T.strictInterlace_ganGrossPrasad_big_small` | EXACT (same, combined with `length_*`, `hw_*`, and `interlace_weights`) | -- | -- |
| `res:P6.S6.R03` | `GlobalTheory.T.exists_ganGrossPrasad_row_weights` | EXACT (same, combined with `exists_ganGrossPrasad_column_weights` and `StepW`) | -- | -- |
| `res:P6.S6.R04` | `GlobalTheory.GLDuality.nonempty_equiv_polyRep` | EXACT (correctly proved stronger form adding (i) to `nonempty_equiv_polyRep`, `iso_directSum_fockOne`, `outerTensor_fockOnePlace_iso_unitaryFock`; for $M=0$, `res:P5.S2.R15` sets $\operatorname{ds}(\mu)=0$) | -- | -- |
| `res:P6.S6.R05.L1` | `GlobalTheory.T.iso_twist_detU_pow_irr_of_weight_shift` | DEVIATION | Restricted to $N\ge1$, whereas all Lean roots (`iso_twist_detU_pow_irr_of_weight_shift`, `iso_unitaryIrrep_conj_dual`, `iso_twist_conj`) hold for all $N\in\N$ and caller `res:P6.S6.R05`~(a) (`N < N'`) invokes `R05.L1`~(v) at $N=0$ | Replaced `Let $N\ge1$` by `Let $N\in\N$` (noting $\nabla_0(\mu)=\C$ with trivial action of $\U(0)=\{1\}$ per `res:P5.S2.R15`), added `Ledger` remark `rem:P6.S6.R05.L1.ledger` for $N=0$, and reported in `needs_proof_repair` |
| `res:P6.S6.R05` | `GlobalTheory.OneFunctional.contracts_fockOne` | EXACT (correctly proved stronger form bundling `contracts_fockOne` with the general `Contracts` calculus on groups from `Contracts.outer`, `contracts_tensorProduct_chain`, `finrank_invFun_two_contractions`) | -- | -- |
| `res:P6.S6.R06` | `GlobalTheory.T.outer_irr_iso_weylRep_of_pos` | EXACT (same as `outer_irr_iso_weylRep_of_pos`, bundled with `iso_unitaryIrrep_conj_dual`, `unitaryIrrep_comp_conj_iso_dual`, `iso_dual_dual`, `iso_twist_detU_pow_irr_of_weight_shift`, `finrank_invFun_outer`, `iso_dual_outer_outer_dual`) | -- | -- |
| `res:P6.S6.R07` | `GlobalTheory.OneFunctional.oneLine` | EXACT (same) | -- | -- |
| `res:P6.S6.R09` | `GlobalTheory.RowReal.exists_fock_transport` | WRONG | Wrote $\omega(\mathrm{pt}_i(g),\mathrm{pt}_{i+1}(g))$ in the second display (and $\omega$ without pair subscript in both displays); by `res:P6.S6.R08`~(b), $\omega_p$ for the pair $p=(-V_{i+1,m},V_{i,m})$ of $\mathrm{right}(i,m)$ has domain $G_\A(V_{i+1,m})\times G_\A(V_{i,m})$ ($N^{\rm C}_{i+1}\ne N^{\rm C}_i$), so $(\mathrm{pt}_i(g),\mathrm{pt}_{i+1}(g))$ is ill-typed (`G.toPair (.chi i m)` swaps the arguments); also wrote `matrix variables of \mathrm{col}(\mu,j)` instead of the $\mu$-independent pair $(V^{\rm top}_j,V^{\rm top}_{j+1})$ | Wrote `$(V^{\rm top}_j,V^{\rm top}_{j+1})$` in the domain of $t^{\rm R}_j$, named the pair $p$, and wrote $\omega_p(\mathrm{pt}^{\rm top}_j(g),\mathrm{pt}^{\rm top}_{j+1}(g))$ and $\omega_p(\mathrm{pt}_{i+1}(g),\mathrm{pt}_i(g))$ |
| `res:P6.S6.R10a` | `GlobalTheory.RowTest.ConvK` | DEVIATION | Defined $v_K(\mu,z,\mathfrak i)$ in (d) only for *good* rational points $z$, whereas Lean `RowTest.vK` is defined for all rational points $z\in\mathrm{FR}(\mu)$ (used for arbitrary $z$ in `SumRatK` / `R10c`~(b)), and left the Fock-tensor product $\varpi^{\rm pol}\otimes\varpi$ (`RowClaim.oppTens`) undefined in (f) | Defined $v_K(\mu,z,\mathfrak i)$ for any rational point $z$ of the family datum at $\mu$, and defined $\varpi^{\rm pol}\otimes\varpi$ explicitly in (f) |
| `res:P6.S6.R10b.L1` | `GlobalTheory.Chain.LiftConv.integrableOn_of_rapidDec` | EXACT (same; `thetaGrowth D`, `exists_isInfFam D`, and `VolFin.finVol` are proved unconditionally in Lean) | -- | -- |
| `res:P6.S6.R10b.L2` | `GlobalTheory.T.cusp_type_approximation_by_fock_lift` | EXACT (correctly proved stronger form omitting `LiftsCuspidal`, which the printed proof avoids and Lean derives from `ThetaLocalInputs` via `twisted_thetaLift_cuspidal`) | -- | -- |
| `res:P6.S6.R10b.L3` | `GlobalTheory.CuspLocApprox.isCuspFun_of_locApprox` | EXACT (same; $\sup_C<\eta$ for all $\eta>0$ is equivalent to $\forall x\in C,\ \abs{\cdot}<\eta$ for all $\eta>0$) | -- | -- |
| `res:P6.S6.R10b` | `GlobalTheory.T.cuspidal_lift_smooth_at_cusps` | DEVIATION | In (b) (`FlipRun.CuspStep`), left implicit that convergence and the lift along $\mathfrak a$ are formed with the quantified volume datum $\mathsf M'$ ($\mathrm{Conv}^{\mathsf M'}_{\mathfrak a}$, $\mathrm{lift}^{\mathsf M'}_{\mathfrak a}$, rather than the volume datum $\mathsf M$ of $\mathsf{ch}$) and wrote `in the range of the grid` instead of explicit index bounds ($i<m,j\le m$ and $i\le m,j<m$); also referenced `res:P6.S6.R10b.Inputs` (corrected below) | Specified `$i<m$, $j\le m$` for $\mathrm{right}(i,j)$, `$i\le m$, $j<m$` for $\mathrm{down}(\mu,i,j)$, and `$\mathrm{Conv}^{\mathsf M'}_{\mathfrak a}(\mathrm{fock}(w,Q);F)$ holds and $\mathrm{lift}^{\mathsf M'}_{\mathfrak a}(\mathrm{fock}(w,Q);F)$` in (b) |
| `res:P6.S6.R10b.Inputs` | `GlobalTheory.FunPr.ThetaLocalInputs` | WRONG | Misdescribed the 53-field structure `GlobalTheory.FunPr.ThetaLocalInputs`: omitted `logDerOne` (`res:A.2.6`), `strongApproxSU` (`res:A.4.4`, which is projected on the proof path), and `gKGlobalisation` (recorded in `rem:P14.S4.R16.hyps` and `rem:P14.S8.R03.ledger`, not in Appendix A), while erroneously including `res:A.6.9` (`AutomorphicFormsFiniteGL`, not a field of `ThetaLocalInputs`) | Replaced the list with the exact 53-field inventory of `GlobalTheory.FunPr.ThetaLocalInputs` (52 Appendix A statements including `res:A.2.6` and `res:A.4.4`, without `res:A.6.9`, plus `gKGlobalisation` via `rem:P14.S4.R16.hyps` and `rem:P14.S8.R03.ledger`) |
| `res:P6.S6.R11` | `GlobalTheory.RowReal.genPer_multilinear` | WRONG | In (iii) and (iv), wrote $\langle\xi,\mathrm{col}(\mathfrak i)\rangle$ for a function on $G_\A(V^{\rm top}_0)$, whereas $\mathrm{col}(\mathfrak i)$ is defined only on $G_f(V^{\rm top}_0)$ and the function on $G_\A(V^{\rm top}_0)$ in Lean (`pairVec ... = \langle\xi,\mathrm{ext}^+\mathrm{col}(\mathfrak i)\rangle`) uses $\mathrm{ext}^+$; in (iii), also wrote $\Weil(\mathrm{pt}_i(g),\mathrm{pt}_{i+1}(g))$ with unswapped ill-typed arguments instead of $\omega_p(\mathrm{pt}_{i+1}(g),\mathrm{pt}_i(g))$ (`G.toPair (.chi i m)`) | Replaced $\langle\xi,\mathrm{col}(\mathfrak i)\rangle$ with $\langle\xi,\mathrm{ext}^+\mathrm{col}(\mathfrak i)\rangle$ in (iii)--(iv) and wrote $\omega_p(\mathrm{pt}^{\rm top}_j(g),\mathrm{pt}^{\rm top}_{j+1}(g))$ and $\omega_p(\mathrm{pt}_{i+1}(g),\mathrm{pt}_i(g))$ in (iii); added `Ledger` remark `rem:P6.S6.R11.ledger` and reported in `needs_proof_repair` |
| `res:P6.S6.R12` | `GlobalTheory.RowReal.invLine_big` | EXACT (same, combining `invLine_big`, `periodsOnLine_big`, and `realLine` under one eventual quantifier) | -- | -- |

---

## Detailed Evidence for Every DEVIATION and WRONG Result

### 1. `res:P6.S5.R03.L4` (`P6_S5_a.tex`) — **WRONG**

- **Lean evidence** (`Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/ExistsChartsAtTwistPlacesChainStatement.lean:21-22`, `SplitPlaceChartParahoricLevelStabiliserHeightStatement.lean:21`, `WeilCoefficientSplitsLocalFactorTwistPlaceStatement.lean:21`):
  ```lean
  theorem _root_.GlobalTheory.T.exists_charts_at_twist_places_chain :
    ∀ (D : D7) (c : ChainConst D) (w : TwistDat c), w.Is → ∀ k, k ≤ D.R.m → ∀ s, IsStage c w k s →
    ∀ PP ∈ w.Q, (∃ v : HeightOneSpectrum (𝓞 D.host.F), ∃ φ : SplitProj D v, IsProjAt φ PP) ∧
    ∀ (v : HeightOneSpectrum (𝓞 D.host.F)) (φ : SplitProj D v), IsProjAt φ PP →
      (∃ e, IsIdemOf φ e) ∧ (∃ yw, IsUnifIdele φ yw) ∧ (∃ ι, IsChart s k φ ι) ∧
      ∀ χ : (AE D)ˣ →* Circle, ∃ μ : (Fv D.host.F v)ˣ →* Circle,
        ∀ (x : (AE D)ˣ) (y : (Fv D.host.F v)ˣ),
          (∃ e, IsIdemOf φ e ∧ (1 - e) * (x : AE D) = 1 - e ∧ rdA φ (x : AE D) = y) → μ y = χ x
  ```
  1. Lean quantifies over `∀ χ : (AE D)ˣ →* Circle` (unitary characters of $\A_E^\times$). The printed statement wrote `for every Hecke character $\chi$ of $E$, a unitary character $\mu_\chi$ of $F_v^\times$ with $\mu_\chi(y)=\chi(z)$...`, which is false for non-unitary Hecke characters such as $\chi=\abs{\cdot}_{\A_E}$ (where $\abs{\mu_\chi(\varpi)}=N(P)^{-1}\ne1$).
  2. Companion roots `splitPlaceChart_parahoric_level_stabiliser_height` (`∀ ι, IsChart s k φ ι → ...`) and `weilCoefficient_splits_localFactor_twistPlace` (`k < D.R.m`, `∀ ι, IsChart s k φ ι → ...`) hold for *every* chart $\iota$ at $v$ below $P$ (needed because lower-block parameters quantify over all charts) and require $h<m$ in (e). (Note: omitting `NodeGap D` in (e) is a proved strengthening, as `TwistLinModel.linearModel_at_twist` at `LinearModelSplitPlaceTwistSchwartzBruhat.lean:144` never uses `hgap`.)
- **Changes made**: Replaced `for every Hecke character $\chi$ of $E$` with `for every unitary character $\chi$ of $\A_E^\times$`, added `for every chart $\iota=e_v\circ\epsilon$ at $v$ below $P$` before (a)--(e), and made $h<m$ explicit in (e).

---

### 2. `res:P6.S5.R03.L5` (`P6_S5_a.tex`) — **DEVIATION**

- **Lean evidence** (`Development/AbelianVarietyTheory/Proofs/TwistedOperators/UnramifiedDoublingIntegralTwistedPlaceEigenvectoStatement.lean:7` and `Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/IsCoType.lean:13-25`):
  ```lean
  def IsReps {G : Type*} [Group G] (H K : Subgroup G) (R : Finset G) : Prop :=
    (∀ j ∈ R, j ∈ H) ∧ ...
  ```
  In the printed statement: (1) `$s$` was used both for a subset $s\subseteq\{1,\dots,N\}$ in the genericity condition and for the complex variable $\re s>\rho-\tfrac12$ in (iii) (fault (d)); (2) `$y$` was used both for the additive integration variable $\mathrm{d}y$ on $F_v$ and for group elements $y\in\mathcal P_{r,N}$, $y\in\GL_{r+N}(F_v)$, while `$n$` (reserved globally for $f=2n$) was bound in `$e_n$`; (3) `every system $R$ of representatives of $\mathcal P_{r,N}/(\mathcal P_{r,N}\cap a_s\mathcal P_{r,N}a_s^{-1})$` omitted $R\subseteq\mathcal P_{r,N}$, which is required in `IsReps` so that the lower-right block $y_{22}$ has $\det y_{22}\in\cO_v^\times$; and (4) the product Haar measure $dX$ in $c(y)$ was left implicit.
- **Changes made**: Renamed the complex variable in (iii) to $z\in\C$ ($\re z>\rho-\tfrac12$), rephrased the additive Haar measure on $F_v$ without $\mathrm{d}y$ and noted `$dX$ the product Haar measure`, renamed $e_n$ to $e_\nu$, and wrote $R\subseteq\mathcal P_{r,N}$.

---

### 3. `res:P6.S5.R04.L3` (`P6_S5_a.tex`) — **DEVIATION**

- **Lean evidence** (`Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/IsStageTrivialTwist.lean:116-126`):
  ```lean
  theorem Check.const_eq {D : D7} (c : ChainConst D) (w : TwistDat c) (k : ℕ) (L H H0 vol I dS dS0 : ℂ)
      (hd0 : dS0 ≠ 0) (hH : H0 = H * ∏ P ∈ w.Q, blFactor D c k P)
      (hd : dS = dS0 * ∏ P ∈ w.Q, zetaInv D P D.R.t (D.R.r + (k + 1) * D.R.t)) :
      vol * (L * H / dS) * locQ D c w (k + 1) * I =
        (vol / ∏ P ∈ w.Q, idxP D k P) * (H0 / dS0) * (I / ∏ P ∈ w.Q, voP D k P) * L
  ```
  The printed lemma quantified `Let $1\le j\le m$, $Q$ a finite set of primes, ...` without introducing $(\mathfrak c,\mathfrak w)$, even though $\mathrm{bl}_j(P)$ and $\mathrm{loc}_Q(j)$ depend on the characters $\mu_h,\mu_j$ of $\mathfrak c$ (`P6_S5_a.tex:44-48`).
- **Changes made**: Introduced `Let $\mathfrak c$ be a chain datum, $\mathfrak w$ a twist datum for $\mathfrak c$ (with twist primes $Q$),` and wrote `scalars $d^S,d^{S_0}\in\C$`.

---

### 4. `res:P6.S5.R04` (`P6_S5_a.tex`) — **WRONG**

- **Lean evidence** (`Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/IsLevMeas.lean:178-181, 214-224` and `Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/StepExactNS.lean:89-99`):
  ```lean
  def ForStepQ (D : D7) (P : ∀ (c : ChainConst D), TwistDat c → ℕ → Stage D → Stage D → Step D → Prop) : Prop :=
    NodeGap D → ∀ (c : ChainConst D) (w : TwistDat c), w.Is → ∀ k, k < D.R.m →
      ∀ s s', IsStage c w k s → IsStage c w (k + 1) s' → ∀ p, IsStep c w k s s' p → P c w k s s' p
  ```
  Both `StepExactNS` (part (i)) and `StepLam` (part (ii), first root `twistedThetaChain_step_adjoint_scalar`) expand `ForStepQ D`, which assumes `NodeGap D`. In `P6_S5_a.tex:29`, `a step of the twisted chain` was defined as `IsStep` *without* the node gap (as used in `res:P6.S5.R05`~(i) and~(iii)), whereas `res:P6.S5.R04` wrote `Let $\mathfrak p:\mathfrak s\to\mathfrak s'$ be a step of the twisted chain` and dropped the node gap, even though its proof invokes `res:P6.S3.R04` and `res:P6.S3.R05` (both of which explicitly assume the node gap). In addition, `StepExactNS` does not assume a metric on $\mathfrak s'$, whereas the printed preamble assumed metrics on both $\mathfrak s$ and $\mathfrak s'$.
- **Changes made**: Added `and the node gap` to the hypotheses of `res:P6.S5.R04` and moved the metric $(\langle\ \rangle'_D,\langle\ \rangle')$ on $\mathfrak s'$ into part (ii).

---

### 5. `res:P6.S5.R05.L1` (`P6_S5_a.tex`) — **WRONG**

- **Lean evidence** (`Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/IsLevMeas.lean:207-212` and `Development/AbelianVarietyTheory/Proofs/TwistedOperators/TwistedChainRealZetaNonvanishing.lean:34-46`):
  ```lean
  def RealZetaQ (D : D7) : Prop :=
    ForStepQ D fun c _ _ s s' p =>
      ∀ mW X, IsCovolOne (ratL s'.V s.V) mW X →
        ∃ (P : PolStep D s.V s'.V) (v : ∀ τ, (s.M.σ τ).H),
          (∀ m : Measure (Ginf D s.V), m.IsHaarMeasure → rZeta c s s' p mW X P v m ≠ 0) ∧
          ∀ m : Measure (Ginf D s.V), m.IsHaarMeasure → IsRealConv c s s' p mW X m P v
  ```
  `RealZetaQ D` unfolds `ForStepQ D`, which assumes `NodeGap D`, and `realZetaTw` uses `hgap : NodeGap D` at line 44 (`have hCT := (hA.2 hgap).1`) to apply archimedean upward multiplicity (`res:P6.S3.R03`~(b)). Dropping the node gap left `res:P6.S5.R05.L1` false without that gap (and inconsistent with `res:P6.S5.R05`~(iii), which explicitly assumes the node gap before calling `R05.L1`).
- **Changes made**: Changed `Assume \cref{res:A.6.2}.` to `Assume \cref{res:A.6.2} and the node gap.`

---

### 6. `res:P6.S5.R08` (`P6_S5_b.tex`) — **DEVIATION**

- **Lean evidence** (`Formalism/BasicNotions/DataDIVDefs.lean:59-88`, `Formalism/BasicNotions/DataParams₂.lean:232-235`, `Formalism/BasicNotions/KernelPlaceMeanBound.lean:16-28`):
  ```lean
  def nuRow (L : SizeData₂ D) (u : D.W) (j : ℕ) (ρ : D.what₂.Tau) (i : ℕ) : ℝ :=
    srcPar L u ρ i + wSz D j ρ - ((D.R.N (j - 1) + D.R.N j - 1 - 2 * i : ℤ) : ℝ) / 2

  def MAIN (L : SizeData₂ D) (u : D.W) : ℝ :=
    ∑ t ∈ L.Top, ((D.R.m : ℝ) * (ph (L.aTop t) - L.aTop t * L.logOm) - L.aTop t * Real.log (L.Tu u))
  ```
  Inside one statement (`P6_S5_b.tex:6-29`), `$t$` was used both for the odd rank $t$ of the point (`ranks $(k,m,t)$`, $N_j=k+j(t+1)$, $\tfrac12(t-2s)$, $n_V=r+t$) and for the dummy variable $t\in\Top$ ($a_t$, $\sum_{t\in\Top}$) (fault (d)); `$q$` (reserved globally for the auxiliary prime of the host) was bound as an integer quotient in $i=k+1+q(t+1)+s$; and $b',\eta,S_c$ (`res:P3.S4.R03`) and $\kappa_R(e)$ (`res:P3.S4.R15`~(H)) appeared in the display of (c) without being listed among the recalled data.
- **Changes made**: Renamed $t\in\Top$ to $\mathfrak t\in\Top$, renamed integer quotient $q$ to $l$ ($0\le l\le j-2$), and added $b',\eta,S_c$ and $\kappa_R(e)$ to the recalled quantities.

---

### 7. `res:P6.S5.R11.L3` (`P6_S5_b.tex`) — **DEVIATION**

- **Lean evidence** (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/FormOfClassSums.lean:18-34`):
  ```lean
  theorem form_of_classSums ... (U₁ U₂ : HW)
      ...
      (hsum : ∫ h in 𝓕B, ⟪Ψ U₁ h, Ψ U₂ h⟫_ℂ ∂μB = ∑ l, wt l * ⟪Ψ U₁ (s l), Ψ U₂ (s l)⟫_ℂ)
      (hi : ∀ b : ι, IntegrableOn (fun h => l2 𝓕G μG (fun g => κ h g (w b)) (F U₁) *
        starRingEnd ℂ (l2 𝓕G μG (fun g => κ h g (w b)) (F U₂))) 𝓕B μB) :
      ⟪LinearMap.adjoint ϑ U₁, LinearMap.adjoint ϑ U₂⟫_ℂ = ...
  ```
  In Lean, `U₁ U₂ : HW` are fixed before the hypotheses so (vii) is assumed only for that pair $(U_1,U_2)$, whereas the printed statement omitted $U_1,U_2\in H_W$ from its preamble and first wrote $U_1,U_2$ unquantified inside `Assume: ... (vii)` (alongside unquantified variables in (i)--(v)).
- **Changes made**: Added `and $U_1,U_2\in H_W$` to the preamble and made the universal quantifiers in (i)--(vi) explicit.

---

### 8. `res:P6.S6.R05.L1` (`P6_S6_a.tex`) — **DEVIATION** *(needs proof repair)*

- **Lean evidence** (`Development/AbelianVarietyTheory/Proofs/TwistedOperators/IsoTwistDetIrrShiftStatement.lean:7`, `IsoUnitaryIrrepConjDualStatement.lean:7`, `FinrankInvFunBranch.lean:127-128`):
  ```lean
  theorem _root_.GlobalTheory.T.iso_twist_detU_pow_irr_of_weight_shift :
    ∀ (n : ℕ) (c : ℤ) (lam lam' : DomWeight n), (∀ i, lam'.w i = lam.w i + c) →
      Iso (twist (detU n ^ c) (irr n lam)) (irr n lam')

  theorem _root_.GlobalTheory.T.iso_unitaryIrrep_conj_dual :
    ∀ (n : ℕ) (lam : DomWeight n), Iso ((irr n lam).comp (conjU n)) (irr n lam).dual

  theorem iso_twist_conj (n : ℕ) (α : ℤ) (mu : DomWeight n) :
    Iso (twist (detU n ^ α) ((irr n mu).comp (conjU n))) (irr n (addW mu (-α))).dual
  ```
  All Lean roots of `res:P6.S6.R05.L1` quantify over `n : ℕ` (including $n=0$), and `res:P6.S6.R05`~(a) (`Let $N<N'$`, i.e.\ $0\le N<N'$) invokes `res:P6.S6.R05.L1`~(v) at $N$. Restricting `res:P6.S6.R05.L1` to $N\ge1$ omitted the $N=0$ case of its Lean roots and left `R05`~(a)'s proof uncovered at $N=0$.
- **Changes made**: Changed `Let $N\ge1$` to `Let $N\in\N$` (noting from `res:P5.S2.R15` that for $N=0$, $\nabla_0(\mu)=\C$ with trivial action of $\U(0)=\{1\}$). Because parts (i) and (ii) of the printed proof write $\mu_{N-1}$ (assuming $N\ge1$), added `Ledger` remark `rem:P6.S6.R05.L1.ledger` directly after the proof and reported `res:P6.S6.R05.L1` in `needs_proof_repair`.

---

### 9. `res:P6.S6.R09` (`P6_S6_a.tex`) — **WRONG**

- **Lean evidence** (`Development/AbelianVarietyTheory/Proofs/TwistedOperators/AdaptedFrameOrthonormal.lean:194-206` and `Development/AbelianVarietyTheory/Definitions/Divisors/BasePlaceNotMemChiGridBadPlaces.lean:425-430`):
  ```lean
  def toPair : ∀ p : Pair T, GA D (G.V p.small) → GA D (G.V p.big) → GA D (G.pS p) × GA D (G.pT p)
    | .chi _ _, g, h => (negGA _ h, g)
    | .top _ _, g, h => (g, h)
    ...

  W.om (.chi i D.R.m) (G.toPair (.chi i D.R.m) (ptGrid W g i) (ptGrid W g (i + 1)))
      (W.fock (.chi i D.R.m) (movedVec t S d) Q) =
    W.fock (.chi i D.R.m) (movedVec t S d) ((tr i).symm (colFock (rowEntries D sc.cGap) i g (tr i Q)))
  ```
  By `res:P6.S6.R08`~(b), a Weil datum $\mathsf W$ provides a representation $\omega_p$ on $G_\A(S_p)\times G_\A(T_p)$ for each *pair* $p=(S_p,T_p)$, and for the arrow $\mathrm{right}(i,m):V_{i,m}\to V_{i+1,m}$ the pair is $p=(-V_{i+1,m},V_{i,m})$, where $\rk V_{i+1,m}=N^{\rm C}_{i+1}\ne N^{\rm C}_i=\rk V_{i,m}$. The printed second display wrote $\omega(\mathrm{pt}_i(g),\mathrm{pt}_{i+1}(g))$, which passes arguments of the wrong ranks in reverse order (and omits the subscript $p$); in Lean, `G.toPair (.chi i D.R.m)` swaps them to `(negGA _ (ptGrid W g (i + 1)), ptGrid W g i)`, i.e.\ $\omega_p(\mathrm{pt}_{i+1}(g),\mathrm{pt}_i(g))$. Also, the domain of $t^{\rm R}_j$ was written `matrix variables of \mathrm{col}(\mu,j)` even though matrix variables belong to the $\mu$-independent pair $(V^{\rm top}_j,V^{\rm top}_{j+1})$.
- **Changes made**: Wrote `$(V^{\rm top}_j,V^{\rm top}_{j+1})$` in the domain of $t^{\rm R}_j$, named the pair $p$, and replaced the operators in the two displays by $\omega_p\big(\mathrm{pt}^{\rm top}_j(g),\mathrm{pt}^{\rm top}_{j+1}(g)\big)$ and $\omega_p\big(\mathrm{pt}_{i+1}(g),\mathrm{pt}_i(g)\big)$.

---

### 10. `res:P6.S6.R10a` (`P6_S6_a.tex`) — **DEVIATION**

- **Lean evidence** (`Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/ExistsMatchOver.lean:184`, `Development/AbelianVarietyTheory/Statements/HeckeThetaIntegrals/FormulaAt.lean:90`, `Development/AbelianVarietyTheory/Statements/HeckeThetaIntegrals/StepUnfold.lean:42-47`):
  ```lean
  def vK (t : T) (x : A.fam.amb.FR t) (a : Fin ch.n) : ℂ := vSum ch.W ch.S ch.rp ch.e t x a

  def oppPure (P : PolRow G × PolDown G) (d : SchRow G × SchDown G t) : PureT G (oppPath t D.R.m) :=
    Path.Fam.append (rowFam D.R.m D.R.m fun i => W.fock (.chi i D.R.m) (d.1 i) (P.1 i))
      (downFam t D.R.m D.R.m fun j => W.fock (.mu t D.R.m j) (d.2 j) (P.2 j))

  def oppTens (τi : PolRow G × PolDown G →₀ ℂ) (τf : SchRow G × SchDown G t →₀ ℂ) : TotT G (oppPath t D.R.m) :=
    τi.sum fun P c => τf.sum fun d c' => Finsupp.single (oppPure W t P d) (c * c')
  ```
  In (d), $v_K(\mu,z,\mathfrak i)$ was defined only `for a good rational point $z$ of the family datum at $\mu$`, whereas Lean defines `vK` for *all* rational points `x : A.fam.amb.FR t` (and `SumRatK` / `res:P6.S6.R10c`~(b) quantifies over all rational points $z$). In (f), $\varpi^{\rm pol}\otimes\varpi$ (`oppTens`) was used in `FlipAt` and `UnfoldAt` without being defined.
- **Changes made**: Changed `for a good rational point $z$` to `for any rational point $z$` in (d), and defined $\varpi^{\rm pol}\otimes\varpi$ explicitly in (f).

---

### 11. `res:P6.S6.R10b` (`P6_S6_b.tex`) — **DEVIATION**

- **Lean evidence** (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/CuspStepOfLargeFlipRun.lean:15` and `Development/AbelianVarietyTheory/Proofs/TwistedOperators/RangeSndRel.lean:21-23, 146-150`):
  ```lean
  def IsGridArrow (m : ℕ) (t : T) (a : Arrow T) : Prop :=
    (∃ i j, i < m ∧ j ≤ m ∧ a = .right i j) ∨ ∃ i j, i ≤ m ∧ j < m ∧ a = .down t i j

  def CuspStep (W : G.Weil) (M : Vol G) (ρ : RealMatch W) (t : T) : Prop :=
    ∀ a : Arrow T, IsGridArrow D.R.m t a → ∀ e, IsIdemSum e (locPl G t) → ∀ φ f, IsLocVec W a.pair e (vacOf ρ a) φ f →
      ∀ (Q : PolF D (G.pT a.pair).rank (G.pS a.pair).rank) (F : Fn G a.src), IsCuspListed W.θ a.src F →
        LiftConv W M a (W.fock a.pair f Q) F ∧ IsCuspListed W.θ a.tgt (liftA W M a (W.fock a.pair f Q) F)
  ```
  In part (b), $\mathsf M'$ was quantified (`for every twist $\mu$, every volume datum $\mathsf M'$ for $\mu$`), yet the conclusion wrote `the lift of $F$ along $\mathfrak a$ by $\mathrm{fock}(w,Q)$ converges` without specifying that both convergence and the lift are formed with $\mathsf M'$ ($\mathrm{Conv}^{\mathsf M'}_{\mathfrak a}$, $\mathrm{lift}^{\mathsf M'}_{\mathfrak a}$, rather than the volume datum $\mathsf M$ of $\mathsf{ch}$), and wrote `in the range of the grid` instead of explicit index ranges $i<m,j\le m$ and $i\le m,j<m$ (besides referencing `res:P6.S6.R10b.Inputs`, corrected below).
- **Changes made**: Made the index ranges $i<m,j\le m$ and $i\le m,j<m$ and the volume datum $\mathsf M'$ ($\mathrm{Conv}^{\mathsf M'}_{\mathfrak a}(\mathrm{fock}(w,Q);F)$ and $\mathrm{lift}^{\mathsf M'}_{\mathfrak a}(\mathrm{fock}(w,Q);F)$) explicit in (b).

---

### 12. `res:P6.S6.R10b.Inputs` (`P6_S6_b.tex`) — **WRONG**

- **Lean evidence** (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/BernsteinUnitaryProductIrreducible.lean:6-59`):
  ```lean
  structure ThetaLocalInputs : Prop where
    ...
    logDerOne : GlobalTheory.Mem.An.LogDerOne          -- line 28 (res:A.2.6)
    ...
    gKGlobalisation : GlobalTheory.Published.GKGlobalisation -- line 32 (rem:P14.S8.R03.ledger)
    ...
    strongApproxSU : GlobalTheory.Published.StrongApproxSU   -- line 34 (res:A.4.4, projected!)
    ...
  ```
  `res:P6.S6.R10b.Inputs` asserted that `GlobalTheory.FunPr.ThetaLocalInputs` is `the conjunction of 53 published theorems, each stated in the form used in Appendix A: ...`, but:
  1. It omitted `strongApproxSU` (`res:A.4.4`, strong approximation for $\SU$, which is actively projected on the proof path) and `logDerOne` (`res:A.2.6`, logarithmic derivative of primitive Dirichlet $L$-functions at $s=1$).
  2. It omitted `gKGlobalisation` (`AdmissibleClosure ∧ InfinitesimalEquivalence`, proved in the archive and documented in `rem:P14.S4.R16.hyps`, `rem:P14.S8.R03.ledger`, and Table `tab:B3-recF`, not in Appendix A).
  3. It erroneously listed `finiteness of automorphic forms (\cref{res:A.6.9})` (`AutomorphicFormsFiniteGL`), which is *not* one of the 53 fields of `ThetaLocalInputs` (`harishChandraFinite` for unitary groups is in `res:A.6.2`).
- **Changes made**: Rewrote `res:P6.S6.R10b.Inputs` to match the exact 53-statement inventory of `GlobalTheory.FunPr.ThetaLocalInputs` (the 52 Appendix A statements including `res:A.2.6` and `res:A.4.4`, without `res:A.6.9`, plus Harish-Chandra's $(\mathfrak g,K)$-globalisation for $\U(J_\epsilon)$ recorded in `rem:P14.S4.R16.hyps` and `rem:P14.S8.R03.ledger`).

---

### 13. `res:P6.S6.R11` (`P6_S6_b.tex`) — **WRONG** *(needs proof repair)*

- **Lean evidence** (`Development/AbelianVarietyTheory/Proofs/TwistedOperators/GenPerMove.lean:48-66` and `Development/AbelianVarietyTheory/Proofs/TwistedOperators/LeftCast.lean:21-25`):
  ```lean
  theorem genPer_move ...
      (hξ : ∀ ξ, ∀ γ ∈ GQ (ch.G.V (.top 0)), ∀ g,
        pairVec (coefPlus ch.G ch.W.θ) ξ (ch.col a) (γ * g) = pairVec (coefPlus ch.G ch.W.θ) ξ (ch.col a) g)
      ...
      (h2 : ∀ i : Fin D.R.m, ch.W.om (.chi i D.R.m) (ch.G.toPair (.chi i D.R.m) (ptGrid ch.W g i) (ptGrid ch.W g (i + 1)))
          (ch.W.fock (.chi i D.R.m) (movedVec t ch.S.toGridChoice (d.2 i)) (Q.2 i)) =
        ch.W.fock (.chi i D.R.m) (movedVec t ch.S.toGridChoice (d.2 i)) (Q'.2 i)) ...
  ```
  1. In both (iii) and (iv), the printed statement wrote $\langle\xi,\mathrm{col}(\mathfrak i)\rangle$ for a function on $G_\A(V^{\rm top}_0)$. By `res:P6.S6.R08`~(b),(d), $\mathrm{col}(\mathfrak i)$ is defined only on the finite-adelic image $G_f(V^{\rm top}_0)$, whereas `pairVec (coefPlus ch.G ch.W.θ) ξ (ch.col a)` is $\langle\xi,\mathrm{ext}^+\mathrm{col}(\mathfrak i)\rangle\colon h\mapsto\xi(\rho^+(h^{-1})\mathrm{col}(\mathfrak i)(h_f))$ on $G_\A(V^{\rm top}_0)$.
  2. In (iii), the second display wrote $\Weil\bigl(\mathrm{pt}_i(g),\mathrm{pt}_{i+1}(g)\bigr)$, repeating the ill-typed unswapped argument order of `res:P6.S6.R09` instead of $\omega_p\bigl(\mathrm{pt}_{i+1}(g),\mathrm{pt}_i(g)\bigr)$ for $p=(-V_{i+1,m},V_{i,m})$ (`G.toPair (.chi i D.R.m)`).
- **Changes made**: Replaced $\langle\xi,\mathrm{col}(\mathfrak i)\rangle$ with $\langle\xi,\mathrm{ext}^+\mathrm{col}(\mathfrak i)\rangle$ in (iii) and (iv), and replaced $\Weil(\mathrm{pt}^{\rm top}_j(g),\mathrm{pt}^{\rm top}_{j+1}(g))$ and $\Weil(\mathrm{pt}_i(g),\mathrm{pt}_{i+1}(g))$ with $\omega_p(\mathrm{pt}^{\rm top}_j(g),\mathrm{pt}^{\rm top}_{j+1}(g))$ and $\omega_p(\mathrm{pt}_{i+1}(g),\mathrm{pt}_i(g))$ in (iii). Because the printed proof still writes the unextended shorthand $\langle\xi,\mathrm{col}(\mathfrak i)\rangle(h\kappa_0)$ (and has the index typo $\kappa_p=\mathrm{pt}^{\rm top}_n(g)$ for $\mathrm{pt}^{\rm top}_p(g)$), added `Ledger` remark `rem:P6.S6.R11.ledger` directly after the proof and reported `res:P6.S6.R11` in `needs_proof_repair`.
