# Statement audit, batch P7_f

Files audited:
- [`P7_S7_e.tex`](file:///E:/Riemann%20Hypothesis/paper/tex/sections/P7_S7_e.tex) (Part VII, Section 7, chunk 5: unit `P7.S7.R40`, local model and flatness results, `L1`–`L19`, `R40`, `R40.R1`, excluding Ledger remark `res:P7.S7.R40.R2`)
- [`P7_S7_f.tex`](file:///E:/Riemann%20Hypothesis/paper/tex/sections/P7_S7_f.tex) (Part VII, Section 7, chunk 6: unit `P7.S7.R33`, Local Theorem II at small primes, `L1`–`L8`, `R33`, excluding unnumbered/Ledger remarks `rem:P7.S7.R33.formal` and `rem:P7.S7.R33.ledger`, though `rem:P7.S7.R33.formal` was also checked against `R33`)

Source of truth: the READ-ONLY Lean 4 archive under `E:/Riemann Hypothesis/lean-archive/lean/src` (inspected via `analysis/rhq.py` `sig`/`src`/`file`).

Totals: **30** numbered `\label{res:...}` results audited (**21** in `P7_S7_e.tex`, **9** in `P7_S7_f.tex`).
- **EXACT:** 24 (18 in `P7_S7_e.tex`, 6 in `P7_S7_f.tex`)
- **DEVIATION:** 6 (`P7.S7.R40.L1`, `P7.S7.R40.L14`, `P7.S7.R40.R1` in `P7_S7_e.tex`; `P7.S7.R33.L4`, `P7.S7.R33.L7`, `P7.S7.R33` in `P7_S7_f.tex`)
- **WRONG:** 0
- **Statements corrected:** 6 (plus companion proof-wording updates in `P7.S7.R40.L14` and `P7.S7.R33.L8` for consistency)
- **Proof repair needed (`needs_proof_repair`):** none (`[]`); no edited statement left a printed proof incomplete, and no new `Ledger` remark was needed.

Recompilation after final edits (`build_section.py ... --name <key>_audit`):
- `P7_S7_e_audit`: `OK  P7_S7_e_audit  pages=18  pdf=E:\Riemann Hypothesis\paper\tex\build\P7_S7_e_audit\main.pdf` — `undefined references (expected for other sections): 21 | undefined control sequences: 0 | multiply defined labels: 0 | overfull boxes > 10pt: 2 (max 30pt)`
- `P7_S7_f_audit`: `OK  P7_S7_f_audit  pages=17  pdf=E:\Riemann Hypothesis\paper\tex\build\P7_S7_f_audit\main.pdf` — `undefined references (expected for other sections): 39 | undefined control sequences: 0 | multiply defined labels: 0 | overfull boxes > 10pt: 0 (max 6pt)`

Verdict rubric:
- **EXACT:** matches the first Lean root of its `\Lean` line (and underlying Lean definitions/structures and companion roots), or is a mathematically equivalent / intentionally declared composite or stronger form proved in print.
- **DEVIATION:** differs from Lean in hypotheses, domain/quantifier discipline, symbol scoping, index-range totality, or remark/cross-reference accuracy while remaining mathematically true or straightforwardly repairable.
- **WRONG:** false, ill-defined on part of its stated parameter range, or not what Lean proves.

---

## Summary Table

### `P7_S7_e.tex` (21 results; `res:P7.S7.R40.R2` excluded as `[Ledger]`)

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| `P7.S7.R40.L1` | `Formalism.GradedWeylDivisibility.sSBasis` | **DEVIATION** | In `(a)`, the column sets of minors of $\mathsf B_I$ were described as `initial segments \{0,\dots,h-1\}` with undefined italic $h$ (fault (e)/(d); `SSBasis`/`initMinor` use `Fin (sz i)` of column length). | Changed to `with row sets the columns $C$ of $I$ and matching column sets $\{0,\dots,\abs{C}-1\}$`. |
| `P7.S7.R40.L2` | `Formalism.MainNotions.G.LatticeSystems.la_indep` | **EXACT** | Matches `la_indep` (`H0IndepOfBasis`), `H0_eq_twisted_nabla`, `nablaLTwMem`, `je_loc`, and `lo_loc_inv`. | none |
| `P7.S7.R40.L3` | `Formalism.MainNotions.G.LatticeSystems.restEdgeBasis` | **EXACT** | Matches `restEdgeBasis` (`RestEdgeBasis`), `lb_edgeLat_of_basis`, `la_extO_G`, and `edgeLat`. | none |
| `P7.S7.R40.L4` | `Formalism.L2.G.Model.ten_basis` | **EXACT** | Matches `ten_basis`, `pos_basis`, and `nablaLDiag` (`Ar r lam0`, $c \ne 0$). | none |
| `P7.S7.R40.L5` | `Formalism.L2.G.Model.dualHeightBasis` | **EXACT** | Matches `DualHeightBasis` (`ObjBridge.lean:90-107`) clause by clause. | none |
| `P7.S7.R40.L6` | `Formalism.L2.G.Model.hlSpans` | **EXACT** | Matches `HLSpans` (`ObjBridge.lean:130-139`). | none |
| `P7.S7.R40.L7` | `Formalism.L2.G.Model.dualInclusionLattices` | **EXACT** | Matches `DualHeightInclusion` (`ObjBridge.lean:108-117`). | none |
| `P7.S7.R40.L8` | `Formalism.L2.G.Model.bePerfect` | **EXACT** | Matches `BePerfect` (`ObjBridge.lean:118-129`). | none |
| `P7.S7.R40.L9` | `Formalism.MainNotions.G.LatticeSystems.je_locV` | **EXACT** | Matches `je_locV`, `je_HL`, `je_HLe`, `je_extO`, `je_LeAt`, `lo_isEdge`, `lo_Re`, `lo_locV_inv`, and `lo_edge_inv'`. | none |
| `P7.S7.R40.L10` | `Formalism.L2.G.Model.lPOneEvery` | **EXACT** | Matches `LPOneEvery` (`ObjBridge.lean:161-168`). | none |
| `P7.S7.R40.L11` | `Formalism.L2.G.Model.products_sections_integral` | **EXACT** | Matches `LevelPrimesProviso` (`TableLineDegreeFive.lean:122-126`, unused `_D` suppressed as noted in Scope). | none |
| `P7.S7.R40.L12` | `Formalism.L2.G.Model.cartanOnto_proved` | **EXACT** | Matches `CartanOnto` (`ProjectionLemmaBaseLevel.lean:210-216`). | none |
| `P7.S7.R40.L13` | `Formalism.L2.G.Model.cartanDomain_proved` | **EXACT** | Matches `CartanDomain` (`ProjectionLemmaBaseLevel.lean:202-209`). | none |
| `P7.S7.R40.L14` | `Formalism.L2.G.Model.weyl_dual_weight_admissible` | **DEVIATION** | First root (`adm3`, `(a)`) and second root (`gl_branching_dimension` = `adm2`, `(b)`) require `[CharZero K]`, whereas `(a),(b)` were stated for every field $K$; `(c)` (`WeylV`/`FewBadOrbits`, valid for all fields) wrote $V(\lambda_0)$ without specifying formation over $K$. | Added `If $\operatorname{char}K=0$, then` to `(a)` and `(b)`; added `and $V(\lambda_0):=\bigotimes_s\nabla_K(\nu(\lambda_s))$ (formed over $K$)` and `(for every field $K$; ...)` in `(c)`; updated proof parenthetical (`As in the formalization, \textup{(a)} and \textup{(b)}...`). |
| `P7.S7.R40.L15` | `Formalism.MainNotions.G.Joints.Lit.weyl_dimension_formula_index_sets` | **EXACT** | Matches `admB3`, `ColumnFamilyLowerSet`, and `GenericProjectionCriterion` (`ValuationLowestDegreeRename.lean:84-105`); proof explicitly notes the Lean box bounds vs strip condition. | none |
| `P7.S7.R40.L16` | `Formalism.MainNotions.G.WittPI.wittIdentity_holds` | **EXACT** | Matches `WittIdent` (`ObjBridge.lean:14-19`). | none |
| `P7.S7.R40.L17` | `Formalism.L2.G.Model.dual_edge` | **EXACT** | Matches `dual_edge`, `latDual_colSpan`, and `dual_edgeBasis` (`TestSideEdge.lean:135-145`). | none |
| `P7.S7.R40.L18` | `Formalism.L2.G.Model.testSide_of_core` | **EXACT** | Matches `FormCore` (`TestSideDef.lean:18-33`) $\implies$ `TestSide` (`ObjBridge.lean:143-160`). | none |
| `P7.S7.R40.L19` | `Formalism.MainNotions.G.Joints.coarse_units_lemma` | **EXACT** | Matches clauses 1, 3, 4, 5 of `adm22` (`TableLineDegreeFive.lean:141-159`), including $0^0 := 1$. | none |
| `P7.S7.R40` | `Formalism.L2.G.local_model_results` | **EXACT** | Accurately packages the 16 proved fields + conditional `testSide` (`L18` under `(FC)`) + partial `criterionClauseTwentyTwo` (`L19`) of `Loc6` and `Loc8` while excluding (L1)–(L10) and `R40.R1`. | none |
| `P7.S7.R40.R1` | `Formalism.L2.G.Loc` | **DEVIATION** | Described four fields of `Loc6`/`Loc8` as "the main theorems of other units of this section: two fields belong to Local Theorem II, `P7.S7.R33` (one of them is copied from the hypothesis)", whereas `Loc6.p39B` (`SelectionLemmas.SecondPartClosed`) is the plane-counting theorem in `P7.S7.R33`'s ledger, not Local Theorem II itself (`Loc6.p14R`). | Clarified to "four of their fields belong to other units of this section: two belong to the unit of Local Theorem II, `P7.S7.R33` (one is Local Theorem II in reduced form, copied from the hypothesis, and the other is the plane-counting theorem in its ledger)". |

### `P7_S7_f.tex` (9 results; `rem:P7.S7.R33.formal` and `rem:P7.S7.R33.ledger` are `rem:` remarks)

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| `P7.S7.R33.L1` | `Formalism.MainNotions.Pf14.manyEdges` | **EXACT** | Matches `ManyEdges` (`ScaleEdges/ManyEdges.lean:90-99`). | none |
| `P7.S7.R33.L2` | `Formalism.MainNotions.Pf14.smith_mem` | **EXACT** | Matches `smith_mem`, `dvd_of_add`, `goodRank_of_prim`, `GoodRankK`, and `ValLe` (`DvdOfAdd.lean`, `GoodRankOfPrim.lean`); `(i)` specialises local PID to DVR, matching `(iii)`. | none |
| `P7.S7.R33.L3` | `Formalism.MainNotions.Pf14.s7` | **EXACT** | Matches `S7` and `SrcTests` (`ScaleEdges/ManyEdges.lean:18-30, 100-108`). | none |
| `P7.S7.R33.L4` | `Formalism.MainNotions.Pf14.asm` | **DEVIATION** | Wrote `(F_{e,i})_{i\le N_e}`, which under `0\in\N` leaves `i=0` ambiguous when $N_e=0$ (Lean `EdgeFam` uses `Fin n`, empty at $n=0$; definition in line 140 uses $1\le i\le N$). | Changed `(F_{e,i})_{i\le N_e}` to `(F_{e,i})_{1\le i\le N_e}`. |
| `P7.S7.R33.L5` | `Formalism.MainNotions.Pf14.num` | **EXACT** | Matches `Num` and `Hyps`, `t0`, `om` (`ScaleEdges/ManyEdges.lean:48-67, 122-134`). | none |
| `P7.S7.R33.L6` | `Formalism.MainNotions.Pf14.edgeFamOf` | **EXACT** | Matches `EdgeFamOf` (`ScaleEdges/EdgeFamOf.lean:10-35`). | none |
| `P7.S7.R33.L7` | `Formalism.MainNotions.Pf14.edgeStep_of` | **DEVIATION** | Reused `c'` (`c'=\floor{c_G}` in `\omega`) inside `with c'=c^*+\omega` for `L6` (fault (d)); also indexed `l\le N_\flat` and `i\le N_\sharp` without `1\le`, ambiguous at $N_\flat=0$ or $N_\sharp=0$ (Lean `CloudAt` uses `Fin nb`, `Fin n2`; fault (a)). | Changed to `($1\le l\le N_\flat$)` and `($1\le i\le N_\sharp$)`, and `with $c^{\ast}+\omega$ in place of the parameter $c'$ of \cref{res:P7.S7.R33.L6}` (also renamed the local dummy `c'` to `c_\star` in `L8`'s proof). |
| `P7.S7.R33.L8` | `Formalism.MainNotions.Pf14.EdgeStep` | **EXACT** | Matches `EdgeStep` (`ScaleEdges/ManyEdges.lean:68-85`). | Proof only: renamed local variable `c'` to `c_\star` matching `L7`. |
| `P7.S7.R33` | `Formalism.L2.G.loc_proved` | **DEVIATION** | In `The property \mathrm{II}(\mathcal D,\mathcal L;K)`, `Q_p`, `N^+`, `D_{II}`, `t_{II}`, `\kappa_{II}` referenced `p`, `n'`, `\mathsf T` before they were quantified (`\mathrm{II}` quantifies them only afterward), and `L_1(p)` reused `p` alongside `p a prime of inert class` in `L_2` (fault (e)). | Introduced dummy prime variable $q\ge2$ in `L_1(q)` and `L_2`, and added `For any prime $p$, even integer $n'\ge2$ and subset $\mathsf T\subseteq\Z/n'$, put` before `Q_p`, `N^+`, `D_{II}`, `t_{II}`, `\kappa_{II}`. (Kept `x\ge\xF+1` in `(b)` as documented; see below.) |

---

## Lean Evidence for DEVIATION Results

### 1. `P7.S7.R40.L1` (`P7_S7_e.tex`: undefined `$h$` in `(a)`)

Lean source (`Formalism/GradedWeylDivisibility/FinalD.lean:18`, `StatementD.lean:24-31`, `StatementA.lean:44-50`):
```lean
-- FinalD.lean:18
theorem sSBasis : SSBasis

-- StatementD.lean:24-31
def SSBasis : Prop :=
  ∀ (R : Type) [CommRing R] [IsDomain R] (k n : ℕ) (ν : Fin n → ℕ),
    ∃ b : ssIdx k n ν → MvPolynomial (Fin k × Fin n) R,
      IsWeightBasis R k n ν b (fun m => rowWt m.1) ∧
      ∀ m : ssIdx k n ν, (colLex k n).degree (b m) = m.1 ∧ (colLex k n).leadingCoeff (b m) = 1 ∧
        ∃ (K : ℕ) (sz : Fin K → ℕ) (hsz : ∀ i, sz i ≤ n) (I : ∀ i, Fin (sz i) → Fin k),
          shapeDeg sz = ν ∧ (∀ i, StrictMono (I i)) ∧ b m = bideterminant R sz hsz I

-- StatementA.lean:44-50
def initMinor (R : Type*) [CommRing R] {r n s : ℕ} (I : Fin s → Fin r) (hs : s ≤ n) :
    MvPolynomial (Fin r × Fin n) R :=
  (Matrix.of fun p q : Fin s => (X (I p, Fin.castLE hs q) : MvPolynomial (Fin r × Fin n) R)).det
```
Each factor of `bideterminant` takes rows `{I p | p : Fin (sz i)}` (a column $C$ of $I$) and columns `{0, ..., sz i - 1}` (`Fin.castLE hs q`, i.e., $\{0,\dots,\abs{C}-1\}$). The printed lemma declared `\mathsf h,\mathsf n\ge1` and then wrote undefined italic `$h$` in `column sets initial segments $\{0,\dots,h-1\}` (while the proof introduced column lengths $h_i = \abs{I_i}$). Replaced by `with row sets the columns $C$ of $I$ and matching column sets $\{0,\dots,\abs{C}-1\}$`. Proof unchanged.

### 2. `P7.S7.R40.L14` (`P7_S7_e.tex`: omitted `\operatorname{char} K = 0` in `(a),(b)` and base field of `V(\lambda_0)` in `(c)`)

Lean source (`Formalism/PeriodIntegrals/AdmissibleModel/WeylDim.lean:314-317, 340-366, 370-404`; `ColumnSystems.lean:177-189`; `ProjectionLemmaBaseLevel.lean:227-232`; `TableLineDegreeFive.lean:116-121`):
```lean
-- WeylDim.lean:314, 370, 340
theorem weyl_dual_weight_admissible (D : Formalism.BasicNotions.D7) : Formalism.MainNotions.ColumnSystems.adm3 D
theorem gl_branching_dimension (D : Formalism.BasicNotions.D7) : Formalism.MainNotions.ColumnSystems.adm2 D
theorem weylV_proved : Formalism.MainNotions.flipOneThree.WeylV

-- ColumnSystems.lean:177-189
def adm2 (_D : Formalism.BasicNotions.D7) : Prop :=
  ∀ (K : Type) [Field K] [CharZero K] (n : ℕ) (lam : Fin (n + 1) → ℕ), Antitone lam → ...

def adm3 (_D : Formalism.BasicNotions.D7) : Prop :=
  ∀ (K : Type) [Field K] [CharZero K] (n : ℕ) (nu : Fin n → ℕ), Antitone nu → ...

-- ProjectionLemmaBaseLevel.lean:227-232
def WeylV : Prop :=
  ∀ (Kf : Type) [Field Kf] (n' m : ℕ) (lam0 : Fin n' → Fin (m + 1) → ℤ), IsDominant lam0 → ...
```
Although `WeylDim.weyl_dualWeyl` proves the Weyl dimension formula without `[CharZero K]`, both `weyl_dual_weight_admissible` (`adm3`, the first Lean root of `L14` and exported as `Loc8.windowClauseThree`) and `gl_branching_dimension` (`adm2`, exported as `Loc8.windowClauseTwo`) retain `[CharZero K]`, whereas `WeylV` (`FewBadOrbits`) is stated for every `[Field Kf]`. Furthermore, `Recollections` defined $V(\lambda_0)$ over the datum field $\mathsf K$, whereas `L14(c)` sits under `Let $K$ be a field`. Restricted `(a)` and `(b)` to $\operatorname{char} K = 0$ matching `adm3`/`adm2`, specified $V(\lambda_0):=\bigotimes_s\nabla_K(\nu(\lambda_s))$ over $K$ `(for every field $K$; ...)` in `(c)`, and adjusted the parenthetical in the proof from `(In the formalization (a) and (b)...` to `(As in the formalization, \textup{(a)} and \textup{(b)}...`. Checked across all `sections/*.tex`: no other file cites `res:P7.S7.R40.L14`.

### 3. `P7.S7.R40.R1` (`P7_S7_e.tex`: characterization of `Loc6.p39B`)

Lean source (`Formalism/LocalToGlobal/GroupLattices/AdmissibleFamilyNoKernel.lean:36-39`, `Formalism/SharpRestriction/GrowthBounds/PlaneCountTheoremWithConstants.lean:1059-1064, 1290-1295`, `SegmentDegree.lean:33-37`):
```lean
structure Loc : Prop where
  p14R : ∀ D : D7, SecondTheoremReduced D

structure Loc6 : Prop where
  p14R : ∀ D : D7, SecondTheoremReduced D
  p39B : ∀ D : D7, SelectionLemmas.SecondPartClosed D
  ...

structure Loc8 : Prop where
  p13B : ∀ D : D7, flipOneThree.SecondPartClosed D
  p13A : ∀ D : D7, flipOneThree.IntegralityFromMetricForLargeConstants D
  ...
```
`Loc6.p14R` is Local Theorem II in reduced form (`SecondTheoremReduced`, copied from `Loc.p14R`), while `Loc6.p39B` is `SelectionLemmas.SecondPartClosed` (`SegmentDegree.secondPartClosed`), which is the plane-counting / segment-degree theorem recorded in `P7.S7.R33`'s Ledger (C) (`rem:P7.S7.R33.ledger`, `plane_count_theorem_with_constants`) rather than "one of the main theorems of other units". Corrected `P7.S7.R40.R1` minimally so it says two fields "belong to the unit of Local Theorem II, `P7.S7.R33` (one is Local Theorem II in reduced form, copied from the hypothesis, and the other is the plane-counting theorem in its ledger)".

### 4. `P7.S7.R33.L4` (`P7_S7_f.tex`: 0-based index ambiguity when $N_e = 0$)

Lean source (`Formalism/SharpRestriction/GrowthBounds/ScaleEdges/ManyEdges.lean:32-44, 109-121`, `ScaleNegMono.lean:56-91`):
```lean
def EdgeFam ... (tS tT D cStar : ℕ) (e : Edge W Qq (m + 1)) (n : ℕ) : Prop :=
  ∃ F : Fin n → Vsp Kf lam0, ...
```
In Lean, `Fin n` is empty when `n = 0`. In the printed statement, line 140 uses $1$-based indexing ($F_1,\dots,F_N$), whereas line 146 wrote `(F_{e,i})_{i\le N_e}`; under the paper's convention $0\in\N$, $i\le 0$ would ask for a single vector $F_{e,0}$ when $N_e=0$ (`nE e = 0`, which is permitted in `Asm` and `L4`). Replaced `(F_{e,i})_{i\le N_e}` by `(F_{e,i})_{1\le i\le N_e}`. Proof unchanged.

### 5. `P7.S7.R33.L7` (`P7_S7_f.tex`: `c'` symbol reuse and index range at $N_\flat=0$ / $N_\sharp=0$)

Lean source (`Formalism/SharpRestriction/GrowthBounds/ScaleEdges/SymbolRealisableBound.lean:67-93`, `EdgeFamOf.lean:10-35`, `InitialLevelMonoWeights.lean:30-181`):
```lean
-- SymbolRealisableBound.lean:71, 76, 82
def CloudAt ... {nb : ℕ} (FsB : Fin nb → ...) : Prop :=
  ... ∃ (n2 oS tT D1 : ℕ) (sh : Fin n2 → Vsp Kf (restW TT lam0)), ...

-- EdgeFamOf.lean:18-19
∀ (nb n2 T oS tT D1 cStar c' : ℕ), cStar + oS ≤ c' → 2 * (D1 + 1) ≤ c' →
∀ (Fvb Sy : Fin nb → Vsp Kf fl) (sh : Fin n2 → Vsp Kf rest), ...
```
Two issues in the printed conclusion (line 231):
1. Letter collision (fault (d)): `\omega = \varrho\abs{\mathsf T}c''+2\varrho n'c'` already binds `c'` to the local datum's coordinate bound `cpp`, while the end of the same sentence wrote `satisfying (P1) to (P5) of \cref{res:P7.S7.R33.L6} with c'=c^*+\omega` to name `L6`'s parameter `c'` (`cPrime`).
2. Index range (fault (a)): `($l\le N_\flat$)` and `($i\le N_\sharp$)` become $1$-element sets $\{0\}$ under $0\in\N$ when $N_\flat=0$ (`nb = Module.finrank O Sg`) or $N_\sharp=0$ (`n2`), whereas Lean indexes over `Fin nb` and `Fin n2`.
Changed to `($1\le l\le N_\flat$)`, `($1\le i\le N_\sharp$)`, and `with $c^{\ast}+\omega$ in place of the parameter $c'$ of \cref{res:P7.S7.R33.L6}`; also renamed the dummy `c'` to `c_\star` inside `L8`'s proof (`line 252`).

### 6. `P7.S7.R33` (`P7_S7_f.tex`: unbound `p`, `n'`, `\mathsf T` in `II(\mathcal D,\mathcal L;K)`, plus note on `(b)`)

Lean source (`Formalism/LocalToGlobal/GroupLattices/AdmissibleFamilyNoKernel.lean:284-286`, `PlaneCountTheoremWithConstants.lean:831-833, 913-914, 941-956, 1740-1749`, `IsResidueClassZero.lean:51-55, 87, 186-204`):
```lean
-- IsResidueClassZero.lean:51-55, 87, 186-204
def L1 (D : D7) (s : Scale) (p : ℕ) : ℕ := ⌈Real.logb p (((D.R.k : ℝ) * s.x ^ Scale.A) ^ 4)⌉₊
def L2 (D : D7) (s : Scale) : ℕ :=
  2 * sSup {l | ∃ p : ℕ, p.Prime ∧ D.host.cls p = PrimeClass.inertClass ∧ l = L1 D s p}
def Qp (s : Scale) (p : ℕ) : ℝ := (p : ℝ) ^ (Gp s)
def NplusF (s : Scale) (n' : ℕ) : ℝ := 40 * (n' : ℝ) * s.delta1
def DIIf (K : Consts) (L : SizeData₂ D) (p n' : ℕ) : ℕ := ...
def tIIf (K : Consts) (L : SizeData₂ D) (p n' N : ℕ) : ℝ := ...
def kapIIf (K : Consts) (L : SizeData₂ D) (N : ℕ) : ℝ := ...
```
In the paragraph defining `The property \mathrm{II}(\mathcal D,\mathcal L;K)`, `L_1(p)` and `L_2` reused `p` as a dummy prime alongside the free occurrences of `p, n', \mathsf T` in `Q_p`, `N^+`, `D_{II}`, `t_{II}`, `\kappa_{II}` **before** `for every prime p, every even n'\ge 2, ..., every \mathsf T \subseteq \Z/n'` appeared in line 283 (fault (e)). Fixed by using `q\ge2` in `L_1(q)` and `L_2`, and adding `For any prime $p$, even integer $n'\ge2$ and subset $\mathsf T\subseteq\Z/n'$, put` before `Q_p`, `N^+`, `D_{II}`, `t_{II}`, `\kappa_{II}`.

**Note on `(b)` (`x \ge \xF + 1` vs `Ev`):** In Lean, `Adm6F Fm` (`PlaneCountTheoremWithConstants.lean:913-914`) concludes `Ev Fm ...` (`∃ x0, ∀ x ≥ x0, ...`), whereas printed `(b)` has `x \ge \xF + 1`. Kept `x \ge \xF + 1` unchanged because:
1. `rem:P7.S7.R33.formal`(4) already explicitly documents this difference;
2. `second_theorem_closed_form` (`PlaneCountTheoremWithConstants.lean:1740-1749`) produces `x_0 = 0` (`⟨0, fun x _ i => h (Fm.D x i)⟩`), and `family_second_bound_of_theorem` (`941-956`) intersects it with `Ev.x1 Fm` (`831-833`: `x_0 = Fm.x1 + 1`), so Lean's proof literally establishes `Adm6F Fm` with threshold `\xF + 1`;
3. `P7_S8.tex:86` explicitly invokes `(b)` and the last sentence of `(c)` at every point with `x \ge \xF + 1`.

---

## Proofs / Ledger Check

- Every edited statement preserves the proof in full:
  - `P7.S7.R40.L1`: Proof already explicitly writes `row sets I_1,\dots,I_K with \abs{I_i}=h_i and column sets \{0,\dots,h_i-1\}`.
  - `P7.S7.R40.L14`: Proof already explicitly notes that its argument uses `L1` (valid for any field) while `(a)` and `(b)` in Lean assume characteristic $0$; updated the parenthetical wording to match.
  - `P7.S7.R40.R1`: Remark only; `\Lean` line already listed `Loc6.p14R, Loc6.p39B (SelectionLemmas.Pf.secondPartClosed)`.
  - `P7.S7.R33.L4`: Proof holds verbatim (quantifying `e \in \mathcal E` and using `i \in \{1,\dots,N_e\}`).
  - `P7.S7.R33.L7` / `L8`: `L7`'s proof is in `rem:P7.S7.R33.ledger`; `L8`'s proof already defines `c_\star = c^{\ast}+\omega` and passes `c_\star` in place of `L6`'s `c'`.
  - `P7.S7.R33`: Proof (part `(b)`) fixes `p, n', \mathsf T` and applies `DIIf, tIIf, kapIIf` uniformly; no proof change needed.
- Therefore `needs_proof_repair = []` and no new `Ledger` remark was added.
