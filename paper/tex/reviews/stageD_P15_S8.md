# Stage D Audit Report — `P15_S8` (Appendix A.8)

## SUMMARY

All 16 in-scope entries of `E:/Riemann Hypothesis/paper/tex/sections/P15_S8.tex` were audited: all 14 entries added on 2 Dec 2026 (`res:A.8.9`–`res:A.8.22`, Task (i)), `res:A.8.4` from `citations_A3_A7_A8.md` (Task (iv)), and `res:A.8.1` via blind-first Lean unfolding (Task (v)). There were 0 `not_written` items in `map_A8.json`, 0 Pass 3 requests routed to A.8, and 0 `P6_S9_b` proposals routed to A.8.

- **Entries checked**: 16 (`res:A.8.1`, `res:A.8.4`, `res:A.8.9`–`res:A.8.22`)
- **Entries revised**: 6 (`res:A.8.1`, `res:A.8.4`, `res:A.8.9`, `res:A.8.17`, `res:A.8.21`, `res:A.8.22`)
- **Entries added**: 0
- **Not checked**: 0
- **Key mathematical fixes**:
  1. `res:A.8.1`(iii): Repaired a genuine mathematical falsehood and Lean mismatch — the previous text claimed *every* complex fibre $P_s(\C)$ ($s : M_0 \hookrightarrow \C$) has period lattice homothetic to $\Z + \Z w$, which fails whenever $h_{\Kd} > 1$ (conjugates range over all ideal classes of $\cO_{\Kd}$) and contradicted `GlobalTheory.chowla_selberg_lie_lines`. Restricted the $\Z + \Z w$ homothety to the fibre along the inclusion $M_0 \hookrightarrow \C$ and stated positivity/independence of uniformisation for $n(s) > 0$ at every $s : M_0 \hookrightarrow \C$.
  2. `res:A.8.22`: Specified **left** Haar measures $\mu, \mu'$ and **left** $G$-invariance (essential for non-unimodular $G$ or $H$ and matching Mathlib's `Measure.IsHaarMeasure` / `lintegral_mul_left_eq_self`), quotient topology and Borel $\sigma$-algebra on $G/H$, uniqueness of $\mu'$ in (b), and "compact measurable sets" for $\nu_X$.
  3. `res:A.8.4`: Replaced the unverified Mazur--Tate / Bernardi memory citation in the proof of (i) with internal cross-references to the paper's proofs (`res:P7.S5.R07.L17`–`L18`, `res:P7.S5.R08.L6`–`L8`, `res:P7.S5.R08.L1`(a)).
  4. Minor precision fixes in `res:A.8.9` (domain $z\in\C\setminus\Lambda$ for $\zeta$; cosets mod $\Lambda$ in residue sum), `res:A.8.17` ("commutative" ring in definition of $p$-ring), and `res:A.8.21` (guarding against $m_v(L_v)=0$ in the proof).
- **Build check**: `build_section.py P15_S8.tex --name P15_S8_stD` succeeded cleanly (`pages=19`, `0` undefined control sequences, `0` multiply defined labels, `0` `"Missing character:"` lines).

## TASK (i): 2-DEC ENTRIES AUDIT

| Label | Verdict | Citing check & notes |
| :--- | :--- | :--- |
| `res:A.8.9` | `REVISED` | Checked at `res:P6.S2.R06b.L1`, `L4`, `res:P7.S5.R07.L4`, `L16`, `L18`, `res:P7.S5.R08.L7`. Legendre's relation sign ($\eta(\omega_1)\omega_2-\eta(\omega_2)\omega_1=2\pi i$ for $\im(\omega_2/\omega_1)>0$), $\sigma$ addition formula, and 3-point Frobenius--Stickelberger sign all verified by contour integration / leading terms. **Fix**: restricted $\zeta(z+\omega)=\zeta(z)+\eta(\omega)$ in (b) to $z\in\C\setminus\Lambda$ (poles at $\Lambda$) and clarified in (f) that poles in a fundamental parallelogram are counted once per coset mod $\Lambda$. |
| `res:A.8.10` | `EXACT` | Checked at `res:P6.S2.R06b.L3` (i)–(iii). Uniformisation $\C/\Lambda\xrightarrow{\sim}\mathcal E(\C)$, $dz\leftrightarrow dX/Y$, addition law over $F_\Lambda=\Q(g_2,g_3)$, $l^2$ $l$-torsion points with $X$-coordinates roots of a non-zero polynomial in $F_\Lambda[X]$, and CM endomorphism $[\alpha]$ defined over $F_\Lambda(\alpha)$ with converse via $dX/Y$ are all mathematically exact and match all invocations. |
| `res:A.8.11` | `EXACT` | Checked at `res:P7.S5.R07.L19` (c)(i). Verified Taylor expansion to degree 5, Jacobi $\mathrm{sn}$ rescaling, degenerate cases ($\sinh$ at $\kappa=0$, $\tan$ at $\beta^2=4\kappa$), and formal power series transfer over any field of char $0$. Matches `L19` with $(\beta,\kappa)=(3e_1,\kappa)$. |
| `res:A.8.12` | `EXACT` | Checked at `res:P14.S2.R34.L4` step (1)(iv) and Lean `GlobalTheory.Mem.DiscRoot.discField_eq_torsionField` / `twelfth_root_mem` (`DiscFieldEqTorsionField.lean`). All hypotheses present (arbitrary subfield $F\subseteq\C$, general Weierstrass equation over $F$ with $\Delta(A)\ne 0$); $F(A[4])$ contains fourth roots and $F(A[3])$ cube roots of $\Delta(A)$, yielding all twelfth roots and $\mu_{12}$ in $F(A[12])$. |
| `res:A.8.13` | `EXACT` | Checked at `res:P13.S2.R10.L8`, `L9` and Lean `GlobalTheory.IndefiniteRowSideFullHecke.ThetaConstantWeber` (`ThetaConstantWeber.lean`). Verified (i)–(iv) via $q$-expansions, asymptotics as $\im\tau\to\infty$, and Vieta relations for the Weber cubic. Confirmed `P13_S2_a.tex` line 519 already has the corrected $j=(\mathfrak f^{24}-16)^3/\mathfrak f^{24}$. |
| `res:A.8.14` | `EXACT` | Checked at `res:P7.S2.R07`. Universal integrality of $\mathcal F_W$ and $[m]_W$ over $\Z[a_1,\dots,a_6]$ in (a) and height $h\in\{1,2\}$ over any field $\Bbbk$ of char $p>0$ with $\Delta\ne 0$ ($g\in\Bbbk[[T]]$, $h=2\iff$ supersingular) in (b) are exact and match `R07` ($t=-x/Y$ on short Weierstrass curve over $\cO_{\C_p}$, $p\ge 5$). |
| `res:A.8.15` | `EXACT` | Checked at `res:P7.S4.R09.L5`, `L6` and Lean `Formalism.DworkPowerSeriesWeights.residuallyGenericExists` (`GField.lean`). Gauss's lemma, extension to $\Bbbk(\mathbf X)$, and char-0 reduction criterion in (a)–(c) are complete (no completeness assumption needed on $\Bbbk$) and match `L5`/`L6`. |
| `res:A.8.16` | `EXACT` | Checked at `res:P7.S7.R40.L30` (a) and Lean `Formalism.MainNotions.G.Joints.F1.plog_mul`. Convergence and additivity of $\log_p$ hold on $1+p\Z_p$ for every prime $p$ including $p=2$ (since $v_p((x-1)^{k+1}/(k+1))\ge k+1-\log_p(k+1)\to\infty$). Exact match. |
| `res:A.8.17` | `REVISED` | Checked at `res:P7.S5.R19.L5` (i) and `res:P7.S7.R40.L16`. All five parts (a)–(e) verified (automatic $p$-adic continuity of ring homomorphisms in (c); boundedness hypothesis $\abs{\iota(x)}\le 1$ in (e) is essential and present). **Fix**: added missing `commutative` hypothesis on $A$ in the definition of $p$-ring (perfection of $A/pA$ presupposes commutativity). |
| `res:A.8.18` | `EXACT` | Checked at `res:P7.S6.R12.L6`, `res:P9.S9.R12` (which already cites `res:A.8.18`), and Lean `InducedSimpleLowestAlcove`, `IsGLSubmodule`, `sqAct`, `rowAct`. Sharp closed-alcove boundary $\lambda_a-\lambda_b+(b-a)\le p$, left action $(g\cdot f)(Z)=\det(g)^{\lambda_{N-1}}f(g^{\mathsf T}Z)$, and simplicity over arbitrary char-$p$ fields $\Bbbk$ all verified. |
| `res:A.8.19` | `EXACT` | Checked at `res:P13.S4.R29.L11` (b), `L13` (d) and Lean `ClosedEqNabla`. Verified (i)–(iii) including edge cases $r=0$, $n=0$, $\nu=0$; polarisation operators $E_{ac}$ kill $hw_\nu$ for $a<c$ and uniquely isolate $hw_\nu$ in row weight $(\nu,0^{r-n})$. |
| `res:A.8.20` | `EXACT` | Checked at `res:P13.S4.R29.L14` (a) and Lean `Formalism.CohomologicalDescent.LP.Pieri`. Diagonalisability of every $T_{aa}$ over $\Bbbk$ forces central element $\sum_a T_{aa}$ to be diagonalisable (giving complete reducibility over $\mathfrak{gl}_N(\Bbbk)$) and forces every irreducible summand to have a $\Bbbk$-rational highest weight vector (hence $M\cong L(\kappa)^{\oplus m}$). Casimir formula, Pieri rule, and arbitrary-$U$ tower decomposition (c) verified. |
| `res:A.8.21` | `REVISED` | Checked at `res:P8.S5.R24.L8` (i) Case 2 and Lean `PI.VolStabS.RPAbs` / `rpAbs_holds` (`RpAbsHolds.lean`). Statement is completely sound ($\sigma$-finiteness holds because $I$ is countable so $\mathcal R=\bigcup_T \mathcal R_T$ is a countable union of $\sigma$-finite measurable sets and $\mathcal R^c$ is null; clauses (a)–(c) hold even when tail products vanish). **Fix**: guarded the proof against dividing by $m_v(L_v)=0$ by noting that the piece on $\{x_v\in L_v\text{ for }v\notin T\}$ is $0$ whenever $\prod_{v\notin T}m_v(L_v)=0$. |
| `res:A.8.22` | `REVISED` | Checked at `res:P8.S5.R06.L2` (a) and Lean `PI.VolStabS.weil_orbit_u` (`ExStabU.lean`). **Fix**: specified **left** Haar measures $\mu$ on $G$ and $\mu'$ on $H$ and **left** $G$-invariance of $\nu, \nu_X$ (required for non-unimodular $G, H$ so that $\int_H f(gh)\,d\mu'(h)$ depends only on $gH$ and Weil's formula holds; matches `Measure.IsHaarMeasure` / `lintegral_mul_left_eq_self` in Lean), specified quotient topology and Borel $\sigma$-algebra on $G/H$, added uniqueness of $\mu'$ in (b), and wrote "compact measurable sets" for $\nu_X$ in (b) (since $\iota(K)$ is both compact and measurable for compact $K\subseteq G/H$). |

## TASK (ii)-(iv): PROPOSALS & STATEMENTS TO REVIEW

- **`not_written` in `map_A8.json`**: none (0 items).
- **Pass 3 `## APPENDIX A REQUESTS` routed to A.8**: none (0 items).
- **`P6_S9_b` Pass 2 proposals routed to A.8**: none (0 items).
- **`citations_A3_A7_A8.md` `## STATEMENTS TO REVIEW`**:
  - Items 1–5 concern `P15_S3`, `P15_S7`, `P15_S12` (not A.8; untouched).
  - **Item 6 (`res:A.8.4`, from `P7_S5_a` pass 1)**: **Acted on (`REVISED`)**. Verified all five labels from the request (`res:P7.S5.R07.L17`, `res:P7.S5.R07.L18`, `res:P7.S5.R08.L6`, `res:P7.S5.R08.L7`, `res:P7.S5.R08.L8`) plus `res:P7.S5.R08.L1` (which proves part (i)(c) jet integrality from (Bil)) in `P7_S5_a.tex` and `label_index.tsv`. Replaced the unverified memory citation `(Mazur--Tate, Duke Math. J. 62 (1991), §3; Bernardi 1981; citation from memory; primary text to verify)` in the proof of `res:A.8.4` with internal cross-references to `\cref{res:P7.S5.R07.L17,res:P7.S5.R07.L18}` (at every prime), `\cref{res:P7.S5.R08.L6,res:P7.S5.R08.L7,res:P7.S5.R08.L8}` (when $|2|=1$), and `\cref{res:P7.S5.R08.L1}`~(a) (for higher jets in (c)), noting that the same formal-series derivation applies under the abstract hypotheses of (i). Also eliminated raw Unicode `§` on line 95.

## TASK (v): EXTRA UNCHECKED STATEMENTS

### `res:A.8.1` — **REVISED**
All five Lean roots listed in `\Lean{...}` were unfolded blindly into `E:/Riemann Hypothesis/paper/tex/build/scratch_stageD_P15_S8/blind_lean_notes.md` BEFORE reading lines 5–36 of `P15_S8.tex`:
1. `GlobalTheory.tendsto_realEisenstein_sub_pole` (`TendstoRealEisensteinSubPole.lean:352-375`) — **EXACT** match with Part (i) and classical Kronecker's first limit formula.
2. `GlobalTheory.LFunction_one_and_mean_log_eta` and `GlobalTheory.chowla_selberg_eta` (`DedekindZetaEqSumRealEisenstein.lean:117-155, 212-244`) — **EXACT** match with Part (ii) (both require `4 < d`, `discr K = -d`, `IsKroneckerChar χ`, which uniquely determines $\chi$ modulo $d$ for both odd and even $d$).
3. `GlobalTheory.MeanPeriodClosed.meanPeriod` (`MeanLogPeriodChowlaSelberg.lean:84-86`, unfolding `MeanPeriod`, `MeanPeriodAt`, `IsCurveIdeal`, `IsDiscriminantTwelfthRootOfIdealLattice`, `meanLogOm`, `logOmVal`, `Host`) — **EXACT** match with the first half of Part (iii); independently verified algebraically via dual lattice $\ell_\tau = \tau(\overline{\mathfrak b})\cO_M$ and equidistribution of $\Lambda^\rho$ over $\mathrm{Cl}(\cO_{\Kd})$.
4. `GlobalTheory.chowla_selberg_lie_lines` (`OneMulConjFracOneEqInvDifferent.lean:218-245`, unfolding `CMCurve`, `IsLieNormSq`, `deg`, `lineHerm`, `meanLog`, `cmCurve_closed`) — **DEFECT FOUND AND REPAIRED**:
   - The printed Part (iii) previously asserted *"whose complex fibres $P_s(\C)$ ($s : M_0 \hookrightarrow \C$) have period lattices $\Lambda_s \subset \C$ homothetic to $\Z + \Z w$"*.
   - This is **mathematically false** whenever $h_{\Kd} > 1$ (e.g. $d = 23$, $h_{\Kd} = 3$): the Galois conjugates $P_s(\C)$ have $j$-invariants $s(j(P))$ ranging over all $h_{\Kd}$ ideal classes of $\cO_{\Kd}$, not only the principal class $\Z + \Z w$.
   - In Lean, `chowla_selberg_lie_lines` line 226 asserts homothety to $\Z + \Z w$ **only** for `IsPolFibre ((algebraMap M ℂ).comp (algebraMap (𝓞 M) M)) P P' φ` (the inclusion $M_0 \hookrightarrow \C$), while asserting that for every embedding $s : M_0 \hookrightarrow \C$, there is a unique positive normalised Lie norm $n(s) = \pi\re H_s(w_s, w_s) > 0$ independent of the choice of uniformisation.
   - Repaired in place in `P15_S8.tex` (matching both mathematical truth and `res:P5.S1.R20`(b)).

## CHANGED OR ADDED RESULTS

res:A.8.1
res:A.8.4
res:A.8.9
res:A.8.17
res:A.8.21
res:A.8.22
