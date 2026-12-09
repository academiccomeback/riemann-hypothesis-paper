# Pass 2 Referee Report: `P8_S5_f` (unit `P8.S5.R14`)

Independent Pass 2 referee audit of `E:/Riemann Hypothesis/paper/tex/sections/P8_S5_f.tex` against the Lean 4 archive.

## STATEMENT AUDIT

| Label | Status | First Lean root | Notes |
|---|---|---|---|
| `res:P8.S5.R14.L8` | EXACT | `Formalism.L2.SG.Pf.BesselExpansion.topLevelBesselHypothesis` | Faithful to `TopLevelBesselHypothesis` and `tieTopXk`. |
| `res:P8.S5.R14.L9` | DEVIATION $\to$ EXACT (repaired) | `CompanionTheory.FamilyDerivativeExpansion.DecS.decay_infinite_range` | (ii) previously omitted the numerical norm condition $\norm{\nu_0}_1+(r_S+1)a_1+(r_S+1)(r_S+2)\le q_0$ and stated $f$ as a $K$-finite coefficient rather than a finite linear combination of matrix coefficients of translates (`BallW.CoefOf` / `P8.S4.R31` `(I2)`); (iii) previously said "Under the same hypotheses" (suggesting shifted $\sigma_{\lambda+\nu_0}$ instead of unshifted $\sigma_\lambda$ as in `momL_le`) and wrote $j_L(f)$ instead of $j_\varpi(f)$. Repaired in statement and (iii) proof. |
| `res:P8.S5.R14.L10` | DEVIATION $\to$ EXACT (repaired) | `Formalism.MainStatements.RankOne.cell_big` | (iii) previously used $\Psi(g,\nu)$ with two conflicting normalisations differing by $d_\sigma$ (`d_\sigma^{-1} O_L` vs `O_L = \Lambda_\ell \Lambda_{\ell'} \Psi`), and wrote "bounded $P,Q$ with smooth images" instead of $P^*(W_p),Q(W_q)\subseteq\mathcal H^\infty$. Repaired using $\Psi_0(g,\nu)$ and $\Psi(g,\nu)=d_\sigma\Psi_0(g,\nu)$. |
| `res:P8.S5.R14.L11` | EXACT | `CompanionTheory.WaveGrid.TypeHC.exists_place` | Faithful to `TypeHC.exists_place` and `TopLiftExists3` (`top_lift_exists`, supplying $C_b^{\rm pl}\ge0$). |
| `res:P8.S5.R14.L4` | EXACT (unchanged) | `CompanionTheory.WaveGrid.WEnd.In91` | Statement unchanged; proof checked against `L9`. |
| `res:P8.S5.R14.L5` | EXACT (unchanged) | `CompanionTheory.WaveGrid.WGlue.WLoc1` | Statement unchanged; proof checked against `L8`, `L11`. |
| `res:P8.S5.R14.L6` | EXACT (unchanged) | `Formalism.MainNotions.FrameBoundFromBesselTorus.OneBesselTor` | Statement unchanged; proof checked against `L10`. |

## PROOF AND POINTER FINDINGS AND REPAIRS

1. **Statement deviation in `res:P8.S5.R14.L9` (ii)–(iii) (Major, repaired):** Checked `Gp91.WG.bigCellDerivativeExpansion_of_isDS_of_coefOf`, `Gp91.WG.momL_le`, `BallW.CoefOf`, and `P8_S4_g.tex` `(I2)`. Rewrote (ii) to state the exact `Num`, $\mathsf T,\mathsf T'$, $\norm{\nu_0}_1+(r_S+1)a_1+(r_S+1)(r_S+2)\le q_0$, and coefficient-of-translates (`BallW.CoefOf`) hypotheses, and rewrote (iii) so it clearly applies to the unshifted discrete series $\sigma_\lambda$ with $j_\varpi(f)$ (and updated $j_L\mapsto j_\varpi$ in (iii)'s proof).
2. **Conflicting normalisation of $\Psi(g,\nu)$ in `res:P8.S5.R14.L10` (iii) (Major, repaired):** Checked `amp_core'` (`FlipOneTwo.lean`) and `rankOne_core` (`FrameBesselBoundOfLargeConstants.lean`): `amp_core'` produces $(\langle\ell(v),\xi\rangle\langle\xi',\ell'(v')\rangle)\mathrm{amp}_J = d_\sigma^{-1} O_L$, while `cell_factor` / `rankOne_core` absorbs $d_\sigma$ into $\Psi(g,\nu)$. Separated these as $\Psi_0(g,\nu)$ and $\Psi(g,\nu)=d_\sigma\,\Psi_0(g,\nu)$, and clarified $P^*(W_p),Q(W_q)\subseteq\mathcal H^\infty$. Also added `\LeanRef{Formalism.MainStatements.RankOne.gap\_arith}` in (i) proof for the gap inequality.
3. **Remaining pointers and cross-references:** All new `\LeanRef{...}` pointers checked against `sig`/`src`; all `\cref{...}` targets verified locally or in `label_index.tsv`. Build `P8_S5_f_g` passed: 24 pages, 0 undefined control sequences, 0 multiply defined labels.
