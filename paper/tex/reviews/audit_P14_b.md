# Statement audit, batch P14_b

Files audited: `E:/Riemann Hypothesis/paper/tex/sections/P14_S4_d.tex` (30 results), `P14_S4_e.tex` (29), `P14_S8.tex` (4), `P14_S3_b.tex` (7). Total 70 numbered results (`\label{res:...}` on a theorem, proposition, lemma, corollary or definition; the "Ledger"/comparison remarks that carry a `res:` label are remarks and were read, not audited as statements).

Source of truth: `E:/Riemann Hypothesis/lean-archive/lean/src` (read-only), through `rhq.py sig/src/file`.

Totals: EXACT 53, DEVIATION 15, WRONG 2. Statements whose printed text or meaning was changed: 24 (17 corrections of DEVIATION/WRONG, 7 notation-only repairs of statements judged EXACT). One proof needs repair (P14.S4.O08, Ledger remark added).

Edited files: `P14_S4_d.tex`, `P14_S4_e.tex`. Not edited: `P14_S8.tex`, `P14_S3_b.tex`. Both edited files recompile (`P14_S4_d_audit`: 27 pages, 0 undefined control sequences; `P14_S4_e_audit`: 33 pages, 0 undefined control sequences, 0 multiply defined labels). Backups of the four files as found: `E:/Riemann Hypothesis/paper/tex/build/scratch_audit_P14_b/*.orig.tex`.

## 1. Table

### P14_S8

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P14.S8.R01 | `UpperTheory.Top.zeroFreeAll_of_topG` | EXACT | stated per character (hypotheses for the two characters used, conclusion for the whole cyclic level); the junk point s=1 of the trivial character excluded explicitly; this is the Lean statement unfolded | none |
| P14.S8.R02 | `UpperTheory.Top.every_character_of_green_v_win` | EXACT | hypotheses `Green`, `VWin` (= for all psi, `VWinAt psi 401`), `Nonempty HypsAlt`; conclusion `EveryCharacter` with N nonzero and (chi != 1 or s != 1) | none |
| P14.S8.R03 | `rhOfAll` | EXACT | composite of `rhOfAll` and `allChi`, as printed | none |
| P14.S8.R03a | `riemannHypothesis` | EXACT | the five statements of `Statements.lean` | none |

### P14_S3_b

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P14.S3.R08 | `UpperTheory.Top.hostWW` | EXACT | constants as in the Lean proof | none |
| P14.S3.R08a | `GlobalTheory.EX.DC.has_withDuty_wall_and_choices` | EXACT | (ii) gives an explicit threshold where Lean has an existential one: stronger form, proved in the text (`small_prime_lt`) | none |
| P14.S3.R09 | `UpperTheory.Top.kitS` | EXACT | - | none |
| P14.S3.R09a | `UpperTheory.Top.hostQ` | EXACT | - | none |
| P14.S3.R09b | `UpperTheory.Top.designS` | EXACT | Lean hypothesis `DC.MinkDiv` is discharged by the classical input A.3.5, announced in the statement: stronger form with the citation carrying the hypothesis | none |
| P14.S3.R10 | `UpperTheory.Top.recS` | EXACT | same (`hR : MinkDiv -> RecExP ...` in Lean; A.3.5 cited, stated in `rem:P14.S3.R10.status`) | none |
| P14.S3.R00a | `Formalism.MainNotions.DesignChoices` | EXACT | 17 clauses match the 17 fields; (a) to (d) match `Induces`, `kronSym`, `GoodFor`, `X1`, `X2`, `Boxes_at`, `BoxE`, `QDRows_at`, `DGamDvdF`, `CodeUpF`, `minkowskiM` | none |

### P14_S4_d

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P14.S4.R10a.L1 | `GlobalTheory.Fc.RL.LinkedAt` (then `LinkedAt.of_row`, `RowE.row`, `RowE.of_all`, `Row.imp`, ...) | EXACT | paper-level calculus, each item matches the listed root | none in the statement (now named in the generality sentence of the Conventions paragraph) |
| P14.S4.R10a.L2 | `GlobalTheory.Mem.Top.Bl.BundleLinkage` | EXACT | structural description | none (same) |
| P14.S4.R10a | `GlobalTheory.T.open0_of_unitary_group_hypotheses` | EXACT (stronger) | 23 hypotheses printed where Lean takes the 60-field record; the proof uses 22 fields and derives the 23rd from 2 more | statement unchanged; remark `res:P14.S4.R10a.rem` now says 22 fields + 1 derived from two further fields |
| P14.S4.R10aa | `GlobalTheory.T.linkedAt_hPA_prmR` | EXACT | - | none |
| P14.S4.R10ab | `GlobalTheory.T.linkedAt_hDcPtG_prmR` | EXACT | - | none |
| P14.S4.R10ac | `GlobalTheory.T.linkedAt_tie_of_nonempty_extensionWithLaw` | EXACT (stronger) | seven classical hypotheses and the non-emptiness hypothesis of the Lean statement are unused in its proof and omitted | none |
| P14.S4.R10ac.L1 | `GlobalTheory.T.bWit_zsc_F0_heq_F0K_local_of_sc_eq` | DEVIATION | range: printed for p = (R_X,N,S,Gamma) by the subsection convention, Lean for every `p : Parameters hL` (arbitrary row extension type) | generality sentence added to the Conventions paragraph |
| P14.S4.R10ac.L2 | `GlobalTheory.Mem.HostFrames.hostHyp_frames_ev` | EXACT | - | none |
| P14.S4.R10ad | `GlobalTheory.T.entries_combined_real_alt` | EXACT (stronger) | four Lean hypotheses unused in the proof are omitted | none |
| P14.S4.R10ad.L1 | `GlobalTheory.Fc.JoinLinked.join_linked_realization_alt` | EXACT | - | none |
| P14.S4.R10ae | `GlobalTheory.T.main_theorem_published_inputs_third_alt_alt` | EXACT | 14 hypotheses; (i) `RowE` form, (ii) `EvW` form | none |
| P14.S4.R10ae.L1 | `GlobalTheory.T.point_lines_of_cusp_rapid_decay` | DEVIATION | range of p (as R10ac.L1) | generality sentence |
| P14.S4.R10ae.L2 | `GlobalTheory.T.diagonalRow_of_siegelWeil_unitary` | EXACT | - | none |
| P14.S4.R10ae.L3 | `GlobalTheory.T.true_pack_of_bundle_witness` | DEVIATION | range of p; the hypothesis on the row stage is automatic for R = R_X, so the printed statement did not explain why it is there | generality sentence (says this is why the hypothesis is carried) |
| P14.S4.R10ae.L4 | `GlobalTheory.T.puNZ_of_truePack` | DEVIATION | range of p | generality sentence |
| P14.S4.R10ae.L5 | `GlobalTheory.T.main_theorem_from_published_results_alt_alt_alt_alt_alt` | EXACT | - | none |
| P14.S4.R10af | `GlobalTheory.T.bk_law_entries_alt` | EXACT (stronger) | two unused Lean hypotheses omitted | none |
| P14.S4.R10af.L1 | `GlobalTheory.Div.pairing_definite_base_vanish_of_miStar2` | DEVIATION | index set: "for every word u" where Lean quantifies over the members of the definite columns of the face | statement rewritten with members y; parenthesis on the bijection words/members for the row-side family of a twist input |
| P14.S4.R10af.L2 | `GlobalTheory.Fc.DivLinked.divisionRows_pairing_vanishes_of_rational_pairing_law` | EXACT | - | none |
| P14.S4.R10ag | `GlobalTheory.T.real_group_inputs_combined_alt_alt` | EXACT | - | none |
| P14.S4.R10ag.L1 | `GlobalTheory.Fc.RL.LamLinked.evP_params` | EXACT | - | none |
| P14.S4.R10ag.L2 | `GlobalTheory.Fc.RL.LamLinked.isotRank_of_wit_alt` | EXACT | (ii) is a special case of the Lean statement (true, proved) | none |
| P14.S4.R10ah | `GlobalTheory.T.harish_chandra_inputs_combined_alt_alt` | EXACT | - | proof: `t` -> `\mathsf t` (notation) |
| P14.S4.R10ah.L1 | `GlobalTheory.Fc.KapLinked.isot_ne_bot_of_rows` | EXACT | letter t (a fixed letter of the paper) used for the row stage | notation only: row stage `\mathsf t`, `\mathrm{Rd}_{\mathsf t}`, `\mathrm{Fc}_{\mathsf t}` |
| P14.S4.R10ai | `GlobalTheory.T.linked_bundles_good_of_local_langlands_alt_alt` | EXACT | - | none |
| P14.S4.R10ai.L1 | `GlobalTheory.Fc.GoodLinked.goodFTAll_at_members_of_depthZero` | EXACT | all four hypotheses of `MemberAtLayerPoint` printed | none |
| P14.S4.R10aj | `GlobalTheory.T.good_ft_entries_alt_alt` | EXACT | - | none |
| P14.S4.R10aj.L1 | `GlobalTheory.Fc.LabLinked.ties_of_genPin_goodFTAll'` | DEVIATION | quantified over a weighted point "of a slot system"; Lean: `q : WPt p.s K` for a parameter set p (the core data and norm-at datum of the hypothesis exist only there) | "Let p be a parameter set and q a weighted point of S(p) ..." |
| P14.S4.R10ak | `GlobalTheory.T.linkedAt_geometricWeakTies_of_tie` | EXACT | comparison written t, summand b_t (clash with fixed letter t; R10 in P14_S4_b uses `\mathsf t`) | notation only: `\mathsf t`, `\mathsf b_{\mathsf t}` |
| P14.S4.R10ak.L1 | `GlobalTheory.T.class_sum_divisor_all_alt` | EXACT | same | notation only |

### P14_S4_e

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P14.S4.R15 | `GlobalTheory.Fc.nonempty_hyps_of_allRows_alt` | EXACT | (a) eight function-field inputs, BE1, (MinkDiv -> MEM), ExBL, the 26 rows of `AllRowsAlt`; (b) `hypotheses_nonempty_of_unramified_exponents_alt` | none |
| P14.S4.R16.L1 | `GlobalTheory.Fc.StageOne.rowFun_at_gridA_alt` | EXACT | point called p while p' is a parameter set | notation only: point `\mathsf P`; proof: comparison `\mathsf t` |
| P14.S4.R16 | `UpperTheory.Lit.nonempty_hyps_definite_side_of_closed_bound` | EXACT (stronger) | the sixth Lean hypothesis is proved in the text (Step 0) | none in the statement; `rem:P14.S4.R16.hyps`: `\U(p,q)` -> `\U(s^+,s^-)` |
| P14.S4.O00a | `GlobalTheory.Fc.RL.LinkedAt` | EXACT | - | none |
| P14.S4.O00b | `GlobalTheory.Fc.BundleCondition` | DEVIATION | "positive numbers kappa_v(S), lambda_j(tau,varpi,v)(S)": the Lean datum has real numbers, no sign | "real numbers ... (no sign is part of the datum)" |
| P14.S4.O00c | `GlobalTheory.Fc.RL.LinkedAt.of_row` | EXACT | - | none |
| P14.S4.O01 | `GlobalTheory.T.linkedAt_hPA_prmR` | EXACT | 23 clauses in the order of the 23 fields of `PrimRows3` | none |
| P14.S4.O02.L1 | `GlobalTheory.Fc.RL.LamLinked.isotRank_of_wit_alt` | EXACT | - | none |
| P14.S4.O02.L2 | `GlobalTheory.Mem.R3.rowConditions_at_companion_from_readings` | EXACT | - | none |
| P14.S4.O02 | `GlobalTheory.T.real_group_inputs_combined_alt_alt` | EXACT | `\U(p,q)` while p is the parameter set | notation only: `\U(s^+,s^-)` |
| P14.S4.O03.L1 | `GlobalTheory.Fc.DivLinked.hDivG_of_mIstar2` | DEVIATION | range of p (printed for R = R_X by the "Throughout" convention; Lean for every parameter set) | generality sentence added to the "Throughout" paragraph |
| P14.S4.O03 | `GlobalTheory.T.bk_law_entries_alt` | EXACT (stronger) | unused Lean hypotheses omitted | none |
| P14.S4.O04 | `GlobalTheory.T.linkedAt_hDcPtG_prmR` | EXACT | - | none |
| P14.S4.O05.L1 | `GlobalTheory.Fc.JoinLinked.selJ_of_bWit` | DEVIATION | range of p; comparison written t | generality sentence; `\mathsf t` in statement and proof |
| P14.S4.O05 | `GlobalTheory.T.entries_combined_real_alt` | DEVIATION | (J4) "norm ... in the metric X_c(y_u,v_0)" is not defined in the paper and hides the Lean expression `fnorm X x = ||X^{-1} x||` with the inverse-of-a-singular-matrix convention | (J4) rewritten explicitly with Convention (7) |
| P14.S4.O06.L1 | `GlobalTheory.Fc.TieOfLink.hasTie_of_linked` | DEVIATION | range of p | generality sentence |
| P14.S4.O06 | `GlobalTheory.T.linkedAt_tie_of_nonempty_extensionWithLaw` | DEVIATION | "fourteen clauses": the Lean record has 13 fields, and R14d lists (N1) to (N13) | "the thirteen conditions of R14d" |
| P14.S4.O07.L1 | `GlobalTheory.Fc.LabLinked.row_lab_of_good_alt_alt` | EXACT | - | none |
| P14.S4.O07 | `GlobalTheory.T.good_ft_entries_alt_alt` | EXACT | - | none |
| P14.S4.O08.L1 | `GlobalTheory.Fc.GoodLinked.goodFTAll_at_members_of_depthZero` | WRONG | four hypotheses of `MemberAtLayerPoint` dropped: K_*(B,f), non-empty default extension, element of R_X at the row stage, pinned columns | statement rewritten with the hypotheses (m1) to (m3) and K_*(B,f) |
| P14.S4.O08 | `GlobalTheory.T.linked_bundles_good_of_local_langlands_alt_alt` | EXACT | statement exact; its proof used O08.L1 in the unconditional form | Ledger remark `rem:P14.S4.O08.ledger` after the proof (proof repair needed) |
| P14.S4.O09.L1 | `GlobalTheory.T.class_sum_divisor_all_alt` | EXACT | comparison written t | notation only |
| P14.S4.O09 | `GlobalTheory.T.linkedAt_geometricWeakTies_of_tie` | EXACT | same | notation only (statement and proof) |
| P14.S4.O10.L1 | `GlobalTheory.T.point_lines_of_cusp_rapid_decay` | DEVIATION | range of p; the gloss of the conclusion did not match the ten fields of `BundlePointConditions` | generality sentence; conclusion replaced by the ten conditions |
| P14.S4.O10.L2 | `GlobalTheory.T.true_pack_of_bundle_witness` | DEVIATION | (a) hypothesis `Nonempty (RXs ...)` printed as "point carries a row-test datum"; (b) conclusion `PuNZ` printed as "P_u non-zero" | (a) "row stage carries an element of the row extension type R_X"; (b) P_u does not vanish identically on the ramified part of the member of u |
| P14.S4.O10.L3 | `GlobalTheory.Fam.miStar2_of_allTrue_alt_alt` | WRONG | hypothesis printed as "all maps P_u are non-zero", strictly weaker than the Lean hypothesis `PuNZ D` | hypothesis restated as `PuNZ` in the sense of O10.L2 (b) |
| P14.S4.O10 | `GlobalTheory.T.main_theorem_published_inputs_third_alt_alt` | DEVIATION | (ii) same undefined "norm in the metric"; scalar a_y next to the dimension a(y) | (ii) rewritten explicitly with Convention (7); scalars renamed alpha_y; first sentence of the proof corrected |
| P14.S4.O11.L1 | `GlobalTheory.T.divisorEmbedding_kappa_eq_rowsKappa_at_infinitePlace` | EXACT | special case of a more general Lean statement (true) | none |
| P14.S4.O11 | `GlobalTheory.T.harish_chandra_inputs_combined_alt_alt` | EXACT | - | none |

## 2. Details: WRONG

### P14.S4.O08.L1 (WRONG, corrected)

Lean root `GlobalTheory.Fc.GoodLinked.goodFTAll_at_members_of_depthZero` (`.../ThirdPlaceSeries/LinkedBundlesGoodOfLocalLanglands.lean:30`):

    theorem goodFTAll_at_members_of_depthZero (h1 : Green) (h2 : ZelevinskyPolynomialRing) :
        ∀ hL : RecTExists, MemberAtLayerPoint hL fun _ _ _ _ w Z _ _ t nch n c => GoodFTAll (w.D Z)

with (`.../ThirdPlaceSeries/ThetaDataExists.lean:25`)

    def MemberAtLayerPoint (hL) (p) : Prop :=
      EvLgG fun K B f T => KPx B f → ∀ w Z Wt p0 t nch n xd c,
        Nonempty (defaultExtension hL K B f T w Z Wt p0 t nch n xd c) → Nonempty (RXs t) → ColPin w → p K B f T w Z Wt p0 t nch n c

The printed lemma asserted the conclusion (all Fourier types of D(w,Z) are good) for all column data over large data, with none of the four premises `KPx B f`, `Nonempty (defaultExtension ...)`, `Nonempty (RXs t)`, `ColPin w`. That is a different and stronger statement, not proved by the root (the sibling lemma P14.S4.R10ai.L1 in P14_S4_d, same root, prints all four). Correction: the statement now carries K_*(B,f) and (m1) default extension non-empty, (m2) the row stage carries an element of R_X, (m3) the columns of w are pinned.

Consequence: the proof of P14.S4.O08 applied the lemma after verifying only the default-extension condition. A remark "Ledger" (`rem:P14.S4.O08.ledger`) was placed directly after that proof: it still has to verify (m2) and (m3) at the built structure (as in the proof of P14.S4.R10ai) and to say that K_*(B,f) is the premise of the large-base condition; entry point `GlobalTheory.Fc.GoodLinked.largeBasePropertyG_goodRec_alt_alt`. The proof was not rewritten.

### P14.S4.O10.L3 (WRONG, corrected)

Lean root `GlobalTheory.Fam.miStar2_of_allTrue_alt_alt` (`.../ThirdPlaceSeries/MainTheoremFromPublishedResultsAltAltAltAlt.lean:23`): after thirteen classical inputs,

    ... (W : RealPackAlt ex), AllFamilyConditions W → 1 ≤ B.R.rS → PuNZ (I.rec7 l Z) → (packageCoefficientSpace W).MIstar2 ...

with (`Development/AbelianVarietyTheory/Definitions/LatticeFrames/PairForm.lean:143`)

    def PuNZ (D : D7) : Prop := ∀ u, ∃ φ : (D.mem u).A.Mram, D.s.Pu u ((D.s_Cu u).symm ⟨φ.1, φ.2.1⟩) ≠ 0

The printed hypothesis was "the maps P_u are non-zero" (non-vanishing on the whole domain). `PuNZ` asks for a non-zero value on the ramified part `Mram` of the member of u, which is a stronger condition; a lemma with the weaker hypothesis is not what Lean proves. Correction: the hypothesis is now "P_u != 0 at D in the sense of O10.L2 (b)", with the meaning spelled out. The printed proof uses the hypothesis once, in step (4), where it is passed unchanged to P6.S6.R44; with the corrected hypothesis the proof stands as written, so no proof repair is recorded. NOT CHECKED: whether P6.S6.R44 (another file, outside this batch) prints its hypothesis in the `Mram` form.

## 3. Details: DEVIATION

### Range of the parameter set (P14.S4.R10ac.L1, R10ae.L1, R10ae.L3, R10ae.L4, O03.L1, O05.L1, O06.L1, O10.L1, O10.L2)

Both subsections fix by convention p = (R_X, N, S, Gamma) (first component the row extension type R_X; Lean `parametersOfExtension N S Γ = ⟨RX, N, S, Γ⟩`). The first Lean roots of these lemmas are stated for an arbitrary `p : GlobalTheory.Mem.Top.Bl.Parameters hL` (four fields R, N, S, Γ, no constraint on R):

- `bWit_zsc_F0_heq_F0K_local_of_sc_eq : ∀ hL (p : Parameters hL), EvP fun _ K => ∀ (q : WPt p.s K) c b (w : BundleWitness q b), q.O.L.sc = K.s → HEq ...`
- `point_lines_of_cusp_rapid_decay : (five classical inputs) → ∀ hL (p : Parameters hL), RowE (IsGoodE p.s) (BundleLinkage p) (fun _ _ _ _ b => BundlePointConditions b)`
- `true_pack_of_bundle_witness : ∀ {hL} {p : Parameters hL} {K} (q : WPt p.s K) {c} (b), BundleWitness q b → Nonempty (Bl.RXs q.x.what₂) → BundlePointConditions b → TruePackAlt (packB_alt b)`
- `puNZ_of_truePack : RowDiag (...) → ∀ hL (p : Parameters hL), RowE ... TruePackAlt ... → RowE ... (fun _ D _ _ _ => PuNZ D)`
- `hDivG_of_mIstar2 (w : BundleWitness q b) (hB : BkLaw (q.w.D q.Z)) (hM : MIstar2 ...) : DivisorBundleCondition _ _ c b` (q a weighted point of an arbitrary p)
- `selJ_of_bWit (hR) {K} {q : WPt p.s K} {c} {b} (w : BundleWitness q b) (t : b.Comparison₂) : SelectionJumpBundleCondition _ _ c b`
- `hasTie_of_linked {hL} (p : Parameters hL) (Q : V4.Slot) : RowE Q (BundleLinkage p) fun _ => HasCompatibility`

The printed statements are true (special cases), but narrower than the roots, and for R = R_X the hypothesis `Nonempty (RXs ...)` of `true_pack_of_bundle_witness` is automatic, so its presence was unexplained. Correction (minimal): one sentence in the Conventions paragraph of P14_S4_d and one in the "Throughout" paragraph of P14_S4_e, saying that the named lemmas hold with the same statements for every parameter set (R,N,S,Gamma) of P14.S4.R07 (1), and that this is why the row-stage hypothesis is carried. The proofs do not use R = R_X, so they are unaffected. (R10a.L1 and R10a.L2 already spoke of "a parameter set p" without components; they are named in the same sentence and stay EXACT. R10ac.L1 additionally prints "at every context" where Lean has `EvP`: the Lean proof is by `EvP.of_all`, so this is a correctly proved stronger form.)

### P14.S4.R10af.L1 (index set)

Root `GlobalTheory.Div.pairing_definite_base_vanish_of_miStar2`, conclusion `CxData.BtVanish`:

    def BtVanish : Prop := ∀ u φ F, F ∈ (fc X.zs).Df1.U Bs.μ0 → (fc X.zs).Dc.Pt u Bs.μ0 φ F = 0

Here u runs over the members of the definite columns `Dc` of the face; the lemma is about a three-sided input with a real datum and a face, and no point (hence no word) occurs in it. The print said "for every word u ... Pt_{u,mu_0}". Changed to "for every member y of the definite columns of the face ... Pt_{y,mu_0}", with a parenthesis that for the row-side family of a twist input the map from words to members is a bijection. The proof is indexed the same way as before up to the renaming; no repair.

### P14.S4.R10aj.L1 (object quantified over)

Root: `ties_of_genPin_goodFTAll' (hG : Green) (hZ : ZelevinskyPolynomialRing) {hL} {p : Parameters hL} {K} (q : WPt p.s K) (hp : GenPinAlt q.core_data_of_point.a) (hg : GoodFTAll (q.w.D q.Z)) : Ties (q.w.D q.Z)`. The print took "a weighted point of a slot system", but the hypothesis is about `q.core_data_of_point`, which is defined for weighted points of the slot system `p.s` of a parameter set. Changed accordingly.

### P14.S4.O00b (sign of the scalars)

`Formalism.L2.Indef.IndefData` (`Formalism/LocalToGlobal/IndefiniteForms/IndefSide.lean:241-270`): fields `κ : InfinitePlace K → ℝ`, `lam : Bs.J → Bs.Tup → Bs.Ix → InfinitePlace K → ℝ`, and no positivity field. Positivity of these scalars is a separate condition in the formalization (`posScal : R.LPosScal` in the links package, `Formalism/LocalToGlobal/IndefiniteReal/LinksLemmas.lean:336`), not part of the datum. The print followed the blueprint sketch of P13.S1.R03 ("positive numbers ... [?]"). Changed to "real numbers ... (no sign is part of the datum)".

Checked and left as printed: in (b), "positive numbers n^flat, n^sharp" is correct for the complex datum of a real datum with a face, because there `nP b = Nat.card (F.lvl b).P` (`LinksDefs.lean:675, 704`) and `RealDat.nP_pos` (`ConcretePkgSpec.lean:131`).

### P14.S4.O05, clause (J4), and P14.S4.O10, clause (ii) (hidden totality convention)

`Formalism.L2.SG.JoinSI.ColNormT` (`.../FlagStabilizerTensors/JoinSI.lean:62`):

    def ColNormT : Prop := ∀ u, ∃ c : ℝ, 0 < c ∧ ∀ φ : D.what₂.Mu u,
      Formalism.DivisionValues.fnorm ((fc P.zs).Dc.Xc (m u) Bs.v0) (cjv s (cφ u φ)) = c * ‖φ‖

and `fnorm Y x` is the Euclidean norm of `Y⁻¹.mulVec x`, with the matrix inverse of Mathlib (the zero matrix when det Y = 0). The print said "the norm of c_phi(u) phi in the metric X_c(y_u,v_0)", an expression the paper does not define and which silently carries the convention for singular X_c. P14_S4_a states this convention as Convention (7) and uses it in D07 (2). (J4) now reads `||X_c(y_u,v_0)^{-1} xi_phi|| = c' ||phi||` with the vector, the Euclidean norm and Convention (7) named. The same repair was made in O10 (ii) (unitary matrices U_y preserving `||X_c(y,v_0)^{-1} . ||`), where in addition the scalars a_y stood next to the dimensions a(y) in one statement; the scalars are now alpha_y. The first sentence of the proof of O10 ("carries a row-test datum") was replaced by the correct fact (every witness point of p = (R_X,N,S,Gamma) carries an element of R_X at its row stage).

### P14.S4.O06 (count)

`IndefiniteRealisationNormalisation` has 13 fields, and P14.S4.R14d (P14_S4_c) lists (N1) to (N13). The print said "a normalisation of the realisation (fourteen clauses, among them: ...)". Changed to "(the thirteen conditions of R14d, among them: ...)".

### P14.S4.O10.L1 (conclusion gloss)

`GlobalTheory.Fam.BundlePointConditions` has ten fields. The printed gloss of the conclusion did not correspond to them. It is replaced by the ten conditions (a join exists; the point row condition; frames; "extends"; the extra condition; the primitive rows; finiteness of the package tie for the base side; gap at least 100 r^4; node gap; r_S at least 1), with a reference to the list before P14.S4.R10ae.L1. Interiors of the ten conditions beyond the field list: NOT CHECKED.

### P14.S4.O10.L2 (hypothesis and conclusion renamed)

Root `true_pack_of_bundle_witness` (signature above). (a) The hypothesis `Nonempty (Bl.RXs q.x.what₂)` says that the row extension type R_X has an element at the row stage of the point; the print called it "the point carries a row-test datum", which is no object of the paper. (b) The conclusion used downstream is `PuNZ D` (definition quoted under O10.L3); the print said "P_u != 0". Both are now stated as in Lean.

## 4. Notation-only repairs (statements judged EXACT)

Convention C.1 (one letter one meaning; fixed letters never reused; signatures written (s^+, s^-)):

- comparison `t`, summand `b_t` -> `\mathsf t`, `\mathsf b_{\mathsf t}` (the notation of P14.S4.R10 in P14_S4_b): R10ak, R10ak.L1, O09.L1, O09, and proofs of R10ak, R16.L1, O05.L1, O09;
- row stage `t` -> `\mathsf t`: R10ah.L1 and proof of R10ah;
- point `p` -> `\mathsf P` in R16.L1 (p' is a parameter set there);
- `\U(p,q)` -> `\U(s^+,s^-)` in O02 and in `rem:P14.S4.R16.hyps`.

## 5. NOT CHECKED, and observations left uncorrected

- P14.S3.R00a: the sub-definitions used inside clauses (7) (bad primes, inert class, Good) and (14) (tame, distinct) were not opened in Lean: NOT CHECKED below the level of the 17 fields.
- P14.S4.R10a.L2, O00b: the interiors of the bundle witness and of the point objects named in O00b were checked against the field lists only: deeper fields NOT CHECKED.
- P14.S4.O01: several of the 23 clauses are described "by role"; the count and order match `PrimRows3`, the interior of each clause is NOT CHECKED. Likewise (J2), (J5) of O05, (L1) to (L3), (G2) to (G4).
- The hypothesis lists of R10a, R15, R16 cite Appendix A items; the appendix text is not among the compiled sections, so the citations were matched against the Lean names of the classical inputs only.
- Letter k: `g_k`, k in {0,1}, is used in P14_S4_d, P14_S4_e (and in P14_S2 files), although k is a fixed letter; P14_S3_b uses a different index. This is paper-wide and was not changed here.
- P14.S4.R10af.L1 uses s for a degree and s_0 for a map in one statement; not changed (no clash inside the statement).
- Concurrency: other agents edited section files during this audit (P14_S4_e changed size before my first edit; P14_S4_c is under a parallel audit). The diff of both edited files against the backups taken at the start of my edits contains only the changes listed here.
