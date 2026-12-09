# Pass 3 Referee Report: `P7_S5_d`

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| `res:P7.S5.R13.L1` | `Formalism.MainNotions.DIV.Inh.orbit_admissible_of_split_bound` | `EXACT` | None (`OrbitParityCond D` unfolded via `OrbOK`, `IsResidueClassZero`, `IsSg`, `HEv`, `nP`). | None. |
| `res:P7.S5.R13.L25` | `Formalism.L2.Th1.H.gaussSumEighthPower` | `EXACT` | None (part (a) matches `GaussEighth` / `IsQuadFn`; part (b) matches `GaussDegenerate` / `IsQuadFn0`). | None. |
| `res:P7.S5.R13.L26` | `Formalism.L2.Th1.H.TripleFormula_proof` | `EXACT` | Minor wording glitch: wrote "all six relative indices $[\Lambda_s:\Lambda_r\cap\Lambda_s]$ ($1\le r,s\le 3$)" omitting `$r\ne s$` (mathematically equivalent since $r=s$ gives index $1$). Parts (a) and (b) match `TripleFormula` and `TripleEighth` field-by-field. | Added `, r\ne s` to the range parenthesis. |
| `res:P7.S5.R13.L27` | `Formalism.L2.Th1.H.UnitaryConstant_proof` | `EXACT` | None (`UnitaryData`, `AtMostLine`, `IsLat`, `UnitaryIndex`, `UnitaryConstant`, `UnitaryGauss`, `UnitaryEighth` all match field-by-field). | None. |
| `res:P7.S5.R13.L28` | `Formalism.L2.Th1.H.kernelRatio` | `EXACT` | None (`StdData`, fixed-point-free condition, determinant direction $\det(g_1 g_0^{-1})$, and ratio direction $\mathbb K_{g_0}=c\,\mathbb K_{g_1}$ match `KernelRatio`). | None. |
| `res:P7.S5.R13.L29` | `unimodular_local_standard` | `EXACT` | None (`PI.UnimodLocStd`, `CmOK`, `cmL`, `cmTheta`, `stdH`, `stdLat`, `relIdx` direction all match). | None. |
| `res:P7.S5.R13.L30` | `Formalism.L2.Ker.KS.kappaAt` | `EXACT` | None (`Base.KappaAt`, `Base.latA`, `Base.kappa`, `relIdx` direction match). | None. |
| `res:P7.S5.R13.L20` | `GlobalTheory.T.normalisedThetaFamily_normalised_all_places` | `WRONG` | Statement wrote "the standard hermitian form $H$ on $V_{N,N'}$ of area $\vol(\Lambda_{\mathfrak c,\delta})^{-1}$", inverting the area parameter: in `Formalism.L2.AlgTh.hSc X.Tau N N' (TaylorLogMetric.area (TaylorLogMetric.lamOf D cc δ))⁻¹` and `res:P6.S2.R03`, $\vol(\Lambda_{\mathfrak c,\delta})^{-1}$ is the diagonal scaling factor and $\vol(\Lambda_{\mathfrak c,\delta})$ is the area. (Also states directly on $V_{N,N'}$, equivalent to the Lean seam transport along `s : Seam D X` via `s.iT`.) | Corrected to "of area $\vol(\Lambda_{\mathfrak c,\delta})$ (diagonal scaling $\vol(\Lambda_{\mathfrak c,\delta})^{-1}$, i.e.\ $H(z,w)=\vol(\Lambda_{\mathfrak c,\delta})^{-1}\sum_{\tau,\mathsf b,\mathsf a}z_{\tau,\mathsf b,\mathsf a}\bar w_{\tau,\mathsf b,\mathsf a}$)". |
| `res:P7.S5.R13.L23` | `GlobalTheory.T.dualLocalBases_eigenframe_at_ramifiedPrime` | `WRONG` | Pre-existing statement defect caught while auditing `L20`: identical inverted-area phrase "$H$ the standard hermitian form on $V_{N,N'}$ of area $\vol(\Lambda_{\mathfrak c,\delta})^{-1}$" instead of area $\vol(\Lambda_{\mathfrak c,\delta})$ (diagonal scaling $\vol(\Lambda_{\mathfrak c,\delta})^{-1}$); all fields of `IsEigenFrame` match otherwise. | Corrected to "of area $\vol(\Lambda_{\mathfrak c,\delta})$ (diagonal scaling $\vol(\Lambda_{\mathfrak c,\delta})^{-1}$)". |
| `res:P7.S5.R13.L31` | `GlobalTheory.KerJ.unUnit_of_mtType` | `EXACT` | None (`MtType` and `KerEnt.UnUnit` match field-by-field). | None. |
| `res:P7.S5.R13.L11` | `GlobalTheory.T.kernelPairScalars_isUnit_trueColumns` | `EXACT` | None (`I.Ok`, `TC.Pins`, `I.StdKer`, `t.ent.UnUnit` match). | None. |
| `res:P7.S5.R13.L32` | `GlobalTheory.KerTieEntire.kerTie_entire` | `EXACT` | None (`Differentiable ℂ ((t.O u μ).Th i c c')` matches). | None. |
| `res:P7.S5.R13.L33` | `GlobalTheory.PdvKm.frameWeightPolyDivByDet_proof` | `EXACT` | None (`WtDiv`, `[Infinite K]`, `n : ℕ`, `WtPol`, `frDet` match). | None. |
| `res:P7.S5.R13.L34` | `GlobalTheory.PdvKm.vqTie_kerEntC'` | `EXACT` | None (explicit `polV`/`evP`/`ValQ`/`evC` unfolding matches `kerEntC`; `(lam u i).natW = (\lambda^{\rm tr}_i)^\circ$ and `shh D u i = ds(\lambda^{\rm tr}_i)` for all $0\le i\le m$; part (b) matches `kmapRat_kerEntC'`). | None. |
| `res:P7.S5.R13` | `GlobalTheory.PdvClose.at_of_true_columns` | `EXACT` | Correctly proved slightly stronger form specifying $\mathrm{sg}_{w,\rho}=-1$ (witnessed in the Lean proof `(fun _ _ => -1)`). All four `(CM-a)`--`(CM-d)` and eleven `(H0)`--`(H10)` hypotheses and all ten `(K1)`--`(K10)` clauses of `Pdv.At` match. | None. |

*(Remark `res:P7.S5.R13.rem` has no `\Lean` line; verified all 34 lemma references `res:P7.S5.R13.L1`--`L34` exist.)*

### Verbatim `rhq.py` evidence for WRONG statements (`res:P7.S5.R13.L20` and `res:P7.S5.R13.L23`)

```
[theorem] GlobalTheory.T.normalisedThetaFamily_normalised_all_places  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/NormalisedThetaFamilyNormalisedAllPlacesStatement.lean:12-14, dom=64)
    12| theorem _root_.GlobalTheory.T.normalisedThetaFamily_normalised_all_places : ∀ (D : D7) (cc : Ideal (𝓞 D.host.K)) (δ : ℂ), TaylorLogMetric.IsCurveIdeal D cc → TaylorLogMetric.IsDiscriminantTwelfthRootOfIdealLattice D cc δ → ∀ (B : Base D cc δ) (χ : TaylorLogMetric.IdE D → ℂ), TaylorLogMetric.IsChi D χ → ∀ (X : Fields) (s : Seam D X), s.Ok → ∀ (a₀ : ℕ) (b₀ c₀ : ℤ) (ha : 0 < a₀) (hd : 0 < D.host.d) (lam : ℂ) (hlam : lam ≠ 0), CmOK a₀ b₀ c₀ D.host.d → (cmL a₀ b₀ D.host.d ha hd lam hlam).lattice.toAddSubgroup = TaylorLogMetric.lamOf D cc δ → ∀ (N N' : ℕ) (L : Submodule (𝓞 D.host.E) (Fin N → D.host.E)) (L' : Submodule (𝓞 D.host.E) (Fin N' → D.host.E)), TaylorLogMetric.admitted D N N' L L' → ∀ (p : ℕ) [Fact p.Prime] (ι : ℂ ≃+* ℂ_[p]), GlobalTheory.ThLoc.LatAt a₀ b₀ c₀ D.host.d ha hd lam hlam (Formalism.L2.AlgTh.hSc X.Tau N N' (TaylorLogMetric.area (TaylorLogMetric.lamOf D cc δ))⁻¹) (s.laF B.tor L L') (fun z => B.eNat χ N N' L L' (s.flatV N N' z)) p ι

[def] Formalism.L2.AlgTh.hSc  (Formalism/LocalToGlobal/AlgebraicTheory/StatementKer.lean:28-29, dom=1)
    28| def hSc [DecidableEq T] (sc : ℝ) : Matrix (DVar T a b) (DVar T a b) ℂ := Matrix.diagonal fun _ => (sc : ℂ)

[def] Formalism.L2.Th1.H.matH  (Formalism/LocalToGlobal/TorsionIntegrality/QuadraticSemicharacters/IsSemiChar.lean:98-108, dom=1)
    98| def matH (h : Matrix n n ℂ) : Sesq (n → ℂ) :=
    99|   LinearMap.mk₂'ₛₗ (RingHom.id ℂ) (starRingEnd ℂ) (fun z w => ∑ i, ∑ j, z i * h i j * conj (w j))

[theorem] GlobalTheory.T.dualLocalBases_eigenframe_at_ramifiedPrime  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/DualLocalBasesEigenframeAtRamifiedPrimeStatement.lean:16-18, dom=62)
    16| theorem _root_.GlobalTheory.T.dualLocalBases_eigenframe_at_ramifiedPrime : ∀ (D : D7) (cc : Ideal (𝓞 D.host.K)) (δ : ℂ), TaylorLogMetric.IsCurveIdeal D cc → TaylorLogMetric.IsDiscriminantTwelfthRootOfIdealLattice D cc δ → ∀ (X : Fields) (s : Seam D X), s.Ok → ∀ (a₀ : ℕ) (b₀ c₀ : ℤ) (ha : 0 < a₀) (hd : 0 < D.host.d) (lam : ℂ) (hlam : lam ≠ 0), CmOK a₀ b₀ c₀ D.host.d → (cmL a₀ b₀ D.host.d ha hd lam hlam).lattice.toAddSubgroup = TaylorLogMetric.lamOf D cc δ → ∀ (N N' : ℕ) (L : Submodule (𝓞 D.host.E) (Fin N → D.host.E)) (L' : Submodule (𝓞 D.host.E) (Fin N' → D.host.E)), TaylorLogMetric.admitted D N N' L L' → ∀ (p : ℕ) [Fact p.Prime] (lm : TaylorLogMetric.Qbar →+* ℂ_[p]), p = D.host.d → ∀ ι : ℂ ≃+* ℂ_[p], Formalism.L2.KerInert.IotaExt lm ι → ∀ (cD : D.what₂.Tau → ℂ), IsDgen D cD → ∀ (P : D.what₂.Tau → Matrix (Fin N) (Fin N) D.host.E) (P' : D.what₂.Tau → Matrix (Fin N') (Fin N') D.host.E) (κ : D.what₂.Tau → ℂ_[p]), GlobalTheory.KerStd.StdBases D lm L P → GlobalTheory.KerStd.StdBases D lm L' P' → (∀ τ, ‖κ τ‖ ≤ ‖TaylorLogMetric.lamC lm (cD τ)‖) → ∃ u : HH D → ℂ_[p], (∀ t, ‖u t‖ ≤ 1) ∧ ∀ L₁ L₁', TaylorLogMetric.admitted D N N' L₁ L₁' → TaylorLogMetric.EqAt D p L L₁ → TaylorLogMetric.EqAt D p L' L₁' → ∃ (J : Type) (_ : Fintype J) (v : J → DVar X.Tau N N' → ℂ) (A : J → (Bool × HH D) × Fin N × Fin N' → ℂ_[p]) (cE sE : D.host.E ≃+* D.host.E) (δE : D.host.E) (emb : Bool × HH D → (D.host.E →+* ℂ_[p])) (act : 𝓞 D.host.E → (DVar X.Tau N N' → ℂ) →ₗ[ℂ] (DVar X.Tau N N' → ℂ)), Formalism.L2.Th1.GD.IsEigenFrame ι (cmL a₀ b₀ D.host.d ha hd lam hlam) (ι (Complex.I * ((Real.sqrt D.host.d : ℝ) : ℂ))) (Formalism.L2.AlgTh.hSc X.Tau N N' (TaylorLogMetric.area (TaylorLogMetric.lamOf D cc δ))⁻¹) (s.laF (TaylorLogMetric.tor0 D cc δ) L₁ L₁') D.host.E cE sE δE emb act v A u ∧ ∀ i x, frameM (ι : ℂ →+* ℂ_[p]) v A i x = κ (s.iT i.1) * TaylorLogMetric.chgB D lm P P' (s.iT i.1, i.2) ((0 : ZMod 1), (tauPl D x.1, x.2))
```

## PROOF REVIEW

All 10 newly added proofs (`L25`--`L34`), all 3 rewritten proofs (`L20`, `L11`, `R13`), and all 35 new Pass 3 `\LeanRef` pointers were audited against the Lean proof bodies. None of the proofs is a disguised outline, and every `\LeanRef` exists and corresponds either to a routine verification or to an identification pointer for an inline proof step. Specific findings:

1. **Unit:** `res:P7.S5.R13.L20` (statement) — **Severity:** `blocker`
   - **Issue:** Statement inverted the area parameter of $H$, writing "of area $\vol(\Lambda_{\mathfrak c,\delta})^{-1}$" whereas `Formalism.L2.AlgTh.hSc` places `(TaylorLogMetric.area (TaylorLogMetric.lamOf D cc δ))⁻¹` on the diagonal (so the area is $\vol(\Lambda_{\mathfrak c,\delta})$, as in `res:P6.S2.R03`). See verbatim Lean evidence under `## STATEMENT AUDIT`.
   - **Fix applied:** Replaced with "of area $\vol(\Lambda_{\mathfrak c,\delta})$ (diagonal scaling $\vol(\Lambda_{\mathfrak c,\delta})^{-1}$, i.e.\ $H(z,w)=\vol(\Lambda_{\mathfrak c,\delta})^{-1}\sum_{\tau,\mathsf b,\mathsf a}z_{\tau,\mathsf b,\mathsf a}\bar w_{\tau,\mathsf b,\mathsf a}$)".

2. **Unit:** `res:P7.S5.R13.L23` (statement) — **Severity:** `blocker`
   - **Issue:** Pre-existing identical inverted-area wording "of area $\vol(\Lambda_{\mathfrak c,\delta})^{-1}$" in `res:P7.S5.R13.L23`. See verbatim Lean evidence under `## STATEMENT AUDIT`.
   - **Fix applied:** Replaced with "of area $\vol(\Lambda_{\mathfrak c,\delta})$ (diagonal scaling $\vol(\Lambda_{\mathfrak c,\delta})^{-1}$)".

3. **Unit:** `res:P7.S5.R13.L20` (proof, Step 2) — **Severity:** `major`
   - **Issue:** Sign error in the uniqueness justification for the admissible $2$-torsion point: wrote $\omega_d(1-\omega_d)=-\tfrac{d+1}4\in2\Z$, whereas for $\omega_d=\frac{1+i\sqrt d}{2}$ one has $\omega_d(1-\omega_d)=\omega_d\bar\omega_d=\frac{1+d}{4}\in2\Z$.
   - **Fix applied:** Corrected to $\omega_d(1-\omega_d)=\tfrac{d+1}4\in2\Z$.

4. **Unit:** `res:P7.S5.R13.L26` (statement and proof, part (a)) — **Severity:** `minor`
   - **Issue:** (i) Statement wrote "all six relative indices $[\Lambda_s:\Lambda_r\cap\Lambda_s]$ ($1\le r,s\le 3$)" without "$r\ne s$". (ii) Proof cites `res:P6.S2.R08.L2`~(a),~(b) on a general complex vector space $V$, whereas `res:P6.S2.R08.L2` is stated for $\C^{\mathcal W}$ (in Lean, `interFixed` and `inter_inv` are proved for arbitrary `[AddCommGroup V] [Module ℂ V]`):
     ```
     [def] Formalism.L2.Th1.H.TripleFormula  (Formalism/LocalToGlobal/TorsionIntegrality/QuadraticSemicharacters/GaussDegenerate.lean:41-46, dom=1)
         41| def TripleFormula : Prop :=
         42|   ∀ (V : Type) [AddCommGroup V] [Module ℂ V] (H : Sesq V) (α : V → ℂ) (Λ₁ Λ₂ Λ₃ : AddSubgroup V),
         43|     TripleData H α Λ₁ Λ₂ Λ₃ → ∀ S₂ S₃ : Finset V, IsReps Λ₁ Λ₂ S₂ → IsReps Λ₂ Λ₃ S₃ →
         44|     ∀ F ∈ fixedBy H α Λ₁, ∀ v,
         45|       inter H α Λ₂ Λ₃ (inter H α Λ₁ Λ₂ F) v = tripleMu H α Λ₁ Λ₂ Λ₃ S₂ S₃ * inter H α Λ₁ Λ₃ F v
     ```
   - **Fix applied:** Added `, r\ne s` to the statement and noted in part (a) that the calculations of `res:P6.S2.R08.L2`~(a),~(b) use no coordinates and hold on any complex vector space $V$.

5. **Unit:** `res:P7.S5.R13` (proof, `(K3)`) — **Severity:** `minor`
   - **Issue:** The sentence for `(K3)` said "combining these with the stabiliser kernel law (Ledger \cref{res:P7.S5.R13.ledger}), the hypotheses (F1) and (F2) of \cref{res:P6.S2.R07}~(ii) hold", conflating `(F1)`--`(F2)` (which come from pinned forms `res:P7.S5.R13.L10`~(d)) with the kernel-law hypothesis of `res:P6.S2.R07`~(ii) (which comes from `GlobalTheory.T.classSum_term_law_stabiliser_target` in `res:P7.S5.R13.ledger`), and did not note that $\mu_0$ is used for `res:P6.S2.R07`~(iii):
     ```
     [theorem] GlobalTheory.KFiClose.kFi_of_tie  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/KernelClassSumsCarryChainComplexForms.lean:13-26, dom=335)
         19|     exact GlobalTheory.T.kernelOperator_maps_stabiliserEquivariant_forms D u (D.chTw u μ) _ _ (ex.tw.fm u μ) (t.O u μ) G hFA (t.unf u μ)
         20|       (fun i hi c c' => GlobalTheory.KerTieEntire.kerTie_entire D L hT Gi Gl K Y cX ex t u μ i hi c c')
         21|       (GlobalTheory.T.classSum_term_law_stabiliser_target D L hT Gi Gl K Y cX ex t hC u μ G hSP)
         22|   have h0 : DV.Used D D.what₂.mu0 := by
         23|     unfold DV.Used
         24|     exact Or.inl rfl
         25|   exact ⟨fun u i hi => GlobalTheory.KFiMu0.memberForms_stable_of_reference_tuple D ex.tw u i hi (second u _ h0 i hi), second⟩
     ```
   - **Fix applied:** Rewrote the `(K3)` sentence to attribute `(F1)`--`(F2)` cleanly to pinned forms (`L10`~(d)), the stabiliser kernel law to `res:P7.S5.R13.ledger`, and the member-chain deduction to `res:P6.S2.R07`~(iii) via $\mu_0$ being used.

## LEDGER REMARKS

Verified both remaining Ledger remarks against Lean (`rhq.py sig`/`src`) and confirmed zero dangling references to the deleted `res:P7.S5.R13.L20.ledger` across all non-generated section files:

- `res:P7.S5.R13.L9.ledger` — genuinely open: covers record-level plumbing on Part XIV true-column input records (`res:P14.S2.R30ab`, `res:P14.S2.R31b`) described by components rather than unfolded in Part VII: (L9) `GlobalTheory.kerEntTied_hyp` (dom=46, reached via `GlobalTheory.colSide_hyp`, dom=50, with `kernelDatum_periodLatticeIdeal_fg_of_heckeCharacters` 10, `tie_AA_fg_and_sd` 12, `lastStepKernelData_integral_awayFromLevels` 3, `hypFree_of_top_int` 1, `hypotheses_of_base_hypotheses` 13, `g_not_mem_Qp` 28 lines), (L10) `GlobalTheory.Pdv.duty_of_std` (dom=57, with `trueChain_stabilizers_eq_standardBaseLevel_points` 40), and (L11) `GlobalTheory.Pdv.UnStd.mtType_stdO` (dom=2, unpacking `TC.dtTied_true`, `I.tup`, `levOk_twists`, `hok.xi_reads`, `hO.mt`). Nothing already resolved is listed.
- `res:P7.S5.R13.ledger` — genuinely open: covers the single remaining interface input for `(K3)`, the stabiliser kernel law for pinned stabiliser data of column-side readings (`GlobalTheory.T.classSum_term_law_stabiliser_target`, dom=243, `= GlobalTheory.KerJ.term_law`, dom=242, combining `pairKernelLaw_of_finiteDatumLaw` dom=50 with `lastStepDatum_law_topLevelStabilizer` dom=169, called inside `GlobalTheory.KFiClose.kFi_of_tie`, dom=335). Nothing already resolved is listed.

## CHANGED OR ADDED RESULTS

- `res:P7.S5.R13.L25`
- `res:P7.S5.R13.L26`
- `res:P7.S5.R13.L27`
- `res:P7.S5.R13.L28`
- `res:P7.S5.R13.L29`
- `res:P7.S5.R13.L30`
- `res:P7.S5.R13.L20`
- `res:P7.S5.R13.L23`
- `res:P7.S5.R13.L31`
- `res:P7.S5.R13.L32`
- `res:P7.S5.R13.L33`
- `res:P7.S5.R13.L34`
- `res:P7.S5.R13.rem`

## CHANGED BY THE REFEREE

- `res:P7.S5.R13.L20`
- `res:P7.S5.R13.L23`
- `res:P7.S5.R13.L26`

## REQUESTS TO OTHER FILES

- `P16_S15.tex` (generated open-ledger summary table): remove deleted `res:P7.S5.R13.L20.ledger` and update entries/counts for `res:P7.S5.R13.L9.ledger` and `res:P7.S5.R13.ledger` (as already requested by Pass 3 closer).
- `label_index.tsv` / `P16_S13_*.tex` (generated indices): register new labels `res:P7.S5.R13.L25`--`res:P7.S5.R13.L34` and remove deleted `res:P7.S5.R13.L20.ledger`.
