# Referee Report: `P9_S8_a` (Part IX, Section 8: Deep covers, units `P9.S8.R01` to `P9.S8.R06`)

Pre-repair build check:
`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P9_S8_a.tex" --name P9_S8_a_ref`
-> `OK P9_S8_a_ref pages=19` (`undefined control sequences: 0`, `multiply defined labels: 0`, `overfull boxes > 10pt: 0`, `63` expected cross-section undefined `\cref` references; all `77` `\Lean` declarations and `67` `\LeanRef` pointers (`139` distinct names) resolve in the declaration index).

Overall pre-repair tallies: **0 blockers, 2 majors (`P9.S8.R01`, `P9.S8.R03`), 2 wrong statements (`P9.S8.R01`, `P9.S8.R03`), 7 minor/deviating units (`P9.S8.R02`, `P9.S8.R05.L1`--`L4`, `P9.S8.R05`, `P9.S8.R06`), 0 unresolved external references**.

---

## STATEMENT AUDIT

| Result ID | First Lean root | Verdict | What differed from Lean |
|---|---|---|---|
| `P9.S8.R01` | `GlobalTheory.CovTop.Deep` | **WRONG** | (1) Prints `[E:\Q] = 2f = 2n`; in Lean (`DeepStROfVolume.lean:50`, `DataHost`), $f = \abs{\Psi} = 2n = [\Ep:\Q]$, so $[E:\Q] = 2f = 4n$. (2) Prints `$g_0, g_1$ dividing the conductor of $E$`; in `DataHost.lean:71-98` and `CuspidalL2Subspace.lean:97`, $g_0, g_1 \in \mathrm{levelPrimes}$ are coprime to $Q_S$ and factor the level ideal $\mathfrak{M}_l$, not the conductor of $E$. (3) Prints `F_Y \supseteq F'` and `$X_2$ ... defined over F_Y`; `DeltaDat` (`ThShort.lean:122-126`) has `hF : c₂.F = c'.F`, so $F_Y = F'$ inside $\C$ and $X_2$ is a moduli scheme over $K_{A_{l_2}}$ paired with coefficient field $c_2$ of field $F_Y = F'$ (and `Y.d` also specifies the nowhere-vanishing level-$(0,0)$ rule `c_\delta`). (4) Describes $K_f$ in `Deep` as an open compact subgroup, whereas `Deep.Kf` (`NormNegCmConstantEqAtAllEmbeddings.lean:173`) is an arbitrary subgroup and `IsLevelK` holds only in `Deep.Good`. (5) Claims `l_2` good reduction at all primes $p$ is part of `Good`, whereas `Y.d.IsLev` (`ThShort.lean:181-189`) comprises $l \mid l_2$, $M_{l_2} = M_l e_\Delta$, $\gcd(e_\Delta, M_l)=1$, $\mathfrak{M}_{l_2} = \mathfrak{M}_l I_\Delta$, $I_\Delta + \bar{I}_\Delta = \cO_E$, `EtaOK`, `FrOver`, and nowhere-vanishing $c_\delta \in \mathrm{sec}(0,0)$ (primewise good reduction of $l_2$ is derived from $l$ and `IsLev` in `GoodDatumParameters.lean:101`). (6) Prints `the algebraic closure of F_Y in \mathrm{Rul}(X_2, F_Y) is F_Y`; `FnAlgClosed` (`CompHt.lean:98-100`) states that $F_Y$ is algebraically closed in the function field $\mathrm{Om}(Z)$ of every component $Z \in \mathrm{Comp}(X_2, F_Y)$ (`\mathrm{Rul}(X_2, F_Y)` contains component idempotents $e_Z \notin F_Y$ whenever $\#\mathrm{Comp} \ge 2$). (7) Prints $e := \floor{3L/\log 3}$ and claims `GoodL` adds unit Gram entries and $W_j$ modelling $(X_{\sigma,\kappa})$; Lean `Deep.GoodL` (`NormNegCmConstantEqAtAllEmbeddings.lean:154,219`) uses $\floor{3L/\log 3}_+$ ($0$ for $L<0$) and BOTH `unit` (`L203`) and `modelW` (`L205`) are already in `Deep.Good` (repeated in `GoodCov`, `CovolXOfCovol.lean:106`). (8) `wtOf` (`IsProbabilityMeasureMuPart.lean:180-186`) omits `$0$ otherwise` and reuses $\tau$ ambiguously; `ex(G)` on general $G=(a,c)$ and the range $0 \le i < \mathrm{mult}(\rho)$ in $\norm{f}_{\mathrm{hom},\sigma,G}$ are omitted. (9) `rhoB` (`AevalEqZeroOfMemConeIdeal.lean:344`) omits totality $\rho_B(u) = 1$ at $\mathrm{vdm}(u) = 0$. (10) $S_B$ is defined only with $M'_{l_2}$, whereas `cost_2(l, B)` uses `htPrimes l B` with $M'_l$ (`IsLatBasisHtLatIffSpanEq.lean:515`). (11) `cntVol` prints `\log \# m(ak)` (nonsensical `#` on $m(ak) \in \N \cup \{\infty\}$) and omits $\log_+ 0 := 0$ (`logCard`, `AevalEqZeroOfMemConeIdeal.lean:374`). (12) `volSlope` assumes $\delta > 0$, yet `compVolSlope` applies it to any $u$ without $\deg^{\mathrm{top}}_Z(u) > 0$; Lean `volSlope` uses $\delta_+ := \max(\delta, 0)$ with $x/0 = +\infty$ ($x>0$) and $0/0 = 0$. |
| `P9.S8.R02` | `GlobalTheory.CovHt.cover_height_comparison` | **DEVIATION** | (1) `E/\Q` Galois is assumed globally, whereas (c) (`costTwo_bound` in `CostTwoLogBound.lean:56`) does not need it. (2) Part (b) asks for `\cref{res:A.9.11}` "in the form with factor $p^{1/(p-1)+\mathbf{1}_{p=2}}$", although `\cref{res:A.9.11}(a)` as stated in `P15_S9.tex:127` already includes $v(\kappa)\le v(4) = v(2)^2$ at $p=2$, which directly matches $e_{2,E}(p)$. |
| `P9.S8.R03` | `GlobalTheory.T.uniform_norm_degree_bound` | **WRONG** | (1) Undefined notions: `towerWt(a)` and `\vol_L(Z, a, d_{\mathrm{Fl}})` in (c) (and missing type $a \colon (E \hookrightarrow \C) \times \N \to \Z$), plus `\mathcal{M}_{\mathrm{small}}`, `O_{B,\kappa Z}`, `M_{B,\kappa Z}`, `\deg_M`, `\mathrm{combLine}` in proof. (2) Cites `\cref{res:A.9.2}` instead of nef Riemann--Roch `NefRR` (`\cref{res:A.9.6}(a)`). (3) Wrongly includes geometric connectedness (`FnAlgClosed`, absent from `topGrowth` in `UniformNormDegreeBound.lean:133`). (4) Omits $p, q \ge 1$, integral model $Y/\cO_{F_c}$, component matching `CompOf`, and remaining `CompLaws` clauses (`#Comp = #U.\mathrm{Comp}`, `nonempty`, `evalWD`, `intAll`, component indicators $e_Z$), restricts uniform scale $\abs{\tau(\xi_0)} = x$ to $\xi_R$, and attributes `Proportional`/`T1(I)` to $I$ instead of $T$. (5) States real $\limsup$ in (a) without first establishing `[0,\infty]`-finiteness (`growthOn`). |
| `P9.S8.R05.L1` | `GlobalTheory.T.tower_origin_component_bound` | **DEVIATION** | (1) Over-bundles hypotheses of (ii) (`E/\Q` Galois, `Top.Given`, `Ref.UnifAll`, `GoodOrigin`) onto (i) (`tower_origin_component_bound`, needs only `TowerOrigin`) and (iii) (`comp_laws_tower_bound`, needs only `Top.Given`, `GoodOrigin`, `GeoRead`). (2) Part (i) omits stating that $\mathrm{Rd}$ is *geometric* (`GeoRead`: generic point of $Z$ pulls back via $\varphi$ and is Borel-linked to the origin reference frame by $(t_i)$). (3) Uses undefined symbols `O_{B,\kappa Z}`, `M_{B,\kappa Z}`, `\deg_M(u)`, `e_O(r')`, `X_{\mathrm{coord}}(y_M)`, `\mathrm{supMet}`, `S_{\mathrm{tw}}(B)`, and opaque `"0-th root-model coefficient of \mathrm{towerWt}(a)"` instead of explicitly unfolding $n'(\mathrm{none}) = 0$, $n'(\mathrm{some}\,r') = -\mathrm{towerWt}(a)_{r'}$ via $\mathrm{coef}_M(\cdot, 0)$. |
| `P9.S8.R05.L2` | `GlobalTheory.T.uniform_norm_all_tower_bound` | **DEVIATION** | Minor: inherits undefined `\mathcal{M}_{\mathrm{small}}`, `M_{B,\kappa Z}`, `O_{B,\kappa Z}` and implicitly relies on the `Top.Given`, `E/\Q` Galois, `Ref.UnifAll`, `GoodOrigin` hypotheses of `R05.L1(ii),(iii)`. |
| `P9.S8.R05.L3` | `GlobalTheory.T.generic_frame_component_bound` | **DEVIATION** | (1) Part (a) omits the required intersection system $I$ and `T.T1(I)` hypothesis (`GenericFrameComponentBound.lean:279`) and writes `"step p of T"` (`p` clashes with primes in (b); should be cut index $j_T = p_j$ / $W_{\mathrm{gap}}(\mathrm{re}(u), g)$). (2) Clarify (a) needs only `Top.Given`, `GoodOrigin`, $I$, `T.T1(I)` (no Galois or `Ref.UnifAll`), whereas (b) adds `E/\Q` Galois, `Ref.UnifAll`, uniform norm scale, and \cref{res:P9.S8.R02}(b). |
| `P9.S8.R05.L4` | `GlobalTheory.T.full_intersection_weight_bound` | **DEVIATION** | Minor: writes `"step p of T"` (`p` prime clash), omits explicit `T.T1(I)` name alongside \cref{res:P9.S7.R01}, and reuses C.1 reserved letters $n, d$ in (b). |
| `P9.S8.R05` | `GlobalTheory.T.uniform_all_norm_height_bound` | **DEVIATION** | Minor: inherits `R03` hypothesis discrepancies (`A.9.2` vs `A.9.6(a)`, spurious `FnAlgClosed`, missing $p,q\ge 1$, `CompOf`, `Top.Given`), writes `"step of T"`, and uses `cost_2(l, B)` while `R01` defined $S_B$ only for $M'_{l_2}$. |
| `P9.S8.R06` | `PositivityTheory.HtPt.Ah.deep_slim_use` | **DEVIATION** | Minor: line 393 Appendix~A list omits `\cref{res:A.9.3,res:A.9.5,res:A.9.9,res:A.9.10,res:A.9.13,res:A.9.14}` used inside `deep_slim_use` / `good_tower_volume_theorem_bis` / `HSUse` / `\S\S1--7`. |

---

## Global Structural, Rule W1--W12, and C.1/C.2 Audit

1. **[MAJOR — Rule W3 Forward Dependencies & Ordering]**:
   - The file currently orders results as `R01 -> R02 -> R03 -> R05.L1 -> R05.L2 -> R05.L3 -> R05.L4 -> R05 -> R06`.
   - `R03` Step~1 (L176) and Step~2 (L198) explicitly invoke `\cref{res:P9.S8.R05.L3}(a)` (`"proved below"`) and `\cref{res:P9.S8.R05.L1}(i)` (`"below"`), and Step~2 (L202) `\LeanRef`-delegates `comp_laws_tower_bound`, `uniform_norm_tower_bound`, and `weight_zero_section_membership` which are proved *later* in `R05.L1(iii)` and `R05.L2`.
   - Lean proof-reading (`TowerOriginComponentBound.lean`, `UniformAllRootOriginBound.lean`, `CompLawsTowerBound.lean`, `UniformNormTowerBound.lean`, `UniformAllTowerBound.lean`, `WeightZeroSectionMembership.lean`, `GenericFrameComponentBound.lean`) confirms `R05.L1`, `R05.L2`, and `R05.L3` do **not** depend on `R03`. Grepping all `paper/tex/sections/*.tex` confirms no external file cites `P9.S8.R05.L1..L4`.
   - **Exact fix**: Move `R05.L1`, `R05.L2`, `R05.L3` before `R03` (`R01 -> R02 -> R05.L1 -> R05.L2 -> R05.L3 -> R03 -> R05.L4 -> R05 -> R06`). All 5 blueprint units (`R01, R02, R03, R05, R06`) remain in file order while every forward `\cref` and `"below"` vanishes, and `R03` Step~2 cites `\cref{res:P9.S8.R05.L1}(iii)` and `\cref{res:P9.S8.R05.L2}` directly instead of `\LeanRef`-delegating them.

2. **[MAJOR — Rule W6 Undefined Notions & LEVEL OF DETAIL Non-Routine `\LeanRef`s]**:
   - `\mathrm{combLine}`, `\mathcal{M}_{\mathrm{small}}`, `\mathrm{towerWt}`, `\vol_L`, `O_{B,b}`, `M_{B,b}`, `\deg_M`, `\mathrm{supMet}`, `X_{\mathrm{coord}}`, `e_O`, `h_{\mathrm{sing}}`, `n(u)`, and `S_{\mathrm{tw}}(B)` are introduced without prior definition in `P9_S1..S8_a`.
   - In `R03`, `\LeanRef{...uniform_norm_section_count}` (`UniformNormSectionCount.lean:23-71`) is described as `"clearing denominators along valuations of the chart rings"`, which is **false**: `cusp_mem_chartLatNm` proves boundedness along holomorphic discs $O((1+\abs{\log\norm{z}})^M)$ via `comp_laws_model_root_bound`, `root_origin_exists_form`, `holomorphic_disc_orbit_bound`, `root_origin_weight_section`, and `holomorphic_disc_component_growth`! Similarly `\LeanRef{...full_intersection_height_bound}` (`FullIntersectionHeightBound.lean:378-434`) hides the real `many_sections` argument combining `strict_weight_growth_bound`, `weight_threshold_limit_coefficients`, `section_count_tendsto_geomDeg`, `bounded_section_smooth_metric`, `small_shift`, and `vs_mult`.

3. **[MINOR — Rule C.1 Letter Clashes & Rule W10 British Spelling / Variable Naming]**:
   - C.1 reserved letters reused locally: `d, a, m` in `R01(c)` (`cntVol(D, d, a, m)`); `n` in `R03` Step~2 (L198); `x` (`s/\gamma_u`) and `W` (`macros.tex` window set) in `R05.L2` (L294, L299); `p` (`"step p of T"` alongside prime `p`) in `R05.L3` (L306) and `R05.L4` (L333); `n, d` in `R05.L4(b)` (L340); `r_n` in `R05.L4` (L349); `j` (`k_0 = 8j`) in `R05.L3` (L320) and `R05.L4` (L351).
   - Lean-like multi-letter identifiers in prose: `tl(k)` (`L241, L243`), `yy` (`L243`), `cc` (`L252`), math-italic `ev, ev_1, ev'_j` (`L220-299`).
   - Rule W10: L7 writes `"formalization"` instead of `"formalisation"`. No em dashes (`---`) occur.

---

## Per-Unit Referee Verdicts, Evidence, Computations, and Exact Fixes

### 1. `P9.S8.R01` — Deep covers, cusp-form lattices, and component volumes
- **Verdict**: **major** (Statement: **WRONG**).
- **Lean Evidence**:
  - **PROOF-READ**: `GlobalTheory.CovTop.Deep`, `Deep.Good`, `Deep.GoodL` (`NormNegCmConstantEqAtAllEmbeddings.lean:154-231`), `Deep.GoodCov` (`CovolXOfCovol.lean:106-110`), `Host` (`DataHost.lean:61-108`), `DeltaDat`, `DeltaDat.IsLev`, `FrOver` (`ThShort.lean:115-190`), `Core`, `IsLevelK` (`CuspidalL2Subspace.lean:17-35, 93-105`), `wtOf`, `exOf`, `cuspW`, `cuspOn`, `suppOn`, `homN`, `framesOn`, `muOn`, `normW`, `normOn`, `slopeW_sq` (`IsProbabilityMeasureMuPart.lean:171-830`), `vZero`, `topDeg`, `rhoB`, `smallOn`, `compVol`, `compVolSlope` (`IsHomogeneousCompIdeal.lean:107-295`), `vdm`, `rhoOf`, `logCard`, `countVol`, `volSlope` (`AevalEqZeroOfMemConeIdeal.lean:306-404`), `htPrimes`, `mixVals` (`IsLatBasisHtLatIffSpanEq.lean:513-549`), `htEx`, `WtGap`, `bndB`, `errX`, `MeanGe`, `MeanAll`, `ell` (`SemiposAtOfPositive.lean:72-106`), `exTwo`, `costTwo`, `DeepStR` (`ModelSmall.lean:50-67`).
  - **STATEMENT-READ**: `FnAlgClosed` (`CompHt.lean:98-100`).
- **Computation / Consistency Checks**:
  - `[E:\Q] = 2f = 4n` matches `DeepStROfVolume.lean:50` (`f = 2n` = `[E^+:\Q]`).
  - `expL L = \floor{3L/\log 3}_+` evaluates to $0$ when $L < 0$.
  - For $u$ not strictly decreasing or $v_0(Z)=0$, $\deg^{\mathrm{top}}_Z(u)$ can be $\le 0$, so `volSlope` must use $\delta_+ = \max(\delta, 0)$.
  - `countVol` uses `logCard` (`\log_+ 0 := 0`), and `m(8k)` is already a cardinality, not a set.
- **Exact Fixes**:
  1. Fix $[E:\Q]=2f=4n$; fix $g_0, g_1$ as distinct auxiliary primes in `levelPrimes` coprime to $Q_S$ factoring the base level ideal $\mathfrak{M}_l$.
  2. Replace $F_Y \supseteq F'$ and `"defined over F_Y"` with $F_Y = F'$ inside $\C$ and $(X_2, c_2)$ paired at level $l_2$ together with nowhere-vanishing $c_\delta \in \mathrm{sec}(X_2, c_2, 0, 0)$.
  3. Clarify $K_f \le G_{\A}(W_j)$ is arbitrary in `Deep` and satisfies `IsLevelK` modulo $g_0 g_1 e_\Delta$ in `Deep.Good`; unfold `Y.d.IsLev` accurately without claiming primewise good reduction of $l_2$ as a field of `Good`; move `unit` and `modelW` inside `Deep.Good`; fix `GoodL` to `e := \floor{3L/\log 3}_+`; fix `FnAlgClosed` to target each component function field $\mathrm{Om}(Z)$ ($Z \in \mathrm{Comp}(X_2, F_Y)$); clarify $F_0 := F_{c_0}$.
  4. Complete `wtOf` (`0` otherwise), disambiguate $\rho \colon E \hookrightarrow \C$, define $\mathrm{ex}(G)$ for general $G = (a, c)$, clarify `suppOn Z`, `framesOn`, `normOn` vs `normW`, `\rho_B(u) = 1` at $\mathrm{vdm}(u) = 0$, $S_B(l)$ with $M'_l$, `\log_+ m(a_0 k)` ($\log_+ 0 = 0$), and $\delta_+$-total `volSlope`.
  5. Avoid C.1 clashes `d, a, m` in `cntVol` (`d_F, a_0, \mathsf{m}`).

### 2. `P9.S8.R02` — Hodge--Tate versus algebraic integrality
- **Verdict**: **minor** (Statement: **DEVIATION**).
- **Lean Evidence**:
  - **PROOF-READ**: `SumAbsExOfLe.lean:340-388` (`htCmp`, `val_le`), `ExistsBLieEqSmul.lean:480-566` (`htLow_all`), `CostTwoLogBound.lean:50-176` (`costTwo_bound`), `PrimeLogSum.lean:250-355` (`primeLogSum_nat`).
  - **STATEMENT-READ**: `cover_height_comparison`, `low_height_of_given`, `cost_two_log_bound`, `hodge_tate_of_fargues_exact`, `farguesHodgeTate_of_farguesExact`, `hodgeTateCokerSharp`, `exists_isHTFrameCp`, `exists_embedding_padicComplexInt`.
- **Recomputed Bounds**:
  - Part (c): Splitting $\frac{1}{p-1} = \frac{1}{p} + \frac{1}{p(p-1)}$ reproduces `primeLogSum_nat` $\le \log \floor{B} + 2.2$. For $p \in S_{>B}$, $p \ge \floor{B} + 1 > B \ge 128$: in `CostTwoLogBound.lean:106-128`, $\frac{\log p}{p-1} \le \frac{\log(\floor{B}+1)}{\floor{B}}$, and summing at most $\floor{B}$ terms gives $\log(\floor{B}+1) \le \log \floor{B} + 1 \le \log B + 1$. Combined with $40\log\rd_E$ (`sum_padicVal_log`) and $\log 2$ ($p=2$), $\mathrm{cost}_2(l, B) \le 2\log B + 3.2 + \log 2 + 40\log\rd_E \le 60(\log B + \log\rd_E)$ since $\log B \ge \log 128 = 7\log 2 > 4.85$.
  - Parts (a)--(b): `\cref{res:A.9.11}(a)` already supplies $v(\kappa)^{p-1} \le v(p)$ and $v(\kappa) \le v(4)$ at $p=2$, matching $e_{2,E}(p) = \frac{1}{p-1} + \frac{40 v_p(d_E)}{[E:\Q]} + \mathbf{1}_{p=2}$ directly; only `ExistsBLieEqSmul` internally proved `hodgeTateCokerSharp` first because the earlier `FarguesExact` axiom used $v(2)$ at $p=2$.
- **Exact Fixes**:
  1. Note that part (c) does not require $E/\Q$ Galois.
  2. In (b) and L123, note that `\cref{res:A.9.11}(a)` directly supplies the bound with exponent $\frac{1}{p-1} + \mathbf{1}_{p=2}$, clarify $v$ is multiplicative ($v(p)<1$), and trim L123 cleanly without losing `\LeanRef` checks.
  3. Match the `(S_{>B})` bound $\le \log(\floor{B}+1) \le \log B + 1$ of `CostTwoLogBound.lean`.

### 3. `P9.S8.R03` — Degrees on tower and cover agree
- **Verdict**: **major** (Statement: **WRONG**; Proof: **W3 forward dependencies + misdescribed `\LeanRef`**).
- **Lean Evidence**:
  - **PROOF-READ**: `UniformNormDegreeBound.lean:20-166` (`topGrowth`, `volL_eq_of_growth`, `flagDeg_reW_mul`), `UniformNormHeightEstimate.lean:1-378` (`count_le`, `growth_le_of_shift`, `growth_le_vol_deg`), `UniformNormHeightCount.lean:28-241` (`card_le_of_intIndep`, `le_growth_of_frequently`, `card_le_rank`, `vol_mul_flagDeg_le_growthOn`), `UniformNormSectionCount.lean:23-71` (`cusp_mem_chartLatNm`), `FullIntersectionHeightBound.lean:350-434` (`many_sections`), `ArithmeticDegreePositiveHerm.lean:17-29` (`nefCount`), `SectionsGenericIndicators.lean:113-170`, `AllWeightSectionsCompat.lean:188-288`.
  - **STATEMENT-READ**: `uniform_norm_degree_bound`, `growthOn_le_vol_mul_flagDeg`, `uniform_norm_height_count`, `tower_weight_of_zero`, `integer_weights_vocab`, `section_count_tendsto_geomDeg`, `full_intersection_height_bound`, `uniform_norm_section_count`, `lattice_sections_cusp_laws`, `Pub.NefRR`.
- **Exact Fixes**:
  1. Reorder `R05.L1`, `R05.L2`, `R05.L3` *before* `R03`.
  2. Define `\mathrm{towerWt}(a)`, `\vol_L(Z, a, d_{\mathrm{Fl}})`, `\mathrm{combLine}`, `O_{B,b}`, `M_{B,b}`, `\deg_M(u)`, `\mathcal{M}_{\mathrm{small}}`, `\mathrm{supMet}`, `X_{\mathrm{coord}}` cleanly before use.
  3. Repair hypotheses of `R03`: assume `\cref{res:A.9.6}(a)` (`NefRR`, not `A.9.2`), `Top.Given`, $p, q \ge 1$, integral model $Y/\cO_{F_c}$, full `CompLaws` and `CompOf`, arbitrary uniform scale $\abs{\tau(\xi_0)} = x$, remove spurious `FnAlgClosed`, attach `Proportional` and `T1(I)` to $T$, clarify `[0,\infty]`-finiteness in (a) and $\dim_{F_c}$.
  4. Replace false `\LeanRef{...uniform_norm_section_count}` description (`"clearing denominators along valuations of the chart rings"`) with the actual holomorphic-disc orbit growth argument ($O((1+\abs{\log\norm{z}})^M)$); sketch `many_sections` (`full_intersection_height_bound`) honestly via `strict_weight_growth_bound`, nef Riemann--Roch (`\cref{res:A.9.6}(a)`), and continuous Hermitian sup-bounds (`\cref{res:P9.S2.R04}`); cite `\cref{res:P9.S8.R05.L1}(iii)` and `\cref{res:P9.S8.R05.L2}` directly in Step~2; rename C.1 clash $n \mapsto N_\tau$ and clarify Step~3(c) `u_{\tau, i} := \mathrm{towerWt}(a)_{\tau, i}`.

### 4. `P9.S8.R05.L1` — Reading frames and uniform $p$-adic root-origin bounds
- **Verdict**: **minor** (Statement: **DEVIATION**).
- **Lean Evidence**:
  - **PROOF-READ**: `UniformAllRootOriginBound.lean:23-146`, `TowerOriginComponentBound.lean:33-143` (`exists_geoRead`), `LabelSigBijective.lean:163-380`, `CompLawsTowerBound.lean:27-353` (`trace_mem`, `unit_calc`, `chart_reg`, `exists_section_of_trace`), `RootOriginFrameDegreeBound.lean:31-182` (`compare`, `diag_bound`), `RootOriginFrameHeight.lean:15-105`.
  - **STATEMENT-READ**: `tower_origin_component_bound`, `good_origin_model_component_bound`, `root_origin_frame_degree_bound`, `root_origin_frame_height`, `root_origin_frame_section_bound`, `tower_components_compatible_laws`, `integralFramedPoint_baseChange_stable`, `exists_secZ_of_regular`, `idem_mul_mem`.
- **Exact Fixes**:
  1. Separate baseline hypotheses (`TowerOrigin`) needed for (i) from `Top.Given + GoodOrigin` for (iii) and `+ E/\Q Galois + Ref.UnifAll` for (ii); state `GeoRead` explicitly in (i).
  2. Define `O_{B,\kappa Z}`, `M_{B,\kappa Z}`, `\deg_M(u)`, `e_O(r')`, `X_{\mathrm{coord}}(y_M)`, `\mathrm{supMet}`, `S_{\mathrm{tw}}(B)`, `\Gamma^\nu_1`, and explicit values $n'(\mathrm{none}) = 0$, $n'(\mathrm{some}\,r') = -\mathrm{towerWt}(a)_{r'}$ (`\mathrm{coef}_M(\mathrm{towerWt}(a), 0)`).
  3. Replace Lean-like identifiers `tl(k)` -> $\eta_k$, `yy` -> $y'_2$, `cc` -> $\mathbf{c}_V$, `ev, ev_1, ev_0` -> `\mathrm{ev}, \mathrm{ev}_1, \mathrm{ev}_0`, clarify `ramOverZ(\mathfrak{q}) = v_{\mathfrak{q}}(p)`.

### 5. `P9.S8.R05.L2` — Descent of small tower sections to cusp forms on the cover
- **Verdict**: **minor** (Statement: **DEVIATION**).
- **Lean Evidence**:
  - **PROOF-READ**: `UniformAllTowerBound.lean:28-203` (`descent_small`, `vs_fin`), `UniformNormTowerBound.lean:250-443` (`exists_frame_of_hom`, `bound_at_frame`, `vs_arch`), `WeightZeroSectionMembership.lean:23-101` (`bdd_mem_cuspOn`), `ExistsGenericComponentPointsOffMeagre.lean:377-409`.
  - **STATEMENT-READ**: `uniform_norm_all_tower_bound`, `component_norm_constant_models`, `trace_integral_subring_extension`, `weight_section_component_value`, `chart_lattice_specialization_value`, `integral_frame_component_value`, `complete_dvr_padic_embedding`.
- **Exact Fixes**:
  1. Explicitly assume the `R05.L1` hypotheses (`Top.Given`, `E/\Q` Galois, `Ref.UnifAll`, `GoodOrigin`), and define `\mathcal{M}_{\mathrm{small}}(O, u, R)`, $n(u)_{r'} := -u_{r'}$, and $h_{\mathrm{sing},r'}$.
  2. Fix Step~(i) algebra (`L281-289`): write $\abs{\psi(\gamma_u)}\,\abs{\varphi_\C(\mathrm{ev}_Z(f))}$ (with $\varphi_\C \colon \kappa(Z) \hookrightarrow \C$ evaluation at $y_0$), set $N := \norm{f}_{\mathrm{hom},\sigma,\mathrm{wt}(u,0)}(\kappa_a, y_0)$ and $A := \abs{\varphi_\C(\mathrm{ev}_Z(f))}$, deduce $N A \le d_{\mathrm{Fr}} R A$, and treat $A > 0$ vs $A = 0$ ($N \prod h_{\mathrm{sing}}^{n(u)} = 0 \implies N = 0$).
  3. Replace C.1/C.2 clashes `x` -> `\tilde{s}` and `W` -> `w_0`, and use upright `\mathrm{ev}, \mathrm{ev}'_j`.

### 6. `P9.S8.R05.L3` — Generic-frame basis and clearing mixed denominators
- **Verdict**: **minor** (Statement: **DEVIATION**).
- **Lean Evidence**:
  - **PROOF-READ**: `GenericFrameComponentBound.lean:29-351` (`exists_section_of_nef`, `exists_form_basis`, `exists_small_basis`), `UniformAllNormHeightBound.lean:30-293` (`encard_le_pow_of_rel`, `clearN_le`, `clear_integral`, `modelSmall_encard_le`), `StrictWeightGrowthBound.lean:241-294` (`vs_mult`), `WeightThresholdLimitCoefficients.lean:12-50` (`tower_seq`).
  - **STATEMENT-READ**: `generic_frame_component_bound`, `model_small_sections_mul`, `strict_weight_growth_bound`, `weight_threshold_limit_coefficients`.
- **Exact Fixes**:
  1. Add missing hypothesis: full intersection system $I$ with `T.T1(I)` in (a), and separate `E/\Q` Galois + `Ref.UnifAll` + uniform norm scale + `\cref{res:P9.S8.R02}(b)` for (b).
  2. Replace `"step p of T"` with `"cut index $j_T = p_j$ of $T$"` (note $W_{\mathrm{gap}}(\mathrm{re}(u), g)$); define $\mathrm{combLine}(M, s_n, m_n)$.
  3. In Step~(a) proof, clarify `strict_weight_growth_bound` also gives the multiplier $\theta_n^\tau$ mapping small sections of $L_n(q_n(t - C s_n))$ into $\mathcal{M}_{\mathrm{small}}$, note $e \in \mathrm{chartLat}(y_M, k\,\deg(L_n) - \mathbf{1}, 1)$, and avoid C.1 letter `j` in $k_0 = \tau q_n$, $\tau = \nu_0 k$.

### 7. `P9.S8.R05.L4` — Tower small-section lower bound and volume power comparison
- **Verdict**: **minor** (Statement: **DEVIATION**).
- **Lean Evidence**:
  - **PROOF-READ**: `FullIntersectionWeightBound.lean:22-205` (`arithmeticVolume_div_le_countingVolume`, `card_le_encard_of_mul`, `le_countVol_of_nef`, `slope_alg`, `volume_ge_slope`), `CountVolumePowerComparison.lean` (verified via `\LeanRef` sig and proof-read earlier).
  - **STATEMENT-READ**: `full_intersection_weight_bound`, `count_volume_power_comparison`.
- **Exact Fixes**:
  1. Replace `"step p of T"` with `"cut index $j_T = p_j$ of $T$"`, state `T.T1(I)` explicitly, and rename C.1 reserved letters `(n, d)` -> `(d_1, d_2)` in (b), `r_n` -> `c_n` in proof (a), and `j` -> `j_0` in proof (b).

### 8. `P9.S8.R05` — Tower slope bounds the cusp volume slope
- **Verdict**: **minor** (Statement: **DEVIATION**, inherited from `R01`/`R03`).
- **Lean Evidence**:
  - **PROOF-READ**: `UniformAllNormHeightBound.lean:300-377` (`slope_sub_cost_le_compVolSlope`).
  - **STATEMENT-READ**: `uniform_all_norm_height_bound`.
- **Exact Fixes**:
  1. Inherits repaired hypotheses from `R03` (`A.9.6(a)` `NefRR`, `Top.Given`, $p,q\ge 1$, `CompOf`, full `CompLaws`, arbitrary uniform scale, no spurious `FnAlgClosed`) and $S_B(l)$ from `R01`. Replace `"at the step of T"` with `"at cut index $j_T = p$ of $T$"`.

### 9. `P9.S8.R06` — Mean volume slopes on deep covers
- **Verdict**: **minor** (Statement: **DEVIATION**).
- **Lean Evidence**:
  - **PROOF-READ**: `AhSlimU.lean:9-15` (`deep_slim_use`), `DeepStROfUse.lean:12-24`, `GoodTowerVolumeTheoremBis.lean:9-20`, `DeepStROfVolume.lean:21-59`, `AbelianCmCompLawsBound.lean:54-138` (`top_meanAll`), `GoodDatumParameters.lean:43-108` (`vs_laws`), `BadPrimes.lean:11-78` (`bad_subset`, `card_bad_gt_le`), `FieldOfDatumAbelian.lean:34-40`, `IsIntIffOfNatural.lean:53-62`.
  - **STATEMENT-READ**: `DeepStR`, `exists_isGlobal`, `split_components_of_alg_closed`, `tower_components_equiv_of_given`, `full_intersection_good_level`.
- **Exact Fixes**:
  1. Complete the Appendix~A citation list on L393 to include `\cref{res:A.9.3,res:A.9.5,res:A.9.9,res:A.9.10,res:A.9.13,res:A.9.14}` alongside `A.9.1, A.9.2, A.9.4, A.9.6, A.9.7, A.9.8, A.9.11`.
  2. Polish L404 (`"abelian CM uniformised covers"`) and L427 (`"established from the foundational statements in \S\S1--7 and Appendix~A"`), and L7 (`"formalisation"`).

---

## `\LeanRef` Audit Summary
All 67 `\LeanRef` pointers (63 distinct declarations) resolve in the SQLite index (`0` missing). Upon moving `R05.L1..L3` before `R03`, the three forward-delegated pointers (`comp_laws_tower_bound`, `uniform_norm_tower_bound`, `weight_zero_section_membership`) in `R03` Step~2 are replaced by direct `\cref` citations to `\cref{res:P9.S8.R05.L1}(iii)` and `\cref{res:P9.S8.R05.L2}`. The remaining two non-routine pointers in `R03` (`uniform_norm_section_count` and `full_intersection_height_bound`) have their actual mathematical mechanisms (holomorphic-disc growth $O((1+\abs{\log\norm{z}})^M)$ and nef Riemann--Roch + Hermitian sup-bound extraction into $\mathcal{M}_{\mathrm{small}}$) explicitly written out before citing the Lean name.
