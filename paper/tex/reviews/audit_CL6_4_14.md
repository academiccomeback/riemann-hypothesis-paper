# Statement audit, batch CL6_4_14 (results changed or added by the closing edit of 30 Nov 2026)

Scope: the 42 labels listed in the batch instruction, as they stand in
P6_S9_b, P6_S10_a, P6_S10_b, P4_S3_b, P14_S4_c, P14_S4_d, P14_S4_e, P14_S7_b.
Method: for each label the printed statement was read and compared with the
first Lean root of its \Lean line (`rhq.py sig`/`src`), with the structures and
predicates it uses unfolded as far as needed. For parts of a statement carried
by other roots on the same \Lean line, those roots were read as well.

Verdicts: 40 EXACT (several of them correctly proved stronger forms, noted),
2 DEVIATION, 0 WRONG. No proof needs repair.

## Table

| # | id | first Lean root | verdict | what differed | what was changed |
|---|----|-----------------|---------|---------------|------------------|
| 1 | P6.S9.R06.L12 | GlobalTheory.GridParDCount.card_parD | EXACT (stronger in (a)) | (a)–(c) are the j = 0 cases of card_parD, isRegular_parD, nMinus_parD ((m−0)/2, m even by `Ranks.m_even`), parD_succ, entries_parD_le, card/nMinus/isHCParam_parPi; (d) is gapOver_parD + lowsOver_of_sizeRows (strict `<`, g = 120·rankV m 0³ = 120(r+ms)³). The half-integrality in (a) is stated for every C (Lean isHCParam_dual_parV: C = 1 only); the printed proof covers every C (cen_C is an integer). | none |
| 2 | P6.S9.R06.L13 | GlobalTheory.T.period_eq_zero_of_vanishing_on_kFinite_values | EXACT | (b) = root (CuspRapidDecay, HarishChandraModules, arbitrary J, χ, X, measurable e, integrable u); (a) = KFinPer.mult_bound (families v of smooth vectors, `DSModel.Vec`). | none |
| 3 | P6.S9.R06.L14 | GlobalTheory.T.integral_eq_zero_of_orthogonal_real_translates | EXACT | Root also assumes `FiniteVolume₂`, which is the theorem `Mem.VolFin.finVol` (cited). GinfC = kernel of the finite projection. | none |
| 4 | P6.S9.R06.D1.rem | (remark, no Lean line) | EXACT | Every object is defined by citation; the coefficient system (W⁺,ρ⁺) is defined in P6.S6.R08 (b), not in P6.S6.R10 as the remark said (R10 only identifies it). | cross-reference made precise: "that of P6.S6.R08 (b) (identified with a Weyl module in P6.S6.R10)" |
| 5 | P6.S10.R08.L1 | Formalism.MainNotions.GlobalTheoryTheory.JDB.dataB_fam | EXACT (stronger in (b)) | (a) = dataB_fam (3 ≤ x, x₁ < x, constant max(5, C_YL+1), Δ = coding constant, w_j = e_j via `wj`). (b) = rowsAF_fam (x ≥ 44⁴, any C₀). The added Δ′ = Δ is not in Lean but follows from the clause vN ρ 0 − vN ρ 1 = 4Δ′ of `DataB` (k ≥ 3) and the coding. | none |
| 6 | P6.S10.R08 | GlobalTheory.Core.Rk.levelPrime_window | EXACT | Only (iv) changed (no longer assumes (DB), (BA)). (iv)(a) = `Lnk.CountF` (countF_fam; C ≥ 0); (iv)(b) = `TuSize` (tuSize_min: cTmin C_YL ≤ C_Tu, (VM), (FD) eventually = `fam0`); neither Lean statement assumes (DB)/(BA). | none |
| 7 | P6.S10.R14.L3 | Formalism.L2.Col.fockSubNorm | EXACT (equivalent form) | Lean `blockAct` substitutes z_{τ,α,s} ↦ Σ_b U_τ[α,b] z_{τ,b,s}; the paper uses U_τ[α′,α] (the transpose). Since the statement is for all U and ‖Uᵀ‖_HS = ‖U‖_HS, the two statements are equivalent; the paper's convention makes sub a homomorphism, as R14.L1 uses. fockN = ‖p‖², hsN = ‖U‖²_HS. | none |
| 8 | P6.S10.R16.L2 | Formalism.MainNotions.flipTwoThree.nums_wts_of_fam | DEVIATION (true; proved in the paper) | Lean: under the extra hypothesis \|ℓ_d\| ≤ x^ε eventually, ∃ C_n⁰ = max(3, max(C_T,0), C_YL+1) such that ∀ C_n ≥ C_n⁰, ∀ c_L ≥ 3, eventually `Nums ∧ Wts`. Paper: ∀ C_n ≥ 3, ∀ c_L ≥ 3, without the ℓ_d hypothesis, only the clauses (N1)–(N5), (W1), (W2). Neither implies the other. The printed form is proved in full from P3.S4.R21b.L1 (its weight clauses hold for every C_n ≥ 3: Lean `wts_of_params`), and R16 (d) needs C_n = 3. | statement kept (aligning it with the Lean root would weaken a proved statement and break R16 (d)); the remark R16.L2.rem corrected (row 9) |
| 9 | P6.S10.R16.L2.rem | (remark, no Lean line) | DEVIATION | Said the formalization proves "the conclusion in a stronger form". False as stated: the Lean form only covers C_n ≥ C_n⁰ = max(3, C_T, C_YL+1). | rewritten to state the Lean form exactly (threshold C_n⁰, hypothesis on ℓ_d, extra clauses) and why the printed form needs neither |
| 10 | P6.S10.R16 | Formalism.L2.DIV.SlopeMaxB.slopes_of_values | EXACT | Only (d) is new: it follows from R16.L2 with C_n = c_L = 3 (x₁ enlarged to max(x₁, x_T) > x_F), giving (H), C = 8·3·3 = 72, and (b), (c) with max(C_T,0). | none |
| 11 | P4.S3.R13.L4 | GlobalTheory.T.exists_standardUnitaryChart_doubledSpace | EXACT (stronger in (a)) | Lean (a): ∃ MulEquiv κ with `IsChart` (T_μ κ(g) = g T_μ, so κ = conjugation by T_μ); parabolic and rationality are the next two roots. The paper adds "topological" (conjugation by a fixed invertible matrix), true. (b) = StdUnn.ConjElt.exists_isConj (∃ μ skew ∀ A ∀ α majorant ∀ chart ∃ p ∈ P_A); quantifier order agrees. | none |
| 12 | P4.S3.R13.L5 | GlobalTheory.T.adelicSchwartz_slice_polynomial_gaussian_of_annihilated | EXACT | `annS` = derivative + 4π\|ℓ_τ\| Re tr(X*Gs Z)·Φ; all N-fold lists; (b) = mem_fockSpace_of_polynomial_gaussian_slices; `fockA` does not depend on e′. | none |
| 13 | P4.S3.R13.L6 | GlobalTheory.T.fock_vector_finite_under_compact_commuting_cartan | EXACT | `IsWeilDatumO` contains ResEta for χ_S, χ_T and the standard character of sign −1; `IsFockVec` and `IsKFinVec` match. | none |
| 14 | P4.S3.R13.L7 | GlobalTheory.T.doublingSiegelWeilSection_mem_degeneratePrincipalSeries | EXACT (note) | Lean assumes `Published.WeilRepresentationUnitaryPair` (A.5.1), used for the transformation law; the paper cites A.5.1 in the proof instead of listing it (classical theorem). The added "integral converges absolutely" is `siegelWeilSection_integrable_and_continuous`; α arbitrary (no majorant hypothesis), as in Lean. | none |
| 15 | P4.S3.R14.L1 | PositivityTheory.Rg.Rsw.L.CfRel | EXACT | Unfolded IsHt, IsLaw, IsCont (open right domain, holomorphy, continuity, invariance, E = P·Eis for Re z > σ), IsRad, cf, Cut (components 0 off v), cutR, KAt = K_std ∩ G(F_v), probability measure, c entire. The theorem `cfRel : HtExist → CfRel` ignores HtExist. | none |
| 16 | P14.S4.R14b.L3 | GlobalTheory.LowTypeDetermined.eq_zero_of_lowT | EXACT (stronger) | (a) = lowT_ne_bot (no hypothesis); (b) ≡ `LowGenerates` (a form on Sm extends linearly to H; Sobolev₂ bounds only smooth vectors); (c) is for every multilinear map with the equivariance and continuity of `mult_equiv_cont`, proved in the paper; IsInfFam and lowT ≠ ⊥ not needed. | none |
| 17 | P14.S4.R14b.L1 | GlobalTheory.Fc.Ind.atAll_fourRows' | EXACT | Changed (iv) is `RecTie.ThetaFireRow` of `toLiftReal R F.lv2 tupT hm hTop hinj` with `IL`: (∀ used μ ∀ i, IsThetaP) ∧ ThetaFireL (∃ w ∈ MultW, w∘embK = thC(jMt x), eW∘w ∈ Wc) ∧ ResInjL. The four classical hypotheses match. | none |
| 18 | P14.S4.R14d.L3 | GlobalTheory.T.star_coeff_eisenstein_series_reverse_poly | EXACT (stronger) | (a) Lean needs a `LabelMap` (monic irreducible ≠ X of degree d, iso-invariant, injective) with both clauses of `LabelMapEquivariant`; the paper needs only the duality clause; the printed proof is valid (f(0) ≠ 0 forces every lab(λ_c)(0) ≠ 0). f^∨ = f(0)⁻¹·reverse f. (b) = GoodIdemReal.star_coeff_of_reverse; the terms with f(0) = 0 vanish by the type record (e_h(f) = 0 unless f is a label of rank r, f(0) ≠ 0). | none |
| 19 | P14.S4.R14d.L1 | GlobalTheory.T.exists_finite_element_conj_rowLevel_character | EXACT | New conventions checked: (Cj) = `ConjLevel t⁻¹` (k ∈ J_R ⟺ t k t⁻¹ ∈ J_X, χ_X(t k t⁻¹) = χ_R(k)); (Fr) = `IsFrame (t·β_R) crdLat`; (Mt) = `RowLevelMatchAt` = ∃ σ red, LevelMatchA (κ(k) = t⁻¹ι_S⁻¹(1,k)t), LevelMatchB (`IsRedHom`: good, multiplicative, onto, kernel K_X(g); action of right translation), LevelMatchC (conj e₀(γ) = σ₀(e_R(σγ))). The ∀ c_G in the second root is the existential reading of pin (d). | none |
| 20 | P14.S4.R14f.L1 | GlobalTheory.T.holds_at_bundlePoints_of_trueColumns | EXACT | Unfolded row pin = `AtG.RowPin`: ∀ u ∃ e (= eMt u at μ₀, eMtTw u μ otherwise), generators reached by row forms, lattice membership ⟺ O_L-combination of generators. | none |
| 21 | P14.S4.R14g.L1 | GlobalTheory.T.admissibleComplementTwo_along_family | EXACT | 0 < ε < 1/52, TuSize, DGamSize → FamilySecondComplementInputs (∃ C_deg, C_g ≥ 0, …, x₀; x₁ < x). The cross-reference P14.S4.W04 exists and prints (1)–(8) = the eight conjuncts of `SecondComplementInputs`; it is a forward reference, as the design note before P14.S4.R06's table (P14_S4_b) provides. | none |
| 22 | P14.S4.R10ac.L2 | GlobalTheory.Mem.HostFrames.hostHyp_frames_ev | EXACT | (HH1) = `Interlace` (0-indexed), (HH2) = gap, (HH3) = gapR (with cloudGap as its case n = k−1), (HH4) = NodeGap(4N_m³+2t+6) and NodeGap(256r⁴) for every word; frames, standard lattices, orthonormal frames spanning the lattice as in Lean; `Ev` = eventually at all contexts. | none |
| 23 | P14.S4.R10ad.L1 | GlobalTheory.Fc.JoinLinked.join_linked_realization_alt | EXACT | Five classical statements, twist input, S₀ = real spectral matching of (P,S), real input, normalisation, `Holds` (four facts), see-tie, evaluation tie with c, row tie → join exists. | none |
| 24 | P14.S4.R10ae.L1 | GlobalTheory.T.point_lines_of_cusp_rapid_decay | EXACT | Five classical statements; every `Parameters`; RowE IsGoodE BundleLinkage `BundlePointConditions` (join, dc = (R9), frames, extends, ExAt, prim = (R6), FinX, GapGe 100r⁴, NodeGap, 1 ≤ r_S). | none |
| 25 | P14.S4.R10ae.L4 | GlobalTheory.T.puNZ_of_truePack | EXACT | RowDiag (conclusion of L2) → ∀ p, eventually TruePackAlt → eventually PuNZ (∀ u ∃ φ ∈ M_ram, P_u φ ≠ 0). | none |
| 26 | P14.S4.R10ae.L5 | GlobalTheory.T.main_theorem_from_published_results_alt_alt_alt_alt_alt | EXACT | The 13 Lean hypotheses are the 14 classical statements of R10ae minus the second form of the convergent Siegel–Weil formula; TruePackAlt, 1 ≤ r_S, PuNZ → `RealPackageCondition` (MIstar2 for the package's complex datum, face maps, sEE). | none |
| 27 | P14.S4.R10af.L1 | GlobalTheory.Div.pairing_definite_base_vanish_of_miStar2 | EXACT | Ok3 s, TypesSep3, WeakCharacterisation, PrimRows3, sEE, MIstar2 → BtVanish. | none |
| 28 | P14.S4.R10af.L2 | GlobalTheory.Fc.DivLinked.divisionRows_pairing_vanishes_of_rational_pairing_law | EXACT | Five classical, twist input, Holds, BkLaw, BtVanish → DivRows3G. | none |
| 29 | P14.S4.R10ag.L2 | GlobalTheory.Fc.RL.LamLinked.isotRank_of_wit_alt | EXACT | The 12 classical hypotheses match the twelve of R10ag; weighted point, HostHyp, ∃ parameter choice → `IsotRank` (dim isot j π = nRows0 π). (ii) = finiteTypes_of_full_heckeAlgebra_eigensystems (Pins, Holds, HostHyp, IsotRank → Lam3); (iii) = first row condition. | none |
| 30 | P14.S4.R10ac | GlobalTheory.T.linkedAt_tie_of_nonempty_extensionWithLaw | EXACT (stronger) | The root assumes seven classical statements and a condition on N (extensionWithLaw); its proof `at_tie_alt` discards all of them and uses `hasTie_of_linked` (any parameters, any slot). The paper's "no classical input, no condition on N" is therefore correct. (T1)–(T3) = `TiePins` (PsiPPTie, NormalisationDegreeThree = ∀ C C_H MuDef, ∃ normalisation compatible = stdPsi ∧ rowLoc). | none |
| 31 | P14.S4.R10ad | GlobalTheory.T.entries_combined_real_alt | EXACT (stronger) | Lean assumes seven classical statements and three LinkedAt rows; WeilRep, DiscreteSeriesExists and the primitivity and point rows are discarded (`at_selJ_alt`). The paper assumes exactly the five used and the tie row. | none |
| 32 | P14.S4.R16.L2 | GlobalTheory.T.grid_field_has_lattices_alt | EXACT | ∀ CF N S Γ, (N-data yield `extensionWithList` = N₁(c)) → RowE at p′ = parametersOfExtension (extensionWithAtProperty N (GridA CF)) S Γ of "∀ comparison t, CompatibilityConditions → HasGrid Fld (b.part t).pt CF". | none |
| 33 | P14.S4.O01 | GlobalTheory.T.linkedAt_hPA_prmR | EXACT | The 23 fields of `PrimRows3` in order; the changed ones checked: (P11) pos = 0 < dQ μ₀ for both levels; (P14) PrincipalLevelBijectivity (level (⊥,1)); (P16) PartsE b for both b; (P17) LUnif; (P18) MLat false; (P21) PartsW false; (P22) GalD (λ only, x with image in W_{j,ϖ} at v₀, v ≠ v₀); (P23) DimParts false. | none |
| 34 | P14.S4.O03 | GlobalTheory.T.bk_law_entries_alt | EXACT (stronger) | (B) = `BkLaw` = RationalMapValues → BuRational (B_u is the rational pairing D.div.Bk; 𝓑_u the complex one). (D5) jump number = `jIdx` = lidx(T, T♯) = ℓ_w(T/T∩T♯) − ℓ_w(T♯/T∩T♯); η_j(w) as in `NumTieG.etaJ`. Lean also assumes WeilRep and DiscreteSeriesExists, discarded by at_hDivG_main_alt. | none |
| 35 | P14.S4.O05 | GlobalTheory.T.entries_combined_real_alt | EXACT (stronger) | (J2) = `GoodPartHasComplexCoordinates`: V₀(μ₀) ≤ range c_F. Extra Lean hypotheses discarded (as the remark says). | none |
| 36 | P14.S7.R07a | Formalism.MainNotions.LocalQuadraticParts.adm2 | EXACT | Changed (b)/(pkg): `DivisionKernelConstantBounds.pkg` = DIVinN → ∃ C x₀ ∀ x ≥ x₀, x₁ < x, Rk.1 ≤ x, ∀ i, Nonempty (DivisionPackageKernel′ … C Cabs); DivisionPackageKernel′ extends DivisionPackageColumns over `Q.toT` (the rows face) with tupTie/evTie (K2), wuTie (K1), hQ/h0 (K3). P13.S6.R07.D1 defines rows face and division package. | none |
| 37 | P14.S7.R07c.L1 | Formalism.L2.SG.GapClosed.gapEv_closed_of | EXACT (stronger) | Lean closedness only on classes whose families have TuSize. Paper: pointwise (GH) for x > x_F from k_low (C_kLow·m⁵·f·L·x^ε ≤ k, jG = 5) and h0_ge (C_h0r r¹⁹ f⁵ L ≤ h0) with nodes gap; GapHyp = (r ≥ 1801, gaps ≥ 16r¹⁹). Proof checked. | none |
| 38 | P14.S7.R07c.L1.rem | (remark, no Lean line) | EXACT | Description of the formal route agrees with gapEv_closed_of (TuSize) and LinkSGap (C_kLow ≥ 8C_Γ, last tier ≥ 29). | none |
| 39 | P14.S7.R08.L1 | Formalism.MainNotions.WeightDegreeSizes.secondComplement_of_inputs | EXACT (stronger) | Lean assumes `ErrC.Large` (c6 ≥ 12, dig ≥ 3, g ≥ 10) but uses only 0 ≤ c.g (C2atG_of); EDef = E explicit; conclusion adm11 with C = 2C_g + C_T + C_G + C_d + C_I; family form = secondComplement_family_of_inputs (the paper names the constant). | none |
| 40 | P14.S7.R07d | GlobalTheory.Top.wire_sel_alt | EXACT | Wording only (last sentence); mathematical statement unchanged. | none |
| 41 | P14.S7.R08 | Formalism.L2.DIV.closed_linkDIVt_of_closed_bridge_kernel | EXACT | Wording only ("proved in the last paragraph of the proof"). | none |
| 42 | P14.S7.R09.rem | (remark, no Lean line) | EXACT | P14.S7.R06 has the second assertion on L_η, "not used in this paper"; the description of L_η agrees with it. | none |

## Details for the DEVIATION entries

### P6.S10.R16.L2 (statement kept) and its remark P6.S10.R16.L2.rem (corrected)

Lean, `Formalism.MainNotions.flipTwoThree.nums_wts_of_fam`
(SevenLogLeLOfPowerBound.lean:698-748):

```
(hT : ∃ Cc x0, ∀ x ≥ x0, ∀ i u, log T_u ≤ Cc · m · L)
(hDl : ∃ x0, ∀ x ≥ x0, ∀ i, |logDerivativeAtOne| ≤ x ^ eps) :
∃ Cn₀, ∀ Cn ≥ Cn₀, ∀ cL ≥ 3, ∃ x0, ∀ x ≥ x0, ∀ i,
  (∀ u, Nums D (Tu u) g₀ g₁ Cn x b (cL·L) b' Sc eta) ∧ (∀ u, Wts D u Cn x b b' Sc eta)
```

with `Cn₀ := max (max 3 (max Cc 0)) (PK.getD 19 0 + 1)` and `PK.getD 19 0 = CYL`
(`flipTwoThree.cyl_eq`). So the Lean statement holds for C_n ≥ max(3, C_T, C_YL+1),
not for every C_n ≥ 3, and it needs the hypothesis on ℓ_d. Its weight half comes from
`wts_of_params (hCn : 3 ≤ Cn)`. Its numerical half comes from `nums_of_params`
(hCnc : Cc ≤ Cn, hCnY : CYL+1 ≤ Cn, hdl : |ℓ_d| ≤ x^ε). Those hypotheses are needed
for the clauses log T ≤ Cn·m·L, log g_i ≤ Cn·L and |dlogL| ≤ Cn·L, none of which is
printed.

The printed lemma keeps only (N1) to (N5), (W1) and (W2). For those clauses it is
true for every C_n ≥ 3 without the ℓ_d hypothesis. Its proof derives them directly
from P3.S4.R21b.L1. I checked each clause against `Nums`/`Wts` and the proof:
- (N2): log(x·b·rd_E/2) ≤ log x + 2L ≤ 3L;
- (N3), (N4): from R21b.L1 (a), with n ≥ 3;
- (N5): (c_L + max(C_T,0))·x^ε ≤ x;
- (W1), (W2): from R21b.L1 (W1), (W2), with 3S_c ≤ C_n·S_c.

So the statement is a different form of the Lean root, true and proved, and neither
form implies the other. P6.S10.R16 (d) uses it with C_n = c_L = 3. Rewriting the
statement in the Lean form would weaken a proved result and invalidate (d), so the
statement was not changed.

The old remark said the formalization proves "the conclusion in a stronger form".
That is inaccurate. The remark now states the Lean form exactly: the hypothesis on
ℓ_d, the threshold C_n⁰ = max(3, C_T, C_YL+1) and the extra clauses. It also says why
the printed form needs neither.

## Notes (EXACT results with remarks)

- P6.S9.R06.D1.rem: a cross-reference was made precise. (W⁺,ρ⁺) is defined in
  P6.S6.R08 (b) (P6_S6_a.tex line 293), and P6.S6.R10 identifies it with a Weyl module.
- P6.S10.R14.L3: the index convention is the transpose of the Lean `blockAct`. This
  is harmless, as explained in the table.
- P4.S3.R13.L7: the Lean root's hypothesis `WeilRepresentationUnitaryPair` (A.5.1)
  is not listed in the statement; the proof cites A.5.1. This file treats Appendix A
  entries as cited theorems, unlike P6_S9_b and P14, which list them as "Assume …".
- P14.S4.R14g.L1: the printed form of the eight clauses is in the later result
  P14.S4.W04 (P14_S4_f). This forward reference is the arrangement announced in
  P14_S4_b, line 250.

## NOT CHECKED (sub-items)

- The meaning of some bundle-level components named in words, beyond the predicate
  names. I checked the predicate names and their top-level conjunctions only:
  - "the four facts (W2)(i)" = `Mem.R3.Holds`;
  - BtVanish's inner form;
  - `Lam3`'s second and third clauses, read against the prose in the proof of
    R10ag.L2 only;
  - the internal structure of `Wire4Alt` (R07d, wording-only change).
- Whether P3.S4.R09's definition of "large for a threshold" gives exactly "every
  entry of c_last ≥ 29" for the threshold of P14.S7.R07c.L1. This was taken from the
  printed proof. The pointwise part of that lemma was checked.

## Files changed

- sections/P6_S10_b.tex: remark res:P6.S10.R16.L2.rem rewritten. Builds with 0
  undefined control sequences.
- sections/P6_S9_b.tex: one cross-reference in res:P6.S9.R06.D1.rem. Builds with 0
  undefined control sequences; the one overfull box, at lines 26–28 of D1 (b), was
  already there.
