# Closure report: P7_S7_b (closing editor, Pass 2, job P7_S6_c+2)

Ledger remarks before: 1 (`res:P7.S7.R38.Ledger`, 4 open entries: L9, L10, L19(iii), L13(b)). After: 0 (all 4 entries closed in full; label `res:P7.S7.R38.Ledger` kept on the ordinary remark titled "Completeness of the proof" because `P16_S15.tex` cites it). Build `P7_S7_b_close`: OK, 36 pages (was 27; +9 pages), 0 undefined control sequences, 0 multiply defined labels, 13 undefined references (all to labels of other sections present in `label_index.tsv`: `res:A.3.4` and `res:P7.S7.R40.L21`, `res:P7.S7.R40.L22`), 28 overfull boxes > 10pt. All new Lean names checked in `decls`.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P7.S7.R38.Ledger | (1) L9: $\Gamma_z(y)(F,F')$ polynomial in $y$, degree bound, top coefficient, Mahler integrality | (4) | written: full proof of `res:P7.S7.R38.L9` (a), (b), (c) via `phi_E_pow`, `coef_PD`, `fock_expand`/`main_expand`, top-degree analysis of the explicit formula, `FT_pow_coeff_norm`, `termF_IVPE`, and `IVP.toChoose` |
| res:P7.S7.R38.Ledger | (2) L10: graded Gram bound $\mathrm{Gr}(\mathcal L,\mathsf C,\kappa')$ via restricted saturation | (4) | written: new lemmas `res:P7.S7.R38.L21` (highest-vector projection and restricted saturation for $\mathsf K=0$ and $\mathsf K\ge1$) and `res:P7.S7.R38.L22` (graded Gram bound from restricted saturation), plus full proof of `res:P7.S7.R38.L10` |
| res:P7.S7.R38.Ledger | (3) L19(iii): integrality of isotypic projectors up to $p^{\binom{\mathsf r}{2}\floor{\log_p(\abs{\mathcal L}+\mathsf r-1)}}$ | (4) | written: new lemma `res:P7.S7.R38.L20` (general $\mathfrak{gl}_n$-module type projector integrality via `res:P7.S7.R40.L21` and Schur's lemma), plus proof of `res:P7.S7.R38.L19`(iii) and the restricted-index case ($S_0=[0,\mathsf r)\setminus\{\mathsf r-1\}$) |
| res:P7.S7.R38.Ledger | (4) L13(b): tie operators $\mathscr S_\lambda,\mathscr Q_\lambda$, denominators, adjunction, commutation, rank bound | (4) | written: full proof of `res:P7.S7.R38.L13`(b) via `projC`, `gamma_zero_integral`, Smith diagonalization, `GlX.eqExt`, slicewise extension, `int_main`, and `GlX.form_zero` |

Counts by kind: (1) 0, (2) 0, (3) 0, (4) 4, (5) 0.

## CHANGED OR ADDED RESULTS

- `res:P7.S7.R38.L9`: statement unchanged; full proof of (a), (b), (c) added (replacing the Pass 1 Status paragraph).
- `res:P7.S7.R38.L21` added (placed before `L10`): highest-vector projection $\Pi_{\mathrm{hw}}$ onto $\mathcal X_{\mathrm{hw}}(\mathcal L;\mathsf C,w)$ with denominator $p^{(\mathsf K+1)e_1}$ ($\mathsf K\ge1$), and restricted saturation from $\mathcal X_{\mathrm{free}}(\mathcal L;\mathsf C)\cap R^{\Z}_{\mathsf K+1}$ to $\mathcal Y^{\Z}(\mathcal L;\mathsf C)$ with exponent $0$ ($\mathsf K=0$) or $c_0=2\binom{\mathsf r}{2}\floor{\log_p(4\abs{\mathcal L}+\mathsf r-1)}$ ($\mathsf K\ge1$). Verified against `HighestVectorProjectionPos`, `ResSatLZero`, `ResSatLThm` via `rhq.py sig`/`src`.
- `res:P7.S7.R38.L22` added (placed before `L10`): graded Gram bound $\mathrm{Gr}(\mathcal L,\mathsf C,\kappa')$ deduced from restricted saturation on $\mathcal L^{(-e)}$ and $((\mathsf K+5)e_1+2c_0)\le\kappa'$ (or $(\mathsf K+3)e_1+2c_0\le\kappa'$ for $\mathsf K\ge1$). Verified against `GradedBoundOfSaturation` and `GradedPieceBound` via `rhq.py sig`/`src`.
- `res:P7.S7.R38.L10`: statement unchanged; full proof added via `L21` and `L22` (replacing the Pass 1 Status paragraph).
- `res:P7.S7.R38.L20` added (placed before `L19`): integral type projectors $Q_\lambda$ on a $\mathfrak{gl}_n$-module $\mathcal V$ with finite-dimensional stable $\mathcal X$, weight-difference bound $l$, and $\Z_p$-lattice $M$ closed under weight projections, divided powers, and integral basis coordinates on stable subspaces of $\mathcal X$, with denominator $p^{\binom{n}{2}\floor{\log_p(l+n-1)}}$. Verified against `TypeInt` and `LatData` via `rhq.py sig`/`src`.
- `res:P7.S7.R38.L19`: statement unchanged; proof of (iii) and of the restricted-index case added via `L20` (replacing the Pass 1 Status paragraph).
- `res:P7.S7.R38.L13`: statement unchanged; full proof of (b) added (replacing the Pass 1 Status paragraph).
- `res:P7.S7.R38.Ledger`: label kept; converted from a Ledger remark into an ordinary remark titled "Completeness of the proof".

## STILL OPEN

None.

## APPENDIX A REQUESTS

Carried forward from Pass 1 (no new Appendix A requests in Pass 2):

**Complete reducibility and highest weights for gl_r in characteristic 0.** Let $k$ be a field of characteristic $0$, $r\ge1$, and $W$ a finite-dimensional module over $\mathfrak{gl}_r(k)$ on which the diagonal matrix units $E_{aa}$ act diagonalizably with eigenvalues in $\Z$ (weights $\mu\in\Z^r$; $\nu\preccurlyeq\mu$ means that $\mu-\nu$ is a sum of vectors $\varepsilon_a-\varepsilon_b$ with $a<b$; $\mu$ is dominant if $\mu_1\ge\dots\ge\mu_r$). Then:
(a) $W$ is a direct sum of irreducible submodules.
(b) Every irreducible submodule $U$ contains a nonzero weight vector $h$ killed by all $E_{ab}$ with $a<b$, unique up to scalars; its weight $\mu$ is dominant; $U$ is spanned by the vectors $E_{b_1a_1}\cdots E_{b_ka_k}h$ with $a_j<b_j$; every weight $\nu$ of $U$ satisfies $\nu\preccurlyeq\mu$, and the $\mu$-weight space of $U$ is $k h$. A nonzero weight vector of $W$ killed by all $E_{ab}$ ($a<b$) generates an irreducible submodule.
(c) Two irreducible submodules with the same highest weight are isomorphic, by an isomorphism matching their highest-weight vectors.
(d) The Casimir element $\sum_{a,b}E_{ab}E_{ba}$ is central and acts on $U$ by $\sum_a\mu_a^2+\sum_{a<b}(\mu_a-\mu_b)$.
References: N. Jacobson, *Lie Algebras*, Chapter III (Weyl's theorem on complete reducibility over fields of characteristic 0) and Chapter VII (representations of split semisimple Lie algebras); J. E. Humphreys, *Introduction to Lie Algebras and Representation Theory*, \S6 (Weyl's theorem) and \S\S20--21 (standard cyclic modules; finite-dimensional modules), applied to $\mathfrak{gl}_r=\mathfrak{sl}_r\oplus k\cdot1$ (split over $\Q_p$). In the formalization these facts are proved from scratch for the actions used (`Formalism.CountingSumsFrames.GlX.span_hw`, `Formalism.CountingSumsFrames.exists_pi`, `Formalism.CountingSumsFrames.GlX.exists_theta`, `Formalism.GM.DimensionMonotonicity.GlW.dom_of_hwmod`, `Formalism.GM.DimensionMonotonicity.GlW.Cas_gS`).

## REQUESTS TO OTHER FILES

- `P15` (Appendix A): carried forward from Pass 1 — add the complete reducibility and highest-weight entry above so `res:P7.S7.R38.L17` can cite it by `\cref` instead of textbooks.
- `P16_S15.tex` (Appendix D): remove or update the Ledger table entry for `res:P7.S7.R38.Ledger`; it is no longer an open Ledger remark.

## EDITORS' ITEMS

- Review response 2 ("the unit is not finished in the sense of W5"): now fully resolved (L9, L10, L19(iii), and L13(b) all proved on the page).
- Pass 1 items (Review response 5, Review response 11, Evidence notation list): preserved unchanged; new local symbols (`L20`, `L21`, `L22`: $\mathcal X_{\mathrm{free}}$, $\mathcal X_{\mathrm{hw}}$, $\mathcal Y^{\ne\mathsf r-1}_{J,M}$, $\mathcal W_{\mathrm{tot}}$, $\mathcal M_{\mathrm{in}}$, $\Pi_{\mathrm{hw}}$, $Q_\lambda$, $\widetilde E_{ab}$, $\widetilde M$) follow the Conventions paragraph (`a,b,j,k,l` indices/counts only; `f,u,x` bound elements only; `c(.)`, `\kappa`, `G`, `D`, `S_\lambda` not reused globally).
