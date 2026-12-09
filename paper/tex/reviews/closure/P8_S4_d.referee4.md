# Referee 4 report: P8_S4_d (independent referee, 2026-12-09)

File: `E:/Riemann Hypothesis/paper/tex/sections/P8_S4_d.tex` (unit P8.S4.R27). Compared against `build/before_pass3/P8_S4_d.tex` (2 Dec) and the pass-3 reports `reviews/closure_pass3/P8_S4_d.closure.md`, `P8_S4_d.referee3.md`. Lean read with `rhq.py sig/src/sql` and `rhx.py deps`; sizes are `dom` (number of declarations dominated) from `analysis/index/decls.sqlite`. Scratch: `paper/tex/build/scratch_ref4_P8_S4_d/` (backup of the file before this pass: `P8_S4_d.before_ref4.tex`; edit script `apply_edits.py`; checks `sizes.py`, `check_refs.py`).

Build after editing: `python build_section.py ... --name P8_S4_d_ref4`: OK, 66 pages, 0 undefined control sequences, 0 multiply defined labels, 60 undefined references, all to labels of other files present in `label_index.tsv` (checked: every `\cref` target is defined in the file or in the index). 1001 lines, all CRLF, ASCII only. All `\Lean`, `\LeanRef` and `\texttt` Lean names in the edited results exist in `decls.sqlite` (the 14 abbreviated `\LeanRef{...}` pointers that pass 3 left in L15 and L16 are now full names; referee 3's "267/267 verified" did not cover them).

## STATEMENT AUDIT

Verdicts are before repair. 11 results with statement in scope (5 added, 6 statement changed).

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| rem:P8.S4.R27.anconv | (remark) | EXACT | only change since 2 Dec: L17 added to the list of lemmas fixing a datum; L17 does fix one | none |
| res:P8.S4.R27.L17 | Formalism.FourierDecayAlt.P.integration_formula_constant | EXACT (proved stronger form) | (iii) = `B2.IntConst` under `B2.IsMeasData`, here stated for a real place datum (all IsMeasData fields are fields of `B.RealPlaceData`; weight `bcWeight` uses `Mdim k r a = 2*(r-a)+k+1 = n-2a`, so exponent 2(n-2a-2) as printed); (i),(ii) = `B.ConjInv`, `B.DilJac` with `conjM a x = a*x*a^{-1}` and `kap = sum 2(Mdim-1)(r-a)`; (iv) = `B.CCIntegrable` for A >= `B.AB`, plus the extra claim int ||g||^{-A} < infinity, proved from res:A.6.15(c) (b > 2pq, here 2(r+k)(r+1)) | none |
| res:P8.S4.R27.L14 | Formalism.FourierDecayAlt.P.normalisation_unique_every_setting | WRONG | (iii) used "the integrability clause along subwords of w_t", defined nowhere in the paper (L12(b) refers back to L14(iii)); Lean `B.IntClause` is a precise condition. Also (ii)(1) said only "locally uniformly bounded in C^A_4" for `B.RegBound` (neighbourhood U of tau_0, constant C with abs(beta) <= C c c' for the C^A_4 bounds c,c'), and (ii)(4) left F and t unquantified (`B.DilBeta`: F in C^A_4, tau,t in Quad) | (iii): the clause written out from `B.IntClause` (prefix of length i reversed applied to a_t^dagger F', suffix after j letters applied to rho_p F, product of norms mu_G-integrable for all p, t, i<=j<=abs(w_t)); (ii)(1) made explicit; (ii)(4) quantified |
| rem:P8.S4.R27.L12.ledger | (remark "Note") | EXACT | says the analytic proof of L14 is now on the page (L17, L14); confirmed: both proofs are adequate sketches citing res:A.6.12(a), res:A.6.15(c) and res:P8.S4.R31(A) | none |
| res:P8.S4.R27.L18 | Formalism.FourierDecayAlt.P.normal_form_actual | DEVIATION | `Q.NFData.Rel` clause 2: kappa commutes with every element of `L.fns`, and `R.LevelData.fns` contains the c, c^{-1}, cbar, cbar^{-1} pairs as well as zeta, G; the paper said only "commuting with all multiplication pairs and with nabla, nabla^*" (weaker, still true). Rest checked against `Q.NormalFormActual`, `Q.IsActualLevel`, `Fr.IsStarLevel`, `Q.NFData.QQ`, `Q.ActualOps.QQ`, `Q.RadSp`, `Q.DomR`, `Q.fnVal`, `Q.IsPlace`: exact | added "with the pairs c_l^{+-1}, cbar_l^{+-1}" |
| res:P8.S4.R27.L19 | Formalism.FourierDecayAlt.P.CutMP.Gauge.GC.genTransfer_of_rotK | EXACT | (i)=`GC.GTKap`, (ii)=`GC.GTConn` under `GC.GTRRotK`, (iii)=`GC.GTSS` with `GC.GenTransfer`, (iv)=`Gauge.GCore` from `GenTransfer`; hypotheses `GC.GTHyp`, `GC.CSec`, `GC.KapF` match | none |
| res:P8.S4.R27.L20 | Formalism.FourierDecayAlt.P.CutMP.capelli_minors_holds | EXACT | (i)=`CutMP.JDCapA` (any C, `PolyOp n ((r+1)n)`, `B.Commutes` on G_+), (ii)=`CutMP.JDOpR` (exists K, C >= K, `IsGaugeQQ`, y real, `HatOK`, `GlobCoef`), `RhM`, `RhvM` as printed | none |
| res:P8.S4.R27.L21 | Formalism.FourierDecayAlt.P.CutMP.JA.bounded_scalar_transfer_holds | EXACT | (i)=`JA.BddClassOp` on `scalSet = {zeta^{-1}, zetabar^{-1}, D*Dbi, Db*Di}`; (ii)=`SSn.SSnGeom`/`SSn.IsDatum`; (iii)=`PRho.PRhoSpec`; (iv)=`SSn.SSnRep`/`SSn.IsFibreMap` with `ssnV` = sqrt(Nrm) prod(cbar_i) prod(c_i^{-1}) on Up l | none |
| res:P8.S4.R27.L15 | Formalism.FourierDecayAlt.P.CutMP.Gauge.GC.rotation_K_invariance_holds | DEVIATION | (i)=`GC.GTRRotK` and (iii)=`Gauge.GTrChain`+`Gauge.GVTr` exact (stated for frames; Lean for all e, raw transports, which agree here); (ii) is an informal summary ("intermediate statements of the formalization") of L18 and L19, true but not a precise statement | none (content is that of L18, L19) |
| res:P8.S4.R27.L16 | Formalism.FourierDecayAlt.P.CutMP.jDHatOpQQ_of_opA_opR_residue_splitting | NOT CHECKED | (i) checked against `CutMP.JDHatOpQQ` (exists Cc, built with Cc; monotone in C), (ii) against `JA.JABddOpQQ` (Lean: exists Cb; the paper's "for every C_B >= K" is the stronger form obtained from the leaves `JA.BddClassOp`, all with "for all Cb >= K"). The adjointness and class-preservation clauses of (iii), with their explicit thresholds, were not unfolded (`JA.star_operator_transfer_holds`, `JA.group_adjoint_transfer_holds`, `JA.local_class_transfer_holds`) | none |
| rem:P8.S4.R27.ledger | (status remark) | WRONG | claimed "All analytic leaves of Part (A) are now proved in L1--L21"; false, see PROOF REVIEW | now refers to the restored Ledger remarks |

Verbatim Lean for the WRONG statement of L14 (pasted from `rhq.py src`):

```
[def] Formalism.FourierDecayAlt.B.IntClause  (Formalism/HermitianCurvature/StatementB.lean:285-290, dom=1)
   285| def IntClause (D : RealPlaceData k r Wp Wq) (Θ : DiffOp k r Wp Wq) (F F' : Mat k r → (Wq →L[ℂ] Wp)) : Prop :=
   286|   ∀ p, D.inSS p → ∀ T ∈ Θ, ∀ i j : ℕ, i ≤ j → j ≤ T.word.length →
   287|     Integrable (fun g : Mt k r =>
   288|       ‖Rw (T.word.take i).reverse (fun x => T.coefAdj x (F' x)) (Matrix.of g)‖ *
   289|         ‖Rw (T.word.drop j) (rho D p F) (Matrix.of g)‖) D.μG
```

```
[def] Formalism.FourierDecayAlt.B.RegBound  (Formalism/HermitianCurvature/StatementB.lean:351-357, dom=1)
   351| def RegBound (D : RealPlaceData k r Wp Wq) (A : ℝ) : Prop :=
   352|   (∀ τ₀ ∈ Quad, ∃ C : ℝ, ∃ U ∈ 𝓝 τ₀, ∀ τ ∈ U, ∀ (F F' : Mat k r → (Wq →L[ℂ] Wp)) (c c' : ℝ),
   353|       CCle A 4 F c → CCle A 4 F' c' → ‖betaInfTau D τ F F'‖ ≤ C * c * c') ∧
```

For L18 (pasted):

```
  1053|   (∀ f : M.Ty P → ℂ, ∀ g ∈ d.L.fns ∪ {d.L.nab, d.L.nabs}, Commute (d.κ f) g) ∧
```
```
    94	def fns : Set A :=
    95	  Set.range L.c ∪ Set.range L.ci ∪ Set.range L.cb ∪ Set.range L.cbi ∪ {L.ζ, L.ζi, L.ζb, L.ζbi, L.GG, L.GGi}
```

## PROOF REVIEW

| id | verdict | severity | the issue with the Lean evidence | the fix |
|---|---|---|---|---|
| rem:P8.S4.R27.anconv | SOUND | - | remark, no proof | none |
| res:P8.S4.R27.L17 | SOUND | - | (i) Haar uniqueness on N and compactness; (ii) induction, Jacobian t^{2(2r'+k+2)(1+r')} and the recursion of kappa_dil re-derived; (iii) Bruhat reduction to the stabiliser of e_1 and the invariant cone measure, rank-one formula on U(k,1) with density (abs(zeta)^2-TT')^{k-1} re-derived from the hyperboloid; classical inputs res:A.6.12(a), res:A.6.15(c) | none |
| res:P8.S4.R27.L14 | SOUND | - | needs the Xi-majorant (`B.CoefBound`, `B.XiInt` are hypotheses of `B.StepRegBound`, `B.StepRegAverage`, `B.StepUnfold`): supplied by res:P8.S4.R31(A), whose printed statement gives exactly (A1)=CoefBound, (A2)=XiInt with delta=2, and whose proof does not use R27.L14. Dilation substitution, integration by parts, Fubini, unfolding re-checked. Minor: "order <= 2 on F and <= 2 on F'" in (ii)(1) should read "at most 4 derivatives on each" | none |
| rem:P8.S4.R27.L12.ledger | SOUND | - | remark | none |
| res:P8.S4.R27.L18 | OPEN | blocker | Outline. Step 1 (RTT relation of the actual transfer matrix for all Y,Y', commutation of the Q21, quantum determinant = q_C) is a description of the formal proof (`actual_start`, dom 259: `right_transfer_all_levels` 94, `Qx7.rtt_generic` 33, `Qx7.upper_from_steps` 42, `JacquetIntegral.detCore` 143); the site-matrix descent it rests on is not stated. In Steps 3-5 the diagonal form of T_rho,rho, all level-datum relations of nabla and [nabla, SS_l] were asserted "by extracting coefficients and residues" (`NFx2.sb_diag_form`, `NFx2.sc_main` 156); "dividing out the central unit G_last" was wrong as stated (G_last is not central: [nabla, G_last] = zetabar). [nabla^*, SS_l] (not the adjoint of [nabla, SS_l]) and the five-term formula for Q11 (`NFx2.sn_main` 60) remain asserted. The `P8_S4_f` Ledger (L6) independently lists `normalFormFromModule_statement` (430) via `theorem_S_ring` (318) as open | Step 3: the cancellation of G_last justified via [Q21, G_last] = -Q22 zetabar (block diagonal); the diagonal form T_rho,rho = G x_rho (b_rho - Y zetabar G^{-1}) P_rho derived from the (22,21) RTT block. Step 4: (a)-(c) derived: [nabla,zeta]=1, [nabla,zetabar]=0, [nabla,G]=zetabar, commutation with kappa and coordinates, [nabla,SS_l] = -zetabar G^{-1} SS_l from [Q21(Y),Q21(Y')]=0 on the (rho+e_l,rho) block (computation B(Y,Y')-B(Y',Y) = (Y-Y')(b_sigma K - K b_rho - zetabar G^{-1}K) checked); (d) the starred relations and the form of Q12. Remaining items stated in the text and in rem:P8.S4.R27.L2.ledger(1). Step 5 norm identity re-derived (left and right projection by P_tau) and kept |
| res:P8.S4.R27.L19 | OPEN | blocker | (i), (iii) (cocycle from the exchange identity, which I re-derived from [Q21(Y),Q21(Y')]=0 on the (rho+e_l+e_j, rho) block), (iv) are adequate sketches. In (ii) three essential steps are pointers only: the radial adjointness of the two components of the pairs nabla, SS_l (`GC.gauge_reality_holds` 17, `GC.second_shift_adjoint_pointwise` 9), the curvature identity (`GC.curvature_identity_holds` 28, on `curvature_polynomial_holds` 37, `curvature_block_form_holds` 16; Lean `GC.GTCCurvId`), and the identification of the Y^k-coefficient operator with sum E_aa + s id giving integral periods (`GC.gTCRefTrace_of_rotK` 62 within `GC.gTCRef_of_rotK` 151 of `GC.gTConn_of_rotK` 433) | sentence at the end of the proof; items in rem:P8.S4.R27.L2.ledger(2) |
| res:P8.S4.R27.L15 | OPEN | blocker | (iii): the vector-valued Capelli descent identity res_r(C(Y)J) = sum v^* t v res_r(J) is cited through `capelli_vector_valued_all_levels` (dom 1), a one-line wrapper of `qx_chainAllBoth` (60) whose single-level step `chain_descent_relation` dominates 174 (with `chain_recursion_from_single_descent` 59, `weyl_level_element_properties` 36). Pre-existing since 2 Dec, never recorded. Minor: three abbreviated `\LeanRef{...}` pointers in (i) | pointer marked in the text; item rem:P8.S4.R27.L2.ledger(3); pointers expanded to full names |
| res:P8.S4.R27.L2 | OPEN (inherited) | - | the proof is an assembly of L15, L18, L19 and is correct as such; it inherits their open items. Pass 3 had deleted rem:P8.S4.R27.L2.ledger although its items (1),(2) were not on the page | Ledger rem:P8.S4.R27.L2.ledger restored after the proof, listing exactly the open steps (1)-(3) |
| res:P8.S4.R27.L20 | SOUND | - | sketch with the key intermediate statements on the page (Toda evaluation on res_r(J), three-term recursion); pointers moderate (`raising_cell` 8, `residue_first_move_holds` 26, `residue_second_move_holds` 14) | none |
| res:P8.S4.R27.L21 | OPEN | major | (iv) Step 2: the non-vanishing T_1 = P_rho(nu_0) theta(nu_0,nu'_0,iota_0)E_tau != 0 (Lean `PR.TWNe`, `PR.word_nonvanishing_holds` 28) and the equality of the rotation phases (Lean `PR.PhaseInv`, `PR.phase_invariance_holds` 60) are asserted with pointers only, inside `PR.polynomial_radial_holds` (489). Steps 1, 3 and (i)-(iii) are adequate; Step 3 polynomial argument re-checked | sentence in Step 2; rem:P8.S4.R27.L4.ledger restored |
| res:P8.S4.R27.L16 | SOUND | minor | 11 abbreviated `\LeanRef{...JA....}` pointers in (iii) | expanded to full names (all exist) |
| res:P8.S4.R27.L4 | OPEN (inherited) | - | assembly of L16, L20, L21 (steps (H),(B),(S),(A)) and the decay step (D) written out; inherits the L21 items and the normal-form items. Pass 3 had deleted rem:P8.S4.R27.L4.ledger although two (B) steps are not on the page | Ledger rem:P8.S4.R27.L4.ledger restored |
| rem:P8.S4.R27.ledger | SOUND after fix | - | false completeness claim (statement audit) | updated |

Verbatim Lean for the open items (pasted from `rhq.py` / `rhx.py`):

```
[theorem] Formalism.FourierDecayAlt.P.actual_start  (Formalism/HermitianCurvature/HermitianCurvatureProofs/InvariantOperatorUnderJacquet.lean:87-89, dom=259)
    87| theorem actual_start : Formalism.FourierDecayAlt.Q.ActualStart :=
    88|   actual_start_from_level_starts right_transfer_all_levels JacquetIntegral.detCore transfer_linear_local
```
```
[theorem] Formalism.FourierDecayAlt.P.capelli_vector_valued_all_levels  (Formalism/HermitianCurvature/HermitianCurvatureProofs/QxChain.lean:2549-2550, dom=1)
  2549| theorem capelli_vector_valued_all_levels : Formalism.FourierDecayAlt.Q.CVv := qx_chainAllBoth.2
```
```
[theorem] Formalism.FourierDecayAlt.P.qx_chainAllBoth  (Formalism/HermitianCurvature/HermitianCurvatureProofs/QxChain.lean:2543-2546, dom=60)
  2543| theorem qx_chainAllBoth : Formalism.FourierDecayAlt.Q.ChainAll ∧ Formalism.FourierDecayAlt.Q.CVv :=
  2544|   chain_recursion_from_single_descent chain_descent_relation restriction_mem restriction_good_family family_operators
  2545|     operator_preserves_fusion_forms transfer_linear_local weyl_level_element_properties
```
```
    15|     GTHyp P Bs X d → ∀ ρ : M.Ty P,
    16|       (d.L.nabs * d.L.nab - d.L.nab * d.L.nabs) * d.κ (dTy P ρ) =
    17|         algebraMap ℂ (Q.Pr (Q.RadSp P.k P.r Bs.z Bs.z' Bs.π Bs.π')) ((2 * M.aC P ρ * P.TT : ℝ) : ℂ) *
    18|           (d.L.GGi * d.L.GGi) * d.κ (dTy P ρ)
```
(the last is `GC.GTCCurvId`, the statement of `GC.curvature_identity_holds`.)

## LEDGER REMARKS

- Before this pass: 0 remarks titled "Ledger" (pass 3 deleted `rem:P8.S4.R27.L2.ledger` and `rem:P8.S4.R27.L4.ledger` and retitled `rem:P8.S4.R27.L12.ledger` as "Note"). Appendix D (`P16_S15.tex` lines 95-96) still cites the two deleted labels.
- Restored: `rem:P8.S4.R27.L2.ledger` (after the proof of L2) and `rem:P8.S4.R27.L4.ledger` (after the proof of L4), each listing only what is open, with entry points and dominated sizes.
  - L2.ledger (1) L18: start relations (`actual_start` 259 with `right_transfer_all_levels` 94, `Qx7.rtt_generic` 33, `Qx7.upper_from_steps` 42, `JacquetIntegral.detCore` 143, `determinant_hat` 114, `algebraic_quantum_determinant` 67); [nabla^*,SS_l] and the five-term Q11 formula (`NFx2.sc_main` 156, `NFx2.sn_main` 60 in `theorem_S_ring` 318). (2) L19: radial adjointness (17, 9), curvature identity (28; 37, 16), period integrality (62 in 151 in 433). (3) L15(iii): Capelli descent identity (60; 174, 59, 36).
  - L4.ledger: `PR.word_nonvanishing_holds` (28) and `PR.phase_invariance_holds` (60) inside `PR.polynomial_radial_holds` (489); dependence on L2.ledger (1),(2).
- Inherited items resolved (on the page now): former L12.ledger (analytic proof of L14: L17 + L14 with res:P8.S4.R31(A)); former L2.ledger (3) (section move, truncation and locality leaves: L19(iv)); former L4.ledger (H) (Capelli-minor and residue operators: L20) and most of (B) (scalar multipliers, fibre geometry, type projectors, modulus constancy, the polynomial finish: L21).
- Ledger remarks after this pass: 2.

## CHANGED BY THE REFEREE

res:P8.S4.R27.L14
res:P8.S4.R27.L18
rem:P8.S4.R27.ledger
rem:P8.S4.R27.L2.ledger
rem:P8.S4.R27.L4.ledger

(Proof text changed without statement change: res:P8.S4.R27.L18 Steps 1, 3, 4, 5; res:P8.S4.R27.L19 end of proof; res:P8.S4.R27.L15 (i) pointers and (iii); res:P8.S4.R27.L16 (iii) pointers; res:P8.S4.R27.L21 (iv) Step 2.)

## REQUESTS TO OTHER FILES

- `reviews/label_index.tsv` (editors): add `rem:P8.S4.R27.L2.ledger` and `rem:P8.S4.R27.L4.ledger` (remark, title "Ledger", file P8_S4_d).
- `P16_S15.tex` (Appendix D, rows of lines 95-96): keep the rows for `rem:P8.S4.R27.L2.ledger` and `rem:P8.S4.R27.L4.ledger` (the labels exist again); update their sizes to the restored contents; the row for `rem:P8.S4.R27.L12.ledger` (now a "Note") can be dropped. Referee 3's request to remove all three rows should not be carried out for L2 and L4.
- `P8_S4_g.tex` (`rem:P8.S4.R31.ledger` item (L2), line 717): it says `normal_form_actual` "is already proved in res:P8.S4.R27.L15(ii)(a)"; it is not: its start relations and two normal-form relations are open (`rem:P8.S4.R27.L2.ledger`(1)). Line 514 cites the normal form through L15(ii)(a) and inherits that item.
- `P8_S4_f.tex` (`rem:P8.S4.R07.ledger` (L6)) lists `normalFormFromModule_statement` via `theorem_S_ring` as open; this is consistent with the present finding and may cite `rem:P8.S4.R27.L2.ledger`(1).
