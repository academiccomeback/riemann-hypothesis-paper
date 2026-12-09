# Statement audit, batch P7_i

Files: `sections/P7_S7_j.tex` (the local operator system, unit P7.S7.R41a), `sections/P7_S7_k.tex` (units P7.S7.R41b,
P7.S7.R41c), `sections/P7_S8.tex` (units P7.S8.R08, P7.S8.R09).
Method: for every numbered result (`\label{res:<id>}`; the remarks that carry a `res:` label are not results and were
read only where they document a difference) the printed statement was compared with the Lean statement of the first
root of its `\Lean` line (`rhq.py sig/src`, direct reads of `DataG.lean`, `DataGChain.lean`, `FormalGroupSystem.lean`,
`WeilJacquetShalikaLaw.lean`, `StatementC.lean`, `WindowSettingSatisfiable.lean` and others), unfolding the structures
and definitions it uses. Proofs were read only to decide what a statement means or whether a printed strengthening is
covered.

Convention for the verdicts: EXACT also covers (i) a printed form that is stronger than the Lean root and proved in the
text (said which), and (ii) sub-clauses stated on a smaller range than a secondary root when every object of the paper
is defined only on that range (noted in the row). DEVIATION and WRONG are as in the assignment.

Totals: 33 results; 27 EXACT (11 of them in a stronger or explicit form); 5 DEVIATION; 1 WRONG (ill-defined on part of
its range); 5 statements corrected, 1 result annotated without change of its statement (R41a.L8); 1 result needs a
(trivial) proof repair, Ledger added (P7.S8.R09.L5). Three results have parts marked NOT CHECKED (P7.S8.R08,
P7.S8.R09.L4, P7.S8.R09.L6; see the end). All three files recompile (`P7_S7_j_audit`, `P7_S7_k_audit`, `P7_S8_audit`:
OK, 0 undefined control sequences, 0 multiply defined labels).

## Table

| id | first Lean root | verdict | what differed | what was changed |
|---|---|---|---|---|
| P7.S7.R41a.D1 | `Formalism.MainNotions.FormalGroupSystem.Sys` (+ `G.GAtP`, `Places`, `Fills`, `Levels`, `Chain`, `Level`, `Std`, `OmBasis`, all numbers of `section Numbers`) | EXACT | every field and derived object agrees ((a)-(l)); conventions `0^n=0`, `v_p(0)=0`, `N_{-1}=N_0`, `lamI=0` off range, `tsum` are stated in the text or in D1.rem | none |
| P7.S7.R41a.D2 | `...FormalGroupSystem.Pend` (+ `Sys.colExp`, `Sys.PI`, `Pend.LowAt`, `Pf.LowAtI`, `Pf.EntB`) | WRONG (ill-defined) | `Sys.colExp` is a truncated subtraction on naturals; the text printed `min(ht,i_0) - #{...}` as an integer, which is negative for non-injective column choices and then gives `p^{negative}` in `Z[x][z]` (fault (a)) | truncation stated, with the reason why it is harmless (then `fac=0`) |
| P7.S7.R41a.D3 | `...FormalGroupSystem.admitted` (13 clauses) | DEVIATION | (A4): Lean has `cK ∈ Oc ∧ cK⁻¹ ∈ Oc` with `0⁻¹=0`, so `c_K=0` is admitted; the text required an invertible `c_K` (fault (a)). (A5): Lean is `∀ v, ∀ j<mm, ∃ u u', ... ∀ La La'`; the printed clause left the scope of `Λ,Λ'` to the preamble (quantifier order) | (A4) reworded; (A5) quantifiers made explicit |
| P7.S7.R41a.L1 | `...Pf.pKc_ne` | EXACT (stronger in (b)) | (b) is printed without the hypothesis `IsFractionRing O Kf` of `vGeK_mul`, `vGe_smul`, `vGe_mono`; covered (case `e_O=0`: all exponents 0; case `e_O≥1`: (a)). (e) only at levels `j+1` (`descent` holds at every level) | none |
| P7.S7.R41a.L2 | `...Pf.tm_fin` | EXACT | (a) for lattices only (`tm_fin`: any submodule; no edges otherwise); `T_{v,0}F=F` for equivariant `F` (`Tm_zero`: `F ∈ FQ`), proved; (b) hypothesis only at the given `(v,i)` (Lean: `RestWeylEdge`, all `v,i`), proved; (c) `1≤i≤r` (`Ar_lift_le`: `i≤k`); (d) at lattice tuples (`vt_FQ`: all tuples) | none |
| P7.S7.R41a.L3 | `...Pf.formB` | EXACT (stronger) | printed with the hypothesis "for all `g'<g`" of the root `formB_lim`; reduction printed | none |
| P7.S7.R41a.L4 | `...Pf.restPlaces` | EXACT | `RestPlaces`: `gP : Pl → ℚ`, `LowAtI` at `i0 v` | none |
| P7.S7.R41a.L5 | `...Pf.rests` | EXACT | (a) `VolumeRatio₂`, (b) `PlacewiseLowerBoundEvenShift`, (c) `RestBU`, (d) `Conclusion1`/`SConcl`, (e) `ExpansionsMultiply`/`InProdA`; proof is the existing Ledger | none |
| P7.S7.R41a.L6 | `...Pf.CountLoc` | EXACT | exponent `(i-l)(g-l)` is truncated in Lean only where `gaussBinom g l = 0`; the text has the binomial `0` for `l>g` | none |
| P7.S7.R41a.L7 | `...Pf.heckeCondition_of_adm` | EXACT (explicit form) | Lean: `RestHecke` (`∃ u m`); the text prints the witnesses `u(l)=(a_{l-1}a'_{l-1})^{-1}`, `m(l)=a_{l-1}p^{vm_v(l)}` of the Lean proof (lines 89, 105-107), and L9(i),(ii) restate the existential form | none |
| P7.S7.R41a.L8 | `Formalism.InvariantFactorPaths.G7.theorem_c_i` (`ThmCi`) | DEVIATION | the printed lemma is the third root `inversion_formula` (`Inversion`), generalized to arbitrary families `φ^{(j)}`; the first root `ThmCi` is its special case rewritten with `Zop`, `PrZ`, `ArZ` (fault (c)); true and proved | statement kept; a paragraph after the `\Lean` line states the relation to the first root and where its content is used (L9(iii)) |
| P7.S7.R41a.L9 | `...Pf.alternate_expansion_of_relations` | EXACT | (i)-(iv) = the clauses of `KernelCommutationUpToUnits` with `mHat u m`; (v) is the last clause for a general bound `B` (Lean: `B = gv + Σ g0v - dG` from `PointsLemma`, `MassRatio₂`), proved | none |
| P7.S7.R41a.L10 | `...Pf.form_of_place` | EXACT | (a) `PlaceB` three alternatives; (b) `LowTermBound` | none |
| P7.S7.R41a.L11 | `...Pf.relative_presentation_of_d7` | EXACT | (c) = `RelativePresentationLiterature`; `Std` field by field; (b) on `1≤j≤m` (`gA_rat`: all `j`, by the `tsum` convention) | none |
| P7.S7.R41a | `...Pf.packet_statements_hold` | EXACT | the eleven clauses of `Conclusion₂` in order, and the second conjunct of `Stmt` | none |
| P7.S7.R41b.L1 | `Formalism.MainNotions.G.TopChoiceBounds.hLarge_proved` | EXACT (stronger) | Lean: `p = resChar w`, `logb p (2a) < 1`; text: every prime `p>2a` (equivalent condition; the proof uses only primality) | none |
| P7.S7.R41b | `Formalism.MainNotions.G.Joints.unit_bound_of_sum_over_primes` | DEVIATION | Lean has the large-prime bound as a hypothesis (`hLarge`); the text replaced it by the hypotheses of `hLarge_proved` (parameter record, `K≥0`, `K_{Pr1}≥1`), a weaker statement (fault (b)); documented in R41b.rem(ii). (T), (N), conclusion `UAt`, `lowS`, `vKge` agree | one sentence added to the statement: the proposition holds whenever the conclusion of L1 holds at the `p_w>2a` (the Lean form) |
| P7.S7.R41c.D1 | `Formalism.MainNotions.WeilJacquetShalikaLaw.Serv` | EXACT | (a) `CmpV`, (b) `Ties9`, (c) `Conclusion1`, (d) `ColumnValuationAwayFromTypePrimes`, (e) `TypePrimeSizeConds`, (f) `Serv` | none |
| P7.S7.R41c.L1 | `Formalism.MainNotions.G.num_closed` | EXACT (stronger) | printed as `numCmpF_fixed` (`Ev ... SmallResidueCharComparison`) with `x>x_F` added; `num_closed` is its closedness wrapper with an unused hypothesis (R41c.rem(iii)) | none |
| P7.S7.R41c.L2 | `...WeilJacquetShalikaLaw.Proof.stmt_proved` | EXACT (stronger) | Lean `admitted` has a sixth clause `SmallInertPrimeSmallOrderLengthBound` (= R41a(11), a theorem) which the text drops; (Int) assumed only under (A8) (Lean: under `DGamDef`), all conclusions being under (A8); `ZeroGainValuation` is a case of (C3) (R41c.rem(ii)) | none |
| P7.S7.R41c.L3 | `Formalism.MainNotions.Pk.admissible_size_family` | EXACT | | none |
| P7.S7.R41c | `Formalism.MainNotions.Pk.sum_over_primes_service` | EXACT | (DG), (Tw) = `twU`, (Pdv) = `pdv` (4+6 conditions, `∃ ep be sg`), (b) = `closed_servF_of_servT_of_dGamSize` | none |
| P7.S8.R08.L1 | `...TopChoiceBounds.family_log_bound_threshold` | EXACT (explicit, stronger) | Lean: `∃ C₀`, families, eventually; text: explicit `C_N(ε)` at every scale with `x≥3`; `N_1`, `M_0`, `G'` agree with `orbitWindowCount`, `orbitSmallMultiplicity`, `goodG'`, `goodU` | none |
| P7.S8.R08.L2 | `Formalism.L2.G.gatEF_of_tied` | EXACT | (E) `TrivStab ∧ FinClasses`, (S) `StdSubAt`, (N) `LatCmp.NPDesc` | none |
| P7.S8.R08 | `Formalism.L2.G.linkG_concrete5` | EXACT (closure statement) | (GC) = `GroupCompatibilityFamily` (five components), (AD) = `Adm2F`/`adm2`/`BTT`; the refinement "δ(x)=x^{-ε/2}, constant 4C+1" is beyond the root: constant `4|C|+1` seen in `linkG_at_of`, δ NOT CHECKED | none |
| P7.S8.R09.D1 | `...PrimeWindowSizeBounds.LD` | DEVIATION | `LD.L₁ : ℕ → ℝ`; the text had "integers λ(p)" (fault (b)). (The text also puts `a_t≥0`, `d≥2` into the ledger; Lean has them as hypotheses (H1), windows; kept, it avoids `log 0`.) | λ(p) real |
| P7.S8.R09.L1 | `...DeficitSplitLemmas.theta_finite` | EXACT ((c) stronger) | (c): Lean `TailSq` has the factor 2, the text omits it; true by comparison with the integral | none |
| P7.S8.R09.L2 | `...LocalQuadraticParts.ordersSumY_of` | EXACT (explicit, stronger) | Lean `OrdersSumY`: `∃ C`, bound `C·J·log(2^e Y)²/2^e`; text: `ω log Y (1+log Y)/2^ν`, which implies it | none |
| P7.S8.R09.L3 | `...DeficitSplitLemmas.splitEq_valid` | EXACT | printed as the root `split_classes_count` (`SplitClasses`) with the unit rule in the direct form announced after D1 | none |
| P7.S8.R09.L4 | `...SmallOrderPrimeLosses.joint_discriminant_bound` | EXACT (stronger) | Lean: `(3C+13)·U` and a constant `C_ord ≤ K_W` in the windows; text: `(3C+10)·U`, no `C_ord` (R09.L4.rem). `WindowsD`, `LargeX`, `ParametersHyp`, `FirstHyp`, (H7)-(H9), `flF`, `orF`, `loF` agree. The ten bucket estimates of the proof: NOT CHECKED | none |
| P7.S8.R09.L5 | `...PrimeWindowSizeBounds.large_x_eventually` | DEVIATION | `LargeXEv` quantifies over all real `e`, `K`; the text had `e_W≥0`, `K_W≥1` (fault (b), range) | statement for all real `e_W,K_W`; Ledger for the case `K_W≤0` |
| P7.S8.R09.L6 | `Formalism.L2.GlobalTheoryTheory.Loss7.loss_setting_family` | EXACT (checked parts) | `ldAt`, `clAt`, `PsAt`/`bndP`, `ParTie`, `leastPowerExponent`, `gainQ` agree with the printed ledger and parameters; (a), (b) NOT CHECKED | none |
| P7.S8.R09 | `...Loss7.losses_of_small_share_weight` | EXACT (explicit) | Lean: `∃ C ≥ 0` (proof: `3|K|+13`); text: `3|C|+13`; cut condition `a_t/w_j(ρ) ≤ N` written `a_t ≤ N w_j(ρ)`, equivalent since `w_j ≥ w_♭ > 0` (both in R09.rem) | none |

## Details for WRONG and DEVIATION

### P7.S7.R41a.D2 (WRONG: ill-defined on part of its range; corrected)

Lean (`FormalGroupSystem.lean:412-415`):

    def colExp (j) (I : X.ColCh j) (i0 : X.Pl → ℕ) (v) (s) (c : ℕ) : ℕ :=
      if IsOddPos s then ((range (X.colHt v (j + 1) s c)).filter fun i' => (I v s c i').val < i0 v).card
      else min (X.colHt v (j + 1) s c) (i0 v) -
        ((range (X.colHt v (j + 1) s c)).filter fun i' => (I v s c i').val < i0 v).card

The subtraction is in `ℕ`. A column choice (`ColCh j`) is an arbitrary map, so for even `s` the count can exceed
`min(ht, i_0)` (e.g. `ht=5`, `i_0(v)=1`, `I ≡ 0`: `1 - 5 = 0` in Lean, `-4` in the printed text). The printed
`P^{(i_0)}_v(I) = ∏ p^{ex} fac ∈ Z[x][z]` then contains a negative power of `p`. The truncation is harmless: the
difference is negative only if `i' ↦ I(v,s,c,i')` is not injective on `[ht]`, and then two columns of the matrix of
`colFac` coincide, so `fac = 0`. Changed: the clause "replaced by 0 when this difference is negative ..." was added to
the definition of `ex`. The rest of D2 (fields of `Pend`, `PhAt`, `eS`, `eT`, `kerF`, `geC`, `inLatC`, `colHt`,
`colFac`, `PI`, `PIv`, `applyD`, `LowAt`, `LowAtI`, `EntB`) agrees with Lean.

### P7.S7.R41a.D3 (DEVIATION; corrected)

(A4). Lean (`ExpansionEquality`, `ExpansionDecomposition`): `∃ cK : Y.Kc, cK ∈ Y.Oc ∧ cK⁻¹ ∈ Y.Oc ∧ ...`. In a field of
Lean `0⁻¹ = 0`, so `cK = 0` satisfies the two memberships. The printed "there is `c_K ∈ K_c` with `c_K, c_K^{-1} ∈ O_c`"
excludes `c_K = 0`, so the printed hypothesis was stronger than the Lean one and the theorem R41a weaker. No printed
proof uses the inverse of `c_K` (it occurs only as a factor in L3 and L7). Changed to "`c_K ∈ O_c`, with `c_K = 0` or
`c_K^{-1} ∈ O_c`", with the convention named.

(A5). Lean (`adm5`): `∀ v, ∀ j < X.mm, ∃ u u' : Kf, vEqK u 0 ∧ vEqK u' 0 ∧ ∀ La La', lattice → lattice → ThF j La La' =
...`. The printed clause read "For every `v` there are `a_j, a'_j` ... such that `Θ_j(Λ,Λ') = ...`" under a preamble
letting `Λ,Λ'` range; read literally the constants could depend on `Λ,Λ'`, a weaker hypothesis. Changed: "(and every
`j<m`) ... depending only on `v` and `j`, such that for all `Λ,Λ'`".

Not changed, noted: the Lean notion `ExtensionGeneratorCondition` (Gaussian) contains `BeProp p be` as a conjunct; the
text defines "Gaussian" without it and has it as (A2c), so `admitted` is the same conjunction. The letter `c` denotes a
coordinate index in D1(c),(d), a component in D1(e), a column level in D2 (frame jets); each use is bound locally and
was left.

### P7.S7.R41a.L8 (DEVIATION: neighbouring statement; annotated)

First root: `theorem_c_i : ThmCi` (`StatementC.lean:111-119`):

    pp ≠ 0 → r ≤ k →
    Intertwine Kk (fun a i => ((pp ^ ν) ^ (-((i : ℤ) * ((NN k t a : ℤ) - i)))) • Tm a i) (pp ^ ν) t m j →
    (Zop pp ν Ev Od lam w m k t r j (Tm j)).comp (Kc Kk j) =
      pp ^ (PrZ Od lam (w j) k r j t ν) • (Kc Kk j).comp (pp ^ (ArZ Ev Od lam k r) • Tm 0 r)

The printed lemma is `Inversion` (third root, `StatementC.lean:77-83`) with the families `FFam Q t m j` replaced by
arbitrary `φ^{(j)}`; it is true and its proof is printed. `ThmCi` follows from it by the identity
`l(N-2r+l)+(r-l)(N-r+l)=r(N-r)` and `PrZ + ArZ = N'_j(r) + ν r j (t+1)`, which is exactly the computation in the
printed proof of L9(iii). The statement was kept (changing it would break the use in L9); a paragraph after the `\Lean`
line now says which root the lemma generalizes and where the first root's content is.

### P7.S7.R41b (DEVIATION; corrected)

Lean (`JointsTw.lean:243-263`): hypotheses `hS : Stmt D` (this is R41a), `h5` (= (T), under `ErrDefs`), `hNum :
SmallResidueCharComparison` (= (N)), and

    hLarge : ∀ w, Real.logb (resChar w) (2 * L.sc.a) < 1 → ∀ t0 ∈ reps X (resChar w), ∀ j ∈ lifts D,
      gU ... j t0 - Pr ... j t0 ≤ 0 ∧ g0 ... j t0 ≤ 0

The text assumed instead "parameter record, `K ≥ 0`, `K_{Pr1} ≥ 1`", the hypotheses of `hLarge_proved`; that is a
consequence of the Lean statement, not the statement. Changed: a closing sentence of the statement says that these
three hypotheses enter only through the conclusion of L1 at the residue characteristics `p_w > 2a`, and that the
proposition holds with the same proof under that conclusion (the printed proof invokes L1 only there). The proof is
unchanged and remains valid.

### P7.S8.R09.D1 (DEVIATION; corrected)

Lean (`WindowSettingSatisfiable.lean:235-270`): `L₁ : ℕ → ℝ`, used as a real exponent in `orF` (`p ^ (-(L₁ p))`) and
in `ParametersHyp` (`K₀ ≤ p ^ (L₁ p - 1)`). The text had "integers λ(p)". The only use of λ in a printed proof (L4,
bucket B_5: `p^{λ(p)} ≥ K_0 p`) is valid for real exponents. Changed to real numbers, with the remark that they are
integers at the members of a family (`leastPowerExponent`).

### P7.S8.R09.L5 (DEVIATION; corrected, Ledger)

Lean: `def LargeXEv : Prop := ∀ ε e K : ℝ, 0 < ε → ε < 1 / 4 → ∃ x₀ : ℝ, ∀ x : ℝ, x₀ ≤ x → LargeX x ε e K`. The
text restricted to `e_W ≥ 0`, `K_W ≥ 1`. Changed to all real `e_W`, `K_W`. The printed proof needs `K_W > 0`
(`log(100K_W)`); the case `K_W ≤ 0` (left sides `≤ 0`) is stated in a Ledger remark after the proof
(`res:P7.S8.R09.L5.ledger`); reported under needs_proof_repair.

## NOT CHECKED

- P7.S8.R08: the refinement after "More precisely" (`δ(x) = x^{-ε/2}`); the closure statement itself is the first
  root and agrees.
- P7.S8.R09.L4: the ten bucket estimates `B_1,...,B_10` of the printed proof, on which the sharper constant `3C+10`
  rests, were not re-derived; the statement was compared clause by clause.
- P7.S8.R09.L6: clauses (a) and (b) (identification of `Ga`, `IO` and of the class-sum form) were not compared with
  Lean; the ledger data and the parameters of (c) were.
- Definitions cited from other files were taken as printed there (local Frobenius datum and edges of P7.S7.R01, the
  Weyl module of P5.S2.R11, the Gaussian class of P7.S3.R04, the objects of P3.S4.R06 to R17, P7.S1.R01, R03,
  P7.S5.R13.D1, P7.S6.R01, R02); they were opened only to check that the conventions used here are stated there
  (empty intersection, `HidaSetting` fields `frac_O`, `five_le`, `w_sq`).
