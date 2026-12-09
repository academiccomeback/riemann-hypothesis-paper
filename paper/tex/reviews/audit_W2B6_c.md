# Statement audit W2B6_c

Scope: 49 results in P6_S6_d, P6_S6_e, P6_S6_f, P6_S6_g and P6_S7_a. Source of truth: `lean-archive/lean/src` (read only).
Tools: `analysis/rhq.py sig|src`, `analysis/rhx.py`, plain grep over the archive.

Totals: 46 EXACT, 1 DEVIATION, 1 WRONG, 1 NOT CHECKED. 2 statements corrected. No proof needs repair.

Files changed (statement text only):
- `paper/tex/sections/P6_S6_e.tex`: R42.L9 (ii). Rebuilt as `P6_S6_e_audit`: 47 pages, 0 undefined control sequences, 0 multiply defined labels.
- `paper/tex/sections/P6_S7_a.tex`: R05.L1. Rebuilt as `P6_S7_a_audit`: 39 pages, 0 undefined control sequences, 0 multiply defined labels.

## Table

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P6.S6.R27 | GlobalTheory.T.period_linear_relation_density_of_unfolding_steps | EXACT | - | - |
| P6.S6.R28.L5 | GlobalTheory.ValMoveProof.valMove | EXACT | (b) is stronger than `valMove`. It is exactly `RealTransSm.rTrans_eq_map`, which is also proved. | - |
| P6.S6.R32.L1 | GlobalTheory.SeeSaw.VCom | EXACT | All place laws were unfolded and agree. | - |
| P6.S6.R32.rem | (remark, no \Lean line) | EXACT | The hypothesis claims were checked against the Lean statements. Its descriptions of how the formal proofs go are not statements and were not audited. | - |
| P6.S6.R42.L1 | GlobalTheory.MiS.RealPackAlt | NOT CHECKED | (d')-(h) were checked and agree. The component lists (a1)-(a3), (b), (c) were not unfolded down to the fields of `RealPackAlt` (`R`, `S`, `P`, `Dcf`, `Spf`, `Zscf`, `Q : IndefiniteRealisation ...`); only the top level was compared. | - |
| P6.S6.R42.L2 | GlobalTheory.Fam.unitRatio_laws | EXACT | - | - |
| P6.S6.R42.L3 | GlobalTheory.T.seeSaw_totalConstant_ratio_of_factor_ratios | EXACT | - | - |
| P6.S6.R42.L20 | GlobalTheory.LevNorm.setting_normaliser | EXACT | - | - |
| P6.S6.R42.L8 | GlobalTheory.T.exists_botDat_of_placedP_framed | EXACT | - | - |
| P6.S6.R42.L9 | GlobalTheory.T.all_true_family_datum_alt | DEVIATION | (ii) said the bottom vector zeta_0 equals z_0. In Lean, the image `iB *ᵥ zeta_0` in X_m equals z_0. zeta_0 lies in E^{rk L_z} and z_0 in E^{N_m}. | (ii) now says i_2 zeta_0 = z_0, where i_2 is the second matrix of X_m = X' ⊥ L_z (R13 (d)). |
| P6.S6.R42.L9led | (ledger remark) | EXACT | It still agrees after the L9 change ("embedding and z_0 clauses"). | - |
| P6.S6.R42.L12 | GlobalTheory.T.seeSaw_latticeFramePins_finiteIntegralLaws | EXACT | - | - |
| P6.S6.R42.L13 | GlobalTheory.T.true_geometry_family_invariance_alt | EXACT | - | - |
| P6.S6.R42.L21 | GlobalTheory.Fam.CommutingVectorTie | EXACT | - | - |
| P6.S6.R42.L22 | GlobalTheory.T.weilOK_of_rank_one_gram' | EXACT | - | - |
| P6.S6.R42.L23 | GlobalTheory.T.realEq_of_colOK' | EXACT | - | - |
| P6.S6.R42.L15 | GlobalTheory.T.true_geometry_family_column_data_alt | EXACT | - | - |
| P6.S6.R42a.L2 | GlobalTheory.T.pushforward_haar_realPoints_times_level | EXACT | - | - |
| P6.S6.R42a.L15 | GlobalTheory.T.fockVectors_at_one_realPlace_over_vacuum | EXACT | - | - |
| P6.S6.R42a.L16 | GlobalTheory.T.weilGenerator_quadratic_oneParameter_at_place | EXACT | - | - |
| P6.S6.R42a.L17 | GlobalTheory.T.exists_fockPolynomial_operator_heisenberg_derivative | EXACT | - | - |
| P6.S6.R42a.L18 | GlobalTheory.ArchRec.FockCoef.family_eq_zero | EXACT | - | - |
| P6.S6.R42a.L11 | GlobalTheory.T.fockCoefficient_realPlace_two_vacua | EXACT | Inner-product conventions were checked (conjugate-linear in the first slot). | - |
| P6.S6.R43d | CompanionTheory.Lime.BM.uniqGap_holds | EXACT | In (ii), "as in (i)" is right. `GapOK` = `1 ≤ k ∧ 120N³ ≤ h ∧ 2M·exp(AS+AG)+AG+3 ≤ aOf r h ∧ 9(r+1)N²+3AG+3 ≤ aOf r h`. | - |
| P6.S6.R43e.L8 | ReciprocityTheory.ChartRestriction.DS.S7.psiAll | EXACT | - | - |
| P6.S6.R43e.L9 | ReciprocityTheory.ChartRestriction.DS.Lap.NVHTop.intS | EXACT | - | - |
| P6.S6.R43e.L10 | ReciprocityTheory.ChartRestriction.DS.Lap.TransportInt.transport_of | EXACT | - | - |
| P6.S6.R43e.L11 | ReciprocityTheory.ChartRestriction.DS.Lap.Base.stepIBase | EXACT | - | - |
| P6.S6.R43e.L12 | ReciprocityTheory.ChartRestriction.DS.Lap.Capelli.capelliB | EXACT | - | - |
| P6.S6.R43e.L13 | ReciprocityTheory.ChartRestriction.DS.Lap.step | EXACT | - | - |
| P6.S6.R43e.L14 | ReciprocityTheory.ChartRestriction.DS.Lap.walk | EXACT | - | - |
| P6.S6.R43e.L15 | Formalism.L2.SG.SplitPrimeNormLemmas.BesselNVGap | EXACT | - | - |
| P6.S6.R43e.L4 | Formalism.L2.SG.Pf.WuDec.coefWeighted_of_gap | EXACT | (a) agrees with `CoefWeighted`, `CoefWeightedLoc` and `GapHyp` = (GH). (c) gap h = 16r^19 and GapOK: Lean `LocalUniquenessReduction.lean:444`. (d) agrees with `WlocExists`. (e) agrees with `BesselOfW` and `IsBesselMapSm`; the order νη vs h·m is equivalent because ψ_v is H_v-invariant. (b) is Schur, cf. `eFun_conv`. | - |
| P6.S6.R43f.L1 | Formalism.L2.SG.PoincareInHH.Cut.nfinGroup_holds | EXACT | - | - |
| P6.S6.R43f.L3 | Formalism.L2.SG.Closed.fold_L2_first | EXACT | - | - |
| P6.S6.R43f.L4 | Formalism.L2.SG.PoincareInHH.PoincareSetting.PhProps | EXACT | - | - |
| P6.S6.R43g | GlobalTheory.Core.Mi.perLaw_holds | EXACT | - | - |
| P6.S6.R44 | GlobalTheory.MiTop.miStar2_of_bot_lev_fam_served_puNZ | EXACT | The x/0 convention in (2) is stated explicitly. | - |
| P6.S7.R02.L1 | GlobalTheory.NormExact.IsExact.reads_om | EXACT | - | - |
| P6.S7.R02 | GlobalTheory.NormRatio.theta_lift_petersson_norm_eq_rallis_integral | EXACT | - | - |
| P6.S7.R03.L1 | GlobalTheory.NormExact.exact_dictionary | EXACT | - | - |
| P6.S7.R03 | GlobalTheory.NormRatio.petersson_norm_bottom_theta_lift_eq | EXACT | - | - |
| P6.S7.R05.L1 | GlobalTheory.T.bottom_thetaIntegral_classSum_formula | WRONG | Quantifier order. The paper had ∃ v,v' before all (δ,t_0). Lean has ∀ (δ t0), ∃ v ≠ 0, ∀ s Q (P P' : Pair D ⊤ δ t0 Q). | "and all δ,t_0" is added before ∃ v,v', and "with these δ,t_0" after "every bottom pair". |
| P6.S7.R05.L3 | GlobalTheory.T.bottomTriple_thetaKernel_minors_eq_const_conjJet | EXACT | - | - |
| P6.S7.R05.L2 | GlobalTheory.T.bottomTheta_kernel_finiteDimensional | EXACT | - | - |
| P6.S7.R05.L2.rem | (remark, no \Lean line) | EXACT | - | - |
| P6.S7.R05 | GlobalTheory.T.theta_bottom_formula_large | EXACT | δ,t_0 are already fixed before Ω, so it is consistent with the corrected R05.L1. | - |
| P6.S7.R06.L1 | GlobalTheory.SqStepArith.stepFac_ratio_core | EXACT | - | - |
| P6.S7.R06 | GlobalTheory.T.exists_factor_of_isStageC | EXACT | (a)-(f) were checked. (c) agrees with `witt_tower_norm_step_of_large_rank`. The thresholds 0 in (f) come from `refine ⟨0, fun ε CF _ => ⟨0, 0, ...⟩⟩` in `theta_tower_bottom_constant_ratio`. | - |

## Details

### P6.S6.R42.L9 (DEVIATION, corrected)

Printed (ii), before:
"the embedding condition at the top holds, and the bottom vector $\zeta_0$ is the template vector $z_0$;"

Lean (`GeometricFamily.True`, the truth predicate in `GlobalTheory.T.all_true_family_datum_alt`):
`z0 : ∀ r, vecB (a.g.oT B.R.m rfl) o.ζ₀ r = TC.z0 X u (…)`, where
`def vecB {S₀ A L : HSp D} (o : OrthDec S₀ A L) (ζ : Fin L.rank → D.host.E) : Fin S₀.rank → D.host.E := o.iB *ᵥ ζ`
(`WittSmallGroupEmbeddingMemPointwiseStabilizerIso.lean:117`). `iA`/`iB` are the first and second matrices of the orthogonal decomposition, cf. `StdSp.iA`/`StdSp.iB` in `ExistsIsComOfOf.lean:128-129`. The decomposition is the one at level m of g_a, which is X_m = X' ⊥ L_z, and in R13 (d) the second matrix is i_2.

So Lean states i_2 ζ_0 = z_0 in E^{rk X_m}. The printed text compared ζ_0 ∈ E^{rk L_z} = E^1 with z_0 ∈ E^{N_m}, which as written is ill-typed. The intended meaning is the Lean one, so this is classed as DEVIATION.

After the change, (ii) reads: "... the embedding condition at the top holds, and the image $i_2\zeta_0\in E^{\rk X_m}$ of the bottom vector, $i_2$ the second matrix of the orthogonal decomposition $X_m=X'\perp L_z$ of $g_{\mathsf a}$ (\cref{res:P6.S6.R13}(d)), is the template vector $z_0$;"

The proof of L9 only cites "the top embedding and $z_0$ clauses", so it still holds. The ledger remark L9led also still agrees.

Not edited (outside the listed results): the proof of P6.S6.R42.L14 (line ~1501) says "By the truth of $\mathsf a$ the bottom vector is the template vector $z_0$". There the bottom vector is plainly the vector in X_m (it has N_m coordinates), so the argument stands. A later pass may want the same i_2 wording there.

### P6.S7.R05.L1 (WRONG, corrected)

Printed, before: "for every standard Weil datum $\mathbf W$ of the grid, all $0\le i,j<m$ and every bottom triangle $X$ ... for $(i,j)$: there are $v,v'\in\C^\times$ such that for every twist $\mathfrak s$, every bottom pair $(\mathcal P,\mathcal P')$ of the square $(i,j)$ at $\mathfrak s$ ...". This puts v, v' before every (δ, t_0), so they would be uniform in the parameters of the bottom pairs.

Lean, the first root `GlobalTheory.T.bottom_thetaIntegral_classSum_formula` (`BottomThetaIntegralClassSumFormula.lean:54-64`):
```
∀ (W : G.Weil), IsStdChar D W.ψ (-1) → ∀ (i j : Fin D.R.m) (A A' WW : HSp D) (X : Tri T A A' WW) (δ t0 : ℂ), IsBottomTri W i j X →
  ∃ v : ℂ, v ≠ 0 ∧ ∀ (s : T) (Q : ℕ) (P P' : Pair D ⊤ δ t0 Q), IsBottom G s i j (modT G s) P P' → ...
```
The second identity, `GlobalTheory.T.bottom_classSum_smallStage_eq` (`BottomClassSumSmallStageEq.lean:100-111`), has the same shape: `(δ t0 : ℂ), IsBottomTri W i j X → ∃ Ω₁ : ℂ, Ω₁ ≠ 0 ∧ ∀ (s : T) (Q : ℕ) (P P' : Pair D ⊤ δ t0 Q), ...`.

So Lean proves the constants per (δ, t_0). The printed form is stronger than what Lean states.

Remark: in the proof of `BotFormula.bottom_thetaIntegral_eq_classSum`, v is taken from `integral_fundamentalDomain_eq_vol_mul_classSum A … X.m X.fd …` before δ and t_0 are used. So the v of the first identity is in fact uniform. The v' side was not traced, so the uniform form is not established by the formal statements. I therefore class it as WRONG ("not what Lean proves") rather than as a proved stronger form.

After the change: "... and every bottom triangle $X$ over $(\mathsf A,\mathsf A',\mathsf W)$ for $(i,j)$, and all $\delta,t_0$: there are $v,v'\in\C^\times$ such that for every twist $\mathfrak s$, every bottom pair $(\mathcal P,\mathcal P')$ with these $\delta,t_0$ of the square $(i,j)$ at $\mathfrak s$ ...". This uses the same wording as R03 and R05.L2 in the same file.

The proof gets a constant from the measure only, so it proves even the stronger form and needs no repair. The users R05 (and (b) of its proof, "With $v'$ of R05.L1") fix δ and t_0 first, so they are unaffected.

### P6.S6.R42.L1 (NOT CHECKED)

This is a construction/notation lemma for real packages. Items (d')-(h) were compared with Lean and agree. The component descriptions (a1)-(a3), (b) and (c) name components buried inside `RealPackAlt.Q : IndefiniteRealisation R P Dcf Spf Zscf S Ks`. They were not unfolded down to their fields, so the result is not marked EXACT.

### Notes on letter use (no change)

R43e.L4 (e) uses a bare $\nu\in N_v$ next to the measure $\nu_{u,v}$. These are distinct symbols and the scope is local, so I made no change.
