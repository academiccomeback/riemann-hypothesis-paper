# Review of P6_S8_a (unit P6.S8.R01)

Referee pass on `sections/P6_S8_a.tex` (writer's draft) against the Lean archive. One unit (a definition with clauses (a) to (i)) and one remark.

## STATEMENT AUDIT

| id | first Lean root | verdict | what differed |
|---|---|---|---|
| res:P6.S8.R01 | `GlobalTheory.CuspMult.cuspMult` | DEVIATION | Clause (c), (A5): the Lean cuspidality condition `Formalism.L2.Theta.IsCuspFun` is `∫ n in 𝓕, φ (n * g) ∂μ = 0` with the Bochner integral, which is 0 by convention when the integrand is not integrable on 𝓕; the draft prints "∫_𝓕 φ(hg) dh = 0" without the convention (fault (a)). All other clauses EXACT (details below). |

Clause by clause (each unfolded to the definitions listed; all bodies read with `rhq.py src`):

| clause | Lean | verdict |
|---|---|---|
| (a) groups | `Formalism.L2.Theta.GA`, `matHom`, `infHom`, `finHom`, `GfC`, `GinfC`, `GQ`; `GenusMassVolumes.HR/HA/HFinIn` (topology: `topTens` = module topology, units topology), `Formalism.UG.UJ`, `cT`; `Formalism.IndefR.Lev.finE`; `Formalism.QuantumDeterminants.UH`; `Formalism.L2.Theta.lieAt` | EXACT |
| (b) archimedean family, ∂, ∂^ℂ, Cas, norm | `Formalism.IndefR.Datum.InfFam` (no `IsInfFam` hypothesis), `IsAtTau`, `atTau`, `oneP`, `Rder`, `conjAt`, `RderC`, `gelf` (cyclic index `idx (a+1)` in `Fin (k+1)`, `foldr` = composition), `normInf` | EXACT (the claim Z', Z'' ∈ 𝔤_τ needs G_τ hermitian invertible: see F6) |
| (c) (A1)-(A4) | `IsAutFun` (left, level, cont), `IsAutFunSm` (smooth, zfin, growth) | EXACT |
| (c) (A5) | `IsCuspFun`, `IsIsoFrame`, `NI`, `NIQ` | DEVIATION (F1) |
| (d) discrete-series models | `Formalism.IndefR.Mult.DSModel` (fields), `DSModel.rep`, `sm`; `Formalism.L2.Theta.IsEnum`, `SmoothVec`, `dRep`; `Formalism.MainNotions.S.IsDS`, `IsURepOn`, `IsIrredOn`, `IsSqIntOn` (`Formalism.REAL.muG` = `Measure.haar`), `IsWtOn`, `CDom`, `IsKTypeOf`, `vNormSq`; `Formalism.REAL.rhoC`, `rhoN`, `root`, `nsq`, `Jm` (true ↦ +1), `Kset`, `inUJ`; `Formalism.QuantumDeterminants.lowK`, `IsCRepOn` | EXACT (dπ: see F2) |
| (e) cuspidal multiplicity | `Formalism.IndefR.Mult.MMap`, `IsMultMap` (aut, cusp, lev vacuous for J = ∅, equiv, cont), `Mult`, `postOn`; `GlobalTheory.CuspMult.finRep`, `homInto`, `allMaps`, `cuspMult`; `Formalism.L2.Theta.rTr`, `Sobolev₂` (a list of lists: equivalent to a finite set after enlarging C) | EXACT |
| (f) representations | `GlobalTheory.PRep.IsSmooth`, `IsAdmissible`, `fixed`; Mathlib `Representation.IsIrreducible` via the archive lemma `GlobalTheory.CuspRep.isIrreducible_iff` (IsIrreducibleIff.lean 13-27, PROOF-READ: `Nontrivial V ∧` only invariant subspaces ⊥, ⊤) | EXACT |
| (g) good representations | `IsGoodRep`, `Formalism.IndefR.Lev.flag1L`, `withP`, `levG`, `levA`, `IsLevelLift`; `Formalism.L2.DIV.LevDat`, `LevelP.triv` (H = ⊥), `lev`, `parLev` (UA ⊓ St β ⊓ parah at Pg for `blkOf r t` ⊓ parah at Q for `blk2 r`), `parah`, `St`, `frGL`, `intGL`, `pullFr`, `redAt`, `redFn`, `ext1`, `rTup`, `upperLeftBlock`, `blkR` (submatrix `Fin.castLE`), `blkOf` (0-based `a < r`, Nat division), `blk2`, `blockTri` (Mathlib `BlockTriangular`: `b j < b i → M i j = 0`), `G0` | EXACT |
| (h) finite-adelic isometries | `IsFinIso` (isom, conj, frame incl. `Fin.cast`), `Formalism.L2.Herm.intAf` = `Formalism.UG.tensInt` of `intOE`, `intAd`; `resS`, `idS`, `cmpS`, `oToS` | EXACT |
| (i) equality of multiplicities | `MultEq`; `Formalism.IndefR.Links.Yc`, `Wc` (W_{i+1}), `LevCh.dat0` (r = k+m-1, t, Pg, Q = ∅), `LevCh.triv`, `RealDat` fields `hv0`, `eG`, `θ`, `MW`, `βY`, `βW`; `sg0`, `sgAt` (= σ_0 by `hv0`); `RealDat.eC`, `Formalism.L2.DIV.idemOf`, `chiIdem`; `Formalism.IndefR.Mult.parA`, `tparRec`, `tparHC`, `Formalism.BasicNotions.TH.TPar.Dpar` at j = 0 (third union empty, shift 0, sign `decide (i ≤ 0 ∨ Even i)` = true iff 0-based i even); `Formalism.BasicNotions.Ranks.r`, `Spaces.Y_rank`, `W_rank` | EXACT |

Quantifier order in (i): Lean `∀ i M₀ j Φ, IsFinIso → ∀ W σ, irreducible → admissible → good → equality` (all universal); the draft's order is equivalent. No Lean identifier in the printed statement. No object used before it is defined (P3.S4.R01, R01a, R01b, R02 are earlier; P4.S3.R11b is a pointer only).

## PROOF AUDIT

The unit is a definition; there is no proof. The remark `rem:P6.S8.R01.notes` contains short verifications, all re-done:
- (1) unitary representation: (fr g fr^{-1})^* J (fr g fr^{-1}) = (fr^{-1})^* g^* G_τ g fr^{-1} = J, correct; the induction for iterated derivatives under (A2) is correct (mixed partials of a C^∞ function). The sentence on where the convention "0 where the derivative does not exist" enters is inaccurate for (A4) (F5).
- (2) multiplicativity of y ↦ ȳ_𝔓 (Lean `redAt` is a monoid hom on `St β`), zero block rows > r_0 / columns ≤ r_0 for bl_𝔩-block triangular matrices, multiplicativity of the upper-left block (Lean `blkR` map_mul), kernel K_1, independence of the lifts: correct. Missing: that Par(B,𝔩) is a group (closed under inverses) and that the upper-left block is invertible, so that red_𝔩 lands in GL_{Σ,r_0} (F4). Lean: `blockTri` is a subgroup via `blockTriangular_inv_of_blockTriangular`.
- (3) the specialisation to 𝔩_0 = (r,t,Σ,∅): correct (rank Y_0 = r by `Spaces.Y_rank` at j = 0; P3.S4.R01a (C4)).

## FINDINGS (writer's draft)

F1 [major] (c), (A5): Bochner-integral convention dropped. Evidence: `Formalism.L2.Theta.IsCuspFun` integrates with `∫ n in 𝓕, φ ((n : GA D V) * g) ∂μ`, which is 0 for non-integrable integrands; the draft's "∫_𝓕 φ(hg) dh = 0" reads as "integrable with integral 0", strictly stronger. Fix: state the convention, and spell out the measure-theoretic fundamental domain (`IsFundamentalDomain`: null-measurable, almost every point has a translate in 𝓕, translates by distinct elements almost disjoint) and the topology on N_Ξ.

F2 [minor] (d): dπ^M_τ(X)w is defined as a derivative with no statement that it exists; Lean `dRep` is `deriv … 0` (0 if not differentiable). For smooth w it exists and is smooth, so the iterated derivatives in (F3) exist; this needs one line (exp(sX) ∈ U_τ(V) for X ∈ 𝔤_τ, multiplicativity of π^M on U_τ(V), boundedness of π^M(h)). Fix: add the sentence in (d) and the argument in Remark (1).

F3 [minor] (b), Conventions: the letter E is used for the host field and for the matrix units E_{αα'} inside the same statement (fault (d)). Fix: write the matrix units as 𝟏_{αα'} (`\mathbf 1_{\alpha\alpha'}`); the symbol is not used in the other chunks.

F4 [minor] Remark (2): the step "red_𝔩 is a homomorphism on Par_f" uses, without saying so, that Par(B,𝔩) is a subgroup and that the upper-left block of ȳ_𝔓 is invertible (needed already for red_𝔩(y) ∈ GL_{Σ,r_0} in (g)). Fix: add that invertible matrices block upper triangular for a function bl are those preserving the flag U_c = span{e_α : bl(α) ≤ c}, hence form a group, and that the block of ȳ_𝔓^{-1} inverts the block of ȳ_𝔓.

F5 [minor] Remark (1): "the convention … enters (A3) and (A4) only through functions of the space in (A3)" is inaccurate: (A4) differentiates only φ, so under (A2) the convention never enters (A4). Fix: reword.

F6 [minor] (b): "(so Z', Z'' ∈ 𝔤_τ …)" uses that G_τ is hermitian and invertible (needed for Z^{††} = Z and for G_τ^{-1}); unstated. Fix: add the reason (h hermitian non-degenerate, P3.S4.R01a (a); σ_τ(z̄) = conj σ_τ(z), P3.S4.R01a (b)).

F7 [minor] Conventions: "the inverse of the isomorphism κ(𝔓) → Ô_E/𝔓Ô_E" asserts an isomorphism without reason. Lean: `Formalism.L2.DIV.cmpS_bij` from `cmpS_surj` (Ô_F = O_F + N Ô_F with N = absolute norm of 𝔓, `integral_adele_approximation_holds`) and `cmpS_inj` (𝔓Ô_E ∩ O_E = 𝔓, `global_lattice_one_holds`), both PROOF-READ by the referee. Fix: add the one-line reason.

F8 [minor] Section opener: "This section proves (R09) that … the multiplicity … does not change" omits that P6.S8.R09 is proved under hypotheses (H1)-(H4) on the archimedean family, the models of the W_j, the gaps of the parameters and type vectors, and under cited classical theorems. Fix: say so.

F9 [minor] Evidence: `Representation.IsIrreducible` was marked INFERRED; the archive lemma `GlobalTheory.CuspRep.isIrreducible_iff` proves the characterisation used in (f). Fix: upgrade the evidence entry; likewise `cmpS_bij` is now PROOF-READ.

## COMPLETENESS

1 unit of 1 present, labelled `res:P6.S8.R01`, origin mark `\Origin{F}`, `\Lean` line with first root `GlobalTheory.CuspMult.cuspMult`. No ledger remark (none needed: nothing in the definition is unreconstructed).

## RULES W1-W12, DENSITY

W2, W6 (F3), W3 (remarks: F4, F7) as above. British spelling, no em dashes, no footnotes. Density: appropriate for a definition of this size; nothing to cut. Notes for the editors (not counted as findings of this draft): (i) `P6_S8_d.tex` cites "\cref{res:P6.S8.R01}\,(h)" for the multiplicity datum and for HC^0 (lines 164, 190); these are clause (i) here, (h) being the finite-adelic isometries; (ii) the models 𝖬_j of the multiplicity datum shadow the Hilbert spaces 𝖬_j of the rows datum (P3.S4.R01b (R8)); a rename would have to be made together with P6_S8_d.

## BUILD

`build_section.py … --name P6_S8_a_ref` on the draft: OK, 5 pages, undefined control sequences 0, multiply defined labels 0, overfull boxes 0; 15 undefined references (other sections).

## VERDICT

Unit P6.S8.R01: major (F1), otherwise minor. Repaired in place (see REVIEW RESPONSES in the evidence file).

## BUILD AFTER REPAIR

`build_section.py … --name P6_S8_a`: OK, 6 pages, undefined control sequences 0, multiply defined labels 0, overfull boxes 0 (max 0pt); 16 undefined references, all to other sections.
