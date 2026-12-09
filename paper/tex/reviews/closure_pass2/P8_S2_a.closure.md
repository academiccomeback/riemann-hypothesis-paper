# Closure report: P8_S2_a (Pass 2, units P8.S2.R01, P8.S2.R04, P8.S2.R05)

Ledger remarks before: 1 (`rem:P8.S2.R05.ledger`, 1 item). After: 0 (removed).
Build: `P8_S2_a_close`, OK, 30 pages (27 after Pass 1), 0 undefined control sequences, 0 multiply defined labels; all 64 undefined references are labels of other files.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P8.S2.R05.ledger | (1) normal position (NP1)--(NP3) of $(F_u,F'_{\mathfrak t})$ for relevant $\mathfrak t$ with $G(\mathfrak t)=0$ (`PI.SchurPlaces.nfRat`, `Formalism.HermitianLatticeCounting.P.existsNormalForm`) | (4) | New lemma `res:P8.S2.R05.L5` placed before `res:P8.S2.R05` with full proof (signature positivity and anisotropy; $z,z'\notin X(F)+X(F')$; case $I=\{0\}$ via reverse Cauchy--Schwarz; case $I\ne\{0\}$ via the skew-hermitian operator $Y_t$ and level induction; $D_j\ne0$, $c\bar c\,\Tu u=\Tu{u'}$, and (NP1)--(NP3)). Citations in the normal-position paragraph and `res:P8.S2.R05`~(c)(i),(ii) updated to `\cref{res:P8.S2.R05.L5}`; `rem:P8.S2.R05.ledger` removed. |

## CHANGED OR ADDED RESULTS

- `res:P8.S2.R05.L5` (added): Normal position of relevant degenerate pairs (existence of $j\in\{0,\dots,r_S\}$ and $c\in E^\times$ with $c\bar c\,\Tu u=\Tu{u'}$, $D_j(F_u,F'_{\mathfrak t})\ne0$, $X(F_u)=X_j(F_u)\oplus I_{\mathfrak t}$, $X(F'_{\mathfrak t})=X_j(F'_{\mathfrak t})\oplus I_{\mathfrak t}$, $\gamma_{\mathfrak t}z_{u'}-cz_u\in X(F_u)+X(F'_{\mathfrak t})$, and (NP1)--(NP3)).

No existing printed statement was changed. Proofs/prose updated: normal-position paragraph before `res:P8.S2.R05.L4` and `res:P8.S2.R05`~(c)(i),(ii) now cite `res:P8.S2.R05.L5`.

## STILL OPEN

None.

## APPENDIX A REQUESTS

Carried forward from Pass 1:
Proposed entry (to sit near A.4.4 or A.6.3):
**Arithmetic subgroups of unipotent groups are cocompact.** Let $F$ be a number field, $U$ a unipotent linear algebraic group over $F$ (a Zariski-closed subgroup of $\mathrm{GL}_N$ defined over $F$ all of whose elements are unipotent), and $\Gamma$ a subgroup of $U(F)$ commensurable with the stabiliser in $U(F)$ of an $\mathcal{O}_F$-lattice of $F^N$ (for instance that stabiliser itself). Then $\Gamma$ is a discrete subgroup of $U(F\otimes_{\mathbb{Q}}\mathbb{R})$ and $U(F\otimes_{\mathbb{Q}}\mathbb{R})/\Gamma$ is compact; in particular a measurable strict fundamental set of $\Gamma$ in $U(F\otimes_{\mathbb{Q}}\mathbb{R})$ has finite positive Haar measure. Reference: M. S. Raghunathan, *Discrete Subgroups of Lie Groups*, Springer 1972, Chapter II (lattices in nilpotent Lie groups; the integral points of a unipotent $\mathbb{Q}$-group form a cocompact lattice), applied to the restriction of scalars $\mathrm{Res}_{F/\mathbb{Q}} U$; A. Borel, *Introduction aux groupes arithmétiques*, Hermann 1969. Used in `res:P8.S2.R05`~(a), (b) (the groups $\mathrm{RO}(\mathfrak t)$ in $R$ and $\mathrm{NO}(u)$ in $N(u)_\infty$). The formalization proves the case used directly (`Formalism.L2.SG.TermOp.Vanish.rational_cocompact_holds`, `Formalism.L2.SG.Closed.VolPosC_holds`).

New in Pass 2: none.

## REQUESTS TO OTHER FILES

- `label_index.tsv` (editors): add `res:P8.S2.R05.L5` (`P8_S2_a`, `lemma`, `Normal position of relevant degenerate pairs`).
- `P8_S6_a.tex`, `rem:P8.S6.R05.ledger` item (6): the normal form of relevant degenerate pairs (`exists_nfFull_of_relevant_of_G_eq_zero` / `S6.normalForm`, including $D_j\ne0$, $X(F)=X_j(F)\oplus I$, $X(F')=X_j(F')\oplus I$, $\gamma_{\mathfrak t}z_{u'}-cz_u\in X(F)+X(F')$, and $c\bar c\,\Tu u=\Tu{u'}$) is now proved in `res:P8.S2.R05.L5` (the first step of `P8_S6_a` item (6) can cite `res:P8.S2.R05.L5` directly).

## EDITORS' ITEMS

- None remaining for `P8_S2_a`.
