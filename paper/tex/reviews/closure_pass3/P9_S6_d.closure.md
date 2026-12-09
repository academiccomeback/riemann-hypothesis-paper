# Closure report: P9_S6_d (Pass 2)

File: `paper/tex/sections/P9_S6_d.tex`. Ledger remarks before: 1 (`res:P9.S6.R12a.Rem`, 6 items); after: 0 (`res:P9.S6.R12a.Rem` rewritten as an ordinary remark "Inputs of \cref{res:P9.S6.R12a}"). Build: `P9_S6_d_close`, 36 pages (30 before Pass 2), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt; every undefined reference is in other sections.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P9.S6.R12a.Rem (i) | generic-fibre construction (`GlobalTheory.T.full_intersection_generic_bound`, 114 decls) | (4) | written: new lemma `res:P9.S6.R12a.L5` (torsion-adjoined SNC model, projective Hodge compactification over $S_0\cup S_1$, patching de Rham and Hodge--Tate eigenbundles over $S_0$, vertical defect divisors at $S_1$, block refinement and chart bundles); cited in `res:P9.S6.R12a`~(i) and `res:P9.S6.R13` Step~3 |
| res:P9.S6.R12a.Rem (ii) | cusp weight $U$, plurisubharmonicity, boundary growth, tied regularisations $S, S'$ (`GlobalTheory.T.cusp_weight_regularisations_tied`, 687 decls) | (4) | written: new lemma `res:P9.S6.R12a.L6` (chart period formula, local finiteness of $\mathrm{nz}_\sigma(I)\le 1$ and finite-max psh of $\log\det\mathrm{Gram}+U$, monodromy-limit lower bound and psh extension across punctures, log-singular and bounded mollified regularisations); cited in `res:P9.S6.R12a.L1`~(i) and `res:P9.S6.R13.Rem` |
| res:P9.S6.R12a.Rem (iii) | positivity of $\mathrm{MU}_c$ and pointwise height lower bounds (`GlobalTheory.T.exists_geometric_height_constants`, 569 decls) | (4) | written: new lemma `res:P9.S6.R12a.L7` (fibrewise nefness of $\mu_{\mathrm{tw}}(B)$ via `res:P9.S6.R08` on a flag cover, Levi splitting against $\bar{A}'$, flat-line imbalance bound, Bost maximal slope `res:P9.S6.R09`, Mertens `res:A.1.4`); cited in `res:P9.S6.R12a.L1`~(ii)(a),(b) |
| res:P9.S6.R12a.Rem (iv) | Haar-domain counting and cusp-weight integrability (`group_mean_logPlus_le` 65 decls, `cusp_weight_integrable_on_fundamental_set` 153 decls) | (4) | written: new lemma `res:P9.S6.R12a.L8` (Borel--Harish-Chandra finite covolume, isotropic short-vector count and Haar scaling with $3a_{\mathrm{cnt}}\le k_a$, quotient-measure transfer to fundamental sets and weighted mean); cited in `res:P9.S6.R12a.L1` Step~3 |
| res:P9.S6.R12a.Rem (v) | existence/independence of $L(X,B)$, mixed limits, semipositivity of $\bar N_q$, triple limit in Stokes inequality (`height_comparison_between_models`, `Giv.mixed_limit`, `NbarLeviChart.of_reg`, `abelian_cm_stokes_identity`, ~235 decls) | (4) | written: new lemma `res:P9.S6.R12a.L9` (metric-change telescoping against smooth $N_b$, local holomorphic potential for $\bar{A}'$, velocity-margin Levi absorption for $\bar N_q$, three limits $t'\downarrow 0$, $t\downarrow 0$, $m\to\infty$); cited in `res:P9.S6.R12a.L2`~(i),(iii) and `res:P9.S6.R12a.L3` Step~2 |
| res:P9.S6.R12a.Rem (vi) | common block resolution and metric-replacement relay (`good_origin_tower_height` 139 decls, `good_origin_intersection_relay` 141 decls) | (4) | written: new lemma `res:P9.S6.R12a.L10` (common normal join, level-4 Hodge--Tate matching, line isomorphism off $\beta$, slot-by-slot replacement via SNC resolution and tame defect bounds, flat-twist tower matching); cited in `res:P9.S6.R12a.L3` Step~1 |

Counts: kind (4): 6 (6 items, 0 remaining).

## CHANGED OR ADDED RESULTS

- `res:P9.S6.R12a.L5` -- added: generic-fibre construction of base component data, Hodge data, and compactification origins; first Lean root `GlobalTheory.T.full_intersection_generic_bound`.
- `res:P9.S6.R12a.L6` -- added: cusp weight, plurisubharmonicity, boundary growth, and tied regularisations $S, S'$; first Lean root `GlobalTheory.T.cusp_weight_regularisations_tied`.
- `res:P9.S6.R12a.L7` -- added: positivity of $\mathrm{MU}_c$ and pointwise height lower bounds; first Lean roots `GlobalTheory.T.intersection_degree_lower` and `GlobalTheory.T.cusp_height_upper` (inside `GlobalTheory.T.exists_geometric_height_constants`).
- `res:P9.S6.R12a.L8` -- added: Haar-domain counting and integrability of the cusp weight on fundamental sets; first Lean roots `GlobalTheory.CompanionTheory.Ar.Cusp.group_mean_logPlus_le` and `GlobalTheory.T.cusp_weight_integrable_on_fundamental_set`.
- `res:P9.S6.R12a.L9` -- added: regularised limit convergence, chartwise semipositivity of $\bar N_q$, and triple-limit Stokes inequality; first Lean roots `GlobalTheory.T.height_comparison_between_models`, `GlobalTheory.CompanionTheory.Ar.Giv.mixed_limit`, `GroundTheory.Heights2.Heights.NineStatements.NbarLeviChart.of_reg`, and `ModelDimension.abelian_cm_stokes_identity`.
- `res:P9.S6.R12a.L10` -- added: common block resolution and metric-replacement relay between tower and base models; first Lean root `LevelTowerAlt.good_origin_tower_height` (with `GlobalTheory.T.good_origin_intersection_relay`).
- `res:P9.S6.R12a.Rem` -- changed (remark, no mathematical statement): Ledger remark replaced by "Inputs of \cref{res:P9.S6.R12a}", pointing to `res:P9.S6.R12a.L5`--`L10`; label kept.
- No existing numbered statement was changed. Proof texts updated: `res:P9.S6.R12a.L1`, `L2`, `L3`, `res:P9.S6.R12a`~(i), `res:P9.S6.R13` Step~3, `res:P9.S6.R13.Rem`.

## STILL OPEN

- None. (0 Ledger remarks remain in `P9_S6_d.tex`.)

## APPENDIX A REQUESTS

(Carried forward from Pass 1; no new classical requests added in Pass 2 beyond Borel--Harish-Chandra already requested in (c) and Mertens/A.1.4, A.9.7, A.9.11, A.9.14 already in Appendix A.)

(a) Complex uniformisation of unitary PEL moduli spaces (form used in `res:P9.S6.R12.L1`). Let $E$ be a CM field with CM type $\Psi$, $(\Lambda, \langle,\rangle)$ a unimodular alternating $\cO_E$-hermitian-compatible lattice of signature $(p,q)$, $l$ a level with $M \ge 3$, $F$ a coefficient field and $Y$ the moduli scheme of principally polarised $\cO_E$-abelian varieties of signature $(p,q)$ with level-$l$ structure. For $(j,j') = (p,q)$ or $(q,p)$, the polarised $\cO_E$-lattices on $\Lambda$ with fixed form and signature $(j,j')$ along a CM labelling are parametrised, uniquely up to $\C$-linear equivalence by the identity, by the bounded symmetric domain $\mathcal B_{j,j'} = \{t \in \prod_\tau M_{j \times j'}(\C): 1 - t_\tau^* t_\tau > 0\}$, through a holomorphic family of period maps; the complex points of the abelian locus of $Y$ over each embedding $\kappa: F \to \C$ are the disjoint union, over the finitely many isomorphism classes of such lattices in the genus, of the quotients $\Gamma_k \backslash \mathcal B_{j,j'}$, $\Gamma_k$ the level subgroup of the automorphism group of $(\Lambda_k, \langle,\rangle_k)$; the abelian variety at the image of $t$ is $\C^g / \mathrm{periods}(\Lambda_k)$ with Riemann form $\langle,\rangle_k$. References: G. Shimura, "On analytic families of polarized abelian varieties and automorphic functions", Ann. of Math. 78 (1963); P. Deligne, "Travaux de Shimura", Seminaire Bourbaki, expose 389 (1971), section 4; R. Kottwitz, "Points on some Shimura varieties over finite fields", J. Amer. Math. Soc. 5 (1992), section 8; D. Mumford, Abelian varieties, sections 1--2.

(b) Unimodular hermitian lattices over unramified local extensions (used in Step 2(c) of R13). Let $K$ be a non-archimedean local field of residue characteristic possibly $2$ and $L/K$ an unramified quadratic extension. Two unimodular hermitian $\cO_L$-lattices of the same rank are isometric. Reference: R. Jacobowitz, "Hermitian forms over local fields", Amer. J. Math. 84 (1962). (Could be added to A.4.3 as a part (e).)

(c) Finite covolume of arithmetic subgroups (used in Step 3 of R13 and `res:P9.S6.R12a.L8`). An arithmetic subgroup of a semisimple algebraic group over $\Q$ has finite covolume in its group of real points; in the form used: an arithmetic subgroup $\Gamma$ of $\U(p,q)^\Psi$ (the level group $\Gamma_k$ of a unitary PEL datum) has a fundamental set in the bounded symmetric domain of finite invariant volume. Reference: A. Borel and Harish-Chandra, "Arithmetic subgroups of algebraic groups", Ann. of Math. 75 (1962). (Possibly already contained in A.6.3; if so, cite A.6.3.)

(d) The bounded symmetric domain of $\U(p,q)$ (used in Step 1 of R13). $G = \U(p,q)$ acts on $\mathcal B = \{Z \in M_{p \times q}(\C): 1_q - Z^* Z > 0\}$ by generalised Moebius transformations, transitively, with stabiliser of $0$ equal to $\U(p) \times \U(q)$; for $g \in G$ the potential $\phi(Z) = -\log\det(1 - Z^* Z)$ changes by the real part of a holomorphic function, so the measure $\det(1 - Z^* Z)^{-(p+q)} dZ$ is $G$-invariant. Reference: L.-K. Hua, Harmonic analysis of functions of several complex variables in the classical domains (AMS Translations of Mathematical Monographs 6, 1963).

(e) Constant rank theorem, countable-fibre form (used in `res:P9.S6.R12.L3`, step (6)). If $V$ is a non-empty open subset of $\C^e$ and $\Phi: V \to \C^m$ is holomorphic with countable fibres, then the differential of $\Phi$ is injective at some point of $V$. Reference: R. Gunning and H. Rossi, Analytic functions of several complex variables, chapter on the implicit function theorem. Suggested place: A.1.6.

(f) Generation of $\SU$ of an isotropic hermitian form by Eichler transformations (used in `res:P9.S6.R13.L1`, step (3)). Let $E/F$ be a quadratic extension of number fields and $J$ a non-degenerate isotropic hermitian form; then $\SU(J)(F)$ is generated by the Eichler (Siegel) transformations attached to a hyperbolic pair, which are unipotent. Reference: G. E. Wall, "The structure of a unitary factor group", Publ. Math. IHES 1 (1959); also Hahn--O'Meara, The classical groups and K-theory. The formalization proves it (`PositivityTheory.EqVol.divisible`).

## REQUESTS TO OTHER FILES

- `reviews/label_index.tsv`: add the new labels `res:P9.S6.R12a.L5`--`res:P9.S6.R12a.L10` (file `P9_S6_d`).
- `P16_S13_a.tex` (Appendix D table): `res:P9.S6.R12a.Rem` is no longer a Ledger remark (now "Inputs of \cref{res:P9.S6.R12a}"), alongside `res:P9.S6.R12.Rem` and `res:P9.S6.R13.Rem`. New lemmas `res:P9.S6.R12a.L5`--`L10` may need rows if the table lists all results.
- `P16_S15.tex`: the Ledger census for Part 9 should count 0 Ledger remarks in `P9_S6_d`.
- `P15_S4.tex`, `P15_S1.tex`, `P15_S6.tex`: see APPENDIX A REQUESTS (b), (c), (e), (f).

## EDITORS' ITEMS

- None.
