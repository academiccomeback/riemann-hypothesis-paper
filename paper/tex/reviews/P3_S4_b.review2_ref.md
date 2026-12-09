# Review 2 Referee (Blind Unfolding, Rule 6): `P3_S4_b.tex`

Independent blind-unfolding referee audit of the two numbered results touched in Stage B (`review2`): `res:P3.S4.R08a` and `res:P3.S4.R11`.
Blind Lean unfolding notes written prior to reading `P3_S4_b.tex`, `P3_S4_b.review2.md`, or `P3_S4_b.evidence.md`: `paper/tex/build/scratch_ref_rev2_P3_S4_b/blind_lean_notes.md`.

Integrity check: 0 deleted non-Ledger labels, 0 lost `\Origin`/`\Lean` lines.

## STATEMENT AUDIT

Summary of verdicts (describing the `review2` text **before** this referee's repair):
- `res:P3.S4.R08a`: **DEVIATION** (minor omission in `(A9)(f)`; repaired in place; 0 blockers, 0 majors)
- `res:P3.S4.R11`: **EXACT**

### 1. `res:P3.S4.R08a` (definition, line 4) — Verdict before repair: `DEVIATION` (minor; repaired in place)

- **Stage B (`review2`) change checked:** Replacement of raw non-ASCII Unicode `₂` (`U+2082`) in `Formalism.BasicNotions.LocalToGlobal₂` on line 38 with `Formalism.BasicNotions.LocalToGlobal$_2$`. Verified clean (0 non-ASCII characters in `P3_S4_b.tex`, 0 `Missing character` lines in `main.log`).
- **Full blind-unfolded audit of `Formalism.BasicNotions.Extra` (all 30 fields) and ancillary structures (`Ties`, `GatTies`, `G.LatInst`, `G.LatTied`, `DivX`, `LatCmp`, `LatDefs`, `ErrX`, `ErrC`, `ErrDefs`, `LevelData`/`ColLevel`, `ThetaX`/`TieIo`, `TwForms`, `LocalToGlobal₂`, `NChoice`, `NChTie`, `ThData`, `RowSide`/`RowSide.sharp`/`RowSide.RRDef`/`BaseLevelRowSide`, `AmbForm`, `GaugeFam`/`IsGauge`):**
  - Verbatim `rhq.py` output for first root `Formalism.BasicNotions.Extra`:
    ```text
    [structure] Formalism.BasicNotions.Extra  (Formalism/LocalRingCardinality/DataExtra.lean:40-95, dom=1)
        40| structure Extra (D : D7) (L : SizeData₂ D) (hT : GatTies D) (Gi : G.Inst D L) (Gl : G.LatInst D)
        41|     (K : G.Consts) (X : DivX D) (cX : ExtraC) where
        43|   lev : LevelData D
        45|   th : ThetaX D
        47|   th_io : th.TieIo
        49|   cmp : LatCmp D
        51|   lat : LatDefs D L Gi Gl K cmp
        53|   tw : TwForms D
        55|   ker : ∀ u w (h : GIdx D.host (D.mem u).A.T (D.what₂.places.resChar w)),
        56|     haveI : Fact (D.what₂.places.resChar w).Prime := ⟨D.what₂.places.resChar_prime w⟩
        57|     LocalToGlobal₂ D hT cmp tw u w h (Gl.Ch u w h)
        59|   ep_def : G.EpDef Gi cX.Ce
        60|   ep_tie : EpTie Gi
        61|   kapI_def : G.KapIDef Gi K
        62|   fills_all : FillsAll hT Gl
        63|   nu_unserved : NuUnserved Gi K
        65|   idx : IdxDefs D X
        66|   kap_def : DV.KapDef D
        67|   lam_def : DV.LamDef D
        69|   kapR_def : DV.KapRBase X
        71|   errX : ErrX D
        72|   err : ErrDefs D L errX lev K cX.err
        74|   nch : NChoice D
        76|   nch_tie : NChTie D nch
        78|   xd : ThData D
        80|   p0 : BaseLevelRowSide D
        82|   rationalRoots_def : p0.s.RRDef
        84|   amb : AmbForm D (RowSide.sharp D)
        85|   amb0 : AmbForm D p0.s
        87|   fdef : L.FDef
        89|   duStar_def : ∀ u, ((D.mem u).A.duStar : ℝ) = StandardLattice.duStarU D u
        91|   Dstar_def : D.what₂.Dstar = StandardLattice.DstarD D
        93|   gauge : letI := D.host.cmStar; GlobalTheoryTheory.GenusMassVolumes.GaugeFam D.host.F D.host.E D.sp.cm.sig
        94|   gauge_def : letI := D.host.cmStar; gauge.IsGauge
    ```
  - All clauses `(A1)`–`(A8)` and `(A9)(a)`–`(e)`, `(g)`–`(i)` match Lean field-for-field, including totality conventions (`sInf ∅ = 0`, `log_p a = 0` for `p ≤ 1`, `Nat.ceil`, `y/0 = 0`, `0⁻¹ = 0`, `kapOf` fallback `1`, `Sc_pos : 0 < Sc` justifying `⌊cG L⌋₊ = ⌊c_G⌋`, 0-based-to-1-based index shifts in `aPlusQ`/`aMinusQ`, `HNeZero` = even order of Frobenius on `A`, `Odd (B.rank - A.rank)` requiring `rk V_2 > rk V_1`, and sesquilinearity matching Mathlib's `inner ℂ`).
  - **Finding (minor deviation in `(A9)(f)`, line 35):** The definition of a *row side* omitted the `FiniteDimensional ℂ` requirement on `Amb μ` and `Mult μ j` (printing only `Hilbert spaces \mathrm{Amb}'_\mu and \mathrm{Mult}'_{\mu,j}`, although `finite-dimensional` was stated for `\mathsf E'`). In Lean, `RowSide` explicitly carries both finite-dimensionality instances (needed for `LinearMap.adjoint`, `starProjection`, and equivalence of `IsSymmetric` with self-adjointness):
    ```text
    [structure] Formalism.BasicNotions.RowSide  (Formalism/LocalRingCardinality/PrincipalHermitianLattice.lean:10-47, dom=1)
        10| structure RowSide (D : D7) (EE : Type) [NormedAddCommGroup EE] [InnerProductSpace ℂ EE]
        11|     [FiniteDimensional ℂ EE] where
        13|   Amb : D.what₂.Tup → Type
        14|   [instAmb : ∀ μ, NormedAddCommGroup (Amb μ)]
        15|   [instAmbi : ∀ μ, InnerProductSpace ℂ (Amb μ)]
        16|   [instAmbf : ∀ μ, FiniteDimensional ℂ (Amb μ)]
        18|   Mult : D.what₂.Tup → ℕ → Type
        19|   [instMult : ∀ μ j, NormedAddCommGroup (Mult μ j)]
        20|   [instMulti : ∀ μ j, InnerProductSpace ℂ (Mult μ j)]
        21|   [instMultf : ∀ μ j, FiniteDimensional ℂ (Mult μ j)]
    ```
  - **Repair applied in place (`P3_S4_b.tex`, line 35):** Changed `for every label $\mu$ Hilbert spaces $\mathrm{Amb}'_\mu$ and $\mathrm{Mult}'_{\mu,j}$ ($j\in\N$)` to `for every label $\mu$ finite-dimensional Hilbert spaces $\mathrm{Amb}'_\mu$ and $\mathrm{Mult}'_{\mu,j}$ ($j\in\N$)`.

### 2. `res:P3.S4.R11` (lemma, line 101) — Verdict before repair: `EXACT`

- **Stage B (`review2`) change checked:** Replacement of `\setcounter{enumi}{-1}\item` with `\item[(0)]` inside `\begin{enumerate}[label=(\roman*),leftmargin=*]` so item `(0)` renders as `(0)` (rather than `()`) while items `(i)`–`(iv)` remain unaffected.
- **Full blind-unfolded audit of all 5 Lean roots:**
  - Verbatim `rhq.py` output (`Formalism/SharpRestriction/ParamsHeightRankConstant.lean:147-179` and `Formalism/SharpRestriction/SmoothDesignExistence/DGamSmooth.lean:27-37`):
    ```text
    [theorem] Formalism.MainNotions.FamP.large_sup  (Formalism/SharpRestriction/ParamsHeightRankConstant.lean:147-156, outside-cone)
       147| theorem FamP.large_sup {eps : ℝ} (Fm : FamP eps) (K K' : TransportedAlt) (CH : ℝ) :
       148|     Fm.Large (K.sup K') CH ↔ Fm.Large K CH ∧ Fm.Large K' CH := by
    [theorem] Formalism.MainNotions.Closed.and  (Formalism/SharpRestriction/ParamsHeightRankConstant.lean:163-172, dom=1)
       163| theorem Closed.and {𝒞 : FamClass} {P Q : ∀ {eps : ℝ}, FamP eps → ℝ → Prop} (hP : Closed 𝒞 P) (hQ : Closed 𝒞 Q) :
       164|     Closed 𝒞 (fun Fm CH => P Fm CH ∧ Q Fm CH) := by
    [theorem] Formalism.MainNotions.Closed.imp  (Formalism/SharpRestriction/ParamsHeightRankConstant.lean:173-179, dom=1)
       173| theorem Closed.imp {𝒞 : FamClass} {P Q : ∀ {eps : ℝ}, FamP eps → ℝ → Prop} (hP : Closed 𝒞 P)
       174|     (h : ∀ {eps : ℝ} (Fm : FamP eps) (CH : ℝ), 0 < eps → P Fm CH → Q Fm CH) : Closed 𝒞 Q := by
    [theorem] Formalism.MainNotions.Pk.Closed.of_class  (Formalism/SharpRestriction/SmoothDesignExistence/DGamSmooth.lean:34-37, dom=1)
        34| theorem Closed.of_class {𝒞 : FamClass} {P : ∀ {eps : ℝ}, FamP eps → ℝ → Prop}
        35|     (hs : ∀ {eps : ℝ} (Fm : FamP eps) (CH : ℝ), 𝒞 Fm → P Fm CH) : Closed 𝒞 P :=
    [theorem] Formalism.MainNotions.Pk.Closed.sub  (Formalism/SharpRestriction/SmoothDesignExistence/DGamSmooth.lean:27-33, dom=1)
        27| theorem Closed.sub {𝒞 𝒞' : FamClass} {P : ∀ {eps : ℝ}, FamP eps → ℝ → Prop} (h : Closed 𝒞 P)
        28|     (hs : ∀ {eps : ℝ} (Fm : FamP eps), 𝒞' Fm → 𝒞 Fm) : Closed 𝒞' P := by
    ```
  - Every quantifier, parameter-sign restriction (`0 < eps` present in `(ii)` and absent in `(0)`, `(iii)`, `(iv)`), and predicate signature matches Lean verbatim.

## PROOF REVIEW

- `res:P3.S4.R08a`: Definition (no proof block). All cross-references verified in `label_index.tsv`.
- `res:P3.S4.R11`: Complete proof of `(0)` and `(i)`–`(iv)` verified line-by-line against `FamP.Large.mono`, `FamP.large_sup`, `Closed.and`, `Closed.imp`, `Pk.Closed.of_class`, and `Pk.Closed.sub`. Each step matches Lean directly:
  - `(0)` proves monotonicity of largeness under componentwise/pointwise `K ≤ K'`, derives `(→)` from `K, K' ≤ sup(K, K')`, and `(←)` via `max` on `cPre`, `cMid`, `cLast` (noting `K_t` does not enter `FamP.Large`).
  - `(i)` takes `ε''_1 = min(ε_1, ε'_1) > 0` and `sup(K, K')`, invoking `(0)`.
  - `(ii)` reuses `ε_1` and `K`, applying the implication hypothesis using `ε > 0`.
  - `(iii)` takes `ε_1 = 1` and the identically zero threshold `(0, 0, 0, 0)`.
  - `(iv)` reuses `ε_1` and `K` via `𝒞' ⊆ 𝒞`.

## CHANGED OR ADDED RESULTS

- `res:P3.S4.R08a`: repaired in place (line 35, `(A9)(f)` — added missing `finite-dimensional` qualifier on `\mathrm{Amb}'_\mu` and `\mathrm{Mult}'_{\mu,j}` to match `Formalism.BasicNotions.RowSide.instAmbf` and `instMultf`).
- `res:P3.S4.R11`: unchanged (verified `EXACT`).

## BUILD VERIFICATION

Command: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P3_S4_b.tex" --name P3_S4_b_rev2ref`
- Status: **OK**, 28 pages
- Undefined control sequences: **0**
- Multiply defined labels: **0**
- `Missing character` lines in `main.log`: **0**
- Overfull boxes > 10pt: **0** (max 6pt)
- Non-ASCII characters in `P3_S4_b.tex`: **0**
