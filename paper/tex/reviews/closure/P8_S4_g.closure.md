# Closure report, fourth pass (9 Dec 2026): `P8_S4_g` (`P8.S4.R31`, pointwise bounds and Bessel bounds)

Replaces the pass-3 report (`reviews/closure_pass3/P8_S4_g.closure.md`). There was one Ledger remark before this pass and there is one after it. It had 17 entry points: 8 under `(L1)` and 9 under `(L2)`. The remark now holds a single narrowed open item, the four polynomial lifts. Build `P8_S4_g_close4`: OK, 59 pages (49 before), 0 undefined control sequences, 0 multiply defined labels.

Run 2 (same day, report `P8_S4_g.closure.run2.md`) wrote the remaining item, the four polynomial lifts, as `res:P8.S4.R31.L14` to `res:P8.S4.R31.L18`. After run 2 the Ledger remark holds only two inherited items: (I1) `rem:P8.S4.R07.ledger` (L1)-(L4), and (I2) item (3) of `rem:P8.S4.R27.L2.ledger`. Build after run 2: OK, 70 pages, 0 undefined control sequences, 0 multiply defined labels. The tables below list run 1 first, then the rows marked (run 2).

## ITEMS

| Ledger label | item or entry point | kind | action |
| :--- | :--- | :--- | :--- |
| `rem:P8.S4.R31.ledger` | (L1) `GlobalTheory.CptBesselPairing.planeWave_formula` (15) | (6) inherited | Same statement as `Formalism.FourierDecayAlt.P.PBO.pStd_cpt_of_parts`, i.e. the compact-support standard pairing identity of `rem:P8.S4.R07.ledger` (L2). Step 1 of `res:P8.S4.R31.L10`(a) cites it |
| `rem:P8.S4.R31.ledger` | (L1) `Formalism.FourierDecayAlt.P.germ_at_place` (49) | (6) inherited | `rem:P8.S4.R07.ledger` (L4) names it. Cited in `L10`(b) |
| `rem:P8.S4.R31.ledger` | (L1) `Formalism.FourierDecayAlt.P.phi_zero_hermitian_curvature` (482) | (6) inherited | `rem:P8.S4.R07.ledger` (L3) names it. Cited in `L10`(b) |
| `rem:P8.S4.R31.ledger` | (L1) `GlobalTheory.WeightedFormPos.radialModuleForm_of_xiExists` (2) | (1) written elsewhere | Same statement `JC.RadialModuleForm` as `res:P8.S4.R07.L19`(iv). Cited by `\cref` in `L10`(c)(i) |
| `rem:P8.S4.R31.ledger` | (L1) `GlobalTheory.ListDuality.listDuality_cpt` via `PBF.dk_radial` (132) | (6) inherited | Same statement `KB.SizeStdCpt` as `Formalism.FourierDecayAlt.P.size_standard_compact`, which `rem:P8.S4.R07.ledger` (L2) names. Cited in `L10`(c)(iii) |
| `rem:P8.S4.R31.ledger` | (L1) `GlobalTheory.LiftBoundCpt.degLift_of_xiExists` (22) | (6) inherited | Same statement `KB.DegLift` as `Formalism.FourierDecayAlt.P.degree_of_lift_pairing`, which `rem:P8.S4.R07.ledger` (L2) names. Cited in `L10`(c)(iv) |
| `rem:P8.S4.R31.ledger` | (L1) `GlobalTheory.PointwiseBound.extension_at_zero` (6) | (4) real argument | Written in `L10`(c)(ii): the weight factorisation `weight_product_append`, the level weight `levW`, and the top-level vanishing `rrTop_zero`, applied to the inherited pairing function |
| `rem:P8.S4.R31.ledger` | (L1) `GlobalTheory.GivenXi.levelForm_cutoff_tendsto` (7) | (1) written elsewhere, plus (6) | Same statement `KB.FormLimit` as `res:P8.S4.R07.L23`(iii), cited. Its remaining leaf `PBE.sliceQ` is `rem:P8.S4.R07.ledger` (L1) |
| `rem:P8.S4.R31.ledger` | (L2) `GlobalTheory.HatNF.prod_hats_mul_multiplier` (4) | (4) real argument | New `res:P8.S4.R31.L12`(a),(b): the Taylor rule and products of hats past multipliers |
| `rem:P8.S4.R31.ledger` | (L2) `GlobalTheory.T.radialRaisingOperators_pointwiseAdjointPair` (28) | (4) real argument | New `res:P8.S4.R31.L13`(b),(c): $\kappa$ is pointwise adjoint and bounded; $SS_l$ is pointwise adjoint, via functions of $\zeta$, the transfer-matrix formula and localisation |
| `rem:P8.S4.R31.ledger` | (L2) `GlobalTheory.HatNF.hats_mem_nfSpan` (29) | (4) real argument | New `L12`(c),(d): the conjugation rules $\mathrm R_G,\mathrm R_D,\mathrm R_{SS},\mathrm R_{\rm inv}$, each one sentence plus a pointer; closure of the normal-form span; hats from the basic operators by Lagrange interpolation |
| `rem:P8.S4.R31.ledger` | (L2) `GlobalTheory.HatNF.word_mem_nfSpan` (33) | (4) real argument | New `L12`(e): induction on the word, with the start frame, the frame of $w$ and the letter columns. `L13`(a) checks the hypotheses (NF) and comparability |
| `rem:P8.S4.R31.ledger` | (L2) `GlobalTheory.HatNF.MulRelActual.mulRel_actual` (39) | (4) real argument | New `L13`(d): Euler derivative of the multiplier, $\zeta$-jet commutators, and the block argument for the $\nabla$ relation |
| `rem:P8.S4.R31.ledger` | (L2) `GlobalTheory.MirrorToda.polyLift_ahatv` (31) | (5) still open | Kept in the single narrowed Ledger item |
| `rem:P8.S4.R31.ledger` | (L2) `GlobalTheory.HatNF.LiftR.polyLift_rh` (50) | (5) still open | Kept in the single narrowed Ledger item |
| `rem:P8.S4.R31.ledger` | (L2) `GlobalTheory.HatNF.polyLift_ahat` (54) | (5) still open | Kept in the single narrowed Ledger item |
| `rem:P8.S4.R31.ledger` | (L2) `GlobalTheory.HatNF.MirrorLift.lift_regular` (67) | (5) still open | Kept in the single narrowed Ledger item |

| `rem:P8.S4.R31.ledger` | (run 2) `GlobalTheory.MirrorToda.polyLift_ahatv` (31) | (4) real argument | Written in `L15`(ii), `L16` |
| `rem:P8.S4.R31.ledger` | (run 2) `GlobalTheory.HatNF.LiftR.polyLift_rh` (50) | (4), one step (6) | Written in `L17`(a), `L18`(a)-(c); the chain recursion step is inherited from `rem:P8.S4.R27.L2.ledger` (3), item (I2) |
| `rem:P8.S4.R31.ledger` | (run 2) `GlobalTheory.HatNF.polyLift_ahat` (54) | (4) real argument | Written in `L14`, `L15`(i), `L16` |
| `rem:P8.S4.R31.ledger` | (run 2) `GlobalTheory.HatNF.MirrorLift.lift_regular` (67), with `polyLift_rhv` (82) | (4), one step (6) | Written in `L17`(b), `L18`(b),(c); same inherited step |
| `rem:P8.S4.R31.ledger` | (run 2) assembly `GlobalTheory.HatNF.basicLiftAll_zero` (228) | (4) | Step 2 of `L11` rewritten to cite `L16`, `L18`(c) |

## CHANGED OR ADDED RESULTS

- New paragraph "The normal-form algebra", placed before `res:P8.S4.R31.L12`. It defines the level datum relations, the hats, multiplier families, normal-form data and the condition (NF), the bounded monoid $\mathcal B(d)$, the span $\mathcal N_d(T;i,j,n)$, the basic operators, and comparability.
- New `res:P8.S4.R31.L12` (The normal-form algebra), `\Origin{F}`, with `\Lean` line and proof, parts (a) to (e).
- New `res:P8.S4.R31.L13` (Pointwise adjointness and multiplier relations for the actual radial operators), `\Origin{F}`, with `\Lean` line and proof, parts (a) to (d).
- `res:P8.S4.R31.L10`, proof only: the opening sentence now lists the inherited items of `rem:P8.S4.R07.ledger`. Step 1, (b), (c)(i), (iii), (iv) and the truncation limit cite `res:P8.S4.R07.L19`(iv), `res:P8.S4.R07.L23`(iii) or the inherited items. (c)(ii), the extension at 0, is written out. The closing sentence is changed.
- `res:P8.S4.R31.L11`, proof only: Step 1 now uses `L12` and `L13`. The duplicated definitions of $\mathcal B(d)$ and $\mathcal N_d$ are replaced by references, and the citation of the normal form is corrected to `res:P8.S4.R27.L18`(ii). Step 2 points to the narrowed Ledger item.
- In the proofs of (D) and (E) of `res:P8.S4.R31`, the sentences that sent the reader to Ledger items (L1) and (L2) now refer to `L12`, `L13`, `rem:P8.S4.R07.ledger`, or the single open item.
- `rem:P8.S4.R31.ledger` is rewritten as one narrowed item. The label is kept.

- (run 2) New `res:P8.S4.R31.L14` (Bessel transform and differential operators; criterion for a polynomial lift), added.
- (run 2) New `res:P8.S4.R31.L15` (Toda operators on the big cell = radial hats), added.
- (run 2) New `res:P8.S4.R31.L16` (polynomial lifts of $\widehat A(y)$, $\widehat A^\vee(y)$; order and degree $\le r$), added.
- (run 2) New `res:P8.S4.R31.L17` (leading coefficients of conjugated Capelli operators), added.
- (run 2) New `res:P8.S4.R31.L18` (radial identity for $\bar D^r\mathrm{rh}(y)$, radial actions, lifts of $\mathrm{rh}(y)$, $\mathrm{rh}^\vee(y)$), added.
- (run 2) New paragraph "Polynomial lifts of the basic operators" before `L14` (definitions).
- (run 2) `res:P8.S4.R31.L11`, proof only: Step 2 rewritten.
- (run 2) `res:P8.S4.R31`, proof only: three sentences that referred to the open item rewritten.
- (run 2) `rem:P8.S4.R31.ledger` rewritten again: inherited items only.

## STILL OPEN

After run 2: none in this file. The item that run 1 left open (below) was written in run 2 as `L14` to `L18`.

Run 1 had left:

- The polynomial lifts of the basic operators (Step 2 of `res:P8.S4.R31.L11`). Entry point `GlobalTheory.HatNF.basicLiftAll_zero` (228). It assembles four lifts:
  - `GlobalTheory.MirrorToda.polyLift_ahatv` (31)
  - `GlobalTheory.HatNF.LiftR.polyLift_rh` (50)
  - `GlobalTheory.HatNF.polyLift_ahat` (54)
  - `GlobalTheory.HatNF.MirrorLift.lift_regular` (67)

  Writing them needs the quantum-minor differential operators on $G$ (`MinorPoly.minor_polyOp`) and the radial picture of Bessel transforms (`cell_radial`, `jf_aav`). That is a block of about 200 declarations, beyond this pass.

## INHERITED

- `rem:P8.S4.R07.ledger` (L1): the quantitative slice bound `PBE.sliceQ`, under `res:P8.S4.R07.L23`(iii), which `L10`(c) uses.
- `rem:P8.S4.R07.ledger` (L2): the compact-support standard pairing identity (`planeWave_formula` = `pStd_cpt_of_parts`), the size inequality (`listDuality_cpt` = `size_standard_compact`) and the degree of the lift pairing (`degLift_of_xiExists` = `degree_of_lift_pairing`).
- `rem:P8.S4.R07.ledger` (L3): `phi_zero_hermitian_curvature`.
- `rem:P8.S4.R07.ledger` (L4): `germ_at_place`.

- (run 2) `rem:P8.S4.R31.ledger` (I2): upstream `rem:P8.S4.R27.L2.ledger`, item (3) (Capelli descent identity, Lean `qx_chainAllBoth`, used through `P.chain_recursion_all_levels` in `L18`(b)). The label is missing from `label_index.tsv`, so it is named in `\texttt`.

## APPENDIX A REQUESTS

None.

## REQUESTS TO OTHER FILES

- `P8_S4_f.tex` (`rem:P8.S4.R07.ledger`, item (L2)): it would help to state there that three statements are covered by the item: `KB.SizeStdCpt` (`size_standard_compact`), `KB.DegLift` (`degree_of_lift_pairing`), and the compact-support standard pairing identity (`pStd_cpt_of_parts`, `pStdC_of`). `P8_S4_g` inherits exactly these three statements, through the copies `listDuality_cpt`, `degLift_of_xiExists` and `planeWave_formula`.
- `P16_S15.tex` (Appendix D table): the cone size given for `rem:P8.S4.R31.ledger` (3,421) should be recomputed for the narrowed item (entry `GlobalTheory.HatNF.basicLiftAll_zero`).

- (run 2) `P8_S4_d.tex`, `rem:P8.S4.R27.L2.ledger` (3): `res:P8.S4.R31.L18`(b) uses the same declaration (`P.chain_recursion_all_levels` = `qx_chainAllBoth.1`, `Q.ChainAll`). A numbered radial-space form of the descent identity would let `L18`(b) cite it by `\cref`.
- (run 2) `P8_S4_f.tex`: `res:P8.S4.R07.L19`(iv) (`JCx2.rma_main`) and `res:P8.S4.R07.L21`(ii) (`P.lift_capelli_operators`) call `P.chain_recursion_all_levels` directly. They rest on the same open item (3) of `rem:P8.S4.R27.L2.ledger`, which `rem:P8.S4.R07.ledger` does not list.
- (run 2) `P16_S15.tex` (Appendix D): this supersedes the run-1 request. `rem:P8.S4.R31.ledger` is now inherited only (`rem:P8.S4.R07.ledger` (L1)-(L4), `rem:P8.S4.R27.L2.ledger` (3)).
- (run 2) `reviews/label_index.tsv`: add `res:P8.S4.R31.L12`-`L18` and `rem:P8.S4.R27.L2.ledger`.

## EDITORS' ITEMS

- `L12` and `L13` are placed between `L10` and `L11` because `L11` uses them. The result numbering stays in label order (`L10`, `L12`, `L13`, `L11`), since existing labels were kept.
- The definitions paragraph before `L12` repeats the level-datum relations of `res:P8.S4.R07.L20` and the normal-form relations of `res:P8.S4.R27.L18`(ii), so that the abstract lemma is self-contained. An editor may prefer to cite those results instead.
- Two facts used in `L13`(a),(c) are INFERRED from `res:P8.S4.R21.L7` and the formalization, not re-read in the paper: the components of a type are pairwise distinct, and the values $x_\rho(Y_0)$ separate types for some real $Y_0$.
- The localisation step of `L13`(c) Step 3 (`zeta_vanish`) is written at research-paper level. The topology of the quotient by the double cosets is summarised in one clause.
- (run 2) `L14`-`L18` are placed between `L13` and `L11`. The invariance of the Toda operators under $g\mapsto sgs'$ is given in one sentence with a citation of the proof of `res:P8.S4.R27.L20`(i) (`operators_commute_translations'`, `rho_AA`, shared declarations). In `L18`(a),(b), `P5.QQi L st 0 y 0 0` is replaced by $c_{\rm st}(y)$ (equal for real $y$). The constants in rules (L) and (T) of `L15` were checked by hand.
- (run 2) Two raw U+2014 characters in the proof of `L3` were replaced by `---`.
