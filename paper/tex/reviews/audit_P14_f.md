# Statement audit, batch P14_f

Files audited: `E:/Riemann Hypothesis/paper/tex/sections/P14_S2_d.tex` (19 results: units P14.S2.R06 and P14.S2.R11 with their definitions and lemmas) and `E:/Riemann Hypothesis/paper/tex/sections/P14_S2_f.tex` (14 results: units P14.S2.R19 and P14.S2.R09 with their lemmas). Total 33 numbered results (`\label{res:...}` on a definition, lemma or theorem; the four Ledger remarks that carry a `res:` label were read, not audited as statements).

Source of truth: `E:/Riemann Hypothesis/lean-archive/lean/src` (read-only), through `rhq.py sig/src/file/sql` and `rhx.py show/find`.

Totals: EXACT 26 (4 of them printed in a stronger form that the printed proof covers; 2 with a notational clarification of the printed text; 2 theorems whose text is exact but whose meaning was wrong before the correction of their definition, see below), DEVIATION 3, WRONG 4. Statements whose printed text was changed: 9 (the 7 corrections of DEVIATION/WRONG and 2 clarifications). No result needs proof repair: every printed proof still covers its corrected statement (four proof sentences in `P14_S2_d.tex` were reworded to follow the corrected wording; no argument changed).

Both files were edited and recompile: `P14_S2_d_audit` 22 pages, `P14_S2_f_audit` 25 pages, each with 0 undefined control sequences and 0 multiply defined labels (undefined references to other files only). Backups of the two files as found: `E:/Riemann Hypothesis/paper/tex/build/scratch_audit_P14_f/P14_S2_d.orig.tex`, `P14_S2_f.orig.tex`.

Kinds of fault found: (1) a definition naming more components than the Lean structure it renders (the "Galois frame": all local Galois data instead of the local records only), which made a theorem and a lemma assert an equality that Lean does not prove; (2) identities printed without the range in which Lean states them (Hecke eigenvalue identity for all `(k,P)` instead of `1 <= k <= r`, `P` split, `P` outside `S_0`), false as printed at `k = 0`; (3) a hypothesis imported by "as in the previous lemma" that the Lean statement does not have; (4) a conditional of Lean printed as a definite description; (5) an "eventual" hypothesis printed pointwise, and a class of the automorphic record printed as an automorphic representation. No silent totality convention (division by zero, junk value, truncated subtraction) was found in these two files: the only division by a possibly zero number (`(alpha'-1)/(Q_S q d)` in P14.S2.R06.L1) is justified in the printed proof.

## 1. Table

### P14_S2_d (Stage A, Stage B0)

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P14.S2.R06.D1 | `GlobalTheory.Mem.Top.Bl.Start` | WRONG | (a) = `Start = Pinned ∧ Supp ∧ Coh` exactly. (c) = `SameGaloisLevel` / `HeightCountingBaseData` / `CharFrameHostEmbedding` field by field ((G1)..(G14), (A1)..(A12)). (b): the "Galois frame" listed "the local Galois data at all primes", i.e. all three records of (X5) (`loc`, `locA`, `locT`); `TwistChoice.SameGalois` compares `D.loc` only (the local records (X5)(a)). The printed notion "same Galois frame" was therefore stronger than `SameGalois` | (b): "the local records at all primes (the records (a) of (X5); the A_inf-records (b) and the tie records (c) are not part of the frame)" |
| P14.S2.R06.L1 | `GlobalTheory.T.isRayPrime_g_and_integral_range` | EXACT | `AllSt (Elem ∧ ValLL0 ∧ omax ∧ ∃ h jE, (jE = h.fr.j) ∧ ∀ k, IsRayPrime (KQbar D jE) (QS*q*d) (g k))`; `IsRayPrime` read: `σ : Qb →ₐ[ℚ] Qb` = an automorphism of the algebraic closure; the Lean quotient `(π-1)/m` is a field quotient, and `Q_S q d ≠ 0` is shown in the printed proof | none |
| P14.S2.R06.L2 | `GlobalTheory.T.depth_of_repOf_of_inputs` | EXACT (stronger) | Lean assumes the whole third layer; printed: only Harish-Chandra finiteness and rapid decay, the two fields the Lean proof uses (`hPr.hc`, `hPr.decay`) | none |
| P14.S2.R06.L3 | `GlobalTheory.T.types_true_of_ray_class_alt` | WRONG | conclusion printed "the same local Galois data"; Lean: `L.loc = D.loc` only (no statement on `locA`, `locT`). Everything else (six classical hypotheses, `TypesTrue`, `RowDepth`, ray primes, `Lay0` with `ZOk`, `EtaOk`, the equalities of `PlG`, `plGw`, `cenAmb`, `cenMt`, `Om`, `instOm`, `algOm`, `plOm`, `zeta`, `LabConj`) agrees | conclusion: "the same local records at all primes (the records (a) of (X5), as in the Galois frame)"; proof Step 1 reworded accordingly |
| P14.S2.R06.L4 | `GlobalTheory.T.heckeGaloisStage_fits_of_same_centre_actions` | EXACT | hypotheses `GrpTrue N f`, equalities of `PlG`, `plGw`, `cenAmb`, `cenMt`; conclusion `GrpAt ∧ ∀ eR, StdIso → CenIs` | none |
| P14.S2.R06.L5 | `GlobalTheory.T.exists_transported_state_heckeGaloisStage` | DEVIATION | "Let x, N be as in L4" imports the equalities of `Pl_e`, `aut_e`, centre actions; the Lean statement has only `GrpTrue N f`, `GrpAt`, `∀ eR, StdIso → CenIs` (true special case) | hypotheses restated in full; the three equalities explicitly not assumed |
| P14.S2.R06.L6 | `GlobalTheory.HeightCounting.Up.exists_pq_sel` | EXACT (stronger) | Lean: `∃ Pq`; printed: `Pq = sel` (the Lean witness, by `I.Ok.sel_ok`) | none |
| P14.S2.R06.L7 | `GlobalTheory.HeightCounting.omFrame_exists_with_jE` | EXACT | `∃ fr : OmFrame D, fr.jE = jE` | none |
| P14.S2.R06.L8 | `GlobalTheory.HeightCounting.PhtExt.exists_phtOn_all` | EXACT | `PhtCmp → ∀ D fr T, WDSide D T → ∃ Wd, PhtOn Wd fr (fun _ => True)` | none |
| P14.S2.R06 | `GlobalTheory.HeightCounting.Up.sa_of_prN_alt_alt` | EXACT (text); meaning corrected through D1 (b) | `PublishedInputsThirdLayerAlt → PhtCmp → ∀ hL, SameGaloisLevelExists hL`, `SameGaloisLevelExists = AllSt (IsEmpty x.o.N.nd.Loc → ∃ x', Nonempty (SameGaloisLevel hL x') ∧ SameGalois …)`. As printed before the correction of D1 (b), conclusion (ii) asserted equality of all local Galois data, which Lean does not prove | theorem text unchanged; proof Steps 2 and 5 reworded ("local records (X5)(a)") |
| P14.S2.R11.D1 | `GlobalTheory.HeightCounting.RatIn` | WRONG | (a) `RatDat`/`RatIn`, (b) `Big`, (c) `TwR`, (d) `RingSpec`, (e) `FmT`, `BsupT`, `BT`, `cHkT`, `hkT`, `hkB` agree. (f): twist forms were said to consist of "signature data" (which include the Fourier types `σ_s`); `TwF` has `Sig, jS, side, hEig` and no `rowS`. (g) (`SideB`): the identity `hE = c^k rd(eig)` was printed without its range (`rowS_eig`: `1 ≤ k ≤ r`, `P` split, `P ∉ S0`), and together with `hE(·,0,·) = 1` it is false in general at `k = 0`; `hkEq`, `hk_emb`, `cHk_del` were printed without ranges; the row specification (`RhoSpec`) omitted "φ standard on Z_ℓ" and its first clause (`isot ≠ ⊥ ∧ goodRow`); the clause `qs_pos` of `TwistFrameLowIndexCompatibility` was not named | (f) and (g) corrected (ranges, the two clauses of `RhoSpec`, `qs_pos` named, `σ_s` not part of `F`) |
| P14.S2.R11.L1 | `GlobalTheory.T.twisted_lattice_finitely_generated_spanning` | EXACT | `∀ i j b, (BsupT …).FG ∧ span = ⊤` (all `j`) | none |
| P14.S2.R11.L2 | `GlobalTheory.T.isCentralGroupAlgebraIdempotent_universal` | EXACT | `EIdem D` = `eL*eL = eL ∧ ∀ g, eL*g = g*eL`; second sentence = `eAlgT_idem`, `eAlgT_central` | none |
| P14.S2.R11.L3 | `GlobalTheory.T.heckeComparisonUnitAtFrobenius_eq_delta` | EXACT | `P ∉ T.S0 i → ∀ σ, IsFrob … σ → cHkT = δ(σ)^{±1}` | none |
| P14.S2.R11.L4 | `GlobalTheory.T.exists_galois_rep_family_bounded_alt` | EXACT | `GalEx`, `RowCusp`, `ChebSplit`, star-closed; `∃ c1, ∀ b0 b1 Sx T Sp, c1 ≤ b0 → ∃ rho, continuous ∧ …IsRepOf … (tw π etaTinv) ((1-nV)/2)`, with `φ` standard on `Z_ℓ` | none |
| P14.S2.R11.L5 | `GlobalTheory.T.exists_weight_data_integral_alt` | DEVIATION | Lean: `∀ t sh lam, infG etaT (embT D t) = {sh} → HWAtF … lam → infOf lam = paramV … sh`; printed "the value sh of the infinitesimal character of η at t", which presupposes that this multiset is a singleton | "every sh ∈ C such that the infinitesimal character of η at t is the one-element multiset {sh}" |
| P14.S2.R11.L6 | `GlobalTheory.T.hkStab_of_subset_of_star_closed` | WRONG | (a) = `HkStab`, (c) = `lattice_basis_free_module_place_alt`: agree. (b) (`exists_signature_data_span_alt`): the identity `hE(i,s,k,P) = c^k rd(eig)` was printed for all `(k,P)`; Lean: for `1 ≤ k ≤ r`, `P` split, `P ∉ S0`; with `hE(i,s,0,P) = 1` the unrestricted identity would force `eig(j_s,σ_s,0,P) = 1`, which is not available (the numbers `eig` are data of the rational input). Injectivity was printed with "the same eigenvalues" (all of them: weaker than Lean, which needs equality in the range only) | ranges added to both clauses of (b) |
| P14.S2.R11.L7 | `GlobalTheory.T.places_over_real_subfield_split_alt` | EXACT | the six conditions of `NX.AdmTw` (`TWSet`, avoidance of `pD` and of the places above `g_k`, open kernel, `AntiHom`, ℓ-power order, unramified outside `Q`); conclusion `∃ L : LevT, LevLawsT … ∧ FiniteDimensional (TypeSpF …)`; `LevLawsT` read clause by clause ("the remaining admissibility conditions" of the printed text is empty: there are no further ones) | none |
| P14.S2.R11 | `GlobalTheory.HeightCounting.FormsStep.second_step_alt` | EXACT (text); meaning corrected through D1 (g) | hypotheses (`MtInput`, `Pq` over, `GalEx`, `RowCusp D A.row`, `ChebSplit`, star-closed, `eExp` integral, splitting above `pde`, `pde'`), quantifier order (`∃ c0, ∀ b0 b1 Sx T Sp, c0 ≤ b0 → Sb ⊆ Sx → Sx conjugation-closed → places above low in Sx → ∃ F ex h0, (∀ i j b, FG ∧ span) ∧ ∀ th, Nonempty (SideB …)`) agree. Conclusion (ii) refers to D1 (g) and inherited its faults | theorem text unchanged |

### P14_S2_f (Stage C and level 3; all stages)

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P14.S2.R19.L1 | `GlobalTheory.HeightCounting.Fin3.builtEx_of_published_inputs'` | EXACT (clarified) | (b) = `AutomorphicSideExists l.a.A l.mt.M l.c.ch l.c.tp.tup` under the third layer. Terminology (T1)..(T7) compared one level deep with `TwDat`, `Coh`, `IsDelta`, `Pre2`, `St`, `RowPk.Over`, `MuW`, `SameGaloisLevel` .. `StrictHenselianAcyclicLevel`, `HeightCountingCharacterData`, `BuiltAlt`, `AutomorphicSideExists`, `ForcedByAutomorphicSemisimpleData`, `RowsT`, `NchT`, `NormChoiceCore`, `Lv2`, `Lv3`, `Kept`, `ListPin`, `ThData`, `XdAll`: agree. Two defects of wording: in (T6) the norm choice of the level-three datum was written `c(v)` with the letter of the places; in (T7) "the same Galois data" was not defined | (T6): `c(v)` → `c(𝗏)`; (T7): "the same Galois data" defined as the same Galois frame of P14.S2.R06.D1 (b) (= `SameGalois`) |
| P14.S2.R19.L2 | `GlobalTheory.HeightCounting.Fin3.nonempty_allL_of_archCmp` | EXACT | `Nonempty (AllLevelsData l L)`; (a)..(f) = fields `chr`, `jE`, `mt`, `exp : ExpRel` (three clauses read), `chrN`, `chrGal`, `loc` | none |
| P14.S2.R19.L3 | `GlobalTheory.HeightCounting.Fin3.exists_base_level_rXs_and_yRel` | EXACT | (R) = `RowsAt P` (five conjuncts read); `he`; conclusion `∃ p t, Nonempty (RXs t) ∧ ∃ Y₁, YRel L Y₁ ∧ t.r.z = datL ∧ t.r.Y = Y₁`; `YRel` = `rep`, `eW`, `jMt` | none |
| P14.S2.R19.L4 | `GlobalTheory.HeightCounting.Fin3.exists_core_and_listPin` | EXACT | (a) = the definition `localCharacterChoiceTwist`, (b), (c) = the two conjuncts; `Large = hypO ∧ OSplit ∧ TakenAll` | none |
| P14.S2.R19 | `GlobalTheory.HeightCounting.Fin3.lv3_of_third_alt_alt` | EXACT | hypotheses `hW hD hP hA hR hE hX`, `S Γ N`, `hN`; conclusion `∃ Z v, v.Wt = P.Wt ∧ Kept l.c.ch v.nch`; no eventual quantifier (pointwise at `K B f T w P x l`), as printed | none |
| P14.S2.R09.L1 | `GlobalTheory.Mem.Top.Bl.StepW` | EXACT (stronger) | definitions = `StepW`, `AllSt` (`EvG`, `large₂`, `Forced`, `KPx` opened); (ii), (iii) = `StepW.trans`, `StepW.and`; (i) is printed with the base property among the hypotheses on the step (= `Step.of_all`), `StepW.of_all` assumes the implication at all steps over the pre-base with forced twist datum: the printed form is the stronger one and is what the printed proof shows | none |
| P14.S2.R09.L2 | `GlobalTheory.HeightCounting.Up.IsotAtStates.isotInternal_at_states` | EXACT | (a) `AllSt (Rows.IsotInternal …)` with `1 ≤ j ≤ m`; (b) `RationalityStatementThirdPlaceSeries hL` (`SameGaloisLevel hL x → Nonempty (InRat …)`) | none |
| P14.S2.R09.L3 | `GlobalTheory.SCuspRows.sCusp_of_parSt_alt_alt` | DEVIATION | (Par) was printed "for every Stage A datum at a start state" (pointwise); Lean: `ParameterStatement hL`, an `AllSt` (eventual) statement, so the printed hypothesis was stronger than the Lean one. `RowCusp` provides `π : D.naut.CG D.R.r`, a class of the automorphic record; printed "a cuspidal automorphic representation of GL_r(A_E)" | (Par) and (Rat) stated in their eventual forms with references; "a class π of rank r of the automorphic record (through (G3) it corresponds to a class of unitary cuspidal automorphic representations)" |
| P14.S2.R09.L4 | `GlobalTheory.CoefDuty.LargeRing.evO_laws_alt` | EXACT | four conjuncts = (i)..(iv) | none |
| P14.S2.R09.L5 | `GlobalTheory.StEta.sEta_alt_alt_alt` | EXACT | third layer → `∀ hL, PointStatement hL → EtaStatement' hL`; `EtaStatement'` = hypothesis (II) of P14.S2.R19 at all start states | none |
| P14.S2.R09.L6 | `GlobalTheory.HeightCounting.Up.sXd_all_alt` | EXACT | (a) `∀ hL, ThetaDataExists hL` (no hypothesis); (b) `sFin_and_sFinl_of_archCmp_sEta_thetaData`: `FinitenessStatement hL ∧ ∀ cDep, FinitenessListStatement hL cDep` | none |
| P14.S2.R09.L7 | `GlobalTheory.HeightCounting.Up.ChoiceEx.exists_settings_conj` | EXACT | (a) `SidePl`, `ReadsAt` read; (b) `stage_c_nonempty_of_prints_third_layer : DiscreteSeriesCover → CasselmanWallach → HarishChandraModules → third layer → SerN → ∀ hL, StrictHenselianAcyclicLevelNonempty hL` | none |
| P14.S2.R09.L8 | `GlobalTheory.T.settingsFormsExistList_of_inputs_serN` | EXACT | `SettingsFormsExistList'`, `SeriesExistList'`, `ModuliPointsExistList'` (the first with `ListSt cDep x'`, the other two with `ListSt cDep x → ListSt cDep x'`) | none |
| P14.S2.R09 | `GlobalTheory.HeightCounting.Up.all_stages_of_specializations_alt` | EXACT (clarified) | eight hypotheses, `∀ hL, ArchimedeanComparison' hL → PointStatement hL →` nine conjuncts `∧ ∀ cDep,` four conjuncts: (1)..(9), (B0_c), (B1_c), (B2_c), (Fin_c) agree. In (1) "the same Galois data" was not defined | (1): reference to the Galois frame of P14.S2.R06.D1 (b) added |

## 2. Details for every DEVIATION and WRONG

### P14.S2.R06.D1 (WRONG, part (b))

Lean:

```
structure SameGalois {D D' : D7} (N : NData D.R D.host D.what₂) (N' : NData D'.R D'.host D'.what₂) : Prop where
  R : D.R = D'.R
  host : HEq D.host D'.host
  loc : D.loc = D'.loc
  Om / instOm / algOm / plOm / PlG : HEq …
```

and in `Formalism.BasicNotions.D7`: `loc : LocTheory` (`LocTheory := ∀ l [Fact l.Prime], LocPrime l`), `locA : ∀ l, LocAinf l (loc l)`, `locT : ∀ l, LocTied l (loc l) (locA l)`. The paper's (X5) of P3.S4.R01e ("local Galois data") consists of the three records (a) local record, (b) A_inf-record, (c) tie record, i.e. `loc`, `locA`, `locT`. The printed Galois frame contained "the local Galois data at all primes"; `SameGalois` contains `loc` only. With the printed definition, conclusion (ii) of P14.S2.R06 and the conclusion of P14.S2.R06.L3 asserted the equality of the A_inf-records and of the tie records of the new state with those of the old one, which no Lean statement gives (the new Galois side is a layer `L : Lay0 D` with its own `locA`, `locT`).

Correction: the frame now contains "the local records at all primes (the records (a) of (X5) in P3.S4.R01e; the A_inf-records (b) and the tie records (c) of (X5) are not part of the frame)". Parts (a) and (c) of the definition were compared with `Start`, `Pinned`, `Supp`, `DatGood`, `Coh`, `SameGaloisLevel`, `HeightCountingBaseData`, `CharFrameHostEmbedding`, `HostTied`, `Frame`, `OmFrame`, `WDTie`, `LabTrue`, `CharSide`, `RowSide`, `PlSide`, `IotaOk`, `WDSide`, `GrpSide`, `ParSide`, `AUSideAlt`, `ChiTOk`, `CGTrueT`, `AutomorphicSideRealised`, `RepresentationParametersHold`, `PhtOn`, `RowDepth`, `Elem`, `ValLL0`, `LabConj`, `TypesTrue` and agree at the level at which they are printed.

### P14.S2.R06.L3 (WRONG)

Lean conclusion of `types_true_of_ray_class_alt`: `… ∧ L.loc = D.loc ∧ HEq (@NData.Om … L.nd) (@NData.Om … D.nd) ∧ HEq instOm ∧ HEq algOm ∧ HEq plOm ∧ LabConj _ A.wdT`. Printed: "the same local Galois data". Corrected to "the same local records at all primes (the records (a) of (X5), as in the Galois frame of P14.S2.R06.D1 (b))". The printed proof (Steps 1 to 4) cites the two Lean lemmas whose conclusions contain `L.loc = D.loc` (checked for `exists_tame_generators_green_cuspidal_labelling`), so it proves the corrected statement; its Step 1 and Steps 2 and 5 of the proof of P14.S2.R06 were reworded to "local records (X5)(a)".

### P14.S2.R06.L5 (DEVIATION)

Lean: `∀ (x : St P) (N : NStage B w.C (P.q.W x.o.η x.o.hη)), GrpTrue N f → GrpAt (…) w.I → (∀ eR, StdIso … eR → CenIs P.q.p N eR) → ∃ x' : St P, x'.o = ⟨x.o.η, x.o.hη, x.o.V, x.o.S, N, x.o.G⟩ ∧ HEq (repOf x'.r.Y) (repOf x.r.Y)`. Printed: "Let x, N be as in L4", and L4 assumes that `N` and `N_x` have the same `Pl_e`, `aut_e` and centre actions; these are not hypotheses of the Lean statement (nor used in the printed proof). Corrected: the objects are introduced in full and the three equalities are explicitly not assumed.

### P14.S2.R11.D1 (WRONG, parts (f) and (g))

`structure TwF (T : TwR LL0 N)` has fields `Sig, jS, jS_range, side, rhoS, rhoS_cont, B, Theta, ThetaPsi, ThetaPsi_one, hk, hk_zero, hEig`: no Fourier types. `SigData` has in addition `rowS`. The printed (f) made the signature data (with `σ_s`) part of the twist forms. Corrected: `F` contains the part `(Sig_i, s ↦ (j_s, ±_s), hE)`.

`structure SideB` (fields read: `twF, tw, cover, chiD, chi, eta_eq, …, deltaRead, exp, pq, psiU, rho, chiL, hs, eF, bsup, act, cHk, hkEq, cHk_del, hk_emb, sigSpan, rowS, rowS_eig, hEig_zero, rhoS`):

```
hkEq : … P ∉ D.ntw.S0 i → IsSplitPl D.host P → k ≤ D.R.r → eF … (D.nexp.hkF i j b k P x) = (cHk i b P)^k • hkF D S i j b (hL j) … k P (eF … x)
cHk_del : ∀ i b P, P ∉ D.ntw.S0 i → ∀ σ, IsFrob … σ → cHk i b P = … (if b then δ i σ else (δ i σ)⁻¹)
hk_emb : … 1 ≤ j → j ≤ D.R.m → P ∉ D.ntw.S0 i → IsSplitPl D.host P → k ≤ D.R.r → …
rowS_eig : ∀ i s k P, 1 ≤ k → k ≤ D.R.r → IsSplitPl D.host P → P ∉ D.ntw.S0 i → hEig i s k P = (cHk i (side i s) P)^k * readLL0 … (eig (jS i s) (rowS i s) k P)
hEig_zero : ∀ i s P, D.ntw.hEig i s 0 P = 1
```

and `RhoSpec D Rw rowS := ∀ i s, isot (jS i s) (rowS i s) ≠ ⊥ ∧ goodRow (rowS i s) ∧ ∀ π, csd π → ralg π → (∀ w split, locG π w = Rw.locR (rowS i s) w) → ∀ φ ι, (φ standard on ℤ_ℓ) → (ι φ (side embedding) = embLL0) → IsRepOf …`. The printed (g) gave the identity `hE = c^k rd(eig)` and the three Hecke compatibilities without ranges, and the row specification without the condition on `φ` (not automatic: a field embedding of `Q_ℓ` into its algebraic closure need not be the standard one) and without its first clause. Without the range, the identity at `k = 0` reads `hE(i,s,0,P) = rd(eig(j_s,σ_s,0,P))`, which contradicts `hE(i,s,0,P) = 1` unless `eig(·,·,0,·) = 1`; the numbers `eig` are arbitrary data of the rational input (`RatIn.eig : ℕ → FT → ℕ → PlE → LL0`). So conclusion (ii) of P14.S2.R11 was, as printed, not what Lean proves. Also `TwistFrameLowIndexCompatibility.qs_pos` was not named in the list of clauses of the concrete twist frame.

Correction: ranges added to the three Hecke compatibilities, to `c = δ(Fr_P)^{±1}` ("for P ∉ S_0(i) and every Frobenius element at V_P") and to the eigenvalue identity; "hE(i,s,0,P) = 1 for all P"; the two missing clauses of the row specification; `qs_pos` named. The proof of P14.S2.R11 (Step 4) already establishes exactly these clauses (it cites P14.S2.R11.L3 for `P ∉ S_0`, L6 (b) for the eigenvalue identities and for "σ_s has non-zero isotypic part and is a good row", L4 for the attachment with `φ` standard on `Z_ℓ`), so no proof repair is needed.

Remark (no change): `RingSpec.del_fix : T.pD s = T.pD s' → delH s = delH s'` is not printed in (d); it follows from the printed clauses (`del_eq`, extensionality of `HC`, `pde ≠ pde'` in the host), so the printed notion is not weaker.

### P14.S2.R11.L5 (DEVIATION)

Lean: `∀ (t : D.what₂.Tau) (sh : ℂ) (lam : Fin D.R.nV → ℤ), D.naut.infG D.naut.etaT (embT D t) = {sh} → NX.HWAtF … lam → NG.infOf lam = NG.paramV D.R (D.hc t) ⟨j - 1, _⟩ sh`. Printed: "the value sh ∈ C of the infinitesimal character of η at t", a definite description of something that the statement does not show to exist (`infG` is a multiset). Corrected to the conditional form.

### P14.S2.R11.L6 (WRONG, part (b))

Lean (`exists_signature_data_span_alt`):

```
(∀ i (s s' : sd.Sig i), sd.jS i s = sd.jS i s' → sd.side i s = sd.side i s' →
   (∀ k P, 1 ≤ k → k ≤ D.R.r → IsSplitPl D.host P → P ∉ T.S0 i → sd.hEig i s k P = sd.hEig i s' k P) → s = s') ∧
(∀ i s, isot (sd.jS i s) (sd.rowS i s) ≠ ⊥ ∧ goodRow (sd.rowS i s)) ∧
(∀ i s k P, 1 ≤ k → k ≤ D.R.r → IsSplitPl D.host P → P ∉ T.S0 i → hEig i s k P = (cHkT … P)^k * readT … (In.eig (sd.jS i s) (sd.rowS i s) k P)) ∧
∀ i s P, sd.hEig i s 0 P = 1
```

Printed: "hE(i,s,k,P) = c^k rd(eig(j_s,σ_s,k,P)) and hE(i,s,0,P) = 1" with no range on the first identity (false in general at `k = 0`, as above), and "two signatures with the same lift, side and eigenvalues coincide" (all eigenvalues: a weaker injectivity than Lean's). Both clauses now carry the range `1 ≤ k ≤ r`, `P` split, `P ∉ S_0(i)`. The proof of (b) is a Ledger reference (not reconstructed in the paper before or after); no new proof obligation arises from the correction.

### P14.S2.R09.L3 (DEVIATION)

Lean: `sCusp_of_parSt_alt_alt : PublishedInputsThirdLayerAlt → ∀ hL, ParameterStatement hL → RationalityStatementThirdPlaceSeries hL → CuspStatement' hL`, with `ParameterStatement hL := AllSt fun … x => ∀ l : SameGaloisLevel hL x, GoodRowCuspParam (Dof x) l.a.A.row` and `RowCusp D Rw := ∀ j, 1 ≤ j → j ≤ m → ∀ σ, isot j σ ≠ ⊥ → goodRow σ → ∃ π : D.naut.CG D.R.r, csd π ∧ ralg π ∧ (∀ w split, locG π w = Rw.locR σ w) ∧ ∀ᶠ w in cofinite, ∃ p : LL0[X], p.map emb = galPol (lpTw (locG (tw π etaTinv) w) ((1 - nV)/2))`. Printed: "(Par) for every Stage A datum a at a start state s, …" (a pointwise hypothesis at all start states, stronger than the eventual `AllSt` statement that P14.S2.R05h (b) provides and that the proof of P14.S2.R09 feeds in), and "there is a cuspidal automorphic representation π of GL_r(A_E)" where Lean has a class of the automorphic record (the link with representations is the injection `CGTrueT.e` of the Stage A datum). Corrected: (Par) and (Rat) in their eventual forms; π a class of rank r of the automorphic record, with the correspondence through (G3) stated in a parenthesis. The printed proof starts from "eventually at the start words (Par), (Rat) and the value statement hold together" and takes π from (Par) as an element of the record, so it proves the corrected statement.

## 3. Clarifications of statements judged EXACT (text changed)

- P14.S2.R19.L1 (a), (T6): `\mathsf c(v)` → `\mathsf c(\mathsf v)` (the italic `v` denotes places in the same sentence). (T7): "the same Galois data" now defined as the same Galois frame of P14.S2.R06.D1 (b) (`Kept.gal : SameGalois D.nd D'.nd`).
- P14.S2.R09 (1): the same reference added.

## 4. NOT CHECKED

Every result's printed statement was compared with the Lean statement of its first root. The following were not opened, or opened only at the level named, and are NOT CHECKED beyond that level:

- Conventions defined in other files and used here by reference (P14.S2.R30ab, R30c, R30d, R31a, R31b, R05, R05g, R05h, R05i, R31d, P3.S4.R01e other than the list of records of (X5)): only `Step`, `StepW`, `AllSt`, `Forced`, `KPx`, `EvG`, `large₂`, `Start` were opened and compared with the wording used in the two files. The correspondence of the fourteen fields of `PublishedInputsThirdLayerAlt` with the list (T), of `SerN` with (SerN), of `MultiplicityCoverHypotheses` with (MC), and of `ArchimedeanComparison'.lp`, `.cg` with (AC) (b), (c) was not checked (it belongs to the units of those lists).
- Sub-records of P14.S2.R06.D1 used by name: `DatGood`'s components (`GIs2`, `R3.Dat`, `DV.KapDef`, `ExAt`, `InGeo`, `LawsCore`, `Canon`, `Std`, `W1`), `HostCGu`, `GoodAll`, `IsLocS`, `KOne`, `InertDatum`, `SatAtS`, `galPol`, `WeilDeligne.WD` and its operations, `LocBridge`, `Pst.wdAt`, the last ten lines of `WDSide.loc` (clauses for finite extensions `LL'`, of the same form as the displayed ones), the predicates inside `GrpSide` (`IsTeich`, `IsGenSys`, `TameCoupled`, `LabelMapEquivariant`, `LabTwLawO`) and `ParSide` (`MrayC`, `ParC`, `isoLoc`), `NG.AutRep`, `NG.tN`.
- Sub-records of P14.S2.R11.D1 used by name: `Arith.FormsL` beyond `WK, Pt, nrm, ρ, chi, j` (in particular `MK`, `IsKsForm`), `RhoStab`, `ChiInLL0`, `Loc.FinExt`, `intOf`, `clC`, `Kt`, `muK`, `TwFrameC`, `NC.NChiData`, `NormalizedCharacterCompatibility`, `DeltaRead`, `NExpTied`, `NExp`, `NTh`, `MtFam`, `IsRepOf`, `RamExactly`, `AntiHom`, `NC.Read` (read), `WtData` (read), `NX.HWAtF`, `NX.IsAlgWeightF`, `NX.TypeSpF`, `NX.HypOutsideF`, `NX.InLevG`, `NX.InParah`, `gValT`, `qpOf`. `MtInput` was read but the printed text only names it ("the type input").
- Sub-records of the terminology (T1)..(T7) of P14.S2.R19.L1 used by name: `LocNd`, `LocTw`, `LocAut`, `LocBC`, `LocTy`, `LocBr`, `NdSpec` beyond its clauses `iq`, `iq_alg`, `iq_LL`, `iq_big`, `AutomorphicSpecialisation`, `NAllCAlt`, `NormChoiceRealisation`, `NAtData`, `NormRealisationData`, `defaultExtension`, `RealExpansionExtraData`, `RXs` (the "fifteen clauses"), `SExt`, `GeoP`, `MtAd`, `RatAd`, `SettingsFormsData`, `SeriesData`, `ModuliPointsData`, `ChoiceSide`, `TupTied`, `EMtTheta`, `NChTie`, `PsiChoiceCompatible`, `GridData`, `FieldHas`, `IsLamTieFull`, `hypO`, `OSplit`, `TakenAll`, `GIs2`, `IsTwist` beyond its last conjunct, `IsPsi`, `TwistDataAgreeAcrossCoefficients` and `SameForms` (field lists read, not compared one by one with "twist data agree across coefficients", "same forms"), `RowPk` beyond `eta`, `Over`, `mu`; the non-negativity "η_P(j,v) ∈ Q_{≥0}" stated in (T2) (`RowPk.eta := etaOf z₀.R z₀.F`, `etaOf` not opened).
- Printed proofs were not audited (only read where needed to decide what a statement meant, and to check that they still cover the corrected statements).

## 5. Note for other batches

The corrected notion "Galois frame" (P14.S2.R06.D1 (b)) is used by name in `P14_S2_f.tex` ((T7), P14.S2.R09 (1)); any other section that says "the same Galois data" or "the same local Galois data" for `TwistChoice.SameGalois` should refer to it (`SameGalois.loc` is `D.loc = D'.loc`, the local records (X5)(a) only).
