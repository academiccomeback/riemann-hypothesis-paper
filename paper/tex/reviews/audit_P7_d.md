# Statement audit, batch P7_d

Files audited:
- `paper/tex/sections/P7_S5_e.tex` (`P7.S5.R19.D1`–`D4`, `P7.S5.R19.L1`–`L11`, `P7.S5.R19`)
- `paper/tex/sections/P7_S5_f.tex` (`P7.S5.R20.L1`–`L3`, `P7.S5.R20`)
- `paper/tex/sections/P7_S6_a.tex` (`P7.S6.R01.L1`–`L2`, `P7.S6.R01`, `P7.S6.R02.L1`–`L4`, `P7.S6.R02`)
- `paper/tex/sections/P7_S6_b.tex` (`P7.S6.R12.L1`–`L3`, `P7.S6.R12`)
- `paper/tex/sections/P7_S6_c.tex` (`P7.S6.R15.L1`–`L5`, `P7.S6.R15`)
- `paper/tex/sections/P7_S7_a.tex` (`P7.S7.R01`)

Source of truth: `lean-archive/lean/src` (read only), inspected with `analysis/rhq.py` (`sig`, `src`, `file`) and `analysis/rhx.py` (`show`, `find`). Every numbered result (`\label{res:...}`, excluding `.Ledger` / `.ledger` and comparison remarks `rem:*.cmp`) was compared against the first Lean root on its `\Lean` line, the definitions and structures it unfolds to, and companion roots where a unit bundles multiple parts. Un-Leaned expository remarks (`P7.S6.R01.rem`, `P7.S6.R02.rem`, `P7.S7.R01.rem`) were also checked against the same Lean definitions and found accurate.

Totals: **39** numbered results (`16 + 4 + 8 + 4 + 6 + 1`):
- **EXACT**: **35** (including 7 generalized, stronger, or explicit-threshold statements proved in the text)
- **DEVIATION**: **2** (`P7.S5.R19.L5`, `P7.S6.R12`)
- **WRONG**: **2** (`P7.S5.R19.D2`, `P7.S5.R19.D3`)
- **Statements corrected**: **4** (`P7.S5.R19.D2`, `P7.S5.R19.D3`, `P7.S5.R19.L5` in `P7_S5_e.tex`; `P7.S6.R12` in `P7_S6_b.tex`)
- **Proof repairs needed (`needs_proof_repair`)**: **0** (`[]`)

Recompilation (`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "<file>" --name <key>_audit`):
- `P7_S5_e_audit`: OK, 23 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 2pt; 72 expected cross-file undefined references).
- `P7_S6_b_audit`: OK, 12 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 5pt; 41 expected cross-file undefined references).
- `P7_S5_f.tex`, `P7_S6_a.tex`, `P7_S6_c.tex`, `P7_S7_a.tex` were unchanged.
- Originals before edits are backed up in `paper/tex/build/scratch_audit_P7_d/orig/`.

## Summary table

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| `P7.S5.R19.D1` | `GlobalTheory.TwU.ModelsOK` | EXACT | — (`ModelsOK`, `CmpLite`, `SiteAdm`, `ModelsAt`, `TwForms`, `GIdx`, `HNeZero`, `DV.Used`, `G.LatTied`, `G.rG`, `G.KG`, `G.vGeLat`, `G.vUnit`, `DV.ur`, `FormalGroupSystem.Sys`, `Std`, `admitted` agree across (a)–(f)) | none |
| `P7.S5.R19.D2` | `Formalism.L2.Ker.KerEntTied` | WRONG | `δ_ok : IsDiscriminantTwelfthRootOfIdealLattice D cc δ` is `δ^12 = discr (lamOf D cc 1)`, i.e. discriminant of `$\phi_0(\mathfrak c)$`, not `$\delta\mathfrak c$` (whose discriminant is `1`) | corrected `discriminant of the lattice $\delta\mathfrak c$` to `$\phi_0(\mathfrak c)$` |
| `P7.S5.R19.D3` | `GlobalTheory.TwV.Lt.CurveEx` | WRONG | `CurveIn` and `GL3Theta.At` require `IsDiscriminantTwelfthRootOfIdealLattice D cc δ` (`$\delta^{12} = \Delta(\phi_0(\mathfrak c))$) and `g.abelian₂ = lamOf D cc δ` ($\Lambda_g = \delta\phi_0(\mathfrak c)$); printed `$\mathrm{CI}$` wrote `$\delta^{12}$` as discriminant of `$\delta\mathfrak c$` twice. Also `G1.W` uses `wModel` (`lamC` `0` off `$\Qbar$`, `eisG` `tsum` = `0` if non-summable) | corrected both occurrences of `$\delta\mathfrak c$` to `$\phi_0(\mathfrak c)$` in `$\mathrm{CI}$` (with `$\Lambda_g=\delta\mathfrak c=\delta\,\phi_0(\mathfrak c)$`), and added totality parenthetical to `$W_g$` |
| `P7.S5.R19.D4` | `GlobalTheory.Svd.Part` | EXACT | — (`Part`, `HasPart`, `ColT`, `positionOf` agree) | none |
| `P7.S5.R19.L1` | `GlobalTheory.T.tuplesLocalModels_of_otherDivisionLatticesHeights` | EXACT | — (`ModelsAt D O → ModelsAt (setDiv D N h) (O.tr N h)`) | none |
| `P7.S5.R19.L2` | `GlobalTheory.Svd.jointsAt_all_std` | EXACT | — (`Part ∧ LatTied → (∃ t, ∀ μ, JointsAt t μ) ∧ (M1)`) | none |
| `P7.S5.R19.L3` | `GlobalTheory.Pdv.stepZero_trivial_stabilisers_trueColumns` | EXACT | stronger, proved: drops unused `TC.Pins` and proves trivial step-0 stabilisers for all labels `$\mu$`, not only used labels (`Stab0`) | none |
| `P7.S5.R19.L4` | `GlobalTheory.TwU.std_at_served` | EXACT | — (`StdAtW` / `Std` fields agree) | none |
| `P7.S5.R19.L5` | `GlobalTheory.T.jointData_at_p_and_adelicDatum_nonempty` | DEVIATION | In (iv), `AdLawAt.mu_unr` requires triviality on integral norm-one ideles `= 1` at places below `SB = rowSG` (level primes `{g_0, g_1}` and twisting primes of `μ`), not `"unramified integral norm-one units"`; `AdLawAt.mu_rat` uses `(D.hc τ).e ⟨i, hi⟩` for `muT (i + 1)`, which in 1-based paper indexing (`P3.S4.R01(a)`) is the `(i+1)`-th Harish-Chandra exponent, not `"the i-th"` | replaced `"unramified integral norm-one units"` with triviality on integral norm-one finite ideles `= 1` at every place of `$\Ep$` below `{g_0,g_1}` and the twisting primes of `$\mu$`; changed `$i$-th` to `$(i+1)$-th` |
| `P7.S5.R19.L6` | `GlobalTheory.T.latticeTuple_joint_dictionary` | EXACT | — ((1)–(7) match the roots in `\Lean`: `latticeTuple_joint_dictionary`, `kernelSite_*`, `allSites_k1_*`, `place_extends_to_iso`, `tieStab_kaAtAny`, `series_reading_entries`, `series_compatibility_of`) | none |
| `P7.S5.R19.L7` | `GlobalTheory.TwV.admissible_at_each_site` | EXACT | — (`AdmAtEnt2 → AllSites (Used → Stab0 → admitted S.Y)`) | none |
| `P7.S5.R19.L8` | `GlobalTheory.T.jointSite_chain_compared_carries_admittedSystem` | EXACT | — (`CmpLite ∧ SiteAdm` from `Joint`, `Used`, `Stab0`, `2*rG ≤ k`, `AdmAtEnt2`, `CurveEx`) | none |
| `P7.S5.R19.L9` | `GlobalTheory.T.thetaLocalModels_of_splitUnramified_joints` | EXACT | — (`ModelsOK` from `JointsAt` at used `μ`, `(M1)`, `Stab0`, `2*rG ≤ k`) | none |
| `P7.S5.R19.L10` | `GlobalTheory.TwU.two_rG_le_k_of_size` | EXACT | first sentence matches `two_rG_le_k_of_size`; second gives explicit threshold `x ≥ 71/ε` witnessing `two_rG_le_k_large` (proved) | none |
| `P7.S5.R19.L11` | `GlobalTheory.TwV.Lt.inert_theta_admissibility_of_complex_multiplication` | EXACT | — (`CM2 → AdmAtEnt2`) | none |
| `P7.S5.R19` | `GlobalTheory.T.tuplesHaveLocalModels_at_constructedPoint_over_trueColumns` | EXACT | — ((a) = first root, (b) = `rowTwU`, (c) = `inert_theta_admissibility_of_complex_multiplication`) | none |
| `P7.S5.R20.L1` | `GlobalTheory.Svd.servH_row_of_artin` (lines 21–23) | EXACT | — (all 6 implications from `GlobalArtinReciprocity` match `BundleBothPartsOfStandardKernelOfGlobalArtinReci.lean:21-24`) | none |
| `P7.S5.R20.L2` | `GlobalTheory.ShapeUniform.shape_uniform` | EXACT | explicit threshold `x_\sharp(\varepsilon) = \max(x_6(\varepsilon), 3^{5/\varepsilon})` for `shape_uniform`'s `∃ x₀` (proved); `(Sh1)`–`(Sh10)` match `OrbitPlaces.Shape` (`fillG = fill - kaJ`) | none |
| `P7.S5.R20.L3` | `GlobalTheory.PdvTie.at_of_stdTie` | EXACT | — (`StdAt`/`StdTie` and `(H8)`–`(H10)` + `Shape` give `Pdv.At` = `(K1)`–`(K10)`) | none |
| `P7.S5.R20` | `GlobalTheory.Svd.servH_row_of_artin` | EXACT | — ((i) = `kernelDatumConditions_at_standardKernelComparison` + L2; (ii) = `servH_row_of_artin` + L1; (iii) packages `servH_row_linkR_alt` / `row_hServ_of_kerServ_alt` / `SelectionServesFamily` via `Des(WithChN 𝒜)`) | none |
| `P7.S6.R01.L1` | `Formalism.MainNotions.DIV.Lemmas.theta_isometry_facts_hold` | EXACT | generalized, proved: first root is `ConclusionW D` (at `Lt = Pl D`), specializing the third root `cutKW_holds : CutKW.KW` (arbitrary finite `Lt`) | none |
| `P7.S6.R01.L2` | `Formalism.MainNotions.OrbitPlaces.norm_le_iff` | EXACT | — (`norm_le_iff`, `norm_p`, `le_vAdd_of_norm_le`) | none |
| `P7.S6.R01` | `Formalism.MainNotions.OrbitPlaces.kform_of_ker` | EXACT | — (matches `kform_of_ker` / `stmtK`; `P7.S6.R01.rem` records packaging) | none |
| `P7.S6.R02.L1` | `Formalism.MainNotions.OrbitPlaces.compose` | EXACT | — (`ValuationComposition`) | none |
| `P7.S6.R02.L2` | `Formalism.BasicNotions.posPl_add` | EXACT | — ((a)–(e) and sums match `posPl_*`, `isReps_repsPl`, `sum_orb*`, `FOrb_step`, `lpF_shift`, `sum_orbits`) | none |
| `P7.S6.R02.L3` | `Formalism.MainNotions.OrbitPlaces.entI_of` | EXACT | — (`entI_of`, `entC_of`, `sumI` with `betaI`, `g0Pl`, `errF`, `OrbGe`, `OneGe`, `BeOK`) | none |
| `P7.S6.R02.L4` | `Formalism.MainNotions.OrbitPlaces.liftI_of` | EXACT | — (`liftI_of`, `liftC_of`, `liftD_of`, `Exc`, `cls_ramD`) | none |
| `P7.S6.R02` | `Formalism.MainNotions.OrbitPlaces.lift_bounds_of_essential` | EXACT | — (`admitted → Core → Conclusion₂` and `lift_bounds_of_kernelForm`; `P7.S6.R02.rem` records unused repeated clauses) | none |
| `P7.S6.R12.L1` | `GlobalTheory.LvT.levelChainSharpColumnValuation_of_stability` | EXACT | stronger, proved: drops unused `(F2)` from `FormsStable` and unused bounds (`0 ≤ sDiv ≤ Wt`, `detShift`, `lamT.w 0 ≤ Wt`) from `WtBounds`; noted in `rem:P7.S6.R12.cmp(4)` | none |
| `P7.S6.R12.L2` | `GlobalTheory.LvT.TwSharp.tupleChainSharpColumnValuation_of_twisted` | EXACT | (a) generalized to arbitrary second chain `X'` (`StartTie.nlam_map`); (b) strengthens `v_w(a) ≥ -e_w m E_T` (`VGe`) to `a ∈ 𝕃^\times` (`a ≠ 0`) with equality `v_w(a) = -e_w m E_T(u,w)` (proved) | none |
| `P7.S6.R12.L3` | `GlobalTheory.LvT.Built.TrueCols.trueColumns_chain_last_step_sharp_bound` | EXACT | — ((i)–(vi) match the assembly roots) | none |
| `P7.S6.R12` | `GlobalTheory.T.levelPrimeColumnValuations_bundlePoints_overColumns` | DEVIATION | In (c), `LevelPrimeColumnValuationsClosed` closes over `W3 𝒜 := W1 𝒜 ∧ ChosenE 3 ∧ TuSize ∧ DGamSize`, where `W1` includes `DGamSmooth` (`\cls^{\rm sm}`) and `TwGood` (`\cls^{\rm tw}`). Printed text defined `$\mathcal W_3(\cls)$` as working class (`\cls^{\rm w}`) with `ChosenE 3`, `TuSize`, `DGamSize`, omitting smooth `$D_\Gamma$` and the twist condition | added `with smooth $D_\Gamma$ and the twist condition (\cref{res:P3.S4.R12}~(e), \cref{res:P3.S4.R09a}~(b))` and noted `; this is the class $\Des(\cls)$ of \cref{res:P3.S4.R12}~(e)` |
| `P7.S6.R15.L1` | `GlobalTheory.PerRed.vAdd_nat` | EXACT | generalized, proved: `vAdd_nat` + `vAdd_card_le`; weighted-sum statement generalizes `vAdd_dvd_le`/`pair_add_ge` | none |
| `P7.S6.R15.L2` | `GlobalTheory.PerRed.admissiblePeriodZero_of_classPeriodDecomposition` | EXACT | — (`admissiblePeriodZero_of_classPeriodDecomposition`, `perTwAt_of_perDecTw`) | none |
| `P7.S6.R15.L3` | `GlobalTheory.PairAtClass.pair_integral` | EXACT | — (assembles `pair_integral`, `RowInt`, `RowVal`, `perDec0At_std`, `perDecTwT_of_std` into `PerDec0`/`PerDecTw`) | none |
| `P7.S6.R15.L4` | `Formalism.MainNotions.product_first_zeroth_parts.Pt_loc` | EXACT | — ((C1)–(C4) extract used fields of `Pend`/`PendTw`; (a)–(c) match `Pt_loc`/`Pt_locT`, `PRat_of`, `Pt_integral`, `cplx_of_place`) | none |
| `P7.S6.R15.L5` | `GlobalTheory.gLevH_chi_pow_eq_one_and_mem_range` | EXACT | — (`gLevH_chi_pow_eq_one_and_mem_range`, `lamJ_zero_blocks_mem_range_and_pow_eq_one`) | none |
| `P7.S6.R15` | `GlobalTheory.T.period_entries_tie_and_level_valuations_at_built` | EXACT | — ((i)–(viii) match the six rows, `OverCols`, `goodTwistCores_over_trueColumns`, `six_rows_at_member_alt`, `ValidForConstructedPointClasses`; `rem:P7.S6.R15.cmp` documents pointwise roots vs (viii)) | none |
| `P7.S7.R01` | `Formalism.MainNotions.G.HidaSetting` | EXACT | — ((a)–(g) match `HidaSetting`, `UnramifiedQuadraticSetting`, `IsDominant`..`LPprime`, with totality conventions (`Nat.card=0`, `0⁻¹=0`, empty `⨅=⊤`) explicitly stated) | none |

## Details for WRONG and DEVIATION

### `P7.S5.R19.D2` (`WRONG`; corrected, no proof repair needed)

**Lean evidence.**
- `Formalism.L2.Ker.KerEntTied` (`Formalism/LocalToGlobal/KernelLattices/FirstKernelLawReading.lean:395-401`):
  ```lean
  structure KerEntTied (ex : Extra D L hT Gi Gl K Y cX) where
    cc : Ideal (𝓞 D.host.K)
    cc_rec : cc = D.host.ccK
    cc_ok : TaylorLogMetric.IsCurveIdeal D cc
    δ : ℂ
    δ_ok : TaylorLogMetric.IsDiscriminantTwelfthRootOfIdealLattice D cc δ
    B : Base D cc δ
  ```
- `Formalism.MainNotions.TaylorLogMetric.lamOf` and `IsDiscriminantTwelfthRootOfIdealLattice` (`Formalism/SharpRestriction/GlobalSchurBounds/GeneralLinearActions/IsDiscriminantTwelfthRootOfIdealLattice.lean:53-60`):
  ```lean
  def lamOf (D : D7) (cc : Ideal (𝓞 D.host.K)) (δ : ℂ) : AddSubgroup ℂ :=
    AddSubgroup.closure {w | ∃ c ∈ cc, w = δ * D.host.φ₀ (((c : D.host.K) : D.host.E))}

  def IsDiscriminantTwelfthRootOfIdealLattice (D : D7) (cc : Ideal (𝓞 D.host.K)) (δ : ℂ) : Prop :=
    δ ^ 12 = discr (lamOf D cc 1)
  ```

**What differed.** `P7_S5_e.tex:38` originally described `$\delta=\delta(\mathfrak k)$` as "a twelfth root $\delta=\delta(\mathfrak k)$ of the discriminant of the lattice $\delta\mathfrak c$". By `res:P5.S1.R07(iii)` (`P5_S1_a.tex:240`), $\Delta(\delta\phi_0(\mathfrak c)) = 1$, whereas $\delta^{12} = \Delta(\phi_0(\mathfrak c))$.

**What changed.** Replaced `the lattice $\delta\mathfrak c$` with `the lattice $\phi_0(\mathfrak c)$` in `P7_S5_e.tex:38`. Because `D2` is a definition (and `P7.S5.R19.L5(ii)` refers only to `"a twelfth root"`), no proof repair is needed.

---

### `P7.S5.R19.D3` (`WRONG`; corrected, no proof repair needed)

**Lean evidence.**
- `Formalism.L2.KerInert.AdmLoc.CurveIn` (`Formalism/LocalToGlobal/InertKernelTheory/StatementAdmAt.lean:29-32`) and `Formalism.MainNotions.GL3Theta.At` (`Formalism/SharpRestriction/GlobalSchurBounds/GL3Theta.lean:107-110`):
  ```lean
  def At (D : D7) {p : ℕ} [Fact p.Prime] (cc : Ideal (𝓞 D.host.K)) (δ : ℂ) (g : G1 p) : Prop :=
    IsCurveIdeal D cc ∧ Nat.Coprime (Ideal.absNorm cc) p ∧ IsDiscriminantTwelfthRootOfIdealLattice D cc δ ∧
      g.abelian₂ = lamOf D cc δ ∧ g.Ok

  def CurveIn (D : D7) (p : ℕ) [Fact p.Prime] (cc : Ideal (𝓞 D.host.K)) (δ : ℂ) (g : GL3Theta.G1 p) (B : Base D cc δ)
      (χ : TaylorLogMetric.IdE D → ℂ) (lam : TaylorLogMetric.Qbar →+* ℂ_[p]) : Prop :=
    5 ≤ p ∧ GL3Theta.At D cc δ g ∧ GL3Theta.InertK D p ∧ GL3Theta.ModelOverW g.lam g.abelian₂ g.C ∧
      TaylorLogMetric.IsCurveIdeal D cc ∧ TaylorLogMetric.IsDiscriminantTwelfthRootOfIdealLattice D cc δ ∧
      TaylorLogMetric.IsChi D χ ∧ lam = g.lam ∧ g.abelian₂ = B.tor.abelian₂
  ```
- `Formalism.MainNotions.TaylorLogMetric.lamC`, `wModel`, and `eisG` (`Formalism/SharpRestriction/GlobalSchurBounds/GeneralLinearActions/IsDiscriminantTwelfthRootOfIdealLattice.lean:41-48, 178-185`):
  ```lean
  def eisG (Λ : AddSubgroup ℂ) (k : ℕ) : ℂ :=
    ∑' w : {w : ℂ // w ∈ Λ ∧ w ≠ 0}, 1 / (w : ℂ) ^ (2 * k)

  def lamC {p : ℕ} [Fact p.Prime] (lam : Qbar →+* ℂ_[p]) (x : ℂ) : ℂ_[p] :=
    if h : x ∈ Qbar then lam ⟨x, h⟩ else 0

  def wModel {p : ℕ} [Fact p.Prime] (lam : Qbar →+* ℂ_[p]) (Λ : AddSubgroup ℂ) : WeierstrassCurve ℂ_[p] :=
    ⟨0, 0, 0, lamC lam (-(g2 Λ) / 4), lamC lam (-(g3 Λ) / 4)⟩
  ```

**What differed.** `P7_S5_e.tex:68` wrote `$\delta^{12}$ is the discriminant of the lattice $\delta\mathfrak c=\delta\,\phi_0(\mathfrak c)$, $\Lambda_g=\delta\mathfrak c$` and later repeated `$\delta^{12}$ is the discriminant of $\delta\mathfrak c$ (\cref{res:P5.S1.R06})` inside `$\mathrm{CI}$` (the wrong lattice `$\delta\mathfrak c$` instead of `$\phi_0(\mathfrak c)$`, and `(CE)` quantifies over `"every twelfth root \delta as above"`). In addition, `G1.W` defines `W_g` for arbitrary `Λ : AddSubgroup ℂ` via Lean's `tsum` (`0` if non-summable) and `lamC` (`0` outside `$\Qbar$`).

**What changed.** In `P7_S5_e.tex:68`, both occurrences were corrected to `$\delta^{12}$ is the discriminant of the lattice $\phi_0(\mathfrak c)$, $\Lambda_g=\delta\mathfrak c=\delta\,\phi_0(\mathfrak c)$` and `$\delta^{12}$ is the discriminant of $\phi_0(\mathfrak c)$ (\cref{res:P5.S1.R06})`. At `P7_S5_e.tex:64`, added `(taking the Eisenstein sums $g_2(\Lambda_g),g_3(\Lambda_g)$ to be $0$ if non-summable, and extending $\lambda_g$ by $0$ outside $\Qbar$)`. No proof repair is needed.

---

### `P7.S5.R19.L5` (`DEVIATION`; corrected, no proof repair needed)

**Lean evidence.**
- `GlobalTheory.TwU.AdLawAt.mu_unr` and `mu_rat` (`Development/AbelianVarietyTheory/Definitions/GaloisGeometry/ExistsMidLevIff.lean:626-631`):
  ```lean
  mu_unr : ∀ i < D.R.m, ∀ x ∈ U1 (sigD D), x ∈ intU D.host.F D.host.E →
    (∀ v, UnderSB t μ v → prV (E := D.host.E) v (x : AfE D.host.F D.host.E) = 1) → muT (i + 1) x = 1

  mu_rat : ∀ i (hi : i < D.R.m), ∃ e : D.what₂.Tau → ℤ, (∀ τ, ((e τ : ℤ) : ℚ) = (D.hc τ).e ⟨i, hi⟩) ∧
    ∀ z : D.host.Eˣ, (z : D.host.E) * D.host.conj (z : D.host.E) = 1 →
      muT (i + 1) (ratId D.host.F D.host.E z) = ∏ τ, TaylorLogMetric.embT D τ (z : D.host.E) ^ e τ
  ```
- `GlobalTheory.TwU.SB` and `UnderSB` (`ExistsMidLevIff.lean:428-430`) and `Formalism.L2.Col.rowSG`, `uSG`, `QE` (`Formalism/LocalToGlobal/Columns/RowForms.lean:27, 178, 254`):
  ```lean
  abbrev SB : Finset (HeightOneSpectrum (𝓞 t.X.E)) := rowSG t.Pr t.sel (t.tup μ)
  def UnderSB (v : HeightOneSpectrum (𝓞 D.host.F)) : Prop := ∃ P ∈ SB t μ, IsOver v (seamP t.seam P)
  abbrev rowSG := uSG Pr.vGs (QE sel (mu : Chr X.F X.E X.K))
  ```

**What differed.** Two inaccuracies in `P7_S5_e.tex:142` (`L5(iv)`):
1. `mu_unr` does not assert triviality merely on `"unramified integral norm-one units"`; it requires `prV v x = 1` at every place `v` of `$\Ep$` lying under a prime in `SB = rowSG` (i.e. below the level primes `$\{g_0, g_1\}$` and the twisting primes of `$\mu$`).
2. `mu_rat` pairs `muT (i + 1)` with `(D.hc τ).e ⟨i, hi⟩` (`i < D.R.m`). Under the 1-based indexing convention for Harish-Chandra parameters in `res:P3.S4.R01(a)` (`P3_S4_a.tex:10, 16`: `e = (e_1, ..., e_m)`), index `⟨i, hi⟩` is the `$(i+1)$-th` Harish-Chandra exponent $e_{i+1}(\tau)$, not `"the $i$-th"`.

**What changed.** Replaced `"triviality on unramified integral norm-one units"` with `"triviality on integral norm-one finite ideles equal to $1$ at every place of $\Ep$ below the level primes $\{g_0,g_1\}$ and the twisting primes of $\mu$"` and changed `"the $i$-th Harish-Chandra exponent of $\tau$"` to `"the $(i+1)$-th Harish-Chandra exponent of $\tau$"` in `P7_S5_e.tex:142`. The proof cites `adelicChainDatum_characterLaws_jointKernel` by statement only, so no proof repair is needed.

---

### `P7.S6.R12` (`DEVIATION`; corrected, no proof repair needed)

**Lean evidence.**
- `GlobalTheory.T.levelPrimeColumnValuations_bundlePoints_overColumns` (`Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/LevelPrimeColumnValuationsBundlePointsOverColumnStatement.lean:8-10`):
  ```lean
  theorem _root_.GlobalTheory.T.levelPrimeColumnValuations_bundlePoints_overColumns :
    ∀ (Q : V4.Slot), OverCols Q → ∀ (Bd : BdT) (Lk : LkT Bd), AllBundlePointProperties.LevelPrimeColumnValuationsAtBundlePoints Q Lk
  ```
- `LevelPrimeColumnValuationsClosed` (`Development/AbelianVarietyTheory/Definitions/GlobalTwisting/LevelPrimeColumnValuationsAtBundlePoints.lean:15-18`) and `W1`, `W3` (`Development/AbelianVarietyTheory/Definitions/GlobalTwisting/ValidForConstructedPointClassesEventuallyWorking.lean:368-373`):
  ```lean
  abbrev W1 (𝒜 : FamClass) : FamClass := fun Fm =>
    ((𝒜 Fm ∧ DC.DGamDvdF Fm ∧ DC.TameDistinctF Fm ∧ BoxesF Fm ∧ QDRowsF Fm ∧ Fm.CYL ≤ 9) ∧
      Formalism.MainNotions.Pk.DGamSmooth Fm) ∧ TwGood Fm

  abbrev W3 (𝒜 : FamClass) : FamClass := fun Fm =>
    W1 𝒜 Fm ∧ (∃ CH : ℝ, ChosenE Fm 3 CH) ∧ TuSize Fm ∧ DGamSize Fm
  ```

**What differed.** `P3.S4.R12(e)` (`P3_S4_b.tex:134-135`) defines the working class `$\cls^{\rm w}$` via `DGamDvdF`, `TameDistinctF`, `BoxesF`, `QDRowsF`, `CYL ≤ 9` **without** `DGamSmooth` (`$\cls^{\rm sm}$`) or `TwGood` (`$\cls^{\rm tw}$`), and defines `$\Des(\cls) = \operatorname{Des}(\cls^{\rm w}, 3)$` to include both. In `P7_S6_b.tex:206`, `P7.S6.R12(c)` originally defined `$\mathcal W_3(\cls)$` as `"the class $\mathcal W_3(\cls)$ of the families of $\cls$ in the working class (\cref{res:P3.S4.R12}) with design choices for $C_0=3$ and with the size conditions on $\Tu u$ and $D_\Gamma$ (\cref{res:P3.S4.R21})"`, omitting `DGamSmooth` and `TwGood` — defining a strictly larger class than Lean's `W3 𝒜` and conflicting with `P7.S6.R15(vii)` (`P7_S6_c.tex:145`), which states `"\mathcal W_3(\cls) (\cref{res:P7.S6.R12}~(c); it is the class \Des(\cls) of \cref{res:P14.S2.R30d}~(7))"`.

**What changed.** Amended `P7_S6_b.tex:206` to include smooth `$D_\Gamma$` and the twist condition (`\cref{res:P3.S4.R12}~(e)`, `\cref{res:P3.S4.R09a}~(b)`), explicitly noting `; this is the class $\Des(\cls)$ of \cref{res:P3.S4.R12}~(e)`. Because the printed proof of `(c)` at `P7_S6_b.tex:217` uses only `$\Fam\in\mathcal W_3(\cls) \implies \Fam\in\cls$`, narrowing `$\mathcal W_3(\cls)$` leaves the proof complete with no proof repair needed.

## Notes on un-Leaned remarks and checked proof-strength claims

- **Un-Leaned remarks**: `P7.S6.R01.rem` (`P7_S6_a.tex:123-125`), `P7.S6.R02.rem` (`P7_S6_a.tex:304-306`), and `P7.S7.R01.rem` (`P7_S7_a.tex:87-101`) carry no `\Lean` line; their claims about Lean packaging, dropped unused hypotheses/conclusions, and consequences `(i)`–`(vi)` of a local Frobenius datum were verified against the Lean definitions and text.
- **Confirmed stronger / generalized statements**: `P7.S5.R19.L3` (drops `TC.Pins`, all labels `$\mu$`), `P7.S5.R19.L10` (explicit `x ≥ 71/ε` in second sentence), `P7.S5.R20.L2` (explicit `x_\sharp(\varepsilon)`), `P7.S6.R01.L1` (general finite `$\mathfrak S$` via `CutKW.KW`), `P7.S6.R12.L1` (drops unused `(F2)` and unused `WtBounds` inequalities), `P7.S6.R12.L2` (`(a)` general chain `X'`; `(b)` gives `a ≠ 0` and equality), `P7.S6.R15.L1` (general weighted sum beyond `vAdd_nat`).
