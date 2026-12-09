# Statement audit, batch P8_b

Files audited: `E:/Riemann Hypothesis/paper/tex/sections/P8_S3_b.tex` (20 numbered non-Ledger results `\label{res:...}`, excluding the four Ledger remarks `P8.S3.R11.Ledger1`--`P8.S3.R11.Ledger4`), `E:/Riemann Hypothesis/paper/tex/sections/P8_S3_c.tex` (9 numbered non-Ledger results `\label{res:...}`, plus the setting prose at lines 6--54). Total: 29 numbered results audited.

Source of truth: `E:/Riemann Hypothesis/lean-archive/lean/src` (read-only), consulted directly via `read_file` and `rhq.py sig`/`src`.

Totals: `EXACT` 27 (18 in `P8_S3_b.tex`, 9 in `P8_S3_c.tex`; several with safe domain restrictions or stronger equivalent formulations proved in the text), `DEVIATION` 2 (both in `P8_S3_b.tex`, both corrected minimally), `WRONG` 0. Statements corrected: 2 (`P8.S3.R11.D2`, `P8.S3.R11.D3`). No printed proof is made incomplete by either edit; `needs_proof_repair = []`, and no Ledger remark was added.

Only `P8_S3_b.tex` was modified (`P8_S3_c.tex` is byte-identical to `P8_S3_c.orig.tex`). Both files compile cleanly via `build_section.py`:
- `P8_S3_b_audit`: 32 pages, `0 undefined control sequences`, `0 multiply defined labels`, 7 undefined references (expected for other sections), 1 overfull box > 10pt (max 14pt).
- `P8_S3_c_audit`: 15 pages, `0 undefined control sequences`, `0 multiply defined labels`, 23 undefined references (expected for other sections), 0 overfull boxes > 10pt (max 5pt).

Pre-edit backups are saved in `E:/Riemann Hypothesis/paper/tex/build/scratch_audit_P8_b/P8_S3_b.orig.tex` and `E:/Riemann Hypothesis/paper/tex/build/scratch_audit_P8_b/P8_S3_c.orig.tex`.

## 1. Summary table

### `P8_S3_b.tex` (20 non-Ledger results; `P8.S3.R11.Ledger1`--`Ledger4` excluded)

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| `P8.S3.R11.D1` | `Formalism.FourierDecayAlt.A5.LocalDatum` | EXACT | `LocalDatum`, `modK`, `IsLat`, `volL`, `perp`, `intLat`, `intK` agree | none |
| `P8.S3.R11.D2` | `Formalism.FourierDecayAlt.A5.Point` | DEVIATION | `Point`, `addBlock`, `pt`, `cSize`, `InGLR`, `Cos`, `orbZ`, `phase`, `Kp`, `N0`, `Ns`, `NsK` agree; in (3), indexing coordinates by `0,\dots,g-1` and writing "`i=g-1`" and "last standard basis vector" left the `g=0` (`h_\emptyset`) convention unstated, whereas Lean defines `eLast`/`lastCoord` over `Fin n` to be `0` when `n=0` | (3): added `(with the empty convention $C_Z=\{0\}$, $v_Z=0$, $\lambda_Z=0$ when $g=0$)` |
| `P8.S3.R11.Rk1` | `—` | EXACT | Prose remark on `Point` (`List ℕ × (ℕ → Kˣ)`), `latZ` (`Submodule.comap`), and `finsum` conventions matches the Lean definitions | none |
| `P8.S3.R11.D3` | `Formalism.FourierDecayAlt.A5.ThetaProps` | DEVIATION | `ThetaProps`, `ThetaExists`, `A13` agree; in the relative definition (`ThetaPropsOn`), Lean takes an arbitrary submodule `Lc : Submodule R K` and uses `finsum` totality in (M5), while the prose wrote "an `\cO`-submodule `L`" and required `(M3)` (`IsOpen` + `IsCompact`) and `(M5)` with finite support by `(M1), (M3)` | Changed `an $\cO$-submodule $L$` to `an open compact $\cO$-submodule $L\subseteq\mathcal K$` |
| `P8.S3.R11.L1` | `Formalism.FourierDecayAlt.A5.IntFinite` | EXACT | (a)--(e) match `IntFinite`, `ModMul`, `CokerCard`, `KpHerm`, `KpGram`, `KpBlockDiag`, `CSizeAddBlock`, `CSizeOne`, `BaseKernelOne`, `NsSupport`, `NsBlockDiag` (`(e)` restricts `NsBlockDiag` safely to `s \ge 1`) | none |
| `P8.S3.R11.L2` | `Formalism.FourierDecayAlt.A5.A2` | EXACT | (a)--(e) match `A2` (`BlockKernelPosSemidef ∧ BlockKernelSupport`), `InTT`, `intTT`, `TripleForm`, `AvgClaim`, `TTEnd` | none |
| `P8.S3.R11.L3` | `Formalism.FourierDecayAlt.A5.SingleBlockFormula` | EXACT | (a)--(e) match `SingleBlockFormula`, `singleBlockInner`, `SingleBlockPeriodic`, `SingleBlockPosSemidef`, `SingleBlockParseval`, `Th1Eq`, `SingleBlockThetaProps` | none |
| `P8.S3.R11.L4` | `Formalism.FourierDecayAlt.A6.GaussHess` | EXACT | (a)--(e) match `GaussHess`/`IsGamma`, `StationaryPhase`, `OscReduction`, `HeadReduction`/`KpFromBB`, `GermKernel`; (d) restricts `HeadReduction`'s arbitrary `Z'` to integral `Z'` with unit determinant (safe specialization) | none |
| `P8.S3.R11.L5` | `Formalism.FourierDecayAlt.A6.PerpLat` | EXACT | (a)--(i) match `PerpLat`, `VolScale`, `LatFinite`, `LatChoice`, `CharMean`, `PerpDual`, `ModLocConst`, `LocConst`, `RootsFinite`, `SquareNear`, `SmallUnits`, `SmallModules`, `ShiftUnit`, `ShiftSmall`, `RootCorr`, `CutSame`, `PhaseDiff`, `ChangeVar`, `CrossVanish`, `Exhaust` | none |
| `P8.S3.R11.L6` | `Formalism.FourierDecayAlt.A6.GermIdentity` | EXACT | Matches `GermIdentity` and `uGram`/`pt2` | none |
| `P8.S3.R11.L7` | `Formalism.FourierDecayAlt.A6.UGramEq` | EXACT | (a)--(h) match `UGramEq`, `CutPSD`, `UBlock`, `UNormBound`, `thx`, `ThxBasic`, `ThxSum`, `CutNormEval`, `AvgDataExists` | none |
| `P8.S3.R11.L8` | `Formalism.FourierDecayAlt.A6.ThxLower` | EXACT | Matches `ThxLower` (`thetaAverageLower`) | none |
| `P8.S3.R11.L9` | `Formalism.FourierDecayAlt.A6.ThOm` | EXACT | Matches `ThOm` with `IsCutModule` and `IsOmega` unpacked | none |
| `P8.S3.R11.D4` | `Formalism.FourierDecayAlt.J.LocSys` | EXACT | Matches `LocSys`, `LocSys.Ok`, `prodSys`, `scaleSys`, `phaseSys`, `SameKernels`, `Place`, `pullSys`, `topSys` | none |
| `P8.S3.R11.L10` | `Formalism.FourierDecayAlt.J.SchurProduct` | EXACT | (a)--(d) match `SchurProduct`, `ProductDomination`, `DiagScale`, `DiagPhase`, `BlockDiagPSD`, `KernelOfLocal`, `ProductLemma`, `ScaleOk`, `PhaseOk`, `OutsideSysOk`, `OutsideDomination`, `UniformMajorantOn` | none |
| `P8.S3.R11.L11` | `Formalism.FourierDecayAlt.J.LocalKernelPSD` | EXACT | (a)--(c) match `LocalKernelPSD`, `LocalPullback`, `LocalUnitHeads`, `TopPullback`, `TopUnitHeads` (`(c)` fixes `s=1` and common head size `g`, safe restriction of `TopPullback`) | none |
| `P8.S3.R11.D5` | `Formalism.FourierDecayAlt.PB.IsPull` | EXACT | Matches `IsPull`, `IsTopSys`, `IsOut`, `LocalModel`; `sysOf` in preceding prose matches `J.sysOf` up to `D.Th i s` vs `0` (explicitly noted as immaterial at line 457) | none |
| `P8.S3.R11.L12` | `Formalism.FourierDecayAlt.J.GlobalOfLocal` | EXACT | (a)--(c) match `GlobalOfLocal` (`(a)` adds `1 \le s \le i`, safe restriction), `AxiomsFromSystems`, `AxiomsFromFamilies` | none |
| `P8.S3.R11` | `Formalism.FourierDecayAlt.P.lattice_average_induction` | EXACT | (i)--(iii) match `ThetaExistsStep` (`lattice_average_induction`), `LemmaA` (`lattice_average_lemma_full`), and `AxiomsOfLocalModel` (`t_AxiomsOfLocalModel`) | none |
| `P8.S3.R11.Rk2` | `—` | EXACT | Prose scope remark matches the hypothesis bundling in the Lean formalization | none |

### `P8_S3_c.tex` (9 non-Ledger results)

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| `P8.S3.R14.L1` | `Formalism.MainNotions.LocalOrbitGerms.KKAll_proved` | EXACT | Matches `KKAll_proved`/`KK` and `placeOf`; also states explicit finiteness of the sum defining `\mathcal G^{\rm mod}_\fp`, proved directly via `finite_S` | none |
| `P8.S3.R14.L2` | `Formalism.MainNotions.BridgeLemma.locGen_diff` | EXACT | Combines `locGen_diff`, `isDiffGen_of_agree`, and `delta_unit`; strengthens `∃ c` to `∃ c` and `∀` such `c` (proved in text by unit scaling) | none |
| `P8.S3.R14.L3` | `Formalism.L2.SG.Pf.LocModel.good_cofinite` | EXACT | (a)--(d) match `good_cofinite`, `good_place`, `dfac_eq_one`, `modPt_low` | none |
| `P8.S3.R14.L4` | `Formalism.L2.SG.Pf.LMK.modK_delta` | EXACT | (a)--(c) match `deltaProd_holds`, `modNorm_of`, `head_prod` | none |
| `P8.S3.R14.L5` | `Formalism.L2.SG.Pf.LMK.lat_L_mem` | EXACT | Matches `lat_L_mem` and `lat_L'_mem` | none |
| `P8.S3.R14.L6` | `Formalism.L2.SG.Pf.LMK.krOf_join` | EXACT | (a)--(b) match `krOf_head` (`B_eq`) and `krOf_join` | none |
| `P8.S3.R14.L7` | `Formalism.L2.SG.DataCut.kind_ptOfList_join` | EXACT | (a)--(c) match `kind_ptOfList_join`, `krOf_top`, `exists_shift`, `isTopSys_topS` | none |
| `P8.S3.R14` | `Formalism.L2.SG.Pf.localModelAt_holds` | EXACT | (i) matches `LocalModelAt` on `dOf` (`localModelAt_holds`, `LocalModel`); (ii)(a)--(h) match `LatticeLink` / `t_LatticeLink` and `t_PullLatticeOrdinary` (`(h)` specializes `ω : E` to `w_0 \in E'^\times`, forced whenever `K \ne 0` and harmless otherwise) | none |
| `P8.S3.R14.Rk1` | `—` | EXACT | Prose scope remark matches `LocalModel` (`L'` inclusion), `(TM)` assumption in `PullLatticeTyped`, `Y`-dependence in `LocalModel`, and `dOf`/`Compat` | none |

## 2. Lean evidence for every DEVIATION

### `P8.S3.R11.D2` (3), empty size `g = 0` convention

Lean (`Formalism.FourierDecayAlt.A5.Point` and cokernel definitions in `Formalism/DoubleCosetMeasures/Statement.lean:93-105` and `Formalism/HermitianCurvature/BlockKernelPropertiesOfSteps.lean:41-71`):

```lean
abbrev coker (Z : Matrix (Fin n) (Fin n) K) : Type := (Fin n → R) ⧸ latZ R Z
def eLast : Fin n → R := fun j => if j.val + 1 = n then 1 else 0
def eZ (Z : Matrix (Fin n) (Fin n) K) : coker R Z := Submodule.Quotient.mk (eLast R)
def lastCoord : (Fin n → K) →ₗ[R] K :=
  ∑ j : Fin n, if j.val + 1 = n then (LinearMap.proj j : (Fin n → K) →ₗ[R] K) else 0
def lamLin (Z : Matrix (Fin n) (Fin n) K) : (Fin n → R) →ₗ[R] KR R :=
  (Submodule.mkQ _).comp ((lastCoord R).comp ((Z⁻¹.mulVecLin.restrictScalars R).comp (coeLin R)))
```

When `g = n = 0` (`h_\emptyset`), `Fin 0` is empty, so `coker R Z` is the subsingleton `{0}`, `eZ R Z = 0`, and `lamLin R Z = 0`. Since `g = 0` occurs in `R11.L1` (d), `R11.L3`, `R11.L7`, `R11.L11`, `R11`, and `R14.L1`, stating `i = g - 1` and "the class of the last standard basis vector" without specifying the `g = 0` convention left `C_Z, v_Z, \lambda_Z` undefined at `g = 0`.

Changed in `P8_S3_b.tex:30`: added ` (with the empty convention $C_Z=\{0\}$, $v_Z=0$, $\lambda_Z=0$ when $g=0$)`. No proof is affected (`P8.S3.R11.L1` (d) already notes the zero cokernel for integral-unit points, including `h_\emptyset`).

### `P8.S3.R11.D3`, open compactness of `L` in relative majorant systems

Lean (`Formalism.FourierDecayAlt.A5.ThetaProps`, `BlockKernelPropertiesOfSteps.lean:386-399`, vs. `Formalism.FourierDecayAlt.A6.ThetaPropsOn`, `ThetaExistenceInductiveFromPieces.lean:685-694`):

```lean
def ThetaProps {K : Type} [CommRing K] [TopologicalSpace K] (R : Subring K) (ψ : AddChar K ℂ)
    (s : ℕ) (F : Finset (Point K)) (Θ : K → Point K → Point K → ℂ) : Prop :=
  ... ∧
  (∃ L : Submodule R K, IsOpen (L : Set K) ∧ IsCompact (L : Set K) ∧
    ∀ x, x ∉ L → ∀ h ∈ F, ∀ h' ∈ F, Θ x h h' = 0) ∧
  ...

def ThetaPropsOn {K : Type} [CommRing K] (R : Subring K) (ψ : AddChar K ℂ) (s : ℕ)
    (F : Finset (Point K)) (Lc : Submodule R K) (Om : Set K) (Θ : K → Point K → Point K → ℂ) :
    Prop :=
  (∀ x, ∀ r ∈ R, Θ (x + r) = Θ x) ∧
  (∀ x, IsPSD F (Θ x)) ∧
  (∀ x, x ∉ Lc → ∀ h ∈ F, ∀ h' ∈ F, Θ x h h' = 0) ∧
  (∀ t : Kˣ, (t : K) ∈ Om → IsPSD F (fun h h' => Θ (t : K) h h' - Ns R ψ s h h' t t)) ∧
  IsPSD F (fun h h' => ((cSize R h ^ s * cSize R h' ^ s : ℝ) : ℂ) * N0 R ψ h h' -
    ∑ᶠ x : K ⧸ R.toAddSubgroup, Θ (Quotient.out x) h h') ∧
  (∀ x, ∀ h ∈ F, ∀ h' ∈ F, modK R (pt h.1 h.2).det ≠ modK R (pt h'.1 h'.2).det → Θ x h h' = 0)
```

`ThetaPropsOn` quantifies over an arbitrary `Lc : Submodule R K` (not requiring `IsOpen` or `IsCompact`) and relies on Mathlib's totality convention (`finsum = 0` when support is infinite) in the `(M5)` inequality. The printed text at `P8_S3_b.tex:55` previously defined a majorant system relative to `(L, \mathcal U)` for "an `\cO`-submodule `L`" while stating that it satisfies "(M5)" (whose printed form asserts finite support by `(M1), (M3)`) and "(M3) with this `L`" (whose printed form requires `L` to be open compact), conflicting also with the subsection convention (`P8_S3_b.tex:8`) that `\sum_{y\in Y}` is written only when the summand has finite support.

Changed in `P8_S3_b.tex:55`: replaced `an $\cO$-submodule $L$` with `an open compact $\cO$-submodule $L\subseteq\mathcal K$`. Every downstream use (`P8.S3.R11.L9` and `P8.S3.R11` (i), via `IsCutModule` at `ThetaExistenceInductiveFromPieces.lean:696-699`) already takes an open compact `L_{\mathrm{cut}}`, so all proofs remain complete.

## 3. Notes on verified conventions and harmless specializations (not counted as deviations)

- `P8.S3.R11.D5` prose (`P8_S3_b.tex:457`): `sys_{\mathsf D}(i,s)` prints `\mathcal H = 0`, whereas `Formalism.FourierDecayAlt.J.sysOf` (`StatementJ.lean:738-743`) sets `Th := D.Th i s`. Line 457 explicitly notes that `\mathcal H` is immaterial because `LocalModel`, `GlobalOfLocal`, and `AxiomsOfLocalModel` only read `N, B, L, L'`.
- `P8.S3.R11.L1` (e), `L4` (d), `L11` (c), `L12` (a): minor domain restrictions relative to the Lean signatures (`s \ge 1` in `L1(e)` vs `NsBlockDiag`; integral `Z'` with unit determinant in `L4(d)` vs `HeadReduction`; `s=1` and common head size `g` in `L11(c)` vs `TopPullback`; `1 \le s \le i` in `L12(a)` vs `GlobalOfLocal`). All are safe restrictions matching every downstream use.
- `P8.S3.R14.L1`, `R14.L2`: slightly stronger than the individual root types (`KKAll_proved` / `locGen_diff`), with the strengthening directly proved in the printed text (finiteness of classes in `L1`, `∀ c` from unit-scaling in `L2`).
- `P8.S3.R14` (ii)(h): restricts `ω : E'` of `PullLatticeOrdinary` (`StatementPB.lean:357-370`) to `w_0 \in E'^\times` (automatic when `K \ne 0` because `\sigma(w_0)` is assumed a unit of `K`, and safe otherwise).
