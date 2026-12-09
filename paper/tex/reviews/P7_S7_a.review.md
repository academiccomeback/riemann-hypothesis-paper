# Review: P7_S7_a (Part VII, section 7 "Local lattice theory at an inert prime", chunk 1 of 11)

File reviewed: `tex/sections/P7_S7_a.tex` (writer's draft), evidence `P7_S7_a.evidence.md`.
Units: 1 (`P7.S7.R01`, definition, [Origin F | Mode prove | Evidence SR | Ready B]), plus the unnumbered-in-blueprint remark `res:P7.S7.R01.rem`.

## Overall verdict: minor

The definition matches the Lean clause by clause. Every proof in the remark is correct. There are five minor findings: totality and scope conventions, notation clashes, and one missing converse. All five are repaired in place.

## Unit P7.S7.R01: verdict minor

### Statement check (all PROOF-READ against the Lean bodies)

Lean read: `Formalism.MainNotions.G.HidaSetting` (15 fields, UnramifiedQuadraticSetting.lean:12-29), `UnramifiedQuadraticSetting`, `IsBaseWeight`, `IsDominant`, `lamAt`, `nuOf`, `Ar`, `H0`, `Hten`, `Vsp`, `dimV`, `toV`, `HL`, `colSpan`, `IsLattice`, `twistVec`, `extO`, `Edge`, `IsEdge`, `LeAt`, `HLe`, `scale`, `Re`, `Re'`, `be`, `Nsrc`, `Ntgt`, `GoodRankK`, `LPprimeAt`, `LPprime` (whole file read, lines 1-255), and `Formalism.GradedWeylDivisibility.dualWeyl`, `colW`, `colAddGen`, `rowAct` (StatementA.lean), `tensorLat`, `blockEmb`, `dualLat`, `nablaL`, `nablaLTw` (StatementD.lean).

Checked and correct:
- (F1)-(F5) are `prime, five_le, two_le, even`; `p_unif, res_card, IsAdicComplete (p)`; `frob, period`; `ι_comp, finite, complete_O`; `w_sq`. The unramified quadratic setting is `Irreducible w`, `Nat.card (O/(w)) = p^(2n')` and every integer is a square.
- Base weight: the inner index range 0 < c < k-1 is right (`0 < i.val < m`, m = k-1). The twisted component is right (`i.rev` = k-1-c). ν(λ)_c = max(0, λ_c - λ_{k-1}) is `toNat`. Ar sums over c < min(r,k).
- (D1) is `weightedHomogeneousSubmodule` with `colW = Pi.single c 1`, i.e. column degrees ν_c. (D2) is `colAddGen l j` with l < j: column j gets z times column l, so c' = l < c = j is correct. F(g y) is `rowAct`.
- `tensorLat` is the span of the products ∏_s blockEmb_s(F_s). V uses ⊥ for non-antitone components. `dimV` is finrank.
- H^0 is the infimum over g with det g a unit and L = colSpan_O g of det(g)^{-λ_{k-1}} · {F : F(g y) ∈ image of D_O(ν)}. Its value is ⊥ if λ is not antitone.
- L_s(e) = extO(src) ⊔ span{w^{-1} • twistVec(p•v)}. R_e and R'_e are scaled by w^{-Ar}. N_src and N_tgt are as printed. The pairing is G(p^{Ar} F).
- (LP1)-(LP4) is `LPprimeAt`, quantifier for quantifier. `GoodRankK` with π = p is unfolded correctly, including the existential n with (1-κ)dim V ≤ n. LP' is 4(D+1) ≤ c* together with LP'_L for every lattice L.
- First Lean root `HidaSetting` is the statement printed in (a). Every name in the `\Lean` line exists (checked with `rhq.py sig`).
- The root `Formalism.MainNotions.G.tool_statements_hold` was dropped. It is a statement about a point `D7`: `CovariantDegrees.Conclusion1 D ∧ Conclusion2 D ∧ HyperplaneRank D`, from `ExtremalProjectorTools`. It is unrelated to this definition, so dropping it and reporting it is correct. No other unit lists it. Editor action: re-home it. This is not a finding against the text.

### Proof check (Remark res:P7.S7.R01.rem)

The remark proves its items in the text. Each item was redone:
- (i) Non-vanishing of p and ϖ, and injectivity of ι_0 from ι∘(W→Q) = (O→K)∘ι_0. Also ϖ^{-1}p = ϖ. Correct.
- (ii) σ preserves W, and σ^{-1} = σ^{n'-1}. The residue map is Frobenius, so the order is exactly n'. Correct.
- (iii) tgt is free of rank k, so tgt/src ≅ (W/pW)^r and r ≤ k. Correct. Used downstream (P7_S7_j).
- (iv) V = 0 if some component is not antitone, and V is finite-dimensional by (D1). Correct.
- (v) u is injective because p^D ≠ 0. Correct.
- (vi) F(hy)(gy) = F(hgy), which gives the description of each term of H^0. Correct. The orientation sentence (dual Weyl module) is correct as orientation and is marked as unused.

### Findings (as found in the draft)

1. **minor (totality convention).** In (e), "tgt e/src e has exactly p^{n'r} elements" translates `Nat.card (...) = p ^ (n' * r)` in `IsEdge`. Lean's Nat.card counts an infinite set as 0. The text says the objects are defined "for arbitrary such data, as in the formalization", but the case p^{n'r} = 0 (p = 0, n'r ≥ 1) silently differs. Fix: add a parenthesis stating the convention and noting that it is void in a datum (p ≥ 5).
2. **minor (scope).** In (g), LP'_L was defined only for W-lattices L. `LPprimeAt` takes an arbitrary W-submodule L. Formalization statements apply it to arbitrary submodules: `Formalism.MainNotions.Pf14.S7` (ManyEdges.lean:100-108) and `Formalism.L2.G.Model.lpAt_nondom` (LPBase.lean:244). Only LP' restricts to lattices (`LPprime`: `∀ L, IsLattice W L → ...`). Fix: define LP'_L for every W-submodule.
3. **minor (standing assumptions).** The closing sentence "They are defined for arbitrary such data, as in the formalization" misdescribes the Lean. Lean's definitions (b)-(g) need only commutative rings W, O, fields Q, K and ring maps. That W, O are DVRs with fraction fields Q, K is assumed only with `HidaSetting`: as instance arguments, and as the fields `frac_alt`, `frac_O`. The draft makes these an ambient assumption of (a). This is harmless but not "as in the formalization". Fix: rewrite the sentence. Say which conditions are left out of the definitions, state what the formalization assumes, and state that the paper uses the objects only under the standing assumptions of (a).
4. **minor (completeness of Remark (iv)).** The remark proves "dominant ⇒ every twisted component non-increasing" but not the converse. The formalization uses the converse in `Formalism.L2.G.Model.Vsp_bot` (V = ⊥ when λ_0 is not dominant), which is behind `lpAt_nondom`. Fix: state the equivalence, give the two-line proof, and conclude V = 0 for non-dominant λ_0.
5. **minor (notation, W6/C.1).** Remark (ii) uses e for an exponent although e denotes an edge in (e) and in Remark (iii). Remark (ii) also uses X as an indeterminate, and the Conventions paragraph names a module X; X is the definite chain, as the writer's own evidence notes. Fix: exponent l, indeterminate z (already the formal variable of (D2)), and no letter for the module.

### Completeness, rules, density
- The unit is present with label `res:P7.S7.R01`, `\Origin{F}` and a `\Lean` line. File order is trivial (1 unit). The Ledger is empty, which is justified: nothing is left unreconstructed.
- W3: no forbidden phrases. W7: no Lean identifiers in the running text. W10: British spelling and no em dashes. W11: no novelty or voice issues.
- Density: appropriate for a definition (about 4 to 5 pp, estimate 4). Remark (ii) is textbook but short, and it answers a sketch-vs-Lean disagreement, so it is kept. Remark items (i) and (iii) are cited by later chunks (P7_S7_h, P7_S7_j), so the item numbering is kept.
- Intro paragraph: the cross-references (R33, R13, R40, R21, R38, R13a-R13e, R41, R41a-R41c, P7.S8.R08) agree with the blueprint titles and deps.

### Build
`build_section.py ... --name P7_S7_a_ref` on the draft: OK, 5 pages, 0 undefined control sequences, 13 undefined references (other sections), 0 overfull boxes > 10pt.

## Repairs made
All five findings are fixed in `P7_S7_a.tex`. Responses are in the evidence file under "REVIEW RESPONSES". The repaired section was rebuilt under `--name P7_S7_a` (see the evidence file).
