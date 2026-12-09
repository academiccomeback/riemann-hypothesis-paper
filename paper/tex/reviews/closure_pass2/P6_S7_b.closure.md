# Closure report: P6_S7_b (closing editor, second closing pass, job P6_S7_b, 2026-12-02)

Ledger remarks before: 2 (`res:P6.S7.R13.Ledger` with items (1) to (3), `res:P6.S7.R15.Ledger` with items (B), (R), (KF), (Lin)). After: 1 (`res:P6.S7.R15.Ledger`, rewritten to the single open input (KF)); `res:P6.S7.R13.Ledger` is deleted. Four lemmas added (`res:P6.S7.R13.L7`, `res:P6.S7.R13.L8`, `res:P6.S7.R15.L1`, `res:P6.S7.R15.L2`); (N12) now defines the local data at a place, the given local tensor and the local square flip; a paragraph "Triples of a square" and a notation paragraph before `res:P6.S7.R15.L1` were added. Audit corrections of FA6_05 (`res:P6.S7.R13.L1`, `L2`, `R13`, `R14.L4`) and CL6_c (`res:P6.S7.R13.L5`) are untouched. Build `P6_S7_b_close`: OK, 36 pages (was 25), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes above 10pt; 98 undefined references, all to labels in `label_index.tsv` (checked by script); all 207 Lean names in the file exist in the declaration index (checked by script).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P6.S7.R13.Ledger | (1) initial term (I4) of the flip: column identity, row identity, local representation of the given stage with z_t = 1 (`T.flipSequence_initial_term` = `FlipStart.flipSequence_start_condition`, about 175) | (4) | new `res:P6.S7.R13.L7` (statement = (I4); four-step proof: chain lifts and column 0, row 0 by the cusp step property, enlargement of idempotent sums by lattice indicators and identification with the given local tensor, assembly); (I4) in the proof of R13 cites it |
| res:P6.S7.R13.Ledger | (2) bound for a translated small-route kernel in Step 2(a) of L6 (`T.small_route_kernel_eq_unit_norm_mul_theta`, `T.exists_routeDatum_translationCombination_goodPlace`, `ZConvIdent.translates_kerSmall_le_theta`) | (4) | new `res:P6.S7.R13.L8` (seesaw identity, route datum with lattice vacua at v_1, translations at v_1 with inclusion-exclusion to the primitive-frame indicator and non-zero degree, assembly) after the new definition "Triples of a square"; Step 2(a) of L6 rewritten (L8 + `res:P4.S7.R18`(a) with N = 0 + height comparison). The classical uniqueness of lattice-fixed vectors in the linear model at a split place is cited (Moeglin-Vigneras-Waldspurger) and said to be proved in the formalization |
| res:P6.S7.R13.Ledger | (3) the local square flip is not defined (`SplitFlip.squareFlip`, `FunObj.flipAt`, `SplitFlip.Grid.flipTensor`) | (4) | definition written in (N12): paragraphs "Local data at a place", "The given local tensor", "The local square flip" (Fourier sum F_{P,n}, operator A, inverse sum, sq = F^{-1} A F, the grid instance fl^{(n)}_{ij,w}); the level used is always the given level J_{ij,w} |
| res:P6.S7.R15.Ledger | (B) basic hypotheses of the unfolding (`T.lastRow_unfolding_basicHypotheses` = `RowBasic.basicAt`, about 22) | (3) | routine sentence with pointers in (d) (Haar by definition, continuity and invariance, entries theta functions, kernels bi-theta via `res:P6.S6.R16`) |
| res:P6.S7.R15.Ledger | (R) left invariance of the innermost integrand (`T.innermostIntegrand_leftPeriodInvariant_largeDepth` = `RowLeftInv.rinv`, about 24) | (4) | new `res:P6.S7.R15.L1`, for every choice (odd j: `res:P6.S6.R32.L8`(a); even j: two Bessel laws (E1), (E2) from the flattening equivariance and a change of variables, and the window lemma) |
| res:P6.S7.R15.Ledger | (Lin) the integrand depends linearly on the product of the data (`T.unfoldedProduct_depends_on_dataProduct`, about 33; `T.definitePeriod_depends_on_productFunction`, about 23) | (4) | new `res:P6.S7.R15.L2` (a) multilinearity of the kernels and injectivity of tensor products of function spaces, (b) Weil operators and absolutely convergent integrals over compact quotients |
| res:P6.S7.R15.Ledger | (KF) the flipped finite tensor is fixed by the level groups (`T.flippedFiniteTensorLatticeFixed_largeDepth` = `RowKFix.kfix`, about 31) | (5) | kept; the Ledger now describes only (KF), with the three-part structure of the formal proof and its entry points |

Counts: written elsewhere 0, classical 0, routine 1, real argument written 5, still open 1 (7 items).

## CHANGED OR ADDED RESULTS

res:P6.S7.R13.L7 -- added: the initial term of the flip (statement (I4) of the proof of R13: column identity, row identity, and the given stage represented by the given local tensor with z_t = 1); first Lean root `GlobalTheory.T.flipSequence_initial_term`.
res:P6.S7.R13.L8 -- added: for a square of a triple, there are z with deg z != 0, Phi in S_o(M', psi, tau_1), a and C_0 with |(z * K_small(Theta'; g, g_1))(u)| <= C_0 |theta'(Phi; a(u), blk(g, g_1))|; first Lean root `GlobalTheory.ZConvIdent.translates_kerSmall_le_theta`.
res:P6.S7.R15.L1 -- added: left invariance of the innermost integrand per^{phi,F} under the row groups R_j, for every choice and every good datum with a Haar volume datum; first Lean root `GlobalTheory.RowLeftInv.rinv_all`.
res:P6.S7.R15.L2 -- added: (a) eventually, a vanishing combination of products of row and down-column theta functions gives a vanishing combination of the product functions of the kernels (ConLin); (b) eventually, per depends linearly on the product function alone (TensAt); first Lean root `GlobalTheory.T.unfoldedProduct_depends_on_dataProduct`.

No printed statement of an existing numbered result was changed. Text changed without changing statements: (N12) (new paragraphs), the paragraph "Triples of a square", Step 2(a) of the proof of `res:P6.S7.R13.L6`, (I4) in the proof of `res:P6.S7.R13`, the notation paragraph before `res:P6.S7.R15.L1`, and part (d) of the proof of `res:P6.S7.R15` ((B) proved routinely, (R) and (Lin) cite the new lemmas, (KF) used as stated).

## STILL OPEN

- res:P6.S7.R15.Ledger; (KF): for k in the level group K_j, the flipped finite tensor sum is unchanged when the down-column entries are moved by k (eventually in the depth). Formal proof in three parts: (i) eventual good position of the lattices of the last row and column, `GlobalTheory.T.lastRowLatticesGoodPosition_large_depth` = `GlobalTheory.RowShape.shapeAt_big` (about 135 declarations; condition `GlobalTheory.RowVal.ShapeAt`); (ii) local invariance of the flipped local tensors with the eigenvalues of the real vectors, `GlobalTheory.T.lastRowInnerVertex_vacua_scaled_localProduct` = `GlobalTheory.RowKFix.local_prod_col` (about 18); (iii) passage to (KF), `GlobalTheory.T.weilRep_pair_fixes_flippedTensorSum` (about 10); assembly `GlobalTheory.RowKFix.kfix` (about 31 in all, beyond (i)).

## APPENDIX A REQUESTS

None. (The one classical fact added, uniqueness of lattice-fixed vectors in the linear model at a split place, is cited to Moeglin-Vigneras-Waldspurger and is proved from scratch in the formalization, `GlobalTheory.T.latticeVacuum_eq_smul_indicator_splitPlace`, which the text says.)

## REQUESTS TO OTHER FILES

- `P16_S15.tex`, line 85: the table row `\cref{res:P6.S7.R13.Ledger}` (P6_S7_b, 3,623) must go, because that remark no longer exists (all three items resolved); line 86 (`res:P6.S7.R15.Ledger`) stays, its open content is now only (KF) (about 31 declarations plus the 135 of `RowShape.shapeAt_big`).
- `label_index.tsv` (not a section file): remove `res:P6.S7.R13.Ledger`; add `res:P6.S7.R13.L7`, `res:P6.S7.R13.L8`, `res:P6.S7.R15.L1`, `res:P6.S7.R15.L2` (all P6_S7_b, lemma). The index also lacks `res:P6.S6.R08.D1` of `P6_S6_a.tex`; this file now cites `res:P6.S6.R08` instead.
- `P6_S6_a.tex`, `res:P6.S6.R10a` and its Ledger (the flipped local datum and the given local tensor named but not defined): the definitions are now written in (N12) of `P6_S7_b.tex` (paragraphs "Local data at a place", "The given local tensor", "The local square flip"); that file can cite them. The description of lift_t(y) used in the proof of `res:P6.S7.R13.L7` (iterated chain lifts) can also be cited there.
- `P6_S6_c.tex`, `res:P6.S6.R19` Ledger item on the FB flattening equivariance: the FB analogues of `res:P6.S6.R18.L1` used in the proof of `res:P6.S7.R15.L1` are short in the formalization (`GlobalTheory.Unf.FB.UnipAct.flatFB_flagN`, proof read; `GlobalTheory.T.jacobiToBesselFlat_intertwines_weilAction`, `GlobalTheory.T.flatSchwartz_targetUnipotent_conj_besselCharacter`, statements read); this file states and uses them in (E1).

## EDITORS' ITEMS

None new in this pass. The editors' items of the first closing pass stand as recorded in `reviews/closure_pass1/P6_S7_b.closure.md` and in the evidence file. Flagged proof `res:P6.S7.R13.L1` (audit FA6_05) was already repaired in the audit repair; no other flagged proofs or unrepaired review findings for this file.
