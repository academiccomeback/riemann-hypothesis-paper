# Closure report: P8_S5_c (unit P8.S5.R06) — Pass 2

Closing editor, Pass 2, job `P8_S5_c+2`, 2026-12-01. Ledger remarks before: 1 (items (L5) to (L9)). Ledger remarks after: 0 (the Ledger remark after `res:P8.S5.R06` has been removed; the editorial remark on the three uncovered blueprint roots remains).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| Ledger remark after `res:P8.S5.R06` | (L5) local orbit-volume identity at the typed places (`locMassTyp`) | (4) real argument | Written in full as new Lemma `res:P8.S5.R06.L13` before `L4`, following `PI.LocMassTypW.local_mass_type_formula`; `L4 (M12)` cites `L13`. Dropped. |
| Ledger remark after `res:P8.S5.R06` | (L6) Formula C below its top level (`L8`) | (4) chain (>1500 cone) | Written as intermediate-statement chain `res:P8.S5.R06.L15` before `L8`; `L8` proof completed from `L15`, `alpha_split`, `hasProd_lF`, `formulaExplicitAt_of`, `formulaCT_of`. Dropped. |
| Ledger remark after `res:P8.S5.R06` | (L7) pinned volumes of generic terms (`L9`) | (4) chain (>1500 cone) | Written as intermediate-statement chain `res:P8.S5.R06.L16` before `L9`; `L9` proof completed from `L16` and `volume_determined`. Dropped. |
| Ledger remark after `res:P8.S5.R06` | (L8) rows sum and row form below top level (`L10`) | (4) real argument + chain (>1500 cones) | `L10 (i)` proof written in full from `rowsSum_of_val`; `amplitude_lower_bound_real`, `vIndepAtAllP_ofG`, and `rowFormC_of_leaves3` written as chain `res:P8.S5.R06.L17` before `L10`; `L10 (ii)` proved from `L17`. Dropped. |
| Ledger remark after `res:P8.S5.R06` | (L9) remaining finiteness statements of `L11` | (4) real argument | Written in full as new Lemma `res:P8.S5.R06.L14` before `L11` (`fibFin_holds`, `pairIndep_of` via `IotaKer_holds`, `VolPosC_holds`) plus full proof of `L11`. Dropped. |

## CHANGED OR ADDED RESULTS

- `res:P8.S5.R06.L13` — added — local orbit-volume identity at typed places (`locMassTyp` / `PI.LocMassTypW.local_mass_type_formula` / `Formalism.L2.SG.LocVol.TypLocAt`).
- `res:P8.S5.R06.L14` — added — finiteness of term fibres (`fibFin_holds`), lift-independence of corank and scalar relation via the Levi-label kernel (`pairIndep_of`, `IotaKer_holds`), and positivity of archimedean volumes $v^u_N,v^u_H$ (`VolPosC_holds`).
- `res:P8.S5.R06.L15` — added — intermediate steps for Formula C (finiteness via counting isomorphism, rational pair and lattice groupoid count, gluing mass and Jordan determinant, local density evaluation).
- `res:P8.S5.R06.L16` — added — intermediate steps for pinned volumes of generic terms (volume dictionary, rank-three covolume one, finite relative indices, comparison of fundamental domains).
- `res:P8.S5.R06.L17` — added — real amplitude lower bound (`amplitude_lower_bound_real`), frame independence of cut-off vectors (`vIndepAtAllP_ofG`), and row-form assembly (`rowFormC_of_leaves3`).
- `res:P8.S5.R06.L4`, `res:P8.S5.R06.L5` — proofs updated (citation of `L13` in `L4 (M12)`, removal of Ledger reference, note that $u\ne u'$ is part of the bundled Lean predicates `MassDataHypAll`/`LinkAll` and not used in the proofs; statements unchanged).
- `res:P8.S5.R06.L8`, `res:P8.S5.R06.L9`, `res:P8.S5.R06.L10`, `res:P8.S5.R06.L11` — proofs rewritten from `L15`, `L16`, `L17`, `L14` (and `rowsSum_of_val` in `L10 (i)`); statements unchanged.

## STILL OPEN

None.

## APPENDIX A REQUESTS

Carried forward from Pass 1:
1. Witt's extension theorem for hermitian forms (used in `res:P8.S5.R06.L2` (a), `res:P8.S5.R06.L7` (i)); complete proposed entry in `reviews/closure/P8_S5_b.closure.md`.
2. Weil's theorem on invariant measures on homogeneous spaces (used in `res:P8.S5.R06.L2` (a)): "Let $G$ be a locally compact, second countable group, $H$ a closed subgroup, $\mu$ a Haar measure on $G$. If the homogeneous space $G/H$ carries a non-zero $G$-invariant Radon measure $\nu$, then the modular functions of $G$ and $H$ agree on $H$, and there is a unique Haar measure $\mu'$ on $H$ such that for every measurable $f\ge0$ on $G$, the integral of $f\,d\mu$ equals the integral over $G/H$ (with respect to $\nu$) of the inner integral over $H$ of $f(gh)\,d\mu'(h)$. If $G$ acts continuously on a locally compact space $X$ and the orbit map $G/H\to Gx_0$ ($H$ the stabiliser of $x_0$) is a homeomorphism onto a locally closed orbit, a $G$-invariant Radon measure on $X$ carried by the orbit gives such a $\nu$." Reference: N. Bourbaki, *Integration*, Chapter VII, section 2; A. Weil, *L'intégration dans les groupes topologiques et ses applications*. Formalized as `PI.VolStabS.weil_orbit_u`.

No new Pass 2 Appendix A requests.

## REQUESTS TO OTHER FILES

Carried forward from Pass 1:
- `P8_S2_b.tex`, `res:P8.S2.R06.Ledger`: verification of (N1)-(N3) for the Levi-label data of the main line (`Formalism.L2.SG.RowsConc.normExpSatTied_holds`) is relied on by `res:P8.S5.R06.L6` (ii).
- `P8_S2_a.tex` (`res:P8.S2.R01`, (O4)): consider moving the definition of a pair of flags (P1)-(P3) from `res:P8.S5.R06.L12` into (O4).
- `reviews/label_index.tsv` (editors): add the new labels `res:P8.S5.R06.L13` to `res:P8.S5.R06.L17` (all `lemma`, `P8_S5_c`).
- Appendix A (`P15`): add the entries requested above.

## EDITORS' ITEMS

- Request from `P8_S5_e` regarding $u\ne u'$ in `res:P8.S5.R06.L4` and `res:P8.S5.R06.L5`: checked `MassDataHypAll` and `LinkAll` in `TheoremSRecursion.lean`. Both Lean predicates explicitly assume `u ≠ u'`, so under the strict statement rule `u\ne u'` must remain in the statements of `L4` and `L5`. Added notes to the proofs of `L4` and `L5` confirming that `u\ne u'` is not used in their proofs (so the same verifications hold when $u=u'$, as used by the lower-level declarations called in `P8.S5.R11.L9`).
- Editorial remark "Roots of the blueprint not covered by this unit" (Pass 1): kept for editorial decision.
