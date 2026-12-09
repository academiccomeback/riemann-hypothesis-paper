# P9_S6_c referee report 4 (9 Dec 2026), referee 2 of 2

File: `paper/tex/sections/P9_S6_c.tex`. Twenty results checked (list of referee 2: res:P9.S6.R09.L16 to L26, Rem, L1, D3, L27 to L32). Build `P9_S6_c_ref4`: 99 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes; every `\cref` target is in the file or in `reviews/label_index.tsv`; the file is ASCII with CRLF line ends, 1482 lines (unchanged). Evidence: section "REFEREE 4 (run 2)" of `paper/tex/sections/P9_S6_c.evidence.md`; raw Lean output and blind notes in `paper/tex/build/scratch_referee4_2_P9_S6_c/`.

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| res:P9.S6.R09.L16 | GlobalTheory.T.exists_quotient_model_by_tame_finite_group | EXACT | - | - |
| res:P9.S6.R09.L17 | GlobalTheory.T.exists_base_model_semiAbelian | DEVIATION | hypothesis `ToroidalLevelCompatibility (H := H) (D := D)` (the level maps (LC)) left out; the proof (Step 2) uses it | "and the level maps (LC)" added |
| res:P9.S6.R09.L18 | GlobalTheory.LocalModelExists.exists_model_raises | EXACT | (b): (TOP) assumed for the given family only; `exists_system_ampFrames` uses `TopAmpExists` only there (correct stronger form) | - |
| res:P9.S6.R09.L19 | GlobalTheory.T.localModel_oneModel_and_splitFibres | EXACT | - | - |
| res:P9.S6.R09.L20 | GlobalTheory.T.localModelSystem_transition_siegel_clauses | EXACT | - | - |
| res:P9.S6.R09.L21 | GlobalTheory.T.exists_global_model_of_local_models | EXACT | - | - |
| res:P9.S6.R09.L22 | GlobalTheory.T.raised_model_finite_cover_ample_frames | EXACT | stronger form "with m_f = n^k", which `amp_of_raises` produces (`⟨n ^ k, Y'.X, a.π, ...⟩`) | - |
| res:P9.S6.R09.L23 | GlobalTheory.T.exists_localModelSystems_ampleFrames | EXACT | assumes (LC) instead of `N1` (the proof uses only `(hN E H D hpq).1`) and (TOP) for one family: correct stronger form | - |
| res:P9.S6.R09.L24 | GlobalTheory.T.model_uniformisation_of_abelianLocus_directImage | EXACT | Laws4, Laws5, Ega, USt, PelSt rendered as (CU) and the laws, as in the file | - |
| res:P9.S6.R09.L25 | GlobalTheory.T.arcFamily_fourthCondition_invertible_pushforward | EXACT | (ARC) for the model at hand instead of `ArcFamSt`; `arc_clause` uses `hF` only at `Y` | - |
| res:P9.S6.R09.L26 | GlobalTheory.T.modelSystems_jointProperties_of_laws | EXACT | N0 proved (res:A.9.29; `GlobalTheory.T.siegelFamilies_exist : N0` holds from the laws) instead of assumed; `ModelsSt` replaced by (TOP) via res:P9.S6.R09.L23 | - |
| res:P9.S6.R09.Rem | (remark; item (i) = GlobalTheory.CompanionTheory.Ar.Sl.KeyBadSt) | EXACT (item (i)) | the narrative claims are treated under LEDGER REMARKS | see below |
| res:P9.S6.R09.L1 | GlobalTheory.CompanionTheory.Ar.Sl.keyDeg_of_keyBad | EXACT | `KeyDegSt` with C = 1; `PPData`, `HasTheta`, `IsThetaMeanSquareNorm` unfolded | - |
| res:P9.S6.R09.D3 | GlobalTheory.Ex.Full (and 13 definitions, field by field) | EXACT | (e) folds into "Mumford model" the compatibility `M.P.U.LG = M.t.PP`, which `exists_mdl` gives in its conclusion; coherent with "carrying L_F to P_M" | - |
| res:P9.S6.R09.L27 | GlobalTheory.Ex.Mono.mono | DEVIATION | the conjunct on the realisation property `RealAt` is not stated (not defined on the page, not used); frame part stronger (names the pull-backs `isFrame_pull` constructs) | none (true; the omitted conjunct concerns an object not on the page) |
| res:P9.S6.R09.L28 | GlobalTheory.Ex.UnifModel.exists_mdl | EXACT | - | - |
| res:P9.S6.R09.L29 | GlobalTheory.T.isProper_of_theta_unit_in_every_coset | DEVIATION | special case: for Mumford models in the sense of D3(e); the Lean `Mdl` does not require `U.LG = t.PP` | none (all uses supply it; the general case would need (Θ1), (Θ2) for uniformisations of another polarisation, not quoted) |
| res:P9.S6.R09.L30 | GlobalTheory.Ex.GoodTrait.range_subset_abLocus | EXACT | - | - |
| res:P9.S6.R09.L31 | GlobalTheory.T.exists_single_polarisation_generator_all_traits | EXACT | - | - |
| res:P9.S6.R09.L32 | GlobalTheory.Ex.arcFam | DEVIATION | by design: `arcFam` with the conclusions of the open sub-engines `exists_point`, `hasArcData_at_trait`, `exists_isFrame_pow_sq` carried as hypotheses (i) to (iv); a true reduction | none (tracked by the Ledger) |

Totals before repair: 20 audited, 16 EXACT, 4 DEVIATION, 0 WRONG, 0 NOT CHECKED.

## PROOF REVIEW

| id | verdict | severity | the issue with the Lean evidence | the fix |
|---|---|---|---|---|
| res:P9.S6.R09.L1 | REPAIRED | major | The essential step (kappa integral at every finite prime) was argued by a one-sentence outline of the formalization's reduction `PositivityTheory.HtPt.Kftwo.key_isUnit` (49 declarations: `exists_pairHost`, `exists_square`, `exists_type`, `exists_datum_tate`, `exists_point`, `exists_cdvr`, `key_unit`), which omits the pair host and the PEL datum, instead of the hypothesis (i) that the statement assumes and the Lean uses: `have hint : IsIntegral ℤ ((κ L' x : L'ˣ) : L') :=` / `GlobalTheory.T.key_over_lie_basis_degree hb κ hHom h2 h3 h4 hArch E H L' D'.t th x v hKO hLB hNV'`. | Step rewritten: (i) applied at the localisations of O_L' (finite residue field, theta primitive since non-zero on each fibre, e a Lie basis), pointer `GlobalTheory.T.key_over_lie_basis_degree`; the outline kept and labelled as a sketch, its unwritten steps sent to the Ledger (item (c)). |
| res:P9.S6.R09.L16 | SOUND | minor | Step 3: "u_g is the identity at fixed points since tau(g) is the identity on the fibre" skips the argument of `GlobalTheory.RigidLinearisation.exists_linearisation` (on a fibre with a torus part a normalised unit can be a character). | Added: on G_x the cocycle identity for the powers of g and u_1 = id give c^r = 1; G_x connected and reduced, so c = 1. Tame-descent ring lemma (`invariant_tower_isPushout`, `flat_of_tame_descent`) is stated with its hypotheses and pointers (dom 6, 3): acceptable. |
| res:P9.S6.R09.L17 | SOUND | minor | Step 4(c), "orthogonal to Π implies in Π", is Grothendieck's orthogonality of toric and finite parts of the torsion, given by pointer only (`extends_of_orthogonal_to_extended`, 15). Computation h = g - 1, h^2 ≡ 0, (1+h)^N ≡ 1 mod N rechecked; Lean body `exists_baseModel` matches Steps 1 to 5. | none |
| res:P9.S6.R09.L18 | SOUND | - | Dirichlet and reciprocity step checked (`exists_prime_gt_neg_not_isSquare` has `hd : d.Prime`, `hd4 : d % 4 = 3`); n ∤ M from `Level.prod`, `Level.coprime`, `Level.fromK`. | - |
| res:P9.S6.R09.L19 | SOUND | minor | (i) terse (pointers of size at most 19). (iv), (v), (vi) checked. | none |
| res:P9.S6.R09.L20 | SOUND | minor | (iii) cites res:P9.S6.R09.L14(b) for extending u_0 into the finite étale H: the unique-lifting principle from its proof, not its statement. | none |
| res:P9.S6.R09.L21 | SOUND | - | cover by the a_i, join, glue, domination checked against `GlobalModel.exists_global_model` pointers | - |
| res:P9.S6.R09.L22 | SOUND | - | follows `amp_of_raises` | - |
| res:P9.S6.R09.L23 | SOUND | - | follows `exists_localSystems_ample` | - |
| res:P9.S6.R09.L24 | SOUND | - | follows `model_uniformisation_of_clauses` step by step | - |
| res:P9.S6.R09.L25 | SOUND | - | Steps 1 to 6 follow `arc_clause` and its children (largest `hasArcData_of_traitData`, 75, written as Step 5); descent of the generic point (fixed field of Aut(Omega/K) in characteristic 0) and gluing in Step 3 checked | - |
| res:P9.S6.R09.L26 | SOUND | - | follows `partI_of_inputs`; N0 from res:A.9.29 (doubling the second half of the basis, N odd) | - |
| res:P9.S6.R09.L27 | SOUND | - | unfolding, as `Mono.mono`, `isFrame_pull` | - |
| res:P9.S6.R09.L28 | SOUND | - | follows `exists_mdl_torsionIso` pointers; res:A.9.31 covers the PEL uniformisation | - |
| res:P9.S6.R09.L29 | SOUND | - | follows `subsingleton_lattice`, `subsingleton_of_labels`; ultrametric bound and the coset argument rechecked. Its input "last clause of (Θ2)" is not classical: see LEDGER (d). | - |
| res:P9.S6.R09.L30 | SOUND | minor | a TAB character stood for `\to` ("Frac V o Spec Frac R_1" in print) | replaced by `\to` |
| res:P9.S6.R09.L31 | SOUND | - | follows `OneGen.main` and `basis_at_trait`; comparison of minima v(c) = 0 rechecked | - |
| res:P9.S6.R09.L32 | SOUND | - | assembly as in `Ex.arcFam` | - |

Before repair: 18 proofs reviewed (D3 and Rem have none), 17 sound, 0 blockers, 4 majors (L17 missing hypothesis; L1 outline at the essential step; Ledger: false "in the proof of L1"; Ledger: non-classical clause of (Θ2) quoted as classical), 1 outline (L1, the integrality step), 5 minor points.

## LEDGER REMARKS

- res:P9.S6.R09.Rem (titled Ledger) remains, now with four items:
  - (a) property (TOP): entry `GlobalTheory.T.exists_fullLevelAmpleModel_of_semistableReduction` (1,160; sub-steps 641, 213, 175). Unchanged; sizes rechecked.
  - (b) existence of arc points: entries `GlobalTheory.ArcPoint.exists_point` (473), `GlobalTheory.Ex.Trait.hasArcData_at_trait` (75), `GlobalTheory.OneBasis.exists_isFrame_pow_sq` (166). Unchanged except a pointer to (d); sizes rechecked.
  - (c) NEW: the reduction of (i) to the unit theorem. The remark claimed it "is in the proof of L1"; that proof only had a one-sentence outline. Entry `PositivityTheory.HtPt.Kftwo.key_isUnit` (49) with `exists_pairHost` (9), `exists_square` (19), `exists_type` (2), `exists_datum_tate` (5), `exists_point` (3), `exists_cdvr` (3), `key_unit` (3).
  - (d) NEW: the last clause of (Θ2) (a class of label 0 with unit theta-null series). The fourth-pass editor asked for this judgment. It is `GlobalTheory.CosetCrit.exists_norm_tx_ge` (8), proved by a torsion twist and averaging over characters of order n (`GlobalTheory.exists_torsion_twist_tsum_norm_ge`), in the formalization's normalisation of the series. It is not a theorem of the literature in that form, and it is essential in res:P9.S6.R09.L29 (|c| <= 1). (Θ3) (`theta_constants_at_uniformised_trait`) is accepted as classical: integrality and primitivity of the theta-null point of a semistable degeneration.
- Item (i) of the remark (integrality of the key-formula invariant) is still the hypothesis of res:P9.S6.R09.L1, L5 and res:P9.S6.R09. It is now reduced on the page to (a), (b), (c) and (d).
- No Ledger remark restored or removed; two items added. Inherited items: none (the remark cites no other file's Ledger).

## CHANGED BY THE REFEREE

res:P9.S6.R09.L17
res:P9.S6.R09.Rem

(Statement of res:P9.S6.R09.L17 changed. Ledger remark res:P9.S6.R09.Rem rewritten in part: two items added and three sentences adjusted; item (i) unchanged. Proofs changed: res:P9.S6.R09.L1, res:P9.S6.R09.L16, res:P9.S6.R09.L30 (typo). Also one sentence added to the paragraph "Classical inputs on theta constants of Mumford quotients". No label added.)

## REQUESTS TO OTHER FILES

- `P13_S4_c.tex`, `P16_S13_a.tex`, `P16_S15.tex` (they cite res:P9.S6.R09.Rem): where they list what remains open behind the remark, add item (c) and item (d). (c) is the reduction of the integrality to the unit theorem, entry `PositivityTheory.HtPt.Kftwo.key_isUnit`, 49 declarations. (d) is the last clause of (Θ2), entry `GlobalTheory.CosetCrit.exists_norm_tx_ge`, 8 declarations.
- `P15_S9.tex` (Appendix A): the fourth-pass request 1 (theta constants (Θ0) to (Θ3)) should not include the last clause of (Θ2) as a classical statement. If the appendix editor finds that clause in the literature in an equivalent normalisation, item (d) of the remark can be replaced by that citation.
- Label index: no change.
