# P9_S4_a evidence (chunk P9_S4_a, units P9.S4.R01, P9.S4.R03, P9.S4.R04, P9.S4.R06)

Output: `E:/Riemann Hypothesis/paper/tex/sections/P9_S4_a.tex` (body only; chunk 1 of 2 of Part IX, section 4, with `\section{Degenerations and toroidal compactifications in the form used}`).
Build: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P9_S4_a.tex" --name P9_S4_a` -> OK, `pages=14` (planned ~20.1; ceiling ~32), `0` undefined control sequences, `0` multiply defined labels, `1` overfull box `> 10pt` (`max 39pt`). The `6` undefined references all point to Appendix A entries (`res:A.9.7`, `res:A.9.8`), which live outside this standalone section.

Evidence key: **PROOF-READ** = Lean proof body read directly (either in full or over the indicated line ranges); **STATEMENT-READ** = Lean signature and structure definitions read; **INFERRED** = inferred without reading.

---

## Added results (not in `results_part9.jsonl`; editors to number)
- `res:P9.S4.R03.rem` Remark: The formalisation's moduli-space route to `P9.S4.R03` (requested by Critic 3 in `results_part9.jsonl` note for `P9.S4.R03`).
- `res:P9.S4.R06.L1` Embedding arbitrary degeneration data as an algebraic factor in unitary PEL data (`exists_unitaryPELType_factor_degData`, `exists_pelOK_factor`; split as required from `P9.S4.R06`).
- `res:P9.S4.R06.L2` Extension of ring actions to uniformised semi-abelian schemes (`exists_ringAction_extension_to_uniformised_semiAbelian`, `exists_oLinear_of_oAct`; split as required from `P9.S4.R06`).
- `res:P9.S4.R06.L3` Idempotent image and uniformisation of an algebraic factor (`IdemImage.isSemiAbelian_image`, `idempotentFactor_uniformised_of_degData_factor`, `factor_unif`; split as required from `P9.S4.R06`).

Note: The blueprint `TRACING QUEUE` item `GlobalTheory.T.hasSemiAbelianUniformisation_of_labelledCover` for `P9.S4.R06` is already unit `P9.S4.R04`(b) (`GlobalTheory.Mum.hasFin_of_labCover`), so no duplicate lemma is added; `P9.S4.R06` cites `\cref{res:P9.S4.R04}`(b) directly.

---

## P9.S4.R01 (Degeneration data and uniformisations; `definition`, Origin F, Ready C)
- **PROOF-READ / STATEMENT-READ (definitions read in full):**
  - `ReciprocityTheory.ChartRestriction.G.Out.AdmBase`, `DegPre`, `DegPre.PsiEven`, `DegPre.TauBimult`, `DegPre.PsiIn`, `DegData` (`ExtensionDescent/ThickTransComp.lean`, 1--120)
  - `ReciprocityTheory.ChartRestriction.G.Out.Rigidified`, `Sym`, `RelAmple`, `KTriv`, `PolAV` (`ExtensionDescent/NonzeroLocus.lean`)
  - `ReciprocityTheory.ChartRestriction.G.Out.GtCoord`, `UnifPre` (`ExtensionDescent/DegUnif.lean`, 100--182)
  - `ReciprocityTheory.ChartRestriction.G.Out.Unif` (`ExtensionDescent/DegExp.lean`, 135--146)
  - `ReciprocityTheory.ChartRestriction.G.Semi.IsAbelianScheme`, `IsSemiAbelian` (`SemiabelianSchemes/AbelianSchemeQuotients/IsAbelianScheme.lean`)
  - `ReciprocityTheory.ChartRestriction.G.LB`, `CubicalStr`, `Theta`, `abelian₂` (`SemiabelianSchemes/CubicalStructures/CubeSymmetricSwapFirst.lean`)
  - `ReciprocityTheory.ChartRestriction.G.Geo.Tor.Host`, `Datum`, `Level`, `OAct`, `TraceFormTwistIso`, `TateIsoQ` (`ToroidalCompactification/TwoWeightEqOneAddRoot.lean`, 1--120; `UniformisationConclusion.lean`, 35--160)
  - `GlobalTheory.Mum.Base`, `FinExt`, `PelOK`, `Has`, `HasFin`, `Modif`, `LabCover` (`Divisors/ExistsToricRankOne.lean`, 1--230)
  - `GlobalTheory.LN.CDvr`, `cDvr_iff` (`Degenerations/AdmissiblePadicIntMaximalIdeal.lean`, 1--40)
- **STATEMENT-READ (extra theorem roots in `P9.S4.R01.lean_roots`):**
  - `GlobalTheory.ZH.GeoHalf.zhGeo`, `GlobalTheory.T.semiAbelianScheme_uniformisation_exists_geometric`, `GlobalTheory.T.zarhinGeometric_of_semistableReduction`, `GlobalTheory.Desc.descent_semiAbelian`, `GlobalTheory.T.exists_degenerationData_uniformisation_of_torsionCount`, `GlobalTheory.UU.exists_degData_unif`.
- **Sketch vs Lean Disagreements:**
  - `P9.S4.R01` is typed as `definition` (`deps: []`, `est_pages: 0.5`), whereas `results_part9.jsonl` lists six theorem roots (`zhGeo`, `semiAbelianScheme_uniformisation_exists_geometric`, etc.) inside `P9.S4.R01.lean_roots`. Those theorems are not part of the definition and are omitted from `P9.S4.R01`'s printed statement and `\Lean{...}` line (the definition roots `AdmBase`, `DegPre`, `DegData`, `UnifPre`, `Unif`, `Base`, `CDvr`, `PelOK` are listed).
  - Unitary host/PEL/action definitions (`Host`, `Datum`, `PelOK`) are referenced by `P9.S4.R03` and `P9.S4.R04` before `P9.S6.R01`, so they are unfolded explicitly inside `P9.S4.R01`(5).
- **STATEMENT PASS (Ready C):**
  - Unfolded `AdmBase` (Noetherian integrally closed $I$-adically complete domain), `Base` (local of char~$0$ with `AdmBase`), `CDvr` (complete DVR of char~$0$), `IsAbelianScheme`, `IsSemiAbelian`, `RigLB`, `CubicalStr`, `PolAV` (trivial $K(\mathcal{L})$), `DegPre`, `DegData` (including `PsiEven`, `TauBimult`, `PsiIn`), `IsPullDeg`, `UnifPre`, `Unif` (including `GtCoord` quotients modulo $I^{\mathsf{e}+1}$ and `ExpBij` for $\mathsf{k} \ge 1$), `Host` ($d \equiv 7 \pmod{16}$ prime, $\varpi_d^2=-d$, $2w_0=1+\varpi_d$, $\cO_E/\cO_{E^+}$ unramified), `Datum` (projective $\cO_E$-module $\Lambda$ of rank $s^++s^-$, unimodular $\cO_E$-hermitian alternating $E_\Lambda$, complex structure $J_\R$, trace formulas), `OAct`, and `PelOK` ($s^+=s^-\ge 1$, `TraceFormTwistIso`, `LieMult` balance, `TateIsoQ`). Zero Lean identifiers in text. PASS.

---

## P9.S4.R03 (Uniformisation over a complete DVR for unitary-type data; `theorem`, Origin R, Ready C)
- **PROOF-READ:**
  - `GlobalTheory.MumTrait.exists_unif_of_pelOK` (`Proofs/DivisorProofs/ExistsMumfordUniformisationUnitaryTypeTrait.lean`, 1--30)
  - `GlobalTheory.T.exists_mumfordUniformisation_unitaryTypeTrait` (`ExistsMumfordUniformisationUnitaryTypeTraitStatement.lean`, 1--13)
  - `GlobalTheory.UTraitHyp.hypS_generic` (`LineBundleSymmetryHypothesisGenericUnitaryUnifor.lean`, 1--29)
  - `GlobalTheory.ZH.HypS` (`Definitions/Degenerations/RigGen.lean`, 1--15)
  - `GlobalTheory.TraitArc.exists_input_recovering` (`ExistsArcDatumRecoveringUnitaryDataCompleteDVR.lean`, 1--120)
  - `GlobalTheory.PartI` / `GlobalTheory.partI_of_semistableReduction` (`ModuliProofs/PartOneOfSemistableReductionPadicPolarized.lean`)
- **STATEMENT-READ:**
  - `GlobalTheory.T.exists_complete_dvr_local_finite_extension`, `GlobalTheory.T.exists_arcDatum_recovering_unitaryData_completeDVR`, `GlobalTheory.T.exists_point_arcData_at_uniformiser_completeDVR`, `GlobalTheory.T.lineBundleSymmetryHypothesis_generic_unitary_uniformised`.
- **Sketch vs Lean Disagreements:**
  - Per Critic 3's instruction in `results_part9.jsonl`, `P9.S4.R03` is proved by direct reduction (`Origin R`) to Mumford's construction (`\cref{res:A.9.8}`, Faltings--Chai Ch.~III §§4--6, Thm.~III.6.1 / Lan §4.5) taking $R_1 = R$ and $\rho = \mathrm{id}_R$, deriving `HypS` via functoriality of the $\cO_E$-action at $w_0$ and $\bar w_0$ (`TraceFormTwistIso` in `PelOK`, matching `hypS_generic`). The formalisation's moduli-space route (constructing proper local systems of moduli models `PartI` from `A.9.7` and encoding $D$ via `exists_arcDatum_recovering_unitaryData_completeDVR`) is summarised in `\cref{res:P9.S4.R03.rem}`.
  - Note that Lean's `HypS` writes `w * wd = 1` using multiplicative `MonObj` syntax on `Over S` for group-scheme endomorphism addition $w + w^\dagger = \mathrm{id}$; confirmed from `hypS_generic` (line 25: `← t.act.add`) and printed as additive group-scheme endomorphism addition.
- **STATEMENT PASS (Ready C):**
  - Unfolded `CDvr`, `Host`, `Datum`, `DegData`, `OAct`, `PelOK`, `IsPullDeg`, `IsSemiAbelian`, `Unif`, and `HypS`. PASS.

---

## P9.S4.R04 (From a trait to a complete normal base: labelled covers; `theorem`, Origin F, Ready A)
- **PROOF-READ:**
  - `GlobalTheory.Mum.exists_labCover_of_pelOK`, `exists_odd_prime_isUnit_in_localRing` (`ExistsLabelledCoverUnitaryPELTypeFiniteExt.lean`, 1--64)
  - `GlobalTheory.Mum.hasFin_of_labCover` (`HasSemiAbelianUniformisationOfLabelledCover.lean`)
  - `GlobalTheory.Mum.has_of_hasFin` (`HasSemiAbelianUniformisationOfFiniteExt.lean`, 1--31)
  - `GlobalTheory.Mum.has_of_galois_action` (`UniformisedSemiAbelianGaloisDescent.lean`, 1--30)
  - `GlobalTheory.zhSt_holds` (`ZarhinNormalProjectiveModelExistsProof.lean`), `GlobalTheory.ZH.ZHSt` (`ImmersedBy.lean`, 105--124)
  - Sub-proof files inspected in prior session: `ExistsLabelledSemiAbelianCoverFiniteExtension.lean`, `ExistsUniformisedCoverFiniteExtOfSymmetric.lean`, `ExistsTorsionLabelsFiniteExtensionGaloisEquivari.lean`, `NonemptyLabelledCoverOfOddPrime.lean`, `ExistsLabelledCoverEmbeddingClosedFibre.lean`, `SemiAbelianDescendsOfClosedFibreEmbedding.lean`, `ExistsFiniteExtensionUniformisationOfTraitUnif.lean`, `ExistsGeometricFibreIsoOfTraitUniformisation.lean`, `ExistsUniformisedTraitDescentFiniteExt.lean` (1--120), `ExistsTorsionLabelsUniformisedDominatingTrait.lean` (1--120), `ExistsFiniteExtensionGaloisEquivariantLabels.lean`, `ExistsSectionsPrescribedReductionFiniteExt.lean` (1--120), `ExistsClosedFibreThetaEmbeddingOfSections.lean`, `ExistsSmoothModelNearClosedFibreEmbedding.lean`, `MulDescendsNearClosedFibreOfEmbedding.lean`, `SemiAbelianDescendsOfDescendsNearClosedFibre.lean`.
- **STATEMENT-READ:**
  - All corresponding `*Statement.lean` declarations and `GlobalTheory.PrimeUnif.exists_cdvr` (`ExistsUniformisationCompleteLocalDomainPrime.lean`, 38--56).
- **Sketch vs Lean Disagreements:**
  - Blueprint `results_part9.jsonl` tagged `P9.S4.R04` as `[Origin R | Mode reduce]` with `deps: ["P9.S4.R03", "A.9.7"]`. Because `LabCover` (proper modification + semi-abelian cover + torsion labels + all-trait uniformisation) is a proof-internal device with no matching classical theorem in `\cref{res:A.9.7}`, no reduction exists; in accordance with rule `W4` (*"if no reduction exists, prove in full following the archive at the census estimate"*), `P9.S4.R04` carries `\Origin{F}` and is proved in full following the archive (calling `\cref{res:A.9.7}` for Zarhin's projective model `zhSt_holds` and Raynaud/Faltings--Chai semi-abelian uniqueness over DVRs).
- **STATEMENT PASS (Ready A):**
  - Unfolded `Base`, `PelOK`, `FinExt`, `IsPullDeg`, `LabCover` (`Modif`, `IsSemiAbelian`, `CP` cubical bundle, odd prime invertible in $R'$, $\mathsf{p}^{\mathsf{j}}$-torsion `Labels` on `QkPt`, and `trait` uniformisation clause), `HasFin`, and `Has`. PASS.

---

## P9.S4.R06 (Semi-abelian uniformisation over complete normal bases; `theorem`, Origin F, Ready A, Split REQUIRED)
- **PROOF-READ:**
  - `GlobalTheory.Mum.has_of_base` (`HasSemiAbelianUniformisationCompleteNormalBase.lean`, 1--53)
  - `GlobalTheory.Mum.has_of_subsingleton` (`HasOfSubsingleton.lean`, 1--41)
  - `GlobalTheory.Mum.exists_pelOK_factor` (`ExistsUnitaryPELTypeFactorDegData.lean`), `GlobalTheory.Mum.exists_host` (`ExistsHost.lean`, 1--15), `GlobalTheory.HostModel.E21` & `host` (`OneAddZeta21PowSevenAddPowFourteenEqZero.lean`, 140--160, 295--316), `GlobalTheory.Mum.unimodLattice` (`UnimodLatticeBarBar.lean`), `GlobalTheory.Mum.tens_pelOK` (`TensorDegDataUnitaryType.lean`), `GlobalTheory.Mum.Tens.nonempty_factor` (`ExistsAlgebraicFactorOfUnimodularTensor.lean`)
  - `GlobalTheory.Mum.exists_oLinear_of_oAct` (`ExistsRingActionExtensionToUniformisedSemiAbelia.lean`, 1--60), `GlobalTheory.Mum.genericEnd_extends` (`SemiAbelianGenericEndomorphismExtends.lean`, 1--23), `GlobalTheory.Mum.IdemImage.isSemiAbelian_image` (`IsSemiAbelianImage.lean`, 1--24)
  - `GlobalTheory.Mum.factor_unif` (`IdempotentFactorUniformisedOfDegDataFactor.lean`, 1--42)
  - Plus proof files inspected in prior session: `ExistsTensorDegenerationDataOfUnimodularPosDef.lean`, `ExistsIntegerRingActionOnTensorDegenerationDataA.lean`, `ExistsGenericEndomorphismMumfordRingAction.lean`, `UniformisedGroupEndomorphismUniqueOfThickeningAc.lean`, `SemiabelianUniformizationLinearActionTransfer.lean`, `HasSemiAbelianUniformisationOfFiniteExtTrans.lean`.
- **STATEMENT-READ:**
  - `GlobalTheory.T.hasSemiAbelianUniformisation_complete_normal_base`, `GlobalTheory.T.exists_unitaryPELType_factor_degData`, `GlobalTheory.T.exists_ringAction_extension_to_uniformised_semiAbelian`, `GlobalTheory.T.idempotentFactor_uniformised_of_degData_factor`, `GlobalTheory.T.mumford_formalEndomorphism_algebraic`, `GlobalTheory.Mum.Factor`, `GlobalTheory.Mum.Factor.Alg`, and all `*Statement.lean` declarations for `.L1`--`.L3`.
- **Extra Dependencies Not in Blueprint `deps`:**
  - `P9.S4.R06.L2` calls `GlobalTheory.Mum.genericEnd_extends`, which invokes `GlobalTheory.Published.SemiAbelianHomExtension` (`\cref{res:A.9.7}`, Faltings--Chai Ch.~I, Prop.~2.7). `A.9.7` is already an ancestor of `P9.S4.R03` and `P9.S4.R04`, so no topological order violation occurs, but editors should record `A.9.7` directly in `P9.S4.R06.deps` if desired.
- **STATEMENT PASS (Ready A):**
  - Unfolded `Base`, `DegData`, `IsSemiAbelian`, `Unif`, `Host` (`E21 = \Q(\zeta_{21})`, $d=7$), `Datum`, `PelOK`, `Factor`, `Factor.Alg`, `OLinear`, and `IsGrpPullback`. PASS.

---

## DELEGATED TO THE FORMALIZATION
(All 42 `\LeanRef` pointers appearing in `P9_S4_a.tex`; every declaration's signature or full proof body was read before delegation.)

1. `GlobalTheory.T.lineBundleSymmetryHypothesis_generic_unitary_uniformised` — STATEMENT-READ (with `hypS_generic` PROOF-READ) — routine transfer of `TraceFormTwistIso` along the generic fibre isomorphism of a uniformisation to `HypS`.
2. `GlobalTheory.TraitArc.exists_input_recovering` (in Remark) — PROOF-READ — auxiliary arc-datum construction in the formalisation's moduli-space remark.
3. `GlobalTheory.T.exists_arcDatum_recovering_unitaryData_completeDVR` (in Remark) — STATEMENT-READ — packaging the recovering arc datum in the moduli-space remark.
4. `GlobalTheory.PrimeUnif.exists_cdvr` (in `R04`(a)) — STATEMENT-READ — standard existence of a dominating complete DVR of characteristic $0$ via blowing up $\mathfrak{m}_R$, localising at a codimension-$1$ prime, and completing.
5. `GlobalTheory.T.exists_geometricFibreIso_of_traitUniformisation` — PROOF-READ — algebraic descent of theta coordinates / polarised abelian variety from $\overline{\mathrm{Frac}(V')}$ to $\overline{\mathrm{Frac}(R)}$.
6. `GlobalTheory.T.exists_uniformisedTrait_descent_finite_ext` — PROOF-READ (1--120) — finite-extension descent of an abelian variety and dominating DVR trait uniformisation.
7. `GlobalTheory.T.exists_torsionLabels_uniformisedDominatingTrait` — PROOF-READ (1--120) — extracting `OneTrait` torsion labels from a dominating DVR uniformisation.
8. `GlobalTheory.T.exists_finite_extension_galois_equivariant_labels` — PROOF-READ — finite field extension trivialising $\mathsf{p}^{\mathsf{j}}$-torsion labels to enforce Galois equivariance.
9. `GlobalTheory.zhSt_holds` — PROOF-READ / STATEMENT-READ (`ZHSt`) — Zarhin's projective model statement proved from semistable reduction (`\cref{res:A.9.7}`).
10. `GlobalTheory.T.exists_uniformised_cover_finite_ext_of_symmetric` — PROOF-READ — packaging Zarhin's projective model with the finite-extension abelian variety and cubical bundle.
11. `GlobalTheory.T.nonempty_labelled_cover_of_odd_prime` — PROOF-READ — checking that separatedness and Galois-equivariant torsion labels glue trait uniformisations into a `LabCover`.
12. `GlobalTheory.T.exists_sections_prescribed_reduction_finite_ext` — PROOF-READ (1--120) — producing sections in $H^0(G_1, \mathcal{L}_{G_1}^{\otimes \mathsf{k}})$ with prescribed special-fibre reduction over a finite extension.
13. `GlobalTheory.T.exists_labelledCover_embedding_closedFibre` — PROOF-READ — projective immersion $H \to \mathbb{P}^N_{R_1}$ near the closed fibre from those sections.
14. `GlobalTheory.T.exists_smooth_model_near_closedFibre_embedding` — STATEMENT-READ (and proof inspected via `ExistsSmoothModelNearClosedFibreEmbedding`) — Stein factorisation / Zariski connectedness descent of the locally closed model near the closed fibre.
15. `GlobalTheory.T.mul_descends_near_closed_fibre_of_embedding` — STATEMENT-READ — descent of group multiplication, inverse, and identity near the closed fibre via $\pi_{1,*}\mathcal{O}_{S_1} = \mathcal{O}_{\mathrm{Spec}\,R_1}$.
16. `GlobalTheory.T.semiAbelian_descends_of_closedFibre_embedding` — PROOF-READ — Weil/Raynaud extension from a closed-fibre group chunk to a semi-abelian scheme over $R_1$.
17. `GlobalTheory.Mum.descend_of_near` — PROOF-READ (via `SemiAbelianDescendsOfDescendsNearClosedFibre`) — descent of the cubical line bundle alongside the semi-abelian group law.
18. `GlobalTheory.PrimeUnif.exists_cdvr` (in `R04`(b)) — STATEMENT-READ — existence of a dominating complete DVR $(W,\mathfrak{m}_W)$ over $R_1$.
19. `GlobalTheory.T.exists_finiteExtension_uniformisation_of_trait_unif` (in `R04`(b)) — PROOF-READ — splitting the $\mu_2$-obstruction on the special-fibre torus and descending formal Fourier--Jacobi expansion bijections from $W''$ to $R'$.
20. `GlobalTheory.T.exists_galois_closure_local_domain_extension` — STATEMENT-READ — integral closure of a complete Noetherian integrally closed local domain in a Galois closure of a finite fraction-field extension.
21. `GlobalTheory.T.hasSemiAbelianUniformisation_pullback_injective_local` — STATEMENT-READ — base change of a Mumford uniformisation along a finite injective local homomorphism.
22. `GlobalTheory.T.exists_galoisAction_on_uniformisedGroup_pulledData` — STATEMENT-READ — lifting the Galois action on pulled-back degeneration data canonically to $(G'', A'', \mathcal{L}_{G''})$.
23. `GlobalTheory.T.uniformised_semiAbelian_galois_descent` — PROOF-READ (1--30, `has_of_galois_action`) — effective Galois descent of $(G'', A'', U'')$ from $R''$ to $R$.
24. `GlobalTheory.Mum.exists_host` — PROOF-READ — explicit CM host datum on $E = \Q(\zeta_{21})$ with $d=7$, $\varpi_7 = \sqrt{-7}$, $w_0=(1+\sqrt{-7})/2$.
25. `GlobalTheory.Mum.unimodLattice` — PROOF-READ — construction of the positive-definite symmetric unimodular $\Z$-lattice $W + W^T$ with $\cO_E$-action.
26. `GlobalTheory.T.exists_tensorDegenerationData_of_unimodular_posDef` — STATEMENT-READ — checking the tensor degeneration datum axioms for $D \otimes_\Z W$.
27. `GlobalTheory.TensAct.exists_integer_ring_action_on_tensor_degeneration_data` — STATEMENT-READ — transferring the $\cO_E$-action and twist-form identity to $D \otimes_\Z W$.
28. `GlobalTheory.Mum.tens_pelOK` — PROOF-READ — constructing $(\Lambda, E_\Lambda, J_\R, s^+, s^-)$ and checking `LieMult` and `TateIsoQ` for $D \otimes_\Z W$.
29. `GlobalTheory.Mum.Tens.nonempty_factor` — PROOF-READ — verification that the first coordinate projection gives a `Factor` of $D$ in $D'$.
30. `GlobalTheory.T.exists_algebraic_factor_of_unimodular_tensor` — STATEMENT-READ — checking the matrix algebraicity identities (`Factor.Alg`) for $e_{\mathrm{id}}, f_{\mathrm{tr}}, g_{\mathrm{inv}}$.
31. `GlobalTheory.T.exists_adjointEndomorphisms_action_uniformisedThickenings` — STATEMENT-READ — functoriality of finite thickenings $G_{\mathsf{e}}$ under $O$-actions on $D$.
32. `GlobalTheory.Mum.GenericEnd.exists_generic_of_formal` — STATEMENT-READ — inducing the generic-fibre endomorphism on $A_\eta$ from the formal Fourier--Jacobi endomorphism action.
33. `GlobalTheory.Mum.genericEnd_extends` — PROOF-READ — reducing semi-abelian endomorphism extension to `SemiAbelianHomExtension` (`\cref{res:A.9.7}`).
34. `GlobalTheory.T.mumford_formalEndomorphism_algebraic` — STATEMENT-READ — checking equality of $\eta_G(s)|_{G_{\mathsf{e}}}$ and $b_{\mathsf{e}}$ via Fourier--Jacobi coefficients.
35. `GlobalTheory.T.uniformisedGroup_endomorphism_unique_of_thickening_action` — STATEMENT-READ — uniqueness of group endomorphisms on $G$ determined by thickening actions, yielding the ring axioms.
36. `GlobalTheory.T.rosatiAdjoint_genericFibre_of_acts_star` — STATEMENT-READ — transferring thickening Rosati-compatibility to $\Lambda(\mathcal{L}_A)$ on $A_\eta$.
37. `GlobalTheory.SS.smConn_idempotent_splits` — STATEMENT-READ — splitting an idempotent monoid homomorphism on a smooth geometrically connected separated group scheme as an equaliser retract.
38. `GlobalTheory.SS.isSemiAbelian_of_retract` — STATEMENT-READ — verifying that a retract of a semi-abelian scheme has torus-by-abelian-variety geometric fibres.
39. `GlobalTheory.T.semiabelian_uniformization_linear_action_transfer` — STATEMENT-READ — transferring an $O$-linear uniformisation to an algebraic factor along a dominating complete DVR trait.
40. `GlobalTheory.T.exists_finiteExtension_uniformisation_of_trait_unif` (in `R06.L3`) — PROOF-READ — descending the factor trait uniformisation to a finite local extension of the base.
41. `GlobalTheory.Mum.has_of_subsingleton` — PROOF-READ — verifying the trivial-rank degeneration uniformisation ($X=\{0\}$, $G=B$) modulo every power $\mathfrak{m}_R^{\mathsf{e}+1}$.
42. `GlobalTheory.Mum.hasFin_of_finExt` — STATEMENT-READ — transitivity of finite injective local extensions of complete normal local bases for `HasFin`.

---

## Ledger
None. All real mathematical arguments in `P9.S4.R01`, `P9.S4.R03`, `P9.S4.R04`, and `P9.S4.R06` (with split helper lemmas `.L1`--`.L3`) are presented in the text or reduced cleanly to Appendix A (`\cref{res:A.9.7}`, `\cref{res:A.9.8}`).

---

## REVIEW RESPONSES
All blockers, majors, wrong/deviating statements, and minors identified in `E:/Riemann Hypothesis/paper/tex/reviews/P9_S4_a.review.md` were fixed in place in `E:/Riemann Hypothesis/paper/tex/sections/P9_S4_a.tex`:

1. **`P9.S4.R01` (Blockers & Deviations Fixed):**
   - Added the $I=\emptyset$ factor $\pi_{H^2}^*(0_H^*\mathcal{L})$ to $\Lambda(\mathcal{L})$ and $\pi_{H^3}^*(0_H^*\mathcal{L})^{-1}$ to $\Theta(\mathcal{L})$ matching `CubeSymmetricSwapFirst.lean:150-169`.
   - Fixed `Unif` / `DegPre.FamFE` (`ThickTransComp.lean:164-193`, `DegExp.lean:92-145`): stated the exact bundle $\mathcal{L}_\eta^{\otimes(\mathsf{k}-1)} \otimes T_{c(\alpha)_\eta}^*\mathcal{L}_\eta \otimes c(\alpha)_\eta^*\mathcal{L}_\eta^{-1} \otimes \pi_{B_\eta}^*(0_{B_\eta}^*\mathcal{L}_\eta)$ and the exact Mumford--Raynaud functional equation $\phi_{\alpha+\mathsf{k}\chi} = \psi(\chi)^{\mathsf{k}}\tau(\chi,\alpha)\mathrm{rig}_\eta^{\mathsf{k}} \cdot T_{c(\chi)_\eta}^*\phi_\alpha$, together with denominator clearing $\lambda_0 \in R\setminus\{0\}$ and finite-level expansions $w_{\mathsf{e}}^{\otimes \mathsf{k}} \sigma|_{G_{\mathsf{e}}} = \sum_\alpha \pi_{\mathsf{e}}^*(\varphi_\alpha|_{B_{\mathsf{e}}})\vartheta_{\mathsf{e}}(\alpha)^{-1}$.
   - Fixed `DegPre.OAct` (`RosatiAdj.lean:62-66`) to require $c(\alpha\chi)=\alpha\cdot c(\chi)$ and `TauBal` rather than commuting with $\psi$ and $\mathrm{rig}_{\mathcal{L}}$.
   - Fixed `IsPullDeg` (`UnifBaseChangeSt.lean:26-46`) by dropping $(\mathrm{cub}',\mathrm{sym}')$ and noting the Zariski open extension $W \subseteq S$ for $\psi$.
   - Added missing precision: geometrically connected fibres (`IsAbelianScheme`), relative dimension $\mathsf{g}$ and Zariski-local symmetry (`PolAV`), trivialising open chart formulation for `PsiIn`, and explicit definitions of $Q_{\mathsf{n}}(D,F)$ (`GtPtF`, `QkPt`, `QkPt.Equiv`) and the degeneration Weil pairing (`PhiRel`, `WeilQkIs`, `TateIsoQ.tower`).

2. **`P9.S4.R03` & `P9.S4.R03.rem` (Major & Build Fixes):**
   - Changed `"as rigidified line bundles"` to `"as line bundles"` matching `HypS` (`LBIso`); broke display line 75 across two lines to eliminate the `38.77pt` overfull `\hbox`. (Also note `IsLocalHom \rho` is automatic for $\rho = \mathrm{id}_R$, and for any finite injective homomorphism between local domains.)
   - Removed the misplaced pointer `GlobalTheory.T.lineBundleSymmetryHypothesis_generic_unitary_uniformised` from the `\Origin{R}` proof of `R03`, deriving $\mathcal{L}_A \cong (\mathrm{id}_{A_\eta}, w)^*\Lambda(\mathcal{L}_A)$ from `TraceFormTwistIso` and functoriality of Mumford's construction (`\cref{res:A.9.8}`, Faltings--Chai Ch.~III §§4--6). Moved `lineBundleSymmetryHypothesis_generic_unitary_uniformised` accurately into `P9.S4.R03.rem`, replaced `"complete regular local bases"` with `"complete normal local bases (together with arc-data boundary liftings)"` matching `Model.N3`/`N4`, and renamed $X_o \to X_l$ (Rule C.1).

3. **`P9.S4.R04` (Deviation & Major Proof Fixes):**
   - Added the required line-bundle compatibility `LBIso U'.LG.L (P.L.L.pull β)` and universal algebraically closed field $F/\mathrm{Frac}(W')$ to Bullet 4 of `LabCover` (`ExistsToricRankOne.lean:131`).
   - Corrected `(a)` to trivialise $\mathsf{p}$-torsion ($Q_{\mathsf{p}}, A[\mathsf{p}]$) followed by Serre's lemma at square levels $(\mathsf{p}^{\mathsf{i}})^2$, dropped the excellence/Nagata claim, and replaced the erroneous application of `R03` along arbitrary traits with the actual mechanism: Zarhin's projective model `UCover` (`zhSt_holds`) already provides trait uniformisations of $G_{W'}$, which `recognition_degData_labels_at_every_trait` recognises as pullbacks of $D'$ matching `lab`.
   - Sketched all non-routine real arguments in `(a)`--`(c)` directly in prose (`Ext D` Raynaud torus extension, projective theta immersion and integral families `IntFam` in `SecsAsm.secs_exists`, finite modification `extend_finiteModif`, Stein factorisation + group chunk + Weil/Raynaud descent `exists_near`/`descend_of_near`, `EvenOn` + `exists_uniformisation_completeLocal_evenOnTorus` + common-trait comparison in `exists_finExt_unif`, and `exists_near_galois_quotient` + `has_of_galAct`), removing non-routine `dom=127..691` `\LeanRef` pointers that previously stood in for missing arguments.

4. **`P9.S4.R06.L1` (Blocker Statement & Proof Fixes):**
   - Fixed statement LHS from $\mathcal{L}$ to $\Lambda(\mathcal{L})$ matching `Factor.w` (`TateProductRigidificationTrivial.lean:43`), and noted $O$ is a not-necessarily-commutative ring with involution.
   - Replaced the false `$f_{\mathrm{tr}} = 1$` / `"symmetric $e_{\mathrm{id}}$"` matrix claim with $S := W + W^T$, $A^* = S^{-1}A^T S$, $e_{\mathrm{id}} = E_{00}$, $f_{\mathrm{tr}} = S^{-1}$, $g_{\mathrm{inv}} = S$, and $\mathsf{b} = S_{00} \ge 1$, executing the algebraicity matrix checks directly on the page (`TensO.idem_binv_alg`), and sketched the `tens_pelOK` construction ($\mathsf{N} = s[\cO_E:\Z]$, $\Lambda$ of signature $s^+=s^-$, Lie multiplicities, and symplectic evaluation maps).

5. **`P9.S4.R06.L2` (Deviation & Major Proof Fixes):**
   - Replaced the unformalised thickening-Rosati claim with the exact `UnifPre.OLinear` properties (generic compatibility with Rosati-compatible $\eta_A$, quotient compatibility with $\eta_O(s)$ on $B_{\mathsf{e}}$, and $s^*$-action on the torus $T_{\mathsf{e}}$; uniqueness from thickening actions).
   - Fixed the reversed proof stages to follow `mumford_formalEndomorphism_algebraic` -> `exists_generic_of_formal` -> `uniformisedGroup_endomorphism_unique_of_thickening_action` -> `rosatiAdjoint_genericFibre_of_acts_star`, sketching the four algebraisation steps of `mumford_formalEndomorphism_algebraic` in full prose and renaming $b_{\mathsf{e}} \to h_{\mathsf{e}}$ (Rule C.1).

6. **`P9.S4.R06.L3` & `P9.S4.R06` (Major & Minor Fixes):**
   - Replaced the fabricated `"\mathcal{L}_G := (\mathrm{id}_G, g_{\mathrm{inv}}\text{-part})"` proof of `(ii)` with the real Lean argument: defining the biextension $Q := (\iota_G,\eta_{G'}(f_{\mathrm{tr}})\circ\iota_G)^*\Lambda(\mathcal{L}_{G'})$, verifying symmetry, cubical additivity, diagonal ampleness, and trivial Mumford kernel (`pairing_kernel_trivial`) from `Factor.Alg`, descending $Q_\eta$ to a principal polarisation (`exists_finite_extension_mumford_bundle_polarisation`), extending to an even cubical structure $P_9$ (`exists_evenCubicalStructure_of_genericPolarisation_extension`), comparing with $D_9$ via `FactorIdent.samePol_pull`, twisting by a $2$-torsion section to uniformise over a dominating trait, and descending via `R04`(b) Step~3.
   - In `P9.S4.R06` Case~1, renamed $f_0 \to \phi_0$ (Rule C.1) and noted denominator clearing + Krull intersection ($\bigcap \mathfrak{m}_R^{\mathsf{e}+1} = 0$).

---

## DELEGATED TO THE FORMALIZATION (POST-REPAIR)
(Non-routine high-`dom` theorems from the pre-repair list—namely `nonempty_labelled_cover_of_odd_prime`, `exists_sections_prescribed_reduction_finite_ext`, `exists_labelledCover_embedding_closedFibre`, `exists_smooth_model_near_closedFibre_embedding`, `semiAbelian_descends_of_closedFibre_embedding`, `descend_of_near`, `exists_finiteExtension_uniformisation_of_trait_unif`, `uniformised_semiAbelian_galois_descent`, `tens_pelOK`, `mumford_formalEndomorphism_algebraic`, and `semiabelian_uniformization_linear_action_transfer`—are now sketched in full in prose and removed from `\LeanRef` delegation; only genuine routine bookkeeping / small verified steps remain delegated below, plus remark pointers in `P9.S4.R03.rem`.)

1. `GlobalTheory.TraitArc.exists_input_recovering` (`P9.S4.R03.rem`, `dom=35`, PROOF-READ) — remark pointer to the archive's un-reconstructed arc-datum encoding.
2. `GlobalTheory.T.exists_arcDatum_recovering_unitaryData_completeDVR` (`P9.S4.R03.rem`, `dom=36`, STATEMENT-READ) — remark pointer packaging the recovering arc datum.
3. `GlobalTheory.T.lineBundleSymmetryHypothesis_generic_unitary_uniformised` (`P9.S4.R03.rem`, `dom=2`, PROOF-READ via `hypS_generic`) — remark pointer transferring the moduli bundle's `t.prim` symmetry to the generic fibre.
4. `GlobalTheory.T.exists_odd_prime_isUnit_of_completeNormalCharZeroBase` (`P9.S4.R04`(a), `dom=2`, STATEMENT-READ) — trivial unit check among $\{3,5\}$ in a characteristic-$0$ local ring.
5. `GlobalTheory.PrimeUnif.exists_cdvr` (`P9.S4.R04`(a) and `(b)`, `dom=1`, STATEMENT-READ) — standard dominating complete DVR from blowing up $\mathfrak{m}_R$ and completing.
6. `GlobalTheory.T.exists_uniformisedTrait_descent_finite_ext` (`P9.S4.R04`(a), `dom=11`, PROOF-READ) — spreading descending $A_0$ and trait isomorphism down to a finite integral extension $R_1$.
7. `GlobalTheory.T.exists_torsionLabels_uniformisedDominatingTrait` (`P9.S4.R04`(a), `dom=4`, PROOF-READ) — reading `OneTrait` torsion labels from an existing dominating DVR uniformisation.
8. `GlobalTheory.T.torsionLabels_galois_all_levels_of_squares` (`P9.S4.R04`(a), `dom=6`, STATEMENT-READ) — tower compatibility from square levels $(\mathsf{p}^{\mathsf{i}})^2$ to all $\mathsf{p}^{\mathsf{j}}$.
9. `GlobalTheory.zhSt_holds` (`P9.S4.R04`(a), `dom=5`, PROOF-READ) — direct instantiation of Zarhin's projective model theorem (`\cref{res:A.9.7}`).
10. `GlobalTheory.Mum.hasFin_of_finExt` (`P9.S4.R04`(b) and `P9.S4.R06`, `dom=1`, PROOF-READ) — transitivity of finite injective local extensions.
11. `GlobalTheory.T.exists_galois_closure_local_domain_extension` (`P9.S4.R04`(c), `dom=5`, PROOF-READ via `exists_galois_finExt_isLocalHom`) — integral closure in a Galois closure of fraction fields.
12. `GlobalTheory.T.hasSemiAbelianUniformisation_pullback_injective_local` (`P9.S4.R04`(c), `dom=2`, STATEMENT-READ) — functorial base change of a Mumford uniformisation along a finite local injection.
13. `GlobalTheory.Mum.exists_host` (`P9.S4.R06.L1`, `dom=11`, PROOF-READ) — explicit cyclotomic verification for $E=\Q(\zeta_{21})$, $d=7$.
14. `GlobalTheory.Mum.unimodLattice` (`P9.S4.R06.L1`, `dom=18`, PROOF-READ) — explicit matrix construction of $W$, $S=W+W^T$, and $\rho \colon \cO_E \to M_{\mathsf{N}}(\Z)$.
15. `GlobalTheory.T.exists_tensorDegenerationData_of_unimodular_posDef` (`P9.S4.R06.L1`, `dom=36`, PROOF-READ via `TensExist.exists_tens`) — tensor degeneration data bookkeeping for $B^{\mathsf{N}}$ and $W$.
16. `GlobalTheory.Mum.TensO.idem_binv_alg` (`P9.S4.R06.L1`, `dom=1`, PROOF-READ) — direct matrix algebra check for $e_{\mathrm{id}}=E_{00}$, $f_{\mathrm{tr}}=S^{-1}$, $g_{\mathrm{inv}}=S$.
17. `GlobalTheory.T.exists_adjointEndomorphisms_action_uniformisedThickenings` (`P9.S4.R06.L2`, `dom=1`, STATEMENT-READ) — functorial thickening endomorphisms $h_{\mathsf{e}}$ induced from $(\eta_O(s), s^*)$.
18. `GlobalTheory.T.semiAbelian_genericFibre_hom_extends_normal_noetherian` (`P9.S4.R06.L2`, `dom=2`, PROOF-READ via `semiAbelian_end_generic_extends`) — instantiation of `SemiAbelianHomExtension` (`\cref{res:A.9.7}`).
19. `GlobalTheory.Mum.GenericEnd.exists_generic_of_formal` (`P9.S4.R06.L2`, `dom=2`, PROOF-READ) — conjugating $g_\eta$ by $\mathrm{gen}$ to obtain $\eta_A(s)$.
20. `GlobalTheory.T.uniformisedGroup_endomorphism_unique_of_thickening_action` (`P9.S4.R06.L2`, `dom=2`, STATEMENT-READ) — uniqueness of endomorphisms of $G$ from thickening reductions, yielding ring axioms.
21. `GlobalTheory.T.rosatiAdjoint_genericFibre_of_acts_star` (`P9.S4.R06.L2`, `dom=1`, STATEMENT-READ) — transferring thickening `TauBal`/Rosati compatibility to $\Lambda(\mathcal{L}_A)$.
22. `GlobalTheory.SS.smConn_idempotent_splits` (`P9.S4.R06.L3`(i), `dom=9`, STATEMENT-READ) — equaliser retract splitting of an idempotent group endomorphism.
23. `GlobalTheory.SS.isSemiAbelian_of_retract` (`P9.S4.R06.L3`(i), `dom=1`, PROOF-READ) — fibrewise torus-by-abelian-variety check for a retract.
24. `GlobalTheory.Mum.factorPairing_diag_relAmple` (`P9.S4.R06.L3`(ii), `dom=4`, STATEMENT-READ) — pullback relative ampleness check from $e_{\mathrm{id}}^*e_{\mathrm{id}} = \mathsf{b}(e_{\mathrm{id}}^*f_{\mathrm{tr}}e_{\mathrm{id}})$.
25. `GlobalTheory.Mum.pairing_kernel_trivial` (`P9.S4.R06.L3`(ii), `dom=7`, PROOF-READ) — algebraic cancellation of kernel points via $g_{\mathrm{inv}}(e_{\mathrm{id}}^*f_{\mathrm{tr}}e_{\mathrm{id}}) = e_{\mathrm{id}}$.
26. `GlobalTheory.T.exists_finite_extension_mumford_bundle_polarisation` (`P9.S4.R06.L3`(ii), `dom=18`, STATEMENT-READ) — standard Mumford descent of a principally polarised biextension to a generic line bundle over a finite local extension.
27. `GlobalTheory.T.exists_evenCubicalStructure_of_genericPolarisation_extension` (`P9.S4.R06.L3`(ii), `dom=8`, PROOF-READ via `exists_even_package_of_ext`) — extracting an even cubical structure $P_9$ once generic symmetry/extension holds.
28. `GlobalTheory.Mum.FactorIdent.samePol_pull` (`P9.S4.R06.L3`(ii), `dom=24`, PROOF-READ) — routine comparison of biextensions along `Factor.tau` and base change.
29. `GlobalTheory.Mum.FinExtComp.finExt_comp_isPullDeg` (`P9.S4.R06.L3`(ii), `dom=1`, STATEMENT-READ) — composition of finite extensions and degeneration data pullbacks.
30. `GlobalTheory.Mum.has_of_subsingleton` (`P9.S4.R06`, `dom=4`, PROOF-READ) — verifying $X=\{0\}$ uniformisation modulo $\mathfrak{m}_R^{\mathsf{e}+1}$ via denominator clearing and Krull intersection.
