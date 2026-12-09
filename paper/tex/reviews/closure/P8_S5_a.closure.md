# Closure report (fourth pass, 9 Dec 2026): P8_S5_a (unit P8.S5.R03, "Rows input and density input")

File: `E:/Riemann Hypothesis/paper/tex/sections/P8_S5_a.tex`. Build `P8_S5_a_close4`: OK, 58 pages (47 before; +11 pages), 0 undefined control sequences, 0 multiply defined labels, 9 overfull boxes > 10pt (max 40pt, all in text of earlier passes), 23 distinct undefined references, all in `label_index.tsv`. ASCII only, CRLF kept. Ledger remarks: 1 before, 1 after. The remark keeps (P2) unchanged; its item (P1) (global patching of partner frames, about 690 declarations) is replaced by three narrower items (Q1), (Q2), (Q3) after a reduction lemma and seven proved lemmas.

## ITEMS

| Ledger label | item or entry point | kind | action |
|---|---|---|---|
| res:P8.S5.R03.Ledger | (P1) assembly: `FrameGlobalPatching.frGlob_of_fstar`, `frGlob_of`, `FStar.fStarC_of_route2`, `FStar.equiv_of_corr` | (4) | written as `res:P8.S5.R03.L29`: (P1) follows from (Q1), (Q2), (Q3). The proof uses the bijection between partner orbits and the global set, built from the forward and backward unipotent moves and uniqueness, and the lattice patching |
| res:P8.S5.R03.Ledger | `FStar.Uniq.uniqC_holds` (30) | (4) | written as `res:P8.S5.R03.L22` (Gram determinant of two frames; rigidity of unipotent isometries) and `res:P8.S5.R03.L24` (uniqueness) |
| res:P8.S5.R03.Ledger | `FrameGlobalPatching.patchC_holds` (18) | (2)+(4) | written as `res:P8.S5.R03.L25`: the local-global principle for lattices (cited as `res:P3.S1.R17` and O'Meara, Introduction to Quadratic Forms, §81; proved from scratch in the Lean) and the cardinality of the global set |
| res:P8.S5.R03.Ledger | `FStar.bwdN_holds` (9), with `FStar.BwdNA.main` (10) | (4) | written as `res:P8.S5.R03.L26` (Eichler transitivity on self-dual lattices: correction on X^⊥, Witt extension `res:A.4.38`, trace-one correction) and `res:P8.S5.R03.L27` (backward unipotent move) |
| res:P8.S5.R03.Ledger | `FStar.omega_part_holds` (40) | (4) | written as `res:P8.S5.R03.L28`: determinants; comparison of the cross vectors of F'_2 and F'_γ through the cross-vector clause at one place; invariance along flag classes; the cross-vector comparison along a scalar pair of corank one (`OmR.pair_core`) |
| res:P8.S5.R03.Ledger | `FStar.fwdC_of_loc` (55) | (4) for the part `n_move_holds`/`NMoveP.exists_move`; (5) for the part `LocIn` | unipotent move written as `res:P8.S5.R03.L23`; with `L28` this gives the forward n; the localisation part remains as (Q2) |
| res:P8.S5.R03.Ledger | `FStar.bwdC_of'''` | (4) | assembled in `L29` from `L27` and (Q3) |
| res:P8.S5.R03.Ledger | `FStar.starExists2_holds` (92) | (5) | still open as (Q1) |
| res:P8.S5.R03.Ledger | `FStar.lprPart_holds` (147), with `FStar.locIn_of_xi` (46) | (5) | still open as (Q2) |
| res:P8.S5.R03.Ledger | `FStar.bwdTerm'_holds` (29) | (5) | still open, part of (Q3) |
| res:P8.S5.R03.Ledger | `FStar.betaRat_holds` (9) | (5) | still open, part of (Q3); proof body read, not written because (Q3) could not be closed in this run |
| res:P8.S5.R03.Ledger | `FStar.betaInt_holds` (74) | (5) | still open, part of (Q3) |
| res:P8.S5.R03.Ledger | (P2) `LsDatumA.integralClosureRank_and_residueTrdegLe` (1296) and its sub-engines | (5) | still open, unchanged |

## CHANGED OR ADDED RESULTS

- `res:P8.S5.R03.L22` — added: Gram determinant (−1)^{r_S+1}G(F,F') of two frames, G(Z)=G(y) on the cell of y, and rigidity of isometries that fix X, move X^⊥ into X and agree on a non-degenerate family (`Uniq.detGa'`, `Uniq.gz_atMat`, `Uniq.rigid`).
- `res:P8.S5.R03.L23` — added: the unipotent move. Equal Ẑ, G≠0 and the condition (Ω) give n ∈ 𝒰(F) with nP=Q (`NMoveP.exists_move`, `n_move_holds`).
- `res:P8.S5.R03.L24` — added: two lattices related to partner flags are equal if and only if the flags lie in one N_0(F_0,Λ_γ)-orbit (`Uniq.uniqC_holds`). The hypothesis `StarHyp` is unused in the Lean proof and is not assumed; only Ẑ(F'_2)=Z is.
- `res:P8.S5.R03.L25` — added: lattice patching. Every local lattice comes from a global one, there is a unique global lattice with prescribed completions, and #𝒢=∏_v#𝒮_v (`patchC_holds`, `LatPatch`, `latPatch_holds`, `exists_isLattice_eq_localLattice`).
- `res:P8.S5.R03.L26` — added: Eichler transitivity on self-dual lattices (`BwdNA.main` with `stepB`, `stepW`, `stepD`).
- `res:P8.S5.R03.L27` — added: every lattice of the global set of a reference datum is moved to Λ_γ by some n ∈ 𝒰(F_0) (`bwdN_holds`, `BwdN`).
- `res:P8.S5.R03.L28` — added: for a partner flag F', det Z≠0, det Ẑ(F'_γ)≠0, Ω(F')≡Ω(F'_2) mod X(F_0), the condition (Ω), and the existence of n ∈ 𝒰(F_0) with nF'_2=F' (`omega_part_holds`, `OmPart`, `omPart_of`, `modeMatrixDet_eq_adjointDet`, `omega_local_holds`, `omega_representative_holds`, `OmR.pair_core`).
- `res:P8.S5.R03.L29` — added: (P1) of `L21` follows from (Q1) reference datum (`StarExists2`), (Q2) forward localisation (`LocIn`) and (Q3) backward partners (the partner property of nF'_2, which the Lean derives from `BwdTerm'` and `BwdBeta'`). The lemma also gives the explicit bijection 𝒢→Fr(γ,Z) (`frGlob_of_fstar`, `frGlob_of`, `fStarC_of_route2`, `fwdC_of`, `bwdC_of'''`, `equiv_of_corr`).
- `res:P8.S5.R03.Ledger` — changed: (P1) replaced by (Q1), (Q2), (Q3) with exact entry points and sizes; (P2) unchanged.
- `res:P8.S5.R03.L6` — changed (proof text only; printed statement unchanged): the cut-datum paragraph and item (C5) cite `L29` and the open items (Q1)–(Q3), (P2).
- `res:P8.S5.R03.L21` — changed (proof text only; printed statement unchanged): one sentence pointing to `L29`.
- New notation paragraph (N12), placed before `L22`. It is not a numbered result; the referee should check it. It defines the canonical local spaces, 𝒰(F_0), N_0(F_0,Λ), the cross vector Ω(F'), partner flags, the local term t_{1,v}, reference data, local sets, the global set, and the explicit cross-vector clause of (N11).

## STILL OPEN

- `res:P8.S5.R03.Ledger`, (Q1) existence of a coherent reference datum: `Formalism.L2.SG.Pf.FrameGlobalPatching.FStar.starExists2_holds` (92). Sub-engines: `starFrameU_holds`, `starMinors_holds` (14), `FsLA.frame_la` (12), `starGlob` (6), `starIdentG` (7), `cohGen_of` (5), `cohIota_holds`, `locSet_eq_single` (6), `cohGood_of` (11), `globGramNe_holds` (10). It also needs the genericity of t_{1,v} (`starGenLoc_of_P`, via `Formalism.L2.SG.Pf.frameGenLoc_holds`, 34).
- `res:P8.S5.R03.Ledger`, (Q2) forward localisation: `FStar.locIn_of_xi` (46), with `FStar.lprPart_holds` (147) and `genXi_holds`. Sub-engines: `LocInA.locSet_back` (32), `LprEx.lprExist_of` (92; `ScalarFramePf.gfacts_of` 43, `identResp_lt` 24, `iotaStep_holds` 13), `LprU.psi_unique` (13), `lprNondeg_holds` (9).
- `res:P8.S5.R03.Ledger`, (Q3) backward partners: `FStar.bwdTerm'_holds` (29; uses `frameGenLoc_holds`, 34) and `FStar.bwdBeta'_of_leaves` (38), with `betaRat_holds` (9), `betaInt_holds` (74; `pinB_holds` 42), `scalarOf_holds` (13) and `betaCore_of₂` (13).
- `res:P8.S5.R03.Ledger`, (P2) local partner lattice count: `Formalism.L2.SG.LsDatumA.integralClosureRank_and_residueTrdegLe` (1296; feeding `PCount.partnerCount_holds_all`, 1419), via `globalCount_of_split_mode` (503), `localCount_of_module` (202), `modSide0G` (21), `modSideUG` (139), `AlgGSplit.stepSplit_holds` (168), `ThetaMbe0GWork.stepDu_of_lift` (54), `LocCntUL.mbeU_holds` (51), and the gluing declarations `glueEta_holds`, `glueConv_holds`, `genOfPrim_holds`, `claimR_at`.

## INHERITED

none

## APPENDIX A REQUESTS

none. The classical inputs are cited as `res:A.4.38` (Witt's extension theorem) and `res:P3.S1.R17` (local-global principle for lattices, in the form with localisations), together with O'Meara, *Introduction to Quadratic Forms*, §81. The comparison between completions and localisations of lattices is proved in the Lean (`LocalDenominators.localLattice_eq_iff`) and is cited by pointer.

## REQUESTS TO OTHER FILES

none

## EDITORS' ITEMS

- (N11) states the cross-vector clause of the local partner identification hypotheses only in words. (N12) now spells it out: the cross vectors ω′, ω and the two identities, as in `Loc.HermSp.Ident`. No earlier text was found wrong.
- A `\begingroup\emergencystretch=4em ... \endgroup` wraps the new block (N12)–`L29`, to avoid wide overfull lines caused by long `\LeanRef` names. It has no other effect.
