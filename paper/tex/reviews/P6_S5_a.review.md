# Referee report: P6_S5_a (units P6.S5.R03 to P6.S5.R07)

File refereed: `paper/tex/sections/P6_S5_a.tex` (writer's draft, 398 lines) with `P6_S5_a.evidence.md`.
Build of the draft (harness, name P6_S5_a_ref): OK, 24 pages, 0 undefined control sequences, 63 undefined references (other sections), 34 overfull boxes (Lean lines).

## STATEMENT AUDIT

| id | first Lean root | verdict | what differed |
|---|---|---|---|
| res:P6.S5.R03.L1 | `GlobalTheory.T.integral_split_finite_place_fubini` | DEVIATION (minor) | Lean: any hermitian space `A : HSp D`; text: the group of a stage (special case). Otherwise exact (Haar measures, open J with mu(J)=1, measurable right-stable E, zeta integrable and 1 on J, transformation law for g in E with g_v=1, conclusion). |
| res:P6.S5.R03.L2 | `GlobalTheory.T.thetaChainStage_finiteLevel_eq_product_localLevels` | EXACT | Text (i) says "open subgroups", Lean only "measurable"; openness is proved in the Lean proof (`hAopen`, `hIopen`) and in the text. (ii)-(v) exact (`gAt (.inl v) g` = e_v(g_v)). |
| res:P6.S5.R03.L3 | `GlobalTheory.T.twistedChain_coefficient_supported_principal_level` | EXACT | |
| res:P6.S5.R03.L4 | `GlobalTheory.T.exists_charts_at_twist_places_chain` (+ 4 roots) | DEVIATION (minor) | (c),(d): Lean quantifies over all k < m, text only k = h (level of the stage); idele written x (fixed letter); fifth root `linearModel_splitPlace_twist_schwartzBruhat` listed but its content stated nowhere. |
| res:P6.S5.R03.L5 | `GlobalTheory.T.unramifiedDoublingIntegral_twisted_place_eigenvector` | DEVIATION (minor) | Lean hypothesis `Published.UnramifiedDoublingGL` (A.5.8) not stated. All local definitions (`IsGen`, `IsTOp`, `IsReps`, `genVal`, `IsCoType`, `IsHgt`, `om`, `ip`, `datum`, `InSupp`, `lFactor`, `invNormFactor`) unfolded and match. |
| res:P6.S5.R03.L6 | `GlobalTheory.T.flatIntegrand_localFactor_splits_twistPlace` | DEVIATION (minor) | Lean hypotheses A.5.8 and A.6.3 (`CuspRapidDecay`) not stated. `flatInt` = `IP.integrand` with conj F_i, `sZero` = t/2: matches Xi_z. |
| res:P6.S5.R03.L7 | `GlobalTheory.ChainTw.LevInt` (theorem `chainLevelIntegralRealZeta_of_twisted_transform_laws`) | EXACT | Lean assumes `LevelLawQ` (both halves); text assumes only the K_s half, which is all `levInt` uses (`.1`). Pointwise form is stronger and proved. |
| res:P6.S5.R03 | `GlobalTheory.T.chainTwistPlacesIntegralPeel_of_doubling` | DEVIATION (minor) | (i) = `QPeel` exact. (ii) = `LevInt`: the quantifiers over covolume-one pairs and majorants are missing in (ii) (they were introduced only inside (i)). |
| res:P6.S5.R04.L1 | `GlobalTheory.ChainTw.invFam_bounded` | EXACT | Text adds B(w-bar)=B(w)^{-1}, the intermediate `hB'` of the Lean proof. |
| res:P6.S5.R04.L2 | `GlobalTheory.T.chain_each_step_splitPlace_without_excludedParams` (`ChainNS`) | EXACT | `NSAt` unfolded: e in {t-1,1-t,t+1,-(t+1)}. |
| res:P6.S5.R04.L3 | `GlobalTheory.ChainTw.Check.const_eq` | EXACT | |
| res:P6.S5.R04 | `GlobalTheory.T.twistedThetaChain_step_adjoint_scalar` | DEVIATION (minor) | (ii) = `StepLam` exact up to: the value `LSD` at (1+t)/2 is printed as L^S without saying it converges (it does, by P6.S3.R03a(ii)); (i) = `StepExactNS`: split-place hypothesis given only as "as in L2 for B" (ambiguous: L2 is about chainPar). `IsHval c S0 k` = "Hecke value at level j=k+1": consistent. |
| res:P6.S5.R05 | `GlobalTheory.T.realDatumNormShrink_of_scalarHypotheses` | DEVIATION (major) | Items (i)-(iv) match `RChain`,`RangeX`,`NormX`,`RMeas`,`RVol`,`RNrm`,`RUnif`,`RowPar`,`IPDict` (unfolded). But the hypothesis bundle (G) = `Given R F` and the realisation datum `RealDat` are not defined anywhere in the paper (pointer to P14.S2.R31 is a later existence theorem, not a definition); (iii) needs, besides the node gap, `RealZetaQ` (needs A.6.2) and `Restore`; (iv) needs A.6.3 (`rows_of_part_have_part_params_first_chain_member` has `CuspRapidDecay`). |
| res:P6.S5.R06 | `GlobalTheory.T.thetaChainStep_positive_scalar_standingHypotheses` | DEVIATION (major, inherited) | `Scalars`,`ScalarsWith`,`StepScalar`,`TopScalar`,`IsUp`,`IsUpTop`,`reached`,`IsLValue`,`IsMultIP` unfolded: text exact (inner-product conventions checked: Mathlib <x,y> = (y,x)). Undefined objects: realisation datum, (G), row part, eigensystem, Satake parameter of an eigensystem; "c_K = T" printed (Lean notation). |
| res:P6.S5.R07.L1 | `GlobalTheory.ChainScalar.inner_adjoint` | EXACT (modulo (G)) | Lean hypotheses `IsModels`, `chain_Th` (parts of (G)) and `SchurAll` (from A.6.3) — A.6.3 not stated. |
| res:P6.S5.R07 | `GlobalTheory.T.thetaLift_adjoint_scalarFormula_injective` | DEVIATION (major, inherited) | `BForm`,`UpInj`,`IsSF`,`IsLval`,`Good`,`FixAll`,`EEc` unfolded: exact. Same undefined objects as R05/R06. |

## Per unit

### P6.S5.R03 (with L1-L7): verdict major
- Evidence: L1 `FubiniPlace.integral_split_place` (read in full, lines 25-166): text follows it (modular character on J, skew product, swap, Fubini). L2 `LevLoc.levLoc` (read in full). L3 `TwSuppLev.supp_at_principal` (read): by contradiction; Step 3 is `coef_zero_of_heis_relations` (48 lines, read). L5 `local_zeta_twisted`; facts (b) `twistedPlace_doubleCoset_volume_and_disjoint`, (c) `weilRep_chainStep_matrixCoefficient_twisted` (value C_0 = volAdd(nu,r) N^{-r(N+t)}), `support_parahoricBiTransforming_doubleCosets`, (e) `unramified_doubling_sum_GL_convergent_L_value`: statements read, the computation of zeta_0 and of the integral redone and correct. L6 (`OnePlace.local_factor`, `hgt_split`): checked, co-type computation correct. L7 (`levInt`, read): correct. Proposition (`Peel.qPeel_holds`): induction correct.
- Findings and fixes:
  1. (major) L4: the whole lemma is a ledger entry, but (c) and (d) are reconstructible: (c) is immediate from the definition of a lift (trivial on 1+varpi O, non-trivial on units since xi_P != 1) and from (C3),(C6) of P6.S3.R01; (d) follows from the closed form chi_{T,h+1}(y)^{-1} qPar_h = disjoint union of seg(P,(mu_i mu_{h+1}^{-1})(y),t) (same induction as (eq:P6S3:closed)) and a two-line computation of the L-factors. Fix: prove (c), (d); keep (a), (b), (e) in the ledger.
  2. (minor) L3 Step 3 ledger unjustified: the vanishing is a four-line computation from the Heisenberg equivariance of a Weil datum (P6.S3.R01 (8)) and the translation law of the pairing of theta functions over X. Fix: write it.
  3. (minor) L5 fact (a): psi_alpha is described as a bi-K-invariant zonal spherical function; in Lean (`biInvariant_eigenfunction_eq_mul_zonalSpherical`) it is a Borel-spherical function (`IsBorelSph`), the zonal spherical function being omega_alpha = int_K psi_alpha(k y) dk. The citation (Macdonald) is not an Appendix A entry. Fix: correct the description, mark the citation for the editors (Appendix A entry needed) and list the Lean entry point.
  4. (minor) L5, L6 omit the Lean hypotheses A.5.8 (L5, L6) and A.6.3 (L6). Fix: add "Assume ...".
  5. (minor) L1 special case (stage) of a general statement. Fix: state for any hermitian space V.
  6. (minor) R03 (ii) lacks the covolume-one pair and the majorant. Fix: add.
  7. (minor) L4 Lean line lists `linearModel_splitPlace_twist_schwartzBruhat` without stating it. Fix: record it in the ledger as the input of (e).
  8. (minor) "Lean lemmas" in the running text of the proofs of L3, L4 (C.1 (9), W7). Fix: rephrase; Lean names to a Lean line after the ledger remark.

### P6.S5.R04 (with L1-L3): verdict major
- Evidence: `stepLam_of_ns`, `ExactNS.stepExactNS`, `HeckeFormNS` (read), `invFam_bounded` (read), `ChainNS` (read), `Check.const_eq` (read; computation redone, correct).
- Findings and fixes:
  1. (major) The proof of (ii) cites "P6.S3.R03a(iv) (restoring the Euler factors at the twist places)": P6.S3.R03a has only items (i)-(iii); the restoration statement (Lean `ChainTw.Restore`, proved unconditionally by `GlobalTheory.T.chainTwistEulerFactorsRestore_proof` = `restore_holds`, dom 24) is in no unit of the blueprint and nowhere in the paper. It is also used in R05 (iii) and R06. Fix: add a lemma res:P6.S5.R04.L0 (Restoration of the twist places) with a proof from P6.S3.R03a(i), (C3),(C5)-(C7) and the definition of d^S; report the missing unit/dependency to the editors.
  2. (minor) Wrong item: "P6.S3.R03a(i), applied to B and level j-1" is item (ii) of P6.S3.R03a. Fix.
  3. (minor) (i): spell out the split-place hypothesis; (ii): state that L^S((1+t)/2, B (x) mu_j^{-1}) converges and is non-zero.
  4. (minor) L1 proof: "(second Lean lemma)" in running text. Fix: refer to the ledger.
  5. (minor) The descent of the conjugation symmetry in L1 (ledger) is reconstructible from the closed form of chainPar (multiset cancellation), modulo the behaviour of the fixed uniformisers at conjugate primes; left in the ledger with this remark.

### P6.S5.R05: verdict major
- Evidence: the nine definitions of `StepExactNS.lean` unfolded; `rNrm_of_given`, `RModel.*`, `ChainTwNorm.normX`, `RealMeasOne.one_real_measure`, `VolScale.rVol_of_given`, `UnifFree.*`, `IPDictPf.*` per the writer; I read `rowPar_of_chain` (lines 103-219) and `realZetaTw` (lines 34-151), which the writer had not.
- Findings and fixes:
  1. (major) Statement: the realisation datum and (G) are not defined in the paper (readiness C unit; P14.S2.R31 is "Existence of realisations", a later theorem, P6.S6.R43a a later definition of unitary group data, neither defines them). Not repairable inside this chunk: a defining unit for `Formalism.IndefR.Links.RealDat` and `GlobalTheory.LiftRows.Given` / `GlobalTheory.Hk3.Core` is needed. Fix in text: correct the pointers and say plainly that no defining unit exists.
  2. (major) (iii) and R06 use "the non-vanishing of the archimedean zeta integral (P6.S3.R03)": P6.S3.R03 contains only the local zeta law at one place; the global statement (Lean `ChainTw.RealZetaQ`, theorem `GlobalTheory.T.twistedChain_realZeta_nonvanishing`, proof `RealZetaTw.realZetaTw`, hypotheses A.6.2 and the archimedean record of P6.S3.R03) is in no unit. Fix: add lemma res:P6.S5.R05.L1 with the proof of `realZetaTw` (factorisation over the real places, product Haar measure, zeta law, coefficient bound; the three analytic inputs in the ledger); add A.6.2 to (iii).
  3. (major) (iv) "row parameters": proof inferred from lemma names (writer did not read `rowPar_of_chain`) and printed as a sketch (W3, W5). Fix: proof rewritten after reading `rowPar_of_chain`, with its two inputs (`heckeOperator_inverseCoset_conj_eigenvalue`, `isParamFunV_iff_isSysParamD_of_level`, plus `exists_param_bounded`) in the ledger; A.6.3 added to (iv).
  4. (minor) (ii) mechanism (normalisation by the level, index, norm of the twisted vector) inferred from statements but printed as proof; disclosed only in the remark (W5). Fix: say in the proof that these are the ledgered inputs.

### P6.S5.R06: verdict major (inherited) / proof correct
- Evidence: `scalars_of_heckeFormNS`, `scalars_of_given_all`, `scalars_of_realisation` (writer read the file); I checked the definitions and the logic of Steps 1-3 (uniqueness of the adjoint vector, positivity of kappa_j, the delta-normalisation of the top step): correct.
- Findings and fixes:
  1. (major, same as R05.1) undefined objects in the statement.
  2. (minor) "c_K = T" printed (Lean notation, undefined). Fix: "a condition on the host field".
  3. (minor) Step 1 does not say that the existence of B is R05 (iv); q_j uses the fixed letter q (C.1). Fix: cite; rename to kappa'_j.
  4. (minor) Inputs RealZetaQ and Restore cited to the wrong results (see R04.1, R05.2). Fix: cite the new lemmas.

### P6.S5.R07 (with L1): verdict major (inherited) / proof correct
- Evidence: `UpInjRow.upInj`, `ChainScalar.bForm`, `inner_adjoint`, `upInj_of_bForm` read; the argument (u' = Theta Theta* u - Lambda u, surjectivity on parts) checked.
- Findings and fixes:
  1. (major, same as R05.1) undefined objects.
  2. (minor) L1 uses the Schur relations (A.6.3, `schurAll_of_cuspRapidDecay`) without stating the hypothesis; finite-dimensionality of H_E, H_{X'} asserted without source. Fix: add A.6.3; attribute finite-dimensionality to (G).

### Whole file
- (minor) C.1 fixed letters reused: x (idele, vector in L5, lifts), a (Petersson ratios, a_s), d (determinants), q (q_j), b, f, n, u, k (k_P). Fix: idele x -> y_varpi (as in P6.S3), vector x of L5 -> Psi, q_j -> kappa'_j, d -> explicit determinants; the remaining letters (a, x, u in R05-R07, k_P, f_i, n in L3) proposed to the editors (W6).
- (minor) The notation block re-defines objects of P6.S3.R01 under other names (io/dn, Phi_phi/pt(p), M^infty/Sm(M), K_s/Lev(s), vartheta/Theta_omega, "bounded with rank and exponent kappa"/(r,kappa)-bounded); kappa has four meanings. Fix: add a dictionary to P6.S3.R01 and rename the exponent.
- (minor) Lean names inside the ledger remarks (C.1 (9)). Fix: move them to a Lean line after each remark.
- (minor) deps to add: A.5.8, A.6.3 (R03); P4.S4.R00b, A.5.8, A.6.3 (R04); A.6.2, A.6.3, P6.S3.R02 (R05); A.6.1, A.6.2, A.6.3, A.5.8, A.5.9, P4.S5.R01 (R06); A.6.3, P4.S5.R01 (R07). Missing blueprint units: `chainTwistEulerFactorsRestore_proof`, `twistedChain_realZeta_nonvanishing`.
- Density: appropriate; no textbook re-derivation to cut (the Fubini lemma L1 is short and specific). Proofs too thin: L4 (now partly proved), L3 Step 3 (now written).

## Repair status (referee's own repair, see REVIEW RESPONSES in the evidence file)
All findings fixed in place except: (1) the undefined realisation datum, (G), row part and eigensystems in R05-R07 (needs a defining unit outside this chunk; pointers corrected, ledger states the gap); (2) the reuse of the fixed letters a, x, u, b, f, n, k in R05-R07 and in some proofs (proposed to the editors, W6). New lemmas res:P6.S5.R04.L0 (Restore) and res:P6.S5.R05.L1 (RealZetaQ) must be registered by the editors (missing blueprint units). Rebuilt as P6_S5_a: OK, 29 pages, 0 undefined control sequences.
