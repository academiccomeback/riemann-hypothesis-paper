# Pass 2 Referee Report: P7_S6_c (unit P7.S6.R15)

## STATEMENT AUDIT

| Label | First Lean root | Verdict | Notes |
|---|---|---|---|
| `res:P7.S6.R15.L9` | `Formalism.L2.GlobalTheoryTheory.Br.class_injective_holds`, `stabiliser_bijective_holds` | EXACT | Both `ClassMapInjective` and `StabiliserMapBijective` unfolded; matches `FormsTiedSym` (`res:P14.S4.O12.D1`~(II)) and injectivity of `til` / bijectivity of `stabMap c`. |
| `res:P7.S6.R15.L10` | `Formalism.L2.GlobalTheoryTheory.Br.forms_extend_holds` | EXACT | `FormsCarriedToComplement` unfolded; `bZ_isUnitS` discharges the `IsUnit (bZ u Tf.til.z0).det` antecedent of `LowerMapTieS` from `FormsTiedSym`. |
| `res:P7.S6.R15.L11` | `Formalism.L2.GlobalTheoryTheory.Br.norm_bound_holds` | EXACT | `NormBoundAtInfinity` unfolded; matches `LowerMapTieS`, `BeOnTie`, `PRat`, and `majAt`/`ptB`. |
| `res:P7.S6.R15.L12` | `GlobalTheory.RedPt0Pend.exists_integralPendingObject_symmetricFormsLevel` | EXACT | Lean proves `∃ P : Pend D u, ArchimedeanSignatureMatching P`, which strictly implies an integral coordinate system in the sense of `res:P7.S6.R15.L4` (as recorded in `rem:P7.S6.R15.cmp`~(4)). |
| `res:P7.S6.R15` | (statement unchanged; proof updated) | EXACT | Updated internal citations to `L9`--`L12`, renumbered `Ledger` item~(3), and `res:P14.S4.O12.D1`. |
| `res:P7.S6.R15.Ledger` | (remark reduced from 5 items to 3) | EXACT | Items (1)--(3) accurately reflect the remaining unexpanded `TC` constructions (`colsTiedSym_std`, `colsTwPTiedS_std`, `lowerTieTwAt_all`). |

Label uniqueness: checked against `label_index.tsv` and within `P7_S6_c.tex` (0 duplicates; `L9`--`L12` are new). All `\cref` targets exist in `P7_S6_c.tex` or `label_index.tsv`.

## PROOF AND POINTER CHECK

All Pass 2 proofs and `\LeanRef{...}` pointers (`selfDualP_of_formsTiedSym`, `til_eq_fix`, `til_eq_level`, `lev_mem`, `fvStab_holds`, `stab_back`, `extB_mem`, `extB_chi`, `extLoc`, `stab_of_ext`, `fic_of_stab`, `chiTors`, `desc_scalar`, `chain_at`, `normClsAt_of_tors`, `exists_isLocBasis_clsP`, `exists_isLocBasis_dual`, `exists_onP`, `brExists_of_rest4S`, `exP_ofS`, `coMTS_of_gaInv`, `exists_ptEmb_of_coord_int`, `mem_SP_of_coord_integral`, `lam_last_two`, `sameShiftTr`) were checked against `rhq.py src`/`sig`. No real argument is hidden behind a routine pointer, and the three remaining items in `res:P7.S6.R15.Ledger` are honest.

### Findings and repairs applied in place

1. **Minor (proof of `res:P7.S6.R15.L10`)**: The closing sentence described extending from base classes to `Cl_m(u) × Fr_P` by `G_{pt}(E)`-invariance, whereas `fic_of_stab` and `Tf.valP.ptC` extend from `cls_P` to `G_{pt}(\A_f) × Fr_P` by `U(h_{pt})(E)`-invariance and `\chi_{pt}`-equivariance (and `pt_C` consists of restrictions of such functions to `cls_P × Fr_P`). Fixed in `P7_S6_c.tex`.
2. **Minor (proof of `res:P7.S6.R15.L12`)**: The parenthetical `(and the matching of the Archimedean norm at v_0, formalized as brExists_of_rest4S)` referred to fields of `Pend` not present in `res:P7.S6.R15.L4`. Reworded to state clearly that the formalization also packs the Archimedean norm and frame identities into `Pend` via `brExists_of_rest4S`.

## BUILD

`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P7_S6_c.tex" --name P7_S6_c_g`: OK, 24 pages, 0 undefined control sequences, 0 multiply defined labels, 132 expected external undefined references, 1 overfull box > 10pt (max 14pt).
