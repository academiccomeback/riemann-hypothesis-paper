# Statement audit FA9_05

Scope: the 44 results listed for batch FA9_05 in P9_S7_d, P9_S8_a, P9_S8_b, P9_S8_c, P9_S8_d and P9_S8_e. Each verdict compares the printed statement with the first Lean root on its `\Lean` line. Where the printed result has parts that come from later roots, those roots were read too, as noted.

Totals: 30 EXACT, 1 DEVIATION, 9 WRONG, 4 NOT CHECKED. 10 statements were corrected. One result (P9.S8.R06) has a Ledger remark and needs its proof repaired.

Files changed: P9_S8_a.tex, P9_S8_b.tex, P9_S8_e.tex. All three compile with 0 undefined control sequences: `P9_S8_a_audit` has 82 undefined references, `P9_S8_b_audit` has 12 and `P9_S8_e_audit` has 100, all to other files.

## Table

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P9.S7.R14 | `CompanionTheory.Ar.Num.power_sum_term_linked_tower` | EXACT (stronger form, proved) | Prop6 matches exactly (`deltaTerm`, `pLie`, `pkLow`, `dimFl`, sum over `Ioc B₀ B` restricted to primes not in `bad`). The paper also states that φ_p preserves or swaps the two copies and is the identity at non-primes. Both hold for the φ built in `frobenius_labels_shape`: `labelPerm` when p is prime, otherwise 1, plus `labelPerm_side`. `TowerOrigin.j_eq` gives T.j = D.p. | none |
| P9.S7.R15.L1 | `T.chowla_selberg_period` | EXACT (stronger form, proved) | Curve0, `Ell.HasPeriod`, `IsKroneckerChar` and `meanLog` all match. Clause (i), "every complex uniformisation has lattice c'(Z+Zω)", is `Ell.IsPrincipalAt`, proved in `exists_cmEllipticCurve_integers_with_period`. | none |
| P9.S7.R15.L2 | `T.exists_cm_period_embedding` | EXACT | `CMPack` (k ≤ K, F_c ≤ K, M_± ≤ K, y over F_c with u_i(P) projection), `IsPure`, `IsLocBasis` (n=0 is excluded automatically) all match. Part (i) matches `gram_det_ne_zero_local_basis_cofinite`. | none |
| P9.S7.R15.L3 | `T.frame_function_cm_value` | EXACT | (i) matches. In (ii), `hasInfNorm_value` holds for every k and every r with the relation, and the paper states it for the k and r it constructs. That is a weaker packaging, so the statement is still true. | none |
| P9.S7.R15.L4 | `T.frame_function_cm_height` | EXACT (stronger form, proved) | Lean gives `t : E` with no nonzero condition. The paper says t ∈ E^×, and the proof (`flatGen_finNorm`) takes t = det T with `hT0 : T.det ≠ 0`. The formulas in (i)–(iii) match, and `logIdeal` is log sup. | none |
| P9.S7.R15.L5 | `T.hermitian_metric_log_norm_formula` | EXACT | The hypotheses, both formulas and adelicity match. The paper adds n_± > 0 and t, t' ∈ E^×, which make the totality conventions of `Real.log` explicit (C.1.6). The "Moreover" for N' follows from `TopLL.shift` and `TopLL.corr`. | none |
| P9.S7.R16 | `CompanionTheory.Ar.Flat.propFTop` | EXACT | (i) is `PropF II 4 rd Lval`, with rd = `hostRd` = rd_E and Lval = `hostLval` = Re L'/L(1, quadratic character mod d). (ii) is `tower_identity_at_cutoff` (IdentAt with `restSum`, an absolutely convergent tsum), `tower_height_identity_expansion` and `cutoff_coefficients_bound`. The extra hypotheses of (ii) come from R07 and R08 by reference: `I9 hh` is a hypothesis of R07's root `antisymmetry_tower_theorem`, and `ThmBA` is on R08's Lean line. | none |
| P9.S8.R01 | `CovTop.Deep` | WRONG | (1) The Hodge–Tate valuation was printed as −log\|f(y)\|_p/(e log p). Lean's `htValSet`/`val_vw` gives v_q(p)·(−log\|f(y)\|_p/log p), which restricts to v_q. The printed formula does not, and it contradicts the sentence "restricting to v_q". (2) The deep-cover estimate (`Plug.DeepStR`) quantifies only over chain cores T with `LawsJ T`. The paper had no such hypothesis. Everything else checked matches: `Deep`, `Good`, `GoodL`/`GoodCov` (391·zBase², `expL` = ⌊3L/log 3⌋₊), `DeltaDat.IsLev`, `fieldSz`, `wtOf`, `hodgeWt`, `uPrime`, `rhoB` (vdm=0 gives 1), `vdm`, `logCard`, `countVol`, `volSlope` (ENNReal division), `vZero`, `topDeg`, `compVol` (a=8), `smallOn`, `mixVals`/`htPrimes`, `htEx`, `exTwo`, `costTwo`, `WtGap`, `bndB`, `errX`, `MeanGe`, `MeanAll`, `ell`/`dlogL`. | Formula changed to −v_q(p) log\|f(y)\|_p / log p (with +∞ at 0, and v_q(p) the ramification index). The estimate now says "whose chain core satisfies the core laws". |
| P9.S8.R02 | `CovHt.cover_height_comparison` | EXACT | (a) is `HTCmp`. The Lean statements `FrameCmp.htCmp` and `htLow_all` need only E/Q Galois; the paper also assumes A.9.11, which only weakens its claim. (b) is `HTLow`. (c) is `cost_two_log_bound`. | none |
| P9.S8.R05.L1 | `T.tower_origin_component_bound` | DEVIATION | (i) left out the clause of `Reading.deg`: [Ω_M:κ(Z)] = `Or.Fl.deg`. Later results use d_Fr as Fl.deg. (ii) demanded "algebraic and integral over Z", but `uniform_all_root_origin_bound` assumes only `IsAlgebraic ℤ`. (iii) matches `comp_laws_tower_bound` (`trOf`, `gauge`, `nOf`). | Added "which equals the flag degree deg(Fl) of the root origin O". Changed the condition to "algebraic over Z (that is, over Q)". |
| P9.S8.R05.L2 | `T.uniform_norm_all_tower_bound` | WRONG | Lean assumes a uniform norm scale x with ‖τ(ξ0)‖ = x for every good σ, every component and every τ, and forms `homN` with that x. The paper dropped this hypothesis, which leaves ξ_R in the norm undefined. Otherwise matches: d_Fr·R = Fl.deg·R, and the bound −v_q(p)·1_{p∈S}·e_2·‖u‖_1. | Added the uniform-scale hypothesis. |
| P9.S8.R05.L3 | `T.generic_frame_component_bound` | WRONG | Lean assumes `Top.WeightHyp T.j (reW u) g`, which is the P9.S5.R01.L1 condition. The paper assumed W_gap(re(u),g) of R01, which differs when p_j ≤ q_j: WeightHyp then requires gaps between pairs of indices that both lie below p_j. Part (b) matches `clearN_le` and `modelSmall_encard_le`. | The hypothesis is now WeightHyp(j_T, re(u), g). |
| P9.S8.R03 | `T.uniform_norm_degree_bound` | WRONG | Lean assumes `CompOf o κ`, i.e. κ matches the generic points. The paper had an arbitrary "component bijection", and with it vol(κZ) in (a) is not what Lean proves. Otherwise (a)–(c) match. | κ is now required to be compatible with generic points. |
| P9.S8.R05.L4 | `T.full_intersection_weight_bound` | WRONG | Ill-defined as printed. "Weight-gap condition at cut index j_T of T" is not defined anywhere; Lean uses WeightHyp. The paper set δ_M = [F_c:Q]·d_Fr, but d_Fr is defined only through a reading at b = κZ. (b) matches `count_volume_power_comparison`. | WeightHyp made explicit. δ_M is now [F_c:Q]·deg(Fl) of O. |
| P9.S8.R05 | `T.uniform_all_norm_height_bound` | WRONG | It inherits the missing `CompOf` from R03, and its "weight-gap hypothesis at cut index" is undefined (Lean uses WeightHyp). Conclusion matches. | WeightHyp made explicit; CompOf now comes from the corrected R03. |
| P9.S8.R06 | `PositivityTheory.HtPt.Ah.deep_slim_use` | WRONG | `DeepStR` quantifies over chain cores with `LawsJ T`, and `deepStR_of_volume` uses `LawsJ` through `good_datum_parameters`. The paper dropped the hypothesis. C = C_T + 120 matches `top_meanAll`. | Added "whose chain core satisfies the core laws". Added a Ledger after the proof. |
| P9.S8.R06a.D1 | `ReciprocityTheory…Tor.Model` | NOT CHECKED | Part (a) matches the first root `Model`. `ArcIn` (b_e symmetric, positive, adjoint, 2M' \| b_e; the geom clause), `FamilyUnif`, `HolArc` and `AnArc` match, and so do `ArcWit` (the formal witness in (b)) and `SumsAt`. Part (c) is unresolved. In (c)(iv) the paper requires ex_0 to satisfy a torus-shift law, Riemann-bilinear orthogonality and period representatives λ_A, λ_M. `GlobalTheory.GtAn` (via `GtAn₀`/`GtDict`) has none of these: it has `onto`, `add`, `lin`, `ker`, `iota`, `chi_val` and `SecFn`. Whether these clauses are consequences or a real deviation, and how the theta-evaluation family relates to `SecFn`/`GenPts`, was not settled. | none |
| P9.S8.R06a.L1 | `ArcModel.nonempty_gtAn` | EXACT | (a) and (b) match. (c): `ConstRational.rational` needs `AnFin A`, which holds for every `GtAn` (`ArcThetaSpaces.sections_theta`). | none |
| P9.S8.R06a.L2 | `ArcPts.Special.specPts_nonempty` | NOT CHECKED | Only the first root's hypotheses were checked. The conclusions in `SpecPts`, `exists_cmp`, `nonempty_holArc` and `arc_theta` (thresholds T ≤ T'_1 ≤ T' ≤ T_K) were not unfolded. | none |
| P9.S8.R06a.L3 | `ThetaTorus.N_holds` | EXACT | `PT`, `Sec`, `l2`, `U`, `IsPi`, `IsReps`, `Par` (every admissibility constant), `Jbound`, `Cchi`, `ph`, `JStatement` and `IStatement` all match. | none |
| P9.S8.R06a.D2 | `Formalism.L2.Pj.FrPt` | WRONG | G_κ was called "O_E-skew-Hermitian". `FD.Data.Gm_herm` makes it Hermitian. A skew-Hermitian G cannot satisfy x*Gx = diag(±1), so the printed definition was inconsistent. Checked also: `IsOrtho`, `phiFD`, `la1`, `TRing`, `FromTest`, `IsThRule`/`ThValAt`, `IsBlockProd`. | Replaced with "a Hermitian matrix G_κ (conj(G_κ)^T = G_κ)". |
| P9.S8.R06a.L4 | `HermDiag.hm_eq_diagonal` | EXACT | H_m = diag(2‖σ_*τ(ξ0)‖) = diag(2x_R). (b) matches `isReps_level_translates`: Lean gives K inside the image; the image is a full set of coset representatives by counting, M^{fr} on each side. (c) matches `exists_kappa`, (d) `norm_sq_value`/`value_torus`. | none |
| P9.S8.R06a | `GlobalTheory.arcClause_closed` | EXACT | (a) is `ToroidalArchimedeanCondition`. (b) is `thetaRule_sum_lower`, with `RunOK` as the paper's hypothesis. Admissibility for T follows from `RunOK`, and J depends on R0 only through ph. | none |
| P9.S8.R06b.D1 | `…Germ.FGLaw` | EXACT | `FGLaw`, `OAct` and every field of `FB` (cocycle, interchange, sy, adjointness, `ad_mul`, `ad_add`, `ad_sy`) match. | none |
| P9.S8.R06b.D2 | `…Germ.FB.IsCanonGauge` | EXACT | `IsCanonGauge` (`expS` takes constant-free arguments), `hL`, `Dof`, `liftX`, `sgOf`, `sg1`, `dAct`, `Dx`, `nabla`, `ordNabla` (fold order), `betaH` and `Hset` match. | none |
| P9.S8.R06b.D3 | `TB.IsRQ` | EXACT | `IsRQ`, `IntAA`, `pairMin` and `OppositePairVanishing` match. | none |
| P9.S8.R06b.L1 | `PI.DivPowInteg` | EXACT | Matches. L^0 = 1 = R·1. | none |
| P9.S8.R06b.L2 | `PI.WickFormula` | EXACT | Matches, including the increasing order in `ordEval`. | none |
| P9.S8.R06b.L3 | `…Nab.invariantDerivations_commute_formal_connection` | EXACT | `DofCommSt`, `ConnectionCommutator` and `ConnectionKillsSeries` match. | none |
| P9.S8.R06b.L4 | `…Nab.rel_hL` | EXACT | (ii) is `rel_hL`, (i) is `dof_sig`. | none |
| P9.S8.R06b.L5 | `…Nab.exp_conj_connection_integral` | EXACT | Matches. | none |
| P9.S8.R06b.L6 | `TB.SCPf.ordNabla_wick` | EXACT | Renaming commutes with the second-order operator, because κ_W is supported on I⁺×I⁻. | none |
| P9.S8.R06b | `…Closed.symmetric_canonical_gauge` | EXACT | Matches `SCSt` exactly. | none |
| P9.S8.R06c.D1 | `PlaceInt.Good3` | EXACT | `Good3` (`FrTrunc` and ∃ `PELUnif` with `TorsionIso`), `nuLocC`/`FFV`, `hv`, `HH`, `FinHt`, `SplitKer`, `jacM` and `AllRat` match. Each field of `IntegralChartA3` (ch, I, FT, actT, ph1T, ph2T, syT, adT, uvecT, tgT, xT, eT, wPT) is one of the components the paper lists. `IsGenFibreChart` gives the K_V base-change equalities stated in (i)(b). The paper calls `IsChartG`, `IsFrameG` and `IsPrimG` simply "compatible". | none |
| P9.S8.R06c.L1 | `T.hostField_galois_degree_discr_conj_moves_primes` | EXACT | [E:Q] = 4·R.ord and R.n = ord, so this is 4n. condN = Q_S·q·d. | none |
| P9.S8.R08.L1 | `FlatDenom.Cover.chart_bound` | EXACT | (a) matches; the section variable ν is the dominating semi-abelian map. (b) is `key_valuation_nonneg`. (c) is `exists_flat_unit_section` and `exists_pow_mul_mem_cuspForms_of_weight_match`, and `Dom` includes "n even". | none |
| P9.S8.R08.L2 | `CovTop.GoodDom.weight_lattice_fg_on_domain` | EXACT | (a) is `covering_regular_at_domain` (with `LawsJ`), (b) is `covering_goodAt_shift`. | none |
| P9.S8.R08.L3 | `FlagTan.kodaira_spencer_iso_flag_tangent_psi_set` | NOT CHECKED | (a) and (d) checked: `kap` = κ_tan, `GapGe` threshold C(d_Fl+1,2)+1, `CuspIso`, `FnAlgClosed`. The roots for (b)(i)–(iii) and (c) were not read. | none |
| P9.S8.R08.L4 | `CovTop.SizedCover.exists_good_sized` | WRONG | Part (a): Lean assumes `T.Q.Pins`, the parameter pins of the chain core; the paper dropped this. (b) matches `minimal_level_cover_is_good` and (c) matches `sum_deg_div_le_mu`. | Added the chain-core pinning-law hypothesis to (a). |
| P9.S8.R08 | `CovTop.DeepExistence` | EXACT | `DeepExistence`, `DeepGoodness`/`DeepGoodAt` and `SumAt` (∑ᶠ, with 0/0 = 0 stated) match, as properties closed on `FamHyp`. | none |
| P9.S8.R09 | `T.hodgeMetric_lieGram_isGood_mumford` | NOT CHECKED | (a) and the limsup in (d) (`Proport`, v0 > 0) checked. Not traced: the Chern-root formula in (b), (c), and the explicit v0(Z) = covol·d_Fl!/vdm(u_std) with its independence of Z. | none |
| P9.S8.R11.L1 | `T.exists_centre_cusp_generic_value_ne_zero` | EXACT | Gap bound (d_Fl+3)²+2(p+q), `LawsJ`, and (b) via `birOn_wtOf_of_consecutive_gap_bound`. | none |
| P9.S8.R11.L2 | `DetLine.detLineTrivial_of_toroidal` | EXACT (stronger form, proved) | (a) is `HermitianCompactForm.DetLineTrivial`. In (b), Lean's `ValMult` asserts only ∃ a ≥ 1. The paper states a = 8, which `valMult_of_section` constructs as `refine ⟨8, θ^3, …⟩`. | none |
| P9.S8.R11 | `CovTop.DegAt` | EXACT | Matches `DegAt`, which is closed via `covering_degree_eq_alt` (DeepGoodness, Size and FlatDegree conditions). | none |

## Details of DEVIATION and WRONG

**P9.S8.R01, Hodge–Tate family.** `htValSet` sets `w = fun f => val_vw la p v (evR f y)`. `val_vw x = if x = 0 then ⊤ else vLa la p * (log v(x) / log v(p))`, and `vLa la p` = v_q(p) (`vLa = -WithZero.log ∘ la.valuation`). With v(p) = \|p\|_p = 1/p this is v_q(p)·(−log\|x\|_p / log p). The printed −log\|f(y)\|_p/(e log p) divides by e instead of multiplying by v_q(p), so it does not restrict to v_q on F_Y. R02 (`HTCmp`) carries the factor v_q(p), which agrees with Lean.

**P9.S8.R01 (d) and P9.S8.R06, core laws.** `Plug.DeepStR := ∃ C, 0 ≤ C ∧ ∀ (D : D7) (T : CoreJ D), LawsJ T → D.R.m ^ 2 ≤ D.R.k → ∀ j, 1 ≤ j → j < D.R.m → ∀ Y e o, Y.Good e o → Y.d.l₂.M'.primeFactors.card ≤ 15 → MeanAll …`. `deepStR_of_volume` uses `hT : LawsJ T` in `good_datum_parameters hG D T hT …`, which supplies `CompLaws`, good reduction of l₂ at every prime, q = m−j, p+q = r, \|CMType\| = f, `hostRd` and `hostLval`. `LawsJ` (extending `LawsM`) is the core-laws package: pins, half, evalWD, unf, unTest, chiTriv, dictU, spaceW, levelK, xiAbs, muUnit, muCont, finVol, cUnit, muVal, muConj, intAll, modelW, orthogonal frames, kfHalf, adPin.

**P9.S8.R05.L1.** `Rec.Reading.deg : Module.finrank (Om Z) RM.Ω = Or.Fl.deg`. In `uniform_all_root_origin_bound` the hypothesis is `(∀ x, IsAlgebraic ℤ (ev₁ x))`, with no integrality.

**P9.S8.R05.L2.** `uniform_norm_all_tower_bound : … → ∀ x : ℝ, (∀ σ, GoodEmb c σ → ∀ k (τ : E →+* ℂ), ‖τ ((U σ).X k).ξ0‖ = x) → …`. The archimedean bound is stated through `homN (U σ) x …`.

**P9.S8.R05.L3, R05.L4, R05.** Each has `Top.WeightHyp T.j (reW u) g`, where `WeightHyp j u g := 0 < g ∧ RegDominant u ∧ (∀ τ, g ≤ gap j u τ) ∧ ∀ τ a b, InSmall j a → a ≠ b → g ≤ |u τ a - u τ b|` and `InSmall j i := if j ≤ N - j then i < j else j ≤ i`. W_gap of R01 (`CovHt.WtGap`) requires the gap only when a ≥ p. The two agree when q < p (as in R06, where 3q+1 ≤ p+q), but differ when p ≤ q. R05.L4: `full_intersection_weight_bound` bounds `countVol … (T.M B b).δ 8 …`, where δ = [F:Q]·Fl.deg (P9.S6.R01), for any component b.

**P9.S8.R03 and R05.** Both roots take `CompOf o.toTowerOrigin κ`, where `CompOf o κ := ∀ Z, genPt (o.Fx (κ Z)).ξf = Y.j (genPt Z)`.

**P9.S8.R06a.D2.** `FD.Data.Gm_herm : ∀ a b, cc (Gm a b) = Gm b a`. `IsOrtho x := ∀ τ, gram τ X.Gm (mat x τ) = diagonal (sgn p0 ·)`.

**P9.S8.R08.L4 (a).** `exists_good_sized : RayClassFieldSt → ∀ D (T : Core D), T.Q.Pins → ∀ j, InR D j → 5 ≤ D.host.splitBound → Nat.Coprime 15 (g0*g1) → ∀ e, ∃ Y : Deep T j, Y.Good e (fieldSz T.Q.c.F + 20*(log(g0 g1 15^e) + log d + 1))`.

## Proof repair

- P9.S8.R06: Step 2(i) attributes to the goodness of Y alone what the formalization derives from goodness together with the core laws (`good_datum_parameters`). The Ledger remark `res:P9.S8.R06.Ledger` records this.

## Not checked

- P9.S8.R06a.D1: part (c)(iv) and the theta-evaluation family against `GtAn`/`GtDict`/`SecFn`/`GenPts`.
- P9.S8.R06a.L2: the conclusion structures (`SpecPts`, `exists_cmp`, `holArc`).
- P9.S8.R08.L3: parts (b) and (c).
- P9.S8.R09: parts (b) and (c), and the explicit formula and Z-independence of v0 in (d).
