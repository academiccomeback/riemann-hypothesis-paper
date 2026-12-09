# Pass 2 Referee Report: P8_S4_f

Unit P8.S4.R07 ("The archimedean carrier"). File: `E:/Riemann Hypothesis/paper/tex/sections/P8_S4_f.tex`.

## STATEMENT AUDIT

Every Pass 2 changed or added result in `P8_S4_f.closure.md` (plus verification that no other numbered result in `P8_S4_f.tex` was modified) was audited against its Lean declaration and unfolded structures/predicates.

| label | Lean root | initial verdict | final verdict | notes |
|---|---|---|---|---|
| `res:P8.S4.R07.L15` | `P.PBC.pbc_blockLatV`, `GlobalTheory.sum_le`, `GlobalTheory.lat_facts`, `SA.P.smoothedSumBound`, `SA.P.card_box_le` | EXACT | EXACT | Verified all inequalities, covolume, dual lattice scaling $g\xi=\iota_\infty(l)$, and exponent $K=5$ against `PBCBlk.lean` and `SqrtAbsNormLeProd.lean`. |
| `res:P8.S4.R07.L14` | `P.PBC.sumFormConcrete_of`, `KB.SumFormOfLoc` | EXACT | EXACT | Step 5 citing `res:P8.S4.R07.L15` verified; indices $b+s-1=i\le r+1$ and $\Lambda(b,s-1)\le\lambda_{b,s}$ match. |
| `res:P8.S4.R07.L16` | `P.top_positive_semidefinite`, `P.theorem_P_module_compact_support`, `JC.ThmPModuleOfActualCpt`, `JC.CCCoefM`, `P.level_zero_holds`, `D.LevelZero` | DEVIATION | EXACT | Fixed two dropped/mismatched conditions: in (ii), added the missing `LevelsActual` hypothesis (existence of actual operators, measures, level data and starts at levels $0\le j\le r$) and corrected the description of `JC.CCCoefM` from "smooth compactly supported (away from $\{G=0\}$)" to "$C^{m_0}$ on $G_{k,r-j}$, in $C^A_{m_0}$, and vanishing on $\{G<\varepsilon\}$ for some $\varepsilon>0$" (so `L5`(P1) applies it validly without compact support); in (iii), added the missing `Wd.Good` hypothesis ("word $\mathbf a$ in good position", matching `D.LevelZero`). |
| `res:P8.S4.R07.L17` | `P.vector_valued_types`, `P.Topx1.vecw_main`, `P.VandermondePolynomialIntegral.pt_poly`, `P.top_local_built_places`, `P.PBL.TopLocB`, `P.PBL.topLocB` | DEVIATION | EXACT | Relaxed "leading-form place" and compactly supported $f_v$ to "leading-form setting with constants $(C_b,C_c)$ ($C_c\ge28e$)" and (in (iii)) arbitrary test functions $F_v(\vartheta,\cdot)$ compactly supported away from $\{G=0\}$ (so `L6` Step 2 validly applies `L17`(iii) to $S^{(n)}$); renamed test function $G$ in (ii) to $H$ (avoiding two meanings for $G$ with $G(\gamma)>0$); changed "leading coefficient" in (ii) to "coefficient of $y^{\mathrm{size}(h)}$"; replaced Lean identifiers `hh`, `plusW`, `lagCo`, `firstSt`, `supA`, `topRatio` in the proof with mathematical notation. |
| `res:P8.S4.R07.L18` | `P.limit_of_module_forms`, `KB.FormLimit`, `P.PBE.belowTop`, `P.PBE.formLimit_top`, `P.top_lift_exists`, `TL.TopLiftExists3`, `CarrierXAll.energy_compact_test_bound` | DEVIATION | EXACT | Added missing hypotheses of `KB.FormLimit` in (i) ($\chi$ cut-off of type $0$, $\vartheta>0$, $f$ smooth on $G_{k,r}$ and in $C^A_m$ for all $m$, $\mathbf a$ a cut word at level $l_0$) and defined $\eta_n$ locally; added $1\le l_0\le k$ in (ii); phrased (iii) as a self-contained conditional statement under the hypotheses of Step 4 of `L8`. |
| `res:P8.S4.R07.L6` | `KB.BuiltBounds2Cpt` | EXACT | EXACT | Proof updates in Steps 1 and 2 citing `L18`(i) and `L17`(iii) verified against the repaired hypotheses of `L18` and `L17`. |
| `res:P8.S4.R07.L5` | `P.jct_parts_loc_cpt` | EXACT | EXACT | Proof update in (P1) citing `L16`(i)--(ii) verified against repaired `L16`(ii). |
| `res:P8.S4.R07.L7` | `KB.ArchimedeanUniformConstantsCompactSupport` | EXACT | EXACT | Proof updates in Steps 1 and 3 citing `L16`(i),(iii) verified. |
| `rem:P8.S4.R07.ledger` | — | EXACT | EXACT | Item (L5) removed; (L3), (L6), (L1), (L8), (L10) accurately narrowed/decomposed. |

## PROOF AND POINTER CHECK

1. All new proofs (`res:P8.S4.R07.L15`--`L18`) and modified steps (`L14`, `L6`, `L5`, `L7`) were checked against the Lean source.
2. In `res:P8.S4.R07.L17`(iii), `topLocB` (`TopLocalBuiltPlaces.lean:132-154`) confirms $\lambda^{\rm top}(b)_v^2 = lv^2 B^2 C_0$ with a single factor of $C_0$, matching $\abs c^2 \Lambda^2 C_0^K \le (\abs t \lambda^{\rm top})^ {2K}$.
3. All 40 `\cref`/`\eqref` targets in `P8_S4_f.tex` resolve either locally or in `label_index.tsv` (0 missing). All Pass 2 `\LeanRef{...}` pointers match the Lean declarations read.

## BUILD

`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P8_S4_f.tex" --name P8_S4_f_g`:
- Exit code 0; 0 undefined control sequences, 0 multiply defined labels.
