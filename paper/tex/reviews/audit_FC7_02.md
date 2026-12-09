# Statement Audit, Batch FC7_02

File: `E:/Riemann Hypothesis/paper/tex/sections/P7_S7_f.tex` (Part VII, Section 7, chunk f: unit `P7.S7.R33`, Local Theorem II at small primes).
Scope of this batch (16 results): `res:P7.S7.R33.L9`, `res:P7.S7.R33.L10`, `res:P7.S7.R33.L11`, `res:P7.S7.R33.L12`, `res:P7.S7.R33.L13`, `res:P7.S7.R33.L14`, `res:P7.S7.R33.L15`, `res:P7.S7.R33.L16`, `res:P7.S7.R33.L17`, `res:P7.S7.R33.L18`, `res:P7.S7.R33.L19`, `res:P7.S7.R33.L20`, `res:P7.S7.R33.L21`, `res:P7.S7.R33.L22`, `res:P7.S7.R33.L7`, `rem:P7.S7.R33.formal`.
Source of truth: `E:/Riemann Hypothesis/lean-archive/lean/src` (read-only, inspected via `analysis/rhq.py` and `analysis/rhx.py`).
Pre-audit backup: `E:/Riemann Hypothesis/paper/tex/build/scratch_audit_FC7_02/orig/P7_S7_f.tex`.

## Totals

| results_audited | exact | deviations | wrong | not_checked | statements_corrected | needs_proof_repair |
|---|---|---|---|---|---|---|
| 16 | 9 | 6 | 1 | 0 | 7 | 0 (`[]`) |

Recompilation after edits (`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P7_S7_f.tex" --name P7_S7_f_audit`):
- `OK  P7_S7_f_audit  pages=32  pdf=E:\Riemann Hypothesis\paper\tex\build\P7_S7_f_audit\main.pdf`
- `undefined references (expected for other sections): 66 | undefined control sequences: 0 | multiply defined labels: 0 | overfull boxes > 10pt: 0 (max 6pt)`

No printed proof was touched, and every printed proof (as well as every downstream caller in `P7_S7_f.tex`) remains valid verbatim; no new `Ledger` remark is needed (`needs_proof_repair = []`).

---

## Summary Table

| id | first Lean root | verdict | what differed | what you changed |
|---|---|---|---|---|
| `res:P7.S7.R33.L9` | `Formalism.MainNotions.TestSideCounting.tr_tens_lift` | **DEVIATION** | Preamble binds $\lambda$ and a general family $\mathbf M=(M_s)$ in $\GL_{\mathsf k}(\mathcal K)$; `(ii)` locally quantifies $g\in\GL_{\mathsf k}(\mathbf W)$ and reuses $M_s$ for $\mathsf h_s g_s^{-T}\Pi_w$; `(iii)` then uses $g$ unbound outside `(ii)`, re-binds $\lambda$, and leaves $\mathbf M$ ambiguous between the general family of the preamble and the specific $M_s$ of `(ii)`. | In `(iii)`, quantified $\mu$, any family $\mathbf M=(M_s)$ in $\GL_{\mathsf k}(\mathcal K)$, and $g\in\GL_{\mathsf k}(\mathbf W)$ explicitly, with $\tau^{\mathsf h,g}$ as in `(ii)` (displayed the two identities to avoid an overfull box). |
| `res:P7.S7.R33.L10` | `Formalism.MainNotions.Pf14.theta_exists` | **DEVIATION** | In `(i)`, $\xi_{s,0},\dots,\xi_{s,\mathsf k-1}$ were defined in line 232 in the entries of $\mathbf y_s$ (hence in $R[\mathbf y_s]$), whereas $D_R(\nu(\lambda_{\mathsf d}^{(s)}))\subseteq R[\mathbf y]$ (`res:P7.S7.R01`~(c)) is in the single matrix $\mathbf y$ (Lean `Nv` lies in $R[\mathbf y]$ before `Th0` applies `blockEmb`). Also `theta_exists` allows an arbitrary parity vector `vec` and `IsFlat vec d lam0`, here instantiated at `vecE n'` and $\lambda_{\mathsf d}=\mathrm{flW}(\mathsf d)$. | Inserted `(with $\mathbf y$ in place of $\mathbf y_s$)` after `in $\xi_{s,0},\dots,\xi_{s,\mathsf k-1}$` in `(i)`. |
| `res:P7.S7.R33.L11` | `Formalism.MainNotions.Pf14.edgePlane` | **EXACT** | Matches `EdgePlane` (`ObjBridge.lean:75-89`) under the section's domain $0\le\varrho\le\mathsf k$ where $\Pi_p$, edge bases and $\mathsf P_\varrho(g)$ are defined (`IsEdge` forces $\varrho\le\mathsf k$ in `(i)`, Lean assumes `r ≤ m+1` in `(ii)`). | none |
| `res:P7.S7.R33.L12` | `Formalism.MainNotions.G.Frames` | **DEVIATION** | Header imposed $1\le\varrho<\mathsf k$ on all of `(a)`–`(g)`, whereas `Frames`, `Frames.Valid` and `FramesOK` (`(a)`) take $(n',\varrho)$ with no $\mathsf k$ or $\varrho<\mathsf k$ (causing `L13` to be undefined at $\mathsf k\le\varrho$); only `(c)`, `(d)` and `(g)` (plus `(e),(f)` via $(\mathrm H_C)$) use $1\le\varrho<\mathsf k$. | Changed `$1\le\varrho<\mathsf k$` in the header to `$\varrho\ge1$`, and placed `$1\le\varrho<\mathsf k$` in `(c)`, `(d)` and `(g)`. |
| `res:P7.S7.R33.L13` | `Formalism.MainNotions.Pf14.frames_of` | **WRONG** | (1) Ill-defined on the subrange $1\le\mathsf k\le\varrho$ (allowed by a local datum of type II with `(H1)` and `(H2)`, since `(H8)` is not assumed), where `L12`'s header $1\le\varrho<\mathsf k$ failed so "frame system for $(\mathsf T,\varrho)$" was undefined; (2) `frames_of` is purely combinatorial and does not assume a prime $p\ge13$, an unramified quadratic setting, or the weight/size fields of a local datum of type II. | Replaced the local-datum/`(H1)` hypothesis by `Let $n'\ge2$ be even, $\varrho\ge2$, $L_1\ge1$ and $L_2\ge0$ integers, $0<\delta\le1$, $h\ge0$ and $z>1$ real numbers, and $\mathsf T\subseteq\Z/n'$ satisfy (H2), with $U,M_0,G',N_1$ attached to $(\varrho,\delta,h,z)$ as above.` |
| `res:P7.S7.R33.L14` | `Formalism.MainNotions.Pf14.symbol_space_at` | **EXACT** | Matches `symbol_space_at` combined with `plane_count_theorem_with_constants` (`GainBoundAt.lean:261-306`, `PlaneCountTheoremWithConstants.lean:1089-1097`), including $C_g=3041+\abs{C_k}$; replacing `flatDeg lam0` by $\mathsf d$ is identical on $\mathsf T$ (where all $y^\flat$ and $\mathsf d_E$ indices lie). | none |
| `res:P7.S7.R33.L15` | `Formalism.MainNotions.Pf14.sources_realisable_holds` | **EXACT** | Matches `sources_realisable_holds` (`SymbolRealisableIffGeneralRank.lean:93-126`, $C_1=30$), `SymbolRealisableBound` and `SymbolRealisableAt`, with `symB` identified with $P\cdot\mathfrak D$ by `subst_SPtrue` (disclosed at line 350 and `rem:P7.S7.R33.ledger`). | none |
| `res:P7.S7.R33.L16` | `Formalism.MainNotions.Pf14.flatSrc` | **EXACT** | Matches `flatSrc` (`FlatSrc.lean:60-78`) instantiated at $\Theta_{\mathsf h}$ of `L10` ($1\le\varrho<\mathsf k$, $\mathsf k\ge2$) and `edgePlane` of `L11`, proved in print. | none |
| `res:P7.S7.R33.L17` | `Formalism.MainNotions.Pf14.CloudStep` | **EXACT** | Matches the common hypotheses of `CloudStep`, `PrimStep`, `TestStep`, `CloudBStep`, `FlatStep`, together with `dT` and `restW` (`SymbolRealisableBound.lean:26-30, 112-143`, `SourcePrimitiveIntegrality.lean:115-180`). | none |
| `res:P7.S7.R33.L18` | `Formalism.MainNotions.TestSideCounting.rest6a` | **EXACT** (stronger) | `rest6a` (`PrimStep.lean:11-12`) proves `SourcePrimitiveIntegrality D CLa Ck Crk Cdeg` with threshold $C_1=1$; the printed lemma drops the unused master datum/`admitted` premise and proves `PrimStep C CLa` in full in print for all $C\ge1$ and $C_{\rm La}\in\R$. | none |
| `res:P7.S7.R33.L19` | `Formalism.MainNotions.Pf14.count_of_exact` | **DEVIATION** | Wrote `let $\mathsf d,\lambda_1,\lambda_2,\omega$ and $N_\sharp$ be as in \cref{res:P7.S7.R33.L17}`, whereas $\omega$ does not appear in `L17` (defined in `L5` and `L12(e)`), $N_\sharp$ is defined in `\eqref{eq:P7.S7.R33.Nsharp}` outside `L17`, $\mathsf d$ is defined in `L12(e)` (`L17` also assumes a Witt identification, frame system, $C_{\rm La}$ and $E$, which `L19` does not), and $\lambda_1$ is unused. | Defined $\mathsf d$ and $\lambda_2=\lambda_0-\lambda_{\mathsf d}$ inline and referenced `\cref{res:P7.S7.R33.L5}` for $\omega$ and `\eqref{eq:P7.S7.R33.Nsharp}` for $N_\sharp$. |
| `res:P7.S7.R33.L20` | `Formalism.MainNotions.TestSideCounting.restCloudB_of_op` | **DEVIATION** | (1) Letter reuse (fault (d)): `$c$` was used both as a column index `$0\le c,c_1<\mathsf k$` in $\mathsf E^{(s)}_{c,c_1}$ and for the coefficient matrix `$c\in O^{N\times N_2}$` in the same paragraph; (2) stated `$C_\Lambda>0$` instead of `$C_\Lambda\ge1$`, whereas `\cref{res:P7.S7.R33.L17}` (invoked "for this $C$" for all $C\ge C_\Lambda$, and in `L22` for $C\ge\max(C_\Lambda,C_F)$) requires $C\ge1$ (Lean's `restCloudB_of_op` gives $C_\Lambda\ge2\ge1$). | Changed `$C_\Lambda>0$` to `$C_\Lambda\ge1$` and renamed the column index `$c$` to `$c_0$` in `$0\le c_0,c_1<\mathsf k$` and `$\mathsf E^{(s)}_{c_0,c_1}=X_{s,c_0}\,\partial/\partial X_{s,c_1}$`. |
| `res:P7.S7.R33.L21` | `Formalism.MainNotions.TestSideCounting.restFlat_of_Xi` | **DEVIATION** | Stated `$C_F>0$` instead of `$C_F\ge1$`, whereas `\cref{res:P7.S7.R33.L17}` (invoked "for this $C$" for all $C\ge C_F$, and in `L22` for $C\ge\max(C_\Lambda,C_F)$) requires $C\ge1$ (Lean's `restFlat_of_Xi` / `restFlat_of` gives $C_F\ge1$). | Changed `$C_F>0$` to `$C_F\ge1$`. |
| `res:P7.S7.R33.L22` | `Formalism.MainNotions.TestSideCounting.test_bound_of_two_halves` | **EXACT** | Matches `test_bound_of_two_halves`, `RemainingInputsAfter`, `TestStep` and `TestAt` (`TestSideExplicitIdentification.lean:149-200`, `SourcePrimitiveIntegrality.lean:94-112, 148-188`), inheriting $C\ge\max(C_\Lambda,C_F)\ge1$ cleanly from `L20` and `L21`. | none |
| `res:P7.S7.R33.L7` | `Formalism.MainNotions.Pf14.edgeStep_of` | **EXACT** (stronger) | `edgeStep_of` (`InitialLevelMonoWeights.lean:30-181`) combines `L7` with `edgeFamOf` (`L6`, split out in `L8`); `L7` states the pre-`L6` data and strengthens $C_1>0$ to $C_1\ge\max(2,C_{D1})$ (matching line 40 of `edgeStep_of`), proved in print modulo the four ledgered propositions. | none |
| `rem:P7.S7.R33.formal` | (remark on `Formalism.L2.G.loc_proved` et al.) | **EXACT** | Accurately describes `Loc` / `SecondTheoremReduced` / `admitted` (37 conjuncts, 2 discarded auxiliary hypotheses in `criterion_restricted_of_closed`), `LPOneEvery` (`R40.L10`), `BePerfect` (`R40.L8`), the $\delta,h,z$ domain and `(H8)` natural subtraction in `tableLineDegreeFive.aux₃`, and `SecondTheoremAtFamily` / `OrbitValuationBound` / `Adm6F` via `FamCore.Win_unb` and `FamCore.Ix_win`. | none |

---

## Details and Lean Evidence for DEVIATION and WRONG Results

### 1. `res:P7.S7.R33.L9` — DEVIATION (symbol shadowing and unbound variable in `(iii)`)

Lean (`Formalism/SharpRestriction/GrowthBounds/DualFockLinear/OneSidedLemma4.lean:66-100`, `TransStep.lean:61-108`, `Formalism/LocalToGlobal/GroupLattices/FockModels/FlatModels/LaTwTranspose.lean:121-125`):
```lean
theorem tr_tens_lift (O Kf : Type) [CommRing O] [Field Kf] [Algebra O Kf] (m : ℕ) (lam : S → Fin (m + 1) → ℤ)
    (M : S → Matrix (Fin (m + 1)) (Fin (m + 1)) Kf) (hM : ∀ s, IsUnit (M s).det)
    (sO : MvPolynomial (S × (Fin (m + 1) × Fin (m + 1))) O)
    (h : sO ∈ tensorLat O O (fun s => dualWeyl O (m + 1) (m + 1) (nuOf (lam s)))) :
    ∃ y ∈ tensorLat O Kf (fun s => nablaLTw O Kf m (lam s) (M s)),
      (∏ s, (M s).det ^ (lam s (Fin.last m))) • blockAct Kf M y = map (algebraMap O Kf) sO

def Mx (ι : Qq →+* Kf) (σ : Qq ≃+* Qq) (w : O) (φ : WF p n' ≃+* W) (r : ℕ) {m : ℕ} (pos : S → Fin n')
    (hmat : Matrix (Fin (m + 1)) (Fin (m + 1)) Qq) (g : Matrix (Fin (m + 1)) (Fin (m + 1)) (WF p n')) (x : S) :
    Matrix (Fin (m + 1)) (Fin (m + 1)) Kf :=
  la_tw ι σ (pos x).val (hmat * ((matQ φ g)⁻¹).transpose) * lb_D (m + 1) r (algebraMap O Kf w)
```
In `L9`, the opening sentences bind a dominant weight $\lambda$ and an arbitrary family $\mathbf M=(M_s)_{0\le s<n'}$ in $\GL_{\mathsf k}(\mathcal K)$. Item `(ii)` then introduces $g\in\GL_{\mathsf k}(\mathbf W)$ locally and writes `put $M_s=\mathsf h_s\,g_s^{-T}\,\Pi_w$`, shadowing $M_s$. Item `(iii)` then wrote `For dominant weights $\lambda,\mu$, $v\in V_\lambda$ and $v'\in V_\mu$: $\mathrm T^{\lambda+\mu}_{\mathbf M}(vv')=\dots$ and $\tau^{\mathsf h,g}_{\lambda+\mu}(vv')=\dots$`, leaving $g$ unbound outside `(ii)`, re-binding $\lambda$, and leaving $\mathbf M$ ambiguous between the general family and `(ii)`'s specific matrix family. Edited `(iii)` to quantify $\mu$, any family $\mathbf M=(M_s)$ in $\GL_{\mathsf k}(\mathcal K)$, and $g\in\GL_{\mathsf k}(\mathbf W)$ explicitly, referencing $\tau^{\mathsf h,g}$ of `(ii)`. Proof unchanged and valid.

### 2. `res:P7.S7.R33.L10` — DEVIATION (polynomial variable mismatch between $\mathbf y_s$ and $\mathbf y$ in `(i)`)

Lean (`Formalism/LocalToGlobal/GroupLattices/FockModels/FlatModels/Letter.lean:16-18`, `PolynomialThetaProduct.lean:121-123`, `Formalism/SharpRestriction/GrowthBounds/ScaleEdges/SourcePrimitiveIntegrality.lean:21-30`):
```lean
def Nv (R : Type) [CommRing R] (m : ℕ) (vec : Bool) (c : Fin (m + 1)) :
    MvPolynomial (Fin (m + 1) × Fin (m + 1)) R :=
  if vec then X (c, 0) else (genM R m).adjugate (Fin.last m) c

def Th0 (R : Type) [CommRing R] (m : ℕ) (vec : S → Bool) :
    MvPolynomial (S × Fin (m + 1)) R →ₐ[R] MvPolynomial (S × (Fin (m + 1) × Fin (m + 1))) R :=
  aeval fun v => blockEmb R v.1 (Nv R m (vec v.1) v.2)
```
In `res:P7.S7.R01`~(c) (`P7_S7_a.tex:28-33`), $D_R(\nu)$ is an $R$-submodule of $R[\mathbf y]$ (variables $y_{\alpha,c}$), whereas $\xi_{s,c}$ was defined in `P7_S7_f.tex:232` in the entries of $\mathbf y_s$ (`(\mathbf y_s)_{c,0}` for even $s$, adjugate of $\mathbf y_s$ for odd $s$), i.e., `blockEmb R s (Nv R m (vecE n' s) c)` in $R[\mathbf y_s]\subseteq R[\mathbf y_0,\dots,\mathbf y_{n'-1}]$. Thus in `(i)` the monomials in $\xi_{s,0},\dots,\xi_{s,\mathsf k-1}$ lie in $R[\mathbf y_s]$ rather than $D_R(\nu(\lambda_{\mathsf d}^{(s)}))\subseteq R[\mathbf y]$ (the proof on line 277 already treated $\xi_{s,c}$ as $y_{c,0}$). Clarified `(i)` by inserting `(with $\mathbf y$ in place of $\mathbf y_s$)`. (Note also that `theta_exists` in Lean is stated for an arbitrary `vec : Fin n' → Bool` and `IsFlat vec d lam0`; `L10` states the `vecE n'` / `flW d` instance used throughout the section, together with `IsTrueTheta` and `tr_theta`.) Proof unchanged and valid.

### 3. `res:P7.S7.R33.L12` — DEVIATION (spurious $1\le\varrho<\mathsf k$ placed on `(a)`)

Lean (`Formalism/SharpRestriction/GrowthBounds/SegRing.lean:12-16, 46-59, 79-107`, `ScaleEdges/FramesOf.lean:10-15`, `SourceCleaning.lean:281-287`):
```lean
structure Frames (n' r : ℕ) where
  TT : Finset (Fin n')
  J : ℕ
  fr : ℤ → ℕ → ℤ

def FramesOK {n' r : ℕ} [NeZero n'] (TT : Finset (Fin n')) (L₁ L₂ N₁ G' : ℕ) (F : Frames n' r) : Prop :=
  F.TT = TT ∧ F.Valid L₁ N₁ ∧ (∀ j : ℤ, F.fr j (r - 1) - F.fr (j - 1) 0 < G') ∧ ...

def XX' (O : Type*) [CommRing O] (r K : ℕ) [NeZero r] [NeZero K] {n' : ℕ} [NeZero n'] (F : Frames n' r) ...
```
In Lean, `Frames`, `Frames.Valid` and `FramesOK` (`L12(a)`) do not involve $\mathsf k$ at all (only $\varrho\ge1$ is used in `L12(a)` for $\mathsf z_\gamma=\mathsf z_{\gamma,\varrho-1}$); the rank split $\mathsf k = r + K$ with `[NeZero r] [NeZero K]` ($1\le\varrho<\mathsf k$) enters only in `(c)`, `(d)` and `(g)` (and is automatic in `(e)`, `(f)` from $(\mathrm H_C)$). Placing $1\le\varrho<\mathsf k$ in the opening line of `L12` restricted `(a)` unnecessarily and left `L13` ill-defined for $\mathsf k\le\varrho$. Changed the header of `L12` to `$\varrho\ge1$` and placed `$1\le\varrho<\mathsf k$` in `(c)`, `(d)` and `(g)`.

### 4. `res:P7.S7.R33.L13` — WRONG (ill-defined at $1\le\mathsf k\le\varrho$ as printed; spurious local-datum and prime/setting hypotheses)

Lean (`Formalism/SharpRestriction/GrowthBounds/ScaleEdges/FramesOf.lean:25-27`, `TableLineDegreeFive.lean:17-19`):
```lean
theorem frames_of {n' : ℕ} [NeZero n'] (TT : Finset (Fin n')) (r L₁ L₂ : ℕ) (de h x : ℝ) (hn : Even n')
    (hr : 2 ≤ r) (hL1 : 1 ≤ L₁) (hO : tableLineDegreeFive.OrbitHyp n' TT r L₁ L₂ de h x) :
    ∃ F : Frames n' r, FramesOK TT L₁ L₂ (orbitWindowCount r de h x) (goodG' r de h x) F
```
Two faults were present in `L13`:
1. **Ill-defined on part of its stated parameter range:** `L13` assumed a local datum of type II ($\mathsf k\ge1$) satisfying `(H1)` ($p\ge13$, $\varrho\ge2$) and `(H2)` with $L_1\ge1$, without `(H8)`. Whenever $1\le\mathsf k\le\varrho$ (for instance $\mathsf k=1,\varrho=2$), all hypotheses of `L13` held, yet `L12` defined frame systems only under $1\le\varrho<\mathsf k$.
2. **Spurious hypotheses vs `frames_of`:** `frames_of` is purely combinatorial on $\Z/n'$ and assumes neither a prime $p\ge13$, nor an unramified quadratic setting $(W,O,w,\sigma,\iota)$, nor the weight/size parameters $(\mathsf k,\lambda_0,\alpha,\beta,a_\ast,Y,c',c'',D,c^\ast)$ of a local datum of type II. (As noted in `rem:P7.S7.R33.formal`~(3), $0<\delta\le1$, $h\ge0$, $z>1$ are kept so that `(H2)` is an instance of `res:P2.S4.R05a`~(2).)

Replaced the hypothesis of `L13` by `Let $n'\ge2$ be even, $\varrho\ge2$, $L_1\ge1$ and $L_2\ge0$ integers, $0<\delta\le1$, $h\ge0$ and $z>1$ real numbers, and $\mathsf T\subseteq\Z/n'$ satisfy (H2), with $U,M_0,G',N_1$ attached to $(\varrho,\delta,h,z)$ as above.` Combined with the edit to `L12`, the statement is well-defined everywhere and matches `frames_of`; the printed proof of `L13` and its invocation in `L7` hold verbatim.

### 5. `res:P7.S7.R33.L19` — DEVIATION (inaccurate cross-reference for symbols in statement)

Lean (`Formalism/SharpRestriction/GrowthBounds/ScaleEdges/RemainingWeightVectorCount.lean:83-88`, `EdgeLatticeAdaptedBasis.lean:215-217`, `OrdMaxRest.lean:41-43`):
```lean
theorem count_of_exact (D : Formalism.BasicNotions.D7) (h35 : tableLineDegreeFive.FewBadOrbits D) {C : ℝ} (hC : 2 ≤ C)
    ... (H : Hyps C p n' m r TT L₁ L₂ de h x lam0 aT bT a Y cpp c0 Dp cStar)
    (Kf : Type) [Field Kf] (n2 : ℕ) (hn2 : (n2 : ℚ) = remainingWeightVectorCount TT lam0) :
    (1 - ((m + 1 : ℕ) : ℝ) * c0 / a) ^ TT.card * (dimV Kf lam0 : ℝ) ≤
      (∏ t ∈ TT, ((Nat.choose (flatDeg lam0 t + (m + 1) - 1) (m + 1 - 1) : ℕ) : ℝ)) * n2

theorem ordMax_rest {n' m : ℕ} (hm : 2 ≤ m) ... (hW : tableLineDegreeFive.WeightHyp TT aT bT cpp c0 a lam0) (r : ℕ) :
    ordMax r (restW TT lam0) ≤ ((r * TT.card * c0 + 2 * r * n' * cpp : ℕ) : ℤ)
```
Line 454 of `L19` wrote `let $\mathsf d,\lambda_1,\lambda_2,\omega$ and $N_\sharp$ be as in \cref{res:P7.S7.R33.L17}`. However, $\omega$ does not appear in `L17` at all (it was defined in `L5` and `L12(e)`), $N_\sharp$ is defined in `\eqref{eq:P7.S7.R33.Nsharp}` outside `L17`, $\mathsf d$ is defined in `L12(e)` (`L17` also assumes a Witt identification $\varphi$, a frame system $\Phi$, $C_{\rm La}$ and $E$, none of which `L19` assumes), and $\lambda_1$ does not appear in `L19` or its proof. Replaced that clause with `put $\mathsf d(s)=\lambda_0(s,0)-\lambda_0(s,1)$ for $s\in\mathsf T$ and $\mathsf d(s)=0$ for $s\notin\mathsf T$, $\lambda_2=\lambda_0-\lambda_{\mathsf d}$, and let $\omega$ be as in \cref{res:P7.S7.R33.L5} and $N_\sharp$ as in \eqref{eq:P7.S7.R33.Nsharp}`. Proof unchanged and valid.

### 6. `res:P7.S7.R33.L20` — DEVIATION (letter `$c$` reused with two meanings; threshold `$C_\Lambda\ge1$` needed for `L17`)

Lean (`Formalism/SharpRestriction/GrowthBounds/DualFockLinear/LogSizeBoundLe.lean:168-173`, `TestSideExplicitIdentification.lean:9-56, 142-143`):
```lean
theorem restSize : RestSize := ⟨4, 2, by norm_num, by norm_num, fun C hC => sizeStep C hC⟩

theorem restCloudB_of_op (D : Formalism.BasicNotions.D7) (CLa Ck Crk Cdeg : ℝ) (hop : RestTSOp D CLa Ck Crk Cdeg) :
    RestCloudB D CLa Ck Crk Cdeg :=
  restCloudB_of_two D CLa Ck Crk Cdeg hop restSize
```
Two issues in the statement of `L20`:
1. **Letter reuse (fault (d)):** Line 479 bound `$c$` as a column index in `For $s\in\mathsf T$ and $0\le c,c_1<\mathsf k$ let $\mathsf E^{(s)}_{c,c_1}=X_{s,c}\,\partial/\partial X_{s,c_1}$` and then reused `$c$` in the same paragraph for `every $c\in O^{N\times N_2}$ with $\mathsf v:=\sum_{l,i}c_{li}\,\mathsf f'_l\,\mathsf g_i\notin wR_e(\lambda_0)$`.
2. **Threshold domain for `L17`:** `L20` stated `There are constants $C_K>0$ and $C_\Lambda>0$ with the following property. Let $C\ge C_\Lambda$ and let a source datum be given in the situation of \cref{res:P7.S7.R33.L17} (for this $C$ and $C_{\rm La}$)` (and `L22` subsequently invokes `L17` for $C\ge\max(C_\Lambda,C_F)$). Because `L17` (and `L12(e)`) requires $C\ge1$ (so that $a_\ast\ge1$ and $\log a_\ast$ is defined without Lean's $\log0=0$), $C_\Lambda$ must satisfy $C_\Lambda\ge1$, which `restCloudB_of_op` establishes ($C_\Lambda = \max(C_{\mathrm{op}},2)\ge2\ge1$).

Changed `$C_\Lambda>0$` to `$C_\Lambda\ge1$` and renamed the column index `$c$` to `$c_0$` in `$0\le c_0,c_1<\mathsf k$` and `$\mathsf E^{(s)}_{c_0,c_1}=X_{s,c_0}\,\partial/\partial X_{s,c_1}$`. Proof of `L20` is in `rem:P7.S7.R33.ledger`; `L21`, `L22` and `L7` remain valid verbatim.

### 7. `res:P7.S7.R33.L21` — DEVIATION (threshold `$C_F\ge1$` needed for `L17`)

Lean (`Formalism/SharpRestriction/GrowthBounds/DualFockLinear/ScaleZeroIff.lean:177-183`, `FockSumRight.lean:47-58`):
```lean
theorem restReal (D : Formalism.BasicNotions.D7) (CLa Ck Crk Cdeg : ℝ) : RestReal D CLa Ck Crk Cdeg :=
  fun _ => ⟨1, one_pos, fun C _ => realStep C CLa⟩

-- inside restFlat_of:
refine ⟨Ct0, CDf, max (max C₂ C₃) (max C₄ CDf), ...⟩  -- with C₃ = 1 from restReal
```
As in `L20`, `L21` stated `$C_F>0$` and then quantified `Let $C\ge C_F$ and let a source datum be given in the situation of \cref{res:P7.S7.R33.L17} (for this $C$ and $C_{\rm La}$)` (reused in `L22` via $C\ge\max(C_\Lambda,C_F)$), whereas `L17` requires $C\ge1$. In Lean, `restFlat_of_Xi` (`restFlat_of`) produces $C_F\ge C_3=1$. Changed `$C_F>0$` to `$C_F\ge1$`. Proof of `L21` is in `rem:P7.S7.R33.ledger`; `L22` and `L7` remain valid verbatim.
