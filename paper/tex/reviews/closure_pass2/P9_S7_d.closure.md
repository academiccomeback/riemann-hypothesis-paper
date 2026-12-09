# Closure report: P9_S7_d (units P9.S7.R14--R16)

Ledger remarks: 1 before (Pass 1 left `res:P9.S7.R15.L6`), 0 after. Build `P9_S7_d_close`: 29 pages (was 24 after Pass 1), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt; 51 undefined references, all to labels of other files present in the label index. All 190 Lean names used in `\Lean`/`\LeanRef` exist in the declaration index.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P9.S7.R15.L6 | (1) archimedean comparison for flat line functions (`anUnit`, `isVBOn_eig_genFib`, `exists_gen_of_unitAn`, `wedge_eigen_line_generator`, `frame_functions_flat_agree`, `flat_eq_const_mul_unitAn`, `Cmp.ext_frames`, `inf_norm_conjugate_invariant`) | (4) | Written as `res:P9.S7.R15.L7` before `res:P9.S7.R15` (with proof covering Steps 1--5); proof of `res:P9.S7.R15`(ii) updated to cite it. |
| res:P9.S7.R15.L6 | (2) finite-place constancy (`eigen_line_p_adic_bound`, `hodge_lattice_valuation_agree`, `eigen_line_p_adic_frame`) | (4) | Written as `res:P9.S7.R15.L8` before `res:P9.S7.R15` (with proof covering Steps 1--3: Hodge lattice construction and numerical triviality via `hodge_free_every_stalk`/`hfree_geom` and `curve_deg`, constant order via `normal_proper_line_order`, DVR evaluation via `cm_type_valuation_embedding` and `CPoint.value_at_point`); proof of `res:P9.S7.R15`(ii) updated to cite it. |
| res:P9.S7.R15.L6 | (3) regularity of the reading section (`flat_line_idempotent_sections`) | (4) | Written as `res:P9.S7.R15.L9` before `res:P9.S7.R15` (local fractions via `LocFn.exists_regular_near`, gluing on reduced test rings via `RuleGlue.glue_rel`, inversion of $s+1-e$, and Borel weight-shift law); proof of `res:P9.S7.R15`(ii) updated to cite it. |

Note: `res:P9.S7.R15.L6` keeps its label (Appendix D `P16_S13_a` and `P16_S15` cite it), retitled "Analytic comparison, finite-place constancy, and regularity of the reading section" (no longer a Ledger remark).

## CHANGED OR ADDED RESULTS

- Added `res:P9.S7.R15.L7` (lemma *Existence, uniqueness, and archimedean norm constancy of flat line functions*), `\Origin{F}`, before `res:P9.S7.R15`.
- Added `res:P9.S7.R15.L8` (lemma *Finite-place norm constancy on good-reduction models*), `\Origin{F}`, before `res:P9.S7.R15`.
- Added `res:P9.S7.R15.L9` (lemma *Regularity of the reading section on reduced test rings*), `\Origin{F}`, before `res:P9.S7.R15`.
- Updated the proof of `res:P9.S7.R15`(ii) to cite `res:P9.S7.R15.L7`--`L9`.
- Retitled and rewrote remark `res:P9.S7.R15.L6` as a non-Ledger cross-reference remark pointing to `res:P9.S7.R15.L7`--`L9`.

## STILL OPEN

None.

## APPENDIX A REQUESTS

Carried forward from Pass 1:
1. **Integral toroidal compactifications of unitary PEL moduli at primes of good reduction.** Let $E$ be a CM field, $D$ a unitary PEL datum of signature $(p,q)$ with $p+q\ge1$, $l$ a level with moduli scheme $X_o$, coefficient field $F$, $\ell$ a prime at which $l$ is good, and $\kappa\colon F\hookrightarrow\C_\ell$. Then there are a discrete valuation ring $O\subset F$ with fraction field $F$ and $O=\{x:|\kappa(x)|_\ell\le1\}$, and a normal, flat, projective $O$-scheme $Y$ containing $(X_o)_F$ as a dense open subscheme of its generic fibre, with a semi-abelian scheme over $Y$ extending the universal abelian scheme and abelian exactly over $(X_o)_F$, such that (i) at every point of $Y$ the fibre becomes an extension of an abelian variety by a split torus after a finite separable extension of the residue field, and (ii) every point of $Y$ with values in a complete Noetherian normal local domain of characteristic $0$, generically in $(X_o)_F$ and with split torus part at the closed point, is uniformised by Mumford's construction (a PEL uniformisation datum with the torsion-isomorphism property). Reference: G. Faltings and C.-L. Chai, *Degeneration of Abelian Varieties*, Ch. III--IV; K.-W. Lan, *Arithmetic Compactifications of PEL-Type Shimura Varieties*, Ch. 6. (The formalization proves it from semistable reduction, res:A.9.7(e), as `GlobalTheory.partI_of_semistableReduction`.)
2. **Complex uniformisation of PEL moduli.** For a unitary PEL datum of signature $(p,q)$, a level $l$ and an embedding $\sigma$ of the reflex field with $\sigma(\mathrm{rt})=\mathrm{rt}_0$, and a type $\mathrm{ty}$ satisfying the $(p,q)$-signature type condition, $X_o(\C)_\sigma$ is the disjoint union of finitely many quotients of the space of period maps of type $\mathrm{ty}$ of PEL data level-isogenous to $D$, with analytic isomorphisms $\C^g/P(\Lambda_i)\cong$ fibre of the universal object compatible with $\cO_E$-actions, Weil pairings and level structures. Reference: G. Shimura; R. Kottwitz, *Points on some Shimura varieties over finite fields*, J. Amer. Math. Soc. 5 (1992). (Formalized as `GlobalTheory.familyUnif_of_laws`.)
3. **Valuative criterion of properness.** If $X\to\operatorname{Spec}\Z$ is proper, $V$ a discrete valuation ring with fraction field $L$, then every $L$-point of $X$ extends uniquely to a $V$-point. Reference: R. Hartshorne, *Algebraic Geometry*, Ch. II, Thm 4.7; EGA II, 7.3. (Used in `RootFieldNumerics.RF.pointEx`.)

New in Pass 2: none.

## REQUESTS TO OTHER FILES

- P16_S13_a (Appendix D), row for `res:P9.S7.R15.L6` (line about 1972): the remark is no longer a Ledger; its contents are now proved in `res:P9.S7.R15.L7`--`L9`. The status column should no longer mark an open Ledger. Also add rows for `res:P9.S7.R15.L7`--`L9` if Appendix D indexes Pass 2 lemmas.
- P16_S15 / reviews/ledger_index.md: remove `res:P9.S7.R15.L6` from the open Ledger list.

## EDITORS' ITEMS

None.
