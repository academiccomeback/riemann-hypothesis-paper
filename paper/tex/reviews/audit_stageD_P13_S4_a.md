# Stage D Blind Audit Report (`P13_S4_a`)

Section file: `E:/Riemann Hypothesis/paper/tex/sections/P13_S4_a.tex`
Prior audit: `E:/Riemann Hypothesis/paper/tex/reviews/audit_W2D12_a.md` (rows #16, #17, #18 previously `NOT CHECKED`)
Blind Lean notes (written before reading `P13_S4_a.tex` or `audit_W2D12_a.md`): `E:/Riemann Hypothesis/paper/tex/build/scratch_stageD_P13_S4_a/blind_lean_notes.md`
Build: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P13_S4_a.tex" --name P13_S4_a_stD` — OK (31 pp., 0 undefined control sequences, 0 multiply defined labels, 0 `"Missing character:"` lines, 0 overfull boxes > 10pt, max 2pt).

Totals: 3 results checked, 0 `NOT CHECKED`; 1 `EXACT`, 2 `DEVIATION`, 0 `WRONG` (verdicts describe the printed text BEFORE Stage D repairs); 2 statements revised (`res:P13.S4.R15.L18`, `res:P13.S4.R15.L19`), plus matching clarifications in `ss:P13S4R15-data` and `res:P13.S4.R15.Rem` and proof citation in `res:P13.S4.R15`.

---

## Verbatim `rhq.py` Output (Targets and Key Structures)

### Target 1: `Formalism.MainNotions.Gaps.EtaleWeightGaps.deepC`
```lean
[theorem] Formalism.MainNotions.Gaps.EtaleWeightGaps.deepC  (Formalism/SharpRestriction/GenusPolyhedralBounds/RelativeIndexClassSets/TheoremZeroSplitOfLocal.lean:13-43, dom=88)
    13| theorem deepC (large₂ : SizeData₂ D) (X : PJ D B P j) {ka wL wF : WeightFamilies.Wt D j}
    14|     (G : GlobalFamilyData X ka wL wF) (S : Scal B) (T nP nW : ℕ) (h0 CK C1 A1 Gc Prw CG AG p Pd : ℝ)
    15|     (hC : SetC large₂ X CK C1 A1 ka wL wF T nP nW h0)
    16|     (tW : G.TiedW S Gc Prw) (tZ : G.TiedZ S T Gc) (dH : DeepHerm X ka) (dS : DeepSubMul X) (dL : DeepLogD X ka Pd)
    17|     (pG : PageGd X ka large₂ CG AG Pd) (hG0 : 0 ≤ Gc) (hP0 : 0 ≤ Prw)
    18|     (hlat : Submodule.IsLattice B.KO (B.Mlat j ka))
    19|     (hLAM : ∀ F : B.Cusp j ka, F ∈ B.Mlat j ka → F ≠ 0 → -(p * ka.size) ≤ WeightFamilies.meanLogSup B F)
    20|     (hS2 : ∀ (F : B.Cusp j ka) (σ : B.KO →+* ℂ), B.supN j ka σ F ^ 2 ≤
    21|       Real.exp (WeightFamilies.PPv D large₂ CG AG * (1 + Real.log ka.size)) * B.l2NormAlt j ka σ F ^ 2) :
    22|     Summable (fun la => (SizeBoundsAlt.gaussC (B.Mlat j ka) G.zc la : ℝ) * X.lN la) ∧
    23|       ∑' la, (SizeBoundsAlt.gaussC (B.Mlat j ka) G.zc la : ℝ) * X.lN la ≤
    24|         G.rz * ((2 * Gc + Prw + p + 3 / 2 * (Pd + PO D large₂)) * ka.size) := by
    25|   obtain ⟨hk, -, -, -, -, -, -, -, -, -, -, -, -, hV, hIL, hIF, -, -, hD, -, -, h40, -, -, hO, -⟩ := hC
    26|   obtain ⟨-, hwM, hrw, hmx, hmxm⟩ := tW
    27|   obtain ⟨hz0, hz, hWd⟩ := tZ
    28|   obtain ⟨dd, Hm, hconj⟩ := dH
    29|   have hwt := SizeBoundsAlt.hwt_of X ka wL wF T nP nW hIF hIL.1 (hk.trans hV) hD
    30|   obtain ⟨z', hz1, hz2⟩ := SizeBoundsAlt.exists_zFam X ka wL (X.wF0 wL wF) (a0 D j T) hwt G.w hwM G.th0 (fun k => (hz0 k).2.1)
    31|     G.alz (fun k => (hz0 k).2.2.2)
    32|   have hzM : ∀ k β, G.zc k β ∈ B.Mlat j ka := by
    33|     intro k β
    34|     have : G.zc k β = z' k β := X.inc_inj ka ((hz k β).trans (hz1 k β).symm)
    35|     rw [this]; exact hz2 k β
    36|   exact deepPacketP large₂ X ka wL (X.wF0 wL wF) (a0 D j T) hwt G.w G.th0 G.alz (fun k => (hz0 k).2.2.2) G.zc hz _
    37|     (fun la => SizeBoundsAlt.gaussC_nonneg _ G.zc la) (SizeBoundsAlt.gaussC_gaussLe hzM) hWd Hm
    38|     (fun Ctr hC => SizeBoundsAlt.trans_of_minima _root_.transference_successive_minima _ hlat.span_eq_top Hm hconj Ctr hC)
    39|     dS p hLAM Gc Prw Pd
    40|     (fun σ F => (hS2 F σ).trans (mul_le_mul_of_nonneg_right (Real.exp_le_exp.mpr pG) (sq_nonneg _)))
    41|     hG0 hP0 G.mx (fun σ k => (Real.le_exp_log _).trans (Real.exp_le_exp.mpr (hmx σ k))) hmxm
    42|     (fun k => (hz0 k).2.2.1) (vanishingOrder_le_weight_size ka T nP nW (hk.trans hV) (lt_of_lt_of_le (by norm_num) h40)) hrw dL hO
```

### Target 2: `Formalism.MainNotions.Gaps.EtaleWeightGaps.rLa_tsum_le_comb` (and `sumGC4`)
```lean
[theorem] Formalism.MainNotions.Gaps.EtaleWeightGaps.rLa_tsum_le_comb  (Formalism/SharpRestriction/GenusPolyhedralBounds/RelativeIndexClassSets/TheoremZeroSplitOfLocal.lean:69-95, dom=111)
    69| theorem rLa_tsum_le_comb (large₂ : SizeData₂ D) (X : Prov D B P) (K : KAdm) (H : KHyp) (Ch Ah Cq Aq C2 A2 CR CT : ℝ)
    70|     (h1 : 1 ≤ j) (h2 : j ≤ D.R.m) (S : Scal B) {ka wL wF : WeightFamilies.Wt D j}
    71|     (T nP nW : ℕ) (h0 : ℝ) (nus : HeightOneSpectrum (𝓞 B.KO) → ℝ)
    72|     (hH : HypC large₂ (X j h1 h2) H C2 A2 CR 0 CT S ka wL wF T nP nW h0 nus)
    73|     (lA : LatAt B j ka) (sA : SupBoundByL2AtWeight large₂ B j ka K.CG K.AG) (mA : LAMwAt large₂ B j ka K.CL K.AL)
    74|     (qA : j < D.R.m → QAt large₂ B j ka K.CRm H.CK Ch Ah Cq Aq T (cc D large₂ C2 A2 CR wL))
    75|     (G : GlobalFamilyData (X j h1 h2) ka wL wF) (Gc PH Prw Pet Pd : ℝ)
    76|     (tW : G.TiedW S Gc Prw) (tZ : G.TiedZ S T Gc) (tQ : G.TiedQ large₂ S K.CRm T (cc D large₂ C2 A2 CR wL) Ch Ah)
    77|     (dH : DeepHerm (X j h1 h2) ka) (dS : DeepSubMul (X j h1 h2)) (dL : DeepLogD (X j h1 h2) ka Pd)
    78|     (pG : PageGd (X j h1 h2) ka large₂ K.CG K.AG Pd)
    79|     (hP : PolyDom (j := j) D B large₂ K H C2 A2 CR Ch Ah Cq Aq Gc PH Prw Pet Pd ka)
    80|     (Qf : ∀ la, LocalPointData G la) (hHt : Heights Qf Gc PH Prw Pet) :
    81|     Summable (fun la => rLa (Qf la) K.CRm T (cc D large₂ C2 A2 CR wL) * (X j h1 h2).lN la) ∧
    82|     ∑' la, rLa (Qf la) K.CRm T (cc D large₂ C2 A2 CR wL) * (X j h1 h2).lN la ≤
    83|       (Nat.choose (T - 1) (WeightFamilies.dimY D j) : ℝ) * ((∑' la, ((Qf la).Ila.toNat : ℝ) * (X j h1 h2).lN la) +
    84|         (if j < D.R.m then (T : ℝ) * (max 0 (cc D large₂ C2 A2 CR wL) / (2 * (G.iet : ℝ))) *
    85|           ∑' la, (Qf la).Net * (X j h1 h2).lN la else 0)) +
    86|       G.rz * ((2 * Gc + Prw + WeightFamilies.PP0v D large₂ K.CL K.AL * (1 + Real.log ka.size) + 3 / 2 * (Pd + PO D large₂)) * ka.size) +
    87|       2 * (G.rq : ℝ) * WeightFamilies.PPv D large₂ Cq Aq * ka.size := by
    88|   obtain ⟨hCs, hCb⟩ := deepC large₂ (X j h1 h2) G S T nP nW h0 H.CK H.C1 H.A1 Gc Prw K.CG K.AG
    89|     (WeightFamilies.PP0v D large₂ K.CL K.AL * (1 + Real.log ka.size)) Pd hH.2.1 tW tZ dH dS dL pG hP.2.2.1 hP.2.2.2.1 lA mA sA
    90|   obtain ⟨hQs, hQb⟩ := quotC qA hH G tQ hP
    91|   obtain ⟨hs, he⟩ := rLa_tsum_split Qf K.CRm T (cc D large₂ C2 A2 CR wL) hHt.2.1 (fun hj => (hHt.2.2.2 hj).1) hCs hQs
    92|   refine ⟨hs, ?_⟩
    93|   rw [he]
    94|   linarith
```
```lean
[theorem] Formalism.MainNotions.Gaps.EtaleWeightGaps.sumGC4  (Formalism/SharpRestriction/GenusPolyhedralBounds/RelativeIndexClassSets/LiftIndexPowFourLeDegree.lean:405-423, dom=3)
   405| theorem sumGC4 (large₂ : SizeData₂ D) (X : PJ D B P j) (h1 : 1 ≤ j) (K : KAdm) (H : KHyp) (Ch Ah Cq Aq C2 A2 CR CT : ℝ)
   406|     (S : Scal B) {ka wL wF : WeightFamilies.Wt D j} (T nP nW : ℕ) (h0 : ℝ) (nus : HeightOneSpectrum (𝓞 B.KO) → ℝ)
   407|     (hH : HypC large₂ X H C2 A2 CR 0 CT S ka wL wF T nP nW h0 nus)
   408|     (G : GlobalFamilyData X ka wL wF) (Gc PH Prw Pet Pd : ℝ)
   409|     (hth' : G.TiedTh S Gc) (hlogd : DeepLogD X ka Pd)
   410|     (hRδ : ShareRd (D := D) (j := j) T G.del (X.rk ka (B.Mlat j ka)))
   411|     (hSh1 : ShareRhoT (D := D) (j := j) T G.rz G.rq (X.rk ka (B.Mlat j ka)))
   412|     (hSh2 : ShareRhoP (D := D) (j := j) T G.rq (X.rk ka (B.Mlat j ka)))
   413|     (hP : PolyDom4 (j := j) D B large₂ K H C2 A2 CR Ch Ah Cq Aq Gc PH Prw Pet Pd ka)
   414|     (Qf : ∀ la, LocalPointData G la) (hHt : Heights Qf Gc PH Prw Pet) :
   415|     (Nat.choose (T - 1) (WeightFamilies.dimY D j) : ℝ) * ((∑' la, ((Qf la).Ila.toNat : ℝ) * X.lN la) +
   416|         (if j < D.R.m then (T : ℝ) * (max 0 (cc D large₂ C2 A2 CR wL) / (2 * (G.iet : ℝ))) *
   417|           ∑' la, (Qf la).Net * X.lN la else 0)) +
   418|       G.rz * ((2 * Gc + Prw + WeightFamilies.PP0v D large₂ K.CL K.AL * (1 + Real.log ka.size) + 3 / 2 * (Pd + PO D large₂)) * ka.size) +
   419|       2 * (G.rq : ℝ) * WeightFamilies.PPv D large₂ Cq Aq * ka.size ≤
   420|       X.rk ka (B.Mlat j ka) * D.R.f * D.R.m * large₂.sc.b * large₂.de2 :=
   421|   sumGP4 large₂ X h1 K H Ch Ah Cq Aq C2 A2 CR T nP nW h0 hH.1 hH.2.1 hH.2.2.2.2.2.1 hH.2.2.2.2.2.2.1 G Gc PH Prw Pet Pd
   422|     (fun i => (hth' i).2) hlogd hRδ hSh1 hSh2 hP Qf hHt
```

### Target 3: `Formalism.MainNotions.Gaps.EtaleWeightGaps.theorem_zero_of_refined_inputs` and `Conclusion1OfComb4`
```lean
[theorem] Formalism.MainNotions.Gaps.EtaleWeightGaps.theorem_zero_of_refined_inputs  (Formalism/SharpRestriction/GenusPolyhedralBounds/RelativeIndexClassSets/TheoremZeroOfRefinedInputs.lean:8-32, dom=9)
     8| theorem theorem_zero_of_refined_inputs {D : D7} {B : Formalism.MainNotions.WeightFamilies.Prov D} {P : Formalism.MainNotions.ModuliIntegralCharts.Prov D} : Conclusion1OfComb4 (D := D) (B := B) (P := P) := by
     9|   intro large₂ X K H Ch Ah Cq Aq C2 A2 CR CT j h1 h2 S ka wL wF T nP nW h0 nus hH lA sA mA qA _ _ _ G Gc PH Prw Pet Pd
    10|     tW tTh tZ tQ _ dH dS dL pG sRd sRho sRhoP hP iZ iM hQf hDm hM
    11|   by_cases hj : j < D.R.m
    12|   · obtain ⟨Qf, iB, iC, iT, iLf, hB, hHt⟩ := hQf hj
    13|     obtain ⟨hs, hb⟩ := rLa_tsum_le_comb large₂ X K H Ch Ah Cq Aq C2 A2 CR CT h1 h2 S T nP nW h0 nus hH lA sA mA qA G Gc PH Prw
    14|       Pet Pd tW tZ tQ dH dS dL (pageGd4_iff.mp pG) (polyDom4_iff.mp hP) Qf hHt
    15|     have hsum := hb.trans (sumGC4 large₂ (X j h1 h2) h1 K H Ch Ah Cq Aq C2 A2 CR CT S T nP nW h0 nus hH G Gc PH Prw Pet Pd
    16|       tTh dL sRd sRho sRhoP hP Qf hHt)
    17|     refine concl_of_nat (X j h1 h2) S ka wL wF T nus _ (fun la => rLa (Qf la) K.CRm T (cc D large₂ C2 A2 CR wL))
    18|       hH.2.2.2.1.1 (fun la => rLa_nonneg_comb4 hB la _ _ _) hs hsum (fun la e he V' hV => ?_)
    19| 
    20|     have hw : ∀ k, G.w k ∈ (X j h1 h2).WWc S.sW wL := fun k => tW.1 ▸ Submodule.subset_span ⟨k, rfl⟩
    21|     have hH2 : H2 (X j h1 h2) S ka wL wF := hH.2.2.2.2.1
    22|     have hth'M : ∀ i, G.th' i ∈ B.Mlat j wF := fun i => hH2.2.1 (tTh i).1
    23|     have hOk : (Qf la).Ok S K.CRm T (cc D large₂ C2 A2 CR wL) := ⟨iB la, iC la, iT la, iZ la, iM la⟩
    24|     obtain ⟨-, -, -, -, -, -, -, -, -, -, -, -, -, -, -, -, -, hT0, hDT, -⟩ := hH.2.1
    25|     exact localBound G la (Qf la) S K.CRm _ e (nus la) (ka_eq_addL_of_setC hH.2.1) lA (theta_le_msup_of_hypC _ S hH)
    26|       (span_Thc_of_hypC hH).2.2 hT0 hDT hw tW.2.1 (fun i => (tTh i).1) hth'M (fun k => (tZ.1 k).1)
    27|       (fun k => (tZ.1 k).2.1) (fun k => (tZ.1 k).2.2.2) tZ.2.1 tZ.2.2 tQ.2.1 tQ.2.2.1 (iB la) (iC la) (iT la) (iM la)
    28|       (vEt_nonneg_comb4 hB la) (nu_le_comb4 hj hB la (iT la)) he
    29|       (lenBase_all j _ ka wL wF G la (Qf la) S K.CRm T _ hOk hth'M hw (hHt.1 la))
    30|       (lenPoleL_all j _ ka wL wF G la (Qf la) S K.CRm T e _ hOk (iLf la tW (iC la) (iT la)) hw) V' hV
    31|   · exact hM (not_lt.1 hj) (hDm (not_lt.1 hj))
```
```lean
[def] Formalism.MainNotions.Gaps.EtaleWeightGaps.Conclusion1OfComb4  (Formalism/SharpRestriction/GenusPolyhedralBounds/RelativeIndexClassSets/CombBound4Of.lean:74-99, dom=1)
    74| def Conclusion1OfComb4 : Prop :=
    75|   ∀ (large₂ : SizeData₂ D) (X : Prov D B P) (K : KAdm) (H : KHyp) (Ch Ah Cq Aq C2 A2 CR CT : ℝ),
    76|     ∀ j (h1 : 1 ≤ j) (h2 : j ≤ D.R.m) (S : Scal B) (ka wL wF : WeightFamilies.Wt D j) (T nP nW : ℕ) (h0 : ℝ)
    77|       (nus : HeightOneSpectrum (𝓞 B.KO) → ℝ),
    78|     HypC large₂ (X j h1 h2) H C2 A2 CR 0 CT S ka wL wF T nP nW h0 nus →
    79|     LatAt B j ka → SupBoundByL2AtWeight large₂ B j ka K.CG K.AG → LAMwAt large₂ B j ka K.CL K.AL →
    80|     (j < D.R.m → QAt large₂ B j ka K.CRm H.CK Ch Ah Cq Aq T (cc D large₂ C2 A2 CR wL)) →
    81|     TieC K H Ch Ah Cq Aq C2 A2 CR → PageAt large₂ C2 A2 → PageSupp D large₂ B C2 A2 nW S wL →
    82|     ∀ (G : GlobalFamilyData (X j h1 h2) ka wL wF) (Gc PH Prw Pet Pd : ℝ),
    83|     G.TiedW S Gc Prw → G.TiedTh S Gc → G.TiedZ S T Gc →
    84|     G.TiedQ large₂ S K.CRm T (cc D large₂ C2 A2 CR wL) Ch Ah → G.TiedEt large₂ K.Cf K.Af →
    85|     DeepHerm (X j h1 h2) ka → DeepSubMul (X j h1 h2) → DeepLogD (X j h1 h2) ka Pd →
    86|     PageGd4 (X j h1 h2) ka large₂ K.CG K.AG Pd →
    87|     ShareRd (D := D) (j := j) T G.del ((X j h1 h2).rk ka (B.Mlat j ka)) →
    88|     ShareRhoT (D := D) (j := j) T G.rz G.rq ((X j h1 h2).rk ka (B.Mlat j ka)) →
    89|     ShareRhoP (D := D) (j := j) T G.rq ((X j h1 h2).rk ka (B.Mlat j ka)) →
    90|     PolyDom4 (j := j) D B large₂ K H C2 A2 CR Ch Ah Cq Aq Gc PH Prw Pet Pd ka →
    91|     (∀ la, InContainZ G la S T) → (∀ la, InContainM G la K.CRm T (cc D large₂ C2 A2 CR wL)) →
    92|     (j < D.R.m → ∃ Qf : ∀ la, LocalPointData G la,
    93|       (∀ la, InBasis G la) ∧ (∀ la, (Qf la).InCurve) ∧ (∀ la, (Qf la).InTie S) ∧ (∀ la, (Qf la).InLiftC S Gc Prw T) ∧
    94|       CombBound4 G Qf S (cc D large₂ C2 A2 CR wL) nus ∧ Heights Qf Gc PH Prw Pet) →
    95|     (D.R.m ≤ j → DepthAtM (X j h1 h2) S wL nus) →
    96|     ConclAtM large₂ (X j h1 h2) S ka wL wF T nus →
    97|     Concl (X j h1 h2) S ka wL wF T nus
    98|       ((X j h1 h2).rk ka (B.Mlat j ka) * D.R.f * D.R.m * large₂.sc.b * large₂.de2)
```

*(Full verbatim `rhq.py` source of all unfolded structures and predicates — `GlobalFamilyData`, `TiedW/Th/Z/Q/Et`, `DeepHerm/SubMul/LogD`, `PageGd/4`, `SizeBoundsAlt.Herm/Conj/SubMul/zPoly/detPoly/gaussC`, `HypC`, `ParA`, `SetC`, `ScalB`, `WeightedPrimeSumBoundAlt`, `H2/H3/H4`, `TieC`, `PageAt`, `PageSupp`, `LatAt`, `SupBoundByL2AtWeight`, `LAMwAt`, `QAt`, `ShareRd/RhoT/RhoP`, `PolyDom/4`, `LocalPointData`, `InBasis`, `InCurve`, `InTie`, `InLift/InLiftC`, `InContainZ/M`, `CombBound4`, `Heights`, `rLa`, `DepthAtM`, `ConclAtM`, `Concl` — is preserved in `E:/Riemann Hypothesis/paper/tex/build/scratch_stageD_P13_S4_a/blind_lean_notes.md`.)*

---

## STATEMENT AUDIT

| # | Result | First Lean root | Verdict (before repair) | What differed (field-by-field) | Repair applied |
|---|---|---|---|---|---|
| 1 | `res:P13.S4.R15.L18` | `Formalism.MainNotions.Gaps.EtaleWeightGaps.deepC` | **DEVIATION** | (1) `deepC` takes an arbitrary real $p\in\R$ in `hLAM` (`-(p * ka.size) ≤ meanLogSup B F`), whereas printed `L18` restricted $p_\ast$ to the specialized form $P_0(C_L, A_L)(1+\log\abs\kappa)$ via `(Z2) (for some C_L, A_L, P_d)`. (2) `deepC` quantifies over arbitrary $j\in\N$ (no $1\le j<m$ restriction), whereas printed `L18` stood under the section's $1\le j<m$ convention and was omitted from the list of $j<m$-independent lemmas in `res:P13.S4.R15.Rem`. All other differences (`SetC`/`TiedW`/`TiedZ` unused clauses dropped; `hS2` + `PageGd` combined into $\norm F_\sigma^2\le e^{P_d}\norm F_{2,\sigma}^2$; $\log\norm{w_l}_\sigma\le\mathrm{mx}_\sigma$ relaxed to $\norm{w_l}_\sigma\le e^{\mathrm{mx}_\sigma}$ via `Real.le_exp_log`; `DeepLogD` = $P_d\ge0\wedge\mathsf d_\kappa\le e^{P_d}$; `log N ≤ Prw(|κ_L|-1)` $\iff N\le e^{P_{rw}(\abs{\kappa_L}-1)}$ given $P_{rw}\ge0$) are faithful weakenings matching `deepPacketP`. | Generalized `res:P13.S4.R15.L18` to arbitrary $j\in\N$ (with $\max(m-j,0)$ in place of $m-j$ in $\mathfrak d$ and $\abs{\mathsf w}$) and arbitrary real $p_\ast\in\R$; added `res:P13.S4.R15.L18` to `res:P13.S4.R15.Rem`. |
| 2 | `res:P13.S4.R15.L19` | `Formalism.MainNotions.Gaps.EtaleWeightGaps.rLa_tsum_le_comb` | **DEVIATION** | (1) Both `rLa_tsum_le_comb` and `sumGC4` hold for all $1\le j\le m$ (with the $\mathcal N_\lambda$-term replaced by $0$ and $\rho_q=\mathfrak q_\lambda=0$ at $j=m$, via `rho_eq_zero_of_ge`, `rhoP_eq_zero_of_rho`, `lenQ_tsum_of_ge`), whereas printed `L19` restricted to $1\le j<m$. (2) Bundling all of `(I)`–`(VI)` of Theorem 0 imported extraneous hypotheses absent from both `rLa_tsum_le_comb` and `sumGC4`: `(LB)`, `(LL)`, `(LZ)`, `(LM)`, `(V)` (`CombBound4`, $\vartheta_\lambda\ge0$, $v_{y_{\mathfrak z}}(\iota\,\mathrm{et})\ge0$), $\Theta$-inclusions and spanning of $\Theta^c_\kappa$, and $i_{\mathrm{et}}\ge1$ (`G.TiedEt` is not assumed in `rLa_tsum_le_comb` or `sumGC4`; Lean uses $y/0=0$). (3) The first inequality (`rLa_tsum_le_comb`) does not use `TiedTh`, `(Z5)`, the height upper bounds of `(Z3)` (only unconditional convergence), `(Z6)` beyond $\mathsf T_0\le\abs\kappa$, or `(Z7)` beyond $G_c,P_{rw}\ge0$; those enter only for the second inequality (`sumGC4`). | Restated `res:P13.S4.R15.L19` for all $1\le j\le m$ in two parts `(a)` (`rLa_tsum_le_comb`) and `(b)` (`sumGC4`), dropping all extraneous hypotheses, explicitly noting the $y/0:=0$ convention for $i_{\mathrm{et}}=0$, the $j=m$ specialization ($\mathbf 1_{j<m}$, $\rho_q=\mathfrak q_\lambda=0$), and that `(LC)`, `(LT)` when $j<m$ are assumed only so $\mathcal N_\lambda,\mathfrak r_\lambda$ are well-defined without totality conventions. Added matching sentence after \eqref{eq:P13S4R15-r} and updated `res:P13.S4.R15.Rem`. |
| 3 | `res:P13.S4.R15` | `Formalism.MainNotions.Gaps.EtaleWeightGaps.theorem_zero_of_refined_inputs` | **EXACT** | Full field-by-field unfolding of `Conclusion1OfComb4` (`HypC`, `ParA`, `SetC`, `ScalB`, `WeightedPrimeSumBoundAlt`, `H2`, `H3`, `H4`, `LatAt`, `SupBoundByL2AtWeight`, `LAMwAt`, `QAt`, `TieC`, `PageAt`, `PageSupp`, `TiedW/Th/Z/Q/Et`, `DeepHerm/SubMul/LogD`, `PageGd4`, `ShareRd/RhoT/RhoP`, `PolyDom4`, `InContainZ/M`, `InBasis`, `InCurve`, `InTie`, `InLiftC`, `CombBound4`, `Heights`, `DepthAtM`, `ConclAtM`, `Concl`) confirms: for $1\le j<m$, every clause of `(I)`–`(VI)` and `(Z1)`–`(Z7)` is a literal clause or proved consequence of `Conclusion1OfComb4` (with `TiedEt` supplying $i_{\mathrm{et}}\ge1$, `ShareRhoT` matching $\rho_z\le\rho_q+22\mathfrak d^2\mathsf d_\kappa/\mathsf T$, `QAt` + `TiedQ` + `quotC` giving `(Z4)`, and `InLiftC` + `TiedW`/`InCurve`/`InTie` giving `(LL)`), the conclusion implies `Concl` (with exact witness `rLa` and `Θ_λ∩V'⊆M_λ∩V'`), the parenthetical for $j=m$ matches `DepthAtM` + `ConclAtM` $\implies$ `Concl` verbatim, and `res:P13.S4.R15.Ledger` records every omitted/collapsed clause accurately. | No statement change needed; updated proof citation on line 631 to `\cref{res:P13.S4.R15.L19}~(a)--(b)`. |

---

## PROOF CHECK

1. **`res:P13.S4.R15.L18` (`deepC`)**: Checked all 6 steps of the proof (lines 520–556):
   - $\rho=0$ handled explicitly; for $\rho\ge1$, $\theta^0_{k'}\ne0$ and $\mathsf d_\kappa\ge1$, and $z_{k',\beta}\in S^\circ_\kappa$ by multiplicativity and \eqref{eq:P13S4R15-integral}.
   - Step 1: AM–GM + `(Z2)` yields $\sum_\sigma\norm F_{2,\sigma}^2\ge\mathsf r_0^2$ with $\mathsf r_0=\sqrt n\,e^{-p_\ast\abs\kappa-P_d/2}$ for arbitrary $p_\ast\in\R$ (no sign assumption on $p_\ast$).
   - Step 2: real span $\mathcal V_0$ of $\mathsf e(S^\circ_\kappa)$ has dimension $s\le\mathsf d_\kappa n$; Banaszczyk transference (\cref{res:A.3.10}, `transference_successive_minima`) gives dual basis $\mathbf y_1,\dots,\mathbf y_s$ with $\abs{\mathbf y_{j'}}\le C_{\rm tr}/\mathsf r_0$; trace duality gives $\phi_{j'}\colon S_\kappa\to\mathsf K$ with $\phi_{j'}(S^\circ_\kappa)\subseteq\mathfrak D^{-1}$; the conjugation rule of `(Z2)` extends by $\R$-linearity to $\mathcal V_0$ and Artin linear independence of embeddings gives $\sigma(\phi_{j'}(F))=\langle\mathbf y_{j',\sigma},\mathsf e_\sigma(F)\rangle$; spanning of the dual follows from $\mathsf e(S_\kappa)\subseteq\mathcal V_0$ and definiteness of the $L^2$ norms.
   - Steps 3–5: multilinearity minor, different clearing by $\pi_\lambda$, product formula (\cref{res:A.4.19}~(a), \cref{res:A.4.20}~(a)), Hadamard's inequality (\cref{res:A.3.6}~(a)), and $\ell^1$ expansion of $z_{k',\beta}$ (including the $N=0,\mathsf T_0=0$ corner via $0^0=1$).
   - Step 6: limit $C_{\rm tr}\downarrow\mathsf d_\kappa n$, $\log\mathsf d_\kappa\le P_d$, $\tfrac12\log n\le\tfrac12 P_O$, $n^{-1}\log\abs{d_{\mathsf K}}\le P_O$, $\abs\kappa=\abs{\kappa_0}+\mathsf T_0(\abs{\kappa_L}-1)$ (valid for all $j\in\N$ with $\max(m-j,0)$), $\mathsf T_0\le\abs\kappa$, $G_c,P_{rw},P_d,P_O\ge0$ ($P_O\ge\log n\ge0$), and $\abs\kappa\ge1$. Fully airtight.

2. **`res:P13.S4.R15.L19` (`rLa_tsum_le_comb` + `sumGC4`)**:
   - Repaired proof of `(a)` avoids calling `res:P13.S4.R15.L14` (which required $v_{y_{\mathfrak z}}(\iota\,\mathrm{et})\ge0$ and $i_{\mathrm{et}}\ge1$): applies `res:P13.S4.R15.L18` for $\Sigma_{\mathfrak g}$, `res:P13.S4.R15.L9` + `(Z4)` (finite-support sum, valid without assuming $\mathsf n\ge0$) for $j<m$ or $\rho_q=\mathfrak q_\lambda=0$ for $j=m$, and linearity of unconditionally convergent series over finite places (matching `rLa_tsum_split`).
   - Repaired proof of `(b)` checked line-by-line for all $1\le j\le m$ and $i_{\mathrm{et}}\ge0$: $q_\star\ge2$, $\rd_E\ge2fm\ge1$, $C_R\ge0$, $P_2\ge87.5\ge87$, $c_\ast\ge0$, $c'_\ast=c_\ast$, $D_1\ge0$, $\mathsf R\ge1$, $\delta'\log\delta'\le\delta' P_d$, $2\mathsf R\Sigma_I$ and $2\mathsf R\Sigma_{\mathcal N}$ bounds (with $\Sigma_{\mathcal N}=0\le\text{RHS}$ when $j=m$ or $i_{\mathrm{et}}=0$), elementary polynomial inequalities $2\mathfrak d+3\le(\mathfrak d+4)(\mathfrak d+1)$ and $\tfrac43\mathfrak d^2+9\mathfrak d+3\le3(\mathfrak d+4)(\mathfrak d+1)$, $(\mathfrak d+4)(\mathfrak d+1)\le10\mathfrak d^2$ ($\mathfrak d=f\binom r2\ge1$ for all $1\le j\le m$), $19fr^2\le P_O\le\tfrac23 D_1\implies 28fr^2\le P_2$, $5G_cfr^2+P_d\le P_2^2/280+P_2\le P_2^3$, $60G_c+180P_H+44D_1+44P_q^+\le P_2^2\mathfrak d$ (both $P_q\ge0$ and $P_q<0$), and the final three-term sum $\le\tfrac34\mathsf d fmb\delta_2\le\mathsf d fmb\delta_2$. Fully airtight.

3. **`res:P13.S4.R15` (`theorem_zero_of_refined_inputs`)**: Checked all four paragraphs of the proof (lines 624–633): $\Theta\subseteq\mathscr M$ (hence $\Theta_\lambda\cap V'\subseteq\mathscr M_\lambda\cap V'$), local bound via `L11`, `L12`, `L13` with $\mathsf e\ge0$ from $\mathsf T\ge1,\vartheta_\lambda\ge0$ (matching `concl_of_nat` + `localBound`), global sum via `L14` and `L19` `(a)–(b)`, and $j=m$ modus ponens. Fully airtight.

---

## CHANGED OR ADDED RESULTS

- **Changed:** `res:P13.S4.R15.L18` (generalized to arbitrary $j\in\N$ and arbitrary $p_\ast\in\R$ matching `deepC`).
- **Changed:** `res:P13.S4.R15.L19` (extended to all $1\le j\le m$, split into `(a)` matching `rLa_tsum_le_comb` and `(b)` matching `sumGC4`, removed extraneous hypotheses `(LB)`, `(LL)`, `(LZ)`, `(LM)`, `(V)`, $\Theta$-inclusions, and $i_{\mathrm{et}}\ge1$, updated proof accordingly).
- **Updated supporting prose:** `ss:P13S4R15-data` (totality convention $y/0:=0$ when $i_{\mathrm{et}}=0$ and $j=m$ formula for $\mathfrak r_\lambda$ right after \eqref{eq:P13S4R15-r}), `res:P13.S4.R15` proof line 631 (updated cross-reference to `\cref{res:P13.S4.R15.L19}~(a)--(b)`), and `res:P13.S4.R15.Rem` (included `res:P13.S4.R15.L18` and noted `res:P13.S4.R15.L19` holds for $1\le j\le m$).
- **Added:** 0 new results.
