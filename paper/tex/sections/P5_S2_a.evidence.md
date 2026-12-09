# Evidence for P5_S2_a (Part V, Section 2, chunk 1 of 2: Fock norms, hook products, integral Weyl modules, branching)

Writer of chunk `P5_S2_a`.
Units covered in file order (`blueprint/results_part5.jsonl`, 16 units):
`P5.S2.R01`, `P5.S2.R02`, `P5.S2.R03`, `P5.S2.R04`, `P5.S2.R05` (with writer helper `P5.S2.R05.L1`), `P5.S2.R06`, `P5.S2.R07`, `P5.S2.R08`, `P5.S2.R08a`, `P5.S2.R09`, `P5.S2.R10`, `P5.S2.R11`, `P5.S2.R12`, `P5.S2.R13`, `P5.S2.R14`, `P5.S2.R15` (with writer remark `P5.S2.R15.rem`).

Marks: **PROOF-READ** = the Lean statement and proof body were read; **STATEMENT-READ** = the Lean statement or definition was read (without unfolding every deeper proof dependency); **INFERRED** = inferred from surrounding files/mathematics rather than directly read in Lean.

Build command:
`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P5_S2_a.tex" --name P5_S2_a`
Result: **OK, 22 pages** (planned 17.8; limit 28), **0 undefined control sequences**, **0 multiply defined labels**, **0 overfull boxes > 10pt** (max 0pt), **9 undefined references** (all external to other sections/appendices: `res:A.6.7`, `res:P3.S4.R02`, `res:P2.S4.R01b`, `res:P3.S4.R01`, `res:A.4.4`, and four occurrences of `res:A.8.5`).

---

## General notes & conventions

- **Polynomial Fock-form convention vs Part III.** Both `Formalism.E.fock` (`Formalism/FockGram/StatementFock.lean:9-11`, **PROOF-READ**) and `Formalism.REAL.fockF` (`Formalism/RealPlaceAnalysis/FockPairGl.lean:9-11`, **PROOF-READ**) compute $\sum_m f.coeff\ m \cdot \overline{g.coeff\ m} \cdot m!$, which is $\C$-linear in the first variable and conjugate-linear in the second variable — opposite to the convention fixed in Part III for Hilbert-space inner products. Stated explicitly in the section conventions (`P5_S2_a.tex` line 11).
- **1-based vs 0-based indexing.** Lean uses `Fin k` / `Fin l` / `Fin N` (`0`-based) and `Nat` truncated subtraction. All formulas in the paper are converted consistently to `1`-based indexing (`1 \le i \le \ell`, etc.), with explicit boundary conditions replacing Lean's truncated-subtraction and division/log totality defaults (e.g. $\log 0 = 0$ is noted explicitly where needed for $\varphi(0)=0$).
- **Fixed-letter compliance (C.1 / W6).** Fixed global letters (`x`, `\varepsilon`, `b`, `a`, `m`, `k`, `t`, `n`, `f`, `r`, `o`, `q`, `d`, `u`, `u_0`, `j`) are avoided for newly introduced local mathematical objects across `R01`–`R15`, using `\mathsf N`, `\mathsf M`, `\mathsf p`, `\mathsf q`, `\mathsf w`, `\mathsf n`, `\mathsf j`, `\mathsf r`, `\mathsf a_{\mathrm{top}}`, `\xi`, `\eta`, `\zeta`, `\omega_\gamma`, `\beta_i`, `\tilde e_l`, etc. Notice `R07`~(b) and `R09` legitimately instantiate or mirror the global rank/parameter letters (`k, m, t, r, n_V, a, \rd, b', S, \eta, u_\rho, v_\rho, \mathbf b, \mathbf e`).

---

## Unit-by-unit audit

### P5.S2.R01 Definition: Fock form, polarisation operators, hook product (`Origin F`, `Ready B`)
- **Lean read (definitions, all fields/bodies read):**
  - `Formalism.E.fock` (`Formalism/FockGram/StatementFock.lean:9-11`) — **PROOF-READ**
  - `Formalism.A.mfact` (`Formalism/SmithDeterminants/StatementGram.lean:10-11`, sig verified) — **STATEMENT-READ**
  - `GlobalTheory.MinorNorm.pol`, `minor`, `del` (`Development/AbelianVarietyTheory/Proofs/FoundationProofs/PolarisationOperatorApplyVariable.lean:76-77, 721-725`) — **PROOF-READ**
  - `GlobalTheory.IndefiniteRowSideFullHecke.CornerMinors.topMinor`, `bottomMinor`, `delTop`, `delBottom` (`Development/AbelianVarietyTheory/BlockTheory/TorsionBlocks/BottomMinor.lean:1-89`) — **PROOF-READ**
  - `Formalism.LatticeIndexTer.hookProd` (`Formalism/LogFactorialIndices/StatementSize.lean:35-37`) — **PROOF-READ**
  - `GlobalTheory.IndefiniteRowSideFullHecke.TwistedLevelValues.hookOf` (`TwistedLevelValues.lean:34-36`, sig verified) — **STATEMENT-READ**
  - `Formalism.IndefR.Datum.minorPlus`, `minorMinus`, `deltaAt`, `delta` (`Formalism/LocalToGlobal/IndefiniteReal/LocalNewformFunction.lean:290-305`) — **PROOF-READ**
- **Disagreements / subtleties vs sketch:**
  - `minorMinus` (`LocalNewformFunction.lean:296-297`) takes rows `\mathsf p+\beta` (`1\le\beta\le s`) and the last `s` columns `\mathsf N-s+\gamma` (`1\le\gamma\le s`), transposed relative to `minorPlus` (`\beta,\gamma`); this matches `(c,r)\mapsto (\tau,\mathsf p+r,c)` turning `bottomMinor` into `minorMinus`.
  - When `s > \min(\mathsf M,\mathsf N)` in `M^+_\tau(s)` or `\mathsf p+s > \mathsf M` or `s > \mathsf N` in `M^-_\tau(\mathsf p,s)`, Lean evaluates matrix entries via `varF` (which returns `0` out of bounds and uses truncated subtraction `\mathsf N-s=0`), forcing an entire out-of-bounds row/column to vanish so the determinant is `0`; hence the printed piecewise definition is exact for all `(\mathsf p,s)`.
  - Lean's `hookProd` takes a `YoungDiagram`; when applied to a non-increasing tuple `\alpha\in\N^\ell` (`hookOf` / sorted `ofRowLens`), unsorted tuples are first sorted non-increasingly (`R01`~(c)).
- **Deps:** `[]`.

### P5.S2.R02 Lemma: Elementary properties of the Fock form (`Origin F`, `Ready B`)
- **Lean read:**
  - `GlobalTheory.MinorNorm.fock_X_mul`, `fock_prod_mul` (`PolarisationOperatorApplyVariable.lean:462-489`, plus `iterD` / `deriv_prod`) — **PROOF-READ**
  - `GlobalTheory.JointHarm.fock_rename_mul` (`JointHarmonicOfHookNorm.lean:101-114`, sig verified) — **STATEMENT-READ**
  - `GlobalTheory.LowRowFock.fock_prod_of_supported` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/FockFormMinorProductEqProdHookProducts.lean:41-55`) — **PROOF-READ**
- **Notes / disagreements:** `fock_rename_mul` is printed as part (ii) with two injective disjoint-image maps `\iota_1,\iota_2`, from which both injective renaming invariance (`\Sigma_2=\emptyset`) and finite disjoint-support multiplicativity (`fock_prod_of_supported`) are derived. No disagreements.
- **Deps:** `["P5.S2.R01"]`.

### P5.S2.R03 Proposition: Capelli's identity (`Origin C`, `Ready B`)
- **Lean read:**
  - `GlobalTheory.MinorNorm.capelli_hw`, `capelli_step`, `sum_pol_det` (`PolarisationOperatorApplyVariable.lean:106-327`) — **PROOF-READ**
  - `PI.HookSteps.Cap.capelli_determinant_identity` (`CapelliOps.lean:125-127`) — **STATEMENT-READ**
  - `PI.HookSteps.DetDetId`, `PI.HookSteps.polE`, `detD` (`Formalism/PeriodIntegrals/UnitaryGroupMassFormula/HookLengthBound/DetShiftNormOf.lean:31-47`) — **PROOF-READ**
- **Disagreements / subtleties vs sketch:**
  - The sketch writes `(N-i)\delta_{ij}` (ambiguous row vs column indexing). In `DetDetId` (with `0`-based shift `(u-j)` where `u=N-1`, ordered `j=0,\dots,N-1`) and `capelli_hw` (`k-(t+1)` in factor `t`), the `1`-based column shift in factor `s` is `(\mathsf N-s)\,\delta_{\sigma(s),s}`.
  - Note on generality: Lean's `capelli_hw` (`PolarisationOperatorApplyVariable.lean:311-327`) proves part (b) directly in any commutative `\C`-algebra with arbitrary derivations `d_{\gamma\beta}` satisfying `d_{\gamma\beta}(X_{\delta\epsilon})=\delta_{\gamma\delta}\delta_{\beta\epsilon}` (not requiring `[d_{\gamma\beta},d_{\delta\epsilon}]=0`). Following the unit's `[Origin C | Mode cite]` tag (`\cref{res:A.6.7}`), the proof in the paper deduces (b) cleanly from (a) for polynomial partial derivatives `\partial/\partial z_w`, which is sufficient for all uses (`R04`).
- **Deps:** `["A.6.7"]`.

### P5.S2.R04 Lemma: Norm recursion for highest-weight vectors (`Origin F`, `Ready B`)
- **Lean read:**
  - `GlobalTheory.MinorNorm.fock_det_mul` (`PolarisationOperatorApplyVariable.lean:490-520`) — **PROOF-READ**
  - `GlobalTheory.MinorNorm.det_X_ne_zero` (`PolarisationOperatorApplyVariable.lean:521-541`) — **PROOF-READ**
  - `GlobalTheory.MinorNorm.fock_del` (`PolarisationOperatorApplyVariable.lean:779-815`) — **PROOF-READ** (listed in `lean_roots` of `R04`, belongs primarily to `R05`; recorded there too).
- **Disagreements:** None. Proof follows `det_X_ne_zero` + `fock_det_mul` directly.
- **Deps:** `["P5.S2.R02", "P5.S2.R03"]`.

### P5.S2.R05 Theorem: Fock norm of a product of corner minors (`Origin F`, `Ready A`) + Writer Lemma P5.S2.R05.L1
- **Lean read:**
  - `GlobalTheory.MinorNorm.hookNorm`, `hookNormBottom` (`PolarisationOperatorApplyVariable.lean:816-849`) — **PROOF-READ**
  - `GlobalTheory.MinorNorm.fock_del`, `partition_induction`, `del_addCol`, `pol_del`, `hookProd_addCol` (`PolarisationOperatorApplyVariable.lean:552-815`) — **PROOF-READ**
  - Writer helper `P5.S2.R05.L1` (Frobenius hook-product identity): `GlobalTheory.LiftSizeCompare.hookProd_mul` (`Development/AbelianVarietyTheory/Proofs/FoundationProofs/HookREqHookProd.lean:93-106`, **PROOF-READ**) and `Formalism.MainNotions.DIV.HookProducts.hookProd_mul_prod` (`Formalism/SharpRestriction/Divisibility/HookProducts/HookProd.lean:180-195`, **PROOF-READ**; `E_mul_D`, `hookProd_eq_E` also read).
- **Notes / disagreements:**
  - Adding the standalone writer lemma `\cref{res:P5.S2.R05.L1}` before `R05` aligns the induction in `hookProd_addCol` (which uses the rational Frobenius product `H'(\alpha)` in `PolarisationOperatorApplyVariable.lean`) with the combinatorial Young-diagram definition `hookProd` (`H(\alpha)`) and feeds both `R05` and `R06`~(b). Notice the formalization proves `hookNormBottom` via `(\mathrm{Fin.castLE}\ h\ r).\mathrm{rev}`, multiplying `\Delta_s(v)` by `\operatorname{sgn}(\tau_s)` with `\tau_s(\gamma)=s+1-\gamma` (`P5_S2_a.tex` line 166).
- **Deps:** `["P5.S2.R04"]`.

### P5.S2.R06 Corollary: Minor products at all places; Frobenius form (`Origin F`, `Ready A`)
- **Lean read:**
  - `GlobalTheory.T.fockForm_minorProduct_eq_prod_hookProducts` (`FockFormMinorProductEqProdHookProductsStatement.lean:10-12`, sig) — **STATEMENT-READ**
  - `GlobalTheory.LowRowFock.fock_delta`, `fock_deltaAt`, `deltaAt_eq`, `embTop_ne_embBot` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/FockFormMinorProductEqProdHookProducts.lean:111-204`) — **PROOF-READ**
  - `GlobalTheory.LiftSizeCompare.hookProd_mul` (`HookREqHookProd.lean:93-106`) — **PROOF-READ**
  - `GlobalTheory.HookDiagram.hookOf_pos_log` (`HookProductPosLogEq.lean:65-124`) — **PROOF-READ**
  - `Formalism.BasicNotions.DV.logHook` (`Formalism/LocalRingCardinality/KernelPlaceMeanBound.lean:9-12`) — **PROOF-READ**
- **Disagreements / extra or unused `deps`:**
  - The sketch uses `0`-based `(a_i + p - 1 - i)!` alongside `Real.Gamma (a_i + p - i)`; since `\Gamma(n+1) = n!`, in `1`-based indexing both formulas consistently use `(\alpha_i + \ell - i)! = \Gamma(\alpha_i + \ell - i + 1)` (verified against `DV.logHook` in `KernelPlaceMeanBound.lean:9-12`, which has `Real.log (Real.Gamma (a i + (n - 1 - i : ℕ) + 1))` = `\log\Gamma(a_i + n - i)` in `0`-based, i.e.\ `\log\Gamma(\alpha_i + \ell - i + 1)` in `1`-based).
  - Blueprint `deps` lists `P3.S4.R02`; in fact `P3.S4.R02` (`D7`) enters only because Lean parameterises `FVar D` and `\mathcal T_0 = D.\mathrm{what}_2.\mathrm{Tau}` over `D : D7`. The mathematical statement requires only a finite set `\mathcal T_0` (noted as valid for `D7` too).
- **Deps:** `["P5.S2.R02", "P5.S2.R04", "P5.S2.R05", "P5.S2.R05.L1"]` (plus `P3.S4.R02` for the Lean `D7` specialisation).

### P5.S2.R07 Lemma: Factorials against hooks (`Origin F`, `Ready A`)
- **Lean read:**
  - `Formalism.DivisionValues.young_diagram_hook` (`YoungDiagramHook.lean:386-423`) — **PROOF-READ**
  - `Formalism.DivisionValues.RowsHook` (`TheoremDivIneqRows.lean:52-55`) — **PROOF-READ**
  - `Formalism.MainNotions.DIV.HookProducts.hookProd_mul_prod` (`HookProd.lean:180-195`) — **PROOF-READ**
  - `Formalism.L2.DIV.NumDatum.hookLower_of` & `apDiag_rowLens` (`Formalism/LocalToGlobal/Divisibility/NumbersLemmas.lean:516-542`) — **PROOF-READ**
  - `Formalism.L2.DIV.NumTieH.logHook_eq` (`Formalism/LocalToGlobal/Divisibility/RecBridgeNum.lean:150-202`) — **PROOF-READ**
  - `Formalism.BasicNotions.DV.eQ`, `sigPar`, `aPlusQ`, `aPlus`, `logHook` (`DataKap.lean:13-29`; `KernelPlaceMeanBound.lean:9-12`) — **PROOF-READ**
- **Disagreements / deps notes:**
  - Lean splits the general Young-diagram bound (`young_diagram_hook`, depending on nothing!) from its specialisation to the shifted point parameters (`hookLower_of` / `logHook_eq` using `P3.S4.R01`, `P3.S4.R02`, `P2.S4.R01b`). Both are stated clearly in (a) and (b). Extra blueprint `deps` (`P1.S5.R09`, `P2.S4.R01a`, `P3.S4.R03`) appear only via the ambient point/numbers record in `NumTieH`, not in the proof of `R07`.
- **Deps:** `["P5.S2.R06", "P2.S4.R01b", "P3.S4.R01", "P3.S4.R02"]`.

### P5.S2.R08 Lemma: Row comparison: $\varphi$ against factorials (`Origin F`, `Ready C`)
- **Lean read:**
  - `Formalism.DivisionValues.young_diagram_factorial`, `young_diagram_period`, `W8.pair_abs`, `phRows_blk`, `telescope`, `telescope'` (`YoungDiagramHook.lean:1-376`) — **PROOF-READ**
  - `Formalism.DivisionValues.IsRowsOff`, `IsRowsTop`, `RowsFactorial`, `RowsPeriod` (`TheoremDivIneqRows.lean:17-51`) — **PROOF-READ**
  - `Formalism.LatticeIndexTer.ph`, `Interlaced` (`Formalism/LogFactorialIndices/StatementSize.lean:7-20`) — **PROOF-READ**
  - `GlobalTheory.SepReal.Interlaced` (`ProjExists.lean:34-38`, sig verified) — **STATEMENT-READ** (unrelated `Interlaced` on boolean-signed eigenvalues; not part of `R08`).
- **Disagreements:** None mathematically. Note that in `IsRowsOff` vs `IsRowsTop`, `c` and `c'` swap which tuple has length `\mathsf n+1` vs `\mathsf n`: `IsRowsOff n` uses `c : Fin (n+1)` and `c' : Fin n`, whereas `IsRowsTop n` uses `c : Fin n` and `c' : Fin (n+1)`. Note also the hypothesis `\mathrm{Bl} \le A` is used explicitly for each `y \in \mathrm{blk}`.
- **Deps:** `[]` (confirms NO-DEPS tag).

#### STATEMENT PASS for P5.S2.R08 (`Ready C`)
| Lean predicate / field | Mathematical meaning in printed statement |
|---|---|
| `Formalism.LatticeIndexTer.ph u` | $\varphi(y)=y\log y-y$ for $y>0$, $\varphi(0)=0$ (convention $\log 0=0$) |
| `La = Real.log A`, `1 \le La`, `w + S \le A`, `Bl \le A` | $L_A=\log A\ge1$, $\mathsf w+S\le A$, $\mathrm{Bl}\le A$ |
| `logFactRows ap \le fa` | $\sum_{y\in\mathfrak a}\log(y!)\le F$ |
| `Interlaced n c c' S` | $0\le c_i\le S$ ($1\le i\le \mathsf n+1$) and $c_{i+1}\le c'_i\le c_i$ ($1\le i\le \mathsf n$) |
| `IsRowsOff n w S Bl sh \nu ap` | Existent tuples $c\in\N^{\mathsf n+1}$, $c'\in\N^{\mathsf n}$, $y'\in\N^{\mathsf n}$ (interlaced $c,c'$ in $[0,S]$), $\abs{y'_i-(\mathsf w+c'_i)}\le\mathrm{sh}$, multisets $\mathrm{blk},\mathrm{sm}$ with $\sum\mathrm{blk}\le\mathrm{Bl}$, $\nu=\{\!\{\mathsf w+c_i\}\!\}+\mathrm{blk}$, $\mathfrak a=\{\!\{y'_i\}\!\}+\mathrm{sm}$ |
| `IsRowsTop n aT w S Bl sh \nu ap` | $\mathsf a_{\mathrm{top}}+\mathsf w\le A$, tuples $c'\in\N^{\mathsf n+1}$, $c\in\N^{\mathsf n}$, $y'\in\N^{\mathsf n+1}$ (interlaced $c',c$ in $[0,S]$), $y_0\in\N$ with $y_0\le\mathsf w$, $\abs{y'_i-(\mathsf w+c'_i)}\le\mathrm{sh}$, $\sum\mathrm{blk}\le\mathrm{Bl}$, $\nu=\{\!\{\mathsf a_{\mathrm{top}}+\mathsf w,y_0\}\!\}+\{\!\{\mathsf w+c_i\}\!\}+\mathrm{blk}$, $\mathfrak a=\{\!\{y'_i\}\!\}+\mathrm{sm}$ |
| `RowsFactorial` + `RowsPeriod` | Conclusions for $\sum_{y\in\nu}\varphi(y)-F$ and $\sum_{y\in\nu}y$ in both configurations (a) and (b) |
No Lean identifier remains in the printed statement.

### P5.S2.R08a Proposition: Finiteness of class sets; mass is well defined and positive (`Origin C`, `Ready B`)
- **Lean read:**
  - `Formalism.HermitianLatticesTheory.MassBasic` (`StatementMass.lean:56-66`) — **PROOF-READ** (all definitions unfolded in `StatementLat.lean:1-120`: `isom`, `gmap`, `hcompl`, `loc`, `SameGenus`)
  - `Formalism.ThetaLiftIndependence.IsClassReps`, `autL` (`ThetaLiftIndependence/Statement.lean:139-142` and context 1-301) — **PROOF-READ**
  - `Formalism.HermitianLattices.Ext.L3.StabilizerLattices.exists_classReps` (`ExistsClassReps.lean:39-42`, sig) — **STATEMENT-READ**
  - `Formalism.HermitianLattices.Ext.L3.RankOne.mass_eq_sum` (`IsClassRepsMap.lean:16-24`, sig) — **STATEMENT-READ**
  - `Formalism.HermitianLatticesTheory.shortVectors` (`ShortVectors.lean:36-81`, sig) & `classSetFinite_core` (`ClassSetAssembly.lean:708-745`, sig) — **STATEMENT-READ**
- **Notes / disagreements:** `StatementLat.lean` defines the localisations in `SameGenus` using multiplicative set `hcompl \fp = \{\zeta\in\cO_\mathbb K:\zeta\notin\fp \text{ and }\forall c\in\cO_\mathbb K,\ c=\bar\zeta\implies c\notin\fp\}` (inverting `\fp\cup\bar\fp`-coprime scalars so `\bar S_\fp = S_\fp` holds cleanly). This exact definition is unfolded in `P5_S2_a.tex` (`S_\fp` and `M_\fp^\ast`). Cited as \cref{res:A.4.4} (Borel 1963) + discreteness of `\operatorname{Tr}_{\mathbb K/\Q}(h(\xi,\xi))`.
- **Deps:** `["A.4.4"]`.

### P5.S2.R09 Proposition: Lift-by-lift comparison of $\sum\varphi(\nu)$ with $\log H$ (`Origin F`, `Ready B`)
- **Lean read:**
  - `Formalism.DivisionValues.RowsStepEOrigin`, `RowsStepEShift`, `RowsOriginOff`, `RowsOriginTop`, `originRow`, `originBig` (`Formalism/QuotientMetricDivisors/TheoremDivIneqRowsShift.lean:1-234`) — **PROOF-READ**
  - `Formalism.DivisionValues.RowsStepE` (`TheoremDivIneqRows.lean:56-81`) — **PROOF-READ**
  - `Formalism.DivisionValues.young_diagram_step` (`YoungDiagramHook.lean:492-549`) — **PROOF-READ**
  - `Formalism.DivisionValues.young_diagram_step_shift`, `RowsOrigin.origin_rewrite`, `origin_interlace`, `off_core`, `top_core`, `young_diagram_origin_off`, `young_diagram_origin_top`, `young_diagram_step_origin` (`YoungDiagramTopExact.lean:10-296`) — **PROOF-READ**
  - `Formalism.DivisionValues.rowsStepEOrigin` (`FinalW.lean:29-30`, sig) — **STATEMENT-READ**
  - `Formalism.L2.Top4Wire2.wire4F_alt` (`Development/AutomorphicArithmetic/.../Wire4F.lean:26-97`) — **PROOF-READ** (identified as a FALSE blueprint root — see below).
- **CRITICAL Root Resolution Correction & Disagreements with Sketch:**
  1. **First blueprint root `Formalism.L2.Top4Wire2.wire4F_alt` is misindexed.** Reading `Wire4F.lean:26-97` establishes that `wire4F_alt` is a Part XIV global assembly lemma assembling `SizeData2` / `D7` / theta-lift inequalities (`\text{dom} > 100`), NOT the combinatorial row step `R09`. ALL of the extraneous `deps` listed in the blueprint for `R09` (`P1.S2.R01`, `P3.S1.R01`, `P3.S4.R05`..`R21`, `P4.S4.R00a`, `P5.S2.R08a`, `A.8.5`, plus the blueprint note's bundle list `P5.S2.R10`, `P13.S1.R03`, etc.) come from `wire4F_alt`, not from `R09`. The true main root of `R09` is **`Formalism.DivisionValues.rowsStepEOrigin`** (`= Formalism.DivisionValues.young_diagram_step_origin : RowsStepEOrigin`), which depends mathematically ONLY on **`P5.S2.R08`** (together with **`P5.S2.R07`** when instantiated with `F_{j,\rho}=\log H_{j,\rho}`). Therefore `wire4F_alt` is omitted from `\Lean{...}` of `R09` (it belongs to Part XIV).
  2. **Index shift in sketch vs Lean.** The sketch writes `1 - 2(i+1)` in `originRow`/`originBig` without clearly distinguishing `0`-based from `1`-based `i`. In `TheoremDivIneqRowsShift.lean:152-153`, Lean passes `((i : ℕ) + 1)` into `originRow` and `originBig`, which means the `1`-based formula literally uses `1 - 2i` for `1 \le i \le \mathsf n+2` (`\nu^{\mathrm{row}}`) and `1 \le i \le \mathsf n+1` (`\mathfrak a^{\mathrm{row}}`), as printed in `P5_S2_a.tex` lines 311–314.
  3. **Parameters in `RowsStepEOrigin`.** `RowsStepEOrigin` introduces abstract real parameters `(a,\rd,L_A,k,N,S,S_c,\eta,\mathsf m,b',C_1,C_0)` and tuples `(u_\rho, v_\rho)` rather than a global `D7` bundle, so `P5_S2_a.tex` states `R09` cleanly with the exact hypotheses of `RowsStepEOrigin` (confirming `\mathsf m\ge0`, `k=\mathsf n+2`, `k+\mathsf m(t+1)\le N`, `C_1\ge2`, `2S_c\le C_1 S`, `C_1+1\le C_0`, etc.).
- **Deps:** `["P5.S2.R08"]` (plus `P5.S2.R07` in the hook-product remark; all other blueprint `deps` belong to `wire4F_alt`).

### P5.S2.R10 Definition: Weyl and dual Weyl modules, normalised Fock form, standard slope (`Origin F`, `Ready A`)
- **Lean read:**
  - `Formalism.GradedWeylDivisibility.colAddGen`, `dualWeyl`, `rowDiv`, `hw`, `applyWord`, `weyl` (`StatementA.lean:16-74`) — **PROOF-READ**
  - `Formalism.GradedWeylDivisibility.fockQ` (`StatementB.lean:12-14`) — **PROOF-READ**
  - `PI.stdGram`, `PI.MuStd`, `PI.cNu` (`Formalism/PeriodIntegrals/HookBound.lean:7-20`) — **PROOF-READ**
- **Disagreements:** `stdGram`, `MuStd`, `cNu` omit monotonicity `\nu_1\ge\dots\ge\nu_N` from the definition itself (so `R10`~(c) notes `\mathrm{hw}_\nu(I_N)=1\ne0` directly gives `\langle\mathrm{hw}_\nu,\mathrm{hw}_\nu\rangle_{\mathrm{Fock}}>0` for all `\nu\in\N^N` without forward reference to `R13`).
- **Deps:** `["P5.S2.R01"]` (for the rational Fock form notation; blueprint lists `[]`).

### P5.S2.R11 Proposition: Standard monomial theory for $\nabla_\Z$ (`Origin C`, `Ready B`)
- **Lean read:**
  - `Formalism.GradedWeylDivisibility.bideterminant`, `SSBasis`, `leadInterlaced`, `sSBasis`, `sSIdxFinite`, `weylEqNablaQ`, `weylLeDual`, `dualWeylIntRat`, `dualWeylMap`, `we_nabla_fg`, `we_span_weyl` (`StatementA.lean`, `StatementB.lean`, `StatementC.lean`, `StatementD.lean`, `DualWeylDominanceOf.lean`, `FinalB.lean`, `FinalD.lean`, `WeTransposeWordTransposeWord.lean:201-220`) — **STATEMENT-READ** (`we_nabla_fg`, `we_span_weyl`, `weylLeDual` **PROOF-READ**)
- **Disagreements / root note:** Blueprint note pointed out lowercase `sSBasis` vs uppercase `SSBasis`; `\Lean{...}` includes `sSBasis` (`FinalD.lean:18`). Notice Lean establishes the column-lexicographic triangular semistandard basis and `\Delta_\Q=\nabla_\Q` constructively inside `GradedWeylDivisibility`, whereas the paper (`Origin C`) cites \cref{res:A.8.5} (De Concini--Eisenbud--Procesi / Akin--Buchsbaum--Weyman).
- **Deps:** `["A.8.5", "P5.S2.R10"]`.

### P5.S2.R12 Theorem: Duality of $\Delta_\Z$ and $\nabla_\Z$ under the Fock form (`Origin R`, `Ready A`)
- **Lean read:**
  - `Formalism.GradedWeylDivisibility.WeylEqDualNabla` (`StatementE.lean:72-75`) — **PROOF-READ**
  - `Formalism.L2.DIV.weyl_eq_dual_nabla_holds`, `nabla_eq_dual_weyl_holds`, `we_fock_word` (`WeTransposeWordTransposeWord.lean:61-254`) — **PROOF-READ**
  - `Formalism.CohomologicalDescent.LR.lower_triangular_integral` (`LowerTriangularIntegral.lean:1-94`) — **PROOF-READ**
  - `Formalism.GradedWeylDivisibility.hwNe` (`HighestWeightVectorNeZero.lean:8-21`) — **PROOF-READ**
  - `Formalism.GradedWeylDivisibility.fockQPos`, `fockQRowDivAdj` (`StatementB.lean:30-39`, `FinalB.lean:18, 20`) — **STATEMENT-READ**
  - `Formalism.HermitianLatticesTheory.dualLattice` (`HermitianLatticesProofs/DualLattice.lean:1-250`) — **PROOF-READ**
  - `PI.SlopeSteps.gram_matrix_duality`, `GramDual` (`GramMatrixDuality.lean:52-218`, `NablaBasis.lean:23-28`) — **PROOF-READ**
- **Origin R Reduction & Lean comparison:**
  - As fixed by `[Origin R | Mode reduce]` and `deps: [A.8.5]`, `R12` reduces the first half `\nabla_\Z = \Delta_\Z^\vee` (`nabla_eq_dual_weyl_holds`) to \cref{res:A.8.5} (Jantzen II.8 contravariant duality, identifying the unique normalised contravariant form on the irreducible `\GL_{\mathsf r,\Q}`-module `\nabla_\Q` with `B` via `\LeanRef{fockQRowDivAdj}`), and proves both biduality (`\Delta_\Z = \nabla_\Z^\vee` via `\LeanRef{dualLattice}`) and part (b) (`gram_matrix_duality`) in full.
  - Note recorded in prose (`P5_S2_a.tex` line 429): in the formalization itself, `nabla_eq_dual_weyl_holds` does not cite external duality and instead establishes `\nabla_\Z = \Delta_\Z^\vee` directly via `we_fock_word`, `coefficient_word`, `fock_space_highest_weight`, and `lower_triangular_integral`.
  - No use of `P5.S2.R02` is strictly needed beyond definition of `fockQ`; kept compatible.
- **Deps:** `["P5.S2.R10", "P5.S2.R11", "A.8.5"]` (`P5.S2.R02` in blueprint).

### P5.S2.R13 Proposition: Bounds for $c_\nu$ (`Origin F`, `Ready B`)
- **Lean read:**
  - `PI.HookBound`, `hook_length_bound`, `PI.HookSteps.hookBound_of`, `HookNorm`, `DetShiftNorm`, `DetDetId` (`HookBound.lean:21-24`, `OrbitalBoundsConclusion/HookBound.lean:6-7`, `DetShiftNormOf.lean:1-68`, `Assemble.lean:10-13`, plus `HookBoundOfSteps.lean`, `ProdFactorialLe.lean`, `DiagonalMonomialFactorial.lean`, `HookNorm.lean`) — **PROOF-READ**
  - `Formalism.MainNotions.flipTwoThree.hookBound_holds` (`UpperSlopeOfMaximalConstant.lean:9-10`, sig) — **STATEMENT-READ**
  - `Formalism.MainNotions.flipTwoThree.log_hookConst_le_sq_mul_log` (`SlopeMaxOpenOfHookTwoLeV.lean:104-130`) — **PROOF-READ**
- **Notes / disagreements:** The formalization proves `hookNorm` separately over `\Q` (`PI.HookSteps`), whereas the paper cleanly reuses `\cref{res:P5.S2.R05}`~(b) + `\cref{res:P5.S2.R05.L1}` for the upper bound `c_\nu \le (\nu_1+N)^{N(N-1)/2}`, together with the diagonal restriction `\mathrm{diag}(\mathrm{hw}_\nu)=Z^{\gamma_0}` for `c_\nu \ge 1`.
- **Deps:** `["P5.S2.R05", "P5.S2.R05.L1", "P5.S2.R10"]` (blueprint `R06`, `R07` enter via the hook product formula).

### P5.S2.R14 Proposition: Lower bound for the standard slope (`Origin F`, `Ready A`)
- **Lean read:**
  - `PI.StdSlopeLow`, `standard_slope_lower`, `PI.SlopeSteps.stdSlopeLow_of`, `nabla_gram_lower_bound`, `factorial_mul_det_sq`, `MonoFactLow`, `monomial_factorization_lower`, `nabla_operator_basis` (`HookBound.lean:25-28`, `OrbitalBoundsConclusion/StdSlopeLow.lean:6-9`, `StdSlopeLowOf.lean:21-62`, `NablaGram.lean:1-175`, `MonomialFactorizationLower.lean:1-31`, `NablaOperatorBasis.lean:1-14`) — **PROOF-READ**
- **Disagreements:** None. Every detail (`N=0` handled by `0^0=1`, Cauchy-Binet with `\det(V^{\mathsf T}V)\ge1`, multinomial column bound, gram matrix duality `\det G(e)\det G(e')=1`) matches the Lean proof verbatim.
- **Deps:** `["P5.S2.R10", "P5.S2.R11", "P5.S2.R12"]` (`A.8.5` enters via `R11`, `R12`).

### P5.S2.R15 Definition: Polynomial models, lattices, Fock form, and branching embeddings (`Origin F`, `Ready C`)
- **Lean read:**
  - `Formalism.BasicNotions.DomWeight`, `.detShift`, `.natW`, `.spread`, `nablaSq`, `delSq`, `extremal`, `detPow`, `sqAct`, `roundAct`, `normFock`, `FactSqStable`, `FactSqActMul`, `FactNormFockUnitary` (`Formalism/LocalRingCardinality/DataCoeff.lean:13-125`) — **PROOF-READ**
  - `Formalism.BasicNotions.factSqStable`, `factSqActMul`, `bridge_normFock_extremal_holds`, `factNormFockUnitary` (`Formalism/LocalRingCardinality/RankBoundMonotoneInDimension.lean:861-948`) — **PROOF-READ**
  - `Formalism.MainNotions.PrimeDegreeVariant.embGL`, `lastGL`, `Interlace` (`PrimeDegreeVariant.lean:20-31`) — **PROOF-READ**
  - `PI.lastGL` (`GTDefs.lean:11-13`) — **PROOF-READ**
  - `GlobalTheory.Branching.sqRep`, `unitaryIncl`, `smallRep`, `resRep` (`FiniteIntertwining.lean:14-104`) — **PROOF-READ**
- **Disagreements vs sketch:**
  - **CRITICAL transpose in `sqAct`:** The sketch describes `g \cdot f` as "row substitution by `g`", whereas Lean defines `sqAct` (`DataCoeff.lean:61-63`) as `detPow R N g lam.detShift • rowAct R g.transpose f` — substituting with the **transpose** `g^{\mathsf T}` so that `(gh)\cdot_\lambda P = g\cdot_\lambda(h\cdot_\lambda P)` is genuinely a **left** action of `\GL_N(R)` (`sqRep`, `FiniteIntertwining.lean:14-37`). In contrast, `roundAct` (`DataCoeff.lean:65-67`) uses `dwAct g` (`P(g^{-1}X)`) with `(\det g)^{-\operatorname{ds}(\lambda)}`, which is `g^{-\mathsf T}\cdot_\lambda P`. Both exact formulas are printed in `R15`~(c).
  - Well-definedness of `sqRep`, multiplicativity, `\langle\mathrm{hw}_\lambda,\mathrm{hw}_\lambda\rangle_\lambda=1`, and `\U(N)`-invariance of `\langle\cdot,\cdot\rangle_\lambda` under `\star_\lambda` are recorded cleanly in `\cref{res:P5.S2.R15.rem}` after the definition rather than inline inside the `definition` environment.
- **Deps:** `["P5.S2.R01", "P5.S2.R10"]`.

#### STATEMENT PASS for P5.S2.R15 (`Ready C`)
| Lean predicate / field | Mathematical meaning in printed statement |
|---|---|
| `DomWeight N` | Non-increasing integer tuple $\lambda=(\lambda_1\ge\dots\ge\lambda_N)\in\Z^N$ |
| `lam.detShift` | $\operatorname{ds}(\lambda)=\lambda_N$ if $N>0$, $0$ if $N=0$ |
| `lam.natW` | $\lambda^\circ=(\lambda_i-\operatorname{ds}(\lambda))_{1\le i\le N}\in\N^N$ |
| `lam.spread` | $\operatorname{spread}(\lambda)=\lambda_1-\lambda_N+N$ if $N>0$, $0$ if $N=0$ |
| `nablaSq R N lam`, `delSq R N lam`, `extremal R N lam` | $\nabla_R(N;\lambda)=\nabla_R(N\times N;\lambda^\circ)$, $\Delta_R(N;\lambda)=\Delta_R(N\times N;\lambda^\circ)$, $\mathrm{hw}_\lambda=\mathrm{hw}_{\lambda^\circ}$ |
| `sqAct lam g P`, `roundAct lam g P` | $(g\cdot_\lambda P)(X)=(\det g)^{\operatorname{ds}(\lambda)}P(g^{\mathsf T}X)$, $(g\star_\lambda P)(X)=(\det g)^{-\operatorname{ds}(\lambda)}P(g^{-1}X)$ |
| `sqRep R N lam` | Linear representation of $\GL_N(R)$ on $\nabla_R(N;\lambda)$ via $g\cdot_\lambda$ |
| `normFock lam P Q` | $\langle P,Q\rangle_\lambda=\langle P,Q\rangle_{\mathrm{Fock}}/\langle\mathrm{hw}_\lambda,\mathrm{hw}_\lambda\rangle_{\mathrm{Fock}}$ |
| `unitaryIncl n` | Group inclusion $\iota_{\U(\mathsf n)}\colon \U(\mathsf n)\hookrightarrow\GL_{\mathsf n}(\C)$ |
| `embGL`, `lastGL` | $\mathrm{emb}_{\GL}(g)=\operatorname{diag}(g,1)\in\GL_N(R)$, $\delta_{\mathrm{last}}(\zeta)=\operatorname{diag}(1,\dots,1,\zeta)\in\GL_N(R)$ |
| `smallRep mu`, `resRep lam` | $\pi_{\mathrm{small}}(\mu)=\mathrm{sqRep}_\C(\mathsf n;\mu)\circ\iota$, $\pi_{\mathrm{res}}(\lambda)=\mathrm{sqRep}_\C(N;\lambda)\circ(\mathrm{emb}_{\GL}\circ\iota)$ |
| `Interlace h lam mu` | $\lambda_i\ge\mu_i\ge\lambda_{i+1}$ for $1\le i\le\mathsf n$ ($\mathsf n+1=N$) |
No Lean identifier remains in the printed statement.

---

## DELEGATED TO THE FORMALIZATION (23 pointers of kind (c))

1. `GlobalTheory.MinorNorm.fock_prod_mul` (`R02`~(i) proof) — **PROOF-READ**; iterated adjointness of multiplication by a product of coordinate variables against the corresponding partial derivatives under `\langle\cdot,\cdot\rangle_{\mathrm{Fock}}`, routine induction on `\mathsf s`.
2. `GlobalTheory.LowRowFock.fock_prod_of_supported` (`R02`~(ii) proof) — **PROOF-READ**; multiplicativity of `\langle\cdot,\cdot\rangle_{\mathrm{Fock}}` over polynomials supported in pairwise disjoint variable sets, routine induction on `\abs{I}` from the two-block case.
3. `GlobalTheory.MinorNorm.det_X_ne_zero` (`R04` proof) — **PROOF-READ**; non-vanishing of `\det(X)` in `\C[z_w]` checked by evaluating at the identity matrix (`z_{v_{\gamma,\gamma}}=1`, off-diagonal `0`).
4. `GlobalTheory.MinorNorm.del_addCol` (`R05`~(a) proof) — **PROOF-READ**; bookkeeping of exponents showing adding `1` to the first `K` parts of `\alpha` multiplies `\delta_\alpha(v)` by `\Delta_K(v)`.
5. `GlobalTheory.MinorNorm.pol_del` (`R05`~(a) proof) — **PROOF-READ**; Leibniz rule on `\delta_{\tilde\alpha}(v)` with `\tilde\alpha_i=0` (`i>K`) computing the action of upper-triangular block polarisations `E^{(K)}_{\gamma,\beta}` (`\gamma\le\beta\le K`).
6. `GlobalTheory.LowRowFock.embTop_ne_embBot` (`R06`~(a) proof) — **PROOF-READ**; disjointness of the images of `\iota^+_\tau` and `\iota^-_\tau` inside the `\tau`-block (`\beta\le\mathsf p(\tau)<\mathsf p(\tau)+\beta'`).
7. `GlobalTheory.LowRowFock.deltaAt_eq` (`R06`~(a) proof) — **PROOF-READ**; unfolding definitions to identify `M^+_\tau(s)`, `M^-_\tau(\mathsf p(\tau),s)`, and `\delta^{\mathrm{loc}}_\tau` with renamed `\delta^{\mathrm{top}}` and `\delta^{\mathrm{bot}}`.
8. `Formalism.DivisionValues.W8.pair_abs` (`R08` proof (2)) — **PROOF-READ**; elementary bound `\varphi(y)-\varphi(y')\le\eta_0 L_A` from `\log y\le L_A`, `L_A\ge1`, and `\abs{y-y'}\le\eta_0`, separating `y=0` and `y\ge1`.
9. `Formalism.DivisionValues.W8.arith_fact_top` (`R09` Step 1 proof) — **PROOF-READ**; routine algebraic inequality assembling the `\varphi`-sum bound in the top case under `2\le C'_0`, `c_{\mathrm{sh}}+1\le C'_0`, `2S_c\le C'_0 S`, and `1\le N^2 L_A`.
10. `Formalism.DivisionValues.W8.arith_fact_off` (`R09` Step 1 proof) — **PROOF-READ**; routine algebraic inequality assembling the `\varphi`-sum bound in the off-top case.
11. `Formalism.DivisionValues.W8.arith_per` (`R09` Step 1 proof) — **PROOF-READ**; routine absolute-value bookkeeping bounding `\abs{\delta'_{j,\rho}}` from `-w\le\delta'_{j,\rho}\le k S_c+\mathrm{Bl}`.
12. `Formalism.DivisionValues.RowsOrigin.origin_rewrite` (`R09` Step 3 proof) — **PROOF-READ**; elementary ring identity cancelling `\mathsf j(j)` and `t` when substituting `w_{j,\rho}=w^{\mathrm{red}}_{j,\rho}+s_j` into `originRow` and `originBig`.
13. `Formalism.GradedWeylDivisibility.hwNe` (`R12`~(a) proof) — **PROOF-READ**; non-vanishing of `\mathrm{hw}_\nu` over any non-trivial ring by evaluation at `I` (where every leading minor evaluates to `1`).
14. `Formalism.GradedWeylDivisibility.fockQPos` (`R12`~(a) proof) — **STATEMENT-READ** (`StatementB.lean:30-31`, `FinalB.lean:18`); symmetry and positivity (`f\ne0\implies\langle f,f\rangle_{\mathrm{Fock}}>0`) of `\langle\cdot,\cdot\rangle_{\mathrm{Fock}}` over `\Q` as a positive sum of squares.
15. `Formalism.GradedWeylDivisibility.fockQRowDivAdj` (`R12`~(a) proof) — **STATEMENT-READ** (`StatementB.lean:37-39`, `FinalB.lean:20`); direct monomial computation verifying adjointness of `E_{\alpha,\beta}^{(c)}` and `E_{\beta,\alpha}^{(c)}` under `\langle\cdot,\cdot\rangle_{\mathrm{Fock}}`.
16. `Formalism.HermitianLatticesTheory.dualLattice` (`R12`~(a) proof) — **PROOF-READ**; biduality `(L^\vee)^\vee=L` for a full `\Z`-lattice in a finite-dimensional `\Q`-vector space with a non-degenerate symmetric bilinear form.
17. `PI.SlopeSteps.nabla_operator_basis` (`R14` proof) — **PROOF-READ**; existence of a finite `\Z`-basis of `\nabla_\Z(\nu)` deduced directly from finite generation (`we_nabla_fg`) over the PID `\Z`.
18. `PI.SlopeSteps.monomial_factorization_lower` (`R14` proof) — **PROOF-READ**; columnwise multinomial expansion giving `\prod_s \nu_s!\le N^{\abs{\nu}}\gamma!` for every `\gamma` in the support of a polynomial of column multidegree `\nu`.
19. `PI.SlopeSteps.factorial_mul_det_sq` (`R14` proof) — **PROOF-READ**; algebraic expansion of the Cauchy--Binet determinant formula `\mathsf r!\,\det(V^{\mathsf T}\operatorname{diag}(\omega)V)` over `\phi\colon\{1,\dots,\mathsf r\}\to S`.
20. `Formalism.BasicNotions.factSqStable` (`R15.rem`) — **PROOF-READ**; invariance of `\nabla_R(N;\lambda)` and `\Delta_R(N;\lambda)` under `g\cdot_\lambda`, deduced from column-addition commutation and scalar homogeneity.
21. `Formalism.BasicNotions.factSqActMul` (`R15.rem`) — **PROOF-READ**; multiplicativity `(gh)\cdot_\lambda P = g\cdot_\lambda(h\cdot_\lambda P)` (and likewise for `\star_\lambda`) from `(gh)^{\mathsf T}=h^{\mathsf T}g^{\mathsf T}` and `\det(gh)=\det(g)\det(h)`.
22. `Formalism.BasicNotions.bridge_normFock_extremal_holds` (`R15.rem`) — **PROOF-READ**; `\langle\mathrm{hw}_\lambda,\mathrm{hw}_\lambda\rangle_\lambda=1` since `\langle\mathrm{hw}_\lambda,\mathrm{hw}_\lambda\rangle_{\mathrm{Fock}}\ne0`.
23. `Formalism.BasicNotions.factNormFockUnitary` (`R15.rem`) — **PROOF-READ**; `\U(N)`-invariance of `\langle\cdot,\cdot\rangle_\lambda` under `\star_\lambda` from `\abs{\det g}=1`, `g^\ast=g^{-1}`, and `fockRowAdj`.

---

## LEDGER ENTRIES (real arguments not reconstructed)

None. Every mathematical step of units `P5.S2.R01` through `P5.S2.R15` is either reconstructed in full in `P5_S2_a.tex`, cited cleanly to Appendix A (`\cref{res:A.4.4}`, `\cref{res:A.6.7}`, `\cref{res:A.8.5}`), or delegated by verified `\LeanRef` pointer for routine computations/unfoldings. (Note: the Part XIV assembly `Formalism.L2.Top4Wire2.wire4F_alt` misindexed under `P5.S2.R09` does not belong to this section and is excluded rather than entered as a Ledger gap.)

---

## Page count

Harness: `build_section.py ... --name P5_S2_a`: **OK, 22 pages** (planned 17.8 pp; below limit 28 pp); **0 undefined control sequences**, **0 multiply defined labels**, **0 overfull boxes > 10pt** (max 0pt).

---

## REVIEW RESPONSES

All findings from the referee report (`E:/Riemann Hypothesis/paper/tex/reviews/P5_S2_a.review.md`) have been addressed in place in `E:/Riemann Hypothesis/paper/tex/sections/P5_S2_a.tex`:

1. **`P5.S2.R01` (edge cases & conventions):**
   - Relaxed `\mathsf N\ge1` to `\mathsf N\in\N` in `(b)` matching `GlobalTheory.MinorNorm.pol` (`k : \N`), and clarified `H(())=1` and `H((0,\dots,0))=1` in `(c)`.
   - Separated the `s=0` case (`1`) in `M^+_\tau(s)` and `M^-_\tau(\mathsf p,s)` so `M^-_\tau(\mathsf p,0)=1` matches `Formalism.IndefR.Datum.minorMinus` (`LocalNewformFunction.lean:296-297`) even when `\mathsf p>\mathsf M`.
   - Replaced the mutation `\alpha^\pm_\tau(\mathsf p(\tau)+1):=0` on the input maps `\alpha^\pm_\tau` with explicit indicator exponents `\pos{\alpha^+_\tau(s)-[s<\mathsf p(\tau)]\,\alpha^+_\tau(s+1)}` and `\pos{\alpha^-_\tau(s)-[s<\mathsf q(\tau)]\,\alpha^-_\tau(s+1)}`.
2. **`P5.S2.R02` (`(i)` monomial derivative edge case):** Clarified `\partial_v(z^\beta)=0` when `\beta(v)=0`.
3. **`P5.S2.R03` (Capelli `capelli_hw` full generality):** Promoted `(b)` to match `GlobalTheory.MinorNorm.capelli_hw` (`PolarisationOperatorApplyVariable.lean:311-315`) for any `\mathsf N\in\N`, arbitrary commutative `\C`-algebra `A`, elements `X_{\gamma\beta}`, and `\C`-derivations `\partial_{\gamma\beta}` with `\partial_{\gamma\beta}(X_{\delta\epsilon})=\delta_{\gamma,\delta}\delta_{\beta,\epsilon}` (without assuming derivations commute), adding the `sum_pol_det` and `capelli_step` proof directly (`PolarisationOperatorApplyVariable.lean:106-327`) while retaining `(a)` via `\cref{res:A.6.7}` and noting the `\C[z_w]` specialisation for `R04`.
4. **`P5.S2.R04` (wrong first Lean root & `\mathsf N=0`):** Replaced the `\Lean` line with `GlobalTheory.MinorNorm.fock_det_mul, GlobalTheory.MinorNorm.det_X_ne_zero` (removing `fock_del`, which belongs to `R05`) and relaxed `\mathsf N\ge1` to `\mathsf N\in\N` matching `fock_det_mul`.
5. **`P5.S2.R06` (C.1 dummy variable):** Replaced dummy `n\in\N` in `(b)`'s proof with `c\in\N`.
6. **`P5.S2.R07` (`\ell=0` edge case & first Lean root):** Changed `with \alpha_\ell\ge1` to `with \alpha_i\ge1 for all 1\le i\le\ell` so `\ell=0` is well-defined; reordered `\Lean{...}` so the unconditional `(a)` theorem `Formalism.DivisionValues.young_diagram_hook` (`RowsHook`) stands first before the `D7`-bundled `logHook_eq`.
7. **`P5.S2.R08` (proof sign error & false `y=0` inequality):** Fixed item `(2)` of the proof to write `\varphi(y_1)-\varphi(y_2)-(y_1-y_2)\log y_1=y_2\log(y_1/y_2)-(y_1-y_2)\le0`, and corrected the `y=0` branch of `\LeanRef{pair_abs}` (`YoungDiagramHook.lean:88-100`) from the false `-y'\log y'+y'\le0` to `\varphi(0)-\varphi(y')=y'-y'\log y'\le y'=\abs{0-y'}\le\eta_0\le\eta_0 L_A` (using `\log y'\ge0` for `y'\in\N` and `L_A\ge1`). Added `0\le c'_1\le S` (`S\ge0`) in `(b)`.
8. **`P5.S2.R08a` (`hcompl` definition):** Clarified `S_{\fp}` as the multiplicative submonoid generated by the stated set (`StatementLat.lean:57-58`).
9. **`P5.S2.R09` (`0\le\mathrm{Bl}` attribution & notation):** Corrected Step~1 so `0\le\mathrm{Bl}` is attributed to `\mathrm{blk}_{j,\rho}\subseteq\N` with `\sum\mathrm{blk}_{j,\rho}\le\mathrm{Bl}` rather than interlacing; unified `s_j^{\mathrm{sh}}` and `T_j` as `T_j`.
10. **`P5.S2.R10` & `P5.S2.R14` (notation clashes & Cauchy--Binet clarity):** Changed local basis rank `\mathsf r` in `R10`~(c) and `R14` to `\mathsf r_1` (and `\mathsf r'` to `\mathsf r_2`, `(e_i,e_j)` to `(e_i,e_l)`), explicitly derived `Vv=0` from `v^{\mathsf T}(V^{\mathsf T}V)v=\sum_{\gamma}(Vv)_\gamma^2=0` in `R14`, and noted `N=0` (`0\log 0=0`).
11. **`P5.S2.R11` (`leadInterlaced` & SMT definitions):** Defined `<_{\mathrm{col\text{-}lex}}` (`StatementC.lean:12-25`), allowed `0\le s\le\mathsf n` (`\Delta_\emptyset:=1`), defined semistandard bideterminants explicitly (`s_1\ge\dots\ge s_K\ge1`, strictly increasing columns, weakly increasing rows), corrected `\alpha\le\mathsf r` to `1\le\alpha\le\mathsf r`, and explicitly stated `leadInterlaced` inside `R11`~(a) (also supporting `P5_S2_b.tex` line 120).
12. **`P5.S2.R12` (variable scope, contravariance & symmetry):** Replaced out-of-scope `\mathrm{hw}_\nu(I_N)` in `(a)` with `E_0=(\delta_{\alpha,\beta})_{1\le\alpha\le\mathsf r,\,1\le\beta\le\mathsf n}`, clarified the roles of `fockQRowDivAdj` (contravariance) and `\cref{res:A.8.5}` (uniqueness and integral duality), changed `e_k, e'_k` in `(b)` to `e_l, e'_l`, and noted `(G'^{-1})^{\mathsf T}=G'^{-1}`. Verified `Formalism.GradedWeylDivisibility.fockQPos` (`FockQPos.lean:10-12`) and `fockQRowDivAdj` (`FockQRowDivAdj.lean:1-174`) at proof level (**PROOF-READ**).
13. **`P5.S2.R13` (non-increasing hypothesis reminder):** Noted `\pos{\nu_s-\nu_{s+1}}=\nu_s-\nu_{s+1}` in proof.
14. **`P5.S2.R15` & `P5.S2.R15.rem` (`\Delta_R` stability proof):** Added cross-references from `R15`~(c)--(d) to `R15.rem`; replaced the incorrect attribution of `\Delta_R(N;\lambda)`-stability to column-addition commutation with a sketch of the actual localisation and elementary-matrix/`rowgen` argument (`Formalism.UG.P.weyl_module_GL_stable`, `Wlocal.lean:1-575`, **PROOF-READ**), and clarified `g^{-1}\cdot_{\mathrm{row}}` adjointness for `\U(N)`-invariance.

Post-repair verification notes:
- `DELEGATED TO THE FORMALIZATION`: items 14 (`fockQPos`) and 15 (`fockQRowDivAdj`) are now upgraded from **STATEMENT-READ** to **PROOF-READ** after inspecting `FockQPos.lean` and `FockQRowDivAdj.lean:1-174`. All 23 `\LeanRef` pointers have been re-verified against `rhq.py sig`/`src` and checked to be genuinely routine after the fixes to `R08` (`pair_abs`) and `R15.rem` (`weyl_module_GL_stable` real argument sketched in prose so `factSqStable` only assembles module stability + determinant twist).
- Post-repair build (`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P5_S2_a.tex" --name P5_S2_a`): **OK, 24 pages** (limit 28 pp); **0 undefined control sequences**, **0 multiply defined labels**, **0 overfull boxes > 10pt** (max 9pt), **9 undefined references** (all external: `res:A.4.4`, `res:A.6.7`, four `\cref{res:A.8.5}`, `res:P2.S4.R01b`, `res:P3.S4.R01`, `res:P3.S4.R02`).

## EDITORIAL, 2 DEC 2026

Job ED5_a (editorial pass). No Appendix A entry was assigned to this file.

**Requests applied.**
1. From P7_S7_e (pass 1), `res:P5.S2.R12`: the closing parenthesis of the proof of (a), which says that the formalization proves $\nabla_\Z=\Delta_\Z^\vee$ directly by integer divided-power extractions, now points to the place where that argument is written out: `res:P7.S7.R40.L20` (d)--(f), over any domain whose fraction field has characteristic $0$, whose part (f) with $\mathsf O=\Z$ is the identity $\nabla_\Z=\Delta_\Z^\vee$. Checked against `P7_S7_e.tex` as it stands: same $\mathsf h\times\mathsf n$ setting with $\mathsf n\le\mathsf h$ and $\nu$ non-increasing, same $\nabla$, $\Delta$, $\mathrm{hw}_\nu$ (it cites `res:P5.S2.R10`(b)); its Fock form $\langle\cdot,\cdot\rangle_\Q$ divided by $c_0$ is the form $B$ of `res:P5.S2.R12`. No circularity: no file `P7_S7_*.tex` cites `res:P5.S2.R12` or `res:P5.S2.R15`. Statement unchanged.
2. From P13_S2_a (pass 1), `res:P5.S2.R15.rem`: the adjointness identity was printed as $\langle P(g^{-1}X),Q(g^{-1}X)\rangle_{\mathrm{Fock}}=\langle P,Q((g^{-1})^\ast g^{-1}X)\rangle_{\mathrm{Fock}}$; corrected to $\langle P,Q(g^{-1}(g^{-1})^\ast X)\rangle_{\mathrm{Fock}}$. Both products are $I$ for unitary $g$, so the conclusion of the remark is unchanged. Lean read: `GlobalTheory.JetBlock.fockF_rowAct` (sig and src: `fockF (rowAct g f) (rowAct g f) = fockF f (rowAct (g * gᴴ) f)`, proved by `fockRowAdj` and `rowActMul`); `Formalism.GradedWeylDivisibility.FockRowAdj` (`fockF (rowAct g f) h = fockF f (rowAct gᴴ h)`); `Formalism.GradedWeylDivisibility.rowAct` (src: $X_{v}\mapsto\sum_b g_{v_1,b}X_{(b,v_2)}$, i.e. $P\mapsto P(gX)$); `Formalism.UG.dwAct` (rowAct by $g^{-1}$); `Formalism.BasicNotions.factNormFockUnitary` (src: uses `fockRowAdj` with $(g^{-1})^{\mathrm H}=g$). With $h=g^{-1}$: $\langle P(hX),Q(hX)\rangle=\langle P,Q(hh^\ast X)\rangle$. No numbered statement changed.

**Build.** `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P5_S2_a.tex" --name P5_S2_a_ed2`: OK, 24 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 9pt), 10 undefined references (all to other files, now including `res:P7.S7.R40.L20`, which exists in `P7_S7_e.tex`).


## REVIEW 2 (PASS 3)

Stage B proof-level second review of `P5_S2_a.tex` (all 18 numbered results `res:P5.S2.R01`--`res:P5.S2.R15.rem`, all 139 unique `\Lean` and `\LeanRef` declarations, all 25 unique `\cref` targets including external labels in `P15_S4.tex`, `P15_S6.tex`, `P15_S8.tex`, `P2_S4_a.tex`, `P3_S4_a.tex`, and `P7_S7_e.tex`). Full report in `E:/Riemann Hypothesis/paper/tex/reviews/P5_S2_a.review2.md`.

### Lean declarations read in Review 2

- **R01 (PROOF-READ):** `Formalism.E.fock`, `Formalism.A.mfact`, `GlobalTheory.MinorNorm.pol`, `GlobalTheory.MinorNorm.minor`, `GlobalTheory.MinorNorm.del`, `GlobalTheory.IndefiniteRowSideFullHecke.CornerMinors.topMinor`, `bottomMinor`, `delTop`, `delBottom`, `Formalism.LatticeIndexTer.hookProd`, `GlobalTheory.IndefiniteRowSideFullHecke.TwistedLevelValues.hookOf`, `Formalism.IndefR.Datum.minorPlus`, `minorMinus`, `deltaAt`, `delta`, `varF`.
- **R02 (PROOF-READ):** `GlobalTheory.MinorNorm.fock_X_mul`, `GlobalTheory.MinorNorm.fock_prod_mul`, `GlobalTheory.JointHarm.fock_rename_mul`, `GlobalTheory.LowRowFock.fock_mul_of_supported`, `GlobalTheory.LowRowFock.fock_prod_of_supported`.
- **R03 (PROOF-READ):** `GlobalTheory.MinorNorm.capelli_hw`, `GlobalTheory.MinorNorm.capelli_step`, `GlobalTheory.MinorNorm.sum_pol_det`, `PI.HookSteps.Cap.capelli_determinant_identity`, `PI.HookSteps.DetDetId`, `PI.HookSteps.polE`, `PI.HookSteps.detD`, `PI.HookSteps.detX`, `Formalism.CohomologicalDescent.HeightDescentMinors.capelli`, `capA`.
- **R04 (PROOF-READ):** `GlobalTheory.MinorNorm.fock_det_mul`, `GlobalTheory.MinorNorm.det_X_ne_zero`.
- **R05.L1 & R05 (PROOF-READ):** `GlobalTheory.LiftSizeCompare.hookProd_mul`, `Formalism.MainNotions.DIV.HookProducts.hookProd_mul_prod`, `GlobalTheory.MinorNorm.hookNorm`, `GlobalTheory.MinorNorm.hookNormBottom`, `GlobalTheory.MinorNorm.fock_del`, `GlobalTheory.MinorNorm.partition_induction`, `GlobalTheory.MinorNorm.del_addCol`, `GlobalTheory.MinorNorm.pol_del`, `GlobalTheory.MinorNorm.hookProd_addCol`.
- **R06 (PROOF-READ):** `GlobalTheory.T.fockForm_minorProduct_eq_prod_hookProducts`, `GlobalTheory.LowRowFock.fock_delta`, `GlobalTheory.LowRowFock.fock_deltaAt`, `GlobalTheory.LowRowFock.embTop_ne_embBot`, `GlobalTheory.LowRowFock.deltaAt_eq`, `GlobalTheory.HookDiagram.hookOf_pos_log`, `Formalism.BasicNotions.DV.logHook`.
- **R07 (PROOF-READ):** `Formalism.DivisionValues.young_diagram_hook`, `Formalism.DivisionValues.RowsHook`, `Formalism.L2.DIV.NumDatum.hookLower_of`, `Formalism.L2.DIV.NumTieH.logHook_eq`, `Formalism.BasicNotions.DV.aPlusQ`, `sigPar`, `eQ`, `Formalism.BasicNotions.Ranks.sigW`.
- **R08 (PROOF-READ):** `Formalism.DivisionValues.young_diagram_factorial`, `young_diagram_period`, `RowsFactorial`, `RowsPeriod`, `IsRowsOff`, `IsRowsTop`, `Formalism.DivisionValues.W8.pair_abs`, `log_nat_le`, `ph_nat_le`, `ph_sub_ph_le_mul_log`, `ph_nat_lt`, `pair_one`, `Formalism.LatticeIndexTer.Interlaced`, `ph`.
- **R08a (PROOF-READ / STATEMENT-READ):** `Formalism.HermitianLatticesTheory.MassBasic`, `SameGenus`, `hcompl`, `loc`, `Formalism.HermitianLattices.Ext.L3.StabilizerLattices.exists_classReps`, `Formalism.HermitianLattices.Ext.L3.RankOne.mass_eq_sum` (**PROOF-READ**); `Formalism.HermitianLatticesTheory.shortVectors`, `classSetFinite_core` (**STATEMENT-READ**, cone audited via `rhx.py show`).
- **R09 (PROOF-READ):** `Formalism.DivisionValues.rowsStepEOrigin`, `young_diagram_step_origin`, `RowsStepEOrigin`, `young_diagram_step`, `young_diagram_step_shift`, `RowsStepE`, `RowsOriginOff`, `RowsOriginTop`, `originRow`, `originBig`, `Formalism.DivisionValues.W8.arith_fact_top`, `arith_fact_off`, `arith_per`, `Formalism.DivisionValues.RowsOrigin.origin_rewrite`.
- **R10 (PROOF-READ):** `Formalism.GradedWeylDivisibility.weyl`, `dualWeyl`, `hw`, `rowGen`, `rowDiv`, `applyWord`, `colAddGen`, `fockQ`, `PI.stdGram`, `PI.MuStd`, `PI.cNu`.
- **R11 (PROOF-READ / STATEMENT-READ):** `Formalism.GradedWeylDivisibility.leadInterlaced`, `LeadInterlaced`, `sSBasis`, `SSBasis`, `colLex`, `cmIdx`, `Interlaced`, `InterlacedAt`, `bideterminant`, `weylEqNablaQ`, `weylEqNablaQ_of`, `closedEqNabla`, `closedEqNabla_of`, `hwInClosed`, `weylLeDual`, `dualWeylIntRat`, `dualWeylMap` (**PROOF-READ**); `Formalism.L2.DIV.we_nabla_fg`, `we_span_weyl`, `Formalism.GradedWeylDivisibility.sSIdxFinite` (**STATEMENT-READ**).
- **R12 (PROOF-READ):** `Formalism.L2.DIV.weyl_eq_dual_nabla_holds`, `nabla_eq_dual_weyl_holds`, `Formalism.GradedWeylDivisibility.WeylEqDualNabla`, `hwNe`, `highestWeightVectorNeZero`, `fockQPos`, `fischerInnerRatPos`, `fockQRowDivAdj`, `FockQRowDivAdj`, `fock_space_row_divided_adjoint`, `Formalism.HermitianLatticesTheory.dualLattice`, `PI.SlopeSteps.gram_matrix_duality`, `GramDual`.
- **R13 (PROOF-READ / STATEMENT-READ):** `hook_length_bound`, `PI.HookBound`, `PI.HookSteps.hookBound_of`, `Formalism.MainNotions.flipTwoThree.log_hookConst_le_sq_mul_log` (**PROOF-READ**); `Formalism.MainNotions.flipTwoThree.hookBound_holds` (**STATEMENT-READ**).
- **R14 (PROOF-READ):** `standard_slope_lower`, `PI.StdSlopeLow`, `PI.SlopeSteps.stdSlopeLow_of`, `nabla_gram_lower_bound`, `nabla_operator_basis`, `monomial_factorization_lower`, `col_fact_le`, `factorial_mul_det_sq`, `factorial_mul_det_gram_cauchy_binet`.
- **R15 & R15.rem (PROOF-READ):** `GlobalTheory.Branching.sqRep`, `smallRep`, `resRep`, `unitaryIncl`, `Formalism.MainNotions.PrimeDegreeVariant.embGL`, `lastGL`, `Interlace`, `PI.lastGL`, `Formalism.BasicNotions.DomWeight`, `.spread`, `.detShift`, `.natW`, `nablaSq`, `delSq`, `extremal`, `sqAct`, `roundAct`, `normFock`, `FactSqStable`, `FactSqActMul`, `FactNormFockUnitary`, `factSqActMul`, `factSqStable`, `bridge_normFock_extremal_holds`, `factNormFockUnitary`, `Formalism.UG.Final.WeylGLStable`, `Formalism.UG.P.weyl_module_GL_stable`, `wlocal_E`, `wlocal_L`, `wlocal_eval_rowGen`, `wlocal_good_E`, `wlocal_pivot`, `wlocal_main`, `wlocal_local`, `wlocal_kill`, `wlocal_loc`, `wlocal_global`, `Formalism.GradedWeylDivisibility.rowAct`, `fockRowAdj`, `FockRowAdj`, `fischerInnerRowActionAdjoint`, `LFocks_subAdj`, `Formalism.UG.dwAct`.
- **All remaining `\Lean` declarations** verified by batch `rhq.py sig` check (**STATEMENT-READ**, 139 unique declarations, 0 missing).

### Repairs made in Review 2

1. **`res:P5.S2.R03` (minor, proof only):** Clarified the $\mathsf N=0$ case and the exact link to `\cref{res:A.6.7}`~(a) (identifying the RHS with $C(\mathsf N-1)$ under $E_{\alpha\beta}\mapsto\mathcal E_{\alpha\beta}$, and citing Capelli/Weyl/Howe--Umeda for $\det(X)\det(\partial)=C(\mathsf N-1)$).
2. **`res:P5.S2.R08a` (major, proof only):** Fixed the invalid algebraic group `$\operatorname{Res}_{\mathbb K/\Q}\operatorname{Isom}(h)$` to the $\Q$-algebraic subgroup $G\le\GL(V_\Q)$ ($\cong\operatorname{Res}_{\mathbb K^+/\Q}\U(h)$), supplied the local-to-adelic injection $\operatorname{Isom}(h)\backslash\mathrm{genus}(h,L)\hookrightarrow G(\Q)\backslash G(\A_{\Q,\mathrm{fin}})/U$ to apply `\cref{res:A.4.4}`~(c), deduced real positive definiteness of $Q_\R$ from density of $V_\Q$ and rationality of $\ker(B_Q)$ for finiteness of $\operatorname{Aut}_h(M)$, and justified independence of $\mathcal S_0$ via conjugation.
3. **`res:P5.S2.R11` (major proof gap + minor statement parenthetical fix):** Added `$\nu$ is non-increasing and ` in the explanatory parenthetical of the statement so $x^{(\beta)}_q$ ($1\le q\le\nu_{\beta+1}$) is well-defined for arbitrary $\nu\in\N^{\mathsf n}$. Expanded the proof to derive `leadInterlaced` in `(a)` from `\cref{res:A.8.5}`~(i), prove `(b)`, prove $\Delta_R\subseteq\nabla_R$ and $\Delta_\Q=\Q\cdot\Delta_\Z$, and cite characteristic-$0$ irreducibility (Akin--Buchsbaum--Weyman \S V.1; Jantzen II.2, II.8) for $\Delta_\Q=\nabla_\Q$.
4. **`res:P5.S2.R12` (minor, proof only):** Cited `\cref{res:A.8.5}`~(ii) directly for $\nabla_\Z=\Delta_\Z^\vee$ under $B$ (removing the unproved $\End_{\GL_{\mathsf r,\Q}}(V)=\Q$ detour), rewrote biduality cleanly over the PID $\Z$ via a $\Z$-basis $(y_i)$ and $B$-dual basis $(\omega_i)$ (fixing the "$\Q$-linear functional $L\to\Z$" phrasing and noting $L\subseteq(L^\vee)^\vee$ by symmetry of $B$), and noted clearing denominators for $\Q$-linear independence in `(b)`.
5. **`res:P5.S2.R15.rem` (major, remark proof only):** Clarified substitution composition order for both $\cdot_\lambda$ and $\star_\lambda$, replaced the inaccurate diagonal-matrix homogeneity claim in $\Delta_R(N;\lambda)$-stability with the actual `Wlocal.lean` conductor-ideal localisation + local-ring Gaussian elimination into $I_N+c\,e_{\beta,\alpha}$ ($\alpha\ne\beta$) and $I_N+(\zeta-1)e_{\alpha,\alpha}$ ($\zeta\in R_{\mathfrak m}^\times$) + unified `rowgen_{\alpha,\beta}` evaluation at $T=c$ for all $1\le\alpha,\beta\le N$, and added the degree-induction + `\cref{res:P5.S2.R02}`~(i) + chain-rule justification for row-substitution adjointness.

### Post-repair build (`P5_S2_a_rev2`)

`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P5_S2_a.tex" --name P5_S2_a_rev2`: **OK, 25 pages**, **0 undefined control sequences**, **0 multiply defined labels**, **0 `"Missing character"` lines**, **0 non-ASCII characters**, **0 overfull boxes > 10pt** (max 9pt), **10 expected external undefined references**.


## REVIEW 2 REFEREE

Separate blind-unfolding referee audit of the Stage B (`review2`) statement edits in `P5_S2_a.tex` (`res:P5.S2.R11`, `res:P5.S2.R15.rem`). Blind unfolding notes written prior to reading `P5_S2_a.tex` / `P5_S2_a.review2.md` / `P5_S2_a.evidence.md`: `E:/Riemann Hypothesis/paper/tex/build/scratch_ref_rev2_P5_S2_a/blind_lean_notes.md`. Full referee report: `E:/Riemann Hypothesis/paper/tex/reviews/P5_S2_a.review2_ref.md`.

- **Integrity check:** 0 deleted non-Ledger labels (all 18 labels intact), 0 lost `\Origin`/`\Lean` lines (17 `\Origin`, 17 `\Lean`).
- **Pre-repair verdicts:** `res:P5.S2.R11` = `DEVIATION` (minor: `R11`~(a) omitted the row-weight homogeneity clause `IsWeightBasis` from `sSBasis`; parenthetical phrasing conflated multiplicity entries $\gamma(\alpha,\beta)$ with row indices listed with multiplicity and left conjugate heights $s_h$ implicit; `R` appeared before quantification and `(b)` omitted "commutative"; proof of `(a)` omitted the finiteness bound $0\le\gamma(\alpha,\beta)\le\nu_\beta$ and the bridge from `\cref{res:A.8.5}`~(i) to the canonical semistandard bideterminants); `res:P5.S2.R15.rem` = `EXACT` (all 4 `\LeanRef` claims verified against `DataCoeff.lean`, `RankBoundMonotoneInDimension.lean`, `Wlocal.lean`, `FockSubAdj.lean`, `FockRowAdj.lean`).
- **In-place repairs applied:**
  1. `res:P5.S2.R11`: brought `R` into scope before $\Delta_I$, clarified the tableau parenthetical (listing each row index $\alpha$ with multiplicity $\gamma(\alpha,\beta)$ and defining $K=\nu_1$ / $s_h=\abs{\{\beta:\nu_\beta\ge h\}}$ / $I^{(h)}$), added row-weight homogeneity of each $b_\gamma$ to `(a)` matching `sSBasis`, specified commutative rings in `(b)`, and expanded the proof of `(a)`--`(c)` to make finiteness, canonical semistandard basis triangularity, reflection of column homogeneity under $\Z\hookrightarrow\Q$, non-vanishing $\mathrm{hw}_\nu(E_0)=1$, and $\mathfrak{gl}_{\mathsf r,\Q}$-irreducibility explicit.
  2. `res:P5.S2.R15.rem`: tightened phrasing to "membership of the image of $P(g^{\mathsf T}X)$ in $\Delta_{R_{\mathfrak m}}(N;\lambda)$", made the local-ring Gaussian elimination pivot step self-contained ($(M^{-1}M)_{\gamma,\gamma}=1$ and non-unit + unit = unit in $R_{\mathfrak m}$), ordered `c\in R_{\mathfrak m}` before `c=\zeta-1`, and noted reversal of matrix products under row substitution.
- **Post-repair build (`P5_S2_a_rev2ref`):** `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P5_S2_a.tex" --name P5_S2_a_rev2ref` — **OK, 26 pages**, **0 undefined control sequences**, **0 multiply defined labels**, **0 `"Missing character"` lines**, **0 non-ASCII characters**, **0 overfull boxes > 10pt** (max 9pt), **10 expected external undefined references**.
