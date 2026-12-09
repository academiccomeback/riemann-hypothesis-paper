# Referee report: P7_S5_f (unit P7.S5.R20, with lemmas P7.S5.R20.L1 to L3)

File reviewed: `paper/tex/sections/P7_S5_f.tex` (writer's draft), evidence `P7_S5_f.evidence.md`.
Build of the draft (`--name P7_S5_f_ref`): OK, 6 pages, 0 undefined control sequences, 58 undefined references (other chunks), 0 overfull boxes.

## Unit P7.S5.R20 "The served row (from Artin reciprocity)": verdict BLOCKER (draft)

### Lean read
- First root `GlobalTheory.Svd.servH_row_of_artin` (PROOF-READ): Artin => CM2 (`cmGoodModel_of_globalArtinReciprocity`) => `AlgTAll`, `GenusOneModelExistsLattice`, `CurveDict` (`torsionTaylorAlgebraic_latticeExists_of_cm`), `IntInert`, `AdmAtEnt2`, `CurveEx`; then `servH_row`. Statement = part (ii) of the printed theorem: ROOT-CHECK confirmed.
- `Svd.servH_row` (PROOF-READ): `Row.and (rowTwU Q Lk hM) (rowAt_of_stdTie ...)`, with `hM := RowE.of_all (tuplesHaveLocalModels_at_constructedPoint_over_trueColumns ...)`. So the Lean proof is the conjunction of two rows.
- `Svd.rowTwU` (PROOF-READ): certifies the twisted local system row by `ModelsAt`, eps1 = 1, zero thresholds.
- `Pdv.rowAt_of_stdTie` (PROOF-READ): E = "x0(eps_kappa) <= x(O) and StdTie", `ParEv.of_all` + `RowE.and`; then `shape_uniform`, `at_of_stdTie`, `Fm.fixed`.
- `PdvTie.at_of_stdTie`, `StdTie`, `StdAt` (9 fields), `StdTie.ind`, `colNorm_of_tw`, `ColNorm`, `TC.IsTw`, `stepRep_eq_one_at_typePrimes` (PROOF-READ): L3 is correct (twCst: A = m+1, M = m; twSt: step 0 and step m2+1 unit, steps i+1 <= m2 equal to 1 off `twQOff = ... \ vGs`).
- `ShapeUniform.shape_uniform` and all lemmas of its file (lines 1-434), `Shape` (10 fields), `Ent`, `fill`, `fillG`, `kaJ`, `cG`, `al`, `aL`, `IsTopPl`, `Big`, `pow_six_le_exp`, `excess_sum`, `SizesAt.eleven_le` (PROOF-READ). Every computation of L2 was redone and is correct: (R1)-(R7), windows, (Sh1)-(Sh10), row difference 29a/20 <= 2a, split bound >= 11.
- `T.hServ_of_linkR` -> `row_hServ_of_link_alt` (`Row.map` along b -> b.R) -> `reciprocity_kernel_of_artin` = `servH_row_linkR_alt` (`builtC_hasPart`, `IsGoodE.isBuiltE`, `IsBuiltE.isBuilt`, `linkR_stdTie_entry`, `stdTie_of_eq_alt`), `row_hServ_of_kerServ_alt` (`Row.imp`, `d3_a`); `SlotServiceCondition`, `SelectionServesFamily`, `SelectionServed`, `familySelection`, `ReciprocityLinkage`, `linkOf`, `RecordCompatibleExtended` (field `std : StdAt ...`), `Part.ofBuilt` (PROOF-READ). Part (iii) is correct in substance.
- L1 suppliers: `cmGoodModel_of_globalArtinReciprocity`, `torsionTaylorAlgebraic_latticeExists_of_cm`, `datum_exists_lattice` (CM4 unused), `curveDict_of_cm` (CM3 unused; from CM2, CM4 and eight archive theorems, dom 110), `intInert_of_complexMultiplication_condition` (`kernels_integral_inert`, dom 900), `inert_theta_admissibility_of_complex_multiplication`, `curveEx_of_cm` (PROOF-READ); definitions `CM2`, `CM3`, `AlgTAll`, `GenusOneModelExistsLattice`, `GenusOneModelExists`, `CurveDict`, `IntInert`, `AdmAtEnt2`, `CurveEx`, `CurveIn`, `GL3Theta.At`, `lamOf`, `IsCurveIdeal`, `IsDiscriminantTwelfthRootOfIdealLattice` (delta^12 = discr(c), not discr(delta c)), `Ker.Base` (lattice = lamOf c delta).

### Paper units checked against (as written in the other chunks)
P7.S2.R04 (stated WITHOUT hypothesis, origin R, proof via A.4.1/A.4.2), P7.S2.R09, P7.S2.R10 (only (a), (b); the curve dictionary is in its Ledger, "not established"), P7.S5.R11 and R11.P1 ((Int) is hypothesis (c) of R11.P1 and is ledgered in R11.LG), P7.S5.R13.D1 and R13 ((H0)-(H10), (CM-a)-(CM-d)), P7.S5.R19.D3, D4 and R19 ((a) local models; (b) a ROW statement, certifying property not named; (c) CM2 => AE2), P7.S4.R05 (where (Sh1)-(Sh10) and (R) are defined; R06 only assumes them), P2.S4.R01a (w_flat, X_flatflat), P3.S4.R03, R05, R07, R09, P14.S2.R30b, R30c, R30ad, R30ba, R31b, R34.L4.

### Findings (on the writer's draft)

1. BLOCKER (L1 (4), (5) and their proof). The proof cites "P7.S2.R10 (c)" for the curve dictionary and "the integrality theorem of P7.S5.R11" for the inert integrality (Int). Neither exists: P7.S2.R10 has only (a), (b) and its Ledger says the dictionary is "not established in this section"; (Int) is hypothesis (c) of P7.S5.R11.P1 and is ledgered in P7.S5.R11.LG. Both are essential inputs of P7.S5.R13 ((CM-c), (CM-d)), hence of part (i). In Lean they are `curveDict_of_cm` (from CM2 and CM4) and `kernels_integral_inert` (under CM2). FIX: state (4) and (5) with their real references, say in the proof that they are theorems of the formalization not reconstructed here, and add a Ledger remark with the Lean entry points.

2. MAJOR (proof of (ii)). The draft uses "the second assertion of P7.S5.R19" in the pointwise form "local models at all points with x > x_F imply the twisted row for the family". P7.S5.R19 does not state this: R19 (b) only says that "the twisted local system row is closed on C" is a row, without naming its certifying bundle property; so it cannot be applied at an E-selection for the writer's E = E_M and E_K. FIX: follow Lean (`servH_row` = `Row.and`): R19 (a) gives the local-model property at every linked bundle, R19 (b) then gives the row H_1; the kernel half H_2 is a row certified by E_K; prove inline that the conjunction of two rows is a row (min eps0, componentwise maximum of thresholds, max c1, c2, x0; P14.S2.R30d is later and is not used).

3. MAJOR (L1 (3) and its use for (CE)). R19 (a) needs (CE) of P7.S5.R19.D3 (with kernel base B, kernel character chi and the curve condition CI, including "Lambda_g is the torsion lattice of B"). L1 (3) states a different, vaguer form ("carries a genus-one datum over the embedding"), and the proof only says the form used is "carried along with the base and the Hecke character of a kernel datum, which it does not constrain". The two facts needed are not shown: that the datum produced for (c', delta') is attached to (c, delta) when p does not divide Nc (attachment depends on the pair only through the lattice delta c and the conditions on c), and that the lattice of a kernel base for (c, delta) is delta c (P6.S2.R03.rem; definitional in Lean, `Ker.Base.lat`). FIX: state (3) as "(CE) holds, and its lattice form" and derive (CE) from P7.S2.R10 (b) in two sentences (route note: Lean uses `datum_exists_coprime` directly).

4. MINOR (L1 proof (1), (6)). "(1) is P7.S2.R04, whose only hypothesis is the one assumed": R04 as printed has no hypothesis (A.4.1 enters its proof). (6) should cite P7.S5.R19 (c). FIX: reword.

5. MINOR (statement of (iii)). "linked to the reciprocity data of p" is used in the statement but defined only inside the proof; the proof says "weighted point" (P14.S2.R31b (d) says "witness point") and "compatible in the extended sense" (undefined; the notion is that of P14.S2.R34.L4); the fixed choice of admissible local maps on which a parameter set depends (Lean `{hL : RecTExists}`) is not mentioned; "the kernel datum of the theta data of the reciprocity component" should be "the kernel datum of the record (B1)" (P14.S2.R30ba); the slot is written G_p instead of Good(S(p)) (P14.S2.R31b (c)). FIX: define the reciprocity linkage in the statement.

6. MINOR (notation, W6). w'' and X'' instead of w_flat and X_flatflat (P2.S4.R01a); "growth instance G_x" instead of the gain instance X (P3.S4.R07a, P3.S4.R09 (F10)); a new symbol b_s for the split bound (beta of P3.S4.R02 (P1)); theta for theta_s (P3.S4.R05); "row function of D" clashes with the row functions of P6.S6. FIX: use the paper's names.

7. MINOR (citations). The shape conditions are defined in P7.S4.R05 (R06 assumes them); "the twisted row" is "the twisted local system row" of P7.S5.R19 (b); O(x,i) is "the objects of the family at (x,i)" of P14.S2.R30c (P14.S2.R30a), not of P3.S4.R09; the kernel conditions were paraphrased instead of citing P7.S5.R13.D1 (b) (the paraphrase calls the parameters "units" and attributes the remaining level-free places to P7.S5.R11). FIX: cite the defining units.

8. MINOR (L3 wording). "(D,O,t) = (D,O',t')" should read "(D,O,t) = (D_{I,l,Z},O',t')"; "true-column datum" and "entry kernel" should be the terms of P7.S5.R13 ("true-column input over a base and a pre-stage", "constructed kernel entry datum"); (St4) should say "the jets of I, multiplied by the determinant characters, lie in L" as in (H2). FIX: reword; map (St1)-(St9) to (H0)-(H7) explicitly.

9. MINOR (L2 details). The existence of x_6(eps) is not justified (log y = o(y^{eps/3})); (Sh6) silently uses log 5 >= 1; the term 3^{5/eps} of x_sharp (taken from Lean) is not used by the proof and should be said so; the Ledger entry (J6) omits the u-bounds (`cloud_u`, `u_bounds_off`) that close `CapBound.row_le`. FIX: add the phrases.

10. MINOR (statement of (ii)). Hypothesis (a) "every core lying in Q lies over true columns and has a part" is the inclusion of slots Q => Q_part of P7.S5.R19.D4 (Lean `Q K X f T c -> positionOf HasPart K X f T c`). FIX: state it so.

11. MINOR (forward references, editorial). Parts (ii), (iii) are stated with Part XIV definitions (slots, bundle types, linkages, constructed points, rows, E-selections, parameter sets, witness points, R34.L4 compatibility). Only definitions are used, never a later result (the calculus lemma P14.S2.R30d is re-proved inline). Not repairable by the referee: editors decide whether to accept or move (ii)-(iii) into P14.S4.W21 (the writer's FORWARD REFERENCES note).

### Checked and correct
- L2 statement against `shape_uniform` (quantifiers, threshold max(x0, 3^{5/eps}), x > x_F, every entry datum, row difference <= 2a, split bound >= 3); every inequality of its proof recomputed.
- L3 against `at_of_stdTie` and `colNorm_of_tw`.
- Part (i) against the second half of `rowAt_of_stdTie`; K_dl1 = 5, K_dl2 = 4 from (F11).
- Positivity of eps from (F1), (F2) and P2.S4.R01a (Lean `Fm.Ix_zero`, `L_eps`, `eps_pos`).
- Part (iii) Steps 1-3 against `Row.map`, `Row.imp`, `builtC_hasPart`, `linkR_stdTie_entry`, `d3_a`; the dropped hypothesis h0 is implied by x > x_F (`familySelection` has first component x_F).
- Ledger (J1)-(J7) of L2: statements match `bT_le_five_quarters`, `long_at` (`row_bounds`, `u_bounds_off`, `cloud_u`), `block_at`, `top_rows_at` (`nuRow_tauPl_of_isTopPl`, `eta_le`), `nuRow_le_at`, `CapBound.row_le` + `fills`, `al_le_rowLen_sub`. The ledger is justified: they rest on the row formula of the diagrams (`RowWeightLemmas.nuRow_head`) and on the parameter record (`ParameterChoice'`, not unfolded anywhere in the paper, C.4). Partial reconstruction possible: at top places (J2) follows from `row_bounds` (w + u_r - N_m < nu[r] < w + u_r) and (S18); off top places it needs the parameter record.
- Completeness: the single unit is present, labelled res:P7.S5.R20, origin marks and Lean lines present; first Lean root first. No Lean identifier in a printed statement. No authorial voice; no em dashes; British spelling.
- Density: L2's proof is novel computation, not a textbook re-derivation; the inline unfolding of Row.map / Row.imp in (iii) is needed (P14.S2.R30d is later). Nothing to cut.

## Notes for the editors (other units)
- P7.S5.R19.D3 says "delta^12 is the discriminant of delta c"; Lean `IsDiscriminantTwelfthRootOfIdealLattice D c delta : delta^12 = discr(lamOf D c 1)`, i.e. delta^12 = Delta(c) (as in P7.S2.R10 (b), P7.S5.R11).
- P7.S5.R11.P1 (b) and P7.S5.R13 (CM-c) cite "P7.S2.R10 (c)" / "P7.S2.R10" for the curve dictionary, which P7.S2.R10 does not state (its Ledger item (1)).
- P7.S5.R19 (b) would be more usable if its statement named its certifying bundle property (the local-model property of its hypothesis), as its proof shows.

## Repair
All findings except 11 repaired in place (see the REVIEW RESPONSES section appended to the evidence file). Rebuilt as P7_S5_f.
