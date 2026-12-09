# Referee Review of `P9_S2_f.tex` (Part IX, Section 2, Chunk 6 of 6: `P9.S2.R26`)

- **Section file reviewed:** `E:/Riemann Hypothesis/paper/tex/sections/P9_S2_f.tex` (lines 1--179)
- **Evidence file reviewed:** `E:/Riemann Hypothesis/paper/tex/sections/P9_S2_f.evidence.md` (lines 1--119)
- **Blueprint scope:** Unit `P9.S2.R26` (*Absolute Siegel lemma*, in file order after its five added helper lemmas `P9.S2.R26.L1`--`L5`) in `E:/Riemann Hypothesis/paper/blueprint/results_part9.jsonl` (line 51)
- **Referee build (`--name P9_S2_f_ref`):** `OK, pages=9` (`0` undefined control sequences, `0` multiply defined labels, `0` overfull boxes `> 10pt` [max `2pt`], `25` undefined `\cref` references---all pointing to earlier Part IX sections `P9.S1.R01`, `R02`, `R02.L1`, `R03`, `R04`, `R06`, `R12`, `R21`, `R22`, `R23`, `P9.S2.R25`).
- **Pre-repair summary tallies:** `0` blockers, `3` majors (`P9.S2.R26.L1` proof line 45 sign error on `\log[\operatorname{mult}(y_{\mathcal B,v}):\cO_{K'}]_{\mathrm{gen}}`; `P9.S2.R26.L3` proof line 108 conflation of `DualStackedExcCoords` in $\mathsf{k}^{N+1}$ with `DualStackedExcLinear` in $\mathsf{k}^i$; C.1 reserved letters `n_K` and `\bar L_r`), `0` wrong/deviating mathematical statements, and several minor proof/notation/reference issues.

---

## STATEMENT AUDIT

Zero Lean identifiers appear in any numbered result or running text outside `\Lean{...}` and `\LeanRef{...}`. Every `\Lean{...}` (68 entries) and `\LeanRef{...}` (69 entries) declaration resolves in `E:/Riemann Hypothesis/analysis/index/decls.sqlite`.

| Result ID | First Lean root | Verdict | What differed (quantifiers, constants, edge cases, totality, wording) |
|---|---|---|---|
| `res:P9.S2.R26.L1` | `GroundTheory.Heights₂.Heights.DualLatticeBasisExists.proof` | **EXACT** | Matches `DualLatticeBasisExists.Statement`, `DualEmbBijective.Statement`, `DualArithVar.Statement` ($i\ge 1$), `DualPtsOnPlane.Statement`, `DualLineSemipositive.Statement`, `DualLineConj.Statement`, `NefOfNonneg.Statement`, and `DualPointLineDegree.Statement` ($0 \neq v \in K'^i$, $[K':K]<\infty$) in all quantifiers and constants. Minor `\Lean`/C.1 items: `DualPtsOnPlane.proof` and `NefOfNonneg.proof` are asserted in `(ii)`--`(iii)` and should be added to `\Lean{...}`; `n_K` uses C.1 reserved letter `n`. |
| `res:P9.S2.R26.L2` | `GroundTheory.Heights₂.Heights.DualTopMetricChange.proof` | **EXACT** | Matches `DualGeomDegStandard.Statement` and `DualTopMetricChange.Statement` (`det(h_\sigma) > 0` is real because $h_\sigma$ is positive-definite Hermitian; $g_{\mathrm{std}} = \int_{\mathbb P^{i-1}(\C)} c_1(\overline{\cO}(1)_{\mathrm{FS}})^{i-1} = \deg_{\mathrm{FS}}(\mathrm{Gr}(1,i)_\Q)$ under singleton coordinate identification). Uses C.1 reserved letter `n` in `n_K`. |
| `res:P9.S2.R26.L3` | `GroundTheory.Heights₂.Heights.DualTopLatticeChange.proof` | **EXACT** | Mathematically equivalent to `DualTopLatticeChange.Statement`: the Lean statement displays an explicit factor `geomDeg (grassIdeal 1 1 (i - 1)) (fsMulti ...) (1 * 1 * (i - 1))`, which `DualTopSimpleStacked.proof` evaluates unconditionally to `1` via `geomDeg_proj_eq_one` and `GrassFibreDegree.proof` (note `GrassFibreDegree.proof`, `DualStackedExcResidueExists.proof`, `DualLatticeModPrime.proof`, `DualStackedExcBaseLe.proof`, `DualCotangentKer.proof`, `LinPrimeCut.proof`, `LinPrimeBase.proof` should be included on `\Lean{...}` of `L3` alongside a one-sentence explanation). |
| `res:P9.S2.R26.L4` | `GroundTheory.Heights₂.Heights.DualTopStandard.proof` | **EXACT** | Matches `DualTopStandard.Statement`, `DualStdBaseChange.Statement`, `GrassLinesProj.Statement`, and `GrassFibreDegree.Statement` (combined with `P9.S1.R12`~(a)). Clarify that $\mathrm{Gr}(1,i)_\Z \subseteq \mathbb P^{i-1}_\Z$ actually has Pl\"ucker ideal $(0)$, and replace `n_K` with `[K:\Q]`. |
| `res:P9.S2.R26.L5` | `GroundTheory.Heights₂.Heights.GrassHeightBound.proof` | **EXACT** | Exact specialisation of `GrassHeightBound.Statement` at $(f,j,m) = (1,1,i-1)$ ($i \ge 1$) using Zhang's upper bound (`P9.S2.R25`~(b), already proved in Section~2) and the identification $\mathrm{Gr}(1,i)_\Z \cong \mathbb P^{i-1}_\Z$ with $g_{\mathrm{std}} = 1$ from `R26.L4`. |
| `res:P9.S2.R26` | `GlobalTheory.CompanionTheory.Ar.Giv.lineOfLargeDegree_of_use` | **EXACT** | Exact match with `LineOfLargeDegree.Statement` (`KernelsLattice.lean:85-89`) and `LineOfLargeDegreeFromZ.proofDual`: quantifiers ($K$, $i\ge 1$, $\bar F$, $\eta>0$, finite $K'/K$, $0 \neq v \in K'^i$), definitions of $\widehat{\deg}(\bar F)$, $\hat\mu(\bar F)$, and $\widehat{\deg}_{\bar F}(K' v)$ match Lean without totality gaps. |

---

## Per-Unit Audit

### Conventions paragraph (lines 4--19) and global C.1 / notation check
- **Verdict:** **Major** (C.1 reserved letter `n_K`)
- **Lean evidence:** `KernelsLattice.lean:1-123` (**PROOF-READ**).
- **Issues and exact fixes:**
  1. **(Major, lines 5, 9, 24, 36, 59, 88, 125, 128, 129, 136, 168, 169, 171, 177):** Uses `$n_K := [K:\Q]$`, reusing the C.1 reserved letter `n` (`macros.tex:5`, `blueprint.md` C.1). (Compare `P9_S2_e.tex`, which writes `[F:\Q]` directly.)
     - *Fix:* Remove `and degree $n_K := [K:\Q] \ge 1$` from line 5 (keeping `$[K:\Q] \ge 1$` automatically or writing `with ring of integers $\cO_K$`), and replace all 17 occurrences of `n_K` throughout the section with `[K:\Q]`.

---

### `P9.S2.R26.L1` (lines 20--53)
- **Verdict:** **Major** (wrong sign on line 45, plus minor proof/citation issues)
- **Lean evidence:**
  - `PDualLatticeBasisExists.lean:1-80`, `PDualEmbBijective.lean:1-120`, `PDualArithVar.lean:1-180`, `PDualPtsOnPlane.lean:1-165`, `PDualLineSemipositive.lean:1-96`, `PDualLineConj.lean:1-66`, `PNefOfNonneg.lean:1-33`, `PDualCurvePoint.lean:1-312`, `PPointDegCPos.lean:1-30`, `PVertRIndex.lean:1-73`, `PSectionIndexNorm.lean:1-195`, `PInvertibleIdealIndex.lean:175-283`, `PPointVertR.lean:1-32`, `PLineIdealDual.lean:1-113`, `PIdealIndexPlaces.lean:1-188`, `PDualLineIndex.lean:1-188`, `PPointArInt.lean:1-151`, `PDualPointLineDegree.lean:1-144`, `IsArithVarBotDualBlocksUnit.lean:1-60`, `StatementsPointHeight.lean:1-52`: all **PROOF-READ**.
- **Issues and exact fixes:**
  1. **(Major, line 45):** The displayed vertical contribution writes
     `[K':\Q]\,\operatorname{vert}_I(W; s) = \deg_\C(W)\Bigl(\log\bigl[\operatorname{mult}(y_{\mathcal B,v}) : \cO_{K'}\bigr]_{\mathrm{gen}} + \log\abs{N_{K'/\Q}(y_{\mathcal B,v,\iota_0})}\Bigr).`
     In Lean (`PointVertR.Statement`, `IdealIndexPlaces.proof`, `DualLineIndex.proof`), `PointVertR` gives
     `[K':\Q]\,\operatorname{vert}_I(W;s) = \deg_\C(W)\bigl(\log\abs{N_{K'/\Q}(y_{\mathcal B,v,\iota_0})} + \log[\operatorname{span}_{\cO_{K'}}(y_{\mathcal B,v}) : \cO_{K'}]_{\mathrm{gen}}\bigr)`,
     while `IdealIndexPlaces.proof` proves
     `[\operatorname{mult}(y_{\mathcal B,v}) : \cO_{K'}]_{\mathrm{gen}} \cdot \prod_w \sup_\iota w(y_{\mathcal B,v,\iota}) = 1`
     with `[\operatorname{span}_{\cO_{K'}}(y_{\mathcal B,v}) : \cO_{K'}]_{\mathrm{gen}} = \prod_w \sup_\iota w(y_{\mathcal B,v,\iota}) = [(F_{\cO_{K'}}\cap K'v):\cO_{K'}v]_{\mathrm{gen}}^{-1}` (`DualLineIndex.proof`). Hence `+\log[\operatorname{mult}(y_{\mathcal B,v}) : \cO_{K'}]_{\mathrm{gen}}` has the wrong sign and must be **`-\log[\operatorname{mult}(y_{\mathcal B,v}) : \cO_{K'}]_{\mathrm{gen}}`**. (Confirmed numerically for $K=\Q, i=1, F=2\Z, v=1$, where $y=(1/2)$, $h(z)=2\abs{z}$, $\operatorname{vert}_I=0$, $[\operatorname{mult}(y):\Z]_{\mathrm{gen}} = 1/2$, $\abs{N(1/2)} = 1/2$, and $I = -\int\log(1/2) = +\log 2 = -\widehat{\deg}_{\bar F}(\Q\cdot 1)$.)
     - *Fix:* Change `+\log\bigl[\operatorname{mult}(y_{\mathcal B,v}) : \cO_{K'}\bigr]_{\mathrm{gen}}` to `-\log\bigl[\operatorname{mult}(y_{\mathcal B,v}) : \cO_{K'}\bigr]_{\mathrm{gen}}`, and state explicitly `$\bigl[\sum_\iota \cO_{K'}y_{\mathcal B,v,\iota} : \cO_{K'}\bigr]_{\mathrm{gen}} = \bigl[\operatorname{mult}(y_{\mathcal B,v}) : \cO_{K'}\bigr]_{\mathrm{gen}}^{-1}$` (`\LeanRef{...IdealIndexPlaces.proof}`).
  2. **(Minor, lines 24, 26, 33):** Explicitly write `($T$ finite, $\abs{T} = i\,[K:\Q]$)` in `(i)`; clarify `(hence relative to $(0)$ on $X_{\mathcal B}$, \cref{res:P9.S1.R02})` in `(iii)`; and add `DualPtsOnPlane.proof` and `NefOfNonneg.proof` to `L1`'s `\Lean{...}` list.
  3. **(Minor, line 36):** Write `For any $w\in K^i$, clearing rational denominators in $(w\cdot g)_{g\in S}$ produces $N\in\Z_{\ge 1}$ with $N w \in F^\vee$, so $\operatorname{span}_K(F^\vee) = K^i$` (denominators are cleared in $w\cdot g$, not in $S$).
  4. **(Minor, line 40):** `DualLineSemipositive.proof` uses positive-definite factorisation $h_\sigma = B_\sigma^* B_\sigma$ rather than unitary diagonalisation; matching Lean directly is cleaner.
  5. **(Minor, line 42):** `K_{\mathrm{blk}}(y_{\mathcal B,v})` and `R_W` were not defined in earlier Part IX sections (`P9_S1_c` used `\Phi_{\mathrm{blk}}`; `P9_S1_a` defined `R_c(y)`). Define $K_{\mathrm{blk}}(y_{\mathcal B,v}) := \Q(y_{\mathcal B,v,\iota}/y_{\mathcal B,v,\iota_0} : \iota\in T) \subseteq K'$ and $R_W := \bigcap_{\iota : y_{\mathcal B,v,\iota}\neq 0} R_\iota(y_{\mathcal B,v})$ (citing `\cref{res:P9.S1.R05}`~(a)) directly in line 42, and note $[K':\Q] = [K':K_{\mathrm{blk}}(y_{\mathcal B,v})]\deg_\C(W)$.

---

### `P9.S2.R26.L2` (lines 55--89)
- **Verdict:** **Minor** (direction of $A_\sigma$ on line 88, $i=1$ chart convention, premature $\mathrm{Gr}(1,i)$ reference, missing `ChartEnergyIntegrable.proof` reference)
- **Lean evidence:**
  - `ScaledExample.lean:21-29,53-59`, `PDualTopMetricChange.lean:1-125`, `PDualMetricEnergy.lean:1-57`, `PDualEnergyCharts.lean:1-193`, `PChartEnergy.lean:1-108`, `PChartEnergyDiagonal.lean:1-199`, `PChartEnergyCocycle.lean:170-236`, `PChartEnergySymm.lean:1-96`, `PChartIbpSymm.lean:1-54`, `PChartIbpCutoff.lean:1-160`, `ChartCutoffParts.lean:1-90`, `PChartCutoffEnergy.lean:250-355`, `PChartDiffEnergy.lean:1-135`, `PChartMassInvariant.lean:1-135`, `PChartEnergyInvariant.lean:1-162`, `PChartEnergySwap.lean:1-192`, `PChartEnergyIntegrable.lean:1-122`, `PDualGeomDegStandard.lean:1-26`, `PDualGeomDegCharts.lean:220-270`, `PGrassGeomDegChart.lean:1-229`: all **PROOF-READ**.
- **Issues and exact fixes:**
  1. **(Minor, line 88):** States `on each of which $\Psi$ restricts to an invertible matrix $A_\sigma \in \GL_i(\C)$ carrying $\log h_{\bar F,\mathcal B}$ and $\log h_{\bar F_{\mathrm{std}},\mathcal B}$ to $\varphi_{A_\sigma^* h_\sigma A_\sigma}$ and $\varphi_{A_\sigma^* A_\sigma}$`. In Lean (`PDualEnergyCharts.lean:21-25,116-126`), `chartMat` $A_\sigma$ is the **inverse** of $\Psi$ restricted to the $\sigma$-plane, so that $\Psi(\mathrm{plane}_\sigma(A_\sigma v)) = v$.
     - *Fix:* State `on each of which $\Psi$ restricts to a $\C$-linear isomorphism onto $\C^i$ with inverse $A_\sigma \in \GL_i(\C)$, carrying $\log h_{\bar F,\mathcal B}$ and $\log h_{\bar F_{\mathrm{std}},\mathcal B}$ in the affine chart $y\mapsto (1,y)$ to $\varphi_{A_\sigma^* h_\sigma A_\sigma}$ and $\varphi_{A_\sigma^* A_\sigma}$`, note `\bar A_{\bar F,\mathcal B} = \bar A_{\bar F_{\mathrm{std}},\mathcal B}\otimes(0,e^{-\psi})` so the sign in `-\int\psi` matches `+\sum\mathcal E_s`, and cite `\LeanRef{GroundTheory.\allowbreak{}Heights\textsubscript{2}.\allowbreak{}Heights.\allowbreak{}ChartEnergyIntegrable.\allowbreak{}proof}` for chart integrability.
  2. **(Minor, lines 71--75):** Clarify the $i=1$ case ($\C^{i-1} = \{0\}$ carries unit point mass and $\mathrm{MA} = 1$), and explain the Grassmannian coordinate convention on line 75 without assuming `R26.L4` prematurely (`B^* B` for invertible `B` in `GrassGeomDegChart.proof`).
  3. **(Minor, line 81):** Note that `ChartEnergyLinearInvariant.proof` reduces general $C\in\GL_i(\C)$ invariance to upper-row affine substitutions and swapping the first two homogeneous coordinates (`ChartEnergySwapInvariant.proof`).

---

### `P9.S2.R26.L3` (lines 91--121)
- **Verdict:** **Major** (conflated `(N+1)`- vs `i`-coordinate exceptional prime proofs on line 108, C.1 reserved `r` on line 106, undefined `\mathbf e_1`, missing `\Lean` items)
- **Lean evidence:**
  - `ScaledExample.lean:31-41`, `PDualTopLatticeChange.lean:1-75`, `PDualTopSubLattice.lean:1-35`, `PDualTopBasisChange.lean:1-175`, `PIntCoordChange.lean:200-353`, `PDualLatticeIndex.lean:1-360`, `PDualStackedDegree.lean:1-89`, `PDualTopStacked.lean:1-130`, `PDualTopSimpleSub.lean:1-36`, `PDualTopSimpleStacked.lean:250-470`, `PDualStackedGraphImage.lean:150-192`, `PDualStackedGraphHorizontal.lean:90-152`, `PDualStackedGraphFibre.lean:1-82`, `PDualStackedExcCycle.lean:1-292`, `PDualStackedExcReduced.lean:1-97`, `PDualStackedExcCoords.lean:170-279`, `PDualStackedExcChart.lean:1-180`, `DualStackedExceptionalBase.lean:1-100`, `DualStackedExceptionalChart.lean:1-120`, `PDualStackedExcLinear.lean:1-63`, `PDualStackedExcResidueExists.lean:1-161`, `PDualLatticeModPrime.lean:1-172`, `PDualCotangentKer.lean:1-127`, `PDualStackedExcBaseLe.lean:1-48`, `PDualStackedExcLinPrimeLe.lean:1-349`, `PDualStackedExcGeoFirst.lean:250-293`, `PDualStackedExcGeoSecond.lean:1-122`, `PLinPrimeCut.lean:290-350`, `PLinPrimeBase.lean:1-168`: all **PROOF-READ**.
- **Issues and exact fixes:**
  1. **(Major, line 108):** Line 108 states that pairing $F'^\vee$ with $\pi y_0$ and $F^\vee$ with $y_0$ and generators of $F'$ (`DualStackedExcCoords.proof`) produces $(M_\iota)_{\iota\in T'} \subset \mathsf k^i$, and attributes existence/uniqueness/reducedness of the $i$-variable linear prime $E \subseteq \mathsf k[U,V_1,\dots,V_i]$ to `DualCotangentKer`, `DualStackedExcLinPrimeLe`, `DualStackedExcBaseLe`, and `DualStackedExcReduced`. In Lean:
     - `DualStackedExcCoords.proof` uses a finite $\cO_K$-generating family $g_1,\dots,g_{\mathsf N}$ of $F'$ ($\mathsf N \in \N$, since $F'$ need not be free of rank $i$), giving $(M'_\iota) \subset \mathsf k^{\mathsf N+1}$ and a kernel in $\mathsf k[U,W_0,\dots,W_{\mathsf N}]$; together with chart localization (`(X_{0,v} X_{1,u})^{\mathsf e} E \subseteq \fp_\Gamma + (\mathsf a_u X_{0,u})`), this proves `DualStackedExcReduced.proof` (existence, uniqueness, and $\mathsf m_E = 1$).
     - Independently, `DualStackedExcLinear.proof` localises $F^\vee$ at the DVR $(\cO_K)_{\mathfrak m}$ and reduces modulo $\mathfrak m$ to obtain $F^\vee \twoheadrightarrow \mathsf k^i$ (`DualLatticeModPrime.proof`, kernel $\mathfrak m F^\vee$ via `DualCotangentKer.proof`) and $F'^\vee \twoheadrightarrow F'^\vee/F^\vee \cong \mathsf k$ (`DualStackedExcResidueExists.proof`), yielding $\mathsf k$-coordinates $(\tilde\alpha_\iota) \subset \mathsf k$ and $(\tilde M_\iota) \subset \mathsf k^i$ whose kernel in $\mathsf k[U,V_1,\dots,V_i]$ contains the base locus (`DualStackedExcBaseLe.proof`) and lies inside $E$ (`DualStackedExcLinPrimeLe.proof`), hence equals $E$ by minimality before cutting via `LinPrimeCut.proof` and `LinPrimeBase.proof`.
     - *Fix:* Rewrite line 108 separating these two steps accurately.
  2. **(Major/C.1, line 106):** Replace `for $\bar L_r := \pi_r^*\bar A$` (reuses reserved letter `r`) by explicit definitions `for $\bar L_0 := \pi_0^*\bar A_{\bar F'_{\mathrm{std}},\mathcal B_1'}$ and $\bar L_1 := \pi_1^*\bar A_{\bar F_{\mathrm{std}},\mathcal B_1}$`, and note how `GrassFibreDegree.proof` accounts for the $\deg_{\mathrm{FS}}(\mathrm{Gr}(1,i)_\Q) = 1$ factor in the Lean statement.
  3. **(Minor, lines 108, 110):** Define $\mathbf e_0 := (1,0)$ and $\mathbf e_1 := (0,1)$ in $\Z^2$ (the multidegrees of $\bar L_0, \bar L_1$) before writing $\deg_{\mathbf e_1^{[i-1]}}(E)$, and add `DualStackedExcResidueExists.proof`, `DualLatticeModPrime.proof`, `DualStackedExcBaseLe.proof`, `DualCotangentKer.proof`, `LinPrimeCut.proof`, `LinPrimeBase.proof`, `GrassFibreDegree.proof` to `L3`'s `\Lean{...}` list.

---

### `P9.S2.R26.L4` (lines 123--137)
- **Verdict:** **Minor** (`n_K`, Pl\"ucker ideal `(0)`, and `DualStdFibreRatios` / `GrassFibreDegree` clarity)
- **Lean evidence:** `PDualTopStandard.lean:1-18`, `PDualStdBaseChange.lean:1-85`, `PDualStdBasePtFree.lean:1-127`, `PDualStdImageBot.lean:1-84`, `PDualStdGenDeg.lean:1-58`, `PDualStdFibreRatios.lean:1-45`, `PDualStdGraphModel.lean:1-77`, `PDualStdModelRank.lean:1-81`, `PDualStdModelTransc.lean:1-143`, `PDualStdMetricPull.lean:1-75`, `PGrassLinesProj.lean:1-134`, `PGrassFibreDegree.lean:1-112`, `SingleMemDualLatticeStandard.lean:1-91`: all **PROOF-READ**.
- **Issues and exact fixes:**
  1. **(Major-tier C.1 overlap, lines 125, 128, 129, 136):** Replace `n_K` by `[K:\Q]`.
  2. **(Minor, lines 129--136):** Clarify in the statement that $\mathrm{Gr}(1,i)_\Z \subseteq \mathbb P^{i-1}_\Z$ has vanishing Pl\"ucker ideal $(0)$, clarify `comparing generic fibre coordinate rings` for `DualStdFibreRatios.proof`, and note `GrassFibreDegree.proof` proves $\deg_{\cO(1)^{i-1}}(\mathrm{Gr}(1,i)_{\F_p}) = 1$ for every prime $p$ (in particular $p=2$), yielding $g_{\mathrm{std}} = 1$ via `\cref{res:P9.S1.R12}`~(a) and the isometry $\mathrm{Gr}(1,i)_\Z \cong \mathbb P^{i-1}_\Z$.

---

### `P9.S2.R26.L5` (lines 139--150)
- **Verdict:** **Minor** (`Galois-conjugate` wording vs `RootPointConj.Statement`, $1\times (i-1)$ matrix $Z'$)
- **Lean evidence:** `StatementsGrassHeight.lean:1-202`, `StatementsGrass.lean:1-64`, `PGrassHeightBound.lean:1-22`, `PRootHeightNE.lean:1-82`, `PRootLogNormBound.lean:1-71`, `PPlueckerKernel.lean:1-20`, `PPlueckerNormSq.lean:1-46`, `PPlueckerUnitBound.lean:1-41`, `PHadamardPSD.lean:1-86`, `PRootDense.lean:1-74`, `PGrassLeRoot.lean:1-60`, `PRootArithVar.lean:1-63`, `PRootAnchorNonzero.lean:1-88`, `PRootPointConj.lean:1-143`, `PRootDivSuppEmpty.lean:1-92`, `PRootPointsFinite.lean:1-114`, `PPtsIntegralZeroLowerNE.lean:1-169`: all **PROOF-READ**.
- **Issues and exact fixes:**
  1. **(Minor, line 149):** `RootPointConj.Statement` only asserts that $\zeta'_\nu := z_\nu/z_0$ are roots of unity (`∀ a b, ∃ k > 0, \zeta' a b ^ k = 1`), not explicitly Galois-conjugate; write `for roots of unity $\zeta'_\nu$ ($\abs{\zeta'_\nu}=1$)` and introduce $Z' := (\zeta'_1,\dots,\zeta'_{i-1}) \in M_{1,i-1}(\C)$ explicitly before $\det(1 + Z' Z'^*)$. Also fix line 107 of `P9_S2_f.evidence.md` in `REVIEW RESPONSES` (noting $1 + Z' Z'^*$ is $1\times 1$ with single diagonal entry $1 + \sum_{\nu=1}^{i-1}\abs{\zeta'_\nu}^2 = i$, whereas for general $j\times (i-1)$ each of the $j$ diagonal entries equals $1 + (i-1) = i$).

---

### `P9.S2.R26` (lines 152--179)
- **Verdict:** **Minor** (`n_K` only; proof logic exact)
- **Lean evidence:** `LineOfLargeDegreeOfUse.lean:1-90`, `Assembly.lean:1-142`, `PLineOfLargeDegreeDual.lean:1-51`, `PDualTopBound.lean:1-51`, `PDualGeomDegPos.lean:1-106`, `KernelsLattice.lean:1-123`: all **PROOF-READ**.
- **Issues and exact fixes:**
  1. **(Major-tier C.1 overlap, lines 168, 169, 171, 177):** Replace `n_K` by `[K:\Q]`. (Also mention `DualGeomDegPos.proof` / `\cref{res:P9.S2.R26.L2}`~(i) and `\cref{res:P9.S2.R26.L4}` cleanly for $g_{\bar F,\mathcal B} = [K:\Q] > 0$.)

---

## Ledger / `\LeanRef` Check
- Every one of the 74 post-repair `\LeanRef` targets (and all 77 `\Lean` targets, 93 unique declarations total) resolves cleanly in `decls.sqlite` and corresponds to a verified sub-lemma whose real mathematical content is now accurately reflected in the proof text (`DualStackedExcCoords.proof` vs `DualStackedExcLinear.proof` fixed; `ChartEnergyIntegrable.proof`, `DualLatticeModPrime.proof`, `DualStackedExcResidueExists.proof`, and `DualStackedExcLinear.proof` added cleanly).
- All declarations previously listed only as `STATEMENT-READ` in `P9_S2_f.evidence.md` have been `PROOF-READ` during this review.
- No Ledger remarks are needed: all real arguments of `P9.S2.R26` and `P9.S2.R26.L1`--`L5` are reconstructed in full.

---

## Post-Repair Verification
- All blockers (`0`), majors (`3`), and minor issues identified above were repaired in place in `E:/Riemann Hypothesis/paper/tex/sections/P9_S2_f.tex`, and `## REVIEW RESPONSES` was appended to `E:/Riemann Hypothesis/paper/tex/sections/P9_S2_f.evidence.md`.
- **Declaration, C.1, spelling, and `\cref` checks (after final `.tex` edit):**
  - `check_decls.py` against `decls.sqlite`: `MISSING COUNT: 0` across all 93 unique `\Lean` / `\LeanRef` declarations.
  - `scan_tex.py`: `0` C.1 reserved-letter clashes across all inline and display math blocks, `0` forbidden W3 phrases, `0` em dashes, `0` underscores outside comments/macros, British spelling verified (`formalisation`).
  - Part IX cross-reference check across `P9_*.tex`: `MISSING LABELS: []` (`0` forward references inside `P9_S2_f.tex`).
- **Final TeX build (`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P9_S2_f.tex" --name P9_S2_f`):**
  - `OK  P9_S2_f  pages=10  pdf=E:\Riemann Hypothesis\paper\tex\build\P9_S2_f\main.pdf`
  - `0` undefined control sequences, `0` multiply defined labels, `0` overfull boxes `> 10pt` (`max 2pt`; max single line `1.63pt`), `27` undefined `\cref` references (expected for standalone single-section build; all match verified `res:P9.S1.*` / `res:P9.S2.R25` labels).
- **Unresolved items:** None.
