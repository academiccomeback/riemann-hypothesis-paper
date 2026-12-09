# Audit N3 Repair Referee Report — `P9_S8_d`

Independent blind-unfolding referee audit of the N3 sample-audit repair to `E:/Riemann Hypothesis/paper/tex/sections/P9_S8_d.tex` (6 December 2026).

- **Blind Lean unfolding notes** (written strictly before reading `P9_S8_d.tex`, `P9_S8_d.evidence.md`, `P9_S8_d.n3_repair.md`, or `audit_N3_sample.md`): `E:/Riemann Hypothesis/paper/tex/build/scratch_ref_n3_P9_S8_d/blind_lean_notes.md`.
- **Integrity check**: `0` deleted non-Ledger labels (`27` local labels preserved, `1` Ledger remark `res:P9.S8.R06c.R1`).
- **Post-repair compilation**: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P9_S8_d.tex" --name P9_S8_d_n3ref` -> `OK  P9_S8_d_n3ref  pages=66`, `0` undefined control sequences, `0` multiply defined labels, `0` `Missing character` lines in `E:/Riemann Hypothesis/paper/tex/build/P9_S8_d_n3ref/main.log`, `53` expected cross-section undefined references (all `235` `\cref` targets resolve locally or in `label_index.tsv`), `16` overfull boxes > 10pt (max `43`pt). All `446` `\Lean`/`\LeanRef` occurrences (`379` unique names) verified present in `E:/Riemann Hypothesis/analysis/index/decls.sqlite` (`0` missing).

---

## STATEMENT AUDIT

Verdicts below describe the repairer's printed text **before** referee fixes.

| Result | First Lean root | Verdict (before referee fixes) | Summary & referee action |
| :--- | :--- | :--- | :--- |
| `res:P9.S8.R06c.L22` | `ReciprocityTheory.ChartRestriction.G.DVR.twistBCSpan_of` | **EXACT** | All six parts `(i)`–`(vi)` match their Lean roots (`twistBCSpan_of`, `RatioVal.main`, `UnitBallFree.main`, `FamGermExist.germ_exists_unique_linear`, `GermValuation.main`, `GermJets.jets`) field-for-field and quantifier-for-quantifier. No statement edit required. |
| `res:P9.S8.R06c.L16` | `GlobalTheory.T.nonempty_tateIsometry_integralFramedPoint_chart` | **WRONG** (Part `(i)` / N3 item: **EXACT**; Part `(iv)` second clause: **WRONG**; Part `(ii)`: **DEVIATION**) | Part `(i)` (first Lean root, the sole statement item flagged by `audit_N3_sample.md`) was genuinely repaired to match Lean unconditionally. However, blind unfolding of all six roots revealed: (1) **Major (`WRONG`)**: Part `(iv)`'s parenthetical characterization of related biextensions (`GlobalTheory.Transfer.value_eq` / `JetSer.Related`) omitted $F_B = F_{B'}$ and $[\cdot]_B = [\cdot]_{B'}$ (without which the cocycle equations hold trivially for unrelated formal group laws/actions and the harmonic-value identity is false); (2) **Minor (`DEVIATION`)**: Part `(ii)` (`exists_productData_copies_trivialisation_valuation`) was placed under the `(ii)--(v)` header assuming `FrTrunc` and `P.TorsionIso` (neither assumed in Lean), did not separate quantifier dependence of $(D',A',G',U')$ from $(F,v,Q,\alpha,N)$, and did not unpack `ThFrame`. Also repaired a supporting definition typo in `res:P9.S8.R06c.D2`: `Transl_P(k, \alpha, s', t)` wrote `$\bar{\alpha}$-torsion` instead of `$\alpha$-torsion` (contradicting `Pt1.Transl` and `L16(v)`'s invocation of `L16(iv)`), and `D2(ii)` wrote $\mathsf{n} \in \N_{>0}$ instead of $\mathsf{n} \in \N$. All defects repaired in place. |

### Verbatim `rhq.py` Excerpts (Statements)

```lean
[theorem] ReciprocityTheory.ChartRestriction.G.DVR.twistBCSpan_of  (ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/DiscreteValuationRings/TwistBCPf.lean:28-35, dom=1)
    28| theorem twistBCSpan_of (h : TwistBaseChangeStatement) : TwistBCSpanStatement := by
    29|   intro R _ _ _ _ D k hk α R' _ _ f _ s'
    30|   obtain ⟨m, b, -, hb⟩ := h R D k hk α
    31|   have hbasis := hb R' f (fun i => pullSec D.P.L (DegPre.famφB D α) (DegPre.famε k) (b i)
    32|       (snd (Over.mk (Spec.map (CommRingCat.ofHom f))) D.P.A).left) (fun i j => rfl)
    33|   obtain ⟨r, hr, -⟩ := hbasis s'
    34|   exact ⟨m, r, b, hr⟩
```

```lean
[theorem] GlobalTheory.T.nonempty_tateIsometry_integralFramedPoint_chart  (Development/AbelianVarietyTheory/Proofs/JetHarmonics/NonemptyTateIsometryIntegralFramedPointChartStatement.lean:15-19, dom=6)
    15| theorem _root_.GlobalTheory.T.nonempty_tateIsometry_integralFramedPoint_chart : ∀ (E : Type) [Field E] [NumberField E] [IsCMField E] (H : Host E) (Dw : Datum H) (l : Level H) (Xo : Moduli Dw l) (c : Coeff l),
    16|  letI := H.starRing
    17|  ∀ (T : CDVR) (io : c.F →+* T.Fr) (y : IntFr Xo c T io) (C : IntegralChartA3 Xo c T io y) (P : PELUnif (maximalIdeal T.V) C.I.G) (F : Type) [Field F] [IsAlgClosed F] [CharZero F] [Algebra T.Fr F] [Algebra T.V F] [IsScalarTower T.V T.Fr F], Nonempty (TateIso Dw F (TFK (R := T.V) F ⟶ P.A.A) (fun a x => x ≫ P.oA.act a) (fun k x x' z => WeilIs P.A.A P.A.L k x x' (unitOn z)))
```

```lean
[theorem] GlobalTheory.T.exists_productData_copies_trivialisation_valuation  (Development/AbelianVarietyTheory/Proofs/JetHarmonics/ExistsProductDataCopiesTrivialisationValuationStatement.lean:15-19, dom=1)
    15| theorem _root_.GlobalTheory.T.exists_productData_copies_trivialisation_valuation : ∀ (E : Type) [Field E] [NumberField E] [IsCMField E] (H : Host E) (Dw : Datum H) (l : Level H) (Xo : Moduli Dw l) (c : Coeff l),
    16|  letI := H.starRing
    17|  ∀ (T : CDVR) (io : c.F →+* T.Fr) (y : IntFr Xo c T io) (C : IntegralChartA3 Xo c T io y) (P : PELUnif (maximalIdeal T.V) C.I.G) (ϖ : T.V), Irreducible ϖ → (∃ Q : P.D.toPre.X → ℤ, IsQ P.D.toPre ϖ Q) ∧ ∀ n : ℕ, ∃ (D' : DegData T.V (maximalIdeal T.V)) (A' : PolAV (Spec (CommRingCat.of T.Fr))) (G' : Over (Sp T.V)) (_ : GrpObj G') (_ : IsCommMonObj G') (pD : IsPowDeg D'.toPre P.D.toPre n) (pA : IsPowPolAV A' P.A n) (pG : IsPowGrp G' C.I.G.G n) (U' : Unif (maximalIdeal T.V) D' A' G') (_ : UnifPowOf3 pD pA pG U' P.U) (_ : Module (𝓞 E) D'.toPre.X) (oD' : D'.toPre.OAct (𝓞 E)), (∀ (a : 𝓞 E) (x : D'.toPre.X) (i : Fin n), pD.xe (a • x) i = a • pD.xe x i) ∧ (∀ (a : 𝓞 E) (i : Fin n), oD'.onB.act a ≫ pD.pw.pr i = pD.pw.pr i ≫ P.oD.onB.act a) ∧ ∀ (F : Type) [Field F] [IsAlgClosed F] [CharZero F] [Algebra T.Fr F] [Algebra T.V F] [IsScalarTower T.V T.Fr F] (v : AddValuation F (WithTop ℚ)), ValOver ϖ F v → ∀ Q : P.D.toPre.X → ℤ, IsQ P.D.toPre ϖ Q → ∀ (α : 𝓞 E) (N : ℕ), 0 < N → α * star α = (N : 𝓞 E) → ∃ (θ : Fam D'.toPre F 1) (θα : Fam D'.toPre F (1 * N)), NuGe D' (sumQ pD.xe Q) F v 1 θ 0 ∧ ThFrame D' ϖ F θ ∧ PullAl D' F oD' α 1 N θ θα
```

```lean
[structure] GlobalTheory.JetSer.Related  (Development/AbelianVarietyTheory/Definitions/TwoChartAtlas/TwoChartSt.lean:178-191, dom=1)
   178| structure Related {d : ℕ} {O : Type} [CommRing O] [StarRing O] (B B' : FB R d O) (φ φi : Pt R 1 d) (ε : PS R 2 d) : Prop where
   179|   inv : IsInvPair φ φi
   180|   ax0 : ev (n := 1) ![0, pt R (n := 1) d 0] ε = 1
   181|   ax1 : ev (n := 1) ![pt R (n := 1) d 0, 0] ε = 1
   182|   law : ∀ i, B'.G.F i = transF B.G.F φ φi i
   183|   act : ∀ a, B'.A.act a = comp1 φi (comp1 (B.A.act a) φ)
   184|   ph1 : B'.ph1 * ev (n := 3) ![addOf B'.G.F (pt R (n := 3) d 0) (pt R (n := 3) d 1), pt R (n := 3) d 2] ε =
   185|     ev (n := 3) ![comp1 φ (pt R (n := 3) d 0), comp1 φ (pt R (n := 3) d 1), comp1 φ (pt R (n := 3) d 2)] B.ph1 * (ev (n := 3) ![pt R (n := 3) d 0, pt R (n := 3) d 2] ε * ev (n := 3) ![pt R (n := 3) d 1, pt R (n := 3) d 2] ε)
   186|   ph2 : B'.ph2 * ev (n := 3) ![pt R (n := 3) d 0, addOf B'.G.F (pt R (n := 3) d 1) (pt R (n := 3) d 2)] ε =
   187|     ev (n := 3) ![comp1 φ (pt R (n := 3) d 0), comp1 φ (pt R (n := 3) d 1), comp1 φ (pt R (n := 3) d 2)] B.ph2 * (ev (n := 3) ![pt R (n := 3) d 0, pt R (n := 3) d 1] ε * ev (n := 3) ![pt R (n := 3) d 0, pt R (n := 3) d 2] ε)
   188|   sy : B'.sy * ε = ev (n := 2) ![comp1 φ (pt R (n := 2) d 0), comp1 φ (pt R (n := 2) d 1)] B.sy * ev (n := 2) ![pt R (n := 2) d 1, pt R (n := 2) d 0] ε
   189|   ad : ∀ a, B'.ad a * ev (n := 2) ![pt R (n := 2) d 0, comp1 (B'.A.act (star a)) (pt R (n := 2) d 1)] ε =
   190|     ev (n := 2) ![comp1 φ (pt R (n := 2) d 0), comp1 φ (pt R (n := 2) d 1)] (B.ad a) * ev (n := 2) ![comp1 (B'.A.act a) (pt R (n := 2) d 0), pt R (n := 2) d 1] ε
```

```lean
[def] GlobalTheory.FamGerm.Pt1.Transl  (Development/AbelianVarietyTheory/Definitions/Jets/ColValMonomial.lean:55-59)
    55| def Pt1.Transl (q : ℕ) (c : 𝓞 E) (s h : Fam y.P.D.toPre F q) : Prop :=
    56|   ∃ (p : QkPt y.P.D.toPre F q) (x : TFK (R := V) F ⟶ y.P.A.A)
    57|     (w : LB.Gen (LB.LinComb y.P.D.toPre.P.L (DegPre.lineφ y.P.D.toPre F p.g.b) (DegPre.lineε q))) (ζ : F) (t' : Fam y.P.D.toPre F q),
    58|     y.P.ToA F q p x ∧ (letI := H.starRing; x ≫ y.P.oA.act c = 1) ∧ w.IsGen ∧ ζ ≠ 0 ∧ FinOrd y.P.D F q p w ζ ∧
    59|       PhiRel y.P.D.toPre F q p w s t' ∧ Fam.IsSmul y.P.D.toPre F ζ t' h
```

---

## PROOF REVIEW

All `60` unique `\LeanRef` pointers in `res:P9.S8.R06c.L22` and all `10` unique `\LeanRef` pointers in `res:P9.S8.R06c.L16` were verified via `rhq.py sig` (`0` missing) and checked against the Lean proof bodies.

### 1. `res:P9.S8.R06c.L22`
- **Part `(i)`**: Verified line-by-line against `twistBCSpan_of`. Complete and sound.
- **Part `(ii)`**: Verified line-by-line against `GlobalTheory.RatioVal.v_ratio_gt`, `unit_calc`, `SectionScalarValuation.{genHasVal_powGen, famMult_data}`, `QForm.rigK_val`, `exists_cubN`, `chain_val`, `val_famMult`, `H1.exists_const`. Every valuation exponent ($v(c_\psi) = \mathsf{k}Q(y_p)$, $v(c_r) = 0$, $v(c_0) = \mathsf{k}Q(y_p) + B_Q(y_p,\alpha)$), the $\mathcal{O}_v$-unit construction $a_0 \in \mathcal{O}_v^\times$, and the identity $c_0 a_0 = \mathsf{t}_0^{\mathsf{k}} c_\psi c_r$ check out completely.
- **Part `(iii)`**: Verified line-by-line against `GlobalTheory.UnitBallFree.main`, `IntegralCoord.main`, `SectionScalarValuation.fe_move`, `q_shift`, `n1a`, `ValuedPrincipal.main`, and `exists_basis_of_coord`. Both the coordinate-valuation equivalence (`VGe ↔ ∀ c, v(a_c) ≥ r`) and the functional-equation valuation criterion (`n1a`) are fully argued and algebraically exact.
- **Part `(iv)`**: Verified against `GlobalTheory.FamGermExist.{germ_exists_unique_linear, exists_linear_quotient, exists_linear_extension, exists_linear_section, genericSec_injective}`. Caught and repaired three minor proof-wording inaccuracies: (a) `IntSec` is all global sections $H^0(G, L_G^{\otimes \mathsf{q}'})$ (`FieldBaseChange.IntSec`), not restricted to those admitting expansions; (b) `exists_linear_extension` proves well-definedness on the $F$-span of `IntSec` via `genericSec_injective` and denominator clearing against $K_V$-duals and extends (not uniquely on all of $\mathrm{Sec}_F$) via `LinearMap.exists_extend`, with uniqueness of $\mathrm{gm} = g_F \circ e$ holding because the image of $e$ lies in the $F$-span of `IntSec`; (c) `exists_linear_section` uses `GlobalFnsSt` (`res:A.9.26(b)`) and `U.expand`, not part `(i)`.
- **Part `(v)`**: Verified line-by-line against `GlobalTheory.GermValuation.{main, constantCoeff_of_isSer1, exists_unit_frame, valueAtZero_linearCombination_integral_sections, valueAtZero_unique_of_stalk_reading, val_eq_of_approx}`, `GlobalTheory.exists_integral_expansions_of_vge`, and `GlobalTheory.ExpansionValueZero.{exists_coeff, exists_value, wv_rig, value_sub_sum_mem}`. Added explicit mention of `IntegralExpansion.main` and $Q(\chi_{\mathsf{i}}) \le Q(\chi_{\mathsf{i}} + \mathsf{q}' z)$ in the first bullet; the second bullet's $\mathfrak{m}_V^{\mathsf{e}+1}$-congruence derivation matches `value_sub_sum_mem` line-for-line.
- **Part `(vi)`**: Verified line-by-line against `GlobalTheory.IntegralJets.integral_jets`, `SmallJets.{torus_jets, expansion_single, small_characters_span_jets, eq_top_of_jetCoeff}`, `QForm.{Q_pos, two_Q_eq}`, `small_combination_strict_min_mod`, `integralFamily_of_strictMin`, `IntegralExpansion.main`, and `GlobalTheory.GermJets.{jets, exists_unit_fnVal, exists_jet_map, nuGe_of_class, exists_comb}`. Cauchy--Schwarz, strict coset minimality, $\varpi$-divisibility off $\chi$, modulo-$\mathfrak{m}_V$ single-term collapse, Nakayama lifting, and $\gamma_0 = \floor{(\mathsf{n}')^2\Phi}/\mathsf{q}'$ are all complete and verified.

### 2. `res:P9.S8.R06c.L16`
- **Part `(i)`**: Verified line-by-line against `GlobalTheory.IntegralTate.nonempty_tateIso_of_intChart` (`exists_spMap`, `Xo.univ.geom`, `nonempty_tateIso_pull`, `exists_tate_push_comm`, `tateTransport_holds` using classical Weil pairing `\cref{res:A.9.26}(d)`). Complete and sound.
- **Parts `(ii)`, `(iii)`, and first part of `(iv)`**: Honestly sketched on the page with explicit Ledger entries in `res:P9.S8.R06c.R1` item `(4)` (`PowData.exists_powData`, `ChartLink.link`, `boxTup_of_columns`); verified `PowData.exists_powData` indeed invokes `firstFiveLaws` and `twistBaseChange` internally, confirming `R1(1)`'s listing of `L16(ii)`.
- **Part `(iv)` (second identity, `GlobalTheory.Transfer.value_eq`)**: Expanded the proof to write out the canonical gauge transfer explicitly as $h' := h_0 + \log(\eta_0^F)$ over the characteristic-zero field $F$, checking all four canonical-gauge axioms from $F_B = F_{B'}$, $[\cdot]_B = [\cdot]_{B'}$, and the cocycle relations of `(iii)`, plus $\exp(\mathsf{k}\,h'_L)\mathsf{f}'_{\mathsf{b}} = \exp(\mathsf{k}\,h_{0,L})\mathsf{f}_{\mathsf{b}}$, before invoking block separation (`D1(ii)`) and canonical-gauge harmonic independence (`L9(ii)`).
- **Part `(v)`**: Verified line-by-line against `GlobalTheory.transfer_columns` (`integralChart_formalBiext`, `frame1St_holds`, `chartFromPointDatum_of_laws`, `Transfer.exists_inv_pow`, `boxTupSt_of_laws_of_twistBaseChange`, `Transfer.value_eq`). Complete and sound once `D2(iii)`'s typo `$\bar{\alpha}$-torsion` -> `$\alpha$-torsion` was fixed.

### Verbatim `rhq.py` Excerpts (Proofs Checked)

```lean
[abbrev] GlobalTheory.FieldBaseChange.IntSec  (Development/AbelianVarietyTheory/Proofs/ThetaShiftProofs/ExpansionBijectiveOverFields.lean:129-131, dom=1)
   129| abbrev IntSec (k : ℕ) : Type :=
   130|   SecOver G.hom (LB.LinComb U.LG.L (K := Fin 1) (fun _ => 𝟙 G.left) (fun _ => (k : ℤ)))

[theorem] GlobalTheory.FamGermExist.exists_linear_section  (Development/AbelianVarietyTheory/Proofs/JetHarmonics/GermExistsUniqueLinear.lean:126-140)
   126| theorem exists_linear_section (hG : GlobalFnsSt) {k : ℕ} (hk : 1 ≤ k) (h : U.ExpBij k) :
   127|     ∃ e : Fam D.toPre F k →ₗ[F] GroupSec U F k, ∀ v s, U.ExpandsG F k v s ↔ v = e s

[theorem] GlobalTheory.IntegralTate.nonempty_tateIso_of_intChart  (Development/AbelianVarietyTheory/Proofs/JetHarmonics/NonemptyTateIsometryIntegralFramedPointChart.lean:37-51, dom=5)
    44|   obtain ⟨β, hβ⟩ := GlobalTheory.LevelFibre.exists_spMap ((jFK (R := T.V) F ≫ y.1.x) ≫ Xo.s)
    45|   obtain ⟨-, I₀, -⟩ := Xo.univ.geom F (jFK (R := T.V) F ≫ y.1.x) β hβ
    46|   obtain ⟨I₁⟩ := nonempty_tateIso_pull C.I.m1 (jFK (R := T.V) F) I₀
    47|   obtain ⟨I₂, -⟩ := GlobalTheory.LevelFibre.exists_tate_push_comm C.I.m2 (jFK (R := T.V) F) _ rfl
    48|     (ObjPull.pushEquiv C.I.m2.cart (Over.mk (jFK (R := T.V) F))) (fun _ => rfl) I₁
    49|   obtain ⟨I₃, -⟩ := ReciprocityTheory.ChartRestriction.G.H1.tateTransport_holds GlobalTheory.firstFiveLaws.1.weil E H T.V _ C.I.G P F Dw I₂
    50|   exact ⟨I₃⟩

[theorem] GlobalTheory.Transfer.value_eq  (Development/AbelianVarietyTheory/Proofs/JetHarmonics/IntegralChartColumnsToTupleHarmonicValues.lean:88-113, dom=4)
   107|   obtain ⟨h', hh', hval⟩ := exists_gauge hr B₂ hF hA hG h₀ hh₀
   108|   rw [nabValN_boxSer R' d O B₂ k h w0 (const_gauge hh) q n f' _ Ix e cp u u' hcp hu' Q,
   109|     canonGauge_independence_harmonic R' d O k B₂ h h' hh hh' T r cc (fun _ => True) σ hcc (fun _ => Or.inl trivial)
   110|       hσ hsep u hu n Q (fun τ _ => hQ τ) w0 q f']
   111|   refine Finset.sum_congr rfl fun mo _ => ?_
   112|   rw [Finset.prod_congr rfl fun b _ => hval w0 q (f b) (f' b) (hf b) _ u (MvPolynomial.monomial (colM mo b) 1)]
```

---

## CHANGED OR ADDED RESULTS

- `res:P9.S8.R06c.D2` (repaired by referee: `n ∈ N_{>0}` -> `n ∈ N` in `(ii)`; `$\bar{\alpha}$-torsion` -> `$\alpha$-torsion` in `(iii)` matching `Pt1.Transl`)
- `res:P9.S8.R06c.L16` (repaired by N3 repairer in `(i)`, further repaired by referee in `(ii)` hypotheses/quantifiers/`ThFrame`, `(iv)` omitted $F_B=F_{B'}$ and $[\cdot]_B=[\cdot]_{B'}$ in `Related`, and `(iv)` explicit $h' = h_0 + \log(\eta_0^F)$ proof)
- `res:P9.S8.R06c.L22` (repaired by N3 repairer across proofs `(ii)`, `(iii)`, `(v)`, `(vi)`; minor proof precision fixes by referee in `(iv)` and `(v)`)
- `res:P9.S8.R06c.R1` (updated by N3 repairer in item `(1)` to list `L16(ii)--(v)`; verified still exact)

---

## VERIFICATION OF AUDIT N3 ITEMS

Every finding raised for `P9_S8_d.tex` in `E:/Riemann Hypothesis/paper/tex/reviews/audit_N3_sample.md` is genuinely resolved:

1. **`res:P9.S8.R06c.L16` statement DEVIATION (Part `(i)` hypotheses)**: **RESOLVED**. Part `(i)` (`GlobalTheory.T.nonempty_tateIsometry_integralFramedPoint_chart`) now precedes all extra hypotheses and explicitly states that it holds unconditionally for every PEL uniformisation datum $P$ over $(V,\mathfrak{m}_V,G_C)$ and every algebraically closed characteristic-zero field $F$ over $K_V$, without `res:P9.S8.R06c.R1`, `FrTrunc`, `P.TorsionIso`, or $(\varpi, v)$. (Moreover, the referee also decoupled Part `(ii)` from `FrTrunc` and `P.TorsionIso` and restored $F_B = F_{B'}, [\cdot]_B = [\cdot]_{B'}$ in Part `(iv)`.)
2. **`res:P9.S8.R06c.L22` proof OUTLINE — Part `(iii)` functional-equation valuation criterion (`n1a` + second clause of `IntegralCoord.main`)**: **RESOLVED**. Both the coordinate-valuation equivalence (`IntegralCoord.main`) and the coset functional-equation reduction (`famMult_data`, `fe_move`, `q_shift`, `n1a`) are fully proved on the page with exact citations.
3. **`res:P9.S8.R06c.L22` proof OUTLINE — Part `(vi)` Step 3 ($Q(z) \ge 1$ and single-coset germ modulo $\mathfrak{m}_V$)**: **RESOLVED**. Positivity $Q(z) \ge 1$ (`Q_pos`), $2Q(z)=B_Q(z,z)$ (`two_Q_eq`), Cauchy--Schwarz, strict coset minimality (`small_combination_strict_min_mod`), $\varpi$-divisibility off $\chi$ (`fe_move`, `q_shift`, `exists_int_of_vge`, `integralFamily_of_strictMin`), lifting via `IntegralExpansion.main`, and the modulo-$\mathfrak{m}_V$ single-term collapse (`SmallJets.expansion_single`) are all rigorously proved on the page.
4. **`res:P9.S8.R06c.L22` proof OUTLINE — Part `(ii)` valuations $v(c_0), v(c_\psi), v(c_r)$**: **RESOLVED**. Derived directly from `QForm.rigK_val`, `genHasVal_powGen`, and `famMult_data`, combined with `exists_cubN`, `chain_val`, `val_famMult`, `H1.exists_const`, `unit_calc`, and `v_ratio_gt`.
5. **`res:P9.S8.R06c.L22` proof OUTLINE — Part `(v)` $\mathfrak{m}_V$-adic-sum formula for rigidified identity value**: **RESOLVED**. Derived directly by pulling back the $\mathsf{e}$-th thickening expansion along $e_{G_{\mathsf{e}}}$ using $t_{G,\mathsf{e}}(\beta)|_{e_{G_{\mathsf{e}}}} = 1$ and `ExpansionValueZero.wv_rig` (`ExpansionValueZero.value_sub_sum_mem`), followed by strict ultrametric isolation (`val_eq_of_approx`).
