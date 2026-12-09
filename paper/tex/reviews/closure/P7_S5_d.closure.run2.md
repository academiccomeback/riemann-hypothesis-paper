# Closure report (fourth pass, second run, 9 Dec 2026): P7_S5_d (unit P7.S5.R13, kernel conditions for the true columns)

Follow-up run of the fourth pass; the first run is described in `P7_S5_d.closure.md` (rows of this run appended there). Ledger remarks: 2 before this run (`res:P7.S5.R13.L9.ledger` with item (L9), the CM period-lattice integrality, and item (L10), four entry points; `res:P7.S5.R13.ledger` with `term_law`), 2 after (`res:P7.S5.R13.L9.ledger` rewritten: (L9) closed, (L10) reduced from four entry points to two, now items (RK) and (Pin); `res:P7.S5.R13.ledger` unchanged in content). Build `P7_S5_d_close4`: OK, 66 pages (59 before this run), 0 undefined control sequences, 0 multiply defined labels, undefined references only to labels of other files in `label_index.tsv` (plus the pre-existing `eq:P7S5c-hg`, `eq:P7S5c-std` of `P7_S5_c.tex`), 32 overfull boxes > 10pt (27 before; max 92pt, pre-existing). 0 non-ASCII bytes, CRLF kept, all 435 Lean names of the file present in `decls.sqlite`. Details, pasted Lean and new pointers: `P7_S5_d.evidence.md`, section `CLOSURE (fourth pass, 9 Dec 2026), second run`.

## ITEMS

| Ledger label | item or entry point | kind | action |
|---|---|---|---|
| res:P7.S5.R13.L9.ledger | (L9) integrality of the Riemann form of the CM period lattices: `Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.hermitian_form_integral_values` (about 66 decl: `HfIntRec_of_gen` 9, `HfArithRec_of_int` 30, `hermitian_pairing_integral` 26) and `...rational_integrality_link` | (4) | Written: new `res:P7.S5.R13.L42` (reduction to generators; the form on generators as `phi_0(Tr_{E/K} s(A,B))/area`; `Tr s(A,B)` in `O_K` by self-duality and the half-different; the area and `conj(c')c/N(c)` in `O_K`; conclusion; the real-part clause). The proof of `res:P7.S5.R13.L41` cites it; item removed. |
| res:P7.S5.R13.L9.ledger | (L10) `GlobalTheory.T.trueChain_complexForms_stabiliser_law` (4 decl) | (3) | Delegated: five sentences with pointers (`lamTG_eq`, `mem_ValC_iff_isVal`, `tr_eq_iff`, `formsAre_stabStd`) in the proof of `res:P7.S5.R13.L10` (d), with the standard stabiliser datum defined there; removed from the item. |
| res:P7.S5.R13.L9.ledger | (L10) `GlobalTheory.T.standardKernelData_with_standardBaseLevels` (2 decl, with `GlobalTheory.Mem.Col2.TC.topChain` 12, `kerRd_top`, `kerRd_Th`) | (4) | Written: new `res:P7.S5.R13.L43` (top datum at a chain point over a row point is `Xi_Cpl2`, = `Formalism.L2.Col.xiTopTilQ_holds`, with the local identity `xtLocal` and the frame comparison `xtMid` written out) and `res:P7.S5.R13.L44` (standard readings: top chains, chains, and the tied datum `k'`); the proof of `res:P7.S5.R13.L10` (d) cites `L44` (c); removed from the item. |
| res:P7.S5.R13.L9.ledger | (L10) `GlobalTheory.T.coefficientFieldCondition_of_standardKernelComparison` (6 dominated decl; about 60 with the shared ones, through `GlobalTheory.Mem.Col2.TC.rho_jet_mem`) | (5) | Kept as item (RK), with its steps and sizes; the proof of `L10` (c) now says what the deduction is and that it is not written (it previously read as if immediate). |
| res:P7.S5.R13.L9.ledger | (L10) `GlobalTheory.T.trueChain_stabilizers_eq_standardBaseLevel_points` (40 decl, through `GlobalTheory.Pdv.stab_pin`) | (5) | Kept as item (Pin), with its content (definitional below the top step; at the top step `level_quotient_eq_twisted_top`, 31, and `typePrimeLevel_lastStep_symmetricRows_eq_twistLevel`, 2). |
| res:P7.S5.R13.ledger | `GlobalTheory.KerJ.term_law` (242 decl) | (5) | Kept (not reached in this run); cross-reference now names `res:P7.S5.R13.L10` only. |

## CHANGED OR ADDED RESULTS

- `res:P7.S5.R13.L42` — added: integrality of the Riemann form on the CM period lattices (`hermitian_form_integral_values`, `rational_integrality_link`).
- `res:P7.S5.R13.L43` — added: top data at chain points over row points equal the coupling data `Xi_Cpl2` (`xiTopTilQ_holds`); defines "lies over a row point" (the formal `AtRow`).
- `res:P7.S5.R13.L44` — added: the standard readings of a true-column input; they are top chains and chains, and replacing the readings of a standard kernel datum by them gives a standard, top-pinned kernel datum (`standardKernelData_with_standardBaseLevels`).
- `res:P7.S5.R13.L41` — changed (proof only): the integrality of `Lambda_C` cites `L42` instead of the Ledger.
- `res:P7.S5.R13.L10` — changed (proof only): (c) states the deduction of (RK) and that it is not written; (d) cites `L44` (c), defines the standard stabiliser datum and proves that it describes the forms of `tw`.
- `res:P7.S5.R13.L9.ledger` — changed: rewritten to the two remaining items (RK) and (Pin).
- `res:P7.S5.R13.ledger` — changed: cross-reference only.
- `res:P7.S5.R13.rem` — changed: lemma list extended by `L42` to `L44`.

## STILL OPEN

- `res:P7.S5.R13.L9.ledger` (RK): hypothesis (RK) of `res:P7.S5.R13.L10` (c) from (H2); entry point `GlobalTheory.T.coefficientFieldCondition_of_standardKernelComparison` (6 dominated decl; about 60 with the shared ones: `GlobalTheory.latSum_thInd_eq_thC` 3, `Formalism.L2.Ker.indTieD_of_la` 30, `GlobalTheory.LvT.Built.Box.inBox_xiAt` 8, `GlobalTheory.LvT.Built.KMap.rhoIs` 5, `Formalism.L2.Ker.volC_pos_of_laHyp` 6); needs the induced theta functions `Formalism.L2.Ker.Amb.thInd`, not defined in the paper.
- `res:P7.S5.R13.L9.ledger` (Pin): pinning of the standard stabiliser datum to `k'` in `res:P7.S5.R13.L10` (d); entry point `GlobalTheory.T.trueChain_stabilizers_eq_standardBaseLevel_points` (40 decl), real content `GlobalTheory.T.level_quotient_eq_twisted_top` (31; `GlobalTheory.TopLevQ.level_congruence_eq_twisted_k1`, 29); needs the relation `GlobalTheory.KerJ.StabPin` and the twisted `K_1` level groups `Formalism.L2.Col.twK1H`, `kOneCharacter`, not defined in the paper.
- `res:P7.S5.R13.ledger`: stabiliser kernel law for (K3), `GlobalTheory.T.classSum_term_law_stabiliser_target` = `GlobalTheory.KerJ.term_law` (242 decl: `pairKernelLaw_of_finiteDatumLaw` 50, `lastStepDatum_law_topLevelStabilizer` 169).

## INHERITED

none

## APPENDIX A REQUESTS

none (`res:P7.S5.R13.L42` cites `res:A.4.20` for the relative different; the integrality of the trace of an endomorphism preserving a lattice is stated inline with its reason, Cayley-Hamilton, and is formalized, `TI.trace_isIntegral`).

## REQUESTS TO OTHER FILES

- `P16_S15.tex` (generated open-ledger table): update the row of `res:P7.S5.R13.L9.ledger` (now only (RK), `coefficientFieldCondition_of_standardKernelComparison`, and (Pin), `trueChain_stabilizers_eq_standardBaseLevel_points`; the CM period-lattice integrality is closed by `res:P7.S5.R13.L42`).
- `label_index.tsv` and `P16_S13_*.tex` (generated indices): register `res:P7.S5.R13.L42`, `res:P7.S5.R13.L43`, `res:P7.S5.R13.L44`.
- `P13_S2_a.tex`, proof of `res:P13.S2.R10.L13` (c) (request of the first run): the self-duality of `La_T(L,L')` for `Im H_T` and the semicharacter property of `alpha_T` can now cite `res:P7.S5.R13.L42` (integrality of `H_T` on `La_T(L,L')`, for a curve ideal and a twelfth root) instead of `res:P6.S2.R03.rem`, which does not state them. Self-duality itself (equality, not only integrality) is not proved by `L42`.
- `P7_S5_e.tex`: the pointers `\LeanRef{...hermitian_form_integral_values}` there can cite `res:P7.S5.R13.L42`; `res:P7.S5.R19.L27` assumes self-duality (hypothesis (i)), of which `L42` gives the integrality half.

## EDITORS' ITEMS

- `res:P7.S5.R13.L10` (c): the printed proof said that the condition "is (H2) applied to the multi-indices ...", which reads as immediate; in the Lean (`GlobalTheory.Mem.Col2.TC.rho_jet_mem`) (H2) is `ColIn.JetsIn`, a statement on the jets of the induced theta functions, and (RK) follows only after the lattice-sum identity `latSum_thInd_eq_thC` and the identification of the frame scalars `rhoIs`. The proof now says this and refers to the Ledger.
- New lemma `res:P7.S5.R13.L43`: in step (T2) the fact `q_P in P \ P^2` at `P in v_g` is drawn from the validity of the field and prime data (`ciQ_notMem_sq`), not from `res:P13.S2.R10.L13` (a)(ii), whose sharp column hypotheses (in particular `S_row` contained in `v_g`) do not hold for the readings of a tied kernel datum.
