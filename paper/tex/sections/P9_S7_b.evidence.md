# Evidence for P9_S7_b (units P9.S7.R07 and P9.S7.R08; section "The arithmetic volume theorem on towers")

Writer of chunk `P9_S7_b`. Lean declarations read directly from `E:/Riemann Hypothesis/lean-archive/lean/src` and queried via `rhq.py` / `rhx.py` / `decls.sqlite`. Census: `audit_C14.md` (`C14-R22`, `C14-R23`).
Build: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P9_S7_b.tex" --name P9_S7_b`: **OK, 8 pages**, 0 undefined control sequences, 0 multiply defined labels, 1 overfull box > 10pt (max 18pt), 22 undefined references (to earlier Part IX units `res:P9.S1.R21`, `R23`, `res:P9.S5.R01`, `R02`, `R03`, `R04`, `res:P9.S6.R01`, `R06`, `R12`, `res:P9.S7.R02`, `R06`).

---

## P9.S7.R07 Theorem: Arithmetic intersection numbers on the tower (Ready A; Origin F)

### Lean declarations read
- `RootFieldNumerics.antisymmetry_tower_theorem` (`Development/WeilBound/CoreStatements/FlagImmersions/AntisymmetryTowerTheorem.lean:135-224`) and helper `inWall_and_dominant_of_eq_neighbors` (`lines 31-131`): **PROOF-READ**.
- `GlobalTheory.CompanionTheory.Ar.Top.thmB_functional` (`Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/TowerTheoremB.lean:15-17`): **PROOF-READ** (alias for `@RootFieldNumerics.antisymmetry_tower_theorem`).
- `GlobalTheory.CompanionTheory.Ar.Top.RootTower.ThmB`, `ThmW` (`Development/AutomorphicSpectrum/Definitions/DivisibilityTowers/HeckeSectionsIsotropicCommutatorPairingPower.lean:48-56`): **PROOF-READ** (definitions).
- `GlobalTheory.CompanionTheory.Ar.Top.RootTower.I8`, `Proportional`, `I9` (`Development/AutomorphicSpectrum/Definitions/DivisibilityTowers/Proportional.lean:67-69, 108-112, 133-138`): **PROOF-READ** (definitions).
- `GroundTheory.Heights₂.Heights.AntisymPerturbation.Statement`, `antisymSpace`, `antisymInv`, `antisymDelta`, `diagHyperplane` (`GroundTheory/HeightsAndTheta/Heights/Antisymmetric/Statements.lean:14-98`): **PROOF-READ**.
- `GlobalTheory.T.polarization_polynomial_coeff_bound` (`Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/PolarizationPolynomialCoeffBoundStatement.lean:6-7`), `polarisation_functional` (`PolarizationPolynomialCoeffBound.lean:8-10`), `RootFieldNumerics.pa_neg_lin_pow`, `polarization_coefficients_bound` (`Development/WeilBound/CoreStatements/FlagImmersions/PolarizationCoefficientsBound.lean:7-69`): **PROOF-READ**.
- `GlobalTheory.T.antisymmetric_perturbation_bound` (`Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/AntisymmetricPerturbationBoundStatement.lean:11-12`), `GlobalTheory.CompanionTheory.Ar.Top.inv_linear_eval`, `flagDeg_eq_delta`, `cor_b_poly_functional` (`Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/AntisymmetricPerturbationBound.lean:18-127`): **PROOF-READ**.
- `GlobalTheory.CompanionTheory.Ar.Top.gap`, `Dominant`, `CompactGapsGE`, `Sh`, `Tot`, `dimFl`, `degFl`, `linRoot`, `swapWt` (`Development/AutomorphicSpectrum/Definitions/DivisibilityTowers/Birational.lean:9-65`): **PROOF-READ** (definitions).

### Sketch vs Lean comparison & extra dependencies
- The first Lean root `RootFieldNumerics.antisymmetry_tower_theorem` matches `P9.S7.R07` directly.
- Note on generality: `antisymmetry_tower_theorem` is stated for any $\R$-linear functional $hh \colon RP(\Psi, N) \to \R$ satisfying $I_9$ (of which only the first clause, vanishing on dominant wall weights $L(\lambda)^{d_{Fl}+1}$, is used in the proof), and `volT > 0` follows from `Proportional` ($\vol(c) > 0$) and non-emptiness of `T.Comp`.
- Extra dependencies beyond `deps` in `results_part9.jsonl` (`P9.S5.R03`, `P9.S5.R04`, `P9.S6.R12`, `P9.S7.R02`, `P9.S7.R06`): `P9.S5.R01` (root polynomials, $\mathrm{Sh}_{j,\tau}$, $\mathrm{Tot}_\tau$, $\mathrm{flagDeg}$), `P9.S5.R02` (identities for $\mathrm{Sh}_{j,\tau}(L(x)^{d_{Fl}+1})$ and $\mathrm{Tot}_\tau(L(x)^{d_{Fl}+1})$), and `P9.S6.R01` (root towers and $PP_{B,c}$).

### DELEGATED TO THE FORMALIZATION (P9.S7.R07)
None (every step of the proof, including the wall-patch bounds, polarisation expansion, and monomial deduction, is written out in full from the proof-read Lean sources).

---

## P9.S7.R08 Proposition: Galois averaging (Ready C; Origin F)

### Lean declarations read
- `GlobalTheory.CompanionTheory.Ar.Top.propA_of_goodOrigin` (`Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/GoodTowerGlobalExtra.lean:22-29`): **PROOF-READ**.
- `GlobalTheory.CompanionTheory.Ar.Top.RootTower.PropA` (`Development/AutomorphicSpectrum/Definitions/DivisibilityTowers/Proportional.lean:119-122`), `ThmBA`, `LabelInv` (`Development/AutomorphicSpectrum/Definitions/DivisibilityTowers/HeckeSectionsIsotropicCommutatorPairingPower.lean:17-18, 57-61`): **PROOF-READ**.
- `GlobalTheory.T.tower_origin_vector_bundle` (`Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/TowerOriginVectorBundleStatement.lean:12-13`) and `GlobalTheory.CompanionTheory.Ar.TowerPropA.propA_of_origin` (`TowerOriginVectorBundle.lean:21-77`): **PROOF-READ**.
- `GlobalTheory.T.hodge_tie_galois` (`Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/HodgeTieGaloisStatement.lean:11-12`) and `GlobalTheory.CompanionTheory.Ar.Cmp.HodgeA.propA_of_hodgeTower`, `relabGroup` (`HodgeTieGalois.lean:17-63`): **PROOF-READ**.
- `GlobalTheory.T.hodge_ties_distinct_generic` (`Development/AutomorphicSpectrum/Proofs/GeometryProofs/HodgeTiesDistinctGenericStatement.lean:11-12`) and `GlobalTheory.CompanionTheory.Ar.Cmp.PermCpt.exists_perm_isImageCpt` (`HodgeTiesDistinctGeneric.lean:18-261`): **PROOF-READ**.
- `GlobalTheory.T.tower_symmetry_limit_compat` (`Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/TowerSymmetryLimitCompatStatement.lean:9-10`) and `GlobalTheory.CompanionTheory.Ar.Top.PermInv.propA_of_limits`, `limUnder_arMono_perm`, `arMono_word` (`TowerSymmetryLimitCompat.lean:10-138`): **PROOF-READ**.
- `GlobalTheory.T.tower_theorem_B_averaged` (`Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/TowerTheoremBAveragedStatement.lean:11-12`) and `GlobalTheory.CompanionTheory.Ar.Top.thmBA_of_thmB_propA`, `mean_estimate`, `exists_group_mean` (`TowerTheoremBAveraged.lean:14-93`): **PROOF-READ**.
- `GlobalTheory.T.flag_height_label_invariant` (`Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/FlagHeightLabelInvariantStatement.lean:7-8`) and `GlobalTheory.CompanionTheory.Ar.Top.hhFl_labelInv` (`FlagHeightLabelInvariant.lean:16-157`): **PROOF-READ**.
- `GlobalTheory.T.cmpPair_of_inputs` (`Development/AutomorphicSpectrum/Proofs/GeometryProofs/CmpPairOfInputsStatement.lean:14-15`), `GlobalTheory.CompanionTheory.Ar.Cmp.CmpPair` (`CmpPair.lean:12-23`), `GlobalTheory.CompanionTheory.Ar.Cmp.PairTop.cmpPair` (`CmpPairOfInputs.lean:23-143`): **PROOF-READ**.
- `GlobalTheory.T.root_model_comparison_limit` (`Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/RootModelComparisonLimitStatement.lean:9-10`) and `GlobalTheory.CompanionTheory.Ar.Cmp.Root.cmp_root`, `word_expand` (`RootModelComparisonLimit.lean:15-63`): **PROOF-READ**.
- `GlobalTheory.T.TwistAut_holds` (`Development/AutomorphicSpectrum/Proofs/GeometryProofs/TwistAutHoldsStatement.lean:5-6`), `GlobalTheory.CompanionTheory.Ar.TwistAut` (`PadicIntegersHenselianFiniteResidue.lean:11-15`), `GlobalTheory.CompanionTheory.Ar.TwistAutProof.twistAut` (`TwistAutHolds.lean:17-49`): **PROOF-READ**.
- `GlobalTheory.T.existsUnique_host_aut_embedding` (`Development/AutomorphicSpectrum/Proofs/GeometryProofs/ExistsUniqueHostAutEmbeddingStatement.lean:8-9`) and `GlobalTheory.CompanionTheory.Ar.HostAutTrans.existsUnique_hostAut_comp` (`ExistsUniqueHostAutEmbedding.lean:9-21`): **PROOF-READ**.
- `GlobalTheory.T.prime_divisors_of_omega_bundle` (`Development/AutomorphicSpectrum/Proofs/GeometryProofs/PrimeDivisorsOfOmegaBundleStatement.lean:12-13`) and `GlobalTheory.CompanionTheory.Ar.hodgeTie_of_rootOrigin` (`PrimeDivisorsOfOmegaBundle.lean:14-68`): **PROOF-READ**.
- `GlobalTheory.T.root_model_origin_compatibility` (`Development/AutomorphicSpectrum/Proofs/MetricProofs/RootModelOriginCompatibilityStatement.lean:12-13`), `GlobalTheory.CompanionTheory.Ar.RootAlg.algOver_of_immersion` (`RootModelOriginCompatibility.lean:14-15`), `PositivityTheory.UnitarySelfGeneration.o_algover` (`Development/WeilBound/CoreStatements/HomogeneousNonvanishing/OAlgover.lean:15-123`): **PROOF-READ**.
- `GlobalTheory.T.twisted_hodge_tie_compare` (`Development/AutomorphicSpectrum/Proofs/GeometryProofs/TwistedHodgeTieCompareStatement.lean:14-15`), `GlobalTheory.CompanionTheory.Ar.PairIsoK.pair_iso` (`Development/WeilBound/CoreStatements/HomogeneousNonvanishing/PairIso.lean:232-400`): **PROOF-READ** (lines 232-400 of `PairIso.lean`).
- `GlobalTheory.CompanionTheory.Ar.Top.IsGlobal`, `GoodOrigin`, `Given` (`GoodOrigin.lean:27-72`), `GoodOrigin.Extra` (`GoodTowerExistsX.lean:11-20`), `TowerOrigin`, `RootOrigin`, `FixedData` (`TowerOrigin.lean:18-119`), `HodgeCpt`, `HodgeCpt.Flag`, `HodgeCpt.OmVB` (`IsHodgeLine.lean:33-140`, `SplitComps.lean:14-18`), `HodgeTie`, `IsImageCpt`, `rootOnFund`, `fundOnRoot` (`RootOnFund.lean:13-60`), `HostAut`, `twistSAB`, `TwOK`, `twistObj` (`AdelicGroupAlgebraActionInjective.lean:14-114`), `PB.AgreementPos` (`AgreementPos.lean:11-17`), `CmpSt` (`CmpSt.lean:11-28`), `HodgeComparisonCompatibility` (`HodgeComparisonCompatibility.lean:12-28`): **PROOF-READ** (definitions).
- Helper statements read at `sig` level (**STATEMENT-READ**): `GlobalTheory.T.root_fundamental_weight_duality`, `GlobalTheory.T.monomial_lines_permutation`, `GlobalTheory.T.arith_intersection_multilinear_all`, `GlobalTheory.T.hermitian_combination_smooth_conj`, `GlobalTheory.T.twist_iso_nonempty`, `GlobalTheory.T.twist_inverse_iso`, `GlobalTheory.T.twist_ok_all`, `GlobalTheory.T.moduli_twist_automorphism`, `GlobalTheory.T.twist_obj_map_functorial`, `GlobalTheory.T.obj_map_comp`, `GlobalTheory.T.isReduced_moduli'`, `GlobalTheory.T.cm_type_host_aut_permutation`, `GlobalTheory.T.flag_degree_symmetries`, `GlobalTheory.T.twisted_hodge_cpt_compare`, `GlobalTheory.T.twisted_hodge_cpt_flag`, `GlobalTheory.T.hodge_compactification_interior_point`, `GlobalTheory.T.hodge_cpt_multihomog_form`, `GlobalTheory.T.hodge_cpt_iso_compare`, `GlobalTheory.T.CmpHodgeTied_holds`, `GlobalTheory.T.comparison_of_inputs_avoidance`, `GlobalTheory.T.real_tower_conv_I2`, `GlobalTheory.CompanionTheory.Ar.Top.goodTower_volume_of_reduced`.

### Sketch vs Lean comparison & extra dependencies
- The Lean unit combines `propA_of_goodOrigin` (proving `T.PropA II`, part (a)) with `tower_theorem_B_averaged` and `flag_height_label_invariant` (proving `T.ThmBA II hhFl`, part (b)).
- Note on `IsGlobal`, `1 ≤ D.p`, `1 ≤ D.q`: in `propA_of_goodOrigin`, `IsGlobal Xo l c Y`, `1 ≤ D.p`, and `1 ≤ D.q` appear in the theorem signature, though the proof body ignores them (`intro ... _ hX hII _ _`) and relies directly on `o.omVB`, `o.Extra`, `o.toTowerOrigin`, `[IsAbelianGalois ℚ E]`, `AgreementPos`, `Given`, `TwistAut`, and `CmpPair`. For part (b), `flag_height_label_invariant` uses `Nonempty (CMType H)` (automatic since $E$ is a CM field) and $2 \le D.p + D.q$ (which uses $1 \le D.p$ and $1 \le D.q$).
- Extra dependencies beyond `deps` in `results_part9.jsonl` (`P9.S5.R04`, `P9.S6.R06`, `P9.S7.R07`): `P9.S1.R21` (`IsFullIntersectionSystem`), `P9.S1.R23` (`hhFl_labelInv`), `P9.S5.R01` (`flag_degree_symmetries`), `P9.S6.R01` (`Host`, `Datum`, `Level`, `Coeff`, `Moduli`, `Model`, `RootTower`, `GoodOrigin`, `GoodOrigin.Extra`, `IsGlobal`).

### STATEMENT PASS (P9.S7.R08)
| Lean identifier | Meaning in printed statement (`res:P9.S7.R08`) |
|---|---|
| `IsAbelianGalois ℚ E`, `IsCMField E`, `Host E`, `CMType H` | $E$ is an abelian CM number field, $H$ a host datum with $\sqrt{-d} \in E$ and $\iota_0(\sqrt{-d}) \in \C$, and $\Psi = \{\tau \colon E \hookrightarrow \C : \tau(\sqrt{-d}) = \iota_0(\sqrt{-d})\}$. |
| `Datum H`, `Level H`, `Moduli D l`, `Coeff l`, `Model` | Unitary PEL datum $D$ of signature $(p,q)$ ($p,q \ge 1$, $N = p+q$), level $l$, moduli scheme $X_o$, coefficient data $c$ with field $F_c$, and model $Y$ over $\cO_{F_c}$ (\cref{res:P9.S6.R01}). |
| `IsGlobal Xo l c Y` | $Y$ is a global model of $X_o$ over $\cO_{F_c}$ (\cref{res:P9.S6.R01}; note its local systems are not invoked inside the proof of `propA_of_goodOrigin`). |
| `GoodOrigin Y T` | $o$ is a good origin of the root tower $T$ on $Y$ (\cref{res:P9.S6.R01}). |
| `o.Extra` | Unfolded explicitly as clauses (i) (local holomorphic immersion of the fixed projective map $\mathrm{pt}_a$ on every component $X_a$) and (ii) ($R_{B,a}(r) = 4$ for all $B \ge 2$, all components $a$, and all $r \in S_B$). |
| `IsFullIntersectionSystem II` | $I$ is a full arithmetic intersection system (\cref{res:P9.S1.R21}). |
| `PB.AgreementPos`, `TwistAut`, `Cmp.CmpPair`, `Top.Given` | Referred to as the ambient convergence, moduli-twist, and Hodge-tie comparison packages of \cref{res:P9.S6.R06} and \cref{res:P9.S6.R01}. |
| `T.PropA II` | Part (a): existence of a transitive subgroup $\Gamma \le \mathrm{Sym}(\Psi)$ leaving $\sum_c PP_{B,c}$ invariant. |
| `T.ThmBA II hhFl` | Part (b): averaged version of \cref{res:P9.S7.R07} with $\alpha, \beta \in \R$ independent of $\tau \in \Psi$. |

### DELEGATED TO THE FORMALIZATION (P9.S7.R08)
- `GlobalTheory.T.root_fundamental_weight_duality` (`RootFundamentalWeightDualityStatement.lean:11-13`): **STATEMENT-READ** (`dom=1`); finite matrix inverse identity between root-to-fundamental and fundamental-to-root index sums.
- `GlobalTheory.T.prime_divisors_of_omega_bundle` (`PrimeDivisorsOfOmegaBundleStatement.lean:12-13`, `PrimeDivisorsOfOmegaBundle.lean:47-68`): **PROOF-READ**; packages `RootOrigin` fields into `HodgeTie` via `root_fundamental_weight_duality` and `log` linearity.
- `GlobalTheory.T.existsUnique_host_aut_embedding` (`ExistsUniqueHostAutEmbeddingStatement.lean:8-9`, `ExistsUniqueHostAutEmbedding.lean:9-21`): **PROOF-READ**; unique Galois automorphism relating two CM embeddings of a Galois CM field fixing $\sqrt{-d}$.
- `GlobalTheory.T.cm_type_host_aut_permutation` (`CmTypeHostAutPermutationStatement.lean:11-13`): **STATEMENT-READ** (`dom=3`); precomposition by a host automorphism permutes $\Psi$ compatibly with label embeddings.
- `GlobalTheory.T.isReduced_moduli'` (`ModuliIsReducedStatement.lean:8-10`), `GlobalTheory.T.twist_obj_map_functorial` (`TwistObjMapFunctorialStatement.lean:8-10`), `GlobalTheory.T.obj_map_comp` (`ObjMapCompStatement.lean:8-10`): **STATEMENT-READ** (`dom=1,2`); reducedness of moduli scheme and functoriality/composition of object maps for uniqueness in `twistAut`.
- `GlobalTheory.T.hermitian_combination_smooth_conj` (`HermitianCombinationSmoothConjStatement.lean:10-12`), `GlobalTheory.T.arith_intersection_multilinear_all` (`ArithIntersectionMultilinearAllStatement.lean:10-12`), `GlobalTheory.T.monomial_lines_permutation` (`MonomialLinesPermutationStatement.lean:10-12`): **STATEMENT-READ** (`dom=2`); routine smoothness/multilinearity/symmetry bookkeeping expanding $I$ on integer combinations of lines.
- `GlobalTheory.T.flag_height_label_invariant` (`FlagHeightLabelInvariantStatement.lean:7-8`, `FlagHeightLabelInvariant.lean:129-157`): **PROOF-READ**; routine invocation of the projection formula (\cref{res:P9.S1.R23}) for relabelling on the integral flag variety (already stated as \cref{res:P9.S5.R04}(iv)).
- `GlobalTheory.T.flag_degree_symmetries` (`FlagDegreeSymmetriesStatement.lean:6-8`): **STATEMENT-READ** (`dom=5`); direct monomial-coefficient invariance of $\mathrm{deg}_{Fl}$, $\mathrm{Sh}_{j,\tau}$, and $\mathrm{Tot}_\tau$ under permutations of $\Psi$.

### Ledger entries (P9.S7.R08)
Recorded in `\label{res:P9.S7.R08.ledger}` inside `P9_S7_b.tex`:
1. `GlobalTheory.T.hodge_cpt_multihomog_form` (used inside `PositivityTheory.UnitarySelfGeneration.o_algover`): construction of the non-vanishing multihomogeneous form on $Y$ witnessing algebraicity from local holomorphic immersions.
2. `GlobalTheory.T.twist_iso_nonempty`, `GlobalTheory.T.twist_inverse_iso`, `GlobalTheory.T.twist_ok_all`, `GlobalTheory.T.moduli_twist_automorphism` (used inside `GlobalTheory.CompanionTheory.Ar.TwistAutProof.twistAut`): construction of the $g$-twisted polarisation isomorphism and verification of level/determinant compatibility on the universal moduli object.
3. `GlobalTheory.T.twisted_hodge_cpt_compare`, `GlobalTheory.T.twisted_hodge_cpt_flag`, `GlobalTheory.T.hodge_compactification_interior_point`, `GlobalTheory.T.hodge_cpt_iso_compare`, `GlobalTheory.T.CmpHodgeTied_holds`, `GlobalTheory.T.comparison_of_inputs_avoidance`, `GlobalTheory.thetaUnifAV_all` (used inside `GlobalTheory.CompanionTheory.Ar.PairIsoK.pair_iso` and `GlobalTheory.CompanionTheory.Ar.Top.goodTower_volume_of_reduced`): transport of generic flags and comparison of singular Hodge root lines on a common normal birational cover via Hodge comparison compatibility and toroidal theta uniformisation.


---

## REVIEW RESPONSES

All referee findings documented in [P9_S7_b.review.md](file:///E:/Riemann%20Hypothesis/paper/tex/reviews/P9_S7_b.review.md) have been addressed in place in [P9_S7_b.tex](file:///E:/Riemann%20Hypothesis/paper/tex/sections/P9_S7_b.tex):

### `P9.S7.R07` fixes
1. **Statement deviations**: renamed `(i)` to *Positive component volumes* (from proportionality, `\cref{res:P9.S6.R12}`) so it does not mislabel a single clause as full proportionality; restricted `(ii)` to integers $B \ge B_1$ with $B \ge 2$ and strengthened the conclusion to an integer $B_1' \ge 2$ (matching `max B₁ 2` in `AntisymmetryTowerTheorem.lean:171`) to remove Lean's `Real.log 0 / 0 = 0` totality convention.
2. **Proof repairs**: removed the undefined Lean identifier `\mathrm{InWall}(...)` from prose (lines 51, 62), fixed the garbled inequality `$j-1 < j \le j$` (line 41) to `$0 \le j-1 < j$`, renamed linear functionals $\Phi \to \mathcal{L}, \mathcal{E}$, renamed wall weight variables $x_0, x \to w_0, \mu$, replaced `\epsilon` by `\eta`, and renamed $\tilde\alpha_\tau, \tilde\beta_\tau$ and $c_\Delta$ to eliminate all C.1/local letter clashes.

### `P9.S7.R08` fixes
1. **Statement repairs**: resolved the `$c$` letter clash by naming coefficient data $c_0$ with coefficient field $F := F_{c_0}$ and using $c$ uniformly for components of $T$; replaced the undefined `\iota_0(\sqrt{-d})` and incorrect "base ring of $l$" with the PEL host datum $H = (d, \mathrm{rt}, w_0, \bar{\cdot}, \mathrm{rt}_0)$ and moduli family $X_o(\cdot)$ ($X_o(l)$ over $\operatorname{Spec} K_A$); replaced the undefined bundled packages of `\cref{res:P9.S6.R06}` and `\cref{res:P9.S6.R01}` with the explicit foundational Part IX §§1–2, §6 and Appendix A.9 inputs; explicitly defined $\mathsf m_c$, $X_{\mathrm{Sys}_c}$, and $\mathrm{bad}_T$; aligned clause `(ii)` with `GoodOrigin.Extra`'s quantification over all $B \in \N$ with $\mathsf p \in S_B$; and stated $B_1 \ge 2$ in `(b)`.
2. **Proof Step 1 & Step 2**: added `\LeanRef{GlobalTheory.\allowbreak{}T.\allowbreak{}root\_\allowbreak{}model\_\allowbreak{}origin\_\allowbreak{}compatibility}` (**PROOF-READ**, `RootModelOriginCompatibilityStatement.lean:12-14`, `RootModelOriginCompatibility.lean:14-16`) in Step 1 and clarified that the distinct generic points covering maximal generisations of $Y$ are the generic points $\eta_{\xi_{0,B,c}}$ on $Y$ underlying $\mathfrak M_{B,c}$. Clarified the $g^{-1}$ twist direction in Step 2 (`HodgeTieGalois.lean:47-59`) and moved `GlobalTheory.T.moduli_twist_automorphism` (**PROOF-READ**, `ModuliTwistAutomorphismStatement.lean:8-10`, `ModuliTwistAutomorphism.lean:10-17`, `dom=2`) out of the Ledger remark into Step 2 as a routine `\LeanRef` consequence of representability on reduced schemes (`GlobalTheory.T.isReduced_moduli'`).
3. **Proof Step 3 & Step 4 (Major repairs)**:
   - Rewrote the scheme/embedding lifting paragraph faithfully to `HodgeTiesDistinctGeneric.lean:197-261` (`Y_F \to Y` topological embedding, $X_o(l)_F \hookrightarrow Y_F$ dense open immersion, composite embedding $j \colon X_o(l)_F \to Y$, pullback automorphism $\Phi_F \in \mathrm{Aut}_F(X_o(l)_F)$ instead of $r$).
   - Fixed the missing $s$-shift in the fundamental-line limit comparison (`\ell_{B,c,t}(s \cdot u)` against `\ell_{B,\pi_c c,t}(u)`) matching `PairIso.lean:400`, `CmpPairOfInputs.lean:96-141`, and `RootModelComparisonLimit.lean:27-64`, and defined $L_c, \delta_{B,c}, x_{B,c,t}, \ell_{B,c,t}$ explicitly.
   - Cited `\cref{res:P9.S5.R04.L1}\textup{(a)}` for $\dim X_{Fl}(\Psi, N) = d_{Fl}+1$ and noted $\Psi \neq \emptyset$ from $[E:\Q] = 2\abs{\Psi} > 0$, renamed $B_1, B_1' \to B_0, B_1$ and $g \in \Gamma \to \sigma \in \Gamma$, and wrapped the wide inequality in `multline*` to remove the `18pt` overfull hbox.
4. **Ledger update**: removed `GlobalTheory.T.moduli_twist_automorphism` from Ledger item (2) (now delegated via `\LeanRef` in Step 2), updated item (2) to reflect $g^{-1}$-twisting, and updated item (3)'s consumer pointers (`pair_iso`, `cmpPair_of_inputs`, `propA_of_goodOrigin`).

### Additional Lean declarations verified
- `GlobalTheory.T.moduli_twist_automorphism` (`ModuliTwistAutomorphismStatement.lean:8-10`, `ModuliTwistAutomorphism.lean:10-17`, `dom=2`): **PROOF-READ** (one-line application of `Xo.rep` using `moduli_isReduced`).
- `GlobalTheory.T.root_model_origin_compatibility` (`RootModelOriginCompatibilityStatement.lean:12-14`, `RootModelOriginCompatibility.lean:14-16`, `dom=21`): **PROOF-READ** (alias for `PositivityTheory.UnitarySelfGeneration.o_algover`).
- `GlobalTheory.CompanionTheory.Ar.CmpTied.cmpHodgeTied` (`CmpHodgeTiedHolds.lean:16-49`), `GlobalTheory.thetaUnifAV_all` (`ThetaUniformisationComplexAbelianVariety.lean:18-21`), and `sig`s of all 10 Ledger declarations (`hodge_cpt_multihomog_form`, `twist_iso_nonempty`, `twist_inverse_iso`, `twist_ok_all`, `twisted_hodge_cpt_compare`, `twisted_hodge_cpt_flag`, `hodge_compactification_interior_point`, `hodge_cpt_iso_compare`, `pair_iso`, `goodTower_volume_of_reduced`): **PROOF-READ** / **STATEMENT-READ**.

### Updated DELEGATED TO THE FORMALIZATION (P9.S7.R08)
- `GlobalTheory.T.moduli_twist_automorphism` (`ModuliTwistAutomorphismStatement.lean:8-10`, `ModuliTwistAutomorphism.lean:10-17`, `dom=2`): **PROOF-READ**; routine one-line invocation of representability of the moduli scheme `X_o(l)` on reduced schemes (`GlobalTheory.T.isReduced_moduli'`).

### Post-repair build
`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P9_S7_b.tex" --name P9_S7_b`:
`OK  P9_S7_b  pages=9  pdf=E:\Riemann Hypothesis\paper\tex\build\P9_S7_b\main.pdf`
`undefined references (expected for other sections): 43 | undefined control sequences: 0 | multiply defined labels: 0  | overfull boxes > 10pt: 0 (max 0pt)`


---

## CLOSURE (closing editor, job P9_S7_a+1, 2026-11-30)

Ledger remark `res:P9.S7.R08.ledger` had three items; all are resolved. The remark is kept under the same label as an ordinary remark ("Sources of the geometric inputs") that points to where each input is proved.

| Item | Kind | Action |
|---|---|---|
| (1) non-vanishing multihomogeneous form and algebraicity from local holomorphic immersions (`hodge_cpt_multihomog_form`, `o_algover`) | (1) written elsewhere now | Proved as `res:P9.S7.R06.L7` (with `res:P9.S7.R06.D1` (a)) in P9_S7_a, written in this pass. Step 1 of the proof of R08 now cites it; its hypothesis (a) is checked in the text (the generic point of the Hodge compactification maps to a generic point of the flat O_F-scheme Y, which lies in the dense open j_Q(X_o(l)_F)). |
| (2) g^{-1}-twisted polarisation isomorphism, level and determinant compatibility (`twist_iso_nonempty`, `twist_inverse_iso`, `twist_ok_all`) | (4) real argument | New lemma `res:P9.S7.R08.L1` (Galois twists of PEL moduli objects): (a) twisting isometry from local isometries (classical classification of unimodular hermitian lattices over unramified quadratic extensions, proved from scratch in the archive as `tw_g_padic`) and CRT gluing; (b) the twisted object satisfies the level condition (g fixes Z[w0], so g(m) = m; semilinear maps preserve mLambda), the determinant condition (eigenspaces reindexed by tau -> tau o g^{-1}, which fixes tau(rt)), and the Tate/Weil compatibility (J_n = I_n o a_n); (c) inverse twisting isometry. Step 2 of R08 cites it. |
| (3) transport of generic flags and comparison of singular Hodge root lines on a common cover (`twisted_hodge_cpt_compare`, `twisted_hodge_cpt_flag`, `hodge_compactification_interior_point`, `hodge_cpt_iso_compare`, `CmpHodgeTied_holds`, `comparison_of_inputs_avoidance`, `thetaUnifAV_all`) | (1) written elsewhere now | Proved as `res:P9.S7.R06.L8` in P9_S7_a (written in this pass; theta uniformisation cited there as A.9.7 (d)). Step 3 of R08 cites it with the automorphism g^{-1} of E, so that the permutation of Psi is tau -> tau o g^{-1} = s^{-1} tau, matching L_c(s tau, i) with L_{pi_c c}(tau, i); the degree relation e1 delta_{B,c} = e2 delta_{B,pi_c c} follows from L8 (ii) and delta = [F:Q] deg(Fl). Note: `comparison_of_inputs_avoidance` proves the input CmpSt (comparison of regularised limits on common covers), already cited in Step 3 as an assumption of the statement; it is not part of L8. The phrase "common normal birational arithmetic variety" in Step 3 was changed to "common arithmetic variety" (L8 does not assert normality of P). |

### Lean declarations read in this pass
- PROOF-READ: `GlobalTheory.CompanionTheory.Ar.TwistAutProof.twistAut` (TwistAutHolds.lean:23-50); `PositivityTheory.UnitarySelfGeneration.tw_iso` (Imports.lean:11-25); `PositivityTheory.UnitarySelfGeneration.tw_ok` (TwOk.lean:12-23); `PositivityTheory.UnitarySelfGeneration.tw_mb` (TwMb.lean:52-79); `PositivityTheory.UnitarySelfGeneration.tw_det` (TwDet.lean:9-24); definitions `TwistAut`, `TwIso`, `TwOK`, `twistObj`, `ProIso`, `ProIsoAt`, `HostAut`, `twistSAB`; `GlobalTheory.CompanionTheory.Ar.Top.propA_of_goodOrigin` (top level, again).
- STATEMENT-READ: `GlobalTheory.T.twist_iso_nonempty`, `GlobalTheory.T.twist_inverse_iso`, `GlobalTheory.T.twist_ok_all`, `GlobalTheory.CompanionTheory.Ar.twBack` (and the first lines of `tw_back`, which builds a' from `ProIso.exists_isInv`), `PositivityTheory.UnitarySelfGeneration.tw_g_padic`, `PositivityTheory.UnitarySelfGeneration.tw_tate`, `PositivityTheory.UnitarySelfGeneration.tw_sub`, `GlobalTheory.T.pro_isometry_of_local_isometries`, `GlobalTheory.T.padic_isometry_equivariance`, `GlobalTheory.CompanionTheory.Ar.ProIso.exists_isInv`, `GlobalTheory.T.moduli_twist_automorphism`, `GlobalTheory.T.comparison_of_inputs_avoidance`.

### Changed or added statements
- `res:P9.S7.R08.L1` added. No printed statement of an existing numbered result changed. Proof of `res:P9.S7.R08` changed in Steps 1, 2 and 3 (citations replacing the Ledger; "Hodge tie on M(B,c) over Y" made precise as a Hodge tie for (Y, S_B, [F:Q], M(B,c)) in the sense of res:P9.S7.R06.D1 (b)).

### DELEGATED TO THE FORMALIZATION (new pointers, this pass)
- `GlobalTheory.T.padic_isometry_equivariance`: STATEMENT-READ; reduction of an l-adic O_E-linear isometry modulo l^k to compatible maps on Lambda; approximation bookkeeping.
- `GlobalTheory.T.pro_isometry_of_local_isometries`: STATEMENT-READ; gluing the l-primary systems over finitely many primes by the Chinese remainder theorem.
- `PositivityTheory.UnitarySelfGeneration.tw_mb`: PROOF-READ; g(m) = m from the generation of m by m cap Z[w0] and g(w0) = w0.
- `PositivityTheory.UnitarySelfGeneration.tw_det`: PROOF-READ; reindexing the determinant condition by tau -> tau o g^{-1}.
- `PositivityTheory.UnitarySelfGeneration.tw_tate`: STATEMENT-READ; J_n(x) := I_n(a_n x) is a Tate isomorphism for the twisted action; verification of equivariance and Weil compatibility.
- `GlobalTheory.CompanionTheory.Ar.ProIso.exists_isInv`: STATEMENT-READ; compatible inverses modulo n of a pro-isometry.
- `PositivityTheory.UnitarySelfGeneration.tw_g_padic`: STATEMENT-READ; classical local classification proved from scratch in the archive (kind (2), cited as such, not as (c)).

### Review responses and editors' items
- No line of this evidence file is addressed to "the editors"; no audit file flags `P9.S7.R07` or `P9.S7.R08` for proof repair; the referee's findings are all marked repaired under REVIEW RESPONSES. Nothing further applied.

### Build
`build_section.py ... P9_S7_b.tex --name P9_S7_b_close`: OK, 11 pages (was 9), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt. Undefined references: 52, all to labels in the label index except res:P9.S7.R06.D1, res:P9.S7.R06.L7, res:P9.S7.R06.L8, which are defined in P9_S7_a.tex (added in this pass).

## EDITORIAL, 2 DEC 2026

Editorial pass ED9_a.

- `res:A.4.40`(e) (alternating trace forms: unimodular $\cO_E$-adjoint alternating lattices of equal rank are isometric over $\cO_E\otimes\Z_\ell$, $E/E^+$ unramified at all finite places) cited in the proof of `res:P9.S7.R08.L1`(a) (Jacobowitz reference shortened to the name) and in `res:P9.S7.R08.ledger`.
- Request from P9_S7_a (pass 1) to add `res:P9.S7.R06.L6`, `D1`, `L7`, `L8` and two equation labels to reviews/label_index.tsv: not for this file (the labels exist in P9_S7_a.tex; this file's references to D1, L7, L8 resolve).
- No printed statement changed; no Lean declaration read (citation-only edits).
- Build: `P9_S7_b_ed2`, 0 undefined control sequences, 0 multiply defined labels.
