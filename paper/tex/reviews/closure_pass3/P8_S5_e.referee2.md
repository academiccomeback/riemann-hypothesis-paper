# Pass 2 Referee Report: `P8_S5_e` (unit `P8.S5.R11`)

Independent Pass 2 referee audit of `E:/Riemann Hypothesis/paper/tex/sections/P8_S5_e.tex` against the Lean 4 archive.

## STATEMENT AUDIT

| Label | Status | First Lean root | Notes |
|---|---|---|---|
| `res:P8.S5.R11.L10` | EXACT | `Formalism.L2.SG.Pf.choice_massData` | Faithful to `prodConv_onTied`, `frameVolAt_of_prodConv`, `lemmaMSStd_holds`, `massDataValid_bk_of`, `stepChoiceDataC_of_leavesG`. Clarified "(and the auxiliary choice of (i))" in (ii). |
| `res:P8.S5.R11.L11` | EXACT | `Formalism.L2.SG.LeadingMinorsNonvanishing.atSomeAll_holds` | Faithful to `atSomeAll_holds`, `stepPoints_of`, `stepNormOne_of`, `NmlInv_holds`. Proof repaired in (ii) (exponent signs on $\mathfrak d_{F/\Q}\cO_E$). |
| `res:P8.S5.R11.L12` | EXACT | `Formalism.L2.SG.NGPin.stepPinExists` | Faithful to `stepPinExists` and `FormNGC` (`formNGC_holds`). Clarified representative $\gamma_w$ in (ii). |
| `res:P8.S5.R11.L13` | EXACT | `Formalism.MainStatements.RowRest.analytic_pinnedTheoremB_uniform` | Faithful to `StepThmBPinnedC` (`stepThmBPinnedC_ofN`). Proof repaired ($C_h$ formula). |
| `res:P8.S5.R11.L14` | EXACT | `Formalism.L2.SG.Pf.residue_le_height_nonprime` | Faithful to `residue_le_height_nonprime` and the local-family declarations (`localMass_le_genericMass_const_nine`, `differentLocalIdentity_familiesLemmaH`, `existFam`, `familyRowWeightSumUnfoldingIdentity_proof`, `weightsFam_of`, `familyGroupSumFactorsRowWeightAmplitude`, `famNG_holds`). |
| `res:P8.S5.R11.L15` | DEVIATION $\to$ EXACT (repaired) | `GlobalTheory.HL.CoordExist.exists_coord` | (i) had $\kappa\in[0,\infty]$ whereas `hermitianLocalSums_eq_const_mul_coordinateSums` gives $\kappa\in[0,\infty)$; repaired to $\kappa\in[0,\infty)$. Remainder faithful to `NoCancellation.ampSq_le_height_mul_mass`, `NonzeroDefect.ampSq_nonzero_defect`, `FirstType.first_type_bound`, `FamilyBound.family_bound`, `AmpCancel.amp_le_mass`, `GoodPlace.equality`. |
| `res:P8.S5.R11.L4` | EXACT (unchanged) | `GlobalTheory.local_nongeneric_bound_record_family` | Statement unchanged; proof checked against `L15`, `ngAt`. |
| `res:P8.S5.R11.L6` | EXACT (unchanged) | `Formalism.L2.SG.NGCut.StepClass` | Statement unchanged; proof checked against `L11`. |
| `res:P8.S5.R11.L7` | EXACT (unchanged) | `Formalism.L2.SG.NGAnalytic.StepLocGenPinnedC` | Statement unchanged; proof checked against `L14`. |
| `res:P8.S5.R11.L8` | EXACT (unchanged) | `Formalism.L2.SG.NGAnalytic.StepPinExists` | Statement unchanged; proof checked against `L12`, `L13`. |
| `res:P8.S5.R11.L9` | EXACT (unchanged) | `Formalism.L2.SG.NGCut.MassDataAdmissible` | Statement unchanged; proof checked against `L10` (thresholds clarified as $\max(C'_0,29)$ and $\max(\ell_0,16)$). |

## PROOF AND POINTER FINDINGS AND REPAIRS

1. **Wrong ideal exponent signs in `res:P8.S5.R11.L11` (ii) proof (Major, repaired):** The closer wrote $(\mathfrak d_{F/\Q}\cO_E)^{-q(2\rho+1-q)}$, $(\mathfrak d_{F/\Q}\cO_E)^{-2\rho(\rho+1)}$, and $(\mathfrak d_{F/\Q}\cO_E)^{-e_\alpha(2\rho+1-e_\alpha)}$ with negative exponents, under which the norm bound $\ge 1$ fails. Checked `dI`, `lead_mem`, `one_le_NGPt`, and `one_le_NDPt`: `dI D` is $\mathfrak d_{F/\Q}\cO_E$ with positive exponents $+q(2\rho+1-q)$, $+2\rho(\rho+1)$, $+e_\alpha(2\rho+1-e_\alpha)$. Also changed $\abs{D_{\rho+1}}^2-\Tu u\Tu{u'}\abs{D_\rho}^2$ to $D_{\rho+1}\bar D_{\rho+1}-\Tu u\Tu{u'}D_\rho\bar D_\rho$ as an element of $E$. Repaired in `P8_S5_e.tex`.
2. **Incorrect $C_h$ in `res:P8.S5.R11.L13` proof (Minor, repaired):** Checked `stepThmBPinnedC_ofN` line 151: `hB` is invoked with $C_h=\abs{C_T}+\tfrac18+2\abs{C_g}$ (while $\max(2,C_w)=C_\beta$ multiplies $\max(0,C_b)$ in $C_B$). Removed $\max(2,C_w)$ from $C_h$.
3. **Minor statement/proof clarifications in `L15` (i), `L12` (ii), `L10` (ii), and `L9` proof:** Fixed $\kappa\in[0,\infty]$ to $\kappa\in[0,\infty)$ in `L15` (i); clarified the representative $\gamma_w$ in `L12` (ii), "(and the auxiliary choice of (i))" in `L10` (ii), and $\max(C'_0,29),\max(\ell_0,16)$ in `L9`.
4. **Remaining pointers and cross-references:** All new `\LeanRef{...}` pointers checked against `sig`/`src`; all `\cref{...}` targets verified locally or in `label_index.tsv`. Build `P8_S5_e_g` passed: 26 pages, 0 undefined control sequences, 0 multiply defined labels.
