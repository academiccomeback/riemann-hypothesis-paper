# Evidence for P7_S6_a (units P7.S6.R01 and P7.S6.R02, file order)

Chunk 1 of 3 of Part VII, Section 6 ("From entries to columns; the operator system").
Body file: `E:/Riemann Hypothesis/paper/tex/sections/P7_S6_a.tex`.

Numbered results written (labels):
- `res:P7.S6.R01.L1` lemma: jet valuation <=> expansion in products of minors (Lean root 1 of R01, `ConclusionW`).
- `res:P7.S6.R01.L2` lemma: absolute values through an embedding iota_w (new, from `norm_le_iff`, `le_vAdd_of_norm_le`).
- `res:P7.S6.R01` proposition (unit R01), with remark `res:P7.S6.R01.rem`.
- `res:P7.S6.R02.L1` lemma: composition of lift bounds (`compose`).
- `res:P7.S6.R02.L2` lemma: orbit bookkeeping (`isReps_repsPl`, `sum_orb`, `FOrb_step`, ...).
- `res:P7.S6.R02.L3` lemma: entries at inert/signal places, at h_p=0 places, orbit sum bound (`entI_of`, `entC_of`, `sumI`).
- `res:P7.S6.R02.L4` lemma: one lift at inert/signal, h_p=0 and d places (`liftI_of`, `liftC_of`, `liftD_of`).
- `res:P7.S6.R02` theorem (unit R02), with remark `res:P7.S6.R02.rem` (Lean packaging).

Split of R02 (note said "Split REQUIRED"): lemmas L1 to L4 above, decided after reading the whole proof
`OrbitPlaces.lean` lines 505-1345 (the census said these lines were not read; they are now PROOF-READ).

Notation introduced locally (to be confirmed by editors): `w^s Lambda_(w)` (Lean `VGe`); "lift bound s at w" (Lean `KGe`/`KGe0`/`KGeTw`);
"column valuation >= s at (w,mu)" (Lean `ColGe`); "level-free" (Lean `LevelFree`=`LevFree`); "used label" (Lean `DV.Used`);
`Q(mu)` for the prime sets of the division record (Lean `DivX.Qp`); twisted forms `T` with superscript-T objects (Lean `TwForms`);
`F(u,mu)` for the structure used in lift bounds (base if mu=mu0, else T); kernel entry datum (Lean `KerEnt`) with
`R_{u,mu,i}(c)` (Lean `VQ`), `pr^s`, `pr^t` (Lean `prS`, `prT`), scalars `s_{u,mu,w,i}` (Lean `un`), `iota_w` (Lean `iL`);
entry datum (Lean `OrbitPlaces.Ent`) with units `\epsilon_w` (Lean `ep`; lunate epsilon, distinct from the fixed `\varepsilon`),
signs `sg`, Gaussians `beta`; `R_p` (Lean `repsPl`), `tp_p` (Lean `topsOrb`), `g^pl` (Lean `g0Pl`), `err_F` (Lean `errF`),
`beta_I` (Lean `betaI`), `g_S` (Lean `WeilJacquetShalikaLaw.g0S`), `low_Cs` (Lean `lowCs`), `rho_p = 1/(p^2-1)` (Lean `pzfp.rho`).
"Lift law with shift sp" names the property `OrbitPlaces.KForm`.

---

## P7.S6.R01.L1 (lemma: jet valuations and expansions in products of minors)

- `Formalism.MainNotions.DIV.Lemmas.theta_isometry_facts_hold` (first Lean root of unit R01) — PROOF-READ: `intro; apply cutKW_holds`; its statement is `OrbitPlaces.ConclusionW D` = for all l, N0, N1, nu, Th, B: `KvalGe <-> ExpansionCoeffValuationGe` (letters `Pl D`).
- `cutKW_holds := kw_of_cutSB coeffNormLE_iff_spanNormLE_of_hasCompl` — PROOF-READ; `kw_of_cutSB h := h minor_span_complement` — PROOF-READ.
- `coeffNormLE_iff_spanNormLE_of_hasCompl := GenFrameSpan.genFrameSB_of_span GenFrameSpan.stepSpan` — PROOF-READ.
- `GenFrameSpan.genFrameSB_of` — PROOF-READ (assembles `stepBack`, `stepSpan`, `stepSat`).
- `GenFrameSpan.stepBack` — PROOF-READ (ultrametric; "If" direction of the lemma).
- `GenFrameSpan.stepSpan`, `applyAt0_eq`, `Lj`, `Sj`, `Lj_inl_inr`, `minorXZ_expand` (uses `det_mul_rect`), `Gxz_expand`, `nablaX_eq`, `prodD_mem` (uses `det_submatrix_fun`) — PROOF-READ (Step 1: Cauchy–Binet; Lean's `det_submatrix_fun` gives "0 or an integer multiple of the sorted minor"; the text says "0 or ±", which is the same fact sharpened; only "integer multiple" is used).
- `GenFrameSpan.stepSat_of` — PROOF-READ (Step 3, saturation via the Z-projection; followed line by line).
- `GenFrameSpan.projZ` — PROOF-READ at top level (Step 2: per-letter projections from `MinorProdSpanHasCompl` at R = Z, tensored by `Tmap`); `Tmap`, `Tmap_monomial`, `Tmap_prod`, `prod_mem_span` — STATEMENT-READ.
- Definitions `CutKW.KvalGe`, `applyAt0`, `Gxz`, `minorXZ`, `ColChoice`, `nablaX`, `ExpansionCoeffValuationGe`, `KW`, `KWsb`, `MinorProdSpanHasCompl`, `nablaSpan`, `GenFrameSpan.StepBack/StepSpan/StepSat/ProjZ/nablaSpanC`, and the identical copies in `product_zeroth_first_parts` (ProductZerothFirstParts.lean lines 80-125) — READ.
- `minor_span_complement : PI.MinorSpanCompl` (dom 27) — STATEMENT-READ only. CITED instead: the complement (direct-summand) property of the Z-span of the products of initial-row minors of shape nu is quoted from standard monomial theory, Appendix A.8.5 (De Concini–Eisenbud–Procesi), as allowed by W4 (archive re-proofs of classical results not reproduced). Form used: for one letter, over R = Z, the Z-span of {prod_c det[x_{h,J_c(k)}]_{h,k<|c|}} in Z[x_{h,a}] has a complementary submodule. Comparison with the published statement: DEP's standard basis theorem (standard bitableaux form a Z-basis of Z[x]) plus the fact that the bitableaux with canonical row tableau span the same Z-module as the standard ones among them. The editors should confirm that A.8.5 is the entry that carries exactly this form (INFERRED match; A.8.5 is in the deps of R01).
- Disagreement: none with Lean. The census (C7-R27) said the equivalent form was "probably not needed"; it IS needed: the user `Formalism.MainNotions.Pk.sum_over_primes_service` discharges `OrbitPlaces.SB` with `theta_isometry_facts_hold` (direction KvalGe => Expansion).
- Results used not in deps of R01: none beyond R01's deps (A.8.5, P7.S3.R17 for the notion of jet valuation).

## P7.S6.R01.L2 (lemma: absolute values through iota_w)

- `OrbitPlaces.norm_le_iff`, `norm_p`, `le_vAdd_of_norm_le`, `mem_intW_iff`, `vAdd_mul`, `vAdd_inv`, `vAdd_pow`, `vAdd_npow`, `vAdd_one`, `vAdd_p`, `p_ne` — PROOF-READ.
- Route: the paper proves the formula |iota(y)| = p^{-val_w(y)/e_w} (multiplicativity + surjectivity of val_w), then deduces the comparison; Lean proves only the comparison `le_vAdd_of_norm_le` (via b^e p^{k2} vs p^{k1}). Equivalent route; recorded.

## P7.S6.R01 (proposition: from entry jets to one lift map) — Ready C

Lean declarations:
- `Formalism.MainNotions.OrbitPlaces.kform_of_ker` — PROOF-READ (lines 1621-1657). The printed statement is its conclusion `KForm Ee Dx T sp` for the entry datum with `nu = nuD`, `Th = E.Th`.
- `OrbitPlaces.kgeTw_of` — PROOF-READ (lines 1464-1585) = Step 2 of the proof, followed line by line (choice of `a` by `val_surj`, `r c = (n/|stab|)/n'`, `b = a p^{-k}`, `V' = sum (r c a^{-1}) v'`, `levelFree_lattice_condition`).
- `OrbitPlaces.kernelValuation_of_twisted`, `eMu0_symm_loc`, `K_heq` — PROOF-READ (Step 4).
- `OrbitPlaces.val_coprime`, `val_nat_nonneg`, `val_int_nonneg` — PROOF-READ (D' is a unit at w).
- `OrbitPlaces.stmtK`, `KernelFormRational`, `ofKer` — PROOF-READ (packaging; SB discharged by ConclusionW).
- `OrbitPlaces.KForm`, `KGe`, `KGe0`, `KGeTw`, `EntGe`, `EntK`, `SB`, `KmapRat`, `KFi`, `Stab0`, `SupSpansPsiPart`, `LevelFree`, `levelFree_iff` — READ (definitions).
- `Formalism.BasicNotions.KerEnt` (all fields), `KerEnt.UnUnit`, `lamV`, `nuD`, `NuRowOK`, `LevFree` (DataKerI.lean, all 188 lines) — READ.
- `Formalism.BasicNotions.TwForms` (DataKerP.lean) — READ (all fields; `A`, `A_T` used only in the statement).
- `Formalism.BasicNotions.DGamDef`, `GamMult`, `DGamDef.one` — PROOF-READ.
- `ColumnChain` (fields `cls`, `stab`, `DGam`, `DGam_pos`, `dvd_DGam`, `Y`, `de`, `rhoDet`, `rhoDet'`, `unf`, `sSharp`, `sDiv`), `ColumnChain.wt`, `Kmap`, `K`, `col`, `kerOpM`, `chainOpM` — READ; they match \cref{res:P3.S4.R01c}.
- `WeilJacquetShalikaLaw.VGe`, `DV.ur`, `intW`, `locW`, `vAdd`, `MemberForms.S` — READ.
- `DivX.Qp`, `degreeZero_partial_set_empty` (Qp mu0 = ∅) — READ.
- `DV.Used` (mu0, muStar, muStar', muAt w) — READ.
- `OrbitPlaces.kform_of`, `classSum`, `Vals`, `ValLat`, `PairGe`, `EntPair`, `AdmV`, `kernelAdm_of_values`, `stmtV_of_stmt` — PROOF-READ; an alternative route (via value lattices) that is NOT used by the user `sum_over_primes_service`; not printed.
- `CrystallineSemistableComparison.HT.KForm` (in lean_roots) — STATEMENT-READ: a structure on Hodge–Tate cup products, unrelated; FALSE ROOT (name collision of the index on the last name `KForm`). Should be removed from lean_roots.

Disagreements sketch vs Lean:
- The first Lean root `theta_isometry_facts_hold` is not the statement of the unit: it is the equivalence `ConclusionW` (printed as Lemma R01.L1, used in Step 1). The unit's statement follows `kform_of_ker`/`KForm`. Followed Lean.
- Sketch "w^{B - c_i v_w(D_Gamma)}": in Lean the exponent is `B - c_i * padicValNat p_w (D_Gamma(C_u))` in the p-normalised scale (`ur D w s = e_w s`); printed as `v_{p_w}(D_Gamma(u))` with w^s meaning val_w(λ) >= e_w s. Consistent.
- The KForm conclusion has `DGamDef` as premise; printed as hypothesis (D_Γ) in its used form `D_Γ(C_{u,μ}) = D_Γ(C_u)` (via `DGamDef.one`).
- Hypotheses (F) and (S) are stated in their twisted parts only (`KFi.2`, `Stab0.2`), the only parts used by `kform_of_ker`; Lean's `KFi`, `Stab0` also contain the base parts. Weaker hypotheses = stronger statement; recorded in the remark.

STATEMENT PASS (Ready C; no Lean identifier remains in the printed statement):
| Lean | meaning in the paper |
|---|---|
| `KerEnt` | kernel entry datum (K1)–(K7) |
| `KerEnt.lam`, `iL`, `iL_lam`, `iL_int` | (K1) λ_w, ι_w = λ_w∘σ0, O_(w) = {|ι_w| ≤ 1} |
| `KerEnt.Th` | (K2) series Θ_{u,μ,w,i}(c,c') |
| `VQ`, `ev`, `ev_inj` | (K3) R_{u,μ,i}(c), ev |
| `prS`, `prT` | (K4) pr^s, pr^t (ι_w-semilinear) |
| `prT_val` | (K5) |
| `lat_S`, `levelFree_lattice_condition` | (K6) lattice tests at steps i and i+1 |
| `un`, `un_ne`, `kform` | (K7) scalars and kernel formula |
| `UnUnit` | (U) |
| `KmapRat` | (Rat) |
| `KFi` (twisted part) | (F) |
| `SupSpansPsiPart`, `Stab0` (twisted part) | sp ∈ {0,1} and (S) |
| `DGamDef` | (D_Γ) (used form) |
| `TwForms` (`A`, `A_T`, `fm`, `e0`, `twist_preserves_base_lattice`, `embed_mul_block_embedding`, `eMu0`, `eMu0_lat`, `eMu0_emb`) | twisted forms T, isomorphisms e_0, e_j |
| `D.chTw u μ`, `memberColumns_twistedChain_base`, `D.e0Tw`, `D.PTw` | C_{u,μ}, C_{u,μ0} = C_u, ε_{u,μ}, Π_{u,μ} of (P8) |
| `DV.Used` | used label |
| `LevelFree`, `DivX.Qp` | level-free place, Q(μ), Q(μ0) = ∅ |
| `nuD` | ν_{u,i}(z) of (b) (row parameters ν^u_{i+1,ρ_z,r} of P3.S4.R06 (E1); `DV.nuRow` is 0-indexed) |
| `EntGe`, `pzfp.KvalGe`, `applyAt0`, `Gxz`, `minorXZ`, `ColChoice`, `nablaX` | entries have jet valuation ≥ B; G_I, ∇_J, Θ[·] of L1 |
| `KGe`, `KGe0`, `KGeTw`, `VGe`, `ur`, `vAdd`, `locW`, `intW` | lift bound s at w; w^sΛ_(w) |
| `vDG` | v_{p_w}(D_Γ(C_u)) |
| `ColumnChain.Kmap` | K_i^{c,c'} |

Results used not in R01's deps: P3.S4.R01b (places datum), P3.S4.R01c (column chain, D_Γ), P3.S4.R01d (integral structures), P3.S4.R06 (E1) (row parameters), P3.S4.R08a (A8) (source of D_Γ), P6.S2.R01 (cited for K_i). All earlier in file order. Forward mention of P7.S7.R41c in the remark only (not used).

Ledger: none.

## P7.S6.R02.L1 (lemma: composition) — part (a) of R02

- `OrbitPlaces.compose`, `chain_ge`, `KG.step`, `KG.loc`, `KG`, `VGe.add`, `VGe.torsion_combination_smul_eq_zero`, `VGe.smul`, `VGe.zero`, `locW_smul`, `base_map_mem_local_lattice` — PROOF-READ.
- `ValuationComposition`, `WeilJacquetShalikaLaw.ColGe`, `ColGe0`, `ColGeTw` — READ.
- Route: the paper uses w^sΛ_(w) = 𝔭^{⌈e s⌉}Λ_(w) (an O_(w)-module) instead of Lean's min-trick in `VGe.add`; equivalent.

## P7.S6.R02.L2 (lemma: orbit bookkeeping)

- `posPl`, `posPl_add`, `posPl_zero`, `posPl_period`, `posPl_mul_period`, `posPl_mod`, `posPl_fix`, `posPl_inj`, `nP_neZero`, `FOrb`, `FOrb_step`, `lpF_shift`, `lpFeasible_shift_sub`, `sum_orbits` (DataForced.lean lines 1-190) — PROOF-READ.
- `OrbitPlaces.isReps_repsPl` (lines 835-911), `bs_iter`, `bs_idem`, `mem_reps`, `posPl_eq`, `sum_orb`, `sum_zmod`, `fst_posPl`, `memA_orb`, `memBC_iff`, `sum_orbBC`, `sum_orbA`, `card_BC`, `tops_BC`, `sum_g0Pl` — PROOF-READ.
- `G.Inst` (bs axioms `bs_orb`, `bs_step`), `G.stepP`, `G.nP`, `G.reps`, `G.hP`, `G.partner`, `kindA`, `kindBC`, `topsBC` — READ; match P3.S4.R07a (a)–(e) and P3.S4.R06 (E2).

## P7.S6.R02.L3 (lemma: entries prime class by prime class; orbit sum bound) — parts of (b) of R02

- `OrbitPlaces.entI_of` (lines 1090-1127), `entC_of` (1142-1158), `sumI` (1278-1321), `nP_eq_one`, `card_Pl`, `nEven` — PROOF-READ.
- Definitions READ: `EntriesAtInert`, `EntriesAtC`, `OrbitSumBound`, `betaI`, `g0Pl`, `errF`, `topsOrb`, `repsPl`, `OrbGe`, `OneGe`, `BeOK`, `OrbOK`, `IsReps`, `orbMap`, `orbLoc`, `oneLoc`, `OrbitThetaExpansion`, `ThetaExpansionAllPlaces`, `ThetaExpansionRealPlaces`, `OrbitParityCond`, `EvenConditionsInert`, `EvenConditionsAtC`, `OrbitBoundWithoutOperator`, `OrbitValuationBound`, `OrbitsAddLowerBound`, `OrbitsAddAtConjugate`, `OrbitLetterBoundsAll`, `pzfp.Loc1`, `Loc1.AdmB`, `Loc1.ThmOne`, `Loc1.HidaSetting`, `pzfp.rho`, `pzfp.gam`, `Shape` (fields `xa`, `sizeA` used), `Ent` (fields), `G.g0`, `G.dl`, `aL`, `bL`, `EatI`, `EatX`, `EatX_of_not`, `FInert`, `HEv`, `HEv.ne_zero`, `HEv.not_isCs`, `IsCs`, `class_zero_trichotomy`.
- The expansion predicates (all-orbit, orbit, real-place expansion; (B1)–(B4); admissible one-letter data) are quoted by name from P7.S4.R01 and P7.S4.R09 (black boxes in the proof, exactly as in Lean, where they are only chained).

## P7.S6.R02.L4 (lemma: one lift) — part (c) of R02

- `OrbitPlaces.liftI_of` (lines 970-1015), `liftC_of` (1017-1035), `liftD_of` (1037-1060), `KGe.mono`, `VGe.mono`, `not_g_of_not_exc`, `succ_mem_lifts` — PROOF-READ.
- Definitions READ: `OneLiftInertBound`, `OneLiftAtC`, `OneLiftAtDiscriminant`, `ScaledGeneratorsInSup`, `lowCs`, `EvenConditionsAllReal` (= `UpperTheory.G2.HasThetaProductForm`, STATEMENT-READ), `EntriesAtDiscriminant`, `ValuationSumBound`, `TypePrimeNotDiscriminant`, `WeilJacquetShalikaLaw.g0S`, `ES` (= `Eval`), `vDG`, `Exc` (p | condN·g0·g1 with condN = Q_S q d, confirmed by `XLeOfSqLeFMulR` line 118), `Eval`, `EatC`, `EatD`, `ctD`, `EatI`, `ErrDefs` (fields `large`, `dgam` used), `ErrC.Large`, `SizeData₂.FDef`, `Fval`, `FvalP`, `FRamD`, `cls_ramD`.
- The product forms at type-Cs primes enter only through (Cs) => (SG); the paper states the lemma for an arbitrary family of properties P_p (a strengthening; the Lean predicate is `EvenConditionsAllReal`). Recorded in the remark.

## P7.S6.R02 (theorem: lift and column valuations without operator) — Ready C, Split REQUIRED

- `OrbitPlaces.lift_bounds_of_essential` (first Lean root; lines 1340-1343) — PROOF-READ (`lift_bounds_of_kernelForm hA.1 hA.2 hC`).
- `OrbitPlaces.lift_bounds_of_kernelForm` (lines 1326-1338) — PROOF-READ (assembly of the 18 clauses).
- `noOp_of`, `c_of`, `atD_of`, `int_of`, `sum_ite_one`, `sum_shape`, `one_mem_lifts` — PROOF-READ.
- Definitions READ: `admitted`, `AdmK` (10 clauses), `Core` (8 clauses), `Conclusion₂` (18 clauses), `NoOperatorOrbitBound` (= `WeilJacquetShalikaLaw.OrbitsWithoutOperator`), `JetConsequence` (= `MediumInertPrimeLengthBound`), `ValuationAtDiscriminant` (= `LossAtDiscriminant`), `LiftIntegrality` (= `IsotypicPartsInternalDirectSum`), `JetIntegralityBis`, `lowS`, `LT.Sram`, `SizeData₂.lifts` (= Icc 1 m).
- User: `Formalism.MainNotions.Pk.sum_over_primes_service` — PROOF-READ (lines 187-222): sp = 1, C6 = 11, C = 1; Core supplied by `DIV.Lemmas.OrbitEntryBounds.orbit_entry_bounds_hold` (P7.S4.R11); only the four clauses (d1), (d2), (d3), (e) are extracted (`J.four_orbit_conditions_of_proof`, PROOF-READ).
- `OrbitEntryBounds.orbit_entry_bounds_hold`, `orbit_entry_bounds_of_family`, `entry_divisor_bound_holds` — STATEMENT-READ (they are P7.S4.R11).

Disagreements sketch vs Lean (followed Lean):
- Sketch (b) "even order, or signal": Lean's one-lift bound at inert places covers inert class with h_p ≠ 0 (including type Cs, where the orbit term g_S is 0 and the bound comes from (SG)) or signal class; printed as in Lean.
- Sketch (c) "the same ... with their own error terms": Lean's bounds at h_p = 0 and at d are F − E_C − v_p(D_Γ) and F − E_D − v_p(D_Γ) (not F − E(u,j,w)); printed as in Lean.
- Sketch (d) lists `NoOperatorOrbitBound`, `JetConsequence`, `ValuationAtDiscriminant`: printed as (d), three cases.
- The theorem is printed with the hypotheses actually used (a weaker set than Lean's `admitted ∧ Core`, so a stronger statement); the Lean packaging (18-clause conclusion, of which 8 clauses repeat hypotheses) is described in the remark. Unused Lean hypotheses: `ThetaKernelShapeAtD`, `CLarge`, `OrbitRestriction`, `OrbitRestrictionAtConjugate`, the multi-letter half of `OrbitLetterBoundsAll`, the `Shape` fields other than `xa` and `sizeA`, and of `ErrDefs` all fields except `large` and `dgam`.
- Lean names in the census not resolved in the index: `AdmK` = `Formalism.MainNotions.OrbitPlaces.AdmK`; `inertClass` = `PrimeClass.inertClass` (paper: "of inert class"); `JetConsequence` = `Formalism.MainNotions.OrbitPlaces.JetConsequence`.

STATEMENT PASS for R02 (Ready C):
| Lean | paper |
|---|---|
| `OrbitParityCond` | (P) |
| `TypePrimeNotDiscriminant` | (Gd) |
| `EvenConditionsInert` | (I) |
| `EvenConditionsAtC` (1st, 2nd half) | (Re), (Cs) |
| `OrbitLetterBoundsAll` (one-letter half), `Loc1.ThmOne`, `HidaSetting` | (L) |
| `OrbitBoundWithoutOperator` | (O) |
| `JetIntegralityBis` | (Jt) |
| `Shape.xa`, `Shape.sizeA` | (Sh) |
| `OrbitsAddLowerBound`, `OrbitsAddAtConjugate` | (Ad), (Ac) |
| `OrbitValuationBound` | (V) |
| `EntriesAtDiscriminant` | (Dd) |
| `ValuationSumBound` | (VS) |
| `ScaledGeneratorsInSup`, `lowCs` | (SG), low_Cs |
| `KForm` | (LL) lift law (R01 (d)) |
| `SizeData₂.FDef`, `ErrDefs.large`, `ErrDefs.dgam` | (FE), (D_Γ) |
| `IsResidueClassZero`, `IsSg`, `HEv`, `IsCs`, `hP`, `PrimeClass.ramD` | inert class, signal class, ord(h_p) even, type Cs, h_p, class ramified at d (= {d}) |
| `Exc` | p | Q_S q d g_0 g_1 |
| `L.sc.X'' D.R.n`, `L.sc.a`, `L.sc.b`, `L.etaSz`, `L.Sc`, `Nm D` | X_♭♭(n), a, b, η, S_c, N_m |
| `L.F j w` (under FDef), `ES = Eval` | F(j,w) = F_{p_w}(j), explicit E(u,j,w) of P3.S4.R06 (E2) |
| `EatC`, `EatD`, `EatI`, `ctD`, `FInert`, `FOrb`, `FRamD` | E_C, E_D, E_I, ct_D, F^I, F^orb, F^D of P3.S4.R06 |
| `G.g0 X K (aL L) (bL L)`, `reps`, `gam`, `rho` | g_0^{(j)}(p,t_0), reps(p), ϖ_p, ρ_p |
| `LT.Sram` | S^ram_w(u) = S_w(0) ∩ V^ram(u) |

Results used not in R02's deps: P2.S4.R01a (X_♭♭), P3.S4.R02, P3.S4.R03, P3.S4.R07, P3.S4.R07a (gain record: h_p, n_p, pos_p, bs, reps, g_0, type Cs), P3.S4.R08a (A7), (A8), P7.S4.R01 (expansion notions), P7.S4.R09 (admissible one-letter data). All earlier in file order. Forward mention of P7.S7.R41c only in the section opener and remarks (not used in proofs).

Ledger: none (no step left unreconstructed). Open point for editors: confirm that Appendix A entry A.8.5 carries the direct-summand form used in Lemma R01.L1, Step 2 (archive proof `minor_span_complement`, dom 27, not reproduced per W4).

---

Compilation: `python build_section.py .../P7_S6_a.tex --name P7_S6_a` → OK, 17 pages, 0 undefined control sequences, 0 multiply defined labels, 38 undefined references (other sections; expected), 6 overfull boxes > 10pt (max 21pt, long inline formulas).

---

## REVIEW RESPONSES (referee P7_S6_a, review file paper/tex/reviews/P7_S6_a.review.md)

1. Conventions: identity `w^s Lambda_(w) = p^{ceil(e s)} Lambda_(w)` removed; replaced by the direct proof that `w^s Lambda_(w)` is an `O_(w)`-module (the argument of `OrbitPlaces.VGe.add`, PROOF-READ by the referee) and of the two inclusions (`VGe.smul`, `VGe.mono`). Fixed.
2. `epsilon_{u,mu}` renamed `epsilon^0_{u,mu}` (notation of P3.S4.R02 (P8)) in the conventions, R01 (a), R02.L1 statement and proof. Fixed.
3. R01.L1 Step 2: the cited form is now stated: (i) DEP standard bideterminant basis for every finite number H of rows; (ii) straightening of products of initial minors within products of initial minors (standard monomial theory for flag varieties); passage to the ring with infinitely many row variables by adjoining monomials. Fixed in the text; the editors' confirmation that A.8.5 carries form (ii) remains open (INFERRED match).
4. R01 (U), (Rat): quantifiers over the word u (and label, place) made explicit. Fixed.
5. R01 (a): Q is now an arbitrary family of finite sets of primes with Q(mu_0) = empty (application: P3.S4.R08a (A4)); no forward reference used in a statement. Fixed.
6. Row index r (fixed letter, C.1) renamed h in R01 (b) and in the entry datum of R02.L3. Fixed.
7. `Formalism.MainNotions.DIV.Lemmas.theta_isometry_facts_hold` (first Lean root of the unit) added to the Lean line of R01. Fixed. False root `CrystallineSemistableComparison.HT.KForm`: for the editors (blueprint).
8. R02.L2: definition of orbit representatives tied to P7.S4.R01 (7); R02.L3 and its proof: "theta expansion over all orbits", "theta expansion at real places", "orbit datum", "one-letter datum"; unit renamed upsilon_w (upsilon, upsilon'). Fixed.
9. R02.L3: "(B1) to (B4) ... with n = n_p"; "for a prime p >= 5 with n_p even and n_p >= 2". Fixed.
10. R02.L4: F(j,w), E(u,j,w) are now the ledgers of L (P3.S4.R03); (FE) also assumes E explicit for some error datum (P3.S4.R06 (E2)), which is the premise `ErrDefs.edef` of the Lean clauses (stated there with `ES = Eval`); proof of (i), (iii) cites (FE). R02 remark updated accordingly. Fixed (re-checked against `liftI_of`, `OneLiftInertBound`, `ErrDefs`).
11. R02.L4 (LL): "and (D_Gamma) holds" removed (unused; lift law of R01 (d) is unconditional); remark records that D_Gamma enters only through R01. Fixed.
12. Section opener: scope of the bounds stated precisely. Fixed.
13. R02.L3: parenthetical distinguishing rho_p from the signed places rho_z. Fixed.
14. W9 process (lemmas of a Split REQUIRED unit written before the editors' numbering and order check): not repairable by the referee; for the editors.
15. Overfull boxes > 10pt: long formulas displayed, R02 (d) split into (d1)-(d3). Fixed (0 overfull boxes > 10pt).

Recompiled: `build_section.py .../P7_S6_a.tex --name P7_S6_a` -> OK, 17 pages, 0 undefined control sequences, 0 multiply defined labels, 46 undefined references (other sections), 0 overfull boxes > 10pt. All 155 Lean names of the Lean lines verified with `rhq.py sig`.
