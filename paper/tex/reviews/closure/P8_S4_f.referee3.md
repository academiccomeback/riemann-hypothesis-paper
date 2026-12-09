# Pass 3 Referee Report: `P8_S4_f`

Independent blind-unfolding Pass 3 referee audit of unit `P8.S4.R07` ("The archimedean carrier"), `E:/Riemann Hypothesis/paper/tex/sections/P8_S4_f.tex`.

- Blind Lean unfolding notes generated strictly prior to reading `P8_S4_f.tex`, `P8_S4_f.closure.md`, or `P8_S4_f.evidence.md`: `E:/Riemann Hypothesis/paper/tex/build/scratch_ref3_P8_S4_f/blind_lean_notes.md`.
- Mechanical integrity check against `before_pass3/P8_S4_f.tex`: 0 deleted labels, 0 lost `\Origin`/`\Lean` lines, 0 unresolved `\LeanRef` (285/285), 0 unresolved `\Lean` items (304/304), 0 unresolved Ledger `\texttt` names (65/65), 0 missing local `\cref` labels, 0 `\texttt`/`\LeanRef` inside printed statements, 0 raw non-ASCII mathematical Unicode.
- Final compile (`build_section.py "E:/Riemann Hypothesis/paper/tex/sections/P8_S4_f.tex" --name P8_S4_f_g`): **OK, 71 pages**, 0 undefined control sequences, 0 multiply defined labels, 0 `"Missing character"` lines in `main.log`, 0 undefined local `P8.S4.R07.*` references, 62 undefined external references (to other sections).

## STATEMENT AUDIT

All 15 numbered Pass 3 changed/added results (plus `rem:P8.S4.R07.ledger`) were audited clause-by-clause against `blind_lean_notes.md` and `rhq.py` output. Verdicts below record the **closer's text BEFORE referee repairs**: **3 EXACT**, **2 DEVIATION**, **10 WRONG**, **0 NOT CHECKED**. All 12 non-EXACT statements were repaired in `P8_S4_f.tex`.

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| `res:P8.S4.R07.L3` | `Formalism.L2.SG.SpectralTiesReal.CarrierFull` | WRONG | (f) printed `$\mathrm{vol}^{\rm loc}_\infty\prod_p\mathrm{vol}_p$` (misreading obfuscated `LocVol.locOf.localVolumeArchimedean := ∏' v : OrdX X, localVolumeUnit X ψ v.1` as an archimedean volume); printed `Q_v, Q_v^{-1}` whereas `CarrierFull` quantifies arbitrary `Qm, Qim` without an inverse axiom; (C2) omitted `i_0(v)=i'_0(v)` from `BaseFromX`. | Replaced with `$\mathrm{vol}_{\rm ord}\prod_{p\in\mathrm{Typ}}\mathrm{vol}_p$` (`OrdX`/`TypX`), renamed `Q_v^{-1}` to `$\widetilde Q_v$`, and added `$i_0(v)=i'_0(v)$` in (C2). |
| `res:P8.S4.R07` | `GlobalTheory.CarrierGap.carrierP` | EXACT | All 9 hypotheses, exact quantifier order (`C_4, C_A^0` -> `C_A` -> `C_0, C_G, C_\Delta, c_T, C_b` -> `k_0` -> `C_g, c_b, C_w, c_T', C_T, C_0'` -> `C'_{\rm thr}, C_{l,0}`), strict/weak inequalities, and `CarrierFull` conclusion match `PoincareAmplitudeLowerBounds.CarrierP`. | None needed. |
| `res:P8.S4.R07.L19` | `Formalism.FourierDecayAlt.P.radial_measure_is_haar` | EXACT | All four parts (`D.MuRHaar`, `JC.FormLevSesqMM`, `JC.PosDensityCpt`, `JC.RadialModuleForm`), explicit `A_{\rm user}` and `m_{\rm user}` formulas, `\psi_R` decay bound, and finite-dim scoping match Lean. | None needed. |
| `res:P8.S4.R07.L16` | `Formalism.FourierDecayAlt.P.top_positive_semidefinite` | WRONG | Header omitted finite-dimensionality of `W_p(x_v), W_q(x_v)`; (i) restricted to words admitted at `v` instead of any non-empty word; (ii) used unspecified "sufficiently large `A, m_0`", omitted `P5.WordOK`, and restricted `l_0` to `l+1` and `\mathcal A` to words admitted at `v` instead of arbitrary `1\le l_0\le k` and `\mathcal A` with length `\le N` (`JC.ThmPModuleOfActualCpt`). | Added finite-dim on `W_p(x_v), W_q(x_v)`; relaxed (i) to any non-empty word; stated explicit `A\ge A_{\rm user}(P_v,N)+1`, `m_0\ge m_{\rm user}(P_v,N)`, `P5.WordOK`, and general `D.ThmPModule` at `(l_0, \mathcal A)` in (ii). |
| `res:P8.S4.R07.L20` | `Formalism.FourierDecayAlt.P.word_recursion` | WRONG | Symbol clash: header defined `G=\zeta\bar\zeta-T_L` (`L.GG`) while (iii) asserted `G^{-1}` in `LiftSys` at `(0,0)` — `LiftSys.fns` holds for `TL.gI L = L.Dri * L.Drbi * L.GGi = (D_r\bar D_r G_0)^{-1}`, NOT `L.GGi` alone; (i) inaccurately described `M^{\rm col}` without `\zeta^{-1},\bar\zeta^{-1},G_0` and `A^\vee_r,B^\vee_r`. | Disambiguated `G_0=\zeta\bar\zeta-T_L` (`L.GG`) vs `G=D_r\bar D_r G_0` (`G_0^{-1}` in (ii) and proof (ii), `G^{-1}=D_r^{-1}\bar D_r^{-1}G_0^{-1}` in (iii)); corrected `M^{\rm col}` description in (i). |
| `res:P8.S4.R07.L21` | `Formalism.FourierDecayAlt.P.top_lift_exists` | DEVIATION | Header required `P` to be "an admissible parameter" whereas `TL.TopLiftExists3` quantifies over arbitrary `P : M.Par` without admissibility. | Removed unnecessary "admissible" hypothesis on `P`. |
| `res:P8.S4.R07.L22` | `Formalism.FourierDecayAlt.P.top_ratio` | WRONG | (i) omitted finite-dimensionality of `W_p,W_q`; (iv) stated scalar-valued `$\Phi_0\in C_c^\infty(M_{r+1}(\C))$` whereas `KB.PhiZero` has operator-valued `$\Phi_0 : G.\mathrm{Mat}(P.r+1) \to (W_q \to_L W_p)$`, and omitted finite-dim `W_p,W_q` / `P` scope in (iv). | Added finite-dim `W_p,W_q` in (i) and (iv); corrected to `$\Phi_0\in C_c^\infty(M_{r+1}(\C);\Hom(W_q,W_p))$` in (iv) and proof (iv)(a). |
| `res:P8.S4.R07.L23` | `Formalism.FourierDecayAlt.P.limit_of_module_forms` | WRONG | **Inverted quantifier order:** header fixed `W_p,W_q,P,p_v,\chi,\vartheta,f,N` BEFORE quantifying `C_c', C_c'', C_c` in (i)--(iii) (`KB.FormLimit`, `PBE.formLimit_top`, `PBE.belowTop` quantify `C_c` uniformly BEFORE the data); used undefined symbol `F_{v,\vartheta}`; omitted the first conjunct of `KB.FormLimit` (`\forall n, CptCoef`) in (iii); added unnecessary "admissible" on `P`. | Restored exact quantifier order (`C_c', C_c'', C_c` before `W_p,W_q,P,p_v,\chi,\vartheta,f,N`); removed "admissible" on `P`; replaced `F_{v,\vartheta}` with `f_\vartheta(g)=\chi(G(g)/\vartheta)f(g)` in statement and proof; added `CptCoef` conjunct to (iii) with `PBE.cutCpt` verification. |
| `res:P8.S4.R07.L24` | `Formalism.FourierDecayAlt.P.positivity_bound` | WRONG | (i) replaced `\varepsilon\le G(g)` (`KB.CptCoef`) with "supported away from `\{G=0\}`" (allowing `G(g)<0` where `CptCoef` fails); (iii)(a) wrote "real place datum `p`" instead of "built place datum `p`" over finite-dim `W_p,W_q` and `P`, omitted `N\in\N`, and used undefined `F_{v,\vartheta}`; (iii)(b) omitted that `[\mathrm{lo},\mathrm{hi}]` lies on the cut of `(P,l_0)` (`I.OnCut`); (iv)(b) wrote oxymoron "unconditionally modulo". | Restored exact `KB.CptCoef` condition (`\{G<\varepsilon_{v,\vartheta}\}\to 0`) in (i); fixed (iii)(a) to built place datum over finite-dim `W_p,W_q,P` with `N\in\N` and `f_\vartheta` (statement & proof); added `I.OnCut` and full quantification in (iii)(b); changed "unconditionally modulo" to "given" in (iv)(b). |
| `res:P8.S4.R07.L25` | `Formalism.L2.SG.Pf.CarrierXAll.energy_compact_test_bound` | WRONG | Header added `\theta>0` (`energy_compact_test_bound` takes any `\theta\in\R`); (i) wrote `\mathrm{St}_v(\gamma)\subset N_{r_S}\times N_{r_S}` whereas `RealObj.StSet` is a subset of `N(u)_v`; (ii)(b) omitted `g_v\in\{g_0,g_1\}`; (ii)(c) falsely claimed *every* Euler factor equals `1` outside typed/ramified places (false for `\alpha_v`, `VolOneAEC` covers only the 4 factors `localVolumeUnit, ZZX, PPX, jacX`); (ii)(d) misread `locOf.localVolumeArchimedean` as `\mathrm{vol}_{\rm arch}\prod_{v\nmid\infty}\mathrm{vol}_v`; (iii) used **wrong constant** `\kappa_g=2\pi/g` (from `L1`(b)) instead of `\kappa^\ast=2\pi/(g\,\mathrm{rd}_E)` (`D.kapG`) and forward-referenced "Step 4 of `L8`". | Relaxed `\theta\in\R`; fixed `\mathrm{St}_v(\gamma)\subset N(u)_v` (statement & proof); clarified `g_v\in\{g_0,g_1\}` and `MSTypP.T_cong`; corrected (ii)(c) to the 4 factors `=1` plus `|\log\alpha_v|\le 8\mathrm N(v)^{-k}`; fixed (ii)(d) & Step 3 to `\mathrm{vol}_{\rm ord}\prod_{p\in\mathrm{Typ}}\mathrm{vol}_p`; replaced `\kappa_g` with `\kappa^\ast` in (iii) & Step 2 and stated pinning covariance / built-place condition directly without forward reference. |
| `res:P8.S4.R07.L18` | `Formalism.FourierDecayAlt.P.limit_of_module_forms` | WRONG | (i) omitted the quantitative slice bound hypothesis (used in proof), finite-dim `W_p,W_q`, and `P`, replaced arbitrary `N\in\N` with undefined `N_{\rm top}`, used undefined `F_{v,\vartheta}`, and embedded proof commentary; (ii) omitted finite-dim `W_p,W_q` and `P`, and embedded proof commentary; (iii) forward-referenced "Step 4 of `L8`", left `\|J_{f_j}\|^2` undefined, and embedded proof commentary. | Added quantitative slice bound hypothesis, finite-dim `W_p,W_q,P`, arbitrary `N\in\N`, and `f_\vartheta` in (i) (and proof); added finite-dim `W_p,W_q,P` in (ii); rewrote (iii) citing `L25`(iii); removed proof commentary from statement. |
| `res:P8.S4.R07.L6` | `Formalism.FourierDecayAlt.KB.BuiltBounds2Cpt` | EXACT | All five conclusions (`ThmPPos`, `IntAll`, `WaveByPlaces`/`HidaCurvatureBarriers`, `LiftBelowTop`/`LiftTopDiag`/`ThresholdsLift`, `SumFormConcrete`) and quantifier order match `KB.BuiltBounds2Cpt` (statement untouched in Pass 3). | None needed. |
| `res:P8.S4.R07.L5` | `Formalism.FourierDecayAlt.P.jct_parts_loc_cpt` | WRONG | Omitted `H` and `V_t` from hypotheses; called `1\le l, l+2\le k` "the two length conditions"; introduced barrier `\Lambda'` while referring to `L6`(d)'s fixed `\lambda^{\rm top}` instead of `\Lambda'(r+2-s,s)_v` with `0\le 2\Lambda'(r+2-s,s)_v\le \mathrm{szL}(r+2-s,s)_v`; left local covolumes `\mathrm{dl}(i)_v`, smoothness of `f_v`, and `C_6` cut-window bound vague. | Introduced `H, V_t`, `\mathrm{dl}(i)_v`, level bounds `1\le l, l+2\le k`, explicit `\Lambda'` barrier condition matching `JC.LiftTopDiag`/`JC.ThresholdsLift`, smoothness of `f_v`, and `C_6` cut-window bound; updated proof (P5) to use `\Lambda'(r+2-s,s)_v`. |
| `res:P8.S4.R07.L7` | `Formalism.FourierDecayAlt.P.RealInputsCompactSupport.real_inputs_closed_compact_support_of` | WRONG | Omitted `\mathrm{Kr}(0;\emptyset,\emptyset)=1` (`S.mkData` hypothesis `hK0`); used "the slice budget" (`JCT.SliceBudget`) which was never defined anywhere in `P8_S4_f.tex`; omitted `\forall L_b\in\R` in `JC.IsModelPlace`. | Added `\mathrm{Kr}(0;\emptyset,\emptyset)=1`, wrote out the explicit `JCT.SliceBudget` inequality, and added `\forall L_b\in\R` to the model-place definition. |
| `res:P8.S4.R07.L8` | `Formalism.L2.SG.Pf.CarrierXAll.carrierXSideP_of_leaves` | DEVIATION | Compressed `RealObj.BuiltFromX` into "the towers ... are compatible with `X`", omitting `IsTransp` (Hermitian-form preservation and torus-scaled isotropic frame transport) and transport of `z, z', \pi, \pi', \mu_G, \mu_N\times\mu_W`. | Explicitly unpacked `BuiltFromX` and `IsTransp` in the statement, and cited the now-defined slice budget of `L7`. |

### Verbatim Lean Evidence for Every `DEVIATION` and `WRONG`

#### `res:P8.S4.R07.L3` (`WRONG`)
```lean
[def] Formalism.L2.SG.LocVol.locOf  (Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/LocVol.lean:213-221, dom=1)
   213| def locOf : LocIn (TypX X) where
   214|   Mp p := MX X u u' ψ p.1
   215|   localVolumeAtPlace p := localVolumeUnit X ψ p.1
   216|   Mo := ∏' v : OrdX X, MX X u u' ψ v.1
   217|   localVolumeArchimedean := ∏' v : OrdX X, localVolumeUnit X ψ v.1
   218|   volZZ := ∏' v : PlX X, ZZX X u u' ψ v
   219|   volPP := ∏ l : Fin (D.R.rS + 1), ∏' v : PlX X, PPX X u u' ψ l v
   220|   al := (∏ p : TypX X, alX X u u' p.1) * ∏' v : OrdX X, alX X u u' v.1

[def] Formalism.L2.SG.SpectralTiesReal.CarrierFull  (Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/SpectralTiesReal.lean:57-74, dom=1)
    57| def CarrierFull (C₄ CA : ℝ) (G0 : Sz.Glob (InfinitePlace D.host.E)) (de de' : ℕ → ℝ) (l : ℕ) : Prop :=
    58|   ∃ (Wp Wq : InfinitePlace D.host.E → Type) (_ : ∀ x, NormedAddCommGroup (Wp x)) (_ : ∀ x, InnerProductSpace ℂ (Wp x))
    59|     (_ : ∀ x, NormedAddCommGroup (Wq x)) (_ : ∀ x, InnerProductSpace ℂ (Wq x)) (_ : ∀ x, FiniteDimensional ℂ (Wq x))
    60|     (S : Formalism.FourierDecayAlt.C.HidaSetting D.host.E Wp Wq)
    61|     (T : ∀ j : Fin S.f, Formalism.FourierDecayAlt.D.LevTower S.G.k S.G.r (Wp (S.pl j)) (Wq (S.pl j)))
    62|     (f : ∀ j : Fin S.f, Formalism.FourierDecayAlt.B.Mat S.G.k S.G.r → (Wq (S.pl j) →L[ℂ] Wp (S.pl j)))
    63|     (ν' : Fin S.f → Fin (2 * S.G.r + S.G.k + 1) → ℂ) (m₀ : Fin S.f → Formalism.FourierDecayAlt.B.Mat S.G.k S.G.r)
    64|     (τ : Fin S.f ≃ InfinitePlace X.B.I.F)
    65|     (Qm : ∀ _ : InfinitePlace X.B.I.F, Matrix (Fin X.B.I.n) (Fin (2 * S.G.r + S.G.k + 1)) ℂ)
    66|     (Qim : ∀ _ : InfinitePlace X.B.I.F, Matrix (Fin (2 * S.G.r + S.G.k + 1)) (Fin X.B.I.n) ℂ)
    67|     (eP : ∀ v, Wp (S.pl (τ.symm v)) ≃ₗᵢ[ℂ] X.Vloc u v) (eQ : ∀ v, Wq (S.pl (τ.symm v)) ≃ₗᵢ[ℂ] X.Vloc u' v),
    68|     S.CA = CA ∧ S.G = G0 ∧ S.de = de ∧ S.de' = de' ∧ S.l = l ∧
    69|     Formalism.L2.SG.DataInst.Compat S u u' ∧ Formalism.L2.SG.RealObj.BaseFromX X S u u' i0 i0' τ Qm Qim ν' m₀ ∧
    70|     Formalism.L2.SG.RealObj.TopTie X S u u' 1 i0 i0' (Y.FN u) (Y.FN u') νq τ ∧
    71|     Formalism.L2.SG.RealObj.VJoint X S u u' 1 i0 i0' νq T f ν' m₀ τ eP eQ ∧
    72|     Formalism.FourierDecayAlt.PB.RealInputs (Formalism.L2.SG.DataInst.dOf S Y.δ Y.M u u') C₄ (massDataY X hb Y u u' X0 ψ sd C Th vR Q i0 i0' νq).IntN
    73|       (Formalism.L2.SG.RealObj.VtPt X u u' 1 i0 i0' (Y.FN u) (Y.FN u') νq)

[def] Formalism.L2.SG.RealObj.BaseFromX  (Formalism/LocalToGlobal/SiegelLatticeTheory/ClosedLocalOrbits/RealObj.lean:453-460, dom=1)
   453| def BaseFromX (S : Formalism.FourierDecayAlt.C.HidaSetting D.host.E Wp Wq) (u u' : D.what₂.Word)
   454|     (i0 i0' : ∀ _ : InfinitePlace X.B.I.F, Fin D.R.k) (τ : Fin S.f ≃ InfinitePlace X.B.I.F)
   455|     (Q : ∀ _ : InfinitePlace X.B.I.F, Matrix (Fin X.B.I.n) (Fin (2 * S.G.r + S.G.k + 1)) ℂ)
   456|     (Qi : ∀ _ : InfinitePlace X.B.I.F, Matrix (Fin (2 * S.G.r + S.G.k + 1)) (Fin X.B.I.n) ℂ)
   457|     (ν' : Fin S.f → Fin (2 * S.G.r + S.G.k + 1) → ℂ) (m₀ : Fin S.f → Formalism.FourierDecayAlt.B.Mat S.G.k S.G.r) : Prop :=
   458|   ∀ v, i0 v = i0' v ∧ ν' (τ.symm v) = Qi v *ᵥ X.wfr u' v (i0' v) ∧
   459|     ∀ i, (Q v * m₀ (τ.symm v) * Qi v) *ᵥ X.wfr u' v i = X.wfr u v i
```

#### `res:P8.S4.R07.L16` (`WRONG`)
```lean
[def] Formalism.FourierDecayAlt.D.TopPSD  (Formalism/HermitianCurvature/StatementD.lean:482-485, dom=1)
   482| def TopPSD (T : LevTower k r Wp Wq) (f : B.Mat k r → (Wq →L[ℂ] Wp)) (χ : ℝ → ℝ) (admitted : List C.Letter → Prop)
   483|     (top : (B.Mat k r → (Wq →L[ℂ] Wp)) → List C.Letter → C.LPt → C.LPt → ℂ) : Prop :=
   484|   ∀ ε, 0 < ε → ∀ w, admitted w → w ≠ [] → ∀ Y : Finset C.LPt, TB.PSDOn Y (top (cutF T.base χ f ε) w)

[def] Formalism.FourierDecayAlt.JC.ThmPModuleOfActualCpt  (Formalism/HermitianCurvature/StatementJCCpt.lean:26-47, dom=1)
    26| def ThmPModuleOfActualCpt : Prop :=
    27|   P5.ThmPActualCpt → RadialModuleForm → PosDensityCpt → FormLevSesqMM →
    28|   ∀ (Wp Wq : Type) [NormedAddCommGroup Wp] [InnerProductSpace ℂ Wp] [NormedAddCommGroup Wq]
    29|     [InnerProductSpace ℂ Wq] [FiniteDimensional ℂ Wp] [FiniteDimensional ℂ Wq] (P0 : M.Par)
    30|     (T : D.LevTower P0.k P0.r Wp Wq) (l0 N : ℕ) (admitted : List C.Letter → Prop) (A : ℝ) (mm : ℕ),
    31|     1 ≤ l0 → l0 ≤ P0.k → (∀ w, admitted w → w.length ≤ N) → P5.Auser P0 N + 1 ≤ A → P5.mmUser P0 N ≤ mm →
    32|     (∀ j : Fin (P0.r + 1),
    33|       ∃ (X : Q.ActualOps (parLev P0 j).k (parLev P0 j).r (T.bs j).z (T.bs j).z' (T.bs j).π (T.bs j).π')
    34|         (μ : MeasureTheory.Measure (Formalism.QuantumDeterminants.Mt (parLev P0 j).k (parLev P0 j).r))
    35|         (L : R.LevelData (Q.Pr (Q.RadSp (parLev P0 j).k (parLev P0 j).r (T.bs j).z (T.bs j).z' (T.bs j).π
    36|           (T.bs j).π')) (parLev P0 j).r)
    37|         (st : Fr.Start (Q.Pr (Q.RadSp (parLev P0 j).k (parLev P0 j).r (T.bs j).z (T.bs j).z' (T.bs j).π
    38|           (T.bs j).π'))),
    39|         P5.IsData (parLev P0 j) (T.bs j).z (T.bs j).z' (T.bs j).π (T.bs j).π' X μ L st l0 ∧
    40|         ∀ w, admitted w → P5.WordOK (parLev P0 j) (T.bs j).z (T.bs j).z' (T.bs j).π (T.bs j).π' st l0 (D.positionted w)) →
    41|     ∃ KK : ∀ j : Fin (P0.r + 1), Submodule ℂ (B.Mat P0.k (P0.r - j) → (Wq →L[ℂ] Wp)),
    42|       D.ThmPModule T (M.sgn P0 l0) admitted KK ∧
    43|       ∀ (j : Fin (P0.r + 1)) (F : B.Mat P0.k (P0.r - j) → (Wq →L[ℂ] Wp)) (ε : ℝ), 0 < ε → B.InCC A mm F →
    44|         B.CkOn (mm : ℕ∞) (B.GV P0.k (P0.r - j)) F →
    45|         (∀ g ∈ B.GV P0.k (P0.r - j), F g ≠ 0 → ε ≤ Formalism.QuantumDeterminants.Gf P0.k (P0.r - j) (T.bs j).z (T.bs j).z' g) →
    46|         F ∈ KK j

[def] Formalism.FourierDecayAlt.D.ThmPModule  (Formalism/HermitianCurvature/StatementD.lean:470-474, dom=1)
   470| def ThmPModule (T : LevTower k r Wp Wq) (s : ℂ) (admitted : List C.Letter → Prop)
   471|     (KK : ∀ j : Fin (r + 1), Submodule ℂ (B.Mat k (r - j) → (Wq →L[ℂ] Wp))) : Prop :=
   472|   ∀ j w, admitted w → P5.SesqOn (Submodule.pi Set.univ fun _ => KK j) (formLev T s j w) ∧
   473|     P5.NonnegOn (Submodule.pi Set.univ fun _ => KK j) (formLev T s j w)
```

#### `res:P8.S4.R07.L20` (`WRONG`)
```lean
[def] Formalism.FourierDecayAlt.TL.gI  (Formalism/HermitianCurvature/StatementTL.lean:49-50, dom=1)
    49| def gI (L : LevelData A r) : A := L.Dri * L.Drbi * L.GGi

[structure] Formalism.FourierDecayAlt.TL.LiftSys  (Formalism/HermitianCurvature/StatementTL.lean:63-74, dom=1)
    63| structure LiftSys (L : LevelData A r) (st : Start A) (n : ℕ) (Lf : ℕ → ℕ → A → Prop) : Prop where
    64|   mono : ∀ {o o' κ κ' a}, o ≤ o' → κ ≤ κ' → Lf o κ a → Lf o' κ' a
    65|   zero : ∀ o κ, Lf o κ 0
    66|   add : ∀ {o κ a b}, Lf o κ a → Lf o κ b → Lf o κ (a + b)
    67|   smul : ∀ {o κ a} (z : ℂ), Lf o κ a → Lf o κ (z • a)
    68|   one : Lf 0 0 1
    69|   mul : ∀ {o₁ κ₁ o₂ κ₂ a b}, Lf o₁ κ₁ a → Lf o₂ κ₂ b → Lf (o₁ + o₂) (κ₁ + κ₂ + (2 * r + 2) * o₁) (a * b)
    70|   fns : Lf 0 (r + 1) L.D ∧ Lf 0 (r + 1) L.Db ∧ Lf 0 r L.Dr ∧ Lf 0 r L.Drb ∧ Lf 0 0 L.Di ∧ Lf 0 0 L.Dbi ∧ Lf 0 0 (gI L)
    71|   x : ∀ Y : ℂ, star Y = Y → Lf 0 0 (st.x Y)
    72|   xi : ∀ Y ∈ st.inv, star Y = Y → Lf 0 0 (st.xi Y)
    73|   cap : ∀ Y : ℂ, star Y = Y → Lf n 0 (cst L st Y)

[def] Formalism.FourierDecayAlt.TL.WordStep  (Formalism/HermitianCurvature/StatementTL.lean:140-146, dom=1)
   140| def WordStep : Prop :=
   141|   ∀ (A S : Type) [Ring A] [StarRing A] [Algebra ℂ A] [StarModule ℂ A] [Fintype S] [DecidableEq S]
   142|     (r : ℕ) (L : LevelData A r) (st : Start A) (l : Letter ℂ S) (w : List (Letter ℂ S)),
   143|     AHyp L st → admitted st (l :: w) → ∀ e : Ix S,
   144|       ((ofWord L st (l :: w)).F * bTA L (l :: w)) e e1 =
   145|         ((∑ i : Fin 2, eU l.intersection_update_fsHerm_neg_one i 0 * letterCol L st l w i) * ((ofWord L st w).F * bTA L w)) e e1
```

#### `res:P8.S4.R07.L21` (`DEVIATION`)
```lean
[def] Formalism.FourierDecayAlt.TL.TopLiftExists3  (Formalism/HermitianCurvature/StatementTL.lean:13-21, dom=1)
    13| def TopLiftExists3 : Prop :=
    14|   ∃ Cb : ℝ, 0 ≤ Cb ∧ ∀ (Wp Wq : Type) [NormedAddCommGroup Wp] [InnerProductSpace ℂ Wp] [NormedAddCommGroup Wq]
    15|     [InnerProductSpace ℂ Wq] [FiniteDimensional ℂ Wp] [FiniteDimensional ℂ Wq] (P : M.Par)
    16|     (Bs : B.RealPlaceData P.k P.r Wp Wq) (X : Q.ActualOps P.k P.r Bs.z Bs.z' Bs.π Bs.π') (μ : Measure (Mt P.k P.r))
    17|     (L : R.LevelData (Q.Pr (Q.RadSp P.k P.r Bs.z Bs.z' Bs.π Bs.π')) P.r)
    18|     (st : Fr.Start (Q.Pr (Q.RadSp P.k P.r Bs.z Bs.z' Bs.π Bs.π'))) (l0 : ℕ), 1 ≤ l0 → l0 ≤ P.k →
    19|     P5.IsData P Bs.z Bs.z' Bs.π Bs.π' X μ L st l0 →
    20|       ∃ Θ : Top.TopLift P.k P.r Wp Wq, KB.IsTopLift2 P l0 Bs L st Θ ∧ KB.InDDplus2 P l0 Bs Cb Θ
```

#### `res:P8.S4.R07.L22` (`WRONG`)
```lean
[def] Formalism.FourierDecayAlt.P.PBL.TopRatio  (Formalism/HermitianCurvature/HermitianCurvatureProofs/TopRatio.lean:18-32, dom=1)
    18| def TopRatio : Prop :=
    19|   ∀ (Cb Cc : ℝ) (E : Type) [Field E] [NumberField E] [IsCMField E] (Wp Wq : InfinitePlace E → Type)
    20|     [∀ x, NormedAddCommGroup (Wp x)] [∀ x, InnerProductSpace ℂ (Wp x)]
    21|     [∀ x, NormedAddCommGroup (Wq x)] [∀ x, InnerProductSpace ℂ (Wq x)]
    22|     [∀ x, FiniteDimensional ℂ (Wp x)] [∀ x, FiniteDimensional ℂ (Wq x)]
    23|     (S : C.HidaSetting E Wp Wq) (p : ∀ v, KB.Pl (D.parOf S v) (Wp (S.pl v)) (Wq (S.pl v)))
    24|     (f : ∀ v : Fin S.f, B.Mat S.G.k S.G.r → (Wq (S.pl v) →L[ℂ] Wp (S.pl v))) (χ : ℝ → ℝ) (A₀ : ℝ),
    25|     KB.IsLeadingFormSetting Cb Cc S p f χ A₀ → 28 * Real.exp 1 ≤ Cc → ∀ (v : Fin S.f) (w : List C.Letter) (y : ℝ),
    26|     KB.CutWord (D.parOf S v) (S.l + 1) ((true, y) :: w) → (∃ m, y ∈ S.grid v m) → w.length < S.Ntop →
    27|     (∀ x ∈ w, (S.Ntop : ℝ) ^ 2 + 1 ≤ |y - x.2| ∧ (x.1 = false → (S.Ntop : ℝ) ^ 2 + 1 ≤ |y - (x.2 - 1)|)) →
    28|     ∀ (e : Wd.Ix (Fin w.length)) (ρ : M.Ty (D.parOf S v)),
    29|       0 < (topR (S.l + 1) w e ρ y).re ∧ (topR (S.l + 1) w e ρ y).im = 0 ∧
    30|       |S.P v y| ≤ Real.exp 1 * J.supA S.G S.de S.de' S.T S.T' S.l false (S.pl v) *
    31|         (Real.sqrt (S.T * S.T'))⁻¹ * (topR (S.l + 1) w e ρ y).re

[def] Formalism.FourierDecayAlt.KB.PhiZero  (Formalism/HermitianCurvature/RealInputsClosedAdmissibleSettings.lean:245-253, dom=1)
   245| def PhiZero : Prop :=
   246|   ∀ (Wp Wq : Type) [NormedAddCommGroup Wp] [InnerProductSpace ℂ Wp] [NormedAddCommGroup Wq]
   247|     [InnerProductSpace ℂ Wq] [FiniteDimensional ℂ Wp] [FiniteDimensional ℂ Wq] (P : M.Par) (p : Pl P Wp Wq) (F), CptCoef p.T.base F →
   248|     ∃ Φ0 : G.Mat (P.r + 1) → (Wq →L[ℂ] Wp), ContDiff ℝ (⊤ : ℕ∞) Φ0 ∧ HasCompactSupport Φ0 ∧
   249|       (∀ Z ∈ tsupport Φ0, G.detM Z ≠ 0) ∧
   250|       ∀ (a : C.LPt) (σ : Equiv.Perm (Fin (P.r + 1))) (d : Fin (P.r + 1) → ℂ), D.IsLocPt a (P.r + 1) →
   251|         U.hMat σ d = D.ptMatN a (P.r + 1) →
   252|         p.V F a = U.PhiTop (p := P.r + 1) (s := 0) U.betaU σ d Φ0 fun x => x.elim0

[def] Formalism.FourierDecayAlt.KB.DegTop  (Formalism/HermitianCurvature/RealInputsClosedAdmissibleSettings.lean:280-289, dom=1)
   280| def DegTop : Prop :=
   281|   ∀ (Wp Wq : Type) [NormedAddCommGroup Wp] [InnerProductSpace ℂ Wp] [NormedAddCommGroup Wq]
   282|     [InnerProductSpace ℂ Wq] [FiniteDimensional ℂ Wp] [FiniteDimensional ℂ Wq] (P : M.Par) (p : Pl P Wp Wq) (F) (s : ℕ) (w : List C.Letter) (h : C.LPt) (t : ℂ) (K : ℕ) (grid : Fin K → Fin (D.ptSize h + 1) → ℝ)
   283|     (e : Wd.Ix (Fin w.length)) (Cb : ℝ), InDDplus2 P p.l0 p.T.base Cb p.Θ → 2 ≤ s → D.IsLocPt (h ++ [(s, t)]) (P.r + 1) → CptCoef p.T.base F →
   284|     (∀ a, Function.Injective (grid a)) → (∀ n : Fin K → Fin (D.ptSize h + 1),
   285|       CutWord P p.l0 (plusW (List.ofFn fun a => grid a (n a)) w)) →
   286|     ((-1) ^ (s - 1) / t) ^ K • p.V (p.Θ.Θ w e F) (h ++ [(s, t)]) =
   287|       ∑ n : Fin K → Fin (D.ptSize h + 1), ((∏ a, F7.lagCo (grid a) (n a) : ℝ) : ℂ) •
   288|         p.V (p.Θ.Θ (plusW (List.ofFn fun a => grid a (n a)) w) (firstSt _ e) F) (h ++ [(s, t)])
```

#### `res:P8.S4.R07.L23` and `res:P8.S4.R07.L18` (`WRONG`)
```lean
[def] Formalism.FourierDecayAlt.KB.FormLimit  (Formalism/HermitianCurvature/RealInputsClosedAdmissibleSettings.lean:290-302, dom=1)
   290| def FormLimit : Prop :=
   291|   ∀ Cb : ℝ, ∃ Cc : ℝ, ∀ (Wp Wq : Type) [NormedAddCommGroup Wp] [InnerProductSpace ℂ Wp] [NormedAddCommGroup Wq]
   292|     [InnerProductSpace ℂ Wq] [FiniteDimensional ℂ Wp] [FiniteDimensional ℂ Wq] (P : M.Par) (p : Pl P Wp Wq)
   293|     (f : B.Mat P.k P.r → (Wq →L[ℂ] Wp)) (χ : ℝ → ℝ) (ε A : ℝ) (N : ℕ) (cut : ℕ → B.Mat P.k P.r → ℂ),
   294|     InDDplus2 P p.l0 p.T.base Cb p.Θ → C6.IsCut0 χ → 0 < ε → B.CkOn ⊤ (B.GV P.k P.r) f → (∀ m : ℕ, B.InCC A m f) →
   295|     Cc * ((P.r : ℝ) + 1) ^ 4 * ((N : ℝ) * (2 * (P.r : ℝ) + P.k + 1) ^ 2 + (2 * (P.r : ℝ) + P.k + 1) ^ 3) ≤ A →
   296|     (∀ n g, cut n g = ((Real.smoothTransition
   297|       ((4 - ∑ i, ∑ j, Complex.normSq ((((n : ℝ) + 1)⁻¹ • g) i j)) / 3) : ℝ) : ℂ)) →
   298|     (∀ n, CptCoef p.T.base fun g => cut n g • D.cutF p.T.base χ f ε g) ∧
   299|     ∀ i w, CutWord P p.l0 w → w.length ≤ N → ∀ a b,
   300|       Tendsto (fun n => p.RR (fun g => cut n g • D.cutF p.T.base χ f ε g) i w a b) atTop
   301|         (𝓝 (p.RR (D.cutF p.T.base χ f ε) i w a b))
```
```lean
[theorem] Formalism.FourierDecayAlt.P.PBE.formLimit_top  (Formalism/HermitianCurvature/HermitianCurvatureProofs/OpApplyContinuousOn.lean:761-862, dom=2)
   761| theorem formLimit_top (Cb : ℝ) : ∃ Cc : ℝ, ∀ (Wp Wq : Type) [NormedAddCommGroup Wp] [InnerProductSpace ℂ Wp]
   762|     [NormedAddCommGroup Wq] [InnerProductSpace ℂ Wq] [FiniteDimensional ℂ Wp] [FiniteDimensional ℂ Wq] (P : M.Par)
   763|     (p : KB.Pl P Wp Wq) (f : B.Mat P.k P.r → (Wq →L[ℂ] Wp)) (χ : ℝ → ℝ) (ε A : ℝ) (N : ℕ)
   764|     (cut : ℕ → B.Mat P.k P.r → ℂ),
   765|     KB.InDDplus2 P p.l0 p.T.base Cb p.Θ → C6.IsCut0 χ → 0 < ε → B.CkOn ⊤ (B.GV P.k P.r) f →
   766|     (∀ m : ℕ, B.InCC A m f) →
   767|     Cc * ((P.r : ℝ) + 1) ^ 4 * ((N : ℝ) * (2 * (P.r : ℝ) + P.k + 1) ^ 2 + (2 * (P.r : ℝ) + P.k + 1) ^ 3) ≤ A →
   768|     (∀ n g, cut n g = ((Real.smoothTransition
   769|       ((4 - ∑ i, ∑ j, Complex.normSq ((((n : ℝ) + 1)⁻¹ • g) i j)) / 3) : ℝ) : ℂ)) →
   770|     ∀ w, KB.CutWord P p.l0 w → w.length ≤ N → ∀ a b,
   771|       Tendsto (fun n => p.RR (fun g => cut n g • D.cutF p.T.base χ f ε g) (P.r + 1) w a b) atTop
   772|         (𝓝 (p.RR (D.cutF p.T.base χ f ε) (P.r + 1) w a b))
        (declaration spans 101 lines)

[theorem] Formalism.FourierDecayAlt.P.PBE.belowTop  (Formalism/HermitianCurvature/HermitianCurvatureProofs/CccoefMono.lean:26-184, dom=2)
    26| theorem belowTop : ∃ Cl : ℝ, 0 ≤ Cl ∧ ∀ Cc : ℝ, Cl ≤ Cc →
    27|     ∀ (Wp Wq : Type) [NormedAddCommGroup Wp] [InnerProductSpace ℂ Wp] [NormedAddCommGroup Wq]
    28|     [InnerProductSpace ℂ Wq] [FiniteDimensional ℂ Wp] [FiniteDimensional ℂ Wq] (P : M.Par) (p : KB.Pl P Wp Wq)
    29|     (f : B.Mat P.k P.r → (Wq →L[ℂ] Wp)) (χ : ℝ → ℝ) (ε A : ℝ) (N : ℕ) (cut : ℕ → B.Mat P.k P.r → ℂ),
    30|     C6.IsCut0 χ → 0 < ε → B.CkOn ⊤ (B.GV P.k P.r) f → (∀ m : ℕ, B.InCC A m f) →
    31|     Cc * ((P.r : ℝ) + 1) ^ 4 * ((N : ℝ) * (2 * (P.r : ℝ) + P.k + 1) ^ 2 + (2 * (P.r : ℝ) + P.k + 1) ^ 3) ≤ A →
    32|     (∀ n g, cut n g = ((Real.smoothTransition
    33|       ((4 - ∑ i, ∑ j, Complex.normSq ((((n : ℝ) + 1)⁻¹ • g) i j)) / 3) : ℝ) : ℂ)) →
    34|     ∀ i, i ≤ P.r → ∀ w : List C.Letter, w.length ≤ N → ∀ a b,
    35|       Tendsto (fun n => p.RR (fun g => cut n g • D.cutF p.T.base χ f ε g) i w a b) atTop
    36|         (𝓝 (p.RR (D.cutF p.T.base χ f ε) i w a b))
        (declaration spans 158 lines)

[theorem] Formalism.FourierDecayAlt.P.limit_of_module_forms  (Formalism/HermitianCurvature/HermitianCurvatureProofs/LimitOfModuleForms.lean:10-33, dom=3)
    10| theorem limit_of_module_forms : Formalism.FourierDecayAlt.KB.FormLimit
        (declaration spans 23 lines)
```

#### `res:P8.S4.R07.L24` (`WRONG`)
```lean
[def] Formalism.FourierDecayAlt.KB.CptCoef  (Formalism/HermitianCurvature/RealInputsClosedAdmissibleSettings.lean:56-59, dom=1)
    56| def CptCoef (Bs : B.RealPlaceData k r Wp Wq) (F : B.Mat k r → (Wq →L[ℂ] Wp)) : Prop :=
    57|   B.CkOn ⊤ (B.GV k r) F ∧ (∃ R : ℝ, ∀ g ∈ B.GV k r, F g ≠ 0 → B.gN g ≤ R) ∧
    58|     ∃ ε : ℝ, 0 < ε ∧ ∀ g ∈ B.GV k r, F g ≠ 0 → ε ≤ Gf k r Bs.z Bs.z' g

[def] Formalism.FourierDecayAlt.P.PBO.WaveDiffForm  (Formalism/HermitianCurvature/HermitianCurvatureProofs/WaveDiffForm.lean:57-75, dom=1)
    57| def WaveDiffForm : Prop :=
    58|   P5.ThmPActualCpt → ∀ Cb : ℝ, ∃ Cc : ℝ, ∀ (Wp Wq : Type) [NormedAddCommGroup Wp] [InnerProductSpace ℂ Wp]
    59|     [NormedAddCommGroup Wq] [InnerProductSpace ℂ Wq] [FiniteDimensional ℂ Wp] [FiniteDimensional ℂ Wq] (P : M.Par)
    60|     (p : KB.Pl P Wp Wq) (f : B.Mat P.k P.r → (Wq →L[ℂ] Wp)) (χ : ℝ → ℝ) (ε A : ℝ) (N : ℕ)
    61|     (cut : ℕ → B.Mat P.k P.r → ℂ),
    62|     KB.InDDplus2 P p.l0 p.T.base Cb p.Θ → C6.IsCut0 χ → 0 < ε → B.CkOn ⊤ (B.GV P.k P.r) f →
    63|     (∀ m : ℕ, B.InCC A m f) →
    64|     Cc * ((P.r : ℝ) + 1) ^ 4 * (((N + 3 : ℕ) : ℝ) * (2 * (P.r : ℝ) + P.k + 1) ^ 2 +
    65|       (2 * (P.r : ℝ) + P.k + 1) ^ 3) ≤ A →
    66|     (∀ n g, cut n g = ((Real.smoothTransition
    67|       ((4 - ∑ i, ∑ j, Complex.normSq ((((n : ℝ) + 1)⁻¹ • g) i j)) / 3) : ℝ) : ℂ)) →
    68|     ∀ (j : ℕ) (hj : j ≤ P.r) (w : List C.Letter), KB.CutWord P p.l0 w → w.length ≤ N →
    69|     ∀ (h : C.LPt) (hh : D.IsLocPt h j), ∀ ys : List ℝ, ys.length ≤ 3 → KB.CutWord P p.l0 (KB.plusW ys w) →
    70|       ∃ C : ℝ, ∀ (n : ℕ) (σ : ℂ), ‖σ‖ ≤ 2 →
    71|       ‖p.form j hj (KB.plusW ys w) (KB.onOld (mDiff (p.T.bs j) σ w) ys
    72|         (KB.slv p.T (fun g => cut n g • D.cutF p.T.base χ f ε g) j hj (KB.plusW ys w) h hh.2))
    73|         (KB.onOld (mDiff (p.T.bs j) σ w) ys
    74|         (KB.slv p.T (fun g => cut n g • D.cutF p.T.base χ f ε g) j hj (KB.plusW ys w) h hh.2))‖ ≤ C * ‖σ‖ ^ 6

[def] Formalism.FourierDecayAlt.P.PBO.DecayUnif  (Formalism/HermitianCurvature/HermitianCurvatureProofs/WaveDiffForm.lean:18-38, dom=1)
    18| def DecayUnif : Prop :=
    19|   P5.ThmPActualCpt → ∀ Cb : ℝ, ∃ Cc : ℝ, ∀ (Wp Wq : Type) [NormedAddCommGroup Wp] [InnerProductSpace ℂ Wp]
    20|     [NormedAddCommGroup Wq] [InnerProductSpace ℂ Wq] [FiniteDimensional ℂ Wp] [FiniteDimensional ℂ Wq] (P : M.Par)
    21|     (p : KB.Pl P Wp Wq) (f : B.Mat P.k P.r → (Wq →L[ℂ] Wp)) (χ : ℝ → ℝ) (ε A : ℝ) (N : ℕ)
    22|     (cut : ℕ → B.Mat P.k P.r → ℂ) (lo hi : ℝ),
    23|     KB.InDDplus2 P p.l0 p.T.base Cb p.Θ → C6.IsCut0 χ → 0 < ε → B.CkOn ⊤ (B.GV P.k P.r) f →
    24|     (∀ m : ℕ, B.InCC A m f) →
    25|     Cc * ((P.r : ℝ) + 1) ^ 4 * (((N + 3 : ℕ) : ℝ) * (2 * (P.r : ℝ) + P.k + 1) ^ 2 +
    26|       (2 * (P.r : ℝ) + P.k + 1) ^ 3) ≤ A →
    27|     (∀ n g, cut n g = ((Real.smoothTransition
    28|       ((4 - ∑ i, ∑ j, Complex.normSq ((((n : ℝ) + 1)⁻¹ • g) i j)) / 3) : ℝ) : ℂ)) →
    29|     (∀ Y, lo ≤ Y → Y ≤ hi → I.OnCut P.u P.u' p.l0 Y) → 10 * ((N : ℝ) + 3 * (2 * P.r + 1) + 1) ≤ hi - lo →
    30|     ∀ (j : ℕ) (hj : j ≤ P.r) (w : List C.Letter), KB.CutWord P p.l0 w → w.length ≤ N →
    31|     ∀ (h h' : C.LPt) (hh : D.IsLocPt h j) (hh' : D.IsLocPt h' j),
    32|     ∃ C : ℝ, ∀ n : ℕ,
    33|       (∀ c : ℂ, c ≠ 0 → ‖(KB.levW P (j + 1) c : ℂ) * p.RR (fun g => cut n g • D.cutF p.T.base χ f ε g) (j + 1) w
    34|         (h ++ [(1, c)]) (h' ++ [(1, c)])‖ ≤ C * ((1 + ‖c‖) ^ 3)⁻¹) ∧
    35|       ∀ s : ℂ, ‖p.form j hj w (KB.waveG (p.T.bs j) s w
    36|         (KB.slv p.T (fun g => cut n g • D.cutF p.T.base χ f ε g) j hj w h hh.2))
    37|         (KB.slv p.T (fun g => cut n g • D.cutF p.T.base χ f ε g) j hj w h' hh'.2)‖ ≤ C * ((1 + ‖s‖) ^ 3)⁻¹
```

#### `res:P8.S4.R07.L25` (`WRONG`)
```lean
[theorem] Formalism.L2.SG.Pf.CarrierXAll.energy_compact_test_bound  (Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/RootLatticeThresholds/EnergyCompactTestBound.lean:23-65, dom=100)
    23| theorem energy_compact_test_bound {D : D7} (T : Formalism.L2.SG.SpectralTiesReal.STies D) {θ : ℝ} (C : Choice T.X θ) (u u' : D.what₂.Word)
    24|     (e : InfinitePlace D.host.E ≃ D.what₂.Tau) (he : PlaceTie T.X e) (hv : D.host.v = Formalism.FourierDecayAlt.S6.rd D.host.E / 2)
    25|     (CA : ℝ) (de de' : ℕ → ℝ) (l : ℕ)
    26|     (a b : ∀ j : Fin (nfE D), T.X.B.H (tauE T.X e j)) (ξ : ∀ j : Fin (nfE D), T.X.Vloc u (tauE T.X e j))
    27|     (ξ' : ∀ j : Fin (nfE D), T.X.Vloc u' (tauE T.X e j)) (cc : Fin (nfE D) → ℂ)
    28|     (i0' : ∀ _ : InfinitePlace T.X.B.I.F, Fin D.R.k)
    29|     (Θ : ∀ j : Fin (nfE D), Formalism.FourierDecayAlt.Top.TopLift D.R.k D.R.rS (T.X.Vloc u (tauE T.X e j)) (T.X.Vloc u' (tauE T.X e j)))
    30|     (TP : ∀ j : Fin (nfE D), Formalism.FourierDecayAlt.Top.TypeProj (parE e u u' de de' j) (towersOf T.X C u u' e j).base.π
    31|       (towersOf T.X C u u' e j).base.z (m0E T.X C u u' e j *ᵥ nuE T.X C u' e i0' j)) (A₀ : ℝ)
    32|     (X0 : Fin (2 * D.R.rS + 2) → Fin T.X.B.I.n → T.X.B.I.E) (sd Cb Th : ℝ)
    33|     {F0 : FlagG (VS D) D.R.rS ((Formalism.MainNotions.S.Lat.Tu D u : ℕ) : D.host.E)} {what₂ : Finset (Submodule (𝓞 D.host.E) (VS D).V)}
    34|     (vR : Formalism.L2.SG.TermDef.Term D u u' F0 what₂ → ℝ) (Q : Formalism.L2.SG.PairVal.PairSys D u u' F0 what₂)
    35|     (i0b i0b' : ∀ _ : InfinitePlace T.X.B.I.F, Fin D.R.k) (νq : T.X.B.I.Ginf → Measure T.X.B.I.Ginf)
    36|     (hpin : JointPin.PinCov (CarrierOf (ITc T.X C u u' e he hv CA de de' l (gridT e l) (grid1T e l) (fcT T.X C e u u' a b ξ ξ' cc) cutStd i0' Θ TP A₀) (modelsOf (ITc T.X C u u' e he hv CA de de' l (gridT e l) (grid1T e l) (fcT T.X C e u u' a b ξ ξ' cc) cutStd i0' Θ TP A₀))))
    37|     (hBuilt : Formalism.FourierDecayAlt.D.IsBuilt (sOf (ITc T.X C u u' e he hv CA de de' l (gridT e l) (grid1T e l) (fcT T.X C e u u' a b ξ ξ' cc) cutStd i0' Θ TP A₀)) (ITc T.X C u u' e he hv CA de de' l (gridT e l) (grid1T e l) (fcT T.X C e u u' a b ξ ξ' cc) cutStd i0' Θ TP A₀).T (ITc T.X C u u' e he hv CA de de' l (gridT e l) (grid1T e l) (fcT T.X C e u u' a b ξ ξ' cc) cutStd i0' Θ TP A₀).fc (ITc T.X C u u' e he hv CA de de' l (gridT e l) (grid1T e l) (fcT T.X C e u u' a b ξ ξ' cc) cutStd i0' Θ TP A₀).χ (nuE T.X C u' e i0') (m0E T.X C u u' e) (ITc T.X C u u' e he hv CA de de' l (gridT e l) (grid1T e l) (fcT T.X C e u u' a b ξ ξ' cc) cutStd i0' Θ TP A₀).top A₀) :
    38|     (∏ v, (Formalism.FourierDecayAlt.B.normSq ((ITc T.X C u u' e he hv CA de de' l (gridT e l) (grid1T e l) (fcT T.X C e u u' a b ξ ξ' cc) cutStd i0' Θ TP A₀).T v).base ((ITc T.X C u u' e he hv CA de de' l (gridT e l) (grid1T e l) (fcT T.X C e u u' a b ξ ξ' cc) cutStd i0' Θ TP A₀).fc v)).toReal /
    39|         Formalism.FourierDecayAlt.D.GamLev (sOf (ITc T.X C u u' e he hv CA de de' l (gridT e l) (grid1T e l) (fcT T.X C e u u' a b ξ ξ' cc) cutStd i0' Θ TP A₀)).G.k (sOf (ITc T.X C u u' e he hv CA de de' l (gridT e l) (grid1T e l) (fcT T.X C e u u' a b ξ ξ' cc) cutStd i0' Θ TP A₀)).G.r (Formalism.FourierDecayAlt.D.kapG (sOf (ITc T.X C u u' e he hv CA de de' l (gridT e l) (grid1T e l) (fcT T.X C e u u' a b ξ ξ' cc) cutStd i0' Θ TP A₀)).g (Formalism.FourierDecayAlt.S6.rd D.host.E))
    40|           (Formalism.FourierDecayAlt.D.deG (sOf (ITc T.X C u u' e he hv CA de de' l (gridT e l) (grid1T e l) (fcT T.X C e u u' a b ξ ξ' cc) cutStd i0' Θ TP A₀)).g (Formalism.FourierDecayAlt.S6.rd D.host.E)) 0) =
    41|       (Formalism.L2.SG.SpectralTiesReal.massDataY T.X T.hb T.Y u u' X0 T.ψ sd Cb Th vR Q i0b i0b' νq).IntN
        (declaration spans 42 lines)
```
```lean
[def] Formalism.FourierDecayAlt.D.kapG  (Formalism/HermitianCurvature/StatementD.lean:239-240, dom=1)
   239| def kapG (g rd : ℝ) : ℝ := 2 * Real.pi / (g * rd)

[def] Formalism.L2.SG.RealObj.StSet  (Formalism/LocalToGlobal/SiegelLatticeTheory/ClosedLocalOrbits/RealObj.lean:57-59, dom=1)
    57| def StSet (N N' : Set (Formalism.REAL.UJ ε)) (γ : Formalism.REAL.UJ ε) : Set (Formalism.REAL.UJ ε) :=
    58|   {y | y ∈ N ∧ γ⁻¹ * y * γ ∈ N'}

[def] Formalism.L2.SG.Pf.ProdConvCut2.VolOneAEC  (Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/RankPointCounts/ProdConvOfVolLocPos.lean:14-16, dom=1)
    14| def VolOneAEC : Prop :=
    15|   {v : PlX X | ¬ (localVolumeUnit X ψ v = 1 ∧ ZZX X u u' ψ v = 1 ∧ (∀ l, PPX X u u' ψ l v = 1) ∧ jacX X v = 1)}.Finite

[def] Formalism.L2.SG.Pf.Carrier.EnergyConst.LemmaMS  (Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/RootLatticeThresholds/CarrierEnergyConst.lean:26-30, dom=1)
    26| def LemmaMS (ψ : AddChar (Formalism.MainNotions.GlobalTheoryTheory.GenusMassVolumes.AF X.B.I.F) ℂ) : Prop :=
    27|   (Formalism.L2.SG.LocVol.locOf X u u' ψ).localVolumeArchimedean * ∏ p, (Formalism.L2.SG.LocVol.locOf X u u' ψ).localVolumeAtPlace p =
    28|     D.host.rdE ^ (D.R.f * e1 D) * ((Formalism.MainNotions.S.Lat.gS D : ℕ) : ℝ) ^ (D.R.f * ((D.R.rS + 1) * (2 * D.R.rS + 3))) *
    29|       (Formalism.L2.SG.LocVol.locOf X u u' ψ).volZZ
```

#### `res:P8.S4.R07.L5` (`WRONG`)
```lean
[def] Formalism.FourierDecayAlt.JCT.BuiltInputs  (Formalism/HermitianCurvature/StatementJCT.lean:63-84, dom=1)
    63| def BuiltInputs (C₄ C₆ : ℝ) (S : C.HidaSetting E Wp Wq)
    64|     (T : ∀ v : Fin S.f, D.LevTower S.G.k S.G.r (Wp (S.pl v)) (Wq (S.pl v)))
    65|     (f : ∀ v : Fin S.f, B.Mat S.G.k S.G.r → (Wq (S.pl v) →L[ℂ] Wp (S.pl v))) (χ : ℝ → ℝ)
    66|     (ν' : Fin S.f → Fin (2 * S.G.r + S.G.k + 1) → ℂ) (m₀ : Fin S.f → B.Mat S.G.k S.G.r)
    67|     (top : ∀ v : Fin S.f, (B.Mat S.G.k S.G.r → (Wq (S.pl v) →L[ℂ] Wp (S.pl v))) → List C.Letter → C.LPt → C.LPt → ℂ)
    68|     (L : ∀ v : Fin S.f, R.LevelData (MA.A (D.parOf S v) (MA.DQ (D.parOf S v))) (D.parOf S v).r)
    69|     (j : ∀ v : Fin S.f, M.Ty (D.parOf S v) → MA.SmQ (D.parOf S v).r (D.parOf S v).TT)
    70|     (lam : ∀ v : Fin S.f, Fin ((D.parOf S v).k + 2 * (D.parOf S v).r + 1) → ℝ) (c : LE.Cut) (Cm σ : Fin S.f → ℝ)
    71|     (Lw : ℕ → Fin S.f → ℝ) (Ll Ll' : ℕ → ℕ → Fin S.f → ℝ)
    72|     {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] (Vt : TB.Pt E → H) : Prop :=
    73|   1 ≤ S.l ∧ S.l + 2 ≤ S.G.k ∧ LevelsActual S T ∧ SlicesCC S T f χ ∧
    74|   (∀ v, D.TopPSD (T v) (f v) χ (D.AdmAt S v) (top v)) ∧
    75|   C.GridsOK S ∧
    76|   JC.WaveByPlaces S Lw ∧ JC.HidaCurvatureBarriers S Lw ∧
    77|   JC.LiftBelowTop S Ll ∧ JC.LiftTopDiag S Ll' ∧ JC.ThresholdsLift S Ll Ll' ∧
    78|   JC.SumFormConcrete S C₄ ∧
    79|   (∀ v, B.CkOn ⊤ (B.GV S.G.k S.G.r) (f v)) ∧
    80|   (∀ v, C₆ * ((S.G.k : ℝ) * S.Ntop * ((S.G.r : ℝ) + 1) ^ 2 + (S.Ntop : ℝ) ^ 2 * ((S.G.r : ℝ) + 1) ^ 2) ≤
    81|     S.cutHi v - S.cutLo v) ∧
    82|   (∀ v, JC.IsModelPlace S T f χ v (L v) (j v) (lam v) c (Cm v) (σ v)) ∧
    83|   VtTensor S T f ν' m₀ Vt

[def] Formalism.FourierDecayAlt.JC.LiftTopDiag  (Formalism/HermitianCurvature/StatementJC.lean:325-333, dom=1)
   325| def LiftTopDiag (S : C.HidaSetting E Wp Wq) (Lam' : ℕ → ℕ → Fin S.f → ℝ) : Prop :=
   326|   ∀ ε, 0 < ε → ∀ s, 2 ≤ s → s ≤ S.G.r + 1 → ∀ w ∈ S.base.Wall, S.base.cnt w + S.base.K ≤ S.base.Ntop →
   327|     ∃ θ : Finset (Fin S.f) → S.W → ℝ, (∀ B, TB.IsProb (S.base.Wb (S.base.cnt w + S.base.K)) (θ B)) ∧
   328|       ∀ Y : Finset (TB.Pt E), (∀ h ∈ Y, TB.level h = S.G.r + 1 - s) → ∀ κ, TB.PSDOn Y κ →
   329|         ∀ t : E, t ≠ 0 → ∀ B : Finset (Fin S.f),
   330|           (S.base.Nst ε (S.G.r + 1) s w Y κ t t).re ≤
   331|             (∏ v ∈ B, (S.base.av v t * Lam' (S.G.r + 2 - s) s v) ^ (2 * S.base.K)) *
   332|               ∑ w' ∈ S.base.Wb (S.base.cnt w + S.base.K), θ B w' * (S.base.Nst ε (S.G.r + 1) s w' Y κ t t).re

[def] Formalism.FourierDecayAlt.JC.ThresholdsLift  (Formalism/HermitianCurvature/StatementJC.lean:334-338, dom=1)
   334| def ThresholdsLift (S : C.HidaSetting E Wp Wq) (abelian₂ Lam' : ℕ → ℕ → Fin S.f → ℝ) : Prop :=
   335|   (∀ b s, 1 ≤ b → 1 ≤ s → b + s ≤ S.G.r + 1 → ∀ v, 0 ≤ abelian₂ b s v ∧ abelian₂ b s v ≤ S.base.szL b s v) ∧
   336|   (∀ s, 2 ≤ s → s ≤ S.G.r + 1 → ∀ v,
   337|     0 ≤ Lam' (S.G.r + 2 - s) s v ∧ 2 * Lam' (S.G.r + 2 - s) s v ≤ S.base.szL (S.G.r + 2 - s) s v)
```

#### `res:P8.S4.R07.L7` (`WRONG`)
```lean
[def] Formalism.FourierDecayAlt.KB.ArchimedeanUniformConstantsCompactSupport  (Formalism/HermitianCurvature/ArchimedeanUniformConstantsCompactSupport.lean:25-46, dom=1)
    25| def ArchimedeanUniformConstantsCompactSupport : Prop :=
    26|   P5.ThmPActualCpt → JC.RadialModuleForm → JC.PosDensityCpt → JC.FormLevSesqMM → JC.ThmPModuleOfActualCpt →
    27|   D.MuRHaar → MA.LemmaEModel → JCT.LevelsActualBuilt → JCT.SlicesCCBuilt → JCT.ModelPlaceBuilt2 → Top.TopPSDT →
    28|   BuiltBounds2Cpt →
    29|   ∀ Cb : ℝ, ∃ C₆ Cc C₄ : ℝ, 0 < C₆ ∧ 1 ≤ C₄ ∧ ∀ (E : Type) [Field E] [NumberField E] [IsCMField E]
    30|     (Wp Wq : InfinitePlace E → Type)
    31|     [∀ x, NormedAddCommGroup (Wp x)] [∀ x, InnerProductSpace ℂ (Wp x)]
    32|     [∀ x, NormedAddCommGroup (Wq x)] [∀ x, InnerProductSpace ℂ (Wq x)]
    33|     [∀ x, FiniteDimensional ℂ (Wp x)] [∀ x, FiniteDimensional ℂ (Wq x)]
    34|     (S : C.HidaSetting E Wp Wq) (p : ∀ v, Pl (D.parOf S v) (Wp (S.pl v)) (Wq (S.pl v)))
    35|     (f : ∀ v : Fin S.f, B.Mat S.G.k S.G.r → (Wq (S.pl v) →L[ℂ] Wp (S.pl v))) (χ : ℝ → ℝ) (A₀ : ℝ)
    36|     (c : LE.Cut) (H : Type) [NormedAddCommGroup H] [InnerProductSpace ℂ H] (Vt : TB.Pt E → H),
    37|     IsLeadingFormPlace Cb Cc S p f χ A₀ → JCT.SliceBudget S A₀ → c.χ = χ →
    38|     (∀ v, C₆ * ((S.G.k : ℝ) * S.Ntop * ((S.G.r : ℝ) + 1) ^ 2 + (S.Ntop : ℝ) ^ 2 * ((S.G.r : ℝ) + 1) ^ 2) ≤
    39|       S.cutHi v - S.cutLo v) →
    40|     JCT.VtTensor S (plT S p) f (plν S p) (plm S p) Vt →
    41|     ∃ (L : ∀ v : Fin S.f, R.LevelData (MA.A (D.parOf S v) (MA.DQ (D.parOf S v))) (D.parOf S v).r)
    42|       (j : ∀ v : Fin S.f, M.Ty (D.parOf S v) → MA.SmQ (D.parOf S v).r (D.parOf S v).TT)
    43|       (lam : ∀ v : Fin S.f, Fin ((D.parOf S v).k + 2 * (D.parOf S v).r + 1) → ℝ) (Cm σ : Fin S.f → ℝ),
    44|       (∀ v, JC.IsModelPlace S (plT S p) f χ v (L v) (j v) (lam v) c (Cm v) (σ v)) ∧
    45|       ∀ Kr hK0 Th e, PB.RealInputs (S.mkData Kr hK0 Th e) C₄ (∏ v, JCT.jvModel S j Cm v) Vt

[def] Formalism.FourierDecayAlt.JCT.SliceBudget  (Formalism/HermitianCurvature/StatementJCT.lean:165-169, dom=1)
   165| def SliceBudget (S : C.HidaSetting E Wp Wq) (A₀ : ℝ) : Prop :=
   166|   ∀ v, ∀ i ≤ S.G.r,
   167|     9 * ((i : ℝ) + 1) * (P5.Auser (D.parOf S v) S.Ntop + 1) + (S.Ntop : ℝ) * (1 + 3 * ((S.G.r : ℝ) + 1)) * i +
   168|       (6 * (i : ℝ) + 3 * ((S.G.r : ℝ) + 1)) * (P5.mmUser (D.parOf S v) S.Ntop : ℝ) ≤ A₀

[def] Formalism.FourierDecayAlt.JC.IsModelPlace  (Formalism/HermitianCurvature/StatementJC.lean:117-132, dom=1)
   117| def IsModelPlace (S : C.HidaSetting E Wp Wq) (T : ∀ v : Fin S.f, D.LevTower S.G.k S.G.r (Wp (S.pl v)) (Wq (S.pl v)))
   118|     (f : ∀ v : Fin S.f, B.Mat S.G.k S.G.r → (Wq (S.pl v) →L[ℂ] Wp (S.pl v))) (χ : ℝ → ℝ) (v : Fin S.f)
   119|     (L : R.LevelData (MA.A (D.parOf S v) (MA.DQ (D.parOf S v))) (D.parOf S v).r)
   120|     (j : M.Ty (D.parOf S v) → MA.SmQ (D.parOf S v).r (D.parOf S v).TT)
   121|     (lam : Fin ((D.parOf S v).k + 2 * (D.parOf S v).r + 1) → ℝ) (c : LE.Cut) (Cm σ : ℝ) : Prop :=
   122|   c.χ = χ ∧ 0 < Cm ∧ 0 < σ ∧
   123|   MA.HidaSetting (D.parOf S v) (S.l + 1) L lam (S.cutLo v) (S.cutHi v) ∧
   124|   MA.JDecay (D.parOf S v) L j (2 * S.Ntop + 2) ∧ MA.JAdj (D.parOf S v) L j (2 * S.Ntop + 2) ∧
   125|   MA.JEigen (D.parOf S v) j lam ∧
   126|   (∀ ε, 0 < ε → ∀ a : List C.Letter, D.AdmAt S v a →
   127|     C7.principalHermitianLattice (T v).base (M.sgn (D.parOf S v) (S.l + 1)) a (D.cutF (T v).base χ (f v) ε) =
   128|       ((Cm * MA.cutoffEnergyForm (D.parOf S v) (S.l + 1) j c (σ * ε) a : ℝ) : ℂ)) ∧
   129|   ∀ Lb : ℝ, ∀ a : List C.Letter, D.AdmAt S v a →
   130|     (MA.sysQ (D.parOf S v) (S.l + 1) L j lam (S.cutLo v) (S.cutHi v) Lb c S.Ntop).admitted a ∧
   131|     (MA.sysQ (D.parOf S v) (S.l + 1) L j lam (S.cutLo v) (S.cutHi v) Lb c S.Ntop).size a = S.sizeAt v a
```

#### `res:P8.S4.R07.L8` (`DEVIATION`)
```lean
[def] Formalism.L2.SG.RealObj.BuiltFromX  (Formalism/LocalToGlobal/SiegelLatticeTheory/ClosedLocalOrbits/RealObj.lean:430-452, dom=1)
   430| def BuiltFromX (S : Formalism.FourierDecayAlt.C.HidaSetting D.host.E Wp Wq) (u u' : D.what₂.Word)
   431|     (T : ∀ j : Fin S.f, Formalism.FourierDecayAlt.D.LevTower S.G.k S.G.r (Wp (S.pl j)) (Wq (S.pl j)))
   432|     (_f : ∀ j : Fin S.f, Formalism.FourierDecayAlt.B.Mat S.G.k S.G.r → (Wq (S.pl j) →L[ℂ] Wp (S.pl j)))
   433|     (τ : Fin S.f ≃ InfinitePlace X.B.I.F)
   434|     (Q : ∀ _ : InfinitePlace X.B.I.F, Matrix (Fin X.B.I.n) (Fin (2 * S.G.r + S.G.k + 1)) ℂ)
   435|     (Qi : ∀ _ : InfinitePlace X.B.I.F, Matrix (Fin (2 * S.G.r + S.G.k + 1)) (Fin X.B.I.n) ℂ)
   436|     (eP : ∀ v, Wp (S.pl (τ.symm v)) ≃ₗᵢ[ℂ] X.Vloc u v) (eQ : ∀ v, Wq (S.pl (τ.symm v)) ≃ₗᵢ[ℂ] X.Vloc u' v) : Prop :=
   437|   ∀ v, IsTransp X v (S.g : ℝ) S.G.k S.G.r (Q v) (Qi v) ∧
   438|     (T (τ.symm v)).base.z = Qi v *ᵥ Formalism.L2.SG.HidaSetting.rv X.B.I v (X.zR u) ∧
   439|     (T (τ.symm v)).base.z' = Qi v *ᵥ Formalism.L2.SG.HidaSetting.rv X.B.I v (X.zR u') ∧
   440|     (∀ m, (T (τ.symm v)).base.π m = ((eP v).symm.toContinuousLinearEquiv : X.Vloc u v →L[ℂ] _).comp
   441|       ((X.piLoc u v (matQ (X.B.I.ε v) (X.wfr u v) (Q v * m * Qi v))).comp
   442|         ((eP v).toContinuousLinearEquiv : _ →L[ℂ] X.Vloc u v))) ∧
   443|     (∀ m, (T (τ.symm v)).base.π' m = ((eQ v).symm.toContinuousLinearEquiv : X.Vloc u' v →L[ℂ] _).comp
   444|       ((X.piLoc u' v (matQ (X.B.I.ε v) (X.wfr u' v) (Q v * m * Qi v))).comp
   445|         ((eQ v).toContinuousLinearEquiv : _ →L[ℂ] X.Vloc u' v))) ∧
   446|     (T (τ.symm v)).base.μG = (Formalism.REAL.muG (X.B.I.ε v)).map (fun γ => Matrix.of.symm (trG (Q v) (Qi v) γ)) ∧
   447|     (∃ μS : Measure (Formalism.REAL.UJ (X.B.I.ε v)),
   448|       IsHaarLoc {γ | trG (Q v) (Qi v) γ ∈ Formalism.QuantumDeterminants.Sset S.G.k S.G.r (T (τ.symm v)).base.z} μS ∧
   449|       μS.map (fun γ => Matrix.of.symm (trG (Q v) (Qi v) γ)) =
   450|         ((T (τ.symm v)).base.μN.prod (T (τ.symm v)).base.μW).map
   451|           (fun p => Matrix.of.symm (Matrix.of p.1 * Matrix.of p.2)))

[def] Formalism.L2.SG.RealObj.IsTransp  (Formalism/LocalToGlobal/SiegelLatticeTheory/ClosedLocalOrbits/RealObj.lean:412-418, dom=1)
   412| def IsTransp (v : InfinitePlace X.B.I.F) (g : ℝ) (k r : ℕ) (Q : Matrix (Fin X.B.I.n) (Fin (2 * r + k + 1)) ℂ)
   413|     (Qi : Matrix (Fin (2 * r + k + 1)) (Fin X.B.I.n) ℂ) : Prop :=
   414|   Qi * Q = 1 ∧ Q * Qi = 1 ∧ Qᴴ * Formalism.REAL.Jm (X.B.I.ε v) * Q = Formalism.QuantumDeterminants.Hpk k r ∧
   415|   ∀ (a : Fin r) (b : Fin D.R.rS), (a : ℕ) = b →
   416|     Q *ᵥ Pi.single (Formalism.QuantumDeterminants.eI k r a) 1 = cTor g r a • Formalism.L2.SG.HidaSetting.rv X.B.I v (X.eR b) ∧
   417|     Q *ᵥ Pi.single (Formalism.QuantumDeterminants.esI k r a) 1 = (star (cTor g r a))⁻¹ • Formalism.L2.SG.HidaSetting.rv X.B.I v (X.fR b)
```

## PROOF REVIEW

Every new proof (`L19`--`L25`) and every modified proof (`L16`, `L18`, `L6`, `L5`, `L7`, `L8`, `R07`) was checked against the Lean proof bodies (`rhq.py src` and `rhx.py kids`). All 285 `\LeanRef` pointers resolve in `analysis/index/decls.sqlite`. Neither of the two fully closed items — former (L8) (`top_lift_exists`, `L20`--`L21`) and former (L10) (`energy_compact_test_bound`, `L25`) — is a disguised outline; every mathematical defect found in the closer's proofs was directly repairable on the page (7 proofs repaired: `L20`, `L22`, `L23`, `L24`, `L25`, `L18`, `L5`).

### Severity counts (closer's work BEFORE referee repairs)
- **Blockers (10):** the 10 `WRONG` statements audited above (`L3`, `L16`, `L20`, `L22`, `L23`, `L24`, `L25`, `L18`, `L5`, `L7`), including the flipped exponent sign in `L25` proof (ii)(a), the wrong constant `\kappa_g` in `L25`(iii) & proof Step 2, the misread `localVolumeArchimedean` in `L3`(f) and `L25`(ii)(d)/Step 3, the inverted quantifier order in `L23`, the `G(g)<0` gap in `L24`(i), and the scalar-vs-operator-valued `\Phi_0` in `L22`(iv).
- **Majors (3):**
  1. `res:P8.S4.R07.L22` proof (iv)(a): compressed `kloosterman_density` (`dom=54`, `PBJ.Asm.main`) into a single parenthetical phrase; expanded on the page to the actual strong-induction argument (`PBJ.Asm.main`, `PBJ.freeze_last_entry`, `PBJ.block_orbital_integral_multiple`, `PBJ.Asm.kloosterman_density_of_parts`).
  2. `res:P8.S4.R07.L25` proof (ii)(b): omitted the explicit typed-place exponent arithmetic and `VolUT.typ_arith` / `MSTypP.T_cong` steps; expanded on the page to show `\mathrm{vol}_{ZZ,v}=g_v^{-3(r_S+1)^2}` (`volUZZAt_of`), `\mathrm{vol}^{\rm unit}_v=g_v^{-r_S(r_S+1)}` (`volume_deep_congruence_of_fubini`), and ratio `g_v^{3(r_S+1)^2-r_S(r_S+1)}=g_v^{(r_S+1)(2r_S+3)}` (`volU_ratio`).
  3. `res:P8.S4.R07.L8` statement (`DEVIATION`): left `BuiltFromX` / `IsTransp` unexpanded; unpacked in the statement.
- **Minors (3):**
  1. `res:P8.S4.R07.L21` statement (`DEVIATION`): unnecessary "admissible" on `P`; removed.
  2. `res:P8.S4.R07.L24`(iv)(b): oxymoron "holds unconditionally modulo"; changed to "holds given".
  3. `rem:P8.S4.R07.ledger` item (L1): capitalization typo `...PosCoreQ` (does not exist in Lean); fixed to `...PBE.posCoreQ`.

### Verbatim Lean Evidence for Proof Repairs

#### `L22`(iv)(a) Kloosterman density expansion (`PBJ.Asm.main`)
```lean
[theorem] Formalism.FourierDecayAlt.P.PBJ.Asm.main  (Formalism/HermitianCurvature/HermitianCurvatureProofs/KloostermanDensityOfParts.lean:294-394, dom=13)
   294| theorem main (hFub : FubTop) (hFr : FreezeLast) (hOL : OmLongTop) (hOB : OmBlockTop) (β : ℂ) (hβ : β ≠ 0) :
   295|     ∀ (n : ℕ) (V : Type) [NormedAddCommGroup V] [NormedSpace ℂ V] [CompleteSpace V] (Ψ : G.Mat n → V), KCls Ψ →
   296|     (∀ d : Fin n → ℂ, (∀ a, d a ≠ 0) → U.PhiTop (p
        (declaration spans 100 lines)

[theorem] Formalism.FourierDecayAlt.P.PBJ.freeze_last_entry  (Formalism/HermitianCurvature/HermitianCurvatureProofs/BlockTwoDiagonalZeroSize.lean:454-458, dom=35)
   454| theorem freeze_last_entry : FreezeLast
        (declaration spans 4 lines)

[theorem] Formalism.FourierDecayAlt.P.PBJ.block_orbital_integral_multiple  (Formalism/HermitianCurvature/HermitianCurvatureProofs/SymmetricScalarBlockMatrixOneZero.lean:393-404, dom=1)
   393| theorem block_orbital_integral_multiple : OmBlockTop
        (declaration spans 11 lines)

[theorem] Formalism.FourierDecayAlt.P.PBJ.Asm.kloosterman_density_of_parts  (Formalism/HermitianCurvature/HermitianCurvatureProofs/KloostermanDensityOfParts.lean:397-400, dom=15)
   397| theorem kloosterman_density_of_parts : KloostDensOfParts
        (declaration spans 3 lines)
```

#### `L25` proof (ii)(a)--(b) ordinary exponent sign and typed-place exponent arithmetic
```lean
[theorem] Formalism.L2.SG.Pf.NcVal.volOrd_body  (Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/RankPointCounts/DualFamilyCounting/NcValVolOrdA.lean:216-271, dom=12)
   216| theorem volOrd_body {D : D7} (X : HidaSetting D) (u u' : D.what₂.Word) (ψ : AddChar (AF X.B.I.F) ℂ)
   217|     (hN : SdNormDV X ψ) (hB : BoxScaleL) :
   218|     ∀ v : PlX X, ¬ TypAt X v →
   219|       localVolumeUnit X ψ v / ZZX X u u' ψ v =
   220|         absV v (dV v) ^ (-(((D.R.rS : ℝ) + 1) * (8 * (D.R.rS : ℝ) ^ 2 + 10 * D.R.rS + 3) / 3))
        (declaration spans 55 lines)

[theorem] Formalism.L2.SG.Pf.NcVal.VolUT.typ_arith  (Formalism/PeriodIntegrals/UnitaryGroupMassFormula/ValuationLocalVolumes/VolUTyp.lean:91-103, dom=14)
    91| theorem typ_arith (v : PlX X) (hv : TypAt X v) :
    92|     absV v (gAt X v : Fv X.B.I.F v) = (gAt X v : ℝ)⁻¹ ∧ Valued.v (dV v) = 1 ∧ absV v (dV v) = 1
        (declaration spans 12 lines)

[theorem] Formalism.L2.S.Pv.MSTypP.T_cong  (Formalism/LocalToGlobal/SiegelLatticeTheory/TraceIntegralEstimates/MSTypP.lean:24-28, dom=1)
    24| theorem T_cong {D : D7} (u u' : D.what₂.Word) :
    25|     (D.mem u).A.T ≡ (D.mem u').A.T [MOD (Formalism.MainNotions.S.Lat.gS D) ^ 2]
        (declaration spans 4 lines)
```
```lean
[theorem] Formalism.L2.SG.Pf.NcVal.volUZZAt_of  (Formalism/PeriodIntegrals/UnitaryGroupMassFormula/ValuationLocalVolumes/VolumeDeepCongruenceOfFubini.lean:83-102, dom=1)
    83| theorem volUZZAt_of (v : PlX X) (hv : TypAt X v)
    84|     (hA : VolTAff (E := X.B.I.E) ψ v (gAt X v) (Fin (D.R.rS + 1) × Fin (D.R.rS + 1)))
    85|     (hL : VolTLocPres (E := X.B.I.E) ψ v D.R.rS)
    86|     (hH : VolTHermCnt X.B.I.cm.sig ψ v (gAt X v) D.R.rS)
    87|     (hC : VolTTFCong X u u' v) : VolTZZAt X u u' ψ v := by
    88|   unfold VolTZZAt ZZX volS
    89|   rw [if_pos hv]
    90|   have hset : ZZTyp X.B.I.cm.sig v (gAt X v) D.R.rS (TFv X u v) (TFv X u' v) =
    91|       {z | (fun p => locZ (E := X.B.I.E) v z p.1 p.2) ∈
    92|         {w | (fun p => (w p - TFv X u v p.1 p.2) * sc (E := X.B.I.E) v (gAt X v : Fv X.B.I.F v)⁻¹) ∈
    93|           VolTW X.B.I.cm.sig v (gAt X v) D.R.rS
    94|             (fun i j => (TFv X u' v i j - TFv X u v i j) * sc (E := X.B.I.E) v (gAt X v : Fv X.B.I.F v)⁻¹)}} := by
    95|     rfl
    96|   rw [hset, hL, hA, hH _ hC]
    97|   simp only [Fintype.card_prod, Fintype.card_fin]
    98|   rw [ENNReal.toReal_mul, ENNReal.toReal_inv, ENNReal.toReal_inv, ENNReal.toReal_pow, ENNReal.toReal_pow,
    99|     ENNReal.toReal_natCast, zpow_neg, zpow_natCast, ← mul_inv, ← pow_add]
   100|   congr 2
   101|   ring

[theorem] Formalism.L2.SG.Pf.NcVal.volume_deep_congruence_of_fubini  (Formalism/PeriodIntegrals/UnitaryGroupMassFormula/ValuationLocalVolumes/VolumeDeepCongruenceOfFubini.lean:103-110, dom=2)
   103| theorem volume_deep_congruence_of_fubini (v : PlX X) (hv : TypAt X v)
   104|     (hE : VolTUOEq (E := X.B.I.E) v (gAt X v) D.R.rS)
   105|     (hP : VolTProdU (E := X.B.I.E) ψ v (gAt X v) D.R.rS)
   106|     (hO : VolTOne (E := X.B.I.E) ψ v (UIdx D.R.rS)) : VolumeDeepCongruenceSubgroup X ψ v := by
   107|   unfold VolumeDeepCongruenceSubgroup localVolumeUnit volU
   108|   rw [if_pos hv, hE, hP, hO, one_mul, ENNReal.toReal_inv, ENNReal.toReal_pow, ENNReal.toReal_natCast,
   109|     volU_two_card_uidx, zpow_neg, zpow_natCast]

[theorem] Formalism.L2.SG.Pf.NcVal.volU_ratio  (Formalism/PeriodIntegrals/UnitaryGroupMassFormula/ValuationLocalVolumes/VolumeDeepCongruenceOfFubini.lean:68-76, dom=2)
    68| theorem volU_ratio (v : PlX X) (hZ : VolTZZAt X u u' ψ v) (hU : VolumeDeepCongruenceSubgroup X ψ v) :
    69|     localVolumeUnit X ψ v / ZZX X u u' ψ v = (gAt X v : ℝ) ^ ((D.R.rS + 1) * (2 * D.R.rS + 3)) := by
    70|   rw [hU, hZ]
    71|   have hg : (gAt X v : ℝ) ≠ 0 := by exact_mod_cast (volU_gAt_pos X v).ne'
    72|   rw [← zpow_sub₀ hg, ← zpow_natCast]
    73|   congr 1
    74|   push_cast
    75|   ring
```

#### `rem:P8.S4.R07.ledger` item (L1) exact Lean name (`PBE.posCoreQ`)
```lean
[theorem] Formalism.FourierDecayAlt.P.PBE.posCoreQ  (Formalism/HermitianCurvature/HermitianCurvatureProofs/PosCoreQ.lean:15-303, dom=1)
    15| theorem posCoreQ : ∃ Cc : ℝ, 0 ≤ Cc ∧
    16|   ∀ (k ph n ρ : ℕ) (Wp Wq : Type) [NormedAddCommGroup Wp] [InnerProductSpace ℂ Wp]
    17|     [NormedAddCommGroup Wq] [InnerProductSpace ℂ Wq] [FiniteDimensional ℂ Wp] [FiniteDimensional ℂ Wq]
    18|     (z z' : Fin (2 * (ph + (n + 1) + ρ) + k + 1) → ℂ), inWb k (ph + (n + 1) + ρ) z → inWb k (ph + (n + 1) + ρ) z' →
    19|     ∀ (Θ : B.DiffOp k (ph + (n + 1) + ρ) Wp Wq) (o κ : ℕ), U.InDD k (ph + (n + 1)) ρ o κ Θ →
    20|     ∀ (χ : ℝ → ℝ) (A₀ ε : ℝ), C6.IsCut0 χ → 0 < ε →
    21|     ∀ (σ : Equiv.Perm (Fin ph)) (d : Fin ph → ℂ) (t : ℂ), (∀ i, d i ≠ 0) → t ≠ 0 →
    22|     ∀ (As mm : ℕ) (A : ℝ), o ≤ As → κ + (ph + (n + 1)) * o ≤ As → mm ≤ As →
    23|       (2 * (ph + (n + 1) + ρ) + k + 1) ^ 3 ≤ As →
    24|       A ≤ 128 * (((ph + (n + 1) + ρ : ℕ) : ℝ) + 1) ^ 3 * (As : ℝ) →
    25|       Cc * (((ph + (n + 1) + ρ : ℕ) : ℝ) + 1) ^ 4 * (As : ℝ) ≤ A₀ →
    26|       ∃ ε' K : ℝ, 0 < ε' ∧ 0 ≤ K ∧
    27|       ∀ (f : B.Mat k (ph + (n + 1) + ρ) → (Wq →L[ℂ] Wp)) (c : ℝ), B.CCle A₀ (3 * As) f c →
    28|       ∀ F : B.Mat k (ph + (n + 1) + ρ) → (Wq →L[ℂ] Wp),
    29|         (∀ g ∈ B.GV k (ph + (n + 1) + ρ), U.DjU k (ph + (n + 1)) ρ g ≠ 0 →
    30|           F g = B.opApply Θ (fun x => ((χ (Gf k (ph + (n + 1) + ρ) z z' x / ε) : ℝ) : ℂ) • f x) g) →
    31|         B.CCle A mm (fun γ => U.PhiFun (p
        (declaration spans 288 lines)
```

## LEDGER REMARKS

One Ledger remark remains after Pass 3 (`rem:P8.S4.R07.ledger`), reduced from 8 items to 6 narrowed deep analytic leaves after completely closing former items (L8) (`top_lift_exists`, `L20`--`L21`) and (L10) (`energy_compact_test_bound`, `L25`). All 65 `\texttt` declaration pointers inside `rem:P8.S4.R07.ledger` resolve in `decls.sqlite` after fixing `...PosCoreQ` -> `...PBE.posCoreQ` in (L1).

- **(L1)** Quantitative slice bound for below-top convergence (`Formalism.FourierDecayAlt.P.PBE.sliceQ`, via `...PBE.lev0Q`, `...PBE.levQ`, `...PBE.posCoreQ`; cone ~4,800, shared with (L6)). Remains because the quantitative `C^A_m` slice-regularity cone is deep and shared across Part VIII.
- **(L2)** Local wave and lift bounds (LW), (LL) at a real place for compactly supported coefficients (`...PBASM.waveLocB_of_cpt`, cone ~11,000; `...PBASM.liftLocB_of_cpt`, cone ~10,000; via `pStdC_of`, `radial_head`, `pb_headTop_of_mkTop`, `top_truncation_of_averages`, `degree_of_lift_pairing`). Remains as a ~10,000+ shared cone.
- **(L3)** Hermitian-curvature vanishing leaf of the top degree bound (`Formalism.FourierDecayAlt.P.phi_zero_hermitian_curvature`, 482 dom, cone ~9,400; via `pbi_sectionExists_proof`, `fibre_integral_smooth`, `fibre_integral_cells`). Remains as the sole leaf left of (L3) after `L22` proved all five surrounding steps.
- **(L4)** Three remaining analytic leaves for local germs: `kernel_continuity_built` (cone ~5,500), `germ_at_place` (49 dom, cone ~7,500, bridging to Theorem U `P8.S4.R30`), and `GermRateSplit.top_core` (18 dom, cone ~7,400). Remains after `L24` proved positivity, integral-form reduction, third-difference uniform decay, Kolmogorov fibre realisation, and the germ rate split.
- **(L6)** Two remaining analytic inputs of built settings (`levels_of_built_setting`, cone ~4,000, via `normalFormFromModule_statement`/`theorem_S_ring`; and `slices_finite_regularity_built`, cone ~1,700, via `posCore`/`corollary_u2_germ_hypothesis`/`compactly_supported_banach_model`/`corollary_u1_truncated_alt`). Remains after `L19` proved the other four leaves of former (L6).
- **(L9)** The carrier construction (`GlobalTheory.CarrierGap.xLeavesP_of_pinsPG`, cone ~10,600; `xPinsP_ofG`; `CarrierXAll.carrierDataBuilt_of_hyp`, 142 dom, cone ~18,600). Remains as a ~18,600-declaration global/local carrier assembly cone.

## CHANGED OR ADDED RESULTS

All 13 numbered results whose statements were changed or which were added in Pass 3 (after both closer and referee; note that `res:P8.S4.R07` and `res:P8.S4.R07.L6` had proof-only updates and unchanged statements):

- `res:P8.S4.R07.L3` (changed — statement repaired by closer and referee)
- `res:P8.S4.R07.L19` (added — Pass 3 closer; verified EXACT)
- `res:P8.S4.R07.L16` (changed — statement updated by closer and repaired by referee)
- `res:P8.S4.R07.L20` (added — Pass 3 closer; statement and proof repaired by referee)
- `res:P8.S4.R07.L21` (added — Pass 3 closer; statement repaired by referee)
- `res:P8.S4.R07.L22` (added — Pass 3 closer; statement and proof repaired by referee)
- `res:P8.S4.R07.L23` (added — Pass 3 closer; statement and proof repaired by referee)
- `res:P8.S4.R07.L24` (added — Pass 3 closer; statement and proof repaired by referee)
- `res:P8.S4.R07.L25` (added — Pass 3 closer; statement and proof repaired by referee)
- `res:P8.S4.R07.L18` (changed — statement updated by closer and repaired by referee)
- `res:P8.S4.R07.L5` (changed — statement updated by closer and repaired by referee)
- `res:P8.S4.R07.L7` (changed — statement updated by closer and repaired by referee)
- `res:P8.S4.R07.L8` (changed — statement updated by closer and repaired by referee)

## CHANGED BY THE REFEREE

`res:P8.S4.R07.L3`
`res:P8.S4.R07.L16`
`res:P8.S4.R07.L20`
`res:P8.S4.R07.L21`
`res:P8.S4.R07.L22`
`res:P8.S4.R07.L23`
`res:P8.S4.R07.L24`
`res:P8.S4.R07.L25`
`res:P8.S4.R07.L18`
`res:P8.S4.R07.L5`
`res:P8.S4.R07.L7`
`res:P8.S4.R07.L8`

## REQUESTS TO OTHER FILES

1. **`paper/tex/reviews/label_index.tsv`**: add the seven new Pass 3 lemma labels `res:P8.S4.R07.L19` through `res:P8.S4.R07.L25` (all located in `P8_S4_f.tex`).
2. **`paper/tex/sections/P8_S5_b.tex`**: can now cite `res:P8.S4.R07.L25`(ii) for the finite-place volume ratios, Euler-product convergence (`prodConv_holds`), and mass identity (`lemmaMSStd_holds`), which are proved unconditionally here.
3. **`paper/tex/sections/P8_S5_c.tex` (`res:P8.S5.R06.L3`)**: check whether the mass-datum table there also interprets the obfuscated Lean field `LocVol.locOf.localVolumeArchimedean := ∏' v : OrdX X, localVolumeUnit X ψ v.1` as an "archimedean volume"; it is actually the product of unit local volumes over the **ordinary finite places** (`OrdX X`), paired with `localVolumeAtPlace` over the **typed finite places** (`TypX X`) — now corrected in `P8_S4_f.tex` (`res:P8.S4.R07.L3`(f) and `res:P8.S4.R07.L25`(ii)(d)).
