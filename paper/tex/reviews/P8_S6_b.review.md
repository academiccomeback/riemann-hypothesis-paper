# Referee report: P8_S6_b (Part VIII, section 6, chunk 2 of 4)

File reviewed: `E:/Riemann Hypothesis/paper/tex/sections/P8_S6_b.tex` (writer's draft), evidence `P8_S6_b.evidence.md`.
Unit: `P8.S6.R06` (Diagonal main row ("Theorem B", global form) and the diagonal bound), with the writer's lemmas
`P8.S6.R06.L1` (generic row bound from point data) and `P8.S6.R06.L2` (normalisation), Ledger remark `rem:P8.S6.R06.ledger`.
Build of the draft (`--name P8_S6_b_ref`): OK, 8 pages, 0 undefined control sequences, 43 undefined references (other
chunks), 3 overfull boxes (max 21pt), one missing glyph (subscript 2 in a `\Lean` line).

## Verdict per printed result

### P8.S6.R06.L1 (Generic row bound from point data): minor
- Statement checked against `Formalism.L2.SG.Pf.MainEqCut.RowGenAbstract` (unfolded through `genT`,
  `Formalism.FourierDecayAlt.PN.{NGData, grp, Occ, IsPt, ClassInput, AmpInput, NormalsInput, PointsInput,
  MeasureInput, GenMassInput, HeightInput, PointSumInput}`, `ExpansionTerms.{blockMinorWeight, IndexedMinorEntry,
  ParitySign, BlockEndMinorsIntegral}`). Through `genT` (generic and non-generic swapped, `s0 := 1` exactly on scalar
  corank-one pairs) `ClassInput (genT X)` is (G1), and the other inputs are (G2) to (G9); constants
  (`e7+eN+6 <= Aexp`, `0<Pc`, `1<=gf`, `cSt, AAre, e1 >= 0`) and the conclusion
  `pairSum (sc genSet) <= Gam1 * 64^(f(r+1)) * cSt*AAre*e1*Pc*gf^Aexp*TB` agree. The text replaces `LocalInputG` by its
  consequence (G5) with free `e_*`; this variant is correct and is proved by the same steps (route recorded).
- Proof checked against `rowGenAbstract_of` (PROOF-READ): Steps 1 to 4 correct; I redid Step 4
  (`N_G^6 H^{e*+eN} <= kappa^{e*+eN} (N_G N_D)^{e*+eN+6}`). Pointers `t_ClassSquaresSum`, `t_RowFromClasses`,
  `genT_pairSum`, `t_ClassCS`, `t_FirstBracket`, `t_SecondBracket` exist and state what the sentences say.
- Findings: F2 (Ledger item (1) is in fact established in P8.S5.R11.L3), F7 (wording of the hypothesis list; normalisation of
  the absolute values), F6 (proof duplicates P8.S5.R11.L3 (a)).

### P8.S6.R06.L2 (Normalisation): minor
- Statement = `Formalism.FourierDecayAlt.PN.NormRe` with `NormInputs` = (M1), (M4)-(M13) (checked against the list
  `Pos, InJacMod, InNu, InInfinity, InVolumes, InLevelS, InMasses, InColumns, InOrdinary, InTyped, InIndices` and the
  labels of P8.S5.R06.L1) and `FrameInputs` = the three frame identities (`unitLevelVolume/volZZ`, `IntC/(c0c0')`,
  `abelian2`). Correct. Exponent check redone: `(r+1)(8r^2+10r+3) - r(r+1)(8r+10) = 3(r+1)`.
- Findings: F8 (the pointer `t_NormOfLemmas` states the conditional `NormOfLemmas`, not `NormBound`; the unconditional
  statement is `Formalism.FourierDecayAlt.P.pn_norm_bound`), F6 (the proof repeats Steps 5 and 6 of P8.S5.R11.L3 (b),
  whose display eq:P8S5R11-norm is exactly the mass inequality needed), F9 (missing glyph in the Lean line).

### P8.S6.R06 (theorem): major
- Statement (a) = `Formalism.L2.SG.RowsPos.RowMainEqP` under `SiegelWeilUnitaryConvergent` (first root
  `GlobalTheory.rowMainEqP_of_siegelWeil`, read): quantifiers `forall Cg cb Cw cT CT C0 A, 0<cb -> 0<cT -> exists CB>=0
  exists C'0 Cl0 forall C'>=C'0, Cl>=Cl0 forall D large2 X Y u, Ties -> Cnt.Hyp u u -> ConcTie -> AbsConv ->
  RowMain (gamB CB) (ddC u u)` agree with the text. `gamB = exp(CB * mR^5 * f * log b)`, `mR = 2 r_S + 2 = m`
  (`Ranks.rS = m/2 - 1`, `m` even, `m >= 2`). `Cnt.Hyp` for `(u,u)`: `T/T <= A` is `1 <= C_rat` because
  `Tu = (D.mem u).A.T >= 3` (natural number) by `Stand`; Vandermonde clause printed literally. (K) =
  `KTwoParameterConditions` (all seven clauses checked), (C) = `ConcTie` (fields checked, `kaS = ka/gg`,
  `ka = pi/v`, `v = rd_E/2`).
- Statement (b) = `DiagLP` (read): `exists CB C4 >= 0 forall CG >= max CB C4 + 1 exists C'0 Cl0 ...`, conclusion
  `DiagRow (tO u u) (oneC) GamP ddC`, i.e. `||K0 - id||^2 <= Gamma_u dd(u)` in the Hilbert-Schmidt space. Correct; the
  truncated exponent of `epsNG` (`k - 2 r_S - 5` in N) causes no truncation since `m + 3 <= k` (`Ranks`).
- Proof (b) checked line by line against `diagLP_of_rows`, `diag_of_abstract`, `nonIdentity_K0`, `noId`,
  `diagNumC_of`, `pg_le`, `typedCountC_of` (all PROOF-READ); the numerics redone: `2 P_g (gamma_B + 3 eps_L + eps_NG)
  <= 10*4^f e^{M t} <= e^{(M+1)t} <= e^{C_Gamma t}`. Correct except F4.
- Proof (a) checked against `rowMainEqP_of_siegelWeil_of_stepChoice`, `rowMainEqP_of_cut`, `genCutP_of_steps`,
  `stepAnalyticCGP_of_steps`, `StepAnalyticGP`, `rowGenJoint_of`, `NOfG`, `clsG`, `a2GC`, `meanAmplitudeGeneric_holds`,
  `t_NGNumbers` (explicit constant `2+CSt+1+12+12CT+Cg*A+CB+1+Cg`, which is the printed
  `C_B^{(1)}+C_St+12C^s_T+C^s_g(A+1)+16`), `t_ExponentSum` (redone). Step 2 (local mean bound) and Step 3 are correct.
  Findings F1, F3, F5.

## Findings

F1 (major, completeness / Ledger). Ledger item (2) files as "not reconstructed" several inputs of Step 1 of (a) that are
earlier numbered results of the paper or routine verifications: (i) input (1), the mass datum with
`Gamma_1(B) = Gamma_1(X_{u,u})`, `dd'/D^*(B) = dd(u)`, (M1), (M4)-(M13) and the frame identities, is exactly
P8.S5.R11.L9 for the pair `(u,u)` (same Lean: `GlobalTheory.St.stepChoiceDataC_of_siegelWeil_inInfinity` gives
`StepChoiceConstantsC` with `MassDataAdmissible X Y u u'`, used with `u' = u`; the generic chain uses the rescaled datum
`bkU = unscale (kapU D) (bk ...)`, which is the datum `B'` of P8.S5.R11.L9); (ii) the sizes `f >= 1`, `b >= 16`,
`0 < rd_E <= b`, `1 <= g <= b^{C^s_g}`, `0 < T_u^2 <= b^{2C^s_T m}` of input (2) are a routine reading of the standing
hypotheses and are P8.S5.R11.L6 (v) with `T = T_u^2` (same declaration `Formalism.L2.SG.NGCut.sizes_of_hypotheses`,
called through `ngSizes_of` in `genCutP_of_steps`); (iii) the counting half of (G3) is the "Count" and "Combination"
part of P8.S5.R11.L6 (ii) (`GlobalTheory.stepNormalsG_holds` = `NormalInvariants.Gen.stepNormalsG_of` with the same
`NormalCount.NormCount_holds`; only the generic normal invariant `nmlInvG_of` is new); (iv) the existence of pinned
measures is P8.S5.R11.L8 (i) (same `Formalism.L2.SG.NGPin.stepPinExists`). Fix: cite these results in Step 1, keep in
the Ledger only the generic-specific statements (scalar corank-one equivalence, generic normal invariant, integrality
and `N_G, N_D >= 1` at generic points, vanishing of generic group sums, local families of the generic row, the inputs of
"Theorem B" global form).

F2 (minor, completeness / Ledger). Ledger item (1) (the lattice-point bound `sum omega^{-1} <= 64^{f(r+1)}` over finite
sets of integral points) is established in the proof of P8.S5.R11.L3, Step 3, display (eq:P8S5R11-64), for the same
weight (`bw = omega`, same block-end minors, same integrality, Lean `blockMinorWeight`, `BlockEndMinorsIntegral`,
`component_total_sixty_four`); the evidence file itself says to replace the ledger by a reference in that case. Fix:
cite eq:P8S5R11-64 in Step 3 of L1 and delete the Ledger item.

F3 (major, main line). The eponymous step of the unit, "Theorem B" in global form (Lean root
`Formalism.MainStatements.RowRest.bDat_theoremB_global` = `stepThmBG_ofN` applied to four inputs; statement
`Formalism.L2.SG.Pf.BDat.StepThmBG`), appears only as input (4) with the words "derived from P8.S5.R14"; nothing of
its proof is on the page, whereas the parallel pinned form has its top-level chain written in P8.S5.R11.L8 (iv). The
body of `stepThmBG_ofN` (57 lines, read) is: apply P8.S5.R14 with `(A_w, C_h) = (A, |C_T| + 1/8 + 2|C_g|)`, giving
`C_b, C_{g,0}`; the thresholds `C_l >= max(8, 128 max(C_{g,0},0), ...)` give the gap needed there from the standing
hypothesis (`stdOfHyp_rec`); the uniform amplitude bound (`AmpUnif`, constant `C_a`), the uniform point tie
(`PtUnifG`) and the uniform row-data bound (`RowDataUnifN`, constant `C_n`, from Bessel uniqueness and a uniform
restriction bound) match the weights of (G9) with those of P8.S5.R14 through a joint amplitude factorisation at the
rotated point (`jointAmplitudeRotated_generic`, `ties_coreN`, `pointSum_of_B3R`); the constant is
`C_B^{(1)} = max(0,C_b) max(2,C_w) + |C_a| + |C_n|`. Fix: add this top-level sketch (as in P8.S5.R11.L8 (iv)), with the
unreconstructed sub-inputs named in the Ledger.

F4 (minor, cross-references). In the proof of (b), "(S3) is P8.S2.R06 (v)" and "(S4) is P8.S2.R06 (vii)" cite the
wrong claims: (v) is the inequality `prod (1-q^{-l})^{-1} <= 1+3/q` and (vii) the price of the label; the
Gelfand-Graev bound `P_g Gamma_1 Id - Gamma >= 0` is claim (ii) and row orthogonality is claim (iii) (Lean
`TermOp.ggBound`, `TermOp.rowOrth` in `diagLP_of_rows`). Fix: cite (ii) and (iii).

F5 (minor, definition / W3). The definition of `pt` in Step 1 ("lies in the cell of block type gamma fixed by the
formalization") is not a definition and points to the formalization; the evidence marks it INFERRED. The point data
`pt, nml, J_nu, N_G, N_D, H, N_0` are those of the construction P8.S5.R11.L5 (i) to (iv) for the pair `(u,u)` with
`T = T_u^2` (Lean `NOfG` uses `ptPN, nmlOf Y u u, J2of Y u u, NGPt, NDPt, HPt, nPt` with `Tu*Tu`, exactly as `NOf2` with
`u' = u`). Fix: replace the block of definitions by that reference (keeping the generic class map and `am`), which also
removes the overfull display.

F6 (minor, density). The chunk is 8 pages for a planned 2. L1's proof repeats Steps 1 to 4 of the proof of P8.S5.R11.L3
(a) (generic instead of non-generic set, no factor `2^{-kappa}`), L2's proof repeats Steps 5 and 6 of P8.S5.R11.L3 (b),
and the point data repeat P8.S5.R11.L5. Fix: point to those steps; shorten L2's proof to the frame passage and a
reference to eq:P8S5R11-norm; replace the point data by F5.

F7 (minor, statement wording and notation). (i) L1: "Assume, for all occupied gamma:" governs (G1) to (G9), but (G1),
(G2) are global and (G9) is about sets of points (Lean: `ClassInput`, `AmpInput` have no point restriction); rephrase.
The absolute values `|.|_w` are those of `InfinitePlace` (usual absolute value, not squared at complex places); say so.
(ii) Hypothesis (H) uses `g_S`, not defined in the text (Lean `gS = g 0 * g 1`); write `g`. (iii) In (b) the display
`||K_0 - id||^2` lacks the subscript HS used in the statement; and the identification `K(u,u) = sum_t a(t)` behind the
"equivalently" clause is P8.S2.R04 (v), which should be cited with P8.S2.R01 (b).

F8 (minor, pointer). The sentence "(formalized as `t_NormOfLemmas`)" in the proof of L2 supports the unconditional mass
inequality, but `t_NormOfLemmas : NormOfLemmas` is conditional on `S3.JacobianConstant`, `S3.LocalProduct`,
`S3.Columns`; the unconditional statement is `Formalism.FourierDecayAlt.P.pn_norm_bound : NormBound`. Fix: point to
`pn_norm_bound` (or to eq:P8S5R11-norm).

F9 (minor, build). The `\Lean` line of L2 contains the Unicode subscript in `abelian2` (log: "Missing character ... in
font ec-lmtt10"); 3 overfull boxes (21pt in the pointer list of Step 1 of L1, 19pt in the display of `N_0`, 4pt in the
numerics). Fix: `\textsubscript{2}`; rebreak.

## Checked and correct (no finding)
- All 49 Lean names of the `\Lean` lines and `\LeanRef` pointers exist (checked with `rhq.py sig`).
- Delegated pointers of kind (c): `genT_pairSum`, `classInputG_of`, `stepHeightG_of_normOne`,
  `meanAmplitudeGeneric_holds`, `t_ExponentSum`, `t_NGNumbers`, `rowGenJoint_of`, `nonIdentity_K0`, `dd_nonneg`,
  `diag_of_abstract`, `typedCountC_holds` (standard: `f` places of `E^+` above a completely split `g_i`, read with
  `pg_le`), `diagNumC_of`, `t_FramePassage`: statements match the sentences, bodies are bookkeeping.
- Origin marks, labels `res:P8.S6.R06`, `res:P8.S6.R06.L1`, `res:P8.S6.R06.L2`, `\Lean` lines: present. Results used
  (P8.S2, P8.S3.R01, P8.S5.R06, R07, R11, R14, R18) are earlier in file order.

## Repair (done by the referee)
All nine findings repaired in `P8_S6_b.tex`; responses appended to `P8_S6_b.evidence.md` ("REVIEW RESPONSES").
Statements unchanged except wording (F7); every changed proof step re-checked against the Lean named above. Rebuilt
with the harness under the name `P8_S6_b`: OK, 9 pages, 0 undefined control sequences, 0 overfull boxes > 10pt.
Not repaired: the length (9 pages for a planned 2); the remaining Ledger items (generic-specific inputs of Step 1 and
the sub-inputs of "Theorem B" global form) are real arguments not reconstructed, as in P8.S5.R11.
