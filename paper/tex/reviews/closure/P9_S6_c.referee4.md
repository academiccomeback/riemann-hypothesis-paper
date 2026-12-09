# P9_S6_c referee report 4 (9 Dec 2026), referee 1 of 2

File: `paper/tex/sections/P9_S6_c.tex`. Twenty results checked (list of referee 1). Build `P9_S6_c_ref4`: 98 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes; every `\cref` target is in the file or in `reviews/label_index.tsv`; all 858 Lean names in the file exist in the index. Evidence: section "REFEREE 4" of `paper/tex/sections/P9_S6_c.evidence.md`.

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| res:P9.S6.R09.L10 | GlobalTheory.KeyFamUnit.famUnit | EXACT | - | - |
| res:P9.S6.R09.L11 | GlobalTheory.T.isUnit_thetaKeyScalar_goodReduction_chart | EXACT | - | - |
| res:P9.S6.R09.L12 | GlobalTheory.T.exists_arcData_of_badReduction_finiteExtension | EXACT | - | cross-references to res:P9.S6.R09.D1(f) only |
| res:P9.S6.R09.L13 | GlobalTheory.ArcNormal.arc_normal_form | DEVIATION | Lean requires `χ ≫ Y.s = spMap (PowerSeries.C (R := ℂ)) ≫ spMap (c.F.val.toRingHom.comp V.subtype)`; page said "a formal arc over C" | "lying over W -> F -> C subset C[[X]]"; reference for push-invertibility |
| res:P9.S6.R11.L14 | GlobalTheory.CompanionTheory.Ar.Flat.exists_logPeriods_isRiem | EXACT | - | - |
| res:P9.S6.R11.L15 | GroundTheory.Heights₂.Heights.Regular.ImTauBounds.cond | EXACT | - | - |
| res:P9.S6.R11.L16 | GlobalTheory.T.period_matrix_local_trivialization | EXACT | - | - |
| res:P9.S6.R11.L17 | GlobalTheory.T.hodge_gram_bound_near_boundary | EXACT | - | - |
| res:P9.S6.R09.L7 | GlobalTheory.T.exists_unit_thetaKeyRule_open_model_chart | DEVIATION | (ii) is `GlobalTheory.GenExt.extend_of_integral_at_dvr`, whose source begins `theorem extend_of_integral_at_dvr : ∀ (X : Scheme.{0}) (G W₀ : X.Opens) (hle : W₀ ≤ G)`, for any scheme; printed only for Y (a true special case) | parenthetical: holds for an arbitrary scheme in place of Y |
| res:P9.S6.R09.L8 | GlobalTheory.KeyUnitModels.exists_chart_unit | EXACT | - | references to the precise axioms res:P9.S6.R09.D1(b)(iii),(f) |
| res:P9.S6.R09.L9 | GlobalTheory.T.thetaKeyScalar_isUnit_on_integralModels | DEVIATION | hypothesis `spMap (algebraMap V K) ≫ yt = y ≫ Y.j` printed as "whose generic fibre pulls back a K-point y" | "every K-point y and every y_t whose restriction to Spec K is j_Q o y"; reference to res:P9.S6.R09.D1(b),(f) |
| res:P9.S6.R11.L9 | GlobalTheory.familyUnif_of_laws | DEVIATION | fields `ex_weil`, `ex_eta`, `ex_etaA`, `fibre` of `FamilyUnif` rendered loosely (level matching "via t_i"; "level-preserving isometry") | explicit Weil formula; level-A sections on D.Lambda, level-M sections on mbar D.Lambda; gamma O_E-linear, E_i-preserving, = id mod A, and mod M on mbar Lambda_i |
| res:P9.S6.R11.L12 | GlobalTheory.T.eigen_frames_analytic | EXACT | f_0 printed as a unit: correct stronger form | - |
| res:P9.S6.R11.L13 | GlobalTheory.T.flat_zero_from_resolution_and_gaga | EXACT | - | - |
| res:P9.S6.R11.L5b | GlobalTheory.T.flat_unit_of_split_root_lines | EXACT | - | - |
| res:P9.S6.R11.Rem | (remark) | DEVIATION | "no Ledger items remain for R11", although R11, R11.L2, R11.L3 assume res:P9.S6.R09, which assumes res:P9.S6.R09.Rem(i) | one sentence citing res:P9.S6.R09.Rem(i) |
| res:P9.S6.R09.D1 | ReciprocityTheory.ChartRestriction.G.Geo.Tor.SiegelFamily (and 26 structures, field by field) | DEVIATION | `Model.HasArcData` also requires `(∀ y, (P.D.toPre.c (e y)).left ≫ φ = spMap f ≫ (a.D₀.c y).left)`; the map c was omitted | "character lattice and map c from the character lattice (res:P9.S4.R01)" |
| res:P9.S6.R09.D2 | GlobalTheory.Models.Cpt (and 20 structures, field by field) | EXACT | - | - |
| res:P9.S6.R09.L14 | GlobalTheory.Models.Cpt.exists_above | EXACT | the DVR homomorphism-extension law, a hypothesis of `exists_sabMap_extending`, is the classical res:A.9.7(e), cited | - |
| res:P9.S6.R09.L15 | GlobalTheory.PushInv.pushInvertible_of_model | EXACT | - | - |

Totals before repair: 20 audited, 14 EXACT, 6 DEVIATION, 0 WRONG, 0 NOT CHECKED.

## PROOF REVIEW

| id | verdict | severity | the issue with the Lean evidence | the fix |
|---|---|---|---|---|
| res:P9.S6.R09.L8 | REPAIRED | blocker | Case 2 (bad reduction), the essential step, was an outline and partly inaccurate: it said N4 "realises an associated analytic arc chi: Spec C[[T]] -> U_M". The Lean `GlobalTheory.ArcIntegralMixed.integral_of_arcs_of_good` gets the arc over T'[[X]]: `obtain ⟨χ₀, hχ, hsp⟩ := h4 T'.V (g.comp b) ϖ a (Or.inr ⟨inferInstance, hϖ, hcpl⟩)`, then embeds Frac T' into C: `obtain ⟨κ, hκ⟩ := @GlobalTheory.ComplexEmbedding.exists_embedding_of_mk_le_continuum c.F T'.Fr _ _ _`, base-changes the arc datum: `GlobalTheory.ArcQBC.baseChanges h1 h2 hL4.unifBaseChange hL5 E H Dw l Xo c _ _ Y T'.V ℂ`, clears denominators: `have hden := exists_denominator ϖ hϖ S (ev (spMap ι ≫ χ₀) W₀ hSW f₀) (by`, and concludes with `GlobalTheory.T.exists_powerSeries_of_no_pole_away_uniformizer_X T'.V ϖ hϖ κ₀ hκ₀ S ιC hιC _ hres hden`. None of these intermediate statements, nor the role of the countability of R (cardinality at most continuum), was on the page. | Case 2 rewritten as steps (a) completion and arc data (res:P9.S6.R09.L12), (b) the arc chi_0 over T'[[X]] from N4 and the ring S = T'[[X]][(varpi X)^{-1}], (c) v = s/t with varpi not dividing t from Case 1 at the localisation at (varpi) (res:A.9.18(c)), (d) complex embedding and base change to a complex arc, then the no-pole argument (made explicit: g = t_g/r_g^k on a basic open, quotient of convergent q-series, bounded by res:P9.S6.R09.L13), (e) divisibility argument giving v in T'[[X]], evaluation at X = varpi and the valuation argument for R -> T'. |
| res:P9.S6.R09.L12 | REPAIRED | major | Wrong intermediate statement: "the period pairing tau(y,y) of P has positive pi-adic valuation Q(y)". In the Lean Q is the valuation of the trivialisation: `theorem exists_QVal (χ : D.toPre.X) : ∃ n : ℤ, QVal D.toPre ϖ χ n :=` / `exists_genHasVal hϖ D.toPre.P.L D.toPre.P.isLB _ _ _ _ (D.toPre.psi χ) (D.toPre.psi_gen χ)`, and `have two : ∀ y, 2 * Q y = be y y := DVR.QForm.two_Q_eq hϖ P.D hQ`, so tau(y,y) has valuation 2Q(y). The packaging step ("twisting the trivialisations psi by w_0") hid the construction of `GlobalTheory.ArcOfPoint.exists_arcIn_of_unif`: `D₀ := twist P.D.toPre H.w0 tf` with `htf : ∀ y, tf y (H.w0 • y) = (u ^ Q y)⁻¹`. | Paragraph rewritten: Q = valuation of psi, its polarisation = valuation of tau; Q' = eQ after the ramified extension; b_e = polarisation of Q'; the form varsigma = varpi^{-b_e}, varsigma(y, w_0 y) = varpi^{-Q'(y)} since w_0 + w_0bar = 1; twisted datum with unit trivialisations varpi^{-b_e(y,y)/2} psi'(y); rescaled torsion classes; Lie multiplicities and Tate isomorphism from the point z; P' witnesses the arc data. |
| res:P9.S6.R09.L9 | SOUND | minor | wrong reason for beta(O) contained in W ("V is integrally closed"); the use of the base-ring hypothesis (`GlobalTheory.T.isPreimmersion_flat_valuationSubring_baseRing`) not stated | one sentence corrected |
| res:P9.S6.R11.L5b | SOUND | minor | the vertical height bound was asserted with a pointer to the root only; it is `obtain ⟨c', hc'⟩ := GlobalTheory.T.exists_vertical_bound R.K R.ι R.Ω R.y _ R.arith R.birational _ _ hu` | pointer and one-sentence content added |
| res:P9.S6.R09.L10 | SOUND | - | follows `famUnit` = `exists_unit_normal` + `isValue_of_generic` step by step | - |
| res:P9.S6.R09.L7 | SOUND | - | (i) via res:P9.S6.R09.L10 and `glue_units`; (ii) via res:A.9.18(a) | - |
| res:P9.S6.R09.L11 | SOUND | minor | Step 2 (quasi-finiteness of the map given by P_k^{2d}) is Mumford's standard argument, condensed; pointer `GlobalTheory.AmpleCrit.relAmple_of_effective` (22) | none |
| res:P9.S6.R09.L13 | SOUND | - | uses res:P9.S8.R06a.L2(c) (statement checked: holomorphic degeneration arc from FU and the witness) and res:P9.S6.R11.L9; constant C_0 = (K+K^{-1})C_3C_2^2 rechecked | - |
| res:P9.S6.R09.L14 | SOUND | - | (d) follows `exists_sabMap_id_of_common_generic` | - |
| res:P9.S6.R09.L15 | SOUND | - | faithful-flatness argument at the generic point of a fibre checked | - |
| res:P9.S6.R11.L9 | SOUND | minor | seven steps, each with its intermediate statement; pointers of size at most 28 | none |
| res:P9.S6.R11.L14 | SOUND | minor | Step 3 (comparison with FU) condensed; the coisotropy count (Step 4) rechecked | none |
| res:P9.S6.R11.L15 | SOUND | - | Steps 1-3 rechecked | - |
| res:P9.S6.R11.L16 | SOUND | minor | that T_i preserves E_Lambda (needed for the shape of T_i) is not said | none |
| res:P9.S6.R11.L17 | SOUND | - | determinant bounds and rescaling rechecked | - |
| res:P9.S6.R11.L12 | SOUND | minor | Step 4 (descent of the generator) condensed | none |
| res:P9.S6.R11.L13 | SOUND | - | - | - |

Before repair: 17 proofs reviewed, 15 sound, 1 blocker, 1 major, 1 outline (res:P9.S6.R09.L8 Case 2), 6 minor points.

## LEDGER REMARKS

- res:P9.S6.R09.Rem (titled Ledger) remains: (a) property (TOP), entry `GlobalTheory.T.exists_fullLevelAmpleModel_of_semistableReduction` (1,160); (b) existence of arc points, entries `GlobalTheory.ArcPoint.exists_point` (473), `GlobalTheory.Ex.Trait.hasArcData_at_trait` (75), `GlobalTheory.OneBasis.exists_isFrame_pow_sq` (166); item (i), integrality of the key-formula invariant, reduced to (a) and (b). Not changed here: the results it describes (res:P9.S6.R09.L16 to L32, D3) belong to the other referee's list. Its sentence that the unit theorem on integral models is proved in res:P9.S6.R09.L7 to L13 is true after the repair of res:P9.S6.R09.L8 and L12.
- res:P9.S6.R11.Rem (titled Note, formerly a Ledger): its two former items (`GlobalTheory.familyUnif_of_laws`, `GlobalTheory.T.hodge_gram_bound_near_boundary`) are on the page in res:P9.S6.R11.L9 and res:P9.S6.R11.L14 to L17 at the agreed level of detail; removal confirmed. Inherited item: res:P9.S6.R11 assumes res:P9.S6.R09, which assumes res:P9.S6.R09.Rem(i), still open; one sentence citing it was added.
- No Ledger remark restored. No inherited item of another file involved.

## CHANGED BY THE REFEREE

res:P9.S6.R09.L7
res:P9.S6.R09.L8
res:P9.S6.R09.L9
res:P9.S6.R09.L12
res:P9.S6.R09.L13
res:P9.S6.R11.L9
res:P9.S6.R11.Rem
res:P9.S6.R09.D1

(res:P9.S6.R09.L8 and L12: cross-references to res:P9.S6.R09.D1 only. Proofs changed: res:P9.S6.R09.L8, L9, L12, res:P9.S6.R11.L5b.)

## REQUESTS TO OTHER FILES

- None forced. For the label index: no label was added.
- `P9_S6_a.tex`, res:P9.S6.R01.D1(e): its loose descriptions of N3, N4 and the level-structure conditions are now made precise in res:P9.S6.R09.D1; a pointer there would help (as the fourth-pass editor already requested).
