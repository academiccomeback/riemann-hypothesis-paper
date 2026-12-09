# Statement audit, batch P7_a

Files: `sections/P7_S1.tex` (Part VII, Section 1: orbits, letters and the ledger), `sections/P7_S2.tex`
(Section 2: CM curves at inert primes), `sections/P7_S3_a.tex`, `P7_S3_b.tex`, `P7_S3_c.tex`, `P7_S3_d.tex`
(Section 3: the Gaussian class).
Source of truth: `lean-archive/lean/src` (read only). Every printed statement was compared with the first Lean
root of its `\Lean` line (`rhq.py sig`/`src`) and with the definitions and structures that root uses
(`rhq.py src`, `rhq.py file`), and, where a unit carries several statements, with the further roots that state
its other parts.

Totals: 47 labelled results (6 + 13 + 5 + 16 + 4 + 3; four of them are remarks). EXACT 44, DEVIATION 3,
WRONG 0, NOT CHECKED 0 (two scope notes below).
Statements edited: 3 (P7.S2.R03.L1, P7.S2.R06, P7.S3.R04), plus one sentence in the Conventions paragraph of
`P7_S1.tex` (double use of the letter t). Proof repair needed: P7.S2.R03.L1 (a remark "Ledger" was placed
after its proof). `P7_S3_b.tex`, `P7_S3_c.tex`, `P7_S3_d.tex` were not changed.
Recompiled (`build_section.py ... --name <key>_audit`): `P7_S1_audit` 8 pages, `P7_S2_audit` 18 pages,
`P7_S3_a_audit` 10 pages; each with 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes
over 10pt; the undefined references (30, 23, 11) are cross-file references.
Originals of the six files before the audit: `build/scratch_audit_P7_a/orig/`.

Verdict rubric: EXACT = same statement as the Lean root, or a correctly proved stronger form (said which).
DEVIATION = differs from the Lean root but true (a restricted form, a specialisation, or a neighbouring
statement). WRONG = false, ill-defined at a point of its range, or not what Lean proves.

Scope notes.
(1) `P7_S1.tex` recalls objects of Part III (P3.S4.R07a, R16a, R16b: the numbers `c_G`, `h_G`, `K_G`, `r_G`,
`N_1`, `L_2`, the band, `D_I`, `D_II`, `t_I`, `t_II`, `kappa_II`, `kappa_loc`, good patterns) by reference.
Here the formulas printed in P7_S1 itself were compared with Lean line by line
(`IsResidueClassZero.lean` 1-486, `WeilJacquetShalikaLaw.lean`), and for the objects only cited it was checked
that the Lean definition calls the cited object with the printed arguments (`G.Dp`, `G.tv`, `G.kapv`, `G.Cand`,
`G.Good`); the cited formulas themselves were audited in batch P3_b and were not re-audited.
(2) For the stronger forms in `P7_S3_b.tex` (hypotheses of the Lean root dropped), the printed proof was read
at the places where the dropped hypothesis could enter; the proofs were not otherwise refereed.

## Table

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P7.S1.R01 | `Formalism.MainNotions.G.hP` | EXACT | letter t is the third rank (in `kappa_j`) and an element of A (in `pt_p(t,e)`, `a_t`, ...) in the same statement; content equal to `hP`, `primeClass`, `HEv`, `IsCs`, `stepP`, `nP`, `partner`, `IsTopPl`, `IsThickPl`, `Inst`, `fill`, `kaJ`, `fillG`, `reps`, `topsOn`, `Nv`, `topsPos`, `wPos`, `IsV`, `aL`, `bL` | one disambiguating sentence added to the Conventions paragraph |
| P7.S1.R01.rem | (remark) `class_zero_trichotomy`, `HEv.ne_zero`, `HEv.not_isCs`, `IsCs.three_le`, `Inst.bs_orb`, `Inst.bs_step` | EXACT | - | - |
| P7.S1.R02 | `Formalism.MainNotions.AuxBlock8.Pf.rest0` | EXACT | printed pointwise (`As.asksAll_of`, i.e. `RequiresAll` under `Nm + 1 <= w''`), which implies the family form `FamilyAskBounds` of the root (described in the remark); adds absolute convergence of both series (proved in print) | - |
| P7.S1.R02.rem | (remark) `FamilyAskBounds`, `AdmFam`, `rest0` | EXACT | - | - |
| P7.S1.R03 | `Formalism.MainNotions.G.al` | EXACT | - | - |
| P7.S1.R03.rem | (remark) `G.Excl`, `G.IsDist`, `WeilJacquetShalikaLaw.GainZero` | EXACT | - | - |
| P7.S2.R02.L1 | `ReciprocityTheory.ChartRestriction.L1.frobCong` | EXACT | stronger: Lean assumes an algebraic `x` with `x = jInv L`; printed proves `J` algebraic (P6.S2.R06a) | - |
| P7.S2.R02 | `GlobalTheory.ArtinClassCM.inertia_fixes` | EXACT | stronger: the root has the two hypotheses `hW` (Artin map to the class group) and `hC` (`ChebOmSt`); printed unconditional, with (i), (ii) of the proof in exactly the form of `hW`, `hC`, derived from A.4.1, A.4.2 (said in print) | - |
| P7.S2.R03.L1 | `ReciprocityTheory.ChartRestriction.L1.unit_point` | DEVIATION | not the statement of the root (scaled torsion points of an arbitrary lattice): an abstract lemma, the form of `torsUnit3`, `torsUnit2`, but restricted to coefficients in a finite extension of W (Lean: any ultrametric normed field with `‖2‖ = ‖3‖ = 1`, arbitrary coefficients; `unit_point`: arbitrary `mu` in `C_p`); (i) has no Lean counterpart among the roots | (ii) stated for all `A, B in C_p`; the hypothesis "finite extension F of W" moved into (i); remark "Ledger" after the proof |
| P7.S2.R03.L2 | `ReciprocityTheory.ChartRestriction.L1.kerProd` (`KerProdAt`) | EXACT | - | - |
| P7.S2.R03 | `ReciprocityTheory.ChartRestriction.L1.valDiv3` ((b): `valDiv2`) | EXACT | - | - |
| P7.S2.R04 | `GlobalTheory.Corev.CmTwoClosing.cmGoodModel_of_globalArtinReciprocity` (`CM2`, `IsGoodModel`) | EXACT | the root has the hypothesis `Published.GlobalArtinReciprocity`; printed unconditional with A.4.1 cited (said in print) | - |
| P7.S2.R05 | `GlobalTheory.T.isIntegralHondaLogarithmPair_shortWeierstrass` (`IntLog`; (b): `USerEq`; (c): `ZMap`) | EXACT | stronger: (b) adds the classical description over C (expansion of the Weierstrass function), by citation | - |
| P7.S2.R06 | `Formalism.L2.Th1.D.kurFrob` (`KurFrob`; (a) also `kurComplete`, `maxUnramified_residueAlgClosed_and_frobeniusLift`; (b): `SqrtKur`; (c): `EndOmega`) | DEVIATION | (a) stood under "p >= 5"; `KurFrob` and the two companions have `2 < l` only. (Printed "automorphism" and "isometric" are stronger than `KurFrob`: endomorphism; isometry is `Unr`; both by citation.) | "(This item holds for every prime p >= 3.)" added in (a) |
| P7.S2.R07 | `GlobalTheory.T.formalGroup_height_le_two_good_reduction` | EXACT | - | - |
| P7.S2.R08 | `GlobalTheory.T.heightTwo_formalGroup_unramified_multiplier` (`Unr`, `ResAlg`, `IntLog`) | EXACT | - | - |
| P7.S2.R09 | `GlobalTheory.HondaCM3.cm3` (`CM3`) | EXACT | - | - |
| P7.S2.R10 | `ReciprocityTheory.ChartRestriction.L1.cm4` (`CM4`; (b): `GenusOneModelExistsLattice`, `GenusOneModelExists`) | EXACT | (a) equal to `CM4`. (b) stronger: Lean asserts a genus-one datum with some Weierstrass transform of the base model; printed gives one of the form `(lambda_p^4 g_2, lambda_p^6 g_3)` (proved in print), and adds `p` prime to `N a'` (in Lean a clause of `At`) | - |
| P7.S2.R10.ledger | (remark) `CurveDict`, `AlgTAll`, `torsionTaylorAlgebraic_latticeExists_of_cm` | EXACT | - | - |
| P7.S3.R01 | `Formalism.InvariantFactorPaths.G7.Top.logRescale` (`LogRescale`; (c): `LogRescaleUnique`) | EXACT | (a) adds the closed formula for lambda (proved); (c) is `LogRescaleUnique` inside the setting of the lemma (Lean: any field with `p != 0`, any `varpi`; said in the proof) | - |
| P7.S3.R02 | `Formalism.InvariantFactorPaths.G7.factorialValuationLowerBound` (`FactorialLg`; `GammaIdentity`, `PiFactorial`) | EXACT | (c) has no Lean statement (said in print; assembled from R01, P7.S2.R09 and (a); argument read and found correct) | - |
| P7.S3.R03 | `Formalism.InvariantFactorPaths.G7.Top.dworkMv` (`DworkMv`; (b): `ExpIntegral`; (c): `SimeqRules`) | EXACT | - | - |
| P7.S3.R04 | `Formalism.InvariantFactorPaths.G7.class_multiplication` (`ClassMul`; `InClass`, `ClassChange`, `ClassSubst`, `ClassExp`) | DEVIATION | specialisation: Lean's class `InClass pp hh F` and the rules `ClassMul`, `ClassSubst` (any `pp`), `ClassChange` (`pp != 0`, `‖pp‖ <= 1`) have an arbitrary scalar `pp` (with `(0^i)^{-1} = 0`); printed for `pp = p` only | one paragraph added at the end of the statement (generality of the formalization, the junk case `pp = 0`, only `p` used) |
| P7.S3.R05 | `Formalism.InvariantFactorPaths.G7.g0F` (`Aser`, `Aser'`, `Gser`, `Gtot`, `hh1`; `OddLogRelation`, `IdentityB`, `FrobExprG`, `ValTable`, `RescaleExact`, `RescaleCore`) | EXACT | - | - |
| P7.S3.R08.L1 | `Formalism.InvariantFactorPaths.G7.LawSymm` ((a): `LawExists`, uniqueness clause) | EXACT | stronger: `IsLawOfLog` contains integrality of F; printed without it (proved in print) | - |
| P7.S3.R08.L2 | `Formalism.InvariantFactorPaths.G7.DivDeriv` | EXACT | - | - |
| P7.S3.R08.L3 | `Formalism.InvariantFactorPaths.G7.DeIntegral` | EXACT | - | - |
| P7.S3.R08.L4 | `Formalism.InvariantFactorPaths.G7.LemmaOne` | EXACT | stronger: Lean assumes `UnrOK` (`2 < p`, value group in `p^Z`, Frobenius lift); printed assumes a Frobenius lift only (proof read: neither is used) | - |
| P7.S3.R08.L5 | `Formalism.InvariantFactorPaths.G7.LemmaTwo` | EXACT | stronger, as L4 | - |
| P7.S3.R08.L6 | `Formalism.InvariantFactorPaths.G7.StepZero` | EXACT | stronger: explicit G (the average); F not assumed integral; `UnrOK` replaced by a Frobenius lift | - |
| P7.S3.R08.L7 | `Formalism.InvariantFactorPaths.G7.StepI` | EXACT | stronger, as L4 | - |
| P7.S3.R08.L8 | `Formalism.InvariantFactorPaths.G7.StepII` | EXACT | stronger: Lean also assumes `DivAB G` and `UnrOK`; printed without (D) and with a Frobenius lift (proof read: (D) is not used) | - |
| P7.S3.R08.L9 | `Formalism.InvariantFactorPaths.G7.StepH` | EXACT | stronger, as L4 | - |
| P7.S3.R08.L10 | `Formalism.InvariantFactorPaths.G7.StepIII` | EXACT | stronger: any ring endomorphism in place of `UnrOK` | - |
| P7.S3.R08.L11 | `Formalism.InvariantFactorPaths.G7.StepIV` | EXACT | stronger: Frobenius lift in place of `UnrOK` | - |
| P7.S3.R08 | `Formalism.InvariantFactorPaths.G7.Top.betaIsG` (`BetaIsG`, `UnrOK`, `IsLawOfLog`, `BetaHyp`) | EXACT | - | - |
| P7.S3.R10.L1 | `Formalism.InvariantFactorPaths.G7.TwoSums` (`OmOK`, `hhS`, `uS`, `zLin`, `sPos`, `sSub`, `hh1`) | EXACT | adds integrality of the substituted series (proved) | - |
| P7.S3.R10.L2 | `Formalism.InvariantFactorPaths.G7.ThmSCore` | EXACT | - | - |
| P7.S3.R10.L3 | `Formalism.InvariantFactorPaths.G7.CyclicPowerClassOfExpEquiv` | EXACT | - | - |
| P7.S3.R10 | `Formalism.InvariantFactorPaths.G7.theorem_s_uniform` (`ThmSUniform`) | EXACT | - | - |
| P7.S3.R11 | `Formalism.DworkPowerSeriesWeights.jet_pair_linearity` (`JetPairLin`; `jetPair_mul_X`, `jetPair_X_mul`, `JetPairingHasseIdentity`, `HasseDerivIntegralHomogeneous`, `HasseDegree`, `HasseDerivProdVanish`, `MinorHits`, `HitsCapPos`, `HitsColumnsPos`, `MinorProdDegree`) | EXACT | (d): Lean's truncated degree `d - sum beta` is printed with the case distinction; (f): Lean's letter type is arbitrary, printed finite | - |
| P7.S3.R12 | `Formalism.InvariantFactorPaths.G7.decomposition_of_hh` (`HhDecomp`; `zSub`, `aAof`, `dAof`, `aBof`, `dBof`, `bBof`) | EXACT | adds the bounds on the coefficients (proved) | - |
| P7.S3.R13 | `Formalism.InvariantFactorPaths.G7.TermBound_of` (`TermBound`) | EXACT | the root derives `TermBound` from `JetPairingHasseIdentity` and `HasseDerivIntegralHomogeneous` (R11 (c), (d)); printed is `TermBound` | - |
| P7.S3.R14 | `Formalism.InvariantFactorPaths.G7.Top.entryStar` (`EntryStar`, `EntryHyp`, `entryOp`, `deLoss`) | EXACT | - | - |
| P7.S3.R15 | `Formalism.InvariantFactorPaths.G7.Top.entry_a_one` (`EntryExcessBound`; (b): `EntryCappedBound`; (c): `EntryB`; `excessGain`, `gainG`, `dSet`, `oddT`) | EXACT | Lean's `tsum` is covered by the printed remark that the series converge | - |
| P7.S3.R16 | `Formalism.L2.Th1.D.kernelOfF` (`KernelOfF`, `F1`, `F2`, `IsMul`, `OwOK`, `TrDual`, `xOfZ`, `thetaInZ`, `sumE`, `frameJet`, `alG`, `capG`, `lsG`) | EXACT | - | - |
| P7.S3.R17 | `Formalism.MainNotions.DIV.Bridge.OneLetterJetKernel.tieFrame` (`TieFrame`, `KvalGe`, `Gxz`, `ColChoice`, `applyAt0`) | EXACT | - | - |

## Details: DEVIATION

### P7.S2.R03.L1 (torsion points of models with unit discriminant)

Lean line: `unit_point`, `torsUnit3`, `torsUnit2`, `Formalism.L2.Th1.E.scaled_torsion_point_of_add`.

First root (`RedValB.lean:14-19`):
`unit_point (L : PeriodPair) (l) [Fact l.Prime] (ι : ℂ ≃+* ℂ_[l]) (h5 : 5 ≤ l) (μ : ℂ_[l])
(hμ : μ ^ 12 * ι (L.g₂ ^ 3 - 27 * L.g₃ ^ 2) = 1) (hg2 : ‖μ ^ 4 * ι L.g₂‖ ≤ 1) (hg3 : ‖μ ^ 6 * ι L.g₃‖ ≤ 1)
(e N : ℕ) (he : e = 3 ∧ ‖μ ^ 4 * ι L.g₂‖ < 1 ∨ e = 2 ∧ ‖μ ^ 6 * ι L.g₃‖ < 1) (hlN : ¬ l ∣ N) (heN : ¬ e ∣ N)
(z : ℂ) (hz : z ∉ L.lattice) (hNz : (N : ℂ) * z ∈ L.lattice) : ‖μ ^ 2 * ι (L.weierstrassP z)‖ = 1`.
Here `L` is an arbitrary lattice, so the coefficients `μ^4 ι g₂`, `μ^6 ι g₃` are arbitrary elements of `C_l`.

Second and third roots (`TorsUnit3.lean:51-54`, `TorsUnit2.lean:13-16`):
`torsUnit3 (K : Type) [NormedField K] [IsUltrametricDist K] (g2 g3 : K) (h2 : ‖(2 : K)‖ = 1) (h3 : ‖(3 : K)‖ = 1)
(hg2 : ‖g2‖ < 1) (hg3 : ‖g3‖ ≤ 1) (hΔ : ‖g2 ^ 3 - 27 * g3 ^ 2‖ = 1) (n : ℕ) (hn : ‖(n : K)‖ = 1) (hen : ¬ 3 ∣ n)
(x y : K) (h : (shortW g2 g3).toAffine.Nonsingular x y) (hP : n • (Affine.Point.some x y h) = 0) : ‖x‖ = 1`
(and `torsUnit2` with `‖g2‖ ≤ 1`, `‖g3‖ < 1`, `¬ 2 ∣ n`); `shortW g2 g3` is `y^2 = x^3 - g2/4 x - g3/4`.

Printed before the audit: `F ⊂ C_p` a finite extension of W, `A, B ∈ F`, and then (i) integrality of torsion
points and injectivity of reduction on `E(F')`, (ii) `|X_P| = 1`. So (ii) is the statement of
`torsUnit3`/`torsUnit2` at `K = C_p`, but only for coefficients in a finite extension of W; `unit_point` (for an
arbitrary lattice) does not follow from it. The restriction was made for the printed proof (reduction theory
over complete discretely valued fields: AEC VII.2, VII.3), and it suffices for the two uses (proof of
P7.S2.R03 with `F = W(λ)`; P7.S2.R10 (a) with `F = W`).

Correction: the standing hypothesis is now `A, B ∈ C_p`; "A and B lie in a finite extension F of W" is the
hypothesis of (i) only; (ii) is stated without it, with a pointer to the remark. The printed proof covers (ii)
only when A, B lie in a finite extension of W; a remark "Ledger" (`rem:P7.S2.R03.L1.ledger`) after the proof
says so, records the generality of the three Lean statements, and names what remains: (ii) for `A, B ∈ C_p` not
contained in a finite extension of W. The uses in P7.S2.R03 and P7.S2.R10 (a) are unaffected (they are in the
covered case). Reported under `needs_proof_repair`.

### P7.S2.R06 (the CM multiplier at an inert prime), item (a)

First root (`StatementK.lean:32-35`): `KurFrob : ∀ (l : ℕ) [Fact l.Prime], 2 < l → ∃ σ : W →+* W, UnrOK W l σ ∧
∀ ζ, (ζ : ℂ_[l]) ∈ muPrime l → σ ζ = ζ ^ l`, with `UnrOK K p σ := p.Prime ∧ 2 < p ∧ ‖(p : K)‖ = p⁻¹ ∧
(∀ a ≠ 0, ∃ k : ℤ, ‖a‖ = p ^ k) ∧ ∀ a, ‖a‖ ≤ 1 → ‖σ a - a ^ p‖ ≤ p⁻¹`. Companions of (a):
`kurComplete : ∀ l, CompleteSpace W`, and `maxUnramified_residueAlgClosed_and_frobeniusLift : ∀ l, 2 < l →
ResAlg W ∧ ∀ σ, UnrOK W l σ → Unr W l σ` (`Unr` contains `∀ x, ‖σ x‖ = ‖x‖` and `‖x‖ < 1 → ‖x‖ ≤ ‖l‖`).
Printed: the theorem opens with "Let p ≥ 5 be a prime", so (a) was stated for `p ≥ 5`; Lean has `2 < l`
(a range). Items (b) (`SqrtKur`: `5 ≤ l`) and (c) (`EndOmega`: `5 ≤ l`) agree with the printed range.
Correction: "(This item holds for every prime p ≥ 3.)" at the beginning of (a). The printed proof of (a)
(citation of Serre, Local Fields) does not depend on `p ≥ 5`; no proof repair.
Also noted, not changed: (a) says "ring automorphism" and lists `|σy| = |y|`; `KurFrob` gives a ring
endomorphism, and the isometry is the clause of `Unr`. Both are stronger and classical (origin C, by citation);
(b) is stated, as in Lean, for every ring endomorphism with the Frobenius congruence.

### P7.S3.R04 (the class C(p, hh))

Roots (`OddLogRelation.lean:76-104`):
`InClass {K ι} [NormedField K] (pp : K) (hh F : MvPowerSeries ι K) : Prop := ∃ U : ℕ → MvPowerSeries ι K,
(∀ i, Integral (U i)) ∧ ∀ n, coeff n F = ∑ i ∈ range (n.degree + 1), (pp ^ i)⁻¹ * coeff n (hh ^ i * U i)`;
`ClassMul : ∀ K ι [NormedField K] [IsUltrametricDist K] (pp : K) (hh F V), constantCoeff hh = 0 → Integral V →
InClass pp hh F → InClass pp hh (F * V)` (first root, `class_multiplication`);
`ClassChange : ... (pp : K), pp ≠ 0 → ‖pp‖ ≤ 1 → ∀ hh Y F, constantCoeff hh = 0 → constantCoeff Y = 0 →
Integral Y → InClass pp hh F → InClass pp (hh + C pp * Y) F`;
`ClassSubst : ... [Finite ι] (pp : K) ..., InClass pp hh F → InClass pp (subst φ hh) (subst φ F)`;
`ClassExp` (with `pp = p`).
Printed: the class and (i) to (iii) for the scalar `p` only (the definition also requires `hh(0) = 0`, which
every Lean rule assumes). This is the case `pp = p` of the roots; the general scalar includes `pp = 0`, where
Lean's `(0 ^ i)⁻¹ = 0` for `i ≥ 1` makes the class the set of integral series (a totality convention).
Correction: one paragraph at the end of the statement: the formalization has an arbitrary element `p'` of K in
place of p ((ii), (iii) for every `p'`; (i) for `p' ≠ 0`, `|p'| ≤ 1`, with `hh + p'H`); for `p' ≠ 0` the printed
proofs apply verbatim (checked: (i) uses only that binomial coefficients are integers and that H and the `U_i`
are integral; (ii), (iii) are formal); for `p' = 0` the class is the set of integral series; only `p' = p` is
used in the paper (all 38 occurrences of the class macro in `sections/` have first argument p). No proof repair.

## Details: results marked EXACT as stronger or pointwise forms (Lean evidence)

### P7.S1.R01 and the Conventions of `P7_S1.tex`
Content compared with `IsResidueClassZero.lean:93-181, 395-398` and `DataHost.lean:24-38`
(`primeClass`: `p ∈ small` (prime factors of `QS`), `p = q`, `p = d`, `jacobiSym (-d) p = 1`, `psAt p = 1`, else
`inertClass`; `condN = QS * q * d`). `hP D p = iotaInv (Classical.epsilon (· ∈ frobSet D p)).2`: for p not a
prime `frobSet D p` is empty (no prime ideal lies over `span {p}`), which is the "unspecified fixed element"
of the printed parenthesis. Fault (d): in item (6) the letter t is the third rank (in `kappa_j`) and, in the
same item, an index of Top (`a_t`, `b_t`); likewise (5), (7). Part III has a sentence for this in its
Conventions (added in batch P3_b); `P7_S1.tex` had none. One sentence was added to its Conventions paragraph.

### P7.S1.R02
`rest0 {eps} (Fm : FamP eps) : FamilyAskBounds Fm`, with
`FamilyAskBounds Fm := ∀ K, K.Nonneg → ∀ C31 Ce Cm, 0 < C31 → 0 ≤ Ce → 0 ≤ Cm → ∀ X Y, AdmFam Fm K X Y C31 Ce Cm →
∃ x0, ∀ x ≥ x0, ∀ i, RequiresAll (X x i)` and `AdmFam := ∀ δ > 0, ∃ x0, 1 < x0 ∧ ∀ x ≥ x0, ∀ i, admitted ...`.
The proof body takes the last clause of the last admission condition (`hSz.2.2 : Nm D + 1 ≤ L.sc.w'' D.R.n`,
`TypePrimeSizeConds`) and applies `As.asksAll_of (X : Inst D L) (hSz : Nm D + 1 ≤ L.sc.w'' D.R.n) :
RequiresAll X`. Printed: `asksAll_of` (pointwise, rule C.1.2 of the blueprint), with `RequiresAll` unfolded
(`∀ a b, (∀ s ∈ TT, a s ≤ 2a) → (∀ s ∈ TT, 0 ≤ b s) → ∀ p prime, ∀ j ∈ Icc 1 m, ∀ s ∈ TT, askP ≤ askG ∧
askG ≤ askP + Nm * logb p (2a)`); the family form is in P7.S1.R02.rem, and agrees with `FamilyAskBounds`.

### P7.S2.R02, P7.S2.R04
`inertia_fixes (hW : ∀ E Ω ..., ∃ art : (Ω ≃ₐ[E] Ω) →* ClassGroup (𝓞 E), IsOpen art.ker ∧ (∀ A g, InertiaEl A g →
art g = 1) ∧ ∀ v A φ, LiesAbove A v → IsArithFrobenius A v φ → art φ = [v]) (hC : ChebOmSt) ... (hσ : InertiaEl B σ) :
σ x = x`; `cmGoodModel_of_globalArtinReciprocity (hA : Published.GlobalArtinReciprocity) : CM2`.
The printed theorems have no such hypotheses; the proof of R02 states (i), (ii) in the form of `hW`, `ChebOmSt`
(compared clause by clause: open kernel, value 1 on inertia elements of every valuation subring, class of v on
arithmetic Frobenius elements; finite S, open normal H containing the inertia outside S, a prime of prime norm
outside S, `σ⁻¹ φ ∈ H`) and derives them from Appendix A (A.4.1, A.4.2); both proofs end with a sentence saying
that these are hypotheses in the formalization. `LiesAbove`, `IsArithFrobenius`, `InertiaEl`, `HasCMBy`, `jInv`,
`MaximalUnramifiedExtension`, `IsGoodModel` agree with the printed definitions.

### P7.S2.R10 (b)
`GenusOneModelExistsLattice`: for `IsCurveIdeal D cc` (`cc ≠ ⊥`, `Coprime (absNorm cc) (2 d)`),
`δ^12 = discr (lamOf D cc 1)`, `5 ≤ p`, `InertK D p` (`jacobiSym (-d) p = -1`), `lam : Qbar →+* ℂ_[p]`:
`∃ cc' δ' (g : G1 p), IsCurveIdeal D cc' ∧ δ'^12 = discr (lamOf D cc' 1) ∧ lamOf D cc' δ' = lamOf D cc δ ∧
g.lam = lam ∧ At D cc' δ' g ∧ ModelOverW g.lam g.abelian₂ g.C ∧ LTIso g`. Unfolded: `At` contains
`Coprime (absNorm cc') p`, `g.abelian₂ = lamOf D cc' δ'` and `g.Ok` (`IsModelU`: integral coefficients and
`‖Δ‖ = 1`); `ModelOverW`: coefficients of `g.C • wModel` in `Wp p` (the closed subring generated by the roots of
unity of order prime to p, i.e. `O_W`; `range_wToC`); `wModel lam Λ = ⟨0,0,0, lamC lam (-g2 Λ / 4),
lamC lam (-g3 Λ / 4)⟩` with `lamC lam x = 0` for x not algebraic (the printed statement asserts
`g_2(Λ), g_3(Λ) ∈ Qbar`, so the convention is not invoked); `LTIso g`: a unit `ep` and a series `th` over the Witt
vectors with `logF(th) = ep · g.l`, `logF = Σ p^{-j} X^{p^{2j}}`, `g.l = flog g.W g.wq`. Printed (b1), (b2) give
this datum for the scaling `(λ_p^4, λ_p^6)`, a particular variable change; the last sentence of (b) is
`GenusOneModelExists` (`datum_exists_coprime`).

### P7.S3.R08.L1, L4 to L11
`UnrOK K p σ := p.Prime ∧ 2 < p ∧ ‖(p : K)‖ = p⁻¹ ∧ (∀ a ≠ 0, ∃ k : ℤ, ‖a‖ = p ^ k) ∧ ∀ a, ‖a‖ ≤ 1 →
‖σ a - a ^ p‖ ≤ p⁻¹`; `IsLawOfLog p F := constantCoeff F = 0 ∧ Integral F ∧ cob F (lgF K p) = 0`.
`LemmaOne`, `LemmaTwo`, `StepI`, `StepH` assume `[CompleteSpace K]`, `UnrOK K p σ`, `IsLawOfLog p F`;
`StepZero`, `StepII`, `StepIII`, `StepIV` assume `UnrOK` without completeness; `StepII` assumes in addition
`DivAB G` and `‖c‖ ≤ 1`. The printed lemmas assume "σ a Frobenius lift" (the last clause of `UnrOK`; `p` prime
and `|p| = p^{-1}` are the conventions of the section), completeness exactly where Lean has it, and F integral
exactly where it is used (L3, L4, L5, L7, L8, L9; not in L1, L6). Dropped relative to Lean: `2 < p` and the
value group (all of L4 to L11), integrality of F (L1, L6), `DivAB G` (L8), any condition on σ beyond being a ring
endomorphism (L10). Checked in the printed proofs: L4 uses Lucas and Kummer (valid for p = 2) and completeness,
no discreteness; L8 applies Dwork's lemma to `δ_F G ≃ 0` and L2 to `G^σ - σ(c) L(X) g_0(Y)` and never uses (D);
L10 compares the coefficients of `X Y^{p^{2i+1}}` only. The theorem P7.S3.R08 itself is printed with all
clauses of `UnrOK` (`p > 2`, `|α| ∈ p^Z`), as `BetaIsG`; its remark (2) says which are not used.

### P7.S3.R13
`TermBound_of (h1 : JetPairingHasseIdentity) (h2 : HasseDerivIntegralHomogeneous) : TermBound`; the two
hypotheses are P7.S3.R11 (c), (d) (`Top.e_one_identity`, `Top.e_one_integral`). Printed: `TermBound`, compared
clause by clause (`e.degree + dQ = D` is printed as "homogeneous of degree D - |e| ≥ 0").

## Totality conventions met in this batch (all handled in print)

- `Real.logb p y` at `p ≤ 1` (P7_S1 Conventions: read as 0); `tsum` of a non-summable family (P7_S1 Conventions;
  P7.S3.R15: convergence stated); `⌈·⌉₊`, `⌈·⌉.toNat` (P7.S1.R03 (5), (8): `ceil_+`, `max(0, S_v)`).
- `hP D p` for p not prime (`Classical.epsilon` on an empty set): P7.S1.R01 (2), P7.S1.R03 preamble.
- `lamC` outside `Qbar` (P7.S2.R10 (b): algebraicity asserted and proved).
- `hasseDir` degree `d - Σ β` in naturals (P7.S3.R11 (d): case distinction printed).
- `capG = colN - alG`, `lsG = Σ hts - alG`, `min(h,i) - #(...)` in naturals (P7.S3.R16: no truncation occurs;
  the last one is remarked in print).
- `InClass 0 hh F` (P7.S3.R04: now stated).
- `mvExp`, `MvPowerSeries.subst`, `PowerSeries.subst` outside their domain: every Lean statement of the batch
  that uses them carries the hypothesis "constant term 0" (and finiteness of the variable set where needed), and
  so does the printed one.

## Notes not affecting a verdict

- P7.S3.R15, R16 use `π(s)` for the parity of a letter and `[N] = {0, ..., N-1}`; P7.S3.R11 to R14 use
  `[N] = {1, ..., N}`. Each file says so; the Lean index types are `Fin N` throughout.
- P7.S3.R16: the letter i is the row index inside the determinants and the integer of `N_i(h,I)` in (3)
  (bound in both places).
- P7.S3.R02 writes `γ_p = p/(p^2-1)`; P7.S1.R03 writes `ϖ_p` for the same number (Part III notation), and
  Section 3 uses `ϖ` for an element with `ϖ^{p^2-1} = p`. Different sections; no statement uses both.
