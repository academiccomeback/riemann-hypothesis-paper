# Statement audit, batch P7_g

File: `paper/tex/sections/P7_S7_g.tex` (Local Theorem I, unit `P7.S7.R13`, with `L1`–`L24`, `L16a`, `R0`, `R1`, and `Ledger`).
Source of truth: `lean-archive/lean/src` (read only).

Method: every numbered result carrying `\label{res:<id>}` (excluding `res:P7.S7.R13.Ledger`, 28 labelled items in all) was compared against the Lean declaration named first on its `\Lean` line (using `analysis/rhq.py` `sig`/`src`/`file`) and by reading the underlying Lean definitions and companion roots (`ObjPol.lean`, `ObjSeg.lean`, `UnramifiedQuadraticSetting.lean`, `IsResidueClassZero.lean`, `SmallOrderPrimes.lean`, `FlipOneThree.lean`, `ProjectionLemmaBaseLevel.lean`, `HermitianTensor.lean`, `PlaneCountTheoremWithConstants.lean`, and `ColumnSpanDensity/*.lean`). Where a statement includes remarks or cross-references (`L16a`, `R0`, `R1`), those were audited against the same Lean sources and cross-referenced sections (`P7_S7_a.tex`, `P7_S7_h.tex`, `P7_S7_i.tex`, `P7_S8.tex`, `P14_S3_a.tex`).

Verdict rubric:
- `EXACT` = matches the first Lean root, or states a stronger / more explicit form covered and proved in the text (or uses a companion root already documented in `R0`), with all totality conventions and edge cases handled.
- `DEVIATION` = differs from Lean (added restriction, omitted linearity/truncation/totality/edge-case convention, undefined local symbol, or inaccurate remark/cross-reference), while still true or repairable without changing the theorem's truth.
- `WRONG` = false or ill-defined on part of the stated parameter range.

Totals: **28** results audited (`L1`–`L16`, `L16a`, `L17`–`L24`, `R13`, `R0`, `R1`). **20 EXACT** (4 stronger than the Lean root, proved in print), **7 DEVIATION**, **1 WRONG**.
Statements corrected: **8** (`L1`, `L12`, `L14`, `L16`, `L16a`, `L17`, `R0`, `R1`), plus the `Conventions` paragraph to allow non-dominant $\lambda_0$ matching `L1(b)` and `L14`.
`needs_proof_repair`: none (`[]`); `L1` and `L16` are definitions, `L16a`, `R0`, `R1` are remarks, `L12` has its proof in `Ledger` (L3), and the edits to `L14` and `L17` only drop unused hypotheses so the printed proofs remain valid verbatim.

Original file before edits: `paper/tex/build/scratch_audit_P7_g/orig/P7_S7_g.tex`.
Recompilation after final edits (`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P7_S7_g.tex" --name P7_S7_g_audit`):
`OK  P7_S7_g_audit  pages=29`, `undefined references (expected for other sections): 47 | undefined control sequences: 0 | multiply defined labels: 0 | overfull boxes > 10pt: 10 (max 93pt)`.

## Summary Table

| id | first Lean root | verdict | what differed | what was changed |
|---|---|---|---|---|
| `P7.S7.R13.L1` | `Formalism.MainNotions.G.FactorsLE` | **WRONG** | Under standing $k\ge1$, `(c)` ($\phi(\alpha,\beta)(y)=(\alpha_y,0,\dots,0,-\beta_y)$) and `(d)` ($\nabla(d^+_y,0,\dots,0)\otimes\nabla(0,\dots,0,-d^-_y)$) are ill-defined at $k=1$ (Lean `flatW`, `letterWt` give 1-tuples $(\alpha_y)$, $(d^+_y)$, $(-d^-_y)$); `(a)` assumed $b$ is $O$-linear in the 2nd variable (absent in `FactorsLE`); `(b)` (and `Conventions`) restricted $\mathrm{CL}^\lambda$, $\mathrm{Fac}^\lambda$, $V_\lambda$ to dominant $\lambda$ (Lean defines them for any weight, needed by `L14`) | Fixed `(c)` and `(d)` with the $k=1$ 1-tuple definition; dropped "$O$-linear in the second variable" in `(a)`; changed "dominant weight $\lambda$" to "weight $\lambda$" in `(b)` and in `Conventions` |
| `P7.S7.R13.L2` | `...Pf.restEdgeCount` | **EXACT** (stronger) | Lean (`RestEdgeCount`, `RestEdgeCountSrc`) proves $\ge \mathrm{gs}_k$; text characterizes all edges and proves $=\mathrm{gs}_k$ (noting Lean proves $\ge\mathrm{gs}_k$) | none |
| `P7.S7.R13.L3` | `...Pf.rho_lower_bound_large_conductor` | **EXACT** | `RhoLowerBoundLargeConductor` agrees clause by clause | none |
| `P7.S7.R13.L4` | `...Pf.rho_upper_bound_small_depth` | **EXACT** (stronger) | First root uses `(\mathrm{CL}, \mathrm{CL}')`; text includes "(in particular, ...)" corresponding to `nLeD_all` (`(\mathrm{CL}, R'_e)`), proved in print | none |
| `P7.S7.R13.L5` | `...Pf.restEdge` | **EXACT** | `(a)`=`RestFunct`, `(b)`=`lc_main`, `(c)`=`RestEdge` and `nEdge` | none |
| `P7.S7.R13.L6` | `...Pf.lpRingIndep_of''` | **EXACT** | Matches `RestRSIso` + `LPRingIndep` | none |
| `P7.S7.R13.L7` | `...Pf.restDims_of` | **EXACT** | `(a),(b)`=`RestDims`, `(c)`=`sum_dimensions_flattened_weights` ($k\ge2$) | none |
| `P7.S7.R13.L8` | `...Pf.KP.blockSplit` | **EXACT** | Matches `KP.blockSplit` | none |
| `P7.S7.R13.L9` | `...Pf.lattice_maps_of_functor_comparison` | **EXACT** | Matches `RhoSumLatticeMaps` ($k\ge3$) | none |
| `P7.S7.R13.L10` | `...Pf.rho_sum_bound_of_maps_splitting` | **EXACT** | Matches `RhoSumLowerBoundEdge` ($D\ge0$) | none |
| `P7.S7.R13.L11` | `...Pf.tensor_bound_of_order_bound` | **EXACT** (stronger) | `ResidueClassCount` takes `IsBaseWeight TT aw bw ccl lam0`; text assumes only $\abs{\lambda_0(y)_i}\le c_{\mathrm{cl}}$ off $\Top$, proved in print | none |
| `P7.S7.R13.L12` | `...Pf.cloud_maps_of_contraction` | **DEVIATION** | `RestCloudMaps`: `N` ($|\Top|$) was used in `Ne_1`, `2Nc_cl <= c_2`, `c_2 - 2Nc_cl` without definition (fault (e)); `U_b`, `L_a` were called "maps" instead of "$\mathcal K_O$-linear maps" (`→ₗ[R.Kf]`) | Added $N=\abs{\Top}$ and "$\mathcal K_O$-linear maps" for $U_b, L_a$ |
| `P7.S7.R13.L13` | `...Pf.lemmaSMat` | **EXACT** | `(a)`=`LemmaSMat`, `(b)`=`LatRetract` | none |
| `P7.S7.R13.L14` | `...Pf.cloud_count` | **DEVIATION** | `cloud_count` assumes `IsDominant H` and `IsDominant Hp`, not `IsDominant lam`; text required $\lambda$ to be dominant (fault (b)) (also `omega_b <= omega^*` in $\Z$ vs `ka b : ℕ`, stronger & proved) | Changed "dominant weights $H,H',\lambda$" to "dominant weights $H,H'$, a weight $\lambda$" |
| `P7.S7.R13.L15` | `...Pf.cloud_bound_of_maps` | **EXACT** | Matches `CloudWeightLowerBound` (now inherits $N=\abs{\Top}$ cleanly from `L12`) | none |
| `P7.S7.R13.L16` | `...Pf.Dat` | **DEVIATION** | `Dat` allows arbitrary $a\in\R$ (text restricted to $a\ge0$); `t_0`'s sum over odd $y\in\Top$ left `d(y), y^-` undefined when $N_e=0$ (Lean `t0G4` sums over `Fin 0`, giving $0$; fault (a)/(e)); $\mathsf u_0, e_1, J, t^*$ use `ℕ`-truncated ceiling/floor (`⌈·⌉₊`, `⌊·⌋₊`), not noted; totality conventions ($0/0$, $\log 0$, $\log_p$ for $p\le1$) omitted outside `(I)` | Allowed $a\in\R$; added $\N$-truncation for $\mathsf u_0, e_1, J, t^*$ and totality conventions ($0/0$, $\log 0$, $\log_p$ at $p\le1$); specified sum in $t_0$ is $0$ when $N_e=0$ |
| `P7.S7.R13.L16a` | `...AdmB` (remark) | **DEVIATION** | Stated "for every datum $\Xi$", whereas `L16` requires $k\ge2$ and `admB2`/`admB3` carry `[NeZero m]` ($k\ge2$) | Added "with $k\ge2$" |
| `P7.S7.R13.L17` | `...Pf.thrLP` | **DEVIATION** | Prefixed `(F1)`–`(F5)` with "(for every setting):"; neither `thrLP` nor `thrFM` (`FactsLP`, `FM`) takes a setting (vacuous when no setting exists; fault (b)) | Removed "(for every setting)" |
| `P7.S7.R13.L18` | `...Pf.midLP_of` | **EXACT** | Matches `MidLP` | none |
| `P7.S7.R13.L19` | `...Pf.keyIneq_of` | **EXACT** | Matches `KeyIneq` | none |
| `P7.S7.R13.L20` | `...Pf.avg_of` | **EXACT** | Matches `Avg` | none |
| `P7.S7.R13.L21` | `...Pf.meanX_of` | **EXACT** | Matches `MeanX` (`N\ge1` follows from `(F3)`) | none |
| `P7.S7.R13.L22` | `...Pf.mean_of` | **EXACT** | Matches `ColumnSpanNumericalFacts -> MeanX/Avg -> meanKap` | none |
| `P7.S7.R13.L23` | `...Pf.theorem_I_closed_form_holds` | **EXACT** (stronger) | `SecondPartClosed` assumes `AdmBE D`; printed assumes only $(\mathcal A)$, proved in print and documented in `R0(iii)` | none |
| `P7.S7.R13.L24` | `Formalism.MainNotions.G.first_theorem_admitted_closed` | **EXACT** | Lean theorem takes `(h70 : ExtremalProjectorTools) (h : Loc8All) (D : D7)` and yields `AdmBE D`; proof cites `R40` for the local model inputs and specializes `AdmBE` to $(\mathcal A)$ via `Ledger` (L5) | none |
| `P7.S7.R13` | `...Pf.theorem_I_closed_form_holds` (2nd root: `first_theorem_threshold_functions`) | **EXACT** | First Lean root is `L23`; printed theorem matches the 2nd root `first_theorem_threshold_functions` (`Conclusion2` unfolded, with `(h70 : ExtremalProjectorTools) (h : Loc8All)` supplied by `R40`/`L24`), as explained in `R0(iii)` | none |
| `P7.S7.R13.R0` | (remark) | **DEVIATION** | `(iii)` cited `R40` in `L5` (actually `L9`, not `L5`) and described the printed theorem inaccurately as "unconditional form (fourth name ...)" without noting the second/third roots or `R40` hypotheses | Replaced `L5` with `L9` and corrected the description of the 2nd–4th Lean roots and `R40` |
| `P7.S7.R13.R1` | `Formalism.MainNotions.AuxBlock8.adm7` (remark) | **DEVIATION** | `adm7`/`adm8` exclude `InBand0` ("not in the inner band", not "outside the bands"), use `winB` (`[b', b' + N*x^eps*La(K)b'/k]`, whereas `[b_l, b_u]` was undefined at a point, fault (e)), and use `\lceil t_I\rceil_+`; also falsely cited `P7.S7.R41` as "the gain link" and claimed `(adm7)`, `(adm8)` are "not used in this section" | Corrected to "not in the inner band", defined `b_l, b_u` via `W_B`, added `\lceil t_I\rceil_+` and good-orbit hypotheses, and fixed cross-references to `P7.S8.R08` and `P7.S7.R13` |

## Lean Evidence for WRONG and DEVIATION Results

### `P7.S7.R13.L1` (WRONG: ill-defined at $k=1$, extra assumptions; corrected)

- `FactorsLE` (`Formalism/SharpRestriction/GrowthBounds/ObjSeg.lean:411-416`):
  ```lean
  def FactorsLE {O Kf V V' : Type*} ... (p : ℕ) (be : V → V' → Kf)
      (A : Submodule O V) (A' : Submodule O V') (n : ℕ) (D : ℝ) : Prop :=
    n = 0 ∨ ∃ (x : Fin n → V) (y : Fin n → V'), (∀ i, x i ∈ A) ∧ (∀ i, y i ∈ A') ∧
      ∃ (z : O) (M : Matrix (Fin n) (Fin n) O), z ≠ 0 ∧ vLEO p z D ∧
        ∀ i j, ∑ l, be (x i) (y l) * algebraMap O Kf (M l j) = if i = j then algebraMap O Kf z else 0
  ```
  `be` is an arbitrary function `V → V' → Kf` with no $O$-linearity hypothesis.
- `CCL`, `CCL'`, `FacL`, `RhoL`, `dL` (`ColumnSpanDensity/RhoLowerBoundLargeConductor.lean:36-55`) accept any `(lam0 : Fin n' → Fin (m + 1) → ℤ)`, not only dominant weights; similarly `V_{\lambda_0}`, `HL(L)`, `HL_e` in `P7.S7.R01` are defined for all weights (giving $0$ when non-dominant). Updating `Conventions` and `L1(b)` is needed so `L14` remains well-defined when dominance of $\lambda$ is dropped.
- `flatW` (`ColumnSpanDensity/RhoLowerBoundLargeConductor.lean:60-62`):
  ```lean
  def flatW {n' : ℕ} (m : ℕ) {TT : Finset (Fin n')} (al be : TT → ℕ) : Fin n' → Fin (m + 1) → ℤ :=
    fun s i => if h : s ∈ TT then
      (if i = 0 then (al ⟨s, h⟩ : ℤ) else if i = Fin.last m then -(be ⟨s, h⟩ : ℤ) else 0) else 0
  ```
  `letterWt` (`ObjSeg.lean:344-345`):
  ```lean
  def letterWt (m : ℕ) (d : ℕ) (vec : Bool) : Fin (m + 1) → ℤ :=
    if vec then (fun i => if i = 0 then (d : ℤ) else 0) else (fun i => if i = Fin.last m then -(d : ℤ) else 0)
  ```
  Under the standing hypothesis $k\ge1$ ($k=m+1$), at $k=1$ ($m=0$) `Fin.last 0 = 0`, so `flatW` gives the 1-tuple $(\alpha_y)$ (matching `if i = 0`) and `letterWt` gives $(d^+_y)$ and $(-d^-_y)$. The printed formulas `(\alpha_y,0,\dots,0,-\beta_y)` and `\nabla(d^+_y,0,\dots,0)\otimes\nabla(0,\dots,0,-d^-_y)` had length $\ge 2$. Fixed in `(c)` and `(d)` with an explicit $k=1$ clause. No proof repair needed (`L1` is a definition).

### `P7.S7.R13.L12` (DEVIATION: undefined `N`, missing linearity; corrected)

`RestCloudMaps` (`ColumnSpanDensity/CloudPropOfMapsRetractionBasis.lean:10-33`):
```lean
∃ (nb : ℕ) (io : Vsp R.Kf (flatW (mm + 1) A B) →ₗ[R.Kf] ...)
  (U : Fin nb → Vsp R.Kf (flatW (mm + 1) A B) →ₗ[R.Kf] Vsp R.Kf lam0)
  (L : Fin nb → Vsp R.Kf lam0 →ₗ[R.Kf] ...)
  (ka : Fin nb → ℕ),
  ... ∧ (∀ b, ka b ≤ TT.card * ⌈kappaOneExponent p a (mm + 1)⌉₊) ∧ ... ∧
  ∀ t c₂ : ℕ, 2 * TT.card * ccl ≤ c₂ → ...
```
In `L12`, $N$ appeared in $Ne_1$, $2Nc_{\mathrm{cl}}\le c_2$, and $c_2-2Nc_{\mathrm{cl}}$ without having been defined in `Conventions` or in `L12` (it had only been defined locally inside `L9`), and `U_b`, `L_a` were called "maps" rather than "$\mathcal K_O$-linear maps" (`L_a` needs $\mathcal K_O$-linearity so that $G\circ L_a\in V_{\lambda_0}^\vee$). Added $N=\abs{\Top}$ and $\mathcal K_O$-linearity of $U_b, L_a$. Proof of `L12` is `Ledger` (L3).

### `P7.S7.R13.L14` (DEVIATION: extra dominance hypothesis on $\lambda$; corrected)

`cloud_count` (`ColumnSpanDensity/CloudCount.lean:30-42`):
```lean
theorem cloud_count (hS : LemmaSMat) (hRet : LatRetract) (hBP : BePerfect) (hD3 : DualHeightBasis)
    (H Hp lam : Fin n' → Fin (m + 1) → ℤ) (hdH : IsDominant H) (hdHp : IsDominant Hp) ...
```
Lean assumes dominance only for $H$ and $H'$, not for $\lambda$. The printed proof of `L14` never uses dominance of $\lambda$ (it only uses `DualHeightBasis`, `BePerfect` for $H, H'$ and the hypotheses on $U_b, L_a$). Dropped "dominant" on $\lambda$ (no proof repair needed). Note also that Lean has `(ka : Fin nb → ℕ)`, whereas `L14` allows arbitrary integers $\omega_b\le \omega^*$; this is a harmless, proved strengthening (the proof only needs $\omega^*-\omega_a\ge 0$).

### `P7.S7.R13.L16` (DEVIATION: missing domain/truncation/totality/edge-case clauses; corrected)

`Dat` (`ColumnSpanDensity/RhoLowerBoundLargeConductor.lean:83-100`, `118-135`), `ObjSeg.lean:439-442`:
- `ar : ℝ` is arbitrary in `Dat` (`a := ⌈X.ar⌉₊`), whereas `L16` assumed $a\ge0$.
- `u0c`, `kap1c`, `Jn`, `tStar` all use Mathlib's $\N$-truncated `⌈·⌉₊` / `⌊·⌋₊`, replacing negative values by $0$, whereas `L16` only stated this for $\hat a, \ell_b, u_a, u_b$.
- Because `Dat` does not assume $(\mathrm I)$, `L16`'s formulas divide by $0$ or take $\log 0$ or $\log_p$ at $p\le1$ outside $(\mathrm I)$; Lean uses $x/0=0$ and $\log 0=0$.
- Crucially, $N_e$ can be $0$ in `L16` (only $k\ge2$ is assumed), leaving $d(y)$ and $y^-$ undefined in $t_0(\alpha,\beta)$; Lean's `t0G4` (`ObjSeg.lean:440-441`) sums over `j : Fin (numSeg TT) = Fin 0`, giving $0$.
Corrected all four in `L16`. No proof repair needed (`L16` is a definition).

### `P7.S7.R13.L16a` (DEVIATION: omitted $k\ge2$; corrected)

Both `admB2` and `admB3` (`ProjectionLemmaBaseLevel.lean:142, 162`) quantify `(n' m : ℕ) [NeZero m]`, i.e., $k = m+1 \ge 2$, and `L16` defines the derived quantities only for $k\ge2$. Added `with $k\ge2$` to `L16a`. (Note as already stated in `L16a`, `(\mathcal A2)` and `(\mathcal A3)` specialize `admB2`/`admB3` to $c=c_4$, and `(\mathcal A3)` keeps the extra hypothesis $4D_0<c_4$.)

### `P7.S7.R13.L17` (DEVIATION: spurious setting quantifier; corrected)

`thrLP` (`ThrLPOf.lean:40`) and `thrFM` (`TheoremIOfLatticeFunctorComparison.lean:38`) are `TransportedAlt K (FactsLP K)` and `TransportedAlt K (fun _ => FM K)`, neither of which takes an `RS` / `UnramifiedQuadraticSetting`. Adding `(for every setting)` made `(F1)`–`(F5)` vacuous whenever $p$ is not a prime $\ge5$ or $n'$ is odd, whereas `L23` applies `L17` before splitting on whether a setting exists. Removed `(for every setting)`. Proof of `L17` never uses a setting.

### `P7.S7.R13.R0` (DEVIATION: inaccurate cross-references in comparison remark; corrected)

`R0(iii)` claimed that local model results of `P7.S7.R40` are cited in `L5`, whereas `L5` cites only `P7.S7.R01` and `P5.S2.R11`, while `L9` does cite `P7.S7.R40`. It also called the fourth name on the Lean line of `R13` (`first_theorem_with_constants`) "the unconditional form", whereas the printed statement is the second name `first_theorem_threshold_functions` (`PlaneCountTheoremWithConstants.lean:1282-1289`), deduced via the fourth and third names from the first root (`theorem_I_closed_form_holds` = `h.p13B`) and `first_theorem_admitted_closed` (`L24`) under `(h70 : ExtremalProjectorTools) (h : Loc8All)` (provided by `P7.S7.R40`). Both corrected.

### `P7.S7.R13.R1` (DEVIATION: inaccurate point parameters and cross-references; corrected)

`adm7` and `adm8` (`SmallOrderPrimes.lean:149-189`) and `winB` (`IsResidueClassZero.lean:308-310`):
- Both use `¬ InBand0 D K L.sc p` ("not in the inner band", defined with $\rho$ in `P7.S7.R13d.L1`), not "outside the bands" ($\rho_B$).
- Both take `b s ∈ winB D K L.sc = Finset.Icc ⌈b'⌉ ⌊b' + N*x^eps*La(K)*b'/k⌋` (`[b_l, b_u]` was not defined at a point).
- `adm7` uses level `⌈tIf K L p n' TT a b⌉₊`, i.e., $\lceil t_I\rceil_+$ (and assumes the good-orbit hypotheses as well as `HypI`).
- The derivations of `adm7`, `adm8`, `HypI` belong to the gain link `P7.S8.R08` (`P7_S8.tex:87-90` cites `R1`), not `P7.S7.R41` (orbit lattice bounds, Section 7), and `adm7`/`adm8` are used elsewhere in Section 7 (`R13c`, `R13d`, `R41`, `R41a`), just not in `R13`. Corrected all four points in `R1`.

## Notes on Stronger / Totality / Conventions Items (EXACT)

- `L2` (`restEdgeCount`, `restEdgeCountSrc`), `L4` (`rho_upper_bound_small_depth` vs `nLeD_all`), `L11` (`ResidueClassCount`), `L23` (`theorem_I_closed_form_holds`): each stated strengthening is proved in the printed text (and explicitly remarked where appropriate, e.g., `L2` and `R0(iii)`).
- `L24` (`first_theorem_admitted_closed`) and `R13` (`first_theorem_threshold_functions` / `theorem_I_closed_form_holds`): `first_theorem_admitted_closed` depends on `(h70 : ExtremalProjectorTools)`, `(h : Loc8All)` (supplied from `P7.S7.R40`, e.g., via `local_flatness_results`), and `D : D7` (unused in `(\mathcal A)` once `D7` is non-empty); `R13`'s first Lean root is `L23` and its printed statement is the second root, already documented in `R0(iii)`.
- `R13` sum vs `meanKap` and odd $n'$: already covered accurately by `R0(i)` and `R0(ii)`.
- Local index reuse: `a, b < n_b` in `L12` and `L14` (Lean uses `a', b`), `r, s \in \N` in `L13(a)`, `n \in \N` in `L8`, `J` in `L8` vs `L16` are all locally bound within distinct statements without two meanings inside any single statement.
- External citations (`P7.S7.R01`, `P5.S2.R11`, `P7.S7.R21`, `P7.S7.R39`, `P7.S7.R40`, `P7.S7.R13d.L1`, `P7.S8.R08`, `P14.S3.R07a`) were checked only to the extent needed to verify the definitions and cross-references appearing in `P7_S7_g.tex`.
