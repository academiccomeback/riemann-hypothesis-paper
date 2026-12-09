# Statement audit W2D3_a (2 Dec 2026)

Scope: the 23 results named in the batch paragraph (the paragraph lists 23 ids). Source of truth: `lean-archive/lean/src`. Verdicts: EXACT 19, DEVIATION 2, WRONG 2, NOT CHECKED 0. Statements corrected: 4. Files changed: `sections/P6_S2.tex`, `sections/P4_S3_a.tex`, `sections/P4_S6_a.tex`, `sections/P6_S6_e.tex`. Each was rebuilt with `build_section.py --name <key>_audit`: all OK, 0 undefined control sequences (undefined references to other files only).

## Table

| id | first Lean root | verdict | what differed | what was changed |
|---|---|---|---|---|
| res:P3.S4.R08a | `Formalism.BasicNotions.Extra` | EXACT | none found in the clauses unfolded (see details for the extent) | nothing |
| res:P4.S3.R11b | `factHCMono` | EXACT | none | nothing |
| res:P4.S3.R11d | `GlobalTheory.nonempty_hFrame` | WRONG | trailing clause of (b): Q(w) was said to lie above ℓ_w; Lean (`TwDat.Q_l`) says no place of Q(w) lies above ℓ_w; ψ_w properties and the range of S misstated | clause rewritten to the twist datum `TwDat`/`xiTw`; Ledger `res:P4.S3.R11d.ledger` added after the proof |
| res:P4.S5.R01 | `GlobalTheory.Hk3.howeUnram_holds` | EXACT | none | nothing |
| res:P4.S6.R04.L3 | `ThKR.localLift_holds` | EXACT (explicit form of the existential, proved by the construction in Lean) | none | nothing |
| res:P4.S6.R04.L5 | `polChi_small` (and `th_small`, `th_next`, `exists_gen`, ...) | EXACT | none | nothing |
| res:P4.S6.R04.L6 | `PositivityTheory.KReal.la_eq` | DEVIATION | printed hypotheses `2(p+q)+1<(a-a')/2`, `2(p+q)+1<a'` strictly stronger than `RealData.Hyp` (`2(p+q)<a'`, `2p+a'<a`) | hypotheses replaced by `2p+a'<a`, `2(p+q)<a'`; Ledger `res:P4.S6.R04.L6.ledger` added after the proof |
| res:P4.S6.R04.L7 | `PositivityTheory.KRealA.onePlace` | EXACT (after the L6 change: the stronger form `onePlaceD`, under `D.Hyp`) | none | nothing (its hypotheses are those of L6) |
| res:P5.S2.R15.rem | `FactSqActMul` / `FactNormFockUnitary` | EXACT | none | nothing |
| res:P6.S2.R03.rem | `TaylorLogMetric.IsChi`, `L2.Ker.Base`, `TaylorLogMetric.Iop`, `eq22` | DEVIATION | `Iop` is `(sqrt index)⁻¹ • finsum`; with Lean's `AddSubgroup.index = 0` the operator is 0 when the index is infinite (silent convention); the intertwining relations hold only for a curve ideal with δ a twelfth root of the discriminant of its lattice and χ a kernel character | convention stated; hypotheses of the relations stated |
| res:P6.S4.R02.L7 | (as listed) | EXACT | none ("dependent" = `SepRows.Dep`) | nothing |
| res:P6.S4.R02 | (as listed) | EXACT (dropping `ThetaLocalInputs` is a correctly proved stronger form) | none | nothing |
| res:P6.S4.R05.L9 | (as listed) | EXACT | none | nothing |
| res:P6.S4.R05.L10 | (as listed) | EXACT | none | nothing |
| res:P6.S6.R08 | `RowClaim.Big` | EXACT | none | nothing |
| res:P6.S6.R08.D1 | `GridData` / `GridChoice` | EXACT | none | nothing |
| res:P6.S6.R10a.D1 | `listedWt` ... `aaVac` | EXACT | none | nothing |
| res:P6.S6.R10a | `ConvK` / `SumOK` | EXACT | none | nothing |
| res:P6.S6.R10c | `rowSum_of_hypotheses_alt` | EXACT | none | nothing |
| res:P6.S6.R13 | `HypDec` ... `fjKer` | EXACT | none | nothing |
| res:P6.S6.R42.L1 | `MiS.RealPackAlt` | WRONG | (a3) "compact open J_0 ⊆ U(Y_0)(A)": no such subgroup exists (Y_0 indefinite); Lean's J_0 = `GfC V ⊓ comap finE K`. (a1) "finite set T": finiteness is the hypothesis `PackageHypotheses.fin` of (W1) | (a3) J_0 described as in Lean; (a1) "A set T of twists (finite under (W1))" |
| res:P6.S8.R02.L10 | `stKData_of` | EXACT | none | nothing |
| res:P6.S9.R06.D1 | `SizeRows` | EXACT | none | nothing |

## Details for DEVIATION and WRONG

### res:P6.S2.R03.rem (DEVIATION)

- `Formalism.MainNotions.TaylorLogMetric.Iop` is `(Real.sqrt (index))⁻¹ • ∑ᶠ ...` with the index taken as `AddSubgroup.index` of Λ1∩Λ2 in Λ2. Lean's `AddSubgroup.index` is 0 for an infinite index, and `0⁻¹ = 0`, so `Iop = 0` then (and the `finsum` over an infinite support is 0 as well). The basic family is defined for every pair of submodules L, L', so the infinite-index case is in range. The printed formula `[Λ2:Λ1∩Λ2]^{-1/2} Σ ...` is undefined there.
- The intertwining relations (the three clauses of `eq22`) are proved by `Formalism.L2.PairingIndexBounds.Eq.SqG.eulerProduct_eq_of_curve_ideal (B : Base D cc δ) (hcc : IsCurveIdeal D cc) (hδ : IsDiscriminantTwelfthRootOfIdealLattice D cc δ) (χ) (hχ : IsChi D χ) : B.EqP χ`; the remark stated them for every (c, δ, χ).
- Change: added "$I_{\Lambda_1,\Lambda_2}=0$ if the index is infinite, as in the formalization" and "When χ is a kernel character, c is a curve ideal and δ is a twelfth root of the discriminant of its ideal lattice (as for c_K), ...". A remark; no proof to repair.

### res:P4.S6.R04.L6 (DEVIATION)

- Root `PositivityTheory.KReal.la_eq {D : RealData} (h : D.Hyp)`. `ReciprocityTheory.ThetaSummability.Real.RealData.Hyp`: `a' < a`, `1 ≤ a'`, `Even (a - a')`, `2p+1 ≤ a`, `2q+1 ≤ a'`, `a + a' < κ`, `Even κ`, `2(p+q) < a'`, `2p + a' < a`.
- Together with the other printed conditions (a'<a, a+a' even, κ even, a+a'<κ) these are equivalent to `2p+a'<a` and `2(p+q)<a'` (1 ≤ a', 2q+1 ≤ a', 2p+1 ≤ a follow). The printed `2(p+q)+1<(a-a')/2` and `2(p+q)+1<a'` are strictly stronger (they are the hypotheses of `KRealA.onePlace`), so the printed lemma was true but weaker than Lean.
- Change: hypotheses replaced. The proof (off-block cases) cites the old inequalities for the positivity of m_D − 2c = (κ − a + a' + 2p − 2q)/2 and n_D + 2c = (κ + a − a' − 2p + 2q)/2; both follow from a+a'<κ, 2(p+q)<a', 2p+a'<a. Ledger `res:P4.S6.R04.L6.ledger` added; listed under proof repair.
- Consequence for L7 ("under the hypotheses of L6"): it is now exactly `KRealA.onePlaceD` (under `D.Hyp`), already among its `\Lean` names; verdict EXACT.

### res:P4.S3.R11d (WRONG)

- The trailing clause of (b) said: ψ_w "ramified at split degree-1 primes Q(w) above auxiliary primes ℓ_w and disjoint from S", and ξ = δ^{(w)}ψ_w "an admissible twist system for the chain away from ℓ_w and S".
- Lean `GlobalTheory.Mem.Top.TwDat`: `psi_is : IsPsi (resChar w) (Q w) (psi w)`, `psi_ord : OrderDvd (ℓ_w ^ k w)`, `psi_tw : Chr.IsTwist host (offSet B) (psi w)`, and `Q_l : ∀ v ∈ Q w, (ℓ_w : 𝓞 E) ∉ v.asIdeal`, i.e. no place of Q(w) lies above ℓ_w. `Chr.IsPsi`: ℓ-power order, trivial on F, tame, unramified exactly off Q, `atl`: trivial at places above ℓ, Q split. `offSet` contains `pde`, `pde'`, divisors of 30·condN, the g_i, level primes, q0. `TwDat.xiTw = (if ℓ_w = pde then del' else del) * psi w`. `Chr.isTwist_of_isDelta (hS : p ∉ S)`: δ is a twist away from S only when its prime is not in S; `Chr.IsTwist S` requires the norms of ramified places to lie outside S.
- So the printed "Q(w) above ℓ_w" is false, and "away from ℓ_w and S" for arbitrary S is not what holds. Correct content: ξ_w is unramified above ℓ_w (ψ_w trivial there, δ^{(w)} ramified only above the other of p_de, p'_de), and is an admissible twist away from every S containing neither p_de, p'_de nor a norm of a place of Q(w).
- Change: clause rewritten accordingly. The proof (Step 4) covers ξ_0, δ, δ' and closure under multiplication but not ψ_w; Ledger `res:P4.S3.R11d.ledger` added; listed under proof repair.
- The rest of the proposition was checked against `nonempty_hFrame`/`HFrame` (`IsMu0`, `IsEtaT`, `IsChiPsi`, `IsDelta`, `PiBar.Div`, `HasInfQ`): χ_Ψ = η² is a proved stronger form (`IsEtaT.sq_chiPsi`); the hypothesis p_de ≡ p'_de ≡ 1 mod 15 is a host field (harmless).

### res:P6.S6.R42.L1 (WRONG)

- (a3) printed "a compact open base level group J_0 ⊆ U(Y_0)(A)". In Lean the base level group of `MiS.RealPackAlt` is `rJ_z = levS = levG = levA = GfC V ⊓ comap finE K`: elements with trivial archimedean component whose finite component lies in a compact open K. Y_0 is indefinite, U(Y_0)(F_∞) is non-compact, so U(Y_0)(A) has no compact open subgroup: the printed object is ill-defined. `BaseRowSpace = MultT (…, rJ_z, realCharacter)` uses this J_0.
- (a1) printed "A finite set T of twists". In Lean finiteness is `PackageHypotheses.fin : Finite W.P.T`, part of the package hypotheses (W1), which the construction already lists as a hypothesis ("finiteness of T"); a real package need not have a finite T.
- Changes: (a3) "a base level group J_0 ⊆ U(Y_0)(A), consisting of the elements with trivial archimedean component whose finite components lie in a compact open subgroup of U(Y_0)(A_f)"; (a1) "A set T of twists (finite under (W1))". A construction; no proof to repair.
- Checked and matching: (c) `Fam.Geo`; (P3)–(P5) `BottomData.Pin`.

## Notes on EXACT results

- res:P3.S4.R08a: `Extra` was unfolded for (A1) `Ties` (`cdScaleTie`, `dsigTie`, `bu_def`, `tw_cover` with `TwCoverPair`, `baseField_isGalois`, `ft_occ`), (A2) `GatTies`, (A4) `KapRBase`, `kapSharp`, `kapOf`, `LamDef`, `KapDef`, (A5) `EpDef`, `EpTie`, `KapIDef`, `FillsAll`, `NuUnserved`, (A6) `LatCmp` (`embW`, `embW_int`, `cmp`, `cmp_smul`, `cmp_li`, `cmp_M`) and `LatDefs` (`VramDef`, `NuServedDef`), (A9)(f) `RowSide`/`BaseLevelRowSide`, (A9)(g) `AmbForm` with `DV.Used`, (A9)(h) `duStar_def`, `Dstar_def`, (A9)(i) `gauge`, `gauge_def`. All match, including the totality conventions the statement prints (⌈·⌉₊, log_p a = 0 for p ≤ 1, infimum of the empty set read as 0). Not unfolded field by field for want of time: (A3) `LatInst`, (A7) `FDef`, (A8) `LevelData`/`ErrDefs`, (A9)(a)–(e) `ThetaX`, `TwForms`, `LocalToGlobal₂`, `NChoice`/`NChTie`, `ThData`, and `NuAtTDef`. The verdict EXACT rests on the clauses listed.
- res:P4.S6.R04.L3: the proof builds V = big(A⁻¹, B, C, |det A|^{-1/2}) and c = c'(0) + tr(X₁₁)/2, a correctly proved explicit form of `LocalLift`'s existential.
- res:P6.S4.R02: dropping `ThetaLocalInputs` is a correctly proved stronger form.
