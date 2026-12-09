# Evidence for P6_S8_a (unit P6.S8.R01)

Unit: P6.S8.R01, definition, "Cuspidal multiplicity; good representations; finite-adelic isometries".
Tag: [Origin F | Mode prove | Evidence PR | Ready C]. Census: audit_C12#C12-R60 (read).
Output: `\label{res:P6.S8.R01}` (definition, clauses (a) to (i)) and `\label{rem:P6.S8.R01.notes}` (remark (1) to (3)).

## Lean declarations read

All in the archive; "READ" = the whole declaration body was read with `rhq.py src` / `rhq.py file`.

Roots of the unit (first root confirmed as the statement of the unit):
- `GlobalTheory.CuspMult.cuspMult` (FinRepApply.lean 63-66) - READ (definition body). Clause (e).
- `GlobalTheory.CuspMult.allMaps` (60-62) - READ: `Mult θ M ∅ (fun _ => 1)`. Clause (e).
- `GlobalTheory.CuspMult.IsGoodRep` (109-112) - READ. Clause (g).
- `GlobalTheory.CuspMult.IsFinIso` (73-82) - READ (fields isom, conj, frame). Clause (h). Also a Lean root of P6.S8.R08 (duplicate root; defined here because MultEq needs it).
- `GlobalTheory.CuspMult.MultEq` (118-125) - READ. Clause (i). Not in lean_roots of any unit; the census entry C12-R60 and the sketch include it, and P6.S8.R09 concludes `MultEq R`.

Unfolded (definition bodies READ):
- `GlobalTheory.CuspMult.homInto`, `finRep`, `finRep_apply` (FinRepApply.lean 20-58).
- `Formalism.IndefR.Mult.DSModel`, `DSModel.rep`, `DSModel.sm`, `DSModel.Vec`, `MMap`, `IsMultMap`, `Mult`, `postOn`, `parA`, `parB`, `dualPar`, `tparHC`, `tparRec` (ScalarOnPartsFull.lean 15-111, 227-228).
- `Formalism.L2.Theta.GA`, `matHom`, `infHom`, `finHom`, `GfC`, `GinfC`, `GQ`, `IsInfFam`, `IsAtTau`, `IsAutFun`, `rTr`, `IsCuspFun`, `IsIsoFrame`, `NI`, `NIQ` (IsAutFunDef.lean 13-71).
- `Formalism.L2.Theta.atTau`, `lieAt`, `oneP`, `Rder`, `conjAt`, `RderC`, `gelf`, `normInf`, `IsAutFunSm` (TiedSmooth.lean 16-50).
- `Formalism.L2.Theta.SmoothVec`, `dRep`, `Sobolev₂` (TiedType.lean 18-27); `Formalism.L2.Theta.IsEnum` (DefsReal.lean 13-15).
- `Formalism.MainNotions.S.IsURepOn`, `IsIrredOn`, `IsSqIntOn`, `IsWtOn`, `CDom`, `IsKStableOn`, `IsKTypeOf`, `vNormSq`, `UJset`, `IsDS` (RelevantZeroGramTerms.lean 16-77); `Formalism.QuantumDeterminants.lowK`, `IsCRepOn`, `UH`; `Formalism.REAL.rhoC`, `rhoN`, `root`, `nsq`, `Jm`, `Kset`, `inUJ`, `UJ` (statement), `muG`.
- `Formalism.MainNotions.GlobalTheoryTheory.GenusMassVolumes.HR`, `HA`, `HFin`, `HFinIn`, `sigR`, `inclR`, `JR`, `AF`, `Ainf`, `Af`, `fstA`, `sndA`; `Formalism.MainNotions.StandardLattice.infMat`, `finMat`, `IsInfEmb`.
- `Formalism.UG.cT`, `hform`, `UJ`, `bc`, `sigR`, `inclE`, `UPts`, `ratPts`, `tensInt`, `intAd`, `intOE` (SatakeDualWeyl/Statement.lean).
- `Formalism.BasicNotions.TH.HSp`, `tauE`, `gramAt`, `SPar`, `TPar` (fields), `TPar.Dpar` (DataTheta.lean 489-544); `Formalism.BasicNotions.Host.emb`.
- `Formalism.IndefR.Lev.EAf`, `swapAE`, `finE`, `levA`, `datY`, `withP`, `flagL`, `flag1L`, `levG`, `levChi`, `IsLevelLift` (SubgroupCharExtensionOneApply.lean 14-98).
- `Formalism.L2.DIV.blk2`, `blkOf`, `blockTri`, `blkR`, `ext1`, `upperLeftBlock`, `dBlk`, `oToS`, `idS`, `cmpS`, `Pl`, `kP`, `resS`, `intGL`, `frGL`, `St`, `pullFr`, `redAt`, `redFn`, `IsFrame`, `parah`, `UA`, `UQ`, `G0`, `LevelP`, `LevelP.triv`, `LevelP.full`, `LevDat`, `Kg`, `parLev`, `rTup`, `rHom`, `lev`, `levFn`, `levChar` (DefGroup.lean 18-743); `Formalism.L2.Herm.Af`, `intAf`, `hatL`, `UAf`, `UFin`.
- `Formalism.L2.DIV.chiIdem`, `idemOf` (GoodPartHermitianSpec.lean 21-24); `Formalism.L2.DIV.FamIn` (field list).
- `GlobalTheory.PRep.eig`, `fixed`, `IsSmooth`, `IsAdmissible` (SmoothPartStable.lean 9-77).
- `Formalism.IndefR.Links.RealDat` (field list, LinksDefs.lean 516-622: only the fields used by MultEq were interpreted: `hv0`, `eG`, `θ`, `MW`, and from `LevCh`: `Pg`, `βY`, `βW`), `Formalism.IndefR.Links.LevCh` (fields 388-419), `LevCh.dat0`, `LevCh.triv`, `RealDat.eC`, `sg0`, `sgAt`, `Yc`, `Wc`, `Vc`, `Ptw`, `Formalism.IndefR.Datum.InfFam`.

PROOF-READ (support of Remark (2)): `Formalism.L2.DIV.rTup_one`, `rTup_mul`, `rTup_inv`, the subgroup proof of `lev`, `blockTri_blkOf_le`, `extendOne_of_mem`, `extendMatrixByIdentityAlongIndices_mul`, `redFn_mul`. Remark (2) gives the same argument in matrix language (reduction multiplicative on the conjugated integral group; upper-left block multiplicative on block-upper-triangular matrices).

PROOF-READ by the referee: `Formalism.L2.DIV.cmpS_bij`, `cmpS_surj` (O^_F = O_F + N O^_F via `Formalism.UG.P.integral_adele_approximation_holds`, N = absNorm P in P), `cmpS_inj` (via `Formalism.UG.P.global_lattice_one_holds`): the residue-field isomorphism used for the reduction map (Conventions). Mathlib's `Representation.IsIrreducible`: its meaning "non-zero, only invariant subspaces 0 and the whole space" is the archive lemma `GlobalTheory.CuspRep.isIrreducible_iff` (Development/AbelianVarietyTheory/Definitions/AutomorphicMembership/IsIrreducibleIff.lean 13-27, PROOF-READ by the referee: `ρ.IsIrreducible ↔ Nontrivial V ∧ ∀ W, invariant → W = ⊥ ∨ W = ⊤`). STATEMENT only: Mathlib's `MeasureTheory.IsFundamentalDomain`, `IsHaarMeasure`, `ContDiff`, `deriv` (standard).

## STATEMENT PASS (Ready C)

Every Lean predicate of the unit unfolded to notions of the paper (P3.S4.R01, R01a, R02) or standard mathematics. No Lean identifier remains in the printed statement.

| Lean | meaning (printed in) |
|---|---|
| `HSp D` | hermitian space datum over the host field E (P3.S4.R01a) |
| `D.what₂.Tau`, `tauE D τ`, `gramAt D V τ` | the places Φ (identified with Tau by P3.S4.R02 (P3)); σ_τ = φ_0∘gal^{-1}(τ) (`Host.emb`); G_τ = σ_τ(G_V) - (a) |
| `GA D V` = `HA (AF F) sig V.gram` | U(V)(A_F) = {g in GL_N(A_F⊗_F E): g^* G_V g = G_V}, conjugation on E - (a) |
| `GfC V`, `GinfC V`, `GQ V` | kernel of h↦h_∞ (U(V)_f), kernel of h↦h_f (U(V)_∞), image of U(V)(F) - (a) |
| `finE V` | h ↦ h_f in GL_N(E⊗_F A_f) (via `swapAE`) - (a) |
| `UH (gramAt τ)`, `lieAt V τ` | U_τ(V), 𝔤_τ - (a) |
| `θ : Tau → (Ainf F ⊗ E →+* ℂ)` | archimedean family ϑ - (b); in cuspMult arbitrary, in MultEq the field `R.θ` (no IsInfFam hypothesis) |
| `atTau θ V τ g` | ϑ^♯_τ(g): classical choice of h in U(V)_∞ with ϑ_τ(h_∞)=g, ϑ_τ'(h_∞)=1, else 1 - (b) |
| `Rder`, `RderC`, `conjAt`, `gelf`, `normInf` | ∂_τ(X), ∂^ℂ_τ(Z), Z^†, Cas_{τ,l} (indices cyclic: idx(a+1) in Fin(k+1)), ‖h‖_ϑ - (b) |
| `IsAutFun` + `IsAutFunSm` (smooth, zfin, growth) | (A1)-(A4) - (c) |
| `IsCuspFun`, `IsIsoFrame`, `NI`, `NIQ` | (A5) - (c) |
| `SPar`, `IsEnum` | signed parameter; enumeration by strictly decreasing rational ϰ - (d) |
| `IsDS`, `IsURepOn`, `IsIrredOn`, `IsSqIntOn`, `IsKTypeOf`, `IsWtOn`, `CDom`, `lowK`, `rhoC`, `rhoN`, `vNormSq`, `Kset`, `Jm`, `UJset`, `muG` | discrete series with HC parameter ϰ_τ - (d) (same text as P14.S4.D05, re-read here) |
| `DSModel V S` (fields H, σ, lam, ε, fr, enum, ds, fr_unit, fr_gram), `rep`, `sm`, `SmoothVec`, `dRep` | discrete-series model (H_τ, π_τ, ϰ_τ, ς_τ, fr_τ), π^M_τ, Sm_τ, dπ^M_τ - (d) |
| `MMap M`, `finRep M` | 𝔐(M), rt(g) - (e) |
| `IsMultMap θ M ∅ 1` (aut, cusp, lev [vacuous for J=∅], equiv, cont with `Sobolev₂`) | (F1)-(F3) - (e) |
| `Mult θ M ∅ 1` = `allMaps θ M` | 𝒜_ϑ(M), span - (e) |
| `homInto σ (finRep M) (allMaps θ M)`, `Module.rank` | Hom(ϱ, 𝒜_ϑ(M)), dimension as a cardinal - (e) |
| `Representation ℂ (GfC V) W` | homomorphism U(V)_f → GL(𝒱), no continuity - (e) |
| `PRep.IsSmooth`, `PRep.IsAdmissible`, `fixed`; `Representation.IsIrreducible` | (f) |
| `LevDat` (only r, t, Pg, Q matter here), `flag1L`, `blkOf`, `blk2`, `blockTri`, `St`, `redFn`, `parLev`, `rTup`, `upperLeftBlock`, `lev`, `levA`, `levG` | level shape 𝔩=(r_0,t_0,Σ,Σ'), bl_𝔩, bl'_𝔩, 𝒦_B, ȳ_𝔓, Par(B,𝔩), red_𝔩, 𝒦_1(B,𝔩) - (g) |
| `G0 Pg r`, `eG`, `IsLevelLift` | GL_{Σ,r_0}, ϵ_G, lifts y_g - (g) |
| `intAf F E`, `resS`, `intGL`, `Formalism.UG.bc (resS PP) u = 1` | \hat O_E (subring generated by O_E⊗1, 1⊗\hat O_F), reduction mod 𝔓, υ ≡ 1 mod 𝔓 - conventions, (h) |
| `IsFinIso` (isom, conj, frame incl. `Fin.cast` reindexing) | (I1)-(I3) - (h) |
| `Yc D 0`, `Wc D i` | Y_0 (rank r), W_{i+1} (i < m) - (i) |
| `parA (Ptw D) 0` = `Dpar` of `tparRec` at j=0 | HC^0_τ = {(v_i,+1)} ∪ {(−b_i,(−1)^{i−1})} (η=−1/2 does not enter at j=0; sign `decide (i ≤ 0 ∨ Even i)` = true iff the 0-based index is even) - (i) |
| `R.βY 0`, `R.βW i`, `R.Pg`, `R.eG`, `R.θ`, `R.MW i (sg0 D A)` | B_0, B_j, Σ, ϵ_G, ϑ, M_j - (i); sg0 = sgAt embLL v0 = embLL = σ_0 by the field `hv0` of RealDat |
| `R.dat0 R.triv` | level datum with r = D.R.r, t = D.R.t, s=0, Pg, Q=∅, P=triv: level shape 𝔩_0 = (r,t,Σ,∅) - (i) |
| `RealDat.eC embLL`, `idemOf A.X`, `chiIdem` | c_𝒳(g) = |G|^{-1} Σ_χ σ_0(χ(1)χ(g^{-1})) - (i) |

## Disagreements between sketch and Lean (Lean followed)

1. Sketch: "𝓜 = the space of M-equivariant maps from smooth vectors into cusp forms". Lean: 𝒜 is the C-span of multilinear maps (one argument per place τ, on the spans of smooth vectors) whose values are smooth automorphic functions of moderate growth, finite under the Gelfand operators Cas_{τ,l}, cuspidal, with an equivariance clause (F2) and a Sobolev continuity clause (F3); no level condition (J = ∅). Hom is into all multilinear maps with image in that span. Printed as in Lean.
2. Sketch: good = "nonzero vector fixed by levG(flag1L L) and fixed by Σ c_g σ(κ_g)". Lean adds that κ_g are lifts in U(V)_f of ϵ_G(g) into the parahoric group Par(B,𝔩) (via `IsLevelLift`), and the level group is the kernel of the upper-left-block reduction on Par(B,𝔩). Printed as (G1), (G2); Remark (2) shows independence of the lifts.
3. Sketch: IsFinIso "an A_f-isometry j inducing Φ". In Lean Φ is a datum (topological group isomorphism U(V)_f ≅ U(V')_f) tied to ι by (I2), and (I3) requires equal ranks. The letter Φ is the set of places in the paper; the isomorphism is written ι_*; the matrix j is written ι (j is the lift index).
4. Sketch: MultEq quantifies over "M_0 on Y_0 with the base parameter". The base parameter is made explicit (HC^0). MultEq in Lean is a property of the real links `RealDat D A Ks` (≈ 60 fields, a Part XIV object); it uses only eight components. The paper defines it for a "multiplicity datum" 𝔪 consisting of exactly these components (Remark (3) names them in words). `MultEq R` of Lean = "cuspidal multiplicities agree on inner forms for the datum (R.θ, R.Pg, R.βY 0, (R.βW i), G, R.eG, A.X, (R.MW i σ_0))". The parameters of the models M_j of W_j (`parAt`, via `kapAt`, `holPar`, `dualPar`, `lab`) are not unfolded: the definition quantifies over no models of W_j, it uses the given ones ("for some signed parameters").
5. Status: the blueprint says ROUTINE, the census (C12-R60) says NOVEL (definition). Kept ROUTINE (definitions are ROUTINE by C.1 item 10).

## Conventions replacing Lean totality / choices (stated in the text)

- `deriv` = 0 where not differentiable: stated in (b); Remark (1) shows it does not affect functions satisfying (A2).
- `atTau` is a classical choice with default 1: stated in (b).
- `blkOf r t` with t = 0 (Nat division by 0 = 0): stated in (g) as ⌊y/0⌋ = 0.
- `ext1` (extension by 1 outside St β / outside block-triangular matrices) only matters outside Par(B,𝔩); the paper defines ȳ_𝔓 and red_𝔩 only on 𝒦_B and Par(B,𝔩), where Lean's values agree (`extendOne_of_mem`, `blockTri_blkOf_le`).
- `Module.rank` is a cardinal: stated in (e) and Remark (1).
- Lean index conventions (Fin, 0-based) shifted to 1-based; Wc D i = W_{i+1}.

## Results used that are not in the unit's deps

- P3.S4.R01a (hermitian space data, chain: ranks of Y_0, W_j; (C6)) - definition used.
- P3.S4.R01 (Harish-Chandra parameters: entries v_i, b_i) - definition used.
- P4.S3.R11b - pointer only ("this is the signed parameter of Y_0 of P4.S3.R11b"); the parameter is written out explicitly, nothing rests on the pointer.
- Section opener cites (as "used for") P6.S8.R02-R09, P6.S9.R07, P11.S5.R11, P14.S2.R31d, R31f, R34 (users from the results files; not dependencies).

## Ledger entries

None. (The definition is complete; no proof.)

## Different route

None (definition). Remark (1) to (3) contain short verifications written for the exposition; (2) follows the Lean lemmas `rTup_mul`, `lev`.

## Build

`python build_section.py .../P6_S8_a.tex --name P6_S8_a`: OK, pages = 5, undefined control sequences 0, multiply defined labels 0, overfull boxes > 10pt: 0; 15 undefined references (other sections, expected).

## REVIEW RESPONSES

Referee review: `tex/reviews/P6_S8_a.review.md`. One line per finding.

- F1 [major] (A5) Bochner convention: fixed. (c) now states that the integral is the Bochner integral, 0 when h ↦ φ(hg) is not integrable on 𝓕 (Lean `IsCuspFun` integrates with `∫ n in 𝓕, … ∂μ`), that no integrability is required, spells out the fundamental domain as in Mathlib `IsFundamentalDomain` (null-measurable, a.e. covering by Γ_Ξ-translates, translates by distinct elements a.e. disjoint), and the topology on N_Ξ (induced).
- F2 [minor] dπ existence: fixed. (d) now defines dπ^M_τ(X)w for smooth w and X ∈ 𝔤_τ and says it exists and is smooth; Remark (1) proves it (exp(sX) ∈ U_τ(V), multiplicativity of π^M_τ on U_τ(V), boundedness of π^M_τ(h); partial derivative of the C^∞ function of the definition of smoothness). Lean `dRep` = `deriv … 0`, which therefore agrees.
- F3 [minor] letter E for matrix units: fixed. Matrix units are now 𝟏_{αα'} (`\mathbf 1_{\alpha\alpha'}`), defined in (b) where Cas_{τ,l} is defined (Lean `Matrix.single (idx a) (idx (a+1)) 1`); the sentence in the Conventions is removed.
- F4 [minor] Remark (2) group property and invertibility of the block: fixed. Added: K_B is a subgroup and y ↦ ȳ_P a homomorphism; invertible matrices block upper triangular for bl are those preserving the flag U_c, hence a group (Lean `blockTri` subgroup, `blockTriangular_inv_of_blockTriangular`); Par(B,𝔩) is a subgroup; the upper-left block of ȳ_P is invertible (inverse: the block of ȳ_P^{-1}), so red_𝔩 lands in GL_{Σ,r_0}; (g) points to this.
- F5 [minor] Remark (1) wording on the derivative convention: fixed ("never used in (A4), nor in applying Cas to φ; in (A3) it matters only for functions of the finite-dimensional space not satisfying (A2)").
- F6 [minor] G_τ hermitian invertible: fixed. (b) now gives the reason (P3.S4.R01a (a): non-degenerate hermitian form; (b): σ_τ(z̄) = conj σ_τ(z)) and derives Z^{††} = Z, (cZ)^† = c̄Z^†, 𝔤_τ = {X : X^† = X}.
- F7 [minor] reduction isomorphism: fixed. Conventions now give surjectivity (Ô_F = O_F + NP·Ô_F, NP ∈ P) and injectivity (P Ô_E ∩ O_E = P via the completion at P), following `cmpS_surj`, `cmpS_inj`.
- F8 [minor] section opener: fixed; it now says that P6.S8.R09 is proved under hypotheses on the archimedean family, the models of the W_j, the gaps and type vectors, and assuming classical theorems listed there.
- F9 [minor] evidence: fixed above (IsIrreducible and cmpS_bij now PROOF-READ by the referee).
- Not repaired here (other agents' files, reported in the review): `P6_S8_d.tex` cites clause "(h)" of res:P6.S8.R01 for the multiplicity datum and HC^0, which are clause (i); the models 𝖬_j shadow the rows-datum spaces 𝖬_j of P3.S4.R01b (R8) (a rename must be coordinated with P6_S8_d).

Statements changed by the repair were re-checked against the Lean: (A5) against `Formalism.L2.Theta.IsCuspFun`, `NI`, `NIQ`, `IsIsoFrame`; (b) against `Formalism.L2.Theta.conjAt`, `RderC`, `gelf`; (d) against `Formalism.L2.Theta.SmoothVec`, `dRep`, `Sobolev₂`; (g) against `Formalism.L2.DIV.blockTri`, `blkR`, `rTup`.

Build after repair: `python build_section.py .../P6_S8_a.tex --name P6_S8_a`: OK, pages = 6, undefined control sequences 0, multiply defined labels 0, overfull boxes > 10pt: 0 (max 0pt); 16 undefined references, all to other sections.

## EDITORIAL, 2 DEC 2026

Job ED6_c. No Appendix A entry to cite (list A empty).

Request from P6_S8_d (pass 2): applied; item (3) of rem:P6.S8.R01.notes ends with a pointer to the paragraph "Level conditions on a multiplicity datum" before res:P6.S8.R09.L5 (P6_S8_d).
No numbered statement changed. Build P6_S8_a_ed2: 0 undefined control sequences, 0 multiply defined labels.
