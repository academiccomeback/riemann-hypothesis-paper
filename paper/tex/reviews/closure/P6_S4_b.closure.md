# Closure report: P6_S4_b (unit P6.S4.R05) -- third closing pass

Closing editor, job P6_S4_b, 2026-12-06 (third pass; prior reports are preserved in `reviews/closure_pass1/` and `reviews/closure_pass2/`). Build `P6_S4_b_close3`: 35 pages (25 after Pass 2 and editorial pass; +10 pages), 0 undefined control sequences, 0 multiply defined labels, 0 missing characters, 0 non-ASCII characters, pure CRLF line endings preserved, 0 overfull boxes > 10pt in all added or edited lines (8 pre-existing overfull boxes > 10pt in untouched lines 845--945, max 49pt); 101 undefined references, all present in `label_index.tsv` except the pre-existing equation label `eq:P4S5.stepPar` of `P4_S5.tex`. Ledger remarks: 1 before, 0 after (the former `Ledger` remark is now a 1-sentence `[Note]` remark retaining `\label{res:P6.S4.R05.ledger}` so cross-file references in `P6_S5_a.tex` and `P11_S5_d.tex` remain valid).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P6.S4.R05.ledger | Family data, class-sum data, faces, auxiliary building blocks, level-and-twist data and envelopes, bridge realisations, and real data (`RealDat`, `LevCh`, `FamIn`, `CSD`, `Face`, `CoefA`, `HMod`, `FormsL`, `Bridge.FamReal`) | (4) | written in full as new `res:P6.S4.R05.D1` (all fields unfolded verbatim from Lean) |
| res:P6.S4.R05.ledger | Level-and-twist laws (G1), family laws (G2b), and standing conditions (G3)--(G7) assembled into `GlobalTheory.LiftRows.Given` / `GlobalTheory.Hk3.Core` | (4) | written in full in new `res:P6.S4.R05.D2` (`LevCh.Is` 19 fields, `RealDat.IsFam` 8 clauses, plus `params`, `irr`, `types`, `guard`, `gapR`) |
| res:P6.S4.R05.ledger | Four remaining group-law clauses (`grp_red_R`, `grp_red_L`, `grp_levels`, `grp_chiW`) together with `grp_record` (`RealDat.IsGrp`, 5 clauses) | (4) | written in full in new `res:P6.S4.R05.D2` as (G2a)(1)--(5) (including explicit unipotent Whittaker pair $P_0$, coordinate permutation $\pi$, and symmetric unipotent pair $P^\#_{\mathrm{sym}}$) |
| res:P6.S4.R05.ledger | All 21 model-law clauses (`RealDat.IsModels`, including `IsMeasFD`, `IsMeasDef`, `IsDualPair`, `HMod.Is`, `EEat`, `Wall`, `ipM`, `ipAt`, `gE`, `gW`, `BV`, `order`) | (4) | written in full in new `res:P6.S4.R05.D2` (level-normalised and definite-normalised Haar measure definitions in preamble, and (G2c)(1)--(21)) |
| res:P6.S4.R05.ledger | All 11 chain-law clauses (`RealDat.IsChain`, including `IsStepVecOf`, `IsItW`, `IsChainIo`, `IsIo`, `thDn`) | (4) | written in full in new `res:P6.S4.R05.D2` as (G2d)(1)--(11) |
| res:P6.S4.R05.ledger | All 7 theta-pair laws (`RealDat.IsThP`), including "test vector of theta type" (`IsThPVecOf`, `frMapAdj`, `omegaK`, `omegaQ`), `IsIoW` with the explicit polynomial $\Delta_j=\prod_\tau\Delta_{j,\tau}$ (`RealDat.Delta`, `aPl`, `aMi`), `IsThetaP`, and `thG` | (4) | written in full in new `res:P6.S4.R05.D2` as (G2e)(1)--(7) |
| res:P6.S4.R05.ledger | Full Weil representations (W1)--(W3), explicit archimedean Fock-model derivative formula (`WeilFull.RealAtO`, `quadOp`, `halfTrJ`, `mCoef`, `nCoef`, `fCoord`, `PosF`), and `RealDat.FullP` | (4) | written in full as new `res:P6.S4.R05.D3` |

## CHANGED OR ADDED RESULTS

- res:P6.S4.R05.D1 -- added: complete definition of class-sum data, family data, faces, auxiliary building blocks (coefficient data, Hilbert models, arithmetic forms data), level-and-twist data and level envelopes, bridge realisations, and real data (first Lean root `Formalism.IndefR.Links.RealDat`).
- res:P6.S4.R05.D2 -- added: complete definition of level-normalised and definite-normalised Haar measures and of the standing conditions (G1)--(G7) on a real datum and a face, including all 5 group laws, 8 family laws, 21 model laws, 11 chain laws, and 7 theta-pair laws (first Lean root `GlobalTheory.LiftRows.Given`).
- res:P6.S4.R05.D3 -- added: complete definition of full Weil representations (W1)--(W3), including spherical inert compatibility (W2) and the explicit archimedean Fock-model derivative formula (W3), and of condition (W) on a real datum (first Lean root `Formalism.IndefR.WeilFull.IsWeilFull`).
- res:P6.S4.R05.L3 -- changed (definition only): standing conditions (G) and fullness (W) are now stated in full in `res:P6.S4.R05.D1`--`D3`; printed statement text unchanged.
- res:P6.S4.R05.L4 -- changed (definition only): standing conditions (G) and fullness (W) are now stated in full in `res:P6.S4.R05.D1`--`D3`; printed statement text unchanged.
- res:P6.S4.R05.L5 -- changed (definition only): standing conditions (G) and fullness (W) are now stated in full in `res:P6.S4.R05.D1`--`D3`; printed statement text unchanged.
- res:P6.S4.R05.L6 -- changed (definition only): standing conditions (G) and fullness (W) are now stated in full in `res:P6.S4.R05.D1`--`D3`; printed statement text unchanged.
- res:P6.S4.R05.L9 -- changed (definition only): standing conditions (G) and fullness (W) are now stated in full in `res:P6.S4.R05.D1`--`D3`; printed statement text unchanged.
- res:P6.S4.R05.L10 -- changed (definition only): standing conditions (G) and fullness (W) are now stated in full in `res:P6.S4.R05.D1`--`D3`; printed statement text unchanged.
- res:P6.S4.R05 -- changed (definition only): standing conditions (G) and fullness (W) are now stated in full in `res:P6.S4.R05.D1`--`D3`; printed statement text unchanged.

## STILL OPEN

none

## APPENDIX A REQUESTS

none

## REQUESTS TO OTHER FILES

- `P6_S4_a.tex`, `rem:P6.S4.R03.ledger`~(ii): real data, family data, faces, all standing conditions (G1)--(G7) (including all 5 group laws, 8 family laws, 21 model laws, 11 chain laws, and 7 theta-pair laws), and full Weil representations (W1)--(W3) are now stated in full in `res:P6.S4.R05.D1`, `res:P6.S4.R05.D2`, `res:P6.S4.R05.D3`; `rem:P6.S4.R03.ledger`~(ii) can cite them.
- `P6_S5_a.tex`, `rem:P6S5a.ledgerR05` (line 487): currently cites `\cref{res:P6.S4.R05.ledger}~(iii)` as an open definitional ledger item; that reference can be updated to `\cref{res:P6.S4.R05.D1,res:P6.S4.R05.D2,res:P6.S4.R05.D3}` (the label `res:P6.S4.R05.ledger` is retained on a brief `[Note]` remark so no dangling reference occurs in the interim).
- `P11_S5_d.tex` (line 544): currently writes "As for real data (`\cref{res:P6.S4.R05.ledger}`), the paper has no defining unit for these structures"; real data, family data and faces are now defined in full in `res:P6.S4.R05.D1`--`D3` (the label `res:P6.S4.R05.ledger` is retained on a brief `[Note]` remark so no dangling reference occurs in the interim).

## EDITORS' ITEMS

- Evidence line 192 ("Not repairable here: the laws inside (G), (W2)/(W3) details and the Satake dictionary; no defining unit for real data, family data and faces exists in the paper"): fully applied -- the Satake dictionary was resolved in Pass 1, and all remaining definitions (family data, faces, real data, all clauses of (G1)--(G7), and full Weil representations (W1)--(W3)) are now stated in full in `res:P6.S4.R05.D1`--`D3`.
