# Stage D Appendix A Audit: `P15_S1` (Appendix A.1)

## SUMMARY

- **Target file:** `paper/tex/sections/P15_S1.tex` (Appendix A.1).
- **Guard check:** Lines 1–187 (`res:A.1.1` through `res:A.1.7`, including `\Lean` lines and proofs, 44,737 bytes) are preserved **byte-for-byte** (verified mechanically against `build/scratch_stageD_P15_S1/P15_S1.tex.orig`).
- **Scope audited:** All 10 entries added on 2 Dec 2026 (`res:A.1.8`–`res:A.1.17`) checked for mathematical rigor, edge cases, Lean alignment, and match against **every** citing site in `paper/tex/sections/*.tex` (including additional citing sites not listed in `map_A1.json`).
- **Outcome:** 9 entries `EXACT`, 1 entry `REVISED` (`res:A.1.11`), 0 new entries added, 0 entries unchecked.
- **Compilation:** `python build_section.py sections/P15_S1.tex --name P15_S1_stD` succeeded: 19 pages, 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character:` lines, 0 overfull boxes > 10pt (max 4pt).

## TASK (i): 2-DEC ENTRIES AUDIT

| Label | Verdict | Citing check & notes |
|---|---|---|
| `res:A.1.8` | `EXACT` | Sound complex Stone–Weierstrass on compact Hausdorff $X$ (even $X=\emptyset$ under $\norm\cdot_\infty \ge 0$). Cited at `P6_S8_b.tex:260` (`res:P6.S8.R02.L10`) for the polynomial subalgebra of $C(K_\varsigma)$; exact match. |
| `res:A.1.9` | `EXACT` | Sound lattice-torus Fourier inversion for continuous $\Lambda$-periodic $F$ with $\sum_{\mu\in\Lambda^*}\abs{c_\mu}<\infty$ ($F$ bounded hence integrable on any a.e. fundamental domain $D$ of finite covolume; $\dim V=0$ also holds). Cited at `P8_S5_d.tex:89` (`res:P8.S5.R07.L1` step (vi)); matches Lean `Formalism.H.LatticeFourierSeries`. |
| `res:A.1.10` | `EXACT` | Sound Gaussian Poisson summation identity (verified sign $+2\pi\mathrm i\,\mu\cdot Bw$, self-duality of $e^{-\pi\abs{\cdot}^2}$, dual lattice $B^{-\top}\Z^{\mathsf g}$, covolume $\abs{\det B}$) and resulting upper bound. Cited at `P9_S6_c.tex:262` (`res:P9.S6.R09.L6`, $\mathsf g\ge 1$); matches Lean `GroundTheory.Heights₂.Heights.GaussPoissonBound.Statement`. |
| `res:A.1.11` | `REVISED` | Parts (a)–(d) mathematically sound and match `P9_S1_c.tex:258,264,322` (`res:P9.S1.R23.L5`, `res:P9.S1.R23.L2`), `P9_S6_d.tex:77` (`res:P9.S6.R12.L3`), and `P8_S5_b.tex:317` (`res:P8.S5.R24.L3`). **Defect found at extra citing site `P8_S5_b.tex:295` (`res:P8.S5.R24.L12`):** cites `\cref{res:A.1.11}` specifically for the **inverse function theorem**, which was nowhere stated in Appendix A (only used inside the proof of (d)); `P9_S1_c.tex:268` also uses the holomorphic inverse function theorem. **Fix:** appended part `(f)` (real $C^1$ and holomorphic inverse function theorem, keeping `(a)`–`(e)` and all `\label`/`\Origin`/`\Lean` lines intact), proved `(f)` via Rudin PMA 3rd ed. Ch. 9 Theorem 9.24 (verified) plus `(e)`, updated `(d)`'s proof to call `(f)`, tightened `(e)` from "between open subsets of $\R^{2N}$" to "As a map $U\to\R^{2N}$" with similarity to upper triangular matrices made explicit in `(e)`'s proof, and updated line 189 to note Part VIII, Section 5. |
| `res:A.1.12` | `EXACT` | Sound ball volume $\pi^{\mathsf n}\varrho^{2\mathsf n}/\mathsf n!$ and harmonic/holomorphic mean-value identity and $L^N$ inequality on open balls $B\subset\C^{\mathsf n}$ (dominated convergence as $\varrho'\uparrow\varrho$ handles open-ball integrability cleanly). Cited at `P13_S2_a.tex:407` (`res:P13.S2.R10.L6`, $\mathsf n\ge 1$, $N=2$); matches Lean `GlobalTheory.norm_pow_le_factorial_div_mul_integral_ball` and `volume_ball_complex`. |
| `res:A.1.13` | `EXACT` | Sound Phragm\'en--Lindel\"of on a closed vertical strip $S$ for continuous bounded functions holomorphic in the interior: (a) max form (verified $C>0$, $C=0$, $C<0$) and (b) Hadamard three lines (exponents verified at $\sigma_1,\sigma_2$). Cited at `P13_S5_c.tex:140` (`res:P13.S5.R11.L15`); matches Lean `GlobalTheory.HeckeLOneBound.pl_strip`. |
| `res:A.1.14` | `EXACT` | Sound Riesz representation for bounded sesquilinear forms and operator-valued integral representation (verified conjugate-linearity in the first variable throughout statement and proof; measurability and integrability of $\Theta(g)\langle v,U(g)w\rangle$ follow from $\Theta\in L^1$, $\norm{U(g)}\le 1$ and weak measurability). Cited at `P14_S2_n.tex:134` (`res:P14.S2.R31m.L3` (I3)); exact match. |
| `res:A.1.15` | `EXACT` | Sound von Neumann theorem on $T^*T$ for closed densely defined $T$ (verified conjugate-linear-in-first-variable adjoint definition and domain characterization) and unitary intertwining under $U(\operatorname{dom}(T))=\operatorname{dom}(T)$ and $\norm{TUv}=\norm{Tv}$ (verified polarization, $U^{-1}$ symmetry, domain equality $U(\operatorname{dom}(T^*T))=\operatorname{dom}(T^*T)$, and spectral-projection commutation). Cited at `P6_S9_b.tex:215` (`res:P6.S9.R06.L14` Step 1), where $\operatorname{dom}(\bar A)$ is $\sigma_\tau$-stable for the whole group; exact match. |
| `res:A.1.16` | `EXACT` | Sound Lagrange four-square theorem for all integers $N\ge 0$ with $y_1,y_2,y_3,y_4\ge 0$. Cited at `P7_S5_f.tex:84` (`res:P7.S5.R20.L5` Step 7) and also at `P7_S5_d.tex:353` (`res:P7.S5.R13.L25`, where Lean `Formalism.L2.Th1.H.gaussSumEighthPower` also calls `Nat.sum_four_squares`); exact match at both sites. |
| `res:A.1.17` | `EXACT` | Sound Rosser--Schoenfeld explicit prime bound $\pi(y)<1.25506\,y/\log y$ for all real $y>1$ (maximum of $\pi(y)\log y/y$ is at $y=113$, $\approx 1.255059$; holds strictly on $(1,2)$ since $\pi(y)=0$) and weaker $1.26$ form. Cited at `P13_S4_g.tex:300` (`res:P13.S4.R47.L7`) discharging the hypothesis of `res:P13.S4.R47.L15` (`P13_S4_g.tex:254,275`); matches Lean `PrimeCountingBound` / `prime_count_bound_rs`. |

## TASK (ii)-(iv): PROPOSALS & STATEMENTS TO REVIEW

- **`not_written` in `map_A1.json` (Task ii):** None (`"not_written": []`, `"amend_reports": []`).
- **Pass 3 `## APPENDIX A REQUESTS` routed to A.1 (Task ii):** None. (Note: `citations_A1_A2.md` recorded that `P9_S6_d`'s earlier request (e) for the countable-fibre constant rank theorem is already served by `res:A.1.11` (b).)
- **`P6_S9_b` Pass 2 proposals routed to A.1 (Task iii):** None.
- **`## STATEMENTS TO REVIEW` from `citations_A1_A2.md` (Task iv):** The single item listed (`#1`) concerns **`res:A.2.4 (a)` in `P15_S2.tex` (Appendix A.2)** and its use in `rem:P14.S3.R02d.ledger` (`P14_S3_a.tex`), specifically the density exponent $2(1-\sigma)/\sigma$ misattributed to Huxley. It does not pertain to Appendix A.1 (`P15_S1.tex`); no action taken in `P15_S1.tex`.

## TASK (v): EXTRA UNCHECKED STATEMENTS

None routed to `P15_S1.tex`.

## CHANGED OR ADDED RESULTS

res:A.1.11
