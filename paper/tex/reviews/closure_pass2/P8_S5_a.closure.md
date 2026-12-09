# Closure report: P8_S5_a (unit P8.S5.R03, "Rows input and density input")

File: `E:/Riemann Hypothesis/paper/tex/sections/P8_S5_a.tex`. Build `P8_S5_a_close`: OK, 28 pages (was 25 in Pass 1), 0 undefined control sequences, 0 multiply defined labels, 3 overfull boxes > 10pt (max 17pt); 41 undefined references (all to labels of other files listed in `label_index.tsv`). Ledger remarks: 1 before, 1 after (narrowed from `(C2)`--`(C8)` to `(C4)`--`(C6)` and `(C8)`).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P8.S5.R03.Ledger | (C2) Unramified places and restrictedness of $\theta(\gamma)$ | (4) real argument | Written as Lemma `res:P8.S5.R03.L11` (`locUnram_holds` unconditional via `good_cofinite` and `orb_int`; `thRestricted_holds_of` conditional on `(C8)` via `tupZ_restr` and `thRestricted_of`) |
| res:P8.S5.R03.Ledger | (C3) Equal kinds of scalar partners | (4) real argument | Written as Lemma `res:P8.S5.R03.L12` (`scalKind_of` via `PI.ScalarPairDr.W.core` and `ScalKindPf.zeta_core`: isomorphism $\Theta\xrightarrow\sim H_2$, scalar transfer, and Cramer's rule) |
| res:P8.S5.R03.Ledger | (C4) Coefficient product formula | (5) still open | Kept in Ledger with intermediate chain (`coefProd_of_steps` $\to$ `coefProd_of`, `phase_well_defined`, `phaseAtRep_of` + `PhaseLocG` + `psi_product_e`, `volProd_of` + `volIdxProd_of_prodE`) |
| res:P8.S5.R03.Ledger | (C5) Partner counts | (5) still open | Kept in Ledger with intermediate chain (`partnerCount_holds` $\to$ `PCount.partnerCount_ctx` $\to$ `ExistP`, `SumFrP`, `FrGlobP`, `IntGenP`, `TauOneReduction`, `partnerCount_holds_all`) |
| res:P8.S5.R03.Ledger | (C6) Fibre counts | (5) still open | Kept in Ledger with intermediate chain (`fiberCount_of_rest` $\to$ `fiberCount_of` $\to$ `Exist`, `FibSum`, `DensTh` via `GaPlusTh_holds`) |
| res:P8.S5.R03.Ledger | (C7) Existence of local classes $\theta_v(\gamma)$ | (4) real argument | Written as Lemma `res:P8.S5.R03.L13` (`thSome_holds` conditional on `(C8)` via `PI.CntNotIntW.integral_on_pairs_holds` and `ThSomePf.detL`/`detG`) |
| res:P8.S5.R03.Ledger | (C8) Normal representatives (`NormRepExists`) | (5) still open | Kept in Ledger with intermediate chain (`CutLeavesDeep_outright` $\to$ `cutLeavesDeep_of_betaInt` $\to$ `countAt_holds`, `unimodAt_holds`, `stabApprox`, `fStarC_of_int`, `betaInt_holds`) |

Counts (Pass 2): 7 sub-items in `(C2)`--`(C8)`; written elsewhere (1): 0; classical (2): 0; routine (3): 0; real argument written (4): 3 (`res:P8.S5.R03.L11`--`L13`); still open (5): 4 (`(C4)`, `(C5)`, `(C6)`, `(C8)`).

## CHANGED OR ADDED RESULTS

- `res:P8.S5.R03.L11` — added: unramified places (`LocUnram`, unconditional) and restrictedness of $\theta(\gamma)$ (`ThRestricted`, conditional on `(C8)`) (Lean roots `Formalism.L2.SG.Pf.locUnram_holds`, `Formalism.L2.SG.Pf.thRestricted_holds_of`).
- `res:P8.S5.R03.L12` — added: equal kinds of scalar partners (`ScalKind`) (Lean root `Formalism.L2.SG.Pf.scalKind_of`).
- `res:P8.S5.R03.L13` — added: local integrality and existence of local classes $\theta_v(\gamma)\ne\varnothing$ (`ThSome`, conditional on `(C8)`) (Lean root `Formalism.L2.SG.Pf.thSome_holds`).
- `res:P8.S5.R03.L6` — statement unchanged; cut-datum proof now cites `res:P8.S5.R03.L11`--`L13` for `(C2)`, `(C3)`, `(C7)`.

## STILL OPEN

- `res:P8.S5.R03.Ledger` (`(C4)`, `(C5)`, `(C6)`, `(C8)`): Lean entry points `Formalism.L2.SG.Pf.Coef.cutAt_of_deep` (~2,531 dominated declarations), assembling `Formalism.L2.SG.Closed.CutLeavesDeep_outright` (1,142; `FrameGlobalPatching` 652), `PCount.partnerCount_holds_all` (1,419; `LsDatumA.localCount_of_module` 202), `ZsVolAsm.volIdxProd_of_prodE` (67), `SplitCoefficientComponents.GaPlusTh_holds` (112), `Coef.PhaseLocG`, `FCount.FibSum`, `PCount.{ExistP,SumFrP,FrGlobP,IntGenP,TauOneReduction}`, and `PairVal.NormRepExists`.

## APPENDIX A REQUESTS

Carried forward from Pass 1 (no new requests):
1. **Jordan splitting of hermitian lattices over unramified or split quadratic algebras** (R. Jacobowitz, "Hermitian forms over local fields", Amer. J. Math. 84 (1962); elementary divisor theorem in the split case). Used in Step 2 of `res:P8.S5.R03.L2`; formalized as `Formalism.L2.SG.Pf.Cnt.jordan_decomposition_holds`.
2. **Sylvester's law of inertia for hermitian forms** (S. Lang, "Algebra", Chapter XV). Used in `res:P8.S5.R03.L8` and Step 4 of `res:P8.S5.R03.L9`; formalized as `PI.CntNotPosW.card_le_of_negFamily`.
3. **Finiteness of lattice vectors of given norm in a totally definite subspace** (J. W. S. Cassels, "Rational Quadratic Forms"). Used in Step 4 of `res:P8.S5.R03.L9`; formalized as `PI.TermsAtPtFiniteW.shortFin_holds`.

## REQUESTS TO OTHER FILES

- Carried forward from Pass 1: `P14_S4_g.tex`, `res:P14.S4.D01b` clause (4) (`split_row_iso`).

## EDITORS' ITEMS

- Carried forward from Pass 1 (no new editors' items).
