# Referee 4 report: `P7_S5_e` (independent referee, 9 Dec 2026)

Scope: the 22 results listed (5 added in pass 3, 8 with a changed statement, 3 with a changed proof, 6 changed or added in pass 4). Lean read with `rhq.py sig/src` and `rhx.py kids/deps`; details and the list of declarations read are in `sections/P7_S5_e.evidence.md`, section "REFEREE 4".

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| res:P7.S5.R19.L25 | GlobalTheory.T.homLattice_volume_completion_splitPlace | EXACT | -- | -- |
| res:P7.S5.R19.L26 | Formalism.L2.PairingIndexBounds.Rec.model_at_split_places_holds | EXACT | -- | -- |
| res:P7.S5.R19.L27 | GlobalTheory.T.kernelTheta_relation_of_indicator_relation_split | EXACT | (modelXi, movesCompose passed as hypotheses in Lean; discharged by L26, as the statement says) | -- |
| res:P7.S5.R19.L28 | Formalism.L2.KerInert.admissible_second_inert | EXACT | -- | -- |
| res:P7.S5.R19.L29 | Formalism.L2.KerInert.Jet.adm11OfBeProp | EXACT | -- | -- |
| res:P7.S5.R19.D3 | GlobalTheory.TwV.Lt.CurveEx | EXACT | -- | -- |
| res:P7.S5.R19.L14 | GlobalTheory.T.adelicChainDatum_characterLaws_jointKernel | EXACT | -- | -- |
| res:P7.S5.R19.L16 | GlobalTheory.T.kernelSite_arithmeticGroup_moves_frames | EXACT | -- | -- |
| res:P7.S5.R19.L17 | GlobalTheory.T.kernelSite_series_independent_away_from_place_over_p | EXACT | -- | -- |
| res:P7.S5.R19.L18 | GlobalTheory.T.kernelSite_law_and_fixedCoordinateStabiliserLaw | EXACT | -- | -- |
| res:P7.S5.R19.L19 | GlobalTheory.T.kernelSite_frameValues_all_steps_lt_m | EXACT | -- | -- |
| res:P7.S5.R19.L21 | Formalism.L2.KerInert.admissible_second_inert (and seven more) | EXACT | -- | -- |
| res:P7.S5.R19.L22 | Formalism.L2.PairingIndexBounds.Ent.pending_tuple_admissible | EXACT | -- | -- |
| res:P7.S5.R19.L30 | Formalism.L2.KerInert.SharpPolyP.sharp_polynomial_frames | EXACT | ((b) is the reverse half of `SharpVIs`, proved for the same Q) | -- |
| res:P7.S5.R19.L31 | GlobalTheory.FormsSharpTie.formsSharpAt_of_valTied | EXACT | (hypothesis (i) is the forward half of the `rat` clause; e_Y only needs invertible values: a correctly proved stronger form) | -- |
| res:P7.S5.R19.L32 | Formalism.L2.G.splitStab_abs | EXACT | -- | -- |
| res:P7.S5.R19.L33 | GlobalTheory.T.step_zero_level_statements_of_joint | EXACT | (13 clauses of `OneHyp` rendered field by field; checked) | -- |
| res:P7.S5.R19.D2 | Formalism.L2.Ker.KerEntTied / GlobalTheory.TwV.Joint | EXACT | (40 fields of `Joint` compared with (b); pass-4 change to `one`, `cls0`, `sharp` correct; (d) spot-checked only) | -- |
| res:P7.S5.R19.L13 | GlobalTheory.T.trueColumn_exists_chainCharts_kernelData_forms | EXACT | (23 fields of `JIn` compared with the chain-chart input) | -- |

## PROOF REVIEW

| id | verdict | severity | the issue with the Lean evidence | the fix |
|---|---|---|---|---|
| res:P7.S5.R19.L26 | OPEN | blocker | Outline: Xi_0 never defined on the page; the index-normalised averaging identity asserted; its pointer `Mv.xiInter` states Heisenberg equivariance only (`XiInter`), the identity is `Mv.MovesU` (`movesU`, 21); bounded halves and completion (`Rec.HalvesRec_of` 35, `halvesRec_of_clos` 24, `modelXi_all` 17) asserted. | Pointer corrected; Ledger `res:P7.S5.R19.L26.ledger` added after the proof (about 120 declarations); L6 and root Ledgers updated. |
| res:P7.S5.R19.L15 | REPAIRED | major | (a) entireness and algebraic Taylor coefficients hidden behind `kerTh_entire_algCoef`, which uses `theta_coset_kernel` and `translate_entire_algebraic` (= P6.S2.R08 (iii) via `ThLoc.algTAll`); (b) chi treated as a character of ideles, but `IsChi` is on O_E-submodules; "a^M unitary part of a global element" wrong as written (`CU.pow_unitary`: a^M = z O_E, z z-bar = 1). | Cites P7.S5.R11.L16 and P6.S2.R08 (iii) with the coset sum written; objects corrected to O_E-submodules with a a-bar = O_E. |
| res:P7.S5.R19.L17 | REPAIRED | major | Step 2 applied chi to the idele pi and claimed nu_r in sigma_0(LL) from a "Galois equivariance" not in L5 (iv); Lean `two_units` uses `chiI` (= chi_D o dt_U), `mu_mem_LL` (22) and `chiI_pow_rat`. Step 4 called chi_I "the induced idele character of chi". | chi_I defined; the two membership arguments written (reading law, pins, unramified Hecke character, seam containment; twist-character clause and core rationality); |lambda(chi_I(pi))| = 1 via a norm-one ideal; Step 4 corrected. |
| res:P7.S5.R19.L25 | REPAIRED | major | Step 1 used "the standard conditions at v", not a hypothesis; Lean `vol_main` uses `X.G.P.setting v`. | Now cites the setting of the orbit (P3.S4.R01e (X9), P7.S7.R01). |
| res:P7.S5.R19.L13 | OPEN | major (Ledger) | (a) Steps 1-2 and (b) Steps 1-3 are outlines (as stated); the Ledger named only three constructors (277) although `jIn_nonempty_true` and `jointsAt_of_jIn` have ten further unproved constructors (about 65 declarations). Steps 3-4 of (a) and the L31/L33 steps of (b) are sound. | `res:P7.S5.R19.L2.ledger` now lists all of them with sizes (about 340); root Ledger count updated. |
| res:P7.S5.R19.L14 | OPEN | -- | Outline, honestly recorded in `res:P7.S5.R19.L5.ledger` (ten theorems, 700 under `adLawAt_xiAd`; kids and sizes checked). | none needed |
| res:P7.S5.R19.L19 | OPEN | -- | Outline, honestly recorded in `res:P7.S5.R19.L6.ledger` (623 under `tieDel_all_steps`; sizes checked). | none needed |
| res:P7.S5.R19.L30 | SOUND | -- | Steps 1-3 and (b) redone (weight computation, vanishing on det = 0, Nullstellensatz with Lang, induction). | -- |
| res:P7.S5.R19.L31 | SOUND | -- | V1/V2 computation and the weight identity checked against `formsSharpAt_of_valTied`, `nuT_sub_sSharp`. | -- |
| res:P7.S5.R19.L32 | SOUND | -- | Matches `stab_fwd`, `stab_bwd` exactly. | -- |
| res:P7.S5.R19.L33 | SOUND | -- | Each of (H1)-(H13) traced to `oneHyp_locAt` and its lemmas; (H4)/(H5) via L32 and self-duality. | -- |
| res:P7.S5.R19.L16 | SOUND | -- | Sketch with all intermediate identities (40 declarations). | -- |
| res:P7.S5.R19.L18 | SOUND | -- | Relative to L25, L26, L27 (numbered results); (Xi) inherits the L26 Ledger. | -- |
| res:P7.S5.R19.L27 | SOUND | -- | Relative to L26; CRT choice of g_0 checked. | -- |
| res:P7.S5.R19.L28 | SOUND | -- | Step 3 identities (swap, trace, norm) recomputed. | -- |
| res:P7.S5.R19.L29 | SOUND | -- | Hurwitz-integrality steps checked. | -- |
| res:P7.S5.R19.L20 | SOUND | -- | Cites P7.S5.R11, P7.S5.R20; hyperbolic pair verified. | -- |
| res:P7.S5.R19.L21 | SOUND | minor | Sketch-level for (A4), (A6); pointers small (2-47). | -- |
| res:P7.S5.R19.L22 | SOUND | -- | Valuation cancellation (tau_{v,s} = 0) recomputed. | -- |
| res:P7.S5.R19.L11 | SOUND | -- | Assembly of L20, L21, L22, P7.S3.R03. | -- |
| res:P7.S5.R19.D2 | SOUND | -- | Definition (no proof). | -- |
| res:P7.S5.R19.D3 | SOUND | -- | Definition (no proof). | -- |

## LEDGER REMARKS

- `res:P7.S5.R19.L26.ledger` (added): the split-place Schroedinger model of L26 (definition of Xi_0, Heisenberg equivariance, index-normalised averaging identity; bounded-half polarisation and completion), entry points `Formalism.L2.PairingIndexBounds.Rec.model_at_split_places_holds` (56), `split_place_moves_compose` (24), shared model lemmas `Mv.xiExists` (14), `Mv.xiInter` (6), `Mv.movesU` (21), about 120 in all. L27 and Step 3 of L18 ((Xi)) rest on it.
- `res:P7.S5.R19.L2.ledger` (kept, completed): three chart and site constructors (36, 70, 171) plus ten smaller constructors now named with sizes; about 340 declarations.
- `res:P7.S5.R19.L5.ledger` (kept, accurate): ten adelic character-law theorems, about 700.
- `res:P7.S5.R19.L6.ledger` (kept, corrected): (Del_j), about 623; the sentence that (Xi) is proved in full now points to the L26 Ledger.
- `res:P7.S5.R19.ledger` (kept, corrected): (a) now also lists the L26 item and the corrected L2 count.
- Restored: none was removed wrongly by the fourth editor (its two removed items, L31 and L33, are now proved on the page and were checked).
- Inherited items: none (no remark cites another file's Ledger).

## CHANGED BY THE REFEREE

(no printed statement changed; no result added)

## REQUESTS TO OTHER FILES

- `P14_S2_c.tex` (`(compare \cref{res:P7.S5.R19.L2.ledger})`): the label is unchanged; the remark now lists the three main constructors plus ten smaller ones (about 340 declarations). No dangling reference.
- Any file citing `res:P7.S5.R19.L26` as proved should note that its proof is open in `res:P7.S5.R19.L26.ledger`.
