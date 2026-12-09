# Closure report (fourth pass, 9 Dec 2026): P7_S5_d (unit P7.S5.R13, kernel conditions for the true columns)

Ledger remarks: 2 before (`res:P7.S5.R13.L9.ledger` with (L9) `kerEntTied_hyp`, (L10) `duty_of_std`, (L11) `mtType_stdO`; `res:P7.S5.R13.ledger` with `term_law`), 2 after (`res:P7.S5.R13.L9.ledger` rewritten: (L11) removed, (L9) reduced to the integrality of the Riemann form of the CM period lattices, a shared sub-engine outside the 46 declarations dominated by `kerEntTied_hyp`; (L10) narrowed; `res:P7.S5.R13.ledger` unchanged in content). Build `P7_S5_d_close4`: OK, 59 pages (48 before), 0 undefined control sequences, 0 multiply defined labels, undefined references only to labels of other files in `label_index.tsv` (plus the pre-existing `eq:P7S5c-hg`, `eq:P7S5c-std` of `P7_S5_c.tex`), 27 overfull boxes > 10pt (max 92pt, pre-existing). 0 non-ASCII bytes, CRLF kept, all 371 Lean names of the file present in `decls.sqlite`. Details, pasted Lean and the new pointers: `P7_S5_d.evidence.md`, section `CLOSURE (fourth pass, 9 Dec 2026)`.

Second run of the fourth pass (same day; its own report: `P7_S5_d.closure.run2.md`): item (L9) closed by the new `res:P7.S5.R13.L42`; of the four (L10) entry points, `trueChain_complexForms_stabiliser_law` delegated and `standardKernelData_with_standardBaseLevels` written (`res:P7.S5.R13.L43`, `res:P7.S5.R13.L44`), two kept as items (RK) and (Pin); `res:P7.S5.R13.ledger` unchanged in content. Final state: 2 Ledger remarks; build `P7_S5_d_close4` OK, 66 pages, 0 undefined control sequences, 0 multiply defined labels, 32 overfull boxes > 10pt (max 92pt, pre-existing); 0 non-ASCII bytes; CRLF kept; all 435 Lean names present in `decls.sqlite`. The rows below marked "(run 2)" are those of the second run.

## ITEMS

| Ledger label | item or entry point | kind | action |
|---|---|---|---|
| res:P7.S5.R13.L9.ledger | (L11) `GlobalTheory.Pdv.UnStd.mtType_stdO` (2 decl; with `mtType_of_frame_mul`, `dtTied_true`, `levOk_twists`, `finUnit_pow`) | (4) | Written: new `res:P7.S5.R13.L35` (finite-order type from a determinant tie) and `res:P7.S5.R13.L36` (standard lift objects); proof of `res:P7.S5.R13.L11` now complete; item removed. |
| res:P7.S5.R13.L9.ledger | (L9) `GlobalTheory.kerEntTied_hyp` (46 decl, via `colSide_hyp`) | (4) | Written: new `res:P7.S5.R13.D2` (chain readings, top chains, top datum), `L37` (level primes not twist primes), `L38` (Hecke values at a place are units away from it), `L39` (inverse unipotent volumes), `L40` (integrality of `Xi_Entry`, `Xi_Cpl1`, `Xi_Cpl2`, `Xi_Top` off `S(u,mu)`), `L41` (reading hypothesis from the base hypotheses); proof of `res:P7.S5.R13.L9` rewritten. |
| res:P7.S5.R13.L9.ledger | integrality of the Riemann form of the CM period lattices `La(L,L')` (`hermitian_form_integral_values`, about 66 decl; `rational_integrality_link`), used in `L41` | (5) | Kept as the new item (L9) of the remark; checked that no file of the paper proves it (only `\LeanRef` pointers in `P7_S5_e`, a hypothesis in `res:P7.S5.R19.L27`). |
| res:P7.S5.R13.L9.ledger | (L10) `GlobalTheory.Pdv.duty_of_std` (57 decl): column-side properties of a standard kernel datum (`colSide_of_std`, 3) | (3) | Delegated by one sentence and a pointer in the proof of `res:P7.S5.R13.L10` (a); removed from the item. |
| res:P7.S5.R13.L9.ledger | (L10) rest: standard readings (`standardKernelData_with_standardBaseLevels`, with `kerRd_Th`, `topChain` 12), (RK) from (H2) (`coefficientFieldCondition_of_standardKernelComparison` 6, `rho_jet_mem`), forms (`trueChain_complexForms_stabiliser_law` 4), pinning (`trueChain_stabilizers_eq_standardBaseLevel_points` 40) | (5) | Kept, with sizes and the content of each step stated. |
| res:P7.S5.R13.ledger | `GlobalTheory.T.classSum_term_law_stabiliser_target` = `GlobalTheory.KerJ.term_law` (242 decl) | (5) | Kept (not reached in this run); cross-reference to `L11` removed. |
| (run 2) res:P7.S5.R13.L9.ledger | (L9) integrality of the Riemann form of the CM period lattices: `Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.hermitian_form_integral_values` (about 66 decl: `HfIntRec_of_gen` 9, `HfArithRec_of_int` 30, `hermitian_pairing_integral` 26) and `...rational_integrality_link` | (4) | Written: new `res:P7.S5.R13.L42` (reduction to generators; the form on generators as `phi_0(Tr_{E/K} s(A,B))/area`; `Tr s(A,B)` in `O_K` by self-duality and the half-different; the area and `conj(c')c/N(c)` in `O_K`; conclusion; the real-part clause). The proof of `res:P7.S5.R13.L41` cites it; item removed. |
| (run 2) res:P7.S5.R13.L9.ledger | (L10) `GlobalTheory.T.trueChain_complexForms_stabiliser_law` (4 decl) | (3) | Delegated: five sentences with pointers (`lamTG_eq`, `mem_ValC_iff_isVal`, `tr_eq_iff`, `formsAre_stabStd`) in the proof of `res:P7.S5.R13.L10` (d), with the standard stabiliser datum defined there; removed from the item. |
| (run 2) res:P7.S5.R13.L9.ledger | (L10) `GlobalTheory.T.standardKernelData_with_standardBaseLevels` (2 decl, with `GlobalTheory.Mem.Col2.TC.topChain` 12, `kerRd_top`, `kerRd_Th`) | (4) | Written: new `res:P7.S5.R13.L43` (top datum at a chain point over a row point is `Xi_Cpl2`, = `Formalism.L2.Col.xiTopTilQ_holds`, with the local identity `xtLocal` and the frame comparison `xtMid` written out) and `res:P7.S5.R13.L44` (standard readings: top chains, chains, and the tied datum `k'`); the proof of `res:P7.S5.R13.L10` (d) cites `L44` (c); removed from the item. |
| (run 2) res:P7.S5.R13.L9.ledger | (L10) `GlobalTheory.T.coefficientFieldCondition_of_standardKernelComparison` (6 dominated decl; about 60 with the shared ones, through `GlobalTheory.Mem.Col2.TC.rho_jet_mem`) | (5) | Kept as item (RK), with its steps and sizes; the proof of `L10` (c) now says what the deduction is and that it is not written (it previously read as if immediate). |
| (run 2) res:P7.S5.R13.L9.ledger | (L10) `GlobalTheory.T.trueChain_stabilizers_eq_standardBaseLevel_points` (40 decl, through `GlobalTheory.Pdv.stab_pin`) | (5) | Kept as item (Pin), with its content (definitional below the top step; at the top step `level_quotient_eq_twisted_top`, 31, and `typePrimeLevel_lastStep_symmetricRows_eq_twistLevel`, 2). |
| (run 2) res:P7.S5.R13.ledger | `GlobalTheory.KerJ.term_law` (242 decl) | (5) | Kept (not reached in this run); cross-reference now names `res:P7.S5.R13.L10` only. |

## CHANGED OR ADDED RESULTS

- `res:P7.S5.R13.D2` — added: chain readings and top chains of a tied kernel datum; the top datum `Xi_Top`.
- `res:P7.S5.R13.L35` — added: finite-order type of determinant characters from a determinant tie and a finite-order twist (`mtType_of_frame_mul`).
- `res:P7.S5.R13.L36` — added: finite-order type of the determinant characters of the standard lift objects (`mtType_stdO`).
- `res:P7.S5.R13.L37` — added: the level primes are not twist primes (`g_not_mem_Qp`).
- `res:P7.S5.R13.L38` — added: values of a tame Hecke character at a place are units away from it (`mu_unit_of_conj`; stated with fewer hypotheses, said in the statement).
- `res:P7.S5.R13.L39` — added: inverse unipotent volumes are integral away from the residue characteristic (`intOff_volN_inv`).
- `res:P7.S5.R13.L40` — added: integrality outside `S(u,mu)` of the finite data of the readings (`intOff_xiEntry`, `xiCpl1_intOff`, `xiCpl2_intOff_tied`, `xiTop_intOff`).
- `res:P7.S5.R13.L41` — added: the reading hypothesis (Hyp) from the base hypotheses (`hypotheses_of_base_hypotheses`).
- `res:P7.S5.R13.L9` — changed: statement wording of one column-side property ("index characters are 1" replaced by "the automorphisms $h_{j,b,P}$ of the chain-index packages are the identity at $P\in v_g$", as in `ColSide.repOne`); proof rewritten.
- `res:P7.S5.R13` — changed: statement, hypothesis (H1) reworded in the same way (as in `GlobalTheory.Pdv.ColNorm`).
- `res:P7.S5.R13.L11` — changed (proof only): cites `L36` and `L31`.
- `res:P7.S5.R13.L10` — changed (proof only): pointer `colSide_of_std` in (a).
- `res:P7.S5.R13.L9.ledger` — changed: rewritten to the two remaining items.
- `res:P7.S5.R13.ledger` — changed: cross-reference only.
- `res:P7.S5.R13.rem` — changed: lemma list extended by `L35` to `L41` and `D2`.
- (run 2) `res:P7.S5.R13.L42` — added: integrality of the Riemann form on the CM period lattices (`hermitian_form_integral_values`, `rational_integrality_link`).
- (run 2) `res:P7.S5.R13.L43` — added: top data at chain points over row points equal the coupling data `Xi_Cpl2` (`xiTopTilQ_holds`); defines "lies over a row point" (the formal `AtRow`).
- (run 2) `res:P7.S5.R13.L44` — added: the standard readings of a true-column input; they are top chains and chains, and replacing the readings of a standard kernel datum by them gives a standard, top-pinned kernel datum (`standardKernelData_with_standardBaseLevels`).
- (run 2) `res:P7.S5.R13.L41` — changed (proof only): the integrality of `Lambda_C` cites `L42` instead of the Ledger.
- (run 2) `res:P7.S5.R13.L10` — changed (proof only): (c) states the deduction of (RK) and that it is not written; (d) cites `L44` (c), defines the standard stabiliser datum and proves that it describes the forms of `tw`.
- (run 2) `res:P7.S5.R13.L9.ledger` — changed: rewritten to the two remaining items (RK) and (Pin).
- (run 2) `res:P7.S5.R13.ledger` — changed: cross-reference only.
- (run 2) `res:P7.S5.R13.rem` — changed: lemma list extended by `L42` to `L44`.

## STILL OPEN

Final state after both runs of the fourth pass (the first run's items (L9) and the four (L10) entry points are replaced by the following):

- `res:P7.S5.R13.L9.ledger` (RK): hypothesis (RK) of `res:P7.S5.R13.L10` (c) from (H2); entry point `GlobalTheory.T.coefficientFieldCondition_of_standardKernelComparison` (6 dominated decl; about 60 with the shared ones: `GlobalTheory.latSum_thInd_eq_thC` 3, `Formalism.L2.Ker.indTieD_of_la` 30, `GlobalTheory.LvT.Built.Box.inBox_xiAt` 8, `GlobalTheory.LvT.Built.KMap.rhoIs` 5, `Formalism.L2.Ker.volC_pos_of_laHyp` 6); needs the induced theta functions `Formalism.L2.Ker.Amb.thInd`, not defined in the paper.
- `res:P7.S5.R13.L9.ledger` (Pin): pinning of the standard stabiliser datum to `k'` in `res:P7.S5.R13.L10` (d); entry point `GlobalTheory.T.trueChain_stabilizers_eq_standardBaseLevel_points` (40 decl), real content `GlobalTheory.T.level_quotient_eq_twisted_top` (31; `GlobalTheory.TopLevQ.level_congruence_eq_twisted_k1`, 29); needs the relation `GlobalTheory.KerJ.StabPin` and the twisted `K_1` level groups `Formalism.L2.Col.twK1H`, `kOneCharacter`, not defined in the paper.
- `res:P7.S5.R13.ledger`: stabiliser kernel law for (K3), `GlobalTheory.T.classSum_term_law_stabiliser_target` = `GlobalTheory.KerJ.term_law` (242 decl: `pairKernelLaw_of_finiteDatumLaw` 50, `lastStepDatum_law_topLevelStabilizer` 169).

## INHERITED

none

## APPENDIX A REQUESTS

none (`L38` cites the finiteness of the class group as Neukirch, *Algebraic Number Theory*, Ch. I, Section 6, as `L31` does; the finite order of a continuous unitary character on the finite unit ideles in `L35` is proved in one sentence and formalized from scratch, `finUnit_pow`).

(run 2) none: `res:P7.S5.R13.L42` cites `res:A.4.20` for the relative different; the integrality of the trace of an endomorphism preserving a lattice is stated inline with its reason and is formalized (`TI.trace_isIntegral`).

## REQUESTS TO OTHER FILES

- `P16_S15.tex` (generated open-ledger table): update the row of `res:P7.S5.R13.L9.ledger` (now: CM period-lattice integrality, about 66 decl, and `duty_of_std` less the column-side properties); the row of `res:P7.S5.R13.ledger` is unchanged.
- `label_index.tsv` and `P16_S13_*.tex` (generated indices): register `res:P7.S5.R13.D2` and `res:P7.S5.R13.L35` to `res:P7.S5.R13.L41`.
- `P13_S2_a.tex`, proof of `res:P13.S2.R10.L13` (c): it derives the self-duality of `La_T(L,L')` for `im H_T` and the semicharacter property of `alpha_T` from "the basic-family lattice properties of B (`res:P6.S2.R03.rem`)", but that remark does not state these properties; they are the integrality recorded as open item (L9) of `res:P7.S5.R13.L9.ledger` here (and assumed as hypothesis (i) of `res:P7.S5.R19.L27`). The editor of that file should cite an open item or a proof.
- (run 2) `P16_S15.tex` (generated open-ledger table): update the row of `res:P7.S5.R13.L9.ledger` (now only (RK), `coefficientFieldCondition_of_standardKernelComparison`, and (Pin), `trueChain_stabilizers_eq_standardBaseLevel_points`; the CM period-lattice integrality is closed by `res:P7.S5.R13.L42`).
- (run 2) `label_index.tsv` and `P16_S13_*.tex` (generated indices): register `res:P7.S5.R13.L42`, `res:P7.S5.R13.L43`, `res:P7.S5.R13.L44`.
- (run 2) `P13_S2_a.tex`, proof of `res:P13.S2.R10.L13` (c) (request of the first run): the self-duality of `La_T(L,L')` for `Im H_T` and the semicharacter property of `alpha_T` can now cite `res:P7.S5.R13.L42` (integrality of `H_T` on `La_T(L,L')`, for a curve ideal and a twelfth root) instead of `res:P6.S2.R03.rem`, which does not state them. Self-duality itself (equality, not only integrality) is not proved by `L42`.
- (run 2) `P7_S5_e.tex`: the pointers `\LeanRef{...hermitian_form_integral_values}` there can cite `res:P7.S5.R13.L42`; `res:P7.S5.R19.L27` assumes self-duality (hypothesis (i)), of which `L42` gives the integrality half.

## EDITORS' ITEMS

- `res:P7.S5.R13` (H1) and the column-side properties in `res:P7.S5.R13.L9`: the printed texts said that the "index characters take the value 1 at the places above the level primes"; in the Lean (`GlobalTheory.Pdv.ColNorm`, `GlobalTheory.KerJ.ColSide.repOne`) the condition is `(I.idx a).h j b P = 1`, i.e. the automorphisms `h_{j,b,P}` of the chain-index package (field (10) of `res:P14.S2.R31b.L1` (a)) are the identity at `P` in `v_g`, for `j <= m-1`. Both statements reworded accordingly.
- (run 2) `res:P7.S5.R13.L10` (c): the printed proof said that the condition "is (H2) applied to the multi-indices ...", which reads as immediate; in the Lean (`GlobalTheory.Mem.Col2.TC.rho_jet_mem`) (H2) is `ColIn.JetsIn`, a statement on the jets of the induced theta functions, and (RK) follows only after the lattice-sum identity `latSum_thInd_eq_thC` and the identification of the frame scalars `rhoIs`. The proof now says this and refers to the Ledger.
- (run 2) New lemma `res:P7.S5.R13.L43`: in step (T2) the fact `q_P in P \ P^2` at `P in v_g` is drawn from the validity of the field and prime data (`ciQ_notMem_sq`), not from `res:P13.S2.R10.L13` (a)(ii), whose sharp column hypotheses (in particular `S_row` contained in `v_g`) do not hold for the readings of a tied kernel datum.
