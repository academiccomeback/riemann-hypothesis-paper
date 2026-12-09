# Statement audit, batch CL7_a (30 Nov 2026)

Scope: the 43 results of Part 7 that the closing editor changed or added on 30 Nov 2026
(reports in `reviews/closure/<key>.closure.md`), in the nine files

`sections/P7_S2.tex`, `P7_S5_a.tex`, `P7_S5_b.tex`, `P7_S5_c.tex`, `P7_S5_d.tex`, `P7_S5_e.tex`,
`P7_S6_b.tex`, `P7_S6_c.tex`, `P7_S7_b.tex`.

Nothing outside the listed results was touched. Source of truth: the Lean archive
`lean-archive/lean/src` (read through `analysis/rhq.py`, `analysis/rhx.py`).

## Rubric

Same as `audit_P7_c.md`.

- EXACT: the statement of the first Lean root; or its instance at the setting fixed in the section
  (working field, the Weierstrass formal group), or a composite with companion roots named on the
  `\Lean` line, the relation being said in the text; or a stronger form proved in the text.
- DEVIATION: differs from the first root but is true (a conjunct of the root lost and printed nowhere,
  a part of the root, a hypothesis different from Lean's, a disclosure that misdescribes the Lean statement).
- WRONG: false, ill-defined, or not what Lean proves.

## Totals

| audited | EXACT | DEVIATION | WRONG | NOT CHECKED |
|---|---|---|---|---|
| 43 | 38 | 5 | 0 | 0 |

Statement text edited in 4 results (P7.S5.R07.L15, P7.S5.R07.L17, P7.S5.R11.P1, P7.S5.R13.L12);
one status note after a proof made precise (P7.S7.R38.L19); one Ledger remark added
(`res:P7.S5.R07.L17.ledger`); one unit needs proof repair (P7.S5.R07.L17).

## Builds (after the edits)

| file | build name | pages | undefined control sequences | multiply defined labels | undefined references (other files) | overfull > 10pt |
|---|---|---|---|---|---|---|
| P7_S5_a | P7_S5_a_audit | 31 | 0 | 0 | 16 | 0 |
| P7_S5_c | P7_S5_c_audit | 23 | 0 | 0 | 89 | 4 (max 26pt, all present before the edit) |
| P7_S5_d | P7_S5_d_audit | 19 | 0 | 0 | 118 | 0 |
| P7_S7_b | P7_S7_b_audit | 27 | 0 | 0 | 3 | 10 (max 62pt, same list as in P7_S7_b_close) |

P7_S2, P7_S5_b, P7_S5_e, P7_S6_b, P7_S6_c: not edited (byte-identical to the copies taken before the audit),
not rebuilt. Copies of all nine files as they were before this audit:
`build/scratch_audit_CL7_a/orig/`.

## Table

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P7.S2.R10 | `ReciprocityTheory.ChartRestriction.L1.cm4` | EXACT | nothing; (a) is `CM4`; the remark's claims hold (`torsionTaylorAlgebraic_latticeExists_of_cm`); the cited P6.S2.R08 (iii), P7.S5.R20.D1 (d), P7.S5.R20.L1 (4), P7.S5.R19.D3 exist and say what is used | none |
| P7.S2.R03.L1 | `ReciprocityTheory.ChartRestriction.L1.unit_point` | EXACT | nothing; (ii) is `torsUnit3`/`torsUnit2` at K = C_p and gives `unit_point`; (i) is classical, first half = `Formalism.ELL.TorsionIntegral`; the four Lean names added by the closing editor exist | none |
| P7.S5.R07.L12 | `Formalism.L2.Th1.E.IsTransSys` | EXACT | definition; matches `IsTransSys`, `IsShiftSys` field by field | none |
| P7.S5.R07.L13 | `Formalism.L2.Th1.E.Power.closed` | EXACT | composite of the roots on the line (RootInt, GaussMul, ParSumTwo, NonsingNorm, UnitDiff, UnitPsi2, UnitKap, FacShape); each part matches | none |
| P7.S5.R07.L14 | `Formalism.L2.Th1.E.transUnit` | EXACT | nothing (`TransUnit`, `TransGauss`) | none |
| P7.S5.R07.L15 | `Formalism.L2.Th1.E.shiftPtsInt` | DEVIATION | (a) printed for C_p only; the parenthesis said that Lean states (a) "for every field of characteristic 0 with an ultrametric absolute value": Lean has no characteristic hypothesis | parenthesis corrected (D1) |
| P7.S5.R07.L16 | `Formalism.L2.Th1.E.analytic_translate_system_model` | EXACT | nothing (`AnalyticSysW`; the similarity relation and the orders of the roots of unity checked) | none |
| P7.S5.R07.L17 | `Formalism.L2.Th1.A.bridgeCurve3` | DEVIATION | first conjunct of `CurveHyp3` (the identity for the derivative of the Weierstrass function at log_W) omitted and stated nowhere, though used in the proofs of L18, L19 | conjunct added to the statement; remark "Ledger" after the proof; proof repair needed (D2) |
| P7.S5.R07.L18 | `Formalism.L2.Th1.B.first_level_all_formal_groups` | EXACT | instance at W of part (i)(b) of the root (printed in full as A.8.4 (i)), said in the text; (a) trivial, (c) from (Bil) by R08.L1 (a) | none |
| P7.S5.R07.L19 | `Formalism.L2.Th1.B.beESim` | EXACT | composite at W (`BeESim`, `TwoHyp`, `Crv2.twoHyp`, `DiffPh`, `BridgeTwoMore`); the formula for the constant checked | none |
| P7.S5.R07.L20 | `Formalism.L2.Th1.B.phENorm` | EXACT | disclosed instance (`PhENorm`, `IsFibreZ`, `Th0Isogeny`); explicit product formula checked against `PhENorm_of` | none |
| P7.S5.R07.L21 | `Formalism.L2.Th1.B.Split.split_vanishing_at_two` | EXACT | disclosed composite at C_2 with `TwoAdicScalars` | none |
| P7.S5.R08.L6 | `Formalism.L2.Th1.A.bridgeCurve` | EXACT | third clause of `CurveHyp`; clauses 1 and 2 are P7.S5.R07.L4 (a), (b), said in the text | none |
| P7.S5.R08.L7 | `Formalism.L2.Th1.B.parO` | EXACT | printed in the stronger explicit form exp(-par phi) = -c, proved in the text | none |
| P7.S5.R08.L8 | `Formalism.L2.Th1.B.cube` | EXACT | Lean: norm of 2 equal to 1; print: 1/2 in R, proved in the text | none |
| P7.S5.R05.L13 | `Formalism.L2.Th1.G.CurveJetsUnram` | EXACT | statement unchanged since `audit_P7_c`; only the proof changed; the cited P7.S5.R05.L7, L8, P7.S5.R07.L14, L16 exist and give what is used | none |
| P7.S5.R11.L9 | `Formalism.L2.Th1.D.first_level_curve_holds` | EXACT | instance at the completion of the maximal unramified extension, p at least 5, of a root stated for every ultrametric field and l > 2; said in the text | none |
| P7.S5.R11.L10 | `Formalism.L2.Th1.D.BrC.all` | EXACT | nothing (`SecondLevelOfNorm`, `UnrOK`) | none |
| P7.S5.R11.L11 | `Formalism.L2.Th1.D.biextension_hypotheses_of_level_one` | EXACT | nothing (`BHyp`, `OwOK`; neither (F2) nor (TD) assumed, as in Lean) | none |
| P7.S5.R11.L12 | `Formalism.L2.Th1.C.hyperbolic_sum_identity` | EXACT | nothing | none |
| P7.S5.R11.L13 | `Formalism.L2.Th1.Top.HypShape_of` | EXACT | nothing | none |
| P7.S5.R11.L14 | `Formalism.L2.Th1.D.b0` | EXACT | Lean allows the two tensor degrees to be 0, print has them at least 1 (the case used; note N1) | none |
| P7.S5.R11.L15 | `Formalism.L2.KerInert.orthBasisExists_of` | EXACT | the two hypotheses of the root are discharged by roots on the line, as in `hostAt_inert` | none |
| P7.S5.R11.P1 | `GlobalTheory.KerStd.HostInert.hostAt_inert` | DEVIATION | hypothesis (c) quantified over integral models "with unit discriminant"; Lean (`IsModel`) and the paper's own definition P7.S5.R20.D1 (a) have discriminant equal to 1 | (c) corrected (D3) |
| P7.S5.R11 | `GlobalTheory.T.admissibleKernelSeries_inertPrime_nonConjugateFrobenius` | EXACT | changed only by a citation of P7.S5.R11.LG, which exists and gives what is said | none |
| P7.S5.R11.LG | (remark, no Lean line) | EXACT | every object defined in the paper; the five Lean names it gives as references exist; none stands in for a definition | none |
| P7.S5.R11.R1 | (remark, no Lean line) | EXACT | cites P7.S5.R20.L1 (3) to (5) and its ledger, which exist and match | none |
| P7.S5.R13.L12 | `GlobalTheory.EigenGenerator.norm_generator_eq_one` | EXACT | mathematics as in Lean (with `norm_dgen_eq_one` for the last sentence); but rho and s were each used with two meanings inside the statement | bound letters renamed (note N2) |
| P7.S5.R13.L13 | `GlobalTheory.T.integral_jets_realPlace_local_bases` | EXACT | nothing (`JetsIntegral`, `IsDgen`, `BasR`) | none |
| P7.S5.R13.rem | (remark, no Lean line) | EXACT | objects defined in the proof of P7.S5.R13; the sentence about the formalization agrees with `at_of_true_columns` | none |
| P7.S5.R19 | `GlobalTheory.T.tuplesHaveLocalModels_at_constructedPoint_over_trueColumns` | EXACT | (b)(2) compared with `SysTw`, `ErrDefs`, `lowS` clause by clause | none |
| P7.S5.R19.L12 | `GlobalTheory.T.local_model_bound_place_over_second_embedding` | EXACT | Lean hypothesis `OrbitLetterBoundsAll 11 1` is P7.S4.R09, discharged, said in the proof; `CLarge`, `BeProp`, `errF` match | none |
| P7.S6.R12.L4 | `GlobalTheory.LvT.TrueStep0.uop_mem` | EXACT | nothing (`uop_mem` without the hypothesis I.Ok, `uop_eCls0`, `nm_eCls0` with it, as printed) | none |
| P7.S6.R12 | `GlobalTheory.T.levelPrimeColumnValuations_bundlePoints_overColumns` | EXACT | statement unchanged since `audit_P7_d`; the proof of (c) now cites P7.S6.R15.L8, which exists and gives what is used | none |
| P7.S6.R15.L6 | `GlobalTheory.PeriodClassSum.pairBDualK` | DEVIATION | only one implication of the first of the two equivalences of the root; said accurately in the statement | none: statement kept, relation to the root stated in it (D4) |
| P7.S6.R15.L7 | `Formalism.L2.Ker.int_brOne` | EXACT | Lean also covers n = 0; the letter b is used for the exponents and for the map (notes N3, N4) | none |
| P7.S6.R15.L8 | `GlobalTheory.Fc.Cv.view_at_built` | EXACT | nothing (`ColView`: jets, rowInt, tw_eq, tup) | none |
| P7.S6.R15.L3 | `GlobalTheory.PairAtClass.pair_integral` | EXACT | nothing; the dual-lattice hypothesis (Du) is no longer assumed, as in Lean | none |
| P7.S7.R38.L17 | `Formalism.CountingSumsFrames.GlX.span_hw` | EXACT | nothing (with `exists_pi`, `exists_theta`, `cas_lt`, `GlW.inj_of`, `Cas_gS`) | none |
| P7.S7.R38.L18 | `Formalism.GM.extendBijOn` | EXACT | Lean: any frozen index and any r; print: the last index and r at least 2, the setting of the section (note N5) | none |
| P7.S7.R38.L19 | `Formalism.InvariantFactorPaths.PW.Top.dischargeP` | DEVIATION | only the case "all columns" of `HypP`; the status note said so but placed the lemma inside the first clause only | status note made precise (D5) |
| P7.S7.R38.L12 | `Formalism.GM.DimensionMonotonicity.highest_weight_dim_monotone` | EXACT | statement unchanged (diff with the pre-closure text empty) | none |
| P7.S7.R38.L13 | `Formalism.InvariantFactorPaths.MC.partner_condition_holds` | EXACT | statement unchanged (diff with the pre-closure text empty); composite with `DischargeP`, `DischargeW` | none |

## Details: the five deviations

### D1. P7.S5.R07.L15 (`P7_S5_a.tex`), fault kind (b): disclosure that misdescribes Lean

Lean, `Formalism/LocalToGlobal/TorsionIntegrality/TorsionTranslationPowers/StatementS.lean:26-32`:

```
def ShiftPtsInt : Prop :=
  ∀ (K : Type) [NormedField K] [IsUltrametricDist K] [DecidableEq K] (W : WeierstrassCurve K),
    IntCurve W → ∀ (A : AddSubgroup W.toAffine.Point) [Finite A], ‖(Nat.card A : K)‖ = 1 →
    ∀ (S : W.toAffine.Point), S ∉ A → S + S = 0 → ‖px W S‖ ≤ 1 → ‖py W S‖ ≤ 1 → ...
```

There is no `CharZero`. The print states (a) over C_p and added "(The formalization states (a) for every field of
characteristic 0 with an ultrametric absolute value.)". The statement is a true special case; the parenthesis was false
about Lean.

Change: the parenthesis now reads "(The formalization states (a), like (b), for every field with an ultrametric
absolute value; it is stated here for C_p, the case used, because the proof below rests on P7.S5.R07.L4 (e).)".
The proof is not affected.

### D2. P7.S5.R07.L17 (`P7_S5_a.tex`), fault kind (c): a conjunct of the first root dropped

Lean, `.../WeierstrassTwoTorsion/StatementR.lean:17-21` and `.../FrobeniusFibreCurves/LawDifferenceThree.lean:63-73`:

```
def BridgeCurve3 : Prop :=
  ∀ (K : Type) [NormedField K] [IsUltrametricDist K] [CharZero K] (W : WeierstrassCurve K),
    IntModel W → Formalism.L2.Th1.B.CurveHyp3 (fgl W) (logSer W) (wpReg W) (xS W) W.a₁ W.a₃

def CurveHyp3 (F) (l P ep : PowerSeries K) (a1 a3 : K) : Prop :=
  X ^ 3 * (-2 + l ^ 3 * subst l (derivative K P)) = l ^ 3 * (-2 * ep + C a1 * X * ep + C a3 * X ^ 3) ∧
    ∃ e : MvPowerSeries (Fin 3) K, Integral e ∧ constantCoeff e = -1 ∧
      det (of fun j => ![X j ^ 3, X j * at1 j ep, -at1 j ep]) = e * F3 F * (X 0 - X 1) * (X 0 - X 2) * (X 1 - X 2)
```

The print had the second conjunct only (the determinant relation). The first conjunct is the identity
wp_W'(log_W X) = 2y(X) + a_1 x(X) + a_3 in the cleared form above; in Lean it is
`Formalism.L2.Th1.A.weierstrass_p_prime_unit : WpPrimeInU` (`StatementR.lean:12-16`), stated for every field of
characteristic 0 and every Weierstrass curve, with no integrality hypothesis. It was printed in no other result, and
the proofs of P7.S5.R07.L18 and L19 use it in passing.

Change: the identity was appended to the statement, in the Laurent form and in the cleared power-series form of Lean,
with the remark that it needs no condition on the a_i. The printed proof proves only the determinant relation, so a
remark "Ledger" (`res:P7.S5.R07.L17.ledger`) was placed directly after it: it says what is not proved and what the
proof still has to cover (differentiate P7.S5.R07.L4 (b); show that omega_W dX of P7.S5.R07.L2 (a) is the expansion of
dx/(2y + a_1 x + a_3)). The proof was not rewritten. Reported under needs_proof_repair.

The print states the determinant relation for an arbitrary subring R of a field of characteristic 0 (Lean: the unit
ball of an ultrametric field); this is the stronger form, covered by the printed proof, and was left.

### D3. P7.S5.R11.P1 (`P7_S5_c.tex`), fault kind (b): hypothesis different from Lean's

Lean: hypothesis (c) of `hostAt_inert` is `IntInert`, built on `IntFirst`/`DictInt`, which quantify over changes of
variables C with `Formalism.MainNotions.TaylorLogMetric.IsModel lam Λ C`
(`.../IsDiscriminantTwelfthRootOfIdealLattice.lean:187-191`):

```
def IsModel (lam : Qbar →+* ℂ_[p]) (Λ : AddSubgroup ℂ) (C : WeierstrassCurve.VariableChange ℂ_[p]) : Prop :=
  let W := C • wModel lam Λ
  IsIntP W.a₁ ∧ IsIntP W.a₂ ∧ IsIntP W.a₃ ∧ IsIntP W.a₄ ∧ IsIntP W.a₆ ∧ W.Δ = 1
```

The print said "every integral model of the curve C/Λ over C_p with unit discriminant". That is a wider class
(Lean's `IsModelU`, norm of the discriminant equal to 1, is a different notion), so the printed (c) was a stronger
hypothesis than the statement (Int) of P7.S5.R20.D1 (c) that it is said to be, and than what P7.S5.R20.L1 supplies;
the proposition as printed was true but weaker than the root, and its hypothesis did not match the cited definition
(P7.S5.R20.D1 (a): "the discriminant of W is equal to 1").

Change: "with unit discriminant" replaced by "with discriminant equal to 1 (an integral model of Λ in the sense of
P7.S5.R20.D1 (a))". The proof is not affected.

### D4. P7.S6.R15.L6 (`P7_S6_c.tex`): part of the first root, accurately disclosed; kept

Lean, `Formalism/LocalToGlobal/Columns/CoefModB.lean:106-111`:

```
def PairBDualK : Prop :=
  ∀ (K) [Field K] [NumberField K] (ι) [Fintype ι] (n : ℕ) (lam : ι → DomWeight n)
    (M : ι → Submodule (𝓞 K) (Fin n → K)), (∀ τ, Submodule.IsLattice K (M τ)) → ∀ x : VV K lam,
    (x ∈ delK lam (fun τ => dualFr (M τ)) ↔ ∀ y ∈ nabK lam M, pairBK lam x y ∈ (1 : Submodule (𝓞 K) K)) ∧
    (x ∈ nabK lam (fun τ => dualFr (M τ)) ↔ ∀ y ∈ delK lam M, pairBK lam x y ∈ (1 : Submodule (𝓞 K) K))
```

The print states the implication from left to right of the first equivalence (the pairing of the dual Weyl lattice
of the dual lattices with the Weyl lattice is integral), plus the lattice property of the transported lattices
(`tauLatLattice`). The statement itself says: "The first assertion is the implication from left to right in the first
clause of the first Lean name below, whose two clauses are equivalences; only this implication is used." This is
accurate and the printed proof covers what is printed. Following the precedent of `audit_P7_i` (statement kept,
relation to the first root stated), nothing was changed. The converse implications and the second clause are not
stated in the paper; they are not used by the audited results.

### D5. P7.S7.R38.L19 (`P7_S7_b.tex`): part of the first root; disclosure made precise

Lean, `Formalism/ThetaLogCoordinates/TraceIsometryWeights/StatementF.lean:8-10` and `Formalism/MahlerMeasure/StatementT.lean:7-14`:

```
def DischargeP : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (N r : ℕ) (LL : Letters N) (ρ : Fin r) (e1 : ℕ), kapC p r LL.total ≤ e1 → HypP p LL ρ e1

def HypP (p) {N r} (LL : Letters N) (ρ : Fin r) (e1 : ℕ) : Prop :=
  (∀ j ≤ N, ∀ Cs : Finset (Fin r), (Cs = univ ∨ Cs = univ.erase ρ) → ∀ T, CsSaturated Cs T →
    ∃ P, IsTypeProj p LL j Cs T P ∧ (∀ F G, fock p (P F) G = fock p F (P G)) ∧
      ∀ F ∈ PolZ p r LL, ((p : ℚ_[p]) ^ e1) • P F ∈ IntPol p (Fin N × Fin r)) ∧
  (∀ j j' Cs Cs' T T' P P', j ≤ j' → Cs' ⊆ Cs → (Cs = univ ∨ Cs = univ.erase ρ) → (Cs' = univ ∨ Cs' = univ.erase ρ) →
    IsTypeProj p LL j Cs T P → IsTypeProj p LL j' Cs' T' P' → P ∘ₗ P' = P' ∘ₗ P)
```

The lemma states, for the column set "all columns" only, existence, self-adjointness and the bound (first clause)
and the commutation (second clause). The case `Cs = univ.erase ρ` of both clauses is not stated. The status note
after the proof said that the lemma is "the case all columns of the first clause" of the hypothesis: inaccurate, since
the lemma also contains the commutation of the second clause, and silent on what the second case is.

Change: the status note now names `HypP`, says that (i) to (iii) are its first clause and the commutation its second,
and says what the omitted case is (projectors formed with the operators and weights for indices different from one
fixed index, in this section the last one, for sets T depending only on those coordinates), and that it is not
stated. The lemma text was not changed. The integrality (iii) remains "proved in the formalization, not in this
paper" (entry (3) of `res:P7.S7.R38.Ledger`), as before; no new proof gap arises from this audit.

## Notes on results judged EXACT

- N1. P7.S5.R11.L14: Lean (`Formalism.L2.Th1.D.B0`) takes the two tensor degrees in the natural numbers, zero
  allowed; the print has them at least 1. Restriction to the case used; no totality convention is involved. Left.
- N2. P7.S5.R13.L12: in the statement, rho was bound twice ("containing sigma_rho(E) for every rho in Pl, rho in Pl
  and s ...") and s denoted first one generator, then the family (s_rho). Fault kind (d). Renamed the bound index to
  rho' and the embeddings of the last sentence to lambda'; the family is now written (s_rho')_rho'. Meaning unchanged
  (checked against `norm_generator_eq_one` and `norm_dgen_eq_one`).
- N3. P7.S6.R15.L7: `Formalism.L2.Ker.int_brOne` has hypotheses `Interlace` and `SameShift`, where
  `SameShift := sg.detShift = lam.detShift` and `detShift := if 0 < N then w (N-1) else 0`. So Lean also covers
  n = 0, where the condition reads lambda_1 = 0 by the convention for the empty weight. The print assumes n at least 1,
  where "sigma_n = lambda_N" is exactly `SameShift`. The convention is not carried into the print and the dropped
  case (n = 0) is not used. Left.
- N4. P7.S6.R15.L7, fault kind (d), NOT FIXED: the letter b denotes the exponents b_s = lambda_s - sigma_s (and the
  multi-index in x^b_last, F^(b)) and also the standard branching map b_{lambda,sigma}. The two are told apart by
  their indices, so the statement is not ambiguous, but the letter is reused inside one statement. A renaming would
  have to change either the map symbol, which is used outside the audited results (P7_S6_c.tex lines 236, 238, 268,
  out of scope for this batch), or the exponents, which occur about 25 times in the printed proof. Left for the
  editors (style rule W6: new notation is proposed, not introduced locally).
- N5. P7.S7.R38.L18: Lean (`Formalism.GM.M.FreezeBij` and companions) freezes an arbitrary index rho in Fin r; the
  print freezes the last index and assumes r at least 2, the setting fixed in the section. Left.
- N6. P7.S5.R19.L12 uses rho(v,s) and rho_z, the notation of P3.S4.R08a (A2)(c); pre-existing paper notation, left.
- N7. P7.S5.R07.L18, L19, L20, L21 and P7.S5.R11.L9 are instances (at the Weierstrass formal group, at C_2, at the
  completed maximal unramified extension) of roots stated for general formal-group data; in each the text says so
  and the general statement is printed elsewhere (A.8.4) or is the root named.

## Needs proof repair

| file | unit | issue |
|---|---|---|
| P7_S5_a | P7.S5.R07.L17 | the statement now contains the identity wp_W'(log_W X) = 2y(X) + a_1 x(X) + a_3 (first clause of `Formalism.L2.Th1.B.CurveHyp3`, Lean proof `Formalism.L2.Th1.A.weierstrass_p_prime_unit`); the printed proof derives only the determinant relation. Remark `res:P7.S5.R07.L17.ledger` placed after the proof says what remains. |

## Not checked

Nothing in scope was left unchecked. Outside the scope and not examined: the proofs of the audited results beyond
what was needed to judge a "stronger form proved in the text" or a citation; every result of the nine files not in
the list.
