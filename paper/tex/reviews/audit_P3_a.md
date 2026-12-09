# Statement audit, batch P3_a

Files: `sections/P3_S1_a.tex`, `sections/P3_S1_c.tex`, `sections/P3_S2.tex`, `sections/P3_S3.tex`.
Source of truth: the Lean statements under `lean-archive/lean/src`, read with `rhq.py sig/src/file` (structures and bundled `Prop` definitions unfolded).

Verdicts are with respect to the first Lean root of the `\Lean` line (for a definition: the Lean definitions it lists). Parts of a result that state a further root were compared with that root; differences there are recorded in the column "what differed" and in section 3.

| results | EXACT | DEVIATION | WRONG | statements edited | need proof repair |
|---|---|---|---|---|---|
| 42 | 41 | 1 | 0 | 1 (P3.S1.R07) | 1 (P3.S1.R07) |

Build after the edit: `python build_section.py sections/P3_S1_a.tex --name P3_S1_a_audit` gives OK, 22 pages, 0 undefined control sequences, 0 multiply defined labels, 7 undefined references (all to other files). `P3_S1_c.tex`, `P3_S2.tex`, `P3_S3.tex` were not changed.

Note on the working copy: `P3_S1_a.tex` was modified by another process while this audit ran (last foreign change 22:52:22; layout repairs in proofs, `($D\ge1$)` added in R02 (b), the Ledger remark after R07). All sixteen statements were re-read in their state after that change (extract in `build/scratch_audit_P3_a/P3_S1_a.statements.now.tex`); the verdicts below are for that state. A copy of the four files as they were before my edit is in `build/scratch_audit_P3_a/*.before_audit.tex`.

## 1. Table

### P3_S1_a.tex

| id | first Lean root | verdict | what differed | what I changed |
|---|---|---|---|---|
| P3.S1.R01 | `Formalism.BasicNotions.HLat` (definitions `HLat.Good`, `HN.muDef`, `HN.ht`, `HN.muMax`, `HN.muMin`, `HN.hnStep`, `HN.htMap`, `realize`, `F.covol`, `lw`, `eWL`, `sz`, `sFrame`, `uFrame`, ...) | EXACT | Same definitions on the domain where the paper defines them (frames invertible, realisations discrete, `φ ≠ 0` for the height, `N ≠ 0` for slopes); the totality values of Lean are excluded and this is said after the definition. Letter note: `h_v(y,y')` (form at a place, item (ii)) and `h_u` (real numbers, item (vii)) in one definition. | nothing (the letter `h_v` is used in `P3_S1_b.tex`, outside this batch) |
| P3.S1.R16 | `Formalism.HN.place_lattice_structure` (`PlLat`) | EXACT (stronger: `ρ` injective on all of `V`; finiteness of `μ^ρ_max`, `μ^ρ_min`; `rk S < rk N`) | (b): Lean `finrank_span_complex` has no finite generation hypothesis (it is stated under `IsTotallyComplex`); the paper states (b) for f.g. `N` over any number field, and `P3.S2.R06` re-derives the general case. (c): Lean needs only `X` invertible. | nothing |
| P3.S1.R02 | `Formalism.BasicNotions.bridge_hn_mu_holds` (`bridge_hn_mu`) | EXACT | (b) has no Lean root (consequence of `HtGram`); `D ≥ 1` is now explicit there (added by the concurrent repair, not by me). `slope_le_max_slope` holds in Lean without `IsTotallyComplex`. | nothing |
| P3.S1.R03 | `Formalism.MainNotions.J.sum_lw_e` | EXACT (finiteness of the set of places above `p` added; last assertion stated for every number field, Lean `sum_lwP_le_primes` for the places of the record) | `P` is a set of positive integers; Lean allows `0 ∈ P` with `log 0 = 0` (totality value, correctly not carried over). | nothing |
| P3.S1.R04 | `Formalism.MainNotions.J.mu_smul_ideal` | EXACT | (a) = `mu_smul_ideal`, (b) = `mu_frac` (hypothesis on `IM` only, as in Lean), (c) = `muMaxDef_fractional_le`. | nothing |
| P3.S1.R05 | `Formalism.L2.GlobalTheoryTheory.Places.mu_index_sum` | EXACT (stronger: `[M:N] < ∞`, finite support of the lengths, and the index form `muDef_index`) | Lean sums `(lenLoc).toNat`; the paper states finiteness of the lengths first. | nothing |
| P3.S1.R06 | `Formalism.LFunctionChainParameters.slopeLatticeData.muMaxDef_mono` | EXACT | (b) = `le_prod_smul` with `DV.LocLe` unfolded. | nothing |
| P3.S1.R07 | `Formalism.BasicNotions.bridge_dual_mu_holds` (`bridge_dual_mu`) | **DEVIATION** | The printed lemma assumed (D_L) (largest size of `L^∨` = inverse of least size of `L`) as a hypothesis; Lean has no such hypothesis. | Statement made unconditional ((D_L) is now part of the conclusion); Ledger remark rewritten: the proof still has to supply (D_L) by `P3.S1.R10l`. needs_proof_repair. |
| P3.S1.R17 | `Formalism.DivisionValues.shift_eq_of_locP` | EXACT | (b) = `LatticeGlue`, (c) = the instance `RR_spec`; `localization₂` unfolded to `{y : αy ∈ A for some α ∉ p_w}`. | nothing |
| P3.S1.R08 | `Formalism.DivisionValues.shift_existence` (`ShiftEx`) | EXACT (stronger: (i) for every admissible `α`) | none | nothing |
| P3.S1.R08a | `Formalism.DivisionValues.vw` (first theorem: `valuation_basic_properties`, `ValBasic`) | EXACT | (a) restricted to `K^×` (Lean: `vw w 0 = 0`). (b) stated for every number field with involution; Lean `LwSumPrime` assumes `IsTotallyComplex` (the printed proof is general). (c) = `LcvBasis`, `IdxLcv`; (d) = `LemmaRb` with `IsCMSub`, `IsConjAt`, `IsQuotMetric`, `IsLocBasis`, `gramR`, `quotGram` unfolded. | nothing |
| P3.S1.R09 | `Formalism.DivisionValues.shift_slope_mu` (`ShiftMu`) | EXACT | `D ≥ 1` throughout; for `d = 0` Lean's `lcv` clause reads `0 = 0` (with a `finsum` of possibly infinite support), nothing is lost. (i): Lean `ShiftIndex` needs neither `IsTotallyComplex`, nor `d > 0`, nor a frame; the printed proof of (i) uses none of them. | nothing (see 3.2) |
| P3.S1.R10 | `Formalism.HN.IsLat` (definitions `zl`, `deg`, `rk`, `slope`, `IsSat`, `muMax`, `muMin`, `hnStep`, `slopeList`, `hnPoly`, `F.satur`, `HN.dualZ`) | EXACT | Slope list indexed from 1 (Lean from 0); totality conventions listed and excluded. | nothing |
| P3.S1.R10a | `Formalism.HN.saturation_basic_properties` (`SatBasic`) | EXACT | (e) = `SatR`, (f) = `FinSup`. Lean's natural-number subtraction in `rk(quot) = rk L - rk S` is covered by `rk S ≤ rk L`, stated. | nothing |
| P3.S1.R10b | `Formalism.HN.degree_supermodular` (`DegSupermod`) | EXACT | none | nothing |
| P3.S1.R10c | `Formalism.HN.slope_characterization` (`MuChar`) | EXACT (stronger: finiteness of `μ^ρ_max`, `μ^ρ_min`) | (a) = `RatioMax`; (b) = `MuChar`. | nothing |

### P3_S1_c.tex

| id | first Lean root | verdict | what differed | what I changed |
|---|---|---|---|---|
| P3.S1.R19a | `GlobalTheory.UnitPerp.hasComplement_of_basis` | EXACT (stronger: the lattice `L`, the datum `W'` and the map `ι`, existential in `HasComplement`, are named; `ι` injective) | `HSpace`, `OfKind`, `SigOK`, `HasSignature`, `stdSpace`, `perp`, `perpLat`, `IsSelfDualLat`, `IsIsomEmb` unfolded and compared clause by clause. | nothing |
| P3.S1.R19b | `GlobalTheory.SplitVacAlg.frameLat_unimod` | EXACT (stronger: any number field with involution and any sesquilinear `h`; Lean: the space of a hermitian space datum over the host field with Gram matrix 1) | Said in the text after the proof. | nothing |
| P3.S1.R19c | `Formalism.HermitianLatticesTheory.genusCovol_dualBasis` | EXACT | (b) = `genusCovolBound_covol_le` (`√(D^N)` written `D^{N/2}`); Lean covolume is `ZLattice.covolume`, the paper's Gram covolume agrees by `P3.S1.R19` (c) (cited). | nothing |

### P3_S2.tex

| id | first Lean root | verdict | what differed | what I changed |
|---|---|---|---|---|
| P3.S2.R01 | `...HilbertSchmidtNormSquare.trace_Qm` | EXACT (stronger: each `tr K(u,u)` real) | (b) = `trace_Qm_sq`, (c) = `TraceLower`, `hsSq_le_of_sub_one`. | nothing |
| P3.S2.R02 | `...MatrixLatticeEstimates.CorLin` | EXACT | `CorLin` (and `TraceSquareAndDiagBounds`, `CorBounds`) are `Prop`-valued definitions with no theorem of that type in the archive; the paper proves the statement (said in the remark after the lemma). Statement = `CorLin` with `InputSG` unfolded. (F1) is printed in the form `(dim H) tr(Q²) ≤ (1+η)(tr Q)²`, Lean divides by `card α`; equivalent, and both hold trivially for `card α = 0`. | nothing |
| P3.S2.R03 | `...MatrixLatticeEstimates.ramification_linear_case_holds` (`RamLin`) | EXACT (with the intermediate facts `RamCompress`, `RamTrace`, `CompressDiagDefectBound`) | none | nothing |
| P3.S2.R04 | `Formalism.HN.frame_linear_algebra_first` (`FrameLA1`) | EXACT | (F1) as in R02. | nothing |
| P3.S2.R05 | `Formalism.HN.thmF_share` | EXACT | Lean writes `u/(u+τ)` with `0/0 = 0`; the paper separates `u = 0` (`ω_0 = 0`). | nothing |
| P3.S2.R06 | `Formalism.HN.thmF_place` | EXACT | Lean takes `FrameLA1` as an argument; the paper has it as R04. | nothing |
| P3.S2.R07 | `Formalism.CorankShareLayerCake.FR.layer_cake_formula` (`LayerCake`) | EXACT | (b) = `frameB_integral`. | nothing |
| P3.S2.R08 | `Formalism.HN.theoremFSharp_of` (`TheoremFSharp`; `TheoremF`) | EXACT (stronger in (N2)) | (N1): Lean sums over all `i` (terms with `card ι_i = 0` vanish); the paper sums over `r_i > 0`: equal. (N2): Lean requires `muMaxDef(N_i) - h_i ≤ s+u` for all `i`, including `r_i = 0`, where `muMaxDef(⊥)` is the totality value `-log 2 + log|d|/[K:Q]`; the paper requires it only for `r_i > 0`. The printed proof (Step 1) uses (N2) only for `r_i > 0`, so the stronger form is proved. `u log(1+H/u) = 0` at `u = 0` is stated. | nothing |
| P3.S2.R09 | `...MatrixLatticeEstimates.joint_a_ramified_holds` (`JointARam`; sharp form `ramification_condition_holds`) | EXACT | (b) = `WordsR`. Same remark on (N2) as for R08. | nothing |

### P3_S3.tex

| id | first Lean root | verdict | what differed | what I changed |
|---|---|---|---|---|
| P3.S3.R01 | `Formalism.RankGapBounds.WeightedMeanData.Data` (and `Consts`) | EXACT | The Lean record has two more fields, `logGam` and `Ta`; neither occurs in `SizeData₂`, `Lo5`, `ErrX5at` or any root of this section, and the paper omits them. | nothing |
| P3.S3.R02 | `...WeightedMeanData.wmean` (and `sumA`, `logOm`, `Ee`, `s`, `uF`, `Main`, `SDiv`, `EDiv`, `LoP`, `Vvar`, `K3`, `Lo5`, `Lam5`, `K0v5`, `K7v5`, `MLo5`, `UBar5`, `ErrX5at`) | EXACT | All twelve items compared term by term. `0 log 0 = 0` (conventions of the section) reproduces Lean's `aT * log aT` at `aT = 0`. | nothing |
| P3.S3.R03 | `Formalism.LFunctionChainParameters.LChain.SizeData₂` | EXACT (equivalent) | (S9) carries the extra premise `sp(u_0) ≥ 0`, absent from `Data.SlopeIneq`; under (S1) it holds (`uF_nonneg`), so the package (S1)-(S11) is equivalent to `SizeData₂`. Said in the text after the definition. | nothing |
| P3.S3.R04 | `...WeightedMeanData.wmean_mono` | EXACT | none | nothing |
| P3.S3.R05 | `...WeightedSlopeBounds.key_identity5` | EXACT | The paper adds `k > 0` and `a_t ≥ 0`, needed for the two sides to be defined without Lean's totality values. | nothing |
| P3.S3.R06 | `...WeightedSlopeBounds.s_lower5` | EXACT (stronger: only halves of (S3), (S5), (S6), (S7) assumed; `K5v5 = MAIN + K_0` by R05) | none | nothing |
| P3.S3.R07 | `...WeightedSlopeBounds.Vvar_bound5` | EXACT | second assertion = `u_function_le_mean`. | nothing |
| P3.S3.R08 | `...WeightedMeanData.phi_bound` | EXACT | value 0 at `z = 0` stated. | nothing |
| P3.S3.R09 | `...WeightedSlopeBounds.Ga_bound5` | EXACT | none | nothing |
| P3.S3.R10 | `...WeightedSlopeBounds.weighted_mean_lower_bound_le` | EXACT (with the consequence under (S8)) | none | nothing |
| P3.S3.R11 | `...WeightedSlopeBounds.each_unit_bound_statement` (`PointwiseBoundVariant`) | EXACT | none | nothing |
| P3.S3.R12 | `...LErr.log_one_add_rpow_le` | EXACT (stronger in (v): explicit `x_0`; Lean `LargeXEv` gives existence) | The explicit `x_0` is proved in the text (checked). | nothing |
| P3.S3.R13 | `...LErr.core_ineq` | EXACT | All hypotheses (the 48 of the Lean statement) and both sides compared. | nothing |
| P3.S3.R14 | `...LChain.errX5at_le` | EXACT | `ErrWindows0`, `ErrWindows`, `ConstsBound`, `LargeX`, `CErr`, `ErrText` unfolded. | nothing |

## 2. Details for the DEVIATION

### P3.S1.R07 (Duality of extreme slopes)

Lean, first root (`Formalism/LocalRingCardinality/DataArith.lean:110-112`, proved by `bridge_dual_mu_holds`):

```
def bridge_dual_mu : Prop :=
  ∀ (K : Type) [Field K] [NumberField K] [StarRing K] [IsTotallyComplex K] (A : HLat K),
    A.Good → 0 < A.rank → A.muMinDual = - A.muMax
```

with `HLat.muMinDual = HN.muMinDef A.dualB A.dualX A.dualL` (dual basis, `dualFrame X = (Xᵀ)⁻¹`, `dualLat`). No further hypothesis.

Printed statement before the audit: "... is a good framed lattice with rk L^∨ = rk L. **Assume** (D_L) the largest size of L^∨ ... is the inverse of the least size of L .... **Then** μ_min(L^∨) = −μ_max(L)". So the paper's lemma was conditional on (D_L).

(D_L) is not a hypothesis in Lean: it is the sixth conjunct of `Formalism.HN.DualPl` (`largestSize b.dualBasis (dualFrame X) (dualLat A) = (leastSize b X A)⁻¹`), proved as `dual_polygon_identity`/`dualPl` and used inside `bridge_dual_mu_holds` (`hd.2.2.2.2.2.1`). In the paper this clause is part of `P3.S1.R10l` (`P3_S1_b.tex`, lines 196-203), which comes after R07 in the order of the results; that is why the writer turned it into a hypothesis (blueprint device "named hypothesis"). The consumer `P3_S4_c.tex` line 576 applies R07 without (D_L).

Why this is a DEVIATION and not WRONG: the conditional statement is true.

Change made (statement only): "Assume (D_L) .... Then ..." became "Moreover (D_L) ..., and μ_min(L^∨) = −μ_max(L)". The lemma now says what `bridge_dual_mu` says (together with the conjuncts 1, 2 and 6 of `DualPl` for `A = L`). Labels, origin mark and `\Lean` lines are unchanged.

Effect on the proof: the printed proof proves the first sentence and derives the identity from (D_L) ("By (D_L), ..."), but does not prove (D_L). The proof was not rewritten. The Ledger remark directly after the proof (`rem:P3S1a-ledgerR07`) was rewritten to say exactly this: what the proof still has to cover is the step (D_L), by a reference to `P3.S1.R10l`. I checked that the reference is not circular: `res:P3.S1.R07` is cited nowhere in `P3_S1_a.tex` (apart from the introduction) or `P3_S1_b.tex`; the proof of R10l uses R10l.L1, R16, R02, R04, R10a, R10h, R10i, R10j. Reported under needs_proof_repair. For the editors: the clean repair is to place R07 after R10l in `results_part3.jsonl` (the Lean dependency is real: `bridge_dual_mu_holds` calls `dualPl`) and to replace "By (D_L)" by a citation; I may not edit the blueprint.

## 3. Observations that did not change a verdict

1. **Parts stated with the standing hypotheses of the first root although their own root is more general.** P3.S1.R09 (i) (`ShiftIndex`: any number field with involution, any `d`, no frame); P3.S1.R02 (a), claim `μ ≤ μ_max` (`slope_le_max_slope`: no `IsTotallyComplex`); P3.S1.R16 (b) (`finrank_span_complex`: every submodule, f.g. or not). In the paper the field is the CM field wherever these are used, and `P3.S2.R06` proves the non-f.g. case of R16 (b) itself; no edit.
2. **P3.S1.R09, `D = 0`.** Lean's `ShiftMu` also covers `d = 0` (first conjunct). There every lattice is 0 and the sum may have infinite support (`finsum = 0`); the paper's restriction `D ≥ 1` drops only the identity `0 = 0`.
3. **Parts more general than Lean.** P3.S1.R03 (last assertion), P3.S1.R08a (b), P3.S1.R19b, P3.S2.R08/R09 (hypothesis (N2)), P3.S3.R12 (v), P3.S3.R06. In each case the printed proof covers the stronger form (read for this purpose).
4. **Letters (fault (d)).** P3.S1.R01: `h_v` (hermitian form at `v`) and `h_u` (real numbers of the words) in one definition. P3.S1.R08a: `H ∈ M_D(K)` in the preamble (definition of `j_w`) and `H ∈ M_{D'}(K_0)` in (d); `e` (a basis), `e(w)` (local bases) next to `e_w` (ramification index, R01 (vi), used in the proof of (b)). P3.S2.R03: `V_u` are isometries, while `V_i` are the domain spaces of a weighted family in the conventions of the section. No statement becomes ambiguous; not changed because the letters are shared with files outside this batch.
5. **P3.S2.R02.** The first root `CorLin` is stated but not proved in the archive (no declaration of that type; `rhx.py users` and a text search find only the definition). The paper's statement agrees with the Lean statement and the paper proves it; the remark after the lemma says so.

## 4. NOT CHECKED

- The Mathlib definitions behind the Lean statements were used from memory, not opened: `FractionalIdeal.absNorm`, `FractionalIdeal.count`, `Ideal.ramificationIdx`, `Module.length`, `LinearMap.IsSymm`, `LinearMap.Nondegenerate` (as `SeparatingLeft ∧ SeparatingRight`), `ZLattice.covolume`, `Matrix.toEuclideanLin`. The comparison of `e_w`, `N(I)`, `v_w`, the lengths, "hermitian", "non-degenerate" and the operator norm with the paper rests on that reading.
- The sentence after P3.S1.R01 that the formalization's totality values "are never used" is a claim about the whole paper: not checked beyond the four files.
- Proofs were read only where a statement is stronger than Lean (list in 3.3), for P3.S1.R07 and for the non-circularity of the reference to R10l. No other proof was audited.
- The Lean proofs of the roots were not read; only statements and the definitions they use.
