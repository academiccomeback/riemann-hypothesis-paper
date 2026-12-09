# Audit N3 Sample-Audit Repair Report — `P9_S8_d`

Repair of the two findings flagged for `E:/Riemann Hypothesis/paper/tex/sections/P9_S8_d.tex` in `E:/Riemann Hypothesis/paper/tex/reviews/audit_N3_sample.md`.

Build verification:
- Command: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P9_S8_d.tex" --name P9_S8_d_n3`
- Result: `OK  P9_S8_d_n3  pages=65`, `0` undefined control sequences, `0` multiply defined labels, `0` `Missing character` lines, `52` expected cross-section undefined references, `15` overfull boxes > 10pt (max `41`pt).
- Index verification: all `444` `\Lean`/`\LeanRef` occurrences (`378` unique names) exist in `decls.sqlite` (`0` missing); all `232` `\cref` occurrences resolve locally or in `label_index.tsv` (`0` missing).

---

## FIXES APPLIED

### 1. `res:P9.S8.R06c.L16` (DEVIATION — Part `(i)` unconditional hypotheses)

- **Audit finding**: Part `(i)` was printed under lemma-wide hypotheses (laws `R1`, compatible finite-order jet truncations on $C$, finite-torsion isomorphism property on $P$, uniformiser $\varpi$, and $\Q$-valued valuation $v$ on $F$), whereas the Lean root `GlobalTheory.T.nonempty_tateIsometry_integralFramedPoint_chart` needs none of them.
- **Fix applied**: Restructured `res:P9.S8.R06c.L16` in `P9_S8_d.tex` so that only $(V,\mathfrak{m}_V,K_V), y, C$, an arbitrary PEL uniformisation datum $P$ over $(V,\mathfrak{m}_V,G_C)$, and an arbitrary algebraically closed characteristic-zero field $F$ over $K_V$ precede Part `(i)`, with an explicit parenthetical noting that `(i)` holds unconditionally without `R1`, jet truncations, finite-torsion isomorphism, or a uniformiser/valuation. Placed the extra hypotheses cleanly before Parts `(ii)--(v)`, and updated `res:P9.S8.R06c.R1` item `(1)` to list `\cref{res:P9.S8.R06c.L15}\textup{(ii)--(iii)}, \cref{res:P9.S8.R06c.L16}\textup{(ii)--(v)}, \cref{res:P9.S8.R06c.L17}`.
- **Verbatim `rhq.py` excerpt**:
```lean
[theorem] GlobalTheory.T.nonempty_tateIsometry_integralFramedPoint_chart  (Development/AbelianVarietyTheory/Proofs/JetHarmonics/NonemptyTateIsometryIntegralFramedPointChartStatement.lean:15-19, dom=6)
    15| theorem _root_.GlobalTheory.T.nonempty_tateIsometry_integralFramedPoint_chart : ∀ (E : Type) [Field E] [NumberField E] [IsCMField E] (H : Host E) (Dw : Datum H) (l : Level H) (Xo : Moduli Dw l) (c : Coeff l),
    16|  letI := H.starRing
    17|  ∀ (T : CDVR) (io : c.F →+* T.Fr) (y : IntFr Xo c T io) (C : IntegralChartA3 Xo c T io y) (P : PELUnif (maximalIdeal T.V) C.I.G) (F : Type) [Field F] [IsAlgClosed F] [CharZero F] [Algebra T.Fr F] [Algebra T.V F] [IsScalarTower T.V T.Fr F], Nonempty (TateIso Dw F (TFK (R := T.V) F ⟶ P.A.A) (fun a x => x ≫ P.oA.act a) (fun k x x' z => WeilIs P.A.A P.A.L k x x' (unitOn z))) := by
    18|   first | exact @GlobalTheory.IntegralTate.nonempty_tateIso_of_intChart | exact GlobalTheory.IntegralTate.nonempty_tateIso_of_intChart | (intros; apply GlobalTheory.IntegralTate.nonempty_tateIso_of_intChart <;> assumption)
```

### 2. `res:P9.S8.R06c.L22` (OUTLINE PROOF — four unargued steps completed from Lean)

#### (a) Part `(iii)` — Functional-equation valuation criterion (`n1a` and second clause of `IntegralCoord.main`)
- **Fix applied**: Proved the second clause of `IntegralCoord.main` ($\operatorname{VGe}(\mathsf{k},\alpha,s,\mathsf{r}) \iff \forall \mathsf{c},\, v(\mathsf{a}_{\mathsf{c}}) \ge \mathsf{r}$) directly by expanding integral sections in the $V$-basis $(\beta_{0,\mathsf{c}})$ and using $v(\mathsf{e}_{\mathsf{j},\mathsf{c}}^F) \ge 0$ with the ultrametric inequality; proved the functional-equation reduction $\operatorname{NuGe}(Q,\mathsf{k},\mathsf{s},0) \iff \forall \mathsf{i},\, \operatorname{VGe}(\mathsf{k}, e_0(\mathsf{i}), \mathsf{s}(e_0(\mathsf{i})), Q(e_0(\mathsf{i}))/\mathsf{k})$ from `famMult_data`, `fe_move`, and `q_shift` (`ReciprocityTheory.ChartRestriction.G.DVR.n1a`); combined both to deduce $\operatorname{NuGe}(Q,\mathsf{k},\mathsf{s},0) \iff \forall (\mathsf{i},\mathsf{c}),\, v(\varphi_{\mathsf{i},\mathsf{c}}(\mathsf{s})) \ge Q(e_0(\mathsf{i}))/\mathsf{k}$; and concluded via `ValuedPrincipal.main` and `UnitBallFree.exists_basis_of_coord`.
- **Verbatim `rhq.py` excerpts**:
```lean
[theorem] ReciprocityTheory.ChartRestriction.G.DVR.n1a  (ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/DiscreteValuationRings/BOfNsmulLeft.lean:82-91, dom=2)
    82| theorem n1a : ValuationMinRepresentatives := by
    83|   intro V _ _ _ ϖ hϖ D Q hQ F _ _ v hv k hk S hS s r
    84|   refine ⟨fun h α _ => h α, fun h χ => ?_⟩
    85|   obtain ⟨α, hα, m0, rfl⟩ := hS χ
    86|   have H := SectionScalarValuation.fe_move hϖ hQ hv k m0 α s (h α hα)
    87|   have hk0 : (k : ℚ) ≠ 0 := by exact_mod_cast (by omega : k ≠ 0)
    88|   have e : r + (Q α : ℚ) / k + ((k * Q m0 + bOf D.toPre Q m0 α : ℤ) : ℚ) = r + (Q (α + k • m0) : ℚ) / k := by
    89|     rw [q_shift hϖ hQ α m0 k]; push_cast; field_simp; ring
    90|   rwa [e] at H
```
```lean
[theorem] GlobalTheory.IntegralCoord.main  (Development/AbelianVarietyTheory/Proofs/RingsOfIntegers/ExistsBasisOfEq.lean:130-209, dom=7)
   130| theorem main : TwistBaseChangeStatement → ∀ (V : Type) [CommRing V] [IsDomain V] [IsDiscreteValuationRing V] (ϖ : V), Irreducible ϖ → ∀ (D : DegData V (maximalIdeal V)) (F : Type) [Field F] [Algebra (FractionRing V) F] (v : AddValuation F (WithTop ℚ)), ValOver ϖ F v → ∀ (k : ℕ), 1 ≤ k → ∀ α : D.toPre.X, ∃ b : Fin (k ^ D.toPre.P.g) → LB.Sec (LB.LinComb D.toPre.P.L (DegPre.famφ D.toPre F α) (DegPre.famε k)), (∀ s : LB.Sec (LB.LinComb D.toPre.P.L (DegPre.famφ D.toPre F α) (DegPre.famε k)), ∃! a : Fin (k ^ D.toPre.P.g) → F, ∀ j, s.f j = ∑ i, DegPre.constBF D.toPre F (a i) _ * (b i).f j) ∧ ∀ (s : LB.Sec (LB.LinComb D.toPre.P.L (DegPre.famφ D.toPre F α) (DegPre.famε k))) (a : Fin (k ^ D.toPre.P.g) → F), (∀ j, s.f j = ∑ i, DegPre.constBF D.toPre F (a i) _ * (b i).f j) → ∀ r : ℚ, VGe D F v k α s r ↔ ∀ i, ((r : ℚ) : WithTop ℚ) ≤ v (a i)
```

#### (b) Part `(vi)` Step 3 — Positivity $Q(z) \ge 1$ and single-coset germ modulo $\mathfrak{m}_V$
- **Fix applied**: Made explicit the polarisation positivity input $Q(z) \ge 1$ for $z \neq 0$ (`QForm.Q_pos`) and $2Q(z) = B_Q(z,z)$ (`QForm.two_Q_eq`) used by Cauchy--Schwarz and `small_combination_strict_min_mod`. Proved via `fe_move`, `q_shift`, and `FamInt.exists_int_of_vge` (`integralFamily_of_strictMin`) that extending the Step-1 section $\beta \in \Gamma_{D_P}(\mathsf{q}',\chi)$ along $\chi + \mathsf{q}' X_P$ produces an integral family $(F_{\mathrm{int}}(\alpha))_\alpha$ with $F_{\mathrm{int}}(\chi) = \beta$ and $\varpi \mid F_{\mathrm{int}}(\alpha)$ for all $\alpha \neq \chi$. Lifted $(F_{\mathrm{int}}(\alpha))_\alpha$ to $\sigma \in \mathrm{IntSec}(P,\mathsf{q}')$ (`IntegralExpansion.main`), and proved via `SmallJets.expansion_single` that reducing the $\mathsf{e}=0$ expansion modulo $\mathfrak{m}_V$ annihilates every $\alpha \neq \chi$ (since $\varpi \in \mathfrak{m}_V$), collapsing the sum to $\omega_{U,0}^{\mathsf{q}'}|_{p_{\mathrm{jet}}} \cdot \sigma|_{p_{\mathrm{jet}}} = \beta|_{q_0 \circ p_{\mathrm{jet}}} \cdot t_{G,0}(\chi)|_{p_{\mathrm{jet}}}$, i.e.\ $\mathsf{w}_0 \cdot (y_\sigma \bmod \mathfrak{m}_V) = f_0(a_{\mathrm{jet}})\,v_0(\chi)$ for a fixed unit $\mathsf{w}_0 \in \mathrm{Jet}_{k_V}(\mathsf{d}_1,\mathsf{n}')^\times$. Transferred spanning from $\tau_G$ to the integral germs $g_{\mathsf{i}}$ (`exists_unit_fnVal`, `exists_jet_map`) and verified $\operatorname{NuGe}(Q,\mathsf{q}',\mathsf{s}_{\mathsf{i}}, -Q(\chi_{\mathsf{i}})/\mathsf{q}')$ (`FamBaseChange.main`, `nuGe_of_class`) with $\gamma_0 := \floor{(\mathsf{n}')^2\Phi}/\mathsf{q}'$.
- **Verbatim `rhq.py` excerpts**:
```lean
[theorem] ReciprocityTheory.ChartRestriction.G.DVR.QForm.Q_pos  (ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/DiscreteValuationRings/ExistsRosatiGen.lean:134-138, dom=1)
   134| theorem Q_pos (hQ : IsQ D.toPre ϖ Q) {χ : D.toPre.X} (hχ : χ ≠ 0) : 1 ≤ Q χ := by
   135|   have h := genHasVal_ge_of_in hϖ D.toPre.P.L D.toPre.P.isLB (D.toPre.c χ).left (D.toPre.xK χ) (ptK_eq D.toPre χ)
   136|     (-1) (D.toPre.psi χ) 1 (fun j W hW hle h => by rw [pow_one]; exact D.psi_pos χ hχ j W hW hle h) (hQ χ)
   137|   exact_mod_cast h
```
```lean
[theorem] GlobalTheory.SmallJets.expansion_single  (Development/AbelianVarietyTheory/Proofs/JetHarmonics/SmallCharactersSpanJets.lean:403-424, dom=1)
   403| theorem expansion_single {R : Type} [CommRing R] [IsDomain R] {I : Ideal R} {D : DegData R I}
   404|     {A : PolAV (Spec (CommRingCat.of (FractionRing R)))} {G : Over (Spec (CommRingCat.of R))} [GrpObj G]
   405|     [IsCommMonObj G] (U : UnifPre I D A G) (e q : ℕ) (σ : H0 U.LG.L q) (f : ∀ α, D.toPre.SecB q α)
   406|     (hE : U.ExpandsAt e q σ f) {ϖ : R} (hϖ : ϖ ∈ I ^ (e + 1)) (χ : D.toPre.X)
   407|     (hf : ∀ α, α ≠ χ → ∃ f' : D.toPre.SecB q α, SecIsMul D.toPre.P.A.hom ϖ (f α) f') {Z : Scheme.{0}}
   408|     (p : Z ⟶ (thickObj R I e G).left) (z : Z) {J} (hJ : Good D.toPre.P.L z J) (jL : U.LG.L.ι)
   409|     (hL : fGl I G e (p z) ∈ U.LG.L.U jL) :
   410|     (wv U e p z (J (p ≫ pGl U e)) jL ^ q).val * sv U q σ (p ≫ fGl I G e) z jL =
   411|       sval (f χ) (p ≫ pGl U e) z J * (val (tG U e χ) p z J).val := by
```

#### (c) Part `(ii)` — Valuation formulas $v(c_0) = \mathsf{k}\,Q(y_p) + B_Q(y_p,\alpha)$, $v(c_\psi) = \mathsf{k}\,Q(y_p)$, $v(c_r) = 0$
- **Fix applied**: Rewrote the proof of Part `(ii)` directly from `GlobalTheory.RatioVal.v_ratio_gt`: deduced $v(c_\psi) = \mathsf{k}\,Q(y_p)$ (`genHasVal_powGen`), $v(c_r) = 0$ (`QForm.rigK_val`), and $v(c_0) = \mathsf{k}\,Q(y_p) + B_Q(y_p,\alpha)$ (`famMult_data`) from the $\varpi$-valuations of $\psi(\chi)$ and $\mathrm{rig}_K$; constructed the trivial-bundle generating section $\mathsf{u}_{\mathrm{triv}}$ over $\operatorname{Spec}\mathcal{O}_v$ from $m_{\mathrm{pt}}^{\mathsf{k}} = c(y_p)_{\mathcal{O}_v}$ and the iterated cubical trivialisation $t_{\mathrm{cub}}$ (`exists_cubN`, `chain_val`, `val_famMult`), obtaining $a_0 \in \mathcal{O}_v^\times$ via `H1.exists_const`; cancelled trivialisations on the $F$-fibre to derive $c_0 a_0 = \mathsf{t}_0^{\mathsf{k}} c_\psi c_r$ (`unit_calc`); and took additive valuations (`v_ratio_gt`).
- **Verbatim `rhq.py` excerpts**:
```lean
[theorem] ReciprocityTheory.ChartRestriction.G.DVR.SectionScalarValuation.famMult_data  (ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/DiscreteValuationRings/ExistsValGenHasVal.lean:95-133, dom=3)
   103|       ∃ c₀ : FractionRing V, HasVal ϖ c₀ (k * Q mu + bOf D.toPre Q mu α) ∧
   126|   · have e : (k : ℤ) * Q mu + (Q (mu + α) + -Q mu + -Q α + -0) + (k : ℤ) * 0 = k * Q mu + bOf D.toPre Q mu α := by
   127|       simp only [bOf]; ring
   128|     exact e ▸ hc₀
```
```lean
[theorem] GlobalTheory.RatioVal.unit_calc  (Development/AbelianVarietyTheory/Proofs/RingsOfIntegers/ValuationThetaRatioEqBilinear.lean:48-64, dom=1)
    48| theorem unit_calc {S : Type} [CommRing S] {s G τ C P R E Eψ Er fam u : Sˣ} {T c₀ cψ cr A : S} {k : ℕ}
    49|     (h1 : s.val = T * G.val) (h2 : τ * C = s ^ k) (h3 : fam = τ * (P * R)) (h4 : fam.val = c₀ * E.val)
    50|     (h5 : P.val = cψ * Eψ.val) (h6 : R.val = cr * Er.val) (h8 : u.val = A)
    51|     (hu : u = E * Eψ⁻¹ * Er⁻¹ * C * (G ^ k)⁻¹) : c₀ * A = T ^ k * cψ * cr
```

#### (d) Part `(v)` — $\mathfrak{m}_V$-adic-sum congruence for the rigidified identity value
- **Fix applied**: Rewrote the second bullet of Part `(v)` following `GlobalTheory.GermValuation.main` and `GlobalTheory.ExpansionValueZero.value_sub_sum_mem`: extracted the rigidified identity values $\mathsf{x}_{\mathsf{i}}, \mathsf{a}_{\mathsf{i}}(\beta) \in V$ (`exists_coeff`, `exists_value`); equated $\operatorname{const}(g_{\mathsf{i}}) = \mathsf{x}_{\mathsf{i}} u_w^{\mathsf{q}'}$ via `constantCoeff_of_isSer1` and `exists_unit_frame`; proved $\mathsf{x}_{\mathsf{i}} - \sum_{\beta \in T} \mathsf{a}_{\mathsf{i}}(\beta) \in \mathfrak{m}_V^{\mathsf{e}+1}$ for every finite $T \supseteq S_{\mathsf{i},\mathsf{e}}$ by pulling the $\mathsf{e}$-th thickening expansion back along $e_{G_{\mathsf{e}}}$ using $t_{G,\mathsf{e}}(\beta)|_{e_{G_{\mathsf{e}}}} = 1$ and $\omega_{U,\mathsf{e}}|_{e_{G_{\mathsf{e}}}} \mathrm{rig}_G|_{R_{\mathsf{e}}} = \mathrm{rig}_{D_P}|_{R_{\mathsf{e}}}$ (`wv_rig`, `value_sub_sum_mem`); and applied `valueAtZero_linearCombination_integral_sections`, `valueAtZero_unique_of_stalk_reading`, and `val_eq_of_approx` to isolate the $\chi$-term of valuation $\mathsf{r}_0$.
- **Verbatim `rhq.py` excerpt**:
```lean
[theorem] GlobalTheory.ExpansionValueZero.value_sub_sum_mem  (Development/AbelianVarietyTheory/Proofs/RingsOfIntegers/ExpansionValueZero.lean:141-183, dom=3)
   141| theorem value_sub_sum_mem (e k : ℕ) (σ : H0 U.LG.L k) (g : ∀ α : D.toPre.X, D.toPre.SecB k α)
   142|     (hE : U.ExpandsAt e k σ g) (x : R)
   143|     (hx : ∀ (Z : Scheme.{0}) (r : Z ⟶ Sp R) (z : Z) (J), Good U.LG.L z J →
   144|       sval σ (r ≫ eSec G) z J = cst r z x * (val (L := U.LG.L) U.LG.rig r z J ^ k).val)
   145|     (a : D.toPre.X → R)
   146|     (ha : ∀ α (Z : Scheme.{0}) (r : Z ⟶ Sp R) (z : Z) (J), Good D.toPre.P.L z J →
   147|       sval (g α) (r ≫ eSec D.toPre.P.A) z J = cst r z (a α) * (val (L := D.toPre.P.L) D.toPre.rig r z J ^ k).val) :
   148|     ∃ S : Finset D.toPre.X, ∀ T : Finset D.toPre.X, S ⊆ T → x - ∑ α ∈ T, a α ∈ I ^ (e + 1)
```

---

## CHANGED OR ADDED RESULTS

res:P9.S8.R06c.L16
res:P9.S8.R06c.L22
res:P9.S8.R06c.R1

---

## LEDGER REMARKS

- Retained: `res:P9.S8.R06c.R1` (no new Ledger item was needed for `res:P9.S8.R06c.L22`, as all four flagged proof steps were proved cleanly on the page; item `(1)` of `res:P9.S8.R06c.R1` was updated from `L15--L17` to `L15(ii)--(iii), L16(ii)--(v), L17` to match the unconditional statement of `res:P9.S8.R06c.L16`(i)).
