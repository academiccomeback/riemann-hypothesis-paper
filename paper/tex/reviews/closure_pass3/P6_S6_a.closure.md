# Closure report: P6_S6_a (third closing pass, 2026-12-06)

Ledger remarks before: 1 (`rem:P6.S6.R08.ledger`, covering three groups of definitions). Ledger remarks after: 0. All three groups are now completely resolved: two objects (`FamIn` and `NTypes.e0`) are cited from existing definitions elsewhere in the paper (`res:P14.S2.R30ba.D1`~(a) and `res:P11.S5.R07.D1`~(b)), and the remaining structures and predicates are unfolded field-by-field in five new definitions `res:P6.S6.R08.D2` to `res:P6.S6.R08.D6`. Because `rem:P6.S6.R08.ledger` is cited by four other section files (`P6_S4_a.tex`, `P6_S6_b.tex`, `P6_S7_c.tex`, `P6_S9_c.tex`), the label `rem:P6.S6.R08.ledger` is kept on a one-sentence non-Ledger `[Note]` remark pointing to those definitions. Build `P6_S6_a_close3`: OK, 59 pages (was 41, +18 pages), 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character` warnings, 7 overfull boxes > 10pt (max 40pt, all pre-existing; 0 in added definitions), 0 dangling `\cref`s (60/60 verified), 241/241 added `\Lean` names verified in the Lean index, pure ASCII and LF line endings preserved.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P6.S6.R08.ledger | (1) family datum (`Formalism.L2.DIV.FamIn`) | (1) | cited `res:P14.S2.R30ba.D1`~(a) (exact field-for-field match) in `res:P6.S6.R08`~(a) (H5) and `res:P6.S6.R08.D2`~(a) |
| rem:P6.S6.R08.ledger | (1) real datum, level-character datum, face, and sum-choice coefficient tie (`RealDat`, `LevCh`, `Face`, `SumChoice`, `Bridge.FamTie`) | (4) | defined field-by-field in `res:P6.S6.R08.D2`~(a)–(d) |
| rem:P6.S6.R08.ledger | (2) level-character laws (`LevCh.Is`) and five core law groups (`GlobalTheory.Hk3.Core`: `IsGrp`, `IsFam`, `IsModels`, `IsChain`, `IsThP`) | (4) | defined clause-by-clause (19 + 52 clauses) in `res:P6.S6.R08.D2`~(e)–(j) |
| rem:P6.S6.R08.ledger | (2) good idempotent `e_0` of the type record in (H11) (`Formalism.BasicNotions.NTypes.e0`) | (1) | cited `res:P11.S5.R07.D1`~(b) (exact match) in `res:P6.S6.R08`~(a) (H11) and `res:P6.S6.R08.D2`~(f) (G4) |
| rem:P6.S6.R08.ledger | (2) real-place oscillator condition in (H14), (H15) (`Formalism.IndefR.WeilFull.RealAtO`) | (4) | defined in full in `res:P6.S6.R08.D3` |
| rem:P6.S6.R08.ledger | (3) odd vacua of a normal datum (`Formalism.MainNotions.StandardLatticesGL3.oddE0`) | (4) | defined in full in `res:P6.S6.R08.D4` |
| rem:P6.S6.R08.ledger | (3) local unfolding model (`unfTerm`, `unfSupport`, `FlatIntegrable`, `Tflip`, `aaScalar`, `SplitFlip`, `RootEx`, `StepData`) | (4) | defined in full in `res:P6.S6.R08.D5` (and integer-division exponent `\floor{r(b)r'(b)/4}` fixed in `res:P6.S6.R10a`~(d)) |
| rem:P6.S6.R08.ledger | (3) square constants and matched pairs (`IsSquareConst`, `IsMatched`, `SquareConv`, `RealMatch.Over`) | (4) | defined in full in `res:P6.S6.R08.D6` |

## CHANGED OR ADDED RESULTS

res:P6.S6.R08.D2 -- added: family data, level-character data, level environments, faces, auxiliary structures, real data (all 17 + 7 + 56 components), bridge family tie, sum-choice coefficient condition, and all six core law groups (`LevCh.Is` and `IsGrp`, `IsFam`, `IsModels`, `IsChain`, `IsThP`); first Lean root `GlobalTheory.Hk3.Core`.
res:P6.S6.R08.D3 -- added: the real-place oscillator condition for full Weil representations (`quadOp`, `halfTrJ`, `PairSetup`, `HasInfExp`, `LineAtExists` guard); first Lean root `Formalism.IndefR.WeilFull.RealAtO`.
res:P6.S6.R08.D4 -- added: odd vacua of a normal datum (torus theta space, `normSq`, `nrm1Sq`, `Iop`, orthonormal and `p`-local bases, and all five conjuncts of `oddE0`); first Lean root `Formalism.MainNotions.StandardLatticesGL3.oddE0`.
res:P6.S6.R08.D5 -- added: the local unfolding model (local grids, `pathAct`, `squareFlip`, `fourierSum`, `invFourierSum`, `phiA`, root-exchange subgroups, `flatTensor`, `FlatIntegrable`, `unfTerm`, `unfSupport`, type data, `givenDatum`, `givenLevel`, `Tflip`, `aaScalar`); first Lean root `GlobalTheory.FunObj.unfTerm`.
res:P6.S6.R08.D6 -- added: real match over a real datum, square routes and kernels, translates, local flip, matched pairs, square convergence and square constants; first Lean root `GlobalTheory.FunObj.IsSquareConst`.
res:P6.S6.R08 -- changed: updated cross-references in (a) ((H5) -> `res:P6.S6.R08.D2` and `res:P14.S2.R30ba.D1`~(a); (H11) -> `res:P11.S5.R07.D1`~(b); fullness (iii) -> `res:P6.S6.R08.D3`) and in (b) (added pointers to `res:P6.S6.R08.D5`, `res:P6.S6.R08.D2`~(d) and `res:P6.S6.R08.D6`); mathematical statement unchanged.
res:P6.S6.R08.D1 -- changed: updated cross-reference in (f) for odd vacua from `rem:P6.S6.R08.ledger` to `res:P6.S6.R08.D4`; mathematical statement unchanged.
res:P6.S6.R10a.D1 -- changed: added pointer in (h) to `res:P6.S6.R08.D2`~(d) for the sum-choice coefficient tie; mathematical statement unchanged.
res:P6.S6.R10a -- changed: in (d) corrected the exponent in `p_w` of `aa(w)` from `r(b)r'(b)/4` to `\floor{r(b)r'(b)/4}` to match Lean `Nat.div` in `GlobalTheory.FunObj.aaScalar`, and added pointer to `res:P6.S6.R08.D5`~(e).
rem:P6.S6.R08.ledger -- changed: converted from `[Ledger]` to a one-sentence `[Note]` remark retaining `\label{rem:P6.S6.R08.ledger}` (cited by four external files) and pointing to `res:P14.S2.R30ba.D1`~(a), `res:P11.S5.R07.D1`~(b) and `res:P6.S6.R08.D2` to `res:P6.S6.R08.D6`.
rem:P6.S6.R10a.ledger -- changed: updated pointers from `rem:P6.S6.R08.ledger` to `res:P6.S6.R08.D2`~(d) and `res:P6.S6.R08.D5`.

## STILL OPEN

none

## APPENDIX A REQUESTS

none

## REQUESTS TO OTHER FILES

- `P6_S4_a.tex` (line 278, `rem:P6.S4.R03.ledger`~(ii)): references `rem:P6.S6.R08.ledger` (still valid via the retained `[Note]` label); may now cite `res:P14.S2.R30ba.D1`~(a) and `res:P6.S6.R08.D2` directly for family data, real data, level-character data, faces and core laws.
- `P6_S5_a.tex` (`rem:P6S5a.ledgerR05`): may now cite `res:P14.S2.R30ba.D1`~(a) and `res:P6.S6.R08.D2` directly for realisation data and core laws.
- `P6_S6_b.tex` (line 1215): references `rem:P6.S6.R08.ledger` (still valid); may now cite `res:P6.S6.R08.D2` to `res:P6.S6.R08.D6` directly.
- `P6_S7_c.tex` (line 173): references `rem:P6.S6.R08.ledger` (still valid); may now cite `res:P6.S6.R08.D5` directly for the local unfolding model and `aa(w)`.
- `P6_S9_c.tex` (line 222): references `rem:P6.S6.R08.ledger` (still valid); may now cite `res:P6.S6.R08.D2`~(f)–(i) directly for the group, model and chain laws.

## EDITORS' ITEMS

none
