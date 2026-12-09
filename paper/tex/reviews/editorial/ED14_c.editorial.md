# ED14_c editorial pass (2 Dec 2026): P14_S2_i, P14_S2_j

Files edited: `sections/P14_S2_i.tex` (LF), `sections/P14_S2_j.tex` (CRLF); line ends kept. Evidence appended to `P14_S2_i.evidence.md` and `P14_S2_j.evidence.md` (section "EDITORIAL, 2 DEC 2026").
Builds: `P14_S2_i_ed2` OK (29 pages, 0 undefined control sequences, 0 multiply defined labels); `P14_S2_j_ed2` OK (35 pages, 0, 0). Every `\cref` target of both files exists in some section file.

## APPENDIX A CITATIONS

**P14_S2_i.** List A is empty.

**P14_S2_j.** All three entries are used in step (1) of the proof of `res:P14.S2.R34.L4`. All three are cited.
- `res:A.4.28` (conductor-discriminant formula and a discriminant bound): **cited** at `res:P14.S2.R34.L4`, proof step (1)(ii), with m = g0 g1 p_de p'_de O_E. M_ray(delta) is the field L of `res:A.4.1` (c) for this modulus, which is the entry's "for instance" case. The bound printed in (ii) is the entry's last sentence with N = g0 g1 p_de p'_de. The Neukirch reference is dropped because the entry carries it. The Lean pointer `ray_qb` is kept.
- `res:A.4.29` (primes ramified in Kummer extensions of cyclotomic extensions): **cited** at step (1)(v), with n = h_E. Each y in S has y^n in phi_0(E) for some n | h_E. So y^{h_E} lies in phi_0(E)^x and generates the h_E-th power of an ideal of E, and K_Psi = phi_0(E)(zeta_{h_E}, S). This matches the entry's hypotheses and conclusion. As the Appendix writer asked, the application to type norms stays in the text.
- `res:A.8.12` (twelfth roots of the discriminant in the 12-torsion field): **cited** at step (1)(iv). It applies to A_delta over F = H_delta. That field contains M_j(delta), over which A_delta is an elliptic curve in Weierstrass form (`res:P14.S2.R01.D` (2)), and M(delta) = H_delta(A_delta[12]). This matches `GlobalTheory.Mem.Fld.torsionField`, which is Q(sqrt(-d)) F Q(A[12]), and `discField_eq_torsionField` for any subfield F of C.

## REQUESTS

| file | from | request in a few words | disposition | note |
|---|---|---|---|---|
| P14_S2_i | P7_S6_c (pass 1) | ColsTiedSym named but not defined | applied | Now defined in `res:P14.S4.O12.D1` (II); cited in `res:P14.S2.R30ba` (B1)(i) and in the ledger (B1). Checked: the field `cols` of `Formalism.L2.TiedDataSAlt` has type `Forms.ColsTiedSym D`. This adds a citation only; the content is unchanged. |
| P14_S2_i | P13_S2_b (pass 1) | define the block data of the row-side family (class-sum data, good part, level pair, H_V, ev) | needs a writer | Still unopened (ledger (B3)). Lean entry points: `Formalism.L2.DIV.FamIn3`, `Formalism.L2.DIV.DivDef3`, `Formalism.L2.Rows.RowSideFamily`; see also `res:P13.S2.R07.ledger` (3). |
| P14_S2_i | P14_S2_b (pass 1) | print the conditions on mu_{0,j}, eta in R30ab (c) | already satisfied | (CF1) to (CF5) are printed. |
| P14_S2_i | P14_S2_c (pass 1) | R30aa to R31b must precede P14_S2_c | not for this file | Cross-file assembly order. |
| P14_S2_i | P14_S2_c (pass 1) | R30ab.ledger (iii) can cite R26.L4, R26.L3 (d) | obsolete | The ledger was rewritten and has no item (iii). (C10) cites `res:P14.S2.R26.L3` (d); the column conditions are defined in `res:P14.S2.R30ac` (b), (c). |
| P14_S2_i | P14_S2_c (pass 1) | notation differs between chunks | not for this file | Global choice. P14_S2_j Convention (1) records the translation. |
| P14_S2_i | P14_S2_d (pass 1) | move R30aa... before P14.S2.R01 | not for this file | Cross-file order. The order of results within the file is kept. |
| P14_S2_i | P14_S2_e (pass 1) | keep the conditions on eta in the printed definition | already satisfied | (CF2). |
| P14_S2_i | P14_S2_f (pass 1) | the definitions come later in file order | not for this file | Cross-file order. |
| P14_S2_i | P14_S2_j (pass 1) | R30ab/R30ba ledgers could point to R31b.ledger | obsolete | R30ab.ledger has no list. R30ba.ledger lists different records and already cites `rem:P14.S2.R31b.ledger` in (B7). |
| P14_S2_i | P14_S4_a (pass 1) | geometric core/half are D06 / D15 (B2); PEL parameter P9.S6.R01.D1; extremal vectors D05 | applied | R30ba (B7) already cited D06, P9.S6.R01.D1 and D05. `rem:P14.S2.R31b.ledger` (P14_S2_j) now cites `res:P14.S4.D15` (B2) for the geometric half (Lean: the parameter `g : GeoHalf C R.toRealDat (fun _ => 1)` of `RealExpansionExtraData`). |
| P14_S2_i | P14_S4_h (pass 1) | state the frame axiom (order 15) and the admissible-twist axiom | already satisfied | (CF4), (CF5) and (T3) with Off(B_0), which contains p_de and p'_de. |
| P14_S2_i | P14_S7_b (pass 1) | (B3), (B6), (B7) needed for R07d (b) | obsolete | The pass-2 request says these are now sufficient. |
| P14_S2_i | P3_S4_a (pass 2) | R01e.ledger is a completeness remark; update prose | applied | Ledger (B1): "beyond `res:P3.S4.R01e.ledger`" changed to "beyond `res:P3.S4.R01e`". |
| P14_S2_i | P3_S4_b (pass 2) | R08a.ledger is a completeness remark; update prose | applied | Ledger (B7): "cf. `res:P3.S4.R08a.ledger`" dropped. |
| P14_S2_i | P14_S2_b (pass 2) | resolved since pass 1 | already satisfied | |
| P14_S2_i | P14_S2_c (pass 2) | definition order | not for this file | |
| P14_S2_i | P14_S2_c (pass 2) | R30ab.ledger (iii) can cite R26.L4, L12, L13, L3, L8-L11 | obsolete | Same as the pass-1 item. |
| P14_S2_i | P14_S2_c (pass 2) | notation | not for this file | |
| P14_S2_i | P14_S2_d (pass 2) | ordering | not for this file | |
| P14_S2_i | P14_S2_f (pass 2) | order | not for this file | |
| P14_S2_i | P14_S2_j (pass 2) | records of (B1)-(B7) consolidated in R31b.ledger | obsolete | Not so: they are listed in `res:P14.S2.R30ba.ledger`. P14_S2_j wrongly pointed to R31b.ledger alone (R34.L4 step (5) and the proof of R34); both sentences now cite both ledgers. |
| P14_S2_i | P14_S4_f (pass 2) | the W11.ledger reference can point to O12.D1 | applied | The column-form ties now cite `res:P14.S4.O12.D1`. The cf. W11.ledger on the theta ties is kept, since it concerns the real ties of W11 (a). |
| P14_S2_i | P14_S7_b (pass 2) | update any ledger cross-reference to R07d.Ledger | already satisfied | The file has no such reference. |
| P14_S2_i | P3_S4_b (referee 2) | the pass-2 request on R08a.ledger stands | applied | Same edit as above. |
| P14_S2_j | P7_S5_e (pass 1) | unfold the column-input records (.Ok, TC.Laws, pins, ColT, ColPin) | needs a writer | `res:P14.S2.R03.L1` covers pins and laws at level zero only. Lean: `GlobalTheory.Mem.Col2.ColIn`, `ColIn.Ok`, `GlobalTheory.Mem.Col2.TC.Laws`, `GlobalTheory.Mem.Top.Bl.ColPin`, `ColT` (in `ColumnDataSplitPrimes`). |
| P14_S2_j | P7_S6_b (pass 1) | step-0 properties of twisted column chains | needs a writer | Applies once the column input is unfolded; same entry points as above. |
| P14_S2_j | P13_S2_b (pass 1) | block data / column datum definition unit | needs a writer | Same as the P14_S2_i item. |
| P14_S2_j | P14_S2_c (pass 1) | definition order | not for this file | |
| P14_S2_j | P14_S2_c (pass 1) | R31b.ledger can cite R26.L2 (entire placements) and R03.L1 (half selection) | applied | R26.L2 is now cited; R03.L1 was already cited. |
| P14_S2_j | P14_S2_c (pass 1) | notation | not for this file | |
| P14_S2_j | P14_S2_d (pass 1) | ordering | not for this file | |
| P14_S2_j | P14_S2_f (pass 1) | order | not for this file | |
| P14_S2_j | P14_S2_l (pass 1) | letters for witnesses, states, column data | not for this file | Global notation. |
| P14_S2_j | P14_S2_m (pass 1) | R31b records obstacle; letters n, t | needs a writer | Records still unopened. The notation part is handled: R31b writes the norm-choice core as fraktur n, and Convention (1) fixes t for row data. |
| P14_S2_j | P14_S2_n (pass 1) | add GatNum, ThData, MjAre/MjHTie to ledger (c) | obsolete | `res:P14.S2.R31m.L1` (b) and (c)(D) now unfold them (they are on its Lean line); no R31m.L1 ledger remains. |
| P14_S2_j | P14_S2_o (pass 1) | none required (information) | already satisfied | |
| P14_S2_j | P14_S4_b (pass 1) | p_dep(c_dep) must use the extension with list | applied | Lean: `parametersOfDependence` = `parametersOfExtension (extensionWithList hL cDep) SExt.none (geoCl anyGeometry)`. The proof of R31 now writes p_0 with the extension with origin explicitly, as the formal proof does (`member_bundles_large_unramified_exponents_alt`). See CHANGED RESULTS. |
| P14_S2_j | P7_S5_e (pass 2) | same as pass 1 | needs a writer | |
| P14_S2_j | P7_S6_b (pass 2) | carried forward (and an Appendix A item) | needs a writer | The Appendix A part (`InducedSimpleLowestAlcove`) is not for this file. |
| P14_S2_j | P14_S2_c (pass 2) | definition order | not for this file | |
| P14_S2_j | P14_S2_c (pass 2) | ledger can cite R26.L2, R03.L5, R03.L6, R03.L1 | applied | Added R26.L2 (kernel data, entire kernel) and R03.L6 (ambient CM theta input, field `J` of `ColIn`). R03.L5 and R03.L1 were already cited. In list (c), KerT and the entire-kernel records are now unopened only "beyond R26.L2". |
| P14_S2_j | P14_S2_c (pass 2) | notation | not for this file | |
| P14_S2_j | P14_S2_d (pass 2) | ordering | not for this file | |
| P14_S2_j | P14_S2_f (pass 2) | order | not for this file | |
| P14_S2_j | P14_S2_m (pass 2) | carried forward: R31b.ledger and symbol harmonisation | needs a writer | Same as the pass-1 item. |
| P14_S2_j | P14_S4_b (pass 2) | p_dep with the extension with list | applied | Same edit as above. |
| P14_S2_j | P14_S4_c (pass 2) | R14f.L4 Step (1) isolates three true-column unpacking lemmas | already satisfied | Information only. P14_S4_c's ledger points to R31b.ledger, which still lists the column-input record as unopened; no change needed. |

## CHANGED RESULTS

res:P14.S2.R31b — (b) now prints p_dep(c_dep) = (R^x, N^list_{c_dep}, empty, closure(any)), with the extension with list, as `GlobalTheory.Mem.Top.Bl.parametersOfDependence` defines it. The proof of `res:P14.S2.R31` now writes its p_0 explicitly with the extension with origin.

## LEFT FOR THE CHIEF EDITOR

- `P14_S4_b.tex` line 148, the remark after `res:P14.S4.R07`: the first of its "Two differences between the two presentations" no longer exists, because R31b now prints p_dep with the extension with list. The remark should be updated.
- The \Lean line of `res:P14.S2.R31b` does not name `GlobalTheory.Mem.Top.Bl.parametersOfDependence`. Lean lines were kept unchanged in this pass; consider adding it.
- `P13_S2_b.tex`, `res:P13.S2.R07.ledger` (3), still lists `ColsTiedSym` as not unfolded. It is now defined in `res:P14.S4.O12.D1`.
- Cross-file order: P14_S2_c, P14_S2_d and P14_S2_f ask for the definitions R30aa to R31b to come before `res:P14.S2.R01` and P14_S2_c. This is an assembly decision.
- Notation across the P14_S2 chunks (f / fraktur f, calligraphic / script S, w / sans-serif w, T / fraktur T, witnesses sans-serif x / fraktur w) is a global choice. P14_S2_j Convention (1) states the correspondence.
- Needs a writer: unfold the column-input records (`ColIn`, `.Ok`, `TC.Laws`, `TC.Pins`, `ColT`, `ColPin`), with the step-0 properties of twisted column chains used by `res:P7.S5.R19.D4`, `res:P7.S6.R12.L4` and `res:P7.S5.R19.L3`. Also unfold the block data of the row-side family (`FamIn3`, `DivDef3`), which `res:P13.S2.R07` (K4) and (K5) need.
- The citation of `res:P14.S4.O12.D1` added in `res:P14.S2.R30ba` (B1)(i) is a cross-reference to the definition of an object already named there. It is not counted as a change of the printed statement.
