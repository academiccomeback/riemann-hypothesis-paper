# Pass 2 Referee Report: `P8_S5_c` (unit `P8.S5.R06`)

Independent Pass 2 referee audit of `E:/Riemann Hypothesis/paper/tex/sections/P8_S5_c.tex` against the Lean 4 archive.

## STATEMENT AUDIT

| Label | Status | First Lean root | Notes |
|---|---|---|---|
| `res:P8.S5.R06.L13` | EXACT | `locMassTyp` | Faithful to `TypLocAt` (`PI.LocMassTypW.local_mass_type_formula` / `local_mass_type_of_parts`). Proof repaired in Step 3–4 (index identity was reversed). |
| `res:P8.S5.R06.L14` | EXACT | `Formalism.L2.SG.Pf.FinXP.fibFin_holds` | Faithful to `FibFinAll`, `PairIndepAll` (`pairIndep_of`), and `VolPosC` (`VolPosC_holds`, `volPos_of`, `level_subgroup_properties`). |
| `res:P8.S5.R06.L15` | WRONG $\to$ EXACT (repaired) | `Formalism.L2.SG.Pf.Cnt.orbitFiniteR_of` | (iii) previously defined $\alpha_{\rm std}(\mathfrak p,j)$ with an erroneous exponent `-1`, contradicting `alpha_split` and `LocalDensityRatio.alphaStd`; repaired to $\prod_{i=1}^j(1-\eta_{\mathfrak p}^i\mathrm N\mathfrak p^{-i})$. Also clarified $M(F_0,F')$ in (ii) (`MMof` uses $g_S$-congruence generators at primes dividing $g_S$). |
| `res:P8.S5.R06.L16` | EXACT | `Formalism.L2.SG.Pf.VolPinAsm.dictC_holds` | Faithful to `DictC`, `CovolOne3C`, `volIdxFinP`, `volume_index_b_stable`, and `H_affine_combination_eq_of_quadratic_relation`. Minor wording refinement in (i) ("triangular linear shear"). |
| `res:P8.S5.R06.L17` | EXACT | `Formalism.L2.SG.Pf.amplitude_lower_bound_real` | Faithful to `AmpValLowerC`, `VIndepAtAllP` (`vIndepAtAllP_ofG`), and `rowFormC_of_leaves3`. |
| `res:P8.S5.R06.L4` | EXACT (unchanged) | `Formalism.L2.SG.PoincareAmplitudeLowerBounds.MassDataHypAll` | Statement unchanged; proof updated to cite `L13` and note $u\ne u'$ is unused in the proof. |
| `res:P8.S5.R06.L5` | EXACT (unchanged) | `Formalism.L2.SG.PoincareAmplitudeLowerBounds.LinkAll` | Statement unchanged; proof updated to note $u\ne u'$ is unused in the proof. |
| `res:P8.S5.R06.L8` | EXACT (unchanged) | `Formalism.L2.SG.PoincareAmplitudeLowerBounds.FormulaC` | Statement unchanged; proof checked against `L15`, `alpha_split`, `hasProd_lF`, `formulaExplicitAt_of`, `formulaCT_of`. |
| `res:P8.S5.R06.L9` | EXACT (unchanged) | `Formalism.L2.SG.VolPin.VolumeOddGeneric` | Statement unchanged; proof checked against `L16`, `volume_generic_odd_of`, `volume_generic_odd_of_rep`, `volume_determined`. |
| `res:P8.S5.R06.L10` | EXACT (unchanged) | `Formalism.L2.SG.PoincareAmplitudeLowerBounds.RowsSumC` | Statement unchanged; (i) proof checked line by line against `rowsSum_of_val`; (ii) checked against `L17` and `rowFormAllP_of`. |
| `res:P8.S5.R06.L11` | EXACT (unchanged) | `Formalism.L2.SG.PoincareAmplitudeLowerBounds.FinXC` | Statement unchanged; proof checked against `L14`, `finX_of_neat`, `finX_holds`, `finXC_of`. |

## PROOF AND POINTER FINDINGS AND REPAIRS

1. **Reversed index identity in `res:P8.S5.R06.L13` Step 3 and Step 4 (Major, repaired):** The closer wrote $\mu_G(K^\natural_v)\,u=\mu_G(K_1)\,u_g$, which is the reciprocal of the true relation and fails to cancel $u, u_g$ in Step 4. Checked `PI.LocMassTypW.StepIdx` and `PI.LocMassTypW.arith` (`kn * ug = k1 * u`): the true identity is $\mu_G(K^\natural_v)\,u_g=\mu_G(K_1)\,u$. Also noted that `PI.LocMassTypU.positivity_of_local_mass` proves $u\ne0\implies u_g\ne0$ (with $u,u_g>0$ mathematically since $\psi_v$ is standard). Repaired in `P8_S5_c.tex`.
2. **Erroneous `^{-1}` in $\alpha_{\rm std}(\mathfrak p,j)$ in `res:P8.S5.R06.L15` (iii) (Major, repaired):** Checked `Formalism.HermitianLattices.Ext.L3.alphaStd` and `Formalism.L2.SG.Pf.Asm.alpha_split`: $\alpha_{\rm std}(\mathfrak p,j)=\prod_{i=1}^j(1-\eta_{\mathfrak p}^i\mathrm N\mathfrak p^{-i})$ has no `-1` exponent. Removed `^{-1}` in `L15` (iii) and clarified $M(F_0,F')$ in `L15` (ii) (`MMof` uses $g_S$-congruence generators at primes dividing $g_S$).
3. **Minor wording in `res:P8.S5.R06.L16` (i) (Minor, repaired):** Changed "affine-linear shear" to "triangular linear shear" matching `DictProps`.
4. **Remaining pointers and cross-references:** All new `\LeanRef{...}` pointers checked against `sig`/`src`; all `\cref{...}` targets verified locally or in `label_index.tsv`. Build `P8_S5_c_g` passed: 33 pages, 0 undefined control sequences, 0 multiply defined labels.
