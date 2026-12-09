# Statement audit FA4_02 (Part IV, Section 7: Theorem K)

Files: `sections/P4_S7_a.tex` ... `P4_S7_e.tex`. Scope: the 50 results listed by the editors for this batch.
Method: for each result, the first Lean root on its `\Lean` line was read with `rhq.py sig/src`, and every
predicate and structure in it was unfolded (`IsTriple`, `Geo.IsGood`, `Chars.IsGood`, `Spc.IsHerm/IsSkew`,
`Plane.IsAdapted`, `IsEv`, `IsCT`, `HasLaw`, `Split2`, `PolMatch`, `Match`, `IsMatched`, `Below`/`Claim`, `UAt`,
`SplitsFully`, `stepFac`/`eps`/`gauss`/`condExp`, `charL`/`LS`/`eulerProd`, and the others named below).
Later roots were checked where a clause of the printed statement depends on them; where that check was only
partial, the table says so.

Totals: 50 audited; 47 EXACT; 3 DEVIATION (all three corrected in `P4_S7_a.tex`); 0 WRONG; 0 NOT CHECKED
(the first root was unfolded for every result). One Ledger remark was added (R08.L4).
Recompiled: `build_section.py P4_S7_a.tex --name P4_S7_a_audit`: 0 undefined control sequences and 0 multiply
defined labels. The 59 undefined references point to other files, as expected. The log line
flagged "ERROR" is an underfull-box message whose text begins with the glyph `!` (ω′) in R08, and it predates
this audit. The other four files were not changed.

## Table

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P4.S7.R01 | `GlobalTheory.ThK.Dbl.locDist` (`LocDist`) | EXACT | Lean's `l` is linear on all functions with hypotheses/conclusions on `SB` only; equivalent to a functional on 𝒮. Printed allows any uniformiser (Lean: the chosen `unifAt`); the proof uses only the uniformiser property | none |
| P4.S7.R02 | `GlobalTheory.ThK.Dbl.constOfGood_of` (`ConstOfGood`) | EXACT | none; Lean root takes `StrongApproxSU`, `HeckeLEntireAndNonzeroAtOne` (cited inputs, origin R) | none |
| P4.S7.R07 | `GlobalTheory.ThK.TowerB` | EXACT (stronger) | printed Ṽ=V in (a), Ṽ′=V′ in (b),(c): the witnesses chosen in `towerB_of`/`towerA_of`/`towerCodimensionTwo_of`. "h₀ supported at ∞" in (d)(i) comes from `CartanConj` (`h ∈ UAt σ W (evI F)`). "Split bases changed only at P": `reG` replaces `bas` at every place, but `IsHerm/IsSkew/IsAdapted` constrain `bas` on P only, so off-P bases can be reset | none |
| P4.S7.R08.L1 | `GlobalTheory.ThK.EvZero` | EXACT (stronger) | (a) also says "e₀ unique up to scalar", which is `EvUniq` (with a polar datum, which exists for I₀). (c) gives explicit shift witnesses s=σ(t′), σ(t′)⁻¹, which are the witnesses in `lawsA`/`lawsB` | none |
| P4.S7.R08.L2 | `PositivityTheory.ThKCT.thetaExp_of` (`ThetaExp`, `Dual`, `Polar`) | DEVIATION | printed hypothesis "I contains u(𝔸_F^m)" (whole span) vs Lean `Dual.mem`: each line 𝔸_F·z_j ⊂ I. Printed hypothesis is stronger and fails for the unions I_A, I_B, to which (b) applies (a). u/z roles are relabelled (printed u ↔ Lean z, pairing sign flipped: equivalent via z↦−z); ⊕ vs spanning sum (equivalent, directness follows from the axioms) | (a): "I contains the line 𝔸_F u_i for every i (I need not contain all of u(𝔸_F^m))" |
| P4.S7.R08.L3 | `PositivityTheory.ThKCT.ctFub_of` (`CTFub`); (b) `ctKernel_of` (`CTKernel`) | DEVIATION | (a) exact. (b): in `CTKernel`, C₀ (and C₁) are chosen before `∀ χX χW om`, i.e. independent of the Weil representation; printed fixed ω first (weaker quantifier order) | (b): C₀ "depending only on (M,M₀₁,H′,e₀), not on (χ_X,χ_W,ω)"; C₁ "depending only on (M,M₀₁,M₁₁,H,H′,e₀,e_A), not on (χ_X,χ_W,ω) or γ" |
| P4.S7.R08.L4 | `PositivityTheory.ThKCT.unipEx_of` (`UnipEx`) | DEVIATION | the first root's clauses were mostly missing: measure-1 fundamental domain, unimodularity, compact representatives, action on v₋/w₋, continuous homomorphic Levi map, an idèle with \|t\|>1, and the skew-hermitian case (N(H′)). Only "closed cocompact N(H)" and uniqueness of the Levi element were printed. Rest of (a) (`IwaEx`, `Unfold`; γ convention γ_P=γ_L⁻¹) and (b) (`ConeA/ConeB`, κ from `Unfold`) agree | (a): clauses of `UnipEx` added for N(H) and N(H′); Ledger remark after the proof |
| P4.S7.R08.L5 | `PositivityTheory.ThKCT.soStab_of` (`SoStab`) | EXACT | (b) is a special case of `ev_zero` (any x≠0); (c) `SoZeroA′`'s pair hypothesis is implied by the L1 data | none |
| P4.S7.R08 | `GlobalTheory.ThK.cone` (definition) | EXACT | cone definition matches; (a) `CTBasic`+`SplitEx`, (b) `CTBigZero`, (c) `CTSmallCone`, (d) `CTBigCone`, (e) `CTSmallZero` all agree (z values, ν=X.ν, constants' dependence); "unique" in (e) holds by the z≠z′ argument | none |
| P4.S7.R16 | `GlobalTheory.ThK.Dbl.lInt2` (`LInt2`) | EXACT | (b) `FacNe`; printed restricts to non-zero ideals (Lean allows 0 with junk count 0). c_v, gauss and eps match `condExp/gauss/eps` | none |
| P4.S7.R17.L1 | `GlobalTheory.ThK.Dbl.Stab2Cpt` | EXACT | printed adds rank ≥ 1 (harmless restriction); `IsStab2`, `IsHgt`, `IsEmb`, `HgtEx`, `HgtInt` match | none |
| P4.S7.R17.L2 | `GlobalTheory.ThK.Dbl.DblW` | EXACT | (b) `BoxSec`, (c) `SWFull` + `IsEisCont` match (κ=1 iff d<n; s₀=(n−d)/2). The coordinate clause `IsDblCoord` is covered by "axioms of P4.S3.R01" | none |
| P4.S7.R17.L3 | `GlobalTheory.ThK.Dbl.kpair_cont` | EXACT | Lean hypothesis `Cpt σ Y.J` (compact quotient package) is implied by definiteness of Y; integrability hypothesis supplied by L1(c) | none |
| P4.S7.R17.L4 | `GlobalTheory.ThK.Dbl.RealInv` | EXACT | `RealQuot`, `KInf`; (b) `BadFactor`, `IsSphAt`, `IntAt`, `OffAt` match | none |
| P4.S7.R17.L5 | `GlobalTheory.ThK.Dbl.LocMeas` | EXACT | (b) `EulerProd`, (c) `LocUnr` with `locD` (ε=−1 iff non-split = inert for good B), (d) `DProd` | none |
| P4.S7.R17.L6 | `GlobalTheory.ThK.Dbl.ToSo` | EXACT | (b) `PolDense`, `SchToPol`, `nz_move`; (c) `LeviEx` | none |
| P4.S7.R17 | `GlobalTheory.ThK.Dbl.NonZeroBot` | EXACT (stronger) | (c): Lean `nzV` assumes `Below(p+q)` (the full `Claim`); the printed form assumes only non-vanishing below p+q. The printed proof (R07(a), L1(a) lift, R08(b), uniqueness of splittings, L6(b)(iii)) proves this stronger form, as `nonZeroAn_of` does for p=0 | none |
| P4.S7.R04 | `GlobalTheory.ThK.Dbl.hermLine_of'` (`HermLine`) | EXACT | `pairs`=𝓜_o, `comb`=I_{s,t}, `pet`; (a) `PairsStable`, (b) `PairsIrr` | none |
| P4.S7.R05 | `GlobalTheory.ThK.Dbl.CoefLine` | EXACT | none | none |
| P4.S7.R06 | `GlobalTheory.ThK.PolZero` | EXACT | printed is conditional on the constancy property, as the blueprint's NAMED HYPOTHESIS for P4.S7.R03 requires. The printed hypothesis is only the V′ half of `ThConst` (the proof uses only that). R03.discharge records the unconditional `PolZero` | none |
| P4.S7.R03 | `GlobalTheory.ThK.Dbl.GoodNe` | EXACT | `Chars.Good` = v∉T_X ∧ `SplitsFully`; (b) `ThConst` (no p=q=0 restriction, as printed) | none |
| P4.S7.R03.discharge | `PositivityTheory.ThKR.polynomial_vanishing_of_compactness` (LeanRef) | EXACT | none | none |
| P4.S7.R10.L1 | `PositivityTheory.ThKF.kills0_of` (`Kills0`) | EXACT | (b): `InjPure` assumes `NZ` (both sides), but `injPure_of` uses `hnz.1` for the V-side and `hnz.2` for the V′-side, so the printed one-sided form is proved. (c) checked against the conclusion of `lams` only; the hypotheses `Side/Br/Pt/Cross` were not unfolded | none |
| P4.S7.R10.L2 | `PositivityTheory.ThKG.Loc.Cone.coneIntegralFactorisation_of` | EXACT (stronger) | Lean ∃ signs; printed (1,1) for (A), (−1,−1) for (B) are the witnesses of `idealId'`; (B) via `ConeFacB` | none |
| P4.S7.R10.L3 | `PositivityTheory.ThKG.Loc.FL.fLocB_of` (`FLocB`) | EXACT | none | none |
| P4.S7.R10.L4 | `PositivityTheory.ThKG.Loc.Bump.bumpA_fin` (`BumpA`) | EXACT | none | none |
| P4.S7.R10.L5 | `PositivityTheory.ThKG.CayleyTransformDarboux.realUniq` (`RealUniq`) | EXACT | none | none |
| P4.S7.R10.L6 | `…archimedean_multiplicity_one_of` (`ArchimedeanMultiplicityOne`) | EXACT | `StepTy`, `IsArchimedeanLocalEquivariantMap` match | none |
| P4.S7.R10.L7 | `PositivityTheory.BernsteinRamification.Close.ramifiedMultiplicityOne` | EXACT | (a) `UnramifiedMultiplicityOneProportional`/`UnramifiedDeterminedBySpherical`; `IsFiniteLocalEquivariantMap` | none |
| P4.S7.R10.L8 | `PositivityTheory.ThKG.Std.stdB` (`Loc.StdB`) | EXACT | s=1 is the witness of `stdB` and `stdA`; c_v≥1 from `Chars.IsGood.ram` | none |
| P4.S7.R10 | `PositivityTheory.ThKG.LocB'` | EXACT | inductive hypothesis = `Below` (with `Claim`); exponents and L-arguments match | none |
| P4.S7.R11.L1 | `GlobalTheory.ThK.AnAll` | EXACT | none | none |
| P4.S7.R11 | `PositivityTheory.ThKG.KeyB` (with `keyB_of`: ∃ signs) | EXACT | (A) `KeyA`, `RelA` | none |
| P4.S7.R14.L1 | `PositivityTheory.ThKG.Tow.iwa` (`ThKEnd.Iwa`) | EXACT | `FinK` = commuting with θ_w only; (b) `IAut` | none |
| P4.S7.R14.L2 | `PositivityTheory.ThKEst.UMGSmooth` | EXACT | printed bundles extra hypotheses for the smoothness part (weaker, harmless); rapid decay = `CuspRapid` (`LeftInv`,`UMG`,`SmoothFin`,`IsCusp`) | none |
| P4.S7.R14.L3 | `PositivityTheory.ThKEnd.CuspOfLine` | EXACT | `IsPlane`, `IsCT … 0`, `IsCusp`/`unipU` | none |
| P4.S7.R14.L4 | `PositivityTheory.ThKEnd.OrthIso` | EXACT | `Perp` (∀ μ,𝓕) vs fixed (μ,𝓕): equivalent | none |
| P4.S7.R14.L5 | `PositivityTheory.ThKEnd.OrthAn` | EXACT | (b) `SqInt`, (c) `PerpZero` (orthogonality for one (μ,𝓕) ⇔ for all) | none |
| P4.S7.R14 | `PositivityTheory.ThKEst.sigRapid` (`SigRapid`) | EXACT | none | none |
| P4.S7.R15.L1 | `PositivityTheory.ThKEnd.MatchStab` | EXACT | none | none |
| P4.S7.R15 | `PositivityTheory.ThKEnd.endB_of` (`EndB`; `Leaves`) | EXACT | (H1)–(H5) = `AlphaZero`, `BetaZero`, `AlphaLow`, `TwoStep`, `LineMove`; (b) `EndA` | none |
| P4.S7.R12.L1 | `PositivityTheory.ThKEnd.CTBasic` | EXACT | (a) "∃ \|t\|>1" is an extra true clause; (c) `LineMove` | none |
| P4.S7.R12.L2 | `PositivityTheory.ThKEnd.Comp.RealVanish` | EXACT | (b) `IZero` | none |
| P4.S7.R12.L3 | `PositivityTheory.ThKEnd.Comp.SoMove` | EXACT | none | none |
| P4.S7.R12.L4 | `PositivityTheory.ThKEnd.Comp.PolStab` | EXACT | (b) `ConePol`, (c) `small` (hypotheses e1,e2 match) | none |
| P4.S7.R12.L5 | `PositivityTheory.ThKEnd.TwoStep` | EXACT | = (H4) | none |
| P4.S7.R12 | `PositivityTheory.ThKEnd.AlphaZero` | EXACT | none | none |
| P4.S7.R12.C1 | `PositivityTheory.Sph.Tr.endAB_sph` | EXACT | conclusion `EndA ∧ EndB`; hypotheses are cited/proved inputs | none |
| P4.S7.R18 | `PositivityTheory.ThKG.Leaves.kConst` (`KConst`/`OneConst`) | EXACT | (a) `Decay` (under `IsTriple`), (c) `Coinv`; "splits completely" is the paper's convention of P4.S1 (rational prime, = `SplitsFully`). The text's "matched" agrees with `Match` up to re-expansion of finite-adelic Schwartz functions into pure tensors | none |
| P4.S7.R19 | `PositivityTheory.ThKG.Leaves.kBeta` (`KBeta`/`StepBeta`) | EXACT | ∃u, u·CΣ=1 ⇔ CΣ≠0 with c·L = c₁/(CΣ); (b) `StepAlpha` | none |

## Details for the DEVIATIONs

### P4.S7.R08.L2 (a): hypothesis on I
Lean (`PositivityTheory.ThKCT.Dual`, used by `Polar` and `ThetaExp`):
```
structure Dual … (I : Set (Ten F E n d)) (u z : Fin m → Matrix …) : Prop where
  mem : ∀ j (a : AF F), a • incM F (z j) ∈ I
  pair : ∀ i j, sy σ X W (incM F (z i)) (incM F (u j)) = if i = j then 1 else 0
ThetaExp: … ∃ C ≠ 0, ∀ Φ ∈ schA, HasSum (fun y => C * thetaSum (e (ρ (lin u y) Φ))) (thetaSum Φ)
```
So Lean assumes only that each line 𝔸_F·z_j lies in I, and it sums over the other family. The printed statement assumed
"I contains u(𝔸_F^m)", the whole span. That is strictly stronger, and false for I_A(H,H′) = I₀ ∪ {v₊⊗ι′(z)} and for I_B,
which are unions of two subspaces, while the proof of (b) applies (a) to e_A, e_B relative to I_A, I_B. The relabelling
(printed u = Lean z, printed z = Lean u, pairing B(z_i,u_j)=δ instead of sy(z_i,u_j)=δ after relabelling) only flips
a sign, so the printed form is equivalent after replacing z by −z. The ⊕ is equivalent to Lean's spanning
condition because of the isotropy, duality and orthogonality axioms. Neither of these was changed.
Correction: "I contains the line 𝔸_F u_i for every i". The proof of (a) stays valid: for rational y, ρ(u(y)) is the
product of the commuting ρ(y_i u_i). No Ledger was needed.

### P4.S7.R08.L3 (b): order of quantifiers
Lean (`PositivityTheory.ThKG.CTKernel`): `∀ e₀, IsEv … e₀ → ∃ C₀ ≠ 0, (aniso → ∀ χX χW om r s r' s', IsPair … → …) ∧
∀ n₁ X₁ H j₀ j₁ M₂, … ∀ e, IsEv … → ∃ C₁ ≠ 0, ∀ γ, … → ∀ χX χW om …, IsPair … → …`.
C₀ and C₁ are therefore independent of the characters and of the Weil representation. The printed lemma fixed
(χ_X,χ_W,ω) before "there exists C₀", which is weaker. Corrected by stating the dependence. The printed proof
already obtains C₀ from R08.L2(a) applied to e₀, and C₁ = C₀·C·c from e_X and e_X∘e₀ = c·e_A, so none of these depends on ω.
No Ledger was needed.

### P4.S7.R08.L4 (a): clauses of the first root left out
Lean (`PositivityTheory.ThKCT.UnipEx`), for Y hermitian **or skew-hermitian** with adapted H:
```
(∃ μ 𝓕, μ.IsHaarMeasure ∧ IsFundamentalDomain (ratU ∩ unip) 𝓕 μ ∧ μ 𝓕 = 1) ∧
(∃ C compact, ∀ u, ∃ γ rational, γ * u ∈ C) ∧ IsClosed unip ∧ (∀ μ Haar, μ.IsMulRightInvariant) ∧
(∃ lev : (AE)ˣ × UA Y₁ →* UA Y, Continuous lev ∧ (∀ t g, IsLevi H t g (lev (t,g))) ∧ ∀ t g p, IsLevi H t g p → p = lev (t,g)) ∧
(∀ u ∈ unip, u x = x ∧ ∃ y c, u y_H = y_H + ι y + c x) ∧ ∃ t : (AE)ˣ, 1 < |t|
```
The printed (a) kept only "closed cocompact N(H)" and "m_H(t,g₁) is the unique element of Levi_H(t,g₁)", and only for X.
Corrected: (a) now states all clauses, for N(H) ≤ U(X)(𝔸_F) and N(H′) ≤ U(W)(𝔸_F). A Ledger remark
(`rem:P4.S7.R08.L4.ledger`) after the proof lists what the proof still has to cover. Its Step 1 treats only the
Iwasawa decomposition, the unfolding, and in passing cocompactness of N(H′).

## Observations outside the corrections (no change made)
* P4.S7.R08.L2 proof of (b) says the dual families v′_A, v′_B lie "inside I_A(H,H′)" (resp. I_B). Since I_A and I_B
  are unions, only the basis lines lie inside them. With the corrected hypothesis of (a), that is all the proof needs.
* P4.S7.R10.L1 (c) uses N, N₁ for models and N(H′) for the unipotent radical in the same statement, and ν_rep beside the
  character ν of the conventions. The meaning is unambiguous, but the clash is a style point for the editors.
* P4.S7.R17.L3 (a) uses φ (section) and ϕ (rapidly decreasing function) in one statement. They are distinct glyphs,
  but this too is a style point.
* P4.S7.R10.L1 (c): checked against the conclusion of `PositivityTheory.ThKG.Loc.lams` only; the side-condition
  structures (`Side`, `Br`, `Pt`, `Cross`) behind `side_of` were not unfolded.
