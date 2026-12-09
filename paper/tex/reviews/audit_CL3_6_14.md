# Statement audit, batch CL3_6_14 (results changed or added by the closing editor, 30 Nov 2026)

Scope: the 34 results named in the batch paragraph, as they stand after the closure edits. For each result
the printed statement was read, the first Lean root on its `\Lean` line was read (`rhq sig`/`src`), and the
structures and definitions it uses were unfolded as far as needed. For results whose closure entry says
"changed by citations only" or "statement unchanged", the cited results were opened and the changed text
checked; the unchanged remainder was compared with the Lean statement at the level indicated in the table.

Totals: 34 results audited. EXACT 31 (4 of them in a correctly proved stronger form), DEVIATION 3, WRONG 0,
NOT CHECKED 0. One statement corrected (`res:P14.S2.R31i.L7`). No result needs proof repair.
Rebuilt: `P14_S2_l` as `P14_S2_l_audit` (27 pages, 0 undefined control sequences, 0 multiply defined labels).

## Table

| id | first Lean root | verdict | what differed | change |
|---|---|---|---|---|
| P3.S4.R01e | `Formalism.BasicNotions.LocTheory` | EXACT | (X5): `D7.loc/locA/locT` = for every prime l a `LocPrime`, `LocAinf`, `LocTied`, i.e. a period system of P0.S1.R09.D2 (1)-(4). (X6): `nd, ntw, naut, nbc, nexp, ntypes`, `IdempotentMatchesAction` (eOp = onAmb e0, eMt = onMt e0, `onAmb` = 0 if e0 not central), `nStage_trivialCharacter_coeff_eq` (embLL(eLL0 g) = e0.coeff g), `nth`, `nbr/nbr_ind/self_good` (`GoodCoef condN`, condN = Q_S q d), `ntwbr/ntwbr_ind`, `loc_tie, bc_tie, rbar_tie, mtpar_tie, Z_tie, Zgood_tie`; Sha tie `NData.sha_eq` (0<e<t, finite length). (X9): `gat_d`: `GAtP.d = finrank O M`, M = `funMod HtupW` (Weyl side, = M_G of P7_S7_i), finrank 0 if infinite. Four records declared in the Ledger remark | none |
| P3.S4.R08a | `Formalism.BasicNotions.Extra` | EXACT | (A1)(e) = `cdScaleTie` (reindex by e, measure `cdScale n ε • muG ε`) and `dsigTie` (`IsDS`, `IsFdeg` with 0<d); (A3) = `LatInst` + `LatTied`; (A4) `DV.LamDef`/`lamTr` (Re tr(θ'θ'* pr)/dim), `DV.KapRBase`/`kapSharp`/`RowSide.kapOf` (y/0=0, exponent (n)^{-1}=0 at n=0, value 1 if ratio <=0), `IdxDefs`; (A6) `LatCmp`, `LatDefs` (`VramDef`, `NuServedDef`, `NuAtTDef`); (A8) `ErrDefs` (`ErrC.Large` 12/3/10, `PiGLevel`, `PiTLevel`, `SeenDef`, `TauOfDef` = (E0), `DGamDef`, `EDef`); (A9) `LocalToGlobal₂` (all 14 fields matched to (c)), `NChoice`+`NChTie`, `ThData`, `BaseLevelRowSide`+`RRDef`, two `AmbForm` (labels `DV.Used`), `duStar_def`, `Dstar_def`, `GaugeFam`+`IsGauge`. Level data beyond stage 0 and the theta record declared in the Ledger | none |
| P3.S4.R09a | `Formalism.MainNotions.TameDistinctF` | EXACT | (b) norm choice = `NChoice` field by field (incl. `Oe_inj/fin/loc`, `embW_w`, `eMt_basis`, `eMt_lat` at places with muAt w ≠ mu0); avoided places = `AvRec`/`avPrimes` (q0Av, rPrAv; ccK ≠ ⊥ in the host, so q0 exists); (T1) = `TwConjAt`; (T2) = `TwGoodAt` (`TwIn.Ok` = (FR),(BS); `GoodTw ... (twEps = l^{-2}) AvRec ... (psiAt b ψ)`); "all powers" = `TwGoodAll` (a coprime to l) | none |
| P3.S4.R19 | `Formalism.MainNotions.LinkS` | EXACT | new definition of a unitary realisation = `IsHCTypeU` (Nontrivial, FiniteDimensional, `IsURepOn` (π1=1, multiplicative, isometric, continuous), `IsKTypeOf allPos ... (lowK) ⊤`); `lowK allPos u = u − rhoC`, rhoC(α) = (k+1−2α)/2; `dimPiU` = sInf, 0 if empty; λ_0 of (I4) is u − ρ_c | none |
| P3.S4.R22c | `Formalism.L2.DIV.LvlWire.level_lines_of_form_tie` | DEVIATION | neighbouring statement (fault (c)): Lean hypothesis `FamU Fm ConcreteFormsLevelZero`; printed hypotheses (F1)-(F3). Declared in the note after the Lean line and in rem:P3.S4.R22c.ledger (as found by audit_P3_b) | none (declared; aligning would make the proof rest on the open res:P14.S7.R06b) |
| P6.S7.R22 | `GlobalTheory.RowClaim.Join.thetaLift_row_properties_conj` | EXACT | new prose: admissible family θ = `Theta.IsInfFam` / `StandardLattice.IsInfEmb` (θ(1⊗x)=τx, continuity on A_∞); the square statements quantify over such θ (`SquareSt.WeilConvergence`) | none |
| P6.S9.R01.L5 | `GlobalTheory.NormSum.RepInv.test_mem` | EXACT | Lean for arbitrary curve ideal with `Crv`, `admG1 D` (holds at every D: `InducedType.induced_type`); conclusion `P.F ∈ TT`, `TT` = differentiable ∧ ∃m>0, Wd(m•x)F=F on La0, `Wd = wdPh·U`, `wdPh = ee(qH/2)`, `qH = (√d/2) Re H(x,x)`; printed: specialisation to O_K | none |
| P6.S9.R01.L6 | `GlobalTheory.ProductJets.jets_translate_product` | EXACT | `Inp D` holds at every D (`cmThetaNormBoundHypotheses_satisfied`); `SplitIn` = p=2 or (−d/p)=1; p-adapted = `OnB` ∧ `LocBasis p Y0`; bound ‖N0‖_p^{-n}·p^{n/4}[p=d] for every λ, value in Q̄ | none |
| P6.S9.R01.L7 | `GlobalTheory.NormSum.kernel_eq_sum_translates` | EXACT | all hypotheses (k' ∈ intG, TrivAt p g, TrivAt p (g'k')) and conclusions (b with fF·a·d entries, OnB, LocBasis, M>0 coprime to p, (MQ)•s_i ∈ LaB, ‖λ r_i‖ ≤ ‖Q‖^{-ad}) match | none |
| P14.S2.R05h.L2 | `GlobalTheory.MuBlockLoc.mu_block_mem_alt` | EXACT | `ParityLaws`, `LiftAt` (7 fields), `RowLoc` ("small"), `IsBC` (6 conjuncts) match the prose definitions; Lean has j ∈ ℕ, printed 1 ≤ j ≤ m, the lifts at which the paper defines the base-change record (see note) | none |
| P14.S2.R05h.L3 | `GlobalTheory.RowCuspFromLift.exists_isCuspParam_of_liftAt_good_index` | EXACT | hypotheses of L2 + part ∈ Pa + `goodRow`; conclusion `IsCuspParam` (6 clauses) | none |
| P14.S2.R05h.D | `...CMTypeEmbeddings.GoodRowCuspParam` | EXACT | unchanged; `GoodRowCuspParam`, `IsCuspParam` read in full | none |
| P14.S2.R05g.L1 | `GlobalTheory.Per.Components.components_finrank` | DEVIATION | printed for an abstract field B with B^G = K and exhaustive separated filtration (a generalisation, proved in full in Steps 1-5, splitting hypothesis removed), plus the multiplicity statements of the other roots; the crystalline clause of the first root is not stated (declared in rem:P14.S2.R05g.L1.cris) | none (declared) |
| P14.S2.R01.L2 | `GlobalTheory.Mem.KsBase.exists_base_listField` | EXACT (stronger) | Lean: `listField ≤ δ.Om ∧ ∃ B, B.toPre = P ∧ B.KsC = listField`, hypotheses `RayField`, `PrincipalIdealSt`; printed (5), (6) are these two (Ω_δ = M'⊔ray⊔cyc(lcm(N_rows,3^4·5^4))⊔kummerField h*, h* = degOver), plus (1)-(4), all proved in print | none |
| P14.S2.R30ab | `GlobalTheory.Mem.Pre` | EXACT | (b) four identities = `Cols0.A_T/A_duStar/A_Dstar/A_GamP`; (c) `HFrame` (CF1)-(CF5) = `IsMu0` (HasInfQ: n = 2a, so type −2e_j; Fin index j0 ↔ j=j0+1, exponent 2(j0+1)), `IsEtaT` (`ResEta`), `IsChiPsi`, `IsDelta` (order exactly 15), `PiBar.Div`, `Omg.gen`; `TrivOn`, `UnrAt`, `TameAt` = LevelLe 1, `IsUnitary`, `HasInf`; `TwDat` (`pl : Finset ℕ`, `IsPsi`, `OrderDvd`, `IsTwist offSet`, `Q_l`, `off`, `conj`), `xiTw`, `set`, `Avoids`, `Forced`; (d) `V4.Core` (C1)-(C13): `MuIsW`, `ColLay`, `GatNum` (⌈1·f·k²·log_p a⌉₊; a>1 so no truncation), `GyLay`, `RowLay`, `MtStableAt`, `th_io`, `gauge_def`, `RealTied`, `dsig_eq`, `del`, `etaF`, `chiT`, `nch_tie`, `nch_Q` | none |
| P14.S2.R30ba | `GlobalTheory.Fc.BundleCondition` | EXACT | 7 fields; changed cross-references all exist (O00b, R43a, P8.S6.R12.L1, R23.L1, P13.S1.R03, D07a); components declared in the Ledger | none |
| P14.S2.R31i.L7 | `GlobalTheory.HeightCounting.Up.nonempty_seed_of_kept` | DEVIATION | all ten hypotheses match (`Kept C₁ C₀` = "n_0 keeps n_1", places equal, twisted ⊆, `NChTie D₁ C₁`, conj-invariance, finiteness, `NonzeroIndexPlace`, `ExportAt`, `XdAll`), except (vi): Lean `IsGalois ℚ D₁.LL0`; printed "$\LL_0/\Q$ is Galois" in a lemma about two points, without saying whose $\LL_0$ | (vi) now "for the subfield $\LL_0$ of $D_1$ (\cref{res:P3.S4.R02}~(P3))" |
| P14.S2.R31i.L8 | `GlobalTheory.HeightCounting.Up.goodO_of_alt_alt` | EXACT | all hypotheses (hP, Enl, σ, hA with `avD (avDesign)` = (P8), `TwFrom`, hW, level datum, `Carried`, hs, `Kept l.c.ch C`, `XdAll`, hZ) and conclusion `GoodO` | none |
| P14.S2.R31i.L4 | `GlobalTheory.HeightCounting.Up.exists_pre_point_with_henselian_level` | EXACT | conclusion `ListSt ∧ SatU ∧ ∀ A, Nonempty (Seed (Dof x) A)`; seed (P9) = `Seed` (all 13 fields) | none |
| P14.S2.R31i.L5 | `GlobalTheory.Mem.R3.Rw.Second.exists_ext_twisted_places` | EXACT | (c) checked in full against `exists_twisted_cohomology_class_lift_alt`, `TwFrom`, `FrobPick`, `RootIso`; (a) against the first root; rename of φ removes the clash with the seed σ | none |
| P14.S2.R31l.L1 | `GlobalTheory.TwInputs.TwistNormChoice` | EXACT | citations only; cited results exist and give the twisting data (P11.S4.R10.L1 (a),(d),(e),(g)), norm choices (P3.S4.R09a (b)), good classes (P10.S1.R02) | none |
| P14.S2.R31l.L7 | `UpperTheory.GalS.Aw` | EXACT | (a) `Aw` (4 fields), `NcW` = TmW ∧ mono0 ∧ `SqW`, `thr`, `SepW`, `WD.unr`; (b) `WDTie` (11 fields), `Tm`, `Nc`, `Sep`; (c) `IsGalUAlt` (+ `LocalConditionsAbovePrime`, `NiceAlt`, `IsJumpsAt`), (e22) = `CuspUAlt`, (e24) = `CarUAlt` with `Ab` (`Triv y g`: charPol = (X−1)^dim). Printed "every commutator g" vs Lean "every g in ⁅I_A, I_A⁆": equivalent, as inertia acts through a finite quotient (unipotent of finite order is 1) | none |
| P14.S2.R31l.L8 | `GlobalTheory.HodgeOfTrue.isPotCrysAt_of_mono0'` | EXACT | hypotheses hL, hF, hG, hB, hGL, density, a ≥ 2, csd, ν = `IsAbsPow s`, ξ unramified with ξ^{±1} csd, `IsRegAlg (π0 ⊗ ξ)`, integer `expo`, Theorem G datum, `LocTied`, w ∣ l, bridge, `NcW (locParT ...)`, `Good`; conclusion `IsPotCrysAt` | none |
| P14.S2.R31l.L4 | `UpperTheory.GalS.ghOf'_alt` | EXACT | `GalHodgeN` = `GalHodge0` (`RegAlgShift`, `IsAttachedHodgeS`: away `Aw` with shift s+(1−a)/2, bound (a+3)/2, above: `IsDeRhamOf` incl. `jumps` {(a−1)/2 − (z+s)}, crys, potcrys) ∧ `WildOne` ∧ separation ∧ rank-one tameness; hypotheses incl. `CGTrueT`, `LabTrue` | none |
| P14.S4.D06 | `Formalism.IndefR.FWT.OneMapRowR` | EXACT | chosen vectors = `FWTie.hv0`/`IsChosenExtremalVector` (+ `ExtremalVectorPairsToDelta`: unit w, ioP = Δ_i); level lift = `Lev.IsLevelLift`; guard = `QGuard`/`QHalf`; (b) pins (κ, v₀ at sg0, iotaW, x₀) | none |
| P14.S4.D15 | `GlobalTheory.Fc.S0.RowRat` | EXACT | (B1) = `Fields.Ok` (15 fields, `Kq`); (B2) = `R3.Dat` (16 fields; `GoodSet` with `XgESet`, `idemOf`/`chiIdem`; `MuOf`; `LevOf`; `IsPlacewiseIdentity`; `usedOf`); (B3) = `RowRat` with `KapDef` (aPlusQ/aMinusQ, 0-indexed b of D11), `CoreP` (∀ j, 1 ≤ p+q), `GIs2` | none |
| P14.S4.W01.L1 | `GlobalTheory.ColClassNumber.classNumber_all` | EXACT (stronger) | Lean: level data at every word (`LevelData D` = ∀ u, `ColLevel`) ⇒ formula at every word (`ClassNumberFormula₂`: `GBig`, `SplitsF`, `massI`, `idxPi`); printed per word, from a level datum of that word only; (LD1)-(LD5) = `Lb_*`, `Uloc*`, `splitG/frG/Uloc_g`, `fM/fT/UlocAlt`, `y/y_bij`; proof in print | none |
| P14.S4.D01b | `Formalism.L2.SG.Full.Full` | EXACT | (1) `LevelSubgroupCharacter`; (2) `TypedRed` + `psi_ne`; (3) `IsRowReps`; (4) `IsSplitRow` = `IsSplitBy (aaS)` (aa_a = d^{-(r_S−a)}); (5) `ColSys` + `ColReps`; (6) `IsReps` (right transversal of Srat); (7) `IsSFund` (measurable, strict) for `NOinf`; (8) `Agree` + `δ_pin` | none |
| P14.S4.R03b.L2 | `GlobalTheory.Mem.Top.LayOfCore.lay_of_core` | EXACT (stronger) | statement unchanged since audit_P14_c (for every context, hypothesis vol(Y_0)=mass(I_r) only) | none |
| P14.S4.R03b.L4 | `GlobalTheory.Mem.Top.exists_du_nat` | EXACT | statement unchanged since audit_P14_c | none |
| P14.S7.R06.L1 | `ReciprocityTheory.ChartRestriction.L3H.heckeStd` | EXACT | `HeckeStdStatement` four conjuncts; `IsAlgWeight` (finite-dimensional, polynomial matrix coefficients), `TypeSp`/`AFall`, `HypOutside` (TrivOutside Bᶜ = trivial at B), `Cong`, `tN` (q^{-k(n−1)}·`heckeD`, finsum = 0 if infinite), `tSet` (TrivOutside {s.v}, U ϖ_k U), `IsUnif` | none |
| P14.S7.R06 | `GlobalTheory.Top.closed_linkEta_of_duty` | EXACT | meta-clause removed only; both assertions (L_G, L_η) as in `closed_linkG_of_duty`, `closed_linkEta_of_duty` | none |
| P14.S8.R01 | `UpperTheory.Top.zeroFreeAll_of_topG` | EXACT | statement unchanged since audit_P14_b | none |
| P14.S8.R03 | `rhOfAll` | EXACT | statement unchanged; `rhOfAll : RiemannHypothesis`, `allChi : EveryCharacter` | none |

## Details of the deviations

### P14.S2.R31i.L7 (DEVIATION, corrected)

Lean (`TwistDataAgreeAcrossCoefficientsSymm.lean:133`):
`nonempty_seed_of_kept : ∀ (D₁ D₀ : D7) (C₁ : NChoice D₁) (C₀ : NChoice D₀) (xd : ThData D₀), Kept C₁ C₀ →
D₁.what₂.places.Pl = D₀.what₂.places.Pl → (∀ v v₀, HEq v v₀ → TwistedAt D₁ v → TwistedAt D₀ v₀) → NChTie D₁ C₁ →
(∀ v, C₁.twI (conj v) = C₁.twI v) → {v | TwistedAt D₁ v}.Finite → IsGalois ℚ ↥D₁.LL0 → (∀ v, TwistedAt D₀ v →
D₀.ntw.NonzeroIndexPlace (C₀.twI v)) → ExportAt D₀ C₀ xd → XdAll xd → ∀ A, Nonempty (Seed D₁ A)`.

The printed lemma is about two points $D_1$, $D_0$ which share their set of places of $\LL$ but not necessarily
their fields; hypothesis (vi) read "$\LL_0/\Q$ is Galois" without saying whose $\LL_0$. Lean requires it for
$D_1$, and Step 3 of the printed proof uses it for $D_1$ (conjugation of the places of $D_1$). Read for $D_0$ the
statement would not be the Lean one. Changed (vi) to "$\LL_0/\Q$ is Galois, for the subfield $\LL_0$ of $D_1$
(\cref{res:P3.S4.R02}~(P3))". The proof is unaffected; in the application (proof of R31i.L4) both points are
points over the same base.

### P3.S4.R22c (DEVIATION, declared, unchanged)

Lean: `level_lines_of_form_tie (Fm) (tT : FamU Fm ConcreteFormsLevelZero) (hTu : TuSize Fm) : J.LvlF Fm`,
proved as `lvlF_of Fm (settingF_of Fm hTu) (transposed_slope_of_form_tie Fm tT) (slope_no_collision_of_form_tie Fm tT)`.
The printed proposition replaces `ConcreteFormsLevelZero` by (F1)-(F3); the conclusion and the other hypothesis
(`TuSize` = level primes of the right size) agree. The note after the Lean line says so and states that
res:P14.S7.R06b (i)-(v) turns the hypothesis of the root into (F1)-(F3); rem:P3.S4.R22c.ledger gives the
correspondence. The proofs of the five statements of R06b are an open Ledger item (rem:P14.S7.R06b.ledger), so
restating R22c with the Lean hypothesis would make its complete proof depend on them. Left as printed, as in
audit_P3_b.

### P14.S2.R05g.L1 (DEVIATION, declared, unchanged)

Lean: `components_finrank : ∀ l P AI, LocTied l P AI → ∀ K LL V ρ, (∀ τ, FiniteDimensional (DdRE (P.PD K) ρ τ) ∧
finrank (DdRE ..) ≤ finrank V ∧ (IsDR (P.PD K) ρ → finrank (DdRE ..) = finrank V)) ∧ ∀ τ, IsCrys (P.PD K) ρ →
finrank (DcrisL (P.PD K) ρ τ) = finrank V`.
Printed: the de Rham part for an abstract field $B\supseteq K$ with $B^G=K$ and an exhaustive separated
filtration (which covers $B_{\rm dR}(K)$ of the period datum, by res:P14.S2.R05g), with the multiplicity
statements of the other roots (`rk_fildR_lo/hi`, `rk_sum_multV`), proved in full in Steps 1 to 5 (Step 4 removes
the splitting hypothesis). The crystalline conjunct of the first root is not stated; rem:P14.S2.R05g.L1.cris
says so (the abstract setting has no crystalline ring, and R05g does not use it). Left as printed.

## Notes (no change made)

- P14.S2.R05h.L2, L3: Lean quantifies over every `j : ℕ` (`NBC.AU : ℕ → Type`); the printed lemmas take
  $1\le j\le m$. The paper's prose definition of the base-change record (unnumbered paragraph before L2) attaches
  representations to the lifts $1\le j\le m$ only, so the other indices are not objects of the paper; the use in
  res:P14.S2.R05h.L1 is at such $j$.
- P14.S2.R05h.L2, L3: the prose description of the parity law (PL2) ("strong multiplicity one for isobaric
  sums, including the density ...") does not mention the fourth conjunct of `At.JacquetShalikaStrongMultOne`
  (semisimple representations of $G_E$ over any field with equal characteristic polynomials are conjugate).
  With this reading the printed hypothesis "satisfies the parity laws" is weaker than `ParityLaws`, so the printed
  L2, L3 are stronger statements; their printed proofs use only (PL1), (PL3) to (PL7) and the density part of
  (PL2). The paragraph is outside the listed results and was not edited; the editors may wish to complete (PL2).
- P14.S2.R31i.L8 / (P8): "the auxiliary prime $q_0$ of $D$" in the design avoidance set is
  `AbsolutelyIrreducibleSpan.q0 D`, which has the same definition as `q0Av D` (the $q_0$ of res:P3.S4.R09a (b));
  so it is already an avoided place. Consistent.
- P3.S4.R01e, R08a, P14.S2.R30ba, P14.S4.D06, P14.S4.D15: records declared in their Ledger remarks were not
  unfolded (they are declared, not silent).
- Compared by name only (not field by field): the contents of res:P11.S5.R07.D1 (b), (c) behind `NTypes`,
  `NAut`; `NTh`, `ThetaX`; in R08a (A5) `G.KapIDef`, `EpDef`, `FillsAll`, `NuUnserved` (unchanged by the closure);
  in R30ab (C8) `G.ParametersFill`; in R31l.L1 the components (d1) to (d6) (citation change only; read in full
  by audit_P14_h); `TwistSelection` in P14.S7.R06; `CGTrueT`, `LabTrue` in R31l.L4; `Pins`, `GeoHalf`, `InGeo`
  in D15. For P14.S4.R03b.L2, R03b.L4, P14.S8.R01, R03 (statements unchanged) the earlier verdicts of
  audit_P14_c and audit_P14_b were re-confirmed from the roots' signatures only.

## Housekeeping

A command redirect wrote one file outside the permitted scratch directory:
`E:/Riemann Hypothesis/paper/tex/build/scratch_audit_CL3_6_14_tmp.txt` (2,532 bytes, a copy of lines 12-16 of
`P11_S4_a.tex`). It was not deleted (no deletions allowed); it may be removed. The scratch directory
`E:/Riemann Hypothesis/paper/tex/build/scratch_audit_CL3_6_14/` is empty.
