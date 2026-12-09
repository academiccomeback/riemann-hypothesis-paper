# Referee report 4 (9 Dec 2026): `P8_S4_f` (`P8.S4.R07`, the archimedean carrier)

Independent referee (Claude); I did not write this file. Build after the changes: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P8_S4_f.tex" --name P8_S4_f_ref4` -> OK, 77 pages, 0 undefined control sequences, 0 multiply defined labels (79 undefined references to other files, expected). Every `\cref` label of the file is in the file or in `label_index.tsv`; every `\LeanRef`, `\texttt` and `\Lean` name resolves in `analysis/index/decls.sqlite`; CRLF line ends kept. Lean evidence (pasted from the lookup tools) is in section "REFEREE 4" of `P8_S4_f.evidence.md`. Scratch: `E:/Riemann Hypothesis/paper/tex/build/scratch_referee4_P8_S4_f/`.

## STATEMENT AUDIT

Verdicts before repair (14 results with statements; `L17` and `L6.owner` were listed proof-only).

| id | first Lean root | verdict before repair | what differed | fix applied |
| :--- | :--- | :--- | :--- | :--- |
| `res:P8.S4.R07.L26` | `Formalism.FourierDecayAlt.P.levels_of_built_setting` | WRONG | the root `JCT.LevelsActualBuilt` quantifies only over finite-dimensional `Wp x, Wq x`, and the proof needs it (`Q.ActualOpsExist`, `Q.LevelStartActual`, and the printed `res:P8.S4.R27.L18` all assume it); the print omitted it. The rest (stronger form: only `IsBuilt`, `1 ≤ l`, `l+2 ≤ k`, the node clause of `GridsOK`, the cut clause, with `Cc := 0`) is correct | finite-dimensionality added to the hypotheses; the proof of (ii) says where it is used |
| `res:P8.S4.R07.L5` | `Formalism.FourierDecayAlt.P.jct_parts_loc_cpt` | WRONG | hypotheses "the level and slice statements" (`JCT.LevelsActual`, `JCT.SlicesCC` in `JCT.BuiltInputs`) were defined nowhere in the paper (ill-defined); model-place conditions and tensor property were forward references without pointer | both statements spelled out (level statement = conclusions (i)--(iii) of `L26` at every place and level; slice statement = `SlicesCC` in the notation of `L19`(ii)); pointers to `L7` and to the proof of (P8) added |
| `res:P8.S4.R07.L8` | `Formalism.L2.SG.Pf.CarrierXAll.carrierXSideP_of_leaves` | DEVIATION | `RealObj.BuiltFromX`/`IsTransp` rendered qualitatively ("transported", "torus-scaled frame vectors"); everything else (constants, quantifier order, `CarrierDataBound` fields, energy) EXACT | transport clause replaced by the formulas of `IsTransp` and `BuiltFromX` (`Q⁻¹Q = 1 = QQ⁻¹`, `Q*JQ = H_{k,r}`, `Q e_a = c_a rv_v(e_a)`, `Q e_a* = c̄_a⁻¹ rv_v(f_a)`, `c_a = (-ig/2π)^{r_S-a}`, `z = Q⁻¹rv_v(z_u)`, `π(m) = e_P⁻¹ π_{u,v}(M_u(QmQ⁻¹)) e_P`, the two measures) |
| `res:P8.S4.R07.L7` | `Formalism.FourierDecayAlt.P.RealInputsCompactSupport.real_inputs_closed_compact_support_of` | EXACT | -- (Lean hypotheses not printed are theorems of this file: `L16`, `L19`, `L26`) | none |
| `res:P8.S4.R07.L19` | `Formalism.FourierDecayAlt.P.radial_measure_is_haar` | EXACT | -- | none |
| `res:P8.S4.R07.L20` | `Formalism.FourierDecayAlt.P.word_recursion` | EXACT | -- | none |
| `res:P8.S4.R07.L21` | `Formalism.FourierDecayAlt.P.top_lift_exists` | EXACT | -- (`C_b = 11` is the witness of `TopLiftExists3`) | none |
| `res:P8.S4.R07.L22` | `Formalism.FourierDecayAlt.P.top_ratio` | EXACT | (iv) printed conditionally on (L3) although `degree_top` is unconditional in Lean: a weaker, honest form | none |
| `res:P8.S4.R07.L16` | `Formalism.FourierDecayAlt.P.top_positive_semidefinite` | EXACT | printed for built data, Lean for general data (special case) | none |
| `res:P8.S4.R07.L18` | `Formalism.FourierDecayAlt.P.limit_of_module_forms` | EXACT | -- | none |
| `res:P8.S4.R07.L23` | `Formalism.FourierDecayAlt.P.limit_of_module_forms` | NOT CHECKED (in part) | (iii) EXACT against `KB.FormLimit`; the roots of (i), (ii) not unfolded in this run | none |
| `res:P8.S4.R07.L24` | `Formalism.FourierDecayAlt.P.positivity_bound` | NOT CHECKED (in part) | (i) EXACT (`PBASM.PosB`), (ii) conditional form of `PBASM.IntB`, (iii)(b) EXACT (`PBO.DecayUnif`); (iii)(a) and (iv) not unfolded | none |
| `res:P8.S4.R07.L25` | `Formalism.L2.SG.Pf.CarrierXAll.energy_compact_test_bound` | NOT CHECKED (in part) | (iii) EXACT; (i), (ii) not unfolded | none |
| `res:P8.S4.R07.L3` | `Formalism.L2.SG.SpectralTiesReal.CarrierFull` | NOT CHECKED (in part) | the clauses changed since 2 Dec are correct (`CarrierFull` has no `u ≠ u'`; `BaseFromX` has `i0 v = i0' v` and arbitrary `Qm, Qim`; `IntNX` uses `locOf.localVolumeArchimedean := ∏' v : OrdX X, localVolumeUnit X ψ v.1`, i.e. a product over ordinary finite places); (a)--(e), (C4) not re-unfolded | none |

Statement faults found outside the statement audit (proved against the Lean, recorded):
- `res:P8.S4.R07.L17`(iii) (listed proof-only): `PBL.TopLocB` requires `KB.CptCoef` (smooth on `G_{k,r}`, bounded support, `ε ≤ G` on the support); the print said "compactly supported away from `{G=0}`" (admits support in `{G<0}`, drops smoothness) and gave `f_v` itself as an example. Corrected to the exact class.
- `res:P8.S4.R07.L1`(d) (not listed): `C.HidaSetting.gramLoc` is `√(nLoc p) * √(nLoc q) * RR`; the print had `\sqrt{n_v(p)n_v(q)}`, which differs when both are negative. Corrected; the same in the proof of `L5` (P8) (`JCT.VtTensor`).

## PROOF REVIEW

| id | verdict | severity | the issue with the Lean evidence | the fix |
| :--- | :--- | :--- | :--- | :--- |
| `res:P8.S4.R07.L24` | OPEN (was presented as complete) | blocker (i) | the proof of (i) never showed that the slices at proper local points of the word transforms of a compactly supported coefficient are again admissible coefficients; Lean does it by `slice_compact_support_coefficient` (`KB.SliceCpt`), whose proof `PBE.slice_pos_cpt` (220 lines) applies `JCTx6.Pos.posCore`, the slice-regularity core of Ledger (L6) (`rhx users posCore`: `slices_finite_regularity_built`, `PBE.slice_pos_cpt`). "Proved unconditionally from Theorem P" was false; also cited a nonexistent "`K_i` of `L19`(iv)" | proof of (i) rewritten: Step 1 (level data by the argument of `L26`, cut words by `PBCut.cutInside_of_built`, `PBD.cutWord_of_adm`, positivity by `L16`(ii), sesquilinearity by `L19`(ii)); Step 2 (slices: level 0 proved, levels ≥ 1 declared open, Ledger (L6)); Step 3 (Gram argument written out, top level including the empty word); Step 4 (pull-back and diagonal congruence). Proof of `L6` and the Ledger (preamble, (L4), (L6)) updated |
| `res:P8.S4.R07.L26` | REPAIRED | major | the proof applied `res:P8.S4.R27.L18` (finite-dimensional spaces) without that hypothesis being available | hypothesis added to the statement (see audit); otherwise the proof is complete: (i) level transport, (ii) normal form + start, (S1)--(S4) checked field by field against `Fr.IsLevelStart`, RTT argument for the `Q_21` commutation correct, Haar measure; (iii) inequalities redone |
| `res:P8.S4.R07.L5` | REPAIRED | major | proof of (P8) misstated the tensor property (`\sqrt{n n}` instead of `√n·√n`, `JCT.VtTensor`); otherwise each of (P1)--(P6), (P8) is argued on the page, (P3) covolume computation and (P5) choice of `π` checked | formula corrected |
| `res:P8.S4.R07.L17` | REPAIRED | major | (iii) stated for a wrong class of test functions (see audit); the proof (interpolation over `K` grid letters, ratio bound, Gram convexity; constant `|c|²Λ²C_0^K = (|t|λ^top)^{2K}` redone) is sound for the Lean class | statement corrected |
| `rem:P8.S4.R07.L6.owner` (proof of `L6`) | OPEN (honest, Ledger (L1)--(L4), now also (L6)) | -- | Step 2 claimed (P1) for the truncations "unconditionally"; it rests on F4 | Step 2 now says "modulo the compact-support slice regularity of item (L6)"; open leaves listed as (L1)--(L4) and (L6) |
| `res:P8.S4.R07.L23` | OPEN (honest, Ledger (L1)) | -- | (i) Step 1 (orbital majorant, dominated convergence) written out; (ii)--(iii) below the top rest on (L1), as printed | none |
| `res:P8.S4.R07.L18` | OPEN (honest, Ledger (L1)) | -- | (i) is `L23`(iii); (ii) `L21`(iii); (iii) `L25`(iii) | none |
| `res:P8.S4.R07.L8` | OPEN (honest, Ledger (L9)) | -- | constants and numerical Step 1 redone (`C_q`, `8400Q`, `48120Q`, `A_0 ≤ h/2`, `L_x ≥ 1/2`); Steps 2--3 are (L9) | statement made precise (audit) |
| `res:P8.S4.R07.L19` | SOUND | minor | (iv) is an assembly of five stated ingredients with pointers (`radial_beta_pos`, `bessel_function_finite_class`, `module_regularity`, `bessel_module`, `radial_module_action`); each ingredient is stated on the page, the disintegration and intertwining steps are standard | none |
| `res:P8.S4.R07.L20` | SOUND | -- | degree bookkeeping of (iii)(a)--(c) redone | none |
| `res:P8.S4.R07.L21` | SOUND | -- | -- | none |
| `res:P8.S4.R07.L22` | SOUND | -- | inequality chain of (i) redone; Kloosterman density induction written out | none |
| `res:P8.S4.R07.L25` | SOUND | -- | `e_1`, exponent sums, `Γ_lev(0)` cancellation, `A_num^f = κ_N rd^{fe_1} g^{f(r_S+1)(2r_S+3)}` redone | none |
| `res:P8.S4.R07.L16` | SOUND | minor | (iii) "commuting the reversed word operator across the pairing" is brief (`Dx1.LZ.levelZero_of`, 52 dominated declarations: `residue_operator_at_first` (24, the reduction of the level operator of a good word to its `(e_1,e_1)` entry), `z0_QQlev`, `foldT_rev` and small bookkeeping lemmas `RRop_cons`, `TTop_*`); the printed sentence names these two steps, which is acceptable at the paper's level of detail | none |
| `res:P8.S4.R07.L7` | SOUND | -- | assembly; constants paragraph consistent with `jct_isBuiltPlace_mono` and `L26` (`c_1 = 0`) | none |
| `res:P8.S4.R07.L3` | (definition, no proof) | -- | -- | -- |

Outlines presented as proofs: none found (the long open proofs, `L6` and `L8`, declare their open steps).

## LEDGER REMARKS

One remark, `rem:P8.S4.R07.ledger`, at the end of the section; no inherited items (no item cites a Ledger label of another file; checked).
- Items (L1), (L2), (L3), (L4), (L9): still open; each says what remains and names the entry points. The dominated counts are correct; five cone figures were wrong and are corrected (recomputed by transitive closure of direct project dependencies, a method that reproduces the remark's other figures): `PBE.sliceQ` about 1,600 (was 4,800), `phi_zero_hermitian_curvature` about 3,000 (was 9,400), `kernel_continuity_built` about 7,400 (was 5,500), `germ_at_place` about 6,000 (was 7,500), `GermRateSplit.top_core` about 4,700 (was 7,400).
- Item (L6): extended by the compact-support case found in F4 (entry point `Formalism.FourierDecayAlt.P.slice_compact_support_coefficient`, 2 dominated declarations, cone about 1,760, through `PBE.slice_pos_cpt` with the same `JCTx6.Pos.posCore`, `JCTx6.Let.lettersDD`, `JCTx6.Int.intG`). The preamble and item (L4) no longer list local positivity for compactly supported families as fully proved.
- Restored: no remark was removed by an editor whose item is not on the page; the fourth pass's removal of "level data of built settings" from (L6) is justified (`res:P8.S4.R07.L26` proves it on the page, now with the finite-dimensionality hypothesis).
- The open step of `L24`(i) is recorded as part of item (L6) of the single Ledger remark (with an explicit pointer in the proof), not as a second remark, to keep one Ledger per section as in the rest of the file.

## CHANGED BY THE REFEREE

res:P8.S4.R07.L26
res:P8.S4.R07.L5
res:P8.S4.R07.L8
res:P8.S4.R07.L17
res:P8.S4.R07.L1

(Proofs changed: `res:P8.S4.R07.L24` (i), `res:P8.S4.R07.L26` (ii), `res:P8.S4.R07.L5` (P8), proof of `res:P8.S4.R07.L6` (Step 2); remark `rem:P8.S4.R07.ledger`.)

## REQUESTS TO OTHER FILES

- `label_index.tsv` (editors): `res:P8.S4.R07.L26` should be indexed (file `P8_S4_f`, lemma, "Level data along the towers of a built setting"), as the fourth pass already asked.
- `P8_S4_d.tex`, `res:P8.S4.R27.L18`: the start relations used by `res:P8.S4.R07.L26` (`Q.ActualStart`) are only in Step 1 of that proof; adding them to the statement would let `L26` cite a statement (repeating the fourth pass's request).
- Any file citing `res:P8.S4.R07.L24`(i) or the proof of `res:P8.S4.R07.L6` for "(P1) unconditionally": it now rests on Ledger item (L6) of this file (only `P16_S13_a.tex` lists `L24`, in a table).
- `P8_S4_f.tex` line 220 (proof of `res:P8.S4.R07.L4`, not in this assignment): a non-ASCII section sign in "Neukirch, Ch.~III, §2"; should be `\S2`.
