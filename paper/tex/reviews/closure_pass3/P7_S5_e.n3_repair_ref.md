# Audit N3 Repair Referee Report — `P7_S5_e.tex`

Independent blind-unfolding referee audit of the Audit N3 repair of `E:/Riemann Hypothesis/paper/tex/sections/P7_S5_e.tex`.
Blind unfolding notes written prior to reading `P7_S5_e.tex`, `P7_S5_e.evidence.md`, `P7_S5_e.n3_repair.md`, or `audit_N3_sample.md`: `E:/Riemann Hypothesis/paper/tex/build/scratch_ref_n3_P7_S5_e/blind_lean_notes.md`.

## STATEMENT AUDIT

Verdicts below describe the N3 repairer's printed statements **before** this referee's fixes (`5` results audited: `3` `EXACT`, `2` `DEVIATION`, `0` `WRONG`, `0` `NOT CHECKED`).

| Label | First Lean root | Verdict (before referee fix) | Findings & referee resolution |
|---|---|---|---|
| `res:P7.S5.R19.D2` | `Formalism.L2.Ker.KerEntTied` | **DEVIATION** | Audit N3 fixes (`PairOK` invertibility over $Q_v$, concrete `\mathrm{len}_v` in `\eqref{eq:P7.S5.R19.len}`, concrete `pendT` construction in part~(d)) were applied. However, part~(c) introduced `F_j` without naming its pullback `F^{\rm ZA}_j`, used the single symbol `\Theta_j` in `(Law)`, `(LawIn)` and `(Xi)`, and explicitly defined `\Theta_j` in `(Xi)` as the pending theta series of `\mathfrak Y(S)` (`S.Y.ThF = thFN (thGeo (thFOf FrecG))`), whereas Lean `Joint.At.Law` (`KapLawLt`) and `Lt.LawInLt` (`StabLawLt`) apply to the unextended pulled-back series `thFOf (FrecG ...)`. Also line 67 wrote "evaluating ... at $0$" instead of taking the Taylor series at $0$ (`serP lam`), and part~(d) simplified `beC` using $l_{\mathsf g_1}(\exp_{\mathsf g_1}(X))=X$ without noting that goodness is used. **Fixed in place**: defined $F^{\rm ZA}_j$ vs $\Theta_j$ explicitly in `D2`~(c), stated `(Law)` and `(LawIn)` for $F^{\rm ZA}_j$ and `(Xi)` for $\Theta_j$, stated the exact Taylor-series and Lubin--Tate unit rescaling `(u_g \epsilon)^{-1}` (`ltC`) in `D2`~(c), and stated the exact `beC` formula in `D2`~(d). |
| `res:P7.S5.R19.D3` | `GlobalTheory.TwV.Lt.CurveEx` | **EXACT** | `(CE)` matches `GlobalTheory.TwV.Lt.CurveEx` field-for-field (`IsCurveIdeal`, `IsDiscriminantTwelfthRootOfIdealLattice`, `IsChi`, `Coprime (absNorm cc) p`, `5 ≤ p`, `InertK`, `LTIso`, `CurveIn`). `(AE2)` matches `GlobalTheory.TwV.Lt.AdmAtEnt2` parameter-by-parameter and hypothesis-by-hypothesis (and with the `D2`~(c) fix, `(LawIn)` and `(Xi)` match `LawInLt` and `XiIn` unambiguously). |
| `res:P7.S5.R19.L25` | `GlobalTheory.T.homLattice_volume_completion_splitPlace` | **EXACT** | Concrete `\mathrm{len}_v` and `\mathrm{volE}_v` are defined directly in the statement and cross-referenced to `\eqref{eq:P7.S5.R19.len}`; quantifier order (`\exists \varphi` outside `\forall M,M',N,N',\mathcal S`), hypotheses (i)--(iii), indicator equivalence, relative index ratio `\mathrm{vol}_P`, and totality conventions match Lean verbatim. |
| `res:P7.S5.R19.L18` | `GlobalTheory.T.kernelSite_law_and_fixedCoordinateStabiliserLaw` | **DEVIATION** | Both Audit N3 issues (`PairOK` invertibility over $Q_v$ and concrete `\mathrm{len}_v`) were resolved, and `AllSites` scoping matches. However, before referee repair, `(Law)` and `(LawIn)` inherited the `D2`~(c) conflation of `\Theta_j` (`S.Y.ThF`) with `F^{\rm ZA}_j` (`thFOf (FrecG)`). **Resolved** by the `D2`~(c) fix above (and aligned in the proof of `L18`). |
| `res:P7.S5.R19.L22` | `Formalism.L2.PairingIndexBounds.Ent.pending_tuple_admissible` | **EXACT** | Matches `pending_tuple_admissible` (`IsFractionRing X.G.O X.G.Kf`, `F` an arbitrary family over all pairs `(component, tuple)`, concrete `pendT` constructed in `D2`~(d), conclusion `adm7 D X (pendT ...)` for every point $D$). |

### Verbatim `rhq.py` evidence for referee findings

```lean
[def] GlobalTheory.TwV.Joint.At.Law  (Development/AbelianVarietyTheory/Definitions/GaloisGeometry/JointCmpEmbeddingY.lean:166-170)
   166| def Joint.At.Law : Prop :=
   167|   letI := wittFractionAlgebraCp (D.what₂.places.resChar w)
   168|   letI := algKfC S.E.toCEmb
   169|   GlobalTheory.TwU.KapLawLt (sysS H X std) ℂ_[D.what₂.places.resChar w] (thFOf (sysS H X std) (hT.gat_pos u w hg)
   170|     (FrecG S.E.toCEmb (hT.gat_pos u w hg) (J.fd std) t.B t.χ S.lam (ssRec t u μ) (t.rd u μ).lev (J.xi0 std S.Xi) S.muT (ltC S.g S.hLT)))

[def] GlobalTheory.TwV.Lt.LawInLt  (Development/AbelianVarietyTheory/Definitions/GaloisGeometry/ThetaSeriesDataHypothesesBelowMaximalLevel.lean:92-101)
    92| def LawInLt (X : Sys p) [IsFractionRing X.G.O X.G.Kf] (hfin : ∀ j c, (X.Lv.lev j c).FinClasses) (E : CEmbC X.G)
    93|     {g : GL3Theta.G1 p} (hLT : LTIso g) (pos : (Σ v : X.Pl, Fin (X.G.P.n' v)) ≃ D.what₂.Tau)
    94|     (fd : FData X D) {cc : Ideal (𝓞 D.host.K)} {δ : ℂ} (B : Base D cc δ) (χ : TaylorLogMetric.IdE D → ℂ)
    95|     (lam : TaylorLogMetric.Qbar →+* ℂ_[p]) (SS : Finset (HeightOneSpectrum (𝓞 D.host.E))) (cl : ℕ)
    96|     (Ξ₀ : ∀ j, X.Lt j → X.Lt (j + 1) → Formalism.L2.Col.HomE D.host.E ((X.Pj j).m + 1) ((X.Pj (j + 1)).m + 1) → ℂ)
    97|     (muT : ℕ → (D.host.E ⊗[D.host.F] FiniteAdeleRing (𝓞 D.host.F) D.host.F)ˣ → ℂ) : Prop :=
    98|   letI := wittFractionAlgebraCp p
    99|   letI := algKfC E.toCEmb
   100|   StabLawLt X E.toCEmb hfin (thFOf X pos (FrecG E.toCEmb pos fd B χ lam SS cl Ξ₀ muT (ltC g hLT)))

[def] Formalism.L2.KerInert.AdmLoc.XiIn  (Formalism/LocalToGlobal/InertKernelTheory/StatementAdmAt.lean:45-53)
    45| def XiIn (X : Sys p) [IsFractionRing X.G.O X.G.Kf] (E : CEmbC X.G) (hfin : ∀ j c, (X.Lv.lev j c).FinClasses)
    46|     (hst : FinStab X.Lv) {g : GL3Theta.G1 p} (hLT : LTIso g) (pos : (Σ v : X.Pl, Fin (X.G.P.n' v)) ≃ D.what₂.Tau)
    47|     (fd : FData X D) {cc : Ideal (𝓞 D.host.K)} {δ : ℂ} (B : Base D cc δ) (χ : TaylorLogMetric.IdE D → ℂ)
    48|     (lam : TaylorLogMetric.Qbar →+* ℂ_[p]) (SS : Finset (HeightOneSpectrum (𝓞 D.host.E))) (cl : ℕ)
    49|     (Ξ₀ : ∀ j, X.Lt j → X.Lt (j + 1) → Formalism.L2.Col.HomE D.host.E ((X.Pj j).m + 1) ((X.Pj (j + 1)).m + 1) → ℂ)
    50|     (muT : ℕ → (D.host.E ⊗[D.host.F] FiniteAdeleRing (𝓞 D.host.F) D.host.F)ˣ → ℂ) : Prop :=
    51|   ∀ v, ∀ j < X.mm, letI := algKfC E.toCEmb
    52|     XiEx X ℂ_[p] (pendG X E hfin hst hLT pos fd B χ lam SS cl Ξ₀ muT).ThF v j

[def] Formalism.L2.G.Pend.beC  (Formalism/LocalToGlobal/GroupLattices/PendingLemmas/CoeffOneLNe.lean:83-85)
    83| def beC (ep : ℂ_[p]) : MvPowerSeries (Fin 2) ℂ_[p] :=
    84|   g.be (g.pt (C ep⁻¹ * X (0 : Fin 2))) (g.pt (C ep⁻¹ * X (1 : Fin 2)))

[def] Formalism.L2.PairingIndexBounds.F.ltC  (Formalism/LocalToGlobal/PairingIndexBounds/OrthogonalChartLevels/LtCNeZero.lean:11-12)
    11| def ltC (g : Formalism.MainNotions.GL3Theta.G1 p) (hLT : LTIso g) : ℂ_[p] := ((g.C.u : ℂ_[p]) * wToC p ((epOf hLT : (Formalism.L2.G.Pend.WW p)ˣ) : Formalism.L2.G.Pend.WW p))⁻¹

[def] Formalism.L2.KerInert.tPull  (Formalism/LocalToGlobal/InertKernelTheory/DefsInt.lean:29-32)
    29| def tPull (D : D7) (T : Tor D) {N N' : ℕ} (γ : Matrix (Fin N) (Fin N) D.host.E)
    30|     (γ' : Matrix (Fin N') (Fin N') D.host.E) (z : VC D N N') : VC D N N' :=
    31|   fun τ => (Matrix.conjTranspose (γ'.map (T.emb τ)) * (Matrix.of (z τ)) * γ.map (T.emb τ) : Matrix _ _ ℂ)
```

## PROOF REVIEW

All repaired and affected proofs were checked line-by-line against Lean proof bodies (`0` blockers, `3` majors found and fixed, `1` minor found and fixed):

- **`res:P7.S5.R19.D2`~(d) (`pendT` construction)**: Verified every formula against `beOf`, `beC`, `Pf`, `Qf`, `linF`, `bc`, `invF`, `thA`, `thF_frm`, `kapOf`, `resV`, `thFN`, `thGeo`, `chiN`, `delt`, `kapG`, `cA`, `actS`, `delF`, `polDel`, `subD`, `ySub`, `dyMat`, `YtMat`, `shiftI`, `exY`, `exT`, `numD`, `denD`, `divD`, `pairD`, `derAt`, `GoodDeg`. Every sign, transpose, adjugate, shift, exponent, and `max(\cdot, 0)` matches Lean character-for-character; refined `beC` (minor) to note the exact `g.add` expression before simplifying via goodness.
- **`res:P7.S5.R19.L15`~(a)**: Verified the repaired line against `GlobalTheory.isUnit_det_frameMatrix_ofCharts` (`IsUnit ((fdOfCharts ...).frM j La v).det` over `X.G.P.Qq v`). Sound and complete.
- **`res:P7.S5.R19.L25`**: Read `GlobalTheory.VolAt.vol_main`, `latAt_lattice`, `homLat_conj`, `Pj_m_succ`. Steps 1--3 are mathematically complete, exact, and every `\LeanRef` matches.
- **`res:P7.S5.R19.L18`**: Read `GlobalTheory.TwV.site_law_xiIn`, `GlobalTheory.TwU.LawAll.kapLawLt_frecG`, `GlobalTheory.TwU.pendT_ThF_lt_of_kapLawLt`, `GlobalTheory.XiGen.xiEx_theta_general`, and `Formalism.L2.KerInert.tPull`. Found **two major proof bugs** in the pre-referee text:
  1. Step 1 wrote `\Theta_{(c,\gamma L),\Lambda'}(Z) = c_\Xi \Theta_{(c,L),\Lambda'}(\gamma_0^{-1} Z)`, which is dimensionally invalid ($Z \in M_{N_{j+1}\times N_j}(\C)$, $\gamma_0 \in M_{N_j}(E)$) and disagrees with `tPull D (tor0 D cc δ) e 1 z = fun τ => z τ * e.map (T.emb τ)`. **Fixed** to `\Theta_{(c,\gamma L),\Lambda'}(Z) = c_\Xi \Theta_{(c,L),\Lambda'}(Z\,\gamma_0)`.
  2. Step 3 multiplied the complex analytic identity over `\C` by a `\C_p` scalar *before* transporting the Taylor series along `\lambda : \Qbar \to \C_p`, and Steps 1--3 conflated `F^{\rm ZA}_j` (`thFOf (FrecG)`) with `\Theta_j` of `\mathfrak Y(S)`. **Fixed** to transport Taylor coefficients along `\lambda` first, then multiply in `\C_p`, apply `(Away)` and the common frame substitution to get `XiEx` for `F^{\rm ZA}_j` (`xiEx_theta_general`), and transfer to `\Theta_j` of `\mathfrak Y(S)` via Step 2 (`pendT_ThF_lt_of_kapLawLt`).
  Also updated one matching reference in `res:P7.S5.R19.L21` `(A5b)` from `\Theta_j` to `F^{\rm ZA}_j`.
- **`res:P7.S5.R19.L22`**: Read `pending_tuple_admissible`, `pending_tuple_admissible_of_shape`, `admissible_general_lattice_tuple`, `frame_edge_identity_holds`, `branching_source_identity`, `branching_target_identity`, `exists_frm`, `xSpan`, `xPair`, `tgt_bidet`, `phi_mem`, `src_abs`, `xA_of`, `XAAux.tgtN_mem`, `MiddleFrameLemmas.{blk_even,blk_odd}`, `numericalIdentityScalar`, `xUnit_of`, and `FrameUnitLemmas.{place_arith,sim_tw,mF_det,sim_mF,len_eq,det_DgX,boxes}`. Checked the per-`(v,s)` exponent cancellation `\tau_{v,s} = 0` by hand for both odd and even `s` and verified every notation against `res:P7.S7.R41a.D1`--`D3`. All five steps are complete, rigorous, and no longer an outline.
- **Ledger remarks**: All 4 pre-existing `[Ledger]` remarks (`res:P7.S5.R19.L2.ledger`, `L5.ledger`, `L6.ledger`, `res:P7.S5.R19.ledger`) are retained unchanged and honest.
- **Identifier & build check**: `507/507` unique `\Lean`/`\LeanRef` names verified in `analysis/index/decls.sqlite`; `0` non-ASCII characters; `build_section.py --name P7_S5_e_n3ref` returned `OK pages=71`, `0` undefined control sequences, `0` multiply defined labels, `0` `"Missing character"` lines, `0` overfull boxes `> 10pt` (max `9pt`).

## CHANGED OR ADDED RESULTS

- `res:P7.S5.R19.D2` (changed by N3 repair and referee)
- `eq:P7.S5.R19.len` (added by N3 repair)
- `res:P7.S5.R19.D3` (changed by N3 repair)
- `res:P7.S5.R19.L15` (changed by N3 repair)
- `res:P7.S5.R19.L25` (changed by N3 repair)
- `res:P7.S5.R19.L18` (changed by N3 repair and referee)
- `res:P7.S5.R19.L21` (minor notation sync in `(A5b)` proof by referee)
- `res:P7.S5.R19.L22` (changed by N3 repair)

## VERIFICATION OF AUDIT N3 ITEMS

1. **`res:P7.S5.R19.L25` (DEVIATION — `\mathrm{len}_v` undefined for a local operator system)**: **RESOLVED.** Concrete lattice length `\mathrm{len}_v(j, L)` and `\mathrm{volE}_v(j, L, L')` are defined in `\eqref{eq:P7.S5.R19.len}` inside `res:P7.S5.R19.D2`~(c) and explicitly restated inside `res:P7.S5.R19.L25`. Verified exact against `ordP`, `lenLat`, `len`, `volE`, and `homLattice_volume_completion_splitPlace`.
2. **`res:P7.S5.R19.L18` (DEVIATION — `(Pair)` asked unit det in $W_v$ instead of `IsUnit det` in $Q_v$; `\mathrm{len}_v` undefined in `(Away)`/`(Xi)`)**: **RESOLVED.** `(Pair)` in `D2`~(c) (and `L15`~(a)) now asks only invertibility over $Q_v$ (non-zero determinant in $Q_v$), matching `PairOK`; `\mathrm{len}_v` is defined in `\eqref{eq:P7.S5.R19.len}`; and this referee also resolved the `(Law)`/`(LawIn)` vs `(Xi)` series-notation conflation (`F^{\rm ZA}_j` vs `\Theta_j`) and two proof defects in `L18` Steps 1 and 3.
3. **`res:P7.S5.R19.L22` statement (DEVIATION — `F` restricted to lattice tuples; concrete pending data `pendT` unconstructed)**: **RESOLVED.** `D2`~(d) constructs every component of `pendT` explicitly from an arbitrary family `F` over all `(component, tuple)` pairs; `L22` invokes `D2`~(d), states $K = \operatorname{Frac}(O)$, and lets `F` range over all `(component, tuple)` pairs. Verified exact against `pending_tuple_admissible`.
4. **`res:P7.S5.R19.L22` proof (OUTLINE — Step 1 frame membership and Step 4 `\mathrm{len}_v`/`\operatorname{ord}_p\det` unargued; undefined notations `\mathrm{Low}_{i_0}` and `P^{(0)}_{i_0}`)**: **RESOLVED.** Step 1 constructs `(g'_v, h'_v)` and `(g_v)` and proves `\varphi \in \mathrm{Frm}_j(\Lambda, (c', L''))` directly from `D2`~(d); Step 2 explicitly defines `\mathrm{Low}_{i_0}(j, \Psi_0) \ge g`; Step 3 uses `P^{(i_0)}(I^\ast)` matching `res:P7.S7.R41a.D2`; Step 4 proves all `\sim_{O_c}` orders (`sim_tw`, `mF_det`, `sim_mF`, `len_eq`, `det_DgX`, `boxes`) and verifies the exact per-`(v, s)` cancellation `\tau_{v,s} = 0` (`place_arith`, `lattice_shape_unit_holds`).
