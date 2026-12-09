# Statement audit, batch FA6_05 (30 Nov 2026)

Scope: the 39 labels listed in the batch scope across `sections/P6_S7_a.tex` (10), `sections/P6_S7_b.tex` (10), `sections/P6_S7_c.tex` (11), `sections/P6_S7_d.tex` (7), and `sections/P6_S8_a.tex` (1). Every printed statement was compared against the Lean statement of the first root named on its `\Lean` line (`rhq.py sig/src/file`) and unfolded through all underlying definitions, structures, and predicates in `lean-archive/lean/src`. Nothing outside the 39 listed results was modified.

Files changed:
- `sections/P6_S7_a.tex` (CRLF preserved): `res:P6.S7.R02`, `res:P6.S7.R03` (plus `Ledger` remark after proof), `res:P6.S7.R05.L1`, `res:P6.S7.R05.L2`, `res:P6.S7.R05.L2.rem`, `res:P6.S7.R05`, `res:P6.S7.R06`.
- `sections/P6_S7_b.tex` (CRLF preserved): `res:P6.S7.R13.L1` (plus `Ledger` remark after proof), `res:P6.S7.R13.L2`, `res:P6.S7.R13`, `res:P6.S7.R14.L4`.
- `sections/P6_S7_c.tex` (CRLF preserved): `res:P6.S7.R18.L2`, `res:P6.S7.R18.L11`, `res:P6.S7.R18`, `res:P6.S7.R19`.
- `sections/P6_S7_d.tex` (LF preserved): `res:P6.S7.R21.L5`, `res:P6.S7.R22.use`.
- `sections/P6_S8_a.tex` (LF preserved): no changes (byte-identical to `build/scratch_audit_FA6_05/P6_S8_a.orig.tex`).

Recompilation (`build_section.py`):
- `P6_S7_a_audit`: OK, 32 pages, 0 undefined control sequences, 0 multiply defined labels (66 undefined cross-section references).
- `P6_S7_b_audit`: OK, 25 pages, 0 undefined control sequences, 0 multiply defined labels (78 undefined cross-section references).
- `P6_S7_c_audit`: OK, 22 pages, 0 undefined control sequences, 0 multiply defined labels (59 undefined cross-section references).
- `P6_S7_d_audit`: OK, 19 pages, 0 undefined control sequences, 0 multiply defined labels (74 undefined cross-section references).

Counts: **39** audited; **22** `EXACT`; **7** `DEVIATION`; **10** `WRONG`; **0** `NOT CHECKED`; **17** statements corrected; **2** needing proof repair (`res:P6.S7.R03`, `res:P6.S7.R13.L1`).

---

## Table

| id | first Lean root | verdict | what differed | what you changed |
|---|---|---|---|---|
| `res:P6.S7.R01` | `GlobalTheory.SqTop.LNe` | EXACT | Correctly proved stronger form: pointwise clauses (a),(b) drop `(Rec)` and strip-boundedness of completed $L$-functions (`CompletedLBoundedInStrips`), and grid-form sentence assumes only CM field $E$ and CM type $\Phi$ rather than full `FieldDat`. | -- |
| `res:P6.S7.R01.rem` | *(remark; `GlobalTheory.SqTop.FieldDat`, `lNe_of_functionalEquation`, `completedLBoundedInStrips`)* | EXACT | -- (all clauses of `FieldDat` and the status of `(H1)`--`(H4)` in `IsHeckeL` / `CompletedLBoundedInStrips` match Lean) | -- |
| `res:P6.S7.R02` | `GlobalTheory.NormRatio.theta_lift_petersson_norm_eq_rallis_integral` | WRONG | Relied on out-of-scope `(N5)` and `(N6)`, which omitted `oddE0`, `HeckeU`, `WeilO` on $\mathcal P$ (in particular leaving $e_0$ unnormalised, so scaling $e_0\mapsto\lambda e_0$ scales LHS by $\abs{\lambda}^2$ while leaving $N_{\rm vac}(\mathsf a,\mathsf d)$ unchanged, falsifying the identity, and mis-citing $\vartheta_{t_0}$ to `res:P6.S2.R03` instead of `res:P6.S2.R06b`) and omitted from `IsExact` standard $\psi$ of sign $-1$, admissible $\vartheta$ (`IsInfFam`), finite-part exponents $(\varsigma,-\varsigma')$, scale law $r_X\overline{r_X}\,N\mathfrak c_K=1$ (`IsScale`), the definition of `Reads` (mis-cited to `res:P6.S2.R03`), and the formula for $\mathrm{per}(\delta,r_X,\rho)$. | Supplemented `(N5)` and `(N6)` directly inside `res:P6.S7.R02` with all clauses of `NormSum.Pair` and `NormExact.IsExact`. |
| `res:P6.S7.R03` | `GlobalTheory.NormRatio.petersson_norm_bottom_theta_lift_eq` | WRONG | Inherited `(N5)` without the `Pair` axioms (`oddE0`, `HeckeU`, `WeilO`); rescaling $e_0$ falsifies (a). | Specified definite theta pairs as in `res:P6.S7.R02` in the preamble and in (c); added `Ledger` remark after proof noting that out-of-scope `res:P6.S7.R03.L1` (`exists_isExact`) applied in Steps 2 and 4 must also supply the supplemented exactness clauses of `res:P6.S7.R02`; reported in `needs_proof_repair`. |
| `res:P6.S7.R03.rem` | *(remark; `GlobalTheory.SqTop.NormSmall`)* | EXACT | -- (`NormSmall` has 0 users in the archive and matches the stated formula) | -- |
| `res:P6.S7.R05.L1` | `GlobalTheory.T.bottom_thetaIntegral_classSum_formula` | WRONG | Inherited `(N5)` without `Pair` axioms (`HeckeU.aut` on $\chi'_{\mathcal P}$ is needed to tie $\nu_{\mathfrak s,i,j}^{-1}$ to $n'_\rho$ and real invariance of the minor kernel). | Specified `(with definite theta pairs as in \cref{res:P6.S7.R02})`. |
| `res:P6.S7.R05.L2` | `GlobalTheory.T.bottomTheta_kernel_finiteDimensional` | WRONG | (1) Quantified `and all \delta, t_0: there are \Omega_0,\Omega_2 ... for every bottom pair (\mathcal P,\mathcal P')` without tying $(\mathcal P,\mathcal P')$ to those $\delta,t_0$ (whereas $\Omega_0,\Omega_2$ depend on $\delta,t_0$), and left tuples of minors $\Sigma,\Sigma'$ unquantified; (2) inherited `(N5)` without `Pair` axioms (scaling $e_0$ by $\pi$ at one twist falsifies algebraicity of $u_{\mathfrak s}$). | Added `with these $\delta,t_0$` and `(with definite theta pairs as in \cref{res:P6.S7.R02})`, and quantified `for all tuples of minors $\Sigma$ of $\mathcal P$ and $\Sigma'$ of $\mathcal P'$`. |
| `res:P6.S7.R05.L2.rem` | *(remark; `GlobalTheory.T.weil_datum_finite_part_moves_vacuum_as_theta_model`)* | WRONG | Claimed the general statement uses "standard frames" and `(N6)`'s undefined reading/scale, whereas `Setup` + `vacuum_move_reads` has no global frame embeddings $\iota_{\mathsf A},\iota_{\mathsf B}$ and holds for any curve ideal $\mathfrak c\subseteq\cO_K$ with $\delta^{12}=\Delta(\phi_0(\mathfrak c))$, $r_X\overline{r_X}\,N\mathfrak c_K=N\mathfrak c$, and $(e_0,\omega_{\mathcal P},\chi_{\mathcal P},\chi'_{\mathcal P})$ satisfying `oddE0` and `WeilO` for $\mathrm T_{\mathfrak c,\delta}$ under `(Inp)`. | Rewrote `res:P6.S7.R05.L2.rem` to state the exact hypotheses of `weil_datum_finite_part_moves_vacuum_as_theta_model` referencing `res:P6.S7.R02`. |
| `res:P6.S7.R05` | `GlobalTheory.T.theta_bottom_formula_large` | WRONG | Inherited `(N5)` without `Pair` axioms (scaling $e_0$ by $\pi$ falsifies algebraicity in (a),(b); missing `HeckeU.aut` falsifies weight equality in (c)). | Specified `(with definite theta pairs as in \cref{res:P6.S7.R02})` in (a) (inherited by (b) and (c)). |
| `res:P6.S7.R06` | `GlobalTheory.T.exists_factor_of_isStageC` | DEVIATION | Omitted `for \mathbf W on \mathfrak T` on grid choice $\mathsf S$ (`GridChoice W Set.univ`, needed for `NumbersIn` at $\mathfrak t_0$), and quantified existence of entire $L$-functions $(\Lambda_{\mathfrak t})$ over (a), (e), (f) where Lean assumes them only in (b), (c) (and (d)). | Added `for $\mathbf W$ on $\mathfrak T$` on $\mathsf S$ and restricted the $(\Lambda_{\mathfrak t})$ quantifier to `in (b) and (c)`. |
| `res:P6.S7.R07` | `GlobalTheory.SqTower.tower_alt_bis` | EXACT | Correctly proved stronger form: assumes only `R01(a)` in grid form (rather than full `(H2),(H3)` + `FieldDat`) and explicitly states non-vanishing of the denominators. | -- |
| `res:P6.S7.R13.L1` | `GlobalTheory.T.given_opposite_gridPaths_and_determined_by_edges` | DEVIATION | Fault (c) + edge range: stated the monotone path sequence $p_{im+j}$ instead of the first two Lean roots (`given_opposite_gridPaths_and_determined_by_edges` and `gridPath_cut_at_square_swap_route`), and omitted $m\ge1$ for $0\le i<m$ and $i+1<m$ in $k=im+m=(i+1)m+0$ and `for \mathfrak t` on $A_k,B_k$. | Added part (a) stating the first two Lean roots (for $m\ge0$) and kept $p_k$ as part (b) with $m\ge1$, $i+1<m$, and `paths for $\mathfrak t$`; added `Ledger` remark after proof and reported in `needs_proof_repair`. |
| `res:P6.S7.R13.L2` | `GlobalTheory.T.gridSquareFlip_smallRoute_eq_inv_smul_bigRoute` | DEVIATION | Quantified $\exists \mathcal Q^{(ij)}$ inside $\forall \mathfrak t,c,A,B,(T_w)_w,\tau$ (with prose "depending only on $\mathcal Q,\mathfrak r$ and $(i,j)$") instead of using the explicit map $\mathcal Q\mapsto\mathcal Q^{(ij)}$ (`flipPolE`) of `(N12)`, and omitted `for \mathfrak t` on paths $A,B$. | Specified `paths for $\mathfrak t$` and `with $\mathcal Q^{(ij)}$ as in (N12)`. |
| `res:P6.S7.R13` | `GlobalTheory.FlipRun.twist_sign_flip_succ` | WRONG | Fault (a): inside the property of a single choice $ch$, `(z_{\mathfrak t}\,c_{\rm tot}(\mathfrak t))^{-1}` in (b) is ill-defined in ordinary mathematics when $c_{\rm tot}(\mathfrak t)=0$ (Lean's `FlipAt` uses $0^{-1}=0$), whereas under `res:P6.S6.R10c(c)` (`ConstK`) Lean proves $c_{\rm tot}(\mathfrak t)\ne0$. | Added `$c_{\rm tot}(\mathfrak t)\ne0$` to the conclusion on $ch$ and adjusted line 201 (`this gives the statement StepFlip`). |
| `res:P6.S7.R14.L1` | `GlobalTheory.Grow.IsQuotIntL1` | EXACT | -- (all clauses (a)--(g) match `IsQuotIntL1`, `IsIterInt`, and their lemmas) | -- |
| `res:P6.S7.R14.L2` | `GlobalTheory.T.quotientIntegral_finitelyManyCells_weightedSum` | EXACT | Correctly proved stronger form: drops unused right-invariance of $\mu$ / $\mu_i$, gives explicit $w(b)=\mu(K)/\rho(R\cap bKb^{-1})$ in (a), and allows arbitrary base point $h\in\mathbf G$ in (b). | -- |
| `res:P6.S7.R14.L3` | `GlobalTheory.T.quotientIntegral_vanish_of_commutingProduct` | EXACT | -- | -- |
| `res:P6.S7.R14.L4` | `GlobalTheory.T.isIteratedInvariantIntegral_vanish_of_inner_vanish` | DEVIATION | Assumed Haar measures $\rho_i,\mu_i,\rho'_i,\mu'_i$ for all $i\in I$ rather than only $i\in l$ (`∀ i ∈ l, ...`), which is weaker than Lean and mismatches `res:P6.S7.R14` where $A_i,B_i,R_i$ are closed and carry Haar measures only for $i\in l$. | Added `\textup{($i\in l$)}` to the Haar-measure hypothesis. |
| `res:P6.S7.R14` | `GlobalTheory.T.cellSumRelationsPassToIntegrals_proof` | EXACT | -- | -- |
| `res:P6.S7.R15` | `GlobalTheory.RowChain.twisted_iterate_eq_linear` | EXACT | Correctly proved stronger form in (c): proved for every choice (`grpAt_all`), not only eventually. | -- |
| `res:P6.S7.R18.L1` | `GlobalTheory.T.definitePeriod_depends_on_productFunction` | EXACT | Correctly proved stronger form holding at thresholds $C_0=x_0=0$ for any choice with totally definite nodes $X\ne\mathrm{top}_m$. | -- |
| `res:P6.S7.R18.L2` | `GlobalTheory.T.rowTest_definitePeriod_change_of_measures` | DEVIATION | Omitted quantification over the twist $\mathfrak t$ (which enters $\mathrm{per}_M$ via the column Weil representations though suppressed from the notation) and over $P^{\mathrm{row}}$. | Quantified `Let $\mathfrak t$ be a twist` and `for every $P^{\mathrm{row}}$`. |
| `res:P6.S7.R18.L5` | `GlobalTheory.T.tiltedPoints_covered_by_representativeCells` | EXACT | -- | -- |
| `res:P6.S7.R18.L6` | `GlobalTheory.T.singleCosetOffTwistPlaces_largeDepth` | EXACT | -- | -- |
| `res:P6.S7.R18.L7` | `GlobalTheory.T.rowTest_support_families_staircase_cosets` | EXACT | -- | -- |
| `res:P6.S7.R18.L8` | `GlobalTheory.T.unfolded_vacua_real_up_to_twist_large_depth` | EXACT | -- | -- |
| `res:P6.S7.R18.L9` | `GlobalTheory.RowFlatAsm.flatAt_big` | EXACT | -- | -- |
| `res:P6.S7.R18.L10` | `GlobalTheory.T.cell_masses_against_level_volumes_large_depth` | EXACT | Correctly proved stronger form (`M = \varsigma M'` includes positivity of $\varsigma_X$ and Haar property at definite nodes). | -- |
| `res:P6.S7.R18.L11` | `GlobalTheory.T.periodReductionToFockVectors_large_depth` | WRONG | Assumed $\mathrm{Fin}(\mathfrak t,\mathscr X_{\mathsf a})$, defined on lines 53--54 as "the conjunction of the finiteness conditions of `res:P6.S6.R10a`", omitting the non-finiteness clause `SumOK.vec` (`S.Z.HasVec`) of `SumOK`; without `HasVec`, `S.Z.vec` in `movedVec` / $\mathrm{defTot}$ is an unspecified `Classical.choose` junk vector and `FockAt` is false. | Replaced $\mathrm{Fin}(\mathfrak t,\mathscr X_{\mathsf a})$ by $\mathrm{SumOK}(\mathfrak t,\mathscr X_{\mathsf a})$ (`res:P6.S6.R10a(d)`). |
| `res:P6.S7.R18` | `GlobalTheory.RowFlatAsm.flatAt_big` | WRONG | (1) Part (iv) (`ValAt`) assumed $\mathrm{Fin}(\mathfrak t,\mathscr X_{\mathsf a})$ instead of full $\mathrm{SumOK}(\mathfrak t,\mathscr X_{\mathsf a})$ (missing `HasVec`, falsifying (iv)); (2) omitted the conclusion `FlatAt` (`res:P6.S7.R18.L9`) of the first Lean root `flatAt_big`, and left $\mathfrak t,\mathscr X$ unquantified in (iii). | Added `satisfying the flat dictionary of \cref{res:P6.S7.R18.L9}`, quantified $\mathfrak t,\mathscr X$ in (iii), and replaced $\mathrm{Fin}$ in (iv) by $\mathrm{SumOK}(\mathfrak t,\mathscr X_{\mathsf a})$ (`res:P6.S6.R10a(d)`, noting `Fin` shorthand in the proof). |
| `res:P6.S7.R19` | `GlobalTheory.RowUnfLast.twisted_theta_integral_unfolding` | WRONG | Assumed eventual $\mathrm{Fin}(\mathfrak t,\mathscr X_{\mathsf a})$ instead of eventual $\mathrm{SumOK}(\mathfrak t,\mathscr X_{\mathsf a})$ (`SumOKK`, `res:P6.S6.R10a(d)`), omitting `HasVec`, `wts`, `br`, `read` needed by `R18(iv)` and `res:P6.S6.R12`. (Explicit finiteness of the sum is a proved strengthening.) | Replaced $\mathrm{Fin}(\mathfrak t,\mathscr X_{\mathsf a})$ by $\mathrm{SumOK}(\mathfrak t,\mathscr X_{\mathsf a})$ (`res:P6.S6.R10a(d)`, noting `Fin` shorthand in the proof). |
| `res:P6.S7.R21.L1` | `GlobalTheory.DefiniteClassReal.integral_eq_finClSum_avg` | EXACT | Correctly proved stronger form (adds continuity, boundedness, integrability, arbitrary class representatives, explicit $[K:J]$, and regrouping identity). | -- |
| `res:P6.S7.R21.L2` | `GlobalTheory.JetsOne.glue` | EXACT | Correctly proved stronger form (adds absolute convergence of every integral and arbitrary class representatives). | -- |
| `res:P6.S7.R21.L3` | `last_functional_compatible (private)` | EXACT | -- (matches private `last_functional_compatible` in `ColReal.lean` and `GlobalTheory.TopIntegral.real_average`) | -- |
| `res:P6.S7.R21.L4` | `GlobalTheory.JetsOne.col_real` | EXACT | -- (conjunction of `col_real` and the 12 companion roots on the `\Lean` line, verified clause by clause) | -- |
| `res:P6.S7.R21.L5` | `GlobalTheory.T.normalisedKernelExpansionSum_levelInvariant` | DEVIATION | Parts (a)--(d) specialised `normalisedKernelExpansionSum_levelInvariant` from an arbitrary grid choice `S : GridChoice W U` on a twist subset $U$ ($t\in U$) over `(G, W)` to the grid choice of a full choice `ch : Choice R`. (Part (e) is a proved strengthening dropping redundant `SumOKK` via `res:P6.S6.R10c(a)`.) | Generalised (a)--(d) to any grid datum $G$, Weil datum $\mathbf W$, and grid choice $\mathsf S$ on a set $U$ of twists with $t\in U$ (noting $ch$ as an instance). |
| `res:P6.S7.R21` | `GlobalTheory.T.twisted_pairing_identity` | EXACT | Correctly proved stronger form: drops the redundant `SumOKK` hypothesis (derived in the proof from `res:P6.S6.R10c(a)`) and also concludes `StepJets`. | -- |
| `res:P6.S7.R22.use` | `GlobalTheory.RowTestAssembly.test_vector_at_datum_of_join` | DEVIATION | Summarised `test_vector_at_datum_of_join` while omitting Green's parametrisation (`GreenCuspidal`), separation of period functionals (`FunctionalsSeparate`, `res:P6.S9.R06`), existence of bottom triangles (`triEx_holds_alt`), and the join statements (`JoinOut`, `res:P13.S5.R05`), and wrote `row test` instead of `row test at pinned data` (`AtDat`). | Added Green's parametrisation, separation of period functionals (`res:P6.S9.R06`), existence of bottom triangles, the join statements (`res:P13.S5.R05`), and `at pinned data`. |
| `res:P6.S8.R01` | `GlobalTheory.CuspMult.cuspMult` | EXACT | -- (all 22 declarations on the `\Lean` line unfolded and matched clause by clause) | -- |

---

## Details and Lean Evidence for Every DEVIATION and WRONG

### 1. `res:P6.S7.R02` (`WRONG`, corrected)
- **Lean root**: `GlobalTheory.NormRatio.theta_lift_petersson_norm_eq_rallis_integral` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/ThetaLiftPeterssonNormEqRallisIntegral.lean:38-47`):
  ```lean
  theorem theta_lift_petersson_norm_eq_rallis_integral
      (hP : GlobalTheory.FunPr.ThetaLocalInputs) (hI : GlobalTheory.NormSum.Inp D)
      (h : IsExact P X r) (hX : IsDict P X)
      {K₀ : Subgroup (GL (Fin X.B.rank) (Lev.EAf D))} {μ₀ : Measure (GA D X.B)}
      (hK : IsMaxLevel X.toFrame K₀ μ₀) {𝔪 : Ideal (𝓞 D.host.E)} {Sf : Finset (FinPl D)} {o : ℕ}
      (hm : GoodMod D 𝔪 Sf) (hstd : IsStdDatum P 𝔪 o)
      (ho : o + P.a ≤ P.d) (ha : 1 ≤ P.a) (had : P.a < P.d)
      (hu : GlobalTheory.LFun.UnrOff X.χB (Sf : Set (FinPl D))) (Λ : ℂ → ℂ)
      (hΛ : ∀ s, GlobalTheory.Cont.HolValueAt (GlobalTheory.LFun.charL X.χB⁻¹ (Sf : Set (FinPl D))) s (Λ s))
      (T : Tup D P.a P.d P.n) :
      GlobalTheory.Cusp.petersson X.B μ₀ (X.lift T) (X.lift T) = ...
  ```
  with `(P : GlobalTheory.NormSum.Pair D ⊤ δ t0 Q)` (`NormSumPairRankZeroOfCurveCoordNorm.lean:121-150`) and `(h : GlobalTheory.NormExact.IsExact P X r)` (`IsCongLevelIntG.lean:79-88`).
- **Lean structures unfolded**:
  - `Pair D cc δ t0 Q` carries `vac : oddE0 D cc δ t0 a d e0` (`StandardLatticesGL3.lean:496-501`) and `W : WeilO D cc δ a d e0` (`StandardLatticesGL3.lean:443-471`) with characters `chV : HeckeU D a`, `chV' : HeckeU D d` (`StandardLatticesGL3.lean:409-419`). In particular, `oddE0` requires `normSq D (tor0 D cc δ) (La0 ...) e0 = nrm1Sq (lamOf D cc δ) (GL3Theta.th0 (lamOf D cc δ) t0) ^ (fF D * a * d) = vacNorm`, `e0 ∈ Th`, `CoefIn D e0 Qbar`, `ThetaVectorUpToUnits`, and `LocForm`; `WeilO` requires `e0 ≠ 0`, `ep, ep' ∈ {1, -1}`, representation laws on `TT`, Heisenberg compatibility `lift` (`CloseTo`), `inert` on `SuppInert`, and `split` on `SuppSplit` via `Iop`.
  - `IsExact P X r` (`IsCongLevelIntG.lean:22-34, 60-62, 79-88`) requires `IsStdFrame`, `IsInfFam X.θ` (`StandardLattice.lean:228-230`), `IsWeilDatumO X.ψ ...` (which includes `IsStdChar D X.ψ (-1)`), `HasFinPart X.χA P.W.chV P.W.ep`, `HasFinPart X.χB P.W.chV' (-P.W.ep')`, `IsScale D ⊤ r` (`r * conj r * absNorm ccK = 1`), `Reads X.ψ X.θ X.rkA X.rkB ⊤ δ r P.F X.vac`, and `X.c₁ = ∏ τ, period D δ r τ ^ (P.a * P.n τ)` with `period D δ r τ = δ * embT D τ r / √(2π * ‖φ₀ xi0‖)`.
- **Fault**: Out-of-scope `(N5)` (`P6_S7_a.tex:54`) omitted `oddE0`, `HeckeU`, and `WeilO` (leaving $e_0$ unnormalised, so $e_0\mapsto\lambda e_0$ scales $\Phi_\Sigma$ by $\lambda$ and the LHS by $\abs{\lambda}^2$ while leaving $N_{\rm vac}(\mathsf a,\mathsf d)$ fixed, making the identity false, and mis-citing $\vartheta_{t_0}$ to `res:P6.S2.R03` instead of `res:P6.S2.R06b`), and out-of-scope `(N6)` (`P6_S7_a.tex:75`) omitted `IsStdChar`, `IsInfFam`, `IsScale` (without which $r_X L_{\mathsf B}^{\rm std}$ is not self-dual), the definition of `Reads` (mis-cited to `res:P6.S2.R03`, which has no adelic reading), the finite-part exponents $(\varsigma,-\varsigma')$, and the formula for $\mathrm{per}(\delta,r_X,\rho)$.
- **Change**: Supplemented `(N5)` and `(N6)` inside `res:P6.S7.R02` with all clauses of `Pair` and `IsExact`. Proof of `res:P6.S7.R02` needs no repair.

### 2. `res:P6.S7.R03` (`WRONG`, corrected; `Ledger` remark added, `needs_proof_repair`)
- **Lean roots**: `GlobalTheory.NormRatio.petersson_norm_bottom_theta_lift_eq` (`PeterssonNormBottomThetaLiftEq.lean:29-42`), `GlobalTheory.NormBigNe.big_theta_petersson_norm_ne_zero`, `GlobalTheory.NormBigProof.normBig_alt` (`GlobalTheory.SqTop.NormBig`).
- **Fault**: Takes `(P P' : Pair D ⊤ δ t0 Q)` with `IsBottom ... P P'`. Under `(N5)` alone, rescaling $e_0$ scales $\norm{\mathcal P}$ by $\abs{\lambda}^2$ while leaving $\mathcal N$ unchanged, falsifying (a).
- **Change**: Specified `(with definite theta pairs as in \cref{res:P6.S7.R02})` in the preamble and `(as in \cref{res:P6.S7.R02})` in (c). Added a `Ledger` remark after `\end{proof}` noting that Steps 2 and 4 invoke out-of-scope `res:P6.S7.R03.L1` (`GlobalTheory.NormExact.exists_isExact`) to feed into `res:P6.S7.R02`, so `R03.L1` still has to state the supplemented exactness clauses of `res:P6.S7.R02`. Reported under `needs_proof_repair`.

### 3. `res:P6.S7.R05.L1` (`WRONG`, corrected)
- **Lean root**: `GlobalTheory.T.bottom_thetaIntegral_classSum_formula` (`BottomThetaIntegralClassSumFormulaStatement.lean:15-28`).
- **Fault**: Quantifies over `(P P' : Pair D ⊤ δ t0 Q)` with `IsBottom`. Without `Pair`'s `HeckeU.aut` law on $\chi'_{\mathcal P},\chi'_{\mathcal P'}$, the finite-idele condition $\chi'^{\varsigma'}_{\mathcal P}=\nu_{\mathfrak s,i,j}^{-1}$ in `(N5)` does not determine the infinity exponents $n'_\rho$ or weights $w_\rho$, so compact real invariance of the minor Fock vector fails and the class-sum formula is false.
- **Change**: Added `(with definite theta pairs as in \cref{res:P6.S7.R02})`.

### 4. `res:P6.S7.R05.L2` (`WRONG`, corrected)
- **Lean root**: `GlobalTheory.T.bottomTheta_kernel_finiteDimensional` (`BottomThetaKernelFiniteDimensionalStatement.lean:16-31`):
  ```lean
  ∀ δ t0, ∃ Ω₀ Ω₂ : ℂ, Ω₀ ≠ 0 ∧ Ω₂ ≠ 0 ∧
    ∀ (s : Tup) (Q : ℕ) (P P' : Pair D ⊤ δ t0 Q), IsBottom ... s (modT G s) P P' →
      ∃ u u' : ℂ, ... ∧ (∀ (T : Tup D P.a P.d P.n) ..., thetaKO ... = Ω₀ * u * ...) ∧
        (∀ (T' : Tup D P'.a P'.d P'.n) ..., thetaKO ... = Ω₂ * u' * ...)
  ```
- **Fault**: (1) Line 338 quantified `and all \delta, t_0: there are \Omega_0,\Omega_2\in\C^\times such that for every twist \mathfrak s and every bottom pair (\mathcal P,\mathcal P') ...` without restricting $(\mathcal P,\mathcal P')$ to those $\delta,t_0$ (making $\Omega_0,\Omega_2$ independent of $(\delta,t_0)$ as $(\mathcal P,\mathcal P')$ varies, which is false), and omitted quantification over tuples of minors $\Sigma,\Sigma'$; (2) inherited `(N5)` without `Pair` axioms (scaling $e_0$ by $\pi$ at one twist falsifies algebraicity of $u_{\mathfrak s}$).
- **Change**: Added `with these $\delta,t_0$` and `(with definite theta pairs as in \cref{res:P6.S7.R02})`, and quantified `for all tuples of minors $\Sigma$ of $\mathcal P$ and $\Sigma'$ of $\mathcal P'$`.

### 5. `res:P6.S7.R05.L2.rem` (`WRONG`, corrected)
- **Lean root discussed**: `GlobalTheory.T.weil_datum_finite_part_moves_vacuum_as_theta_model` (`WeilDatumFinitePartMovesVacuumAsThetaModelStatement.lean:19-28`):
  ```lean
  theorem weil_datum_finite_part_moves_vacuum_as_theta_model
      (hI : GlobalTheory.NormSum.Inp D) (hS : Setup ψ θ S T cc δ r)
      (ht0 : GL3Theta.IsTwoTorsionPointUnkilled D (lamOf D cc δ) t0)
      (hev : Even (a * d)) (hvac : oddE0 D cc δ t0 a d e0) (W : WeilO D cc δ a d e0)
      (hW : IsWeilDatumO ψ S T χS χT om) (hcS : HasFinPart χS W.chV W.ep)
      (hcT : HasFinPart χT W.chV' (-W.ep')) (hf0 : Reads ψ θ hS_rk hT_rk cc δ r e0 f0)
      (hg : IsFinPt S hS_rk g x) (hh : IsFinPt T hT_rk h y) :
      Reads ψ θ hS_rk hT_rk cc δ r (W.Om x y e0) (om g h f0)
  ```
- **Fault**: Claimed the statement uses "standard frames" and `(N6)`'s undefined reading/scale, whereas `Setup` has no global frame homomorphisms $\iota_{\mathsf A},\iota_{\mathsf B}$ (`IsFinPt` uses `finHom` directly on standard-Gram spaces $\mathsf A,\mathsf B$ with $\mathsf a\mathsf d$ even) and holds for any curve ideal $\mathfrak c\subseteq\cO_K$ with $\delta^{12}=\Delta(\phi_0(\mathfrak c))$ and $r_X\overline{r_X}\,N\mathfrak c_K=N\mathfrak c$ under `(Inp)`, `oddE0`, and `WeilO`.
- **Change**: Rewrote `res:P6.S7.R05.L2.rem` to state these exact hypotheses referencing `res:P6.S7.R02`.

### 6. `res:P6.S7.R05` (`WRONG`, corrected)
- **Lean roots**: `GlobalTheory.T.theta_bottom_formula_large` (`ThetaBottomFormulaLargeStatement.lean:15-26`), `theta_bottom_formula_small`, `rallis_bottom_minor_matching`.
- **Fault**: Inherited `(N5)` without `Pair` axioms (scaling $e_0$ by $\pi$ falsifies algebraicity of $u,u'$ in (a),(b); missing `HeckeU.aut` falsifies equal weights of $\mathcal P,\mathcal P'$ in (c)).
- **Change**: Added `(with definite theta pairs as in \cref{res:P6.S7.R02})` in (a) (inherited by (b) and (c)).

### 7. `res:P6.S7.R06` (`DEVIATION`, corrected)
- **Lean roots**: `GlobalTheory.T.exists_factor_of_isStageC` (`ExistsFactorOfIsStageCStatement.lean:14-18`), `witt_tower_norm_step_of_small_rank` (`WittTowerNormStepOfSmallRankStatement.lean:14-21`), `witt_tower_norm_step_of_large_rank`, `SqTower.descent`, `witt_tower_top_stage_theta_norm_formula`, `witt_tower_constant_ratio_eq_bottom`.
- **Fault**: Line 410 wrote `every grid choice \mathsf S with numbers in \sigma_0(\LL) at the base twist \mathfrak t_0` without specifying `for \mathbf W on \mathfrak T` (`S : GridChoice W Set.univ`, required for `S.NumbersIn LL embLL μ₀`), and quantified `every family (\Lambda_{\mathfrak t})_{\mathfrak t\in\mathfrak T} of entire L-functions` across (a), (b), (c), (e), (f), whereas `exists_factor_of_isStageC` (a), `witt_tower_top_stage_theta_norm_formula` (e), and `witt_tower_constant_ratio_eq_bottom` (f) do not assume existence of entire $L$-functions.
- **Change**: Added `for $\mathbf W$ on $\mathfrak T$` and restricted the $(\Lambda_{\mathfrak t})$ quantifier to `in (b) and (c)`.

### 8. `res:P6.S7.R13.L1` (`DEVIATION`, corrected; `Ledger` remark added, `needs_proof_repair`)
- **Lean roots**: `GlobalTheory.T.given_opposite_gridPaths_and_determined_by_edges` (`GivenOppositeGridPathsAndDeterminedByEdgesStatement.lean:13-15`) and `GlobalTheory.T.gridPath_cut_at_square_swap_route` (`GridPathCutAtSquareSwapRouteStatement.lean:13-15`):
  ```lean
  theorem given_opposite_gridPaths_and_determined_by_edges {D : GridBase} (G : GridDatum D) (t : D.Tup) :
      (OnGrid D.R.m t (givenPath G t) ∧ pathEdges (givenPath G t) = givenEdges D.R.m) ∧
      (OnGrid D.R.m t (oppPath G t) ∧ pathEdges (oppPath G t) = oppEdges D.R.m) ∧
      ∀ {u v} (hu : IsGridV D.R.m u) (hv : IsGridV D.R.m v) (p q : Path G t u v),
        OnGrid D.R.m t p → OnGrid D.R.m t q → pathEdges p = pathEdges q → p = q
  ```
- **Fault**: Fault (c) + range detail: printed only the monotone path family $p_{im+j}$ instead of the first two Lean roots ( mentioning them only in prose at the end of the proof), and omitted $m\ge1$ (at $m=0$ no $0\le i<m$ exists), $i+1<m$ in the overlap $k=im+m=(i+1)m+0$, and `for \mathfrak t` on $A_k,B_k$.
- **Change**: Added part (a) stating `given_opposite_gridPaths_and_determined_by_edges` and `gridPath_cut_at_square_swap_route` for any $m\ge0$, kept the monotone path family as part (b) with $m\ge1$, $i+1<m$, and `paths for $\mathfrak t$`, and placed a `Ledger` remark after `\end{proof}` noting that part (a) is only cited in the proof. Reported under `needs_proof_repair`.

### 9. `res:P6.S7.R13.L2` (`DEVIATION`, corrected)
- **Lean root**: `GlobalTheory.T.gridSquareFlip_smallRoute_eq_inv_smul_bigRoute` (`GridSquareFlipSmallRouteEqInvSmulBigRouteStatement.lean:13-15`, `OneFlip.lean:45-62`):
  ```lean
  ∀ {D T L sc G W} (B) (rm : RealMatch W) (t) (i j) (hi : i < D.R.m) (hj : j < D.R.m) (c : ℂ),
    c ≠ 0 → CommutesWith W B rm t i j c → ∀ A Bp, OnGrid D.R.m t A → OnGrid D.R.m t Bp →
    ∀ Q T_loc τ, ... → ∃ τ', Represents ... τ' ∧ ∀ M F, ... →
      liftT M (tensE Q τ) F = c⁻¹ • liftT M (tensE (flipPolE rm i j hi hj Q) τ') F
  ```
- **Fault**: Quantified $\exists \mathcal Q^{(ij)}$ inside $\forall \mathfrak t,c,A,B,\mathcal Q,(T_w)_w,\tau$ (with a prose side-condition "depending only on $\mathcal Q,\mathfrak r$ and $(i,j)$") instead of using the explicit map $\mathcal Q\mapsto\mathcal Q^{(ij)}$ (`flipPolE`) already defined in `(N12)`, and omitted `for \mathfrak t` on paths $A,B$ (`OnGrid D.R.m t`).
- **Change**: Added `for $\mathfrak t$` on $A,B$ and wrote `with $\mathcal Q^{(ij)}$ as in (N12), there is a tensor $\tau'$ along $p_b$ ...`.

### 10. `res:P6.S7.R13` (`WRONG`, corrected)
- **Lean roots**: `GlobalTheory.FlipRun.twist_sign_flip_succ` (`TwistedLiftFlipInvariant.lean:21-22`), `GlobalTheory.T.twisted_lift_flip_invariant`, `GlobalTheory.RowClaim.FlipAt` (`StepUnfold.lean:99-104`).
- **Fault**: Fault (a): inside "the choice $ch$ has the following property:", equation (b) wrote `(z_{\mathfrak t}\,c_{\rm tot}(\mathfrak t))^{-1}` without stating $c_{\rm tot}(\mathfrak t)\ne0$ for that choice $ch$. In Lean `FlipAt` uses total inversion $0^{-1}=0$, whereas in ordinary mathematics `(z_{\mathfrak t}\,c_{\rm tot}(\mathfrak t))^{-1}` is undefined when $c_{\rm tot}(\mathfrak t)=0$; under the hypothesis `res:P6.S6.R10c(c)` (`ConstK`), the proof (`(I6)` and `End`) establishes $c_{\rm tot}(\mathfrak t)\ne0$ for all $\mathfrak t$.
- **Change**: Added `$c_{\rm tot}(\mathfrak t)\ne0$` to the property of $ch$ and changed line 201 to `this gives the statement StepFlip`.

### 11. `res:P6.S7.R14.L4` (`DEVIATION`, corrected)
- **Lean root**: `GlobalTheory.T.isIteratedInvariantIntegral_vanish_of_inner_vanish` (`IsIteratedInvariantIntegralVanishOfInnerVanishStatement.lean:12-14`, `NestedVanish.lean:25-39`):
  ```lean
  (hSplit : ∀ i ∈ l, Split (H i) (A i) (B i) (R i) (K i))
  (hHaar : ∀ i ∈ l, (ρ i).IsHaarMeasure ∧ (μ i).IsHaarMeasure ∧ (ρ' i).IsHaarMeasure ∧ (μ' i).IsHaarMeasure)
  ```
- **Fault**: Assumed Haar measures on $R_i,H_i,R_i\cap B_i,B_i$ for all $i\in I$ rather than only $i\in l$ (and in `res:P6.S7.R14`, which invokes `R14.L4`, $A_i,B_i,R_i$ are closed and given Haar measures only for $i\in l$).
- **Change**: Added `\textup{($i\in l$)}` to the Haar-measure hypothesis.

### 12. `res:P6.S7.R18.L2` (`DEVIATION`, corrected)
- **Lean root**: `GlobalTheory.T.rowTest_definitePeriod_change_of_measures` (`RowTestDefinitePeriodChangeOfMeasuresStatement.lean:11-13`, `GlobalTheory.RowVal.VolAt` in `IsRealFam.lean:293-294`):
  ```lean
  def VolAt (ch : Choice R) : Prop :=
    ∀ (t : R.L.Tup) (M M' : VolDat ch.G) (s : Node ch.G → ℝ), ScaleOf ch.G M M' s →
      ∀ C Ψ Prow φ F, Good ch C Ψ → AutCont φ → AutCont F →
        per ch t M C Ψ Prow φ F = scaleProd ch.G s * per ch t M' C Ψ Prow φ F
  ```
- **Fault**: Omitted quantification over the twist $\mathfrak t$ (which enters $\mathrm{per}_M$ via the column Weil representations $\omega_j$ on `P6_S7_c.tex:78`, though suppressed from the notation $\mathrm{per}_M$) and over $P^{\mathrm{row}}$.
- **Change**: Quantified `Let $\mathfrak t$ be a twist` and `for every $P^{\mathrm{row}}$`.

### 13. `res:P6.S7.R18.L11` (`WRONG`, corrected)
- **Lean root**: `GlobalTheory.T.periodReductionToFockVectors_large_depth` (`GlobalTheory.RowVal.FockAt` in `IsRealFam.lean:302-307`; `MovedVectorsAreCombinationsOfVacuaOfLargeDepth.lean:27-43`):
  ```lean
  def FockAt (ch : Choice R) : Prop :=
    ∃ z : R.L.Tup → ℂ, (∀ t, z t ∈ Xi R t) ∧
      ∀ C Prow, IsRealFam ch C → ∃ σ, ∀ t a β M, HaarDef ch.G M →
        ch.S.SumOK t (ch.Phi a) → ∀ τ' ∈ Exp ch t (ch.Phi a) β, ∀ c ∈ Cb ch τ', ∀ y,
          ∑ d ∈ τ'.support, ... = (z t)⁻¹ * defTot ch t M σ τ' (pairVec ch a) (formTop ch t y)
  ```
  where `GridChoice.SumOK` (`InvVolConjLevelOne.lean:304-328`, `res:P6.S6.R10a(d)`) has clauses `supp_fin`, `vec : S.Z.HasVec`, `exp_ex`, `wts`, `br`, `read`, `indep`.
- **Fault**: Assumed $\mathrm{Fin}(\mathfrak t,\mathscr X_{\mathsf a})$, defined on `P6_S7_c.tex:53-54` (outside this batch) as *"the conjunction of the finiteness conditions of `\cref{res:P6.S6.R10a}`"*. This omits the non-finiteness clause `SumOK.vec` (`S.Z.HasVec`: every pure datum in an expansion has vectors). Without `HasVec`, `S.Z.vec` in `movedVec` / $\mathrm{defTot}_M$ evaluates by `Classical.choose` to an arbitrary function (`InvVolConjLevelOne.lean:160-165`), making input `(E6)(i)` (`movedAt_big`) and `R18.L11` false.
- **Change**: Replaced $\mathrm{Fin}(\mathfrak t,\mathscr X_{\mathsf a})$ by $\mathrm{SumOK}(\mathfrak t,\mathscr X_{\mathsf a})$ (`\cref{res:P6.S6.R10a}(d)`).

### 14. `res:P6.S7.R18` (`WRONG`, corrected)
- **Lean roots**: `GlobalTheory.RowFlatAsm.flatAt_big` (`IsRealFam.lean:317`), `GlobalTheory.RowVal.ValAt` (`IsRealFam.lean:258-272`), `GlobalTheory.T.rowTest_cellValue_of_steps_large_depth` (`RowTestCellValueOfStepsLargeDepth.lean:83-85`).
- **Fault**: (1) Part (iv) (`ValAt`) assumed $\mathrm{Fin}(\mathfrak t,\mathscr X_{\mathsf a})$ instead of full $\mathrm{SumOK}(\mathfrak t,\mathscr X_{\mathsf a})$ (`ch.S.SumOK t (ch.Phi a)`), omitting `HasVec` and making (iv) false; (2) omitted the conclusion `FlatAt ch s` (`res:P6.S7.R18.L9`) of the first Lean root `flatAt_big`, and left $\mathfrak t,\mathscr X$ unquantified in (iii).
- **Change**: Added `satisfying the flat dictionary of \cref{res:P6.S7.R18.L9}` for $s$, quantified $\mathfrak t,\mathscr X$ in (iii), and replaced $\mathrm{Fin}$ in (iv) by $\mathrm{SumOK}(\mathfrak t,\mathscr X_{\mathsf a})$ (`\cref{res:P6.S6.R10a}(d)`, noting `Fin` as shorthand in the proof).

### 15. `res:P6.S7.R19` (`WRONG`, corrected)
- **Lean root**: `GlobalTheory.RowUnfLast.twisted_theta_integral_unfolding` (`TwistedThetaIntegralUnfolding.lean:10-30`):
  ```lean
  theorem twisted_theta_integral_unfolding
      (hTLI : ThetaLocalInputs) (hLC : LiftsCuspidal) (hSum : SumOKK R) :
      StepUnfold R
  ```
  where `SumOKK R` asserts eventual `∀ t a, ch.S.SumOK t (ch.Phi a)` (`res:P6.S6.R10a(d)`, `res:P6.S6.R10c(a)`).
- **Fault**: Assumed eventual $\mathrm{Fin}(\mathfrak t,\mathscr X_{\mathsf a})$ ("the conjunction of the finiteness conditions of `res:P6.S6.R10a`") instead of eventual $\mathrm{SumOK}(\mathfrak t,\mathscr X_{\mathsf a})$, omitting `HasVec`, `wts`, `br`, `read` needed both for `R18(iv)` and for `res:P6.S6.R12` (`RealLine`) in Step 1.
- **Change**: Replaced $\mathrm{Fin}(\mathfrak t,\mathscr X_{\mathsf a})$ by $\mathrm{SumOK}(\mathfrak t,\mathscr X_{\mathsf a})$ (`\cref{res:P6.S6.R10a}(d)`, noting `Fin` as shorthand in the proof).

### 16. `res:P6.S7.R21.L5` (`DEVIATION`, corrected)
- **Lean root**: `GlobalTheory.T.normalisedKernelExpansionSum_levelInvariant` (`NormalisedKernelExpansionSumLevelInvariantStatement.lean:9-26`, `LevelsInvariant.lean:45-95`):
  ```lean
  theorem normalisedKernelExpansionSum_levelInvariant
      {D : D7} {L : LevChr D} {μ₀ : L.Tup} (hL : L.Is μ₀)
      (hp : Nat.Coprime D.host.pde (D.host.QS * D.host.q) ∧ Nat.Coprime D.host.pde' (D.host.QS * D.host.q))
      {sc : GridSc} {G : GridDatum L sc} (hG : G.Is) {W : WeilDat G} (hW : W.Is)
      {U : Set L.Tup} (S : GridChoice W U) {t : L.Tup} (htU : t ∈ U)
      (ht : ∀ P ∈ L.Q t, ((Ideal.absNorm D.host.ccK : ℕ) : 𝓞 D.host.E) ∉ P.asIdeal) ...
  ```
- **Fault**: Parts (a)--(d) restricted `normalisedKernelExpansionSum_levelInvariant` from an arbitrary grid choice `S : GridChoice W U` on a subset $U$ of twists ($t\in U$) over `(G, W)` to the grid choice of a full choice `ch : Choice R` (where $U$ is the whole set of twists).
- **Change**: Generalised (a)--(d) to any grid datum $G$ over a level-character datum based at $\mu_0$, Weil datum $\mathbf W$ of $G$, and grid choice $\mathsf S$ for $\mathbf W$ on a set $U$ of twists with $t\in U$ (noting a choice $ch$ as an instance).

### 17. `res:P6.S7.R22.use` (`DEVIATION`, corrected)
- **Lean root**: `GlobalTheory.RowTestAssembly.test_vector_at_datum_of_join` (`TestVectorAtDatumOfJoin.lean:20-31`):
  ```lean
  theorem test_vector_at_datum_of_join
      (hTLI : ThetaLocalInputs) (hWC : WeilConvergence) (hLM : SquareLocalMatching)
      (hAgree : ThetaIntegralsAgree) (hGreen : GreenCuspidal) (hH2 : HeckeStrip)
      (hH3 : HeckeFunctionalEquationAbs) (hSep : FunctionalsSeparate)
      (hTri : ∀ ..., TriEx ...) (hJoin : JoinOut) (hExt : FieldExtExists) :
      Formalism.IndefR.Rat.AtDat
  ```
- **Fault**: Listed only the published inputs, Theorem K + local matching, `res:P6.S7.R07`, `res:P6.S7.R01`, and field existence, omitting Green's parametrisation (`GreenCuspidal`), separation of period functionals (`FunctionalsSeparate`, `res:P6.S9.R06`), existence of bottom triangles (`hTri`), and the join statements (`JoinOut`, `res:P13.S5.R05`), and wrote `row test` instead of `row test at pinned data` (`AtDat`).
- **Change**: Added the omitted hypotheses and `at pinned data` in `res:P6.S7.R22.use`.
