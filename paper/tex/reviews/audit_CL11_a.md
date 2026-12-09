# Statement audit CL11_a (Part XI, results changed or added by the closing edit of 30 Nov 2026)

Scope: the 45 results named in the batch (P11_S1, P11_S2_b, P11_S2_c, P11_S2_d, P11_S2_f, P11_S3_d, P11_S4_a, P11_S4_b, P11_S4_c, P11_S5_a, P11_S5_b, P11_S5_c), as they stood on 30 Nov 2026 after the closing edit. For every result, the printed statement was compared with the first Lean root on its `\Lean` line (rhq `sig`/`src`), unfolding the structures and predicates it uses.

Results whose statement text is byte-identical to the post-audit copy (`build/<key>_audit/body0.tex` of the earlier audits audit_P11_b/d/e) and whose surrounding definitions did not change (verified by a line diff of each file against that copy) are marked "unchanged": their earlier verdict was re-confirmed against the first Lean root at signature level (R17, R14.L5 corrected clauses present, R02.L2, R04.L6 re-read); the deeper unfolding of those earlier audits was not repeated.

Totals: 45 audited; 36 EXACT; 9 DEVIATION; 0 WRONG; 9 statements corrected; 1 result needs proof repair (P11.S1.R12.L1, Ledger added).

All changed files rebuild with 0 undefined control sequences: P11_S1, P11_S2_c, P11_S2_f, P11_S4_a, P11_S5_c (`build/<key>_audit`).

## Table

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P11.S1.R12.L1 | `GlobalTheory.LocSepTie.main` | DEVIATION (c) | Printed only the algebraic core ((T1),(T2),(P) imply i=i'); the root concludes `LocalisationUniqueness` (hypothesis (D) of R12) from `HeckeTied`, `CharLaws`, the independence of `locW` from the local index and the equality of `muC` | Added the root's statement as a second assertion; Ledger remark `rem:P11.S1.R12.L1.ledger` after the proof (proof covers only the first assertion) |
| P11.S2.R07.L13 | `Formalism.ExponentWindows.levels_mod_const_iff_of_no_down` | EXACT | (a) = `MNone`; (b) = `MD`, `MDU`; (c) = `MDD` + `WordConsts`; (d) = `MUD` + `WordConsts` (`LamLess` = Υ', `ext` = U(s)A, truncated `H-b` covered by (M4)) | none |
| P11.S2.R07.L14 | `Formalism.ExponentWindows.E.Full.constLift_of_word` | EXACT | `LevelModelSetting`, `LLift`, `ArcWord` (W0–W3 incl. `CLift`), `ConstLift` all match | none |
| P11.S2.R14.L17 | `GlobalTheory.T.breuilKisin_section_trivialises_invertPrime_tensor` | EXACT | `R` (rad = ℓ^{-k}), `invL`, `MMl`, `Mext`, `xiExt` match; "in particular" clause trivially proved | none |
| P11.S2.R14.L18 | `GlobalTheory.T.breuilKisin_mu_pow_smul_frobenius_mem_ainf` | EXACT (stronger) | drops the data `T` and hypothesis `I : Ident ...`, unused in the proof `BKGal.LiftStep.mu_pow_smul_mem` | none |
| P11.S2.R14.L19 | `GlobalTheory.T.lagrange_prime_pow_mem_isotypicDegreePoly_span` | DEVIATION | N was not declared; Lean allows e = ℓ^a − 1 for every a ≥ 1, printed only the section's e = ℓ^α − 1 | declared N ∈ ℕ; added a sentence that the formal statement allows any a ≥ 1 and the proof holds verbatim |
| P11.S2.R14.L20 | `GlobalTheory.T.monodromy_reduction_modulo_high_degree` | EXACT | `RingModHigh`, `ModHigh` (⊤ and isotypic), act–conn commutation, `ImageStable`, `Degrees`/`DegreeBounds`/`RaisesDegree` match clause by clause | none |
| P11.S2.R14.L21 | `GlobalTheory.T.vPow_lattice_le_image_add_lPow_of_finite_cokernel` | EXACT | `coker = M₂/F(M₁)`; constants 1 ≤ b, H+η+b ≤ ℓ match | none |
| P11.S2.R14.L22 | `GlobalTheory.LcSemisimple.chain_aeval_mem` | EXACT | identical | none |
| P11.S2.R14.L23 | `GlobalTheory.T.galois_eq_mul_kisinInf_tameSemidirect` | DEVIATION (part) | printed clauses 1–3 of a seven-clause conjunction without saying so | added a sentence naming the part and the four omitted clauses (unused in the paper) |
| P11.S2.R17.L1 | `GlobalTheory.T.blochKatoLocal_all_of_tateDuality_eulerChar` | EXACT (unchanged) | statement unchanged since audit_P11_b (EXACT) | none |
| P11.S2.R17.L4 | `GlobalTheory.T.blochKatoTop_of_localTateDuality_eulerChar` | EXACT (unchanged) | statement unchanged since audit_P11_b (EXACT); the new citation of R26 is in the proof | none |
| P11.S2.R17 | `GlobalTheory.T.blochKatoTop_of_localTateDuality_eulerChar` | EXACT (unchanged) | statement and its parenthetical (root formalizes (a)) unchanged since audit_P11_b | none |
| P11.S2.R26.L7 | `GlobalTheory.T.phiGammaModule_saturation_theorem` | DEVIATION (minor) | (a), (b) are correctly proved stronger forms (no goodness needed for lattice/CondC; (b) for arbitrary exact morphisms); but (c) first part required "good" (incl. (γ−1)N ⊆ XN) whereas `phiGamma_lattice_families_shift_inclusion` needs only `IsLat` and `CondAB` | (c) first part now assumes only the two goodness inclusions; closeness of Sen weights keeps "good" (= `ABC`) |
| P11.S2.R26.L8 | `GlobalTheory.T.obj_and_abc_of_model` | EXACT | (a) `obj_and_abc_of_model`; (b) `model_preimage_...`; (c) `senMultiplicity_subquotient_lattice_le` (instance at the frame weights); (d) `model_sup_alt`, `exists_largest_model'` | none |
| P11.S3.R14.L5 | `Formalism.MainNotions.N.K.realDisplayAllK_of` | EXACT (unchanged) | statement unchanged since audit_P11_d corrected it ((I4) with the c=1 covering and L9(a) structure present) | none |
| P11.S3.R14.L8 | `Formalism.MainNotions.N.K.StD.bKa_clause` | EXACT (unchanged) | unchanged since audit_P11_d (EXACT) | none |
| P11.S4.R10.L8 | `GlobalTheory.LocalSaturation.main` | EXACT (stronger) | `LocSat` for Λ = R; Lean's LocalFiniteness/LTD/LEC/ArchSig inputs unused (`locSat` uses only `TrivAbove`); `Tors` (m-power torsion) ⇔ ℓ-power torsion for R | none |
| P11.S4.R10.L9 | `GlobalTheory.LocalConditionCount.locCount` | EXACT (stronger) | `LocCount` for Λ = R; proof uses only `LocalFinitenessK` (component 4 of `ArchimedeanSignatureMatching`), which is A.11.1(a) | none |
| P11.S4.R10.L10 | `GlobalTheory.T.selmerObstruction_le_residualSelmer_simpleExtension` | EXACT (stronger) | `SelObs`; CohDimTwo and LTD dropped as unused; `NoInv`, `LocSat`, `LocCount` supplied by (Gal1–2), L8, L9 | none |
| P11.S4.R10.L11 | `GlobalTheory.T.residual_selmer_finrank_eq_dual` | EXACT | `EqDim` (`IsRes`, `IsDual` = T^∨_s) | none |
| P11.S4.R10.L12 | `GlobalTheory.ChooseForms.chooseH` | DEVIATION (part) | printed only the case ν(ι)=0 (e = 0 in `Corank`) of `ChooseH`, without saying so; `Sig i` is a Fintype, so "finite" is harmless | added a sentence naming the case and the omitted case ν(ι)>0 |
| P11.S4.R10.L13 | `GlobalTheory.ResRecip.reciprocity` | EXACT | `Recip` (`Position`, γ_β in inertia with φ(γ_β)=1, c ∈ k^×); `FirstHalf` supplied by the paragraph (`firstHalfLocalCohomologyVanishing_of_localDualityTheorems`) | none |
| P11.S4.R10.L14 | `GlobalTheory.ResOrder.core` | DEVIATION (minor) | "Z as in L2(i)" imported "without unit entries"; `Computes` asks only for the natural isomorphisms | Z is now any matrix with the natural isomorphisms (unit entries allowed); proof unaffected |
| P11.S4.R10 | `GlobalTheory.ExportClose.exportAt_of_bundles_alt` | EXACT | change is citations only; P14.S2.R28.L1, R28.L2, R28 exist and contain the cited notions (Galois sides and their HT condition through R28's Ledger (1)) | none |
| P11.S4.R10.L2 | `GlobalTheory.T.selmerPresentationMatrix_of_galois_cohomology` | EXACT (unchanged) | unchanged; no letter clash with the inserted paragraphs | none |
| P11.S4.R10.L3 | `GlobalTheory.TwSys.galois_twisted_selmer_auxprimes_of_matrix_and_bounds` | EXACT (unchanged) | unchanged | none |
| P11.S4.R10.L4 | `GlobalTheory.TwistChoice.exists_level` | EXACT (unchanged) | unchanged | none |
| P11.S4.R10.L5 | `GlobalTheory.TwistDet.propABCD_of_rel` | EXACT (unchanged) | unchanged | none |
| P11.S4.R04.L1 | `GlobalTheory.T.set_pt_of_setup_not_twisted` | EXACT (unchanged) | unchanged (file changes are in proofs/remarks) | none |
| P11.S4.R04.L2 | `GlobalTheory.T.localBlochKatoCondition_of_wachModules` | EXACT (unchanged) | unchanged | none |
| P11.S4.R04.L6 | `GlobalTheory.T.unramified_places_declared'` | EXACT (unchanged) | unchanged; structure re-read | none |
| P11.S4.R04a.L7 | `GlobalTheory.JumpSets.jumpLemma_a_of_admissible_alt_alt` | EXACT | (b): (AJ1) = `DeRhamFamilyAwayAlt` + `CrysIffWD` + first clause of `DeRhamJumpsDistinctCondition`, (AJ2) = `AdmDict`, (AJ3) = `AdmRead`, (SJ_ε) = `hodgeTateJumpsAtModulesForSign` (`JJ`, `JW`, `dualS`, `TypeU`, `ReadAt`, `PPm`); the sign is that of `AdmDict` as in the proof; (a) = `CloudCentreDistance`, `jcCondition`, `JumpAbsoluteBound` (+ disjointness, implied) | none |
| P11.S4.R04a.L3 | `GlobalTheory.T.hodgeJumpParameters_of_setup` | EXACT | new hypothesis (SJ_{ε₀}) = `hodgeTateJumpsAtModulesForSign D ep` of the root | none |
| P11.S5.R03 | `GlobalTheory.T.exists_localPositionData_off_exceptional_primes` | EXACT (stronger) | (a) assumes less than `JumpConditions` (3 counting clauses omitted); the Lean proof `position_data_exist` ignores that hypothesis (`_`); J(up,j,τ) = `JW` | none |
| P11.S5.R02.L2 | `GlobalTheory.T.invariantsBoundNonsplit_of_setup` | EXACT (unchanged) | unchanged; constants re-read against `InvariantsBoundsWithCoarseColumnConstant` with c = 120 | none |
| P11.S5.R03a.L5 | `GlobalTheory.UseLoc.main` | EXACT | (J) = `ConclusionJa D` = ∃ε, (SJ_ε) for all local indices | none |
| P11.S5.R07.D1 | `Formalism.BasicNotions.NTypes` (with `Pend`) | DEVIATION (minor) | (d) additions (labels, tame characters, label tie) match `Pend.lz`, `eSer_eq`, `om_*`, `inertiaCharpoly_eigenvalues`; but the parenthetical on omitted fields named only type-record compatibilities, while `inertiaCharpoly_character`, `prMt_type`, `zO_act`, `zL_stable`, `eSer_LL` are also omitted | parenthetical rewritten to list all omitted conditions |
| P11.S5.R07.L5 | `GlobalTheory.Pass.cutBound_of_steps_alt` | DEVIATION | residual hypothesis "residual irreducibility of rank r (U1)" is stronger than `ResidualAbsIrreducible` (r ≥ 2 and residual images span M_r(k_i)); good congruence objects were required also at level-prime indices with Z^good_i = ∅ (Lean's `TypePrimeChoiceLemmas` only under `HG`) | hypothesis replaced by the residual span condition (with pointer that (U1) implies it); good congruence objects only where Z^good_i ≠ ∅; dropped the unused name Q of the pending datum (clash with ε_Q); one phrase of the proof aligned |
| P11.S5.R07.steps | (remark; `GlobalTheory.Pass.NoCutStatement`) | DEVIATION (minor) | "bridge degree tie" undefined; step (15) stated with a hypothesis different from `ResidueStatement` (which takes `ResidualAbsIrreducible` and (G1)–(G4)) | defined the bridge degree tie inline (`tieBr`/`Br.DegW`); (15) restated with r ≥ 2, the residual span condition of L5 and (G1)–(G4) |
| P11.S5.R07.L6 | `GlobalTheory.Pass.GlobalStatement` | EXACT | change is the precise reference to (N15) = `GoodCongruenceObjects` (incl. normalised length of O/δ' = δ_ℓ(i)) | none |
| P11.S5.R07.L8 | `GlobalTheory.T.typeFamily_potentiallyCrystalline_common_tame_extension` | EXACT (stronger) | `StepPotDirect`: Fontaine (`hFo`), `tieBr`, π, its decomposition and π ∈ Y are unused in `PotDirect.main`; `tiePH`, `InertEq`, `PcrisTensorL` hold at every point (`Closing.closing_at_record`); the local ties and the automorphic-to-Galois compatibility are taken in the derived form used by the proof (`potCrys_of` uses only `PotCrysIffWD`; the compatibility as printed is what `compatR` derives from `tie0`, `adm2_alt`, `adm5`); dual part = `StepPotDual` | none |
| P11.S5.R07.L9 | `GlobalTheory.StepLiftPf.main` | EXACT (stronger) | `StepLift`: printed for representations of any rank (Lean n_V); `PotFam`, `JumpFam` (|U| ≤ N+1), `LiftFamW`, `eMax` match | none |
| P11.S5.R07.L10 | `GlobalTheory.T.localCountDirectLifting_proof` | EXACT | `StepLocDirect`/`StepLocDual`, `LocBoundP` (`lenMod` = length of (S+H)/H), `SubTw`; `PotDRL` holds at every point | none |
| P11.S5.R07.L11 | `GlobalTheory.T.length_heckeQuotient_le_cocycleSpan_determinant` | EXACT | (b) = root (`ccOff` = ev_π(I_{Y_π}), `NoChiOff` = (NC)_Y, `cocW` with cut condition); (a), (c) (c=1 strengthened to 0, true) from the listed roots | none |

## Details for the DEVIATION results

### P11.S1.R12.L1 (fault (c))
First root (`Development/AbelianVarietyTheory/Proofs/SatakeParameters/LocalizationEqOfHeckeAgreementTwistLaws.lean:69`):
```
theorem main : ∀ (D : D7) (M : MtFam D), HeckeTied D M → CharLaws D.nd D.naut →
  (∀ i i' σ v, IsSplitPl D.host v → D.naut.locW i σ v = D.naut.locW i' σ v) →
  (∀ i i', D.nd.j i = D.nd.j i' → D.nd.w i = D.nd.w i' → D.naut.muC i = D.naut.muC i') →
  KillingConditions.LocalisationUniqueness D
```
`LocalisationUniqueness D` = for i twisted, j_i = j_{i'}, w_i = w_{i'}, every good σ with `AtM i σ`, `AtM i' σ`: i = i' (hypothesis (D) of R12). The printed lemma stated only the step of its proof after (P) has been derived from `AtM` and the laws (`hpar`, via `isoLoc_twist_of_laws`). (T1) = `HeckeTied.sameO`, (T2) = `HeckeTied.sep`, `heckePol`, `SplitOut`, `iotaO = iotaOC` were checked and match. Correction: the Lean statement added as a second assertion; Ledger `rem:P11.S1.R12.L1.ledger` (the derivation of (P) from the three laws is outlined in the existing remark `res:P11.S1.R12.ledger`).

### P11.S2.R14.L19
`∀ l e a, 1 ≤ a → e + 1 = l ^ a → ∀ Sig c A' N, Sig.card ≤ N → 2*A'+2 < l → ∃ α β, C(l^(2*(N-1)*maxPeriod l Sig)) = α*P₁ + β*P₂`. N is a natural number (the printed statement used it undeclared); a is arbitrary, the paper fixes α = (ℓ−1)!. Truncated N−1 is harmless (N = 0 forces Σ' = ∅, per = 0).

### P11.S2.R14.L23
The root is a conjunction of seven clauses: (1) g = h·k, h ∈ G_{K_α}, k ∈ G_{K_∞}; (2) every k ∈ G_{K_∞} covers some γ; (3) every γ is covered; (4) uniqueness of the covered γ; (5) multiplicativity; (6) `Covers k 1 ↔ k ∈ ϖ.GfieldInf a`; (7) inertial covering of μ_e with ζ·ϖ₀ = k'(ϖ₀). The printed lemma (a)–(c) = (1)–(3); a part of the root, now named as such.

### P11.S2.R26.L7
`phiGamma_lattice_families_shift_inclusion : ... (∀ i, IsLat (N₁ i)) → (∀ i, IsLat (N₂ i)) → CondAB D.φ w (h−w) N₁ → CondAB D.φ w (h−w) N₂ → ∀ i, sh (sg l h i) (N₁ i) ≤ N₂ i` (no `CondC`). The printed shift inclusion required "good" lattices, which in D3(b) includes (γ−1)N ⊆ XN. The printed proof of the shift inclusion uses only the two inclusions. `senWeights_close_of_height_gamma_conditions` assumes `ABC` (= good), so the second part keeps "good".

### P11.S4.R10.L12
`ChooseH bkP i : ∀ T, (∀ s ∈ T, GalHyp) → ∃ R, ∀ z L small, ∃ h U, ... → ∀ s ∈ T, Corank bkP i s φ φ' (if nu X i = 0 then 0 else 1)`. The printed lemma is the case ν(ι) = 0 (e = 0: the only class is 0); now named as such, with the omitted ν(ι) > 0 case (no two independent classes) described.

### P11.S4.R10.L14
`ResOrder.core ... (hC : Computes bkP i s M d Q (Φ.map toLam)) ...`; `Computes` (`TwSys.Computes`) is the existence of natural isomorphisms ker(Φ | B^a) ≅ Sel(B) for ℓ-power torsion B, with no condition on unit entries. "As in L2(i)" imported "without unit entries" (L2(i)'s existence statement).

### P11.S5.R07.D1
`Pend` fields not rendered and not covered by the old parenthetical: `inertiaCharpoly_character` (labels of twists by characters of label X−u have roots multiplied by u), `prMt_type` (types of Π project into the Hecke eigenspace of pt(Π), or to 0), `zO_act`, `zL_stable`, `eSer_LL` (rows datum/type record), `om_tg`. The additions of the closing edit were checked: `LzData.lab_spec` (monic, degree, constant term ≠ 0), `eSer_eq`, `om_one/om_mul/tameInertiaChar_mul_root/om_wild/om_open/om_inj`, `inertiaCharpoly_eigenvalues` all match the printed text.

### P11.S5.R07.L5
`cutBound_of_steps_alt : NoCutStatement → ∀ D P HW F CT, adm5 → adm12 → TieInePoly → admT CT → LocalPushoutProposition → ResidualAbsIrreducible → TypePrimeChoiceLemmas → admDZ P → GaloisFamilyConditions' → admG5 → admG6 → admTB → admBK → admBC → LocalGlobalCompatibility' → FontaineAtPlacesOverL → tie0 → tieChi → CongruenceAtTypePrimes' CT (… LocalCongruenceBound CT eta i ρ π (vccCut i Xs π))`.
`ResidualAbsIrreducible := 2 ≤ r ∧ ∀ i, HG i → ∀ rb, IsRhoBar i rb → span_k (range rb) = ⊤`, whereas (U1)'s `ResidualIrreducibleRankR` asks for absolute irreducibility over k̄ plus a characteristic-polynomial condition at `gam0`: strictly stronger. `TypePrimeChoiceLemmas` is assumed only for i with `HG` (Z^good_i ≠ ∅); its only use in the proof is the existence part of `WildIdempotentChoice` (`obtain ⟨S0, hS0, -⟩`), so (N15)-existence is a correct (weaker) replacement once restricted to HG indices. Other hypotheses checked: `admBK` = `LocalSituation.Conclusion5` = (BK1)–(BK5); `LocalPushoutProposition` = `BlochKatoDuality.Conclusion1 ∧ Conclusion2` = R17.L2 (a),(b); `adm5` = strong multiplicity one; `adm12` (crystalline restriction; its multiplicity clause unused by `PotExt.main`); conclusion matches `LocalCongruenceBound` (2f(2r+2t)e_max with N₀, r').

### P11.S5.R07.steps (remark)
`NoCutStatement = CentralIdemCoeff ∧ StepCentral ∧ StepDeg ∧ StepTypeAlt ∧ StepPotDirect ∧ StepPotDual ∧ StepJumpDirect ∧ StepJumpDual ∧ StepLift ∧ StepSub ∧ StepCont ∧ StepLocDirect ∧ StepLocDual ∧ StepHfChar ∧ ResidueStatement ∧ GlobalStatement` — sixteen steps, numbered as in the remark. `StepDeg` assumes `tieBr` = `∀ i w, Br.DegW` (`finrank K_w = locDeg E w`), printed as the undefined "bridge degree tie"; `ResidueStatement` assumes `ResidualAbsIrreducible` and `GaloisFamilyConditions'`, printed as "absolutely irreducible and span (residual irreducibility of rank r)".

## Notes (no change made)
- The builds report overfull boxes (P11_S1 max 33pt, P11_S2_c 34pt, P11_S2_f 65pt, P11_S5_c 52pt; P11_S4_a none); their origin was not examined (layout only, not a statement matter).
- P11.S4.R10 (B) cites P14.S2.R28 for Galois sides and their Hodge–Tate condition; R28 itself refers these to its Ledger (1). The citation exists and is accurate as a pointer.
