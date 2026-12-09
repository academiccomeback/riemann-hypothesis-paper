# Statement Audit Report — Batch FA6_04

- **Files audited**:
  - `E:/Riemann Hypothesis/paper/tex/sections/P6_S6_e.tex` (27 scoped results; CRLF preserved)
  - `E:/Riemann Hypothesis/paper/tex/sections/P6_S6_f.tex` (8 scoped results; CRLF preserved)
  - `E:/Riemann Hypothesis/paper/tex/sections/P6_S6_g.tex` (14 scoped results; CRLF preserved)
  - `E:/Riemann Hypothesis/paper/tex/sections/P6_S6_h.tex` (1 scoped result; LF preserved, untouched)
- **Totals**: **50** results audited — **36 EXACT**, **4 DEVIATION**, **10 WRONG**, **0 NOT CHECKED**; **14 statements corrected**; **6 needing proof repair**.
- **Builds verified** (`build_section.py --name <key>_audit`):
  - `P6_S6_e_audit`: exit 0, 36 pages, 0 undefined control sequences, 0 multiply defined labels.
  - `P6_S6_f_audit`: exit 0, 27 pages, 0 undefined control sequences, 0 multiply defined labels.
  - `P6_S6_g_audit`: exit 0, 26 pages, 0 undefined control sequences, 0 multiply defined labels.

---

## Summary Table

| ID | First Lean Root | Verdict | What Differed (or Stronger Form Note) | What You Changed |
|---|---|---|---|---|
| `res:P6.S6.R42.L1r` | *(none; remark on `GlobalTheory.MiTop.famAllQ_of_allTrue_alt`)* | EXACT | Same: proof plan and hypothesis architecture match `famAllQ_of_allTrue_alt` and its sub-declarations. | None. |
| `res:P6.S6.R42.L2` | `GlobalTheory.Fam.unitRatio_laws` | DEVIATION | Clause (iii) wrote `$N\ge1$` without specifying $N\in\N$ (`∀ (z₁ z₂ : ℂ) (n : ℕ), 0 < n → z₂ ≠ 0 → z₁ ^ n = z₂ ^ n → ...`; for non-integer real $N\ge1$, $z^N$ on $\C$ depends on a branch choice). | Changed `$N\ge1$` to `$N\ge1$ is an integer` in (iii). |
| `res:P6.S6.R42.L3` | `GlobalTheory.T.seeSaw_totalConstant_ratio_of_factor_ratios` | WRONG | (1) Defined $\kappa_j=\kappa_j(\sigma)$ circularly instead of $\kappa_j=\varpi_j(\sigma)$ (`v.kap j σ h`, the scalar of (PL11) in `res:P6.S6.R32.L1`). (2) Left $j,\sigma,\rho,i_0$ untyped instead of $\in\N$: for negative integer $\rho$ in (d), $j=m-2\rho-2\ge m$ lies outside `j < m` where `(tup)` guarantees $c_I^s(j)\ne0$, making $c_Q^s(j)/(c_I^s(j)c_I^s(j+1))$ divide by zero. | Identified $\kappa_j=\varpi_j(\sigma)$ (`res:P6.S6.R32.L1`~(PL11)) and typed $j,\sigma,\rho,i_0\in\N$ throughout. |
| `res:P6.S6.R42.L4` | `GlobalTheory.T.linkZero_of_chartZero'` | EXACT | Same. | None. |
| `res:P6.S6.R42.L5` | `GlobalTheory.MiTop.linkTail_of_topReadAt_alt` | EXACT | Same. | None. |
| `res:P6.S6.R42.L5led` | *(none; remark on `reads_uniq` and `R42.L16`)* | EXACT | Same. | None. |
| `res:P6.S6.R42.L6` | `GlobalTheory.T.linkDown_of_famCh` | EXACT | Correctly proved stronger form specifying the explicit witness $G=\lambda_s(F)$ for the existential `∃ G` in `LinkDescends`. | None. |
| `res:P6.S6.R42.L6led` | *(none; remark on `linkDown_of_ok` and `cusp_forms_rapid_decay`)* | EXACT | Same. | None. |
| `res:P6.S6.R42.L7` | `GlobalTheory.T.linkOnto_of_ontoAll'` | EXACT | Same. | None. |
| `res:P6.S6.R42.L7led` | *(none; remark on `linkOnto_of_ontoAll_third_place_series`)* | EXACT | Same. | None. |
| `res:P6.S6.R42.L8` | `GlobalTheory.T.exists_botDat_of_placedP_framed` | EXACT | Same. | None. |
| `res:P6.S6.R42.L8led` | *(none; remark on sources of `R42.L8`)* | EXACT | Same: all Lean declarations and dominator counts match. | None. |
| `res:P6.S6.R42.L9` | `GlobalTheory.T.all_true_family_datum_alt` | WRONG | Clause (iii) stated "the orthogonal decomposition $X_m=X'\perp L_z$ of $g_{\mathsf a}$ has identity Gram matrix", whereas Lean proves `∀ r s, (a.g.oT B.R.m rfl).iA r s = if r.val = s.val then 1 else 0` (the first matrix $i_1\in M_{\rk X_m\times\rk X'}(E)$ of the orthogonal decomposition has $(l,l')$-entry $\delta_{l,l'}$; $X_m$ itself need not have identity Gram matrix). | Replaced (iii) with the first-matrix condition `(i_1)_{l,l'} = \delta_{l,l'}` (`res:P6.S6.R13`(d)); noted proof repair in `R42.L9led`; reported in `needs_proof_repair`. |
| `res:P6.S6.R42.L9led` | `GlobalTheory.T.all_true_family_geometry_alt` | WRONG | Attributed the same false "decomposition $X_m=X'\perp L_z$ with identity Gram matrix" property to `all_true_family_geometry_alt`. | Replaced by the first-matrix condition on $i_1$, and appended the proof-repair ledger note for `R42.L9` and Step~(1) of `R42`. |
| `res:P6.S6.R42.L10` | `GlobalTheory.T.exists_pairwise_same_choices_at_geo` | EXACT | Same. | None. |
| `res:P6.S6.R42.L10led` | *(none; remark on `exists_characters_is_and_same_of_pkHyp`)* | EXACT | Same. | None. |
| `res:P6.S6.R42.L11` | `GlobalTheory.T.famCh_is_and_tuples_is_of_colOK` | EXACT | Same. | None. |
| `res:P6.S6.R42.L11led` | *(none; remark on `main_alt_alt`)* | EXACT | Same. | None. |
| `res:P6.S6.R42.L12` | `GlobalTheory.T.seeSaw_latticeFramePins_finiteIntegralLaws` | WRONG | (1) Wrote undefined/false phrase "$\mathbf t_s$ is unramified at the places outside those of $\mathfrak v$ and $\mathfrak w_s$ and at the T-places" in place of `(t s).UnrOn (offP v (w s)) ∧ (t s).UnrK (· ∈ v.tP)`, omitting `UnrK` (definite kernel operator $\kappa\omega_j$ for $j<m$ is a Weil datum with splitting characters unramified at $P_T(\mathfrak v)$) and misdescribing `offP` (places outside $P_G(\mathfrak v)\cup Q(\mathfrak w_s)$). (2) Wrote "operators $\mathrm{op}_j$ on the definite Weil data" instead of bi-operators on $\mathrm W(X_j,X_{j+1})\times\mathrm W(X_{j+1},X_{j+2})$. (3) Left $\kappa_j(\mathfrak v)=\varpi_j(\sigma)$ and $\chi_W^s(j,\rho)$ (target splitting character of the BF step of index $(j,\rho)$) unspecified and $j,\rho\in\N$ untyped. | Stated `UnrOn` and `UnrK` in full, specified bi-operators $\mathrm{op}_j$, $\kappa_j(\mathfrak v)=\varpi_j(\sigma)$, $j,\rho\in\N$, and target splitting character $\chi_W^s(j,\rho)$; added `Ledger` remark after proof and reported in `needs_proof_repair`. |
| `res:P6.S6.R42.L12led` | *(none; remark on the four place laws)* | EXACT | Same. | None. |
| `res:P6.S6.R42.L13` | `GlobalTheory.T.true_geometry_family_invariance_alt` | WRONG | Inherited the false "identity Gram matrix" hypothesis on $X_m=X'\perp L_z$ instead of the first-matrix condition `(a.g.oT B.R.m rfl).iA`, wrote "operators $\mathrm{op}_j$" instead of bi-operators, omitted `(for \upsilon)` in (C6) (`ReadS a.o ... k.ε S₀`), and left $j,\rho\in\N$ and $\chi_W^s(j,\rho)$ unspecified in (C7). | Replaced the hypothesis on $X_m=X'\perp L_z$ by the first-matrix condition, wrote `bi-operators $\mathrm{op}_j$`, added `(for $\upsilon$)` in (C6), and specified $j,\rho\in\N$ and $\chi_W^s(j,\rho)$ in (C7). |
| `res:P6.S6.R42.L13led` | *(none; remark on `colSide_alt`)* | EXACT | Same. | None. |
| `res:P6.S6.R42.L14` | `GlobalTheory.T.placed_p_of_true_geometry` | EXACT | Correctly proved stronger form specifying the explicit witnesses $\mathfrak v_{\mathsf a},\mathsf o_{\mathsf a},(G_i)$ and scalars $(1,-\xi_0^{m/2})$ in `PlacedP`. | None. |
| `res:P6.S6.R42.L14led` | *(none; remark on `true_geometry_local_data_alt`)* | EXACT | Same. | None. |
| `res:P6.S6.R42.L15` | `GlobalTheory.T.true_geometry_family_column_data_alt` | EXACT | Same. | None. |
| `res:P6.S6.R42.L15led` | *(none; remark on `lawsLinks_of_geo_rows_cols_alt`)* | EXACT | Same. | None. |
| `res:P6.S6.R42` | `GlobalTheory.MiTop.famAllQ_of_allTrue_alt` | EXACT | Same (status of bundled hypotheses recorded in out-of-scope `R42.Ledger`). | None. |
| `res:P6.S6.R42a.L2` | `GlobalTheory.T.pushforward_haar_realPoints_times_level` | WRONG | Omitted `for $c$` on stage $s$ (`s.Is c j` in `ForStage D`; for a bare stage of `(N2)`, $K_s$ need not be open or lie in $\prod_{v\notin S}\operatorname{Stab}(\Lambda_{s,v})$, falsifying openness of $A_s$ and $A_s\subseteq\mathrm{Off}(s)$) and omitted the conclusion `MeasurableSet (intOff c s)` (`the measurable set \mathrm{Off}(s)`). | Added `for $c$` on stage $s$ and `the measurable set $\mathrm{Off}(s)$`; added `Ledger` remark after proof and reported in `needs_proof_repair`. |
| `res:P6.S6.R42a.L3` | `GlobalTheory.T.thetaChainStage_petersson_value_realLevelTranslate` | EXACT | Correctly proved stronger form holding for any stage of `(N2)`–`(N4)` with a metric, without requiring full admissibility `c.Adm` or `s.Is c j`. | None. |
| `res:P6.S6.R42a.L6` | `GlobalTheory.T.mem_range_adjoint_of_mem_span_evaluation_values` | EXACT | Same. | None. |
| `res:P6.S6.R42a.L8` | `GlobalTheory.T.surjective_of_adjoint_separates_labelled_parts` | EXACT | Same. | None. |
| `res:P6.S6.R43` | `GlobalTheory.MiTop.joint_of_famAllQ_alt` | EXACT | Same. | None. |
| `res:P6.S6.R43b` | `Formalism.L2.SG.PoincareInHH.PoincareSetting.Cu` | EXACT | Same: `Cu`, `Cols`, `columns_decomposition`, `columns_dimension`, `sharp`, `ColSys`, `duS`, `RamRank_at`, and `iotaC` all match. | None. |
| `res:P6.S6.R43c` | `CompanionTheory.D.gk.RF.automorphic_forms_finite_dimensional` | EXACT | Same (`RowsFinDim`). | None. |
| `res:P6.S6.R43d` | `CompanionTheory.Lime.BM.uniqGap_holds` | WRONG | Omitted the linearity convention of the Hilbert space inner product on $H$ in (ii) (`d\,\overline{\langle\sigma(\cdot)w,w\rangle}`): L384 scoped linear-in-first-variable only to `R43a`–`R43c`, while L474 defined $\langle\cdot,\cdot\rangle$ on $\C^N$ conjugate-linear in the first variable. Reading $\langle\cdot,\cdot\rangle$ on $H$ as conjugate-linear in the first variable makes $d\,\overline{\langle\sigma(\cdot)w,w\rangle}$ the conjugate of Lean's `eFun = d * star ⟪w, σ g w⟫_ℂ` and projects onto $\sigma^*$, falsifying (ii). | Wrote $\langle\cdot,\cdot\rangle_H$ in (ii) and specified that it is linear in the first variable. |
| `res:P6.S6.R43e.L1` | `Formalism.L2.SG.Pf.WuDec.measurable_nuLocX` | EXACT | Correctly proved stronger form combining `measurable_nuLocX`, `nuLocX_inv`, and `nuInf_le_prod` with the lower bounds $\norm{\cdot}_{u,v}\ge1$ and $\norm{\cdot}_u\ge1$. | None. |
| `res:P6.S6.R43e.L2` | `Formalism.L2.SG.Pf.WuDec.norm_Wloc_inv` | EXACT | Same (`exists_Wu_ne`, `norm_Wloc_inv`, `locEquiv`, `locReprod_scalar`). | None. |
| `res:P6.S6.R43e.L3` | `Formalism.L2.SG.Pf.WuDec.quotProdX_of` | EXACT | Correctly proved stronger form adding $G_v$-invariance and Radon property of $\nu_{u,v}$ on $S_v\backslash G_v$ to `QuotWit` and `localRepresentationL2`. | None. |
| `res:P6.S6.R43e.L4` | `Formalism.L2.SG.Pf.WuDec.coefWeighted_of_gap` | DEVIATION | Fault (d) + unquantified variables: reused $h$ inside one statement for both the real gap $h:=16r^{19}$ in (c) and an unquantified group element $h\in H_v$ in (e), left $m\in N_v$ (while $m$ is the rank in `(GH)`) and $\xi\in\sigma_v^\infty$ unquantified in (e), and did not introduce $\sigma_v^\infty$. | Introduced `on the smooth vectors $\sigma_v^\infty$ of $\sigma_v$` and wrote `$B(\sigma_v(\nu\eta)\xi)=\psi_v(\nu\eta)\pi_{u,v}(\eta)B(\xi)$ for $\nu\in N_v$, $\eta\in H_v$, $\xi\in\sigma_v^\infty$` in (e). |
| `res:P6.S6.R43e.L5` | `Formalism.L2.SG.Pf.WuDec.LS.local_scalar_reduction` | EXACT | Same (`local_scalar_reduction`, `locReprodStep_of`). | None. |
| `res:P6.S6.R43e.L6` | `Formalism.L2.SG.Pf.WuDec.BM.local_uniqueness_reduction` | EXACT | Correctly proved stronger form adding $W=a_W W^0$ (`besselUniq_core`) and independence of $\Omega_v,a'_v,\alpha_v$ from $W$ to `LocUniqStep` and `locDecayStep_of`. | None. |
| `res:P6.S6.R43e` | `Formalism.L2.SG.Pf.wuDecayOfGap_of_uniqGap` | EXACT | Same (`WuDecayOfGap`, `WuDecay`, `WuReprod`, `WuWeighted`). | None. |
| `res:P6.S6.R43f.L1` | `Formalism.L2.SG.PoincareInHH.Cut.nfinGroup_holds` | DEVIATION | Inherited the standing assumption of the level conditions from L209, whereas all five Lean declarations (`nfinGroup_holds`, `nfinConj_holds`, `kset_of_conj`, `ksetSplit_holds`, `unipotent_in_level`) hold for any Hida setting $X$ without the level conditions; also left $y\in G_f$ implicit in (3). | Prepended `Without assuming the level conditions,` and typed `for $y\in G_f$,` in (3); added `Ledger` remark after proof and reported in `needs_proof_repair`. |
| `res:P6.S6.R43f.L2` | `Formalism.L2.SG.PoincareInHH.PoincareSetting.PhWellDef` | EXACT | Same (`PhWellDef` / `poincare_well_defined`; note `LevelSubgroupNormalized` holds unconditionally for every Hida setting by `level_subgroup_properties`). | None. |
| `res:P6.S6.R43f.L3` | `Formalism.L2.SG.Closed.fold_L2_first` | WRONG | Omitted `Hausdorff` (`[T2Space G]` in `PoincareSeriesFinite` and `PoincareSeriesMemLp`), without which a compact $\Omega\subset G$ need not be Borel measurable in $\int_\Omega\abs{\phi(y\omega)}\,d\mu(\omega)$ and $m$ need not be measurable or finite. | Added `Hausdorff` to `second countable locally compact group`. |
| `res:P6.S6.R43f.L4` | `Formalism.L2.SG.PoincareInHH.PoincareSetting.PhProps` | DEVIATION | Assumed $\mathrm{ph}\in L^1(\mu_\infty)$ and conclusion (b) of `R43e` across all of (a)–(e), whereas `PhProps` / `phProps_closed` ((a)–(c)) requires only the level conditions and `FoldOK` / `foldOKC_holds_of` ((d)–(e)) requires only the level conditions and (b) of `R43e` (never $\mathrm{ph}\in L^1(\mu_\infty)$). | Assumed only the level conditions for (a)–(c), and added conclusion (b) of `R43e` only for (d)–(e), dropping $\mathrm{ph}\in L^1(\mu_\infty)$. |
| `res:P6.S6.R43f` | `Formalism.L2.SG.Pf.foldOKC_holds_of` | EXACT | Same: states `InHHC_holds` (`InHH`), `PhWellDef`, and `PuLinear` under the hypotheses of `FoldOKC` + `InHHC` (with `foldOKC_holds_of` factored into `R43f.L4`(d),(e)). | None. |
| `res:P6.S6.R43g` | `GlobalTheory.Core.Mi.perLaw_holds` | WRONG | (1) Omitted the inner-product convention on $L^2(\mathcal F)$ while L357 right above used linear-in-first-variable $\langle f_1,f_2\rangle=\int_{\mathcal F}f_1\overline{f_2}\,d\mu_{\A}$ (and L5 scoped conjugate-linearity in the first variable only to `R43e.L1`–`R43e`), falsifying the formula for $\langle\overline\varphi,\Pu{u}T\rangle$ (`⟪star φ, PuFun ... T⟫_ℂ`). (2) Inherited $\mathrm{ph}\in L^1(\mu_\infty)$ and (b) of `R43e` from L370, whereas `perLaw_holds` assumes only the level conditions and `InHH X u Y.hK` ((i)–(iv) of `R43f` at $u`). | Relaxed hypotheses to the level conditions and (i)–(iv) of `R43f` at $u$, defined $\langle\alpha,\beta\rangle=\int_{\mathcal F}\overline\alpha\beta\,d\mu_{\A}$ in the statement, added `Ledger` remark after proof, and reported in `needs_proof_repair`. |
| `res:P6.S6.R44` | `GlobalTheory.MiTop.miStar2_of_bot_lev_fam_served_puNZ` | WRONG | (1) Dropped the three named hypotheses `DiscreteSeriesClassification`, `CuspRapidDecay`, `HarishChandraModules` (`res:A.6.1,res:A.6.2,res:A.6.3`). (2) Overloaded $\Pu{u}$ inside one statement (for both `D.s.Pu u` of the point and `(fc X.zs).Sp.Pu u` of the face) and wrote the $\OL$-lattice $\Mram{u}$ instead of `PuNZ D` on the complex ramified subspace $\mathsf M^{\mathrm{ram}}_u\subseteq\mathsf M^0_u$. (3) Reused $v_0$ inside one statement as both the infinite place (`Bs.v0`) in (2) and its embedding $\LL\to\C$ (`Bs.v0.embedding`) in (3),(5). (4) Omitted conjugate-linearity in the first variable of $\langle\cdot,\cdot\rangle$ on $HH$ in (5). | Added `\cref{res:A.6.1,res:A.6.2,res:A.6.3}`, stated `PuNZ D` via $\kappa_u^{-1}$ and the Bessel--Poincaré map $\mathsf C^S_u\to\mathsf H$ on $\mathsf M^{\mathrm{ram}}_u\subseteq\mathsf M^0_u$, introduced $\sigma_{v_0}\colon\LL\to\C$ in (3),(5), specified conjugate-linearity in the first variable on $HH$, added `Ledger` remark after proof, and reported in `needs_proof_repair`. |
| `res:P6.S6.R45` | `Formalism.L2.SG.JoinSI.adm13_of_colJoin` | EXACT | Correctly proved stronger form unbundling `MIstar2`, `FinX`, `SIso`, `GoodOp`, and `Transport` to clauses (I)–(IV) (as explained in `rem:P6S6R45-hyp`) and adding the immediate consequence `BesselId` under `(B_\Q)`. | None. |

---

## Detailed Evidence for Every DEVIATION and WRONG Result

### 1. `res:P6.S6.R42.L2` (`P6_S6_e.tex`) — **DEVIATION**
- **Lean root**: `GlobalTheory.Fam.unitRatio_laws` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/UnitRatioLaws.lean:15-52`):
  ```lean
  theorem unitRatio_laws : ... ∧
    (∀ (z₁ z₂ : ℂ) (n : ℕ), 0 < n → z₂ ≠ 0 → z₁ ^ n = z₂ ^ n → UnitRatio K emb S z₁ z₂) ∧ ...
  ```
- **Fault**: Clause (iii) wrote `If $z_2\ne0$, $N\ge1$ and $z_1^N=z_2^N$`, leaving $N\in\N$ implicit (for real non-integer $N\ge1$, $z^N$ on $\C$ requires a branch choice, and the proof uses the algebraic equation $(z_1/z_2)^N=1$ in $\overline\Q$).
- **Change**: Changed `$N\ge1$` to `$N\ge1$ is an integer`.

---

### 2. `res:P6.S6.R42.L3` (`P6_S6_e.tex`) — **WRONG**
- **Lean root**: `GlobalTheory.T.seeSaw_totalConstant_ratio_of_factor_ratios` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/SeeSawTotalConstantRatioOfFactorRatios.lean:18-62`):
  ```lean
  theorem seeSaw_totalConstant_ratio_of_factor_ratios
      ...
      (hkap : ∀ j σ (h : j + 2 * (σ + 1) + 2 = D.R.m), v.kap j σ h ≠ 0)
      (hcG : ∀ j : ℕ, v.cG j ≠ 0)
      (hsc : ∀ (s : S) (j : ℕ), j < D.R.m → UnitRatio ... ((w s).sc j) ((w s₀).sc j) ∧ ...)
      (hT : ∀ (s : S) (j ρ : ℕ), j + 2 * ρ + 2 = D.R.m →
        UnitRatio ... ((w s).cT j) ((w s₀).cT j) ∧
        UnitRatio ... ((w s).cQ j / ((t s).cI j * (t s).cI (j + 1)))
                      ((w s₀).cQ j / ((t s₀).cI j * (t s₀).cI (j + 1))))
      ...
      (i₀ : ℕ) (hm : D.R.m = 2 * i₀) (s : S) : ...
  ```
- **Fault**:
  1. Wrote `$\kappa_j=\kappa_j(\sigma)$ (defined when $j+2(\sigma+1)+2=m$)` without defining $\kappa_j(\sigma)$; in `res:P6.S6.R32.L1` (`GlobalTheory.SeeSaw.VCom`), `v.kap j σ h` was printed as $\varpi_j(\sigma)$ in (PL11).
  2. Left $j,\sigma,\rho,i_0$ untyped instead of $\in\N$. In (d), for negative integers $\rho$ (e.g. $\rho=-1$, $j=m$), $j+2\rho+2=m$ holds with $j\ge m$, where the tuple condition `(tup)` (`(t s).cI j ≠ 0` only for `j < m`) does not force $c_I^s(j)\ne0$ or $c_I^s(j+1)\ne0$, making the fraction in (d) ill-defined in ordinary mathematics.
- **Change**: Identified $\kappa_j=\varpi_j(\sigma)$ from `(PL11)` of `res:P6.S6.R32.L1` and typed $j,\sigma,\rho,i_0\in\N$.

---

### 3. `res:P6.S6.R42.L9` (`P6_S6_e.tex`) — **WRONG** (`needs_proof_repair`)
- **Lean root**: `GlobalTheory.T.all_true_family_datum_alt` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/AllTrueFamilyDatum.lean:15-31`):
  ```lean
  theorem all_true_family_datum_alt ... :
      ∃ a : FamGeo D u,
        FamGeoCh W u a ∧ AllTrue W u a ∧
        (∀ r s, (a.g.oT B.R.m rfl).iA r s = if r.val = s.val then 1 else 0) ∧
        GlobalTheory.T.Framed B (a.d.sp (Nat.lt_of_lt_of_le Nat.zero_lt_one hrS))
  ```
- **Fault**: Clause (iii) stated `the orthogonal decomposition $X_m=X'\perp L_z$ of $g_{\mathsf a}$ has identity Gram matrix`. In `OrthDec` (`res:P6.S6.R13`(d)), `(a.g.oT B.R.m rfl).iA` is the first matrix $i_1\in M_{\rk X_m\times\rk X'}(E)$ embedding $X'$ into the first $\rk X'$ coordinates of $X_m$, NOT the Gram matrix of $X_m$.
- **Change**: Replaced (iii) with `the first matrix $i_1\in M_{\rk X_m\times\rk X'}(E)$ of the orthogonal decomposition $X_m=X'\perp L_z$ of $g_{\mathsf a}$ (\cref{res:P6.S6.R13}(d)) has $(l,l')$-entry $\delta_{l,l'}$`, noted the corresponding wording update needed in the proof sketch of `R42.L9` (and Step~(1) of `R42`) in `R42.L9led` right after the proof, and reported `res:P6.S6.R42.L9` under `needs_proof_repair`.

---

### 4. `res:P6.S6.R42.L9led` (`P6_S6_e.tex`) — **WRONG**
- **Lean root**: `GlobalTheory.T.all_true_family_geometry_alt` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/AllTrueFamilyDatum.lean:33-53`), which establishes the same clause `∀ r s, (g.oT D.R.m rfl).iA r s = if r.val = s.val then 1 else 0`.
- **Fault**: Attributed "the decomposition $X_m=X'\perp L_z$ with identity Gram matrix" to stage (1) (`pinned_true_family_geometry_of_template` / `all_true_family_geometry_alt`).
- **Change**: Replaced by `the orthogonal decomposition $X_m=X'\perp L_z$ whose first matrix $i_1$ (\cref{res:P6.S6.R13}(d)) has $(l,l')$-entry $\delta_{l,l'}$`, and appended the proof-repair ledger note for `R42.L9`.

---

### 5. `res:P6.S6.R42.L12` (`P6_S6_e.tex`) — **WRONG** (`needs_proof_repair`)
- **Lean root**: `GlobalTheory.T.seeSaw_latticeFramePins_finiteIntegralLaws` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/SeeSawLatticeFramePinsFiniteIntegralLaws.lean:22-56`), unfolding `Tuple.UnrOn`, `Tuple.UnrK`, and `offP` (`Development/AbelianVarietyTheory/Definitions/LatticeFrames/SeeSawMainLaws.lean:155-182`):
  ```lean
  def offP {D : D7} (v : GlobalTheory.SeeSaw.VCom D) (w : GlobalTheory.SeeSaw.WTup D) : Set (FinPl D) :=
    fun p => p ∉ v.gP ∧ p ∉ w.qP

  def Tuple.UnrOn (P : Set (FinPl D)) : Prop :=
    (∀ j ρ, (t.bf j ρ).Unr P ∧ (t.fb j ρ).Unr P) ∧
    ∀ (j : ℕ) (h : j + 2 = D.R.m),
      IsWeilDatumO t.ψ (t.c.V (j + 1)) t.c.Υ (t.χV (j + 1)) t.χΥ (t.ωΥ j h) ∧
      Unr (t.χV (j + 1)) P ∧ Unr t.χΥ P

  def Tuple.UnrK (P : Set (FinPl D)) : Prop :=
    ∀ j < D.R.m,
      IsWeilDatumO t.ψ (t.c.X j) (t.c.X (j + 1)) (t.kχ₁ j) (t.kχ₂ j) (t.kω j) ∧
      Unr (t.kχ₁ j) P ∧ Unr (t.kχ₂ j) P
  ```
- **Fault**:
  1. Wrote the undefined phrase `$\mathbf t_s$ is unramified at the places outside those of $\mathfrak v$ and $\mathfrak w_s$ and at the T-places`, which (a) excluded $P_T(\mathfrak v)$ from "outside those of $\mathfrak v$" whereas `offP v (w s)` excludes only $P_G(\mathfrak v)\cup Q(\mathfrak w_s)$, and (b) omitted `UnrK` at $P_T(\mathfrak v)$ (that for $j<m$ the definite kernel operator $\kappa\omega_j$ is a Weil datum whose splitting characters are unramified at $P_T(\mathfrak v)$) as well as the `IsWeilDatumO` clause on $\omega^\Upsilon_j$.
  2. Wrote `operators $\mathrm{op}_j$ on the definite Weil data of $(X_j,X_{j+1},X_{j+2})$` instead of bi-operators on $\mathrm W(X_j,X_{j+1})\times\mathrm W(X_{j+1},X_{j+2})$ (`BiOp` in `res:P6.S6.R32.L1`(a)).
  3. Left $\kappa_j(\mathfrak v)=\varpi_j(\sigma)$ and $\chi_W^s(j,\rho)$ (`(t s).bf j ρ).χT`, the target splitting character of the BF step of index $(j,\rho)$) unspecified and $j,\rho\in\N$ untyped.
- **Change**: Unfolded `UnrOn (offP v (w s))` and `UnrK (· ∈ v.tP)` explicitly, specified bi-operators $\mathrm{op}_j$, $\kappa_j(\mathfrak v)=\varpi_j(\sigma)$, $j,\rho\in\N$, and target splitting character $\chi_W^s(j,\rho)$; added a `Ledger` remark directly after `\end{proof}` noting that step~(1) of the proof still has to cite `UnrK` at $P_T(\mathfrak v)$, and reported `res:P6.S6.R42.L12` under `needs_proof_repair`.

---

### 6. `res:P6.S6.R42.L13` (`P6_S6_e.tex`) — **WRONG**
- **Lean root**: `GlobalTheory.T.true_geometry_family_invariance_alt` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/TrueGeometryFamilyInvariance.lean:24-68`), unfolding `InvarianceConclusions`:
  - Hypothesis `(hiA : ∀ r s, (a.g.oT D.R.m rfl).iA r s = if r.val = s.val then 1 else 0)` is the first-matrix condition of `R42.L9`(iii), not "identity Gram matrix".
  - `k : FamK D a` carries bi-operators `op j : BiOp D (X j) (X (j + 1)) (X (j + 2))`.
  - Clause (C6) is `∀ s, ∃ S₀, ReadS a.o (a.g.V _) (a.g.W _) ((t s).ψ) ((t s).ωW _ _) (k.ε _) S₀`, which depends on $\upsilon$ (`k.ε`), defined in `R42.L12` as `a reading operator of the type datum (for \upsilon)`.
  - Clause (C7) quantifies over `j ρ : ℕ` with `j + 2 * ρ + 2 = D.R.m` and evaluates at `((t s).bf j ρ).χT`.
- **Change**: Replaced the hypothesis on $X_m=X'\perp L_z$ by the first-matrix condition, wrote `bi-operators $\mathrm{op}_j$`, added `(for $\upsilon$)` in (C6), and specified $j,\rho\in\N$ and $\chi_W^s(j,\rho)$ in (C7).

---

### 7. `res:P6.S6.R42a.L2` (`P6_S6_f.tex`) — **WRONG** (`needs_proof_repair`)
- **Lean root**: `GlobalTheory.T.pushforward_haar_realPoints_times_level` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/PushforwardHaarRealPointsTimesLevel.lean:16-32`), unfolding `ForStage`:
  ```lean
  theorem pushforward_haar_realPoints_times_level (D : D7) : GlobalTheory.ChainOnto.HaarInf.ForStage D

  def ForStage (D : D7) : Prop :=
    ∀ (c : Com D), c.Adm → ∀ (j : ℕ), j ≤ D.R.m → ∀ (s : Stage D j), s.Is c j →
      IsOpen (realOpen c s : Set (GA D (c.V j))) ∧
      (realOpen c s : Set (GA D (c.V j))) ⊆ intOff c s ∧
      MeasurableSet (intOff c s) ∧
      ∃ m : Measure (Ginf D (c.V j)), m.IsHaarMeasure ∧ ...
  ```
- **Fault**:
  1. Dropped `s.Is c j` (`a stage for $c$ at level $j\le m$`, defined in `(N3)` of `P6_S6_f.tex`): a bare stage of `(N2)` only gives a subgroup $K_s\le G_{s,f}$ and lattices $\Lambda_{s,v}$ without requiring $K_s$ to be open or contained in $\prod_{v\notin S}\operatorname{Stab}(\Lambda_{s,v})$, so $A_s=G_{s,\infty}\times K_s$ is neither open nor contained in $\mathrm{Off}(s)$.
  2. Dropped the conclusion `MeasurableSet (intOff c s)` (`the measurable set \mathrm{Off}(s)`).
- **Change**: Added `for $c$` on stage $s$ and `the measurable set $\mathrm{Off}(s)$`; placed a `Ledger` remark after `\end{proof}` noting that the proof still has to observe openness/Borel measurability of the subgroup $\mathrm{Off}(s)\supseteq A_s$; reported in `needs_proof_repair`.

---

### 8. `res:P6.S6.R43d` (`P6_S6_f.tex`) — **WRONG**
- **Lean roots**: `CompanionTheory.Lime.BM.uniqGap_holds` and `Formalism.L2.SG.LocWSOf.BesselOfW` (`Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/LocWSOf.lean:237-257`), where `eFun` (`Formalism/SharpRestriction/CuspSpanNormBounds/NormalizedLocalScale.lean:36-38`) is:
  ```lean
  def eFun {n : ℕ} (μG : Measure (Mt_n n)) {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
      (σ : Matrix (Fin n) (Fin n) ℂ → (H →L[ℂ] H)) (w : H) (g : Matrix (Fin n) (Fin n) ℂ) : ℂ :=
    ((fdeg μG σ w : ℝ) : ℂ) * star ⟪w, σ g w⟫_ℂ
  ```
- **Fault**: In `P6_S6_f.tex`, line 384 explicitly scoped linear-in-first-variable Hilbert inner products to `res:P6.S6.R43a,res:P6.S6.R43b,res:P6.S6.R43c` (excluding `R43d`), while line 474 immediately before `R43d` defined $\langle x,y\rangle$ on $\C^N$ to be conjugate-linear in the first variable. In `R43d`(ii), writing $d\,\overline{\langle\sigma(\cdot)w,w\rangle}$ without specifying the linearity convention on $H$ left $\langle\cdot,\cdot\rangle$ ambiguous, and under the conjugate-linear-in-first convention of line 474 (and `res:A.6.1`) it equals $d\,\langle w,\sigma(\cdot)w\rangle_{\mathrm{1st\text{-}conj}} = \overline{\mathrm{eFun}}$, which projects onto the contragredient discrete series $\sigma^*$ rather than $\sigma$, making (ii) false whenever $\sigma\not\simeq\sigma^*$.
- **Change**: Wrote $\langle\cdot,\cdot\rangle_H$ in (ii) and specified `(where $\langle\ ,\ \rangle_H$ on $H$ is linear in the first variable: ...)`.

---

### 9. `res:P6.S6.R43e.L4` (`P6_S6_g.tex`) — **DEVIATION**
- **Lean roots**: `Formalism.L2.SG.Pf.WuDec.coefWeighted_of_gap`, `Formalism.MainNotions.BridgeCS3dBOW.besselOfW_gap`, `Formalism.L2.SG.Pf.WuDec.BM.locUniq_gen` (`LocalUniquenessReduction.lean:76-106`).
- **Fault**: Inside `R43e.L4`, part (c) defined the real gap parameter `$h:=16r^{19}$`, and part (e) then wrote `(a linear map on smooth vectors with $B(\sigma_v(mh)\xi)=\psi_v(mh)\pi_{u,v}(h)B(\xi)$, continuous for the smooth topology)`—reusing $h$ with a second meaning inside the same statement, leaving $m\in N_v$ (while $m$ is the rank in `(GH)`), $h\in H_v$, and $\xi\in\sigma_v^\infty$ unquantified, and using the symbol $\sigma_v^\infty$ without introducing it.
- **Change**: Wrote `on the smooth vectors $\sigma_v^\infty$ of $\sigma_v$` and `$B(\sigma_v(\nu\eta)\xi)=\psi_v(\nu\eta)\pi_{u,v}(\eta)B(\xi)$ for $\nu\in N_v$, $\eta\in H_v$, $\xi\in\sigma_v^\infty$` in (e).

---

### 10. `res:P6.S6.R43f.L1` (`P6_S6_g.tex`) — **DEVIATION** (`needs_proof_repair`)
- **Lean roots**: `Formalism.L2.SG.PoincareInHH.Cut.nfinGroup_holds`, `nfinConj_holds`, `kset_of_conj`, `Formalism.L2.SG.Pf.Level.ksetSplit_holds`, `Formalism.L2.SG.Pf.unipotent_in_level` (`InHHAlg.lean:73-153, 343-377`, `HermitianETransportInvariant.lean:264-280, 1875-1876`):
  ```lean
  variable {D : D7} (X : HidaSetting D) (u : D.what₂.Word)
  theorem nfinGroup_holds : NfinGroup X u
  theorem nfinConj_holds : NfinConj X u
  theorem kset_of_conj (h : X.B.I.Gf) (hh : (X.xu u)⁻¹ * h * X.xu u ∈ X.K2) : h ∈ X.B.I.Kset
  theorem ksetSplit_holds : KsetSplit X u
  theorem unipotent_in_level : UnipotentConjugateInLevel X u
  ```
- **Fault**: Inherited the standing hypothesis of the level conditions from line 209 (`LevelSubgroupCharacter` and `LevelSubgroupNormalized`), whereas none of the five Lean declarations assumes the level conditions; in addition, $y\in G_f$ was left implicit in (3).
- **Change**: Prepended `Without assuming the level conditions,` and added `for $y\in G_f$,` in (3); placed a `Ledger` remark after `\end{proof}` noting that in (3) of the proof $K_2\subseteq K_f$ holds by definition of $K_2$ (`res:P6.S6.R43a`~(C7)) without the level conditions; reported in `needs_proof_repair`.

---

### 11. `res:P6.S6.R43f.L3` (`P6_S6_g.tex`) — **WRONG**
- **Lean roots**: `Formalism.L2.SG.Closed.fold_L2_first` and `fold_L2_second`, proving `PoincareSeriesFinite` and `PoincareSeriesMemLp` (`Formalism/LocalToGlobal/SiegelLatticeTheory/HaarTransversals/PoincareSeriesSquareIntegrable.lean:40-62`):
  ```lean
  def PoincareSeriesFinite (G : Type*) [Group G] [TopologicalSpace G] [IsTopologicalGroup G]
      [LocallyCompactSpace G] [SecondCountableTopology G] [T2Space G] [MeasurableSpace G]
      [BorelSpace G] (μ : Measure G) [μ.IsHaarMeasure] : Prop := ...
  ```
- **Fault**: Omitted `Hausdorff` (`[T2Space G]`), which Lean uses in `FoldL2DoubleCoset.lean:46,54` both for Borel measurability of compact $\Omega\subset G$ (`hΩ.measurableSet` in $\int_\Omega\abs{\phi(y\omega)}\,d\mu(\omega)$) and for finiteness and measurability of $m(x)$ (`overlapMultiplicityProperties`).
- **Change**: Added `Hausdorff` (`Let $G$ be a second countable locally compact Hausdorff group`).

---

### 12. `res:P6.S6.R43f.L4` (`P6_S6_g.tex`) — **DEVIATION**
- **Lean roots**: `Formalism.L2.SG.PoincareInHH.PoincareSetting.PhProps`, `Formalism.L2.SG.PoincareInHH.Cut.phProps_closed` (`InHHFinal.lean:49-52`), `Formalism.L2.SG.WuDecay.FoldOK`, and `Formalism.L2.SG.Pf.foldOKC_holds_of` (`InHHClosed.lean:14-23`, `PoincareConstantEq.lean:75-78`):
  ```lean
  theorem phProps_closed (hK : X.LevelSubgroupCharacter) ... : PhProps X u hK
  def FoldOKC : Prop :=
    ∀ (D : D7) (X : HidaSetting D) (Y : Full X) (u : D.what₂.Word),
      X.LevelSubgroupNormalized → Formalism.L2.SG.WuDecay.WuDecay X → Formalism.L2.SG.WuDecay.FoldOK X u Y.hK
  ```
- **Fault**: Imposed $\mathrm{ph}\in L^1(\mu_\infty)$ on all of (a)–(e) and conclusion (b) of `R43e` (`WuDecay X`) on (a)–(c), whereas (a)–(c) (`PhProps`) require only the level conditions and (d)–(e) (`FoldOK`) require only the level conditions and conclusion (b) of `R43e` (never $\mathrm{ph}\in L^1(\mu_\infty)$).
- **Change**: Assumed only the level conditions for (a)–(c), and added conclusion (b) of `R43e` only for (d)–(e), dropping $\mathrm{ph}\in L^1(\mu_\infty)$.

---

### 13. `res:P6.S6.R43g` (`P6_S6_g.tex`) — **WRONG** (`needs_proof_repair`)
- **Lean roots**: `GlobalTheory.Core.Mi.perLaw_holds` (`ConjugateRowPairingPoincareSeriesBesselPeriods.lean:17-24`) and `GlobalTheory.Core.Mi.SBes.PerLaw` (`ThetaIdentityOfMapsAll.lean:130-134`):
  ```lean
  theorem perLaw_holds :
    ∀ (D : D7) (X : HidaSetting D) (h : X.B.I = instOf D) (u : D.what₂.Word)
      (ψ : AddChar (AF D.host.F) ℂ) (A : HSp D) (B : SBes X h u ψ A) (Y : Full X),
      IsStdChar D ψ (-1) → InHH X u Y.hK → B.PerLaw Y

  def PerLaw (Y : Full X) : Prop :=
    ∃ c : ℂ, ∀ (T : Cu X u Y.hK) (f : X.B.I.GA → ℂ) (φ : L2X X),
      RowFun X f → (φ : X.B.I.GA → ℂ) =ᵐ[muX X] f →
      ⟪star φ, PuFun X u Y.hK (Y.Dt u) T⟫_ℂ =
        c * ∫ y, B.lev.per ψ (B.colForm T.1 (X.Wu u y)) (fun g => f (iotaX X h g * (y, X.xu u))) ∂(X.nuQ u)
  ```
- **Fault**:
  1. Omitted the inner-product convention on $L^2(\mathcal F)$ in the statement (placing `Write \langle\alpha,\beta\rangle=\int_{\mathcal F}\overline\alpha\beta\,d\mu_{\A}` only inside the proof), whereas line 5 of `P6_S6_g.tex` scoped conjugate-linearity in the first variable only to `R43e.L1`–`R43e` and line 357 immediately above `R43g` used the opposite convention $\langle f_1,f_2\rangle=\int_{\mathcal F}f_1\overline{f_2}\,d\mu_{\A}$ of `R43a`~(B), under which $\langle\overline\varphi,\Pu{u}T\rangle=\int_{\mathcal F}\overline\varphi\,\overline{\Pu{u}T}\,d\mu_{\A}$ makes the identity false.
  2. Inherited $\mathrm{ph}\in L^1(\mu_\infty)$ and conclusion (b) of `R43e` from line 370, whereas `perLaw_holds` assumes only the level conditions and `InHH X u Y.hK` (conclusions (i)–(iv) of `R43f` at $u$).
- **Change**: Relaxed the hypotheses in the statement to require only the level conditions and conclusions (i)–(iv) of `R43f` at $u$, defined $\langle\alpha,\beta\rangle=\int_{\mathcal F}\overline\alpha\beta\,d\mu_{\A}$ explicitly in the statement, added a `Ledger` remark after `\end{proof}` noting that without (b) of `R43e` Step~1 of the printed proof still has to verify $\int_{\mathcal F_u}\abs{\mathrm{Ph}_T}\,d\mu_{\A}<\infty$ directly from (W4) and compactness of $S^{\mathrm{rat}}(u)\backslash S(u)(\A)$ and $x_u\overline{K_2}$, and reported `res:P6.S6.R43g` under `needs_proof_repair`.

---

### 14. `res:P6.S6.R44` (`P6_S6_g.tex`) — **WRONG** (`needs_proof_repair`)
- **Lean roots**: `GlobalTheory.MiTop.miStar2_of_bot_lev_fam_served_puNZ` (`MiStar2OfFamilies.lean:23-25`), `GlobalTheory.MiTop.PuNZ` (`PairForm.lean:143-145`), and `Formalism.IndefR.Cx.CxData.MIstar2` (`IsometricPeriodsOfUnitHypotheses.lean:21-29`, `IsometricPeriodsOfHypotheses.lean:97-104`):
  ```lean
  theorem miStar2_of_bot_lev_fam_served_puNZ :
    GlobalTheory.Published.DiscreteSeriesClassification →
    GlobalTheory.Published.CuspRapidDecay →
    GlobalTheory.Published.HarishChandraModules →
    ∀ ... (W : RealPackAlt ex),
      BottomHypotheses W → LevelHypothesis W → FamilyAllConditions W → FamilyServedCondition W →
      PuNZ D → (packageCoefficientSpace W).MIstar2 (W.Q.F.eV (packageCoefficientSpace W).zs) W.Q.sEE

  def PuNZ (D : D7) : Prop :=
    ∀ u, ∃ φ : (D.mem u).A.Mram, D.s.Pu u ((D.s_Cu u).symm ⟨φ.1, φ.2.1⟩) ≠ 0

  def MIid ... : Prop :=
    ∀ u t (φ : Fin ((fc X.zs).Dc.a u) → K) (F : Fin ((fc X.zs).Df1.nV t) → K),
      d.ζC u t * Bs.v0.embedding ((fc X.zs).Dc.Pt u t φ F) =
        d.a u * ⟪sEE (d.V (X.Θ t (X.jR t (eV t F)))),
                 (fc X.zs).Sp.Pu u ((d.U u).mulVec (cpt Bs.v0.embedding φ))⟫_ℂ
  ```
- **Fault**:
  1. Dropped the three classical hypotheses `DiscreteSeriesClassification`, `CuspRapidDecay`, `HarishChandraModules` (`\cref{res:A.6.1,res:A.6.2,res:A.6.3}`).
  2. Wrote `the map \Pu{u} does not vanish on the ramified part \Mram{u} of the column lattice`, reusing `\Pu{u}` for `D.s.Pu u` of the point alongside `(fc X.zs).Sp.Pu u` of the face in (5) and writing the $\OL$-lattice $\Mram{u}$ (`macros.tex`) instead of `PuNZ D` on the complex ramified subspace $\mathsf M^{\mathrm{ram}}_u\subseteq\mathsf M^0_u$ (`(D.mem u).A.Mram`, transported by $\kappa_u^{-1}$).
  3. Reused $v_0$ with two meanings inside one statement: as the infinite place `Bs.v0` in $X^c_u(v_0)^{-1}$ in (2), and as the ring embedding `Bs.v0.embedding : L →+* ℂ` in $v_0(\kappa)$, $v_0(\mathrm{Pt}_{u,t}(\varphi)(F))$, and $v_0(\varphi)$ in (3) and (5).
  4. Omitted the linearity convention of $\langle\cdot,\cdot\rangle$ on $HH$ in (5) (`⟪·, ·⟫_ℂ` is conjugate-linear in the first variable, whereas `R43a` used linear-in-first-variable).
- **Change**: Added `\cref{res:A.6.1,res:A.6.2,res:A.6.3}`; stated `PuNZ D` as non-identically-zero restriction of the composite of $\kappa_u^{-1}\colon\mathsf M^0_u\to\mathsf C^S_u$ with the Bessel--Poincaré map $\mathsf C^S_u\to\mathsf H$ of the point to $\mathsf M^{\mathrm{ram}}_u\subseteq\mathsf M^0_u$; introduced $\sigma_{v_0}\colon\LL\to\C$ in (3) and (5); specified conjugate-linearity in the first variable on $HH$ in (5); added a `Ledger` remark after `\end{proof}` noting $v_0$ vs $\sigma_{v_0}$ in Steps~2 and~4; and reported `res:P6.S6.R44` under `needs_proof_repair`.
