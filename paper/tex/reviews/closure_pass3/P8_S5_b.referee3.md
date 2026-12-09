# Pass 3 Independent Blind-Unfolding Referee Report for `P8_S5_b`

- Blind unfolding notes: `E:/Riemann Hypothesis/paper/tex/build/scratch_ref3_P8_S5_b/blind_lean_notes.md` (written strictly before reading printed statements in `P8_S5_b.tex`, `P8_S5_b.closure.md`, or `P8_S5_b.evidence.md`).
- Diff integrity check: 0 deleted non-Ledger labels, 0 lost `\Origin`/`\Lean` lines, 1 remaining Ledger remark (`rem:P8.S5.R24.ledger`).
- Audited 18 numbered results with Lean roots (`EXACT`: 10, `DEVIATION`: 3, `WRONG`: 5, `NOT CHECKED`: 0) plus 3 remarks (`rem:P8.S5.R24.leaves`, `rem:P8.S5.R24.gauge`, `rem:P8.S5.R24.ledger`).
- Post-repair compilation (`build_section.py P8_S5_b.tex --name P8_S5_b_g`): OK, 52 pages, 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character` lines, 0 undefined local `P8.S5.R24` references, 0 non-ASCII characters, CRLF preserved.

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
| --- | --- | --- | --- | --- |
| `res:P8.S5.R24.L9` | `Formalism.L2.SG.Pf.NcReal.JX.kapLaw_holds` | WRONG | Used undefined coordinates $x_{ba}(s)$, $\varphi_{bj}(s)$, $y_b(s)$, $m_{ba}(s)$ forward-referenced to `res:P8.S5.R24.L1` (which appears later and only describes them informally inside its proof). | Defined $x_{ba}(s)_v$, $\varphi_{bj}(s)_v$, $y_b(s)_v$, $a_{ba}(s)_v$, $m(s)_v=x(s)_v^{-1}a(s)_v$, $\kappa_w$, and $\mathrm{box}_w$ explicitly in the setting block before `L9`; updated `L9` to reference them and `L_b` from `res:P6.S6.R43a` (C3). |
| `res:P8.S5.R24.L10` | `Formalism.L2.SG.Pf.NcReal.JX.CovB.blockCovol_holds` | WRONG | Part (iii) used undefined flat map $\kappa_w$ and forward-referenced equation `eq:P8.S5.R24.coord`, which only appeared later inside the proof of `res:P8.S5.R24.L1`. | Stated the coordinate covolume identity explicitly inside `L10` (iii) (moving `\label{eq:P8.S5.R24.coord}` there, and citing `L10` (iii) from `L1` Step 1) using $\kappa_w$ defined in the setting block. |
| `res:P8.S5.R24.L1` | `Formalism.L2.SG.Closed.CovolRef_outright` | EXACT | Statement matches `CovolRef_outright` / `CovolRef` (stronger second clause matches `covol_refN` / `covolRef_of_steps`). | No statement change; deduplicated Step 1 of its proof to cite `L10` (iii). |
| `res:P8.S5.R24.L11` | `Formalism.L2.SG.Pf.jacGauge_of_rhsW` | EXACT | Matches `jacGauge_of_rhsW`, `JacGauge`, `jacConst`, `bigCell`, `bcWeight`, and totality default $0^{-1}=0$. | None. |
| `res:P8.S5.R24.L2` | `Formalism.L2.SG.Pf.NcReal.JX.placeStep` | WRONG | Symbol clash: $\varphi$ denoted both the frame tuple $\varphi=(e_0,\dots,e_{\rho-1},z)$ and the measurable test function $\varphi\ge 0$ in the same sentence. | Renamed the frame tuples in `L2` to $\mathbf u=(e_0,\dots,e_{\rho-1},z)$, $\mathbf u'=(e_0,\dots,e_{\rho-1},z')$, keeping $\varphi\ge 0$ for the test function. |
| `res:P8.S5.R24.L12` | `PI.AprimeInfW.goodChartEx_of_witt` | DEVIATION | First Lean root is the conditional assembly without `(G1)`, whereas `L12` states the three discharged components `(i) StdDataEx`, `(ii) GrpStd` (using `(G1)`), `(iii) TupStd`; part (iii) also omitted the domain inclusion $U\subseteq\R^\iota\times e_H(\Omega)$ needed for $a(e_H^{-1}T)$ to be defined on $U$. | Added the domain inclusion $U\subseteq\R^\iota\times e_H(\Omega)$ and noted that (i)--(iii) supply the good polar chart data for `L3`. |
| `res:P8.S5.R24.L3` | `Formalism.L2.SG.Closed.AprimeInf_holds` | EXACT | Matches `AprimeInf_holds` / `AprimeInf` / `AinfClause`. | None. |
| `res:P8.S5.R24.L13` | `PI.OmLocU.Done.omLocU_closed` | EXACT | Matches `omLocU_closed` / `OmLocU`. | Minor polish: wrote $0\le a\le\mathsf n$ for `a : ℕ`. |
| `res:P8.S5.R24.L14` | `Formalism.L2.SG.Pf.NcVal.OmVSt.OmVZ.omVBadT_holdsX` | EXACT | Matches `omVBadT_holdsX` / `OmVBadT` / `scl` / `yTup` / `alp`. | None. |
| `res:P8.S5.R24.L6` | `Formalism.L2.SG.Pf.NcVal.OmVSt.OmVZ.omV_holdsX` | EXACT | Matches `omV_holdsX` / `OmV` / `aP`. | None. |
| `res:P8.S5.R24.L15` | `Formalism.L2.SG.RealObj.InfCut.ProductExactness.haar_disintegration_real_holds` | EXACT | Composite of `StepReal_holds` (i) and `haar_disintegration_real_holds` (ii), both unconditional. | None (parenthetical reference to `(UG)` is now backward, as `(UG)` is defined in the setting block). |
| `res:P8.S5.R24.L16` | `Formalism.L2.SG.RealObj.EnergyConvJ.BM.stepIntG_jsz` | WRONG | Forward-referenced undefined hypothesis `(UG)` (stated only later in `L7`) and used undefined vector $w$ (in `res:P6.S6.R43a` only local vectors $w_v$ are named). | Defined `(UG)` in the setting block above and explicitly stated $\sigma=\bigotimes_v\sigma_v$, $w=\bigotimes_v w_v$, $W_u$, $\nu_u$, and the rank-one convention $(v\otimes(v')^*)(\xi)=\langle\xi,v'\rangle v$ in `L16`. |
| `res:P8.S5.R24.L17` | `Formalism.L2.S.Pv.EnergyAbs.energyAbs_holds` | WRONG | Inner-product convention clash with `res:P6.S6.R43a` and `res:P6.S6.R43d` (linear in 1st slot, conjugate-linear in 2nd): `L17` copied Mathlib's conjugate-linear-in-1st-slot reproduction kernel $d\overline{\langle w,\sigma(y)w\rangle}$ and Schur identity, giving the complex conjugate of `res:P6.S6.R43a` (C2)/(C11) and breaking the application in `L7`; also omitted $\mu$-integrability in Schur orthogonality (`IsSchur`). | Explicitly stated the paper's linear-in-1st-slot inner-product convention, rewrote Schur orthogonality with explicit $\mu$-integrability ($\int\langle\sigma(x)a,b\rangle\overline{\langle\sigma(x)a',b'\rangle}\,d\mu=\langle a,a'\rangle\overline{\langle b,b'\rangle}/d$), fixed the reproduction kernel to $d\overline{\langle\sigma(y)w,w\rangle}$, and defined $(v\otimes(v')^*)(\xi)=\langle\xi,v'\rangle v$. |
| `res:P8.S5.R24.L7` | `Formalism.L2.SG.RealObj.EnergyConvJ.BM.realObj_inInfinityX_jsz` | DEVIATION | Imprecise statement of `(UG)` vs `UniqGap`: wrote "has gaps at least $h\ge 120\mathsf n^3$" instead of inter-signature gaps $\abs{\lambda_a-\lambda_b}\ge h$ whenever $\epsilon_a\ne\epsilon_b$ (`GapAtLeast`), and "a point $z$ of the chamber" instead of a vector $z$ supported in the middle $(k+1)$-block (`inWb k r z`); also omitted explicit mention of lower Lebesgue integral in (c) (`intOOe`). | Replaced `(UG)` description with the exact inter-signature gap condition and middle-block condition (matching the setting block and `res:P6.S6.R43d` (i)), and noted that (c) is a lower Lebesgue integral over $c$. |
| `res:P8.S5.R24.L18` | `Formalism.L2.SG.Pf.NcVal.volOrdV_holds` | EXACT | Composite of `volOrdV_holds` (i) and `volTypV_holds` (ii). | None (statement unchanged). |
| `res:P8.S5.R24.L19` | `Formalism.L2.SG.Pf.Cnt.gluing_mass_holds` | DEVIATION | General-field lemma for arbitrary unramified CM extension $E/F$ used undefined $f=[F:\Q]$ and forward-referenced $\eta(\mathfrak p)$ and $c_{\mathrm{Mass}}(E,F,k)$ (defined only later in `R24`); also omitted "complete irredundant" (`∃!`) on the orbit representative sets $s$ in (i) and (iii). | Defined $f=[F:\Q]$, $\eta(\mathfrak p)$, and recalled $c_{\mathrm{Mass}}(E,F,k)$ of `res:P5.S3.R08` in `L19`, and specified "complete irredundant finite system" in (i) and (iii). |
| `res:P8.S5.R24.L20` | `PI.UnitaryGroupMassFormula.CntFormula.RowsMassW.row_lattice_mass` | EXACT | Matches `row_lattice_mass` / `RowsMass`. | Minor polish: defined row lattices and $\mathrm{mass}_{\mathrm{rows}}(F_0,\mathcal W)$ inline (with "complete irredundant") instead of forward-referencing `R24` (i). |
| `res:P8.S5.R24` | `Formalism.L2.SG.Pf.NcAllC.ncTieC_of_closed` | EXACT | Stronger form discharging `CovolRef` via `L1` and `HermRepUnram` via `res:P5.S3.R03`. | Minor polish: updated "(UG)" pointer to the setting block and wrote plural "quotient volumes $v_H,v_{H'},v_N,v_{N'}$". |

### Verbatim `rhq.py` Evidence for Every DEVIATION and WRONG Statement

#### `res:P8.S5.R24.L9` (WRONG)
```lean
-- rhq sig Formalism.L2.SG.Pf.NcReal.JX.kapLaw_holds
[theorem] Formalism.L2.SG.Pf.NcReal.JX.kapLaw_holds  (Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/RankPointCounts/DualFamilyCounting/NcRealXKL.lean:693-729, dom=29)
   693| theorem kapLaw_holds : KapLaw
        (declaration spans 36 lines)
```

```lean
-- rhq src Formalism.L2.SG.Pf.NcReal.JX.blk
[def] Formalism.L2.SG.Pf.NcReal.JX.blk  (Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/RankPointCounts/DualFamilyCounting/NcRealXCC.lean:76-83, dom=1)
    76| def blk (u : D.what₂.Word) (s : X.B.I.Ginf) :
    77|     ∀ p : CBlk D.R.rS, CSpc (InfinitePlace X.B.I.F) D.R.k p
    78|   | Sum.inl (Sum.inl p) => fun v => LsNc5.xMat X v s p.1.1 p.1.2
    79|   | Sum.inl (Sum.inr b) => fun v j =>
    80|       if h : j.val < D.R.k then LsNc5.phiMat X u v s b ⟨j.val, h⟩ else LsNc5.yVec X u v s b
    81|   | Sum.inr (Sum.inl p) => fun v => (LsNc5.mMat X v s p.1.1 p.1.2 - star (LsNc5.mMat X v s p.1.2 p.1.1)) / 2
    82|   | Sum.inr (Sum.inr a) => fun v => (LsNc5.mMat X v s a a).im
```

```lean
-- rhq src Formalism.L2.SG.Pf.LsNc5.xMat
[def] Formalism.L2.SG.Pf.LsNc5.xMat  (Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/RankPointCounts/DualFamilyCounting/CovolumeExponent.lean:20-22, dom=1)
    20| def xMat (v : InfinitePlace X.B.I.F) (s : X.B.I.Ginf) : Matrix (Fin D.R.rS) (Fin D.R.rS) ℂ :=
    21|   fun b a => hJ (X.B.I.ε v) (fV X v b) (uMat (s v) *ᵥ eV X v a)
```

```lean
-- rhq src Formalism.L2.SG.Pf.LsNc5.yVec
[def] Formalism.L2.SG.Pf.LsNc5.yVec  (Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/RankPointCounts/DualFamilyCounting/CovolumeExponent.lean:23-25, dom=1)
    23| def yVec (v : InfinitePlace X.B.I.F) (s : X.B.I.Ginf) : Fin D.R.rS → ℂ :=
    24|   fun b => hJ (X.B.I.ε v) (fV X v b) (uMat (s v) *ᵥ zV X u v)
```

```lean
-- rhq src Formalism.L2.SG.Pf.LsNc5.phiMat
[def] Formalism.L2.SG.Pf.LsNc5.phiMat  (Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/RankPointCounts/DualFamilyCounting/CovolumeExponent.lean:26-28, dom=1)
    26| def phiMat (v : InfinitePlace X.B.I.F) (s : X.B.I.Ginf) : Matrix (Fin D.R.rS) (Fin D.R.k) ℂ :=
    27|   fun b j => hJ (X.B.I.ε v) (fV X v b) (uMat (s v) *ᵥ X.wfr u v j)
```

```lean
-- rhq src Formalism.L2.SG.Pf.LsNc5.mMat
[def] Formalism.L2.SG.Pf.LsNc5.mMat  (Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/RankPointCounts/DualFamilyCounting/CovolumeExponent.lean:32-34, dom=1)
    32| def mMat (v : InfinitePlace X.B.I.F) (s : X.B.I.Ginf) : Matrix (Fin D.R.rS) (Fin D.R.rS) ℂ :=
    33|   (xMat X v s)⁻¹ * aMat X v s
```

#### `res:P8.S5.R24.L10` (WRONG)
```lean
-- rhq sig Formalism.L2.SG.Pf.NcReal.JX.CovB.blockCovol_holds
[theorem] Formalism.L2.SG.Pf.NcReal.JX.CovB.blockCovol_holds  (Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/RankPointCounts/DualFamilyCounting/CovolBRc.lean:13-14, dom=211)
    13| theorem blockCovol_holds : BlockCovol
        (declaration spans 1 lines)
```

```lean
-- rhq src Formalism.L2.SG.Pf.LsNc5.CoordCovol
[def] Formalism.L2.SG.Pf.LsNc5.CoordCovol  (Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/RankPointCounts/DualFamilyCounting/CovolNOfSteps.lean:43-48, dom=1)
    43| def CoordCovol : Prop :=
    44|   ∀ (D : D7) (X : HidaSetting D) (u : D.what₂.Word) (FdN : Set X.B.I.Ginf),
    45|     IsSFund X.B.I (Formalism.L2.SG.PoincareInHH.PoincareSetting.NOinf X u) FdN →
    46|     MeasurableSet (kap X u '' (FdN ∩ X.NinfU u)) ∧
    47|       volume (kap X u '' (FdN ∩ X.NinfU u)) = ENNReal.ofReal (covolN X u / twoU X)
```

```lean
-- rhq src Formalism.L2.SG.Pf.LsNc5.kapV
[def] Formalism.L2.SG.Pf.LsNc5.kapV  (Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/RankPointCounts/DualFamilyCounting/CovolNOfSteps.lean:22-30, dom=1)
    22| def kapV (v : InfinitePlace X.B.I.F) (s : X.B.I.Ginf) : CIdx D.R.rS D.R.k → ℝ := fun i =>
    23|   match i with
    24|   | Sum.inl (Sum.inl (p, t)) => reim (xMat X v s p.1.1 p.1.2) t
    25|   | Sum.inl (Sum.inr (b, t)) => reim (yVec X u v s b) t
    26|   | Sum.inr (Sum.inl (b, j, t)) => reim (phiMat X u v s b j) t
    27|   | Sum.inr (Sum.inr (Sum.inl (p, t))) =>
    28|       reim ((mMat X v s p.1.1 p.1.2 - star (mMat X v s p.1.2 p.1.1)) / 2) t
    29|   | Sum.inr (Sum.inr (Sum.inr a)) => (mMat X v s a a).im
```

#### `res:P8.S5.R24.L2` (WRONG)
```lean
-- rhq sig Formalism.L2.SG.Pf.NcReal.JX.placeStep
[theorem] Formalism.L2.SG.Pf.NcReal.JX.placeStep  (Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/RankPointCounts/DualFamilyCounting/NcRealXPlace.lean:38-108, dom=83)
    38| theorem placeStep (hJG : JacGauge) {n r k : ℕ} (hn : n = 2 * r + k + 1) (ε : Fin n → Bool)
    39|     (e f : Fin r → Fin n → ℂ) (wf : Fin k → Fin n → ℂ) (z z' : Fin n → ℂ) {T T' : ℝ} (hk : 1 ≤ k) (hT : 0 < T)
    40|     (hT' : 0 < T') (hee : ∀ a b, hJ ε (e a) (e b) = 0) (hff : ∀ a b, hJ ε (f a) (f b) = 0)
    41|     (hef : ∀ a b, hJ ε (e a) (f b) = if a = b then 1 else 0)
    42|     (hww : ∀ a b, hJ ε (wf a) (wf b) = if a = b then 1 else 0)
    43|     (hew : ∀ c a, hJ ε (e c) (wf a) = 0) (hfw : ∀ c a, hJ ε (f c) (wf a) = 0)
    44|     (hez : ∀ a, hJ ε (e a) z = 0) (hfz : ∀ a, hJ ε (f a) z = 0) (hzz : hJ ε z z = -(T : ℂ))
    45|     (hzw : ∀ a, hJ ε z (wf a) = 0)
    46|     (hez' : ∀ a, hJ ε (e a) z' = 0) (hfz' : ∀ a, hJ ε (f a) z' = 0) (hzz' : hJ ε z' z' = -(T' : ℂ))
    47|     (hG : Formalism.MainNotions.S.Gauge.GaugeDens ε) (μH μH' : Measure (Formalism.REAL.UJ ε))
    48|     (hH : IsHaarLoc (Formalism.L2.SG.Pf.NcReal.HLoc ε e f z) μH) (hH' : IsHaarLoc (Formalism.L2.SG.Pf.NcReal.HLoc ε e f z') μH')
    49|     (a a' : ℝ) (ha : 0 < a) (ha' : 0 < a') (hma : μH Set.univ = ENNReal.ofReal a)
    50|     (hma' : μH' Set.univ = ENNReal.ofReal a') (κ κ' : ℝ) (hκ : 0 < κ) (hκ' : 0 < κ')
    51|     (h : (Fin (r + 1) → ℂ) → Formalism.REAL.UJ ε) (hh : IsSecLoc ε 1 e z z' T T' h) :
    52|     DisintLoc ε k T T' (muSL μH (ENNReal.ofReal κ • refNg hn ε e f wf (z0v T z)))
    53|       (muSL μH' (ENNReal.ofReal κ' • refNg hn ε e f wf (z0v T z))) h
    54|       (Formalism.MainNotions.S.Gauge.gaugeU ε * Formalism.MainNotions.S.UnitaryVolumeMass.volU k ^ 2 /
    55|         ((T * T') ^ k * Formalism.MainNotions.S.UnitaryVolumeMass.volU (k - 1) * a * a' * (κ * κ')))
        (declaration spans 70 lines)
```

```lean
-- rhq src Formalism.L2.SG.RealObj.InfCut.JacobianCoordinates.DisintLoc
[def] Formalism.L2.SG.RealObj.InfCut.JacobianCoordinates.DisintLoc  (Formalism/LocalToGlobal/SiegelLatticeTheory/ClosedLocalOrbits/GaugeLatticeShifts/JacobianCoordinates.lean:52-58, dom=1)
    52| def DisintLoc (ε : Fin n → Bool) (k : ℕ) (T T' : ℝ) (μS μS' : Measure (Formalism.REAL.UJ ε))
    53|     (h : (Fin (r + 1) → ℂ) → Formalism.REAL.UJ ε) (C : ℝ) : Prop :=
    54|   ∀ φ : Formalism.REAL.UJ ε → ℝ≥0∞, Measurable φ →
    55|     ∫⁻ x, φ x ∂(Formalism.REAL.muG ε) =
    56|       ∫⁻ c in GoodLoc (r := r) T T', ENNReal.ofReal (C * wtLoc k T T' c) *
    57|         ∫⁻ s, ∫⁻ s', φ (s * h c * s'⁻¹) ∂μS' ∂μS ∂(dcLoc (r := r))
```

#### `res:P8.S5.R24.L12` (DEVIATION)
```lean
-- rhq sig PI.AprimeInfW.goodChartEx_of_witt
[theorem] PI.AprimeInfW.goodChartEx_of_witt  (Formalism/PeriodIntegrals/UnitaryGroupMassFormula/ArchimedeanOrbitMeasures/GoodChartExOfWitt.lean:90-93, dom=12)
    90| theorem goodChartEx_of_witt (h1 : LinIndW) (h2 : PerpPosV) (h3 : WittLin) (hG : GrpStd) (hT : TupStd) :
    91|     GoodChartEx
        (declaration spans 3 lines)
```

```lean
-- rhq src PI.AprimeInfW.TupStd
[def] PI.AprimeInfW.TupStd  (Formalism/PeriodIntegrals/UnitaryGroupMassFormula/ArchimedeanOrbitMeasures/GoodChartExOfStd.lean:58-64, dom=1)
    58| def TupStd : Prop := ∀ {D : D7} (X : HidaSetting D) (u' : D.what₂.Word) (ψ : AddChar (AF X.B.I.F) ℂ) hT μinf νinf
    59|     fibInf, PushHyp X u' ψ hT μinf νinf fibInf → ∃ Ω a, IsChart X u' hT Ω a ∧
    60|     ∀ (hb : Formalism.L2.SG.AdBridge.AdBridgeIso X.B.I) (c : X.B.I.Ginf)
    61|     (S : NumberField.InfinitePlace X.B.I.F → Finset (Fin X.B.I.n)) {ι : Type} [Fintype ι]
    62|     (L : EuclideanSpace ℝ ι →ₗ[ℝ] (NumberField.InfinitePlace X.B.I.F → Matrix (Fin X.B.I.n) (Fin X.B.I.n) ℂ)),
    63|     StdConj X hb u' c S → LieCompl X S L → TupJac X u' hT μinf νinf a (kap0 X hb c L)
```

```lean
-- rhq src PI.AprimeInfW.TupJac
[def] PI.AprimeInfW.TupJac  (Formalism/PeriodIntegrals/UnitaryGroupMassFormula/ArchimedeanOrbitMeasures/JacGlue.lean:35-51, dom=1)
    35| def TupJac {D : D7} (X : HidaSetting D) (u' : D.what₂.Word)
    36|     (hT : ∀ i j, X.B.I.cm.sig (gramE X.B.I.cm.sig X.B.I.J (tupH (frameOf X u')) j i) =
    37|       gramE X.B.I.cm.sig X.B.I.J (tupH (frameOf X u')) i j)
    38|     (μinf : Measure (TupI X)) (νinf : Measure (HmI X)) (a : HmI X → MfI X) {ι : Type} [Fintype ι]
    39|     (κ : EuclideanSpace ℝ ι → HA (Ainf X.B.I.F) X.B.I.cm.sig X.B.I.J) : Prop :=
    40|   ∃ (η : Type) (_ : Fintype η) (eT : TupI X ≃ₜ (EuclideanSpace ℝ ι × EuclideanSpace ℝ η))
    41|     (eH : HmI X ≃ₜ EuclideanSpace ℝ η) (cμ cν : ℝ)
    42|     (Ψ' : EuclideanSpace ℝ ι × EuclideanSpace ℝ η →
    43|       (EuclideanSpace ℝ ι × EuclideanSpace ℝ η →L[ℝ] EuclideanSpace ℝ ι × EuclideanSpace ℝ η))
    44|     (U : Set (EuclideanSpace ℝ ι × EuclideanSpace ℝ η)),
    45|     0 < cμ ∧ 0 < cν ∧ μinf.map eT = ENNReal.ofReal cμ • volume ∧ νinf.map eH = ENNReal.ofReal cν • volume ∧
    46|     U ∈ 𝓝 ((0 : EuclideanSpace ℝ ι), eH (TI X u' hT)) ∧
    47|     (∀ z ∈ U, HasFDerivWithinAt (PsiM X u' a κ eT eH) (Ψ' z) U z) ∧ Set.InjOn (PsiM X u' a κ eT eH) U ∧
    48|     ContinuousAt (fun z => |(Ψ' z).det|) ((0 : EuclideanSpace ℝ ι), eH (TI X u' hT)) ∧
    49|     (∀ᶠ T in 𝓝 (TI X u' hT), IsUnit (a T) ∧ rmulT X (a T) (Y0 X u') ∈ IndI X) ∧
    50|     cμ * |(Ψ' ((0 : EuclideanSpace ℝ ι), eH (TI X u' hT))).det| / cν = tVal X u'
```

#### `res:P8.S5.R24.L16` (WRONG)
```lean
-- rhq sig Formalism.L2.SG.RealObj.EnergyConvJ.BM.stepIntG_jsz
[theorem] Formalism.L2.SG.RealObj.EnergyConvJ.BM.stepIntG_jsz  (CompanionTheory/AutomorphicTheory/LocalBesselUniqueness/BesselModels/RealObjInInfinityXJsz.lean:11-13, dom=9)
    11| theorem stepIntG_jsz (hJ : CompanionTheory.Lime.BM.UniqGap) : Formalism.L2.SG.RealObj.EnergyInt.StepIntG
        (declaration spans 2 lines)
```

```lean
-- rhq src Formalism.L2.SG.RealObj.EnergyInt.StepIntG
[def] Formalism.L2.SG.RealObj.EnergyInt.StepIntG  (Formalism/LocalToGlobal/SiegelLatticeTheory/ClosedLocalOrbits/GaugeLatticeShifts/EnergyInt.lean:17-21, dom=1)
    17| def StepIntG : Prop :=
    18|   ∀ (D : D7), Formalism.L2.SG.ConcreteSettingExists.GapHyp D → ∀ (X : HidaSetting D) (u u' : D.what₂.Word) (sc : ℝ), 0 < sc →
    19|     ∀ c ∈ Good X u u', ∀ γ, HasDiag X u u' sc c γ →
    20|       TermOp.OOInt (Formalism.L2.SG.ProjRows.muInf X.B.I) Set.univ (X.Wu u) (X.Wu u') γ
```

```lean
-- rhq src Formalism.L2.S.Pv.ConvG.StepConvG
[def] Formalism.L2.S.Pv.ConvG.StepConvG  (Formalism/LocalToGlobal/SiegelLatticeTheory/TraceIntegralEstimates/ConvGG.lean:30-40, dom=1)
    30| def StepConvG : Prop :=
    31|   ∀ (D : D7), Formalism.L2.SG.ConcreteSettingExists.GapHyp D → ∀ (X : Formalism.L2.SG.HidaSetting.HidaSetting D) (u u' : D.what₂.Word) (sc : ℝ),
    32|     0 < sc →
    33|     (∀ c ∈ Good X u u', ∀ γ, HasDiag X u u' sc c γ →
    34|       ∫⁻ z, ∫⁻ z', ∫⁻ s, ∫⁻ s', ‖⟪X.B.σs z (X.B.tens X.B.w),
    35|           X.B.σs (s * γ * s'⁻¹) (X.B.σs z' (X.B.tens X.B.w))⟫_ℂ‖ₑ * ‖X.Wu u z‖ₑ * ‖X.Wu u' z'‖ₑ
    36|         ∂(muS X u') ∂(muS X u) ∂(X.nuQ u') ∂(X.nuQ u) < ⊤) ∧
    37|     ∀ w : D.what₂.Word,
    38|       ∫⁻ z, ∫⁻ z', ∫⁻ s, ‖⟪X.B.σs z (X.B.tens X.B.w), X.B.σs s (X.B.σs z' (X.B.tens X.B.w))⟫_ℂ‖ₑ *
    39|         ‖X.Wu w z‖ₑ * ‖X.Wu w z'‖ₑ ∂(muS X w) ∂(X.nuQ w) ∂(X.nuQ w) < ⊤
```

#### `res:P8.S5.R24.L17` (WRONG)
```lean
-- rhq sig Formalism.L2.S.Pv.EnergyAbs.energyAbs_holds
[theorem] Formalism.L2.S.Pv.EnergyAbs.energyAbs_holds  (Formalism/LocalToGlobal/SiegelLatticeTheory/TraceIntegralEstimates/EnergyAbsMain.lean:19-60, dom=122)
    19| theorem energyAbs_holds : EnergyAbs
        (declaration spans 41 lines)
```

```lean
-- rhq src Formalism.L2.SG.Pf.EnergyAbs.IsSchur
[def] Formalism.L2.SG.Pf.EnergyAbs.IsSchur  (Formalism/LocalToGlobal/SiegelLatticeTheory/ClosedLocalOrbits/GaugeLatticeShifts/EnergyAbs.lean:26-31, dom=1)
    26| def IsSchur {HH : Type} [NormedAddCommGroup HH] [InnerProductSpace ℂ HH] (μ : Measure G)
    27|     (σ : G → (HH →L[ℂ] HH)) (d : ℝ) : Prop :=
    28|   0 < d ∧ ∀ a b a' b' : HH,
    29|     Integrable (fun x => ⟪b, σ x a⟫_ℂ * conj ⟪b', σ x a'⟫_ℂ) μ ∧
    30|       ∫ x, ⟪b, σ x a⟫_ℂ * conj ⟪b', σ x a'⟫_ℂ ∂μ = ⟪a', a⟫_ℂ * ⟪b, b'⟫_ℂ / (d : ℂ)
```

```lean
-- rhq src Formalism.L2.SG.Pf.EnergyAbs.IsWAbs
[def] Formalism.L2.SG.Pf.EnergyAbs.IsWAbs  (Formalism/LocalToGlobal/SiegelLatticeTheory/ClosedLocalOrbits/GaugeLatticeShifts/EnergyAbs.lean:45-53, dom=1)
    45| def IsWAbs [TopologicalSpace G] {HH V : Type} [NormedAddCommGroup HH] [InnerProductSpace ℂ HH]
    46|     [NormedAddCommGroup V] [InnerProductSpace ℂ V] (μ : Measure G) (σ : G → (HH →L[ℂ] HH)) (d : ℝ) (w : HH)
    47|     (S : Set G) (τ : G → (V →L[ℂ] V)) (ν : Measure G) (W : G → V) : Prop :=
    48|   τ 1 = 1 ∧ (∀ s ∈ S, ∀ t ∈ S, τ (s * t) = τ s * τ t) ∧ (∀ s ∈ S, ∀ a b, ⟪τ s a, τ s b⟫_ℂ = ⟪a, b⟫_ℂ) ∧
    49|     (∀ s ∈ S, ∀ x, W (s * x) = τ s (W x)) ∧ Continuous W ∧
    50|     (∀ x, Integrable (fun y => ((d : ℂ) * conj ⟪w, σ y w⟫_ℂ) • W (x * y)) μ ∧
    51|       ∫ y, ((d : ℂ) * conj ⟪w, σ y w⟫_ℂ) • W (x * y) ∂μ = W x) ∧
    52|     ∫⁻ x, ‖W x‖ₑ ∂ν < ⊤ ∧ ∫⁻ x, ‖W x‖ₑ ^ 2 ∂ν = 1
```

```lean
-- rhq src Formalism.L2.SG.Pf.EnergyAbs.rk1A
[def] Formalism.L2.SG.Pf.EnergyAbs.rk1A  (Formalism/LocalToGlobal/SiegelLatticeTheory/ClosedLocalOrbits/GaugeLatticeShifts/EnergyAbs.lean:14-16, dom=1)
    14| def rk1A {V V' : Type} [NormedAddCommGroup V] [InnerProductSpace ℂ V] [NormedAddCommGroup V']
    15|     [InnerProductSpace ℂ V'] (v : V) (w : V') : V' →L[ℂ] V := (innerSL ℂ w).smulRight v
```

#### `res:P8.S5.R24.L7` (DEVIATION)
```lean
-- rhq sig Formalism.L2.SG.RealObj.EnergyConvJ.BM.realObj_inInfinityX_jsz
[theorem] Formalism.L2.SG.RealObj.EnergyConvJ.BM.realObj_inInfinityX_jsz  (CompanionTheory/AutomorphicTheory/LocalBesselUniqueness/BesselModels/RealObjInInfinityXJsz.lean:17-21, dom=684)
    17| theorem realObj_inInfinityX_jsz (hJ : CompanionTheory.Lime.BM.UniqGap) {D : Formalism.BasicNotions.D7}
    18|     (hg : Formalism.L2.SG.ConcreteSettingExists.GapHyp D) (X : Formalism.L2.SG.HidaSetting.HidaSetting D) (u u' : D.what₂.Word) (sc : ℝ)
    19|     (hsc : 0 < sc) : Formalism.L2.SG.RealObj.InInfinityX X u u' sc
        (declaration spans 4 lines)
```

```lean
-- rhq src CompanionTheory.Lime.BM.UniqGap
[def] CompanionTheory.Lime.BM.UniqGap  (CompanionTheory/AutomorphicTheory/LocalBesselUniqueness/BesselModels/AtFormAdmOneOfSteps.lean:15-27, dom=1)
    15| def UniqGap : Prop :=
    16|   ∀ (k r : ℕ) (ε : Fin (2 * r + k + 1) → Bool) (lam : Fin (2 * r + k + 1) → ℝ) (h : ℝ) (H : Type)
    17|     [NormedAddCommGroup H] [InnerProductSpace ℂ H] (σ : Mx k r → (H →L[ℂ] H))
    18|     (z : Fin (2 * r + k + 1) → ℂ) (c : Fin r → ℂ) (u : Fin k → ℝ) (Wp : Type) [NormedAddCommGroup Wp]
    19|     [InnerProductSpace ℂ Wp] (π : Mx k r → (Wp →L[ℂ] Wp)),
    20|     1 ≤ k → Formalism.QuantumDeterminants.GapAtLeast ε lam h → 120 * ((2 * r + k + 1 : ℕ) : ℝ) ^ 3 ≤ h →
    21|     Formalism.QuantumDeterminants.IsHCParam lam → PI.UpqRep.IsDSHpk k r ε lam σ → Formalism.QuantumDeterminants.inWb k r z → 0 < Formalism.QuantumDeterminants.Tz k r z →
    22|     (∀ a, c a ≠ 0) → PI.UpqRep.IsHCTypeW k r z u π →
    23|     ∀ B₁ B₂ : H → Wp,
    24|       PI.BesselMapUniq.IsBesselMapSm (k := k) (r := r) z (PI.BesselMapUniq.psiGen k r z c) σ π B₁ →
    25|       PI.BesselMapUniq.IsBesselMapSm (k := k) (r := r) z (PI.BesselMapUniq.psiGen k r z c) σ π B₂ →
    26|       ∃ a b : ℂ, (a ≠ 0 ∨ b ≠ 0) ∧ ∀ v ∈ PI.UpqRep.smoothVecs (k := k) (r := r) σ, a • B₁ v + b • B₂ v = 0
```

```lean
-- rhq src Formalism.L2.SG.RealObj.intOOe
[def] Formalism.L2.SG.RealObj.intOOe  (Formalism/LocalToGlobal/SiegelLatticeTheory/ClosedLocalOrbits/RealObj.lean:156-158, dom=1)
   156| def intOOe (u u' : D.what₂.Word) (sc : ℝ) : ℝ≥0∞ :=
   157|   ∫⁻ c, ENNReal.ofReal (hilbertSchmidtSqGram X u u' sc c) ∂(nuM X u u' sc)
```

#### `res:P8.S5.R24.L19` (DEVIATION)
```lean
-- rhq sig Formalism.L2.SG.Pf.Cnt.gluing_mass_holds
[theorem] Formalism.L2.SG.Pf.Cnt.gluing_mass_holds  (Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/RankPointCounts/DualFamilyCounting/GluingMassHolds.lean:7-9, dom=293)
     7| theorem gluing_mass_holds : GlueMass
        (declaration spans 2 lines)
```

```lean
-- rhq src Formalism.L2.SG.Pf.Cnt.GlueMass
[def] Formalism.L2.SG.Pf.Cnt.GlueMass  (Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/RankPointCounts/DualFamilyCounting/JordanExists.lean:81-94, dom=1)
    81| def GlueMass : Prop :=
    82|   ∀ (K F V : Type) [Field K] [NumberField K] [StarRing K] [Field F] [NumberField F] [Algebra F K]
    83|     [AddCommGroup V] [Module K V] [FiniteDimensional K V] [Module (𝓞 K) V] [IsScalarTower (𝓞 K) K V],
    84|     Formalism.HermitianLatticesTheory.IsCMUnram K → IsFixF K F → ∀ h : V →ₗ⋆[K] V →ₗ[K] K, h.IsSymm → Nondeg h → ∀ U : Submodule K V, IsCompl U (orthK h U) → PosDefOn h (orthK h U) →
    85|     ∀ M : Submodule (𝓞 K) V, IsLatIn U M → Formalism.HermitianLatticesTheory.IsIntegralLat h M → (GlueSet h U M).Nonempty →
    86|     ∀ c : ℝ, MassConst K F (finrank K (orthK h U)) c →
    87|       ∃ s : Finset (Submodule (𝓞 K) V), (∀ Λ ∈ s, Λ ∈ GlueSet h U M) ∧
    88|         (∀ Λ ∈ GlueSet h U M, ∃! Λ₁, Λ₁ ∈ s ∧ ∃ g ∈ isomFix h U, Formalism.HermitianLatticesTheory.gmap g Λ₁ = Λ) ∧
    89|         (∀ Λ ∈ s, (stabFix h U Λ).Finite) ∧
    90|         ∑ Λ ∈ s, ((Nat.card (stabFix h U Λ) : ℕ) : ℝ)⁻¹ =
    91|           c * nM F h U M ^ finrank K (orthK h U) *
    92|             ∏' 𝔭 : {𝔭 : Ideal (𝓞 F) // 𝔭.IsMaximal}, alphaStd K 𝔭.1 (finrank K (orthK h U)) /
    93|               alphaStd K 𝔭.1 (finrank K (orthK h U) - cJ h U M 𝔭.1)
```

```lean
-- rhq sig PI.UnitaryGroupMassFormula.CntFormula.RowsMassW.GluedLatticeMass.glued_lattice_mass_formula
[theorem] PI.UnitaryGroupMassFormula.CntFormula.RowsMassW.GluedLatticeMass.glued_lattice_mass_formula  (Formalism/PeriodIntegrals/UnitaryGroupMassFormula/CountingFormula/GluedLatticeMassFormula.lean:54-151, dom=24)
    54| theorem glued_lattice_mass_formula {h1 : V1 →ₗ⋆[K] V1 →ₗ[K] K} {z : V1} {t : ℕ} (hH : GlueHyp K F h1 z t)
    55|     (hk : 1 ≤ finrank K (wPerp h1 z)) (hne : ∃ M, IsGlueLat h1 z M) {s : Finset (Submodule (𝓞 K) V1)}
    56|     (hs : IsHzReps h1 z s) :
    57|     ∑ M ∈ s, ((Nat.card (stabZ h1 z M) : ℕ) : ℝ)⁻¹ =
    58|       cMass K F (finrank K (wPerp h1 z)) * (t : ℝ) ^ (finrank K (wPerp h1 z) * finrank ℚ F) *
    59|         ∏' 𝔭 : {𝔭 : Ideal (𝓞 F) // 𝔭.IsMaximal},
    60|           (if ((t : ℕ) : 𝓞 F) ∈ 𝔭.1 then
    61|             1 - etaF K F 𝔭.1 ^ finrank K (wPerp h1 z) *
    62|               (Ideal.absNorm 𝔭.1 : ℝ) ^ (-(finrank K (wPerp h1 z) : ℤ)) else 1)
        (declaration spans 97 lines)
```

## PROOF REVIEW

All 214 unique `\LeanRef` declarations (153 new in Pass 3) and all `\Lean` metadata names were verified against `decls.sqlite` (0 missing). All 76 unique `\cref`/`\ref`/`\eqref` targets exist (42 local, 34 external in `label_index.tsv`), and non-circularity with `P8_S5_f.tex` and `P8_S4_d.tex` was verified. All Pass 3 proofs contain genuine mathematical arguments rather than disguised outlines. The following proof and reference issues were found (describing the closer's text before referee repair) and repaired in place:

1. **`res:P8.S5.R24.L12` (iii) proof — `blocker` (invalid determinant computation on $S_v^c$-rows).**
   - *Issue:* Line 285 wrote $\Lambda_v(X_2,H)=D_g(W_0^*)^{-1}(W_0^*D_gX_2W_0+\tfrac12 H)$ (omitting a factor of $2$ needed to absorb $B=\sqrt 2 W_0$ against $A_2=\tfrac12 D_g(W_0^*)^{-1}$) and claimed that "combining the skew-hermitian and hermitian parts in Hilbert--Schmidt coordinates contributes $2^{a_0^2}$". That claim is false and contradicts both the next display $2^{-a_0^2}$ (since $2^{a_0^2}\cdot 2^{-2a_0^2}\cdot 2^{a_0^2}=1\ne 2^{-a_0^2}$) and Lean: `PI.AprimeInfW.psi_mp` proves `psiLp H (z.1, z.2) = reimL (I • H z.1 + H z.2)` is measure-preserving (real Jacobian determinant $1$, as an isometry), and `inv_pow_mul_inv_pow_eq_two_pow_div_pow` multiplies only the three factors from $r_2 W_0$, $B=\sqrt 2 W_0$, and $A_2=\tfrac12 D_g(W_0^*)^{-1}$.
   - *Verbatim Lean evidence:*

```lean
-- rhq src PI.AprimeInfW.psiLp
[def] PI.AprimeInfW.psiLp  (Formalism/PeriodIntegrals/UnitaryGroupMassFormula/ArchimedeanOrbitMeasures/MpOfIsomProd.lean:109-122, dom=1)
   109| def psiLp {m : ℕ} {η : Type} [Fintype η] (H : EuclideanSpace ℝ η →ₗ[ℝ] Matrix (Fin m) (Fin m) ℂ) :
   110|     EuclideanSpace ℝ η × EuclideanSpace ℝ η →ₗ[ℝ] EuclideanSpace ℝ (Fin m × Fin m × Bool) where
   111|   toFun z := reimL (Complex.I • H z.1 + H z.2)
   112|   map_add' a b := by
   113|     show reimL (Complex.I • H (a + b).1 + H (a + b).2) =
   114|       reimL (Complex.I • H a.1 + H a.2) + reimL (Complex.I • H b.1 + H b.2)
   115|     rw [← map_add]
   116|     congr 1
   117|     simp only [Prod.fst_add, Prod.snd_add, map_add, smul_add]
   118|     abel
   119|   map_smul' c z := by
   120|     simp only [Prod.smul_fst, Prod.smul_snd, map_smul, RingHom.id_apply]
   121|     rw [smul_comm Complex.I c, ← smul_add, map_smul]
```

```lean
-- rhq sig PI.AprimeInfW.psi_mp
[theorem] PI.AprimeInfW.psi_mp  (Formalism/PeriodIntegrals/UnitaryGroupMassFormula/ArchimedeanOrbitMeasures/MpOfIsomProd.lean:126-158, dom=3)
   126| theorem psi_mp {m : ℕ} {η : Type} [Fintype η] (H : EuclideanSpace ℝ η →ₗ[ℝ] Matrix (Fin m) (Fin m) ℂ)
   127|     (hH : ∀ t, (H t)ᴴ = H t) (hn : ∀ t, ∑ i, ∑ j, ‖H t i j‖ ^ 2 = ‖t‖ ^ 2)
   128|     (hs : ∀ M : Matrix (Fin m) (Fin m) ℂ, Mᴴ = M → ∃ t, H t = M) :
   129|     MeasurePreserving (psiLp H) volume volume
        (declaration spans 32 lines)
```

```lean
-- rhq file PlaceJacHolds.lean --from 187 --to 196
Formalism/PeriodIntegrals/UnitaryGroupMassFormula/ArchimedeanOrbitMeasures/PlaceJacHolds.lean: 358 lines; showing 187-196
   187| private theorem inv_pow_mul_inv_pow_eq_two_pow_div_pow (N : ℝ) (m k : ℕ) (hN : N ≠ 0) :
   188|     ((1 / (2 : ℝ) ^ m * N) ^ k)⁻¹ * ((((2 : ℝ) ^ m * N) ^ m)⁻¹ * (((1 / 4 : ℝ) ^ m * N⁻¹) ^ m)⁻¹) =
   189|       2 ^ ((m + k) * m) / N ^ k := by
   190|   have h4 : (1 / 4 : ℝ) ^ m * N⁻¹ = 1 / ((2 : ℝ) ^ m) ^ 2 * (N * (N ^ 2)⁻¹) := by
   191|     rw [show N * (N ^ 2)⁻¹ = N⁻¹ by rw [sq, mul_inv, ← mul_assoc, mul_inv_cancel₀ hN, one_mul],
   192|       show ((2 : ℝ) ^ m) ^ 2 = 4 ^ m by rw [← pow_mul, mul_comm, pow_mul]; norm_num,
   193|       _root_.one_div_pow]
   194|   rw [h4, const_alg N (2 ^ m) k m hN (by positivity), ← pow_mul, ← pow_mul, ← pow_add]
   195|   congr 1
   196|   ring
```

```lean
-- rhq file PlaceJacHolds.lean --from 324 --to 356
Formalism/PeriodIntegrals/UnitaryGroupMassFormula/ArchimedeanOrbitMeasures/PlaceJacHolds.lean: 358 lines; showing 324-356
   324|   congr 1
   325|   have hN : Complex.normSq W0.det ≠ 0 := (Complex.normSq_pos.mpr hW0).ne'
   326|   have e1 : Complex.normSq (r2 • W0).det = 1 / (2 : ℝ) ^ m * Complex.normSq W0.det := by
   327|     rw [Matrix.det_smul, Fintype.card_fin, map_mul, map_pow]
   328|     congr 1
   329|     simp only [r2, Complex.normSq_ofReal]
   330|     rw [← mul_inv, Real.mul_self_sqrt (by norm_num : (0 : ℝ) ≤ 2), one_div, inv_pow]
   331|   have e2 : Complex.normSq B.det = (2 : ℝ) ^ m * Complex.normSq W0.det := by
   332|     rw [hBdef, Matrix.det_smul, Fintype.card_fin, map_mul, map_pow, Complex.normSq_ofReal,
   333|       Real.mul_self_sqrt (by norm_num : (0 : ℝ) ≤ 2)]
   334|   have hdinv : Complex.normSq (W0ᴴ⁻¹).det = (Complex.normSq W0.det)⁻¹ := by
   335|     have h1 : (W0ᴴ⁻¹).det * W0ᴴ.det = 1 := by
   336|       rw [← Matrix.det_mul, Matrix.nonsing_inv_mul _ hWHu, Matrix.det_one]
   337|     have h3 := congrArg Complex.normSq h1
   338|     rw [map_mul, map_one, Matrix.det_conjTranspose, Complex.star_def, Complex.normSq_conj] at h3
   339|     exact eq_inv_of_mul_eq_one_left h3
   340|   have hDsq : Complex.normSq Dg.det = 1 := by
   341|     rw [Complex.normSq_eq_norm_sq, hDnorm, one_pow]
   342|   have h12 : Complex.normSq (1 / 2 : ℂ) = 1 / 4 := by
   343|     rw [show (1 / 2 : ℂ) = ((1 / 2 : ℝ) : ℂ) by push_cast; ring, Complex.normSq_ofReal]
   344|     norm_num
   345|   have e3 : Complex.normSq A2.det = (1 / 4) ^ m * (Complex.normSq W0.det)⁻¹ := by
   346|     rw [hA2def, Matrix.det_smul, Fintype.card_fin, Matrix.det_mul, map_mul, map_mul, map_pow, hDsq,
   347|       hdinv, h12, one_mul]
   348|   have e4 : ‖(wᴴ * Formalism.REAL.Jm ε * w).det‖ = Complex.normSq W0.det := by
   349|     rw [hgram, Matrix.det_mul, Matrix.det_mul, norm_mul, norm_mul, hDnorm, mul_one,
   350|       Matrix.det_conjTranspose, norm_star, Complex.normSq_eq_norm_sq, sq]
   351|   rw [← ENNReal.ofReal_mul (inv_nonneg.mpr (pow_nonneg (Complex.normSq_nonneg _) _)),
   352|     ← ENNReal.ofReal_mul (inv_nonneg.mpr (pow_nonneg (Complex.normSq_nonneg _) _))]
   353|   congr 1
   354|   rw [e1, e2, e3, e4, show n * m = (m + S.card) * m from congrArg (· * m) hn,
   355|     inv_pow_mul_inv_pow_eq_two_pow_div_pow _ m S.card hN]
   356|
```

   - *Fix applied:* Rewrote the $S_v^c$-row computation using $X_2=iD_gH_1$ ($H_1\in\mathrm{Herm}_{a_0}(\C)$), $\Lambda_v(X_2,H)=A_2(iB^*H_1B+H)$, and the three exact factors $2^{a_0^2}\abs{\det S_{u',v}}^{a_0}$, $1$ (Hilbert--Schmidt isometry $(H'_1,H)\mapsto iH'_1+H$), and $2^{-2a_0^2}\abs{\det S_{u',v}}^{-a_0}$, multiplying to $2^{-a_0^2}$.

2. **`res:P8.S5.R24.L16` Step 2 proof — `blocker` (three conjugation/inverse bugs in the Bessel operator argument).**
   - *Issue:* Line 601 contained three simultaneous mathematical errors: (a) defined $\mathrm{be}_u(x,y)=\int_S\langle\sigma(s)x,y\rangle\psi_u(s)\pi_u(s)\,ds$ without the inverse/conjugate $\tau_u(hn)^{-1}=\overline{\psi_u(n)}\pi_u(h)^{-1}$ (yielding the contragredient equivariance rather than a Bessel map for $\psi_u\pi_u$); (b) used the conjugate-linear-in-1st-slot reproduction kernel $\overline{\langle w_0,\sigma(x_0^{-1}g)w_0\rangle}$ and swapped arguments $\mathrm{be}_u(\sigma(z)w_0,\sigma(x_0)w_0)$ instead of $\mathrm{be}_u(\sigma(x_0)w_0,\sigma(z)w_0)$; (c) wrote $c(v_1,\xi)=\kappa\langle B_0(v_1),\xi\rangle$, which is conjugate-linear instead of linear in $\xi$ under the paper's inner-product convention (`res:P6.S6.R43a`, `res:P6.S6.R43d`).
   - *Verbatim Lean evidence:*

```lean
-- rhq src Formalism.FourierDecayAlt.ThreeDimData.beInt
[def] Formalism.FourierDecayAlt.ThreeDimData.beInt  (Formalism/HermitianCurvature/BesselNonvanishingReduction.lean:40-46, dom=1)
    40| def beInt {k r : ℕ} {H Wp : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    41|     [NormedAddCommGroup Wp] [InnerProductSpace ℂ Wp]
    42|     (z : Fin (2 * r + k + 1) → ℂ) (c : ℂ) (π : Mx k r → (Wp →L[ℂ] Wp)) (σ : Mx k r → (H →L[ℂ] H))
    43|     (u v : H) (p : Formalism.QuantumDeterminants.Mt k r × Formalism.QuantumDeterminants.Mt k r) : Wp →L[ℂ] Wp :=
    44|   (⟪v, σ (Matrix.of p.1 * Matrix.of p.2) u⟫_ℂ * star (Formalism.QuantumDeterminants.psi k r z c (Matrix.of p.2))) •
    45|     π (Matrix.of p.1)⁻¹
```

```lean
-- rhq file AtFormAdmOneOfSteps.lean --from 127 --to 143
CompanionTheory/AutomorphicTheory/LocalBesselUniqueness/BesselModels/AtFormAdmOneOfSteps.lean: 185 lines; showing 127-143
   127|   have herm : ∀ x ∈ DDsp σ w0, ∀ v ∈ DDsp σ w0, ∀ η ξ : Wp,
   128|       cf v ξ * ⟪η, B0 x⟫_ℂ = conj (cf x η) * ⟪B0 v, ξ⟫_ℂ := by
   129|     intro x hx v hv η ξ
   130|     have hadj := (hBC4 x hx v (Or.inl hv)).2
   131|     have e := ContinuousLinearMap.adjoint_inner_left (be z c π σ μW μN x v) ξ η
   132|     rw [hadj, hcf v hv ξ x (hsm x hx), hcf x hx η v (hsm v hv), inner_smul_left, inner_smul_right] at e
   133|     exact e.symm
   134|   have hη : ⟪B0 x0, B0 x0⟫_ℂ ≠ 0 := inner_self_ne_zero.mpr hB0x
   135|   set κ : ℂ := conj (cf x0 (B0 x0)) / ⟪B0 x0, B0 x0⟫_ℂ with hκdef
   136|   have hcf' : ∀ v ∈ DDsp σ w0, ∀ ξ, cf v ξ = κ * ⟪B0 v, ξ⟫_ℂ := by
   137|     intro v hv ξ
   138|     have e := herm x0 hx0 v hv (B0 x0) ξ
   139|     rw [hκdef, div_mul_eq_mul_div, eq_div_iff hη]
   140|     linear_combination e
   141|   have hform : ∀ x ∈ PI.UpqRep.smoothVecs (k := k) (r := r) σ, ∀ v ∈ DDsp σ w0, ∀ ξ,
   142|       be z c π σ μW μN x v ξ = (κ * ⟪B0 v, ξ⟫_ℂ) • B0 x := fun x hx v hv ξ => by
   143|     rw [hcf v hv ξ x hx, hcf' v hv ξ]
```

   - *Fix applied:* Corrected $\mathrm{be}_u(x,y)=\int_S\langle\sigma(s)x,y\rangle\tau_u(s)^{-1}\,ds$ with $\tau_u(hn)=\psi_u(n)\pi_u(h)$, corrected the reproduction unfolding ($g=s^{-1}z$, inner integral $\mathrm{be}_u(\sigma(x_0)w_0,\sigma(z)w_0)W_{\mathrm{loc},u}(z)$), and fixed $c(v_1,\xi)=\kappa\langle\xi,B_0(v_1)\rangle$ and Step 3's norm bound consistently with linear-in-first-slot inner products.

3. **`res:P8.S5.R24.L17` proof — `blocker` (inner-product convention clash in $y_{n,i}$, $X_n$, and Step 2).**
   - *Issue:* Lines 648, 650, and 658 copied Mathlib's conjugate-linear-in-1st-slot formulas $y_{n,i}=\iint\langle W(s^{-1}z),e_i\rangle\sigma(s^{-1}z)w$ and $\langle e_i,X_n(g)e'_j\rangle=d\langle y_{n,i},\sigma(g)y'_{n,j}\rangle$. Under the paper's linear-in-1st-slot convention (`res:P6.S6.R43a`), $y_{n,i}$ is then antilinear in $e_i$ while the LHS of line 650 is linear in $e_i$ and the RHS is antilinear in $e_i$.
   - *Verbatim Lean evidence:*

```lean
-- rhq src Formalism.L2.S.Pv.EnergyAbs.yv
[def] Formalism.L2.S.Pv.EnergyAbs.yv  (Formalism/LocalToGlobal/SiegelLatticeTheory/TraceIntegralEstimates/EnergyAbsDefs.lean:15-17, dom=1)
    15| def yv (μS ν : Measure G) (σ : G → (HH →L[ℂ] HH)) (w : HH) (W : G → V) (Ω : Set G) (e : V) : HH :=
    16|   ∫ z, ∫ s in Ω, ⟪W (s⁻¹ * z), e⟫_ℂ • σ (s⁻¹ * z) w ∂μS ∂ν
```

```lean
-- rhq src Formalism.L2.S.Pv.EnergyAbs.Yop
[def] Formalism.L2.S.Pv.EnergyAbs.Yop  (Formalism/LocalToGlobal/SiegelLatticeTheory/TraceIntegralEstimates/EnergyAbsDefs.lean:18-20, dom=1)
    18| def Yop (μS ν : Measure G) (σ : G → (HH →L[ℂ] HH)) (w : HH) (W : G → V) (Ω : Set G) : V →L[ℂ] HH :=
    19|   ∑ i, (innerSL ℂ (stdOrthonormalBasis ℂ V i)).smulRight (yv μS ν σ w W Ω (stdOrthonormalBasis ℂ V i))
```

```lean
-- rhq src Formalism.L2.S.Pv.EnergyAbs.sand
[def] Formalism.L2.S.Pv.EnergyAbs.sand  (Formalism/LocalToGlobal/SiegelLatticeTheory/TraceIntegralEstimates/EnergyAbsSchur.lean:18-20, dom=1)
    18| def sand (σ : G → (HH →L[ℂ] HH)) (Y : V →L[ℂ] HH) (Y' : V' →L[ℂ] HH) (γ : G) : V' →L[ℂ] V :=
    19|   (ContinuousLinearMap.adjoint Y).comp ((σ γ).comp Y')
```

```lean
-- rhq src Formalism.L2.S.Pv.EnergyAbs.Fk
[def] Formalism.L2.S.Pv.EnergyAbs.Fk  (Formalism/LocalToGlobal/SiegelLatticeTheory/TraceIntegralEstimates/EnergyAbsFolnerExp.lean:42-44, dom=1)
    42| def Fk (σ : G → (HH →L[ℂ] HH)) (w : HH) (W : G → V) (z z' q : G) : ℂ :=
    43|   ⟪W (q * z'), W z⟫_ℂ * ⟪σ z w, σ (q * z') w⟫_ℂ
```

   - *Fix applied:* Rewrote $y_{n,i}=\int\!\int_{\Omega_n}\langle e_i,W(s^{-1}z)\rangle\sigma(s^{-1}z)w\,d\mu_S(s)\,d\nu(z)$, $\langle X_n(g)e'_j,e_i\rangle=d\langle\sigma(g)y'_{n,j},y_{n,i}\rangle$, and Step 2's expansion ($s=qs'$, $x=qz'$, reproduction kernel $d\langle\sigma(z)w,\sigma(x)w\rangle=d\overline{\langle\sigma(z^{-1}x)w,w\rangle}$) consistently with linear-in-first-slot inner products.

4. **Setting block (line 19) — `major` (wrong `\cref` tag).**
   - *Issue:* Cited `\cref{res:P6.S6.R43a}~(C11)` for the measure tie, whereas in `P6_S6_f.tex` (C11) is the Bessel functions $W_u$ and (C12) is the measure tie.
   - *Fix applied:* Corrected `(C11)` to `(C12)`.

5. **`res:P8.S5.R24.L18` (ii) proof — `minor` (translation sign wording).**
   - *Issue:* Line 732 wrote "Translating by $c_{ij}$ ($i<j$), $c_{ii}\theta$ ($i=j$), and $0$ ($i>j$) maps $B(c)$ onto the product box", whereas `VolV.hermBox_eq` subtracts `ctr v r θ c p`.
   - *Verbatim Lean evidence:*

```lean
-- rhq file ThetaExists.lean --from 87 --to 96
Formalism/PeriodIntegrals/UnitaryGroupMassFormula/ValuationLocalVolumes/ThetaExists.lean: 198 lines; showing 87-96
    87| theorem hermBox_eq
    88|     (htr : ∀ w : Fv F v ⊗[F] E, algebraMap (Fv F v) (Fv F v ⊗[F] E) (Algebra.trace (Fv F v) (Fv F v ⊗[F] E) w) =
    89|       w + sigR (Fv F v) σ w)
    90|     {g : ℕ} (hg0 : g ≠ 0) {θ : Fv F v ⊗[F] E} (hθO : θ ∈ OEv (E := E) v)
    91|     (hθ : Algebra.trace (Fv F v) (Fv F v ⊗[F] E) θ = 1)
    92|     (c : Matrix (Fin (r + 1)) (Fin (r + 1)) (Fv F v ⊗[F] E)) (hc : VolTHermInt σ v r c) :
    93|     VolUHm.hermBox σ v g r c =
    94|       {Y | (fun p => Y p - ctr v r θ c p) ∈ {Y : Fin (r + 1) × Fin (r + 1) → Fv F v ⊗[F] E |
    95|         ∀ p, Y p ∈ pSet σ v r g p}} := by
    96|   have hgO : sc (E := E) v (g : Fv F v) ∈ OEv (E := E) v := VolUTr.TrW.alg_mem v (VolTU.natCast_memO v g)
```

   - *Fix applied:* Changed to "Translating by $-c_{ij}$ ($i<j$), $-c_{ii}\theta$ ($i=j$), and $0$ ($i>j$)".

6. **`res:P8.S5.R24.L10` (i) and `res:P8.S5.R24.L1` Step 1 — `minor` (clarity and deduplication).**
   - *Fix applied:* Added a one-clause local-orthonormal-basis reason (`\cref{res:A.4.40}~(b)`) for $\abs{\det G_{\mathrm{tr}}}$ in `L10` (i) and deduplicated `L1` Step 1 to cite `L10` (iii) directly after moving `\label{eq:P8.S5.R24.coord}` into `L10` (iii).

7. **`res:P8.S5.R24.L19` (i), (ii) and `res:P8.S5.R24.L20` (b) proofs — `minor` (proof clarity on high-`dom` steps).**
   - *Fix applied:* Added one-sentence explanations matching `alphaDisc_of` / `unitary_discriminant_model` (surjective mod-$\mathfrak p^m$ reduction onto $\mathrm{Aut}(T_{0,\mathfrak p}^\#/T_{0,\mathfrak p},h_{\mathfrak p})$ with unimodular kernel) in `L19` (i) and `last_unit_holds` (absorbing discriminant norm-class discrepancy into remaining unimodular lines via surjectivity of unramified local unit norms) in `L19` (ii); cited `\cref{res:A.4.40}~(d)` in `L20` (b).

8. **`res:P8.S5.R24.L13`, `L20`, `R24` statements — `minor` (exposition/range polish).**
   - *Fix applied:* $0\le a\le\mathsf n$ in `L13`; inlined row-lattice / $\mathrm{mass}_{\mathrm{rows}}$ definition in `L20`; plural "quotient volumes $v_H,v_{H'},v_N,v_{N'}$" in `R24`.

9. **`rem:P8.S5.R24.gauge` — `minor` (inaccurate hypothesis grouping).**
   - *Issue:* Lumped `(G1)` and `(G2)` together as type-class instances for all six of `L11, L2, L12, L3, L4, R24`. In Lean, `(G1)` enters `L12, L3, L4, R24`, `(G2)` enters `L11, L2, L4, R24`, and `L11, L2, L12` take them as explicit arguments while `L3, L4, R24` take them as type-class instances.
   - *Fix applied:* Updated `rem:P8.S5.R24.gauge` to state the exact split.

## LEDGER REMARKS

- **`rem:P8.S5.R24.ledger`** remains (1 Ledger remark after repair), recording ONLY the genuinely open standalone formal proofs of the two gauge hypotheses `(G1)` (`GlobalTheory.GaugeVolumeUD.gaugeVolUD` via `Formalism.L2.SG.Pf.GV.gaugeVolU`, 509 lines in `JacConstGVol.lean`) and `(G2)` (`GlobalTheory.RankOneChart.rhsWLim` via `rhsWLim_of_leaves` and its 7 `GlobalTheory.T.*` leaves, outside the textual cone of `P8.S5.R24`). Both declarations exist verbatim in Lean and are genuinely outside-cone hypotheses of `L11, L2, L12, L3, L4, R24`:

```lean
-- rhq src GlobalTheory.GaugeVolumeUD.gaugeVolUD
[theorem] GlobalTheory.GaugeVolumeUD.gaugeVolUD  (Development/AbelianVarietyTheory/Proofs/FlagMeasures/GaugeVolUD.lean:7-8, outside-cone)
     7| theorem gaugeVolUD : PI.AprimeInfW.GaugeVolUD := fun k => Formalism.L2.SG.Pf.GV.gaugeVolU k
```

```lean
-- rhq sig Formalism.L2.SG.Pf.GV.gaugeVolU
[theorem] Formalism.L2.SG.Pf.GV.gaugeVolU  (Formalism/LocalToGlobal/SiegelLatticeTheory/ClosedLocalOrbits/GaugeLatticeShifts/JacConstGVol.lean:489-507, outside-cone)
   489| theorem gaugeVolU (k : ℕ) :
   490|     Gauge.GaugeDens (εT k) ∧ Gauge.muGauge (εT k) Set.univ = ENNReal.ofReal (Formalism.MainNotions.S.UnitaryVolumeMass.volU k)
        (declaration spans 18 lines)
```

```lean
-- rhq src GlobalTheory.RankOneChart.rhsWLim
[theorem] GlobalTheory.RankOneChart.rhsWLim  (Development/AbelianVarietyTheory/Proofs/FlagMeasures/RhsWLimOfLeaves.lean:46-48, outside-cone)
    46| theorem rhsWLim : Formalism.L2.SG.Pf.WB.RhsWLim :=
    47|   rhsWLim_of_leaves GlobalTheory.T.haar_unitaryGroupWb_density_chart GlobalTheory.T.hyperboloid_invariant_measure_polar_form GlobalTheory.T.hyperboloid_chart_measure_formula GlobalTheory.T.stabiliser_unitaryGroup_has_gaugeMeasure GlobalTheory.T.unitaryGroup_gaugeVolume_in_hermitianUnitary GlobalTheory.T.stabilizerTube_gaugeMass_asymptotic GlobalTheory.T.hyperboloid_invariant_measure_orbit_representation
```

## CHANGED OR ADDED RESULTS

- `res:P8.S5.R24.L9`
- `res:P8.S5.R24.L10`
- `res:P8.S5.R24.L11`
- `res:P8.S5.R24.L2`
- `res:P8.S5.R24.L12`
- `res:P8.S5.R24.L13`
- `res:P8.S5.R24.L14`
- `res:P8.S5.R24.L6`
- `res:P8.S5.R24.L15`
- `res:P8.S5.R24.L16`
- `res:P8.S5.R24.L17`
- `res:P8.S5.R24.L7`
- `res:P8.S5.R24.L18`
- `res:P8.S5.R24.L19`
- `res:P8.S5.R24.L20`
- `res:P8.S5.R24`

## CHANGED BY THE REFEREE

- `res:P8.S5.R24.L9`
- `res:P8.S5.R24.L10`
- `res:P8.S5.R24.L2`
- `res:P8.S5.R24.L12`
- `res:P8.S5.R24.L13`
- `res:P8.S5.R24.L16`
- `res:P8.S5.R24.L17`
- `res:P8.S5.R24.L7`
- `res:P8.S5.R24.L19`
- `res:P8.S5.R24.L20`
- `res:P8.S5.R24`

## REQUESTS TO OTHER FILES

none
