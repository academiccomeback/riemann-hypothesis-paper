# Pass 3 Referee Report: `P8_S4_d` (Independent Blind-Unfolding Audit, 2026-12-05)

Unit: **P8.S4.R27** ("The model-place theorem and the built bounds"), `E:/Riemann Hypothesis/paper/tex/sections/P8_S4_d.tex`.
Blind unfolding notes written strictly before reading `P8_S4_d.tex`, `P8_S4_d.closure.md`, or `P8_S4_d.evidence.md`: `E:/Riemann Hypothesis/paper/tex/build/scratch_ref3_P8_S4_d/blind_lean_notes.md`.

Summary of pre-repair audit verdicts (11 numbered results in the Pass 3 diff/reported union + 3 remarks):
- Statement verdicts (before referee repair): `3 EXACT`, `2 DEVIATION`, `6 WRONG`, `0 NOT CHECKED`.
- Findings (before referee repair): `8 blockers`, `5 majors`, `3 minors`.
- All 8 faulty statements and all 9 affected proofs were repaired in place in `P8_S4_d.tex`.
- Final build (`build_section.py ... --name P8_S4_d_g`): `OK`, **63 pages**, `0` undefined control sequences, `0` multiply defined labels, `0` `Missing character` lines in `main.log`, `3` overfull boxes > 10pt (all 3 pre-existing from Pass 2; `0` new), `0` non-ASCII lines, CRLF preserved (`985/985`), `0` `[Ledger]` remarks remaining, `29/29` `\Lean` blocks and `267/267` `\LeanRef` calls verified present in `decls.sqlite`.

---

## STATEMENT AUDIT

All verdicts below record the strict **pre-repair** status of `P8_S4_d.tex` (immediately after the Pass 3 closer and before Referee 3's edits), followed by verbatim `rhq.py` evidence for every `DEVIATION` and `WRONG`, and the exact repair applied.

### 1. `res:P8.S4.R27.L17` (`Formalism.FourierDecayAlt.P.integration_formula_constant`) — **DEVIATION** (repaired)

**Discrepancies before repair:**
1. Part (iii) assumed a full `RealPlaceData` datum $\mathcal D$ (including finite-dimensional spaces $W_p,W_q$, representations $\pi,\pi'$, and cutoff $\chi_{\mathcal D}$), whereas `B2.IntConst` requires only `B2.IsMeasData` (parameters $\mathsf k\ge1,\mathsf r\ge0$, vectors $z,z'\in W_b$ with $T(z),T(z')>0$, smooth section $\mu_{\mathrm{sec}}$, and bi-invariant Haar measures $\mu_G,\mu_W,\mu_N,\mu_{W'}$).
2. Part (iv) restricted $F$ to the decay class $C^A_0$, whereas `B.CCIntegrable` holds for every $\mu_G$-a.e. strongly measurable $F\colon M_{\mathsf n}(\C)\to\Hom(W_q,W_p)$ satisfying $\norm g^A\norm{F(g)}\le c$ for all $g\in G$.

**Verbatim `rhq.py` evidence:**
```lean
[def] Formalism.FourierDecayAlt.B2.IntConst  (Formalism/HermitianCurvature/WeylElementCommutesLevelOne.lean:344-351, dom=1)
   344| def IntConst : Prop :=
   345|   ∀ (k r : ℕ) (z z' : Fin (2 * r + k + 1) → ℂ) (μsec : ℂ → Matrix (Fin (k + 1)) (Fin (k + 1)) ℂ)
   346|     (μG μW μN μW' : Measure (Mt k r)), IsMeasData k r z z' μsec μG μW μN μW' →
   347|     ∃ C : ℝ≥0, 0 < C ∧ ∀ f : Mt k r → ℝ≥0∞, Measurable f →
   348|       (∫⁻ g, f g ∂μG) = (C : ℝ≥0∞) * ∫⁻ q : (Fin r → ℂ) × ℂ,
   349|         ENNReal.ofReal (bcWeight k r (Tz k r z) (Tz k r z') q) *
   350|           ∫⁻ p : SS k r, f (sgs p (bigCell k r q.1 (μsec q.2))) ∂((μW.prod μN).prod (μW'.prod μN))

[structure] Formalism.FourierDecayAlt.B2.IsMeasData  (Formalism/HermitianCurvature/WeylElementCommutesLevelOne.lean:193-205, dom=1)
   193| structure IsMeasData (k r : ℕ) (z z' : Fin (2 * r + k + 1) → ℂ) (μsec : ℂ → Matrix (Fin (k + 1)) (Fin (k + 1)) ℂ)
   194|     (μG μW μN μW' : Measure (Mt k r)) : Prop where
   195|   k_pos : 1 ≤ k
   196|   z_mem : inWb k r z
   197|   z'_mem : inWb k r z'
   198|   T_pos : 0 < Tz k r z
   199|   T'_pos : 0 < Tz k r z'
   200|   haarG : IsHaarOn (GV k r) μG
   201|   haarW : IsHaarOn (UWset k r z) μW
   202|   haarN : IsHaarOn (Nset k r) μN
   203|   haarW' : IsHaarOn (UWset k r z') μW'
   204|   sec : IsSection k r z z' μsec

[def] Formalism.FourierDecayAlt.B.CCIntegrable (StatementB.lean:309-311)
   309| def CCIntegrable (D : RealPlaceData k r Wp Wq) (A : ℝ) : Prop :=
   310|   ∀ (F : Mat k r → (Wq →L[ℂ] Wp)) (c : ℝ), AEStronglyMeasurable (fun g : Mt k r => F (Matrix.of g)) D.μG →
   311|     (∀ g ∈ GV k r, gN g ^ A * ‖F g‖ ≤ c) → (∫⁻ g : Mt k r, ‖F (Matrix.of g)‖ₑ ∂D.μG) < ∞
```

**Repair applied:** Relaxed (iii) to note dependence only on $(z,z',\mu_{\mathrm{sec}},\mu_G,\mu_W,\mu_N,\mu_{W'})$ (matching `IsMeasData`) and generalized (iv) and its proof to all $\mu_G$-a.e. strongly measurable $F$ satisfying $\norm g^A\norm{F(g)}\le c$ on $G$.

---

### 2. `res:P8.S4.R27.L14` (`Formalism.FourierDecayAlt.P.normalisation_unique_every_setting`) — **DEVIATION** (repaired)

**Discrepancies before repair:**
1. Part (i) quantified over measurable $f\colon G\to[0,\infty]$ rather than $f\colon M_{\mathsf n}(\C)\to[0,\infty]$ (as in `B2.IntF`).
2. Part (ii)(3) omitted the third clause of `B.JCont`: for every $\tau\in(0,\infty)^2$, the map $q\mapsto J_\tau(F)(g_q)$ is a.e. strongly measurable on $\mathcal Q$ (used by `FatouParam` in `L12` Step 2).

**Verbatim `rhq.py` evidence:**
```lean
[def] Formalism.FourierDecayAlt.B2.IntF  (Formalism/HermitianCurvature/WeylElementCommutesLevelOne.lean:186-192, dom=1)
   186| def IntF (k r : ℕ) (z z' : Fin (2 * r + k + 1) → ℂ) (μsec : ℂ → Matrix (Fin (k + 1)) (Fin (k + 1)) ℂ)
   187|     (μG μW μN μW' : Measure (Mt k r)) : Prop :=
   188|   ∀ f : Mt k r → ℝ≥0∞, Measurable f →
   189|     (∫⁻ g, f g ∂μG) = ∫⁻ q : (Fin r → ℂ) × ℂ,
   190|       ENNReal.ofReal (bcWeight k r (Tz k r z) (Tz k r z') q) *
   191|         ∫⁻ p : SS k r, f (sgs p (bigCell k r q.1 (μsec q.2))) ∂((μW.prod μN).prod (μW'.prod μN))

[def] Formalism.FourierDecayAlt.B.JCont  (Formalism/HermitianCurvature/StatementB.lean:379-384, dom=1)
   379| def JCont (D : RealPlaceData k r Wp Wq) (A : ℝ) : Prop :=
   380|   ∀ F : Mat k r → (Wq →L[ℂ] Wp), InCC A 4 F →
   381|     (∀ᵐ q ∂(volume.restrict (Qset D)), Integrable (fun p => rho D p F (gq D q)) D.μSS) ∧
   382|     (∀ᵐ q ∂(volume.restrict (Qset D)), ContinuousOn (fun τ => Jtau D τ F (gq D q)) Quad) ∧
   383|     ∀ τ ∈ Quad, AEStronglyMeasurable (fun q => Jtau D τ F (gq D q)) (volume.restrict (Qset D))
```

**Repair applied:** Changed $f\colon G\to[0,\infty]$ to $f\colon M_{\mathsf n}(\C)\to[0,\infty]$ in (i), and added the third `B.JCont` clause (and its Fubini/measurability justification) to (ii)(3) and its proof.

---

### 3. `res:P8.S4.R27.L1` (`Formalism.FourierDecayAlt.P.CutMP.JfSmoothDS`) — **EXACT**

Reported-only (unchanged in Pass 3). Faithfully bundles `JfSmoothDS`, `RegFF3`, `CVPresFF`, `CutTr`, `BesselEigen`, and `BesselFoldBuilt`. No repair needed.

---

### 4. `res:P8.S4.R27.L18` (`Formalism.FourierDecayAlt.P.normal_form_actual`) — **WRONG** (repaired)

**Defects before repair (Blocker B1):**
1. **Symbol clash making formulas false for $\mathsf r\ge1$:** `D5`(a) defines $\mathsf G(c,\zeta)=\prod_l\abs{c_l}^2(\abs\zeta^2-\mathsf T\mathsf T')$, whereas in `Q.IsActualLevel` the generator `d.L.GG` is `X.fn 4`, i.e. $\mathsf G_{\rm last}=\zeta_{\rm last}\bar\zeta_{\rm last}-\mathsf T\mathsf T'$ (without $\prod_l\abs{c_l}^2$). Writing $[\nabla^{\rm act},SS^{\rm act}_l]=-\bar\zeta\mathsf G^{-1}SS^{\rm act}_l$ and $Q^{\rm nf}(Y)$ with D5(a)'s $\mathsf G$ makes the identities false whenever $\mathsf r\ge1$.
2. **Undefined predicate:** "satisfying the star-level relations" (`Fr.IsStarLevel`) was never defined in `P8_S4_d.tex`.
3. **Wrong cross-reference:** cited `\cref{res:P8.S4.R21.L1}` for $\mathrm{Pr}(\mathrm{RadSp})$, which is actually defined in `\cref{res:P8.S4.R21.L2}`(a).
4. **Omitted/mismatched types in header:** omitted $z,z'\in W_b$ and wrote $c\in(\C^\times)^{\mathsf r}$ instead of $c\in\C^{\mathsf r}$ for the domain of $\Phi$ (`Q.Fn`).

**Verbatim `rhq.py` evidence:**
```lean
[def] Formalism.FourierDecayAlt.Q.NormalFormActual  (Formalism/HermitianCurvature/StatementQ.lean:1067-1073, dom=1)
  1067| def NormalFormActual : Prop :=
  1068|   ∀ (Wp Wq : Type) [NormedAddCommGroup Wp] [NormedSpace ℂ Wp] [NormedAddCommGroup Wq] [NormedSpace ℂ Wq]
  1069|     [FiniteDimensional ℂ Wp] [FiniteDimensional ℂ Wq] (P : M.Par) (z z' : Fin (2 * P.r + P.k + 1) → ℂ)
  1070|     (π : Mx P.k P.r → (Wp →L[ℂ] Wp)) (π' : Mx P.k P.r → (Wq →L[ℂ] Wq)), IsPlace P z z' π π' →
  1071|     ∀ X : ActualOps P.k P.r z z' π π', ∃ d : NFData P (Pr (RadSp P.k P.r z z' π π')),
  1072|       IsActualLevel X d.L ∧ Fr.IsStarLevel d.L ∧ d.Rel ∧ ∀ Y : ℂ, X.QQ Y = d.QQ Y

[def] Formalism.FourierDecayAlt.Fr.IsStarLevel  (Formalism/HermitianCurvature/StatementFr.lean:47-49, dom=1)
    47| def IsStarLevel (L : LevelData A r) : Prop :=
    48|   star L.ζ = L.ζb ∧ star L.nab = L.nabs ∧ star L.TT = L.TT

[def] Formalism.FourierDecayAlt.Q.IsActualLevel  (Formalism/HermitianCurvature/StatementQ.lean:1007-1014, dom=1)
  1007| def IsActualLevel (X : ActualOps k r z z' π π') (L : R.LevelData (Pr (RadSp k r z z' π π')) r) : Prop :=
  1008|   (∀ l, L.p l = mkP (X.op l 0) (-X.op l 3)) ∧ (∀ l, L.pb l = mkP (X.op l 3) (-X.op l 0)) ∧
  1009|   (∀ l, L.c l = mkP (X.op l 1) (X.op l 4)) ∧ (∀ l, L.ci l = mkP (X.op l 2) (X.op l 5)) ∧
  1010|   (∀ l, L.cb l = mkP (X.op l 4) (X.op l 1)) ∧ (∀ l, L.cbi l = mkP (X.op l 5) (X.op l 2)) ∧
  1011|   L.ζ = mkP (X.fn 0) (X.fn 2) ∧ L.ζi = mkP (X.fn 1) (X.fn 3) ∧ L.ζb = mkP (X.fn 2) (X.fn 0) ∧
  1012|   L.ζbi = mkP (X.fn 3) (X.fn 1) ∧ L.GG = mkP (X.fn 4) (X.fn 4) ∧ L.GGi = mkP (X.fn 5) (X.fn 5) ∧
  1013|   L.TT = ((Tz k r z * Tz k r z' : ℝ) : ℂ)
```

**Repair applied:** Added $z,z'\in W_b$, fixed $c\in\C^{\mathsf r}$ and `\cref{res:P8.S4.R21.L2}`(a), introduced $\mathsf G_{\rm last}(g)=\abs{\zeta_{\rm last}(g)}^2-\mathsf T\mathsf T'$ explicitly distinguishing it from $\mathsf G(c,\zeta)$ of `D5`(a), spelled out the three star-level relations $\zeta_{\rm last}^*=\bar\zeta_{\rm last}$, $(\nabla^{\rm act})^*=\nabla^{*,{\rm act}}$, $(\mathsf T\mathsf T')^*=\mathsf T\mathsf T'$, and used $\mathsf G_{\rm last}$ throughout `L18` statement and proof.

---

### 5. `res:P8.S4.R27.L19` (`Formalism.FourierDecayAlt.P.CutMP.Gauge.GC.genTransfer_of_rotK`) — **WRONG** (repaired)

**Defects before repair (Blocker B2):**
1. **Unquantified free variable $\Phi$ and quantifier order in (ii):** wrote "there exist integers $m_\rho\in\Z$ with $\operatorname{tr}^{\rm rad}_e(R_t\Phi)_\rho=(\zeta\partial_\zeta-\bar\zeta\partial_{\bar\zeta}+m_\rho)(\operatorname{tr}^{\rm rad}_e\Phi)_\rho$" without quantifying $\Phi\in\mathrm{RadSp}$ (leaving $\Phi$ free and hiding that $m_\rho$ is independent of $\Phi$), while shadowing the outer variables $(W_p,W_q,P,\mathcal D,X,d)$.
2. **Same $\mathsf G$ vs $\mathsf G_{\rm last}$ symbol clash in (iii):** wrote $\zeta^{\pm1},\bar\zeta^{\pm1},\mathsf G^{\pm1}$ where `GC.GenTransfer` intertwines `d.L.ζ, d.L.ζi, d.L.ζb, d.L.ζbi, d.L.GG, d.L.GGi` (i.e. $\mathsf G_{\rm last}^{\pm1}$).

**Verbatim `rhq.py` evidence:**
```lean
[def] Formalism.FourierDecayAlt.P.CutMP.Gauge.GC.GTRRotK  (Formalism/HermitianCurvature/HermitianCurvatureProofs/CutGCoreGTRRotCut.lean:30-47, dom=1)
    30| def GTRRotK : Prop :=
    31|   ∀ (Wp Wq : Type) [NormedAddCommGroup Wp] [InnerProductSpace ℂ Wp] [NormedAddCommGroup Wq] [InnerProductSpace ℂ Wq]
    32|     [FiniteDimensional ℂ Wp] [FiniteDimensional ℂ Wq] (P : M.Par) (Bs : B.RealPlaceData P.k P.r Wp Wq)
    33|     (X : Q.ActualOps P.k P.r Bs.z Bs.z' Bs.π Bs.π') (d : Q.NFData P (Q.Pr (Q.RadSp P.k P.r Bs.z Bs.z' Bs.π Bs.π'))),
    34|     GTHyp P Bs X d → Bs.μsec = TheSec.theSection P.k P.r Bs.z Bs.z' →
    35|     ∀ e : M.Ty P → ℂ → (Wq →L[ℂ] Wp), IsFrameB P Bs e → KapF P Bs d e → (∀ ρ (ζ ζ' : ℂ), e ρ ζ = e ρ ζ') →
    36|     ∀ (Rt : Module.End ℂ (Q.RadSp P.k P.r Bs.z Bs.z' Bs.π Bs.π')) (s : ℤ),
    ...
    44|       ∀ ρ : M.Ty P, ∃ m : ℤ, ∀ Φ : Q.RadSp P.k P.r Bs.z Bs.z' Bs.π Bs.π',
    45|         trR P Bs e (Rt Φ) ρ = fnZ P (fun w => w) * dzQ P (trR P Bs e Φ ρ) -
    46|           fnZ P (fun w => star w) * dzbQ P (trR P Bs e Φ ρ) + ((m : ℂ)) • trR P Bs e Φ ρ

[def] Formalism.FourierDecayAlt.P.CutMP.Gauge.GC.GenTransfer  (Formalism/HermitianCurvature/HermitianCurvatureProofs/CutGCoreCut.lean:46-67, dom=1)
    ...
    58|           trR P Bs e (d.L.GG.1 Φ) = MA.actA P (MA.ggA P (MA.DQ P)) (trR P Bs e Φ) ∧
    59|           trR P Bs e (d.L.GGi.1 Φ) = MA.actA P (MA.ggiA P (MA.DQ P)) (trR P Bs e Φ) ∧
```

**Repair applied:** Renamed bound tuple variables in (ii) to $(W'_p,W'_q,P',\mathcal D',X',d')$ and $e'$, explicitly stated "for every $\rho\in\mathrm{Ty}(P')$ there exists an integer $m_\rho\in\Z$ such that ... for every $\Phi\in\mathrm{RadSp}$", and replaced $\zeta^{\pm1},\bar\zeta^{\pm1},\mathsf G^{\pm1}$ with $\zeta_{\rm last}^{\pm1},\bar\zeta_{\rm last}^{\pm1},\mathsf G_{\rm last}^{\pm1}$ in (iii) and proof.

---

### 6. `res:P8.S4.R27.L15` (`Formalism.FourierDecayAlt.P.CutMP.Gauge.GC.rotation_K_invariance_holds`) — **WRONG** (repaired)

**Defects before repair (Blocker B3):**
In part (iii), the printed text described $\Phi$ merely as "formed from $J\in\mathcal F(\Omega)$ by restricting to the last level" — omitting BOTH the left-shift by $w_{\rm cell}(c)$ AND the radial weight factor $\prod_{a<\mathsf r}\abs{c_a}^{\mathsf n-2a-1}$ in `Q.resG`, without which $\operatorname{tr}^{\rm rad}_e\Phi=\operatorname{tr}_e J$ is false for $\mathsf r\ge1$. It also wrote the type-mismatched equation $C(Y)J|_{G_{\rm last}}=\sum_{a,b}v^{\rm act}(Y)_a^* t^{(\mathsf r)}_{ab}(Y)v^{\rm act}(Y)_b\Phi$ (missing $c$-dependence and weight on the LHS) rather than `GTrChain`.

**Verbatim `rhq.py` evidence:**
```lean
[def] Formalism.FourierDecayAlt.Q.resG  (Formalism/HermitianCurvature/StatementQ.lean:391-394, dom=1)
   391| def resG (k r : ℕ) (i : Fin (r + 1)) (J : Mx k r → E) : Fn k r E :=
   392|   fun c g => ((∏ a : Fin r, (if a.val < i.val then ‖c a‖ ^ (Mdim k r a - 1) else 1) : ℝ) : ℂ) •
   393|     J (wCell k r i c * g)

[def] Formalism.FourierDecayAlt.P.CutMP.Gauge.GTrChain  (Formalism/HermitianCurvature/HermitianCurvatureProofs/CutGaugeCut.lean:50-64, dom=1)
    50| def GTrChain : Prop :=
    51|   ∀ (Wp Wq : Type) [NormedAddCommGroup Wp] [InnerProductSpace ℂ Wp] [NormedAddCommGroup Wq] [InnerProductSpace ℂ Wq]
    52|     [FiniteDimensional ℂ Wp] [FiniteDimensional ℂ Wq] (P : M.Par) (Bs : B.RealPlaceData P.k P.r Wp Wq),
    53|     Q.IsPlace P Bs.z Bs.z' Bs.π Bs.π' → 2 ≤ P.k →
    54|     ∀ J ∈ Q.FFl P.k P.r Bs.z Bs.z' Bs.π Bs.π' 0 (OmB Bs),
    55|       FamR P Bs (fun c => {g | Q.wCell P.k P.r (Fin.last P.r) c * g ∈ OmB Bs}) (Q.resG P.k P.r (Fin.last P.r) J) ∧
    56|       (∀ (e : M.Ty P → ℂ → (Wq →L[ℂ] Wp)) (ρ : M.Ty P),
    57|         rawJ P Bs e J ρ = rawR P Bs.μsec e (Q.resG P.k P.r (Fin.last P.r) J) ρ) ∧
    58|       ∀ (e : M.Ty P → ℂ → (Wq →L[ℂ] Wp)) (ρ : M.Ty P) (Y : ℝ),
    59|         rawJ P Bs e (Q.CV P.k P.r (Y : ℂ) J) ρ =
    60|           ∑ a : Fin 2, ∑ b : Fin 2, rawR P Bs.μsec e
    61|             (Q.crd (Q.cmp (Q.vABs P.r (Y : ℂ) P.r) a)
    62|               (Q.QL P.k P.r Bs.z Bs.z' (Fin.last P.r) (Y : ℂ) a b
    63|                 (Q.crd (Q.cmp (Q.vAB P.r (Y : ℂ) P.r) b) (Q.resG P.k P.r (Fin.last P.r) J)))) ρ
```

**Repair applied:** Defined $w_{\rm cell}(c)$ and the weighted last-level restriction $\mathrm{res}_{\mathsf r}(J)(c,g)=(\prod_{a<\mathsf r}\abs{c_a}^{\mathsf n-2a-1})J(w_{\rm cell}(c)g)$ on $D_J(c)=\{g:w_{\rm cell}(c)g\in\Omega\}$ explicitly in `L15`(iii), stated the exact `GTrChain` identities $\operatorname{tr}^{\rm rad}_e(\mathrm{res}_{\mathsf r}(J))=\operatorname{tr}_eJ$ and $\operatorname{tr}_e(C(Y)J)=\sum_{a,b}\operatorname{tr}^{\rm rad}_e(v^{\rm act}(Y)_a^*t^{(\mathsf r)}_{ab}(Y)v^{\rm act}(Y)_b\mathrm{res}_{\mathsf r}(J))$, and aligned `L15`(iii) proof and `L2` Step 4.

---

### 7. `res:P8.S4.R27.L2` (`Formalism.FourierDecayAlt.P.CutMP.Gauge.GCore`) — **EXACT**

Statement unchanged in Pass 3; faithfully bundles `GCore` + `jdg_gauge_of_core`. (Proof Steps 2–4 updated by Referee 3 to match repaired $\mathsf G_{\rm last}$ and $\mathrm{res}_{\mathsf r}(J)$ notation.)

---

### 8. `res:P8.S4.R27.L20` (`Formalism.FourierDecayAlt.P.CutMP.capelli_minors_holds`) — **WRONG** (repaired)

**Defects before repair (Blocker B4):**
1. **Undefined objects in (ii):** $R^{\rm mod}_h(y)$ and $R^{\rm mod,\vee}_h(y)$ appeared in the statement without ever being defined anywhere in `P8_S4_d.tex` (Lean `CutJDHat.lean:16-21`: `RhM L y = L.Drb * (t21(y) * Ar(y) + t22(y) * Br(y))` and `RhvM L y = L.Dr * (t12(y) * Avr(y) + t22(y) * Bvr(y))`).
2. **Omitted complex conjugates in (i):** wrote "matrix-entry polynomials of degree $\le(\mathsf r+1)\mathsf n$" whereas `U.IsPolyDeg` (and $\Theta^\vee$, which uses $g^*$) allows polynomials in both $g_{ij}$ and $\bar g_{ij}$. Also omitted "along unit words $u,v$" in (ii).

**Verbatim `rhq.py` evidence:**
```lean
[def] Formalism.FourierDecayAlt.P.CutMP.RhM  (Formalism/HermitianCurvature/HermitianCurvatureProofs/CutJDHat.lean:16-18, dom=1)
    16| def RhM (L : R.LevelData (MA.A P (MA.DQ P)) P.r) (y : ℂ) : MA.A P (MA.DQ P) :=
    17|   L.Drb * (MA.t21 P (MA.DQ P) y * L.Ar y + MA.t22 P (MA.DQ P) y * L.Br y)

[def] Formalism.FourierDecayAlt.P.CutMP.RhvM  (Formalism/HermitianCurvature/HermitianCurvatureProofs/CutJDHat.lean:19-21, dom=1)
    19| def RhvM (L : R.LevelData (MA.A P (MA.DQ P)) P.r) (y : ℂ) : MA.A P (MA.DQ P) :=
    20|   L.Dr * (MA.t12 P (MA.DQ P) y * L.Avr y + MA.t22 P (MA.DQ P) y * L.Bvr y)

Formalism/HermitianCurvature/StatementR.lean:97-115
    97| def Tl (Y : ℂ) (l : Fin r) : Matrix (Fin 2) (Fin 2) A :=
    98|   !![algebraMap ℂ A Y + L.p l, -L.c l; L.ci l, 0]
   100| def Tvl (Y : ℂ) (l : Fin r) : Matrix (Fin 2) (Fin 2) A :=
   101|   !![algebraMap ℂ A Y - L.pb l, -L.cb l; L.cbi l, 0]
   103| def Tprod (Y : ℂ) : Matrix (Fin 2) (Fin 2) A := ((List.ofFn (L.Tl Y)).reverse).prod
   105| def Tvprod (Y : ℂ) : Matrix (Fin 2) (Fin 2) A := ((List.ofFn (L.Tvl Y)).reverse).prod
   107| def Ar (Y : ℂ) : A := L.Tprod Y 0 0
   108| def Br (Y : ℂ) : A := L.Tprod Y 1 0
   109| def Avr (Y : ℂ) : A := L.Tvprod Y 0 0
   110| def Bvr (Y : ℂ) : A := L.Tvprod Y 1 0
   112| def Dr : A := (List.ofFn L.c).prod
   113| def Drb : A := (List.ofFn L.cb).prod
```

**Repair applied:** Explicitly defined $D_{\mathsf r},D_{\rm rb}$, $(A_{\mathsf r}(y),B_{\mathsf r}(y))^\top$, $(A^\vee_{\mathsf r}(y),B^\vee_{\mathsf r}(y))^\top$, and $R^{\rm mod}_h(y),R^{\rm mod,\vee}_h(y)$ in the header of `L20`; added "and their complex conjugates $\bar g_{ij}$" in (i) and "along unit words $u,v$ of every total length $m\in\N$" in (ii).

---

### 9. `res:P8.S4.R27.L21` (`Formalism.FourierDecayAlt.P.CutMP.JA.bounded_scalar_transfer_holds`) — **WRONG** (repaired)

**Defects before repair (Blocker B5):**
Part (i) used the symbols $D,D^{-1},D^\vee,D^{-1,\vee}$ in $DD^{-1,\vee},D^\vee D^{-1}\in\mathcal B(L)$ without defining them (`D5`(d) referred only generically to "two products of the operators $D,D^{-1}$ of $L$", never defining $D^\vee,D^{-1,\vee}$).

**Verbatim `rhq.py` evidence:**
```lean
[def] Formalism.FourierDecayAlt.P.CutMP.JA.scalSet (CutJABddOp.lean:28-29)
    28| def scalSet (P : M.Par) (L : R.LevelData (MA.A P (MA.DQ P)) P.r) : Set (MA.A P (MA.DQ P)) :=
    29|   {L.ζi, L.ζbi, L.D * L.Dbi, L.Db * L.Di}

[def] Formalism.FourierDecayAlt.R.LevelData.D  (Formalism/HermitianCurvature/StatementR.lean:125-125, dom=1)
   125| def D : A := L.Dr * L.ζ
[def] Formalism.FourierDecayAlt.R.LevelData.Di  (Formalism/HermitianCurvature/StatementR.lean:126-126, dom=1)
   126| def Di : A := L.ζi * L.Dri
[def] Formalism.FourierDecayAlt.R.LevelData.Db  (Formalism/HermitianCurvature/StatementR.lean:127-127, dom=1)
   127| def Db : A := L.Drb * L.ζb
[def] Formalism.FourierDecayAlt.R.LevelData.Dbi  (Formalism/HermitianCurvature/StatementR.lean:128-128, dom=1)
   128| def Dbi : A := L.ζbi * L.Drbi
```

**Repair applied:** Explicitly defined $D:=D_{\mathsf r}\zeta$, $D^{-1}:=\zeta^{-1}D_{\mathsf r}^{-1}$, $D^\vee:=D_{\rm rb}\bar\zeta$, and $D^{-1,\vee}:=\bar\zeta^{-1}D_{\rm rb}^{-1}$ (with $D_{\mathsf r},D_{\rm rb}$ from `L20`) in `L21`(i), and specified "along unit words $u,v$ of total length $\le m$".

---

### 10. `res:P8.S4.R27.L16` (`Formalism.FourierDecayAlt.P.CutMP.jDHatOpQQ_of_opA_opR_residue_splitting`) — **WRONG** (repaired)

**Defects before repair (Blocker B6):**
1. **Undefined symbols in (i):** $R^{\rm mod}_h(y),R^{\rm mod,\vee}_h(y)$ were not linked to their definition (now in `L20`).
2. **Unquantified free variable $C_{\rm B}$ in (ii):** wrote "with cut-off coefficient bounds of parameters $(0,C_{\rm B}(\mathsf r+1))$" with $C_{\rm B}$ completely unquantified.
3. **Vague threshold in header:** wrote "with sufficiently large constant $C$" instead of an explicit existential threshold $K\ge0$ with $C\ge K$ (and $C_{\rm B}\ge K$ in (ii)), and omitted "along unit words $u,v$".

**Verbatim `rhq.py` evidence:**
```lean
[def] Formalism.FourierDecayAlt.P.CutMP.JA.BddClassOp (CutJABddOp.lean:37-50)
    37| def BddClassOp (cls : ∀ P : M.Par, R.LevelData (MA.A P (MA.DQ P)) P.r → Set (MA.A P (MA.DQ P))) : Prop :=
    38|   ∃ K : ℝ, 0 ≤ K ∧ ∀ Cc Cb : ℝ, K ≤ Cc → K ≤ Cb → ∀ (E : Type) ...

[def] Formalism.FourierDecayAlt.P.CutMP.JDOpR  (Formalism/HermitianCurvature/HermitianCurvatureProofs/CutJDHat.lean:96-114, dom=1)
    96| def JDOpR : Prop :=
    97|   ∃ K : ℝ, 0 ≤ K ∧ ∀ Cc : ℝ, K ≤ Cc → ∀ (E : Type) ...
```

**Repair applied:** Opened `L16` with "There is an absolute constant $K\ge0$ with the following properties. Let $\mathcal S$ be built with constant $C\ge K$...", cited `\cref{res:P8.S4.R27.L20}` in (i), explicitly quantified "for every real $C_{\rm B}\ge K$" in (ii), and specified "along unit words $u,v$ of total length $\le m$".

---

### 11. `res:P8.S4.R27.L4` (`Formalism.FourierDecayAlt.P.CutMP.JDecayTrQQ`) — **EXACT**

Statement unchanged in Pass 3; faithfully bundles `JDecayTrQQ` and `JAdjTrQQ`. Proof updates in (H) and (B) accurately cite `L16`, `L20`, `L21`. No repair needed.

### Remarks audited (non-numbered)
- `rem:P8.S4.R27.anconv`: exact (added `res:P8.S4.R27.L17` to the list of analytic lemmas fixing $\mathcal D$).
- `rem:P8.S4.R27.L12.ledger`: exact (converted to 1-sentence non-Ledger `[Note]` remark retaining label referenced by `P8_S4_g.tex:86`).
- `rem:P8.S4.R27.ledger`: exact (updated status remark reflecting `res:P8.S4.R27.L1`--`L21` and `res:P8.S4.R31`(A)).

---

## PROOF REVIEW

All defects below were found before Referee 3's edits and **all have been repaired in place** in `P8_S4_d.tex` (`needs_proof_repair = []`).

### Blockers (8: B1–B6 above + 2 proof blockers B7–B8)

- **B1–B6:** The 6 `WRONG` statements detailed in `## STATEMENT AUDIT` above (`L18`, `L19`, `L15`, `L20`, `L21`, `L16`). All repaired.

- **B7 (`res:P8.S4.R27.L21`(iv) proof, Steps 2–3 — circularity & false $c_2=0$ deduction):**
  Before repair, Step 2 assumed $P_\rho(\nu_0)\theta(\nu_0,\nu'_0,\iota_0)E_\tau\ne0$ ("which holds for every admissible raising step") without citing or explaining `word_nonvanishing_holds` (`TWNe`), then defined the quotient $f(\zeta)$, while Step 3 wrote "If $c_2=0$ then $S_{l'}=0$ on $L_\tau$ and $c_{l',\tau}=0$ works trivially" — a non-sequitur from Step 2 (where $f(\zeta)$ was not even defined when $c_2=0$). In Lean, `polynomial_radial_holds` (`CutJAPRAsm.lean:153-232`) proves the **un-divided** polynomial radial identity `PolyRadialS` (`(|ζ|^2 - TT)^m • P_ρ(ν_0) S_{l'}(ζ) Y_0 = q(σ(ζ)) • P_ρ(ν_0) θ(ν_0, ν'_0, ι_0) Y_0`) by projecting $P_\rho S_{l'} E_\tau = F(\zeta) E_\rho$, proving $T_1 = P_\rho\theta E_\tau = t_0 E_\rho \ne 0$ via `word_nonvanishing_holds`, deducing $c(\varphi)=1$ and $F(e^{i\varphi}\zeta)=F(\zeta)$, extracting $\mathsf G_{\rm last}^m F(\zeta)=q_0(\sigma(\zeta))$, and setting $q=t_0^{-1}q_0$; then `theta_constancy_assembly_scalar` (`CutJASSnRepThConstAsmS.lean:29-37`) handles $c_2=0$ cleanly from `PolyRadialS` because $P_\rho\theta Y_0=0$ implies $\mathsf G_{\rm last}^m P_\rho S_{l'} Y_0=0$, hence $P_\rho S_{l'} Y_0=0$.
  **Verbatim `rhq.py` evidence:**
  ```lean
  [def] Formalism.FourierDecayAlt.P.CutMP.JA.SSn.Rep.Core.TC.PolyRadialS  (Formalism/HermitianCurvature/HermitianCurvatureProofs/CutJASSnRepThConstS.lean:10-24, dom=1)
      17|     ∀ π ρ : M.Ty P, M.Up P l π ρ → ∃ (n : ℕ) (q : Polynomial ℂ), ∀ ζ ∈ Gauge.GC.Ann P,
      18|       ∀ Xf ∈ NF.Fib P.k P.r Bs.z Bs.z' Bs.μsec Bs.π Bs.π' ζ,
      19|         (Pr π (SSn.nu0 P.k P.r Bs.z Bs.z' Bs.μsec ζ)).comp Xf = Xf →
      20|         (((Complex.normSq ζ - P.TT : ℝ) : ℂ) ^ n) • (Pr ρ (SSn.nu0 P.k P.r Bs.z Bs.z' Bs.μsec ζ)).comp (S ζ Xf) =
      21|           q.eval ((Real.sqrt (Complex.normSq ζ - P.TT) : ℝ) : ℂ) • (Pr ρ (SSn.nu0 P.k P.r Bs.z Bs.z' Bs.μsec ζ)).comp
      22|             (tht P.k P.r Bs.z Bs.z' Bs.π Bs.π' Bw Bw' (SSn.nu0 P.k P.r Bs.z Bs.z' Bs.μsec ζ)
      23|               (SSn.nu0' P.k P.r Bs.z Bs.z' Bs.μsec ζ) (SSn.io0 P.k P.r Bs.z Bs.z' Bs.μsec ζ) Xf)

  [theorem] Formalism.FourierDecayAlt.P.CutMP.JA.SSn.Rep.Core.TC.theta_constancy_assembly_scalar  (Formalism/HermitianCurvature/HermitianCurvatureProofs/CutJASSnRepThConstAsmS.lean:11-95, dom=2)
      29|     by_cases hc2 : c₂ = 0
      30|     · refine ⟨0, fun ζ hζ Xf hXf hfix => ?_⟩
      31|       have hB0 := (hc ζ hζ Xf hXf hfix).2
      32|       rw [hc2, zero_mul, sq_eq_zero_iff, norm_eq_zero] at hB0
      33|       have hB0' := tc_hsVec_eq_zero hB0
      34|       have h1 := hq ζ hζ Xf hXf hfix
      35|       rw [hB0', smul_zero] at h1
      36|       rw [zero_smul]
      37|       exact (smul_eq_zero.1 h1).resolve_left (hGG ζ hζ)
  ```
  **Repair applied:** Rewrote `L21`(iv) Steps 2–3 to follow `CutJAPRAsm.lean:153-232`, `word_nonvanishing_holds`, and `CutJASSnRepThConstAsmS.lean:29-37` faithfully.

- **B8 (`res:P8.S4.R27.L16`(i) proof — wrong polynomial degree & Lagrange node count):**
  Before repair, the proof claimed "$R_0(y)$ is a polynomial of degree $\le\mathsf r$ in $y$" and interpolated at $\mathsf r+1$ nodes $\nu_j=M_b+j$ ($0\le j\le\mathsf r$). In fact $R_0(y)=D_{\rm rb}\mathsf G_{\rm last}(l_0(y)A_{\mathsf r}(y)+B_{\mathsf r}(y))$ has degree $\le\mathsf r+1$ (as $\deg A_{\mathsf r}\le\mathsf r$ and $\deg l_0=1$), and Lean uses **$\mathsf r+2$ nodes** ($0\le j\le\mathsf r+1$).
  **Verbatim `rhq.py` evidence:**
  ```lean
  [def] Formalism.FourierDecayAlt.P.CutMP.JDHatNodes  (Formalism/HermitianCurvature/HermitianCurvatureProofs/CutJDHat.lean:74-76, dom=1)
      74| def JDHatNodes : Prop :=
      75|   ∀ P : M.Par, ∃ ν : Fin (P.r + 2) → ℝ, Function.Injective ν ∧ ∀ j, RegY P (ν j)

  [theorem] Formalism.FourierDecayAlt.P.CutMP.hat_lagrange_decay_holds  (Formalism/HermitianCurvature/HermitianCurvatureProofs/CutJDHatLagrange.lean:44-48, dom=3)
      44| theorem hat_lagrange_decay_holds : JDHatLagrange := by
      45|   intro P L ν hν y
      46|   exact ⟨jdl_interp (fun s => L.R0 s) (P.r + 1) (Formalism.FourierDecayAlt.P.MAx3.G.raising_operator_polynomial P L 0) ν hν y,
      47|     jdl_interp (fun s => L.R0v s) (P.r + 1) (Formalism.FourierDecayAlt.P.MAx3.L.raising_variant_polynomial P L 0) ν hν y⟩
  ```
  **Repair applied:** Corrected the degree to $\le\mathsf r+1$ (explaining $\deg A_{\mathsf r}\le\mathsf r$, $\deg B_{\mathsf r}\le\mathsf r-1$, $\deg l_0=1$) and the node count to $\mathsf r+2$ nodes $\nu_j=M_b+j$ ($0\le j\le\mathsf r+1$).

### Majors (5: M1–M5)

- **M1 (`res:P8.S4.R27.L18` Step 3 — swapped RTT RHS):** Wrote $(Y-Y')[Q^{\rm act}(Y)_{22},Q^{\rm act}(Y')_{21}]=Q^{\rm act}(Y)_{21}Q^{\rm act}(Y')_{22}-Q^{\rm act}(Y')_{21}Q^{\rm act}(Y)_{22}$, which swaps the factors relative to `Fr.RTTEntries` (`StatementFr.lean:39`: `(u - v) • (M u i j * M v k l - M v k l * M u i j) = M u k j * M v i l - M v k j * M u i l`) and contradicts the very next displayed line. **Repaired** to $Q^{\rm act}(Y)_{22}Q^{\rm act}(Y')_{21}-Q^{\rm act}(Y')_{22}Q^{\rm act}(Y)_{21}$.
- **M2 (`res:P8.S4.R27.L18` Step 1 — inaccurate description of `Qx7.rtt_generic` & missing quantum Jacobi identity):** Described `Qx7.rtt_generic` as "inducting on levels $l=0,\dots,\mathsf r$", whereas `Qx7.rtt_generic` proves `RTTAt` directly at every level $l+1\ge1$ by lifting against radial profiles $\abs{c_l}^{2(\beta-(M_l-1)/2)}c_l^n$, pushing $C(Y)$ down by site-matrix descent, and using linear independence in $(\beta,n,c_l)$ for $Y'\ne Y+1$, with $l=0$ obtained by rank shift (`Formalism.FourierDecayAlt.P.level_transfer`); also omitted the quantum Jacobi factorization (`Formalism.FourierDecayAlt.P.algebraic_quantum_determinant`). **Repaired.**
- **M3 (`res:P8.S4.R27.L20`(i)–(ii) proof — undefined $u_C(\mathsf r,y)-1$ and unweighted $J|_{G_{\rm last}}$):** Used undefined notation $u_C(\mathsf r,y)-1$ (which equals $y+\frac{\mathsf k-2}{2}$ since `mdim k r (Fin.last r) = k + 1`) and wrote $J|_{G_{\rm last}}$ instead of $\mathrm{res}_{\mathsf r}(J)$. **Repaired.**
- **M4 (`res:P8.S4.R27.L14`(i),(ii)(3) statement & proof — `DEVIATION` above):** Missing third `B.JCont` clause (a.e. strong measurability in $q$) and domain $G$ vs $M_{\mathsf n}(\C)$. **Repaired.**
- **M5 (`res:P8.S4.R27.L19`(iii)–(iv) proof — missing pointers for $\mathrm{Nrm}_l(\rho)>0$ / RTT exchange and forward reference to `L2` Step 3):** Added brief derivations + verified pointers (`nrmFacts_statement`, `NFx4.SX.ssComm`, `shift_extra`, `Mx4.corner`) in (iii), and replaced the forward reference to Step 3 of `L2` in (iv) with the 1-line algebra-compatibility argument citing `generator_to_quadratic_form`. **Repaired.**

### Minors (3: m1–m3)

- **m1 (`res:P8.S4.R27.L17` statement & Step 1 — `DEVIATION` above):** Tightened hypotheses of (iii),(iv) and renamed single-step $\mathrm{bc}_1(c_0)\to w_0(c_0)$. **Repaired.**
- **m2 (`res:P8.S4.R27.L19` proof (i)–(iii) & `res:P8.S4.R27.L2` Steps 2–4):** Aligned $\mathsf G_{\rm last}$ and $\mathrm{res}_{\mathsf r}(J)$ notation throughout. **Repaired.**
- **m3 (`res:P8.S4.R27.L15`(iii) & `res:P8.S4.R27.L16`(i) proofs):** Expanded all abbreviated `\LeanRef{...}` pointers on repaired lines to full verified Lean names (plus replaced `D_r^{\rm inv}` with $D_{\mathsf r}^{-1}$ in `L16`(i)). **Repaired.**

---

## LEDGER REMARKS

- Ledger remarks before Pass 3: `3` (`rem:P8.S4.R27.L12.ledger`, `rem:P8.S4.R27.L2.ledger`, `rem:P8.S4.R27.L4.ledger`).
- Ledger remarks after Pass 3 (and after Referee 3): **`0`**.
- Every analytic/algebraic argument formerly in the three Ledger remarks is now written out cleanly on the page in `res:P8.S4.R27.L17`–`L21` and `res:P8.S4.R27.L14`–`L16` (using `res:P8.S4.R31`(A) from `P8_S4_g.tex` and Appendix A classical inputs `res:A.6.7`(a),(d), `res:A.6.11`, `res:A.6.12`(a), `res:A.6.15`(c), `res:A.6.24`(a)).
- Cross-reference safety check across all `paper/tex/sections/*.tex`:
  - `rem:P8.S4.R27.L12.ledger` is retained on a 1-sentence non-Ledger `[Note]` remark (referenced by `P8_S4_g.tex:86` and Appendix D `P16_S15.tex:94`).
  - `rem:P8.S4.R27.L2.ledger` and `rem:P8.S4.R27.L4.ledger` have **0** references in any body section (`P1`–`P15`); they appear only as closed rows in Appendix D (`P16_S15.tex:95-96`), recorded under `## REQUESTS TO OTHER FILES`.

---

## CHANGED OR ADDED RESULTS

Complete diff vs `before_pass3/P8_S4_d.tex` (13 items = 5 added + 8 changed; 0 deleted non-Ledger labels, 0 lost `\Origin`/`\Lean` lines):
- Added (5): `res:P8.S4.R27.L17`, `res:P8.S4.R27.L18`, `res:P8.S4.R27.L19`, `res:P8.S4.R27.L20`, `res:P8.S4.R27.L21`.
- Changed (8): `rem:P8.S4.R27.anconv`, `res:P8.S4.R27.L14`, `rem:P8.S4.R27.L12.ledger`, `res:P8.S4.R27.L15`, `res:P8.S4.R27.L2`, `res:P8.S4.R27.L16`, `res:P8.S4.R27.L4`, `rem:P8.S4.R27.ledger`.
- Audited as reported-only (unchanged vs `before_pass3`): `res:P8.S4.R27.L1`.

---

## CHANGED BY THE REFEREE

- `res:P8.S4.R27.L17` (statement (iii),(iv) and proof Step 1 & (iv))
- `res:P8.S4.R27.L14` (statement (i),(ii)(3) and proof (ii)(3))
- `res:P8.S4.R27.L18` (statement header/(i)/(ii) and proof (i) & Steps 1–5)
- `res:P8.S4.R27.L19` (statement (ii),(iii) and proof (i)–(iv))
- `res:P8.S4.R27.L15` (statement (iii) and proof (iii))
- `res:P8.S4.R27.L2` (proof Steps 2–4 notation alignment)
- `res:P8.S4.R27.L20` (statement header/(i)/(ii) and proof (i)–(ii))
- `res:P8.S4.R27.L21` (statement (i) and proof (iv) Steps 2–3)
- `res:P8.S4.R27.L16` (statement header/(i)/(ii) and proof (i))

---

## REQUESTS TO OTHER FILES

- `paper/tex/reviews/label_index.tsv` (editors): add the 5 new labels `res:P8.S4.R27.L17`, `res:P8.S4.R27.L18`, `res:P8.S4.R27.L19`, `res:P8.S4.R27.L20`, `res:P8.S4.R27.L21`.
- `paper/tex/sections/P16_S15.tex` (Appendix D, lines 94–96): remove the three closed `P8_S4_d` Ledger rows (`rem:P8.S4.R27.L12.ledger`, `rem:P8.S4.R27.L2.ledger`, `rem:P8.S4.R27.L4.ledger`); `0` open Ledger remarks remain in `P8_S4_d.tex`.
- `paper/tex/sections/P8_S4_g.tex` (line 86): optional cleanup — `res:P8.S4.R27.L14` is now completely proved in `P8_S4_d.tex` (given `res:P8.S4.R31`(A)), so the parenthetical `cf. \cref{rem:P8.S4.R27.L12.ledger}` can be dropped (the label remains safely defined on a `[Note]` remark in `P8_S4_d.tex` meanwhile); lines 514 and 717 can optionally cite `\cref{res:P8.S4.R27.L18}` directly alongside `\cref{res:P8.S4.R27.L15}`(ii)(a).
- `paper/tex/sections/P8_S4_c.tex` (`rem:P8.S4.R21.ledger`): `Formalism.FourierDecayAlt.P.normal_form_actual` is now proved in `res:P8.S4.R27.L18` of `P8_S4_d.tex`, which `P8_S4_c.tex` can cite.
