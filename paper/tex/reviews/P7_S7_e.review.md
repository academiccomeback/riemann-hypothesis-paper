# Referee report: chunk P7_S7_e (unit P7.S7.R40, "Local model and flatness results")

Files reviewed: `paper/tex/sections/P7_S7_e.tex` (writer's draft, 693 lines; backup of the draft in
`paper/tex/build/scratch_P7_S7_e_referee/orig_P7_S7_e.tex`) and `P7_S7_e.evidence.md`.
Build of the draft (`--name P7_S7_e_ref`): OK, 17 pp., 0 undefined control sequences, 12 undefined references (other sections),
5 overfull boxes > 10pt (max 30pt). Build after repair (`--name P7_S7_e`): OK, 18 pp., 0 undefined control sequences,
21 undefined references (all to other sections: P7.S7.R01, R01.rem, R13, R21, R33, P5.S2.R10/R11, A.3.4, A.6.7, A.8.5),
2 overfull boxes > 10pt (max 30pt).

## Unit P7.S7.R40 — verdict: BLOCKER (the unit is not established in full); all printed lemmas are correct

The unit is the package theorem `Formalism.L2.G.local_model_results (h : Loc) : Loc6` (with
`local_flatness_results : Loc → Loc8` and `extremal_projector_tools_of_loc`). Its 30 fields (17 + 12 + 1) were checked against
the structures `Formalism.MainNotions.G.Loc6`, `Loc8`, `Formalism.L2.G.Loc` (STATEMENT-READ). The writer split the unit into
lemmas L1 to L19, a proposition, a remark on four forward fields (R1) and a ledger (R2, ten items). Partition confirmed:
4 fields belong to other units (p14R, p39B: P7.S7.R33; p13B: P7.S7.R13; p13A: P7.S7.R21); 16 fields proved; testSide proved under
(FC); adm22 proved in part; 8 fields only stated.

### Statements checked against Lean (sig/src of every statement and of the definitions it uses)

| lemma | Lean statement | result |
|---|---|---|
| L1 | `GradedWeylDivisibility.SSBasis`, `NablaLKBasis`, `TensorBasis`, `LatticeSystems.lb_basis`, `Model.card_ssIdx`, `Model.weylQ` | correct (Lean `SSBasis` allows any ν; the text restricts to non-increasing ν, the only case used) |
| L2 | `nablaLTw` = det(g)^{-λ_m}·comap(rowAct g)(∇_O) ; `H0` | correct; the text's definition {F : det(g)^{λ_m}(F∘g) ∈ ∇_O} equals the Lean one |
| L3, L4, L9, L17 | helper lemmas (`restEdgeBasis`, `ten_basis`, `pos_basis`, `je_*`, `lo_*`, `dual_edge`, `latDual_colSpan`, `dual_edgeBasis`) | correct; proofs redone |
| L5 | `G.DualHeightBasis` | exact match (six clauses, x.coord = dual basis) |
| L6 | `G.HLSpans` | exact |
| L7 | `G.DualHeightInclusion` | exact |
| L8 | `G.BePerfect` | exact |
| L10 | `G.LPOneEvery` with `LPprimeAt`, `LPprime`, `LPprimeOne`, `Nsrc`, `Ntgt`, `GoodRankK` | statement exact; the restated LP′ had one slip (finding m3) |
| L11 | `tableLineDegreeFive.LevelPrimesProviso` (any comm. ring O, arbitrary Λ_s, n′ arbitrary) | exact |
| L12 | `flipOneThree.CartanOnto` | exact |
| L13 | `flipOneThree.CartanDomain` | exact |
| L14 | `ColumnSystems.adm3`, `adm2` (char 0, all n : ℕ), `flipOneThree.WeylV` = `tableLineDegreeFive.FewBadOrbits` | (a),(b) stronger than Lean (any field; true) but dropped n = 0 (finding m7); (c) exact |
| L15 | `SelectionLemmas.admB3`, `ColumnFamilyLowerSet`, `GenericProjectionCriterion` with `IsSt`, `colH`, `colRange`, `pEnd`, `tabCol`, `HStrip`, `stCount` | correct after unbundling; the formal bound B was not explained (finding m8) |
| L16 | `G.WittIdent` / `IsWittIdent` | exact |
| L18 | `G.TestSide` from `Model.FormCore` (`nabO`, `expN`, `kap1`, `N0`, `deF`, `ellWt`) | exact; N(λ) = C(m+1,2)⌊log_p(λ_0−λ_m+m)⌋ confirmed |
| L19 | `adm22` clauses 1, 3, 4, 5 (`cUnit`, `harm`, `powSum`) | exact; 0^0 = 1 convention missing (finding m9) |
| Ledger L1–L9 | `FormCore`, `FlatTop` (`IsFlat`, `InA`, `InWj`, `InWjRg`, `liftSubst`, `sigMat`, `matQ`), `FlatHH`, `FilteredProjectionCriterion`, `adm22` 2,6–9 (`plog`, `BinomDecay`, `mahlerCoef`, `VGe`, `dUnit`), `flipOneThree.adm5/6/7` (`HB`, `chiB`, `g0r`), `CovariantDegrees.adm5` (`pp`, `ppFac`, `divPowE`, `nMinus`, `NormalOrder`, `IsGLRep`, `weightSp`) | statement passes spot-checked and found faithful (FlatTop, adm5, adm6, adm22, extremal projector read in full); conventions missing (m10), "normal order" undefined (m12) |
| Ledger L10 | `ColumnSystems.ExtendedClosedForm D := admitted D → Closed (ExtendedAllConclusions D)` | statement NOT given (finding M2); the claim "admissions include the Witt identification and FlatTop" is correct (`adm16 = WittIdent`, `adm17 = FlatTop`) |

### Proofs checked (every step redone)

L1(b), (c), (e); L2 (a)–(c); L3 (elementary divisors, the computation of L_e^{(s)} = g^{(s)}Π_w O); L4 (row multidegree scaling
B_J∘Π_c^{-1} = c^{Σ_{α<r} wt}B_J, det(gΠ_c) = det(g)c^{-ϱ}, π_J ≤ Σ_{β<r}λ_β); L5 (duality (O-span a_I x_I)^♯ = O-span a_I^{-1}x_I^*,
w^{-A-π} = w^{-ord}p^{-π}); L7; L8 (⟨w^{-A}y, w^{-A}ψ⟩ = ψ(y), and the ⊇ direction via G_I); L9; L10 (transport of
(LP1)–(LP4)); L11; L12 (the splitting step, including the case analysis h = m+1 / h ≤ m, and the induction on the number of
minors); L13 (w prime in O[z], torsion-freeness in O[z,T]); L14; L15 (encoding of index families as semistandard tableaux;
independence of B; Wy(θ*) = Wy(θ); strip duality (μ,ν) ↔ (ν*,μ*)); L16 (Serre's lifting argument); L17; L18 (Steps 1–3, in
particular B(P,Q) = B(f, det(M)^{-ℓ}Q∘M^{-T}) by (i), g′^{(s)}Π_w = (g^{(s)}Π_w)^{-T}); L19 (a)–(d) (including
3s/4 − 1/2 ≥ log_5 s). No mathematical error was found in any printed proof.

### Findings (as found in the writer's draft)

**B1 (blocker) — the unit's statement is not established.** The proposition `res:P7.S7.R40` (correctly) claims only 16 fields,
testSide under (FC) and four clauses of adm22; the first Lean root (`Loc → Loc6`) and the roots `Loc → Loc8`,
`ExtremalProjectorTools` are therefore not proved. Missing: FormCore (hence the test side unconditionally), FlatTop, FlatHH,
FilteredProjectionCriterion, adm22 clauses 2 and 6–9, `flipOneThree.adm5`, `adm6`, `adm7`, `CovariantDegrees.adm5` (extremal
projector), `ExtendedClosedForm`. Ledger justification: every item is a theorem of the archive (no `sorry` or `axiom` in the seven
files of the entry points that were grepped), so each step CAN be reconstructed from the Lean: FormCore from `Model.TS.formCoreSK_of` (via `FormCoreG`, the
Fock form with denominators p^{C(n,2)⌊log_p(ℓ+n−1)⌋}); FlatTop from `Model.flatTop` (`gen_equiv`, `gen_A`, `gen_R`, `tens_Le`,
`tensor_lattice_twist_eq`, `edgePlane`); FlatHH from `Model.flatHH`; the joint projectors from
`Joints.joint_types_corollary_sentences` (dom 19); adm22 from `Joints.F1`–`F5` (dom 44); adm5/adm6 from
`Joints.saturated_restriction_holds` (dom 38) / `restriction_dimension_holds` (dom 60); adm7 from
`CountingStatementReduction.residue_division_transfer` (dom 68); the extremal projector from
`ExtremalProjector.sizes_bound_of_log_estimates` + `raising_operators_kill_image` (dom 148); ExtendedClosedForm from
`extendedClosedForm_of_interfaceConditions` + `growthBoundInterfaceConditions`. Fix: per W9, deliver a lemma list for these ten
items to the editors (new ids), then prove each following its entry point (census estimate 45 pp. for the whole unit).
NOT REPAIRED (out of scope of a referee repair); the text now says explicitly in the Scope paragraph and in the proposition that
the packages are not established in full.

**M1 (major) — "base weight" contradicts P7.S7.R01.** The draft called a family of non-increasing vectors a "base weight"; in
`res:P7.S7.R01`(b) a "base weight for (T,a,b,c)" is the different notion `IsBaseWeight` (prescribed end entries, bounded middle
entries, no monotonicity), and "dominant" is `IsDominant`. Every hypothesis "λ_0 a base weight" (L4–L10, L14(c), L18, ledger) would
be read with R01's meaning, which makes the printed statements false or meaningless for the reader. Lean: all these statements
assume `IsDominant lam0`. Fix (done): "dominant weight", defined by reference to R01(b), and a sentence that base weights do not occur.

**M2 (major) — ledger item (L10) has no statement.** `ExtendedClosedForm D` is a field of `Loc8`; the ledger says the statement
pass of the ten conclusions, the twenty admissions and of `Closed` was not done. W2: a unit of readiness C needs its statement pass
first. Fix: unfold `admitted` (adm1..adm20; adm16 = WittIdent, adm17 = FlatTop, adm18 = FlatHH, adm2/adm3 as in L14, the others
`CovariantDegrees.*`), `ExtendedAllConclusions` (HerrExtensionClass, ExtendedKappaBound, PointsLemma, Conclusion4,
ExtendedDichotomy, ExtendedModelRank, ExtendedOrderBound, ExtendedDigitRankBound, RootMultiplicityTwo, FreeTopRankBound) and
`MainNotions.Closed` (C.3(d)). NOT REPAIRED.

**m1 (minor) — second definition of every object of R01, under other symbols.** The "Recollections" re-defined the local
Frobenius datum and all of R01 with W, w, z, ∇, HL_e, R_e, R′_e, M^♯, L_e^{(s)}, λ_s, A_r, 𝗋 (= rows), and restated LP′ with
the letters M, ϱ, υ, Y; R01 uses 𝖶, ϖ, 𝐲, D_R, HL(e), 𝓡_e, 𝓡′_e, M^∨, 𝓛_s(e), λ^{(s)}, Ar_𝗋, 𝗋 (= edge type), 𝖭, 𝗇, u, Z
(C.1.7, W6). It also reused fixed letters W (window set), m, r, t, x (x_I), b (b_I). Fix (done): symbols aligned with R01
(𝖶, 𝖮, ϖ, 𝐲, 𝗆 with 𝗄 = 𝗆+1, 𝗋, 𝗍, 𝓡_e, 𝓡′_e, HL(e), 𝓛_s(e)), rows renamed 𝗁, bases 𝗏_I and 𝖡_I, Witt ring 𝐖(F_{p^{n′}});
remaining differences (∇ vs D, M^♯ vs M^∨, λ_s vs λ^{(s)}, A_𝗋 vs Ar_𝗋, V vs V_{λ_0}) declared in a dictionary; the
restatement of LP′ replaced by a reference to R01(f),(g). Residual: dummy letters f, x, y, n, s, k (in "c_k") remain as in R01.

**m2 (minor) — LP′ restated inexactly.** "an integer ϱ ≥ (1−κ)dim V" (Lean: n : ℕ in `LPprimeAt`). Fix (done): use R01(g) (𝗇 ∈ N).

**m3 (minor) — Scope claim too general.** "Every statement whose Lean form carries an argument D does not depend on D": true for
every statement proved or stated in L1–L19 and ledger (L1)–(L9) (all `_D`), not checked (and doubtful) for `ExtendedClosedForm D`
(passes D to `admitted D`, e.g. `CovariantDegrees.adm1 D`) and for the forward fields. Fix (done): restricted.

**m4 (minor) — citations outside Appendix A (W3, W4).** Bourbaki Algebra II §3.7 (L1(e)); Macdonald I.3 Ex. 4, I.(5.16) (L15);
Serre, Local Fields II §5 Thm 3, Prop. 10 (L16, origin C); Ireland–Rosen 15.1 (L19(c)); A.6.7 and A.3.4 are not in the deps.
Fix: L1(e) and L19(c) now proved directly (done). L15 (Pieri count) and L16 (Witt vectors) still need Appendix A entries, and
A.6.7, A.3.4 must be added to the deps of P7.S7.R40: reported to the editors (not repairable in the chunk).

**m5 (minor) — origin of L15.** The proof is a reduction written for the exposition (encoding of the formal index families as
semistandard tableaux, then the cited counts), not a citation: origin R (W4), to be listed in Appendix B.2. Fix (done): `\Origin{R}`.

**m6 (minor) — L14 dropped the case 𝗇 = 0** (adm2, adm3 hold for all n : ℕ). Fix (done): 𝗇 ∈ N, with the trivial case in the proof.

**m7 (minor) — L15: the formal bound.** In `admB3` the bound of `colRange` is Σ_{i≤N}Σ_β|μ_{i,β}| for a sequence with last term λ;
in `stCount` it is Σ_β|λ_β|. The text's "given bound B" plus independence of B covers this but did not say so. Fix (done).

**m8 (minor) — L19(c): Lean convention 0^0 = 1** (powSum 0 n = n) not stated. Fix (done).

**m9 (minor) — ledger conventions.** (L5): `plog` and the series of clause 2 are `tsum`s (0 when not summable); (L7): `finrank`
(0 for infinite dimension). Fix (done): both stated.

**m10 (minor) — ledger notation.** (L3) used ε′, a′, b′, t′ (fixed letters); (L4) used 𝗄 for a divided-power exponent (now the
size); (L8) used 𝓡 for the residue matrix (now the edge module). Fix (done): τ, ⋆, 𝖺′, 𝖻′, 𝗅, 𝖬.

**m11 (minor) — (L9) "normal order" undefined.** Lean `NormalOrder`: each pair once, and (α,γ) between (α,β) and (β,γ).
Fix (done).

**m12 (minor) — W11.** Running text said "The Lean proof …", "In the Lean statements …". Fix (done): "the formalization".

**m13 (minor) — proposition.** It began "Assume (S)" although L11–L15, L19 are stated without (S), and did not say that it is a
proper part of the packages. Fix (done).

**m14 (minor) — W9 process.** A Split-REQUIRED unit: the writer numbered the sub-lemmas `P7.S7.R40.L1`–`L19` and the remarks
`.R1`, `.R2` himself; these ids are not in the blueprint and the order check has not been run on them. Fix: editors to register
the lemma list (it is in the evidence file). Not repairable in the chunk.

**m15 (minor) — W5 evidence.** L18 Steps 1–2 and the proofs of L19 follow a route of the writer (the archive's
`posCore_of_form`, `ten_side`, `F2`/`F3` lemmas were read only in part), although the lemmas carry origin F. I verified that the
written proofs are complete; the evidence status of these steps is INFERRED-route / verified, not PROOF-READ.

Density: no textbook re-derivation to cut (L15's encoding and L12's splitting step are needed for the formal forms); the two
citations replaced by short proofs (L1(e), L19(c)) are a few lines each. No proof is too thin.

Completeness: the single unit is present, labelled `res:P7.S7.R40`, with origin mark and \Lean line; every lemma has an origin
mark and a \Lean line; no Lean identifier remains in printed statements (only in \Lean lines and ledger entry points).
