# Statement audit C2P8_b (2 Dec 2026)

Scope: the 43 results listed in the batch (files `P8_S5_a`, `P8_S5_b`, `P8_S5_c`, `P8_S5_e`, `P8_S5_f`, `P8_S5_g`). Every first Lean root named on the `\Lean` lines exists (checked with `rhq.py sig` by a script, `build/scratch_audit_C2P8_b/roots.py`; the bare name `locMassTyp` of R06.L13 is a real root-namespace theorem).

Totals: EXACT 21, DEVIATION 2, WRONG 2, NOT CHECKED 18. Statements corrected: 4. Proof repair needed: 1 (R24).

Builds after the edits: `P8_S5_b_audit` OK (0 undefined control sequences), `P8_S5_c_audit` OK (0), `P8_S5_f_audit` OK (0); only undefined references to other files.

## Table

| id | first Lean root | verdict | what differed | what was changed |
|---|---|---|---|---|
| P8.S5.R03.L11 | Formalism.L2.SG.Pf.locUnram_holds | EXACT (ii is a stronger form) | (i) = `LocUnram … thTriv` (fL, gL, x0L, autP unfolded). (ii): Lean `thRestricted_holds_of` also assumes `NormRepExists` (a normal representative at every point where the term is relevant and generic) and `EligRel`. The paper assumes only one normal representative at some point. The argument holds as printed: `nrep` gives `AtMat (ptT γ) (zT γ)` directly, and `tupZ_restr`, `good_cofinite` and `shift_isGL` then apply at `ptT γ`. | none |
| P8.S5.R03.L12 | Formalism.L2.SG.Pf.scalKind_of | EXACT | `ScalKind`: `EligAt` = generic ∧ G≠0 ∧ at; `TermScal` = scalar pair with s0=1; `kind` = ζ | none |
| P8.S5.R03.L13 | Formalism.L2.SG.Pf.thSome_holds | EXACT | hT (mod g_S^2), `NormRepElig`, `ThSome` match | none |
| P8.S5.R03.L6 | Formalism.L2.SG.Pf.Coef.rowsDatumP_of_deep | EXACT | `RowsDatumP` (closed by `CutLeavesDeep_outright`). `SigOK` is left out because `sigOK_holds` proves it for every point. Clause (0) is extra but proved (`eligFinite_of`). `Formula` includes 0<C. `PrimeHyp` = (N8). `TermScal` is symmetric on G≠0 terms (`ScalarEquivT_holds`). | none |
| P8.S5.R24.L1 | Formalism.L2.SG.Closed.CovolRef_outright | EXACT | `CovolRef` (ref_u on both factors). The "more precisely" claim is `covol_refN`; `covolumeExponent` = e_DF/2. | none |
| P8.S5.R24.L5 | Formalism.L2.SG.Pf.NcS.SplitPf.splitOm_of_intWitt | EXACT | `SplitOm` (StdHyp, lattice, SWa1 ∧ StabilizerFirstChernCompatibility = SW(E/F,J), IsTextNorm, IsOmT, IsCompatT, 0<μGf(Kf)<⊤). `Frame` carries no relations. Π>0 follows. `IntWittAE` is closed. | none |
| P8.S5.R24 | Formalism.L2.SG.Pf.NcAllC.ncTieC_of_closed | DEVIATION (corrected) | (i) carried the extra hypothesis (MD). The first root has no such hypothesis and proves the conditions inside `ncTie0All_of`. Parts (ii)–(vi) match `RealBracket` (ψ standard at infinity), `omV_holdsX`, `AprimeInf_holds`, `CovolRef_outright` and `realObj_inInfinityX_jsz` (as in audit_P8_e). | (MD) is now a named list of conditions that is not assumed. A Ledger `rem:P8.S5.R24.MD.ledger` was added after the proof. |
| P8.S5.R06.L13 | locMassTyp (= TypLocAt) | WRONG (corrected) | The hypothesis "Λ_v is ψ_v-self-dual" is not Lean's `IsSDLoc` (self-duality for h, values in O_{E_v}). The two differ at places where the different of F is non-trivial, which the hypotheses allow. | The hypothesis now reads "self-dual for h", with the definition written out. |
| P8.S5.R06.L4 | Formalism.L2.SG.PoincareAmplitudeLowerBounds.MassDataHypAll | EXACT | The hypotheses match (including 0<Θ). `ConcTie`, `Stand` and `MassDataHyp` (13 relations) were unfolded. MassDataHypAll is closed with SW and UG (`theoremS_leaves_of_carrierG`). `GapHyp`, `PtRepExists` and `NuQPin` were matched by name only. | none |
| P8.S5.R06.L5 | Formalism.L2.SG.PoincareAmplitudeLowerBounds.LinkAll | EXACT | `PB.Link`: `pairSum` includes the Γ1 factor; typ : P≃Bool×InfinitePlace E with g1=g_0, g2=g_1 (an existential, so the labelling does not matter) | none |
| P8.S5.R06.L15 | Formalism.L2.SG.Pf.Cnt.orbitFiniteR_of | NOT CHECKED (partly) | (i) = `OrbitFiniteR` (cntE); (ii) = `RatPair` + `RowsGroupoid`; (iv) = `DensAllAt` (truncated k−1−c_J is harmless, since c_J ≤ 2ρ+2). (iii) `GlueMass`: `MassConst`/c_mass and nM were not unfolded. | none |
| P8.S5.R06.L8 | Formalism.L2.SG.PoincareAmplitudeLowerBounds.FormulaC | EXACT | `Formula` with `cExpl` (LocTied, Stand, cong) | none |
| P8.S5.R06.L16 | Formalism.L2.SG.Pf.VolPinAsm.dictC_holds | NOT CHECKED | `DictProps`, `CovolOne3C` and the index statements were not unfolded. Note: `DictC` does not require genericity. | none |
| P8.S5.R06.L9 | Formalism.L2.SG.VolPin.VolumeOddGeneric | EXACT | Lean gives `(μR K).toReal = volIdx`. Since `volIdxFinP` makes both indices finite and non-zero, volIdx>0, so μR(K) is finite and the printed equality holds. relIndex order checked. | none |
| P8.S5.R06.L17 | Formalism.L2.SG.Pf.amplitude_lower_bound_real | NOT CHECKED (partly) | (i) = `AmpValLowerC`. Lean needs only a Hida setting with completion, Stand, i0=i0', NuQPin and g≥3; the printed context is a specialisation. (ii) and (iii) were not unfolded. | none |
| P8.S5.R06.L10 | Formalism.L2.SG.PoincareAmplitudeLowerBounds.RowsSumC | EXACT | (i) `RowsSumC`/`RowsSum`; (ii) `RowFormAllP`/`RowFormC`. The thresholds are uniform, as the last sentence says. `rowNorm` multiplies nc by ∏α_D. | none |
| P8.S5.R06.L14 | Formalism.L2.SG.Pf.FinXP.fibFin_holds | EXACT | `FibFinAll` and `PairIndepAll` hold for every Hida setting with completion. `VolPosC` needs `LevelSubgroupNormalized`, which `level_subgroup_properties` proves for every setting. Neatness holds always (`neatKu_full`), so the neatness hypothesis is harmless. | none |
| P8.S5.R06.L11 | Formalism.L2.SG.PoincareAmplitudeLowerBounds.FinXC | EXACT | `FinX` has 9 fields, under `WuDecayOfGap` and `RowsFinDim` | none |
| P8.S5.R11.L15 | GlobalTheory.HL.CoordExist.exists_coord | NOT CHECKED | root exists; not unfolded | none |
| P8.S5.R11.L4 | GlobalTheory.local_nongeneric_bound_record_family | NOT CHECKED | root exists; `NonGenericLocalBound` not unfolded | none |
| P8.S5.R11.L11 | Formalism.L2.SG.LeadingMinorsNonvanishing.atSomeAll_holds | NOT CHECKED | root exists | none |
| P8.S5.R11.L6 | Formalism.L2.SG.NGCut.StepClass | NOT CHECKED | root exists | none |
| P8.S5.R11.L14 | Formalism.L2.SG.Pf.residue_le_height_nonprime | NOT CHECKED (partly) | (i) agrees: `RelG` = the L4 hypothesis list, `StepHp` = q_F ≤ H_P, ¬`PrimeTo`. Lean also has `M.OK`, taken as part of the local notation. (ii) and (iii) were not unfolded. | none |
| P8.S5.R11.L7 | Formalism.L2.SG.NGAnalytic.StepLocGenPinnedC | NOT CHECKED | root exists | none |
| P8.S5.R11.L12 | Formalism.L2.SG.NGPin.stepPinExists | NOT CHECKED | root exists | none |
| P8.S5.R11.L13 | Formalism.MainStatements.RowRest.analytic_pinnedTheoremB_uniform | NOT CHECKED | root exists | none |
| P8.S5.R11.L8 | Formalism.L2.SG.NGAnalytic.StepPinExists | NOT CHECKED | root exists | none |
| P8.S5.R11.L10 | Formalism.L2.SG.Pf.choice_massData | NOT CHECKED | root exists | none |
| P8.S5.R11.L9 | Formalism.L2.SG.NGCut.MassDataAdmissible | NOT CHECKED | root exists | none |
| P8.S5.R14.L9 | CompanionTheory.FamilyDerivativeExpansion.DecS.decay_infinite_range | DEVIATION in (i) (corrected); (ii), (iii) NOT CHECKED | (i) `DecInf` assumes `GapOK` (h≥120N³ and two lower bounds for a(h)). The parenthesis "(h≥120N³)" stated only the first. The pairing ⟪v0,σ(x)w⟫ against ⟨σ(x)v0,w⟩ is equivalent because gN is the Frobenius norm and is invariant under inversion. a(h) agrees with `aOf`. | The parenthesis now names both inequalities. |
| P8.S5.R14.L4 | CompanionTheory.WaveGrid.WEnd.In91 | NOT CHECKED | root exists | none |
| P8.S5.R14.L11 | CompanionTheory.WaveGrid.TypeHC.exists_place | EXACT (stronger form) | Lean gives ∃Cb without a sign. The proof takes Cb from `top_lift_exists` (`TopLiftExists3`: 0≤Cb), so the printed C_b ≥ 0 is proved. | none |
| P8.S5.R14.L8 | Formalism.L2.SG.Pf.BesselExpansion.topLevelBesselHypothesis | NOT CHECKED | root exists | none |
| P8.S5.R14.L5 | CompanionTheory.WaveGrid.WGlue.WLoc1 | NOT CHECKED | root exists | none |
| P8.S5.R14.L10 | Formalism.MainStatements.RankOne.cell_big | WRONG (corrected); (iii), (iv) NOT CHECKED | (i) and (ii) used the exponent a(h)−1 with h never introduced. Lean `cell_big` quantifies over every h with `GapCell k r h`, and `cell_small` over every h with `GapOK` and `GapCell`. | (i) and (ii) now quantify h with these conditions. |
| P8.S5.R14.L6 | Formalism.MainNotions.FrameBoundFromBesselTorus.OneBesselTor | NOT CHECKED | root exists | none |
| P8.S5.R18.L11 | Formalism.MainNotions.BridgeLemma₂.rows_count | EXACT (stronger form) | Lean assumes the universal `MeanFlagPairCount`, but its proof uses it only at (Y.F0, Y.what₂, Z′, Z″, s, D_e). The printed hypothesis is exactly that one case. | none |
| P8.S5.R18.L6 | GlobalTheory.T.loopRowBounds_along_family_largeGaps | EXACT | The three named inputs, the constants, the thresholds, (a) and (b) all match. Sub-predicates (rows_TiesF, TermVolumeSmallCellBound, RowsND/Deg/One) were matched by name. | none |
| P8.S5.R18.L12 | GlobalTheory.T.covolume_integralUnipotentStabilizer_of_term | EXACT | quantifier order, hypotheses and conclusion match | none |
| P8.S5.R18.L13 | GlobalTheory.T.stabiliserCovolume_le_rootCoordinateCover | EXACT | matches | none |
| P8.S5.R18.L7 | GlobalTheory.T.stabiliserCovolume_relevantTerm_le_heightPow | EXACT | `volRC`/`covR` use the toReal convention. This is harmless: L13 with L12 makes μR(K) finite. | none |
| P8.S5.R18.L8 | GlobalTheory.T.localBesselJFactor_all_words_of_gap | EXACT | `JFactN`; P1 = ∏_τ j1 | none |
| P8.S5.R18 | Formalism.L2.SG.ThmSOwn.LoopRowS | EXACT | `LoopRowS 3 𝒞 sel` (C0 = 3 is in the CH slot, g_F = (C_YL+1, 1/4, 3, 1/2, C_Tu)). It is proved by `loop_rows_closed_gap` from TuSize and the ranks row. The five inputs are closed in Lean: `rowsFinDim_link`, `besselOfW_holds`, `uniqGap_holds` → `hyp_of_uniqGap`, `wuDecayOfGap`, and R31. epsL and ddC match. | none |

## Details: DEVIATION and WRONG

### P8.S5.R24 (DEVIATION; Ledger added; needs proof repair)
The first root is `Formalism.L2.SG.Pf.NcAllC.ncTieC_of_closed` (NcAllC.lean:37-50). Its hypotheses are hCov (CovolRef), hSW (SWXS), hHyp (HypX), hMC (MeasCompatψ), hStd (StdHyp), hLat, hdet′, hdet, hPC (ProdConv), hL and hL′ (LocTieX), hTF (TypFacts), hQ (QuotVolPosC), 0≤sd, 0≤C, 0<Th, hcong and hRR (IsRowReps). The Fact instances GaugeVolUD, RhsWLim and HermRepUnram are proved elsewhere (`hermRepUnram`). Its conclusion is `NcTieC … (cExpl D F0 what₂)`.

There is no hypothesis on the mass datum. The eight conditions (positivity, mass, masses, level subgroup, ordinary, typed, volumes, vol_{Ha′}=vol_G) are proved inside `ncTie0All_of` (NcAllS.lean:110-138) from the hypotheses above. The lemmas are `MassDataX.pos_bCF … hSW hHyp hPC hStd.2.2.1 hMC hdet hQ hsd hC0 hTh`, `inMass_bCF`, `inMasses_bCF … hHyp`, `inLevelS_bCF … hHyp`, `inOrdinary_bCF … hPC`, `inTyped_bCF … hHyp hPC hL hL' hTF …`, `inVolumes_bCF … hSW hHyp … hMC hdet` and `volHa'_eq … hSW … hMC`.

The printed (i) assumed them as (MD), so it was a weaker statement than the root. hLat and hdet′ are not printed either. This is a correct stronger form, because they hold for every Hida setting: `X.B.I.L_fg`/`L_span`, and `standard_gram_nondegenerate` + `frame_stdX` (see `normalizing_constants_all`). The printed proof argues both in Step 2.

Change: (MD) is now the name of the list of conditions, and the statement says they are not assumed and follow from the hypotheses. The Ledger `rem:P8.S5.R24.MD.ledger` says that Steps 1 and 5 of the proof still invoke (MD) and must derive it from the hypotheses of (i), as the lemmas above do.

### P8.S5.R06.L13 (WRONG; corrected)
The first root `locMassTyp` (OrbitalBoundsConclusion/LocMassTyp.lean:7-10) proves `Formalism.L2.SG.LocVol.TypLocAt`. Its hypothesis on the lattice is `IsSDLoc σ J v Λ` (LocVol.lean:285-287): `∀ y, y ∈ latLoc v Λ ↔ ∀ x ∈ latLoc v Λ, hR (Fv F v) σ J x y ∈ OEv v`. That is self-duality for h, with no character.

The paper's "Λ_v is ψ_v-self-dual" means duality for ψ_v∘Tr∘h. The two notions differ by the local different of F. The hypotheses (g prime, g ∈ 𝔭_v, Nv = g, v unramified in E) allow v to be ramified over ℚ, and there the different is non-trivial. So the printed statement was not the Lean statement.

The rest matches. StdHyp is the standard character together with CM and non-degeneracy. The frames are `IsStd` with norms T, T′. `UnramAt`, the lattice, g prime, absNorm = g, etaV = 1 match. The congruence `κ•F0 P′ − F0 P ∈ g·Λ_v` is on the ρ+1 vectors (e, z). LocTieW is ∃μS0 compatible with omAt, with μS the product with sdE. The frames are primitive. The conclusion is `Mv/volU(deep) = μG(Kv)μG(Knatv)/(μS(KSv)μS′(KSv′))`, with real division.

Change: the hypothesis now reads "self-dual for h (y ∈ Λ_v iff h(x,y) is integral in F_v⊗E for all x ∈ Λ_v)". The proof does not use ψ_v-duality (R06.L4 applies L13 through `sdLocX_holds`, which is h-self-duality), so no Ledger was needed.

### P8.S5.R14.L9 (DEVIATION in (i); corrected)
`decay_infinite_range : DecInf` (ThreeDimData.DecInf, BesselNonvanishingReduction.lean:133-142) assumes `GapOK k r h` (lines 32-35). That is 1≤k, 120N³≤h, 2·Mexp(AS+AG)+AG+3 ≤ aOf r h and 9(r+1)N²+3AG+3 ≤ aOf r h. These are exactly the gap conditions of P6.S6.R43d (ii). The printed parenthesis "(h≥120N³)" summed this up as the first inequality only, and read literally it is too weak a hypothesis.

Change: the parenthesis now names both lower bounds for a(h). Parts (ii) and (iii) (bigCellDerivativeExpansion…, momL_le) are NOT CHECKED.

### P8.S5.R14.L10 (WRONG in (i), (ii); corrected)
`cell_big (hk : 1 ≤ k) (L) (κN≠0) (κN≠⊤) {h} (hC : GapCell k r h) (c, all c a ≠ 0) (μ, μᴴ Hb μ = Hb) : Cell L (aOf r h − 1) (bigCell c μ) (dirac 1) (pairMeas L)`. `GapCell k r h` is 10(r+1)²(AS+AG)+2AG+4 ≤ aOf r h (AmpOrbOfAmpDD.lean:103-106). `cell_small` additionally needs `GapOK k r h`.

The printed (i) and (ii) gave the exponent a(h)−1 with h never introduced. The printed gap hypothesis bounds |λ_s−λ_s′| and does not determine h. The statement was therefore ill-defined.

Change: (i) now holds "for every real h with 10(r_S+1)²(A_S+A_G)+2A_G+4 ≤ a(h)", and (ii) "for every real h satisfying this inequality and the gap condition of P6.S6.R43d (ii)". The proof's "exponent a(h)−1" now refers to these h, so no Ledger was needed. Parts (iii) and (iv) are NOT CHECKED.

## NOT CHECKED
- R06.L15: part (iii) (GlueMass: MassConst and c_mass, nM against the printed n_M^{k−1}, IsCMUnram, PosDefOn).
- R06.L16: all parts (DictProps, CovolOne3C, Chart, volIdxFinP form).
- R06.L17: parts (ii) and (iii).
- R11.L4 to R11.L15: all 11, apart from R11.L14 (i). Only the existence of the roots and the top-level shape of L4 and L14 were seen.
- R14.L4, R14.L5, R14.L6, R14.L8: all parts.
- R14.L9 (ii) and (iii); R14.L10 (iii) and (iv).
