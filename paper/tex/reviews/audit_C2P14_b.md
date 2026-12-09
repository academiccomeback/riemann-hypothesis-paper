# Statement audit C2P14_b (P14_S2_g, h, i, j, k)

Source of truth: `E:/Riemann Hypothesis/lean-archive/lean/src`. I read each printed statement against the first root on its `\Lean` line (`rhq.py sig/src`, `rhx.py show`) and unfolded the structures and predicates that root uses. All first Lean names exist.

Totals: 51 results audited. 44 EXACT, 6 DEVIATION, 1 WRONG, 0 NOT CHECKED. 7 statements corrected. 1 Ledger added (`rem:P14.S2.R31e.L6.ledger`).

Rebuilds (`build_section.py`, 0 undefined control sequences each; the undefined references point to other files and are expected):
- `P14_S2_h_audit`
- `P14_S2_i_audit`
- `P14_S2_j_audit`
- `P14_S2_k_audit`

`P14_S2_g.tex` was not changed.

## Table

| Result | First Lean root | Verdict | What differed | What changed |
|---|---|---|---|---|
| res:P14.S2.R23.L1 | Formalism.L2.Forms.Forms0 | EXACT | The section's notation paragraph declares the convention that a Hida setting has ι_E = id. Unfolded: Forms0, ClsTied/ValTied/AtTTied, Transport, LevelMatch, ColDictInto/Bij/Isom, colDictL, ColT inner. | none |
| rem:P14.S2.R23.L1.conv | (remark, no \Lean) | EXACT | Totality conventions and the restricted-class convention agree with the Lean definitions. | none |
| res:P14.S2.R23.L12 | Formalism.L2.SG.LemmaN.lemmaNcGlob_of_exists | EXACT | — | none |
| res:P14.S2.R23.L5 | GlobalTheory.columnLevel_stabTriv | EXACT | Proved for the restricted class, as declared. | none |
| res:P14.S2.R23.L13 | GlobalTheory.T.hermitianLattices_level_one_genus | EXACT | CMData, IsCMUnram, SplitsIn, TLat (relIndex, dualL), GenusMatch. | none |
| res:P14.S2.R23.L14 | GlobalTheory.St.G.levelConj_holds | EXACT | — | none |
| res:P14.S2.R23.L8 | GlobalTheory.St.SpectralData.exists_transport | EXACT | Restricted class, as declared. | none |
| res:P14.S2.R23.L15 | GlobalTheory.T.exists_primitive_vector_norm_neg_hyperbolicPair | EXACT | — | none |
| res:P14.S2.R23.L16 | GlobalTheory.T.exists_haarMeasure_unipotentRadical_covolume_one | EXACT | covol is 0 when there is no fundamental domain; the statement carries this case. | none |
| res:P14.S2.R23.L9 | GlobalTheory.St.SpectralData.exists_setting | EXACT | — | none |
| res:P14.S2.R23.L17 | Formalism.L2.SG.Closed.level_subgroup_properties | EXACT | — | none |
| res:P14.S2.R23.L18 | Formalism.L2.SG.Closed.LocCTied_holds | EXACT | — | none |
| res:P14.S2.R23.L10 | GlobalTheory.fullExists_of_locTied | EXACT | Restricted class, as declared. | none |
| res:P14.S2.R23.L11 | GlobalTheory.FinitenessBundle.finX_of_decay | EXACT | Restricted class, as declared. | none |
| res:P14.S2.R23 | UpperTheory.Lit.exists_spectralData_gap_alt | EXACT | GapHyp (1801 ≤ r, gaps 16 r^19). | none |
| rem:P14.S2.R23.statement | (remark, no \Lean) | EXACT | — | none |
| res:P14.S2.R28.L4 | GlobalTheory.UnramifiedEmbedding.range_le_range_of_isUnramifiedAt | EXACT | — | none |
| res:P14.S2.R28.L5 | GlobalTheory.TowerDifferent.relDifferent_order_bounded | EXACT | Stronger form: c1 = e0², witnessed by the Lean proof. | none |
| res:P14.S2.R28.L6 | GlobalTheory.AdTh.exists_ccIs_equivAt_serOf_oneMapRow_ofFive | DEVIATION | The CcIs clause of the conclusion was dropped. It was replaced by the vague phrase "unimodular Bessel constants (defining the vacuum multiplier ratio)". | Added clause (o), the vacuum identity CcIs, and stated what κ(g), ζ(g) mean. |
| res:P14.S2.R28.L1 | GlobalTheory.T.thetaSeries_rationality_and_coefficientBound | EXACT | RealSide and SerSide checked field by field. | none |
| res:P14.S2.R28.L7 | GlobalTheory.HeckeSupReal.readsCusp_realSide | EXACT | — | none |
| res:P14.S2.R28.L2 | GlobalTheory.T.heckeOperator_preserves_supLattice_realSide | EXACT | — | none |
| res:P14.S2.R30.L4 | GlobalTheory.T.lattice_index_nonzero_iff_under_field_map | EXACT | The printed equality form is witnessed by exists_lidx_eq_mul. | none |
| res:P14.S2.R30.L2 | GlobalTheory.Mem.R3.Rw.datExt0_of_hypotheses | EXACT | — | none |
| res:P14.S2.R30.L3 | GlobalTheory.HeightCounting.Up.exists_of_position | EXACT | Stronger form: (d) is finite at fixed (E,Γ), witnessed by the Lean proof. | none |
| res:P14.S2.R30.L5 | GlobalTheory.Mem.Top.ReW.extend_pinned | EXACT | — | none |
| res:P14.S2.R30ba | GlobalTheory.Fc.BundleCondition | DEVIATION | The transport clause cites R23.L1 (b)–(d), which are stated for ι_E = id. The Hida setting here, like STiesRAlt's X, is general, so the adelic identification extends ι_E. | Added a parenthetical saying that when ι_E ≠ id the identification extends ι_E. |
| res:P14.S2.R34.L8 | GlobalTheory.T.rowSide_definition_both_levels | DEVIATION | r_∇(ς) is an O_L-lattice (rNab is a Submodule), not a matrix. "The O_L-span of the columns of j∘r_∇" does not make sense for it, and it is not the OLatTie clause. | Called r_∇, r⁰_∇ lattices and stated the OLatTie clause (generators in the image of j; x ∈ r_∇ iff j x ∈ M̃; so j(r_∇) = M̃). |
| res:P14.S2.R34.L3 | GlobalTheory.Mem.Top.Bl.ze_u_prm_of_extension_with_law | EXACT | — | none |
| res:P14.S2.R34.L9 | GlobalTheory.T.exists_selected_realization_alt | EXACT | — | none |
| res:P14.S2.R34.L10 | GlobalTheory.T.selected_realization_side_alt | DEVIATION | The statement imported all of L9's hypotheses. Two of them are absent from the Lean root and unused in the proof: the Poincaré-series H_S-membership condition and Δ, h0, c'. | Excluded these two hypotheses explicitly. |
| res:P14.S2.R34.L5 | GlobalTheory.Mem.R3.SelAll.bwit_exists_alt | EXACT | — | none |
| res:P14.S2.R34 | GlobalTheory.Mem.Top.Bl.exBL_isLinked_prmR_alt | EXACT | Stronger form with R = true, witnessed. | none |
| res:P14.S2.R31 | GlobalTheory.T.large_unramified_exponent_bundles_exist_alt | EXACT | The list (P) was matched item by item to the fields of UnitaryGroupThirdPlaceHypotheses, by name only. Each item is the cited appendix statement, audited there. | none |
| res:P14.S2.R31d.L5 | GlobalTheory.T.valsIn_and_fam3_ok_of_coefficientField | WRONG | Conclusion (i) claimed that ξ_I(α) takes all its local values in LL at every finite place. Lean ValsIn gives only the value at the fixed uniformiser, and only at places where ξ_I(α) is unramified. | Restated (i) as ValsIn. |
| res:P14.S2.R31d.L3 | GlobalTheory.Mem.R3.Rw.MultAt.twisted_local_multiplicity_eq | EXACT | — | none |
| res:P14.S2.R31e.L4 | GlobalTheory.Mem.Top.Bl.CoverAt.lg_weberLev | EXACT | — | none |
| res:P14.S2.R31e.L5 | GlobalTheory.Mem.Top.Bl.lUnif_atDat | EXACT | — | none |
| res:P14.S2.R31e.L6 | GlobalTheory.Mem.R3.LiftsAt.ties_at | DEVIATION | (a) assumed orthonormal O_E-lattice frames on V_j, but the root assumes IoExt. Frames imply IoExt via (E), z.pins.char and the ioExt lemma, so the printed form was a weaker true corollary. | Hypothesis replaced by the extremal condition, with a note that frames suffice. Ledger added. |
| res:P14.S2.R31e.L7 | GlobalTheory.T.rational_data_sized_family_alt | EXACT | — | none |
| res:P14.S2.R31e.L1 | GlobalTheory.Mem.R3.Rw.AtDatumEvaluation.atDat_holds_alt | EXACT | — | none |
| res:P14.S2.R31e.L2 | GlobalTheory.T.w_of_weight_residue_char | EXACT | — | none |
| res:P14.S2.R31e.L3 | GlobalTheory.T.lu_of_multiplicity_equal | EXACT | — | none |
| res:P14.S2.R31e.L8 | GlobalTheory.T.localizationFreeStage_trueGroup_columnChoiceStep | EXACT | The pointwise form is witnessed by exists_bare. | none |
| res:P14.S2.R31e.L9 | GlobalTheory.Mem.SProv.exists_sStage_true | DEVIATION | The formal degrees d_σ(τ) were indexed "for every word τ". The Lean index is Tau B.R = R.Psi, the real place indices Φ = \Pl; "word" means column words elsewhere. | "for every real place index τ ∈ \Pl", in the statement and in the matching proof sentence. |
| res:P14.S2.R31e.L10 | GlobalTheory.T.exists_fineAdelicDatum_of_hypotheses | EXACT | — | none |
| res:P14.S2.R31e.L11 | GlobalTheory.T.untwisted_adelic_data_saturated_over_fixed_field | EXACT | — | none |
| res:P14.S2.R31e | GlobalTheory.T.compatibleSystem_weightOne_saturated | EXACT | HypAAlt has 21 fields (a1–a3, a5–a14, a16–a23), as in R31c. MultiplicityCoverHypotheses has 5 fields (cover, h1, h3, multL, multW), as in R31d (1)–(5). ExistsUnlocalizedSaturatedState = StepW Start (∃ P x, SatU P ∧ IsEmpty x.o.N.nd.Loc ∧ ∀ j v, η j v = 0). SatU matches "saturated" in rem:P14.S2.R31d.vocab (e). | none |
| res:P14.S2.R31h.L4 | GlobalTheory.HeightCounting.Up.IsotAtStates.isotInternal_of_multEq | EXACT | OverRows = EvLgG with KPx, ColPin, Holds, ExAt (E), InGeo (Geo), GrpTrue (Ty), GrpAt (Gp), base-level row side p0 and reading Y. RationalReadingWithoutCongruence → MultEq → IsotInternal. (T) = PublishedInputsThirdLayerAlt (14 fields). | none |
| res:P14.S2.R31h.L2 | GlobalTheory.HeightCounting.Up.IsotAtStates.isotInternal_at_states | EXACT | Stronger form: it assumes only statement (4) of R31d. Lean assumes all of MultiplicityCoverHypotheses but its proof uses only hH.multL. | none |
| res:P14.S2.R31h.L3 | GlobalTheory.HeightCounting.Up.sXd_all_alt | EXACT | ThetaDataExists hL = AllSt (SecondIntermediateLevel → ∃ xd : ThData (Dof x), XdAll xd). XdAll holds when xd0 i j b = univ for 1 ≤ j ≤ m. | none |

## Details and Lean evidence

### res:P14.S2.R28.L6 (DEVIATION, corrected)

The root `GlobalTheory.AdTh.exists_ccIs_equivAt_serOf_oneMapRow_ofFive` concludes `∃ cc, CcIs R.θ (Vc D i) (Wc D i) _ (T.U _ O.s0) O.dict O.mu (T.x₀ _ O.s0) (R.ωP i A.μ0) (R.vacP i) cc ∧ ∃ u, ‖u‖ = 1 ∧ O.EquivAt … ∧ SerOf … ∧ OneMapRow …`.

`GlobalTheory.AdTh.CcIs` (GenReads.lean:37-50) is:

```
(∀ k, ‖cc k‖ = 1) ∧ ∀ h γ, AtComp θ W hr U.X dict x₀ h γ → ∀ hx' g bas idx e, IsSympl … → IdxIs … → ∀ ϑ, GenReads U (dict h).1 bas idx e ⟨(dict h).2,hx'⟩ ϑ →
  ∀ w, w.map (finPart D) = 0 → om (1, γ*h) f₀ w = cc (dict h).1 * mu h * cexp (-(π/2) * Σ_b hx(z_b,z_b)) * Π_b ϑ(z_b)
```

`AtComp` means: γ ∈ GQ W, the lattice of γh is the lattice of the component (dict h).1, and (dict h).2 = frMove θ W (γh) x₀.

The printed statement gave only "unimodular Bessel constants … (defining the vacuum multiplier ratio on each component)". That dropped the vacuum identity, which is part of the conclusion. Downstream, `framePin_of_ccIs` uses it in the proofs of L1 and L7.

The new clause (o) states CcIs in words. The parenthetical states (κ(g),ζ(g)) = dict_{j,σ_O}(g), following res:P14.S4.D06, so that κ(g) is not confused with the weight κ_j.

Proof step (1) constructs cc = κ_c/C_c from exactly this vacuum comparison. The proof is unaffected.

### res:P14.S2.R30ba (DEVIATION, corrected)

In the root `GlobalTheory.Fc.BundleCondition`, field `S : STiesRAlt R` carries:
- `tr : ∀ u, Transport X u …`
- `into`, `bij`, `lev`
- `inst : X.B.I = instOf D`

X is an arbitrary Hida setting whose instance is the canonical one. Its identification ι_E is not forced to be the identity. In those notions the adelic identification extends ι_E.

The section-g convention, in the paragraph before res:P14.S2.R23.L1, restricts "Hida setting" to ι_E = id in R23.L1 (b)–(d). The citation therefore covered only that case. The added parenthetical restores the general case. The proof is unaffected.

### res:P14.S2.R34.L8 (DEVIATION, corrected)

The root `GlobalTheory.T.rowSide_definition_both_levels` concludes `RowSideDef3`, whose lattice field is:

```
Mtilde : ∀ t, OLatTie D.what₂.embLL (X.Mtilde (tup t)) (jA t) (rNab D A P ψ t)
```

The definitions are:
- `rNab … : Submodule (𝓞 LL) (Fin (rDim …) → LL)`, defined as `lvlNab = cutNab r (lvlIdem P ψ)`. This is a lattice, not a matrix.
- `OLatTie σ M j N := (∀ v ∈ M.gen, v ∈ range j) ∧ ∀ x, x ∈ N ↔ ∃ c, j x = Σ_{v∈M.gen} σ(c v) • v`.

The printed "O_L-span of the columns of j_ς∘r_∇(ς)" is undefined for a lattice. It was replaced by the OLatTie clause, and r_∇ and r⁰_∇ are now called lattices. The equality j(r_∇) = M̃ follows because a σ0-semilinear map has range closed under σ0(O_L)-combinations. The proof only cites the ties as components of the reading Y, so it is unaffected.

### res:P14.S2.R34.L10 (DEVIATION, corrected)

The root `GlobalTheory.T.selected_realization_side_alt` has these hypotheses, and nothing else:
- the ten published statements;
- hL, N, Γ, and p = parametersOfExtension N SExt.none Γ;
- the extension-law clause;
- K, q, and the stage conditions;
- MultEq;
- R : RecTAlt with RecordCompatibleExtended;
- sP, sS with the HEq ties;
- a, x, y.

The root has no Poincaré-series H_S-membership hypothesis and no Δ, h0, c'. L10's proof (Steps 1–4) uses neither. The printed form imported all of L9's hypotheses, so it was weaker than the root but true. The statement now excludes those two hypotheses explicitly.

### res:P14.S2.R31d.L5 (WRONG, corrected)

The root `GlobalTheory.T.valsIn_and_fam3_ok_of_coefficientField` gives `ValsIn`, defined in IsAbsIrrCharCompIff.lean:88-91:

```
(∀ a P, (I.xi a).UnrAt P → ∃ z : LL, embLL z = (I.xi a).val P) ∧ ∀ a, ∀ P ∈ I.Q a, ∃ z, IsPrimitiveRoot z (Nat.card (kP P))
```

Here `HChar.val v = χ.locK v (unif v)` and `UnrAt v := ∀ unit x, χ.loc v x = 1`.

The printed (i) claimed that ξ_I(α) "takes its local values at 𝔓 in the image of LL" for every finite place 𝔓. That is a conclusion about all local values at every place, including ramified ones. Lean does not prove it, and the printed proof establishes only the Lean version.

(i) now states the value at the fixed uniformiser, at the places where ξ_I(α) is unramified. The root-of-unity clause is kept. The proof covers the corrected statement.

### res:P14.S2.R31e.L6 (DEVIATION, corrected; Ledger added)

The root `GlobalTheory.Mem.R3.LiftsAt.ties_at` assumes:

```
(hI : IoExt z.R.toRealDat) (hU : z.R.toRealDat.LUnif)
```

It does not assume orthonormal frames. `GlobalTheory.T.ioExt_of_weakCharacterisation_of_orthonormal_frames` gives IoExt from:
- `R.WeakCharacterisation F`;
- `ExAt`, that is (E);
- the orthonormal V_j frames.

For a realisation datum, `z.pins.char` supplies the weak characterisation (see the uses in HoldsOfMultiplicityEqual.lean:111 and HoldsFromPrintedInputs.lean:83). The printed form was therefore a true corollary that is weaker than the root.

The statement now assumes the extremal condition (res:P14.S4.D05) and notes that orthonormal frames suffice. That note keeps the downstream use in the proof of res:P14.S2.R31e.L1 valid; it supplies "the orthonormal V_j-frames".

The proof of (a) still derives IoExt from the frames. `rem:P14.S2.R31e.L6.ledger` records that it should use the assumed condition directly. This is listed under needs_proof_repair.

### res:P14.S2.R31e.L9 (DEVIATION, corrected)

The spectral stage of the root `GlobalTheory.Mem.SProv.exists_sStage_true` carries `dsig : Tau B.R → ℝ`, where `Tau R := R.Psi` and `Psi := chD.ker`. This is the half Φ = \Pl of the group, the real place indices.

"Word" refers to column words elsewhere in this Part. Elsewhere the paper writes "formal degrees d_σ(τ) (τ ∈ \Pl)". The statement and the one proof sentence that repeated "word τ" now say "real place index τ ∈ \Pl". Within this result's own proof, `lamSH_isHCParam_and_trueDsig_pos` is stated per HC parameter of the ranks, which is consistent with this reading.

## Notes

- R31 and R31e: the hypothesis bundles were matched field by field, by name, against the lists they cite (R31c, R31d, the appendix). The content of each cited classical statement belongs to the audit of that statement.
- The closure and referee2 reports for P14_S2_g were treated as claims. Their EXACT verdicts agree with this audit.
