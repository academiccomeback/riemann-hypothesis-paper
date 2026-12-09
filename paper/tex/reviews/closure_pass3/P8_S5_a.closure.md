# Closure report (Pass 3): P8_S5_a (unit P8.S5.R03, "Rows input and density input")

File: `E:/Riemann Hypothesis/paper/tex/sections/P8_S5_a.tex`. Build `P8_S5_a_close3`: OK, 45 pages (was 28 after Pass 2; +17 pages), 0 undefined control sequences, 0 multiply defined labels, 0 missing characters, 4 overfull boxes > 10pt (max 19pt), 51 undefined references (all external labels verified in `label_index.tsv`). Ledger remarks: 1 before, 1 after (narrowed from `(C4)`, `(C5)`, `(C6)`, `(C8)` to only `(P1)` and `(P2)` inside `(C5)`).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P8.S5.R03.Ledger | (C8) Normal representatives (`PairVal.NormRepExists`) | (4) real argument | Closed in full as Lemma `res:P8.S5.R03.L14` (`PCount.normRepExists_ctx` via `NormRepX.norm_representative_holds` and `PI.NRL.normRepStep_of_trace`: dual vectors mod $g_S$, trace fix, Eichler row elimination); also renders `res:P8.S5.R03.L11`(ii) and `res:P8.S5.R03.L13` unconditional in `res:P8.S5.R03.L6` |
| res:P8.S5.R03.Ledger | (C4) Coefficient product formula (`LsDatumB.CoefProd`) | (4) real argument | Closed in full as Lemmas `res:P8.S5.R03.L15` (phase well-definedness and local-global product via `res:A.4.20`, `res:A.4.36`(a)) and `res:P8.S5.R03.L16` (volume-index factorisation via $C_Z$, strong approximation `res:A.4.42`(a), unimodularity of $S_v$, block retraction, and coset counts) |
| res:P8.S5.R03.Ledger | (C6) Fibre counts (`LsDatumB.FiberCount`) | (4) real argument | Closed in full as Lemmas `res:P8.S5.R03.L17` (global realisation of restricted local double-coset tuples via `res:A.4.42`(a)), `res:P8.S5.R03.L18` (double-coset invariance, stabiliser approximation, orbit constancy, and fibre/partner partitions `FibSum`/`SumFr`), `res:P8.S5.R03.L19` (equal local densities for equal marked cokernels via Bass stable-range-one lifting), and `res:P8.S5.R03.L20` (three-case assembly of `FiberCount`) |
| res:P8.S5.R03.Ledger | (C5a) Partner counts: outer reduction, six leaves, and Schur-complement bridge | (4) real argument | Written as Lemma `res:P8.S5.R03.L21` (with notation paragraph `(N11)`), discharging 6 of the 8 leaves of `partnerCount_holds` (`hU`, `hR`, `hE`, `hS`, `intGenP_holds`, `tau_one_holds`) and reducing `PartnerIsomorphismCount` to `(P2)` via `BI.integralIsomorphism_holds` and `partnerCount_of_iso` |
| res:P8.S5.R03.Ledger | (C5b) Partner counts: global frame patching `(P1)` and local lattice count `(P2)` | (5) still open | Kept in shortened `res:P8.S5.R03.Ledger` with exact entry points and cone sizes (`FrameGlobalPatching.frGlob_of_fstar`, ~690 decls; `LsDatumA.integralClosureRank_and_residueTrdegLe`, 1,296 decls) |

Counts (Pass 3): 5 items; written elsewhere (1): 0; classical (2): 0; routine (3): 0; real argument written (4): 4 (`res:P8.S5.R03.L14`--`L21`); still open (5): 1 (`(P1)` and `(P2)` of `(C5)` in `res:P8.S5.R03.Ledger`).

## CHANGED OR ADDED RESULTS

- `res:P8.S5.R03.L14` — added: existence of normal representatives (`PairVal.NormRepExists` and corollary `LsDatumB.NormRepElig`; Lean root `Formalism.L2.SG.Pf.PCount.normRepExists_ctx`).
- `res:P8.S5.R03.L15` — added: phase well-definedness (`PairVal.PhaseWellDef`) and local-global product formula (`PhaseProd`; Lean root `Formalism.L2.SG.Pf.Coef.PhaseProd`).
- `res:P8.S5.R03.L16` — added: volume-index factorisation (`VolIdxProd`, `VolProd`) and coefficient product formula (`CoefProd` = `(C4)`, proving also cofinite $\mathsf h_v=1$; Lean root `Formalism.L2.SG.LsDatumB.CoefProd`).
- `res:P8.S5.R03.L17` — added: global realisation of restricted local double-coset tuples (`PCount.Exist`; Lean root `Formalism.L2.SG.Pf.PCountEx.exist_holds`).
- `res:P8.S5.R03.L18` — added: local double-coset invariance, stabiliser approximation, orbit constancy, and fibre/partner orbit partitions (`TupFun`, `RepAtTup`, `OrbZT`, `FibSum`, `SumFr`, discharging orbit finiteness via `ZsVolFin.finR` and proving finiteness of the fibre index set; Lean root `Formalism.L2.SG.Pf.FCount.FibSum`).
- `res:P8.S5.R03.L19` — added: Gram-matrix congruence (`GaPlusTh`) and equality of local densities for equal marked cokernels (`DensTh`; Lean root `Formalism.L2.SG.Pf.FCount.DensTh`).
- `res:P8.S5.R03.L20` — added: fibre counts (`FiberCount` = `(C6)`; Lean root `Formalism.L2.SG.LsDatumB.FiberCount`).
- `res:P8.S5.R03.L21` — added: reduction of partner counts (`PartnerCount` = `(C5)`) to global frame patching `(P1)` and the local partner lattice count `(P2)` (stronger form of Lean root `Formalism.L2.SG.Pf.partnerCount_holds`, discharging 6 of its 8 leaves and needing `(P2)` only at the models $M_v$ with $\mathbf f_2=\mathbf f_1$, as explicitly noted in the proof).
- `res:P8.S5.R03.L6` — changed (proof only; printed statement unchanged): cut-datum paragraph now cites `res:P8.S5.R03.L10`--`L20` unconditionally for `(C1)`--`(C4)` and `(C6)`--`(C8)`, and `res:P8.S5.R03.L21` modulo `(P1)` and `(P2)` of `res:P8.S5.R03.Ledger` for `(C5)`.
- `res:P8.S5.R03.Ledger` — changed: narrowed from `(C4)`, `(C5)`, `(C6)`, `(C8)` to only the two remaining deep sub-theorems `(P1)` and `(P2)` of `(C5)`.

## STILL OPEN

- `res:P8.S5.R03.Ledger`: two deep sub-theorems of the partner-count component `(C5)` (both consumed by `res:P8.S5.R03.L21`):
  1. `(P1)` Global patching of partner frames (`PCount.FrGlob`): Lean entry points `Formalism.L2.SG.Pf.FrameGlobalPatching.frGlob_of_fstar`, `FStar.fStarC_of_int` (596), `FStar.betaInt_holds` (74), factoring via `FStar.fStarC_of_route2` into `starExists2_holds` (92), `fwdC_of_loc` (55), `omega_part_holds` (40), `lprPart_holds` (147), `bwdC_of'''`, `bwdN_holds` (9), `bwdTerm'_holds` (29), `betaRat_holds` (9), `Uniq.uniqC_holds` (30), and `patchC_holds` (18); ~690 declarations in namespace `FrameGlobalPatching`.
  2. `(P2)` Local partner lattice count (`Formalism.MainNotions.ThinScalesBound.T2` / `FamilyLocalModel`): Lean entry point `Formalism.L2.SG.LsDatumA.integralClosureRank_and_residueTrdegLe` (1,296 dominated declarations, feeding `PCount.partnerCount_holds_all`, 1,419), assembling via `LsDatumA.globalCount_of_split_mode` (503) and `LsDatumA.localCount_of_module` (202, via `localCount_of_glue`) from `PI.LocCntLat.GE.glueEta_holds`, `GC.glueConv_holds`, `genOfPrim_holds`, `claimR_at`, `modSide0G` (21), `modSideUG` (139), `AlgGSplit.stepSplit_holds` (168), `ThetaMbe0GWork.stepDu_of_lift` (54), and `LocCntUL.mbeU_holds` (51).

## APPENDIX A REQUESTS

none (all three requests carried from Pass 1/2 were merged into Appendix A on 2 Dec 2026 and are cited in `P8_S5_a.tex` as `res:A.4.40`(a), `res:A.3.13`/`res:A.4.39`, and `res:A.3.11`; all classical theorems needed in Pass 3 are already in Appendix A and cited as `res:A.4.20`, `res:A.4.36`(a), and `res:A.4.42`(a)).

## REQUESTS TO OTHER FILES

none (the Pass 1/2 request to `P14_S4_g.tex` regarding `res:P14.S4.D01b` clause (4) / `split_row_iso` has already been applied in `P14_S4_g.tex`).

## EDITORS' ITEMS

none
