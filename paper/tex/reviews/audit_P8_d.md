# Statement audit, batch P8_d

Files: `sections/P8_S4_c.tex` (unit `P8.S4.R21` with `L1`–`L18`, theorem `P8.S4.R21`, and `rem`), `sections/P8_S4_d.tex` (unit `P8.S4.R27` with `D1`–`D7`, `L1`–`L6`, and theorem `P8.S4.R27`), `sections/P8_S4_e.tex` (unit `P8.S4.R30` with `L1`–`L9`, theorem `P8.S4.R30`, and `rem`).
Source of truth: the Lean archive (`lean-archive/lean/src`, read only), inspected via `rhq.py sig`/`src`/`file` and direct file reads.
Scope: all `\label{res:<id>}` items excluding `.ledger` remarks. For each item, the printed statement was compared against the first root of its `\Lean` line and the underlying Lean definitions, structures, and companion roots where a unit bundles multiple declarations. Non-ledger `rem:` blocks in `P8_S4_d.tex` (`rem:P8.S4.R27.conv`, `rem:P8.S4.R27.D4.RR`, `rem:P8.S4.R27.D6.LE`) and the unlabelled notation subsection `(N1)`–`(N7)` in `P8_S4_e.tex` were also checked for consistency.

Verdicts: `EXACT` (same statement as Lean, an equivalent reindexing/repackaging at the section's fixed setting, or a documented strengthening proved in text), `DEVIATION` (differs from Lean on an edge case, totality convention, truncated subtraction, or missing/unbound local quantifier), `WRONG` (false, ill-defined, or cites a non-existent item), `NOT CHECKED`.

Totals: **45** non-ledger labelled `\label{res:<id>}` results (`20` in `P8_S4_c.tex`, `14` in `P8_S4_d.tex`, `11` in `P8_S4_e.tex`; excluding ledger remarks `res:P8.S4.R21.ledger` in `P8_S4_c.tex` and `rem:P8.S4.R27.L1.ledger`, `rem:P8.S4.R27.L2.ledger`, `rem:P8.S4.R27.L3.ledger`, `rem:P8.S4.R27.L4.ledger`, `rem:P8.S4.R27.ledger` in `P8_S4_d.tex`).
- **EXACT**: `38`
- **DEVIATION**: `7` (`P8.S4.R21.L1`, `P8.S4.R21.L17`, `P8.S4.R27.D1`, `P8.S4.R27.D3`, `P8.S4.R27.D5`, `P8.S4.R30.L2`, `P8.S4.R30.L9`)
- **WRONG**: `0`
- **Statements corrected**: `7` (all `DEVIATION` items)
- **Proofs needing repair (`needs_proof_repair`)**: `none` (every corrected statement remains completely proved by the existing proof text, and downstream uses are unaffected)

Recompilation (`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "<file>" --name <key>_audit`):
- `P8_S4_c_audit`: `OK`, `23` pages, `0` undefined control sequences, `0` multiply defined labels, `0` overfull boxes > 10pt (`5` cross-file undefined references).
- `P8_S4_d_audit`: `OK`, `26` pages, `0` undefined control sequences, `0` multiply defined labels, `1` overfull box > 10pt (max `13pt`; `24` cross-file undefined references).
- `P8_S4_e_audit`: `OK`, `17` pages, `0` undefined control sequences, `0` multiply defined labels, `22` overfull boxes > 10pt (max `54pt`; `0` undefined references).

Backups of originals before edits: `paper/tex/build/scratch_audit_P8_d/orig/`.

## Summary Table

### `P8_S4_c.tex` (20 non-ledger items)

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P8.S4.R21.L1 | `Formalism.QuantumDeterminants.Hpk` (+ 18 roots) | DEVIATION | In (c), `ℓ_z(n)` wrote `∑_{l<{\mathsf r}-1} n_{l,l+1} + (nz)_{{\mathsf r}-1}` under `{\mathsf r}\ge0`, giving out-of-bounds `(nz)_{-1}` at `{\mathsf r}=0$ instead of Lean `ell k 0 z g = 0` | Restricted formula to `{\mathsf r}\ge1` with explicit lower bound `0\le l<{\mathsf r}-1` and set `\ell_z(n)=0` for `{\mathsf r}=0` |
| P8.S4.R21.L2 | `Formalism.FourierDecayAlt.Q.Pr` (+ 19 roots) | EXACT | Parameter `(f)`/`(g)` uses `-(-1)^0` / `(-1)^{{\mathsf k}-l_*}` consistent with `1\le l_*\le {\mathsf k}`; `u'-u_1\in\Z` matches `Par.OK`; `tL` matches operator ordering | none |
| P8.S4.R21.L3 | `Formalism.FourierDecayAlt.Wd.Letter` (+ 21 roots) | EXACT | — | none |
| P8.S4.R21.L4 | `Formalism.FourierDecayAlt.P5.RRform` (+ 10 roots) | EXACT | — | none |
| P8.S4.R21.L5 | `Formalism.FourierDecayAlt.P.Interlace.interlaceSign` (+ 3 roots) | EXACT | — | none |
| P8.S4.R21.L6 | `Formalism.FourierDecayAlt.P.Fr2.cPos` (+ 4 roots) | EXACT | — | none |
| P8.S4.R21.L7 | `Formalism.FourierDecayAlt.P5.kappaFibrePos` (+ `KappaFibrePos`) | EXACT | — | none |
| P8.S4.R21.L8 | `Formalism.FourierDecayAlt.P5.topDensNonnegOfKappa` (+ `xKappaOfNF`) | EXACT | — | none |
| P8.S4.R21.L9 | `Formalism.FourierDecayAlt.P5.HerGenC` (+ 8 roots) | EXACT | — | none |
| P8.S4.R21.L10 | `Formalism.FourierDecayAlt.P5.HerA.adjTop_cpt` (+ 3 roots) | EXACT | — | none |
| P8.S4.R21.L11 | `Formalism.FourierDecayAlt.P5.waveSiteAll` (+ 4 roots) | EXACT | — | none |
| P8.S4.R21.L12 | `Formalism.FourierDecayAlt.P5.HerC.Fou.smooth_extension_of_fourier_decay` | EXACT | — | none |
| P8.S4.R21.L13 | `Formalism.FourierDecayAlt.P5.HerD.ext_of_derivCombInt` (+ 2 roots) | EXACT | — | none |
| P8.S4.R21.L14 | `Formalism.FourierDecayAlt.P.level_transport_hermitian` (+ 3 roots) | EXACT | — | none |
| P8.S4.R21.L15 | `Formalism.FourierDecayAlt.P5.HerD.StepExp0` (+ 4 roots) | EXACT | — | none |
| P8.S4.R21.L16 | `Formalism.FourierDecayAlt.P5.HerC.stepFormCptAll_of` (+ 3 roots) | EXACT | — | none |
| P8.S4.R21.L17 | `Formalism.FourierDecayAlt.P5.nonneg_all_levels` | DEVIATION | Constant `$C$` in `(T4)` was completely unquantified (contrast `P5.StepDens` `∃ C : ℝ, ∀ t, ...` and `(P2)`) and domain `on \C` omitted | Quantified `there are a continuous \varphi and a constant C with ...` and added `on \C` |
| P8.S4.R21.L18 | `Formalism.FourierDecayAlt.P5.integral_formula_level_zero` (+ 2 roots) | EXACT | Uses `(T1)`–`(T4)` matching `CompositeFormulaOfDensities` (`SFinite`, strongly measurable top density) | none |
| P8.S4.R21 | `Formalism.FourierDecayAlt.P.CutSE.actual_compact_theorem` (+ 7 roots) | EXACT | Omits unused parameters `A ≥ Auser`, `m' ≥ mmUser` from `ThmPActualCpt`, explicitly explained in `P8.S4.R21.rem` (a) | none |
| P8.S4.R21.rem | (remark — no `\Lean` line) | EXACT | Records exact `Auser`/`mmUser` formulas, `(P1)`/`(P2)` wave uniqueness, and integrability vs `\int = 0` convention | none |

### `P8_S4_d.tex` (14 non-ledger `res:` items)

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P8.S4.R27.D1 | `Formalism.QuantumDeterminants.Hpk` (+ 16 roots) | DEVIATION | In (b), under `\mathsf r\ge0` and 1-based basis `e_1,\dots,e_{\mathsf n}`, `\ell_z(n)=\sum_{a<\mathsf r}n_{a,a+1}+(nz)_{\mathsf r}` included out-of-bounds `a=0` (`n_{0,1}`) and undefined `(nz)_0` at `\mathsf r=0` instead of Lean `0` | Changed to `\sum_{1\le a<\mathsf r}n_{a,a+1}+(nz)_{\mathsf r}` for `\mathsf r\ge1` (`1\le a<\mathsf r`) and `\ell_z(n)=0` for `\mathsf r=0` |
| P8.S4.R27.D2 | `Formalism.FourierDecayAlt.Q.CV` (+ 10 roots) | EXACT | 1-based indexing matches 0-based Lean `Fin`; `CapParam` matches (c) | none |
| P8.S4.R27.D3 | `Formalism.FourierDecayAlt.C.HidaSetting` (+ 14 roots) | DEVIATION | In (b), `$l$` was called `an integer $l$`, whereas Lean `HidaSetting.l : ℕ` is non-negative (`L5` uses `D3` without `(B7)`'s `1\le l`, and `\mathsf v_l`, `cutI l` take `l : ℕ`) | Changed `an integer $l$` to `a non-negative integer $l$` |
| P8.S4.R27.D4 | `Formalism.FourierDecayAlt.JCT.IsBuiltPlace` (+ 7 roots) | EXACT | Sign `(-1)^{\mathsf k-l-1}` equals `M.sgn ... (S.l+1)` since `1\le l`, `l+2\le \mathsf k` in `(B7)` | none |
| P8.S4.R27.D5 | `Formalism.FourierDecayAlt.MA.Qset` (+ 19 roots) | DEVIATION | In (e), `(-1)^{s(\mathsf k-l')}` used ordinary integer subtraction for arbitrary `l'\ge1`, whereas Lean `MA.cutoffEnergyForm` uses `M.sgn P l = (-1)^(P.k - l)` (`ℕ` truncated subtraction `\max(\mathsf k-l',0)`), disagreeing when `l'>\mathsf k` and `s(l'-\mathsf k)` is odd | Replaced `(-1)^{s(\mathsf k-l')}` with `(-1)^{s(\mathsf k-l')_{+}}` and explained `(where (\mathsf k-l')_{+}=\max(\mathsf k-l',0))` |
| P8.S4.R27.D6 | `Formalism.FourierDecayAlt.C7.principalHermitianLattice` (+ 16 roots) | EXACT | Uses built assumption `(B7)` so `l+1\le \mathsf k` (`s_l = (-1)^{\mathsf k-l-1} = (-1)^{\pos{\mathsf k-(l+1)}}`); `foldr` vs `reverse.map.prod` order matches | none |
| P8.S4.R27.L1 | `Formalism.FourierDecayAlt.P.CutMP.JfSmoothDS` (+ 15 roots) | EXACT | Existential constant `C_1` collects component thresholds as explained in proof | none |
| P8.S4.R27.L2 | `Formalism.FourierDecayAlt.P.CutMP.Gauge.GCore` (+ 12 roots) | EXACT | — | none |
| P8.S4.R27.L3 | `Formalism.FourierDecayAlt.P.CutMP.En.BetaFrame` (+ 6 roots) | EXACT | `(ii)` proof notes reversal `C(y_s)\cdots C(y_1)` matching `EnergyTr` (`a.reverse.foldr`) and commutativity of `C(Y)` | none |
| P8.S4.R27.L4 | `Formalism.FourierDecayAlt.P.CutMP.JDecayTrQQ` (+ 13 roots) | EXACT | — | none |
| P8.S4.R27.L5 | `Formalism.FourierDecayAlt.MA.ModelFrameAn` (+ 7 roots) | EXACT | — | none |
| P8.S4.R27.L6 | `Formalism.FourierDecayAlt.P.PBASM.psd_of_tendsto` | EXACT | — | none |
| P8.S4.R27.D7 | `Formalism.FourierDecayAlt.KB.Pl` (+ 15 roots) | EXACT | `(d)` explicitly notes the wall equals all of `\mathcal W_{\mathcal S}`, matching `S.base.Wall` / `S.W` | none |
| P8.S4.R27 | `Formalism.FourierDecayAlt.P.CutMP.SmoothTransferRegularity.model_place_built_holds` (+ 12 roots) | EXACT | Part `(A)` matches `ModelPlaceBuilt2`; part `(B)` `(B1')`–`(B5')` match `BuiltBounds2Cpt` (`ThmPPos`, `IntAll`, `WaveByPlaces` + `HidaCurvatureBarriers`, `LiftBelowTop` + `LiftTopDiag` + `ThresholdsLift`, `SumFormConcrete`) | none |

### `P8_S4_e.tex` (11 non-ledger items)

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P8.S4.R30.L1 | `Formalism.FourierDecayAlt.P.orbital_integral_converges_abs` (+ 2 roots) | EXACT | — | none |
| P8.S4.R30.L2 | `Formalism.FourierDecayAlt.P.tailBound_statement` (+ 8 roots) | DEVIATION | `\mathsf c\in\C` was free/unquantified in `(a)` and `(b)` (and implicit in `(c)`), and Lean `TailBound`/`TailStep` allow `\mathsf c=0` where `(\mathrm{DB})_0(\{0\};\mathsf K,\mathsf A)` hits `Z=0` under Lean's `0^{-\mathsf A}=0` convention | Explicitly quantified `\mathsf t\in\C^\times,\ \mathsf c\in\C` in `(a)` and `\mathsf t,\mathsf c\in\C` in `(b)` and `(c)`, noting `(with 0^{-\mathsf A}=0 at Z=0 if \mathsf c=0)` in `(a)` and `(b)` |
| P8.S4.R30.L3 | `Formalism.FourierDecayAlt.P.change_of_variables_xy` (+ 10 roots) | EXACT | Explicitly notes Lean's different value on the null set `\{\prod_l \mathsf x_l = 0\}` | none |
| P8.S4.R30.L4 | `Formalism.FourierDecayAlt.P.phase_function_critical_points` (+ 8 roots) | EXACT | — | none |
| P8.S4.R30.L5 | `Formalism.FourierDecayAlt.P.cofactor_lower_bound_radius` (+ 11 roots) | EXACT | Explicitly instantiates Lean's existential exponents `C_9, E` with the proof's `108` and `172` | none |
| P8.S4.R30.L6 | `Formalism.FourierDecayAlt.P.nonstationary_phase` (+ 5 roots) | EXACT | `(a)` writes `\operatorname{supp}` for Lean `tsupport` (closed support); `(b)` deduces `\det H\ne0` from the hypothesis | none |
| P8.S4.R30.L7 | `Formalism.FourierDecayAlt.P.nonstationary_estimate` (+ 2 roots) | EXACT | Instantiates Lean's existential `C_0, C_2` with `218, 3` | none |
| P8.S4.R30.L8 | `Formalism.FourierDecayAlt.P.stationary_estimate` (+ 2 roots) | EXACT | Instantiates Lean's existential `E` with `174` | none |
| P8.S4.R30.L9 | `Formalism.FourierDecayAlt.P.amplitude_limit` (+ 4 roots) | DEVIATION | `\beta` was bound only inside `(a)` and left unquantified in `(b)` (Lean `LimitIntegral` quantifies `∀ (n : ℕ) (β z : ℂ)`) | Quantified `For every \beta\in\C, z\ne0 and \mathsf F:` in `(b)` |
| P8.S4.R30 | `Formalism.FourierDecayAlt.P.germ_rate` (+ 3 roots) | EXACT | Parenthetically records the proof's existential witnesses `\mathsf C_1=946, \mathsf C_2=5` | none |
| P8.S4.R30.rem | (remark — no `\Lean` line) | EXACT | — | none |

---

## Details: DEVIATION and WRONG

### `P8.S4.R21.L1` (`P8_S4_c.tex`, DEVIATION)

Lean definitions (`Formalism/FormalDegreeBessel/StatementG.lean:50-57`):
```lean
def ell (k r : ℕ) (z : Fin (2 * r + k + 1) → ℂ)
    (g : Matrix (Fin (2 * r + k + 1)) (Fin (2 * r + k + 1)) ℂ) : ℂ :=
  ∑ a : Fin r, if h : a.val + 1 < r then g (eI k r a) (eI k r ⟨a.val + 1, h⟩)
    else (g *ᵥ z) (eI k r a)

def psi (k r : ℕ) (z : Fin (2 * r + k + 1) → ℂ) (c : ℂ)
    (g : Matrix (Fin (2 * r + k + 1)) (Fin (2 * r + k + 1)) ℂ) : ℂ :=
  Complex.exp (Complex.I * ((c * ell k r z g).re : ℂ))
```
When `r = 0`, `Fin 0` is empty, so `ell k 0 z g = 0` and `psi k 0 z c g = 1`.
Before the edit (`P8_S4_c.tex:14`), under the section-wide hypothesis `${\mathsf r}\ge0$` (`P8_S4_c.tex:8`) and 0-based standard basis `$e_0,\dots,e_{2{\mathsf r}+{\mathsf k}}$` (`P8_S4_c.tex:12`), part (c) wrote:
`For $n\in\mathcal N$ put $\ell_z(n)=\sum_{l<{\mathsf r}-1}n_{l,l+1}+(nz)_{{\mathsf r}-1}$ (coordinates in the standard basis) and $\psi_z(n)=\exp\bigl(i\re(-2i\,\ell_z(n))\bigr)$.`
At `${\mathsf r}=0$`, `$(nz)_{{\mathsf r}-1}=(nz)_{-1}$` is an out-of-bounds index (and `$l$` lacked `$0\le l$` in the sum).

Correction (`P8_S4_c.tex:14`): replaced with `For $n\in\mathcal N$ put $\ell_z(n)=\sum_{0\le l<{\mathsf r}-1}n_{l,l+1}+(nz)_{{\mathsf r}-1}$ for ${\mathsf r}\ge1$ (coordinates in the standard basis) and $\ell_z(n)=0$ for ${\mathsf r}=0$, and $\psi_z(n)=\exp\bigl(i\re(-2i\,\ell_z(n))\bigr)$.` All downstream proofs in `P8_S4_c.tex` use only invariance properties of `\psi_z`, so no proof repair is needed.

---

### `P8.S4.R21.L17` (`P8_S4_c.tex`, DEVIATION)

Lean definition (`Formalism/HermitianCurvature/CompositeFormulaLevelZero.lean:181-185`) used by `Formalism.FourierDecayAlt.P5.nonneg_all_levels` (`Formalism/HermitianCurvature/HermitianCurvatureProofs/EqOfContinuousOffZero.lean:63-73, 86-99`):
```lean
def StepDens : Prop :=
  ∀ w : List (Letter ℂ S), WordOK P z z' π π' st l0 w → ∀ (l : Fin P.r) (x y : Ix S → RadSp P.k P.r z z' π π'),
    InK (K l.castSucc) x → InK (K l.castSucc) y → ∀ c ∈ OmX P.r,
    ∃ φ : ℂ → ℂ, Continuous φ ∧ (∀ t, t ≠ 0 → φ t = ph L st μ l w x y c t) ∧
      (∃ C : ℝ, ∀ t, ‖φ t‖ ≤ C * (1 + ‖t‖) ^ (-4 : ℤ)) ∧ ∫ t : ℂ, φ t = RRform L st μ l.castSucc w x y c
```
Before the edit (`P8_S4_c.tex:282`), condition `(T4)` read:
`\item for $l<{\mathsf r}$ and $\Phi,\Psi\in K_l^{\mathcal I}$ there is a continuous $\varphi$ with $\varphi=\mathcal P^{\mathbf w}_l(\Phi,\Psi;c)$ on $\C^\times$, $\abs{\varphi(y)}\le C(1+\abs y)^{-4}$ and $\int\varphi=\mathcal B^{\mathbf w}_l(\Phi,\Psi;c)$.`
Here `$C$` was unquantified anywhere in `L17` (contrast `(P2)` at `P8_S4_c.tex:331` and `L13` at `P8_S4_c.tex:232`), and the domain `on \C` of the decay inequality was omitted.

Correction (`P8_S4_c.tex:282`): changed to `there are a continuous $\varphi$ and a constant $C$ with $\varphi=\mathcal P^{\mathbf w}_l(\Phi,\Psi;c)$ on $\C^\times$, $\abs{\varphi(y)}\le C(1+\abs y)^{-4}$ on $\C$ and $\int\varphi=\mathcal B^{\mathbf w}_l(\Phi,\Psi;c)$.` Both `L18`'s proof (`P8_S4_c.tex:311`, which invokes the decay bound with `C` from `(T4)`) and `R21`'s proof (`P8_S4_c.tex:363`, via `L13`, which supplies both `\varphi` and `C''`) remain completely valid.

---

### `P8.S4.R27.D1` (`P8_S4_d.tex`, DEVIATION)

Lean definitions (`Formalism/FormalDegreeBessel/StatementG.lean:14, 18, 50-57`):
```lean
def eI (k r : ℕ) (a : Fin r) : Fin (2 * r + k + 1) := ⟨a.val, by omega⟩
...
def ell (k r : ℕ) (z : Fin (2 * r + k + 1) → ℂ)
    (g : Matrix (Fin (2 * r + k + 1)) (Fin (2 * r + k + 1)) ℂ) : ℂ :=
  ∑ a : Fin r, if h : a.val + 1 < r then g (eI k r a) (eI k r ⟨a.val + 1, h⟩)
    else (g *ᵥ z) (eI k r a)
```
Whereas `P8_S4_c.tex` uses 0-based basis vectors `$e_0,\dots,e_{2\mathsf r+\mathsf k}$`, `P8_S4_d.tex:18` uses 1-based basis vectors `$e_1,\dots,e_{\mathsf n}$` under `$\mathsf k\ge1$, $\mathsf r\ge0$` (`P8_S4_d.tex:16`). Before the edit (`P8_S4_d.tex:22`), part (b) wrote:
`Put $\ell_z(n)=\sum_{a<\mathsf r}n_{a,a+1}+(nz)_{\mathsf r}$ (the $(a,a+1)$ entries, and the $e_{\mathsf r}$-coordinate of $nz$) and $\psi_z(n)=\exp\bigl(i\re(-2i\,\ell_z(n))\bigr)$.`
In 1-based indexing, `a < \mathsf r` without `1 \le a` included `a = 0` (`n_{0,1}`), and at `\mathsf r = 0` both `n_{0,1}` and `(nz)_0` (and "$e_{\mathsf r}$-coordinate") were out of bounds, whereas Lean defines `ell k 0 z g = 0`.

Correction (`P8_S4_d.tex:22`): replaced with `Put $\ell_z(n)=\sum_{1\le a<\mathsf r}n_{a,a+1}+(nz)_{\mathsf r}$ for $\mathsf r\ge1$ (the $(a,a+1)$ entries for $1\le a<\mathsf r$, and the $e_{\mathsf r}$-coordinate of $nz$) and $\ell_z(n)=0$ for $\mathsf r=0$, and put $\psi_z(n)=\exp\bigl(i\re(-2i\,\ell_z(n))\bigr)$.` Downstream proofs in `P8_S4_d.tex` use only `\psi_z` and remain unaffected.

---

### `P8.S4.R27.D3` (`P8_S4_d.tex`, DEVIATION)

Lean structure (`Formalism/HermitianCurvature/StatementC.lean:72-80`):
```lean
  CA : ℝ
  de : ℕ → ℝ
  de' : ℕ → ℝ
  T : ℝ
  T' : ℝ

  l : ℕ

  grid : Fin f → ℕ → Finset ℝ
```
Used via `Cfg.v (i : ℕ)` (`Formalism/HermitianCurvature/StatementSz.lean:196`) in `cutLo`/`cutHi` (`StatementC.lean:141-143`) and `cutI (l : ℕ)` (`StatementSz.lean:224`).
Before the edit (`P8_S4_d.tex:69`), part (b) wrote `an integer $l$`. Unlike `\mathsf k,\mathsf r` in (a) (which are already restricted to `\mathsf k\ge1`, `\mathsf r\ge0` in `rem:P8.S4.R27.conv`), `$l$` had no sign constraint in `D3` or `conv`, yet `P8.S4.R27.L5` applies `D3` without `(B7)` (`1 \le l`), so `$l < 0$` was permitted by the printed text while excluded in Lean (`l : ℕ`).

Correction (`P8_S4_d.tex:69`): changed `an integer $l$` to `a non-negative integer $l$`. This strengthens `D3`, leaving all proofs intact.

---

### `P8.S4.R27.D5` (`P8_S4_d.tex`, DEVIATION)

Lean definitions (`Formalism/HermitianCurvature/StatementM.lean:225, 232-233` and `Formalism/HermitianCurvature/StatementMA.lean:472-474`):
```lean
def sgn (l : ℕ) : ℂ := (-1) ^ (P.k - l)
...
def startM (l : ℕ) : Start (A P) where
  QQ Y := sgn P l • QQr P Y
```
```lean
def cutoffEnergyForm (c : LE.Cut) (ε : ℝ) (w : List (Bool × ℝ)) : ℝ :=
  (ipA P (actA P ((w.reverse.map fun x => C0 (startM P (DQ P) l).QQ (sites P (DQ P)) (x.2 : ℂ)).prod) (chiJ P j c ε))
    (chiJ P j c ε)).re
```
In Lean, `P.k - l` is truncated subtraction on `ℕ` (`\max(\mathsf k - l', 0)`), and `cutoffEnergyForm` has no hypothesis `l ≤ P.k`. Before the edit (`P8_S4_d.tex:138-140`), for any `$l'\ge1$`, part (e) defined `\mathcal E^{\rm mod}_{l'}` with the factor `(-1)^{s(\mathsf k-l')}` using ordinary integer subtraction. Whenever `l' > \mathsf k` and `s(l' - \mathsf k)` is odd, `(-1)^{s(\mathsf k - l')} = -1`, whereas Lean gives `((-1)^0)^s = 1`.

Correction (`P8_S4_d.tex:140-142`): replaced `(-1)^{s(\mathsf k-l')}` with `(-1)^{s(\mathsf k-l')_{+}}` and appended `(where $(\mathsf k-l')_{+}=\max(\mathsf k-l',0)$)`. Wherever `D5(e)` is used in `D6(M5)` and `R27(A)`, one has `l' = l + 1` and `1 \le l + 1 \le \mathsf k` by `(M1)` / `(B7)`, so `(\mathsf k - (l+1))_+ = \mathsf k - (l+1)` and no proof repair is needed.

---

### `P8.S4.R30.L2` (`P8_S4_e.tex`, DEVIATION)

Lean statements (`Formalism/HermitianCurvature/StatementG.lean:70-71, 497-521`):
```lean
def DerivBound {s : ℕ} (k : ℕ) (Kd : Set ℂ) (bd : Mat s → ℝ) (Φ : Mat s → V) : Prop :=
  ∀ Z : Mat s, detM Z ∈ Kd → ContDiffAt ℝ k Φ Z ∧ ∀ j ≤ k, ‖iteratedFDeriv ℝ j Φ Z‖ ≤ bd Z
...
def TailBound : Prop :=
  ∀ (m : ℕ) (β : ℂ), ∃ Cst : ℝ,
    ∀ (V : Type) [NormedAddCommGroup V] [NormedSpace ℂ V] [CompleteSpace V] (Φ : Mat (m + 1 + 1) → V)
      (A K τ : ℝ) (t c : ℂ), ((m : ℝ) + 1) * ((m : ℝ) + 4) + 1 ≤ A → 0 < τ → t ≠ 0 →
      DerivBound 0 {(wMat (m + 1)).det * (c * t ^ (m + 1))} (fun Z => K * min 1 (‖Z‖ ^ (-A))) Φ →
      (∀ p : BlockCoord (m + 1), ‖orbM (m + 1) t c p‖ < τ → Φ (orbM (m + 1) t c p) = 0) →
      ‖OmBlock β (m + 1) Φ t c‖ ≤
        Cst * K * (‖t‖ ^ ((m + 1) * (m + 4)))⁻¹ * (max 1 τ) ^ (((m : ℝ) + 1) * ((m : ℝ) + 4) - A)

def TailStep : Prop :=
  ∀ (m : ℕ) (β : ℂ), ∃ Cst : ℝ,
    ∀ (V : Type) [NormedAddCommGroup V] [NormedSpace ℂ V] [CompleteSpace V] (Φ : Mat (m + 1 + 1) → V)
      (A K ε : ℝ) (t c : ℂ), 0 < ε → ε ≤ 1 →
      ((m : ℝ) + 1) * ((m : ℝ) + 4) + (3 * (m : ℝ) + 4) / ε ≤ A → t ≠ 0 → ‖t‖ ≤ 1 →
      DerivBound 0 {(wMat (m + 1)).det * (c * t ^ (m + 1))} (fun Z => K * min 1 (‖Z‖ ^ (-A))) Φ →
      ‖((‖t‖ ^ ((m + 1) ^ 2) : ℝ) : ℂ) • OmBlock β (m + 1) (cutPhiC (‖t‖ ^ (-ε)) Φ) t c‖ ≤ Cst * K * ‖t‖
```
Two deviations appeared in the printed statement (`P8_S4_e.tex:68-73`):
1. The parameter `\mathsf c\in\C` was never bound in `L2`, `(a)`, or `(b)` (and `\mathsf t,\mathsf c\in\C` was left implicit in `(c)`).
2. Both `TailBound` and `TailStep` quantify `(t c : ℂ)` without requiring `c ≠ 0`. When `\mathsf c = 0`, `(\mathrm{DB})_0(\{0\};\mathsf K,\mathsf A)` tests every `Z` with `\det Z = 0`, including `Z = 0`; in Lean `Real.rpow 0 (-A) = 0`, so `\min(1, 0^{-\mathsf A}) = 0`, which had been left undefined in `(N6)` (`P8_S4_e.tex:37-41`). (The formal proof `OrbitTailEstimates.lean:132-149` avoids touching `Z=0` because `\norm{\mathsf M_{\mathsf t,\mathsf c}(p)} \ge \abs{\mathsf t} > 0`.)

Correction (`P8_S4_e.tex:68, 72-73`): explicitly quantified `\mathsf t\in\C^\times`, `\mathsf c\in\C` in `(a)` and `\mathsf t,\mathsf c\in\C` in `(b)` and `(c)`, and added `\textup{(}with $0^{-\mathsf A}=0$ at $Z=0$ if $\mathsf c=0$\textup{)}` in `(a)` and `(b)`. The proof of `L2` uses only points of the form `\mathsf M_{\mathsf t,\mathsf c}(p)` (`\norm{\cdot} \ge \abs{\mathsf t} > 0`) and `(N7)`, so no proof repair is needed.

---

### `P8.S4.R30.L9` (`P8_S4_e.tex`, DEVIATION)

Lean statement (`Formalism/HermitianCurvature/StatementG.lean:355-361`):
```lean
def LimitIntegral : Prop :=
  ∀ (n : ℕ) (β z : ℂ), z ≠ 0 →
    ∀ (V : Type) [NormedAddCommGroup V] [NormedSpace ℂ V] [CompleteSpace V] (Φ : Mat (n + 1) → V),
      ∫ y : UT (n + 1) → ℂ, psi β (superSum (strictUpper y) / z) •
          Φ (wMat (n + 1) * (z • (1 : Matrix (Fin (n + 1)) (Fin (n + 1)) ℂ) + strictUpper y))
          ∂(muPi β (UT (n + 1))) =
        ((‖z‖ ^ ((n + 1) * n) : ℝ) : ℂ) • OmLong β n Φ z
```
Before the edit (`P8_S4_e.tex:298`), `\beta` was quantified locally inside `(a)` ("For every $\beta$..."), leaving `\beta` unbound in `(b)` ("For $z\ne0$ and every $\mathsf F$: ...").

Correction (`P8_S4_e.tex:298`): changed the quantifier of `(b)` to `For every $\beta\in\C$, $z\ne0$ and $\mathsf F$:`. The proof of `L9(b)` and its application in `R30` hold verbatim for every `\beta\in\C`.
