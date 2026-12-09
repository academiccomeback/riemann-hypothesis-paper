# Closure report, second closing pass (2 Dec 2026): P6_S6_e (unit P6.S6.R42, the family laws hold for the true geometry)

Ledger remarks before this pass: 7. After: 7 (`res:P6.S6.R42.L8led`, `L9led`, `L12led`, `L13led`, `L14led`, `L15led`,
`res:P6.S6.R42.Ledger`); each still carries at least one real argument that is not on the page and was rewritten to
list only what remains. Build: `build_section.py ... --name P6_S6_e_close`: OK, 47 pages (was 37), 0 undefined control
sequences, 0 multiply defined labels; every \cref resolves in the file or in the label index. This report lists only
what this pass did (the first-pass report is in `reviews/closure_pass1/`).

Reason the count did not drop: every remaining item rests on Lean structures which the paper records by role (type
datum, shape condition, local group data with about 50 fields, G-pins, local group reading, twist-place families,
quadratic-extension reads, class data of the columns). This pass unfolded the one needed for the proofs it wrote (the
commuting vector tie) and closed the items provable with the objects the paper defines.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P6.S6.R42.L8led | (N) normaliser of the row level (`LevNorm.setting_normaliser`, about 195 decl.) | 4 | new Lemma L20 with a six-step proof (frame reading, local scalar-times-integral shape, local to global, pattern at the type places, norm-one scalars, the element w); (C) in L8 cites it |
| res:P6.S6.R42.L8led | hyperspecial normaliser at self-conjugate places, used in L20 | 2 | named as the standard fact; the formalization proves it from scratch (`LevNorm.loc_inert`) |
| res:P6.S6.R42.L8led | (D) compatibility of placed Bessel data: group-theoretic reduction (`MiTop.matching_coset_alt`) | 4 | written in L8: (D) reduced to (D1) (finite part of the central ratio in K_beta) and (D2) (trivial reductions at the level places) |
| res:P6.S6.R42.L8led | base level membership of a central element with trivial reductions (`mem_rJ_of_red_alt`) | 3 | pointer in the reduction of (D) |
| res:P6.S6.R42.L8led | (D1), (D2) (`placed_bessel_pair_relation_alt` 206, `placed_bessel_pair_identity_alt` 51) | 5 | kept |
| res:P6.S6.R42.L8led | (A) existence of translates (`MiTop.exists_isAt_alt`, 456) | 5 | kept; top-level chain and sizes stated |
| res:P6.S6.R42.L9led | true family geometry (`XGeoStd.exists_xgeo_alt`, 138) | 5 | kept; ledger now says it is the standard geometry and that A.4.4 enters only through the constants c_0(j) |
| res:P6.S6.R42.L9led | core data of the point and column part (574) | 5 | kept |
| res:P6.S6.R42.L12led | (1) level-prime law (568) | 5 | kept |
| res:P6.S6.R42.L12led | (2) G-place laws (196) | 5 | kept |
| res:P6.S6.R42.L12led | (3) unramified support law (83) | 5 | kept |
| res:P6.S6.R42.L12led | (4) vacuum law | 5 | kept; its three sources on vacua named (`vacOfShape` read in full) |
| res:P6.S6.R42.L13led | (C4): (PL2) for the tuple | 4 | Lemma L22 (i) |
| res:P6.S6.R42.L13led | (C4): invariance under rescaling (`RescTest.laws_of_qpinU`) | 4 | step (1) of the proof of L13 (bilinearity; only non-vanishing of the scalars is used) |
| res:P6.S6.R42.L13led | (C4): (PL8) as a sum of one-chart identities (`qLaw_of_pin`) | 3 | step (2), pointer |
| res:P6.S6.R42.L13led | (C4): factorisation over the twist places and induction on their number (`oneChart`, `valQr_succ`) | 4 | steps (3), (4): chain of intermediate statements |
| res:P6.S6.R42.L13led | (C4): evaluation at one split place (259), auxiliary statements of step (4) (about 310), (PL9), (PL10) for pinned data (about 440) | 5 | kept |
| res:P6.S6.R42.L13led | inputs (I1) to (I6) | 5 | kept |
| res:P6.S6.R42.L13led | sources of (C1)-(C3), (C5), (C6), (C9) | 5 | kept |
| res:P6.S6.R42.L14led | local data at the T-places (130) | 5 | kept; the four comparison statements of the formal proof now stated precisely |
| res:P6.S6.R42.L14led | reduction levels (36) | 5 | kept; reduced in words to `true_geometry_final_bound_alt` |
| res:P6.S6.R42.L15led | Weil-condition lemma (`weilOK_of_rank_one_gram'`) | 4 | new Lemma L22 (PL2, unramifiedness off and at the T-places, kernel operators, disjointness of the places); L15 Step 3 cites it |
| res:P6.S6.R42.L15led | existence of Weil data with given splitting characters, used in L22 | 2 | named; proved in the formalization (`WeilDatumExistence.weilDatumExists`) |
| res:P6.S6.R42.L15led | characters of the local group data, L22 (v) (`TupChars.gLoc_chars_of_gRead`) | 3 | one sentence and pointer |
| res:P6.S6.R42.L15led | real-equality lemma (`realEq_of_colOK'`) | 4 | new Lemma L23; L15 Step 4 cites it |
| res:P6.S6.R42.L15led | twisting and uniqueness of Weil data, used in L23 | 2 | named; proved in the formalization (`exists_weilDatum_twist`, `weilDatum_unique`) |
| res:P6.S6.R42.L15led | non-zero scalars lemma (233) | 5 | kept; three inputs named |
| res:P6.S6.R42.L15led | quadratic family level identity (41) | 5 | kept |
| res:P6.S6.R42.L15led | class pin data and their consumers (about 600) | 5 | kept |
| res:P6.S6.R42.L15led | unit shift relation and its inputs (about 200) | 5 | kept |
| res:P6.S6.R42.Ledger | commuting vector tie of L1(e') | 4 | new Definition L21 (all nine clauses of the Lean structure); cited in L1(e'), L9led |
| res:P6.S6.R42.Ledger | normalisation and extension of the indefinite realisation; (W1)-(W6) hold at true packages | 1 | cited: res:P14.S4.R14d, res:P14.S4.R10ae.L3 |
| res:P6.S6.R42.Ledger | statement pass of (W1)-(W6) and of L1 (a), (b), (e), (e') below the first level | 5 | kept; first-level unfolding of (W1)-(W6) written in the remark |

Counts: kind 1: 1; kind 2: 3; kind 3: 3; kind 4: 8; kind 5: 18 (33 items).

## CHANGED OR ADDED RESULTS

- res:P6.S6.R42.L20 added: the normaliser of the row level (K_2, chi_2) of a Hida setting (Lean root `GlobalTheory.LevNorm.setting_normaliser`).
- res:P6.S6.R42.L21 added: definition of the commuting vector tie (Lean root `GlobalTheory.Fam.CommutingVectorTie`, with `GlobalTheory.FinPl.Moves`).
- res:P6.S6.R42.L22 added: Weil condition (PL2), unramified characters and disjointness of the places (Lean root `GlobalTheory.T.weilOK_of_rank_one_gram'`).
- res:P6.S6.R42.L23 added: real equality (RealEq) for column-coherent family characters (Lean root `GlobalTheory.T.realEq_of_colOK'`).
- res:P6.S6.R42.L1 changed: citation only (in (e') the commuting vector tie now refers to res:P6.S6.R42.L21); no change of content.

Unchanged statements whose proofs or surrounding text changed: res:P6.S6.R42.L8 (the text before its proof: (C) cites
L20, reduction of (D)), res:P6.S6.R42.L13 (proof of (C4)), res:P6.S6.R42.L15 (Steps 3, 4 cite L22, L23).

## STILL OPEN

- res:P6.S6.R42.L8led; (A) existence of translates of placed framed Bessel data, and (D1), (D2) for the central ratio of two translates; `GlobalTheory.T.exists_isAt_of_placed_framed` (via `GlobalTheory.MiTop.exists_isAt_alt`, with `GlobalTheory.T.exists_central_stab_of_transport_correction`, `central_adapted_element_property_alt`, `central_adapted_element_value_alt`), `GlobalTheory.T.placed_bessel_pair_relation_alt`, `GlobalTheory.T.placed_bessel_pair_identity_alt`; about 456 + 206 + 51 declarations.
- res:P6.S6.R42.L9led; existence of a coherent true geometric family (standard geometry with constants from strong approximation, core data of the point, column part); `GlobalTheory.T.all_true_family_geometry_alt` (via `GlobalTheory.XGeoStd.exists_xgeo_alt`, `GlobalTheory.T.exists_const_movedVacuum_all_tuples`), `GlobalTheory.GeoExists.core_data_of_point`, `GlobalTheory.T.all_true_family_geometry_column_alt`; about 720.
- res:P6.S6.R42.L12led; the four place laws; `GlobalTheory.T.seesaw_levelPrime_law_all_tuples`, `GlobalTheory.T.seeSawUnfolded_support_and_value_at_fixed_level`, `GlobalTheory.T.seesaw_support_off_level_of_lattice_shape`, `GlobalTheory.T.seeSawUnfoldedVacuaOfShape_proof` (through `flatMapPreservesVacuum_proof`, `besselThetaContraction_extendByZero_vacuum_smooth`, `lastSeeSawDatum_of_vacua_is_vacuum_both`); about 850.
- res:P6.S6.R42.L13led; column data of a true geometry at the twist places ((I1)-(I6) and the sources of (C1)-(C3), (C5), (C6), (C9)); the double-step integral at one split place and (PL9), (PL10) for pinned data; `GlobalTheory.T.exists_quadratic_extension_reads_of_true`, `GlobalTheory.T.true_geometry_row_pair_relation_alt_alt_alt`, `GlobalTheory.T.true_geometry_exists_volume_data_alt`, `GlobalTheory.T.iteratedInnerIntegral_at_first_of_splitPlaces`, `GlobalTheory.T.seeSawIteratedIntegralLawLastSteps_of_localFactorisation`, `GlobalTheory.T.seeSawFiniteCells_at_twistPlaces_of_localFactorisation` and the others listed in the remark; about 3,200.
- res:P6.S6.R42.L14led; local data and reduction levels at the T-places (four lattice and level comparisons and one character comparison, stated in the remark); `GlobalTheory.T.true_geometry_local_data_alt` (via `true_geometry_final_identity_alt`, `..._value_alt`, `..._relation_alt`, `..._property_alt`), `GlobalTheory.T.true_geometry_reduction_level_alt` (via `true_geometry_final_bound_alt`); about 130 + 36.
- res:P6.S6.R42.L15led; non-zero scalars, quadratic family level identity, class pin data with their consumers, unit shift relation; `GlobalTheory.T.nonzero_scalars_roots_of_unity_alt`, `GlobalTheory.T.quadratic_family_level_identity_alt`, `GlobalTheory.T.cls_pin_d_of_true_family`, `GlobalTheory.T.type_data_unit_shift_relation_alt` and inputs; about 1,100.
- res:P6.S6.R42.Ledger; statement pass: the components of (W1) to (W6) below their first level and the components of L1 (a), (b), (e), (e') other than the vector tie (type datum, shape condition, G-pins, local group data and reading, twist-place families) are recorded by role; `GlobalTheory.MiTop.BottomHypotheses`, `GlobalTheory.MiS.HypothesisAtPackage`, `GlobalTheory.MiS.LevelHypothesis`, `GlobalTheory.Fam.ValidRealPackage`, `GlobalTheory.Fam.GeometricFamilyConditions`, `GlobalTheory.AdForm.TwStdAlt`, `GlobalTheory.Fam.LevelCondition'`, `GlobalTheory.SeeSaw.GLoc`, `GlobalTheory.SeeSaw.GPin`, `GlobalTheory.Fam.LocalGroupReading`; a statement-level item (size not a dominator count; `GLoc` alone has about 50 fields).

## APPENDIX A REQUESTS

None required by this pass. Three classical facts are used in the new lemmas in the form in which the formalization
proves them from scratch, and the text says so with a pointer: existence of a Weil datum with prescribed splitting
characters satisfying the restriction conditions (`GlobalTheory.WeilDatumExistence.weilDatumExists`); twisting and
uniqueness of Weil data (`GlobalTheory.WeilChange.exists_weilDatum_twist`, `GlobalTheory.WeilUniq.weilDatum_unique`); the
normaliser of the stabiliser of a self-dual lattice in a unitary group at a self-conjugate place
(`GlobalTheory.LevNorm.loc_inert`). If the editors prefer an Appendix A entry for the first two beside res:A.5.1, the
form used is: "Let S, T be hermitian spaces over E, psi the standard additive character and chi_S, chi_T Hecke
characters of E whose restrictions to the ideles of F are omega_{E/F}^{rk S}, omega_{E/F}^{rk T} in the normalisation of
the formalization. Then there is a Weil datum on W(S,T) with splitting characters (chi_S, chi_T), and any two such data
agree on theta functions." Reference: S. Kudla, Splitting metaplectic covers of dual reductive pairs, Israel J. Math.
87 (1994); the exact pairing of the two restriction conditions with the ranks should be checked against
`ResEta` before the entry is printed (not unfolded in this pass).

## REQUESTS TO OTHER FILES

- P16_S13_a.tex (appendix table of results): add rows for res:P6.S6.R42.L20 (`GlobalTheory.LevNorm.setting_normaliser`), res:P6.S6.R42.L21 (`GlobalTheory.Fam.CommutingVectorTie`), res:P6.S6.R42.L22 (`GlobalTheory.T.weilOK_of_rank_one_gram'`), res:P6.S6.R42.L23 (`GlobalTheory.T.realEq_of_colOK'`).
- reviews/label_index.tsv: the four new labels res:P6.S6.R42.L20 to L23 (lemma, definition, lemma, lemma) are not in the index yet.
- P6_S6_g.tex, rem:P6.S6.R44.ledger (a): it says the bottom hypotheses and the level hypothesis are "recorded only by their role (res:P6.S6.R42.L1 (h))"; the first-level unfolding it prints agrees with the one now given in res:P6.S6.R42.Ledger, which it may cite; its attribution of (R1)-(R3)-type clauses is unaffected.
- P6_S6_f.tex, res:P6.S6.R43a (C): res:P6.S6.R42.L20 uses that the unitary group datum of the Hida setting is the one attached to the point (Lean hypothesis `X.B.I = instOf D`); (C) says "a rows datum whose field is identified with E" and (C1) fixes the coordinates; if (C) is meant to include this identity it could say so explicitly.

## EDITORS' ITEMS

- Review item 8 and first-pass open item (statement pass of (W1)-(W6) and of L1 (a), (b), (e) by role): partly applied (commuting vector tie defined as res:P6.S6.R42.L21; first level of (W1)-(W6) unfolded in res:P6.S6.R42.Ledger with res:P14.S4.R14d and res:P14.S4.R10ae.L3 cited); the remainder is the open item of res:P6.S6.R42.Ledger.
- "The editors should re-check the root of P6.S6.R42a": dismissed (other file / blueprint).
- "A.6.1, A.6.2, A.4.4 should be added to the deps": dismissed (blueprint-only).
- Audit FA6_04 corrections on res:P6.S6.R42.L2, L3, L9, L12, L13: kept; the Lean declarations concerned were re-read where this pass touched them (`colSide_alt`, `weilOK_of_rank_one_gram'`) and no correction was found mistaken.
- Status sentences: the introductory paragraph of the subsection was updated (it now says which inputs are stated in the Ledger remarks and names the new lemmas); no sentence of the file says that a Part or result is not yet written.
