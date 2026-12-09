# Pass 2 Referee Report: P8_S4_d

Unit P8.S4.R27 ("The model-place theorem and the built bounds"). File: `E:/Riemann Hypothesis/paper/tex/sections/P8_S4_d.tex`.

## STATEMENT AUDIT

Every Pass 2 changed or added result in `P8_S4_d.closure.md` (plus verification that no other numbered result in `P8_S4_d.tex` was modified) was audited against its Lean declaration and unfolded structures/predicates.

| label | Lean root | initial verdict | final verdict | notes |
|---|---|---|---|---|
| `rem:P8.S4.R27.D4.RR` | `D.vLet`, `D.uwG`, `D.sliceAt`, `D.vecV`, `D.orbJ`, `B.xiTau`, `C3.AAop`, `C3.AAvop` | WRONG / DEVIATION | EXACT | Fixed `V(p)` character from $\psi_z(n)\psi_{z'}(n')$ to $\psi_z(n)\overline{\psi_{z'}(n')}$ (`B.xiTau`); fixed letter-operator target $E$ (clash with CM field $E$) to $V$; replaced undefined Lean names `x_R, s_R, k_S` with explicit index lists and definition. |
| `rem:P8.S4.R27.anconv` | `B.lam`, `B.kap`, `B.aDil`, `B.Ph`, `B.regBracket`, `B.betaInfTau`, `B.betaInf`, `Mdim` | EXACT | EXACT | Verified all formulas against `StatementB.lean` and `StatementBF.lean`. |
| `res:P8.S4.R27.L13` | `P.hermitian_haar_invariance`, `Q.HermHaar`, `qnHermHaar` | EXACT | EXACT | Statement matches `Q.HermHaar` (plus $\Hom(W_q,W_p)$ basis expansion). Repaired Step 1 proof description of `quantum_minor_star` (`Q.StarMinor`) to state the general $(a,b)\mapsto(b,a)$ sign rule and specialize to principal minors. |
| `res:P8.S4.R27.L14` | `P.normalisation_unique_every_setting`, `P.lemma_B_of_components`, `B.LemmaB`, `B2.IntNormB` | DEVIATION | EXACT | Replaced undefined $m_0$ in (iii) with $o=\max_t\abs{w_t}$ (`L12`(b)); clarified a.e.\ $q\in\mathcal Q$ continuity in $\tau$ in (ii)(3) (`B.JCont`). |
| `res:P8.S4.R27.L12` | `B2.LemmaBAny`, `P.b_any_of_xi`, `ER.CapAdj` | EXACT | EXACT | Statement matches `B2.LemmaBAny` and `ER.CapAdj`. Repaired a mathematical gap in Step 2 of the proof (see below). |
| `rem:P8.S4.R27.L12.ledger` | — | EXACT | EXACT | Accurately records the open analytic leaves (`b_any_of_xi`, `lemma_B_of_components`). |
| `res:P8.S4.R27.L15` | `GC.rotation_K_invariance_holds`, `GC.GTRRotK`, `GC.GenTransfer`, `Gauge.gauge_transition_chain_holds`, `Gauge.gauge_vector_transition_holds`, `Gauge.gauge_conj_vector_transition` | DEVIATION | EXACT | Fixed reference in (i) from undefined "standard section of D1(c)" to the canonical explicit section (`TheSec.theSection`), added "for the actual operators $X$" for $d$ (`GTHyp`), and replaced `E^H_{\mathrm{pos}(a),\mathrm{pos}(a)}` with $\sum_{a=\mathsf r+1}^{\mathsf n-\mathsf r}E^H_{a,a}$; clarified in (iii) that the final gauge assembly depends on all section/smoothness/locality leaves in `rem:P8.S4.R27.L2.ledger`(3). |
| `res:P8.S4.R27.L2` | `Gauge.GCore`, `GaugeExistsQQ` | EXACT | EXACT | Proof updates citing `L15` verified. |
| `rem:P8.S4.R27.L2.ledger` | — | EXACT | EXACT | Accurately records remaining leaves (`normal_form_actual`, `genTransfer_of_rotK`, `gauge_construction_of_truncation` inputs). |
| `res:P8.S4.R27.L16` | `jDHatOpQQ_of_opA_opR_residue_splitting`, `JA.jABddOpQQ_of_bddLeaves`, `JA.JABddOpQQ`, `JA.JAStarOp`, `JA.JAGroupAdj`, `JA.JALocCC`, `JA.jAdjTrQQ_of_open` | WRONG / DEVIATION | EXACT | Replaced wrong definition of $\mathcal L_{\rm cc}(A,B)$ (was derivative bound on $G_+$, whereas `JA.LocCC` is approximation by $F\in C^{A-Bm}_m$ on $\{\mathsf G\ge\delta\}$); fixed (ii) cut-off growth exponent from $O(\norm g^0)$ to `CutCoef` parameters $(0,C_{\rm B}(\mathsf r+1))$; removed erroneous "(or operators in $\mathcal B(L)$)" in (iii) (`JAStarOp` has $c_t\in\C$ and compositions of differential operators); added missing hypotheses of `JAGroupAdj` and `JALocCC` ($d\ge0$, $B\ge C(\mathsf r+1)$, $\Theta J_1,\Theta^\dagger J_2\in\mathcal F(\Omega)$). |
| `res:P8.S4.R27.L4` | `JDecayTrQQ`, `JAdjTrQQ`, `JA.jAdjTrQQ_of_three` | EXACT | EXACT | Proof updates citing `L16` verified. |
| `rem:P8.S4.R27.L4.ledger` | — | EXACT | EXACT | Accurately records remaining leaves (`capelli_minors_holds`, `residue_operator_holds`, radial fibre leaves). |
| `res:P8.S4.R27.D7` | `Top.TopLift`, `KB.IsTopLift2`, `Top.TypeProj`, `Top.topOf`, `KB.InDDplus2`, `C6.InDDPlus`, `C6.FibBound` | DEVIATION | EXACT | Replaced Lean identifier `b_{\rm tall}(w)` / "first state vector" with explicit definition referencing `res:P8.S4.R21.L3`; added $\cap W_b$ to `[z,m_0\nu']^\perp` (`Q.IsFrameOf`); clarified that `FibBound` bounds both left- and right-invariant derivatives $L_uR_vE_i$ on $\{G_f\ge\varepsilon\}$. |
| `rem:P8.S4.R27.ledger` | — | EXACT | EXACT | Non-Ledger status remark; label preserved for `P16_S15.tex`. |

## PROOF AND POINTER CHECK

1. **Mathematical gap in `res:P8.S4.R27.L12` Step 2 (repaired):**
   The Pass 2 proof evaluated `DilBeta` at $t=\tau^{-1}$ to rewrite $\int w\norm{J_{(1,1)}(F)}^2$ in terms of $J_\tau(F_{\rm dil}(\tau^{-1}))$ and then claimed to pass to the limit along $\tau$ where equality $\int w\norm{J_\tau(F_{\rm dil}(\tau^{-1}))}^2=\beta_{\infty,\tau}(F_{\rm dil}(\tau^{-1}),F_{\rm dil}(\tau^{-1}))$ holds. However, `Unfold` gives a.e.\ equality in $\tau$ for a *fixed* function, not along a $\tau$-dependent family $F_{\rm dil}(\tau^{-1})$. Inspecting `P.assemble_equality_identity` (`BetaSesquilinearity.core`) showed the actual Lean argument (`FormCoreC`):
   - Fatou's lemma gives $\beta_{\mathcal D}(G,G)\le\beta_\infty(G,G)$ on $C^A_4$, so $\beta_{\mathcal D}$ is a non-negative sesquilinear form dominated by $\beta_\infty$;
   - For $F\in C^A_5$, $F_{\rm dil}(t)-F\to0$ in $C^A_4$ as $t\to(1,1)$ (`dilation_matrix_coefficient`), so local boundedness of $\beta_\infty$ gives $\beta_{\mathcal D}(F_{\rm dil}(t)-F,F_{\rm dil}(t)-F)\to0$ and hence $\beta_{\mathcal D}(F_{\rm dil}(t),F_{\rm dil}(t))\to\beta_{\mathcal D}(F,F)$;
   - On the other hand, `DilBeta` at $\tau=(1,1)$ gives $\beta_{\mathcal D}(F_{\rm dil}(t),F_{\rm dil}(t))=(t_1t_2)^{\kappa_{\rm dil}}\int w\norm{J_t(F)}^2=(t_1t_2)^{\kappa_{\rm dil}}\beta_{\infty,t}(F,F)$ for a.e.\ $t$ near $(1,1)$, which tends to $\beta_\infty(F,F)$ by continuity.
   Rewrote Step 2 of `res:P8.S4.R27.L12` to follow this exact argument.

2. **Routine pointers and `\cref` check:**
   All 44 `\cref`/`\eqref` targets in `P8_S4_d.tex` resolve either locally or in `label_index.tsv` (0 missing). Verified all new Pass 2 `\LeanRef{...}` pointers (`quantum_minor_star`, `quantum_minor_move`, `PI.QnHermHaar.*`, `ER.*`, `GC.rotation_*`, `VLem.vab_ind`, `gauge_*`, `jDOpA_of_parts`, `residue_splitting_holds`, `hat_*_decay_holds`, `jDHatOpQQ_of_*`, `JA.*`) against `sig`/`src`. Adjusted `res:P8.S4.R27.L15`(iii) proof so `gCore_of_genTransfer` / `gauge_construction_of_truncation` are cited explicitly as assembling the gauge from the Ledger leaves of `rem:P8.S4.R27.L2.ledger`(3) rather than appearing as routine verifications.

## BUILD

`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P8_S4_d.tex" --name P8_S4_d_g`:
- Exit code 0; 0 undefined control sequences, 0 multiply defined labels.
