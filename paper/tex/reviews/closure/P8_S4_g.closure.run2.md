# Closure report, fourth pass, run 2 (9 Dec 2026): `P8_S4_g` (`P8.S4.R31`)

This run continues run 1 (report `P8_S4_g.closure.run1.md`). Run 1 left one narrowed item in `rem:P8.S4.R31.ledger`: the four polynomial lifts of Step 2 of the proof of `res:P8.S4.R31.L11` (entry `GlobalTheory.HatNF.basicLiftAll_zero`, 228). This run writes all four lifts as five new lemmas, `res:P8.S4.R31.L14` to `res:P8.S4.R31.L18`. Nothing in this unit remains open. The Ledger remark keeps only two inherited items: (I1), from run 1, and (I2), new. Build `P8_S4_g_close4`: OK, 70 pages (59 after run 1), 0 undefined control sequences, 0 multiply defined labels.

## ITEMS

| Ledger label | item or entry point | kind | action |
| :--- | :--- | :--- | :--- |
| `rem:P8.S4.R31.ledger` | `GlobalTheory.MirrorToda.polyLift_ahatv` (31) | (4) real argument | Written in `L15`(ii) (mirror Toda recursion on the big cell, through the reflection duality of quantum minors) and `L16` (polynomial operator via $g^{-1}=Hg^*H$, commutation with the Bessel integral) |
| `rem:P8.S4.R31.ledger` | `GlobalTheory.HatNF.LiftR.polyLift_rh` (50) | (4), one step (6) | Written in `L17`(a) (leading coefficient of $\overline{D_{r+1}}^{-t}\mathcal C(Y)\overline{D_{r+1}}^{t}$) and `L18`(a)-(c) (Lagrange extraction of $b^+$ from $c_{\rm st}$, radial actions, cancellation of $\overline{D_{r+1}}^r$). The chain recursion step (`P.chain_recursion_all_levels` = `qx_chainAllBoth.1`) is inherited, item (I2) |
| `rem:P8.S4.R31.ledger` | `GlobalTheory.HatNF.polyLift_ahat` (54) | (4) real argument | Written in `L14` (lifting principle), `L15`(i) (Toda recursion of the leading quantum minors at a cell point, matched with the site-matrix product) and `L16` |
| `rem:P8.S4.R31.ledger` | `GlobalTheory.HatNF.MirrorLift.lift_regular` (67), with `polyLift_rhv` (82) | (4), one step (6) | Written in `L17`(b) (column version of the leading-coefficient identity) and `L18`(b),(c): regular $y$ first, then all real $y$ by polynomial interpolation in $y$. Same inherited step |
| `rem:P8.S4.R31.ledger` | assembly `GlobalTheory.HatNF.basicLiftAll_zero` (228) | (4) | Step 2 of the proof of `L11` rewritten: it cites `L16` and `L18`(c) and `mem_nfSpan_zero_zero_one_of_mem` |
| `rem:P8.S4.R31.ledger` | inputs of `L10` from `rem:P8.S4.R07.ledger` (L1)-(L4) | (6) inherited | Kept as one sentence, item (I1) (unchanged from run 1) |

## CHANGED OR ADDED RESULTS

- `res:P8.S4.R31.L14` added: (a) a differential operator with words in $\Lie G$ that commutes with the $\rho_{\mathbf p}$ commutes with the Bessel transform at points of $G\cap\Omega$; (b) criterion for a polynomial lift.
- `res:P8.S4.R31.L15` added: the Toda operators $\operatorname{AA}_r(Y+\frac{2r+k}2)$ and $\operatorname{AA}^\vee_r(Y-\frac{2r+k}2)$, restricted to the big cell, are the radial hats $\widehat A(Y)$ and $\widehat A^\vee(Y)$.
- `res:P8.S4.R31.L16` added: polynomial lifts of $\widehat A(y)$ and $\widehat A^\vee(y)$ for real $y$, of order and degree $\le r$ (stronger than the Lean bound $N$, $8(r+1)N$, and correctly proved).
- `res:P8.S4.R31.L17` added: leading coefficients of $\overline{D_{r+1}}$- and $D_{r+1}$-conjugated Capelli operators (two identities on $G$).
- `res:P8.S4.R31.L18` added: (a) $\bar D^r\mathrm{rh}(y)$ as a Lagrange combination of $\bar D^{r+1-t}c_{\rm st}(y)\bar D^t$; (b) radial actions of $c_{\rm st}(y)$, $D^n$, $\bar D^n$; (c) polynomial lifts of $\mathrm{rh}(y)$ and $\mathrm{rh}^\vee(y)$ for real $y$.
- `res:P8.S4.R31.L11`: proof only (Step 2 rewritten). Statement unchanged.
- `res:P8.S4.R31`: proof only. Three sentences that referred to the open item now cite `L14` to `L18` or the inherited inputs.
- `rem:P8.S4.R31.ledger`: rewritten. It holds only the inherited items (I1), (I2). Label kept.
- New paragraph "Polynomial lifts of the basic operators" before `L14`. It defines radial image, polynomial differential operator, polynomial lift, the Toda operators $\operatorname{AA}_m$, $\operatorname{AA}^\vee_m$ in the present indexing, and the Lagrange weights $\lambda_t$.

## STILL OPEN

None in this file.

## INHERITED

- `rem:P8.S4.R31.ledger` (I1); upstream `rem:P8.S4.R07.ledger` (L1)-(L4).
- `rem:P8.S4.R31.ledger` (I2); upstream `rem:P8.S4.R27.L2.ledger`, item (3) (the Capelli descent identity, Lean `qx_chainAllBoth`). This label exists in `P8_S4_d.tex` but is missing from `label_index.tsv`, so the remark names it in `\texttt` next to `\cref{res:P8.S4.R27.L2}`.

## APPENDIX A REQUESTS

None.

## REQUESTS TO OTHER FILES

- `P8_S4_d.tex`, `rem:P8.S4.R27.L2.ledger` item (3): `P8_S4_g` (`res:P8.S4.R31.L18`(b)) uses the same Lean declaration through `Formalism.FourierDecayAlt.P.chain_recursion_all_levels` (`Q.ChainAll`, which is `qx_chainAllBoth.1`): $\mathrm{res}_i(t^{(0)}_{ab}(Y)J)=\mathrm{sandw}(Y,i,Q^{(i)}(Y))_{ab}(\mathrm{res}_iJ)$ for $J\in\mathcal F(D)$. When item (3) is written, it would help to state this radial-space form as a numbered result, so that `L18`(b) can cite it by `\cref`.
- `P8_S4_f.tex`: `res:P8.S4.R07.L19`(iv) (its fifth ingredient, `JCx2.rma_main`) and `res:P8.S4.R07.L21`(ii) (the bullet on the Capelli element, `P.lift_capelli_operators`) both call `P.chain_recursion_all_levels` directly (`rhq.py path`, length 1). They rest on the same open item (3) of `rem:P8.S4.R27.L2.ledger`, and `rem:P8.S4.R07.ledger` does not list it.
- `P16_S15.tex` (Appendix D table): `rem:P8.S4.R31.ledger` no longer has an open entry point of its own. Its entry should say "inherited only: `rem:P8.S4.R07.ledger` (L1)-(L4), `rem:P8.S4.R27.L2.ledger` (3)".
- `reviews/label_index.tsv` (maintainer): add `res:P8.S4.R31.L12` to `res:P8.S4.R31.L18`, and `rem:P8.S4.R27.L2.ledger` (`P8_S4_d`).

## EDITORS' ITEMS

- `L14` to `L18` are placed between `L13` and `L11`, because `L11` uses them, so the order of results differs from label order, as in run 1.
- The invariance of $\operatorname{AA}_m$, $\operatorname{AA}^\vee_m$ under $g\mapsto sgs'$ ($s\in N_rU_W(z)$, $s'\in N_rU_W(z')$) is given in one sentence (unitriangular row change plus Cauchy-Binet), and the proof of `res:P8.S4.R27.L20`(i) is cited for it. Its Lean proofs `P.operators_commute_translations'` and `P.PBG.rho_AA` are shared declarations outside this unit's cones.
- In `L18`(a),(b) the level-zero transfer entry `P5.QQi L st 0 y 0 0` is replaced by $c_{\rm st}(y)$. The two are equal for real $y$ (`actual_algebra_facts`). `L18`(b) is stated for real $y$ only, which is all that is used.
- The constants in rules (L) and (T) of `L15` (conjugation of $e_{ab}$ by the cell point, the torus substitutions, the weight derivative $r-a+\frac k2$) were checked by hand against `left_rule`, `left_star`, `torus_rule` and `torus_star`.
- Two raw U+2014 characters in the proof of `res:P8.S4.R31.L3` (from an earlier pass) were replaced by `---`, so the file is ASCII.
