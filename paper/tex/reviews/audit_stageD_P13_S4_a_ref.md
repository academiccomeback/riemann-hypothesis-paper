# Stage D Independent Rule 6 Blind Referee Report (`P13_S4_a`)

- **Section file:** `E:/Riemann Hypothesis/paper/tex/sections/P13_S4_a.tex`
- **Prior Stage D audit:** `E:/Riemann Hypothesis/paper/tex/reviews/audit_stageD_P13_S4_a.md`
- **Blind Lean notes (written strictly BEFORE reading `audit_stageD_P13_S4_a.md`, `P13_S4_a.tex`, or `P13_S4_a.evidence.md`):** `E:/Riemann Hypothesis/paper/tex/build/scratch_ref_stageD_P13_S4_a/blind_lean_notes.md`
- **Build:** `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P13_S4_a.tex" --name P13_S4_a_stDref` — OK (31 pp., 0 undefined control sequences, 0 multiply defined labels, 0 `"Missing character:"` lines, 0 overfull boxes > 10pt [max 2pt], 0 non-ASCII characters in `P13_S4_a.tex`, all 16 external referenced labels verified in `label_index.tsv`).
- **Totals:** 3 results audited, 3 `EXACT`, 0 `DEVIATION`, 0 `WRONG`, 0 `NOT CHECKED`; 0 statements corrected (`P13_S4_a.tex` unchanged).

---

## Verbatim `rhq.py` Output (First Lean Roots and Key Unfolded Definitions)

### Item 1: `res:P13.S4.R15.L18` — `Formalism.MainNotions.Gaps.EtaleWeightGaps.deepC`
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
    24|         G.rz * ((2 * Gc + Prw + p + 3 / 2 * (Pd + PO D large₂)) * ka.size)
```
Key supporting defs verified verbatim:
```lean
[def] Formalism.BasicNotions.Ranks.sigW  (Formalism/LocalRingCardinality/Params.lean:46-47, dom=1)
    46| def sigW (j : ℕ) : ℕ × ℕ := (R.k + j - 1, R.m - j)
[def] Formalism.BasicNotions.lw  (Formalism/LocalRingCardinality/DataArith.lean:39-41, dom=1)
    39| def lw (w : HeightOneSpectrum (𝓞 K)) : ℝ :=
    40|   Real.log (Ideal.absNorm w.asIdeal : ℝ) / (finrank ℚ K : ℝ)
[def] Formalism.MainNotions.WeightAlgebra.PJ.lN  (Formalism/SharpRestriction/Divisibility/WeightAlgebra.lean:164-165, outside-cone)
   164| def lN (_X : PJ D B P j) (la : HeightOneSpectrum (𝓞 B.KO)) : ℝ := lw B.KO la
[def] Formalism.MainNotions.WeightAlgebra.PO  (Formalism/SharpRestriction/Divisibility/WeightAlgebra.lean:271-272, dom=1)
   271| def PO (D : D7) (large₂ : SizeData₂ D) : ℝ := 19 * (D.R.f : ℝ) * (D.R.r : ℝ) ^ 2 * large₂.sc.L + 198 * (D.R.f : ℝ) ^ 2 * large₂.sc.L
[def] Formalism.MainNotions.Gaps.SizeBoundsAlt.gaussC  (Formalism/SharpRestriction/GenusPolyhedralBounds/RelativeIndexClassSets/LogSupSumLeOfNonvanishingDetLimit.lean:646-649, dom=1)
   646| def gaussC (M : Submodule (𝓞 K) V) {ρ : ℕ} (z : Fin ρ → (ι →₀ ℕ) →₀ V) (la : HeightOneSpectrum (𝓞 K)) : ℕ :=
   647|   sInf {n : ℕ | ∃ (φ : Fin ρ → V →ₗ[K] K) (β : ι →₀ ℕ), (∀ i, ∀ f ∈ M, la.valuation K (φ i f) ≤ 1) ∧
   648|     (detPoly φ z).coeff β ≠ 0 ∧ vAdd la ((detPoly φ z).coeff β) = (n : ℤ)}
```

### Item 2: `res:P13.S4.R15.L19` — `Formalism.MainNotions.Gaps.EtaleWeightGaps.rLa_tsum_le_comb` (and `sumGC4`)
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
    87|       2 * (G.rq : ℝ) * WeightFamilies.PPv D large₂ Cq Aq * ka.size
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
   420|       X.rk ka (B.Mlat j ka) * D.R.f * D.R.m * large₂.sc.b * large₂.de2
```
*(Full verbatim excerpts of all 29 listed declarations and all unfolded structures/predicates are preserved in `E:/Riemann Hypothesis/paper/tex/build/scratch_ref_stageD_P13_S4_a/blind_lean_notes.md`.)*

---

## Statement Verdicts (Post-Stage-D Printed Text)

| # | Label | Kind / Line | First Lean Root | Verdict | Detailed Verification |
|---|---|---|---|---|---|
| 1 | `res:P13.S4.R15.L18` | lemma, l. 508 | `Formalism.MainNotions.Gaps.EtaleWeightGaps.deepC` | **EXACT** | Quantifies over arbitrary $j\in\N$ (with $\max(m-j,0)$ in place of $m-j$, matching `Ranks.sigW j = (R.k + j - 1, R.m - j)` under Lean's natural subtraction) and arbitrary real $p_\ast\in\R$. Every hypothesis is an exact clause or strict weakening of `deepC` (`SetC`, `TiedW`, `TiedZ`, `DeepHerm`, `DeepSubMul`, `DeepLogD`, `PageGd` + `hS2`, `hG0`, `hP0`, `hlat`, `hLAM`, `OPO`), matching `deepPacketP`. Normalization $\ell_\lambda=\log N\lambda/[\mathsf K:\Q]$ matches `X.lN = lw B.KO`. Conclusion matches `deepC` verbatim. |
| 2 | `res:P13.S4.R15.L19` | proposition, l. 558 | `Formalism.MainNotions.Gaps.EtaleWeightGaps.rLa_tsum_le_comb` | **EXACT** | Holds for all $1\le j\le m$, with $i_{\mathrm{et}}\ge 0$ (`y/0:=0` when $i_{\mathrm{et}}=0$) and $j=m$ specialization ($\mathbf 1_{j<m}$, $\rho_q=\mathfrak q_\lambda=0$, verified in Lean via `rho_eq_zero_of_ge`, `not_killed_of_rho`, `MggK_eq_top_of_rho`, `Qm_subsingleton_of_rho`, `rhoP_eq_zero_of_rho`, `lenAt_Qm_eq_zero_of_rho`). Part `(a)` matches `rLa_tsum_le_comb` (unconditional convergence matching Mathlib `Summable`, exact weakening of `HypC`/`QAt`/`TiedQ`/`PolyDom`, explicit parenthetical explaining that `(LC)` and `(LT)` when $j<m$ are assumed solely to make $\mathcal N_\lambda,\mathfrak r_\lambda$ well-defined finite reals without Lean's `finsum`/`EReal.toReal` totality defaults). Part `(b)` matches `sumGC4` (`sumGP4` -> `pvs_core4`, with $\dim_{\mathsf K}(S_\kappa)=\mathrm{rk}(S^\circ_\kappa)$ since $S^\circ_\kappa$ is a lattice). All 12 `\Lean` declarations verified verbatim. |
| 3 | `res:P13.S4.R15.Rem` | remark, l. 636 | `(NONE)` | **EXACT** | Verified every claim: (1) Theorem 0 in Lean (`Conclusion1OfComb4`) holds for $1\le j\le m$, with $j=m$ proved by applying `ConclAtM` to `DepthAtM`; (2) `ConclAtM` is supplied in Lean (`PageSupportRows.lean:227-235`) by `theorem_zero_of_named_inputs` (`Conclusion1OfComb`), where every $\mathrm{et}$-term and condition is guarded by $j<m$; (3) `res:P13.S4.R02.L6` exists in `P13_S4_c.tex` and `label_index.tsv` and makes the passage for all $1\le j\le m$; (4) `L1`–`L13`, `L15`–`L18` do not use $j<m$, `L14` is properly omitted (assumes $i_{\mathrm{et}}\ge 1$ and $j<m$ form of $\mathfrak r_\lambda$), and `L19` holds for all $1\le j\le m$. |

---

## Proof Audit Summary

- **`res:P13.S4.R15.L18` (lines 520–556):** All 6 steps verified line by line. Edge cases $\rho=0$, $\rho\ge 1$ (forcing $\theta^0_{k'}\ne 0$, $\mathsf d_\kappa\ge 1$, $s\ge 1$), $N=0$ with $\mathsf T_0=0$ ($0^0=1$), and arbitrary real $p_\ast$ (no sign assumption used) all hold cleanly. Conjugation symmetry passes from $\mathsf e(S^\circ_\kappa)$ to its real span $\mathcal V_0$, inner product linearity in the second variable matches Mathlib's `inner ℂ`, and `Herm.had`, `transference_successive_minima`, `sum_vAdd`, `sum_vDiff` all match the Lean archive.
- **`res:P13.S4.R15.L19` (lines 569–600):**
  - Part `(a)`: Calls `L18` (with $z_{k',\beta}\in S^\circ_\kappa$ justified from $w_l\in S^\circ_{\kappa_L}, \theta^0_{k'}\in S^\circ_{\kappa_0}$), handles $j<m$ via `L9` + finite-support summation of `(Z4)` (valid without $\mathsf n\ge 0$) and $j=m$ via $\rho_q=\mathfrak q_\lambda=0$, and combines unconditionally convergent series linearly (matching `rLa_tsum_split`, avoiding `L14`'s extra $v(\iota\,\mathrm{et})\ge 0$ and $i_{\mathrm{et}}\ge 1$ assumptions).
  - Part `(b)`: Every sign and algebraic inequality checked independently: $q_\star\ge 2$, $\rd_E\ge 2fm\ge 1$, $c_\ast\ge 0$, $D_1\ge 0$, $\mathsf R\ge 1$, $\delta'\log\delta'\le\delta'P_d$, $2\mathsf R\Sigma_{\mathcal N}$ (trivial when $j=m$ or $i_{\mathrm{et}}=0$), $2\mathfrak d+3\le(\mathfrak d+4)(\mathfrak d+1)$, $\tfrac43\mathfrak d^2+9\mathfrak d+3\le 3(\mathfrak d+4)(\mathfrak d+1)$, $(\mathfrak d+4)(\mathfrak d+1)\le 10\mathfrak d^2$ ($\mathfrak d=f\binom r2\ge 1$ for $1\le j\le m$), $P_2\ge 87.5\ge 87$, $19fr^2\le P_O\le\tfrac23 D_1\implies 28fr^2\le P_2$, $P_q<0$ bound $45.2 P_2\le 46 P_2\le P_2^2\mathfrak d$ via $P_q^+=\max(P_q,0)$, $5G_cfr^2+P_d\le P_2^2/280+P_2\le P_2^3$, and the three-term bound $\le\tfrac34\mathsf d fmb\delta_2\le\mathsf d fmb\delta_2$.

No defects remain; no edits to `P13_S4_a.tex` were required.
