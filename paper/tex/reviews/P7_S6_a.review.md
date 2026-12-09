# Referee report: P7_S6_a (units P7.S6.R01 and P7.S6.R02, with lemmas R01.L1, R01.L2, R02.L1 to R02.L4)

Files reviewed: `paper/tex/sections/P7_S6_a.tex`, `paper/tex/sections/P7_S6_a.evidence.md` (writer's draft; copies kept in
`paper/tex/build/scratch_P7_S6_a_referee/P7_S6_a.draft.tex` and `P7_S6_a.evidence.draft.md`).
Build of the draft: `build_section.py ... --name P7_S6_a_ref`: OK, 17 pages, 0 undefined control sequences,
0 multiply defined labels, 38 undefined references (other chunks), 6 overfull boxes > 10pt (max 21pt).
Build after repair: `--name P7_S6_a`: OK, 17 pages, 0 undefined control sequences, 0 multiply defined labels,
46 undefined references (other chunks), 0 overfull boxes > 10pt.

Completeness: both units are present in file order (R01 before R02), labelled `res:P7.S6.R01` (proposition) and
`res:P7.S6.R02` (theorem), each with `\Origin{F}` and a `\Lean` line; the split lemmas precede their unit. All 154
(after repair 155) Lean names in the `\Lean` lines were checked to exist with `rhq.py sig` (script
`scratch_P7_S6_a_referee/check_names.py`). No Lean identifier remains in printed statements or proofs. No Ledger remark
(none needed: every step was reconstructed from the Lean). Forbidden phrases (W3), em dashes, footnotes: none.

Lean read by the referee (PROOF-READ unless marked): `OrbitPlaces.kform_of_ker`, `kgeTw_of` (line by line),
`kernelValuation_of_twisted`, `eMu0_symm_loc`, `KForm`, `KGe`, `KGe0`, `KGeTw`, `EntGe`, `EntK`, `SB`, `KmapRat`,
`KFi`, `Stab0`, `SupSpansPsiPart`, `LevelFree`, `ConclusionW`; `BasicNotions.KerEnt` (all fields), `KerEnt.UnUnit`,
`lamV`, `nuD`, `LevFree`, `TwForms` (all fields), `DGamDef`, `DGamDef.one`, `GamMult`, `DV.nuRow`, `DV.srcPar`,
`tauPl`, `ColumnChain.K`, `Kmap`, `wt`, `WeilJacquetShalikaLaw.VGe`, `ColGe`, `ColGe0`, `ColGeTw`, `vDG`, `ES`,
`g0S`, `lowS`, `Exc`; `DataForms.intW`, `locW`; `product_zeroth_first_parts.KvalGe`, `ExpansionCoeffValuationGe`,
`applyAt0`, `Gxz`, `minorXZ`, `nablaX`, `ColChoice`, `MinorProdSpanHasCompl`, `Loc1`, `Loc1.AdmB`, `HidaSetting`,
`ThmOne`; `DIV.Lemmas.theta_isometry_facts_hold`, `cutKW_holds`, `CutKW.KW`, `coeffNormLE_iff_spanNormLE_of_hasCompl`,
`GenFrameSpan.genFrameSB_of`, `StepSat`, `stepSat_of`; OrbitPlaces.lean lines 141-505 (all definitions of R02's
hypotheses and conclusion), 719-813 (`VGe.add`, `VGe.smul`, `KG.loc`, `KG.step`, `chain_ge`,
`base_map_mem_local_lattice`, `compose`), 913-1322 (`noOp_of`, `int_of`, `KGe.mono`, `liftI_of`, `liftC_of`,
`liftD_of`, `c_of`, `atD_of`, `entI_of`, `nP_eq_one`, `card_Pl`, `entC_of`, `sum_orb`, `memA_orb`, `memBC_iff`,
`sum_orbBC`, `sum_orbA`, `card_BC`, `tops_BC`, `sum_g0Pl`, `sumI`), 1323-1344 (`Core`, `lift_bounds_of_kernelForm`,
`lift_bounds_of_essential`); `G.HEv`, `HEv.ne_zero`, `IsCs`, `class_zero_trichotomy`, `IsResidueClassZero`, `IsSg`;
`BasicNotions.posPl`, `posPl_add`, `posPl_period`, `posPl_mod`; `ErrDefs`, `ErrC.Large`; `LT.Sram`, `cls_ramD`,
`SizeData₂.lifts`; the user `Pk.sum_over_primes_service` (lines 187-222). STATEMENT-READ: `GenFrameSpan.projZ`,
`minor_span_complement`, `CrystallineSemistableComparison.HT.KForm` (confirmed false root: a structure on
Hodge-Tate data, unrelated).

Redone computations: R01 Step 2 (the factorisation `|Gamma|^{-1} = p^{-v} theta_c`, `D'` a unit, the valuation
`ceil(eB) - ve >= e(B-v)`, the identity `(K phi)(c') = sigma_0(lambda') psi(c')`); R01.L2 (the formula
`|iota(y)| = p^{-val/e}`); R02.L2 (a) to (e) and its three consequences; R02.L3 (iii) (the identity
`sum err_F = E_I - max(0, Sigma_A)` term by term against P3.S4.R06 (E2), with `E_X = 0`); R02.L4 targets `T_0 - c_i v`
in the three cases; R02 (d) (`[i=0] = [j=1]`, `1 in {1..m}`).

## Unit P7.S6.R01 (proposition, with lemmas R01.L1, R01.L2): verdict MINOR

Statement. The printed statement is the conclusion `KForm Ee Dx T sp` of `kform_of_ker`, unfolded: (K1)-(K7) are the
fields of `KerEnt` (`lam`, `iL`, `iL_lam`, `iL_int`; `Th`; `VQ`, `ev`, `ev_inj`; `prS`, `prT`; `prT_val`; `lat_S`,
`levelFree_lattice_condition`; `un`, `un_ne`, `kform`), (U) = `UnUnit`, (Rat) = `KmapRat`, (F) = `KFi.2`, (S) with
`sp in {0,1}` = `SupSpansPsiPart` (twisted part of `Stab0`), (b) = `nuD` (0-indexed `nuRow` against the 1-indexed
row parameters of P3.S4.R06 (E1): checked, the shift `-(N_{j-1}+N_j-1-2i)/2` becomes `-(N_{j-1}+N_j+1-2i')/2`),
lift bound = `KGe`/`KGe0`/`KGeTw` with `VGe`. The hypothesis (D_Gamma) is weaker than Lean's premise `DGamDef`
(which also makes D_Gamma independent of the word); the proof uses only `DGamDef.one u u mu`, which is (D_Gamma); the
hypothesis `SB` of `kform_of_ker` is discharged inside the proof by R01.L1 (= `ConclusionW`); the `Ent` structure of
Lean is not needed since `EntGe` only reads `nu` and `Th`. So the printed statement is at least as strong as Lean's and
is proved. R01.L1 = `ConclusionW` for an arbitrary finite letter set (as `CutKW.KW`); R01.L2 is the comparison
`le_vAdd_of_norm_le`, proved by a different (equivalent) route.

Proof. Steps 1-4 follow `kgeTw_of` and `kform_of_ker` line by line; every step checked. R01.L1 follows
`genFrameSB_of` (`stepBack`, `stepSpan`, `stepSat_of`); Step 2 cites standard monomial theory instead of the archive's
`minor_span_complement` (W4).

Findings (all minor):
1. [R01, conventions] The identity `w^s Lambda_(w) = p_w^{ceil(e_w s)} Lambda_(w)` was asserted without proof and with
   an undefined power of the prime ideal for negative exponents; it is what makes `w^s Lambda_(w)` an
   `O_(w)`-module (Lean needs `VGe.add`/`torsion_combination_smul_eq_zero` for this). Fix: replace by the direct
   argument (as in `VGe.add`): `lambda z + lambda' z' = lambda (z + (lambda'/lambda) z')` when
   `val(lambda') >= val(lambda)`.
2. [R01 (a), conventions, R02.L1] The isomorphism of P3.S4.R02 (P8) is written `epsilon^0_{u,mu}` there, `epsilon_{u,mu}`
   here (W6). Fix: rename to `epsilon^0_{u,mu}` throughout.
3. [R01.L1 Step 2] The citation of A.8.5 gives no precise form: the claim "bideterminants with canonical row tableau
   span the same Z-module as the standard ones among them" is the straightening law for products of initial minors
   (standard monomial theory for flag varieties), not the DEP basis theorem itself, and the polynomial ring has
   infinitely many row variables while DEP is stated for a finite matrix. Fix: state the two cited facts (i) DEP basis
   for every finite number H of rows, (ii) straightening of products of initial minors within initial minors, and
   pass to the infinite ring by adjoining the monomials in the remaining variables. The editors still have to confirm
   that A.8.5 carries form (ii) (open point already filed by the writer).
4. [R01 (U), (Rat)] The word `u` was left unquantified. Fix: "for every word u, label (used label) mu, place w
   level-free for (u, mu), ...".
5. [R01 (a)] `Q(mu)` was introduced by a forward reference to Part XIII although only `Q(mu_0) = empty` is used (Lean
   `DivX.degreeZero_partial_set_empty` is a field). Fix: let Q be any family of finite sets of primes with
   `Q(mu_0) = empty`, the application being the division record of P3.S4.R08a (A4).
6. [R01 (b), R02.L3] The fixed letter `r` (C.1; `r = k+m-1`) was used as a row index. Fix: use `h` (as for the rows of
   R01.L1). The uses of `r` for orbit representatives, `t, t_0` for elements of A and `x` for lattice elements follow
   P7.S4.R01, P3.S4.R07a, P3.S4.R01d and are left unchanged.
7. [R01 Lean line, W7] The first Lean root of the unit, `DIV.Lemmas.theta_isometry_facts_hold`, appeared only on the
   Lean line of R01.L1. Fix: add it to the Lean line of R01. (The root `CrystallineSemistableComparison.HT.KForm` is a
   false root of the index and should be removed from `lean_roots` by the editors.)

## Unit P7.S6.R02 (theorem, with lemmas R02.L1 to R02.L4): verdict MINOR

Statement. First root `lift_bounds_of_essential` (= `lift_bounds_of_kernelForm hA.1 hA.2 hC`):
`admitted (KForm and AdmK) and Core -> Conclusion2` (18 clauses). The printed theorem keeps exactly the hypotheses
used by the proof (a subset of `AdmK`, `Core`, the parts `FDef`, `ErrC.Large` of the premises `L.FDef -> ErrDefs ->`
of each conclusion clause) and the non-repeated conclusions: (a) `ValuationComposition`, (b) `EntriesAtInert`,
`EntriesAtC`, `OrbitSumBound`, (c) `OneLiftInertBound`, `OneLiftAtC`, `OneLiftAtDiscriminant`, (d)
`NoOperatorOrbitBound`, `JetConsequence`, `ValuationAtDiscriminant`, (e) `LiftIntegrality`. Every hypothesis was
matched: (P) `OrbitParityCond`, (Gd) `TypePrimeNotDiscriminant`, (I) `EvenConditionsInert`, (Re)/(Cs)
`EvenConditionsAtC`, (L) second half of `OrbitLetterBoundsAll` (`Loc1.ThmOne` with `HidaSetting`), (O)
`OrbitBoundWithoutOperator` (Lean: all w; text: level-free w, the only case used), (Jt) `JetIntegralityBis`, (Sh)
`Shape.xa`, `Shape.sizeA`, (Ad) `OrbitsAddLowerBound`, (Ac) `OrbitsAddAtConjugate`, (V) `OrbitValuationBound`, (Dd)
`EntriesAtDiscriminant`, (VS) `ValuationSumBound`, (SG) `ScaledGeneratorsInSup` with `lowCs`, (LL) `KForm`; the
definitions `betaI`, `g0Pl`, `errF`, `topsOrb`, `repsPl`, `g0S`, `lowS` agree term by term with the printed
`beta_I`, `g^pl`, `err_F`, `tp_p`, `R_p`, `g_S`, `low_Cs`. Abstracting `EvenConditionsAllReal` to an arbitrary family
of properties `P_p` is legitimate (it is only passed from (Cs) to (SG)). "p = d" versus Lean's "class ramified at d"
is justified by P3.S4.R06 (the class is {d}).

Proof. R02.L1 follows `compose`/`chain_ge`/`KG.loc`/`KG.step`; R02.L2 follows `posPl_*`, `isReps_repsPl`,
`sum_orb*`, `FOrb_step`, `lpF_shift`; R02.L3 follows `entI_of`, `entC_of`, `sumI`; R02.L4 follows `liftI_of`,
`liftC_of`, `liftD_of`; (d), (e) follow `noOp_of`, `c_of`, `atD_of`, `int_of`. All steps correct.

Findings (all minor):
8. [R02.L2, R02.L3, terminology, W6 / C.1 item 7] R02.L2 redefined "set of orbit representatives" (already
   P7.S4.R01 (7)); R02.L3 used names that differ from P7.S4.R01 ("all-orbit theta expansion", "real-place theta
   expansion", "local datum of the orbit", "one-letter local datum") and called the unit `epsilon_w`, a second lunate
   epsilon next to `epsilon^0_{u,mu}` and the fixed `varepsilon` (P7.S4.R01 calls it `upsilon`). Fix: note that the
   definition is that of P7.S4.R01 (7) for signal/inert p (`pos_p(r,e) = r^{(e)}`), use the terms "theta expansion
   over all orbits", "theta expansion at real places", "orbit datum", "one-letter datum", rename the unit to
   `upsilon_w`.
9. [R02.L3] "(B1) to (B4) with d = n_p" (P7.S4.R01 writes `n` sans-serif) and "for p as in (P) below" (ambiguous).
   Fix: "with n = n_p"; "for a prime p >= 5 with n_p even and n_p >= 2".
10. [R02.L4, R02 (d)] `F(j,w) = F_{p_w}(j)` and "E(u,j,w) is the explicit error function" overloaded the symbols of
   the ledgers F, E of the size data (P3.S4.R03) with the explicit values (one symbol, two meanings; the user
   P7.S7.R41c reads E as the ledger made explicit by (A8)). Fix: F, E are the ledgers of L; (FE) now also assumes E
   explicit for some error datum (P3.S4.R06 (E2)); this is the premise `ErrDefs.edef` of the Lean clauses, which state
   the bound with the explicit value `ES = Eval`; the proof of L4 (i) cites (FE) for both identifications.
11. [R02.L4 (LL)] "(D_Gamma) holds" was part of (LL) although the lift law of R01 (d) is unconditional and no proof of
   R02.L4 or R02 uses (D_Gamma). Fix: removed; the Lean-packaging remark says that the D_Gamma-clause enters only through
   hypothesis (D_Gamma) of R01.
12. [section opener] "at every place of LL away from the level primes and the twisting primes" overstated the scope.
   Fix: list the places actually covered (signal/inert class with p <= X_flatflat prime to Q_S q d g_0 g_1; places
   over d; lift integrality away from d, g_0, g_1, T_u).
13. [R02.L3] `rho_p = 1/(p^2-1)` and the signed places `rho_z` appear in the same lemma (both inherited, from P7.S4.R09
   and P3.S4.R07a). Fix: a parenthetical distinguishing them.
14. [R02, W9] The unit is "Split REQUIRED"; the writer traced the proof and wrote the lemmas R02.L1 to R02.L4 (and
   R01.L1, R01.L2) directly, without the editors' numbering and order check. Not repairable here: the editors must
   number the six lemmas and re-run the order check (all their dependencies are earlier in file order).
15. [typography, W10] Six overfull boxes > 10pt (conventions, R01.L1 statement, R01 (a), (K7), R02.L2 consequences,
   R02 (d)). Fix: displayed the long formulas; (d) now lists its three cases (d1)-(d3).

## Density

Research-paper density is respected. R01.L2 and the Cauchy-Binet step of R01.L1 are short standard arguments but are
needed to pass between the archive's normalisations; R02.L2 is bookkeeping specific to the archive's orbit
parametrisation and is used in R02.L3 (iii). No cut recommended. No proof is too thin after fix 1 and fix 3.

## Not changed

- The proposition statement of R01 carries its definitions (a)-(d) inside the environment; moving them to a separate
  definition would need a new id from the editors.
- `CrystallineSemistableComparison.HT.KForm` in `lean_roots` (blueprint file, read-only for the referee).
