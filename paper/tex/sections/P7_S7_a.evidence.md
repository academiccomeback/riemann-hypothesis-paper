# Evidence: P7_S7_a (section "Local lattice theory at an inert prime", chunk 1 of 11)

Unit written: `P7.S7.R01` (definition, [Origin F | Mode prove | Evidence SR | Ready B]), label `res:P7.S7.R01`,
plus `res:P7.S7.R01.rem` (remark: elementary consequences, proved in the text).

## Lean declarations read

All in `Formalism/SharpRestriction/GrowthBounds/UnramifiedQuadraticSetting.lean` (namespace `Formalism.MainNotions.G`, whole file, lines 1-255, read)
and `Formalism/GradedWeylDivisibility/StatementA.lean`, `StatementD.lean`. For definitions "PROOF-READ" means the full body was read
and the printed definition follows it clause by clause.

| declaration | status | printed as |
|---|---|---|
| `Formalism.MainNotions.G.HidaSetting` (structure, 15 fields) | PROOF-READ (all fields) | (a) local Frobenius datum, (F1)-(F5) |
| `Formalism.MainNotions.G.UnramifiedQuadraticSetting` | PROOF-READ | (a) unramified quadratic setting |
| `Formalism.MainNotions.G.IsDominant`, `IsBaseWeight` | PROOF-READ | (b) dominant, base weight (not in lean_roots; added) |
| `lamAt`, `nuOf`, `Ar` | PROOF-READ | (b) twisted components, nu(lambda), Ar_r |
| `Formalism.GradedWeylDivisibility.dualWeyl`, `colW`, `colAddGen`, `rowAct` | PROOF-READ | (c) D_R(nu) with (D1), (D2); F(g y) |
| `Formalism.GradedWeylDivisibility.tensorLat`, `blockEmb` | PROOF-READ | (c) tensor of submodules, F(y_s) |
| `Vsp`, `dimV` | PROOF-READ | (c) V_{lambda_0}, dim |
| `Formalism.GradedWeylDivisibility.dualLat` | PROOF-READ | (c) M^vee |
| `IsLattice`, `colSpan` | PROOF-READ | (d) lattices g R^k |
| `Formalism.GradedWeylDivisibility.nablaL`, `nablaLTw` | PROOF-READ | (d) terms of H^0 |
| `H0`, `Hten`, `twistVec`, `extO`, `toV`, `HL` | PROOF-READ | (d) H^0(lambda, L), induced module HL(L) |
| `Edge`, `IsEdge` | PROOF-READ | (e) edges of type r |
| `LeAt`, `HLe`, `scale`, `Re`, `Re'` | PROOF-READ | (e) L_s(e), HL(e), R_e, R'_e |
| `Nsrc`, `Ntgt`, `be` | PROOF-READ | (f) |
| `GoodRankK`, `LPprimeAt`, `LPprime` | PROOF-READ | (g) (LP1)-(LP4), LP' |
| `Formalism.GradedWeylDivisibility.NablaLTwMem` (a Prop, not a theorem) | STATEMENT-READ | not used; the reformulation in Remark (vi) is proved in the text |
| users `kapISet`, `LPOneEvery`, `CornerGLContinuity.OrbitLatticeBounds` | STATEMENT-READ | only to see how LP' is instantiated (r = 1, k-dimensional weights in kapISet) |
| `Formalism.MainNotions.G.tool_statements_hold` | STATEMENT-READ (and its proof term, 3 lines) | NOT printed: see "False root" below |

Root check: the first Lean root `HidaSetting` is the structure printed as (a); OK.

## False root (to the editors)

`Formalism.MainNotions.G.tool_statements_hold (h : ExtremalProjectorTools) (D : D7) : CovariantDegrees.Conclusion1 D ∧ CovariantDegrees.Conclusion2 D ∧ CovariantDegrees.HyperplaneRank D`
(PlaneCountTheoremWithConstants.lean:1009, dom = 630) is a theorem about a point `D7` (covariant degrees, extremal projector tools). Its statement and
its direct dependencies (`GLWeightTheory.problem_holds`, `ColumnFamilies.splitting_package_holds`, `ColumnFamilies.Top.a2`, ...) mention none of the
objects of this definition. It cannot be carried by a 4-page ROUTINE definition and is neither stated nor proved here; it is left out of the `\Lean`
line. No other unit of the blueprint lists it as a root (checked over all results_part*.jsonl). It needs a home unit.

## Disagreements between sketch and Lean (Lean followed)

1. Sketch: "Frobenius sigma of order n'". Lean: only `sigma^n' = 1` and the congruence `sigma(x) = x^p + p y` on W. The exact order n' is derived in Remark (ii).
2. Sketch: "O ⊇ W a finite DVR". Lean: a finite ring homomorphism `j : W → O` compatible with `ι`; injectivity of j is derived in Remark (i).
3. Sketch: "for a dominant base weight lambda_0". `LPprime` assumes neither dominance nor base weight; these are the separate predicates `IsDominant`,
   `IsBaseWeight` (hypotheses of the users, e.g. `kapISet`, `LPOneEvery`). For non-dominant twisted components Lean puts the factor `⊥`, so V = 0 and
   H^0 = 0; printed literally, with Remark (iv).
4. Sketch: "HL(L) the induced O-lattice". Lean: an O-submodule of V (intersection of `Hten` with `Vsp`); that it is a lattice is not part of the
   definition and is not claimed in the text.
5. Sketch: "a submodule of rank n ≥ (1-kappa) dim V of N_tgt(L) on which the pairings realise p^D times a coordinate system". Lean (`GoodRankK`):
   an O-linear map u : O^n → N_tgt and a matrix Z over O with Σ_i Z_{βi} be(F_i, u x) = p^D x_β. Printed literally as (LP4); injectivity of u
   (hence "submodule of rank n") is proved in Remark (v) under a local Frobenius datum.
6. Sketch: "edge of type r of the building". Lean: a pair (src, tgt) of W-lattices with p·tgt ⊆ src ⊆ tgt and #(tgt/src) = p^(n' r); no building.
   Printed literally; Remark (iii) gives tgt/src ≅ (W/pW)^r and r ≤ k.
7. Sketch: "GL_{m+1}". Lean `lam0 : Fin n' → Fin (m+1) → ℤ`; in `kapISet` (Local Theorem I) m + 1 = `D.R.k - 1 + 1`, i.e. the rank k. The paper writes
   the rank as sans-serif k to keep m, k free.
8. The definitions are total in Lean (no setting hypothesis in `LPprime`; `0⁻¹ = 0`, `0^(negative) = 0`). Printed: defined for arbitrary data, with the
   convention stated in (e)/(f), and Remark (i) shows it is void in a local Frobenius datum. LP' does not depend on `j` (ι_0).

## Notation changes (proposed to the editors)

`HidaSetting` → "local Frobenius datum" (the name "Hida setting" is already used in the paper for the datum of `P6.S6.R43a`, see P14_S2_g.tex);
W, Qq, O, Kf → sans-serif W, Q, O, K (W is the window set); j → ι_0 (j fixed); w → ϖ; m+1 → k (sans-serif); r, t, n → sans-serif r, t, n (fixed letters);
number of edges M → sans-serif N; matrix M → Z; TT → sans-serif T; a, b → bold a, b (as in P7_S1); c → sans-serif c; `LeAt` → L_s(e); `HLe` → HL(e);
`Re`, `Re'` → calligraphic R_e, R'_e (R is the row lattice); `be` → ⟨F, G⟩; `Ar` → Ar_r; `GoodRankK` unfolded into (LP4); polynomial variables y_{α,c}
(X is the definite chain).

## Results used that are not in deps

None. The remark uses only elementary algebra (DVRs, finite fields, free modules) proved in the text. The orientation sentence on dual Weyl modules
(Remark (vi), with a reference to Jantzen, Part II, Ch. 2) is explicitly marked as not used; it was not checked against Lean.

## STATEMENT PASS (unit is Ready B; recorded for completeness)

Every Lean predicate is unfolded down to: DVRs, fraction fields, ring homomorphisms, polynomial rings, submodules and spans, intersections, duals.
No Lean identifier remains in the printed definition. Empty intersections are made explicit (whole module), as is the case of a non-antitone weight (⊥).

## Ledger

None.

## Other observations

- `P3.S4.R01e` (results_part3.jsonl, earlier in file order) lists `P7.S7.R01` among its deps: a forward edge for the order check.
- `IsTypeV`, `posAdd`, `IsEdgeBasis`, `order`, `predual`, `ofV`, `latDual`, `Edge.dual`, `LPprimeOne`, `LPBaseChange` and the good-orbit numerics
  (`goodU` ... `IsGoodOrbit`, defined in P2.S4.R05a) are in the same file and are not printed here.

## Build

`build_section.py ... --name P7_S7_a`: OK, pages = 5, 0 undefined control sequences, 13 undefined references (other sections), 0 overfull boxes > 10pt.

## REVIEW RESPONSES

Referee review: `tex/reviews/P7_S7_a.review.md`. There were 5 minor findings and no blocker or major. All are fixed in place, and every changed sentence was re-checked against the Lean.

1. (minor, Nat.card in `IsEdge`) Fixed. Item (e) now says that the formalization counts an infinite set as having 0 elements, so for p = 0 and n'r ≥ 1 its condition means an infinite quotient, and that this is void in a datum (p ≥ 5). Source: `IsEdge`, `Nat.card ... = p ^ (n' * r)`. PROOF-READ.
2. (minor, scope of LP'_L) Fixed. LP'_L is now defined for every W-submodule L, as `LPprimeAt` is; it is applied to arbitrary L in `Formalism.MainNotions.Pf14.S7` and `Formalism.L2.G.Model.lpAt_nondom`. LP' still quantifies over lattices only, as in `LPprime`. PROOF-READ.
3. (minor, standing assumptions) Fixed. The closing sentence now lists the conditions left out of the definitions: (F1)-(F5), the unramified conditions, dominance and the base weight. It states that the formalization's definitions need only rings and fields with structure maps, and that the DVR and fraction-field assumptions come only with `HidaSetting` (instance arguments, fields `frac_alt`, `frac_O`). It says that the paper uses the objects under the standing assumptions of (a). PROOF-READ.
4. (minor, Remark (iv) converse) Fixed. Remark (iv) now proves that λ_0 is dominant if and only if every twisted component is non-increasing, so V = 0 for non-dominant λ_0. Lean counterpart: `Formalism.L2.G.Model.Vsp_bot`, whose proof body was read and follows the same reversal argument. PROOF-READ.
5. (minor, letters e and X) Fixed. In Remark (ii) the exponent is now l and the indeterminate is z. The Conventions paragraph no longer names a module X.

Not changed: the dropped root `Formalism.MainNotions.G.tool_statements_hold` (see "False root"); the referee confirmed it is unrelated to this unit, and editors must re-home it.

Rebuild after repair, `build_section.py ... --name P7_S7_a`: OK, pages = 5, 0 undefined control sequences, 13 undefined references (other sections), 0 multiply defined labels, 0 overfull boxes > 10pt.
