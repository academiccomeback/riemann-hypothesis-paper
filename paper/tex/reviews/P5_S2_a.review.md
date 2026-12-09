# Referee Report for `P5_S2_a.tex`

Target file: `E:/Riemann Hypothesis/paper/tex/sections/P5_S2_a.tex`
Evidence file: `E:/Riemann Hypothesis/paper/tex/sections/P5_S2_a.evidence.md`
Blueprint source: `E:/Riemann Hypothesis/paper/blueprint/results_part5.jsonl` (Part V, Section 2, 16 units in file order: `P5.S2.R01` through `P5.S2.R15`)

Pre-repair build (`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P5_S2_a.tex" --name P5_S2_a_ref`):
**OK, 22 pages**, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt, 9 expected external undefined references (`res:A.4.4`, `res:A.6.7`, four `\cref{res:A.8.5}`, `res:P2.S4.R01b`, `res:P3.S4.R01`, `res:P3.S4.R02`).

Summary of pre-repair tallies:
- **Blockers:** 0
- **Majors:** 3 (`P5.S2.R04`, `P5.S2.R08`, `P5.S2.R11`)
- **Wrong / deviating statements:** 5 (1 `WRONG`: `P5.S2.R04`; 4 `DEVIATION`: `P5.S2.R01`, `P5.S2.R03`, `P5.S2.R07`, `P5.S2.R11`)
- **Minors:** 9 units (`P5.S2.R01`, `P5.S2.R02`, `P5.S2.R03`, `P5.S2.R06`, `P5.S2.R07`, `P5.S2.R09`, `P5.S2.R10`, `P5.S2.R12`, `P5.S2.R13`, `P5.S2.R14`, `P5.S2.R15.rem` — 11 minor findings across non-major/non-wrong aspects)

---

## STATEMENT AUDIT

Every numbered environment in `P5_S2_a.tex` (in file order) checked against the first Lean root on its `\Lean` line and its unfolded definitions:

| ID | First `\Lean` root | Verdict | What differed |
|---|---|---|---|
| `res:P5.S2.R01` | `Formalism.E.fock` | **DEVIATION** | First root `Formalism.E.fock` and parts `(a),(c),(d)` match Lean. Three deviations in `(b),(e)`: (1) `Formalism.IndefR.Datum.minorMinus` (`LocalNewformFunction.lean:296-297`) evaluates the $0\times 0$ determinant at `s=0` to `1` even when `\mathsf p>\mathsf M`, whereas line 45 defines $M^-_\tau(\mathsf p,s)=0$ whenever $\mathsf p+s>\mathsf M$; (2) line 52 mutates the given function value $\alpha^\pm_\tau(\mathsf p(\tau)+1):=0$ instead of expressing the boundary factor cleanly via `[s<\mathsf p(\tau)]`; (3) `(b)` restricts $\mathsf N\ge1$ whereas `GlobalTheory.MinorNorm.pol` takes `k : \N`. |
| `res:P5.S2.R02` | `GlobalTheory.MinorNorm.fock_X_mul` | **EXACT** | Exact match across `fock_X_mul`, `fock_prod_mul`, `fock_rename_mul`, `fock_prod_of_supported` (the two-map disjoint renaming statement `fock_rename_mul` implies both single-map injective renaming and finite disjoint-support multiplicativity). |
| `res:P5.S2.R03` | `GlobalTheory.MinorNorm.capelli_hw` | **DEVIATION** | Part `(a)` matches `PI.HookSteps.DetDetId` (column-ordered from `s=1` left to `s=\mathsf N` right with shift `\mathsf N-s`). In `(b)`, `\mathsf N\in\N` is not re-quantified (unbound outside `(a)`), and `(b)` is specialised to polynomial partial derivatives on $\C[z_w]$, whereas `GlobalTheory.MinorNorm.capelli_hw` (`PolarisationOperatorApplyVariable.lean:311-315`) holds for any commutative $\C$-algebra `A`, elements `X_{\gamma\beta}`, and $\C$-derivations `\partial_{\gamma\beta}` satisfying `\partial_{\gamma\beta}(X_{\delta\epsilon})=\delta_{\gamma,\delta}\delta_{\beta,\epsilon}` (without assuming derivations commute). |
| `res:P5.S2.R04` | `GlobalTheory.MinorNorm.fock_del` | **WRONG** | Wrong first Lean root on `\Lean` line: `GlobalTheory.MinorNorm.fock_del` (`PolarisationOperatorApplyVariable.lean:779-815`) is the hook-norm identity for `del v a` (belonging to `R05`), not the recursion identity `GlobalTheory.MinorNorm.fock_det_mul` (`PolarisationOperatorApplyVariable.lean:490-520`) stated in `R04`. Also line 104 restricts $\mathsf N\ge1$ whereas `fock_det_mul` holds for all $\mathsf N\in\N$. |
| `res:P5.S2.R05.L1` | `GlobalTheory.LiftSizeCompare.hookProd_mul` | **EXACT** | Exact match with `hookProd_mul` (`HookREqHookProd.lean:93-95`) and `hookProd_mul_prod` (`HookProd.lean:180-195`). Empty case `\ell=0` gives `1=1`. |
| `res:P5.S2.R05` | `GlobalTheory.MinorNorm.hookNorm` | **EXACT** | Exact match with `hookNorm` and `hookNormBottom` (`PolarisationOperatorApplyVariable.lean:816-849`). |
| `res:P5.S2.R06` | `GlobalTheory.T.fockForm_minorProduct_eq_prod_hookProducts` | **EXACT** | Exact equivalence; `(a)` legitimately abstracts `D.what_2.Tau` to any finite set `\mathcal T_0` and weakens global `Antitone` to non-increasingness on `{1,\dots,\mathsf p(\tau)}` and `{1,\dots,\mathsf q(\tau)}`, holding equally for `D : D7`. |
| `res:P5.S2.R07` | `Formalism.L2.DIV.NumTieH.logHook_eq` | **DEVIATION** | First root `logHook_eq` (`RecBridgeNum.lean:150-202`) is an equality depending on the global bundles `D, L, Del, h0`, whereas `(a)` states the unconditional `young_diagram_hook : RowsHook` and `(b)` states the tuple/point specialisation (`RowsHook` + `hookLower_of` + `logHook_eq`). Also line 203 writes `with \alpha_\ell\ge1` for `\ell\in\N`, leaving `\alpha_0` ill-defined when `\ell=0`. |
| `res:P5.S2.R08` | `Formalism.DivisionValues.young_diagram_factorial` | **EXACT** | Exact match bundling `RowsFactorial` and `RowsPeriod` (`TheoremDivIneqRows.lean:17-51`; `RowsPeriod` holds even without `L_A\ge1, \mathsf w+S\le A, \mathrm{Bl}\le A, \mathsf a_{\mathrm{top}}+\mathsf w\le A, \log\text{-factorial}\le F`). Edge case `\mathsf n=0` valid. |
| `res:P5.S2.R08a` | `Formalism.HermitianLatticesTheory.MassBasic` | **EXACT** | Exact match with `MassBasic` (`StatementMass.lean:56-66`), `genus`/`SameGenus`/`hcompl` (`StatementLat.lean:15-82`), and `IsClassReps`/`autL` (`ThetaLiftIndependence/Statement.lean:132-142`), noting `hcompl` is defined via `Submonoid.closure` (minor tightening to write `multiplicative submonoid generated by` for `S_\fp`). |
| `res:P5.S2.R09` | `Formalism.DivisionValues.rowsStepEOrigin` | **EXACT** | Exact match with `RowsStepEOrigin` (`TheoremDivIneqRowsShift.lean:129-167`), `originRow`, and `originBig` (in `1`-based indexing `1-2i`). Misindexed blueprint root `wire4F_alt` (Part XIV) properly excluded. |
| `res:P5.S2.R10` | `Formalism.GradedWeylDivisibility.weyl` | **EXACT** | Exact match with `weyl`, `dualWeyl`, `hw`, `rowDiv`, `applyWord`, `colAddGen`, `fockQ`, `PI.stdGram`, `PI.MuStd`, `PI.cNu` (all indices properly `1`-based; `N=0` edge case consistent via `1`-dim `\Z\cdot 1` and `\mathrm{hw}_0=1`). Minor local notation clash in `(c)` reusing `\mathsf r` right after `\mathsf r=\mathsf n=N` and C.1 letter `j`. |
| `res:P5.S2.R11` | `Formalism.GradedWeylDivisibility.leadInterlaced` | **DEVIATION** | First root `leadInterlaced` (`StatementC.lean:135-137`) explicitly asserts that any non-zero `P\in\nabla_R(\mathsf r\times\mathsf n;\nu)` over an integral domain has interlaced column-lexicographic leading exponent, which is only implicit via basis triangularity in `R11(a)` (even though `P5_S2_b.tex:120` directly cites `\cref{res:P5.S2.R11}~(a)` for `leadInterlaced`!). Also line 396 omits `s=0` (`\Delta_\emptyset=1`), neither `<_{\mathrm{col\text{-}lex}}` nor "semistandard" is defined explicitly before use, and line 398 writes `\alpha\le\mathsf r` instead of `1\le\alpha\le\mathsf r`. |
| `res:P5.S2.R12` | `Formalism.L2.DIV.weyl_eq_dual_nabla_holds` | **EXACT** | Exact match with `WeylEqDualNabla` (`StatementE.lean:72-75`) + `NablaEqDualWeyl` (`68-70`) in `(a)` and `GramDual` (`gram_matrix_duality`, `GramMatrixDuality.lean`) in `(b)`. |
| `res:P5.S2.R13` | `hook_length_bound` | **EXACT** | Exact match with `PI.HookBound` (`HookBound.lean:21-24`) and `log_hookConst_le_sq_mul_log` (`SlopeMaxOpenOfHookTwoLeV.lean:104-130`). |
| `res:P5.S2.R14` | `standard_slope_lower` | **EXACT** | Exact match with `PI.StdSlopeLow` (`HookBound.lean:25-27`), including `N=0` under `\log 0=0`, `0^0=1`. |
| `res:P5.S2.R15` | `GlobalTheory.Branching.sqRep` | **EXACT** | Exact match with `DomWeight`, `.detShift`, `.natW`, `.spread`, `nablaSq`, `delSq`, `extremal`, `sqAct`, `roundAct`, `sqRep`, `normFock`, `unitaryIncl`, `embGL`, `lastGL`, `smallRep`, `resRep`, `Interlace` (`DataCoeff.lean`, `PrimeDegreeVariant.lean`, `GTDefs.lean`, `FiniteIntertwining.lean`), including left-action transpose `g^{\mathsf T}` in `sqAct` and `g^{-1}` in `roundAct`. |
| `res:P5.S2.R15.rem` | *(None — writer remark)* | **EXACT** | Non-unit explanatory remark for well-definedness, multiplicativity, extremal norm `1`, and unitary invariance (sibling P2/P3/P5 remarks similarly omit `\Origin`/`\Lean`). |

---

## Per-Unit Referee Audit

### `P5.S2.R01` — **minor** (Statement Audit: **DEVIATION**)
- **Lean evidence:**
  - `Formalism.E.fock` (`Formalism/FockGram/StatementFock.lean:9-11`), `Formalism.A.mfact` (`Formalism/SmithDeterminants/StatementGram.lean:10-11`): **PROOF-READ** / **STATEMENT-READ**.
  - `GlobalTheory.MinorNorm.pol`, `minor`, `del` (`PolarisationOperatorApplyVariable.lean:74-77, 721-725`): **PROOF-READ**.
  - `topMinor`, `bottomMinor`, `delTop`, `delBottom` (`BottomMinor.lean:1-89`): **PROOF-READ**.
  - `Formalism.LatticeIndexTer.hookProd` (`StatementSize.lean:35-37`), `hookOf` (`TwistedLevelValues.lean:34-36`): **PROOF-READ**.
  - `minorPlus`, `minorMinus`, `deltaAt`, `delta`, `varF` (`LocalNewformFunction.lean:290-305`): **PROOF-READ**.
- **Check:** For `s\ge 1`, verified Lean's `varF` and Nat subtraction `n - k + \alpha` in `minorMinus`: if `k > n`, at `\alpha = n < k` one has `n - k + n = 0 + n = n`, so row `n` is identically zero and the determinant vanishes; if `p + k > m`, column `k - 1` vanishes. However, at `s = 0` (`k = 0`) and `\mathsf p > \mathsf M`, `minorMinus` is the `0\times 0` determinant (`1`), contradicting line 45 (`0` when `\mathsf p+s>\mathsf M`). Also `(b)` restricts `\mathsf N\ge1` vs `k : \N`, line 52 mutates `\alpha^\pm_\tau(\mathsf p(\tau)+1):=0`, and line 32 writes `H(0)=1`.
- **Exact fix:** Explicitly split `s=0` (`1`) from `1\le s\le\dots` in `M^+_\tau(s)` and `M^-_\tau(\mathsf p,s)`; replace the `\alpha^\pm_\tau(\mathsf p(\tau)+1):=0` mutation with `[s<\mathsf p(\tau)]\,\alpha^+_\tau(s+1)` and `[s<\mathsf q(\tau)]\,\alpha^-_\tau(s+1)` in the display; relax `\mathsf N\ge1` to `\mathsf N\in\N` in `(b)`; clarify `H(())=1` and `H((0,\dots,0))=1`.

### `P5.S2.R02` — **minor** (Statement Audit: **EXACT**)
- **Lean evidence:** `fock_X_mul`, `fock_prod_mul` (`PolarisationOperatorApplyVariable.lean:462-489`), `fock_rename_mul` (`JointHarmonicOfHookNorm.lean:101-114`), `fock_prod_of_supported` (`FockFormMinorProductEqProdHookProducts.lean:29-55`): **PROOF-READ**.
- **Proof & `\LeanRef` check:** Sesquilinearity convention (`\C`-linear first, conjugate-linear second) matches `Formalism.E.fock`. Both `\LeanRef`s (`fock_prod_mul`, `fock_prod_of_supported`) exist and are routine inductions. Minor bug on line 74: `\partial_v(z^\beta)=\beta(v)z^{\beta-\mathbf 1_v}` is ill-typed when `\beta(v)=0`.
- **Exact fix:** On line 74 write `since \partial_v(z^\beta)=\beta(v)\,z^{\beta-\mathbf 1_v} for \beta(v)\ge1 and 0 for \beta(v)=0`.

### `P5.S2.R03` — **minor** (Statement Audit: **DEVIATION**)
- **Lean evidence:** `capelli_hw`, `capelli_step`, `sum_pol_det`, `det_eq_sum_eps` (`PolarisationOperatorApplyVariable.lean:106-327`), `PI.HookSteps.Cap.capelli_determinant_identity` (`CapelliOps.lean:125-127`), `PI.HookSteps.DetDetId` (`DetShiftNormOf.lean:44-47`), `capelli`, `capA` (`CapelliCentralEnveloping.lean:143-147`): **PROOF-READ**.
- **Check:** `(a)` matches `DetDetId` + `capelli` (`List.ofFn` multiplies from `s=1` on the left to `s=\mathsf N` on the right with diagonal shift `\mathsf N-s`). `(b)` omits `\mathsf N\in\N` and specialises `(A, X, \partial)` to `\C[z_w]`, which is weaker than `capelli_hw`. Because `sum_pol_det` and `capelli_step` give a self-contained ~15-line algebraic proof for arbitrary commutative `\C`-algebras `A` and derivations `\partial_{\gamma\beta}` with `\partial_{\gamma\beta}(X_{\delta\epsilon})=\delta_{\gamma,\delta}\delta_{\beta,\epsilon}` (not requiring derivations to commute), we can promote `(b)` to full `capelli_hw` generality while retaining `(a)` via `\cref{res:A.6.7}` and noting the `\C[z_w]` specialisation for `R04`.
- **Exact fix:** State `(b)` in full `(A, X, \partial)` generality with explicit `\mathsf N\in\N` (and `\varepsilon(\rho)=\det(\delta_{\rho(\gamma),\beta})`), specialise to `\C[z_w]` at the end, and prove `(b)` via `sum_pol_det` (swap row `0` and row `u`) + induction on `\ell` (`capelli_step`).

### `P5.S2.R04` — **major** (Statement Audit: **WRONG**)
- **Lean evidence:** `fock_det_mul` (`PolarisationOperatorApplyVariable.lean:490-520`), `det_X_ne_zero` (`521-541`), `fock_del` (`779-815`): **PROOF-READ**.
- **Check:** `\Lean` line lists `GlobalTheory.MinorNorm.fock_del` first; `fock_del` is the `R05` hook-norm identity, NOT `R04` (`fock_det_mul`). Also line 104 writes `\mathsf N\ge1` whereas `fock_det_mul` takes `k : \N`. `\LeanRef{det_X_ne_zero}` verified routine. Computation in lines 111–120 verified.
- **Exact fix:** Put `GlobalTheory.MinorNorm.fock_det_mul` first on `\Lean{...}` and remove `GlobalTheory.MinorNorm.fock_del` (stays in `R05`); change `\mathsf N\ge1` to `\mathsf N\in\N` on line 104 (`\det(I_0)=1\ne0` holds when `\mathsf N=0`).

### `P5.S2.R05.L1` — **correct** (Statement Audit: **EXACT**)
- **Lean evidence:** `hookProd_mul` (`HookREqHookProd.lean:1-106`), `hookProd_mul_prod` (`HookProd.lean:180-195`): **PROOF-READ**.
- **Check:** Double induction on `\ell` and `\alpha_\ell`, empty case `\ell=0`, and arm/leg preservation under column-1 removal are completely verified.

### `P5.S2.R05` — **correct** (Statement Audit: **EXACT**)
- **Lean evidence:** `hookNorm`, `hookNormBottom`, `fock_del`, `partition_induction`, `del_addCol`, `pol_del`, `hookProd_addCol` (`PolarisationOperatorApplyVariable.lean:550-852`): **PROOF-READ**.
- **Check:** Verified telescoping product on line 164 (`\alpha_i+\ell-i+1` times telescoping ratio `(\alpha_i-i+K+1)/(\alpha_i-i+\ell+1)`), row-reversal `\tau_s(\gamma)=s+1-\gamma` turning `\Delta_s(v)` into `\pm\Delta^{\mathrm{bot}}_s`, and both `\LeanRef`s (`del_addCol`, `pol_del`).

### `P5.S2.R06` — **minor** (Statement Audit: **EXACT**)
- **Lean evidence:** `fockForm_minorProduct_eq_prod_hookProducts` (`...Statement.lean:10-12`), `fock_delta`, `fock_deltaAt`, `deltaAt_eq`, `embTop_ne_embBot` (`FockFormMinorProductEqProdHookProducts.lean:66-204`), `hookOf_pos_log` (`HookProductPosLogEq.lean:1-125`), `DV.logHook` (`KernelPlaceMeanBound.lean:9-12`): **PROOF-READ**.
- **Check:** Both `\LeanRef`s (`embTop_ne_embBot`, `deltaAt_eq`) verified routine. Minor C.1 letter clash in proof line 193 using `n\in\N` in `\Gamma(n+1)=n!`.
- **Exact fix:** Replace `n\in\N` on line 193 by `c\in\N` (`\Gamma(c+1)=c!`).

### `P5.S2.R07` — **minor** (Statement Audit: **DEVIATION**)
- **Lean evidence:** `young_diagram_hook` (`YoungDiagramHook.lean:386-423`), `RowsHook` (`TheoremDivIneqRows.lean:52-55`), `hookLower_of` (`NumbersLemmas.lean:515-543`), `logHook_eq` (`RecBridgeNum.lean:150-202`), `DV.aPlusQ`, `DV.sigPar`, `DV.aPlusQ_eq` (`DataKap.lean:13-65`), `DV.logHook` (`KernelPlaceMeanBound.lean:9-12`): **PROOF-READ**.
- **Check:** All 1-based shifts in line 207 verified (`-(n_V-1-2(\text{i}_0))/2 = -(n_V+1-2i)/2`, `-b_{i-(k-1)}`, `DV.logHook` has `\log\Gamma(\alpha_i+\ell-i+1)`). However, first `\Lean` root `logHook_eq` bundles `D, L, Del, h0` and is only an equality, whereas `young_diagram_hook : RowsHook` is the unbundled core inequality `(a)`; and line 203 writes `\alpha_\ell\ge1` for `\ell\in\N`, which is ill-defined when `\ell=0`.
- **Exact fix:** Put `Formalism.DivisionValues.young_diagram_hook` first on `\Lean{...}` (before `RowsHook`, `hookProd_mul_prod`, `logHook_eq`, `hookLower_of`, `DV.logHook`); replace `with \alpha_\ell\ge1` on line 203 by `with \alpha_i\ge1 for all 1\le i\le\ell`.

### `P5.S2.R08` — **major** (Statement Audit: **EXACT**)
- **Lean evidence:** `young_diagram_factorial`, `young_diagram_period`, `W8.pair_abs`, `ph_sub_ph_le_mul_log` (`YoungDiagramHook.lean:1-376`), `RowsFactorial`, `RowsPeriod`, `IsRowsOff`, `IsRowsTop` (`TheoremDivIneqRows.lean:17-51`), `Interlaced`, `ph` (`StatementSize.lean:1-20`): **PROOF-READ**.
- **Proof check:** Line 256 (proof item (2)) contains two mathematical errors:
  1. **Sign error:** `\varphi(y_1)-\varphi(y_2)-(y_1-y_2)\log y_1` equals `y_2\log(y_1/y_2)-(y_1-y_2)` (NOT `(y_1-y_2)-y_2\log(y_1/y_2)`, which has the opposite sign and is `\ge 0`!).
  2. **False inequality at `y=0`:** Printed `-y'\log y'+y'\le 0\le \eta_0 L_A` is **false** for `y'=1` (where LHS is `1>0`) and `y'=2` (where LHS is `2-2\log 2>0`). Following `YoungDiagramHook.lean:88-100`, since `y'\in\N` gives `\log y'\ge 0`, we have `\varphi(0)-\varphi(y')=y'-y'\log y'\le y'=\abs{0-y'}\le\eta_0\le\eta_0 L_A` using `L_A\ge1` and `\eta_0\ge\abs{0-y'}\ge0`.
  Also in `(b)` line 272, note `0\le c'_1\le S` gives `S\ge0` so `y_0\le\mathsf w\le\mathsf w+S\le A`. `\LeanRef{pair_abs}` verified routine once item (2) is corrected.
- **Exact fix:** Rewrite line 256 with `y_2\log(y_1/y_2)-(y_1-y_2)\le0` and `y'-y'\log y'\le y'=\abs{0-y'}\le\eta_0\le\eta_0 L_A`; add `(since 0\le c'_1\le S gives S\ge0)` on line 272.

### `P5.S2.R08a` — **correct** (Statement Audit: **EXACT**)
- **Lean evidence:** `MassBasic` (`StatementMass.lean:56-66`), `isom`, `gmap`, `hcompl`, `loc`, `SameGenus`, `genus` (`StatementLat.lean:15-82`), `IsClassReps`, `autL` (`ThetaLiftIndependence/Statement.lean:132-142`), `exists_classReps`, `mass_eq_sum`, `shortVectors`, `classSetFinite_core`: **PROOF-READ** / **STATEMENT-READ**.
- **Check:** Matches `\Origin{C}` (`\cref{res:A.4.4}`). Tiny optional tightening on line 279: describe `S_{\fp}` as "the multiplicative submonoid generated by" the stated set to match `Submonoid.closure` in `hcompl` literally.

### `P5.S2.R09` — **minor** (Statement Audit: **EXACT**)
- **Lean evidence:** `rowsStepEOrigin` (`FinalW.lean:29-30`), `RowsStepEOrigin`, `originRow`, `originBig`, `RowsOriginOff`, `RowsOriginTop` (`TheoremDivIneqRowsShift.lean:100-167`), `RowsStepE` (`TheoremDivIneqRows.lean:56-81`), `young_diagram_step`, `top_nonneg`, `off_nonneg`, `arith_fact_top`, `arith_fact_off`, `arith_per` (`YoungDiagramHook.lean:432-549`), `origin_rewrite`, `young_diagram_step_origin` (`YoungDiagramTopExact.lean:10-296`): **PROOF-READ**.
- **Check:** All `\LeanRef`s (`arith_fact_top`, `arith_fact_off`, `arith_per`, `origin_rewrite`) verified routine, and all index-shift algebra verified. Minor proof error on line 331: `Notice that interlacing implies 0\le S_c and 0\le\mathrm{Bl}` — `0\le\mathrm{Bl}` follows from `\mathrm{blk}_{j,\rho}\subseteq\N` and `\sum_{y\in\mathrm{blk}_{j,\rho}}y\le\mathrm{Bl}`, NOT from interlacing. Also lines 348/356 call `(\mathsf j(j)-1)t` by `s_j^{\mathrm{sh}}` while lines 359–368 call the same quantity `T_j`.
- **Exact fix:** Correct line 331 (`Interlacing implies 0\le S_c, and \mathrm{blk}_{j,\rho}\subseteq\N with \sum\mathrm{blk}_{j,\rho}\le\mathrm{Bl} implies 0\le\mathrm{Bl}`); unify `s_j^{\mathrm{sh}}` and `T_j` as `T_j`.

### `P5.S2.R10` — **minor** (Statement Audit: **EXACT**)
- **Lean evidence:** `weyl`, `dualWeyl`, `hw`, `rowDiv`, `applyWord`, `colAddGen` (`StatementA.lean:16-74`), `fockQ` (`StatementB.lean:12-14`), `PI.stdGram`, `PI.MuStd`, `PI.cNu` (`HookBound.lean:7-20`): **PROOF-READ**.
- **Check:** All definitions exact (`N=0` consistent). Minor notation clash in `(c)` line 389 reusing `\mathsf r` for the basis rank immediately after setting `\mathsf r=\mathsf n=N`, and C.1 reserved letter `j` in `(e_i,e_j)`.
- **Exact fix:** Replace `\mathsf r` in `(c)` line 389 by `\mathsf r_1` and index `j` by `l`.

### `P5.S2.R11` — **major** (Statement Audit: **DEVIATION**)
- **Lean evidence:** `leadInterlaced`, `colLex`, `Interlaced`, `InterlacedAt`, `ColLexInitMinor` (`StatementC.lean:9-138`), `sSBasis`, `SSBasis`, `ssIdx`, `sSIdxFinite` (`StatementD.lean:9-33`, `SSBasis.lean:10-68`, `SSYTExists.lean:1-64`, `FinalD.lean:17-18`), `DualWeylMap`, `DualWeylIntRat`, `WeylLeDual`, `weylEqNablaQ`, `we_nabla_fg`, `we_span_weyl` (`StatementA.lean`, `FinalB.lean`, `WeTransposeWordTransposeWord.lean`): **PROOF-READ**.
- **Check:** First `\Lean` root `leadInterlaced` is NOT explicitly stated in `R11(a)` (though `P5_S2_b.tex:120` directly cites `\cref{res:P5.S2.R11}~(a)` for it!); `1\le s\le\mathsf n` on line 396 excludes `s=0` (`\Delta_\emptyset=1`); `<_{\mathrm{col\text{-}lex}}` and "semistandard bideterminants" are not defined before use; line 398 writes `\alpha\le\mathsf r` instead of `1\le\alpha\le\mathsf r`. Checked `colLex` (`cmIdx`) explicitly: lexicographic comparison compares column `1,\dots,\mathsf n` in increasing order, and within each column rows `1,\dots,\mathsf r` from top to bottom.
- **Exact fix:** Allow `0\le s\le\mathsf n` (`\Delta_\emptyset=1`); define `<_{\mathrm{col\text{-}lex}}` and semistandard bideterminants (`s_1\ge\dots\ge s_K\ge1`, `I^{(h)}_1<\dots<I^{(h)}_{s_h}`, `I^{(1)}_\beta\le\dots\le I^{(\nu_\beta)}_\beta`); explicitly state `leadInterlaced` in `(a)` (that every non-zero `P\in\nabla_R(\mathsf r\times\mathsf n;\nu)` has interlaced column-lexicographic leading exponent); write `1\le\alpha\le\mathsf r`.

### `P5.S2.R12` — **minor** (Statement Audit: **EXACT**)
- **Lean evidence:** `weyl_eq_dual_nabla_holds`, `nabla_eq_dual_weyl_holds`, `we_fock_word` (`WeTransposeWordTransposeWord.lean:61-254`), `WeylEqDualNabla`, `NablaEqDualWeyl`, `idFrame`, `LowerTri` (`StatementE.lean:9-75`), `hwNe` (`HighestWeightVectorNeZero.lean:8-21`), `fockQPos` (`FockQPos.lean:10-12`), `fockQRowDivAdj` (`FockQRowDivAdj.lean:1-174`), `dualLattice` (`DualLattice.lean:1-290`), `gram_matrix_duality` (`GramMatrixDuality.lean:1-219`): **PROOF-READ**.
- **Check:** Confirmed `fockQPos` and `fockQRowDivAdj` are genuinely routine (`\LeanRef`s verified at proof level). Minor errors in proof:
  1. Line 422 writes `\mathrm{hw}_\nu(I_N)=1\ne0`, using `N` which is NOT in scope in `R12(a)` (only `\mathsf n\le\mathsf r` are in scope; `N` belongs to `(b)`).
  2. Line 422 attributes `\Z`-valuedness on `\Delta_\Z\times\nabla_\Z` directly to `fockQRowDivAdj`, whereas `fockQRowDivAdj` only proves contravariance `(E_{\alpha,\beta}^{(c)})^\ast=E_{\beta,\alpha}^{(c)}`, and it is uniqueness of the normalised contravariant form on the irreducible `\GL_{\mathsf r,\Q}`-module `V` combined with `\cref{res:A.8.5}` (Jantzen II.8) that yields `\Z`-valuedness and `\nabla_\Z=\Delta_\Z^\vee`.
  3. Line 417 uses C.1 reserved letter `k` in `e_k, e'_k`; line 437 silently uses symmetry of `G'^{-1}`.
- **Exact fix:** Change `(e_i,e_k)` / `(e'_i,e'_k)` on line 417 to `(e_i,e_l)` / `(e'_i,e'_l)`; change `I_N` on line 422 to the `\mathsf r\times\mathsf n` matrix `(\delta_{\alpha,\beta})_{1\le\alpha\le\mathsf r,\,1\le\beta\le\mathsf n}`; clarify contravariance vs `\cref{res:A.8.5}`; note `(G'^{-1})^{\mathsf T}=G'^{-1}` on line 437.

### `P5.S2.R13` — **minor** (Statement Audit: **EXACT**)
- **Lean evidence:** `hook_length_bound` (`OrbitalBoundsConclusion/HookBound.lean:6-7`), `PI.HookBound` (`HookBound.lean:21-24`), `log_hookConst_le_sq_mul_log` (`SlopeMaxOpenOfHookTwoLeV.lean:104-130`): **PROOF-READ**.
- **Exact fix:** On line 452 explicitly note `\pos{\nu_s-\nu_{s+1}}=\nu_s-\nu_{s+1}` since `\nu` is non-increasing.

### `P5.S2.R14` — **minor** (Statement Audit: **EXACT**)
- **Lean evidence:** `standard_slope_lower` (`OrbitalBoundsConclusion/StdSlopeLow.lean:6-9`), `PI.StdSlopeLow` (`HookBound.lean:25-27`), `stdSlopeLow_of`, `nabla_gram_lower_bound`, `factorial_mul_det_sq`, `monomial_factorization_lower`, `nabla_operator_basis` (`StdSlopeLowOf.lean`, `NablaGram.lean`, `MonomialFactorizationLower.lean`, `NablaOperatorBasis.lean:1-14`): **PROOF-READ**.
- **Check:** All three `\LeanRef`s verified routine. Minor improvements: avoid C.1 letter `r` in `\mathsf r` (use `\mathsf r_1`, matching `R12(b)`), deduce `Vv=0` explicitly from `v^{\mathsf T}(V^{\mathsf T}V)v=\sum_\gamma(Vv)_\gamma^2=0`, and note `0\log 0=0` when `N=0` on line 498.

### `P5.S2.R15` — **minor** (Statement Audit: **EXACT**)
- **Lean evidence:** `DomWeight`, `.detShift`, `.natW`, `.spread`, `nablaSq`, `delSq`, `extremal`, `sqAct`, `roundAct`, `normFock` (`DataCoeff.lean:1-139`), `Formalism.REAL.fockF` (`FockPairGl.lean:9-11`), `embGL`, `lastGL`, `Interlace` (`PrimeDegreeVariant.lean:14-31`), `PI.lastGL` (`GTDefs.lean:11-13`), `sqRep`, `unitaryIncl`, `smallRep`, `resRep` (`FiniteIntertwining.lean:14-104`): **PROOF-READ**.
- **Exact fix:** Cross-reference `\cref{res:P5.S2.R15.rem}` at lines 517 and 522 so the module-stability / linear-representation and `\U(N)`-invariance claims inside the `definition` environment visibly point to their proof in the immediately following remark.

### `P5.S2.R15.rem` — **minor** (Statement Audit: **EXACT**)
- **Lean evidence:** `factSqStable`, `factSqActMul`, `bridge_normFock_extremal_holds`, `factNormFockUnitary` (`RankBoundMonotoneInDimension.lean:861-949`), `weyl_module_GL_stable`, `wlocal_global`, `wlocal_local`, `wlocal_eval_rowGen` (`Wlocal.lean:1-575`): **PROOF-READ**.
- **Check:** Line 537 falsely claims that commuting with column additions explains why `g\cdot_\lambda` preserves `\Delta_R(N;\lambda)`. In Lean (`Wlocal.lean`), preservation of `\Delta_R` (`WeylGLStable`) is proved by localising at each maximal ideal `\mathfrak m\subset R` and factoring `\GL_N(R_{\mathfrak m})` into diagonal matrices and elementary matrices `I_N+c\,e_{\alpha,\beta}` (`\alpha\ne\beta`), where `I_N+c\,e_{\beta,\alpha}` acts on `R[X]` as evaluation at `T=c` of `\mathrm{rowgen}_{\alpha,\beta}=\sum_{s\ge0}T^s E_{\alpha,\beta}^{(s)}`. Because this is a real argument (`Wlocal.lean`, 576 lines) rather than a routine check, sketch those exact key steps in `R15.rem` before citing `\LeanRef{factSqStable}` for the scalar-determinant assembly. Also clarify `g^{-1}\cdot_{\mathrm{row}}` adjointness in unitary invariance.
