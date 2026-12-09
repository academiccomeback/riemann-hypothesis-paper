# Closure report (Pass 2): P7_S6_b (unit P7.S6.R12, lemmas L1 to L7)

File: `paper/tex/sections/P7_S6_b.tex`. Build `P7_S6_b_close`: OK, 19 pages (15 before), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 5pt); all `\cref` targets are in the file, in `reviews/label_index.tsv`, or in `P7_S5_f.tex` (`res:P7.S5.R20.L7`, `res:P7.S5.R20.L10`). Ledger remarks: 1 before, 0 after.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| `res:P7.S6.R12.Ledger` | (1) `fivePointLaws_trueChains` (1,961 decls), incl. `MomTop.jetMoments` (1,599 decls) | 4 (chain of intermediate statements) / 2 (`res:A.8.2`, `res:A.8.3`, `res:A.8.5`, Jantzen) | written: new lemmas `res:P7.S6.R12.L5` (4-link chain of `JetMoments` using `exists_per`, `transPrime_int`, `moments_fin`, `jetMoments_of_unitPeriod`, `res:P7.S5.R20.L7`, `res:P7.S5.R20.L10`) and `res:P7.S6.R12.L6` (`dat`, `split`, `sees`, and all five kernel laws `(KerEq)`--`(KerP)` using `L5` and closed-lowest-alcove simplicity) |
| `res:P7.S6.R12.Ledger` | (2) five laws => stability package (`sharpBound_stability_latticeColumnChain`, 324 decls) | 4 | written: new lemma `res:P7.S6.R12.L7`, proving `(F1)`--`(U)` in 6 steps (`PtModel`/`Real`, `Coord`/`valB`, `KerPt` + law transfers, `formsStable_of_tgtEq`, `levelChainUOperatorCommutation_of_pointPairLaw`, `UKS.ukSharp` + `wtBounds_of_nonneg`); `res:P7.S6.R12.L3`~(iv) now cites `L6` and `L7` |

## CHANGED OR ADDED RESULTS

- `res:P7.S6.R12.L5` added: Integral $p$-adic moments of kernel jets at level primes (the 4-link chain for `GlobalTheory.MomTop.jetMoments`).
- `res:P7.S6.R12.L6` added: The five kernel laws at true chains (`GlobalTheory.T.fivePointLaws_trueChains`).
- `res:P7.S6.R12.L7` added: The stability package from the five kernel laws (`GlobalTheory.LvT.Built.Assemble.sharpBound_stability_latticeColumnChain`).

Unchanged statements: `res:P7.S6.R12.L1`, `res:P7.S6.R12.L2`, `res:P7.S6.R12.L4`, `res:P7.S6.R12.L3`, `res:P7.S6.R12`.
Proofs changed: `res:P7.S6.R12.L3` (item (iv) now cites `L6` and `L7`) and `rem:P7.S6.R12.cmp`~(4) (now cites `L7`).
Removed: `res:P7.S6.R12.Ledger` (all items resolved).

## STILL OPEN

None (0 Ledger remarks remain in `P7_S6_b.tex`).

## APPENDIX A REQUESTS

Carried forward from Pass 1:
1. Simplicity of the induced module $H^0(\lambda)$ in the closed lowest alcove: Let $p$ be a prime, $k$ a field of characteristic $p$, $N \ge 1$, and $\lambda = (\lambda_1 \ge \dots \ge \lambda_N) \in \Z^N$ a dominant weight of $\GL_N$ such that $\lambda_a - \lambda_b + (b - a) \le p$ for all $1 \le a < b \le N$ (equivalently $\langle \lambda + \rho, \alpha^\vee \rangle \le p$ for every positive root $\alpha$). Then the induced module $H^0(\lambda) = \operatorname{ind}_B^G(\lambda)$ of $G = \GL_N$ over $k$ (realised after twisting by a determinant power as $\nabla(\lambda) \subset k[x_{ab} : 1 \le a, b \le N]$) is non-zero and simple as a $G$-module (`GlobalTheory.Published.IsGLSubmodule`). Reference: J. C. Jantzen, *Representations of Algebraic Groups*, 2nd ed., Math. Surveys and Monographs 107, AMS, 2003, Part II, Chapters 5 and 6. Proved from scratch in Lean (`GlobalTheory.Alc.inducedSimpleLowestAlcove`, `GlobalTheory.T.weylModule_simple_closedLowestAlcove`). Used in `res:P7.S6.R12.L6` (`(KerBar)` and `(KerP)`) and per the blueprint also in `P9.S9.R12`.

No new Appendix A entries are needed beyond Pass 1 (`res:A.8.2`, `res:A.8.3`, `res:A.8.5` are already in Appendix A).

## REQUESTS TO OTHER FILES

- `P16_S15.tex` (line 111): update/remove the citation to `res:P7.S6.R12.Ledger`, which is now resolved and removed.
- Carried forward from Pass 1: `P14_S2_j.tex` (`rem:P14.S2.R31b.ledger`) regarding step-0 properties of twisted column chains; `P15` Appendix A regarding `GlobalTheory.Published.InducedSimpleLowestAlcove`.

## EDITORS' ITEMS

- Pass 1 editors' items checked and unchanged (Part XIV ordering of `(c)`/`L3`; Appendix A request for `InducedSimpleLowestAlcove`; no new Part XIV forward references introduced in `L5`--`L7`).
- Page count across all three files in job `P7_S5_c+2`:
  - `P7_S5_c_close`: 26 pages (23 before; +3)
  - `P7_S5_f_close`: 25 pages (18 before; +7)
  - `P7_S6_b_close`: 19 pages (15 before; +4)
  - Total added pages: +14 across the job (within the 38-page guide).
