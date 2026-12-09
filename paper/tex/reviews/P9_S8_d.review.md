# Referee Review — Chunk `P9_S8_d` (`P9.S8.R06c`)

Target files audited:
- TeX source: `E:/Riemann Hypothesis/paper/tex/sections/P9_S8_d.tex` (385 lines)
- Evidence log: `E:/Riemann Hypothesis/paper/tex/sections/P9_S8_d.evidence.md` (189 lines)
- Baseline build check: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P9_S8_d.tex" --name P9_S8_d_ref` -> `OK P9_S8_d_ref pages=20` (`undefined references: 14 | undefined control sequences: 0 | multiply defined labels: 0 | overfull boxes > 10pt: 15 (max 131pt)`).
- Declaration existence check: all 126 unique `\Lean` and `\LeanRef` names verified via `rhq.py sig` (`MISSING COUNT: 0`).

---

## STATEMENT AUDIT

| Result ID | First Lean Root | Verdict | What Differed |
| :--- | :--- | :--- | :--- |
| `res:P9.S8.R06c.D1` | `GlobalTheory.PlaceInt.Good3` | **WRONG** | (1) `nabValN` (ii) is defined on tuples $\mathrm{PS}_{\mathcal{K}}(1,\mathsf{d})^{\mathsf{n}}$ via factored `B.nabVal` products rather than on a single $\mathsf{n}$-block power series $f \in \mathrm{PS}_{\mathcal{K}}(\mathsf{n},\mathsf{d})$ (`PlaceBelow.lean:30-35`), conflicting with `L4(iv)`, `L5`, `L8`. (2) `HHa` (`RowDeg.lean:43-44`) includes unipotent row-shift invariance `RowInv` and checks trace-Laplacian annihilation on $\mathrm{InPsi}(H)$ only; `D1(iii)` omits `RowInv` completely. (3) `FFV` (`PlaceBelow.lean:47-48`) is defined over $K_V$ satisfying `HaO` (`harmK ∧ RowInv ∧ RowDeg` with coefficients in $V$), whereas `D1(iii)` falsely puts `FFV_V ⊆ c[(T_\ell)]` without harmonicity, `RowInv`, or weight. (4) `nuLocC` (`PlaceBelow.lean:50-55`) infimises over $P \in \mathrm{FFV}$, $f \in \mathrm{PS}_V(\mathsf{n},\mathsf{d})$ (not `Ha_V` and $\mathrm{PS}_V(1,\mathsf{d})^{\mathsf{n}}$), and allows $e=0$ (`nval` over `e : ℕ`). (5) Leaves Lean identifiers (`Good3`, `ChBound`, `AllRat`, `Kills`, `IsSim`, `nabValN`, `FFV`, `pushL`, `DF`, `x_T`, `e_T`, `ad_T`, `sy_T`), undefined notions (`FrTrunc`, `TorsionIso`, `FormPt_C`, `Sec_N`, `Regular`, `Moves`, `WeilIs`, `FinHt`, `SplitKer`, `IsBT`), and fixed-letter clashes (`t'`, `\mathfrak{M}_b`). |
| `res:P9.S8.R06c.D2` | `Formalism.L2.Pj.IsNab` | **WRONG** | (1) Explicit `\LeanRef{Formalism.\allowbreak{}L2.\allowbreak{}Pj.\allowbreak{}NabV}` inside the `\begin{definition}` statement (line 38). (2) **`CharAt` (iv) is completely wrong**: `D2(iv)` defines it as existence of a multiplicative formal series $u$ evaluating to roots of unity at $p$-torsion points, whereas Lean `Pt1.CharAt` (`ColValMonomial.lean:61-75`) asserts a finite flat $\mathcal{O}_v$-group scheme $Z \to y.t.G$ killed by $a$ with reduced $F$-fibre, an abstract character $\kappa$, and global function $k \in \Gamma(Z,\top)$ agreeing with $\kappa$ and evaluating on dual-number vectors mod $(p)$ to $1+\varepsilon\,\overline{\mathsf{y}(\ell)}$ (this error made Step 4 of `L6` circular). (3) `harmA` (`IsThRule.lean:86-88`) requires $\cO_c$-integrality + `RowInv` + `RowDeg`; `ThValTot`/`thGen` omit level points $x\in Dw.\mathrm{La}^{\mathsf{n}}$, faithfully flat extensions, $\mathfrak{M}^2$-killed level-$M^2$ translates, and $M^{-\deg P}$ in `thExpr`. (4) `NuGe` (`r + Q'(χ)/k`) and `IsGermN` (`ExpBijectiveUniformisation.lean:60-86`) are misdescribed. (5) Fixed-letter clashes (`a`, `u` in (iv)), inconsistent `minorsP` signature vs `L7`, and numerous Lean identifiers (`IsNab`, `ThValTot`, `thGen`, `evI`, `NuGe`, `PullAl`, `FinOrd`, `IsGermN`, `HTFSt`, `CharAt`, `minorsP`, `LemmaBT`, dot-accessors). |
| `res:P9.S8.R06c.L1` | `GlobalTheory.T.hostField_galois_degree_discr_conj_moves_primes` | **DEVIATION** | Part `(i)` weakens Lean's exact equality `Module.finrank ℚ D.host.E = 4 * D.R.ord` (`[E:\Q] = 4n`) to `[E:\Q] > 0`; contains Lean dot-accessor `D.host.E`. |
| `res:P9.S8.R06c.L2` | `GlobalTheory.T.harmonic_value_integral_of_unit_discriminant` | **DEVIATION** | Restricts $e \in \N_{>0}$, dropping the Lean case $e=0$ (`HarmonicValueIntegralOfUnitDiscriminantStatement.lean:15` proves `ChBound C e 0 w n` for all `e : ℕ`, using Lean's real division $v/0 = 0$); leaves Lean token `ChBound`. (Proof Case (a) is also completely fabricated; see unit review.) |
| `res:P9.S8.R06c.L3` | `GlobalTheory.T.exists_ramified_eigen_lifts_of_chart_directions` | **WRONG** | **Contradictory hypothesis**: line 104 writes *"Keep the hypotheses of \cref{res:P9.S8.R06c.L2}"*, which imports `disc(E) \in V^\times`, making the hypotheses inconsistent whenever `p \mid disc(E)` (`p \notin V^\times`). Also leaves Lean tokens (`ChBound`, `ChD`). |
| `res:P9.S8.R06c.L4` | `GlobalTheory.PlaceInt.exists_isKappa` | **DEVIATION** | `(iv)` switches without notice from arbitrary $(\mathcal{O},*)$ to $\cO_E$, $\sigma_\tau$, and $\mathrm{Lt}_{\mathsf{n}}(\mathcal{D})$, and passes a general $\mathsf{n}$-block series to `nabValN` (incompatible with `D1(ii)`). `(iii)` restricts $N$ to be odd from outer scope whereas `sum_shift_kerM_mul` only requires $1 \le N$. Leaves Lean tokens (`FinHt`, `SplitKer`, `B.G.F`, `nabValN`). |
| `res:P9.S8.R06c.L5` | `GlobalTheory.T.sum_harmonicValues_formalKernel_similitude` | **WRONG** | (1) **Insufficient hypothesis**: weakens section equality `(G i b).f j = r_b * (F b).f j` (`SumHarmonicValuesFormalKernelSimilitude.lean:203`) to mere $\nabla$-value equality $\nabla(y,N^2,G_{\mathsf{u},\mathsf{b}},\mathsf{v}) = r_{\mathsf{b}}^{K_V}\nabla(y,N^2,F_{\mathsf{b}},\mathsf{v})$, which does not prove `GermIs` scaling or $\operatorname{shift}_\beta(\tilde{\mathsf{f}})=\tilde{\mathsf{f}}$. (2) Calls $W_1$ a "finite group" whereas Lean assumes only a finite set `J`. (3) Uses undefined `FormPt_C` and Lean tokens (`Good3`, `IsNab`, `ChBound`, `AllRat`, `Kills`, `pushL`, `FFV`). |
| `res:P9.S8.R06c.L6` | `GlobalTheory.T.exists_characters_boundedMinors_of_hodgeTateChartBound` | **WRONG** | (1) Omits the essential hypothesis that $\mathcal{O}_v$ (via an underlying valuation subring $O$) is **$(g)$-adically complete** (false for general algebraically closed extensions over $K_V$ such as $\overline{K_V}$). (2) Says "each **row** $\mathsf{y}(\cdot,\mathsf{b})$" instead of column ($\mathsf{b} \in \{1,\dots,\mathsf{n}_1\}$ is the column index). (3) Uses the wrong `CharAt` definition from `D2(iv)`. (4) Uses fixed letters `u, a` via `CharAt` and Lean tokens (`FrTrunc`, `TorsionIso`, `HTFSt`, `CharAt`, `IsBT`). |
| `res:P9.S8.R06c.L7` | `GlobalTheory.T.depth_bound_from_characters_pointDatum` | **WRONG** | (1) Omits $(g)$-adic completeness of $\mathcal{O}_v$, `TateIso` on `P.A.A`, and $M_0 \ge 0$ (`Pt1.Red` requires `0 ≤ M0`, `ColValMonomial.lean:53`). (2) Uses fixed letter `b` (`b_1,\dots,b_{\mathsf{r}}`) in statement. (3) Uses undefined notions (`Fam`, `Transl`, `Germ`, `y_pt.colVal`), inconsistent `minorsP(F,col,m)` vs `D2(v)`, and Lean tokens (`NuGe`, `PullAl`, `minorsP`). |
| `res:P9.S8.R06c.L8` | `GlobalTheory.PowGerm.lemmaBT_of_hodgeTate_chart` | **WRONG** | Grossly incomplete statement of `LemmaBT` (`JetsOnCopiesCompatibleFrames.lean:551-604`): omits required hypotheses (`y.IsAlg`, $(g)$-adically complete valuation subring $O \subseteq F$, `Odd g`, `Odd g'`, `TateIso`, power-uniformisation equivariance assumptions, $\mathsf{n}_1+\mathsf{n}_2 \ge 1$, exact support constraints on $\mathsf{m}(\tau,s)$) and omits most conclusions (`NuGe`, `PullAl`, `w'.IsGen`, `ζ' ≠ 0`, `FinOrd`, `QkToAkU`, `x' ≫ pA.pr i ≫ P.oA.act π = 1`, `PhiRel`, `Fam.IsSmul`, `ExpandsG`, `IsGermN`); leaves Lean tokens (`LemmaBT`, `HTFSt`, `FrTrunc`, `TorsionIso`, `IsGermN`). |
| `res:P9.S8.R06c` | `GlobalTheory.PlaceInt.HostChart.chBound_host` | **DEVIATION** | Fixed-letter clash `b` (`b_1,\dots,b_{\mathsf{r}}`) in `(c)` and `\mathfrak{M}_b`; undefined `\operatorname{Sec}_N`; inherits misdefined `FFV`/`Good3` in `(b)` and incomplete `L8` in `(d)`; leaves numerous Lean identifiers (`D.host.E`, `ChBound`, `Good3`, `IsNab`, `AllRat`, `Kills`, `IsSim`, `pushL`, `FFV`, `HTFSt`, `ThValTot`, `FrTrunc`, `TorsionIso`, `thGen`, `evI`, `L.M`, `L.M_b`, `LemmaBT`). |
| `res:P9.S8.R06c.R1` | *(Ledger remark — no Lean root)* | *(minor)* | Remark carries `\Origin{F}` (contrary to paper Ledger convention) and omits substantial un-reconstructed external subsystems currently disguised as routine `\LeanRef` pointers inside `L2`–`L8` and `(c)`. |

---

## Summary Tallies (BEFORE Repair)

- **Overall unit verdict (`P9.S8.R06c`)**: **blocker** (multiple false definitions, contradictory/insufficient lemma hypotheses, a fabricated proof branch in `L2` Case (a), a false completeness deduction in `L6` Step 1, and widespread `\LeanRef` misuse).
- **Breakdown across the 12 numbered environments (`D1`, `D2`, `L1`–`L8`, `P9.S8.R06c`, `R1`)**:
  - **Blockers found**: `5` (`D1`, `D2`, `L3`, `L5`, `L6`)
  - **Majors found**: `5` (`L2`, `L4`, `L7`, `L8`, `P9.S8.R06c`)
  - **Minors found**: `2` (`L1`, `R1`)
  - **Statement verdicts**: `7` `WRONG`, `4` `DEVIATION`, `0` `EXACT` (`11` formal results with statements fixed).

---

## Per-Item Detailed Critique, Lean Evidence, and Exact Fixes

### 1. `res:P9.S8.R06c.D1` — **blocker** (`WRONG`)
- **Lean evidence (`PROOF-READ`)**:
  - `Formalism/LocalToGlobal/ProjectiveLattices/PlaceBelow.lean:18-55` (`DofN`, `DmonN`, `DpolyN`, `nabValN`, `FFV`, `nuLocC`).
  - `Formalism/LocalToGlobal/ProjectiveLattices/RowDeg.lean:27-49` (`harmK`, `rowShift`, `RowInv`, `RowDeg`, `HHa`, `HaO`).
  - `Development/AbelianVarietyTheory/Definitions/PlaceAdaptation/AdaptStd.lean:39-167` (`matV`, `pullM`, `kerM`, `SplitKer`, `FinHt`, `jacM`, `IsTheta`, `IsIota`, `TrUnit`, `Moves`, `Reach`, `hv`, `HH`, `pushL`, `Kills`, `IsSim`, `AllRat`, `Good3`, `Regular`, `IsBT`, `FormPt`, `ChBound`).
  - `Formalism/SharpRestriction/Divisibility/GeneratorPowers/GermCut.lean:23-27` (`FrTrunc`).
- **Issues**:
  1. `nabValN` (lines 17–22) acts on a single $\mathsf{n}$-block power series $f \in \mathrm{PS}_{\mathcal{K}}(\mathsf{n},\mathsf{d})$ by applying $D^{\mathrm{N}}_{P}$ to $f \cdot \exp(\mathsf{k}\sum_{\mathsf{b}=1}^{\mathsf{n}} h_L(\mathbf{p}_{\mathsf{b}}))$, factoring into `B.nabVal` products only when $f = \prod_{\mathsf{b}} \mathsf{g}_{\mathsf{b}}(\mathbf{p}_{\mathsf{b}})$ (`nabValN_boxSer`). Defining it only on factored tuples breaks `L4(iv)`, `L5`, and `L8`.
  2. `HHa` (lines 24–29) omits `RowInv` (invariance under $T_{(\tau,\iota,\mathsf{b})} \mapsto T_{(\tau,\iota,\mathsf{b})} + \mathsf{s}\, T_{(\tau,\iota',\mathsf{b})}$ for $\iota' < \iota$) and restricts trace-Laplacian annihilation to $\tau \in \mathrm{InPsi}(H)$ (`harmK`).
  3. `FFV` (line 24) is over $K_V$ and equals `HaO Dw.mult n T.Fr V.range ...` (`harmK ∧ RowInv ∧ RowDeg ∧ coeff ∈ V`), not an arbitrary subset of $c[(T_\ell)]$. `nuLocC` (lines 26–28) ranges over $P \in \mathrm{FFV}$, $f \in \mathrm{PS}_V(\mathsf{n},\mathsf{d})$, and arbitrary $e \in \N$.
  4. Missing definitions for `FrTrunc`, `TorsionIso`, `Sec_N`, `Regular`, `Moves`, `FormPt`, `WeilIs`, `FinHt`, `SplitKer`, `IsBT`, `matV`, `pullM`, `kerM`, `jacM`. Fixed-letter clashes (`$t'$`, `\mathfrak{M}_b`). Lean identifiers in statement.
- **Exact fix**: Replace Lean identifiers with clean mathematical notation (`\operatorname{val}^{\mathrm{col}}`, `\operatorname{val}^{\mathrm{mult}}`, $\mathcal{H}_{\mathcal{R}}(\mathsf{w},\mathsf{n})$, $\mathcal{H}_V^{\mathrm{int}}(\mathsf{w},\mathsf{n})$, $\nu_{\mathrm{loc}}(C,e,\mathsf{k},\mathsf{w},\mathsf{n})$), unfold `FrTrunc` (`GermCut.lean:23`), `RowInv`, `FFV`, `Regular`, `Moves`, `FormPt`, `WeilIs`, `FinHt`, `SplitKer`, and eliminate `$t'$` and `\mathfrak{M}_b`.

### 2. `res:P9.S8.R06c.D2` — **blocker** (`WRONG`)
- **Lean evidence (`PROOF-READ`)**:
  - `Formalism/LocalToGlobal/ProjectiveLattices/{ThGerm.lean:208-218, IsThRule.lean:66-92, ThProps.lean:15-19}` (`IsNab`, `thExpr`, `ThValAt`, `IsThRule`, `harmA`, `thGen`, `ThValTot`).
  - `Development/AbelianVarietyTheory/Definitions/Jets/ColValMonomial.lean:43-84` (`Pt1.Germ`, `Pt1.Red`, `Pt1.Transl`, `Pt1.CharAt`, `Pt1.colVal`, `minorsP`).
  - `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/PlaceDivisors/StChartF.lean:133-146` (`HTFSt`).
  - `Formalism/SharpRestriction/Divisibility/GeneratorPowers/ExpBijectiveUniformisation.lean:60-86` (`IsGermN`).
- **Issues**:
  1. `\LeanRef{Formalism.\allowbreak{}L2.\allowbreak{}Pj.\allowbreak{}NabV}` inside line 38 (definition statement).
  2. `CharAt` (line 46) is completely misrepresented as a multiplicative formal series rather than a finite flat $\mathcal{O}_v$-group subscheme $Z \to G_{\mathcal{O}_v}$ with reduced $F$-fibre, abstract character $\kappa$, and dual-number evaluation of $k \in \Gamma(Z,\top)$ mod $(p)$.
  3. `harmA` omits $\cO_c$-integrality (`integralClosure ℤ c.F`) and `RowInv`; `ThValTot`/`thGen` omit $x \in Dw.\mathrm{La}^{\mathsf{n}}$, faithfully flat extensions, $\mathfrak{M}_{\mathcal{L}}^2$-killed $M^2$-translates, and $M^{-\deg P}$ in `thExpr`.
  4. `NuGe` misses threshold $r_0 + Q'(\chi)/\mathsf{k}$; `IsGermN` references a nonexistent `(x_T, \mathrm{act}_T, e_T, w_{P,T})` tuple; `Transl`, `Germ`, `colVal` are undefined; fixed letters `a, u` used in (iv); `minorsP` signature differs from `L7`.
- **Exact fix**: Remove `\LeanRef` from statement; define `IsNab`, `harm_A`, `ThValTot`, `thGen`, `evI`, `NuGe`, `IsGermN`, `Transl`, `Germ`, `colVal`, `HTFSt`, and especially **torsion character datum** (`CharAt`) faithfully in ordinary mathematics with zero Lean tokens and zero fixed-letter clashes.

### 3. `res:P9.S8.R06c.L1` — **minor** (`DEVIATION`)
- **Lean evidence (`PROOF-READ`)**:
  - `Development/AbelianVarietyTheory/Proofs/RingsOfIntegers/HostFieldGaloisDegreeDiscrConjMovesPrimes.lean:26-55`, `Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/ConjEMemHostFIff.lean:54`, `Development/AutomorphicArithmetic/PrimeDiscriminants/SlopeTestRemainingChoices.lean:28-29`, `Formalism/LocalRingCardinality/DataHost.lean`.
- **Issues**: `(i)` states `[E:\Q] > 0` instead of `[E:\Q] = 4n` (`4 * D.R.ord`, where `n = |A|` is the frame rank of `D` in `P3.S4.R02`). Statement contains `D.\mathrm{host}.E`.
- **Exact fix**: Replace `[E:\Q] > 0` with `[E:\Q] = 4n` (noting `n = |A|` is the rank of `D` from `P3.S4.R02`, hence `> 0`) and remove `D.\mathrm{host}.E`.

### 4. `res:P9.S8.R06c.L2` — **major** (`DEVIATION` in statement; fabricated Case (a) proof)
- **Lean evidence (`PROOF-READ`)**:
  - `Development/AbelianVarietyTheory/Proofs/RingsOfIntegers/{HarmonicValueIntegralOfUnitDiscriminantStatement.lean:13-15, HarmonicValueIntegralOfUnitDiscriminant.lean:27-234, HarmonicValueBoundOfColumnProducts.lean:1-40, TotalDegreeLeOfMemFFV.lean:1-125}`.
- **Issues**:
  1. Statement restricts to $e \in \N_{>0}$, dropping $e = 0$ (`∀ e : ℕ`, where `nval V 0 z = 0` for $z \neq 0$ and $+\infty$ for $z=0$). Leaves Lean name `ChBound`.
  2. **Proof Case (a) (`char(V/m_V) = 0`, line 93) is completely false**: claims $K_V$ satisfies $\mathrm{IsRQ}(V, K_V)$ when $\Q \subseteq V$ (false whenever $V$ has transcendental residue/uniformiser like $\C[\![T]\!]$!) and cites `value_mem_idem` + `chartValJ` + `\cref{res:P9.S8.R06b}`. In Lean (`HarmonicValueIntegralOfUnitDiscriminant.lean:68-96, 207, 227`), Case $\Q \subseteq V$ is proved by `value_mem_rat` using `canonGauge_exists` (integral canonical gauge $h_0$ over $V$), `canonGauge_nabVal_baseChange`, and `canonGauge_independence_harmonic`, never `IsRQ` or `chartValJ`!
  3. Opening of proof iterates over `Ha_V` and tuples `PS_V(1,d)^n` instead of invoking `chBound_of_columns` (`totalDegree` finite Taylor truncation + `monomial_eq_boxSer`). Also `value_mem_idem` (`EigA.eigLift_core`) and `canonGauge_exists` / `canonGauge_independence_harmonic` hide genuine external arguments and must be recorded in `R1` (`Ledger`).
- **Exact fix**: Restore $e \in \N$ (handling $e=0$ explicitly); start proof with the `chBound_of_columns` reduction; rewrite Case (a) using `value_mem_rat` (integral canonical gauge over $V$ + gauge independence); update `R1` (`Ledger`) for external un-reconstructed subsystems (`canonGauge_exists`, `canonGauge_independence_harmonic`, `EigA.eigLift_core`).

### 5. `res:P9.S8.R06c.L3` — **blocker** (`WRONG`)
- **Lean evidence (`PROOF-READ`)**:
  - `Development/AbelianVarietyTheory/Proofs/RingsOfIntegers/{ExistsRamifiedEigenLiftsOfChartDirections.lean:19-300, HarmonicValueBoundIntegralChartRamified.lean:1-91}`, `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/PullbackSections/HolomorphicFamilies/EigRamLift.lean:90-233`.
- **Issues**:
  1. **Statement line 104 writes "Keep the hypotheses of \cref{res:P9.S8.R06c.L2}"**, importing $\operatorname{disc}(E) \in V^\times$, which directly contradicts $p \mid \operatorname{disc}(E)$ ($\mathsf{a} \ge 1$) and $p \notin V^\times$!
  2. Proof omits the `chBound_of_columns` reduction to column products and leaves out the exact integer-floor rounding step $\floor{\mathrm{DF}(\mathsf{w})/2} \le \mathrm{DF}(\mathsf{w})/2$ (`chBound_ramified`); slightly garbles the different valuation step $\sigma_\tau(\delta)^{[E:\Q]} \mid p^{\mathsf{a}}$ (`exists_delta`); and treats `eigLiftRam_core` (with `EigRamCore.beta_vanish`, `PlaceIdem`, `diffExp`) as a routine `\LeanRef`.
- **Exact fix**: Replace "Keep the hypotheses of `L2`" with the ambient chart setting of `D1`; sketch `exists_delta` ($\sigma_\tau(\delta)^{[E:\Q]} \mid p^{\mathsf{a}}$), `eigLiftRam_core` (`actP_mem` + `beta_vanish`), and `chBound_of_columns` + $\floor{\mathrm{DF}(\mathsf{w})/2}$ accurately; record un-reconstructed helpers (`EigRamCore.beta_vanish`, `PlaceIdem`, `diffExp`) in `R1` (`Ledger`).

### 6. `res:P9.S8.R06c.L4` — **major** (`DEVIATION` in statement & inaccurate proof in `(iii)`)
- **Lean evidence (`PROOF-READ`)**:
  - `Development/AbelianVarietyTheory/Proofs/RingsOfIntegers/{ExistsIntegralExponentialSimilitudeGauge.lean:1-351, ProdSymmetricTranslationUnitsEqKappaRatio.lean:1-548, DetJacobianFormalModuleMatrixEqConstMulUnit.lean:1-343, JacobianNonzeroSplittingOfProduct.lean:1-242, ConstantDvdTraceOfJacobianFiniteColength.lean:1-277, ConnectionValueLevelKappaMulPullback.lean:1-94}`.
- **Issues**:
  1. `(iv)` switches from general $(\mathcal{O}, *)$ to $\mathrm{Lt}_{\mathsf{n}}(\mathcal{D})$, $\sigma_\tau$, $\cO_E$ without hypothesis alignment, and passes an $\mathsf{n}$-block series to `nabValN` (conflicting with `D1(ii)`). `(iii)` unnecessarily carries `odd N` (`sum_shift_kerM_mul` only needs $1 \le N$).
  2. Proof of `(iii)` (line 176) falsely describes `sum_tower` as *"via Galois conjugates over the étale splitting locus"* and falsely describes $\theta$ in `C_dvd_trace_of_jacobian` as *"evaluating power series at a finite free $V$-basis over $\varphi_{\mathcal{P}}(\mathcal{R})$"* (`θ : PS_{\mathcal{R}}(\mathsf{n},\mathsf{d}) \to \mathcal{R}` sends extra $X_i \mapsto X_i$ and coefficients $c \mapsto \varphi_{\mathcal{P}}(c)$, applying diagonal-trace duality `exists_trace_eq_form_mul_diagonal`, while `sum_tower` sums distinct algebra automorphisms over the domain tower $\mathcal{R} \xrightarrow{\varphi_{\mathcal{P}}} \mathcal{R} \xrightarrow{\varphi_{\mathcal{Q}}} \mathcal{R}$). Also cites non-routine trace/descent theorems via `\LeanRef`.
- **Exact fix**: Generalise `(iv)` cleanly to arbitrary $(\mathcal{O},*)$, finite type set `Ty`, multiplicities $\mathsf{r}_\tau$, homomorphisms $\sigma_\tau \colon \mathcal{O} \to K_V$ (matching `nabValN_kappa_mul_pullM`); decouple odd-$N$ from `(iii)`; rewrite `(iii)`'s proof faithfully and attribute the external trace-duality/descent subsystems (`ExistsTraceEqFormMulDiagonal`, `InvariantsAndTraceFiniteFreeDomainEndomorphisms`, etc.) in `R1` (`Ledger`).

### 7. `res:P9.S8.R06c.L5` — **blocker** (`WRONG`)
- **Lean evidence (`PROOF-READ`)**:
  - `Development/AbelianVarietyTheory/Proofs/RingsOfIntegers/{SumHarmonicValuesFormalKernelSimilitude.lean:1-365, SplitKernelFormalGroupOfRationalTorsion.lean:1-493, ExistsTranslateUnitSymmetricFormalGroupPoint.lean:1-649}`, and `*Statement.lean` files.
- **Issues**:
  1. Compatibility hypothesis at $\mathcal{Q}$-killed $\mathsf{u} \in W_1$ was weakened from **section scaling $G_{\mathsf{u},\mathsf{b}} = \mathsf{r}_{\mathsf{b}} F_{\mathsf{b}}$** to mere $\nabla$-value scaling, which does not prove `GermIs` scaling in `sum_hv_formal_kernel:272`.
  2. `W_1` is called a "finite group" (Lean has finite set `J`); uses undefined `FormPt_C` and Lean tokens.
  3. Proof line 217 invents a nonexistent "$V$-adic limit of products of single-variable series $\mathsf{f}_{\mathsf{b}}$" (`ChBound` applies directly to $g \in \mathrm{PS}_V(\mathsf{n},\mathsf{d})$). Also `splitKer_of_allRat` and `exists_trUnit` are cited as routine `\LeanRef`s despite hiding substantial real arguments (`exists_completion`, `mem_range_of_dense`, `model_unit`, `LinkEps.linkEps`, `germ_symmetricTranslate_fibre_eq_model`, `regular_section_integral_germ_unique_scale`).
- **Exact fix**: Restore exact section-scaling hypothesis $G_{\mathsf{u},\mathsf{b}} = \mathsf{r}_{\mathsf{b}} F_{\mathsf{b}}$; replace `W_1` "finite group" with "finite set"; replace line 217's fabricated splitting with direct application of the corrected `D1(iii)` bound to $g \in \mathrm{PS}_V(\mathsf{n},\mathsf{d})$; sketch `splitKer_of_allRat` and `model_unit` accurately and list external bridge theorems in `R1` (`Ledger`).

### 8. `res:P9.S8.R06c.L6` — **blocker** (`WRONG`)
- **Lean evidence (`PROOF-READ`)**:
  - `Development/AbelianVarietyTheory/Proofs/JetHarmonics/{ExistsCharactersBoundedMinorsOfHodgeTateChartBou.lean:241-344, ExistsIntegralTypesAndDirections.lean:72-154, IsUnitIffNotIsUnitOfCoprime.lean:26-38, CharAtOfMultiplicativeSeries.lean:167-438}`.
- **Issues**:
  1. Missing hypothesis that $\mathcal{O}_v$ (via an underlying valuation subring $O \subseteq F$ representing $0 \le v(z)$) is **$(g)$-adically complete**.
  2. Says "each **row** $\mathsf{y}(\cdot,\mathsf{b})$" instead of **column** ($\mathsf{b} \in \{1,\dots,\mathsf{n}_1\}$).
  3. Relies on wrong `CharAt` definition from `D2(iv)` and fixes letters `a, u` inside `CharAt`.
  4. **Proof Step 1 (line 239) makes a false mathematical deduction**: derives $(g)$-adic completeness of $\mathcal{O}_v$ from $\bigcap_{\mathsf{k}} g^{\mathsf{k}}\mathcal{O}_v = 0$ via `isAdicComplete_ov_of_range` (which actually requires `IsAdicComplete (Ideal.span {(g)}) O` as input!). Also Step 4 (`charAt_of_series`) is non-routine and uses `exists_connected_part` / finite flat torsion scheme extraction.
- **Exact fix**: Add explicit hypothesis that $(F, v)$ admits a $(g)$-adically complete valuation subring $O$ representing $\{z \in F : v(z) \ge 0\}$ (so `isAdicComplete_ov_of_range` genuinely transfers $(g)$-adic completeness to $\mathcal{O}_v$); fix "row" $\to$ "column"; rewrite Step 4 to match the actual finite-flat-scheme `CharAt` definition (`D2(iv)`) and record `charAt_of_series` / `exists_connected_part` in `R1` (`Ledger`).

### 9. `res:P9.S8.R06c.L7` — **major** (`WRONG`)
- **Lean evidence (`PROOF-READ`)**:
  - `Development/AbelianVarietyTheory/Proofs/JetHarmonics/{DepthBoundFromCharactersPointDatum.lean:28-167, ValLeOfMemSpan.lean:1-426, ExistsEigenColumn.lean:1-248}`, `Development/AbelianVarietyTheory/Definitions/Jets/ColValMonomial.lean:52-84`.
- **Issues**:
  1. Missing hypotheses required by `depth_bound_of_chars`: $(g)$-adic completeness of $\mathcal{O}_v$, `TateIso` on `P.A.A`, and $0 \le M_0$ (`Pt1.Red`).
  2. Statement uses fixed letter `b` ($b_1,\dots,b_{\mathsf{r}}$); Step 3 uses `p` (`\alpha_{\mathrm{lead}}(p)!`) colliding with prime notation; uses undefined `Fam`, `Transl`, `Germ`, `y_pt.colVal` and inconsistent `minorsP(F,col,m)`.
  3. Cites deep external theorems `exists_eigen_column` and `exists_jet_column` (`ExactTerm.main`, `EigGermSt`, `JetsSt`, `PullGermSt`, `GermExSt`, `GermValSt`) as routine `\LeanRef`s.
- **Exact fix**: Add $(g)$-adic completeness, `TateIso`, and $M_0 \ge 0$; allow arbitrary $S \subseteq \{1,\dots,\mathsf{n}\}$ (matching `depth_bound_of_chars`); rename $b_{\mathsf{j}} \to \mathsf{v}_{\mathsf{j}}$, $r_1, r_2 \to \mathsf{r}_1, \mathsf{r}_2$, dummy $p \to \lambda$; keep exact `val_eigen_columns` and `val_unit_columns` proofs cleanly on the page and record the deep column-existence engines in `R1` (`Ledger`).

### 10. `res:P9.S8.R06c.L8` — **major** (`WRONG`)
- **Lean evidence (`PROOF-READ`)**:
  - `Development/AbelianVarietyTheory/Definitions/Jets/JetsOnCopiesCompatibleFrames.lean:551-604` (`LemmaBT`), `Development/AbelianVarietyTheory/Proofs/JetHarmonics/{DepthBelowOneOfHodgeTateChartForm.lean:24-27, IsUnitIffNotIsUnitOfCoprime.lean:50-140, IntegralChartColumnsToTupleHarmonicValues.lean:88-183}`.
- **Issues**: Incomplete statement omitting essential hypotheses (`y.IsAlg`, $(g)$-adically complete valuation subring $O \subseteq F$, `Odd g`, `Odd g'`, `TateIso`, power-uniformisation equivariance hypotheses, $\mathsf{n}_1+\mathsf{n}_2 \ge 1$, exact range constraints on $\mathsf{m}(\tau,s)$) and most conclusions (`NuGe`, `PullAl`, `w'.IsGen`, `ζ' ≠ 0`, `FinOrd`, `QkToAkU`, `x' ≫ pA.pr i ≫ P.oA.act π = 1`, `PhiRel`, `Fam.IsSmul`, `ExpandsG`, `IsGermN`); leaves Lean tokens (`LemmaBT`, `HTFSt`, `FrTrunc`, `TorsionIso`, `IsGermN`).
- **Exact fix**: Write out the full, exact statement of `LemmaBT` in clean mathematical notation matching `JetsOnCopiesCompatibleFrames.lean:551-604` (keeping $M_0 \in \R$ arbitrary via $\max(M_0, 0)$ in the proof); record `integralChart_columns_to_tuple_harmonicValues` and `Transfer.value_eq` accurately (with external copy-transfer engines in `R1`).

### 11. `res:P9.S8.R06c` — **major** (`DEVIATION`)
- **Lean evidence (`PROOF-READ`)**:
  - (a) `Development/AbelianVarietyTheory/Proofs/RingsOfIntegers/HarmonicValuationLowerBoundHostFieldAllPlaces.lean:36-70` (`chBound_host`).
  - (b) `Development/AbelianVarietyTheory/Proofs/RingsOfIntegers/{SumHvPrimaryKernelStatement.lean:11-13, SumHvPrimaryKernel.lean:221-303}` (`sum_hv_primary_kernel_alt`, `sum_hv_primary_kernel`).
  - (c) `Development/AbelianVarietyTheory/Proofs/JetHarmonics/{ThetaGeneratorsLeastValueOverLevelPrime.lean:57-303, ValueTranslatePullbackEqGeneratorStatement.lean:19-24, HarmonicValueTranslateEqUnitMulNormaliserThetaVa.lean:62-131}` (`least_value_le`).
  - (d) `Development/AbelianVarietyTheory/Proofs/JetHarmonics/DepthBelowOneOfHodgeTateChartForm.lean:24-27` (`lemmaBT_of_hodgeTate_chart`).
- **Issues**:
  1. Fixed letter `b` ($b_1,\dots,b_{\mathsf{r}}$) in `(c)` and subscript `\mathfrak{M}_b`; `\eps_{\mathsf{b}}` in `(b)`.
  2. Undefined `\operatorname{Sec}_N`; `(b)` uses `FFV`/`Good3`, `(d)` cross-references incomplete `L8`; Lean tokens throughout `(a)`–`(d)`.
  3. Proof of `(c)` line 356 omits that `exists_algClosed_valuedField_over_completeDVR` supplies the $(g)$-adically complete valuation subring $O$ needed by `(d)`, line 364 misnames degeneration copy data as $(\theta, \theta_\alpha,\dots)$ suggesting theta sections instead of single-level degeneration families, and line 368 says *"Dividing by $\mathsf{u}_e$"* in additive valuation (where one drops $v(\mathsf{u}_e) \ge 0$ to obtain $v(\dots) \le \rho_0$).
- **Exact fix**: Replace fixed-letter clashes and Lean tokens across `(a)`–`(d)`; state `(d)` cleanly via the repaired `L8`; clarify `exists_algClosed_valuedField_over_completeDVR`, degeneration copy families, and the additive-valuation step $v(\mathsf{u}_e)\ge 0$ in `(c)`; move un-reconstructed deep bridge theorems (`exists_algClosed_valuedField_over_completeDVR`, `nonempty_tateIsometry_integralFramedPoint_chart`, `exists_productData_copies_trivialisation_valuation`, `harmonicValue_translate`, `rel_of_moves`, `reachedSection_regular_on_integralModel`) cleanly into `R1` (`Ledger`).

### 12. `res:P9.S8.R06c.R1` — **minor**
- **Issues**: Carries `\Origin{F}` on a `remark`; omits multiple un-reconstructed external subsystems that were previously hidden inside `\LeanRef{...}` calls in `L2`–`L8` and `(c)`.
- **Exact fix**: Remove `\Origin{F}` from the `Ledger` remark and list every un-reconstructed external real-argument subsystem cleanly, restricting `(formalized as \LeanRef{...})` strictly to verified routine verifications and syncing `P9_S8_d.evidence.md` §5–§6.
