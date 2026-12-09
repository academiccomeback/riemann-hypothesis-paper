# Closure report: P6_S7_b (closing editor, third closing pass, job P6_S7_b, 2026-12-06)

Ledger remarks before: 1 (`res:P6.S7.R15.Ledger`, single open input (KF)). After: 0 (`res:P6.S7.R15.Ledger` completely resolved and deleted; zero cross-file references in non-generated `P*.tex` files). Four lemmas added (`res:P6.S7.R15.L3` to `res:P6.S7.R15.L6`), preceded by a short notation paragraph "Lattice vacua and local grid admissibility"; part (d) of the proof of `res:P6.S7.R15` now cites `res:P6.S7.R15.L6` for (KF). No printed statement of any existing numbered result was changed. Build `P6_S7_b_close3`: OK, 46 pages (was 36, +10), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes above 10pt (max 9pt), 0 `Missing character`, 0 non-ASCII characters; all 69 distinct cross-references exist in `P6_S7_b.tex` or `label_index.tsv`; all 276 distinct Lean names in `P6_S7_b.tex` exist in the declaration index.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P6.S7.R15.Ledger | (KF) invariance of the flipped finite tensor under the level groups (`GlobalTheory.T.flippedFiniteTensorLatticeFixed_largeDepth` = `GlobalTheory.RowKFix.kfix`, using `LastRowUnram.chars_unram`, `LatStabScalar.om_eq_prod_splitFac`, `FlipAdm.isAdmissible_flip`, `TopLevelInv.isAdmissible_Tflip`, `RowKFix.local_prod_col`, `RowKFix.Tens.sum_om_single_eq`) | (4) | resolved completely by new lemmas `res:P6.S7.R15.L3` (lattice-stabiliser action on a lattice-vacuum theta function, using classical stability at odd non-split places proposed for Appendix A), `res:P6.S7.R15.L4` (one local square flip preserves admissibility), `res:P6.S7.R15.L5` (admissibility of $T^{\rm flip}_w(\Phi)$ along $\gamma^{\rm op}_{\mathfrak t}$), and `res:P6.S7.R15.L6` (unramifiedness of column-$m$ characters off $\mathrm{loc}(\mathfrak t)$, vacuum eigenvalues and local product identity, place-model intertwining, and passage to (KF)); part (d) of `res:P6.S7.R15` updated to cite `res:P6.S7.R15.L6`; `res:P6.S7.R15.Ledger` deleted |

Counts: written elsewhere 0, classical 0 (one classical sub-input inside `res:P6.S7.R15.L3` proposed for Appendix A), routine 0, real argument written 1, still open 0 (1 item).

## CHANGED OR ADDED RESULTS

res:P6.S7.R15.L3 -- added: action of finite-adelic lattice stabilisers $(g,h)$ on a lattice-vacuum theta function $f$ for self-dual lattices $(\Lambda_S,\Lambda_T)$, equal to $\prod_{w\in P}\chi_T(\det_{e_w}(g))^{-1}\chi_S(\det_{e_w}(h))\,f$ when $\chi_S,\chi_T$ are unramified off $\{w|_{\Ep}:w\in P\}$; first Lean root `GlobalTheory.LatStabScalar.om_eq_prod_splitFac`.
res:P6.S7.R15.L4 -- added: one local square flip of a local grid stage $(\gamma,J,T)$ over a non-archimedean local field preserves admissibility of depth $n\ge1$ when $\nu_{ij}$ has conductor at most $n$; first Lean root `GlobalTheory.T.splitThetaGrid_isAdmissible_flipTensor`.
res:P6.S7.R15.L5 -- added: under host level-prime coprimality to $Q_Sq$ and the guard condition on $Q(\mathfrak t)$, the local flipped tensor $T^{\rm flip}_w(\Phi)$ is admissible on $(\gamma^{\rm op}_{\mathfrak t},J_{\cdot,w})$ for the local grid $\Gamma_{\mathfrak t,w}$; first Lean root `GlobalTheory.TopLevelInv.isAdmissible_Tflip`.
res:P6.S7.R15.L6 -- added: eventually (in fact with $C_{F0}=x_0=0$), for every twist $\mathfrak t$, Schwartz datum $\Phi$, $\tau$ satisfying (Fl), $1\le j\le m-2$ and $k\in K_j$, the flipped finite tensor sum satisfies (KF); first Lean root `GlobalTheory.T.flippedFiniteTensorLatticeFixed_largeDepth`.

No printed statement of any existing numbered result was changed. Text changed without changing statements: new notation paragraph "Lattice vacua and local grid admissibility" before `res:P6.S7.R15.L3`, part (d) of the proof of `res:P6.S7.R15` now citing `res:P6.S7.R15.L6` for (KF), and deletion of `res:P6.S7.R15.Ledger`.

## STILL OPEN

none

## APPENDIX A REQUESTS

Proposed new entry for Appendix A.5 (complement to `res:A.5.1`(c) and `res:A.5.26`):

- **Title**: Stability of self-dual lattice vacua at odd non-split unramified places
- **Origin**: `[C]`
- **Statement**: Let $E/F$ be the CM quadratic extension of a point (`\cref{res:P3.S4.R02}`), $(S,T)$ hermitian spaces over $E$ with self-dual $\cO_E$-lattices $\Lambda_S,\Lambda_T$, $\psi$ a standard additive character of $\A_F/F$ of sign $-1$, and $\Weil$ a Weil datum for $(S,T)$ with character $\psi$ and admissible splitting characters $(\chi_S,\chi_T)$ (`\cref{res:P6.S6.R13}`(c)). Let $v$ be a finite place of $F$ which does not split in $E$ (hence does not lie above $2$ in this setting) and at which both $\chi_S$ and $\chi_T$ are unramified. Let $(g,h)\in\U(S)(\A_F)\times\U(T)(\A_F)$ be supported at $v$ and preserve the $v$-part $\Lambda_v$ of $\Lambda(\Lambda_S,\Lambda_T)$ under $(g,h)\cdot u=hug^{-1}$. Then $\Weil(g,h)f=f$ for every theta function $f$ for $(S,T)$ fixed by $H(u)$ for all $u\in\Lambda_v$.
- **Lean**: `GlobalTheory.T.weilDatum_fixes_vacuum_nonSplitPlace_unramified`, `GlobalTheory.VacInert.fixesVacAt_of_unram`, `GlobalTheory.T.exists_weilDatum_powers_unramifiedEtaTilde`
- **Proof / reference**: C.~M\oe glin, M.-F.~Vign\'eras and J.-L.~Waldspurger, *Correspondances de Howe sur un corps $p$-adique*, Lecture Notes in Math.\ 1291, Springer, 1987, Ch.~2, \S II (lattice model of the Weil representation in odd residual characteristic); S.~Kudla, *Splitting metaplectic covers of dual reductive pairs*, Israel J.\ Math.\ 87 (1994), \S 3 (triviality of the unramified splitting cocycle on the lattice stabiliser at a non-split place; numbers to verify in the primary texts). The formalization proves this from scratch via `\cref{res:A.5.26}`(b),(c) by constructing the lattice-model Weil datum for $(\tilde\eta^{\rk S},\tilde\eta^{\rk T})$ (`\LeanRef{GlobalTheory.T.exists_weilDatum_powers_unramifiedEtaTilde}`), twisting by the unramified quotients $\tilde\eta^{-\rk S}\chi_S$ and $\tilde\eta^{-\rk T}\chi_T$, and using Hilbert's Theorem 90 at the odd non-split place $v$ to obtain integral unit determinant roots.

## REQUESTS TO OTHER FILES

- `P16_S15.tex` (generated Ledger table): remove the table row `\cref{res:P6.S7.R15.Ledger}` (P6_S7_b), because `res:P6.S7.R15.Ledger` is now completely closed and deleted (`P6_S7_b.tex` has 0 open Ledger remarks).
- `label_index.tsv` (generated index): remove `res:P6.S7.R15.Ledger`; add `res:P6.S7.R15.L3`, `res:P6.S7.R15.L4`, `res:P6.S7.R15.L5`, `res:P6.S7.R15.L6` (all `P6_S7_b`, `lemma`).
- `P6_S7_c.tex`, `res:P6.S7.R18.Ledger` item (E1): the 14th clause of `GlobalTheory.T.lastRowLatticesGoodPosition_large_depth` (`GlobalTheory.T.lastRowChars_unramified_off_tensorPlaces`, unramifiedness of the characters of the last row off $\mathrm{loc}(\mathfrak t)$) is now proved in full in Step 1 of `res:P6.S7.R15.L6` of `P6_S7_b.tex` (with thresholds $C_{F0}=x_0=0$) and can be cited from there.

## EDITORS' ITEMS

none
