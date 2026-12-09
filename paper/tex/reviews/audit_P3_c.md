# Statement audit, batch P3_c

Files: `sections/P3_S1_b.tex` (Part III, Section 1, chunk 2: units P3.S1.R10d to P3.S1.R19) and
`sections/P14_S5.tex` (Part XIV, Section 5: the frame link).
Source of truth: `lean-archive/lean/src` (read only). Every printed statement was compared with the first
Lean root of its `\Lean` line (`rhq.py sig`) and with the definitions and structures that root uses
(`rhq.py src`, `rhq.py file`), and, where a unit carries several statements, with the further roots that
state its other parts.

Totals: 32 labelled results (22 + 10). EXACT 25, DEVIATION 7, WRONG 0, NOT CHECKED 0.
Statements edited: 2 (P3.S1.R10f.L2, P3.S1.R10k). Deviations left as printed, with reasons: P3.S1.R10l.L1,
P3.S1.R11, P14.S5.R03, P14.S5.R08 (and P3.S1.R10f.L2, R10k are corrected). Proof repair needed: P3.S1.R10f.L2
(a Ledger remark was placed after its proof). `P14_S5.tex` was not changed.
`P3_S1_b.tex` recompiles (`build_section.py ... --name P3_S1_b_audit`): 15 pages, 0 undefined control
sequences, 0 multiply defined labels, 0 overfull boxes over 10pt; the 92 undefined references are
cross-file references.

Verdict rubric: EXACT = same statement as the Lean root, or a correctly proved stronger form (said which).
DEVIATION = differs from the Lean root but true (a restricted form, a specialisation, or a neighbouring
statement). WRONG = false, ill-defined at a point of its range, or not what Lean proves.

Scope of the comparison for `P14_S5.tex`: the objects (O1) to (O5) of P14.S5.R00a are quoted from
P3.S4.R01b, R01e, R02 (batch P3_b); here the quoted clauses were compared with the printed text of those
results ((R4), (R7), (X3), (P3), (P6) to (P10)) and with the Lean fields actually used by the `Lnk`
declarations (`Rows.Data.delp_le_one`, `D_eq`, `ColumnsAtT.T_prime`, `Dstar_pos`, `card_RRι`, `finrank_Mu`,
`finrank_Cu`), not re-audited clause by clause.

## Table

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P3.S1.R10d | `Formalism.HN.hnStep_spec` (`HNStep`) | EXACT | - | - |
| P3.S1.R10e | `Formalism.HN.polygon_slopes_characterization` (`HNSlopes`) | EXACT | stronger: (a) also says that the slopes are real numbers (Lean's `sSup` is total); proved in print | - |
| P3.S1.R10f.L1 | `Formalism.HN.rank_range_eq_and_degree_le` | EXACT | - | - |
| P3.S1.R10f.L2 | `Formalism.HN.norm_starProjection_le` | DEVIATION | printed for `C >= 0`; Lean has an arbitrary real `C` | `C in R`; Ledger remark after the proof (the proof covers `C >= 0` only) |
| P3.S1.R10f | `Formalism.HN.slope_inequality_general` (`SlopeIneq`) | EXACT | - | - |
| P3.S1.R10g | `Formalism.HN.polygon_slope_sum` (`HNSum`) | EXACT | stronger: (b) adds `A cap B = 0` (proved in print) | - |
| P3.S1.R10h | `Formalism.HN.shiftInvariance` (`ShiftInvariance`) | EXACT | - | - |
| P3.S1.R10i | `Formalism.HN.duality_basic` | EXACT | stronger: adds `R Lambda* = R Lambda` and the dual-basis description (proved in print) | - |
| P3.S1.R10j.L1 | `Formalism.HN.gram_block_determinant` (`GramBlock`) | EXACT | - | - |
| P3.S1.R10j.L2 | `Formalism.HN.place_decomposition` (`PlaceSplit`) | EXACT | stronger: identifies the `v`-part as the complex span of the frame coordinates (Lean: real dimension `2 rk N`); proved in print | - |
| P3.S1.R10j | `Formalism.HN.height_image_formula` (`HtImage`; (b): `SizeIneq`) | EXACT | the case `S = A` of `ht(A,S)` is covered by the convention of the paragraph "Framed spaces" (value 1, as Lean's `htQ`) | - |
| P3.S1.R10k | `Formalism.HN.lattice_rerealization` (`Rerealize`; (b): `QuotRealize`) | DEVIATION | (a) stood under the standing hypothesis "totally complex" of the paragraph "Framed spaces"; `Rerealize` has no such hypothesis ((b) has it, as printed) | sentence added in (a): the field may be an arbitrary number field |
| P3.S1.R10l.L1 | `Formalism.HN.DualPolygon.key_lemma` | DEVIATION | not the statement of the root: an abstract duality lemma for realised modules (origin R), used in place of `key_lemma` and `mu_dual` | none (true; origin R; see details) |
| P3.S1.R10l | `Formalism.HN.dual_polygon_identity` (`DualPl`) | EXACT | size identities restricted to `D >= 1`, where the sizes are defined (Lean: junk values agree at `D = 0`) | - |
| P3.S1.R10m | `Formalism.DivisionValues.kappa_invariance` (`KappaInvariance`) | EXACT | (b): the numerator identity is printed for all `phi` and the ratio identity for invertible `X_S` (Lean: no condition on `X_S`, by `x/0 = 0`); the printed form implies Lean's clause | - |
| P3.S1.R11 | `Formalism.HN.slopeIneq` (`SlopeIneq`) | DEVIATION | (a) is the case `R = Z`, `rho` the inclusion, of the root (with `Formalism.F.SlopeInequality` added); (b), (c) agree with `SpanMuMin`, `DescentSlope` | none (the root in full generality is P3.S1.R10f; see details) |
| P3.S1.R12 | `Formalism.HN.slope_inequality_mean` (`SlopeIneqMean`; (c): `SlopeInequalityDenominators`) | EXACT | - | - |
| P3.S1.R13 | `GlobalTheory.DescentFamily.descent` | EXACT | stronger: the norm hypotheses are required only at the fixed embeddings `sigma_v` (Lean: at all embeddings); Lean's proof uses only those | - |
| P3.S1.R15.L1 | `Formalism.ExtensionFiltration.good_bad_split` (`GoodBadCut`) | EXACT | `dg(0) = 0` and `M != 0` are stated explicitly (Lean: `0 * junk`) | - |
| P3.S1.R15 | `GlobalTheory.CutNum.slope_good_ge` | EXACT | stronger: adds `L cap im e != 0` (needed for the slope to be defined; proved in print); hypothesis only at the fixed embeddings | - |
| P3.S1.R18 | `Formalism.DivisionValues.divisor_into_dual_shift` (`DivIntoDualShift`) | EXACT | - | - |
| P3.S1.R19 | `Formalism.E.hermDual` (`HermDual`; (a): `SubIndexNorm`; (c): `CovolGram`) | EXACT | the first root is part (b) | - |
| P14.S5.R00a | `Formalism.MainNotions.Lnk.PMat` (with `RowIx`, `BlockReal_at`, `MatS_at`, ...) | EXACT | the truncated subtraction `Dall - Drows` of `RowIx` is covered by (N3); `Ball` of `MatS_at` is recorded in the remark. Letter: `kappa` (index set) and `kappa_u` (the map of (X3)(iii)) both occur, each fixed by an earlier result | - |
| P14.S5.R04 | `Formalism.MainNotions.Lnk.exists_rowBasis` ((b) `vr_gram`, (c) `pm_vr`, (d) `block_eq`) | EXACT | - | - |
| P14.S5.R01 | `Formalism.MainNotions.Lnk.blockReal_at_of` | EXACT | stronger: names the tuple (it is the one Lean constructs) | - |
| P14.S5.R02 | `Formalism.MainNotions.Lnk.ramShare_at_of` ((b): `ramShareF_of`) | EXACT | (b) assumes only the first half of `TuSize` (the only half Lean's proof uses); threshold as in Lean | - |
| P14.S5.R03 | `...MatrixLatticeEstimates.word_count_bound_holds` (`WordsR`) | DEVIATION | printed: the instance of the root at a point (`I = W`, `card = d_u`, `sg = x^{-C_H}`, `Gam = Gamma`), as used in `frame_at_of`; the root is the abstract statement | none (true; the root is printed as P3.S2.R09 (b); see details) |
| P14.S5.R05 | `Formalism.MainNotions.Lnk.kp_eq` | EXACT | stronger in (iii): needs only `c_u, c_u' > 0` (Lean: all `c_w > 0`); proved in print | - |
| P14.S5.R05a | `Formalism.MainNotions.Lnk.matSF_of` ((a): `matKF_of`) | EXACT | (a) prints the ingredients of `MatK_at` (block realisation, `c_u > 0`, the two bounds), with `eta_0 >= 0`; thresholds as in Lean | - |
| P14.S5.R06 | `Formalism.MainNotions.Lnk.latF` | EXACT | the first root is part (c); in the "Consequently" clause of (b) `rk R > 0` is assumed so that the slopes of the dual are defined (Lean's `frameReal_at_of` has total functions) | - |
| P14.S5.R07 | `Formalism.MainNotions.Lnk.matRealF_of` | EXACT | threshold `18 + |x_1| + (16(C_H+1)/eps)^{16/eps}` as in Lean | - |
| P14.S5.R08 | `Formalism.MainNotions.Lnk.frameF_of` | DEVIATION | printed: the composite of the root with `frameRealF_of''`, `matKF_of`, `ramShareF_of`, `latF`, `rrRankF_of` (hypotheses (H1) to (H8) instead of `FrameRealF`, `LatF`); conclusion = `FrameF` with the witnesses named | none (true; declared in `rem:P14S5-R08`; see details) |

## Details: DEVIATION

No result was found WRONG.

### P3.S1.R10f.L2 (projections and bounded additive maps): corrected

Lean (`SlopeIneq.lean:141`):
```
theorem norm_starProjection_le {G : Type*} [AddCommGroup G] (α : G →+ E) (β : G →+ F) (C : ℝ)
    (h : ∀ g, ‖β g‖ ≤ C * ‖α g‖) (S : Set G) (U' : Submodule ℝ F) (hS : ∀ s ∈ S, β s ∈ U') (g : G) :
    ‖U'ᗮ.starProjection (β g)‖ ≤ C * ‖(span ℝ (α '' S))ᗮ.starProjection (α g)‖
```
`C` is any real number. Printed: `C >= 0`. The printed statement was the restriction to `C >= 0`; the
excluded case is degenerate (the hypothesis then forces `alpha = beta = 0`).
Change: `$C\ge0$` replaced by `$C\in\R$`. The printed proof multiplies the triangle inequality by `C`, so it
covers `C >= 0` only; a remark "Ledger" (`rem:P3.S1.R10f.L2.ledger`) directly after the proof says what
remains (the case `C < 0`, with the one-line reason). Reported under proof repair.

### P3.S1.R10k (change of realisation; quotient): corrected

Lean (`QuotRealize.lean:33`), `Rerealize`:
```
∀ (K V ι V'' κ : Type) [Field K] [NumberField K] [StarRing K] [AddCommGroup V] [Module K V] ...
```
no `[IsTotallyComplex K]`; `QuotRealize` (line 53) has `[IsTotallyComplex K]`. In print both parts stood under
the standing hypothesis of the paragraph "Framed spaces" ("From here to R15, K is totally complex"), and
only the proof of (a) said that no property of the field is used. The blueprint sketch states the
generality in the statement. Change: the sentence "(In this part K may be an arbitrary number field.)" was
added at the beginning of (a). The proof needs no change: it uses R16 (a) (stated for every number field),
the fact (G1) and the definitions of R01 (iii), and ends with the remark that no property of the field is
used. The rest agrees: the seven quantities of `Rerealize` (`ht`, `size`, `slope`, `muMax`, `muMin`,
`leastSize`, `largestSize`) are those printed, "whenever defined" replacing Lean's equalities of junk
values; in (b), Lean's subspace is the complex span of the frame coordinates of `span K S`, equal to the
printed span of those of `S`, and `sizeQ = size''` is printed for `N != S` (at `N = S` Lean has `1 = 1`).

### P3.S1.R10l.L1 (duality for realised modules): left as printed

First root of the `\Lean` line, `Formalism.HN.DualPolygon.key_lemma` (`DualPl.lean:863`):
```
theorem key_lemma (b : Basis ι K V) (X : ...) (hX : ∀ v, IsUnit (X v).det) (A : Submodule (𝓞 K) V) (hA : A.FG)
    (hsp : Submodule.span K (A : Set V) = ⊤) (N : Submodule (𝓞 K) V) (hN : IsSat (realize b X) A N) :
    rkK (dualLat A ⊓ annO N) + rkK N = finrank K V ∧
    covol (zl (realize b.dualBasis (dualFrame X)) (dualLat A ⊓ annO N)) * covol (zl (realize b X) A) *
        2 ^ (finrank ℚ K * rkK (dualLat A ⊓ annO N)) =
      |discr K| ^ rkK (dualLat A ⊓ annO N) * covol (zl (realize b X) N)
```
(a rank and covolume identity for the annihilator of a saturated submodule inside the dual of a framed
lattice). The printed lemma is a different statement: for a ring acting on two modules realised in one
Euclidean space, with `rho'(L') = rho(L)*` and orthogonals of submodules being submodules, it gives
`deg L' = -deg L`, `mumax(L') = -mumin(L)`, `mumin(L') = -mumax(L)`. It is marked origin R (a reduction
written for the exposition, not formalized); its `\Lean` line names the two declarations whose role it
takes in the printed proof of R10l (`key_lemma`, `mu_dual`). Checked as a statement: all objects are defined
(R10 (i), (ii)); the case `L = 0` is covered (`E = 0`, `L' = 0`, the slope clause is conditional on
`L != 0`); the statement is true (for saturated `N != L`, `rho'(N^perp) = (rho(L)//rho(N))*`, and
`M -> M^perp` inverts this on non-zero saturated `M`). Left as printed: replacing it by `key_lemma` would
invalidate the printed proof of R10l, whose statement agrees with its own root `DualPl`.

### P3.S1.R11 (Euclidean one-step slope inequality; two consequences): left as printed

First root `Formalism.HN.slopeIneq : SlopeIneq` (`Statement.lean:91`), for an arbitrary ring `R`, modules
`V`, `W` and additive `rho`, `rho'`. Part (a) is printed for discrete subgroups of Euclidean spaces
(`R = Z`, `rho` the inclusion, said in the statement), with the extra chain
`slope(L) <= mumax(L) <= mumax(M) + log C` that contains the third root `Formalism.F.SlopeInequality`
(`LatticeSlopes/Statement.lean:75`: `slope L ≤ muMax M + Real.log C` for injective `φ`, `L ≠ ⊥`; there `C` is
any real, and the hypotheses force `C > 0`). So (a) is a special case of the first root, true. The root in
full generality is printed, exactly, as P3.S1.R10f in the same file, and the proof of (a) cites it; stating
the generality again here would duplicate R10f. Parts (b), (c) agree with `SpanMuMin` and `DescentSlope`
(`MuMaxMinkowski.lean:19-39`), hypotheses and conclusion clause by clause (`B ≠ ⊥`, `A ≠ ⊥`, `φ` injective on
`V`, real subtraction `rk B - rk A`).

### P14.S5.R03 (word count): left as printed

First root (`FrameTraceRatioFinEquiv.lean:471`):
```
def WordsR : Prop :=
  ∀ (I : Type) [Fintype I] (ιf : I → Type) [∀ i, Fintype (ιf i)] (Dstar sg C0 Gam : ℝ),
    0 < Dstar → 0 < sg → 0 < C0 → 0 < Gam → C0 * Gam ^ 2 / sg ≤ (Fintype.card I : ℝ) →
    (∀ i, Dstar * (Gam ^ 2)⁻¹ / C0 ≤ (Fintype.card (ιf i) : ℝ)) → Dstar / sg ≤ RsG ιf
```
Printed: at a point with size data, `x > 0`, `C_0 > 0`, `C_H` real, `Gamma = exp(C_Gamma m^5 f L_x)`: if
`C_0^{-1} <= d_u Gamma^2 / D*` for all words and `C_0 Gamma^2 x^{C_H} <= |W|`, then
`x^{C_H} D* <= sum_u d_u`. This is the instance `I = W`, `card (ιf u) = d_u`, `sg = x^{-C_H}`,
`Gam = Gamma` of the root, in the form in which the second root `Lnk.frame_at_of` uses it (step `hRs`,
`TopDensityNGeSixteen.lean:549-562`, from `ChProviso_at`, first half, and `ChCode_at`). It is true
(`D* > 0` at a point: `Dstar_pos`; `Gamma > 0`; `x^{-C_H} > 0`). The abstract root is printed word for word
as P3.S2.R09 (b), which the printed proof cites. Left as printed.

### P14.S5.R08 (joint slope inequality for the family): left as printed

First root (`TopDensityNGeSixteen.lean:606`):
```
theorem frameF_of {eps : ℝ} (Fm : FamP eps) (CH C0 : ℝ) (hCH : 0 < CH) (hC0 : 1 ≤ C0)
    (hReal : FrameRealF Fm CH) (hLat : LatF Fm) (cPr : ChosenProviso Fm C0) (cCo : ChosenCode Fm C0 CH)
    (hNF : NuFullF Fm) : FrameF Fm CH
```
with (`QuadraticLogDerivCongr.lean:188, 258`)
```
def Frame_at (D : D7) (etaB eB : ℝ) : Prop :=
  ∃ η e : ℝ, 0 ≤ η ∧ η ≤ etaB ∧ 0 ≤ e ∧ e ≤ eB ∧
    ∀ HH : ℝ, sFrame D.div.Nu D.div.h - D.div.RR.muMinDual ≤ HH → 0 < HH →
      sFrame D.div.Nu D.div.h - Real.log (Fintype.card D.what₂.Word : ℝ) -
        (1 - D.what₂.delp)⁻¹ * (4 * uFrame D.div.Nu D.div.h * Real.log (1 + HH / uFrame D.div.Nu D.div.h) +
          (η + 4 * Real.sqrt e) * HH) ≤ D.div.RR.muDual
def FrameF (CH : ℝ) : Prop :=
  ∃ x0 : ℝ, ∀ x ≥ x0, ∃ etaB eB : ℝ, 0 ≤ etaB ∧ 0 ≤ eB ∧ eB ≤ 1 / 4 ∧
    (etaB + 4 * Real.sqrt eB) * x ^ CH ≤ 6 ∧ ∀ i : Fm.Ix x, Frame_at (Fm.D x i) etaB eB
```
Printed hypotheses: (H1) `LinkDIV`, (H2) `LinkIRR`, (H3) `LinkS C0`, (H4) `ChosenProviso`, (H5)
`ChosenCode`, (H6) the first half of `TuSize`, (H7) `RamRankF`, (H8) `NuFullF` and `J.MuRank`. Compared with
the root, `FrameRealF` and `LatF` are replaced by hypotheses from which Lean derives them:
`frameRealF_of''` (`:988`; `LinkDIV`, `LinkIRR`, `LinkS`, `ChosenProviso`, `NuFullF`, `MuRank`, `TuSize`,
`RamRankF`, `MatKF`), `matKF_of` (`:1348`), `ramShareF_of` (`:925`, which uses only `(hTu ..).1`), `latF`
(`QuadraticLogDerivCongr.lean:1338`) and `rrRankF_of` (`:1424`); this is the composite formed at the call
site `linkGLOBAL7_items` (`LinkMin.lean:716-719`). So the printed statement is a consequence of the root, not
the root; `rem:P14S5-R08` (1) says so in print. The conclusion agrees with `FrameF`, with the witnesses
that Lean's proofs construct named (`etaB = 5 x^{-C_H} + 3 sqrt(de)`, `de = varpi_x^2`, `eB = 2 varpi_x^2`
from `matRealF_of`), the order of quantifiers (`exists eta, e` before `for all H > 0`), the constants 5, 3,
4, 6, 1/4, `C_H > 0`, `C_0 >= 1`, and the convention `u_F log(1 + H/u_F) = 0` at `u_F = 0` stated
explicitly (Lean: `HH / 0 = 0`, `log 1 = 0`). True as printed; left as printed because the unit is the
composite by design and the difference from the root is declared in the remark.

## Notes on EXACT results (conventions of totality checked)

- P3.S1.R10d, R10e: `hnStep`, `slopeList`, `hnPoly` (`Statement.lean:36-43`) are the printed `L_{>= theta}`,
  `lambda_j` (index shifted by 1) and `P_L`; Lean's `sSup`/`sInf` junk values do not intervene for
  rho-lattices (R10 says so).
- P3.S1.R10j.L1: `c v ^ (2 * finrank ...)` is a natural power (`0^0 = 1`), the usual reading of the printed
  product.
- P3.S1.R10l: `leastSize`, `largestSize` of `DualPl` are the printed `size_min`, `size_max`; the printed
  equivalence with `mumax(A^vee) = -mumin(A)` was recomputed from `SizeMu` (`c = log 2/2 - logDisc/(2[K:Q])`)
  and agrees with `mu_dual`.
- P3.S1.R12 (c): `denIdeal T a = ∏ w ∈ T, w ^ (-(a w))` is the printed ideal; `A ≠ ⊥` follows from the
  standing hypothesis `phi(A) != 0`.
- P3.S1.R19 (b)(ii): `relIndex` is the printed index because (i) gives `Lambda` inside its dual; the index
  is finite since `S` embeds in a field and `det G != 0`.
- P14.S5.R02: `1/(T_u - 1)` is defined at every point (`ColumnsAtT.T_prime`: `T_u` is a prime, so
  `T_u >= 2`); thresholds `x_R` computed from `ev_pow_le_exp (1/2) eps 6` agree: `(24/eps)^{2/eps}`,
  `4^{8/(7 eps)}`.
- P14.S5.R05: the conventions `c_u = 0` if `dim pi_u = 0` and `(c_u c_u')^{-1/2} := 0` at `c_u c_u' = 0` are
  Lean's `x / 0 = 0` and `0 ^ (-(1/2)) = 0` (`S.c0`, `S.Kmat`), stated in print.
- P14.S5.R05a: thresholds `max(x_S, x_pr, x_DIV, 1)` and the sum of five absolute values agree with
  `matKF_of`, `matSF_of`; `GamOf` and `GamL` are the same expression.
- P14.S5.R06: `sFrame`, `uFrame` (`DataArith.lean:131-136`) are the printed `s_W`, `u_F`; the printed
  hypothesis `rk N_u > 0` removes Lean's `x/0`.
