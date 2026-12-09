# Stage D Appendix A Audit: `P15_S11` (Appendix A.11)

## SUMMARY

- **Target file:** `paper/tex/sections/P15_S11.tex` (Appendix A.11).
- **Entry numbering & metadata guard:** All existing labels `res:A.11.1` through `res:A.11.10` (plus `res:A.11.6.L1`--`L4` and remarks), all `\Origin` marks, and all `\Lean` lines are preserved intact.
- **Scope audited:** All 3 entries added on 2 Dec 2026 (`res:A.11.8`, `res:A.11.9`, `res:A.11.10`) checked for mathematical rigor, edge cases, Lean alignment, and exact match against every citing site in `paper/tex/sections/*.tex`, together with the linked Euler system hypothesis in `res:A.11.6` (and Step 3 of `res:A.11.6.L4`) invoked downstream of `res:A.11.10`.
- **Outcome:** 2 of the 3 Task (i) entries `EXACT` (`res:A.11.8`, `res:A.11.9`), 1 Task (i) entry `REVISED` (`res:A.11.10`), plus matching `surjective homomorphism` harmonization in linked `res:A.11.6` and `res:A.11.6.L4` (proof); 0 new entries added, 0 entries unchecked.
- **Compilation:** `python build_section.py sections/P15_S11.tex --name P15_S11_stD` succeeded: 15 pages, `0` undefined control sequences, `0` multiply defined labels, `0` `Missing character:` lines, `0` non-ASCII lines (the 2 overfull boxes `> 10pt` are pre-existing in `res:A.11.1` and `res:A.11.2`).

## TASK (i): 2-DEC ENTRIES AUDIT

| Label | Verdict | Citing check & notes |
|---|---|---|
| `res:A.11.8` | `EXACT` | Sound general graded commutativity of continuous 1-cocycle cup products: verified 2-cocycle identities, explicit coboundary identity $(\alpha\cup\beta)(g,h)+(\beta\cup'\alpha)(g,h)=g\phi(h)-\phi(gh)+\phi(g)$ for $\phi(g)=-\langle\alpha(g),\beta(g)\rangle$, continuity (and local constancy for discrete $M''$), and Hausdorffness + continuous $G$-action on $M''/H$ for closed $G$-stable $H\le M''$ (open quotient map). Cited at `P11_S2_d.tex:45` (`res:P11.S2.R17.L1`, discrete pairing $\Lambda/\varpi^{\mathsf k}\Lambda\times\Lambda'/\varpi^{\mathsf k}\Lambda'\to\mathcal L(1)/\cO(1)$) and `P11_S3_d.tex:171` (`res:P11.S3.R14.L5` clause (W4), continuous discrete $\times$ compact pairing $M_0\times T'\to(\mathcal K/\cO)(1)$); matches all 4 Lean roots (`GlobalTheory.T.finite_level_cup_swap_coboundary_iff`, `GlobalTheory.BKFinLevel.cobO_cupLD_ioL_iff`, `GlobalTheory.BKSwapCup.cobO_swap`, `ReciprocityTheory.ChartRestriction.T2.pr_eq_zero_of_swap_cob`). |
| `res:A.11.9` | `EXACT` | Sound Grothendieck pro-representability on torsion modules over a complete noetherian local ring $R$ with finite residue field $\kappa$: verified full proof from (i)--(iii) including $R$-linearity of isomorphisms, finite length $\iff$ finite $\iff$ finitely generated torsion, maximal-order minimal pairs $(X_n,\xi_n)$ with $X_1\cong\kappa^N$ ($N=\dim_\kappa\mathcal F(\kappa)$) and $\ker(X_{n+1}\twoheadrightarrow X_n)=\mathfrak m_R^n X_{n+1}$, $\mathfrak m_R$-adic completeness giving $\ker p_n=\mathsf N+\mathfrak m_R^n R^N$ for $\mathsf N\subseteq\mathfrak m_R R^N$, extension to all torsion modules via (i)--(ii), and edge cases $N=0$ and $\mathfrak m_R=0$. Cited at `P11_S4_a.tex:109` (`res:P11.S4.R10.L2`), which uses $\mathsf N\subseteq\mathfrak m_{\mathcal R}\mathcal R^N$ and $\abs{\mathcal F(\F)}=\abs{\F}^N$; matches Lean `GlobalTheory.SelFun.Level.level`, `GlobalTheory.KRep.assemble`, `GlobalTheory.KRep.kernelRep`. |
| `res:A.11.10` | `REVISED` | Mathematically sound form of Kato's Euler system for ordinary weight-$(2i+1)$ newforms (verified geometric Frobenius $\sigma^{-1}$ giving $p^{2i}$, Hodge--Tate weights and unramified quotient on $I_B$ via (S3), Euler-factor congruence $\det(I_2-W^*(1)(\sigma^{-1}))\equiv\det(W(\sigma)-I_2)\pmod{\ell^{\mathsf n}}$, and automatic $L$-value non-vanishing at $s=i+1=(k+1)/2$). Cited at `P12_S7.tex:176,180,203` (`res:P12.S7.R07`, `rem:P12.S7.R07.ledger`, `res:P12.S7.R01.L1`) and `P15_S11.tex:181` (`res:A.11.6` Comparison); checked against Lean `GlobalTheory.Ord2.{ZetaUr, Nf, SrcUr, ES, Tame}` and `UpperTheory.V.Af.{Newform, Newform.Att, Newform.heckePoly}`. **Flaws/ambiguities fixed:** (1) replaced `every surjection` $\psi\colon G_\Q\to\Z/\ell^{\mathsf n}\Z$ with `every surjective homomorphism` $\psi\colon G_\Q\to\Z/\ell^{\mathsf n}\Z$ (shifted cocycle condition (1) fails associativity unless $\psi$ is a group homomorphism, and Lean `ES` requires `G ℚ Ω →* Multiplicative (ZMod (l ^ n))`), and harmonized the same phrase in `res:A.11.6` (statement) and `res:A.11.6.L4` (Step 3 proof) so the `res:A.11.10` $\to$ `res:A.11.6` handoff used in `res:P12.S7.R01.L1` has zero mismatch; (2) clarified in `(S3)` `for this same character` $\chi$ so the shared existential scope of $\chi$ across `(S2)`--`(S3)` is unambiguous (for dihedral $W\cong W\otimes(\cdot/\ell)$, two characters satisfy `(S2)` but only one satisfies `(S3)`); (3) added `($M_{\mathsf g}\ge 1$)` and wrote $\det(X I_2-W'(\sigma^{-1}))$. |

## TASK (ii)-(iv): PROPOSALS & STATEMENTS TO REVIEW

- **`not_written` in `map_A11.json` (Task ii):** None (`"not_written": []`, `"amend_reports": []`).
- **Pass 3 `## APPENDIX A REQUESTS` routed to A.11 (Task ii):** None.
- **`P6_S9_b` Pass 2 proposals routed to A.11 (Task iii):** None.
- **`## STATEMENTS TO REVIEW` from `citations_A6_A11.md` (Task iv):** All 4 numbered items (`res:A.6.8`(b), `res:A.6.7`(b), `res:A.6.2`(a), `res:A.6.1`(b)) and all 3 noted requests (`P6_S8_b`, `P6_S8_c`, `P9_S6_d`) concern **Appendix A.6 (`P15_S6.tex`)**, not Appendix A.11. No item in `## STATEMENTS TO REVIEW` pertains to `P15_S11.tex`. (Note: under `Attributions`, `citations_A6_A11.md` remarks that Borel--Wallach Ch. VII treats cocompact subgroups while `res:A.11.7` applies to non-cocompact $\GL_{\mathsf a}(E)$; `res:A.11.7` already cites Borel 1983 alongside Borel--Wallach, so no edit is needed.)

## TASK (v): EXTRA UNCHECKED STATEMENTS

None routed to `P15_S11.tex`.

## CHANGED OR ADDED RESULTS

res:A.11.6
res:A.11.6.L4
res:A.11.10
